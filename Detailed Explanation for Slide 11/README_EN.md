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

**Literature workflow ↔ matching original-model calculation.** Follow the same numbered row horizontally. Open the right-hand mathematical details for each preserved derivation, exact coefficients and evidence.

### 11.1 Locate the double-zero eigenvalue

<table><thead><tr><th width="50%">Literature — theoretical procedure</th><th width="50%">Our model — exact analysis</th></tr></thead><tbody>
<tr><td><strong>1. Theory step</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>Kuznetsov §8.4 first requires a double-zero eigenvalue with a nonzero nilpotent Jacobian.</p></td><td><strong>1. Model step</strong><p>At (k,m)=(1,17/5), our equilibrium cubic has a double root X=1/5, and the Jacobian satisfies T=D=0, J≠0, J²=0.</p></td></tr>
<tr><td><strong>2. Theory step</strong><p>The degenerate root must be separated from other simple roots at the same parameter values.</p></td><td><strong>2. Model step</strong><p>The same cubic also has a simple root X=1/2, producing a separate high-density attracting equilibrium outside the low-density BT degeneracy.</p><details><summary><strong>Mathematical Details: 11.1 complete derivation</strong></summary>
<p>The prey per-capita growth rate and equilibrium polynomial for this family are</p>
<p><img src="equations/math-f941a3e5418b.svg" alt="Mathematical formula" /></p>
<p><img src="equations/math-6088b3e4101f.svg" alt="Mathematical formula" /></p>
<p>At <code>k=1,m=17/5</code>, exact factorisation gives</p>
<p><img src="equations/math-21d6c057c534.svg" alt="Mathematical formula" /></p>
<p>The predator nullcline</p>
<p><img src="equations/math-3e5bb824a2d8.svg" alt="Mathematical formula" /></p>
<p>then gives</p>
<p><img src="equations/math-9023ef621161.svg" alt="Mathematical formula" /></p>
<p>Both lie strictly in the positive quadrant. At a double root, P8 gives</p>
<p><img src="equations/math-f158abcfa8b8.svg" alt="Mathematical formula" /></p>
<p>Here <code>s=1/17</code> and hence <code>s+\beta/e=1/5</code>, making the trace zero at the lower double root. Substitution into the original Jacobian gives</p>
<p><img src="equations/math-006bbbfa7fc6.svg" alt="Mathematical formula" /></p>
<p>Both eigenvalues vanish, but the matrix itself is not zero: it has a length-two Jordan chain at eigenvalue zero. The P9 condition <code>\pm i\omega,\omega&gt;0</code> does not apply here.</p>
<p>More generally, for a candidate state (z,w), the double-root and zero-trace equations give</p>
<p><img src="equations/math-625fe715d9f9.svg" alt="Mathematical formula" /></p>
<p>These equations locate candidates. The next two nondegeneracy tests are needed to establish a regular BT point.</p>
</details></td></tr>
</tbody></table>

### 11.2 Are the essential quadratic terms nonzero?

<table><thead><tr><th width="50%">Literature — theoretical procedure</th><th width="50%">Our model — exact analysis</th></tr></thead><tbody>
<tr><td><strong>1. Theory step</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>Kuznetsov Theorem 8.4 adds quadratic nondegeneracy conditions to the double-zero spectrum, with coefficients defined relative to a particular normal-form convention.</p></td><td><strong>1. Model step</strong><p>In original time and local velocity coordinates u=x−z, v=F(x,y), we compute quadratic coefficients a₂₀=3 and b₁₁=−13/12 under the report's convention.</p></td></tr>
<tr><td><strong>2. Theory step</strong><p>One must check the nonzero quadratic combination under one consistent coordinate convention, not merely say that quadratic terms exist.</p></td><td><strong>2. Model step</strong><p>Our relevant nondegeneracy product is −13/4≠0; the coefficients come from the Taylor expansion of original F,G retained in the right-hand derivation.</p><details><summary><strong>Mathematical Details: 11.2 complete derivation</strong></summary>
<p>Write <code>F=g(x;k)-mxy/(\beta+y)</code> and <code>G=y(mx/(\beta+y)-d)</code>. Here e = 1. Since <code>F_y(E_B)=-5/12\ne0</code>, the pair</p>
<p><img src="equations/math-270af48d595c.svg" alt="Mathematical formula" /></p>
<p>is a valid local coordinate system. It uses position and velocity; time is unchanged. Invert the relation for y:</p>
<p><img src="equations/math-1590100c5494.svg" alt="Mathematical formula" /></p>
<p>The chain rule <code>\dot v=F_xF+F_yG</code> gives the exact formula</p>
<p><img src="equations/math-fc3c1b83b80c.svg" alt="Mathematical formula" /></p>
<p>Differentiate at <code>x=z=1/5,v=0,k=1,m=17/5</code>:</p>
<p><img src="equations/math-fd1d7bcc6f9f.svg" alt="Mathematical formula" /></p>
<p>At criticality the local field is therefore</p>
<p><img src="equations/math-598a672d4b77.svg" alt="Mathematical formula" /></p>
<p>The near-identity coordinate change</p>
<p><img src="equations/math-ab3ece1e1434.svg" alt="Mathematical formula" /></p>
<p>removes the quadratic <code>V^2</code> term and retains <code>\dot U=V</code>. The two essential quadratic coefficients remain 3 and <code>-13/12</code>. Thus <code>a_{20}b_{11}\ne0</code> holds. No original parameter is reset to one, and neither time nor these coefficients is normalized.</p>
<p><strong>Why is the critical equilibrium itself unstable?</strong> For positive u, consider the region between <code>v=u^{3/2}</code> and <code>v=2u^{3/2}</code>. On a boundary <code>v=cu^{3/2}</code>,</p>
<p><img src="equations/math-9ff65a001da5.svg" alt="Mathematical formula" /></p>
<p>The leading sign is positive at the lower boundary c = 1 and negative at the upper boundary c = 2. Sufficiently close to the origin these boundaries trap an outgoing region, where <code>\dot u=v\ge u^{3/2}&gt;0</code>. Trajectories in it eventually leave a fixed small neighbourhood. Such trajectories can start arbitrarily close to the origin, establishing instability.</p>
</details></td></tr>
</tbody></table>

### 11.3 Do k and m supply two independent unfolding directions?

<table><thead><tr><th width="50%">Literature — theoretical procedure</th><th width="50%">Our model — exact analysis</th></tr></thead><tbody>
<tr><td><strong>1. Theory step</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>BT has codimension two: the two physical parameters must independently unfold both critical normal-form directions, checked by a rank condition.</p></td><td><strong>1. Model step</strong><p>Using physical parameters (k,m), we differentiate the relevant constant and linear terms to obtain the unfolding matrix with determinant 271/1224≠0.</p></td></tr>
<tr><td><strong>2. Theory step</strong><p>The nonzero nilpotent Jacobian, valid quadratic coefficients, and full-rank two-parameter unfolding jointly justify a regular BT classification.</p></td><td><strong>2. Model step</strong><p>All three checks use the same original system, classifying (k,m)=(1,3.4) as a regular BT point rather than merely a visible curve intersection.</p><details><summary><strong>Mathematical Details: 11.3 complete derivation</strong></summary>
<p>Using the exact H at fixed reference position z = 1/5, define</p>
<p><img src="equations/math-c9da021064fe.svg" alt="Mathematical formula" /></p>
<p>After removing the quadratic <code>V^2</code> term and translating U to remove the linear displacement term, the first-order parts of the unfolding parameters are</p>
<p><img src="equations/math-89cf9d4e3601.svg" alt="Mathematical formula" /></p>
<p>The μ parameters are local combinations of original parameter displacements, not nondimensional variables. For this first-order parameter derivative, <code>a_{20},b_{11},c_{02}</code> are evaluated at criticality. At (k,m) = (1,17/5),</p>
<p><img src="equations/math-503f6d76e4c8.svg" alt="Mathematical formula" /></p>
<p>Thus these physical parameters independently control the local unfolding. An additional algebraic cross-check directly in original coordinates gives</p>
<p><img src="equations/math-9711c20f527c.svg" alt="Mathematical formula" /></p>
<p>This second determinant supports regularity of the critical equations; it does not replace the quadratic coefficient test. The complete chain is <strong>nonzero nilpotent linear part → two nonzero essential quadratic coefficients → full-rank two-parameter unfolding</strong>. Together these hypotheses permit the regular BT theorem.</p>
<p>That theorem describes nearby fold, Hopf and saddle-homoclinic curves meeting BT in their closures. The current figure plots the first two. It does not locate a particular distant homoclinic connection or count all global periodic orbits.</p>
<p><a href="verify_bt.py">verify_bt.py</a> constructs H from the original F and G and uses exact rational arithmetic to check the quadratic coefficients, unfolding matrix and both determinants.</p>
</details></td></tr>
</tbody></table>

### 11.4 Why are the curves tangent, and why does fold precede Hopf?

<table><thead><tr><th width="50%">Literature — theoretical procedure</th><th width="50%">Our model — exact analysis</th></tr></thead><tbody>
<tr><td><strong>1. Theory step</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>Two-parameter continuation separately solves Fold: P=P_X=0 and Hopf: P=0,T=0,D&gt;0; near BT the two curves have the same first-order tangent.</p></td><td><strong>1. Model step</strong><p>Solving our defining equations gives both curves slope dm/dk=3/5 at BT; the BT point itself has D=0 and is not an ordinary Hopf point.</p></td></tr>
<tr><td><strong>2. Theory step</strong><p>A vertical slice fixes k and varies m through a family of autonomous systems; it is not a trajectory in time.</p></td><td><strong>2. Model step</strong><p>At fixed k=0.98, increasing m first crosses a fold creating a low-density sink and saddle, then a Hopf crossing destabilizing the new sink.</p><details><summary><strong>Mathematical Details: 11.4 complete derivation</strong></summary>
<p>At BT, the polynomial derivatives are</p>
<p><img src="equations/math-9307058a1502.svg" alt="Mathematical formula" /></p>
<p>Both fold and zero-trace curves satisfy <code>P(X(k),k,m(k))=0</code>. Differentiating at criticality gives</p>
<p><img src="equations/math-6e78e6f379b9.svg" alt="Mathematical formula" /></p>
<p>The two parameter curves therefore share a tangent. Differentiating their respective second constraints gives</p>
<p><img src="equations/math-af11d7155a59.svg" alt="Mathematical formula" /></p>
<p>The total derivative of the determinant along the zero-trace curve is</p>
<p><img src="equations/math-9c0ce887085f.svg" alt="Mathematical formula" /></p>
<p>Hence the nearby k &lt; 1 side has D &gt; 0 and can be Hopf. The continuation of the zero-trace curve to k &gt; 1 has D &lt; 0 and is not Hopf. The plotted Hopf curve retains only the positive-determinant side.</p>
<p>At fixed k = 0.98, solving the original-parameter equations gives</p>
<p><img src="equations/math-4ef35dbc079c.svg" alt="Mathematical formula" /></p>
<p>Near the fold, <code>P_m=X&gt;0,P_{XX}&lt;0</code>, so the pair of roots exists on the larger-m side. The smaller root has <code>P_X&gt;0</code>, and the larger root has <code>P_X&lt;0</code>, making the latter a saddle. The smaller root initially has negative trace; it becomes positive at the subsequent Hopf crossing.</p>
<p>An independent calculation at the Hopf point of this finite slice gives</p>
<p><img src="equations/math-2a79134096aa.svg" alt="Mathematical formula" /></p>
<p><img src="equations/math-7b40930130e8.svg" alt="Mathematical formula" /></p>
<p>These values use original time and <code>q_1=1</code>, as on P9, but the derivatives are recomputed for this parameter family. Their signs independently confirm a nondegenerate crossing and a small attracting cycle just above this Hopf threshold. <a href="verify_bt_slice.py">verify_bt_slice.py</a> records the calculation. These decimals are numerical cross-checks; regularity at the BT point itself is established by the preceding exact calculations.</p>
<p>The traces and determinants were recomputed at every root for A, B and C; see the <a href="figures/bt-samples.json">sample data</a>. The two crossings thus change different things: equilibrium count first, stability of an existing equilibrium second.</p>
</details></td></tr>
</tbody></table>

### 11.5 Why does the separate high-density attractor persist?

<table><thead><tr><th width="50%">Literature — theoretical procedure</th><th width="50%">Our model — exact analysis</th></tr></thead><tbody>
<tr><td><strong>1. Theory step</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>Local BT theory governs the degenerate equilibrium; a separate hyperbolic equilibrium continues nearby by the implicit function theorem and spectral continuity.</p></td><td><strong>1. Model step</strong><p>At the BT parameters we independently check the high-density coexistence point X=1/2: T&lt;0,D&gt;0 makes it a sink.</p></td></tr>
<tr><td><strong>2. Theory step</strong><p>Fold/Hopf criticality of the low-density branch must not be transferred to a separate simple root.</p></td><td><strong>2. Model step</strong><p>Because the high-density root is separate and hyperbolic, its sink branch persists through the two events near k=0.98.</p><details><summary><strong>Mathematical Details: 11.5 complete derivation</strong></summary>
<p>At the BT parameter pair the other equilibrium is</p>
<p><img src="equations/math-5bd6d834abbf.svg" alt="Mathematical formula" /></p>
<p>Its original Jacobian gives</p>
<p><img src="equations/math-6d89077513cc.svg" alt="Mathematical formula" /></p>
<p>It is therefore a hyperbolic attracting focus. Moreover,</p>
<p><img src="equations/math-bb8aae47624d.svg" alt="Mathematical formula" /></p>
<p>The implicit function theorem continues this high-density branch smoothly with the parameters. Strictly negative trace and positive determinant persist locally; the actual A, B and C samples also verify those signs.</p>
<p>Consequently, fold and Hopf events at low density do not imply that all long-term behaviour is oscillatory or that the high-density equilibrium also loses stability. Several attracting states may coexist. P13–P14 examine how their basins make the initial condition relevant.</p>
<p><strong>Report correspondence and reproduction:</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">report PDF</a>, Theorem 3.3(vi) and Theorem 3.4(iv); <a href="../references/report-v9/Report_Group2_v9.tex">TeX source</a>, labels <code>bt:candidate</code>, <code>bt:rank</code>, <code>bt:exact-rank</code>. Exact checks are in <a href="verify_bt.py">verify_bt.py</a>, the finite slice check in <a href="verify_bt_slice.py">verify_bt_slice.py</a>, and bilingual figures and samples are generated by <a href="figures/bt-curves.py">bt-curves.py</a>.</p>
</details></td></tr>
</tbody></table>

