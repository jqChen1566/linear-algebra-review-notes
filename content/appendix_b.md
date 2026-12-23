# 附录B 期末综合自测卷

本卷共 $16$ 题，满分 $100$ 分，建议限时 $120$ 分钟完成。选择题与填空题覆盖基本概念与公式，解答题覆盖消元讨论、逆矩阵、向量组的秩与特征值四大主线。答题时写出关键步骤，做完后再对照“参考答案与提示”检查。

## 一、选择题（每题 5 分，共 30 分）

1. 设 $A$ 为四阶方阵，且 $|A|=2$，则 $|-2A|=$（　　）
   A. $-32$　　B. $32$　　C. $16$　　D. $-16$

2. 设 $A,B$ 均为三阶方阵，$|A|=2$，$|B|=-3$，则 $|2AB|=$（　　）
   A. $48$　　B. $-48$　　C. $-144$　　D. $12$

3. 向量组 $\alpha_1=(1,2,3)^{\mathrm{T}}$，$\alpha_2=(2,4,6)^{\mathrm{T}}$，$\alpha_3=(0,1,1)^{\mathrm{T}}$ 的秩为（　　）
   A. $1$　　B. $2$　　C. $3$　　D. $0$

4. 设四元线性方程组 $Ax=b$ 满足 $R(A)=R(A,b)=2$，则方程组（　　）
   A. 有唯一解　　B. 无解　　C. 有无穷多解　　D. 解的情况不能确定

5. 设三阶矩阵 $A$ 的特征值为 $1,2,-1$，则 $|A|=$（　　）
   A. $2$　　B. $-2$　　C. $0$　　D. $1$

6. 设 $Q$ 为 $n$ 阶正交矩阵，下列一定成立的是（　　）
   A. $Q^{-1}=Q^{\mathrm{T}}$　　B. $|Q|=1$　　C. $Q+E$ 可逆　　D. $Q$ 的特征值全为实数

## 二、填空题（每题 5 分，共 30 分）

7. 排列 $35241$ 的逆序数为 ________。

8. 四阶上三角行列式的主对角线元素依次为 $1,2,3,4$，则该行列式的值为 ________。

9. 设 $A$ 为三阶方阵，且 $|A|=2$，则其伴随矩阵的行列式 $|A^{*}|=$ ________。

10. 设 $\alpha=(1,2,2)^{\mathrm{T}}$，$\beta=(2,1,-2)^{\mathrm{T}}$，则 $(\alpha,\beta)=$ ________，$\alpha$ 与 $\beta$ 的夹角为 ________。

11. 设 $A$ 为 $3\times4$ 矩阵，且 $R(A)=2$，则齐次线性方程组 $Ax=0$ 的解空间维数为 ________。

12. 设 $\alpha_1,\alpha_2$ 线性无关，$\beta=\alpha_1+2\alpha_2$，则 $\beta$ 在基 $\alpha_1,\alpha_2$ 下的坐标为 ________。

## 三、解答题（每题 10 分，共 40 分）

13. 讨论 $\lambda$ 取何值时，线性方程组

$$
\begin{cases}
x_1+x_2+x_3=1,\\
x_1+\lambda x_2+x_3=\lambda,\\
x_1+x_2+\lambda x_3=\lambda^2
\end{cases}
$$

有唯一解、无解、无穷多解？有解时求出其解。

14. 设 $A=\begin{pmatrix}2&2&1\\ 3&1&5\\ 3&2&3\end{pmatrix}$。求 $A^{-1}$，并解方程组 $Ax=(1,0,0)^{\mathrm{T}}$。

15. 设向量组

$$
\alpha_1=\begin{pmatrix}1\\ 0\\ 1\\ 2\end{pmatrix},\quad
\alpha_2=\begin{pmatrix}0\\ 1\\ 1\\ 1\end{pmatrix},\quad
\alpha_3=\begin{pmatrix}1\\ 1\\ 2\\ 3\end{pmatrix},\quad
\alpha_4=\begin{pmatrix}1\\ 1\\ 1\\ 1\end{pmatrix}.
$$

求该向量组的秩和一个最大线性无关组，并把其余向量用最大无关组线性表示。

16. 求矩阵

$$
A=\begin{pmatrix}2&1&1\\ 1&2&1\\ 1&1&2\end{pmatrix}
$$

的全部特征值与特征向量。

## 参考答案与提示

### 一、选择题答案

1. B。$|-2A|=(-2)^4|A|=16\cdot2=32$。
2. B。$|2AB|=2^3|A||B|=8\cdot2\cdot(-3)=-48$。
3. B。$\alpha_2=2\alpha_1$，$\alpha_1,\alpha_3$ 线性无关，故秩为 $2$。
4. C。$R(A)=R(A,b)=2<4$，方程组有无穷多解，自由未知量有 $4-2=2$ 个。
5. B。$|A|=\lambda_1\lambda_2\lambda_3=1\cdot2\cdot(-1)=-2$。
6. A。正交矩阵定义即 $Q^{\mathrm{T}}Q=E$，故 $Q^{-1}=Q^{\mathrm{T}}$；$|Q|=\pm1$，$Q=-E$ 时 $Q+E=O$ 不可逆，旋转矩阵的特征值可以为复数。

### 二、填空题答案

7. $7$。逐个统计：$3$ 前无比它大的数，$5$ 前无，$2$ 前有 $3,5$ 两个，$4$ 前有 $5$ 一个，$1$ 前有 $3,5,2,4$ 四个，合计 $0+0+2+1+4=7$。
8. $24$。上三角行列式等于主对角线元素之积 $1\cdot2\cdot3\cdot4=24$。
9. $4$。由 $AA^{*}=|A|E$ 取行列式得 $|A||A^{*}|=|A|^3$，故 $|A^{*}|=|A|^2=4$。
10. $0$；$\frac{\pi}{2}$。$(\alpha,\beta)=1\cdot2+2\cdot1+2\cdot(-2)=0$，两向量非零且内积为零，故正交，夹角为 $\frac{\pi}{2}$。
11. $2$。解空间维数为 $n-R(A)=4-2=2$。
12. $(1,2)^{\mathrm{T}}$。由 $\beta=1\cdot\alpha_1+2\cdot\alpha_2$ 直接读出。

### 三、解答题答案与提示

13. 系数行列式

$$
|A|=\begin{vmatrix}1&1&1\\ 1&\lambda&1\\ 1&1&\lambda\end{vmatrix}
\xrightarrow[r_3-r_1]{r_2-r_1}
\begin{vmatrix}1&1&1\\ 0&\lambda-1&0\\ 0&0&\lambda-1\end{vmatrix}
=(\lambda-1)^2.
$$

当 $\lambda\neq1$ 时，$|A|\neq0$，$R(A)=R(A,b)=3$，方程组有唯一解。由第二式减第一式得 $(\lambda-1)x_2=\lambda-1$，故 $x_2=1$；由第三式减第一式得 $(\lambda-1)x_3=\lambda^2-1=(\lambda-1)(\lambda+1)$，故 $x_3=\lambda+1$；代入第一式得 $x_1=1-x_2-x_3=-\lambda-1$。唯一解为 $(-\lambda-1,1,\lambda+1)^{\mathrm{T}}$。

当 $\lambda=1$ 时，三个方程都化为 $x_1+x_2+x_3=1$，$R(A)=R(A,b)=1<3$，方程组有无穷多解。令 $x_2=c_1,x_3=c_2$，通解为

$$
x=\begin{pmatrix}1-c_1-c_2\\ c_1\\ c_2\end{pmatrix}
=\begin{pmatrix}1\\ 0\\ 0\end{pmatrix}
+c_1\begin{pmatrix}-1\\ 1\\ 0\end{pmatrix}
+c_2\begin{pmatrix}-1\\ 0\\ 1\end{pmatrix},\quad c_1,c_2\in\mathbb{R}.
$$

本题不存在无解的参数值。

14. 对 $(A\mid E)$ 作初等行变换：

$$
(A\mid E)=\left(\begin{array}{ccc|ccc}
2&2&1&1&0&0\\
3&1&5&0&1&0\\
3&2&3&0&0&1
\end{array}\right)
\xrightarrow{r}
\left(\begin{array}{ccc|ccc}
1&0&0&-7&-4&9\\
0&1&0&6&3&-7\\
0&0&1&3&2&-4
\end{array}\right).
$$

因此

$$
A^{-1}=\begin{pmatrix}-7&-4&9\\ 6&3&-7\\ 3&2&-4\end{pmatrix}.
$$

方程组 $Ax=(1,0,0)^{\mathrm{T}}$ 的解为

$$
x=A^{-1}\begin{pmatrix}1\\ 0\\ 0\end{pmatrix}
=\begin{pmatrix}-7\\ 6\\ 3\end{pmatrix}.
$$

代回得 $2(-7)+2\cdot6+3=1$，$3(-7)+6+5\cdot3=0$，$3(-7)+2\cdot6+3\cdot3=0$，正确。

15. 把 $\alpha_1,\alpha_2,\alpha_3,\alpha_4$ 按列组成矩阵 $A$，作初等行变换：

$$
A=\begin{pmatrix}
1&0&1&1\\
0&1&1&1\\
1&1&2&1\\
2&1&3&1
\end{pmatrix}
\xrightarrow{r}
\begin{pmatrix}
1&0&1&0\\
0&1&1&0\\
0&0&0&1\\
0&0&0&0
\end{pmatrix}.
$$

非零行有 $3$ 行，故向量组的秩为 $3$；主元位于第 $1,2,4$ 列，所以 $\alpha_1,\alpha_2,\alpha_4$ 是一个最大线性无关组。由行最简形第 $3$ 列 $(1,1,0,0)^{\mathrm{T}}$ 得

$$
\alpha_3=\alpha_1+\alpha_2.
$$

也可直接验证 $\alpha_3=\alpha_1+\alpha_2$，而 $\alpha_1,\alpha_2,\alpha_4$ 线性无关。

16. 特征多项式

$$
|A-\lambda E|=\begin{vmatrix}
2-\lambda&1&1\\
1&2-\lambda&1\\
1&1&2-\lambda
\end{vmatrix}
=(4-\lambda)(1-\lambda)^2,
$$

所以特征值为 $\lambda_1=4$，$\lambda_2=\lambda_3=1$。

当 $\lambda_1=4$ 时，$A-4E=\begin{pmatrix}-2&1&1\\ 1&-2&1\\ 1&1&-2\end{pmatrix}$，行变换得 $x_1=x_2=x_3$，基础解系 $p_1=(1,1,1)^{\mathrm{T}}$，特征向量为 $k_1p_1\ (k_1\neq0)$。

当 $\lambda_2=\lambda_3=1$ 时，$A-E=\begin{pmatrix}1&1&1\\ 1&1&1\\ 1&1&1\end{pmatrix}$，即 $x_1+x_2+x_3=0$。取基础解系

$$
p_2=(1,-1,0)^{\mathrm{T}},\qquad p_3=(1,0,-1)^{\mathrm{T}},
$$

对应特征向量为 $k_2p_2+k_3p_3$，其中 $k_2,k_3$ 不全为零，即 $k_2(1,-1,0)^{\mathrm{T}}+k_3(1,0,-1)^{\mathrm{T}}$。校验：特征值之和 $4+1+1=6=\operatorname{tr}(A)$，特征值之积 $4\cdot1\cdot1=4=|A|$。
