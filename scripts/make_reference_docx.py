# -*- coding: utf-8 -*-
import os
import re
import subprocess
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
WORK = os.path.join(ROOT, "work")
os.makedirs(WORK, exist_ok=True)
RAW = os.path.join(WORK, "ref_default.docx")
REF = os.path.join(WORK, "reference.docx")

BOX_COLORS = {
    "Keypoints": ("0F766E", "E7F4F1"),
    "Formula": ("1D4ED8", "EDF3FF"),
    "Method": ("6D28D9", "F2EEFF"),
    "Example": ("B45309", "FEF4E6"),
    "Caution": ("B91C1C", "FDEDED"),
    "Note": ("4B5563", "F2F4F6"),
}


def font_xml(east="宋体", ascii_="Times New Roman"):
    return '<w:rFonts w:ascii="%s" w:hAnsi="%s" w:eastAsia="%s" w:cs="%s"/>' % (ascii_, ascii_, east, ascii_)


def style_xml(sid, name, ppr, rpr, based="Normal", nxt="BodyText", qformat=True):
    q = "<w:qFormat/>" if qformat else ""
    return (
        '<w:style w:type="paragraph" w:styleId="%s">'
        '<w:name w:val="%s"/><w:basedOn w:val="%s"/><w:next w:val="%s"/>%s'
        '<w:pPr>%s</w:pPr><w:rPr>%s</w:rPr></w:style>'
    ) % (sid, name, based, nxt, q, ppr, rpr)


def replace_style(styles, sid, new):
    m = re.search(r'<w:style [^>]*w:styleId="%s"[^>]*>.*?</w:style>' % sid, styles, flags=re.S)
    if m:
        return styles[:m.start()] + new + styles[m.end():]
    return styles.replace("</w:styles>", new + "</w:styles>")


def build():
    raw = subprocess.check_output(["pandoc", "--print-default-data-file", "reference.docx"])
    with open(RAW, "wb") as f:
        f.write(raw)
    with zipfile.ZipFile(RAW) as z:
        styles = z.read("word/styles.xml").decode("utf-8")

    # 基础字体与默认字号
    styles = re.sub(
        r'<w:rFonts[^>]*/>',
        font_xml(),
        styles,
        count=1,
    )

    styles = replace_style(styles, "Normal",
        '<w:style w:type="paragraph" w:default="1" w:styleId="Normal">'
        '<w:name w:val="Normal"/><w:qFormat/>'
        '<w:pPr><w:spacing w:before="0" w:after="80" w:line="340" w:lineRule="auto"/><w:jc w:val="both"/></w:pPr>'
        '<w:rPr>%s<w:color w:val="1F2937"/><w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr></w:style>' % font_xml())

    styles = replace_style(styles, "BodyText", style_xml(
        "BodyText", "Body Text",
        '<w:spacing w:before="0" w:after="90" w:line="340" w:lineRule="auto"/><w:ind w:firstLineChars="200" w:firstLine="420"/><w:jc w:val="both"/>',
        '%s<w:color w:val="1F2937"/><w:sz w:val="21"/><w:szCs w:val="21"/>' % font_xml(),
        nxt="BodyText"))

    styles = replace_style(styles, "FirstParagraph", style_xml(
        "FirstParagraph", "First Paragraph",
        '<w:spacing w:before="40" w:after="90" w:line="340" w:lineRule="auto"/><w:ind w:firstLineChars="200" w:firstLine="420"/><w:jc w:val="both"/>',
        '%s<w:color w:val="1F2937"/><w:sz w:val="21"/><w:szCs w:val="21"/>' % font_xml(),
        nxt="BodyText"))

    styles = replace_style(styles, "Compact", style_xml(
        "Compact", "Compact",
        '<w:spacing w:before="0" w:after="30" w:line="330" w:lineRule="auto"/>',
        '%s<w:color w:val="1F2937"/><w:sz w:val="21"/><w:szCs w:val="21"/>' % font_xml(),
        nxt="BodyText"))

    styles = replace_style(styles, "Title", style_xml(
        "Title", "Title",
        '<w:spacing w:before="2400" w:after="240" w:line="360" w:lineRule="auto"/><w:jc w:val="center"/>',
        '%s<w:b/><w:bCs/><w:color w:val="0B4F49"/><w:sz w:val="56"/><w:szCs w:val="56"/>' % font_xml("微软雅黑", "Arial"),
        nxt="Subtitle"))

    styles = replace_style(styles, "Subtitle", style_xml(
        "Subtitle", "Subtitle",
        '<w:spacing w:before="80" w:after="180" w:line="340" w:lineRule="auto"/><w:jc w:val="center"/>',
        '%s<w:color w:val="0F766E"/><w:sz w:val="30"/><w:szCs w:val="30"/>' % font_xml("微软雅黑", "Arial"),
        nxt="Date"))

    styles = replace_style(styles, "Date", style_xml(
        "Date", "Date",
        '<w:spacing w:before="160" w:after="1200"/><w:jc w:val="center"/>',
        '%s<w:color w:val="6B7280"/><w:sz w:val="22"/><w:szCs w:val="22"/>' % font_xml(),
        nxt="BodyText"))

    styles = replace_style(styles, "TOCHeading", style_xml(
        "TOCHeading", "TOC Heading",
        '<w:pageBreakBefore/><w:spacing w:before="0" w:after="260"/><w:jc w:val="center"/><w:outlineLvl w:val="9"/>',
        '%s<w:b/><w:bCs/><w:color w:val="0B4F49"/><w:sz w:val="36"/><w:szCs w:val="36"/>' % font_xml("微软雅黑", "Arial"),
        nxt="BodyText"))

    styles = replace_style(styles, "Heading1", style_xml(
        "Heading1", "heading 1",
        '<w:pageBreakBefore/><w:keepNext/><w:keepLines/><w:pBdr><w:bottom w:val="single" w:sz="10" w:space="5" w:color="BCE3DC"/></w:pBdr>'
        '<w:spacing w:before="0" w:after="240" w:line="320" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="0"/>',
        '%s<w:b/><w:bCs/><w:color w:val="0B4F49"/><w:sz w:val="40"/><w:szCs w:val="40"/>' % font_xml("微软雅黑", "Arial"),
        nxt="BodyText"))

    styles = replace_style(styles, "Heading2", style_xml(
        "Heading2", "heading 2",
        '<w:keepNext/><w:keepLines/><w:spacing w:before="280" w:after="100" w:line="320" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="1"/>',
        '%s<w:b/><w:bCs/><w:color w:val="0F766E"/><w:sz w:val="28"/><w:szCs w:val="28"/>' % font_xml("微软雅黑", "Arial"),
        nxt="FirstParagraph"))

    styles = replace_style(styles, "Heading3", style_xml(
        "Heading3", "heading 3",
        '<w:keepNext/><w:keepLines/><w:spacing w:before="200" w:after="70" w:line="300" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="2"/>',
        '%s<w:b/><w:bCs/><w:color w:val="234E4A"/><w:sz w:val="24"/><w:szCs w:val="24"/>' % font_xml("微软雅黑", "Arial"),
        nxt="FirstParagraph"))

    styles = replace_style(styles, "Heading4", style_xml(
        "Heading4", "heading 4",
        '<w:keepNext/><w:spacing w:before="160" w:after="50"/><w:jc w:val="left"/><w:outlineLvl w:val="3"/>',
        '%s<w:b/><w:bCs/><w:color w:val="1F2937"/><w:sz w:val="22"/><w:szCs w:val="22"/>' % font_xml(),
        nxt="FirstParagraph"))

    styles = replace_style(styles, "BlockText", style_xml(
        "BlockText", "Block Text",
        '<w:pBdr><w:left w:val="single" w:sz="20" w:space="8" w:color="0F766E"/></w:pBdr>'
        '<w:shd w:val="clear" w:color="auto" w:fill="E7F4F1"/>'
        '<w:spacing w:before="80" w:after="160" w:line="320" w:lineRule="auto"/>'
        '<w:ind w:left="240" w:right="160"/><w:jc w:val="left"/>',
        '%s<w:color w:val="285651"/><w:sz w:val="19"/><w:szCs w:val="19"/>' % font_xml(),
        nxt="BodyText"))

    styles = replace_style(styles, "Header", style_xml(
        "Header", "header",
        '<w:jc w:val="right"/>',
        '%s<w:color w:val="6B7280"/><w:sz w:val="17"/><w:szCs w:val="17"/>' % font_xml(),
        nxt="Header"))

    styles = replace_style(styles, "Footer", style_xml(
        "Footer", "footer",
        '<w:jc w:val="center"/>',
        '%s<w:color w:val="6B7280"/><w:sz w:val="17"/><w:szCs w:val="17"/>' % font_xml(),
        nxt="Footer"))

    # 自定义提示框样式
    for base, (dark, light) in BOX_COLORS.items():
        title_id = base + "Title"
        body_id = base + "Box" if base != "Keypoints" else "KeypointsBox"
        # 如果正文样式名与标题同名则不便于区分，统一使用 *Box；Makefile/构建脚本中使用对应名称
        title_ppr = (
            '<w:keepNext/><w:keepLines/>'
            '<w:pBdr><w:top w:val="single" w:sz="6" w:space="4" w:color="%s"/>'
            '<w:left w:val="single" w:sz="8" w:space="4" w:color="%s"/>'
            '<w:right w:val="single" w:sz="8" w:space="4" w:color="%s"/></w:pBdr>'
            '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>'
            '<w:spacing w:before="150" w:after="0" w:line="300" w:lineRule="auto"/>'
            '<w:ind w:left="120" w:right="120"/><w:jc w:val="left"/>'
        ) % (dark, dark, dark, dark)
        title_rpr = '%s<w:b/><w:bCs/><w:color w:val="FFFFFF"/><w:sz w:val="21"/><w:szCs w:val="21"/>' % font_xml("微软雅黑", "Arial")
        body_ppr = (
            '<w:pBdr><w:left w:val="single" w:sz="8" w:space="4" w:color="%s"/>'
            '<w:right w:val="single" w:sz="8" w:space="4" w:color="%s"/>'
            '<w:bottom w:val="single" w:sz="6" w:space="4" w:color="%s"/></w:pBdr>'
            '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>'
            '<w:spacing w:before="0" w:after="60" w:line="330" w:lineRule="auto"/>'
            '<w:ind w:left="120" w:right="120"/><w:jc w:val="left"/>'
        ) % (dark, dark, dark, light)
        body_rpr = '%s<w:color w:val="1F2937"/><w:sz w:val="21"/><w:szCs w:val="21"/>' % font_xml()
        styles = styles.replace("</w:styles>", style_xml(title_id, title_id, title_ppr, title_rpr, nxt=body_id) + "</w:styles>")
        styles = styles.replace("</w:styles>", style_xml(body_id, body_id, body_ppr, body_rpr, nxt=body_id) + "</w:styles>")

    with zipfile.ZipFile(RAW) as zin, zipfile.ZipFile(REF, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/styles.xml":
                data = styles.encode("utf-8")
            zout.writestr(item, data)
    print("reference docx saved:", REF)


if __name__ == "__main__":
    build()
