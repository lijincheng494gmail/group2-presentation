# Editable LaTeX sources — Slide 03, Section 3.1

Typeset with XeLaTeX and converted to self-contained vector geometry.

## eq-001.svg

```tex
\begin{aligned}\dot x&=xf(x)-\frac{mxy}{\beta+y},\\\dot y&=\frac{emxy}{\beta+y}-dy,\\f(x)&=r(1-x/k)(1+\alpha x).\end{aligned}
```

## eq-002.svg

```tex
\dot x=\dot y=0.
```

## eq-003.svg

```tex
\begin{aligned}y=0:\quad &\dot x=rx(1-x/k)(1+\alpha x),\quad\dot y=0,\\&rx(1-x/k)(1+\alpha x)=0,\\&x=0,\quad x=k,\quad x=-1/\alpha.\end{aligned}
```

## eq-004.svg

```tex
x=0:\quad\dot x=0,\qquad\dot y=-dy=0\ \Longrightarrow\ y=0.
```

## eq-005.svg

```tex
\boxed{E_0=(0,0),\qquad E_1=(k,0).}
```

## eq-006.svg

```tex
\begin{aligned}\dot x&=F(x,y),\quad\dot y=G(x,y),\\(F(x^*,y^*),G(x^*,y^*))&=(0,0).\end{aligned}
```

## eq-007.svg

```tex
\Omega=[0,\infty)\times[0,\infty).
```

## eq-008.svg

```tex
J(x,y)=\begin{pmatrix}f(x)+xf'(x)-\dfrac{my}{\beta+y}&-\dfrac{m\beta x}{(\beta+y)^2}\\[8pt]\dfrac{emy}{\beta+y}&\dfrac{em\beta x}{(\beta+y)^2}-d\end{pmatrix}.
```

## eq-009.svg

```tex
\begin{aligned}F(x,y)&=xf(x)-\frac{mxy}{\beta+y},\\G(x,y)&=\frac{emxy}{\beta+y}-dy,\\J&=\begin{pmatrix}F_x&F_y\\G_x&G_y\end{pmatrix}.\end{aligned}
```

## eq-010.svg

```tex
\begin{aligned}\frac{d}{dx}[xf(x)]&=f(x)+xf'(x),\\F_x&=f(x)+xf'(x)-\frac{my}{\beta+y}.\end{aligned}
```

## eq-011.svg

```tex
\begin{aligned}\frac{\partial}{\partial y}\left(\frac{y}{\beta+y}\right)&=\frac{(\beta+y)-y}{(\beta+y)^2}=\frac{\beta}{(\beta+y)^2},\\F_y&=-\frac{m\beta x}{(\beta+y)^2}.\end{aligned}
```

## eq-012.svg

```tex
G_x=\frac{emy}{\beta+y},\qquad G_y=emx\frac{\beta}{(\beta+y)^2}-d.
```

## eq-013.svg

```tex
\begin{aligned}E_0&=(0,0),\qquad f(0)=r,\\F_x(0,0)&=r,\quad F_y(0,0)=0,\\G_x(0,0)&=0,\quad G_y(0,0)=-d.\end{aligned}
```

## eq-014.svg

```tex
\boxed{J(E_0)=\begin{pmatrix}r&0\\0&-d\end{pmatrix}}
```

## eq-015.svg

```tex
\begin{aligned}\det(J(E_0)-\lambda I)&=\begin{vmatrix}r-\lambda&0\\0&-d-\lambda\end{vmatrix}\\&=(r-\lambda)(-d-\lambda)=0.\end{aligned}
```

## eq-016.svg

```tex
\begin{gathered}\boxed{\lambda_1=r>0,\quad\lambda_2=-d<0},\\\mathbf v_1=\begin{pmatrix}1\\0\end{pmatrix},\quad\mathbf v_2=\begin{pmatrix}0\\1\end{pmatrix}.\end{gathered}
```

## eq-017.svg

```tex
\begin{aligned}\dot u&=u,\quad\dot v=-v,\\u(t)&=u_0\exp(t),\quad v(t)=v_0\exp(-t).\end{aligned}
```

## eq-018.svg

```tex
\begin{aligned}x&=x^*+u,\quad y=y^*+v,\\\dot u&=F_xu+F_yv+O(\|(u,v)\|^2),\\\dot v&=G_xu+G_yv+O(\|(u,v)\|^2).\end{aligned}
```

## eq-019.svg

```tex
\frac{d}{dt}\begin{pmatrix}u\\v\end{pmatrix}=J(E^*)\begin{pmatrix}u\\v\end{pmatrix}+O(\|(u,v)\|^2).
```

## eq-020.svg

```tex
\dot{\mathbf z}=J\mathbf z,\quad J\mathbf v=\lambda\mathbf v,\qquad\boxed{\mathbf z(t)=c\exp(\lambda t)\mathbf v}.
```

## eq-021.svg

```tex
\dot{\mathbf z}=c\lambda\exp(\lambda t)\mathbf v=c\exp(\lambda t)J\mathbf v=J\mathbf z.
```

## eq-022.svg

```tex
\boxed{\dot x=h(x)=rx(1-x/k)(1+\alpha x)}
```

## eq-023.svg

```tex
\begin{cases}\dot x>0,&0<x<k,\\\dot x=0,&x=k,\\\dot x<0,&x>k.\end{cases}
```

## eq-024.svg

```tex
\boxed{x(0)>0,\quad y(0)=0\quad\Longrightarrow\quad\lim_{t\to\infty}(x(t),y(t))=(k,0).}
```

## eq-025.svg

```tex
\begin{gathered}0<x_0<k,\quad x_0\le x(t)\le k,\\\lim_{t\to\infty}x(t)=L.\end{gathered}
```

## eq-026.svg

```tex
\begin{gathered}0<L<k\quad\Longrightarrow\\h(L)=rL(1-L/k)(1+\alpha L)>0.\end{gathered}
```

## eq-027.svg

```tex
\begin{gathered}\dot x\ge c>0\quad(t\ge T)\\\Longrightarrow\quad x(t)\ge x(T)+c(t-T).\end{gathered}
```

## eq-028.svg

```tex
\begin{gathered}x_0>k,\quad k\le x(t)\le x_0,\\\lim_{t\to\infty}x(t)=L\ge k.\end{gathered}
```

## eq-029.svg

```tex
\begin{gathered}L>k\quad\Longrightarrow\quad h(L)<0\\\Longrightarrow\quad x(t)\le x(T)-c(t-T).\end{gathered}
```
