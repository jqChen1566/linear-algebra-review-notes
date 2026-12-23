# 矩阵的定义与运算

> 对应课件：lec5_c2-矩阵的定义与运算.pdf  
> 本讲主线：建立矩阵乘法的定义与运算规律，理解矩阵乘法与线性变换复合的对应关系，掌握转置、对称矩阵、反对称矩阵以及方阵行列式的性质。

## 学习目标

- 掌握矩阵乘法的定义、维数条件与计算方法，能把线性方程组写成 $Ax=b$。
- 理解矩阵乘法一般不满足交换律与消去律，掌握单位矩阵、矩阵的幂与矩阵多项式的运算。
- 掌握转置矩阵的运算性质，能判断对称矩阵与反对称矩阵。
- 掌握方阵行列式的三条基本性质，能计算含行列式、数乘与乘积的方阵表达式。

## 知识地图

矩阵乘法定义与线性变换复合 → 运算规律（结合律、分配律、不交换、无消去律） → 矩阵的幂与多项式 → 转置与对称性 → 方阵行列式。第 4 讲已给出矩阵、特殊矩阵、加法与数乘；本讲补全矩阵运算的核心部分——乘法，并把它与线性变换复合统一起来。

## 一、矩阵乘法

### 1. 由线性方程组与线性变换引入

线性方程组

$$
\begin{cases}
a_{11}x_1+a_{12}x_2+\cdots+a_{1n}x_n=b_1,\\
a_{21}x_1+a_{22}x_2+\cdots+a_{2n}x_n=b_2,\\
\quad\cdots\cdots\\
a_{m1}x_1+a_{m2}x_2+\cdots+a_{mn}x_n=b_m
\end{cases}
$$

可以写成矩阵形式 $Ax=b$，其中 $A=(a_{ij})_{m\times n}$，$x=(x_1,\ldots,x_n)^{\mathrm{T}}$，$b=(b_1,\ldots,b_m)^{\mathrm{T}}$。$Ax$ 的第 $i$ 个分量是 $A$ 的第 $i$ 行与 $x$ 的内积。

一般地，$m$ 个变量 $y_1,\ldots,y_m$ 与 $n$ 个变量 $x_1,\ldots,x_n$ 之间的线性关系 $y_i=\sum_{j=1}^n a_{ij}x_j$ 可写成 $y=Ax$。若另有 $x=Bt$，则 $y=A(Bt)=(AB)t$，复合线性变换的矩阵正是 $AB$。把 $y_i=\sum_k a_{ik}x_k$ 与 $x_k=\sum_j b_{kj}t_j$ 逐项代入，$t_j$ 的系数为 $\sum_k a_{ik}b_{kj}$，恰好是乘积矩阵 $AB$ 的第 $i$ 行第 $j$ 列元素，这说明矩阵乘法的“行乘列求和”规则与复合映射一致。

### 2. 矩阵乘法的定义

设 $A=(a_{ij})_{m\times s}$，$B=(b_{ij})_{s\times n}$，则 $A$ 与 $B$ 的乘积 $C=AB$ 是一个 $m\times n$ 矩阵，其第 $i$ 行第 $j$ 列元素为

$$
c_{ij}=\sum_{k=1}^{s}a_{ik}b_{kj}=a_{i1}b_{1j}+a_{i2}b_{2j}+\cdots+a_{is}b_{sj}.
$$

矩阵乘法要求左矩阵的列数等于右矩阵的行数；结果矩阵的行数等于左矩阵的行数，列数等于右矩阵的列数，即

$$
A_{m\times s}B_{s\times n}=C_{m\times n}.
$$

::: {.method title="矩阵乘积的计算要点"}
1. 先检查维数：左矩阵列数是否等于右矩阵行数，不等则乘积无定义。
2. 结果矩阵的 $(i,j)$ 元由左矩阵第 $i$ 行与右矩阵第 $j$ 列对应相乘再相加得到。
3. 不要与对应元素相乘混淆；矩阵乘法是“行乘列求和”。
4. 写结果前先确定结果矩阵的维数，再逐行逐列填写。
:::

::: {.keypoints title="核心要点"}
- 矩阵乘法一般不满足交换律：$AB$ 有意义时 $BA$ 未必有意义，即使都有意义也未必相等。
- $AB=O$ 不能推出 $A=O$ 或 $B=O$；$AB=AC$ 且 $A\neq O$ 不能推出 $B=C$。
- 单位矩阵在乘法中起单位作用：$E_mA_{m\times n}=A_{m\times n}E_n=A_{m\times n}$。
- 数量矩阵 $kE$ 与任意同阶方阵可交换，但一般矩阵之间不可随意交换因子顺序。
:::

### 3. 运算规律与矩阵的幂

消去律也不成立。取

$$
A=\begin{pmatrix}1&2\\ 0&3\end{pmatrix},\quad
B=\begin{pmatrix}1&0\\ 0&4\end{pmatrix},\quad
C=\begin{pmatrix}1&1\\ 0&0\end{pmatrix},
$$

则 $AC=BC=\begin{pmatrix}1&1\\ 0&0\end{pmatrix}$，但 $A\neq B$，说明由 $AC=BC$ 且 $C\neq O$ 不能推出 $A=B$。类似地，由 $AB=AC$ 且 $A\neq O$ 也不能推出 $B=C$。

矩阵乘法满足结合律与分配律：

$$
(AB)C=A(BC),\qquad A(B+C)=AB+AC,\qquad (B+C)A=BA+CA,
$$
$$
\lambda(AB)=(\lambda A)B=A(\lambda B).
$$

对 $n$ 阶方阵 $A$，定义 $A^k=\underbrace{AA\cdots A}_{k}$，并约定 $A^0=E$。于是

$$
A^kA^l=A^{k+l},\qquad (A^k)^l=A^{kl}.
$$

但对两个同阶方阵 $A,B$，一般 $(AB)^k\neq A^kB^k$。仅当 $AB=BA$ 时，二项式展开才成立：

$$
(A+B)^2=A^2+2AB+B^2,\qquad (A+B)(A-B)=A^2-B^2,\qquad (AB)^k=A^kB^k.
$$

设 $f(x)=a_0+a_1x+\cdots+a_mx^m$，定义矩阵多项式

$$
f(A)=a_0E+a_1A+a_2A^2+\cdots+a_mA^m.
$$

常数项 $a_0$ 在矩阵多项式中必须写成 $a_0E$，不能写成数 $a_0$。提取矩阵公因式时同样要补单位矩阵，例如 $A+AB=A(E+B)$，不能写成 $A(1+B)$。

## 二、转置矩阵、对称矩阵与反对称矩阵

### 1. 转置矩阵

把 $m\times n$ 矩阵 $A$ 的行与列互换，得到的 $n\times m$ 矩阵称为 $A$ 的转置矩阵，记作 $A^{\mathrm{T}}$。转置满足

$$
(A^{\mathrm{T}})^{\mathrm{T}}=A,\qquad (A+B)^{\mathrm{T}}=A^{\mathrm{T}}+B^{\mathrm{T}},\qquad (\lambda A)^{\mathrm{T}}=\lambda A^{\mathrm{T}},
$$
$$
(AB)^{\mathrm{T}}=B^{\mathrm{T}}A^{\mathrm{T}}.
$$

乘积的转置要“倒序”：先转置右矩阵，再转置左矩阵。可按元素验证：$(AB)^{\mathrm{T}}$ 的 $(i,j)$ 元等于 $(AB)_{ji}=\sum_k a_{jk}b_{ki}$，而 $B^{\mathrm{T}}A^{\mathrm{T}}$ 的 $(i,j)$ 元等于 $\sum_k b_{ki}a_{jk}$，二者相等。

### 2. 对称矩阵与反对称矩阵

设 $A$ 为 $n$ 阶方阵。若 $A^{\mathrm{T}}=A$，即 $a_{ij}=a_{ji}$，称 $A$ 为对称矩阵；若 $A^{\mathrm{T}}=-A$，即 $a_{ij}=-a_{ji}$，称 $A$ 为反对称矩阵。例如

$$
\begin{pmatrix}12&6&1\\ 6&8&0\\ 1&0&6\end{pmatrix}
$$

是对称矩阵，而

$$
\begin{pmatrix}0&-6&1\\ 6&0&7\\ -1&-7&0\end{pmatrix}
$$

是反对称矩阵。反对称矩阵的主对角线元素满足 $a_{ii}=-a_{ii}$，所以全部为零。

## 三、方阵的行列式

由 $n$ 阶方阵 $A$ 的元素按原位置构成的行列式称为方阵 $A$ 的行列式，记作 $|A|$ 或 $\det A$。注意方阵是数表，行列式是一个数，二者不是同一对象；$n$ 阶方阵与它的行列式通过以下性质联系：

::: {.formula title="方阵行列式的运算性质"}
设 $A,B$ 均为 $n$ 阶方阵，$\lambda$ 为数，则

$$
|A^{\mathrm{T}}|=|A|,\qquad |\lambda A|=\lambda^n|A|,\qquad |AB|=|A|\,|B|.
$$

由 $|AB|=|A||B|=|B||A|=|BA|$ 可知，虽然一般 $AB\neq BA$，但 $|AB|=|BA|$。当 $A$ 可逆时，$|A^{-1}|=1/|A|$（第 6 讲）。
:::

$|AB|=|A||B|$ 的证明可用分块行列式说明。以二阶方阵为例，构造四阶行列式

$$
\begin{vmatrix}A&O\\ -E&B\end{vmatrix}=|A||B|.
$$

对前两行作倍加变换，把 $-E$ 消去，再交换列块，可化为 $\begin{vmatrix}O&AB\\ -E&B\end{vmatrix}$，交换两对列各产生一个负号，最终值为 $|AB|$，因此 $|AB|=|A||B|$。一般 $n$ 阶情形同理。

## 易错提醒

::: {.caution title="易错提醒"}
- $|A+B|\neq|A|+|B|$，$|A-B|\neq|A|-|B|$，方阵行列式对加法不分配。
- $|kA|=k^n|A|$，指数 $n$ 是方阵的阶数，不能漏掉。
- 数乘矩阵 $kA$ 是每个元素都乘 $k$；$kE$ 是只有主对角线为 $k$；两者不同。
- 求 $f(A)$ 时代入常数项要乘单位矩阵 $E$，例如 $f(x)=x^2-5x+3$ 对应 $f(A)=A^2-5A+3E$。
:::

## 例题精讲

::: {.example title="例 5.1 矩阵乘法不可交换与零因子"}
设 $A=\begin{pmatrix}-2&4\\ 1&-2\end{pmatrix}$，$B=\begin{pmatrix}2&4\\ -3&-6\end{pmatrix}$，求 $AB$ 与 $BA$。

解：

$$
AB=\begin{pmatrix}-2&4\\ 1&-2\end{pmatrix}\begin{pmatrix}2&4\\ -3&-6\end{pmatrix}
=\begin{pmatrix}-4-12&-8-24\\ 2+6&4+12\end{pmatrix}
=\begin{pmatrix}-16&-32\\ 8&16\end{pmatrix},
$$

$$
BA=\begin{pmatrix}2&4\\ -3&-6\end{pmatrix}\begin{pmatrix}-2&4\\ 1&-2\end{pmatrix}
=\begin{pmatrix}-4+4&8-8\\ 6-6&-12+12\end{pmatrix}
=\begin{pmatrix}0&0\\ 0&0\end{pmatrix}.
$$

这里 $A\neq O$，$B\neq O$，但 $BA=O$，说明矩阵乘法存在零因子，不能由乘积为零推出某个因子为零；同时 $AB\neq BA$，说明矩阵乘法一般不可交换。
:::

::: {.example title="例 5.2 矩阵多项式的计算"}
设 $A=\begin{pmatrix}2&-1\\ -3&3\end{pmatrix}$，$f(x)=x^2-5x+3$，求 $f(A)$。

解：先算 $A^2$：

$$
A^2=\begin{pmatrix}2&-1\\ -3&3\end{pmatrix}\begin{pmatrix}2&-1\\ -3&3\end{pmatrix}
=\begin{pmatrix}4+3&-2-3\\ -6-9&3+9\end{pmatrix}
=\begin{pmatrix}7&-5\\ -15&12\end{pmatrix}.
$$

于是

$$
f(A)=A^2-5A+3E
=\begin{pmatrix}7&-5\\ -15&12\end{pmatrix}
-\begin{pmatrix}10&-5\\ -15&15\end{pmatrix}
+\begin{pmatrix}3&0\\ 0&3\end{pmatrix}
=\begin{pmatrix}0&0\\ 0&0\end{pmatrix}.
$$
:::

::: {.example title="例 5.3 乘积的转置"}
设 $A=\begin{pmatrix}2&0&-1\\ 1&3&2\end{pmatrix}$，$B=\begin{pmatrix}1&7&-1\\ 4&2&3\\ 2&0&1\end{pmatrix}$，求 $(AB)^{\mathrm{T}}$。

解：先求 $AB$：

$$
AB=\begin{pmatrix}2&0&-1\\ 1&3&2\end{pmatrix}\begin{pmatrix}1&7&-1\\ 4&2&3\\ 2&0&1\end{pmatrix}
=\begin{pmatrix}0&14&-3\\ 17&13&10\end{pmatrix},
$$

所以

$$
(AB)^{\mathrm{T}}=\begin{pmatrix}0&17\\ 14&13\\ -3&10\end{pmatrix}.
$$

也可用 $(AB)^{\mathrm{T}}=B^{\mathrm{T}}A^{\mathrm{T}}$ 计算，结果相同。
:::

::: {.example title="例 5.4 对称矩阵与正交性验证"}
设列矩阵 $X=(x_1,x_2,\ldots,x_n)^{\mathrm{T}}$ 满足 $X^{\mathrm{T}}X=1$，$E$ 为 $n$ 阶单位矩阵，$H=E-2XX^{\mathrm{T}}$。证明 $H$ 是对称矩阵，且 $HH^{\mathrm{T}}=E$。

证明：由转置性质，

$$
H^{\mathrm{T}}=(E-2XX^{\mathrm{T}})^{\mathrm{T}}
=E-2(X^{\mathrm{T}})^{\mathrm{T}}X^{\mathrm{T}}
=E-2XX^{\mathrm{T}}=H,
$$

所以 $H$ 是对称矩阵。再由 $H=H^{\mathrm{T}}$ 与 $X^{\mathrm{T}}X=1$，

$$
\begin{aligned}
HH^{\mathrm{T}}&=H^2=(E-2XX^{\mathrm{T}})^2\\
&=E-4XX^{\mathrm{T}}+4X(X^{\mathrm{T}}X)X^{\mathrm{T}}\\
&=E-4XX^{\mathrm{T}}+4XX^{\mathrm{T}}=E.
\end{aligned}
$$

因此 $H$ 对称且 $HH^{\mathrm{T}}=E$。这是后文 Householder 变换的矩阵形式。
:::

::: {.example title="例 5.5 方阵行列式的综合计算"}
设 $A$ 为三阶方阵，且 $|A|=-2$，求 $\bigl||A|A^2A^{\mathrm{T}}\bigr|$。

解：先把数 $|A|=-2$ 看作数乘因子。由于 $A$ 为三阶方阵，$|\,|A|\cdot A^2A^{\mathrm{T}}|=|A|^3\cdot|A^2A^{\mathrm{T}}|$，而 $|A^2|=|A|^2$，$|A^{\mathrm{T}}|=|A|$，故

$$
\bigl||A|A^2A^{\mathrm{T}}\bigr|
=|A|^3\cdot|A|^2\cdot|A|
=|A|^6=(-2)^6=64.
$$
:::

::: {.example title="例 5.6 矩阵乘法的基本计算与维数判断"}
(1) 矩阵与向量相乘：

$$
\begin{pmatrix}1&2\\ 2&3\end{pmatrix}\begin{pmatrix}2\\ 1\end{pmatrix}
=\begin{pmatrix}4\\ 7\end{pmatrix},\qquad
\begin{pmatrix}1&2\\ 2&3\\ 3&4\end{pmatrix}\begin{pmatrix}2\\ 1\end{pmatrix}
=\begin{pmatrix}4\\ 7\\ 10\end{pmatrix},
$$

$$
\begin{pmatrix}2&1&4\end{pmatrix}\begin{pmatrix}1\\ 2\\ 3\end{pmatrix}
=(16),\qquad
\begin{pmatrix}1&2&3\\ 2&3&6\end{pmatrix}\begin{pmatrix}2\\ 1\end{pmatrix}
\text{ 无意义},
$$

最后一式左矩阵有 $3$ 列、右矩阵只有 $2$ 行，不满足相乘条件。

(2) 计算

$$
\begin{pmatrix}1&0&-1\\ 2&1&0\\ 3&2&-1\end{pmatrix}
\begin{pmatrix}1&0\\ 3&1\\ 0&2\end{pmatrix}
=\begin{pmatrix}1&-2\\ 5&1\\ 9&0\end{pmatrix}.
$$

(3) 设 $A=\begin{pmatrix}2&3\\ 1&-2\\ 3&1\end{pmatrix}$，$B=\begin{pmatrix}1&-2&-3\\ 2&-1&0\end{pmatrix}$，则

$$
AB=\begin{pmatrix}8&-7&-6\\ -3&0&-3\\ 5&-7&-9\end{pmatrix},\qquad
BA=\begin{pmatrix}-9&4\\ 3&8\end{pmatrix}.
$$

$AB$ 为 $3$ 阶方阵，$BA$ 为 $2$ 阶方阵，二者不相等，说明矩阵乘法不满足交换律，且交换次序后结果甚至不同型。

(4) 设 $A=(3,1,0)$，$B=\begin{pmatrix}2&1\\ -4&0\\ -3&5\end{pmatrix}$，则

$$
AB=(2,3),
$$

而 $BA$ 是 $3\times2$ 矩阵乘 $1\times3$ 矩阵，无意义。

(5) 设 $A=\begin{pmatrix}1&1\\ 0&1\end{pmatrix}$，$B=\begin{pmatrix}1&2\\ 0&1\end{pmatrix}$，则

$$
AB=\begin{pmatrix}1&3\\ 0&1\end{pmatrix}=BA,
$$

这对矩阵可交换，但可交换属于特殊情形，不能推广为一般规律。
:::

## 本讲自测

1. 设 $A$ 为五阶方阵，$|A|=-1$，求 $|2A|$ 与 $\bigl||A|A\bigr|$。
2. 设 $E$ 为四阶单位矩阵，$A$ 为四阶方阵且 $|A|=2$，求 $\bigl||A|E\bigr|$。
3. 设 $A=\begin{pmatrix}1&1\\ 0&1\end{pmatrix}$，$B=\begin{pmatrix}1&2\\ 0&1\end{pmatrix}$，求 $AB$ 与 $BA$，并判断 $A,B$ 是否可交换。
4. 判断对错：对同阶方阵 $A,B$，总有 $(AB)^2=A^2B^2$、$(A+B)(A-B)=A^2-B^2$；若 $AB=O$，则 $A=O$ 或 $B=O$。
5. 设 $A=\begin{pmatrix}1&2\\ 3&4\end{pmatrix}$，$B=\begin{pmatrix}0&1\\ 1&0\end{pmatrix}$，求 $(AB)^{\mathrm{T}}$ 并用 $B^{\mathrm{T}}A^{\mathrm{T}}$ 验证。

## 参考答案与提示

1. $|2A|=2^5|A|=32\cdot(-1)=-32$；$\bigl||A|A\bigr|=|-A|=(-1)^5|A|=(-1)(-1)=1$。
2. $|A|=2$，故 $\bigl||A|E\bigr|=|2E|=2^4|E|=16$。
3. $AB=BA=\begin{pmatrix}1&3\\ 0&1\end{pmatrix}$，二者相等，$A$ 与 $B$ 可交换。
4. 三句话均错误。前两式只有在 $AB=BA$ 时成立；第三句由例 5.1 的反例可见不成立。
5. $AB=\begin{pmatrix}2&1\\ 4&3\end{pmatrix}$，所以 $(AB)^{\mathrm{T}}=\begin{pmatrix}2&4\\ 1&3\end{pmatrix}$。又 $B^{\mathrm{T}}=B$，$A^{\mathrm{T}}=\begin{pmatrix}1&3\\ 2&4\end{pmatrix}$，$B^{\mathrm{T}}A^{\mathrm{T}}=\begin{pmatrix}0&1\\ 1&0\end{pmatrix}\begin{pmatrix}1&3\\ 2&4\end{pmatrix}=\begin{pmatrix}2&4\\ 1&3\end{pmatrix}$，验证成立。
