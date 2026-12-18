"""Local JSON storage for decision cards.

Two people can use one running app over a local network (README, "Two people
on one network"). Streamlit serves every browser from one process, one thread
per session, so:

- every save writes a temporary file and renames it over `cards.json`, so a
  reader never sees a half-written file and a failed save keeps the old one;
- every load-change-save runs under one lock, so two sessions saving at the
  same moment cannot drop each other's card.
"""

from __future__ import annotations

import json
import os
import tempfile
import threading
from collections.abc import Callable
from pathlib import Path

from .cards import Card

DEFAULT_PATH = Path("data/cards.json")

# shortcut: a thread lock covers the sessions of one `streamlit run`. Two apps
# started on the same folder are not covered; a file lock (fcntl / msvcrt)
# would be needed for that, and the README says to run one app only.
_lock = threading.RLock()


def load(path: Path = DEFAULT_PATH) -> list[Card]:
    """Return all stored cards; an absent file means no cards yet."""
    if not path.exists():
        return []
    return [Card.from_dict(d) for d in json.loads(path.read_text(encoding="utf-8"))]


def save(cards: list[Card], path: Path = DEFAULT_PATH) -> None:
    """Replace every stored card with `cards`, in one atomic step."""
    with _lock:
        _write(cards, path)


def upsert(card: Card, path: Path = DEFAULT_PATH) -> None:
    """Insert the card, or replace the stored card with the same id."""
    with _lock:
        cards = load(path)
        for i, existing in enumerate(cards):
            if existing.id == card.id:
                cards[i] = card
                break
        else:
            cards.append(card)
        _write(cards, path)


def update(card_id: str, change: Callable[[Card], object], path: Path = DEFAULT_PATH) -> Card:
    """Apply `change` to the stored card with this id and save it, as one step.

    The card is read again under the lock, so `change` sees what another
    session saved since this page was drawn (for example, a card that another
    reviewer has just approved). If `change` raises, nothing is saved.
    """
    with _lock:
        cards = load(path)
        for card in cards:
            if card.id == card_id:
                change(card)
                _write(cards, path)
                return card
    raise ValueError(f"Card {card_id} is no longer saved; someone may have reset the data.")


def _write(cards: list[Card], path: Path) -> None:
    text = json.dumps([c.to_dict() for c in cards], ensure_ascii=False, indent=2)
    path.parent.mkdir(parents=True, exist_ok=True)
    # The temporary file is in the same folder, so os.replace is a rename on one
    # file system, which is atomic on macOS, Linux and Windows.
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, 0o644)  # mkstemp creates 0600; keep the mode a plain write gives
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except FileNotFoundError:
            pass
        raise
