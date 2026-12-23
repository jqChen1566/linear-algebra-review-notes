# 逆矩阵与分块矩阵

> 对应课件：lec6_c2-逆矩阵与分块矩阵.pdf  
> 本讲主线：由一元方程 $ax=b$ 的解法类比引出逆矩阵，建立伴随矩阵与可逆的充要条件，掌握逆矩阵的性质与求法，并把矩阵运算推广到分块矩阵。

## 学习目标

- 理解逆矩阵的定义、唯一性与可逆的充要条件 $|A|\neq0$。
- 掌握伴随矩阵的定义、$AA^{*}=A^{*}A=|A|E$ 与求逆公式 $A^{-1}=A^{*}/|A|$。
- 掌握逆矩阵的运算性质，能用定义法对抽象矩阵证明可逆并求逆。
- 理解分块矩阵的加法、数乘、乘法与转置规则，能利用分块简化矩阵运算。

## 知识地图

逆矩阵定义与唯一性 → 伴随矩阵 → 可逆充要条件与求逆公式 → 逆矩阵性质与抽象矩阵求逆 → 分块矩阵定义 → 分块加法、数乘、乘法、转置。逆矩阵是第 7 讲初等变换求逆与第 11 讲过渡矩阵的理论基础；分块矩阵则是处理高阶结构与后续分块对角矩阵的工具。

## 一、逆矩阵的定义与充要条件

### 1. 由一元方程引入

一元一次方程 $ax=b$ 在 $a\neq0$ 时两边乘 $a^{-1}$ 得 $x=a^{-1}b$。对 $n$ 阶方阵 $A$ 与线性方程组 $Ax=b$，能否寻找 $n$ 阶方阵 $B$ 使 $BA=AB=E$，进而在两边左乘 $B$ 得到 $x=Bb$？这引出逆矩阵的概念。

::: {.formula title="逆矩阵的定义与唯一性"}
设 $A$ 为 $n$ 阶方阵，若存在 $n$ 阶方阵 $B$ 使

$$
AB=BA=E,
$$

则称 $A$ 可逆，$B$ 称为 $A$ 的逆矩阵，记作 $A^{-1}$。可逆矩阵的逆矩阵唯一：若 $B,C$ 都是 $A$ 的逆，则 $B=BE=B(AC)=(BA)C=EC=C$。
:::

### 2. 可逆的充要条件

若 $A$ 可逆，则 $AB=E$ 两边取行列式得 $|A||B|=1$，所以 $|A|\neq0$。反之，当 $|A|\neq0$ 时，可以构造出 $A^{-1}$。因此

$$
A\text{ 可逆}\iff |A|\neq0.
$$

$|A|\neq0$ 的方阵称为非奇异矩阵或满秩矩阵，$|A|=0$ 的方阵称为奇异矩阵或降秩矩阵。对 $n$ 阶方阵 $A,B$，若 $AB=E$（或 $BA=E$），则 $|A||B|=1$，从而 $|A|\neq0,|B|\neq0$，于是 $A,B$ 都可逆，且 $B=A^{-1},A=B^{-1}$。验证一个方阵可逆时，只需验证单侧 $AB=E$ 或 $BA=E$ 即可。

### 3. 伴随矩阵与求逆公式

设 $A=(a_{ij})_{n\times n}$，$A_{ij}$ 为元素 $a_{ij}$ 的代数余子式。称

$$
A^{*}=\begin{pmatrix}
A_{11}&A_{21}&\cdots&A_{n1}\\
A_{12}&A_{22}&\cdots&A_{n2}\\
\vdots&\vdots&&\vdots\\
A_{1n}&A_{2n}&\cdots&A_{nn}
\end{pmatrix}
$$

为 $A$ 的伴随矩阵。注意排列顺序：$a_{ij}$ 的代数余子式 $A_{ij}$ 位于 $A^{*}$ 的第 $j$ 行第 $i$ 列，即伴随矩阵是代数余子式矩阵的转置。

由行列式展开定理与异行乘积和为零的结论，

$$
AA^{*}=A^{*}A=|A|E.
$$

当 $|A|\neq0$ 时，两边除以 $|A|$ 得

$$
A^{-1}=\frac{1}{|A|}A^{*},\qquad |A^{-1}|=\frac1{|A|}.
$$

对二阶方阵 $\begin{pmatrix}a&b\\ c&d\end{pmatrix}$，若 $ad-bc\neq0$，则

$$
\begin{pmatrix}a&b\\ c&d\end{pmatrix}^{-1}
=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\ -c&a\end{pmatrix},
$$

即主对角线元素互换、副对角线元素变号，再除以行列式。

::: {.keypoints title="核心要点"}
- 只有方阵才谈可逆；非方阵不存在逆矩阵。
- $A$ 可逆 $\iff |A|\neq0\iff R(A)=n\iff Ax=0$ 只有零解（后续讲次从不同角度表述同一事实）。
- 伴随矩阵 $A^{*}$ 的元素按“行变列”排列；$AA^{*}=|A|E$，但一般 $A^{*}\neq A^{-1}$，只有 $|A|=1$ 时二者才相等。
- 若 $AB=E$ 且 $A,B$ 为同阶方阵，则 $BA=E$，$B=A^{-1}$；验证可逆不必同时验证两侧。
:::

## 二、逆矩阵的性质与求法

### 1. 运算性质

若 $A,B$ 为同阶可逆矩阵，$\lambda\neq0$，则 $A^{-1},A^{\mathrm{T}},\lambda A,AB$ 都可逆，且

$$
(A^{-1})^{-1}=A,\qquad (A^{\mathrm{T}})^{-1}=(A^{-1})^{\mathrm{T}},\qquad (\lambda A)^{-1}=\frac1\lambda A^{-1},\qquad (AB)^{-1}=B^{-1}A^{-1}.
$$

乘积的逆要“倒序”，与转置的倒序规则一致；$(AB)^{-1}=B^{-1}A^{-1}$ 可由 $(B^{-1}A^{-1})(AB)=B^{-1}EB=E$ 直接验证。一般 $(A+B)^{-1}\neq A^{-1}+B^{-1}$，甚至 $A+B$ 未必可逆。

### 2. 求逆矩阵的方法

::: {.method title="求逆矩阵的三类方法"}
1. 公式法：$A^{-1}=\dfrac{1}{|A|}A^{*}$，适用于二阶、三阶方阵的显式求逆。
2. 定义法：寻找方阵 $B$ 使 $AB=E$ 或 $BA=E$，适用于由矩阵方程给出的抽象矩阵。
3. 初等行变换法：$(A\mid E)\xrightarrow{\text{初等行变换}}(E\mid A^{-1})$，适用于三阶及以上数值矩阵，第 7 讲展开。
:::

若 $A$ 可逆，线性方程组 $Ax=b$ 的解为 $x=A^{-1}b$。注意矩阵乘法不可交换，不能写成 $x=bA^{-1}$。把 $A^{-1}=\frac1{|A|}A^{*}$ 代入 $x=A^{-1}b$，第 $j$ 个分量为

$$
x_j=\frac{1}{|A|}\sum_{k=1}^{n}A_{kj}b_k=\frac{D_j}{|A|},
$$

其中 $D_j$ 是把 $|A|$ 的第 $j$ 列换成 $b$ 所得的行列式，这正是第 4 讲 Cramer 法则的矩阵证明。

::: {.note title="延伸说明：抽象矩阵求逆的配凑思路"}
若已知矩阵多项式方程如 $A^2-A-2E=O$，要把目标矩阵 $M$ 写成可逆，可对多项式作因式分解，凑出 $M\cdot N=kE$，则 $M^{-1}=\frac1kN$。例如 $A^2-A-2E=O$ 可改写为 $A(A-E)=2E$，从而 $A^{-1}=\frac12(A-E)$。配凑时保持矩阵乘法顺序，常数项补单位矩阵 $E$。
:::

## 三、分块矩阵及其运算

### 1. 分块矩阵的定义

用若干条横线与竖线把矩阵分成若干小块，每个小块称为子块，以子块为元素的形式上的矩阵称为分块矩阵。例如

$$
A=\left(\begin{array}{cc|cc}
a&1&0&0\\
0&a&0&0\\ \hline
1&0&b&1\\
0&1&1&b
\end{array}\right)
=\begin{pmatrix}A_1&O\\ E&A_2\end{pmatrix},
$$

其中 $A_1=\begin{pmatrix}a&1\\ 0&a\end{pmatrix}$，$A_2=\begin{pmatrix}b&1\\ 1&b\end{pmatrix}$。

### 2. 分块矩阵的加法、数乘与乘法

若 $A,B$ 为同型矩阵且采用相同的分块方式，则 $A+B$ 与 $A-B$ 按对应子块相加、相减；数乘 $\lambda A$ 是每个子块都乘 $\lambda$，形式上与普通矩阵运算相同。

分块乘法要求左矩阵的列分块方式与右矩阵的行分块方式一致。设

$$
A=\begin{pmatrix}A_{11}&\cdots&A_{1t}\\ \vdots&&\vdots\\ A_{s1}&\cdots&A_{st}\end{pmatrix},\qquad
B=\begin{pmatrix}B_{11}&\cdots&B_{1r}\\ \vdots&&\vdots\\ B_{t1}&\cdots&B_{tr}\end{pmatrix},
$$

则

$$
AB=\begin{pmatrix}C_{11}&\cdots&C_{1r}\\ \vdots&&\vdots\\ C_{s1}&\cdots&C_{sr}\end{pmatrix},\qquad C_{ij}=\sum_{k=1}^{t}A_{ik}B_{kj}.
$$

形式上把子块当作元素相乘相加，但必须保证每个乘法 $A_{ik}B_{kj}$ 有意义、每个加法同型。若分块方式不匹配，不能直接按块相乘。

### 3. 分块矩阵的转置

分块矩阵转置时，不仅子块的位置要按矩阵转置规则互换，而且每个子块自身也要转置：

$$
A=\begin{pmatrix}A_{11}&\cdots&A_{1r}\\ \vdots&&\vdots\\ A_{s1}&\cdots&A_{sr}\end{pmatrix}
\quad\Longrightarrow\quad
A^{\mathrm{T}}=\begin{pmatrix}A_{11}^{\mathrm{T}}&\cdots&A_{s1}^{\mathrm{T}}\\ \vdots&&\vdots\\ A_{1r}^{\mathrm{T}}&\cdots&A_{sr}^{\mathrm{T}}\end{pmatrix}.
$$

::: {.example title="例 6.5 三阶方阵求逆（课件练习）"}
求 $A=\begin{pmatrix}2&2&1\\ 3&1&5\\ 3&2&3\end{pmatrix}$ 的逆矩阵。

解：计算行列式

$$
|A|=\begin{vmatrix}2&2&1\\ 3&1&5\\ 3&2&3\end{vmatrix}
=2(3-10)-2(9-15)+(6-3)=-14+12+3=1\neq0,
$$

所以 $A$ 可逆。逐个计算代数余子式并按转置位置排成伴随矩阵，得

$$
A^{*}=\begin{pmatrix}-7&-4&9\\ 6&3&-7\\ 3&2&-4\end{pmatrix}.
$$

因为 $|A|=1$，所以

$$
A^{-1}=\frac{1}{|A|}A^{*}=\begin{pmatrix}-7&-4&9\\ 6&3&-7\\ 3&2&-4\end{pmatrix}.
$$

可直接验算 $AA^{-1}=E$。
:::

::: {.example title="例 6.6 解矩阵方程 AXB=C"}
设

$$
A=\begin{pmatrix}1&2&3\\ 2&2&1\\ 3&4&3\end{pmatrix},\quad
B=\begin{pmatrix}2&1\\ 5&3\end{pmatrix},\quad
C=\begin{pmatrix}1&3\\ 2&0\\ 3&1\end{pmatrix},
$$

求矩阵 $X$ 使 $AXB=C$。

解：$|A|=2\neq0$，$|B|=1\neq0$，故 $A,B$ 都可逆。分别求逆得

$$
A^{-1}=\begin{pmatrix}1&3&-2\\ -\frac32&-3&\frac52\\ 1&1&-1\end{pmatrix},\qquad
B^{-1}=\begin{pmatrix}3&-1\\ -5&2\end{pmatrix}.
$$

在 $AXB=C$ 两边左乘 $A^{-1}$、右乘 $B^{-1}$，得 $X=A^{-1}CB^{-1}$。先算

$$
A^{-1}C=\begin{pmatrix}1&1\\ 0&-2\\ 0&2\end{pmatrix},
$$

于是

$$
X=(A^{-1}C)B^{-1}
=\begin{pmatrix}1&1\\ 0&-2\\ 0&2\end{pmatrix}
\begin{pmatrix}3&-1\\ -5&2\end{pmatrix}
=\begin{pmatrix}-2&1\\ 10&-4\\ -10&4\end{pmatrix}.
$$
:::

::: {.example title="例 6.7 分块矩阵的加法与乘法（课件练习）"}
设

$$
A=\left(\begin{array}{cc|cc}
1&0&1&3\\
0&1&2&4\\ \hline
0&0&-1&0\\
0&0&0&-1
\end{array}\right),\qquad
B=\left(\begin{array}{cc|cc}
1&2&0&0\\
2&0&0&0\\ \hline
6&3&1&0\\
0&-2&0&1
\end{array}\right),
$$

求 $A+B$ 与 $AB$。

解：分块为

$$
A=\begin{pmatrix}E&A_1\\ O&-E\end{pmatrix},\quad
B=\begin{pmatrix}B_1&O\\ B_2&E\end{pmatrix},
$$

其中 $A_1=\begin{pmatrix}1&3\\ 2&4\end{pmatrix}$，$B_1=\begin{pmatrix}1&2\\ 2&0\end{pmatrix}$，$B_2=\begin{pmatrix}6&3\\ 0&-2\end{pmatrix}$。按对应子块相加：

$$
A+B=\begin{pmatrix}E+B_1&A_1\\ B_2&O\end{pmatrix}
=\begin{pmatrix}2&2&1&3\\ 2&1&2&4\\ 6&3&0&0\\ 0&-2&0&0\end{pmatrix}.
$$

按分块乘法：

$$
AB=\begin{pmatrix}E&A_1\\ O&-E\end{pmatrix}
\begin{pmatrix}B_1&O\\ B_2&E\end{pmatrix}
=\begin{pmatrix}B_1+A_1B_2&A_1\\ -B_2&-E\end{pmatrix}.
$$

计算

$$
B_1+A_1B_2=\begin{pmatrix}1&2\\ 2&0\end{pmatrix}
+\begin{pmatrix}1&3\\ 2&4\end{pmatrix}\begin{pmatrix}6&3\\ 0&-2\end{pmatrix}
=\begin{pmatrix}7&-1\\ 14&-2\end{pmatrix},
$$

所以

$$
AB=\begin{pmatrix}7&-1&1&3\\ 14&-2&2&4\\ -6&-3&-1&0\\ 0&2&0&-1\end{pmatrix}.
$$
:::

## 易错提醒

::: {.caution title="易错提醒"}
- 伴随矩阵 $A^{*}$ 是代数余子式矩阵的转置，写元素时行列位置不要放反；求二阶逆矩阵时记得副对角线变号。
- $(AB)^{-1}=B^{-1}A^{-1}$，顺序颠倒；$(A+B)^{-1}$ 一般不等于 $A^{-1}+B^{-1}$。
- $(\lambda A)^{-1}=\frac1\lambda A^{-1}$，系数取倒数，不是 $\lambda A^{-1}$。
- 分块矩阵转置时每个子块也要转置，并交换子块的行列位置；只交换子块不转置子块是错误的。
- 分块乘法必须满足列分块与行分块一致；不相容的分块不能直接相乘。
:::

## 例题精讲

::: {.example title="例 6.1 用伴随矩阵求三阶方阵的逆"}
求 $A=\begin{pmatrix}1&2&3\\ 2&1&2\\ 1&3&3\end{pmatrix}$ 的逆矩阵。

解：先算行列式：

$$
|A|=\begin{vmatrix}1&2&3\\ 2&1&2\\ 1&3&3\end{vmatrix}
=\begin{vmatrix}1&2&3\\ 0&-3&-4\\ 0&1&0\end{vmatrix}
=\begin{vmatrix}-3&-4\\ 1&0\end{vmatrix}=4\neq0,
$$

故 $A$ 可逆。计算各代数余子式：

$$
A_{11}=-3,\ A_{12}=-4,\ A_{13}=5,\quad
A_{21}=3,\ A_{22}=0,\ A_{23}=-1,\quad
A_{31}=1,\ A_{32}=4,\ A_{33}=-3.
$$

按转置位置排成伴随矩阵

$$
A^{*}=\begin{pmatrix}-3&3&1\\ -4&0&4\\ 5&-1&-3\end{pmatrix},
$$

于是

$$
A^{-1}=\frac14\begin{pmatrix}-3&3&1\\ -4&0&4\\ 5&-1&-3\end{pmatrix}.
$$

可验算 $AA^{-1}=E$。
:::

::: {.example title="例 6.2 抽象矩阵的可逆性与逆矩阵"}
设方阵 $A$ 满足 $A^2-A-2E=O$，证明 $A$ 与 $A+2E$ 都可逆，并求它们的逆矩阵。

证明：由 $A^2-A-2E=O$ 得

$$
A(A-E)=2E\quad\Longrightarrow\quad A\cdot\frac12(A-E)=E,
$$

所以 $A$ 可逆，且 $A^{-1}=\frac12(A-E)$。

再对 $A+2E$ 配凑。由 $A^2-A-2E=O$ 得

$$
(A+2E)(A-3E)=A^2-A-6E=(A^2-A-2E)-4E=-4E,
$$

因此

$$
(A+2E)\left[-\frac14(A-3E)\right]=E,
$$

所以 $A+2E$ 可逆，且 $(A+2E)^{-1}=-\frac14(A-3E)$。
:::

::: {.example title="例 6.3 利用逆矩阵解方程组"}
解线性方程组 $Ax=b$，其中 $A=\begin{pmatrix}3&-1\\ 2&1\end{pmatrix}$，$b=(1,1)^{\mathrm{T}}$。

解：$|A|=3\cdot1-(-1)\cdot2=5\neq0$，所以 $A$ 可逆，且

$$
A^{-1}=\frac15\begin{pmatrix}1&1\\ -2&3\end{pmatrix}.
$$

于是

$$
x=A^{-1}b=\frac15\begin{pmatrix}1&1\\ -2&3\end{pmatrix}\begin{pmatrix}1\\ 1\end{pmatrix}
=\frac15\begin{pmatrix}2\\ 1\end{pmatrix}
=\begin{pmatrix}\frac25\\ \frac15\end{pmatrix}.
$$

代回得 $3\cdot\frac25-\frac15=1$，$2\cdot\frac25+\frac15=1$，解正确。
:::

::: {.example title="例 6.4 分块矩阵的乘法"}
设

$$
A=\left(\begin{array}{cc|cc}
1&0&0&0\\
0&1&0&0\\ \hline
-1&2&1&0\\
1&1&0&1
\end{array}\right),\qquad
B=\left(\begin{array}{cc|cc}
1&0&1&0\\
-1&2&0&1\\ \hline
1&0&4&1\\
-1&-1&2&0
\end{array}\right),
$$

求 $AB$。

解：把 $A,B$ 分块为

$$
A=\begin{pmatrix}E&O\\ A_1&E\end{pmatrix},\qquad
B=\begin{pmatrix}B_{11}&E\\ B_{21}&B_{22}\end{pmatrix},
$$

其中 $A_1=\begin{pmatrix}-1&2\\ 1&1\end{pmatrix}$，$B_{11}=\begin{pmatrix}1&0\\ -1&2\end{pmatrix}$，$B_{21}=\begin{pmatrix}1&0\\ -1&-1\end{pmatrix}$，$B_{22}=\begin{pmatrix}4&1\\ 2&0\end{pmatrix}$。按分块乘法：

$$
AB=\begin{pmatrix}B_{11}&E\\ A_1B_{11}+B_{21}&A_1+B_{22}\end{pmatrix}.
$$

计算得

$$
A_1B_{11}+B_{21}=\begin{pmatrix}-3&4\\ 0&2\end{pmatrix}+\begin{pmatrix}1&0\\ -1&-1\end{pmatrix}=\begin{pmatrix}-2&4\\ -1&1\end{pmatrix},
$$
$$
A_1+B_{22}=\begin{pmatrix}-1&2\\ 1&1\end{pmatrix}+\begin{pmatrix}4&1\\ 2&0\end{pmatrix}=\begin{pmatrix}3&3\\ 3&1\end{pmatrix}.
$$

所以

$$
AB=\begin{pmatrix}1&0&1&0\\ -1&2&0&1\\ -2&4&3&3\\ -1&1&3&1\end{pmatrix}.
$$
:::

## 本讲自测

1. 求 $A=\begin{pmatrix}3&5\\ 2&6\end{pmatrix}$ 的逆矩阵。
2. 设 $A^2=O$，证明 $E+A$ 可逆，并求其逆矩阵。
3. 设 $A,B$ 均三阶可逆，化简 $(AB)^{-1}A$ 与 $(A^{-1}B)^{-1}$。
4. 判断 $A=\begin{pmatrix}1&2\\ 2&4\end{pmatrix}$ 是否可逆；若不可逆，说明理由。
5. 设 $A=\begin{pmatrix}2&1\\ 1&0\end{pmatrix}$，求 $A^{-1}$；并解 $Ax=(3,1)^{\mathrm{T}}$。

## 参考答案与提示

1. $|A|=18-10=8$，$A^{-1}=\frac18\begin{pmatrix}6&-5\\ -2&3\end{pmatrix}$。
2. $(E+A)(E-A)=E-A^2=E$，所以 $E+A$ 可逆，$(E+A)^{-1}=E-A$。
3. $(AB)^{-1}A=B^{-1}A^{-1}A=B^{-1}$；$(A^{-1}B)^{-1}=B^{-1}(A^{-1})^{-1}=B^{-1}A$。
4. $|A|=1\cdot4-2\cdot2=0$，所以 $A$ 奇异，不可逆。
5. $|A|=2\cdot0-1\cdot1=-1$，$A^{-1}=\frac{1}{-1}\begin{pmatrix}0&-1\\ -1&2\end{pmatrix}=\begin{pmatrix}0&1\\ 1&-2\end{pmatrix}$；$x=A^{-1}(3,1)^{\mathrm{T}}=(1,1)^{\mathrm{T}}$。
