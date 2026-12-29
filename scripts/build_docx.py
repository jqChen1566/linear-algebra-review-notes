# -*- coding: utf-8 -*-
import os
import re
import shutil
import subprocess
import sys
import zipfile

from lxml import etree

import make_reference_docx

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
COMPACT = "--compact" in sys.argv
CONTENT = os.path.join(ROOT, "content_compact" if COMPACT else "content")
WORK = os.path.join(ROOT, "work")
REF = os.path.join(WORK, "reference.docx")
RAW_DOCX = os.path.join(WORK, "docx_raw_compact.docx" if COMPACT else "docx_raw.docx")
FINAL = os.path.join(ROOT, "线性代数复习资料（精简版）.docx" if COMPACT else "线性代数复习资料.docx")
DOC_TITLE = "线性代数复习资料（精简版）" if COMPACT else "线性代数复习资料"
DOC_SUBTITLE = "全知识点覆盖 · 核心定义 · 公式定理 · 方法步骤 · 典型例题 · 易错清单" if COMPACT else "按 lec1 至 lec13 顺序整理 · 知识点要点 · 公式与定理 · 例题精讲 · 自测训练"
os.makedirs(WORK, exist_ok=True)

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS = {"w": W}

LECTURES = [
    (1, "lec01.md", "线性方程组简介"),
    (2, "lec02.md", "行列式的定义"),
    (3, "lec03.md", "行列式的性质及按行（列）展开"),
    (4, "lec04.md", "行列式计算及 Cramer 法则"),
    (5, "lec05.md", "矩阵的定义与运算"),
    (6, "lec06.md", "逆矩阵与分块矩阵"),
    (7, "lec07.md", "矩阵初等变换"),
    (8, "lec08.md", "矩阵的秩及线性方程组的解"),
    (9, "lec09.md", "向量组的线性组合及线性相关性"),
    (10, "lec10.md", "最大无关组与秩"),
    (11, "lec11.md", "向量空间与解的结构"),
    (12, "lec12.md", "向量内积与矩阵特征值"),
    (13, "lec13.md", "相似矩阵与矩阵对角化"),
]

BOX_STYLES = {
    "keypoints": ("KeypointsTitle", "KeypointsBox"),
    "formula": ("FormulaTitle", "FormulaBox"),
    "method": ("MethodTitle", "MethodBox"),
    "example": ("ExampleTitle", "ExampleBox"),
    "caution": ("CautionTitle", "CautionBox"),
    "note": ("NoteTitle", "NoteBox"),
}
BOX_BODY = {v[1] for v in BOX_STYLES.values()}
BOX_TITLE = {v[0] for v in BOX_STYLES.values()}


def qn(tag):
    if ":" in tag:
        p, local = tag.split(":", 1)
        uri = W if p == "w" else R
        return "{%s}%s" % (uri, local)
    return tag


def convert_box_open(line):
    m = re.match(r'^:::\s*\{\.([A-Za-z]+)\s+title="([^"]*)"\}\s*$', line)
    if not m:
        return None
    cls, title = m.group(1), m.group(2)
    if cls not in BOX_STYLES:
        raise ValueError("unknown box class: " + cls)
    tstyle, bstyle = BOX_STYLES[cls]
    return (
        '::: {custom-style="%s"}\n%s\n:::\n\n::: {custom-style="%s"}'
        % (tstyle, title, bstyle)
    )


def preprocess_markdown(text):
    out = []
    for line in text.splitlines():
        rep = convert_box_open(line)
        out.append(rep if rep is not None else line)
    return "\n".join(out)


def build_source():
    parts = [
        "---",
        'title: "%s"' % DOC_TITLE,
        'subtitle: "%s"' % DOC_SUBTITLE,
        'date: "2026 年 12 月"',
        "---",
        "",
    ]
    front = os.path.join(CONTENT, "frontmatter.md")
    if os.path.exists(front):
        parts.append(open(front, encoding="utf-8").read().strip() + "\n")
    for num, fname, title in LECTURES:
        path = os.path.join(CONTENT, fname)
        if not os.path.exists(path):
            print("skip missing:", fname)
            continue
        text = open(path, encoding="utf-8").read().strip()
        text = re.sub(r"^#\s+.*$", "# 第%d讲 %s" % (num, title), text, count=1, flags=re.M)
        parts.append(text + "\n")
    for fname in (("appendix.md",) if COMPACT else ("appendix_a.md", "appendix_b.md", "appendix_c.md")):
        path = os.path.join(CONTENT, fname)
        if not os.path.exists(path):
            print("skip missing:", fname)
            continue
        parts.append(open(path, encoding="utf-8").read().strip() + "\n")
    md = preprocess_markdown("\n".join(parts))
    src_path = os.path.join(WORK, "docx_source_compact.md" if COMPACT else "docx_source.md")
    with open(src_path, "w", encoding="utf-8") as f:
        f.write(md)
    return src_path


def run_pandoc(src_path):
    cmd = [
        "pandoc", src_path,
        "-f", "markdown",
        "-t", "docx",
        "--reference-doc=" + REF,
        "--toc", "--toc-depth=2",
        "-o", RAW_DOCX,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError("pandoc docx failed:\n" + r.stderr)
    if r.stderr.strip():
        print(r.stderr[:1000])


TITLE_TO_BODY = {v[0]: v[1] for v in BOX_STYLES.values()}


def style_continuations(body):
    current = None
    changed = 0
    for p in body.iter(qn("w:p")):
        ppr = p.find(qn("w:pPr"))
        style_el = ppr.find(qn("w:pStyle")) if ppr is not None else None
        style = style_el.get(qn("w:val")) if style_el is not None else ""
        if style in BOX_BODY:
            current = style
        elif style in BOX_TITLE:
            current = TITLE_TO_BODY[style]
        elif style in ("Compact", "ListParagraph") and current is not None:
            style_el.set(qn("w:val"), current)
            changed += 1
        elif style in (
            "BodyText", "FirstParagraph", "Heading1", "Heading2", "Heading3", "Heading4",
            "BlockText", "Header", "Footer", "Caption", "TableCaption",
        ):
            current = None
    return changed


def add_table_borders(tbl):
    tblPr = tbl.find(qn("w:tblPr"))
    if tblPr is None:
        tblPr = etree.Element(qn("w:tblPr"))
        tbl.insert(0, tblPr)
    for old in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(old)
    borders = etree.Element(qn("w:tblBorders"))
    for edge, sz in (("top", "8"), ("bottom", "8"), ("insideH", "4"), ("left", "4"), ("right", "4"), ("insideV", "4")):
        el = etree.SubElement(borders, qn("w:" + edge))
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), sz)
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "C7D6D2" if edge in ("top", "bottom") else "DDE5E2")
    insert_before = None
    for tag in ("w:tblLayout", "w:tblCellMar", "w:tblLook", "w:tblCaption", "w:tblDescription"):
        found = tblPr.find(qn(tag))
        if found is not None:
            insert_before = found
            break
    if insert_before is not None:
        tblPr.insert(list(tblPr).index(insert_before), borders)
    else:
        tblPr.append(borders)


def style_tables(body):
    count = 0
    for tbl in body.iter(qn("w:tbl")):
        add_table_borders(tbl)
        rows = tbl.findall(qn("w:tr"))
        for ri, tr in enumerate(rows):
            if ri == 0:
                trPr = tr.find(qn("w:trPr"))
                if trPr is None:
                    trPr = etree.Element(qn("w:trPr"))
                    tr.insert(0, trPr)
                if trPr.find(qn("w:tblHeader")) is None:
                    th = etree.SubElement(trPr, qn("w:tblHeader"))
            for tc in tr.findall(qn("w:tc")):
                tcPr = tc.find(qn("w:tcPr"))
                if tcPr is None:
                    tcPr = etree.Element(qn("w:tcPr"))
                    tc.insert(0, tcPr)
                fill = "E7F4F1" if ri == 0 else ("F7FAF9" if ri % 2 == 0 else None)
                if fill:
                    for old in tcPr.findall(qn("w:shd")):
                        tcPr.remove(old)
                    shd = etree.Element(qn("w:shd"))
                    shd.set(qn("w:val"), "clear")
                    shd.set(qn("w:color"), "auto")
                    shd.set(qn("w:fill"), fill)
                    va = tcPr.find(qn("w:vAlign"))
                    if va is not None:
                        tcPr.insert(list(tcPr).index(va), shd)
                    else:
                        tcPr.append(shd)
                if ri == 0:
                    for run in tc.iter(qn("w:r")):
                        rpr = run.find(qn("w:rPr"))
                        if rpr is None:
                            rpr = etree.Element(qn("w:rPr"))
                            run.insert(0, rpr)
                        if rpr.find(qn("w:b")) is None:
                            b = etree.Element(qn("w:b"))
                            rpr.insert(0, b)
        count += 1
    return count


def make_sectpr(rid_header, rid_footer):
    s = etree.Element(qn("w:sectPr"))
    for typ, rid, tag in (("default", rid_header, "w:headerReference"), ("default", rid_footer, "w:footerReference")):
        el = etree.SubElement(s, qn(tag))
        el.set(qn("w:type"), typ)
        el.set(qn("r:id"), rid)
    pgSz = etree.SubElement(s, qn("w:pgSz"))
    pgSz.set(qn("w:w"), "11906")
    pgSz.set(qn("w:h"), "16838")
    pgMar = etree.SubElement(s, qn("w:pgMar"))
    for k, v in (("top", "1417"), ("right", "1191"), ("bottom", "1304"), ("left", "1247"), ("header", "794"), ("footer", "850"), ("gutter", "0")):
        pgMar.set(qn("w:" + k), v)
    cols = etree.SubElement(s, qn("w:cols"))
    cols.set(qn("w:space"), "425")
    etree.SubElement(s, qn("w:titlePg"))
    dg = etree.SubElement(s, qn("w:docGrid"))
    dg.set(qn("w:linePitch"), "312")
    return s


def header_xml():
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:hdr xmlns:w="%s"><w:p><w:pPr><w:pStyle w:val="Header"/><w:jc w:val="right"/></w:pPr>'
        '<w:r><w:rPr><w:color w:val="6B7280"/><w:sz w:val="17"/></w:rPr><w:t>%s</w:t></w:r></w:p></w:hdr>'
    ) % (W, DOC_TITLE)


def footer_xml():
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:ftr xmlns:w="%s"><w:p><w:pPr><w:pStyle w:val="Footer"/><w:jc w:val="center"/></w:pPr>'
        '<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
        '<w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
        '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
        '<w:r><w:t>1</w:t></w:r>'
        '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>'
    ) % W


def postprocess():
    with zipfile.ZipFile(RAW_DOCX) as z:
        names = z.namelist()
        doc_xml = z.read("word/document.xml")
        settings_xml = z.read("word/settings.xml").decode("utf-8")
        rels_xml = z.read("word/_rels/document.xml.rels").decode("utf-8")
        ct_xml = z.read("[Content_Types].xml").decode("utf-8")

    root = etree.fromstring(doc_xml)
    body = root.find(qn("w:body"))
    changed = style_continuations(body)
    tbl_count = style_tables(body)

    existing_ids = re.findall(r'Id="([^"]+)"', rels_xml)
    def next_rid(base):
        n = base
        while "rId%d" % n in existing_ids:
            n += 1
        existing_ids.append("rId%d" % n)
        return "rId%d" % n, n
    rid_h, _ = next_rid(9001)
    rid_f, _ = next_rid(9002)

    # 替换文末节属性
    old_sect = body.find(qn("w:sectPr"))
    if old_sect is not None:
        body.remove(old_sect)
    body.append(make_sectpr(rid_h, rid_f))
    doc_xml_out = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    doc_xml_out = doc_xml_out.replace("Table of Contents".encode("utf-8"), "目录".encode("utf-8"))

    # 关系文件
    rels_xml = rels_xml.replace(
        "</Relationships>",
        '<Relationship Id="%s" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>'
        '<Relationship Id="%s" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>'
        "</Relationships>" % (rid_h, rid_f),
    )
    # Content Types
    ct_xml = ct_xml.replace(
        "</Types>",
        '<Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>'
        '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
        "</Types>",
    )
    # settings: 打开文档时更新目录域（按 OOXML 顺序放在 rsids/compat/hdrShapeDefaults 之前）
    if "updateFields" not in settings_xml:
        inserted = False
        for anchor in ("<w:rsids>", "<w:compat>", "<w:themeFontLang>"):
            if anchor in settings_xml:
                settings_xml = settings_xml.replace(anchor, '<w:updateFields w:val="true"/>' + anchor, 1)
                inserted = True
                break
        if not inserted:
            settings_xml = settings_xml.replace("</w:settings>", '<w:updateFields w:val="true"/></w:settings>')

    with zipfile.ZipFile(RAW_DOCX) as zin, zipfile.ZipFile(FINAL, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/document.xml":
                data = doc_xml_out
            elif item.filename == "word/settings.xml":
                data = settings_xml.encode("utf-8")
            elif item.filename == "word/_rels/document.xml.rels":
                data = rels_xml.encode("utf-8")
            elif item.filename == "[Content_Types].xml":
                data = ct_xml.encode("utf-8")
            zout.writestr(item, data)
        zout.writestr("word/header1.xml", header_xml())
        zout.writestr("word/footer1.xml", footer_xml())
    print("DOCX saved: %s (%.0f KB), box_list_items=%d, tables=%d" % (
        FINAL, os.path.getsize(FINAL) / 1024, changed, tbl_count))


def main():
    make_reference_docx.build()
    src = build_source()
    run_pandoc(src)
    postprocess()


if __name__ == "__main__":
    main()
