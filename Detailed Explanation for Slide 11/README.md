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

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

**左列是文献中具体的数学流程，右列是我们如何在原模型中执行完全对应的步骤。** 按编号逐行阅读；根的重数、非退化条件、模型代数、正规形系数和复算证据，都留在对应右栏的「具体数学说明」里。

### 11.1 先定位二重零特征值

<table><thead><tr><th width="50%">左列：论文的数学分析流程</th><th width="50%">右列：本模型的逐步代入</th></tr></thead><tbody>
<tr><td><strong>1. 论文方法 / 数学条件</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>Kuznetsov (1998) §8.4 的 BT 理论先要求两个特征值都为零，且 Jacobian 非零、具有非平凡幂零结构。</p></td><td><strong>1. 我们对原方程做的工作</strong><p>在 (k,m)=(1,17/5) 处，我们的平衡三次式具有 X=1/5 的二重根；其 Jacobian 满足 T=D=0、J≠0、J²=0。</p></td></tr>
<tr><td><strong>2. 论文方法 / 数学条件</strong><p>在同一参数下要区分退化的根与其它简单根，否则可能错误地把独立吸引点也归入 BT。</p></td><td><strong>2. 我们对原方程做的工作</strong><p>同一三次方程另有 X=1/2 的简单根，它对应独立的高密度吸引平衡点，不参与低密度 BT 退化。</p><details><summary><strong>具体数学说明：11.1 的完整推导</strong></summary>
<p>本参数族的猎物人均增长率及平衡多项式为</p>
<p><img src="equations/math-f941a3e5418b.svg" alt="数学公式" /></p>
<p><img src="equations/math-6088b3e4101f.svg" alt="数学公式" /></p>
<p>在 <code>k=1,m=17/5</code> 有精确因式分解</p>
<p><img src="equations/math-21d6c057c534.svg" alt="数学公式" /></p>
<p>由捕食者零增长线</p>
<p><img src="equations/math-3e5bb824a2d8.svg" alt="数学公式" /></p>
<p>分别恢复</p>
<p><img src="equations/math-9023ef621161.svg" alt="数学公式" /></p>
<p>两者都严格位于正象限。对于二重根，P8 已给出</p>
<p><img src="equations/math-f158abcfa8b8.svg" alt="数学公式" /></p>
<p>这里 <code>s=1/17</code>，所以 <code>s+\beta/e=1/5</code>，在低密度二重根处 T 也为零。直接代入原始 Jacobian 得到</p>
<p><img src="equations/math-006bbbfa7fc6.svg" alt="数学公式" /></p>
<p>因此两个特征值均为零，但矩阵并非零矩阵：它有一个长度为二的零特征值 Jordan 链。这里不能套用 P9 的 <code>\pm i\omega,\omega&gt;0</code> 判断。</p>
<p>更一般地，令 z、w 是该模型的 BT 候选状态，二重根条件与零迹条件给出</p>
<p><img src="equations/math-625fe715d9f9.svg" alt="数学公式" /></p>
<p>这些是定位候选点的方程。确认 regular BT 还要完成以下两个非退化检验。</p>
</details></td></tr>
</tbody></table>

### 11.2 二次非线性项是否退化？

<table><thead><tr><th width="50%">左列：论文的数学分析流程</th><th width="50%">右列：本模型的逐步代入</th></tr></thead><tbody>
<tr><td><strong>1. 论文方法 / 数学条件</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>Kuznetsov §8.4 Theorem 8.4 不仅检查双零谱，还要求非线性二次项满足独立非退化条件；系数必须对应所选的局部正规形约定。</p></td><td><strong>1. 我们对原方程做的工作</strong><p>我们在局部速度坐标 u=x−z、v=F(x,y) 及原始时间下求二次项，计算 a₂₀=3、b₁₁=−13/12，并在报告对应约定下核对条件。</p></td></tr>
<tr><td><strong>2. 论文方法 / 数学条件</strong><p>必须使用同一坐标约定的非零二次组合，而不是仅写下“存在二次项”便声称是 Regular BT。</p></td><td><strong>2. 我们对原方程做的工作</strong><p>本模型得到相关非退化乘积 −13/4≠0；具体系数源于原始 F、G 的 Taylor 展开，保留在右栏完整计算。</p><details><summary><strong>具体数学说明：11.2 的完整推导</strong></summary>
<p>记 <code>F=g(x;k)-mxy/(\beta+y)</code>，<code>G=y(mx/(\beta+y)-d)</code>。本页 e = 1。由于 <code>F_y(E_B)=-5/12\ne0</code>，可以用</p>
<p><img src="equations/math-270af48d595c.svg" alt="数学公式" /></p>
<p>作局部坐标。这是位置与速度的坐标变换，时间没有重标度。反解 y：</p>
<p><img src="equations/math-1590100c5494.svg" alt="数学公式" /></p>
<p>由链式法则 <code>\dot v=F_xF+F_yG</code> 得到精确表达式</p>
<p><img src="equations/math-fc3c1b83b80c.svg" alt="数学公式" /></p>
<p>在 <code>x=z=1/5,v=0,k=1,m=17/5</code> 求导：</p>
<p><img src="equations/math-fd1d7bcc6f9f.svg" alt="数学公式" /></p>
<p>所以在临界参数下，局部场是</p>
<p><img src="equations/math-598a672d4b77.svg" alt="数学公式" /></p>
<p>近恒等变换</p>
<p><img src="equations/math-ab3ece1e1434.svg" alt="数学公式" /></p>
<p>消去二阶 <code>V^2</code> 项，并保留 <code>\dot U=V</code>，两个关键二次系数仍为 3 和 <code>-13/12</code>。因此 regular BT 所需的 <code>a_{20}b_{11}\ne0</code> 成立。这里没有把任何原始参数设成 1，也没有把时间或关键系数重新归一化。</p>
<p><strong>为什么临界点本身不稳定？</strong> 在 u &gt; 0 且 v 介于 <code>u^{3/2}</code> 与 <code>2u^{3/2}</code> 之间，考察边界函数 <code>v-cu^{3/2}</code> 的时间导数。其最低阶为</p>
<p><img src="equations/math-9ff65a001da5.svg" alt="数学公式" /></p>
<p>在下边界 c = 1 它为正，在上边界 c = 2 它为负。因此足够靠近原点时，这两条边界夹住一片向外流动的区域；其中 <code>\dot u=v\ge u^{3/2}&gt;0</code>，轨迹最终离开固定的小邻域。可以从任意靠近原点的位置进入这片区域，所以该 BT 平衡点不稳定。</p>
</details></td></tr>
</tbody></table>

### 11.3 k 和 m 是否真正给出两个独立展开方向？

<table><thead><tr><th width="50%">左列：论文的数学分析流程</th><th width="50%">右列：本模型的逐步代入</th></tr></thead><tbody>
<tr><td><strong>1. 论文方法 / 数学条件</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>BT 是余维二情形：要证明两个独立物理参数可以展开正规形中两个独立的临界方向，需计算参数展开映射的秩。</p></td><td><strong>1. 我们对原方程做的工作</strong><p>在本模型以 (k,m) 为参数，对局部方程的相应常数与线性项求导，得到展开矩阵，行列式 271/1224≠0。</p></td></tr>
<tr><td><strong>2. 论文方法 / 数学条件</strong><p>非零幂零 Jacobian、有效二次系数和满秩双参数展开三者合用，才构成完整的 BT 分类依据。</p></td><td><strong>2. 我们对原方程做的工作</strong><p>我们将这三项都代回同一个原始模型，所以 (k,m)=(1,3.4) 在报告条件下为 Regular BT，而不仅是两条曲线视觉相接。</p><details><summary><strong>具体数学说明：11.3 的完整推导</strong></summary>
<p>沿用精确 H，在固定基准位置 z = 1/5 定义</p>
<p><img src="equations/math-c9da021064fe.svg" alt="数学公式" /></p>
<p>先消去二次 <code>V^2</code> 项，再平移 U 消去一次位移项后，局部展开参数的一阶部分为</p>
<p><img src="equations/math-89cf9d4e3601.svg" alt="数学公式" /></p>
<p>这里的 μ 是原始参数位移的局部组合，不是无量纲化变量。由于只计算一阶参数导数，式中的 <code>a_{20},b_{11},c_{02}</code> 取临界值即可。在 (k,m) = (1,17/5) 处得到</p>
<p><img src="equations/math-503f6d76e4c8.svg" alt="数学公式" /></p>
<p>所以这两个实际参数能够独立调节局部展开。作为原始坐标下的另一个代数交叉检查，直接计算</p>
<p><img src="equations/math-9711c20f527c.svg" alt="数学公式" /></p>
<p>后一个等式支持临界方程的正则性，但不能替代上一节的二次系数检验。完整逻辑是：<strong>非零幂零线性部分 → 两个关键二次系数非零 → 二参数展开满秩。</strong> 这些条件共同允许使用 regular BT 定理。</p>
<p>该定理描述 BT 附近 fold、Hopf 和鞍同宿曲线在闭包中的汇合。当前图绘出前两条；它没有计算远离 BT 的某个具体同宿连接，也没有给出所有全局周期轨道。</p>
<p><a href="verify_bt.py">verify_bt.py</a> 从原始 F、G 自动构造 H，并用 SymPy 的精确有理数检查上述二次系数、展开矩阵和两个行列式。</p>
</details></td></tr>
</tbody></table>

### 11.4 为什么图上的两条曲线相切，又为何先 fold、再 Hopf？

<table><thead><tr><th width="50%">左列：论文的数学分析流程</th><th width="50%">右列：本模型的逐步代入</th></tr></thead><tbody>
<tr><td><strong>1. 论文方法 / 数学条件</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>文献的双参数分岔延拓分别求 Fold: P=P_X=0 与 Hopf: P=0,T=0,D&gt;0；两条曲线在 BT 附近以相同一阶切线相遇。</p></td><td><strong>1. 我们对原方程做的工作</strong><p>对本模型的 P、T 联立求得两条临界曲线，BT 处两者均有 dm/dk=3/5；在 BT 本身 D=0，不属于普通 Hopf 点。</p></td></tr>
<tr><td><strong>2. 论文方法 / 数学条件</strong><p>二维参数图中的一条竖线固定 k，再沿 m 变化，代表一系列不同自治系统而不是单个系统的时间轨迹。</p></td><td><strong>2. 我们对原方程做的工作</strong><p>固定 k=0.98 增大 m，先经过 Fold 产生低密度 Sink 与 Saddle，再经过 Hopf 使新 Sink 失稳。</p><details><summary><strong>具体数学说明：11.4 的完整推导</strong></summary>
<p>在 BT 点，平衡多项式的偏导数是</p>
<p><img src="equations/math-9307058a1502.svg" alt="数学公式" /></p>
<p>不论沿 fold 还是零迹曲线，都满足 <code>P(X(k),k,m(k))=0</code>。对 k 求导后，在临界点有</p>
<p><img src="equations/math-6e78e6f379b9.svg" alt="数学公式" /></p>
<p>因此两条曲线在参数平面具有同一条切线。继续分别微分它们的第二条约束，得到</p>
<p><img src="equations/math-af11d7155a59.svg" alt="数学公式" /></p>
<p>沿零迹曲线再求行列式的总导数：</p>
<p><img src="equations/math-9c0ce887085f.svg" alt="数学公式" /></p>
<p>所以在 BT 附近的 k &lt; 1 一侧，零迹曲线有 D &gt; 0，可对应 Hopf；向 k &gt; 1 延伸的零迹曲线具有 D &lt; 0，不能称为 Hopf。图中只把符合正行列式条件的一侧画成 Hopf 曲线。</p>
<p>固定 k = 0.98 后，使用原始参数求根得到</p>
<p><img src="equations/math-4ef35dbc079c.svg" alt="数学公式" /></p>
<p>在 fold 附近 <code>P_m=X&gt;0,P_{XX}&lt;0</code>，因此新的一对根出现在 m 较大的一侧。较小根有 <code>P_X&gt;0</code>，较大根有 <code>P_X&lt;0</code>，后者是鞍点。前者在初生时迹为负，随后经过 Hopf 变为正迹。</p>
<p>对这个有限距离截面的 Hopf 点独立计算，得到</p>
<p><img src="equations/math-2a79134096aa.svg" alt="数学公式" /></p>
<p><img src="equations/math-7b40930130e8.svg" alt="数学公式" /></p>
<p>这三个数采用与 P9 相同的“原始时间、<code>q_1=1</code>”约定，但对本参数族重新求导和计算。其符号独立确认该切片的穿越非退化，并在 Hopf 阈值略大的一侧产生吸引小周期轨道。<a href="verify_bt_slice.py">verify_bt_slice.py</a> 给出计算设置；这些小数是数值交叉检查，BT 点本身的正则性由前面的精确计算建立。</p>
<p>图中 A、B、C 的各根都重新计算了迹和行列式；详见 <a href="figures/bt-samples.json">样本数据</a>。这说明两次穿越分别改变“平衡点数”和“已有平衡点的稳定性”。</p>
</details></td></tr>
</tbody></table>

### 11.5 为什么高密度吸引点不受这两次碰撞影响？

<table><thead><tr><th width="50%">左列：论文的数学分析流程</th><th width="50%">右列：本模型的逐步代入</th></tr></thead><tbody>
<tr><td><strong>1. 论文方法 / 数学条件</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>局部 BT 定理控制的是退化平衡点附近；另一个分离且双曲的平衡分支，由隐函数定理和特征值连续性仍可在附近参数存活。</p></td><td><strong>1. 我们对原方程做的工作</strong><p>在 BT 参数处我们单独检查 X=1/2 的高密度共存点，T&lt;0、D&gt;0，因而局部为 Sink。</p></td></tr>
<tr><td><strong>2. 论文方法 / 数学条件</strong><p>不应把低密度分支上的 Fold 与 Hopf 临界性质无条件传递给另一简单根。</p></td><td><strong>2. 我们对原方程做的工作</strong><p>因为高密度根与 BT 重根分离并保持双曲，k=0.98 邻域中这条 Sink 分支跨越上述两事件仍然存在。</p><details><summary><strong>具体数学说明：11.5 的完整推导</strong></summary>
<p>在 BT 参数下，另一个平衡点是</p>
<p><img src="equations/math-5bd6d834abbf.svg" alt="数学公式" /></p>
<p>原始 Jacobian 给出</p>
<p><img src="equations/math-6d89077513cc.svg" alt="数学公式" /></p>
<p>所以它是双曲吸引焦点。又因为</p>
<p><img src="equations/math-6a41c09e70ee.svg" alt="数学公式" /></p>
<p>隐函数定理保证这条高密度平衡分支随参数光滑延续。严格负迹与正行列式在足够小邻域内保持；A、B、C 三个实际样本也分别核验了这些符号。</p>
<p>因此，低密度附近发生 fold 和 Hopf，并不意味着整个模型只剩振荡，或高密度平衡也失稳。不同吸引状态可以同时存在，初始条件的作用由 P13–P14 的吸引域分析继续说明。</p>
<p><strong>报告对应与复算：</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">报告 PDF</a> 的 Theorem 3.3(vi)、Theorem 3.4(iv)，<a href="../references/report-v9/Report_Group2_v9.tex">TeX 原稿</a> 中 <code>bt:candidate</code>、<code>bt:rank</code>、<code>bt:exact-rank</code>。精确推导见 <a href="verify_bt.py">verify_bt.py</a>，有限切片检验见 <a href="verify_bt_slice.py">verify_bt_slice.py</a>，双语曲线与样本由 <a href="figures/bt-curves.py">bt-curves.py</a> 生成。</p>
</details></td></tr>
</tbody></table>

