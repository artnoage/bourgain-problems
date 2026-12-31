*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It decides no case of the question of P035, and it does not decide the cotype of the Lipschitz-free space of the plane. Three other AI agents, who had no part in writing the text, divided it and audited it in a hostile way: Sections 1 to 7 (`AUDIT-PLANE-UNIFORM-MODULI-1.md`), Sections 0, 8 to 12 and 20 to 22 (`AUDIT-PLANE-UNIFORM-MODULI-2.md`), and Sections 13 to 19 (`AUDIT-PLANE-UNIFORM-MODULI-3.md`). The verdicts are "valid with minor fixes" (Sections 1 to 7), "valid with minor fixes" (Sections 0, 8 to 12 and 20 to 22, given Sections 1 to 7) and "valid with minor fixes" (Sections 13 to 19, given Sections 1 to 12). No gap was found. The corrections are made in this version: in Sections 1 to 7 nine corrections of wording (among them: in Lemma 8 the exponent does not depend on $`K_0`$, and the range of the times is stated; the rate in (C4) is smooth; a sentence was missing in Remark 3.6, which is not used); Lemma 13 now says about the derivatives what its proof gives and what is used later; a half-sentence was added in 13.1 and one was changed in Step 2 of Section 10; a comparison with an unpublished text (Sections 0 and 22) and the passage on earlier checks (Section 22) were deleted. After the audit the author added one explanation, which the reports do not cover: in the proof of Lemma 20 (Section 15), how the energy inequalities are integrated. The reports contain second derivations of Proposition 4, of the proof of Proposition 14 (Steps 3 to 5) and of Proposition 21. References to unpublished texts were replaced or removed, and for display on GitHub the formulas have another typographic form than in the audited version. The text is divided into three files. There is no independent proof of the whole. The text is not refereed, and no human has checked it. sha256 of the audited version: 72413a97423ea090d35ed50c4fe591c9ec5cdffbe7b2994a4ed10224e08f5cf6.*

# Flows along long curves in the plane with arbitrary slices: a Gaussian inequality in the Lipschitz-free space of the torus and of the strip

(Problem P035, Bourgain's question on the Dunford–Pettis property of the bidual of $`C^{(1)}(𝕋^d)`$. This text is called [V] in `NOTE-LAW-IN-A-BOX.md` and `NOTE-PLANE-UNIFORM-MODULI.md`. There the law for labels (Lemma 15, Proposition 23 and Section 18) is used to show that for $`d=2`$ this property does not fail with uniform moduli.)

**Contents.** This text is divided into three files, because GitHub shows only a limited number of formulas in one file.

| Section | File |
|---|---|
| 0. Result and context | this file |
| **Part 1. Geometry of the fast diffusion and the path estimate** | |
| 1. The fast diffusion | this file |
| 2. Geometry | this file |
| 3. The path estimate | this file |
| 4. The equation for $`Du`$, and norms on unit cells | this file |
| **Part 2. Local estimates; windows against the clock** | |
| 5. Kernels for bounded times | [`NOTE-FLOWS-ARBITRARY-SLICES-2.md`](NOTE-FLOWS-ARBITRARY-SLICES-2.md) |
| 6. Local estimates on unit cells | [`NOTE-FLOWS-ARBITRARY-SLICES-2.md`](NOTE-FLOWS-ARBITRARY-SLICES-2.md) |
| 7. Windows against the clock | [`NOTE-FLOWS-ARBITRARY-SLICES-2.md`](NOTE-FLOWS-ARBITRARY-SLICES-2.md) |
| **Part 3. The law** | |
| 8. The registers | [`NOTE-FLOWS-ARBITRARY-SLICES-2.md`](NOTE-FLOWS-ARBITRARY-SLICES-2.md) |
| 9. The law | [`NOTE-FLOWS-ARBITRARY-SLICES-2.md`](NOTE-FLOWS-ARBITRARY-SLICES-2.md) |
| 10. Rarity | [`NOTE-FLOWS-ARBITRARY-SLICES-2.md`](NOTE-FLOWS-ARBITRARY-SLICES-2.md) |
| **Part 4. Vertical functionals: proof of Theorem V** | |
| 11. The slope in the direction $`t`$ | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |
| 12. Proof of Theorem V | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |
| **Part 5. Moving strands: proof of Theorem M and of the Corollary** | |
| 13. Data, and what is used from Part 3 | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |
| 14. Moving slices | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |
| 15. The field $`\bar Q`$ along the flow | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |
| 16. The law along the flow: an exact identity | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |
| 17. Averages | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |
| 18. Proof of Theorem M | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |
| 19. Proof of the Corollary | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |
| **Part 6. Remarks and credits** | |
| 20. Remarks (not needed for the proofs) | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |
| 21. What this does and does not settle | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |
| 22. Credits | [`NOTE-FLOWS-ARBITRARY-SLICES-3.md`](NOTE-FLOWS-ARBITRARY-SLICES-3.md) |

## 0. Result and context

For a metric space $`𝕄`$ with a base point let $`\mathrm{Lip}_0(𝕄)`$ be the space of the real Lipschitz functions on $`𝕄`$ that vanish at the base point, normed by the Lipschitz constant $`\mathrm{Lip}(f)`$, and let $`ℱ(𝕄)`$ be the Lipschitz-free space over $`𝕄`$. So $`ℱ(𝕄)^*=\mathrm{Lip}_0(𝕄)`$. Let $`𝕋=ℝ/ℤ`$ and $`𝒮=[0,1]\timesℝ`$. On $`𝕋^2`$ and on $`𝒮`$ we use the metric $`|t-t'|+|y-y'|`$ (on $`𝕋^2`$: with the distances on the circle); the points are written $`(t,y)`$. For this metric $`\mathrm{Lip}(f)=\max(\mathrm{Lip}_tf,\mathrm{Lip}_yf)`$, where $`\mathrm{Lip}_tf`$ and $`\mathrm{Lip}_yf`$ are the Lipschitz constants with respect to $`t`$ and with respect to $`y`$, if the other variable is fixed. We write $`|\cdot|`$ and $`\langle\cdot,\cdot\rangle`$ for the norm and the scalar product of $`\ell_2^{\,\nu}=ℝ^\nu`$, and $`\xi=(\xi_1,\dots,\xi_\nu)`$ is a standard Gaussian vector.

**Vertical functionals.** Let $`\lambda`$ be a finite positive Borel measure on $`𝕋`$, $`\phi:𝕋^2\to\ell_2^{\,\nu}`$ a Borel function with $`|\phi|\le1`$, and
```math
\langle f,y_i\rangle=\int\!\!\int\partial_tf(t,y)\,\phi_i(t,y)\,dt\,d\lambda(y),\qquad f\in\mathrm{Lip}_0(𝕋^2),\ i=1,\dots,\nu.\qquad(0.1)
```
(For every $`y`$ the function $`f(\cdot,y)`$ is Lipschitz, so $`\partial_tf(t,y)`$ exists for almost all $`t`$. If $`\phi`$ is smooth in $`t`$ with a bounded derivative $`\partial_t\phi`$, one can integrate by parts; so on bounded sets of $`\mathrm{Lip}_0(𝕋^2)`$ the functional $`f\mapsto\langle f,y_i\rangle`$ is continuous for uniform convergence, which is weak\* convergence there. Hence it is weak\* continuous by the Krein–Šmulian theorem, that is, $`y_i\inℱ(𝕋^2)`$. Every $`\phi`$ is a limit in $`L_1(dt\times\lambda)`$ of such functions, and $`ℱ(𝕋^2)`$ is closed in its bidual. So $`y_i\inℱ(𝕋^2)`$ for every $`\phi`$.)

**Theorem V.** There are absolute constants $`C,c>0`$ such that for every finite positive Borel measure $`\lambda\ne0`$ on $`𝕋`$, all $`\nu\inℕ`$, all $`\phi`$ as above and all $`A\ge1`$
```math
\begin{aligned}
\Pi&:=\sup\Bigl\{\sum_i\langle f_i,y_i\rangle:\ f=(f_i):𝕋^2\to\ell_2^{\,\nu}\ \text{1-Lipschitz}\Bigr\}\\
&\le C A\;𝔼\Bigl\|\sum_i\xi_iy_i\Bigr\|_{ℱ(𝕋^2)}+C e^{-cA^2}\lambda(𝕋).
\end{aligned}\qquad(0.2)
```
In particular: if $`\Pi\ge\delta\lambda(𝕋)`$ with $`\delta>0`$, then $`\Pi\le K(\delta)\,𝔼\|\sum_i\xi_iy_i\|`$, where $`K(\delta)`$ depends only on $`\delta`$.

(The functionals (0.1) vanish on the constants, so it does not matter whether $`f`$ vanishes at the base point. The value of $`\Pi`$ is always at most $`\lambda(𝕋)`$.)

**Flows.** A *flow without births* consists of a finite measure space $`(𝒲,\mu)`$, $`\mu(𝒲)>0`$, and a measurable function $`Y:[0,1]\times𝒲\toℝ`$ such that every *strand* $`Y_w=Y(\cdot,w)`$ is 1-Lipschitz. The strands may cross, and the *slices*, that is the images of $`\mu`$ under $`w\mapsto Y_w(t)`$, are arbitrary finite measures on $`ℝ`$ which may change with $`t`$.

Functions $`f_1,\dots,f_{𝖭}`$ in the unit ball of $`\mathrm{Lip}_0(𝒮)`$ have the *first modulus* $`M_F:ℕ\toℕ`$, if $`\#\{i:|𝗎(f_i)|>1/r\}\le M_F(r)`$ for all $`𝗎`$ in the unit ball of $`\mathrm{Lip}_0(𝒮)^*`$ and all $`r\inℕ`$.

**Theorem M.** (a) *Labels.* For every $`𝖺\inℕ`$ there is $`A=A(𝖺)`$, and for all $`𝗇\inℕ`$ and $`M_F`$ there is $`C'=C'(𝖺,𝗇,M_F)`$, such that for every flow without births, all $`𝖭\ge𝗇`$ and all $`f_1,\dots,f_{𝖭}`$ in the unit ball of $`\mathrm{Lip}_0(𝒮)`$ with the first modulus $`M_F`$ there are Borel functions $`U_{𝖩}:𝒮\toℝ`$ ($`𝖩\subset\{1,\dots,𝖭\}`$, $`\#𝖩=𝗇`$) with
```math
|U_{𝖩}(t,y)-U_{𝖩}(t,y')|\le A|y-y'|\qquad\text{for all }𝖩,t,y,y',\qquad(0.3)
```
```math
𝔼_{𝖩}\int_{𝒲}\int_0^1\Bigl|\frac d{dt}\bigl[(U_{𝖩}-f_{𝖩})(t,Y_w(t))\bigr]\Bigr|^2dt\,d\mu(w)\le C'𝖭^{-𝖺}\,\mu(𝒲),\qquad f_{𝖩}=\sum_{i\in 𝖩}f_i .\qquad(0.4)
```
Here $`𝖩`$ is uniformly distributed, and it is part of the assertion that $`t\mapsto U_{𝖩}(t,Y_w(t))`$ is absolutely continuous for almost all $`w`$. As $`ℙ(i\in 𝖩)=𝗇/𝖭`$, (0.4) holds also conditionally on $`i\in 𝖩`$, for every $`i`$, with $`C'𝖭^{-𝖺+1}`$.

(b) *Gaussian version.* There are absolute constants $`C,c>0`$ such that for every flow without births, all $`\nu\inℕ`$, every 1-Lipschitz $`f:𝒮\to\ell_2^{\,\nu}`$ and all $`A\ge1`$ there are functions $`U_\xi(t,y)`$, $`\xi\inℝ^\nu`$, measurable in $`(\xi,t,y)`$, such that $`t\mapsto U_\xi(t,Y_w(t))`$ is absolutely continuous for almost all $`(\xi,w)`$, with $`|U_\xi(t,y)-U_\xi(t,y')|\le CA|y-y'|`$ for all $`\xi,t,y,y'`$, and, for a standard Gaussian vector $`\xi`$,
```math
𝔼\int_{𝒲}\int_0^1\Bigl|\frac d{dt}\bigl[(U_\xi-\langle\xi,f\rangle)(t,Y_w(t))\bigr]\Bigr|^2dt\,d\mu(w)\le Ce^{-cA^2}\mu(𝒲).\qquad(0.5)
```

**Corollary (functionals along a flow).** Let a flow without births be given, let $`\phi:[0,1]\times𝒲\to\ell_2^{\,\nu}`$ be measurable, $`|\phi|\le1`$, and
```math
\langle f,y_i\rangle=\int_{𝒲}\int_0^1\phi_i(t,w)\,\frac d{dt}\bigl[f(t,Y_w(t))\bigr]\,dt\,d\mu(w),\qquad f\in\mathrm{Lip}_0(𝒮),\ i=1,\dots,\nu.\qquad(0.6)
```
Then for all $`A\ge1`$, with absolute constants $`C,c>0`$,
```math
\begin{aligned}
\Pi&:=\sup\Bigl\{\sum_i\langle f_i,y_i\rangle:\ f=(f_i):𝒮\to\ell_2^{\,\nu}\text{ 1-Lipschitz}\Bigr\}\\
&\le CA\;𝔼\Bigl\|\sum_i\xi_iy_i\Bigr\|_{ℱ(𝒮)}+Ce^{-cA^2}\mu(𝒲).
\end{aligned}\qquad(0.7)
```
In particular: if $`\Pi\ge\delta\mu(𝒲)`$ with $`\delta>0`$, then $`\Pi\le K(\delta)\,𝔼\|\sum_i\xi_iy_i\|`$, where $`K(\delta)`$ depends only on $`\delta`$.

(As before $`y_i\inℱ(𝒮)`$: if $`\phi_i`$ has a bounded derivative in $`t`$ and vanishes for $`t`$ near $`0`$ and $`1`$ and for $`|Y_w(0)|>R`$, then $`\langle f,y_i\rangle=-\int\!\int\partial_t\phi_i\,f(t,Y_w(t))\,dt\,d\mu`$, which is weak\* continuous on bounded sets (by dominated convergence; it is enough to consider sequences, because $`ℱ(𝒮)`$ is separable), hence weak\* continuous; the general case follows by approximation in $`L_1(dt\times\mu)`$, because $`|\frac d{dt}f(t,Y_w(t))|\le2\,\mathrm{Lip}(f)`$. Also $`\Pi\le2\mu(𝒲)`$.)

**What this is good for.** For a metric space $`𝕄`$ consider the inequality
```math
\sup\Bigl\{\sum_{i=1}^\nu\langle f_i,y_i\rangle:\ f=(f_1,\dots,f_\nu):𝕄\to\ell_2^{\,\nu}\ \text{1-Lipschitz}\Bigr\}\le K\,𝔼\Bigl\|\sum_{i=1}^\nu\xi_iy_i\Bigr\|\qquad(\mathrm H)
```
for all finite families $`y_1,\dots,y_\nu`$ in $`ℱ(𝕄)`$, with a constant $`K`$ that does not depend on $`\nu`$. It means that $`ℱ(𝕄)`$ is a GT space of cotype 2, see [H, (5.4)]; the argument there uses only the inequality (H). The short proof is also in Section 5 of `AUDIT-PLANE-UNIFORM-MODULI-2.md`. As far as I know, it is not known whether (H) holds for $`𝕄=𝕋^2`$ or for $`𝕄=ℝ^2`$. The second assertion of Theorem V is (H) for the families of vertical functionals with $`\Pi\ge\delta\lambda(𝕋)`$. Here $`\lambda`$ is arbitrary: it may be a sum of point masses, a measure on a Cantor set, or a measure whose masses are of very different size on different scales; the constant depends only on $`\delta`$. The second assertion of the Corollary is (H) for the families that are carried by a flow without births, with $`\Pi\ge\delta\mu(𝒲)`$. The condition says that the representation (0.6) of the family is not far from an extremal one. Part (a) of Theorem M is the corresponding statement for sums of $`𝗇`$ functions which are chosen at random from $`𝖭`$ functions: the constant $`A`$ in (0.3) does not depend on $`𝗇`$, whereas $`f_{𝖩}`$ has in general only the Lipschitz constant $`𝗇`$. It is meant for questions on weakly null sequences, like the Dunford–Pettis property. No conclusion of this kind is drawn here.

**Relation to other texts.** The texts `NOTE-LIPSCHITZ-INTERVAL-CANTOR.md`, quoted as [S], and `NOTE-COTYPE-STRIPS.md`, quoted as [H], contain complete results, namely the Dunford–Pettis property for the spaces $`\mathrm{Lip}_0(𝕄)`$ and $`ℱ(𝕄)`$ in [S] and the inequality (H) for all families in [H], but for other spaces $`𝕄`$: products $`[0,1]\times𝒞`$ with an ultrametric space $`𝒞`$ (in [S]: a self-similar Cantor set), and products of an interval with a snowflake of a doubling space. Here the direction transversal to the flow is a line or a circle with its usual metric.

**What is not proved.** All strands of our flows live during the whole time interval. Strands that begin or end inside of it ("births") are not treated; in a general family there may be strands with short lives on all scales. Flows whose strands are not graphs over one axis are not treated either. So neither the cotype of $`ℱ(ℝ^2)`$ nor Bourgain's question whether $`C^{(1)}(𝕋^d)^{**}`$, $`d\ge2`$, has the Dunford–Pettis property is decided here; see Section 21.

**Plan of the proof.** Let $`\lambda=\lambda_0`$ have a smooth positive density. We smooth in the direction $`y`$, but not with the heat flow: we use the *fast diffusion* $`\partial_s\lambda=(\lambda^{1/2})''`$, where $`s`$ is the scale (Sections 1 and 2). Its advantage is that the smoothed function $`h_s`$ of a 1-Lipschitz function $`h`$ satisfies $`|h_s'|\le\alpha`$ with a function $`\alpha\le17`$, for every $`\lambda_0`$ (Section 8.1 and Lemma 2); for the heat flow there is no such bound, because of the gaps of $`\lambda_0`$. The price is that the local length $`l=(s\lambda^{-1/2})^{1/2}`$ may be almost constant over many dyadic scales; then errors do not decay from scale to scale. The substitute is an estimate for the path $`Y`$ of the fast diffusion, uniform in the number of scales: the integral of $`\alpha`$ along the path is bounded in the mean, also if the paths are weighted according to their end points (Theorem 7 in Section 3; the precise statement contains a small killing rate $`\delta_0V`$).

For fixed $`\xi`$ and $`t`$ we then construct, from the coarse to the fine scales, a function $`U`$ with $`U'=F+u`$ (Section 9). Here $`F`$ is a truncation of the slope of the smoothed function $`\langle\xi,h_s\rangle`$, and $`u`$ is an error. We have $`|u|\le CA`$ everywhere, so $`|U'|\le CA`$ everywhere. Proposition 14 in Section 10 says that $`u`$ is rarely different from $`0`$: the mean of $`|u|`$ over every unit cell has an expectation $`\le Ce^{-cA^2}`$. Its proof uses Theorem 7 and the local estimates of Part 2. An exact energy identity shows that also the $`t`$-slope of $`U`$ is close to the $`t`$-slope of $`\langle\xi,h_s\rangle`$ (Section 11). Then $`U`$ is truncated in the direction $`t`$ (Section 12); this proves Theorem V.

For moving strands (Part 5) the velocity of the flow is smoothed with the same noise, and $`\partial_t`$ is replaced by the derivative $`𝖣_t`$ along the smoothed flow. Again there is an exact energy identity (Proposition 21). At the end the smoothing is removed by a weak limit, in which the strands are kept (Section 18), and the Corollary follows by a truncation along the strands (Section 19).

**Conventions.** $`C,c`$ are positive absolute constants, which may change from line to line; other dependences are indicated, except that in the proof of Proposition 4 they may depend on the numbers $`K_0,R_0`$ given there. $`C_M`$ depends on the number $`M`$, and $`C'`$ on $`𝖺,𝗇,M_F`$. The function $`\lambda^{-1/2}`$ is denoted by $`𝖼`$, and $`𝔢`$ is the function $`\frac43-a^2`$; $`e`$ is always Euler's number. A prime on a function of $`(t,s,y)`$ denotes $`\partial_y`$; $`\Psi',\eta',\zeta'`$ are the usual derivatives of functions of one variable, and $`y',n',t'`$ are further variables. A *place* is a point $`(y,n)`$.

**Table of notation**

| Symbol | Meaning | Section |
|---|---|---|
| $`\nu`$; $`𝖭,𝖩,𝗇,𝖺,M_F`$ | number of functionals; number of labels, random set of labels, its size, exponent, first modulus | 0, 10.1 |
| $`s`$, $`n=\log\,s`$, $`\sigma=-s`$ | scale, its logarithm, "time" from the coarse to the fine scales; $`\partial_n=s\partial_s`$ | 1 |
| $`\lambda_s`$, $`𝖼=\lambda^{-1/2}`$, $`l=(s𝖼)^{1/2}`$, $`D=l\partial_y`$ | smoothed density, diffusion coefficient, local length, derivative with respect to arc length | 1 |
| $`a=D\log\,𝖼`$, $`k=s𝖼''`$, $`𝔢=\frac43-a^2`$, $`𝔭=\frac23-k`$, $`V=\frac12(𝔢+𝔭)`$, $`\gamma=\partial_n\log\,l^2`$ | geometry of the fast diffusion | 1 |
| $`L=D^2+\frac a2D`$, $`Y`$, $`𝔼_{(n,y)}`$ | generator, its path in the direction of increasing $`n`$, expectation for the start at $`y`$ at the time $`n`$ | 1, 3.1, 3.3 |
| $`m_s`$, $`\alpha=m_s'`$, $`\varphi_M`$ | smoothed identity, its slope, log-Lipschitz majorant of $`\alpha`$ | 1, 3.4 |
| $`\vartheta_n(y,y')`$, $`𝒵(P)`$, $`\langle\cdot\rangle_p`$ | distance in arc length at the time $`n`$, unit cell, $`L^p`$-norm on the unit cell | 2.1, 4.2 |
| $`𝗐,J,\varrho=𝗐J,ℋ`$; $`d,𝔳`$ | law of the path, weight of the end point, product, bound for its mass; killing rates of $`𝗐`$ and $`J`$ | 3.1 |
| $`𝒦,\Gamma`$; Gauss, Win | kernels; Gaussian and exponential averages | 5, 7 |
| $`n_0=\log\,s_0`$, $`n_1=n_0-3`$, $`\bar n`$; $`S,R_*`$ | finest scale (in 3.1: any real number), starting time of $`\bar Q`$ (in 8.1: any real number), end time of a path; the law begins at the scale $`S`$, for $`\lvert\xi\rvert\le R_*`$ | 3.1, 8, 9 |
| $`ℛ`$ | the operator (8.1) | 8.1 |
| $`h_s`$, $`G=h_s'`$, $`g=G/\alpha`$, $`Q=\alpha\lvert g\rvert^2`$, $`Z=2\alpha\lvert Dg\rvert^2`$ | smoothed function, its slope, relative slope, registers | 8.1 |
| $`\bar\alpha`$; $`\bar Q`$, $`N=24`$, $`\Delta`$ | supremum of $`\alpha`$ on a past unit cylinder; delayed register, its parameter, clock | 7, 8.1, 8.2 |
| $`W=s/𝖼`$ | weight of the energies, $`W\,dn=𝖼\lambda\,ds`$ | 8.2 |
| $`U`$, $`F`$, $`u=U'-F`$, $`\Theta=\partial_uF`$ | the law | 9 |
| $`A`$; $`\Psi,\eta,\kappa,K_1,A_1=K_1A`$; $`\hat p=\langle\xi,g\rangle`$ | truncation level; truncation functions and constants | 9.2 |
| $`X,\varepsilon_1,ℳ`$; $`\chi,\chi_1`$ | the source of the error, its size, the target of the estimate; sources in the equation of $`u`$ | 10 |
| $`𝒳,b,\bar b,\tilde u,\rho`$ | cell quantities, the majorant, their quotient | 10 |
| $`q_s=\partial_th_s`$, $`\dot G,\dot{\bar Q}`$, $`\omega`$, $`𝒴`$ | $`t`$-slopes (from Section 14 on a dot means $`𝖣_t`$, and $`\dot h`$ takes the place of $`q_s`$), the error of the $`t`$-slope, its source | 8, 11, 14, 16, 18 |
| $`𝒲,\mu,Y_w`$; $`𝗉`$ | strands; period in $`y`$ in Part 5 | 0, 13 |
| $`𝗏`$, $`𝖣_t=\partial_t+𝗏\partial_y`$, $`\Lambda`$ | smoothed velocity, derivative along the flow, mass of a slice | 13, 14 |
| $`T=U-\langle\xi,h_s\rangle`$, $`𝖥=F-\langle\xi,G\rangle`$; $`\Sigma_0,\Sigma`$ | differences; size of the data | 14, 16 |

# Part 1. Geometry of the fast diffusion and the path estimate

In Parts 1 to 3 the constants $`C,c,C_j,C_V,C_M,C_*,\dots`$ do not depend on $`\lambda_0`$. (The exceptions are $`c_0`$ in the proof of Lemma 2, $`S`$ and $`\bar C`$ in Section 9, and $`C_\epsilon`$ in Step 5 of Section 10.)

## 1. The fast diffusion

Let $`\lambda_0:ℝ\to(0,\infty)`$ be smooth and 1-periodic, and let $`\lambda=\lambda_s(y)`$, $`s\ge0`$, be the solution of $`\partial_s\lambda=(\lambda^{1/2})''`$, $`\lambda_{s=0}=\lambda_0`$ ($`'=\partial_y`$). By the maximum principle $`\min\lambda_0\le\lambda\le\max\lambda_0`$, so the equation is uniformly parabolic and the solution is smooth, periodic and exists for all $`s`$. Let $`𝖼=\lambda^{-1/2}`$. Then
```math
\partial_s𝖼=\tfrac12𝖼𝖼''-𝖼'^2 .\qquad(1.1)
```
Let $`m=m_s(y)`$ be the solution of $`\partial_sm=𝖼m''-2𝖼'm'`$, $`m_0(y)=y`$, such that $`m-y`$ is periodic, and $`\alpha=m'`$. (If $`𝖷`$ has the generator $`𝖼_s\partial_y^2`$ and $`𝖷_0\sim\lambda_0`$, then $`𝖷_s\sim\lambda_s`$ and $`m_s(y)=𝔼[𝖷_0|𝖷_s=y]`$, understood as a quotient of densities: $`m_s(y)=\lambda_s(y)^{-1}\int z\,\lambda_0(z)\,𝗉_{0,s}(z,y)\,dz`$ with the transition density $`𝗉`$ of $`𝖷`$.)

Put $`n=\log\,s\inℝ`$, $`\partial_n=s\partial_s`$ ($`y`$ fixed), $`l=(s𝖼)^{1/2}`$, $`D=l\,\partial_y`$, and
```math
\begin{gathered}
a=D\log\,𝖼,\quad k=s𝖼'',\quad 𝔢=\tfrac43-a^2,\quad 𝔭=\tfrac23-k,\\
V=\tfrac12(𝔢+𝔭),\quad\gamma=\partial_n\log\,l^2,\qquad L=s\,\partial_y(𝖼\,\partial_y\,\cdot\,).
\end{gathered}
```
$`L`$ is the generator of the path $`Y`$ (with respect to the time $`n`$, in the direction of increasing $`n`$). We have $`l'=a/2`$, $`s𝖼'=la`$ and
```math
\begin{gathered}
L=D^2+\tfrac a2D,\qquad Da=k-\tfrac{a^2}2=\tfrac {𝔢}2-𝔭,\qquad\gamma=1+\tfrac k2-a^2=𝔢-\tfrac {𝔭}2,\\
\gamma-Da=V,\qquad\partial_nD=D\,\partial_n+\tfrac\gamma2D.
\end{gathered}\qquad(1.2)
```
$`\int`$ without limits is $`\int_0^1dy`$ (integrands are periodic). Since $`(lf)'=(D+\frac a2)f`$,
```math
\int(D+\tfrac a2)f=0,\qquad\int(Df)g=-\int f\,(D+\tfrac a2)g,\qquad\int(Lf)g=\int f\,Lg.\qquad(1.3)
```

## 2. Geometry

**Lemma 1.** $`𝔭>0`$ and $`\gamma>0`$ everywhere. Hence
```math
\begin{gathered}
0<𝔭<2𝔢,\quad0<𝔢\le\tfrac43,\quad|a|<\tfrac2{\sqrt3},\quad\tfrac {𝔢}2\le V\le\tfrac{3𝔢}2,\\
0<\gamma\le 𝔢,\quad|Da|\le\tfrac{3𝔢}2,\quad|D𝔢|\le2\sqrt3\,𝔢 .
\end{gathered}\qquad(2.1)
```

*Proof.* Differentiating (1.1) twice, $`\partial_s𝖼''=\frac12𝖼𝖼''''-𝖼'𝖼'''-\frac32𝖼''^2`$. Multiply by $`s^2`$ and use $`s𝖼\,k''=D^2k-\frac a2Dk`$, $`s𝖼'k'=aDk`$: $`\partial_nk=\frac12D^2k-\frac54aDk+k-\frac32k^2`$. So
```math
\partial_n𝔭=\tfrac12D^2𝔭-\tfrac54a\,D𝔭-\tfrac32k\,𝔭,\qquad-\tfrac32k=-1+\tfrac32𝔭.\qquad(2.2)
```
As $`s\to0`$, $`𝔭\to\frac23`$ uniformly. (2.2) is linear in $`𝔭`$ with a zero order coefficient $`-\frac32k`$ that is bounded on $`[s_1,s_2]`$ for all $`0<s_1<s_2<\infty`$; by the maximum principle $`𝔭>0`$.

Let $`𝒢=2\lambda-s\partial_s\lambda`$. Since $`\gamma=1+s\partial_s𝖼/𝖼=1-s\partial_s\lambda/(2\lambda)`$, $`𝒢=2\lambda\gamma`$. Now $`\partial_s\lambda=(𝖼\lambda)''`$ and, by differentiation in $`s`$, $`\partial_s(\partial_s\lambda)=(\frac12𝖼\,\partial_s\lambda)''`$. So $`\partial_s𝒢=\partial_s\lambda-s(\frac12𝖼\,\partial_s\lambda)''=(\frac12𝖼𝒢)''`$, a linear parabolic equation, and $`𝒢=2\lambda_0>0`$ at $`s=0`$. Hence $`𝒢>0`$.

$`\gamma>0`$ gives $`𝔭<2𝔢`$, so $`𝔢>0`$. The rest follows from $`Da=\frac {𝔢}2-𝔭\in[-\frac{3𝔢}2,\frac {𝔢}2]`$ and $`D𝔢=-2a\,Da`$. $`\square`$

(*Added on 31 December 2026:* The two inequalities $`𝔭\ge0`$, that is $`s𝖼''\le\frac23`$, and $`\gamma\ge0`$, that is $`s\,\partial_s\lambda\le2\lambda`$, are known: they are the case $`m=\frac12`$, in dimension 1, of the estimates of D. G. Aronson and P. Bénilan and of P. Bénilan and M. G. Crandall for the equation $`\partial_su=\Delta(u^m)`$; see P. Lu, L. Ni, J.-L. Vázquez, C. Villani, arXiv:0806.1142v1 (6 June 2008), (1.2), and M. Bonforte, J. L. Vázquez, arXiv:0805.4823v2 (1 December 2008), p. 12.)

So $`𝔢`$ is log-Lipschitz, and every deviation from the exact tail of one pole, that is of one point mass ($`\lambda_s=9s^2y^{-4}`$, for which $`a^2=\frac43`$ and $`Da=0`$), is $`O(𝔢)`$.

**Lemma 2.** $`|m-y|\le2l`$ and $`0<\alpha\le17`$.

*Proof.* $`\alpha`$ solves the linear equation $`\partial_s\alpha=(𝖼\alpha')'-2(𝖼'\alpha)'`$, $`\alpha_0=1`$, so $`\alpha>0`$. In terms of $`D`$: $`\partial_nm=D^2m-\frac52aDm`$ and
```math
\partial_n\alpha=D^2\alpha-\tfrac32a\,D\alpha-2k\,\alpha .\qquad(2.3)
```
Let $`𝒬=\partial_n-D^2+\frac52aD`$. Then $`𝒬(fg)=f𝒬g+g𝒬f-2Df\,Dg`$, $`𝒬m=0`$, $`𝒬y=-Dl+\frac52al=2al`$, $`𝒬l=(\frac V2+a^2)l`$. With $`x=m-y`$ (so $`Dx=l(\alpha-1)`$) and $`z=x/l`$ (so $`Dz=\alpha-1-\frac a2z`$) we get
```math
𝒬(l^2)=l^2\bigl(\tfrac23+a^2+\tfrac {𝔭}2\bigr),\qquad 𝒬(x^2)=-4alx-2(Dx)^2,\qquad(2.4)
```
```math
𝒬(z^2)=-4az-2(\alpha-1)^2+4az(\alpha-1)-z^2\bigl(V+\tfrac72a^2\bigr),\qquad 𝒬\alpha=aD\alpha+(2𝔭-\tfrac43)\alpha .\qquad(2.5)
```
*First claim.* Let $`K>4`$, $`f=Kl^2-x^2`$. As $`s\to0`$, $`x=O(s)`$ and $`l^2\ge c_0s`$ with a number $`c_0>0`$ depending on $`\lambda_0`$, so $`f>0`$ for small $`s`$. If $`f`$ has a zero, let $`(y_1,n_1)`$ be one with the smallest $`n_1`$. There $`|x|=\sqrt Kl>0`$, $`Df=0`$, $`D^2f\ge0`$, $`\partial_nf\le0`$, so $`𝒬f\le0`$. But $`2xDx=D(Kl^2)=Kal^2`$, so $`(Dx)^2=\frac K4a^2l^2`$, and by (2.4)
```math
𝒬f\ge l^2\bigl[\tfrac23K-4\sqrt K|a|+\tfrac32Ka^2\bigr]\ge l^2\bigl[\tfrac23K-\tfrac83\bigr] >0,
```
a contradiction. Let $`K\to4`$.

*Second claim.* Let $`\Phi=\alpha^2+36z^2`$. We have $`|z|\le2`$, $`|az|\le2.4`$, $`𝔭\le\frac83`$. By (2.5) $`𝒬(\alpha^2)=2\alpha 𝒬\alpha-2(D\alpha)^2\le(\frac{a^2}2+4𝔭-\frac83)\alpha^2\le9\alpha^2`$ and $`𝒬(z^2)\le10+10|\alpha-1|-2(\alpha-1)^2\le35-(\alpha-1)^2\le36-\frac12\alpha^2`$. So $`𝒬\Phi\le1296-9\alpha^2`$, which is negative if $`\alpha>12`$. If $`\max_y\Phi>288`$ at some time, then, as $`\Phi\to1`$ for $`s\to0`$, there are a first time at which $`\max_y\Phi`$ reaches a given value in $`(288,\max\Phi]`$ and a maximum point at this time; there $`𝒬\Phi\ge0`$, but $`\alpha^2\ge\Phi-144>144`$, a contradiction. So $`\alpha^2\le288`$. $`\square`$

**2.1. Unit cylinders.** Let $`\vartheta_n(y,y')=\bigl|\int_y^{y'}dz/l(z,n)\bigr|`$. Since $`\gamma>0`$, $`\vartheta_n`$ is nonincreasing in $`n`$. By $`|l'|=\frac{|a|}2\le3^{-1/2}`$ and $`0<\gamma\le\frac43`$ we have $`c\le l(y,n)/l(y_1,n_1)\le C`$ if $`|y-y_1|\le l(y_1,n_1)`$, $`|n-n_1|\le1`$, and in the variables $`((y-y_1)/l(y_1,n_1),n)`$ this quotient is Lipschitz with a universal constant. [In the coordinate $`x=\int_{y_1}^ydz/l(z,n_1)`$ let $`\bar l=l(y,n)/l(y,n_1)`$. Then $`D=\bar l\,\partial_x`$, $`e^{-\frac23|n-n_1|}\le\bar l\le e^{\frac23|n-n_1|}`$ and $`|\partial_x\bar l|\le C`$ for $`|n-n_1|\le1`$.] So on such cylinders, and in this coordinate also on the whole line, every equation
```math
\pm\partial_nu=b_2 D^2u+b_1Du+b_0u,\qquad b_2\in\{\tfrac12,1\},\ |b_0|,|b_1|\le C\qquad(2.6)
```
is a uniformly parabolic equation with universal constants, a leading coefficient which is Lipschitz in $`x`$, and bounded coefficients of lower order. We use two standard facts.

(2.7) *Interior estimate:* if (2.6) holds with the sign $`+`$ on $`𝒞_\rho=\{|y-y_1|\le\rho\,l(y_1,n_1),\ n_1-\rho^2\le n\le n_1\}`$, $`0<\rho\le1`$, then $`|Du(y_1,n_1)|\le\frac C\rho\sup_{𝒞_\rho}|u|`$. (With the sign $`-`$: the same with $`n_1\le n\le n_1+\rho^2`$.)

(2.8) *Harnack:* if $`u>0`$ solves (2.6) on $`ℝ\times[n'-1,n'']`$ with the sign $`+`$, $`1\le n''-n'\le2`$, and $`\vartheta_{n'}(y',y'')\le4`$, then $`u(y',n')\le C_Hu(y'',n'')`$.

*On (2.7).* If a bounded function $`f`$ is added on the right side of (2.6) (sign $`+`$), then more generally
```math
|u(y_1,n_1)|+\rho\,|Du(y_1,n_1)|\le C\rho^{-3}\!\int\!\!\int_{𝒞_\rho}|u|\,\frac{dy}{l}\,dn+C\rho^2\sup_{𝒞_\rho}|f| ,\qquad(2.7\mathrm a)
```
and similarly for the sign $`-`$. This follows from the $`W^{1,2}_q`$-estimate, $`q>3`$, for parabolic equations whose leading coefficient is continuous in $`x`$, uniformly in time, and whose other coefficients are bounded and measurable: the $`L_q`$-norms of $`u,\partial_xu,\partial_x^2u,\partial_nu`$ are bounded by the $`L_q`$-norm of the right side, if $`u`$ vanishes at the beginning (N. V. Krylov, *Parabolic and elliptic equations with VMO coefficients*, arXiv:math/0511731v1, Theorem 2.1), by scaling, localization, Sobolev's embedding theorem and interpolation (for the $`L_1`$-norm of $`u`$). By *interior regularity* we mean the repeated application of (2.7a) to $`u,Du,D^2u,\dots`$: by (1.2) $`Du`$ satisfies an equation of the same form with the right side $`(Db_0)u`$, if $`Db_0`$ and $`Db_1`$ are bounded.

*On (2.8).* This is the parabolic Harnack inequality (J. Moser; N. V. Krylov and M. V. Safonov), applied along a chain of bounded length. We need it only for the function $`\alpha`$, which solves (2.3) on the whole line. In this case it also follows from (2.7a) and from the lower bound (5.3), whose proof uses only Lemma 3: let $`\Gamma`$ be the kernel of the equation (2.3) (Section 5 with $`N=0`$) and $`n'-1\le t\le n'`$. Then
```math
\alpha(y'',n'')=\int_{ℝ}\Gamma(y'',n'';z,t)\,\alpha(z,t)\,dz\ge c\int_{\vartheta_t(y',z)\le1/9}\alpha(z,t)\,\frac{dz}{l(z,t)},
```
because $`n''-t\in[1,3]`$ and $`\vartheta_t(z,y'')\le\frac19+4e^{2/3}<8`$. By (2.7a) with $`\rho=\frac1{10}`$ $`\alpha(y',n')`$ is at most $`C`$ times the mean of the integrals on the right over $`t\in[n'-\frac1{100},n']`$, because on the cylinder $`𝒞_{1/10}`$ of the point $`(y',n')`$ we have $`\vartheta_t(y',z)\le\frac19`$.

**Lemma 3.** $`|D𝔭|\le C𝔢`$, $`|\partial_n𝔢|\le C𝔢`$, $`|DV|\le C_VV`$, and $`|D^j𝔢|+|D^j𝔭|\le C_j𝔢`$ for all $`j\ge1`$.

*Proof.* From $`\partial_n\log\,𝖼=\frac k2-a^2=\frac12Da-\frac34a^2`$ and (1.2), $`\partial_na=\frac12D^2a-\frac32aDa+\frac\gamma2a`$. With $`D^2a=\frac12D𝔢-D𝔭`$
```math
\partial_n𝔢=-2a\,\partial_na=a\,D𝔭-\tfrac12a\,D𝔢+3a^2\bigl(\tfrac {𝔢}2-𝔭\bigr)-\gamma a^2,\qquad\text{so}\quad|\partial_n𝔢|\le\tfrac2{\sqrt3}|D𝔭|+C𝔢 .\qquad(2.9)
```
Let $`\Xi(n)=\max_y|D𝔭|/𝔢`$. $`\Xi`$ is continuous and $`\Xi(n)\to0`$ as $`n\to-\infty`$ ($`𝔢\to\frac43`$, $`D𝔭=-ls𝖼'''\to0`$). Fix $`n_1`$ and let $`\Xi_*=\max_{n\le n_1}\Xi(n)>0`$ be attained at $`(y_2,n_2)`$ (if $`\Xi_*=0`$, there is nothing to prove). Let $`\rho=(1+\Xi_*)^{-1/2}`$. By (2.9) $`|\partial_n\log\,𝔢|\le C(1+\Xi_*)`$ for $`n\le n_1`$, so $`𝔢(y_2,n)\le C𝔢(y_2,n_2)`$ for $`n_2-\rho^2\le n\le n_2`$, and by $`|D\log\,𝔢|\le2\sqrt3`$ $`𝔢\le C𝔢(y_2,n_2)`$ on $`𝒞_\rho(y_2,n_2)`$. Since $`0<𝔭\le2𝔢`$ solves (2.2), (2.7) gives
```math
\Xi_*𝔢(y_2,n_2)=|D𝔭(y_2,n_2)|\le\tfrac C\rho\,𝔢(y_2,n_2),\qquad\text{i.e. }\Xi_*\le C(1+\Xi_*)^{1/2} .
```
So $`\Xi_*\le C`$. This gives the first three assertions ($`V\ge 𝔢/2`$), and $`𝔢\le C𝔢(y_1,n_1)`$ on the past unit cylinder of any $`(y_1,n_1)`$. For the last one: $`a`$ is bounded with $`Da`$ and solves $`\partial_na=\frac12D^2a-\frac54aDa+\frac12a-\frac38a^3`$, so all $`D^ja`$ are bounded by interior regularity [if $`a,Da,\dots,D^ja`$ are bounded, $`j\ge1`$, then by (1.2) $`D^ja`$ satisfies an equation of the form (2.6) with a bounded right side; note $`\gamma=1+\frac12Da-\frac34a^2`$ ]; then $`|D^j𝔭|\le C_j𝔢`$ by interior regularity for (2.2) and $`𝔭\le2𝔢`$, and $`|D^j𝔢|\le C_j𝔢`$ by induction from $`D𝔢=-2a(\frac {𝔢}2-𝔭)`$. $`\square`$

## 3. The path estimate

### 3.1. Setting

Let $`n_0<\bar n`$, $`K_0,R_0\ge0`$. Let $`𝔳,d:ℝ\times[n_0,\bar n]\to[0,\infty)`$ be smooth, 1-periodic in $`y`$, with
```math
𝔳+|D𝔳|\le K_0𝔢,\qquad0\le d\le K_0 .\qquad(3.1)
```
(No bound for derivatives of $`d`$ is assumed.) Let $`𝗐>0`$ and $`J>0`$ be the periodic solutions of
```math
\partial_n𝗐=L𝗐-d\,𝗐\quad(n>n_0),\qquad\partial_nJ=-LJ+𝔳J\quad(n<\bar n),\qquad J(\bar n)=\psi,\qquad(3.2)
```
where $`𝗐(n_0)`$ is an arbitrary positive finite measure on $`𝕋=ℝ/ℤ`$ and $`\psi>0`$ is smooth with $`|D\log\,\psi|\le R_0`$ at the time $`\bar n`$. So $`𝗐`$ is the law of the path $`Y`$ on $`𝕋`$ with the initial law $`𝗐(n_0)`$, killed at the rate $`d`$, and $`J(y,n)=𝔼_{(n,y)}[\exp(-\int_n^{\bar n}𝔳(Y_t,t)dt)\psi(Y_{\bar n})]`$. Let
```math
\varrho=𝗐J,\qquadℋ=\sup_{n_0< n\le \bar n}\int\varrho(\cdot,n)+\int_{n_0}^{\bar n}\!\!\int\varrho\,(𝔢+d)\,dy\,dn .
```

**Proposition 4.** $`\displaystyle\int_{n_0}^{\bar n}\!\!\int\varrho\,\alpha\,dy\,dn\le C(K_0,R_0)\,ℋ .`$

### 3.2. Proof of Proposition 4

It is enough to prove the estimate on $`[n_0+\tau,\bar n]`$ with a constant independent of $`\tau>0`$ (let $`\tau\to0`$; the number $`ℋ`$ which belongs to $`[n_0+\tau,\bar n]`$ is at most $`ℋ`$). As $`𝗐(n_0+\tau)`$ is smooth and positive, we may assume that $`𝗐(n_0)`$ is a smooth positive function. Then all functions are smooth on $`[n_0,\bar n]\times𝕋`$ and all integrals are finite. $`C`$ may now depend on $`K_0,R_0`$. Let
```math
\begin{gathered}
r=D\log\,J,\qquad \bar r=D\log(𝗐l)=D\log\,𝗐+\tfrac a2,\\
\hat r=r+\bar r=D\log(\varrho l),\qquad\zeta(n)=\min\{1,(n-n_0)^2\}.
\end{gathered}
```
$`\hat r`$ is the logarithmic derivative of the density of $`\varrho\,dy`$ with respect to arc length. For every smooth $`f`$
```math
(D+\tfrac a2)(\varrho f)=\varrho(\hat rf+Df),\qquad\text{so}\qquad\int\varrho\,Df=-\int\varrho\,\hat rf.\qquad(3.3)
```

**Step 1 (equations for $`r`$ and $`\bar r`$).** From $`\partial_n\log\,J=-(Dr+r^2+\frac a2r)+𝔳`$ and (1.2)
```math
\partial_nr=-Lr-2rDr+\tfrac V2r+D𝔳 .\qquad(3.4)
```
From $`\partial_n\log\,𝗐=D(\bar r-\frac a2)+(\bar r-\frac a2)^2+\frac a2(\bar r-\frac a2)-d`$ and $`\partial_n\log\,l=\frac\gamma2`$ we get $`\partial_n\log(𝗐l)=D\bar r+\bar r^2-\frac a2\bar r+\frac V2-d`$, hence
```math
\partial_n\bar r=D^2\bar r-\tfrac a2D\bar r+2\bar rD\bar r+\tfrac V2\bar r+\tfrac12Df,\qquad f:=V-2d .\qquad(3.5)
```
*Bound for $`r`$.* At a point where $`r(\cdot,n)`$ has a positive maximum, (3.4), $`V\ge\frac {𝔢}2`$ and (3.1) give $`\partial_nr\ge\frac V2r-|D𝔳|\ge\frac {𝔢}4(r-4K_0)`$. So, as long as $`\max_yr(\cdot,n)>4K_0`$, this maximum is nondecreasing in $`n`$. The same holds for $`-r`$. Therefore
```math
|r|\le R:=\max(R_0,4K_0)\qquad\text{on }[n_0,\bar n].\qquad(3.6)
```

**Step 2 (derivatives of integrals).** Since $`\int[(L𝗐)J-𝗐LJ]F=\int[𝗐(LF)J+2𝗐\,DJ\,DF]=\int\varrho(LF+2rDF)`$, for every smooth $`F(y,n)`$
```math
\frac d{dn}\int\varrho F=\int\varrho\,\bigl[(𝔳-d)F+LF+2rDF+\partial_nF\bigr].\qquad(3.7)
```
For $`F=r^2`$ and (3.4): $`LF+2rDF+\partial_nF=2(Dr)^2+Vr^2+2rD𝔳`$. For $`F=\bar r^2`$ use (3.3) in the form $`\int\varrho\,D^2F=-\int\varrho\,\hat rDF`$, so that $`\int\varrho(LF+2rDF)=\int\varrho(\frac a2+r-\bar r)DF`$; with (3.5) and once more (3.3), $`\int\varrho\,2\bar r\,D^2\bar r=-\int\varrho[2\hat r\bar r\,D\bar r+2(D\bar r)^2]`$, all terms with $`\bar r\,D\bar r`$ cancel. The result is
```math
\frac d{dn}\int\varrho r^2=\int\varrho\,\bigl[(𝔳-d+V)r^2+2rD𝔳+2(Dr)^2\bigr],\qquad(3.8)
```
```math
\frac d{dn}\int\varrho \bar r^2=\int\varrho\,\bigl[(𝔳-d+V)\bar r^2+\bar r\,Df-2(D\bar r)^2\bigr].\qquad(3.9)
```

**Step 3 ($`Dr`$).** Integrate (3.8) over $`[n_0,\bar n]`$ and use (3.6), (3.1):
```math
2\int_{n_0}^{\bar n}\!\!\int\varrho(Dr)^2\le R^2\!\int\varrho(\bar n)+\int_{n_0}^{\bar n}\!\!\int\varrho\,[d\,R^2+2RK_0𝔢]\le Cℋ .\qquad(3.10)
```

**Step 4 ($`D\bar r`$ and the fourth moment of $`\hat r`$).** Let $`ℬ=\int_{n_0}^{\bar n}\zeta\int\varrho \hat r^4`$. By (3.3) with $`f=\hat r^3`$, $`\int\varrho \hat r^4=-3\int\varrho \hat r^2D\hat r`$, so by the Cauchy–Schwarz inequality
```math
\int\varrho \hat r^4\le9\int\varrho(D\hat r)^2\le18\int\varrho\,[(Dr)^2+(D\bar r)^2].\qquad(3.11)
```
Multiply (3.9) by $`\zeta`$ and integrate; $`\zeta(n_0)=0`$:
```math
2\int\zeta\!\int\varrho(D\bar r)^2\le\int\zeta'\!\int\varrho \bar r^2+\int\zeta\!\int\varrho\,[(𝔳+V)\bar r^2+\bar r\,Df].
```
Let $`0<\varepsilon\le1`$. We use $`|\bar r|\le|\hat r|+R`$, so $`\bar r^2\le2\hat r^2+2R^2`$.

 (i) $`\zeta'\bar r^2\le2\zeta'\hat r^2+2R^2\zeta'\le\varepsilon\zeta \hat r^4+\varepsilon^{-1}\zeta'^2/\zeta+2R^2\zeta'`$, and $`\zeta'^2/\zeta=4`$ on $`(n_0,n_0+1)`$, $`=0`$ for $`n>n_0+1`$. So this part is $`\le\varepsilonℬ+C_\varepsilonℋ`$.

 (ii) $`(𝔳+V)\bar r^2\le C𝔢(2\hat r^2+2R^2)\le\varepsilon \hat r^4+C_\varepsilon 𝔢`$.

 (iii) By (3.3) $`\int\varrho\,\bar r\,Df=-\int\varrho f(\hat r\bar r+D\bar r)`$. Here $`|f|\le C(𝔢+d)\le C`$. So this is $`\le\int\varrho[\frac12(D\bar r)^2+\frac12f^2+|f|(2\hat r^2+R^2)]\le\int\varrho[\frac12(D\bar r)^2+\varepsilon \hat r^4+C_\varepsilon(𝔢+d)]`$.

Hence $`\frac32\int\zeta\int\varrho(D\bar r)^2\le3\varepsilonℬ+C_\varepsilonℋ`$. With (3.10), (3.11): $`ℬ\le Cℋ+12(3\varepsilonℬ+C_\varepsilonℋ)`$. For $`\varepsilon=\frac1{72}`$ we get
```math
\int_{n_0}^{\bar n}\zeta\int\varrho\,[\hat r^4+(D\bar r)^2]\,dy\,dn\le Cℋ .\qquad(3.12)
```
(The second moment of $`\hat r`$ would lead to a logarithm of $`\bar n-n_0`$; the fourth moment does not.)

**Step 5 ($`\alpha`$).** By (3.7) and (2.3), $`L\alpha+\partial_n\alpha=2D^2\alpha-aD\alpha-(2Da+a^2)\alpha`$ (note $`2k=2Da+a^2`$). By (3.3) $`\int\varrho\,2D^2\alpha=-\int\varrho\,2\hat rD\alpha`$, and $`2r-2\hat r-a=-(2\bar r+a)`$. Once more by (3.3), $`-\int\varrho(2\bar r+a)D\alpha=\int\varrho\alpha\,[\hat r(2\bar r+a)+2D\bar r+Da]`$. As $`-a^2-Da=-\frac43+\frac {𝔢}2+𝔭`$,
```math
\frac d{dn}\int\varrho\alpha=\int\varrho\alpha\,\Bigl[-\tfrac43+𝔳-d+\tfrac {𝔢}2+𝔭+2\hat r\bar r+a\hat r+2D\bar r\Bigr].\qquad(3.13)
```
Here $`𝔳+\frac {𝔢}2+𝔭\le C𝔢`$, $`2\hat r\bar r=2\hat r^2-2\hat rr`$, and

$`2\hat r^2+(2R+2)|\hat r|\le\frac13+C\hat r^4`$, $`2|D\bar r|\le\frac13+3(D\bar r)^2`$. Multiply by $`\zeta`$, integrate, and use $`\alpha\le17`$, (3.12):
```math
\tfrac43\int\zeta\!\int\varrho\alpha\le\int\zeta'\!\int\varrho\alpha+\tfrac23\int\zeta\!\int\varrho\alpha+C\int\zeta\!\int\varrho\,[𝔢+\hat r^4+(D\bar r)^2]\le\tfrac23\int\zeta\!\int\varrho\alpha+Cℋ .
```
So $`\int\zeta\int\varrho\alpha\le Cℋ`$, and $`\int_{n_0}^{n_0+1}\int\varrho\alpha\le17ℋ`$. $`\square`$

(A second derivation of Proposition 4, which uses the path in both directions of time, is in Section 4 of `AUDIT-PLANE-UNIFORM-MODULI-1.md`.)

### 3.3. The path $`Y`$

For $`y\inℝ`$ let $`Y`$ be the path on $`ℝ`$ with generator $`L`$, started at $`y`$ at the time $`n`$.

**Lemma 5.** Let $`n\le n'`$, $`R\ge0`$.

(i) $`𝔼_{(n,y)}\exp(R\,\vartheta_{n'}(y,Y_{n'}))\le2e^{(R^2+R)(n'-n)}`$. (ii) $`ℙ_{(n,y)}(\vartheta_t(y,Y_t)\le1\text{ for all }t\in[n,n'])\ge c^{1+n'-n}`$.

(iii) Let $`J`$ be as in 3.1, $`|D\log\,J|\le R`$ on $`[n,\bar n]`$, $`n\le n'\le \bar n`$. Then $`𝖢^{-1}J(y,n')\le J(y,n)\le𝖢 J(y,n')`$ with $`𝖢=𝖢_R^{1+n'-n}`$, $`𝖢_R=\exp(C(K_0)(1+R^2))`$.

(iv) Let $`𝗐`$ be as in 3.1, $`n_0\le n\le n'`$ (for $`n=n_0`$ $`𝗐(n_0)`$ is a measure), and let $`f\ge0`$ be a periodic function with $`|D\log\,f|\le R`$ at the time $`n'`$. Then $`\int 𝗐(n)f\le C(K_0,R)^{1+n'-n}\int 𝗐(n')f`$.

*Proof.* Let $`\theta(y',t)=\int_y^{y'}dz/l(z,t)`$. Then $`D\theta=1`$, $`D^2\theta=0`$, $`(\partial_t+L)\theta=\frac a2-\frac12\int_y^{y'}\gamma\,dz/l=:\beta`$. (i) As $`\gamma>0`$, $`\sinh(R\theta)\int_y^{y'}\gamma\,dz/l\ge0`$, so $`(\partial_t+L)\cosh(R\theta)=R^2\cosh(R\theta)+R\beta\sinh(R\theta)\le(R^2+R)\cosh(R\theta)`$; so $`e^{-(R^2+R)t}\cosh(R\theta(Y_t,t))`$ is a positive local supermartingale, hence a supermartingale; and $`e^{R|\theta|}\le2\cosh(R\theta)`$. (ii) $`\theta_t=\theta(Y_t,t)`$ satisfies $`d\theta_t=\sqrt2\,dB_t+\beta\,dt`$ with $`|\beta|\le2`$ while $`|\theta_t|\le1`$. By Girsanov's theorem, starting in $`[-\frac12,\frac12]`$ the path stays in $`[-1,1]`$ during a unit of time and is in $`[-\frac12,\frac12]`$ at its end with probability at least $`c`$. Iterate. (iii) $`J(y,n)=𝔼_{(n,y)}[e^{-\int𝔳}J(Y_{n'},n')]`$ and $`e^{-R\vartheta}\le J(Y_{n'},n')/J(y,n')\le e^{R\vartheta}`$, $`\vartheta=\vartheta_{n'}(y,Y_{n'})`$. Use (i), (ii). (iv) By (ii), $`f(y)\le e^Rc^{-1-n'+n}\,𝔼_{(n,y)}[f(Y_{n'})𝟏_{\vartheta_{n'}(y,Y_{n'})\le1}]`$, and the killing rates are bounded. $`\square`$

### 3.4. A log-Lipschitz majorant of $`\alpha`$

On $`ℝ\timesℝ\ni(y,n)`$ let $`\mathrm{dist}`$ be the length metric of $`|dy|/l+|dn|`$. For $`M\ge1`$ let
```math
\varphi_M(P)=\sup_{P'\inℝ^2}\alpha(P')\,e^{-M\,\mathrm{dist}(P,P')} .
```
Then $`\alpha\le\varphi_M\le17`$, $`\varphi_M`$ is periodic, and $`\varphi_M(P)\le e^{M\,\mathrm{dist}(P,P')}\varphi_M(P')`$: $`\varphi_M`$ is log-Lipschitz in space and time.

**Lemma 6.** Let $`𝗐,J,\varrho,ℋ`$ be as in 3.1 and $`|D\log\,J|\le R`$ on $`[n_0,\bar n]`$ (for example $`R`$ as in (3.6)). There is $`M_0=C(K_0)(1+R^2)`$ such that for $`M\ge M_0`$
```math
\int_{n_0}^{\bar n}\!\!\int\varrho\,\varphi_M\,dy\,dn\le C(K_0,R,M)\Bigl(\int_{n_0}^{\bar n}\!\!\int\varrho\,\alpha\,dy\,dn+\sup_n\int\varrho(n)\Bigr).
```

*Proof.* *(a)* *There is $`C_4`$ with*
```math
\varphi_M(y,n)\le C_M\sum_{j\ge2}e^{-(M-C_4)j/2}\,\alpha(y,n+j)\qquad(M>C_4).\qquad(3.14)
```
Let $`P=(y,n)`$, $`P'=(y',n')`$, $`\ell_0=\mathrm{dist}(P,P')`$, and take a curve from $`P`$ to $`P'`$ of length $`\le\ell_0+1`$. Let $`n_1`$ be the largest value of $`n`$ on it. Then $`n\le n_1`$, $`n'\le n_1`$, $`n_1-n`$ and $`n_1-n'`$ are at most $`\ell_0+1`$, and since $`l`$ is nondecreasing in $`n`$, $`\vartheta_{n_1}(y,y')\le\ell_0+1`$. By (2.8) for $`\alpha`$ (which solves (2.3) for all $`n\inℝ`$), applied first along $`\{y'\}\times[n',n_1+1]`$ and then in steps of distance $`\le1`$ from $`y'`$ to $`y`$ (distances do not increase with time; all steps have time lengths in $`[1,2]`$, and the last one is chosen such that the final time is $`n+j`$ with an integer $`j`$), $`\alpha(P')\le e^{C(1+\ell_0)}\alpha(y,n+j)`$ for an integer $`j`$ with $`2\le j\le2\ell_0+8`$. Hence $`\alpha(P')e^{-M\ell_0}\le C_Me^{-(M-C)j/2}\alpha(y,n+j)`$.

*(b)* Let $`j\ge2`$, $`n''=n+j+2\le \bar n`$. Consider the paths $`Y`$ started at $`y`$ at the time $`n`$ with $`\vartheta_{n''}(y,Y_{n''})\le1`$; by Lemma 5(ii) and the boundedness of the killing rates they survive up to $`n''`$ with probability at least $`\exp(-C(K_0)(1+j))`$. Since $`\gamma/2\le\frac23`$, $`\vartheta_{n+j}(y,Y_{n''})\le e^{4/3}\le4`$, so $`\alpha(y,n+j)\le C_H\alpha(Y_{n''},n'')`$ by (2.8). By Lemma 5(iii) and $`|D\log\,J|\le R`$ also $`J(y,n)\le𝖢_R^{j+3}e^RJ(Y_{n''},n'')`$. Hence
```math
\int 𝗐(n)\,\alpha(\cdot,n+j)\,J(n)\,dy\le\exp\bigl(C(K_0)(1+R^2)(1+j)\bigr)\int\varrho(n'')\,\alpha(\cdot,n'')\,dy .\qquad(3.15)
```
Multiply by $`e^{-(M-C_4)j/2}`$, sum over $`j`$ and integrate over $`n`$: if $`M\ge C(K_0)(1+R^2)`$, the sum converges, and these terms contribute at most $`C\int_{n_0}^{\bar n}\int\varrho\alpha`$. The terms with $`n+j+2>\bar n`$ are at most $`17\int\varrho(n)\sum_{j>\bar n-n-2}e^{-(M-C_4)j/2}`$, and the integral of this over $`n`$ is $`\le C\sup_n\int\varrho(n)`$. $`\square`$

### 3.5. The theorem

**Theorem 7.** Let $`0<\delta_0\le1`$, $`R_0\ge0`$, $`K_2>0`$. There is $`M_0=C(1+R_0^2)`$, and for every $`M\ge M_0`$ there are $`\kappa_0>0`$ and $`C_*<\infty`$, depending only on $`\delta_0,R_0,K_2,M`$, such that the following holds for all $`\lambda_0`$ as in Section 1 and all $`n_0<\bar n`$. Let $`\psi>0`$ be 1-periodic with $`|D\log\,\psi|\le R_0`$ at the time $`\bar n`$, and
```math
J(y,n)=𝔼_{(n,y)}\Bigl[e^{-\delta_0\int_n^{\bar n}V(Y_t,t)dt}\,\psi(Y_{\bar n})\Bigr].
```
**(a)** Let $`𝗐`$ be the law of $`Y`$, started with an arbitrary finite measure (for example a Dirac measure) at the time $`n_0`$ and killed at a rate $`d=d(y,n)`$, which is measurable, 1-periodic in $`y`$ and satisfies $`0\le d\le\kappa K_2\varphi_M`$, $`\kappa\le\kappa_0`$. Then
```math
\int_{n_0}^{\bar n}\!\!\int 𝗐\,\varphi_M\,J\,dy\,dn\le C_*\int 𝗐(\bar n)\,\psi\,dy .
```
**(b)** For all $`y`$
```math
\int_{n_0}^{\bar n}𝔼_{(n_0,y)}\Bigl[e^{-\delta_0\int_{n_0}^nV(Y_t,t)dt}\;\varphi_M(Y_n,n)\;e^{-\delta_0\int_{n_0}^{\bar n}V(Y_t,t)dt}\,\psi(Y_{\bar n})\Bigr]dn\le C_*\,J(y,n_0).
```
**(c)** $`|D\log\,J|\le\max(R_0,2\delta_0 C_V)`$ on $`(-\infty,\bar n]`$.

**(d)** In (a), (b) the integral over $`n`$ may be replaced by the sum over $`n\in\{\bar n,\bar n-1,\bar n-2,\dots\}`$, $`n\ge n_0`$.

In (a) the killing between $`n`$ and $`\bar n`$ is not used in $`J`$; so (a) is stronger than the version in which $`\psi(Y_{\bar n})`$ is multiplied by the indicator of survival up to $`\bar n`$.

*Proof.* We may assume that $`\psi`$ and $`d`$ are smooth. [ $`\varphi_M`$ is continuous and positive; so mollified rates satisfy $`0\le d_i\le2\kappa K_2\varphi_M`$, and the corresponding laws converge to $`𝗐`$. If we mollify $`\log\,\psi`$, then $`|D\log\,\psi_i|\le R_0+\varepsilon_i`$ with $`\varepsilon_i\to0`$; so (c) for smooth $`\psi`$ implies (c) in general. For (a), (b) and (d) it is enough to treat smooth data, with $`2K_2`$ and $`R_0+1`$ in place of $`K_2`$ and $`R_0`$.] In all cases $`𝔳=\delta_0 V`$. By Lemma 3 and (2.1) (3.1) holds with a universal $`K_0`$ (for $`d`$: in (a) $`\kappa_0K_2\cdot17\le1`$, in (b) $`d=2\delta_0V\le3𝔢\le4`$). (c): by (3.4) and $`|D𝔳|\le\delta_0 C_VV`$, at a positive maximum of $`r`$ we have $`\partial_nr\ge\frac V2(r-2\delta_0 C_V)`$; conclude as for (3.6). So $`R\le C(1+R_0)`$.

(a) By (3.7) with $`F=1`$, $`\frac d{dn}\int\varrho=\int\varrho(\delta_0 V-d)`$. Hence $`\sup_n\int\varrho+\delta_0\int\int\varrho V\le2\int\varrho(\bar n)+2\int\int\varrho d`$, and $`ℋ\le C_{\delta_0}(\int 𝗐(\bar n)\psi+\kappa K_2ℐ)`$, $`ℐ=\int\int\varrho\varphi_M`$. By Proposition 4 and Lemma 6 $`ℐ\le C_Mℋ`$. If $`\kappa_0`$ is small, $`ℋ\le2C_{\delta_0}\int 𝗐(\bar n)\psi`$ ($`ℋ`$ is finite, because $`\int𝗐(n)\le𝗐(n_0)(𝕋)`$, $`J\le\max\psi`$, $`𝔢+d`$ is bounded and $`\bar n-n_0<\infty`$), and (a) follows. [Order of the constants: first $`C_V`$ and $`K_0`$, which are universal; then $`R=\max(R_0,2\delta_0C_V)`$, the constant of Proposition 4, $`M_0`$, $`M`$, the constant $`C_M`$ of $`ℐ\le C_Mℋ`$; then $`\kappa_0=\min\{(17K_2)^{-1},(2K_2C_MC_{\delta_0})^{-1}\}`$ (for smooth data; in general with $`2K_2`$ in place of $`K_2`$), and at the end $`C_*`$. So only the product $`\kappa K_2`$ matters.]

(b) Let $`d=2\delta_0 V`$, $`𝗐(n_0)=`$ Dirac measure at $`y`$. The left side of (b) is $`\int\int 𝗐\varphi_MJ`$, because $`e^{-\delta_0\int_{n_0}^n}e^{-\delta_0\int_{n_0}^{\bar n}}=e^{-2\delta_0\int_{n_0}^n}e^{-\delta_0\int_n^{\bar n}}`$. Now $`\frac d{dn}\int\varrho=-\delta_0\int\varrho V`$ and $`\int\varrho(n)\to J(y,n_0)`$ as $`n\downarrow n_0`$. So $`\int\int\varrho V\le\delta_0^{-1}J(y,n_0)`$ and $`ℋ\le(3+\frac2{\delta_0})J(y,n_0)`$. Use Proposition 4 and Lemma 6.

(d) Let $`n\le n'\le n+1\le \bar n`$. $`\varphi_M(\cdot,n)J(n)\le C\varphi_M(\cdot,n')J(n')`$ pointwise, and this function is log-Lipschitz; so $`\int\varrho\varphi_M(n)\le C\int\varrho\varphi_M(n')`$ by Lemma 5(iv). Integrate over $`n'`$; the term $`n=\bar n`$ is $`\le17\int\varrho(\bar n)`$. $`\square`$

### 3.6. Remark: general measures

This remark is not used below. All constants are independent of $`\lambda_0`$, and the results of this section pass to limits. Let $`\lambda`$ be a 1-periodic measure with $`\lambda([0,1))=\Lambda>0`$, and let $`\lambda_0^{(i)}`$ be smooth and positive with $`\lambda_0^{(i)}\to\lambda`$ weakly; let $`\Lambda_i\to\Lambda`$ be the masses. By (2.1) $`|(𝖼^{1/2})'|=\frac{|a|}{2s^{1/2}}\le(3s)^{-1/2}`$. As $`\int𝖼^{-2}=\Lambda_i`$, $`\min𝖼\le\Lambda_i^{-1/2}`$, so $`𝖼^{1/2}\le\Lambda_i^{-1/4}+\frac12(3s)^{-1/2}`$; and with $`b=\min𝖼`$ we have $`\Lambda_i\ge\int_{-1/2}^{1/2}(b^{1/2}+|x|(3s)^{-1/2})^{-4}dx`$, which is unbounded for $`b\to0`$. So for $`s`$ in a compact subset of $`(0,\infty)`$ the functions $`𝖼^{(i)}`$ are bounded above and below, uniformly in $`i`$. Hence the equations of $`𝖼`$ and of $`m`$ are uniformly parabolic there, and (with $`|m-y|\le2l`$) a subsequence of $`(𝖼^{(i)},m^{(i)})`$ converges locally uniformly on $`s>0`$ with all derivatives. The limit has the initial value $`\lambda`$, because $`|\int\lambda_s^{(i)}f-\int\lambda_0^{(i)}f|\le s\Lambda_i^{1/2}\max|f''|`$ for smooth periodic $`f`$. Also $`\varphi_M^{(i)}\to\varphi_M`$ locally uniformly, because the points $`P'`$ with $`\mathrm{dist}(P,P')>K`$ contribute at most $`17e^{-MK}`$ to the supremum. So Theorem 7 holds for the limit with the same constants, for every $`n_0\inℝ`$: on the compact set $`𝕋\times[n_0,\bar n]`$ there are $`\varepsilon_i\to0`$ with $`l^{(i)}\le(1+\varepsilon_i)l`$ and $`\varphi_M\le(1+\varepsilon_i)\varphi_M^{(i)}`$. Apply Theorem 7 for $`\lambda_0^{(i)}`$ to $`\psi^{1/(1+\varepsilon_i)}`$ and $`d/(1+\varepsilon_i)`$, and let $`i\to\infty`$.

## 4. The equation for $`Du`$, and norms on unit cells

Let $`\bar\chi:ℝ\times[n_0,\infty)\toℝ`$ be smooth, 1-periodic in $`y`$, $`\bar\chi=0`$ for large $`n`$, and
```math
-\partial_nu=Lu+\bar\chi\quad(n\ge n_0),\qquad u=0\ \text{ for large }n.\qquad(4.1)
```
(This is $`\partial_\sigma u=(𝖼u')'+f`$, $`\sigma=-s`$, $`\bar\chi=sf`$.) By (1.2) $`DLu=L(Du)+\frac{Da}2Du`$ and $`\gamma-Da=V`$, so $`j=Du`$ satisfies
```math
\partial_nj=-Lj+\tfrac V2j-D\bar\chi .\qquad(4.2)
```
**4.1. Without sources.** If $`\bar\chi=0`$ for $`t<n_2`$, then for $`n_0\le t<n_2`$ the function $`|j|`$ is a subsolution. More precisely, for $`\epsilon>0`$ let $`F_\epsilon=(j^2+\epsilon^2)^{1/2}`$. Then $`(\partial_t+L)F_\epsilon\ge F_\epsilon^{-1}j\,(\partial_t+L)j=\frac V2j^2/F_\epsilon\ge\frac V2F_\epsilon-\frac V2\epsilon`$. So by the maximum principle and $`\epsilon\to0`$, for $`n_0\le t\le t_1<n_2`$
```math
|Du|(y,t)\le𝔼_{(t,y)}\bigl[e^{-\frac12\int_t^{t_1}V(Y_\tau,\tau)d\tau}\,|Du|(Y_{t_1},t_1)\bigr].\qquad(4.3)
```

**4.2. Cells.** For $`P=(y,n)`$ the *cell* of $`P`$ is
```math
𝒵(P)=\{(y',t):\ \vartheta_n(y,y')\le1,\ n\le t\le n+1\}.
```
For $`1\le p<\infty`$ let
```math
\langle v\rangle_p(P)=\Bigl(\iint_{𝒵(P)}|v(y',t)|^p\,\frac{dy'}{l(y',n)}\,dt\Bigr)^{1/p} .
```

---

Next part: [`NOTE-FLOWS-ARBITRARY-SLICES-2.md`](NOTE-FLOWS-ARBITRARY-SLICES-2.md) (Sections 5 to 10).
