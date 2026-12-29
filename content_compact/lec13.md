# 相似矩阵与矩阵对角化

> 对应课件：lec13_c5-相似矩阵与矩阵对角化.pdf  
> 本讲核心：特征值性质、相似矩阵与合同、矩阵可对角化条件、实对称矩阵正交对角化及计算矩阵幂。

## 核心知识

设 $n$ 阶方阵 $A$ 的特征值为 $\lambda_1,\ldots,\lambda_n$（计重数），则 $\sum\lambda_i=\operatorname{tr}(A)$，$\prod\lambda_i=|A|$。若 $Ap=\lambda p\ (p\neq0)$，则 $A^kp=\lambda^kp$，$\varphi(A)p=\varphi(\lambda)p$；$A$ 可逆时 $A^{-1}p=\frac1\lambda p$，且 $A^{*}=|A|A^{-1}$ 对应特征值为 $|A|/\lambda$。属于互不相同特征值的特征向量线性无关；属于两个不同特征值的特征向量之和一般不再是特征向量。

若存在可逆矩阵 $P$ 使 $P^{-1}AP=B$，称 $A$ 与 $B$ 相似，$P^{-1}AP$ 为相似变换；若存在可逆矩阵 $C$ 使 $C^{\mathrm{T}}AC=B$，称 $A$ 与 $B$ 合同；若存在可逆矩阵 $P,Q$ 使 $PAQ=B$，称 $A$ 与 $B$ 等价（相抵）。相似、合同都是等价关系的特殊情形，相似或合同必定等价，等价不一定相似或合同。相似关系满足反身性、对称性、传递性；相似矩阵有相同的特征多项式，从而有相同的特征值、迹与行列式。

若存在可逆矩阵 $P$ 使 $P^{-1}AP=\Lambda$ 为对角矩阵，称 $A$ 可对角化。$n$ 阶方阵 $A$ 可对角化的充要条件是 $A$ 有 $n$ 个线性无关的特征向量。若 $A$ 有 $n$ 个互不相同的特征值，则 $A$ 一定可对角化；该条件充分非必要。对 $k$ 重特征值 $\lambda$，对应有 $k$ 个线性无关特征向量当且仅当 $R(A-\lambda E)=n-k$。对角化时令 $P=(p_1,\ldots,p_n)$，其中 $p_i$ 是 $\lambda_i$ 的特征向量，则 $P^{-1}AP=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$，对角元次序必须与 $P$ 的列次序一致。若 $A=P\Lambda P^{-1}$，则 $A^m=P\Lambda^mP^{-1}$。

实对称矩阵 $A^{\mathrm{T}}=A$ 的特征值都是实数；属于不同特征值的特征向量相互正交。对 $n$ 阶实对称矩阵，必存在正交矩阵 $P$ 使

$$
P^{-1}AP=P^{\mathrm{T}}AP=\Lambda,
$$

其中 $\Lambda$ 的对角元为 $A$ 的全部特征值。若 $\lambda$ 是 $k$ 重特征根，则 $R(A-\lambda E)=n-k$，对应恰有 $k$ 个线性无关特征向量。

## 公式与判定

::: {.formula title="相似、对角化与实对称矩阵"}
$$
\sum_{i=1}^n\lambda_i=\operatorname{tr}(A),\quad
\prod_{i=1}^n\lambda_i=|A|,\quad
A^mp=\lambda^mp,\quad
\varphi(A)p=\varphi(\lambda)p.
$$

$$
A\text{ 可对角化}\iff A\text{ 有 }n\text{ 个线性无关特征向量}
\iff\forall\lambda_i\text{（}k_i\text{ 重）},\ R(A-\lambda_iE)=n-k_i.
$$

实对称矩阵：存在正交矩阵 $P$ 使 $P^{-1}AP=P^{\mathrm{T}}AP=\Lambda$。若 $A=P\Lambda P^{-1}$，则 $A^m=P\Lambda^mP^{-1}$。
:::

## 方法步骤

::: {.method title="矩阵对角化与实对称矩阵正交对角化"}
1. 求 $|A-\lambda E|=0$ 的全部根 $\lambda_i$ 及各自重数 $k_i$。
2. 对每个 $\lambda_i$ 解 $(A-\lambda_iE)x=0$，求基础解系。
3. 统计线性无关特征向量总数：等于 $n$ 则可对角化；小于 $n$ 则不可对角化。重根情形可用 $R(A-\lambda_iE)=n-k_i$ 判断。
4. 普通对角化：把特征向量按列排成 $P$，使 $P^{-1}AP=\Lambda$，对角元与列一一对应。
5. 实对称矩阵正交对角化：不同特征值的特征向量已正交；对同一重特征值内部的向量作施密特正交化，再把全部向量单位化，按列排成正交矩阵 $P$，得 $P^{\mathrm{T}}AP=\Lambda$。
:::

## 典型例题

::: {.example title="例 13 实对称矩阵对角化并求 $A^n$"}
设 $A=\begin{pmatrix}2&-1\\ -1&2\end{pmatrix}$，求正交矩阵 $P$ 使 $P^{\mathrm{T}}AP=\Lambda$，并求 $A^n$。

解：$A$ 为实对称矩阵，可正交对角化。特征多项式

$$
|A-\lambda E|=\begin{vmatrix}2-\lambda&-1\\ -1&2-\lambda\end{vmatrix}
=(2-\lambda)^2-1=(\lambda-1)(\lambda-3),
$$

特征值为 $\lambda_1=1,\lambda_2=3$。当 $\lambda_1=1$ 时，$A-E=\begin{pmatrix}1&-1\\ -1&1\end{pmatrix}$，取特征向量 $q_1=(1,1)^{\mathrm{T}}$；当 $\lambda_2=3$ 时，$A-3E=\begin{pmatrix}-1&-1\\ -1&-1\end{pmatrix}$，取 $q_2=(-1,1)^{\mathrm{T}}$。$q_1,q_2$ 已正交，单位化得

$$
p_1=\frac1{\sqrt2}\begin{pmatrix}1\\ 1\end{pmatrix},\qquad
p_2=\frac1{\sqrt2}\begin{pmatrix}-1\\ 1\end{pmatrix}.
$$

令 $P=(p_1,p_2)=\frac1{\sqrt2}\begin{pmatrix}1&-1\\ 1&1\end{pmatrix}$，则 $P$ 为正交矩阵，且

$$
P^{\mathrm{T}}AP=\begin{pmatrix}1&0\\ 0&3\end{pmatrix}=\Lambda.
$$

于是 $A=P\Lambda P^{\mathrm{T}}$（因 $P^{-1}=P^{\mathrm{T}}$），所以

$$
A^n=P\Lambda^nP^{\mathrm{T}}
=\frac12\begin{pmatrix}1+3^n&1-3^n\\ 1-3^n&1+3^n\end{pmatrix}.
$$
:::

## 易错提醒

::: {.caution title="易错提醒"}
- 特征值之和等于迹、之积等于行列式；矩阵多项式 $\varphi(A)$ 的特征值是 $\varphi(\lambda)$。
- 不同特征值的特征向量线性无关；同一特征值下需要求基础解系，不能把重根直接当成有多个线性无关特征向量。
- $n$ 个互异特征值是可对角化的充分条件，不是必要条件；有重根时用 $R(A-\lambda E)=n-k$ 判断。
- 实对称矩阵属于不同特征值的特征向量自动正交；属于同一重特征值的特征向量内部还要正交化。
- 只有要求正交对角化时才必须单位化；普通相似对角化只需特征向量线性无关。
- $P^{-1}AP=\Lambda$ 中列向量与对角元次序一致；由 $A=P\Lambda P^{-1}$ 得 $A^n=P\Lambda^nP^{-1}$。
:::
