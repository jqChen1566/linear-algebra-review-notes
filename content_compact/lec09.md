# 向量组的线性组合及线性相关性

> 对应课件：lec9_c4-向量组的线性组合及线性相关性.pdf  
> 本讲核心：线性组合与线性表示、向量组等价、线性相关与线性无关、秩判别法与行列式判别法、相关性的四条性质。

## 核心知识

设向量组 $A:\alpha_1,\ldots,\alpha_m$，表达式 $k_1\alpha_1+\cdots+k_m\alpha_m$ 称为线性组合。若存在 $\lambda_1,\ldots,\lambda_m$ 使 $\beta=\lambda_1\alpha_1+\cdots+\lambda_m\alpha_m$，称 $\beta$ 能由 $A$ 线性表示。按列组成 $A=(\alpha_1,\ldots,\alpha_m)$，则

$$
\beta\text{ 能由 }A\text{ 表示}\iff Ax=\beta\text{ 有解}\iff R(A)=R(A,\beta).
$$

若 $B$ 中每个向量都能由 $A$ 线性表示，称 $B$ 能由 $A$ 线性表示，等价于 $R(A,B)=R(A)$。若 $A,B$ 能互相线性表示，称两组等价，等价条件是 $R(A)=R(B)=R(A,B)$。

若存在不全为零的数 $k_1,\ldots,k_m$ 使 $k_1\alpha_1+\cdots+k_m\alpha_m=0$，称向量组线性相关；若仅当 $k_i$ 全为零时等式成立，称线性无关。线性相关等价于至少有一个向量能由其余向量线性表示；含零向量的向量组一定线性相关；两个向量相关表示共线，三个向量相关表示共面。

按列组成矩阵 $A$，线性相关 $\iff R(A)<m\iff Ax=0$ 有非零解；线性无关 $\iff R(A)=m\iff Ax=0$ 只有零解。当向量个数等于维数时，也可用方阵行列式：$|A|=0$ 相关，$|A|\neq0$ 无关。

线性相关性的四条性质：部分相关则整体相关，整体无关则部分无关；原组无关则添加分量后的延伸组无关，原组相关则去掉分量的缩短组相关；$m$ 个 $n$ 维向量当 $m>n$ 时一定线性相关；若 $\alpha_1,\ldots,\alpha_m$ 无关而添入 $\beta$ 后相关，则 $\beta$ 能由 $\alpha_1,\ldots,\alpha_m$ 唯一表示。

## 公式与判定

::: {.formula title="线性表示、等价与相关性判别"}
$$
\beta\text{ 由 }A\text{ 表示}\iff R(A)=R(A,\beta),\qquad
B\text{ 由 }A\text{ 表示}\iff R(A,B)=R(A),
$$
$$
A,B\text{ 等价}\iff R(A)=R(B)=R(A,B).
$$

$\alpha_1,\ldots,\alpha_m$ 线性相关 $\iff R(\alpha_1,\ldots,\alpha_m)<m$；线性无关 $\iff R(\alpha_1,\ldots,\alpha_m)=m$。方阵情形可用 $|A|=0$ 或 $|A|\neq0$ 判别。
:::

## 方法步骤

::: {.method title="判断向量组的线性相关性"}
1. 若向量个数大于维数，直接判定线性相关。
2. 把向量按列排成矩阵，只作初等行变换求秩。
3. 比较秩与向量个数：秩小于个数则相关，等于个数则无关。
4. 方阵可直接计算行列式；抽象向量组用定义设线性组合为零，整理后利用已知无关性得到系数方程组。
:::

## 典型例题

::: {.example title="例 9 证明抽象向量组线性无关"}
已知 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，且 $\beta_1=\alpha_1+\alpha_2$，$\beta_2=\alpha_2+\alpha_3$，$\beta_3=\alpha_3+\alpha_1$。证明 $\beta_1,\beta_2,\beta_3$ 线性无关。

证明：设 $k_1\beta_1+k_2\beta_2+k_3\beta_3=0$，整理得

$$
(k_1+k_3)\alpha_1+(k_1+k_2)\alpha_2+(k_2+k_3)\alpha_3=0.
$$

由 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，系数全为零：

$$
\begin{cases}k_1+k_3=0,\\ k_1+k_2=0,\\ k_2+k_3=0.\end{cases}
$$

系数行列式 $\begin{vmatrix}1&0&1\\ 1&1&0\\ 0&1&1\end{vmatrix}=2\neq0$，仅有零解 $k_1=k_2=k_3=0$，所以 $\beta_1,\beta_2,\beta_3$ 线性无关。
:::

## 易错提醒

::: {.caution title="易错提醒"}
- 把向量排成矩阵时按列排列；判断相关性时只作初等行变换，列变换会改变列向量对应关系。
- 线性相关只保证至少有一个向量能由其余向量表示，不保证每个向量都能。
- 行列式判别只适用于向量个数等于维数的方阵情形。
- 两组秩相等不能推出两组等价，必须同时满足 $R(A)=R(B)=R(A,B)$。
- “部分相关则整体相关”不能反推“整体相关则部分相关”。
:::
