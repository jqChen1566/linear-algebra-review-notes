# 矩阵初等变换

> 对应课件：lec7_c3-矩阵初等变换.pdf  
> 本讲核心：分块对角矩阵、初等变换与初等矩阵、等价标准形与秩、用初等行变换求逆和解矩阵方程。

## 核心知识

按列分块 $A=(\alpha_1,\ldots,\alpha_n)$ 时，$Ax=b$ 可写成 $\alpha_1x_1+\cdots+\alpha_nx_n=b$；按行分块可用于逐行表示方程组。分块对角矩阵 $A=\operatorname{diag}(A_1,\ldots,A_s)$ 满足 $|A|=\prod|A_i|$，$A^k=\operatorname{diag}(A_1^k,\ldots,A_s^k)$；$A$ 可逆当且仅当各 $A_i$ 可逆，且 $A^{-1}=\operatorname{diag}(A_1^{-1},\ldots,A_s^{-1})$。

矩阵初等行变换有三种：对换两行 $r_i\leftrightarrow r_j$；非零数乘某行 $r_i\times k$；某行加另一行的 $k$ 倍 $r_i+kr_j$。把“行”换为“列”得到初等列变换。三种变换都可逆，逆变换同类型。$A$ 经有限次行变换得到 $B$ 记作 $A\xrightarrow{r}B$，经有限次初等变换得到 $B$ 记作 $A\sim B$，等价满足反身性、对称性、传递性。

行阶梯形要求主元随行号右移、零行在下；行最简形还要求主元为 $1$ 且主元所在列其余元素为零。任意 $m\times n$ 矩阵可经初等变换化为等价标准形 $F=\begin{pmatrix}E_r&O\\ O&O\end{pmatrix}$，其中 $r$ 等于行阶梯形非零行个数，称为矩阵的秩 $R(A)$。矩阵等价的充要条件是秩相等。

单位矩阵经一次初等变换所得矩阵称为初等矩阵，分为 $E(i,j)$、$E(i(k))$、$E(i,j(k))$。左乘初等矩阵相当于作相应行变换，右乘相当于作相应列变换。初等矩阵都可逆且逆仍是同类型初等矩阵：

$$
E(i,j)^{-1}=E(i,j),\quad E(i(k))^{-1}=E(i(1/k)),\quad E(i,j(k))^{-1}=E(i,j(-k)).
$$

$A\xrightarrow{r}B\iff PA=B$（$P$ 可逆），$A\xrightarrow{c}B\iff AQ=B$（$Q$ 可逆），$A\sim B\iff PAQ=B$。$n$ 阶方阵 $A$ 可逆 $\iff A\sim E_n\iff R(A)=n\iff A$ 可表示成若干初等矩阵的乘积。

## 公式与判定

::: {.formula title="初等变换与逆矩阵"}
$$
A\xrightarrow{r}B\iff PA=B,\quad
A\xrightarrow{c}B\iff AQ=B,\quad
A\sim B\iff PAQ=B.
$$

方阵 $A$ 可逆 $\iff R(A)=n$。求逆与解矩阵方程：

$$
(A\mid E)\xrightarrow{r}(E\mid A^{-1}),\qquad
(A\mid B)\xrightarrow{r}(E\mid A^{-1}B).
$$

解 $XA=C$ 时两边转置为 $A^{\mathrm{T}}X^{\mathrm{T}}=C^{\mathrm{T}}$，对 $(A^{\mathrm{T}}\mid C^{\mathrm{T}})$ 作行变换化为 $(E\mid X^{\mathrm{T}})$，再转置。
:::

## 方法步骤

::: {.method title="用初等行变换求逆矩阵"}
1. 写出分块矩阵 $(A\mid E)$。
2. 只作初等行变换，把左块化为行最简形。
3. 若左块能化为 $E$，则 $A$ 可逆，右块即为 $A^{-1}$。
4. 若左块出现零行，则左块不能化为 $E$，$A$ 不可逆，停止求逆。
:::

## 典型例题

::: {.example title="例 7 分块对角矩阵的逆"}
设 $A=\begin{pmatrix}5&0&0\\ 0&3&1\\ 0&2&1\end{pmatrix}$，求 $A^{-1}$。

解：分块为 $A=\begin{pmatrix}A_1&O\\ O&A_2\end{pmatrix}$，其中 $A_1=(5)$，$A_2=\begin{pmatrix}3&1\\ 2&1\end{pmatrix}$。于是

$$
A_1^{-1}=\left(\frac15\right),\qquad
A_2^{-1}=\frac{1}{3-2}\begin{pmatrix}1&-1\\ -2&3\end{pmatrix}
=\begin{pmatrix}1&-1\\ -2&3\end{pmatrix},
$$

所以

$$
A^{-1}=\begin{pmatrix}\frac15&0&0\\ 0&1&-1\\ 0&-2&3\end{pmatrix}.
$$
:::

## 易错提醒

::: {.caution title="易错提醒"}
- 对 $(A\mid E)$ 求逆只能用初等行变换，混入列变换会使右块不再是 $A^{-1}$。
- 解 $AX=B$ 时 $X=A^{-1}B$；解 $XA=C$ 时 $X=CA^{-1}$，左右顺序不要混。
- 矩阵等价允许行、列变换同时使用；行等价只用行变换，列等价只用列变换。
- 分块对角矩阵的逆仍是逐块求逆，但非对角块必须为零矩阵。
- 初等矩阵左乘对应行变换、右乘对应列变换；$A\sim E$ 等价于 $A$ 可逆。
:::
