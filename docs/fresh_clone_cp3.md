# Fresh-clone test on the demo commit (CP3)

Run on 2026-12-20, 00:31 Taiwan time, by 蔡凱旭 (not steward at the time; 蔡尚融's turn was 12/18–19, 林彥宇's 12/20–21), using Claude Code to type the commands. The steps are the README's "Run the prototype" section, followed in order and nothing else: a new, empty folder, no `.env`, no `ANTHROPIC_API_KEY` set, and uv's default `.venv` inside the clone.

Machine: macOS, uv 0.13.10 (installed before; README step 1 was not repeated).

| README step | What was run | Result |
| --- | --- | --- |
| 2. Clone and install | `git clone https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle.git`, then `uv sync` | cloned `main` at 48dc0b8, which is the `cp3-demo` tag; `uv sync` finished without errors |
| 4. Run the tests | `uv run pytest` | 235 passed, 4 xfailed (the four are the prompt-suite cases the keyword MOCK is known to fail: T3, E11, E12, E13) |
| 3. Start the app | `uv run streamlit run app/main.py` (with `--server.port 8611 --server.headless true`, chosen so the test could not clash with another running app) | printed a Local URL and a Network URL; `/_stcore/health` answered 200 |
| Main task, no API key | Draft as Alice → Review as Bob → Ask | Draft tab said "No ANTHROPIC_API_KEY set, so the keyword MOCK drafts the card"; the card was labelled "MOCK draft, not AI - needs human review" and saved; Bob approved it; "Why do we use polling?" answered from that card. `data/cards.json`: one card, `approved`, reviewer Bob, `drafted_by: mock`. No exceptions. |

How the main task was driven: with Streamlit's `AppTest` on the cloned `app/main.py`, not by a person in a browser. The pasted text was a three-line chat (Alice, Bob, Alice), and the decision on the card had no speaker name (#51). Because the clicks were scripted, the recorded review time is 0 s.

Not covered by this test:
- Two people on two laptops over the network (README "Two people on one network"); the app printed the Network URL, but no second device opened it.
- Drafting with Claude on the fresh clone; the prompt suite was run with Claude on the same commit instead ([run 8](prompt_suite_results/run8_claude_cp3.md), 19 of 19).

Problems found: none.
