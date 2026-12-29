# 相似矩阵与矩阵对角化

> 对应课件：lec13_c5-相似矩阵与矩阵对角化.pdf  
> 本讲主线：补充特征值与特征向量的性质，建立相似矩阵与矩阵可对角化的判定方法，掌握实对称矩阵正交对角化及利用对角化计算矩阵幂。

## 学习目标

- 掌握特征值的和、积、矩阵多项式特征值，以及不同特征值对应特征向量线性无关的结论。
- 理解等价、相似、合同三种矩阵关系的定义与联系，掌握相似矩阵的性质与特征多项式不变性。
- 掌握矩阵可对角化的充要条件、重特征值情形的秩判定与对角化步骤，能求可逆矩阵 $P$ 使 $P^{-1}AP=\Lambda$。
- 掌握实对称矩阵特征值、特征向量的性质与正交对角化步骤，能用对角化计算矩阵的高次幂。

## 知识地图

特征值性质（迹、行列式、多项式、不同特征值特征向量的无关性） → 相似矩阵定义与性质 → 矩阵可对角化判定 → 对角化求 $P$ 与 $\Lambda$ → 实对称矩阵特征值实性、特征向量正交性 → 正交对角化 $P^{\mathrm{T}}AP=\Lambda$ → 利用对角化求 $A^n$。本讲补全第 5 章“相似矩阵”部分，课件范围到实对称矩阵的对角化，不涉及 §5 二次型。

## 一、特征值与特征向量的性质

### 1. 特征值的迹与行列式关系

设 $n$ 阶矩阵 $A=(a_{ij})$ 的特征值为 $\lambda_1,\lambda_2,\ldots,\lambda_n$（重根按重数计），则

$$
\lambda_1+\lambda_2+\cdots+\lambda_n=a_{11}+a_{22}+\cdots+a_{nn}\equiv\operatorname{tr}(A),
$$
$$
\lambda_1\lambda_2\cdots\lambda_n=|A|.
$$

理由可由特征多项式比较系数得到。把 $|A-\lambda E|$ 按行列式定义展开，含 $(-\lambda)^{n-1}$ 的项只来自主对角线元素之积 $(a_{11}-\lambda)\cdots(a_{nn}-\lambda)$，其系数为 $a_{11}+\cdots+a_{nn}$，常数项为 $|A|$；另一方面

$$
|A-\lambda E|=(\lambda_1-\lambda)(\lambda_2-\lambda)\cdots(\lambda_n-\lambda),
$$

比较 $(-\lambda)^{n-1}$ 的系数与常数项即得上述两式。利用这两式可以快速校验特征值是否求错，也可判断 $0$ 是否为特征值：$0$ 是特征值当且仅当 $|A|=0$。

### 2. 矩阵多项式与逆矩阵的特征值

若非零向量 $p$ 满足 $Ap=\lambda p$，则对任意正整数 $k$，$A^kp=\lambda^kp$；若 $A$ 可逆，则 $\lambda\neq0$，由 $Ap=\lambda p$ 两边左乘 $A^{-1}$ 得 $A^{-1}p=\frac1\lambda p$。更一般地，对多项式 $\varphi(\lambda)=a_0+a_1\lambda+\cdots+a_m\lambda^m$，有

$$
\varphi(A)p=\varphi(\lambda)p,\qquad \varphi(A)=a_0E+a_1A+\cdots+a_mA^m.
$$

因此 $\lambda^k$、$1/\lambda$（$A$ 可逆时）与 $\varphi(\lambda)$ 分别是 $A^k$、$A^{-1}$ 与 $\varphi(A)$ 的特征值，对应的特征向量仍为 $p$。当 $A$ 可逆时，由 $AA^{*}=|A|E$ 得 $A^{*}=|A|A^{-1}$，故 $A^{*}$ 的特征值为 $|A|/\lambda$，对应特征向量仍为 $p$。

::: {.formula title="特征值的常用运算性质"}
若 $Ap=\lambda p\ (p\neq0)$，则

$$
A^kp=\lambda^kp,\qquad
A^{-1}p=\frac1\lambda p\ (A\text{ 可逆}),\qquad
\varphi(A)p=\varphi(\lambda)p.
$$

进一步，$\sum_{i=1}^n\lambda_i=\operatorname{tr}(A)$，$\prod_{i=1}^n\lambda_i=|A|$，$A^{*}$ 的特征值为 $|A|/\lambda$（$A$ 可逆）。
:::

### 3. 不同特征值对应特征向量的线性无关性

设 $\lambda_1,\lambda_2,\ldots,\lambda_m$ 是方阵 $A$ 的互不相同的特征值，$p_1,p_2,\ldots,p_m$ 依次是对应的特征向量，则 $p_1,p_2,\ldots,p_m$ 线性无关。以两个特征值为例：设 $k_1p_1+k_2p_2=0$，左乘 $A$ 得 $k_1\lambda_1p_1+k_2\lambda_2p_2=0$；把第一式乘 $\lambda_1$ 后与第二式相减，得 $k_2(\lambda_1-\lambda_2)p_2=0$。由 $\lambda_1\neq\lambda_2$、$p_2\neq0$ 得 $k_2=0$，再代回得 $k_1=0$。对 $m$ 个互异特征值可逐次消去证明。

推论：若 $\lambda_1\neq\lambda_2$，分别属于 $\lambda_1$ 的线性无关特征向量组与属于 $\lambda_2$ 的线性无关特征向量组合并后仍线性无关；对多个不同特征值同样成立。因此，不同特征值对应的特征子空间的基合在一起线性无关。另外，属于两个不同特征值的特征向量之和 $p_1+p_2$ 一般不是 $A$ 的特征向量：若 $p_1+p_2$ 是特征向量，则 $(\lambda_1-\lambda)p_1+(\lambda_2-\lambda)p_2=0$，由 $p_1,p_2$ 线性无关得 $\lambda_1=\lambda_2$，矛盾。

## 二、相似矩阵

### 1. 等价、相似与合同

若存在可逆矩阵 $P,Q$ 使 $PAQ=B$，称矩阵 $A,B$ 等价（相抵）；等价关系保持秩，等价标准形由秩决定。若 $A,B$ 为 $n$ 阶方阵，存在可逆矩阵 $P$ 使

$$
P^{-1}AP=B,
$$

则称 $B$ 是 $A$ 的相似矩阵，或称 $A$ 与 $B$ 相似，运算 $P^{-1}AP$ 称为对 $A$ 的相似变换。若存在可逆矩阵 $C$ 使

$$
C^{\mathrm{T}}AC=B,
$$

则称 $A$ 与 $B$ 合同。相似、合同都属于等价关系，因此相似矩阵一定等价，合同矩阵也一定等价；反之等价矩阵不一定相似或合同。

### 2. 相似矩阵的性质

相似关系满足反身性、对称性与传递性。若 $A$ 与 $B$ 相似，则存在可逆矩阵 $P$ 使 $P^{-1}AP=B$，于是对任意数 $\lambda$，

$$
|B-\lambda E|=|P^{-1}AP-\lambda P^{-1}EP|
=|P^{-1}(A-\lambda E)P|
=|P^{-1}|\,|A-\lambda E|\,|P|
=|A-\lambda E|.
$$

因此相似矩阵有相同的特征多项式，从而有相同的特征值；由特征值与系数关系，相似矩阵也有相同的迹与行列式。若 $A$ 与对角矩阵 $\Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$ 相似，则 $\Lambda$ 的对角线元素 $\lambda_1,\ldots,\lambda_n$ 就是 $A$ 的全部特征值。

### 3. 利用对角化计算矩阵幂

若存在可逆矩阵 $P$ 使 $P^{-1}AP=\Lambda$ 为对角矩阵，则 $A=P\Lambda P^{-1}$，于是

$$
A^m=(P\Lambda P^{-1})^m=P\Lambda^mP^{-1}
=P\operatorname{diag}(\lambda_1^m,\ldots,\lambda_n^m)P^{-1}.
$$

当 $\Lambda$ 容易求幂时（特别是对角矩阵），$A^m$ 的计算就被简化为对角矩阵求幂与几次矩阵乘法。这正是研究矩阵相似与对角化的主要目的之一。

## 三、矩阵可对角化的条件与方法

若存在可逆矩阵 $P$ 使 $P^{-1}AP=\Lambda$ 为对角矩阵，称 $A$ 可对角化；否则称 $A$ 不能对角化。并非所有方阵都可对角化。

::: {.formula title="矩阵可对角化的充要条件"}
$n$ 阶方阵 $A$ 可对角化 $\iff A$ 有 $n$ 个线性无关的特征向量。

等价地，对 $A$ 的每个特征值，其几何重数（对应特征子空间的维数）等于代数重数（特征根的重数）。若 $k$ 重特征值 $\lambda$ 对应的特征子空间维数为 $k$，则

$$
R(A-\lambda E)=n-k.
$$

若 $A$ 有 $n$ 个互不相同的特征值，则 $A$ 一定可对角化；该条件充分，不必要。
:::

证明要点：若 $P^{-1}AP=\Lambda$，则 $AP=P\Lambda$。把 $P$ 按列分块为 $P=(p_1,\ldots,p_n)$，比较两边各列得 $Ap_i=\lambda_ip_i$，且 $P$ 可逆，所以 $p_1,\ldots,p_n$ 线性无关，分别是特征值 $\lambda_i$ 对应的特征向量。反之，若 $A$ 有 $n$ 个线性无关的特征向量 $p_1,\ldots,p_n$，对应特征值为 $\lambda_1,\ldots,\lambda_n$，令 $P=(p_1,\ldots,p_n)$，则 $P$ 可逆且 $AP=P\Lambda$，即 $P^{-1}AP=\Lambda$。对角矩阵 $\Lambda$ 的对角元排列次序必须与 $P$ 中列向量的次序一致。

::: {.method title="矩阵对角化的步骤"}
1. 求特征多项式 $|A-\lambda E|$，解特征方程得全部特征值及其重数。
2. 对每个特征值 $\lambda_i$，求 $(A-\lambda_iE)x=0$ 的基础解系，得到该特征值对应的线性无关特征向量。
3. 检查所有特征值对应的线性无关特征向量总数是否等于 $n$；等于 $n$ 时 $A$ 可对角化，小于 $n$ 时不能对角化。
4. 若可对角化，把 $n$ 个线性无关特征向量按列排成 $P=(p_1,\ldots,p_n)$，则
$$
P^{-1}AP=\Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_n),
$$
其中 $\lambda_i$ 与 $p_i$ 一一对应。
5. 若要计算 $A^m$，用 $A^m=P\Lambda^mP^{-1}$；若 $A$ 为实对称矩阵且要求正交对角化，还需对同一特征值内部的向量正交化并全部单位化。
:::

## 四、实对称矩阵的对角化

### 1. 实对称矩阵特征值、特征向量的性质

设 $A$ 为 $n$ 阶实对称矩阵，即 $A^{\mathrm{T}}=A$。则：

- 实对称矩阵的特征值都是实数；
- 属于不同特征值的特征向量相互正交。

第二性质的证明：设 $Ap_1=\lambda_1p_1$，$Ap_2=\lambda_2p_2$，$\lambda_1\neq\lambda_2$，$A^{\mathrm{T}}=A$，则

$$
\lambda_1p_1^{\mathrm{T}}p_2=(Ap_1)^{\mathrm{T}}p_2=p_1^{\mathrm{T}}A^{\mathrm{T}}p_2=p_1^{\mathrm{T}}Ap_2=\lambda_2p_1^{\mathrm{T}}p_2,
$$

所以 $(\lambda_1-\lambda_2)p_1^{\mathrm{T}}p_2=0$。由 $\lambda_1\neq\lambda_2$ 得 $p_1^{\mathrm{T}}p_2=0$，即 $p_1\perp p_2$。

::: {.formula title="实对称矩阵的正交对角化定理"}
设 $A$ 为 $n$ 阶实对称矩阵，则必存在 $n$ 阶正交矩阵 $P$，使

$$
P^{-1}AP=P^{\mathrm{T}}AP=\Lambda,
$$

其中 $\Lambda$ 是以 $A$ 的 $n$ 个特征值为对角元的对角矩阵。若 $\lambda$ 是特征方程的 $k$ 重根，则 $R(A-\lambda E)=n-k$，且恰有 $k$ 个线性无关的特征向量属于 $\lambda$。
:::

### 2. 实对称矩阵正交对角化的步骤

::: {.method title="实对称矩阵正交对角化"}
1. 求出 $A$ 的全部互不相同的特征值 $\lambda_1,\ldots,\lambda_s$，其重数依次为 $k_1,\ldots,k_s$，且 $k_1+\cdots+k_s=n$。
2. 对每个 $\lambda_i$，解 $(A-\lambda_iE)x=0$，求出 $k_i$ 个线性无关的特征向量。
3. 属于不同特征值的特征向量已自动正交；对同一特征值（尤其是重根）内部的多个特征向量用施密特正交化方法正交化。
4. 把所有特征向量单位化，按列排成 $n$ 阶正交矩阵 $P=(p_1,\ldots,p_n)$，则
$$
P^{\mathrm{T}}AP=P^{-1}AP=\Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_n).
$$
若只要求相似对角化而不要求正交对角化，第 3 步的同特征值内部正交化可以省略，但仍需保证所选特征向量线性无关。
:::

## 例题精讲

::: {.example title="例 13.1 利用特征值性质求矩阵多项式的特征值"}
设三阶方阵 $A$ 的特征值为 $1,-1,2$，求 $A^{*}+3A-2E$ 的特征值。

解：$|A|=1\cdot(-1)\cdot2=-2\neq0$，所以 $A$ 可逆，且 $A^{*}=|A|A^{-1}=-2A^{-1}$。于是

$$
\varphi(A)=A^{*}+3A-2E=-2A^{-1}+3A-2E.
$$

若 $\lambda$ 是 $A$ 的特征值，则 $\varphi(A)$ 的对应特征值为

$$
\varphi(\lambda)=-\frac2\lambda+3\lambda-2.
$$

分别代入 $\lambda=1,-1,2$：

$$
\varphi(1)=-2+3-2=-1,\qquad
\varphi(-1)=2-3-2=-3,\qquad
\varphi(2)=-1+6-2=3.
$$

所以 $A^{*}+3A-2E$ 的特征值为 $-1,-3,3$。
:::

::: {.example title="例 13.2 不可对角化的矩阵"}
证明 $A=\begin{pmatrix}1&1\\ 0&1\end{pmatrix}$ 不能对角化。

证明：$A$ 是上三角矩阵，特征值为 $1,1$（二重）。若 $A$ 可对角化，则存在可逆矩阵 $P$ 使 $P^{-1}AP=\operatorname{diag}(1,1)=E$，于是 $A=PEP^{-1}=E$，与 $A=\begin{pmatrix}1&1\\ 0&1\end{pmatrix}\neq E$ 矛盾。等价地，$\lambda=1$ 时 $A-E=\begin{pmatrix}0&1\\ 0&0\end{pmatrix}$ 的秩为 $1$，而 $n-k=2-2=0$，$R(A-E)\neq n-k$，故只有 $1$ 个线性无关特征向量，不够 $2$ 个。
:::

::: {.example title="例 13.3 含参数矩阵可对角化的条件"}
设 $A=\begin{pmatrix}0&0&1\\ 1&1&t\\ 1&0&0\end{pmatrix}$，问 $t$ 为何值时 $A$ 能对角化？

解：计算特征多项式：

$$
|A-\lambda E|=\begin{vmatrix}-\lambda&0&1\\ 1&1-\lambda&t\\ 1&0&-\lambda\end{vmatrix}
=-(\lambda-1)^2(\lambda+1),
$$

所以特征值为 $\lambda_1=-1$，$\lambda_2=\lambda_3=1$（二重）。

对单根 $\lambda_1=-1$，对应特征子空间维数为 $1$，必恰有一个线性无关特征向量。对二重根 $\lambda=1$，要有 $2$ 个线性无关特征向量，需

$$
R(A-E)=3-2=1.
$$

计算

$$
A-E=\begin{pmatrix}-1&0&1\\ 1&0&t\\ 1&0&-1\end{pmatrix}
\xrightarrow{r}\begin{pmatrix}-1&0&1\\ 0&0&t+1\\ 0&0&0\end{pmatrix}.
$$

当且仅当 $t+1=0$ 即 $t=-1$ 时，$R(A-E)=1$。因此 $t=-1$ 时 $A$ 可对角化。
:::

::: {.example title="例 13.4 求可逆矩阵使矩阵对角化"}
设 $A=\begin{pmatrix}-2&1&1\\ 0&2&0\\ -4&1&3\end{pmatrix}$，问 $A$ 能否对角化？若能，求可逆矩阵 $P$ 使 $P^{-1}AP=\Lambda$。

解：特征多项式

$$
|A-\lambda E|=\begin{vmatrix}-2-\lambda&1&1\\ 0&2-\lambda&0\\ -4&1&3-\lambda\end{vmatrix}
=-(\lambda+1)(\lambda-2)^2,
$$

特征值为 $\lambda_1=-1$，$\lambda_2=\lambda_3=2$。当 $\lambda_1=-1$ 时，解 $(A+E)x=0$ 得 $p_1=(1,0,1)^{\mathrm{T}}$。当 $\lambda=2$ 时，解 $(A-2E)x=0$ 得 $p_2=(1,4,0)^{\mathrm{T}}$，$p_3=(1,0,4)^{\mathrm{T}}$。$p_1,p_2,p_3$ 线性无关，故 $A$ 可对角化。令

$$
P=(p_1,p_2,p_3)=\begin{pmatrix}1&1&1\\ 0&4&0\\ 1&0&4\end{pmatrix},
$$

则

$$
P^{-1}AP=\begin{pmatrix}-1&0&0\\ 0&2&0\\ 0&0&2\end{pmatrix}.
$$
:::

::: {.example title="例 13.5 实对称矩阵的正交对角化"}
设 $A=\begin{pmatrix}0&-1&1\\ -1&0&1\\ 1&1&0\end{pmatrix}$，求正交矩阵 $P$ 使 $P^{-1}AP=P^{\mathrm{T}}AP=\Lambda$。

解：$A$ 是实对称矩阵。特征多项式

$$
|A-\lambda E|=\begin{vmatrix}-\lambda&-1&1\\ -1&-\lambda&1\\ 1&1&-\lambda\end{vmatrix}
=-(\lambda-1)^2(\lambda+2),
$$

特征值为 $\lambda_1=-2$，$\lambda_2=\lambda_3=1$。

当 $\lambda_1=-2$ 时，

$$
A+2E=\begin{pmatrix}2&-1&1\\ -1&2&1\\ 1&1&2\end{pmatrix}
\xrightarrow{r}\begin{pmatrix}1&0&1\\ 0&1&1\\ 0&0&0\end{pmatrix},
$$

基础解系 $\xi_1=(-1,-1,1)^{\mathrm{T}}$。

当 $\lambda=1$ 时，

$$
A-E=\begin{pmatrix}-1&-1&1\\ -1&-1&1\\ 1&1&-1\end{pmatrix}
\xrightarrow{r}\begin{pmatrix}1&1&-1\\ 0&0&0\\ 0&0&0\end{pmatrix},
$$

基础解系 $\xi_2=(-1,1,0)^{\mathrm{T}}$，$\xi_3=(1,0,1)^{\mathrm{T}}$。$\xi_1$ 与 $\xi_2,\xi_3$ 已正交，但 $\xi_2,\xi_3$ 不正交，需正交化：

$$
\eta_2=\xi_2=(-1,1,0)^{\mathrm{T}},\qquad
\eta_3=\xi_3-\frac{(\xi_3,\eta_2)}{(\eta_2,\eta_2)}\eta_2
=\frac12(1,1,2)^{\mathrm{T}}.
$$

单位化得

$$
p_1=\frac1{\sqrt3}\begin{pmatrix}-1\\ -1\\ 1\end{pmatrix},\quad
p_2=\frac1{\sqrt2}\begin{pmatrix}-1\\ 1\\ 0\end{pmatrix},\quad
p_3=\frac1{\sqrt6}\begin{pmatrix}1\\ 1\\ 2\end{pmatrix}.
$$

令 $P=(p_1,p_2,p_3)$，则 $P$ 为正交矩阵，且

$$
P^{\mathrm{T}}AP=P^{-1}AP=\begin{pmatrix}-2&0&0\\ 0&1&0\\ 0&0&1\end{pmatrix}.
$$
:::

::: {.example title="例 13.6 利用实对称矩阵对角化求 $A^n$"}
设 $A=\begin{pmatrix}2&-1\\ -1&2\end{pmatrix}$，求 $A^n$。

解：$A$ 是实对称矩阵，可对角化。特征多项式

$$
|A-\lambda E|=\begin{vmatrix}2-\lambda&-1\\ -1&2-\lambda\end{vmatrix}
=(2-\lambda)^2-1=(\lambda-1)(\lambda-3),
$$

特征值为 $\lambda_1=1,\lambda_2=3$。当 $\lambda_1=1$ 时，$A-E=\begin{pmatrix}1&-1\\ -1&1\end{pmatrix}$，取 $p_1=(1,1)^{\mathrm{T}}$。当 $\lambda_2=3$ 时，$A-3E=\begin{pmatrix}-1&-1\\ -1&-1\end{pmatrix}$，取 $p_2=(-1,1)^{\mathrm{T}}$。令

$$
P=\begin{pmatrix}1&-1\\ 1&1\end{pmatrix},\qquad
P^{-1}=\frac12\begin{pmatrix}1&1\\ -1&1\end{pmatrix},
$$

则 $P^{-1}AP=\Lambda=\begin{pmatrix}1&0\\ 0&3\end{pmatrix}$，所以 $A=P\Lambda P^{-1}$，从而

$$
A^n=P\Lambda^nP^{-1}
=\begin{pmatrix}1&-1\\ 1&1\end{pmatrix}
\begin{pmatrix}1&0\\ 0&3^n\end{pmatrix}
\cdot\frac12\begin{pmatrix}1&1\\ -1&1\end{pmatrix}
=\frac12\begin{pmatrix}1+3^n&1-3^n\\ 1-3^n&1+3^n\end{pmatrix}.
$$
:::

## 易错提醒

::: {.caution title="易错提醒"}
- 特征值的和等于迹、积等于行列式，可用于校验；但矩阵多项式 $\varphi(A)$ 的特征值是 $\varphi(\lambda)$，不是把 $\varphi(\lambda)$ 再当矩阵特征值。
- 不同特征值的特征向量线性无关，但同一特征值对应的特征向量未必都线性无关；需要求基础解系。
- 有 $n$ 个互不相同的特征值是可对角化的充分条件，不是必要条件；有重根时要用 $R(A-\lambda E)=n-k$ 判断是否有足够特征向量。
- $P^{-1}AP=\Lambda$ 中 $P$ 的列向量次序必须与 $\Lambda$ 的对角元次序一一对应；特征向量可以取不同的非零倍数。
- 实对称矩阵属于不同特征值的特征向量自动正交；属于同一重特征值的特征向量还需在特征子空间内作施密特正交化。
- 只要求相似对角化时无需单位化；要求正交对角化时必须把特征向量正交化并单位化。
- 若 $A=P\Lambda P^{-1}$，则 $A^n=P\Lambda^nP^{-1}$，注意 $P$ 与 $P^{-1}$ 的左右顺序，不要写成 $\Lambda^n$ 直接等于 $A^n$。
:::

## 本讲自测

1. 设三阶矩阵 $A$ 的特征值为 $1,-2,3$，求 $\operatorname{tr}(A)$、$|A|$、$|A^{*}|$，以及 $A^2-2A+E$ 的特征值。
2. 判断 $A=\begin{pmatrix}2&1&0\\ 0&2&0\\ 0&0&3\end{pmatrix}$ 是否可对角化，并说明理由。
3. 设 $A=\begin{pmatrix}1&2\\ 2&1\end{pmatrix}$，求正交矩阵 $P$ 使 $P^{\mathrm{T}}AP=\Lambda$。
4. 已知三阶矩阵 $A$ 与 $\operatorname{diag}(1,2,2)$ 相似，求 $|A|$、$\operatorname{tr}(A)$ 与 $R(A-2E)$。
5. 判断对错：相似矩阵有相同的特征值；有相同特征值的矩阵一定相似；实对称矩阵一定可以正交对角化；实对称矩阵不同特征值对应的特征向量相互正交。
6. 设 $A$ 为可逆矩阵，$A$ 的一个特征值为 $\lambda$，对应特征向量为 $p$。求 $A^{-1}$、$A^{*}$ 与 $A^2+2A-3E$ 的对应于 $p$ 的特征值。

## 参考答案与提示

1. $\operatorname{tr}(A)=1-2+3=2$，$|A|=1\cdot(-2)\cdot3=-6$，$|A^{*}|=|A|^2=36$。令 $\varphi(\lambda)=\lambda^2-2\lambda+1=(\lambda-1)^2$，则特征值为 $\varphi(1)=0,\ \varphi(-2)=9,\ \varphi(3)=4$。
2. 不能对角化。特征值为 $2,2,3$。对二重特征值 $\lambda=2$，$A-2E=\begin{pmatrix}0&1&0\\ 0&0&0\\ 0&0&1\end{pmatrix}$，$R(A-2E)=2$，而 $n-k=3-2=1$，线性无关特征向量只有 $1$ 个，不足 $2$ 个。
3. 特征值 $\lambda_1=3,\lambda_2=-1$，分别对应特征向量 $p_1=(1,1)^{\mathrm{T}}$，$p_2=(1,-1)^{\mathrm{T}}$，二者已正交。单位化得 $P=\frac1{\sqrt2}\begin{pmatrix}1&1\\ 1&-1\end{pmatrix}$，则 $P^{\mathrm{T}}AP=\operatorname{diag}(3,-1)$。
4. 相似矩阵有相同特征值，$A$ 的特征值为 $1,2,2$。$|A|=4$，$\operatorname{tr}(A)=5$。对二重特征值 $2$，$R(A-2E)=3-2=1$。
5. 第一句正确；第二句错误，例如 $\begin{pmatrix}1&1\\ 0&1\end{pmatrix}$ 与单位矩阵 $E$ 的特征值均为 $1,1$，但前者不能对角化，故不与 $E$ 相似；第三句正确；第四句正确。
6. $A^{-1}$ 对应特征值为 $1/\lambda$；$A^{*}$ 对应特征值为 $|A|/\lambda$；$A^2+2A-3E$ 对应特征值为 $\lambda^2+2\lambda-3=(\lambda+3)(\lambda-1)$。
