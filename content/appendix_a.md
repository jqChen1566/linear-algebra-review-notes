# 附录A 核心公式与定理速查

本附录按讲次顺序汇总全书的定义、定理、公式与判定条件，供复习与答题时快速查阅。各条目的适用范围与易错点在正文对应讲次中展开，本附录只保留结论与使用条件。

## 第1讲 线性方程组与消元法

::: {.formula title="线性方程组与初等变换"}
- 线性方程组的同解变换：交换两个方程；用非零数乘某个方程；把某个方程的 $k$ 倍加到另一个方程。
- 对应增广矩阵的初等行变换：$r_i\leftrightarrow r_j$、$r_i\times k\ (k\neq0)$、$r_i+kr_j$。
- 行阶梯形：主元随行号增加向右移动，零行在下方；行最简形：主元为 $1$，主元所在列其余元素全为零。行阶梯形不唯一，行最简形唯一。
- 解的初步判定：阶梯形中出现 $0=d\ (d\neq0)$ 则无解；否则有解。有解时非零行数等于未知量个数 $n$ 则唯一，小于 $n$ 则无穷多解。
- 通解写法：主变量由自由未知量表示，自由未知量个数等于 $n-r$。
:::

## 第2讲 行列式的定义

::: {.formula title="排列、逆序数与 $n$ 阶行列式"}
- 全排列数 $P_n=n!$；逆序数 $t(i_1i_2\cdots i_n)$ 为排列中逆序的总数；逆序数为奇数称奇排列，为偶数称偶排列。
- 对换改变排列的奇偶性；$n$ 阶行列式
$$
D=\sum_{p_1p_2\cdots p_n}(-1)^{t(p_1p_2\cdots p_n)}a_{1p_1}a_{2p_2}\cdots a_{np_n}.
$$
- 行列式共有 $n!$ 项，每项来自不同行、不同列的 $n$ 个元素；列标排列为偶排列取正号，为奇排列取负号。
- 二阶、三阶可用对角线法则；四阶及以上没有对角线法则。
- 对角、上三角、下三角行列式均等于主对角线元素之积。
- $n$ 阶反对角行列式 $=(-1)^{n(n-1)/2}a_{1n}a_{2,n-1}\cdots a_{n1}$。
- 一阶行列式 $|a|=a$，与绝对值记号不同。
:::

## 第3讲 行列式的性质与展开

::: {.formula title="六条性质、展开定理与余子式"}
- $D=D^{\mathrm{T}}$。
- $r_i\leftrightarrow r_j$ 或 $c_i\leftrightarrow c_j$ 使行列式变号；两行（列）相同行列式为零。
- $r_i\times k$ 或 $c_i\times k$ 使行列式变为 $k$ 倍；某行（列）公因子可提出；两行（列）成比例行列式为零。
- 某一行（列）为两数之和时，可按该行（列）拆成两个行列式之和，每次只拆一行（列）。
- $r_i+kr_j$ 或 $c_i+kc_j$ 不改变行列式值。
- 余子式 $M_{ij}$：划去第 $i$ 行第 $j$ 列所得 $n-1$ 阶行列式；代数余子式 $A_{ij}=(-1)^{i+j}M_{ij}$。
- 按行（列）展开：
$$
D=\sum_{k=1}^n a_{ik}A_{ik}=\sum_{k=1}^n a_{kj}A_{kj}.
$$
- 异行（列）代数余子式乘积和为零：
$$
\sum_{k=1}^n a_{ik}A_{jk}=0\ (i\neq j),\qquad
\sum_{k=1}^n a_{ki}A_{kj}=0\ (i\neq j).
$$
- 分块三角行列式：
$$
\begin{vmatrix}D_1&C\\ O&D_2\end{vmatrix}
=\begin{vmatrix}D_1&O\\ C&D_2\end{vmatrix}
=|D_1||D_2|.
$$
:::

## 第4讲 行列式计算与 Cramer 法则

::: {.formula title="范德蒙德行列式、Cramer 法则与矩阵线性运算"}
- 范德蒙德行列式：
$$
D_n=\begin{vmatrix}1&1&\cdots&1\\ x_1&x_2&\cdots&x_n\\ \vdots&\vdots&&\vdots\\ x_1^{n-1}&x_2^{n-1}&\cdots&x_n^{n-1}\end{vmatrix}
=\prod_{1\le j<i\le n}(x_i-x_j).
$$
- Cramer 法则：$n$ 个方程 $n$ 个未知量，$D=|A|\neq0$ 时，$x_j=D_j/D$，其中 $D_j$ 是用常数项替换 $D$ 的第 $j$ 列所得行列式。
- $D=0$ 时非齐次方程组无解或有无穷多解；齐次方程组 $D=0$ 时有非零解，$D\neq0$ 时只有零解。
- Cramer 法则仅适用于方程个数等于未知量个数；实际求解常用消元法。
- 矩阵线性运算：同型矩阵可相加，$kA=(ka_{ij})$；$A+O=A$，$A+(-A)=O$。
- 特殊矩阵：对角矩阵 $\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$、单位矩阵 $E$、数量矩阵 $kE$、上（下）三角矩阵。
:::

## 第5讲 矩阵乘法、转置与方阵行列式

::: {.formula title="矩阵乘法与方阵行列式"}
- $A_{m\times s}B_{s\times n}=C_{m\times n}$，$c_{ij}=\sum_{k=1}^s a_{ik}b_{kj}$；左矩阵列数等于右矩阵行数时乘积有定义。
- 运算律：$(AB)C=A(BC)$，$A(B+C)=AB+AC$，$(B+C)A=BA+CA$，$E_mA=AE_n=A$。
- 一般 $AB\neq BA$；$AB=O$ 不能推出 $A=O$ 或 $B=O$；$AB=AC$ 且 $A\neq O$ 不能推出 $B=C$。
- $A^kA^l=A^{k+l}$，$(A^k)^l=A^{kl}$；仅当 $AB=BA$ 时 $(AB)^k=A^kB^k$、$(A+B)^2=A^2+2AB+B^2$。
- $f(A)=a_0E+a_1A+\cdots+a_mA^m$，常数项补 $E$。
- 转置：$(A^{\mathrm{T}})^{\mathrm{T}}=A$，$(A+B)^{\mathrm{T}}=A^{\mathrm{T}}+B^{\mathrm{T}}$，$(\lambda A)^{\mathrm{T}}=\lambda A^{\mathrm{T}}$，$(AB)^{\mathrm{T}}=B^{\mathrm{T}}A^{\mathrm{T}}$。
- 对称矩阵 $A^{\mathrm{T}}=A$；反对称矩阵 $A^{\mathrm{T}}=-A$，其主对角线元素全为零。
- 方阵行列式：$|A^{\mathrm{T}}|=|A|$，$|\lambda A|=\lambda^n|A|$，$|AB|=|A||B|=|BA|$。
:::

## 第6讲 逆矩阵与分块矩阵

::: {.formula title="逆矩阵与分块矩阵运算"}
- 逆矩阵定义：$AB=BA=E$，记 $B=A^{-1}$；逆矩阵唯一。
- $A$ 可逆 $\iff |A|\neq0$；若 $AB=E$（或 $BA=E$）且 $A,B$ 同阶，则 $B=A^{-1}$。
- 伴随矩阵 $A^{*}$：$A_{ij}$ 位于第 $j$ 行第 $i$ 列；$AA^{*}=A^{*}A=|A|E$。
- 求逆公式：$A^{-1}=A^{*}/|A|$；二阶 $\begin{pmatrix}a&b\\ c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\ -c&a\end{pmatrix}$。
- 运算性质：$(A^{-1})^{-1}=A$，$(A^{\mathrm{T}})^{-1}=(A^{-1})^{\mathrm{T}}$，$(\lambda A)^{-1}=\frac1\lambda A^{-1}$，$(AB)^{-1}=B^{-1}A^{-1}$。
- 一般 $(A+B)^{-1}\neq A^{-1}+B^{-1}$；$Ax=b\Rightarrow x=A^{-1}b$。
- 分块矩阵：同型同分块可加减；数乘逐块乘；乘法要求列分块与行分块一致；转置时子块换位且每个子块自身转置。
:::

## 第7讲 初等变换、初等矩阵与等价标准形

::: {.formula title="初等变换与求逆"}
- 初等行（列）变换：对换、非零数乘、倍加；逆变换同类型。
- 行等价 $A\xrightarrow{r}B\iff PA=B\ (P\text{ 可逆})$；列等价 $A\xrightarrow{c}B\iff AQ=B\ (Q\text{ 可逆})$；等价 $A\sim B\iff PAQ=B$。
- 等价标准形 $F=\begin{pmatrix}E_r&O\\ O&O\end{pmatrix}$，$r=R(A)$；$A\sim B\iff R(A)=R(B)$。
- 初等矩阵：单位矩阵经一次初等变换所得；左乘作行变换，右乘作列变换：
$$
E(i,j)^{-1}=E(i,j),\quad E(i(k))^{-1}=E(i(1/k)),\quad E(i,j(k))^{-1}=E(i,j(-k)).
$$
- $n$ 阶方阵 $A$ 可逆 $\iff A\sim E_n\iff R(A)=n\iff A$ 为若干初等矩阵的乘积。
- 求逆：$(A\mid E)\xrightarrow{r}(E\mid A^{-1})$。
- 解 $AX=B$：$(A\mid B)\xrightarrow{r}(E\mid A^{-1}B)$。
- 解 $XA=C$：两边转置为 $A^{\mathrm{T}}X^{\mathrm{T}}=C^{\mathrm{T}}$，对 $(A^{\mathrm{T}}\mid C^{\mathrm{T}})$ 作行变换，再转置。
- 分块对角矩阵 $A=\operatorname{diag}(A_1,\ldots,A_s)$：$|A|=\prod|A_i|$，$A^k=\operatorname{diag}(A_1^k,\ldots,A_s^k)$，$A^{-1}=\operatorname{diag}(A_1^{-1},\ldots,A_s^{-1})$（各 $A_i$ 可逆）。
:::

## 第8讲 矩阵的秩与线性方程组的解

::: {.formula title="秩与解的判定"}
- $k$ 阶子式：任取 $k$ 行 $k$ 列交叉处元素构成的行列式；$R(A)$ 为非零子式的最高阶数 $=$ 行阶梯形非零行数 $=$ 等价标准形中 $E_r$ 的阶数。
- 基本性质：$0\le R(A)\le\min(m,n)$；$R(A^{\mathrm{T}})=R(A)$；$R(kA)=R(A)\ (k\neq0)$；可逆矩阵不改变秩：$R(PAQ)=R(A)$。
- $n$ 阶方阵：$R(A)=n\iff|A|\neq0$；$R(A)<n\iff|A|=0$。
- $n$ 元方程组 $Ax=b$：
  - 无解 $\iff R(A)<R(A,b)$；
  - 唯一解 $\iff R(A)=R(A,b)=n$；
  - 无穷多解 $\iff R(A)=R(A,b)<n$。
- $Ax=b$ 有解 $\iff R(A)=R(A,b)$；有解时自由未知量个数为 $n-R(A)$。
- 齐次方程组 $Ax=0$：只有零解 $\iff R(A)=n$；有非零解 $\iff R(A)<n$；$m<n$ 时必有非零解。
- 矩阵方程 $AX=B$ 有解 $\iff R(A)=R(A,B)$。
- 方程组向量形式：$Ax=b\iff x_1\alpha_1+\cdots+x_n\alpha_n=b$。
:::

## 第9讲 向量组的线性组合与线性相关性

::: {.formula title="线性表示、等价与相关性"}
- $\beta$ 能由 $\alpha_1,\ldots,\alpha_m$ 线性表示 $\iff Ax=\beta$ 有解 $\iff R(A)=R(A,\beta)$，$A=(\alpha_1,\ldots,\alpha_m)$。
- 向量组 $B$ 能由 $A$ 线性表示 $\iff R(A,B)=R(A)$；$A,B$ 等价 $\iff R(A)=R(B)=R(A,B)$。
- $\alpha_1,\ldots,\alpha_m$ 线性相关 $\iff$ 存在不全为零的 $k_1,\ldots,k_m$ 使 $\sum k_i\alpha_i=0$。
- 判别：按列组成 $A$，线性相关 $\iff R(A)<m$；线性无关 $\iff R(A)=m$。$m=n$ 时可用 $|A|=0/\neq0$ 判别。
- 相关 $\iff$ 至少有一个向量能由其余向量线性表示；含零向量的向量组相关。
- 部分相关则整体相关；整体无关则部分无关。
- 原组无关，则延伸组无关；原组相关，则缩短组相关。
- $m$ 个 $n$ 维向量，$m>n$ 时一定线性相关。
- 若 $\alpha_1,\ldots,\alpha_m$ 无关而 $\alpha_1,\ldots,\alpha_m,\beta$ 相关，则 $\beta$ 可由 $\alpha_1,\ldots,\alpha_m$ 唯一表示。
:::

## 第10讲 最大无关组、秩与向量空间

::: {.formula title="向量组的秩、矩阵的秩与基"}
- 最大无关组：组内线性无关，再添原组中任一其余向量都线性相关；所含向量个数为向量组的秩。
- 向量组与它的最大无关组等价；最大无关组一般不唯一，但个数相同。
- 若 $B$ 能由 $A$ 线性表示，则 $R(B)\le R(A)$；等价向量组秩相等。
- 矩阵行秩 $=$ 列秩 $=$ 矩阵的秩 $=$ 行阶梯形非零行数 $=$ 最高阶非零子式阶数。
- 求列向量组最大无关组：$A\xrightarrow{r}J$（行最简形），主元列位置对应 $A$ 的列构成最大无关组；其余列的组合系数由 $J$ 中对应列读出。
- 秩的性质：
$$
\max\{R(A),R(B)\}\le R(A,B)\le R(A)+R(B),\quad
R(A+B)\le R(A)+R(B),
$$
$$
R(AB)\le\min\{R(A),R(B)\},\quad
AB=O\Rightarrow R(A)+R(B)\le n\ (A_{m\times n}).
$$
- 向量空间：非空且对加法、数乘封闭；子空间：非空子集对加法、数乘封闭。
- 基：线性无关且能表示空间中任意向量；维数为基所含向量个数；$\{0\}$ 的维数为 $0$。
- 由 $\alpha_1,\ldots,\alpha_m$ 生成的向量空间的基为其最大无关组，维数等于向量组的秩。
- 坐标：$x=x_1\alpha_1+\cdots+x_r\alpha_r$，$(x_1,\ldots,x_r)$ 为基 $\alpha_1,\ldots,\alpha_r$ 下的坐标；解 $AX=x$ 可求坐标。
:::

## 第11讲 基变换与线性方程组解的结构

::: {.formula title="过渡矩阵、基础解系与通解"}
- 基 $A=(\alpha_1,\ldots,\alpha_r)$ 到基 $B=(\beta_1,\ldots,\beta_r)$ 的过渡矩阵 $P$ 满足 $B=AP$，$P=A^{-1}B$；$(A\mid B)\xrightarrow{r}(E\mid P)$。
- 坐标变换：$x=Py$，$y=P^{-1}x$，其中 $x$ 为旧基 $A$ 下坐标，$y$ 为新基 $B$ 下坐标。
- 齐次方程组 $Ax=0$ 的解集为解空间；其基称为基础解系。
- 解空间维数：$\dim S=n-R(A)$；基础解系含 $n-R(A)$ 个向量；通解 $x=c_1\xi_1+\cdots+c_{n-R(A)}\xi_{n-R(A)}$。
- 求基础解系：$A\xrightarrow{r}$ 行最简形；自由未知量依次取单位向量，求出主变量。
- 非齐次方程组 $Ax=b$ 的通解：
$$
x=\eta^{*}+c_1\xi_1+\cdots+c_{n-r}\xi_{n-r},
$$
其中 $\eta^{*}$ 为 $Ax=b$ 的一个特解，$\xi_1,\ldots,\xi_{n-r}$ 为导出组 $Ax=0$ 的基础解系。
- 解空间应用：$AB=O\Rightarrow R(A)+R(B)\le n$；$Ax=0$ 与 $Bx=0$ 同解 $\Rightarrow R(A)=R(B)$；实矩阵 $R(A^{\mathrm{T}}A)=R(A)$。
:::

## 第12讲 内积、正交化与特征值

::: {.formula title="内积、施密特正交化、正交矩阵与特征值"}
- 内积 $(x,y)=x^{\mathrm{T}}y$；长度 $\|x\|=\sqrt{(x,x)}$；夹角 $\theta=\arccos\dfrac{(x,y)}{\|x\|\|y\|}$（$x,y\neq0$）；$(x,y)=0\iff x\perp y$。
- Cauchy-Schwarz 不等式：$(x,y)^2\le\|x\|^2\|y\|^2$。
- 两两正交的非零向量组线性无关。
- 正交基下坐标 $x_i=(x,\alpha_i)/(\alpha_i,\alpha_i)$；标准正交基下 $x_i=(x,e_i)$。
- 施密特正交化：
$$
\beta_1=\alpha_1,\qquad
\beta_k=\alpha_k-\sum_{j=1}^{k-1}\frac{(\alpha_k,\beta_j)}{(\beta_j,\beta_j)}\beta_j,\qquad
e_k=\frac{\beta_k}{\|\beta_k\|}.
$$
- 正交矩阵：$A^{\mathrm{T}}A=AA^{\mathrm{T}}=E\iff A^{-1}=A^{\mathrm{T}}$；列（行）向量组为标准正交基；$|A|=\pm1$；逆矩阵与乘积仍为正交矩阵。
- 正交变换 $y=Px$（$P$ 正交）保持长度：$\|Px\|=\|x\|$，并保持内积、距离与夹角。
- 特征值与特征向量：$Ax=\lambda x$，$x\neq0$；特征方程 $|A-\lambda E|=0$；特征值 $\lambda_i$ 对应的特征向量为 $(A-\lambda_iE)x=0$ 的非零解。
- 求特征向量：对每个 $\lambda_i$，求 $(A-\lambda_iE)x=0$ 的基础解系 $p_1,\ldots,p_s$，全部特征向量为 $k_1p_1+\cdots+k_sp_s$（$k_j$ 不全为零）。
- 对角矩阵、上（下）三角矩阵的特征值为主对角线元素。
- 若 $\lambda_1,\ldots,\lambda_n$ 为全部特征值（计重数），则 $\sum\lambda_i=\operatorname{tr}(A)$，$\prod\lambda_i=|A|$。
:::

## 第13讲 相似矩阵与矩阵对角化

::: {.formula title="特征值性质、相似与对角化"}
- 若 $Ap=\lambda p\ (p\neq0)$，则 $A^kp=\lambda^kp$，$\varphi(A)p=\varphi(\lambda)p$；$A$ 可逆时 $A^{-1}p=\frac1\lambda p$，$A^{*}$ 对应特征值为 $|A|/\lambda$。
- 互不相同特征值对应的特征向量线性无关；属于不同特征值的特征向量之和一般不是特征向量。
- 相似：$P^{-1}AP=B$；合同：$C^{\mathrm{T}}AC=B$；等价：$PAQ=B$。相似、合同都是等价关系的特殊情形；相似矩阵有相同特征多项式、特征值、迹与行列式。
- $n$ 阶方阵 $A$ 可对角化 $\iff A$ 有 $n$ 个线性无关特征向量 $\iff$ 每个 $k_i$ 重特征值 $\lambda_i$ 满足 $R(A-\lambda_iE)=n-k_i$。
- 对角化：$P=(p_1,\ldots,p_n)$，$P^{-1}AP=\Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$，列与对角元次序一致；$A^m=P\Lambda^mP^{-1}$。
- 实对称矩阵特征值为实数，不同特征值的特征向量正交；存在正交矩阵 $P$ 使
$$
P^{-1}AP=P^{\mathrm{T}}AP=\Lambda.
$$
- 实对称矩阵正交对角化：求各特征值的特征向量；同一重特征值内部施密特正交化；全部单位化，按列排成正交矩阵 $P$。若只求相似对角化，可省略同特征值内部正交化与单位化。
- $m$ 重实对称特征值 $\lambda$ 满足 $R(A-\lambda E)=n-m$，对应恰有 $m$ 个线性无关特征向量。
:::
