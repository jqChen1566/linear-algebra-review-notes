# 向量组的线性组合及线性相关性

> 对应课件：lec9_c4-向量组的线性组合及线性相关性.pdf  
> 本讲主线：把线性方程组写成向量组形式，建立向量的线性组合、线性表示与向量组等价的概念，进而定义线性相关与线性无关，掌握秩判别法、行列式判别法与四条基本性质。

## 学习目标

- 理解线性组合、线性表示与向量组等价的概念，能把“$b$ 能否由向量组表示”转化为线性方程组是否有解。
- 掌握向量组 $B$ 由向量组 $A$ 线性表示及两组等价的秩判别条件。
- 掌握线性相关与线性无关的定义，能用秩或行列式判断具体向量组的线性相关性。
- 熟记线性相关性的四条基本结论，并能用于证明抽象向量组的相关性。

## 知识地图

向量的线性组合 → 线性表示与 $Ax=b$ 有解 → 向量组的等价 → 线性相关与线性无关的定义 → 秩判别法与行列式判别法 → 部分与整体、延伸与缩短、维数与个数、唯一表示四条性质。本讲把第 8 讲的秩判定转化为向量语言，是第 10 讲最大无关组与第 11 讲解空间的直接基础。

## 一、向量组的线性组合与等价

向量可以像矩阵一样进行线性运算：$\alpha+\beta$ 与 $k\alpha$ 均按分量进行。把 $n$ 维列向量 $\alpha,\beta$ 都看作 $n\times1$ 矩阵，还可以得到两种乘积：$\alpha\beta^{\mathrm{T}}$ 是 $n\times n$ 矩阵，其第 $(i,j)$ 元为 $a_ib_j$；$\alpha^{\mathrm{T}}\beta$ 是一个数，等于 $\sum_{i=1}^na_ib_i$。第 12 讲将把 $\alpha^{\mathrm{T}}\beta$ 正式定义为内积，这里先区分“矩阵乘积”与“数”两种结果。

$n$ 维单位坐标向量 $e_1=(1,0,\ldots,0)^{\mathrm{T}},\ldots,e_n=(0,\ldots,0,1)^{\mathrm{T}}$ 是一组基本向量，任意 $n$ 维向量 $\beta=(b_1,\ldots,b_n)^{\mathrm{T}}$ 都能唯一表示为 $\beta=b_1e_1+\cdots+b_ne_n$，表示系数就是 $\beta$ 的各分量。这一观察是后面标准正交基与坐标概念的雏形。

### 1. 线性组合与线性表示

设向量组 $A:\alpha_1,\alpha_2,\ldots,\alpha_m$。对任意一组实数 $k_1,k_2,\ldots,k_m$，表达式

$$
k_1\alpha_1+k_2\alpha_2+\cdots+k_m\alpha_m
$$

称为向量组 $A$ 的一个线性组合，$k_1,\ldots,k_m$ 称为组合系数。若存在实数 $\lambda_1,\ldots,\lambda_m$ 使

$$
\beta=\lambda_1\alpha_1+\lambda_2\alpha_2+\cdots+\lambda_m\alpha_m,
$$

则称向量 $\beta$ 能由向量组 $A$ 线性表示（线性表出）。

把 $\alpha_1,\ldots,\alpha_m$ 按列组成矩阵 $A=(\alpha_1,\ldots,\alpha_m)$，则

$$
\beta\text{ 能由 }\alpha_1,\ldots,\alpha_m\text{ 线性表示}
\iff Ax=\beta\text{ 有解}
\iff R(A)=R(A,\beta).
$$

表示的系数就是方程组 $Ax=\beta$ 的解；表示不唯一时，解中含自由未知量。

### 2. 向量组之间的线性表示与等价

设向量组 $A:\alpha_1,\ldots,\alpha_m$ 与 $B:\beta_1,\ldots,\beta_l$。若 $B$ 中每个向量都能由 $A$ 线性表示，称 $B$ 能由 $A$ 线性表示。将 $\beta_1,\ldots,\beta_l$ 按列组成矩阵 $B$，则

$$
B\text{ 能由 }A\text{ 线性表示}
\iff AX=B\text{ 有解}
\iff R(A,B)=R(A).
$$

若 $A$ 与 $B$ 能互相线性表示，称向量组 $A$ 与 $B$ 等价。等价的充要条件是

$$
R(A)=R(B)=R(A,B).
$$

::: {.keypoints title="核心要点"}
- 判断“$b$ 能否由 $\alpha_1,\ldots,\alpha_m$ 线性表示”时，必须把向量按列排成矩阵 $A=(\alpha_1,\ldots,\alpha_m)$，再对 $(A\mid b)$ 作初等行变换。
- 表示系数唯一 $\iff R(A)=R(A,b)=m$；表示系数不唯一 $\iff R(A)=R(A,b)<m$。
- 向量组 $B$ 由 $A$ 线性表示 $\iff R(A,B)=R(A)$；两组等价 $\iff R(A)=R(B)=R(A,B)$。
- “等价”是向量组之间的关系，不是单个向量之间的关系；两组等价意味着它们能互相线性表示。
:::

## 二、线性相关与线性无关

### 1. 定义

给定向量组 $A:\alpha_1,\alpha_2,\ldots,\alpha_m$，若存在不全为零的实数 $k_1,k_2,\ldots,k_m$ 使

$$
k_1\alpha_1+k_2\alpha_2+\cdots+k_m\alpha_m=0,
$$

则称向量组 $A$ 线性相关；若仅当 $k_1=k_2=\cdots=k_m=0$ 时等式才成立，则称 $A$ 线性无关。

线性相关等价于：向量组中至少有一个向量能由其余向量线性表示。注意是“至少有一个”，并非“每一个都能由其余向量表示”。线性无关则不能由其中一部分表示整体，任何向量都不能由其余向量线性表示。

几何上，两个向量线性相关表示它们共线；三个向量线性相关表示它们共面。含零向量的向量组一定线性相关；单独一个零向量线性相关，单独一个非零向量线性无关。

### 2. 秩判别法与行列式判别法

把 $\alpha_1,\ldots,\alpha_m$ 按列组成矩阵 $A=(\alpha_1,\ldots,\alpha_m)$，则

$$
k_1\alpha_1+\cdots+k_m\alpha_m=0\iff A\begin{pmatrix}k_1\\ \vdots\\ k_m\end{pmatrix}=0.
$$

因此

$$
\alpha_1,\ldots,\alpha_m\text{ 线性相关}\iff R(A)<m\iff Ax=0\text{ 有非零解},
$$
$$
\alpha_1,\ldots,\alpha_m\text{ 线性无关}\iff R(A)=m\iff Ax=0\text{ 只有零解}.
$$

当 $m=n$ 且向量个数等于维数时，$A$ 是 $n$ 阶方阵，还可直接用行列式：$|A|=0$ 时线性相关，$|A|\neq0$ 时线性无关。当向量个数与维数不相等时，不能套用行列式判别，只能看秩。

::: {.method title="判断向量组线性相关性的步骤"}
1. 检查向量个数与维数；若向量个数大于维数，直接判定线性相关。
2. 把向量按列排成矩阵 $A=(\alpha_1,\ldots,\alpha_m)$，只作初等行变换求秩（不要混入列变换，以免改变列向量组的对应关系）。
3. 若 $R(A)<m$，线性相关；若 $R(A)=m$，线性无关。
4. 若 $A$ 为方阵，也可直接计算 $|A|$；$|A|=0$ 相关，$|A|\neq0$ 无关。
5. 抽象向量组用定义设 $k_1\alpha_1+\cdots+k_m\alpha_m=0$，整理后利用已知向量组的无关性得到系数方程组，再由系数矩阵的行列式或秩判断是否只有零解。
:::

### 3. 线性相关性的四条基本结论

::: {.formula title="线性相关性的基本性质"}
1. 部分相关则整体相关；整体无关则部分无关。即若 $\alpha_1,\ldots,\alpha_m$ 线性相关，则添加任意向量 $\alpha_{m+1}$ 后 $\alpha_1,\ldots,\alpha_m,\alpha_{m+1}$ 仍线性相关；若添加后线性无关，则原向量组也线性无关。
2. 原向量组线性无关，则每个向量添加分量后所得的延伸组仍线性无关；原向量组线性相关，则每个向量去掉分量后所得的缩短组仍线性相关。
3. $m$ 个 $n$ 维向量，当 $m>n$ 时一定线性相关；特别地，$n+1$ 个 $n$ 维向量一定线性相关。
4. 若 $\alpha_1,\ldots,\alpha_m$ 线性无关，而 $\alpha_1,\ldots,\alpha_m,\beta$ 线性相关，则 $\beta$ 能由 $\alpha_1,\ldots,\alpha_m$ 线性表示，且表示式唯一。
:::

性质 1 的证明只需在相关组合中令新向量系数为 $0$。性质 2 的证明利用方程组：延伸组对应的齐次方程组比原方程组多若干方程，原方程组只有零解，则添加方程后仍只有零解；缩短组反之。性质 3 利用 $R(A)\le n<m$。性质 4 设 $k_1\alpha_1+\cdots+k_m\alpha_m+l\beta=0$，若 $l=0$ 则与 $\alpha_1,\ldots,\alpha_m$ 无关矛盾，故 $l\neq0$，可解出 $\beta$；唯一性由 $\alpha_1,\ldots,\alpha_m$ 无关得到。

## 例题精讲

::: {.example title="例 9.1 判断向量能否由向量组线性表示"}
设

$$
\alpha_1=\begin{pmatrix}1\\ 1\\ 2\\ 2\end{pmatrix},\quad
\alpha_2=\begin{pmatrix}1\\ 2\\ 1\\ 3\end{pmatrix},\quad
\alpha_3=\begin{pmatrix}1\\ -1\\ 4\\ 0\end{pmatrix},\quad
\beta=\begin{pmatrix}1\\ 0\\ 3\\ 1\end{pmatrix}.
$$

证明 $\beta$ 能由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示，并求出表示式。

解：记 $A=(\alpha_1,\alpha_2,\alpha_3)$，对增广矩阵 $(A\mid\beta)$ 作初等行变换：

$$
(A\mid\beta)=\left(\begin{array}{ccc|c}
1&1&1&1\\
1&2&-1&0\\
2&1&4&3\\
2&3&0&1
\end{array}\right)
\xrightarrow{r}
\left(\begin{array}{ccc|c}
1&0&3&2\\
0&1&-2&-1\\
0&0&0&0\\
0&0&0&0
\end{array}\right).
$$

$R(A)=R(A,\beta)=2<3$，方程组有无穷多解，故 $\beta$ 能由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示。行最简形给出

$$
\begin{cases}
x_1=2-3x_3,\\
x_2=-1+2x_3,
\end{cases}
$$

令 $x_3=c$，得通解 $(x_1,x_2,x_3)^{\mathrm{T}}=(2-3c,\,-1+2c,\,c)^{\mathrm{T}}$，于是

$$
\beta=(2-3c)\alpha_1+(-1+2c)\alpha_2+c\alpha_3,\qquad c\in\mathbb{R}.
$$

例如取 $c=0$ 得 $\beta=2\alpha_1-\alpha_2$。
:::

::: {.example title="例 9.2 判断两个向量组是否等价"}
设

$$
\alpha_1=(1,-1,1,-1)^{\mathrm{T}},\quad \alpha_2=(3,1,1,3)^{\mathrm{T}},
$$
$$
\beta_1=(2,0,1,1)^{\mathrm{T}},\quad \beta_2=(1,1,0,2)^{\mathrm{T}},\quad \beta_3=(3,-1,2,0)^{\mathrm{T}}.
$$

证明向量组 $A:\alpha_1,\alpha_2$ 与向量组 $B:\beta_1,\beta_2,\beta_3$ 等价。

证明：记 $A=(\alpha_1,\alpha_2)$，$B=(\beta_1,\beta_2,\beta_3)$。对 $(A\mid B)$ 作初等行变换：

$$
(A\mid B)=\left(\begin{array}{cc|ccc}
1&3&2&1&3\\
-1&1&0&1&-1\\
1&1&1&0&2\\
-1&3&1&2&0
\end{array}\right)
\xrightarrow{r}
\left(\begin{array}{cc|ccc}
1&3&2&1&3\\
0&2&1&1&1\\
0&0&0&0&0\\
0&0&0&0&0
\end{array}\right).
$$

因此 $R(A)=R(A,B)=2$。又 $B$ 中有二阶子式 $\begin{vmatrix}2&1\\ 0&1\end{vmatrix}=2\neq0$，所以 $R(B)\ge2$；结合 $R(B)\le R(A,B)=2$ 得 $R(B)=2$。于是 $R(A)=R(B)=R(A,B)=2$，两组等价。
:::

::: {.example title="例 9.3 判断具体向量组的线性相关性"}
讨论向量组

$$
\alpha_1=\begin{pmatrix}1\\ 1\\ 1\end{pmatrix},\quad
\alpha_2=\begin{pmatrix}0\\ 2\\ 5\end{pmatrix},\quad
\alpha_3=\begin{pmatrix}2\\ 4\\ 7\end{pmatrix}
$$

以及部分组 $\alpha_1,\alpha_2$ 的线性相关性。

解：按列组成矩阵并作行变换：

$$
A=(\alpha_1,\alpha_2,\alpha_3)=\begin{pmatrix}1&0&2\\ 1&2&4\\ 1&5&7\end{pmatrix}
\xrightarrow{r}\begin{pmatrix}1&0&2\\ 0&2&2\\ 0&5&5\end{pmatrix}
\xrightarrow{r}\begin{pmatrix}1&0&2\\ 0&1&1\\ 0&0&0\end{pmatrix}.
$$

$R(\alpha_1,\alpha_2,\alpha_3)=2<3$，故 $\alpha_1,\alpha_2,\alpha_3$ 线性相关；而 $R(\alpha_1,\alpha_2)=2$，向量个数为 $2$，故 $\alpha_1,\alpha_2$ 线性无关。事实上 $\alpha_3=2\alpha_1+\alpha_2$。
:::

::: {.example title="例 9.4 用两种方法证明抽象向量组线性无关"}
已知向量组 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，且

$$
\beta_1=\alpha_1+\alpha_2,\qquad \beta_2=\alpha_2+\alpha_3,\qquad \beta_3=\alpha_3+\alpha_1.
$$

证明 $\beta_1,\beta_2,\beta_3$ 线性无关。

证明一（定义法）：设 $k_1\beta_1+k_2\beta_2+k_3\beta_3=0$，整理得

$$
(k_1+k_3)\alpha_1+(k_1+k_2)\alpha_2+(k_2+k_3)\alpha_3=0.
$$

由 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，令系数为零：

$$
\begin{cases}
k_1+k_3=0,\\
k_1+k_2=0,\\
k_2+k_3=0.
\end{cases}
$$

其系数矩阵 $K=\begin{pmatrix}1&0&1\\ 1&1&0\\ 0&1&1\end{pmatrix}$，$|K|=2\neq0$，所以方程组只有零解 $k_1=k_2=k_3=0$，$\beta_1,\beta_2,\beta_3$ 线性无关。

证明二（矩阵法）：记 $B=(\beta_1,\beta_2,\beta_3)=(\alpha_1,\alpha_2,\alpha_3)K$。若 $Bx=0$，则 $A(Kx)=0$；由 $A$ 的列线性无关得 $Kx=0$，再由 $|K|\neq0$ 得 $x=0$，故 $B$ 的列线性无关。
:::

::: {.example title="例 9.5 判断两个向量能否由同一向量组表示（课件练习）"}
设 $\alpha_1=(1,2,-1,5)^{\mathrm{T}}$，$\alpha_2=(2,-1,1,1)^{\mathrm{T}}$，$\beta_1=(4,3,-1,11)^{\mathrm{T}}$，$\beta_2=(4,3,0,11)^{\mathrm{T}}$。判断 $\beta_1,\beta_2$ 是否各为 $\alpha_1,\alpha_2$ 的线性组合，若是，写出表示式。

解：记 $A=(\alpha_1,\alpha_2)$，对 $(A\mid\beta_1\mid\beta_2)$ 作初等行变换：

$$
\left(\begin{array}{cc|cc}
1&2&4&4\\
2&-1&3&3\\
-1&1&-1&0\\
5&1&11&11
\end{array}\right)
\xrightarrow{r}
\left(\begin{array}{cc|cc}
1&0&2&2\\
0&1&1&1\\
0&0&0&1\\
0&0&0&0
\end{array}\right).
$$

对 $\beta_1$ 对应的列，$R(A)=R(A,\beta_1)=2$，表示系数唯一，由前两列得 $\beta_1=2\alpha_1+\alpha_2$。对 $\beta_2$，增广矩阵 $R(A,\beta_2)=3>R(A)$，故 $\beta_2$ 不能由 $\alpha_1,\alpha_2$ 线性表示。
:::

::: {.example title="例 9.6 $n$ 维单位坐标向量组线性无关"}
证明 $n$ 维单位坐标向量组 $e_1,e_2,\ldots,e_n$ 线性无关，并说明它是 $\mathbb{R}^n$ 的一个最大无关组。

解：把 $e_1,\ldots,e_n$ 按列组成矩阵 $E$，它是 $n$ 阶单位矩阵，$|E|=1\neq0$，所以 $R(E)=n$，向量组线性无关。任意 $\alpha=(a_1,\ldots,a_n)^{\mathrm{T}}$ 都可写成 $\alpha=a_1e_1+\cdots+a_ne_n$，故再添任何向量都线性相关，$e_1,\ldots,e_n$ 是 $\mathbb{R}^n$ 的最大无关组，$\mathbb{R}^n$ 的秩为 $n$。
:::

::: {.example title="例 9.7 由部分组的相关性推出整体不能表示"}
设向量组 $\alpha_1,\alpha_2,\alpha_3$ 线性相关，$\alpha_2,\alpha_3,\alpha_4$ 线性无关。证明：(1) $\alpha_1$ 能由 $\alpha_2,\alpha_3$ 线性表示；(2) $\alpha_4$ 不能由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示。

证明：(1) 由 $\alpha_2,\alpha_3,\alpha_4$ 线性无关，其部分组 $\alpha_2,\alpha_3$ 也线性无关。而 $\alpha_1,\alpha_2,\alpha_3$ 线性相关，由“无关组添加一个向量后相关，则该向量可由无关组唯一表示”得 $\alpha_1$ 能由 $\alpha_2,\alpha_3$ 线性表示。

(2) 用反证法。假设 $\alpha_4$ 能由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示，而由 (1) 知 $\alpha_1$ 能由 $\alpha_2,\alpha_3$ 线性表示，代入后 $\alpha_4$ 也能由 $\alpha_2,\alpha_3$ 线性表示，于是 $\alpha_2,\alpha_3,\alpha_4$ 线性相关，与已知矛盾。因此 $\alpha_4$ 不能由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示。
:::

## 易错提醒

::: {.caution title="易错提醒"}
- 把向量排成矩阵时必须按列排列，且判断线性相关性时只作初等行变换；初等列变换会改变列向量组的对应关系与相关性判断的列对应。
- 线性相关只要求存在一组不全为零的系数，不要求每个系数都非零，也不要求每个向量都能由其余向量表示。
- 行列式判别只适用于向量个数等于维数的方阵情形；$m\neq n$ 时不能计算行列式。
- 向量组等价要求 $R(A)=R(B)=R(A,B)$，两个条件缺一不可；仅 $R(A)=R(B)$ 不能推出等价。
- 性质“部分相关则整体相关”不能反向使用：整体相关未必部分相关；同理“整体无关则部分无关”不能反向使用，部分无关未必整体无关。
:::

## 本讲自测

1. 判断向量组 $\alpha_1=(1,1,1)^{\mathrm{T}},\alpha_2=(1,2,3)^{\mathrm{T}},\alpha_3=(1,3,6)^{\mathrm{T}}$ 的线性相关性。
2. 设 $\alpha_1=(1,0,0)^{\mathrm{T}}$，$\alpha_2=(0,1,0)^{\mathrm{T}}$，$\alpha_3=(0,0,1)^{\mathrm{T}}$，求 $\beta=(1,2,3)^{\mathrm{T}}$ 由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示的表示式。
3. 若 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，判断 $\alpha_1+\alpha_2,\alpha_2+\alpha_3,\alpha_1+\alpha_3$ 是否线性无关。
4. 判断对错：$n+1$ 个 $n$ 维向量一定线性相关；若向量组线性相关，则其中每个向量都能由其余向量线性表示。
5. 设 $\alpha_1,\alpha_2$ 线性无关，而 $\alpha_1,\alpha_2,\beta$ 线性相关，则 $\beta$ 能否由 $\alpha_1,\alpha_2$ 线性表示？表示式是否唯一？
6. 向量组 $B$ 能由向量组 $A$ 线性表示的秩充要条件是什么？

## 参考答案与提示

1. 矩阵 $\begin{pmatrix}1&1&1\\ 1&2&3\\ 1&3&6\end{pmatrix}$ 的行列式为 $1\cdot(2\cdot6-3\cdot3)-1\cdot(1\cdot6-3\cdot1)+1\cdot(1\cdot3-2\cdot1)=3-3+1=1\neq0$，故线性无关。
2. $\beta=1\alpha_1+2\alpha_2+3\alpha_3$，表示式唯一。
3. 线性无关。由定义设 $k_1(\alpha_1+\alpha_2)+k_2(\alpha_2+\alpha_3)+k_3(\alpha_1+\alpha_3)=0$，整理得 $(k_1+k_3)\alpha_1+(k_1+k_2)\alpha_2+(k_2+k_3)\alpha_3=0$，系数行列式为 $2\neq0$，仅零解。
4. 第一句正确，因为 $R(A)\le n<n+1$；第二句错误，线性相关只保证至少有一个向量能由其余向量表示。
5. 能表示且表示式唯一，这是线性相关性性质 4。
6. $R(A,B)=R(A)$。
