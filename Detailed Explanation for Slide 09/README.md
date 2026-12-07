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

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

**每一步都从左往右对应。** 左列是调研的理论工作中真正使用的数学判据和计算流程；右列在同一行代入原始有量纲方程，给出我们得到的条件与系数。所有高阶推导在对应右栏直接展开。

### 9.1 先跟踪平衡点，再检查线性特征值

<table><thead><tr><th width="50%">左列：论文与专著的分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献中的步骤</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Hopf 分析先沿参数连续追踪同一条简单的共存平衡分支，确保是在一个平衡点上观察特征值穿越。</p></td><td><strong>1. 我们的代入 / 验证</strong><p>固定 (r,k,α,β,e,d)=(1,1,10,6/25,1,2)，变化 m；P(X;m)=0、Y=mX/2−6/25，在 m_H=24/5 得 (X,Y)=(1/5,6/25)。</p></td></tr>
<tr><td><strong>2. 文献中的步骤</strong><p>纯虚谱判据要求在该平衡点 T=0、D&gt;0，进而 λ=±i√D；它只是 Hopf 检验的第一步。</p></td><td><strong>2. 我们的代入 / 验证</strong><p>对原模型 Jacobian 得到 T=0、D=7/5&gt;0，所以特征值是 ±i√(7/5)；后面还要验证横截性与三次系数。</p><details><summary><strong>具体数学说明：9.1 的完整计算</strong></summary>
<p>记原始右端为 F、G。本页不改变变量尺度或时间：</p>
<p><img src="equations/math-9cdad4ba1a19.svg" alt="数学公式" /></p>
<p>在共存平衡点，第二个方程给出</p>
<p><img src="equations/math-4c41afeaa784.svg" alt="数学公式" /></p>
<p>把它代入猎物方程，得到 P5 的三次多项式：</p>
<p><img src="equations/math-2fedaff92476.svg" alt="数学公式" /></p>
<p>可行性要求 <code>s&lt;X&lt;1</code>，其中 <code>s=12/(25m)</code>。区间两端有 <code>P(s)=-sf(s)&lt;0&lt;P(1)=m(1-s)</code>。此外</p>
<p><img src="equations/math-69050e6b4c49.svg" alt="数学公式" /></p>
<p>因此在 m = 4.8 附近，导数严格为正，恰有一个可行简单根。这里先确认“同一个平衡点分支”能够光滑跟踪，后面才能讨论沿分支的迹怎样变化。</p>
<p>把 <code>m=24/5,X=1/5</code> 代入，P 为零，且 <code>Y=6/25&gt;0</code>。临界 Jacobian 是</p>
<p><img src="equations/math-a9b9839a2a56.svg" alt="数学公式" /></p>
<p>所以</p>
<p><img src="equations/math-ba0d4228d61e.svg" alt="数学公式" /></p>
<p>这一步只找到了 Hopf 候选点。横穿条件和非线性系数仍要分别检查。</p>
</details></td></tr>
</tbody></table>

### 9.2 迹是否真正穿过零？

<table><thead><tr><th width="50%">左列：论文与专著的分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献中的步骤</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Kuznetsov 的横截条件检查沿移动平衡分支的总导数 dT(X(m),m)/dm，不能只取定点的偏导数 ∂T/∂m。</p></td><td><strong>1. 我们的代入 / 验证</strong><p>隐式求导 P(X(m);m)=0 得 X′(m_H)=−1/7，继续用链式法则得 T̂′(m_H)=61/168&gt;0。</p></td></tr>
<tr><td><strong>2. 文献中的步骤</strong><p>二维共轭特征值的实部是 T/2，因此实际穿越速度等于 T̂′/2，正值表示增大 m 会使吸引平衡点失稳。</p></td><td><strong>2. 我们的代入 / 验证</strong><p>本模型 d(Re λ)/dm=61/336&gt;0，与图中绿色分支在 m=4.8 从实线变虚线对应。</p><details><summary><strong>具体数学说明：9.2 的完整计算</strong></summary>
<p>平衡点的迹可以写成两个自变量的函数：</p>
<p><img src="equations/math-10372cf8a3da.svg" alt="数学公式" /></p>
<p>真正关心的是 <code>\widehat T(m)=T_{\rm br}(X(m),m)</code>。m 变化时，公式中的 m 和平衡坐标 X 都在变化，因此</p>
<p><img src="equations/math-0df14584abcd.svg" alt="数学公式" /></p>
<p>由 <code>P(X(m);m)=0</code> 得</p>
<p><img src="equations/math-4dc6a17e5782.svg" alt="数学公式" /></p>
<p>在临界点，两个偏导数分别是</p>
<p><img src="equations/math-a8b80ef09cf6.svg" alt="数学公式" /></p>
<p>于是</p>
<p><img src="equations/math-6c2e281ff085.svg" alt="数学公式" /></p>
<p>临界点附近两个特征值仍为共轭复数，共同实部是 <code>\widehat T/2</code>。因此平衡点在 m 增大经过 4.8 时，由 sink 变为 source。仅固定 <code>X=1/5</code> 对 m 求偏导会得到负数 <code>-5/24</code>，并错误地判断穿越方向。</p>
<p><strong>为什么这是这条消费路径上唯一的可行零迹点？</strong> 在平衡分支上先消去 m：</p>
<p><img src="equations/math-2008ac58d02e.svg" alt="数学公式" /></p>
<p>直接因式分解得到</p>
<p><img src="equations/math-807e376d54ea.svg" alt="数学公式" /></p>
<p>可行的零迹点必须在 <code>0&lt;X&lt;x_p=9/20</code>，因为零迹要求 <code>Xf'(X)=2f(X)/m&gt;0</code>。上式三次因子的判别式为 <code>-214501937500&lt;0</code>，故只有一个实根；它在 1 与 2 之间，因为两端值异号。因此这个因子在所需区间内没有零点，唯一候选点就是 <code>X=1/5</code>。</p>
</details></td></tr>
</tbody></table>

### 9.3 非线性项怎样决定新轨道吸引还是排斥？

<table><thead><tr><th width="50%">左列：论文与专著的分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献中的步骤</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Kuznetsov §5.4 的 Hopf 三次系数由 A、B、C、q、p、h₁₁、h₂₀ 最终形成 G₂₁，必须保持明确的归一化。</p></td><td><strong>1. 我们的代入 / 验证</strong><p>我们对 F、G 作二三阶求导，采用 q₁=1、⟨p,q⟩=1，计算 c_H=Re(G₂₁)/2=−1525/168。</p></td></tr>
<tr><td><strong>2. 文献中的步骤</strong><p>c_H&lt;0 只说明临界处振幅非线性向内，只有与横截方向结合才能分类 Supercritical Hopf。</p></td><td><strong>2. 我们的代入 / 验证</strong><p>结合前一步 T̂′&gt;0，证明 m&gt;m_H 一侧出现稳定小极限环；右栏保留所有具体高阶导数和独立核验。</p><details><summary><strong>具体数学说明：9.3 的完整计算</strong></summary>
<p>在临界平衡点作局部平移 <code>\xi=(x-1/5,y-6/25)^{\mathsf T}</code>，把向量场记为 <code>\mathcal F=(F,G)^{\mathsf T}</code>。Taylor 展开为</p>
<p><img src="equations/math-af41eba69a99.svg" alt="数学公式" /></p>
<p><code>\mathcal B</code>、<code>\mathcal C</code> 分别收集二阶与三阶偏导数，本身不再包含 <code>1/2</code>、<code>1/6</code>。例如</p>
<p><img src="equations/math-d222e6fe03b9.svg" alt="数学公式" /></p>
<p>本模型的二阶导数是</p>
<p><img src="equations/math-9da084f95230.svg" alt="数学公式" /></p>
<p>非零三阶导数及其对称排列是</p>
<p><img src="equations/math-945a8c81ef3a.svg" alt="数学公式" /></p>
<p>令 <code>\omega=\sqrt{7/5}</code>。可选择</p>
<p><img src="equations/math-e73618d6fc1e.svg" alt="数学公式" /></p>
<p>它们满足 <code>Aq=i\omega q</code>、<code>A^{\mathsf T}p=-i\omega p</code> 与 <code>\bar p^{\,T}q=1</code>。这确定了复振幅坐标的尺度。</p>
<p>先计算消去二阶项所需的两个向量：</p>
<p><img src="equations/math-3bcb1c102e27.svg" alt="数学公式" /></p>
<p>再把三阶项与二阶项引起的修正一起投影到临界模态：</p>
<p><img src="equations/math-729bd7bc99fc.svg" alt="数学公式" /></p>
<p>因此，原始时间中的振幅三次系数是</p>
<p><img src="equations/math-a2d002adf627.svg" alt="数学公式" /></p>
<p>不同资料可能使用 <code>\ell_1=c_H/\omega</code>，或者使用实振幅 <code>R=2\rho</code> 下的系数 <code>c_R=c_H/4</code>。这些数值不能直接混用。本页固定原始时间和 <code>\rho=|w|</code> 的约定；局部坐标展开以 <code>\xi=wq+\bar w\bar q+O(|w|^2)</code> 开始。</p>
<p>运行 <code>python3 verify_hopf.py</code> 可逐一检查平衡点、特征向量归一化、张量、两个中间向量及上述有理数结果。它验证代数代入，局部周期轨道的存在结论仍来自满足条件后的 Hopf 定理。</p>
</details></td></tr>
</tbody></table>

### 9.4 合并检验，得到周期轨道的方向与稳定性

<table><thead><tr><th width="50%">左列：论文与专著的分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献中的步骤</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Hopf 正规形的幅度方程 ρ̇=μρ+c_Hρ³+… 给出非零振幅 ρ²≈−μ/c_H；再检验幅度方程导数判断周期轨道稳定性。</p></td><td><strong>1. 我们的代入 / 验证</strong><p>当 m&gt;m_H，μ&gt;0、c_H&lt;0；原 Sink 变成 Source，同时出现稳定的小振幅周期轨道。</p></td></tr>
<tr><td><strong>2. 文献中的步骤</strong><p>数值分岔图要分开表示平衡分支与周期轨道的最大/最小值，两组曲线不是同一个数学对象。</p></td><td><strong>2. 我们的代入 / 验证</strong><p>图中橙色空心圆是某个 m 下同一周期轨道的猎物上、下极值，不是两个新的平衡点；数值轨迹与复算图保留。</p><details><summary><strong>具体数学说明：9.4 的完整计算</strong></summary>
<p>令 <code>\Delta m=m-m_H</code>。正规形在原始时间中给出</p>
<p><img src="equations/math-aeda97e73f2c.svg" alt="数学公式" /></p>
<p><code>\rho=0</code> 对应平衡点；正的恒定振幅对应一条周期轨道。令非零振幅处的括号为零，得到</p>
<p><img src="equations/math-cbe8cb49eb65.svg" alt="数学公式" /></p>
<p>所以足够接近临界点时，只有 <code>\Delta m&gt;0</code> 一侧存在这一支正振幅小周期轨道。在该振幅处，径向导数的主项是</p>
<p><img src="equations/math-f80c97684dc2.svg" alt="数学公式" /></p>
<p>意味着振幅偏大时回落、偏小时增加，这就是周期轨道吸引的含义。其周期趋于</p>
<p><img src="equations/math-76012a22de77.svg" alt="数学公式" /></p>
<p>临界参数 <code>\Delta m=0</code> 时，首个有效径向项为 <code>c_H\rho^3&lt;0</code>，所以原来的平衡点是局部渐近稳定的弱焦点；不能因线性实部为零就称它为“中心”。</p>
<p>由于 <code>q_1=1</code>，猎物振荡在最低阶有 <code>x-X(m)=2\rho\cos\phi+O(\rho^2)</code>。这解释了周期轨道为什么在分岔图上对应一对极值。数值图直接积分原方程计算极值；图中远离临界点的橙点没有套用这个局部近似式。</p>
<p><strong>结论的范围。</strong> Hopf 定理给出临界点附近的一支小周期轨道。报告另外利用唯一平衡点、持续生存和 Poincaré–Bendixson 理论证明：本消费路径上每个 <code>m&gt;24/5</code> 的非平衡正轨迹均有周期极限。但这些结论仍不确定全部周期轨道的总数，也不把每个数值轨道自动认定为同一支全局延拓。</p>
</details></td></tr>
</tbody></table>

### 9.5 PPT 下方的两个 k 阈值来自另一条参数路径

<table><thead><tr><th width="50%">左列：论文与专著的分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献中的步骤</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>文献式单参数分析需固定一个参数族；不同参数族的 Hopf crossing 不能放在同一条分支上解释。</p></td><td><strong>1. 我们的代入 / 验证</strong><p>主图扫描 m；另一个族固定 (r,α,m,β,e,d)=(8/3,2,6,1,1,1)，只扫描 k。</p></td></tr>
<tr><td><strong>2. 文献中的步骤</strong><p>每个 Hopf 候选值须重新求该族的 T、D 与沿参数的谱横截性，不能照搬上一族的 c_H 数值。</p></td><td><strong>2. 我们的代入 / 验证</strong><p>第二族得到 k=2 与 k≈2.51408 两次 Hopf crossing，具体参数和谱检验在右栏展开。</p><details><summary><strong>具体数学说明：9.5 的完整计算</strong></summary>
<p>这里使用另一组固定参数。将平衡条件解为 k 关于猎物平衡密度 X 的函数，得到</p>
<p><img src="equations/math-f400ffedb230.svg" alt="数学公式" /></p>
<p>沿分支的迹为</p>
<p><img src="equations/math-057c2f2e437c.svg" alt="数学公式" /></p>
<p>两个正零点为 <code>X_1=1/2</code> 与 <code>X_2=(9+\sqrt{241})/32</code>。代入平衡条件得到</p>
<p><img src="equations/math-ae4a94ec5465.svg" alt="数学公式" /></p>
<p>报告研究的区间为 <code>19/10\le k\le13/5</code>。在此区间，<code>P_X</code> 的判别式为 <code>128(8k^2-23k+2)/(9k^2)&lt;0</code>，且首项系数为正，所以平衡点唯一而简单，<code>X'(k)&gt;0</code>。上面的迹因式分解随后给出：两个阈值之间是 source，区间内两侧是 sink。</p>
<p>两次穿越处原始时间的完整检验值是</p>
<p><img src="equations/math-3ad058f19372.svg" alt="数学公式" /></p>
<p><img src="equations/math-a3c80d229f58.svg" alt="数学公式" /></p>
<p>因此小吸引周期轨道分别出现在 <code>k_1</code> 的右侧和 <code>k_2</code> 的左侧；两个临界点本身都是吸引弱焦点。两支局部周期轨道是否连接成同一全局分支，以及恢复局部稳定后远处是否仍有周期轨道，不能只由这两次局部检验决定。</p>
<p><strong>报告对应与复算：</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">报告 PDF</a> 的 Theorem 3.3(v)、Theorem 3.5(i)–(ii)，以及 <a href="../references/report-v9/Report_Group2_v9.tex">TeX 原稿</a> 中 <code>hopf:total</code>、<code>hopf:tensor</code>、<code>hopf:shared</code>、<code>hopf:kvalues</code>。本页精确检查见 <a href="verify_hopf.py">verify_hopf.py</a>；数值曲线的复算条件写在 <a href="figures/hopf-consumption.py">绘图脚本</a> 中。</p>
</details></td></tr>
</tbody></table>

