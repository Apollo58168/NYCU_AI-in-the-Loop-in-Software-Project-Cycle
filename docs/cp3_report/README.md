# CP3 final report — sources

The report PDF (`Group07_CP3_report.pdf`) is built from these Markdown files. **Each section is added by its author in their own PR**, so the PR history shows who wrote which part. The Team process section links to those PRs.

| File | Section (points) | Author | Full draft | Final |
| --- | --- | --- | --- | --- |
| `01_technical.md` | Technical (15) | 蔡凱旭 | 12/19 | 12/20 |
| `02_design.md` | Design (8) | 周廷威 | 12/19 | 12/20 |
| `03_evaluation.md` | Evaluation (20) | 林彥宇 | 12/19 | 12/20 |
| `04_team_process.md` | Team process and retrospective (12) | 蔡尚融, with one paragraph from each member | 12/19 | 12/20 |
| `05_appendix_links.md` | Appendix of links | 林彥宇 | 12/19 | 12/21 (demo commit) |

The PDF is assembled by 林彥宇 on 12/20. Screenshots go in `docs/cp3_report/img/`.

**Building the PDF:** `uv run python -m decisiontrace.report_build` writes `build/Group07_CP3_report.pdf` from every `0*.md` file here, in file-name order. It needs [tectonic](https://tectonic-typesetting.github.io/) (`brew install tectonic`) and the macOS fonts Helvetica Neue, Menlo and PingFang TC. Without them, `--tex-only` still writes the LaTeX file. A section that uses HTML or a code block stops the build and names the file and line, so check your section with `--tex-only` before opening its PR.

## What each section must contain (CP3 page, "What to Submit" and the grading table)

- **Technical:**
  - what we built, how it works, and the key architectural decisions
  - which AI approach we chose (one prompt, prompt + context, workflow or agent) and **why**
  - what the model decides and what our code decides
  - **what users see when the AI is wrong, slow or unavailable**
- **Design:**
  - the UX decisions and what shaped them
  - what we learned from user testing
  - **what changed in Phase 3**
- **Evaluation:**
  - the evidence we collected, what it shows, and what we would test with more time
  - **outcome evidence** that the tool reduces the collaboration problem ("users said they liked it" does not count)
  - a method a reader can follow
  - results that include what didn't work, and honest limitations
  - the prompt test suite results on the final version
- **Team process:**
  - how we really worked, backed by the repository
  - who did what, **including who wrote which part of this report**
  - what went well and what did not
  - **three specific things we would do differently that another team could act on**
- **Appendix:** the repository, **the commit we demoed**, the README, DECISIONS.md, and everything else we cite. Fixes made after 12/21 are listed.

## Writing rules

- We are graded on evidence, not claims: link the PR, commit, file or data row behind every claim.
- Numbers come from the raw records (`docs/eval/sessions.csv`, `docs/prompt_suite_results/`), never retyped from memory.
- If something was not measured, say so.
- Plain Markdown only: `#`/`##` headings, paragraphs, `-` lists, pipe tables, links, `` `code` ``. No HTML.
