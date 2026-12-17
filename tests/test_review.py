import json

import pytest
from streamlit.testing.v1 import AppTest

from decisiontrace import store
from decisiontrace.cards import UNKNOWN, Card
from decisiontrace.drafter import NO_DECISION, draft_card
from decisiontrace.review import review


def _card(status="draft", author="Alice"):
    return Card(
        decision="Use uv", reason="It is fast", verbatim_quote="It is fast",
        alternatives=["pip"], confidence="high", source="chat", author=author,
        drafted_by="mock", status=status, id="c1",
    )


@pytest.mark.parametrize("action, status", [("approve", "approved"), ("reject", "rejected")])
def test_review_sets_status_and_reviewer(action, status):
    card = review(_card(), "  Bob ", action)
    assert (card.status, card.reviewer) == (status, "Bob")


@pytest.mark.parametrize("reviewer", ["Alice", " alice ", "ALICE"])
def test_author_cannot_review_own_card(reviewer):
    with pytest.raises(ValueError, match="teammate"):
        review(_card(), reviewer, "approve")


@pytest.mark.parametrize("reviewer", ["", "   ", None])
def test_reviewer_name_required(reviewer):
    with pytest.raises(ValueError, match="reviewer"):
        review(_card(), reviewer, "approve")


@pytest.mark.parametrize("status", ["approved", "rejected", "needs_author"])
def test_only_drafts_can_be_reviewed(status):
    with pytest.raises(ValueError, match="Only draft"):
        review(_card(status=status), "Bob", "approve")


def test_unknown_action_and_edits_refused():
    with pytest.raises(ValueError, match="Unknown"):
        review(_card(), "Bob", "delete")
    with pytest.raises(ValueError, match="not supported"):
        review(_card(), "Bob", "approve", edits={"reason": "x"})


def test_refused_review_leaves_card_unchanged():
    card = _card()
    with pytest.raises(ValueError):
        review(card, "alice", "approve")
    assert (card.status, card.reviewer) == ("draft", None)


def _tab(tmp_path, monkeypatch, reviewer):
    path = tmp_path / "cards.json"
    store.save([_card()], path)
    monkeypatch.setattr(store, "DEFAULT_PATH", path)
    at = AppTest.from_file("../app/main.py").run()
    at.text_input(key="review_reviewer").input(reviewer)
    at.button(key="review_approve_c1").click().run()
    assert not at.exception
    return at, path


def test_tab_approves_and_saves(tmp_path, monkeypatch):
    at, path = _tab(tmp_path, monkeypatch, "Bob")
    saved = store.load(path)[0]
    assert (saved.status, saved.reviewer) == ("approved", "Bob")
    assert "approved by Bob" in at.tabs[1].success[0].value


def test_tab_shows_error_when_author_reviews(tmp_path, monkeypatch):
    at, path = _tab(tmp_path, monkeypatch, "alice")
    assert "teammate" in at.tabs[1].error[0].value
    assert store.load(path)[0].status == "draft"


def test_card_without_a_decision_cannot_be_approved_but_can_be_rejected():
    # Group 11 review (#16, F2): chit-chat reached Approved cards.
    card = draft_card("今天午餐好吃", "Alice")
    assert card.decision == UNKNOWN
    with pytest.raises(ValueError, match="no decision"):
        review(card, "Bob", "approve")
    assert card.status == "draft"
    assert review(card, "Bob", "reject").status == "rejected"


def test_card_saved_before_the_fix_with_the_old_no_decision_text_cannot_be_approved():
    # Cards in an existing data/cards.json still carry the old text as their decision.
    card = _card()
    card.decision = NO_DECISION
    with pytest.raises(ValueError, match="no decision"):
        review(card, "Bob", "approve")


def test_tab_reject_message_says_how_to_fix(tmp_path, monkeypatch):
    path = tmp_path / "cards.json"
    store.save([_card()], path)
    monkeypatch.setattr(store, "DEFAULT_PATH", path)
    at = AppTest.from_file("../app/main.py").run()
    at.text_input(key="review_reviewer").input("Bob")
    at.button(key="review_reject_c1").click().run()
    assert not at.exception
    message = at.tabs[1].success[0].value
    assert "rejected by Bob" in message
    assert "Draft tab" in message and "another teammate" in message


def test_tab_approve_message_has_no_fix_hint(tmp_path, monkeypatch):
    at, _ = _tab(tmp_path, monkeypatch, "Bob")
    assert "Draft tab" not in at.tabs[1].success[0].value


# Review time (CP1 criterion 4: reviewers' median time per card).

def test_review_records_when_and_how_long():
    card = review(_card(), "Bob", "approve", seconds=83.6)
    assert card.review_seconds == 84
    assert card.reviewed_at and card.reviewed_at.endswith("+00:00")


def test_review_without_seconds_still_records_the_time():
    card = review(_card(), "Bob", "reject")
    assert card.reviewed_at and card.review_seconds is None


def test_negative_review_time_refused_and_card_unchanged():
    card = _card()
    with pytest.raises(ValueError, match="negative"):
        review(card, "Bob", "approve", seconds=-1)
    assert (card.status, card.reviewed_at, card.review_seconds) == ("draft", None, None)


def test_refused_review_records_no_time():
    card = _card()
    with pytest.raises(ValueError):
        review(card, "alice", "approve", seconds=10)
    assert (card.reviewed_at, card.review_seconds) == (None, None)


def test_cards_saved_before_review_timing_still_load(tmp_path):
    # data/cards.json written before this change has no reviewed_at / review_seconds.
    old = _card(status="approved").to_dict()
    del old["reviewed_at"], old["review_seconds"]
    path = tmp_path / "cards.json"
    path.write_text(json.dumps([old]), encoding="utf-8")
    card = store.load(path)[0]
    assert (card.reviewed_at, card.review_seconds) == (None, None)


def test_tab_saves_review_time_and_approved_tab_shows_it(tmp_path, monkeypatch):
    at, path = _tab(tmp_path, monkeypatch, "Bob")
    saved = store.load(path)[0]
    assert saved.reviewed_at is not None
    assert saved.review_seconds is not None and saved.review_seconds >= 0
    captions = [c.value for c in at.tabs[3].caption]
    assert any(f"reviewed {saved.reviewed_at} in {saved.review_seconds} s" in c for c in captions)


def test_second_card_is_timed_from_the_first_review_not_from_page_load(tmp_path, monkeypatch):
    # st.tabs renders every tab at once, so a per-card clock would add up the time
    # spent on all earlier cards.
    import time

    now = [0.0]
    monkeypatch.setattr(time, "monotonic", lambda: now[0])
    second = _card()
    second.id = "c2"
    path = tmp_path / "cards.json"
    store.save([_card(), second], path)
    monkeypatch.setattr(store, "DEFAULT_PATH", path)
    at = AppTest.from_file("../app/main.py").run()
    at.text_input(key="review_reviewer").input("Bob")
    now[0] = 50
    at.button(key="review_approve_c1").click().run()
    now[0] = 80
    at.button(key="review_approve_c2").click().run()
    assert not at.exception
    assert [c.review_seconds for c in store.load(path)] == [50, 30]


def test_clock_restarts_when_a_new_draft_appears_after_an_empty_list(tmp_path, monkeypatch):
    # With no drafts left, the wait until the next draft must not count as review time.
    import time

    now = [0.0]
    monkeypatch.setattr(time, "monotonic", lambda: now[0])
    path = tmp_path / "cards.json"
    store.save([_card()], path)
    monkeypatch.setattr(store, "DEFAULT_PATH", path)
    at = AppTest.from_file("../app/main.py").run()
    at.text_input(key="review_reviewer").input("Bob")
    now[0] = 50
    at.button(key="review_approve_c1").click().run()
    now[0] = 500
    second = _card()
    second.id = "c2"
    store.upsert(second, path)
    at.run()
    at.text_input(key="review_reviewer").input("Bob")  # the field was not shown while the list was empty
    now[0] = 530
    at.button(key="review_approve_c2").click().run()
    assert not at.exception
    assert [c.review_seconds for c in store.load(path)] == [50, 30]


# Two people on one running app: each browser is its own session.

def test_card_reviewed_in_another_browser_meanwhile_keeps_that_review(tmp_path, monkeypatch):
    # Carol's run loads card c1 as a draft; Bob's approval is saved before her save.
    path = tmp_path / "cards.json"
    store.save([_card()], path)
    monkeypatch.setattr(store, "DEFAULT_PATH", path)
    real_update = store.update

    def bob_saves_first(card_id, change, p=store.DEFAULT_PATH):
        bobs = store.load(p)[0]
        store.upsert(review(bobs, "Bob", "approve", seconds=20), p)
        return real_update(card_id, change, p)

    at = AppTest.from_file("../app/main.py").run()
    monkeypatch.setattr(store, "update", bob_saves_first)
    at.text_input(key="review_reviewer").input("Carol")
    at.button(key="review_reject_c1").click().run()

    assert not at.exception
    assert "already approved by Bob" in at.tabs[1].warning[0].value
    saved = store.load(path)[0]
    assert (saved.status, saved.reviewer, saved.review_seconds) == ("approved", "Bob", 20)
    assert "review_reject_c1" not in [b.key for b in at.tabs[1].button]


def test_review_error_stays_after_the_list_refreshes(tmp_path, monkeypatch):
    at, _ = _tab(tmp_path, monkeypatch, "alice")
    at.run()  # what the 3-second refresh does
    assert "teammate" in at.tabs[1].error[0].value


def test_card_reviewed_in_another_browser_leaves_the_list_on_refresh(tmp_path, monkeypatch):
    path = tmp_path / "cards.json"
    store.save([_card()], path)
    monkeypatch.setattr(store, "DEFAULT_PATH", path)
    at = AppTest.from_file("../app/main.py").run()
    assert "review_approve_c1" in [b.key for b in at.tabs[1].button]

    store.update("c1", lambda c: review(c, "Bob", "approve"), path)  # another browser
    at.run()
    assert "review_approve_c1" not in [b.key for b in at.tabs[1].button]
    assert "Use uv" in at.tabs[3].markdown[0].value
