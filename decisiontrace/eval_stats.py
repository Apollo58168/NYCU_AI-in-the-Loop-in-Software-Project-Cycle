"""Summarise the CP3 evaluation against the CP1 §4 pass/fail criteria.

Inputs are the raw records: `docs/eval/sessions.csv` (one row per retrieval
answer) and the reviewed cards exported from the app (`data/cards.json`).
Usage:
    uv run python -m decisiontrace.eval_stats docs/eval/sessions.csv --cards docs/eval/review_cards.json
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from statistics import median

TIME_CAP = 360  # seconds; a timeout counts as incorrect and as 360 s (CP1 §4)
SCORED = ("Q1", "Q2")  # Q3 is the "not recorded" question, reported apart
GROUPS = ("manual", "decisiontrace")
ACCEPT_MIN, REVIEW_MAX_SECONDS = 0.6, 120  # criterion 4: >= 60% accepted, median <= 2 min


def load_sessions(path: Path) -> list[dict]:
    """Rows with a participant; a typo in `group` or `question` stops the run
    instead of silently dropping the row (the sheet is filled in by hand)."""
    with open(path, encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r.get("participant", "").strip()]
    for r in rows:
        if r["group"] not in GROUPS or r["question"] not in (*SCORED, "Q3"):
            raise ValueError(
                f"{path}: session {r.get('session')!r}, participant {r['participant']!r}: "
                f"group must be one of {GROUPS} and question Q1-Q3, "
                f"got {r['group']!r} / {r['question']!r}"
            )
    return rows


def _seconds(row: dict) -> float:
    if row.get("timed_out", "").strip().lower() in ("yes", "true", "1"):
        return TIME_CAP
    return min(float(row["seconds"]), TIME_CAP)


def _correct(row: dict) -> bool | None:
    """True/False once scored; None while the scorer has not filled it in."""
    if row.get("timed_out", "").strip().lower() in ("yes", "true", "1"):
        return False
    value = row.get("correct", "").strip().lower()
    if value in ("yes", "true", "1"):
        return True
    if value in ("no", "false", "0"):
        return False
    return None


def retrieval_summary(rows: list[dict]) -> dict:
    """Per group: participants, accuracy and times on the scored questions."""
    out: dict = {}
    for group in GROUPS:
        scored = [r for r in rows if r["group"] == group and r["question"] in SCORED]
        people = sorted({r["participant"] for r in scored})
        marks = [_correct(r) for r in scored]
        per_person = {
            p: median(_seconds(r) for r in scored if r["participant"] == p) for p in people
        }
        q3 = [r for r in rows if r["group"] == group and r["question"] == "Q3"]
        out[group] = {
            "participants": len(people),
            "answers": len(scored),
            "unscored": marks.count(None),
            "correct": marks.count(True),
            "accuracy": (marks.count(True) / len(marks)) if marks and None not in marks else None,
            "median_seconds": median(_seconds(r) for r in scored) if scored else None,
            "participant_medians": per_person,
            "q3_correct": sum(_correct(r) is True for r in q3),
            "q3_answers": len(q3),
        }
    return out


def criteria(summary: dict) -> dict:
    """CP1 §4 criteria 1–3. None means 'cannot be decided yet'."""
    m, d = summary["manual"], summary["decisiontrace"]
    c1 = None  # no session yet: undecided, not a failure
    if m["participants"] or d["participants"]:
        c1 = m["participants"] >= 3 and d["participants"] >= 3
    c2 = None
    if d["accuracy"] is not None and m["accuracy"] is not None:
        c2 = d["accuracy"] >= 0.8 and d["accuracy"] >= m["accuracy"]
    c3 = None
    if d["median_seconds"] is not None and m["median_seconds"]:
        faster = d["median_seconds"] <= 0.7 * m["median_seconds"]
        separated = bool(d["participant_medians"]) and bool(m["participant_medians"]) and (
            max(d["participant_medians"].values()) < min(m["participant_medians"].values())
        )
        c3 = faster and separated
    return {"1_enough_participants": c1, "2_accuracy": c2, "3_faster_and_separated": c3}


def review_summary(cards: list[dict]) -> dict:
    """CP1 §4 criterion 4 on the cards reviewed in the sessions (status not draft)."""
    reviewed = [c for c in cards if c.get("status") in ("approved", "rejected")]
    times = [c["review_seconds"] for c in reviewed if c.get("review_seconds") is not None]
    approved = sum(c["status"] == "approved" for c in reviewed)
    verdict = None  # undecided below 10 cards, as for the rate
    if len(reviewed) >= 10 and times:
        verdict = approved / len(reviewed) >= ACCEPT_MIN and median(times) <= REVIEW_MAX_SECONDS
    return {
        "reviewed": len(reviewed),
        "reviewers": len({c.get("reviewer") for c in reviewed}),
        "approved": approved,
        # fewer than 10 cards: report counts, not a percentage (CP1 §4)
        "acceptance": (approved / len(reviewed)) if len(reviewed) >= 10 else None,
        "timed": len(times),
        "median_seconds": median(times) if times else None,
        "drafted_by": sorted({c.get("drafted_by", "?") for c in reviewed}),
        "verdict": verdict,
    }


def _verdict(ok: bool | None) -> str:
    return "not decided yet" if ok is None else ("met" if ok else "not met")


def report(rows: list[dict], cards: list[dict] | None) -> str:
    s = retrieval_summary(rows)
    lines = ["| | manual | DecisionTrace |", "| --- | --- | --- |"]
    for key, label in [("participants", "Participants"), ("answers", "Scored answers (Q1, Q2)"),
                       ("unscored", "Not scored yet"), ("correct", "Correct"),
                       ("accuracy", "Accuracy"), ("median_seconds", "Median time (s)")]:
        cells = []
        for g in GROUPS:
            v = s[g][key]
            cells.append("—" if v is None else (f"{v:.0%}" if key == "accuracy" else f"{v:g}"))
        lines.append(f"| {label} | {cells[0]} | {cells[1]} |")
    lines.append(f"| Q3 (not recorded) correct | {s['manual']['q3_correct']}/{s['manual']['q3_answers']} "
                 f"| {s['decisiontrace']['q3_correct']}/{s['decisiontrace']['q3_answers']} |")
    lines.append("")
    for name, ok in criteria(s).items():
        lines.append(f"- Criterion {name}: {_verdict(ok)}")
    if cards is not None:
        r = review_summary(cards)
        acc = f"{r['acceptance']:.0%}" if r["acceptance"] is not None else f"{r['approved']} of {r['reviewed']} (fewer than 10 cards: counts only)"
        med = "—" if r["median_seconds"] is None else f"{r['median_seconds']:g} s over {r['timed']} timed cards"
        lines.append(f"- Criterion 1, reviewers: {r['reviewers']} (needs at least 2)")
        lines.append(f"- Criterion 4: {_verdict(r['verdict'])} (needs at least 60% approved and a median of at most 120 s)")
        lines.append(f"- Criterion 4 counts: approved {acc}; median review time {med}; drafted by {', '.join(r['drafted_by']) or '—'}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("sessions", type=Path)
    parser.add_argument("--cards", type=Path, help="exported data/cards.json from the review sessions")
    args = parser.parse_args(argv)
    cards = json.loads(args.cards.read_text(encoding="utf-8")) if args.cards else None
    print(report(load_sessions(args.sessions), cards))


if __name__ == "__main__":
    main()
