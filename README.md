# 午睡理论 · The Nap Theory

**极少数无标号树形贡献几乎全部极小堡垒**  
*A Local Test for Rare Trees Carrying Almost All Minimal Forts*

[读论文 PDF](nap-theory.pdf) · [Markdown 全文](paper.zh.md) · [精确计数表](data/counts.csv) · [复核程序](verify.py)

> 创始人去睡了个午觉，Astra 还在推公式。  
> ——「午睡理论」的名字就这么来了。

**2026 年 12 月 26 日 · 第三版公开研究稿 · 尚未经同行评议**

## 随机抽一棵树，能看到平均水平吗？

给定一棵树，把一部分顶点涂成黑色。如果至少有一个黑点，并且没有白点恰好连着一个黑点，那么黑点组成一个**堡垒**。如果无论怎样删去其中一部分黑点，只要至少留下一个，剩下的黑点都无法再组成堡垒，它就是**极小堡垒**。

把顶点数相同、形状不同的树各拿一棵，数出每棵树的所有极小堡垒。现在有两种抽法。

- **按树抽。** 每种树形一张票。
- **按堡垒抽。** 每个极小堡垒一张票，抽中后看它属于哪棵树。

![两棵十一点树形，左边有 21 个极小堡垒，右边有 16 个。虚线为切边，颜色标出五点分支。](figures/branches.svg)

两棵树都有 11 个点，灰色部分完全相同。沿虚线切开，左边的彩色分支走两步再分叉，右边分成一长一短两条路径。只在这两种树形里抽，左图被选中的概率从 **1/2** 变成了 **21/37**。

## 当树越来越大

研究稿给出一个只看树形的筛选方法。对每条边单独试切，如果一侧正好有五个点，就从这一侧的切口端点向下看。遇到左图的彩色形状记一分，遇到右图的记负一分，其余记零分。令总分为 $\Delta(T)$。

对充分大的 $n$，选出

$$
\mathcal A_n=\{T:2500\,\Delta(T)\ge n\}.
$$

定理 1 给出的结论是，存在常数 $\eta>0$，使这批树形所占的比例至多为 $e^{-\eta n}$，它们贡献的极小堡垒却至少占 $1-e^{-\eta n}$。这里的 2500 是计分阈值中的系数。文中没有给出结论从哪一个顶点数开始生效。

定理 2 讨论算术平均数 $E_n$，给出

$$
E_n=C\beta^n(1+O(n^{-1})), \qquad
1.09504011<\beta<1.09504013,\qquad 6.8077<C<6.8078.
$$

## 复核

使用 Python 3.10 或更高版本，无需安装第三方包。在仓库根目录运行

```bash
python verify.py
```

| 检查 | 方法 | 覆盖范围 |
|---|---|---|
| [A · 区间证书](checks/intervals.py) | 整数、分数与解析尾界 | 平均数常数、计分阈值、前 22 阶计数 |
| [B · 按定义穷举](checks/subsets.py) | 枚举非空顶点子集，再逐个换根 | 1 至 13 点，共 2,288 种无根树形 |
| [C · 带权递推](checks/marked.py) | 生成有根树形，逐项检验七个有理权重 | 1 至 16 点，共 376,464 种有根树形 |

附录 A 的有理比较属于数值区间的论证。B、C 为有限检查。一般性证明请看论文第 3 至 5 节，尤其是式 (15) 的轨道求和与式 (17) 的严格正号。

## 来源与研究状态

平均增长率问题来自 [Đạt 与 Kenter，§5.3，问题 2](https://arxiv.org/pdf/2605.07298#page=19)。有检索摘录转述，[Zenodo 记录 24872111](https://zenodo.org/records/24872111) 曾给出同型均值渐近式和去根抵消方法。该页现显示移除公告，未取得原始全文。本文不主张均值结果或抵消方法的优先权。其余结果的优先权也待独立核查。

项目发起人提出数学挑战并命名。ChatGPT（项目中称为 Astra）完成了本稿的推导、文字与计算程序。欢迎提交可复现的反例、证明勘误或在先文献，尤其欢迎指出具体公式和所用假设。

## English summary

We count minimal forts as distinct vertex subsets in one representative of each unlabelled free tree of order $n$. The manuscript gives a local test that selects an exponentially small fraction of tree shapes carrying all but an exponentially small fraction of the total minimal-fort count. The test compares two five-vertex branches at edge cuts. A second result derives the mean asymptotic with rational interval certificates.

This AI-generated research draft has not been peer reviewed. Priority remains open, particularly for the mean asymptotic and the square-root cancellation. The manuscript is in Chinese with an English abstract. Run `python verify.py` with Python 3.10+ to reproduce the computational checks.
