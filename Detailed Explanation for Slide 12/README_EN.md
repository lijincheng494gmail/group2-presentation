[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 11](../Detailed%20Explanation%20for%20Slide%2011/README_EN.md) · [Next: Slide 13](../Detailed%20Explanation%20for%20Slide%2013/README_EN.md)

# Slide 12 — One coexistence equilibrium attracts every positive initial state

> Global Stability of a Single Coexistence Equilibrium

## 01 — Mathematical Questions

- Local stability says that sufficiently nearby states return. What makes **every positive initial state** approach the same coexistence equilibrium?
- How can sustained cyclic motion be excluded?
- What do U1 and U2 test, and why does either one suffice?

## 02 — Main Results

A **trajectory** is the population state evolving in time. An **equilibrium** is a state where both population derivatives vanish. A **periodic orbit** is a closed trajectory repeated indefinitely. Permanence on P3 keeps populations away from extinction; this page additionally forces convergence to one particular state.

All parameters are positive. Retain the weak Allee assumption $`\alpha k>1`$ and set

![Mathematical formula](equations/math-7dede7a3b5be.svg)

Here $`s`$ is the prey break-even density for a rare predator, and $`x_p`$ is where prey **per-capita growth** reaches its maximum. These are two alternative sufficient tests:

| Test | Parameter condition | Main method | Conclusion |
| --- | --- | --- | --- |
| **U1** | $`s\ge x_p=(k-1/\alpha)/2`$ | A Dulac multiplier excludes closed orbits | A unique coexistence equilibrium attracts all positive initial states |
| **U2** | $`s\ge (k-1/\alpha)(1-r/m)`$ | A weighted logarithmic Lyapunov function decreases strictly | A unique coexistence equilibrium attracts all positive initial states |

Under the stated assumptions, **either U1 or U2** gives

![Mathematical formula](equations/math-95ecd27be893.svg)

“Global” is relative to the positive quadrant $`\Omega=(0,\infty)^2`$. For example, a solution with $`y_0=0`$ stays predator-free and cannot approach coexistence.

![Three positive initial states converge to one equilibrium while their Lyapunov values decrease](figures/global-convergence-en.svg)

**Reading the figure:** the left axes are population densities; open circles are initial states and the star is the common equilibrium. The right horizontal axis is original time; its vertical axis is the function $`V`$ constructed under U2 below. The parameters are $`(r,k,\alpha,m,\beta,e,d)=(1,1,4,1,1,2,1)`$, satisfying both U1 and U2. The numerical plot illustrates three solutions; the proof below supplies the statement about every positive initial state.

## 03 — Literature & Mathematical Analysis

Both columns provide self-contained calculations. The left identifies the source location and expands its equations, proof steps, and intermediate algebra; the right retains the full derivation for our original model. Open the mathematical details on both sides to read them together.

### 12.1 From persistence to one long-term outcome

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl, §7.3, Lemma 7.13 and Theorem 7.16</strong>: <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=233">author's text, printed pp. 222–224</a>. The source proves the planar limit-set classification through ordered crossings of a transverse segment. The proof is expanded here before applying it on the right.</p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>1. The object studied in the source.</strong> Let <img src="equations/inline-f7be6acf3ecb.svg" alt="\dot z=F(z)" align="middle" /> be a planar autonomous equation with <img src="equations/inline-ebd9f51a97e7.svg" alt="F\in C^1(M,\mathbb R^2)" align="middle" /> on an open set. Define
<img src="equations/math-7765604db0d3.svg" alt="\omega(z_0)=\{q:\ \exists\,t_n\to\infty,\ \Phi(t_n,z_0)\to q\}." />
Lemma 7.13 assumes that this set is nonempty, compact, and contains no equilibrium. Absence of equilibria is a hypothesis of this lemma; boundedness alone does not supply it.</p>
<p><strong>2. Why introduce a transverse segment?</strong> At a regular point <img src="equations/inline-8e35c2cd3bf6.svg" alt="q" align="middle" />, choose a short curve <img src="equations/inline-d65d75b1e656.svg" alt="\Sigma" align="middle" /> transverse to <img src="equations/inline-0c96e5b6819d.svg" alt="F(q)" align="middle" />. The flow-box theorem makes nearby trajectories cross this segment. Teschl's Lemma 7.9 uses uniqueness and the separation property of a Jordan curve to show that successive intersections of a trajectory with <img src="equations/inline-d65d75b1e656.svg" alt="\Sigma" align="middle" /> are ordered. A reversal of that order would force the trajectory to cross itself or a boundary that it cannot cross.</p>
<p><strong>3. Ordered intersections have at most one limit on the segment.</strong> If <img src="equations/inline-a58e2498a519.svg" alt="\Sigma\cap\omega(z_0)" align="middle" /> contained two distinct points, the ordered sequence of crossings would have two distinct subsequential limits. A monotone sequence in a compact segment cannot do this. Corollary 7.10 therefore yields
<img src="equations/math-87e1f8d242ea.svg" alt="\#\bigl(\Sigma\cap\omega(z_0)\bigr)\le1." />
The segment is local and sufficiently short. The statement does not concern an arbitrary long line through the plane.</p>
<p><strong>4. The step that produces periodicity.</strong> Choose <img src="equations/inline-1625070d4922.svg" alt="p\in\omega(z_0)" align="middle" /> and then <img src="equations/inline-e0855a02ac2f.svg" alt="q\in\omega(p)" align="middle" />. Compactness ensures existence, and invariance gives
<img src="equations/math-e6e5f81c3403.svg" alt="\omega(p)\subseteq\omega(z_0)." />
The point <img src="equations/inline-8e35c2cd3bf6.svg" alt="q" align="middle" /> is regular because the original limit set contains no equilibria. Through <img src="equations/inline-8e35c2cd3bf6.svg" alt="q" align="middle" />, take a transverse segment and crossings <img src="equations/inline-8e52554ad9d5.svg" alt="p_n\to q" align="middle" /> of the trajectory through <img src="equations/inline-148de9c5a7a4.svg" alt="p" align="middle" />. Each crossing lies in <img src="equations/inline-a58e2498a519.svg" alt="\Sigma\cap\omega(z_0)" align="middle" />, so the preceding result forces
<img src="equations/math-e32104e1cdea.svg" alt="p_n=q." />
The trajectory returns to the same point at different times; uniqueness makes it periodic. Lemma 7.14 then uses connectedness and the same transverse-section argument to rule out additional points of the original limit set outside this periodic orbit. Thus
<img src="equations/math-79d036e98969.svg" alt="\omega(z_0)=\gamma,\qquad\gamma\text{ is a regular periodic orbit}." />
These are the actual steps behind Lemma 7.13.</p>
<p><strong>5. What if the limit set contains equilibria?</strong> Under the additional assumption that only finitely many equilibria occur, Theorem 7.16 gives three possibilities: one equilibrium, a periodic orbit, or equilibria together with connecting nonclosed trajectories. The third possibility must be retained when more than one equilibrium is relevant.</p>
<p><strong>6. Application to the right column.</strong> Our boundedness and permanence give a compact interior limit set. There is one equilibrium <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />, which is locally attracting. If the limit set contains <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />, the trajectory enters its attracting neighborhood and converges to it. If it does not, Lemma 7.13 forces a periodic orbit, which U1 excludes. Together these alternatives prove convergence from every positive initial state. This final paragraph applies the source result to our system; Steps 1–5 explain the source proof itself.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Our derivation</strong>
<p>Use Slide 03 boundedness and uniform permanence: every strictly positive orbit has a nonempty compact omega-limit set in the interior.</p>
<strong>2. Our derivation</strong>
<p>Check one simple feasible root of P(X)=0 in (s,k), then apply U1 or U2 to exclude alternative limit behavior and deduce convergence to E2.</p>
<details><summary><strong>Mathematical Details: complete proof of 12.1</strong></summary>
<p>The original system is</p>
<p><img src="equations/math-22cf12f0d3ca.svg" alt="Mathematical formula"></p>
<p>Positive solutions remain positive, exist globally, and are ultimately bounded. The condition <img src="equations/inline-e7710039d743.svg" alt="s&lt;k" align="middle" /> is equivalent to <img src="equations/inline-5c73496cdbde.svg" alt="emk&gt;d\beta" align="middle" />, so the <a href="../Detailed%20Explanation%20for%20Slide%2003/README_EN.md">permanence proof on P3</a> also supplies uniform positive lower bounds. Every positive trajectory therefore has a nonempty compact <img src="equations/inline-11baa595827a.svg" alt="\omega" align="middle" />-limit set wholly inside the positive quadrant. Its <img src="equations/inline-11baa595827a.svg" alt="\omega" align="middle" />-limit set consists of all states approached along sequences of times tending to infinity.</p>
<p>Suppose that the coexistence equilibrium <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" /> is unique and locally asymptotically stable, and no positive periodic orbit exists. For any positive initial state:</p>
<p>1. If the limit set contains <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />, the trajectory enters an attracting neighbourhood of <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" /> and converges to it.</p>
<p>2. If the limit set does not contain <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />, it contains no equilibrium at all. Poincaré–Bendixson then makes this compact limit set a periodic orbit, contradicting its exclusion.</p>
<p>Thus every positive solution converges to <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />. Its local stability supplies the stability part of global asymptotic stability in the positive quadrant.</p>
<p>“Unique equilibrium” and “no periodic orbit” are separate facts. A unique locally stable equilibrium alone does not exclude distant periodic orbits. Excluding periodic orbits alone does not exclude several attracting equilibria.</p>
</details>
</td>
</tr></tbody>
</table>

### 12.2 U1: exclude sustained oscillations using weighted divergence

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), §3.2.3, Lemma 3.2.3(ii), p. 4</strong>: <a href="https://doi.org/10.1016/j.mbs.2011.07.003">paper DOI</a>. The paper actually chooses <img src="equations/inline-5b280ff3049b.svg" alt="1/(xy)" align="middle" /> and differentiates the weighted Beddington–DeAngelis vector field. Both derivatives, the parameter condition, and the final inference are made explicit here.</p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>1. The actual source equations.</strong> Haque's equation (2.1) is
<img src="equations/math-c175b2208632.svg" alt="\dot u=F_1=ru(1-u/k)-\frac{muv}{Q},\qquad\dot v=F_2=\frac{emuv}{Q}-dv-hv^2," />
<img src="equations/math-b83a906966c8.svg" alt="Q=au+bv+c,\qquad r,k,m,a,b,c,e,d,h&gt;0." />
We only rename the source's <img src="equations/inline-968e772cf168.svg" alt="x,y" align="middle" /> as <img src="equations/inline-ce838ba421b3.svg" alt="u,v" align="middle" /> to distinguish columns. Our own model is not rescaled. The source contains prey saturation <img src="equations/inline-632cd2fea71d.svg" alt="au" align="middle" /> and predator competition <img src="equations/inline-5e49d1db3a54.svg" alt="hv^2" align="middle" />, so its calculation requires a separate substitution.</p>
<p><strong>2. The multiplier actually chosen in the paper.</strong> Lemma 3.2.3(ii) takes
<img src="equations/math-93c3809cea56.svg" alt="B_H(u,v)=\frac1{uv},\qquad u,v&gt;0." />
Multiplication and simplification give
<img src="equations/math-c200559f7cc4.svg" alt="B_HF_1=\frac{r(1-u/k)}v-\frac mQ," />
<img src="equations/math-26f2267dfd9d.svg" alt="B_HF_2=\frac{em}{Q}-\frac du-\frac{hv}u." />
The encounter factor <img src="equations/inline-e6184ce10e26.svg" alt="uv" align="middle" /> has disappeared; the remaining denominators are <img src="equations/inline-3864bdb8a461.svg" alt="u,v,Q" align="middle" />.</p>
<p><strong>3. Differentiate every term.</strong> Differentiating the first expression with respect to <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> gives
<img src="equations/math-08f84433c6ae.svg" alt="\partial_u\left[\frac{r(1-u/k)}v\right]=-\frac r{kv},\qquad\partial_u\left[-\frac mQ\right]=\frac{ma}{Q^2}." />
Differentiating the second with respect to <img src="equations/inline-4c94485e0c21.svg" alt="v" align="middle" /> gives
<img src="equations/math-b9ac10c0d651.svg" alt="\partial_v\left[\frac{em}Q\right]=-\frac{emb}{Q^2},\quad\partial_v\left[-\frac du\right]=0,\quad\partial_v\left[-\frac{hv}u\right]=-\frac hu." />
Adding yields the exact identity
<img src="equations/math-9feb08c514ea.svg" alt="\mathcal D_H=-\frac r{kv}+\frac{m(a-eb)}{Q^2}-\frac hu." /></p>
<p><strong>4. Where the parameter condition enters.</strong> Under
<img src="equations/math-ad40edb4a68f.svg" alt="a\le eb," />
the middle term is nonpositive and the first and last terms are strictly negative. Hence <img src="equations/inline-6fb15a10fde5.svg" alt="\mathcal D_H&lt;0" align="middle" /> throughout the positive quadrant. This is the paper's condition for excluding positive periodic orbits. Its parameter <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> is prey saturation, not our weak-Allee coefficient <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" />.</p>
<p><strong>5. Why the calculation excludes a closed orbit.</strong> Suppose a positive periodic orbit <img src="equations/inline-57885e4c7596.svg" alt="\Gamma" align="middle" /> encloses <img src="equations/inline-559aead08264.svg" alt="A" align="middle" />. The positive quadrant is simply connected and <img src="equations/inline-29921e72f475.svg" alt="B_H" align="middle" /> is smooth there. Along the trajectory <img src="equations/inline-7c8f2632f6d6.svg" alt="du=F_1dt,dv=F_2dt" align="middle" />, so
<img src="equations/math-72f366640632.svg" alt="\oint_\Gamma(B_HF_1\,dv-B_HF_2\,du)=\int_0^T B_H(F_1F_2-F_2F_1)\,dt=0." />
Green's theorem instead gives
<img src="equations/math-3b36539dd4ff.svg" alt="\oint_\Gamma(B_HF_1\,dv-B_HF_2\,du)=\iint_A\mathcal D_H\,du\,dv&lt;0." />
This contradiction is the proof behind the Dulac criterion; see <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=238">Teschl, Problem 7.12, p. 227</a>.</p>
<p><strong>6. How the source's local-stability condition enters the global proof.</strong> Lemma 3.2.3(ii) uses
<img src="equations/math-2d30fdd70461.svg" alt="m^{[tc]}=\frac{d(ak+c)}{ek}&lt;m\le m^{[g]}=\frac{rbc}{ak},\qquad a\le eb." />
At a positive equilibrium, the equilibrium identities of equation (2.1) simplify the Jacobian to
<img src="equations/math-65fdec4ef3ff.svg" alt="J_H=\begin{pmatrix}
u[-r/k+mav/Q^2]&amp;-mu(au+c)/Q^2\\
emv(bv+c)/Q^2&amp;-embuv/Q^2-hv
\end{pmatrix}." />
Since <img src="equations/inline-1a3a14eaa44d.svg" alt="Q^2&gt;bcv" align="middle" />,
<img src="equations/math-132282f96ddd.svg" alt="\frac{mav}{Q^2}&lt;\frac{ma}{bc}\le\frac rk." />
Thus <img src="equations/inline-b9f67e156648.svg" alt="J_{11}&lt;0,J_{22}&lt;0,J_{12}&lt;0,J_{21}&gt;0" align="middle" />, giving
<img src="equations/math-4ec3cb70455a.svg" alt="T_H=J_{11}+J_{22}&lt;0,\qquad D_H=J_{11}J_{22}-J_{12}J_{21}&gt;0." />
This expands the sign estimate in Lemma 3.2.3(i). The first inequality remains strict at <img src="equations/inline-599b1edd8f8c.svg" alt="m=m^{[g]}" align="middle" />, so every positive equilibrium is a hyperbolic sink.</p>
<p><strong>7. Complete the source's global argument by proving its equilibrium is unique.</strong> The following nullcline calculation is a supplementary proof from equation (2.1). The predator equilibrium relation gives
<img src="equations/math-3411686a0ceb.svg" alt="M(v)=em-a(d+hv),\quad N(v)=(d+hv)(bv+c),\quad U(v)=\frac{N(v)}{M(v)}." />
The feasible parameter interval is <img src="equations/inline-7a000424d718.svg" alt="0&lt;v&lt;\bar v=(em-ad)/(ah)" align="middle" />. On it,
<img src="equations/math-0216e1fe98a1.svg" alt="N&#x27;(v)=h(bv+c)+b(d+hv)&gt;0,\qquad
U&#x27;(v)=\frac{N&#x27;(v)M(v)+ahN(v)}{M(v)^2}&gt;0." />
The condition <img src="equations/inline-0ce6c0f71367.svg" alt="m&gt;m^{[tc]}" align="middle" /> gives <img src="equations/inline-2420a458a47f.svg" alt="U(0)=dc/(em-ad)&lt;k" align="middle" />, while <img src="equations/inline-8945d76dfe3e.svg" alt="U(v)\to\infty" align="middle" /> as <img src="equations/inline-3f2eaa4fffe8.svg" alt="v\to\bar v^-" align="middle" />. Hence there is exactly one <img src="equations/inline-4f81e5ad5b13.svg" alt="v_k\in(0,\bar v)" align="middle" /> with <img src="equations/inline-9f54fab532bb.svg" alt="U(v_k)=k" align="middle" />. Along this nullcline define
<img src="equations/math-9a6a54055fed.svg" alt="H(v)=\frac{F_1(U(v),v)}{U(v)},\qquad 0\le v\le v_k." />
Then <img src="equations/inline-ce10bd7b0501.svg" alt="H(0)=r(1-U(0)/k)&gt;0" align="middle" /> and <img src="equations/inline-289645ee040f.svg" alt="H(v_k)=-mv_k/(ak+bv_k+c)&lt;0" align="middle" />, so a zero exists. Every zero is a positive equilibrium, and at every zero,
<img src="equations/math-89baec485366.svg" alt="H&#x27;(v)=\frac{J_{11}U&#x27;(v)+J_{12}}{U(v)}&lt;0." />
All zeros are therefore simple crossings from positive to negative. Two such zeros would require an intervening upward crossing or a nonsimple zero, contradicting this strict derivative. The positive equilibrium is unique.</p>
<p>Finally, the source's <img src="equations/inline-a57fea18212b.svg" alt="W=eu+v" align="middle" /> satisfies
<img src="equations/math-c9328550c7a5.svg" alt="\dot W+dW=eu[r(1-u/k)+d]-hv^2\le\frac{ek(r+d)^2}{4r}," />
which proves ultimate boundedness. Lemma 3.1 supplies uniform permanence under <img src="equations/inline-0ce6c0f71367.svg" alt="m&gt;m^{[tc]}" align="middle" />, so positive trajectories have compact interior limit sets. The source model now has a unique sink, and Steps 2–5 exclude positive periodic orbits. The two limit-set alternatives in 12.1 prove convergence from every positive initial state. This closes the argument for the source model itself, without borrowing uniqueness from our model.</p>
<p><strong>Check against the printed formula.</strong> The displayed <img src="equations/inline-0c06bd5499e4.svg" alt="G_1" align="middle" /> on p. 4 prints its first and last terms as <img src="equations/inline-b0f78ff528f4.svg" alt="-ru/(kv)" align="middle" /> and <img src="equations/inline-458dbd8949cc.svg" alt="-hv" align="middle" />. Direct differentiation of equation (2.1) using the stated multiplier <img src="equations/inline-ae8ed8b421ff.svg" alt="B_H=1/(uv)" align="middle" /> gives <img src="equations/inline-20bc39d3098b.svg" alt="-r/(kv)" align="middle" /> and <img src="equations/inline-fcd55b8b3b3a.svg" alt="-h/u" align="middle" /> instead, as calculated above. We retain the directly reproducible derivatives; the strict negative-sign conclusion under <img src="equations/inline-0ed0ccd6a9db.svg" alt="a\le eb" align="middle" /> is unchanged.</p>
<p><strong>Correspondence with our calculation.</strong> Both columns proceed through the actual equations, multiplication by the chosen factor, both partial derivatives, the sign condition, and Green's theorem. Our weak-Allee term requires a different power multiplier and optimization of <img src="equations/inline-055de4ec3d8e.svg" alt="\kappa" align="middle" />; those additional calculations are retained on the right.</p>
<p><a href="verify_source_global.py">Source-model algebra checks</a> verify the Jacobian, nullcline derivative and dissipative identity used here.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Our derivation</strong>
<p>Choose B=x⁻¹(y/β)^(κ−1), κ=2(rα/k)s²/d, for the original F and G, and differentiate the weighted vector field.</p>
<strong>2. Our derivation</strong>
<p>For L=k−1/α, the divergence upper bound contains (rα/k)(L−2s). U1: s≥L/2 ensures strict negativity; combine with the other hypotheses.</p>
<details><summary><strong>Mathematical Details: complete proof of 12.2</strong></summary>
<p><strong>Step 1: establish a unique coexistence sink.</strong></p>
<p>A coexistence equilibrium satisfies</p>
<p><img src="equations/math-cc283f909763.svg" alt="Mathematical formula"></p>
<p>On <code>(s,k)</code>, define</p>
<p><img src="equations/math-832bcce80288.svg" alt="Mathematical formula"></p>
<p>Under U1, <img src="equations/inline-d40c00f841ee.svg" alt="s\ge x_p" align="middle" />, so <img src="equations/inline-f2f17783e11b.svg" alt="f&#x27;(x)\le0" align="middle" /> throughout this interval. Consequently,</p>
<p><img src="equations/math-033e6a281769.svg" alt="Mathematical formula"></p>
<p>Continuity and strict decrease give exactly one zero <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" />. As <img src="equations/inline-b51db467d0c6.svg" alt="P(x)=-xh(x)" align="middle" />, at this root</p>
<p><img src="equations/math-18d6dc8faddb.svg" alt="Mathematical formula"></p>
<p>The unique coexistence equilibrium is therefore a hyperbolic sink.</p>
<p><strong>Step 2: compute the weighted divergence.</strong></p>
<p>Write</p>
<p><img src="equations/math-e111eb58036c.svg" alt="Mathematical formula"></p>
<p>These are auxiliary coefficients and a multiplier; model variables and time are unchanged. For every <img src="equations/inline-a43b4d231941.svg" alt="\kappa&gt;0" align="middle" />, <img src="equations/inline-df7e70e50215.svg" alt="B" align="middle" /> is positive and smooth in the positive quadrant. Differentiation yields</p>
<p><img src="equations/math-1fcf4c31cc8f.svg" alt="Mathematical formula"></p>
<p>Since <img src="equations/inline-0dcb2824833a.svg" alt="y&gt;0" align="middle" />,</p>
<p><img src="equations/math-bbeb1e5d3996.svg" alt="Mathematical formula"></p>
<p>The arithmetic–geometric mean inequality gives</p>
<p><img src="equations/math-5504a4a9c3a2.svg" alt="Mathematical formula"></p>
<p>After division by the positive factor <img src="equations/inline-8e35c2cd3bf6.svg" alt="q" align="middle" />, the divergence is strictly below</p>
<p><img src="equations/math-c1ba7e4eefe9.svg" alt="Mathematical formula"></p>
<p>Dividing by a positive factor is only a sign comparison, not a change of time. Using <img src="equations/inline-9f720dd59019.svg" alt="em/\beta=d/s" align="middle" />, choose the minimising value</p>
<p><img src="equations/math-2b395c03b1b2.svg" alt="Mathematical formula"></p>
<p>The resulting bound is</p>
<p><img src="equations/math-fe9a70883518.svg" alt="Mathematical formula"></p>
<p>The actual weighted divergence is strictly negative everywhere. <strong>Equality in U1 is included:</strong> the earlier inequality involving <img src="equations/inline-0dcb2824833a.svg" alt="y&gt;0" align="middle" /> remains strict.</p>
<p><strong>Step 3: why does negative divergence exclude a closed orbit?</strong></p>
<p>Suppose a positive periodic orbit encloses a region <img src="equations/inline-559aead08264.svg" alt="A" align="middle" />. The positive quadrant is convex, so the enclosed region remains inside it and <img src="equations/inline-df7e70e50215.svg" alt="B" align="middle" /> has no singularity there. The vector field is tangent to the orbit, as is its positive multiple. Hence its outward flux is zero, whereas Green's theorem gives</p>
<p><img src="equations/math-4b144a32ce02.svg" alt="Mathematical formula"></p>
<p>a contradiction. No positive periodic orbit exists. Combine this with the unique sink from Step 1 and the compact-limit-set argument in 12.1 to obtain convergence from every positive initial state.</p>
</details>
</td>
</tr></tbody>
</table>

### 12.3 U2: choose weights that cancel the mixed terms

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Cantrell–Cosner (2001), Lemma 3.3, equations (3.8)–(3.10), pp. 212–214</strong>: <a href="https://doi.org/10.1006/jmaa.2000.7343">paper DOI</a>. The source's own equations, two logarithmic functions, cancellation weight, and sign estimate are worked out here. The right column performs equally explicit calculations for our weak-Allee model.</p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>1. The actual source system and equilibrium identities.</strong> Equation (3.1) in Cantrell–Cosner is
<img src="equations/math-b430bcc86852.svg" alt="\dot u=u\left(1-u-\frac{Av}{Q}\right),\qquad\dot v=v\left(-D+\frac{Eu}{Q}\right),\qquad Q=1+Bu+Cv," />
with <img src="equations/inline-9cd072b093e7.svg" alt="A,B,C,D,E&gt;0" align="middle" />. When <img src="equations/inline-9d985fe75a12.svg" alt="E&gt;(B+1)D" align="middle" />, there is one positive equilibrium, denoted here by <img src="equations/inline-934afc8ce42b.svg" alt="(U,V)" align="middle" />. Set <img src="equations/inline-fb71cc7e70d6.svg" alt="Q_*=1+BU+CV" align="middle" />. The equilibrium relations are
<img src="equations/math-108314ab31c5.svg" alt="1-U=\frac{AV}{Q_*},\qquad D=\frac{EU}{Q_*}." />
The symbols <img src="equations/inline-ce838ba421b3.svg" alt="u,v" align="middle" /> belong to the source system; our original variables and parameters remain on the right.</p>
<p><strong>2. The two functions selected in the paper.</strong> Define
<img src="equations/math-492970831347.svg" alt="V_1=u-U-U\ln\frac uU,\qquad V_2=v-V-V\ln\frac vV." />
Their derivatives include
<img src="equations/math-6f0636ebc83c.svg" alt="\partial_uV_1=1-\frac Uu,\quad\partial_{uu}V_1=\frac U{u^2}&gt;0," />
and the analogous formulas for <img src="equations/inline-c5bc961c4206.svg" alt="V_2" align="middle" />. Each has a unique minimum zero at its equilibrium coordinate and diverges at zero and infinity. A positive weighted sum therefore has bounded sublevel sets separated from both axes.</p>
<p><strong>3. Calculate <img src="equations/inline-4e609b824e3f.svg" alt="\dot V_1" align="middle" />: source equation (3.8).</strong> Write <img src="equations/inline-f6a6501ad854.svg" alt="a=u-U" align="middle" /> and <img src="equations/inline-305c552241d1.svg" alt="b=v-V" align="middle" />. Substitute the first equation and its equilibrium relation:
<img src="equations/math-41e1f2deacc8.svg" alt="\dot V_1=a\left[-a+\frac{AV}{Q_*}-\frac{Av}{Q}\right]." />
The numerator after combining fractions is
<img src="equations/math-24a8b64e033c.svg" alt="VQ-vQ_*=BV(u-U)-(1+BU)(v-V)=BVa-(1+BU)b." />
Consequently,
<img src="equations/math-e874545793a2.svg" alt="\dot V_1=-a^2+\frac{ABV}{QQ_*}a^2-\frac{A(1+BU)}{QQ_*}ab." />
The prey contribution has now been separated into a negative square and the terms introduced by predation.</p>
<p><strong>4. Calculate <img src="equations/inline-1c9833540831.svg" alt="\dot V_2" align="middle" />: source equation (3.9).</strong> The second equilibrium identity gives
<img src="equations/math-3983a357a469.svg" alt="\dot V_2=Eb\left(\frac uQ-\frac U{Q_*}\right)." />
Its combined numerator is
<img src="equations/math-015c6fd5132a.svg" alt="uQ_*-UQ=(1+CV)(u-U)-CU(v-V)=(1+CV)a-CUb," />
so
<img src="equations/math-070aa426b6ee.svg" alt="\dot V_2=\frac{E(1+CV)}{QQ_*}ab-\frac{ECU}{QQ_*}b^2." /></p>
<p><strong>5. Solve for the source's cancellation weight.</strong> Let <img src="equations/inline-a9b0ee310862.svg" alt="V_L=V_1+\theta V_2" align="middle" />. The coefficient of <img src="equations/inline-fb8e20fc2e4c.svg" alt="ab" align="middle" /> is
<img src="equations/math-2ec9d537a3d5.svg" alt="\frac{-A(1+BU)+\theta E(1+CV)}{QQ_*}." />
Setting its numerator to zero determines the positive weight
<img src="equations/math-e4b213df3a27.svg" alt="\theta=\frac{A(1+BU)}{E(1+CV)}." />
This gives the paper's equation (3.10):
<img src="equations/math-a254ba4b8777.svg" alt="\dot V_L=\left[-1+\frac{ABV}{QQ_*}\right]a^2-\frac{ACU(1+BU)}{(1+CV)QQ_*}b^2." />
The weight follows from an explicit cancellation equation.</p>
<p><strong>6. Where the parameter condition enters.</strong> Since <img src="equations/inline-ddf5d989d624.svg" alt="Q\ge1" align="middle" /> and <img src="equations/inline-b3136ecd0f9d.svg" alt="AV/Q_*=1-U" align="middle" />,
<img src="equations/math-b25ec2f53331.svg" alt="-1+\frac{ABV}{QQ_*}\le-1+\frac{ABV}{Q_*}=-1+B(1-U)." />
Lemma 3.3 assumes
<img src="equations/math-61f06a5348cf.svg" alt="B(1-U)&lt;1." />
This makes the coefficient of <img src="equations/inline-f8ccb1fd0b12.svg" alt="a^2" align="middle" /> strictly negative. The coefficient of <img src="equations/inline-28bca16a818c.svg" alt="b^2" align="middle" /> is strictly negative because all parameters and <img src="equations/inline-a25513c7e0f6.svg" alt="U" align="middle" /> are positive. Therefore <img src="equations/inline-33a1df90ff09.svg" alt="\dot V_L&lt;0" align="middle" /> away from <img src="equations/inline-934afc8ce42b.svg" alt="(U,V)" align="middle" />.</p>
<p><strong>7. From the derivative to the global conclusion.</strong> The function is nonnegative and vanishes only at the equilibrium. Its sublevel sets are compact and lie in the positive quadrant. Decrease of <img src="equations/inline-339f3ef94154.svg" alt="V_L" align="middle" /> traps each trajectory in its initial sublevel set, and the only possible zero-derivative limiting state is <img src="equations/inline-934afc8ce42b.svg" alt="(U,V)" align="middle" />. The strict Lyapunov theorem proves global asymptotic stability, which is the conclusion of Lemma 3.3.</p>
<p><strong>Correspondence with our calculation.</strong> The source uses <img src="equations/inline-43c2ad0e3953.svg" alt="V_1+\theta V_2" align="middle" />, weighting its predator term. Our right column uses <img src="equations/inline-be8d487ffac5.svg" alt="V=cH(x,X)+H(y,Y)" align="middle" /> with <img src="equations/inline-ddebaf79f5b1.svg" alt="c=e(\beta+Y)/\beta" align="middle" />, weighting the prey term. Each coefficient is obtained by cancelling the cross term in its own model; the differing denominators and prey growth laws require separate algebra.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Our derivation</strong>
<p>For <img src="equations/inline-eff29e574196.svg" alt="E_2=(X,Y)" align="middle" />, take <img src="equations/inline-8d6d65be0776.svg" alt="H(v,v_*)=v-v_*-v_*\ln(v/v_*)" align="middle" /> and <img src="equations/inline-be8d487ffac5.svg" alt="V=cH(x,X)+H(y,Y)" align="middle" /> with <img src="equations/inline-ddebaf79f5b1.svg" alt="c=e(\beta+Y)/\beta" align="middle" />. The weight multiplies the prey term; all derivative and cancellation steps appear below.</p>

<strong>2. Our derivation</strong>
<p>Substitute f(x)=r(1−x/k)(1+αx); U2: s≥(k−1/α)(1−r/m) makes V-dot strictly negative away from E2, yielding convergence.</p>
<details><summary><strong>Mathematical Details: complete proof of 12.3</strong></summary>
<p><strong>Step 1: U2 supplies a coexistence root with <img src="equations/inline-553e78873b57.svg" alt="X\ge L" align="middle" />.</strong></p>
<p>First, <img src="equations/inline-d8422f41151f.svg" alt="0&lt;s&lt;k" align="middle" /> gives <img src="equations/inline-08135b6e1a4d.svg" alt="P(s)=-sf(s)&lt;0&lt;P(k)=m(k-s)" align="middle" />, so at least one feasible root exists.</p>
<p>If <img src="equations/inline-9bc2e1a3bcc0.svg" alt="s\ge L" align="middle" />, every feasible root satisfies <img src="equations/inline-4789942c149a.svg" alt="X&gt;s\ge L" align="middle" />. If <img src="equations/inline-d83d25112340.svg" alt="s&lt;L" align="middle" />, use <img src="equations/inline-00a082e78640.svg" alt="f(L)=r" align="middle" /> to obtain</p>
<p><img src="equations/math-4dc2f0cfc288.svg" alt="Mathematical formula"></p>
<p>The intermediate value theorem gives <img src="equations/inline-ab59d5a30894.svg" alt="X\in[L,k)" align="middle" />. It is feasible because <img src="equations/inline-71c222a1b90b.svg" alt="L&gt;s" align="middle" />. Set <img src="equations/inline-56fa7a1dd84b.svg" alt="Y=emX/d-\beta&gt;0" align="middle" />. Uniqueness has not been assumed at this step.</p>
<p><strong>Step 2: construct a function with its only minimum at this equilibrium.</strong></p>
<p>Define</p>
<p><img src="equations/math-ee098b2c4829.svg" alt="Mathematical formula"></p>
<p>As <img src="equations/inline-7dd79d86fd4e.svg" alt="H_v=1-v_*/v" align="middle" /> and <img src="equations/inline-d1d742251767.svg" alt="H_{vv}=v_*/v^2&gt;0" align="middle" />, its unique minimum is zero at <img src="equations/inline-e21c87f05043.svg" alt="v=v_*" align="middle" />. Also, <img src="equations/inline-b81dcfd1b0e5.svg" alt="H\to\infty" align="middle" /> as <img src="equations/inline-9e2117a79468.svg" alt="v\to0^+" align="middle" /> or <img src="equations/inline-5ed4f98fae98.svg" alt="v\to\infty" align="middle" />.</p>
<p>Choose the positive weight</p>
<p><img src="equations/math-5ae040e4d086.svg" alt="Mathematical formula"></p>
<p>Then <img src="equations/inline-784ff44656ea.svg" alt="V\ge0" align="middle" />, with equality only at <code>(X,Y)</code>. Each finite sublevel <img src="equations/inline-48e23744e118.svg" alt="\{V\le V_0\}" align="middle" /> is bounded and stays a positive distance from both coordinate axes.</p>
<p><strong>Step 3: why this particular weight?</strong></p>
<p>The equilibrium identities allow the difference forms</p>
<p><img src="equations/math-8a300cf5bf16.svg" alt="Mathematical formula"></p>
<p>Differentiating along solutions,</p>
<p><img src="equations/math-40efa3cc159f.svg" alt="Mathematical formula"></p>
<p>The terms involving <code>(x-X)(y-Y)</code> sum to</p>
<p><img src="equations/math-4b7f33cb1f25.svg" alt="Mathematical formula"></p>
<p>precisely because <img src="equations/inline-ddebaf79f5b1.svg" alt="c=e(\beta+Y)/\beta" align="middle" />. Thus</p>
<p><img src="equations/math-14e8f67369a7.svg" alt="Mathematical formula"></p>
<p><strong>Step 4: why does weak Allee growth require <img src="equations/inline-553e78873b57.svg" alt="X\ge L" align="middle" /> here?</strong></p>
<p>Since <img src="equations/inline-1ce010911107.svg" alt="f(x)=r+bx-ax^2" align="middle" /> with <img src="equations/inline-31e1222f5f50.svg" alt="b=aL" align="middle" />,</p>
<p><img src="equations/math-83d435307baf.svg" alt="Mathematical formula"></p>
<p>The full derivative becomes</p>
<p><img src="equations/math-1028d5ff1156.svg" alt="Mathematical formula"></p>
<p>In the positive quadrant, <img src="equations/inline-553e78873b57.svg" alt="X\ge L" align="middle" /> ensures <img src="equations/inline-7948fac5bd80.svg" alt="x+X-L\ge x&gt;0" align="middle" />. Every other coefficient is strictly positive. Therefore</p>
<p><img src="equations/math-d28489fc6311.svg" alt="Mathematical formula"></p>
<p><strong>Equality in U2 is also covered.</strong> Even if <img src="equations/inline-c758a2b07548.svg" alt="X=L" align="middle" />, the factor in question remains <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" />.</p>
<p><strong>Step 5: uniqueness and global asymptotic stability.</strong></p>
<p>A second positive equilibrium would be a constant solution and would have <img src="equations/inline-8e156fd87001.svg" alt="\dot V=0" align="middle" />, contradicting the unique zero above. Thus coexistence is unique. The sublevel through any positive initial state is compact and forward invariant. The strict Lyapunov criterion, or LaSalle's invariance principle, forces convergence to the only zero-derivative point. Positive definiteness of <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> near that point also supplies stability, giving global asymptotic stability.</p>
<p>The paper supplies the weighted-cancellation method. Our growth law, weight, parameter condition and derivative have all been substituted and verified here for this model.</p>
</details>
</td>
</tr></tbody>
</table>

### 12.4 Reading “two sufficient conditions” and “nine tests”

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Cantrell–Cosner (2001), the parameter discussion following Lemma 3.3, equations (3.5)–(3.7), p. 212</strong>: <a href="https://doi.org/10.1006/jmaa.2000.7343">paper DOI</a>. The source turns an equilibrium-dependent condition into an explicit parameter inequality. Its omitted algebra is supplied here; our U1/U2 comparison is on the right.</p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>1. Start from the source criterion.</strong> Continuing 12.3, the sufficient condition is
<img src="equations/math-61f06a5348cf.svg" alt="B(1-U)&lt;1." />
For <img src="equations/inline-a7df9d3aa024.svg" alt="B\le1" align="middle" />, the inequality follows automatically from <img src="equations/inline-a0ba4f2e162f.svg" alt="0&lt;U&lt;1" align="middle" />. For <img src="equations/inline-70fd8f69666a.svg" alt="B&gt;1" align="middle" />, it is equivalent to
<img src="equations/math-a3801894f3a8.svg" alt="U&gt;u_c:=1-\frac1B=\frac{B-1}{B}." /></p>
<p><strong>2. Eliminate the predator coordinate.</strong> The equilibrium relations imply
<img src="equations/math-696cc96125c8.svg" alt="V=\frac{(E-BD)U-D}{CD},\qquad AV=\frac ED\,U(1-U)." />
Eliminating <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> yields
<img src="equations/math-0d2316fc971a.svg" alt="R(U):=CEU^2+[A(E-BD)-CE]U-AD=0." />
This is the quadratic underlying the positive-root formula in source equation (3.4). Its leading coefficient is positive and its constant term is negative, so its roots have opposite signs. On the positive axis, <img src="equations/inline-0bcf5291c27c.svg" alt="R(u)&lt;0" align="middle" /> holds exactly when <img src="equations/inline-b7e3aa842d03.svg" alt="u&lt;U" align="middle" />.</p>
<p><strong>3. Evaluate at the threshold instead of solving for the unknown root.</strong> Therefore <img src="equations/inline-2a5105b29532.svg" alt="U&gt;u_c" align="middle" /> is equivalent to <img src="equations/inline-497068b2405d.svg" alt="R(u_c)&lt;0" align="middle" />. Substitution gives
<img src="equations/math-cdc9cb8fb12d.svg" alt="R\!\left(\frac{B-1}{B}\right)=\frac{-CE(B-1)+AB[(B-1)E-B^2D]}{B^2}." />
Both <img src="equations/inline-f76a26dbc0d9.svg" alt="B^2" align="middle" /> and <img src="equations/inline-672e1268cb4a.svg" alt="E(B-1)" align="middle" /> are positive, giving
<img src="equations/math-22e20d7c0857.svg" alt="C&gt;\frac{AB[(B-1)E-B^2D]}{E(B-1)}." />
This is source equation (3.6), with the intermediate calculation made explicit.</p>
<p><strong>4. How the source divides the parameter range.</strong> If
<img src="equations/math-f194ddfc5f6d.svg" alt="(B-1)E-B^2D&lt;0," />
the right-hand threshold is negative and the model already assumes <img src="equations/inline-13d9e355cf84.svg" alt="C&gt;0" align="middle" />. The condition is then automatic, as stated in equation (3.7); the zero case is automatic as well. If the numerator is positive, sufficiently large <img src="equations/inline-6b23c0d5f35d.svg" alt="C" align="middle" /> guarantees this Lyapunov condition. Failure of a sufficient condition leaves a case for further analysis; it does not reverse the stability conclusion.</p>
<p><strong>5. Correspondence with our comparison.</strong> The source divides the domain according to <img src="equations/inline-a7df9d3aa024.svg" alt="B\le1" align="middle" />, <img src="equations/inline-70fd8f69666a.svg" alt="B&gt;1" align="middle" />, and the sign of the threshold numerator. Our two sufficient tests compare the lower bounds <img src="equations/inline-c7104a438ffe.svg" alt="L/2" align="middle" /> and <img src="equations/inline-1b7fa53307a5.svg" alt="L(1-r/m)" align="middle" />. In both calculations we keep the hypotheses, isolate the parameter being compared, and determine the sign of the difference. The source parameters are not identified directly with those of our model.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Our derivation</strong>
<p>The report supplies U1–U9. U1–U4 and U7 imply uniqueness; U5,U6,U8,U9 need a separate simple unique feasible root check.</p>
<strong>2. Our derivation</strong>
<p>U1: s≥L/2; U2: s≥L(1−r/m). U2 is weaker for m&lt;2r and U1 for m&gt;2r. Full comparisons and the U1/U2 verification script remain below.</p>
<details><summary><strong>Mathematical Details: complete proof of 12.4</strong></summary>
<p>Because <img src="equations/inline-4a8978f0e6a4.svg" alt="L&gt;0" align="middle" />, U1 has lower bound <code>L/2</code>, while U2 has lower bound <img src="equations/inline-1b7fa53307a5.svg" alt="L(1-r/m)" align="middle" />.</p>
<p>- If <img src="equations/inline-9972b1fb36fa.svg" alt="m&lt;2r" align="middle" />, U2 has the lower bound and covers more values of <img src="equations/inline-043a718774c5.svg" alt="s" align="middle" />.</p>
<p>- If <img src="equations/inline-b1e2be734ef8.svg" alt="m&gt;2r" align="middle" />, U1 has the lower bound.</p>
<p>- If <img src="equations/inline-0a22281cc0f0.svg" alt="m=2r" align="middle" />, the bounds coincide.</p>
<p>- If <img src="equations/inline-c37023835b34.svg" alt="m\le r" align="middle" />, the U2 lower bound is nonpositive, so U2 automatically holds whenever <img src="equations/inline-d8422f41151f.svg" alt="0&lt;s&lt;k" align="middle" />.</p>
<p>Failure of both tests means that these two arguments do not decide the outcome; it does not establish oscillations or instability. Among the report's nine tests, U1–U4 and U7 include a uniqueness conclusion. U5, U6, U8 and U9 require a separate check of a unique simple feasible root, together with each row's other conditions. P13 uses the cycle-exclusion part of U9 with several equilibria; it does not infer global stability of one equilibrium from that part alone.</p>
<p>The <a href="verify_global_tests.py">symbolic verification</a> checks the U1 divergence, U2 mixed-term cancellation and full derivative, and U9 divergence exactly. The <a href="figures/global-convergence.py">bilingual plotting script</a> integrates in original time and checks the three endpoint errors and decrease of <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" />. The <a href="figures/global-convergence-values.json">example parameters and equilibrium values</a> are included for reproduction.</p>
</details>
</td>
</tr></tbody>
</table>


**Report correspondence:** [Group 2 Report v9](../references/report-v9/Report_Group2_v9.pdf), Theorem 3.3 and its nine sufficient tests (U1–U9). The right column expands U1 and U2 and compares their assumptions; the left column supplies the actual mathematical steps from the investigated sources.
