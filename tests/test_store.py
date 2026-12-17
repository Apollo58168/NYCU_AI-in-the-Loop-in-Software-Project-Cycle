import threading
import time

import pytest

from decisiontrace import store
from decisiontrace.cards import Card


def make_card(decision: str) -> Card:
    return Card(
        decision=decision,
        reason="unknown",
        verbatim_quote="unknown",
        alternatives=[],
        confidence="low",
        source="pasted text",
        author="alice",
        drafted_by="test",
    )


def test_missing_file_means_no_cards(tmp_path):
    assert store.load(tmp_path / "cards.json") == []


def test_save_and_load_round_trip_keeps_chinese(tmp_path):
    path = tmp_path / "data" / "cards.json"
    cards = [make_card("改用 polling"), make_card("Use uv")]
    store.save(cards, path)
    assert store.load(path) == cards
    assert "改用" in path.read_text(encoding="utf-8")


def test_upsert_adds_then_replaces(tmp_path):
    path = tmp_path / "cards.json"
    card = make_card("Use polling")
    store.upsert(card, path)
    card.status = "approved"
    store.upsert(card, path)
    loaded = store.load(path)
    assert len(loaded) == 1
    assert loaded[0].status == "approved"


# Two people on one running app (README, "Two people on one network").

def test_failed_save_keeps_the_old_file_and_leaves_no_temporary_file(tmp_path, monkeypatch):
    path = tmp_path / "cards.json"
    store.save([make_card("Use polling")], path)
    before = path.read_text(encoding="utf-8")

    def crash(src, dst):
        raise OSError("disk full")

    monkeypatch.setattr(store.os, "replace", crash)
    with pytest.raises(OSError):
        store.save([make_card("Use SSE"), make_card("Use uv")], path)
    assert path.read_text(encoding="utf-8") == before
    assert [p.name for p in tmp_path.iterdir()] == ["cards.json"]


def test_saved_file_is_readable_by_others(tmp_path):
    path = tmp_path / "cards.json"
    store.save([make_card("Use polling")], path)
    assert path.stat().st_mode & 0o777 == 0o644


def test_sessions_saving_at_the_same_time_lose_no_card(tmp_path, monkeypatch):
    # Each Streamlit session is a thread. Without the lock, two sessions both read
    # the old list and the second save drops the first session's card.
    path = tmp_path / "cards.json"
    store.save([], path)
    real_load = store.load

    def slow_load(p=store.DEFAULT_PATH):
        cards = real_load(p)
        time.sleep(0.01)  # widen the gap between reading and saving
        return cards

    monkeypatch.setattr(store, "load", slow_load)
    cards = [make_card(f"Decision {i}") for i in range(8)]
    threads = [threading.Thread(target=store.upsert, args=(c, path)) for c in cards]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert {c.id for c in real_load(path)} == {c.id for c in cards}


def test_update_changes_the_saved_card_not_a_stale_copy(tmp_path):
    path = tmp_path / "cards.json"
    card = make_card("Use polling")
    store.save([card], path)
    other = store.load(path)[0]  # another session's copy
    other.status = "approved"
    store.upsert(other, path)

    seen = []
    store.update(card.id, lambda saved: seen.append(saved.status), path)
    assert seen == ["approved"]  # not the "draft" this session still holds


def test_update_saves_nothing_when_the_change_refuses(tmp_path):
    path = tmp_path / "cards.json"
    store.save([make_card("Use polling")], path)
    before = path.read_text(encoding="utf-8")
    card_id = store.load(path)[0].id

    def refuse(saved):
        saved.status = "approved"
        raise ValueError("not allowed")

    with pytest.raises(ValueError, match="not allowed"):
        store.update(card_id, refuse, path)
    assert path.read_text(encoding="utf-8") == before


def test_update_of_a_card_that_was_reset_away_says_so(tmp_path):
    path = tmp_path / "cards.json"
    store.save([], path)
    with pytest.raises(ValueError, match="no longer saved"):
        store.update("gone1234", lambda saved: None, path)
