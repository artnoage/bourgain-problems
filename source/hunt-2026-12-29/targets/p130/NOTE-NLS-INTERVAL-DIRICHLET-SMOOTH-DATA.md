*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It is an addendum to `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` and depends on it. It uses in addition the places of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`, `../p138/NOTE-INVARIANT-MEASURE.md` and `../p138/NOTE-SMOOTH-DATA.md` which are quoted. It is only as reliable as these notes. Three other AI agents, who had no part in writing the text, audited it together with the second addendum `NOTE-NLS-INTERVAL-OTHER-CONDITIONS.md`: `AUDIT-NLS-INTERVAL-ADDENDA-1.md` (Theorem D1, Sections D.0 to D.4), `AUDIT-NLS-INTERVAL-ADDENDA-2.md` (Theorem D2, Sections D.5 and D.6) and `AUDIT-NLS-INTERVAL-ADDENDA-3.md` (the second addendum, and the statements of the theorems and the summaries in both addenda). They found no gap and no error in the proofs. There is no independent reconstruction of the proof. The reports contain second derivations of critical steps: item (2) of the new Lemma 6.5 in Section D.4 and part (A) of Lemma D.3 (report 1), the estimate (D.19), a formal derivation of Lemma D.6, and another proof that the measure is invariant, without a mean over the time (report 2); report 3 has a numerical control of the cancellation in (D.19). The corrections of the auditors and one correction of the author are made in this version. A sentence on the literature in Section D.6 was wrong and has been replaced: invariant measures on Sobolev spaces of finite order were known also for Dirichlet conditions. In item 2 of Section D.6 the text on the density and on the uniqueness of the measure is new. The other changes are explanations in the proofs and a list of places in Section D.4, some of them asked for by the auditors of the notes on the circle. No theorem and no estimate has changed. It is not refereed, and no human has checked it. For display on GitHub the formulas have another typographic form than in the audited version, and the text is divided into two files. sha256 of the version that was audited: 0c6660d1ab15e4bd5e535e6bf78742c3811048690d3e33dae2b9c568dc817cd8.*

# Dirichlet boundary conditions: Gaussian data, infinitely differentiable data, and an invariant measure

This is an addendum to the note [L]. [L] is the note "The nonlinear Schrödinger equation on an interval with Dirichlet boundary conditions: invariant tori of full dimension through typical initial data with polynomially decaying coefficients", `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` and its six further parts. Numbers of sections, lemmas and formulas without the letter D refer to [L], and its notation is used. [K], [P] and [S] are the notes on the same equation on the circle: [K] "The nonlinear Schrödinger equation on the circle without external parameters: invariant tori of full dimension through typical initial data with polynomially decaying Fourier coefficients", `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` and its four further parts, [P] "Invariant measures on spaces of smooth functions for the nonlinear Schrödinger equation on the circle", `../p138/NOTE-INVARIANT-MEASURE.md`, and [S] "Infinitely differentiable data for the nonlinear Schrödinger equation on the circle: invariant tori of full dimension and an invariant measure on $`C^\infty(𝕋)`$", `../p138/NOTE-SMOOTH-DATA.md`. The results in Section D.1 can be read without these notes. The proofs are written for a reader who has [L] at hand; the few places which are taken from [K], [P] and [S] are quoted exactly.

## D.0 Summary

In [L] we have shown for the equation $`\mathrm iu_t=-u_{xx}+f(|u|^2)u`$, $`0<x<\pi`$, with the boundary conditions $`u(t,0)=u(t,\pi)=0`$ and a real polynomial $`f`$ with $`f(0)=0`$, $`f'(0)\ne0`$, that most small initial data lie on invariant tori of full dimension. There the sine coefficients $`q_j`$ of the data are independent and uniformly distributed in annuli $`\frac12a_j\le|q_j|^2\le a_j`$, $`a_j=Aj^{-M}`$. Here we treat

* Gaussian coefficients (then $`|q_j|^2`$ has no positive lower bound), and variances $`A\exp(-ℒ(\log j))`$ with convex functions $`ℒ`$ as in [S]; if $`ℒ'(t)\to\infty`$, the data are infinitely differentiable (Theorem D1);
* the invariant measure: there is an invariant probability measure which is absolutely continuous with respect to such a Gaussian measure, with a density $`\le1+o(1)`$ for $`A\to0`$ (Theorem D2; the data are small).

These are the analogues of the results of [K, Section 13], [P] and [S] for the circle. The proof of Theorem D1 consists of a list of changes in [L]. The proof of Theorem D2 follows the idea of [P], but one step is different: in [L] the systems with finitely many modes are not truncations of the equation in the original variables, but truncations of its normal form (the first transformation does not preserve the set of the modes $`j\le N`$). Therefore Liouville's theorem is applied in the variables of the normal form, and we need that the first transformation nearly preserves the Gaussian measure.

## D.1 Results

*The equation and the flow.* We consider (1.1). For $`\sigma\ge1`$ let $`H^\sigma`$ be the space of the functions $`u=\sqrt2\sum_{j\ge1}q_j\sin jx`$ with $`\|u\|_{H^\sigma}^2=\sum_jj^{2\sigma}|q_j|^2<\infty`$, as in (1.2); these are the functions on $`(0,\pi)`$ whose odd $`2\pi`$-periodic extension belongs to $`H^\sigma(ℝ/2\piℤ)`$. Let $`C^\infty_{\rm odd}=\bigcap_\sigma H^\sigma`$; it consists of the functions $`u\in C^\infty([0,\pi])`$ all of whose derivatives of even order vanish at $`0`$ and at $`\pi`$. There is $`r_0=r_0(f)\in(0,\frac12)`$ such that for every $`\varphi`$ in $`ℬ=\{\varphi\in H^1:\|\varphi\|_{H^1}<r_0\}`$ the solution of (1.1) with $`u(0)=\varphi`$ exists for all times and satisfies $`\|u(t)\|_{H^1}\le2r_0`$ (this is proved in [P, Section 4.1] for the circle, and the odd functions form an invariant subspace). Let $`𝒳\subset H^1`$ be the union of the orbits of these solutions, and let $`\Phi_t\varphi`$, $`\varphi\in𝒳`$, $`t\inℝ`$, be the solution with the initial value $`\varphi`$. $`𝒳`$ is open, the maps $`\Phi_t`$ are homeomorphisms of $`𝒳`$, and $`\Phi_t`$ maps $`𝒳\cap H^\sigma`$ onto itself for every $`\sigma\ge1`$.

*The variances.* Let $`M_0=10^{15}`$, and let $`ℒ:[0,\infty)\to[0,\infty)`$ be a convex function with $`ℒ(0)=0`$ and

```math
M_0\leℒ'(t)\le C_*(1+t)^{\alpha_*}\qquad\text{for almost all }t\ge0, \qquad(D.1)
```

with numbers $`C_*\ge M_0`$, $`\alpha_*\in[0,1)`$. $`ℒ`$ is continuous at $`0`$, since $`0\leℒ(t)\le tℒ(1)`$ for $`t\le1`$; so $`ℒ(t)=\int_0^tℒ'(t')dt'`$. For $`0<A\le1`$ let

```math
\bar a_j=A\exp\bigl(-ℒ(\log j)\bigr),\qquad j\ge1. \qquad(D.2)
```

Let $`M_\infty=\lim_{t\to\infty}ℒ'(t)\in[M_0,\infty]`$ and $`ℋ=\bigcap_{\sigma<(M_\infty-1)/2}H^\sigma`$; so $`ℋ=C^\infty_{\rm odd}`$, if $`M_\infty=\infty`$. As in [S, (S.3)] $`\sum_jj^{2\sigma}\bar a_j<\infty`$ for all $`\sigma<\frac{M_\infty-1}2`$. The simplest case is $`ℒ(t)=Mt`$, $`M\ge M_0`$, where $`\bar a_j=Aj^{-M}`$. Other examples are $`\bar a_j=Aj^{-M_0-\log\log\log(j+16)}`$, and $`ℒ'(t)=M_0(1+t)^{\alpha_*}`$ with $`0<\alpha_*<1`$, where $`\bar a_j`$ decreases like $`\exp(-c(\log j)^{1+\alpha_*})`$; in the last two cases $`M_\infty=\infty`$ (see [S, Section S.1]).

*The Gaussian measure.* Let $`\gamma_j`$, $`j\ge1`$, be independent standard complex Gaussian variables ($`𝐄\gamma_j=𝐄\gamma_j^2=0`$, $`𝐄|\gamma_j|^2=1`$), and let $`\rho_A`$ be the distribution of the random function

```math
\varphi(x)=\sqrt2\sum_{j\ge1}\bar a_j^{1/2}\gamma_j\sin jx. \qquad(D.3)
```

It is a Gaussian measure with $`\rho_A(ℋ)=1`$.

**Theorem D1.** *Let $`f`$ be as in (1.1), $`C_*\ge M_0`$, $`0\le\alpha_*<1`$. There is $`A_1=A_1(f,C_*,\alpha_*)>0`$ with the following property. Let $`ℒ`$ be a convex function with $`ℒ(0)=0`$ and (D.1), and let $`0<A\le A_1`$. For a random initial value $`\varphi\inℋ`$ with the coefficients $`q_j(0)`$ we consider the following assertions.*

*(a) There are $`\widehat\omega\inℝ^{ℕ}`$ with (1.4), $`𝗑\in𝕋^{ℕ}`$, and an injective map $`𝒦:𝕋^{ℕ}\toℋ`$, continuous into $`H^\sigma`$ for every $`\sigma<\frac{M_\infty-1}2`$, such that $`t\mapsto𝒦(\theta+t\widehat\omega)`$, $`t\inℝ`$, is a solution of (1.1) for every $`\theta\in𝕋^{ℕ}`$, and $`𝒦(𝗑)=\varphi`$.*

*(b) $`\bigl||𝒦_j(\theta)|^2-|q_j(0)|^2\bigr|\le5A^{1/2}|q_j(0)|^2`$ for all $`j\ge1`$, $`\theta\in𝕋^{ℕ}`$, and $`𝒦_j(\theta)=v_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))`$ with numbers $`v_j>0`$ and continuous functions $`g_j`$ on $`𝕋^{ℕ}`$, $`|g_j|\le A^{1/2}`$.*

*(c) There is $`\omega_*\inℝ`$, $`|\omega_*|\le A^{1/4}`$, with $`|\widehat\omega_j-j^2-\omega_*|\le2A^{1/25}/j`$ for all $`j\ge1`$.*

*Then:*

*(i) If $`\varphi=\sqrt2\sum_j\bar a_j^{1/2}\zeta_j\sin jx`$, where the $`\zeta_j`$ are independent and uniformly distributed on the annulus $`\frac12\le|\zeta|^2\le1`$, then (a), (b), (c) are true with probability at least $`1-A^{1/1000}`$.*

*(ii) If $`\varphi`$ is the Gaussian random function (D.3), then (a), (b), (c) are true with probability at least $`1-A^{10^{-6}}`$. For fixed $`ℒ`$ and almost all $`(\gamma_j)`$ they are true for all $`A=2^{-l}`$, $`l\ge l_0((\gamma_j))`$.*

As in Theorem 1 it follows that the solution with the initial value $`\varphi`$ is almost periodic with values in $`H^\sigma`$, $`\sigma<\frac{M_\infty-1}2`$, that its orbit is dense in $`𝒦(𝕋^{ℕ})`$, and that its norms $`\|u(t)\|_{H^\sigma}`$ change at most by the factor $`1+3A^{1/2}`$. If $`M_\infty=\infty`$, the tori are compact subsets of $`C^\infty_{\rm odd}`$.

**Theorem D2.** *Let $`f`$ and $`ℒ`$ be as in Theorem D1. There is $`A_2=A_2(f,C_*,\alpha_*)>0`$ such that for $`0<A\le A_2`$ there is a Borel probability measure $`\mu_A`$ on $`ℋ`$ with the following properties.*

*(a) $`\mu_A(𝒳)=1`$, and $`\mu_A`$ is invariant under the flow of (1.1): $`(\Phi_t)_*\mu_A=\mu_A`$ for all $`t\inℝ`$.*

*(b) $`\mu_A=h_A\rho_A`$ with $`0\le h_A\le1+A^{10^{-7}}`$, and $`\sup_B|\mu_A(B)-\rho_A(B)|\le A^{10^{-7}}`$ (supremum over all Borel sets).*

*(c) $`\mu_A`$ can be chosen such that, in addition, $`\mu_A`$-almost every $`\varphi`$ lies on an invariant torus $`𝒦(𝕋^{ℕ})`$ as in Theorem D1(a). The ergodic components of $`\mu_A`$ are then the images of the Haar measure of $`𝕋^{ℕ}`$ under these maps $`𝒦`$.*

*(d) $`\sup_{t\inℝ}\sup_B\bigl|\rho_A(\{\varphi\inℬ:\Phi_t\varphi\in B\})-\rho_A(B)\bigr|\le A^{10^{-7}}`$.*

*So for $`M_\infty=\infty`$ the equation (1.1) has an invariant probability measure on the space $`C^\infty_{\rm odd}`$ of smooth functions, which is absolutely continuous with respect to a Gaussian measure on this space.*

*Comments.* 1. *Not trivial.* Sets of $`\rho_A`$-measure $`0`$ have $`\mu_A`$-measure $`0`$. So $`\mu_A`$ gives the measure $`0`$ to every single torus (on which $`\sum_j|q_j|^2`$ is constant), and to the set of all trigonometric polynomials. For different $`A`$ the measures $`\rho_A`$, and hence the measures $`\mu_A`$, are mutually singular, by the law of large numbers for $`|q_j|^2/\bar a_j`$.

2. *Relation to the periodic problem.* The odd extensions of the functions (D.3) form a set of measure $`0`$ for the Gaussian measures on the circle in [P] and [S]. So neither of the results contains the other one. By odd extension $`\mu_A`$ gives also an invariant measure for the periodic problem, which is carried by odd functions.

3. *The cubic equation.* For $`f(y)=by`$ the equation is integrable. The results are of interest for the other polynomials.

## D.2 The function $`ℒ`$ and the numbers

In this addendum $`\epsilon=10^{-5}`$, and $`M_0=10^{15}`$. As in [S, Section S.2] we get from (D.1) for $`w\ge w'\ge1`$

```math
M_0\log\frac w{w'}\leℒ(\log w)-ℒ(\log w')\le C_*(1+\log w)^{\alpha_*}\log\frac w{w'}. \qquad(D.4)
```

For $`x\ge0`$ let $`\Gamma(x)=ℒ^{-1}(x\log2)/\log2`$; then $`\bar a_j\ge2^{-x}A`$ if and only if $`j\le2^{\Gamma(x)}`$. $`\Gamma`$ is concave and increasing, $`\Gamma(0)=0`$, hence for $`x,y\ge0`$, $`0\le c\le1`$

```math
\Gamma(x)\le\frac x{M_0},\qquad\Gamma(x+y)\le\Gamma(x)+\Gamma(y),\qquad\Gamma(cx)\ge c\,\Gamma(x), \qquad(D.5)
```

and as $`ℒ(t)\le C_*(1+t)^{1+\alpha_*}`$, $`2^{\Gamma(x)}\ge\exp\bigl((x\log2/C_*)^{1/(1+\alpha_*)}-1\bigr)`$. Moreover $`\Gamma'(x)=1/ℒ'(\Gamma(x)\log2)`$ for almost all $`x`$, and $`\Gamma(x)\log2\le x`$; so

```math
\Gamma'(x)\ge\frac1{C_*(1+x)^{\alpha_*}}\qquad\text{for almost all }x\ge0. \qquad(D.6)
```

*Numbers.* $`q,\mu,g,m_0,m_n,\Delta_n,\chi_n,Y_n,\delta_n,\sigma_n,Q_n`$ and the functions (5.3) are as in Section 5.1. "$`m_0`$ large" means $`m_0\ge m_*(f,C_*,\alpha_*)`$. The numbers $`K_n=2^{m_n/(2M)}`$ are replaced by $`K_n=2^{\frac12\Gamma(m_n)}`$. Let $`𝖬_n=C_*(1+\log Y_n)^{\alpha_*}`$ $`(n\ge0)`$; by (D.1) $`ℒ'\le𝖬_n`$ almost everywhere on $`[0,\log Y_n]`$. (The number $`𝖬_0`$ is not $`M_0`$.) The active modes are defined by $`\bar a_j`$, not by $`a_j`$:

```math
𝒜_n=\{j:\bar a_j\ge2^{-0.99m_n}\},\qquad𝒜_n'=\{j:\bar a_j\ge2^{-0.995m_n}\}
```

(as subsets of $`ℕ_N`$, if $`N`$ is finite), and $`𝗐_n,𝗐_n'`$ are the smallest $`j\inℕ`$ with $`\bar a_j<2^{-0.99m_n}`$, $`\bar a_j<2^{-0.995m_n}`$, respectively.

**Lemma D.1.** *Let $`m_0`$ be large, $`\gamma=\frac1{25}`$. For all $`n\ge0`$:*

*(a) $`K_n\le2^{m_n/(2M_0)}`$, $`K_{n+1}\ge m_{n+1}/\delta_n`$, and $`(𝖬_n/\delta_n)^{𝖬_n}\le\Upsilon_n`$.*

*(b) $`K_{n+1}/𝗐_n\le2^{(m_0+4)/M_0}`$ and $`A^\gamma K_{n+1}/𝗐_n\le A^{\gamma/2}`$. (This is (6.10).)*

*(c) If $`𝗐_n<32K_{n+1}`$, then $`A^\gamma K_{n+1}\le A^{\gamma/2}`$.*

*(d) If $`𝒜_n\neq\emptyset`$, then $`𝗐_n'\ge4𝗐_n`$. (This is (7.1).)*

*Proof.* (a)–(c) are proved in [S, Lemma S.1]; the numbers $`m_n,\delta_n,Y_n`$, (5.1), $`K_n`$ and $`𝗐_n`$ are the same there. (There the last inequality in (a) is stated with $`2^{10^{-5}m_n}`$ in place of $`\Upsilon_n=2^{10^{-6}m_n}`$. As $`\log_2`$ of the left hand side is at most $`C(1+m_n)^{\alpha_*}(1+\log m_n)`$, $`C=C(C_*,\alpha_*)`$, it is true with every positive constant in the exponent, if $`m_0`$ is large.)

(d) Let $`y=0.99m_n+\log_2A`$. $`𝒜_n\ne\emptyset`$ means $`\bar a_1=A\ge2^{-0.99m_n}`$, i.e. $`y\ge0`$. Then $`𝗐_n\le2^{\Gamma(y)}+1\le2\cdot2^{\Gamma(y)}`$ and $`𝗐_n'>2^{\Gamma(y+0.005m_n)}`$. By (D.6) and $`y+0.005m_n\le m_n`$ we have $`\Gamma(y+0.005m_n)-\Gamma(y)\ge0.005m_n/(C_*(1+m_n)^{\alpha_*})\ge3`$ for $`m_0`$ large, because $`\alpha_*<1`$. ∎

## D.3 The Gaussian law as a mixture, and the first transformation

*Mixture.* As in [K, Section 13.1] we write

```math
\gamma_j=s_j^{1/2}\zeta_j,\qquad q_j(0)=\bar a_j^{1/2}\gamma_j=a_j^{1/2}\zeta_j,\qquad a_j:=s_j\bar a_j, \qquad(D.7)
```

where the $`\zeta_j`$ are independent and uniformly distributed on the annulus $`\frac12\le|\zeta|^2\le1`$, the $`s_j>0`$ are independent and identically distributed, and the sequences $`(s_j)`$ and $`(\zeta_j)`$ are independent. (If $`S`$ has the density $`xe^{-x}`$ and $`U`$ is uniformly distributed in $`(0,1)`$ and independent of $`S`$, then $`SU`$ has the density $`e^{-t}`$ of $`|\gamma_j|^2`$; put $`s_j=2^{-i}S`$ for $`2^{-i-1}<U\le2^{-i}`$.) As $`|\gamma_j|^2\le s_j\le2|\gamma_j|^2`$, we have for $`x,y>0`$

```math
𝐏(s_j< x)\le x,\qquad𝐏(s_j>y)\le e^{1-y/2},\qquad𝐄s_j\le2,\qquad𝐄s_j^{-1/2}\le2. \qquad(D.8)
```

(The letter $`s`$ with an index is always this sequence; the exponent $`s=\frac1{10}`$ of the quasi-norms occurs only in Section D.4, in (D.12), in Lemma 5.3 and in the changes of Sections 6.6 and 8.) For a sequence $`(s_j)`$ of positive numbers let

```math
\tau_j=\frac{A^{1/2}}j\sum_{d\inℤ,\ d\ne-j}\langle d\rangle^{-10}\Bigl[1+2\Bigl(\frac{s_{|j+d|}}{s_j}\Bigr)^{1/2}\Bigr]\qquad(j\ge1). \qquad(D.9)
```

We shall use sequences with the following properties:

```math
\begin{aligned}&\text{(G1)}\quad A^\epsilon j^{-1.1}\le s_j\le A^{-\epsilon}j^{0.1}\ \ (j\ge1),\qquad\text{(G2)}\quad\sum_{j\le Y}\tau_j\le A^{1/3}\log(eY)\ \ (Y\ge1),\\&\text{(G3)}\quad\sum_jj^{2\sigma}\bar a_js_j<\infty\ \ \Bigl(\sigma<\frac{M_\infty-1}2\Bigr).\end{aligned}
```

(G1) implies, since $`|j+d|\le2j\langle d\rangle`$, that $`\tau_j\le CA^{1/2-\epsilon}j^{-0.4}`$, and

```math
\tau_j\le A^{1/3}j^{-0.4},\qquad A^\epsilon j^{-1.1}\bar a_j\le a_j\le A^{-\epsilon}j^{0.1}\bar a_j,\qquad a_j\le A^{1-\epsilon}j^{-M_0+0.1}. \qquad(D.10)
```

**Lemma D.2.** *For small $`A`$ the random sequence $`(s_j)`$ in (D.7) has the properties (G1), (G2), (G3) with probability at least $`1-A^{\epsilon/2}`$. The constant sequence $`s_j=1`$ has these properties for small $`A`$.*

*Proof.* The second assertion is clear, since then $`\tau_j\le CA^{1/2}/j`$. The proof of the first one is the proof of [K, Lemma 13.1]. (G1) is violated with probability at most $`\sum_j(A^\epsilon j^{-1.1}+e^{1-A^{-\epsilon}j^{0.1}/2})\le CA^\epsilon`$. (G3) is true with probability $`1`$, because $`𝐄s_j\le2`$. For (G2) let $`s_j^*=\max(s_j,A^\epsilon j^{-1.1})`$; then $`𝐄(s_j^*)^{-1}\le C\log(ej/A)`$. For fixed $`d`$ let $`\eta_j=(s_{|j+d|}/s_j^*)^{1/2}`$, if $`|j+d|\notin\{0,j\}`$, and $`\eta_j=1`$ otherwise. By independence $`𝐄\eta_j\le2\sqrt2`$ and $`𝐄\eta_j^2\le C\log(ej/A)`$. $`\eta_j`$ and $`\eta_{j'}`$ are independent, if $`\{j,|j+d|\}\cap\{j',|j'+d|\}=\emptyset`$; for given $`j`$ this is wrong for at most five numbers $`j'`$, namely for $`j'\in\{j,|j+d|,j-d,-j-d,-j-2d\}`$. Hence for an integer $`\beta\ge0`$ the variance of $`\sum_{2^\beta\le j<2^{\beta+1}}\eta_j/j`$ is at most $`C2^{-\beta}(\beta+\log\frac eA)`$, and its expectation is at most $`C`$. The same is true for the sums $`T_\beta`$ of these variables over $`d`$ with the weights $`\langle d\rangle^{-10}`$. By Chebyshev's inequality $`T_\beta\le C+A^{-1/10}`$ for all $`\beta`$ with probability at least $`1-A^{1/6}`$, and then $`\sum_{j\le Y}\tau_j\le A^{1/2}\sum_{\beta\le\log_2Y}(C+2T_\beta)\le A^{1/3}\log(eY)`$. ∎

*Reduction.* From now on let $`s=(s_j)`$ be a fixed sequence with (G1)–(G3), and $`a_j=s_j\bar a_j`$. It suffices to prove:

*(R) For $`A\le A_*(f,C_*,\alpha_*)`$ (independent of $`s`$) the assertions (a)–(c) of Theorem D1 hold for $`q_j(0)=a_j^{1/2}\zeta_j`$ with probability at least $`1-A^{0.0015}`$ with respect to the distribution of $`(\zeta_j)`$.*

Theorem D1(i) is the case $`s_j=1`$. Theorem D1(ii) follows from (R), Lemma D.2 and Fubini's theorem, since $`A^{\epsilon/2}+A^{0.0015}\le A^{10^{-6}}`$; the set of the initial values for which (a)–(c) are true is an analytic set, hence measurable with respect to the completion of every Borel probability measure (this is shown in [K, Section 13.1]; replace $`ℤ`$ by $`ℕ`$, and form the space $`\bigcap_\sigma C(𝕋^{ℕ},H^\sigma)`$ with all $`\sigma<\frac{M_\infty-1}2`$). The statement on $`A=2^{-l}`$ follows from the lemma of Borel and Cantelli.

*The first transformation.* For $`c>0`$ let $`𝔻^{(c)}`$ be the set of the complex odd points $`(u,\bar u)`$ (i.e. $`X_{(-n,\pm)}=-X_{(n,\pm)}`$ for all $`n`$, so $`X_{(0,\pm)}=0`$) with $`|X_{(\pm j,\cdot)}|\le c\,(\frac12a_j)^{1/2}`$ for all $`j\ge1`$. In the coordinates (2.1) this means $`|q_j|,|\bar q_j|\le c\,a_j^{1/2}`$ (where $`q_j`$ and $`\bar q_j`$ are treated as independent variables). The following lemma replaces Lemma 3.10 for the given point.

**Lemma D.3.** *Let (G1) be true, $`A\le A_*(f,C_*,\alpha_*)`$ and $`|m|<1`$. $`\Xi`$ and $`\Xi^{-1}`$ are defined and holomorphic on $`𝔻^{(5)}`$ with values in $`𝔻^{(6)}`$, and*

```math
|q_j\circ\Xi^{\pm1}-q_j|\le A^{1/3}\tau_j\,a_j^{1/2},\quad|\bar q_j\circ\Xi^{\pm1}-\bar q_j|\le A^{1/3}\tau_j\,a_j^{1/2}\qquad\text{on }𝔻^{(5)}\quad(j\ge1).
```

*For $`|m|\le\frac12`$ the function which these transformations add to $`\theta_*`$ is bounded there by $`A^{3/2}`$. The successive flows which make up $`\Xi`$ and $`\Xi^{-1}`$ stay in $`𝔻^{(6)}`$, if they start in $`𝔻^{(5)}`$. All this remains true, with the same constants, if some monomials are omitted in the generating functions, in such a way that they remain invariant under $`𝖲`$.*

*Proof.* We follow [K, Section 13.2] and [S, Lemma S.2]. Let $`M'=M_0-0.1`$, $`\varpi=2A^{(1-\epsilon)/2}`$. By (D.10) $`𝔻^{(5)}\subset𝔻_{M',2\varpi}`$ and $`𝔻^{(6)}\subset𝔻_{M',3\varpi}`$. So the statement on $`\theta_*`$, the holomorphy and the convergence are contained in Lemma 3.10, as $`C'\varpi^4\rho^{-2}\le A^{3/2}`$. For the estimate of the displacement we repeat the proof of Lemma 3.10 on $`𝔻^{(6)}`$. Let $`F`$ be one of the generating functions, $`\lambda=𝔫+\varkappa`$ a monomial of $`F`$, $`|\lambda|=r\ge4`$, $`n`$ the mode of $`𝔫`$, $`|n|=j\ge1`$.

*(A) Terms with $`k_n(\lambda)\ne0`$.* Let $`𝔠`$ be a letter of $`\varkappa`$ whose mode $`c`$ has the largest absolute value, and let $`𝔬_1,\dots,𝔬_{r-2}`$ be the other letters of $`\varkappa`$. By (2.5) $`𝔠`$ is determined by $`𝔫`$ and the $`𝔬_i`$, and $`c=\pm n+d`$, where $`d`$ is a sum of the modes $`o_i`$ of the $`𝔬_i`$ with signs. If $`c=0`$, the term vanishes at odd points; let $`c\ne0`$. As $`|n|\le|c|+\sum_i|o_i|`$ and $`|o_i|\le|c|`$, [S, Lemma S.3] gives

```math
\Bigl(\frac{\bar a_{|c|}}{\bar a_j}\Bigr)^{1/2}\le C^r\prod_{i=1}^{r-2}\langle o_i\rangle^{M_0/8},\qquad C=C(C_*,\alpha_*). \qquad(D.11)
```

So on $`𝔻^{(6)}`$

```math
|X_{𝔠}|\le6(\tfrac12a_{|c|})^{1/2}\le6C^r\Bigl(\frac{s_{|\pm n+d|}}{s_j}\Bigr)^{1/2}(\tfrac12a_j)^{1/2}\prod_i\langle o_i\rangle^{M_0/8},\qquad|X_{𝔬_i}|\le3\varpi\langle o_i\rangle^{-M'/2}.
```

As $`\frac12M'-\frac18M_0\ge\frac14M_0`$ and $`\langle d\rangle\le r\prod_i\langle o_i\rangle`$, the sum of $`\prod_i|X_{𝔬_i}|\langle o_i\rangle^{M_0/8}`$ over all $`(𝔬_i)`$ with a given $`d`$ is at most $`r^{10}\langle d\rangle^{-10}\prod_i\sum_{𝔬_i}3\varpi\langle o_i\rangle^{10-M_0/4}\le r^{10}\langle d\rangle^{-10}(C\varpi)^{r-2}`$. For $`n=\pm j`$ the numbers $`|n+d|,|-n+d|`$ are $`|j+d|,|j-d|`$. The at most $`r-1`$ positions of $`𝔠`$ are contained in $`C^r`$. Hence

```math
\sum_\varkappa|X^\varkappa|\le C^r(C\varpi)^{r-2}(\tfrac12a_j)^{1/2}\sum_{d\ne-j}2\langle d\rangle^{-10}\Bigl(\frac{s_{|j+d|}}{s_j}\Bigr)^{1/2}.
```

The factors $`N_i^{-1}𝟏_{\{j<2N_i\}}`$ for the functions of Step 2, $`2/j`$ for the symbolic sweeps, and $`8/j`$ for $`F_{(1)}`$ and good $`\lambda`$ are the same as in the proof of Lemma 3.10, and for bad $`\lambda`$ all letters of $`\varkappa`$ have modes $`\ge\frac12j`$; as we have used only the exponent $`10-\frac14M_0`$ in the sum over $`𝔬_1`$, this gives an additional factor $`C/j`$.

*(B) Terms with $`k_n(\lambda)=0`$.* Then $`\varkappa=\bar{𝔫}+\varkappa'`$, $`|X_{\bar{𝔫}}|\le6(\frac12a_j)^{1/2}`$, and the estimate of the sum over $`\varkappa'`$, with a factor $`C/j`$, is the one in the proof of Lemma 3.10.

Together the sum over all generating functions of the suprema of $`|\partial_{X_{\bar{𝔫}}}F|`$ on $`𝔻^{(6)}`$ is at most $`C(f,C_*,\alpha_*)\varpi^2A^{-1/2}\tau_j(\frac12a_j)^{1/2}\le A^{1/3}\tau_j(\frac12a_j)^{1/2}`$, since $`\varpi^2=4A^{1-\epsilon}`$. The flows map odd points to odd points. As $`A^{1/3}\tau_j\le1`$, they stay in $`𝔻^{(6)}`$, if they start in $`𝔻^{(5)}`$, and the estimate follows. Only absolute values of coefficients have been used, so monomials can be omitted. ∎

## D.4 Proof of Theorem D1: the changes in Sections 5–10

Sections 2–4 do not depend on the numbers $`a_j`$. We need the constant in Lemma 4.6(b) explicitly: in its proof $`C_R`$ occurs only through the factor $`r^{sC_R}\le(C_R/\delta)^{sC_R}e^{s\delta r}`$, so for $`C_R\ge1`$

```math
[\![F]\!]^\sim_\sigma\le C\,(C_R/\delta)^{sC_R}\,C_L^s\,[\![F]\!]_{\sigma+\delta}\qquad\text{with an absolute constant }C. \qquad(D.12)
```

From now on $`a_j=s_j\bar a_j`$ with the sequence $`s`$ of the assertion (R). In Sections 5–10 the numbers $`a_j`$ are replaced by these numbers, except in the definitions of $`𝒜_n,𝒜_n'`$ (see Section D.2). *At all places where only an upper bound for $`a_j`$ is used, $`Aj^{-M}`$ is replaced by $`A^{1-\epsilon}j^{-M_0+0.1}`$, see (D.10).* Constants $`C(f,M)`$ become constants $`C(f,C_*,\alpha_*)`$. All other changes are listed below; the numbers of the lemmas are those of [L]. All constants are independent of $`N`$ and of the sequence $`s`$, for which only (G1)–(G3) are used. The numbers $`a_j`$ need not be monotone in $`j`$, and $`\Lambda_n^{\rm c}`$ need not be an interval. In [L] the order of the $`a_j`$ is used only in Lemma 5.3, Lemma 6.5, Section 6.6 and Lemma 9.1, which are changed below, and for the sets $`𝒜_n,𝒜_n'`$, which are defined by $`\bar a_j`$. At the places which are not mentioned nothing has to be changed. In particular the $`a_j`$ or $`K_n`$ occur also in the properties of the polar units (Section 5.4), after (6.5), in the proof of Lemma 6.4(b), in the assumptions (i), (ii) in the proof of Lemma 8.1, in the first and in the last sentence of the proof of Lemma 9.1(a), at the beginning of the proof of Lemma 9.3, and in the definition of $`n_N`$ in Section 9.2. There only the definition of $`\Lambda_n^{\rm c}`$, (5.4), (5.6), (D.10), $`(a_j^-,a_j^+)\subset(\frac14a_j,2a_j)`$, $`\bar a_j>0`$ and $`K_{n+1}\le2^{m_{n+1}/(2M_0)}`$ are used; $`n_N`$ may depend on $`N`$ and $`ℒ`$. (In the proof of Lemma 6.4(b) $`\sum_{j\in\Lambda_{n,+}^{\rm f}}2.2a_j\le C2^{-(1.01+g)m_n}`$ by the definition of $`\Lambda_n^{\rm c}`$.)

**Section 5.2.** If $`j\in𝒜_n'`$, then $`\bar a_j\ge2^{-0.995m_n}`$, hence $`j\le2^{m_n/M_0}`$. By (5.1) $`A^{-\epsilon}\le2^{\epsilon(0.99m_0+3)}`$. So for $`m_0`$ large (D.10) gives

```math
\begin{gathered}a_j\ge2^{-0.99002m_n}\ (j\in𝒜_n),\quad a_j\ge2^{-0.99502m_n}\ (j\in𝒜_n'),\\ a_j\le2^{-0.98999m_n}\ (j\notin𝒜_n,\ j\le Y_{n+1}),\quad a_j\le2^{-0.98999m_0}\ (j\ge1).\end{gathered} \qquad(D.13)
```

$`𝒜_0=\emptyset`$, because $`\bar a_j\le A<2^{-0.99m_0}`$. (5.4) remains true with $`M_0`$ in place of $`M`$: $`j^{M_0-0.1-q}\le2^{1.0101m_n}`$ for $`j\in\Lambda_n^{\rm c}`$. $`𝒜_n\subset\Lambda_n^{\rm c}`$ follows from (D.13). In the proof of (5.6) $`a_i/p_{n',i}\le2^{0.1m_{n'}}i^{-M_0+0.1+q/2}\le i^{-M_0/2}`$ for $`i>Y_{n'}`$.

**Section 5.3.** Let $`a_j^-=\frac12(1-\tau_j)a_j`$, $`a_j^+=(1+\tau_j)a_j`$ with $`\tau_j`$ from (D.9), $`\tau_j\le A^{1/3}`$. $`𝗆(v)\le CA^{1-\epsilon}`$. The second part of (5.7) holds for $`j\in𝒜_n'`$ by (D.13). (5.8), (5.9) and Lemma 5.1 use only the definition of $`\Lambda_n^{\rm c}`$, (5.4), (5.6) and $`(a_j^-,a_j^+)\subset(\frac14a_j,2a_j)`$.

**Section 5.4.** In the proof of Lemma 5.2 $`M`$ is replaced by $`M_0`$. *Lemma 5.3 is replaced by the following statement:* $`[\![F]\!]^{\rm a}_{n,\sigma}\le C(𝖬_n/\delta)^{s𝖬_n}\,2^{s(2g+3\epsilon)m_n}[\![F]\!]_{n,\sigma+\delta}`$ for $`0\le\sigma<\sigma+\delta\le1`$. We verify (4.10) for $`R_j=𝔲^{\rm a}_{n,j}/𝔲_{n,j}`$ with $`C_L=A^{-2\epsilon}Y_n^2\,2^{2gm_n}\le2^{(2g+3\epsilon)m_n}`$, $`C_R=𝖬_n`$, and apply (D.12). Let $`j,j'\in\Lambda_n`$, $`w=|j|`$, $`w'=|j'|\ge w/r`$, $`r\ge2`$. By (D.4), (G1) and $`w,w'\le Y_n`$

```math
\frac{\bar a_{w'}}{\bar a_w}\le r^{𝖬_n},\qquad\frac{\bar a_{w'}}{\bar a_w}\le\Bigl(\frac{w'}w\Bigr)^{-M_0}\text{ if }w'\ge w,\qquad\frac{s_{w'}}{s_w}\le A^{-2\epsilon}Y_n^2. \qquad(D.14)
```

If $`j\in\Lambda_n^{\rm c}`$, then $`R_j=1\ge R_{j'}`$. Let $`j\in\Lambda_n^{\rm f}`$, so $`R_j=a_w/(100u_n(w))`$. If $`j'\in\Lambda_n^{\rm f}`$, then $`R_{j'}/R_j=\frac{a_{w'}}{a_w}\cdot\frac{u_n(w)}{u_n(w')}`$, and the second quotient is $`\le1`$ for $`w'\le w`$ and $`\le(w'/w)^q`$ for $`w'\ge w`$; so $`R_{j'}\le A^{-2\epsilon}Y_n^2r^{𝖬_n}R_j`$. If $`j'\in\Lambda_n^{\rm c}`$, then $`R_{j'}=1`$, and by the definition of $`\Lambda_n^{\rm c}`$, $`u_n(w)\le2^{-1.01m_n}`$, (D.14) and (5.4)

```math
R_j\ge\tfrac1{100}2^{1.01m_n}\,\frac{a_w}{a_{w'}}\,2^{-(1.01+g)m_n}w'^{-q}\ge A^{2\epsilon}Y_n^{-2}2^{-2gm_n}r^{-𝖬_n}.
```

(By (5.4) $`\frac1{100}w'^{-q}\ge\frac1{100}2^{-2\cdot10^{-7}m_n}\ge2^{-gm_n}`$ for $`m_0`$ large.)

The other assumptions of Lemma 4.6(b) are verified as in [L]. The lemma is used only with $`\delta=\delta_n`$; then the factor $`(𝖬_n/\delta_n)^{s𝖬_n}`$ is at most $`\Upsilon_n^s`$ by Lemma D.1(a), i.e. it is one of the harmless factors in (5.2).

**Sections 5.5, 5.6.** (5.12), (5.13), Lemma 5.4 and Lemma 5.5 do not change. In Lemma 5.6 we have $`\alpha(𝔫)\lesssim2^{-0.494995m_0}`$ for all letters, and $`\alpha(𝔫)\lesssim2^{-0.494995x^-}`$ for the $`\kappa`$-letters in part (b), by (D.13). So in the bounds $`0.495,0.99,1.98,2.97`$ are replaced by $`0.494995,0.98999,1.97998,2.96997`$.

* (a): the bounds are $`2^{-1.97998x}`$ and $`2^{-2.96997x+1.0102002x}=2^{-1.9597698x}`$; both are smaller than $`2^{-1.95x}`$.
* (b), $`|\kappa|\ge6`$, $`e=\emptyset`$: the exponent is at most $`-2.96997x^-+1.0102002x\le-1.9568x+3`$, or $`-1.97998x^-`$; $`S_*(x)+0.03x\le1.73x`$.
* (b), $`|\kappa|=4`$, $`e=\emptyset`$: the exponent is at most $`-(0.98999m_0+0.9678x)+C`$. For $`m_0\le x\le2m_0`$ $`0.6m_0+1.13x\le0.98999m_0+0.9678x-0.06m_0`$, and for $`2m_0\le x\le2.103m_0`$ $`1.43x\le0.98999m_0+0.9678x-0.01m_0`$.
* (b), $`e\ne\emptyset`$: $`1.97998x^-\ge1.97x-2`$.
* (c): the two further letters give $`2^{-0.98999m_0}`$ in place of $`2^{-0.99m_0}`$, and $`S_V(x)=1.59998x+0.98m_0`$.
* (d): only (5.12) is used.

**Sections 6.1–6.3.** In the proof of Lemma 6.3(a) see the remark on (5.6), and in (b) $`|m|\le CA^{1-\epsilon}+𝔲_{n,*}`$. Nothing else changes; in Section 6.2 the $`a_j`$ do not occur.

**Section 6.4.** (6.10) is Lemma D.1(b). In the proof of Lemma 6.4(a) $`\sum_ib_{n+1,i}\le\sum_i\min(2^{-m_{n+1}},A^{1-\epsilon}i^{-M_0+0.1})\le C2^{-m_{n+1}(1-1.1/M_0)}`$, and $`K_{n+1}\le2^{m_{n+1}/(2M_0)}`$ by Lemma D.1(a).

**Lemma 6.5** is replaced by the following statement: *under the same assumptions*

```math
|\kappa\cdot\Omega^{(n)}(v)|\ge\frac{b^2}{25}A^{2+2\epsilon}\,\kappa\cdot z\ge2\chi_{n+1}.
```

*Proof.* As the mode $`a=a(\kappa)`$ is not active and $`m_n\ge2.1m_0`$, $`\bar a_a<2^{-2.079m_0}`$, and by (5.1) $`\bar a_a/A\le2^{-1.08m_0}`$, so $`a\ge2^{\Gamma(1.08m_0)}`$. By the lower bound for $`2^{\Gamma(x)}`$ in Section D.2 $`a`$ is larger than any given constant $`C(f,C_*,\alpha_*)`$, if $`m_0`$ is large. By (D.4) $`a^{M_0}\le A/\bar a_a\le1/\bar a_a`$. For $`l\ge a`$ we have by (D.10), (D.4)

```math
I_l\le2.2a_l\le2.2A^{-\epsilon}l^{0.1}\Bigl(\frac al\Bigr)^{M_0}\bar a_a\le2.2A^{-\epsilon}a^{0.1}\bar a_a .
```

The mode $`1`$ satisfies $`I_1\ge0.95v_1\ge0.45a_1\ge0.45A^{1+\epsilon}`$. *Now we call a number negligible, if its absolute value is at most $`2^{-0.01m_0}A^{2+2\epsilon}\kappa\cdot z`$ for $`m_0`$ large.* As $`\kappa\cdot z\ge\frac12a^{-4}`$, $`A^{2+2\epsilon}\ge2^{-1.98002m_0-7}`$ and $`A^{-\epsilon}a^{4+3}\bar a_a\le A^{-\epsilon}\bar a_a^{1-7/M_0}\le2^{-2.07m_0}`$, every number $`\le C(f,C_*,\alpha_*)A^{-\epsilon}a^3\bar a_a`$ is negligible; so is every number $`\le C(f,C_*,\alpha_*)A^{3-3\epsilon}\kappa\cdot z`$.

The proof in [L] now applies with the following modifications. The term $`-\frac12\beta\,\kappa\cdot I`$ is negligible. (1) All terms of $`\sum_j\kappa_j\partial_j𝒵`$ except those of the first sum with $`l<a`$ are $`\le C(f)A^{-\epsilon}a^{0.1}\bar a_a`$, and the remaining ones give a number $`\le-\frac{\hat b^2}4I_1^2\,\kappa\cdot z\le-\frac{b^2}{22}A^{2+2\epsilon}\kappa\cdot z`$, up to negligible numbers. (3), (4) The sums are at most $`C(f)A^{3-3\epsilon}\kappa\cdot z`$.

(2) *$`k(\lambda)\ne0`$, and the removed pair is mirrored.* The rest $`\lambda'`$ contains two letters of a mode $`\pm l`$ with $`l\ge\max(1,2a/r)=:w`$, and $`r-4\ge2`$ further letters. For real $`w\ge1`$ let $`\bar a_w=A\exp(-ℒ(\log w))`$. As $`a/w\le r`$, (D.4) and Young's inequality ($`\alpha_*<1`$) give

```math
\log\frac{\bar a_w}{\bar a_a}\le C_*(1+\log a)^{\alpha_*}\log r\le\log a+C(1+\log r)^{1/(1-\alpha_*)}\le\log a+Cr,\qquad C=C(C_*,\alpha_*).
```

So $`\sum_{l\ge w}a_l\le A^{-\epsilon}\sum_{l\ge w}l^{0.1}(w/l)^{M_0}\bar a_w\le CA^{-\epsilon}w^{1.1}\bar a_w\le C^rA^{-\epsilon}a^{2.1}\bar a_a`$. By (5.11) the sum over all these terms is at most $`\sum_{r\ge6}C(f)^rC^r(CA^{1-\epsilon})^{(r-4)/2}A^{-\epsilon}a^{2.1}\bar a_a`$, which is negligible.

The parts $`e_{n'}`$ contribute at most $`2^{-2.2m_0}\kappa\cdot z`$ as in [L], which is negligible, too. Together $`|\kappa\cdot\Omega^{(n)}(v)|\ge\frac{b^2}{25}A^{2+2\epsilon}\kappa\cdot z\ge2^{-1.991m_0}Y_n^{-4}`$, and for $`m_n\ge2.1m_0`$ this is larger than $`2^{1-1.0008m_n}\ge2\chi_{n+1}`$, because $`(1.0008-\frac{12}q)\cdot2.1>2.1>1.991`$. ∎

**Section 6.6.** By the new form of Lemma 5.3 the estimate $`[\![F_n]\!]^{\rm a}_{n,\sigma_n-\delta_n}\le2^{-0.0367m_n}`$ remains true, since $`s(2g+3\epsilon)=2.3\cdot10^{-5}`$. For $`l\in\Lambda_n`$, $`h\in S_n`$ the inequalities $`𝔲_l\ge𝔲_h`$, $`𝔲_n^{\rm a-}\ge𝔲_hh/Y_n`$ are replaced by

```math
𝔲_h\,h^2\le A^{-2\epsilon}Y_n^4\,𝔲_l,\qquad𝔲_h\,h^2\le A^{-2\epsilon}Y_n^4\,𝔲_n^{\rm a-}. \qquad(D.15)
```

*Proof.* If $`l`$ is far, then by (D.4), (G1) and $`h>Y_n\ge|l|`$ $`𝔲_hh^2/𝔲_l=\frac{s_h}{s_{|l|}}\frac{\bar a_h}{\bar a_{|l|}}h^2\le A^{-2\epsilon}h^{2.1}|l|^{1.1}(|l|/h)^{M_0}\le A^{-2\epsilon}|l|^{3.2}`$. For close $`l`$, and for the number $`𝔲_n^-=2^{-1.6m_n}`$, use $`𝔲_l\ge2^{-1.6m_n}`$ and $`a_hh^2\le h^{2.1-M_0}\le Y_n^{-M_0/2}\le2^{-1.6m_n}`$. ∎ The last inequality gives also $`𝔲_h\le2^{-1.01m_n}`$ for $`h\in S_n`$.

So the third and the fourth line of the list of the entries of $`\Delta`$ imply for $`h\in S_n`$, $`1\le l\le N`$ $`|\Delta_{hl}^{\theta I}|\le2A^{-2\epsilon}Y_n^4\varepsilon'/(𝔲_hl)`$ (note $`h^2d_{hl}\ge\frac12l`$ for $`h,l\in S_n`$) and $`|\Delta_{hl}^{\theta\theta}|\le A^{-2\epsilon}Y_n^4\,\varepsilon'𝔲_l/𝔲_h`$. These factors $`A^{-2\epsilon}Y_n^4`$ replace the factors $`Y_n`$ and $`1`$ in the table for all $`h,l`$; the bounds of $`\Delta^{II},\Delta^{I\theta}`$ do not change. At the end we need $`CA^{-2\epsilon}Y_n^52^{2gm_n}\varepsilon'\le2^{-0.3m_n}`$, which is true.

**Section 7.** (7.1) is Lemma D.1(d). In case (3) of the proof of Lemma 7.1 the inequality $`A^\gamma K_{n+1}\le A^{\gamma/2}`$ is Lemma D.1(c). The measure is estimated with (5.7), which holds for $`j\in𝒜_n'`$. Nothing else changes.

**Section 8.** (8.1) remains true: for the $`\kappa`$-letters $`a_j\le2^{-0.98999x^-}`$ by (D.13), in place of $`2^{-0.99x^-}`$; in the first case this gives $`0.494995x^-\le0.5050501x'`$, hence $`G\le10^{-4}x`$, and in the third case $`\alpha(𝔵)\le C2^{-0.494995x^-+0.505x'+10^{-7}x}`$. In the proof of Proposition 8.2 $`\delta_nK_{n+1}\ge m_{n+1}`$ (Lemma D.1(a)) is sufficient, as $`e^{-32s\delta_nK_{n+1}}\le e^{-3.2m_{n+1}}`$. In the proof of Lemma 8.3 the boxes $`B_{n'}(v)`$, $`n'\le n`$, are determined by the $`v_j`$ with $`j\le2^{m_n/(M_0-0.1)}\le Y_n`$.

**Section 9.** In (9.2) there is enough room for the additional factor $`2^{3\epsilon m_n}`$ in Lemma 5.3, and in the second part of (9.2) for a factor $`A^{-2\epsilon}Y_n^4`$. In the proof of Lemma 9.1(a) the inequality $`𝔲_ll\le Y_n𝔲_n^{\rm a-}`$ is replaced by (D.15); the normalized entries with a spectator $`l\in S_n`$ are at most $`A^{-2\epsilon}Y_n^4\varepsilon'l^{-2}`$, those with $`h\in S_n`$, $`l\in\Lambda_n`$ at most $`\varepsilon'`$, and the sums over $`l`$ are at most $`CA^{-2\epsilon}Y_n^4\varepsilon'\le\frac12\tau_n`$ with $`\tau_n`$ from (9.1). (*The numbers $`\tau_n`$ of (9.1) belong to the generations, the numbers $`\tau_j`$ of (D.9) to the modes; the first ones occur only here and in Section D.5.2, where we write $`\tau_{(n)}`$ for them.*) In the proof of Lemma 9.3 $`|m|\le CA^{1-\epsilon}`$. Lemmas 9.2, 9.4 and 9.6 do not change.

*Proposition 9.5* remains true with $`|\epsilon_n(t)|\le N^{-M_0/8}`$ in (a), with $`|𝒦_j(\theta)|\le a_j^{1/2}`$ for $`j>N`$ in (b), and with functions $`\varepsilon_j(L)`$ in (c) which depend only on $`f,ℒ,A,s`$ and $`j`$. Let $`M'=M_0-0.1`$, $`\varpi=2A^{(1-\epsilon)/2}`$. By Lemma 9.2 the points $`𝒯(\theta)`$ satisfy $`|𝒯_j(\theta)|\le1.1a_j^{1/2}`$; so they belong to $`𝔻^{(2)}\subset𝔻_{M',\varpi}`$. In the proof of (a) $`M`$ is replaced by $`M'`$. In the proof of (b) Lemma 3.10 is replaced by Lemma D.3: on $`𝔻^{(5)}`$ the $`q`$-coordinates of $`\zeta=\Xi-\mathrm{id}`$ are bounded by $`A^{1/3}\tau_ja_j^{1/2}`$ and $`|A_\Xi|\le A^{3/2}`$, and by Cauchy's estimate on the complex line through $`X,X'\in𝔻^{(2)}`$ with $`|X_l-X'_l|\le\tau a_l^{1/2}`$ for all $`l`$ the differences are at most $`C\tau`$ times these bounds. As $`v_j^{1/2}\ge\frac12a_j^{1/2}`$, (b) follows. In (c) for $`l>L`$ $`|X_l-X_l'|\le4a_l^{1/2}\le4L^{-M'/4}A^{(1-\epsilon)/2}l^{-M'/4}`$; we apply Lemma 3.10 with $`\frac12M'`$ in place of $`M'`$ as in [L] and divide by $`v_j^{1/2}\ge\frac12a_j^{1/2}>0`$; $`j`$ is fixed.

**Section 10.** $`𝒰=\{\frac12a_j\le|q_j|^2\le a_j\}`$ with the new $`a_j`$. (10.1) follows from Lemma D.3: $`||𝗊_j|^2-|𝐪_j|^2|\le3A^{1/3}\tau_ja_j<\frac12\tau_ja_j`$.

*Lemma 10.1* holds with the factor $`(eY)^{A^{1/4}}`$. In the approximation $`M`$ is replaced by $`M'=M_0-0.1`$, and $`\varpi=2A^{(1-\epsilon)/2}`$. In the estimates we use Lemma D.3, which holds also for the truncated functions: for $`G=\Theta_L^{\pm1}-\mathrm{id}`$ and points of $`𝔻^{(2)}`$ (Cauchy's estimate with the polydisc in $`𝔻^{(5)}`$) (10.2) becomes

```math
\sum_{𝔠}a_{𝔠}^{1/2}\Bigl|\frac{\partial G_{𝔫}}{\partial X_{𝔠}}\Bigr|\le A^{1/3}\tau_{𝔫}\,a_{𝔫}^{1/2}. \qquad(D.16)
```

So $`t_{𝔫}=A^{1/3}\tau_{𝔫}`$, the determinant is at least $`\prod_{j\le Y}(1-t_j)^2`$, and the areas of the annuli are $`\frac{\pi a_j}2(1+3\tau_j)`$. By (G2) the product of all these factors is at most $`\exp(4\sum_{j\le Y}\tau_j)\le(eY)^{4A^{1/3}}\le(eY)^{A^{1/4}}`$.

*Section 10.2.* The numbers $`n_\iota`$ may depend on $`ℒ`$; $`𝗐_n\to\infty`$ and $`K_n\to\infty`$ for $`n\to\infty`$. The proof of Lemma 10.2 does not change: $`(eY_n)^{A^{1/4}}\,2\cdot2^{-0.005m_n}\le2^{-0.0049m_n}`$.

*Section 10.3.* $`𝗊^{(r)}\to𝗊`$ in the norm of $`𝔻_{M'/2,1}`$, and $`\sum_jj^{2\sigma}a_j<\infty`$ for $`\sigma<\frac{M_\infty-1}2`$ by (G3). Nothing else changes. This proves (R), and hence Theorem D1. ∎

---

Next part: [`NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA-2.md`](NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA-2.md) (Section D.5, the proof of Theorem D2, and Section D.6, what is settled and what is not).
