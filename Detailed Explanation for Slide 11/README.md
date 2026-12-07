[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 10](../Detailed%20Explanation%20for%20Slide%2010/README.md) · [下一页：Slide 12](../Detailed%20Explanation%20for%20Slide%2012/README.md)

# Slide 11 — 折叠与 Hopf 在哪里汇合

> A Fold and a Hopf Curve Meet at a Bogdanov–Takens Point

## 01 — Mathematical Questions（数学问题）

- 一个平衡点既可能参与碰撞，又可能失去稳定性；这两种变化怎样在参数平面里联系起来？
- “两个零特征值”为什么还不足以宣布 Bogdanov–Takens（BT）分岔？
- 沿图中的 k = 0.98 增加 m，哪些平衡点发生变化，哪一个一直存在？

**先区分两类曲线。** Fold 曲线表示两个平衡点相遇的参数组合；Hopf 曲线表示一个简单平衡点的特征值以非零频率穿过虚轴的参数组合。BT 点是特定的二重零特征值退化点，经过非退化检验后，它能把附近这两种分岔组织在一起。

## 02 — Main Results（核心结果）

固定原始参数

![数学公式](equations/math-7fc38b97515d.svg)

独立改变环境容量 k 和捕食强度 m。本例的 BT 参数与对应种群坐标为

![数学公式](equations/math-40bb7aa5848c.svg)

![BT 参数平面、两条曲线及其相切的放大图](figures/bt-curves-zh.svg)

**读图：** 两个坐标轴都是参数。竖虚线 k = 0.98 固定环境容量，沿它向上移动代表增加 m。右图放大两条曲线在 BT 的共同切线。Hopf 曲线内部满足 D > 0；它的 BT 端点满足 D = 0，端点本身不是一个非零频率 Hopf 点。

| 沿 k = 0.98 的位置 | 低密度平衡点 | 中间平衡点 | 高密度平衡点 |
| --- | --- | --- | --- |
| A：m = 3.385，尚未过 fold | 不存在 | 不存在 | sink |
| B：m = 3.389，fold 与 Hopf 之间 | 新产生的 sink | 新产生的 saddle | 仍是 sink |
| C：m = 3.399，已过 Hopf | 变成 source | 仍是 saddle | 仍是 sink |

这张表的计算来自 [样本数据](figures/bt-samples.json)。**发生两次变化的是低密度附近的结构；高密度吸引点保留。** 本页 BT 点本身也是不稳定的二重平衡点。

## 03 — Literature & Mathematical Analysis（文献与数学分析）

### 11.1 先定位二重零特征值

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| **Y. A. Kuznetsov (1998), [Elements of Applied Bifurcation Theory, 2nd ed.](https://doi.org/10.1007/b98848), §8.4**。BT 分析从二重零特征值及非零幂零线性部分开始，随后检查二次非线性项和参数展开。 | 在 $`(k,m)=(1,17/5)`$，平衡多项式有二重根 $`X=1/5`$。代入得到非零 Jacobian，满足 $`J_B^2=0`$。另一个简单根 $`X=1/2`$ 对应独立的高密度吸引点。 |

<details>
<summary><strong>具体数学说明：平衡方程、BT 坐标与非零幂零 Jacobian</strong></summary>

本参数族的猎物人均增长率及平衡多项式为

![数学公式](equations/math-f941a3e5418b.svg)

![数学公式](equations/math-6088b3e4101f.svg)

在 $`k=1,m=17/5`$ 有精确因式分解

![数学公式](equations/math-21d6c057c534.svg)

由捕食者零增长线

![数学公式](equations/math-3e5bb824a2d8.svg)

分别恢复

![数学公式](equations/math-9023ef621161.svg)

两者都严格位于正象限。对于二重根，P8 已给出

![数学公式](equations/math-f158abcfa8b8.svg)

这里 $`s=1/17`$，所以 $`s+\beta/e=1/5`$，在低密度二重根处 T 也为零。直接代入原始 Jacobian 得到

![数学公式](equations/math-006bbbfa7fc6.svg)

因此两个特征值均为零，但矩阵并非零矩阵：它有一个长度为二的零特征值 Jordan 链。这里不能套用 P9 的 $`\pm i\omega,\omega>0`$ 判断。

更一般地，令 z、w 是该模型的 BT 候选状态，二重根条件与零迹条件给出

![数学公式](equations/math-625fe715d9f9.svg)

这些是定位候选点的方程。确认 regular BT 还要完成以下两个非退化检验。

</details>

### 11.2 二次非线性项是否退化？

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| [Kuznetsov (1998), §8.4](https://doi.org/10.1007/b98848) 的 regular BT 条件包含两个非零的关键二次系数。若其中一个消失，就需更高阶分析，不能直接使用普通 BT 图景。 | 使用局部速度坐标 $`u=x-z,v=F(x,y)`$，保持原始时间，得到 $`a_{20}=3`$、$`b_{11}=-13/12`$；两者乘积为 $`-13/4\ne0`$。 |

<details>
<summary><strong>具体数学说明：从原始向量场直接得到 BT 二次系数</strong></summary>

记 $`F=g(x;k)-mxy/(\beta+y)`$，$`G=y(mx/(\beta+y)-d)`$。本页 e = 1。由于 $`F_y(E_B)=-5/12\ne0`$，可以用

![数学公式](equations/math-270af48d595c.svg)

作局部坐标。这是位置与速度的坐标变换，时间没有重标度。反解 y：

![数学公式](equations/math-1590100c5494.svg)

由链式法则 $`\dot v=F_xF+F_yG`$ 得到精确表达式

![数学公式](equations/math-fc3c1b83b80c.svg)

在 $`x=z=1/5,v=0,k=1,m=17/5`$ 求导：

![数学公式](equations/math-fd1d7bcc6f9f.svg)

所以在临界参数下，局部场是

![数学公式](equations/math-598a672d4b77.svg)

近恒等变换

![数学公式](equations/math-ab3ece1e1434.svg)

消去二阶 $`V^2`$ 项，并保留 $`\dot U=V`$，两个关键二次系数仍为 3 和 $`-13/12`$。因此 regular BT 所需的 $`a_{20}b_{11}\ne0`$ 成立。这里没有把任何原始参数设成 1，也没有把时间或关键系数重新归一化。

**为什么临界点本身不稳定？** 在 u > 0 且 v 介于 $`u^{3/2}`$ 与 $`2u^{3/2}`$ 之间，考察边界函数 $`v-cu^{3/2}`$ 的时间导数。其最低阶为

![数学公式](equations/math-9ff65a001da5.svg)

在下边界 c = 1 它为正，在上边界 c = 2 它为负。因此足够靠近原点时，这两条边界夹住一片向外流动的区域；其中 $`\dot u=v\ge u^{3/2}>0`$，轨迹最终离开固定的小邻域。可以从任意靠近原点的位置进入这片区域，所以该 BT 平衡点不稳定。

</details>

### 11.3 k 和 m 是否真正给出两个独立展开方向？

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| [Kuznetsov (1998), §8.4](https://doi.org/10.1007/b98848) 要求原始二参数族对局部展开参数具有满秩导数。这使理论中的两种独立调节能由实际模型参数实现。 | 直接对本模型的局部方程求参数导数，得到展开矩阵，行列式为 $`271/1224\ne0`$。结合上一项，确认这是 regular BT，而不只是一个满足 T = D = 0 的候选点。 |

<details>
<summary><strong>具体数学说明：展开参数的定义、2×2 矩阵及满秩检验</strong></summary>

沿用精确 H，在固定基准位置 z = 1/5 定义

![数学公式](equations/math-c9da021064fe.svg)

先消去二次 $`V^2`$ 项，再平移 U 消去一次位移项后，局部展开参数的一阶部分为

![数学公式](equations/math-89cf9d4e3601.svg)

这里的 μ 是原始参数位移的局部组合，不是无量纲化变量。由于只计算一阶参数导数，式中的 $`a_{20},b_{11},c_{02}`$ 取临界值即可。在 (k,m) = (1,17/5) 处得到

![数学公式](equations/math-503f6d76e4c8.svg)

所以这两个实际参数能够独立调节局部展开。作为原始坐标下的另一个代数交叉检查，直接计算

![数学公式](equations/math-9711c20f527c.svg)

后一个等式支持临界方程的正则性，但不能替代上一节的二次系数检验。完整逻辑是：**非零幂零线性部分 → 两个关键二次系数非零 → 二参数展开满秩。** 这些条件共同允许使用 regular BT 定理。

该定理描述 BT 附近 fold、Hopf 和鞍同宿曲线在闭包中的汇合。当前图绘出前两条；它没有计算远离 BT 的某个具体同宿连接，也没有给出所有全局周期轨道。

[verify_bt.py](verify_bt.py) 从原始 F、G 自动构造 H，并用 SymPy 的精确有理数检查上述二次系数、展开矩阵和两个行列式。

</details>

### 11.4 为什么图上的两条曲线相切，又为何先 fold、再 Hopf？

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| BT 的局部分岔结构见 [Kuznetsov (1998), §8.4](https://doi.org/10.1007/b98848)；fold 与 Hopf 各自仍需检查本身的条件。 | 分别求解 $`(P,P_X)=0`$ 和 $`(P,T)=0`$，保留 Hopf 曲线的 D > 0 一侧。二者在 BT 处都有 $`dm/dk=3/5`$。固定 k = 0.98 后，数值求得 fold 阈值小于 Hopf 阈值。 |

<details>
<summary><strong>具体数学说明：共同切线、正行列式一侧及 k = 0.98 的具体计算</strong></summary>

在 BT 点，平衡多项式的偏导数是

![数学公式](equations/math-9307058a1502.svg)

不论沿 fold 还是零迹曲线，都满足 $`P(X(k),k,m(k))=0`$。对 k 求导后，在临界点有

![数学公式](equations/math-6e78e6f379b9.svg)

因此两条曲线在参数平面具有同一条切线。继续分别微分它们的第二条约束，得到

![数学公式](equations/math-af11d7155a59.svg)

沿零迹曲线再求行列式的总导数：

![数学公式](equations/math-9c0ce887085f.svg)

所以在 BT 附近的 k < 1 一侧，零迹曲线有 D > 0，可对应 Hopf；向 k > 1 延伸的零迹曲线具有 D < 0，不能称为 Hopf。图中只把符合正行列式条件的一侧画成 Hopf 曲线。

固定 k = 0.98 后，使用原始参数求根得到

![数学公式](equations/math-4ef35dbc079c.svg)

在 fold 附近 $`P_m=X>0,P_{XX}<0`$，因此新的一对根出现在 m 较大的一侧。较小根有 $`P_X>0`$，较大根有 $`P_X<0`$，后者是鞍点。前者在初生时迹为负，随后经过 Hopf 变为正迹。

对这个有限距离截面的 Hopf 点独立计算，得到

![数学公式](equations/math-2a79134096aa.svg)

![数学公式](equations/math-7b40930130e8.svg)

这三个数采用与 P9 相同的“原始时间、$`q_1=1`$”约定，但对本参数族重新求导和计算。其符号独立确认该切片的穿越非退化，并在 Hopf 阈值略大的一侧产生吸引小周期轨道。[verify_bt_slice.py](verify_bt_slice.py) 给出计算设置；这些小数是数值交叉检查，BT 点本身的正则性由前面的精确计算建立。

图中 A、B、C 的各根都重新计算了迹和行列式；详见 [样本数据](figures/bt-samples.json)。这说明两次穿越分别改变“平衡点数”和“已有平衡点的稳定性”。

</details>

### 11.5 为什么高密度吸引点不受这两次碰撞影响？

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| 双曲平衡点的持续性与局部稳定性是上述分岔分析的基础，见 [Kuznetsov (1998)](https://doi.org/10.1007/b98848) 关于平衡点和结构稳定性的章节。 | BT 退化发生在低密度根。高密度根 $`X=1/2`$ 始终与它分离；在基准参数下它是简单吸引焦点，故在足够小的参数邻域继续存在并吸引。 |

<details>
<summary><strong>具体数学说明：另一个简单根的迹、行列式与持续性</strong></summary>

在 BT 参数下，另一个平衡点是

![数学公式](equations/math-5bd6d834abbf.svg)

原始 Jacobian 给出

![数学公式](equations/math-6d89077513cc.svg)

所以它是双曲吸引焦点。又因为

![数学公式](equations/math-6a41c09e70ee.svg)

隐函数定理保证这条高密度平衡分支随参数光滑延续。严格负迹与正行列式在足够小邻域内保持；A、B、C 三个实际样本也分别核验了这些符号。

因此，低密度附近发生 fold 和 Hopf，并不意味着整个模型只剩振荡，或高密度平衡也失稳。不同吸引状态可以同时存在，初始条件的作用由 P13–P14 的吸引域分析继续说明。

</details>

**报告对应与复算：** [报告 PDF](../references/report-v9/Report_Group2_v9.pdf) 的 Theorem 3.3(vi)、Theorem 3.4(iv)，[TeX 原稿](../references/report-v9/Report_Group2_v9.tex) 中 `bt:candidate`、`bt:rank`、`bt:exact-rank`。精确推导见 [verify_bt.py](verify_bt.py)，有限切片检验见 [verify_bt_slice.py](verify_bt_slice.py)，双语曲线与样本由 [bt-curves.py](figures/bt-curves.py) 生成。
