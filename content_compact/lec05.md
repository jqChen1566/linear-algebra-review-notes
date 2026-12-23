# 矩阵的定义与运算

> 对应课件：lec5_c2-矩阵的定义与运算.pdf  
> 本讲核心：矩阵乘法与线性变换复合、运算律、矩阵幂与多项式、转置、对称与反对称矩阵、方阵行列式。

## 核心知识

矩阵乘法要求左矩阵列数等于右矩阵行数：$A_{m\times s}B_{s\times n}=C_{m\times n}$，其中 $c_{ij}=\sum_{k=1}^{s}a_{ik}b_{kj}$。线性方程组 $Ax=b$ 与线性变换 $y=Ax$ 都用矩阵乘法表示；若 $y=Ax$ 且 $x=Bt$，则 $y=(AB)t$，复合变换的矩阵为 $AB$。

矩阵乘法满足结合律、分配律与数乘结合律，$E_mA=AE_n=A$；数量矩阵 $kE$ 与任意同阶方阵可交换。一般 $AB\neq BA$；$AB=O$ 不能推出 $A=O$ 或 $B=O$；不满足消去律。方阵的幂满足 $A^kA^l=A^{k+l}$、$(A^k)^l=A^{kl}$；仅当 $AB=BA$ 时，二项式展开与 $(AB)^k=A^kB^k$ 才成立。矩阵多项式 $f(A)=a_0E+a_1A+\cdots+a_mA^m$，常数项要补 $E$；例如 $A+AB=A(E+B)$。

转置矩阵 $A^{\mathrm{T}}$ 满足：$(A^{\mathrm{T}})^{\mathrm{T}}=A$，$(A+B)^{\mathrm{T}}=A^{\mathrm{T}}+B^{\mathrm{T}}$，$(\lambda A)^{\mathrm{T}}=\lambda A^{\mathrm{T}}$，$(AB)^{\mathrm{T}}=B^{\mathrm{T}}A^{\mathrm{T}}$。若 $A^{\mathrm{T}}=A$ 称为对称矩阵，若 $A^{\mathrm{T}}=-A$ 称为反对称矩阵，反对称矩阵主对角线元素全为零。

方阵 $A$ 的行列式记作 $|A|$，满足 $|A^{\mathrm{T}}|=|A|$，$|\lambda A|=\lambda^n|A|$，$|AB|=|A||B|=|BA|$。$|A+B|\neq|A|+|B|$。

## 公式与判定

::: {.formula title="矩阵乘法与方阵行列式"}
$$
(AB)_{ij}=\sum_{k=1}^{s}a_{ik}b_{kj},\qquad
(AB)^{\mathrm{T}}=B^{\mathrm{T}}A^{\mathrm{T}},\qquad
|AB|=|A|\,|B|.
$$

$A$ 为 $n$ 阶方阵时 $|\lambda A|=\lambda^n|A|$。$AB=BA$ 时，$(A+B)^2=A^2+2AB+B^2$ 与 $(A+B)(A-B)=A^2-B^2$ 才成立。
:::

## 方法步骤

::: {.method title="矩阵乘法计算要点"}
1. 先检查维数：左矩阵的列数必须等于右矩阵的行数。
2. 确定结果矩阵的维数：行数取左矩阵行数，列数取右矩阵列数。
3. 结果的第 $(i,j)$ 元等于左矩阵第 $i$ 行与右矩阵第 $j$ 列对应相乘再相加。
4. 不要将矩阵乘法与对应元素相乘混淆；涉及乘积的转置时顺序倒过来。
:::

## 典型例题

::: {.example title="例 5 矩阵乘法不可交换且存在零因子"}
设 $A=\begin{pmatrix}-2&4\\ 1&-2\end{pmatrix}$，$B=\begin{pmatrix}2&4\\ -3&-6\end{pmatrix}$，求 $AB$ 与 $BA$。

解：

$$
AB=\begin{pmatrix}-16&-32\\ 8&16\end{pmatrix},\qquad
BA=\begin{pmatrix}0&0\\ 0&0\end{pmatrix}.
$$

$AB\neq BA$ 且 $BA=O$，但 $A,B$ 都不为零矩阵，说明矩阵乘法不可交换且存在零因子。
:::

## 易错提醒

::: {.caution title="易错提醒"}
- 矩阵乘法不满足交换律与消去律；$AB=O$ 不能推出某个因子为零。
- $(AB)^{\mathrm{T}}=B^{\mathrm{T}}A^{\mathrm{T}}$，不要写成 $A^{\mathrm{T}}B^{\mathrm{T}}$。
- $|\lambda A|=\lambda^n|A|$，指数为方阵阶数；$|A+B|\neq|A|+|B|$。
- 矩阵多项式常数项要写 $a_0E$；$A+AB=A(E+B)$，不能写 $A(1+B)$。
- 对称矩阵与反对称矩阵都针对方阵；反对称矩阵主对角线元素为零。
:::
