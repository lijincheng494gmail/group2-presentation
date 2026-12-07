[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 10](../Detailed%20Explanation%20for%20Slide%2010/README_EN.md) · [Next: Slide 12](../Detailed%20Explanation%20for%20Slide%2012/README_EN.md)

# Slide 11 — Where the Fold and Hopf Curves Meet

> A Fold and a Hopf Curve Meet at a Bogdanov–Takens Point

## 01 — Mathematical Questions

- An equilibrium can participate in a collision and also lose stability. How are those changes related in a parameter plane?
- Why are two zero eigenvalues insufficient by themselves to establish a Bogdanov–Takens (BT) bifurcation?
- As m increases along k = 0.98, which equilibria change and which one persists?

**Distinguish the curves first.** A fold curve records parameters at which two equilibria collide. A Hopf curve records parameters at which a simple equilibrium's eigenvalues cross the imaginary axis with nonzero frequency. A BT point is a particular double-zero degeneracy; once its nondegeneracy conditions are checked, it organizes these nearby bifurcations.

## 02 — Main Results

Fix the original parameters

![Mathematical formula](equations/math-1de0ef1e577f.svg)

and vary carrying capacity k and consumption m independently. The BT parameter pair and its population coordinates are

![Mathematical formula](equations/math-40bb7aa5848c.svg)

![BT parameter plane, its two curves and their common tangent](figures/bt-curves.svg)

**Reading the figure:** both axes are parameters. The vertical dashed line k = 0.98 holds capacity fixed; moving upwards increases m. The right panel enlarges the common tangent at BT. Interior points of the Hopf curve have D > 0; its BT endpoint has D = 0 and is not itself a nonzero-frequency Hopf point.

| Position along k = 0.98 | Low-density equilibrium | Middle equilibrium | High-density equilibrium |
| --- | --- | --- | --- |
| A: m = 3.385, before the fold | Absent | Absent | Sink |
| B: m = 3.389, between fold and Hopf | Newly created sink | Newly created saddle | Remains a sink |
| C: m = 3.399, after Hopf | Becomes a source | Remains a saddle | Remains a sink |

The calculations are in the [sample data](figures/bt-samples.json). **The two transitions change the low-density structure while the high-density attractor persists.** The BT equilibrium itself is an unstable double equilibrium.

## 03 — Literature & Mathematical Analysis

The left column develops the equations, transformations, substitutions and condition checks in the cited source. The right column retains the complete corresponding calculations for our original model. Both derivations can be expanded independently.

### 11.1 Locate the double-zero eigenvalue

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=336">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), §8.4.1, Step 0, equations (8.28)–(8.37), pp.314–316. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=336">Source PDF, page 336</a>. Follow the author's construction of Jordan coordinates at a double-zero equilibrium.</p>
<h4>1. State the system and separate the linear conditions</h4>
<p>The source starts from <img src="equations/inline-ae4afe4256be.svg" alt="\dot x=f(x,\alpha)" align="middle" /> with <img src="equations/inline-dd1585bbbc12.svg" alt="x,\alpha\in\mathbb R^2" align="middle" />. At the critical equilibrium,</p>
<p><img src="equations/math-1cc3af409783.svg" alt="\dot x=A_0x+F(x),\qquad F(x)=O(\|x\|^2)." /></p>
<p>The double-zero spectrum gives <img src="equations/inline-919b620ebe2b.svg" alt="\det A_0=\operatorname{tr}A_0=0" align="middle" />. Cayley–Hamilton then gives <img src="equations/inline-5747b8a9468e.svg" alt="A_0^2=0" align="middle" />. Condition (BT.0) additionally requires <img src="equations/inline-eb567118bcf6.svg" alt="A_0\ne0" align="middle" />. Hence <img src="equations/inline-993220b6cfa7.svg" alt="A_0" align="middle" /> is a rank-one nilpotent matrix with one eigenvector and one generalised eigenvector.</p>
<h4>2. Calculate a Jordan chain and its dual</h4>
<p>Equations (8.30)–(8.33) choose</p>
<p><img src="equations/math-3b80b75594cf.svg" alt="A_0v_0=0,\quad A_0v_1=v_0,\qquad A_0^Tw_1=0,\quad A_0^Tw_0=w_1," /></p>
<p>with normalisation</p>
<p><img src="equations/math-b4ec3afebdad.svg" alt="w_0^Tv_0=w_1^Tv_1=1,\qquad w_0^Tv_1=w_1^Tv_0=0." /></p>
<p>These vectors form the basis matrix <img src="equations/inline-6e405ad5f602.svg" alt="S=(v_0,v_1)" align="middle" /> and the rows of its inverse. Thus <img src="equations/inline-215eb26de46c.svg" alt="x=y_1v_0+y_2v_1" align="middle" /> and <img src="equations/inline-9965b9c40ef9.svg" alt="y_1=w_0^Tx,y_2=w_1^Tx" align="middle" />.</p>
<h4>3. Substitute to obtain the source linear normal form</h4>
<p><img src="equations/math-0c9fbb89229e.svg" alt="\begin{aligned}\dot y_1&amp;=w_0^TA_0(y_1v_0+y_2v_1)+w_0^TF(x)=y_2+w_0^TF(x),\\\dot y_2&amp;=w_1^TA_0(y_1v_0+y_2v_1)+w_1^TF(x)=w_1^TF(x).\end{aligned}" /></p>
<p>Consequently equation (8.35) is</p>
<p><img src="equations/math-0456b59eb618.svg" alt="\dot y=\begin{pmatrix}0&amp;1\\0&amp;0\end{pmatrix}y+\begin{pmatrix}w_0^TF(y_1v_0+y_2v_1)\\w_1^TF(y_1v_0+y_2v_1)\end{pmatrix}." /></p>
<p>The remaining linear term <img src="equations/inline-cf2c46141bff.svg" alt="\dot y_1=y_2" align="middle" /> still matters even though both eigenvalues vanish.</p>
<h4>4. Why regular BT requires further calculations</h4>
<p>The next source steps test two quadratic coefficients and the rank of the parameter map. For example, <img src="equations/inline-ac98ba425dff.svg" alt="\dot y_1=y_2,\dot y_2=y_1^2-y_1y_2" align="middle" /> has the required quadratic terms. Replacing its second equation by <img src="equations/inline-b598131bfe7e.svg" alt="-y_1^3" align="middle" /> leaves the same linear matrix but removes the quadratic term. It is therefore a different degeneracy.</p>
<p>The right column constructs the same nonzero nilpotent block using <img src="equations/inline-3072ed49e7e8.svg" alt="(u,v)=(x-z,F)" align="middle" /> and then calculates the coefficients of our actual vector field.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model step</strong>
<p>At (k,m)=(1,17/5), our equilibrium cubic has a double root X=1/5, and the Jacobian satisfies T=D=0, J≠0, J²=0.</p>
<strong>2. Model step</strong>
<p>The same cubic also has a simple root X=1/2, producing a separate high-density attracting equilibrium outside the low-density BT degeneracy.</p>
<details><summary><strong>Mathematical Details: 11.1 complete derivation</strong></summary>
<p>The prey per-capita growth rate and equilibrium polynomial for this family are</p>
<p><img src="equations/math-f941a3e5418b.svg" alt="Mathematical formula"></p>
<p><img src="equations/math-6088b3e4101f.svg" alt="Mathematical formula"></p>
<p>At <img src="equations/inline-d920b5c11645.svg" alt="k=1,m=17/5" align="middle" />, exact factorisation gives</p>
<p><img src="equations/math-21d6c057c534.svg" alt="Mathematical formula"></p>
<p>The predator nullcline</p>
<p><img src="equations/math-3e5bb824a2d8.svg" alt="Mathematical formula"></p>
<p>then gives</p>
<p><img src="equations/math-9023ef621161.svg" alt="Mathematical formula"></p>
<p>Both lie strictly in the positive quadrant. At a double root, P8 gives</p>
<p><img src="equations/math-f158abcfa8b8.svg" alt="Mathematical formula"></p>
<p>Here <img src="equations/inline-19e9090c427c.svg" alt="s=1/17" align="middle" /> and hence <img src="equations/inline-f889aa10a1c1.svg" alt="s+\beta/e=1/5" align="middle" />, making the trace zero at the lower double root. Substitution into the original Jacobian gives</p>
<p><img src="equations/math-006bbbfa7fc6.svg" alt="Mathematical formula"></p>
<p>Both eigenvalues vanish, but the matrix itself is not zero: it has a length-two Jordan chain at eigenvalue zero. The P9 condition <img src="equations/inline-151c70693249.svg" alt="\pm i\omega,\omega&gt;0" align="middle" /> does not apply here.</p>
<p>More generally, for a candidate state (z,w), the double-root and zero-trace equations give</p>
<p><img src="equations/math-625fe715d9f9.svg" alt="Mathematical formula"></p>
<p>These equations locate candidates. The next two nondegeneracy tests are needed to establish a regular BT point.</p>
</details>
</td>
</tr></tbody>
</table>

### 11.2 Are the essential quadratic terms nonzero?

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=337">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), §8.4.1, equations (8.37)–(8.39) and (8.43)–(8.48), pp.316–320. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=337">Source PDF, page 337</a>. The source coefficient names here differ from the already transformed <img src="equations/inline-90347946a8f0.svg" alt="a_{20},b_{11}" align="middle" /> on the right.</p>
<h4>1. Write the full quadratic source expansion</h4>
<p>At fixed critical parameters, equation (8.37) in Jordan coordinates is</p>
<p><img src="equations/math-b9fee87a1414.svg" alt="\begin{aligned}\dot y_1&amp;=y_2+\tfrac12a_{20}y_1^2+a_{11}y_1y_2+\tfrac12a_{02}y_2^2+O(\|y\|^3),\\\dot y_2&amp;=\tfrac12b_{20}y_1^2+b_{11}y_1y_2+\tfrac12b_{02}y_2^2+O(\|y\|^3).\end{aligned}" /></p>
<p>For example, <img src="equations/inline-dd395738ec9b.svg" alt="a_{20}=w_0^TD^2f(0)[v_0,v_0]" align="middle" />, <img src="equations/inline-887fea1bfd3a.svg" alt="b_{20}=w_1^TD^2f(0)[v_0,v_0]" align="middle" />, and <img src="equations/inline-4f9a03ce6bf9.svg" alt="b_{11}=w_1^TD^2f(0)[v_0,v_1]" align="middle" />. These are projected second derivatives of the actual vector field.</p>
<h4>2. Use the first state and its derivative as coordinates</h4>
<p>Step 1 sets <img src="equations/inline-80a10d288dd9.svg" alt="u_1=y_1" align="middle" /> and <img src="equations/inline-ed1cf2c6bdbf.svg" alt="u_2=\dot y_1" align="middle" />, so <img src="equations/inline-e4c28d1fbfaa.svg" alt="\dot u_1=u_2" align="middle" /> exactly. The coordinate map has the identity Jacobian at zero and is locally invertible. Differentiate its second component:</p>
<p><img src="equations/math-d71a2b43b06d.svg" alt="\dot u_2=\frac{\partial\dot y_1}{\partial y_1}\dot y_1+\frac{\partial\dot y_1}{\partial y_2}\dot y_2." /></p>
<p>At quadratic order the first product contributes <img src="equations/inline-9a84cc564f3f.svg" alt="a_{20}y_1y_2+a_{11}y_2^2" align="middle" />. The second contributes <img src="equations/inline-7efa4e3a7421.svg" alt="\tfrac12b_{20}y_1^2+b_{11}y_1y_2+\tfrac12b_{02}y_2^2" align="middle" />. Since <img src="equations/inline-0c468fdf1f37.svg" alt="y_1=u_1" align="middle" /> and <img src="equations/inline-5afb5023c940.svg" alt="y_2=u_2+O(\|u\|^2)" align="middle" />,</p>
<p><img src="equations/math-fbbe43291c24.svg" alt="\dot u_2=\tfrac12b_{20}u_1^2+(a_{20}+b_{11})u_1u_2+\tfrac12(b_{02}+2a_{11})u_2^2+O(\|u\|^3)." /></p>
<p>These are the source identities (8.39): <img src="equations/inline-323c4cadc9bd.svg" alt="g_{20}=b_{20}" align="middle" />, <img src="equations/inline-8ab74ad0ef60.svg" alt="g_{11}=a_{20}+b_{11}" align="middle" />, and <img src="equations/inline-4464ad3d76fa.svg" alt="g_{02}=b_{02}+2a_{11}" align="middle" />.</p>
<h4>3. Eliminate the squared-velocity term</h4>
<p>After a parameter-dependent shift, the source calls the coefficients <img src="equations/inline-337d24221003.svg" alt="h_{20},h_{11},h_{02}" align="middle" />. Step 3 uses the positive local time factor <img src="equations/inline-ca3eba72c5e6.svg" alt="dt=(1+\theta v_1)d\tau" align="middle" /> and the coordinates <img src="equations/inline-ed49eda225c5.svg" alt="\xi_1=v_1,\xi_2=(1+\theta v_1)v_2" align="middle" />. At critical parameters,</p>
<p><img src="equations/math-3fb4c0320ff3.svg" alt="\xi&#x27;_1=\xi_2,\qquad\xi&#x27;_2=\tfrac12h_{20}\xi_1^2+h_{11}\xi_1\xi_2+\tfrac12(h_{02}+2\theta)\xi_2^2+O(\|\xi\|^3)." /></p>
<p>Choosing <img src="equations/inline-bee1dec9b364.svg" alt="\theta=-h_{02}/2" align="middle" /> removes the squared-velocity term. The two essential coefficients are</p>
<p><img src="equations/math-9fee02faf6c4.svg" alt="A_{\rm NF}=\tfrac12b_{20},\qquad B_{\rm NF}=a_{20}+b_{11}." /></p>
<h4>4. State the actual nondegeneracy tests</h4>
<p>Conditions (BT.1) and (BT.2) require <img src="equations/inline-76ace0598784.svg" alt="B_{\rm NF}\ne0" align="middle" /> and <img src="equations/inline-5ced28943412.svg" alt="A_{\rm NF}\ne0" align="middle" />. Further nonzero invertible scalings give Theorem 8.4's form</p>
<p><img src="equations/math-169d8779cac3.svg" alt="\eta&#x27;_1=\eta_2,\qquad\eta&#x27;_2=\beta_1+\beta_2\eta_1+\eta_1^2+s\eta_1\eta_2+O(\|\eta\|^3),\qquad s=\operatorname{sign}(A_{\rm NF}B_{\rm NF})." /></p>
<p>Our right column uses the original <img src="equations/inline-f67ab10ad4e4.svg" alt="F" align="middle" /> as velocity coordinate and obtains <img src="equations/inline-d5cc39ec2a82.svg" alt="a_{20}=3,b_{11}=-13/12" align="middle" />. They correspond to the final <img src="equations/inline-6cdf789832f3.svg" alt="A_{\rm NF},B_{\rm NF}" align="middle" /> here, not to the untransformed source coefficients with similar names.</p>
<p><strong>Supplementary outgoing-sector calculation for the source BT normal form.</strong> At the critical parameters, the <img src="equations/inline-23d6f9b37783.svg" alt="s=-1" align="middle" /> source equation is <img src="equations/inline-b4b39c915f2b.svg" alt="\dot u=v" align="middle" />, <img src="equations/inline-f27a1dac1c2c.svg" alt="\dot v=u^2-uv" align="middle" />. On <img src="equations/inline-ebdac088b440.svg" alt="v=cu^{3/2}" align="middle" /> with <img src="equations/inline-db7dd4e33fa2.svg" alt="u&gt;0" align="middle" />,</p>
<p><img src="equations/math-8fa4a27d4ed8.svg" alt="\frac d{dt}(v-cu^{3/2})=\left(1-\frac32c^2\right)u^2-cu^{5/2}." /></p>
<p>Choose <img src="equations/inline-af18562042eb.svg" alt="c_-=1/2,c_+=1" align="middle" />. For sufficiently small <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" />, the field points above the lower curve and below the upper curve. Within the resulting outgoing sector, <img src="equations/inline-7ef2d154c1cd.svg" alt="\dot u\ge u^{3/2}/2&gt;0" align="middle" />, so arbitrarily close initial states leave a fixed neighbourhood. Cubic remainders remain of smaller order on this sector. This supplies the source-normal-form counterpart of the double-root argument on the right; the original-time calculation on the right gives its own sector coefficients.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model step</strong>
<p>In original time and local velocity coordinates u=x−z, v=F(x,y), we compute quadratic coefficients a₂₀=3 and b₁₁=−13/12 under the report's convention.</p>
<strong>2. Model step</strong>
<p>Our relevant nondegeneracy product is −13/4≠0; the coefficients come from the Taylor expansion of original F,G retained in the right-hand derivation.</p>
<details><summary><strong>Mathematical Details: 11.2 complete derivation</strong></summary>
<p>Write <img src="equations/inline-2a2a372c27f5.svg" alt="F=g(x;k)-mxy/(\beta+y)" align="middle" /> and <img src="equations/inline-8dc7faab6282.svg" alt="G=y(mx/(\beta+y)-d)" align="middle" />. Here e = 1. Since <img src="equations/inline-22817e9ef57c.svg" alt="F_y(E_B)=-5/12\ne0" align="middle" />, the pair</p>
<p><img src="equations/math-270af48d595c.svg" alt="Mathematical formula"></p>
<p>is a valid local coordinate system. It uses position and velocity; time is unchanged. Invert the relation for y:</p>
<p><img src="equations/math-1590100c5494.svg" alt="Mathematical formula"></p>
<p>The chain rule <img src="equations/inline-ada5ca9d4705.svg" alt="\dot v=F_xF+F_yG" align="middle" /> gives the exact formula</p>
<p><img src="equations/math-fc3c1b83b80c.svg" alt="Mathematical formula"></p>
<p>Differentiate at <img src="equations/inline-c45c9db3914a.svg" alt="x=z=1/5,v=0,k=1,m=17/5" align="middle" />:</p>
<p><img src="equations/math-fd1d7bcc6f9f.svg" alt="Mathematical formula"></p>
<p>At criticality the local field is therefore</p>
<p><img src="equations/math-598a672d4b77.svg" alt="Mathematical formula"></p>
<p>The near-identity coordinate change</p>
<p><img src="equations/math-ab3ece1e1434.svg" alt="Mathematical formula"></p>
<p>removes the quadratic <img src="equations/inline-759397de5506.svg" alt="V^2" align="middle" /> term and retains <img src="equations/inline-dd31a8fe1855.svg" alt="\dot U=V" align="middle" />. The two essential quadratic coefficients remain 3 and <code>-13/12</code>. Thus <img src="equations/inline-a1d1b2fc0cdc.svg" alt="a_{20}b_{11}\ne0" align="middle" /> holds. No original parameter is reset to one, and neither time nor these coefficients is normalized.</p>
<p><strong>Why is the critical equilibrium itself unstable?</strong> For positive u, consider the region between <img src="equations/inline-b13168c5ad84.svg" alt="v=u^{3/2}" align="middle" /> and <img src="equations/inline-29ce30606f3c.svg" alt="v=2u^{3/2}" align="middle" />. On a boundary <img src="equations/inline-ebdac088b440.svg" alt="v=cu^{3/2}" align="middle" />,</p>
<p><img src="equations/math-9ff65a001da5.svg" alt="Mathematical formula"></p>
<p>The leading sign is positive at the lower boundary c = 1 and negative at the upper boundary c = 2. Sufficiently close to the origin these boundaries trap an outgoing region, where <img src="equations/inline-95051f12ca4a.svg" alt="\dot u=v\ge u^{3/2}&gt;0" align="middle" />. Trajectories in it eventually leave a fixed small neighbourhood. Such trajectories can start arbitrarily close to the origin, establishing instability.</p>
</details>
</td>
</tr></tbody>
</table>

### 11.3 Do k and m supply two independent unfolding directions?

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=338">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), §8.4.1, Steps 2–4, equations (8.40)–(8.47), Lemma 8.6 and Theorem 8.4, pp.317–321. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=338">Source PDF, page 338</a>. These are the actual parameter transformations used in the source.</p>
<h4>1. Keep the parameter-dependent terms</h4>
<p>With <img src="equations/inline-e4c28d1fbfaa.svg" alt="\dot u_1=u_2" align="middle" />, the second source equation is</p>
<p><img src="equations/math-4f7a564dedf7.svg" alt="\dot u_2=g_{00}(\alpha)+g_{10}(\alpha)u_1+g_{01}(\alpha)u_2+\tfrac12g_{20}u_1^2+g_{11}u_1u_2+\tfrac12g_{02}u_2^2+\cdots." /></p>
<p>At the critical point <img src="equations/inline-6b5472122771.svg" alt="g_{00}=g_{10}=g_{01}=0" align="middle" />, while <img src="equations/inline-0870455dee64.svg" alt="g_{20}(0)g_{11}(0)\ne0" align="middle" />.</p>
<h4>2. Calculate the shift that removes the linear velocity term</h4>
<p>Put <img src="equations/inline-fe284366f970.svg" alt="u_1=v_1+\delta(\alpha),u_2=v_2" align="middle" />. The coefficient of <img src="equations/inline-8c90cb56cd9a.svg" alt="v_2" align="middle" /> is <img src="equations/inline-05da1620eb95.svg" alt="g_{01}+g_{11}\delta+O(\delta^2)" align="middle" />, giving</p>
<p><img src="equations/math-ea37b7844c5d.svg" alt="\delta(\alpha)=-\frac{g_{01}(\alpha)}{g_{11}(0)}+O(\|\alpha\|^2)." /></p>
<p>Equation (8.42) then gives</p>
<p><img src="equations/math-837e2fb129b4.svg" alt="h_{00}=g_{00}+O(\|\alpha\|^2),\qquad h_{10}=g_{10}-\frac{g_{20}(0)}{g_{11}(0)}g_{01}+O(\|\alpha\|^2)." /></p>
<p>Thus the parameter coordinates cannot be chosen by simply taking any two original coefficients: the shift mixes the linear velocity coefficient into the displacement coefficient.</p>
<h4>3. Derive the time-factor correction using the author's erratum</h4>
<p>The coefficients in equations (8.44) and (8.46), printed page 319 of the second edition, are corrected in the <a href="https://webspace.science.uu.nl/~kouzn101/BOOK_ERR2.pdf#page=17">author's official erratum, PDF page 17</a>. Keep every chain-rule term to obtain that corrected result.</p>
<p>Write the shifted second equation as <img src="equations/inline-5bed11a1efe0.svg" alt="\dot v_2=H(v_1,v_2)" align="middle" />. Apply the source time change <img src="equations/inline-ca3eba72c5e6.svg" alt="dt=(1+\theta v_1)d\tau" align="middle" /> and coordinates <img src="equations/inline-bc31887b79f1.svg" alt="\xi_1=v_1" align="middle" />, <img src="equations/inline-fbfe381c410b.svg" alt="\xi_2=(1+\theta v_1)v_2" align="middle" />. Then</p>
<p><img src="equations/math-c41059a72577.svg" alt="\begin{aligned}\frac{d\xi_2}{d\tau}&amp;=\theta\frac{dv_1}{d\tau}v_2+(1+\theta v_1)\frac{dv_2}{d\tau}\\&amp;=\theta(1+\theta v_1)v_2^2+(1+\theta v_1)^2H(v_1,v_2).\end{aligned}" /></p>
<p>Substitute <img src="equations/inline-b65cea7ea735.svg" alt="v_2=\xi_2/(1+\theta\xi_1)" align="middle" /> and collect all terms through degree two:</p>
<p><img src="equations/math-bde99e242daa.svg" alt="\begin{aligned}\frac{d\xi_2}{d\tau}={}&amp;h_{00}+(h_{10}+2\theta h_{00})\xi_1\\&amp;+\left(\tfrac12h_{20}+2\theta h_{10}+\theta^2h_{00}\right)\xi_1^2\\&amp;+h_{11}\xi_1\xi_2+\left(\tfrac12h_{02}+\theta\right)\xi_2^2+O(\|\xi\|^3).\end{aligned}" /></p>
<p>Set <img src="equations/inline-bee1dec9b364.svg" alt="\theta=-h_{02}/2" align="middle" />. The corrected equation (8.46) is</p>
<p><img src="equations/math-1e6304d55f18.svg" alt="\mu_1=h_{00},\qquad\mu_2=h_{10}-h_{00}h_{02}." /></p>
<p>The uncorrected printing included an extra factor <img src="equations/inline-d939926f0544.svg" alt="1/2" align="middle" /> in the final term. The squared factor in the chain rule explains why the linear correction is <img src="equations/inline-5e28ed6f9610.svg" alt="2\theta h_{00}" align="middle" />. The corresponding quadratic coefficients are</p>
<p><img src="equations/math-a2fafbb11a6b.svg" alt="A=\tfrac12h_{20}-h_{10}h_{02}+\tfrac14h_{00}h_{02}^2,\qquad B=h_{11}." /></p>
<p>Differentiating with respect to the two parameters at the critical point gives</p>
<p><img src="equations/math-59f395ace489.svg" alt="\begin{aligned}D_\alpha\mu_1&amp;=D_\alpha g_{00},\\D_\alpha\mu_2&amp;=D_\alpha g_{10}-\frac{g_{20}(0)}{g_{11}(0)}D_\alpha g_{01}-g_{02}(0)D_\alpha g_{00}.\end{aligned}" /></p>
<p>The <img src="equations/inline-565a97af54e3.svg" alt="2\times2" align="middle" /> matrix with these rows must have nonzero determinant. Later nonzero smooth scalings of the quadratic coefficients preserve its rank.</p>
<h4>4. Check the equivalent original-coordinate test</h4>
<p>Lemma 8.6 gives the equivalent regularity condition for</p>
<p><img src="equations/math-98c78b43f7a8.svg" alt="\Psi(x_1,x_2,\alpha_1,\alpha_2)=\bigl(f_1,f_2,\operatorname{tr}D_xf,\det D_xf\bigr)." /></p>
<p>For the source normal form <img src="equations/inline-f4645090234b.svg" alt="f=(y,\beta_1+\beta_2x+x^2+sxy)" align="middle" />,</p>
<p><img src="equations/math-72f39a802ae2.svg" alt="T=sx,\qquad D=-\beta_2-2x-sy." /></p>
<p>At zero, with columns <img src="equations/inline-e0004d516ba7.svg" alt="(x,y,\beta_1,\beta_2)" align="middle" />,</p>
<p><img src="equations/math-62c79601cd7e.svg" alt="D\Psi=\begin{pmatrix}0&amp;1&amp;0&amp;0\\0&amp;0&amp;1&amp;0\\s&amp;0&amp;0&amp;0\\-2&amp;-s&amp;0&amp;-1\end{pmatrix},\qquad\det D\Psi=-s\ne0." /></p>
<p>This matrix explicitly applies the source equivalent test. The right column performs its own unfolding calculation for the original parameters <img src="equations/inline-e4fd2042199a.svg" alt="(k,m)" align="middle" />; regularity of the source normal form does not replace that verification.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model step</strong>
<p>Using physical parameters (k,m), we differentiate the relevant constant and linear terms to obtain the unfolding matrix with determinant 271/1224≠0.</p>
<strong>2. Model step</strong>
<p>All three checks use the same original system, classifying (k,m)=(1,3.4) as a regular BT point rather than merely a visible curve intersection.</p>
<details><summary><strong>Mathematical Details: 11.3 complete derivation</strong></summary>
<p>Using the exact H at fixed reference position z = 1/5, define</p>
<p><img src="equations/math-c9da021064fe.svg" alt="Mathematical formula"></p>
<p>After removing the quadratic <img src="equations/inline-759397de5506.svg" alt="V^2" align="middle" /> term and translating U to remove the linear displacement term, the first-order parts of the unfolding parameters are</p>
<p><img src="equations/math-89cf9d4e3601.svg" alt="Mathematical formula"></p>
<p>The μ parameters are local combinations of original parameter displacements, not nondimensional variables. For this first-order parameter derivative, <img src="equations/inline-eafeb95bc184.svg" alt="a_{20},b_{11},c_{02}" align="middle" /> are evaluated at criticality. At (k,m) = (1,17/5),</p>
<p><img src="equations/math-503f6d76e4c8.svg" alt="Mathematical formula"></p>
<p>Thus these physical parameters independently control the local unfolding. An additional algebraic cross-check directly in original coordinates gives</p>
<p><img src="equations/math-9711c20f527c.svg" alt="Mathematical formula"></p>
<p>This second determinant supports regularity of the critical equations; it does not replace the quadratic coefficient test. The complete chain is <strong>nonzero nilpotent linear part → two nonzero essential quadratic coefficients → full-rank two-parameter unfolding</strong>. Together these hypotheses permit the regular BT theorem.</p>
<p>That theorem describes nearby fold, Hopf and saddle-homoclinic curves meeting BT in their closures. The current figure plots the first two. It does not locate a particular distant homoclinic connection or count all global periodic orbits.</p>
<p><a href="verify_bt.py">verify_bt.py</a> constructs H from the original F and G and uses exact rational arithmetic to check the quadratic coefficients, unfolding matrix and both determinants.</p>
</details>
</td>
</tr></tbody>
</table>

### 11.4 Why are the curves tangent, and why does fold precede Hopf?

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=342">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), §8.4.2, equations (8.50)–(8.54), Figure 8.8, pp.321–324. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=342">Source PDF, page 342</a>. These are the fold, Hopf and homoclinic boundaries actually calculated in the source.</p>
<h4>1. Solve the source normal form for equilibria</h4>
<p>Use its <img src="equations/inline-23d6f9b37783.svg" alt="s=-1" align="middle" /> truncation:</p>
<p><img src="equations/math-2a64102517bf.svg" alt="\dot u=v,\qquad\dot v=\beta_1+\beta_2u+u^2-uv." /></p>
<p>Equilibria have <img src="equations/inline-6b8a9dc1308e.svg" alt="v=0" align="middle" /> and <img src="equations/inline-9c45b9219c50.svg" alt="u^2+\beta_2u+\beta_1=0" align="middle" />. With <img src="equations/inline-66a01838ff76.svg" alt="\Delta_b=\beta_2^2-4\beta_1" align="middle" />,</p>
<p><img src="equations/math-54f512618c10.svg" alt="u_\pm=\frac{-\beta_2\pm\sqrt{\Delta_b}}2." /></p>
<p>The fold curve is <img src="equations/inline-451e01d8ffc1.svg" alt="T:\beta_1=\beta_2^2/4" align="middle" />. Both parameters vanish at the double-zero point.</p>
<h4>2. Compute spectra on both branches</h4>
<p><img src="equations/math-d4f707b2a78c.svg" alt="J(u,0)=\begin{pmatrix}0&amp;1\\\beta_2+2u&amp;-u\end{pmatrix},\qquad T_J=-u,\quad D_J=-(\beta_2+2u)." /></p>
<p>Thus <img src="equations/inline-cfbbcd750175.svg" alt="D_J(u_-)=+\sqrt{\Delta_b}" align="middle" /> and <img src="equations/inline-c3df50fc7b79.svg" alt="D_J(u_+)=-\sqrt{\Delta_b}" align="middle" />. The right equilibrium is always a saddle; the left one requires its trace to determine attraction or repulsion.</p>
<h4>3. Select the actual Hopf part of the zero-trace set</h4>
<p>Zero trace requires <img src="equations/inline-953a947a0a53.svg" alt="u=0" align="middle" />, so the equilibrium equation gives <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" />. Then <img src="equations/inline-408e0291f0a9.svg" alt="D_J=-\beta_2" align="middle" />. Hence</p>
<p><img src="equations/math-9a552c574304.svg" alt="H:\beta_1=0,\qquad\beta_2&lt;0" /></p>
<p>has imaginary eigenvalues. The half-axis with <img src="equations/inline-86274042b9b6.svg" alt="\beta_2&gt;0" align="middle" /> consists of saddles. For fixed negative <img src="equations/inline-05f6c598f663.svg" alt="\beta_2" align="middle" />,</p>
<p><img src="equations/math-c7caf2d69848.svg" alt="\frac{du_-}{d\beta_1}=-\frac1{\beta_2+2u_-},\qquad\left.\frac{dT_J}{d\beta_1}\right|_H=\frac1{\beta_2}&lt;0." /></p>
<p>Decreasing <img src="equations/inline-1bac3c7ce6eb.svg" alt="\beta_1" align="middle" /> through zero therefore changes the nonsaddle from negative to positive trace. The source's negative first Lyapunov coefficient gives a stable small cycle on the <img src="equations/inline-c4f7932332b9.svg" alt="\beta_1&lt;0" align="middle" /> side.</p>
<h4>4. Calculate tangency and read the event order</h4>
<p>As graphs over <img src="equations/inline-05f6c598f663.svg" alt="\beta_2" align="middle" />, the fold is <img src="equations/inline-2d8100e23b02.svg" alt="\beta_1=\beta_2^2/4" align="middle" /> and the Hopf curve is <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" />. Their first derivatives vanish at zero; their separation is quadratic.</p>
<p>Fix a small negative <img src="equations/inline-05f6c598f663.svg" alt="\beta_2" align="middle" /> and decrease <img src="equations/inline-1bac3c7ce6eb.svg" alt="\beta_1" align="middle" /> from above <img src="equations/inline-b4ae6295533d.svg" alt="\beta_2^2/4" align="middle" />. There are initially no equilibria. Crossing the fold creates an attracting left equilibrium and a right saddle. Crossing <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" /> then destabilises the left equilibrium and creates the stable small cycle. This is a concrete section of Figure 8.8.</p>
<h4>5. Identify the additional result behind the homoclinic curve</h4>
<p>Lemma 8.7 separately proves</p>
<p><img src="equations/math-335b924bd973.svg" alt="P:\beta_1=-\frac6{25}\beta_2^2+o(\beta_2^2),\qquad\beta_2&lt;0." /></p>
<p>Its proof in §8.8 uses a scaled Hamiltonian system and a splitting integral. It is not a consequence of the zero-trace equation alone. Our fold/Hopf curves must be recomputed in the original model parameters; the right-column graph does not extrapolate this source asymptotic formula into an uncomputed distant homoclinic orbit.</p>
<p><strong>Supplementary coefficient check on the source Hopf branch.</strong> The negative Lyapunov sign used in Step3 can also be calculated directly. Put <img src="equations/inline-6e9569854a11.svg" alt="\beta_2=-b" align="middle" />, <img src="equations/inline-2748bdd25691.svg" alt="b&gt;0" align="middle" />, <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" /> and expand about <img src="equations/inline-d886f14fbbe8.svg" alt="(u,v)=(0,0)" align="middle" />. Then</p>
<p><img src="equations/math-de79576719b5.svg" alt="A=\begin{pmatrix}0&amp;1\\-b&amp;0\end{pmatrix},\qquad\omega=\sqrt b,\qquad q=(1,i\omega)^T,\qquad p=(1/2,i/(2\omega))^T." /></p>
<p>Here <img src="equations/inline-b860e60b9734.svg" alt="\bar p^Tq=1" align="middle" />, <img src="equations/inline-191ba0621d8c.svg" alt="C=0" align="middle" />, and <img src="equations/inline-3b0de0bdfec0.svg" alt="B(z,w)=(0,2z_1w_1-z_1w_2-z_2w_1)^T" align="middle" />. The quadratic corrections are</p>
<p><img src="equations/math-5eee22c73569.svg" alt="h_{11}=(2/b,0)^T,\qquad h_{20}=\left(-\frac2{3b}+\frac{2i}{3\omega},-\frac43-\frac{4i}{3\omega}\right)^T." /></p>
<p>Their contraction gives</p>
<p><img src="equations/math-d1a3e1bf9791.svg" alt="2B(q,h_{11})+B(\bar q,h_{20})=\begin{pmatrix}0\\\frac23+\frac{20}{3b}-\frac{2i}{\omega}\end{pmatrix},\qquad\operatorname{Re}G_{21}=-\frac1b." /></p>
<p>Thus <img src="equations/inline-b5473a1259a7.svg" alt="c_B=-1/(2b)" align="middle" /> and <img src="equations/inline-39f197a283a3.svg" alt="\ell_1=-1/(2b^{3/2})&lt;0" align="middle" /> under the stated <img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle" /> convention. This proves the sign for the source normal form; it is not a value transferred to the original predator–prey parameters on the right.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model step</strong>
<p>Solving our defining equations gives both curves slope dm/dk=3/5 at BT; the BT point itself has D=0 and is not an ordinary Hopf point.</p>
<strong>2. Model step</strong>
<p>At fixed k=0.98, increasing m first crosses a fold creating a low-density sink and saddle, then a Hopf crossing destabilizing the new sink.</p>
<details><summary><strong>Mathematical Details: 11.4 complete derivation</strong></summary>
<p>At BT, the polynomial derivatives are</p>
<p><img src="equations/math-9307058a1502.svg" alt="Mathematical formula"></p>
<p>Both fold and zero-trace curves satisfy <img src="equations/inline-1345de2b193d.svg" alt="P(X(k),k,m(k))=0" align="middle" />. Differentiating at criticality gives</p>
<p><img src="equations/math-6e78e6f379b9.svg" alt="Mathematical formula"></p>
<p>The two parameter curves therefore share a tangent. Differentiating their respective second constraints gives</p>
<p><img src="equations/math-af11d7155a59.svg" alt="Mathematical formula"></p>
<p>The total derivative of the determinant along the zero-trace curve is</p>
<p><img src="equations/math-9c0ce887085f.svg" alt="Mathematical formula"></p>
<p>Hence the nearby k &lt; 1 side has D &gt; 0 and can be Hopf. The continuation of the zero-trace curve to k &gt; 1 has D &lt; 0 and is not Hopf. The plotted Hopf curve retains only the positive-determinant side.</p>
<p>At fixed k = 0.98, solving the original-parameter equations gives</p>
<p><img src="equations/math-4ef35dbc079c.svg" alt="Mathematical formula"></p>
<p>Near the fold, <img src="equations/inline-1e3002ccfc6b.svg" alt="P_m=X&gt;0,P_{XX}&lt;0" align="middle" />, so the pair of roots exists on the larger-m side. The smaller root has <img src="equations/inline-aefb424c702c.svg" alt="P_X&gt;0" align="middle" />, and the larger root has <img src="equations/inline-5c75530876fe.svg" alt="P_X&lt;0" align="middle" />, making the latter a saddle. The smaller root initially has negative trace; it becomes positive at the subsequent Hopf crossing.</p>
<p>An independent calculation at the Hopf point of this finite slice gives</p>
<p><img src="equations/math-2a79134096aa.svg" alt="Mathematical formula"></p>
<p><img src="equations/math-7b40930130e8.svg" alt="Mathematical formula"></p>
<p>These values use original time and <img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle" />, as on P9, but the derivatives are recomputed for this parameter family. Their signs independently confirm a nondegenerate crossing and a small attracting cycle just above this Hopf threshold. <a href="verify_bt_slice.py">verify_bt_slice.py</a> records the calculation. These decimals are numerical cross-checks; regularity at the BT point itself is established by the preceding exact calculations.</p>
<p>The traces and determinants were recomputed at every root for A, B and C; see the <a href="figures/bt-samples.json">sample data</a>. The two crossings thus change different things: equilibrium count first, stability of an existing equilibrium second.</p>
</details>
</td>
</tr></tbody>
</table>

### 11.5 Why does the separate high-density attractor persist?

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=343">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), §8.4.2, pp.322–323, equations (8.50)–(8.53). <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=343">Source PDF, page 343</a>. The source explicitly examines a Hopf event at one equilibrium while another equilibrium remains hyperbolic. Its surviving equilibrium is a saddle; ours on the right is a high-density sink.</p>
<h4>1. Identify two different equilibria at the same parameters</h4>
<p>For the source system</p>
<p><img src="equations/math-34ac2da6cebd.svg" alt="\dot u=v,\qquad\dot v=\beta_1+\beta_2u+u^2-uv," /></p>
<p>fix <img src="equations/inline-6e9569854a11.svg" alt="\beta_2=-b" align="middle" /> with <img src="equations/inline-2748bdd25691.svg" alt="b&gt;0" align="middle" />. At the Hopf parameter <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" />,</p>
<p><img src="equations/math-f51ebbb6a082.svg" alt="u(u-b)=0." /></p>
<p>Thus <img src="equations/inline-550d5afcae17.svg" alt="E_1=(0,0)" align="middle" /> and <img src="equations/inline-2fa7d68b5982.svg" alt="E_2=(b,0)" align="middle" /> are separated. At <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />, <img src="equations/inline-26fe96a7cf81.svg" alt="T=0,D=b&gt;0" align="middle" />, giving the point requiring Hopf analysis.</p>
<h4>2. Independently compute the spectrum of the other equilibrium</h4>
<p>At <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />,</p>
<p><img src="equations/math-015282ddea1b.svg" alt="J(E_2)=\begin{pmatrix}0&amp;1\\b&amp;-b\end{pmatrix},\qquad T=-b,\quad D=-b&lt;0." /></p>
<p>Its eigenvalues are</p>
<p><img src="equations/math-15b89089d5d1.svg" alt="\lambda_\pm=\frac{-b\pm\sqrt{b^2+4b}}2." /></p>
<p>Since <img src="equations/inline-2a516497ffba.svg" alt="\sqrt{b^2+4b}&gt;b" align="middle" />, one is positive and one negative, and neither vanishes. It is a hyperbolic saddle and does not share the imaginary spectrum at <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />.</p>
<h4>3. Continue this noncritical branch explicitly</h4>
<p>At fixed <img src="equations/inline-6e9569854a11.svg" alt="\beta_2=-b" align="middle" />, the larger root is</p>
<p><img src="equations/math-150ab184eb5e.svg" alt="u_+(\beta_1)=\frac{b+\sqrt{b^2-4\beta_1}}2." /></p>
<p>For <img src="equations/inline-5a5b387d6eaf.svg" alt="|\beta_1|&lt;b^2/8" align="middle" />, the square root stays positive and</p>
<p><img src="equations/math-f818fde09871.svg" alt="D(E_2(\beta_1))=-\sqrt{b^2-4\beta_1}&lt;0." /></p>
<p>The branch therefore exists smoothly on both sides of the Hopf value and remains a saddle. The implicit function theorem gives the same result because the equilibrium polynomial has derivative <img src="equations/inline-a82639b9fe98.svg" alt="2b-b=b\ne0" align="middle" /> at <img src="equations/inline-8af468f8f4de.svg" alt="(u,\beta_1)=(b,0)" align="middle" />.</p>
<h4>4. Match this calculation to our separate high-density branch</h4>
<p>The source first locates the other equilibrium, then verifies its own noncritical spectrum, and finally continues its branch. The right column performs these operations for our high-density equilibrium, obtaining strict negative trace, positive determinant and nonzero <img src="equations/inline-c22beacde70b.svg" alt="P_X" align="middle" />. Its continued branch is a sink.</p>
<p>The stability types differ, but both calculations show why a local event at one equilibrium need not destabilise another separated hyperbolic branch. The right column also checks the actual A, B and C sample parameters.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model step</strong>
<p>At the BT parameters we independently check the high-density coexistence point X=1/2: T&lt;0,D&gt;0 makes it a sink.</p>
<strong>2. Model step</strong>
<p>Because the high-density root is separate and hyperbolic, its sink branch persists through the two events near k=0.98.</p>
<details><summary><strong>Mathematical Details: 11.5 complete derivation</strong></summary>
<p>At the BT parameter pair the other equilibrium is</p>
<p><img src="equations/math-5bd6d834abbf.svg" alt="Mathematical formula"></p>
<p>Its original Jacobian gives</p>
<p><img src="equations/math-6d89077513cc.svg" alt="Mathematical formula"></p>
<p>It is therefore a hyperbolic attracting focus. Moreover,</p>
<p><img src="equations/math-bb8aae47624d.svg" alt="Mathematical formula"></p>
<p>The implicit function theorem continues this high-density branch smoothly with the parameters. Strictly negative trace and positive determinant persist locally; the actual A, B and C samples also verify those signs.</p>
<p>Consequently, fold and Hopf events at low density do not imply that all long-term behaviour is oscillatory or that the high-density equilibrium also loses stability. Several attracting states may coexist. P13–P14 examine how their basins make the initial condition relevant.</p>
<p><strong>Report correspondence and reproduction:</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">report PDF</a>, Theorem 3.3(vi) and Theorem 3.4(iv); <a href="../references/report-v9/Report_Group2_v9.tex">TeX source</a>, labels <code>bt:candidate</code>, <code>bt:rank</code>, <code>bt:exact-rank</code>. Exact checks are in <a href="verify_bt.py">verify_bt.py</a>, the finite slice check in <a href="verify_bt_slice.py">verify_bt_slice.py</a>, and bilingual figures and samples are generated by <a href="figures/bt-curves.py">bt-curves.py</a>.</p>
</details>
</td>
</tr></tbody>
</table>

