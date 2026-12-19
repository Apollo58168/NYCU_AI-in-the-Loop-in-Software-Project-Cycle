from pathlib import Path

import pytest

from decisiontrace.report_build import REPO_URL, ROOT, SOURCES, build, convert

MD = SOURCES / "03_evaluation.md"


def test_special_characters_are_escaped_and_code_kept():
    tex = convert("Use `eval_stats` for 100% of #45 & more_things", MD)
    assert r"100\% of \#45 \& more\_things" in tex
    assert r"\texttt{eval\_\allowbreak{}stats}" in tex


def test_relative_link_points_at_the_file_on_github():
    tex = convert("See [the protocol](../eval/protocol.md).", MD)
    assert rf"\href{{{REPO_URL}/blob/main/docs/eval/protocol.md}}{{the protocol}}" in tex


@pytest.mark.parametrize("text, url", [
    ("Repository: https://github.com/Apollo58168/x.", "https://github.com/Apollo58168/x"),
    ("Q1 is answered in a PR (https://github.com/x/pull/9).", "https://github.com/x/pull/9"),
    ("See https://github.com/x/pulls?q=is%3Apr, then", r"https://github.com/x/pulls?q=is\%3Apr"),
])
def test_bare_url_stops_before_trailing_punctuation(text, url):
    # a period or bracket inside the link makes it a 404 in the PDF
    assert r"\url{" + url + "}" in convert(text, MD)


def test_nested_list_and_table():
    tex = convert("- a\n    - b\n- c\n\n| x | y |\n| --- | --- |\n| 1 | 2 |\n", MD)
    assert tex.count(r"\begin{itemize}") == 2 and tex.count(r"\end{itemize}") == 2
    assert r"1 & 2 \\" in tex and "{LL}" in tex


def test_image_is_limited_in_width_and_height():
    tex = convert("![A tall screenshot.](img/shot.png)", MD)
    assert "height=0.7\\textheight,keepaspectratio" in tex
    assert "A tall screenshot." in tex


def test_arrow_is_drawn_in_math_so_every_font_has_it():
    assert r"\ensuremath{\rightarrow}" in convert("**Request changes → approve**", MD)


def test_html_is_refused_with_the_line_number():
    with pytest.raises(ValueError, match="03_evaluation.md:2"):
        convert("text\n<details>", MD)


def test_every_committed_section_converts(tmp_path):
    tex = build(tmp_path, tex_only=True).read_text(encoding="utf-8")
    assert tex.count(r"\section{") == len(list(SOURCES.glob("0*.md")))
    assert tex.rstrip().endswith(r"\end{document}")
    assert ROOT in Path(__file__).resolve().parents
