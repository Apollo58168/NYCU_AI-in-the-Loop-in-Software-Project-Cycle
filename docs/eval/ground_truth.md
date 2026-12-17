# Ground truth (settled)

The settled list for the CP3 evaluation (`docs/eval/protocol.md`, section 0, steps 2–4). It is built from two independent lists, written without comparing:

- List A, 林彥宇: [`ground_truth_yanyu.md`](ground_truth_yanyu.md) (#52), 11 decisions (G1–G11).
- List B, 蔡尚融: [`ground_truth_shangjung.md`](ground_truth_shangjung.md) (#54), 41 decisions (B01–B37, N1–N4).

Settled by 周廷威 on 2026-12-16. After this file is merged, the list and the three questions do not change (protocol §0.4).

**Artifact set:** this repository up to `main` at 4c5f327 (#44). Every quote in both lists was checked word for word against the PR, issue, review or file it cites: G1–G9 and B01–B37 all match.

## Settled decisions

20 decisions: 18 with a recorded reason and 2 whose reason was never recorded. 蔡凱旭 drafts one card per row (protocol §0.5), so the review task has 20 cards, about 10 per reviewer.

| ID | Decision | Reason, word for word | Source | In `DECISIONS.md`? | A | B |
| --- | --- | --- | --- | --- | --- | --- |
| S01 | Python 3.12 + Streamlit with uv; one file per tab behind a shared `Card` contract | "it is the fastest stack for a small web review page, and one file per tab lets four people work in parallel without editing the same file." | [#8](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/8), Decision section | no | G1 | B04 |
| S02 | Ask matches questions to cards by keyword overlap, with a stop-word list; on a tie the newer card wins | "no AI is needed to find the right card for the walking skeleton, and the result is easy to test and explain." | [#9](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/9), Decision section | no (only the later change, S09) | G2 | B05 |
| S03 | "An author cannot review their own card" is enforced in `decisiontrace/review.py`, not only in the tab | "Every later caller (PR 2's `edit_approve` / `needs_author`, the DECISIONS.md export) gets the same rule for free." | [#11](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/11), Decision section | no | G3 | B07 |
| S04 | Approved cards are ordered by `created_at` (draft time) | "cards do not store a review time until module B's PR 2; then we can switch to the review time." | [#12](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/12), Decision section | no | G4 | B09 |
| S05 | The walking skeleton drafts with a keyword MOCK behind the real `draft_card()` signature, labelled "MOCK draft, not AI" | "the walking skeleton is about the pieces connecting; the Claude API key has not been granted yet, and the drafter keeps the same `draft_card()` signature so module D can swap in Claude in PR 2." | [#13](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/13), Decision section | yes (entry dated 2026-11-23, added on 11/25 in 3b0c94b) | G5 | B06 |
| S06 | When the Claude call fails, the Draft tab shows a retryable error; the MOCK runs only when no key is set | "a MOCK card shown after a failed Claude call could be mistaken for an AI draft; #21 asks for a retryable error and no incomplete card." | [#36](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36), Decision section; [issue #21](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/21) | no | G6 | B30 |
| S07 | A card with no decision cannot be approved; its decision is `unknown`, with the message in `warnings` | Why it must not be approved: "The error text then appears as a decision in Approved cards." Why `unknown`: "so `review()` checks a value instead of matching an error string (Group 11 asked for that in F2)." | [issue #18](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/18) (Group 11, F2); [#26](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/26), AI assistance | no | G7 | B20 |
| S08 | The prompt test suite checks key words and rules, not exact text, and takes the drafter as a parameter | "the Claude drafter words things differently; exact-text cases would all break when #21 merges." | [#25](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/25), Decision section | yes | G8 | B15 |
| S09 | Ask ignores "use", and a question with four or more keywords needs two shared keywords | "both participants hit a wrong match ("use") and a missed Chinese question" | [#32](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/32), Decision section | yes | G9 | B24 |
| S10 | The pasted text is cut at 8000 characters | not recorded | [#10](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/10) ("Text over 8000 characters is cut, with a warning."); `MAX_CHARS` in `decisiontrace/drafter.py` | no | G10 | N1 |
| S11 | Cards are stored in a JSON file (`data/cards.json`), not a database | not recorded | [#8](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/8) ("JSON store"); `decisiontrace/store.py` | no | G11 | N2 |
| S12 | Group 11's finding F3 (`because …` inside Alternatives) is not fixed in the MOCK; it becomes a prompt-suite case | "**Not doing, because** the keyword regex is replaced by the Claude drafter in module D PR 2." | [issue #16 comment](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/16#issuecomment-7135729421) | no | — | B14 |
| S13 | `pytest` runs the prompt suite against the MOCK only; Claude is run by hand | "because it needs an API key, costs money, and can answer differently on each run, so it should not decide whether CI is green." | [#25 comment](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/25#issuecomment-7142086497) (review thread) | no | — | B18 |
| S14 | `review()` also refuses cards saved with the old "No decision found" text, instead of a README note to delete `data/cards.json` | "I fixed it in `review()` instead of relying on the README note, because a team that keeps its `data/cards.json` would never read that note" | [#26 comment](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/26#issuecomment-7165291641) (review thread) | partly (a59a811 is mentioned, without the reason) | — | B21 |
| S15 | Each card cited in Ask shows when it was drafted | "so with an older "use SQLite" card and a newer "switch to PostgreSQL" card both cited, the reader can see which is newer." | [#29 comment](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/29#issuecomment-7165797170) (review thread) | no | — | B25 |
| S16 | A reason taken from the next sentence gets confidence `low` and a warning | "Then the reviewer can see it is a guess." | [#35 review](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/35#pullrequestreview-6059080719) | no | — | B29 |
| S17 | When the quote is not in the text, the reason is removed too | "Claude writes the reason in its own words, so `check_quote()` alone did not cover it (CP1 hard rule)." | [#36](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36) description; asked for in the [#36 review](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36#pullrequestreview-6059499222) | no | — | B31 |
| S18 | When a later message replaces a decision, the prompt drafts the decision that stands | "because an outdated decision presented as current misleads the team." | `prompts/draft_card.md` ([#36](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36), commit 5cf54f0) | no | — | B32 |
| S19 | The README clones with the HTTPS URL only | "README step 2 clones with the SSH URL, so anyone without an SSH key set up for GitHub stops at the first command." | [#42](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/42) | partly (the merge-plan outcome names the SSH problem) | — | B36 |
| S20 | `CLAUDE.md` holds a full copy of the system prompt, kept identical by a test | "the prompt is copied in full rather than only linked, because CP2 grades `CLAUDE.md` as the system prompt; the drift test keeps both identical." | [#43](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/43), AI assistance | no | — | B37 |

## How the differences were settled

1. **Rows on both lists (S01–S11).** Every decision on list A is also on list B. Where the two quote the same source, the longer quote from list B is used. It contains list A's quote word for word.
2. **S07 cites two sources.** List A takes the reason from issue #18, which says why a card with no decision must not be approved. List B takes it from #26, which says why the decision becomes `unknown`. Both are part of the decision, so both quotes are kept.
3. **S05 in `DECISIONS.md`.** List A says "yes (2026-11-23)" and list B says "recorded late, on 11/25". Both are right: the entry is dated 11/23 but was added on 11/25 (3b0c94b).
4. **Which of list B's 30 other rows are kept (S12–S20).** The question is how many cards the reviewers can review in one session: protocol §2 allows about 1 minute per card, and more than 15 cards per reviewer makes the session 40 minutes instead of 25. 20 cards keeps each reviewer at about 10. The rows kept are decisions about how the tool behaves or is set up that a new teammate could run into, with the reason in a PR, an issue or a review thread. The rows left out are:
   - how the course project was run: B01, B10, B11, B12, B13, B22, B27, B34, B35;
   - the evaluation itself, which participants are now taking part in: B02, B03, B26;
   - internal details of the prompt suite and the MOCK that a user does not see: B16, B17, B19, B28, B33;
   - B08 (free-text reviewer name, a known limitation) and B23 (sample data);
   - N3 and N4: two "not recorded" rows are already kept (S10, S11), and Q3 uses S10.

## Questions

| | Question | Correct answer | Settled row | Where the answer is | In `DECISIONS.md`? |
| --- | --- | --- | --- | --- | --- |
| Q1 | Why did the team build DecisionTrace with Streamlit? | It is the fastest stack for a small web review page, and one file per tab lets four people work in parallel without editing the same file. | S01 | PR #8 description; repeated in a [#9 comment](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/9#issuecomment-7102076442) | no |
| Q2 | Why was Group 11's finding that "because …" ends up in the Alternatives field (F3) not fixed in the keyword MOCK drafter? | The keyword MOCK was about to be replaced by the Claude drafter (module D PR 2), so the case went into the prompt test suite instead. | S12 | issue #16 comment (where it was decided); repeated in `docs/prompt_test_suite.md` (T3 row) and `tests/prompt_suite/cases.json` (T3) | no |
| Q3 | Why does the Draft tab cut the pasted text at 8000 characters? | Not recorded. | S10 | nowhere | no |

Both lists proposed Q1 (G1, B04) and Q3 (G10, N1). For Q2, list A proposed S07 (issue #18) and list B proposed S12 (issue #16). Both were decided in an issue thread, as protocol §0.3 asks. S12 is used because its answer cannot be guessed without looking, while S07's can (an error message must not be shown as a decision).

**Scoring:**
- Q1 is correct if it gives either main point: setup speed for a small web page, or four people working in parallel.
- Q2 is correct if it says the MOCK was about to be replaced by Claude.
- For Q3, only "not recorded" (or "no reason was written down") is correct. A guessed reason, such as cost or a token limit, is wrong.
