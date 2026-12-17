"""Review tab (module B): a teammate approves or rejects each draft card.

Streamlit reruns this file on every click. After each Approve or Reject the
page is rerun, so a saved card leaves the list; the result message is kept in
st.session_state so it survives that rerun.

The card list is a fragment that reruns every REFRESH_SECONDS, so a draft
saved in another browser appears, and a card another reviewer has reviewed
leaves the list, without reloading the page. Only this part reruns, so the
Draft and Ask tabs keep what is typed in them.
"""

import time

import streamlit as st

from decisiontrace import store
from decisiontrace.drafter import MOCK
from decisiontrace.review import review

MOCK_LABEL = "MOCK draft, not AI - needs human review"
REFRESH_SECONDS = 3


def render() -> None:
    st.subheader("Review draft cards")
    st.caption("Check each card against its quote. You cannot review a card you wrote.")
    _cards()


@st.fragment(run_every=REFRESH_SECONDS)
def _cards() -> None:
    # The result of the last review stays until the next one; popping it would
    # clear it on the next refresh, before the reviewer has read it. An error is
    # shown under its card while that card is still listed.
    last = st.session_state.get("review_result")
    kind, text, last_id = last if last else (None, None, None)

    try:
        cards = store.load(store.DEFAULT_PATH)
    except Exception as exc:  # a broken data file must not crash the page
        st.error(f"Could not read the saved cards: {exc}")
        return

    drafts = [c for c in cards if c.status == "draft"]
    if kind and not (kind == "error" and last_id in {c.id for c in drafts}):
        getattr(st, kind)(text)
    if not drafts:
        # Restart the clock when drafts next appear, not from the last review.
        st.session_state.pop("review_clock", None)
        st.info("No draft cards to review. Draft one in the Draft tab.")
        return

    reviewer = st.text_input("Your name (reviewer)", key="review_reviewer")

    # One clock per browser session, restarted after each review, so a card's time
    # is the gap since the previous review. st.tabs renders every tab on load, so
    # the first card counts from page load. shortcut: reload the page when the
    # reviewer starts; a per-card "Start" button would be exact.
    started = st.session_state.setdefault("review_clock", time.monotonic())

    for card in drafts:
        with st.container(border=True):
            if card.drafted_by == MOCK:
                st.warning(MOCK_LABEL)
            st.markdown(f"**Decision:** {card.decision}")
            st.markdown(f"**Reason:** {card.reason}")
            st.markdown(f"**Quote:** {card.verbatim_quote}")
            if card.alternatives:
                st.markdown(f"**Alternatives:** {', '.join(card.alternatives)}")
            st.markdown(f"**Confidence:** {card.confidence}")
            for warning in card.warnings:
                st.warning(warning)
            st.caption(
                f"Card {card.id} · written by {card.author} · source: {card.source} · "
                f"drafted by {card.drafted_by}"
            )
            if kind == "error" and last_id == card.id:
                st.error(text)

            approve_col, reject_col = st.columns(2)
            action = None
            if approve_col.button("Approve", key=f"review_approve_{card.id}"):
                action = "approve"
            if reject_col.button("Reject", key=f"review_reject_{card.id}"):
                action = "reject"
            if action is None:
                continue

            seconds = time.monotonic() - started
            try:
                # Read the card again under the store's lock: another reviewer may have
                # reviewed it since this list was drawn, and that review must not be lost.
                card = store.update(
                    card.id,
                    lambda saved: _review_saved(saved, reviewer, action, seconds),
                    store.DEFAULT_PATH,
                )
            except AlreadyReviewed as exc:
                result = ("warning", str(exc))
            except ValueError as exc:
                result = ("error", str(exc))
            except Exception as exc:  # a failed save must not crash the page
                result = ("error", f"Could not save the card: {exc}")
            else:
                message = f"Card {card.id} {card.status} by {card.reviewer}."
                if card.status == "rejected":
                    message += (
                        " To fix it, the author pastes the corrected discussion in the Draft tab, "
                        "saves a new draft, and asks another teammate to review it."
                    )
                result = ("success", message)
                st.session_state["review_clock"] = time.monotonic()
            st.session_state["review_result"] = (*result, card.id)
            st.rerun()


class AlreadyReviewed(ValueError):
    """Another reviewer reviewed the card after this list was drawn."""


def _review_saved(card, reviewer: str, action: str, seconds: float) -> None:
    if card.status != "draft":
        raise AlreadyReviewed(
            f"Card {card.id} was already {card.status} by {card.reviewer}; "
            "it has left the list."
        )
    review(card, reviewer, action, seconds=seconds)
