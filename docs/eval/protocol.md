# CP3 evaluation protocol

This is how every CP3 session is run, so that four of us run it the same way. It follows the CP1 §4 plan, scaled down to the time left before the Final Presentation (12/21). **What we scaled down** is listed at the end, and the report repeats it under limitations.

**The question we test:** can someone who was not in a project answer "why did the team choose X?" faster with DecisionTrace than by searching the project's GitHub history, and with accuracy at least as good? And is reviewing the AI-drafted cards cheap enough (CP1 §4, criteria 1–5)?

## 0. Before any session (12/15)

1. **Artifact set:** this repository's own history, i.e. the PR descriptions and comments, issues and commits up to #44 (commit `4c5f327`). All four of us agree to use it.
2. **Ground truth:** 林彥宇 and 蔡尚融 each list, **independently and without comparing**, the significant decisions in that history and the reason each source states, with a quote and a link. 周廷威 settles any disagreement. Decisions whose reason was never written down are marked `not recorded`.
3. **Questions:** three "why" questions taken from the ground truth:
   - Q1: the answer is in a PR description or comment.
   - Q2: the answer is in an issue or a review thread.
   - Q3: the reason was never recorded (correct answer: "not recorded").

   For each question, also note whether the answer appears in `DECISIONS.md`.
4. Commit `docs/eval/ground_truth.md` (both lists, the settled list, the three questions and their correct answers) **before any card is drafted**. After that, neither the ground truth nor the questions change.
5. **Cards:** 蔡凱旭 pastes the source threads, one per decision, into the Draft tab **with the course API key set**, so Claude drafts the cards. He records the time this takes as `notes` in `sessions.csv`. The drafts are **not** reviewed by a team member. When he is done, he writes in section 2 below how many cards there are and the id of the last card R1 reviews.

## 1. Participants

- **Who:** NYCU students outside the team who have done at least one multi-week team software project and have **never seen this repository**. P1 and P2 from CP2 are excluded, as is anyone who has seen our sample cards.
- **How many:** each of us recruits 2, for 8 in total. 2 of them are reviewers, at least 6 do the retrieval task (at least 3 per group). Anyone who reviewed cards does not take the retrieval task, because the cards give away the answers.
- **Consent (read out at the start):** "This takes about 25 minutes. We time how long you take to find answers. We record a code (R1, M1, D1…), never your name. You can stop at any time." Do not record names in the repository.

## 2. Review task (runs first, 12/16)

The two reviewers **split one batch** of cards: each card is reviewed once, by R1 or by R2, in the same `data/cards.json`. A card that R1 approves or rejects is no longer a draft, so R2 could not review it again.

- Number of cards: **20**, one per settled decision S01–S20, drafted by Claude (`claude-opus-5-5`) on 2026-12-17 in 2.0 minutes. The cards are in [`drafted_cards.json`](drafted_cards.json); what was pasted for each one, and from where, is in [`draft_inputs.json`](draft_inputs.json).
- R1 reviews from the top down to and including card id: **`2b45ddf3`** (S10, the 10th card); R2 reviews the rest, starting at `f297fb76` (S11). The Review tab lists drafts in file order, S01 first.
- Before the first reviewer sits down, copy `docs/eval/drafted_cards.json` to `data/cards.json` (the store is not in git), and do not draft or load sample data in that copy.
- Allow about 1 minute per card. If a half has more than 15 cards, tell that reviewer the session takes about 40 minutes instead of 25.

1. Start the app from `main`, with #45 merged so that review time is recorded. Use the drafted cards from step 0.5 (`drafted_cards.json`, copied to `data/cards.json`).
2. **Reload the browser page when the reviewer sits down** (R1, and again for R2). The review timer (#45) starts at page load. After that, each card's time is the gap since the previous Approve or Reject. The reviewer works **top to bottom, one card at a time**, reading the card and its quote and then approving or rejecting it. R1 stops after the card id above; R2 starts at the card after it, which is then at the top of the list.
3. Do not help, and do not say whether a card is right.
4. After R2 has finished (not after each reviewer), copy `data/cards.json` to `docs/eval/review_cards.json`. Review time, reviewer and decision are already in each card, and `eval_stats` reads this one file.
5. The cards the reviewers approved form the decision log for the retrieval task. Do not add or fix any cards.

## 3. Retrieval task (12/16–12/18)

1. Assign the group by coin flip at the start of the session, alternating so that both groups end up with at least 3 people:
   - **manual:** this repository as it was at #44, and nothing else. The repository is public, and everything after #44 (the ground truth files, the settled questions, #45 onward) gives the answers away. Allowed:
     - the files at commit `4c5f327` (the merge of #44), opened at https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/tree/4c5f327, including `DECISIONS.md`, `docs/` and the commit history from there;
     - pull requests and issues #1–#44, with their comments and reviews. The PR and issue lists and their search may be used to find them, but only #1–#44 may be opened.

     Not allowed: GitHub code search and the search box at the top (they search `main`, where the ground truth is), the `main` branch, PRs and issues from #45 on, and anything outside GitHub. **The person running the session sits beside the participant and watches the screen.** If the participant opens anything else, write what was opened in that question's `notes` and keep the row.
   - **DecisionTrace:** the app's Ask and Approved cards tabs only, loaded with the reviewed cards.
2. Read Q1, Q2 and Q3 aloud one at a time and start a stopwatch. "Not recorded" is always an allowed answer. Each question is capped at **6 minutes**: at 6:00, stop and record `timed_out = yes`.
3. Write each answer down word for word.
4. **Fill in `docs/eval/sessions.csv` during the session**, one row per question. Leave `correct` and `scorer` empty.
5. Scoring is partly blind: someone who did not run the session scores it against the ground truth, without being told the group. The CSV has a `group` column, so the scorer works from a copy without that column. Then fill in `correct` (`yes`/`no`) and `scorer`.

`sessions.csv` columns: `session` (e.g. S01), `date`, `run_by` (team member), `participant` (code), `group` (`manual`/`decisiontrace`), `question` (`Q1`–`Q3`), `seconds`, `timed_out` (`yes` or empty), `answer`, `correct`, `scorer`, `drafter` (`claude-opus-5-5` for the cards used), `notes`.

**Rule: never add or change a time or an answer after the session.** If something went wrong (an interruption, a misread question), write it in `notes` and keep the row. The report counts it as it is.

## 4. Unsupported-reason audit (12/19, criterion 5)

林彥宇 and 周廷威 each check every approved card on their own: is the reason really stated by its quote, and does it belong to this decision? Each writes `ok` or `unsupported` per card in `docs/eval/audit.md`. We report how often the two agree. Disagreements are settled by 蔡尚融.

## 5. Results

```sh
uv run python -m decisiontrace.eval_stats docs/eval/sessions.csv --cards docs/eval/review_cards.json
```

This prints accuracy, median times, the Q3 results and whether criteria 1–4 are met, not met, or not decided yet. Criterion 4 is met when at least 60% of the reviewed cards are approved and their median review time is at most 120 s; with fewer than 10 reviewed cards it stays "not decided yet" and only the counts are reported. Criterion 5 comes from the audit. The report quotes this output, including criteria that are not met.

## What we scaled down from CP1 §4, and what it means

- **Artifact set:** our own repository instead of another past project, because there was no time to get consent from another team. Participants could in principle find answers that we wrote in our own style.
- **Participants:** 6–8 recruited through our own contacts, in 3 days. That is too few to rule out differences between individuals, so CP1 also requires that every DecisionTrace participant is faster than every manual participant.
- **Reviewers:** outside reviewers lack a teammate's context, so the review task measures whether a card can be checked against its quote, not full team review.
- **Manual group without code search:** the repository is public and later commits hold the answers, so the manual group uses only the files at `4c5f327` and PRs and issues #1–#44, without GitHub code search. A real newcomer could use code search, so the manual times are an upper bound, and this favours DecisionTrace on criterion 3.
- **What we actually ran (12/19, DECISIONS.md):** one retrieval participant per group instead of at least three, so criteria 1–3 cannot be decided from these sessions; scoring by the session runner with Claude Code applying the Scoring rules, not blind and not by another member; and reviewers and participants from this course, who said they had not seen this repository.
- **Pilot:** there is no separate pilot session. The first session counts, and any problem goes in `notes`.
