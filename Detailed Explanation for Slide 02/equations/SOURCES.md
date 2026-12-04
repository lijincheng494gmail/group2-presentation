# Editable LaTeX source for the equation images

The formulas are laid out by XeLaTeX; display images use the resulting vector geometry, with additional margins and localized annotations.

## eq-001.svg

```tex
\begin{aligned}
\dot x&=\underbrace{xf(x)}_{\text{1}}-\underbrace{\frac{mxy}{\beta+y}}_{\text{2}},\\
\dot y&=\underbrace{\frac{emxy}{\beta+y}}_{\text{3}}-\underbrace{dy}_{\text{4}},\\
f(x)&=r(1-x/k)(1+\alpha x).
\end{aligned}
```

## eq-002.svg

```tex
A(x)=\underbrace{rx}_{\text{基础增长}}\underbrace{\left(1-\frac{x}{k}\right)}_{\text{环境限制}}\underbrace{(1+\alpha x)}_{\text{密度促进}}.
```

## eq-003.svg

```tex
\dot x=rx,\qquad x(t)=x_0e^{rt}.
```

## eq-004.svg

```tex
\dot x=rx\left(1-\frac{x}{k}\right).
```

## eq-005.svg

```tex
x(t)=\frac{k}{1+(k/x_0-1)e^{-rt}}\longrightarrow k.
```

## eq-006.svg

```tex
\dot x=rx\left(1-\frac{x}{k}\right)(1+\alpha x).
```

## eq-007.svg

```tex
f(x)=r(1-x/k)(1+\alpha x).
```

## eq-008.svg

```tex
\begin{aligned}P(x,y)&=\frac{mxy}{\beta+y}\\&=\underbrace{\frac{m}{\beta}}_{\text{基础捕食系数}}\underbrace{xy}_{\text{种群相遇}}\underbrace{\frac{1}{1+y/\beta}}_{\text{干扰修正}}.\end{aligned}
```

## eq-009.svg

```tex
P_0(x,y)=axy,\qquad a>0.
```

## eq-010.svg

```tex
\frac{P_0(x,y)}{y}=ax.
```

## eq-011.svg

```tex
H(y)=\frac{1}{1+y/\beta}=\frac{\beta}{\beta+y}.
```

## eq-012.svg

```tex
\begin{aligned}H(0)&=1,\qquad H(\beta)=\frac12,\\H'(y)&=-\frac{\beta}{(\beta+y)^2}<0,\\\lim_{y\to\infty}H(y)&=0.\end{aligned}
```

## eq-013.svg

```tex
P(x,y)=axyH(y)=axy\frac{\beta}{\beta+y}.
```

## eq-014.svg

```tex
\begin{aligned}P(x,y)&=\frac{m}{\beta}xy\frac{\beta}{\beta+y}\\&=\boxed{\frac{mxy}{\beta+y}}.\end{aligned}
```

## eq-015.svg

```tex
\begin{aligned}P(x,y)&=\frac{mxy}{\beta+y},\\I(x,y)&=\frac{P(x,y)}{y}=\frac{mx}{\beta+y}\quad(y>0).\end{aligned}
```

## eq-016.svg

```tex
axy
```

## eq-017.svg

```tex
axy\times\frac{1}{1+y/\beta}
```

## eq-018.svg

```tex
\boxed{P(x,y)=\frac{mxy}{\beta+y}}
```

## eq-019.svg

```tex
eP(x,y)=\frac{emxy}{\beta+y}.
```

## eq-020.svg

```tex
D(y)=dy.
```

## eq-021.svg

```tex
f(x)=r\left[1+\left(\alpha-\frac1k\right)x-\frac{\alpha}{k}x^2\right].
```

## eq-022.svg

```tex
\begin{aligned}f'(x)&=r\left(\alpha-\frac1k-\frac{2\alpha x}{k}\right),\\f''(x)&=-\frac{2r\alpha}{k}<0.\end{aligned}
```

## eq-023.svg

```tex
f'(0)>0\iff\alpha k>1.
```

## eq-024.svg

```tex
x_{\max}=\frac{k-1/\alpha}{2}.
```

## eq-025.svg

```tex
I(x,y)=\frac{mx}{\beta+y}.
```

## eq-026.svg

```tex
\frac{\partial I}{\partial y}=-\frac{mx}{(\beta+y)^2}<0.
```

## eq-027.svg

```tex
\begin{aligned}\frac{\partial P}{\partial y}&=\frac{mx\beta}{(\beta+y)^2}>0,\\\frac{\partial^2 P}{\partial y^2}&=-\frac{2mx\beta}{(\beta+y)^3}<0.\end{aligned}
```

## eq-028.svg

```tex
\begin{aligned}\lim_{y\to\infty}P(x,y)&=mx,\\\lim_{y\to\infty}I(x,y)&=0.\end{aligned}
```

## eq-029.svg

```tex
\lim_{y\to0^+}I(x,y)=\frac{mx}{\beta}.
```

## eq-030.svg

```tex
\boxed{\lim_{\substack{x\to k\\y\to0^+}}I(x,y)=\frac{mk}{\beta}.}
```

## eq-031.svg

```tex
A(x)=\underbrace{rx}_{\text{basic growth}}\underbrace{\left(1-\frac{x}{k}\right)}_{\text{resource limitation}}\underbrace{(1+\alpha x)}_{\text{density facilitation}}.
```

## eq-032.svg

```tex
\begin{aligned}P(x,y)&=\frac{mxy}{\beta+y}\\&=\underbrace{\frac{m}{\beta}}_{\text{basic coefficient}}\underbrace{xy}_{\text{encounters}}\underbrace{\frac{1}{1+y/\beta}}_{\text{interference factor}}.\end{aligned}
```

## eq-033.svg

```tex
\boxed{G(x,y)=eP(x,y)=\frac{emxy}{\beta+y}}
```

## eq-034.svg

```tex
e=\frac{4}{10}=0.4,\qquad G=eP=0.4\times10=4.
```

## eq-035.svg

```tex
\begin{aligned}P_0(x,y)&=axy,\\G_0(x,y)&=eaxy,\\G(x,y)&=eaxy\frac{1}{1+y/\beta}=\frac{emxy}{\beta+y},\quad a=\frac{m}{\beta}.\end{aligned}
```

## eq-036.svg

```tex
\begin{aligned}G(x,y)&=\frac{emxy}{\beta+y},\\\frac{G(x,y)}{y}&=\frac{emx}{\beta+y}\quad(y>0).\end{aligned}
```

## eq-037.svg

```tex
\begin{aligned}\lim_{y\to\infty}G(x,y)&=emx,\\\lim_{y\to\infty}\frac{G(x,y)}{y}&=0.\end{aligned}
```

## eq-038.svg

```tex
D(y)=dy,\qquad \frac{D(y)}{y}=d\quad(y>0).
```

## eq-039.svg

```tex
\begin{aligned}\dot y&=-dy,\\\frac{1}{y}\,dy&=-d\,dt,\\\ln y&=-dt+C,\\y(t)&=\boxed{y_0\exp(-dt)}.\end{aligned}
```

## eq-040.svg

```tex
\begin{aligned}y(t_{1/2})&=\frac{y_0}{2}=y_0\exp(-dt_{1/2}),\\-\ln2&=-dt_{1/2},\\t_{1/2}&=\boxed{\frac{\ln2}{d}}.\end{aligned}
```

## eq-041.svg

```tex
y(t)>0\quad(t<\infty),\qquad \lim_{t\to\infty}y(t)=0.
```

## eq-042.svg

```tex
\begin{aligned}P(10,4)&=\frac{2\times10\times4}{4+4}=10,\\\dot y&=10e-4d.\end{aligned}
```

## eq-043.svg

```tex
\begin{aligned}\dot y&=\frac{emxy}{\beta+y}-dy\\&=y\left(\frac{emx}{\beta+y}-d\right),\\\frac{\dot y}{y}&=\boxed{\frac{emx}{\beta+y}-d}\quad(y>0).\end{aligned}
```

## eq-044.svg

```tex
\boxed{\begin{aligned}\dot x&=A(x)-P(x,y),\\\dot y&=eP(x,y)-D(y).\end{aligned}}
```
