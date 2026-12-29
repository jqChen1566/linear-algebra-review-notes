# 线性代数复习资料

按十三份课程课件 lec1 至 lec13 顺序整理的线性代数复习资料，逐讲覆盖课件中的课程信息、定义、定理、性质、方法、例题、课堂练习、课后补充题与小结结论。全书覆盖线性方程组与消元法、行列式、矩阵及其运算、逆矩阵与分块矩阵、矩阵初等变换、矩阵的秩、向量组的线性相关性与秩、向量空间与线性方程组解的结构、向量内积与矩阵特征值、相似矩阵与矩阵对角化，并附核心公式与定理速查、期末综合自测卷与课件课后习题索引。

> 仓库包含整理后的正文源文件、构建脚本、LaTeX 版式与四种成品（详细版与精简版）。原始课件 PDF 及其 MinerU 转换产物仅作本地整理依据，不包含在仓库中。

## 成品文件

| 文件 | 说明 |
|---|---|
| `线性代数复习资料.md` | 单文件 Markdown，约 14.4 万字，224.5 KB；提示框转为引用块，便于通用 Markdown 阅读器打开 |
| `线性代数复习资料.html` | 离线单文件交互 HTML，约 7.0 MB；19 个正文/附录区块，3511 处公式由 KaTeX 静态渲染并内嵌字体；支持目录、章节展开、标题搜索、自测答案折叠、明暗主题与打印 |
| `线性代数复习资料.docx` | Word 版，约 142 KB；公式为原生可编辑 OMML，19 个一级标题，彩色提示框、表格底纹、页眉页脚与目录域；LibreOffice 渲染核验为 129 页 |
| `线性代数复习资料.pdf` | LaTeX（XeLaTeX）排版，A4，118 页；含封面、目录、十三讲正文、附录 A 公式速查、附录 B 综合自测卷、附录 C 课件课后习题索引；编译日志无错误、无 Overfull hbox |
| `线性代数复习资料.rar` | RAR 7 格式交付包；包含 PDF、DOCX、HTML、Markdown 四种成品与本说明文件 |

Word 版目录为自动目录域，文档已设置打开时更新域；若 Word 未自动刷新目录，可在目录处右键选择“更新域”。HTML 版为单文件，不依赖网络与外部 CDN，可直接双击打开。

## 精简版

另提供覆盖全部知识点、删去重复演算与多数习题的《线性代数复习资料（精简版）》。精简版按 lec1 至 lec13 保留每讲核心定义、定理、公式、判定条件、方法步骤、1 道典型例题与易错清单，并附高频易错点速查；适合考前快速梳理，需要完整例题与练习时使用详细版。

| 文件 | 说明 |
|---|---|
| `线性代数复习资料（精简版）.md` | 单文件 Markdown，约 3.3 万字，57.5 KB |
| `线性代数复习资料（精简版）.html` | 离线单文件交互 HTML，约 1.6 MB；15 个正文/附录区块，883 处公式由 KaTeX 静态渲染并内嵌字体 |
| `线性代数复习资料（精简版）.docx` | Word 版，约 48 KB；883 个原生可编辑 OMML 公式，15 个一级标题；LibreOffice 渲染核验为 37 页 |
| `线性代数复习资料（精简版）.pdf` | LaTeX（XeLaTeX）排版，A4，33 页；含封面、目录、十三讲精简正文与高频易错点速查，编译日志无错误、无 Overfull hbox |
| `线性代数复习资料（精简版）.rar` | 精简版 RAR 7 交付包，包含精简版 PDF、DOCX、HTML、Markdown 与本说明文件 |

## 内容结构

| 部分 | 内容 |
|---|---|
| 导读 | 使用说明、课程知识地图与复习路线、符号约定 |
| 第 1—4 讲 | 线性方程组简介；行列式的定义、性质与展开；行列式计算、Cramer 法则与矩阵初步 |
| 第 5—7 讲 | 矩阵乘法与转置；逆矩阵与分块矩阵；矩阵初等变换、初等矩阵与等价标准形 |
| 第 8—9 讲 | 矩阵的秩与线性方程组的解；向量组的线性组合及线性相关性 |
| 第 10—11 讲 | 最大无关组与秩、向量空间与基；基变换、基础解系与解的结构 |
| 第 12 讲 | 向量内积、正交化、正交矩阵、特征值与特征向量 |
| 第 13 讲 | 特征值性质、相似矩阵、矩阵可对角化与判定、实对称矩阵正交对角化、利用对角化求矩阵幂 |
| 附录 A | 按讲次汇总核心公式、定理与判定条件 |
| 附录 B | 16 道期末综合自测题（6 选择 + 6 填空 + 4 解答，满分 100 分）及参考答案与提示 |
| 附录 C | 课件列出的教材课后习题编号与课件补充题索引 |

每讲统一包含学习目标、知识地图、核心概念与定理、方法与步骤、3—7 道例题精讲、易错提醒、5—6 道本讲自测及参考答案。全书共 73 个例题提示框、72 道讲内自测题、146 个彩色提示框；课件中的课堂练习与课后补充题均补入对应讲次并给出解答或提示，重复幻灯片合并到对应知识点。

## 目录

| 路径 | 用途 |
|---|---|
| `content/` | 详细版单一源文件：`frontmatter.md`、`lec01.md`—`lec13.md`、`appendix_a.md`、`appendix_b.md`、`appendix_c.md` |
| `content_compact/` | 精简版单一源文件：`frontmatter.md`、`lec01.md`—`lec13.md`、`appendix.md` |
| `source_pdf/` | 十三份输入课件 PDF 的完整副本（本地保留，不纳入 GitHub 仓库） |
| `source/` | MinerU 转换产物，每份课件一个目录（本地保留，不纳入 GitHub 仓库） |
| `work/` | MinerU 日志、构建中间件、`reference.docx`、核验输出（本地构建目录，不纳入 GitHub 仓库） |
| `scripts/` | 四个构建脚本、`divs.lua`、`make_reference_docx.py`、`check_deliverables.py` |
| `latex/` | `main.tex`、`main_compact.tex`、`preamble.tex`、`chapters/*.tex`、`compact_chapters/*.tex`（由正文生成）与编译输出 |
| `tools/` | 本地 KaTeX 渲染器与 `node_modules` |
| `CONVENTIONS.md` | 内容范围、体例、提示框语法、公式记号与构建规范 |

## 重新生成

在项目根目录 `D:/project2/01-004_linear-algebra-review` 依次执行：

```bash
python scripts/build_md.py
python scripts/build_html.py
python scripts/build_latex.py
python scripts/build_docx.py
python scripts/check_deliverables.py

python scripts/build_md.py --compact
python scripts/build_html.py --compact
python scripts/build_latex.py --compact
python scripts/build_docx.py --compact
python scripts/check_deliverables.py --compact
```

构建依赖：Python 3.14（`markdown`、`lxml`、`pypdf`）、Node.js 与本地 `tools/` 下的 KaTeX、Pandoc 3.8、TeX Live 2025 XeLaTeX、LibreOffice（仅 Word 渲染核验使用）、Poppler `pdftotext`。仓库不包含 `tools/node_modules`，首次构建前在 `tools/` 目录执行 `npm install`。

## 来源与覆盖

十三份输入 PDF 的转换产物位于 `source/<课件名>/markdown.md`，全部使用 MinerU advanced + OCR 模式转换，日志为 `work/mineru_convert.log`；原始 PDF 与转换产物均保留在本地，不随仓库分发。第 12 讲课件覆盖内积与特征向量，第 13 讲覆盖相似矩阵、矩阵对角化与实对称矩阵正交对角化；§5 二次型未在课件范围内。
