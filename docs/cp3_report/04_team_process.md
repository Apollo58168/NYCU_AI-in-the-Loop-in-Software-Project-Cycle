# Team process and retrospective

Author: 蔡尚融, with one paragraph from each member. Status: **draft of 2026-12-20**; the members' paragraphs and the Design PR number are added when they arrive.

Members and GitHub accounts: 林彥宇 ([Apollo58168](https://github.com/Apollo58168)), 周廷威 ([gainsborouo](https://github.com/gainsborouo)), 蔡凱旭 ([chrisouo](https://github.com/chrisouo)), 蔡尚融 ([shangjung1012](https://github.com/shangjung1012)). Times are Taiwan time. "Phase 3" means PRs #45 to #66, opened from 12/14 on. Counts of PRs cover #1 to #66.

## How we worked

- **One branch and one PR per change.** 53 of our 56 merged PRs were approved by a teammate before the merge; the three without an approval are the walking-skeleton tabs #9–#11, after which an approval with a substantive comment became a rule (DECISIONS.md, *Steward handover: 林彥宇 → 周廷威*). The PR template asks for the AI tool used, what it generated and how the author checked it ([AI_GUIDELINES.md](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/blob/main/AI_GUIDELINES.md), [#22](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/22), [#23](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/23)). Every kept AI output has an entry in [PROMPT_LOG.md](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/blob/main/PROMPT_LOG.md).
- **Four modules behind one shared contract.** 周廷威 set up the project and the `Card` contract ([#8](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/8)); each member then built one tab in parallel against it in the walking-skeleton session of 11/23: Ask (蔡尚融, [#9](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/9)), Draft (蔡凱旭, [#10](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/10)), Review (林彥宇, [#11](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/11)) and Approved cards (周廷威, [#12](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/12)). The same day, 周廷威 and 蔡尚融 swapped their remaining work to even out the load ([DECISIONS.md, 2026-11-23](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/blob/main/DECISIONS.md)).
- **A rotating code steward.** The steward approves and merges, and the incoming steward records each handover in `DECISIONS.md` in a short PR. Each member was steward at least twice:

| Member | Steward turns (entries in DECISIONS.md) |
| --- | --- |
| 林彥宇 | from 9/21 (initial steward); 11/28–29 ([#44](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/44)); 12/20–21 (planned in the 12/14 entry) |
| 周廷威 | 11/24–25 ([#15](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/15)); 12/15–16 ([#50](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/50)) |
| 蔡凱旭 | 11/26 ([#31](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/31)); 12/17 ([#57](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/57)) |
| 蔡尚融 | 11/27, merge day ([#37](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/37)); 12/18–19, code freeze and `cp3-demo` tag ([#58](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/58)) |

- **A written plan for each phase.** Merge day followed a merge plan written before the first merge ([docs/merge_day.md](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/blob/main/docs/merge_day.md)). Phase 3 followed the plan 林彥宇 sent on 12/14: one code PR per member, each with a named reviewer, and a steward schedule ending in a code freeze on 12/18 and the `cp3-demo` tag on 12/19 (DECISIONS.md, 2026-12-14).
- **Our own tool's rule, applied to ourselves.** After the CP2 feedback (B2: review in the walking skeleton was "LGTM" or missing), a reviewer who finds a real problem uses GitHub's **Request changes**, and approves only with a comment that names what was checked (DECISIONS.md, *Changes after CP2 feedback*). In #1–#44, Request changes was used once (#2, a test PR). In Phase 3 it was used on 11 of the 22 merged PRs: #45, #46, #47, #49, #51, #53, #55, #59, #62, #63, #64.

## Who did what in Phase 3

| Member | Code PR since CP2 (reviewer) | Request changes → update → approve, as author | Other Phase 3 work |
| --- | --- | --- | --- |
| 林彥宇 | [#45](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/45) review time on every card (周廷威); [#53](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/53) report PDF build (蔡凱旭) | #45, #46, #47, #53, #63, #64 | CP3 plan; changes after CP2 feedback (#46); evaluation protocol (#47); ran the review and retrieval sessions (#63); audit (#65) |
| 周廷威 | [#49](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/49) Ask says why there is no answer (蔡凱旭) | #49, #55 | settled the ground truth from the two independent lists (#55); second judge in the audit (#65) |
| 蔡凱旭 | [#51](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/51) speaker names dropped (#38), Claude errors told apart (周廷威) | #51 | drafted the 20 review-task cards with Claude (#61) |
| 蔡尚融 | [#59](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/59) atomic save, auto-refresh, two people on one network (蔡凱旭) | this PR (see note) | independent ground-truth list (#54); Request changes on #47, #55, #63, #64; steward for the code freeze and the `cp3-demo` tag |

Note: on #59, 蔡凱旭 requested changes and then withdrew them after reproducing his own example on the branch; the code did not change between his two reviews. So #59 is a review that changed nothing, not a full revision cycle.

Commits on `main` since CP2 (4c5f327, 11/28), without merge commits: 林彥宇 29, 蔡凱旭 11, 周廷威 7, 蔡尚融 6 (`git log 4c5f327..cp3-demo --no-merges`). The contributor graph, taken on the submission day, is below.

**Who wrote which part of this report.** Each section was added by its author in their own PR:

| Section | Author | PR |
| --- | --- | --- |
| Technical | 蔡凱旭 | [#62](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/62) |
| Design | 周廷威 | (PR number added when opened) |
| Evaluation | 林彥宇 | [#48](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/48), [#60](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/60), [#64](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/64), [#66](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/66) |
| Team process | 蔡尚融, one paragraph from each member | this PR |
| Appendix, PDF assembly | 林彥宇 | [#48](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/48), [#53](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/53), [#66](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/66) |

## What went well

- **Building in parallel against one contract.** Four tabs were written by four people on the same day without editing the same file (#8–#12), and the shared `Card` was changed only through agreed PRs (#45 added the review time).
- **Merge day had a plan and nothing broke.** All seven PRs were merged in the planned order; one conflict was expected in the plan, one was found by 周廷威 when he reviewed the plan, and `main` never had to be reverted ([docs/merge_day.md](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/blob/main/docs/merge_day.md)).
- **Review changed things in Phase 3.** Examples: 周廷威's Request changes on #51 found that one-line topic labels such as `登入方式：` were removed as if they were speakers (fixed in 29b1f2c); 蔡尚融's on #55 found that Q2's answer was not only in the issue thread (fixed in 8dac362, 360bfea); 蔡尚融's on #63 asked for the deviations from the protocol to be recorded, which became the DECISIONS.md entry *The CP3 evaluation runs smaller than protocol §1–§3* (b2a2b5e).
- **A fresh clone, by someone other than the steward, before each tag.** 林彥宇 did it after merge day (af98de2, [docs/merge_day.md](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/blob/main/docs/merge_day.md) Part 3) and before `cp3-demo` (48dc0b8, recorded in the tag message): an HTTPS clone, `uv sync`, `uv run pytest`, then the five README steps with no API key.

## What did not go well

- **Phase 3 started late.** `main` did not change between CP2 (11/28) and 12/15. The review-task cards were merged on 12/19 at 22:09 (#61) and the sessions ran the same night, so the evaluation was scaled down: one retrieval participant per group, answers scored by the session runner, and participants who were not cleared with the team first (DECISIONS.md, *The CP3 evaluation runs smaller than protocol §1–§3*).
- **The code freeze was broken.** #59 was approved on 12/17 but merged after the 12/18 23:59 freeze, because the steward (蔡尚融) merged #61 first; it went into `cp3-demo` under a recorded exception (DECISIONS.md, 2026-12-19).
- **Records were sometimes late.** 蔡凱旭's handover was recorded a day late (#57). In Phase 1, the MOCK decision and the walking-skeleton worksheet were written days afterwards (CP2 feedback B3, B4).
- **Every PR appended to the same two files.** `DECISIONS.md` and `PROMPT_LOG.md` caused the #32/#37 conflict, the loss of two PROMPT_LOG entries in 37d14fa (#14, restored in #34), a fixed merge order for #45–#48, and three rebases of #59 that touched only those two files.
- **The work was uneven.** 林彥宇 opened 12 of the 22 Phase 3 PRs and wrote 29 of the 53 commits since CP2.

## Three things we would do differently

1. **Fix the evaluation date first and plan backwards from it.** Put the session date, the participants by name and the team's approval of them in the plan on the day the phase starts. Anything a session needs (for us, the cards in #61) must be merged two days before; if it is late, move the session, not the protocol. We did the opposite, and the late cards cost us most of our retrieval participants and blind scoring.
2. **Give each log entry its own file.** Instead of appending to the end of `DECISIONS.md` and `PROMPT_LOG.md`, write one file per entry (for example `decisions/2026-12-17-shared-app.md`) and build the single page from the folder. Two PRs that each add an entry then never touch the same lines, so they merge in any order with no rebase.
3. **Freeze by merge order, not only by a date.** On the day before a freeze, the steward merges every approved code PR before any documentation or data PR, and the freeze time is the time of the last code merge. Our freeze was only a date, and the steward could miss it by choosing the order (#59 after #61).

## In our own words

**林彥宇:** In Phases 1–2 I built the Review tab and the review rules (#11, #26: a card with no decision cannot be approved), made the three AI usage rules checkable from a PR (#22, #23), wrote the CP2 interim evaluation (#28), and was steward three times, including the first turn. In Phase 3 I wrote the CP3 plan on 12/14 and most of the evaluation: the review timer (#45), the protocol and eval_stats (#47), one of the two ground-truth lists (#52), the PDF build (#53), the rule that the manual group sees only the repository at #44 (#56), and the Evaluation section (#60, #64). I ran the review and retrieval sessions and the audit with 周廷威 (#63, #65), and did the fresh-clone test before both tags. What went well: the protocol, the ground truth and the questions were committed before any card was drafted, so when the results came out badly (5 of 20 cards approved, the DecisionTrace participant 0 of 2), we reported them as they were instead of adjusting the method. What I would change: I opened 12 of the 22 Phase 3 PRs and wrote 29 of the 53 commits since CP2, and I recruited participants only in the last days. I would recruit in the first week and hand whole parts of the evaluation to others early, so the sessions would not depend on one person on the last night.

**周廷威:** (paragraph pending)

**蔡凱旭:** (paragraph pending)

**蔡尚融:** My two largest pieces of code were the prompt test suite ([#25](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/25)), which scored every run of the drafter since, MOCK and Claude, up to run 8 on the demo commit, and the shared store that lets two people use one running app ([#59](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/pull/59)). Most of my time, though, went into review and stewarding. On #35 I found that the MOCK still took an unrelated reason when it came in the next sentence, which became cases E12 and E13. In Phase 3 I wrote one of the two independent ground-truth lists (#54, 41 decisions) and used Request changes on #47, #55, #63 and #64, each time after recomputing the numbers myself; the fixes are in those PRs. As steward I wrote the merge-day plan before the first merge (#37) and, in my second turn, tagged `cp3-demo`. That turn also holds my biggest mistake: I merged #61 before my own approved #59, so #59 missed the code freeze and needed a recorded exception (DECISIONS.md, 2026-12-19). The lesson I take from both turns is the same one as the CP2 feedback on my walking-skeleton worksheet (#30, filled in from the PR history two days later): a plan or a record only helps if it is kept at the time, so I would now write the merge order and the freeze into the steward's checklist before the turn starts, not decide them on the day.

## Contributor graph

(Screenshot of https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/graphs/contributors, taken on the submission day, added by 林彥宇 when he builds the PDF.)
