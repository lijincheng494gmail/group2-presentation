[Back to contents](../README.md) · [中文](README.md) · **English**

# Slide 04 — Transcritical Bifurcation at the Invasion Threshold

> A transcritical bifurcation at the invasion threshold

We vary only the consumption rate $m$ while keeping all other original model parameters fixed. As $m$ passes the threshold $m_c=2$, the two equilibrium branches meet at $(k,0)$ and exchange local stability.

![Transcritical bifurcation: prey-only and coexistence branches exchange stability](figures/transcritical-branches.svg)

*Figure 4.1: Qualitative diagram based on Slide 04. The horizontal axis is the parameter $m$; the vertical axis is the **equilibrium predator density $Y$**, not the trajectory $y(t)$. Solid branches are locally attracting sinks, dashed branches are saddles, and $Y<0$ is a mathematical continuation without ecological feasibility. The curve is schematic, not a numerical continuation with verified parameters.*

---

### 01 · Invasion Threshold

The prey-only equilibrium is $E_1=(k,0)$. The rare-predator invasion growth rate near that state is

$$
\lambda_{\mathrm{inv}}(m)=\frac{emk}{\beta}-d.
$$

Setting $\lambda_{\mathrm{inv}}(m_c)=0$ gives

$$
\boxed{m_c=\frac{d\beta}{ek}=2.}
$$

Equivalently,

$$
\lambda_{\mathrm{inv}}(m)=\frac{ek}{\beta}(m-m_c).
$$

Since $ek/\beta>0$, the invasion growth rate is negative for $m<m_c$ and positive for $m>m_c$. This is also an eigenvalue of the Jacobian at $E_1$, explaining why the prey-only equilibrium loses local stability.

### 02 · Equilibrium Branches

**Prey-only branch:** $E_1=(k,0)$ exists for every $m>0$ and has $Y=0$.

**Other equilibrium branch:** Solving $\dot x=\dot y=0$, the nonzero-predator equilibrium condition gives

$$
\frac{emX}{\beta+Y}=d
\quad\Longrightarrow\quad
Y=\frac{emX}{d}-\beta.
$$

Substituting into the prey equilibrium equation yields

$$
\boxed{
P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0,
\qquad Y=\frac{emX}{d}-\beta.
}
$$

Because $f(k)=0$, at $m=m_c$:

$$
P(k;m_c)=m_ck-\frac{d\beta}{e}=0,
\qquad Y(m_c)=0.
$$

Hence the branches meet at $(X,Y)=(k,0)$. Implicit differentiation further shows $X'(m_c)<0$ and $Y'(m_c)>0$, so the other branch crosses from $Y<0$ to $Y>0$ as $m$ increases through the threshold.

### 03 · Exchange of Stability

At the prey-only equilibrium, the eigenvalues are

$$
\lambda_1=-r(1+\alpha k)<0,
\qquad \lambda_2=\frac{ek}{\beta}(m-m_c).
$$

On the other equilibrium branch, equilibrium identities simplify the Jacobian trace and determinant to

$$
\boxed{
T=Xf'(X)-\frac{dY}{\beta+Y},
\qquad
D=\frac{dY}{\beta+Y}P_X(X;m).
}
$$

Near the threshold, $T<0$, $P_X>0$ and $\beta+Y>0$, so $D$ has the same sign as $Y$. The two-dimensional trace–determinant test gives:

| Equilibrium branch | $m<m_c$ | $m>m_c$ |
|:---|:---:|:---:|
| Prey-only | **Sink** | Saddle |
| Other branch | Saddle ($Y<0$) | **Sink** ($Y>0$) |

**Conclusion:** the two local branches intersect at $m=m_c$ and exchange stability. This is a **transcritical bifurcation**. The stability classifications apply near the threshold; the equilibrium at $m=m_c$ itself is nonhyperbolic.

---

## Detailed Mathematical Explanations

<details>
<summary><strong>4.1 Invasion threshold, Jacobian and transversality</strong></summary>

The original model is

$$
\dot x=xf(x)-\frac{mxy}{\beta+y},
\qquad
\dot y=y\left(\frac{emx}{\beta+y}-d\right),
\qquad f(x)=r(1-x/k)(1+\alpha x).
$$

With $m$ as bifurcation parameter, we fix $r,k,\alpha,\beta,e,d$. The predation flux is $P_{\mathrm{pred}}=mxy/(\beta+y)$, and for fixed $x,y>0$,

$$
\frac{\partial P_{\mathrm{pred}}}{\partial m}=\frac{xy}{\beta+y}>0.
$$

The Jacobian at a general state is

$$
J(x,y)=\begin{pmatrix}
f(x)+xf'(x)-\dfrac{my}{\beta+y}&-\dfrac{m\beta x}{(\beta+y)^2}\\[7pt]
\dfrac{emy}{\beta+y}&\dfrac{em\beta x}{(\beta+y)^2}-d
\end{pmatrix}.
$$

At $E_1=(k,0)$, use $f(k)=0$ and $f'(k)=-r(1+\alpha k)/k$:

$$
J(E_1)=\begin{pmatrix}
-r(1+\alpha k)&-mk/\beta\\
0&emk/\beta-d
\end{pmatrix}.
$$

It is upper triangular, so its diagonal entries are the eigenvalues:

$$
\lambda_1=-r(1+\alpha k)<0,
\qquad
\lambda_2=\frac{ek}{\beta}(m-m_c).
$$

At $m_c$, $\lambda_2=0$, and

$$
\boxed{\left.\frac{d\lambda_2}{dm}\right|_{m=m_c}=\frac{ek}{\beta}>0.}
$$

This is a nonzero-slope eigenvalue crossing (transversality). The crossing alone does not identify the bifurcation type: we must also analyze the second branch and the nonlinear terms.

</details>

<details>
<summary><strong>4.2 Equilibrium elimination, implicit function theorem and branch direction</strong></summary>

Use $(X,Y)$ for equilibrium coordinates, reserving $(x(t),y(t))$ for trajectories. For the algebraic branch with nonzero predator coordinate, $\dot y=0$ gives

$$
\frac{emX}{\beta+Y}=d
\quad\Longrightarrow\quad
Y=\frac{emX}{d}-\beta.
$$

Thus $\beta+Y=emX/d$, and

$$
\frac{mXY}{\beta+Y}=\frac{dY}{e}.
$$

Substitute in $\dot x=0$:

$$
Xf(X)-\frac{dY}{e}=0
\quad\Longleftrightarrow\quad
P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0.
$$

Expanding $f(X)$ gives the cubic

$$
P(X;m)=\frac{r\alpha}{k}X^3
-r\left(\alpha-\frac1k\right)X^2
+(m-r)X-\frac{d\beta}{e}.
$$

This is the equilibrium polynomial discussed further on Slide 05. Here we consider only the local branch near $(k,0)$.

At the intersection, $P(k;m_c)=0$ and

$$
P_X=m-f(X)-Xf'(X),
$$

$$
\boxed{P_X(k;m_c)=m_c+r(1+\alpha k)>0.}
$$

By the implicit function theorem, there is a unique smooth local branch $X=X(m)$. Differentiate $P(X(m);m)=0$:

$$
P_X X'(m)+P_m=0,\qquad P_m=X,
$$

$$
\boxed{X'(m_c)=-\frac{k}{m_c+r(1+\alpha k)}<0.}
$$

For $Y(m)=emX(m)/d-\beta$,

$$
Y'(m)=\frac ed\left[X(m)+mX'(m)\right],
$$

$$
\boxed{
Y'(m_c)=\frac{ekr(1+\alpha k)}
{d[m_c+r(1+\alpha k)]}>0.
}
$$

Taylor's theorem gives $Y(m)=Y'(m_c)(m-m_c)+O((m-m_c)^2)$. Therefore the other branch has $Y<0$ for $m<m_c$ and $Y>0$ for $m>m_c$, sufficiently close to the threshold.

Negative predator density is an algebraic continuation outside the ecologically feasible state space. Since $\beta+Y=\beta>0$ at the intersection, this local continuation does not encounter the denominator singularity.

</details>

<details>
<summary><strong>4.3 Coexistence Jacobian, trace–determinant test and stability exchange</strong></summary>

Along the nonzero-predator equilibrium branch $(X,Y)$,

$$
\frac{emX}{\beta+Y}=d,
\qquad
f(X)=\frac{mY}{\beta+Y}.
$$

These equilibrium identities simplify the general Jacobian:

$$
\boxed{
J(E_c)=\begin{pmatrix}
Xf'(X)&-\dfrac{d\beta}{e(\beta+Y)}\\[8pt]
\dfrac{dY}{X}&-\dfrac{dY}{\beta+Y}
\end{pmatrix}.
}
$$

Its trace is

$$
T=\operatorname{tr}J=Xf'(X)-\frac{dY}{\beta+Y}.
$$

As $(X,Y)\to(k,0)$,

$$
T\to kf'(k)=-r(1+\alpha k)<0,
$$

so the trace remains negative near the threshold. The determinant is

$$
\begin{aligned}
D&=\det J\\
&=-\frac{dXYf'(X)}{\beta+Y}
+\frac{d^2\beta Y}{eX(\beta+Y)}\\
&=\frac{dY}{\beta+Y}\left[\frac{d\beta}{eX}-Xf'(X)\right].
\end{aligned}
$$

The equilibrium identity $f(X)=m-d\beta/(eX)$ gives

$$
P_X=m-f(X)-Xf'(X)
=\frac{d\beta}{eX}-Xf'(X).
$$

Therefore

$$
\boxed{D=\frac{dY}{\beta+Y}P_X(X;m).}
$$

With $P_X>0$ and $\beta+Y>0$ near the threshold, $\operatorname{sgn}D=\operatorname{sgn}Y$. In two dimensions the characteristic equation is

$$
\lambda^2-T\lambda+D=0.
$$

- For $D<0$, the two real eigenvalues have opposite signs: saddle.
- For $T<0$ and $D>0$, both eigenvalues have negative real parts: sink.

Hence the nonzero-predator branch changes from a saddle to a sink while the prey-only branch changes from a sink to a saddle.

</details>

<details>
<summary><strong>4.4 Diagram reading and center-manifold normal form</strong></summary>

**Reading the diagram.** The horizontal axis is the parameter $m$ and the vertical axis is the equilibrium predator coordinate $Y$, **not** the time-dependent trajectory $y(t)$. The horizontal branch $Y=0$ is $E_1$; the other branch has local slope $Y'(m_c)>0$. Solid segments are sinks, dashed segments are saddles, and $Y<0$ is an ecologically infeasible mathematical continuation. The slide's $m=1.9$ and $m=2.1$ lie on opposite sides of the threshold. Without a fully specified parameter set, the schematic slope must not be represented as a numerically verified value.

**Why nonlinear analysis is useful.** At $m=m_c$, the prey-only Jacobian has eigenvalues $-a$ and $0$, where

$$
a=r(1+\alpha k)>0.
$$

The zero eigenvalue makes linearisation inconclusive in one direction. Introduce only shifted local coordinates,

$$
u=x-k,\qquad v=y,\qquad \mu=m-m_c.
$$

This is a coordinate translation, **not nondimensionalisation**. No time or population variable is rescaled.

At $\mu=0$, the zero-eigenvalue direction satisfies

$$
-au-\frac{m_ck}{\beta}v=0,
\qquad
u=-\frac{m_ck}{a\beta}v.
$$

The local center manifold is tangent to this line. Substitute its leading-order relation into the Taylor expansion of the predator equation:

$$
\begin{aligned}
\dot v
&=\frac{ek}{\beta}\mu v
+\frac{em_c}{\beta}uv
-\frac d\beta v^2
+\text{higher-order terms}\\
&=b\mu v-cv^2+\text{higher-order terms},
\end{aligned}
$$

where

$$
\boxed{
b=\frac{ek}{\beta}>0,
\qquad
c=\frac d\beta\left(1+\frac{m_c}{a}\right)>0.
}
$$

The leading-order equation $\dot v=v(b\mu-cv)$ has two equilibrium branches:

$$
v_1=0,
\qquad v_2=\frac bc\mu.
$$

The one-dimensional derivatives of its right-hand side at these branches are $b\mu$ and $-b\mu$, so their stability changes in opposite directions as $\mu$ crosses zero. The transverse eigenvalue remains negative, consistent with the two-dimensional sink/saddle classification.

Also,

$$
\frac bc
=\frac{ekr(1+\alpha k)}{d[m_c+r(1+\alpha k)]}
=Y'(m_c).
$$

Thus the center-manifold leading-order result agrees with the branch slope obtained independently through implicit differentiation in Section 4.2.

At $\mu=0$ and sufficiently small $v>0$, the leading nonlinear term is $-cv^2<0$. A zero linear eigenvalue **does not mean predator density stays constant**, in agreement with the extinction result at equality on Slide 03.

</details>

---

**Model and source correspondence:** This page uses the original ODE from Slide 02, the invasion eigenvalue from Slide 03, and the $m_c=2$ and sink/saddle branch diagram from Slide 04. The complete numerical parameter set for $m_c=2$ was not provided on this slide, so the new figure is explicitly a **qualitative schematic**. No nondimensionalisation is used.
