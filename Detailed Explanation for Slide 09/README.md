[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 08](../Detailed%20Explanation%20for%20Slide%2008/README.md) · [下一页：Slide 10](../Detailed%20Explanation%20for%20Slide%2010/README.md)

# Slide 09 — 捕食增强怎样产生周期振荡

> Increasing Consumption Destabilises Coexistence · Hopf Bifurcation

## 01 — Mathematical Questions（数学问题）

- 共存平衡点一直存在，为什么附近的种群会从“回到平衡”变成“持续振荡”？
- 怎样确认这是 Hopf 分岔，并判断新出现的周期轨道是否吸引？
- 图上的两排橙点代表什么？PPT 提到的两个环境容量阈值属于哪组参数？

**先辨认三个对象。** 平衡点是两个种群都不再变化的一个状态；周期轨道是一整圈重复发生的种群状态；分岔图把不同参数下的平衡点与周期轨道特征画在同一张图上。横轴是捕食强度参数 m，不是时间。

## 02 — Main Results（核心结果）

本页固定原始参数 $`(r,k,\alpha,\beta,e,d)=(1,1,10,6/25,1,2)`$，只改变 m。临界值及临界平衡点是

![数学公式](equations/math-59d0708fbae6.svg)

| m 在临界值附近的位置 | 平衡点附近的运动 |
| --- | --- |
| 小于 4.8 | 小扰动衰减，共存平衡点是 sink。 |
| 等于 4.8 | 线性特征值纯虚；非线性三次项使它成为吸引弱焦点。 |
| 略大于 4.8 | 平衡点成为 source；附近出现一条小的吸引周期轨道。 |

![捕食强度变化下的平衡分支与数值周期极值](figures/hopf-consumption-zh.svg)

**读图：** 蓝色曲线给出平衡猎物密度，实线吸引、虚线排斥。同一 m 下的上下两个橙点是**同一条周期轨道**上猎物密度的最大值和最小值；它们不是两个额外的平衡点。橙点来自原始微分方程的数值积分，见 [绘图脚本](figures/hopf-consumption.py) 与 [极值数据](figures/hopf-consumption-data.csv)。

本模型在临界点满足

![数学公式](equations/math-a3314e24cbe1.svg)

迹穿过零说明平衡点由吸引变为排斥；负的三次系数说明旁边产生的是吸引周期轨道。这是本参数方向上的**超临界 Hopf 分岔**。小周期轨道结论适用于临界值附近，不直接给出远处所有周期轨道的数量。

## 03 — Literature & Mathematical Analysis（文献与数学分析）

### 9.1 先跟踪平衡点，再检查线性特征值

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| **Y. A. Kuznetsov (1998), [Elements of Applied Bifurcation Theory, 2nd ed.](https://doi.org/10.1007/b98848)**，第 3 章的一参数平衡点分岔及第 5 章的计算方法。分析从一条随参数光滑变化的平衡分支开始；Hopf 候选点需要一对非零纯虚特征值。 | 对本模型解 $`P(X;m)=0`$，再计算 $`Y=mX/2-6/25`$。在临界值附近根是简单且唯一的，所以可以连续跟踪同一条分支；代入 Jacobian 得到 $`T=0,D=7/5`$。 |

<details>
<summary><strong>具体数学说明：从原始模型得到临界平衡点与纯虚特征值</strong></summary>

记原始右端为 F、G。本页不改变变量尺度或时间：

![数学公式](equations/math-9cdad4ba1a19.svg)

在共存平衡点，第二个方程给出

![数学公式](equations/math-4c41afeaa784.svg)

把它代入猎物方程，得到 P5 的三次多项式：

![数学公式](equations/math-2fedaff92476.svg)

可行性要求 $`s<X<1`$，其中 $`s=12/(25m)`$。区间两端有 $`P(s)=-sf(s)<0<P(1)=m(1-s)`$。此外

![数学公式](equations/math-69050e6b4c49.svg)

因此在 m = 4.8 附近，导数严格为正，恰有一个可行简单根。这里先确认“同一个平衡点分支”能够光滑跟踪，后面才能讨论沿分支的迹怎样变化。

把 $`m=24/5,X=1/5`$ 代入，P 为零，且 $`Y=6/25>0`$。临界 Jacobian 是

![数学公式](equations/math-a9b9839a2a56.svg)

所以

![数学公式](equations/math-ba0d4228d61e.svg)

这一步只找到了 Hopf 候选点。横穿条件和非线性系数仍要分别检查。

</details>

### 9.2 迹是否真正穿过零？

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| [Kuznetsov (1998)](https://doi.org/10.1007/b98848) 的 Hopf 横穿条件要求：参数改变时，临界特征值的实部以非零速度穿过零。这个导数沿着移动的平衡点计算。 | 隐式求导先得到 $`X'(m_H)=-1/7`$，再用链式法则算出 $`\widehat T'(m_H)=61/168`$。特征值实部的穿越速度是它的一半。 |

<details>
<summary><strong>具体数学说明：为什么是总导数，以及 61/168 怎样算出来</strong></summary>

平衡点的迹可以写成两个自变量的函数：

![数学公式](equations/math-10372cf8a3da.svg)

真正关心的是 $`\widehat T(m)=T_{\rm br}(X(m),m)`$。m 变化时，公式中的 m 和平衡坐标 X 都在变化，因此

![数学公式](equations/math-0df14584abcd.svg)

由 $`P(X(m);m)=0`$ 得

![数学公式](equations/math-4dc6a17e5782.svg)

在临界点，两个偏导数分别是

![数学公式](equations/math-a8b80ef09cf6.svg)

于是

![数学公式](equations/math-6c2e281ff085.svg)

临界点附近两个特征值仍为共轭复数，共同实部是 $`\widehat T/2`$。因此平衡点在 m 增大经过 4.8 时，由 sink 变为 source。仅固定 $`X=1/5`$ 对 m 求偏导会得到负数 $`-5/24`$，并错误地判断穿越方向。

**为什么这是这条消费路径上唯一的可行零迹点？** 在平衡分支上先消去 m：

![数学公式](equations/math-2008ac58d02e.svg)

直接因式分解得到

![数学公式](equations/math-807e376d54ea.svg)

可行的零迹点必须在 $`0<X<x_p=9/20`$，因为零迹要求 $`Xf'(X)=2f(X)/m>0`$。上式三次因子的判别式为 $`-214501937500<0`$，故只有一个实根；它在 1 与 2 之间，因为两端值异号。因此这个因子在所需区间内没有零点，唯一候选点就是 $`X=1/5`$。

</details>

### 9.3 非线性项怎样决定新轨道吸引还是排斥？

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| [Kuznetsov (1998)](https://doi.org/10.1007/b98848) 的 Hopf 正规形与第一 Lyapunov 系数计算，把二阶、三阶导数对振幅的影响汇总为一个三次系数。须明确特征向量与时间的约定。 | 对原始 F、G 求导，使用 $`q_1=1`$、$`\bar p^{\,T}q=1`$ 和原始时间，得到 $`c_H=-1525/168`$。下面保留导数张量、中间向量和最终代入；[精确核验脚本](verify_hopf.py) 从原始方程重算它们。 |

<details>
<summary><strong>具体数学说明：二阶、三阶导数到原始时间系数 c_H 的完整计算</strong></summary>

在临界平衡点作局部平移 $`\xi=(x-1/5,y-6/25)^{\mathsf T}`$，把向量场记为 $`\mathcal F=(F,G)^{\mathsf T}`$。Taylor 展开为

![数学公式](equations/math-af41eba69a99.svg)

$`\mathcal B`$、$`\mathcal C`$ 分别收集二阶与三阶偏导数，本身不再包含 $`1/2`$、$`1/6`$。例如

![数学公式](equations/math-d222e6fe03b9.svg)

本模型的二阶导数是

![数学公式](equations/math-9da084f95230.svg)

非零三阶导数及其对称排列是

![数学公式](equations/math-945a8c81ef3a.svg)

令 $`\omega=\sqrt{7/5}`$。可选择

![数学公式](equations/math-e73618d6fc1e.svg)

它们满足 $`Aq=i\omega q`$、$`A^{\mathsf T}p=-i\omega p`$ 与 $`\bar p^{\,T}q=1`$。这确定了复振幅坐标的尺度。

先计算消去二阶项所需的两个向量：

![数学公式](equations/math-3bcb1c102e27.svg)

再把三阶项与二阶项引起的修正一起投影到临界模态：

![数学公式](equations/math-729bd7bc99fc.svg)

因此，原始时间中的振幅三次系数是

![数学公式](equations/math-a2d002adf627.svg)

不同资料可能使用 $`\ell_1=c_H/\omega`$，或者使用实振幅 $`R=2\rho`$ 下的系数 $`c_R=c_H/4`$。这些数值不能直接混用。本页固定原始时间和 $`\rho=|w|`$ 的约定；局部坐标展开以 $`\xi=wq+\bar w\bar q+O(|w|^2)`$ 开始。

运行 `python3 verify_hopf.py` 可逐一检查平衡点、特征向量归一化、张量、两个中间向量及上述有理数结果。它验证代数代入，局部周期轨道的存在结论仍来自满足条件后的 Hopf 定理。

</details>

### 9.4 合并检验，得到周期轨道的方向与稳定性

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| [Kuznetsov (1998)](https://doi.org/10.1007/b98848) 的非退化 Hopf 定理将非零横穿速度与非零三次系数转成小周期轨道的存在和稳定性。 | 本例的横穿速度正、三次系数负，因此 $`m>m_H`$ 一侧出现吸引小周期轨道；在临界参数处，非线性项仍向内作用。 |

<details>
<summary><strong>具体数学说明：振幅方程、超临界方向、周期及图上极值</strong></summary>

令 $`\Delta m=m-m_H`$。正规形在原始时间中给出

![数学公式](equations/math-aeda97e73f2c.svg)

$`\rho=0`$ 对应平衡点；正的恒定振幅对应一条周期轨道。令非零振幅处的括号为零，得到

![数学公式](equations/math-cbe8cb49eb65.svg)

所以足够接近临界点时，只有 $`\Delta m>0`$ 一侧存在这一支正振幅小周期轨道。在该振幅处，径向导数的主项是

![数学公式](equations/math-f80c97684dc2.svg)

意味着振幅偏大时回落、偏小时增加，这就是周期轨道吸引的含义。其周期趋于

![数学公式](equations/math-76012a22de77.svg)

临界参数 $`\Delta m=0`$ 时，首个有效径向项为 $`c_H\rho^3<0`$，所以原来的平衡点是局部渐近稳定的弱焦点；不能因线性实部为零就称它为“中心”。

由于 $`q_1=1`$，猎物振荡在最低阶有 $`x-X(m)=2\rho\cos\phi+O(\rho^2)`$。这解释了周期轨道为什么在分岔图上对应一对极值。数值图直接积分原方程计算极值；图中远离临界点的橙点没有套用这个局部近似式。

**结论的范围。** Hopf 定理给出临界点附近的一支小周期轨道。报告另外利用唯一平衡点、持续生存和 Poincaré–Bendixson 理论证明：本消费路径上每个 $`m>24/5`$ 的非平衡正轨迹均有周期极限。但这些结论仍不确定全部周期轨道的总数，也不把每个数值轨道自动认定为同一支全局延拓。

</details>

### 9.5 PPT 下方的两个 k 阈值来自另一条参数路径

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| 同一 [Hopf 分析框架](https://doi.org/10.1007/b98848) 可以用于不同原始参数方向，但必须在各自移动的平衡分支上重新计算。 | 报告 Theorem 3.5(ii) 固定 $`(r,\alpha,m,\beta,e,d)=(8/3,2,6,1,1,1)`$，改变 k。它在 $`k_1=2`$ 失稳，在 $`k_2\approx2.51408`$ 恢复局部稳定。 |

<details>
<summary><strong>具体数学说明：两次环境容量穿越的位置、符号和适用范围</strong></summary>

这里使用另一组固定参数。将平衡条件解为 k 关于猎物平衡密度 X 的函数，得到

![数学公式](equations/math-f400ffedb230.svg)

沿分支的迹为

![数学公式](equations/math-057c2f2e437c.svg)

两个正零点为 $`X_1=1/2`$ 与 $`X_2=(9+\sqrt{241})/32`$。代入平衡条件得到

![数学公式](equations/math-ae4a94ec5465.svg)

报告研究的区间为 $`19/10\le k\le13/5`$。在此区间，$`P_X`$ 的判别式为 $`128(8k^2-23k+2)/(9k^2)<0`$，且首项系数为正，所以平衡点唯一而简单，$`X'(k)>0`$。上面的迹因式分解随后给出：两个阈值之间是 source，区间内两侧是 sink。

两次穿越处原始时间的完整检验值是

![数学公式](equations/math-3ad058f19372.svg)

![数学公式](equations/math-a3c80d229f58.svg)

因此小吸引周期轨道分别出现在 $`k_1`$ 的右侧和 $`k_2`$ 的左侧；两个临界点本身都是吸引弱焦点。两支局部周期轨道是否连接成同一全局分支，以及恢复局部稳定后远处是否仍有周期轨道，不能只由这两次局部检验决定。

</details>

**报告对应与复算：** [报告 PDF](../references/report-v9/Report_Group2_v9.pdf) 的 Theorem 3.3(v)、Theorem 3.5(i)–(ii)，以及 [TeX 原稿](../references/report-v9/Report_Group2_v9.tex) 中 `hopf:total`、`hopf:tensor`、`hopf:shared`、`hopf:kvalues`。本页精确检查见 [verify_hopf.py](verify_hopf.py)；数值曲线的复算条件写在 [绘图脚本](figures/hopf-consumption.py) 中。
