# -*- coding: utf-8 -*-
import os
import re
import shutil
import subprocess
import sys
import zipfile

from lxml import etree, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
WORK = os.path.join(ROOT, "work")
COMPACT = "--compact" in sys.argv
SUFFIX = "（精简版）" if COMPACT else ""
os.makedirs(WORK, exist_ok=True)
FILES = {
    "md": os.path.join(ROOT, "线性代数复习资料%s.md" % SUFFIX),
    "html": os.path.join(ROOT, "线性代数复习资料%s.html" % SUFFIX),
    "docx": os.path.join(ROOT, "线性代数复习资料%s.docx" % SUFFIX),
    "pdf": os.path.join(ROOT, "线性代数复习资料%s.pdf" % SUFFIX),
}
LECTURES = [
    "线性方程组简介",
    "行列式的定义",
    "行列式的性质及按行（列）展开",
    "行列式计算及 Cramer 法则",
    "矩阵的定义与运算",
    "逆矩阵与分块矩阵",
    "矩阵初等变换",
    "矩阵的秩及线性方程组的解",
    "向量组的线性组合及线性相关性",
    "最大无关组与秩",
    "向量空间与解的结构",
    "向量内积与矩阵特征值",
    "相似矩阵与矩阵对角化",
]
REQUIRED_SECTIONS = ["学习目标", "知识地图", "例题精讲", "易错提醒", "本讲自测", "参考答案与提示"]


def check_md():
    s = open(FILES["md"], encoding="utf-8").read()
    assert s.count("# 线性代数复习资料%s" % SUFFIX) == 1
    assert ":::" not in s
    positions = []
    for i, title in enumerate(LECTURES, 1):
        needle = "## 第%d讲 %s" % (i, title)
        assert needle in s, "missing md heading " + needle
        positions.append(s.index(needle))
    assert positions == sorted(positions), "md lecture order wrong"
    if COMPACT:
        assert "## 附录 高频易错点速查" in s
        assert s.count("$$") % 2 == 0
        assert s.count("> **例 ") == 13, s.count("> **例 ")
        return "md chars=%d lectures=13 appendices=1 examples=13" % len(s)
    assert "## 附录A 核心公式与定理速查" in s and "## 附录B 期末综合自测卷" in s and "## 附录C 课件课后习题索引" in s
    for sec in REQUIRED_SECTIONS:
        assert s.count("### " + sec) >= 13, "missing section " + sec
    assert s.count("$$") % 2 == 0
    assert s.count("> **例 ") == 73, s.count("> **例 ")
    return "md chars=%d lectures=13 appendices=3 examples=73" % len(s)


def check_html():
    s = open(FILES["html"], encoding="utf-8").read()
    assert "@@MATH" not in s and ":::" not in s and "$$" not in s
    doc = html.fromstring(s)
    sections = doc.xpath('//section[@class="doc"]')
    expected_docs = 15 if COMPACT else 19
    assert len(sections) == expected_docs, len(sections)
    h1 = [x.text_content().strip() for x in doc.xpath('//section[@class="doc"]/h1')]
    for i, title in enumerate(LECTURES, 1):
        assert ("第%d讲 %s" % (i, title)) in h1, (i, title)
    if COMPACT:
        assert "附录 高频易错点速查" in h1
        expect_callouts, expect_tables, expect_katex = 53, 2, 883
    else:
        assert "附录C 课件课后习题索引" in h1
        expect_callouts, expect_tables, expect_katex = 146, 4, 3511
    katex_count = len(doc.xpath('//*[contains(concat(" ", normalize-space(@class), " "), " katex ")]'))
    callouts = len(doc.xpath('//*[contains(concat(" ", normalize-space(@class), " "), " callout ")]'))
    tables = len(doc.xpath("//table"))
    groups = len(doc.xpath('//details[@class="chap-group"]'))
    assert groups == 13 and tables == expect_tables and callouts == expect_callouts and katex_count == expect_katex, (groups, tables, callouts, katex_count)
    search = re.search(r"window\.__SEARCH_DATA__=(\[.*?\]);", s, flags=re.S)
    assert search, "search data missing"
    return "html KB=%.0f docs=%d katex=%d callouts=%d tables=%d" % (len(s.encode("utf-8")) / 1024, len(sections), katex_count, callouts, tables)


def check_docx():
    with zipfile.ZipFile(FILES["docx"]) as z:
        bad = z.testzip()
        assert bad is None, bad
        names = z.namelist()
        assert "word/header1.xml" in names and "word/footer1.xml" in names
        doc = z.read("word/document.xml")
        styles = z.read("word/styles.xml").decode("utf-8")
        settings = z.read("word/settings.xml").decode("utf-8")
    assert "<w:updateFields" in settings
    assert b"TOC \\o" in doc
    root = etree.fromstring(doc)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main", "m": "http://schemas.openxmlformats.org/officeDocument/2006/math"}
    texts = "".join(root.xpath("//w:t/text()", namespaces=ns))
    for i, title in enumerate(LECTURES, 1):
        assert "第%d讲 %s" % (i, title) in texts, (i, title)
    for sid in ["KeypointsBox", "FormulaBox", "MethodBox", "ExampleBox", "CautionBox", "NoteBox"]:
        assert ('w:styleId="%s"' % sid) in styles, sid
    headings = root.xpath('//w:p[w:pPr/w:pStyle/@w:val="Heading1"]', namespaces=ns)
    expect_headings = 15 if COMPACT else 19
    expect_omath = 883 if COMPACT else 3511
    assert len(headings) == expect_headings, len(headings)
    omath = len(root.xpath("//m:oMath", namespaces=ns))
    assert omath >= expect_omath, omath
    # LibreOffice 渲染核验页数
    tag = "compact" if COMPACT else "full"
    ascii_docx = os.path.join(WORK, "final_check_%s.docx" % tag)
    shutil.copy2(FILES["docx"], ascii_docx)
    r = subprocess.run(
        [r"C:\Program Files\LibreOffice\program\soffice.com", "--headless", "--convert-to", "pdf", "--outdir", WORK, ascii_docx],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    assert r.returncode == 0, r.stderr
    pdf_path = os.path.join(WORK, "final_check_%s.pdf" % tag)
    info = subprocess.run(["pdfinfo", pdf_path], capture_output=True, text=True, encoding="utf-8", errors="replace") if shutil.which("pdfinfo") else None
    pages = "?"
    if info and info.returncode == 0:
        m = re.search(r"Pages:\s+(\d+)", info.stdout)
        if m:
            pages = m.group(1)
    if pages == "?":
        import pypdf
        pages = str(len(pypdf.PdfReader(pdf_path).pages))
    return "docx KB=%.0f Heading1=%d oMath=%d rendered_pages=%s" % (os.path.getsize(FILES["docx"]) / 1024, expect_headings, omath, pages)


def check_pdf():
    txt_path = os.path.join(WORK, "final_pdf_compact.txt" if COMPACT else "final_pdf.txt")
    r = subprocess.run(["pdftotext", "-enc", "UTF-8", FILES["pdf"], txt_path], capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stderr
    txt = open(txt_path, encoding="utf-8").read()
    norm = re.sub(r"\s+", "", txt)
    for i, title in enumerate(LECTURES, 1):
        key = re.sub(r"\s+", "", "第%d讲 %s" % (i, title))
        assert key in norm, (i, title)
    import pypdf
    pages = len(pypdf.PdfReader(FILES["pdf"]).pages)
    log_name = "main_compact.log" if COMPACT else "main.log"
    log = open(os.path.join(ROOT, "latex", log_name), encoding="utf-8", errors="replace").read()
    errors = [l for l in log.splitlines() if l.startswith("!")]
    overfull = [l for l in log.splitlines() if l.startswith("Overfull \\hbox")]
    assert not errors and not overfull
    return "pdf pages=%d errors=0 overfull=0 text_chars=%d" % (pages, len(txt))


def main():
    for k, p in FILES.items():
        assert os.path.exists(p), p
        print("%s: %s (%.1f KB)" % (k, os.path.basename(p), os.path.getsize(p) / 1024))
    print("MD:", check_md())
    print("HTML:", check_html())
    print("PDF:", check_pdf())
    print("DOCX:", check_docx())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
