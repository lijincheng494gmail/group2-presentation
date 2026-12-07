[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 02](../Detailed%20Explanation%20for%20Slide%2002/README.md) · [下一页：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README.md)

# Slide 03 — 捕食者入侵、灭绝与持续生存

> 捕食者入侵与一致持续生存的共同阈值

从边界平衡点和入侵增长率出发，得到捕食者灭绝与两种群一致持续生存的完整条件。

## 01 — Mathematical Questions（数学问题）

- 模型在种群灭绝边界上有哪些平衡点，各自表示什么？
- 少量捕食者进入猎物独存系统后，什么时候能够增长？
- 这个局部入侵条件，如何进一步给出所有正初始状态的灭绝或持续生存结论？

## 02 — Main Results（核心结果）

### Boundary Equilibria（边界平衡点）

猎物–捕食者模型在非负状态空间有两个边界平衡点：

![边界平衡点 E₀=(0,0) 和 E₁=(k,0)](equations/eq-005.svg)

在原点，Jacobian 及其两个特征值分别为：

![E₀ 处 Jacobian](equations/eq-014.svg)

即特征值为 $`r\gt 0`$ 和 $`-d\lt 0`$，故 **$`E_0`$ 是 Saddle（鞍点）**。在没有捕食者时，原系统限制于不变轴 $`y=0`$，化为

![\dot x=rx(1-x/k)(1+\alpha x).](equations/math-5faa79203b5d.svg)

对每个 $`x(0)\gt 0`$：在 $`0\lt x\lt k`$ 时 $`\dot x\gt 0`$，在 $`x\gt k`$ 时 $`\dot x\lt 0`$，因此

![\boxed{(x(t),0)\longrightarrow(k,0).}](equations/math-b72409c94322.svg)

这说明 $`E_1`$ 在猎物轴上吸引所有正的猎物初值；其在完整二维系统中的稳定性还取决于捕食者方向。

### Predator Invasion Threshold（捕食者入侵阈值）

对 $`y\gt 0`$，捕食者的人均净增长率为

![\frac{\dot y}{y}=\frac{emx}{\beta+y}-d.](equations/math-ff1f121f1b7c.svg)

在猎物独存状态 $`(x,y)\to(k,0)`$ 附近，其低密度极限为：

![捕食者入侵增长率的推导](equations/eq-032.svg)

由于 $`\beta\gt 0`$，该增长率的符号由 $`emk-d\beta`$ 决定：

| 参数条件 | 入侵特征值 $`\lambda_{\mathrm{inv}}`$ | 局部结果 |
|:---|:---:|:---|
| $`emk\lt d\beta`$ | $`\lt 0`$ | 稀少捕食者衰减 |
| $`emk=d\beta`$ | $`=0`$ | 非双曲临界状态 |
| $`emk\gt d\beta`$ | $`\gt 0`$ | 稀少捕食者增长 |

**关键区别：** 入侵增长率描述 $`E_1`$ 附近的**局部**行为；要推出从所有可行正初值出发的长期结论，还需要全局证明。

### Extinction vs Permanence（灭绝与持续生存）

**Extinction（灭绝）。** 若 $`emk\le d\beta`$，对任意 $`x_0\gt 0`$、$`y_0\ge0`$，都有

![(x(t),y(t))\longrightarrow(k,0).](equations/math-a40881a0ea0e.svg)

捕食者最终灭绝，猎物趋向环境容量。

**Uniform permanence（一致持续生存）。** 若 $`emk\gt d\beta`$，存在由参数决定、对所有严格正初值通用的 $`\varepsilon_x,\varepsilon_y\gt 0`$，使

![\begin{aligned} \liminf_{t\to\infty}x(t)&\ge\varepsilon_x,\\ \liminf_{t\to\infty}y(t)&\ge\varepsilon_y. \end{aligned}](equations/math-948df8299c2c.svg)

两种群长期远离灭绝边界。它们不一定收敛到一个平衡点，也可以持续振荡。

灭绝证明使用

![V(x,y)=x-k-k\ln(x/k)+y/e,](equations/math-78a86133e7a1.svg)

并沿原始模型的轨迹得到

![\dot V=-\frac r k(x-k)^2(1+\alpha x) +\frac{y(emk-d\beta-dy)}{e(\beta+y)}.](equations/math-56c973b98b8a.svg)

因此 $`emk\le d\beta`$ 时，除 $`E_1`$ 外 $`\dot V\lt 0`$，**临界等号也包含在灭绝结论中**。

对于 $`emk\gt d\beta`$，先用加权总量 $`W=ex+y`$ 建立统一最终上界，再通过低密度恢复与边界排斥性构造统一正下界。**$`\lambda_{\mathrm{inv}}\gt 0`$ 本身不能代替整个持续生存证明。**

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

两列均保留可展开的完整数学说明：左列按原文的方程和定理位置逐步计算，右列给出本模型的对应推导。原文省略而在这里补出的代数步骤已在相应位置说明。

### 3.1 · 边界平衡点与轴上动力学

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，式 (2.1)、§3.1.1、§3.2.1。</strong> 展开原论文的两条轴、四个偏导、两个边界 Jacobian 与轴上解析解。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文位置与实际模型</h4>
<p><strong>Haque (2011)，§2 式 (2.1)、§3.1.1、§3.2 的 Jacobian 与 §3.2.1（印刷页 2–3）</strong>。<a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文链接</a>。本列先完整计算论文的模型。论文采用 Logistic 猎物增长、Beddington–DeAngelis 捕食和捕食者种内竞争：</p>
<p><img src="equations/math-35865b4b8bea.svg" alt="Q=ax+by+c,\quad F_1=rx(1-x/k)-\frac{mxy}{Q},\quad F_2=\frac{emxy}{Q}-dy-hy^2." /></p>
<p>所有参数为正；<img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> 是论文中的猎物饱和参数，<img src="equations/inline-3e23e8160039.svg" alt="b" align="middle" /> 是捕食者干扰参数，<img src="equations/inline-aaa9402664f1.svg" alt="h" align="middle" /> 是捕食者种内竞争系数。它们与右列的弱阿利系数 <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" /> 是不同参数。以下逐项求导和轴上解析解补全原文压缩的计算，方程本身保持原文形式。</p>
<h4>第一步：先求两条轴上的平衡点</h4>
<p>在 <img src="equations/inline-c49641d768f5.svg" alt="y=0" align="middle" /> 上，<img src="equations/inline-3a7be619ff9a.svg" alt="F_2=0" align="middle" /> 自动成立，而</p>
<p><img src="equations/math-7d8c3a15ba6e.svg" alt="F_1(x,0)=rx(1-x/k)=0\iff x=0\ \text{or}\ x=k." /></p>
<p>在 <img src="equations/inline-794d66ff4ebd.svg" alt="x=0" align="middle" /> 上，<img src="equations/inline-24960cb25f11.svg" alt="F_1=0" align="middle" />，而</p>
<p><img src="equations/math-dcfb11e746f3.svg" alt="F_2(0,y)=-y(d+hy)=0." /></p>
<p>代数根为 <img src="equations/inline-0a15c1bda273.svg" alt="y=0,-d/h" align="middle" />；因为密度非负，只保留 <img src="equations/inline-c49641d768f5.svg" alt="y=0" align="middle" />。所以论文的两个边界平衡点恰为</p>
<p><img src="equations/math-dd6f3c3d93b9.svg" alt="E_0=(0,0),\qquad E_1=(k,0)." /></p>
<p>这里求的是两个速度同时为零的状态。轴上某一分量自动为零，不能省略另一分量的零点检验。</p>
<h4>第二步：用商法则计算原论文的全部四个偏导数</h4>
<p>分母的导数是 <img src="equations/inline-31d8d77b38bb.svg" alt="Q_x=a,Q_y=b" align="middle" />。捕食项先分别求导：</p>
<p><img src="equations/math-83870d3b070a.svg" alt="\partial_x\frac{xy}{Q}=\frac{yQ-axy}{Q^2}=\frac{y(by+c)}{Q^2},\qquad
\partial_y\frac{xy}{Q}=\frac{xQ-bxy}{Q^2}=\frac{x(ax+c)}{Q^2}." /></p>
<p>于是</p>
<p><img src="equations/math-13172486019b.svg" alt="\begin{aligned}
F_{1x}&amp;=r(1-2x/k)-\frac{my}{Q}+\frac{amxy}{Q^2},\\
F_{1y}&amp;=-\frac{mx}{Q}+\frac{bmxy}{Q^2}=-\frac{mx(ax+c)}{Q^2},\\
F_{2x}&amp;=\frac{emy}{Q}-\frac{aemxy}{Q^2}=\frac{emy(by+c)}{Q^2},\\
F_{2y}&amp;=\frac{emx}{Q}-\frac{bemxy}{Q^2}-d-2hy.
\end{aligned}" /></p>
<p>例如 <img src="equations/inline-90e02e57bc87.svg" alt="F_{2y}" align="middle" /> 中 <img src="equations/inline-75898ec86e83.svg" alt="-2hy" align="middle" /> 来自 <img src="equations/inline-a1a94987fba6.svg" alt="-hy^2" align="middle" />，不能与死亡项 <img src="equations/inline-50e09407a18b.svg" alt="-d" align="middle" /> 混为一项。将这些偏导按行对应 <img src="equations/inline-a5ac7022eae7.svg" alt="F_1,F_2" align="middle" />、按列对应 <img src="equations/inline-968e772cf168.svg" alt="x,y" align="middle" /> 放进 <img src="equations/inline-6da43b944e49.svg" alt="J" align="middle" />，就是原文 §3.2 的矩阵。</p>
<h4>第三步：在原点逐项代入，再解特征方程</h4>
<p>在 <img src="equations/inline-535f17963fb5.svg" alt="E_0" align="middle" />，<img src="equations/inline-33b0fbe5f5ed.svg" alt="Q=c&gt;0" align="middle" />；所有含 <img src="equations/inline-2d711642b726.svg" alt="x" align="middle" /> 或 <img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" /> 的捕食项为零。因此</p>
<p><img src="equations/math-116491eefc2e.svg" alt="J(E_0)=\begin{pmatrix}r&amp;0\\0&amp;-d\end{pmatrix},\qquad
\det(\lambda I-J)=(\lambda-r)(\lambda+d)." /></p>
<p>两个特征值为 <img src="equations/inline-19a6bd83b467.svg" alt="r&gt;0,-d&lt;0" align="middle" />，特征向量分别沿猎物轴、捕食者轴。线性扰动满足</p>
<p><img src="equations/math-d1d3f98d078b.svg" alt="\dot u=ru,\quad\dot v=-dv,\qquad u(t)=u_0e^{rt},\quad v(t)=v_0e^{-dt}." /></p>
<p>一个方向放大、另一个方向衰减，故原点是双曲鞍点。论文指出其稳定流形是 <img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" /> 轴；可直接用下一步的轴上方程核查。这里的“鞍点”来自两种相反的局部变化方向，而非图形看起来像某个形状。</p>
<h4>第四步：用实际一维方程解释两条轴上的运动</h4>
<p>猎物轴上是 Logistic 方程。对 <img src="equations/inline-36770cd2ea1a.svg" alt="x_0&gt;0" align="middle" />，分离变量积分得</p>
<p><img src="equations/math-25d9d021a0db.svg" alt="\frac{dx}{x(1-x/k)}=r\,dt,\qquad
\log\frac{x}{|k-x|}=rt+C," /></p>
<p><img src="equations/math-c3ee74ed0905.svg" alt="x(t)=\frac{k}{1+(k/x_0-1)e^{-rt}}\longrightarrow k." /></p>
<p>若 <img src="equations/inline-84c353038839.svg" alt="x_0&lt;k" align="middle" />，解增加；若 <img src="equations/inline-e5f58406bc56.svg" alt="x_0&gt;k" align="middle" />，解减少；若 <img src="equations/inline-a84261a19159.svg" alt="x_0=k" align="middle" />，解恒定。不会穿过平衡点，因为方程的解唯一。</p>
<p>捕食者轴上，分离变量解 <img src="equations/inline-9bf22fda14d4.svg" alt="\dot y=-dy-hy^2" align="middle" />，得到</p>
<p><img src="equations/math-11fec8dc855d.svg" alt="y(t)=\frac{d y_0e^{-dt}}{d+h y_0(1-e^{-dt})}\longrightarrow0." /></p>
<p>因此该轴上的所有非负初值都走向 <img src="equations/inline-535f17963fb5.svg" alt="E_0" align="middle" />，而正猎物轴上的初值走向 <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />。这把论文的“边界结构”具体化为可检查的方程、符号和解。</p>
<h4>第五步：计算猎物独存点的横向稳定性</h4>
<p>令 <img src="equations/inline-63067773b0e6.svg" alt="q_0=ak+c" align="middle" />。代入上面的四个偏导数：</p>
<p><img src="equations/math-c6bebae16a52.svg" alt="J(E_1)=\begin{pmatrix}-r&amp;-mk/q_0\\0&amp;emk/q_0-d\end{pmatrix}." /></p>
<p>三角矩阵的特征值就是对角元。第一项 <img src="equations/inline-1e1caaf8cf28.svg" alt="-r" align="middle" /> 表示沿猎物轴恢复；第二项才判断加入少量捕食者后会怎样。这正是下一节的入侵阈值计算。</p>
<p><strong>与右列的对应。</strong> 原文的 <img src="equations/inline-99166a718fca.svg" alt="Q=ax+by+c" align="middle" /> 在右列变成 <img src="equations/inline-ced5e520079a.svg" alt="\beta+y" align="middle" />；原文的 Logistic 增长在右列增加弱阿利因子；原文还有 <img src="equations/inline-a1a94987fba6.svg" alt="-hy^2" align="middle" />。因此两列都从各自方程求导和代入，不能直接搬用原文整个 Jacobian。</p>
<h4>补充核验：线性近似、非线性轴上结论与数值代入</h4>
<p>右列详细解释线性化原理；对原论文方程，分母至少为 <img src="equations/inline-c622de46fcfe.svg" alt="c&gt;0" align="middle" />，所以两分量在任意非负状态附近都光滑。在原文平衡点 <img src="equations/inline-a9f51566bd67.svg" alt="E" align="middle" /> 附近令扰动 <img src="equations/inline-3c131a509820.svg" alt="z=(u,v)" align="middle" />，Taylor 公式给出</p>
<p><img src="equations/math-a09b8670a472.svg" alt="F(E+z)=F(E)+DF(E)z+R(z),\qquad \|R(z)\|\le K\|z\|^2." /></p>
<p>因为 <img src="equations/inline-42ca639465c9.svg" alt="F(E)=0" align="middle" />，常数项消失。若 <img src="equations/inline-392da14b1916.svg" alt="Jq=\lambda q" align="middle" />，直接求导验证</p>
<p><img src="equations/math-8ae428315ad1.svg" alt="\frac{d}{dt}(e^{\lambda t}q)=\lambda e^{\lambda t}q=J(e^{\lambda t}q)." /></p>
<p>因此特征值描述扰动模态的增长率，而不是平衡点本身在增长。在 <img src="equations/inline-535f17963fb5.svg" alt="E_0" align="middle" />，上面的精确非线性捕食者轴解趋于零，但任意正猎物轴解趋于 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />。于是任意小的正猎物轴扰动最终都会离开原点的某个固定小邻域。这直接用论文的非线性方程证明了原点不稳定，与两个特征值的判定一致。</p>
<p>猎物轴收敛还可不依赖解析解来证明。若 <img src="equations/inline-99880f121f12.svg" alt="0&lt;x_0&lt;k" align="middle" />，唯一性阻止轨道穿过 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />，且 <img src="equations/inline-a014f1f2d8cb.svg" alt="\dot x&gt;0" align="middle" />，故有极限 <img src="equations/inline-ff9dbd8529f1.svg" alt="\ell\in[x_0,k]" align="middle" />。若 <img src="equations/inline-a90642059871.svg" alt="\ell&lt;k" align="middle" />，连续性使充分晚时 <img src="equations/inline-7f717f224a3e.svg" alt="\dot x\ge r\ell(1-\ell/k)/2&gt;0" align="middle" />，与有界性矛盾。若 <img src="equations/inline-e5f58406bc56.svg" alt="x_0&gt;k" align="middle" />，轨道递减且以下界 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /> 为界；若极限 <img src="equations/inline-47dffd315b1f.svg" alt="\ell&gt;k" align="middle" />，最终有 <img src="equations/inline-bbf3c5b9cef4.svg" alt="\dot x\le r\ell(1-\ell/k)/2&lt;0" align="middle" />，同样矛盾。最后，<img src="equations/inline-a84261a19159.svg" alt="x_0=k" align="middle" /> 时解恒为 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />。</p>
<p>该证明也给出相对于正猎物轴的稳定性：轨道始终位于 <img src="equations/inline-3078a09641b0.svg" alt="x_0" align="middle" /> 与 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /> 之间，所以 <img src="equations/inline-0a2645da66dd.svg" alt="|x(t)-k|\le|x_0-k|" align="middle" />。在完整象限中的稳定性还必须检查 3.2 的捕食者特征值。</p>
<p>作为原文模型的可复算示例，采用 Table 7 的 <img src="equations/inline-a70784f65ed1.svg" alt="r=0.806,d=0.3,h=0.01" align="middle" />，并在其区间内选 <img src="equations/inline-fc60285c6dea.svg" alt="k=100" align="middle" />。下表由精确轴上解重新计算，并非声称抄录论文图中坐标。各猎物列都取 <img src="equations/inline-10fe1475be93.svg" alt="y_0=0" align="middle" />；最后一列独立取 <img src="equations/inline-dce0da5bc13b.svg" alt="x_0=0,y_0=10" align="middle" />。</p>
<table>
<thead>
<tr>
<th><img src="equations/inline-e3b98a4da31a.svg" alt="t" align="middle" /></th>
<th style="text-align:right">猎物，<img src="equations/inline-28f3c5f43cb0.svg" alt="x_0=10" align="middle" /></th>
<th style="text-align:right">猎物，<img src="equations/inline-4b098ca9aebf.svg" alt="x_0=60" align="middle" /></th>
<th style="text-align:right">猎物，<img src="equations/inline-4cf2c9fd016c.svg" alt="x_0=140" align="middle" /></th>
<th style="text-align:right">捕食者，<img src="equations/inline-d0e213320474.svg" alt="y_0=10" align="middle" /></th>
</tr>
</thead>
<tbody>
<tr>
<td><img src="equations/inline-5feceb66ffc8.svg" alt="0" align="middle" /></td>
<td style="text-align:right">10</td>
<td style="text-align:right">60</td>
<td style="text-align:right">140</td>
<td style="text-align:right">10</td>
</tr>
<tr>
<td><img src="equations/inline-ef2d127de37b.svg" alt="5" align="middle" /></td>
<td style="text-align:right">86.209203</td>
<td style="text-align:right">98.828921</td>
<td style="text-align:right">100.510430</td>
<td style="text-align:right">1.772342</td>
</tr>
<tr>
<td><img src="equations/inline-4a44dc153642.svg" alt="10" align="middle" /></td>
<td style="text-align:right">99.716472</td>
<td style="text-align:right">99.978943</td>
<td style="text-align:right">100.009027</td>
<td style="text-align:right">0.378109</td>
</tr>
</tbody>
</table>
<p>公式证明所有可行初值的极限，表格只把已证明的轴上行为落实为具体数字。</p>

</details>
</td>
<td width="50%" valign="top">
<p>在我们的原模型令 y=0，解 x f(x)=0，非负解为 x=0,k；令 x=0 时捕食者满足 ẏ=−dy，只有 y=0。 我们的 J(E₀)=diag(r,−d)，所以 E₀ 是 Saddle；在猎物轴上 x&lt;k 时 ẋ&gt;0、x&gt;k 时 ẋ&lt;0，故正猎物轨迹趋向 E₁=(k,0)。</p>
<details><summary><strong>具体数学说明：3.1 本模型完整推导</strong></summary>
<blockquote>E₀ = (0,0) 是鞍点。没有捕食者时，任意正的猎物初始密度都趋于 E₁ = (k,0)。</blockquote>
<h6>3.1.1 边界平衡点的求解（Boundary Equilibria）</h6>
<p>对于本模型，</p>
<p><img src="equations/eq-001.svg" alt="原始捕食者—猎物方程及 f(x)"></p>
<p>所有参数为正。平衡点要求两个状态变量的导数同时为零：</p>
<p><img src="equations/eq-002.svg" alt="dx/dt = dy/dt = 0"></p>
<p><strong>情况一：猎物轴（y = 0）。</strong> 捕食者方程自动为零；猎物方程化为弱阿利增长模型。令其增长率为零：</p>
<p><img src="equations/eq-003.svg" alt="令 y = 0，求得 x = 0、k、−1/α"></p>
<p>由于种群密度不能为负，排除负根 −1/α。</p>
<p><strong>情况二：捕食者轴（x = 0）。</strong> 此时没有捕食增长。由于 d &gt; 0，捕食者方程为零只可能发生在 y = 0。</p>
<p><img src="equations/eq-004.svg" alt="令 x = 0，则 dy/dt = −dy = 0，故 y = 0"></p>
<p>因此，非负状态空间中恰有两个边界平衡点：</p>
<p><img src="equations/eq-005.svg" alt="E₀ = (0,0)，E₁ = (k,0)"></p>
<p><img src="figures/boundary-equilibria-zh.svg" alt="边界平衡点与内部平衡点的几何区别"></p>
<p><em>E₀ 表示两个种群均不存在，E₁ 表示猎物独存。内部点 E* 仅用于说明共存平衡点的位置，并不表示所有参数下都存在共存平衡点。</em></p>
<details>
<summary><b>具体数学说明：平衡点的数学定义（Equilibrium Point）</b></summary>
<p>对于二维自治微分方程，每一个状态 (x,y) 对应一个速度向量 (F(x,y),G(x,y))。平衡点是速度向量为零的状态：</p>
<p><img src="equations/eq-006.svg" alt="一般二维自治系统与平衡点条件"></p>
<p><img src="figures/equilibrium-vector-zh.svg" alt="普通状态与平衡状态的速度向量对比"></p>
<p>两个导数必须同时为零。若仅有猎物的瞬时变化率为零，而捕食者仍在变化，则整个系统并未达到平衡。</p>
<p>对于具有唯一解的自治系统，从平衡点出发的解将恒定在该点。但平衡点并不必然稳定：稳定性研究的是受到小扰动后，轨迹是否仍留在该点附近；渐近稳定性进一步要求轨迹返回该点。</p>
</details>
<details>
<summary><b>具体数学说明：边界平衡点与共存平衡点（Boundary and Coexistence Equilibria）</b></summary>
<p>由于种群密度非负，本模型的状态空间为：</p>
<p><img src="equations/eq-007.svg" alt="非负象限 Ω = [0,∞) × [0,∞)"></p>
<table><tbody><tr><td>平衡点类型</td><td>数学条件</td><td>生态意义</td></tr><tr><td>边界平衡点（Boundary Equilibrium）</td><td>x = 0 或 y = 0</td><td>至少一个种群不存在</td></tr><tr><td>共存平衡点（Coexistence Equilibrium）</td><td>x &gt; 0 且 y &gt; 0</td><td>两个种群同时存在</td></tr></tbody></table>
<p>边界平衡点属于状态空间的边界，严格正的共存平衡点位于内部。仅求解坐标轴上的方程不能确定内部平衡点的存在性或数量。</p>
</details>
<h6>3.1.2 原点 E₀ 的鞍点性质（Saddle Point）</h6>
<p><strong>Slide 03 的结论：E₀ = (0,0) 是一个鞍点。</strong></p>
<p>对于本模型，Jacobian Matrix（雅可比矩阵）为：</p>
<p><img src="equations/eq-008.svg" alt="原始模型的完整 Jacobian 矩阵"></p>
<details>
<summary><b>具体数学说明：本模型 Jacobian 矩阵的完整推导（Jacobian Matrix）</b></summary>
<p>定义两个右端函数 F、G，Jacobian 由其一阶偏导数组成：</p>
<p><img src="equations/eq-009.svg" alt="F、G 与 Jacobian 定义"></p>
<p><strong>① 计算 F 对 x 的偏导数。</strong> 固定 y，使用乘积求导法则（Product Rule）。捕食项关于 x 是线性的，其系数为 my/(β+y)。</p>
<p><img src="equations/eq-010.svg" alt="乘积求导法则与 Fₓ"></p>
<p><strong>② 计算 F 对 y 的偏导数。</strong> 猎物自身增长与 y 无关，对捕食项中的 y/(β+y) 使用商法则（Quotient Rule），再乘以 −mx。</p>
<p><img src="equations/eq-011.svg" alt="商法则与 Fᵧ"></p>
<p><strong>③ 计算 G 对 x 的偏导数。</strong> 固定 y，捕食增长关于 x 是线性的，死亡项与 x 无关，因此直接得到 Gₓ。</p>
<p><strong>④ 计算 G 对 y 的偏导数。</strong> 复用上述商法则，将结果乘以 emx，再扣除死亡项的导数 d。</p>
<p><img src="equations/eq-012.svg" alt="Gₓ 与 Gᵧ"></p>
<p>将四个偏导数分别放入矩阵的对应位置，即得到正文中的 Jacobian。</p>
</details>
<p><strong>Step 1 — 在原点计算 Jacobian</strong></p>
<p>将 Slide 03 的边界平衡点 E₀ = (0,0) 代入 Jacobian，并利用 Slide 02 的 f(0) = r。</p>
<p><img src="equations/eq-013.svg" alt="在原点计算四个偏导数"></p>
<p>因此，</p>
<p><img src="equations/eq-014.svg" alt="J(E₀) = diag(r,−d)"></p>
<p><strong>Step 2 — 计算特征值（Eigenvalues）</strong></p>
<p>求解特征方程 det(J(E₀) − λI) = 0：</p>
<p><img src="equations/eq-015.svg" alt="原点 Jacobian 的特征方程"></p>
<p>由于 r、d 均为正，得到两个异号实特征值及其对应特征向量：</p>
<p><img src="equations/eq-016.svg" alt="λ₁ = r &gt; 0、λ₂ = −d &lt; 0 及两个特征向量"></p>
<p><strong>Step 3 — 判定平衡点类型</strong></p>
<p>两个特征值均非零且符号相反。因此 E₀ 是双曲平衡点（Hyperbolic Equilibrium），根据双曲平衡点的线性化理论，它是一个鞍点（Saddle Point）。</p>
<p><img src="figures/saddle-quadrant-zh.svg" alt="原点附近的局部鞍点结构"></p>
<p><em>取 r = d = 1，绘制原点线性化系统在非负象限中的相图。橙色表示不稳定方向，蓝色表示稳定方向；曲线为该参数下线性化系统的轨迹。</em></p>
<table><tbody><tr><td>扰动方向</td><td>数学行为</td><td>生态意义</td></tr><tr><td>猎物方向</td><td>指数增长方向</td><td>在无捕食条件下，稀少猎物能够自行增长</td></tr><tr><td>捕食者方向</td><td>指数衰减方向</td><td>没有猎物时，捕食者逐渐死亡</td></tr></tbody></table>
<p><strong>结论：E₀ = (0,0) 是鞍点，且作为整体是不稳定的。</strong></p>
<details>
<summary><b>具体数学说明：鞍点的数学性质（Saddle Point）</b></summary>
<p>考虑最简单的二维线性系统，两个变量分别按指数增长和指数衰减规律变化：</p>
<p><img src="equations/eq-017.svg" alt="du/dt = u，dv/dt = −v 及其解析解"></p>
<p><img src="figures/saddle-full-plane-zh.svg" alt="线性鞍点完整平面相图"></p>
<p><em>对于这个线性例子，uv 为常数。完整平面用于说明鞍点的几何结构，生态模型只考虑非负象限。</em></p>
<p>取 u₀ = v₀ = 0.1：</p>
<table><tbody><tr><td>时间 t</td><td>u(t)</td><td>v(t)</td></tr><tr><td>0</td><td>0.1000</td><td>0.1000</td></tr><tr><td>1</td><td>0.2718</td><td>0.0368</td></tr><tr><td>2</td><td>0.7389</td><td>0.0135</td></tr><tr><td>3</td><td>2.0086</td><td>0.0050</td></tr></tbody></table>
<p>沿 v 轴的扰动衰减，沿 u 轴的扰动增长。即使 v 分量逐渐趋于零，只要初始 u 分量非零，线性轨迹最终仍会远离原点。鞍点同时具有稳定与不稳定方向，因此它作为整体是不稳定的。</p>
</details>
<details>
<summary><b>具体数学说明：线性化与 Jacobian 的数学原理（Linearisation）</b></summary>
<p>对于一般非线性自治系统，在平衡点 E* = (x*, y*) 附近引入扰动 u、v。由于平衡点处两个右端函数均为零，一阶 Taylor 展开（Taylor Expansion）给出：</p>
<p><img src="equations/eq-018.svg" alt="平衡点附近扰动的一阶 Taylor 展开"></p>
<p>这里的偏导数均在 E* 处计算；余项在二阶连续可微的条件下为二阶小量。写成矩阵形式：</p>
<p><img src="equations/eq-019.svg" alt="扰动方程的 Jacobian 矩阵形式"></p>
<p><img src="figures/jacobian-meaning-zh.svg" alt="Jacobian 四个元素的数学意义"></p>
<p>矩阵的行代表被影响的变化率，列代表发生扰动的状态变量。例如 Fᵧ 表示捕食者密度的微小变化对猎物变化速度的局部影响。</p>
<p>因此，线性化将复杂非线性系统在平衡点附近的运动近似为线性系统。对于双曲平衡点（全部特征值实部非零），线性化理论可以确定其局部动力学类型。原点的两个特征值分别为 r &gt; 0 和 −d &lt; 0，满足该条件。</p>
</details>
<details>
<summary><b>具体数学说明：特征值与局部稳定性的关系（Eigenvalues and Local Stability）</b></summary>
<p>对于线性系统，设 z 为扰动向量，v 为矩阵 J 的一个特征向量，λ 为对应特征值。沿该特征方向的解具有指数形式：</p>
<p><img src="equations/eq-020.svg" alt="线性系统、特征向量条件及指数形式的解"></p>
<p>通过求导并利用特征向量关系，可直接验证：</p>
<p><img src="equations/eq-021.svg" alt="验证指数形式满足线性微分方程"></p>
<p><img src="figures/eigenvalue-growth-zh.svg" alt="实特征值对扰动演化的影响"></p>
<p><em>初始扰动幅度为 1，对比三个实特征值对应的指数函数。</em></p>
<table><tbody><tr><td>实特征值</td><td>沿相应特征方向的扰动</td></tr><tr><td>λ &gt; 0</td><td>指数放大</td></tr><tr><td>λ &lt; 0</td><td>指数衰减</td></tr><tr><td>λ = 0</td><td>在线性系统中沿该方向保持不变</td></tr></tbody></table>
<p>对于复特征值，指数包络由其实部决定。零实部情形不能仅凭这一阶分析判断原非线性系统的稳定性。对于本模型的原点，异号实特征值已经足以确定鞍点性质。</p>
</details>
<h6>3.1.3 猎物独存状态的收敛性（Prey-only Dynamics）</h6>
<p><strong>Slide 03 的结论：无捕食者时，任意正初始猎物种群趋于 E₁ = (k,0)。</strong></p>
<p>令 y = 0。由于捕食者轴向变化率为零，猎物轴保持不变。在这条轴上，原系统简化为：</p>
<p><img src="equations/eq-022.svg" alt="猎物独存的一维微分方程"></p>
<p>对于所有 x &gt; 0，rx 与 1 + αx 均为正。因此 h(x) 的符号完全由环境限制因子 1 − x/k 决定：</p>
<p><img src="equations/eq-023.svg" alt="猎物增长率的符号分类"></p>
<p><img src="figures/prey-phase-line-zh.svg" alt="猎物独存模型的相线图"></p>
<p>低于环境容量时，猎物密度单调增加；高于环境容量时，猎物密度单调减少。结合解的唯一性与单调收敛性，得到：</p>
<p><img src="equations/eq-024.svg" alt="所有正初始猎物状态且 y(0)=0 的解收敛到 (k,0)"></p>
<p><img src="figures/prey-trajectories-zh.svg" alt="不同正初始猎物密度的时间轨迹"></p>
<p><em>数值示例：r = 1、k = 10、α = 0.4、y₀ = 0，初始猎物密度分别为 1、6、14。曲线使用四阶 Runge–Kutta 方法（RK4，时间步长 0.01）积分得到。</em></p>
<details>
<summary><b>具体数学说明：相线分析（Phase Line Analysis）</b></summary>
<p>对于一维自治方程 dx/dt = h(x)，每一个状态上的 h(x) 给出该状态的瞬时变化速度。</p>
<table><tbody><tr><td>导数符号</td><td>相线运动方向</td></tr><tr><td>h(x) &gt; 0</td><td>向右，状态增加</td></tr><tr><td>h(x) &lt; 0</td><td>向左，状态减少</td></tr><tr><td>h(x) = 0</td><td>平衡点</td></tr></tbody></table>
<p>相线分析不要求求出微分方程的解析解。对于本模型，h(x) 在 (0,k) 上为正、在 (k,∞) 上为负，因而两侧的箭头均指向 k。原点则沿正猎物轴排斥轨迹。相线描述的是限制在猎物轴上的一维动力学。</p>
</details>
<details>
<summary><b>具体数学说明：严格收敛证明（Convergence Proof）</b></summary>
<p><strong>情况一：初始密度低于环境容量。</strong> 设 0 &lt; x₀ &lt; k。此时 h(x) &gt; 0。由解的唯一性，解不能穿过平衡点 k。因此解单调递增并有上界 k。方程右端光滑、轨迹有界，解可延拓至所有正时间。由单调收敛性，存在极限 L：</p>
<p><img src="equations/eq-025.svg" alt="正初始密度小于 k 时的单调有界性和极限"></p>
<p>假设 L &lt; k。由于 L ≥ x₀ &gt; 0，h(L) 严格为正：</p>
<p><img src="equations/eq-026.svg" alt="假设极限 L &lt; k，则 h(L)&gt;0"></p>
<p>由 h 的连续性，当 t 足够大时，存在常数 c &gt; 0 和时间 T，使得导数始终不小于 c。对该不等式积分：</p>
<p><img src="equations/eq-027.svg" alt="严格正导数下界导致 x(t) 无界增长"></p>
<p>这与 x(t) ≤ k 矛盾。因此 L = k。</p>
<p><strong>情况二：初始密度高于环境容量。</strong> 设 x₀ &gt; k。此时 h(x) &lt; 0。解不能穿过 k，因此单调递减且以下界 k 约束。轨迹有界，解同样可延拓到所有正时间并存在极限 L ≥ k：</p>
<p><img src="equations/eq-028.svg" alt="初始密度大于 k 时的单调有界性和极限"></p>
<p>若 L &gt; k，则 h(L) &lt; 0。由连续性，存在 c &gt; 0 与 T，使 t ≥ T 时 h(x(t)) ≤ −c。积分得到：</p>
<p><img src="equations/eq-029.svg" alt="严格负导数上界与有限下界矛盾"></p>
<p>这与 x(t) ≥ k 矛盾。故 L = k。</p>
<p><strong>情况三：初始密度等于环境容量。</strong> 若 x₀ = k，则 h(k) = 0；由唯一性，x(t) 恒等于 k。</p>
<p>综合三种情况，对任意 x₀ &gt; 0，猎物密度趋于 k。由猎物轴的不变性，y(t) 恒为零。</p>
<p><img src="equations/eq-024.svg" alt="证明结果：x(t),y(t) 趋于 (k,0)"></p>
<p>证毕。</p>
</details>
<h6>3.1.4 边界稳定性与完整系统稳定性（Boundary and Full-system Stability）</h6>
<p>对于任意正的猎物初始密度和零捕食者初始密度，已有：</p>
<p><img src="equations/eq-024.svg" alt="猎物轴上的全局收敛结论"></p>
<p>这一结果确立了 E₁ 在正猎物轴上的全局渐近稳定性：相线上两侧的轨迹朝 k 运动，并且任意正初始状态最终到达该点的任意邻域。</p>
<p><img src="figures/boundary-vs-full-zh.svg" alt="边界方向的稳定性与完整系统的稳定性"></p>
<p>然而，沿不变边界的稳定性不能直接推出完整二维系统的稳定性。后者还取决于系统对捕食者方向扰动的响应。</p>
<h6>3.1 数学结论总结</h6>
<table><tbody><tr><td>Slide 03 中的结论</td><td>数学依据</td></tr><tr><td>E₀ = (0,0)</td><td>求解边界方程</td></tr><tr><td>E₁ = (k,0)</td><td>求解边界方程</td></tr><tr><td>E₀ 是鞍点</td><td>Jacobian 的两个异号实特征值</td></tr><tr><td>无捕食者时猎物趋于 k</td><td>相线分析与单调收敛证明</td></tr></tbody></table>
</details>
</td>
</tr></tbody>
</table>

### 3.2 · 稀少捕食者的入侵阈值

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，Lemma 3.2.2(i)。</strong> 从人均增长率与特征方程两条路径推得原论文的入侵阈值。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文位置</h4>
<p><strong>Haque (2011)，Lemma 3.2.2(i)，印刷页 3–4</strong>。<a href="https://doi.org/10.1016/j.mbs.2011.07.003">原论文</a>。其系统和参数沿用左列 3.1。这里逐步还原原文的阈值 <img src="equations/inline-c534a2350bc1.svg" alt="m^{[tc]}" align="middle" />。</p>
<h4>第一步：先提取捕食者人均增长率</h4>
<p>将论文的第二个方程提取 <img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" />：</p>
<p><img src="equations/math-64724bded795.svg" alt="\dot y=y\left(\frac{emx}{ax+by+c}-d-hy\right),\qquad
g(x,y)=\frac{emx}{ax+by+c}-d-hy." /></p>
<p>对 <img src="equations/inline-0dcb2824833a.svg" alt="y&gt;0" align="middle" />，<img src="equations/inline-cc805f910dc2.svg" alt="g=\dot y/y" align="middle" />，表示每单位捕食者密度的净增长率。<img src="equations/inline-cd0aa9856147.svg" alt="g" align="middle" /> 在边界也有连续延拓，因为 <img src="equations/inline-c622de46fcfe.svg" alt="c&gt;0" align="middle" />。</p>
<h4>第二步：在猎物独存环境取稀少捕食者极限</h4>
<p>令 <img src="equations/inline-ff53b8d3a14f.svg" alt="x\to k,y\to0^+" align="middle" />，得到</p>
<p><img src="equations/math-a17ff07ec30d.svg" alt="g(k,0)=\frac{emk}{ak+c}-d
=\frac{emk-d(ak+c)}{ak+c}." /></p>
<p>竞争损失 <img src="equations/inline-02b9fee20b66.svg" alt="hy" align="middle" /> 在这个极限为零，干扰项 <img src="equations/inline-a7e2d26e8d15.svg" alt="by" align="middle" /> 也消失；猎物饱和项 <img src="equations/inline-7f093592aebb.svg" alt="ak" align="middle" /> 保留下来。这解释了阈值为什么包含 <img src="equations/inline-c4b3419db762.svg" alt="a,c" align="middle" /> 而不包含 <img src="equations/inline-465b29c731aa.svg" alt="b,h" align="middle" />。</p>
<h4>第三步：直接从线性化复核同一个数</h4>
<p>3.1 中的三角矩阵给出</p>
<p><img src="equations/math-14dff51ce4eb.svg" alt="\det(\lambda I-J(E_1))=(\lambda+r)\left(\lambda-\frac{emk}{ak+c}+d\right)." /></p>
<p>所以</p>
<p><img src="equations/math-364d7e33885b.svg" alt="\lambda_1=-r&lt;0,\qquad \lambda_2=\frac{ek}{ak+c}(m-m^{[tc]}),\qquad
m^{[tc]}=\frac{d(ak+c)}{ek}." /></p>
<p>这既是人均净增长率，也是入侵方向的特征值，原因是 <img src="equations/inline-845e7a395a0f.svg" alt="F_2=y g" align="middle" />，故 <img src="equations/inline-9a82d35632d4.svg" alt="F_{2y}(k,0)=g(k,0)" align="middle" />；而 <img src="equations/inline-e1363bc1e6a9.svg" alt="F_{2x}(k,0)=0" align="middle" />。</p>
<h4>第四步：逐种符号判断</h4>
<table>
<thead>
<tr>
<th>参数范围</th>
<th>两个特征值</th>
<th>二维局部类型</th>
</tr>
</thead>
<tbody>
<tr>
<td><img src="equations/inline-ae95786b1381.svg" alt="m&lt;m^{[tc]}" align="middle" /></td>
<td>都为负</td>
<td>局部渐近稳定，sink</td>
</tr>
<tr>
<td><img src="equations/inline-0ce6c0f71367.svg" alt="m&gt;m^{[tc]}" align="middle" /></td>
<td>一个负、一个正</td>
<td>saddle</td>
</tr>
<tr>
<td><img src="equations/inline-19c021b39435.svg" alt="m=m^{[tc]}" align="middle" /></td>
<td><img src="equations/inline-46b9be475632.svg" alt="-r,0" align="middle" /></td>
<td>需要非线性项</td>
</tr>
</tbody>
</table>
<p>在阈值两侧，稀少捕食者的线性近似为</p>
<p><img src="equations/math-45fcff5578bc.svg" alt="\eta(t)\approx\eta_0e^{\lambda_2t}." /></p>
<p>负指数衰减，正指数增长；等号时指数近似为常数，只说明线性项消失。是否有跨临界分岔由论文 Lemma 3.2.2(ii) 的下一轮计算确定，详见 P4 左列。</p>
<h4>第五步：核对横截性与结论范围</h4>
<p>固定其余参数，</p>
<p><img src="equations/math-0d4388ef40ff.svg" alt="\frac{d\lambda_2}{dm}=\frac{ek}{ak+c}&gt;0." /></p>
<p>因此特征值不是停在零上，而是随 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 真正穿过零。论文这一段证明的是边界点的局部稳定性；其全局结论另用 Lemma 3.2.2(iii) 的 Lyapunov 计算。</p>
<p>右列的相同操作给出 <img src="equations/inline-98e5b155c617.svg" alt="emk/\beta-d" align="middle" />，原因是右列分母在边界为 <img src="equations/inline-f3f3804480e8.svg" alt="\beta" align="middle" />。两列阈值的结构来自同一步“把稀少捕食者放入猎物独存环境”，具体分母来自各自模型。</p>
<h4>补充核验：稀少捕食者扰动与猎物响应都算出来</h4>
<p>写 <img src="equations/inline-38350195de8c.svg" alt="u=x-k,\eta=y" align="middle" />，原论文完整线性化为</p>
<p><img src="equations/math-b97fe6a89681.svg" alt="\dot u=-ru-\frac{mk}{q_0}\eta,\qquad \dot\eta=\lambda_2\eta,\qquad q_0=ak+c." /></p>
<p>当 <img src="equations/inline-ad16eb4c7447.svg" alt="\lambda_2\ne-r" align="middle" />，先解第二式，再对第一式乘积分因子，得到</p>
<p><img src="equations/math-007167290326.svg" alt="\eta(t)=\eta_0e^{\lambda_2t},\qquad
u(t)=u_0e^{-rt}-\frac{mk\eta_0}{q_0(r+\lambda_2)}(e^{\lambda_2t}-e^{-rt})." /></p>
<p>在重复特征值 <img src="equations/inline-a381a19e0a29.svg" alt="\lambda_2=-r" align="middle" /> 的特殊情形，积分给出 <img src="equations/inline-98f273c25409.svg" alt="u(t)=e^{-rt}[u_0-(mk/q_0)\eta_0t]" align="middle" />，仍趋于零。虽然捕食者线性模态可以先独立求解，非对角项使猎物也响应捕食者扰动。当 <img src="equations/inline-c89eedf67af3.svg" alt="\lambda_2=0" align="middle" /> 时，只能说线性近似的 <img src="equations/inline-59a94416a2a3.svg" alt="\eta" align="middle" /> 恒定；P4 计算的二阶项决定真实非线性运动。</p>
<p>在猎物独存环境能够入侵，不表示捕食者在每个状态都增长。对任意正捕食者密度，其人均增长为零等价于</p>
<p><img src="equations/math-03312f46047a.svg" alt="[em-a(d+hy)]x=(d+hy)(by+c)." /></p>
<p>若 <img src="equations/inline-e0b4262355e5.svg" alt="em-a(d+hy)&gt;0" align="middle" />，临界猎物密度为</p>
<p><img src="equations/math-b5da806a5b61.svg" alt="x_{\mathrm{crit}}(y)=\frac{(d+hy)(by+c)}{em-a(d+hy)}." /></p>
<p>高于此曲线则捕食者增长，低于则衰减。若该分母非正，所有有限非负猎物密度下捕食者人均增长都为负。在稀少捕食者极限，<img src="equations/inline-57122724dd05.svg" alt="em&gt;ad" align="middle" /> 时定义 <img src="equations/inline-6f2836e56d9c.svg" alt="s_H=dc/(em-ad)" align="middle" />，并有</p>
<p><img src="equations/math-0b771b430060.svg" alt="s_H&lt;k\iff emk&gt;d(ak+c)\iff m&gt;m^{[tc]}." /></p>
<p>这把原文边界阈值与真正依赖状态的增长区域接起来，也解释了入侵条件成立时某条内部轨迹仍可能先经历捕食者下降。</p>
<p>采用 Table 7 的 <img src="equations/inline-3b6d7136eb27.svg" alt="a=15,c=17,e=0.333,d=0.3" align="middle" /> 并选 <img src="equations/inline-fc60285c6dea.svg" alt="k=100" align="middle" />，得到 <img src="equations/inline-df069ed5a02d.svg" alt="m^{[tc]}=13.666666667" align="middle" />。当 <img src="equations/inline-26d7962988d7.svg" alt="m=13" align="middle" />，入侵指数为 <img src="equations/inline-6777ad92b67d.svg" alt="-0.01463414634" align="middle" />；当 <img src="equations/inline-154c467bf9c6.svg" alt="m=14" align="middle" />，为 <img src="equations/inline-932e240d5593.svg" alt="0.00731707317" align="middle" />。在 50 个原文时间单位内，线性捕食者密度乘子分别为 <img src="equations/inline-e66079329f12.svg" alt="e^{50\lambda_2}=0.48108692" align="middle" /> 和 <img src="equations/inline-375d68ca7771.svg" alt="1.44174424" align="middle" />。这是局部线性预测；真实非线性暂态仍需将变化中的 <img src="equations/inline-968e772cf168.svg" alt="x,y" align="middle" /> 代入 <img src="equations/inline-cd0aa9856147.svg" alt="g" align="middle" />。</p>

</details>
</td>
<td width="50%" valign="top">
<p>我们的 ẏ/y=emx/(β+y)−d。在 E₁=(k,0) 的稀少捕食者极限得到 λ_inv=emk/β−d。 在 J(E₁) 中，该增长率正好是第二特征值。emk&lt;dβ 时局部衰减；emk&gt;dβ 时局部增长；等号 λ_inv=0，须转入全局/非线性论证。</p>
<details><summary><strong>具体数学说明：3.2 本模型完整推导</strong></summary>
<p><strong>Slide 03 的数学结论：</strong> E₁ 附近每单位稀少捕食者密度的净增长率。</p>
<p>稀少捕食者在猎物独存平衡点 E₁ = (k,0) 附近的人均净增长率趋于 emk/β − d。该量的符号决定捕食者在边界平衡点附近的入侵能力。</p>
<h6>3.2.1 捕食者人均净增长率（Net Per-capita Growth Rate）</h6>
<p>对于本模型，捕食者的总净增长率由捕食带来的增长减去自然死亡构成。提取公因子 y，再对严格正的捕食者密度除以 y，定义人均净增长函数 g(x,y)：</p>
<p><img src="equations/eq-030.svg" alt="捕食者方程与人均净增长函数"></p>
<p>当 y &gt; 0 时，dy/dt 与 g(x,y) 具有相同的符号。</p>
<table><tbody><tr><td>人均净增长率</td><td>总净增长率</td><td>种群变化</td></tr><tr><td>g &gt; 0</td><td>dy/dt &gt; 0</td><td>增长</td></tr><tr><td>g = 0</td><td>dy/dt = 0</td><td>瞬时不变</td></tr><tr><td>g &lt; 0</td><td>dy/dt &lt; 0</td><td>减少</td></tr></tbody></table>
<details>
<summary><b>具体数学说明：总增长率与人均增长率的区别（Total and Per-capita Growth Rates）</b></summary>
<p>总增长率描述整个种群单位时间内的变化；人均增长率则是单位种群密度对应的平均变化速度。考虑以下简单系统：</p>
<p><img src="equations/eq-031.svg" alt="总增长率为 0.5y，人均增长率为 0.5"></p>
<table><tbody><tr><td>捕食者密度 y</td><td>总增长率 dy/dt</td><td>人均增长率</td></tr><tr><td>100</td><td>50</td><td>0.5</td></tr><tr><td>10</td><td>5</td><td>0.5</td></tr><tr><td>1</td><td>0.5</td><td>0.5</td></tr><tr><td>0.01</td><td>0.005</td><td>0.5</td></tr></tbody></table>
<p><img src="figures/s32-total-percapita-zh.svg" alt="总增长率与人均增长率的图像对照"></p>
<p>即使捕食者密度很低、总增长率接近零，人均增长能力仍可能很强。两种增长率具有不同单位，图中采用独立的纵轴。入侵分析考察稀少种群的增长能力，因此使用人均增长率。</p>
</details>
<h6>3.2.2 入侵增长率的推导（Derivation of the Invasion Growth Rate）</h6>
<p>由 Section 3.1，猎物轴上的任意正初始状态趋于 E₁ = (k,0)。在该平衡点附近引入少量捕食者，考察 x → k、y → 0⁺ 时的人均净增长率。</p>
<p><img src="figures/s32-invasion-neighborhood-zh.svg" alt="猎物独存状态附近的入侵分析区域"></p>
<p>将 x = k 代入 g(x,y)。由于 β &gt; 0，该函数可连续延拓到 y = 0。计算极限：</p>
<p><img src="equations/eq-032.svg" alt="入侵增长率 λinv = emk/β − d 的完整推导"></p>
<p>该极限定义捕食者入侵增长率（Invasion Growth Rate）λ_inv。由于连续性，从内部同时令 x → k 和 y → 0⁺ 得到相同结果。</p>
<details>
<summary><b>具体数学说明：为什么使用低密度极限？（Rare-predator Limit）</b></summary>
<p>直接令 y = 0 时，捕食者方程始终等于零，与参数无关，因为不存在的种群不会自行产生。入侵分析研究的是已经引入极少量捕食者后，其单位密度的净增长能力。原比值在 y = 0 无定义，但约去 y 后的 g 可以连续延拓到边界。</p>
<p><img src="equations/eq-033.svg" alt="零捕食者总增长为零，低密度人均增长极限仍可非零"></p>
<p><img src="figures/s32-rare-limit-zh.svg" alt="低密度下总增长率及其线性近似"></p>
<p>在正入侵增长率下，虽然 y = 0 处总增长率为零，但初始斜率为正。令 x = k 只是计算入侵增长率的边界条件；引入捕食者后，完整耦合系统中的 x 通常会发生变化。</p>
</details>
<h6>3.2.3 入侵阈值的数学判定（Mathematical Classification）</h6>
<p>由于 β 为正，λ_inv 的符号完全由 emk − dβ 决定。</p>
<p><img src="equations/eq-034.svg" alt="入侵增长率的符号和临界条件"></p>
<table><tbody><tr><td>参数条件</td><td>入侵增长率</td><td>局部含义</td></tr><tr><td>emk &gt; dβ</td><td>正</td><td>稀少捕食者增长</td></tr><tr><td>emk = dβ</td><td>零</td><td>一阶临界</td></tr><tr><td>emk &lt; dβ</td><td>负</td><td>稀少捕食者衰减</td></tr></tbody></table>
<p><img src="figures/s32-linear-modes-zh.svg" alt="正、零、负入侵增长率的线性化行为"></p>
<p>图中的曲线为局部线性化解，零特征值对应的一阶解保持不变，并不表示原非线性模型在临界条件下保持不变。入侵阈值比较潜在人均捕食增长 emk/β 与人均死亡率 d。</p>
<table><tbody><tr><td>参数（其他参数固定）</td><td>增加该参数的影响</td></tr><tr><td>e：转化效率</td><td>λ_inv 增加</td></tr><tr><td>m：捕食强度</td><td>λ_inv 增加</td></tr><tr><td>k：环境容量</td><td>λ_inv 增加</td></tr><tr><td>β：干扰尺度</td><td>λ_inv 减少</td></tr><tr><td>d：自然死亡率</td><td>λ_inv 减少</td></tr></tbody></table>
<details>
<summary><b>具体数学说明：入侵阈值对模型参数的依赖（Parameter Dependence）</b></summary>
<p>分别对入侵增长率求参数偏导：</p>
<p><img src="equations/eq-035.svg" alt="入侵增长率的参数偏导数"></p>
<p>同一临界条件还可以按不同参数写成不同形式。</p>
<p><img src="equations/eq-036.svg" alt="临界捕食强度、环境容量和死亡率"></p>
<p>r 与 α 没有直接出现在 λ_inv 中，因为边界状态下猎物已处于 k；它们仍影响恢复速度与完整系统的其他动力学性质。β 增大时 λ_inv 减少的判断是在 m 固定的条件下成立。</p>
</details>
<h6>3.2.4 入侵增长率与 Jacobian 的关系（Connection with the Jacobian）</h6>
<p>根据 Section 3.1，本模型的 Jacobian 为：</p>
<p><img src="equations/eq-008.svg" alt="原始模型 Jacobian"></p>
<p>将 E₁ = (k,0) 代入。由 f(k) = 0 及 f'(k) 的计算，得到上三角矩阵：</p>
<p><img src="equations/eq-037.svg" alt="E₁ 处的 Jacobian 计算"></p>
<p>上三角矩阵的特征值为对角线元素。</p>
<p><img src="equations/eq-038.svg" alt="两个特征值及入侵特征值"></p>
<p>第一个特征值对应猎物轴上的收缩；第二个特征值控制捕食者密度扰动的一阶增长或衰减。</p>
<table><tbody><tr><td>λ_inv</td><td>特征值符号</td><td>E₁ 的局部性质</td></tr><tr><td>&lt; 0</td><td>(−,−)</td><td>局部渐近稳定</td></tr><tr><td>&gt; 0</td><td>(−,+)</td><td>鞍点</td></tr><tr><td>= 0</td><td>(−,0)</td><td>非双曲平衡点</td></tr></tbody></table>
<details>
<summary><b>具体数学说明：猎物独存平衡点的特征方程（Characteristic Equation）</b></summary>
<p>令 det(J(E₁) − λI) = 0。上三角矩阵的行列式等于对角线元素乘积：</p>
<p><img src="equations/eq-039.svg" alt="E₁ 的特征方程"></p>
<p>因此得到正文中的两个特征值。令 u = x − k、v = y，线性化扰动方程及捕食者分量的解析解为：</p>
<p><img src="equations/eq-040.svg" alt="猎物与捕食者扰动的线性化方程"></p>
<p>因此 λ_inv 与捕食者低密度增长率之间存在直接的数学对应关系。一般情况下捕食者方向的扰动也会影响猎物分量 u；v 的一阶方程本身是解耦的。</p>
</details>
<h6>3.2.5 数值示例（Numerical Illustration）</h6>
<p>固定 e = 0.4、m = 2、k = 10、β = 4，改变 d：</p>
<p><img src="equations/eq-041.svg" alt="数值条件下 λinv = 2 − d，临界死亡率为 2"></p>
<p><img src="figures/s32-threshold-zh.svg" alt="死亡率与入侵增长率的线性关系"></p>
<p>根据局部线性化解 y(t)/y₀ ≈ exp[(2 − d)t]，比较三个参数情景。</p>
<p><img src="figures/s32-local-trajectories-zh.svg" alt="三种死亡率下的稀少捕食者局部轨迹"></p>
<table><tbody><tr><td>死亡率 d</td><td>λ_inv</td><td>y(2)/y₀</td><td>y(4)/y₀</td></tr><tr><td>1.5</td><td>+0.5</td><td>2.7183</td><td>7.3891</td></tr><tr><td>2.0</td><td>0.0</td><td>1.0000</td><td>1.0000</td></tr><tr><td>2.5</td><td>-0.5</td><td>0.3679</td><td>0.1353</td></tr></tbody></table>
<p>以上数值来自局部线性化方程的解析解，而不是完整非线性系统的长期积分。</p>
<h6>3.2.6 局部入侵与全局长期行为（Local Invasion and Global Dynamics）</h6>
<table><tbody><tr><td>数学性质</td><td>研究范围</td></tr><tr><td>入侵增长率（Invasion Growth Rate）</td><td>猎物独存平衡点附近</td></tr><tr><td>局部稳定性（Local Stability）</td><td>平衡点的邻域</td></tr><tr><td>灭绝（Extinction）</td><td>种群的长期趋零与全局收敛</td></tr><tr><td>一致持续生存性（Uniform Permanence）</td><td>所有严格正初始状态的长期统一上下界</td></tr></tbody></table>
<p>当 emk = dβ 时，λ_inv = 0。此时一阶线性化不足以确定非线性系统的长期行为。灭绝与持续生存是全局结论，需要各自的数学证明。</p>
<h6>3.2 数学结论总结</h6>
<p><img src="equations/eq-038.svg" alt="入侵增长率等于 E₁ 的第二个特征值"></p>
<p>报告对应位置：Report Group 2 v9，Theorem 3.2(i)–(ii)，<a href="../references/report-v9/Report_Group2_v9.tex">原始 LaTeX</a> 中的 <code>thm:boundary-dynamics</code>。Slide 03 引用的相关入侵分析：M. Haque (2011), <em>A detailed study of the Beddington–DeAngelis predator–prey model</em>, Mathematical Biosciences 234, 1–16. <a href="https://doi.org/10.1016/j.mbs.2011.07.003">DOI</a>。</p>
</details>
</td>
</tr></tbody>
</table>

### 3.3 · 从局部阈值到全局灭绝

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，Lemma 3.2.2(iii)，式 (3.4)–(3.5)。</strong> 原论文实际采用二次 Lyapunov 函数；逐项计算它的导数、充分条件和 LaSalle 所需边界检查。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文位置：这里实际使用什么函数？</h4>
<p><strong>Haque (2011)，Lemma 3.2.2(iii)，式 (3.4)–(3.5)，印刷页 4。</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文</a>。原文针对 <img src="equations/inline-b26291347a4f.svg" alt="E_1=(k,0)" align="middle" /> 采用的函数是</p>
<p><img src="equations/math-4824c9ec2fd4.svg" alt="L_1(x,y)=\frac12(x-k)^2+\frac12y^2+y." /></p>
<p>它与右列的对数函数不同。本列按原文实际的二次函数推导；中间乘法与闭包中的边界检查在这里展开。</p>
<h4>第一步：说明函数在度量什么</h4>
<p>在 <img src="equations/inline-4b44ac8c53d4.svg" alt="x&gt;0,y\ge0" align="middle" /> 上，三个项都非负，且同时为零当且仅当 <img src="equations/inline-80d9d485c912.svg" alt="(x,y)=(k,0)" align="middle" />。偏导数为</p>
<p><img src="equations/math-7f7dc1c95642.svg" alt="L_{1x}=x-k,\qquad L_{1y}=y+1." /></p>
<p>二次猎物项度量偏离 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /> 的大小；捕食者的 <img src="equations/inline-13308d7f525b.svg" alt="y^2/2+y" align="middle" /> 在非负轴上随 <img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" /> 严格增加。特别地，加入线性 <img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" /> 项使死亡项在导数中贡献 <img src="equations/inline-7e8bfb1dbe7f.svg" alt="-dy" align="middle" />。</p>
<h4>第二步：把原论文两个方程完整代入</h4>
<p>写 <img src="equations/inline-99166a718fca.svg" alt="Q=ax+by+c" align="middle" />。链式法则给出</p>
<p><img src="equations/math-c9a41adc66d8.svg" alt="\begin{aligned}
\dot L_1&amp;=(x-k)\left[rx(1-x/k)-\frac{mxy}{Q}\right]\\
&amp;\quad +(y+1)\left[\frac{emxy}{Q}-dy-hy^2\right].
\end{aligned}" /></p>
<p>分别展开三组项。</p>
<p>猎物增长部分：</p>
<p><img src="equations/math-1d47643639a4.svg" alt="rx(x-k)(1-x/k)=-\frac r kx(x-k)^2." /></p>
<p>捕食部分：</p>
<p><img src="equations/math-bf74011b4125.svg" alt="-\frac{mxy(x-k)}Q+\frac{emxy(y+1)}Q
=-\frac{mx^2y}Q+\frac{m(k+e)xy}Q+\frac{emxy^2}Q." /></p>
<p>死亡与竞争部分：</p>
<p><img src="equations/math-55de3cf39e65.svg" alt="-(y+1)(dy+hy^2)=-dy-(d+h)y^2-hy^3." /></p>
<p>相加得到原文式 (3.5) 第一行：</p>
<p><img src="equations/math-7f2803a4b385.svg" alt="\begin{aligned}
\dot L_1={}&amp;-\frac r kx(x-k)^2-\frac{mx^2y}Q
+\frac{m(k+e)xy}Q+\frac{emxy^2}Q\\
&amp;-dy-(d+h)y^2-hy^3.
\end{aligned}" /></p>
<h4>第三步：逐个解释原文怎样把正项压住</h4>
<p>由于 <img src="equations/inline-da5333b17ebe.svg" alt="Q=ax+by+c\ge ax" align="middle" /> 且 <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" />，</p>
<p><img src="equations/math-4df70ac355c3.svg" alt="0&lt;\frac{x}{Q}\le\frac1a." /></p>
<p>把这个上界仅用于两个正项，并丢掉非正项 <img src="equations/inline-72d7e3c155f9.svg" alt="-hy^3" align="middle" />：</p>
<p><img src="equations/math-04c85bb9fe6e.svg" alt="\dot L_1\le-\frac r kx(x-k)^2-\frac{mx^2y}Q
-\left[d-\frac{m(k+e)}a\right]y
-\left[d+h-\frac{em}a\right]y^2." /></p>
<p>因此需要检查两个方括号的符号。因为</p>
<p><img src="equations/math-4eec95a0bafb.svg" alt="\frac{m(k+e)}a-\left(\frac{em}a-h\right)=\frac{mk}a+h&gt;0," /></p>
<p>条件 <img src="equations/inline-71fd9b12e41a.svg" alt="d\ge m(k+e)/a" align="middle" /> 已同时保证两个括号非负。这是原文的<strong>充分条件</strong>，不是前面精确入侵阈值的直接替代。</p>
<h4>第四步：检查等号集合，补齐边界细节</h4>
<p>在 <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" /> 内部，若 <img src="equations/inline-d4972e4cdf37.svg" alt="x\ne k" align="middle" />，第一项严格为负；若 <img src="equations/inline-d0794792e9e5.svg" alt="x=k,y&gt;0" align="middle" />，第二项严格为负。因此</p>
<p><img src="equations/math-45385255d91f.svg" alt="\dot L_1=0\quad\Longleftrightarrow\quad(x,y)=(k,0)\quad(x&gt;0,y\ge0)." /></p>
<p>不过 <img src="equations/inline-aacfb5e5cd28.svg" alt="L_1" align="middle" /> 不在 <img src="equations/inline-386b614adf82.svg" alt="x\to0" align="middle" /> 时发散；它的闭下水平集可能触及原点，且原点也使 <img src="equations/inline-219c7f993554.svg" alt="\dot L_1=0" align="middle" />。应用 LaSalle 时必须处理这一点。原文把状态域写成 <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" />；下面的比较估计补全“正猎物轨迹不能以原点为极限”的理由。</p>
<p>在论文条件下，令</p>
<p><img src="equations/math-8e64c4c366c2.svg" alt="\gamma=d-\frac{em}a\ge\frac{mk}a&gt;0." /></p>
<p>捕食者满足</p>
<p><img src="equations/math-6d77ba7efdee.svg" alt="\frac{\dot y}{y}=\frac{emx}Q-d-hy\le-\gamma,
\qquad y(t)\le y_0e^{-\gamma t}\longrightarrow0." /></p>
<p>给定任意 <img src="equations/inline-c21aad663b5a.svg" alt="\varepsilon\in(0,r)" align="middle" />，充分晚时 <img src="equations/inline-48951abdf39b.svg" alt="my/c\le\varepsilon" align="middle" />，而 <img src="equations/inline-1ab899e64df8.svg" alt="Q\ge c" align="middle" />，于是</p>
<p><img src="equations/math-996a671dc4db.svg" alt="r(1-x/k)-\varepsilon\le\frac{\dot x}{x}\le r(1-x/k)." /></p>
<p>上下两个 Logistic 比较方程分别趋于 <img src="equations/inline-e25a2f93389d.svg" alt="k(1-\varepsilon/r)" align="middle" /> 与 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />，所以</p>
<p><img src="equations/math-067ac6fbcef3.svg" alt="k(1-\varepsilon/r)\le\liminf x(t)\le\limsup x(t)\le k." /></p>
<p>再令 <img src="equations/inline-3a75125c5b56.svg" alt="\varepsilon\downarrow0" align="middle" />，得到 <img src="equations/inline-e603167240a5.svg" alt="x(t)\to k" align="middle" />。这同时排除了收敛到原点，并补全全局吸引结论。</p>
<h4>第五步：为什么 LaSalle 确实可用？</h4>
<p>函数的下水平集在闭非负象限中有界；例如 <img src="equations/inline-d4419804e7fc.svg" alt="L_1\le C_0" align="middle" /> 给出 <img src="equations/inline-81ae7f7973ad.svg" alt="|x-k|\le\sqrt{2C_0}" align="middle" />、<img src="equations/inline-4a4d59d2879c.svg" alt="0\le y\le\sqrt{2C_0}" align="middle" />。上述 Logistic 下界使每条正猎物轨迹最终远离 <img src="equations/inline-794d66ff4ebd.svg" alt="x=0" align="middle" />。因此其后轨迹处在一个与 <img src="equations/inline-794d66ff4ebd.svg" alt="x=0" align="middle" /> 分离的紧集，向量场光滑，且 <img src="equations/inline-aacfb5e5cd28.svg" alt="L_1" align="middle" /> 非增。在该集内，零导数的最大不变子集只有 <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />。原文调用 Lyapunov–LaSalle 得到全局渐近稳定；<img src="equations/inline-aacfb5e5cd28.svg" alt="L_1" align="middle" /> 的严格局部最小值还给出 Lyapunov 稳定性。</p>
<h4>第六步：与右列逐项对照</h4>
<p>左列通过 <img src="equations/inline-4292ac5dbe5b.svg" alt="x/Q\le1/a" align="middle" /> 控制交叉正项，所以得到较强的充分条件。右列的 <img src="equations/inline-659ec846b59a.svg" alt="H&#x27;(x)=1-k/x" align="middle" /> 与权重 <img src="equations/inline-9d57bbe2bb2e.svg" alt="1/e" align="middle" /> 直接抵消共享捕食通量，因此能把精确阈值 <img src="equations/inline-076e2be40904.svg" alt="emk\le d\beta" align="middle" /> 连同临界等号纳入结论。两列都有“选函数—逐项求导—控制符号—检查不变集”的完整计算，但具体函数和参数条件由各自模型决定。</p>
<h4>补充核验：解出比较方程，并把稳定性量词写完整</h4>
<p>固定 <img src="equations/inline-c21aad663b5a.svg" alt="\varepsilon\in(0,r)" align="middle" />，选 <img src="equations/inline-e632b7095b0b.svg" alt="T" align="middle" /> 使 <img src="equations/inline-c9adcaa4a292.svg" alt="t\ge T" align="middle" /> 时 <img src="equations/inline-ae42da3a3c48.svg" alt="my(t)/c\le\varepsilon" align="middle" />，记 <img src="equations/inline-609f2c963130.svg" alt="x_T=x(T)&gt;0" align="middle" />。下比较方程为 <img src="equations/inline-a35f21a1a0bb.svg" alt="\dot z=(r-\varepsilon)z-(r/k)z^2" align="middle" />，上比较方程为 <img src="equations/inline-35faeb8c46f2.svg" alt="\dot w=rw-(r/k)w^2" align="middle" />，都从 <img src="equations/inline-606b2175123b.svg" alt="x_T" align="middle" /> 出发。精确解分别是</p>
<p><img src="equations/math-052635892274.svg" alt="z(t)=\frac{k(1-\varepsilon/r)}{1+[k(1-\varepsilon/r)/x_T-1]e^{-(r-\varepsilon)(t-T)}}," /></p>
<p><img src="equations/math-8150e12c17b5.svg" alt="w(t)=\frac{k}{1+(k/x_T-1)e^{-r(t-T)}}." /></p>
<p>标量比较给出 <img src="equations/inline-6028df9a26fc.svg" alt="z(t)\le x(t)\le w(t)" align="middle" />，取极限就得到第四步的不等式，无须假定完整捕食系统的 <img src="equations/inline-0bedda108305.svg" alt="x(t)" align="middle" /> 单调。例如先取 <img src="equations/inline-139db8b5face.svg" alt="\varepsilon=r/2" align="middle" />，便可让充分晚的猎物密度高于 <img src="equations/inline-79f3da73042f.svg" alt="k/4" align="middle" />，从而获得第五步应用不变性原理所需的、远离猎物灭绝边界的紧致尾部。</p>
<p>对于 <img src="equations/inline-d200f798e496.svg" alt="(k,0)" align="middle" /> 的 Lyapunov 稳定性，利用 <img src="equations/inline-9122e871ff9e.svg" alt="L_1\ge[(x-k)^2+y^2]/2" align="middle" />。给定半径 <img src="equations/inline-a7d0e6117a0f.svg" alt="R&gt;0" align="middle" />，选 <img src="equations/inline-28c5f4f559bc.svg" alt="\delta&gt;0" align="middle" /> 满足 <img src="equations/inline-3abcb88b85df.svg" alt="\delta^2/2+\delta&lt;R^2/2" align="middle" />。若 <img src="equations/inline-ef394c6ae96f.svg" alt="(x_0-k)^2+y_0^2&lt;\delta^2" align="middle" /> 且 <img src="equations/inline-b8b8b779f49b.svg" alt="y_0\ge0" align="middle" />，则 <img src="equations/inline-593f9b7d1252.svg" alt="L_1(x_0,y_0)&lt;R^2/2" align="middle" />。由 <img src="equations/inline-aacfb5e5cd28.svg" alt="L_1" align="middle" /> 非增，所有后续时刻都有 <img src="equations/inline-c0b6d3578dd2.svg" alt="(x(t)-k)^2+y(t)^2&lt;R^2" align="middle" />。将此稳定性与已经证明的吸引性合起来，才得到在 <img src="equations/inline-cb1cf8244f8f.svg" alt="x_0&gt;0,y_0\ge0" align="middle" /> 上的全局渐近稳定。</p>
<p>论文的充分条件也包含它自己的等号：当 <img src="equations/inline-1ddabc4d2738.svg" alt="d=m(k+e)/a" align="middle" /> 时，第三步第一个括号变零，但其余负项仍使 <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" /> 中除 <img src="equations/inline-d200f798e496.svg" alt="(k,0)" align="middle" /> 外严格下降。这个等号不是 <img src="equations/inline-19c021b39435.svg" alt="m=m^{[tc]}" align="middle" />，因为</p>
<p><img src="equations/math-07cfa9133a51.svg" alt="\frac{emk}{ak+c}&lt;\frac{em}{a}&lt;\frac{m(k+e)}a\le d." /></p>
<p>因此该证明始终处在原文的严格负入侵一侧，并未由此证明原文入侵临界值的全局结论；右列能覆盖精确灭绝阈值，来自其自身不同的导数恒等式。</p>

</details>
</td>
<td width="50%" valign="top">
<p>我们在 x&gt;0 上构造 V=x−k−k ln(x/k)+y/e，它非负，且在 E₁=(k,0) 唯一为零。 沿原模型求导得 V̇=−(r/k)(x−k)²(1+αx)+y(emk−dβ−dy)/[e(β+y)]。当 emk≤dβ 时只有 E₁ 使导数为零，得到所有 x₀&gt;0、y₀≥0 收敛至 E₁。</p>
<details><summary><strong>具体数学说明：3.3 本模型完整推导</strong></summary>
<p><strong>Slide 03 的数学结论：</strong></p>
<blockquote>捕食者最终灭绝；每个猎物初始密度为正的状态都趋于 (k,0)。</blockquote>
<p>设所有模型参数均为正。当 emk ≤ dβ 时，对于任意 x₀ &gt; 0、y₀ ≥ 0，原系统的全局长期结论为：</p>
<p><img src="equations/eq-042.svg" alt="灭绝条件下收敛至 E₁"></p>
<h6>3.3.1 灭绝的数学含义（Mathematical Meaning of Extinction）</h6>
<p>捕食者灭绝表示 y(t) → 0，而猎物恢复到环境容量表示 x(t) → k。需要证明的是所有上述可行初始状态的收敛，而不是仅证明 E₁ 附近的局部稳定性。</p>
<p><img src="figures/s33-extinction-trajectories-zh.svg" alt="原始非线性系统的捕食者灭绝与猎物恢复"></p>
<p><em>数值示例：r = 1、k = 10、α = 0.4、m = 2、β = 4、e = 0.4、d = 2.5，初始状态 (14,4)。使用完整非线性模型与 RK4（时间步长 0.01）。</em></p>
<details>
<summary><b>具体数学说明：正性与灭绝的关系（Positivity and Extinction）</b></summary>
<p>对于纯死亡模型，正初始种群在每个有限时间保持正值，但在无限时间下趋于零：</p>
<p><img src="equations/eq-043.svg" alt="指数衰减的正性与长期灭绝"></p>
<p><img src="figures/s33-positive-decay-zh.svg" alt="有限时间内为正但长期趋零"></p>
<p>因此，严格正性（Strict Positivity）与渐近灭绝（Asymptotic Extinction）并不矛盾。</p>
</details>
<h6>3.3.2 Lyapunov 函数的构造（Lyapunov Function）</h6>
<p>Report v9 针对目标平衡点 E₁ = (k,0)，在定义域 x &gt; 0、y ≥ 0 上构造以下 Lyapunov 函数：</p>
<p><img src="equations/eq-044.svg" alt="灭绝证明所使用的 Lyapunov 函数"></p>
<p>第一项 H(x) = x − k − k ln(x/k) 度量猎物相对于环境容量的偏离；第二项 y/e 对捕食者存量进行加权。V(k,0) = 0，且在其余可行状态 V &gt; 0。</p>
<p><img src="figures/s33-lyapunov-parts-zh.svg" alt="Lyapunov 函数的猎物项与捕食者项"></p>
<details>
<summary><b>具体数学说明：Lyapunov 函数的数学原理（Lyapunov Function）</b></summary>
<p>Lyapunov 函数是用来研究平衡点稳定性的标量函数，可以理解为对偏离程度的广义度量，但不一定是物理能量或几何距离。考虑 a &gt; 0 的一维线性系统：</p>
<p><img src="equations/eq-045.svg" alt="简单线性系统的 Lyapunov 函数及导数"></p>
<p><img src="figures/s33-simple-lyapunov-zh.svg" alt="沿轨迹下降的二次 Lyapunov 函数"></p>
<p>V(z) = z²/2 非负，只在平衡点取零；其导数在其余状态严格为负。因此辅助函数沿解持续下降。一般需要验证 V 的正定性、沿轨迹的非增性、轨迹有界性以及零导数集合中的不变结构。即使不能求得原系统的解析解，也可以利用这些性质研究长期行为。</p>
</details>
<details>
<summary><b>具体数学说明：本模型 Lyapunov 函数的非负性（Nonnegativity）</b></summary>
<p>对猎物偏离函数 H(x) 依次求一阶及二阶导数。</p>
<p><img src="equations/eq-046.svg" alt="严格凸性与最小值"></p>
<p>因为 H''(x) &gt; 0，H 严格凸；H'(x)=0 的唯一解为 x=k，且 H(k)=0。另一种等价证明来自对数不等式，令 z=x/k，有 H(x)=k(z−1−ln z) ≥ 0。又因为 y/e ≥ 0，两项同时为零仅当 (x,y)=(k,0)。</p>
<p><img src="equations/eq-047.svg" alt="对数不等式与 V 的正定性"></p>
</details>
<h6>3.3.3 Lyapunov 函数沿轨迹的导数（Derivative along Trajectories）</h6>
<p>根据多元函数链式法则，V 对时间的导数为两个偏导数分别乘以对应的状态变化率。Vₓ = 1 − k/x，Vᵧ = 1/e。</p>
<p><img src="equations/eq-048.svg" alt="链式法则计算 V 的时间导数"></p>
<p>将原始方程代入并逐项展开。两个共享捕食通量 −mxy/(β+y) 和 +mxy/(β+y) 相互抵消：</p>
<p><img src="equations/eq-049.svg" alt="原始方程代入、展开与捕食项抵消"></p>
<details>
<summary><b>具体数学说明：Lyapunov 函数的构造动机（Construction of the Lyapunov Function）</b></summary>
<p>从一般形式 V=H(x)+cy 出发，沿轨迹的导数为 H'(x) dx/dt+c dy/dt。原模型的共享捕食通量 P=mxy/(β+y) 在猎物方程中为 −P，在捕食者方程中为 +eP。取 c=1/e，可抵消 H'(x) 中常数部分 1 对应的 −P 与 +P，同时保留 kP/x 项。选择 H'(x)=1−k/x 可使偏离项在 k 处取得最小值，并在与猎物增长相乘时产生 (x−k)f(x)。积分并使用 H(k)=0 得到 H。</p>
<p><img src="equations/eq-050.svg" alt="由 H 的导数与归一化条件构造 Lyapunov 函数"></p>
<p><img src="figures/s33-lyapunov-cancel-zh.svg" alt="捕食通量在 Lyapunov 导数中的抵消机制"></p>
<p>这是对 Report 所用函数的构造动机的补充说明；Lyapunov 函数并不唯一。</p>
</details>
<p>将猎物增长部分代入 f(x)，并将剩余捕食者部分通分：</p>
<p><img src="equations/eq-051.svg" alt="整理猎物与捕食者两个部分"></p>
<p>综合后得到 Report 中的核心恒等式：</p>
<p><img src="equations/eq-052.svg" alt="Lyapunov 导数的核心恒等式"></p>
<h6>3.3.4 灭绝条件下的严格下降性质（Strict Decrease under the Extinction Condition）</h6>
<p>由 emk ≤ dβ 可知 emk − dβ − dy ≤ −dy。由于 y/[e(β+y)] ≥ 0，乘以上述非负因子保持不等式方向。</p>
<p><img src="equations/eq-053.svg" alt="灭绝条件下 Lyapunov 导数的严格负性"></p>
<p>第一项 −(r/k)(x−k)²(1+αx) 非正，且仅在 x=k 时为零；第二项 −dy²/[e(β+y)] 非正，且仅在 y=0 时为零。因此除 E₁ 外，沿所有可行轨迹 V 均严格下降。</p>
<p><img src="figures/s33-lyapunov-decay-zh.svg" alt="严格灭绝与临界灭绝条件下 V 沿轨迹下降"></p>
<p><em>使用完整非线性 ODE 的 RK4 数值轨迹计算 V，固定初始状态 (14,4)，其余参数同 3.3.1，比较 d=2.5 与 d=2。</em></p>
<h6>3.3.5 全局收敛性的证明（Proof of Global Convergence）</h6>
<p>对任意初始状态 (x₀,y₀)，取 C=V(x₀,y₀)。由正性及 V 的非增性，未来轨迹留在初始下水平集（Sublevel Set）内。严格正的 x 由乘法型方程保证；y=0 不变、正的 y 在有限时间内保持正性。</p>
<p><img src="equations/eq-054.svg" alt="正向不变的 Lyapunov 下水平集"></p>
<p><img src="figures/s33-sublevels-zh.svg" alt="Lyapunov 函数的嵌套下水平集"></p>
<p>由于 H(x) 在 x → 0⁺ 和 x → ∞ 时均趋于正无穷，且 y/e 随 y 无界增长，下水平集紧致并与 x=0 保持正距离。轨迹有界，可延拓至所有正时间。</p>
<details>
<summary><b>具体数学说明：Lyapunov 下水平集的紧致性（Compact Sublevel Sets）</b></summary>
<p>V=H(x)+y/e 的两个部分均非负。若 V ≤ C，则每个部分均不超过 C。由 H 的连续性与两端发散性，存在有限正数 a_C、b_C，使得满足 H(x)≤C 的所有 x 都在该闭区间内。</p>
<p><img src="equations/eq-055.svg" alt="下水平集的有界矩形与紧致性"></p>
<p>由于 V 连续，下水平集是该闭有界矩形的闭子集，因此为紧集。向量场在其邻域光滑，解不会有限时间发散或到达 x=0；V 的非增性保证正向不变性。</p>
</details>
<p><strong>应用 LaSalle's Invariance Principle（拉萨尔不变性原理）。</strong> 在紧致正向不变的下水平集上，V 连续可微，且其沿向量场导数非正。LaSalle 原理给出轨迹趋向零导数集合中的最大不变子集。由严格负性可知零导数集合只有 E₁：</p>
<p><img src="equations/eq-056.svg" alt="LaSalle 原理与全局收敛"></p>
<p>E₁ 本身是不变集，因此上述结论证明全局吸引性。V 在 E₁ 处严格最小，小下水平集正向不变，也保证 Lyapunov 稳定性。故 E₁ 相对于 x&gt;0、y≥0 的可行状态域全局渐近稳定。</p>
<details>
<summary><b>具体数学说明：LaSalle 不变性原理（LaSalle's Invariance Principle）</b></summary>
<p>若轨迹被限制在紧致正向不变集合内，且 V 的时间导数非正，则 V(t) 单调非增且有下界，因此有极限。轨迹的 ω-极限集非空、紧致且不变；V 在该集合上恒定，所以该集合包含于 V̇=0 的最大不变子集。LaSalle 不保证一般系统一定收敛到单个平衡点：零导数集合可能包含其他不变结构。本模型中该集合仅为 E₁，因而整个轨迹收敛到该点。</p>
<p><img src="figures/s33-lasalle-zh.svg" alt="LaSalle 不变性原理的逻辑结构"></p>
</details>
<h6>3.3.6 临界条件下的灭绝（Extinction at the Critical Threshold）</h6>
<p>当 emk=dβ 时，λ_inv=0，E₁ 有一个负特征值及一个零特征值，属于非双曲平衡点。一阶线性化本身无法判断其稳定性。但是在此条件下，核心恒等式中的 emk−dβ 恰好为零，因此式 3.3.4 的导数上界成为精确等式。</p>
<p><img src="equations/eq-053.svg" alt="临界条件下导数仍然严格为负（E₁ 以外）"></p>
<p>因此临界条件也满足 LaSalle 证明的全部条件，灭绝结论仍成立。</p>
<p><img src="figures/s33-critical-predator-zh.svg" alt="严格灭绝与临界灭绝的捕食者轨迹"></p>
<table><tbody><tr><td>时间 t</td><td>y(t), d=2.5</td><td>y(t), d=2</td></tr><tr><td>0</td><td>4.000000</td><td>4.000000</td></tr><tr><td>1</td><td>1.106687</td><td>1.648351</td></tr><tr><td>2</td><td>0.437516</td><td>0.875129</td></tr><tr><td>5</td><td>0.066579</td><td>0.333500</td></tr><tr><td>10</td><td>0.005025</td><td>0.158543</td></tr><tr><td>20</td><td>0.000034</td><td>0.076228</td></tr><tr><td>25</td><td>0.000003</td><td>0.060392</td></tr></tbody></table>
<p>两条曲线均由完整非线性系统 RK4 数值积分获得。临界参数下衰减明显较慢，但全局收敛由 Lyapunov 证明而非有限时间曲线保证。</p>
<details>
<summary><b>具体数学说明：零特征值与非线性项（Zero Eigenvalue and Nonlinear Terms）</b></summary>
<p>考虑两个一维非线性方程 dz/dt=−z² 与 dz/dt=z²。它们在 z=0 的一阶导数均为零，线性化均为 dz/dt=0，但对于正初始状态具有完全不同的行为。</p>
<p><img src="equations/eq-057.svg" alt="两个零线性项系统的解析解"></p>
<p><img src="figures/s33-zero-eigenvalue-zh.svg" alt="零特征值下相反的非线性行为"></p>
<p>负二次项使正状态趋零；正二次项使正状态远离零，并在有限时间发散。图中只展示发散之前的区间。对原模型，−dy²/[e(β+y)] 在 y&gt;0 时严格为负，所以零入侵增长率并不意味着捕食者保持原有密度。</p>
</details>
<h6>3.3.7 灭绝平衡点的吸引域（Basin of Attraction）</h6>
<p>当 emk≤dβ 时，所有初始存在猎物的可行状态趋于 E₁；在捕食者轴 x=0 上，纯死亡方程使 y(t)→0。</p>
<p><img src="figures/s33-extinction-basin-zh.svg" alt="灭绝条件下的吸引域划分"></p>
<table><tbody><tr><td>初始状态</td><td>长期结果</td></tr><tr><td>x₀&gt;0, y₀&gt;0</td><td>(k,0)</td></tr><tr><td>x₀&gt;0, y₀=0</td><td>(k,0)</td></tr><tr><td>x₀=0, y₀&gt;0</td><td>(0,0)</td></tr><tr><td>x₀=y₀=0</td><td>(0,0)</td></tr></tbody></table>
<p>因此，E₁ 的吸引域为 (0,∞) × [0,∞)，E₀ 的吸引域为 {0} × [0,∞)，均相对于非负状态空间。</p>
<h6>3.3 数学结论总结</h6>
<p><img src="figures/s33-proof-summary-zh.svg" alt="灭绝证明的数学逻辑"></p>
<p><img src="equations/eq-042.svg" alt="灭绝与猎物恢复结论"></p>
<p>报告对应位置：Report Group 2 v9，Theorem 3.2(ii)，Basin and persistence，<a href="../references/report-v9/Report_Group2_v9.tex">原始 LaTeX</a> 的 <code>fnd:extinctionV</code> 及其后证明。这里的函数构造动机、额外中间步骤、图像和数值示例为补充数学说明。</p>
</details>
</td>
</tr></tbody>
</table>

### 3.4 · 从有界性到一致持续生存

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，§3.1.2；Cantrell–Cosner (2001)，Theorem 2.1。</strong> 展开平均 Lyapunov 函数、权重选择、共同上界和全部边界检查。 原文平均 Lyapunov 路径之后，另以其原方程补出显式恢复时间、上下界与参数数值核验。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文位置与证明路线</h4>
<p><strong>Haque (2011)，§3.1.2、Lemma 3.1，印刷页 3。</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文</a>。原文使用平均 Lyapunov 函数 <img src="equations/inline-cfc6f37a4485.svg" alt="\mathcal L=x^{\rho_1}y^{\rho_2}" align="middle" />，在假设有界性的基础上检查边界增长。以下把有界性、两个边界点和权重选择逐项补全。</p>
<p><strong>Cantrell–Cosner (2001)，Theorem 2.1、Theorem 3.1，印刷页 208–210。</strong> <a href="https://doi.org/10.1006/jmaa.2000.7343">论文</a>。其定理明确列出：最终有界、边界极限集孤立且无环、边界各不变集的稳定集不与内部相交。下面也对照这些条件，而不把一个正入侵特征值直接当成完整持续生存证明。</p>
<h4>第一步：有限时间正性</h4>
<p>对 Haque 的原方程，<img src="equations/inline-530938fe26b3.svg" alt="Q=ax+by+c\ge c&gt;0" align="middle" />。在解存在的有限时间区间，</p>
<p><img src="equations/math-3a0e3f15ac4d.svg" alt="x(t)=x_0\exp\!\int_0^t\left[r(1-x/k)-my/Q\right]ds," /></p>
<p><img src="equations/math-2f65b300c20a.svg" alt="y(t)=y_0\exp\!\int_0^t\left[emx/Q-d-hy\right]ds." /></p>
<p>正初值保持正值，坐标轴不变。这个结论只排除有限时间触零，尚未给出长期正下界。</p>
<h4>第二步：补全原文假定的统一最终上界</h4>
<p>共享捕食通量建议取 <img src="equations/inline-7716c55eff49.svg" alt="W=ex+y" align="middle" />，则</p>
<p><img src="equations/math-d99e76ad5c49.svg" alt="\dot W=eF_1+F_2=erx(1-x/k)-dy-hy^2." /></p>
<p>任选 <img src="equations/inline-4ff6f0b2db08.svg" alt="0&lt;\delta\le d" align="middle" />：</p>
<p><img src="equations/math-7d80c5bef98d.svg" alt="\dot W+\delta W
\le e\left[(r+\delta)x-\frac r kx^2\right]
\le \frac{ek(r+\delta)^2}{4r}=:C." /></p>
<p>第二个不等式来自配方：</p>
<p><img src="equations/math-c66f296926e0.svg" alt="(r+\delta)x-\frac r kx^2
=\frac{k(r+\delta)^2}{4r}-\frac r k\left[x-\frac{k(r+\delta)}{2r}\right]^2." /></p>
<p>乘积分因子并积分：</p>
<p><img src="equations/math-5045c0e51ec1.svg" alt="W(t)\le W(0)e^{-\delta t}+\frac C\delta(1-e^{-\delta t})." /></p>
<p>因此全部正轨迹最终进入同一个有界三角形 <img src="equations/inline-392547a30e4e.svg" alt="ex+y\le C/\delta+1" align="middle" />。进入时间可依赖初值，最终上界只依赖参数。解也不会有限时间爆炸。</p>
<h4>第三步：对原文的平均 Lyapunov 函数真正求导</h4>
<p>设 <img src="equations/inline-67ab059da4d1.svg" alt="\rho_1,\rho_2&gt;0" align="middle" />，在正象限内，</p>
<p><img src="equations/math-b06339fc2bf5.svg" alt="\mathcal L=x^{\rho_1}y^{\rho_2},\qquad
\log\mathcal L=\rho_1\log x+\rho_2\log y." /></p>
<p>求导得到原文的 <img src="equations/inline-f1941b975ffc.svg" alt="\Delta" align="middle" />：</p>
<p><img src="equations/math-e356d9064cee.svg" alt="\begin{aligned}
\Delta(x,y):=\frac{\dot{\mathcal L}}{\mathcal L}
&amp;=\rho_1\frac{F_1}{x}+\rho_2\frac{F_2}{y}\\
&amp;=\rho_1\left[r(1-x/k)-\frac{my}Q\right]
+\rho_2\left[\frac{emx}Q-d-hy\right].
\end{aligned}" /></p>
<p>虽然 <img src="equations/inline-5bf5fbc21fc9.svg" alt="\mathcal L=0" align="middle" /> 在边界不能直接相除，但最后一行在边界连续，所以用它评价边界极限。这里希望边界附近的平均增长为正；用途与上一节的“函数沿轨道下降”不同。</p>
<h4>第四步：不只检查 <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />，也明确选出处理 <img src="equations/inline-535f17963fb5.svg" alt="E_0" align="middle" /> 的权重</h4>
<p>在两个边界平衡点：</p>
<p><img src="equations/math-8e5eb06943cd.svg" alt="\Delta(E_0)=\rho_1r-\rho_2d,\qquad
\Delta(E_1)=\rho_2\left[\frac{emk}{ak+c}-d\right]." /></p>
<p>当 <img src="equations/inline-66408f8eee1b.svg" alt="m&gt;m^{[tc]}=d(ak+c)/(ek)" align="middle" />，第二式为正。取</p>
<p><img src="equations/math-8be587fb2eec.svg" alt="\rho_2=1,\qquad \rho_1=1+d/r," /></p>
<p>则第一式恰为 <img src="equations/inline-0bb4ec6f19b1.svg" alt="r&gt;0" align="middle" />。于是同一组正权重使两个边界极限状态的平均增长都严格为正。原文略写的权重选择在这里已经可直接代入核对。</p>
<h4>第五步：核对边界流与“无环”</h4>
<p>3.1 已解出轴上轨道：正猎物轴走向 <img src="equations/inline-d200f798e496.svg" alt="(k,0)" align="middle" />，捕食者轴走向 <img src="equations/inline-a2c508f756fd.svg" alt="(0,0)" align="middle" />。所以边界的有界极限集只包含这两个平衡点。在严格阈值条件下，3.1–3.2 的特征值都不为零，两点均为双曲平衡点，因而也在完整非负象限中构成孤立不变集。有限维系统在最终有界区域内的正时间映射具有定理所需的预紧性。不存在从 <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" /> 再沿边界返回 <img src="equations/inline-535f17963fb5.svg" alt="E_0" align="middle" /> 的连接，因而边界连接图无环。</p>
<p>在 <img src="equations/inline-535f17963fb5.svg" alt="E_0" align="middle" /> 附近，<img src="equations/inline-c841fa76e96a.svg" alt="F_1/x" align="middle" /> 接近 <img src="equations/inline-0bb4ec6f19b1.svg" alt="r&gt;0" align="middle" />。若一条正轨迹趋向原点，最终会满足 <img src="equations/inline-4ada2ad2e956.svg" alt="\dot x\ge(r/2)x" align="middle" />，与 <img src="equations/inline-386b614adf82.svg" alt="x\to0" align="middle" /> 矛盾。在 <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" /> 附近，令 <img src="equations/inline-15d1bd5e1c8d.svg" alt="g_*=emk/(ak+c)-d&gt;0" align="middle" />；若正轨迹趋向 <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />，最终会满足 <img src="equations/inline-7603ddc2b53c.svg" alt="\dot y\ge(g_*/2)y" align="middle" />，与 <img src="equations/inline-8617f48f51e9.svg" alt="y\to0" align="middle" /> 矛盾。故这两个边界不变集的稳定集都不含内部点。</p>
<h4>第六步：定理为何给出“统一”下界</h4>
<p>最终有界给出紧致吸收区域；边界流无环；所有边界长期状态对内部轨迹具有严格排斥性。这正是 Cantrell–Cosner Theorem 2.1 型持续生存论证所需的结构。其结论给出一个只依赖模型的 <img src="equations/inline-ae1c26bac518.svg" alt="\eta&gt;0" align="middle" />：</p>
<p><img src="equations/math-6de0659bc9e7.svg" alt="\liminf_{t\to\infty}\operatorname{dist}((x(t),y(t)),\partial\mathbb R_+^2)\ge\eta." /></p>
<p>在正象限，这个距离是 <img src="equations/inline-5b1f8f03007b.svg" alt="\min(x,y)" align="middle" />，所以</p>
<p><img src="equations/math-5b293005c2b0.svg" alt="\liminf x(t)\ge\eta,\qquad\liminf y(t)\ge\eta." /></p>
<p>这说明下界对所有正初值通用；它不是每条轨迹各有一个可能任意小的下界。Haque 的 Lemma 3.1 通过平均 Lyapunov 路径得到这个结论，Cantrell–Cosner 的边界定理解释其中的全局条件。</p>
<h4>第七步：右列怎样落实同一目标</h4>
<p>右列同样先以 <img src="equations/inline-7716c55eff49.svg" alt="W=ex+y" align="middle" /> 消去捕食项，再证明边界不能吸引正轨迹。报告进一步通过猎物恢复时间与捕食者低密度行程估计写出显式的 <img src="equations/inline-18ccf6dee093.svg" alt="\varepsilon_x,\varepsilon_y" align="middle" />。左列给出了原论文的平均 Lyapunov 和边界判据的具体计算；右列保留我们的显式常数证明，两者都回答相同的“对所有正初值统一远离灭绝边界”问题。</p>
<h4>原方程补充推导：把统一正下界也写成显式常数</h4>
<p>原论文采用平均 Lyapunov 函数证明持续生存，并没有印出下面的行程常数。为对应右列的显式计算，本段直接对 <strong>Haque 原文式 (2.1)</strong> 补充推导可计算的正下界。这是对原文模型的独立展开，不能误读成论文使用了我们报告的证明。</p>
<p><strong>A．固定共同上界与原文模型的两个猎物阈值。</strong> 在第二步取 <img src="equations/inline-e0ce1b70288b.svg" alt="\delta=d" align="middle" />，记</p>
<p><img src="equations/math-f0c8e2aeb8fe.svg" alt="C_H=\frac{ek(r+d)^2}{4r},\quad M_H=C_H/d+1,\quad M_x=M_H/e,\quad M_y=M_H." /></p>
<p>充分晚时，<img src="equations/inline-ffe6d3960617.svg" alt="x\le M_x,y\le M_y" align="middle" /> 同时成立。严格入侵条件推出 <img src="equations/inline-57122724dd05.svg" alt="em&gt;ad" align="middle" />，并且</p>
<p><img src="equations/math-833a43293459.svg" alt="s_H=\frac{dc}{em-ad}&lt;k,\qquad x_-:=\frac{dc}{2em},\qquad x_+:=\frac{s_H+k}{2}." /></p>
<p>这些常数满足 <img src="equations/inline-887c2e73ceeb.svg" alt="0&lt;x_-&lt;s_H&lt;x_+&lt;k" align="middle" />，其中 <img src="equations/inline-d73d519839dd.svg" alt="x_-&lt;s_H" align="middle" /> 可由 <img src="equations/inline-61b6f1697fd5.svg" alt="(em-ad)/(2em)&lt;1" align="middle" /> 直接核对。两个辅助阈值都不是平衡点。</p>
<p><strong>B．低猎物区间中的累积捕食损失有统一上界。</strong> 当 <img src="equations/inline-fbff61980ee6.svg" alt="x\le x_-" align="middle" /> 时，</p>
<p><img src="equations/math-f45a5cfa58ac.svg" alt="\frac{\dot y}{y}\le\frac{emx_-}{c}-d=-d/2." /></p>
<p>在上界已生效之后，取某个低猎物区间的开始时间 <img src="equations/inline-60637919cef5.svg" alt="t_0" align="middle" />，则整个区间内</p>
<p><img src="equations/math-4478df5c5b62.svg" alt="y(t)\le M_y e^{-d(t-t_0)/2},\qquad
\int_{t_0}^{t}\frac{my(\tau)}{Q(\tau)}\,d\tau
\le\frac{2mM_y}{cd}=:A_H." /></p>
<p>同时 <img src="equations/inline-b1e34a81ed1c.svg" alt="r(1-x/k)\ge q_-:=r(1-x_-/k)&gt;0" align="middle" />。积分猎物的对数增长方程：</p>
<p><img src="equations/math-f3b00ad2bcc3.svg" alt="\log\frac{x(t)}{x(t_0)}\ge q_-(t-t_0)-A_H." /></p>
<p>若区间一直不结束，右端趋于无穷，与 <img src="equations/inline-fbff61980ee6.svg" alt="x\le x_-" align="middle" /> 矛盾，因此首次恢复必在有限时间内发生；该时间可依赖初值。此后每次进入低猎物区间都有 <img src="equations/inline-c308349366d4.svg" alt="x(t_0)=x_-" align="middle" />，因而</p>
<p><img src="equations/math-97fa6d388a1d.svg" alt="x(t)\ge x_-e^{-A_H}=: \varepsilon_x^H&gt;0." /></p>
<p>区间外本来就有 <img src="equations/inline-116244ef7056.svg" alt="x\ge x_-" align="middle" />。所以充分晚的所有时刻都满足同一正下界，而不是每条轨迹各自有一个下界。</p>
<p><strong>C．选择同时保证猎物恢复和捕食者随后增长的低捕食者阈值。</strong> 使用原文人均增长函数 <img src="equations/inline-ff6eb2279734.svg" alt="g(x,y)=emx/(ax+by+c)-d-hy" align="middle" />，定义</p>
<p><img src="equations/math-e07334f47210.svg" alt="q_+=r(1-x_+/k)&gt;0,\quad Q_+=ax_++c,\quad
g_+=emx_+/Q_+-d&gt;0," /></p>
<p><img src="equations/math-fc4c23c8a762.svg" alt="K_H=h+\frac{emx_+b}{Q_+^2},\qquad
\eta_H=\min\left\{\frac{cq_+}{2m},\frac{g_+}{2K_H}\right\}&gt;0." /></p>
<p>当 <img src="equations/inline-761b679035d2.svg" alt="x\le x_+,y\le\eta_H" align="middle" />，捕食压力至多为 <img src="equations/inline-9929dc9199bd.svg" alt="m\eta_H/c\le q_+/2" align="middle" />，所以</p>
<p><img src="equations/math-6f6188ea21e9.svg" alt="\frac{\dot x}{x}\ge\gamma_H:=q_+/2&gt;0." /></p>
<p>在 <img src="equations/inline-8a359b5541be.svg" alt="x=x_+" align="middle" />，利用</p>
<p><img src="equations/math-6335ef22e0ba.svg" alt="\frac{1}{Q_++by}\ge\frac1{Q_+}-\frac{by}{Q_+^2}" /></p>
<p>得到</p>
<p><img src="equations/math-5edabb03571b.svg" alt="g(x_+,y)\ge g_+-K_Hy\ge g_+/2&gt;0\qquad(0\le y\le\eta_H)." /></p>
<p>上述倒数不等式可直接通分核对：左减右为 <img src="equations/inline-a08f80f663e5.svg" alt="(by)^2/[Q_+^2(Q_++by)]\ge0" align="middle" />。又因 <img src="equations/inline-90128e16948a.svg" alt="g_x=em(by+c)/Q^2&gt;0" align="middle" />，当 <img src="equations/inline-bc86c7a67905.svg" alt="x\ge x_+" align="middle" /> 时同样有这个捕食者增长下界。</p>
<p><strong>D．把统一恢复时间转成捕食者正下界。</strong> 在猎物下界 <img src="equations/inline-3f8b4eae69ab.svg" alt="x\ge\varepsilon_x^H" align="middle" /> 已永久生效之后，任何低捕食者区间内，猎物至多经过</p>
<p><img src="equations/math-1a5eba8847f3.svg" alt="T_H=\frac1{\gamma_H}\log\frac{x_+}{\varepsilon_x^H}" /></p>
<p>就达到 <img src="equations/inline-3b559865b485.svg" alt="x_+" align="middle" />。若低捕食者区间提前结束，说明捕食者已回到 <img src="equations/inline-722df4f40030.svg" alt="\eta_H" align="middle" />，无须猎物已经达到 <img src="equations/inline-3b559865b485.svg" alt="x_+" align="middle" />；否则，在 <img src="equations/inline-e8f251d8c7f7.svg" alt="x=x_+,y\le\eta_H" align="middle" /> 上猎物导数为正，不能在区间内再次向下穿过 <img src="equations/inline-3b559865b485.svg" alt="x_+" align="middle" />。此后捕食者人均增长至少为 <img src="equations/inline-4522586e272c.svg" alt="g_+/2" align="middle" />，所以正的捕食者密度必在有限附加时间内达到 <img src="equations/inline-722df4f40030.svg" alt="\eta_H" align="middle" />。</p>
<p>恢复前必须保留原论文的竞争项。正确的统一最坏估计是</p>
<p><img src="equations/math-b1e6c207de6c.svg" alt="\frac{\dot y}{y}\ge-d-hM_y=:-D_H," /></p>
<p>不能直接写成右列无竞争模型的 <img src="equations/inline-50e09407a18b.svg" alt="-d" align="middle" />。每个后续低捕食者区间都从 <img src="equations/inline-bf7be47d5c41.svg" alt="y(t_0)=\eta_H" align="middle" /> 开始，其下降阶段至多持续 <img src="equations/inline-558b95d00cd6.svg" alt="T_H" align="middle" />，因此</p>
<p><img src="equations/math-c91fdfc55773.svg" alt="\boxed{\varepsilon_y^H=\eta_H e^{-D_HT_H}&gt;0.}" /></p>
<p>若这一阶段初始时 <img src="equations/inline-44de871a657b.svg" alt="y&lt;\eta_H" align="middle" />，第一次恢复时间可依赖初值，但上面的正增长论证保证它有限。之后的每次低密度行程及行程外时刻都满足同一个下界。</p>
<p><strong>E．写出量词并代入原文参数核对。</strong> 四个常数 <img src="equations/inline-338630ec89f9.svg" alt="\varepsilon_x^H,\varepsilon_y^H,M_x,M_y" align="middle" /> 都只依赖原文模型参数。对每个 <img src="equations/inline-10678e29db88.svg" alt="x_0,y_0&gt;0" align="middle" />，存在有限的 <img src="equations/inline-10b073a77824.svg" alt="T(x_0,y_0)" align="middle" /> 使</p>
<p><img src="equations/math-66cf8bdbd508.svg" alt="\varepsilon_x^H\le x(t)\le M_x,\qquad
\varepsilon_y^H\le y(t)\le M_y\qquad(t\ge T)." /></p>
<p>从 Table 7 选 <img src="equations/inline-ba2625176692.svg" alt="(r,k,a,b,c,e,d,h,m)=(0.806,100,15,16,17,0.333,0.3,0.01,20)" align="middle" />，原文入侵阈值为 <img src="equations/inline-ae6a0f71cf82.svg" alt="13.666666667&lt;20" align="middle" />。逐项代入得：</p>
<table>
<thead>
<tr>
<th>原方程证明常数</th>
<th style="text-align:right">重新计算的数值</th>
</tr>
</thead>
<tbody>
<tr>
<td><img src="equations/inline-20c762a5ffda.svg" alt="C_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-9976f5212bc4.svg" alt="12.634540571" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-5219f0452a9a.svg" alt="M_H=M_y" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-65142397bc33.svg" alt="43.115135236" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-8a9f605aee04.svg" alt="s_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-31534f7bab80.svg" alt="2.361111111" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-5a1516334c53.svg" alt="x_-,x_+" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-9e363ce8b875.svg" alt="0.382882883,\ 51.180555556" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-658c399ebd16.svg" alt="A_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-c3cf06892d0d.svg" alt="338.157923418" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-19feb91f7d6a.svg" alt="\gamma_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-d26f3d51ab04.svg" alt="0.196742361" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-722df4f40030.svg" alt="\eta_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-a5ed456a8619.svg" alt="0.167231007" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-2c5080f581f8.svg" alt="g(x_+,\eta_H)" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-beb5c9fc54bd.svg" alt="0.131232711&gt;g_+/2" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-a99a71cf6208.svg" alt="D_H,T_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-57612e651c66.svg" alt="0.731151352,\ 1743.667745426" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-f5aaec7b1376.svg" alt="\log_{10}\varepsilon_x^H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-2add89040a7c.svg" alt="-147.277054201" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-656322dc9898.svg" alt="\log_{10}\varepsilon_y^H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-f4096cc58b4b.svg" alt="-554.452216842" align="middle" /></td>
</tr>
</tbody>
</table>
<p>使用对数显示是为避免数值下溢；两个精确指数下界都严格为正。下界极小来自多轮最坏情形估计，不是预测种群实际会下降到这个数量级。和右列一样，有限时间正性、最终有界、一致持续生存、收敛至一个平衡点是不同命题；这里证明一致持续生存，仍允许长期振荡。边界初值则继续留在各自不变轴上。</p>

</details>
</td>
<td width="50%" valign="top">
<p>我们的加权总量 W=ex+y 消去捕食通量，得到 Ẇ=ex f(x)−dy≤C−δW，从而存在统一最终上界。 当 emk&gt;dβ，我们先证明猎物长期正下界，再估计捕食者在猎物恢复窗口中的最大损失时间，得到 liminf x≥εₓ、liminf y≥εᵧ。显式常数的逐行计算在右栏展开。</p>
<details><summary><strong>具体数学说明：3.4 本模型完整推导</strong></summary>
<p><strong>Slide 03 的数学结论：</strong></p>
<blockquote>从任意严格正的初始状态出发，两种群最终都高于对所有这些初值通用的正下界。</blockquote>
<p>当 emk &gt; dβ 时，对于每个严格正初始状态，存在与初始状态无关的长期正下界和有限上界。进入该范围的时间 T 可以依赖初始状态。</p>
<p><img src="equations/eq-058.svg" alt="一致持续生存性及其量词"></p>
<p>所有界限在选择模型参数之后统一固定，再针对每一个严格正的初始状态选择充分大的时间。这称为一致持续生存性（Uniform Permanence）。</p>
<h6>3.4.1 持续生存性的数学含义（Mathematical Meaning of Permanence）</h6>
<p>持续生存性意味着两个种群不仅在有限时间内保持正值，而且在长期演化过程中远离灭绝边界与无穷远。</p>
<p><img src="figures/s34-permanent-region-zh.svg" alt="不同初始状态共享统一长期界限的几何示意"></p>
<p><em>图示为定义的几何说明，不是任意参数下的相图或矩形内所有点的正向不变性证明。</em></p>
<table><tbody><tr><td>性质</td><td>数学要求</td></tr><tr><td>正性（Positivity）</td><td>有限时间内保持严格正值</td></tr><tr><td>最终有界性（Ultimate Boundedness）</td><td>长期受到有限上界约束</td></tr><tr><td>一致持续生存性（Uniform Permanence）</td><td>所有严格正初始状态共享长期正下界和有限上界</td></tr></tbody></table>
<details>
<summary><b>具体数学说明：正性、有界性与持续生存性的区别（Positivity, Boundedness and Permanence）</b></summary>
<p>比较 z₁(t)=exp(t)、z₂(t)=exp(−t)、z₃(t)=2+sin(t)。三个函数均为正，但其长期上下界不同。</p>
<p><img src="figures/s34-basic-properties-zh.svg" alt="指数增长、指数衰减、有界振荡的函数对比"></p>
<table><tbody><tr><td>函数</td><td>正性</td><td>有界性</td><td>长期远离零</td></tr><tr><td>exp(t)</td><td>是</td><td>否</td><td>是</td></tr><tr><td>exp(−t)</td><td>是</td><td>是</td><td>否</td></tr><tr><td>2+sin(t)</td><td>是</td><td>是</td><td>是</td></tr></tbody></table>
<p>第三个函数持续振荡，但始终满足 1≤z₃(t)≤3。持续生存性不要求收敛到单个平衡点。对整个动力系统证明一致持续生存性，还需建立对所有严格正初始状态共同适用的界限。</p>
</details>
<h6>3.4.2 入侵条件与临界猎物密度（Invasion Condition and Critical Prey Density）</h6>
<p>根据 Report v9，定义临界捕食强度 m_c 与临界猎物密度 s。三个入侵条件完全等价：</p>
<p><img src="equations/eq-059.svg" alt="s、m_c 及三个等价条件"></p>
<p>s 的数学意义是：当捕食者密度趋于零，猎物密度为 s 时，捕食者人均净增长率为零。对于有限的正捕食者密度，其零增长所需的猎物密度会更高。</p>
<p><img src="figures/s34-prey-invasion-threshold-zh.svg" alt="稀少捕食者的人均净增长率与临界猎物密度"></p>
<p>在 s&lt;k 的条件下，取辅助猎物密度 a=s/2 和 b=(s+k)/2，分别用于猎物低密度区间及捕食者低密度区间的估计：</p>
<p><img src="equations/eq-060.svg" alt="辅助阈值 a、s、b、k 的关系"></p>
<p><img src="figures/s34-auxiliary-thresholds-zh.svg" alt="证明所使用的辅助阈值"></p>
<table><tbody><tr><td>阈值</td><td>证明中的作用</td></tr><tr><td>a=s/2</td><td>猎物过少时，捕食者至少以 d/2 的速率衰减</td></tr><tr><td>b=(s+k)/2</td><td>当猎物充分恢复、捕食者足够稀少时，捕食者获得严格正增长率</td></tr></tbody></table>
<p>a、b 是证明中的辅助常数，不是新平衡点或分岔点。</p>
<h6>3.4.3 正性与统一上界（Positivity and Uniform Upper Bounds）</h6>
<p><strong>Step 1 — 正性（Positivity）。</strong> 原方程的两个右端分别含有因子 x 与 y。对于严格正初始状态，在最大存在区间内，利用对数导数得到如下积分表达式：</p>
<p><img src="equations/eq-061.svg" alt="正解的指数积分表达式"></p>
<p>指数因子严格为正，故在解存在的有限时间内 x(t), y(t)&gt;0。由于向量场在非负象限附近光滑，由唯一性两条坐标轴均为不变边界。</p>
<p><strong>Step 2 — 加权种群总量。</strong> Report 构造 W=ex+y。对时间求导，两个捕食项 −eP 与 +eP 恰好抵消，得到简单的标量变化率。</p>
<p><img src="figures/s34-weighted-flux-zh.svg" alt="加权种群总量中的捕食通量抵消"></p>
<p><img src="equations/eq-062.svg" alt="构造 W、捕食项抵消与微分不等式"></p>
<p><strong>Step 3 — 微分不等式。</strong> 在等式两边加入 dW 后，右端为 ex[f(x)+d]。因 f 为最高次系数为负的二次函数，eu[f(u)+d] 为最高次系数为负的三次多项式，在非负半轴上存在有限最大值 C_W。于是 Ẇ+dW≤C_W。应用积分因子 exp(dt) 得到：</p>
<p><img src="equations/eq-063.svg" alt="加权种群总量的显式比较上界"></p>
<details>
<summary><b>具体数学说明：微分不等式与积分因子法（Differential Inequality and Integrating Factor）</b></summary>
<p>将 Ẇ+dW≤C_W 两边乘以正因子 exp(dt)，不等式方向不变。根据乘积法则，左端成为 d[exp(dt)W(t)]/dt。两边从 0 积分到 t，得到 exp(dt)W(t)−W(0)≤(C_W/d)(exp(dt)−1)。除以 exp(dt)，整理得正文的比较上界。</p>
<p>也可将此过程理解为与一维线性比较方程 U̇=C_W−dU、U(0)=W(0) 的比较。W(t) 始终不超过 U(t)。</p>
</details>
<p><strong>Step 4 — 统一最终上界。</strong> 由于 exp(−dt)→0，W 的上极限不超过 C_W/d。固定任意 M_W&gt;C_W/d，则每个轨迹在充分长的时间后都满足 W(t)≤M_W。由 ex≤W、y≤W 得到两个种群的统一最终上界：</p>
<p><img src="equations/eq-064.svg" alt="W 的最终界限以及 Mₓ、Mᵧ"></p>
<p><img src="figures/s34-weighted-bound-zh.svg" alt="不同初始加权总量的比较方程上界"></p>
<p>有限时间的上界排除了有限时间发散。结合非负象限的不变性和向量场的光滑性，可将解延拓至所有 t≥0。至此已经证明正性、全局存在性以及统一最终有界性，但尚需证明两个严格正的下界。</p>
<h6>3.4.4 猎物的统一正下界（Uniform Positive Lower Bound for Prey）</h6>
<p><strong>Step 1 — 猎物过少时捕食者衰减。</strong> 固定 a=s/2。当 0&lt;x≤a 时，利用 β+y≥β，并代入 s=dβ/(em)，得捕食者人均净增长率不超过 −d/2。</p>
<p><img src="equations/eq-065.svg" alt="低猎物密度区间内捕食者指数衰减上界"></p>
<p>设 t₀ 是该低猎物密度区间的起点，且已进入统一最终有界阶段，因此 y(t₀)≤M_y。上式适用于区间内所有 t，只要 x≤a 一直成立。</p>
<p><strong>Step 2 — 累计捕食损失有统一上界。</strong> 猎物的人均捕食损失为 my/(β+y)≤my/β。代入捕食者指数衰减估计并积分：</p>
<p><img src="equations/eq-066.svg" alt="累计人均捕食损失不超过 Cₓ"></p>
<p><img src="figures/s34-cumulative-loss-zh.svg" alt="指数衰减上界的有限积分面积"></p>
<p>C_x=2mM_y/(βd) 是与初始状态无关的常数。即使低猎物区间很长，累计人均捕食损失也不会超过这个常数。</p>
<p><strong>Step 3 — 猎物必然离开低密度区域。</strong> 由于 a&lt;k，f 在 [0,a] 上连续且严格为正，取 q_a 为其正最小值。对猎物人均增长率的不等式积分：</p>
<p><img src="equations/eq-067.svg" alt="猎物对数增长不等式与指数下界"></p>
<p>若 x(t) 永远不超过 a，则上述下界随 t→∞ 无界增大，因为 x(t₀)&gt;0、q_a&gt;0。这与 x≤a 矛盾。所以每个正初始猎物种群都会在有限时间内离开该区域。若统一有界阶段开始时 x&lt;a，第一次离开所需时间可以依赖初始状态。</p>
<p><strong>Step 4 — 后续所有低密度区间的统一下界。</strong> 对每个后续进入 x&lt;a 的区间，连续性给出入口时刻 x(t₀)=a。由 Step 3，x(t)≥a exp[q_a(t−t₀)−C_x]≥a exp(−C_x)。定义：</p>
<p><img src="equations/eq-068.svg" alt="猎物的显式统一正下界 εₓ"></p>
<p>在低密度区间外 x≥a≥ε_x，故第一次低密度区间结束后，所有未来时刻都满足 x(t)≥ε_x。</p>
<p><img src="figures/s34-prey-excursions-zh.svg" alt="后续低猎物密度区间与统一正下界"></p>
<details>
<summary><b>具体数学说明：低密度区间估计（Excursion Argument）</b></summary>
<p>Excursion Argument 将轨迹按照进入与离开低密度集合的时间划分为连续区间。对一次完整的低猎物密度区间，若入口时刻为 t₀、出口时刻为 t₁，则 x(t₀)=a、x(t)&lt;a（t₀&lt;t&lt;t₁）、x(t₁)=a。若区间没有出口，上面的反证法将排除无限停留。</p>
<p><img src="figures/s34-single-excursion-zh.svg" alt="一次低猎物密度区间的入口与出口"></p>
<p>每一次充分晚的入口都具有相同密度 a 及捕食者上界 M_y，因而使用同一个累计损失常数 C_x。初始区间的恢复时间可以不同，但此后的所有区间共享正下界。</p>
</details>
<h6>3.4.5 捕食者的统一正下界（Uniform Positive Lower Bound for Predators）</h6>
<p>已经建立长期猎物下界 x(t)≥ε_x。为了建立捕食者的下界，需要证明：当捕食者数量很少时，猎物能够在统一有界的时间内充分恢复，从而使捕食者重新获得增长能力。</p>
<p><strong>Step 1 — 选取捕食者低密度阈值。</strong> 令 b=(s+k)/2，所以 s&lt;b&lt;k。由于 f 在 [0,b] 上连续且严格为正，定义正最小值 q_b。选择足够小的 η&gt;0，同时使捕食压力不超过 q_b/2，并使猎物达到 b 时稀少捕食者具有严格正增长率。以下是一个显式选择：</p>
<p><img src="equations/eq-069.svg" alt="q_b、η 的显式构造与两项不等式"></p>
<p>该 η 严格为正，因为 q_b&gt;0，且 emb/d&gt;β（由 b&gt;s）。由 η≤βq_b/(2m) 得 mη/(β+η)≤mη/β≤q_b/2；由 η≤(emb/d−β)/2 得 β+η&lt;emb/d，故第二项严格为正。</p>
<p><strong>Step 2 — 猎物恢复的统一时间估计。</strong> 在捕食者保持 y≤η 且猎物尚未达到 b 的区间，猎物人均净增长率不低于 γ=q_b/2&gt;0。在猎物统一正下界已成立的阶段，区间起点 x(t₀)≥ε_x。积分得到：</p>
<p><img src="equations/eq-070.svg" alt="猎物恢复的指数下界与时间上界 T_b"></p>
<p><img src="figures/s34-prey-recovery-zh.svg" alt="猎物恢复至 b 的比较下界和时间上界"></p>
<p>若捕食者在 T_b 之前离开低密度区域，则该次低密度区间已经结束。否则，猎物至多经过 T_b 达到 b（若起点已经 x≥b，则无需恢复时间）。在 x=b、y≤η 时，ẋ≥γb&gt;0，因此只要 y≤η，猎物不能再次向下穿过 b。</p>
<p><strong>Step 3 — 猎物充分恢复后捕食者重新增长。</strong> 当 x≥b 且 0&lt;y≤η 时，捕食者人均增长率具有正下界 ρ：</p>
<p><img src="equations/eq-071.svg" alt="捕食者恢复时的正人均增长率"></p>
<p>令 t_r 为猎物达到 b 的时间（若初始已达到，取 t_r=t₀）。只要捕食者仍在低密度区间，y(t) 至少按 exp[ρ(t−t_r)] 增长。由于 y(t_r)&gt;0，不可能永远停留于 y≤η，故它在有限时间内达到 η。</p>
<p><img src="figures/s34-recovery-mechanism-zh.svg" alt="低捕食者密度下的恢复机制"></p>
<p><strong>Step 4 — 约束恢复之前的最大损失。</strong> 对任意非负状态，捕食者的人均净增长率不低于 −d。因此从一次后续低密度区间的入口 y(t₀)=η 开始，在最多 T_b 的猎物恢复过程中，捕食者密度不会低于 η exp(−dT_b)。若区间提前结束，该下界仍成立；若猎物达到 b，则之后捕食者单调增长直到离开低密度区域。</p>
<p><img src="equations/eq-072.svg" alt="捕食者的显式统一正下界 εᵧ"></p>
<p><img src="figures/s34-predator-excursion-zh.svg" alt="一次低捕食者密度区间中的统一正下界"></p>
<p>如果在上述证明开始时 y&lt;η，第一次恢复时间可以依赖初始状态，但 Step 2–3 证明该区间必然结束。对于此后每一次低密度区间，入口均为 η 且恢复时间均不超过 T_b，因此相同的 ε_y 适用于全部后续区间。区间外 y≥η≥ε_y。故所有严格正初始状态最终满足 y(t)≥ε_y&gt;0。</p>
<details>
<summary><b>具体数学说明：统一恢复时间与统一正下界（Bounded Recovery Time and Positive Lower Bound）</b></summary>
<p>考虑初始密度 η 的种群，第一阶段最坏衰减率为 d，且该阶段持续时间不超过 T。随后种群增长。即使按最坏的纯死亡方程估计，在第一阶段仍满足：</p>
<p><img src="equations/eq-073.svg" alt="有限时间内的最坏衰减下界"></p>
<p><img src="figures/s34-recovery-parameter-zh.svg" alt="不同恢复时间与衰减率的保守正下界"></p>
<table><tbody><tr><td>η</td><td>d</td><td>T</td><td>η exp(−dT)</td></tr><tr><td>1</td><td>0.2</td><td>2</td><td>0.670320</td></tr><tr><td>1</td><td>0.5</td><td>4</td><td>0.135335</td></tr><tr><td>1</td><td>0.5</td><td>8</td><td>0.018316</td></tr><tr><td>1</td><td>1</td><td>8</td><td>0.000335</td></tr></tbody></table>
<p>关键在于 d、T 均为与初始状态无关的有限常数，因此该下界严格为正。对于本模型，T_b 来自猎物的统一下界与增长速度，而不是对某一条模拟轨迹的观察。</p>
</details>
<h6>3.4.6 一致持续生存性的完整证明（Proof of Uniform Permanence）</h6>
<p>由 3.4.3 得到 M_x=M_W/e、M_y=M_W；由 3.4.4 得到 ε_x=a exp(−C_x)&gt;0；由 3.4.5 得到 ε_y=η exp(−dT_b)&gt;0。所有四个界限均由参数及固定辅助常数决定，不依赖初始状态。选取足够晚的时间 T(x₀,y₀)，使各项估计同时成立：</p>
<p><img src="equations/eq-058.svg" alt="所有严格正初始状态共享长期上下界"></p>
<p>对应的下极限及上极限形式为：</p>
<p><img src="equations/eq-074.svg" alt="一致持续生存性的下极限与上极限条件"></p>
<p>因此，emk&gt;dβ 是本模型一致持续生存性的充分条件。由 3.3，当 emk≤dβ 时捕食者必然趋于零，所以该条件也是必要条件。证毕。</p>
<details>
<summary><b>具体数学说明：上极限与下极限（Limit Superior and Limit Inferior）</b></summary>
<p>对于长期振荡的函数，普通极限可能不存在。考虑 z(t)=3+sin(t)。在每个充分晚的时间尾部区间，函数的上确界为 4、下确界为 2。因此上极限与下极限分别为：</p>
<p><img src="equations/eq-075.svg" alt="上极限与下极限的定义及振荡函数示例"></p>
<p><img src="figures/s34-limsup-liminf-zh.svg" alt="有界振荡函数的上极限与下极限"></p>
<p>持续生存性允许长期振荡。只要两个种群的长期下极限都被与初始状态无关的正数约束，并具有统一有限上界，即可获得一致持续生存性（若仅知 liminf、limsup，则可适当放宽界限得到最终区间）。</p>
</details>
<h6>3.4.7 数值示例（Numerical Illustration）</h6>
<p>固定模型参数 r=1、k=10、α=0.4、m=2、β=4、e=0.4、d=1.5。</p>
<p><img src="equations/eq-076.svg" alt="数值情景满足入侵条件"></p>
<p>取三个严格正初始状态 A=(1,0.2)、B=(14,4)、C=(3,8)，利用完整非线性 ODE 进行 RK4 数值积分（时间步长 0.01）。</p>
<p><img src="figures/s34-prey-trajectories-zh.svg" alt="三个初始状态的猎物密度轨迹"></p>
<p><img src="figures/s34-predator-trajectories-zh.svg" alt="三个初始状态的捕食者密度轨迹"></p>
<p>对于初始状态 A，可由数值轨迹观察低猎物密度下捕食者先衰减、猎物恢复后捕食者重新增长的过程。</p>
<table><tbody><tr><td>时间 t</td><td>猎物 x(t)</td><td>捕食者 y(t)</td></tr><tr><td>0</td><td>1.0000</td><td>0.2000</td></tr><tr><td>1</td><td>3.9208</td><td>0.0668</td></tr><tr><td>2</td><td>9.6336</td><td>0.0628</td></tr><tr><td>5</td><td>9.8056</td><td>0.2166</td></tr><tr><td>10</td><td>9.4049</td><td>0.6785</td></tr><tr><td>20</td><td>9.2123</td><td>0.9057</td></tr><tr><td>40</td><td>9.2079</td><td>0.9109</td></tr></tbody></table>
<p>这些有限时间的数值轨迹说明恢复机制，而不是一致持续生存性的证明。全局结论由前述不等式保证。</p>
<p><strong>理论界限的计算。</strong> 代入参数得到 s=7.5、a=3.75、b=8.75。计算 C_W 时，对三次函数求导并取正的临界点；该点为非负半轴上的唯一最大值。</p>
<p><img src="equations/eq-077.svg" alt="C_W 的最大值计算"></p>
<p>固定 M_W=C_W/d+1。由于 f 在 [0,b] 上为凹函数，其最小值在端点取得，即 q_b=min{f(0),f(b)}。按照 3.4.3–3.4.5 的公式得到：</p>
<table><tbody><tr><td>数学常数</td><td>数值</td></tr><tr><td>M_W</td><td>6.006851</td></tr><tr><td>M_x</td><td>15.017127</td></tr><tr><td>M_y</td><td>6.006851</td></tr><tr><td>C_x</td><td>4.004567</td></tr><tr><td>ε_x</td><td>0.06837067</td></tr><tr><td>q_b</td><td>0.562500</td></tr><tr><td>γ</td><td>0.281250</td></tr><tr><td>η</td><td>0.333333</td></tr><tr><td>ρ</td><td>0.115385</td></tr><tr><td>T_b</td><td>17.251076</td></tr><tr><td>ε_y</td><td>1.926673e-12</td></tr></tbody></table>
<details>
<summary><b>具体数学说明：理论下界的保守性（Conservativeness of Theoretical Bounds）</b></summary>
<p>显式下界来自多次最坏情况估计：y≤M_y，my/(β+y)≤my/β，ẏ/y≥−d。每次估计以牺牲精确性为代价获得对所有严格正初始状态适用的统一结论。例如，在计算 ε_y 时，假设捕食者在整个最大猎物恢复时间内完全没有捕食增长。</p>
<p>因此 ε_y≈1.93×10⁻¹² 并不代表实际轨迹必然达到该值；它是一个严格正的保证值，而不是最优下界或实际最低种群密度的预测。</p>
</details>
<h6>3.4.8 持续生存条件下的边界行为（Boundary Dynamics under Permanence）</h6>
<p>一致持续生存性只针对严格正初始状态。两条坐标轴均为不变边界，初始不存在的种群不会自行产生。当 emk&gt;dβ 时，非负状态空间的长期行为如下：</p>
<p><img src="figures/s34-boundary-behaviour-zh.svg" alt="持续生存条件下的边界与内部状态"></p>
<table><tbody><tr><td>初始状态</td><td>长期行为</td></tr><tr><td>x₀&gt;0, y₀&gt;0</td><td>两个种群具有统一长期正下界</td></tr><tr><td>x₀&gt;0, y₀=0</td><td>收敛至 E₁=(k,0)</td></tr><tr><td>x₀=0, y₀&gt;0</td><td>收敛至 E₀=(0,0)</td></tr><tr><td>x₀=y₀=0</td><td>保持在原点</td></tr></tbody></table>
<p>由于内部轨迹具有统一正下界，不能趋于 E₁。结合 3.3 的灭绝结论，E₁ 在两种参数区域的吸引域（即收敛至 E₁ 的初始状态集合）为：</p>
<p><img src="equations/eq-078.svg" alt="两种入侵条件下 E₁ 的吸引域"></p>
<h6>3.4 数学结论总结</h6>
<p><img src="figures/s34-proof-summary-zh.svg" alt="一致持续生存性的完整证明结构"></p>
<p>对于本模型，在所有参数为正的条件下，系统从所有严格正初始状态一致持续生存，当且仅当：</p>
<p><img src="equations/eq-079.svg" alt="一致持续生存的充要阈值"></p>
<p>报告对应位置：Report Group 2 v9，Theorem 3.2(ii)，Basin and persistence，<a href="../references/report-v9/Report_Group2_v9.tex">原始 LaTeX</a> 的 <code>thm:boundary-dynamics</code> 证明。上述显式常数、低密度区间估计的中间推导和数值示例是对报告原有证明路线的补充展开。</p>
<h5>报告与可复算来源</h5>
<p>边界结论与两个全局证明对应 <a href="../references/report-v9/Report_Group2_v9.pdf">Group 2, *Report_Group2_v9*</a> 中的 Proposition 3.1 与 Theorem 3.2(i)–(ii)。</p>
</details>
</td>
</tr></tbody>
</table>



---

[返回目录](../README.md) · [报告原文与源码](../references/report-v9/README.md) · [原有公式 LaTeX](equations/SOURCES.md) · [新增公式 LaTeX](equations/source.json) · [两列内容源码](literature.json) · [原文代数与数值核验](verify_source_boundary.py)
