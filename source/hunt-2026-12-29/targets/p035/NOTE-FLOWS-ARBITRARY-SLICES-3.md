*Part 3 of 3 of the text on flows with arbitrary slices (Sections 11 to 22). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-FLOWS-ARBITRARY-SLICES.md`](NOTE-FLOWS-ARBITRARY-SLICES.md), contains the statements, the table of contents and the information on the audits.*

# Part 4. Vertical functionals: proof of Theorem V

## 11. The slope in the direction $`t`$

In this part $`\xi`$ is a standard Gaussian vector.

**Proposition 16 (slope).** For $`|\xi|\le R_*`$ let $`U,u`$ be the functions of Lemma 13. For every $`t`$
```math
𝔼\,𝟏_{|\xi|\le R_*}\int|\partial_tU_{s_0}(t,y)-\langle\xi,q_{s_0}(t,y)\rangle|^2\lambda_{s_0}(y)\,dy\le Ce^{-cA^2}\int|\partial_tf(t,y)|^2\lambda_0(y)\,dy .
```

*Proof.* *The energy identity.* Let $`\omega=\partial_tU-\langle\xi,q_s\rangle`$, $`\dot{𝖥}=\partial_tF-\langle\xi,\dot G\rangle`$ (total derivative of $`F(t,s,y;u)`$ in $`t`$). $`\lambda,𝖼`$ do not depend on $`t`$, and $`\langle\xi,q_s\rangle`$ satisfies (9.2) with $`F`$ replaced by $`\langle\xi,\dot G\rangle`$. So $`\partial_\sigma\omega=𝖼\omega''-\frac2\lambda(𝖼\lambda\dot{𝖥})'`$, $`\omega_S=0`$. With $`\partial_\sigma\lambda=-(𝖼\lambda)''`$ and integration by parts
```math
\begin{aligned}
\frac d{d\sigma}\int\lambda\omega^2&=\int\bigl[-(𝖼\lambda)''\omega^2+2𝖼\lambda\omega\omega''-4\omega(𝖼\lambda\dot{𝖥})'\bigr]\\
&=\int 𝖼\lambda\,[-2\omega'^2+4\omega'\dot{𝖥}]=-2\int 𝖼\lambda(\omega'-\dot{𝖥})^2+2\int 𝖼\lambda\dot{𝖥}^2,
\end{aligned}
```
and $`\omega'-\dot{𝖥}=\partial_tU'-\partial_tF=\partial_tu`$. Hence, with $`W\,dn=𝖼\lambda\,ds`$,
```math
\int\lambda_{s_0}\omega_{s_0}^2\,dy+2\int_{n_0}^\infty\!\!\int W|\partial_tu|^2\,dy\,dn=2\int_{n_0}^\infty\!\!\int W\dot{𝖥}^2\,dy\,dn .\qquad(11.1)
```
(For $`s\ge S`$ we have $`u=0`$ and $`\dot{𝖥}=0`$.) *The function $`\dot{𝖥}`$.* $`\alpha`$ does not depend on $`t`$, $`\partial_tG=\dot G`$, $`\partial_tQ=2\langle g,\dot G\rangle`$. Let $`\dot{\bar Q}=\partial_t\bar Q`$. Then $`\dot{𝖥}=\Theta\,\partial_tu+𝒴`$,
```math
𝒴=(\eta(u)\Psi'(\hat p)-1)\langle\xi,\dot G\rangle+\tfrac\kappa2u\,(2\langle g,\dot G\rangle+\dot{\bar Q}).
```
As $`|\Theta|\le\frac18`$, $`\dot{𝖥}^2\le\frac12|\partial_tu|^2+2𝒴^2`$, so (11.1) gives $`\int\lambda_{s_0}\omega_{s_0}^2\le4\int_{n_0}^\infty\int W𝒴^2`$.

*Estimate of $`𝒴`$.* Differentiating (8.4) in $`t`$, $`ℛ[\dot{\bar Q}]=N(\dot{\bar Q}-\partial_tQ)`$, $`\dot{\bar Q}(n_1)=\partial_tQ(n_1)`$, $`|\partial_tQ|\le2|\dot G|`$. By Lemma 12 (with $`q=\partial_tf(t,\cdot)`$)
```math
\int_{n_1}^\infty\!\!\int W(|\dot G|^2+\dot{\bar Q}^2)\,dy\,dn\le C\int|\partial_tf(t,\cdot)|^2\lambda_0\,dy .\qquad(11.2)
```
$`\eta(u)\Psi'(\hat p)-1`$ lies in $`[-1,0]`$ and vanishes unless $`|\hat p|>A`$ or $`|u|>A_1/2`$. $`\dot G,g,\dot{\bar Q}`$ do not depend on $`\xi`$. Write $`𝔼`$ for $`𝔼𝟏_{|\xi|\le R_*}`$. At every place
```math
𝔼𝒴^2\le C\bigl[e^{-A^2/4}+ℙ(|\xi|\le R_*,|u|>A_1/2)^{1/2}+𝔼u^2\bigr](|\dot G|^2+\dot{\bar Q}^2).
```
Let $`P=(y_1,n_0+j)`$, $`j=0,1,2,\dots`$. On the cell of $`P`$ the functions $`W`$ and $`l`$ are comparable to constants ($`|D\log\,W|=|a|`$, $`\partial_n\log\,W=2-\gamma`$). By $`|u|\le A_1`$, Chebyshev's and the Cauchy–Schwarz inequality and Proposition 14 ($`ℳ\le Ce^{-cA^2}`$) the average over the cell (with respect to $`dy\,dn/l`$) of the bracket is $`\le C[e^{-A^2/4}+(ℳ/A_1)^{1/2}+A_1ℳ]\le Ce^{-cA^2}`$. $`\dot G`$ and $`\dot{\bar Q}`$ solve linear parabolic equations with bounded coefficients in arc length (for $`\dot{\bar Q}`$ with the source $`N\partial_tQ`$, $`|\partial_tQ|\le2|\dot G|`$); so by (2.7a) $`|\dot G|^2+\dot{\bar Q}^2`$ is bounded on the cell (one adds the squares of the coordinates of $`\dot G`$, so $`C`$ does not depend on $`\nu`$) by $`C`$ times its average over $`\{\vartheta_{n_0+j}(y_1,y)\le3,\ n_0+j-2\le n\le n_0+j+1\}`$; these times are $`\ge n_1`$. Sum over $`j`$ and over cells which cover one period with bounded multiplicity (if the period is shorter than a cell, take one cell and divide by the number of periods which it contains):
```math
𝔼\int_{n_0}^\infty\!\!\int W𝒴^2\,dy\,dn\le Ce^{-cA^2}\int_{n_1}^\infty\!\!\int W(|\dot G|^2+\dot{\bar Q}^2)\,dy\,dn .
```
With (11.2) the proposition follows. $`\square`$

## 12. Proof of Theorem V

**12.1. Reduction to smooth positive densities.** For $`\tau>0`$ let $`p_\tau`$ be the heat kernel, $`\lambda^\tau=p_\tau*\lambda`$, a smooth positive function on $`𝕋`$, $`\int_{𝕋}\lambda^\tau=\lambda(𝕋)`$, $`\phi^\tau=p_\tau*(\phi\lambda)/\lambda^\tau`$ (convolutions in $`y`$), $`|\phi^\tau|\le1`$. The functionals $`y_i^\tau`$ belonging to $`(\lambda^\tau,\phi^\tau)`$ are given by $`\langle f,y_i^\tau\rangle=\langle f*_yp_\tau,y_i\rangle`$. As $`f*_yp_\tau`$ is 1-Lipschitz if $`f`$ is, $`\|\sum\xi_iy_i^\tau\|\le\|\sum\xi_iy_i\|`$; and $`\langle f,y_i^\tau\rangle\to\langle f,y_i\rangle`$ for $`\tau\to0`$ ($`f*_yp_\tau\to f`$ uniformly with bounded Lipschitz constants), so $`\Pi\le\liminf\Pi^\tau`$, where $`\Pi^\tau`$ is the supremum in (0.2) for the functionals $`y_i^\tau`$. So we may assume that $`\lambda=\lambda_0`$ is a smooth positive 1-periodic function; no constant will depend on it.

We may assume that $`A`$ is large (for bounded $`A`$ use $`\Pi\le\lambda(𝕋)`$). Let $`\varepsilon>0`$.

**12.2. Approximation.** By mollification of $`f`$ (weak\* continuity) there is $`f\in C^\infty(𝕋^2;\ell_2^{\,\nu})`$, $`|\partial_tf|,|\partial_yf|\le1`$, with $`\sum\langle f_i,y_i\rangle=\int\int\langle\partial_tf,\phi\rangle\lambda_0\,dy\,dt\ge\Pi-\varepsilon`$. As $`s_0\to0`$, $`\lambda_{s_0}\to\lambda_0`$ and $`q_{s_0}\to\partial_tf`$ uniformly. So for small $`s_0`$, and then for large $`R_*`$ (which may depend on the dimension), since $`𝔼\langle\xi,x\rangle\langle\xi,x'\rangle=\langle x,x'\rangle`$,
```math
\Pi-3\varepsilon\le𝔼\,𝟏_{|\xi|\le R_*}\int\!\!\int\langle\xi,q_{s_0}\rangle\langle\xi,\phi\rangle\lambda_{s_0}\,dy\,dt .\qquad(12.1)
```
We also choose $`s_0`$ so small that $`|\lambda_{s_0}/\lambda_0-1|\le\min(\frac12,\varepsilon/(A\lambda(𝕋)))`$.

**12.3. Truncation in $`t`$.** Let $`U_\xi=U_{s_0}`$ be the function of Section 9 for these $`f,s_0,R_*,A`$. It is $`C^1`$ on $`𝕋^2`$, $`|\partial_yU_\xi|\le CA`$, and $`\omega_\xi=\partial_tU_\xi-\langle\xi,q_{s_0}\rangle`$ satisfies $`𝔼𝟏_{|\xi|\le R_*}\int\int\omega_\xi^2\lambda_{s_0}dy\,dt\le Ce^{-cA^2}\lambda(𝕋)`$. Let
```math
\widehat U_\xi(t,y)=\inf_{t'\inℝ}\bigl(U_\xi(t',y)+A|t-t'|\bigr).
```
Here $`U_\xi(\cdot,y)`$ is regarded as a 1-periodic function on $`ℝ`$. So $`\widehat U_\xi`$ is 1-periodic in $`t`$ and $`y`$, and it is enough to take the infimum over $`|t'-t|\le\frac12`$. $`\widehat U_\xi`$ is $`A`$-Lipschitz in $`t`$ and $`CA`$-Lipschitz in $`y`$, so it is $`CA`$-Lipschitz on $`𝕋^2`$. *Claim:*
```math
𝔼\,𝟏_{|\xi|\le R_*}\int\!\!\int|\partial_tU_\xi-\partial_t\widehat U_\xi|\,|\langle\xi,\phi\rangle|\,\lambda_{s_0}\,dy\,dt\le Ce^{-cA^2}\lambda(𝕋).\qquad(12.2)
```
$`\widehat U_\xi\le U_\xi`$. For fixed $`y`$ the function $`U_\xi-\widehat U_\xi`$ is Lipschitz in $`t`$, so $`\partial_t\widehat U_\xi=\partial_tU_\xi`$ for almost all $`t`$ with $`\widehat U_\xi(t,y)=U_\xi(t,y)`$. If $`\widehat U_\xi(t,y)<U_\xi(t,y)`$, there is $`t'`$, $`|t'-t|\le\frac12`$, with $`U_\xi(t',y)+A|t-t'|<U_\xi(t,y)`$, hence $`𝔪(t,y)>A`$, where $`𝔪(t,y)`$ is the supremum of the averages of $`|\partial_tU_\xi(\cdot,y)|`$ over all intervals of length $`\le\frac12`$ with one end point $`t`$. So $`|\partial_tU_\xi-\partial_t\widehat U_\xi|\le2\,𝔪\,𝟏[𝔪>A]`$ almost everywhere. Let $`𝔪_1,𝔪_2`$ be the corresponding maximal functions of $`\langle\xi,q_{s_0}\rangle`$ and $`\omega_\xi`$. $`𝔪\le𝔪_1+𝔪_2`$, so $`𝔪𝟏[𝔪>A]\le2𝔪_1𝟏[𝔪_1>A/2]+2𝔪_2𝟏[𝔪_2>A/2]`$. By the maximal theorem on the circle (in $`t`$, for every $`y`$ and $`\xi`$), with all norms with respect to $`𝟏_{|\xi|\le R_*}dℙ\,\lambda_{s_0}dy\,dt`$,
```math
\|𝔪_2\|_2\le C\|\omega_\xi\|_2\le Ce^{-cA^2}\lambda(𝕋)^{1/2},\qquad\|𝔪_1\|_p^p\le C^p\,\|\langle\xi,q_{s_0}\rangle\|_p^p\le C^pp^{p/2}\lambda(𝕋)\quad(p\ge2),
```
because $`|q_{s_0}|\le1`$ (maximum principle) and $`\int\lambda_{s_0}=\lambda(𝕋)`$. So $`\|𝔪_1𝟏[𝔪_1>A/2]\|_2^2\le(A/2)^{2-p}C^pp^{p/2}\lambda(𝕋)\le Ce^{-cA^2}\lambda(𝕋)`$ for $`p=cA^2`$ with a small absolute constant $`c`$ ($`A`$ is so large that $`p\ge2`$). As $`\|\langle\xi,\phi\rangle\|_2\le\lambda(𝕋)^{1/2}`$, the Cauchy–Schwarz inequality gives (12.2).

**12.4. Conclusion.** $`\langle\xi,q_{s_0}\rangle=\partial_t\widehat U_\xi+(\partial_tU_\xi-\partial_t\widehat U_\xi)-\omega_\xi`$. In (12.1) the last two parts contribute at most $`Ce^{-cA^2}\lambda(𝕋)`$. In the first part we replace $`\lambda_{s_0}`$ by $`\lambda_0`$; the error is at most $`A\cdot\frac\varepsilon{A\lambda(𝕋)}\int\int𝔼|\langle\xi,\phi\rangle|\lambda_0\le\varepsilon`$. The rest is
```math
𝔼\,𝟏_{|\xi|\le R_*}\Bigl\langle \widehat U_\xi,\sum_i\xi_iy_i\Bigr\rangle\le CA\,𝔼\Bigl\|\sum_i\xi_iy_i\Bigr\|_{ℱ(𝕋^2)} .
```
So $`\Pi-4\varepsilon\le CA\,𝔼\|\sum\xi_iy_i\|+Ce^{-cA^2}\lambda(𝕋)`$; let $`\varepsilon\to0`$. The last assertion of the theorem follows by the choice $`Ce^{-cA^2}\le\delta/2`$. (Measurability in $`\xi`$: $`\xi\mapsto U_\xi\in C(𝕋^2)`$ is continuous on $`\{|\xi|\le R_*\}`$ by Lemma 13, hence so is $`\xi\mapsto \widehat U_\xi`$, and $`\xi\mapsto\langle \widehat U_\xi,y_i\rangle`$ is continuous, since uniform convergence with bounded Lipschitz constants is weak\* convergence.) $`\square`$

# Part 5. Moving strands: proof of Theorem M and of the Corollary

*Conventions.* $`\int`$ without limits is an integral over one period in $`y`$, and $`n=\log\,s`$. $`C'`$ denotes constants which depend only on $`𝖺,𝗇,M_F`$. The path $`Y`$ of Part 1 does not occur in this part; $`Y_w`$ are the strands.

## 13. Data, and what is used from Part 3

**13.1. Smooth data.** Let $`𝗉\ge1`$, $`𝕋_{𝗉}=ℝ/𝗉ℤ`$. Let $`\lambda_0(t,y)>0`$, $`𝗏_0(t,y)\inℝ`$ and $`𝐟(t,y)`$ (values in a finite dimensional Euclidean space $`𝖤`$) be smooth on $`[0,1]\times𝕋_{𝗉}`$, with
```math
\partial_t\lambda_0=-(𝗏_0\lambda_0)',\qquad|𝗏_0|\le1,\qquad|\partial_t𝐟|\le1,\qquad|𝐟'|\le1 .\qquad(13.1)
```
$`\Lambda:=\int\lambda_0\,dy`$ does not depend on $`t`$ ($`\int dy`$ is over one period). For every fixed $`t`$ we apply Sections 1 and 8 to $`\lambda_0(t,\cdot)`$ and $`h=𝐟(t,\cdot)`$. (Parts 1 to 3 are written for $`𝗉=1`$. The general case follows with the same constants by the scaling $`y=𝗉\tilde y`$, $`s=𝗉^2\tilde s`$, $`h=𝗉\tilde h`$, $`U=𝗉\tilde U`$, $`l=𝗉\tilde l`$, which does not change $`\lambda,𝖼,D,a,k,\alpha,g,\hat p,u,\Theta`$. The number $`s_0`$ becomes $`s_0/𝗉^2`$, but no constant depends on $`s_0`$.) So the functions $`\lambda,𝖼,l,a,k,W=s/𝖼,m,h,G,\alpha,g,Q`$ of these sections now depend on $`(t,s,y)`$ (in this part we write $`h,m`$ for $`h_s,m_s`$; so $`h=𝐟`$ and $`m=y`$ at $`s=0`$), $`D=l\partial_y`$, $`W\,dn=𝖼\lambda\,ds`$, and $`ℛ`$ is defined by (8.1). Fix $`s_0\in(0,1]`$, $`n_0=\log\,s_0`$, $`n_1=n_0-3`$, and let $`\bar Q`$ be the solution of (8.4), $`N=24`$. By Lemmas 1–3 and 11
```math
\begin{gathered}
|a|\le\tfrac2{\sqrt3},\quad-2\le k\le\tfrac23,\quad|D^ja|+|D^jk|\le C_j,\quad0<\alpha\le17,\quad|G|\le\alpha,\\
ℛ[G]=ℛ[\alpha]=0,\quadℛ[Q]=2\alpha|Dg|^2\in[0,C],\quad|DQ|\le C,\quad0\le Q\le\bar Q\le\alpha,\\
ℛ[\bar Q]=24(\bar Q-Q)\ (n\ge n_1),\quad\bar Q(n_1)=Q(n_1).
\end{gathered}\qquad(13.2)
```
($`|DQ|\le C`$ holds for all $`n`$, by Lemma 11(i) and $`DQ=2\langle g,DG\rangle-|g|^2D\alpha`$.) The functions $`\lambda,𝖼,k,W,m,h,G,\alpha,g,Q`$ are smooth in $`(t,s,y)`$ for $`s\ge0`$, because the data are smooth and $`\lambda_0>0`$; $`l`$ and $`a`$, which contain the factor $`s^{1/2}`$, are smooth for $`s>0`$, and $`\bar Q`$ is smooth for $`n\ge n_1`$.

**13.2. Cells.** For $`P=(y_1,n')`$ let $`𝒵(P)`$ be the cell of Section 4.2, and
```math
𝒵^*(P)=\{(y,n):\vartheta_{n'}(y_1,y)\le3,\ n'-2\le n\le n'+1\}.
```
$`\mathrm{av}^*_P\varphi`$ is the mean of $`\varphi`$ over $`𝒵^*(P)`$ with respect to $`\frac{dy}{l(y,n')}\,dn`$. On $`𝒵^*(P)`$ the functions $`l,W,\lambda`$ are comparable with their values at $`P`$, and in the coordinate $`\int_{y_1}^ydz/l(z,n')`$ and the time $`n`$ the operators $`\partial_n-b_2D^2-b_1D-b_0`$, $`b_2\in\{\frac12,1\}`$, with $`b_0,b_1`$ polynomials in $`a,k`$, are uniformly parabolic with smooth coefficients and absolute constants (Lemma 3 and Section 2.1, applied a bounded number of times; $`l`$ is nondecreasing in $`n`$ and changes at most by the factor $`e^{4/3}`$ in two units of time).

**13.3. The law.** $`A\ge1`$; $`\Psi,\eta,\kappa,K_1,A_1=K_1A`$ are as in Section 9.2 ($`\Psi(p)=p`$ for $`|p|\le A`$, $`0\le\Psi'\le1`$, $`|\Psi|\le2A`$; $`\eta=1`$ on $`[-A_1/2,A_1/2]`$, $`0\le\eta\le1`$); $`\kappa,K_1`$ are the absolute constants of Proposition 14. For $`\xi\in 𝖤`$ let $`\hat p=\langle\xi,g\rangle`$ and
```math
\begin{gathered}
F=\eta(u)\,\alpha\Psi(\hat p)+\tfrac\kappa2u(Q+\bar Q),\qquad\Theta=\partial_uF,\quad|\Theta|\le\tfrac18;\\
\partial_\sigma U=𝖼U''-\tfrac2\lambda(𝖼\lambda F)',\qquad U'=F+u .
\end{gathered}\qquad(13.3)
```
By Lemma 13, for $`\xi`$ in a bounded set there is a solution $`(U,u)`$ for $`s\ge s_0`$ with $`u=0`$, $`U=\langle\xi,h\rangle`$ for $`s\ge S`$, and $`|u|\le A_1`$, $`|U'|\le CA`$. It is smooth in $`(s,y)`$, $`C^1`$ in $`t`$ (with its $`y`$-derivatives), and continuous in $`\xi`$. (Here the coefficients depend on $`t`$ also through $`\lambda_0(t,\cdot)`$. This changes nothing in the proof: $`t`$ is a parameter in a compact interval, all data are smooth in $`t`$, and $`S`$ can be chosen uniformly in $`t`$, because $`\lambda_0`$ is bounded below by a positive number. What we use below is that $`u,U`$ and their $`y`$-derivatives are $`C^1`$ in $`t`$, that $`\partial_t\partial_sU=\partial_s\partial_tU`$, and that $`u=0`$ and $`U=\langle\xi,h\rangle`$ for $`s\ge S`$ and all $`t`$; so there are no boundary terms at $`S`$.)

**13.4. Rarity.** For fixed $`t`$ the function $`u`$ of 13.3 is the function $`u`$ of Section 10 for the data $`\lambda_0(t,\cdot)`$ and $`h=𝐟(t,\cdot)`$. *Gaussian case*, Proposition 14: with $`𝔼_*:=𝔼[\,\cdot\,𝟏_{|\xi|\le R_*}]`$
```math
ℳ:=\sup\{𝔼_*\langle u\rangle_1(P):P=(y,n'),\,n'\ge n_0\}\le Ce^{-cA^2}\qquad\text{for all }t,R_*.\qquad(13.4)
```
*Labels*, Lemma 15: let $`x_1,\dots,x_{𝖭}`$ be elements of the unit ball of $`\mathrm{Lip}_0(𝒮)`$ with the first modulus $`M_F`$, let $`𝖫`$ be a linear map from $`\mathrm{Lip}_0(𝒮)`$ into the smooth functions on $`[0,1]\times𝕋_{𝗉}`$ which does not increase $`\mathrm{Lip}_t`$ and $`\mathrm{Lip}_y`$ (so $`|\partial_y(𝖫x)(t,\cdot)|\le\|x\|`$ for every $`t`$, as it is required in 10.1), and let $`𝖤=ℝ^{𝖭}`$, $`𝐟=𝖭^{-1/2}(𝖫x_1,\dots,𝖫x_{𝖭})`$, $`\xi_{𝖩}=𝖭^{1/2}𝟏_{𝖩}`$, $`\#𝖩=𝗇`$. So $`\hat p=\hat p_{𝖩}=\sum_{i\in𝖩}g^i`$. If $`A=A(𝖺)=1+C_1(𝖺+1)`$, then
```math
\begin{gathered}
ℳ:=\sup\{𝔼_{𝖩}\langle u\rangle_1(P):P=(y,n'),\,n'\ge n_0\}\le C'𝖭^{-𝖺-1},\\
ℙ_{𝖩}\bigl(|\hat p_{𝖩}|>A\bigr)\le C'𝖭^{-𝖺-2}\ \text{ at every place, for all }t.
\end{gathered}\qquad(13.5)
```

## 14. Moving slices

Let $`𝗏=𝗏_s(t,y)`$ be the solution of $`\partial_s𝗏=\frac12𝖼𝗏''-\frac32𝖼'𝗏'`$, $`𝗏_{s=0}=𝗏_0`$, and $`𝖣_t:=\partial_t+𝗏\,\partial_y`$.

**Lemma 17.** (i) $`\partial_t\lambda_s=-(𝗏_s\lambda_s)'`$. (ii) $`|𝗏_s|\le1`$. (iii) $`\int_{-\infty}^\infty\int W|𝗏'|^2dy\,dn\le\Lambda`$ for every $`t`$.

*Proof.* (i) Note $`(𝖼\lambda)'=-𝖼'\lambda`$. $`I:=𝗏\lambda`$ satisfies $`\partial_sI=\lambda(\frac12𝖼𝗏''-\frac32𝖼'𝗏')+𝗏(𝖼\lambda)''=\frac12(𝖼I')'`$. So $`\zeta:=\partial_t\lambda+I'`$ solves $`\partial_s\zeta=\frac12(𝖼\zeta)''`$ [ $`\partial_t(\lambda^{1/2})=\frac12𝖼\,\partial_t\lambda`$ ], $`\zeta_{s=0}=0`$, and $`\zeta=0`$. (ii) is the maximum principle. (iii) $`\frac d{ds}\int\lambda 𝗏^2=-\int 𝖼\lambda|𝗏'|^2`$ by integration by parts, and $`\int\lambda_0𝗏_0^2\le\Lambda`$. $`\square`$

From (i), for smooth $`\varphi(t,s,y)`$:
```math
\begin{gathered}
𝖣_t\lambda=-𝗏'\lambda,\quad𝖣_t(𝖼\lambda)=-\tfrac12𝗏'𝖼\lambda,\quad𝖣_t𝖼=\tfrac12𝗏'𝖼,\\
𝖣_t(\varphi')=(𝖣_t\varphi)'-𝗏'\varphi',\quad𝖣_t\partial_s\varphi=\partial_s𝖣_t\varphi-(\partial_s𝗏)\varphi' .
\end{gathered}\qquad(14.1)
```
Let $`\dot h=𝖣_th`$, $`\dot m=𝖣_tm`$, $`\dot G:=𝖣_tG=\dot h'-𝗏'G`$, $`\dot\alpha:=𝖣_t\alpha=\dot m'-𝗏'\alpha`$, $`\dot Q:=𝖣_tQ=2\langle g,\dot G\rangle-|g|^2\dot\alpha`$, $`\dot{\bar Q}:=𝖣_t\bar Q`$, and
```math
\Sigma_0^2:=|𝗏'|^2+|\dot G|^2+\dot\alpha^2,\qquad\Sigma^2:=\Sigma_0^2+\dot{\bar Q}^2;\qquad|\dot Q|\le3\Sigma_0 .
```
$`\Sigma`$ does not depend on $`\xi`$. (For static strands $`𝗏=0`$, and $`\dot G,\dot{\bar Q}`$ are the functions of Section 11.)

**Lemma 18.** $`\partial_s\dot h=𝖼\dot h''-2𝖼'\dot h'-\frac32\lambda^{-1}(𝖼\lambda 𝗏'G)'`$, and the same with $`\dot m,\alpha`$ in place of $`\dot h,G`$. For every $`t`$: $`\displaystyle\int_{-\infty}^\infty\!\!\int W\Sigma_0^2\,dy\,dn\le C\Lambda`$.

*Proof.* The equation follows by applying $`𝖣_t`$ to $`\partial_sh=𝖼h''-2𝖼'h'`$ and (14.1). Integration by parts gives $`\frac d{ds}\int\lambda|\dot h|^2=-2\int 𝖼\lambda|\dot h'|^2+3\int 𝖼\lambda 𝗏'\langle\dot h',G\rangle\le-\int 𝖼\lambda|\dot h'|^2+C\int 𝖼\lambda|𝗏'|^2`$. At $`s=0`$ $`\dot h=\partial_t𝐟+𝗏_0𝐟'`$, $`|\dot h|\le2`$, and $`\dot m=𝗏_0`$. Use Lemma 17(iii) and $`|G|\le\alpha\le17`$. $`\square`$

*Equations in arc length.* For a function $`\varphi`$ let $`𝒟\varphi:=s\bigl[\lambda^{-1}(𝖼\lambda\varphi)'\bigr]'=D^2\varphi-\frac a2D\varphi-k\varphi`$. Differentiate the equations for $`𝗏`$, $`\dot h`$, $`\dot m`$ in $`y`$ and multiply by $`s`$:
```math
\partial_n𝗏'=\tfrac12D^2𝗏'-\tfrac54aD𝗏'-\tfrac32k𝗏',\qquadℛ[\dot G+𝗏'G]=\tfrac32𝒟(𝗏'G),\qquadℛ[\dot\alpha+𝗏'\alpha]=\tfrac32𝒟(𝗏'\alpha).\qquad(14.2)
```
In general, if $`ℛ[\varphi]=\zeta`$, then $`ℛ[𝖣_t\varphi+𝗏'\varphi]=\frac32𝒟(𝗏'\varphi)+𝖣_t\zeta+𝗏'\zeta`$ (take a primitive of $`\varphi`$; or directly from (14.1)). For $`\varphi=\bar Q`$:
```math
ℛ[\dot{\bar Q}+𝗏'\bar Q]=\tfrac32𝒟(𝗏'\bar Q)+24\bigl(\dot{\bar Q}+𝗏'\bar Q-\dot Q-𝗏'Q\bigr)\qquad(n\ge n_1).\qquad(14.3)
```

**Lemma 19 (regularity on cells).** (i) $`\sup_{𝒵(P)}\Sigma_0^2\le C\,\mathrm{av}^*_P\Sigma_0^2`$ for every $`P=(y_1,n')`$. (ii) $`\sup_{𝒵(P)}\Sigma^2\le C\,\mathrm{av}^*_P\Sigma^2`$ if $`n'\ge n_0`$.

*Proof.* All equations are linear with coefficients as in 13.2, and all statements are quadratic. So for vector valued functions one may argue for every coordinate and add; no constant depends on the dimension. $`𝒵'`$ denotes sets between $`𝒵(P)`$ and $`𝒵^*(P)`$, for example $`\{\vartheta_{n'}(y_1,y)\le2,\ n'-1\le n\le n'+1\}`$ and, in (ii), also $`\{\vartheta_{n'}(y_1,y)\le\frac52,\ n'-\frac32\le n\le n'+1\}`$.

(i) By interior estimates for the first equation (14.2), $`\sup_{𝒵'}(|𝗏'|+|D𝗏'|+|D^2𝗏'|)\le C(\mathrm{av}^*_P|𝗏'|^2)^{1/2}`$. By $`ℛ[G]=ℛ[\alpha]=0`$ and $`|G|\le\alpha\le17`$ the functions $`D^jG,D^j\alpha`$, $`j\le2`$, are bounded on $`𝒵'`$ (for $`G`$: in the norm of $`𝖤`$, by summing over the coordinates). So $`𝒟(𝗏'G)`$, $`𝒟(𝗏'\alpha)`$ are bounded on $`𝒵'`$ by $`C(\mathrm{av}^*_P|𝗏'|^2)^{1/2}`$, and the interior estimates for the other two equations (14.2) give the claim.

(ii) By (13.2) and (1.2) $`\bar Q`$ and $`D\bar Q`$ satisfy equations of the form (2.6) with the additional terms $`24Q`$ and $`24DQ-2(Dk)\bar Q`$ on the right side, and these are bounded. So by (2.7a) $`|D\bar Q|+|D^2\bar Q|\le C`$ for $`n\ge n_1+\frac12`$. As $`n'\ge n_0=n_1+3`$, the times in $`𝒵^*(P)`$ are $`\ge n_1+1`$, and in (14.3) $`𝒟(𝗏'\bar Q)`$ is bounded on $`𝒵'`$ as in (i); $`|\dot Q+𝗏'Q|\le C\Sigma_0`$ is bounded by (i) (for slightly different cells). The interior estimate for (14.3) gives the claim for $`\dot{\bar Q}+𝗏'\bar Q`$, hence for $`\dot{\bar Q}`$. $`\square`$

## 15. The field $`\bar Q`$ along the flow

**Lemma 20.** For every $`t`$: $`\displaystyle\int_{n_1}^\infty\!\!\int W\dot{\bar Q}^2\,dy\,dn\le C\Lambda`$.

*Proof.* *Energy with the weight $`W`$.* If $`\partial_n\varphi=D^2\varphi-\frac32aD\varphi-2k\varphi+\varphi_1`$, then by integration by parts
```math
\frac d{dn}\int W\varphi^2=\int W\bigl[(1-\tfrac72k)\varphi^2-2(D\varphi)^2+2\varphi\varphi_1\bigr]\le8\int W\varphi^2+2\int W\varphi\varphi_1 ,\qquad(15.1)
```
because $`k\ge-2`$.

*Splitting.* Let $`𝖪`$ be the solution of $`\partial_s𝖪=𝖼𝖪''-2𝖼'𝖪'-\frac32\lambda^{-1}(𝖼\lambda 𝗏'\bar Q)'`$, $`𝖪(n_1)=0`$. As in Lemma 18, $`\frac d{ds}\int\lambda 𝖪^2=-2\int 𝖼\lambda 𝖪'^2+3\int 𝖼\lambda 𝖪'𝗏'\bar Q`$, so $`\int_{n_1}^\infty\int W𝖪'^2\le C\int\!\int W|𝗏'|^2\le C\Lambda`$, since $`0\le\bar Q\le17`$. Differentiation gives $`ℛ[𝖪']=\frac32𝒟(𝗏'\bar Q)`$. So by (14.3) the function $`𝔯:=\dot{\bar Q}+𝗏'\bar Q-𝖪'`$ satisfies
```math
ℛ[𝔯]=24(𝔯-𝔯_1),\qquad𝔯_1:=\dot Q+𝗏'Q-𝖪',\qquad 𝔯(n_1)=(\dot Q+𝗏'Q)(n_1),\qquad(15.2)
```
an equation in which no derivative falls on $`𝗏'`$ or $`\bar Q`$. (At $`n=n_1`$ $`\bar Q=Q`$ for all $`(t,y)`$, so $`\dot{\bar Q}=\dot Q`$.) By (15.1) with $`\varphi_1=-24(𝔯-𝔯_1)`$
```math
\frac d{dn}\int W𝔯^2\le(8-48)\int W𝔯^2+48\int W𝔯𝔯_1\le-16\int W𝔯^2+24\int W𝔯_1^2 .
```
Integrate over $`[n_1,\infty)`$: $`16\int_{n_1}^\infty\int W𝔯^2\le\int W𝔯^2(n_1)+24\int_{n_1}^\infty\int W𝔯_1^2`$. (The energy inequalities are first integrated over $`[n_1,n]`$; the terms at the end $`n`$ have the favourable sign, the integrands are $`\ge0`$, and then $`n\to\infty`$.) As $`𝔯_1^2\le C(\Sigma_0^2+𝖪'^2)`$, the last integral is $`\le C\Lambda`$ by Lemma 18 and the estimate for $`𝖪'`$. For the first term use $`|𝔯(n_1)|\le C\Sigma_0(n_1)`$ and Lemma 19(i) at $`P=(y_1,n_1)`$; multiply by $`W(P)`$ and integrate over $`y_1`$ (Fubini): $`\int W𝔯^2(n_1)\le C\int_{n_1-2}^{n_1+1}\int W\Sigma_0^2\le C\Lambda`$. Finally $`\dot{\bar Q}=𝔯+𝖪'-𝗏'\bar Q`$. $`\square`$

## 16. The law along the flow: an exact identity

Let $`(U,u)`$ be as in 13.3, $`T:=U-\langle\xi,h\rangle`$, $`𝖥:=F-\langle\xi,G\rangle=F-\alpha\hat p`$, $`\omega:=𝖣_tT`$. As $`\partial_\sigma h=𝖼h''-\frac2\lambda(𝖼\lambda h')'`$,
```math
\partial_\sigma T=𝖼T''-\tfrac2\lambda(𝖼\lambda 𝖥)',\qquad T'=𝖥+u,\qquad T=𝖥=u=0\ \text{ for }s\ge S .\qquad(16.1)
```

**Proposition 21.** $`\partial_\sigma\omega=𝖼\omega''-\frac2\lambda(𝖼\lambda𝖧)'`$ with $`𝖧=𝖣_t𝖥+\frac14𝗏'𝖥+\frac34𝗏'u`$, and for every $`t`$ and every $`n_*\ge n_0`$
```math
\begin{aligned}
&\int\lambda\omega^2(n_*)\,dy+2\int_{n_*}^\infty\!\!\int W\bigl|𝖣_tu+\tfrac34𝗏'𝖥+\tfrac14𝗏'u\bigr|^2dy\,dn\\
&\quad =2\int_{n_*}^\infty\!\!\int W\bigl|𝖣_t𝖥+\tfrac14𝗏'𝖥+\tfrac34𝗏'u\bigr|^2dy\,dn .
\end{aligned}\qquad(16.2)
```
*Proof.* Apply $`𝖣_t`$ to (16.1). By (14.1) $`𝖣_t\partial_\sigma T=\partial_\sigma\omega+(\partial_s𝗏)T'`$, $`𝖣_t(𝖼T'')=\frac12𝗏'𝖼T''+𝖼(\omega''-𝗏''T'-2𝗏'T'')`$, $`𝖣_t(\lambda^{-1}(𝖼\lambda 𝖥)')=\lambda^{-1}\bigl(𝖼\lambda(𝖣_t𝖥-\frac12𝗏'𝖥)\bigr)'`$. With $`\partial_s𝗏=\frac12𝖼𝗏''-\frac32𝖼'𝗏'`$ the terms with $`T',T''`$ add up to $`-\frac32(𝖼𝗏'T''+𝖼𝗏''T'-𝖼'𝗏'T')=-\frac32\lambda^{-1}(𝖼\lambda 𝗏'T')'`$. So $`𝖧=𝖣_t𝖥-\frac12𝗏'𝖥+\frac34𝗏'T'`$, and $`T'=𝖥+u`$. Since $`\partial_\sigma\lambda=-(𝖼\lambda)''`$, integration by parts gives
```math
\frac d{d\sigma}\int\lambda\omega^2=\int 𝖼\lambda[-2\omega'^2+4\omega'𝖧]=-2\int 𝖼\lambda(\omega'-𝖧)^2+2\int 𝖼\lambda𝖧^2 .
```
By (14.1) $`\omega'=𝖣_t(T')+𝗏'T'=𝖣_t𝖥+𝖣_tu+𝗏'(𝖥+u)`$, so $`\omega'-𝖧=𝖣_tu+\frac34𝗏'𝖥+\frac14𝗏'u`$. Integrate from $`\infty`$ (where $`\omega=0`$) to $`n_*`$; $`𝖼\lambda\,ds=W\,dn`$. $`\square`$

**Theorem 22.** For every $`t`$ and $`n_*\ge n_0`$
```math
\int\lambda\omega^2(n_*)\,dy\le16\int_{n_0}^\infty\!\!\int W\bigl(𝒴^2+|𝗏'|^2(𝖥^2+u^2)\bigr)dy\,dn,\qquad(16.3)
```
```math
𝒴:=(\eta(u)\Psi(\hat p)-\hat p)\,\dot\alpha+(\eta(u)\Psi'(\hat p)-1)\bigl(\langle\xi,\dot G\rangle-\hat p\,\dot\alpha\bigr)+\tfrac\kappa2u(\dot Q+\dot{\bar Q}).
```
*Proof.* $`𝖣_t𝖥=\Theta\,𝖣_tu+𝒴`$, because $`\alpha𝖣_t\hat p=\langle\xi,\dot G\rangle-\hat p\,\dot\alpha`$. With $`𝖾:=𝖣_tu+\frac34𝗏'𝖥+\frac14𝗏'u`$ the integrand on the right of (16.2) is the square of $`\Theta𝖾+𝒴+𝗏'\bigl[(\frac14-\frac34\Theta)𝖥+(\frac34-\frac14\Theta)u\bigr]`$; as $`|\Theta|\le\frac18`$, it is $`\le\frac1{32}𝖾^2+4𝒴^2+8|𝗏'|^2(𝖥^2+u^2)`$. Absorb the first term in the left side of (16.2). $`\square`$

## 17. Averages

Let $`𝔼`$ denote $`𝔼_*`$ in the Gaussian case and $`𝔼_{𝖩}`$ for labels; $`\rho_*:=Ce^{-cA^2}`$, respectively $`\rho_*:=C'𝖭^{-𝖺}`$.

**Proposition 23.** For every $`t`$ and every $`n_*\ge n_0`$
```math
𝔼\int\lambda|𝖣_tT|^2(n_*)\,dy\le C\rho_*\Lambda,\qquad𝔼\int_{n_0}^{n_0+1}\!\!\int\lambda|T'|^2dy\,dn\le C\rho_*\Lambda .\qquad(17.1)
```

*Proof.* *Step 1. There is a function $`ℰ=ℰ(y,n)\ge0`$, $`n\ge n_0`$, which does not depend on $`\xi`$, such that*
```math
\begin{gathered}
𝔼(𝖥^2+u^2)\le ℰ,\qquad𝔼\bigl[𝒴^2+|𝗏'|^2(𝖥^2+u^2)\bigr]\le ℰ\,\Sigma^2\quad\text{at every place},\\
\langle ℰ\rangle_1(P)\le\rho_*\quad\text{for all }P=(y,n'),\,n'\ge n_0.
\end{gathered}\qquad(17.2)
```
Let $`ℬ`$ be the event $`\{|\hat p|>A\}\cup\{|u|>A_1/2\}`$ at the place. Off $`ℬ`$ we have $`\eta(u)\Psi(\hat p)=\hat p`$, $`\eta(u)\Psi'(\hat p)=1`$. So in general
```math
|𝖥|\le C(A+|\hat p|)𝟏_{ℬ}+C|u|,\qquad|𝒴|\le C𝟏_{ℬ}\bigl((A+|\hat p|)|\dot\alpha|+|\langle\xi,\dot G\rangle|\bigr)+C|u|\,\Sigma .
```
*Gaussian case.* $`\hat p`$ and $`\langle\xi,\dot G\rangle`$ are centred Gaussian variables with variances $`|g|^2\le1`$ and $`|\dot G|^2`$. $`ℙ(|\xi|\le R_*,ℬ)\le\pi:=2e^{-A^2/2}+2A_1^{-1}𝔼|u|`$. By the Cauchy–Schwarz inequality and the fourth moments (17.2) holds with $`ℰ:=C(A^2\pi^{1/2}+𝔼u^2)`$; and by $`u^2\le A_1|u|`$, the concavity of the square root and (13.4), $`\langle ℰ\rangle_1\le CA^2(e^{-A^2/2}+ℳ)^{1/2}+CAℳ\le Ce^{-cA^2}`$.

*Labels.* $`|\hat p_{𝖩}|\le𝗇`$ and $`|\langle\xi_{𝖩},\dot G\rangle|^2=|\sum_{i\in 𝖩}\dot G^i|^2\le𝗇 𝖭|\dot G|^2`$. With $`\pi:=C'𝖭^{-𝖺-2}+2A_1^{-1}𝔼_{𝖩}|u|\geℙ_{𝖩}(ℬ)`$ (17.2) holds with $`ℰ:=C'(𝖭\pi+𝔼_{𝖩}u^2)`$, and $`\langle ℰ\rangle_1\le C'𝖭(𝖭^{-𝖺-2}+ℳ)\le C'𝖭^{-𝖺}`$ by (13.5).

*Step 2.* Let $`n'=n_0+j`$, $`j=0,1,2,\dots`$ Every point $`(y,n)`$ with $`n'\le n\le n'+1`$ lies in $`𝒵(y_1,n')`$ for all $`y_1`$ in a set of $`\vartheta_{n'}`$-length 2. So by Fubini's theorem (for periodic functions, $`y_1`$ over one period), 13.2, (17.2) and Lemma 19(ii), with $`P=(y_1,n')`$,
```math
\begin{aligned}
\int_{n'}^{n'+1}\!\!\int Wℰ\Sigma^2\,dy\,dn&\le\int\frac{dy_1}{l(P)}\int\!\!\int_{𝒵(P)}Wℰ\Sigma^2\,dy\,dn\\
&\le C\int dy_1\,W(P)\,\langle ℰ\rangle_1(P)\,\sup_{𝒵(P)}\Sigma^2\le C\rho_*\int_{n'-2}^{n'+1}\!\!\int W\Sigma^2\,dy\,dn .
\end{aligned}
```
Sum over $`j`$ and use Lemmas 18 and 20: $`\int_{n_0}^\infty\int Wℰ\Sigma^2\le C\rho_*\int_{n_1}^\infty\int W\Sigma^2\le C\rho_*\Lambda`$. With (16.3) and (17.2) this is the first claim. For the second one, $`𝔼|T'|^2=𝔼|𝖥+u|^2\le2ℰ`$, and in the same way $`\int_{n_0}^{n_0+1}\int\lambda ℰ\,dy\,dn\le C\rho_*\int_{n_0}^{n_0+1}\int\lambda\,dy\,dn=C\rho_*\Lambda`$. $`\square`$

## 18. Proof of Theorem M

Let a flow and $`f_1,\dots,f_{𝖭}`$ (or $`f`$) be given. Let $`(\Omega,ℙ)`$ be the set of all $`𝖩`$ with the uniform distribution, respectively $`ℝ^\nu`$ with the Gaussian measure; its elements are denoted by $`\xi`$. $`f_\xi:=f_{𝖩}`$, respectively $`\langle\xi,f\rangle`$. For labels let $`A:=A(𝖺)`$ as in Lemma 15. (For labels, $`\langle\xi,\cdot\rangle`$ in the formulas of Sections 13 to 17 means $`\langle\xi_{𝖩},\cdot\rangle`$; so $`\langle\xi,𝐟\rangle=\sum_{i\in𝖩}𝖫x_i`$.)

**18.1. Smooth data.** Let $`0<\varepsilon<1`$, $`𝒲_\varepsilon=\{w:|Y_w(0)|\le1/\varepsilon\}`$, $`\ell=\frac1\varepsilon+3`$, $`𝗉=4\ell`$. Let $`\mathrm{fold}:ℝ\to[-\ell,\ell]`$ be the $`𝗉`$-periodic, 1-Lipschitz map with $`\mathrm{fold}(y)=y`$ on $`[-\ell,\ell]`$, $`\mathrm{fold}(y)=2\ell-y`$ on $`[\ell,3\ell]`$. Extend $`f_i`$ and $`Y_w`$ to $`t\inℝ`$, constant for $`t\le0`$ and for $`t\ge1`$. Let $`f_i^\varepsilon`$ be the convolution of $`f_i(t,\mathrm{fold}(y))`$ in $`(t,y)`$ with a smooth probability density supported in $`[-\varepsilon,\varepsilon]^2`$, and $`Y_w^\varepsilon`$ the convolution of $`Y_w`$ in $`t`$ with a smooth probability density supported in $`[-\varepsilon,\varepsilon]`$. The map $`f\mapsto f^\varepsilon`$ is linear and does not increase $`\mathrm{Lip}_t,\mathrm{Lip}_y`$, as needed in 13.4; $`|f^\varepsilon_i-f_i|\le2\varepsilon`$ for $`|y|\le\ell-1`$. With $`\dot Y^\varepsilon_w:=\frac d{dt}Y^\varepsilon_w`$ we have $`|\dot Y^\varepsilon_w|\le1`$, $`|Y^\varepsilon_w-Y_w|\le\varepsilon`$, and all $`t`$-derivatives of $`Y_w^\varepsilon`$ are bounded uniformly in $`w`$. With a smooth probability density $`\varrho_\varepsilon`$ supported in $`[-\varepsilon,\varepsilon]`$ let
```math
\begin{gathered}
\lambda_0(t,y)=\sum_{j\inℤ}\int_{𝒲_\varepsilon}\varrho_\varepsilon(y-j𝗉-Y^\varepsilon_w(t))\,d\mu(w)+\frac{\mu(𝒲)}{𝗉},\\
𝗏_0=\frac1{\lambda_0}\sum_j\int_{𝒲_\varepsilon}\varrho_\varepsilon(y-j𝗉-Y^\varepsilon_w(t))\,\dot Y^\varepsilon_w(t)\,d\mu(w).
\end{gathered}
```
These are smooth data as in 13.1 (with $`𝐟=𝖭^{-1/2}(f_i^\varepsilon)_i`$, respectively $`𝐟=f^\varepsilon`$), and $`\Lambda\le2\mu(𝒲)`$.

**18.2. Choice of the scale.** Let $`R_*=1/\varepsilon`$ in the Gaussian case, and $`R_*=(𝗇𝖭)^{1/2}`$ for labels. The data are smooth, so $`\lambda_s\to\lambda_0`$ and $`h_s'\to𝐟'`$ uniformly for $`s\to0`$. Choose $`s_0\in(0,1]`$ so small that $`\lambda_s\ge\frac12\lambda_0`$ and $`|(f^\varepsilon_\xi)'-\langle\xi,h_s\rangle'|\le1`$ for all $`s\in[s_0,es_0]`$, all $`t,y`$ and all $`𝖩`$, respectively $`|\xi|\le R_*`$. (This choice involves only $`\lambda_0`$, $`𝐟`$ and $`R_*`$; the law of 13.3 is constructed after it.) By the second estimate in (17.1), integrated over $`t`$, there is $`n_*\in[n_0,n_0+1]`$, independent of $`t`$ and $`\xi`$, with $`𝔼\int_0^1\int\lambda|T'|^2(n_*)\,dy\,dt\le C\rho_*\Lambda`$. Let $`T^\varepsilon_\xi:=T(\cdot,n_*)`$, and $`T_\xi^\varepsilon:=0`$ if $`|\xi|>R_*`$ in the Gaussian case. Since $`(f^\varepsilon_\xi+T^\varepsilon_\xi)'=(f_\xi^\varepsilon)'-\langle\xi,h\rangle'+U'`$ and $`|U'|\le CA`$, $`f^\varepsilon_\xi+T^\varepsilon_\xi`$ is $`A_2`$-Lipschitz in $`y`$ ($`|\xi|\le R_*`$), $`A_2:=CA`$.

For $`w\in𝒲_\varepsilon`$, $`|z|\le\varepsilon`$: $`\frac d{dt}[T^\varepsilon_\xi(t,Y^\varepsilon_w(t)+z)]=𝖣_tT+(\dot Y^\varepsilon_w-𝗏)T'`$, and $`|\dot Y^\varepsilon_w-𝗏|\le2`$. As $`\sum_j\int_{𝒲_\varepsilon}\varrho_\varepsilon(y-j𝗉-Y^\varepsilon_w)d\mu\le\lambda_0\le2\lambda_{s_*}`$, $`s_*=e^{n_*}`$, (17.1) and the choice of $`n_*`$ give
```math
𝔼\int_0^1\!\!\int_{𝒲_\varepsilon}\!\int\varrho_\varepsilon(z)\Bigl|\frac d{dt}\bigl[T^\varepsilon_\xi(t,Y^\varepsilon_w(t)+z)\bigr]\Bigr|^2dz\,d\mu\,dt\le C\rho_*\,\mu(𝒲).\qquad(18.1)
```

**18.3. Local bounds.** Subtract from $`T_\xi^\varepsilon`$ a constant (independent of $`t`$), such that $`T_\xi^\varepsilon(0,0)=0`$. Let $`b_\xi^2`$ be the integral in (18.1) for fixed $`\xi`$; $`𝔼b_\xi^2\le C\rho_*\mu(𝒲)`$. Fix $`𝗋_0`$ with $`\mu(|Y_w(0)|\le 𝗋_0)\ge\frac12\mu(𝒲)`$, and let $`\varepsilon<1/𝗋_0`$. For every $`\xi`$ there are $`w,z`$ with $`|Y_w(0)|\le 𝗋_0`$, $`|z|\le\varepsilon`$, $`\int_0^1|\frac d{dt}T_\xi^\varepsilon(t,Y_w^\varepsilon+z)|^2dt\le2b_\xi^2/\mu(𝒲)`$. So $`T_\xi^\varepsilon(\cdot,Y_w^\varepsilon(\cdot)+z)`$ varies by at most $`(2b_\xi^2/\mu(𝒲))^{1/2}`$. $`T^\varepsilon_\xi`$ has the Lipschitz constant $`A_\xi:=A_2+𝗇`$, respectively $`A_2+|\xi|`$, in $`y`$. Hence
```math
|T_\xi^\varepsilon(t,y)|\le A_\xi(|y|+2𝗋_0+6)+(2/\mu(𝒲))^{1/2}b_\xi\qquad\text{for all }t,y,
```
and for every $`y`$ the functions $`(\xi,t)\mapsto T_\xi^\varepsilon(t,y)`$ are bounded in $`L^2(ℙ\otimes dt)`$, uniformly in $`\varepsilon`$.

**18.4. The limit.** Choose $`\varepsilon_j\to0`$ such that for all rational $`y`$ $`T^{\varepsilon_j}(\cdot,y)`$ converges weakly in $`L^2(ℙ\otimes dt)`$ to a function $`T(\cdot,y)`$. The inequalities $`|(f_\xi^\varepsilon+T_\xi^\varepsilon)(t,y)-(f_\xi^\varepsilon+T_\xi^\varepsilon)(t,y')|\le A_2|y-y'|`$ survive the weak limit for almost all $`(\xi,t)`$ and all rational $`y,y'`$ (in the Gaussian case they hold for $`|\xi|\le1/\varepsilon_j`$, and these sets exhaust $`ℝ^\nu`$). So for almost all $`(\xi,t)`$ $`T_\xi(t,\cdot)`$ extends to $`ℝ`$, and $`f_\xi+T_\xi`$ is $`A_2`$-Lipschitz in $`y`$.

*Claim: for every $`w`$ and $`|z_j|\le\varepsilon_j`$, $`T_\xi^{\varepsilon_j}(t,Y_w^{\varepsilon_j}(t)+z_j)`$ converges weakly in $`L^2(ℙ\otimes dt)`$ to $`T_\xi(t,Y_w(t))`$.* Because of the Lipschitz constants $`A_\xi\in L^2(ℙ)`$ we may replace $`Y_w^{\varepsilon_j}+z_j`$ by $`Y_w`$, and $`Y_w`$, up to an error $`\delta`$, by a step function with rational values. For a constant value on an interval the claim is the definition of $`T`$. Let $`\delta\to0`$. As the sequence $`(z_j)`$ is arbitrary, the convergence is uniform in $`|z|\le\varepsilon_j`$, for every test function and every $`w`$.

Let $`\varphi\in C_c^\infty(0,1)`$, and let $`\chi(\xi,w)`$ be bounded and measurable, $`\chi=0`$ for $`|Y_w(0)|>𝗋_1`$. Integration by parts in $`t`$, the claim (with dominated convergence in $`w,z`$, by 18.3) and (18.1) (for $`j`$ so large that $`𝗋_1\le1/\varepsilon_j`$) give
```math
\begin{aligned}
&\Bigl|𝔼\int\!\!\int T_\xi(t,Y_w(t))\varphi'(t)\chi\,dt\,d\mu\Bigr|\\
&\quad =\lim_j\Bigl|𝔼\int\!\!\int\!\!\int\varrho_{\varepsilon_j}\frac d{dt}\bigl[T_\xi^{\varepsilon_j}(t,Y^{\varepsilon_j}_w+z)\bigr]\varphi\chi\,dz\,d\mu\,dt\Bigr|\\
&\quad \le\bigl(C\rho_*\mu(𝒲)\bigr)^{1/2}\|\varphi\chi\|_{L^2(ℙ\otimes dt\otimes \mu)},
\end{aligned}
```
and the same for finite sums of such products, which are dense in $`L^2`$. So there is $`\omega\in L^2(ℙ\otimes dt\otimes \mu)`$, $`\|\omega\|^2\le C\rho_*\mu(𝒲)`$, which for almost all $`(\xi,w)`$ is the weak derivative of $`t\mapsto T_\xi(t,Y_w(t))`$. For almost all $`(\xi,w)`$ this function agrees for almost all $`t`$ with an absolutely continuous function $`\tilde T_\xi(t,w)`$, $`\partial_t\tilde T_\xi=\omega_\xi`$.

**18.5. All $`t`$.** Fix $`\xi`$ outside of a null set (for labels: any $`𝖩`$). For almost all $`w`$ $`\tilde T_\xi(\cdot,w)`$ exists; let $`\tilde U_\xi(t,w):=f_\xi(t,Y_w(t))+\tilde T_\xi(t,w)`$. For two such $`w,w'`$ the inequality $`|\tilde U_\xi(t,w)-\tilde U_\xi(t,w')|\le A_2|Y_w(t)-Y_{w'}(t)|`$ holds for almost all $`t`$, and by continuity for all $`t\in[0,1]`$. Let $`𝒲^0_\xi`$ be the set of those $`w`$ for which moreover the pair $`(Y_w,\tilde U_\xi(\cdot,w))`$ lies in the support of the image of $`\mu`$ in the separable space $`C([0,1])^2`$; it has full measure. Put
```math
U_\xi(t,y):=\mathop{\mathrm{ess\,inf}}\limits_{w}\bigl(\tilde U_\xi(t,w)+A_2|y-Y_w(t)|\bigr)\qquad(\text{with respect to }\mu).
```
(The infimum is finite, because it is at least $`\tilde U_\xi(t,w_0)-A_2|y-Y_{w_0}(t)|`$ for $`w_0\in𝒲^0_\xi`$.) [Measurability: $`\tilde T_\xi(t,w)`$ is the limit of the means of $`T_\xi(\cdot,Y_w(\cdot))`$ over small intervals at $`t`$, so it is measurable in $`(\xi,t,w)`$; and it is continuous in $`t`$. So $`U_\xi(t,y)`$ is measurable in $`(\xi,t,y)`$, and $`U_{𝖩}`$ is a Borel function, because for every number $`b`$ the set of all $`(t,y)`$ with $`\mu(\{w:\tilde U_{𝖩}(t,w)+A_2|y-Y_w(t)|<b\})>0`$ is a Borel set (Tonelli).] $`U_\xi`$ is $`A_2`$-Lipschitz in $`y`$ for every $`t`$, and
```math
U_\xi(t,Y_w(t))=\tilde U_\xi(t,w)\qquad\text{for all }w\in𝒲_\xi^0\text{ and all }t\in[0,1].\qquad(18.2)
```
[ $`\ge`$ by the inequality; $`\le`$ because for every $`\delta>0`$ the $`w'`$ with $`\|Y_{w'}-Y_w\|_\infty+\|\tilde U_\xi(\cdot,w')-\tilde U_\xi(\cdot,w)\|_\infty<\delta`$ have positive measure.] So $`\frac d{dt}[(U_\xi-f_\xi)(t,Y_w(t))]=\omega_\xi(t,w)`$, and $`\|\omega\|^2\le C\rho_*\mu(𝒲)`$ is (0.4), respectively (0.5). The Lipschitz constant is $`A_2=CA(𝖺)`$, which depends only on $`𝖺`$ (this is the number called $`A(𝖺)`$ in the theorem), respectively $`CA`$. For $`\xi`$ in the null set put $`U_\xi:=0`$. $`\square`$

## 19. Proof of the Corollary

For bounded $`A`$ (0.7) follows from $`\Pi\le2\mu(𝒲)`$. So let $`A`$ be larger than an absolute constant (such that also $`c_0A^2\ge2`$ for the number $`c_0`$ below). Let $`f:[0,1]\timesℝ\to\ell_2^{\,\nu}`$ be 1-Lipschitz and let $`U_\xi,𝒲_\xi^0,\omega_\xi`$ be as in Section 18 for $`f`$ and $`A`$. Let $`\tau_\xi(t,w)=U_\xi(t,Y_w(t))`$ for $`w\in𝒲_\xi^0`$, and $`𝗊(t,w)=\frac d{dt}[f(t,Y_w(t))]`$, $`|𝗊|\le2`$. So $`\partial_t\tau_\xi=\langle\xi,𝗊\rangle+\omega_\xi`$.

*Good points.* Let $`𝔪_\xi(t,w)`$ be the supremum of the averages of $`|\partial_t\tau_\xi(\cdot,w)|`$ over all intervals in $`[0,1]`$ with one end point $`t`$, and $`𝒢_\xi=\{(t,w):w\in𝒲_\xi^0,\ 𝔪_\xi(t,w)\le A\}`$. If $`(t,w),(t_1,w_1)\in𝒢_\xi`$, then we go first along the strand $`w`$ to the time $`t_1`$ and then laterally; by (18.2) (for the time $`t_1`$)
```math
|\tau_\xi(t,w)-\tau_\xi(t_1,w_1)|\le A|t-t_1|+CA|Y_w(t_1)-Y_{w_1}(t_1)|\le(1+C)A\bigl(|t-t_1|+|Y_w(t)-Y_{w_1}(t_1)|\bigr).
```
By McShane's theorem there is a $`C_5A`$-Lipschitz function $`\widehat U_\xi`$ on $`𝒮`$, $`C_5=1+C`$, with $`\widehat U_\xi(t,Y_w(t))=\tau_\xi(t,w)`$ on $`𝒢_\xi`$. (The functionals (0.6) vanish on the constants, so it does not matter that $`\widehat U_\xi`$ need not vanish at the base point.)

*Comparison.* For $`w\in𝒲_\xi^0`$ we have $`\frac d{dt}[\widehat U_\xi(t,Y_w(t))]=\partial_t\tau_\xi(t,w)`$ for almost all $`t`$ with $`(t,w)\in𝒢_\xi`$ (points of density of this set of times). At almost all other times $`|\frac d{dt}[\widehat U_\xi(t,Y_w(t))]|\le2C_5A\le2C_5𝔪_\xi`$ and $`|\partial_t\tau_\xi|\le𝔪_\xi`$. Therefore
```math
\begin{aligned}
\int\!\!\int\langle\xi,\phi\rangle\,\partial_t\tau_\xi\,dt\,d\mu&\le\Bigl\langle\widehat U_\xi,\sum_i\xi_iy_i\Bigr\rangle+C\int\!\!\int|\langle\xi,\phi\rangle|\,𝔪_\xi𝟏[𝔪_\xi>A]\,dt\,d\mu\\
&\le C_5A\Bigl\|\sum_i\xi_iy_i\Bigr\|_{ℱ(𝒮)}+C\int\!\!\int|\langle\xi,\phi\rangle|\,𝔪_\xi𝟏[𝔪_\xi>A]\,dt\,d\mu .
\end{aligned}\qquad(19.1)
```
Take the expectation of the first and of the last member of (19.1) (they are measurable in $`\xi`$; measurability of $`\xi\mapsto\widehat U_\xi`$ is not needed). As $`𝔼\langle\xi,\phi\rangle\langle\xi,𝗊\rangle=\langle\phi,𝗊\rangle`$ and $`𝔼\langle\xi,\phi\rangle^2\le1`$, the left side is at least $`\sum_i\langle f_i,y_i\rangle-\mu(𝒲)^{1/2}(Ce^{-cA^2}\mu(𝒲))^{1/2}`$.

*The bad points.* $`𝔪_\xi\le𝔪_1+𝔪_2`$ with the corresponding maximal functions of $`\langle\xi,𝗊\rangle`$ and $`\omega_\xi`$, so $`𝔪_\xi𝟏[𝔪_\xi>A]\le2𝔪_1𝟏[𝔪_1>A/2]+2𝔪_2`$. By the maximal theorem on $`[0,1]`$, for every $`w`$ and $`\xi`$, all norms being those of $`L^p(ℙ\otimes dt\otimes \mu)`$: $`\|𝔪_2\|_{L^2}\le C\|\omega\|_{L^2}\le Ce^{-cA^2}\mu(𝒲)^{1/2}`$, and $`\|𝔪_1\|_{L^p}^p\le C^p\,𝔼\int\!\int|\langle\xi,𝗊\rangle|^p\le C^pp^{p/2}\mu(𝒲)`$ for $`p\ge2`$, since $`|𝗊|\le2`$. So $`\|𝔪_1𝟏[𝔪_1>A/2]\|_{L^2}^2\le(A/2)^{2-p}C^pp^{p/2}\mu(𝒲)\le Ce^{-cA^2}\mu(𝒲)`$ for $`p=c_0A^2`$ with a small absolute constant $`c_0`$. By the Cauchy–Schwarz inequality the expectation of the last term of (19.1) is at most $`Ce^{-cA^2}\mu(𝒲)`$.

Altogether $`\sum_i\langle f_i,y_i\rangle\le C_5A\,𝔼\|\sum\xi_iy_i\|_{ℱ(𝒮)}+Ce^{-cA^2}\mu(𝒲)`$. Take the supremum over $`f`$. The last assertion follows as in 12.4, by the choice $`Ce^{-cA^2}\le\delta/2`$. $`\square`$

# Part 6. Remarks and credits

## 20. Remarks (not needed for the proofs)

(20.1) *Is $`\alpha`$ itself log-Lipschitz?* The majorant $`\varphi_M`$, Lemma 6 and the number $`M`$ are needed because we do not use a bound $`|D\alpha|\le C\alpha`$. One of the AI agents that checked Part 1 before the audit has given an argument for $`|D^j\alpha|\le C_j\alpha`$, $`j\ge1`$, and $`|\partial_n\alpha|\le C\alpha`$ with absolute constants. With these bounds $`\varphi_M=\alpha`$ for $`M\ge C`$, Theorem 7 would follow from Proposition 4 alone, and Lemma 6 would be superfluous. This argument has not been checked by anybody else, and it is not used here. It has to use more than the facts that $`\alpha`$ is positive and bounded and satisfies a uniformly parabolic equation in arc length. For $`\lambda_0=1`$ (that is $`a=0`$, $`l=s^{1/2}`$ and the equation $`\partial_nv=D^2v`$) the function $`v=\varepsilon+\frac12\mathrm{erfc}(y/2\sqrt s)`$ has these properties for all past times, but $`|D\log\,v|\approx\frac R2`$ at the point $`y=Rl`$ if $`\varepsilon`$ is tiny.

(20.2) *Why Proposition 4 is true.* In the exact tail of one pole $`𝔢=𝔭=0`$, and for $`𝔳=d=0`$ (3.13) becomes $`\frac d{dn}\int\varrho\alpha=\int\varrho\alpha\,[-\frac43+2\hat r\bar r+a\hat r+2D\bar r]`$. If $`\varrho`$ is almost flat with respect to arc length, that is, if $`\hat r`$ is small in $`L^4(\varrho)`$, then $`\alpha`$ decays along the path at the rate $`\frac43`$. The position of the front between two point masses and its motion do not enter.

(20.3) *The size of the constants.* The proofs give no constants of a realistic size. For example, according to one of the AI agents that checked the text before the audit, the proof of Proposition 4 gives a constant of the order $`10^5`$ for $`𝔳=d=0`$, $`J=1`$. In the numerical experiments of this agent with random and with extreme measures (mass ratios up to $`10^{14}`$) the quotient of the two sides was at most $`2.5`$, and the constants in Theorem 7(a), (b) for $`\delta_0=\frac12`$, without killing in (a), were at most about $`3.9`$. These numbers are illustrations and prove nothing. The numerical tests in Section 7 of `AUDIT-PLANE-UNIFORM-MODULI-2.md` agree with (20.1) and (20.3).

(20.4) *Different measures, unions of flows.* If $`\langle f,y_i\rangle=\int\!\int\partial_tf\,\phi_i\,dt\,d\lambda_i`$ with $`|\phi_i|\le1`$ and with different finite measures $`\lambda_i`$, then Theorem V applies with $`\lambda=\sum_i\lambda_i`$, because the density $`(\phi_i\,d\lambda_i/d\lambda)_i`$ has the norm $`\le1`$ in $`\ell_2^{\,\nu}`$: $`\sum_i(d\lambda_i/d\lambda)^2\le\sum_id\lambda_i/d\lambda=1`$. As the strands of a flow may cross, the disjoint union of finitely many flows without births is again a flow without births.

(20.5) *The plane, and other time intervals.* Lipschitz functions on $`𝒮`$ can be extended to $`ℝ^2`$ with the same constant, also functions with values in $`\ell_2^{\,\nu}`$, because $`(t,y)\mapsto(\min(\max(t,0),1),y)`$ is a 1-Lipschitz map of $`ℝ^2`$ onto $`𝒮`$ which fixes $`𝒮`$. So $`ℱ(𝒮)`$ is a subspace of $`ℱ(ℝ^2)`$, and the Corollary holds for the functionals (0.6) in $`ℱ(ℝ^2)`$. By scaling, $`[0,1]`$ may be replaced by an interval of length $`\ell_0`$; then $`\mu(𝒲)`$ has to be replaced by $`\ell_0\,\mu(𝒲)`$.

(20.6) *The cylinder.* Theorem M and the Corollary should hold in the same way for $`[0,1]\times(ℝ/\ell_0ℤ)`$ in place of $`𝒮`$, that is, for strands $`Y_w:[0,1]\toℝ/\ell_0ℤ`$ and for functions which are $`\ell_0`$-periodic in $`y`$. Then the folding map in 18.1 is not needed, 18.3 becomes simpler, and in 18.5 and 19 one uses the distance on the circle. (This was noticed by two of the AI agents that checked the text before the audit. The changes have been checked only in outline, and the remark is not used.)

## 21. What this does and does not settle

*Settled:* the inequality (H) for the families of vertical functionals (0.1) with $`|\phi|\le1`$ and $`\Pi\ge\delta\lambda(𝕋)`$, for every finite measure $`\lambda`$ on $`𝕋`$, and for the families (0.6) which are carried by a flow without births, with $`|\phi|\le1`$ and $`\Pi\ge\delta\mu(𝒲)`$, for arbitrary slices. The constant depends only on $`\delta`$, and not on the number $`\nu`$ of functionals, on the measure or the flow, or on the number of scales.

A version of Theorem M(a) for the strands that cross a box, with estimates for $`U_{𝖩}-f_{𝖩}`$ that are valid at every place, also in the gaps between the strands, is the subject of a separate text, `NOTE-LAW-IN-A-BOX.md` (Proposition B). It is neither proved nor used here.

*Not settled:*

* Flows with births, that is with strands which begin or end inside of the time interval. In a general family there may be strands with short lives on all scales.
* Flows whose strands are not graphs over one axis. If one cuts general curves into pieces which are graphs over one of the two axes, then births arise.
* Families (0.1) or (0.6) for which $`|\phi|`$ is only integrable. If $`|\phi|\le W_0`$, one can apply the theorems to $`\phi/W_0`$; so the constant depends on $`\delta/W_0`$. So Theorem V does not show that the space of all functionals (0.1) with $`\phi\in L_1(dt\times\lambda)`$ has cotype 2.

So (H) is not proved for $`ℱ(𝕋^2)`$ or $`ℱ(ℝ^2)`$. The cotype of $`ℱ(ℝ^d)`$, $`d\ge2`$, is open, and no case of Bourgain's question on the Dunford–Pettis property of $`C^{(1)}(𝕋^d)^{**}`$ is decided. (*Added on 31 December 2026:* the case $`d=2`$ of the second question is decided now, with a positive answer; see `NOTE-DUNFORD-PETTIS-PLANE.md`, Theorem Q. The cotype stays open.)

## 22. Credits

* This text was written by an AI system. It was assembled from four earlier notes (Part 1; Part 2; Parts 3 and 4; Part 5), which were also written by AI systems and are not published.
* The main tools are averages with respect to a diffusion; a law from the coarse to the fine scales; the delayed register $`\bar Q`$, the damping term $`\frac\kappa2u(Q+\bar Q)`$ and the cut-off $`\eta(u)`$; the rarity by linear perturbation theory; the exact energy identity for the $`t`$-slope; the fast diffusion in place of the heat flow; the path estimate (Theorem 7), the substitute for a decay of the errors from scale to scale; the rarity in the mean over unit cells; and, for moving strands, the smoothing of the velocity by the same diffusion and the identity (16.2) for the derivative along the flow.
* Some arguments are due to other AI agents: the definition of $`U_\xi`$ by an essential infimum in 18.5, the argument in Section 3.6, and most of the additions in brackets in Part 1.
* Standard tools: the maximum principle, the parabolic Harnack inequality (J. Moser; N. V. Krylov and M. V. Safonov), Calderón–Zygmund operators for the parabolic metric, the Feynman–Kac formula, Girsanov's theorem, Gronwall's lemma, the maximal theorem, McShane's extension theorem, the inf-convolution. For linear parabolic equations we use the $`L_p`$-estimates of N. V. Krylov, *Parabolic and elliptic equations with VMO coefficients*, arXiv:math/0511731v1 (30 November 2005), Theorems 2.1 and 2.4, and the Gaussian bounds of S. Menozzi, A. Pesce, X. Zhang, *Density and gradient estimates for non degenerate Brownian SDEs with unbounded measurable drift*, arXiv:2006.07158v1 (12 June 2020), Theorem 1.2; for quasilinear parabolic equations C. Mantegazza, L. Martinazzi, *A note on quasilinear parabolic equations on manifolds*, arXiv:1010.0733v3 (30 April 2011), Theorem 1.1. The fast diffusion equation $`\partial_s\lambda=(\lambda^{1/2})''`$ is well known; all estimates for it that we use are proved in the text; existence and smoothness are standard.
* The meaning of (H), GT spaces of cotype 2, is explained in [H, (5.4)]; there are the references to the work of G. Pisier and B. Maurey.
* The problem of the cotype of $`ℱ(ℝ^2)`$ goes back to J. Bourgain; see A. Naor, *Metric dimension reduction: a snapshot of the Ribe program*, arXiv:1809.02376v1, Question 7. (There it is asked whether the space of probability measures on $`ℝ^2`$ with the transportation metric is universal; by the theorems of M. Ribe and of B. Maurey and G. Pisier this is the question whether $`ℱ(ℝ^2)`$ has no finite cotype, see A. Andoni, A. Naor, O. Neiman, arXiv:1509.08677v1, Section 1.5.)
* The question on the Dunford–Pettis property goes back to J. Bourgain, *The Dunford–Pettis property for the ball-algebras, the polydisc-algebras and the Sobolev spaces*, Studia Math. 77 (1984), no. 3, 245–253. There it is proved that the spaces $`C^{(k)}(𝕋^d)`$ and their duals have the DPP (a consequence of Theorem 1 there), and the introduction (p. 245) says: "The proof of Th. 1, which is rather soft, is based on sequence arguments and at this point it is not clear how they can be localized in order to show DPP of the bidual spaces."
* I know no source for Theorems V and M. A short search on arXiv (30 December 2026) gave none; I do not claim that there is none. Other cases in which a cotype 2 estimate for a Lipschitz-free space is known are listed in the credits of [H]. In S. Dilworth, D. Kutzarova, M. Ostrovskii, T. Speckhofer, arXiv:2609.31542v1 (25 September 2026), Section 1, the problem of the cotype of $`ℱ(ℝ^2)`$ is called open. L. C. García-Lirola and G. Grelier, *Lipschitz-free spaces, ultraproducts, and finite representability of metric spaces*, arXiv:2207.06108v2 (4 August 2022), Section 5, write that it is a long-standing open problem whether $`ℱ(ℝ^n)`$ has a nontrivial cotype.

---

First part: [`NOTE-FLOWS-ARBITRARY-SLICES.md`](NOTE-FLOWS-ARBITRARY-SLICES.md).
