# 矩阵初等变换

> 对应课件：lec7_c3-矩阵初等变换.pdf  
> 本讲主线：由按行、按列分块与分块对角矩阵过渡到矩阵的初等变换，建立初等变换、初等矩阵与矩阵等价标准形的联系，并掌握用初等行变换求逆矩阵和解矩阵方程的方法。

## 学习目标

- 理解按列分块、按行分块与分块对角矩阵的结构，掌握分块对角矩阵的行列式、幂与逆。
- 掌握三类初等行（列）变换及初等矩阵的定义，理解“左乘作行变换、右乘作列变换”。
- 理解矩阵的行等价、列等价、等价标准形与秩的第一种定义。
- 能熟练用 $(A\mid E)\to(E\mid A^{-1})$ 求逆，用 $(A\mid B)\to(E\mid A^{-1}B)$ 解矩阵方程，并能用转置处理 $XA=C$。

## 知识地图

特殊分块矩阵（按列分块、按行分块、分块对角） → 初等变换与逆变换 → 矩阵等价 → 行阶梯形与行最简形 → 等价标准形与秩 → 初等矩阵 → 初等变换的乘法表示 → 用初等行变换求逆与解矩阵方程。本讲把第 1 讲的消元法提升为矩阵语言，是第 8 讲秩判定与第 11 讲基础解系的直接工具。

## 一、特殊分块矩阵

### 1. 按列分块与按行分块

把 $m\times n$ 矩阵按列分块为 $A=(\alpha_1,\alpha_2,\ldots,\alpha_n)$，则线性方程组 $Ax=b$ 可写成向量形式

$$
\alpha_1x_1+\alpha_2x_2+\cdots+\alpha_nx_n=b.
$$

这为第 9 讲把方程组有解转化为“$b$ 能否由列向量组线性表示”做准备。把 $A$ 按行分块为 $A=(\beta_1^{\mathrm{T}},\beta_2^{\mathrm{T}},\ldots,\beta_m^{\mathrm{T}})^{\mathrm{T}}$，则每个方程对应一行。

### 2. 分块对角矩阵

若 $n$ 阶矩阵 $A$ 只有主对角线上有非零子块，其余子块均为零矩阵，且主对角线子块都是方阵，即

$$
A=\begin{pmatrix}
A_1&O&\cdots&O\\
O&A_2&\cdots&O\\
\vdots&\vdots&\ddots&\vdots\\
O&O&\cdots&A_s
\end{pmatrix},
$$

则称 $A$ 为分块对角矩阵。分块对角矩阵具有以下性质：

$$
|A|=|A_1||A_2|\cdots|A_s|,\qquad
A^k=\begin{pmatrix}A_1^k&O&\cdots&O\\ O&A_2^k&\cdots&O\\ \vdots&\vdots&\ddots&\vdots\\ O&O&\cdots&A_s^k\end{pmatrix},
$$

且 $A$ 可逆的充要条件是 $A_1,A_2,\ldots,A_s$ 都可逆，此时

$$
A^{-1}=\begin{pmatrix}
A_1^{-1}&O&\cdots&O\\
O&A_2^{-1}&\cdots&O\\
\vdots&\vdots&\ddots&\vdots\\
O&O&\cdots&A_s^{-1}
\end{pmatrix}.
$$

两个同型分块对角矩阵相乘，结果仍为分块对角矩阵，对角块为对应块的乘积。

::: {.keypoints title="核心要点"}
- 分块对角矩阵的行列式、幂、逆矩阵都可逐块计算；非对角块必须为零矩阵。
- 分块对角矩阵可逆当且仅当每个对角块可逆，且逆矩阵仍为分块对角矩阵。
- 按列分块使 $Ax=b$ 成为列向量的线性组合，按行分块则把方程组看作若干个方程的堆叠。
:::

## 二、矩阵的初等变换与等价标准形

### 1. 初等变换

矩阵的初等行变换包括三种：互换两行 $r_i\leftrightarrow r_j$；用非零数 $k$ 乘某一行 $r_i\times k$；把第 $j$ 行的 $k$ 倍加到第 $i$ 行 $r_i+kr_j$。把“行”换成“列”得到初等列变换，记作 $c_i\leftrightarrow c_j$、$c_i\times k$、$c_i+kc_j$。三种变换都可逆，逆变换与原变换同类型：

$$
(r_i\leftrightarrow r_j)^{-1}=r_i\leftrightarrow r_j,\qquad
(r_i\times k)^{-1}=r_i\times\frac1k,\qquad
(r_i+kr_j)^{-1}=r_i-kr_j.
$$

若矩阵 $A$ 经有限次初等行变换得到 $B$，称 $A$ 与 $B$ 行等价，记作 $A\xrightarrow{r}B$；类似定义列等价 $A\xrightarrow{c}B$。若经有限次初等变换（行或列均可）得到 $B$，称 $A$ 与 $B$ 等价，记作 $A\sim B$。矩阵等价满足反身性、对称性与传递性。

### 2. 行阶梯形、行最简形与等价标准形

行阶梯形矩阵满足：非零行的主元随行号增加向右移动；全零行位于非零行下方。行最简形矩阵在行阶梯形基础上还要求主元为 $1$、主元所在列其余元素全为零。行阶梯形不唯一，行最简形唯一。

若允许同时使用行变换与列变换，任意 $m\times n$ 矩阵 $A$ 都可化为等价标准形

$$
F=\begin{pmatrix}E_r&O\\ O&O\end{pmatrix}_{m\times n},
$$

其中 $r$ 等于行阶梯形中非零行的个数。称 $r$ 为矩阵 $A$ 的秩，记作 $R(A)$ 或 $\operatorname{rank}(A)$。这是矩阵秩的第一种定义。等价标准形由 $m,n,r$ 完全确定，因此

$$
A\sim B\iff R(A)=R(B).
$$

::: {.method title="把矩阵化为行最简形的步骤"}
1. 作初等行变换化为行阶梯形，确定主元位置。
2. 用非零数乘各行，使所有主元等于 $1$。
3. 从最下面一个主元开始，用倍加变换把它所在列的其他元素化为零。
4. 依次向上处理，最终得到行最简形；主元列为 $j_1<\cdots<j_r$，其余列为自由未知量对应的列。
:::

## 三、初等矩阵

### 1. 定义与三类初等矩阵

由单位矩阵 $E$ 经过一次初等变换所得的矩阵称为初等矩阵。三类初等变换对应三类初等矩阵：

- $E(i,j)$：交换单位矩阵的第 $i,j$ 行（或列）。
- $E(i(k))$：用非零数 $k$ 乘单位矩阵的第 $i$ 行（或第 $i$ 列），$k\neq0$。
- $E(i,j(k))$：把单位矩阵第 $j$ 行的 $k$ 倍加到第 $i$ 行；对应右乘时表示第 $i$ 列的 $k$ 倍加到第 $j$ 列。

### 2. 初等变换与矩阵乘法的关系

对 $A$ 施行一次初等行变换，相当于在 $A$ 的左边乘相应的 $m$ 阶初等矩阵；对 $A$ 施行一次初等列变换，相当于在 $A$ 的右边乘相应的 $n$ 阶初等矩阵：

$$
A\xrightarrow{r_i\leftrightarrow r_j}E(i,j)A,\qquad
A\xrightarrow{r_i\times k}E(i(k))A,\qquad
A\xrightarrow{r_i+kr_j}E(i,j(k))A.
$$

初等矩阵都可逆，其逆矩阵仍是同类型初等矩阵：

$$
E(i,j)^{-1}=E(i,j),\qquad
E(i(k))^{-1}=E(i(1/k)),\qquad
E(i,j(k))^{-1}=E(i,j(-k)).
$$

::: {.formula title="等价、初等矩阵与可逆的等价刻画"}
设 $A$ 为 $m\times n$ 矩阵，则：

1. $A\xrightarrow{r}B\iff$ 存在 $m$ 阶可逆矩阵 $P$ 使 $PA=B$。
2. $A\xrightarrow{c}B\iff$ 存在 $n$ 阶可逆矩阵 $Q$ 使 $AQ=B$。
3. $A\sim B\iff$ 存在 $m$ 阶可逆矩阵 $P$ 与 $n$ 阶可逆矩阵 $Q$ 使 $PAQ=B$。
4. 对 $n$ 阶方阵 $A$：$A$ 可逆 $\iff A\sim E_n\iff R(A)=n\iff$ $A$ 可表示成若干初等矩阵的乘积。
:::

## 四、用初等行变换求逆与解矩阵方程

### 1. 求逆矩阵

若 $A$ 为 $n$ 阶可逆矩阵，则只通过初等行变换可把 $A$ 化为 $E_n$。对增广分块矩阵 $(A\mid E)$ 作初等行变换，当左块变为 $E$ 时，右块就是 $A^{-1}$：

$$
(A\mid E)\xrightarrow{\text{初等行变换}}(E\mid A^{-1}).
$$

原理是：若 $P_k\cdots P_1A=E$，则 $P_k\cdots P_1=A^{-1}$，而 $P_k\cdots P_1(A\mid E)=(E\mid A^{-1})$。若左块无法化为 $E$，说明 $A$ 不可逆。

### 2. 解矩阵方程 $AX=B$

当 $A$ 可逆时，$X=A^{-1}B$。对 $(A\mid B)$ 作初等行变换：

$$
(A\mid B)\xrightarrow{\text{初等行变换}}(E\mid A^{-1}B).
$$

只要左块化为 $E$，右块即为 $X$，无需先单独求 $A^{-1}$。

### 3. 解矩阵方程 $XA=C$

当 $A$ 可逆时，$X=CA^{-1}$。直接对 $\begin{pmatrix}A\\ C\end{pmatrix}$ 作初等列变换可得 $\begin{pmatrix}E\\ CA^{-1}\end{pmatrix}$，但更常用的做法是两边转置：

$$
XA=C\iff A^{\mathrm{T}}X^{\mathrm{T}}=C^{\mathrm{T}},
$$

再对 $(A^{\mathrm{T}}\mid C^{\mathrm{T}})$ 作初等行变换化为 $(E\mid X^{\mathrm{T}})$，最后转置得到 $X$。

::: {.example title="例 7.5 分块对角矩阵的幂、行列式与转置"}
设

$$
A=\begin{pmatrix}
3&0&0&0&0\\
0&3&5&0&0\\
0&1&2&0&0\\
0&0&0&3&1\\
0&0&0&2&1
\end{pmatrix}
=\operatorname{diag}(A_1,A_2,A_3),
$$

其中 $A_1=(3)$，$A_2=\begin{pmatrix}3&5\\ 1&2\end{pmatrix}$，$A_3=\begin{pmatrix}3&1\\ 2&1\end{pmatrix}$。求 $A^2,|A|,|A^5|,A^{\mathrm{T}}$。

解：逐块计算：

$$
A_2^2=\begin{pmatrix}14&25\\ 5&9\end{pmatrix},\qquad
A_3^2=\begin{pmatrix}11&4\\ 8&3\end{pmatrix},
$$

所以

$$
A^2=\begin{pmatrix}
9&0&0&0&0\\
0&14&25&0&0\\
0&5&9&0&0\\
0&0&0&11&4\\
0&0&0&8&3
\end{pmatrix}.
$$

又 $|A|=|A_1||A_2||A_3|=3\cdot(6-5)\cdot(3-2)=3$，所以 $|A^5|=|A|^5=3^5=243$，且

$$
A^{\mathrm{T}}=\begin{pmatrix}
3&0&0&0&0\\
0&3&1&0&0\\
0&5&2&0&0\\
0&0&0&3&2\\
0&0&0&1&1
\end{pmatrix}.
$$
:::

::: {.example title="例 7.6 化为行最简形与等价标准形"}
设

$$
B=\begin{pmatrix}
2&-1&-1&1&2\\
1&1&-2&1&4\\
4&-6&2&-2&4\\
3&6&-9&7&9
\end{pmatrix},
$$

把 $B$ 化为行最简形，再用列变换化为等价标准形。

解：先作初等行变换，依次交换第 $1,2$ 行，用第 $1$ 行消去第 $1$ 列其余元素，再逐列消元，可得行阶梯形

$$
\begin{pmatrix}
1&1&-2&1&4\\
0&1&-1&1&0\\
0&0&0&1&-3\\
0&0&0&0&0
\end{pmatrix}.
$$

继续把主元化为 $1$ 并消去主元列其余元素，得到行最简形

$$
B\xrightarrow{r}\begin{pmatrix}
1&0&-1&0&4\\
0&1&-1&0&3\\
0&0&0&1&-3\\
0&0&0&0&0
\end{pmatrix}.
$$

主元位于第 $1,2,4$ 列，故 $R(B)=3$。再作列变换：把第 $3$ 列加上第 $1,2$ 列，把第 $5$ 列减去第 $1$ 列的 $4$ 倍、第 $2$ 列的 $3$ 倍并加上第 $4$ 列的 $3$ 倍，最后交换第 $3,4$ 列，得到等价标准形

$$
B\sim\begin{pmatrix}
1&0&0&0&0\\
0&1&0&0&0\\
0&0&1&0&0\\
0&0&0&0&0
\end{pmatrix}.
$$
:::

::: {.example title="例 7.7 初等矩阵与行、列变换的对应"}
设

$$
A=\begin{pmatrix}1&2&3\\ 4&5&6\\ 7&8&9\end{pmatrix}.
$$

左乘初等矩阵：

$$
\begin{pmatrix}0&0&1\\ 0&1&0\\ 1&0&0\end{pmatrix}A
=\begin{pmatrix}7&8&9\\ 4&5&6\\ 1&2&3\end{pmatrix}
\quad(r_1\leftrightarrow r_3),
$$

$$
\begin{pmatrix}1&0&0\\ 0&k&0\\ 0&0&1\end{pmatrix}A
=\begin{pmatrix}1&2&3\\ 4k&5k&6k\\ 7&8&9\end{pmatrix}
\quad(r_2\times k),
$$

$$
\begin{pmatrix}1&0&0\\ 0&1&0\\ k&0&1\end{pmatrix}A
=\begin{pmatrix}1&2&3\\ 4&6&6\\ 7+k&8+2k&9+3k\end{pmatrix}
\quad(r_3+kr_1).
$$

右乘初等矩阵：

$$
A\begin{pmatrix}0&0&1\\ 0&1&0\\ 1&0&0\end{pmatrix}
=\begin{pmatrix}3&2&1\\ 6&5&4\\ 9&8&7\end{pmatrix}
\quad(c_1\leftrightarrow c_3),
$$

$$
A\begin{pmatrix}1&0&0\\ 0&k&0\\ 0&0&1\end{pmatrix}
=\begin{pmatrix}1&2k&3\\ 4&5k&6\\ 7&8k&9\end{pmatrix}
\quad(c_2\times k),
$$

$$
A\begin{pmatrix}1&0&0\\ 0&1&0\\ k&0&1\end{pmatrix}
=\begin{pmatrix}3k+1&2&3\\ 6k+4&5&6\\ 9k+7&8&9\end{pmatrix}
\quad(c_1+kc_3).
$$

这六个等式完整展示了“左乘作行变换、右乘作列变换”的对应关系。
:::

## 易错提醒

::: {.caution title="易错提醒"}
- 对 $(A\mid E)$ 求逆时只能作初等行变换，不能混入列变换；若作列变换，右块不再对应 $A^{-1}$。
- 解 $AX=B$ 时 $X=A^{-1}B$，解 $XA=C$ 时 $X=CA^{-1}$，左右顺序由 $A$ 所在位置决定。
- 矩阵等价允许行、列变换同时使用；行等价只能用行变换，切勿在求逆过程中对行、列变换混用。
- $R(A)$ 等于行阶梯形的非零行数，而不是主元的数值；主元所在列的个数等于非零行数。
- 对 $(A\mid B)$ 作行变换时，右块同步变换；当左块公式化为 $E$ 时，右块为 $A^{-1}B$，不是 $B$。
:::

## 例题精讲

::: {.example title="例 7.1 分块对角矩阵的逆矩阵"}
设 $A=\begin{pmatrix}5&0&0\\ 0&3&1\\ 0&2&1\end{pmatrix}$，求 $A^{-1}$。

解：把 $A$ 分块为 $A=\begin{pmatrix}A_1&O\\ O&A_2\end{pmatrix}$，其中 $A_1=(5)$，$A_2=\begin{pmatrix}3&1\\ 2&1\end{pmatrix}$。由于

$$
A_1^{-1}=\left(\frac15\right),\qquad
A_2^{-1}=\frac{1}{3-2}\begin{pmatrix}1&-1\\ -2&3\end{pmatrix}=\begin{pmatrix}1&-1\\ -2&3\end{pmatrix},
$$

所以

$$
A^{-1}=\begin{pmatrix}A_1^{-1}&O\\ O&A_2^{-1}\end{pmatrix}
=\begin{pmatrix}\frac15&0&0\\ 0&1&-1\\ 0&-2&3\end{pmatrix}.
$$
:::

::: {.example title="例 7.2 用初等行变换求逆矩阵"}
设 $A=\begin{pmatrix}0&-2&1\\ 3&0&-2\\ -2&3&0\end{pmatrix}$，求 $A^{-1}$。

解：对 $(A\mid E)$ 作初等行变换：

$$
(A\mid E)=\left(\begin{array}{ccc|ccc}
0&-2&1&1&0&0\\
3&0&-2&0&1&0\\
-2&3&0&0&0&1
\end{array}\right)
\xrightarrow{r_1\leftrightarrow r_2}
\left(\begin{array}{ccc|ccc}
3&0&-2&0&1&0\\
0&-2&1&1&0&0\\
-2&3&0&0&0&1
\end{array}\right).
$$

继续消元（为减轻分数，先作 $r_3\times3$、$r_3+2r_1$，再作 $r_3\times2$、$r_3+9r_2$，最后回代并把主元化为 $1$）可得

$$
(A\mid E)\xrightarrow{r}\left(\begin{array}{ccc|ccc}
1&0&0&6&3&4\\
0&1&0&4&2&3\\
0&0&1&9&4&6
\end{array}\right).
$$

因此

$$
A^{-1}=\begin{pmatrix}6&3&4\\ 4&2&3\\ 9&4&6\end{pmatrix}.
$$

中间步骤可自行补全，核心是把左块化成 $E$，右块同步得到 $A^{-1}$。
:::

::: {.example title="例 7.3 用初等行变换解 AX=B"}
求矩阵 $X$，使 $AX=B$，其中

$$
A=\begin{pmatrix}1&2&3\\ 2&2&1\\ 3&4&3\end{pmatrix},\qquad
B=\begin{pmatrix}2&5\\ 3&1\\ 4&3\end{pmatrix}.
$$

解：对 $(A\mid B)$ 作初等行变换：

$$
(A\mid B)=\left(\begin{array}{ccc|cc}
1&2&3&2&5\\
2&2&1&3&1\\
3&4&3&4&3
\end{array}\right)
\xrightarrow[r_3-3r_1]{r_2-2r_1}
\left(\begin{array}{ccc|cc}
1&2&3&2&5\\
0&-2&-5&-1&-9\\
0&-2&-6&-2&-12
\end{array}\right).
$$

再作 $r_3-r_2$，$r_1+3r_3$，$r_2-5r_3$，$r_1+r_2$，并把第 $2,3$ 行分别除以 $-2,-1$，最终得到

$$
(E\mid A^{-1}B)=\left(\begin{array}{ccc|cc}
1&0&0&3&2\\
0&1&0&-2&-3\\
0&0&1&1&3
\end{array}\right).
$$

所以

$$
X=A^{-1}B=\begin{pmatrix}3&2\\ -2&-3\\ 1&3\end{pmatrix}.
$$

代回检验 $AX=B$ 成立。
:::

::: {.example title="例 7.4 解矩阵方程 XA=C"}
求矩阵 $X$，使

$$
X\begin{pmatrix}1&0&0\\ 1&1&0\\ 1&1&1\end{pmatrix}
=\begin{pmatrix}1&-2&1\\ 0&1&-1\end{pmatrix}.
$$

解：两边转置，记 $A=\begin{pmatrix}1&0&0\\ 1&1&0\\ 1&1&1\end{pmatrix}$，$C=\begin{pmatrix}1&-2&1\\ 0&1&-1\end{pmatrix}$，则 $A^{\mathrm{T}}X^{\mathrm{T}}=C^{\mathrm{T}}$。对 $(A^{\mathrm{T}}\mid C^{\mathrm{T}})$ 作初等行变换：

$$
\left(\begin{array}{ccc|cc}
1&1&1&1&0\\
0&1&1&-2&1\\
0&0&1&1&-1
\end{array}\right)
\xrightarrow{r}
\left(\begin{array}{ccc|cc}
1&0&0&3&-1\\
0&1&0&-3&2\\
0&0&1&1&-1
\end{array}\right).
$$

因此 $X^{\mathrm{T}}=\begin{pmatrix}3&-1\\ -3&2\\ 1&-1\end{pmatrix}$，转置得

$$
X=\begin{pmatrix}3&-3&1\\ -1&2&-1\end{pmatrix}.
$$
:::

## 本讲自测

1. 设 $A=\begin{pmatrix}2&0&0\\ 0&1&2\\ 0&3&4\end{pmatrix}$，求 $|A|$ 与 $A^{-1}$。
2. 对增广分块矩阵 $(A\mid B)$ 作初等行变换得到 $(E\mid X)$，则 $X$ 等于什么？
3. 写出初等矩阵 $E(2,3(4))$、$E(2(5))$、$E(1,3)$ 的逆矩阵。
4. 设 $A$ 为三阶方阵且 $R(A)=2$，写出 $A$ 的等价标准形。
5. 判断 $A=\begin{pmatrix}1&2&3\\ 2&4&6\\ 0&1&1\end{pmatrix}$ 是否可逆。
6. 要求解 $XA=C$（$A$ 可逆），应对哪个矩阵作初等行变换？

## 参考答案与提示

1. $A=\operatorname{diag}\left(2,\begin{pmatrix}1&2\\ 3&4\end{pmatrix}\right)$，$|A|=2\cdot(4-6)=-4$；$A^{-1}=\begin{pmatrix}\frac12&0&0\\ 0&-2&1\\ 0&\frac32&-\frac12\end{pmatrix}$。
2. $X=A^{-1}B$。
3. $E(2,3(4))^{-1}=E(2,3(-4))$；$E(2(5))^{-1}=E(2(\frac15))$；$E(1,3)^{-1}=E(1,3)$。
4. $\begin{pmatrix}E_2&O\\ O&O\end{pmatrix}_{3\times3}=\begin{pmatrix}1&0&0\\ 0&1&0\\ 0&0&0\end{pmatrix}$。
5. 第 $2$ 行是第 $1$ 行的 $2$ 倍，行变换后出现零行，$|A|=0$，不可逆。
6. 转置为 $A^{\mathrm{T}}X^{\mathrm{T}}=C^{\mathrm{T}}$，对 $(A^{\mathrm{T}}\mid C^{\mathrm{T}})$ 作初等行变换化为 $(E\mid X^{\mathrm{T}})$，再转置。
