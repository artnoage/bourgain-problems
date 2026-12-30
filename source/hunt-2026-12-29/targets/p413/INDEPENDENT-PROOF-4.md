*Part 4 of 5 of the second proof for P413 (Section 6). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`INDEPENDENT-PROOF.md`](INDEPENDENT-PROOF.md), contains the theorem, the notation, the table of contents and the information on the audits.*

## 6. The crossing estimate

In this section we prove Proposition 5.6. $`v`$ is of type I; $`N>N_1`$, $`|\kappa|\le2N+R`$, $`|k|\le3N`$, $`y_k`$ with (5.2) and $`E`$ with $`|E|\le\lambda\delta_N`$ are fixed.

### 6.0 Coordinates

By (5.2), $`y_k+\xi+\varphi-\kappa\omega\equiv c_I-(y_k-\xi)-k\omega`$. Let $`(𝒱_ku)(n)=(-1)^nu(k-n)`$. As in (1.2), $`𝒱_k\,h(y_k+\xi+\varphi-\kappa\omega)\,𝒱_k^{-1}=-h(y_k-\xi)`$. We conjugate with $`1\otimes𝒱_k`$, i.e. we use the coordinates $`(n_1,n_2^*)=(n_1,k-n_2)`$ and write again $`n_2`$ for $`n_2^*`$. Then $`𝒜(\xi):=𝒜_N^\kappa(y_k+\xi;E)`$ becomes
```math
𝒜(\xi)=h_{I}(y_k+\xi)\otimes1-1\otimes h_{I^*}(y_k-\xi)+F-E-i\lambda W\quad\text{on }\ell^2(I\times I^*),\qquad I=I_N,\ I^*=k-I_N,\qquad(6.1)
```
where $`F=f(n_1+n_2-k+\kappa)`$ is supported on the strip $`𝒮=\{|n_1+n_2-k+\kappa|\le R\}`$ and $`W=1_{\{|n_1|\ge0.9N\}}+1_{\{|k-n_2|\ge0.9N\}}`$. The resonances now sit near the diagonal $`n_1=n_2`$. For $`i\inℤ`$ let
```math
D(i)=\min\{|2i-k+\kappa|-R,\ 0.9N-|i|,\ 0.9N-|k-i|\},\qquad J(i)=\{n:|n-i|\le\tfrac14D(i)\}.
```
If $`D(i)>0`$, then $`F=0`$ and $`W=0`$ on $`J(i)\times J(i)\subset I\times I^*`$. For every $`D\ge1`$ the set $`\{i:D\le D(i)<2D\}`$ is contained in a union of at most six intervals of length $`\le D`$.

### 6.1 An abstract crossing estimate

**Hypotheses.** $`𝒲`$ is a finite index set, $`|𝒲|\le N^3`$; $`g,r_c,M_0,M_1`$ are positive numbers, $`𝔅\subset I\times I^*`$, $`W=0`$ on $`𝔅`$, $`r_0:=g/(C_2\lambda)`$ with a large constant $`C_2`$. $`\eta:[0,\infty)\to(0,\infty)`$ is the function
```math
\eta(j)=(\log N)^{C_{10}}\exp(-c_9j^{c_9})+N^{-1/25},\qquad c_9:=\tfrac1{10}\min(c_2,c_v),
```
where $`C_{10}`$ is a large constant; $`\eta(j):=\eta(0)`$ for $`j<0`$.

* (X1) $`e^{-N^{1/300}}\le r_c\le r_0^2`$, $`8\delta_N\le r_c^2`$, $`r_c\le\exp(-(\log\log N)^{C_7})`$ for the constant $`C_7:=4/c_9`$, $`\log M_0+\log M_1+\log\lambda\le N^{1/200}`$, $`M_0,M_1\geq 1`$, $`|𝔅|\le N^{0.812}`$.
* (X2) To $`a\in𝒲`$ belong $`i_a\inℤ`$ with $`D_a:=D(i_a)\ge N^{1/10}`$, an interval $`J_a`$ with $`[i_a-\frac15D_a,i_a+\frac15D_a]\subset J_a\subset J(i_a)`$, and a simple eigenvalue $`E_a(y_k)`$ of $`h_{J_a}(y_k)`$ which has distance $`\ge g`$ from the other eigenvalues. Let $`E_a(x)`$ be its analytic continuation and $`P_a(x)`$ the spectral projection, given by the circle $`|z-E_a(y_k)|=g/2`$, for $`|x-y_k|\le r_0`$. Then $`|E_a'(y_k)|\ge g`$, and $`\|1_{\{|n-i_a|\ge D_a/8\}}P_a(x)\|+\|P_a(x)1_{\{|n-i_a|\ge D_a/8\}}\|\le e^{-\gamma D_a/10}`$ for $`|x-y_k|\le r_0`$. If $`a\ne a'`$ and $`J_a\cap J_{a'}\ne\emptyset`$, then $`|E_a(y_k)-E_{a'}(y_k)|\ge g/2`$.
* (X3) Let $`\Pi_a(\xi)=P_a(y_k+\xi)\otimes P_a(y_k-\xi)`$ (extended by $`0`$), $`\Pi=\sum_{a\in𝒲}\Pi_a`$, $`\tilde{𝒜}(\xi)=𝒜(\xi)+\lambda\Pi(\xi)-i\lambda1_{𝔅}`$. Then $`\|\tilde{𝒜}(\xi)^{-1}\|\le M_0`$ for $`|\xi|\le r_c`$, $`\xi\inℂ`$.
* (X4) The set of $`\xi\in[\frac14r_c,\frac12r_c]`$ with $`\|𝒜(\xi)^{-1}\|\le M_1`$ has measure $`\ge\frac18r_c`$.
* (X5) Let $`\varepsilon_a(\xi):=E_a(y_k+\xi)-E_a(y_k-\xi)`$. For $`D\ge N^{1/10}`$ there are at most $`D\eta(0)`$ elements $`a\in𝒲`$ with $`D\le D_a<2D`$, and for all real $`\xi^\sharp\ne0`$, $`|\xi^\sharp|\le r_c`$, all real $`E^\sharp`$, all $`D\geq N^{1/10}`$ and $`j\ge0`$
```math
\#\{a\in𝒲:D\le D_a<2D,\ |\varepsilon_a(\xi^\sharp)-E^\sharp|\le e^{-j}\max(\lambda|\xi^\sharp|,|E^\sharp|)\}\le D\,\eta(j).
```

**Proposition 6.1.** *If (X1)–(X5) hold and $`\lambda`$ is large, then $`|\{\xi\in[-2\delta_N,2\delta_N]:\|𝒜(\xi)^{-1}\|\ge e^{N^b}\}|\le e^{-N^{1/200}}`$.*

*Proof. Step 1: the functions $`\varepsilon_a`$.* The perturbation $`h_{J_a}(x)-h_{J_a}(y_k)`$ is bounded by $`C\lambda r_0\le g/8`$ for $`|x-y_k|\le r_0`$. So $`E_a`$ and $`P_a`$ are analytic there, $`|E_a(x)-E_a(y_k)|\le g/2`$, $`\|P_a(x)\|\le\frac43`$. $`\varepsilon_a`$ is odd and real for real $`\xi`$. With $`b_a=2E_a'(y_k)`$ Cauchy's estimate for $`E_a'''`$ gives $`|\varepsilon_a'(\xi)-b_a|\le Cg|\xi|^2r_0^{-3}\le Cr_0|b_a|\le\frac1{100}|b_a|`$ for $`|\xi|\le2r_c\le2r_0^2`$. Moreover $`g\le|b_a|\le C\lambda`$. Hence $`\varepsilon_a`$ is injective in $`|\xi|\le2r_c`$, and
```math
0.99|b_a||\xi-\xi'|\le|\varepsilon_a(\xi)-\varepsilon_a(\xi')|\le1.01|b_a||\xi-\xi'|.\qquad(6.2)
```
If $`\varepsilon_a(\xi)=E`$ has a solution with $`|\xi|\le2r_c`$, it is unique, hence real; we denote it by $`\xi_a`$. If there is no such solution, then $`|E|\ge1.98|b_a|r_c`$ (as $`\varepsilon_a`$ is real and monotone on $`[-2r_c,2r_c]`$) and $`|\varepsilon_a(\xi)-E|\ge\frac12|b_a|r_c`$ for $`|\xi|\le r_c`$. Let $`𝒲_E`$ be the set of all $`a`$ for which $`\xi_a`$ exists. Since $`|E|=|\varepsilon_a(\xi_a)|`$, with a constant $`C_6`$
```math
|\xi_a|\ge t_E:=\frac{|E|}{C_6\lambda},\qquad|b_a|\,|\xi_a|\le2|E|\qquad(a\in𝒲_E).\qquad(6.3)
```

*Step 2: algebra.* Let $`𝒯=h_I(y_k+\xi)\otimes1-1\otimes h_{I^*}(y_k-\xi)`$. Since $`h_{J_a}(y_k\pm\xi)P_a(y_k\pm\xi)=E_a(y_k\pm\xi)P_a(y_k\pm\xi)`$, $`𝒯\Pi_a-\varepsilon_a\Pi_a`$ consists of boundary terms at the end points of $`J_a`$. As $`F\Pi_a=W\Pi_a=0`$,
```math
𝒜\Pi_a=(\varepsilon_a-E)\Pi_a+ℰ_a,\qquad\,\mathrm{rank}\,ℰ_a\le1,\quad\|ℰ_a\|\le e^{-\gamma D_a/11}.\qquad(6.4)
```
($`ℰ_a = (𝒜-\varepsilon_a+E)\Pi_a`$, and $`\Pi_a`$ has rank one.) Where $`\varepsilon_a(\xi)\ne E`$ for all $`a`$ we put
```math
R=1+\sum_a\frac{\lambda}{\varepsilon_a-E}\Pi_a,\qquad X=\Big[i\lambda1_{𝔅}+\sum_a\frac{\lambda}{\varepsilon_a-E}ℰ_a\Big]\tilde{𝒜}^{-1},\qquad D_*(\xi)=\det(1+X(\xi)).
```
By (6.4)
```math
𝒜R=𝒜+\lambda\Pi+\sum_a\frac{\lambda}{\varepsilon_a-E}ℰ_a=(1+X)\tilde{𝒜}.\qquad(6.5)
```
Let $`B_a`$, $`a\in𝒲_E`$, be the closed disc with centre $`\xi_a`$ and radius $`\delta_a:=e^{-\gamma D_a/40}`$. If $`|\xi|<r_c`$ and $`\xi\notin\bigcup B_a`$, then by (6.2) $`|\varepsilon_a(\xi)-E|\ge\frac12ge^{-\gamma D_a/40}`$ for all $`a`$ and
```math
\Big\|\sum_a\frac{\lambda}{\varepsilon_a-E}ℰ_a\tilde{𝒜}^{-1}\Big\|_1\le N^3\cdot\frac{2\lambda}g M_0\max_ae^{\gamma D_a(\frac1{40}-\frac1{11})}\le\frac12,
```
because $`D_a\ge N^{1/10}`$. By Lemma 1.2 with $`k=|𝔅|`$, $`K=\lambda M_0`$: for $`|\xi|<r_c`$, $`\xi\notin\bigcup B_a`$,
```math
\log|D_*(\xi)|\le U_1:=N^{0.82},\qquad\|(1+X)^{-1}\|\le e^{U_1}/|D_*(\xi)|.\qquad(6.6)
```
If $`D_*(\xi)\ne0`$, then by (6.5) $`𝒜`$ is invertible, $`𝒜^{-1}=R\tilde{𝒜}^{-1}(1+X)^{-1}`$ and $`\|𝒜^{-1}\|\le\|R\|M_0e^{U_1}/|D_*|`$.

*Step 3: a lower bound.* By (X4) there is a real $`\xi_1\in[\frac14r_c,\frac12r_c]`$ with $`\|𝒜(\xi_1)^{-1}\|\le M_1`$ and $`|\xi_1-\xi_a|\ge r_cN^{-4}`$ for all $`a\in𝒲_E`$. So $`|\varepsilon_a(\xi_1)-E|\ge\frac12gr_cN^{-4}\ge e^{-N^{1/200}}`$ for all $`a\in𝒲`$. Let $`\xi=\xi_1`$. For $`a\ne a'`$ we have $`\|\Pi_a\Pi_{a'}\|_1\le e^{-\gamma N^{1/10}/12}`$: this is trivial if $`J_a\cap J_{a'}=\emptyset`$. Otherwise let $`x=y_k+\xi_1`$; from $`h_I(x)P_a(x)=E_a(x)P_a(x)+O(e^{-\gamma D_a/11})`$ and the same (adjoint) relation for $`P_{a'}(x)`$ we get $`(E_a(x)-E_{a'}(x))P_{a'}(x)P_a(x)=O(e^{-\gamma N^{1/10}/11})`$, and $`|E_a(x)-E_{a'}(x)|\ge g/4`$ by (X2), because $`|E_a(x)-E_a(y_k)|\le\|h_{J_a}(x)-h_{J_a}(y_k)\|\le g/8`$ for real $`x`$, and the same holds for $`a'`$. Let $`R'=1-\sum_a\frac{\lambda}{\varepsilon_a+\lambda-E}\Pi_a`$ (note $`|\varepsilon_a-E|\le\frac12\lambda`$ for $`|\xi|\le r_c`$). Since $`\Pi_a^2=\Pi_a`$ and $`\frac{\lambda^2}{(\varepsilon_a-E)(\varepsilon_a+\lambda-E)}=\frac{\lambda}{\varepsilon_a-E}-\frac{\lambda}{\varepsilon_a+\lambda-E}`$, we have
```math
RR'=1-𝒪,\qquad\tilde{𝒜}R'=𝒜-i\lambda1_{𝔅}R'-𝒪',
```
where $`𝒪`$ contains only products $`\Pi_a\Pi_{a'}`$, $`a\ne a'`$, and $`𝒪'=\sum_a\frac{\lambda}{\varepsilon_a+\lambda-E}ℰ_a+\sum_{a\ne a'}\frac{\lambda^2}{\varepsilon_{a'}+\lambda-E}\Pi_a\Pi_{a'}`$; in the second identity the coefficient of $`\Pi_a`$ is $`\lambda-\frac{\lambda(\varepsilon_a-E)}{\varepsilon_a+\lambda-E}-\frac{\lambda^2}{\varepsilon_a+\lambda-E}=0`$. The trace norms of $`𝒪,𝒪'`$ are $`\le e^{-\gamma N^{1/10}/13}`$. So $`R`$ is invertible, $`R^{-1}=R'(1-𝒪)^{-1}`$, and by (6.5) $`1+X`$ is invertible with
```math
(1+X)^{-1}=\tilde{𝒜}R^{-1}𝒜^{-1}=1-i\lambda1_{𝔅}R'(1-𝒪)^{-1}𝒜^{-1}+𝒪'',\qquad\|𝒪''\|_1\le C\lambda^2M_1e^{-\gamma N^{1/10}/13}\le\tfrac12.
```
By Lemma 1.2, $`|D_*(\xi_1)|^{-1}\le e(\lambda N^4M_1)^{|𝔅|}`$, so
```math
\log|D_*(\xi_1)|\ge-N^{0.82}.\qquad(6.7)
```

*Step 4: what has to be shown.* Let $`ℋ`$ be the set of real $`\xi`$, $`|\xi|\le2\delta_N`$, with $`|\varepsilon_a(\xi)-E|\le e^{-N^{1/20}}`$ for some $`a`$; by (6.2) $`|ℋ|\le N^3\cdot4g^{-1}e^{-N^{1/20}}\le e^{-N^{1/21}}`$. If $`\xi\in[-2\delta_N,2\delta_N]\setminusℋ`$, then $`\xi\notin\bigcup B_a`$, $`\|R\|\le N^4\lambda e^{N^{1/20}}`$, and $`\|𝒜(\xi)^{-1}\|\ge e^{N^b}`$ implies $`\log|D_*(\xi)|\le-\frac12N^b`$. Let $`S`$ be the set of $`\xi\in[-2\delta_N,2\delta_N]\setminusℋ`$ with $`\log|D_*(\xi)|\le-\frac12N^b`$. We have to show $`|S|\le\beta_N:=e^{-N^{1/190}}`$. Assume that $`|S|>\beta_N`$. The function $`\log|D_*|`$ is subharmonic in $`\Omega=\{|\xi|<r_c\}\setminus\bigcup_{a\in𝒲_E}B_a`$ and bounded by $`U_1`$. Let $`S''\subset S`$ be compact, and let $`P`$ be the probability that a Brownian motion starting at $`\xi_1`$ hits $`S''`$ before it leaves $`\Omega`$. By the maximum principle in $`\Omega\setminus S''`$ and (6.7)
```math
-N^{0.82}\le\log|D_*(\xi_1)|\le U_1-\big(U_1+\tfrac12N^b\big)P ,\quad\text{so}\quad P\le4N^{0.82-0.95}\le N^{-1/10}.\qquad(6.8)
```
In 6.2 we show that $`S''`$ can be chosen such that $`P\ge N^{-1/20}`$. This contradiction proves the proposition.

### 6.2 The harmonic measure

For a bounded open set $`\Omega'`$ and a compact set $`K`$ let $`P_z[K;\Omega']`$ be the probability that a Brownian motion starting at $`z\in\Omega'`$ hits $`K`$ before or when it leaves $`\Omega'`$ (harmonic measure). Put
```math
j_0=\tfrac14(\log\log N)^{C_7},\quad\varrho=e^{-j_0},\qquad\text{so that }r_c\le\varrho^4,\quad\varrho^{C}\ge N^{-1/1000}\ (\lambda\text{ large}).
```
We shall use the following consequence of the choice $`C_7=4/c_9`$: with $`i_{\max}=\lceil4N^{1/190}\rceil`$ and every constant $`C'`$
```math
\sum_{i=0}^{i_{\max}}\eta(j_0+i-C')\le C(\log N)^{C_{10}}\exp(-\tfrac12c_9(j_0-C')^{c_9})+5N^{\frac1{190}-\frac1{25}}\le(\log N)^{-10};\qquad(6.9)
```
note that $`j_0^{c_9}=4^{-c_9}(\log\log N)^4`$.

*Choice of $`S''`$.* $`S\cap\{|\xi|\ge\beta_N/4\}`$ has measure $`\ge\frac12\beta_N`$. There are at most $`CN^{1/190}`$ numbers $`t=2^i\beta_N/4\le2\delta_N`$, so for one of them and one sign $`S\cap(\pm[t,2t])`$ has measure $`\ge\beta_N/N`$; we write the proof for the sign $`+`$; for the sign $`-`$ it is the same. Let $`\ell=\beta_N^2t`$ and divide $`[t,2t]`$ into at most $`2t/\ell`$ intervals of length $`\le\ell`$. For one of them, with midpoint $`\xi^*`$, its intersection with $`S`$ has measure $`\ge\beta_N^3/(2N)`$. We take for $`S''`$ a compact subset of this intersection with $`|S''|\ge\beta_N^4t`$. So $`S''\subset[\xi^*-\frac\ell2,\xi^*+\frac\ell2]`$, $`t\le\xi^*\le2t`$, $`\frac14\beta_N\le t\le2\delta_N`$. Note that $`\delta_a\le e^{-\gamma N^{1/10}/40}`$ is much smaller than all powers $`\beta_N^{C}`$.

*Step 5: near $`\xi^*`$.* Let $`Z_*`$ be the union of the closed discs with radius $`\varrho t/8`$ and centres $`\xi^*\pm\frac i2\varrho t`$. *Claim: $`P_z[S'';\Omega]\ge\frac1{20}N^{-1/190}`$ for $`z\in Z_*`$.* Let $`\Omega'=\{|\zeta-\xi^*|<4\varrho t\}`$ and $`P_0(\zeta)=P_\zeta[S'';\Omega']`$. The function $`h`$ in the proof of Lemma 1.3 (with $`\frac12\varrho t`$ instead of $`\varrho`$ and $`G'=S''`$) is a lower bound for $`P_0`$, so $`P_0(z)\ge(2\log(40\varrho t/|S''|))^{-1}\ge\frac1{10}N^{-1/190}`$ for $`|z-\xi^*|\le\varrho t`$. If $`|\zeta-\xi^*|\ge\ell/2`$, then
```math
P_0(\zeta)\le P_\zeta[\{|\cdot-\xi^*|\le\ell/2\};\Omega']=\frac{\log^+(4\varrho t/|\zeta-\xi^*|)}{\log(8\varrho t/\ell)},\qquad\log\frac{8\varrho t}\ell\ge2N^{1/190}-j_0\ge N^{1/190}.
```
Let $`a\in𝒲_E`$, $`B_a\cap\Omega'\ne\emptyset`$, $`L_a=\log(8\varrho t/\max(|\xi_a-\xi^*|,\ell))>0`$. Then $`P_0\le L_aN^{-1/190}`$ on $`B_a`$. Let $`G''`$ be the Green function of $`\{|\zeta-\xi^*|<16\varrho t\}`$, $`G''(z,w)=\log\Big|\frac{(16\varrho t)^2-(z-\xi^*)\overline{(w-\xi^*)}}{16\varrho t(z-w)}\Big|`$. We have $`G''(\zeta,\xi_a)\ge\log(14\varrho t/\delta_a)\ge\gamma D_a/50`$ on $`\partial B_a`$, and $`G''(z,\xi_a)\le4`$ for $`z\in Z_*`$, as $`|z-\xi_a|\ge|\mathrm{Im}\,z|\ge\frac38\varrho t`$. Hence $`P_z[B_a;\Omega']\le200/(\gamma D_a)`$ and
```math
P_z[S'';\Omega]\ge P_0(z)-\sum_aP_z[B_a;\Omega']\sup_{B_a}P_0\ge N^{-1/190}\Big(\frac1{10}-\sum_a\frac{200L_a}{\gamma D_a}\Big).
```
Now $`L_a`$ is at most the number of integers $`i\in[0,i_{\max}]`$ with $`|\xi_a-\xi^*|\le8\varrho te^{-i}`$, and this inequality implies, by (6.2), $`|\varepsilon_a(\xi^*)-E|\le C\lambda\xi^*e^{-j_0-i}`$. By (X5) with $`\xi^\sharp=\xi^*`$, $`E^\sharp=E`$, summing over $`i`$ and over dyadic $`D\in[N^{1/10},N]`$, and by (6.9), $`\sum_aL_a/(\gamma D_a)\le C\log N\sum_i\eta(j_0+i-C)\le(\log N)^{-8}`$. This proves the claim.

*Step 6: in the half planes.* Let $`\varrho_1=\max(2t,\varrho^{-1}t_E)`$. As $`t\le2\delta_N`$, $`t_E\le\delta_N`$ and $`8\delta_N\le r_c^2\le\varrho^4r_c`$, we have $`\varrho_1\le\varrho r_c\le r_c/100`$; in particular the regions $`\{|\zeta-z_1|<4H\}`$ used below lie in $`\{|\zeta|<r_c\}`$. Let $`K_2=\{|z|=\varrho_1,|\mathrm{Im}\,z|\ge\frac12|z|\}`$. *Claim: $`P_z[S'';\Omega]\ge N^{-1/100}`$ for $`z\in K_2`$.* The holes $`B_a`$ are contained in $`|\mathrm{Im}\,\zeta|\le e^{-\gamma N^{1/10}/40}`$. If $`z_1,z_2`$ lie in the upper half plane, $`\mathrm{Im}\,z_i\ge\frac12 h`$, $`|z_1-z_2|\le H`$, $`H\geq h`$, then a chain of at most $`C\log(2H/h)`$ discs, each contained together with the disc of the fourfold radius in $`\{\mathrm{Im}\,\zeta>h/8\}`$, connects $`z_1`$ and $`z_2`$; so the probability to hit the disc of radius $`h/8`$ around $`z_2`$ from $`z_1`$ before leaving $`\{\mathrm{Im}\,\zeta>h/8\}\cap\{|\zeta - z_1|<4H\}`$ is $`\ge(h/2H)^C`$. If $`t\ge\frac12\varrho t_E`$, then $`\varrho_1\le2\varrho^{-2}t`$, and we use this with $`h\sim\varrho t`$, $`H\sim\varrho_1`$ to reach $`Z_*`$ from $`K_2`$ (in the upper or in the lower half plane), with probability $`\ge c\,\varrho^{C}`$, and then Step 5. If $`t<\frac12\varrho t_E`$, then the disc $`\{|\zeta|<\frac12t_E\}`$ does not meet any $`B_a`$ by (6.3), $`S''\subset[-\varrho t_E,\varrho t_E]`$, and by the proof of Lemma 1.3 $`P_z[S'';\{|\zeta|<\frac12t_E\}]\ge(2\log(5t_E/|S''|))^{-1}\ge\frac1{12}N^{-1/190}`$ for $`|z|\le\frac18t_E`$; the disc $`\{|z-\frac i{16}t_E|\le\frac1{64}t_E\}`$ (or its conjugate) is reached from $`K_2`$ with probability $`\ge c\varrho^C`$. In both cases the claim follows, because $`\varrho^C\ge N^{-1/1000}`$.

*Step 7: from $`\xi_1`$ to $`K_2`$.* Let $`\Omega_2=\{\varrho_1<|\zeta|<r_c\}`$, $`T'=\log(r_c/\varrho_1)`$, $`\log8\le T'\le2N^{1/190}`$. *Claim: $`P_{\xi_1}[K_2;\Omega_2\setminus\bigcup B_a]\ge c/T'`$.* Without the holes: the circle $`|\zeta|=2\varrho_1`$ is hit before $`|\zeta|=r_c`$ with probability $`\log(r_c/\xi_1)/\log(r_c/2\varrho_1)\ge(\log2)/T'`$, and from each point of this circle the annulus $`\{\varrho_1<|\zeta|<4\varrho_1\}`$ is left through $`K_2`$ with probability $`\ge c`$. So $`P_{\xi_1}[K_2;\Omega_2]\ge c/T'`$. Let $`a\in𝒲_E`$, $`B_a\cap\Omega_2\ne\emptyset`$, so $`0.9\varrho_1\le|\xi_a|\le1.1r_c`$, and $`j_a:=\log^+(|\xi_a|/\varrho_1)`$. Let $`G`$ be the Green function of $`\{\frac12\varrho_1<|\zeta|<2r_c\}`$. This domain contains the disc of radius $`|\xi_a|/4`$ around $`\xi_a`$, so $`G(\zeta,\xi_a)\ge\log(|\xi_a|/4\delta_a)\ge\gamma D_a/50`$ on $`\partial B_a`$. We claim
```math
G(\xi_1,\xi_a)\le C(\log N)\frac{1+j_a}{T'}.\qquad(6.10)
```
If $`|\xi_a|\le r_c/8`$ and $`j_a\le T'/2`$, then $`G(\cdot,\xi_a)`$ is harmonic in $`2|\xi_a|<|\zeta|<2r_c`$ and vanishes for $`|\zeta|=2r_c`$, so $`G(\xi_1,\xi_a)\le\max_{|\zeta|=2|\xi_a|}G(\zeta,\xi_a)\cdot\log(2r_c/\xi_1)/\log(r_c/|\xi_a|)`$, where the denominator is $`\ge T'/2`$; and for $`|\zeta|=2|\xi_a|`$, $`G(\zeta,\xi_a)`$ is at most the Green function of $`\{|\zeta|>\frac12\varrho_1\}`$, which is $`\log\Big|\frac{\zeta\bar\xi_a-\varrho_1^2/4}{\frac12\varrho_1(\zeta-\xi_a)}\Big|\le\log\frac{8|\xi_a|}{\varrho_1}\le3+j_a`$. In the remaining cases $`(1+j_a)/T'\ge c`$, and $`G(\xi_1,\xi_a)`$ is at most the Green function of $`\{|\zeta|<2r_c\}`$, which is $`\le C\log N`$ because $`|\xi_1-\xi_a|\ge r_cN^{-4}`$. This proves (6.10). Hence
```math
P_{\xi_1}\Big[K_2;\Omega_2\setminus\bigcup B_a\Big]\ge\frac c{T'}-\sum_aP_{\xi_1}[B_a;\Omega_2]\ge\frac1{T'}\Big(c-C\log N\sum_a\frac{1+j_a}{\gamma D_a}\Big).
```
By (6.3) and $`\varrho_1\ge\varrho^{-1}t_E`$ we have $`|b_a|\le2|E|/|\xi_a|\le C\lambda e^{-j_0-j_a}`$, i.e. $`|\varepsilon_a(r_c)|\le C\lambda r_ce^{-j_0-j_a}`$. By (X5) with $`\xi^\sharp=r_c`$, $`E^\sharp=0`$ the number of these $`a`$ with $`D\le D_a<2D`$ and $`j_a\ge i`$ is $`\le D\eta(j_0+i-C)`$. Since $`j_a\le T'+1\le i_{\max}`$, the number $`1+j_a`$ is at most twice the number of integers $`i\in[0,i_{\max}]`$ with $`i\le j_a`$. So summing over $`i\in[0,i_{\max}]`$ and over dyadic $`D`$ we get by (6.9) $`\sum_a(1+j_a)/(\gamma D_a)\le(\log N)^{-8}`$. This proves the claim.

By the strong Markov property, Steps 6 and 7 give $`P=P_{\xi_1}[S'';\Omega]\ge\frac c{T'}N^{-1/100}\ge N^{-1/20}`$, which contradicts (6.8). So $`|S|\le\beta_N`$, and with $`|ℋ|\le e^{-N^{1/21}}`$ Proposition 6.1 follows. $`\square`$

### 6.3 Verification of (X1)–(X5) in Regime A

Let $`N_1<N\le N_2=\lambda^{c_*/10}`$, $`\delta_N=\lambda^{-c'/2}`$. We use only the diagonal entries of the matrices. Put
```math
g=\lambda^{1-c'/11},\quad r_c=\lambda^{-c'/5},\quad\sigma_0=\lambda^{-c'/12},\quad M_0=M_1=1,\qquad v_i:=v(y_k+i\omega).
```
(X1): $`r_0^2=\lambda^{-2c'/11}/C_2^2\ge r_c`$, $`r_c^2=\lambda^{-2c'/5}\ge8\delta_N`$, and the other conditions hold if $`C_1\ge400`$ and $`\lambda`$ is large, because $`(\log\lambda)^{C_1}\le N\le\lambda`$.

*Nice sites.* We call $`i\inℤ`$, $`|i|\le4N`$, nice if $`|v_i-v_{i'}|\ge\sigma_0`$ for all $`i'\ne i`$, $`|i'|\le5N`$, and $`|v'(y_k+i\omega)|\ge\sigma_0`$. *At most $`2N^{0.81}`$ of these $`i`$ are not nice.* For the first condition we count the pairs $`p=(i,i')`$, $`i\ne i'`$, with $`|v_i-v_{i'}|<\sigma_0`$ by Lemma 5.4(ii) with $`c^\natural=c'/12`$, $`\tau=-1`$, $`e=0`$, $`x_1=x_2=y_k`$. The exceptional pairs in this lemma do not exist: for $`(1,0,0)\in\mathrm{Sym}_{-1}`$ we would have $`\|(i'-i)\omega\|<4\lambda^{-c'/24}`$, contrary to (0.1). If $`(-1,c_e,0)\in\mathrm{Sym}_{-1}`$, then $`v`$ is of type II and $`c_I-c_e=\frac12`$ by Lemma 1.6(c), so by (5.2)
```math
x_1+x_2+(i+i')\omega-c_e=2y_k+(i+i')\omega-c_e\equiv\tfrac12-\varphi+(\kappa-k+i+i')\omega,\qquad(6.11)
```
and the distance of this number to $`ℤ`$ is $`\ge cN^{-2}>4\lambda^{-c'/24}`$ by (0.2). For the second condition: $`\{x\inℝ/ℤ:|v'(x)|<\sigma_0\}`$ consists of at most $`C`$ arcs of length $`\le C\sigma_0^{c_v}`$ (Lemma 1.6(d)), and by Lemma 1.8 each of them contains at most one of the points $`y_k+i\omega`$.

*(X2).* $`𝒲`$ is the set of nice $`i`$ with $`D(i)\ge N^{1/10}`$; $`i_a=a`$, $`J_a=J(a)`$. For $`|x-y_k|\le r_0`$ the diagonal entries of $`h_{J_a}(x)`$ are $`\lambda v_n+O(\lambda r_0)`$, $`\lambda r_0=g/C_2`$, and $`|\lambda v_n-\lambda v_a|\ge\lambda\sigma_0\gg g`$ for $`n\ne a`$. So for $`n\neq a`$ and $`|z-\lambda v_a|\le\frac34g`$ the entries of $`h_{J_a}(x)-z`$ at $`n`$ have modulus $`\ge\frac12\lambda\sigma_0`$, and at $`a`$ it is $`\ge\frac18g`$ if $`|z-\lambda v_a|\ge\frac14g`$. By Neumann series the resolvent has norm $`\le16/g`$ for $`\frac14g\le|z-\lambda v_a|\le\frac34g`$, the disc $`|z-\lambda v_a|\le\frac14g`$ contains exactly one eigenvalue $`E_a(x)`$, $`E_a(x)=\lambda v(x+a\omega)+O(1)`$, and the other eigenvalues of $`h_{J_a}(y_k)`$ are at distance $`\ge\frac12\lambda\sigma_0\ge g`$. Let $`h'`$ be the restriction of $`h_{J_a}(x)`$ to $`J_a\setminus\{a\}`$. $`(h'-z)^{-1}`$ is analytic in $`|z-\lambda v_a|\le\frac34g`$ and $`|(h'-z)^{-1}(n,n')|\le g^{-1}(4/g)^{|n-n'|}`$. For $`n\ne a`$ and all $`n'`$ the resolvent identity gives
```math
(h_{J_a}(x)-z)^{-1}(n,n')=1_{n'\ne a}(h'-z)^{-1}(n,n')-\sum_{\pm}(h'-z)^{-1}(n,a\pm1)\,(h_{J_a}(x)-z)^{-1}(a,n'),
```
and integration over the circle $`|z-E_a(y_k)|=g/2`$ shows
```math
|P_a(x)(n,n')|\le(C/g)^{\max(|n-a|,|n'-a|)}\qquad(n,n'\in J_a,\ (n,n')\ne(a,a)),\quad P_a(x)(a,a)=1+O(g^{-1})\qquad(6.12)
```
(for the other estimates use the transposed identity; $`\mathrm{tr}\,P_a=1`$). Since $`g\ge\lambda^{9/10}=e^{3.6\gamma}`$, this implies the decay required in (X2). $`E_a-\lambda v(\cdot+a\omega)`$ is analytic and $`O(1)`$ in $`|x-y_k|\le r_0`$, so
```math
E_a'(x)=\lambda v'(x+a\omega)+O(r_0^{-1})\quad(|x-y_k|\le\tfrac12r_0),\qquad|E_a'(y_k)|\ge\lambda\sigma_0-Cr_0^{-1}\ge g.\qquad(6.13)
```
The last condition of (X2) is clear since $`|E_a(y_k)-E_{a'}(y_k)|\ge\lambda\sigma_0-C`$.

*(X3).* Let $`𝔅`$ be the set of all $`p\in I\times I^*`$ with $`W(p)=0`$ such that either $`p`$ is of the form $`(i,i)`$, $`p\notin𝒮`$, $`i\notin𝒲`$; or $`p\in𝒮`$ or $`p_1\ne p_2`$, and the diagonal entry of $`𝒜`$ for $`\xi=0`$, $`E=0`$,
```math
d(p)=\lambda v_{p_1}-\lambda v_{p_2}+F(p),
```
has modulus $`<\lambda^{1-c'/6}`$. We have $`|𝔅|\le N^{0.812}`$: the points $`(i,i)\in𝔅`$ of the first kind have $`i`$ not nice or $`0<D(i)<N^{1/10}`$; for $`p\notin𝒮`$, $`p_1\ne p_2`$ we use Lemma 5.4(ii) with $`c^\natural=c'/6`$ exactly as for the nice sites (the exceptional pairs do not exist); for $`p\in𝒮`$ we return to the coordinates $`n_1=p_1`$, $`n_2=k-p_2`$, where $`d(p)=\lambda v(y_k+n_1\omega)+\lambda v(y_k+\varphi-\kappa\omega+n_2\omega)+f(n_1-n_2+\kappa)`$, and use Lemma 5.4(i) for each of the at most $`2R+1`$ values of $`n_1-n_2`$.

Let $`|\xi|\le r_c`$, $`\xi\inℂ`$. Write $`𝐚=(a,a)`$. By (6.12) $`|\Pi_a(\xi)(p,q)|\le2(C/g)^{\max(|p-𝐚|,|q-𝐚|)}`$ if $`(p,q)\ne(𝐚,𝐚)`$, and $`\Pi_a(\xi)(𝐚,𝐚)=1+O(g^{-1})`$. Hence Schur's test gives $`\lambda\Pi(\xi)=\lambda1_{\{𝐚:a\in𝒲\}}+O(\lambda/g)`$ in norm, and $`\lambda/g=\lambda^{c'/11}`$. So $`\tilde{𝒜}(\xi)`$ is the sum of a diagonal matrix and of a matrix of norm $`\le C\lambda^{c'/11}`$, and the diagonal entries have modulus $`\ge\frac12\lambda^{1-c'/6}`$: compared with $`\xi=0`$, $`E=0`$ they are changed by at most $`C\lambda r_c+\lambda\delta_N\le C\lambda^{1-c'/5}`$; for $`p=(a,a)`$, $`a\in𝒲`$, the entry is $`\lambda+O(\lambda^{1-c'/5})`$; for $`p\in𝔅`$ or $`W(p)\ne0`$ its imaginary part is $`\le-\frac12\lambda`$; for the other $`p`$ see the definition of $`𝔅`$. Hence $`\|\tilde{𝒜}(\xi)^{-1}\|\le1=M_0`$.

*(X4).* As in the proof of Lemma 5.5 (Regime A), $`\|𝒜_N^\kappa(y;E)^{-1}\|\le1`$ for all $`y\in[-1,3]`$ outside a set of measure $`\le4\lambda^{-8c'}\le\frac18r_c`$.

*(X5).* The number of $`a\in𝒲`$ with $`D\le D_a<2D`$ is $`\le6(D+1)\le D\eta(j)`$ for $`0\le j\le1`$. Let $`\xi^\sharp,E^\sharp`$ be real, $`0<|\xi^\sharp|\le r_c`$, $`\mu=\max(\lambda|\xi^\sharp|,|E^\sharp|)`$, $`j\ge1`$, and $`|\varepsilon_a(\xi^\sharp)-E^\sharp|\le e^{-j}\mu`$. As $`|\varepsilon_a(\xi^\sharp)|\le C\lambda|\xi^\sharp|`$, this implies $`|E^\sharp|\le C\lambda|\xi^\sharp|`$. By (6.13) $`\varepsilon_a(\xi^\sharp)=2\lambda\xi^\sharp(v'(y_k+a\omega)+O(r_c+\lambda^{-1}r_0^{-1}))`$. So with $`\hat e=E^\sharp/(2\lambda\xi^\sharp)`$ we get $`|v'(y_k+a\omega)-\hat e|\le\sigma:=C(e^{-j}+\lambda^{-c'/5})`$. The set $`\{x\inℝ/ℤ:|v'(x)-\hat e|\le\sigma\}`$ consists of at most $`C`$ arcs of length $`\le C\sigma^{c_v}`$ (Lemma 1.6(d); the number of zeros of $`v'-e`$ in $`[0,1]`$ is bounded uniformly in $`e`$). By Lemma 1.8 the number of $`a`$ is at most
```math
C(D^{1/2}+D\sigma^{c_v})\le CD\,(N^{-1/20}+e^{-c_vj}+\lambda^{-c'c_v/5})\le D\,\eta(j),
```
since $`D\ge N^{1/10}`$ and $`N\le\lambda^{c'c_v/1000}`$. $`\square`$

### 6.4 Regime B: eigenvectors of the long intervals

Let $`N>N_2=\lambda^{c_*/10}`$, $`\delta_N=e^{-m_g^{1/2}}`$, $`m_g=[N^{\tau_0}]`$, $`m_1=[N^{\tau_1}]`$, $`m_x=[(\log N)^{C_9}]`$, $`l_*=[m_x^{1/(10^4C_0)}]\ge L_0`$, and
```math
g=e^{-m_x^{0.92}},\qquad r_c=e^{-m_x^{0.96}},\qquad M_0=e^{10m_x^b},\qquad M_1=e^{7m_1^b}.
```
$`C_9`$ is so large that $`11N\le e^{l_*^{c_1}/2}`$, $`11N\le e^{m_x^{c_4}/4}`$, $`\varsigma_{m_x}\le N^{-10}`$. So $`N^C`$ is negligible against $`e^{m_x^{0.9}}`$, and $`m_x^C`$ against $`N^{c}`$. (X1) holds for large $`\lambda`$, because $`\tau_1\le1/300`$. The operators in this subsection have the real phase $`y_k`$, and $`I'`$ stands for one of the intervals $`I`$, $`I^*`$, $`I''`$ for the other one; both are contained in $`[-4N,4N]`$.

*Bad centres and pieces.* For $`\zeta\inℝ`$, $`|\zeta|\le C\lambda`$, let $`𝔟(\zeta)`$ be the set of all $`p`$, $`|p|\le5N`$, such that $`I_{l_*}(p)`$ is bad for $`(y_k,\zeta)`$. By Proposition 2.2(b) $`|𝔟(\zeta)|\le l_*^{C_0}\le m_x^{1/10^4}`$. Let $`K\subset[-4N,4N]`$ be an interval of length $`\ge4l_*`$. An end point of $`K`$ is called *quiet* (for $`\zeta`$) if its distance to $`𝔟(\zeta)`$ is $`>2l_*`$; let $`\partial_sK`$ be the set of the other end points. Then
```math
h_K(y_k)u=\zeta'u,\ |\zeta'-\zeta|\le10g\ \Longrightarrow\ |u(p)|\le e^{-\gamma(\mathrm{dist}(p,𝔟(\zeta)\cup\partial_sK)-3l_*)_+}\|u\|_\infty .\qquad(6.14)
```
Indeed, as in the proof of Lemma 3.1(b) (with $`l_*`$ instead of $`l_0`$, and with $`T^l,T^r`$ near quiet ends) we have $`|u(p)|\le\max_je^{-\frac32\gamma|j|}|u(p+j)|`$, $`\frac12l_*-1\le|j|\le2l_*`$, if $`\mathrm{dist}(p,𝔟(\zeta)\cup\partial_sK)>l_*`$, and this can be iterated.

Let $`G:=[m_x^{0.9995}]`$. We divide $`(𝔟(\zeta)\cap I')\cup\partial I'`$ into groups: two consecutive points belong to the same group iff their distance is $`\le G`$. To each group belongs a *piece*: the convex hull, enlarged on both sides by a number between $`\frac18G`$ and $`\frac14G`$ and intersected with $`I'`$. The pieces $`Y_1,\dots,Y_n`$ are disjoint, $`n\le m_x^{1/5000}`$, $`|Y_i|\le\frac1{10}m_x`$, and their ends are quiet except for the ends of $`I'`$. In a neighbourhood of length $`\frac18G`$ there are at most $`\nu_{m_x}\le m_x^{1/1000}`$ centres of intervals which are bad at scale $`l_0(m_x)`$, and $`w(m_x)\nu_{m_x}\le m_x^{0.999}`$; so by the argument of Lemma 3.1(a) the ends inside $`I'`$ can be chosen such that every piece which does not contain an end of $`I'`$ (*inner piece*) is neatly cut at scale $`m_x`$ for $`(y_k,\zeta)`$. A piece which contains an end of $`I'`$ is called an *end piece*.

*Comparison of spectra.* Let $`K`$ be $`I'`$, or a subinterval of $`I'`$ with quiet ends which contains every piece $`Y_i`$ that it meets, or one of these intervals without some of the pieces (then $`h_K`$ is the direct sum over the components); we assume that all components have length $`\ge4l_*`$. (This is true in all applications: $`K`$ is $`I'`$, $`I'\setminus Y_0`$, or, in 6.5, $`J_a`$ or $`J_a\setminus Y_0`$, and the components of these sets have length $`\ge G/2`$.) By (6.14) an eigenvector of $`h_K(y_k)`$ with eigenvalue in $`[\zeta-10g,\zeta+10g]`$ is $`\le e^{-\gamma G/10}`$ outside of $`\bigcup Y_i`$ and at the inner ends of the pieces; the same holds for the eigenvectors of the $`h_{Y_i}(y_k)`$ at the inner ends of $`Y_i`$. By Lemma 1.9, in both directions: for $`[t_1,t_2]\subset[\zeta-9g,\zeta+9g]`$
```math
\#\mathrm{spec}\,h_K\cap[t_1,t_2]\le\#\mathrm{spec}\,\bigoplus_{Y_i\subset K}h_{Y_i}\cap[t_1-e^{-\gamma G/20},t_2+e^{-\gamma G/20}]\qquad(6.15)
```
and conversely, with multiplicities.

*Eigenpairs.* Let $`(\hat u,e)`$ be an eigenpair of $`h_{I'}(y_k)`$, $`\|\hat u\|=1`$, and let $`i(\hat u)`$ be a point where $`|\hat u|`$ is maximal. We use the pieces for $`\zeta=e`$. The *main piece* $`Y_0`$ is the piece containing $`i(\hat u)`$; by (6.14) $`|\hat u(i(\hat u))|\ge m_x^{-1}`$. As $`\sum_{\hat u}|\hat u(i)|^2\le1`$ (orthonormal basis),
```math
\text{every }i\text{ is the point }i(\hat u)\text{ of at most }m_x^2\text{ eigenvectors of }h_{I'}(y_k).\qquad(6.16)
```
$`1_{Y_0}\hat u`$ is an approximate eigenvector, so $`h_{Y_0}(y_k)`$ has an eigenvalue within $`e^{-\gamma G/20}`$ of $`e`$. Let $`\partial_xe`$ be the derivative of the eigenvalue at $`x=y_k`$, $`\partial_xe=\langle\hat u,h'\hat u\rangle`$, $`h'=\lambda v'(y_k+n\omega)`$.

**Definition.** $`(\hat u,e)`$ is **nice** if (n1) $`h_{I'}(y_k)`$ has no other eigenvalue in $`[e-5g,e+5g]`$, and $`h_{I''}(y_k)`$ has at most one eigenvalue in $`[e-5g,e+5g]`$; (n2) $`|\partial_xe|\ge2g`$.

**Lemma 6.2.** (a) *If (n1) holds, then $`|\hat u(n)|\le\exp\{-\frac{19}{10}\gamma(|n-i(\hat u)|-\frac15m_x)_+\}`$ for $`n\in I'`$, and $`\|(h_{I'\setminus Y_0}(y_k)-e)^{-1}\|\le1/(3g)`$.*
(b) *There are at most $`m_x^CN^{4/5}`$ eigenpairs of $`h_I(y_k)`$ and $`h_{I^*}(y_k)`$ which are not nice.*

*Proof.* (a) By (6.15) exactly one eigenvalue of $`\bigoplus h_{Y_i}`$ lies in $`[e-4g,e+4g]`$; it belongs to $`Y_0`$. By (6.15) for $`K=I'\setminus Y_0`$ there is no eigenvalue of $`h_{I'\setminus Y_0}`$ in $`[e-3g,e+3g]`$. This is the second assertion. By Lemma 2.3 (with $`S=0`$, $`V_1=0`$, $`l=l_*`$, for each component of $`I'\setminus Y_0`$, $`k\le2m_x^{1/10^4}+4`$) the kernel of $`(h_{I'\setminus Y_0}(y_k)-e)^{-1}`$ is bounded by $`\frac1{3g}\exp\{-\frac{19}{10}\gamma(|n-n'|-m_x^{0.93})_+\}`$. For $`n\notin Y_0`$, $`\hat u(n)=-\sum(h_{I'\setminus Y_0}(y_k)-e)^{-1}(n,n')\hat u(n'')`$, where the sum is over the at most two pairs $`n'\notin Y_0`$, $`n''\in Y_0`$ of neighbours. As $`|\hat u|\le1`$, $`g^{-1}=e^{m_x^{0.92}}`$, and $`\mathrm{dist}(n,Y_0)\ge|n-i(\hat u)|-\frac1{10}m_x`$, (a) follows.

(b) Let $`(\hat u,e)`$ be an eigenpair of $`h_{I'}(y_k)`$ which is not nice, $`p_1=i(\hat u)`$. We distinguish several cases.

*Case 1: $`p_1`$ is at distance $`\le2m_x`$ from an end of $`I'`$, or $`e`$ is at distance $`\le7g`$ from an eigenvalue of $`h_K(y_k)`$, where $`K`$ is one of the at most $`4m_x`$ intervals of length $`\le m_x`$ which contain an end of $`I`$ or $`I^*`$ and are contained in $`I`$ or $`I^*`$, respectively, and have this end point as end point.* The first condition holds for at most $`Cm_x^3`$ eigenvectors by (6.16). In the second case there are at most $`Cm_x^2`$ eigenvalues $`z`$ of these $`h_K`$, and for each $`z`$ the number of eigenvalues of $`h_{I'}(y_k)`$ in $`[z-7g,z+7g]`$ is at most $`\sum_i(|Y_i|+1)\le m_x^2`$ by (6.15) with $`\zeta=z`$. So Case 1 contributes at most $`Cm_x^4`$.

*Case 2: not Case 1, and (n1) does not hold.* Then the end pieces of $`I`$ and of $`I^*`$ for $`\zeta=e`$ have no eigenvalues in $`[e-6g,e+6g]`$. $`Y_0`$ is an inner piece of $`I'`$ with an eigenvalue very close to $`e`$. By (6.15) for $`I'`$ or for $`I''`$ there are in addition

* (i) two different eigenvalues in $`[e-6g,e+6g]`$ of $`h_Y(y_k)`$ for one inner piece $`Y`$ of $`I'`$ or $`I''`$, or
* (ii) one eigenvalue of $`h_{Y}(y_k)`$ and one of $`h_{Y'}(y_k)`$ in $`[e-6g,e+6g]`$ for two disjoint inner pieces $`Y,Y'`$ of the same interval.

If all pieces occurring in (i) or (ii) are contained in $`I_{50m_x}(p_1)`$, then $`y_k+p_1\omega\in𝒢^2_{m_x}`$ in case (i) and $`y_k+p_1\omega\in𝒢^1_{m_x}`$ in case (ii) (modulo $`1`$); note $`6g\le e^{-m_x^{b_1}}`$. By Lemma 4.4 this holds for at most $`m_x^C`$ points $`p_1`$. Otherwise there is an inner piece $`Y`$ with an eigenvalue in $`[e-6g,e+6g]`$ and a point $`p_2\in Y`$ with $`|p_2-p_1|\ge40m_x`$. The eigenvector $`\phi`$ of $`h_Y(y_k)`$ for this eigenvalue is $`\le e^{-\gamma G/10}`$ at the ends of $`Y`$, and $`Y\subset I_{m_x/2}(p_2)`$; so $`\|T^0_{I_{m_x}(p_2)}(y_k,e)\phi\|\le7g`$, and the same holds for $`p_1`$ and $`Y_0`$. Hence $`m_x`$ is $`(-1)`$-resonant for $`(y_k+p_1\omega,y_k+p_2\omega;0)`$ in the sense of Section 4, with $`\zeta=e`$. This point is not in $`𝒯^{-1}_{m_x}(0)`$: for $`(1,0,0)\in\mathrm{Sym}_{-1}`$ we would have $`\|(p_2-p_1+p)\omega\|<4e^{-m_x^{1/2}}`$ with $`|p|\le6m_x`$, $`p_2-p_1+p\ne0`$, contrary to (0.1); for $`(-1,c_e,0)\in\mathrm{Sym}_{-1}`$ use (6.11) and (0.2) (note $`e^{-m_x^{1/2}}\ll N^{-3}`$). By Proposition 4.3(a) with $`\tau=-1`$, $`E=0`$, there are at most $`m_x^CN^{4/5}`$ such pairs $`(p_1,p_2)`$.

*Case 3: not Case 1, (n1) holds, $`|\partial_xe|<2g`$.* By (a) and (6.15) $`h_{Y_0}(y_k)`$ has exactly one eigenvalue $`z`$ in $`[e-4g,e+4g]`$, $`|z-e|\le e^{-\gamma G/20}`$. If $`i\ne0`$, then $`\|(h_{Y_i}(y_k)-e)1_{Y_i}\hat u\|\le2e^{-\gamma G/10}`$ and $`\|(h_{Y_i}(y_k)-e)^{-1}\|\le1/(4g)`$, so $`\|1_{Y_i}\hat u\|\le e^{-\gamma G/20}`$. Hence $`\hat u`$ is within $`e^{-\gamma G/30}`$ of a normalized eigenvector of $`h_{Y_0}(y_k)`$, and $`|\partial_xz|\le3g`$. So $`y_k+p_1\omega\in𝒢_{m_x}^3(0)`$, and by Lemma 4.4 there are at most $`m_x^C`$ such $`p_1`$.

By (6.16) the number of eigenvectors is at most $`m_x^2`$ times the number of points $`p_1`$. $`\square`$

### 6.5 Verification of (X2)–(X4) in Regime B

*(X2).* Let $`𝒲`$ be the set of all nice eigenpairs $`a=(\hat u_a,e_a)`$ of $`h_I(y_k)`$ with $`D(i_a)\ge2N^{1/10}`$, $`i_a:=i(\hat u_a)`$; $`D_a=D(i_a)`$. We use the pieces of $`I`$ for $`\zeta=e_a`$. Since $`|𝔟(e_a)|(4G+2)\le\frac1{25}D_a`$, there is an interval $`J_a`$ with $`[i_a-\frac15D_a,i_a+\frac15D_a]\subset J_a\subset J(i_a)`$ whose ends have distance $`\ge2G`$ from $`𝔟(e_a)`$. Then $`J_a`$ contains every piece that it meets, in particular $`Y_0`$. By (6.15) and Lemma 6.2(a), $`h_{J_a}(y_k)`$ has exactly one eigenvalue in $`[e_a-\frac72g,e_a+\frac72g]`$; we call it $`E_a(y_k)`$. By Lemma 6.2(a) $`|\hat u_a|\le e^{-0.37\gamma D_a}`$ near the ends of $`J_a`$, so $`\|(h_{J_a}(y_k)-e_a)1_{J_a}\hat u_a\|\le e^{-\frac13\gamma D_a}`$, and with the normalized eigenvector $`\phi_a`$ of $`h_{J_a}(y_k)`$ for $`E_a(y_k)`$ (with suitable sign, extended by $`0`$)
```math
|E_a(y_k)-e_a|\le2e^{-\frac13\gamma D_a},\qquad\|\phi_a-\hat u_a\|\le e^{-\frac14\gamma D_a}.\qquad(6.17)
```
So $`E_a(y_k)`$ has distance $`\ge3g`$ from the other eigenvalues of $`h_{J_a}(y_k)`$; $`|E_a(y_k)-E_{a'}(y_k)|\ge4g`$ for $`a\ne a'`$ by (n1); and $`|E_a'(y_k)-\partial_xe_a|\le e^{-\frac15\gamma D_a}`$, hence $`|E_a'(y_k)|\ge g`$ by (n2).

Decay of $`P_a(x)`$: let $`T_x=h_{J_a\setminus Y_0}(x)`$. By (6.15) and Lemma 6.2(a) $`T_{y_k}`$ has no eigenvalues in $`[e_a-3g,e_a+3g]`$. For $`|x-y_k|\le r_0`$ and $`|z-e_a|\le\frac23g`$ we have $`T_x-z=T_{y_k}-e_a+V_1`$ with a diagonal matrix $`V_1`$, $`|V_1|\le g\le\lambda^{-3l_*}`$. So $`\|(T_x-z)^{-1}\|\le1/(2g)`$, and by Lemma 2.3 (as in the proof of Lemma 6.2(a)) the kernel of $`(T_x-z)^{-1}`$ is bounded by $`g^{-1}\exp\{-\frac{19}{10}\gamma(|n-n'|-m_x^{0.93})_+\}`$; it is analytic in $`z`$. For $`n\in J_a\setminus Y_0`$, $`n'\in J_a`$
```math
(h_{J_a}(x)-z)^{-1}(n,n')=1_{n'\notin Y_0}(T_x-z)^{-1}(n,n')-\sum(T_x-z)^{-1}(n,m)\,(h_{J_a}(x)-z)^{-1}(m',n'),
```
with the sum over the at most two pairs of neighbours $`m\in J_a\setminus Y_0`$, $`m'\in Y_0`$. We integrate over the circle $`|z-E_a(y_k)|=g/2`$, on which $`\|(h_{J_a}(x)-z)^{-1}\|\le3/g`$. The first term does not contribute, and we get for $`|n-i_a|\ge\frac18D_a`$ the bound $`Cg^{-1}\exp\{-\frac{19}{10}\gamma(\frac18D_a-m_x)\}\le e^{-\frac15\gamma D_a}`$ for $`|P_a(x)(n,n')|`$. Since $`P_a(x)`$ is a symmetric matrix, the condition in (X2) follows.

*(X4).* As in the proof of Lemma 5.5 (Regime B): the set of $`y\in[-1,3]`$ for which some box $`Q_{m_1}(p)`$ with $`W_N(p)=0`$ is not good for $`E`$ has measure $`\le CN^2e^{-m_1^{c_4}}\le\frac18r_c`$, and for all other $`y`$ we have $`\|𝒜_N^\kappa(y;E)^{-1}\|\le M_1`$.

*(X3): the set $`𝔅`$.* It consists of all $`p\in I\times I^*`$ with $`W(p)=0`$ which satisfy one of the following conditions.

* ($`𝔅_1`$) $`|p_1-p_2|>6m_x`$, and the box $`Q_{m_x}(p)`$ is not good for $`\xi=0`$, $`E=0`$. (In the original coordinates this is the box with centre $`(p_1,k-p_2)`$; goodness is defined in Section 5.)
* ($`𝔅_2`$) $`|p_1-p_2|\le6m_x`$, and $`D(p_1)<3N^{1/10}`$, or $`|\hat u(p_1)|\ge e^{-m_x}`$ for some eigenpair of $`h_I(y_k)`$ which is not nice, or $`|\hat u(p_2)|\ge e^{-m_x}`$ for some eigenpair of $`h_{I^*}(y_k)`$ which is not nice.

*Claim: $`|𝔅|\le N^{0.812}`$.* ($`𝔅_1`$): the box has the phase $`y_k+p_1\omega`$ and the parameter $`\kappa'=\kappa+p_1+p_2-k`$. If $`|\kappa'|\le2m_x+R`$, then for given $`\kappa'`$ there are at most $`m_x^C`$ such $`p_1`$ (see the conventions after Proposition 5.1; $`m_x<N`$ and $`10N\le e^{m_x^{c_4}/4}`$). If $`|\kappa'|>2m_x+R`$, the box is without interaction, and $`m_x`$ is resonant for $`(x_1,x_2;0)`$, $`x_1=y_k+p_1\omega`$, $`x_2=y_k+\varphi-\kappa\omega+(k-p_2)\omega`$. This point is not in $`𝒯^1_{m_x}(0)`$: for $`(1,\frac12,0)`$ (type II) this follows from (0.2), and for $`(-1,c_I,0)`$ we have by (5.2) $`x_1+x_2-c_I+p\omega\equiv(p_1-p_2+p)\omega`$, $`p_1-p_2+p\ne0`$ for $`|p|\le6m_x`$, and (0.1) applies. So by Proposition 4.3(a) with $`\tau=1`$ there are at most $`m_x^CN^{4/5}`$ such $`p`$. ($`𝔅_2`$): $`W(p)=0`$ and $`|p_1-p_2|\le6m_x`$ imply $`|p_1|<0.9N`$, $`|k-p_1|<0.9N+6m_x`$; so $`D(p_1)<3N^{1/10}`$ holds for at most $`C(N^{1/10}+m_x)`$ numbers $`p_1`$. By (6.14), for an eigenvector $`\hat u`$, $`|\hat u(n)|\ge e^{-m_x}`$ holds for at most $`m_x^2`$ points $`n`$. By Lemma 6.2(b) the number of $`p`$ in $`𝔅_2`$ is at most $`(12m_x+1)(CN^{1/10}+Cm_x+m_x^2\cdot m_x^CN^{4/5})`$. This proves the claim.

*(X3): the inverse for $`\xi=0`$, $`E=0`$.* Let $`G_0=h_I(y_k)\otimes1-1\otimes h_{I^*}(y_k)+F`$ and $`\tilde{𝒜}_0=G_0+\lambda\Pi(0)-i\lambda(W+1_{𝔅})`$. $`G_0`$ and $`\Pi(0)=\sum_aP_a(y_k)\otimes P_a(y_k)`$ are self-adjoint. Let $`\|u\|=1`$ and $`\|\tilde{𝒜}_0u\|=\kappa_0\le1`$. The imaginary part of $`\langle u,\tilde{𝒜}_0u\rangle`$ gives $`\lambda\langle u,(W+1_{𝔅})u\rangle\le\kappa_0`$. As $`0\le W+1_{𝔅}\le2`$, we get
```math
(G_0+\lambda\Pi(0))u=g_1,\qquad\|g_1\|\le\kappa_0+(2\lambda\kappa_0)^{1/2}\le\kappa_1:=3(\lambda\kappa_0)^{1/2},
```
and $`|u(p)|\le(\kappa_0/\lambda)^{1/2}\le\kappa_1`$ if $`W(p)\ne0`$ or $`p\in𝔅`$. Now let $`W(p)=0`$, $`p\notin𝔅`$. We abbreviate $`\varkappa=e^{-N^{1/11}}`$.

*Case 1: $`|p_1-p_2|>6m_x`$.* The box $`Q_{m_x}(p)\subset I\times I^*`$ is good; let $`𝒜_p`$ be its matrix ($`\xi=0,E=0`$) and $`D_p=Q_{\lfloor m_x/2\rfloor}(p)`$. Then
```math
u(p)=\sum_q𝒜_p^{-1}(p,q)\big(1_{D_p}g_1-\lambda1_{D_p}\Pi(0)u+[G_0,1_{D_p}]u\big)(q).
```
For $`q\in D_p`$ we have $`|q_1-q_2|\ge5m_x`$, so $`|q_1-i_a|\ge\frac52m_x`$ or $`|q_2-i_a|\ge\frac52m_x`$ for each $`a\in𝒲`$. By Lemma 6.2(a) and (6.17) $`|\phi_a(q_1)\phi_a(q_2)|\le e^{-4\gamma m_x}+\varkappa`$, and $`\|1_{D_p}\Pi(0)u\|\le e^{-3\gamma m_x}`$. The last term contributes at most $`e^{-\frac12\gamma m_x}`$. So $`|u(p)|\le e^{3m_x^b}\kappa_1+2e^{-\frac12\gamma m_x}`$.

*Case 2: $`|p_1-p_2|\le6m_x`$.* Let $`\hat u_a`$, $`e_a`$ and $`\hat u_b^*`$, $`e_b^*`$ be the eigenvectors and eigenvalues of $`h_I(y_k)`$ and $`h_{I^*}(y_k)`$, $`\Psi_{ab}=\hat u_a\otimes\hat u^*_b`$, $`c_{ab}=\langle\Psi_{ab},u\rangle`$. In $`u(p)=\sum c_{ab}\hat u_a(p_1)\hat u_b^*(p_2)`$ the terms with $`|\hat u_a(p_1)|<e^{-m_x}`$ or $`|\hat u^*_b(p_2)|<e^{-m_x}`$ have the sum $`\le9N^2e^{-m_x}`$. Consider any of the other terms. As $`p\notin𝔅_2`$, both eigenpairs are nice. By Lemma 6.2(a) $`|p_1-i_a|\le\frac12m_x`$, $`|p_2-i_b^*|\le\frac12m_x`$ with $`i_b^*=i(\hat u_b^*)`$. Since $`D(p_1)\ge3N^{1/10}`$ and $`|D(i)-D(i')|\le2|i-i'|`$, we have $`a\in𝒲`$. We take the scalar product of $`(G_0+\lambda\Pi(0))u=g_1`$ with $`\Psi_{ab}`$:
```math
(e_a-e_b^*)c_{ab}+\langle F\Psi_{ab},u\rangle+\lambda\langle\Pi(0)\Psi_{ab},u\rangle=\langle\Psi_{ab},g_1\rangle.\qquad(6.18)
```
On the strip $`𝒮`$, $`|n_1-i_a|+|n_2-i_b^*|\ge|i_a+i_b^*-k+\kappa|-R\ge D(p_1)-8m_x\ge2N^{1/10}`$, so $`\|F\Psi_{ab}\|\le\varkappa`$. By (6.17) and orthogonality $`\langle\phi_{a'},\hat u_a\rangle=O(\varkappa^2)`$ for $`a'\in𝒲`$, $`a'\ne a`$; so $`\Pi(0)\Psi_{ab}=\langle\phi_a,\hat u_a\rangle\langle\phi_a,\hat u_b^*\rangle\,\phi_a\otimes\phi_a+O(\varkappa)`$. We have $`J_a\subset I\cap I^*`$, and by (6.17) $`\|(h_{I^*}(y_k)-e_a)\phi_a\|\le e^{-\frac15\gamma D_a}`$. By (n1) for $`a`$, $`h_{I^*}(y_k)`$ has exactly one eigenvalue $`e^*_{b(a)}`$ in $`[e_a-5g,e_a+5g]`$, and $`\phi_a=\pm\hat u^*_{b(a)}+O(\varkappa^2)`$. If $`b\ne b(a)`$, then $`|e_a-e_b^*|\ge5g`$ and $`\Pi(0)\Psi_{ab}=O(\varkappa)`$, and (6.18) gives $`|c_{ab}|\le(\kappa_1+C\lambda\varkappa)/(5g)`$. If $`b=b(a)`$, then $`|e_a-e_b^*|\le\varkappa`$ and $`\Pi(0)\Psi_{ab}=\Psi_{ab}+O(\varkappa)`$, and (6.18) gives $`|c_{ab}|\le2(\kappa_1+C\lambda\varkappa)/\lambda`$. Altogether $`|u(p)|\le N^3g^{-1}(\kappa_1+\varkappa^{1/2})+9N^2e^{-m_x}`$.

So in all cases $`|u(p)|\le e^{3m_x^b}\kappa_1+N^3g^{-1}\kappa_1+N^{-2}`$. As $`\|u\|=1`$, there is $`p`$ with $`|u(p)|\ge1/(2N+1)`$. Hence $`\kappa_1\ge e^{-4m_x^b}`$, and $`\kappa_0=\kappa_1^2/(9\lambda)\ge e^{-9m_x^b}`$; i.e. $`\|\tilde{𝒜}_0^{-1}\|\le e^{9m_x^b}`$.

*(X3): complex $`\xi`$, $`|\xi|\le r_c`$, and $`|E|\le\lambda\delta_N`$.* By Cauchy's formula $`\|P_a(y_k\pm\xi)-P_a(y_k)\|\le C|\xi|/r_0`$. So $`\tilde{𝒜}(\xi)`$ differs from $`\tilde{𝒜}_0`$ by at most $`C\lambda r_c+\lambda\delta_N+C\lambda N^3r_c/r_0\le e^{-\frac12m_x^{0.96}}\le\frac12e^{-9m_x^b}`$, because $`r_c/r_0=C_2\lambda e^{-m_x^{0.96}+m_x^{0.92}}`$. Hence $`\|\tilde{𝒜}(\xi)^{-1}\|\le2e^{9m_x^b}\le M_0`$.

### 6.6 Verification of (X5) in Regime B: the density of slopes

By (6.16) the number of $`a\in𝒲`$ with $`D\le D_a<2D`$ is at most $`6(D+1)m_x^2\le D\eta(0)`$, if $`C_{10}\ge3C_9`$. The main point is the following lemma. Put $`j_1:=(\log N)^{2/c_9}`$; we choose $`C_9\ge4/c_9`$, so $`j_1\le m_x^{1/2}`$ up to a factor $`2`$.

**Lemma 6.3.** *Let $`\hat e\inℝ`$, $`|\hat e|\le C`$, let $`A`$ be an interval of at most $`D+1`$ integers, $`D\ge N^{1/10}`$, and $`1\le j\le j_1`$. The number of $`a\in𝒲`$ with $`i_a\in A`$ and $`|E_a'(y_k)-\lambda\hat e|\le\lambda e^{-j}`$ is at most $`m_x^CD\,(\exp(-2c_9j^{c_9})+N^{-1/20})`$.*

*Proof of (X5).* Let $`\xi^\sharp,E^\sharp`$ be real, $`0<|\xi^\sharp|\le r_c`$, $`j\ge1`$, $`|\varepsilon_a(\xi^\sharp)-E^\sharp|\le e^{-j}\max(\lambda|\xi^\sharp|,|E^\sharp|)`$. As $`|\varepsilon_a(\xi^\sharp)|\le C\lambda|\xi^\sharp|`$ by (6.2), we have $`|E^\sharp|\le C\lambda|\xi^\sharp|`$; let $`\hat e=E^\sharp/(2\lambda\xi^\sharp)`$. As in Step 1 of the proof of Proposition 6.1, $`|\varepsilon_a(\xi^\sharp)-2\xi^\sharp E_a'(y_k)|\le Cgr_0^{-3}r_c^2|\xi^\sharp|\le e^{-m_x^{0.96}}|\xi^\sharp|`$ (because $`r_c^2g^{-2}\le e^{-\frac32m_x^{0.96}}`$). So $`|E_a'(y_k)-\lambda\hat e|\le\lambda e^{-(j-C)}`$ if $`j\le j_1`$. If $`0\le j<C+1`$, the trivial count $`6(D+1)m_x^2\le D\eta(j)`$ is sufficient. Otherwise, by Lemma 6.3 (with $`j-C`$ instead of $`j`$), applied to the at most six intervals containing $`\{i:D\le D(i)<2D\}`$, the number of these $`a`$ is at most $`m_x^CD(\exp(-2c_9(j-C)_+^{c_9})+N^{-1/20})\le D\eta(j)`$ for $`j\le j_1`$, if $`C_{10}`$ is large compared with $`C_9`$. For $`j=j_1`$ the bound is $`\le D(m_x^Ce^{-c_9(\log N)^2}+m_x^CN^{-1/20})\le DN^{-1/25}`$; so (X5) holds also for $`j>j_1`$. $`\square`$

*Proof of Lemma 6.3.* In this proof, for $`a\in𝒲`$, $`i=i_a`$, $`\hat u=\hat u_a`$. We shall use Lemma 4.4 at scales $`l`$ with $`L_0\le l\le m_x`$. By (6.16) the number of $`a\in𝒲`$ for which $`i_a\in A`$ and $`y_k+i_a\omega\in𝒢`$ (mod $`1`$), $`𝒢=𝒢_l^1,𝒢_l^2`$ or $`𝒢^3_l(\hat e)`$, is at most
```math
m_x^2\,l^C(D^{1/2}+D\varsigma_l)\le m_x^CD(N^{-1/20}+\varsigma_l).\qquad(6.19)
```

*(1) Localization at smaller scales.* Let $`m`$ be an integer, $`20L_0\le m\le m_x`$. We call $`a`$ *$`m`$-localized* if $`|\hat u(i+q)|\le e^{-|q|^{0.93}}|\hat u(i)|`$ for all integers $`q`$ with $`|q|\ge m`$, $`i+q\in I`$. *The number of $`a\in𝒲`$ with $`i_a\in A`$ which are not $`m`$-localized is at most $`m_x^CD(N^{-1/20}+\max_{l\ge[m/20]}\varsigma_l)`$.*

Let $`a`$ be not $`m`$-localized, $`|q|\ge m`$, $`|\hat u(i+q)|>e^{-|q|^{0.93}}|\hat u(i)|`$. Since $`|\hat u(i)|\ge m_x^{-1}`$, Lemma 6.2(a) shows $`|q|\le m_x`$. Let $`l=[|q|/20]\ge L_0`$. By Lemma 3.1(a) there are intervals $`J_1,J_2`$, $`I_{2l}(i)\subset J_1\subset I_{3l}(i)`$, $`I_{2l}(i+q)\subset J_2\subset I_{3l}(i+q)`$, neatly cut at scale $`l`$ for $`(y_k,e_a)`$, such that the intervals of size $`l_0(l)`$ with centres at distance $`\le w(l)`$ from the ends are good also outside of $`J_1,J_2`$. They are disjoint, because $`|q|\ge20l`$. As in the proof of Lemma 3.1(b) it follows that at the points $`n`$ next to the ends of $`J_1`$ and $`J_2`$
```math
|\hat u(n)|\le e^{-\frac34\gamma w(l)}\max|\hat u|=e^{-\frac34\gamma w(l)}|\hat u(i)|\le e^{-\frac34\gamma w(l)+(20l+20)^{0.93}}|\hat u(i+q)|\le e^{-\frac12\gamma w(l)}|\hat u(i+q)| .
```
(This is the place where it is used that $`|\hat u|`$ is maximal at $`i`$, and that $`w(l)=[l^{0.998}]`$.) Hence $`1_{J_1}\hat u`$ and $`1_{J_2}\hat u`$ are approximate eigenvectors: $`\|(h_{J_\nu}(y_k)-e_a)1_{J_\nu}\hat u\|\le2e^{-\frac12\gamma w(l)}\|1_{J_\nu}\hat u\|`$, $`\nu=1,2`$, and $`h_{J_\nu}(y_k)`$ has an eigenvalue within $`e^{-l^{b_1}}`$ of $`e_a`$. Since $`J_\nu-i\subset I_{100l}`$, we have $`y_k+i\omega\in𝒢^1_l`$ (mod $`1`$). Now sum (6.19) over $`l\ge[m/20]`$, $`l\le m_x`$.

*(2) $`j\ge(\log\lambda)^3`$.* Let $`m=[(j/2)^{1/b_1}]`$. Then $`m^{b_1}\le j/2`$, and $`20(L_0+1)\le m\le m_x`$ for large $`\lambda`$, because $`3/b_1>3`$ and $`j\le j_1`$. Let $`a`$ be $`m`$-localized, $`i\in A`$, $`|E_a'(y_k)-\lambda\hat e|\le\lambda e^{-j}`$. Let $`J`$, $`I_{5m}(i)\subset J\subset I_{6m}(i)`$, be neatly cut at scale $`m`$ for $`(y_k,e_a)`$ (Lemma 3.1(a)). At the points next to the ends of $`J`$ we have $`|\hat u|\le e^{-(5m)^{0.93}}|\hat u(i)|`$, so $`h_J(y_k)`$ has an eigenvalue $`z`$ with $`|z-e_a|\le2e^{-(5m)^{0.93}}`$. If it has another eigenvalue in $`[e_a-e^{-m^{b_1}},e_a+e^{-m^{b_1}}]`$, then $`y_k+i\omega\in𝒢^2_m`$. If not, then with a normalized eigenvector $`\phi`$ for $`z`$ (and suitable sign) $`\|1_J\hat u-\|1_J\hat u\|\phi\|\le Ce^{-(5m)^{0.93}+m^{b_1}}`$, and $`\|\hat u-1_J\hat u\|\le Ce^{-(5m)^{0.93}}\cdot m`$ by the $`m`$-localization; hence $`\|\hat u-\phi\|\le e^{-2m^{b_1}}`$, and by (6.17)
```math
|\partial_xz-\lambda\hat e|\le|\partial_xz-\partial_xe_a|+|\partial_xe_a-E_a'(y_k)|+\lambda e^{-j}\le C\lambda e^{-2m^{b_1}}+\lambda e^{-2m^{b_1}}\le\lambda e^{-m^{b_1}} .
```
So $`y_k+i\omega\in𝒢^3_m(\hat e)`$. By (1) and (6.19) the number of all $`a`$ in question is at most $`m_x^CD(N^{-1/20}+\max_{l\ge[m/20]}\varsigma_l)`$. We have $`\varsigma_l\le e^{-l^{c_2}/2}`$ and $`[m/20]\ge j/100`$, so $`\varsigma_l\le e^{-\frac14j^{c_2}}\le\exp(-2c_9j^{c_9})`$, as $`c_2`$ is small, $`c_9\le c_2/10`$ and $`j\geq 1`$.

*(3) $`1\le j\le(\log\lambda)^3`$.* Let $`m=20L_0`$. By (1) the number of $`a`$ with $`i_a\in A`$ which are not $`m`$-localized is at most $`m_x^CD(N^{-1/20}+\lambda^{-1})`$, because $`\varsigma_l\le\lambda^{-1}`$ for $`l\ge L_0=[(\log\lambda)^3]`$ and large $`\lambda`$ (consider $`l\le\lambda^{c_*}`$ and $`l>\lambda^{c_*}`$ separately). Let $`A_0`$ be the set of all $`i\in A`$ for which there is $`q`$, $`0<|q|\le m`$, with $`|v(y_k+(i+q)\omega)-v(y_k+i\omega)|<8\lambda^{-1/2}`$. For fixed $`q`$ we have $`\epsilon_{-1}(1,q\omega,0)=\min(1,\|q\omega\|)\ge cm^{-2}`$; so by Lemma 1.6(d) $`\{x\inℝ/ℤ:|v(x+q\omega)-v(x)|<8\lambda^{-1/2}\}`$ has measure $`\le C(m^2\lambda^{-1/2})^{c_v}\le\lambda^{-c_v/3}`$, and it consists of at most $`C`$ arcs (see the proof of Lemma 5.4(i)). By Lemma 1.8 $`\#A_0\le Cm(D^{1/2}+D\lambda^{-c_v/3})`$, and by (6.16) at most $`m_x^CD(N^{-1/20}+\lambda^{-c_v/3})`$ elements $`a`$ have $`i_a\in A_0`$.

Now let $`a`$ be $`m`$-localized, $`i=i_a\in A\setminus A_0`$. The equation $`(h(y_k)\hat u)(i)=e_a\hat u(i)`$ and the maximality of $`|\hat u(i)|`$ give $`|\lambda v(y_k+i\omega)-e_a|\le2`$. Hence for $`0<|q|\le m`$ we have $`|\lambda v(y_k+(i+q)\omega)-e_a|\ge8\lambda^{1/2}-2\ge4\lambda^{1/2}`$, and the equation at $`i+q`$ gives $`|\hat u(i+q)|\le\frac12\lambda^{-1/2}|\hat u(i)|`$. With the $`m`$-localization we get $`\sum_{n\ne i}|\hat u(n)|^2\le\lambda^{-1/2}`$. So $`|\hat u(i)|^2\ge1-\lambda^{-1/2}>\frac12`$; therefore, as $`\sum_{\hat u}|\hat u(i)|^2\le1`$, $`a`$ is the only $`m`$-localized element of $`𝒲`$ with $`i_a=i`$, and $`\partial_xe_a=\lambda v'(y_k+i\omega)+O(\lambda^{1/2})`$. If $`|E_a'(y_k)-\lambda\hat e|\le\lambda e^{-j}`$, then by (6.17) $`|v'(y_k+i\omega)-\hat e|\le\sigma:=e^{-j}+C\lambda^{-1/2}`$. As in 6.3 this holds for at most $`C(D^{1/2}+D\sigma^{c_v})`$ numbers $`i\in A`$. Altogether we get the bound
```math
m_x^CD\,(N^{-1/20}+\lambda^{-c_v/3}+e^{-c_vj}).
```
Since $`3c_9\le1`$ and $`j\le(\log\lambda)^3`$, $`2c_9j^{c_9}\le\frac{c_v}5\log\lambda`$, and $`2c_9j^{c_9}\le c_vj`$. So the lemma holds in this case, too. $`\square`$

This completes the verification of (X1)–(X5) in both regimes. By Proposition 6.1 the crossing estimate (Proposition 5.6) and with it Proposition 5.1 are proved. $`\square`$

---

Next part: [`INDEPENDENT-PROOF-5.md`](INDEPENDENT-PROOF-5.md) (Sections 7, 8 and 9).
