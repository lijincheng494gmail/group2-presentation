[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 09](../Detailed%20Explanation%20for%20Slide%2009/README.md) · [下一页：Slide 11](../Detailed%20Explanation%20for%20Slide%2011/README.md)

# Slide 10 — 两条折叠曲线怎样汇合成尖点

> Two Fold Curves Meet at a Cusp

## 01 — Mathematical Questions（数学问题）

- P6 中改变一个参数会经过两个折点；同时改变两个参数时，这些折点怎样排列？
- 为什么尖点区域里面有三个共存平衡点，外面只有一个？
- 尖点处的三重根只是代数现象，还是能判断种群是否向它靠近？

**先辨认图的空间。** 左图横轴 m 和纵轴 β 都是模型参数；一个点表示一套模型。曲线表示“这套参数下有两个平衡点正在碰撞”。它们汇合的 cusp（尖点）表示三个平衡点同时碰到一起。平衡点本身的种群坐标另写为 (X,Y)。

## 02 — Main Results（核心结果）

本页固定 $`(r,k,\alpha,e,d)=(1,1,10,1,2)`$，让原始参数 m、β 独立变化。尖点的位置及其种群状态是

![数学公式](equations/math-763dbc6e710c.svg)

本页下标 c 表示 cusp，与 P4 的入侵阈值符号属于不同情境。

![原始参数平面中的尖点与固定捕食强度截面](figures/cusp-curves-zh.svg)

| 尖点附近的参数位置 | 不同共存平衡点的数量 |
| --- | --- |
| 两条曲线夹成的区域内部 | 3 个简单平衡点 |
| 区域外部 | 1 个简单平衡点 |
| 曲线上，尚未到尖点 | 2 个不同平衡点：一个二重根和一个简单根 |
| 尖点本身 | 1 个位置，重数为 3 |

**读图：** 左图绿色区域有三个平衡点。右图沿左图的竖虚线固定 m = 3.4，只改变 β；一条竖线与平衡分支的交点数给出该参数下的平衡点数。曲线颜色用来区分碰撞分支，不单独表示稳定性。

尖点处满足 $`P=P_X=P_{XX}=0`$。进一步计算得到一个负的横向特征值与一个向内的中心三次项，所以**这个三重平衡点局部渐近稳定**。这并不声称所有正初始状态都趋向它。

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

**左列是文献中具体的数学流程，右列是我们如何在原模型中执行完全对应的步骤。** 按编号逐行阅读；根的重数、非退化条件、模型代数、正规形系数和复算证据，都留在对应右栏的「具体数学说明」里。

### 10.1 从平衡多项式定位三重根

<table><thead><tr><th width="50%">左列：论文的数学分析流程</th><th width="50%">右列：本模型的逐步代入</th></tr></thead><tbody>
<tr><td><strong>1. 论文方法 / 数学条件</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>Kuznetsov (1998) §8.2 从普通 Fold 的进一步退化开始：检查 P=P_X=P_XX=0，并以非零 P_XXX 确认三重根。</p></td><td><strong>1. 我们对原方程做的工作</strong><p>联立本模型 P、P_X、P_XX，精确得到 X=0.30、(m,β)=(3.7,0.135)；代入 Y=emX/d−β 得 Y=0.42，位于正象限。</p></td></tr>
<tr><td><strong>2. 论文方法 / 数学条件</strong><p>三重根还须确认三次系数及非临界横向特征值非零，才能从代数退化进入动力系统分类。</p></td><td><strong>2. 我们对原方程做的工作</strong><p>对本模型 P_XXX=6rα/k&gt;0；横向谱由重根处的 T 表示，在 10.4 的中心流形计算中具体核对。</p><details><summary><strong>具体数学说明：10.1 的完整推导</strong></summary>
<p>共存条件先给出</p>
<p><img src="equations/math-7348daf136ef.svg" alt="数学公式" /></p>
<p>三重根意味着三条等式在同一个位置成立：</p>
<p><img src="equations/math-2b22fd291675.svg" alt="数学公式" /></p>
<p>从最后一条开始逐步代入：</p>
<p><img src="equations/math-4b3860e1437d.svg" alt="数学公式" /></p>
<p><img src="equations/math-388af34ece72.svg" alt="数学公式" /></p>
<p>这不是不可行的代数根。此时</p>
<p><img src="equations/math-f309cc70c630.svg" alt="数学公式" /></p>
<p>而且</p>
<p><img src="equations/math-cfe7fea08920.svg" alt="数学公式" /></p>
<p>因此它恰好是三重根，不是更高阶退化。下面还要核对：两个参数是否真正提供两个独立变化方向，以及二维动力学是否具有一维中心方向。</p>
</details></td></tr>
</tbody></table>

### 10.2 两个参数怎样展开这个三重根？

<table><thead><tr><th width="50%">左列：论文的数学分析流程</th><th width="50%">右列：本模型的逐步代入</th></tr></thead><tbody>
<tr><td><strong>1. 论文方法 / 数学条件</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>Kuznetsov 的 Cusp 双参数正规形以局部平移 u=X−z 展开，并要求两个独立参数分别能够控制常数项与 u 的线性项。</p></td><td><strong>1. 我们对原方程做的工作</strong><p>令 b=β−0.135、v=m−3.7，原平衡多项式恰化为 10u³+vu+(3v/10−2b)=0；这是代数平移而非原微分方程无量纲化。</p></td></tr>
<tr><td><strong>2. 论文方法 / 数学条件</strong><p>检查参数到“常数项、线性项”的系数映射 Jacobian 非零，排除两参数实际只有一个独立展开方向的退化。</p></td><td><strong>2. 我们对原方程做的工作</strong><p>本模型系数映射行列式为 −2≠0，故 (m,β) 真正提供了两个独立的 Cusp 展开方向。</p><details><summary><strong>具体数学说明：10.2 的完整推导</strong></summary>
<p>取局部位移</p>
<p><img src="equations/math-7c6e1e55d788.svg" alt="数学公式" /></p>
<p>这只是记录“离临界值多远”，没有对原始状态、参数或时间做无量纲化。直接展开得到精确恒等式</p>
<p><img src="equations/math-0bea5e5a9865.svg" alt="数学公式" /></p>
<p>令一次项系数为 <code>a_1=v</code>，常数项系数为 <code>a_0=3v/10-2b</code>。它们对原始参数位移的导数是</p>
<p><img src="equations/math-650ce19fba8a.svg" alt="数学公式" /></p>
<p>因此改变 m、β 确实能够独立改变这两个系数。它们不是两个看似不同、实际上只沿同一方向变化的控制量。</p>
<p>三次式 <code>10u^3+vu+a_0</code> 的判别式为</p>
<p><img src="equations/math-94373ca3c810.svg" alt="数学公式" /></p>
<p>于是 <code>\Delta&gt;0</code> 给出三个不同实根，<code>\Delta&lt;0</code> 给出一个实根。在临界参数附近，这些根都接近 <code>X_c=3/10</code>；由于临界点严格满足 <code>s&lt;X&lt;k,Y&gt;0</code>，足够小邻域中的实根也都保持可行。因此这里的实根数量就是共存平衡点数量。</p>
<p>边界上 <code>\Delta=0</code>。除原点外是一个二重根加一个简单根；<code>v=a_0=0</code> 处三者合并为三重根。几何上的尖区域由</p>
<p><img src="equations/math-02de7241895d.svg" alt="数学公式" /></p>
<p>描述，因此它只能出现在 <code>v&lt;0</code>，即 <code>m&lt;3.7</code> 一侧。上面的参数坐标换算会倾斜这个区域，形成左图所见的尖点。</p>
</details></td></tr>
</tbody></table>

### 10.3 两条折叠曲线及一条可复算的截面

<table><thead><tr><th width="50%">左列：论文的数学分析流程</th><th width="50%">右列：本模型的逐步代入</th></tr></thead><tbody>
<tr><td><strong>1. 论文方法 / 数学条件</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>对二维参数的 Fold 曲线，文献使用 P=P_X=0 消去平衡密度，获得参数平面上的折叠边界；Cusp 是这些边界的共同尖端。</p></td><td><strong>1. 我们对原方程做的工作</strong><p>以碰撞根 z 参数化本模型 P(z;m,β)=P_X(z;m,β)=0，得到可直接画出的 m(z)、β(z)；两支在 z=0.3 处汇合。</p></td></tr>
<tr><td><strong>2. 论文方法 / 数学条件</strong><p>Kuznetsov 的三次正规形将参数空间划分为楔形内的三个实根与外侧的一个实根；边界上出现二重根。</p></td><td><strong>2. 我们对原方程做的工作</strong><p>我们重新检查每组参数下满足 s&lt;X&lt;k 的根：尖点楔内三个可行共存点，外部一个，普通 Fold 曲线上二重根加单根。</p><details><summary><strong>具体数学说明：10.3 的完整推导</strong></summary>
<p>设 z 是二重根。由 <code>P_X(z)=0</code> 解得</p>
<p><img src="equations/math-47106af6ffc7.svg" alt="数学公式" /></p>
<p>代回 <code>P(z)=0</code>，得到</p>
<p><img src="equations/math-989e4927ec26.svg" alt="数学公式" /></p>
<p>左图用这两条精确代数公式绘制，未凭视觉手画曲线。z 小于 0.3 的一侧对应低密度两根碰撞；z 大于 0.3 的一侧对应高密度两根碰撞。因为</p>
<p><img src="equations/math-6748d6a4a375.svg" alt="数学公式" /></p>
<p>两者在 z = 0.3 同时为零。局部平移形式进一步给出</p>
<p><img src="equations/math-e50f3a6b3abd.svg" alt="数学公式" /></p>
<p>这就是尖点的二次／三次参数关系。附近非尖点处 <code>P_{XX}\ne0</code>，迹由连续性保持负值，因此相应碰撞确实是普通 saddle-node。</p>
<p>在图中的截面 m = 3.4 上，两个碰撞分别是</p>
<p><img src="equations/math-4e94892ac469.svg" alt="数学公式" /></p>
<p>因此 β 从 0.07 增到 0.11 时，不同共存平衡点的数量依次为</p>
<table><tbody><tr><td>β</td><td>0.07</td><td>0.08</td><td>0.09</td><td>0.10</td><td>0.11</td></tr><tr><td>不同平衡点数</td><td>1</td><td>2</td><td>3</td><td>2</td><td>1</td></tr></tbody></table>
<p>例如 β = 0.09 时，三个猎物坐标为 <code>(3-\sqrt3)/10</code>、<code>3/10</code>、<code>(3+\sqrt3)/10</code>。每个坐标再通过 <code>Y=1.7X-\beta</code> 恢复相应捕食者密度。</p>
</details></td></tr>
</tbody></table>

### 10.4 为什么三重平衡点局部吸引？

<table><thead><tr><th width="50%">左列：论文的数学分析流程</th><th width="50%">右列：本模型的逐步代入</th></tr></thead><tbody>
<tr><td><strong>1. 论文方法 / 数学条件</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>三重根的存在与稳定性是两类问题。Kuznetsov 的中心流形法必须同时考虑非临界特征方向和约化方程的三次项。</p></td><td><strong>1. 我们对原方程做的工作</strong><p>我们在尖点计算 T=−227/370&lt;0，并在原时间中得到 u̇=−(5600/227)u³+O(u⁴)，两个方向都收缩。</p></td></tr>
<tr><td><strong>2. 论文方法 / 数学条件</strong><p>只有横向指数衰减与中心方向非线性吸引共同成立，才可说整个二维共存平衡点局部渐近稳定。</p></td><td><strong>2. 我们对原方程做的工作</strong><p>因此本模型的 (X,Y)=(0.30,0.42) 局部吸引；完整展开保留 Jacobian、中心系数和可行性验证。</p><details><summary><strong>具体数学说明：10.4 的完整推导</strong></summary>
<p>在临界平衡点，Jacobian 为</p>
<p><img src="equations/math-330259c63927.svg" alt="数学公式" /></p>
<p>其行列式为零，迹为</p>
<p><img src="equations/math-45dac6970647.svg" alt="数学公式" /></p>
<p>两个特征值是 <code>0,-227/370</code>。非零特征值方向已经收缩；零特征值方向需要三次项。</p>
<p>记原始猎物方程为 <code>\dot x=F(x,y)</code>。由于 <code>F_y(E_c)\ne0</code>，<code>u=x-X_c,w=F(x,y)</code> 是有效局部坐标，且 <code>\dot u=w</code>。在 <code>w=0</code> 上，第二个方程具有</p>
<p><img src="equations/math-87dc6ab51d41.svg" alt="数学公式" /></p>
<p>在原点附近，<code>\dot w</code> 的线性 w 项为 <code>T_cw</code>。把中心流形写成 <code>w=h(u)=a_3u^3+O(u^4)</code>，代入不变性条件 <code>h'(u)h(u)=\dot w</code>。三次项必须满足</p>
<p><img src="equations/math-81e129cbdafd.svg" alt="数学公式" /></p>
<p>于是中心方向的原始时间动力学为</p>
<p><img src="equations/math-473461c1c351.svg" alt="数学公式" /></p>
<p>u 为正时主项使它减小，为负时使它增大，双方均朝原点运动。加上横向方向的收缩，就得到局部渐近稳定性。</p>
<p>附近三简单根区域内，迹继续为负；根处斜率依次为正、负、正，故两个外侧点局部吸引，中间点为鞍点。这是临界点附近的进一步结论。尖点本身的吸引并不等于全局吸引，也不适用于 P8 中“横向特征值也为零”的另一类三重根。</p>
<p><strong>报告对应与复算：</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">报告 PDF</a> 的 Theorem 3.4(iii)，<a href="../references/report-v9/Report_Group2_v9.tex">TeX 原稿</a> 中 <code>prop:cusp-example</code> 与 <code>eq:local-centre</code>。运行 <a href="verify_cusp.py">verify_cusp.py</a> 可精确核验三重根、展开秩、横向特征值和中心三次系数；<a href="figures/cusp-curves.py">绘图脚本</a> 直接从上述多项式生成两种语言的图。</p>
</details></td></tr>
</tbody></table>

