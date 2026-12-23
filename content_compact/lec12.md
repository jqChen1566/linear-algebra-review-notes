# 向量内积与矩阵特征值

> 对应课件：lec12_c5-向量内积与矩阵特征值.pdf  
> 本讲核心：内积、长度、正交与标准正交基、施密特正交化、正交矩阵、特征值与特征向量的求法。

## 核心知识

设 $x=(x_1,\ldots,x_n)^{\mathrm{T}}$，$y=(y_1,\ldots,y_n)^{\mathrm{T}}$，内积 $(x,y)=x_1y_1+\cdots+x_ny_n=x^{\mathrm{T}}y$。内积满足对称性、线性性与正定性；向量长度 $\|x\|=\sqrt{(x,x)}$，满足非负性、齐次性与三角不等式；$\|x\|=1$ 时称单位向量。Cauchy-Schwarz 不等式为 $(x,y)^2\le\|x\|^2\|y\|^2$。当 $x,y\neq0$ 时可定义夹角 $\theta=\arccos\frac{(x,y)}{\|x\|\|y\|}$；$(x,y)=0$ 时称 $x$ 与 $y$ 正交，零向量与任何向量正交。

两两正交的非零向量组成的向量组称为正交向量组，它一定线性无关。向量空间 $V$ 的基若两两正交且都是单位向量，称为标准正交基。在正交基 $\alpha_1,\ldots,\alpha_r$ 下，$x$ 的坐标为 $x_i=(x,\alpha_i)/(\alpha_i,\alpha_i)$；在标准正交基 $e_1,\ldots,e_r$ 下，$x_i=(x,e_i)$。

施密特正交化把基 $\alpha_1,\ldots,\alpha_r$ 化为正交基：

$$
\beta_1=\alpha_1,\qquad
\beta_k=\alpha_k-\sum_{j=1}^{k-1}\frac{(\alpha_k,\beta_j)}{(\beta_j,\beta_j)}\beta_j,
$$

再单位化 $e_k=\beta_k/\|\beta_k\|$，得到标准正交基。每一步减去当前向量在前面所有正交向量上的投影。

若 $n$ 阶实矩阵 $A$ 满足 $A^{\mathrm{T}}A=E$，即 $A^{-1}=A^{\mathrm{T}}$，称 $A$ 为正交矩阵。正交矩阵的列（行）向量组构成标准正交基；$|A|=\pm1$；逆矩阵与乘积仍为正交矩阵。正交变换 $y=Px$（$P$ 正交）保持向量长度与内积，从而保持距离与夹角。

设 $A$ 为 $n$ 阶方阵，若存在数 $\lambda$ 与非零向量 $x$ 使 $Ax=\lambda x$，则 $\lambda$ 为特征值，$x$ 为对应于 $\lambda$ 的特征向量。特征值只针对方阵，特征向量必须非零，特征值可以为 $0$。由 $(A-\lambda E)x=0$ 有非零解得特征方程 $|A-\lambda E|=0$；其 $n$ 个根（计重数）即全部特征值。对每个 $\lambda_i$，解 $(A-\lambda_iE)x=0$，其基础解系的所有非零线性组合是对应特征向量。对角矩阵、上三角、下三角矩阵的特征值是主对角线元素。若全部特征值为 $\lambda_1,\ldots,\lambda_n$（计重数），则 $\sum\lambda_i=\operatorname{tr}(A)$，$\prod\lambda_i=|A|$。

## 公式与判定

::: {.formula title="内积、正交化与特征方程"}
$$
(x,y)=x^{\mathrm{T}}y,\quad
\|x\|=\sqrt{(x,x)},\quad
(x,y)^2\le\|x\|^2\|y\|^2,\quad
\cos\theta=\frac{(x,y)}{\|x\|\|y\|}.
$$

施密特正交化：$\beta_1=\alpha_1$，$\beta_k=\alpha_k-\sum_{j=1}^{k-1}\frac{(\alpha_k,\beta_j)}{(\beta_j,\beta_j)}\beta_j$，$e_k=\frac{\beta_k}{\|\beta_k\|}$。

特征方程：$|A-\lambda E|=0$；特征向量为 $(A-\lambda_iE)x=0$ 的非零解。
:::

## 方法步骤

::: {.method title="求特征值与特征向量"}
1. 计算特征多项式 $|A-\lambda E|$ 并因式分解，解特征方程得全部特征值（含重根）。
2. 对每个特征值 $\lambda_i$，写出 $A-\lambda_iE$ 并作初等行变换。
3. 求齐次方程组 $(A-\lambda_iE)x=0$ 的基础解系 $p_1,\ldots,p_s$。
4. 对应 $\lambda_i$ 的全部特征向量为 $k_1p_1+\cdots+k_sp_s$，其中系数不全为零；最后用迹与行列式校验。
:::

## 典型例题

::: {.example title="例 12 求二阶矩阵的特征值与特征向量"}
求 $A=\begin{pmatrix}3&-1\\ -1&3\end{pmatrix}$ 的特征值与特征向量。

解：特征多项式

$$
|A-\lambda E|=\begin{vmatrix}3-\lambda&-1\\ -1&3-\lambda\end{vmatrix}
=(3-\lambda)^2-1=(\lambda-2)(\lambda-4),
$$

所以 $\lambda_1=2,\ \lambda_2=4$。

当 $\lambda_1=2$ 时，

$$
A-2E=\begin{pmatrix}1&-1\\ -1&1\end{pmatrix}\to\begin{pmatrix}1&-1\\ 0&0\end{pmatrix},
$$

基础解系 $p_1=(1,1)^{\mathrm{T}}$，特征向量为 $k_1p_1\ (k_1\neq0)$。

当 $\lambda_2=4$ 时，

$$
A-4E=\begin{pmatrix}-1&-1\\ -1&-1\end{pmatrix}\to\begin{pmatrix}1&1\\ 0&0\end{pmatrix},
$$

基础解系 $p_2=(-1,1)^{\mathrm{T}}$，特征向量为 $k_2p_2\ (k_2\neq0)$。
:::

## 易错提醒

::: {.caution title="易错提醒"}
- 内积 $x^{\mathrm{T}}y$ 是数，$xy^{\mathrm{T}}$ 是矩阵；夹角公式要求两向量都非零。
- 正交向量组要求向量非零且两两正交；标准正交基还要每个向量是单位向量。
- 施密特正交化减去的是当前向量 $\alpha_k$ 在所有已得正交向量上的投影，分母为 $\|\beta_j\|^2$。
- 特征向量必须非零；对每个特征值要代回 $A-\lambda_iE$ 解齐次方程组。
- 特征方程 $|A-\lambda E|=0$ 与 $|\lambda E-A|=0$ 的根相同，但特征多项式的符号可能不同。
:::
