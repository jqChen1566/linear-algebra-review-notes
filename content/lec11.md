# 向量空间与解的结构

> 对应课件：lec11_c4-向量空间与解的结构.pdf  
> 本讲主线：建立基变换公式 $B=AP$ 与坐标变换公式 $y=P^{-1}x$，证明齐次线性方程组解空间的维数为 $n-R(A)$，给出基础解系与非齐次方程组通解的结构，并用解空间证明若干秩的不等式。

## 学习目标

- 理解过渡矩阵的定义，掌握由基 $A$ 到基 $B$ 的过渡矩阵 $P=A^{-1}B$ 及坐标变换公式 $y=P^{-1}x$。
- 理解齐次方程组解空间、基础解系的概念，掌握 $\dim S=n-R(A)$ 与基础解系的求法。
- 掌握非齐次方程组通解“齐次通解加非齐次特解”的结构，能写出完整通解。
- 能利用解空间证明 $AB=O$ 时的秩不等式、同解方程组的秩相等以及 $R(A^{\mathrm{T}}A)=R(A)$。

## 知识地图

过渡矩阵 → 基变换 $B=AP$ → 坐标变换 $y=P^{-1}x$ → 齐次方程组解的性质 → 解空间与基础解系 → 维数公式 $\dim S=n-R(A)$ → 非齐次方程组解的结构 → 通解公式 → 解空间应用。本讲把第 10 讲的基、维数、坐标与第 8 讲方程组解的判定合为一体，完成线性方程组解的结构理论。

## 一、基变换与坐标变换

### 1. 过渡矩阵

设 $V$ 有两个基 $A:\alpha_1,\ldots,\alpha_r$ 与 $B:\beta_1,\ldots,\beta_r$，按列排成矩阵 $A=(\alpha_1,\ldots,\alpha_r)$，$B=(\beta_1,\ldots,\beta_r)$。由于 $B$ 的每个基向量都可由 $A$ 唯一表示，存在 $r$ 阶矩阵 $P$ 使

$$
(\beta_1,\beta_2,\ldots,\beta_r)=(\alpha_1,\alpha_2,\ldots,\alpha_r)P,
$$

即

$$
B=AP.
$$

矩阵 $P$ 称为由基 $A$ 到基 $B$ 的过渡矩阵，$P$ 可逆，且 $P=A^{-1}B$。实际求 $P$ 时对分块矩阵 $(A\mid B)$ 作初等行变换，把左块化为 $E$，右块即为 $P$：

$$
(A\mid B)\xrightarrow{\text{初等行变换}}(E\mid A^{-1}B)=(E\mid P).
$$

### 2. 坐标变换公式

设向量 $c$ 在基 $A$ 下的坐标为 $x=(x_1,\ldots,x_r)^{\mathrm{T}}$，在基 $B$ 下的坐标为 $y=(y_1,\ldots,y_r)^{\mathrm{T}}$，则

$$
c=Ax=By=A(Py).
$$

比较两边得

$$
x=Py,\qquad\text{即}\qquad y=P^{-1}x.
$$

也可把两式统一写成 $B=AP$、$x=Py$、$y=P^{-1}x$。求新坐标时既可用 $y=P^{-1}x$，也可直接解线性方程组 $Py=x$，后者不必显式求逆。

::: {.keypoints title="核心要点"}
- 过渡矩阵由旧基到新基：$B=AP$，$P$ 的第 $j$ 列就是新基第 $j$ 个向量在旧基下的坐标。
- 坐标变换与基变换方向相反：旧坐标 $x=Py$，新坐标 $y=P^{-1}x$。
- $(A\mid B)\to(E\mid P)$ 的前提是 $A$ 为方阵且可逆，即 $A$ 确实是基。
- 基不同，同一向量的坐标不同；基变换公式与坐标变换公式的矩阵互为逆矩阵。
:::

## 二、齐次线性方程组解的结构

### 1. 解空间与基础解系

设 $A$ 为 $m\times n$ 矩阵，齐次线性方程组 $Ax=0$ 的解集记作 $S$。若 $\xi_1,\xi_2$ 是解，则 $A(\xi_1+\xi_2)=A\xi_1+A\xi_2=0$；若 $\xi$ 是解，$k$ 为实数，则 $A(k\xi)=kA\xi=0$。因此 $S$ 对加法与数乘封闭，是 $\mathbb{R}^n$ 的子空间，称为解空间。

若 $Ax=0$ 只有零解，则解空间是零空间，没有基础解系；若有无穷多解，则解空间非零，其基称为该齐次线性方程组的基础解系。设 $\xi_1,\ldots,\xi_t$ 是基础解系，则通解为

$$
x=c_1\xi_1+c_2\xi_2+\cdots+c_t\xi_t,\qquad c_1,\ldots,c_t\in\mathbb{R}.
$$

### 2. 解空间维数公式

::: {.formula title="齐次方程组解空间维数"}
设 $A$ 为 $m\times n$ 矩阵，$R(A)=r$，则 $n$ 元齐次线性方程组 $Ax=0$ 的解空间 $S$ 的维数为

$$
\dim S=n-R(A).
$$

因此基础解系恰含 $n-r$ 个线性无关解，通解含 $n-r$ 个任意常数。当 $r=n$ 时，$\dim S=0$，只有零解；当 $r<n$ 时，有无穷多解。
:::

证明：把 $A$ 化为行最简形，不妨设主元位于前 $r$ 列，行最简形为 $(E_r\mid B)$ 的形式。对应的齐次方程组把前 $r$ 个未知量用后 $n-r$ 个自由未知量表示：

$$
\begin{cases}
x_1=-b_{11}x_{r+1}-\cdots-b_{1,n-r}x_n,\\
x_2=-b_{21}x_{r+1}-\cdots-b_{2,n-r}x_n,\\
\quad\cdots\cdots\\
x_r=-b_{r1}x_{r+1}-\cdots-b_{r,n-r}x_n.
\end{cases}
$$

分别令自由未知量 $(x_{r+1},\ldots,x_n)$ 取 $(1,0,\ldots,0)$、$(0,1,\ldots,0)$、$\ldots$、$(0,0,\ldots,1)$，得到 $n-r$ 个解向量

$$
\xi_j=\begin{pmatrix}-b_{1j}\\ \vdots\\ -b_{rj}\\ \hline 0\\ \vdots\\ 1\\ \vdots\\ 0\end{pmatrix}\quad(j=1,\ldots,n-r),
$$

其中自由变量部分构成单位矩阵，因此 $\xi_1,\ldots,\xi_{n-r}$ 线性无关；任意解都可写成它们的线性组合，故它们构成基础解系，解空间维数为 $n-r$。

::: {.method title="求齐次方程组基础解系的步骤"}
1. 写出系数矩阵 $A$，作初等行变换化为行最简形。
2. 判断 $R(A)$ 与 $n$ 的关系：$R(A)=n$ 时只有零解；$R(A)<n$ 时有基础解系。
3. 确定主元列与自由未知量；自由未知量个数为 $n-R(A)$。
4. 依次令一个自由未知量取 $1$、其余自由未知量取 $0$，由行最简形求出主变量，得到一个基础解向量；共得 $n-R(A)$ 个。
5. 写出通解 $x=c_1\xi_1+\cdots+c_{n-R(A)}\xi_{n-R(A)}$。
:::

## 三、非齐次线性方程组解的结构

设 $Ax=b$ 为非齐次线性方程组，$Ax=0$ 称为它的导出组。非齐次方程组的解具有以下性质：

- 若 $\eta_1,\eta_2$ 都是 $Ax=b$ 的解，则 $\eta_1-\eta_2$ 是导出组 $Ax=0$ 的解。
- 若 $\eta$ 是 $Ax=b$ 的解，$\xi$ 是 $Ax=0$ 的解，则 $\xi+\eta$ 是 $Ax=b$ 的解。

::: {.formula title="非齐次方程组通解结构"}
若 $\eta^{*}$ 是 $Ax=b$ 的一个特解，$\xi_1,\ldots,\xi_{n-r}$ 是导出组 $Ax=0$ 的基础解系，则 $Ax=b$ 的通解为

$$
x=\eta^{*}+c_1\xi_1+\cdots+c_{n-r}\xi_{n-r},\qquad c_1,\ldots,c_{n-r}\in\mathbb{R}.
$$

也就是说，非齐次方程组的通解等于导出组的通解加上非齐次方程组的一个特解。
:::

证明：设 $\gamma$ 是 $Ax=b$ 的任一解，则 $A(\gamma-\eta^{*})=b-b=0$，所以 $\gamma-\eta^{*}$ 是导出组的解，可表示为 $c_1\xi_1+\cdots+c_{n-r}\xi_{n-r}$，于是 $\gamma=\eta^{*}+c_1\xi_1+\cdots+c_{n-r}\xi_{n-r}$；反之，该形式的向量都是 $Ax=b$ 的解。

求 $Ax=b$ 通解的步骤：先对增广矩阵 $(A\mid b)$ 作行变换判断是否有解；有解时化为行最简形，确定主变量与自由未知量；令自由未知量全为 $0$，求出一个特解 $\eta^{*}$；再对导出组（常数项全改为 $0$）求基础解系；最后写出通解。

::: {.example title="例 11.5 求五元齐次方程组的基础解系（课件练习）"}
求齐次线性方程组

$$
\begin{cases}
x_1+2x_2+x_3+x_4+x_5=0,\\
2x_1+4x_2+3x_3+x_4+x_5=0,\\
-x_1-2x_2+x_3+3x_4-3x_5=0,\\
2x_3+5x_4-2x_5=0
\end{cases}
$$

的一个基础解系。

解：对系数矩阵作初等行变换，化为行最简形：

$$
A\xrightarrow{r}
\begin{pmatrix}
1&2&0&0&2\\
0&0&1&0&-1\\
0&0&0&1&0\\
0&0&0&0&0
\end{pmatrix}.
$$

$R(A)=3$，$n=5$，基础解系含 $5-3=2$ 个向量。主元在第 $1,3,4$ 列，自由未知量为 $x_2,x_5$。由行最简形

$$
\begin{cases}
x_1=-2x_2-2x_5,\\
x_3=x_5,\\
x_4=0.
\end{cases}
$$

令 $(x_2,x_5)=(1,0)$ 得 $\xi_1=(-2,1,0,0,0)^{\mathrm{T}}$；令 $(x_2,x_5)=(0,1)$ 得 $\xi_2=(-2,0,1,0,1)^{\mathrm{T}}$。因此基础解系为 $\xi_1,\xi_2$，通解为 $x=c_1\xi_1+c_2\xi_2$。
:::

::: {.example title="例 11.6 求非齐次方程组的全部解（课件练习）"}
求方程组

$$
\begin{cases}
2x_1+x_2-x_3+x_4=1,\\
3x_1-2x_2+x_3-3x_4=4,\\
x_1+4x_2-3x_3+5x_4=-2
\end{cases}
$$

的全部解。

解：对增广矩阵作初等行变换：

$$
(A\mid b)\xrightarrow{r}
\left(\begin{array}{cccc|c}
1&0&-\frac17&-\frac17&\frac67\\
0&1&-\frac57&\frac97&-\frac57\\
0&0&0&0&0
\end{array}\right).
$$

$R(A)=R(A,b)=2<4$，有无穷多解，自由未知量为 $x_3,x_4$。令 $x_3=x_4=0$ 得特解 $\eta=(\frac67,-\frac57,0,0)^{\mathrm{T}}$。导出组的同解方程为

$$
\begin{cases}
x_1=\frac17x_3+\frac17x_4,\\
x_2=\frac57x_3-\frac97x_4.
\end{cases}
$$

为避免分数，取 $(x_3,x_4)=(7,0)$ 得 $\xi_1=(1,5,7,0)^{\mathrm{T}}$；取 $(x_3,x_4)=(0,7)$ 得 $\xi_2=(1,-9,0,7)^{\mathrm{T}}$。原方程组的全部解为

$$
x=\eta+c_1\xi_1+c_2\xi_2
=\begin{pmatrix}\frac67\\ -\frac57\\ 0\\ 0\end{pmatrix}
+c_1\begin{pmatrix}1\\ 5\\ 7\\ 0\end{pmatrix}
+c_2\begin{pmatrix}1\\ -9\\ 0\\ 7\end{pmatrix},\quad c_1,c_2\in\mathbb{R}.
$$
:::

## 易错提醒

::: {.caution title="易错提醒"}
- 过渡矩阵的方向：由基 $A$ 到基 $B$ 是 $B=AP$，$P=A^{-1}B$；坐标变换方向相反，$y=P^{-1}x$，不要把 $P$ 与 $P^{-1}$ 用反。
- $(A\mid B)\to(E\mid P)$ 只能用初等行变换；若 $A$ 不可逆，左块不能化为 $E$，说明 $A$ 不是基。
- 齐次解空间维数是 $n-R(A)$，不是 $R(A)$；基础解系含 $n-R(A)$ 个向量，而不是 $R(A)$ 个。
- 基础解系不唯一，任意 $n-R(A)$ 个线性无关的解都可作为基础解系；通解必须包含全部任意常数。
- 两个非齐次解之和一般不再是 $Ax=b$ 的解，只有差才是齐次解；不要把非齐次解空间当成向量空间。
:::

## 四、解空间理论的应用

### 1. $AB=O$ 的秩不等式

设 $A_{m\times n}$，$B_{n\times s}$ 且 $AB=O$。把 $B$ 按列分块为 $B=(b_1,b_2,\ldots,b_s)$，则 $Ab_j=0\ (j=1,\ldots,s)$，即 $B$ 的每一列都是齐次方程组 $Ax=0$ 的解。因此 $B$ 的列向量组是解空间 $S$ 的一部分，其秩不超过解空间维数：

$$
R(B)\le\dim S=n-R(A)\quad\Longrightarrow\quad R(A)+R(B)\le n.
$$

### 2. 同解方程组的秩相等

若 $n$ 元齐次方程组 $Ax=0$ 与 $Bx=0$ 同解，则它们有相同的解空间 $S$。由维数公式

$$
n-R(A)=\dim S=n-R(B)\quad\Longrightarrow\quad R(A)=R(B).
$$

### 3. $R(A^{\mathrm{T}}A)=R(A)$

设 $A$ 为实矩阵。若 $Ax=0$，则 $A^{\mathrm{T}}Ax=A^{\mathrm{T}}(Ax)=0$；反之，若 $A^{\mathrm{T}}Ax=0$，则

$$
x^{\mathrm{T}}A^{\mathrm{T}}Ax=(Ax)^{\mathrm{T}}(Ax)=\|Ax\|^2=0,
$$

所以 $Ax=0$。因此 $Ax=0$ 与 $A^{\mathrm{T}}Ax=0$ 同解，由同解方程组秩相等得

$$
R(A^{\mathrm{T}}A)=R(A).
$$

这一结论在实数域上成立；复数域上相应结论为 $R(A^{\mathrm{H}}A)=R(A)$。

## 例题精讲

::: {.example title="例 11.1 求过渡矩阵与坐标变换"}
设 $\mathbb{R}^3$ 的两个基为

$$
A:\alpha_1=\begin{pmatrix}1\\ 0\\ 0\end{pmatrix},\ 
\alpha_2=\begin{pmatrix}1\\ 1\\ 0\end{pmatrix},\ 
\alpha_3=\begin{pmatrix}1\\ 1\\ 1\end{pmatrix};
\qquad
B:\beta_1=\begin{pmatrix}1\\ 2\\ 1\end{pmatrix},\ 
\beta_2=\begin{pmatrix}2\\ 3\\ 3\end{pmatrix},\ 
\beta_3=\begin{pmatrix}3\\ 7\\ 1\end{pmatrix}.
$$

(1) 求由基 $A$ 到基 $B$ 的过渡矩阵；(2) 设向量 $c$ 在基 $A$ 下的坐标为 $(-2,1,2)^{\mathrm{T}}$，求 $c$ 在基 $B$ 下的坐标。

解：(1) 对 $(A\mid B)$ 作初等行变换：

$$
(A\mid B)=\left(\begin{array}{ccc|ccc}
1&1&1&1&2&3\\
0&1&1&2&3&7\\
0&0&1&1&3&1
\end{array}\right)
\xrightarrow{r}
\left(\begin{array}{ccc|ccc}
1&0&0&-1&-1&-4\\
0&1&0&1&0&6\\
0&0&1&1&3&1
\end{array}\right).
$$

所以过渡矩阵

$$
P=A^{-1}B=\begin{pmatrix}-1&-1&-4\\ 1&0&6\\ 1&3&1\end{pmatrix}.
$$

(2) 由坐标变换 $y=P^{-1}x$。计算得

$$
P^{-1}=\begin{pmatrix}-18&-11&-6\\ 5&3&2\\ 3&2&1\end{pmatrix},
$$

于是

$$
y=P^{-1}x=\begin{pmatrix}-18&-11&-6\\ 5&3&2\\ 3&2&1\end{pmatrix}
\begin{pmatrix}-2\\ 1\\ 2\end{pmatrix}
=\begin{pmatrix}13\\ -3\\ -2\end{pmatrix}.
$$

即 $c$ 在基 $B$ 下的坐标为 $(13,-3,-2)^{\mathrm{T}}$。
:::

::: {.example title="例 11.2 求齐次方程组的基础解系"}
求齐次线性方程组

$$
\begin{cases}
x_1+2x_2+x_3-2x_4=0,\\
2x_1+3x_2-x_4=0,\\
x_1-x_2-5x_3+7x_4=0
\end{cases}
$$

的一个基础解系。

解：对系数矩阵作初等行变换：

$$
A=\begin{pmatrix}1&2&1&-2\\ 2&3&0&-1\\ 1&-1&-5&7\end{pmatrix}
\xrightarrow{r}
\begin{pmatrix}1&0&-3&4\\ 0&1&2&-3\\ 0&0&0&0\end{pmatrix}.
$$

$R(A)=2<n=4$，基础解系含 $4-2=2$ 个向量。主元在第 $1,2$ 列，自由未知量为 $x_3,x_4$。由行最简形

$$
\begin{cases}
x_1=3x_3-4x_4,\\
x_2=-2x_3+3x_4.
\end{cases}
$$

令 $(x_3,x_4)=(1,0)$ 得 $\xi_1=(3,-2,1,0)^{\mathrm{T}}$；令 $(x_3,x_4)=(0,1)$ 得 $\xi_2=(-4,3,0,1)^{\mathrm{T}}$。因此基础解系为

$$
\xi_1=\begin{pmatrix}3\\ -2\\ 1\\ 0\end{pmatrix},\qquad
\xi_2=\begin{pmatrix}-4\\ 3\\ 0\\ 1\end{pmatrix},
$$

通解为 $x=c_1\xi_1+c_2\xi_2\ (c_1,c_2\in\mathbb{R})$。
:::

::: {.example title="例 11.3 求非齐次方程组的通解"}
求解线性方程组

$$
\begin{cases}
x_1-x_2-x_3+x_4=0,\\
x_1-x_2+x_3-3x_4=1,\\
x_1-x_2-2x_3+3x_4=-\frac12.
\end{cases}
$$

解：对增广矩阵作初等行变换，化为行最简形：

$$
(A\mid b)=\left(\begin{array}{cccc|c}
1&-1&-1&1&0\\
1&-1&1&-3&1\\
1&-1&-2&3&-\frac12
\end{array}\right)
\xrightarrow{r}
\left(\begin{array}{cccc|c}
1&-1&0&-1&\frac12\\
0&0&1&-2&\frac12\\
0&0&0&0&0
\end{array}\right).
$$

$R(A)=R(A,b)=2<n=4$，方程组有无穷多解，自由未知量为 $x_2,x_4$。令 $x_2=x_4=0$，得特解

$$
\eta^{*}=\begin{pmatrix}\frac12\\ 0\\ \frac12\\ 0\end{pmatrix}.
$$

导出组的行最简形为 $\left(\begin{array}{cccc|c}1&-1&0&-1&0\\ 0&0&1&-2&0\\ 0&0&0&0&0\end{array}\right)$，即

$$
\begin{cases}
x_1=x_2+x_4,\\
x_3=2x_4.
\end{cases}
$$

令 $(x_2,x_4)=(1,0)$ 得 $\xi_1=(1,1,0,0)^{\mathrm{T}}$；令 $(x_2,x_4)=(0,1)$ 得 $\xi_2=(1,0,2,1)^{\mathrm{T}}$。原方程组通解为

$$
x=\eta^{*}+c_1\xi_1+c_2\xi_2
=\begin{pmatrix}\frac12\\ 0\\ \frac12\\ 0\end{pmatrix}
+c_1\begin{pmatrix}1\\ 1\\ 0\\ 0\end{pmatrix}
+c_2\begin{pmatrix}1\\ 0\\ 2\\ 1\end{pmatrix},
\quad c_1,c_2\in\mathbb{R}.
$$
:::

::: {.example title="例 11.4 证明 $R(A^{\mathrm{T}}A)=R(A)$"}
设 $A$ 为 $m\times n$ 实矩阵，证明 $R(A^{\mathrm{T}}A)=R(A)$。

证明：证明 $Ax=0$ 与 $A^{\mathrm{T}}Ax=0$ 同解。若 $Ax=0$，则 $A^{\mathrm{T}}Ax=A^{\mathrm{T}}0=0$。反之，若 $A^{\mathrm{T}}Ax=0$，则

$$
0=x^{\mathrm{T}}A^{\mathrm{T}}Ax=(Ax)^{\mathrm{T}}(Ax)=\|Ax\|^2,
$$

由实向量长度非负且仅零向量长度为零，得 $Ax=0$。故两个齐次方程组同解，解空间相同。由维数公式

$$
n-R(A)=n-R(A^{\mathrm{T}}A),
$$

所以 $R(A^{\mathrm{T}}A)=R(A)$。
:::

## 本讲自测

1. 设基 $A=(\alpha_1,\alpha_2)$ 与基 $B=(\beta_1,\beta_2)$ 满足 $\beta_1=\alpha_1+\alpha_2$，$\beta_2=\alpha_1-\alpha_2$。向量 $c$ 在基 $A$ 下坐标为 $(3,1)^{\mathrm{T}}$，求 $c$ 在基 $B$ 下的坐标。
2. 设 $A$ 为 $3\times4$ 矩阵，$R(A)=2$，求 $Ax=0$ 的解空间维数与基础解系所含向量个数。
3. 已知 $\eta^{*}$ 是 $Ax=b$ 的一个特解，$\xi_1,\xi_2$ 是导出组的基础解系，写出 $Ax=b$ 的通解。
4. 若 $n$ 元齐次方程组 $Ax=0$ 与 $Bx=0$ 同解，证明 $R(A)=R(B)$。
5. 设 $A_{3\times5}B_{5\times3}=O$，且 $R(A)=2$，求 $R(B)$ 的最大可能值。
6. 判断对错：对任意实矩阵 $A$，$R(A^{\mathrm{T}}A)=R(A)$；坐标变换公式为 $x=P^{-1}y$，其中 $B=AP$。

## 参考答案与提示

1. 过渡矩阵 $P=\begin{pmatrix}1&1\\ 1&-1\end{pmatrix}$，$P^{-1}=\frac12\begin{pmatrix}1&1\\ 1&-1\end{pmatrix}$，$y=P^{-1}x=\frac12\begin{pmatrix}1&1\\ 1&-1\end{pmatrix}\begin{pmatrix}3\\ 1\end{pmatrix}=\begin{pmatrix}2\\ 1\end{pmatrix}$。
2. 解空间维数为 $4-2=2$，基础解系含 $2$ 个向量。
3. 通解为 $x=\eta^{*}+c_1\xi_1+c_2\xi_2$，$c_1,c_2\in\mathbb{R}$。
4. 同解则解空间相同，$\dim S=n-R(A)=n-R(B)$，所以 $R(A)=R(B)$。
5. 由 $R(A)+R(B)\le n=5$ 得 $R(B)\le3$，又 $R(B)\le\min(5,3)=3$，最大可能值为 $3$。
6. 第一句正确（实矩阵）；第二句错误，正确关系为 $x=Py$ 与 $y=P^{-1}x$（其中 $B=AP$）。
