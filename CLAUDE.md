# 线性代数复习资料 项目指南

> 项目编号：01-004 | 目录：`D:/project2/01-004_linear-algebra-review` | 最后更新：2026-12-22
> 本文件是项目的单一入口。新会话先读本文件，再读 `SESSION_LOG.md` 与 `README.md`，编写或改稿前读 `CONVENTIONS.md`。

## 项目目标

按 lec1 至 lec13 的课件顺序整理线性代数复习资料，覆盖十三讲正文、核心公式与定理速查、期末综合自测卷，并产出内容一致的 Markdown、HTML、Word（DOCX）与 LaTeX PDF 四种版本。

## 核心决策（不可推翻，除非用户明确要求）

| 决策 | 内容 |
|---|---|
| 范围与顺序 | 严格按 `lec1` 至 `lec13` 十三份课件顺序组织；各讲范围以课件实际小节为准，第 12 讲覆盖内积、正交化与特征值，第 13 讲覆盖特征值性质、相似矩阵、矩阵可对角化与实对称矩阵正交对角化；§5 二次型未在本次课件范围内，正文不扩写。课件课程信息、教学安排、知识结构及全部定义、定理、例题、课堂练习、课后补充题与小结结论均须覆盖，重复幻灯片合并到对应知识点。 |
| 正文体例 | 每讲含学习目标、知识地图、核心概念与定理、方法步骤、例题精讲（3—7 题）、易错提醒、本讲自测（5—6 题）、参考答案与提示；全书含附录 A 公式速查、附录 B 综合自测卷（16 题，满分 100 分）与附录 C 课件课后习题索引。 |
| 单一源文件 | 以 `content/` 下 17 个 Markdown 文件为唯一内容源；四版本由同一套正文生成。提示框使用 `::: {.类名 title="标题"}` 语法。 |
| 成品与命名 | 项目根目录交付 `线性代数复习资料.md`、`线性代数复习资料.html`、`线性代数复习资料.docx`、`线性代数复习资料.pdf` 及对应 RAR 包。 |
| 精简版 | `content_compact/` 为精简版单一源文件（15 个文件：导读、13 讲、高频易错点速查）；每讲保留核心知识、公式与判定、方法步骤、1 道典型例题与易错清单，覆盖全部知识点；根目录交付 `线性代数复习资料（精简版）.md/.html/.docx/.pdf` 及 RAR 包。 |
| Markdown 版 | 提示框转引用块，单文件合并；标题降一级并补“第 N 讲”前缀。 |
| HTML 版 | 单文件离线交互页面；公式由本地 KaTeX 静态预渲染并内嵌 CSS 与 woff2 字体；支持章节导航、标题搜索、自测答案折叠、明暗主题与打印。 |
| Word 版 | 由 Pandoc 结合 `work/reference.docx` 生成，公式为原生 OMML；后处理提示框连续段落、表格底纹、页眉页脚、页面尺寸与目录域；设置打开文档时更新目录域。 |
| PDF 版 | Pandoc + `scripts/divs.lua` 转为 LaTeX 片段，XeLaTeX 编译两遍；A4 单栏，带书签与彩色提示框；要求日志无 `!` 错误、无 Overfull hbox。 |
| 编译核验 | 改稿后依次运行 `scripts/build_md.py`、`build_html.py`、`build_latex.py`、`build_docx.py`，最后运行 `scripts/check_deliverables.py` 并确认输出 `ALL_CHECKS_PASSED`。 |

## 目录与入口

| 路径 | 用途 |
|---|---|
| `CLAUDE.md` | 项目约定、核心决策与工作指令 |
| `SESSION_LOG.md` | 当前状态、核心结论、待办与时间线 |
| `README.md` | 项目说明、成品清单、目录结构、重新生成方法 |
| `CONVENTIONS.md` | 编写作法与构建规范 |
| `content/` | 详细版 17 个 Markdown 正文源文件（导读、13 讲、附录 A/B/C） |
| `content_compact/` | 精简版 15 个 Markdown 源文件（导读、13 讲、高频易错点速查） |
| `source_pdf/` | 十三份输入课件 PDF 副本 |
| `source/` | MinerU 转换产物与图片 |
| `work/` | 转换日志、构建中间件、参考样式与核验输出 |
| `scripts/` | 构建脚本、Lua 过滤器、参考样式生成脚本与成品核验脚本 |
| `latex/` | LaTeX 总控文件、版式、生成的章节片段与编译输出 |
| `tools/` | 本地 KaTeX 渲染器与依赖 |

## 给 Agent 的工作指令

1. 先读本文件、`SESSION_LOG.md` 与 `README.md`，修改正文前读 `CONVENTIONS.md`。
2. 修改内容时只改 `content/` 源文件；不要直接改 `latex/chapters/` 或根目录成品，它们由脚本生成。
3. 修改详细版正文后按 `README.md` 的顺序重跑四个构建脚本，再运行 `python scripts/check_deliverables.py`；修改精简版 `content_compact/` 后对四个构建脚本与核验脚本追加 `--compact` 参数；如修改了分块提示框或参考文献样式，额外检查 HTML 的 KaTeX 渲染输出与对应 PDF 编译日志。
4. 引用课件以外的补充公式时须注明它是延伸说明，不能混入课件原有结论；例题与自测答案须验算。
5. 会话结束在 `D:/project2` 根目录运行：
   `python 00-000_索引/scripts/pm.py log 01-004 --summary "<本次完成事项>" --next "<下个会话第一任务>" --status 已完成`
   并运行 `python 00-000_索引/scripts/pm.py check` 确认退出码为 0。

## 快速启动

```bash
cd /d D:/project2/01-004_linear-algebra-review
python scripts/check_deliverables.py
```

完整重建命令见 `README.md` 的“重新生成”一节。
