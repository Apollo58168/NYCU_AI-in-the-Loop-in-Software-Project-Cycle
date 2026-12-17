"""Answer questions from approved decision cards only (module C).

Matching is plain keyword overlap, no AI: the question and each card are cut
into tokens, and cards are ranked by how many tokens they share with the
question. English is split into words; Chinese has no spaces, so each run of
Chinese characters is cut into overlapping two-character pieces (bigrams).

An answer uses up to MAX_SOURCES cards and cites each one by id and verbatim
quote, so the reader can check every statement against its source. When no
approved card matches, the answer says why: a matching card is still waiting
for review, was sent back to its author, or was rejected, or nothing matches
at all. Those
cards are named by id and decision only; their reason and quote are never
shown, because no teammate has accepted them.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .cards import Card

NO_ANSWER = "No approved decision found."
WAITING_NOTE = (
    "A matching card is waiting for review, so it is not an answer yet. "
    "A teammate who did not write it can approve or reject it in the Review tab:"
)
SENT_BACK_NOTE = (
    "A matching card was sent back to its author to add what is missing, so it "
    "is not an answer yet:"
)
REJECTED_NOTE = (
    "A matching card was rejected in review, so the team did not accept it "
    "as a decision:"
)
NOT_RECORDED_NOTE = (
    "No card matches this question, approved or not, so this decision or its "
    "reason may never have been recorded. Check the original discussion or ask the team."
)
MAX_SOURCES = 3

# Words that appear in almost every question or card, so matching on them
# would make an unrelated card look relevant.
_STOP_WORDS = {
    "a", "about", "an", "and", "are", "as", "at", "be", "by", "did", "do",
    "does", "for", "from", "how", "in", "is", "it", "of", "on", "or", "our",
    "so", "that", "the", "this", "to", "us", "was", "we", "were", "what",
    "when", "which", "who", "why", "will", "with",
    "decide", "decided", "decision", "decisions", "choose", "chose", "chosen",
    # "use" starts most decisions ("Use polling ..."), so sharing it says nothing.
    "use", "used", "uses", "using",
}
_STOP_BIGRAMS = {
    "我們", "為什", "什麼", "決定", "怎麼", "是否", "為何", "哪個", "一個", "這個",
}

_WORD = re.compile(r"[a-z0-9]+")
_CJK_RUN = re.compile(r"[㐀-䶿一-鿿]+")


@dataclass
class Answer:
    text: str
    card_ids: list[str] = field(default_factory=list)  # approved cards cited
    waiting_ids: list[str] = field(default_factory=list)  # matching drafts, not reviewed yet
    sent_back_ids: list[str] = field(default_factory=list)  # matching, sent back to the author
    rejected_ids: list[str] = field(default_factory=list)  # matching, rejected


def tokens(text: str) -> set[str]:
    """Lowercase words plus Chinese character bigrams, minus stop words."""
    text = text.lower()
    found = {w for w in _WORD.findall(text) if len(w) > 1 and w not in _STOP_WORDS}
    for run in _CJK_RUN.findall(text):
        if len(run) == 1:
            found.add(run)
        found.update(run[i : i + 2] for i in range(len(run) - 1))
    return found - _STOP_BIGRAMS


def _card_tokens(card: Card) -> set[str]:
    return tokens(" ".join([card.decision, card.reason, *card.alternatives]))


def _matching(question: str, cards: list[Card], statuses: tuple[str, ...]) -> list[Card]:
    """Cards with one of `statuses` that match the question, best first, at most MAX_SOURCES.

    A card counts as relevant when it shares at least one keyword with a short
    question, or at least two with a question of four or more keywords, so one
    stray shared word such as "server" does not make an unrelated card the
    answer. (A share of the question's keywords does not work for Chinese: a
    long Chinese sentence turns into many character pairs, and the real
    match was dropped.) It must also share at least half as many keywords as
    the best card. Equal scores put the newer card first, since a later
    decision may have replaced an earlier one.
    """
    wanted = tokens(question)
    scored = [
        (len(wanted & _card_tokens(card)), card)
        for card in cards
        if card.status in statuses
    ]
    needed = 1 if len(wanted) <= 3 else 2
    scored = [(score, card) for score, card in scored if score >= needed]
    if not scored:
        return []
    scored.sort(key=lambda sc: (sc[0], sc[1].created_at), reverse=True)
    best_score = scored[0][0]
    return [card for score, card in scored if 2 * score >= best_score][:MAX_SOURCES]


def rank(question: str, cards: list[Card]) -> list[Card]:
    """Approved cards that match the question, best first, at most MAX_SOURCES."""
    return _matching(question, cards, ("approved",))


def _cite(card: Card) -> str:
    return (
        f"[{card.id}] {card.decision} (drafted {card.created_at[:10]})\n"
        f"Reason: {card.reason}\n"
        f'Quote: "{card.verbatim_quote}"'
    )


def _named(cards: list[Card]) -> str:
    return "\n".join(f"- [{card.id}] {card.decision}" for card in cards)


def _not_found(question: str, cards: list[Card]) -> Answer:
    """Say why there is no answer: waiting for review, sent back, rejected, or not recorded.

    Only drafts get the Review tab advice: review() accepts nothing else, so a
    card sent back to its author has its own note.
    """
    waiting = _matching(question, cards, ("draft",))
    sent_back = _matching(question, cards, ("needs_author",))
    rejected = _matching(question, cards, ("rejected",))
    parts = [NO_ANSWER]
    for note, found in ((WAITING_NOTE, waiting), (SENT_BACK_NOTE, sent_back), (REJECTED_NOTE, rejected)):
        if found:
            parts.append(f"{note}\n{_named(found)}")
    if not (waiting or sent_back or rejected):
        parts.append(NOT_RECORDED_NOTE)
    return Answer(
        "\n\n".join(parts),
        [],
        [c.id for c in waiting],
        [c.id for c in sent_back],
        [c.id for c in rejected],
    )


def answer(question: str, cards: list[Card]) -> Answer:
    """Answer from the best-matching approved cards, citing each one.

    Raises ValueError for an empty question. Only approved cards are used as
    an answer. If none matches, the text starts with NO_ANSWER and says why:
    the matching cards that are waiting for review, were sent back to their
    author, or were rejected (by id and decision only), or NOT_RECORDED_NOTE when no card matches at all. A reason
    or quote that is "unknown" stays "unknown": nothing is filled in.
    """
    if not question or not question.strip():
        raise ValueError("Please type a question.")

    sources = rank(question, cards)
    if not sources:
        return _not_found(question, cards)
    return Answer("\n\n".join(_cite(c) for c in sources), [c.id for c in sources])
