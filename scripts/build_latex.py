# -*- coding: utf-8 -*-
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
COMPACT = "--compact" in sys.argv
CONTENT = os.path.join(ROOT, "content_compact" if COMPACT else "content")
LATEX = os.path.join(ROOT, "latex")
CHAPTERS = os.path.join(LATEX, "compact_chapters" if COMPACT else "chapters")
WORK = os.path.join(ROOT, "work")
FILTER = os.path.join(ROOT, "scripts", "divs.lua")
MAIN = "main_compact.tex" if COMPACT else "main.tex"
OUT_PDF = os.path.join(ROOT, "线性代数复习资料（精简版）.pdf" if COMPACT else "线性代数复习资料.pdf")
os.makedirs(CHAPTERS, exist_ok=True)
os.makedirs(WORK, exist_ok=True)

PARTS = [
    ("frontmatter.md", "frontmatter.tex", "front"),
    ("lec01.md", "lec01.tex", "chapter"),
    ("lec02.md", "lec02.tex", "chapter"),
    ("lec03.md", "lec03.tex", "chapter"),
    ("lec04.md", "lec04.tex", "chapter"),
    ("lec05.md", "lec05.tex", "chapter"),
    ("lec06.md", "lec06.tex", "chapter"),
    ("lec07.md", "lec07.tex", "chapter"),
    ("lec08.md", "lec08.tex", "chapter"),
    ("lec09.md", "lec09.tex", "chapter"),
    ("lec10.md", "lec10.tex", "chapter"),
    ("lec11.md", "lec11.tex", "chapter"),
    ("lec12.md", "lec12.tex", "chapter"),
    ("lec13.md", "lec13.tex", "chapter"),
] + ([("appendix.md", "appendix.tex", "chapter")] if COMPACT else [
    ("appendix_a.md", "appendix_a.tex", "appendix"),
    ("appendix_b.md", "appendix_b.tex", "appendix"),
    ("appendix_c.md", "appendix_c.tex", "appendix"),
])


def convert_part(src_name, out_name, mode):
    src = os.path.join(CONTENT, src_name)
    out = os.path.join(CHAPTERS, out_name)
    env = os.environ.copy()
    env["LINALG_DOCMODE"] = mode
    cmd = [
        "pandoc", src,
        "-f", "markdown-auto_identifiers",
        "-t", "latex",
        "--top-level-division=chapter",
        "--lua-filter=" + FILTER,
        "-o", out,
    ]
    r = subprocess.run(cmd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError("pandoc failed for %s:\n%s" % (src_name, r.stderr))
    if r.stderr.strip():
        sys.stderr.write(r.stderr[:500] + "\n")
    return out


def run_xelatex(pass_no):
    log_path = os.path.join(WORK, ("xelatex_compact_pass%d.log" if COMPACT else "xelatex_pass%d.log") % pass_no)
    cmd = ["xelatex", "-interaction=nonstopmode", "-halt-on-error", MAIN]
    r = subprocess.run(cmd, cwd=LATEX, capture_output=True, text=True, encoding="utf-8", errors="replace")
    with open(log_path, "w", encoding="utf-8") as f:
        f.write(r.stdout)
        if r.stderr:
            f.write("\n[stderr]\n" + r.stderr)
    if r.returncode != 0:
        print("xelatex pass %d failed with code %d" % (pass_no, r.returncode))
        print(r.stdout[-4000:])
        raise SystemExit(1)


def main():
    for src, out, mode in PARTS:
        convert_part(src, out, mode)
    print("Pandoc: converted %d parts to LaTeX fragments" % len(PARTS))
    run_xelatex(1)
    run_xelatex(2)
    log_text = open(os.path.join(LATEX, (MAIN[:-4] + ".log")), encoding="utf-8", errors="replace").read()
    errors = [ln for ln in log_text.splitlines() if ln.startswith("!")]
    overfull = [ln for ln in log_text.splitlines() if ln.startswith("Overfull \\hbox")]
    undefined = [ln for ln in log_text.splitlines() if "Undefined control sequence" in ln or "LaTeX Warning: Reference" in ln]
    missing = [ln for ln in log_text.splitlines() if "Missing character" in ln]
    rerun = [ln for ln in log_text.splitlines() if "Rerun to get" in ln or "Label(s) may have changed" in ln]
    print("xelatex: errors=%d overfull_hbox=%d undefined=%d missing_chars=%d rerun=%d" % (
        len(errors), len(overfull), len(undefined), len(missing), len(rerun)))
    for ln in (errors + undefined + missing + rerun)[:10]:
        print("  " + ln)
    for ln in overfull[:12]:
        print("  " + ln)
    src_pdf = os.path.join(LATEX, MAIN[:-4] + ".pdf")
    pdf = os.path.join(WORK, "main_compact_check.pdf" if COMPACT else "main_check.pdf")
    shutil.copy2(src_pdf, pdf)
    shutil.copy2(src_pdf, OUT_PDF)
    print("PDF saved: %s" % OUT_PDF)


if __name__ == "__main__":
    main()
