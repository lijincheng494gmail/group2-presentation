[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 08](../Detailed%20Explanation%20for%20Slide%2008/README_EN.md) · [Next: Slide 10](../Detailed%20Explanation%20for%20Slide%2010/README_EN.md)

# Slide 09 — How Increasing Consumption Produces Oscillations

> Increasing Consumption Destabilises Coexistence · Hopf Bifurcation

## 01 — Mathematical Questions

- If the coexistence equilibrium continues to exist, why can nearby populations change from settling down to sustained oscillation?
- How do we establish a Hopf bifurcation and determine whether the emerging periodic orbit attracts?
- What do the two rows of orange points mean, and which parameter family gives the two capacity thresholds mentioned on the slide?

**Distinguish three objects first.** An equilibrium is one state at which both population derivatives vanish. A periodic orbit is an entire repeating loop of population states. A bifurcation diagram shows equilibrium positions and selected features of periodic orbits across parameter values. Its horizontal axis is consumption m, not time.

## 02 — Main Results

Fix the original parameters $`(r,k,\alpha,\beta,e,d)=(1,1,10,6/25,1,2)`$ and vary only m. The critical parameter and equilibrium are

![Mathematical formula](equations/math-59d0708fbae6.svg)

| Position of m near the crossing | Motion near the equilibrium |
| --- | --- |
| Below 4.8 | Small perturbations decay; the coexistence equilibrium is a sink. |
| At 4.8 | The linear eigenvalues are purely imaginary; the nonlinear cubic term makes the point an attracting weak focus. |
| Slightly above 4.8 | The equilibrium is a source, surrounded by a small attracting periodic orbit. |

![Equilibrium branch and numerical periodic extrema along the consumption path](figures/hopf-consumption.svg)

**Reading the figure:** the blue curve gives equilibrium prey density: solid means attracting and dashed repelling. At a fixed m, the upper and lower orange points are the prey maximum and minimum on **one periodic orbit**. They are not two extra equilibria. They were obtained by integrating the original ODE; see the [plotting script](figures/hopf-consumption.py) and [extrema data](figures/hopf-consumption-data.csv).

At the critical point, our model satisfies

![Mathematical formula](equations/math-a3314e24cbe1.svg)

The trace crossing changes the equilibrium from attracting to repelling. The negative cubic coefficient makes the emerging orbit attracting. This is a **supercritical Hopf bifurcation** along this parameter direction. The small-cycle conclusion is local; it does not count every periodic orbit farther away.

## 03 — Literature & Mathematical Analysis

**Read horizontally across every matched step.** The left cell shows the documented theoretical operation; the right cell applies it to the original dimensional equations. The complete derivation remains expandable within its corresponding model cell.

### 9.1 Track the equilibrium before testing its linear eigenvalues

<table><thead><tr><th width="50%">Literature — actual mathematical steps</th><th width="50%">Our model — matching computation</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical procedure</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Hopf analysis continues the same simple coexistence equilibrium branch and tracks eigenvalues at that moving equilibrium.</p></td><td><strong>1. Our calculation</strong><p>Fix (r,k,α,β,e,d)=(1,1,10,6/25,1,2) and vary m; P(X;m)=0, Y=mX/2−6/25 give (X,Y)=(1/5,6/25) at m_H=24/5.</p></td></tr>
<tr><td><strong>2. Theoretical procedure</strong><p>The initial spectral test requires T=0,D&gt;0 and hence λ=±i√D; this is only the first Hopf test.</p></td><td><strong>2. Our calculation</strong><p>Our Jacobian gives T=0 and D=7/5&gt;0, so the eigenvalues are ±i√(7/5); crossing and cubic tests follow.</p><details><summary><strong>Mathematical Details: full model derivation 9.1</strong></summary>
<p>Write the original right-hand sides as F and G. We retain the original variables and time:</p>
<p><img src="equations/math-9cdad4ba1a19.svg" alt="Mathematical formula" /></p>
<p>At coexistence, the predator equation gives</p>
<p><img src="equations/math-4c41afeaa784.svg" alt="Mathematical formula" /></p>
<p>Substitution into the prey equation gives the cubic from P5:</p>
<p><img src="equations/math-2fedaff92476.svg" alt="Mathematical formula" /></p>
<p>Feasibility requires <code>s&lt;X&lt;1</code>, with <code>s=12/(25m)</code>. The endpoint signs are <code>P(s)=-sf(s)&lt;0&lt;P(1)=m(1-s)</code>. Moreover,</p>
<p><img src="equations/math-69050e6b4c49.svg" alt="Mathematical formula" /></p>
<p>Thus P is strictly increasing near m = 4.8 and has exactly one feasible simple root. This establishes a smooth equilibrium branch before differentiating its trace.</p>
<p>Substituting <code>m=24/5,X=1/5</code> gives P = 0 and <code>Y=6/25&gt;0</code>. The critical Jacobian is</p>
<p><img src="equations/math-a9b9839a2a56.svg" alt="Mathematical formula" /></p>
<p>Consequently,</p>
<p><img src="equations/math-ba0d4228d61e.svg" alt="Mathematical formula" /></p>
<p>This identifies a Hopf candidate. Transversality and the nonlinear coefficient still need separate verification.</p>
</details></td></tr>
</tbody></table>

### 9.2 Does the trace actually cross zero?

<table><thead><tr><th width="50%">Literature — actual mathematical steps</th><th width="50%">Our model — matching computation</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical procedure</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Transversality uses the total derivative dT(X(m),m)/dm along the moving equilibrium branch, not only the partial derivative at fixed state coordinates.</p></td><td><strong>1. Our calculation</strong><p>Implicit differentiation of P(X(m);m)=0 yields X′(m_H)=−1/7; the chain rule gives T̂′(m_H)=61/168&gt;0.</p></td></tr>
<tr><td><strong>2. Theoretical procedure</strong><p>For a two-dimensional complex pair, Re λ=T/2; the crossing speed is T̂′/2, whose positive sign means increasing m destabilizes the equilibrium.</p></td><td><strong>2. Our calculation</strong><p>Our d(Re λ)/dm=61/336&gt;0 matches the green equilibrium branch changing from solid to dashed at m=4.8.</p><details><summary><strong>Mathematical Details: full model derivation 9.2</strong></summary>
<p>Write the equilibrium trace as a function of two arguments:</p>
<p><img src="equations/math-10372cf8a3da.svg" alt="Mathematical formula" /></p>
<p>The quantity of interest is <code>\widehat T(m)=T_{\rm br}(X(m),m)</code>. Both m and the equilibrium coordinate X vary, so</p>
<p><img src="equations/math-0df14584abcd.svg" alt="Mathematical formula" /></p>
<p>Differentiate <code>P(X(m);m)=0</code>:</p>
<p><img src="equations/math-4dc6a17e5782.svg" alt="Mathematical formula" /></p>
<p>At criticality, the two partial derivatives are</p>
<p><img src="equations/math-a8b80ef09cf6.svg" alt="Mathematical formula" /></p>
<p>Hence</p>
<p><img src="equations/math-6c2e281ff085.svg" alt="Mathematical formula" /></p>
<p>Near the crossing the eigenvalues remain a complex-conjugate pair, with common real part <code>\widehat T/2</code>. The equilibrium therefore changes from sink to source as m increases through 4.8. Holding <code>X=1/5</code> fixed would give the negative partial derivative <code>-5/24</code> and the wrong crossing direction.</p>
<p><strong>Why is this the only feasible trace zero on the consumption path?</strong> Eliminate m using the equilibrium equation:</p>
<p><img src="equations/math-2008ac58d02e.svg" alt="Mathematical formula" /></p>
<p>Exact factorisation gives</p>
<p><img src="equations/math-807e376d54ea.svg" alt="Mathematical formula" /></p>
<p>A feasible trace zero must satisfy <code>0&lt;X&lt;x_p=9/20</code>, since <code>Xf'(X)=2f(X)/m&gt;0</code>. The cubic factor has discriminant <code>-214501937500&lt;0</code> and therefore one real root. Its endpoint signs place that root between 1 and 2. It has no zero in the required interval, leaving <code>X=1/5</code> as the only candidate.</p>
</details></td></tr>
</tbody></table>

### 9.3 How do nonlinear terms determine the orbit's stability?

<table><thead><tr><th width="50%">Literature — actual mathematical steps</th><th width="50%">Our model — matching computation</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical procedure</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Kuznetsov §5.4 computes the cubic Hopf coefficient from A,B,C,q,p,h₁₁,h₂₀ and G₂₁ under a specified normalization.</p></td><td><strong>1. Our calculation</strong><p>We differentiate F,G to second and third order, use q₁=1 and ⟨p,q⟩=1, and obtain c_H=Re(G₂₁)/2=−1525/168.</p></td></tr>
<tr><td><strong>2. Theoretical procedure</strong><p>c_H&lt;0 alone describes inward nonlinear amplitude drift at criticality; it must be combined with the crossing direction to classify supercritical Hopf.</p></td><td><strong>2. Our calculation</strong><p>Together with T̂′&gt;0, this implies a stable small limit cycle for m&gt;m_H; the full derivatives and verification remain in the right-hand expansion.</p><details><summary><strong>Mathematical Details: full model derivation 9.3</strong></summary>
<p>Translate locally by <code>\xi=(x-1/5,y-6/25)^{\mathsf T}</code> and write <code>\mathcal F=(F,G)^{\mathsf T}</code>. Its Taylor expansion is</p>
<p><img src="equations/math-af41eba69a99.svg" alt="Mathematical formula" /></p>
<p>The tensors <code>\mathcal B</code> and <code>\mathcal C</code> contain second and third derivatives; their definitions do not include the factors <code>1/2</code> and <code>1/6</code>. For example,</p>
<p><img src="equations/math-d222e6fe03b9.svg" alt="Mathematical formula" /></p>
<p>The second derivatives at this point are</p>
<p><img src="equations/math-9da084f95230.svg" alt="Mathematical formula" /></p>
<p>The nonzero third derivatives, with their symmetric permutations, are</p>
<p><img src="equations/math-945a8c81ef3a.svg" alt="Mathematical formula" /></p>
<p>For <code>\omega=\sqrt{7/5}</code>, choose</p>
<p><img src="equations/math-e73618d6fc1e.svg" alt="Mathematical formula" /></p>
<p>They satisfy <code>Aq=i\omega q</code>, <code>A^{\mathsf T}p=-i\omega p</code> and <code>\bar p^{\,T}q=1</code>, fixing the amplitude convention.</p>
<p>First compute the two vectors used to eliminate quadratic terms:</p>
<p><img src="equations/math-3bcb1c102e27.svg" alt="Mathematical formula" /></p>
<p>Then project the cubic term and quadratic corrections onto the critical mode:</p>
<p><img src="equations/math-729bd7bc99fc.svg" alt="Mathematical formula" /></p>
<p>The amplitude cubic coefficient in original time is therefore</p>
<p><img src="equations/math-a2d002adf627.svg" alt="Mathematical formula" /></p>
<p>Other conventions may use <code>\ell_1=c_H/\omega</code>, or <code>c_R=c_H/4</code> for a real amplitude <code>R=2\rho</code>. Their numerical values must not be mixed. Here time remains unchanged and <code>\rho=|w|</code>, with local expansion <code>\xi=wq+\bar w\bar q+O(|w|^2)</code>.</p>
<p>Run <code>python3 verify_hopf.py</code> to check the equilibrium, normalized eigenvectors, tensors, intermediate vectors and rational results. The script verifies the algebra; existence of a local periodic orbit follows from the Hopf theorem once its hypotheses have been checked.</p>
</details></td></tr>
</tbody></table>

### 9.4 Combine the tests to determine the cycle side and stability

<table><thead><tr><th width="50%">Literature — actual mathematical steps</th><th width="50%">Our model — matching computation</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical procedure</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Hopf amplitude normal form ρ̇=μρ+c_Hρ³+… gives ρ²≈−μ/c_H; differentiate the amplitude equation to check stability.</p></td><td><strong>1. Our calculation</strong><p>For m&gt;m_H, μ&gt;0 and c_H&lt;0; the former sink becomes a source while a stable small cycle appears.</p></td></tr>
<tr><td><strong>2. Theoretical procedure</strong><p>A numerical bifurcation plot must distinguish an equilibrium branch from the upper and lower extrema of a periodic orbit; they are different mathematical objects.</p></td><td><strong>2. Our calculation</strong><p>Orange circles mark the prey extrema of the same periodic orbit at a fixed m, not two new equilibria; the original trajectories and reproduction code remain available.</p><details><summary><strong>Mathematical Details: full model derivation 9.4</strong></summary>
<p>Set <code>\Delta m=m-m_H</code>. In original time the amplitude equation is</p>
<p><img src="equations/math-aeda97e73f2c.svg" alt="Mathematical formula" /></p>
<p>Zero amplitude represents the equilibrium; positive constant amplitude represents a periodic orbit. Setting the bracket to zero gives</p>
<p><img src="equations/math-cbe8cb49eb65.svg" alt="Mathematical formula" /></p>
<p>Thus this small positive-amplitude branch exists for <code>\Delta m&gt;0</code> sufficiently close to zero. Its radial derivative has leading term</p>
<p><img src="equations/math-2bdadfcb900d.svg" alt="Mathematical formula" /></p>
<p>An amplitude that is too large decreases, and one that is too small increases: this is attraction to the periodic orbit. Its period tends to</p>
<p><img src="equations/math-76012a22de77.svg" alt="Mathematical formula" /></p>
<p>At <code>\Delta m=0</code> the first effective radial term is <code>c_H\rho^3&lt;0</code>. The equilibrium is therefore a locally asymptotically stable weak focus. Zero linear real parts do not make it a centre.</p>
<p>Since <code>q_1=1</code>, the leading prey oscillation is <code>x-X(m)=2\rho\cos\phi+O(\rho^2)</code>. This explains why one orbit gives a pair of prey extrema in the bifurcation diagram. The figure computes extrema directly from the original ODE; it does not extend this local approximation to the distant orange points.</p>
<p><strong>Scope.</strong> The Hopf theorem establishes one local small-cycle branch. Separately, the report uses uniqueness, permanence and the Poincaré–Bendixson argument to prove that every nonstationary positive trajectory has a periodic limit for every <code>m&gt;24/5</code> on this consumption path. These statements still do not determine the total number of cycles, or identify every computed orbit with one globally continued branch.</p>
</details></td></tr>
</tbody></table>

### 9.5 The two capacity thresholds on the slide use another parameter path

<table><thead><tr><th width="50%">Literature — actual mathematical steps</th><th width="50%">Our model — matching computation</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical procedure</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>A one-parameter continuation fixes a parameter family; Hopf crossings from different families cannot be interpreted as one branch.</p></td><td><strong>1. Our calculation</strong><p>The main figure scans m; another family fixes (r,α,m,β,e,d)=(8/3,2,6,1,1,1) and scans k.</p></td></tr>
<tr><td><strong>2. Theoretical procedure</strong><p>Each Hopf candidate requires fresh T,D and crossing calculations for that family; the earlier c_H value must not be reused.</p></td><td><strong>2. Our calculation</strong><p>In the separate family, two Hopf crossings occur at k=2 and k≈2.51408, with parameter and spectral calculations expanded in the right cell.</p><details><summary><strong>Mathematical Details: full model derivation 9.5</strong></summary>
<p>For this different parameter family, solve the equilibrium equation for k:</p>
<p><img src="equations/math-f400ffedb230.svg" alt="Mathematical formula" /></p>
<p>The trace along that branch is</p>
<p><img src="equations/math-057c2f2e437c.svg" alt="Mathematical formula" /></p>
<p>Its positive zeros are <code>X_1=1/2</code> and <code>X_2=(9+\sqrt{241})/32</code>. Substitution yields</p>
<p><img src="equations/math-ae4a94ec5465.svg" alt="Mathematical formula" /></p>
<p>The report considers <code>19/10\le k\le13/5</code>. On this interval the discriminant of <code>P_X</code> is <code>128(8k^2-23k+2)/(9k^2)&lt;0</code> and its leading coefficient is positive. The equilibrium is therefore unique and simple, with <code>X'(k)&gt;0</code>. The factored trace makes it a source between the two crossings and a sink on the two outside portions of this interval.</p>
<p>The original-time test values are</p>
<p><img src="equations/math-3ad058f19372.svg" alt="Mathematical formula" /></p>
<p><img src="equations/math-a3c80d229f58.svg" alt="Mathematical formula" /></p>
<p>Small attracting periodic orbits therefore occur just above <code>k_1</code> and just below <code>k_2</code>. Both critical equilibria are attracting weak foci. These two local tests do not establish that the two cycle families connect globally, or exclude distant cycles after local stability returns.</p>
<p><strong>Report correspondence and reproduction:</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">report PDF</a>, Theorem 3.3(v) and Theorem 3.5(i)–(ii); <a href="../references/report-v9/Report_Group2_v9.tex">TeX source</a>, labels <code>hopf:total</code>, <code>hopf:tensor</code>, <code>hopf:shared</code>, <code>hopf:kvalues</code>. The exact verification is <a href="verify_hopf.py">verify_hopf.py</a>; numerical plotting settings are in the <a href="figures/hopf-consumption.py">figure script</a>.</p>
</details></td></tr>
</tbody></table>

