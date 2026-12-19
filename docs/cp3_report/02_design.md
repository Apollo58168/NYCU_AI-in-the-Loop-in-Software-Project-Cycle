# Design

Author: 周廷威. Status: **draft of 2026-12-20.**

The design rests on one rule: an AI draft becomes a team decision only after a teammate who did not write it has checked it against a verbatim quote, and Ask answers only from such cards. It was shaped by the CP1 interviews (R1, R2), Group 11's review ([issue #16](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/16)), two user tests (P1, P2), the CP2 feedback and the 12/19 evaluation sessions. The full rationale is in [`docs/design_rationale.md`](../design_rationale.md); what users see when Claude fails is in the Technical section.

## UX decisions and what shaped them

| Decision | What shaped it | Evidence |
| --- | --- | --- |
| One pasted discussion gives one card; a card gets a warning when Claude reports more than one decision in the text | CP1 defines the input as the messages about one decision; Group 11 got a verbatim reason from the wrong decision when a text held two (F1) | [CP1](../../CP1/Group07_CP1.tex), [#36](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36), [issue #16](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/16) |
| A reason needs a quote found word for word in the text; otherwise quote and reason become "unknown" | R1: a smarter-sounding wrong reason is worse than no reason | [CP1](../../CP1/Group07_CP1.tex), [#36](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36) |
| A teammate other than the author approves or rejects every card, enforced in `review()` | R2's biggest fear: a plausible but wrong reason that looks authoritative | [#11](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/11) |
| Ask uses no AI, answers only from approved cards, and cites each by id, quote, author and approver | R1: source links matter most; R2 wanted teammates to ask the tool instead of R2 | [#29](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/29) |
| Every card says who drafted it ("MOCK draft, not AI" or the model); a failed Claude call shows an error, not a MOCK card | a MOCK card after a failed call could pass as an AI draft | [#36](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/36), [issue #21](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/21) |
| Discussions are pasted, not read from Discord or LINE | a bot needs server permissions; R2, P1 and P2 all named pasting as a reason to stop using the tool | [CP1](../../CP1/Group07_CP1.tex), [`design_rationale.md`](../design_rationale.md) |

## What user testing taught us

On 2026-11-25, P1 and P2, two 4th-year Computer Science students outside the team, installed the app from the README, loaded the sample history and did five tasks run by 周廷威 ([#29](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/29), branch `c-ask-sources`). Both sessions used the MOCK; after CP2 feedback A1 the rationale's header says so ([#46](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/46)).

**What held.** Both rejected the planted card (a PostgreSQL decision with a React reason) because the quote did not support the decision, and both checked quotes before trusting an Ask answer. That is the check code cannot make. With one planted card each and no timing, it showed that the gate can work, not how often ([`evaluation_report.md`](../evaluation_report.md)).

**What failed, and what we did:**

| Finding (P1 and P2) | Action | Evidence |
| --- | --- | --- |
| The README steps could not load the sample data | sidebar with Load sample data and Reset data | [#29](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/29) |
| "What do we use to track bugs?" cited the polling card through the word "use"; a long Chinese question found nothing | "use" is ignored; questions of four or more keywords need two shared keywords | [#29](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/29), [`DECISIONS.md`](../../DECISIONS.md) (2026-11-25) |
| "No approved decision found." read as "no such decision", though one card was waiting and one rejected | Ask says which case it is (Phase 3) | [#49](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/49) |
| Nothing told the author whom to ask for review | the Save message says to ask a teammate | [#26](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/26) |

Three findings were planned for Phase 3 and not built: editing a draft (a Chinese discussion gives three identical fields), a reason on Reject, and a flag for conflicts with approved cards (findings 5–7). The Phase 3 plan gave each member one code PR, and 周廷威's was the Ask change ([`DECISIONS.md`](../../DECISIONS.md), 2026-12-14). Ask's citations also still say "drafted by mock" instead of the full MOCK label, as Group 11 noted.

## What changed in Phase 3

| Change | What prompted it | PR |
| --- | --- | --- |
| With no approved match, Ask says whether a matching card is waiting, was sent back or was rejected, or that no card matches. Unapproved cards are named by id and decision only, never with their reason. | user testing, finding 4 | [#49](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/49) |
| A new sample discussion, so the README demo ends with a new card, not a second polling card | merge-day fresh-clone test ([issue #39](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/39)) | [#49](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/49) |
| Two people share one running app: one starts it, the other opens its Network URL (tested with two browser sessions, not yet on two laptops). Review and Approved cards refresh every 3 s; Draft and Ask do not, so typing and answers are kept. | the Phase 3 plan: author and reviewer each on their own screen, and a demo with two people | [#59](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/59), [`DECISIONS.md`](../../DECISIONS.md) (2026-12-17, 2026-12-19) |
| Approved cards show when and how fast each card was reviewed | criterion 4 could not be measured without it | [#45](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/45) |
| Draft errors tell a timeout, a rejected key and a used-up quota apart | the Phase 3 plan | [#51](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/51) (Technical section) |

In #49, 蔡凱旭's Request changes gave sent-back cards their own note, since `review()` refuses them. He also asked whether a newer draft should appear next to an approved answer; it does not, because it could make an unreviewed change look like the team's current decision.

## What the 12/19 sessions mean for the design

These were the first sessions in which outsiders reviewed Claude-drafted cards and used Ask (numbers and limits in the Evaluation section).

- **The review step did not catch the drafting errors.** Reviewers approved 5 of 20 cards at a median of 4.5 s, rejected 12 of the 15 about the right decision, and approved 2 of the 5 about another one (S11, S16), neither with a warning ([`review_cards.json`](../eval/review_cards.json)). P1 and P2 caught one planted card each; across ten cards in a row with no warning, these reviewers did not. Review shows the decision, reason and quote but not the pasted text, a limit the rationale already listed, so the caption "Check each card against its quote." was the only prompt.
- **An empty answer still looks like an answer.** D1 answered "no recorded reason" to all three questions within 25 s; two were wrong, because the cards holding them were rejected (S01) or drafted about another decision (S12) ([`sessions.csv`](../eval/sessions.csv)). #49 names a rejected card only when it matches the question, and no message can point to an answer no card holds. Which message D1 saw was not recorded.

## What we would change next

- Show the pasted text next to the quote in Review; P1 already could not tell whether a quote was out of context ([`design_rationale.md`](../design_rationale.md)).
- When Claude reports more than one decision, ask the author to split the paste, as Group 11 suggested for F1 ([issue #16](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/16)). This would not have caught S11 or S16, which had no warning.
- Edit-then-approve and a reason on Reject (findings 5 and 6).
