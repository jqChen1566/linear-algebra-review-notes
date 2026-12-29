# 附录 高频易错点速查

本附录把十二讲最容易混淆的判定条件、符号与公式集中列出，供考前快速回看。

## 一、按讲次易错点

| 讲次 | 高频易错点 |
|---|---|
| 第 1 讲 | $R(A)$ 只看系数矩阵，$R(A,b)$ 看增广矩阵；行阶梯形用于判定，行最简形用于写通解；自由未知量有 $n-R(A)$ 个 |
| 第 2 讲 | 对角线法则只适用于二、三阶；对换一次变号；上、下三角行列式为主对角线乘积；反对角行列式带 $(-1)^{n(n-1)/2}$ |
| 第 3 讲 | 交换两行变号、某行乘 $k$ 值变 $k$ 倍、倍加不变；拆分行列式一次只拆一行（列）；代数余子式带 $(-1)^{i+j}$ |
| 第 4 讲 | Cramer 法则要求方程个数等于未知量个数；$D=0$ 不能区分无解与无穷多解；$D_j$ 替换的是第 $j$ 列 |
| 第 5 讲 | 矩阵乘法要求维数相容且不交换；$AB=O$ 不能推出因子为零；$(AB)^{\mathrm{T}}=B^{\mathrm{T}}A^{\mathrm{T}}$；$|kA|=k^n|A|$ |
| 第 6 讲 | 可逆 $\iff|A|\neq0$；伴随矩阵是代数余子式矩阵的转置；$(AB)^{-1}=B^{-1}A^{-1}$；$(A+B)^{-1}$ 无加法公式 |
| 第 7 讲 | $(A\mid E)\to(E\mid A^{-1})$ 只用行变换；$AX=B$ 解为 $A^{-1}B$，$XA=C$ 解为 $CA^{-1}$；分块转置子块自身也要转置 |
| 第 8 讲 | 无解 $\iff R(A)<R(A,b)$；无穷多解 $\iff R(A)=R(A,b)<n$；参数主元不能直接除；$AX=B$ 有解 $\iff R(A)=R(A,B)$ |
| 第 9 讲 | 向量按列排矩阵；相关 $\iff R(A)<$ 向量个数；两组等价要求 $R(A)=R(B)=R(A,B)$；部分相关则整体相关 |
| 第 10 讲 | 最大无关组取原矩阵的主元列；行秩等于列秩；$R(AB)\le\min\{R(A),R(B)\}$；$AB=O\Rightarrow R(A)+R(B)\le n$ |
| 第 11 讲 | $B=AP$、$x=Py$、$y=P^{-1}x$；$\dim S=n-R(A)$；非齐次通解 $=$ 特解 $+$ 导出组通解；实矩阵 $R(A^{\mathrm{T}}A)=R(A)$ |
| 第 12 讲 | 内积 $x^{\mathrm{T}}y$ 是数；正交向量组非零且线性无关；施密特正交化分母为 $\|\beta_j\|^2$；特征向量非零；$\sum\lambda_i=\operatorname{tr}(A)$，$\prod\lambda_i=|A|$ |
| 第 13 讲 | 不同特征值的特征向量线性无关；同一重特征值要有 $k$ 个线性无关特征向量需 $R(A-\lambda E)=n-k$；实对称矩阵不同特征值特征向量正交；$P^{-1}AP=\Lambda$ 列与对角元次序一致 |

## 二、核心判定速查

::: {.formula title="必背判定与公式"}
- 可逆：$A$ 可逆 $\iff|A|\neq0\iff R(A)=n\iff A\sim E_n$。
- 方程组：$Ax=b$ 有解 $\iff R(A)=R(A,b)$；唯一解 $\iff R(A)=R(A,b)=n$；无穷多解 $\iff R(A)=R(A,b)<n$。
- 齐次组：$Ax=0$ 只有零解 $\iff R(A)=n$；有非零解 $\iff R(A)<n$；$\dim S=n-R(A)$。
- 向量组：相关 $\iff R(A)<$ 个数；无关 $\iff R(A)=$ 个数；等价 $\iff R(A)=R(B)=R(A,B)$。
- 秩：$R(PAQ)=R(A)$（$P,Q$ 可逆）；$R(AB)\le\min\{R(A),R(B)\}$；$AB=O\Rightarrow R(A)+R(B)\le n$；实矩阵 $R(A^{\mathrm{T}}A)=R(A)$。
- 行列式：$|A^{\mathrm{T}}|=|A|$，$|kA|=k^n|A|$，$|AB|=|A||B|$；$|A^{-1}|=1/|A|$；$AA^{*}=|A|E$。
- Cramer：$D\neq0$ 时 $x_j=D_j/D$；齐次组 $D=0$ 有非零解。
- 范德蒙德：$D_n=\prod_{j<i}(x_i-x_j)$。
- 正交：$Q^{\mathrm{T}}Q=E\iff Q^{-1}=Q^{\mathrm{T}}$，$|Q|=\pm1$；施密特正交化后单位化。
- 特征值：$|A-\lambda E|=0$ 求 $\lambda$；$(A-\lambda E)x=0$ 求特征向量；$\sum\lambda_i=\operatorname{tr}(A)$，$\prod\lambda_i=|A|$；$\varphi(A)$ 的特征值为 $\varphi(\lambda)$，$A^{-1}$ 为 $1/\lambda$，$A^{*}$ 为 $|A|/\lambda$。
- 相似与对角化：$P^{-1}AP=B$；$A$ 可对角化 $\iff$ 有 $n$ 个线性无关特征向量；重根 $\lambda$（$k$ 重）需 $R(A-\lambda E)=n-k$；$A=P\Lambda P^{-1}\Rightarrow A^m=P\Lambda^mP^{-1}$。
- 实对称矩阵：存在正交矩阵 $P$ 使 $P^{\mathrm{T}}AP=P^{-1}AP=\Lambda$；不同特征值的特征向量正交；同一重特征值的特征向量作施密特正交化后全部单位化。
:::
