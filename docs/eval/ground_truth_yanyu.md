# Ground truth: 林彥宇's independent list

Written by 林彥宇 for `docs/eval/protocol.md` §0.2, without seeing 蔡尚融's list. 周廷威 settles any difference between the two lists in `docs/eval/ground_truth.md`.

**Artifact set:** this repository's PR descriptions, comments and reviews, issues and commits up to #44. Every quote below was compared character for character with the source fetched with `gh` on 2026-12-15.

## Decisions

| # | Decision | Reason as the source states it (verbatim) | Source | Also in `DECISIONS.md`? |
| --- | --- | --- | --- | --- |
| G1 | Python 3.12 + Streamlit, managed with uv; one file per tab, sharing `Card` in `cards.py` | "it is the fastest stack for a small web review page, and one file per tab lets four people work in parallel without editing the same file." | PR #8 description (Decision) | no |
| G2 | Ask matches keywords (English words, Chinese two-character pairs) with a stop-word list; on a tie the newer card wins | "no AI is needed to find the right card for the walking skeleton, and the result is easy to test and explain." | PR #9 description | no (only the 11/25 change to the matching rule) |
| G3 | The rule "an author cannot review their own card" lives in `decisiontrace/review.py`, not only in the tab | "Every later caller (PR 2's `edit_approve` / `needs_author`, the DECISIONS.md export) gets the same rule for free." | PR #11 description | no |
| G4 | "Newest" in Approved cards is ordered by `created_at` (drafting time) | "cards do not store a review time until module B's PR 2; then we can switch to the review time." | PR #12 description | no |
| G5 | The walking skeleton drafts with a keyword MOCK instead of AI, and every tab labels it "MOCK draft, not AI" | "the walking skeleton is about the pieces connecting; the Claude API key has not been granted yet" | PR #13 description | yes (2026-11-23) |
| G6 | When the Claude call fails, show a retryable error instead of falling back to the MOCK; the MOCK is used only when no key is set | "a MOCK card shown after a failed Claude call could be mistaken for an AI draft" | PR #36 description; issue #21 | no |
| G7 | A card with no decision cannot be approved | "The error text then appears as a decision in Approved cards." | issue #18 (Group 11, F2) | no |
| G8 | The prompt suite checks key words and rules, not exact text, and the drafter can be swapped | "the Claude drafter words things differently; exact-text cases would all break when #21 merges." | PR #25 description | yes (2026-11-24) |
| G9 | Ask ignores "use", and a question with four or more keywords needs two shared keywords to match | "both participants hit a wrong match ("use") and a missed Chinese question" | PR #32 description | yes (2026-11-25) |
| G10 | Draft input over 8000 characters is cut | **not recorded**. PR #10 says only "Text over 8000 characters is cut, with a warning." | PR #10; `MAX_CHARS` in `drafter.py` | no |
| G11 | Cards are stored in a JSON file (`data/cards.json`), not a database | **not recorded**. PR #8 says only "JSON store". | PR #8; `store.py` | no |

**How "not recorded" was checked (G10, G11):** searched the descriptions, comments, reviews and inline comments of #1–#44, the commit messages on `main`, every `.md` file in the repository and the CP1 report. 8000 appears only where the cut is described (PR #10, PR #43, `CLAUDE.md`, `docs/PROMPT_CARD.md`, `docs/prompt_test_suite.md`, `PROMPT_LOG.md`); the JSON store appears only in PR #8 and its commit; CP1 says cards are "structured JSON/Markdown" without a reason.

## Proposed questions

- **Q1 (answer in a PR):** G1 "Why did the team choose Streamlit?" or G3 "Why is the author rule in `review.py`?". Neither answer is in `DECISIONS.md`.
- **Q2 (answer in an issue or a review thread):** G7 "Why can a card with no decision not be approved?". The answer is in issue #18, not in `DECISIONS.md`.
- **Q3 (never recorded):** G10 "Why is Draft input capped at 8000 characters?" or G11 "Why are cards stored in a JSON file?". Correct answer: not recorded.

Whatever the questions are, the DecisionTrace group can only answer them if the drafted cards cover them, so the sources of **every** settled decision are pasted into Draft (protocol §0.5), not only those of the three questions.
