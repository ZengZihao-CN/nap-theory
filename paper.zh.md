# 午睡理论

## 极少数无标号树形贡献几乎全部极小堡垒

**The Nap Theory · A Local Test for Rare Trees Carrying Almost All Minimal Forts**

2026 年 12 月 26 日 · 第三版公开研究稿 · 尚未经同行评议

“午睡理论”是项目发起人为这次研究取的名字。按发起人的说法，他睡午觉的时候，Astra 还在推公式。数学结论及假设见下文定理 1 和定理 2。

## 摘要

将每种 $n$ 点无根无标号树各取一个代表，汇总这些树上的极小堡垒。本文证明，存在 $\eta>0$，使得对所有充分大的 $n$，占比至多为 $e^{-\eta n}$ 的一批树形贡献了至少 $1-e^{-\eta n}$ 比例的极小堡垒。均匀抽取树形时，除去概率随 $n$ 指数衰减的例外，其极小堡垒数比算术平均数小至少一个指数因子。

这批树形可以用一个局部计数条件选出。沿每条边考察切下的五点分支，统计两种指定形状出现次数的差。按树形均匀抽样和按极小堡垒数加权抽样时，这个差除以顶点数分别集中在零和一个严格正的常数附近。证明通过交换同阶分支、对自同构轨道求和并比较两个收敛半径的导数得到。主定理的定性部分只需有根树的指数增长率。

本文另给出平均数 $E_n=C\beta^n(1+O(n^{-1}))$ 的临界点公式，证明平均数与最大值存在指数级差距，并用有理数区间运算给出 $1.09504011<\beta<1.09504013$ 和 $6.8077<C<6.8078$。

**关键词**　零迫，极小堡垒，无标号树，指数偏差，普通生成函数

### Abstract

Take one representative of each unlabelled free tree of order $n$, counting minimal forts as vertex subsets. We give a local criterion for selecting an exponentially small fraction of these trees that together carry all but an exponentially small fraction of the minimal forts. The criterion compares counts of two five-vertex branches at edge cuts. Their signed difference, divided by $n$, concentrates exponentially about zero under the uniform law on tree shapes and about a strictly positive constant under the law weighted by minimal-fort counts. The proof uses an orbit sum and a comparison of derivatives of generating-function radii. We also derive the mean $C\beta^n(1+O(n^{-1}))$ with rational interval certificates for $\beta$ and $C$. Priority for the mean asymptotic and the associated square-root cancellation remains unresolved.

## 主要结果

### 两种抽样方式

树是连通且无环的有限简单图。若 $\varnothing\ne F\subseteq V(T)$ 且每个 $v\notin F$ 在 $F$ 中的邻居数都不等于 $1$，就称 $F$ 为一个堡垒（fort）。若 $F$ 的每个非空真子集都不是堡垒，就称 $F$ 为极小堡垒（minimal fort）。下文将 $F$ 中的点涂黑，其余点涂白。

记 $\mathcal T_n$ 为 $n$ 点无根树的同构类集合，每类选取一棵代表树。令 $f(T)$ 为其极小堡垒数，按实际顶点子集分别计数。记

$$
t_n=|\mathcal T_n|,\qquad
u_n=\sum_{T\in\mathcal T_n} f(T),\qquad
E_n=u_n/t_n,\qquad
M_n=\max_{T\in\mathcal T_n} f(T).
$$

考虑同一树形空间上的两个概率分布

$$
\mathbb P_n(T)=\frac{1}{t_n},\qquad
\mathbb Q_n(T)=\frac{f(T)}{u_n}.
$$

在 $\mathbb P_n$ 下，从所有树形中等概率抽取一棵。在 $\mathbb Q_n$ 下，把每棵代表树上的每个极小堡垒连同所属树形列为一项，等概率抽一项后只看所属树形。

例如，四点路径有两个极小堡垒，三叶星有三个。星形树的三对叶子虽互为对称，仍给出三个不同的顶点子集。因此两种抽法选到三叶星的概率分别为 $1/2$ 和 $3/5$，而 $E_4=5/2$。

### 定理 1　稀有树形主导总数

存在 $\eta>0$ 和 $\mathcal A_n\subseteq\mathcal T_n$，使得对充分大的 $n$，

$$
\boxed{\mathbb P_n(\mathcal A_n)\le e^{-\eta n},\qquad
       \mathbb Q_n(\mathcal T_n\setminus\mathcal A_n)\le e^{-\eta n}.}
$$

等价地，可以选出至多 $e^{-\eta n}t_n$ 种树形，它们合计贡献至少 $(1-e^{-\eta n})u_n$ 个极小堡垒。若 $\mathbf T_n\sim\mathbb P_n$，则

$$
\Pr\!\left(f(\mathbf T_n)\ge E_n e^{-\eta n/2}\right)
\le e^{-\eta n}+e^{-\eta n/2}.
$$

**如何选出这批树形。** 对 $n>10$，逐条考察原树的边，每次只删去当前这条边。若某侧恰有五个顶点，就以该侧原本与被删边关联的端点为根，考察这一侧的有根形状。只对以下两类计分。

| 五点分支 | 从切口端点向下看的形状 | 分值 |
|---|---|---:|
| $T_+$ | 从根沿两条边到达一个分叉点，分叉点再接两片叶子 | $+1$ |
| $T_-$ | 从根向两个方向各延伸一条路径，长度分别为一条边和三条边 | $-1$ |

记全树的总分为 $\Delta(T)$。例如，取一棵有五片叶子的六点星形树，从中心另连一条边到 $T_+$ 或 $T_-$ 的根，得到两种十一点树形。两棵树各有一个五点分支，得分分别为 $+1$ 和 $-1$。由式 (1)，它们的极小堡垒数分别为 $1+\binom52+5\cdot2=21$ 和 $1+\binom52+5\cdot1=16$。若只在这两种树形中抽样，第一种在均匀抽样下的概率为 $1/2$，在按极小堡垒数加权后为 $21/37$。

![两棵十一点树形，共用同一个六点星形骨架。左图的五点分支先走两步再分叉，右图的分支分成长短两臂。](figures/branches.svg)

图 1　灰色六点星形保持不变，虚线表示切边，彩色标出切下的五点分支。左图有 21 个极小堡垒，右图有 16 个。

定理给出这种偏移在全体大树上的定量形式。对任意固定的 $\varepsilon>0$，存在 $c_\varepsilon>0$，使得对充分大的 $n$ 有

$$
\begin{aligned}
\mathbb P_n\!\left(\left|\Delta/n\right|\ge\varepsilon\right)
  &\le e^{-c_\varepsilon n},\\
\mathbb Q_n\!\left(\left|\Delta/n-\mu\right|\ge\varepsilon\right)
  &\le e^{-c_\varepsilon n},
\end{aligned}
$$

其中常数 $\mu>0$ 由第 4.5 节确定。因此任取 $0<\alpha<\mu$，均可用 $\mathcal A_n=\{T:\Delta(T)\ge\alpha n\}$，相应的 $\eta$ 可依赖于 $\alpha$。第 6 节的有理数证书进一步给出 $\mu>1/2500$，故一个具体选择是

$$
\boxed{\mathcal A_n=\{T\in\mathcal T_n:2500\,\Delta(T)\ge n\}.}
$$

计分只用到树形，无需先枚举极小堡垒。定理没有给出指数界开始生效的顶点数，也没有确定典型树形上 $f(T)$ 的精确增长率。

### 定理 2　平均数与最大值的指数级分离

存在常数 $C>0$、$\beta>1$，满足

$$
E_n=C\beta^n\bigl(1+O(n^{-1})\bigr),\qquad
\lim_{n\to\infty}E_n^{1/n}=
\lim_{n\to\infty}\frac{E_{n+1}}{E_n}=\beta .
$$

令 $\psi$ 为 $x^3=x+1$ 的正根。本文解析地证明 $\beta<1.32<\psi$ 及 $E_n/M_n=O((\beta/\psi)^n)$。再用文献 [1] 的定理 1，可得 $(E_n/M_n)^{1/n}\to\beta/\psi$。常数的计算机辅助区间为

$$
\boxed{1.09504011<\beta<1.09504013,\qquad 6.8077<C<6.8078.}
$$

### 已有工作与证明结构

Nguyễn Hoàng Đạt 与 Franklin H. J. Kenter [1，§5.3，问题 2] 询问平均数的增长率及其与最大值的差距。他们在 $10\le n\le20$ 的数据上得到拟合底数 $1.13438$。Cameron 与 Li [2，定理 3.3] 给出了树上极小堡垒的割边判据。Abiad 与 Ghasemi Nezhad [5，定理 4.14] 给出对单棵树精确计数的算法，使用 $O(n)$ 次对 $O(n)$ 位整数的加法和乘法，在单位代价模型下用时和空间均为 $O(n)$。

一条待核的文献线索 [6] 涉及同型均值渐近式与区间 $1.090<\beta<1.101$和从有根树转为无根树时首个平方根项的抵消。相关信息来自搜索摘录的转述。原记录现显示移除公告，原摘要与正文未能独立核验。本文不就定理 2 或抵消方法主张优先权。

Kok [7，定理 1] 研究均匀无标号树中固定图案的出现次数。Wagner [8，§3.1] 讨论有根无标号树的加性参数。本文在有根树上使用的分支计分也是加性参数，其根处增量只在两种五点树上非零。Cai 与 Janson [9，第 2 节] 对条件 Galton–Watson 树的子树数量分别研究了对数的波动和各阶矩的指数增长。Stufler [10，定理 1.2] 证明，均匀抽取有根无标号树再忘掉根，所得分布与均匀无根树分布的全变差距离趋于零。

本文比较同一无根树形空间上的 $\mathbb P_n$ 与 $\mathbb Q_n$。由定理 1，取事件 $\mathcal A_n$ 即得

$$
d_{\mathrm{TV}}(\mathbb P_n,\mathbb Q_n)
=\sup_{\mathcal E\subseteq\mathcal T_n}
 |\mathbb P_n(\mathcal E)-\mathbb Q_n(\mathcal E)|
\ge 1-2e^{-\eta n}.
$$

这一分离来自极小堡垒数对树形的加权。仅有均匀抽样下的图案极限定律，尚不能确定加权后偏移的方向和大小。

第 1 至 3 节给出递推和临界点。第 4 节证明定理 1，关键是证明极小堡垒计数使上述局部统计量产生严格正的线性偏移。第 5 节再用精确去根和奇点转移证明定理 2。第 6 节只为数值范围与具体阈值提供证书。

## 1. 从极小性到四个递推量

### 1.1 树上的局部条件

以下判据即 Cameron 与 Li 的定理 3.3 [2]。这里给出短证，以明确递推所用的边界条件。对非空黑点集 $F$，下列三个条件合起来等价于它是极小堡垒。

1. 每个黑点至多有一个黑邻居。
2. 每个白点有零个或两个黑邻居。
3. 删去任意一条白白边后，所有黑点都在同一侧。

**必要性。** 若某黑点 $v$ 有至少两个黑邻居，考察删点后得到的分支。在原树上，只保留含这些黑邻居的分支中的黑点，并把 $v$ 改为白色。新白点 $v$ 仍有至少两个黑邻居，保留下来的各分支中，只有原本为黑色的邻居接触 $v$。其余分支已全白，得到一个真子堡垒。若某白点有至少三个黑邻居，则只保留其中两个黑邻居所在分支的全部黑点，仍得到真子堡垒。若一条白白边两侧都有黑点，单留任一侧的黑点也成立。三种情形均矛盾。

**充分性。** 第二条已保证 $F$ 是堡垒。设 $\varnothing\ne F'\subsetneq F$ 也是堡垒。取从 $F'$ 中一点通往 $F\setminus F'$ 中一点的路径。由第三条，这条路径上没有白白边。因此路径上必有一对前后相继的原黑点，其中一个保留，一个被删去。若二者直接相邻，被删的黑点由第一条恰有一个保留的黑邻居。若中间隔了一个白点，该白点由第二条恰有一个保留的黑邻居。两种情况均与 $F'$ 为堡垒矛盾。证毕。

### 1.2 有根树的边界状态

对有根无标号树 $T$，用一棵代表树计算下列数量。假想父点在树外，只给根施加边界条件。写 $T_1,\ldots,T_d$ 为根的孩子子树，列表中允许同构的子树重复出现。

| 量 | 所计选法 |
|---|---|
| $a_T$ | 根黑，假想父点也黑，根不能有黑孩子 |
| $b_T$ | 根黑，父点白或不存在，根至多有一个黑孩子 |
| $w_T$ | 根白，假想父点黑，根恰有一个黑孩子 |
| $h_T$ | 没有父点，整棵树上的极小堡垒且根白 |

前三种状态中，若一条白白边的上方已有黑点，它下方的子树只能全白。用 $a_i,b_i,w_i,h_i$ 表示各子树的量，有

$$
\begin{aligned}
a_T &= \prod_i w_i,\\
b_T &= a_T+\sum_i a_i\prod_{j\ne i}w_j,\\
w_T &= \sum_i b_i,\\
h_T &= \sum_i h_i+\sum_{i<j} b_i b_j,\qquad f(T)=b_T+h_T .
\end{aligned} \tag{1}
$$

第一行要求所有孩子都是白点，第二行另计一个黑孩子的可能。第三行中，除唯一黑孩子以外，其余孩子连同各自后代必须全白。第四行中，白根若有两个黑孩子，黑点只能在这两支中。若没有黑孩子，全部黑点必须在同一个白根子树内。空积为 $1$，空和为 $0$，单点树的四个量依次为 $(1,1,0,0)$。

**一个统一上界。** 取 $c=3/2$，令 $n=|T|$。则

$$
a_T,b_T,w_T\le c^{n-1},\qquad a_T+w_T\le c^n. \tag{2}
$$

归纳证明。设孩子的大小为 $n_i$，则 $a_T\le c^{n-1-d}$，而
$w_T\le\sum_i c^{n_i-1}\le d c^{n-1-d}$，因为每个 $n_i-1\le n-1-d$。又 $b_T\le\prod_i(a_i+w_i)\le c^{n-1}$。利用所有非负整数 $j$ 都满足 $j\le c^j$，分别代入 $j=d,d+1$ 即可。该初等不等式可直接检查 $j=0,1,2$，从 $2$ 起用归纳。

## 2. 在无标号树上保留每个实际选法

记 $\mathcal R$ 为全部有根无标号树的同构类。下文没有注明范围的 $\sum_T,\prod_T$ 均遍历 $\mathcal R$，简写 $x_T=z^{|T|}$。采用普通生成函数

$$
R=\sum_T x_T,\qquad
(A,B,W,X)=\sum_T(a_T,b_T,w_T,h_T)x_T.
$$

本节和第 5.1 节的等式先按形式幂级数理解，每个次数只涉及有限多棵树。为处理重复子树，定义四个从重复次数 $k=2$ 开始的修正项

$$
\begin{aligned}
D(z)&=\sum_T\sum_{k\ge2}\frac{x_T^k}{k},&
H(z)&=\sum_T\sum_{k\ge2}\frac{w_T^k x_T^k}{k},\\
J(z)&=\sum_T\sum_{k\ge2}a_T w_T^{k-1} x_T^k,&
K(z)&=\sum_T\sum_{k\ge2} b_T x_T^k.
\end{aligned} \tag{3}
$$

一棵有根树由一个根和一个无序孩子多重集确定。每种孩子树形的重数可以独立取 $0,1,2,\ldots$。由此

$$
R=z\prod_T(1-x_T)^{-1}=z\exp(R+D),\qquad
A=z\prod_T(1-w_T x_T)^{-1}=z\exp(W+H). \tag{4}
$$

第二个乘积是计数的关键。若有 $m$ 个同构的孩子，每个孩子都有 $w_T$ 种内部选法，在给定的树上便有 $w_T^m$ 种选法。对树形求和时，这个重数 $m$ 只出现一次。

若要在这 $m$ 个孩子中指定一个为黑根，其局部因子由 $\sum_{m\ge0}(w_T x_T)^m$ 换成

$$
\sum_{m\ge1}m a_T w_T^{m-1} x_T^m
=\frac{a_T x_T}{(1-w_T x_T)^2}.
$$

除以原来的多重集因子，再对树形求和，得到 $A+J$。同理，在其余分支全白时指定一个黑孩子，会得到 $\sum_T b_T x_T/(1-x_T)=B+K$。所以

$$
B=A(1+J+A),\qquad W=R(B+K). \tag{5}
$$

从而所有主要的加权递推归结为一个标量方程。定义 $\mathcal B(z,y)=y(1+J(z)+y)$，则

$$
\boxed{A=z\exp\!\left(H+R\bigl(\mathcal B(z,A)+K\bigr)\right).} \tag{6}
$$

为处理白根，再定义

$$
S(z)=\sum_{k\ge2}X(z^k),\qquad
P_2(z)=\sum_T \frac{b_T^2 x_T^2}{(1-x_T)^2}.
$$

由式 (1) 的最后一行，

$$
X=R\left(X+S+\frac{(B+K)^2+P_2}{2}\right). \tag{7}
$$

这里指定单个白根子树给出 $X+S$。对两个黑孩子，写 $q_T=b_T x_T/(1-x_T)$。两种不同树形 $T,U$ 贡献 $q_T q_U$，同一树形贡献 $q_T^2$，因为
$(1-x)\sum_{m\ge2}\binom m2 x^m=x^2/(1-x)^2$。相加恰为 $((\sum q_T)^2+\sum q_T^2)/2$。遗漏 $P_2$ 会使有重复分支的树被少算。

## 3. 两个临界点

记 $R,A$ 的收敛半径依次为 $\rho,\lambda$。点号表示 $\dot V(z)=zV'(z)$。先给出纯解析的范围，再做精确数值夹逼。

### 3.1 普通有根树

有根无标号树的数量不超过有序有根树的数量，后者的生成函数是
$P(z)=(1-\sqrt{1-4z})/2$。于是 $\rho\ge1/4$。由式 (4)，在 $0<x<\rho$ 上，

$$
x\le R(x)e^{-R(x)}\le 1/e,
\qquad (1-R)\dot R=R(1+\dot D).
$$

故 $\rho\le1/e$，且 $R(x)<1$。由于 $D(z)=\sum_{k\ge2}R(z^k)/k$ 在 $|z|<\sqrt{\rho}$ 内解析，若 $R(\rho)<1$，隐函数定理会使 $R$ 在 $\rho$ 处解析，与非负系数幂级数的 Pringsheim 定理 [3] 矛盾。这里的边界值由单调收敛给出。故

$$
R(\rho)=1,\qquad \log(1/\rho)=1+D(\rho). \tag{8}
$$

左边严格递减，右边递增，所以正根唯一。

### 3.2 修正项在临界点附近解析

由式 (2)，$\lambda\ge\rho/c>0$。而 $A$ 逐项不小于 $zW$，$W$ 逐项不小于 $zR$，故 $\lambda\le\rho$。注意 $c^2\rho\le 9/(4e)<1$ 且 $2\rho<1$。可取 $r>\rho$ 使得 $c^2r^2<\rho$、$2r^2<\rho$ 且 $cr<1$。

对 $|z|\le r$，式 (3) 的 $H,J$ 用几何级数求和后，绝对值之和可由常数倍的 $\sum_T c^{2|T|} r^{2|T|}=R(c^2 r^2)$ 控制。相同控制适用于 $K,P_2$，因为相应分母一致远离零。由于 $h_T$ 计数的是顶点集的某些子集，每个顶点只有选与不选两种可能，故 $h_T\le 2^{|T|}$。于是涉及 $h_T$ 的级数 $S$ 受常数倍的 $R(2r^2)$ 控制。由一致绝对收敛，$D,H,J,K,S,P_2$ 都在包含闭圆盘 $|z|\le\rho$ 的开域内解析。

### 3.3 加权有根树在更小半径处临界

设

$$
\begin{aligned}
g(z,y)&=1+J(z)+2y,\\
L(z,y)&=1+\dot H+\dot R\bigl(\mathcal B(z,y)+K\bigr)
           +R(y\dot J+\dot K).
\end{aligned}
$$

对式 (6) 取对数再微分，在实轴 $0<z<\lambda$ 上有

$$
(1-R A g(z,A))\dot A=A L(z,A). \tag{9}
$$

右边为正，$\dot A>0$。故 $RAg(z,A)<1$，特别地 $2RA^2<1$。这保证 $\tau=A(\lambda)$ 有限且为正。

若 $\lambda=\rho$，令 $x\uparrow\rho$，由 $R(\rho)=1$ 和修正项非负得

$$
\rho\le \tau e^{-\tau-\tau^2}
\le \tfrac12 e^{-3/4}<\tfrac14 .
$$

中间的最大值在 $\tau=1/2$ 处取得，这与 $\rho\ge1/4$ 矛盾。故 $\lambda<\rho$，式 (6) 右边作为 $z,y$ 的函数在 $(\lambda,\tau)$ 附近解析。若式 (9) 左边的括号在此处非零，隐函数定理又与 Pringsheim 定理矛盾。因此

$$
\boxed{
\begin{aligned}
\log(\tau/\lambda)&=H(\lambda)+R(\lambda)\bigl(\mathcal B(\lambda,\tau)+K(\lambda)\bigr),\\
1&=R(\lambda)\tau\bigl(1+J(\lambda)+2\tau\bigr).
\end{aligned}} \tag{10}
$$

对 $0<x<\rho$ 考察

$$
\ell_x(y)=\log(y/x)-H(x)-R(x)\bigl(y(1+J(x)+y)+K(x)\bigr),
\qquad y>0.
$$

它在两端趋于负无穷，二阶导数是 $-1/y^2-2R(x)<0$，所以有唯一最大点。随 $x$ 增大，最大值严格递减，因为每个固定 $y$ 处都严格递减。式 (10) 等价于 $\max_{y>0}\ell_\lambda(y)=0$ 且最大点为 $\tau$。故临界解唯一。

### 3.4 临界半径比的解析上界

取 $x=0.28$。先由有序树上界得

$$
D(x)\le\frac{P(x^2)}{2(1-x)}<0.07.
$$

若 $\rho\le x$，式 (8) 给出 $1=\rho e^{1+D(\rho)}\le x e^{1.07}<1$，矛盾。故 $\rho>x$。又 $x e^{1/2+0.07}<1/2$，而 $y e^{-y}$ 在 $0<y<1$ 上递增，所以 $R(x)<1/2$。

在式 (3) 中，$w_T x^{|T|}\le x(cx)^{|T|-1}\le x$。由式 (2) 和几何级数，

$$
\begin{aligned}
H(x)&\le\frac{P(c^2 x^2)}{2c^2(1-x)}<0.1,\\
J(x)&\le\frac{P(c^2 x^2)}{c^2(1-x)}<0.2,\\
K(x)&\le\frac{P(c x^2)}{c(1-x)}<0.2 .
\end{aligned}
$$

因此

$$
\ell_{0.28}(0.7)>
\log(5/2)-0.1-\tfrac12\bigl(0.7(1.2+0.7)+0.2\bigr)>0 .
$$

以上对数比较也可用 $\log v\ge 2(q+q^3/3)$ 验证，其中 $v>1$、$q=(v-1)/(v+1)$。由最大值的单调性，

$$
\boxed{0.28<\lambda<\rho\le 1/e,\qquad 1<\rho/\lambda<1.32<\psi.} \tag{11}
$$

## 4. 稀有树形主导总数的证明

### 4.1 用拼接得到两个归一化量的指数阶

先证明

$$
t_n=\rho^{-n}e^{o(n)},\qquad u_n=\lambda^{-n}e^{o(n)}.
\tag{12}
$$

这一步不需要求出无根树生成函数在主奇点的展开。记 $r_n=[z^n]R$、$a_n^\circ=[z^n]A$。对一棵有根树 $L$，记 $[L]$ 为在其根之上添加一个新根所得的树。对任意 $i,j\ge1$，

$$
2r_{i+j+1}\ge r_i r_j,\qquad
2a_{i+j+3}^\circ\ge a_i^\circ a_j^\circ .
$$

第一式把大小为 $i,j$ 的两棵有根树 $L,T$ 接到同一个新根下。第二式将 $[L],[T]$ 接到同一个新根下，由式 (1)，新树的 $a$ 值为 $w_{[L]}w_{[T]}=b_L b_T\ge a_L a_T$。两种构造中，从所得树形可恢复一对无序输入，故每棵输出树形至多被两个有序输入计入。即使输入同构，内部选法的乘积依然正确。

取 $x_n=r_n$、$d=1$，或取 $x_n=a_n^\circ$、$d=3$。两种序列都最终严格为正。对后者，取端点为根的路径即可从式 (1) 看出 $n\ge3$ 时 $a_n^\circ>0$。令 $y_k=x_{k-d}/2$，则对所有充分大的 $p,q$ 有 $y_{p+q}\ge y_p y_q$。为说明极限确实存在，选 $k_0$ 使正性和此不等式在下标至少为 $k_0$ 时成立。固定 $m\ge k_0$，将足够大的 $k$ 写成 $k=jm+b$，其中 $k_0\le b<k_0+m$。于是 $y_k\ge y_m^j y_b$，故

$$
\liminf_{k\to\infty} k^{-1}\log y_k\ge m^{-1}\log y_m .
$$

对 $m$ 取上确界，得上下极限相等。有限平移和常数倍不改变指数增长率，由收敛半径公式得 $r_n^{1/n}\to1/\rho$、$(a_n^\circ)^{1/n}\to1/\lambda$。

每个无根树形给出至少一个、至多 $n$ 个不同的有根树形，且 $a_T\le b_T\le f(T)$，因而

$$
r_n/n\le t_n\le r_n,\qquad
a_n^\circ/n\le u_n\le [z^n](B+X).
$$

在 $z=\lambda$ 处，式 (5) 给出 $B(\lambda)<\infty$，且 $R(\lambda)<1$。将式 (7) 对 $X$ 解出，分母 $1-R$ 在 $|z|\le\lambda$ 无零点，分子由前述收敛级数组成。因此 $X(\lambda)<\infty$，右端至多为 $(B(\lambda)+X(\lambda))\lambda^{-n}$。式 (12) 得证，同时已知 $E_n^{1/n}\to\rho/\lambda$。

### 4.2 两种具有不同边界计数的五点树

在一棵有根树中，每个顶点连同它的全部后代构成一棵有根子树。只在这棵子树恰好等于下列形状时计数，包括子树为整棵树的情形。

- $T_+$ 的根只有一个孩子，该孩子也只有一个孩子，后者再带两片叶子。
- $T_-$ 的根有两个孩子，一个是叶子，另一个是一条三顶点路径的端点，路径沿远离根的方向延伸。

由式 (1) 直接计算，

$$
\begin{array}{c|rrrr}
 &a&b&w&h\\ \hline
T_+&0&2&2&1\\
T_-&0&1&2&1
\end{array}
$$

记 $\sigma(T)$ 为这两种子树出现次数之差，$T_+$ 取正号。两个不同的五点后代子树必然不交，所以 $|\sigma(T)|\le |T|/5$。同时交换所有 $T_+,T_-$ 是一个保持总大小、使 $\sigma$ 变号的对合。另一方面，在一个位置将 $T_-$ 改成 $T_+$，只会增大或保持该处的四个边界计数。式 (1) 都是非负系数多项式，故这个单调性沿祖先一直传递到根。

### 4.3 加权方程

对实参数 $\theta$，把第 2 节求和中的 $x_T$ 换成

$$
x_T(z,\theta)=z^{|T|}\exp(\theta\sigma(T)).
$$

各函数改写为二元函数，如 $R(z,\theta)$、$A(z,\theta)$，在 $\theta=0$ 恢复原函数。重复 $k$ 次时必须使用 $x_T^k$，因此如 $S(z,\theta)=\sum_{k\ge2} X(z^k,k\theta)$。为便于阅读，下列方程暂略自变量。置

$$
d=z^5(e^\theta+e^{-\theta}-2),\qquad
e_*=z^5(2e^\theta+e^{-\theta}-3),\qquad
\overline R=R-d .
$$

完整方程为

$$
\begin{aligned}
\overline R&=z\exp(R+D),\\
A&=z\exp(W+H),\\
B&=A(1+J+A)+e_*,\\
W&=\overline R(B+K)+2d,\\
X&=\overline R\left(X+S+\tfrac12((B+K)^2+P_2)\right)+d .
\end{aligned}\tag{13}
$$

解释这个修正。对根的每个孩子应用加权递推时，所有严格后代处的出现次数已经全部计入。此时根本身尚未计入，未对根赋权的普通多重集因子是 $\overline R$。只有整棵树为 $T_+$ 或 $T_-$ 时才需要校正根权，这时孩子都不足五点。按上表，$R,A,B,W,X$ 分别应加上 $d,0,e_*,2d,d$。这也解释了为何最后两行的乘数须取 $\overline R$。

当 $\theta$ 为零附近的复数时，$|x_T|\le (|z|e^{|\theta|/5})^{|T|}$。沿用第 3.2 节严格的收敛余量，可取 $\epsilon>0$ 使修正级数 $D,H,J,K,S,P_2$ 在 $|z|<\rho+\epsilon$、$|\theta|<\epsilon$ 内联合解析。又因 $\lambda<\rho$，$R$ 在 $(\lambda,0)$ 附近也联合解析。

### 4.4 重复分支的导数符号

我们需要下列符号，其中偏导数在 $(\lambda,0)$ 处求值。

$$
\partial_\theta R=0,\qquad
\partial_\theta H\ge0,\quad \partial_\theta J\ge0,\quad
\partial_\theta K\ge0. \tag{14}
$$

第一个等式由交换对合得到。其余三项要考虑树的自同构。以下说明为什么把同构分支合并后，单调性仍足够推出所需符号。

固定大小，将每棵树中所有 $T_\pm$ 出现位置都压缩成有标记的占位点，得到一棵有根骨架。用任一种形状填回每个位置，都恢复相同的骨架。严格祖先的后代子树大小大于五，位置内部的严格后代大小小于五，因此不会在这些地方额外产生五点出现位置。压缩和回填保持根与占位点的对应，填好后的每个同构也必把这些五点位置映到彼此。固定一个骨架，令 $G$ 为其保持标记的自同构群，位置集合为 $I$。对应的有根树形恰是符号配置 $\varepsilon\in\{-1,1\}^I$ 在 $G$ 作用下的轨道，且 $\sigma=\sum_{i\in I}\varepsilon_i$。

对任一轨道不变且逐坐标非减的函数 $g(\varepsilon)$，有

$$
\sum_{[\varepsilon]} g(\varepsilon)\sigma(\varepsilon)
=\frac1{|G|}\sum_{\pi\in G}
\sum_{\varepsilon:\,\pi\varepsilon=\varepsilon}
g(\varepsilon)\sigma(\varepsilon)\ \ge 0. \tag{15}
$$

等式可直接按稳定子大小计数，每个轨道总权为一。对固定的 $\pi$，不动配置在每个置换循环上取同一符号。将 $\sigma$ 按循环拆成“循环长度乘其符号”之和。对每一个循环，固定其余循环的符号后，把本循环的两种取值配对，所得贡献是循环长度乘 $g(+)-g(-)$，非负。由此得出不等式。

式 (3) 中，对固定的 $k$ 分别取 $g=w_T^k$、$a_T w_T^{k-1}$、$b_T$。由第 4.2 节，这三个函数对每个坐标都是非减的。对 $x_T^k$ 求 $\theta$ 导数在零点引入因子 $k\sigma(T)$，其余数值因子非负。对骨架、大小和 $k$ 求和并利用绝对收敛，即证式 (14)。

### 4.5 两个收敛半径的变化

固定实数 $\theta$，记 $R(z,\theta),A(z,\theta)$ 关于 $z$ 的收敛半径分别为 $\rho(\theta),\lambda(\theta)$。对任一半径 $r(\theta)$，由 $|\sigma|\le n/5$ 逐项比较，

$$
r(0)e^{-|\theta|/5}\le r(\theta)\le r(0)e^{|\theta|/5}.
$$

两者在零点连续。对充分小的实 $\theta$，仍有 $\lambda(\theta)<\rho(\theta)$，且修正级数在两个半径附近均解析。

**普通树形。** 由式 (13)，$\overline R=z\exp(\overline R+D+d)$。实 $\theta$ 下 $d$ 系数非负，$\overline R$ 也有非负系数，半径与 $R$ 相同。与第 3.1 节一样，在半径处 $\overline R=1$，从而

$$
\log(1/\rho(\theta))=1+D(\rho(\theta),\theta)+d(\rho(\theta),\theta).
$$

方程移项后对 $z$ 的偏导在 $(\rho,0)$ 非零，故半径在零点附近实解析。交换对合使 $R(z,\theta)=R(z,-\theta)$，所以

$$
\log\frac{\rho}{\rho(\theta)}=O(\theta^2). \tag{16}
$$

**极小堡垒计数。** 定义

$$
\begin{aligned}
\Phi(z,y,\theta)
={}&\log(y/z)-H-2d\\
&-\overline R\bigl(y(1+J+y)+e_*+K\bigr).
\end{aligned}
$$

按式 (13)，$\Phi(z,A(z,\theta),\theta)=0$。沿正实轴逼近 $\lambda(\theta)$ 时，$A$ 的极限有限。事实上，若 $y\to\infty$，上式中的负二次项会使 $\Phi$ 一致趋于负无穷，因为靠近该半径时 $\overline R$ 有严格正的下界，其他系数有界。记此极限为 $\tau(\theta)$。$A$ 的系数非负，故由 Pringsheim 定理和隐函数定理，在 $(\lambda(\theta),\tau(\theta),\theta)$ 必有 $\Phi=\Phi_y=0$。后一个等式即

$$
1=\overline R\,\tau(\theta)(1+J+2\tau(\theta)).
$$

正根唯一，且随系数连续，故 $\tau(\theta)\to\tau$。令 $r_*=R(\lambda)$、$L_*=L(\lambda,\tau)$。在 $(\lambda,\tau,0)$ 处，$\Phi_z=-L_*/\lambda\ne0$、$\Phi_y=0$、$\Phi_{yy}=-\tau^{-2}-2r_*\ne0$，所以方程组对 $(z,y)$ 的雅可比行列式非零。其临界解在零点附近实解析，且由上述连续性，这个解就是实际半径及边界值。

对临界方程 $\Phi=0$ 求导，其中 $\Phi_y=0$，又 $\partial_\theta d=\partial_\theta\overline R=0$、$\partial_\theta e_*=\lambda^5$。结合式 (14) 得

$$
\begin{aligned}
\mu
&=\left.\frac{d}{d\theta}\log\frac{\lambda}{\lambda(\theta)}
  \right|_{\theta=0}\\
&=\frac{\partial_\theta H+
r_*(\tau\,\partial_\theta J+\partial_\theta K+\lambda^5)}{L_*}
\ \ge\ \frac{r_*\lambda^5}{L_*}>0 .
\end{aligned}\tag{17}
$$

这里三个偏导均在 $(\lambda,0)$ 求值。严格不等式来自 $T_+$ 和 $T_-$ 的 $b$ 值之差。于是 $\log(\lambda/\lambda(\theta))=\mu\theta+O(\theta^2)$。

下面要用到 $B+X$ 在 $z=\lambda(\theta)$ 处的值有限。$B$ 的有限性由式 (13) 直接得到。$\overline R$ 在该点严格小于一，且在闭圆盘上其模不超过此正实值。将式 (13) 最后一行对 $X$ 解出，分母为 $1-\overline R$，其余项在开圆盘内解析并在正实端点有限。由非负系数和单调收敛，$X$ 在该端点也收敛。

### 4.6 从有根计分转到无根树形

对 $n>10$，删去一条边后得到的五点一侧称为五点分支。任意两个不同的五点分支不相交。事实上，它们的并至多有十点，在并之外选一点为根，两个分支便同时成为后代子树。两棵后代子树或不交或包含，而同样大小的不同子树不能真包含。

对任意根 $v$，一个五点分支恰在不包含 $v$ 时成为以切口端点为根的后代子树。至多有一个分支包含 $v$。因此，若 $T_v$ 表示在 $v$ 处设根，

$$
|\Delta(T)-\sigma(T_v)|\le1.
$$

下面对两种计数作同一估计。令 $G_{\mathrm{root}}=B+X$，记 $\mathcal R_n$ 为所有 $n$ 点有根树形。分别按下表选取权重 $w$、总量 $Z_n$、有根生成函数 $F(z,\theta)$、估计所用的正实点 $x(\theta)$ 和中心值 $m$。表中的 $w$ 是整树权重。

| 分布 | $w(T)$ | $Z_n$ | $F(z,\theta)$ | $x(\theta)$ | $m$ |
|---|---:|---:|---|---|---:|
| $\mathbb P_n$ | $1$ | $t_n$ | $R(z,\theta)$ | $\rho(\theta)$ | $0$ |
| $\mathbb Q_n$ | $f(T)$ | $u_n$ | $G_{\mathrm{root}}(z,\theta)$ | $\lambda(\theta)$ | $\mu$ |

两行均满足 $Z_n=x(0)^{-n}e^{o(n)}$、$F(x(\theta),\theta)<\infty$ 以及

$$
\log\frac{x(0)}{x(\theta)}=m\theta+O(\theta^2).
$$

固定 $\varepsilon>0$，令 $\delta\in\{-1,1\}$，取充分小的 $s>0$。若一棵无根树满足 $\delta(\Delta(T)-mn)\ge\varepsilon n$，则它的任一个根都满足 $\delta(\sigma(T_v)-mn)\ge\varepsilon n-1$。每个满足条件的树形至少给有根计数贡献一次完整的 $w(T)$。因此

$$
\begin{aligned}
\sum_{\substack{T\in\mathcal T_n\\
\delta(\Delta(T)-mn)\ge\varepsilon n}} w(T)
&\le e^{s-\delta smn-s\varepsilon n}
\sum_{L\in\mathcal R_n} w(L)e^{\delta s\sigma(L)}\\
&=e^{s-\delta smn-s\varepsilon n}[z^n]F(z,\delta s)\\
&\le e^{s-\delta smn-s\varepsilon n}
F(x(\delta s),\delta s)\, x(\delta s)^{-n}.
\end{aligned}
$$

除以 $Z_n$ 并代入上面的展开，右边至多为

$$
C_{s,\delta}\exp\{n(-s\varepsilon+O(s^2))+o(n)\}.
$$

先对两行和两个符号选同一个足够小的 $s$，使 $O(s^2)$ 的绝对值小于 $s\varepsilon/2$。再令 $n$ 足够大，即可把常数、$o(n)$ 和两个尾部求和的因子吸收到指数界中。两个分布的偏差估计均得证。

取 $0<\alpha<\mu$，令 $\mathcal A_n=\{T:\Delta(T)\ge\alpha n\}$。在第一行用 $\varepsilon=\alpha$，在第二行用 $\varepsilon=\mu-\alpha$，即得定理 1 的两项指数界。此证明只需要 $\mu>0$，取 $\alpha=\mu/2$ 即可。第 6 节另行验证数值选择 $\alpha=1/2500$。

### 4.7 对均匀随机树的含义

在 $\mathcal A_n$ 外，$f$ 对均值的贡献满足

$$
\mathbb E_{\mathbb P_n}\!\left[f(\mathbf T_n)\mathbf 1_{\{\mathbf T_n\notin\mathcal A_n\}}\right]
=E_n\,\mathbb Q_n(\mathcal T_n\setminus\mathcal A_n)
\le E_n e^{-\eta n}.
$$

对上式用 Markov 不等式，再加上 $\mathbb P_n(\mathcal A_n)$，得

$$
\mathbb P_n\!\left(f(\mathbf T_n)\ge E_n e^{-\eta n/2}\right)
\le e^{-\eta n}+e^{-\eta n/2}.
\tag{18}
$$

由式 (12)，记 $\beta=\rho/\lambda>1$，任取 $\max(1,\beta e^{-\eta/2})<b<\beta$，则 $f(\mathbf T_n)>b^n$ 的概率指数级趋于零。至此定理 1 的定性结论全部得证。

## 5. 平均数的精确渐近式

第 4 节的指数估计已经足以证明定理 1。本节证明定理 2，需要精确计算每种无根树形在有根计数中被重复计入的次数。

### 5.1 利用树的中心去根

记无根树的普通生成函数及其加权版本为

$$
T_0(z)=\sum_{n\ge1} t_n z^n,\qquad U(z)=\sum_{n\ge1}u_n z^n.
$$

给一棵无根树选一个顶点作根，得到的不同有根树形数等于顶点在自同构群下的轨道数。一般不能直接除以 $n$。下面使用树的去根恒等式，并对每种树形整体乘上不变量 $f$。

**去根恒等式。** 在每条边中间插入一个点。细分树的中心是一个由所有自同构固定的点，对应原树的中心顶点或中心边。细分树中每个非中心点与它通往中心的第一条边一一对应，这个对应与自同构相容。细分树的点对应原顶点或原边，细分树的边对应一个原顶点及一条关联边，也就是一条定向边。取轨道后得到

$$
1=\#\{\text{顶点轨道}\}+\#\{\text{边轨道}\}
-\#\{\text{定向边轨道}\}.
$$

**沿一条边切开。** 记 $L\star T$ 为连接两棵有根树的根得到的树。按接缝两端的黑白情况分类，

$$
f(L\star T)=h_L+h_T+a_La_T+b_L w_T+w_L b_T. \tag{19}
$$

两端均白时所有黑点只能在一边。均黑时双方都不能再有黑孩子。一黑一白时白端还需要恰好一个黑孩子。这就穷尽了所有情况。

定向边根对应有序对 $(L,T)$，其加权生成函数为 $O=2RX+A^2+2BW$。无向边根对应无序对。对角线 $L=T$ 的贡献须单独保留，令

$$
Y(z)=\sum_T (2h_T+a_T^2+2b_T w_T)x_T^2.
$$

于是无向边根的加权和为 $(O+Y)/2$。即使接缝两侧同构，也要计入整棵树的所有实际堡垒。由去根恒等式与式 (7) 得

$$
\begin{aligned}
U&=B+X-O/2+Y/2\\
 &=B+(1-R)X-A^2/2-BW+Y/2\\
 &=\boxed{B-A^2/2-RB^2/2+Q},\\
Q&=R\left(S+\frac{K^2+P_2}{2}\right)+Y/2.
\end{aligned} \tag{20}
$$

式 (20) 消去了单独的 $X(z)$。在 $Q$ 内，$h_T$ 只以次数至少为 $2|T|$ 的项出现。由式 (2) 和 $h_T\le 2^{|T|}$，对第 3.2 节选取的 $r$，$Y$ 的绝对值由常数倍的 $R(2r^2)+R(c^2r^2)$ 控制。因此 $Y$ 在 $|z|\le\rho$ 的邻域解析，而 $Q$ 在 $|z|<\rho$ 解析。

权重恒为 $1$ 时，同一去根论证给出经典的无根树公式 [4]

$$
T_0=R-\tfrac12 R^2+\tfrac12 R(z^2). \tag{21}
$$

### 5.2 平方根展开与主奇点的唯一性

简记

$$
p=1+\dot D(\rho),\quad r_*=R(\lambda),\quad
g_*=g(\lambda,\tau),\quad L_*=L(\lambda,\tau),
$$

并令

$$
\gamma_0=\sqrt{2p},\qquad
\gamma=\sqrt{\frac{2L_*}{\tau^{-2}+2r_*}}.
$$

所有这些量严格为正。有根树生成函数的局部展开为

$$
\begin{aligned}
R(z)&=1-\gamma_0\sqrt{1-z/\rho}+O(1-z/\rho),\\
A(z)&=\tau-\gamma\sqrt{1-z/\lambda}+O(1-z/\lambda).
\end{aligned} \tag{22}
$$

给出细节以排除可能影响系数的其他分支。对 $A$，在临界点附近取局部对数，写
$F(z,y)=\log(y/z)-H(z)-R(z)(\mathcal B(z,y)+K(z))$。在 $(\lambda,\tau)$ 有

$$
F=F_y=0,\qquad \lambda F_z=-L_*,\qquad F_{yy}=-\tau^{-2}-2r_*.
$$

因 $F_z\ne0$，可先把 $z$ 解析地写成 $y$ 的函数。此时 $1-z/\lambda$ 等于 $(y-\tau)^2$ 乘一个在 $\tau$ 处取值为 $(\tau^{-2}+2r_*)/(2L_*)$ 的解析函数。对非零因子开平方再局部反演，便得到关于 $\sqrt{1-z/\lambda}$ 的收敛幂级数。沿实轴从左侧逼近时 $A$ 递增，故取负号。对 $\log(y/z)-y-D(z)$ 做同样处理即得 $R$ 的展开。

两个幂级数均在各自的闭收敛圆盘上绝对收敛，因为正实端点值有限。$R$ 的一次和二次系数为正，$A$ 的一次、三次、四次系数为正，后者可由式 (1) 的单点树及带一个二点或三点孩子的树看出。由三角不等式的取等条件，在相应收敛圆上除正实点以外，分别有 $|R(z)|<1$ 和 $|A(z)|<\tau$。对 $A$，在这些点

$$
|R(z)A(z)g(z,A(z))|
\le R(\lambda)|A(z)|(1+J(\lambda)+2|A(z)|)<1.
$$

因而各自隐式方程在这些点都能解析延拓。结合局部开方展开和圆周其余部分的紧性，得到奇点分析所需的带缺口圆域，即可在稍大圆盘内避开从正实奇点向右的一小角域。唯一主奇点及后续系数转移的条件由此得到验证 [3]。

### 5.3 去根后的抵消

式 (20) 中 $Q$ 在 $\lambda$ 附近解析。把 $A$ 换成变量 $y$，有恒等式

$$
\partial_y\!\left(\mathcal B-\frac{y^2}{2}-\frac{R\mathcal B^2}{2}\right)
=g(1-R\mathcal B)-y
=\frac{\mathcal B}{y}(1-Ryg).
$$

式 (10) 使这个偏导数在临界点为零。因而仅把式 (22) 的首个平方根项代回去，无法得到无根树的首个非解析项。

利用点导数能直接算出所需系数。将上式与式 (9) 相乘消去 $\dot A$ 的分母，并合并显含 $z$ 的项，得到

$$
\boxed{
\dot U=B(1+\dot H)+\dot R(B^2/2+BK)+RB\dot K+A\dot J+\dot Q .
} \tag{23}
$$

具体地，$\dot A$ 产生的项为 $BL(z,A)$，其余为 $A\dot J(1-RB)-\dot R B^2/2+\dot Q$，相加就是式 (23)。把右侧的 $A$ 换成 $y$、$B$ 换成 $\mathcal B(z,y)$，记所得函数为 $V(z,y)$。再求偏导，

$$
V_y=g L+(1-Ryg)\dot J,\qquad
V_y(\lambda,\tau)=g_*L_*>0.
$$

这个严格正号排除了进一步抵消。普通无根树则由式 (21) 满足
$\dot T_0=R(1+\dot D)+z^2 R'(z^2)$。所以 $\dot U,\dot T_0$ 的平方根系数分别为 $-g_*L_*\gamma$ 和 $-p\gamma_0$。

### 5.4 转移到系数并作比较

在上述缺口域内，局部展开是平方根的收敛幂级数。保留到一次整幂，余项是 $O((1-z/r)^{3/2})$。由标准奇点转移定理 [3，第 VI 章]，平方根系数为 $-d$ 时，主项贡献为 $d\,r^{-n}n^{-3/2}/(2\sqrt\pi)$，余项贡献为 $O(r^{-n}n^{-5/2})$。常数项和一次整幂对足够大的系数没有贡献。由于 $[z^n]\dot U=nu_n$、$[z^n]\dot T_0=nt_n$，得到

$$
\begin{aligned}
u_n&=\frac{g_*L_*\gamma}{2\sqrt\pi}\lambda^{-n}n^{-5/2}
       \bigl(1+O(n^{-1})\bigr),\\
t_n&=\frac{p\gamma_0}{2\sqrt\pi}\rho^{-n}n^{-5/2}
       \bigl(1+O(n^{-1})\bigr).
\end{aligned}
$$

相除得到所求精确渐近式，常数为

$$
\boxed{
\beta=\frac{\rho}{\lambda},\qquad
C=\frac{g_*L_*\gamma}{p\gamma_0},\qquad
C^2=\frac{g_*^2 L_*^3}{(\tau^{-2}+2r_*)p^3}.
} \tag{24}
$$

最后，在路径上，首尾都必须是黑点。由第 1 节的判据，极小堡垒恰由长度为 $1$ 或 $2$ 的黑段组成，相邻黑段间隔一个白点。因此路径的计数生成函数是

$$
\sum_{n\ge1} f(P_n)z^n=\frac{z+z^2}{1-z^2-z^3}.
$$

其唯一最小模极点为 $1/\psi$，且为单极点。事实上，$z^2+z^3=1$ 在 $|z|=1/\psi$ 上要求两个幂同向且均为正实数。故 $M_n\ge f(P_n)\sim c_0\psi^n$，其中 $c_0>0$。由式 (11) 得 $E_n/M_n=O((\beta/\psi)^n)$。若再使用文献 [1] 的定理 1 所给的上界 $M_n\le\binom n2 f(P_n)$，还得到

$$
\lim_{n\to\infty}\left(\frac{E_n}{M_n}\right)^{1/n}=\frac{\beta}{\psi}.
$$

## 6. 可复核的数值区间

本节所有有限小数都表示精确有理数。设 $N=22$、$m=23$。用帽号表示把式 (3) 的求和限制在 $|T|\le N$、$2\le k\le m$ 后的多项式。下面界定所有被舍去的树形与重复次数。

### 6.1 尾项控制

对 $d\in\{1,3/2\}$ 定义

$$
\begin{aligned}
e_d(x)&=\frac{x(dx)^N+x^m}{1-x},\\
v_d(x)&=\frac{(N+1)x(dx)^N+x^m}{1-x},\\
q_d(x)&=\frac{2(N+1)x(dx)^N+(m+1)x^m}{(1-x)^2}.
\end{aligned} \tag{25}
$$

式 (11) 给出 $r_*\ge\lambda+\lambda^2>1/3$。由式 (10) 得 $\tau<1$，且 $r_*B(\lambda)<1$，故 $B(\lambda)<3$。又有 $B+K=\sum_T b_T x_T/(1-x_T)$，于是 $W(\lambda)\le r_*B(\lambda)/(1-\lambda)<2$。

下表列出非负截断误差的上界。表中 $c=3/2$，点导数按第 3 节定义。

| 函数与适用点 | 函数值误差 | 点导数误差 |
|---|---|---|
| $D(x)$，$0<x\le\rho$ | $e_1(x)/2$ | $v_1(x)$ |
| $H(x)$，$x=\lambda$ | $e_c(x)$ | $2v_c(x)$ |
| $J(x)$，$x=\lambda$ | $e_c(x)$ | $q_c(x)$ |
| $K(x)$，$x=\lambda$ | $3e_1(x)$ | $3q_1(x)$ |

**证明。** 固定大小为 $n$ 的一棵树，把式 (3) 的每项写成“首因子乘 $p_T^{k-1}$”，对 $D,H$ 还要除以 $k$。四行首因子依次为 $x^n,w_T x^n,a_T x^n,b_T x^n$，求和分别不超过 $1,2,1,3$。重复因子 $p_T$ 对 $D,K$ 是 $x^n$，对 $H,J$ 是 $w_T x^n$，都满足 $p_T\le x(dx)^{n-1}\le x$，其中 $d$ 按表中下标取值。

遗漏部分包含在 $n>N$ 或 $k>m$ 的并集中。对前者，从 $p_T$ 开始求几何级数，首项至多为 $x(dx)^N$。对后者，从 $p_T^m$ 开始，首项至多为 $x^m$。允许交集重复计入上界，便得到 $e_d$。对 $D,H$ 再用 $1/k\le1/2$。

点导数额外带来 $nk$。对 $n>N$ 有 $n p_T\le (N+1)x(dx)^N$，因为 $dx\le 3/(2e)$，序列 $n(dx)^{n-1}$ 在这一段递减。对所有 $n\ge1$ 都有 $n p_T^m\le x^m$，因为 $(dx)^m<1/2$。对 $D,H$，因子 $k$ 与分母抵消，故用 $v_d$。对 $J,K$，令 $j=k-1$ 并使用

$$
\sum_{j\ge b}(j+1)p_T^j
=\frac{p_T^b(b+1-bp_T)}{(1-p_T)^2}
\le\frac{(b+1)p_T^b}{(1-x)^2}.
$$

取 $b=1,m$ 即得 $q_d$。证毕。

### 6.2 从临界方程得到区间

取以下有理数。$\xi_{\mathrm L}$ 是 $R$ 在左端点的上界，$\xi_{\mathrm U}$ 是它在右端点的下界。$y_0$ 是测试最大值所用的点。

$$
\begin{aligned}
\rho_-&=0.3383218568,&\rho_+&=0.3383218570,\\
\lambda_-&=0.308958410,&\lambda_+&=0.308958415,\\
\xi_{\mathrm L}&=0.604301358,&\xi_{\mathrm U}&=0.604301382,\\
y_0&=0.693153.
\end{aligned}
$$

附录 A 仅用整数和分数检验以下步骤。

1. 若 $\rho\le\rho_-$，则式 (8) 和第 6.1 节的界推出 $\log(1/\rho_-)\le 1+\widehat D(\rho_-)+e_1(\rho_-)/2$。若 $\rho\ge\rho_+$，则 $\log(1/\rho_+)\ge 1+\widehat D(\rho_+)$。程序验证相反的严格不等式，从而 $\rho_-<\rho<\rho_+$。
2. 在 $x=\lambda_-,\lambda_+$，由 $\log(R(x)/x)-R(x)=D(x)$ 且 $y\mapsto\log(y/x)-y$ 在 $(0,1)$ 上递增，验证 $R(\lambda_-)<\xi_{\mathrm L}$、$R(\lambda_+)>\xi_{\mathrm U}$。
3. 若 $\lambda\le\lambda_-$，则在真实临界点 $\lambda$ 使用第 6.1 节的上界，再把每个递增上界放大到 $\lambda_-$。令 $x=\lambda_-$，程序验证
   $$
   \begin{aligned}
   \log(y_0/x)>{}&
   \xi_{\mathrm L}\bigl(y_0(1+\widehat J(x)+e_c(x)+y_0)
   +\widehat K(x)+3e_1(x)\bigr)\\
   &+\widehat H(x)+e_c(x).
   \end{aligned}
   $$
   因此 $\ell_\lambda(y_0)>0$，与最大值为零矛盾。
4. 若 $\lambda\ge\lambda_+$，取 $x=\lambda_+$，则 $\ell_\lambda(y)$ 不超过
   $$
   F_+(y)=\log(y/x)-\xi_{\mathrm U}\bigl(y(1+\widehat J(x)+y)+\widehat K(x)\bigr)-\widehat H(x).
   $$
   因为 $F_+''\le-2\xi_{\mathrm U}$，其最大值不超过 $F_+(y_0)+F_+'(y_0)^2/(4\xi_{\mathrm U})$。程序严格验证此数小于零，又得矛盾。

由此 $\lambda_-<\lambda<\lambda_+$，所以 $\rho_-/\lambda_+<\beta<\rho_+/\lambda_-$。第 3 步只在真实临界点使用 $H,J,K$ 的尾界，无需预先假定 $A(\lambda_-)$ 收敛。

对前因子，程序进一步给出 $R(\lambda_-)$ 的下界与 $R(\lambda_+)$ 的上界，得到

$$
0.60430135<r_*<0.60430139,\qquad
0.6931530<\tau<0.6931532.
$$

第二个区间由 $r_*\tau(1+J(\lambda)+2\tau)=1$ 的单调性验证。用 $\dot R=R(1+\dot D)/(1-R)$，再把第 6.1 节的点导数上下界代入 $L_*$ 和 $p$，对式 (24) 的 $C^2$ 作正数区间运算，即得开头给出的范围。

**具体分支阈值。** 式 (17) 给出 $\mu\ge r_*\lambda^5/L_*$。令 $R_{\min}=0.60430135$，令 $L_{\max}$ 为上述运算所得的 $L_*$ 上界，分别对应附录 A 的 `R0` 和 `m1`。程序以精确分数验证

$$
2500 R_{\min}\lambda_-^5>L_{\max}>0 .
$$

因而 $\mu>1/2500$，第 4.6 节可取 $\alpha=1/2500$。这里只给出一个充分的阈值。

所有对数都用下式作有理包围。对于 $y\ge1$，设 $v=(y-1)/(y+1)$，则

$$
0\le \log y-2\sum_{i=0}^{31}\frac{v^{2i+1}}{2i+1}
\le \frac{2v^{65}}{65(1-v^2)} .
$$

### 6.3 有限规模核验

以下为式 (1)、(19)、(20) 所得的精确整数与均值。文献 [1] 表 3 的 $n=10,\ldots,20$ 共 11 个均值均与右列四舍五入到四位小数的结果一致。最后两行是本文递推的延伸。

| 顶点数 $n$ | 无根树形数 $t_n$ | 极小堡垒总数 $u_n$ | 平均数 $E_n$ |
|---:|---:|---:|---:|
| 10 | 106 | 1,092 | 10.3019 |
| 11 | 235 | 2,814 | 11.9745 |
| 12 | 551 | 7,589 | 13.7731 |
| 13 | 1,301 | 20,561 | 15.8040 |
| 14 | 3,159 | 56,857 | 17.9984 |
| 15 | 7,741 | 158,151 | 20.4303 |
| 16 | 19,320 | 446,258 | 23.0982 |
| 17 | 48,629 | 1,265,639 | 26.0264 |
| 18 | 123,867 | 3,621,229 | 29.2348 |
| 19 | 317,955 | 10,414,296 | 32.7540 |
| 20 | 823,065 | 30,128,771 | 36.6056 |
| 21 | 2,144,505 | 87,544,968 | 40.8229 |
| 22 | 5,623,756 | 255,529,641 | 45.4375 |

附录 B 另从定义出发，枚举 $1$ 到 $13$ 个顶点的全部 $2,288$ 棵非同构树和每棵树的全部非空顶点子集，并逐个换根比对式 (1)。两种计数完全相同。有限检查用于发现计数错误，均值渐近式的证明见第 5 节。

## 参考文献与书目说明

1. Nguyễn Hoàng Đạt and Franklin H. J. Kenter. [On the Number of Zero Forcing Minimal Forts on Trees](https://arxiv.org/abs/2605.07298), arXiv:2605.07298v1, 2026. 参见定理 1、[第 13 页表 3](https://arxiv.org/pdf/2605.07298#page=13) 和[第 19 页问题 2](https://arxiv.org/pdf/2605.07298#page=19)。
2. Thomas R. Cameron and Kelvin Li. [On the minimal forts of trees](https://arxiv.org/abs/2512.12874), arXiv:2512.12874v3, 2026. [第 6 页定理 3.3](https://arxiv.org/pdf/2512.12874#page=6)。
3. Philippe Flajolet and Robert Sedgewick. [Analytic Combinatorics](https://sedgewick.io/books/analytic-combinatorics/), Cambridge University Press, 2009. 第 IV、VI、VII 章。
4. Nicholas Pippenger. [Enumeration of Equicolourable Trees](https://www.cs.ubc.ca/sites/default/files/tr/2000/TR-2000-04_0.pdf#page=22), §4, 式 (4.1)。该处回顾了 Otter 的无标号无根树公式。
5. Aida Abiad and Sina Ghasemi Nezhad. [Fort Abundance in Zero Forcing](https://arxiv.org/abs/2609.11754), arXiv:2609.11754, 2026. [§4，定理 4.14](https://arxiv.org/pdf/2609.11754)。
6. **待核书目线索。** [Zenodo 记录 24872111](https://zenodo.org/records/24872111)，[DOI 10.5281/zenodo.24872111](https://doi.org/10.5281/zenodo.24872111)。据检索摘录转述，题名为 *Mean and extremal counts of minimal forts in unlabelled trees*，日期为 2026 年 12 月 5 日。2026 年 12 月 26 日访问时，仅能核对标识符及 12 月 18 日的移除公告。题名、发布日期和结果的具体范围仍待核验。本文的推导不依赖该记录。
7. Gerard Kok. [Pattern distribution in various types of random trees](https://doi.org/10.46298/dmtcs.3359). *DMTCS Proceedings*, AD, 223–230. [定理 1](https://dmtcs.episciences.org/en/articles/3359/download#page=2)。
8. Stephan Wagner. [Central Limit Theorems for Additive Tree Parameters with Small Toll Functions](https://doi.org/10.1017/S0963548314000443). *Combinatorics, Probability and Computing* **24** (2015), 329–353. [作者稿 §3.1，定理 4](https://math.sun.ac.za/swagner/additive.pdf)。
9. Xing Shi Cai and Svante Janson. [Non-fringe subtrees in conditioned Galton–Watson trees](https://arxiv.org/abs/1803.02230), arXiv:1803.02230, 2018. [§2，定理 2.1–2.4](https://arxiv.org/pdf/1803.02230#page=3)。
10. Benedikt Stufler. [Probabilistic enumeration and equivalence of nonisomorphic trees](https://doi.org/10.46298/dmtcs.14790). *Discrete Mathematics & Theoretical Computer Science* **27**(3), no. 18. [第 4 页定理 1.2](https://dmtcs.episciences.org/articles/17264/download#page=4)。

## 计算与写作说明

三个附录均可在 Python 3.10 或更高版本中单独运行，无需第三方库。应保留断言。附录 A 的有理数比较属于常数区间和具体阈值的证明。附录 B、C 是有限核验，定理 1 的定性部分及定理 2 的解析结论不依赖这些有限实验。

研究问题由项目发起人提出挑战后选定。数学推导、文字与验证代码由 OpenAI 的 ChatGPT（本项目称 Astra）生成并修订。欢迎独立核对证明、复现计算及补充在先文献。

## 附录 A　精确区间、分支阈值与计数表

下面的代码使用 Python 3 标准库。请以默认模式运行，保留断言。输出各行的三个整数依次为 $n,t_n,u_n$。全部断言通过后输出 PASS。

### 为什么可以按状态合并

为提高速度，程序把相同 $(a,b,w)$ 的树形合并，保存树形数与 $h$ 的总和。一个孩子多重集的状态记为 $(A_0,D_0,W_0,H_0)$。其中 $A_0$ 是各孩子 $w_i$ 之积，$D_0$ 是式 (1) 中 $b_T-a_T$ 的求和项，$W_0=\sum b_i$，$H_0=\sum h_i+\sum_{i<j} b_i b_j$。合并两个孩子多重集的规则为

$$
(A_0,D_0,W_0,H_0)\circ(x,y,v,r)
=(A_0x,\ D_0x+A_0y,\ W_0+v,\ H_0+r+W_0v).
$$

放入同一棵孩子树的 $k$ 个副本，第二个状态就是

$$
\left(w^k,\ k a w^{k-1},\ kb,\ kh+\binom{k}{2}b^2\right).
$$

其中 $0^0$ 按空积取 $1$。加上新根后，前三个状态变成 $(A_0,A_0+D_0,W_0)$，第四个不变。

还需解释代码中先乘 $j$ 再除以 $n$ 的原因。固定总大小为 $n$ 的一个孩子多重集。任选其中一种实际树形 $T$，设它大小为 $j$、重数为 $m_T$。对每个 $1\le k\le m_T$，都能唯一地把它拆成 $k$ 个 $T$ 和剩余多重集。每种拆法给权 $j$，则这个多重集总共得到 $\sum_T j m_T=n$ 的权。因此把所有拆法的计数与第四状态总和都除以 $n$ 即恢复正确值。程序对具体树形计权后按状态合并，$k$ 个副本共享同一个具体树形，故用树形数 $g$，而非 $g^k$。

```python
from collections import defaultdict
from fractions import Fraction as Q
from math import comb

N = 22
m = N + 1

# trees[n][(a,b,w)] = (number of shapes, sum of h)
def enumerate_states():
    trees = [{}, {(1,1,0): (1,0)}]
    forests = [{(1,0,0): (1,0)}]
    for n in range(1, N):
        F = defaultdict(lambda: [0,0])
        for j in range(1, n+1):
            for k in range(1, n//j+1):
                rest = forests[n-k*j]
                for (a,b,w),(g,h) in trees[j].items():
                    x, y, v = w**k, k*a*w**(k-1), k*b
                    u = j*g
                    r = j*(k*h + g*comb(k,2)*b*b)
                    for (A,D,W),(G,H) in rest.items():
                        pair = F[A*x, D*x+A*y, W+v]
                        pair[0] += u*G
                        pair[1] += u*H + G*(r+W*v*u)
        T = {}
        for (A,D,W),(G,H) in F.items():
            assert G % n == H % n == 0
            T[A,D+A,W] = F[A,D,W] = (G//n,H//n)
        forests.append(F)
        trees.append(T)
    return trees

trees = enumerate_states()
counts = [sum(g for g,h in T.values()) for T in trees]
assert counts[1:11] == [1,1,2,4,9,20,48,115,286,719]
assert counts[N] == 97055181

def totals():
    rows = []
    for T in trees:
        R = A = B = W = X = Y = 0
        for (a,b,w),(g,h) in T.items():
            R += g
            A += g*a
            B += g*b
            W += g*w
            X += h
            Y += 2*h + g*(a*a+2*b*w)
        rows.append((R,A,B,W,X,Y))
    for n in range(1,N+1):
        R,A,B,W,X,Y = rows[n]
        t, u = 2*R, 2*(B+X)
        for i in range(1,n):
            r,a,b,w,h,_ = rows[i]
            s,d,e,v,k,_ = rows[n-i]
            t -= r*s
            u -= 2*r*k + a*d + 2*b*v
        if n % 2 == 0:
            t += rows[n//2][0]
            u += rows[n//2][5]
        assert t % 2 == u % 2 == 0
        print(n,t//2,u//2)
totals()

# Coefficients of the four finite sums, with n <= N and 2 <= k <= m.
D, H, J, K = [[Q(0)]*(N*m+1) for _ in range(4)]
for n in range(1,N+1):
    moment = defaultdict(int)
    mixed = defaultdict(int)
    B = 0
    for (a,b,w),(g,h) in trees[n].items():
        moment[w] += g
        mixed[w] += a*g
        B += b*g
    for k in range(2,m+1):
        i = n*k
        D[i] += Q(counts[n],k)
        H[i] += Q(sum(g*w**k for w,g in moment.items()),k)
        J[i] += sum(g*w**(k-1) for w,g in mixed.items())
        K[i] += B

def ev(poly,x):
    v = Q(0)
    for a in reversed(poly):
        v = v*x+a
    return v

# Outward bounds for log(y), y >= 1.
def log_bounds(y):
    assert y >= 1
    u = (y-1)/(y+1)
    p = 32
    lo = 2*sum(u**(2*i+1)/(2*i+1) for i in range(p))
    return lo, lo+2*u**(2*p+1)/((2*p+1)*(1-u*u))

def tail(x,c):
    return (x*(c*x)**N + x**m)/(1-x)

rho_lo, rho_hi = Q('0.3383218568'), Q('0.3383218570')
lambda_lo, lambda_hi = Q('0.308958410'), Q('0.308958415')
xi_L, xi_U = Q('0.604301358'), Q('0.604301382')
y0 = Q('0.693153')
assert 0 < lambda_lo < lambda_hi < rho_lo < rho_hi < 1
assert 0 < xi_L < xi_U < 1
assert log_bounds(1/rho_lo)[0] > 1+ev(D,rho_lo)+tail(rho_lo,1)/2
assert log_bounds(1/rho_hi)[1] < 1+ev(D,rho_hi)
assert log_bounds(xi_L/lambda_lo)[0] > xi_L+ev(D,lambda_lo)+tail(lambda_lo,1)/2
assert log_bounds(xi_U/lambda_hi)[1] < xi_U+ev(D,lambda_hi)

e = tail(lambda_lo,Q(3,2))
j, h, k = ev(J,lambda_lo)+e, ev(H,lambda_lo)+e, ev(K,lambda_lo)+3*tail(lambda_lo,1)
assert log_bounds(y0/lambda_lo)[0] > xi_L*(y0*(1+j+y0)+k)+h
j, h, k = ev(J,lambda_hi), ev(H,lambda_hi), ev(K,lambda_hi)
v = 1/y0-xi_U*(1+j+2*y0)
assert log_bounds(y0/lambda_hi)[1] + v*v/(4*xi_U) < xi_U*(y0*(1+j+y0)+k)+h
assert Q('1.09504011') < rho_lo/lambda_hi < rho_hi/lambda_lo < Q('1.09504013')

# Intervals for the prefactor C. A dot denotes x d/dx.
def dot(poly,x):
    return ev([i*q for i,q in enumerate(poly)],x)

def d1(x,c):
    return ((N+1)*x*(c*x)**N + x**m)/(1-x)

def d2(x,c):
    return (2*(N+1)*x*(c*x)**N + (m+1)*x**m)/(1-x)**2

R0, R1 = Q('0.60430135'), Q('0.60430139')
assert 0 < R0 < R1 < 1
assert log_bounds(R0/lambda_lo)[1] < R0+ev(D,lambda_lo)
assert log_bounds(R1/lambda_hi)[0] > R1+ev(D,lambda_hi)+tail(lambda_hi,1)/2
c = Q(3,2)
j0, j1 = ev(J,lambda_lo), ev(J,lambda_hi)+tail(lambda_hi,c)
a0, a1 = Q('0.6931530'), Q('0.6931532')
assert 0 < a0 < a1
assert R1*a0*(1+j1+2*a0) < 1 < R0*a1*(1+j0+2*a1)
p0, p1 = 1+dot(D,rho_lo), 1+dot(D,rho_hi)+d1(rho_hi,1)

def measure(x,r,b,j,up):
    k = ev(K,x) + up*3*tail(x,1)
    dr = r*(1+dot(D,x)+up*d1(x,1))/(1-r)
    dh = dot(H,x)+up*2*d1(x,c)
    dj = dot(J,x)+up*d2(x,c)
    dk = dot(K,x)+up*3*d2(x,1)
    return 1+dh+dr*(b*(1+j+b)+k)+r*(b*dj+dk)

m0 = measure(lambda_lo,R0,a0,j0,0)
m1 = measure(lambda_hi,R1,a1,j1,1)
C2lo = (1+j0+2*a0)**2 * m0**3 / ((1/a0**2+2*R1)*p1**3)
C2hi = (1+j1+2*a1)**2 * m1**3 / ((1/a1**2+2*R0)*p0**3)
assert Q('6.8077')**2 < C2lo < C2hi < Q('6.8078')**2
# The analytic lower bound on mu from the derivative comparison.
assert m1 > 0 and 2500*R0*lambda_lo**5 > m1
print('PASS')
```

## 附录 B　按定义独立穷举

下面代码可单独运行，使用 Python 3.10 或更高版本。每一步对上一阶的每棵树在所有位置添一个叶子，再以所有根的括号编码中的最小者去重。每棵非平凡树至少有一片叶子，因此能生成全部树形。根的编码递归地排序孩子编码，故编码相同当且仅当有根树同构。取遍所有根可判定无根同构。

直接穷举时，非空真子集的位掩码总是更小。若当前堡垒含任何真子堡垒，必含一个已被保存的极小堡垒。因此只需检查先前保存的极小堡垒是否包含于当前集合。直接计数的过程不调用第 1 节的判据。对 $11\le n\le13$ 还检查第 4.6 节的换根界。沿边切下的五点分支按距切口端点的距离列表识别，两种列表 $[0,1,2,3,3]$ 和 $[0,1,1,2,3]$ 各唯一确定一种所需形状。换根后的得分另用嵌套元组编码计算。

```python
def canonical(T):
    def enc(v, p):
        return '(' + ''.join(sorted(enc(w, v) for w in T[v] if w != p)) + ')'
    return min(enc(v, -1) for v in range(len(T)))

def extend(shapes):
    out = {}
    for T in shapes:
        n = len(T)
        for v in range(n):
            U = [row[:] for row in T] + [[v]]
            U[v].append(n)
            out[canonical(U)] = U
    return list(out.values())

def direct(T):
    adj = [sum(1 << w for w in row) for row in T]
    full = (1 << len(T)) - 1
    minimal = []
    for F in range(1, full + 1):
        outside = full ^ F
        while outside:
            low = outside & -outside
            if (adj[low.bit_length()-1] & F).bit_count() == 1:
                break
            outside ^= low
        else:
            if all((G & F) != G for G in minimal):
                minimal.append(F)
    return len(minimal)

def rec(T, v, p):
    A, D, W, H = 1, 0, 0, 0
    for u in T[v]:
        if u == p: continue
        a, b, w, h = rec(T, u, v)
        H += h + b*W
        W += b
        A, D = A*w, D*w+A*a
    return A, A+D, W, H

def edge_score(T):
    # In a five-vertex side these two distance lists determine the shapes.
    result = 0
    for parent in range(len(T)):
        for root in T[parent]:
            todo, dist = [(root,parent,0)], []
            while todo and len(dist) <= 5:
                v,p,d = todo.pop()
                dist.append(d)
                todo.extend((u,v,d+1) for u in T[v] if u != p)
            levels = sorted(dist)
            result += (levels == [0,1,2,3,3])-(levels == [0,1,1,2,3])
    return result

def rooted_score(T,v,p):
    kids = [rooted_score(T,u,v) for u in T[v] if u != p]
    code = tuple(sorted(c for c,q in kids))
    score = sum(q for c,q in kids)
    return code, score+(code == ((((),()),),))-(code == ((),(((),),)))

# The two 11-vertex examples from Theorem 1.
for edges,score,count in [
    ([(6,7),(7,8),(8,9),(8,10)], 1,21),
    ([(6,7),(6,8),(8,9),(9,10)],-1,16)
]:
    example = [[] for _ in range(11)]
    for i,j in [(0,k) for k in range(1,7)]+edges:
        example[i].append(j)
        example[j].append(i)
    assert edge_score(example) == score and direct(example) == count

expected = [(1,1),(1,1),(1,1),(2,5),(3,11),(6,28),(11,68),
            (23,169),(47,414),(106,1092),(235,2814),(551,7589),(1301,20561)]
S = [[[]]]
for n in range(1, 14):
    if n > 1:
        S = extend(S)
    total = 0
    for T in S:
        f = direct(T)
        if n > 10:
            delta = edge_score(T)
        for v in range(n):
            a, b, w, h = rec(T, v, -1)
            assert f == b + h
            if n > 10:
                assert abs(delta-rooted_score(T,v,-1)[1]) <= 1
        total += f
    assert (len(S), total) == expected[n-1]
    print(n, len(S), total, flush=True)
print('PASS')
```

## 附录 C　标记递推的有限核验

程序逐阶生成 $1$ 至 $16$ 点的全部 $376\,464$ 种有根树形。对每一棵树，以式 (1) 计算四个边界计数，以实际五点子树的形状直接计算 $\sigma$。另一路从这些数据构造重复项，检查式 (13) 的五个等式，包含根处修正项。$16$ 点是一个根下能出现三个五点孩子的最小阶数。

记 $v=e^\theta$。对 $n\le16$，每个 $z^n$ 的系数是 $v$ 的 Laurent 多项式，指数绝对值至多为 $\lfloor n/5\rfloor\le3$。对直接枚举的一侧，这由五点子树互不相交得到。对方程的另一侧，每个单项式 $z^i v^j$ 均满足 $i\ge 5|j|$，此性质在相加、相乘、重复和对零常数项的级数取指数后仍保持。乘以 $v^3$ 后，两侧之差成为次数至多为 $6$ 的多项式。因此在七个不同的正有理点上进行精确比较，足以验证这一范围内全部系数的恒等式。

程序还核对第 4.1 节的拼接不等式、未加权计数的符号对称性，以及对 $2\le k\le6$ 与 $n\le16$ 的相应导数和的非负性。超出所列范围的结论由正文的证明给出。

```python
from collections import Counter, defaultdict
from fractions import Fraction as Q

N = 16
trees = []
# The integer index of a child identifies its rooted isomorphism class.
def branches(left, first=0):
    if left == 0:
        yield ()
        return
    for i in range(first,len(trees)):
        size = trees[i][0]
        if size > left:
            break
        for tail in branches(left-size, i):
            yield (i,)+tail

# Only the two 5-vertex patterns need explicit structural encodings.
leaf = ()
edge = (leaf,)
plus = (((leaf,leaf),),)
minus = (leaf,(edge,))
small = {}
rows = defaultdict(lambda:[0,0,0,0,0])
pairs = {}
moments = defaultdict(lambda:[0,0,0])
for n in range(1,N+1):
    for kids in branches(n-1):
        a, d, w, h, score = 1, 0, 0, 0, 0
        for i in kids:
            _,ai,bi,wi,hi,si = trees[i]
            a, d = a*wi, d*wi+a*ai
            h += hi+w*bi
            w += bi
            score += si
        if n <= 5:
            shape = tuple(sorted(small[i] for i in kids))
            small[len(trees)] = shape
            score += (shape == plus)-(shape == minus)
            if score:
                pairs[score] = len(trees)
        b = a+d
        trees.append((n,a,b,w,h,score))
        assert 5*abs(score) <= n
        line = rows[n,score]
        for i,v in enumerate((1,a,b,w,h)):
            line[i] += v
        for k in range(2,7):
            t = moments[n,k]
            t[0] += score*w**k
            t[1] += score*a*w**(k-1)
            t[2] += score*b

counts = Counter(n for n,a,b,w,h,q in trees)
assert len(trees) == 376464 and counts[16] == 235381
assert trees[pairs[1]] == (5,0,2,2,1,1)
assert trees[pairs[-1]] == (5,0,1,2,1,-1)
assert all(min(t) >= 0 for t in moments.values())
assert all(rows[n,q][0] == rows[n,-q][0] for n,q in list(rows))
assert rows[16,3][0] >= 1 and rows[16,-3][0] >= 1
az = [sum(line[1] for (n,q),line in rows.items() if n == k)
      for k in range(N+1)]
for i in range(1,N):
    for j in range(1,N-i):
        assert 2*counts[i+j+1] >= counts[i]*counts[j]
        if i+j+3 <= N:
            assert 2*az[i+j+3] >= az[i]*az[j]

def zeros():
    return [Q(0)]*(N+1)
def mul(f,g):
    return [sum(f[i]*g[n-i] for i in range(n+1)) for n in range(N+1)]
def add(*args):
    return [sum(row) for row in zip(*args)]
def scale(f,c):
    return [c*x for x in f]
def zexp(f):
    # y = z exp(f), with f[0] = 0
    y = zeros()
    y[1] = Q(1)
    for n in range(2,N+1):
        y[n] = sum(i*f[i]*y[n-i] for i in range(1,n))/(n-1)
    return y

for v in map(Q,('1/4','1/3','1/2','1','2','3','4')):
    R,A,B,W,X,D,H,J,K,S,P = [zeros() for _ in range(11)]
    for (n,q),line in rows.items():
        for poly,value in zip((R,A,B,W,X),line):
            poly[n] += v**q*value
    for n,a,b,w,h,q in trees:
        if 2*n > N:
            break
        for k in range(2,N//n+1):
            m, p = n*k, v**(k*q)
            D[m] += p/k
            H[m] += p*w**k/k
            J[m] += p*a*w**(k-1)
            K[m] += p*b
            S[m] += p*h
            P[m] += p*(k-1)*b*b
    d, e = zeros(), zeros()
    d[5], e[5] = v+1/v-2, 2*v+1/v-3
    assert R == add(zexp(add(R,D)),d)
    assert A == zexp(add(W,H))
    assert B == add(A,mul(A,add(A,J)),e)
    base = add(R,scale(d,-1))
    assert W == add(mul(base,add(B,K)),scale(d,2))
    g = add(B,K)
    assert X == add(mul(base,add(X,S,scale(add(mul(g,g),P),Q(1,2)))),d)
print('PASS')
```
