# Editable LaTeX sources — Slide 03, Sections 3.1–3.4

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

## eq-030.svg

```tex
\begin{aligned}\dot y&=\frac{emxy}{\beta+y}-dy=y\left(\frac{emx}{\beta+y}-d\right),\\g(x,y)&=\frac{\dot y}{y}=\frac{emx}{\beta+y}-d\quad(y>0).\end{aligned}
```

## eq-031.svg

```tex
\dot y=0.5y,\qquad\frac{\dot y}{y}=0.5\quad(y>0).
```

## eq-032.svg

```tex
\begin{aligned}E_1&=(k,0),\quad x\to k,\ y\to0^+,\\\lambda_{\rm inv}&=\lim_{y\to0^+}g(k,y)\\&=\lim_{y\to0^+}\left(\frac{emk}{\beta+y}-d\right)\\&=\boxed{\frac{emk}{\beta}-d}.\end{aligned}
```

## eq-033.svg

```tex
\begin{aligned}\dot y\big|_{y=0}&=0,\\\lim_{y\to0^+}\frac{\dot y}{y}\bigg|_{x=k}&=g(k,0)=\frac{emk}{\beta}-d.\end{aligned}
```

## eq-034.svg

```tex
\lambda_{\rm inv}=\frac{emk-d\beta}{\beta},\qquad\boxed{emk=d\beta}.
```

## eq-035.svg

```tex
\begin{aligned}\partial_e\lambda_{\rm inv}&=mk/\beta>0,\quad \partial_m\lambda_{\rm inv}=ek/\beta>0,\\\partial_k\lambda_{\rm inv}&=em/\beta>0,\\\partial_\beta\lambda_{\rm inv}&=-emk/\beta^2<0,\quad\partial_d\lambda_{\rm inv}=-1.\end{aligned}
```

## eq-036.svg

```tex
m_c=\frac{d\beta}{ek},\quad k_c=\frac{d\beta}{em},\quad d_c=\frac{emk}{\beta}.
```

## eq-037.svg

```tex
\begin{aligned}f(k)&=0,\quad f'(k)=-\frac{r}{k}(1+\alpha k),\\J(E_1)&=\begin{pmatrix}-r(1+\alpha k)&-mk/\beta\\0&emk/\beta-d\end{pmatrix}.\end{aligned}
```

## eq-038.svg

```tex
\boxed{\lambda_1=-r(1+\alpha k)<0,\quad\lambda_2=\lambda_{\rm inv}=emk/\beta-d}
```

## eq-039.svg

```tex
\begin{aligned}0&=\det(J(E_1)-\lambda I)\\&=\big[-r(1+\alpha k)-\lambda\big]\big[emk/\beta-d-\lambda\big].\end{aligned}
```

## eq-040.svg

```tex
\begin{aligned}u&=x-k,\quad v=y,\\\dot u&=-r(1+\alpha k)u-(mk/\beta)v,\\\dot v&=\lambda_{\rm inv}v,\qquad v(t)=v_0\exp(\lambda_{\rm inv}t).\end{aligned}
```

## eq-041.svg

```tex
\lambda_{\rm inv}=\frac{0.4\times2\times10}{4}-d=2-d,\qquad d_c=2.
```

## eq-042.svg

```tex
\boxed{emk\le d\beta\quad\Longrightarrow\quad\lim_{t\to\infty}(x(t),y(t))=(k,0)}
```

## eq-043.svg

```tex
\begin{gathered}\dot y=-dy,\qquad y(t)=y_0\exp(-dt)>0,\\\lim_{t\to\infty}y(t)=0.\end{gathered}
```

## eq-044.svg

```tex
\boxed{V(x,y)=x-k-k\ln(x/k)+\frac{y}{e}}
```

## eq-045.svg

```tex
\begin{aligned}\dot z&=-az,\quad V(z)=\tfrac12z^2,\\\dot V&=\frac{dV}{dz}\dot z=-az^2<0\quad(z\ne0).\end{aligned}
```

## eq-046.svg

```tex
\begin{aligned}H(x)&=x-k-k\ln(x/k),\\H'(x)&=1-k/x,\quad H''(x)=k/x^2>0,\\H(k)&=0,\qquad H(x)\ge0.\end{aligned}
```

## eq-047.svg

```tex
\begin{gathered}\ln z\le z-1\quad(z>0),\\V\ge0,\qquad V=0\iff(x,y)=(k,0).\end{gathered}
```

## eq-048.svg

```tex
\begin{aligned}\dot V&=V_x\dot x+V_y\dot y\\&=(1-k/x)\dot x+\dot y/e.\end{aligned}
```

## eq-049.svg

```tex
\begin{aligned}\dot V&=(1-k/x)\left[xf(x)-\frac{mxy}{\beta+y}\right]\\&\quad+\frac1e\left[\frac{emxy}{\beta+y}-dy\right]\\&=(x-k)f(x)-\frac{mxy}{\beta+y}+\frac{mky}{\beta+y}\\&\quad+\frac{mxy}{\beta+y}-\frac{dy}{e}\\&=\boxed{(x-k)f(x)+\frac{mky}{\beta+y}-\frac{dy}{e}}.\end{aligned}
```

## eq-050.svg

```tex
\begin{aligned}V&=H(x)+cy,\quad c=1/e,\quad H'(x)=1-k/x,\\H(x)&=x-k\ln x+C,\quad H(k)=0,\\C&=-k+k\ln k.\end{aligned}
```

## eq-051.svg

```tex
\begin{aligned}(x-k)f(x)&=r(x-k)(1-x/k)(1+\alpha x)\\&=-\frac{r}{k}(x-k)^2(1+\alpha x),\\\frac{mky}{\beta+y}-\frac{dy}{e}&=\frac{y(emk-d\beta-dy)}{e(\beta+y)}.\end{aligned}
```

## eq-052.svg

```tex
\boxed{\dot V=-\frac{r}{k}(x-k)^2(1+\alpha x)+\frac{y(emk-d\beta-dy)}{e(\beta+y)}}
```

## eq-053.svg

```tex
\begin{aligned}emk-d\beta&\le0,\\\dot V&\le-\frac{r}{k}(x-k)^2(1+\alpha x)-\frac{dy^2}{e(\beta+y)},\\\dot V&<0\quad\big((x,y)\ne(k,0)\big).\end{aligned}
```

## eq-054.svg

```tex
\begin{aligned}C&=V(x_0,y_0),\qquad V(x(t),y(t))\le C,\\\Omega_C&=\{(x,y):x>0,\ y\ge0,\ V(x,y)\le C\}.\end{aligned}
```

## eq-055.svg

```tex
\begin{aligned}H(x)&\le C,\quad 0\le y\le eC,\\\lim_{x\to0^+}H(x)&=\lim_{x\to\infty}H(x)=+\infty,\\\Omega_C&\subseteq[a_C,b_C]\times[0,eC],\quad 0<a_C\le b_C<\infty.\end{aligned}
```

## eq-056.svg

```tex
\begin{aligned}S&=\{(x,y)\in\Omega_C:\dot V=0\}=\{(k,0)\},\\\lim_{t\to\infty}(x(t),y(t))&=(k,0).\end{aligned}
```

## eq-057.svg

```tex
\begin{aligned}\dot z=-z^2&:\quad z(t)=\frac{z_0}{1+z_0t},\\\dot z=z^2&:\quad z(t)=\frac{z_0}{1-z_0t}\quad(0\le t<1/z_0).\end{aligned}
```

## eq-058.svg

```tex
\begin{gathered}emk>d\beta,\qquad x_0>0,\quad y_0>0,\\\exists\,\varepsilon_x,\varepsilon_y,M_x,M_y>0:\quad\\\varepsilon_x\le x(t)\le M_x,\quad\varepsilon_y\le y(t)\le M_y\quad(t\ge T(x_0,y_0)).\end{gathered}
```

## eq-059.svg

```tex
\begin{gathered}s=\frac{d\beta}{em},\qquad m_c=\frac{d\beta}{ek},\\emk>d\beta\iff m>m_c\iff s<k.\end{gathered}
```

## eq-060.svg

```tex
\begin{gathered}g(x,0)=\frac{emx}{\beta}-d,\quad g(s,0)=0,\\a=s/2,\quad b=(s+k)/2,\qquad 0<a<s<b<k.\end{gathered}
```

## eq-061.svg

```tex
\begin{aligned}x(t)&=x_0\exp\left[\int_0^t\left(f(x(u))-\frac{my(u)}{\beta+y(u)}\right)du\right],\\y(t)&=y_0\exp\left[\int_0^t\left(\frac{emx(u)}{\beta+y(u)}-d\right)du\right].\end{aligned}
```

## eq-062.svg

```tex
\begin{aligned}W&=ex+y,\\\dot W&=exf(x)-\frac{emxy}{\beta+y}+\frac{emxy}{\beta+y}-dy\\&=exf(x)-dy,\\\dot W+dW&=ex[f(x)+d]\le C_W,\\C_W&=\max_{u\ge0}eu[f(u)+d].\end{aligned}
```

## eq-063.svg

```tex
\begin{aligned}\frac{d}{dt}\big(\exp(dt)W(t)\big)&\le C_W\exp(dt),\\\exp(dt)W(t)-W(0)&\le(C_W/d)(\exp(dt)-1),\\W(t)&\le\boxed{\frac{C_W}{d}+\left(W(0)-\frac{C_W}{d}\right)\exp(-dt)}.\end{aligned}
```

## eq-064.svg

```tex
\begin{aligned}\limsup_{t\to\infty}W(t)&\le C_W/d,\qquad M_W>C_W/d,\\W(t)\le M_W&\Longrightarrow x(t)\le M_x=M_W/e,\quad y(t)\le M_y=M_W.\end{aligned}
```

## eq-065.svg

```tex
\begin{aligned}x\le a=s/2\quad\Longrightarrow\quad\frac{\dot y}{y}&=\frac{emx}{\beta+y}-d\\&\le\frac{ems}{2\beta}-d=-d/2,\\y(t)&\le M_y\exp[-d(t-t_0)/2].\end{aligned}
```

## eq-066.svg

```tex
\begin{aligned}\int_{t_0}^{t}\frac{my(u)}{\beta+y(u)}\,du&\le\frac{mM_y}{\beta}\int_{t_0}^{t}\exp[-d(u-t_0)/2]du\\&\le\frac{2mM_y}{\beta d}=C_x.\end{aligned}
```

## eq-067.svg

```tex
\begin{aligned}q_a&=\min_{0\le x\le a} f(x)>0,\\\frac{\dot x}{x}&\ge q_a-\frac{my}{\beta+y},\\\ln\frac{x(t)}{x(t_0)}&\ge q_a(t-t_0)-C_x,\\x(t)&\ge x(t_0)\exp[q_a(t-t_0)-C_x].\end{aligned}
```

## eq-068.svg

```tex
\boxed{\varepsilon_x=a\exp(-C_x)=\frac{s}{2}\exp\left(-\frac{2mM_y}{\beta d}\right)>0}
```

## eq-069.svg

```tex
\begin{aligned}q_b&=\min_{0\le x\le b} f(x)>0,\\\eta&=\min\left\{\frac{\beta q_b}{2m},\ \frac12\left(\frac{emb}{d}-\beta\right)\right\}>0,\\\frac{m\eta}{\beta+\eta}&\le q_b/2,\quad\frac{emb}{\beta+\eta}-d>0.\end{aligned}
```

## eq-070.svg

```tex
\begin{aligned}y\le\eta,\ x\le b\quad\Longrightarrow\quad\frac{\dot x}{x}&\ge q_b-\frac{m\eta}{\beta+\eta}\ge\frac{q_b}{2}=\gamma>0,\\x(t)&\ge\varepsilon_x\exp[\gamma(t-t_0)],\\T_b&=\boxed{\frac{1}{\gamma}\ln\frac{b}{\varepsilon_x}}.\end{aligned}
```

## eq-071.svg

```tex
\begin{aligned}x\ge b,\ y\le\eta\quad\Longrightarrow\quad\frac{\dot y}{y}&\ge\frac{emb}{\beta+\eta}-d=\rho>0,\\y(t)&\ge y(t_r)\exp[\rho(t-t_r)].\end{aligned}
```

## eq-072.svg

```tex
\begin{aligned}\frac{\dot y}{y}&\ge-d,\qquad y(t)\ge y(t_0)\exp[-d(t-t_0)],\\y(t_0)&=\eta\quad\Longrightarrow\quad y(t)\ge\eta\exp(-dT_b)\quad(t-t_0\le T_b),\\\varepsilon_y&=\boxed{\eta\exp(-dT_b)=\eta(\varepsilon_x/b)^{d/\gamma}>0}.\end{aligned}
```

## eq-073.svg

```tex
z(t)\ge\eta\exp(-dT)\quad(0\le t\le T).
```

## eq-074.svg

```tex
\boxed{\begin{aligned}\liminf_{t\to\infty}x(t)&\ge\varepsilon_x>0,&\limsup_{t\to\infty}x(t)&\le M_x<\infty,\\\liminf_{t\to\infty}y(t)&\ge\varepsilon_y>0,&\limsup_{t\to\infty}y(t)&\le M_y<\infty.\end{aligned}}
```

## eq-075.svg

```tex
\begin{aligned}z(t)&=3+\sin t,\\\limsup_{t\to\infty}z(t)&=\lim_{T\to\infty}\sup_{t\ge T}z(t)=4,\\\liminf_{t\to\infty}z(t)&=\lim_{T\to\infty}\inf_{t\ge T}z(t)=2.\end{aligned}
```

## eq-076.svg

```tex
emk=8>6=d\beta,\qquad \lambda_{\rm inv}=0.5>0.
```

## eq-077.svg

```tex
\begin{aligned}C_W&=\max_{u\ge0}0.4u(2.5+0.3u-0.04u^2),\\u_{\max}&=\frac{0.6+\sqrt{0.36+1.2}}{0.24}\approx7.704165,\\C_W&\approx7.510276.\end{aligned}
```

## eq-078.svg

```tex
\begin{aligned}\mathcal B(E_1)&=(0,\infty)\times\{0\}\quad(emk>d\beta),\\\mathcal B(E_1)&=(0,\infty)\times[0,\infty)\quad(emk\le d\beta).\end{aligned}
```

## eq-079.svg

```tex
\boxed{emk>d\beta}
```
