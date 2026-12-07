[Back to contents](../README_EN.md) · [中文](README.md) · **English**

[Previous：Slide 07](../Detailed%20Explanation%20for%20Slide%2007/README_EN.md) · [Next：Slide 09](../Detailed%20Explanation%20for%20Slide%2009/README_EN.md)

# Slide 08 — When Linearisation Is Insufficient

> Nonhyperbolic Equilibria and the Nonlinear Terms

At fixed critical parameters, examine nonlinear behaviour in directions with zero real part. P9 then studies the creation of small periodic orbits as a parameter varies.

## 01 — Mathematical Questions

- What remains undecided when an eigenvalue has zero real part?
- Which nonlinear terms matter for double roots, triple roots and imaginary eigenvalues?
- How do centre-manifold and normal-form methods produce reproducible coefficients and stability conclusions for this model?

## 02 — Main Results

### Why is another step needed?

Linear terms cannot decide attraction or repulsion in the critical directions. The cases to examine are:

| Critical case | Linear information | Next calculation |
| --- | --- | --- |
| Repeated root: $`D=0`$ | Eigenvalues $`0,T`$ | Nonlinear terms in the zero-eigenvalue direction |
| Simple root: $`T=0,\ D\gt 0`$ | Eigenvalues $`\pm i\sqrt D`$ | Growth or decay of the oscillation amplitude |

If another eigenvalue is already positive, **linearisation already proves instability**. Nonlinear analysis also describes the critical direction.

### What does our model give?

**Repeated root.** Let $`z`$ be the coexistence prey coordinate and $`s=d\beta/(em)`$.

- Every double equilibrium is unstable.
- A triple equilibrium is locally asymptotically stable for $`z\ge s+\beta/e`$ and repelling for $`z\lt s+\beta/e`$.
- Equality gives two zero eigenvalues and needs a separate nonlinear argument.

**Purely imaginary eigenvalues.** The normal form gives an amplitude equation in the original time:

![\dot\rho=c_H\rho^3+o(\rho^3).](equations/math-4a259899bb3c.svg)

For $`c_H\lt 0`$, small amplitudes decay; for $`c_H\gt 0`$, they grow; for $`c_H=0`$, examine higher-order terms. Here $`\rho`$ is a local oscillation amplitude, not a population density.

## 03 — Literature & Mathematical Analysis

Each step pairs the work we reviewed with its application to our equations. The calculation beneath that step includes the intermediate reasoning and all assumptions. General references provide methods; the model-specific conclusions are established by the calculations and the linked group report.

### 8.1 · The centre manifold at a repeated root

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Kuznetsov (1998), Chapter 5: *Bifurcations of Equilibria and Periodic Orbits in n-Dimensional Dynamical Systems*](https://doi.org/10.1007/978-0-387-22710-8_5)<br><br>Sections 5.1 and 5.4 identify the centre direction and compute the first effective nonlinear coefficient through the invariance equation. | For T≠0, use u=x−z and w=F(x,y) to obtain u̇=[dθpℓ/T]uℓ+higher terms. A quadratic term repels on one side; the cubic case follows the sign of T. |

<details>
<summary><strong>Mathematical Details: 8.1 From P7 to the centre equation at a repeated root</strong></summary>

#### Model and notation

![\begin{aligned} \dot x&=F(x,y)=xf(x)-\frac{mxy}{\beta+y},\\ \dot y&=G(x,y)=y\left(\frac{emx}{\beta+y}-d\right),\\ f(x)&=r(1-x/k)(1+\alpha x). \end{aligned}](equations/math-22cf12f0d3ca.svg)

All parameters are positive. From P5, coexistence equilibria satisfy

![P(X)=mX-\frac{d\beta}{e}-Xf(X)=0, \qquad Y=\frac{emX}{d}-\beta, \qquad s<X<k.](equations/math-10bc3ddf8ba3.svg)

At the repeated root write $`X=z`$ and $`\theta=1-s/z\gt 0`$. P7 gives

![T=zf'(z)-d\theta, \qquad D=d\theta P'(z).](equations/math-af6384277b12.svg)

The conditions $`P(z)=P'(z)=0`$ imply

![m-f(z)=\frac{d\beta}{ez}, \qquad P'(z)=m-f(z)-zf'(z)=0.](equations/math-6616bd208503.svg)

Therefore,

![z^2f'(z)=\frac{d\beta}{e}, \qquad \boxed{T=\frac d z\left(s+\frac\beta e-z\right),\quad D=0.}](equations/math-f323bf894b8d.svg)

The characteristic equation is $`\lambda(\lambda-T)=0`$. **The following one-dimensional reduction requires $`T\ne0`$**: one direction has a zero eigenvalue, while the other remains controlled by a nonzero eigenvalue. This is the centre-manifold setting of Kuznetsov's Chapter 5.

#### Why choose these local coordinates?

Define

![u=x-z,\qquad w=F(x,y).](equations/math-34492cfb75ee.svg)

Since

![F_y=-\frac{m\beta x}{(\beta+y)^2}<0,](equations/math-ff485e8250a8.svg)

the transformation is locally invertible near the coexistence point. Its first equation is simply $`\dot u=w`$. This is a local coordinate change; time is unchanged.

Write $`\dot w=\Phi(u,w)`$. On $`w=0`$, the prey nullcline is

![Y_F(x)=\frac{\beta f(x)}{m-f(x)}.](equations/math-306967d93590.svg)

The chain rule gives $`\dot w=F_xF+F_yG`$, hence

![\Phi(u,0)=-q_{\mathrm{loc}}(z+u)P(z+u),](equations/math-3061791796d1.svg)

![q_{\mathrm{loc}}(x)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}, \qquad q_{\mathrm{loc}}(z)=d\theta>0.](equations/math-99f2196ba133.svg)

The transformed linear matrix is

![\begin{pmatrix}0&1\\0&T\end{pmatrix},](equations/math-fc33a77f03f2.svg)

so $`\Phi_w(0,0)=T`$.

#### Match coefficients on the centre manifold

For multiplicity $`\ell=2`$ or $`3`$, write

![P(z+u)=p_\ell u^\ell+O(u^{\ell+1}), \qquad p_\ell\ne0.](equations/math-51ed406a62bd.svg)

Take a centre manifold $`w=h(u)`$ with $`h(0)=h'(0)=0`$. Invariance requires

![h'(u)h(u)=\Phi(u,h(u)).](equations/math-c5bd5a243178.svg)

For $`\ell=3`$, the quadratic coefficient equation first gives $`T h_2=0`$, so $`h_2=0`$. For either multiplicity, we can then write $`h(u)=a_\ell u^\ell+O(u^{\ell+1})`$. The left side begins at order $`2\ell-1\gt \ell`$, while the coefficient of $`u^\ell`$ on the right is

![T a_\ell-d\theta p_\ell.](equations/math-4740384482df.svg)

Setting it to zero gives Eq. (3.28) of report v9:

![\boxed{\dot u=\frac{d\theta p_\ell}{T}u^\ell+O(u^{\ell+1}).}](equations/math-15dee30ffe95.svg)

#### How does the leading term determine stability?

**Double root:** $`p_2=P''(z)/2\ne0`$. The leading reduced term is $`a_2u^2`$. If $`a_2\gt 0`$, sufficiently small nonzero $`u`$ moves towards larger values: one side approaches zero and the other moves away. If $`a_2\lt 0`$, the sides are reversed. The escaping side rules out Lyapunov stability.

**Triple root:** the leading polynomial coefficient is

![p_3=\frac{r\alpha}{k}>0.](equations/math-02deb6e465c1.svg)

For $`T\lt 0`$, the centre equation has the form $`\dot u=-c u^3+\cdots`$ with $`c\gt 0`$, so both sides approach zero. The transverse eigenvalue is also negative, giving local asymptotic stability. For $`T\gt 0`$, the reduced equation is $`\dot u=c u^3+\cdots`$ and both centre sides repel; the transverse direction also repels.

The trace formula identifies these cases with $`z\gt s+\beta/e`$ and $`z\lt s+\beta/e`$. **Equality cannot be substituted into a formula containing $`1/T`$**; Section 8.5 treats it separately.

Source: report v9, Theorem 3.3(ii), Eqs. (3.14), (3.28), and their proof.

</details>

### 8.2 · Amplitude at an imaginary-eigenvalue point

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Kuznetsov (1998), Chapter 3: *One-Parameter Bifurcations of Equilibria*](https://doi.org/10.1007/978-0-387-22710-8_3)<br><br>Sections 3.4–3.5 separate rotation from amplitude change. Nonlinear stability at criticality and bifurcation along a parameter path require distinct checks. | At fixed critical parameters study ρ̇=cHρ³+higher terms; then include the total trace derivative on the moving branch for the extra nondegenerate Hopf conditions. |

<details>
<summary><strong>Mathematical Details: 8.2 Why imaginary eigenvalues do not yet imply sustained oscillations</strong></summary>

When $`T=0,D\gt 0`$, the eigenvalues are $`\pm i\omega`$, where $`\omega=\sqrt D\gt 0`$. Small perturbations rotate in the linear system, with no linear growth or decay.

The original system also contains quadratic, cubic and higher-order terms. After a local normal-form transformation, let $`w_H`$ be the complex oscillation coordinate and $`\rho=|w_H|`$. At the critical parameter,

![\dot\rho=c_H\rho^3+O(\rho^5), \qquad \dot\varphi=\omega+O(\rho^2).](equations/math-f279bfe93be0.svg)

The original model is analytic near a positive equilibrium, so the required finite-order normal-form transformations are available. The weaker expression in the main text, $`\dot\rho=c_H\rho^3+o(\rho^3)`$, already suffices when $`c_H\ne0`$.

These equations answer separate questions: $`\varphi`$ describes rotation, and $`\rho`$ describes approach to or departure from the equilibrium. **Rotation does not imply constant amplitude.**

For the cubic truncation $`\dot\rho=c_H\rho^3`$, separation of variables gives

![\frac{1}{\rho(t)^2}=\frac{1}{\rho_0^2}-2c_H t.](equations/math-ffe43ca975c2.svg)

- For $`c_H\lt 0`$, the amplitude decays slowly to zero: the critical equilibrium is an attracting weak focus.
- For $`c_H\gt 0`$, small amplitudes grow: it is a repelling weak focus. The truncated equation is only a local explanation; its apparent finite-time blow-up is not a conclusion about the original populations.
- For $`c_H=0`$, the cubic term gives no decision. Fifth- or higher-order terms may be needed; vanishing $`c_H`$ does not establish a centre.

Our system has two dimensions. At an imaginary pair, its centre space is already the whole plane. We therefore use a **planar normal form**, without reducing the state space to one dimension. The amplitude equation extracts the radial behaviour.

#### Connection to P9

P8 fixes the critical parameter. If a parameter $`\lambda`$ is then varied, calculate along the moving equilibrium

![\sigma_\lambda=\frac12\widehat T'(\lambda_H), \qquad \Delta\lambda=\lambda-\lambda_H.](equations/math-61c4593d2617.svg)

The original-time amplitude equation becomes

![\dot\rho=\rho\left\[\sigma_\lambda\Delta\lambda+c_H\rho^2 +O\!\left((\Delta\lambda)^2+|\Delta\lambda|\rho^2+\rho^4\right)\right\].](equations/math-bf2736bcb9f1.svg)

For a feasible equilibrium with $`D\gt 0`$, a nondegenerate Hopf conclusion also requires $`\sigma_\lambda\ne0`$ and $`c_H\ne0`$. Small periodic orbits occur on the side where

![\rho^2=-\frac{\sigma_\lambda\Delta\lambda}{c_H}+o(|\Delta\lambda|)>0.](equations/math-64ca98cf5467.svg)

Thus an imaginary eigenvalue pair, an attracting critical weak focus, and a Hopf bifurcation along a chosen parameter are related statements with distinct conditions to check.

Sources: report v9, Theorem 3.3(i), (v), Eqs. (3.31)–(3.33); Kuznetsov (1998), §§3.4–3.5.

</details>

### 8.3 · Map the reference formulas into computations

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Kuznetsov (1998), Chapter 5: *Bifurcations of Equilibria and Periodic Orbits in n-Dimensional Dynamical Systems*](https://doi.org/10.1007/978-0-387-22710-8_5)<br><br>Section 5.4.2 uses derivative tensors and eigenvectors. Fix the inner-product, eigenvector and amplitude conventions before applying its formula. | Define A, B and C; solve for q, p, h11 and h20, then compute G21. Retain original time and cH=Re(G21)/2, explaining its relation to the first Lyapunov coefficient. |

<details>
<summary><strong>Mathematical Details: 8.3 Kuznetsov's framework: from the original equations to a coefficient</strong></summary>

#### Reference-to-model correspondence

The reference is **Y. A. Kuznetsov, *Elements of Applied Bifurcation Theory*, 2nd edition, Springer, 1998**. Its general system notation does not contain our particular parameters $`r,k,\alpha,m,\beta,e,d`$.

| Reading location | Use in this page |
| --- | --- |
| §5.1.1, from p. 152 | Identify the centre space; Section 8.1 has one zero eigenvalue and $`T\ne0`$ |
| §5.4, from p. 165 | Expand the invariance equation, here $`h'h=\Phi(u,h)`$ |
| §§3.4–3.5, pp. 86–103 | Interpret amplitudes and critical stability through normal forms |
| §5.4.2, Eq. (5.62), p. 178 | Compute the Hopf coefficient using second and third derivatives |

Page and section numbers refer to the **1998 second edition**; see [Springer's official contents](https://link.springer.com/content/pdf/bfm:978-0-387-22710-8/1). The specific return-map calculation for a triple double-zero point comes from our report and Section 8.5. Merely citing the centre-manifold theorem does not perform that calculation.

#### Step 1: translate to the critical equilibrium

Let $`E=(X,Y)`$ be a coexistence equilibrium with $`T=0,D\gt 0`$ and set $`\xi=(x-X,y-Y)^{\mathsf T}`$. Write the original vector field as $`\mathcal F=(F,G)^{\mathsf T}`$ and expand at $`E`$:

![\dot\xi=A\xi+\frac12\mathcal B(\xi,\xi) +\frac16\mathcal C(\xi,\xi,\xi)+O(\|\xi\|^4), \qquad A=J(E).](equations/math-6bab50b49eea.svg)

The multilinear forms $`\mathcal B,\mathcal C`$ contain derivatives of the original equations:

![\mathcal B_i(a,b)=\sum_{j,k=1}^{2} \frac{\partial^2\mathcal F_i}{\partial\xi_j\partial\xi_k}(E)a_jb_k,](equations/math-df3de2df28fc.svg)

![\mathcal C_i(a,b,c)=\sum_{j,k,l=1}^{2} \frac{\partial^3\mathcal F_i}{\partial\xi_j\partial\xi_k\partial\xi_l}(E)a_jb_kc_l.](equations/math-aae4a63e9659.svg)

The factors $`1/2`$ and $`1/6`$ are already outside the Taylor terms. Do not insert them again into the derivative tensors.

#### Step 2: fix the eigenvector normalization

With $`\omega=\sqrt D`$, solve

![Aq=i\omega q,\qquad A^{\mathsf T}p=-i\omega p, \qquad \bar p^{\mathsf T}q=1.](equations/math-d74006602dc2.svg)

The report also fixes $`q_1=1`$. Since $`A_{12}\ne0`$ at coexistence, a critical eigenvector cannot have a zero first component, so this choice is possible. The complex inner product is $`\langle p,v\rangle=\bar p^{\mathsf T}v`$.

#### Step 3: calculate quadratic corrections, then the cubic coefficient

Define

![h_{11}=-A^{-1}\mathcal B(q,\bar q), \qquad h_{20}=(2i\omega I-A)^{-1}\mathcal B(q,q).](equations/math-588fba8e3bc4.svg)

Both inverses exist because the eigenvalues of $`A`$ are $`\pm i\omega`$ with $`\omega\gt 0`$. Then

![\begin{aligned} G_{21}=\big\langle p,\;&\mathcal C(q,q,\bar q) +2\mathcal B(q,h_{11})\\ &+\mathcal B(\bar q,h_{20})\big\rangle. \end{aligned}](equations/math-d7c04abbe729.svg)

This separates the three tensor contributions in the book's Eq. (5.62), making each calculation traceable.

#### Step 4: retain the original time and a fixed amplitude convention

This page uses

![\boxed{c_H=\frac12\operatorname{Re}G_{21},\qquad \rho=|w_H|.}](equations/math-d66c2e6f8c2b.svg)

The first Lyapunov coefficient in Kuznetsov's Eq. (5.62) satisfies

![\ell_1=\frac{1}{2\omega}\operatorname{Re}G_{21} =\frac{c_H}{\omega}.](equations/math-92463e5df041.svg)

For the real amplitude $`R=2\rho`$, the cubic coefficient would be $`c_R=c_H/4`$. These coefficients can have **different numerical values with the same sign**. We keep the original time and the report's $`c_H`$. Comparisons with other references or software must also check the eigenvector, amplitude and time conventions.

Section 8.4 substitutes an exact parameter example into these steps.

</details>

### 8.4 · Substitute a complete critical example

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>Theorem 3.5(i) gives the same Hopf point as P9. Substituting its original parameters turns the general formula into a model-specific coefficient. | At (X,Y)=(1/5,6/25), list eigenvectors, second and third derivatives and intermediate vectors, obtaining cH=−1525/168 exactly with a SymPy check. |

<details>
<summary><strong>Mathematical Details: 8.4 Worked example: calculating a negative amplitude coefficient</strong></summary>

Take the parameters of Theorem 3.5(i) in report v9:

![(r,k,\alpha,m,\beta,e,d) =\left(1,1,10,\frac{24}{5},\frac6{25},1,2\right).](equations/math-687e72a851d7.svg)

The coexistence point is $`E=(1/5,6/25)`$. Substitution in the original equations gives $`F(E)=G(E)=0`$, and

![A=\begin{pmatrix}1&-1\\12/5&-1\end{pmatrix}, \qquad T=0, \qquad D=\frac75, \qquad \omega=\frac{\sqrt{35}}5.](equations/math-28c392ccb5dc.svg)

#### 1. Eigenvectors

One choice satisfying the conventions of Section 8.3 is

![q=\begin{pmatrix}1\\1-i\omega\end{pmatrix}, \qquad p=\begin{pmatrix}\frac12+\frac{i}{2\omega}\\-\frac{i}{2\omega}\end{pmatrix}.](equations/math-ec8266acd727.svg)

Direct multiplication verifies $`Aq=i\omega q`$, $`A^{\mathsf T}p=-i\omega p`$ and $`\bar p^{\mathsf T}q=1`$.

#### 2. Second and third derivatives

All derivatives below are evaluated at $`E`$.

| Component | Second derivatives: $`xx`$ | $`xy`$ | $`yy`$ |
| --- | ---: | ---: | ---: |
| $`F`$ | $`6`$ | $`-5`$ | $`25/6`$ |
| $`G`$ | $`0`$ | $`5`$ | $`-25/6`$ |

| Component | Third derivatives: $`xxx`$ | $`xxy`$ | $`xyy`$ | $`yyy`$ |
| --- | ---: | ---: | ---: | ---: |
| $`F`$ | $`-60`$ | $`0`$ | $`125/6`$ | $`-625/24`$ |
| $`G`$ | $`0`$ | $`0`$ | $`-125/6`$ | $`625/24`$ |

Mixed partial derivatives are symmetric. For example,

![\mathcal B_F(a,b) =6a_1b_1-5(a_1b_2+a_2b_1)+\frac{25}{6}a_2b_2.](equations/math-8223924e5945.svg)

Assemble the other tensor components from the tables in the same way.

#### 3. Quadratic corrections

Substituting the matrix and tensors gives

![h_{11}=\begin{pmatrix}30/7\\72/7\end{pmatrix},](equations/math-94d6bfdda806.svg)

![h_{20}=\frac1{21} \begin{pmatrix}110+8i\sqrt{35}\\103-29i\sqrt{35}\end{pmatrix}.](equations/math-821f7a8f166b.svg)

#### 4. Cubic coefficient and conclusion

Insert these two vectors into the three tensor terms of Section 8.3:

![G_{21}=-\frac{1525}{84}-i\frac{1513\sqrt{35}}{588}.](equations/math-684f84c870fd.svg)

Therefore,

![\boxed{c_H=-\frac{1525}{168}<0.}](equations/math-2b9fd6802788.svg)

The eigenvalues are purely imaginary, but the nonlinear amplitude decays. Thus **at this fixed critical parameter, the equilibrium is a locally asymptotically stable weak focus**. The parameter-dependent periodic-orbit conclusion additionally needs P9's transversality check.

#### Reproduce the calculation

[verify_nonlinear_terms.py](verify_nonlinear_terms.py) differentiates the original $`F,G`$ automatically and uses exact rational numbers and radicals. It checks the eigenvectors, $`h_{11}`$, $`h_{20}`$, $`G_{21}`$ and $`c_H`$. With SymPy installed, run from this directory:

```bash
python verify_nonlinear_terms.py
```

The same script verifies the weighted identity of Section 8.5. These algebra checks reproduce the coefficients. The local dynamical conclusions also use the invariant-manifold, normal-form and return-map arguments explained here.

</details>

### 8.5 · Handle two zero eigenvalues separately

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>The proof of Theorem 3.3(ii) supplies the outgoing-sector and nilpotent-focus return arguments. This step needs actual higher-order expansions. | For a double root, construct an outgoing wedge. For a triple root, verify a divergence identity and contraction of each return, covering equality z=s+β/e. |

<details>
<summary><strong>Mathematical Details: 8.5 completing the proof when both eigenvalues are zero</strong></summary>

Here $`D=T=0`$. Since $`F_y(E)\ne0`$, the Jacobian is a nonzero nilpotent matrix: two zero eigenvalues do not mean that the matrix itself vanishes. The formula dividing by $`T`$ in Section 8.1 is unavailable.

#### A. Double root: construct an outgoing sector

Continue with $`u=x-z,w=F(x,y)`$. Then

![\dot u=w, \qquad \dot w=b_2u^2+O(|u|^3+|uw|+w^2),](equations/math-a6fb862301d1.svg)

![b_2=-\frac{d\theta P''(z)}2\ne0.](equations/math-9b4067d4d08f.svg)

If necessary reflect both coordinates, $`(u,w)\mapsto(-u,-w)`$, to obtain $`b_2\gt 0`$ while retaining $`\dot u=w`$. On $`w=c u^{3/2}`$ with $`u\gt 0`$, calculate

![\frac{d}{dt}\left(w-c u^{3/2}\right) =\left(b_2-\frac32c^2\right)u^2+o(u^2).](equations/math-b77fd85e42cb.svg)

Choose

![0<c_-<\sqrt{2b_2/3}<c_+.](equations/math-84bf06e94429.svg)

At the lower boundary $`w=c_-u^{3/2}`$ the field points above it; at the upper boundary $`w=c_+u^{3/2}`$ it points below it. The two curves trap a narrow outgoing wedge locally. Within it, $`\dot u\ge c_-u^{3/2}\gt 0`$, so initial states arbitrarily close to the origin eventually leave a fixed small neighbourhood.

This proves instability of the double-root, double-zero equilibrium. Together with Section 8.1, it covers every double coexistence equilibrium.

#### B. Triple root: identify the necessary nonlinear terms

Set

![\zeta=\frac{s}{z},\qquad 0<\zeta<\frac13.](equations/math-23aa02ea0754.svg)

This is a parameter ratio used in the proof, without replacing the original variables or time. Comparing coefficients in $`P(x)=a_f(x-z)^3`$ and using $`T=0`$ gives

![\begin{aligned} a_f&=\frac{m\zeta}{z^2},\qquad r=m(1-3\zeta),\\ \frac\beta e&=z(1-\zeta),\qquad d=\frac{m\zeta}{1-\zeta}. \end{aligned}](equations/math-db8a0c40c50c.svg)

![f(z+u)=m(1-\zeta)+\frac{m\zeta}{z}u-\frac{m\zeta}{z^2}u^2.](equations/math-f67aa58b02ad.svg)

In particular, $`r\gt 0`$ supplies the bound $`\zeta\lt 1/3`$.

To reproduce the expansion, write $`x=z+u`$ and $`H=f(x)-w/x`$. The identity $`w=F(x,y)`$ gives $`y=\beta H/(m-H)`$, hence

![\Phi(u,w)=\left(xf'(x)+\frac wx\right)w -\frac{xH(m-H)}m\left(\frac{ex(m-H)}\beta-d\right).](equations/math-5c95af263b10.svg)

Assign weights $`1,2`$ to $`u,w`$. Write $`O_{\mathrm w}(n)`$ for terms of weighted degree at least $`n`$. Then

![\dot w=-Au^3+Buw+\Phi_4(u,w)+O_{\mathrm w}(5),](equations/math-1c007bc3b980.svg)

![A=\frac{m^2\zeta^2}{z^2}, \qquad B=-\frac{m\zeta}{z(1-\zeta)},](equations/math-14aa886581d1.svg)

![\Phi_4=\frac{\zeta}{z^3(1-\zeta)} \left\[-m^2\zeta^2u^4+mz(3\zeta-2)u^2w+z^2w^2\right\].](equations/math-1664d52e2e5b.svg)

Weights only organize Taylor terms; physical time has not been nondimensionalised.

#### C. An explicit auxiliary identity

Since $`B^2/A=1/(1-\zeta)^2\lt 9/4\lt 8`$, the weighted quartic form below is positive definite:

![\begin{aligned} Q&=w^2-\frac B2u^2w+\frac A2u^4\\ &=\left(w-\frac B4u^2\right)^2 +\frac{8A-B^2}{16}u^4. \end{aligned}](equations/math-baf28ad0fb39.svg)

Take $`V=Q+\eta_5u^5+\eta_{31}u^3w`$. To make the calculation explicit, set $`L=25\zeta^2-50\zeta+22`$ and choose

![\eta_5=\frac{m^2\zeta^2(30\zeta^3-57\zeta^2+21\zeta+2)} {2z^3(1-\zeta)L},](equations/math-a71e5bba2312.svg)

![\eta_{31}=\frac{m\zeta(60\zeta^4-213\zeta^3+280\zeta^2-164\zeta+36)} {2z^2(1-\zeta)^2L}.](equations/math-302cb01d1736.svg)

For $`\mathcal X=(w,\Phi)`$, let $`\mathcal XV`$ denote differentiation along the field. Substitution and coefficient matching yield

![\mathcal XV-(\operatorname{div}\mathcal X)V =\Lambda u^2Q+O_{\mathrm w}(7),](equations/math-0a4dfb07f865.svg)

![\boxed{\Lambda=\frac{m\zeta(15\zeta^2-27\zeta+10)}{z^2L}>0.}](equations/math-af23433d286c.svg)

On $`0\lt \zeta\lt 1/3`$, both relevant quadratic polynomials decrease, and at $`1/3`$ they remain $`8/3`$ and $`73/9`$. The numerator and denominator are therefore positive. The [verification script](verify_nonlinear_terms.py) checks exact cancellation at weight five and the identity $`\Lambda u^2Q`$ at weight six.

**This does not assert that $`\dot V\lt 0`$.** The identity includes the divergence and determines contraction over a complete return.

#### D. From the identity to return contraction

Write

![u=R\cos\varphi,\qquad w=\sqrt A\,R^2\sin\varphi.](equations/math-108c60b6e6ff.svg)

Set $`C=\cos\varphi,S=\sin\varphi`$. Differentiating these coordinate expressions and substituting the leading field gives

![\frac{\dot\varphi}{R} =\frac{-\sqrt A(C^4+2S^2)+BC^2S}{C^2+2S^2}+O(R).](equations/math-0d51425551d6.svg)

The denominator is positive. The negative numerator is the quadratic form $`\sqrt A(a^2+2b^2)-Bab`$ with $`a=C^2,b=S`$. Since $`B^2\lt 8A`$, this form is positive definite, so the angular velocity is strictly negative sufficiently near the origin. Also $`\dot R=O(R^2)`$, which keeps $`R`$ comparable to its initial value over a turn.

The leading field is reversible under $`(u,w,t)\mapsto(-u,w,-t)`$ and its return has no leading radial drift. For the return map $`\Pi(w)`$ on the positive $`w`$-axis, this gives $`\Pi(w)/w\to1`$.

During one turn, $`R`$ is comparable to its initial value $`R_0`$ and elapsed time is $`O(1/R_0)`$. Consequently,

![I=\int\left(\frac{\mathcal XV}{V}-\operatorname{div}\mathcal X\right)dt =\int\Lambda u^2\,dt+O(R_0^2)>0](equations/math-c9db1c49b222.svg)

for sufficiently small nonzero $`R_0`$: the leading term is positive of order $`R_0`$. Also, $`V(0,w)=w^2`$, so

![\int\frac{\mathcal XV}{V}\,dt =2\log\frac{\Pi(w)}w.](equations/math-6edd87cd2ccf.svg)

The derivative formula for a planar return map gives

![\Pi'(w)=\frac{w}{\Pi(w)} \exp\left(\int\operatorname{div}\mathcal X\,dt\right) =\frac{\Pi(w)}w e^{-I}.](equations/math-6d28302dd857.svg)

Hence,

![\frac{d}{dw}\log\frac{\Pi(w)}w =\frac{e^{-I}-1}{w}<0.](equations/math-3cbdb3e257c6.svg)

As $`w\downarrow0`$, the logarithm tends to zero. Thus $`0\lt \Pi(w)\lt w`$: each return is closer to the equilibrium. The trajectory segments between returns also remain locally bounded and approach the origin. The triple double-zero equilibrium is therefore a **locally asymptotically stable nilpotent focus**.

This proves the equality case $`z=s+\beta/e`$ at fixed parameters. The report does not claim a complete parameter-unfolding classification of this triple double-zero point.

Source: the proof of Theorem 3.3(ii) in report v9, pp. 13–14. The expansion and auxiliary coefficients are written out here to allow direct reproduction.

</details>

### References and Report Locations

1. **Kuznetsov, Y. A. (1998).** *Elements of Applied Bifurcation Theory*, 2nd ed., Springer. [Official book and DOI](https://doi.org/10.1007/b98848) · [Chapter 3](https://doi.org/10.1007/978-0-387-22710-8_3) · [Chapter 5](https://doi.org/10.1007/978-0-387-22710-8_5). This page uses §§3.4–3.5, 5.1.1, 5.4 and Eq. (5.62).
2. **Group 2, Report_Group2_v9.** §3.2.3, Theorem 3.3(i), (ii), (v); Eqs. (3.13), (3.14), (3.28), (3.32), (3.33). The worked Hopf example is Theorem 3.5(i). The version matters: earlier reports have different theorem numbers.
3. **MATH3082_Group_Presentation_v4, Slide 08.** The main text follows the slide's repeated-root and imaginary-eigenvalue cases. Expanded derivations follow report v9, with key algebra reproduced by the Python script in this directory.

[Back to Slide 07](../Detailed%20Explanation%20for%20Slide%2007/README_EN.md) · [Continue to Slide 09](../Detailed%20Explanation%20for%20Slide%2009/README_EN.md)

**Equation source:** [complete LaTeX](equations/source.json) · [SVG renderer](../scripts/render_equations.mjs). The vector formulas remain readable inside expanded notes.

**Report source:** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [Source materials and reproduction](../references/README.md)
