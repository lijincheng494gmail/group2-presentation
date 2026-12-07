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

**Read left-to-right by matching step.** The left cell states the analytical operation from the cited work; the right cell executes that operation in our original model. Expand the proof within the corresponding right cell.

### 12.1 From persistence to one long-term outcome

<table><thead><tr><th width="50%">Literature: actual mathematical steps</th><th width="50%">Our model: matched calculations</th></tr></thead><tbody>
<tr><td><strong>1. Literature method</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Ordinary Differential Equations and Dynamical Systems, §8.1</a></p><p>Teschl (2012), §8.1: Poincaré–Bendixson requires an eventually compact positive limit set before classifying possible asymptotic motions.</p></td><td><strong>1. Our derivation</strong><p>Use Slide 03 boundedness and uniform permanence: every strictly positive orbit has a nonempty compact omega-limit set in the interior.</p></td></tr>
<tr><td><strong>2. Literature method</strong><p>Next prove the target equilibrium is unique and locally attracting and rule out periodic orbits; otherwise a local sink cannot imply global convergence.</p></td><td><strong>2. Our derivation</strong><p>Check one simple feasible root of P(X)=0 in (s,k), then apply U1 or U2 to exclude alternative limit behavior and deduce convergence to E2.</p><details><summary><strong>Mathematical Details: complete proof of 12.1</strong></summary>
<p>The original system is</p>
<p><img src="equations/math-22cf12f0d3ca.svg" alt="Mathematical formula"/></p>
<p>Positive solutions remain positive, exist globally, and are ultimately bounded. The condition <code>s&lt;k</code> is equivalent to <code>emk&gt;d\beta</code>, so the <a href="../Detailed%20Explanation%20for%20Slide%2003/README_EN.md">permanence proof on P3</a> also supplies uniform positive lower bounds. Every positive trajectory therefore has a nonempty compact <code>\omega</code>-limit set wholly inside the positive quadrant. Its <code>\omega</code>-limit set consists of all states approached along sequences of times tending to infinity.</p>
<p>Suppose that the coexistence equilibrium <code>E_2</code> is unique and locally asymptotically stable, and no positive periodic orbit exists. For any positive initial state:</p>
<p>1. If the limit set contains <code>E_2</code>, the trajectory enters an attracting neighbourhood of <code>E_2</code> and converges to it.</p>
<p>2. If the limit set does not contain <code>E_2</code>, it contains no equilibrium at all. Poincaré–Bendixson then makes this compact limit set a periodic orbit, contradicting its exclusion.</p>
<p>Thus every positive solution converges to <code>E_2</code>. Its local stability supplies the stability part of global asymptotic stability in the positive quadrant.</p>
<p>“Unique equilibrium” and “no periodic orbit” are separate facts. A unique locally stable equilibrium alone does not exclude distant periodic orbits. Excluding periodic orbits alone does not exclude several attracting equilibria.</p>
</details></td></tr>
</tbody></table>

### 12.2 U1: exclude sustained oscillations using weighted divergence

<table><thead><tr><th width="50%">Literature: actual mathematical steps</th><th width="50%">Our model: matched calculations</th></tr></thead><tbody>
<tr><td><strong>1. Literature method</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Poincaré–Bendixson and Bendixson–Dulac framework</a></p><p>Bendixson–Dulac: choose a smooth positive multiplier B(x,y) and calculate the weighted divergence ∂x(BF)+∂y(BG) in the relevant simply connected domain.</p></td><td><strong>1. Our derivation</strong><p>Choose B=x⁻¹(y/β)^(κ−1), κ=2(rα/k)s²/d, for the original F and G, and differentiate the weighted vector field.</p></td></tr>
<tr><td><strong>2. Literature method</strong><p>A strict sign rules out closed periodic orbits; global attraction still requires boundedness, boundary control and the unique equilibrium.</p></td><td><strong>2. Our derivation</strong><p>For L=k−1/α, the divergence upper bound contains (rα/k)(L−2s). U1: s≥L/2 ensures strict negativity; combine with the other hypotheses.</p><details><summary><strong>Mathematical Details: complete proof of 12.2</strong></summary>
<p><strong>Step 1: establish a unique coexistence sink.</strong></p>
<p>A coexistence equilibrium satisfies</p>
<p><img src="equations/math-cc283f909763.svg" alt="Mathematical formula"/></p>
<p>On <code>(s,k)</code>, define</p>
<p><img src="equations/math-832bcce80288.svg" alt="Mathematical formula"/></p>
<p>Under U1, <code>s\ge x_p</code>, so <code>f'(x)\le0</code> throughout this interval. Consequently,</p>
<p><img src="equations/math-033e6a281769.svg" alt="Mathematical formula"/></p>
<p>Continuity and strict decrease give exactly one zero <code>X</code>. As <code>P(x)=-xh(x)</code>, at this root</p>
<p><img src="equations/math-18d6dc8faddb.svg" alt="Mathematical formula"/></p>
<p>The unique coexistence equilibrium is therefore a hyperbolic sink.</p>
<p><strong>Step 2: compute the weighted divergence.</strong></p>
<p>Write</p>
<p><img src="equations/math-e111eb58036c.svg" alt="Mathematical formula"/></p>
<p>These are auxiliary coefficients and a multiplier; model variables and time are unchanged. For every <code>\kappa&gt;0</code>, <code>B</code> is positive and smooth in the positive quadrant. Differentiation yields</p>
<p><img src="equations/math-1fcf4c31cc8f.svg" alt="Mathematical formula"/></p>
<p>Since <code>y&gt;0</code>,</p>
<p><img src="equations/math-bbeb1e5d3996.svg" alt="Mathematical formula"/></p>
<p>The arithmetic–geometric mean inequality gives</p>
<p><img src="equations/math-5504a4a9c3a2.svg" alt="Mathematical formula"/></p>
<p>After division by the positive factor <code>q</code>, the divergence is strictly below</p>
<p><img src="equations/math-c1ba7e4eefe9.svg" alt="Mathematical formula"/></p>
<p>Dividing by a positive factor is only a sign comparison, not a change of time. Using <code>em/\beta=d/s</code>, choose the minimising value</p>
<p><img src="equations/math-2b395c03b1b2.svg" alt="Mathematical formula"/></p>
<p>The resulting bound is</p>
<p><img src="equations/math-fe9a70883518.svg" alt="Mathematical formula"/></p>
<p>The actual weighted divergence is strictly negative everywhere. <strong>Equality in U1 is included:</strong> the earlier inequality involving <code>y&gt;0</code> remains strict.</p>
<p><strong>Step 3: why does negative divergence exclude a closed orbit?</strong></p>
<p>Suppose a positive periodic orbit encloses a region <code>A</code>. The positive quadrant is convex, so the enclosed region remains inside it and <code>B</code> has no singularity there. The vector field is tangent to the orbit, as is its positive multiple. Hence its outward flux is zero, whereas Green's theorem gives</p>
<p><img src="equations/math-4b144a32ce02.svg" alt="Mathematical formula"/></p>
<p>a contradiction. No positive periodic orbit exists. Combine this with the unique sink from Step 1 and the compact-limit-set argument in 12.1 to obtain convergence from every positive initial state.</p>
</details></td></tr>
</tbody></table>

### 12.3 U2: choose weights that cancel the mixed terms

<table><thead><tr><th width="50%">Literature: actual mathematical steps</th><th width="50%">Our model: matched calculations</th></tr></thead><tbody>
<tr><td><strong>1. Literature method</strong><p><a href="https://doi.org/10.1006/jmaa.2000.7343">Cantrell &amp; Cosner (2001), Dynamics of Predator–Prey Models with Beddington–DeAngelis Response</a></p><p>Cantrell–Cosner (2001) motivates a weighted relative-entropy Lyapunov approach: choose weights so predator–prey coupling terms cancel on differentiation.</p></td><td><strong>1. Our derivation</strong><p>For E2=(X,Y), take V=(x−X−X ln(x/X))+c(y−Y−Y ln(y/Y)), c=e(β+Y)/β, and cancel the mixed terms.</p></td></tr>
<tr><td><strong>2. Literature method</strong><p>A genuine global Lyapunov test requires V≥0, a unique zero, strict derivative negativity and invariant compact sublevel sets.</p></td><td><strong>2. Our derivation</strong><p>Substitute f(x)=r(1−x/k)(1+αx); U2: s≥(k−1/α)(1−r/m) makes V-dot strictly negative away from E2, yielding convergence.</p><details><summary><strong>Mathematical Details: complete proof of 12.3</strong></summary>
<p><strong>Step 1: U2 supplies a coexistence root with <code>X\ge L</code>.</strong></p>
<p>If <code>s\ge L</code>, every feasible root satisfies <code>X&gt;s\ge L</code>. If <code>s&lt;L</code>, use <code>f(L)=r</code> to obtain</p>
<p><img src="equations/math-4dc2f0cfc288.svg" alt="Mathematical formula"/></p>
<p>The intermediate value theorem gives <code>X\in[L,k)</code>. It is feasible because <code>L&gt;s</code>. Set <code>Y=emX/d-\beta&gt;0</code>. Uniqueness has not been assumed at this step.</p>
<p><strong>Step 2: construct a function with its only minimum at this equilibrium.</strong></p>
<p>Define</p>
<p><img src="equations/math-ee098b2c4829.svg" alt="Mathematical formula"/></p>
<p>As <code>H_v=1-v_*/v</code> and <code>H_{vv}=v_*/v^2&gt;0</code>, its unique minimum is zero at <code>v=v_*</code>. Also, <code>H\to\infty</code> as <code>v\to0^+</code> or <code>v\to\infty</code>.</p>
<p>Choose the positive weight</p>
<p><img src="equations/math-5ae040e4d086.svg" alt="Mathematical formula"/></p>
<p>Then <code>V\ge0</code>, with equality only at <code>(X,Y)</code>. Each finite sublevel <code>\{V\le V_0\}</code> is bounded and stays a positive distance from both coordinate axes.</p>
<p><strong>Step 3: why this particular weight?</strong></p>
<p>The equilibrium identities allow the difference forms</p>
<p><img src="equations/math-8a300cf5bf16.svg" alt="Mathematical formula"/></p>
<p>Differentiating along solutions,</p>
<p><img src="equations/math-40efa3cc159f.svg" alt="Mathematical formula"/></p>
<p>The terms involving <code>(x-X)(y-Y)</code> sum to</p>
<p><img src="equations/math-4b7f33cb1f25.svg" alt="Mathematical formula"/></p>
<p>precisely because <code>c=e(\beta+Y)/\beta</code>. Thus</p>
<p><img src="equations/math-14e8f67369a7.svg" alt="Mathematical formula"/></p>
<p><strong>Step 4: why does weak Allee growth require <code>X\ge L</code> here?</strong></p>
<p>Since <code>f(x)=r+bx-ax^2</code> with <code>b=aL</code>,</p>
<p><img src="equations/math-83d435307baf.svg" alt="Mathematical formula"/></p>
<p>The full derivative becomes</p>
<p><img src="equations/math-1028d5ff1156.svg" alt="Mathematical formula"/></p>
<p>In the positive quadrant, <code>X\ge L</code> ensures <code>x+X-L\ge x&gt;0</code>. Every other coefficient is strictly positive. Therefore</p>
<p><img src="equations/math-d28489fc6311.svg" alt="Mathematical formula"/></p>
<p><strong>Equality in U2 is also covered.</strong> Even if <code>X=L</code>, the factor in question remains <code>x&gt;0</code>.</p>
<p><strong>Step 5: uniqueness and global asymptotic stability.</strong></p>
<p>A second positive equilibrium would be a constant solution and would have <code>\dot V=0</code>, contradicting the unique zero above. Thus coexistence is unique. The sublevel through any positive initial state is compact and forward invariant. The strict Lyapunov criterion, or LaSalle's invariance principle, forces convergence to the only zero-derivative point. Positive definiteness of <code>V</code> near that point also supplies stability, giving global asymptotic stability.</p>
<p>The paper supplies the weighted-cancellation method. Our growth law, weight, parameter condition and derivative have all been substituted and verified here for this model.</p>
</details></td></tr>
</tbody></table>

### 12.4 Reading “two sufficient conditions” and “nine tests”

<table><thead><tr><th width="50%">Literature: actual mathematical steps</th><th width="50%">Our model: matched calculations</th></tr></thead><tbody>
<tr><td><strong>1. Literature method</strong><p><a href="../references/report-v9/Report_Group2_v9.pdf">Group 2 Report v9, Theorem 3.3 and nine sufficient tests</a></p><p>Global-stability criteria are sufficient tests under explicit assumptions: when one fails, that does not establish oscillation or instability.</p></td><td><strong>1. Our derivation</strong><p>The report supplies U1–U9. U1–U4 and U7 imply uniqueness; U5,U6,U8,U9 need a separate simple unique feasible root check.</p></td></tr>
<tr><td><strong>2. Literature method</strong><p>Compare the actual parameter inequalities rather than treating two named proof methods as interchangeable.</p></td><td><strong>2. Our derivation</strong><p>U1: s≥L/2; U2: s≥L(1−r/m). U2 is weaker for m&lt;2r and U1 for m&gt;2r. Full comparisons and the U1/U2 verification script remain below.</p><details><summary><strong>Mathematical Details: complete proof of 12.4</strong></summary>
<p>Because <code>L&gt;0</code>, U1 has lower bound <code>L/2</code>, while U2 has lower bound <code>L(1-r/m)</code>.</p>
<p>- If <code>m&lt;2r</code>, U2 has the lower bound and covers more values of <code>s</code>.</p>
<p>- If <code>m&gt;2r</code>, U1 has the lower bound.</p>
<p>- If <code>m=2r</code>, the bounds coincide.</p>
<p>- If <code>m\le r</code>, the U2 lower bound is nonpositive, so U2 automatically holds whenever <code>0&lt;s&lt;k</code>.</p>
<p>Failure of both tests means that these two arguments do not decide the outcome; it does not establish oscillations or instability. Among the report's nine tests, U1–U4 and U7 include a uniqueness conclusion. U5, U6, U8 and U9 require a separate check of a unique simple feasible root, together with each row's other conditions. P13 uses the cycle-exclusion part of U9 with several equilibria; it does not infer global stability of one equilibrium from that part alone.</p>
<p>The <a href="verify_global_tests.py">symbolic verification</a> checks the U1 divergence, U2 mixed-term cancellation and full derivative, and U9 divergence exactly. The <a href="figures/global-convergence.py">bilingual plotting script</a> integrates in original time and checks the three endpoint errors and decrease of <code>V</code>. The <a href="figures/global-convergence-values.json">example parameters and equilibrium values</a> are included for reproduction.</p>
</details></td></tr>
</tbody></table>

