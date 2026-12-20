# Prompt Engineering Log

## 2026-09-21 — DecisionTrace Week 3 Documentation

- **Tool and model:** OpenAI Codex (GPT-5)
- **Prompt summary:** I asked Codex to review the Week 3 materials I had prepared, focusing on clarity, completeness, consistency with the specification, and whether the proposed evaluation was measurable.
- **Output:** Codex provided review feedback on my AI usage guidelines and DecisionTrace evaluation plan, including suggestions about the human–AI boundary, target users, evaluation method, and minimum evidence thresholds.
- **What I retained:** I kept the parts of the review that clarified how AI extracts and summarizes decision candidates while humans approve, edit, or reject them. I also kept the suggestion to make the evaluation measures explicit: accuracy, completion time, confidence, and usefulness.
- **What I changed:** Based on the review, I removed draft-status wording, renamed the repeated internal heading to `Evaluation Design`, cleared generic placeholders, and clarified that every official decision-log entry requires recorded human approval or editing.
- **Human decision and reason:** I authored the Week 3 materials and used Codex as a reviewer. I evaluated its suggestions individually and accepted only the changes that made the documents clearer and the evaluation more observable and measurable.
- **Repository result:** [PR #6 — Add Week 3 AI guidelines and evaluation plan](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/6)

## 2026-11-23 — Project setup for the walking skeleton (module A)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to set up the uv project, implement the shared `Card` contract with the verbatim-quote check and JSON storage, create an app shell with one placeholder file per tab, add tests, and document the run steps in the README.
- **Output:** `pyproject.toml`, `decisiontrace/cards.py`, `decisiontrace/store.py`, `app/main.py`, four placeholder tab files, 10 pytest tests, and the README run section.
- **What I retained:** All of it, after reading the diff and running `uv run pytest` and the app locally.
- **What I changed:** The scope was limited to what the other three modules need to start in the walking skeleton session; no tab is built here.
- **Human decision and reason:** The contract (fields, statuses, function signatures) follows our team's split plan, so that each module can be built in parallel in its own file.
- **Repository result:** [PR #8 — Project setup and shared Card contract](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/8)

## 2026-11-23 — Ask tab for the walking skeleton (module C)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I gave Claude Code our team prompt for module C: implement `answer(question, cards)` from approved cards only, scored by keyword overlap (English words, Chinese character bigrams), returning exactly "No approved decision found." when nothing matches, plus the Ask tab and tests.
- **Output:** `decisiontrace/ask.py`, `app/tab_ask.py` and `tests/test_ask.py` (17 tests, including three that drive the Ask tab with Streamlit's `AppTest`).
- **What I retained:** All of it, after reading the diff and running `uv run pytest` (27 passed). To check that the tests can fail, I removed the approved-only filter and three tests failed.
- **What I changed:** Added stop words (question words and "decide"/"決定"), so a question like "What did we decide?" gets the fallback instead of matching any card that contains "we". On a tie the newer card wins, because a later decision may replace an earlier one.
- **Human decision and reason:** Keyword overlap is enough for the walking skeleton; ranking up to three cards with cited quotes is planned for module C's second PR.
- **Repository result:** [PR #9 — Ask tab from approved cards](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/9)

## 2026-11-23 — Draft tab with the mock drafter (module D)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I gave Claude Code our team prompt for module D: implement `draft_card(source_text, author, source)` as a keyword-rule MOCK (decision and reason markers in English and Chinese, alternatives from "instead of" / "rather than" / "而不是", 8000-character limit, always `check_quote()`), plus the Draft tab and tests.
- **Output:** `decisiontrace/drafter.py`, `app/tab_draft.py` and `tests/test_drafter.py` (15 tests, including three that drive the Draft tab with Streamlit's `AppTest`).
- **What I retained:** All of it, after reading the diff and running the test suite (42 passed). To check that the tests can fail, I removed the truncation and the MOCK label; two tests failed.
- **What I changed:** Nothing beyond the prompt. The tab also requires an author name, because module B's review must compare the reviewer with the author.
- **Human decision and reason:** Keyword rules are enough to make the walking skeleton run end to end without an API key; the Claude drafter replaces them behind the same signature in module D's second PR.
- **Repository result:** [PR #10 — Draft tab with a MOCK drafter](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/10)

## 2026-11-23 — Review tab for the walking skeleton (module B)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I gave Claude Code our team prompt for module B: implement `review(card, reviewer, action)` for "approve" and "reject" (reviewer name required, reviewer must differ from the author ignoring case and spaces, only draft cards), plus the Review tab and tests.
- **Output:** `decisiontrace/review.py`, `app/tab_review.py` and `tests/test_review.py` (15 tests, including two that drive the Review tab with Streamlit's `AppTest`).
- **What I retained:** All of it, after reading the diff and running `uv run pytest` (57 passed). To check that the tests can fail, I removed the author check and five tests failed.
- **What I changed:** Passing `edits` is refused with a clear error for now, so nobody can change a card's text before module B's PR 2 adds "edit_approve". MOCK cards keep the same "MOCK draft, not AI" label in the Review tab as in the Draft tab.
- **Human decision and reason:** The rule that the author cannot review their own card lives in `review()`, not only in the tab, so every future caller (export, PR 2 actions) gets it too.
- **Repository result:** [PR #11 — Review tab, approve or reject draft cards](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/11)

## 2026-11-23 — Approved cards tab for the walking skeleton (module A)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I gave Claude Code our team prompt for module A's session piece: `approved_cards(cards)` (approved only, newest first), the Approved cards tab with an empty state, and tests.
- **Output:** `decisiontrace/listing.py`, `app/tab_cards.py` and `tests/test_listing.py` (4 tests, two of them drive the tab with `AppTest`).
- **What I retained:** All of it, after reading the diff and running `uv run pytest` (61 passed). To check that the tests can fail, I let non-draft cards through the filter and two tests failed. I also ran the whole path once (draft as Alice, approve as Bob, ask, then the Approved cards tab).
- **What I changed:** MOCK cards are labelled "MOCK (not AI)" here too, like in the Draft and Review tabs.
- **Human decision and reason:** "Newest" uses the card's `created_at` (when it was drafted), because cards do not store a review time until module B's PR 2.
- **Repository result:** [PR #12 — Approved cards tab](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/12)

## 2026-11-24 — Prompt test suite for the drafter (module A, PR 2)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to build the CP2 prompt test suite for `draft_card()`: at least ten typical and edge cases including Group 11's three inputs, a runner whose checks also work for the Claude drafter, one failure-fix-re-run cycle, and a doc page.
- **Output:** `tests/prompt_suite/cases.json` (15 cases), `decisiontrace/prompt_suite.py`, `tests/test_prompt_suite.py`, `docs/prompt_test_suite.md`, two results tables, and a whole-word marker fix in `decisiontrace/drafter.py` with three drafter tests.
- **What I retained:** All of it, after reading the diff and running `uv run pytest` (89 passed, 3 xfailed). To check that the tests can fail, I put plain substring matching back and four tests failed.
- **What I changed:** Known MOCK failures (Group 11 F1 and F3) run as strict xfail instead of being left out, so the suite shows them and fails once #17 fixes them and the note is not removed.
- **Human decision and reason:** Run 1 found that "undecided" and "disagreed" were drafted as decisions. I fixed that in the MOCK even though Claude will replace it, because #21 keeps the MOCK whenever no API key is set, which is how a fresh clone runs.
- **Repository result:** this PR (module A PR 2).

## 2026-11-24 — Cited answers and sample data (module C, PR 2)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I gave Claude Code our team prompt for module C's PR 2: answer from up to three ranked approved cards and cite each by id and quote, keep "unknown" reasons as "unknown", add a table-driven set of at least eight questions, add fixed sample data with "Load sample data" and "Reset data" controls, and add a five-step demo to the README.
- **Output:** `decisiontrace/ask.py` (`rank()` and cited answers), `app/tab_ask.py`, `decisiontrace/sample_data.py`, `app/sidebar.py` (plus one call in `app/main.py`), `tests/test_ask_cases.py` (14 tests), `tests/test_sidebar.py` (2 tests) and the README demo section.
- **What I retained:** All of it, after reading the diff and running `uv run pytest` (77 passed).
- **What I changed:** The table-driven set first failed on "Did we switch to server-sent events?": the rejected SSE card was correctly skipped, but the SQLite card was cited only because its reason mentions a database "server". I added a rule that a card must share at least a third of the question's keywords, and kept the case in the table. Two user-testing sessions with students outside the team (P1, P2, 2026-11-25) then showed two more problems: "What do we use to track bugs?" cited the polling card only because both contain "use", and the long Chinese question "為什麼即時看板用 polling，不用 WebSockets？" found nothing, because its many character pairs made the one-third share too high. "use" is now ignored, the share rule became "at least two shared keywords when the question has four or more", and all four questions the participants asked are in the table.
- **Human decision and reason:** "Load sample data" replaces the saved cards and "Reset data" needs a confirmation tick, so a user-testing session always starts from the same known state without deleting cards by accident.
- **Repository result:** [PR #29 — Cited ranked answers and sample data](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/29)

## 2026-11-25 — Review guards and next-step messages (module B, PR 2)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to fix issues #18 and #19 from Group 11's review (#16): a card with no decision must not be saved or approved, and the Draft and Review tabs must tell the user the next step after Save and after Reject. Tests come from Group 11's inputs.
- **Output:** changes to `decisiontrace/review.py`, `decisiontrace/drafter.py`, `app/tab_draft.py`, `app/tab_review.py`; 5 new tests in `tests/test_review.py` and `tests/test_drafter.py`, and 2 updated drafter tests.
- **What I retained:** All of it, after reading the diff and running `uv run pytest` (66 passed). To check that the tests can fail, I broke each change once. Removing the approve guard, the Draft Save guard, or the Reject hint each made 1 test fail.
- **What I changed:** The no-decision card now uses `decision = UNKNOWN` with the old text as a warning, so `review()` checks a value, not an error string. It does not change the shared `Card` contract.
- **Human decision and reason:** The guard lives in `review()` as well as the Draft tab, so a no-decision card that is already saved (or arrives from another caller) still cannot be approved.
- **Repository result:** see the PR for #18 and #19.

## 2026-11-25 — Reason only from the decision's own sentence (module D, #17)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to fix issue #17 (Group 11 review F1): the MOCK drafter must not attach a reason from another sentence, must warn when the text has more than one decision, and the prompt suite's E1/E2 cases must pass.
- **Output:** `_reason_for()` and the multi-decision warning in `decisiontrace/drafter.py`, five tests in `tests/test_drafter.py`, the `known_failure` notes for E1/E2 removed from `tests/prompt_suite/cases.json`, run 3 of the prompt suite, and a "Revision cycle 2" section in `docs/prompt_test_suite.md`.
- **What I retained:** All of it, after reading the diff and running the tests (96 passed, 1 xfailed for T3). To check that the tests can fail, I put back "first reason sentence anywhere" and five tests failed.
- **What I changed:** The issue says "same sentence only". That would break the suite's T1/T2 cases and the walking-skeleton demo, where the reason is the next sentence ("…instead of WebSockets. Because WebSockets kept dropping…"). So the next sentence is also allowed, but only when it states no decision of its own.
- **Human decision and reason:** The rule stays narrow (own sentence or the next one) so that an unrelated "because" elsewhere in a long thread is never attached; a missing reason becomes `unknown`, which our CP1 criterion prefers to an unsupported one. After 蔡尚融's review, a reason from the next sentence gets confidence `low` and a warning, because keywords cannot tell it from an unrelated "because" (E12, E13 added as known MOCK failures).
- **Repository result:** [PR #35 — Reason only from the decision's own sentence](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/35)

## 2026-11-25 — Claude drafter behind draft_card (module D, PR 2, #21)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I gave Claude Code our module D PR 2 task and issue #21: call Claude from `draft_card()` when `ANTHROPIC_API_KEY` is set and keep the MOCK otherwise; on timeout, rate limit or invalid JSON keep the pasted text, show a retryable error and save no card; a system prompt that never invents a reason; tests with a stubbed client; a prompt card.
- **Output:** `decisiontrace/llm.py`, the shared card building in `decisiontrace/drafter.py`, `prompts/draft_card.md`, the Draft tab's error and AI label, `tests/test_llm.py` (22 tests, no network), `tests/conftest.py`, `.env.example`, `docs/PROMPT_CARD.md`, and the README status line.
- **What I retained:** All of it, after reading the diff and running the tests (118 passed, 1 xfailed). To check that the tests can fail, I removed the second try on invalid JSON and six tests failed.
- **What I changed:** Followed #21 instead of the older plan: when Claude fails, the app shows an error rather than silently falling back to the MOCK, so a MOCK card is never mistaken for a Claude card. Confidence is capped at "low" in code whenever the reason is unknown, for both drafters.
- **Human decision and reason:** Opened as a draft PR because the course API key has not arrived; the real-API run of the prompt suite and the failure → fix → re-run cycle come next.
- **Repository result:** [PR #36 — Claude drafter behind draft_card](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36) (draft)

## 2026-11-26 — Prompt fix for reversed decisions, found by the Claude run of the prompt suite (module D, #21)

- **Tool and model:** Claude Code (Claude Opus 5.5) ran the suite and proposed the case and the fix; the drafter under test was Claude (`claude-opus-5-5`) through the course API key.
- **Prompt summary:** I asked Claude Code to run module A's prompt suite against the real Claude drafter, and, for CP2, to find one failure, fix the prompt and re-run.
- **Output:** Run 4 passed 16 of 16. Claude Code compared the suite with the team's original case list and found "a decision that is later reversed" missing, so it added E11 (MongoDB in week 3, replaced by PostgreSQL in week 6). Run 5 failed E11: Claude drafted the outdated MongoDB decision with its week-3 reason, because the prompt said "draft the first decision". The fix in `prompts/draft_card.md` says to draft the decision that stands when a later message replaces it. Run 6 passed 17 of 17; E1, E2, E10 and E11 then passed two more runs each. Results: `docs/prompt_suite_results/run4_claude_before_fix.md`, `run5_claude_before_fix.md`, `run6_claude_after_fix.md`.
- **What I retained:** The E11 case, the two-sentence prompt change, the three result tables and the "Revision cycle 3" section in `docs/prompt_test_suite.md`. I also kept E10 (林彥宇's PostgreSQL input from the #36 review).
- **What I changed:** E11 gets a `known_failure.mock` note, because the keyword MOCK cannot see that "switched to" replaces a decision; it stays visible as a strict xfail.
- **Human decision and reason:** A card that presents a replaced decision as current is exactly the misleading record CP1 warns about, so the card should hold the decision that stands, and the warning still tells the reviewer that the text had more than one. The whole cycle cost about US$0.3 of the course key. After rebasing on #26 and #35, run 7 passed 19 of 19, including 蔡尚融's E12 and E13.
- **Repository result:** [PR #36 — Claude drafter behind draft_card](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36)

## 2026-11-28 — CLAUDE.md for the AI integration (module D, CP2)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to write the `CLAUDE.md` that CP2 asks for ("a new engineer can see what the AI does, what it was told to do and how it fails"), based on the CP2 page, the prompt card and the merged code.
- **Output:** `CLAUDE.md` at the repository root (what the AI does, the system prompt, how it fails, how to work in the repo), `tests/test_claude_md.py`, a README link, and two corrections in `docs/PROMPT_CARD.md`.
- **What I retained:** All of it, after reading it against the code and running `uv run pytest` (156 passed, 4 xfailed). Changing one word of the copied prompt makes the new test fail.
- **What I changed:** The system prompt is copied into `CLAUDE.md` instead of only linked, because CP2 grades the file as the system prompt; the test keeps the copy identical to `prompts/draft_card.md`, which the code sends. The prompt card's "draft only the first decision" row still described the rule from before E11, so it was corrected.
- **Human decision and reason:** One short file that points to the prompt card for details, so the two documents do not repeat each other and drift.
- **Repository result:** [PR #43 — CLAUDE.md describing the AI integration](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/43)

## 2026-12-14 — Review time on every card (module B, CP3)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to add my CP3 code PR from our team plan: record when a card was reviewed and how long the reviewer took, so the Phase 3 reviewer sessions can measure CP1 criterion 4 (median ≤ 2 min per card).
- **Output:** `reviewed_at` and `review_seconds` on `Card` (`decisiontrace/cards.py`); `review()` records both (`decisiontrace/review.py`); the Review tab times each card as the gap since the previous review, or since page load for the first card (`app/tab_review.py`); the Approved cards tab shows the review time (`app/tab_cards.py`); seven tests in `tests/test_review.py`.
- **What I retained:** All of it, after reading the diff and running `uv run pytest` (163 passed, 4 xfailed). To check that the tests can fail, I removed the line that sets `reviewed_at` (three tests failed) and the line that restarts the clock (one test failed).
- **What I changed:** The first version timed each card from when it first appeared. A self-review found that `st.tabs` renders every tab at once, so with several drafts each card's time would include all the earlier cards. Now there is one clock per session, restarted after each review. The remaining limit (the first card counts from page load) is a `shortcut:` comment, and the protocol says to reload the page when the reviewer starts. After 周廷威's Request changes, the clock is also cleared while there are no drafts, so a draft added later in the same session is not timed from the last review; one more test covers it (164 passed; without the fix it records 480 s instead of 30 s).
- **Human decision and reason:** The time is measured in code rather than with a stopwatch, so every reviewer session is timed the same way and the raw times are saved with the cards.
- **Repository result:** #45 (module B, CP3)

## 2026-12-14 — Changes after CP2 feedback

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I gave Claude Code the CP2 feedback (A1–A4, B1–B4) and asked it to fix what can still be fixed in the repository and to record the rest as Phase 3 changes.
- **Output:** the new header of `docs/design_rationale.md`, Section 1 of `AI_GUIDELINES.md`, and the `DECISIONS.md` entry "Changes after CP2 feedback".
- **What I retained:** All three, after checking the tool claims against `PROMPT_LOG.md`: every entry since 11/23 names Claude Code, and the only Codex entry is Week 3.
- **What I changed:** The worksheet and the late DECISIONS entry (B3, B4) are left as they are; the entry says so instead of rewriting them.
- **Human decision and reason:** The CP2 feedback is about records that lagged behind the work, so the fix is to record Phase 3 decisions on the day they are made.

## 2026-12-14 — CP3 evaluation protocol and analysis (module B)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to turn the CP1 §4 evaluation plan into a protocol that four of us can run the same way in 12/16–12/18, plus a raw-data sheet and code that checks the results against criteria 1–4.
- **Output:** `docs/eval/protocol.md`, the empty `docs/eval/sessions.csv`, `decisiontrace/eval_stats.py` (accuracy, median times, the "not recorded" question reported apart, timeouts as 360 s and incorrect, separation of participant medians, review acceptance and review time), 13 tests in `tests/test_eval_stats.py`, and a README row.
- **What I retained:** All of it, after `uv run pytest` (169 passed, 4 xfailed). Three deliberate breaks were each caught by tests: dropping the separation check, counting a timeout as 0 s, and removing the check on `group`/`question` values.
- **Fixed after a self-review:** a typo such as `DecisionTrace` or `q1` silently dropped the row, so the script now stops and names the row. Criterion 1 also needs at least 2 reviewers, so the report now counts them. A test path no longer depends on the working directory.
- **What I changed:** The protocol lists what we scaled down from CP1 §4 (our own repository as the artifact set, 6–8 participants, no pilot), so the report can state these as limitations. After 蔡尚融's Request changes (and 周廷威's note on #45): the two reviewers now split one batch of cards at a card id written in the protocol, so each card is reviewed once and there is one `review_cards.json`; `eval_stats` gives criterion 4 a verdict (≥ 60% approved and median ≤ 120 s, undecided below 10 cards) with tests on each side of both bars; and criterion 1 says "not decided yet" before any session instead of "not met" (173 passed, 4 xfailed; each new test failed when I moved its threshold).
- **Human decision and reason:** The numbers in the CP3 report come from this script run on the raw sheet, not from hand calculation, so anyone can re-run them.

## 2026-12-14 — CP3 report layout, appendix and evaluation draft

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to set up the CP3 report sources: who writes which section, what each section must contain according to the CP3 page, plus my own appendix of links and the method part of my evaluation section.
- **Output:** `docs/cp3_report/README.md`, `05_appendix_links.md`, `03_evaluation.md` (a draft: method, earlier evidence, limitations; the results are left empty).
- **What I retained:** All three. I checked the earlier evidence against `docs/evaluation_report.md` and `PROMPT_LOG.md` (run 7, 19 of 19, with only four cases repeated; MOCK 15 of 19).
- **What I changed:** The other sections are not created here. Each author adds their own file in their own PR, so the history shows who wrote what.
- **Human decision and reason:** The report is kept as Markdown in the repository, so every section has a PR and a reviewer.
- **Repository result:** this PR

## 2026-12-15 — Ground truth, 林彥宇's independent list (CP3 evaluation)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to list the significant decisions in our PR and issue history up to #44, with the reason each source states as a verbatim quote, for the CP3 ground truth (`docs/eval/protocol.md` §0.2). It did not see 蔡尚融's list.
- **Output:** `docs/eval/ground_truth_yanyu.md`: 11 decisions (9 with a quoted reason, 2 never recorded) and proposed Q1–Q3.
- **What I retained:** All of it. Claude Code compared every quote character for character with the sources fetched with `gh`, and searched the PRs, issues, commits, docs and CP1 for any reason for the 8000-character cap and the JSON store (none found). I read each decision and its quote and agree that the quote gives the reason for that decision.
- **What I changed:** Translated from my Chinese working draft into English for the repository.
- **Human decision and reason:** The list is kept separate from 蔡尚融's so that 周廷威 can settle the differences; neither of us saw the other's list before committing.
- **Repository result:** this PR

## 2026-12-14 — Ground truth list B for the CP3 evaluation (蔡尚融)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to write my independent ground-truth list for `docs/eval/protocol.md` section 0, step 2 (#47): every significant decision in PR #1–#44, the issues and the files on `main` at 4c5f327, with the reason each source states, quoted word for word and linked, and `not recorded` where no source gives one. It was told not to open 林彥宇's list.
- **Output:** `docs/eval/ground_truth_shangjung.md`: 37 decisions with a recorded reason (B01–B37), 4 whose reason was never recorded (N1–N4), and proposed Q1–Q3 with a second choice each.
- **What I retained:** All of it, after reading every row against its link. A script checked that each quote appears word for word in the downloaded PR and issue text or in the named file; two quotes that crossed a line break in the source were shortened.
- **What I changed:** The file is named with `shangjung` instead of my Chinese name.
- **Human decision and reason:** The three questions stay proposals; the final three are chosen after 周廷威 settles the two lists, as the protocol says.
- **Repository result:** branch `eval/ground-truth-shangjung`, committed before seeing 林彥宇's list; the PR is opened once both lists are committed.

## 2026-12-14 — Ask says why there is no answer; new sample discussion (module C, CP3, #39)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to do my CP3 code PR from our team plan: when no approved card answers, Ask should tell "waiting for review", "rejected" and "never recorded" apart, because P1 and P2 both read "No approved decision found." as "no such decision" (`docs/design_rationale.md`, finding 4); and to fix #39, the sample discussion that repeats the s-poll decision.
- **Output:** `_not_found()` in `decisiontrace/ask.py`, which reuses the matching rule of `rank()` on drafts and rejected cards and names the matching ones by id and decision only; `waiting_ids` and `rejected_ids` on `Answer`; a new `SAMPLE_DISCUSSION` (every pull request tested automatically); README steps 2 and 4; tests in `tests/test_ask.py` and `tests/test_ask_cases.py`.
- **What I retained:** All of it, after `uv run pytest` (168 passed, 4 xfailed) and three deliberate breaks: showing the reason of a named card (7 tests fail), not looking up rejected cards (3 fail), and matching drafts without the two-keyword rule (1 fails).
- **What I changed:** The first sample discussion said "GitHub Actions"; once approved, it answered "How do users log in with GitHub?" with the CI card. The discussion now shares no topic word with the sample cards, and a test checks that the new card changes no other answer in the table. After 蔡凱旭's review on #49, a card sent back to its author (`needs_author`) gets its own note instead of the "approve or reject it in the Review tab" advice, because `review()` accepts only drafts; `sent_back_ids` was added to `Answer`, and two deliberate breaks (never finding sent-back cards, or listing them as waiting again) each fail 2 tests.
- **Human decision and reason:** A card that is not approved is named but its reason is not shown, so Ask still answers only from approved cards, and the reader learns where the decision stands.
- **Repository result:** this PR (module C, CP3)

## 2026-12-15 — CP3 report PDF build (report assembly)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to prepare the report PDF build now instead of on 12/20, from the Markdown sections in `docs/cp3_report/`, in the style of our CP1 report (tectonic, the same fonts and headings). pandoc is not installed, so it converts our plain-Markdown subset itself.
- **Output:** `decisiontrace/report_build.py` (Markdown subset to LaTeX, then tectonic), `tests/test_report_build.py` (5 tests), `build/` in `.gitignore`, a "Building the PDF" paragraph in `docs/cp3_report/README.md`.
- **What I retained:** All of it. I built the PDF from the two sections that exist (Evaluation draft, Appendix) and looked at every page: headings, lists, the two tables, links and the Chinese names render; long commands wrap instead of running off the page.
- **What I changed:** The first version let an HTML line through when it followed a paragraph line; the test for it failed, and the check now runs on every line before converting. After 蔡凱旭's Request changes: a bare URL took a trailing `.` or `)` into the link (a 404 in the PDF); it now stops before `. , ; : )`, with three tests. Deliberate breaks, one at a time: removing the HTML check, the relative-link rewrite or the line breaks in code each fails 1 of 8 tests; the old URL pattern fails 3.
- **Human decision and reason:** Building on 12/15 instead of 12/20 leaves time to fix conversion problems before the hand-in day, which has no slack.

## 2026-12-17 — Manual group limited to the repository at #44 (protocol §3)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** 蔡尚融 and 周廷威 pointed out that the repository is public, so a manual participant who searches GitHub for "8000 characters" finds the ground truth files from #52 and #54, and after #55 also the questions and answers. I asked Claude Code to change `docs/eval/protocol.md` §3 as the team agreed: the manual group may only use the files at `4c5f327` and PRs and issues #1–#44, with the session runner watching and anything else noted.
- **Output:** the manual-group bullet in protocol §3, the commit id in §0.1, and the matching sentence in `docs/cp3_report/03_evaluation.md`. After 蔡尚融's review, a limitation in both files: without code search the manual times are an upper bound, which favours DecisionTrace on criterion 3.
- **What I retained:** All of it.
- **What I changed:** Nothing.
- **Human decision and reason:** The PR and issue lists stay allowed, because searching them is how people really look for a reason, and they show titles, not the answers; GitHub code search is not allowed because it searches `main`. No retrieval session had been run yet (`sessions.csv` is empty), so no result is affected.

## 2026-12-16 — Settled ground truth and the three questions (CP3 evaluation)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to compare 林彥宇's list (#52) and 蔡尚融's list (#54), check every quote in both against the sources, and draft the settled list for `docs/eval/protocol.md` §0.4 with a proposal for how many decisions to keep and which Q2 to use.
- **Output:** `docs/eval/ground_truth.md`: 20 settled decisions (S01–S20), how each difference was settled, Q1–Q3 with their correct answers and scoring.
- **What I retained:** All of it. A script checked every quote in both lists and in the settled list against the PR, issue, review and comment text fetched with `gh api` (#1–#44) and against the files at 4c5f327: G1–G9 and B01–B37 all match.
- **What I changed:** Nothing in the text. The two choices were mine: 20 decisions rather than 11 or 41, and S12 (issue #16) as Q2 rather than S07.
- **Human decision and reason:** 20 cards keep each of the two reviewers at about 10, inside the 25-minute review session (protocol §2). For Q2, both S12 and S07 were decided in an issue thread, but S07's answer can be guessed without looking and S12's cannot.
- **Repository result:** this PR

## 2026-12-14 — MOCK drops the chat speaker's name from the decision (module D, #38)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to fix #38: the MOCK copied "Bob:" into the decision; drop a leading speaker label from the decision and reason, keep the verbatim quote unchanged, and test it with the sample-discussion input.
- **Output:** `drop_speaker()` in `decisiontrace/drafter.py`, applied in `_mock_fields()`; a new test with the #38 input and a parametrized test of `drop_speaker()`; `test_english_discussion` updated.
- **What I retained:** All of it, after reading the diff and running `uv run pytest` (165 passed, 4 xfailed); the MOCK prompt suite is unchanged at 15 of 19. Removing the call from the decision fails 2 tests.
- **What I changed:** The first label pattern allowed any 20 characters before a colon, which would have cut "Our reason is simple:" from a reason. It is now at most two words of letters, and a label that is itself a marker ("Agreed:", "Decided:") stays.
- **Human decision and reason:** The quote keeps the label, so it is still word for word in the pasted text and `check_quote()` passes; only the fields a reviewer reads as the decision and reason change. After 周廷威's review (Request changes on #51), a label is removed only when two or more lines start with one (a chat log): a single labelled line such as `登入方式：…` or `SSE: …` is a topic, and removing it made Ask unable to find the card. His two inputs and the Ask lookup are now tests; treating every text as a chat log fails 3 of them.
- **Repository result:** [PR #51 — drop the chat speaker's name from the MOCK's decision](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/51)

## 2026-12-14 — Claude error messages say whether it was a timeout, a missing key or a used-up quota (module D, CP3)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** From the CP3 plan (module D code PR): when Claude fails, the error must say whether it was a timeout, no working key, or a used-up quota. I asked Claude Code to check how the current Anthropic SDK reports each case and to tell them apart in `llm.py`.
- **Output:** a `kind` on `llm.DraftError`; `_status_error()` and `_is_quota()` in `decisiontrace/llm.py`; 12 cases in `tests/test_llm.py` plus a Draft-tab test for the quota message; updated failure tables in `docs/PROMPT_CARD.md` and `CLAUDE.md`.
- **What I retained:** All of it, after `uv run pytest` (172 passed, 4 xfailed). Making `_is_quota()` always false fails 5 tests.
- **What I changed:** Claude Code found that two spend-limit errors in `anthropic` 2.14 (`ContractSpendLimitReachedError`, `EnforcedSpendLimitReachedError`) are subclasses of `RateLimitError`, so the old code would have told a user with no credit left to "wait a minute"; quota is now checked first. A 400 whose message says "credit balance" also counts as quota; any other 400 does not (tested).
- **Human decision and reason:** A used-up quota gets its own message saying that retrying will not help, because the course key has a fixed budget and the fix is a person (the key's owner) or the MOCK, not waiting.
- **Repository result:** [PR #51](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/51)

## 2026-12-17 — Drafting the 20 review-task cards with Claude (module D, CP3 evaluation)

- **Tool and model:** Claude Code (Claude Opus 5.5) prepared the inputs and ran the drafts; the cards themselves were drafted by our app's Claude drafter (`claude-opus-5-5`, course key).
- **Prompt summary:** I asked Claude Code to draft one card per settled decision in `docs/eval/ground_truth.md` (#55), pasting each decision's source as protocol §0.5 says, and to fill in protocol §2.
- **Output:** 20 cards (`docs/eval/drafted_cards.json`), the pasted text and source of each (`docs/eval/draft_inputs.json`), the card count and R1/R2 cut point in `docs/eval/protocol.md` §2, a note row in `docs/eval/sessions.csv` (2.0 minutes), and a DECISIONS.md entry.
- **What I retained:** All of it. The pasted texts were checked to contain each decision's ground-truth quote (or cited passage for S10, S11) and to be all different.
- **What I changed:** Pasting whole PR descriptions gave the same input for decisions that share a source (#8, #36), so each input is the section that holds its decision (DECISIONS.md, 2026-12-17). No card was edited after drafting.
- **Human decision and reason:** The cards are left exactly as Claude drafted them, because how many of them outside reviewers accept, and how fast, is what criterion 4 measures.
- **Repository result:** [PR #61 — the 20 review-task cards and protocol §2](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/61)

## 2026-12-17 — Evaluation section: settled questions and further tests

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to fill in the parts of `docs/cp3_report/03_evaluation.md` that do not depend on session data: the settled ground truth and the three questions from #55, the scoring rules, and "What we would test with more time".
- **Output:** the Ground truth, Scoring and Cards bullets in Method, the status line, and the three paragraphs of "What we would test with more time".
- **What I retained:** All of it. The questions, the 20 decisions and the scoring rules are copied from `docs/eval/ground_truth.md` in #55. The first build put a continuation paragraph inside the Q3 item; that sentence moved into the Ground truth bullet, and Scoring became its own bullet. Both pages of the built PDF were checked.
- **What I changed:** After 周廷威's review: Q1 and Q2 also name the places where their answers are repeated (a PR #9 comment; `docs/prompt_test_suite.md` and `tests/prompt_suite/cases.json`), as #55 does.
- **After #61:** the Cards bullet says each card was drafted from the part of its source that holds the decision (`draft_inputs.json`), as 周廷威 suggested; "What did not work" records that five of the 20 drafts are about another decision from the same input, including Q2's row; a limitation says the inputs were chosen by someone who knew the ground truth.
- **Human decision and reason:** Results stay empty until `eval_stats` runs on the real sessions; no number is written before then.
- **Repository result:** this PR

## 2026-12-17 — Atomic save, auto-refresh, two people on one network (module A, CP3)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to do my CP3 code PR from our team plan: make saving `data/cards.json` atomic, refresh the Review and Approved cards tabs on their own, and let two people use one running app from two laptops on the same network.
- **Output:** `decisiontrace/store.py` (temporary file + `os.replace`, one lock around every load-change-save, new `update()` that re-reads the card before changing it); `app/tab_review.py` and `app/tab_cards.py` (the card lists are `st.fragment(run_every=3)`; a review is saved through `store.update()`, and a card reviewed in another browser meanwhile is reported, not overwritten; the last review result stays until the next review, an error under its card); the README section "Two people on one network"; 6 tests in `tests/test_store.py` and 3 in `tests/test_review.py`.
- **What I retained:** All of it, after `uv run pytest` (210 passed, 4 xfailed) and five deliberate breaks, each caught by a test: no lock (1 test fails, 10 of 10 runs; with the lock it passed 20 of 20), writing the file in place (2 fail), no `chmod` (1 fails), the tab saving its own stale copy as before (1 fails), and clearing the result message on refresh (1 fails). I also ran the app and opened it from two browser sessions through the Network URL: a draft loaded in one appeared in the other's Review tab within 5 s, an approval appeared in the other's Approved cards, a half-typed reviewer name survived the refresh, and an Ask answer stayed on screen.
- **What I changed:** The first version showed review errors under the card; the 3-second refresh cleared them before they could be read, so the last result is now kept until the next review: an error under its card, a success or "already reviewed" at the top of the list. A first test had two app sessions approve the same card one after the other, but the second session's rerun already drops the reviewed card, so the test now puts the other reviewer's save between loading and saving, which is the case the lock protects.
- **Human decision and reason:** Only the Review and Approved cards lists refresh. A full-page refresh would clear an Ask answer (shown only after the click) and could interrupt someone typing in the Draft tab.
- **Repository result:** this PR (module A, CP3)

## 2026-12-19 — CP3 report, Technical section (蔡凱旭)

- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to draft `docs/cp3_report/01_technical.md` as the CP3 plan and the CP3 page ask: what we built, the architecture, the key decisions, why one prompt and not prompt + context, a workflow or an agent, what the model and the code decide, and what users see when the AI is wrong, slow or unavailable, with a link behind every claim.
- **Output:** the section, about 1,700 words, in the report's plain-Markdown subset.
- **What I retained:** All of it after checking each number against the repository (`uv run pytest` on `main`, run 7 of the prompt suite, the five off-target cards in `draft_inputs.json`) and building it with `report_build --tex-only`.
- **What I changed:** The first draft said "226 tests"; there are 230 (226 passed, 4 expected failures). A row that put Ask's matching under "decided by a person" was moved to "decided by our code". After 林彥宇's Request changes on #62, three sources were corrected: two rows had cited DECISIONS.md, which has no entry for those decisions (only #8, and #36 with issue #21), and the removed-reason check came from #36, not #51. The "two people on one network" limit was dropped while #59 is not merged.
- **Human decision and reason:** The section states plainly that code cannot catch a real quote that supports another decision, with the five cards from our own evaluation as the example, because that is what the review step exists for.
- **Repository result:** [PR #62 — Technical section draft](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/62)

## 2026-12-19 — Review and retrieval session records
- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to record the review session (R1, R2) and two retrieval sessions (S01, S02) as they happened, to apply the Scoring rules in `docs/eval/ground_truth.md` to the six answers, and, after 蔡尚融's Request changes on #63, to record how the evaluation was scaled down.
- **Output:** `docs/eval/review_cards.json` (the app's own file, copied unchanged), the note and session rows in `docs/eval/sessions.csv`, the DECISIONS.md entry "The CP3 evaluation runs smaller than protocol §1–§3", a bullet in the protocol's "What we scaled down", and a fix to `tests/test_eval_stats.py`, which assumed the committed sheet was empty.
- **What I retained:** All of it. Claude Code first proposed six scores with a reason for each; I then scored the six answers myself without its table, and my scores are the same. The recorded scores are mine.
- **What I changed:** Nothing in the data. The times and answers are as I wrote them down during the sessions.
- **Human decision and reason:** 林彥宇 decided to run one retrieval participant per group and to score the answers himself, for lack of time; both are deviations from the protocol and are written down where the data is.
- **Repository result:** #63

## 2026-12-19 — Evaluation section: results of the 12/19 sessions
- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to write the Results and "What did not work" of `docs/cp3_report/03_evaluation.md` from the `eval_stats` output on `main` after #63, and to mention that S11 and S16 were approved (蔡尚融's note on #63).
- **Output:** the Results section (review task, retrieval table, criteria table), two items in "What did not work", and three limitations (participants, scoring, reviewers' instructions); the Method sentence on scoring now says what was actually done.
- **What I retained:** All of it. Every number comes from `eval_stats`, `review_cards.json`, `sessions.csv` or `draft_inputs.json`; the split of approved cards into the 15 right-decision and 5 other-decision drafts uses #61's list of five.
- **What I changed:** Nothing.
- **Human decision and reason:** Criterion 3 is reported as printed by `eval_stats` but marked "not evidence", because D1 was fast only by answering "not recorded"; criterion 5 stays "not decided yet" until the audit is done.
- **Repository result:** this PR

## 2026-12-19 — Unsupported-reason audit recorded
- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to list the 5 approved cards for the audit (protocol §4), and, once 周廷威 and I had each judged them on our own, to write `docs/eval/audit.md` and update criterion 5 in the Evaluation.
- **Output:** `docs/eval/audit.md` and the criterion 5 row in `docs/cp3_report/03_evaluation.md`.
- **What I retained:** All of it. The judgments are mine and 周廷威's; Claude Code gave no opinion on the cards before we judged them.
- **What I changed:** Nothing.
- **Human decision and reason:** 周廷威's "yes" answers are recorded as `ok`, and the file says so.
- **Repository result:** this PR

## 2026-12-20 — Prompt suite on the demo commit, fresh-clone record, README status for CP3 (蔡凱旭)

- **Tool and model:** Claude Code (Claude Opus 5.5); the drafter under test was Claude (`claude-opus-5-5`, course key).
- **Prompt summary:** I asked Claude Code to run the prompt suite with Claude on `cp3-demo`, do the fresh-clone test the CP3 plan gives me (following only the README, in a new folder, without a key), and update the README status line and the report's placeholders with the real numbers.
- **Output:** `docs/prompt_suite_results/run8_claude_cp3.md` (19 of 19), `docs/fresh_clone_cp3.md`, the README "Current status" line, and updates in `01_technical.md` (test counts, #59's shared app, run 8), `03_evaluation.md` (run 8), `prompt_test_suite.md`, `PROMPT_CARD.md` and `CLAUDE.md`.
- **What I retained:** All of it. Every number comes from the commands run on 12/20: `uv run pytest` 235 passed, 4 xfailed; run 8 19 of 19; MOCK 15 of 19.
- **What I changed:** The fresh-clone record first said port 8611 was used "because another app was already on 8501"; that was not checked, so it now says the port was chosen to avoid a clash. The record says the main task was driven with `AppTest`, not by a person in a browser.
- **Human decision and reason:** Run 8 is one run, and the record says so; the fresh-clone test lists what it did not cover (two laptops, Claude on the clone) instead of implying it did.
- **Repository result:** [PR #67 — prompt suite on cp3-demo, fresh-clone record, README status](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/67)

## 2026-12-20 — Design section (周廷威)
- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to draft `docs/cp3_report/02_design.md` from the repository (design_rationale.md, CP1, issue #16, DECISIONS.md, the PRs behind each design choice and the 12/19 results in `03_evaluation.md`), with a link behind every claim and in the style of the Technical and Evaluation sections, and to check it with `report_build --tex-only`.
- **Output:** `docs/cp3_report/02_design.md`: UX decisions and what shaped them, what the user tests taught us, what changed in Phase 3, what the 12/19 sessions mean for the design, and what we would change next.
- **What I retained:** All of it, after checking the claims against design_rationale.md, the reviews on #49 and PRs #26, #45, #51 and #59.
- **What I changed:** The two-people row now says the shared app was tested with two browser sessions, not yet on two laptops, as #67 states in Technical and the README.
- **Human decision and reason:** The section names the three user-test findings that were not built (editing a draft, a reason on Reject, conflict flags) and says that the review step did not catch the drafting errors on 12/19, instead of listing only what worked.

## 2026-12-20 — CP3 report, Team process section (蔡尚融)
- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to draft `docs/cp3_report/04_team_process.md` as the CP3 page asks (how we worked, who did what including who wrote which part of the report, what went well and what did not, three things we would do differently), from the PR history, review states, `DECISIONS.md`, `docs/merge_day.md` and the `cp3-demo` tag, with a link behind every claim.
- **Output:** the section, about 1,400 words, with places left for each member's paragraph, the Design PR number and the contributor graph.
- **What I retained:** All of it for now. Claude Code checked its own claims against `gh pr list` (then 55 merged PRs, 3 without approval, Request changes on 11 of 21 Phase 3 PRs) and `git log 4c5f327..cp3-demo`, and corrected three of them before this commit: "every merged PR was reviewed" (#9–#11 were not approved), the merge-day conflicts, and a sentence saying every member drafted their section with Claude Code, which is not recorded.
- **What I changed:** My own paragraph was also drafted by Claude Code from the PR record; I checked it and kept it. After 林彥宇's Request changes on #68: his row now lists #47, #63 and #64 as revision cycles; #62 was removed from 蔡凱旭's row and from "What went well", because the fix (08e5080, 22:17:10) was pushed before the Request changes (22:17:35); the PR counts now cover #1 to #66 (53 of 56 merged PRs approved, Request changes on 11 of 22 in Phase 3). In "What went well", 蔡尚融's Request changes on #63 replaces the #62 example. The other three members' paragraphs were written by them and pasted in as sent; three sentences in 林彥宇's and one in 蔡凱旭's were then reworded by their authors after I pointed out that they did not match the record (one tag, not two; two steward turns in Phases 1–2; the fresh-clone main task was scripted).
- **Human decision and reason:** #59 is reported as a review that changed nothing (蔡凱旭 withdrew his Request changes), not as a full revision cycle, because the code did not change between the two reviews.
- **Repository result:** this PR

## 2026-12-20 — Report build: tall screenshots fit on the page
- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** Building the full report after #68, the first screenshot in the Technical section ran 79 pt past the bottom of page 5 and its caption moved to page 6. I asked Claude Code to fix the build.
- **Output:** `decisiontrace/report_build.py` limits an image to 0.7 of the text height as well as 0.9 of the width (aspect ratio kept); one test in `tests/test_report_build.py`.
- **What I retained:** All of it. The rebuilt PDF has no overfull box, and page 5 shows the screenshot with its caption.
- **What I changed:** Nothing.
- **Human decision and reason:** 0.7 of the text height leaves room for a two-line caption under the tallest screenshot we have.
- **Repository result:** this PR

## 2026-12-20 — Report: contributor graph; arrows in bold and italic text
- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked Claude Code to take the contributor-graph screenshot, put it in the Team process section and build the final PDF. Checking every page, it found that "→" was missing in 7 places (Helvetica Neue Bold and Italic have no arrow glyph), and fixed the build.
- **Output:** `docs/cp3_report/img/contributor_graph.jpg` and its paragraph in `04_team_process.md`; `decisiontrace/report_build.py` writes "→" as a math arrow; one test.
- **What I retained:** All of it. The rebuilt 18-page PDF has no missing character and no overfull box; I looked at every page.
- **What I changed:** Nothing.
- **Human decision and reason:** The screenshot is dated 2026-12-20 in the text; if the report is handed in on another day, it is taken again.
- **Repository result:** this PR

## 2026-12-20 — CP3 report: last fixes before hand-in
- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I asked a Claude Code subagent to grade the CP3 submission strictly against the CP3 page, then asked Claude Code to fix what it found in the report and DECISIONS.md.
- **Output:** Technical: "two people" sentence now says browser sessions, as tested; Design and Evaluation: "draft" status removed; Evaluation 3.4 renamed to include run 8; Team process: 蔡尚融's revision cycle linked as #68 with its times, the report-authors table links #68, the Request changes count says on how many the PR changed afterwards, and two commit ids point at `main`; DECISIONS.md: current steward, and an entry recording four Phase 3 decisions from their PRs (#45, #49, #51, #56), dated as recorded.
- **What I retained:** All of it. Every number and time was checked against GitHub (`gh pr view`, `git log`).
- **What I changed:** I did not add a sentence about how the sections were written; each section's PR and this log already say it. I removed the appendix section "Fixes after the Final Presentation": the CP3 page asks to list fixes only if there are any after 12/21.
- **Human decision and reason:** The four DECISIONS.md decisions are recorded on 12/20 with the PR and merge date they were made in, not backdated.
- **Repository result:** this PR

## 2026-12-20 — Team process: #68 marked as after Phase 3
- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** I passed on 蔡尚融's note on #73 (the report defines Phase 3 as #45–#66, but his row cites #68) and asked Claude Code to fix it.
- **Output:** One cell in the Team process table now reads "#68 (after Phase 3)".
- **What I retained:** All of it.
- **What I changed:** Nothing.
- **Human decision and reason:** Keep the Phase 3 range #45–#66 as defined and label #68, rather than widen the range and recount every number.
- **Repository result:** this PR

## 2026-12-20 — Team process: #70 marked as after Phase 3
- **Tool and model:** Claude Code (Claude Opus 5.5)
- **Prompt summary:** While reviewing #74, Claude Code pointed out that my paragraph in Team process ("In our own words") lists #70 under Phase 3, which the report defines as #45–#66; I asked it to fix it the same way as #74.
- **Output:** My paragraph now reads "wrote the Design section (#70, after Phase 3)".
- **What I retained:** All of it.
- **What I changed:** Nothing.
- **Human decision and reason:** Label #70 rather than widen the Phase 3 range, the same choice as #74, so no count changes.
- **Repository result:** this PR
