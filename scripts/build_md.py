# -*- coding: utf-8 -*-
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
COMPACT = "--compact" in sys.argv
CONTENT = os.path.join(ROOT, "content_compact" if COMPACT else "content")
OUT = os.path.join(ROOT, "线性代数复习资料（精简版）.md" if COMPACT else "线性代数复习资料.md")
TITLE = "线性代数复习资料（精简版）" if COMPACT else "线性代数复习资料"
APPENDICES = [("appendix.md", "附录 高频易错点速查")] if COMPACT else [
    ("appendix_a.md", "附录 A 核心公式与定理速查"),
    ("appendix_b.md", "附录 B 期末综合自测卷"),
    ("appendix_c.md", "附录 C 课件课后习题索引"),
]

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


def boxes_to_blockquotes(text):
    out = []
    in_box = False
    for line in text.splitlines():
        m = re.match(r'^:::\s*\{\.([A-Za-z]+)\s+title="([^"]*)"\}\s*$', line)
        if m:
            in_box = True
            out.append("> **%s**" % m.group(2))
            out.append(">")
            continue
        if in_box and line.strip() == ":::":
            in_box = False
            out.append("")
            continue
        if in_box:
            out.append("> " + line if line.strip() else ">")
        else:
            out.append(line)
    return "\n".join(out)


def demote(text):
    lines = []
    for line in text.splitlines():
        if re.match(r"^#{1,5}\s+", line):
            line = "#" + line
        lines.append(line)
    return "\n".join(lines)


def main():
    parts = []
    parts.append("# %s\n" % TITLE)
    if COMPACT:
        parts.append("> 全知识点覆盖 · 核心定义定理 · 高频公式 · 方法步骤 · 典型例题 · 易错清单\n")
        parts.append(
            "本文件是《线性代数复习资料（精简版）》的 Markdown 单文件版本，按 lec1 至 lec13 顺序保留全部知识点、核心公式、判定条件与常用方法，每讲配 1 道典型例题和易错清单，并附高频易错点速查。"
            "HTML、Word 与 PDF 版本由同一套正文生成，内容与公式保持一致。\n"
        )
    else:
        parts.append("> 按 lec1 至 lec13 顺序整理 · 知识点要点 · 公式与定理 · 例题精讲 · 自测训练\n")
        parts.append(
            "本文件是《线性代数复习资料》的 Markdown 单文件版本，包含使用说明、十三讲正文、附录 A 核心公式与定理速查、附录 B 期末综合自测卷、附录 C 课件课后习题索引。"
            "HTML、Word 与 PDF 版本由同一套正文生成，内容与公式保持一致。\n"
        )
    parts.append("## 全书目录\n")
    toc = ["- 使用说明"] + ([] if COMPACT else ["- 课程知识地图与复习路线", "- 符号约定"])
    for num, _, title in LECTURES:
        toc.append("- 第%d讲 %s" % (num, title))
    toc += ["- " + title for _, title in APPENDICES]
    parts.append("\n".join(toc) + "\n")

    front_path = os.path.join(CONTENT, "frontmatter.md")
    if os.path.exists(front_path):
        text = boxes_to_blockquotes(open(front_path, encoding="utf-8").read().strip())
        parts.append(demote(text) + "\n")
    for num, fname, title in LECTURES:
        path = os.path.join(CONTENT, fname)
        if not os.path.exists(path):
            print("skip missing:", fname)
            continue
        text = open(path, encoding="utf-8").read().strip()
        text = re.sub(r"^#\s+.*$", "# 第%d讲 %s" % (num, title), text, count=1, flags=re.M)
        parts.append(demote(boxes_to_blockquotes(text)) + "\n")
    for fname, _ in APPENDICES:
        path = os.path.join(CONTENT, fname)
        if not os.path.exists(path):
            print("skip missing:", fname)
            continue
        text = boxes_to_blockquotes(open(path, encoding="utf-8").read().strip())
        parts.append(demote(text) + "\n")
    out = "\n".join(parts).rstrip() + "\n"
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(out)
    print("Markdown saved: %s (%.1f KB, %d chars)" % (OUT, len(out.encode("utf-8")) / 1024, len(out)))


if __name__ == "__main__":
    main()
