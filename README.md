# NYCU_AI-in-the-Loop-in-Software-Project-Cycle

- [AI Usage Guidelines](AI_GUIDELINES.md)
- [Evaluation Plan](EVALUATION_PLAN.md)
- [Prompt Engineering Log](PROMPT_LOG.md)
- [Prompt Test Suite](docs/prompt_test_suite.md)
- [CLAUDE.md: the AI in DecisionTrace](CLAUDE.md) and its [prompt card](docs/PROMPT_CARD.md)

**Current status (2026-12-20, CP3, demo commit `cp3-demo` = 48dc0b8):** the full loop works: Draft → Review by a teammate who is not the author → Ask and Approved cards, and two people can share one running app over a local network (below; tested so far with two browser sessions opening the Network URL, not yet on two laptops). No API key is needed to run the app or the tests: without `ANTHROPIC_API_KEY` the Draft tab uses the keyword MOCK (`decisiontrace/drafter.py`), and every card says which one drafted it. To draft with Claude, set the environment variable `ANTHROPIC_API_KEY` (or copy `.env.example` to `.env` and fill it in; `.env` is never committed). On the demo commit Claude passes 19 of 19 prompt-test-suite cases ([run 8](docs/prompt_suite_results/run8_claude_cp3.md)), and a fresh clone followed this README without problems ([record](docs/fresh_clone_cp3.md)). Ask uses keyword matching (`decisiontrace/ask.py`), not AI.

## Run the prototype

DecisionTrace is a Python 3.12 app built with Streamlit and managed with [uv](https://docs.astral.sh/uv/).
uv installs the right Python version and every dependency into `.venv/` inside this folder.

1. Install uv (once per machine): see [Installing uv](https://docs.astral.sh/uv/getting-started/installation/).
   On macOS or Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`.
2. Clone the repository and install the dependencies:

   ```sh
   git clone https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle.git
   cd NYCU_AI-in-the-Loop-in-Software-Project-Cycle
   uv sync
   ```

3. Start the app and open the URL it prints (usually http://localhost:8501):

   ```sh
   uv run streamlit run app/main.py
   ```

4. Run the tests:

   ```sh
   uv run pytest
   ```

Cards are stored in `data/cards.json`, which is not committed. Delete that file to start from an empty state.

### Two people on one network

One person starts the app and the others open it from their own laptops, so the author and the reviewer each use their own screen:

1. On one laptop, start the app as in step 3. Streamlit prints a **Network URL**, for example `http://192.168.1.23:8501`.
2. On the other laptop, on the same Wi-Fi, open that Network URL. On macOS, allow incoming connections for Python if asked. If the page does not load, the Wi-Fi may block devices from reaching each other (campus networks often do); use a phone hotspot instead.
3. Each person enters their own name in the Draft or Review tab.

Everyone works on the same `data/cards.json`. The Review and Approved cards tabs refresh every 3 seconds, so a draft saved on one laptop appears in the other's Review tab, and an approved card in Approved cards, without reloading the page. Saves are safe when two people click at the same moment: each save replaces the file in one step, and a card reviewed in another browser in the meantime keeps that review. Run only one copy of the app on the data folder. There is no login, so anyone on the network who has the URL can open the app: stop it (Ctrl+C) when you are done.

## Code layout

| Path | What it is | Module owner |
| --- | --- | --- |
| `decisiontrace/cards.py` | `Card` and the verbatim-quote check (`check_quote`) | A |
| `decisiontrace/store.py` | Load and save cards as JSON; atomic saves, safe when two people use one app | A |
| `app/main.py` | The page and its four tabs | A |
| `app/tab_draft.py` | Draft tab | D |
| `app/tab_review.py` | Review tab | B |
| `app/tab_ask.py` | Ask tab | C |
| `app/tab_cards.py` | Approved cards tab | A |
| `decisiontrace/prompt_suite.py`, `tests/prompt_suite/cases.json` | Prompt test suite for the drafter (`uv run python -m decisiontrace.prompt_suite`) | A |
| `decisiontrace/drafter.py`, `decisiontrace/llm.py`, `prompts/draft_card.md` | Drafter: MOCK without a key, Claude with one; the system prompt ([prompt card](docs/PROMPT_CARD.md)) | D |
| `app/sidebar.py` | Load sample data / reset data | C |
| `decisiontrace/sample_data.py` | The fixed sample team history | C |
| `decisiontrace/eval_stats.py`, `docs/eval/` | CP3 evaluation: protocol, raw session sheet, and the CP1 §4 summary (`uv run python -m decisiontrace.eval_stats docs/eval/sessions.csv`) | B |

## Try it in five steps

Two people (or one person playing both) can do the whole loop in about five minutes:

1. In the sidebar, press **Load sample data**. It replaces any saved cards with a small team history: four approved decisions, one rejected card and one draft.
2. **Ask** tab: ask `Why do we use polling?`. The answer cites the approved card with its quote. Then ask `Did we switch to server-sent events?`: there is no approved answer, and Ask says that a matching card was rejected in review. A question that matches nothing says the decision may never have been recorded.
3. **Draft** tab: enter your name as the author, open **Sample discussion to paste in the Draft tab** in the sidebar, paste the text, press **Draft card**, then **Save as draft**.
4. **Review** tab: before reviewing, ask `Why is every pull request tested automatically?` in the **Ask** tab: Ask says the matching card is waiting for review. Then the second person enters a different name in the Review tab and approves or rejects the card. The author cannot review their own card. Once it is approved, the same question is answered from it.
5. **Approved cards** tab: approved decisions are listed newest first. To start over, tick the confirmation box in the sidebar and press **Reset data**.
