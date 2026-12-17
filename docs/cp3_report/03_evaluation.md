# Evaluation

Author: 林彥宇. Status: **draft of 2026-12-14.** The method below is fixed. Results are filled in from the raw data after the sessions of 12/16–12/18.

## The claim we test

Our problem (CP1): in a student team, the reason behind a technical decision lives in a chat or a PR thread, and a late joiner or the person who takes over cannot find it. In CP1, R1 spent about 1.5 hours looking for why timestamps were stored as text. DecisionTrace claims two things:

1. Someone who was not in the project can answer "why did the team choose X?" **faster** from an approved decision log than from the raw history, and **no less accurately** (CP1 §4, criteria 1–3).
2. Keeping that log is **cheap enough**: reviewers accept most AI-drafted cards, at a median of 2 minutes or less per card (criterion 4). And **no approved card carries a reason that its quote does not support** (criterion 5, a hard rule).

## Method

The full protocol is in [`docs/eval/protocol.md`](../eval/protocol.md). In short:

- **Artifact set:** this repository's history up to PR #44.
- **Ground truth:** two members each listed the decisions in that history independently, and a third settled disagreements. The list and three questions were committed before any card was drafted. Q1 is answered in a PR, Q2 in an issue or review thread, and Q3 was never recorded.
- **Cards:** drafted by Claude (`claude-opus-5-5`), and reviewed by two outside reviewers, not by us. The two split one batch, so each card is reviewed once. Review time is recorded by the app (#45).
- **Retrieval task:** students outside the team are assigned by coin flip to a **manual** group (GitHub, limited to the repository as it was at #44, with the session runner watching, because later commits contain the answers) or a **DecisionTrace** group (Ask and Approved cards only). Each question is capped at 6 minutes; a timeout counts as 360 s and as incorrect. Answers are scored against the ground truth by a member who did not run the session.
- **Analysis:** `uv run python -m decisiontrace.eval_stats docs/eval/sessions.csv --cards docs/eval/review_cards.json`. Every number below comes from this command.

## Results

**Not collected yet.** The sessions run 12/16–12/18.

| | manual | DecisionTrace |
| --- | --- | --- |
| Participants | | |
| Accuracy on Q1, Q2 | | |
| Median time per question (s) | | |
| Q3 ("not recorded") correct | | |

| Criterion (CP1 §4) | Result | Evidence |
| --- | --- | --- |
| 1. ≥ 3 participants per group, ≥ 2 reviewers | | |
| 2. DecisionTrace ≥ 80% correct, not lower than manual | | |
| 3. Median ≥ 30% lower, and every DecisionTrace participant faster than every manual participant | | |
| 4. ≥ 60% of AI cards accepted, median ≤ 2 min per card | | |
| 5. No approved card with an unsupported reason | | |

## Evidence from before CP3

- **Prompt test suite:** Claude passed 19 of 19 cases in run 7 (2026-11-26), but only E1, E2, E10 and E11 were repeated. The keyword MOCK passes 15 of 19. The run on the final version is added on 12/19.
- **Cross-team review (Group 11, #16) and two user tests (P1, P2, 2026-11-25), all with the MOCK:**
  - Both participants rejected the card whose reason belonged to another decision.
  - Both misread "No approved decision found." as "there is no such decision".

  These show that the review step can work. They are not outcome evidence: there was no timing, the participants were friendly, and the drafter was not Claude.

## What did not work

To be written from the results.

## Limitations

- **Artifact set:** our own repository, not another team's project as CP1 planned.
- **Participants:** 6–8, recruited through our contacts in three days. That is too few to rule out individual differences, which is why criterion 3 also requires every DecisionTrace participant to be faster than every manual participant.
- **Reviewers:** outside reviewers lack a teammate's context.
- **Review time:** the app times each card as the gap since the previous Approve or Reject; the first card counts from page load, so the page is reloaded when each reviewer sits down (#45).
- **Manual group without code search:** later commits in our public repository contain the answers, so the manual group could only use the repository as it was at #44, without GitHub code search. A real newcomer could search, so the manual times are an upper bound, which favours DecisionTrace on criterion 3.
- **Pilot:** there was no separate pilot session.

## What we would test with more time

To be written. Candidates:

- a second team's history, with that team's consent
- whether a team keeps using the tool for several weeks (preparation time per card)
- how often reviewers approve a card whose quote does not support its reason
