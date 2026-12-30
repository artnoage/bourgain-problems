*Part 3 of 5 of the second proof for P413 (Sections 4 and 5). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`INDEPENDENT-PROOF.md`](INDEPENDENT-PROOF.md), contains the theorem, the notation, the table of contents and the information on the audits.*

## 4. Boxes without interaction

### 4.1 The separable lemma

Put $`b_1:=0.91`$; so $`\beta<b_1<b`$. **Definition.** Let $`m\ge L_0`$, $`x_1,x_2,E\inℝ`$, $`|E|\le C\lambda`$, $`\tau=\pm1`$. We say that $`m`$ is **$`\tau`$-resonant for $`(x_1,x_2;E)`$** if there is $`\zeta\inℝ`$ with $`\|T^0_{I_m}(x_1,\zeta)^{-1}\|\ge\frac12e^{m^{b_1}}`$ and $`\|T^0_{I_m}(x_2,\tau(E-\zeta))^{-1}\|\ge\frac12e^{m^{b_1}}`$. (The threshold is lower than in the definition of good intervals; this is needed in Section 6.) For $`\tau=1`$ we say "resonant". Let $`W_m(n)=w^0_{I_m}(n_1)+w^0_{I_m}(n_2)`$ on $`Q_m`$, that is, $`W_m\in\{0,1,2\}`$, $`W_m(n)=0`$ iff $`|n|<\frac9{10}m`$, and
```math
𝒜^0_m(x_1,x_2;E)=h_{I_m}(x_1)\otimes1+1\otimes h_{I_m}(x_2)-E-i\lambda W_m .
```

**Lemma 4.1.** *Let $`m\ge L_0`$ be non-resonant for $`(x_1,x_2;E)`$. Then $`\|𝒜_m^0(x_1,x_2;E)^{-1}\|\le e^{m^b}`$ and $`|𝒜_m^0(x_1,x_2;E)^{-1}(p,q)|\le e^{-\frac95\gamma|p-q|}`$ if $`|p-q|\ge m/4`$.*

*Proof.* Let $`T_1=h_{I_m}(x_1)-i\lambda w`$, $`T_2=h_{I_m}(x_2)-i\lambda w`$, $`w=w^0_{I_m}`$, so $`𝒜:=𝒜_m^0=T_1\otimes1+1\otimes T_2-E`$. Let $`M=2me^{m^{b_1}}`$ and $`𝒵=\{\zeta\inℝ:\|(T_1-\zeta)^{-1}\|_{HS}>M\}`$ (including the real eigenvalues of $`T_1`$). By Cramer's rule $`𝒵`$ is given by a polynomial inequality of degree $`\le2(2m+1)`$ in $`\zeta`$, so it is a union of at most $`4m+3`$ open intervals, and it is bounded. For $`\zeta\in𝒵`$ we have $`\|(T_1-\zeta)^{-1}\|>\frac12e^{m^{b_1}}`$, hence $`\|(T_2-(E-\zeta))^{-1}\|\le\frac12e^{m^{b_1}}`$ by non-resonance; this also holds on the closure of $`𝒵`$. Let $`\Gamma`$ be the following closed curve. Its upper part consists of the points $`\zeta+\frac i{2M}`$, $`\zeta\in\overline{𝒵}`$, of the points $`\zeta-\frac i{2M}`$, $`\zeta\in[-C_1\lambda,C_1\lambda]\setminus𝒵`$, and of vertical segments of length $`1/M`$ connecting them at the end points of the components of $`𝒵`$; it is closed by three sides of a rectangle with vertices $`\pm C_1\lambda-\frac{i}{2M}`$, $`\pm C_1\lambda-iC_1\lambda`$, where $`C_1`$ is a large constant. On $`\Gamma`$ we have
```math
\|(T_1-\zeta)^{-1}\|\le2M,\qquad\|(T_2-E+\zeta)^{-1}\|\le2M .\qquad(4.1)
```
Indeed, $`\mathrm{Im}\,T_a=-\lambda w\le0`$, so $`\|(T_1-\zeta)^{-1}\|\le1/\mathrm{Im}\,\zeta`$ if $`\mathrm{Im}\,\zeta>0`$ and $`\|(T_2-E+\zeta)^{-1}\|\le1/|\mathrm{Im}\,\zeta|`$ if $`\mathrm{Im}\,\zeta<0`$; the other bounds follow from the definition of $`𝒵`$ by perturbation by at most $`1/(2M)`$, at the end points of the components of $`𝒵`$ both of them; on the rest of $`\Gamma`$ both norms are $`\le1`$, because the numerical ranges of $`T_1`$ and $`E-T_2`$ are far away. The spectrum of $`T_1`$ lies inside $`\Gamma`$: an eigenvalue has $`\mathrm{Im}\,\le0`$, and if its real part is not in $`𝒵`$, then its imaginary part is $`\le-1/M`$. In the same way the spectrum of $`E-T_2`$ lies outside: it has $`\mathrm{Im}\,\ge0`$, and $`\mathrm{Im}\,\ge1/M`$ if the real part is in $`\overline{𝒵}`$. The operators $`T_1\otimes1`$, $`1\otimes T_2`$ commute; so
```math
𝒜^{-1}=\frac1{2\pi i}\oint_\Gamma(\zeta-T_1)^{-1}\otimes(T_2-E+\zeta)^{-1}d\zeta .\qquad(4.2)
```
(Check it on tensor products of generalized eigenspaces, or multiply by $`𝒜=(T_2-E+\zeta)-(\zeta-T_1)`$ and use $`\oint(\zeta-T_1)^{-1}d\zeta=2\pi i`$, $`\oint(T_2-E+\zeta)^{-1}d\zeta=0`$.) As $`|\Gamma|\le C\lambda+Cm`$, the norm is $`\le C(\lambda+m)M^2\le e^{m^b}`$, because $`b_1<b`$. For the decay we apply Lemma 2.3 to $`T_1-\zeta`$ and $`T_2-E+\zeta`$, $`\zeta\in\Gamma`$, $`|\mathrm{Im}\,\zeta|\le\frac1{2M}`$, with the bound $`2M`$ and with $`l=[m^{\tau^2}]`$, where $`\tau=1/(100C_0)`$ is the exponent of Section 2, if $`m>\lambda^{c_*}`$, $`l=0`$ if $`m\le\lambda^{c_*}`$. Then $`\lambda^{-3l}\ge1/M`$, $`k\le Cl^{C_0}+C`$ by Remark 2.4, and $`C(k+1)(l+1+\log(16M)/g_l)\le m^{0.96}`$, $`g_l\geq\frac{19}{10}\gamma`$. On the remaining part of $`\Gamma`$ the diagonal entries of $`T_1-\zeta`$, $`T_2-E+\zeta`$ have modulus $`\ge\lambda`$, and the kernels are bounded by $`(C/\lambda)^{|n-n'|}`$. So by (4.2) $`|𝒜^{-1}(p,q)|\le C\lambda m\,M^2\exp\{-\frac{19}{10}\gamma(|p-q|_1-2m^{0.96})_+\}`$. $`\square`$

### 4.2 Resonances along segments and their number

Let $`\varsigma_m:=e^{-m^{1/2}/2}`$ if $`L_0\le m\le\lambda^{c_*}`$, and $`\varsigma_m:=e^{-m^{c_2}/2}`$ if $`m>\lambda^{c_*}`$.

**Lemma 4.2.** *Let $`m\ge L_0`$, $`\tau=\pm1`$, $`|s|\le2`$, $`c\inℝ`$, $`|E|\le C\lambda`$, $`e=E/\lambda`$. Suppose $`\epsilon_\tau(s,c+k\omega-s(j\omega-n),e)\ge e^{-m^{1/2}}`$ for all integers $`|j|,|k|\le3m`$ and $`n`$ with $`|j\omega-n|\le1`$. Then the set of all $`x\in[0,1]`$ for which $`m`$ is $`\tau`$-resonant for $`(x,sx+c;E)`$ has measure $`\le\varsigma_m`$. The same is true if the threshold $`\frac12e^{m^{b_1}}`$ in the definition is replaced by $`e^{m^{b_1}}/(8m)`$.*

*Proof.* Let $`x`$ be in this set, $`\zeta`$ as in the definition. There is $`u`$ with $`\|u\|=1`$, $`\|T^0_{I_m}(x,\zeta)u\|\le8me^{-m^{b_1}}`$. The imaginary part of $`\langle u,T^0u\rangle`$ gives $`\|w^0u\|^2\le8me^{-m^{b_1}}/\lambda`$. Let $`\chi=1_{\{|n|\le0.95m\}}`$. The commutator $`[\Delta,\chi]u`$ contains only values of $`u`$ in the layers $`|n|\ge0.9m`$, so $`\|(h(x)-\zeta)\chi u\|\le8me^{-m^{b_1}}+(\lambda+2)\|w^0u\|\le e^{-m^{b_1}/3}`$, while $`\|\chi u\|\ge\frac12`$. In the same way we find a function with support in $`\{|n|\le0.95m\}`$ for $`h(sx+c)`$ and $`\tau(E-\zeta)`$. Let $`x_0`$ run through a grid of mesh $`r_m`$ in $`[0,1]`$ and $`\zeta_0`$ through a grid of mesh $`\frac18\rho_m^+`$ in $`[-C\lambda,C\lambda]`$, and choose them with $`|x-x_0|\le\varrho_m`$, $`|\zeta-\zeta_0|\le\frac18\rho_m^+`$. By Lemma 3.1(a) there are $`J_1,J_2`$, $`I_m\subset J_i\subset I_{3m}`$, clean at scale $`m`$ for $`(x_0,\zeta_0)`$ and $`(sx_0+c,\tau(E-\zeta_0))`$, respectively; let $`\rho_1,\rho_2\in[\frac14\rho_m^+,\frac12\rho_m^+]`$ be admissible. Since $`h_{J_1}(x)`$ and $`h_{J_2}(sx+c)`$ are self-adjoint, they have eigenvalues within $`2e^{-m^{b_1}/3}`$ of $`\zeta`$ and $`\tau(E-\zeta)`$. So $`|E_a(x)+\tau E'_{a'}(sx+c)-\lambda e|\le4e^{-m^{b_1}/3}\le e^{-2m^\beta}`$ in the notation of 3.3 ($`\lambda`$ large). The number of possible data $`(x_0,\zeta_0,J_1,J_2,\rho_1,\rho_2)`$ is $`\le C\lambda(r_m\rho_m^+)^{-1}m^4\nu_m^2`$, which is $`\le e^{7l_0(m)}`$ if $`m>\lambda^{c_*}`$ and $`\le\lambda^{1/2}`$ if $`m\le\lambda^{c_*}`$. If the set in question had measure $`>\varsigma_m`$, one of these data would belong to a set $`S`$ of $`x`$ with $`|S|\ge\sigma_m`$ (note $`\frac12m^{c_2}\ge7m^{\tau_2}`$ in the first and $`\frac12m^{1/2}\ge\frac12\log\lambda`$ in the second case). This is an O-state at scale $`m`$, which contradicts Proposition 3.6. $`\square`$

**Tubes.** Let $`𝒯_m^\tau(E)\subsetℝ^2`$ be empty if $`|E|>\lambda e^{-m^{1/2}}`$, and otherwise the set of all $`(x_1,x_2)`$ with $`\|x_2-s_0x_1-c_0+p\omega\|<4e^{-m^{1/2}}`$ for some $`(s_0,c_0,0)\in\mathrm{Sym}_\tau`$ and some integer $`|p|\le6m`$.

**Proposition 4.3.** *Let $`\omega`$ satisfy (0.1), $`m\ge L_0`$, $`|E|\le C\lambda`$.*
(a) *Let $`\tau=1`$, or $`\tau=-1`$ and $`E=0`$. Let $`x_1,x_2\inℝ`$, $`m\le N\le\varsigma_m^{-1/2}`$. The number of $`p\inℤ^2`$, $`|p|\le N`$, such that $`m`$ is $`\tau`$-resonant for $`(x_1+p_1\omega,x_2+p_2\omega;E)`$ and $`(x_1+p_1\omega,x_2+p_2\omega)\notin𝒯_m^\tau(E)`$ is at most $`m^CN^{4/5}`$.*
(b) *Let $`\varphi'\inℝ`$ and, if $`v`$ is of type II, $`\|\varphi'-\frac12+q\omega\|\ge e^{-m^{1/2}}`$ for all $`|q|\le6m`$. Then $`|\{y\in[0,1]:m\text{ is resonant for }(y,y+\varphi';E)\}|\le\varsigma_m`$.*
(c) *Let $`\sigma'\inℝ`$ and, if $`v`$ is of type I, $`\|\sigma'-c_I+q\omega\|\ge e^{-m^{1/2}}`$ for all $`|q|\le6m`$. Then $`|\{y\in[0,1]:m\text{ is resonant for }(y,\sigma'-y;E)\}|\le\varsigma_m`$.*

*Proof.* (b) and (c) are Lemma 4.2 with $`s=1`$, $`c=\varphi'`$ and $`s=-1`$, $`c=\sigma'`$: by Lemma 1.6 the only point of $`\mathrm{Sym}_1`$ with $`s_0=1`$ is $`(1,\frac12,0)`$ (type II), the only one with $`s_0=-1`$ is $`(-1,c_I,0)`$ (type I), and $`c+k\omega-s(j\omega-n)\equiv c+(k-sj)\omega`$ for $`s=\pm1`$.

(a) Let $`𝒮`$ be the set of all $`(x_1,x_2)\in[0,1]^2`$ for which there is $`\zeta`$ with $`|\zeta|,|E-\zeta|\le C\lambda`$ such that the $`m`$-approximants of $`T^0_{I_m}(x_1,\zeta)`$ and $`T^0_{I_m}(x_2,\tau(E-\zeta))`$ satisfy $`\sum|\mathrm{cof}|^2\ge\frac1{16}e^{2m^{b_1}}|\det|^2`$. It is a projection of a compact semialgebraic set in $`ℝ^3`$ of degree $`\le Cm^4`$; so it is closed and semialgebraic of degree $`\le m^C`$, it contains all points of $`[0,1]^2`$ for which $`m`$ is $`\tau`$-resonant (a resonance forces $`|\zeta|,|E-\zeta|\le\lambda+3`$), and at its points $`m`$ is $`\tau`$-resonant with the weaker threshold of Lemma 4.2. $`𝒮'=𝒮\setminus𝒯_m^\tau(E)`$ is also closed and of degree $`\le m^C`$, since $`𝒯^\tau_m(E)\cap[0,1]^2`$ is a union of at most $`Cm`$ open strips bounded by lines. We claim that $`𝒮'`$ contains no segment of length $`\ge4\varsigma_m`$. If it does, then after an interchange of the coordinates, which leaves $`𝒮`$ and $`𝒯_m^\tau(E)`$ invariant (for $`\tau=1`$ replace $`\zeta`$ by $`E-\zeta`$; note $`\frac12\equiv-\frac12`$), the segment is of the form $`\{(x,sx+c):x\in X'\}`$, $`|s|\le1`$, $`|X'|>\varsigma_m`$. By Lemma 4.2 there are $`|j|,|k|\le3m`$ and $`n`$ with $`|j\omega-n|\le1`$ such that $`\epsilon_\tau(s,c+k\omega-s(j\omega-n),e)<e^{-m^{1/2}}`$. So $`|E|<\lambda e^{-m^{1/2}}`$, and there is $`(s_0,c_0,0)\in\mathrm{Sym}_\tau`$ with $`|s-s_0|<e^{-m^{1/2}}`$, $`\|c+k\omega-s(j\omega-n)-c_0\|<e^{-m^{1/2}}`$. Modulo $`1`$ we have
```math
(sx+c)-s_0x-c_0+(k-s_0j)\omega\equiv(s-s_0)(x+j\omega-n)+\big(c+k\omega-s(j\omega-n)-c_0\big),
```
so the whole segment lies in $`𝒯_m^\tau(E)`$, a contradiction. Now [BK, Theorem 5.1] (Section 0.4) applies, since $`4\varsigma_m<a(2N)^{-1-\delta}`$, and gives (a). $`\square`$

### 4.3 Resonances of one-dimensional operators

Let $`m\ge L_0`$, $`l_0=l_0(m)`$, $`w=w(m)`$ (Section 3), $`J`$ an interval, $`4w\le|J|\le200m`$, and $`x,\zeta`$ real. We say that $`J`$ is **neatly cut at scale $`m`$ for $`(x,\zeta)`$** if $`I_{l_0}(p)`$ is good for $`(x,\zeta)`$ for all $`p`$ with $`I_{l_0}(p)\subset J`$, $`\mathrm{dist}(p,\partial J)\le w`$. Then $`J`$ is clean at scale $`m`$ for $`(x,\zeta)`$. Lemma 3.1(a) provides neatly cut intervals. For $`\hat e\inℝ`$ we consider the following sets of $`x\in[0,1]`$.

* $`𝒢^1_m`$: there are $`\zeta\in[-C\lambda,C\lambda]`$, disjoint intervals $`J_1,J_2\subset I_{100m}`$ of length $`\le50m`$, neatly cut at scale $`m`$ for $`(x,\zeta)`$, and eigenvalues $`z_i`$ of $`h_{J_i}(x)`$ with $`|z_i-\zeta|\le e^{-m^{b_1}}`$, $`i=1,2`$.
* $`𝒢^2_m`$: there are $`\zeta\in[-C\lambda,C\lambda]`$ and an interval $`J\subset I_{100m}`$, neatly cut at scale $`m`$ for $`(x,\zeta)`$, such that $`h_J(x)`$ has two different eigenvalues in $`[\zeta-e^{-m^{b_1}},\zeta+e^{-m^{b_1}}]`$.
* $`𝒢^3_m(\hat e)`$: there are $`\zeta\in[-C\lambda,C\lambda]`$ and an interval $`J\subset I_{100m}`$, neatly cut at scale $`m`$ for $`(x,\zeta)`$, and an eigenvalue $`z`$ of $`h_J(x)`$ with $`|z-\zeta|\le e^{-m^{b_1}}`$ and $`|\partial_xz-\lambda\hat e|\le\lambda(1+|\hat e|)e^{-m^{b_1}}`$.

**Lemma 4.4.** *Let $`\omega`$ satisfy (0.1). For $`m\ge L_0`$ and $`\hat e\inℝ`$ each of the sets $`𝒢^1_m,𝒢_m^2,𝒢_m^3(\hat e)`$ is contained in a union of at most $`m^C`$ intervals of length $`\le\varsigma_m`$. Consequently, if $`A\subsetℤ`$ consists of $`D`$ consecutive integers and $`y\inℝ`$, the number of $`i\in A`$ with $`y+i\omega\in𝒢`$ (modulo $`1`$), where $`𝒢`$ is one of these sets, is at most $`m^C(D^{1/2}+D\varsigma_m)`$; it is at most $`m^C`$ if $`\varsigma_m<aD^{-1-\delta}`$.*

*Proof.* We enlarge the sets: in the definitions replace $`h_{J}(x)`$ and the matrices $`T^t_{I_{l_0}(p)}(x,\zeta)`$ by their $`100m`$-approximants $`\tilde h_J`$, $`\tilde T^t`$ (Section 1.6), "good" by $`\|\tilde T^t(x,\zeta)^{-1}\|_{HS}\le2l_0e^{l_0^b}`$ (by $`|\lambda P_{200m}(x+p\omega)-\zeta|\ge\frac34\lambda^{1-c'}`$, if $`l_0=0`$), and $`e^{-m^{b_1}}`$ by $`2e^{-m^{b_1}}`$. For $`𝒢^2`$ and $`𝒢^3`$ write the conditions with the characteristic polynomial $`\chi(x;z)=\det(z-\tilde h_J(x))`$: there are $`z_1<z_2`$ in the interval with $`\chi(x;z_1)=\chi(x;z_2)=0`$; there is $`z`$ with $`\chi(x;z)=0`$ and $`|\partial_x\chi+\lambda\hat e\,\partial_z\chi|\le2\lambda(1+|\hat e|)e^{-m^{b_1}}|\partial_z\chi|`$ (note that the eigenvalues of $`\tilde h_J(x)`$ are simple, because this is a Jacobi matrix, and $`\partial_xz=-\partial_x\chi/\partial_z\chi`$). So the enlarged sets are projections of semialgebraic sets of degree $`\le m^C`$ in a space of dimension $`\le4`$, and hence are unions of at most $`m^C`$ intervals. It remains to show that their measure is $`\le\varsigma_m`$.

Let $`x`$ be in one of the enlarged sets, with data $`\zeta`$, $`J`$ or $`J_1,J_2`$. The intervals are weakly good near the ends in the sense of 3.1. As in the proof of Lemma 4.2 let $`(x_0,\zeta_0)`$ be a grid point with $`|x-x_0|\le\varrho_m`$, $`|\zeta-\zeta_0|\le\frac18\rho_m^+`$; then the intervals are clean at scale $`m`$ for $`(x_0,\zeta_0)`$. If one of the sets had measure $`>\varsigma_m`$, then as in the proof of Lemma 4.2 there would be a set $`S`$, $`|S|\ge\sigma_m`$, of such $`x`$ belonging to the same $`x_0,\zeta_0`$, the same intervals and the same admissible numbers $`\rho_1,\rho_2`$ (in $`[\frac14\rho_m^+,\frac12\rho_m^+]`$) or $`\rho`$. The passage from approximants to the original operators changes eigenvalues and their derivatives by $`e^{-m}`$ at most: two eigenvalues $`z\ne z'`$ of a Jacobi matrix of size $`n`$ with off-diagonal entries $`1`$ and norm $`\le C\lambda`$ satisfy $`|z-z'|\ge(C\lambda)^{-3n}`$, because the eigenvectors with first component $`1`$ are polynomials in the eigenvalue and those belonging to $`z,z'`$ are orthogonal; here $`(C\lambda)^{-3n}\ge e^{-m^{3/2}}`$, whereas the approximants are $`2\lambda e^{-(100m)^2}`$-close; so the normalized eigenvectors are $`e^{-2m}`$-close, and $`\partial_xz=\langle\phi,h_J'(x)\phi\rangle`$ for the normalized eigenvector $`\phi`$.

For $`𝒢^1_m`$ this is an O-state with $`\tau=-1`$, $`(s,c,e)=(1,0,0)`$: (O1) and (O3) are clear since $`2\cdot3e^{-m^{b_1}}\le e^{-2m^\beta}`$, and (O2) holds because for $`j\in J_1`$, $`k\in J_2`$ we have $`0<|k-j|\le200m`$ and $`\epsilon_{jk}=\min(1,\|(k-j)\omega\|)\ge a(200m)^{-1-\delta}\ge e^{-m^{1/2}}`$.

For $`𝒢_m^2`$, $`𝒢^3_m`$ let $`\tau=-1`$, $`(s_0,c_0)=(1,0)`$, $`\epsilon=0`$, $`s'=0`$, $`c'=(1+|\hat e|)^{-1}`$, $`e'=-\hat ec'`$ ($`\hat e=0`$ for $`𝒢^2_m`$); then $`\frac12\le\max(|c'|,|e'|)\le1`$. By (3.3), for real $`x\in S`$,
```math
ℛ_0[p_J](x)=\prod_a\big(-c'\partial_xE_a(x)-\lambda e'\big)\prod_{a\ne a'}(E_a(x)-E_{a'}(x)).
```
All factors are bounded by $`C\lambda`$, their number is $`\le2\nu_m^2`$, and one of them is $`\le C\lambda e^{-m^{b_1}}`$. Hence $`|ℛ_0[p_J](x)|\le(C\lambda)^{2\nu_m^2}e^{-m^{b_1}}\le e^{-m^\beta}`$, because $`\nu_m^2\log\lambda\le Cm^{1/2}`$. So we have a D-state at scale $`m`$. Both contradict Proposition 3.6.

The statement on the number of $`i`$ follows from Lemma 1.8. $`\square`$

## 5. Large deviation estimates for boxes with interaction

From now on $`\omega\in\Omega_\varphi`$, i.e. (0.1) and (0.2) hold. $`f`$ is arbitrary with $`f(k)=0`$ for $`|k|>R`$, $`|f|\le m\lambda`$; all estimates are uniform in $`f`$ and in $`E`$, $`|E|\le C\lambda`$. For $`N\ge L_0`$, $`\kappa\inℤ`$, $`y\inℝ`$ let $`F^\kappa=f(n_1-n_2+\kappa)`$ and
```math
𝒜^\kappa_N(y;E)=h_{I_N}(y)\otimes1+1\otimes h_{I_N}(y+\varphi-\kappa\omega)+F^\kappa-E-i\lambda W_N\quad\text{on }\ell^2(Q_N).
```
If $`\theta_2=\theta_1+\varphi`$, then $`H_{\omega,\theta}-E-i\lambda W`$ on $`Q_N(p)`$ (with the layer function $`W`$ centred at $`p`$) is unitarily equivalent to $`𝒜_N^\kappa(y;E)`$ with $`y=\theta_1+p_1\omega`$, $`\kappa=p_1-p_2`$. In the same way the boxes $`Q_{m}(p)\subset Q_N`$ inside $`𝒜_N^\kappa(y;E)`$ correspond to $`(y+p_1\omega,\kappa+p_1-p_2)`$. If $`|\kappa|>2N+R`$, then $`F^\kappa=0`$ on $`Q_N`$, and we speak of a box without interaction.

**Definition.** Let $`\gamma_N:=\frac32(1+N^{-1/10^4})\gamma`$. We call $`(N,\kappa)`$ **norm-good for $`(y,E)`$** if $`\|𝒜_N^\kappa(y;E)^{-1}\|\le e^{3N^b}`$, and **good for $`(y,E)`$** if moreover $`|𝒜_N^\kappa(y;E)^{-1}(0,q)|\le e^{-\gamma_N|q|}`$ for $`\frac N3\le|q|\le\frac N2+2`$. The box $`Q_m(p)\subset Q_N`$ is called good if $`(m,\kappa+p_1-p_2)`$ is good for $`(y+p_1\omega,E)`$.

*Good boxes give local inverses.* Let $`W_N(p)=0`$ and $`m\le N/10`$. Then $`Q_m(p)\subset Q_N`$, $`W_m(\cdot-p)=0`$ on $`D_p=Q_{\lfloor m/2\rfloor}(p)`$, and if $`Q_m(p)`$ is good, then the corresponding $`𝒜_p`$ is an $`e^{3m^b}`$-good local inverse of $`𝒜^\kappa_N(y;E)+i\lambda W_N`$ in the sense of Section 1.1: in (1.1) there are at most $`Cm`$ non-zero terms, each bounded by $`e^{-\frac32\gamma(\frac m2-2)}\|u\|_\infty`$.

**Proposition 5.1.** *There are $`c_3,c_4\in(0,\frac1{100})`$ (depending on $`v,R,m,\eta,\varepsilon`$) such that for $`\lambda`$ large, all $`N\ge L_0`$, $`\kappa\inℤ`$ with $`|\kappa|\le e^{N^{c_4}}`$ and $`|E|\le C\lambda`$:*
(a) *$`|\{y\in[0,1]:(N,\kappa)\text{ is not norm-good for }(y,E)\}|\le e^{-N^{c_3}}`$;*
(b) *$`|\{y\in[0,1]:(N,\kappa)\text{ is not good for }(y,E)\}|\le e^{-N^{c_4}}`$. This set is contained in a semialgebraic set of degree $`\le N^C`$ and measure $`\le e^{-N^{c_4}}`$; if $`|\kappa|\le2N+R`$, the statement on the degree holds also in the variables $`(y,\omega,E)`$.*

*Conventions for the proof.* The set of $`y`$ for which the $`N`$-approximants violate one of the inequalities with the slightly stronger constants $`\frac12e^{3N^b}`$ (Hilbert–Schmidt norm) or $`\frac12e^{-\gamma_N|q|}`$ is semialgebraic of degree $`\le N^C`$ by Cramer's rule, and it contains the bad set. (A singular matrix would count as a violation, but for real $`y,\omega,E`$ there is none: $`𝒜u=0`$ gives $`\langle u,W_Nu\rangle=0`$, so $`u=0`$ near the boundary of $`Q_N`$, and then the equations $`(𝒜u)(n)=0`$ give $`u=0`$, one column after the other.) All proofs below give the measure estimates also for this larger set, since they give better constants ($`e^{N^b}`$ instead of $`e^{3N^b}`$, and a larger rate). We do not repeat this. By (0.1) the statement on the degree implies, as in Proposition 2.2(b): *for all $`y`$ and all $`\kappa`$ with $`|\kappa|\le e^{N^{c_4}}`$, the number of $`j\inℤ`$, $`|j|\le e^{N^{c_4}/4}`$, such that $`(N,\kappa)`$ is not good for $`(y+j\omega,E)`$ is at most $`N^C`$.*

### 5.1 Boxes without interaction, initial scales

*Boxes without interaction.* If $`|\kappa|>2N+R`$, then $`𝒜_N^\kappa(y;E)=𝒜_N^0(y,y+\varphi-\kappa\omega;E)`$. If $`N`$ is non-resonant for $`(y,y+\varphi-\kappa\omega;E)`$, then $`(N,\kappa)`$ is good by Lemma 4.1 ($`\frac95>\frac32(1+N^{-1/10^4})`$ for $`\lambda`$ large). If $`v`$ is of type II, then $`\|\varphi-\kappa\omega-\frac12+q\omega\|\ge a/(1+(|\kappa|+6N)^2)\ge e^{-N^{1/2}}`$ for $`|q|\le6N`$ by (0.2). So Proposition 4.3(b) gives (a) and (b) with the bound $`\varsigma_N`$, if $`c_3,c_4<c_2/2`$.

*Initial scales.* Let $`N_1:=(\log\lambda)^{C_1}`$, where $`C_1`$ is a large constant fixed in 5.3, and let $`c_3\le1/(2C_1)`$. Let $`L_0\le N\le N_1`$, $`|\kappa|\le2N+R`$. For $`n\in Q_N`$ the diagonal entry of $`𝒜^\kappa_N(y;E)+i\lambda W_N`$ is $`\lambda[v(y_1)+v(y_1+c)-e]`$ with $`y_1=y+n_1\omega`$, $`c=\varphi+(n_2-n_1-\kappa)\omega`$, $`\lambda e=E-F^\kappa(n)`$. If $`v`$ is of type II, $`\epsilon_1(1,c,e)\ge\min(1,\|c-\frac12\|)\ge cN^{-2}`$ by (0.2); otherwise $`\epsilon_1(1,c,e)=1`$. By Lemma 1.6(d) all these entries have modulus $`\ge\lambda^{4/5}`$ for all $`y\in[0,1]`$ outside a set of measure $`\le CN^2(N^2\lambda^{-1/5})^{c_v}\le\lambda^{-c_v/6}\le e^{-N^{c_3}}`$. For the other $`y`$ the Neumann series shows $`\|𝒜_N^\kappa(y;E)^{-1}\|\le1`$, $`|𝒜_N^\kappa(y;E)^{-1}(0,q)|\le(8\lambda^{-4/5})^{|q|}`$. So (a) and (b) hold for $`N\le N_1`$, if $`c_4\le c_3`$.

### 5.2 Decay

**Lemma 5.2 (multi-scale decay).** *There is an absolute $`\tau_4\in(0,1/100)`$, which can be taken arbitrarily small, such that the following holds. Let $`C_1\ge4/\tau_4`$ and $`N\ge N_1`$ (so that $`M_0\ge L_0`$ in the following), and let $`M_J=N`$, $`M_{j-1}=[M_j^{45/46}]`$ for $`j=J,J-1,\dots,1`$, where $`J`$ is chosen such that $`M_0\in[N^{\tau_4},N^{2\tau_4}]`$. Let $`(\kappa,y,E)`$ be such that* (i) *all boxes $`Q_{M_j}(p)\subset Q_N`$, $`1\le j\le J`$, are norm-good;* (ii) *at most $`N^{0.81}`$ of the boxes $`Q_{M_0}(p)\subset Q_N`$ are not good. Then $`(N,\kappa)`$ is good for $`(y,E)`$.*

*Proof.* Let $`B_0`$ be the set of all $`p`$ for which $`Q_{M_0}(p)\subset Q_N`$ is not good. For $`j\ge1`$ let $`B_j`$ be the set of all $`p`$ with $`Q_{M_j}(p)\subset Q_N`$ such that $`Q_{M_j}(p)`$ contains more than $`M_j^{1/50}`$ points of $`B_{j-1}`$ with pairwise distances $`\ge3M_{j-1}`$. Let $`s_j`$ be the maximal number of points of $`B_j`$ with pairwise distances $`\ge3M_j`$. If $`p^{(1)},\dots,p^{(s_j)}`$ are such points, the boxes $`Q_{M_j}(p^{(i)})`$ have mutual distances $`\ge M_j\ge3M_{j-1}`$; so $`s_{j-1}\ge M_j^{1/50}s_j`$. Hence $`s_J\le N^{0.81}\prod_{j=1}^JM_j^{-1/50}`$. Since $`\sum_{j=1}^J\log M_j\ge(1-3\tau_4)\,46\log N - CJ`$ (geometric series with ratio $`\frac{45}{46}`$), and $`\frac{46}{50}(1-3\tau_4)>0.85`$, we have $`s_J<1`$, $`B_J=\emptyset`$, in particular $`0\notin B_J`$.

Let $`g_0=\gamma_{M_0}`$, $`g_j=g_{j-1}(1-M_j^{-1/1000})`$. We show by induction on $`j`$: *if $`Q_{M_j}(p)\subset Q_N`$, $`p\notin B_j`$, then the corresponding inverse satisfies $`|𝒜^{-1}(0,q)|\le e^{-g_j|q|}`$ for $`\frac13M_j\le|q|\le\frac12M_j+2`$.* (Here the centre $`p`$ is translated to $`0`$.) For $`j=0`$ this is the definition. Let $`j\ge1`$, $`M=M_j`$, $`l=M_{j-1}`$, $`u=𝒜^{-1}\delta_0`$ on $`Q_M`$, $`\varpi(r)=\max_{|n|=r}|u(n)|`$, $`\rho(r)=\max_{r'\ge r}\varpi(r')\le e^{3M^b}`$. The points of $`B_{j-1}`$ in the box are contained in at most $`k\le M^{1/50}`$ boxes of size $`3l`$. So the set $`𝔯`$ of their distances to the centre is covered by $`k`$ intervals of length $`\le6l+1`$. If $`l+1\le r\le\frac35M`$, $`r\notin𝔯`$ and $`|p'|=r`$, the inverse $`𝒜_{p'}`$ of the box $`Q_l(p')`$ satisfies the induction hypothesis, and $`u(p')=\sum_q𝒜_{p'}^{-1}(p',q)([\Delta,1_{D}]u)(q)`$, $`D=Q_{\lfloor l/2\rfloor}(p')\not\ni0`$, gives
```math
\varpi(r)\le e^{-g'(\frac l2+1)}\max_{|i|\le\frac l2+1}\varpi(r+i),\qquad g'=g_{j-1}\Big(1-\frac{C\log l}{l}\Big).
```
Now we argue as in the proof of Lemma 2.3. For an interval $`[r_1,r_2]`$ without points of $`𝔯`$, $`l+1\le r_1`$, $`r_2\le\frac35M`$, iteration gives $`\varpi(r)\le e^{-g'(r-r_1)}\rho(r_1-l)+e^{-g'(r_2-r)}\rho(r_2)`$, and with $`u_*=1_{\{|n|\ge r_*\}}u`$, $`𝒜u_*=[\Delta,1_{\{|n|\ge r_*\}}]u`$, we get $`\rho(r_*)\le CMe^{3M^b}\max(\varpi(r_*-1),\varpi(r_*))`$, and as in (2.2) $`\rho(r_2)\le\exp\{-g'(r_2-r_1)+CM^b\}\rho(r_1-l)`$. For $`\frac13M\le r\le\frac12M+2`$ at most $`k+1`$ intervals remain if the $`k`$ covering intervals are taken out of $`[l+1,r]`$, so
```math
\rho(r)\le\exp\{-g'(r-C(k+1)l)+C(k+1)M^b\}\le e^{-g_jr},
```
because $`(k+1)l\le2M^{\frac1{50}+\frac{45}{46}}\le2M^{0.9983}`$ and $`(k+1)M^b\le2M^{0.97}`$. This proves the claim. For $`j=J`$ we get the rate $`g_J\ge\gamma_{M_0}(1-2M_0^{-1/1000})\ge\gamma_N`$ since $`M_0\le N^{2\tau_4}`$. $`\square`$

**Lemma 5.3.** *Let $`N\ge N_1`$. If Proposition 5.1(a) holds for all scales in $`[N^{\tau_4},N]`$ and (b) for the scale $`M_0`$ of Lemma 5.2, then (b) holds for $`N`$, provided that $`\tau_4`$ is small enough (depending on absolute constants only), $`c_4\le\tau_4c_3/4`$ and $`C_1\ge4/\tau_4`$.*

*Proof.* Let $`|\kappa|\le2N+R`$. Condition (i) of Lemma 5.2 fails for a set of $`y`$ of measure at most $`\sum_jCN^2e^{-M_j^{c_3}}\le e^{-N^{\tau_4c_3/2}}`$ (Proposition 5.1(a), including boxes without interaction; the numbers $`\kappa+p_1-p_2`$ are bounded by $`5N`$). We consider (ii), $`M_0=:l`$. The boxes $`Q_l(p)`$ with $`|\kappa+p_1-p_2|\le2l+R`$ which are not good: there are at most $`4l+2R+1`$ values of $`p_1-p_2`$, and for each of them at most $`l^C`$ values of $`p_1`$. For the other $`p`$ the box $`Q_l(p)`$ is without interaction, and it is good if $`l`$ is non-resonant for $`(y+p_1\omega,y+\varphi-\kappa\omega+p_2\omega;E)`$. By Proposition 4.3(a) ($`\tau=1`$) the number of $`p\in Q_N`$ for which this is not the case is at most $`l^CN^{4/5}`$, if none of these points is in $`𝒯_l^1(E)`$. The tubes of type II, $`\|\varphi-\kappa\omega+(p_2-p_1+p')\omega-\frac12\|<4e^{-l^{1/2}}`$, $`|p'|\le6l`$, are excluded by (0.2). The points are in a tube of type I only if
```math
|E|\le\lambda e^{-l^{1/2}}\quad\text{and}\quad\|2y+\varphi-\kappa\omega-c_I+k\omega\|<4e^{-l^{1/2}}\ \text{ for some }|k|\le3N.\qquad(5.1)
```
This holds for a set of $`y`$ of measure $`\le CNe^{-l^{1/2}}`$. As $`l\le N^{2\tau_4}`$, $`l^C+l^CN^{4/5}\le N^{0.81}`$ if $`\tau_4`$ is small. So the measure of the exceptional $`y`$ is at most $`e^{-N^{\tau_4c_3/2}}+CNe^{-N^{\tau_4/2}}\le e^{-N^{c_4}}`$. $`\square`$

### 5.3 The norm estimate: generic phases

We prove Proposition 5.1(a) for $`N>N_1`$, $`|\kappa|\le2N+R`$, assuming (a) and (b) for all smaller scales. Together with Lemma 5.3 this completes the proof of Proposition 5.1 by induction. Let $`N_2:=\lambda^{c_*/10}`$. There are two regimes:

* **Regime A** (level $`0`$): $`N_1<N\le N_2`$. Only single sites are used as subscale.
* **Regime B**: $`N>N_2`$. We use the scales $`m_1=[N^{\tau_1}]`$, $`m_g=[N^{\tau_0}]`$, and in Section 6 also $`m_x=[(\log N)^{C_9}]`$, $`l_*=[m_x^{1/(10^4C_0)}]`$.

*Order of the choice of constants.* $`\tau_1,\tau_4`$ are small and $`C_1`$ is large depending on the absolute constants $`C`$ in the counting bounds $`m^CN^{4/5}`$, $`(\log\lambda)^CN^{4/5}`$, and $`\tau_1\le\frac1{300}`$, $`C_1\ge400`$, $`C_1\ge4/\tau_4`$; then $`c_3=\min(1/(2C_1),c_2/4,10^{-3})`$, $`c_4=\tau_4c_3/4`$, $`\tau_0=\tau_1c_2c_4/10`$; then, with $`c_9=\frac1{10}\min(c_2,c_v)`$ and $`C_7=4/c_9`$ (Section 6.1), $`C_9\ge10^5C_0+4/c_9`$ is chosen large depending on $`C_0,c_2,c_4`$ (see the beginning of 6.4), and $`C_{10}\ge3C_9`$ large depending on $`C_9,c_9`$ (see 6.6); finally $`\lambda_0`$ is so large that in Regime B all scales are $`\ge L_0=[(\log\lambda)^3]`$; for $`l_*`$ this is possible because $`\log N\ge\frac{c_*}{10}\log\lambda`$, so $`l_*\ge\frac12(\frac{c_*}{10}\log\lambda)^{10}`$.

**Lemma 5.4 (counting at level 0).** *Let $`N_1\le N\le N_2`$ and $`\frac1{12}c'\le c^\natural\le c'`$.*
(i) *For $`y\inℝ`$, $`|d|\le3N`$ and $`|e|\le C`$, the number of $`j`$, $`|j|\le3N`$, with $`|v(y+j\omega)+v(y+j\omega+\varphi+d\omega)-e|\le\lambda^{-c^\natural}`$ is at most $`C`$.*
(ii) *Let $`\tau=1`$, or $`\tau=-1`$ and $`e=0`$. Let $`x_1,x_2\inℝ`$. The number of $`p\inℤ^2`$, $`|p|\le10N`$, with $`|v(x_1+p_1\omega)+\tau v(x_2+p_2\omega)-e|\le\lambda^{-c^\natural}`$, for which there is no $`(s_0,c_0,0)\in\mathrm{Sym}_\tau`$ such that*
```math
|e|<\lambda^{-c^\natural/2}\quad\text{and}\quad\|x_2+p_2\omega-s_0(x_1+p_1\omega)-c_0\|<4\lambda^{-c^\natural/2},
```
*is at most $`N^{0.81}`$.*

*Proof.* (i) Let $`F(x)=v(x)+v(x+c)-e`$, $`c=\varphi+d\omega`$. By (0.2), $`\epsilon_1(1,c,e)\ge cN^{-2}`$, so $`|\{x\in[0,1]:|F|\le\lambda^{-c^\natural}\}|\le C(N^2\lambda^{-c^\natural})^{c_v}\le\lambda^{-c^\natural c_v/2}`$ by Lemma 1.6(d) (note $`N^2\le\lambda^{c'c_v/500}`$). This set has at most $`C`$ components: their end points are zeros of $`F\mp\lambda^{-c^\natural}`$, i.e. of functions of the same family with $`e`$ replaced by $`e\pm\lambda^{-c^\natural}`$; by the proof of Lemma 1.6(d) these functions, divided by $`\epsilon_1`$, belong to a compact family of non-zero analytic functions, and the number of zeros in $`[0,1]`$ is bounded on such a family. Since $`\lambda^{-c^\natural c_v/2}<a(6N)^{-1-\delta}`$, each component contains at most one of the points $`y+j\omega`$ (mod $`1`$).

(ii) Let $`P`$ be a polynomial of degree $`\le C(\log\lambda)^3`$ with $`|v-P|\le\lambda^{-1}`$ on $`[-1,2]`$, and $`𝒮_0=\{x\in[0,1]^2:|P(x_1)+\tau P(x_2)-e|\le2\lambda^{-c^\natural}\}`$; if $`|e|<\lambda^{-c^\natural/2}`$ we remove from $`𝒮_0`$ the open strips $`\|x_2-s_0x_1-c_0\|<4\lambda^{-c^\natural/2}`$, $`(s_0,c_0,0)\in\mathrm{Sym}_\tau`$. The degree is $`\le(\log\lambda)^C`$. Let this set contain a segment of length $`\ell`$, w.l.o.g. (interchange of coordinates) of the form $`\{(x,sx+c):x\in X'\}`$, $`|s|\le1`$, $`|X'|\ge\ell/2`$. If $`\epsilon_\tau(s,c,e)\ge\lambda^{-c^\natural/2}`$, Lemma 1.6(d) shows $`\ell\le C\lambda^{-c^\natural c_v/2}`$. If $`\epsilon_\tau(s,c,e)<\lambda^{-c^\natural/2}`$, then $`|e|<\lambda^{-c^\natural/2}`$ and the segment lies in one of the removed strips. So $`\ell\le C\lambda^{-c^\natural c_v/2}<a(20N)^{-1-\delta}`$, because $`N\le\lambda^{c_*/10}=\lambda^{c'c_v/1000}`$, and [BK, Theorem 5.1] gives the bound $`(\log\lambda)^CN^{4/5}\le N^{0.81}`$ for $`N\ge N_1`$. $`\square`$

**Generic phases.** Put $`\delta_N:=\lambda^{-c'/2}`$ in Regime A and $`\delta_N:=e^{-m_g^{1/2}}`$ in Regime B. We call $`y_0\in[0,1]`$ *generic* (for given $`N,\kappa,E`$) if $`v`$ is not of type I, or $`|E|>\lambda\delta_N`$, or $`\|2y_0+\varphi-\kappa\omega-c_I+k\omega\|\ge4\delta_N`$ for all integers $`|k|\le3N`$.

**Lemma 5.5.** *Let $`N>N_1`$, $`|\kappa|\le2N+R`$. There is $`\varrho>0`$ such that for all generic* $`y_0`$
```math
|\{y\in[y_0-\varrho,y_0+\varrho]:\|𝒜_N^\kappa(y;E)^{-1}\|\ge e^{N^b}\}|\le\varrho\,e^{-N^{1/10}} .
```

*Proof.* We apply Lemma 1.4 to $`𝒜=𝒜_N^\kappa(\cdot;E)`$ and the set $`𝔅`$ of bad sites $`p`$ with $`W_N(p)=0`$ for the phase $`y_0`$.

*Regime A.* $`\varrho=\lambda^{-2c'}`$, $`𝔅`$ is the set of $`p\in Q_N`$ for which the diagonal entry of $`𝒜_N^\kappa(y_0;E)+i\lambda W_N`$ has modulus $`<\lambda^{1-c'}`$. By Lemma 5.4 with $`c^\natural=c'`$ (part (i) for the at most $`2R+1`$ values of $`p_1-p_2`$ with $`F^\kappa(p)\ne0`$, and part (ii) with $`\tau=1`$, $`x_1=y_0`$, $`x_2=y_0+\varphi-\kappa\omega`$ for the other $`p`$) we have $`|𝔅|\le2N^{0.81}`$. Here the strips in (ii) do not matter: those of type II are excluded by (0.2), those of type I because $`y_0`$ is generic. For $`|y-y_0|\le8\varrho`$ the diagonal entries of $`𝒜-i\lambda1_{𝔅}`$ have modulus $`\ge\frac12\lambda^{1-c'}`$; so $`M_0=1`$ is possible. The set of $`y\in[0,1]`$ for which some diagonal entry of $`𝒜+i\lambda W_N`$ has modulus $`\le\lambda^{1-c''}`$ has measure $`\le CN^2(N^2\lambda^{-c''})^{c_v}\le\lambda^{-c''c_v/2}=\lambda^{-8c'}<\varrho`$ (as in 5.1). So there is $`y_1\in[y_0-\varrho,y_0+\varrho]`$ with $`\|𝒜(y_1)^{-1}\|\le M_1:=1`$. Now $`U\le3N^{0.81}\log(8\lambda)\le N^{0.82}`$, and with $`s=\frac12N^b`$ the measure is $`\le80\varrho e^{-N^{0.13}/8}`$.

*Regime B.* $`\varrho=e^{-m_g^{0.97}}`$, $`𝔅`$ is the set of $`p`$, $`W_N(p)=0`$, for which $`Q_{m_g}(p)`$ is not good for $`y_0`$. As in the proof of Lemma 5.3 (with $`l=m_g`$) $`|𝔅|\le m_g^C+m_g^CN^{4/5}\le N^{0.81}`$; (5.1) does not hold since $`y_0`$ is generic. By Lemma 1.1, applied to $`G=𝒜(y_0)+i\lambda W_N`$, $`S=W_N+1_{𝔅}`$ with the local inverses given by the good boxes $`Q_{m_g}(p)`$, $`\|(𝒜(y_0)-i\lambda1_{𝔅})^{-1}\|\le e^{7m_g^b}`$. For $`|y-y_0|\le8\varrho`$ the matrix changes by $`\le C\lambda\varrho\ll e^{-7m_g^b}`$, since $`0.97>b`$. So $`M_0=2e^{7m_g^b}`$. By Proposition 5.1(b) for the scale $`m_1`$ the set of $`y\in[0,1]`$ for which $`Q_{m_1}(p)`$ is not good for some $`p`$ with $`W_N(p)=0`$ has measure $`\le CN^2e^{-m_1^{c_4}}<\varrho`$, because $`\tau_1c_4>\tau_0`$. So there is $`y_1\in[y_0-\varrho,y_0+\varrho]`$ for which all these boxes are good, and Lemma 1.1 with $`S=W_N`$ gives $`\|𝒜(y_1)^{-1}\|\le M_1:=e^{7m_1^b}`$. Hence $`U\le2N^{0.81}\cdot10m_1^b\le N^{0.82}`$, if $`\tau_1\le1/200`$, and the assertion follows as before. $`\square`$

**Reduction of (a) to the crossing estimate.** For $`N>N_1`$ all $`y\in[0,1]`$ which are not generic lie in the union of the intervals $`|y-y_k|\le2\delta_N`$, where $`y_k`$ runs through the at most $`7(6N+1)`$ solutions of
```math
2y_k+\varphi-\kappa\omega+k\omega\equiv c_I\pmod 1,\qquad|k|\le3N,\quad y_k\in[-1,2].\qquad(5.2)
```
We shall prove in Section 6:

**Proposition 5.6 (crossing estimate).** *Let $`v`$ be of type I, $`N>N_1`$, $`|\kappa|\le2N+R`$, $`|E|\le\lambda\delta_N`$, and let (a), (b) of Proposition 5.1 hold for all scales less than $`N`$. Then for all $`y_k`$ in (5.2)*
```math
|\{\xi\in[-2\delta_N,2\delta_N]:\|𝒜_N^\kappa(y_k+\xi;E)^{-1}\|\ge e^{N^b}\}|\le e^{-N^{1/200}} .
```

Covering the generic phases by intervals of length $`\varrho`$ we get from Lemma 5.5 and Proposition 5.6 that $`\|𝒜_N^\kappa(y;E)^{-1}\|\ge e^{N^b}`$ holds on a set of measure $`\le2e^{-N^{1/10}}+CNe^{-N^{1/200}}\le e^{-N^{c_3}}`$. This is (a). So Proposition 5.1 is proved as soon as Proposition 5.6 is.

---

Next part: [`INDEPENDENT-PROOF-4.md`](INDEPENDENT-PROOF-4.md) (Section 6).
