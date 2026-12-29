# 向量内积与矩阵特征值

> 对应课件：lec12_c5-向量内积与矩阵特征值.pdf  
> 本讲主线：在实向量空间上引入内积、长度、夹角与正交性，掌握施密特正交化与正交矩阵，随后建立矩阵特征值、特征向量的定义、特征方程与求解方法。

## 学习目标

- 理解内积、长度、单位向量、夹角与正交的概念，掌握 Cauchy-Schwarz 不等式。
- 掌握正交向量组、标准正交基、施密特正交化方法与正交矩阵的性质。
- 理解特征值与特征向量的定义，掌握特征多项式、特征方程与特征向量的求法。
- 能熟练求解二阶、三阶矩阵的全部特征值与特征向量，并处理重根情形。

## 知识地图

内积 → 长度与夹角 → 正交向量组与标准正交基 → 施密特正交化 → 正交矩阵与正交变换 → 特征值、特征向量定义 → 特征方程 → 特征值与特征向量求法 → 对角矩阵、三角矩阵的特征值。本讲是第 5 章“相似矩阵及二次型”的起始部分，内容覆盖内积与特征值；第 13 讲继续相似矩阵、矩阵对角化与实对称矩阵的正交对角化。

## 一、向量的内积、长度与正交性

### 1. 内积与长度

设 $x=(x_1,\ldots,x_n)^{\mathrm{T}}$，$y=(y_1,\ldots,y_n)^{\mathrm{T}}$ 为 $n$ 维实向量，称实数

$$
(x,y)=x_1y_1+x_2y_2+\cdots+x_ny_n=x^{\mathrm{T}}y
$$

为 $x$ 与 $y$ 的内积。内积满足对称性 $(x,y)=(y,x)$、线性性 $(\lambda x,y)=\lambda(x,y)$、$(x+y,z)=(x,z)+(y,z)$ 与正定性 $(x,x)\ge0$，且 $(x,x)=0$ 当且仅当 $x=0$。

称

$$
\|x\|=\sqrt{(x,x)}=\sqrt{x_1^2+x_2^2+\cdots+x_n^2}
$$

为向量 $x$ 的长度（范数）。长度满足非负性、齐次性 $\|\lambda x\|=|\lambda|\|x\|$ 与三角不等式 $\|x+y\|\le\|x\|+\|y\|$。当 $\|x\|=1$ 时称 $x$ 为单位向量；任意非零向量 $x$ 除以 $\|x\|$ 即得单位向量。

由 Cauchy-Schwarz 不等式

$$
(x,y)^2\le(x,x)(y,y)=\|x\|^2\|y\|^2,
$$

当 $x,y$ 均非零时，可定义夹角

$$
\theta=\arccos\frac{(x,y)}{\|x\|\|y\|}\in[0,\pi].
$$

若 $(x,y)=0$，称 $x$ 与 $y$ 正交，记作 $x\perp y$。零向量与任何向量都正交。非零向量正交等价于夹角为 $\pi/2$。

### 2. 正交向量组与标准正交基

两两正交的非零向量组成的向量组称为正交向量组。正交向量组必线性无关：设 $k_1\alpha_1+\cdots+k_r\alpha_r=0$，两边与 $\alpha_i$ 作内积，利用两两正交得 $k_i(\alpha_i,\alpha_i)=0$；因 $\alpha_i\neq0$，$(\alpha_i,\alpha_i)>0$，故 $k_i=0$。这对每个 $i$ 都成立。

若向量空间 $V$ 的一个基 $e_1,\ldots,e_r$ 满足两两正交且都是单位向量，则称它为标准正交基（规范正交基）。在正交基 $\alpha_1,\ldots,\alpha_r$ 下，向量 $x$ 的坐标为

$$
x_i=\frac{(x,\alpha_i)}{(\alpha_i,\alpha_i)};
$$

若基还是标准正交基，则 $x_i=(x,e_i)$，坐标就是内积，计算十分方便。

::: {.method title="施密特正交化与单位化"}
设 $\alpha_1,\ldots,\alpha_r$ 是向量空间 $V$ 的一个基。第一步取

$$
\beta_1=\alpha_1,
$$
$$
\beta_2=\alpha_2-\frac{(\alpha_2,\beta_1)}{(\beta_1,\beta_1)}\beta_1,
$$
$$
\beta_3=\alpha_3-\frac{(\alpha_3,\beta_1)}{(\beta_1,\beta_1)}\beta_1-\frac{(\alpha_3,\beta_2)}{(\beta_2,\beta_2)}\beta_2,
$$
$$
\beta_k=\alpha_k-\sum_{j=1}^{k-1}\frac{(\alpha_k,\beta_j)}{(\beta_j,\beta_j)}\beta_j,\qquad k=1,\ldots,r.
$$

所得 $\beta_1,\ldots,\beta_r$ 两两正交，且与 $\alpha_1,\ldots,\alpha_r$ 等价。第二步单位化：

$$
e_j=\frac{1}{\|\beta_j\|}\beta_j,\qquad j=1,\ldots,r.
$$

则 $e_1,\ldots,e_r$ 是 $V$ 的一个标准正交基。中间可将 $\beta_j$ 乘以非零常数以消除分数，保持正交性不变。
:::

### 3. 正交矩阵与正交变换

若 $n$ 阶实矩阵 $A$ 满足 $A^{\mathrm{T}}A=E$（等价于 $AA^{\mathrm{T}}=E$，即 $A^{-1}=A^{\mathrm{T}}$），则称 $A$ 为正交矩阵。方阵 $A$ 为正交矩阵的充要条件是 $A$ 的列向量组为标准正交基，等价地，$A$ 的行向量组也为标准正交基。

正交矩阵具有以下性质：若 $A$ 为正交矩阵，则 $A^{-1}=A^{\mathrm{T}}$ 也是正交矩阵，且 $|A|=\pm1$；若 $A,B$ 都是同阶正交矩阵，则 $AB$ 也是正交矩阵。若 $P$ 是正交矩阵，则线性变换 $y=Px$ 称为正交变换。正交变换保持向量长度与内积：

$$
\|y\|^2=y^{\mathrm{T}}y=(Px)^{\mathrm{T}}(Px)=x^{\mathrm{T}}P^{\mathrm{T}}Px=x^{\mathrm{T}}x=\|x\|^2.
$$

由于内积保持，正交变换也保持两点间距离与夹角，从而保持线段长度与几何图形的形状。平面旋转矩阵 $\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$ 与反射矩阵 $\begin{pmatrix}\cos\theta&\sin\theta\\ \sin\theta&-\cos\theta\end{pmatrix}$ 都是正交矩阵的例子。

::: {.keypoints title="核心要点"}
- 内积 $(x,y)=x^{\mathrm{T}}y$ 的结果是实数；列向量不能写成 $xy^{\mathrm{T}}$ 当作内积，$xy^{\mathrm{T}}$ 是矩阵。
- 两两正交的非零向量组一定线性无关；标准正交基同时满足正交、单位与基三个条件。
- 施密特正交化每一步减去当前向量在前面所有正交向量上的投影；分母是 $(\beta_j,\beta_j)=\|\beta_j\|^2$，不是 $\|\beta_j\|$。
- 正交矩阵满足 $A^{-1}=A^{\mathrm{T}}$，行列式为 $\pm1$，行列向量组都是标准正交基；正交变换保持长度、内积、距离与夹角。
:::

## 二、矩阵的特征值与特征向量

### 1. 定义

设 $A$ 为 $n$ 阶方阵。若存在数 $\lambda$ 与非零 $n$ 维向量 $x$ 使

$$
Ax=\lambda x,
$$

则称 $\lambda$ 为矩阵 $A$ 的特征值，$x$ 为对应于特征值 $\lambda$ 的特征向量。特征值问题只针对方阵；特征向量必须是非零向量；特征值可以为 $0$；特征向量同时依赖于矩阵 $A$ 与特征值 $\lambda$。

几何上，$Ax$ 一般与 $x$ 长度、方向都不同；若 $Ax=\lambda x$，则线性变换 $A$ 把 $x$ 映到同一直线上的向量，$\lambda>0$ 保持方向，$\lambda<0$ 反向，$|\lambda|$ 起伸缩作用。课件用矩阵 $A=\begin{pmatrix}3&-2\\ 1&0\end{pmatrix}$ 说明这一现象：取 $u=(-1,1)^{\mathrm{T}}$，$Au=(-5,-1)^{\mathrm{T}}$ 与 $u$ 方向不同；取 $v=(2,1)^{\mathrm{T}}$，则 $Av=(4,2)^{\mathrm{T}}=2v$，$v$ 的方向保持不变而长度变为 $2$ 倍，$v$ 是特征值 $2$ 对应的特征向量。

### 2. 特征方程与求法

由 $Ax=\lambda x=\lambda Ex$ 得 $(A-\lambda E)x=0$。该齐次方程组有非零解当且仅当系数行列式为零：

$$
\det(A-\lambda E)=0.
$$

多项式 $f(\lambda)=\det(A-\lambda E)$ 称为 $A$ 的特征多项式，方程 $\det(A-\lambda E)=0$ 称为特征方程。$n$ 阶矩阵的特征多项式是关于 $\lambda$ 的 $n$ 次多项式，在复数域内恰有 $n$ 个根（重根按重数计算）；这些根就是 $A$ 的全部特征值。对每个特征值 $\lambda_i$，方程组 $(A-\lambda_iE)x=0$ 的非零解就是对应于 $\lambda_i$ 的全部特征向量。

::: {.method title="求特征值与特征向量的步骤"}
1. 写出特征多项式 $f(\lambda)=\det(A-\lambda E)$ 并因式分解；解特征方程 $f(\lambda)=0$ 得全部特征值（含重根）。
2. 对每个特征值 $\lambda_i$，写出矩阵 $A-\lambda_iE$。
3. 对 $A-\lambda_iE$ 作初等行变换，求齐次方程组 $(A-\lambda_iE)x=0$ 的基础解系 $p_1,\ldots,p_s$。
4. 对应于 $\lambda_i$ 的全部特征向量为 $k_1p_1+\cdots+k_sp_s$，其中 $k_1,\ldots,k_s$ 不全为零。
5. 对重根逐个处理：若 $\lambda_i$ 是 $m$ 重根，对应特征向量空间维数可能小于 $m$，以基础解系的实际个数为准。
:::

对角矩阵、上三角矩阵、下三角矩阵的特征值就是主对角线上的元素：因为 $\det(A-\lambda E)$ 是主对角线元素 $(a_{11}-\lambda)\cdots(a_{nn}-\lambda)$ 的乘积，无需展开即可读出全部特征值。

::: {.note title="延伸说明：特征值的常用校验"}
对 $n$ 阶矩阵 $A$，若 $\lambda_1,\ldots,\lambda_n$ 为其全部特征值（按重数计），则 $\sum_{i=1}^n\lambda_i=\operatorname{tr}(A)$（对角线元素之和），$\prod_{i=1}^n\lambda_i=\det A$。因此 $0$ 是 $A$ 的特征值当且仅当 $A$ 不可逆。求出特征值后用迹与行列式校验，可快速发现因式分解或符号错误。此外，若 $\lambda$ 是 $A$ 的特征值、$x$ 是对应特征向量，则 $\lambda^k$ 是 $A^k$ 的特征值，对应特征向量仍为 $x$。
:::

## 例题精讲

::: {.example title="例 12.1 补充向量使两两正交"}
已知在 $\mathbb{R}^3$ 中 $a_1=(1,1,1)^{\mathrm{T}}$，$a_2=(1,-2,1)^{\mathrm{T}}$ 正交，求一个非零向量 $a_3$，使 $a_1,a_2,a_3$ 两两正交。

解：设 $a_3=(x_1,x_2,x_3)^{\mathrm{T}}$。由 $a_1\perp a_3$、$a_2\perp a_3$ 得齐次方程组

$$
\begin{cases}
x_1+x_2+x_3=0,\\
x_1-2x_2+x_3=0.
\end{cases}
$$

两式相减得 $-3x_2=0$，所以 $x_2=0$，$x_1=-x_3$。取 $x_3=1$，得

$$
a_3=(-1,0,1)^{\mathrm{T}},
$$

它满足 $(a_1,a_3)=0$、$(a_2,a_3)=0$ 且非零。再单位化即可得到 $\mathbb{R}^3$ 的一个标准正交基。
:::

::: {.example title="例 12.2 施密特正交化与单位化"}
设 $a_1=(1,2,-1)^{\mathrm{T}}$，$a_2=(-1,3,1)^{\mathrm{T}}$，$a_3=(4,-1,0)^{\mathrm{T}}$，试用施密特正交化过程把这组向量化为标准正交组。

解：第一步正交化。

取 $\beta_1=a_1=(1,2,-1)^{\mathrm{T}}$。计算 $(a_2,\beta_1)=-1+6-1=4$，$(\beta_1,\beta_1)=6$，所以

$$
\beta_2'=a_2-\frac{4}{6}\beta_1
=(-1,3,1)^{\mathrm{T}}-\frac23(1,2,-1)^{\mathrm{T}}
=\frac53(-1,1,1)^{\mathrm{T}}.
$$

取 $\beta_2=(-1,1,1)^{\mathrm{T}}$。再计算 $(a_3,\beta_1)=4-2+0=2$，$(a_3,\beta_2)=-4-1+0=-5$，$(\beta_2,\beta_2)=3$，所以

$$
\beta_3'=a_3-\frac{2}{6}\beta_1-\frac{-5}{3}\beta_2
=\frac{2}{3}(1,0,1)^{\mathrm{T}},
$$

取 $\beta_3=(1,0,1)^{\mathrm{T}}$。于是 $\beta_1=(1,2,-1)^{\mathrm{T}}$，$\beta_2=(-1,1,1)^{\mathrm{T}}$，$\beta_3=(1,0,1)^{\mathrm{T}}$ 两两正交。

第二步单位化：

$$
e_1=\frac{1}{\sqrt6}\begin{pmatrix}1\\ 2\\ -1\end{pmatrix},\quad
e_2=\frac{1}{\sqrt3}\begin{pmatrix}-1\\ 1\\ 1\end{pmatrix},\quad
e_3=\frac{1}{\sqrt2}\begin{pmatrix}1\\ 0\\ 1\end{pmatrix}.
$$

则 $e_1,e_2,e_3$ 是标准正交组，构成 $\mathbb{R}^3$ 的标准正交基。
:::

::: {.example title="例 12.3 二阶矩阵的特征值与特征向量"}
求 $A=\begin{pmatrix}3&-1\\ -1&3\end{pmatrix}$ 的特征值与特征向量。

解：特征多项式

$$
|A-\lambda E|=\begin{vmatrix}3-\lambda&-1\\ -1&3-\lambda\end{vmatrix}
=(3-\lambda)^2-1=\lambda^2-6\lambda+8=(\lambda-2)(\lambda-4),
$$

所以特征值 $\lambda_1=2,\lambda_2=4$。

当 $\lambda_1=2$ 时，

$$
A-2E=\begin{pmatrix}1&-1\\ -1&1\end{pmatrix}\xrightarrow{r}\begin{pmatrix}1&-1\\ 0&0\end{pmatrix},
$$

基础解系 $p_1=(1,1)^{\mathrm{T}}$，全部特征向量为 $k_1p_1\ (k_1\neq0)$。

当 $\lambda_2=4$ 时，

$$
A-4E=\begin{pmatrix}-1&-1\\ -1&-1\end{pmatrix}\xrightarrow{r}\begin{pmatrix}1&1\\ 0&0\end{pmatrix},
$$

基础解系 $p_2=(-1,1)^{\mathrm{T}}$，全部特征向量为 $k_2p_2\ (k_2\neq0)$。
:::

::: {.example title="例 12.4 含重根的三阶矩阵的特征值与特征向量"}
求 $A=\begin{pmatrix}-2&1&1\\ 0&2&0\\ -4&1&3\end{pmatrix}$ 的特征值与特征向量。

解：按第 $2$ 行展开特征多项式：

$$
|A-\lambda E|=\begin{vmatrix}-2-\lambda&1&1\\ 0&2-\lambda&0\\ -4&1&3-\lambda\end{vmatrix}
=(2-\lambda)\begin{vmatrix}-2-\lambda&1\\ -4&3-\lambda\end{vmatrix}
=(2-\lambda)\bigl[(-2-\lambda)(3-\lambda)+4\bigr].
$$

化简方括号内：$(-2-\lambda)(3-\lambda)+4=\lambda^2-\lambda-6+4=\lambda^2-\lambda-2=(\lambda-2)(\lambda+1)$。因此

$$
|A-\lambda E|=(2-\lambda)(\lambda-2)(\lambda+1)= (2-\lambda)^2(-1-\lambda),
$$

特征值为 $\lambda_1=-1$，$\lambda_2=\lambda_3=2$。

当 $\lambda_1=-1$ 时，

$$
A+E=\begin{pmatrix}-1&1&1\\ 0&3&0\\ -4&1&4\end{pmatrix}
\xrightarrow{r}\begin{pmatrix}1&0&-1\\ 0&1&0\\ 0&0&0\end{pmatrix},
$$

基础解系 $p_1=(1,0,1)^{\mathrm{T}}$，全部特征向量为 $k_1p_1\ (k_1\neq0)$。

当 $\lambda_2=\lambda_3=2$ 时，

$$
A-2E=\begin{pmatrix}-4&1&1\\ 0&0&0\\ -4&1&1\end{pmatrix}
\xrightarrow{r}\begin{pmatrix}-4&1&1\\ 0&0&0\\ 0&0&0\end{pmatrix},
$$

即 $-4x_1+x_2+x_3=0$，$x_2=4x_1-x_3$。取 $(x_1,x_3)=(1,0)$ 得 $p_2=(1,4,0)^{\mathrm{T}}$；取 $(x_1,x_3)=(0,1)$ 得 $p_3=(0,-1,1)^{\mathrm{T}}$。基础解系可取 $p_2=(1,4,0)^{\mathrm{T}}$、$p_3=(1,0,4)^{\mathrm{T}}$（两者相差一个线性组合，均线性无关）。全部特征向量为 $k_2p_2+k_3p_3\ (k_2,k_3$ 不全为零$)$。
:::

::: {.example title="例 12.5 补出两个两两正交的向量"}
已知 $a_1=(1,1,1)^{\mathrm{T}}$，求非零向量 $a_2,a_3$，使 $a_1,a_2,a_3$ 两两正交。

解：与 $a_1$ 正交的向量满足 $x_1+x_2+x_3=0$，取基础解系

$$
\xi_1=(-1,1,0)^{\mathrm{T}},\qquad \xi_2=(-1,0,1)^{\mathrm{T}}.
$$

令 $a_2=\xi_1=(-1,1,0)^{\mathrm{T}}$，再把 $\xi_2$ 对 $a_2$ 正交化：

$$
a_3=\xi_2-\frac{(\xi_2,a_2)}{(a_2,a_2)}a_2
=\begin{pmatrix}-1\\ 0\\ 1\end{pmatrix}-\frac{1}{2}\begin{pmatrix}-1\\ 1\\ 0\end{pmatrix}
=\begin{pmatrix}-\frac12\\ -\frac12\\ 1\end{pmatrix}.
$$

验证：$(a_1,a_2)=0$，$(a_1,a_3)=0$，$(a_2,a_3)=\frac12-\frac12=0$，且 $a_2,a_3$ 均非零。
:::

::: {.example title="例 12.6 四阶正交矩阵与标准正交基"}
验证

$$
P=\begin{pmatrix}
\frac1{\sqrt2}&\frac1{\sqrt2}&0&0\\
\frac1{\sqrt2}&-\frac1{\sqrt2}&0&0\\
0&0&\frac1{\sqrt2}&\frac1{\sqrt2}\\
0&0&\frac1{\sqrt2}&-\frac1{\sqrt2}
\end{pmatrix}
$$

为正交矩阵，并写出其列向量组。

解：记 $H=\frac1{\sqrt2}\begin{pmatrix}1&1\\ 1&-1\end{pmatrix}$，则 $P=\begin{pmatrix}H&O\\ O&H\end{pmatrix}$，且 $H^{\mathrm{T}}H=E_2$，所以

$$
P^{\mathrm{T}}P=\begin{pmatrix}H^{\mathrm{T}}H&O\\ O&H^{\mathrm{T}}H\end{pmatrix}=E_4,
$$

故 $P$ 为正交矩阵。其四个列向量为

$$
e_1=\frac1{\sqrt2}\begin{pmatrix}1\\ 1\\ 0\\ 0\end{pmatrix},\quad
e_2=\frac1{\sqrt2}\begin{pmatrix}1\\ -1\\ 0\\ 0\end{pmatrix},\quad
e_3=\frac1{\sqrt2}\begin{pmatrix}0\\ 0\\ 1\\ 1\end{pmatrix},\quad
e_4=\frac1{\sqrt2}\begin{pmatrix}0\\ 0\\ 1\\ -1\end{pmatrix},
$$

它们两两正交且都是单位向量，构成 $\mathbb{R}^4$ 的一个标准正交基。
:::

## 易错提醒

::: {.caution title="易错提醒"}
- 内积 $(x,y)=x^{\mathrm{T}}y$ 是数；$xy^{\mathrm{T}}$ 是 $n$ 阶矩阵，不能混为一谈。夹角公式要求 $x,y$ 都非零。
- 正交向量组要求向量两两正交且都非零；零向量与任何向量正交，含零向量的向量组不能作为正交基。
- 施密特正交化时，每个 $\beta_k$ 减去的是 $\alpha_k$（不是 $\beta_{k-1}$）在所有已得正交向量 $\beta_1,\ldots,\beta_{k-1}$ 上的投影；分母用 $\|\beta_j\|^2$。
- 特征向量必须是非零向量；求特征向量时对应齐次方程组的基础解系向量本身非零，任意非零线性组合仍是特征向量，零组合要排除。
- 特征方程 $\det(A-\lambda E)=0$ 与 $\det(\lambda E-A)=0$ 的根相同，但特征多项式可能相差符号因子，因式分解时保持一致。
- 特征值是特征方程的根，需逐个代回原矩阵解 $(A-\lambda E)x=0$；不要用其他特征值的方程求错特征向量。
- 对角矩阵、三角矩阵的特征值直接读主对角线，但特征向量不能直接读主对角线；仍须解 $(A-\lambda E)x=0$。
:::

## 本讲自测

1. 设 $x=(1,2,2)^{\mathrm{T}}$，$y=(2,1,-2)^{\mathrm{T}}$，求 $(x,y)$、$\|x\|$、$\|y\|$ 及 $x,y$ 的夹角。
2. 判断对错：正交矩阵 $A$ 满足 $A^{-1}=A^{\mathrm{T}}$ 且 $|A|=\pm1$；两个同阶正交矩阵的乘积仍为正交矩阵；正交变换保持向量长度。
3. 对 $a_1=(1,1,0)^{\mathrm{T}}$，$a_2=(1,0,1)^{\mathrm{T}}$ 作施密特正交化并单位化。
4. 求 $A=\begin{pmatrix}4&1\\ 2&3\end{pmatrix}$ 的特征值与特征向量。
5. 求 $A=\begin{pmatrix}2&1&0\\ 0&2&0\\ 0&0&-1\end{pmatrix}$ 的全部特征值。
6. 判断对错：若 $p$ 是 $A$ 对应于 $\lambda$ 的特征向量，则 $2p$ 也是；零向量是任意矩阵的特征向量；正交向量组一定线性无关。

## 参考答案与提示

1. $(x,y)=1\cdot2+2\cdot1+2\cdot(-2)=0$，所以 $x\perp y$，$\|x\|=\sqrt{1+4+4}=3$，$\|y\|=\sqrt{4+1+4}=3$，夹角为 $\pi/2$。
2. 三句都正确。$A^{\mathrm{T}}A=E$ 给出 $A^{-1}=A^{\mathrm{T}}$，取行列式得 $|A|^2=1$，故 $|A|=\pm1$；$(AB)^{\mathrm{T}}(AB)=B^{\mathrm{T}}A^{\mathrm{T}}AB=B^{\mathrm{T}}B=E$；$\|Ax\|^2=x^{\mathrm{T}}A^{\mathrm{T}}Ax=\|x\|^2$。
3. $\beta_1=a_1=(1,1,0)^{\mathrm{T}}$，$(\beta_1,\beta_1)=2$，$(a_2,\beta_1)=1$，$\beta_2=a_2-\frac12\beta_1=(\frac12,-\frac12,1)^{\mathrm{T}}$。取 $\beta_2=(1,-1,2)^{\mathrm{T}}$ 亦可；单位化 $e_1=\frac{1}{\sqrt2}(1,1,0)^{\mathrm{T}}$，$e_2=\frac{1}{\sqrt6}(1,-1,2)^{\mathrm{T}}$。
4. 特征多项式 $\lambda^2-7\lambda+10=(\lambda-2)(\lambda-5)$，$\lambda_1=2,\lambda_2=5$。对 $\lambda=2$，$p_1=(1,-2)^{\mathrm{T}}$；对 $\lambda=5$，$p_2=(1,1)^{\mathrm{T}}$。特征向量分别为 $k_1p_1\ (k_1\neq0)$ 与 $k_2p_2\ (k_2\neq0)$。
5. 上三角矩阵特征值为主对角线元素：$2,2,-1$（$2$ 为二重根）。
6. 第一句正确，特征向量的非零数乘仍为特征向量；第二句错误，特征向量必须非零；第三句正确（正交向量组中的向量均为非零向量）。
