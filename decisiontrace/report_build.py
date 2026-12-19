"""Build the CP3 report PDF from docs/cp3_report/0*.md.

The sections use plain Markdown only (docs/cp3_report/README.md, "Writing
rules"), so this converts that subset to LaTeX and runs tectonic.
Usage:
    uv run python -m decisiontrace.report_build            # -> build/Group07_CP3_report.pdf
    uv run python -m decisiontrace.report_build --tex-only # LaTeX only, no tectonic needed
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "docs" / "cp3_report"
REPO_URL = "https://github.com/Apollo58168/NYCU_AI-in-the-Loop-in-Software-Project-Cycle"

PREAMBLE = r"""\documentclass[10pt,a4paper]{article}
\usepackage[margin=2.2cm]{geometry}
\usepackage{fontspec}
\setmainfont{Helvetica Neue}[UprightFont=*,BoldFont=* Bold,ItalicFont=* Italic,BoldItalicFont=* Bold Italic]
\setmonofont{Menlo}[Scale=0.85]
\usepackage{xeCJK}
\setCJKmainfont{PingFang TC}
\setCJKmonofont{PingFang TC}
\usepackage{microtype}
\usepackage[table]{xcolor}
\usepackage{tabularx,booktabs,array,ltablex}
\keepXColumns
\usepackage{enumitem}
\usepackage{graphicx}
\usepackage{titlesec}
\usepackage{fancyhdr}
\usepackage{xurl}
\usepackage[colorlinks=true,linkcolor=blue!50!black,urlcolor=blue!50!black]{hyperref}
\definecolor{accent}{HTML}{1F4E79}
\titleformat{\section}{\Large\bfseries\color{accent}}{\thesection.}{0.5em}{}[\vspace{-0.6em}\textcolor{accent!40}{\rule{\linewidth}{0.6pt}}]
\titleformat{\subsection}{\large\bfseries}{\thesubsection}{0.5em}{}
\setlist{itemsep=2pt,topsep=3pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.5em}
\renewcommand{\arraystretch}{1.25}
\newcolumntype{L}{>{\raggedright\arraybackslash}X}
\pagestyle{fancy}
\fancyhf{}
\lhead{\small Group 07 --- CP3 final report}
\rhead{\small DecisionTrace}
\cfoot{\small\thepage}
\begin{document}
{\LARGE\bfseries\color{accent} DecisionTrace --- CP3 final report}\par
Group 07: 林彥宇, 周廷威, 蔡凱旭, 蔡尚融\par
"""

_SPECIAL = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
            "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
            # Helvetica Neue Bold and Italic have no arrow glyph
            "→": r"\ensuremath{\rightarrow}"}


def _escape(text: str) -> str:
    return "".join(_SPECIAL.get(c, c) for c in text)


def _url(target: str, md_path: Path) -> str:
    """Absolute links stay; a repository-relative link points at the file on GitHub."""
    if re.match(r"[a-z]+://", target):
        return target
    path = (md_path.parent / target).resolve().relative_to(ROOT)
    return f"{REPO_URL}/blob/main/{path.as_posix()}"


def inline(text: str, md_path: Path) -> str:
    """`code`, **bold**, *italic*, [text](url) and bare URLs; everything else escaped."""
    out, pos = [], 0
    pattern = re.compile(r"`([^`]+)`|\*\*(.+?)\*\*|\*(.+?)\*|\[([^\]]+)\]\(([^)]+)\)|(https?://\S*[^\s.,;:)])")  # a bare URL never ends in . , ; : )
    for m in pattern.finditer(text):
        out.append(_escape(text[pos:m.start()]))
        code, bold, italic, label, target, bare = m.groups()
        if code is not None:
            # long commands and paths may break after / . _ and spaces
            out.append(r"\texttt{" + re.sub(r"(/|\.|\\_|-)", r"\1\\allowbreak{}", _escape(code)) + "}")
        elif bold is not None:
            out.append(r"\textbf{" + inline(bold, md_path) + "}")
        elif italic is not None:
            out.append(r"\emph{" + inline(italic, md_path) + "}")
        elif label is not None:
            out.append(r"\href{" + _url(target, md_path).replace("%", r"\%").replace("#", r"\#")
                       + "}{" + inline(label, md_path) + "}")
        else:
            out.append(r"\url{" + bare.replace("%", r"\%").replace("#", r"\#") + "}")
        pos = m.end()
    out.append(_escape(text[pos:]))
    return "".join(out)


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def convert(md: str, md_path: Path) -> str:
    """One section file to LaTeX. Raises ValueError on Markdown outside the agreed subset."""
    out: list[str] = []
    lists: list[tuple[int, str]] = []  # (indent, env) of the open lists
    lines = md.splitlines()
    for n, line in enumerate(lines, 1):
        if line.lstrip().startswith(("<", "```")):
            raise ValueError(f"{md_path.name}:{n}: HTML and code blocks are not in the report's Markdown subset")
    i = 0

    def close_lists(indent: int = -1) -> None:
        while lists and lists[-1][0] > indent:
            out.append(r"\end{" + lists.pop()[1] + "}")

    while i < len(lines):
        line = lines[i]
        item = re.match(r"( *)(-|\d+\.) (.*)", line)
        if not line.strip():
            i += 1
            continue
        if item:
            indent, env = len(item.group(1)), "itemize" if item.group(2) == "-" else "enumerate"
            close_lists(indent)
            if not lists or lists[-1][0] < indent:
                out.append(r"\begin{" + env + "}")
                lists.append((indent, env))
            out.append(r"\item " + inline(item.group(3), md_path))
            i += 1
            continue
        if lists and line.startswith(" "):  # paragraph inside a list item
            out.append(r"\par " + inline(line.strip(), md_path))
            i += 1
            continue
        close_lists()
        if m := re.match(r"(#{1,3}) (.*)", line):
            cmd = {1: "section", 2: "subsection", 3: "subsubsection"}[len(m.group(1))]
            out.append(f"\\{cmd}{{{inline(m.group(2), md_path)}}}")
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(_cells(lines[i]))
                i += 1
            head, body = rows[0], [r for r in rows[2:]]
            spec = "L" * len(head)
            out.append(r"\begin{tabularx}{\linewidth}{" + spec + r"}\toprule")
            out.append(" & ".join(r"\textbf{" + inline(c, md_path) + "}" for c in head) + r" \\\midrule\endhead")
            out.extend(" & ".join(inline(c, md_path) for c in r) + r" \\" for r in body)
            out.append(r"\bottomrule\end{tabularx}")
        elif m := re.match(r"!\[([^\]]*)\]\(([^)]+)\)$", line.strip()):
            img = (md_path.parent / m.group(2)).resolve()
            # a tall screenshot must leave room for its caption on the same page
            out.append(r"\begin{center}\includegraphics[width=0.9\linewidth,height=0.7\textheight,keepaspectratio]{"
                       + img.as_posix() + r"}\\"
                       + r"\small " + inline(m.group(1), md_path) + r"\end{center}")
            i += 1
        else:
            para = [line.strip()]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r"( *)(-|\d+\.) |#|\||!\[", lines[i]):
                para.append(lines[i].strip())
                i += 1
            out.append(inline(" ".join(para), md_path) + "\n")
    close_lists()
    return "\n".join(out)


def build(out_dir: Path, tex_only: bool = False) -> Path:
    parts = sorted(SOURCES.glob("0*.md"))
    tex = PREAMBLE + "\n".join(convert(p.read_text(encoding="utf-8"), p) for p in parts) + "\n\\end{document}\n"
    out_dir.mkdir(parents=True, exist_ok=True)
    tex_path = out_dir / "Group07_CP3_report.tex"
    tex_path.write_text(tex, encoding="utf-8")
    if tex_only:
        return tex_path
    if not shutil.which("tectonic"):
        raise SystemExit("tectonic is not installed (brew install tectonic); use --tex-only for the LaTeX file")
    subprocess.run(["tectonic", "--keep-logs", tex_path.name], cwd=out_dir, check=True)
    return tex_path.with_suffix(".pdf")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "build")
    parser.add_argument("--tex-only", action="store_true")
    args = parser.parse_args(argv)
    print(build(args.out, args.tex_only))


if __name__ == "__main__":
    main()
