[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 06](../Detailed%20Explanation%20for%20Slide%2006/README.md) · [下一页：Slide 08](../Detailed%20Explanation%20for%20Slide%2008/README.md)

# Slide 07 — 从线性化判断局部稳定性

> 由线性化判断局部稳定性

本页研究固定参数下、某个平衡点附近的轨迹。局部稳定性回答附近扰动的去向。

## 01 — Mathematical Questions（数学问题）

- 已知平衡点后，怎样判断一个小扰动最终衰减还是增大？
- 为什么只算 Jacobian 的迹和行列式，就能完成双曲情形的分类？
- 三次方程根处的斜率能告诉我们什么，又有哪些结论必须另查？

## 02 — Main Results（核心结果）

### 先把平衡点附近的运动写出来

令 $`E^{(j)}=(X_j,Y_j)`$，用 $`u=x-X_j`$、$`v=y-Y_j`$ 表示小扰动。Jacobian（雅可比矩阵）给出扰动的一阶变化：

![\begin{pmatrix}\dot u\\\dot v\end{pmatrix} =J_j\begin{pmatrix}u\\v\end{pmatrix} +O\!\left(\lVert(u,v)\rVert^2\right).](equations/math-37a0c7c95d5a.svg)

特征值的实部表示小扰动在相应方向上的增长或衰减。两个实部都不为零时，平衡点是 **Hyperbolic（双曲）** 的，线性化可以判断局部稳定性。

### 用两个数概括特征值

定义 Trace（迹）和 Determinant（行列式）：

![T_j=\operatorname{tr}J_j,\qquad D_j=\det J_j.](equations/math-83b4909a88a1.svg)

特征值满足

![\lambda^2-T_j\lambda+D_j=0.](equations/math-9a11a5e24a97.svg)

| 条件 | 局部类型 | 小扰动的含义 |
|:---|:---|:---|
| $`D_j\lt 0`$ | Saddle（鞍点） | 一个方向吸引，一个方向排斥 |
| $`D_j\gt 0,\ T_j\lt 0`$ | Sink（吸引型） | 足够小的扰动最终衰减 |
| $`D_j\gt 0,\ T_j\gt 0`$ | Source（排斥型） | 附近非平衡轨迹向外离开 |

这里的吸引是**局部**结论，不代表所有初始状态都趋向这个点；也不等同于 P3 的 Permanence（持续生存）。

### 三次方程已经告诉了我们一半答案

沿用 P5 的平衡多项式 $`P(X)=m(X-s)-Xf(X)`$，其中 $`s=d\beta/(em)`$。本模型有一个关键联系：

![\boxed{D_j=d\left(1-\frac{s}{X_j}\right)P'(X_j).}](equations/math-d5bf61d10889.svg)

共存平衡点满足 $`X_j\gt s`$，所以前面的因子为正：**根处斜率的正负，就是行列式的正负。** 三个不同根从左到右的斜率依次为正、负、正。

![真实参数例子中，三个根的斜率与行列式符号](figures/root-slopes-zh.svg)

**因此，中间的共存平衡点必然是鞍点。两个外侧点的行列式为正，还要检查迹，才能判断它们吸引还是排斥。** 图中是多项式的函数曲线，不是时间轨迹，也不是参数分岔图；参数与数值见 7.4。

若出现 $`D_j=0`$，或 $`D_j\gt 0`$ 且 $`T_j=0`$，就进入 [P8 的非线性分析](../Detailed%20Explanation%20for%20Slide%2008/README.md)。

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

两列均保留可展开的完整数学说明：左列按原文的方程和定理位置逐步计算，右列给出本模型的对应推导。原文省略而在这里补出的代数步骤已在相应位置说明。

### 7.1 · 把线性化写到本模型上

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，§3.2、Lemma 3.2.3(i)。</strong> 原文四个偏导、平衡条件消项、共存 Jacobian、迹与行列式全部展开。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文实际在哪里计算局部稳定性？</h4>
<p><strong>Haque (2011)，§3.2 的一般 Jacobian、§3.2.3 及 Lemma 3.2.3(i)，印刷页 3–4。</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文</a>。以下先对原论文向量场求导，再在共存点代入平衡条件。</p>
<h4>第一步：平移到原文的共存平衡点</h4>
<p>原文的 <img src="equations/inline-99166a718fca.svg" alt="Q=ax+by+c" align="middle" />，</p>
<p><img src="equations/math-2434127598f2.svg" alt="F_1=rx(1-x/k)-mxy/Q,\qquad F_2=emxy/Q-dy-hy^2." /></p>
<p>令 <img src="equations/inline-73fb4209a4b2.svg" alt="E_*=(X,Y)" align="middle" /> 为正平衡点，扰动为 <img src="equations/inline-d62bf0faa197.svg" alt="u=x-X,v=y-Y" align="middle" />。因为 <img src="equations/inline-0131612e4e04.svg" alt="F_1(E_*)=F_2(E_*)=0" align="middle" />，Taylor 展开给出</p>
<p><img src="equations/math-a54a9f1c6ec3.svg" alt="\begin{pmatrix}\dot u\\\dot v\end{pmatrix}
=J_*\begin{pmatrix}u\\v\end{pmatrix}+O(u^2+v^2)." /></p>
<p>矩阵中的偏导对状态求取；此时参数固定，也没有对 <img src="equations/inline-8e18362ff3f5.svg" alt="X,Y" align="middle" /> 求参数导数。</p>
<h4>第二步：完整写出四个偏导</h4>
<p>商法则利用 <img src="equations/inline-31d8d77b38bb.svg" alt="Q_x=a,Q_y=b" align="middle" />，得到</p>
<p><img src="equations/math-943922dbf693.svg" alt="\begin{aligned}
F_{1x}&amp;=r(1-2x/k)-my/Q+amxy/Q^2,\\
F_{1y}&amp;=-mx/Q+bmxy/Q^2=-mx(ax+c)/Q^2,\\
F_{2x}&amp;=emy/Q-aemxy/Q^2=emy(by+c)/Q^2,\\
F_{2y}&amp;=emx/Q-bemxy/Q^2-d-2hy.
\end{aligned}" /></p>
<p>这一步保留所有分母导数；例如 <img src="equations/inline-f2ea19a6a542.svg" alt="F_{1y}" align="middle" /> 既有分子求导项，也有分母求导项，两项合并才出现 <img src="equations/inline-360a309ffa4d.svg" alt="ax+c" align="middle" />。</p>
<h4>第三步：按原文利用两个平衡等式化简</h4>
<p>令 <img src="equations/inline-009991db8c0d.svg" alt="Q_*=aX+bY+c" align="middle" />。在正平衡点，</p>
<p><img src="equations/math-df2ef39b8c82.svg" alt="r(1-X/k)=mY/Q_*,\qquad emX/Q_*=d+hY." /></p>
<p>第一个等式让 <img src="equations/inline-cf1d14baa90f.svg" alt="F_{1x}" align="middle" /> 中的 <img src="equations/inline-c39937f13478.svg" alt="r(1-X/k)-mY/Q_*" align="middle" /> 抵消；第二个让 <img src="equations/inline-90e02e57bc87.svg" alt="F_{2y}" align="middle" /> 中的 <img src="equations/inline-68ed44896b31.svg" alt="emX/Q_*-d-2hY" align="middle" /> 变成 <img src="equations/inline-75a3aeaa6669.svg" alt="-hY" align="middle" />。因此</p>
<p><img src="equations/math-474b8e0fdad5.svg" alt="J_*=\begin{pmatrix}
-rX/k+amXY/Q_*^2&amp;-mX(aX+c)/Q_*^2\\
emY(bY+c)/Q_*^2&amp;-bemXY/Q_*^2-hY
\end{pmatrix}." /></p>
<h4>第四步：从矩阵提取两个实际稳定性量</h4>
<p>把对角元相加：</p>
<p><img src="equations/math-cf6523c21a45.svg" alt="T=-rX/k+mXY(a-eb)/Q_*^2-hY." /></p>
<p>把对角乘积减去非对角乘积：</p>
<p><img src="equations/math-b9dfe8503abe.svg" alt="\begin{aligned}
D={}&amp;\left(-\frac{rX}k+\frac{amXY}{Q_*^2}\right)
\left(-\frac{bemXY}{Q_*^2}-hY\right)\\
&amp;+\frac{em^2XY(aX+c)(bY+c)}{Q_*^4}.
\end{aligned}" /></p>
<p>第二项为正，但第一项的符号仍取决于 <img src="equations/inline-cf1d14baa90f.svg" alt="F_{1x}" align="middle" />。因此只看非对角元一负一正，不能完成稳定性判断。</p>
<h4>第五步：解释线性化为什么与扰动有关</h4>
<p>若 <img src="equations/inline-a3e5d1b1d316.svg" alt="J_*q=\lambda q" align="middle" />，则 <img src="equations/inline-2a6d03a53e73.svg" alt="z(t)=e^{\lambda t}q" align="middle" /> 满足 <img src="equations/inline-08ca1679ab5b.svg" alt="\dot z=J_*z" align="middle" />。实部为负时指数包络衰减，实部为正时增长。两个实部均非零时，双曲平衡点的局部动力学可用这一步判断。右列按我们的弱阿利增长与不同分母重新求导，随后得到自己的 <img src="equations/inline-f5a6fda3b4e8.svg" alt="T_j,D_j" align="middle" />。</p>

</details>
</td>
<td width="50%" valign="top">
<p>我们的 F(x,y)=xf(x)−mxy/(β+y)、G(x,y)=y(emx/(β+y)−d) 光滑；在共存平衡点 E_j 计算四个偏导得到 J_j。 由 emX/(β+Y)=d 与 f(X)=mY/(β+Y)，得到 J_j 的化简形式，再计算 T_j、D_j。</p>
<details><summary><strong>具体数学说明：7.1 本模型完整推导</strong></summary>
<h6>从原始系统开始</h6>
<p>本页保持原始状态变量和时间，不作无量纲化。记</p>
<p><img src="equations/math-f3b2c181cd88.svg" alt="\begin{aligned} F(x,y)&amp;=xf(x)-\frac{mxy}{\beta+y},\\ G(x,y)&amp;=y\left(\frac{emx}{\beta+y}-d\right),\\ f(x)&amp;=r(1-x/k)(1+\alpha x). \end{aligned}"></p>
<p>所有参数均为正，沿用报告的弱阿利条件 <img src="equations/inline-979466357c2e.svg" alt="\alpha k\gt 1" align="middle" />。Jacobian 是对右端函数求偏导，而不是对平衡点坐标求导：</p>
<p><img src="equations/math-92f5e4cd6623.svg" alt="J(x,y)= \begin{pmatrix} F_x&amp;F_y\\G_x&amp;G_y \end{pmatrix}."></p>
<p>乘积法则与商法则分别给出</p>
<p><img src="equations/math-64e6633cd165.svg" alt="\begin{aligned} F_x&amp;=f(x)+xf'(x)-\frac{my}{\beta+y},\\ F_y&amp;=-\frac{m\beta x}{(\beta+y)^2},\\ G_x&amp;=\frac{em y}{\beta+y},\\ G_y&amp;=\frac{em\beta x}{(\beta+y)^2}-d. \end"></p>
<p>例如，<img src="equations/inline-fff8da11f02a.svg" alt="\partial_y[y/(\beta+y)]=\beta/(\beta+y)^2" align="middle" />，因此 <img src="equations/inline-4125bda2018b.svg" alt="F_y" align="middle" /> 中必须保留因子 <img src="equations/inline-f3f3804480e8.svg" alt="\beta" align="middle" />。</p>
<h6>在共存平衡点代入两条平衡条件</h6>
<p>在 <img src="equations/inline-0379963dca13.svg" alt="E^{(j)}=(X_j,Y_j)" align="middle" />，<img src="equations/inline-228856d0603e.svg" alt="X_j,Y_j\gt 0" align="middle" />，所以</p>
<p><img src="equations/math-b0a4a963d4ed.svg" alt="\frac{emX_j}{\beta+Y_j}=d, \qquad f(X_j)=\frac{mY_j}{\beta+Y_j}."></p>
<p>令 <img src="equations/inline-1c38970ee1ca.svg" alt="s=d\beta/(em)" align="middle" />，则</p>
<p><img src="equations/math-a5bfb2718496.svg" alt="\frac{\beta}{\beta+Y_j}=\frac{s}{X_j}, \qquad \frac{Y_j}{\beta+Y_j}=1-\frac{s}{X_j}."></p>
<p>逐项简化：</p>
<p>• <img src="equations/inline-0848fd096ea5.svg" alt="F_x" align="middle" /> 中 <img src="equations/inline-fcf8660e9248.svg" alt="f(X_j)" align="middle" /> 与捕食损失项抵消，留下 <img src="equations/inline-3ebd013f9d29.svg" alt="X_jf&#x27;(X_j)" align="middle" />。</p>
<p>• <img src="equations/inline-f7e45a105ee4.svg" alt="F_y=-m\beta X_j/(emX_j/d)^2=-ds/(eX_j)" align="middle" />。</p>
<p>• <img src="equations/inline-69354a6a88ec.svg" alt="G_x=em(1-s/X_j)" align="middle" />。</p>
<p>• <img src="equations/inline-6d6d10e75abd.svg" alt="G_y=d\beta/(\beta+Y_j)-d=-d(1-s/X_j)" align="middle" />。</p>
<p>因此</p>
<p><img src="equations/math-43d7ab3d2d20.svg" alt="Mathematical formula" /></p>
<p>矩阵的左上项描述猎物方向的局部反馈，右下项为负，两个非对角项分别为负、正，反映捕食者增加对猎物的负影响，以及猎物增加对捕食者的正影响。最终稳定性由整个矩阵决定，不能只看某一个元素。</p>
<h6>迹的显式表达式</h6>
<p>直接相加对角项：</p>
<p><img src="equations/math-16a276a87c9c.svg" alt="T_j=X_jf'(X_j)-d\left(1-\frac{s}{X_j}\right)."></p>
<p>由于</p>
<p><img src="equations/math-d5a4f1f9dab0.svg" alt="f'(x)=r\left(\alpha-\frac1k-\frac{2\alpha x}{k}\right),"></p>
<p>也可以写成</p>
<p><img src="equations/math-33b03970d95d.svg" alt="\begin{aligned} T_j={}&amp;rX_j\left(\alpha-\frac1k-\frac{2\alpha X_j}{k}\right)\\ &amp;-d\left(1-\frac{d\beta}{emX_j}\right). \end{aligned}"></p>
</details>
</td>
</tr></tbody>
</table>

### 7.2 · 连接平衡多项式与行列式

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，三次平衡方程与 Jacobian 的具体连接。</strong> 从原方程补算零增长线链式求导，得到源模型自己的正前因子恒等式。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>将原论文分别列出的三次式与 Jacobian 接起来</h4>
<p><strong>Haque (2011)，式 (3.1)–(3.2) 与 §3.2 的 Jacobian。</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文</a>。原文列出这两项对象；以下导数恒等式由它的实际方程补算，用于对照右列的 <img src="equations/inline-6dda0065e0ea.svg" alt="D_j\propto P&#x27;(X_j)" align="middle" />。</p>
<h4>第一步：沿原论文的捕食者零增长线参数化</h4>
<p>在本节独立定义原方程的记号，设 <img src="equations/inline-34240d9c20ad.svg" alt="z=Y" align="middle" />，</p>
<p><img src="equations/math-b79e9ebd9a5d.svg" alt="M=em-a(d+hz),\quad N=(d+hz)(bz+c),\quad X(z)=N/M," /></p>
<p>且 <img src="equations/inline-6eae2f05c945.svg" alt="0&lt;z&lt;(em-ad)/(ah)" align="middle" />。在这条曲线上 <img src="equations/inline-51184f03e977.svg" alt="F_2(X(z),z)=0" align="middle" /> 恒成立；而</p>
<p><img src="equations/math-05021d605a1d.svg" alt="Q(X(z),z)=\frac{em(bz+c)}M." /></p>
<h4>第二步：把剩下的猎物方程写成三次式乘一个因子</h4>
<p>先把本节使用的原文三次式完整定义为</p>
<p><img src="equations/math-9e22a99fe978.svg" alt="\mathcal C(z)=kzM(z)^2-re(bz+c)[kM(z)-N(z)]." /></p>
<p>将零增长线代入原猎物方程，得到</p>
<p><img src="equations/math-725c563acefb.svg" alt="\frac{F_1(X(z),z)}{X(z)}
=-\frac{\mathcal C(z)}{keM(bz+c)}." /></p>
<p>再乘 <img src="equations/inline-1fd84547c93d.svg" alt="X=N/M" align="middle" />，其中 <img src="equations/inline-517eb1ae5126.svg" alt="N=(d+hz)(bz+c)" align="middle" />：</p>
<p><img src="equations/math-b339132c1c99.svg" alt="\Gamma(z):=F_1(X(z),z)
=-\frac{d+hz}{keM^2}\mathcal C(z)." /></p>
<p>设 <img src="equations/inline-10c7caeba58a.svg" alt="z_*" align="middle" /> 是一个可行根。求导后含 <img src="equations/inline-045a12046cd4.svg" alt="\mathcal C(z_*)" align="middle" /> 的项消失，得到</p>
<p><img src="equations/math-b7c387f981de.svg" alt="\Gamma&#x27;(z_*)=-\frac{d+hz_*}{keM(z_*)^2}\mathcal C&#x27;(z_*)." /></p>
<h4>第三步：对另一条零增长恒等式求导</h4>
<p><img src="equations/math-172064104304.svg" alt="F_{2x}X&#x27;(z)+F_{2y}=0." /></p>
<p>这里 <img src="equations/inline-dd96abf6e36c.svg" alt="F_{2x}=emy(by+c)/Q^2&gt;0" align="middle" />，所以 <img src="equations/inline-2d1364102d43.svg" alt="X&#x27;=-F_{2y}/F_{2x}" align="middle" />。另一方面，</p>
<p><img src="equations/math-e5dee4555704.svg" alt="\Gamma&#x27;=F_{1x}X&#x27;+F_{1y}
=\frac{-F_{1x}F_{2y}+F_{1y}F_{2x}}{F_{2x}}
=-\frac{\det J_*}{F_{2x}}." /></p>
<p>这一步把沿零增长线的一维导数与二维行列式精确联系起来。</p>
<h4>第四步：化简前因子并确定它的符号</h4>
<p>在该零增长线上，</p>
<p><img src="equations/math-f6ff5bb26d96.svg" alt="F_{2x}=\frac{emz(bz+c)}{Q^2}
=\frac{zM^2}{em(bz+c)}." /></p>
<p>结合上面两式得到</p>
<p><img src="equations/math-1cc99eb64a09.svg" alt="\boxed{\det J_*=
\frac{z_*(d+hz_*)}{ke^2m(bz_*+c)}\mathcal C&#x27;(z_*).}" /></p>
<p>在生态可行区间中，前因子严格为正。因此原论文捕食者三次式根处的斜率，也精确决定共存 Jacobian 行列式的符号。</p>
<h4>第五步：对三个可行简单根分别计算斜率</h4>
<p>若 <img src="equations/inline-418be29456c0.svg" alt="z_1&lt;z_2&lt;z_3" align="middle" /> 都可行，</p>
<p><img src="equations/math-72601587cf0f.svg" alt="\mathcal C(z)=\theta_1(z-z_1)(z-z_2)(z-z_3),\qquad\theta_1&gt;0." /></p>
<p>于是</p>
<p><img src="equations/math-38f0a03f668d.svg" alt="\mathcal C&#x27;(z_j)=\theta_1\prod_{\ell\ne j}(z_j-z_\ell)," /></p>
<p>三者符号依次为 <img src="equations/inline-f830e916d61b.svg" alt="+,-,+" align="middle" />。中间根必为鞍点；外侧根仍需计算迹。二重、三重根处 <img src="equations/inline-a9cec9256b8e.svg" alt="\mathcal C&#x27;=0" align="middle" />，所以存在零特征值。右列从自己的 <img src="equations/inline-82bda20a2817.svg" alt="P(X)" align="middle" /> 推导对应恒等式，而非将原文这个前因子直接搬过去。</p>

</details>
</td>
<td width="50%" valign="top">
<p>我们将 J_j 行列式逐项展开，并以 P'=m−f(X)−Xf'(X) 代换，得到 D_j=d(1−s/X_j)P'(X_j)。 因此 D₂&lt;0，中间平衡点必然为 Saddle；两个外侧 D&gt;0，但是否 Sink 仍需检查 T。</p>
<details><summary><strong>具体数学说明：7.2 本模型完整推导</strong></summary>
<h6>第一步：展开行列式</h6>
<p>为方便阅读，暂记 <img src="equations/inline-6a6b4aac5471.svg" alt="\theta_j=1-s/X_j\gt 0" align="middle" />。由 7.1 的矩阵，</p>
<p><img src="equations/math-a0fa7fca9800.svg" alt="\begin{aligned} D_j &amp;=(X_jf'(X_j))(-d\theta_j) -\left(-\frac{ds}{eX_j}\right)(em\theta_j)\\ &amp;=-d\theta_jX_jf'(X_j)+\frac{dms}{X_j}\theta_j\\ &amp;=d\theta_j\left(\frac{ms}{"></p>
<h6>第二步：对平衡多项式求导</h6>
<p>求关于 <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" /> 的导数时，模型参数固定，所以 <img src="equations/inline-043a718774c5.svg" alt="s" align="middle" /> 是常数：</p>
<p><img src="equations/math-213b104ce019.svg" alt="P(X)=m(X-s)-Xf(X), \qquad P'(X)=m-f(X)-Xf'(X)."></p>
<p>在根 <img src="equations/inline-2a1409e6c836.svg" alt="X_j" align="middle" /> 上，<img src="equations/inline-86dec1e53a81.svg" alt="P(X_j)=0" align="middle" /> 给出</p>
<p><img src="equations/math-18ed0e67eb80.svg" alt="f(X_j)=m\left(1-\frac{s}{X_j}\right)."></p>
<p>代回后得到</p>
<p><img src="equations/math-c08d08b0ca57.svg" alt="P'(X_j)=\frac{ms}{X_j}-X_jf'(X_j)."></p>
<p>这正是行列式中的括号，因此</p>
<p><img src="equations/math-d5bf61d10889.svg" alt="\boxed{D_j=d\left(1-\frac{s}{X_j}\right)P'(X_j).}"></p>
<p>这里 <img src="equations/inline-b1670fb43275.svg" alt="D_j" align="middle" /> 是 Jacobian 的行列式；它不是 P5 写三次多项式 <img src="equations/inline-b5b00514e4f1.svg" alt="AX^3+BX^2+CX+D" align="middle" /> 时使用的常数项 <img src="equations/inline-3f39d5c348e5.svg" alt="D" align="middle" />。</p>
<h6>第三步：三个不同根为什么必有“正、负、正”斜率？</h6>
<p>设 <img src="equations/inline-4781e61d2465.svg" alt="X_1\lt X_2\lt X_3" align="middle" />，首项系数 <img src="equations/inline-e51459652a45.svg" alt="A=r\alpha/k\gt 0" align="middle" />。因式分解为</p>
<p><img src="equations/math-c1af49cb3e32.svg" alt="P(X)=A(X-X_1)(X-X_2)(X-X_3)."></p>
<p>在一个根处求导，只有对相应因子求导的那一项不为零：</p>
<p><img src="equations/math-5264cd32cf81.svg" alt="\begin{aligned} P'(X_1)&amp;=A(X_1-X_2)(X_1-X_3)&gt;0,\\ P'(X_2)&amp;=A(X_2-X_1)(X_2-X_3)&lt;0,\\ P'(X_3)&amp;=A(X_3-X_1)(X_3-X_2)&gt;0. \end{aligned}"></p>
<p>所以 <img src="equations/inline-57cb3c618fa6.svg" alt="D_2\lt 0" align="middle" />，中间点的两个特征值为异号实数，它必然是鞍点。<img src="equations/inline-346a225df887.svg" alt="D_1,D_3\gt 0" align="middle" /> 只排除了鞍点；它们还可能是吸引型、排斥型，或处于零迹的临界情况。</p>
<h6>其他根结构也可以一起判断</h6>
<p><strong>仅有一个简单可行根。</strong> 由 P5 的 <img src="equations/inline-f98fdf38ddba.svg" alt="P(s)\lt 0\lt P(k)" align="middle" />，且区间内只有这个根，曲线必由负穿到正。简单根的导数不为零，因此 <img src="equations/inline-06dec1c9f650.svg" alt="P&#x27;(X_j)\gt 0" align="middle" />、<img src="equations/inline-b61353984c90.svg" alt="D_j\gt 0" align="middle" />。</p>
<p><strong>一个二重根和一个简单根。</strong> 若</p>
<p><img src="equations/math-e558eb150238.svg" alt="P(X)=A(X-z)^2(X-w),\qquad z\ne w,"></p>
<p>则在简单根处</p>
<p><img src="equations/math-e2f6766bf5ac.svg" alt="P'(w)=A(w-z)^2&gt;0,"></p>
<p>所以简单平衡点仍有正行列式；在二重根处 <img src="equations/inline-b19de9f54435.svg" alt="P&#x27;(z)=0" align="middle" />，行列式为零。</p>
<p><strong>一个三重根。</strong> <img src="equations/inline-68b237644b88.svg" alt="P(X)=A(X-z)^3" align="middle" /> 同样给出 <img src="equations/inline-b19de9f54435.svg" alt="P&#x27;(z)=0" align="middle" />。重数只能告诉我们需要进入 P8，不能仅凭 <img src="equations/inline-e7e45e952d4a.svg" alt="D=0" align="middle" /> 判定吸引或排斥。</p>
</details>
</td>
</tr></tbody>
</table>

### 7.3 · 由迹与行列式完成双曲分类

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，Lemma 3.2.3(i)。</strong> 从 <img src="equations/inline-5ca8086fb995.svg" alt="Q_*^2&gt;bcY" align="middle" /> 的具体估计推到原文充分稳定条件，再完成特征值符号论证。 另展开 Megretski Theorem 8.1 的 Lyapunov 矩阵证明及光滑余项条件。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文怎样从矩阵项的符号得到稳定？</h4>
<p><strong>Haque (2011)，Lemma 3.2.3(i) 的证明，印刷页 4。</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文</a>。原文先估计猎物对角元，再利用其余三项的固定符号。这里把每个不等式的来源写出。</p>
<h4>第一步：展开原文的关键上界</h4>
<p>在共存点 <img src="equations/inline-009991db8c0d.svg" alt="Q_*=aX+bY+c" align="middle" />，</p>
<p><img src="equations/math-b840ddd8c9b1.svg" alt="J_{11}=-\frac{rX}k+\frac{amXY}{Q_*^2}." /></p>
<p>因为 <img src="equations/inline-98480de3ae3a.svg" alt="Q_*&gt;bY" align="middle" /> 且 <img src="equations/inline-b952512c33cd.svg" alt="Q_*&gt;c" align="middle" />，有 <img src="equations/inline-5ca8086fb995.svg" alt="Q_*^2&gt;bcY" align="middle" />，因此</p>
<p><img src="equations/math-c93a8e7d1942.svg" alt="\frac{amXY}{Q_*^2}&lt;\frac{amX}{bc},\qquad
J_{11}&lt;X\left(-\frac rk+\frac{am}{bc}\right)." /></p>
<p>若</p>
<p><img src="equations/math-c7f5a1f7c6bc.svg" alt="m&lt;m^{[g]}:=\frac{rbc}{ak}," /></p>
<p>右端严格为负，所以 <img src="equations/inline-6a095417cd16.svg" alt="J_{11}&lt;0" align="middle" />。这就是原文的充分局部稳定条件的具体来历。</p>
<h4>第二步：逐项核对其余三个符号</h4>
<p><img src="equations/math-7e72a0595c58.svg" alt="J_{12}=-\frac{mX(aX+c)}{Q_*^2}&lt;0,
\quad J_{21}=\frac{emY(bY+c)}{Q_*^2}&gt;0," /></p>
<p><img src="equations/math-d51c81d45d8c.svg" alt="J_{22}=-\frac{bemXY}{Q_*^2}-hY&lt;0." /></p>
<p>因此</p>
<p><img src="equations/math-63c8f634d709.svg" alt="T=J_{11}+J_{22}&lt;0,\qquad
D=J_{11}J_{22}-J_{12}J_{21}&gt;0." /></p>
<p>在行列式中，第一项是两个负数的乘积，第二项是减去一个负数，所以两项都提供正贡献。</p>
<h4>第三步：为什么 <img src="equations/inline-0509d19663b1.svg" alt="T&lt;0,D&gt;0" align="middle" /> 就够？</h4>
<p>对于 <img src="equations/inline-fdf6b38c0aa0.svg" alt="J=\begin{pmatrix}a_0&amp;b_0\\c_0&amp;d_0\end{pmatrix}" align="middle" />，直接展开：</p>
<p><img src="equations/math-6bd73a798aeb.svg" alt="\det(\lambda I-J)=(\lambda-a_0)(\lambda-d_0)-b_0c_0
=\lambda^2-T\lambda+D." /></p>
<p>所以</p>
<p><img src="equations/math-6031db5ef02e.svg" alt="\lambda_{\pm}=\frac{T\pm\sqrt{T^2-4D}}2." /></p>
<p>若两根实，由乘积 <img src="equations/inline-d45123816b8e.svg" alt="D&gt;0" align="middle" /> 知同号，由和 <img src="equations/inline-deb2aa357890.svg" alt="T&lt;0" align="middle" /> 知都负；若两根非实，实部共同为 <img src="equations/inline-037d402bfea5.svg" alt="T/2&lt;0" align="middle" />。这把原文的迹、行列式结论落实为扰动指数衰减。</p>
<h4>第四步：充分条件不满足时怎样继续？</h4>
<p><img src="equations/inline-c7924f15bf63.svg" alt="m\ge m^{[g]}" align="middle" /> 仅表示上述上界不能保证 <img src="equations/inline-6a095417cd16.svg" alt="J_{11}&lt;0" align="middle" />。仍可直接计算实际 <img src="equations/inline-f894108826c6.svg" alt="T,D" align="middle" />：<img src="equations/inline-7d857db4f9d6.svg" alt="D&lt;0" align="middle" /> 给出鞍点；<img src="equations/inline-f3c9e56e5705.svg" alt="D&gt;0,T&lt;0" align="middle" /> 给出 sink；<img src="equations/inline-6a1f37818a57.svg" alt="D&gt;0,T&gt;0" align="middle" /> 给出 source。再由 <img src="equations/inline-db5528716486.svg" alt="T^2-4D" align="middle" /> 区分实特征值的结点与复特征值的焦点。右列采用这组逐点判别，而不把源论文的充分参数界移植到我们不同的增长模型。</p>
<h4>第五步：为什么负实部谱真的决定非线性系统的局部吸引？</h4>
<p><strong>Megretski (2003)，Lecture 8，§8.1.1，Theorem 8.1(a)，页 2；证明见 §8.1.2，页 3。</strong> <a href="https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/da3ee58a1bcd2becd6920e201eeea7b1_lec8_6243_2003.pdf#page=2">MIT 原文</a>。原文实际研究平移后的 <img src="equations/inline-0345f7acd102.svg" alt="\dot z=a(z)" align="middle" />，并写成</p>
<p><img src="equations/math-af46125b4cfb.svg" alt="\dot z=Az+R(z),\qquad \frac{\|R(z)\|}{\|z\|}\longrightarrow0." /></p>
<p>其证明选择满足 Lyapunov 方程 <img src="equations/inline-c1f177f215e0.svg" alt="PA+A^TP=-I" align="middle" /> 的对称正定矩阵 <img src="equations/inline-5c62e091b8c0.svg" alt="P" align="middle" />。下面把中间范数估计完整补出。若 <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> 为 Hurwitz 矩阵，定义</p>
<p><img src="equations/math-1afe3bad34af.svg" alt="P=\int_0^\infty e^{A^Tt}e^{At}\,dt." /></p>
<p><img src="equations/inline-aca07db19a31.svg" alt="e^{At}" align="middle" /> 指数衰减保证积分收敛；对 <img src="equations/inline-2aaf8c0d5398.svg" alt="z\ne0" align="middle" />，<img src="equations/inline-ffdbe0141be4.svg" alt="z^TPz=\int_0^\infty\|e^{At}z\|^2dt&gt;0" align="middle" />。再积分 <img src="equations/inline-70f1d3a8e73f.svg" alt="e^{A^Tt}e^{At}" align="middle" /> 的导数：</p>
<p><img src="equations/math-568c9b1db9ea.svg" alt="A^TP+PA=[e^{A^Tt}e^{At}]_0^\infty=-I." /></p>
<p>取 <img src="equations/inline-7ef4186fd186.svg" alt="V(z)=z^TPz" align="middle" />，记 <img src="equations/inline-5c62e091b8c0.svg" alt="P" align="middle" /> 的最小、最大特征值为 <img src="equations/inline-40345fe27adb.svg" alt="p_{\min},p_{\max}&gt;0" align="middle" />。则</p>
<p><img src="equations/math-270ca2635e34.svg" alt="p_{\min}\|z\|^2\le V(z)\le p_{\max}\|z\|^2," /></p>
<p><img src="equations/math-98585ed3735e.svg" alt="\dot V=-\|z\|^2+2z^TPR(z)
\le-\|z\|^2+2p_{\max}\|z\|\|R(z)\|." /></p>
<p>在足够小的球中，余项满足 <img src="equations/inline-48fbfc88092e.svg" alt="\|R(z)\|\le\|z\|/(4p_{\max})" align="middle" />，所以</p>
<p><img src="equations/math-c3e9588202c7.svg" alt="\dot V\le-\frac12\|z\|^2\le-\frac{V}{2p_{\max}}." /></p>
<p>取完全包含在这个小球内的足够小的 <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> 下水平集。因为边界上 <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> 下降，轨道不能从它向外穿出，故从其中出发的解在所有后续时刻都满足该估计。积分后得到</p>
<p><img src="equations/math-0e87358ae0c4.svg" alt="\|z(t)\|\le\sqrt{\frac{p_{\max}}{p_{\min}}}\,
e^{-t/(4p_{\max})}\|z(0)\|." /></p>
<p>这实际证明了局部指数稳定，不只是从线性图形猜测衰减。积分表示与明确范数界是对讲义 Lyapunov 方程证明补出的中间计算。Haque 原模型中 <img src="equations/inline-37dc0bba21bf.svg" alt="Q&gt;0" align="middle" /> 保证向量场光滑，余项为 <img src="equations/inline-f22ab2a9aa8f.svg" alt="O(\|z\|^2)" align="middle" />；前面的 <img src="equations/inline-0509d19663b1.svg" alt="T&lt;0,D&gt;0" align="middle" /> 又保证 <img src="equations/inline-0503e083758a.svg" alt="A=J_*" align="middle" /> 为 Hurwitz，因此定理条件已逐项验证。右列的 <img src="equations/inline-e947cc206d71.svg" alt="\beta+y&gt;0" align="middle" /> 也满足同样的光滑性条件。</p>
<p>Theorem 8.1(c) 则另行证明：只要有一个特征值实部为正，平衡点就不稳定。因此 source 和 saddle 的不稳定结论依靠该部分；上面的二次函数证明专门说明 sink 的吸引性。负实部重复特征值不妨碍此结论：Jordan 块带来的 <img src="equations/inline-c8cd5ed07380.svg" alt="t e^{\lambda t}" align="middle" /> 等多项式因子，在 <img src="equations/inline-38b154d6fe0b.svg" alt="\operatorname{Re}\lambda&lt;0" align="middle" /> 时仍以稍慢的指数速率衰减。</p>

</details>
</td>
<td width="50%" valign="top">
<p>对每个本模型共存根计算 T_j、D_j；D&lt;0 为 Saddle，D&gt;0,T&lt;0 为 Sink，D&gt;0,T&gt;0 为 Source。 我们的 T²−4D≥0 时特征值为实数，否则为复共轭；在 D=0 或 T=0,D&gt;0 时交由 Slide 08 处理。</p>
<details><summary><strong>具体数学说明：7.3 本模型完整推导</strong></summary>
<h6>为什么只有迹和行列式就够用？</h6>
<p>写</p>
<p><img src="equations/math-7da419c0b720.svg" alt="Jacobian 的四个矩阵元素"></p>
<p>这里 <img src="equations/inline-86bc40a9dfa0.svg" alt="d_0" align="middle" /> 是矩阵元素，不是模型死亡率。于是</p>
<p><img src="equations/math-f9eca28365b9.svg" alt="\begin{aligned} \det(\lambda I-J_j) &amp;=(\lambda-a)(\lambda-d_0)-bc\\ &amp;=\lambda^2-(a+d_0)\lambda+(ad_0-bc)\\ &amp;=\lambda^2-T_j\lambda+D_j. \end{aligned}"></p>
<p>因此</p>
<p><img src="equations/math-3a2b02a235a6.svg" alt="\lambda_j^{\pm} =\frac{T_j\pm\sqrt{T_j^2-4D_j}}{2}, \qquad \lambda_j^++\lambda_j^-=T_j, \qquad \lambda_j^+\lambda_j^-=D_j."></p>
<p>• <strong><img src="equations/inline-c4171282aabd.svg" alt="D_j\lt 0" align="middle" />：</strong> 两根为异号实数。也可直接看 <img src="equations/inline-c963f38d55b0.svg" alt="T_j^2-4D_j\gt T_j^2" align="middle" />，所以一个根为正、一个为负。平衡点是鞍点。</p>
<p>• <strong><img src="equations/inline-b61353984c90.svg" alt="D_j\gt 0" align="middle" />、<img src="equations/inline-733ad5a6a65c.svg" alt="T_j\lt 0" align="middle" />：</strong> 若特征值为实数，则同号且和为负，因此都为负；若为共轭复数，则共同实部为 <img src="equations/inline-8f7375043cc7.svg" alt="T_j/2\lt 0" align="middle" />。平衡点局部渐近稳定，是 sink。</p>
<p>• <strong><img src="equations/inline-b61353984c90.svg" alt="D_j\gt 0" align="middle" />、<img src="equations/inline-d330464f9150.svg" alt="T_j\gt 0" align="middle" />：</strong> 同理，两特征值的实部都为正。平衡点是 source。</p>
<h6>节点还是焦点？</h6>
<p>先确认 <img src="equations/inline-b61353984c90.svg" alt="D_j\gt 0" align="middle" /> 且 <img src="equations/inline-052c95dd063b.svg" alt="T_j\ne0" align="middle" />，再定义线性化判别量</p>
<p><img src="equations/math-9f2c12eba1ba.svg" alt="Q_j=T_j^2-4D_j."></p>
<p>这里 <img src="equations/inline-a05d3c840afe.svg" alt="Q_j" align="middle" /> 与 P5 的三次多项式判别式 <img src="equations/inline-0161800ae8be.svg" alt="\Delta_P" align="middle" /> 是不同对象。</p>
<table><tbody><tr><td><img src="equations/inline-a05d3c840afe.svg" alt="Q_j" align="middle" /></td><td>特征值</td><td>局部类型</td></tr><tr><td><img src="equations/inline-51a270dcbfc4.svg" alt="Q_j\gt 0" align="middle" /></td><td>两个不同的同号实特征值</td><td>Node（结点）</td></tr><tr><td><img src="equations/inline-742afe0c7001.svg" alt="Q_j\lt 0" align="middle" /></td><td>一对实部非零的共轭复特征值</td><td>Focus（焦点）</td></tr><tr><td><img src="equations/inline-484618d990f6.svg" alt="Q_j=0" align="middle" /></td><td>重复的实特征值 <img src="equations/inline-e8ec1f9aedd7.svg" alt="T_j/2\ne0" align="middle" /></td><td>重复特征值结点</td></tr></tbody></table>
<p>在本模型，<img src="equations/inline-0ac39d8c5c3e.svg" alt="J_{12}=-ds/(eX_j)\ne0" align="middle" />。因此 <img src="equations/inline-484618d990f6.svg" alt="Q_j=0" align="middle" /> 时 <img src="equations/inline-2669ee857bf5.svg" alt="J_j" align="middle" /> 不可能是纯数量矩阵 <img src="equations/inline-fbb6ed96142b.svg" alt="(T_j/2)I" align="middle" />，只有一个独立特征方向；线性系统包含形如 <img src="equations/inline-a7fc279384c0.svg" alt="t e^{(T_j/2)t}" align="middle" /> 的项，但指数的符号仍决定衰减或增长。</p>
<p><strong>重复特征值不等于非双曲。</strong> 只要其共同实部不为零，线性化仍然可以判断稳定性；真正需要转到 P8 的，是零实部方向。</p>
<h6>线性化究竟保证了什么？</h6>
<p>令 <img src="equations/inline-232569b971e3.svg" alt="\xi=(u,v)^{\mathsf T}" align="middle" />。原系统在平衡点附近有</p>
<p><img src="equations/math-eef99437deba.svg" alt="\dot\xi=J_j\xi+R(\xi),\qquad R(\xi)=O(\lVert\xi\rVert^2)."></p>
<p>当所有特征值实部为负时，足够小的非线性项不改变局部渐近稳定性；存在正实部特征值时，平衡点不稳定。对于本页的双曲情况，线性化由此给出 sink、source、saddle 的分类。</p>
<p>这不把“局部”变成“全局”。例如鞍点有趋向它的稳定方向，但任意小邻域也包含离开它的轨迹，因此它仍然不稳定。</p>
</details>
</td>
</tr></tbody>
</table>

### 7.4 · 用一个原参数算例核对分类

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，Table 7 的一组参数复算。</strong> 逐元素计算 Jacobian、特征值，再用原文三次式斜率独立验证行列式。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>将论文自己的计算落实到可复算数字</h4>
<p><strong>Haque (2011)，Table 7、式 (3.1)–(3.2)、§3.2。</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文</a>。本页独立在 Table 7 的范围内选取 <img src="equations/inline-514e56edc509.svg" alt="k=100,m=20" align="middle" />，其余参数采用表中数值：</p>
<p><img src="equations/math-4a87afa96338.svg" alt="(r,k,a,b,c,e,d,h,m)=(0.806,100,15,16,17,0.333,0.3,0.01,20)." /></p>
<p>这是本页对原文方程的复算；每一个数值结论由下列输入与计算产生。</p>
<h4>第一步：先求实际三次式并选可行根</h4>
<p><img src="equations/math-58499ef26d2d.svg" alt="\mathcal C(z)=2.93709888z^3+21.68857152z^2-348.00377418z-962.2873494." /></p>
<p>其三根约为 <img src="equations/inline-88478488204d.svg" alt="-14.129094,-2.506519,9.251261" align="middle" />，仅最后一个为正。由 <img src="equations/inline-944188384aa0.svg" alt="M(z)=2.16-0.15z" align="middle" />，合法范围为 <img src="equations/inline-40c7d9b6cc0e.svg" alt="0&lt;z&lt;14.4" align="middle" />。回代得</p>
<p><img src="equations/math-88513588303c.svg" alt="Y=9.251260741,\qquad X=83.868425094." /></p>
<h4>第二步：代入原文矩阵的每个元素</h4>
<p>先算 <img src="equations/inline-d9f7a42e68bb.svg" alt="Q_*=15X+16Y+17" align="middle" />，然后</p>
<p><img src="equations/math-bdb07b2dce2a.svg" alt="\begin{aligned}
J_{11}&amp;=-0.806X/100+300XY/Q_*^2\approx-0.5610365265,\\
J_{12}&amp;=-20X(15X+17)/Q_*^2\approx-1.0561106937,\\
J_{21}&amp;=6.66Y(16Y+17)/Q_*^2\approx0.0050208122,\\
J_{22}&amp;=-106.56XY/Q_*^2-0.01Y\approx-0.1333403538.
\end{aligned}" /></p>
<p>这里 <img src="equations/inline-71c883768049.svg" alt="300=am" align="middle" />、<img src="equations/inline-fd8b2ec426c5.svg" alt="6.66=em" align="middle" />、<img src="equations/inline-650790cbab29.svg" alt="106.56=ebm" align="middle" />，可逐项检查分子没有遗漏转化效率或干扰系数。</p>
<h4>第三步：完成迹、行列式、判别量与特征值</h4>
<p><img src="equations/math-3a54c364eb2a.svg" alt="T\approx-0.6943768803,\qquad D\approx0.0801113424," /></p>
<p><img src="equations/math-c1d330cd4203.svg" alt="T^2-4D\approx0.1617138825&gt;0," /></p>
<p><img src="equations/math-d9590fed29ae.svg" alt="\lambda_1\approx-0.5482567634,\qquad\lambda_2\approx-0.1461201169." /></p>
<p>两个不同负实特征值给出局部吸引结点。</p>
<h4>第四步：用三次式斜率独立交叉检查行列式</h4>
<p><img src="equations/math-eff7ac8ef5fb.svg" alt="\mathcal C&#x27;(Y)=3(2.93709888)Y^2+2(21.68857152)Y-348.00377418
\approx807.411581169." /></p>
<p>7.2 得到的前因子为</p>
<p><img src="equations/math-e5ef1e311c29.svg" alt="\frac{Y(d+hY)}{ke^2m(bY+c)}\approx0.0000992199570." /></p>
<p>相乘得 <img src="equations/inline-350f0484fd56.svg" alt="0.0801113424" align="middle" />，与直接矩阵行列式一致。这是一次独立代数路径的核对。</p>
<h4>第五步：解释充分条件与实际判断的关系</h4>
<p>论文的粗充分上界为 <img src="equations/inline-6ce9988bb7ab.svg" alt="m^{[g]}=rbc/(ak)\approx0.146154667" align="middle" />，本例 <img src="equations/inline-c3607eb55f4d.svg" alt="m=20" align="middle" /> 不满足它，但实际矩阵仍给出稳定结点。因此该条件失败不意味着不稳定；应使用实际 <img src="equations/inline-f894108826c6.svg" alt="T,D" align="middle" />。右列三个可行点的逐点计算也遵循同一原则。</p>

</details>
</td>
<td width="50%" valign="top">
<p>选 m=73/6，直接得到三个可行共存根，并逐个代入 T_j、D_j；中间是鞍点、低密度为排斥型、高密度为吸引型。 本页保留三根坐标、迹、行列式、特征值及作图源文件，显示外侧 D&gt;0 本身不能保证 Sink。</p>
<details><summary><strong>具体数学说明：7.4 本模型完整推导</strong></summary>
<p>采用 P6 的同一参数族，在两个折点之间取 <img src="equations/inline-35fd37936641.svg" alt="m=73/6" align="middle" />：</p>
<p><img src="equations/math-682c4eca17af.svg" alt="(r,k,\alpha,\beta,e,d) =\left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right), \qquad m=\frac{73}{6}."></p>
<p>于是</p>
<p><img src="equations/math-d3c7bbd8af37.svg" alt="s=\frac{16}{73},\qquad P(X)=X^3-\frac{14}{3}X^2+\frac{13}{2}X-\frac83,"></p>
<p><img src="equations/math-a220df09de00.svg" alt="Y=\frac{73}{6}X-\frac83, \qquad f'(X)=\frac{14}{3}-2X."></p>
<p>先求多项式的三个实根，再代入 <img src="equations/inline-18f5384d58bc.svg" alt="Y" align="middle" />、<img src="equations/inline-e632b7095b0b.svg" alt="T" align="middle" />、<img src="equations/inline-3f39d5c348e5.svg" alt="D" align="middle" />，最后计算特征值。以下数值为四舍五入结果；程序用未舍入的根进行计算。</p>
<table><tbody><tr><td>平衡点</td><td><img src="equations/inline-2a1409e6c836.svg" alt="X_j" align="middle" /></td><td><img src="equations/inline-27bd33e3fbb9.svg" alt="Y_j" align="middle" /></td><td><img src="equations/inline-d4eaf8258978.svg" alt="P&#x27;(X_j)" align="middle" /></td></tr><tr><td><img src="equations/inline-4b3bf73cd9ab.svg" alt="E^{(1)}" align="middle" /></td><td>0.745653</td><td>6.405440</td><td>1.208569</td></tr><tr><td><img src="equations/inline-1b3b4a74941d.svg" alt="E^{(2)}" align="middle" /></td><td>1.443494</td><td>14.895848</td><td>−0.721586</td></tr><tr><td><img src="equations/inline-39b02f4cbf12.svg" alt="E^{(3)}" align="middle" /></td><td>2.477520</td><td>27.476490</td><td>1.790795</td></tr></tbody></table>
<p>这里用 <img src="equations/inline-a21758b1f2df.svg" alt="E^{(j)}" align="middle" /> 按共存根的大小编号，与 P3 的边界平衡点名称区分。</p>
<table><tbody><tr><td>平衡点</td><td><img src="equations/inline-b48a351441ab.svg" alt="T_j" align="middle" /></td><td><img src="equations/inline-b1670fb43275.svg" alt="D_j" align="middle" /></td><td>分类</td></tr><tr><td><img src="equations/inline-4b3bf73cd9ab.svg" alt="E^{(1)}" align="middle" /></td><td>1.661658</td><td>0.853321</td><td>排斥焦点</td></tr><tr><td><img src="equations/inline-1b3b4a74941d.svg" alt="E^{(2)}" align="middle" /></td><td>1.720794</td><td>−0.612022</td><td>鞍点</td></tr><tr><td><img src="equations/inline-39b02f4cbf12.svg" alt="E^{(3)}" align="middle" /></td><td>−1.625983</td><td>1.632369</td><td>吸引焦点</td></tr></tbody></table>
<p>三个点的特征值分别为</p>
<p><img src="equations/math-8b7ea7a9911e.svg" alt="\begin{aligned} E^{(1)}:&amp;\quad 0.830829\pm0.403787\,i,\\ E^{(2)}:&amp;\quad 2.023283,\;-0.302489,\\ E^{(3)}:&amp;\quad -0.812991\pm0.985603\,i. \end{aligned}"></p>
<p>这个例子清楚地说明：最低和最高两个根的斜率都为正，但低密度点排斥、高密度点吸引；两者由迹的符号区分。这里也没有两个稳定平衡点，所以“存在三个平衡点”本身并不保证双稳态。</p>
<p><strong>复现图与数值。</strong> 本页提供两个同名复现脚本：<a href="figures/root-slopes.py">root-slopes.py</a>、<a href="figures/root-slopes-zh.py">root-slopes-zh.py</a>。任选一个即可独立运行。安装 Python 包 <code>numpy</code>、<code>matplotlib</code>，并安装中文字体（例如 Noto Sans CJK），运行：</p>
<pre><code>
python root-slopes.py
</code></pre>
<p>程序会输出上表的未舍入计算结果，并生成 <code>root-slopes.svg</code>、<code>root-slopes-zh.svg</code>。运行中文同名脚本也会生成同样的两幅图。图中曲线由上述多项式直接计算，短斜线由真实导数给出；程序同时核对直接矩阵行列式与根斜率公式一致。</p>
</details>
</td>
</tr></tbody>
</table>

### 7.5 · 明确判别范围

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，Lemma 3.2.3(i)–(iv)。</strong> 具体计算迹的参数范围、零实部谱、三阶展开入口与额外的 Dulac 散度。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原论文如何区分稳定区、临界点与全局结论？</h4>
<p><strong>Haque (2011)，§3.1.3、Lemma 3.2.3(i)–(iv)，式 (3.7)，印刷页 3–5。</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文</a>。以下沿用其实际矩阵，说明为什么有些结论可由一阶项完成，有些必须继续。</p>
<h4>第一步：用原文迹公式找一个自动为负的范围</h4>
<p><img src="equations/math-1920463a1d4e.svg" alt="T=-\frac{rX}k+\frac{mXY(a-eb)}{Q_*^2}-hY." /></p>
<p>若 <img src="equations/inline-0ed0ccd6a9db.svg" alt="a\le eb" align="middle" />，三项非正且第一、第三严格为负，因此 <img src="equations/inline-deb2aa357890.svg" alt="T&lt;0" align="middle" />。此时若另外 <img src="equations/inline-d45123816b8e.svg" alt="D&gt;0" align="middle" />，平衡点是 sink；<img src="equations/inline-7d857db4f9d6.svg" alt="D&lt;0" align="middle" /> 时仍然是 saddle。参数条件 <img src="equations/inline-0ed0ccd6a9db.svg" alt="a\le eb" align="middle" /> 只控制迹，不能跳过行列式。</p>
<p>当 <img src="equations/inline-f99f23b3531d.svg" alt="a&gt;eb" align="middle" />，正的中间项可能抵消两个负项。令 <img src="equations/inline-e30c674dbe7d.svg" alt="T=0" align="middle" />，逐项移项得到原文的候选 Hopf 参数关系：</p>
<p><img src="equations/math-49eac7c52d71.svg" alt="\frac{mXY(a-eb)}{Q_*^2}=\frac{rX}k+hY," /></p>
<p><img src="equations/math-f728cd7d6de5.svg" alt="m=\frac{(rX+hkY)Q_*^2}{kXY(a-eb)}." /></p>
<p>该式含平衡坐标 <img src="equations/inline-8e18362ff3f5.svg" alt="X,Y" align="middle" />，而它们也依赖参数；必须与两条平衡方程一起求解。</p>
<h4>第二步：直接解两类零实部谱</h4>
<p>当 <img src="equations/inline-e7e45e952d4a.svg" alt="D=0" align="middle" />，特征方程化为 <img src="equations/inline-331060adc69b.svg" alt="\lambda(\lambda-T)=0" align="middle" />，一个特征值为零。原文 Lemma 3.2.3(iii) 继续检查零特征向量投影和非线性二阶项，判定 fold。</p>
<p>当 <img src="equations/inline-2d2b7da63708.svg" alt="T=0,D&gt;0" align="middle" />，则</p>
<p><img src="equations/math-c3a29a274a64.svg" alt="\lambda^2+D=0\quad\Longrightarrow\quad\lambda_\pm=\pm i\sqrt D." /></p>
<p>指数包络既不增大也不减小。原文在 Lemma 3.2.3(iv) 中把平衡点移到原点，并在式 (3.7) 写出三阶展开：</p>
<p><img src="equations/math-13c95ca49689.svg" alt="\dot u=\sum_{1\le i+j\le3}a_{ij}u^iv^j+O(\|(u,v)\|^4),\qquad
\dot v=\sum_{1\le i+j\le3}b_{ij}u^iv^j+O(\|(u,v)\|^4)." /></p>
<p>其中 <img src="equations/inline-8d52415a9794.svg" alt="a_{ij}=(\partial_x^i\partial_y^jF_1)(E_*)/(i!j!)" align="middle" />，第二式同理。后续首 Lyapunov 系数使用这些实际二、三阶导数；参数穿越还需沿真实平衡分支核对。因此纯虚特征值是继续非线性分析的位置。</p>
<h4>第三步：原文怎样另外加入全局计算？</h4>
<p>Lemma 3.2.3(ii) 使用 Dulac 乘子 <img src="equations/inline-59db745fcec7.svg" alt="B_1=1/(xy)" align="middle" />。直接对原文方程求导：</p>
<p><img src="equations/math-bcd7f5c5dafc.svg" alt="B_1F_1=\frac r y(1-x/k)-\frac m Q,\qquad
B_1F_2=\frac{em}Q-\frac d x-\frac{hy}x," /></p>
<p><img src="equations/math-80483533a54e.svg" alt="\partial_x(B_1F_1)+\partial_y(B_1F_2)
=-\frac r{ky}+\frac{m(a-eb)}{Q^2}-\frac h x." /></p>
<p>在 <img src="equations/inline-0ed0ccd6a9db.svg" alt="a\le eb" align="middle" /> 下，该散度严格为负，排除正象限中的周期轨道。原文再结合持续生存和局部稳定来论证全局结论；这是额外的全局工作，并没有包含在单个 Jacobian 的特征值中。</p>
<p>右列同样区分：P7 计算指定平衡点的局部谱，P8 处理非双曲方向，后续页面再使用全局方法。各结论适用的对象由这些实际计算明确给出。</p>
<h4>原文例子：相同的零特征值为何可能给出三种结论？</h4>
<p><strong>Megretski，Lecture 8，Example 8.2，页 2</strong> 实际采用的标量方程是</p>
<p><img src="equations/math-bce6f37fed1a.svg" alt="\dot z=\alpha z+\beta z^3." /></p>
<p>这里 <img src="equations/inline-99839e6e8a30.svg" alt="\alpha,\beta" align="middle" /> 是讲义自己的系数，并非右列种群参数。在 <img src="equations/inline-25417ad19824.svg" alt="z=0" align="middle" />，Jacobian 为 <img src="equations/inline-7b2b10641b18.svg" alt="A=\alpha" align="middle" />。Theorem 8.1 给出 <img src="equations/inline-48be07cac675.svg" alt="\alpha&lt;0" align="middle" /> 时指数吸引、<img src="equations/inline-bfec8edd5df0.svg" alt="\alpha&gt;0" align="middle" /> 时不稳定。当 <img src="equations/inline-e473b453e391.svg" alt="\alpha=0" align="middle" />，讲义按 <img src="equations/inline-f3f3804480e8.svg" alt="\beta" align="middle" /> 符号区分结果；以下精确解补全计算：</p>
<p><img src="equations/math-a916e3732d92.svg" alt="\frac{d}{dt}(z^{-2})=-2\beta,\qquad
z(t)=\frac{z_0}{\sqrt{1-2\beta z_0^2t}}\quad(z_0\ne0)." /></p>
<p>若 <img src="equations/inline-50df9d7f10d7.svg" alt="\beta&lt;0" align="middle" />，<img src="equations/inline-26b2722f071a.svg" alt="|z(t)|" align="middle" /> 以 <img src="equations/inline-f14c0fef09af.svg" alt="t^{-1/2}" align="middle" /> 量级下降至零，因而渐近稳定，但不是指数衰减。若 <img src="equations/inline-60b4b332f2da.svg" alt="\beta&gt;0" align="middle" />，任意充分小的非零初值都会在有限时间内离开某个固定小邻域，故不稳定。若 <img src="equations/inline-9b7b364de4bf.svg" alt="\beta=0" align="middle" />，每个解恒定，因此稳定但不渐近吸引。三者的线性特征值完全一样，都是零。这是在讲义自身模型上的真实计算，直接对应右列为何把零实部情形交给 P8 的非线性分析。</p>

</details>
</td>
<td width="50%" valign="top">
<p>对本模型利用 f'(X) 和平衡条件给出 T 的充分负性范围；对 D&gt;0 的根再判定 Sink/Source。 P7 已证明中间 Saddle；P8 处理 D=0 与 T=0,D&gt;0；P12 才在额外条件下证明唯一共存点的全局收敛。</p>
<details><summary><strong>具体数学说明：7.5 本模型完整推导</strong></summary>
<h6>正行列式时，什么时候不用再算就知道迹为负？</h6>
<p>先限定 <img src="equations/inline-b61353984c90.svg" alt="D_j\gt 0" align="middle" />。迹为</p>
<p><img src="equations/math-2398b19d605c.svg" alt="T_j=X_jf'(X_j)-d\frac{X_j-s}{X_j}."></p>
<p>第二项严格为负。猎物人均增长率 <img src="equations/inline-252f10c83610.svg" alt="f" align="middle" /> 的峰值位置为</p>
<p><img src="equations/math-5dc680d328e1.svg" alt="x_p=\frac{k-1/\alpha}{2}."></p>
<p>若 <img src="equations/inline-2829e8b28acd.svg" alt="X_j\ge x_p" align="middle" />，则 <img src="equations/inline-c38063cb144a.svg" alt="f&#x27;(X_j)\le0" align="middle" />，所以 <img src="equations/inline-733ad5a6a65c.svg" alt="T_j\lt 0" align="middle" />，该点必为双曲 sink。若 <img src="equations/inline-855f1c250cfc.svg" alt="s\lt X_j\lt x_p" align="middle" />，则正的猎物反馈与负的捕食者对角项竞争：</p>
<p><img src="equations/math-adfd1c5716a7.svg" alt="\begin{aligned} T_j&lt;0 &amp;\iff d&gt;\frac{X_j^2f'(X_j)}{X_j-s},\\ T_j&gt;0 &amp;\iff d&lt;\frac{X_j^2f'(X_j)}{X_j-s}. \end{aligned}"></p>
<p>等号对应零迹。这是<strong>固定参数、指定平衡点的逐点判断</strong>。改变死亡率 <img src="equations/inline-18ac3e7343f0.svg" alt="d" align="middle" /> 时，<img src="equations/inline-2a1409e6c836.svg" alt="X_j" align="middle" /> 和 <img src="equations/inline-043a718774c5.svg" alt="s" align="middle" /> 通常也跟着改变，不能把右端误认为一个与 <img src="equations/inline-18ac3e7343f0.svg" alt="d" align="middle" /> 无关的阈值。</p>
<h6>哪些情况交给 P8？</h6>
<p><strong>重根对应零行列式。</strong> 若 <img src="equations/inline-b19de9f54435.svg" alt="P&#x27;(z)=0" align="middle" />，则</p>
<p><img src="equations/math-3751ebc64b9b.svg" alt="D=0,\qquad \lambda_1=0,\quad\lambda_2=T."></p>
<p>零特征值方向的一阶项没有给出吸引或排斥。若 <img src="equations/inline-19730db3e4cb.svg" alt="T\gt 0" align="middle" />，正特征值已经足以证明不稳定，但临界方向的具体行为仍需要非线性项；若 <img src="equations/inline-c9a3345d0b97.svg" alt="T\le0" align="middle" />，也不能仅凭这两个特征值完成稳定性分类。</p>
<p><strong>正行列式和零迹对应纯虚特征值。</strong> 若 <img src="equations/inline-7b353b9931a9.svg" alt="D\gt 0,T=0" align="middle" />，则</p>
<p><img src="equations/math-c6b3c7c5aa6f.svg" alt="\lambda_{1,2}=\pm i\sqrt D."></p>
<p>线性系统表现为临界振荡，原非线性系统却可能吸引或排斥附近轨迹。P8 会分析振幅方程的首个非零非线性系数。单独出现纯虚特征值，也不等于已经证明 Hopf 分岔；参数穿越条件属于后续分岔分析。</p>
<h6>QA 中值得说清楚的四句话</h6>
<p>• <strong>平衡点的存在与稳定性是两个问题。</strong> P5 求根，P7 检查根附近的扰动。</p>
<p>• <strong>三次多项式的正斜率只保证正行列式。</strong> 它不能代替迹的判断。</p>
<p>• <strong>Sink 是局部吸引，Permanence 是长期远离灭绝边界。</strong> 持续生存不要求收敛到某一个平衡点。</p>
<p>• <strong>重复的非零实特征值仍可能是双曲点。</strong> 非双曲看的是实部是否为零，不是两个特征值是否相等。</p>
<h5>来源与前后页的连接</h5>
<p>本页对应 <img src="equations/inline-196472ec36af.svg" alt="MATH3082_Group_Presentation_v4.pdf" align="middle" /> 的 Slide 07，以及 <a href="../references/report-v9/Report_Group2_v9.pdf">Report_Group2_v9.pdf</a> 的 <strong>Theorem 3.3(i)</strong>、式 <strong>(3.13)</strong>（迹、行列式与特征值）、<strong>(3.26)</strong>（共存 Jacobian）和 <strong>(3.27)</strong>（原参数中的迹）。这里的编号按 v9 核对；旧报告版本的编号可能不同。图采用报告 §4.2.1 的参数族，并在本页附上独立复现代码。</p>
<p><a href="../Detailed%20Explanation%20for%20Slide%2006/README.md">P6：平衡点怎样通过折叠产生或消失</a> · <a href="../Detailed%20Explanation%20for%20Slide%2008/README.md">P8：零实部方向需要怎样的非线性分析</a> · <a href="../README.md">返回目录</a></p>
<p><strong>公式源码：</strong> <a href="equations/source.json">完整 LaTeX</a> · <a href="../scripts/render_equations.mjs">SVG 生成脚本</a>。展开笔记中的大公式使用矢量图显示。</p>
<p><strong>报告源码：</strong> <a href="../references/report-v9/Report_Group2_v9.tex">Report_Group2_v9.tex</a> · <a href="../references/README.md">材料来源与复算说明</a></p>
</details>
</td>
</tr></tbody>
</table>



---

[返回目录](../README.md) · [报告原文与源码](../references/report-v9/README.md) · [公式 LaTeX](equations/source.json) · [两列内容源码](literature.json) · [原文代数与数值核验](../Detailed%20Explanation%20for%20Slide%2003/verify_source_boundary.py)
