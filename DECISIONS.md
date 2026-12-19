# Decisions Log

**Current code steward:** 林彥宇 ([**Apollo58168**](https://github.com/Apollo58168), @Apollo58168), from 2026-12-20 (see the entry *2026-12-20 — Steward handover: 蔡尚融 → 林彥宇* below).

## 2026-09-21 — Initial code steward
**What:** [**Apollo**](https://github.com/Apollo58168) is the initial code steward for the team.  
**Why:** Apollo volunteered and has the most Git experience so far.

## 2026-10-25 — CP1 evaluation thresholds replace the Week 3 plan
**What:** CP1 §4 replaces the Week 3 `EVALUATION_PLAN.md` thresholds. The 80% accuracy and 30% faster-median criteria stay. The median usefulness rating of at least 4/5 is now a diagnostic, not pass/fail. New pass/fail criteria: reviewers accept at least 60% of AI cards at a median of at most 2 min per card, and no approved card has an unsupported reason. The time criterion also requires every DecisionTrace participant to be faster than every manual participant, and the "not recorded" question is reported separately.  
**Why:** A usefulness rating from participants we recruit through our own contacts is the measure most open to politeness bias. Review cost and unsupported reasons are the risks our two interviews (R1, R2) raised.  
**Alternative rejected:** Keeping the Week 3 thresholds unchanged, which left review cost and hallucinated reasons unmeasured.  
**Led by:** 周廷威 (CP1 draft); accepted by the team through the review of the CP1 PR

## 2026-11-23 — 周廷威 and 蔡尚融 swap their remaining work
**What:** 周廷威 and 蔡尚融 swap every assignment still open in our prototype split plan. Work already merged keeps its author: #8 project setup (周廷威), #9 Ask tab (蔡尚融) and #12 Approved cards tab (周廷威).
- Module A's PR 2 (prompt test suite) and the 11/27 merge-day steward turn go to 蔡尚融.
- Module C PR 2 (sources and ranking, Q&A tests, sample data, demo steps), the design rationale and user tests, and the 11/24–25 steward turn go to 周廷威.
- Steward reviews swap with the roles: 周廷威 reviews module B's PRs, and 蔡尚融 reviews module D's PR 2.

**Why:** 周廷威 had already done two pieces of module A (#8 setup before the session and #12 in it), while 蔡尚融's module C still had its larger PR 2 ahead. Swapping the remaining work evens out the load between the two before the 11/29 CP2 deadline. Proposed by 林彥宇 after the walking-skeleton session.  
**Led by:** 林彥宇

## 2026-11-23 — Steward handover: 林彥宇 → 周廷威
**What:** 林彥宇 hands the code steward role to 周廷威 after the walking-skeleton session. 周廷威 is steward on 11/24–25.  
**Done in 林彥宇's turn:** reviewed and merged #13 (walking skeleton → main). It covers #9 Ask, #10 Draft, #11 Review and #12 Approved cards; 61 tests pass, and the main flow runs end to end.  
**Handed over:**
- [#14](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/14) is open: restore the module C and D entries in `PROMPT_LOG.md` (assigned to 蔡凱旭, due 11/26). 周廷威 reviews and merges the fix.
- This handover PR itself, which 林彥宇 cannot merge.
- Module B's PR 2 (林彥宇) will be reviewed by 周廷威.
- #9, #10 and #11 were merged into `walking-skeleton` without a recorded approval. From now on, every PR needs a steward approval with a substantive comment before it is merged.

**Next handover:** 周廷威 → 蔡凱旭 on 11/26.

## 2026-11-23 — Walking skeleton fakes the drafter with a keyword MOCK
**What:** In the walking-skeleton session the AI step is a keyword-rule MOCK drafter, labelled "MOCK draft, not AI" in every tab. It keeps the real `draft_card(source_text, author, source)` signature, so module D's PR 2 (#21) can put Claude behind it without changing the other tabs.  
**Why:** The session was about the four pieces connecting. The Claude API key had not been granted yet, and waiting for it would have blocked Review, Ask and Approved cards.  
**Alternative rejected:** Waiting for the API key before connecting the pieces.  
**Led by:** whole team, in the session (decision section of #13). Recorded here late, on 2026-11-25, with `docs/walking_skeleton.md`.

## 2026-11-24 — Three AI usage rules become checkable from a PR
**What:** Three rules in `AI_GUIDELINES.md` now name what a teammate can see in a PR:
- the "AI assistance" section lists the tool and model, the generated files, the instruction and what the author changed;
- every merge needs a non-author approval with a comment that asks a question or names a file, line or case, and "LGTM" does not count;
- AI-written code shows one deliberate break with the number of failing tests, plus one input tried by hand in the app.

**Why:** In our last seven PRs (#8–#13, #15), all were mostly AI-generated. Only #9 and #10 named the files the AI wrote. #9–#11 were merged without an approval, and #10 and #12 got only "LGTM". Group 11's review (#16) found three drafter bugs (F1–F3) that the 15 drafter tests did not catch.

**Alternative rejected:** Keeping the Week 3 wording ("states whether AI was used", "a teammate can explain the result"), which every one of those PRs already met on paper.

**Led by:** 林彥宇 (proposed in this PR); accepted through the steward's review.

## 2026-11-24 — Prompt test suite checks key words, and runs against any drafter
**What:** The CP2 prompt test suite (`docs/prompt_test_suite.md`, 15 cases) checks the draft card by key words and rules (quote is verbatim, no reason from an unrelated sentence, chit-chat gives no decision), not by exact text, and takes the drafter as a parameter. The same cases run against the keyword MOCK now and against the Claude drafter after #21. Known MOCK failures run as strict xfail.  
**Why:** Claude will word decisions and reasons differently from the MOCK, so exact-text cases would all break when #21 merges and would have to be rewritten right before CP2. Run 1 also found that "undecided" and "disagreed" were drafted as decisions; the MOCK now matches English markers as whole words, because the MOCK stays the fallback whenever no API key is set.  
**Alternative rejected:** A PromptFoo config like the Week 10 lab. It can only test a prompt and an API, and we have neither until #21; the Python runner tests the MOCK today and can still call the Claude drafter later.  
**Led by:** 蔡尚融 (module A PR 2).

## 2026-11-25 — Steward turns and PR timing until CP2
**What:**
- Steward turns until the 11/29 deadline. Each steward approves the listed PRs with a substantive comment:

  | Turn | Steward | Reviews and merges |
  | --- | --- | --- |
  | 11/24–25 | 周廷威 | #24 (README status), #27 (this schedule), #28 (interim evaluation report) |
  | 11/26 | 蔡凱旭 | #25 (prompt suite), #26 (#18/#19), #29 (module C PR 2: cited answers) |
  | 11/27 (merge day) | 蔡尚融 | the fix for #14, the PR for #17, #30 (walking-skeleton worksheet); writes the merge plan |
  | 11/28–29 | 林彥宇 | the PR for #21 (Claude drafter); final CP2 check of `main` |

- 蔡凱旭 opens the PRs for #17 and #21 by 11/26, as drafts if they are not finished, so that they appear in the merge plan.
- Anything merged after merge day (expected: #21) is a follow-up merge on 11/28. It is recorded under the merge-plan entry, with the same check: someone other than the steward clones `main` fresh and runs the main task.

**Why:** 蔡尚融 pointed out two problems. First, #17 and #21 are due 11/28, after the 11/27 merge day. Second, nobody was steward on 11/28–29. Every member needs two steward approvals with a substantive comment for CP2. 周廷威 already has them (#22, #23). The table gives 蔡凱旭 and 蔡尚融 two each, and gives 林彥宇 the second one (the first was #13).

**Alternative rejected:** Moving merge day to 11/28, which leaves no buffer before the 11/29 deadline. Also rejected: one steward for all remaining days, which would leave the other two short of approvals.

**Led by:** 林彥宇, after 蔡尚融 raised the timing problem; accepted through the steward's review of this PR.

## 2026-11-25 — Steward handover: 周廷威 → 蔡凱旭
**What:** 周廷威 hands the code steward role to 蔡凱旭 at the end of the 11/24–25 turn. 蔡凱旭 is steward on 11/26.  
**Done in 周廷威's turn:**
- Reviewed and merged #15 (role swap and handover), #22 (Week 12 PR template), #23 (three checkable AI rules), #24 (README status line) and #28 (interim evaluation report), each with a substantive approval comment.
- Approved #27 (steward turns until CP2); its author 林彥宇 merged it after adding the rows I asked for.
- Approved #25 (prompt test suite) with a question on how known failures will be kept per drafter; 蔡尚融 answered in the PR. It stays for 蔡凱旭 to merge, as #27 says.
- `main` passes `uv run pytest` (61 passed) after #28.

**Handed over:**
- #25 (prompt test suite), #26 (module B PR 2: #18, #19) and #29 (module C PR 2, 周廷威): review and merge on 11/26. #25 and #26 both add to the end of `PROMPT_LOG.md`; keep both entries when resolving.
- [#14](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/14): restore the module C and D entries in `PROMPT_LOG.md` (蔡凱旭, due 11/26).
- #17 and #21: open the PRs on 11/26 (as drafts if not finished), so that the merge plan lists them.
- This handover PR itself, which 周廷威 cannot merge.

**Next handover:** 蔡凱旭 → 蔡尚融 at the end of 11/26.

## 2026-11-25 — Ask matching changed after user testing
**What:** In Ask, the word "use" is ignored, and a question of four or more keywords needs at least two keywords in common with a card (#29, 98291db). This replaces the rule that a card must share a third of the question's keywords.  
**Why:** In the user-testing sessions (P1, P2; `docs/design_rationale.md`), "What do we use to track bugs?" cited the unrelated polling card only because both contain "use", and the long Chinese question "為什麼即時看板用 polling，不用 WebSockets？" found nothing, because a Chinese sentence turns into many character pairs and the real match fell below a third. The new rule still rejects the earlier false match, where only "server" was shared.  
**Alternative rejected:** Matching with embeddings or Claude, which needs the API key from #21 and a new evaluation; keeping the one-third rule, which fails on Chinese.  
**Led by:** 周廷威

## 2026-11-26 — Steward handover: 蔡凱旭 → 蔡尚融
**What:** 蔡凱旭 hands the code steward role to 蔡尚融 at the end of the 11/26 turn. 蔡尚融 is steward on 11/27 (merge day). Recorded by 蔡尚融 from the PR history; times are Taiwan time.  
**Done in 蔡凱旭's turn:**
- Merged #25 (prompt test suite) and #31 (handover 周廷威 → 蔡凱旭) on 11/26. Both were approved on 11/25 with a question: on #25, whether `alternatives` should use keyword matching like decision and reason (蔡尚融 answered to keep it strict); on #31, whether the entry should link #34–#36 (周廷威 answered to keep it as it stood on 11/25).
- Merged #26 (#18, #19) on 11/26, after checking 林彥宇's follow-up commit a59a811, which was the answer to his 11/25 question about cards saved with the old "No decision found" text.
- #29: approved on 11/25 with a question about replaced decisions in `rank()`; 周廷威 answered in d9baeb8 (cited cards show their draft date), and 蔡凱旭 checked it on 11/26. 周廷威 rebased #29 onto `main` in 210f059 late on 11/26; it was not merged in this turn.
- Approved #32 and #33 on 11/25; not merged in this turn (both wait for #29).
- Opened #34 (#14), #35 (#17) and #36 (#21) on 11/25, and marked #35 and #36 ready for review on 11/26, as #27 asked.
- `uv run pytest` on `main` after the merges: not recorded.

**Handed over:**
- #29 → #32 → #33: approved by 蔡凱旭, to merge in that order on merge day.
- #34 (#14) and #35 (#17): steward approval with a substantive comment, then merge (as #27 lists for 11/27).
- #30 (walking-skeleton worksheet, 蔡尚融): approved by 林彥宇 on 11/25; the steward merges it.
- #36 (#21, Claude drafter): planned for 11/28 in #27; see the merge plan below.
- The merge plan below, and this handover entry.

**Next handover:** 蔡尚融 → 林彥宇 at the end of 11/27.

## 2026-11-27 — Merge plan (steward: 蔡尚融)
**Open PRs** (from `gh pr list` on the morning of 11/27):

| # | PR / branch | What it does | Author | Ready? | Touches the same files as… |
| --- | --- | --- | --- | --- | --- |
| 1 | #29 `c-ask-sources` | Cited ranked answers, sample data, five-step demo in the README | 周廷威 | yes (approved by 蔡凱旭; rebased in 210f059) | README.md: #36; PROMPT_LOG.md: #34, #35, #36 |
| 2 | #32 `docs/design-rationale` | Design rationale with two user-testing sessions | 周廷威 | yes (approved by 蔡凱旭 on 11/25; new commits on 11/27, read them on screen before merging) | DECISIONS.md: #30 |
| 3 | #33 `docs/eval-user-testing` | User-testing results in the evaluation report | 周廷威 | yes (approved by 蔡凱旭 on 11/25; new commits on 11/27, read them on screen before merging) | `docs/evaluation_report.md` only |
| 4 | #30 `docs/walking-skeleton-worksheet` | Walking-skeleton worksheet | 蔡尚融 | yes (approved by 林彥宇) | DECISIONS.md: #32 |
| 5 | #34 `fix/14-restore-prompt-log` | Restore the module C and D entries in PROMPT_LOG.md (Closes #14) | 蔡凱旭 | yes, needs the steward approval | PROMPT_LOG.md: #29, #35, #36 |
| 6 | #35 `fix/17-reason-same-decision` | Reason only from the decision's sentence or the next one (Closes #17) | 蔡凱旭 | yes, needs the steward approval | drafter.py, test_drafter.py, cases.json: #36 |
| 7 | #36 `d-claude-drafter` | Claude drafter, MOCK without a key (#21) | 蔡凱旭 | yes, needs a non-author approval | README.md: #29; drafter.py and more: #35 (#36 contains #35's commits) |

**Merge order and why:** #29 → #32 → #33 → #30 → #34 → #35 → #36.

> 1. #29 first: #32 and #33 cite its commits (for example 98291db), so it goes in before the documents that describe it.
> 2. #32, #33 and #30: documents only.
> 3. #34: PROMPT_LOG.md only; it inserts in the middle of the file.
> 4. #35, then #36: #36 is built on #35's drafter and contains its commits, so it goes last.

#36 moves from 11/28 (#27) to today, because it is ready and the trial merge below passes; this leaves 11/28–29 as a buffer.

**Conflicts we expect** (trial merge of all seven PRs in this order on top of `main` at e2689ed, on 11/27):

> - `DECISIONS.md`, when #32 goes in after this merge plan: both add an entry at the end of the file (found by 周廷威 in the review of #37; my trial merge started from `main` without the merge plan). 周廷威 rebases #32 before the session and keeps date order: #32's 2026-11-25 entry goes before the 2026-11-26 handover. #30 still merges cleanly, because it inserts in the middle of the file.
> - `README.md`, when #36 goes in: #29 adds two rows (`app/sidebar.py`, `decisiontrace/sample_data.py`) and the "Try it in five steps" section after the prompt-suite row of the Code layout table, and #36 adds one row (drafter / llm / prompt) at the same place. Keep all three rows, with no blank line between them: #36's row, then sidebar, then sample_data, then the five steps. 蔡凱旭 merges `main` into `d-claude-drafter`, resolves it, runs the tests and pushes before #36 is merged.
> - `PROMPT_LOG.md` merges cleanly every time, but 37d14fa once lost two entries in a conflict, so check `grep -c '^## ' PROMPT_LOG.md` after each merge: 6 now, then 7 after #29, 9 after #34, 10 after #35 and 12 after #36.
> - Result after all seven: `uv run pytest` 155 passed, 4 xfailed; MOCK prompt suite 15 of 19 (T3, E11, E12, E13 are the known MOCK failures).

**Who drives each merge** (at least three drivers):

| PR | Driver | Approval |
| --- | --- | --- |
| #29, #32, #33 | 蔡凱旭 | 蔡凱旭 (11/25) |
| #30 | 蔡尚融 | 林彥宇 (11/25) |
| #34, #35 | 蔡尚融 | 蔡尚融 (steward), with a substantive comment |
| #36 | 林彥宇 | 林彥宇, with a substantive comment |

**What "done" means today:** every open PR is merged or closed with a reason; `uv run pytest` passes on `main` after each merge; and someone other than the steward (林彥宇) clones `main` into a new folder and, following only the README, does the main task with no API key: Draft → Review → Ask, with the card in Approved cards.

**PRs we will close without merging:** none.

**Outcome (2026-11-27 to 11-28):** merged all seven open PRs and closed none: #29, #32, #33 (driven by 蔡凱旭), #30, #34, #35 (蔡尚融) and #36 (approved and merged by 林彥宇, 11/28 00:17). #34 and #35 closed #14 and #17. The merge plan itself went in first as #37.

Conflicts, and how they were resolved:
- `DECISIONS.md`, #32 after #37: both added an entry at the end. Found by 周廷威 in the review of #37 (the steward's trial merge had started from `main` without #37). 周廷威 rebased #32 in date order before it was merged.
- `README.md`, #36 after #29: as planned. 蔡凱旭 merged `main` into `d-claude-drafter` (6d3d161) and kept all three Code layout rows in the plan's order.
- #36 after #35: GitHub marked #36 as conflicting, but merging `main` (e629316) into it locally was clean, with 155 passed, 4 xfailed. #36 already contained #35's commits and had `main` merged in, so the two branches had two merge bases (35af3c8 and 26b412a). 蔡凱旭 merged `main` into the branch again (f8adce2); GitHub then showed it as mergeable, with only #36's 18 files in the diff.

`main` after each merge (`uv run pytest`; `grep -c '^## ' PROMPT_LOG.md`): after #33, 116 passed, 3 xfailed, 7 entries; after #30, the same; after #34, 116 passed, 3 xfailed, 9 entries; after #35, 126 passed, 3 xfailed, 10 entries; after #36, 155 passed, 4 xfailed, 12 entries. The app started on `main` after #33, #30, #34 and #35. After #29 and #32: not recorded separately (蔡凱旭 trial-merged each one locally before merging).

Fresh-clone test by 林彥宇 (run with Claude Code, see `docs/merge_day.md`) at af98de2, right after #36 merged, with no API key (MOCK): worked. `uv sync` OK, 155 passed, 4 xfailed, and all five README steps worked in the browser (details in `docs/merge_day.md`). README's clone command uses the SSH URL, so someone without an SSH key would stop there; the run used HTTPS. The run with an API key was not done.

`main` is green: 155 passed, 4 xfailed; MOCK prompt suite 15 of 19 (T3, E11, E12, E13 are the known MOCK failures).

Absent: nobody. All four took part, in an online meeting.

Left for after merge day: README clone URL to HTTPS (林彥宇, small PR on 11/28); #38 (MOCK puts the speaker's name in the decision; 蔡凱旭, due 12/7) and #39 (the sample discussion repeats the s-poll decision; 周廷威, due 12/7), from the fresh-clone test notes; a Draft run with an API key on a fresh clone.

## 2026-11-28 — Steward handover: 蔡尚融 → 林彥宇
**What:** 蔡尚融 hands the code steward role to 林彥宇 at the end of merge day, after #36 was merged (11/28 00:17) and the fresh-clone test was done. 林彥宇 is steward on 11/28–29, until CP2 is handed in, as #27 planned. Recorded by 林彥宇 from the PR history; times are Taiwan time.  
**Taken over:** merge day is recorded under the 2026-11-27 merge plan above (#40). From that turn: #40 itself, the README clone URL (林彥宇), #38 and #39 (Phase 3), and the follow-up PRs for the evaluation report and `CLAUDE.md`.

**Done in 林彥宇's turn:**
- #41 (evaluation report after merge day, 周廷威): commented that "MOCK label visible in every tab" was still there and that the criterion 5 cell should say how many cases were repeated. 周廷威 changed both in aedb140. Approved and merged on 11/28 at 02:21. This also covers the #28 wording that 林彥宇 had promised to fix.
- #42 (README clones with the HTTPS URL, 林彥宇): approved by 周廷威, who checked that the URL works without credentials. Merged on 11/28 at 02:22.
- #43 (`CLAUDE.md`, 蔡凱旭): checked its "How it fails" claims against `main`, and checked that changing one word of `prompts/draft_card.md` fails the drift test. Suggested adding that only four cases were repeated. Approved and merged on 11/28 at 17:06.
- #40 (merge-day outcome and `docs/merge_day.md`, 蔡尚融): asked for the Outcome to say that the fresh-clone test was run with Claude Code. 蔡尚融 changed it in b83f444; approved and merged by 林彥宇 on 11/28 at 17:11.
- Final check of `main` on a fresh HTTPS clone at 4864a55, with no API key:
  - `uv run pytest`: 156 passed, 4 xfailed.
  - MOCK prompt suite: 15 of 19 (T3, E11, E12, E13 are the known failures).
  - The app starts.
  - No `.env`, `data/cards.json` or API key is committed.

**Left after CP2:**
- [#38](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/38) (蔡凱旭) and [#39](https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle/issues/39) (周廷威), both due 12/7.
- Optional: in `CLAUDE.md`, add "only four cases repeated" next to "run 7 passed 19 of 19" (suggested in #43).
- A Draft run with an API key on a fresh clone (not done on merge day).

**Next handover:** the Phase 3 steward schedule is not decided yet; the team agrees it after CP2.

## 2026-12-14 — Phase 3 steward turns and PR plan, aiming to hand in CP3 on 12/21
**What:** For Phase 3 the team follows the CP3 plan that 林彥宇 sent on 12/14. Each member opens one code PR, and a named reviewer reviews it on the day it is opened. The steward role rotates as below, so that every member has been steward at least twice by CP3. The target is to hand in CP3 on the evening of 12/21, after the Final Presentation. The official deadline, 12/24 23:59, is kept only as a fallback.

| Turn | Steward | Reviews and merges |
| --- | --- | --- |
| 12/15 | 周廷威 | review and merge 林彥宇's and 蔡凱旭's code PRs |
| 12/16 | 蔡凱旭 | review 周廷威's and 蔡尚融's code PRs; merge 周廷威's |
| 12/17–19 | 蔡尚融 | merge the remaining PRs (蔡凱旭 approves 蔡尚融's own); code freeze 12/18 23:59; tag `cp3-demo` on 12/19; a member who is not steward does the fresh-clone test |
| 12/20–21 | 林彥宇 | review the report section PRs, build the PDF, final check before handing in |

| Author | Code PR | Reviewer | Merge by |
| --- | --- | --- | --- |
| 林彥宇 | review time on every card (#45) | 周廷威 | 12/15 |
| 周廷威 | Ask says why there is no answer; new sample discussion (#49, #39) | 蔡凱旭 | 12/17 |
| 蔡凱旭 | #38, and Claude error messages that tell a timeout, a missing key and a used-up quota apart | 周廷威 | 12/16 |
| 蔡尚融 | atomic save, auto-refresh of Review and Approved cards, two people on one local network | 蔡凱旭 | 12/18 |

Each incoming steward records the handover on the day it happens, in a short PR.

**Why:** CP3 checks, for each member, one merged code PR since CP2, one PR that went through Request changes → update → approve, and two steward turns. On 12/14, 林彥宇 had two steward turns and the other three had one each. 12/17 (poster printing) and 12/21 (Final Presentation) leave no free day, so the dates are fixed now.  
**Alternative rejected:** Aiming for the 12/24 deadline. CP3 says the days after 12/21 are for finishing the report, not starting it.  
**Led by:** 林彥宇

## 2026-12-14 — Steward handover: 林彥宇 → 周廷威
**What:** 林彥宇 hands the code steward role to 周廷威. 周廷威 is steward on 12/15, the first Phase 3 turn (entry above). Recorded by 周廷威 on 12/14, the evening the CP3 plan was sent; times are Taiwan time.  
**Done since the 11/28 handover:**
- CP2 was handed in with `main` at 4c5f327 (#44). `main` did not change between then and this entry.
- On 12/14, 林彥宇 wrote the CP3 plan and opened #45 (review time, 16:47), #46 (changes after CP2 feedback, 16:54), #47 (evaluation protocol and analysis, 16:56) and #48 (CP3 report layout, 16:57).

**Open PRs at the handover:**
- #45 (林彥宇): reviewer 周廷威, merge on 12/15.
- #46 (林彥宇): reviewer 周廷威.
- #47 (林彥宇): reviewer 蔡尚融, before 12/15 noon.
- #48 (林彥宇): reviewer 蔡凱旭, 12/16.
- #49 (周廷威, opened 12/14 18:03): reviewer 蔡凱旭, merge by 12/17.
- #45 → #46 → #47 → #48 all add to the end of `PROMPT_LOG.md` and merge in that order; 林彥宇 rebases them. #49 and this PR also add to the end of `PROMPT_LOG.md` or `DECISIONS.md`; keep both sides, in date order.

**This turn (周廷威, 12/15):** review and merge #45 and #46; review 蔡凱旭's code PR when it is opened; settle any disagreement between the two ground-truth lists (林彥宇, 蔡尚融, due 12/15 noon).  
**Next handover:** 周廷威 → 蔡凱旭 at the end of 12/15, recorded by 蔡凱旭 on 12/16.

## 2026-12-14 — Changes after CP2 feedback
**What:** Each point of the CP2 feedback, and what we change for Phase 3. Recorded on the day the team plan for CP3 was written, in the PR that makes the first changes.

| CP2 point | What we change | Who, where |
| --- | --- | --- |
| A1: `docs/design_rationale.md` still said drafting was a MOCK after #36 connected Claude, so it was unclear which mode the tests used | The header now says that Claude drafts when a key is set, and that Group 11's review and the P1/P2 sessions all used the MOCK. The CP3 evaluation names the drafter used in each session. | 林彥宇, this PR; 林彥宇 in the CP3 evaluation |
| A3: Section 1 of `AI_GUIDELINES.md` still named Codex and ChatGPT | Section 1 now names Claude Code, which every member has used since 11/23, and the single Codex use in Week 3. | 林彥宇, this PR |
| B1: 林彥宇's share of the code was small (~11%) | In Phase 3, 林彥宇 writes code in module B (#45, review time) and the analysis of the evaluation data. The CP3 report assembly is planned around those PRs, not instead of them. | 林彥宇 |
| B2: review was weak in the walking skeleton (no approvals, "LGTM") | Every Phase 3 code PR has a named reviewer. When the reviewer finds a real problem, they use GitHub's **Request changes**; the author fixes it, and the reviewer then approves with a comment that names what they checked. Reviews are done on the day the PR is opened. | All; reviewers are listed in the CP3 plan |
| B3: Phase 1 decisions were thin, and the MOCK decision was recorded two days late | Phase 3 decisions are written in the PR that makes them, on the day they are made (this entry is the first). Steward handovers are written by the incoming steward on the day of the handover. | All |
| B4: the walking-skeleton worksheet was filled in from PR history two days later | It cannot be redone afterwards. For CP3, each evaluation session is recorded in `docs/eval/sessions.csv` during the session, by the member who runs it. | All |

**Why:** All six points are about records that lagged behind the work, or about review that did not change anything. CP3 grades the same two things: "recorded as you made them" for DECISIONS.md, and "review led to real changes" for Phase 3 collaboration.  
**Alternative rejected:** Rewriting the CP2-era records (the worksheet, past DECISIONS dates) to look on time. They stay as they are, and this entry says what changed.  
**Led by:** 林彥宇

## 2026-12-17 — Steward handover: 周廷威 → 蔡凱旭
**What:** 周廷威 hands the code steward role to 蔡凱旭. The plan above has this handover at the end of 12/15, recorded by 蔡凱旭 on 12/16; **蔡凱旭 did not open this PR on 12/16, so it is recorded a day late, on 12/17**, and his turn is 12/17. Recorded by 蔡凱旭; times are Taiwan time.  
**Done in 周廷威's turn (12/15–12/16):**
- Merged #45 (review time, 12/15 03:12) and #46 (changes after CP2 feedback, 12/15 11:20) after Request changes on both and 林彥宇's fixes.
- Requested changes on #51 (蔡凱旭: one-line topic labels such as `登入方式：` were removed as speakers), then approved it after 29b1f2c.
- Merged #52 and #54, the two independent ground-truth lists (12/16 22:52), and opened #55 with the settled list.
- Also merged in this turn: #50 (handover to 周廷威, by 林彥宇, 12/15 09:34), #47 (evaluation protocol, by 蔡尚融 after his approval, 12/15 22:25) and #48 (report layout, by 蔡凱旭 at 林彥宇's request, 12/15 23:15).
- On 12/17 before this entry, 蔡凱旭 merged #49 (周廷威's code PR, approved by 蔡凱旭 after his Request changes) at 15:26, as 周廷威 asked.

**Open PRs at the handover:**
- #51 (蔡凱旭, code): approved by 周廷威; `main` merged in after #49 (218 passed, 4 xfailed). Merge in this turn.
- #53 (林彥宇, report PDF build): approved by 蔡凱旭 and 周廷威; conflicts in `PROMPT_LOG.md` after #49, 林彥宇 rebases. Merge in this turn.
- #55 (周廷威, settled ground truth): Request changes by 蔡尚融, updated in 8dac362, approved by 林彥宇; waiting for 蔡尚融.
- #56 (林彥宇, manual group sees only the repository at #44): reviewer 蔡尚融. Must merge before the first retrieval session.
- 蔡尚融's code PR (atomic save, auto-refresh, two people on one network) is not open yet; reviewer 蔡凱旭, merge by 12/18.
- #53, #55 and #56 all add to the end of `PROMPT_LOG.md`; keep both sides, in date order.

**This turn (蔡凱旭, 12/17):** merge #51 and #53; merge #55 and #56 once 蔡尚融 approves; review 蔡尚融's code PR on the day it is opened; draft the review-task cards with Claude once #55 is merged.  
**Next handover:** 蔡凱旭 → 蔡尚融 at the end of 12/17, recorded by 蔡尚融 on 12/18, so his turn still covers the 12/18 code freeze and the 12/19 `cp3-demo` tag.

## 2026-12-17 — Review-task cards: one pasted excerpt per settled decision
**What:** For protocol §0.5, 蔡凱旭 drafted one card per settled decision S01–S20 (#55) with Claude (`claude-opus-5-5`, course key), 20 cards in 2.0 minutes. For each decision he pasted the part of its source that holds it: the PR or issue section (between `##` headings) that contains the ground-truth quote or cited passage, with the PR or issue title in front; a comment or review linked as the source is pasted whole; for S18, commit 5cf54f0's message and the prompt line it added. Every pasted text, its source link and the card it produced are in `docs/eval/draft_inputs.json`; the cards are in `docs/eval/drafted_cards.json`. No card was edited or checked by a team member. R1 reviews S01–S10 (to card `2b45ddf3`), R2 S11–S20.  
**Why:** S01 and S11 both come from #8's description, and S06, S17 and S18 from #36. Pasting the whole description each time would give identical inputs, and Claude drafts only one decision per paste, so two of the 20 decisions would get the same card. The Draft tab also asks for "one discussion about one decision", which is how a team would use it.  
**Alternative rejected:** pasting each source in full (duplicate cards, see above); writing a short summary of each decision to paste (that would put our own wording, and the answer, into the input).  
**Led by:** 蔡凱旭

## 2026-12-17 — Steward handover: 蔡凱旭 → 蔡尚融
**What:** 蔡凱旭 hands the code steward role to 蔡尚融, whose turn is 12/18–12/19. The plan above gives 蔡尚融 12/17–19; since 蔡凱旭's turn moved to 12/17 (entry above), this turn starts on 12/18 and still covers the 12/18 code freeze and the 12/19 `cp3-demo` tag. Recorded by 蔡尚融 on 12/17, the day before his turn, as 周廷威 did on 12/14; times are Taiwan time.  
**Done in 蔡凱旭's turn (12/17):**
- Merged #49 (周廷威's code PR, approved by 蔡凱旭 after his Request changes) at 15:26 and #53 (林彥宇's report PDF build, approved by 蔡凱旭 after his Request changes) at 15:33.
- Opened #57, the handover to 蔡凱旭, a day late.
- #55 (settled ground truth): 蔡尚融 requested changes at 08:50 (Q2's answer is not only in the issue thread); 周廷威 fixed it in 8dac362 and 360bfea; approved by 林彥宇 (11:25) and 蔡尚融 (15:41).
- #56 (manual group sees only the repository at #44): approved by 蔡尚融 at 15:41; 林彥宇 added his suggestion (manual times are an upper bound without code search) in 907a578; 蔡凱旭 merged it at 16:00.
- Also merged in this turn, both by 周廷威: #51 (蔡凱旭's code PR, approved by 周廷威 after his Request changes) at 15:49 and #57 (the handover to 蔡凱旭) at 15:50.
- 蔡尚融 opened his code PR, #59, at 15:54.

**Open PRs at the handover:**
- #55 (周廷威, settled ground truth): approved by 林彥宇 and 蔡尚融, rebased. 蔡凱旭 merges it, then drafts the review-task cards.
- #59 (蔡尚融, code: atomic save, auto-refresh of Review and Approved cards, two people on one network): reviewer 蔡凱旭, who requested changes at 16:10 and withdrew them at 17:19 after reproducing his example (an approved card leaves the list, so it can't be reviewed twice); approved, merge by 12/18.
- #55 and #59 add to the end of `PROMPT_LOG.md`, and #59 and this PR to the end of `DECISIONS.md`; whichever merges first, the others keep both sides, in date order.

**This turn (蔡尚融, 12/18–12/19):** merge #55 if it is still open; merge #59 and this PR; code freeze at 12/18 23:59; on 12/19, after a member who is not steward does the fresh-clone test, tag `cp3-demo`.  
**Next handover:** 蔡尚融 → 林彥宇 at the end of 12/19, recorded by 林彥宇 on 12/20.

## 2026-12-17 — Two people share one running app; Review and Approved cards refresh every 3 seconds
**What:** For two people on one local network, one laptop runs the app and the others open its Network URL; there is still one `data/cards.json`. Saves are atomic (temporary file, then rename), every load-change-save runs under one lock in `decisiontrace/store.py`, and a review re-reads the card first, so a card reviewed in another browser is not overwritten. The Review and Approved cards lists rerun every 3 seconds (`st.fragment(run_every=3)`); the Draft and Ask tabs do not refresh.  
**Why:** Streamlit serves every browser from one process, one thread per session, so a thread lock is enough. A refresh of the whole page would clear an Ask answer and interrupt typing in the Draft tab.  
**Alternative rejected:** a database (SQLite) for the cards, a new storage layer and a move of every existing `data/cards.json`, two days before the code freeze; and a file lock, which is only needed if two copies of the app run on one folder (the README says to run one).  
**Led by:** 蔡尚融

## 2026-12-19 — #59 is merged after the code freeze, before the `cp3-demo` tag
**What:** #59 (蔡尚融's code PR, entry above) is merged into `main` on 12/19 after 23:00, past the 12/18 23:59 code freeze, and goes into the `cp3-demo` commit. The tag is put on `main` only after pytest passes on the merged `main` and a member who is not steward does the fresh-clone test. Times are Taiwan time.  
**Why:** #59 was approved on 12/17 (opened 15:54, Request changes by 蔡凱旭 at 16:10, approved at 17:19) and could be merged on 12/18. It missed the freeze because 蔡尚融, as steward, chose to merge #61 first, and #61 was merged on 12/19 at 22:09. Since the approval, #59 has only been rebased three times, and each rebase changed only `DECISIONS.md` and `PROMPT_LOG.md`, never the code. On 12/19, 林彥宇 and 蔡凱旭 said they had no objection.  
**Alternative rejected:** keeping the freeze and merging #59 after the tag. The demo would then not show two people sharing one app, and the code is the same code that was reviewed before the freeze.  
**Led by:** 蔡尚融

## 2026-12-19 — The CP3 evaluation runs smaller than protocol §1–§3
**What:** Three changes to the protocol, made on 12/19 after the review session: (1) the retrieval task runs one participant per group (S01 manual, S02 DecisionTrace) instead of at least three; (2) the answers are scored by the session runner, 林彥宇, against the Scoring rules in `docs/eval/ground_truth.md`, not blind and not by another member (protocol §3.5); Claude Code had proposed the same six scores earlier; (3) both reviewers and both retrieval participants were found among students taking this course, who said they had not seen this repository, its demo or report. Protocol §1 does not exclude them, but the team was not asked first. The protocol's "What we scaled down" section lists the three, and every affected row in `docs/eval/sessions.csv` says so in `notes`.  
**Why:** The cards were merged on 12/19 at 22:09 (#61), the review task ran the same night, and the report is due after the Final Presentation on 12/21; there was no time to recruit and run six retrieval sessions, or to wait for another member to score them.  
**Alternative rejected:** no retrieval task at all, which would leave the Evaluation without outcome evidence (the CP3 page requires it); and waiting for six participants, which would push the results past the report.  
**Led by:** 林彥宇

## 2026-12-20 — Steward handover: 蔡尚融 → 林彥宇
**What:** 蔡尚融 hands the code steward role to 林彥宇 for the last turn, 12/20–12/21, as planned in the 2026-12-14 entry. Recorded by 林彥宇 on 12/20; times are Taiwan time.  
**Done in 蔡尚融's turn (12/18–12/19):**
- #61 (蔡凱旭, the 20 review-task cards) was merged by 蔡凱旭 on 12/19 at 22:09.
- Merged by 蔡尚融 on 12/19: #60 (Evaluation method) at 22:30; #58 (his handover) and #62 (Technical section) at 23:03; #59 (his code PR, after the code freeze, under the recorded exception) at 23:05; #63 (review and retrieval results) at 23:23; #64 (Evaluation results) at 23:30; #65 (audit) at 23:41; and on 12/20, #66 (appendix links `cp3-demo`) at 00:34.
- Request changes by 蔡尚融 on #63 and #64, each fixed and then approved.
- `cp3-demo` was tagged on 48dc0b8 on 12/19 at 23:56, after pytest on `main` (235 passed, 4 xfailed) and a fresh-clone test by 林彥宇, who was not steward (HTTPS clone, no API key, `uv sync`, pytest and the five README steps).

**Open PRs at the handover:**
- #67 (蔡凱旭, prompt suite on `cp3-demo`, fresh-clone record, README status): Request changes by 蔡尚融 (a conflict in `03_evaluation.md` after #66; the Technical section claims two laptops, which nobody has tested).
- #68 (蔡尚融, Team process section): reviewer 林彥宇; the members' paragraphs and the Design PR number are still to be added.
- The Design section (周廷威) has no PR yet.

**This turn (林彥宇, 12/20–12/21):** review and merge the report-section PRs; after #67, update the Evaluation's prompt-suite line; take the contributor-graph screenshot on the submission day; build the report PDF; hand in CP3 with the demo video. This is the last steward turn, so there is no next handover.  
**Led by:** 林彥宇

## 2026-12-20 — Phase 3 design decisions recorded from their PRs
Recorded by 林彥宇 on 12/20 as steward. Each decision below was made, with its reason and the alternative it rejected, in the PR named; this entry copies them here, where the team said Phase 3 decisions would be found (entry *Changes after CP2 feedback*, B3). The dates are the PR merge dates, Taiwan time.

### Review time counts from the previous review (#45, merged 12/15) — Led by 林彥宇
**What:** One clock per browser session restarts after each Approve or Reject, so a card's review time is the gap since the previous review; the first card counts from page load, and the evaluation protocol reloads the page when a reviewer sits down.  
**Why:** A first version started a clock per card when it appeared, but `st.tabs` renders every tab at page load, so card N's time included cards 1 to N−1.  
**Alternative rejected:** timing reviews with a stopwatch in the sessions (less consistent between the four of us, and not saved with the cards); a per-card "Start review" button (exact, but one more click on every review).

### Ask says why there is no answer, without showing unreviewed reasons (#49, merged 12/17) — Led by 周廷威
**What:** When no approved card answers, Ask says whether a matching card is waiting for review, was sent back, was rejected, or that no card matches. Cards that are not approved are named by id and decision only, never with their reason or quote.  
**Why:** Both user-testing participants read "No approved decision found." as "no such decision", although one card was waiting and one was rejected (design rationale, finding 4).  
**Alternative rejected:** showing the full draft or rejected card, which would turn Ask into an answer from unreviewed cards, the rule R2 cared most about.

### A used-up quota is told apart from a rate limit (#51, merged 12/17) — Led by 蔡凱旭
**What:** Claude errors are reported as a timeout, no working key, a used-up quota or a rate limit, and the quota check runs before the rate-limit check.  
**Why:** In `anthropic` 2.14 the two spend-limit errors are subclasses of `RateLimitError`, so a user with no credit left was told to "wait a minute"; retrying cannot help them.  
**Alternative rejected:** none recorded in #51.

### The manual group sees only the repository as it was at #44 (#56, merged 12/17) — Led by 林彥宇, raised by 蔡尚融 and 周廷威
**What:** In the retrieval task, the manual group may use only the files at `4c5f327` and PRs and issues #1–#44, without GitHub code search, with the session runner watching.  
**Why:** The repository is public, and the ground truth and the questions committed later would give the answers away.  
**Alternative rejected:** giving participants only direct links to #1–#44, which is not how anyone searches a real project.
