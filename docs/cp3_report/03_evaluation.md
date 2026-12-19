# Evaluation

Author: 林彥宇. Results are from the sessions of 12/19. The prompt-suite run on the demo commit (run 8) is under "Prompt suite on the demo commit, and evidence from before CP3".

## The claim we test

Our problem (CP1): in a student team, the reason behind a technical decision lives in a chat or a PR thread, and a late joiner or the person who takes over cannot find it. In CP1, R1 spent about 1.5 hours looking for why timestamps were stored as text. DecisionTrace claims two things:

1. Someone who was not in the project can answer "why did the team choose X?" **faster** from an approved decision log than from the raw history, and **no less accurately** (CP1 §4, criteria 1–3).
2. Keeping that log is **cheap enough**: reviewers accept most AI-drafted cards, at a median of 2 minutes or less per card (criterion 4). And **no approved card carries a reason that its quote does not support** (criterion 5, a hard rule).

## Method

The full protocol is in [`docs/eval/protocol.md`](../eval/protocol.md). In short:

- **Artifact set:** this repository's history up to PR #44.
- **Ground truth:** two members each listed the decisions in that history independently (11 and 41 decisions, #52 and #54), and a third settled them into 20 decisions, 2 of them with no recorded reason ([`docs/eval/ground_truth.md`](../eval/ground_truth.md), #55). The list and the three questions were committed before any card was drafted. None of the three answers is in `DECISIONS.md`:
  - Q1: Why did the team build DecisionTrace with Streamlit? (answered in the PR #8 description, and repeated in a PR #9 comment)
  - Q2: Why was Group 11's finding that "because …" ends up in the Alternatives field (F3) not fixed in the keyword MOCK drafter? (decided in an issue #16 comment; at 4c5f327 the reason is also in `docs/prompt_test_suite.md` and `tests/prompt_suite/cases.json`, so the manual group can find it without opening the issue)
  - Q3: Why does the Draft tab cut the pasted text at 8000 characters? (never recorded; the correct answer is "not recorded")
- **Scoring:** Q1 is correct if it gives either main point of the PR #8 reason, Q2 if it says the MOCK was about to be replaced by Claude, and Q3 only if it says the reason was not recorded; a guessed reason is wrong.
- **Cards:** one per settled decision (20 cards), drafted by Claude (`claude-opus-5-5`) from the part of its source that holds the decision (a PR or issue section, or the linked comment; every pasted text is in [`docs/eval/draft_inputs.json`](../eval/draft_inputs.json), #61), and reviewed by two outside reviewers, not by us. The two split one batch, so each card is reviewed once. Review time is recorded by the app (#45).
- **Retrieval task:** students outside the team are assigned by coin flip to a **manual** group (GitHub, limited to the repository as it was at #44, with the session runner watching, because later commits contain the answers) or a **DecisionTrace** group (Ask and Approved cards only). Each question is capped at 6 minutes; a timeout counts as 360 s and as incorrect. The protocol has answers scored against the ground truth by a member who did not run the session; in the two sessions we ran, the session runner scored them (see Limitations).
- **Analysis:** `uv run python -m decisiontrace.eval_stats docs/eval/sessions.csv --cards docs/eval/review_cards.json`. Every number below comes from this command.

## Results

We ran much less than planned: two reviewers, and **one retrieval participant per group** (DECISIONS.md, 2026-12-19). The numbers below describe what happened in these sessions; with one person per group they cannot show whether DecisionTrace is faster or more accurate than searching GitHub.

**Review task** (`docs/eval/review_cards.json`). Two reviewers from outside the team each reviewed 10 of the 20 Claude-drafted cards:

- 5 of 20 approved (25%): R1 approved 1 of 10, R2 4 of 10.
- Median review time 4.5 s per card. R1 spent 34 s and 30 s on the first two cards and 3–7 s on each later one; R2 spent 40 s on the first card and 3–6 s on each later one.
- Of the 15 drafts about the ground-truth decision, 3 were approved (S06, S19, S20) and 12 rejected, including S01 (Q1's answer).
- Of the 5 drafts about another decision from the same input (see "What did not work"), 2 were approved: S11 and S16. Neither carried a "more than one decision" warning.

**Retrieval task** (`docs/eval/sessions.csv`, S01 and S02):

| | manual (M1) | DecisionTrace (D1) |
| --- | --- | --- |
| Participants | 1 | 1 |
| Accuracy on Q1, Q2 | 2 of 2 | 0 of 2 |
| Time per question (s) | Q1 169, Q2 192, Q3 309 | Q1 25, Q2 11, Q3 8 |
| Median time on Q1, Q2 (s) | 180.5 | 18 |
| Q3 ("not recorded") correct | yes | yes |

M1 found both recorded reasons in PR #8 and the issue #16 thread, and said correctly that no reason for the 8000-character cap was recorded. D1 answered "no recorded reason" to all three questions within 25 s. For Q1 and Q2 that is wrong: the approved cards held neither answer, because S01 was rejected in the review task and S12 had been drafted about Group 11's F1 instead of F3 (and was rejected too).

| Criterion (CP1 §4) | Result (`eval_stats`) | Evidence |
| --- | --- | --- |
| 1. ≥ 3 participants per group, ≥ 2 reviewers | **not met** | 1 participant per group; 2 reviewers (`eval_stats` prints 3, because R1 typed the first name as full-width "Ｒ１") |
| 2. DecisionTrace ≥ 80% correct, not lower than manual | **not met** | DecisionTrace 0 of 2, manual 2 of 2 |
| 3. Median ≥ 30% lower, and every DecisionTrace participant faster than every manual participant | printed as **met**, but **not evidence** | D1 was faster only because answering "not recorded" takes seconds; both of those answers were wrong |
| 4. ≥ 60% of AI cards accepted, median ≤ 2 min per card | **not met** | 25% approved; median 4.5 s |
| 5. No approved card with an unsupported reason | **met** | 林彥宇 and 周廷威 each marked all 5 approved cards `ok`, agreeing on 5 of 5 ([`audit.md`](../eval/audit.md)); two of the five (S11, S16) are about another decision than the ground truth names, which this check does not cover |

## Prompt suite on the demo commit, and evidence from before CP3

- **Prompt test suite:** Claude passed 19 of 19 cases in run 7 (2026-11-26), but only E1, E2, E10 and E11 were repeated. **On the final version, the `cp3-demo` commit, Claude passed 19 of 19 again** ([run 8](../prompt_suite_results/run8_claude_cp3.md), 2026-12-20, one run); the keyword MOCK passes 15 of 19.
- **Cross-team review (Group 11, #16) and two user tests (P1, P2, 2026-11-25), all with the MOCK:**
  - Both participants rejected the card whose reason belonged to another decision.
  - Both misread "No approved decision found." as "there is no such decision".

  These show that the review step can work. They are not outcome evidence: there was no timing, the participants were friendly, and the drafter was not Claude.

## What did not work

- **Five of the 20 drafts are about another decision from the same input** (#61, before any review): S10 was drafted as "add a Draft tab", S11 as "set up the project with uv", S12 as the fix for Group 11's F1 instead of F3, S16 as "allow the reason from the next sentence" instead of marking it `low`, and S17 as "call Claude when the key is set". Each input holds more than one decision, and the drafter drafts only one. Three of the five (S10, S12, S17) carry the warning that the text states more than one decision; S11 and S16 carry none, so a reviewer gets no hint. S12 is the row behind Q2, so its answer is not in the drafted cards. The cards were not re-drafted, because protocol §2.5 fixes the batch before review.

- **A fast "no" looked like success.** D1 answered every question in under 30 s, and `eval_stats` printed criterion 3 as met. But two of those answers were wrong: the log said "no record" because the cards that held the answers had been rejected or drafted about another decision. An empty answer from DecisionTrace means "not in the approved cards", not "never decided", and in this run the difference decided the result.
- **The review step filtered the wrong way.** Reviewers rejected 12 of the 15 drafts about the right decision and approved 2 of the 5 about another one. At 3–7 s on most cards, they probably did not compare each quote with its decision, which is the one check code cannot do (Technical section). The review step is where our design puts the human, and in this run it did not catch the drafting errors.

## Limitations

- **Artifact set:** our own repository, not another team's project as CP1 planned.
- **Participants:** one per group in the retrieval task and two reviewers, all students taking this course who said they had not seen this repository (DECISIONS.md, 2026-12-19). One person per group can show what happened, not whether the tool is faster or more accurate.
- **Scoring:** by the session runner (林彥宇), not blind and not another member as protocol §3.5 asks. Claude Code had proposed the same six scores before he scored them, so his scoring is not an independent check.
- **Reviewers:** outside reviewers lack a teammate's context.
- **Review time:** the app times each card as the gap since the previous Approve or Reject; the first card counts from page load, so the page is reloaded when each reviewer sits down (#45).
- **Manual group without code search:** later commits in our public repository contain the answers, so the manual group could only use the repository as it was at #44, without GitHub code search. A real newcomer could search, so the manual times are an upper bound, which favours DecisionTrace on criterion 3.
- **Inputs chosen by us:** 蔡凱旭, who knew the ground truth, chose which part of each source to paste (#61). A reviewer sees only the card, not the input, but the choice shaped what Claude saw.
- **Reviewers' instructions differed:** R2's written instructions added "read all three fields before deciding"; R1's did not.
- **Pilot:** there was no separate pilot session.

## What we would test with more time

- **Another team's history.** We tested on our own repository, so its wording is ours. With another team's consent, we would use their history and let them write the ground truth and the questions.
- **Use over several weeks.** We measured the time to review a card, not the time to paste each thread or whether a team keeps the log up to date. A team using the tool for a few weeks would show the preparation time per card and how many decisions never get one.
- **Reasons the reviewer misses.** Criterion 5 counts approved cards whose quote does not support the reason, in one batch. Adding cards with a known wrong reason to the batch would show how often reviewers catch them.
