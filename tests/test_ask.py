import pytest
from streamlit.testing.v1 import AppTest

from decisiontrace import store
from decisiontrace.ask import (
    NO_ANSWER,
    NOT_RECORDED_NOTE,
    REJECTED_NOTE,
    SENT_BACK_NOTE,
    WAITING_NOTE,
    answer,
    tokens,
)
from decisiontrace.cards import Card


def make_card(decision, reason, status="approved", alternatives=(), created_at="2026-11-20T00:00:00+00:00"):
    return Card(
        decision=decision,
        reason=reason,
        verbatim_quote="unknown",
        alternatives=list(alternatives),
        confidence="medium",
        source="pasted text",
        author="alice",
        drafted_by="mock",
        status=status,
        reviewer="bob" if status == "approved" else None,
        created_at=created_at,
    )


POLLING = make_card("Use polling for live updates", "WebSockets kept dropping behind the proxy", alternatives=["WebSockets"])
SQLITE = make_card("Store data in SQLite", "No server to run for a class project")
CHINESE = make_card("改用 Streamlit 做介面", "因為四個人都會 Python")


def test_tokens_split_words_and_chinese_bigrams():
    assert tokens("Why did we pick WebSockets?") == {"pick", "websockets"}
    assert tokens("改用輪詢") == {"改用", "用輪", "輪詢"}


def test_best_matching_approved_card_answers():
    result = answer("Why polling instead of WebSockets?", [SQLITE, POLLING])
    assert result.card_ids == [POLLING.id]
    assert "Use polling for live updates" in result.text
    assert "WebSockets kept dropping behind the proxy" in result.text


def test_chinese_question_matches_chinese_card():
    result = answer("我們為什麼改用 Streamlit？", [POLLING, CHINESE])
    assert result.card_ids == [CHINESE.id]


NOT_RECORDED = f"{NO_ANSWER}\n\n{NOT_RECORDED_NOTE}"


@pytest.mark.parametrize("status", ["draft", "rejected", "needs_author"])
def test_cards_that_are_not_approved_are_never_used(status):
    unapproved = make_card("Use polling for live updates", "proxy drops sockets", status=status)
    result = answer("polling", [unapproved])
    assert result.card_ids == []
    assert result.text.startswith(NO_ANSWER)
    # Named so the reader knows it exists, but its reason is never shown as an answer.
    assert "proxy drops sockets" not in result.text


def test_matching_card_waiting_for_review_is_named():
    waiting = make_card("Use polling for live updates", "proxy drops sockets", status="draft")
    result = answer("Why polling?", [SQLITE, waiting])
    assert (result.waiting_ids, result.sent_back_ids, result.rejected_ids) == ([waiting.id], [], [])
    assert result.text == (
        f"{NO_ANSWER}\n\n{WAITING_NOTE}\n- [{waiting.id}] Use polling for live updates"
    )


def test_matching_card_sent_back_to_its_author_is_named_without_review_advice():
    # review() accepts only drafts, so "approve or reject it in the Review tab"
    # would be advice the reader cannot follow for a card sent back to its author.
    sent_back = make_card("Use polling for live updates", "proxy drops sockets", status="needs_author")
    result = answer("Why polling?", [SQLITE, sent_back])
    assert (result.waiting_ids, result.sent_back_ids, result.rejected_ids) == ([], [sent_back.id], [])
    assert result.text == (
        f"{NO_ANSWER}\n\n{SENT_BACK_NOTE}\n- [{sent_back.id}] Use polling for live updates"
    )
    assert "Review tab" not in result.text


def test_matching_rejected_card_is_named():
    rejected = make_card("Switch to server-sent events", "polling felt slow", status="rejected")
    result = answer("Did we switch to server-sent events?", [POLLING, rejected])
    assert (result.waiting_ids, result.rejected_ids) == ([], [rejected.id])
    assert result.text == (
        f"{NO_ANSWER}\n\n{REJECTED_NOTE}\n- [{rejected.id}] Switch to server-sent events"
    )
    assert NOT_RECORDED_NOTE not in result.text


def test_waiting_sent_back_and_rejected_cards_are_all_named():
    waiting = make_card("Use polling for live updates", "simple", status="draft")
    sent_back = make_card("Keep polling every 5 seconds", "unknown", status="needs_author")
    rejected = make_card("Stop polling, use SSE", "polling was slow", status="rejected")
    result = answer("polling", [rejected, sent_back, waiting])
    assert (result.waiting_ids, result.sent_back_ids, result.rejected_ids) == (
        [waiting.id], [sent_back.id], [rejected.id]
    )
    assert result.text.index(WAITING_NOTE) < result.text.index(SENT_BACK_NOTE) < result.text.index(REJECTED_NOTE)


def test_weak_match_with_a_draft_is_not_named():
    # Same rule as for answers: a long question needs two shared keywords, so a
    # draft that shares only "server" is not offered as the missing decision.
    draft = make_card("Rent a server for the demo", "the lab machines are slow", status="draft")
    result = answer("Did we switch the live board to server-sent events?", [draft])
    assert result.waiting_ids == []
    assert result.text == NOT_RECORDED


def test_no_match_says_it_was_never_recorded():
    result = answer("What colour is the logo?", [POLLING, SQLITE, CHINESE])
    assert result.text == NOT_RECORDED
    assert (result.card_ids, result.waiting_ids, result.sent_back_ids, result.rejected_ids) == ([], [], [], [])


def test_question_of_only_common_words_gives_fallback():
    assert answer("What did we decide?", [POLLING]).text == NOT_RECORDED


def test_no_cards_gives_fallback():
    assert answer("polling", []).text == NOT_RECORDED


@pytest.mark.parametrize("question", ["", "   ", "\n"])
def test_empty_question_raises(question):
    with pytest.raises(ValueError):
        answer(question, [POLLING])


def test_tie_lists_newer_card_first():
    old = make_card("Use polling", "simple", created_at="2026-11-01T00:00:00+00:00")
    new = make_card("Stop polling, use SSE", "polling was slow", created_at="2026-11-20T00:00:00+00:00")
    assert answer("polling", [old, new]).card_ids == [new.id, old.id]


def test_unknown_reason_is_shown_as_unknown():
    card = make_card("Use polling", "unknown")
    assert "Reason: unknown" in answer("polling", [card]).text


def _ask(tmp_path, monkeypatch, question, cards):
    path = tmp_path / "cards.json"
    store.save(cards, path)
    monkeypatch.setattr(store, "DEFAULT_PATH", path)
    at = AppTest.from_file("../app/main.py").run()
    at.text_input(key="ask_question").input(question)
    at.button(key="ask_button").click().run()
    assert not at.exception
    return at


def test_tab_shows_answer_and_source_card(tmp_path, monkeypatch):
    at = _ask(tmp_path, monkeypatch, "Why polling?", [POLLING, SQLITE])
    shown = " ".join(m.value for m in at.markdown)
    assert "Use polling for live updates" in shown
    assert "Source card" in shown
    assert any("approved by bob" in c.value for c in at.caption)


def test_tab_shows_error_for_empty_question(tmp_path, monkeypatch):
    at = _ask(tmp_path, monkeypatch, "   ", [POLLING])
    assert at.error
    assert "Source card" not in " ".join(m.value for m in at.markdown)


def test_tab_shows_error_for_broken_data_file(tmp_path, monkeypatch):
    path = tmp_path / "cards.json"
    path.write_text("not json", encoding="utf-8")
    monkeypatch.setattr(store, "DEFAULT_PATH", path)
    at = AppTest.from_file("../app/main.py").run()
    at.text_input(key="ask_question").input("polling")
    at.button(key="ask_button").click().run()
    assert not at.exception
    assert at.error


def test_tab_says_a_matching_card_is_waiting_for_review(tmp_path, monkeypatch):
    waiting = make_card("Use polling for live updates", "proxy drops sockets", status="draft")
    at = _ask(tmp_path, monkeypatch, "Why polling?", [SQLITE, waiting])
    shown = " ".join(i.value for i in at.info)
    assert "waiting for review" in shown
    assert f"[{waiting.id}] Use polling for live updates" in shown
    assert "proxy drops sockets" not in shown
    assert "Source card" not in " ".join(m.value for m in at.markdown)


def test_tab_says_when_nothing_was_recorded(tmp_path, monkeypatch):
    at = _ask(tmp_path, monkeypatch, "What colour is the logo?", [POLLING])
    # at.info also holds the Review tab's "No draft cards" note, since every tab renders.
    assert NOT_RECORDED in [i.value for i in at.info]
