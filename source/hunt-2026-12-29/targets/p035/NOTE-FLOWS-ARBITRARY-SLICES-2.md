*Part 2 of 3 of the text on flows with arbitrary slices (Sections 5 to 10). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-FLOWS-ARBITRARY-SLICES.md`](NOTE-FLOWS-ARBITRARY-SLICES.md), contains the statements, the table of contents and the information on the audits.*

# Part 2. Local estimates; windows against the clock

In 3.1 $`𝗐`$ is a law on $`𝕋`$, in (C4) and Lemma 10 below it is a law on $`ℝ`$. For periodic integrands the law may be projected to $`𝕋`$.

## 5. Kernels for bounded times

In this part $`\int`$ without limits is an integral over $`ℝ`$. For a small absolute constant $`c_1>0`$, which is chosen smaller than the finitely many exponents that occur in the applications of (5.4), let
```math
\mathrm{Gauss}(f)(y,n)=\int l(z,n)^{-1}e^{-c_1\vartheta_n(y,z)^2}f(z)\,dz .
```
By (1.3), if one factor decays at infinity,
```math
\int v_1Lv_2=-\int Dv_1\,Dv_2,\qquad\int v_1\,(D-\tfrac a2)v_2=-\int(Dv_1+a\,v_1)\,v_2 .\qquad(5.1)
```

Fix $`n`$, and let $`\theta=\theta(y)=\int_{y_0}^ydz/l(z,n)`$ with any fixed $`y_0`$, $`\bar l(\cdot,t)=l(\cdot,t)/l(\cdot,n)`$, $`n\le t\le n+5`$. Then $`\log\,\bar l=\frac12\int_n^t\gamma\,d\tau\in[0,\frac{10}3]`$, and at the time $`t`$ $`D=\bar l\,\partial_\theta`$.

*All $`\theta`$-derivatives of $`\bar l,a,k`$ are bounded by absolute constants.* By Lemma 3 and $`\gamma=𝔢-\frac {𝔭}2`$, $`k=\frac23-𝔭`$, $`Da=\frac {𝔢}2-𝔭`$, the functions $`D^j\gamma,D^jk,D^ja`$ are bounded ($`D`$ at the respective time $`\tau`$). As $`\partial_\theta=\bar l^{-1}D`$, induction on $`j`$ gives bounds for $`\partial_\theta^j\log\,\bar l=\frac12\int_n^t\partial_\theta^j\gamma\,d\tau`$, and then for $`\partial_\theta^ja,\partial_\theta^jk`$.

So on $`ℝ_\theta\times[n,n+5]`$ the operators $`L=\bar l^2\partial_\theta^2+(\bar l\,\partial_\theta\bar l+\frac a2\bar l)\partial_\theta`$ and $`𝒜_N=D^2-\frac32aD-(2k+N)`$, $`N\ge0`$ (we use $`N=24`$ and $`N=0`$), are uniformly parabolic, with coefficients that are smooth in $`\theta`$ and continuous in $`t`$, all bounds being absolute (for fixed $`N`$).

Let $`𝒦(y,t;z,t')`$, $`t<t'`$, be the density with respect to $`dz`$ of $`Y_{t'}`$ given $`Y_t=y`$; let $`\Gamma(y,t';z,t)`$ be the fundamental solution of $`\partial_nv=𝒜_Nv`$, i.e. $`v(y,t')=\int\Gamma(y,t';z,t)v(z,t)dz`$. Let $`x=t'-t\le5`$.

**Lemma 8 (kernels).** For $`n\le t<t'\le n+5`$ and $`i,j\in\{0,1\}`$
```math
|D_y^iD_z^j𝒦(y,t;z,t')|\le C\,x^{-\frac{1+i+j}2}\,l(z,n)^{-1}\,e^{-c\,\vartheta_n(y,z)^2/x},\qquad(5.2)
```
```math
𝒦(y,t;z,t')\ge c\,l(z,n)^{-1}\quad\text{if }x\ge1,\ \vartheta_n(y,z)\le8 .\qquad(5.3)
```
(5.2) for $`i=j=0`$ and (5.3) hold for $`\Gamma`$, too. Let $`0\le d\le K_0`$ be bounded and measurable, and let $`𝒦^d`$ be the kernel of $`Y`$ killed at the rate $`d`$. Then $`e^{-K_0x}𝒦\le𝒦^d\le𝒦`$, and (5.2) with $`i=0`$, $`j=1`$ holds for $`𝒦^d`$ (the constant $`C`$ depends on $`K_0`$, the exponent $`c`$ does not).

*Proof.* In the coordinate $`\theta`$ the path $`Y`$ solves a stochastic differential equation with the diffusion coefficient $`\sqrt2\,\bar l`$ and a bounded drift, and both are smooth in $`\theta`$ with absolute bounds. (The densities with respect to $`dz`$ and $`d\theta(z)`$ differ by the factor $`1/l(z,n)`$, and $`|D_z(1/l(z,n))|\le C/l(z,n)`$.) So for $`𝒦`$ the estimates (5.2), $`i+j\le1`$, and (5.3) are contained in S. Menozzi, A. Pesce, X. Zhang, *Density and gradient estimates for non degenerate Brownian SDEs with unbounded measurable drift*, arXiv:2006.07158v1, Theorem 1.2(i), (ii), (iv). (The Gaussian functions there are centred at the image of the starting point under the flow of the drift. As the drift is bounded, this point moves at most by $`Cx`$, which changes only the constants.) After a reversal of time $`\partial_nv=𝒜_Nv`$ is the backward equation of a path of the same kind with the bounded potential $`-(2k+N)`$. So by the Feynman–Kac formula $`\Gamma`$ is comparable with the density of this path, and (5.2), $`i=j=0`$, and (5.3) hold for $`\Gamma`$, too. For $`i=j=1`$ let $`\tau=\frac{t+t'}2`$; by the semigroup property $`D_yD_z𝒦=\int D_y𝒦(y,t;\zeta,\tau)\,D_z𝒦(\zeta,\tau;z,t')\,d\zeta`$, and the convolution of the two Gaussian bounds gives $`Cx^{-1}x^{-1}x^{\frac12}`$.

The bounds for $`𝒦^d`$ without derivatives are clear from the Feynman–Kac formula. By Duhamel's formula
```math
𝒦^d(y,t;z,t')=𝒦(y,t;z,t')-\int_t^{t'}\!\!\int𝒦^d(y,t;\zeta,\tau)\,d(\zeta,\tau)\,𝒦(\zeta,\tau;z,t')\,d\zeta\,d\tau .
```
Apply $`D_z`$. As $`𝒦^d\le𝒦`$, the inner integral is at most $`C(t'-\tau)^{-\frac12}x^{-\frac12}l(z,n)^{-1}e^{-c\vartheta_n(y,z)^2/x}`$ (convolution of Gaussian functions, one additional factor $`(t'-\tau)^{-1/2}`$ from $`D_z`$), and $`\int_t^{t'}(t'-\tau)^{-\frac12}d\tau=2x^{\frac12}`$. $`\square`$

**(5.4)** Let $`c>0`$ be given and $`c_1`$ small compared with $`c`$. For $`0\le i\le4`$, $`1\le p<\infty`$, and every $`v`$
```math
\int_{n+i}^{n+i+1}\!\!\int l(z,n)^{-1}e^{-c\,\vartheta_n(y,z)^2}|v(z,t)|^p\,dz\,dt\le C\,\mathrm{Gauss}\bigl(\langle v\rangle_p^p(\cdot,n+i)\bigr)(y,n),
```
and $`\|v\|_{L^p(\{|\theta(z)-\theta(y')|\le1\}\times[n+i,n+i+1])}\le C\int_{\vartheta_n(y',z)\le1}\langle v\rangle_p(z,n+i)\frac{dz}{l(z,n)}`$ for the norm with respect to $`d\theta\,dt`$.

*Proof.* $`\vartheta_{n+i}\le\vartheta_n`$ and $`l(\cdot,n+i)`$ is comparable to $`l(\cdot,n)`$. So every point $`(z,t)`$ of the strip lies in the cells of all $`(z',n+i)`$ with $`\vartheta_n(z,z')\le1`$, and $`e^{-c\vartheta_n(y,z)^2}\le Ce^{-c_1\vartheta_n(y,z')^2}`$ for them. Fubini. For the second assertion cover the set by a bounded number of sets of small $`\vartheta_n`$-diameter; each is contained in the cells of all $`(z,n+i)`$, $`z`$ in a set of $`\vartheta_n`$-length $`\ge c`$. $`\square`$

**(5.5) $`L^p`$ estimate.** Let $`1<p<\infty`$, $`\chi`$ with compact support in $`ℝ\times[n,n+4]`$, and $`v(y,t)=2\int_t^{n+4}\int(D_z𝒦+a𝒦)(y,t;z,t')\,\chi(z,t')\,dz\,dt'`$. Then $`\|Dv\|_{L^p(d\theta dt)}\le C_p\|\chi\|_{L^p(d\theta dt)}`$.

*Proof.* By (5.1) $`v`$ is the solution of $`-\partial_tv=Lv-2(D-\frac a2)\chi`$, $`v(n+4)=0`$. $`p=2`$: multiply by $`v\,l(\cdot,n)^{-1}`$ and integrate (energy inequality, Gronwall). For general $`p`$: $`Dv=T\chi`$ with a kernel (with respect to $`d\theta\,dt'`$) which is bounded by $`Cx^{-3/2}e^{-c|\theta-\theta'|^2/x}`$, and whose first $`\theta`$- and $`\theta'`$-derivatives and $`t,t'`$-derivatives satisfy the same bound with the additional factors $`x^{-1/2}`$ and $`x^{-1}`$ (interior regularity for $`𝒦`$ on cylinders of the size $`cx^{1/2}`$, first in the variables $`(y,t)`$ and then in $`(z,t')`$, gives the bounds $`|D_y^iD_z^j𝒦|\le C_{ij}x^{-\frac{1+i+j}2}l(z,n)^{-1}e^{-c\vartheta_n(y,z)^2/x}`$ for all $`i,j`$; the time derivatives are expressed by the equations). So $`T`$ is a Calderón–Zygmund operator for the parabolic metric. (In the coordinate $`\theta`$ we have $`Lv=\partial_\theta(\bar l^2\partial_\theta v)+\bar l^2(\partial_\theta\log\,l(\cdot,n))\,\partial_\theta v`$ and $`(D-\frac a2)\chi=\partial_\theta(\bar l\chi)-(\partial_\theta\bar l+\frac a2)\chi`$. So the statement is also a special case of N. V. Krylov, arXiv:math/0511731v1, Theorem 2.4.) $`\square`$

## 6. Local estimates on unit cells

Let $`u,\chi,\bar\chi`$ be smooth, real, 1-periodic in $`y`$, $`u=\chi=\bar\chi=0`$ for large $`n`$, and for $`n\ge n_0`$
```math
-\partial_nu=Lu-2(D-\tfrac a2)\chi+\bar\chi .\qquad(6.1)
```

**Lemma 9.** The following statements (C1) to (C4) are true.

**(C1)** Let $`𝖲_i:=\mathrm{Gauss}\bigl((\langle\chi\rangle_1+\langle \bar\chi\rangle_1)(\cdot,n+i)\bigr)(\cdot,n+i-1)`$. Then for $`n\ge n_0`$
```math
\begin{aligned}
\langle Du\rangle_{5/4}(y,n)&\le C\sum_{i=0}^3\mathrm{Gauss}\bigl((\langle\chi\rangle_{5/4}+\langle \bar\chi\rangle_1)(\cdot,n+i)\bigr)(y,n)\\
&\quad +C\sum_{i\ge4}\mathrm{Gauss}\Bigl(z\mapsto𝔼_{(n+2,z)}\bigl[e^{-\frac12\int_{n+2}^{n+i-1}V}\,𝖲_i(Y_{n+i-1})\bigr]\Bigr)(y,n).
\end{aligned}
```

*Proof.* Let $`p=\frac54`$. Let $`u=\sum_{i\ge0}u_i`$, $`u_i`$ = the solution for the sources multiplied by $`𝟏[n+i\le t<n+i+1]`$ (a finite sum).

*Near sources.* $`v=u_0+\dots+u_3`$ vanishes at $`n+4`$. *Part from $`\bar\chi`$:* $`|Dv(y',t)|\le\int_t^{n+4}\int|D_y𝒦(y',t;z,t')||\bar\chi(z,t')|dz\,dt'`$. For fixed $`(z,t')`$, by (5.2), the $`L^p(d\theta(y')dt)`$-norm over the cell of $`(y,n)`$ of $`|D_y𝒦(\cdot,\cdot;z,t')|`$ is at most $`C\,l(z,n)^{-1}e^{-c\vartheta_n(y,z)^2}`$: if $`\vartheta_n(y,z)\ge2`$ the kernel is bounded by this on the cell, and if $`\vartheta_n(y,z)<2`$ then $`\int_0^4\int x^{-p}e^{-cp\theta^2/x}d\theta\,dx\le C\int_0^4x^{\frac12-p}dx<\infty`$, since $`p<\frac32`$. By Minkowski's inequality and (5.4) this part is $`\le C\sum_{i\le3}\mathrm{Gauss}(\langle \bar\chi\rangle_1(\cdot,n+i))(y,n)`$.

*Part from $`\chi`$:* write $`\chi=\sum_{\mu\inℤ}\chi_\mu`$ with $`\chi_\mu=\chi\,𝟏[\theta(z)-\theta(y)\in[\mu,\mu+1)]`$ (the formula in (5.5) makes sense for such functions). For $`|\mu|\le3`$ use (5.5) and the second part of (5.4). For $`|\mu|\ge4`$ the distance from the cell is $`\ge1`$, so $`|D_yD_z𝒦|+|D_y𝒦|\le C\,l(z,n)^{-1}e^{-c\vartheta_n(y,z)^2}`$ for all $`x\in(0,4]`$, and (5.4) with $`p=1`$ applies; $`\langle\chi\rangle_1\le C\langle\chi\rangle_p`$.

*Far sources, $`i\ge4`$.* Let $`t_i=n+i-1`$. For $`t'\in[n+i,n+i+1]`$ we have $`t'-t_i\in[1,2]`$; by (5.1) $`Du_i(y',t_i)=\int\!\int[2D_y(D_z𝒦+a𝒦)\chi+D_y𝒦\,\bar\chi]\,dz\,dt'`$, and (5.2), (5.4) (with $`t_i`$ in place of $`n`$) give $`|Du_i(\cdot,t_i)|\le C𝖲_i`$. For $`t<n+i`$, $`u_i`$ solves $`-\partial_tu_i=Lu_i`$, so $`j=Du_i`$ solves $`\partial_tj=-Lj+\frac V2j`$ by (4.2), and by (4.3)
```math
|Du_i|(z,n+2)\le C\,𝔼_{(n+2,z)}\bigl[e^{-\frac12\int_{n+2}^{t_i}V}\,𝖲_i(Y_{t_i})\bigr]=:H_i(z)
```
($`t_i\ge n+3`$). For $`t\in[n,n+1]`$, omitting the factor $`e^{-\frac12\int V}\le1`$, $`|Du_i|(y',t)\le\int𝒦(y',t;z,n+2)H_i(z)dz`$, where $`n+2-t\in[1,2]`$. For $`\vartheta_n(y,y')\le1`$ this is $`\le C\,\mathrm{Gauss}(H_i)(y,n)`$ by (5.2). Sum over $`i`$. $`\square`$

**(C3)** For every $`(y,n)`$, $`n\ge n_0`$, there is a number $`c_*`$ with $`|c_*|\le C\langle u\rangle_1(y,n)`$ and $`\langle u-c_*\rangle_1(y,n)\le C(\langle Du\rangle_1+\langle\chi\rangle_1+\langle \bar\chi\rangle_1)(y,n)`$.

*Proof.* Let $`\theta(y)=0`$, $`\beta\ge0`$ a fixed smooth function of $`\theta`$ with support in $`(-1,1)`$, $`\int\beta\,d\theta=1`$, $`\bar u(t)=\int\beta\,u(\cdot,t)\,d\theta`$, $`c_*=\int_n^{n+1}\bar u(t)dt`$. The first assertion is clear. For $`|\theta|\le1`$ $`|u(\cdot,t)-\bar u(t)|\le\int_{-1}^1|\partial_\theta u|d\theta\le\int_{-1}^1|Du|\,d\theta`$. With $`\tilde\beta=\beta/l(\cdot,n)`$ (so $`\beta\,d\theta=\tilde\beta\,dy`$), (6.1) and (5.1),
```math
\bar u'(t)=\int\tilde\beta\,\partial_tu\,dy=\int\bigl[D\tilde\beta\,Du-2(D\tilde\beta+a\tilde\beta)\chi-\tilde\beta \bar\chi\bigr]dy,\qquad|\bar u'(t)|\le C\int_{-1}^1(|Du|+|\chi|+|\bar\chi|)\,d\theta .
```
So $`|\bar u(t)-c_*|\le\int_n^{n+1}|\bar u'|`$. Integrate over the cell. $`\square`$

**(C2)** If $`|u|\le A_1`$, then for $`n\ge n_0`$
```math
A_1^{-1}\langle Du\rangle_2^2(y,n)\le C\sum_{i=0,1}\mathrm{Gauss}\bigl((\langle Du\rangle_1+\langle\chi\rangle_1+A_1^{-1}\langle\chi\rangle_2^2+\langle \bar\chi\rangle_1)(\cdot,n+i)\bigr)(y,n).
```

*Proof.* Let $`\bar u(t)`$ be as before, $`c_*=\frac12\int_n^{n+2}\bar u`$, $`v=u-c_*`$; so $`|v|\le2A_1`$. Let $`𝗀=l(\cdot,n)^{-1}e^{-c'\theta^2}`$, $`𝗀_2=l(\cdot,n)^{-1}e^{-c'\theta^2/2}`$; $`|D𝗀|+|a|𝗀\le C𝗀_2`$ for $`t\in[n,n+2]`$.

*Weighted Poincaré inequality:*
```math
\int_n^{n+2}\!\!\int𝗀_2|v|\,dy\,dt\le C\int_n^{n+2}\!\!\int𝗀_2(|Du|+|\chi|+|\bar\chi|)\,dy\,dt .\qquad(6.2)
```
Indeed $`|v(\theta,t)|\le|\bar u(t)-c_*|+\int_{-1}^1|Du|d\theta'+\int_{[0,\theta]}|Du|d\theta'`$ ($`[0,\theta]`$ the interval between $`0`$ and $`\theta`$). The first two terms are estimated as in the proof of (C3), and $`\int e^{-c'\theta^2/2}\int_{[0,\theta]}|Du|d\theta'd\theta=\int|Du|(\theta')\int_{|\theta|\ge|\theta'|,\,\theta\theta'\ge0}e^{-c'\theta^2/2}d\theta\,d\theta'\le C\int|Du|e^{-c'\theta'^2/2}d\theta'`$.

*Energy.* By (6.1), (5.1)
```math
\begin{aligned}
\frac d{dt}\int𝗀 v^2&=2\int D(𝗀 v)Dv-4\int(D(𝗀 v)+a𝗀 v)\chi-2\int𝗀 v\bar\chi\\
&\ge\ \int𝗀(Dv)^2-C\int𝗀\chi^2-CA_1\int𝗀_2(|Du|+|\chi|+|\bar\chi|).
\end{aligned}
```
Here $`2\int vD𝗀 Dv`$ and the terms $`vD𝗀\,\chi`$, $`a𝗀 v\chi`$ are estimated with $`|v|\le2A_1`$, and $`4𝗀|Dv||\chi|\le𝗀(Dv)^2+4𝗀\chi^2`$. Multiply by $`\zeta(t)=\min(1,n+2-t)`$ and integrate over $`[n,n+2]`$:
```math
\int_n^{n+2}\zeta\frac d{dt}\int𝗀 v^2=-\int𝗀 v^2(n)+\int_{n+1}^{n+2}\!\!\int𝗀 v^2\le2A_1\int_n^{n+2}\!\!\int𝗀_2|v| .
```
With (6.2): $`\int_n^{n+1}\int𝗀(Du)^2\le CA_1\int_n^{n+2}\int𝗀_2(|Du|+|\chi|+|\bar\chi|)+C\int_n^{n+2}\int𝗀\chi^2`$. Divide by $`A_1`$ and use (5.4) ($`c_1`$ small compared with $`c'`$). $`\square`$

**(C4)** Let $`0\le d\le K_0`$ be smooth, and let instead of (6.1)
```math
-\partial_nu=Lu-2(D-\tfrac a2)\chi+\bar\chi-d\,u\qquad(n\ge n_0).
```
For every $`(y_*,n_*)`$, $`n_*\ge n_0`$, there is a positive measure of mass $`\le2`$, depending only on $`(y_*,n_*)`$, $`d`$ and the geometry, such that, if $`𝗐`$ is the law of $`Y`$ with this initial measure at the time $`n_*+1`$, killed at the rate $`d`$,
```math
\langle u\rangle_1(y_*,n_*)\le C\sum_{i=0,1}\mathrm{Gauss}\bigl((\langle\chi\rangle_1+\langle \bar\chi\rangle_1)(\cdot,n_*+i)\bigr)(y_*,n_*)+C\sum_{i\ge2}\int 𝗐(z,n_*+i-1)\,𝖲_i(z)\,dz ,
```
$`𝖲_i`$ as in (C1) with $`n_*`$ in place of $`n`$. Here $`C`$ depends on $`K_0`$.

*Proof.* Let $`𝗐_0(z)=l(z,n_*)^{-1}𝟏[\vartheta_{n_*}(y_*,z)\le1]`$, $`\int 𝗐_0=2`$. For $`t'\in[n_*,n_*+1]`$ let $`𝗐^{t'},\tilde {𝗐}^{t'}`$ be the solutions of $`\partial_t𝗐=L𝗐-d𝗐`$, $`t\ge t'`$, with the initial values $`\mathrm{sgn}(u(\cdot,t'))\,𝗐_0`$ and $`𝗐_0`$ at $`t'`$. As $`L`$ is symmetric, $`𝗐^{t'}(z,t)=\int 𝗐^{t'}(y,t'')𝒦^d(y,t'';z,t)dy`$ for $`t'\le t''<t`$, and $`|𝗐^{t'}|\le\tilde {𝗐}^{t'}`$. By (5.1) $`\frac d{dt}\int 𝗐^{t'}u=-\int[2(D𝗐^{t'}+a𝗐^{t'})\chi+𝗐^{t'}\bar\chi]`$; since $`u=0`$ for large $`t`$,
```math
\int 𝗐_0\,|u(\cdot,t')|\,dz=\int_{t'}^\infty\!\!\int\bigl[2(D𝗐^{t'}+a𝗐^{t'})\chi+𝗐^{t'}\bar\chi\bigr]\,dz\,dt .\qquad(6.3)
```
The integral of the left side over $`t'\in[n_*,n_*+1]`$ is $`\langle u\rangle_1(y_*,n_*)`$.

*$`t\le n_*+2`$.* By Lemma 8 for $`𝒦^d`$ and $`\int_{|\theta'|\le1}x^{-1}e^{-c(\theta-\theta')^2/x}d\theta'\le Cx^{-\frac12}e^{-c'\theta^2}`$ ($`x=t-t'\le2`$): $`|D𝗐^{t'}|+|𝗐^{t'}|\le C(t-t')^{-\frac12}l(z,n_*)^{-1}e^{-c\vartheta_{n_*}(y_*,z)^2}`$. The integral over $`t'`$ removes the singularity; then (5.4) gives the first sum.

*$`t\in[n_*+i,n_*+i+1]`$, $`i\ge2`$.* With $`t''=n_*+i-1`$, $`t-t''\in[1,2]`$, Lemma 8 gives $`|D𝗐^{t'}|(z,t)+|𝗐^{t'}|(z,t)\le C\int\tilde {𝗐}^{t'}(y,t'')\,l(z,t'')^{-1}e^{-c\vartheta_{t''}(y,z)^2}dy`$. Insert this in (6.3) and use (5.4) at the time $`t''`$: the contribution is $`\le C\int\tilde {𝗐}^{t'}(y,t'')𝖲_i(y)\,dy`$. Now $`𝗐:=\int_{n_*}^{n_*+1}\tilde {𝗐}^{t'}dt'`$, considered for $`t\ge n_*+1`$, solves $`\partial_t𝗐=L𝗐-d𝗐`$, and $`\int 𝗐(n_*+1)\le2`$. $`\square`$

## 7. Windows against the clock

Let $`N=24`$ and $`n_1=n_0-3`$. Let $`Q,Z\ge0`$ be smooth functions of $`(y,n)`$, 1-periodic in $`y`$, with
```math
\partial_nQ=D^2Q-\tfrac32aDQ-2kQ-Z .
```
Let $`\bar Q`$ be the solution of $`\partial_n\bar Q=D^2\bar Q-\frac32aD\bar Q-2k\bar Q-N(\bar Q-Q)`$, $`n\ge n_1`$, $`\bar Q(n_1)=Q(n_1)`$, and $`\Delta:=\frac12(Z+N(\bar Q-Q))`$. We suppose that $`\Delta\le C`$ with an absolute constant $`C`$. (In Part 3 $`Q`$ and $`Z`$ are the functions of Section 8, and $`\Delta`$ is the clock.) For $`R_0>0`$ let
```math
\mathrm{Win}f(y,n)=\int l(z,n)^{-1}e^{-R_0\vartheta_n(y,z)}f(z,n)\,dz .
```

**Lemma 10 (windows).** There is an absolute constant $`R_0^*`$ such that for all $`R_0\ge R_0^*`$, $`0<\kappa\le1`$, $`n_*\ge n_0`$, and every $`𝗐`$ which is the law of $`Y`$, started with a measure of mass $`\le C`$ at the time $`n_*+1`$ and killed at the rate $`\kappa\Delta`$,
```math
\sum_{j\ge1}\int 𝗐\;\mathrm{Win}\bigl(\langle Z\rangle_1+\langle\Delta\rangle_1\bigr)(\cdot,n_*+j)\,dy\le\frac{C(R_0)}\kappa .
```

*Proof.* $`\frac d{dn}\int 𝗐=-\kappa\int 𝗐\Delta`$, so $`\kappa\int_{n_*+1}^\infty\int 𝗐\Delta\le C`$. $`B=\bar Q-Q`$ solves $`\partial_nB=𝒜_NB+Z`$, $`B(n_1)=0`$. So $`B\ge0`$, $`\frac N2B\le\Delta`$, and it suffices to bound the sum by $`C\int_{n_*+1}^\infty\int 𝗐B`$.

Let $`m=n_*+j`$, $`j\ge1`$; then $`m-1\ge n_0>n_1`$. Put $`f_m(x)=B(x,m-1)+\int_{m-1}^{m+1}Z(x,t)\,dt`$.

**(1)** For $`t\in[m,m+1]`$ $`B(z',t)=\int\Gamma(z',t;x,m-1)B(x,m-1)dx+\int_{m-1}^t\int\Gamma(z',t;x,\tau)Z(x,\tau)dx\,d\tau`$. Integrate over the cell of $`(z,m)`$. By (5.2) for $`\Gamma`$ (applied with $`m-1`$ in place of $`n`$; $`l(\cdot,m-1)`$, $`l(\cdot,m)`$ are comparable, $`\vartheta_m\le\vartheta_{m-1}`$), and since $`\int\!\int(t-\tau)^{-\frac12}e^{-c\theta^2/(t-\tau)}d\theta\,dt`$ over bounded times is finite,
```math
(\langle Z\rangle_1+\langle\Delta\rangle_1)(z,m)\le C\int l(x,m)^{-1}e^{-c\vartheta_m(z,x)^2}f_m(x)\,dx .
```
Since $`\int l(z,m)^{-1}e^{-R_0\vartheta_m(y,z)-c\vartheta_m(z,x)^2}dz\le C(R_0)e^{-R_0\vartheta_m(y,x)}`$,
```math
\mathrm{Win}(\langle Z\rangle_1+\langle\Delta\rangle_1)(y,m)\le C(R_0)\sum_{i\ge1}e^{-R_0(i-1)}I_i(y),\qquad I_i(y)=\int_{\vartheta_m(y,x)\le i}f_m(x)\,\frac{dx}{l(x,m)} .\qquad(7.1)
```
**(2)** *Let $`i\ge1`$, $`t\in[m+i+3,m+i+4]`$, $`\vartheta_t(y,y'')\le1`$. Then $`B(y'',t)\ge c_2^{\,i}I_i(y)`$.*

By Duhamel's formula it is enough to show $`\Gamma(y'',t;x,\tau)\ge c_2^{\,i}/l(x,m)`$ for $`\tau\in[m-1,m+1]`$, $`\vartheta_m(y,x)\le i`$. Consider the following chain of $`i+2`$ steps from $`(x,\tau)`$ to $`(y'',t)`$, all of time lengths in $`[1,2]`$: first a step in which the place $`x`$ is kept (it ends at a time $`\ge m`$); then $`i`$ steps from $`x`$ to $`y`$, each over a $`\vartheta_m`$-distance $`\le1`$; then the step from $`y`$ to $`y''`$. The total time $`t-\tau`$ lies in $`[i+2,i+5]\subset[i+2,2i+4]`$ ($`i\ge1`$), so such time lengths exist. Distances do not increase with time, so the $`i`$ steps have $`\vartheta`$-length $`\le1`$ at their own starting times; at the beginning of the last step $`\vartheta(y,y'')\le e^{4/3}\vartheta_t(y,y'')\le4`$, because $`\frac12\int\gamma\le\frac43`$ over a time $`\le2`$. In every intermediate step integrate over the points at $`\vartheta`$-distance $`\le\frac12`$, at the end time of the step, from the prescribed point; by (5.3) for $`\Gamma`$ every step contributes a factor $`\ge c`$. As $`l(x,\cdot)`$ is nondecreasing and changes by at most a constant factor between $`m-1`$ and $`m+1`$, the claim follows.

**(3)** By Lemma 5(ii) and $`\kappa\Delta\le C`$, the path $`Y`$ started at $`y`$ at the time $`m`$ is alive at the time $`t\in[m+i+3,m+i+4]`$ and satisfies $`\vartheta_t(y,Y_t)\le1`$ with probability $`\ge c_3^{\,i}`$. On this event $`I_i(y)\le c_2^{-i}B(Y_t,t)`$ by (2). Hence
```math
\int 𝗐(\cdot,m)\,I_i\,dy\le C_6^{\,i}\int 𝗐(\cdot,t)\,B(\cdot,t)\,dy\qquad(m+i+3\le t\le m+i+4).
```
Take the mean over $`t`$. For fixed $`i`$ and $`m=n_*+j`$, $`j\ge1`$, these time intervals are disjoint up to end points and contained in $`[n_*+1,\infty)`$. So $`\sum_{j\ge1}\int 𝗐\,I_i(\cdot,n_*+j)\,dy\le C_6^{\,i}\int_{n_*+1}^\infty\int 𝗐B`$. By (7.1) the sum in Lemma 10 is at most $`C(R_0)\sum_{i\ge1}e^{-R_0(i-1)}C_6^{\,i}\int\int 𝗐B`$, and $`\int\int 𝗐B\le\frac2N\int\int 𝗐\Delta\le\frac C\kappa`$. With $`R_0^*=1+\log\,C_6`$ the series converges. $`\square`$

# Part 3. The law

*Conventions for Parts 3 and 4.* $`\lambda_0`$ is smooth, positive and 1-periodic, as in Part 1. $`'=\partial_y`$, $`\sigma=-s`$. Functions of $`y`$ are 1-periodic, and $`\int`$ without limits is $`\int_0^1dy`$ again; we write $`\int_{ℝ}`$ if kernels are involved. We often use $`(𝖼\lambda)'=-𝖼'\lambda`$. $`C_M`$ denotes constants which depend on the number $`M`$ of Section 10. $`\nu`$ is an arbitrary natural number; no constant depends on it.

## 8. The registers

**8.1. Definitions.** For functions $`v(y,s)`$ let
```math
ℛ[v]:=s\bigl[(𝖼v')'-2(𝖼'v)'-\partial_sv\bigr]=D^2v-\tfrac32a\,Dv-2k\,v-\partial_nv .\qquad(8.1)
```
So $`ℛ[\alpha]=0`$. Let $`h:ℝ\to\ell_2^{\,\nu}`$ be smooth, 1-periodic, $`|h'|\le1`$; let $`h_s`$ be the solution of $`\partial_sh=𝖼h''-2𝖼'h'`$, $`h_{s=0}=h`$ (so $`h_s(y)=𝔼[h(𝖷_0)|𝖷_s=y]`$ with the process $`𝖷`$ of Section 1), and
```math
G=h_s',\qquad g=G/\alpha,\qquad Q=\alpha|g|^2=|G|^2/\alpha,\qquad Z=2\alpha|Dg|^2 .
```
(We call $`Q`$, and the function $`\bar Q`$ of Lemma 11, *registers*.) $`ℛ[G]=0`$. For a unit vector $`v`$ the functions $`\alpha\pm\langle v,G\rangle`$ solve $`ℛ=0`$ and are $`\ge0`$ at $`s=0`$; so $`|G|\le\alpha`$, $`|g|\le1`$, $`Q\le\alpha`$. For smooth $`f(y,n)`$: $`ℛ[\alpha f]=\alpha\bigl(D^2f+(2\frac{D\alpha}\alpha-\frac32a)Df-\partial_nf\bigr)`$. As $`ℛ[\alpha g]=0`$, we get for every $`C^2`$-function $`\Phi`$ on $`\ell_2^{\,\nu}`$
```math
ℛ[\alpha\,\Phi(g)]=\alpha\,\Phi''(g)[Dg,Dg],\qquad\text{in particular}\quadℛ[Q]=Z .\qquad(8.2)
```

For $`P=(y_1,n)`$ let $`𝒞(P)=\{(y,n'):|y-y_1|\le l(y_1,n),\ n-1\le n'\le n\}`$ and $`\bar\alpha(P)=\sup_{𝒞(P)}\alpha`$. Since $`\varphi_M`$ is log-Lipschitz (constant $`M`$) and $`\ge\alpha`$,
```math
\alpha\le\bar\alpha\le C_M\varphi_M .\qquad(8.3)
```

**Lemma 11 (registers).** (i) $`|D\alpha|^2+|DG|^2\le C\alpha\bar\alpha`$; hence $`\alpha|Dg|\le C\bar\alpha`$ and $`Z\le C\bar\alpha\le C`$.

(ii) Let $`N=24`$, $`n_1\inℝ`$, and let $`\bar Q`$ be the solution of
```math
ℛ[\bar Q]=N(\bar Q-Q)\quad(n\ge n_1),\qquad\bar Q(n_1)=Q(n_1).\qquad(8.4)
```
Then $`0\le Q\le\bar Q\le\alpha`$, and $`|DQ|+|D\bar Q|\le C\bar\alpha`$ for $`n\ge n_1+1`$.

*Proof.* (i) Let $`\beta=\alpha`$ or $`\beta=\alpha\pm\langle v,G\rangle`$, $`|v|=1`$. $`\beta\ge0`$ solves the linear equation $`ℛ[\beta]=0`$, whose coefficients are bounded with all derivatives on unit cylinders (Section 2.1, Lemma 3), and $`\beta\le2\alpha`$. So $`|D^2\beta|\le C\bar\alpha(P)`$ at the points $`(y,n)`$ with $`|y-y_1|\le\frac12l(y_1,n)`$. In arc length $`\theta`$ at the time $`n`$, Taylor's formula and $`\beta\ge0`$ give $`|D\beta(P)|\,\theta\le\beta(P)+C\bar\alpha(P)\theta^2`$ for $`0\le\theta\le c`$. Choose $`\theta=c(\beta(P)/2\bar\alpha(P))^{1/2}`$: $`|D\beta(P)|^2\le C\beta(P)\bar\alpha(P)\le C\alpha\bar\alpha`$. Now $`\alpha Dg=DG-gD\alpha`$, so $`Z=2|DG-gD\alpha|^2/\alpha\le C\bar\alpha`$ and $`\alpha|Dg|\le C(\alpha\bar\alpha)^{1/2}`$.

(ii) $`\alpha-\bar Q=:v`$ satisfies $`\partial_nv=D^2v-\frac32aDv-2kv-Nv+N(\alpha-Q)`$, $`v(n_1)\ge0`$, and $`B=\bar Q-Q`$ satisfies $`\partial_nB=D^2B-\frac32aDB-2kB-NB+Z`$, $`B(n_1)=0`$; by the maximum principle $`v,B\ge0`$. $`DQ=2\langle g,DG\rangle-|g|^2D\alpha`$. For $`D\bar Q`$ use the interior estimate for the linear equation (8.4), $`0\le Q,\bar Q\le\alpha`$ on $`𝒞(P)`$. $`\square`$

**8.2. The clock.** Let $`\Delta:=\frac12\bigl(Z+N(\bar Q-Q)\bigr)`$. We call $`\Delta`$ the *clock*; $`\kappa\Delta`$ will be the rate of the damping in (9.3). We have $`0\le\Delta\le C\bar\alpha\le C`$, and by (8.2), (8.4)
```math
ℛ\bigl[\tfrac12(Q+\bar Q)\bigr]=\Delta .\qquad(8.5)
```

**Lemma 12 (energy).** Let $`W=s/𝖼`$ $`(=s𝖼\lambda)`$. Let $`q:ℝ\to\ell_2^{\,\nu}`$ be smooth, 1-periodic, $`q_s`$ the solution of $`\partial_sq=𝖼q''-2𝖼'q'`$, $`q_{s=0}=q`$, and $`\dot G=q_s'`$. Then
```math
2\int_{-\infty}^\infty\!\!\int W|\dot G|^2\,dy\,dn\le\int|q|^2\lambda_0\,dy .\qquad(8.6)
```
If $`ℛ[f]=N(f-f_1)`$ for $`n\ge n_1`$, $`f(n_1)=f_1(n_1)`$, $`|f_1|\le2|\dot G|`$, then $`\int_{n_1}^\infty\int Wf^2\,dy\,dn\le C\int|q|^2\lambda_0\,dy`$.

*Proof.* Note $`ds\,𝖼\lambda=dn\,W`$. By $`\partial_s\lambda=(𝖼\lambda)''`$, $`(𝖼\lambda)'=-𝖼'\lambda`$ and integration by parts, $`\frac d{ds}\int\lambda|q_s|^2=-2\int 𝖼\lambda|q_s'|^2`$; this gives (8.6). We have $`DW=-aW`$ and $`\partial_nW=(2-\gamma)W\le2W`$. For a solution of $`\partial_nf=D^2f-\frac32aDf-2kf-N_2f+N_2f_1`$ ($`N_2\in\{0,N\}`$) we get by (1.3)
```math
\begin{aligned}
\frac d{dn}\int Wf^2&\le\int W\bigl[2f^2-2(Df)^2-2afDf-4kf^2-2N_2f^2+2N_2ff_1\bigr]\\
&\le(12-N_2)\int Wf^2+N_2\int Wf_1^2 .
\end{aligned}
```
For $`N_2=N=24`$: $`12\int_{n_1}^\infty\int Wf^2\le\int Wf_1^2(n_1)+24\int_{n_1}^\infty\int Wf_1^2`$. Here $`\int Wf_1^2(n_1)\le4\int W|\dot G|^2(n_1)\le4e^{12}\int_{n_1-1}^{n_1}\int W|\dot G|^2`$ by the same inequality with $`N_2=0`$ ($`ℛ[\dot G]=0`$). Use (8.6). $`\square`$

## 9. The law

**9.1. Data.** Let $`f:𝕋^2\to\ell_2^{\,\nu}`$ be of class $`C^\infty`$, $`|\partial_tf|\le1`$, $`|\partial_yf|\le1`$. For every $`t`$ we apply Section 8 to $`h=f(t,\cdot)`$ and to $`q=\partial_tf(t,\cdot)`$; $`\lambda_s,𝖼,\alpha,l,a,\dots`$ do not depend on $`t`$. So $`q_s=\partial_th_s`$, $`\dot G=\partial_tG`$, $`\partial_tg=\dot G/\alpha`$. Fix $`s_0\in(0,1]`$, $`n_0=\log\,s_0`$, $`n_1=n_0-3`$, and let $`\bar Q`$, $`\Delta`$ be as in Section 8 with this $`n_1`$.

**9.2. Truncations.** Let $`A\ge1`$, $`K_1\ge1`$, $`0<\kappa\le1`$, $`A_1=K_1A`$. $`\Psi:ℝ\toℝ`$ is odd, smooth, $`\Psi(p)=p`$ for $`|p|\le A`$, $`0\le\Psi'\le1`$, $`|\Psi|\le2A`$, $`|\Psi''|\le C/A`$. $`\eta:ℝ\to[0,1]`$ is even, smooth, $`\eta=1`$ on $`[-A_1/2,A_1/2]`$, $`\eta=0`$ outside of $`[-A_1,A_1]`$, $`|\eta'|\le C/A_1`$, $`|\eta''|\le C/A_1^2`$. For $`\xi\inℝ^\nu`$, $`u\inℝ`$ put $`\hat p=\langle\xi,g\rangle`$ and
```math
F(t,s,y;u)=\eta(u)\,\alpha\Psi(\hat p)+\tfrac\kappa2u\,(Q+\bar Q),\qquad\Theta:=\partial_uF=\eta'(u)\,\alpha\Psi(\hat p)+\tfrac\kappa2(Q+\bar Q).\qquad(9.1)
```
By Lemma 11 $`|\Theta|\le\theta_0\alpha`$ with $`\theta_0:=C_0(\kappa+1/K_1)`$, where $`C_0\ge1`$; so $`\kappa\le\theta_0`$. We assume $`\theta_0\le c`$; in particular $`|\Theta|\le\frac18`$.

**9.3. The law and the equation for $`u`$.** We look for $`U=U_s(t,y)`$, $`u=u_s(t,y)`$, 1-periodic in $`y`$, with
```math
\partial_\sigma U=𝖼U''-\frac2\lambda(𝖼\lambda F)',\qquad F=F(t,s,y;u),\qquad U'=F+u .\qquad(9.2)
```
As $`(𝖼\lambda)'=-𝖼'\lambda`$, $`𝖯=U'`$ satisfies $`\partial_\sigma 𝖯=(𝖼𝖯')'-2(𝖼F'-𝖼'F)'`$. Insert $`𝖯=F+u`$: $`s\,\partial_\sigma u=Lu-ℛ[F]`$, where $`ℛ`$ acts on the composed function $`F(\cdot;u)`$. The chain rule ($`D_y`$ = the derivative $`D`$ for fixed $`u`$, $`\Theta_u=\partial_u\Theta`$) gives
```math
ℛ[F(\cdot;u)]=ℛ[F]_{u\text{ fixed}}+2(D_y\Theta)Du+\Theta_u(Du)^2+\Theta\,(Lu-2a\,Du-\partial_nu),
```
and by (8.2), (8.5) $`ℛ[F]_{u\text{ fixed}}=\eta(u)\,\alpha\Psi''(\hat p)\langle\xi,Dg\rangle^2+\kappa u\Delta`$. With $`\partial_\sigma=-\partial_s`$:
```math
-(1+\Theta)\partial_nu=(1-\Theta)Lu-2(D_y\Theta-a\Theta)Du-\Theta_u(Du)^2-\eta(u)\,\alpha\Psi''(\hat p)\langle\xi,Dg\rangle^2-\kappa\Delta u .\qquad(9.3)
```
Conversely, if $`u`$ is a smooth solution of (9.3) on $`[s_0,S]\times𝕋`$, then $`𝖯:=F+u`$ satisfies $`\partial_\sigma 𝖯=(𝖼𝖯'-2𝖼F'+2𝖼'F)'`$, $`\int 𝖯\,dy`$ does not depend on $`s`$, and if it is $`0`$, then $`U_s(y):=v(s)+\int_0^y𝖯_s`$ with $`\partial_\sigma v=(𝖼𝖯'-2𝖼F'+2𝖼'F)(s,0)`$ is 1-periodic and satisfies (9.2).

**Lemma 13 (existence, sure bound).** Let $`R_*<\infty`$. There is $`S>2s_0`$, depending on $`R_*,f,\lambda_0,A`$, such that for $`|\xi|\le R_*`$ and all $`t`$ there is a solution $`(U,u)`$ of (9.2) for $`s\ge s_0`$ with $`u_s=0`$, $`U_s=\langle\xi,h_s\rangle`$ for $`s\ge S`$. $`U`$ and $`u`$ are smooth in $`(s,y)`$. They and all their derivatives in $`(s,y)`$ are of class $`C^1`$ in $`t`$, 1-periodic in $`t`$ (by uniqueness, since $`S`$ does not depend on $`t`$) and continuous in $`(t,\xi)`$, and these derivatives commute with $`\partial_t`$. All derivatives of $`u`$ are bounded uniformly for $`|\xi|\le R_*`$ and $`t\in𝕋`$, and
```math
|u|\le A_1,\qquad|U'|\le CK_1A .\qquad(9.4)
```

*Proof.* As $`s\to\infty`$, $`\lambda_s\to\int\lambda_0`$, $`𝖼_s\to`$ const. exponentially with all derivatives [with $`\Lambda=\int\lambda_0`$: $`\frac d{ds}\int(\lambda-\Lambda)^2=-\int𝖼\,\lambda'^2`$, Poincaré's inequality and interior regularity; in the same way for $`h_s`$, since $`\int\lambda h_s`$ is constant and $`\frac d{ds}\int\lambda|h_s|^2=-2\int𝖼\lambda|h_s'|^2`$; and for $`\alpha_s`$, since $`\int\alpha=1`$ and $`\partial_s\alpha=(𝖼\alpha'-2𝖼'\alpha)'`$, where $`𝖼'\to0`$ exponentially], and then $`h_s\to`$ const., $`\alpha_s\to1`$, uniformly in $`t`$; so $`G_s\to0`$. Choose $`S`$ with $`|\langle\xi,g_s\rangle|\le A/2`$ for $`s\ge S/2`$, $`|\xi|\le R_*`$. For $`s\ge S`$ let $`u=0`$, $`U=\langle\xi,h_s\rangle`$. Then $`F=\alpha\hat p=\langle\xi,G\rangle=U'`$, and (9.2) holds because $`\partial_\sigma h=-𝖼h''+2𝖼'h'=𝖼h''-\frac2\lambda(𝖼\lambda h')'`$; $`\int U'dy=0`$.

On $`[s_0,S]`$ we solve (9.3) with $`u_S=0`$. This is a quasilinear equation on the circle with smooth coefficients (for $`s\ge s_0`$), uniformly parabolic because $`\frac79\le(1-\Theta)/(1+\Theta)\le\frac97`$ and $`𝖼`$ is bounded above and below on $`[s_0,S]`$. It has a unique smooth solution near $`s=S`$ (C. Mantegazza, L. Martinazzi, *A note on quasilinear parabolic equations on manifolds*, arXiv:1010.0733v3, Theorem 1.1). The solution can be continued as long as its norm in $`H^2(𝕋)`$ stays bounded: then $`u'`$ is bounded and Hölder continuous in $`(s,y)`$ (in $`y`$, because $`H^2(𝕋)\subset C^{1,1/2}(𝕋)`$; in $`s`$ by interpolation, because by (9.3) $`\partial_\sigma u`$ is bounded in $`L_2(𝕋)`$). So the equation has Hölder continuous coefficients, and by the standard linear theory (Schauder's estimates, or the $`W^{1,2}_q`$-estimates quoted in 2.1, applied to the equations of $`u,u',u'',\dots`$) all derivatives stay bounded, uniformly for $`|\xi|\le R_*`$ and $`t\in𝕋`$. The solution depends smoothly on the parameters $`t`$ and $`\xi`$: the difference of the solutions for two values of the parameters solves a linear parabolic equation with smooth coefficients; we apply this to the difference quotients and pass to the limit in the linear equation. For $`S/2\le s\le S`$ we have $`|\hat p|\le A/2`$, so $`\Psi''(\hat p)=0`$ and $`u=0`$; so $`u`$ and $`U`$ are smooth across $`s=S`$.

*Sure bound.* On the open set $`\{u>A_1\}`$ $`\eta,\eta',\eta''`$ vanish and (9.3) reads $`-(1+\Theta)\partial_nu=(1-\Theta)Lu+(\text{bounded})Du-\kappa\Delta u`$, $`\Delta\ge0`$; by the maximum principle $`u\le A_1`$, and similarly $`u\ge-A_1`$. So $`|U'|\le|F|+|u|\le CA+C\kappa A_1+A_1`$.

*Bound in $`H^2`$.* The constants $`\bar C`$ may depend on everything except the length of the interval. $`|\Theta_u|\le CA/A_1^2\le C\theta_0/A_1`$. By (9.3) $`|\partial_\sigma u-𝖼u''|\le C\theta_0(𝖼|u''|+𝖼u'^2/A_1)+\bar C(1+|u'|)`$. From $`\int 𝖼u'^4=-3\int 𝖼uu'^2u''-\int 𝖼'uu'^3`$ and $`|u|\le A_1`$: $`(\int 𝖼u'^4)^{1/2}\le3A_1(\int 𝖼u''^2)^{1/2}+\bar C(\int u'^2)^{1/2}`$. So $`\frac12\frac d{d\sigma}\int u'^2=-\int u''\partial_\sigma u\le-(1-C\theta_0)\int 𝖼u''^2+\bar C(\int u''^2)^{1/2}(1+\int u'^2)^{1/2}`$. With $`C\theta_0\le\frac12`$ this bounds $`\int u'^2`$ and $`\int d\sigma\int u''^2`$. Next $`\frac12\frac d{d\sigma}\int u''^2=-\int u'''(\partial_\sigma u)'`$, $`(\partial_\sigma u)'=\frac{1-\Theta}{1+\Theta}𝖼u'''+O(\bar C)(1+|u'|+|u''|+|u'u''|+|u'|^3)`$ and $`|u'|^2\le2(\int u'^2\int u''^2)^{1/2}`$ give $`\frac d{d\sigma}\int u''^2\le \bar C(1+\int u''^2)(1+(\int u''^2)^{1/2})`$, and $`\int u''^2`$ is bounded because $`\int(\int u''^2)^{1/2}d\sigma`$ is. $`\square`$

## 10. Rarity

In this section $`t`$ and $`R_*<\infty`$ are fixed, $`u`$ is the solution of Lemma 13 for $`|\xi|\le R_*`$. $`\xi`$ may be an arbitrary random vector here (with as many components as $`f`$), and $`𝔼`$ means $`𝔼[\,\cdot\,𝟏_{|\xi|\le R_*}]`$. No constant depends on $`R_*,s_0,f,t,\lambda_0,A`$ or on the law of $`\xi`$. $`\langle\cdot\rangle_p`$ are the norms on unit cells of Section 4.2, with $`p=1,\frac54,2`$. $`C_1`$ is the constant in $`\alpha|Dg|\le C_1\bar\alpha`$ (Lemma 11(i)). At the place $`(y,n)`$ let
```math
X:=C_2\,\alpha\langle\xi,Dg\rangle^2\Bigl(𝟏\bigl[\alpha|\langle\xi,Dg\rangle|>A\bar\alpha\bigr]+𝟏\bigl[|\hat p|>A\bigr]\Bigr),\qquad\hat p=\langle\xi,g\rangle,\qquad(10.1)
```
with an absolute constant $`C_2`$ which is fixed in Step 1.

**Proposition 14 (rarity).** $`\kappa`$ and $`K_1`$ can be chosen as absolute constants such that for all $`A\ge1`$ the following holds. If $`\varepsilon_1>0`$ is a number with
```math
𝔼X\le\varepsilon_1Z\qquad\text{at every place }(y,n),\ n\ge n_0,\qquad(10.2)
```
then
```math
ℳ:=\sup_{n\ge n_0,\,y}𝔼\langle u\rangle_1(y,n)\le C\varepsilon_1 .\qquad(10.3)
```
If $`\xi`$ is a standard Gaussian vector, (10.2) holds with $`\varepsilon_1=Ce^{-cA^2}`$; so $`ℳ\le Ce^{-cA^2}`$.

*Proof of the last assertion.* $`\hat p`$ is a centred Gaussian variable of variance $`|g|^2\le1`$, and $`\alpha|\langle\xi,Dg\rangle|>A\bar\alpha`$ implies $`|\langle\xi,Dg\rangle|>\frac A{C_1}|Dg|`$. By the Cauchy–Schwarz inequality $`𝔼X\le Ce^{-cA^2}\alpha|Dg|^2`$. $`\square`$

**Step 1 (sources).** Let $`\Theta_1=\Theta/(1+\Theta)`$ and $`\chi=\Theta_1Du`$. Since $`(D-\frac a2)(\Theta_1Du)=\Theta_1D^2u-\frac a2\Theta_1Du+\frac{(D_y\Theta)Du+\Theta_u(Du)^2}{(1+\Theta)^2}`$, (9.3) is equivalent to
```math
-\partial_nu=Lu-2(D-\tfrac a2)\chi+\chi_1-\kappa\Delta u,\qquad(10.4)
```
```math
\chi_1=-\frac{2\Theta\,(D_y\Theta)}{(1+\Theta)^2}Du+\Bigl[\frac2{(1+\Theta)^2}-\frac1{1+\Theta}\Bigr]\Theta_u(Du)^2-\frac{\eta(u)\alpha\Psi''(\hat p)}{1+\Theta}\langle\xi,Dg\rangle^2+\frac\Theta{1+\Theta}\kappa\Delta u .
```
(All terms with $`a`$ cancel.) So $`u`$ satisfies (6.1) with $`\bar\chi=\chi_1-\kappa\Delta u`$, and also the equation in Lemma 9 (C4) with $`\bar\chi=\chi_1`$ and $`d=\kappa\Delta`$; $`u,\chi,\chi_1`$ vanish for $`s\ge S`$, because there $`u=0`$ and $`\Psi''(\hat p)=0`$. *Claim:*
```math
|\chi|\le2\theta_0\alpha|Du|,\qquad|\chi_1|\le C\theta_0\bar\alpha\bigl(|Du|+A_1^{-1}(Du)^2\bigr)+X+C\theta_0\kappa\Delta|u| .\qquad(10.5)
```
*Proof.* $`|\Theta|\le\theta_0\alpha`$, $`|\Theta_u|\le C\alpha A/A_1^2\le C\theta_0\alpha/A_1`$. $`D_y\Theta=\eta'(u)\bigl[\Psi(\hat p)D\alpha+\alpha\Psi'(\hat p)\langle\xi,Dg\rangle\bigr]+\frac\kappa2D(Q+\bar Q)`$; by Lemma 11 $`|D_y\Theta|\le C\theta_0\bar\alpha+\frac C{A_1}\alpha|\langle\xi,Dg\rangle|`$. If $`\alpha|\langle\xi,Dg\rangle|\le A\bar\alpha`$, then $`|D_y\Theta|\le C\theta_0\bar\alpha`$ ($`A/A_1=1/K_1`$), and the first term of $`\chi_1`$ is $`\le C\theta_0^2\alpha\bar\alpha|Du|`$. If not, then $`\theta_0\alpha\cdot\frac C{A_1}\alpha|\langle\xi,Dg\rangle|\cdot|Du|\le\frac{\theta_0\alpha}{A_1}(Du)^2+C\alpha^3\langle\xi,Dg\rangle^2`$, and $`\alpha\le17`$. The third term of $`\chi_1`$ is $`\le C\alpha\langle\xi,Dg\rangle^2𝟏[|\hat p|>A]`$, because $`\Psi''=0`$ on $`[-A,A]`$. This determines $`C_2`$. $`\square`$

**Step 2 (cell quantities).** The numbers are chosen in this order. $`N=24`$. $`M_1`$ is the constant $`M_0`$ of Lemma 6, for $`d=V/4`$, $`𝔳=0`$, $`J=1`$ (that is $`\psi=1`$ and $`R_0=0`$ in 3.1; then $`D\log\,J=0`$, and Lemma 6 applies with $`R=0`$; an absolute constant, since $`K_0`$ is absolute). $`R_0:=\max(R_0^*,2M_1)`$ with $`R_0^*`$ from Lemma 10. $`R:=\max(R_0,C_V)`$. $`M\ge1`$ is the constant $`M_0=C(1+R_0^2)`$ of Theorem 7 (it does not depend on $`\delta_0`$; we use the theorem with $`\delta_0=\frac14`$ only). So $`\varphi_M`$, $`\varphi_{M_1}`$ are fixed functions, and constants which depend on $`R_0,M`$ are absolute; we write $`C_M`$ for those which were chosen after $`M`$. Then comes the number $`\kappa_0`$ of Theorem 7(a) for $`\delta_0=\frac14`$, $`R_0`$, $`M`$ and $`K_2=C_M`$, then $`\kappa\le\kappa_0`$, and then $`K_1`$ (hence $`\theta_0`$); $`\kappa`$ and $`K_1`$ are chosen at the end of the proof. All functions $`u,\chi,\chi_1,Z,\Delta,\bar b,\varphi_M,\dots`$ are 1-periodic in $`y`$; the paths $`Y`$ live on $`ℝ`$, which makes no difference for expectations of periodic functions, and laws $`𝗐`$ on $`ℝ`$ may be projected to $`𝕋`$ when Part 1 is applied. For $`P=(y,n)`$, $`n\ge n_0`$, let
```math
\begin{gathered}
𝒳(P)=𝔼\langle Du\rangle_{5/4}(P)+A_1^{-1}𝔼\langle Du\rangle_2^2(P)+𝔼\langle \chi_1\rangle_1(P)+\kappa\,𝔼\langle\Delta u\rangle_1(P),\\
b(P)=\varepsilon_1\langle Z\rangle_1(P)+\kappaℳ\langle\Delta\rangle_1(P).
\end{gathered}
```
On the cell of $`P`$ we have $`\alpha,\bar\alpha,Z,\Delta\le C_M\varphi_M(P)`$ by (8.3), Lemma 11 and because $`\varphi_M`$ is log-Lipschitz. Therefore
```math
𝔼\langle\chi\rangle_{5/4}+A_1^{-1}𝔼\langle\chi\rangle_2^2+𝔼\langle \chi_1\rangle_1+\kappa\,𝔼\langle\Delta u\rangle_1\le C_M\theta_0\,\varphi_M𝒳+Cb\quad\text{at every }P .\qquad(10.6)
```
*Proof.* For $`\chi`$ and for the first terms of $`\chi_1`$ this follows from (10.5) and $`\langle Du\rangle_1\le C\langle Du\rangle_{5/4}`$; $`𝔼\langle X\rangle_1\le\varepsilon_1\langle Z\rangle_1`$. For the last term let $`c_*`$ be the number of Lemma 9 (C3): $`𝔼|c_*|\le Cℳ`$, and

$`\kappa\,𝔼\langle\Delta u\rangle_1\le\kappa\,𝔼|c_*|\,\langle\Delta\rangle_1+C_M\kappa\varphi_M\,𝔼\langle u-c_*\rangle_1\le C\kappaℳ\langle\Delta\rangle_1+C_M\kappa\varphi_M\,𝔼(\langle Du\rangle_1+\langle\chi\rangle_1+\langle \chi_1-\kappa\Delta u\rangle_1)\le Cb+C_M\kappa\varphi_M𝒳.`$ $`\square`$

**Step 3 (the majorant).** Let $`\mathrm{Win}f(y,n)=\int_{ℝ}l(z,n)^{-1}e^{-R_0\vartheta_n(y,z)}f(z,n)\,dz`$ and, as in Lemma 9, $`\mathrm{Gauss}(f(\cdot,n'))(y,n)=\int_{ℝ}l(z,n)^{-1}e^{-c_1\vartheta_n(y,z)^2}f(z,n')\,dz`$. Let $`n_S=\log\,S+2`$, let $`\epsilon>0`$ be a small number (at the end $`\epsilon\to0`$), and
```math
\begin{gathered}
\bar b(y,n)=\bigl(\mathrm{Win}\,b(y,n)+\epsilon\bigr)𝟏[n\le n_S],\\
\tilde u(y,n)=\sum_{m=0}^\infty𝔼_{(n,y)}\Bigl[e^{-\frac14\int_n^{n+m}V(Y_t,t)dt}\;\bar b(Y_{n+m},n+m)\Bigr]\quad(n\ge n_0).
\end{gathered}
```
$`\tilde u`$ is a deterministic function; the sum is finite. (All shifts of the time that occur below are integers; so the times $`n+i,n+i+1,\dots`$, which belong to $`\tilde u(\cdot,n+i)`$, occur among those of $`\tilde u(\cdot,n)`$.) ($`\bar b(\cdot,n)`$ is Lipschitz, periodic and positive for $`n\le n_S`$; by approximation it is an admissible terminal weight $`\psi`$ in Theorem 7, with $`|D\log\,\psi|\le R_0`$.) Put $`b:=0`$ for $`n>n_S`$. Every point of the cell of $`(y,n)`$ lies in the cells of all $`(z,n)`$, $`z`$ in a set of $`\vartheta_n`$-length $`\ge1`$ in $`\{\vartheta_n(y,z)\le1\}`$; so $`b\le C\bar b`$ for $`n\le n_S`$.

 (a) $`b\le C\bar b\le C\tilde u`$ $`(n\le n_S)`$, and $`|D\log\,\bar b|\le R_0`$, $`|D\log\,\tilde u|\le R`$ wherever these functions are not 0 (Theorem 7(c) with $`\delta_0=\frac14`$, for every summand).

 (b) For $`0\le i\le4`$: $`\mathrm{Gauss}(\tilde u(\cdot,n+i))(y,n)\le C\tilde u(y,n)`$, $`\mathrm{Gauss}((\varphi_M\tilde u)(\cdot,n+i))(y,n)\le C_M(\varphi_M\tilde u)(y,n)`$.

 [ $`\tilde u(z,n+i)\le e^{R\vartheta_n(y,z)}\tilde u(y,n+i)`$ and $`\tilde u(y,n+i)\le C\tilde u(y,n)`$ by Lemma 5(iii), applied to the summands of $`\tilde u(y,n+i)`$, which also occur in $`\tilde u(y,n)`$; $`\varphi_M(z,n+i)\le e^{M(\vartheta_n(y,z)+i)}\varphi_M(y,n)`$; a Gaussian function beats exponentials.]

 (c) $`\displaystyle\sum_{j\ge0}𝔼_{(n,y)}\Bigl[e^{-\frac12\int_n^{n+j}V}(\varphi_M\tilde u)(Y_{n+j},n+j)\Bigr]\le C_M\tilde u(y,n)`$.

 [Insert the definition of $`\tilde u`$ and use the Markov property. With $`\bar n =n+j+m`$ the left side is $`\sum_{\bar n }\sum_{j}𝔼_{(n,y)}\bigl[e^{-\frac14\int_n^{n+j}V}\varphi_M(Y_{n+j},n+j)\,e^{-\frac14\int_n^{\bar n }V}\,\bar b(Y_{\bar n },\bar n )\bigr]`$, because $`\frac12\int_n^{n+j}+\frac14\int_{n+j}^{\bar n }=\frac14\int_n^{n+j}+\frac14\int_n^{\bar n }`$. By Theorem 7(b),(d) with $`\delta_0=\frac14`$, initial time $`n`$, end time $`\bar n`$, $`\psi=\bar b(\cdot,\bar n )`$ (the times $`n+j`$ are $`\bar n ,\bar n -1,\dots,n`$; for $`\bar n=n`$ there is only one term, and $`\varphi_M\le17`$), the inner sum is $`\le C_M𝔼_{(n,y)}[e^{-\frac14\int_n^{\bar n }V}\bar b(Y_{\bar n },\bar n )]`$.]

 (d) $`\tilde u\le C(\varepsilon_1+\kappaℳ)+(n_S-n_0+1)\epsilon`$ everywhere.

 [ $`\langle Z\rangle_1,\langle\Delta\rangle_1\le C\varphi_{M_1}`$, and $`\mathrm{Win}\,\varphi_{M_1}\le C\varphi_{M_1}`$ because $`R_0\ge2M_1`$. So $`\bar b\le C(\varepsilon_1+\kappaℳ)\varphi_{M_1}+\epsilon`$; the part of $`\tilde u`$ coming from $`\epsilon`$ is at most $`(n_S-n+1)\epsilon`$. Now $`\sum_m𝔼_{(n,y)}[e^{-\frac14\int_n^{n+m}V}\varphi_{M_1}(Y_{n+m},n+m)]\le C`$ by Proposition 4 and Lemma 6 with $`d=V/4`$, $`𝔳=0`$, $`J=1`$: here $`\varrho=𝗐`$ starts with the Dirac measure at $`y`$, $`\frac d{dn}\int\varrho=-\frac14\int\varrho V`$, so $`\int\!\int\varrho V\le4`$, $`\int\!\int\varrho𝔢\le2\int\!\int\varrho V\le8`$ and $`ℋ\le1+8+1=10`$, whatever the end time is. (Sum instead of integral: $`\varphi_{M_1}`$ is log-Lipschitz in space and time; use Lemma 5(iv).)]

**Step 4 (absorption).** Let $`\rho=\sup𝒳/\tilde u`$ over all $`(y,n)`$, $`n_0\le n\le\log\,S`$. $`𝒳`$ is bounded by Lemma 13 and $`\tilde u\ge\epsilon`$, so $`\rho<\infty`$; and $`𝒳=0`$ for $`n\ge\log\,S`$. By (10.6) and (a)
```math
𝔼\langle\chi\rangle_{5/4}+𝔼\langle \chi_1-\kappa\Delta u\rangle_1\le C_M\theta_0\rho\,\varphi_M\tilde u+C\bar b\qquad\text{at every place}.\qquad(10.7)
```
Take expectations in Lemma 9 (C1) and insert (10.7).

 *Terms with $`i\le3`$:* by (b) (and $`\varphi_M\le17`$, $`\bar b\le\tilde u`$) they are $`\le(C_M\theta_0\rho+C)\,\tilde u(y,n)`$.

 *Terms with $`i\ge4`$:* by (b), and because $`\bar b(\cdot,n+i)`$ is log-Lipschitz with constant $`R_0`$ and by Lemma 5(ii),
```math
𝔼𝖲_i(y')\le C_M\theta_0\rho\,(\varphi_M\tilde u)(y',n+i-1)+C\,𝔼_{(n+i-1,y')}\bigl[\bar b(Y_{n+i},n+i)\bigr].
```
 By (c), applied at $`(z,n+2)`$, and by the definition of $`\tilde u`$ ($`V\le2`$), the sum over $`i\ge4`$ of $`𝔼_{(n+2,z)}[e^{-\frac12\int_{n+2}^{n+i-1}V}\,𝔼𝖲_i(Y_{n+i-1})]`$ is $`\le(C_M\theta_0\rho+C)\,\tilde u(z,n+2)`$. Now use (b) once more for the outer average over $`z`$.

So $`𝔼\langle Du\rangle_{5/4}\le(C_M\theta_0\rho+C)\tilde u`$. By (C2), (10.6), (10.7) and (b) also $`A_1^{-1}𝔼\langle Du\rangle_2^2\le(C_M\theta_0\rho+C)\tilde u`$, and by (10.6) the last two terms of $`𝒳`$ have the same bound. Hence $`\rho\le C_M\theta_0\rho+C`$, and if $`C_M\theta_0\le\frac12`$,
```math
𝒳\le C\,\tilde u .\qquad(10.8)
```

**Step 5 (the target).** Let $`(y_*,n_*)`$, $`n_*\ge n_0`$, be given. Apply Lemma 9 (C4) to (10.4) with the killing rate $`d=\kappa\Delta`$ and $`\bar\chi=\chi_1`$; let $`𝗐`$ be the law occurring there: it starts at the time $`n_*+1`$ with a measure of mass $`\le C`$. ($`\Delta`$ is smooth for $`n>n_1`$, and only times $`\ge n_*\ge n_0`$ occur.) By (10.5) and (10.8), as in (10.6) but with the factor $`\theta_0`$ in front of $`\kappa\Delta|u|`$,
```math
𝔼\langle\chi\rangle_1+𝔼\langle \chi_1\rangle_1\le C_M\theta_0\,\varphi_M\tilde u+C\,b',\qquad b':=\varepsilon_1\langle Z\rangle_1+\theta_0\kappaℳ\langle\Delta\rangle_1 .
```
 The terms with $`i\le1`$ in (C4) are $`\le C_M\theta_0\tilde u(y_*,n_*)+C(\varepsilon_1+\theta_0\kappaℳ)`$. For $`i\ge2`$, as in Step 4, $`𝔼𝖲_i\le C_M\theta_0(\varphi_M\tilde u)(\cdot,n_*+i-1)+C\,\mathrm{Win}\,b'(\cdot,n_*+i)`$, and $`\int 𝗐(n_*+i-1)\,\mathrm{Win}\,b'(n_*+i)\le C\int 𝗐(n_*+i)\,\mathrm{Win}\,b'(n_*+i)`$ by Lemma 5(iv). So
```math
\begin{aligned}
𝔼\langle u\rangle_1(y_*,n_*)&\le C_M\theta_0\tilde u(y_*,n_*)+C(\varepsilon_1+\theta_0\kappaℳ)\\
&\quad +C_M\theta_0\sum_{j\ge1}\int 𝗐\,\varphi_M\tilde u\,(\cdot,n_*+j)+C\sum_{j\ge1}\int 𝗐\,\mathrm{Win}\,b'(\cdot,n_*+j).
\end{aligned}
```
$`\kappa\Delta\le\kappa C_M\varphi_M`$, i.e. the hypothesis on the killing rate in Theorem 7(a), holds (with the number $`C_M`$ in the place of $`K_2`$), if $`\kappa`$ is smaller than an absolute constant. So Theorem 7(a),(d) with $`\delta_0=\frac14`$, initial time $`n_*+1`$, end time $`\bar n =n_*+j+m`$, $`\psi=\bar b(\cdot,\bar n )`$, applies to every summand of $`\tilde u`$ (for fixed $`\bar n`$ the times $`n_*+j`$ are $`\bar n ,\bar n -1,\dots,n_*+1`$; the case $`\bar n=n_*+1`$ is trivial again):
```math
\sum_{j\ge1}\int 𝗐\,\varphi_M\tilde u\,(\cdot,n_*+j)\le C_M\sum_{\bar n \in n_*+\{1,2,\dots\}}\int 𝗐\,\bar b\,(\cdot,\bar n ).
```
By Lemma 10 $`\sum_{\bar n }\int 𝗐\,\mathrm{Win}(\langle Z\rangle_1+\langle\Delta\rangle_1)(\cdot,\bar n )\le C/\kappa`$. Therefore the last two sums (without the factors $`C_M\theta_0`$ and $`C`$ in front of them) are at most $`C_M\kappa^{-1}(\varepsilon_1+\kappaℳ)+C_\epsilon`$ and $`C\kappa^{-1}(\varepsilon_1+\theta_0\kappaℳ)`$, where $`C_\epsilon\to0`$ for $`\epsilon\to0`$ ($`S`$ fixed). With (d), $`\epsilon\to0`$ and the supremum over all $`(y_*,n_*)`$:
```math
ℳ\le C_M\Bigl(\frac{\varepsilon_1}\kappa+\theta_0ℳ\Bigr).
```
$`\theta_0=C_0(\kappa+1/K_1)`$. Choose first $`\kappa`$, then $`K_1`$, as absolute constants such that all smallness conditions on $`\kappa,\theta_0`$ hold and $`C_M\theta_0\le\frac12`$. As $`ℳ\le CA_1<\infty`$, $`ℳ\le2C_M\varepsilon_1/\kappa`$. (The conditions on $`\kappa,K_1`$ do not involve $`A`$, $`\varepsilon_1`$ or the law of $`\xi`$.) This proves Proposition 14. $`\square`$

(A second derivation of Steps 3 to 5, with a Neumann series in the place of the absorption, is in Section 3.3 of `AUDIT-PLANE-UNIFORM-MODULI-2.md`.)

From now on $`\kappa,K_1`$ are these absolute constants.

**10.1. Labels.** We need the following second example of a random vector $`\xi`$. Let $`𝒳_0`$ be a normed space and $`M_F:ℕ\toℕ`$. Elements $`x_1,\dots,x_{𝖭}`$ of the unit ball of $`𝒳_0`$ have the *first modulus* $`M_F`$, if $`\#\{i:|𝗎(x_i)|>1/r\}\le M_F(r)`$ for all $`𝗎`$ in the unit ball of $`𝒳_0^*`$ and all $`r\inℕ`$. Let $`𝖫`$ be a linear map from $`𝒳_0`$ into the smooth functions $`h(y)`$ of period 1 with $`|(𝖫x)'|\le\|x\|`$ (or a family of such maps, which depends on a parameter $`t`$). Let $`1\le𝗇\le𝖭`$, let $`𝖩`$ be a uniformly distributed random subset of $`\{1,\dots,𝖭\}`$ with $`𝗇`$ elements, and
```math
h=𝖭^{-1/2}(𝖫x_1,\dots,𝖫x_{𝖭}),\qquad\xi_{𝖩}=𝖭^{1/2}𝟏_{𝖩}\inℝ^{𝖭},\qquad\text{so}\quad\hat p=\hat p_{𝖩}=\sum_{i\in𝖩}g^i ,\qquad(10.9)
```
where $`g^i`$ is the function $`g`$ which belongs to the scalar function $`𝖫x_i`$. Since $`|(𝖫x_i)'|\le1`$, we have $`|h'|\le1`$, and Sections 8 to 10 are applied here with $`\nu=𝖭`$, for one fixed $`t`$, to $`f(t,\cdot)=h`$. (Section 10 uses only $`\lambda_0`$ and the function $`h=f(t,\cdot)`$ for this $`t`$. If $`𝖫`$ depends on $`t`$, then we suppose that the functions $`𝖫x`$ are smooth in $`(t,y)`$. The bound $`|\partial_tf|\le1`$ is not used in 9.2, 9.3 and in this section.) $`C'`$ denotes constants which depend only on $`𝖺,𝗇,M_F`$.

**Lemma 15 (labels).** Let $`𝖺\inℕ`$ and $`A=A(𝖺):=1+C_1(𝖺+1)`$, where $`C_1\ge1`$ is the constant in $`\alpha|Dg|\le C_1\bar\alpha`$. Let $`u`$ be the solution of Lemma 13 for $`\xi=\xi_{𝖩}`$, with the numbers $`\kappa,K_1`$ of Proposition 14. Then at every place $`(y,n)`$, $`n\ge n_0`$,
```math
𝔼_{𝖩}\langle u\rangle_1(y,n)\le C'𝖭^{-𝖺-1},\qquadℙ_{𝖩}\bigl(|\hat p_{𝖩}|>A\bigr)\le C'𝖭^{-𝖺-2}.\qquad(10.10)
```

*Proof.* Fix a place $`(y,n)`$. For $`x\in𝒳_0`$ let $`g^x`$ be the function $`g`$ which belongs to $`𝖫x`$. The numbers $`g^x`$ and $`\alpha Dg^x/\bar\alpha`$ at this place are linear in $`x`$, and they are bounded by $`\|x\|`$ and $`C_1\|x\|`$ (Lemma 11 for $`h=𝖫x/\|x\|`$). So the set of all *active* labels $`i`$, that is $`|g^i|>\frac1{𝗇}`$ or $`\alpha|Dg^i|>\frac1{𝗇}\bar\alpha`$, has at most $`𝖬:=M_F(𝗇)+M_F(\lceil C_1𝗇\rceil)`$ elements. If $`|\hat p_{𝖩}|>A`$ or $`\alpha|\sum_{i\in𝖩}Dg^i|>A\bar\alpha`$, then the active labels in $`𝖩`$ contribute more than $`A-1=C_1(𝖺+1)`$ to the sum in question (divided by $`\bar\alpha`$ in the second case), because the other labels in $`𝖩`$ contribute at most $`𝗇\cdot\frac1{𝗇}=1`$. A single label contributes at most $`1`$, respectively $`C_1`$, and $`C_1\ge1`$. So $`𝖩`$ contains at least $`𝖺+2`$ active labels. The probability of this is at most $`\binom{𝖬}{𝖺+2}(𝗇/𝖭)^{𝖺+2}\le C'𝖭^{-𝖺-2}`$. In particular the second assertion is true.

Here $`g=𝖭^{-1/2}(g^1,\dots,g^{𝖭})`$, so $`\langle\xi_{𝖩},Dg\rangle^2=|\sum_{i\in𝖩}Dg^i|^2\le𝗇\sum_i|Dg^i|^2=𝗇𝖭|Dg|^2`$. Hence for the function $`X`$ of (10.1) $`𝔼_{𝖩}X\le C'𝖭\cdot𝖭^{-𝖺-2}\alpha|Dg|^2`$, that is, (10.2) holds with $`\varepsilon_1=C'𝖭^{-𝖺-1}`$. Now apply Proposition 14 with $`R_*\ge(𝗇𝖭)^{1/2}=|\xi_{𝖩}|`$, so that nothing is cut off: $`ℳ\le C\varepsilon_1`$. $`\square`$

---

Next part: [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) (Sections 11 to 22).
