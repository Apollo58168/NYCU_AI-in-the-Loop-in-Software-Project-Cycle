# AI Usage Guidelines

Status: Week 3 draft, with three rules rewritten on 2026-11-24 (Week 12 lab) so a teammate can check them from a pull request, and the list of tools in Section 1 updated on 2026-12-14 after CP2 feedback (A3).

## 1. Tools, Uses, and Boundaries

- Since the walking skeleton (2026-11-23), every member uses **Claude Code** (Claude Opus 5.5) for repository work: code, tests, documentation, and running the prompt suite. We do not merge its output until a human has read the diff, can explain it, and has run the relevant checks. `PROMPT_LOG.md` records which tool and model produced each kept output. OpenAI Codex (GPT-5) was used only once, for the Week 3 documents (PROMPT_LOG.md, 2026-09-21).
- Chat assistants may be used to brainstorm requirements, compare design alternatives or explain unfamiliar concepts. They may propose options, but the team makes the final product and architecture decisions and records significant choices in `DECISIONS.md`.
- A second model's agreement is not proof of correctness. Claims that affect the project must still be checked against source documentation, code or tests.
- DecisionTrace itself calls Claude through the Anthropic API (`decisiontrace/llm.py`, see `CLAUDE.md`). That use is governed by the DecisionTrace rules below, not by this list of team tools.
- When AI wrote code or tests in a PR, the "How I checked it" section names (a) one deliberate break of the new code, such as a removed check or a changed condition, and how many tests failed because of it, and (b) at least one input the author tried by hand in the running app that is not already a test case, and what the app showed. A PR without both is not approved.
- Authentication, authorization, secrets, privacy-sensitive data handling, destructive data operations, and other security-critical behavior must be designed and reviewed by humans. Real credentials, personal information, or confidential data must never be pasted into an AI tool.
- In DecisionTrace, AI may extract, summarize, and suggest a decision candidate from GitHub pull requests, issues, commits, and meeting notes. Each candidate contains a decision, reason, source references, alternatives, confidence, and review status.
- DecisionTrace's AI must not publish a candidate as an official team decision or write it directly to the official decision log. A human reviewer must approve, edit, or reject every candidate; only an approved or human-edited candidate may become official.
- DecisionTrace must not present an inferred reason as a fact. When the source material does not support a field, the AI must mark it as unknown or lower its confidence instead of inventing missing context. Confidence is a review signal, not proof that the candidate is correct.

## 2. Documenting AI Interactions

- An entry is required in the prompt engineering log whenever an AI interaction produces code, text, an evaluation method, or a design recommendation that is retained in the repository. Each entry records the date, tool and model when known, prompt or concise prompt summary, output summary, what was retained or changed, and the reason for that decision.
- One-off syntax lookups, explanations, or debugging questions do not require a log entry when their output is not copied into the repository and does not change a project decision.
- Every pull request fills the template's "AI assistance" section: the tool and model, the files or functions the AI generated, the instruction in one line, and what the author changed afterwards and why. "Written with Claude Code" or a bare link to `PROMPT_LOG.md` does not meet this rule, and the steward asks for the section before approving. The PR description summarizes the contribution; it does not duplicate the full interaction transcript.
- If an AI suggestion changes the team's requirements, architecture, data model, evaluation method, or another significant approach, the team records the decision and its reasoning in `DECISIONS.md`. The prompt log records the interaction, while `DECISIONS.md` records the team's decision.
- The collaboration log records human coordination: who contributed or reviewed, important handoffs, unresolved disagreements, and how the team resolved them. It does not repeat prompts or routine Git activity that is already visible in commits and pull requests.
- During collaboration, the contributor who used AI must be able to explain the retained output to another teammate. Review comments and resulting changes remain in the pull request and may be linked from the collaboration log rather than copied into it.

## 3. Resolving Disagreements About AI Output

- Correctness and safety are decided using evidence: the relevant tests pass, the change satisfies the agreed requirements, and authoritative documentation supports external claims. A PR is merged only after a teammate other than the author approves it with at least one comment that asks a question or names a specific file, line or case. "LGTM" or an empty approval does not count, and no PR is merged without such an approval.
- Style disagreements are resolved using the repository's formatter, linter, and documented conventions rather than personal preference.
- If evidence reveals a defect or unresolved risk, the AI-generated output is revised or rejected even when most teammates prefer it. A vote is not a substitute for evidence.
- If the available evidence does not resolve the disagreement, the code steward makes the final merge decision after hearing both positions. The team records a one-sentence explanation in `DECISIONS.md` when the decision is significant.
- The person who wrote the prompt does not receive special authority over the output. The same review and acceptance criteria apply to human-written and AI-assisted work.
