# Technical

Author: 蔡凱旭. Describes the demo commit `cp3-demo` (48dc0b8).

DecisionTrace is a Streamlit app that turns a pasted team discussion into a decision card, lets a teammate other than the author approve or reject it, and answers "why did we decide this?" only from approved cards. Claude drafts the card with one prompt; plain code checks everything Claude returns, and a person decides whether the card counts. Without an API key a keyword MOCK drafts instead, so a fresh clone and the tests never need a key.

## What we built

| Tab | What the user does | Code |
| --- | --- | --- |
| Draft | pastes one discussion, gets a draft card (decision, reason, verbatim quote, alternatives, confidence), saves it | `app/tab_draft.py`, `decisiontrace/drafter.py`, `decisiontrace/llm.py` |
| Review | a teammate who did not write the card reads it and its quote, then approves or rejects it; the app records when and how long it took | `app/tab_review.py`, `decisiontrace/review.py` |
| Ask | asks "why …?" and gets up to three approved cards, each cited by id and quote, or an explanation of why there is no answer | `app/tab_ask.py`, `decisiontrace/ask.py` |
| Approved cards | the team's decision log: approved cards, newest first | `app/tab_cards.py`, `decisiontrace/listing.py` |

The source is about 1,800 lines of Python in `app/` and `decisiontrace/`, with 239 tests (`uv run pytest` on `cp3-demo`: 235 passed, and 4 expected failures of the MOCK, see below).

## How it works

- **One shared contract.** `decisiontrace/cards.py` defines the `Card` every module reads and writes: the drafted fields, `drafted_by` (`mock` or the model name), `status` (`draft`, `approved`, `rejected`, `needs_author`), the reviewer, `reviewed_at` and `review_seconds` ([#45](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/45)), and `warnings`. It also holds `check_quote()`, the verbatim check. The four tabs were built in parallel, one file and one owner each, against this contract ([#8](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/8)).
- **Storage and two people at once.** Cards are one JSON file, `data/cards.json`, read and written by `decisiontrace/store.py`. Two people use the tool together by opening the same running app on one network: one starts it, the other opens its Network URL. This was tested with two browser sessions opening the Network URL ([#59](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/59)), **not yet on two laptops**. Every save writes a temporary file and renames it over the old one, under one lock, so a reader never sees half a file and two saves at the same moment do not drop each other's card; the Review and Approved cards lists refresh every 3 seconds, so a draft saved in one browser session appears in the other ([#59](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/59), merged after the code freeze, see DECISIONS.md 2026-12-19).
- **Draft.** `draft_card()` cuts the text at 8,000 characters, then asks Claude (`llm.py`) or the MOCK for the card's fields. Both drafters go through the same code that builds the card (`_to_card()`), so they follow the same rules, and `check_quote()` always runs last.
- **Review.** `review()` refuses an empty reviewer name, a reviewer who is the author, a card that is not a draft, and approving a card with no decision ([#11](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/11), [#26](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/26)).
- **Ask.** No AI: keyword overlap between the question and each approved card (English words, Chinese character pairs), with a minimum overlap so one stray word does not count ([#29](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/29)). When nothing approved matches, it says whether a matching card is waiting for review, was sent back, was rejected, or was never recorded ([#49](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/49)).

## Key architectural decisions

| Decision | Why | Record |
| --- | --- | --- |
| Python 3.12 + Streamlit with uv; one file per tab behind the shared `Card` contract | the fastest stack for a small review page, and four people could build in parallel without editing the same file | [#8](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/8) |
| The walking skeleton drafted with a keyword MOCK behind the real `draft_card()` signature | the pieces could connect before the course API key arrived; Claude later replaced the body without any other module changing | [#13](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/13), [#36](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36) |
| The "author cannot review their own card" rule lives in `review.py`, not only in the tab | every caller gets the rule, not just the Review tab | [#11](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/11) |
| Ask uses keyword matching, not AI | the answer must come only from approved cards, and keyword matching is easy to test and cannot invent an answer | [#9](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/9), [#29](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/29) |
| When Claude fails, show an error; use the MOCK only when no key is set | a MOCK card shown after a failed Claude call could pass as an AI draft | [#36](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36), [issue #21](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/21) |
| Cards are stored in one JSON file | the reason was never written down (it is ground-truth decision S11, "not recorded") | [#8](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/8), [`ground_truth.md`](../eval/ground_truth.md) |

## The AI approach: one prompt, then checking code

We use **one prompt** per draft, not prompt + context, a workflow or an agent. The task is narrow: read one pasted discussion and fill six fields. It needs no tools, no retrieval and no second step, and every extra step would be another place where a guessed reason could slip in. What makes the output safe is not more AI but plain code after it, and a person after that.

| | |
| --- | --- |
| Model | `claude-opus-5-5`, effort `low` (a short extraction task), one call per draft; `ANTHROPIC_MODEL` can change it |
| Input | the system prompt [`prompts/draft_card.md`](../../prompts/draft_card.md), and the pasted text inside `<discussion>` tags, which the prompt says to treat as data, never as instructions |
| Output | JSON forced by a JSON schema (`output_config.format`): decision, reason, verbatim quote, alternatives, confidence, and whether the text holds more than one decision |
| Documentation | [`CLAUDE.md`](../../CLAUDE.md) holds the full prompt, kept identical to the file by a test; [`docs/PROMPT_CARD.md`](../PROMPT_CARD.md) explains each rule |

The rejected alternatives: **prompt + context** (for example, sending the team's earlier cards) would let Claude mix in reasons from other decisions, which is the failure we most want to avoid; a **workflow** (draft, then a second call to check the draft) would replace a check that code can do exactly (is the quote in the text?) with one that can itself be wrong; an **agent** that searches the repository would decide what counts as the source, and our design keeps that choice with the person who pastes it. Ask does not use AI at all, so an answer can only come from an approved card.

## What the model decides, and what our code decides

| Decided by Claude | Decided by our code | Decided by a person |
| --- | --- | --- |
| which sentence states the decision (or that there is none) | that the quote appears word for word in the pasted text, else it becomes "unknown" (`check_quote()`) | the author: what to paste |
| the reason, in its own words, or "unknown" | that a reason whose quote was replaced is removed too (`_drop_unsupported_reason()`, added in [#36](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36) after 林彥宇's review) | a reviewer who is not the author: approve or reject |
| which passage to quote | that "Unknown" in any case counts as unknown, and a card without a reason is never above `low` confidence | |
| the alternatives, the confidence, whether there is more than one decision | that the JSON has exactly the six fields; asking once more, then showing an error | |
| | that a card with no decision cannot be approved, and an author cannot review their own card (`review()`) | |
| | that Ask answers only from approved cards, and which ones match a question | |

## When the AI is wrong, slow or unavailable

Each failure the code can see has its own message in the Draft tab; for each one the pasted text stays in the box and **no card is saved** ([#36](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36), [#51](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/51); every row is a test in `tests/test_llm.py`).

| What happens | What the user sees |
| --- | --- |
| No API key | the keyword MOCK drafts; the tab says so above the text box, and every card says "MOCK draft, not AI" |
| No answer in time (30 s; the SDK tries twice) | "Claude did not answer in time (timeout). Your text is kept; press Draft card to try again." |
| Too many requests (HTTP 429) | "Too many requests to Claude right now (rate limit). Wait a minute, then press Draft card again." |
| The key's quota or spend limit is used up | "The Claude API quota for this key is used up … Trying again will not help", and that removing the key switches to the MOCK. This is checked before the rate limit, because two spend-limit errors in the SDK are a kind of 429 and the old code told the user to wait a minute ([#51](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/51)) |
| A wrong key (401, 403) | "Claude rejected the API key, so there is no working key. Check ANTHROPIC_API_KEY in your .env file." |
| Invalid JSON, or the answer is cut off | asked once more; a second bad answer gives "Claude's answer was not a valid card twice in a row." |
| No network, other API errors, a safety refusal | an error naming which one; a refusal is first retried on a fallback model by the API |
| An invented quote | `check_quote()` replaces it with "unknown", drops the reason, sets confidence `low` and adds a warning |
| A real quote that does not support the decision, or the wrong decision from a thread with several | **code cannot detect this.** The card shows its quote, a "more than one decision" warning when Claude reports one, and the reviewer must compare the quote with the decision |

Two of these, captured on `cp3-demo` on 12/20 (a real run in each case, nothing simulated):

![No API key: the keyword MOCK drafts, the card is labelled "MOCK draft, not AI", and a reason from the next sentence gets confidence low and a warning.](img/draft_no_key_mock.png)

![A wrong key: Claude answers HTTP 401, the tab says there is no working key, keeps the pasted text and makes no card.](img/draft_wrong_key.png)

The timeout, rate-limit and quota messages are not shown: they were not triggered against the real API (that would mean waiting out a limit or using up the course key); each is covered by a test with the SDK's own error class.

The last row is not hypothetical. Of the 20 cards Claude drafted for our evaluation, five are about a different decision from the same pasted section than the one the ground truth names (S10, S11, S12, S16, S17), and two of them carry no warning ([`draft_inputs.json`](../eval/draft_inputs.json); Evaluation section, "What did not work"). This is why the review step is not optional, and why the evaluation measures how often reviewers catch such cards.

## How we test it

- **Unit and app tests** (`uv run pytest`, no API key needed: `tests/conftest.py` removes it and `tests/test_llm.py` stubs the client): 235 passed and 4 expected failures on `cp3-demo`, also on a fresh clone that followed only the README ([record](../fresh_clone_cp3.md)). The four are prompt-suite cases the keyword MOCK cannot pass (T3, E11, E12, E13), kept as strict expected failures so they stay visible.
- **Prompt test suite** ([`docs/prompt_test_suite.md`](../prompt_test_suite.md)): 19 typical and edge cases run through the same `draft_card()`, against the MOCK in every test run and against Claude by hand (it costs money). Claude: run 4 passed 16 of 16; we then added the missing "decision later reversed" case (E11), which failed in run 5 because the prompt said "draft the first decision"; after a prompt fix, run 6 passed 17 of 17 and run 7, after later changes, 19 of 19. **On the demo commit (run 8, 12/20) Claude passed 19 of 19** ([results](../prompt_suite_results/run8_claude_cp3.md)), and the MOCK 15 of 19. Run 8 is a single run; Claude can answer differently between runs.
- **Every AI-written PR names a deliberate break of its own code and how many tests failed**, and one input tried by hand in the running app (`AI_GUIDELINES.md` §1).

## Known limits

- One JSON file, one running app, and no login: two people share the tool only through the same running app on one network, anyone with its URL can open it, and the reviewer's name is typed, not authenticated, so the "author cannot review their own card" rule can be bypassed with another spelling.
- Ask is keyword matching: a question worded with synonyms that are not on the card finds nothing.
- The MOCK is weaker than Claude (15 of 19 prompt-suite cases), but it only runs without a key.
