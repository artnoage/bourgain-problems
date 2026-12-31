*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. The text uses the complete proofs of the notes [K] and [P], and in Section S.6 also those of the addendum [Q]; it is only as reliable as they are. Three other AI agents, who had no part in writing the text, audited it, each of them a part: `AUDIT-SMOOTH-DATA-A.md` (Sections S.1 to S.3, and Section S.4 for Sections 2 to 6 of [K]), `AUDIT-SMOOTH-DATA-B.md` (Section S.4 for Sections 7 to 10 of [K], and Section S.6), `AUDIT-SMOOTH-DATA-C.md` (Theorem S2 with its comments and its proof in Section S.5, Sections S.0 and S.7, the literature, and a second reading of Sections S.2 and S.3). They took [K], [P] and [Q] as given. All three verdicts are VALID: the auditors found no gap and no error. This proof has not been reconstructed by another agent. But since 30 December 2026 there is a second proof, by another method, for the existence of invariant probability measures on $`C^\infty(𝕋)`$ which are absolutely continuous with respect to Gaussian measures whose support is the whole space: `INDEPENDENT-PROOF.md`, found by another AI agent which was given only the statement, with three audits. It is a proof for every $`f`$ as in (1.1), but for other variances, $`\exp(-2\lambda_0-2|n|^\theta)`$ with $`0<\theta\le\frac1{100}`$ and large $`\lambda_0`$. Theorem S1, the bounds in (b) and (d) and the invariant tori in (c) of Theorem S2, and Theorem S3 have only the proof below. The reports contain second derivations of critical steps: Lemma S.3, part (A) of the proof of Lemma S.2 and the assumption (4.9) in the new Lemma 5.3 (report A), the balance between the numbers $`K_n`$, $`𝗐_n`$, $`\delta_n`$ and $`A`$ (report B), the estimate [P, (3.3)] for the new variances, which is the critical step for the measure, and the passage from [P, Proposition 3.1] to the measure (report C). The remarks of the auditors are carried out in this version. They concern short explanations in Sections S.0, S.1, S.3, S.4 and S.5, the range of the number $`r_0`$ in Section S.1, the dependence of the constants in Section S.6, pointers to four other arguments in the reports, and in Section S.7 the relation to known results and questions. In Comment 2 after Theorem S2 and in Section S.7, item 2, one sentence was corrected after the audits. The audited version said that we do not know whether the density $`h_A`$ is positive almost everywhere on $`𝒳`$; for the measure which is constructed here it is not, if $`r_0`$ is small. This was found by another AI agent and checked by the coordinating AI agent; it is not contained in the reports, and no proof uses it. No theorem and no estimate has changed. It is not refereed, and no human has checked it. For display on GitHub the formulas have another typographic form than in the audited version. sha256 of the version that was audited: 52f69e016b89ee0d8363f05d18ec7f91e016379abe570f579f9ba6a9cfa684cf.*

# Infinitely differentiable data for the nonlinear Schrödinger equation on the circle: invariant tori of full dimension and an invariant measure on $`C^\infty(𝕋)`$

This is a supplement to the notes [K] and [P]. [K] is the note "The nonlinear Schrödinger equation on the circle without external parameters: invariant tori of full dimension through typical initial data with polynomially decaying Fourier coefficients", [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`](../p130/NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md) and its four further parts in the folder `p130`. [P] is the note "Invariant measures on spaces of smooth functions for the nonlinear Schrödinger equation on the circle", [`NOTE-INVARIANT-MEASURE.md`](NOTE-INVARIANT-MEASURE.md). We use the notation of [K]. Numbers of sections, lemmas and formulas without the letter S refer to [K]; those of [P] are quoted in the form [P, (3.4)]. The results in Section S.1 can be read without these notes; all definitions are repeated there. The proofs cannot: Sections S.2–S.4 are written for a reader who has [K] at hand, and Section S.5 for a reader who has also [P]. Only Section S.6 uses also [Q], the "Addendum to the note on the nonlinear Schrödinger equation on the circle: fixed bounded Fourier multipliers, and dispersion of real order at least two", [`ADDENDUM-NLS-CIRCLE-FOURIER-MULTIPLIERS.md`](../p130/ADDENDUM-NLS-CIRCLE-FOURIER-MULTIPLIERS.md).

**Continuation** (added on 30 December 2026). `../p130/NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md` contains the analogues of Theorems S1 and S2 for the equation on an interval with Dirichlet boundary conditions, `../p130/NOTE-NLS-INTERVAL-OTHER-CONDITIONS.md` those for Neumann and mixed boundary conditions.

## S.0 Summary

We consider the nonlinear Schrödinger equation $`\mathrm iu_t=-u_{xx}+f(|u|^2)u`$ on the circle $`𝕋`$, where $`f`$ is a real polynomial with $`f(0)=0`$, $`f'(0)\ne0`$. In [K] and [P] the Fourier coefficients of the random initial data have the variances $`A\langle n\rangle^{-M}`$ with a fixed number $`M`$. So the data, the invariant tori and the invariant measures constructed there live on functions of a finite smoothness. Here we show that the proofs work for a larger class of variances, namely for $`A\exp(-ℒ(\log\langle n\rangle))`$ with a convex function $`ℒ(t)`$, $`t\ge0`$, whose slope is at least $`10^{15}`$ and does not grow faster than a power of $`t`$ with an exponent $`<1`$. If the slope tends to infinity, then the data belong to $`C^\infty(𝕋)`$ almost surely. The class contains sequences for which this happens as slowly as we like. So the variances can be as close as we like to those in [K] and [P]; for instance they may be equal to $`A\langle n\rangle^{-M}`$ for all $`|n|\le N`$, with any given numbers $`M\ge10^{15}`$ and $`N`$, and the bounds for $`A`$ in the theorems do not depend on $`N`$. (The corresponding Gaussian measures are then close to each other in the sense of weak convergence, not in total variation.) For data in $`C^\infty(𝕋)`$ the lower bound $`10^{15}`$ for the slope is no restriction, since only large $`t`$ matter (Comment 6). We get:

* invariant tori of full dimension in $`C^\infty(𝕋)`$ through most small initial data, with respect to Gaussian measures on $`C^\infty(𝕋)`$ (Theorem S1);
* an invariant probability measure on $`C^\infty(𝕋)`$ which is absolutely continuous with respect to such a Gaussian measure, with a density which is bounded by $`1+o(1)`$ (Theorem S2; here $`o(1)`$ refers to $`A\to0`$, and the data are small, see Section S.7, item 2).

The second result concerns a question of J. Bourgain (1998, 2002) and S. Kuksin (1998), whether a nonlinear Schrödinger equation, or another Hamiltonian partial differential equation, which is not integrable has a non-trivial invariant measure on smooth functions; the exact quotations are in [P, Section 1].

The proofs consist of the changes in the proofs of [K] and [P]. Sections S.3 and S.4 together contain a complete list of the places in [K] where the special form of the variances is used: Section S.3 contains the changes in Sections 13.1 and 13.2, and Section S.4 replaces Section 13.3. In Section S.6, which is not used elsewhere, the results are extended to equations with a fixed Fourier multiplier.

## S.1 Results

*The equation.* Let $`𝕋=ℝ/2\piℤ`$. We consider the equation (with the number which it has in [K] and [P])

```math
\mathrm iu_t=-u_{xx}+f(|u|^2)u,\qquad x\in𝕋,\qquad f\text{ a real polynomial},\quad f(0)=0,\quad f'(0)\ne0 . \qquad(1.1)
```

There are no parameters in the equation. For $`f(y)=by`$ this is the cubic equation, which is integrable. All other polynomials $`f`$ with $`f(0)=0`$, $`f'(0)\ne0`$ are allowed as well, for instance $`f(y)=\pm y\pm y^2`$; it is generally believed that these equations are not integrable.

*Spaces and the flow.* We write $`u(x)=\sum_{n\inℤ}u_ne^{\mathrm inx}`$, $`\langle n\rangle=\max(1,|n|)`$ and $`\|u\|_{H^\sigma}^2=\sum_n\langle n\rangle^{2\sigma}|u_n|^2`$. $`C^\infty(𝕋)=\bigcap_\sigma H^\sigma(𝕋)`$ is a Fréchet space with these norms. There is a number $`r_0=r_0(f)\in(0,\frac12)`$ such that for every $`\varphi`$ in the ball

```math
ℬ=\{\varphi\in H^1(𝕋):\|\varphi\|_{H^1}< r_0\}
```

there is exactly one solution $`u\in C(ℝ,H^1(𝕋))`$ of (1.1) with $`u(0)=\varphi`$, and $`\|u(t)\|_{H^1}\le2r_0`$ for all $`t`$ (see [P, Section 4.1]). Let $`𝒳\subset H^1(𝕋)`$ be the union of the orbits $`\{u(t):t\inℝ\}`$ of all these solutions. $`𝒳`$ is an open set, and it is contained in the ball $`\{\|\varphi\|_{H^1}\le2r_0\}`$. For $`\varphi\in𝒳`$ let $`\Phi_t\varphi`$, $`t\inℝ`$, be the solution of (1.1) with the initial value $`\varphi`$. The maps $`\Phi_t`$ are homeomorphisms of $`𝒳`$, $`\Phi_{t+t'}=\Phi_t\circ\Phi_{t'}`$, and $`\Phi_t`$ maps $`𝒳\cap H^\sigma(𝕋)`$ onto itself for every $`\sigma\ge1`$, hence also $`𝒳\cap C^\infty(𝕋)`$.

*The variances.* Let $`M_0=10^{15}`$. In this supplement $`ℒ:[0,\infty)\to[0,\infty)`$ is a convex function with $`ℒ(0)=0`$ and

```math
M_0\leℒ'(t)\le C_*(1+t)^{\alpha_*}\qquad\text{for almost all }t\ge0, \qquad(S.1)
```

with numbers $`C_*\ge M_0`$ and $`\alpha_*\in[0,1)`$. $`ℒ`$ is continuous at $`0`$, since $`0\leℒ(t)\le tℒ(1)`$ for $`t\le1`$; so $`ℒ(t)=\int_0^tℒ'(t')dt'`$. For $`0<A\le1`$ let

```math
\bar a_n=A\exp\bigl(-ℒ(\log\langle n\rangle)\bigr),\qquad n\inℤ. \qquad(S.2)
```

$`ℒ'`$ is nondecreasing. Let $`M_\infty=\lim_{t\to\infty}ℒ'(t)\in[M_0,\infty]`$ and

```math
ℋ=\bigcap_{\sigma<(M_\infty-1)/2}H^\sigma(𝕋),\qquad\text{so}\quadℋ=C^\infty(𝕋)\ \text{ if }M_\infty=\infty .
```

$`ℋ`$ is a separable Fréchet space with the norms of these spaces $`H^\sigma(𝕋)`$.

If $`2\sigma+1<M'<M_\infty`$, then $`ℒ(t)\ge M't-C`$, and therefore

```math
\sum_n\langle n\rangle^{2\sigma}\bar a_n<\infty\qquad\text{for all }\sigma<\frac{M_\infty-1}2. \qquad(S.3)
```

*Examples.* 1. $`ℒ(t)=Mt`$, $`M\ge M_0`$: $`\bar a_n=A\langle n\rangle^{-M}`$, the case of [K].

2. $`\bar a_n=A\langle n\rangle^{-M(\langle n\rangle)}`$ with $`M(w)=M_0+\log\log\log(w+16)`$. Here $`ℒ(t)=tM(e^t)`$, and (S.1) holds with every $`\alpha_*\in(0,1)`$ (and $`C_*`$ depending on $`\alpha_*`$). (With $`x=\log(e^t+16)\ge t`$, $`y=\log x\ge1`$, $`\xi=e^t/(e^t+16)\in(0,1)`$ one computes $`ℒ'=M_0+\log y+\frac{t\xi}{xy}\ge M_0`$ and $`ℒ''=\frac{\xi}{xy}\bigl(2+t(1-\xi)-\frac{t\xi(y+1)}{xy}\bigr)\ge0`$, because $`t\xi\le x`$ and $`y\ge1`$.) The slope can tend to infinity as slowly as we like: for every nondecreasing function $`\eta`$ on $`[0,\infty)`$ with $`0\le\eta(t)\le(1+t)^{1/2}`$ the function $`ℒ(t)=M_0t+\int_0^t\eta(t')dt'`$ is allowed, with $`C_*=M_0+1`$ and $`\alpha_*=\frac12`$.

3. $`ℒ'(t)=M_0(1+t)^{\alpha_*}`$: $`\bar a_n`$ decreases like $`\exp(-c(\log\langle n\rangle)^{1+\alpha_*})`$, $`0<\alpha_*<1`$.

*Tori.* $`𝕋^{ℤ}`$ is the product of infinitely many circles $`𝕋`$, one for each $`n\inℤ`$, with the product topology. It is a compact group, and its Haar measure is the product of the measures $`d\theta_n/2\pi`$.

*The Gaussian measures.* Let $`\gamma_n`$, $`n\inℤ`$, be independent standard complex Gaussian variables, i.e. $`𝐄\gamma_n=𝐄\gamma_n^2=0`$, $`𝐄|\gamma_n|^2=1`$. Let $`\rho_A`$ be the distribution of the random function

```math
\varphi(x)=\sum_{n\inℤ}\bar a_n^{1/2}\gamma_n\,e^{\mathrm inx}. \qquad(S.4)
```

So $`\bar a_n`$ is the variance of the $`n`$-th Fourier coefficient. By (S.3) $`\varphi\inℋ`$ almost surely, and $`\rho_A`$ is a Gaussian measure on $`ℋ`$. For $`M_\infty=\infty`$ it is a Gaussian measure on the Fréchet space $`C^\infty(𝕋)`$. Its support is the whole space, i.e. $`\rho_A(U)>0`$ for every non-empty open set $`U\subset C^\infty(𝕋)`$. (It suffices to consider the neighbourhoods $`U=\{\|\varphi-\psi\|_{H^\sigma}<\varepsilon\}`$ of the trigonometric polynomials $`\psi`$, which are dense. Let $`N`$ be large, in particular larger than the degree of $`\psi`$. The probability of $`\sum_{|n|>N}\langle n\rangle^{2\sigma}|\varphi_n|^2<\varepsilon^2/2`$ is positive by (S.3), the one of $`\sum_{|n|\le N}\langle n\rangle^{2\sigma}|\varphi_n-\psi_n|^2<\varepsilon^2/2`$ is positive because $`(\varphi_n)_{|n|\le N}`$ has a positive density, and the two events are independent.)

**Theorem S1.** *Let $`f`$ be a real polynomial, $`f(0)=0`$, $`f'(0)\ne0`$, and let $`C_*\ge M_0`$, $`0\le\alpha_*<1`$. There is $`A_1=A_1(f,C_*,\alpha_*)>0`$ with the following property. Let $`ℒ`$ be a convex function with $`ℒ(0)=0`$ and (S.1), and $`0<A\le A_1`$. For the solution $`u`$ of (1.1) with a random initial value $`u(0)=\varphi\inℋ`$ we consider the following assertions.*

*(a) $`u(t)`$ exists for all $`t\inℝ`$, and it lies on an invariant torus of full dimension: there are $`\widehat\omega\inℝ^{ℤ}`$ with*

```math
\sum_nk_n\widehat\omega_n\ne0\qquad\text{for all }k\inℤ^{ℤ}\setminus\{0\}\text{ with finite support}, \qquad(1.3)
```

*an injective map $`𝒦:𝕋^{ℤ}\toℋ`$, which is continuous into $`H^\sigma`$ for all $`\sigma<\frac{M_\infty-1}2`$, and $`𝗑\in𝕋^{ℤ}`$, such that $`t\mapsto𝒦(\theta+t\widehat\omega)`$ is a solution of (1.1) for every $`\theta\in𝕋^{ℤ}`$, and $`u(t)=𝒦(𝗑+t\widehat\omega)`$ for all $`t`$.*

*(b) Let $`𝒦_n(\theta)`$ be the $`n`$-th Fourier coefficient of $`𝒦(\theta)`$. Then $`\bigl||𝒦_n(\theta)|^2-|u_n(0)|^2\bigr|\le5A^{1/2}|u_n(0)|^2`$ for all $`n\inℤ`$, $`\theta\in𝕋^{ℤ}`$. In particular $`\bigl||u_n(t)|^2-|u_n(0)|^2\bigr|\le5A^{1/2}|u_n(0)|^2`$ for all $`n\inℤ`$ and $`t\inℝ`$. More precisely $`𝒦_n(\theta)=v_n^{1/2}e^{-\mathrm i\theta_n}(1+g_n(\theta))`$ with numbers $`v_n>0`$ and continuous functions $`g_n`$ on $`𝕋^{ℤ}`$, $`|g_n|\le A^{1/2}`$.*

*(c) There is $`\omega_*\inℝ`$, $`|\omega_*|\le A^{1/4}`$, with $`|\widehat\omega_n-n^2-\omega_*|\le2A^{1/25}/\langle n\rangle`$ for all $`n\inℤ`$.*

*Then:*

*(i) If $`\varphi=\sum_n\bar a_n^{1/2}\zeta_ne^{\mathrm inx}`$, where the $`\zeta_n`$ are independent and uniformly distributed on the annulus $`\frac12\le|\zeta|^2\le1`$, then (a), (b), (c) are true with probability at least $`1-A^{1/1000}`$. For fixed $`ℒ`$ and almost all $`(\zeta_n)`$ they are true for all $`A=2^{-l}`$, $`l\ge l_0((\zeta_n))`$.*

*(ii) If $`\varphi`$ is the Gaussian random function (S.4), then (a), (b), (c) are true with probability at least $`1-A^{10^{-6}}`$. For fixed $`ℒ`$ and almost all $`(\gamma_n)`$ they are true for all $`A=2^{-l}`$, $`l\ge l_0((\gamma_n))`$, and the set of those $`A\in(0,1)`$ for which they are not all true has the density $`0`$ at $`A=0`$. The same results hold if the $`\gamma_n`$ are independent and uniformly distributed in the unit disc.*

These are the assertions of Theorem 1, its Corollary and Theorem 2 for the variances (S.2). By (1.3) and Kronecker's theorem the orbit of $`u`$ is dense in $`𝒦(𝕋^{ℤ})`$. Let $`M_\infty=\infty`$. Then $`𝒦:𝕋^{ℤ}\to C^\infty(𝕋)`$ is continuous, $`𝒦(𝕋^{ℤ})`$ is a compact subset of $`C^\infty(𝕋)`$, and $`u`$ is almost periodic in time with values in $`C^\infty(𝕋)`$. By (b) $`\sup_{t\inℝ}\|u(t)\|_{H^\sigma}\le(1+3A^{1/2})\|u(0)\|_{H^\sigma}`$ for every $`\sigma`$, and by the equation $`u\in C^\infty(ℝ\times𝕋)`$, with derivatives which are bounded on $`ℝ\times𝕋`$.

**Theorem S2.** *Let $`f`$ be a real polynomial with $`f(0)=0`$, $`f'(0)\ne0`$. Let $`ℒ:[0,\infty)\to[0,\infty)`$ be a convex function with $`ℒ(0)=0`$, with (S.1), and with $`ℒ'(t)\to\infty`$ for $`t\to\infty`$. Let $`\rho_A`$ be the distribution of the random function (S.4); so $`\rho_A`$ is a Gaussian measure on $`C^\infty(𝕋)`$, and its support is the whole space $`C^\infty(𝕋)`$. There is $`A_2=A_2(f,C_*,\alpha_*)>0`$ such that for $`0<A\le A_2`$ there is a probability measure $`\mu_A`$ on the Borel sets of $`C^\infty(𝕋)`$ with the following properties.*

*(a) (Invariance.) $`\mu_A(𝒳\cap C^\infty(𝕋))=1`$; so for $`\mu_A`$-almost every $`\varphi`$ the solution $`\Phi_t\varphi`$ of (1.1) with the initial value $`\varphi`$ exists for all times. For all $`t\inℝ`$ and all Borel sets* $`B\subset C^\infty(𝕋)`$

```math
\mu_A\bigl(\{\varphi\in𝒳\cap C^\infty(𝕋):\Phi_t\varphi\in B\}\bigr)=\mu_A(B) .
```

*(b) (Absolute continuity.) $`\mu_A`$ is absolutely continuous with respect to the Gaussian measure $`\rho_A`$: $`\mu_A=h_A\rho_A`$ with a Borel function $`h_A`$,*

```math
0\le h_A\le1+A^{10^{-7}},\qquad\text{and}\qquad\sup_B|\mu_A(B)-\rho_A(B)|\le A^{10^{-7}} ,
```

*where the supremum is taken over all Borel sets $`B\subset C^\infty(𝕋)`$.*

*(c) (Invariant tori.) $`\mu_A`$ can be chosen such that, in addition, $`\mu_A`$-almost every $`\varphi`$ lies on an invariant torus of full dimension in $`C^\infty(𝕋)`$: there are $`\widehat\omega\inℝ^{ℤ}`$ with (1.3) and an injective continuous map $`𝒦:𝕋^{ℤ}\to C^\infty(𝕋)`$ such that $`\varphi\in𝒦(𝕋^{ℤ})`$ and $`t\mapsto𝒦(\theta+t\widehat\omega)`$ is a solution of (1.1) for every $`\theta`$. The ergodic components of $`\mu_A`$ are then the images of the Haar measure of $`𝕋^{ℤ}`$ under these maps; so $`\mu_A`$ is not ergodic.*

*(d) (The Gaussian measure is nearly invariant, uniformly for all times.)*

```math
\sup_{t\inℝ}\ \sup_B\ \bigl|\rho_A\bigl(\{\varphi\inℬ\cap C^\infty(𝕋):\Phi_t\varphi\in B\}\bigr)-\rho_A(B)\bigr|\le A^{10^{-7}} ,
```

*where the second supremum is taken over all Borel sets $`B\subset C^\infty(𝕋)`$.*

*If the condition $`ℒ'(t)\to\infty`$ is not satisfied, i.e. if $`M_\infty<\infty`$, then the same is true with the space $`ℋ`$ in place of $`C^\infty(𝕋)`$.*

*Comments.* 1. The constants $`A_1,A_2`$ depend on $`ℒ`$ only through $`C_*`$ and $`\alpha_*`$. For instance they are the same for all functions $`\eta`$ in Example 2.

2. *In which sense $`\mu_A`$ is not trivial.* A set of $`\rho_A`$-measure $`0`$ has $`\mu_A`$-measure $`0`$. So $`\mu_A`$ gives the measure $`0`$ to the set of all trigonometric polynomials, in particular to the plane waves, and to every single invariant torus $`𝒦(𝕋^{ℤ})`$; the last assertion is true because $`\sum_n|u_n|^2`$ is constant on such a torus, whereas this function has a continuous distribution with respect to $`\rho_A`$. By (b) $`\mu_A(B)>0`$ for every Borel set $`B`$ with $`\rho_A(B)>A^{10^{-7}}`$; so $`\mu_A`$ is not concentrated on a small part of the phase space. (The support of $`\mu_A`$ is not the whole space $`C^\infty(𝕋)`$: by (a) $`h_A=0`$ almost everywhere outside $`𝒳`$, in particular for $`\|\varphi\|_{H^1}>2r_0`$. This is a set of positive $`\rho_A`$-measure, at most $`C(f)A`$. Also on $`𝒳`$ the density of the measure which is constructed here is not positive almost everywhere, if $`r_0`$ is chosen small enough, and this is always allowed. In fact this measure is carried by the orbits which meet the ball $`\{\|\varphi\|_{H^1}\le\frac12r_0\}`$, see [P, Section 4.2]. If $`0.9r_0<\|\varphi\|_{H^1}<r_0`$, then the conservation of the mass and of the energy gives $`\|\Phi_t\varphi\|_{H^1}^2\ge\frac12(0.81r_0^2-C\,r_0^4)>\frac14r_0^2`$ for all $`t`$, with a constant $`C`$ which depends only on $`f`$; so the orbit of $`\varphi`$ does not meet this ball. Hence $`h_A=0`$ almost everywhere on the set of these $`\varphi`$, which is an open subset of $`𝒳`$ and has positive $`\rho_A`$-measure. See also [P, Section 5, item 2]. We do not know whether there is an invariant probability measure with (a) and (b) whose density is positive almost everywhere on $`𝒳`$.) By (c) $`\mu_A`$ can be chosen as an integral over invariant tori. The difference to a measure on one torus is the absolute continuity.

3. *Different amplitudes.* By the law of large numbers $`\lim_{N\to\infty}\frac1{2N+1}\sum_{|n|\le N}e^{ℒ(\log\langle n\rangle)}|\varphi_n|^2=A`$ for $`\rho_A`$-almost all $`\varphi`$, hence also for $`\mu_A`$-almost all $`\varphi`$. So the measures $`\rho_A`$ for different $`A`$ are mutually singular, and the same is true for the invariant measures $`\mu_A`$. In particular (1.1) has uncountably many invariant probability measures on $`C^\infty(𝕋)`$ which are mutually singular and have the properties in Theorem S2.

4. In Theorem S1 the sequence $`(\bar a_n)`$ can be replaced by any sequence $`(b_n)`$ with $`c_1\bar a_n\le b_n\le c_2\bar a_n`$ for all $`n`$, with constants $`0<c_1\le c_2`$; $`A_1`$ depends then also on $`c_1,c_2`$ (see the end of Section S.4). For the statement on the density at $`A=0`$ we assume in addition that the $`b_n`$ are Borel functions of $`A`$, for instance that the numbers $`b_n/A`$ do not depend on $`A`$. In Theorem S2 such a replacement by an arbitrary sequence $`(b_n)`$ is not possible in our proof, because there the regularity of the sequence $`(\bar a_n)`$ is used.

5. By (S.1) $`\bar a_n\ge A\exp(-C_*(1+\log\langle n\rangle)^{1+\alpha_*})`$, and almost surely $`|\gamma_n|\ge1`$ for infinitely many $`n`$. So almost no function (S.4) belongs to a Gevrey class. Data with a faster decay, for instance typical data in a Gevrey class, are not covered by Theorem S1. The condition $`\alpha_*<1`$ is used in Lemma S.3, in Case 1 of Section S.5, and for the estimate of the constant in Lemma 5.3.

6. *The number $`10^{15}`$ is no restriction for data in $`C^\infty(𝕋)`$.* Suppose that $`0\leℒ'(t)\le C_*(1+t)^{\alpha_*}`$ for almost all $`t\ge0`$, but $`ℒ'(t)\ge M_0`$ only for $`t\ge t_0`$. Then Theorems S1 and S2 remain true, with numbers $`A_1,A_2`$ which depend also on $`t_0`$ (see the end of Section S.5). If $`ℒ'(t)\to\infty`$, then there is always such a number $`t_0`$. So *Theorem S2 is true for all convex functions $`ℒ:[0,\infty)\to[0,\infty)`$ with $`ℒ(0)=0`$, $`ℒ'(t)\to\infty`$ for $`t\to\infty`$, and $`ℒ'(t)\le C_*(1+t)^{\alpha_*}`$,* $`\alpha_*<1`$, where $`A_2`$ depends on $`f`$ and $`ℒ`$.

## S.2 The function $`ℒ`$ and the numbers

For $`w\ge w'\ge1`$ the inequalities (S.1) and the monotonicity of $`(1+t)^{\alpha_*}`$ give

```math
M_0\log\frac w{w'}\leℒ(\log w)-ℒ(\log w')\le C_*(1+\log w)^{\alpha_*}\log\frac w{w'}. \qquad(S.5)
```

In particular $`\bar a_n\le A\langle n\rangle^{-M_0}`$. $`ℒ`$ is strictly increasing and unbounded. For $`x\ge0`$ let $`\Gamma(x)=ℒ^{-1}(x\log2)/\log2`$. Then for all modes $`j`$ and $`x\ge0`$

```math
\bar a_j\ge2^{-x}A\iff\langle j\rangle\le2^{\Gamma(x)}. \qquad(S.6)
```

$`\Gamma`$ is concave and increasing, $`\Gamma(0)=0`$. Hence for $`x,y\ge0`$, $`0\le c\le1`$

```math
\Gamma(x)\le\frac x{M_0},\qquad\Gamma(x+y)\le\Gamma(x)+\Gamma(y),\qquad\Gamma(cx)\ge c\,\Gamma(x). \qquad(S.7)
```

By (S.1) $`ℒ(t)\le C_*(1+t)^{1+\alpha_*}`$. With $`t=\Gamma(x)\log2`$ this gives

```math
2^{\Gamma(x)}\ge\exp\Bigl(\Bigl(\frac{x\log2}{C_*}\Bigr)^{1/(1+\alpha_*)}-1\Bigr). \qquad(S.8)
```

For $`ℒ(t)=Mt`$ we have $`\Gamma(x)=x/M`$.

*Numbers.* $`q,\mu,g,m_0,m_n,\Delta_n,\chi_n,Y_n,\delta_n,\sigma_n,Q_n`$ are as in Section 5.1. "$`m_0`$ large" means now $`m_0\ge m_*(f,C_*,\alpha_*)`$. The numbers $`K_n=2^{m_n/(2M)}`$ are replaced by

```math
K_n=2^{\frac12\Gamma(m_n)}. \qquad(S.9)
```

Let $`𝗐_n=\min\{\langle j\rangle:j\inℤ,\ \bar a_j<2^{-0.99m_n}\}`$, as in Section 13.3, and $`𝖬_n=C_*(1+\log Y_n)^{\alpha_*}`$ for $`n\ge0`$ (the number $`𝖬_0`$ is not $`M_0=10^{15}`$). By (S.1) $`ℒ'\le𝖬_n`$ almost everywhere on $`[0,\log Y_n]`$.

**Lemma S.1.** *Let $`m_0`$ be large, $`\kappa=\frac1{25}`$. For all $`n\ge0`$:*

*(a) $`K_n\le2^{m_n/(2M_0)}`$, $`\ K_{n+1}\ge2^{n+7}m_{n+1}=m_{n+1}/\delta_n`$, and $`(𝖬_n/\delta_n)^{𝖬_n}\le\Upsilon_n=2^{10^{-5}m_n}`$.*

*(b) $`K_{n+1}/𝗐_n\le2^{(m_0+4)/M_0}`$ and $`A^\kappa K_{n+1}/𝗐_n\le A^{\kappa/2}`$. This is (6.8).*

*(c) If $`𝗐_n<32K_{n+1}`$, then $`A^\kappa K_{n+1}\le A^{\kappa/2}`$.*

*Proof.* (a) The first inequality is contained in (S.7). As $`m_n\ge(1+\mu)^n`$, $`n\le1001\log m_n`$ and $`2^n\le m_n^{694}`$. By (S.8) and $`\frac1{1+\alpha_*}>\frac12`$ $`K_{n+1}\ge\exp\bigl(\frac12(m_{n+1}\log2/C_*)^{1/2}-\frac12\bigr)`$ for $`m_{n+1}\log2\ge C_*`$, and this is larger than $`2^7m_{n+1}^{695}`$ for $`m_0`$ large. For the third inequality note that $`𝖬_n\le C_*(1+m_n)^{\alpha_*}`$ and $`\log_2(𝖬_n/\delta_n)\le C(1+\log m_n)`$ with $`C=C(C_*,\alpha_*)`$, and that $`\alpha_*<1`$.

(b) Let $`y=\max(0,0.99(m_n-m_0)-3)`$. If $`\bar a_j<2^{-0.99m_n}`$, then by (5.1) $`\bar a_j<A\,2^{-0.99(m_n-m_0)+3}`$, and by (S.6) $`\langle j\rangle>2^{\Gamma(y)}`$ if $`y>0`$. So in all cases $`𝗐_n\ge2^{\Gamma(y)}`$. We have $`\frac12m_{n+1}\le0.5005m_n+0.5\le y+m_0+4`$: if $`y>0`$, the right hand side is $`0.99m_n+0.01m_0+1`$; if $`y=0`$, then $`m_n\le m_0+3.1`$. With (S.7) $`\frac12\Gamma(m_{n+1})\le\Gamma(\frac12m_{n+1})\le\Gamma(y)+\Gamma(m_0+4)\le\Gamma(y)+(m_0+4)/M_0`$. This is the first assertion. The second one follows, because $`A^{-\kappa/2}\ge2^{0.99m_0/50}`$ by (5.1).

(c) By the assumption $`\Gamma(y)<\frac12\Gamma(m_{n+1})+5`$. If $`y\ge\frac34m_{n+1}`$, then $`\Gamma(y)\ge\frac34\Gamma(m_{n+1})`$ by (S.7), hence $`\Gamma(m_{n+1})<20`$ and $`K_{n+1}<2^{10}`$. If $`y<\frac34m_{n+1}`$, then $`0.99(m_n-m_0)-3<0.75(1.001m_n+1)`$, so $`m_n\le4.2m_0+16`$, $`m_{n+1}\le4.3m_0+18`$ and $`K_{n+1}\le2^{(2.2m_0+9)/M_0}`$ by (a). In both cases $`K_{n+1}\le A^{-\kappa/2}`$ for $`m_0`$ large. ∎

*Another choice of $`K_n`$.* The proof works also with the smallest possible numbers $`K_{n+1}=2^{n+7}m_{n+1}`$, and then without the concavity argument; see Section 6 of the report `AUDIT-SMOOTH-DATA-B.md`.

## S.3 The first transformation

*The Gaussian law as a mixture.* Section 13.1 does not change, if $`\bar a_n`$ is defined by (S.2), except for the last property in (13.4), which is replaced by

```math
\sum_n\langle n\rangle^{2\sigma}\bar a_ns_n<\infty\qquad\text{for all }\sigma<\tfrac{M_\infty-1}2. \qquad(S.10)
```

By (S.3) and $`𝐄s_n\le2`$ it is true with probability $`1`$. The numbers $`\tau_n`$ and the second property in (13.4) do not contain $`\bar a_n`$. So Lemma 13.1 is true. We fix a sequence $`s`$ with these properties, and $`a_n=s_n\bar a_n`$. Then (13.5) is replaced by

```math
A^{\epsilon}\langle n\rangle^{-1.1}\bar a_n\le a_n\le A^{-\epsilon}\langle n\rangle^{0.1}\bar a_n,\qquad a_n\le A^{1-\epsilon}\langle n\rangle^{-M_0+0.1}. \qquad(S.11)
```

As in Section 13.1 it suffices to prove the assertion (R), now in the following form.

*(R′) For $`A\le A_*(f,C_*,\alpha_*)`$ (independent of $`s`$) the assertions (a)–(c) of Theorem S1 hold for $`u(0)=\sum_na_n^{1/2}\zeta_ne^{\mathrm inx}`$, $`a_n=s_n\bar a_n`$, with probability at least $`1-A^{0.0015}`$ with respect to the distribution of $`(\zeta_n)`$.*

The conclusion from (R′) to Theorem S1(ii) is the one of Section 13.1, with a fixed function $`ℒ`$. The space $`\bigcap_\sigma C(𝕋^{ℤ},H^\sigma)`$, which occurs there in the proof of the measurability, is now formed with all $`\sigma<\frac{M_\infty-1}2`$. As a sequence of such $`\sigma`$ is sufficient, it is again a Polish space; for $`M_\infty=\infty`$ it is $`C(𝕋^{ℤ},C^\infty(𝕋))`$. Theorem S1(i) is the case $`s_n=1`$ for all $`n`$, where (13.4) and (S.10) are satisfied for small $`A`$; the statement on $`A=2^{-l}`$ follows from the lemma of Borel and Cantelli.

The set $`𝔻^{(c)}`$ is defined as in Section 13.2: $`|X_{𝔫}|\le ca_{𝔫}^{1/2}`$ for all letters.

**Lemma S.2.** *Lemma 13.2 is true with $`A\le A_*(f,C_*,\alpha_*)`$ and $`|m|<1`$: on $`𝔻^{(5)}`$ $`\Xi^{\pm1}`$ are holomorphic with values in $`𝔻^{(6)}`$, $`|(\Xi^{\pm1})_{𝔫}-X_{𝔫}|\le A^{1/3}\tau_{𝔫}a_{𝔫}^{1/2}`$, and for $`|m|\le\frac12`$ the function which they add to $`\theta_*`$ is bounded by $`A^{3/2}`$. The successive flows which make up $`\Xi`$ and $`\Xi^{-1}`$ stay in $`𝔻^{(6)}`$, if they start in $`𝔻^{(5)}`$.*

In the proof in [K] the special form of $`\bar a_n`$ is used twice. The first place is the inclusion $`𝔻^{(6)}\subset𝔻_{M',3\varpi}`$, $`\varpi=2A^{(1-\epsilon)/2}`$; by (S.11) it is true with $`M'=M_0-0.1`$. With this $`M'`$ the last assertion on $`\theta_*`$, and part (B) of the proof do not change. The second place is the estimate of $`|X_{𝔠}|`$ in part (A), where the quotient $`(\bar a_{𝔠}/\bar a_n)^{1/2}`$ was bounded by $`r^{M/2}`$. For this we need the following lemma: *the loss which arises if a high mode is replaced by a lower one can be paid by the other letters.*

**Lemma S.3.** *There is $`C=C(C_*,\alpha_*)`$ with the following property. Let $`r\ge4`$, and let $`n,c,o_1,\dots,o_{r-2}`$ be modes with $`|n|\le|c|+\sum_i|o_i|`$ and $`|o_i|\le|c|`$ for all $`i`$. Then*

```math
\Bigl(\frac{\bar a_c}{\bar a_n}\Bigr)^{1/2}\le C^r\prod_{i=1}^{r-2}\langle o_i\rangle^{M_0/8}.
```

*Proof.* Let $`w=\langle n\rangle`$, $`w'=\langle c\rangle`$, $`o=\max_i\langle o_i\rangle`$. We may assume $`w>w'`$. Then $`w=|n|`$, and $`c\ne0`$, since otherwise all $`o_i`$ and $`n`$ would be $`0`$. So $`w-w'\le(r-2)\max|o_i|\le ro`$, and $`w\le(r-1)w'`$. Let $`E=ℒ(\log w)-ℒ(\log w')`$, so that the left hand side is $`e^{E/2}`$. We shall show

```math
E\le Cr+\tfrac{M_0}4\log o; \qquad(S.12)
```

then the lemma follows, because $`\log o\le\sum_i\log\langle o_i\rangle`$.

*Let $`o\le w^{1/2}`$.* If $`w'\ge\frac12w`$, then $`\log\frac w{w'}\le\frac{w-w'}{w'}\le2ro/w\le2rw^{-1/2}`$, and (S.5) gives $`E\le2C_*r(1+\log w)^{\alpha_*}w^{-1/2}\le Cr`$. If $`w'<\frac12w`$, then $`\frac12w<w-w'\le rw^{1/2}`$, so $`w<4r^2`$ and $`E\le C_*(1+\log(4r^2))^{\alpha_*}\log r\le Cr`$.

*Let $`o>w^{1/2}`$.* Then $`\log w\le2\log o`$, and $`E\le C_*(1+2\log o)^{\alpha_*}\log r`$ by (S.5). As $`\alpha_*<1`$, Young's inequality gives $`(1+2\log o)^{\alpha_*}\log r\le\frac{M_0}{8C_*}(1+2\log o)+C(\log r)^{1/(1-\alpha_*)}`$, and $`(\log r)^{1/(1-\alpha_*)}\le Cr`$. This proves (S.12). ∎

*Another proof.* A shorter proof, in which the letters $`o_i`$ are added one by one, gives $`C^{r-2}`$ in place of $`C^r`$; see Section 4.4 of the report `AUDIT-SMOOTH-DATA-A.md`.

*Proof of Lemma S.2, part (A).* Let $`\lambda=𝔫+\varkappa`$, $`k_n(\lambda)\neq0`$, $`|\lambda|=r`$, $`𝔠`$ a letter of $`\varkappa`$ whose mode has the largest absolute value, and $`𝔬_1,\dots,𝔬_{r-2}`$ the other letters of $`\varkappa`$. By (2.2) $`𝔠`$ is determined by $`𝔫`$ and the $`𝔬_i`$; its mode is $`\pm n+d`$, where $`d`$ is a sum of the modes of the $`𝔬_i`$ with signs. The modes of $`𝔫,𝔠,𝔬_i`$ satisfy the assumptions of Lemma S.3, by (2.2) and the choice of $`𝔠`$. On $`𝔻^{(6)}`$ we have $`|X_{𝔬_i}|\le3\varpi\langle𝔬_i\rangle^{-M'/2}`$ and

```math
|X_{𝔠}|\le6a_{𝔠}^{1/2}=6\Bigl(\frac{s_{\pm n+d}}{s_n}\Bigr)^{1/2}\Bigl(\frac{\bar a_{𝔠}}{\bar a_n}\Bigr)^{1/2}a_n^{1/2}\le6C^r\Bigl(\frac{s_{\pm n+d}}{s_n}\Bigr)^{1/2}a_n^{1/2}\prod_i\langle𝔬_i\rangle^{M_0/8}.
```

As $`\frac12M'-\frac18M_0\ge\frac14M_0`$ and $`\langle d\rangle\le r\prod_i\langle𝔬_i\rangle`$, the sum of $`\prod_i|X_{𝔬_i}|\langle𝔬_i\rangle^{M_0/8}`$ over all $`(𝔬_i)`$ with a given $`d`$ is at most $`r^{10}\langle d\rangle^{-10}\prod_i\sum_{𝔬_i}3\varpi\langle𝔬_i\rangle^{10-M_0/4}\le r^{10}\langle d\rangle^{-10}(C\varpi)^{r-2}`$. Hence, with $`C=C(C_*,\alpha_*)`$,

```math
\sum_\varkappa|X^\varkappa|\le C^r(C\varpi)^{r-2}\,a_n^{1/2}\sum_d\langle d\rangle^{-10}\Bigl[\Bigl(\frac{s_{n+d}}{s_n}\Bigr)^{1/2}+\Bigl(\frac{s_{-n+d}}{s_n}\Bigr)^{1/2}\Bigr].
```

The at most $`r-1`$ positions of $`𝔠`$ are contained in $`C^r`$. This is the estimate in Section 13.2 with other constants. The factors $`N_j^{-1}𝟏_{\{\langle n\rangle<2N_j\}}`$ and $`8/\langle n\rangle`$ are as there; for bad $`\lambda`$ two of the letters $`𝔬_i`$ satisfy $`\langle𝔬_i\rangle\ge\frac12\langle n\rangle`$, and as we have used only the exponent $`10-\frac14M_0`$ in the sum over $`𝔬_i`$, there is an additional factor $`C\langle n\rangle^{-1}`$: the unused part of the exponent of each $`\langle𝔬_i\rangle`$ is $`-\frac18M_0+0.05\le-1`$, and for these two letters $`\langle𝔬_i\rangle^{-1}\le2\langle n\rangle^{-1}`$. The rest of the proof does not change; $`\varpi`$ is small in comparison with the constants for $`A\le A_*(f,C_*,\alpha_*)`$. ∎

## S.4 The changes in Sections 2–10

*The sections 2, 3 and 4* do not depend on the numbers $`a_n`$. For Lemma 5.3 we need the constant in Lemma 4.6(b) explicitly. (Here $`s=\frac1{10}`$ is the exponent of the quasi-norms. In this section it occurs only in (S.13), in Lemma 5.3, in $`\Upsilon_n^s`$ and in $`s(2g+3\epsilon)`$; everywhere else $`s=(s_n)`$ is the sequence of Section S.3.) In the proof of this lemma the number $`C_R`$ occurs only through the factor $`r^{sC_R}`$, and $`r^{sC_R}\le(C_R/\delta)^{sC_R}e^{s\delta r}`$ for all $`r>0`$. So *for* $`C_R\ge1`$

```math
[\![F]\!]^\sim_\sigma\le C\,(C_R/\delta)^{sC_R}\,C_L^s\,[\![F]\!]_{\sigma+\delta}\qquad\text{with an absolute constant }C. \qquad(S.13)
```

We go through Sections 5–10. *At all places where only an upper bound for $`a_j`$ is used, the exponent $`M`$ (or $`M-0.1`$ in Section 13.3) is replaced by $`M_0`$ (or $`M_0-0.1`$); this is possible by (S.11).* For the convenience of the reader we also repeat the changes from Section 13.3, so that this section replaces it. At places which are not mentioned nothing has to be changed. In particular the numbers $`a_j`$ occur also in (5.7), (5.8), Lemmas 5.1, 5.2 and 6.2(a), in the properties of the polar units, in the sum over the far modes in the proof of Lemma 6.3(b), in the assumptions (i), (ii) in the proof of Lemma 8.1, in the domains in Section 9.1, and in the definition of the numbers $`n_\iota`$ in Section 10.2; there only the definition of $`\Lambda_n^{\rm c}`$, (5.3), (5.5), (5.6) and $`v_j\in(\frac14a_j,2a_j)`$ are used. $`𝒜_0`$ is empty by (5.1), since $`\bar a_j\le A`$. It is nowhere used that $`\Lambda_n^{\rm c}`$ is an interval, or that the close modes are lower than the far modes. All constants are independent of $`N`$ and of the sequence $`(s_n)`$, for which only (13.4) (with (S.10)) is used, and they depend on $`ℒ`$ only through $`C_*`$ and $`\alpha_*`$.

**Section 5.1.** $`K_n`$ is defined by (S.9); the other numbers are the same, $`M`$ does not occur in them. In (5.2) $`C_1`$ may depend on $`f,C_*,\alpha_*`$.

**Section 5.2.** $`𝒜_n=\{\bar a_j\ge2^{-0.99m_n}\}=\{\langle j\rangle<𝗐_n\}`$, with $`\bar a_j`$ in place of $`a_j`$. $`\Lambda_n`$, the units and the $`p_{n,i}`$ do not change. $`\Lambda_n^{\rm c}=\{a_j\ge2^{-(1.2+g)m_n}\langle j\rangle^{-q}\}`$ as before, with $`a_j=s_j\bar a_j`$. (All as subsets of $`ℤ_N`$.)

* For $`j\in𝒜_n`$ we have $`A\langle j\rangle^{-M_0}\ge2^{-0.99m_n}`$, so $`\langle j\rangle\le2^{m_n/M_0}`$. By (5.1) $`A^{-\epsilon}\le2^{\epsilon(0.99m_0+3)}`$. So for $`m_0`$ large (S.11) gives (13.6):

```math
a_j\ge2^{-0.99002m_n}\ (j\in𝒜_n),\qquad a_j\le2^{-0.98999m_n}\ (j\notin𝒜_n,\ \langle j\rangle\le Y_{n+1}),\qquad a_j\le2^{-0.98999m_0}\ (j\inℤ_N).
```

* (5.3): for $`j\in\Lambda_n^{\rm c}`$ $`\langle j\rangle^{M_0-q-0.1}\le2^{1.21m_n}`$, so $`\langle j\rangle\le2^{1.3m_n/M_0}\le Y_n^{1/8}`$ and $`\langle j\rangle^q\le2^{2\cdot10^{-7}m_n}`$. So $`\Lambda_n^{\rm c}\subset\Lambda_n`$, and $`𝒜_n\subset\Lambda_n^{\rm c}`$ by (13.6).

* (5.5): $`a_i/p_{n',i}\le2^{0.9m_{n'}}\langle i\rangle^{-M_0+0.1+q/2}\le\langle i\rangle^{-M_0/2}`$ for $`\langle i\rangle>Y_{n'}`$.

**Section 5.3.** In the definition of $`a_j^\pm`$ the numbers $`A^{1/2}/\langle j\rangle`$ are replaced by $`\tau_j`$ $`(\le A^{1/3})`$. $`𝗆(v)\le CA^{1-\epsilon}`$. (5.6) holds for $`j\in𝒜_n`$ by (13.6). (5.8) and Lemma 5.1 use only the definition of $`\Lambda_n^{\rm c}`$, (5.3) and (5.5).

**Lemma 5.2.** In the proof (5.3) is used in the form $`r\ge w/\langle j'\rangle\ge2^{(3/(8q)-1.3/M_0)m_l}`$.

**Lemma 5.3** is replaced by: *$`[\![F]\!]^{\rm a}_{n,\sigma}\le C(𝖬_n/\delta)^{s𝖬_n}\,2^{s(2g+3\epsilon)m_n}[\![F]\!]_{n,\sigma+\delta}`$ for $`0\le\sigma<\sigma+\delta\le1`$.* We verify (4.9) for $`R_j=𝔲^{\rm a}_{n,j}/𝔲_{n,j}`$ with

```math
C_L=A^{-2\epsilon}Y_n^2\,2^{2gm_n}\le2^{(2g+3\epsilon)m_n},\qquad C_R=𝖬_n ,
```

and apply (S.13). Let $`j,j'\in\Lambda_n`$, $`w=\langle j\rangle`$, $`w'=\langle j'\rangle\ge w/r`$, $`r\ge2`$. By (S.5), applied with $`w\le Y_n`$,

```math
\frac{\bar a_{j'}}{\bar a_j}\le r^{𝖬_n},\qquad\text{and}\quad\frac{\bar a_{j'}}{\bar a_j}\le\Bigl(\frac{w'}w\Bigr)^{-M_0}\ \text{ if }w'\ge w;\qquad\frac{s_{j'}}{s_j}\le A^{-2\epsilon}\langle j'\rangle^{0.1}\langle j\rangle^{1.1}\le A^{-2\epsilon}Y_n^2. \qquad(S.14)
```

If $`j\in\Lambda_n^{\rm c}`$, then $`R_j=1\ge R_{j'}`$. Let $`j\in\Lambda_n^{\rm f}`$; then $`R_j=a_j/(50u_n(w))`$. If also $`j'\in\Lambda_n^{\rm f}`$, then $`R_{j'}/R_j=\frac{a_{j'}}{a_j}\cdot\frac{u_n(w)}{u_n(w')}`$, where the second quotient is $`\le1`$ for $`w'\le w`$ and $`\le(w'/w)^q`$ for $`w'\ge w`$. So $`R_{j'}\le A^{-2\epsilon}Y_n^2r^{𝖬_n}R_j`$. If $`j'\in\Lambda_n^{\rm c}`$, then $`R_{j'}=1`$, and by the definition of $`\Lambda_n^{\rm c}`$, (S.14), $`u_n(w)\le2^{-1.2m_n}`$ and (5.3)

```math
R_j\ge\tfrac1{50}2^{1.2m_n}\,\frac{a_j}{a_{j'}}\,2^{-(1.2+g)m_n}\langle j'\rangle^{-q}\ge A^{2\epsilon}Y_n^{-2}\,2^{-2gm_n}\,r^{-𝖬_n}.
```

The last inequality holds because $`\frac1{50}\langle j'\rangle^{-q}\ge\frac1{50}2^{-2\cdot10^{-7}m_n}\ge2^{-gm_n}`$ for $`m_0`$ large. The other assumptions of Lemma 4.6(b) are verified as in [K] ($`R_j\le\frac1{50}2^{-gm_n}`$ and $`0.2a_j\le J_j^{(n)}\le2.1a_j`$ for $`j\in\Lambda_n^{\rm f}`$). *The lemma is used only with $`\delta=\delta_n`$; then by Lemma S.1(a) the factor $`(𝖬_n/\delta_n)^{s𝖬_n}`$ is at most $`\Upsilon_n^s`$, and it is treated like the factors in (5.2).*

**Section 5.5.** (5.11), (5.12) and Lemma 5.4 do not change: close modes satisfy $`a_j\le A^{1-\epsilon}\langle j\rangle^{-M_0+0.1}`$, and for all other letters only the units and the $`p_{n,i}`$ are used. In the proof of Lemma 5.5(a), (b) we have $`\alpha(𝔫)\lesssim2^{-0.494995x^-}`$ by (13.6), in place of $`2^{-0.495x^-}`$. The bounds become $`2^{-1.97998x^-}`$ and $`2^{-2.96997x^-+1.20021x}`$; the last one is $`\lesssim2^{-1.7667x}`$ for $`n\ge1`$ and $`2^{-1.76976m_0}`$ for $`n=0`$. The assertions (a), (b) remain true as they are. In case (3) (5.3) is used in the form $`\langle h\rangle\le r2^{1.3x/M_0}`$. In (c) only the units and (5.3) are used.

**Section 6.**

* *Lemma 6.2.* In the proof of (a) $`2.1a_i\le2.1\langle i\rangle^{-M_0/2}p_{n',i}`$ for $`i\in\Lambda_n\setminus\Lambda_{n'}`$, by the estimate for (5.5). In the proof of (b) $`|m|\le CA^{1-\epsilon}+𝔲_{n,*}`$.

* *(6.8)* is Lemma S.1(b), with $`M_0`$ in place of $`M`$.

* *Lemma 6.3.* (a) $`\sum_ib_{n+1,i}\le\sum_i\min(2^{-m_{n+1}},A^{1-\epsilon}\langle i\rangle^{-M_0+0.1})\le C2^{-m_{n+1}(1-1.1/M_0)}`$, and $`K_{n+1}\le2^{m_{n+1}/(2M_0)}`$ by Lemma S.1(a); so the difference is again at most $`2^{-(1-2/M_0)m_{n+1}+C}`$. (b) $`D=(|b|+1)K_{n+1}\le C(f)2^{m_n/M_0}`$. (c) uses (6.8) only.

* *Section 6.5.* By (6.11) and the new form of Lemma 5.3 $`[\![F_n]\!]^{\rm a}_{n,\sigma_n-\delta_n}\le2^{-0.0723m_n}`$ remains true, since $`s(2g+3\epsilon)=2.3\cdot10^{-5}`$, $`\Upsilon_n^s=2^{10^{-6}m_n}`$ and $`-0.0724+2.4\cdot10^{-5}<-0.0723`$. For $`l\in\Lambda_n`$, $`h\in S_n`$ the inequalities $`𝔲_l\ge𝔲_h`$, $`𝔲_n^{\rm a-}\ge𝔲_h\langle h\rangle/Y_n`$ are replaced by (13.7),

```math
𝔲_h\langle h\rangle^2\le A^{-2\epsilon}Y_n^4\,𝔲_l,\qquad𝔲_h\langle h\rangle^2\le A^{-2\epsilon}Y_n^4\,𝔲_n^{\rm a-}.
```

*Proof.* If $`l`$ is far, then by (S.5), (13.4) and $`\langle h\rangle>Y_n\ge\langle l\rangle`$

```math
\frac{𝔲_h\langle h\rangle^2}{𝔲_l}=\frac{s_h}{s_l}\,\frac{\bar a_h}{\bar a_l}\langle h\rangle^2\le A^{-2\epsilon}\langle h\rangle^{0.1}\langle l\rangle^{1.1}\Bigl(\frac{\langle l\rangle}{\langle h\rangle}\Bigr)^{M_0}\langle h\rangle^2\le A^{-2\epsilon}\langle l\rangle^{3.2}\le A^{-2\epsilon}Y_n^4 .
```

For close $`l`$, and for the number $`𝔲_n^-=2^{-2.4m_n}`$, use $`𝔲_l\ge2^{-2.4m_n}`$ and $`a_h\langle h\rangle^2\le A^{1-\epsilon}\langle h\rangle^{2.1-M_0}\le Y_n^{-M_0/2}\le2^{-2.4m_n}`$. ∎ The last inequality gives also $`𝔲_h\le2^{-1.2m_n}`$ for $`h\in S_n`$, which is used in the estimate of $`\partial_m\theta_h^{(n+1)}`$. So in the estimates of $`\Delta^{\theta J}_{hl}`$, $`\Delta_{hl}^{\theta\theta}`$ for $`h\in S_n`$ the factors $`Y_n`$ and $`1`$ become $`A^{-2\epsilon}Y_n^4`$, and at the end we need $`CA^{-2\epsilon}Y_n^{8}2^{2gm_n}\varepsilon'\le2^{-0.7m_n}`$, which is true.

**Section 7.** In the proof of Lemma 7.1 the cases (1) and (2) use only $`𝒜_n=\{\langle j\rangle<𝗐_n\}`$ and (6.8). In case (3) ($`𝗐_n<32K_{n+1}`$) the inequality $`A^\kappa K_{n+1}\le A^{\kappa/2}`$ is Lemma S.1(c). The estimate of the measure uses (5.6) for the active modes. Lemma 7.2 does not change.

**Section 8.** In Lemma 8.1 only (8.1), (5.3) and the assumptions (i), (ii) of Lemma 4.5 depend on the $`a_j`$. The last ones are verified as in the proof of Lemma 5.1, with (5.5). We check (8.1). As $`j\notin𝒜_{n-1}`$ and $`\langle j\rangle\le Y_{n'}`$, $`a_j\le2^{-0.98999x^-}`$ by (13.6). In the first case therefore $`0.494995x^--0.6x'\le(\frac g2+10^{-7})x'`$, i.e. $`0.495x^--0.6x'\le0.6\cdot10^{-4}x`$, and $`G\le10^{-4}x`$. In the third case $`(a_j/𝔲_{n',j})^{1/2}\le2^{-0.494995x^-+0.6x'+10^{-7}x}`$, and again (8.1) follows. Section 8.2 does not change. In the proof of Proposition 8.2 the inequality $`\delta_nK_{n+1}\ge m_{n+1}`$ is Lemma S.1(a). In the proof of Lemma 8.3: $`\frac12a_j>2^{-m_{n'}}`$ implies $`\langle j\rangle\le2^{m_{n'}/(M_0-0.1)}\le Y_{n'}`$ by (S.11).

**Section 9.**

* *Lemma 9.1.* $`𝔲_l\langle l\rangle\le Y_n𝔲_n^{\rm a-}`$ $`(l\in S_n)`$ is replaced by (13.7), and $`Y_n`$ in the following estimates by $`A^{-2\epsilon}Y_n^4`$. $`\sum_{l\in S_n}𝔲_l\le𝔲_{n,*}`$, because $`a_l\le A^{1-\epsilon}\langle l\rangle^{-M_0+0.1}`$ and $`\langle l\rangle>Y_n`$.

* *Lemma 9.3.* $`|m|\le CA^{1-\epsilon}`$. (The inequality $`𝔲_{n,h}\le2^{-1.2m_n}\langle h\rangle^{-q}`$ follows for $`h\notin\Lambda_n^{\rm c}`$ from the definition of $`\Lambda_n^{\rm c}`$, as in [K].)

* *Section 9.2 and Lemma 9.6.* All modes of $`ℤ_N`$ become active, since $`𝗐_n\to\infty`$ by Lemma S.1(a), (b). In the proof of Lemma 9.6 we use $`K_{n+1}\le2^{m_{n+1}/(2M_0)}`$, Lemma S.1(a).

* *Proposition 9.5(b).* We use Lemma S.2 in place of Lemma 3.6: $`X(\theta)\in𝔻^{(2)}`$, $`|\zeta_j|\le A^{1/3}\tau_ja_j^{1/2}\le A^{2/3}a_j^{1/2}`$ and $`|A_\Xi|\le A^{3/2}`$ on $`𝔻^{(5)}`$, and $`|X_l-X_l'|\le\tau a_l^{1/2}`$ with $`\tau=C\mathrm{dist}_\infty(\theta,\theta')`$; as $`v_j^{1/2}\ge\frac12a_j^{1/2}`$, (b) follows.

* *Proposition 9.5(c).* The functions $`\varepsilon_j(L)`$ (here $`L`$ is a number, as in [K]) may depend on $`s`$ and on $`ℒ`$, but not on $`N`$, $`v`$ and the angles. We use Lemma 3.6 with $`M'=M_0/2`$ and $`\varpi=A^{0.4}`$. For $`\langle l\rangle>L`$ we have $`|X_l-X_l'|\le4a_l^{1/2}\le4A^{(1-\epsilon)/2}\langle l\rangle^{-M_0/2+0.05}\le L^{-M_0/8}\varpi\langle l\rangle^{-M_0/4}`$, and for $`\langle l\rangle\le L`$ $`|X_l-X_l'|\le C2^{-0.7m_\nu}a_l^{1/2}`$ as in [K]. So $`|\zeta_j(X)-\zeta_j(X')|\le C\bigl(2^{-0.7m_{\nu(L)}}+L^{-M_0/8}\bigr)`$ with a constant which does not depend on $`N,v`$, the angles and $`L`$, and the same is true for $`A_\Xi`$. We divide by $`v_j^{1/2}\ge\frac12a_j^{1/2}`$; for fixed $`j`$ this is a fixed positive number, and (c) follows.

**Section 10.** $`𝐮_N=(a_n^{1/2}\zeta_n)_{n\inℤ_N}`$.

* *Lemma 10.1.* We replace Lemma 3.6 by Lemma S.2. The functions $`G`$ are holomorphic on $`𝔻^{(4)}`$ (where $`|𝐦|\le CA^{1-\epsilon}<\frac12`$), and Cauchy's estimate with $`\eta_{𝔠}=a_{𝔠}^{1/2}e^{\mathrm i\varphi_{𝔠}}`$ gives in place of (10.1)

```math
\sum_{𝔠}a_{𝔠}^{1/2}\Bigl|\frac{\partial G_{𝔫}}{\partial X_{𝔠}}\Bigr|\le A^{1/3}\tau_{𝔫}\,a_{𝔫}^{1/2}\qquad(X\in𝔻^{(3)}).
```

So $`\bigl||𝗊_j|^2-|u_j|^2\bigr|\le3A^{1/3}\tau_ja_j`$, and $`|𝗊_j|^2\in(a_j^-,a_j^+)`$. The volume and the determinants are treated as in [K]; there the matrices are conjugated with the diagonal matrix of the numbers $`a_{𝔫}^{1/2}`$, whose size does not matter. In the estimate of the determinant $`t_{𝔫}=A^{1/3}\tau_{𝔫}`$, and by the second property in (13.4) the products $`\prod(1-t_{𝔫})`$ and $`\prod_{j\in J_1}(1+3\tau_j)`$ are at least $`(eY)^{-A^{1/3}}`$ and at most $`(eY)^{3A^{1/3}}`$. So Lemma 10.1 holds with the factor $`(eY)^{A^{1/4}}`$.

* *Section 10.2.* $`K_{n+1}`$ and $`𝗐_n`$ tend to infinity by Lemma S.1(a), (b). So the numbers $`n_\iota`$ exist; they depend only on $`f,ℒ,A,\iota`$. In the proof of Lemma 10.2 the factor $`(eY)^{A^{1/4}}`$ is sufficient.

* *Section 10.3.* By (S.10) $`\sum_j\langle j\rangle^{2\sigma}a_j<\infty`$ for all $`\sigma<\frac{M_\infty-1}2`$. So everything which is said there for $`\sigma<\frac{M-1}2`$ is true for these $`\sigma`$. In particular $`𝒦^{(r)}\to𝒦`$ uniformly in every such $`H^\sigma`$, and $`𝒦:𝕋^{ℤ}\toℋ`$ is continuous.

Everything else is the same. This proves (R′) and Theorem S1. ∎

*Proof of the Comments 1 and 4 for Theorem S1.* Comment 1: the conditions "$`m_0`$ large" have been formulated with $`f,C_*,\alpha_*`$. Comment 4: in part (i) we have $`b_n=s_n\bar a_n`$ with $`c_1\le s_n\le c_2`$, and (13.4), (S.10) are true for small $`A`$. In part (ii) $`b_n^{1/2}\gamma_n=(s_nb_n)^{1/2}\zeta_n=(s_n'\bar a_n)^{1/2}\zeta_n`$ with $`s_n'=s_nb_n/\bar a_n`$, and $`c_1s_n\le s_n'\le c_2s_n`$. In the proof of Lemma 13.1 for the sequence $`s'`$ in place of $`s`$ only the constants change; the variables $`s_n'`$ are independent (in general they are not identically distributed, but this is not used), and (13.2) holds with constants which depend on $`c_1,c_2`$.

## S.5 The invariant measure

Now $`\rho_A`$ is the distribution of the random function (S.4), and $`\bar a_n`$ in [P] is replaced by (S.2). By (S.3) $`\rho_A(ℋ)=1`$. $`ℋ`$ (for instance $`C^\infty(𝕋)`$) is a Borel set in $`H^1(𝕋)`$, and its Borel sets as a Fréchet space are the Borel sets of $`H^1(𝕋)`$ which are contained in it, since $`ℋ`$ is separable and the norms of the spaces $`H^\sigma`$, $`\sigma\geq1`$, are Borel functions on $`H^1(𝕋)`$ with values in $`[0,\infty]`$. So a measure on $`ℋ`$ is the same as a measure on $`H^1(𝕋)`$ for which the complement of $`ℋ`$ has the measure $`0`$. Let

```math
𝖶(w)=e^{ℒ(\log w)}\quad(w\ge1),\qquad\text{so}\quad\frac1{\bar a_n}=\frac{𝖶(\langle n\rangle)}A .
```

$`𝖶`$ is increasing and locally Lipschitz continuous, $`𝖶'(w)=𝖶(w)ℒ'(\log w)/w`$ for almost all $`w`$, and $`𝖶(w)\ge w^{M_0}`$.

**[P, Section 2].** The properties (U1)–(U4) are true, with constants depending on $`f,C_*,\alpha_*`$, if [P, (2.2)] is replaced by $`A^\epsilon\langle n\rangle^{-1.1}\le s_n\le A^{-\epsilon}\langle n\rangle^{0.1}`$, $`a_n=s_n\bar a_n`$. For (U1) see Section S.3. In (U2) the bound [P, (2.3)] does not contain the $`a_n`$, and the statement on the flows and the sets $`𝔻^{(5)},𝔻^{(6)}`$ is contained in Lemma S.2. For (U3), (U4) see Section S.4.

**[P, Section 3].** We prove [P, Proposition 3.1] for

```math
ℰ(u)=\sum_{|n|\le N}\frac{|u_n|^2}{\bar a_n}=\frac1A\sum_{|n|\le N}𝖶(\langle n\rangle)|u_n|^2 .
```

In part (i) of the proof the numbers $`\bar a_j`$ occur only in the quotients $`a_j/\bar a_j=s_j`$, and nothing changes. In part (ii) we have to prove [P, (3.3)] with

```math
\Psi(\lambda)=\frac1A\sum_n𝖶(\langle n\rangle)k_n(\lambda),\qquad|X_{𝔫}|\le6A^{(1-\epsilon)/2}\langle n\rangle^{1/20}\,𝖶(\langle n\rangle)^{-1/2}\ \text{ on }𝔻^{(6)}. \qquad(S.15)
```

Let $`\lambda,r,𝔫_i,n_i,w_i,\varsigma_i`$ be as in [P, Section 3]: $`𝔫_1,𝔫_2,\dots`$ are the letters of $`\lambda`$ which are left after the cancellation of pairs of conjugate letters, there are at least four of them, $`w_1\ge w_2\ge\dots`$, and $`w_1=|n_1|\le rw_2`$. In the following $`C=C(C_*,\alpha_*)`$.

*Case 1: $`w_3>w_1^{1/2}/(8r)`$.* As $`|D(\lambda)|\ge1`$ and $`A|\Psi(\lambda)|\le r𝖶(w_1)`$, (S.15) gives

```math
\frac{|\Psi|}{|D|}|X_{𝔫_1}X_{𝔫_2}X_{𝔫_3}|\le216\,r\,A^{\frac12-\frac32\epsilon}\,w_1^{3/20}\Bigl(\frac{𝖶(w_1)}{𝖶(w_2)}\Bigr)^{1/2}𝖶(w_3)^{-1/2}.
```

By (S.5) and $`w_1\le rw_2`$ the logarithm of $`𝖶(w_1)/𝖶(w_2)`$ is at most $`C_*(1+\log w_1)^{\alpha_*}\log r`$, and by Young's inequality, as in the proof of Lemma S.3, this is at most $`\log w_1+Cr`$. Moreover $`𝖶(w_3)^{-1/2}\le w_3^{-M_0/2}\le(8r)^{M_0/2}w_1^{-M_0/4}`$. So the right hand side is at most $`C^rA^{\frac12-\frac32\epsilon}w_1^{1-M_0/4}`$. As in [P] we sum over the positions of $`𝔫_1,𝔫_2,𝔫_3`$, over $`𝔫_1`$, $`𝔫_3`$ (at most $`6w_1`$ possibilities), the $`r-3`$ other letters and the sign of $`𝔫_2`$. By (S.15) $`\sum_{𝔫}|X_{𝔫}|\le CA^{(1-\epsilon)/2}`$. So these tuples contribute at most $`C^rA^{\frac12-\frac32\epsilon}(CA^{(1-\epsilon)/2})^{r-3}`$ to the inner sum in [P, (3.4)].

*Case 2: $`w_3\le w_1^{1/2}/(8r)`$.* As in [P] $`w_1\ge1024`$, and $`\sigma_3=\sum_{i\ge3}\varsigma_in_i`$ satisfies $`|\sigma_3|\le\frac18w_1^{1/2}\le\frac1{256}w_1`$, $`w_2\ge w_1-|\sigma_3|\ge\frac12w_1`$. By (S.5) $`𝖶(w_3)\le(w_3/w_1)^{M_0}𝖶(w_1)`$, hence

```math
r\,𝖶(w_3)\le r\,(8rw_1^{1/2})^{-M_0}\,𝖶(w_1)\le𝖶(w_1)/w_1 .
```

Let $`\varsigma_2=-\varsigma_1`$. As in [P] $`\sigma_3\ne0`$, $`|n_1-n_2|=|\sigma_3|`$ and $`|D(\lambda)|\ge|\sigma_3|w_1`$. Moreover

```math
|𝖶(w_1)-𝖶(w_2)|=\int_{w_2}^{w_1}\frac{𝖶(w)ℒ'(\log w)}w\,dw\le|\sigma_3|\,\frac{C_*(1+\log w_1)^{\alpha_*}\,𝖶(w_1)}{w_2}\le2C_*(1+\log w_1)^{\alpha_*}\,|\sigma_3|\,\frac{𝖶(w_1)}{w_1} .
```

*This is the cancellation of [P]; for $`𝖶(w)=w^M`$ it is the inequality $`|w_1^M-w_2^M|\le M|w_1-w_2|w_1^{M-1}`$.* So $`A|\Psi(\lambda)|\le(2C_*(1+\log w_1)^{\alpha_*}+1)|\sigma_3|𝖶(w_1)/w_1`$. If $`\varsigma_2=\varsigma_1`$, then $`|D(\lambda)|\ge w_1^2`$ as in [P], and $`A|\Psi(\lambda)|\le2𝖶(w_1)+r𝖶(w_3)\le3𝖶(w_1)`$ (the case $`n_1=-n_2`$, $`\sigma_3=0`$ is possible here, and it is included). In both cases

```math
\frac{|\Psi(\lambda)|}{|D(\lambda)|}\le\frac CA\,(1+\log w_1)^{\alpha_*}\,\frac{𝖶(w_1)}{w_1^2}. \qquad(S.16)
```

This replaces [P, (3.6)]. By (S.5) and $`\log\frac{w_1}{w_2}\le\frac{w_1-w_2}{w_2}\le\frac{2|\sigma_3|}{w_1}\le\frac14w_1^{-1/2}`$ we have $`𝖶(w_1)/𝖶(w_2)\le\exp\bigl(\frac14C_*(1+\log w_1)^{\alpha_*}w_1^{-1/2}\bigr)\le C`$. With (S.15)

```math
\frac{|\Psi|}{|D|}|X_{𝔫_1}X_{𝔫_2}|\le\frac CA(1+\log w_1)^{\alpha_*}\frac{𝖶(w_1)}{w_1^2}\cdot\frac{36A^{1-\epsilon}w_1^{1/10}}{(𝖶(w_1)𝖶(w_2))^{1/2}}\le CA^{-\epsilon}w_1^{-9/5}.
```

Since $`\sum_n\langle n\rangle^{-9/5}<\infty`$, these tuples contribute at most $`Cr^2A^{-\epsilon}(CA^{(1-\epsilon)/2})^{r-2}`$, as in [P].

For small $`A`$ the sum over $`r\ge4`$ of both contributions, multiplied by $`C_1^r`$, is at most $`CA^{1-2\epsilon}`$. This proves [P, (3.3)], and [P, Proposition 3.1]. ∎

*Another proof of [P, (3.3)].* A second proof for the variances (S.2), which uses no lower bound for the divisor except $`|D(\lambda)|\ge1`$ and no distinction by the size of $`w_3`$, is in Section 4 of the report `AUDIT-SMOOTH-DATA-C.md`.

**[P, Section 4].** Nothing has to be changed, except the following. In Section 4.2 $`\int\|u\|_{H^1}^2d\rho_A=\sum_n\langle n\rangle^2\bar a_n\le CA`$, because $`\bar a_n\le A\langle n\rangle^{-M_0}`$. In Section 4.4 $`ℋ`$ is the space defined in Section S.1. For every $`\sigma\ge1`$ the flow maps $`𝒳\cap H^\sigma`$ onto itself, so $`𝒳\capℋ`$ is invariant, in particular $`𝒳\cap C^\infty(𝕋)`$ if $`M_\infty=\infty`$. In the proof of (c) the maps $`𝒦`$ are continuous into every $`H^\sigma`$, $`\sigma<\frac{M_\infty-1}2`$, and Theorem S1(ii) replaces [K, Theorem 2]. We add one sentence to this proof (the published version of [P] contains it, too): *if $`\varphi\in𝒳`$ lies on the torus $`𝒦(𝕋^{ℤ})`$, then $`𝒦(𝕋^{ℤ})\subset𝒳`$.* In fact every orbit $`\{𝒦(\theta+t\widehat\omega):t\inℝ\}`$ is dense in $`𝒦(𝕋^{ℤ})`$ by (1.3) and Kronecker's theorem, and the torus contains $`\varphi`$, whose orbit meets the open set $`ℬ`$; so every orbit on the torus meets $`ℬ`$. Hence the image of the Haar measure under $`𝒦`$ is an invariant measure of the flow on $`𝒳`$. This proves Theorem S2. ∎

*Another construction.* Section 7 of the report `AUDIT-SMOOTH-DATA-C.md` derives (a), (b) and (d) from [P, Proposition 3.1] in a second way, with exactly invariant measures of the Galerkin systems and without a mean over the time.

*Proof of Comment 6.* Let $`\widetilde{ℒ}`$ be the function with $`\widetilde{ℒ}(0)=0`$, $`\widetilde{ℒ}'=M_0`$ on $`[0,t_0]`$ and $`\widetilde{ℒ}'=ℒ'`$ on $`(t_0,\infty)`$. We may assume $`C_*\ge M_0`$; then $`\widetilde{ℒ}`$ is convex and satisfies (S.1). The function $`ℒ-\widetilde{ℒ}`$ is constant on $`[t_0,\infty)`$, and it is bounded by $`M_0t_0+C_*(1+t_0)^{1+\alpha_*}`$. Let $`\bar a_n`$ belong to $`\widetilde{ℒ}`$, and let $`b_n=A\exp(-ℒ(\log\langle n\rangle))`$. Then $`c_1\bar a_n\le b_n\le c_2\bar a_n`$ with positive constants which depend only on $`C_*,\alpha_*,t_0`$, and Theorem S1 for the variances $`b_n`$ follows from Comment 4. For Theorem S2 we repeat the proof above. In (U1)–(U4) we take the sequence $`s_n'=s_nb_n/\bar a_n`$ of the proof of Comment 4 in place of $`s_n`$, so $`a_n=s_n'\bar a_n=s_nb_n`$; and we take $`ℰ(u)=\sum|u_n|^2/b_n`$, $`𝖶(w)=e^{ℒ(\log w)}`$. In part (i) of the proof of [P, Proposition 3.1] only the quotients $`a_j/b_j=s_j`$ occur. In part (ii) we use that $`𝖶`$ is nondecreasing, and that $`𝖶(w)e^{-\widetilde{ℒ}(\log w)}`$ lies between two positive constants. So (S.15) and all estimates in the Cases 1 and 2 which do not contain the difference $`𝖶(w_1)-𝖶(w_2)`$ remain true with other constants. The estimate of this difference does not change, because it uses only that $`𝖶`$ is nondecreasing and that $`ℒ'(t)\le C_*(1+t)^{\alpha_*}`$, which is assumed for all $`t\ge0`$. ∎

## S.6 Equations with a Fourier multiplier

Let $`𝖾\ge2`$ be a real number and $`V=(V_n)`$ a bounded real sequence, $`\|V\|=\sup_n|V_n|`$, $`𝖫_n=|n|^{𝖾}+V_n`$, such that the number $`𝖽`$ in [Q, (A.1)] is positive. We consider the equation [Q, (A.2)],

```math
\mathrm iu_t=|\partial_x|^{𝖾}u+V*u+f(|u|^2)u . \qquad(S.17)
```

**Theorem S3.** *(i) Theorem S1 is true for (S.17), with $`𝖫_n`$ in place of $`n^2`$ in (c). (ii) Let $`𝖾\le10^{14}`$. Then Theorem S2 is true for (S.17), if $`ℬ`$ is a certain ball around $`0`$ in $`H^{𝖾/2}(𝕋)`$ and $`𝒳`$ the union of the orbits which meet it. The numbers $`A_1,A_2`$ depend also on $`𝖾`$, on an upper bound for $`\|V\|`$ and on a positive lower bound for $`𝖽`$.* (Solutions are understood in the sense of Duhamel's formula, as in [Q]. Comment 2 after Theorem S2 has to be read with $`H^{𝖾/2}`$ and $`C(1+\|V\|)^{1/2}r_0`$ in place of $`H^1`$ and $`2r_0`$; what it says on the set $`0.9r_0<\|\varphi\|_{H^1}<r_0`$ is proved there only for (1.1).)

By [Q, Corollary 1] this is true for all $`V`$ with $`\sup V_n-\inf V_n<1`$. So Theorem S3 contains also equations with a cubic nonlinearity for which no integrable structure is known, for instance $`\mathrm iu_t=\partial_x^4u\pm|u|^2u`$, and $`\mathrm iu_t=-u_{xx}+V*u\pm|u|^2u`$ with $`\sup_n|V_n|<\frac12`$, if $`V`$ is not constant.

*Proof of (i).* We carry out the changes of [Q, Sections A.1–A.3] and those of Sections S.3, S.4. The two lists are independent of each other, with the following exceptions. (Some places occur in both lists, for instance Lemmas 5.4, 6.2(b), 8.1 and 9.3, Sections 6.1, 8.2, 9 and 10.3, and Proposition 9.5. There one list concerns only the numbers $`𝖫_j`$ and the indices with $`|k|=4`$, the other one only the size of the $`a_j`$ and of $`K_n`$. The inequality $`4\le K_{n+1}`$ in [Q, Section A.3, (iv)] follows from Lemma S.1(a).) *Lemma S.2:* the gain $`8/\langle n\rangle`$ for good $`\lambda`$ becomes $`(c_1\langle n\rangle)^{-1}`$, and for bad $`\lambda`$ $`|D|^{-1}\le𝖽^{-1}`$; the bad $`\lambda`$ have four letters $`𝔠`$ with $`\langle𝔠\rangle\ge\frac12\langle n\rangle`$, as before. *Lemma 5.5(b):* $`𝖯_{0,n}`$ is defined as in [Q]; in the proof only $`|k|\ge6`$ is used, with the numbers in Section S.4. *Lemma 6.3(c)* is replaced by the statement in [Q]; its proof uses only (6.6). The constants $`C_1`$ in (5.2), those in (3.7), and those of Lemma 3.6, also where it is used with $`M'=M_0/2`$ in Proposition 9.5(c), depend now also on $`𝖾,\|V\|,𝖽`$; in part (B) of the proof of Lemma S.2 we use that by [Q, Lemma A.1(b)] a monomial with $`r=4`$, $`k\ne0`$ has no pair of conjugate letters.

*Proof of (ii).* *The flow.* $`H^{𝖾/2}(𝕋)`$ is an algebra, and the linear part of (S.17) generates a group of unitary operators in it. The mass and $`\sum𝖫_n|u_n|^2+P(u)`$ are conserved, and $`\sum(1+|n|^{𝖾})|u_n|^2\le\sum𝖫_n|u_n|^2+(1+\|V\|)\sum|u_n|^2`$. So [P, Section 4.1] remains true with $`H^{𝖾/2}`$ in place of $`H^1`$ and $`\sigma\ge𝖾/2`$ in place of $`\sigma\ge1`$, and so do Sections 4.2–4.4 (the radius $`r_0`$ of the ball $`ℬ`$ depends on $`f`$, $`𝖾`$ and $`\|V\|`$, and the bound $`2r_0`$ becomes $`C(1+\|V\|)^{1/2}r_0`$); note that $`\int\|u\|_{H^{𝖾/2}}^2d\rho_A=\sum_n\langle n\rangle^{𝖾}\bar a_n\le CA`$, and $`ℋ\subset H^{𝖾/2}`$.

*Proposition 3.1 of [P].* Only [P, (3.3)] has to be proved again. In [P, (3.4)] we sum only over the monomials which occur in the generating functions. They satisfy $`|D(\lambda)|\ge𝖽_1:=\min(𝖽,\frac14)`$ by [Q, Section A.2], and [P, (2.3)] holds with a constant $`C_1`$ which depends also on $`𝖾,\|V\|,𝖽`$. In Case 1 of Section S.5 we use $`|D|\ge𝖽_1`$ in place of $`|D|\ge1`$. In Case 2 let first $`w_1\ge\|V\|^2`$. We have $`\sum_{i\ge3}|n_i|^{𝖾}\le r\bigl(w_1^{1/2}/(8r)\bigr)^{𝖾}\le\frac1{64}w_1^{𝖾/2}\le\frac1{64}w_1^{𝖾-1}`$, and $`|\sum_nV_nk_n(\lambda)|\le r\|V\|\le\frac18w_1^{1/2}\|V\|\le\frac18w_1`$. If $`\varsigma_2=-\varsigma_1`$, then $`n_1`$ and $`n_2`$ have the same sign, $`\bigl||n_1|-|n_2|\bigr|=|\sigma_3|\ge1`$, and $`x^{𝖾}-y^{𝖾}\ge(x-y)x^{𝖾-1}`$ for $`x\ge y\ge0`$ gives

```math
|D(\lambda)|\ge|\sigma_3|w_1^{𝖾-1}-\tfrac1{64}w_1^{𝖾-1}-\tfrac18w_1\ge\tfrac12|\sigma_3|\,w_1 .
```

If $`\varsigma_2=\varsigma_1`$, then $`|D(\lambda)|\ge w_1^{𝖾}-\frac1{64}w_1^{𝖾-1}-\frac18w_1\ge\frac12w_1^2`$. So (S.16) is true with another constant $`C`$, and the rest of Case 2 does not change. Finally let $`w_1<\|V\|^2`$ in Case 2. Then $`A|\Psi(\lambda)|\le r𝖶(\|V\|^2)`$, $`|D|\ge𝖽_1`$ and $`|X_{𝔫_i}|\le6A^{(1-\epsilon)/2}w_1^{1/20}`$ for $`i=1,2,3`$; as there are only finitely many possibilities for $`𝔫_1`$ and $`𝔫_3`$, these tuples contribute at most $`C^rA^{\frac12-\frac32\epsilon}(CA^{(1-\epsilon)/2})^{r-3}`$, as in Case 1. Here $`𝖶(\|V\|^2)\le\exp\bigl(C_*(1+2\log\|V\|)^{1+\alpha_*}\bigr)`$, so the constant depends on $`ℒ`$ only through $`C_*,\alpha_*`$. ∎

## S.7 What this does and does not settle

1. For the equation (1.1) with $`f(0)=0`$, $`f'(0)\ne0`$, that is, in one space dimension, and for small data, we have shown the following: there are Gaussian measures $`\rho_A`$ with small variances on $`C^\infty(𝕋)`$, whose support is the whole space, such that all functions outside a set of small $`\rho_A`$-measure lie on invariant tori of full dimension in $`C^\infty(𝕋)`$, and there are invariant probability measures on $`C^\infty(𝕋)`$ which are absolutely continuous with respect to these Gaussian measures and close to them in total variation. So in the question of Bourgain which is quoted in [P, Section 1] "smooth" can be understood as "infinitely differentiable"; this point was left open in [P, Section 5, item 2]. This question is a programme, to find non-trivial invariant measures on smooth functions for equations which are not integrable, and not a single statement. Our result is one answer, for small data, in one space dimension, and with measures which are close to Gaussian measures with small variances. Bourgain mentions measures which come from KAM-type results as known. By Theorem S2(c) $`\mu_A`$ can also be chosen as an integral over invariant tori of this type. As far as we know the new point is that these tori fill a set of almost full measure with respect to a Gaussian measure whose support is the whole space $`C^\infty(𝕋)`$, and that the integral over them can be taken such that it is absolutely continuous with respect to this Gaussian measure and close to it. S. Kuksin asks in the text of 1998 which is quoted in [P, Section 1] (p. 823) also "is it true that high Sobolev norms of typical solutions for a non-integrable Hamiltonian PDE grow with time unboundedly"; for typical small data in the sense of $`\rho_A`$ Theorem S1(b) says that for (1.1) they do not grow. Other space dimensions, and other equations than (1.1) and (S.17), are not treated here; for some results of other authors see below. In Theorem S3 the boundary conditions are periodic and $`V`$ is a Fourier multiplier; a potential $`V(x)`$, a multiplier with $`𝖽=0`$ in [Q, (A.1)], and a dispersion of order $`𝖾<2`$ are not covered.

2. The restrictions of [K] and [P] remain: the exceptional set is not described, and nothing is said about large data. For a given sequence of variances with a fixed shape $`ℒ`$ the number $`A`$ has to be small, and in fact it has to be extremely small. Assertion (b) of Theorem S1 for $`n=3`$ can be true with a probability close to $`1`$ only if $`A\le C(f)\exp(-ℒ(\log3))`$, and by (S.1) this is at most $`C(f)3^{-10^{15}}`$: the term $`f'(0)u_1^2\bar u_{-1}`$ in the equation for $`u_3`$ changes $`|u_3|^2`$ by about $`\frac14|f'(0)||u_1|^2|u_{-1}||u_3|`$, and $`\bar a_1=\bar a_{-1}=A`$, $`\bar a_3=A\exp(-ℒ(\log3))`$. So the theorems are statements on the limit $`A\to0`$ for a fixed function $`ℒ`$. The density $`h_A`$ is $`0`$ almost everywhere outside $`𝒳`$, and for the measure which we construct, with a small number $`r_0`$, also on an open subset of $`𝒳`$ (Comment 2 after Theorem S2). We do not know whether there is an invariant probability measure with (a) and (b) whose density is positive almost everywhere on $`𝒳`$. The measure $`\mu_A`$ which we construct is not ergodic (see (c)), and we do not claim that an invariant measure with (b) is unique.

3. Not covered are variances for which the slope $`ℒ'(t)`$ is not bounded by $`C(1+t)^\alpha`$ with some $`\alpha<1`$, for instance $`\exp(-c(\log\langle n\rangle)^2)`$ with any $`c>0`$, and in particular typical data in Gevrey classes or analytic data. For the equation (1.1) J. Bernier and M. Procesi have constructed tori whose parameters decrease faster than exponentially, not through typical initial data; for the quintic equation with a random convolution potential L. Biasco, L. Corsi, G. Gentile and M. Procesi have treated most initial data with a subexponential decay. (Added on 30 December 2026: for the variances $`\exp(-2\lambda_0-2|n|^\theta)`$ with $`0<\theta\le\frac1{100}`$ and large $`\lambda_0`$, for which typical data belong to a Gevrey class, an invariant probability measure which is absolutely continuous with respect to the Gaussian measure is constructed in `INDEPENDENT-PROOF.md`, without invariant tori.) See [K, Section 12].

4. The results are only as reliable as [K] and [P] (and [Q] for Section S.6), since their complete proofs are used.

*What is due to others.* See [K, Section 12] and [P, Section 6]. In the paper of 1998 in which J. Bourgain asked the question ("On nonlinear Schrödinger equations", Publ. Math. IHES S88 (1998), 11–21; see [P, Section 1]) he expects on p. 20 examples of equations "in which (inf. dimensional) invariant tori fill a part of phase space of positive Gibbs measure"; he has in mind equations with a typical multiplier as external parameter and a smoothing nonlinearity. In (1.1) there is no external parameter and the nonlinearity is not smoothing. The Gaussian measures considered here are not the Gibbs measure: they are carried by smooth functions. For the Benjamin–Ono equation, which is integrable, M. Sy ("Invariant measure and long time behavior of regular solutions of the Benjamin–Ono equation", arXiv:1601.05055) constructed an invariant measure which is concentrated on $`C^\infty(𝕋)`$ (Theorem 1.2), by the method of damped and randomly forced equations; according to the abstract this applies also to other equations with infinitely many conservation laws, for instance to the cubic Schrödinger equation in one dimension. He writes in the introduction (version 2, p. 2): "Concerning the space C∞, an obstruction to the construction of an invariant Gaussian type measure is the non-existence of a conservation law compatible with the regularity of that space." In Theorem S2 there is no such conservation law either; its place is taken by the quadratic form $`ℰ`$ of the Gaussian measure, which for the Galerkin systems is nearly constant for all times along most orbits, uniformly in the number of modes ([P, Proposition 3.1]). For equations which are not integrable invariant measures on Sobolev spaces of finite order have been obtained by similar methods; see M. Sy, arXiv:1905.03866, and the other papers which are quoted in [P, Section 6]. If the equation is allowed to depend on the order of smoothness, there are also Gaussian measures which are invariant because a norm of high order is conserved: for the fractional Benjamin–Bona–Mahony equation with a dispersion of order $`\gamma`$ the Gaussian measure which belongs to the norm of $`H^{\gamma/2}(𝕋)`$ is invariant (G. Genovese, R. Lucà, N. Tzvetkov, arXiv:2103.04408v3, abstract). For a fixed equation this gives a measure on functions of a certain finite order of smoothness, but nothing on $`C^\infty(𝕋)`$. We have not found in the literature an invariant measure on $`C^\infty(𝕋)`$ for an equation (1.1) which is not integrable, except for measures which are carried by the known invariant tori of KAM type; our search was short.
