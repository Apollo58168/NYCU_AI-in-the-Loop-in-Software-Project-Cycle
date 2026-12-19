import csv
import json
from pathlib import Path

import pytest

from decisiontrace.eval_stats import (
    TIME_CAP, criteria, load_sessions, main, retrieval_summary, review_summary,
)

FIELDS = "session,date,run_by,participant,group,question,seconds,timed_out,answer,correct,scorer,drafter,notes".split(",")


def _row(p, group, q, seconds, correct="yes", timed_out=""):
    return {"participant": p, "group": group, "question": q, "seconds": str(seconds),
            "timed_out": timed_out, "correct": correct}


def _clear_win():
    rows = []
    for p, t in [("D1", 60), ("D2", 80), ("D3", 90)]:
        rows += [_row(p, "decisiontrace", "Q1", t), _row(p, "decisiontrace", "Q2", t),
                 _row(p, "decisiontrace", "Q3", t)]
    for p, t in [("M1", 200), ("M2", 240), ("M3", 300)]:
        rows += [_row(p, "manual", "Q1", t), _row(p, "manual", "Q2", t, correct="no"),
                 _row(p, "manual", "Q3", t, correct="no")]
    return rows


def test_clear_win_meets_criteria_1_to_3():
    s = retrieval_summary(_clear_win())
    assert s["decisiontrace"]["accuracy"] == 1.0 and s["manual"]["accuracy"] == 0.5
    assert s["decisiontrace"]["median_seconds"] == 80 and s["manual"]["median_seconds"] == 240
    assert all(criteria(s).values())


def test_q3_is_reported_apart_and_not_scored():
    s = retrieval_summary(_clear_win())
    assert s["decisiontrace"]["answers"] == 6  # Q1 + Q2 only
    assert (s["decisiontrace"]["q3_correct"], s["manual"]["q3_correct"]) == (3, 0)


def test_overlapping_participants_fail_separation_even_when_median_is_faster():
    rows = _clear_win()
    for r in rows:
        if r["participant"] == "D3":
            r["seconds"] = "250"  # slower than M1
    assert criteria(retrieval_summary(rows))["3_faster_and_separated"] is False


def test_timeout_counts_as_360_s_and_incorrect():
    rows = _clear_win()
    rows[0].update(timed_out="yes", seconds="999", correct="yes")
    s = retrieval_summary(rows)
    assert s["decisiontrace"]["participant_medians"]["D1"] == (TIME_CAP + 60) / 2
    assert s["decisiontrace"]["correct"] == 5


def test_unscored_answers_leave_accuracy_undecided():
    rows = _clear_win()
    rows[0]["correct"] = ""
    s = retrieval_summary(rows)
    assert s["decisiontrace"]["unscored"] == 1 and s["decisiontrace"]["accuracy"] is None
    assert criteria(s)["2_accuracy"] is None


def test_too_few_participants_fail_criterion_1():
    rows = [r for r in _clear_win() if r["participant"] != "M3"]
    assert criteria(retrieval_summary(rows))["1_enough_participants"] is False


def _cards(n, approved, seconds=60):
    return [{"status": "approved" if i < approved else "rejected", "review_seconds": seconds,
             "drafted_by": "claude-opus-5-5", "reviewer": f"R{i % 2 + 1}"}
            for i in range(n)] + [{"status": "draft"}]


def test_review_summary_counts_only_below_ten_cards():
    r = review_summary(_cards(6, 4))
    assert (r["reviewed"], r["approved"], r["acceptance"]) == (6, 4, None)
    assert r["median_seconds"] == 60


def test_review_summary_gives_rate_from_ten_cards():
    assert review_summary(_cards(10, 7))["acceptance"] == 0.7


def test_cli_reads_the_csv_and_skips_blank_rows(tmp_path, capsys):
    path = tmp_path / "sessions.csv"
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        for r in _clear_win():
            w.writerow({k: r.get(k, "") for k in FIELDS})
        w.writerow({k: "" for k in FIELDS})
    assert len(load_sessions(path)) == 18
    main([str(path)])
    out = capsys.readouterr().out
    assert "| Accuracy | 50% | 100% |" in out
    assert "Criterion 3_faster_and_separated: met" in out


def test_cli_runs_on_an_empty_sheet(tmp_path, capsys):
    # the committed sheet now holds real sessions, so copy only its header
    committed = Path(__file__).parent.parent / "docs/eval/sessions.csv"
    path = tmp_path / "sessions.csv"
    path.write_text(committed.read_text(encoding="utf-8").splitlines()[0] + "\n", encoding="utf-8")
    main([str(path)])
    # before any session nothing is "not met", criterion 1 included
    assert "not met" not in capsys.readouterr().out


@pytest.mark.parametrize("n, approved, seconds, verdict", [
    (10, 6, 120, True),    # exactly on both bars
    (10, 5, 60, False),    # 50% accepted
    (10, 10, 121, False),  # median just over 2 min
    (9, 9, 60, None),      # fewer than 10 cards: undecided
])
def test_criterion_4_verdict(n, approved, seconds, verdict):
    assert review_summary(_cards(n, approved, seconds))["verdict"] is verdict


def _write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in FIELDS})


@pytest.mark.parametrize("field, value", [("group", "DecisionTrace"), ("question", "q1")])
def test_typo_in_group_or_question_stops_the_run(tmp_path, field, value):
    rows = _clear_win()
    rows[4][field] = value
    path = tmp_path / "sessions.csv"
    _write(path, rows)
    with pytest.raises(ValueError, match=value):
        load_sessions(path)


def test_report_counts_reviewers_for_criterion_1(capsys, tmp_path):
    assert review_summary(_cards(6, 4))["reviewers"] == 2
    cards = tmp_path / "cards.json"
    cards.write_text(json.dumps(_cards(3, 3)), encoding="utf-8")
    path = tmp_path / "sessions.csv"
    _write(path, _clear_win())
    main([str(path), "--cards", str(cards)])
    out = capsys.readouterr().out
    assert "Criterion 1, reviewers: 2 (needs at least 2)" in out
    assert "Criterion 4: not decided yet" in out
