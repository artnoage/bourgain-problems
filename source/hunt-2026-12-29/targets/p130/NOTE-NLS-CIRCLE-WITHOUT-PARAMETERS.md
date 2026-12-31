*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. The text is self-contained; it continues `RESULT.md`, `NOTE-NLS-RANDOM-POTENTIAL.md`, `NOTE-GIVEN-DATUM.md`, `NOTE-LATTICE-WITHOUT-PARAMETERS.md`, `NOTE-MARYLAND-MODEL.md` and `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md` in this folder. Six other AI agents, who had no part in writing the text, audited it, each of them a part: `AUDIT-NLS-CIRCLE-1.md` (Sections 2 and 3), `AUDIT-NLS-CIRCLE-2.md` (Sections 4 and 5), `AUDIT-NLS-CIRCLE-3.md` (Sections 6 and 7), `AUDIT-NLS-CIRCLE-4.md` (Sections 8 and 9), `AUDIT-NLS-CIRCLE-5.md` (Sections 1.1, 10 and 13), `AUDIT-NLS-CIRCLE-6.md` (the architecture of the proof, all exponents and the order of their choice, Sections 0, 1, 11 and 12, the literature). They found no gap and no error in the mathematics. There is no independent reconstruction of the proof, which is long (more than 200 kB). The reports contain second derivations of critical steps: Lemma 3.4(b) and the steps (3), (4) in the proof of Proposition 3.5 (report 1), Lemmas 4.5 and 5.5 (report 2), the estimate (6.12) and Lemmas 7.1 and 7.2 (report 3), Lemma 8.1 (reports 4 and 6), Proposition 8.2 (report 6), and Lemma 10.1 (report 5). The corrections of the auditors are made in this version. They concern explanations and half-sentences in the proofs, a hypothesis in Lemma 5.2 which had been used without being named, the wording of Sections 0, 1.2, 3 and 11, a list of places in Section 13.3, and references (results on long times, also with Dirichlet conditions, are added in Section 12); the size of the number $`A_0(f,M)`$ is now discussed in Section 11, item 3. No theorem and no estimate has changed. It is not refereed, and no human has checked it. For display on GitHub the formulas have another typographic form than in the audited version, and the text is divided into five files. sha256 of the version that was audited: f50d5e5fe0cbe084bdd659a85e4d55eff4eced12f33b489ac20935b8ba968c0a.*

# The nonlinear Schrödinger equation on the circle without external parameters: invariant tori of full dimension through typical initial data with polynomially decaying Fourier coefficients

**Addendum.** `ADDENDUM-NLS-CIRCLE-FOURIER-MULTIPLIERS.md` extends Theorems 1 and 2 to equations with a fixed bounded Fourier multiplier $`V`$, if the divisors of four waves are bounded away from $`0`$ (for example if $`\sup_n|V_n|<\frac12`$), and to dispersion of real order at least two. It has its own audit.

**Continuation** (added on 30 December 2026). `../p138/NOTE-INVARIANT-MEASURE.md` uses these tori to construct an invariant probability measure for (1.1) which is absolutely continuous with respect to a Gaussian measure on a Sobolev space of any given order. `../p138/NOTE-SMOOTH-DATA.md` extends Theorems 1 and 2, and this result, to a class of random data whose variances decrease faster than every power of $`1/\langle n\rangle`$, so that the data are infinitely differentiable.

**Dirichlet boundary conditions** (added on 30 December 2026). `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` proves a theorem of the same type for the equation on an interval with Dirichlet boundary conditions. The odd functions, which correspond to them, form a null set for the measures of this note.

**Contents.** The text is one proof. It is divided into five files, because GitHub shows only a limited number of formulas in one file.

| Section | File |
|---|---|
| 0. Summary | this file |
| 1. Results | this file |
| 2. The Hamiltonian and the mass | this file |
| 3. A normal form without small divisors | this file |
| 4. Series, quasi-norms and flows | [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-2.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-2.md) |
| 5. Numbers, modes, and the initial Hamiltonian | [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-3.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-3.md) |
| 6. One step | [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-4.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-4.md) |
| 7. The probability of small divisors | [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-4.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-4.md) |
| 8. The weak terms and the good set | [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-4.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-4.md) |
| 9. The tori for finite $`N`$ | [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md) |
| 10. The law of the parameters, and the limit $`N\to\infty`$ | [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md) |
| 11. What this does and does not settle | [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md) |
| 12. What is due to others | [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md) |
| 13. Gaussian data: proof of Theorem 2 | [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md) |

## 0. Summary

We study the nonlinear Schrödinger equation

```math
\mathrm iu_t=-u_{xx}+f(|u|^2)u\qquad\text{on }𝕋=ℝ/2\piℤ,\qquad f(y)=\sum_{p=1}^df_py^p,\quad f_p\inℝ,\quad f'(0)\ne0 .
```

There is no potential, no Fourier multiplier and no other parameter in the equation, and the frequencies $`n^2`$ of the linear equation are completely resonant.

* **Theorem 1.** Let $`M\ge10^{15}`$, let $`A>0`$ be small, and let the initial data be $`u(0,x)=\sum_n(A\langle n\rangle^{-M})^{1/2}\zeta_ne^{\mathrm inx}`$, where the $`\zeta_n`$ are independent and uniformly distributed on the annulus $`\frac12\le|\zeta|^2\le1`$. Then with probability at least $`1-A^{1/1000}`$ the solution is almost periodic in time with values in $`H^\sigma`$ for all $`\sigma<\frac{M-1}2`$, it lies on an invariant torus of full dimension on which the flow is conjugate to a linear flow with rationally independent frequencies, and
```math
\bigl||u_n(t)|^2-|u_n(0)|^2\bigr|\le5A^{1/2}|u_n(0)|^2\qquad\text{for all }n\inℤ\text{ and all }t\inℝ .
```

* **Theorem 2.** The same is true, with probability at least $`1-A^{10^{-6}}`$, for the usual Gaussian random data $`u(0,x)=\sum_n(A\langle n\rangle^{-M})^{1/2}\gamma_ne^{\mathrm inx}`$ with independent standard complex Gaussian variables $`\gamma_n`$.

So for these data the actions of the linear equation are almost conserved for all times, and the tori have actions which decrease only like a power of $`1/\langle n\rangle`$ (from below and from above). The equation with small typical initial data was proposed by J. Bourgain in 1996, in a paper on Dirichlet boundary conditions, as "a natural example" for a scheme of this kind, with the aim of stability for long times (Geom. Funct. Anal. 6, p. 214–215; see Section 12). The theorems of this note concern periodic boundary conditions; the proof does not cover the Dirichlet problem. In the paper of J. Bernier and M. Procesi (arXiv:2610.26044v1, 19 October 2026), who construct the first tori of full dimension for the non-integrable equation, parameterized by sequences of actions which decrease faster than exponentially, the first of these two properties is called a "still fully open" problem, apart from a case with a random convolution potential, and tori with the second property are said to "add serious issues related to the singularity of the divisors". The exact quotations are in Section 12. (Added on 30 December 2026: an earlier theorem of J. Geng on tori of full dimension, under an additional assumption on the frequencies, is quoted there, too.) The theorems give no information about the exceptional data, for instance about data with finitely many Fourier modes. The number $`10^{15}`$ has no significance. "Small" means $`0<A\le A_0(f,M)`$, and $`A_0(f,M)\le C(f)3^{-M}`$ is extremely small. See Section 11.

*The proof.* As in [D] and [E] the torus is constructed through the given point, and the initial data are the only parameters. The frequency of the mode $`n`$ is, up to a common summand which depends on the mass, $`n^2-f'(0)|u_n|^2+\dots`$; a change of the parameter $`|u_n(0)|^2`$ of a high mode $`n`$ moves the frequencies by $`A\langle n\rangle^{-M}`$ only. This is the main difficulty: for a combination $`\sum k_j\omega_j`$ with $`\sum k_jj^2=0`$, all of whose modes satisfy $`|j|\ge n`$, a change of the actions of these modes gives only lower bounds which are smaller than $`A\langle n\rangle^{-M}`$, whereas the usual estimates for the iteration need lower bounds for all combinations at the same time. The main points are the following.

1. *A normal form with a gain for high modes (Section 3).* A first transformation uses only divisors which are non-zero integers. After it a non-integrable monomial which contains a mode $`w_1`$ with a non-zero index contains at least three further modes $`\ge cw_1^{1/2}`$, up to terms which are smaller by a high power of $`w_1^{-1/2}`$; the reason is an elementary fact on the equations $`\sum k_n=\sum nk_n=\sum n^2k_n=0`$ (Lemma 3.2). The dependence of the integrable terms on the action of a high mode $`i`$ has the additional factor $`1/\langle i\rangle`$.

2. *Modes enter one after the other (Sections 5, 6).* At the generation $`n`$ with the scale $`2^{-m_n}`$ only the modes below a certain bound $`Y_n`$ are treated as dynamical variables. The actions of the other modes ("spectators") are parameters of the Hamiltonian; they remain exactly constant under the transformations of this generation. The norms contain the first and second derivatives with respect to the actions of the spectators, with weights which are preserved by Poisson brackets, and which are just sufficient at the moment when a spectator becomes a dynamical variable.

3. *Weak terms (Section 8).* A resonant term whose index $`k`$ contains only modes $`j`$ with small actions $`a_j<2^{-0.99m_n}`$ is not removed at the generation $`n`$: the actions of its own modes move its divisor only by about $`|k|\max_ja_j`$, which is hardly larger than the number $`\chi_{n+1}\approx2^{-1.001m_n}`$ that is needed for the removal, and for the influence of the other actions we use only bounds from above. It is kept, and it is small because of the point 1. It is removed later, when one of its modes has become active.

4. *Small divisors (Section 7).* For the divisor with the index $`k`$ the parameters $`v_i`$ and $`v_{i'}`$ are changed in opposite directions, where $`i`$ is a certain mode of $`k`$ and $`i'`$ a suitable second mode, for instance one which does not occur in $`k`$. So the contribution of the mass is cancelled, and the derivative of the divisor is at least $`\frac14|f'(0)|`$.

5. *Transfer of the law (Section 10).* The parameters of the iteration are the actions of the transformed initial point. The transformation preserves the volume, and the density of the marginal distribution of the modes $`\le Y`$ is at most $`(eY)^{A^{1/3}}`$ times the one of the uniform distribution, by Jacobi's identity for complementary minors. The bad sets of the generation $`n`$ depend only on the modes $`\le Y_n`$. So their probability can be calculated with the uniform distribution.

6. *Gaussian data (Section 13).* The law of $`|\gamma_n|^2`$ is a mixture of uniform distributions on intervals $`[\frac12s,s]`$. For fixed values $`s_n`$ of these numbers we have the situation of Theorem 1 with $`As_n\langle n\rangle^{-M}`$ in place of $`A\langle n\rangle^{-M}`$, and the proof of Theorem 1 is so robust that it works, for given small $`A`$, for all sequences $`(s_n)`$ outside a set of small probability.

**Conventions.** [A] is `RESULT.md` with its list `CORRECTIONS.md`, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`, [D] is `NOTE-GIVEN-DATUM.md`, [E] is `NOTE-LATTICE-WITHOUT-PARAMETERS.md`, [F] is `NOTE-MARYLAND-MODEL.md`, [G] is `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`; all are in this folder. The present text is self-contained; nothing from these notes is quoted in the proofs, but some ideas (the torus through a given point; quasi-norms with an exponent $`s<1`$) have been taken from [B], [D] and [E]. $`C,c`$ denote positive constants which may change from line to line; they are absolute, or they depend only on the quantities which are indicated. $`\langle n\rangle=\max(1,|n|)`$. The letter $`n`$ denotes a mode in Sections 1–3, and the number of a generation in Sections 5–10; in Sections 10.3 and 13 it denotes also a mode. $`Y_{(n)}`$ in Section 6.3 is a function and $`Y_n`$ a number. $`𝒩`$ denotes the quadratic Hamiltonian, the set of new modes in Lemma 4.5 and the set of indices in (6.10). The number $`p`$ in the proof of Lemma 7.2 has nothing to do with $`p_{n,i}`$ or with $`p=4q`$. $`\theta_n`$ (or $`\theta_h`$) are angles, $`\theta_*`$ is the angle which is conjugate to the mass $`m`$; $`m_n`$ are the exponents of the scales.

## 1. Results

### 1.1 The equation and the data

Let $`𝕋=ℝ/2\piℤ`$. We consider the nonlinear Schrödinger equation

```math
\mathrm iu_t=-u_{xx}+f(|u|^2)u,\qquad x\in𝕋,\qquad f(y)=\sum_{p=1}^df_py^p,\quad f_p\inℝ,\quad b:=f_1=f'(0)\ne0. \qquad(1.1)
```

There are no parameters in the equation; $`f`$ is fixed. For $`n\inℤ`$ let $`\langle n\rangle=\max(1,|n|)`$. We write $`u(t,x)=\sum_nu_n(t)e^{\mathrm inx}`$, and $`\|u\|_{H^\sigma}^2=\sum_n\langle n\rangle^{2\sigma}|u_n|^2`$. The initial data are random,

```math
u(0,x)=\sum_{n\inℤ}a_n^{1/2}\zeta_n\,e^{\mathrm inx},\qquad a_n=A\langle n\rangle^{-M},\quad0< A\le1, \qquad(1.2)
```

where the $`\zeta_n`$ are independent and uniformly distributed, with respect to the area, on the annulus $`\{\zeta\inℂ:\frac12\le|\zeta|^2\le1\}`$. (So $`|\zeta_n|^2`$ and $`\arg\zeta_n`$ are independent and uniformly distributed on $`[\frac12,1]`$ and on the circle.) $`𝐏`$ is the distribution of $`\zeta`$. The data belong to $`H^\sigma`$ for all $`\sigma<\frac{M-1}2`$, and never to $`H^{(M-1)/2}`$. $`𝕋^{ℤ}`$ has the product topology. $`ℤ^{ℤ}_{\rm fin}`$ is the set of the $`k\inℤ^{ℤ}`$ with finite support.

**Theorem 1.** *Let $`f`$ be as in (1.1), and let $`M\ge M_0:=10^{15}`$. There is $`A_0=A_0(f,M)>0`$ such that for $`0<A\le A_0`$ with probability at least $`1-A^{1/1000}`$ the following is true.*

*(a) (Invariant torus of full dimension.) There are $`\widehat\omega\inℝ^{ℤ}`$ with*

```math
k\cdot\widehat\omega=\sum_nk_n\widehat\omega_n\ne0\qquad\text{for all }k\inℤ^{ℤ}_{\rm fin}\setminus\{0\}, \qquad(1.3)
```

*a point $`𝗑\in𝕋^{ℤ}`$ and an injective map $`𝒦:𝕋^{ℤ}\to\bigcap_{\sigma<(M-1)/2}H^\sigma`$, continuous into every $`H^\sigma`$, $`\sigma<\frac{M-1}2`$, such that for every $`\theta\in𝕋^{ℤ}`$ the function $`t\mapsto𝒦(\theta+t\widehat\omega)`$, $`t\inℝ`$, is a solution of (1.1), and such that $`u(t)=𝒦(𝗑+t\widehat\omega)`$ is the solution with the initial value (1.2). It is an almost periodic function of $`t`$ with values in $`H^\sigma`$, and its orbit is dense in the compact set $`𝒦(𝕋^{ℤ})`$.*

*(b) (Actions.) For all $`n\inℤ`$ and all* $`\theta\in𝕋^{ℤ}`$

```math
\bigl||𝒦_n(\theta)|^2-|u_n(0)|^2\bigr|\le5A^{1/2}\,|u_n(0)|^2; \qquad(1.4)
```

*in particular $`\bigl||u_n(t)|^2-|u_n(0)|^2\bigr|\le5A^{1/2}|u_n(0)|^2`$ for all $`n\inℤ`$ and all $`t\inℝ`$. More precisely $`𝒦_n(\theta)=v_n^{1/2}e^{-\mathrm i\theta_n}(1+g_n(\theta))`$ with numbers $`v_n>0`$ and continuous functions $`g_n`$ on $`𝕋^{ℤ}`$, $`|g_n|\le A^{1/2}`$.*

*(c) (Frequencies.) There is $`\omega_*\inℝ`$, $`|\omega_*|\le A^{1/4}`$, such that for all* $`n\inℤ`$

```math
|\widehat\omega_n-n^2-\omega_*|\le\frac{2A^{1/25}}{\langle n\rangle}. \qquad(1.5)
```

**Corollary.** *Let $`M\ge M_0`$. For almost all $`\zeta`$ there is $`l_0(\zeta)`$ such that for all $`l\ge l_0(\zeta)`$ the assertions (a)–(c) are true for the initial data (1.2) with $`A=2^{-l}`$.*

*Proof.* $`\sum_l2^{-l/1000}<\infty`$, and the lemma of Borel and Cantelli. ∎

In Theorem 1 all $`|u_n(0)|^2`$ are between $`\frac12a_n`$ and $`a_n`$. In the usual Gaussian random Fourier series infinitely many of the numbers $`|u_n(0)|^2/(A\langle n\rangle^{-M})`$ are very small, and infinitely many are large. The theorem remains true for them.

**Theorem 2.** *Let $`f`$ be as in (1.1), $`M\ge M_0`$, and*

```math
u(0,x)=\sum_{n\inℤ}(A\langle n\rangle^{-M})^{1/2}\,\gamma_n\,e^{\mathrm inx} \qquad(1.6)
```

*with independent standard complex Gaussian variables $`\gamma_n`$ $`(𝐄\gamma_n=0`$, $`𝐄\gamma_n^2=0`$, $`𝐄|\gamma_n|^2=1)`$. There is $`A_1=A_1(f,M)>0`$ such that for $`0<A\le A_1`$ with probability at least $`1-A^{10^{-6}}`$ the assertions (a), (b), (c) of Theorem 1 are true for the solution with the initial value (1.6). In particular with this probability the solution is almost periodic in time, and*

```math
\bigl||u_n(t)|^2-|u_n(0)|^2\bigr|\le5A^{1/2}|u_n(0)|^2\qquad\text{for all }n\inℤ,\ t\inℝ. \qquad(1.7)
```

*For almost all $`(\gamma_n)`$ the assertions (a), (b), (c) are true for all $`A=2^{-l}`$, $`l\ge l_0((\gamma_n))`$, and the set of those $`A\in(0,1)`$ for which they are not all true has the density $`0`$ at $`A=0`$. The same results hold if the $`\gamma_n`$ are independent and uniformly distributed in the unit disc.*

The proof is given in Section 13. It uses the whole proof of Theorem 1.

### 1.2 Comments

1. *The type of the statement.* We do not prescribe the actions or the frequencies of a torus. We prescribe the initial value, which is random, and show that with a probability close to $`1`$ it lies on an invariant torus of full dimension. So the union of these tori has nearly full measure with respect to the distribution of the data (1.2), which is a product measure on the set $`\{\frac12a_n\le|u_n|^2\le a_n\text{ for all }n\}`$, and with respect to the Gaussian measure in the case of Theorem 2. About the exceptional data nothing is said.

2. *Actions with a polynomial decay.* By (1.4) the tori of Theorem 1 satisfy a two-sided estimate $`\frac13a_n\le|𝒦_n(\theta)|^2\le2a_n`$ with $`a_n=A\langle n\rangle^{-M}`$. (For the tori of Theorem 2 see Remark 1 at the end of Section 13.) In Bourgain's papers of 1996 and 2004 the tori have actions with a much faster decay. In 1996 he writes that his argument "would need to be considerably refined to reach a more realistic decay" (p. 202), and in 2004 he says about lattice systems with random frequencies that "the problem is apparently open under the assumption of polynomial decay" (p. 243). For equations with a random Fourier multiplier or with a random potential this has been considered by several authors and in other notes of this series. Here the equation has no parameters at all.

3. *All times.* For solutions of (1.1) with small random initial data and a finite regularity the actions are known to be nearly constant for times of the order $`A^{-r}`$ with any given $`r`$, if the data are sufficiently smooth. For the question whether this is true for all times see Section 12. By (1.4) and (1.7) $`\sup_{t\inℝ}\|u(t)\|_{H^\sigma}\le(1+3A^{1/2})\|u(0)\|_{H^\sigma}`$ for every $`\sigma<\frac{M-1}2`$. So for these data there is no growth of the Sobolev norms.

4. *The number* $`M_0`$ has no significance. (The number $`A_0(f,M)`$ is extremely small, at most $`C(f)3^{-M}`$; see Section 11, item 3.) We have not tried to find a good value of $`M_0`$; the proof needs $`M`$ to be large in comparison with the number $`q=10^8`$, which in turn is large in comparison with the reciprocal of the smallest margin in a list of inequalities for exponents.

5. *The lower bound* $`|\zeta_n|^2\ge\frac12`$ can be replaced by $`|\zeta_n|^2\ge\alpha_0`$ with a fixed number $`\alpha_0\in(0,1)`$ (with the obvious changes); it is used only to simplify the notation. In Theorem 2 there is no lower bound at all.

6. *Dispersion of higher order.* Theorems 1 and 2 are true also for the equations $`\mathrm iu_t=(-\partial_x^2)^{𝖾}u+f(|u|^2)u`$, $`𝖾=2,3,\dots`$, for instance for the nonlinear Schrödinger equation of fourth order, with $`n^{2𝖾}`$ in place of $`n^2`$ in (1.5). See Section 3.7.

### 1.3 Plan of the proof

Up to the end of Section 9 we consider the Galerkin truncations of (1.1) with the modes $`|n|\le N`$; all estimates are uniform in $`N`$. In Section 2 the mass $`\sum|u_n|^2`$ is introduced as an additional parameter. In Section 3 the Hamiltonian is transformed to a normal form with good properties of the coefficients. Section 4 contains the general tools: quasi-norms for series in action-angle variables, flows, and changes of the units. Section 5 fixes all numbers, in particular the sequence of the generations $`n=0,1,2,\dots`$ with the scales $`2^{-m_n}`$, and estimates the initial Hamiltonian. Section 6 describes one step of the iteration. Section 7 estimates the probability of small divisors, Section 8 the resonant terms which are not removed immediately, and the probability of the exceptional set. Section 9 gives the tori for finite $`N`$, and Section 10 the limit $`N\to\infty`$ and the proof of Theorem 1. Section 13 contains the proof of Theorem 2.

## 2. The Hamiltonian and the mass

### 2.1 Notation

$`\langle n\rangle=\max(1,|n|)`$ for $`n\inℤ`$; $`ℤ_N=\{n\inℤ:|n|\le N\}`$; $`⨍=\frac1{2\pi}\int_0^{2\pi}dx`$. We write $`u=\sum_nu_ne^{\mathrm inx}`$. Equation (1.1) reads $`\mathrm i\dot u_n=\partial_{\bar u_n}H`$ with

```math
H(u)=𝒩(u)+P(u),\qquad𝒩=\sum_nn^2|u_n|^2,\qquad P(u)=\sum_{p=1}^{d}\frac{f_p}{p+1}⨍|u|^{2p+2}dx. \qquad(2.1)
```

The Galerkin truncation $`H_N`$ is the restriction of $`H`$ to $`\{u:u_n=0\text{ for }|n|>N\}`$. *From here to the end of Section 9 a number $`N\ge1`$ is fixed, all modes belong to $`ℤ_N`$, and all constants are independent of $`N`$.* As usual $`u`$ and $`\bar u`$ are treated as independent variables, where complex values are needed. The brackets are

```math
\{G,F\}=-\mathrm i\sum_n\bigl(\partial_{u_n}G\,\partial_{\bar u_n}F-\partial_{\bar u_n}G\,\partial_{u_n}F\bigr),\qquad\tfrac d{dt}G\circ\varphi_F^t=\{G,F\}\circ\varphi^t_F,
```

where $`\varphi_F^t`$ is the flow of $`\mathrm i\dot u_n=\partial_{\bar u_n}F`$. For $`u_n=I_n^{1/2}e^{-\mathrm i\theta_n}`$ the equations are $`\dot\theta_n=\partial_{I_n}F`$, $`\dot I_n=-\partial_{\theta_n}F`$, and $`\{G,F\}=\sum_n(\partial_{\theta_n}G\,\partial_{I_n}F-\partial_{I_n}G\,\partial_{\theta_n}F)`$.

*Letters and monomials.* A *letter* is a pair $`𝔫=(n,\pm)`$; $`X_{(n,+)}=u_n`$, $`X_{(n,-)}=\bar u_n`$; $`\bar{𝔫}`$ is the letter with the other sign, $`\langle𝔫\rangle=\langle n\rangle`$. A *monomial* $`\lambda`$ is a finite multiset of letters, $`X^\lambda`$ is the product of the corresponding variables, $`|\lambda|`$ is the number of letters with multiplicity. Its *index* is $`k(\lambda)\inℤ^{ℤ_N}`$, $`k_n(\lambda)=\#(n,-)-\#(n,+)`$ (multiplicities in $`\lambda`$); so $`X^\lambda`$ is $`e^{\mathrm ik\cdot\theta}`$ times a function of the actions. Put $`|k|=\sum|k_n|`$, $`D(\lambda)=\sum_nn^2k_n(\lambda)`$. *All Hamiltonians in this paper contain only monomials with*

```math
\sum_nk_n(\lambda)=0,\qquad\sum_nn\,k_n(\lambda)=0, \qquad(2.2)
```

i.e. they are invariant under $`u\mapsto e^{\mathrm i\varphi}u`$ and under translations of $`x`$. This property is inherited by brackets. We have $`\{𝒩,X^\lambda\}=-\mathrm iD(\lambda)X^\lambda`$. A mode $`n`$ is called a *simple pair* of $`\lambda`$ if $`\lambda`$ contains each of the letters $`(n,+)`$ and $`(n,-)`$ exactly once.

### 2.2 The mass as a parameter

Let $`𝐦(u)=\sum_n|u_n|^2`$.

**Lemma 2.1.** *There is a polynomial $`P_{\rm red}(u,\bar u;m)`$, whose monomials $`\lambda`$ in $`(u,\bar u)`$ satisfy (2.2), have no simple pairs and have $`|\lambda|\in\{0,4,6,\dots,2d+2\}`$, such that*

```math
P(u)=P_{\rm red}(u;𝐦(u)).
```

*Its coefficients are polynomials in $`m`$ which are bounded for $`|m|\le1`$ by a constant $`C(f)`$; the constant depends on $`f`$ only, not on $`N`$. The terms with $`|\lambda|=4`$ and $`k(\lambda)=0`$ are $`-\frac12\beta(m)\sum_n|u_n|^4`$ with $`\beta(m)=b+O(m)`$.*

*Proof.* $`⨍|u|^{2p+2}=\sum_{(\alpha,\beta)}\frac{((p+1)!)^2}{\alpha!\,\beta!}u^\alpha\bar u^\beta`$, the sum over $`|\alpha|=|\beta|=p+1`$, $`\sum_nn(\alpha_n-\beta_n)=0`$. For given $`(\alpha,\beta)`$ let $`S`$ be the set of its simple pairs and $`u^\alpha\bar u^\beta=X^\varkappa\prod_{h\in S}|u_h|^2`$. The coefficient $`((p+1)!)^2/(\alpha!\beta!)`$ depends on $`\varkappa`$ only. For given $`\varkappa`$ (without simple pairs), $`S`$ runs over all sets with $`t=p+1-|\varkappa|/2`$ elements which are disjoint from the set $`\mathrm{supp}\,\varkappa`$ of modes of $`\varkappa`$. So the sum over $`S`$ is the elementary symmetric polynomial of degree $`t`$ of the numbers $`I_h=|u_h|^2`$, $`h\notin\,\mathrm{supp}\,\varkappa`$, i.e. the coefficient of $`z^t`$ in

```math
\prod_{h\notin\,\mathrm{supp}\,\varkappa}(1+zI_h)=\exp\sum_{a\ge1}\frac{(-1)^{a-1}z^a}a\Bigl(\sum_hI_h^a-\sum_{h\in\,\mathrm{supp}\,\varkappa}I_h^a\Bigr).
```

Here we replace $`\sum_hI_h`$ (the case $`a=1`$ of the first sum) by $`m`$. The result is a polynomial in $`m`$, in the sums $`\sum_hI_h^a`$ with $`a\ge2`$, and in the $`I_h`$ with $`h\in\,\mathrm{supp}\,\varkappa`$. Multiplied by $`X^\varkappa`$ these give monomials without simple pairs: a mode $`h`$ in a factor $`I_h^a`$, $`a\ge2`$, has multiplicities $`\ge2`$, and a mode of $`\mathrm{supp}\,\varkappa`$, which is not a simple pair of $`\varkappa`$, does not become one if it is multiplied by a power of $`I_h`$. The number of ways in which a given monomial arises is bounded in terms of $`p`$. A monomial with $`|\lambda|=2`$ would be $`u_a\bar u_{a'}`$, $`a=a'`$ by (2.2), a simple pair; this is excluded. For $`p=1`$ we get $`\frac b2\bigl(2(m^2-\sum I_h^2)+\sum_hI_h^2\bigr)=bm^2-\frac b2\sum_hI_h^2`$ for the terms with $`k=0`$; for $`p\ge2`$ the terms with $`|\lambda|=4`$ contain a factor $`m^{p-1}`$, and those with $`k=0`$ are multiples of $`m^{p-1}\sum_hI_h^2`$. ∎

Let $`K(u;m)=𝒩(u)+P_{\rm red}(u;m)`$, so that $`H(u)=K(u;𝐦(u))`$. In $`K`$ the number $`m`$ is an independent parameter. We regard $`m`$ as an action variable with a conjugate angle $`\theta_*`$: on the phase space of the points $`(u,m,\theta_*)`$ we consider the equations

```math
\mathrm i\dot u_n=\partial_{\bar u_n}K,\qquad\dot m=0,\qquad\dot\theta_*=\partial_mK. \qquad(2.3)
```

**Lemma 2.2.** *Let $`(w(t),m,\theta_*(t))`$ be a solution of (2.3) with $`m=𝐦(w(0))`$, $`\theta_*(0)=0`$. Then $`u(t)=e^{-\mathrm i\theta_*(t)}w(t)`$ is the solution of $`\mathrm i\dot u_n=\partial_{\bar u_n}H_N`$ with $`u(0)=w(0)`$.*

*Proof.* By (2.2) $`𝐦(w(t))=m`$ for all $`t`$, and $`\partial_{\bar u_n}H=\partial_{\bar u_n}K+u_n\partial_mK`$ at $`m=𝐦(u)`$. Since $`K`$ and $`\partial_mK`$ are invariant under $`u\mapsto e^{\mathrm i\varphi}u`$, $`\mathrm i\dot u_n=\dot\theta_*u_n+e^{-\mathrm i\theta_*}\partial_{\bar u_n}K(w)=\partial_mK(u)u_n+\partial_{\bar u_n}K(u)=\partial_{\bar u_n}H(u)`$. ∎

All transformations below are flows of functions $`F(u;m)`$ with (2.2) in this extended phase space; they leave $`m`$ fixed, they leave $`𝐦(u)`$ fixed, and they add to $`\theta_*`$ a function of $`(u;m)`$, which is estimated by $`\partial_mF`$. The variable $`\theta_*`$ itself never occurs in a Hamiltonian.

## 3. A normal form without small divisors

The aim of this section is a preliminary transformation, for all small $`u`$ (no set of small measure is excluded) and without small divisors (all divisors are non-zero integers), after which (i) all non-integrable terms have degree at least $`6`$; (ii) terms which couple high modes to low modes only are very small; (iii) the dependence on the action of a high mode $`i`$ has a gain $`1/\langle i\rangle`$. In this section the coefficients are bounded holomorphic functions of $`m`$ in the disc $`|m|<1`$, and $`|f|`$ stands for $`\sup_{|m|<1}|f(m)|`$ if $`f`$ is such a coefficient.

### 3.1 A norm for the coefficients, brackets and trees

A Hamiltonian is written as $`F=\sum_{r\ge4}\sum_{𝔫_1,\dots,𝔫_r}\widetilde F(𝔫_1,\dots,𝔫_r)X_{𝔫_1}\cdots X_{𝔫_r}`$ with symmetric coefficients (terms with $`r=0`$ are functions of $`m`$; they play no role and are omitted). So $`\widetilde F`$ is a function $`\widetilde F(\lambda)`$ of the monomial $`\lambda=\{𝔫_1,\dots,𝔫_r\}`$, which vanishes unless (2.2) holds, and the usual coefficient of $`X^\lambda`$ is $`\widetilde F(\lambda)`$ times a multinomial coefficient $`\le`$ (number of orderings). For a function $`𝔴(\lambda)\ge1`$ and $`\rho>0`$ let

```math
|F|_{𝔴,\rho}=\sum_{r}\rho^{r-2}\sup_{|\lambda|=r}𝔴(\lambda)|\widetilde F(\lambda)|,\qquad|F|_\rho=|F|_{1,\rho}.
```

By the definition of the bracket

```math
\{G,F\}^\sim(𝔫_1,\dots,𝔫_{r})=-\mathrm i\sum_{r_1+r_2=r+2}r_1r_2\ \mathrm{Sym}\Bigl[\sum_{𝔠}\pm\widetilde G(𝔠,𝔫_1,\dots,𝔫_{r_1-1})\,\widetilde F(\bar{𝔠},𝔫_{r_1},\dots,𝔫_{r})\Bigr], \qquad(3.1)
```

where $`\mathrm{Sym}`$ is the mean over all permutations of $`𝔫_1,\dots,𝔫_r`$. *The essential point is that by (2.2) the letter $`𝔠`$ is determined by* $`𝔫_1,\dots,𝔫_{r_1-1}`$; there is no sum over $`𝔠`$.

*Trees.* Let $`\mathrm{ad}_FG=\{G,F\}`$. By (3.1) $`(\mathrm{ad}_F^nG)^\sim(\lambda)`$ is a sum over trees $`T`$ of the following kind. $`T`$ has $`n+1`$ vertices; each vertex $`v`$ carries a monomial $`\lambda_v`$ with (2.2); one vertex, the *root*, belongs to $`G`$, the others belong to $`F`$; every edge joins a letter $`𝔠`$ of one vertex with a letter $`\bar{𝔠}`$ of another one, and every letter belongs to at most one edge. The letters which belong to no edge are the *leaves*, and $`\lambda=\lambda(T)`$ is the multiset of all leaves. The contribution of $`T`$ is a combinatorial factor times $`\widetilde G(\lambda_{\rm root})\prod_v\widetilde F(\lambda_v)`$. Let $`R(T)=\sum_v|\lambda_v|=|\lambda(T)|+2n`$.

**Lemma 3.1.** *Let $`𝔴,𝔴_0,𝔴_1\ge1`$ be functions of $`\lambda`$ and $`C_1\ge1`$ such that $`𝔴(\lambda(T))\le C_1R(T)^{C_1}𝔴_0(\lambda_{\rm root})\prod_{v}𝔴_1(\lambda_v)`$ (the product over the vertices of $`F`$) for every tree that occurs in $`\mathrm{ad}_F^nG`$. Let $`0<\delta\le1`$, $`\rho>0`$. Then with* $`C_2=C_2(C_1)`$

```math
\tfrac1{n!}|\mathrm{ad}_F^nG|_{𝔴,e^{-3\delta}\rho}\le C_2\delta^{-C_1}\bigl(C_2\delta^{-2}|F|_{𝔴_1,\rho}\bigr)^n|G|_{𝔴_0,\rho}\qquad(n\ge1).
```

*For $`n=1`$ we have moreover $`𝔴(\lambda)|\{G,F\}^\sim(\lambda)|\le C_1(r+2)^{C_1}\sum_{r_1+r_2=r+2}r_1r_2\,g(r_1)f(r_2)`$ for $`|\lambda|=r`$, where $`g(r)=\sup_{|\lambda|=r}𝔴_0|\widetilde G|`$ and $`f(r)=\sup_{|\lambda|=r}𝔴_1|\widetilde F|`$.*

*More precisely, for every $`\lambda`$ the sum over all trees $`T`$ with $`\lambda(T)=\lambda`$ of the absolute values of the contributions, each multiplied by $`𝔴_0(\lambda_{\rm root})\prod_v𝔴_1(\lambda_v)`$, is at most $`a_n(|\lambda|)`$, with the numbers $`a_n`$ of the proof. So the estimates remain true for the partial sum over any set of trees, if the assumption holds for the trees of this set.*

*Proof.* Let $`a_0=g`$, $`a_{n+1}(r)=\sum_{r_1+r_2=r+2}r_1r_2\,a_n(r_1)f(r_2)`$. By (3.1) and induction, the sum over all trees with $`\lambda(T)=\lambda`$ of the absolute values of the contributions, each multiplied by $`𝔴_0(\lambda_{\rm root})\prod𝔴_1(\lambda_v)`$, is at most $`a_n(|\lambda|)`$. Hence $`𝔴(\lambda)|(\mathrm{ad}^n_FG)^\sim(\lambda)|\le C_1(|\lambda|+2n)^{C_1}a_n(|\lambda|)`$; this is the last assertion for $`n=1`$. Let $`\rho_1=e^{-\delta}\rho`$ and $`f'=\sum_rr\rho_1^{r-2}f(r)\le\frac3\delta|F|_{𝔴_1,\rho}`$ (because $`re^{-\delta(r-2)}\le\frac1{e\delta}+2\le\frac3\delta`$). In the same way, with the loss $`\delta/n`$ for each bracket, $`\sum_r(e^{-\delta}\rho_1)^{r-2}a_n(r)\le(\frac{3n}\delta f')^n|G|_{𝔴_0,\rho}`$. Finally $`(r+2n)^{C_1}\le(3n)^{C_1}r^{C_1}`$, $`\sup_rr^{C_1}e^{-\delta(r-2)}\le C(C_1)\delta^{-C_1}`$, and $`n^n\le e^nn!`$. ∎

*Leaves which belong to a letter.* Let $`T`$ be a tree, $`R=R(T)`$. To every letter $`𝔠`$ of a vertex $`v`$ we assign a leaf $`\ell(𝔠)`$ in the following way. If $`𝔠`$ is a leaf, $`\ell(𝔠)=𝔠`$. If $`𝔠`$ belongs to an edge, let $`T_{𝔠}`$ (the *branch* of $`𝔠`$) be the component not containing $`v`$ of the tree without this edge. Adding (2.2) over all vertices of $`T_{𝔠}`$ we see that the leaves in $`T_{𝔠}`$ have the same total charge $`\sum\pm1`$ and the same total momentum $`\sum\pm n`$ as the letter $`𝔠`$. So $`T_{𝔠}`$ contains leaves, and at least one of them satisfies

```math
\langle\ell(𝔠)\rangle\ge\langle𝔠\rangle/R . \qquad(3.2)
```

Branches of different letters of the same vertex are disjoint. *So for each vertex $`v`$ the map $`𝔠\mapsto\ell(𝔠)`$ can be chosen injective on the letters of $`\lambda_v`$, with (3.2).*

### 3.2 Divisors

For $`k\ne0`$ let $`w_1(k)=\max\{\langle n\rangle:k_n\ne0\}`$, and let $`w_4(\lambda)`$ be the fourth largest of the numbers $`\langle𝔫\rangle`$, $`𝔫\in\lambda`$, counted with multiplicity.

**Lemma 3.2.** *Let $`\lambda`$ satisfy (2.2), $`r=|\lambda|`$, $`k=k(\lambda)\neq0`$, $`w_1=w_1(k)`$.*

*(a) If $`r=4`$, then $`\lambda`$ contains no pair of conjugate letters, $`|D(\lambda)|\ge2`$, and either $`|D(\lambda)|\ge w_1/8`$, or all four letters satisfy $`\langle𝔫\rangle\ge w_1/2`$.*

*(b) If $`w_4(\lambda)\le w_1^{1/2}/(8r)`$, then $`|D(\lambda)|\ge w_1/2`$.*

*Proof.* (a) $`\lambda=\{(a,+),(b,+),(c,-),(d,-)\}`$, $`a+b=c+d`$. If $`\{a,b\}\cap\{c,d\}\ne\emptyset`$, then $`\{a,b\}=\{c,d\}`$ and $`k=0`$. We have $`|a^2+b^2-c^2-d^2|=2|a-c||a-d|`$, a non-zero even number. By symmetry let $`|a|=w_1`$. If $`|D|<w_1/8`$, then $`|a-c|,|a-d|\le w_1/16`$, hence $`|b-a|=|c-a+d-a|\le w_1/8`$, and all four modes have absolute value $`\ge\frac12w_1`$.

(b) Cancel pairs of conjugate letters in $`\lambda`$ until none is left. The remaining multiset $`\varkappa\ne\emptyset`$ has the same index $`k`$, satisfies (2.2), and by (2.2) $`|\varkappa|\ge4`$. Let $`\varsigma_1n_1,\varsigma_2n_2,\dots`$ be its letters, $`|n_1|\ge|n_2|\ge\dots`$, $`\varsigma_1=+`$. As $`w_1\ge(8r)^2>1`$, $`|n_1|=w_1`$. Let $`h=w_1^{1/2}/(8r)`$, so $`|n_i|\le h`$ for $`i\ge4`$, $`s=\sum_{i\ge4}\varsigma_in_i`$, $`|s|\le w_1^{1/2}/8`$, and $`\sum_{i\ge4}n_i^2\le rh^2\le w_1/64`$. We have $`n_1+\varsigma_2n_2+\varsigma_3n_3=-s`$ and estimate $`D'=n_1^2+\varsigma_2n_2^2+\varsigma_3n_3^2`$. If $`\varsigma_2=\varsigma_3=+`$, $`D'\ge w_1^2`$. If $`\varsigma_2=-`$, $`\varsigma_3=+`$, then $`n_2=n_1+n_3+s`$ and $`D'=-2(n_1+s)(n_3+s)+s^2`$; here $`n_3+s\ne0`$, since otherwise $`n_2=n_1`$ and $`\varkappa`$ contains a conjugate pair; so $`|D'|\ge2(w_1-|s|)-s^2\ge w_1`$. The case $`\varsigma_2=+`$, $`\varsigma_3=-`$ is the same. If $`\varsigma_2=\varsigma_3=-`$, then $`n_1=n_2+n_3-s`$ and $`D'=2(n_2-s)(n_3-s)-s^2`$; both factors are non-zero, since otherwise $`n_1=n_3`$ or $`n_1=n_2`$, and $`|n_2|\ge\frac12(w_1-|s|)`$; so $`|D'|\ge2(\frac12w_1-\frac32|s|)-s^2\ge\frac34w_1`$. In all cases $`|D|\ge|D'|-\frac1{64}w_1\ge\frac12w_1`$. ∎

In particular, *if $`k(\lambda)\neq0`$ and $`D(\lambda)=0`$, then $`|k(\lambda)|\ge6`$ and $`w_4(\lambda)>w_1(k)^{1/2}/(8|\lambda|)`$.* ($`|k|`$ is even, $`|k|=2`$ is impossible by (2.2), and $`|k|=4`$ by (a) applied to the reduced monomial $`\varkappa`$.)

### 3.3 Three weights

Let $`ℛ=\{\lambda:k(\lambda)\ne0,\ w_4(\lambda)\le w_1(k(\lambda))^{1/2}/(8|\lambda|)\}`$, and

```math
W(\lambda)=\max\Bigl(1,\frac{w_1(k(\lambda))^{1/2}}{8|\lambda|\,w_4(\lambda)}\Bigr)\ \text{ if }k(\lambda)\ne0,\qquad W(\lambda)=1\ \text{ if }k(\lambda)=0 .
```

Let $`i_1(\lambda),i_2(\lambda),\dots`$ be the simple pairs of $`\lambda`$, ordered such that $`\langle i_1\rangle\ge\langle i_2\rangle\ge\dots`$. For $`l=1,2`$ let $`v_l(\lambda)`$ be the maximum of $`1`$ and of $`\langle𝔫\rangle`$ over the letters of $`\lambda`$ which do not belong to the pairs $`i_1,\dots,i_l`$ (as far as these exist), and

```math
V_l(\lambda)=\max\Bigl(1,\frac{\langle i_1(\lambda)\rangle}{v_l(\lambda)}\Bigr),\qquad V_l(\lambda)=1\text{ if there is no simple pair}.
```

So $`V_1\le V_2`$. A vertex $`v`$ of a tree with $`k(\lambda_v)\ne0`$ is called *good* if $`|D(\lambda_v)|\ge\frac18w_1(k(\lambda_v))`$, and *bad* if $`|\lambda_v|=4`$ and all four letters satisfy $`\langle𝔫\rangle\ge\frac12w_1(k(\lambda_v))`$.

**Lemma 3.3.** *For every tree $`W(\lambda(T))\le R(T)^2\max_vW(\lambda_v)`$.*

*Proof.* Let $`\lambda=\lambda(T)`$, $`k(\lambda)\ne0`$. The letters of an edge cancel in $`\sum_vk(\lambda_v)`$, so $`k(\lambda)=\sum_vk(\lambda_v)`$, and there is a vertex $`v`$ with $`w_1(k(\lambda_v))\ge w_1(k(\lambda))`$. The four largest letters of $`\lambda_v`$ are mapped to four different leaves; by (3.2) $`w_4(\lambda)\ge w_4(\lambda_v)/R`$. Hence $`w_1(k(\lambda))^{1/2}/(8|\lambda|w_4(\lambda))\le R|\lambda_v|\,w_1(k(\lambda_v))^{1/2}/(8|\lambda_v|w_4(\lambda_v))\le R^2W(\lambda_v)`$. ∎

**Lemma 3.4.** *Let $`T`$ be a tree such that every vertex except possibly the root is good or bad. Let $`\lambda=\lambda(T)`$, $`R=R(T)`$, $`i=i_1(\lambda)`$, $`j=i_2(\lambda)`$ (if they exist).*

*(a) $`V_1(\lambda)\le2R^2V_1(\lambda_v)`$ for some vertex $`v`$, or there is a good vertex $`v`$, not the root, with $`w_1(k(\lambda_v))\ge\langle i\rangle`$.*

*(b) $`V_2(\lambda)\le8R^4V_2(\lambda_v)`$ for some vertex $`v`$; or there is a good vertex $`v`$, not the root, with $`w_1(k(\lambda_v))\ge\frac12\langle i\rangle`$; or $`j`$ exists, $`\langle i\rangle\le2\langle j\rangle V_1(\lambda_v)`$ for some vertex $`v`$, and there is a good vertex $`v'`$, not the root, with $`w_1(k(\lambda_{v'}))\ge\frac12\langle j\rangle`$.*

*Proof.* *Preparation.* Assume that the root is the only vertex $`v`$ for which $`k_i(\lambda_v)\ne0`$ is possible. Consider the graph whose vertices are the vertices of $`T`$ with a letter of mode $`i`$, and whose edges are the edges of $`T`$ which join letters of mode $`i`$. For a component $`𝒦`$ of this graph $`\sum_{v\in𝒦}k_i(\lambda_v)`$ is equal to the contribution of the leaves of mode $`i`$ in $`𝒦`$, since the edges cancel. The leaves of mode $`i`$ are one $`(i,+)`$ and one $`(i,-)`$. If they belonged to different components, both components would contain a vertex with $`k_i(\lambda_v)\ne0`$, which is impossible. So they belong to the same component $`𝒦`$, and $`k_i(\lambda_v)=0`$ for all $`v`$ (also for the root). Hence every vertex of the graph has an even number $`\ge2`$ of letters of mode $`i`$. A component with $`t`$ vertices has $`t-1`$ edges, thus $`2(t-1)`$ letters of mode $`i`$ which belong to edges; so there is no component besides $`𝒦`$, and every vertex of $`𝒦`$ has exactly two letters of mode $`i`$, one of each sign. So $`i`$ *is a simple pair of $`\lambda_v`$ for all* $`v\in𝒦\ne\emptyset`$, and $`𝒦`$ is a path; for $`v\in𝒦`$ we can choose the injective map $`\ell`$ such that the two letters of mode $`i`$ are mapped to the two leaves of mode $`i`$. We call this situation (E).

(a) We may assume $`\langle i\rangle>2R^2v_1`$, $`v_1=v_1(\lambda)`$. All leaves except the two of mode $`i`$ satisfy $`\langle\cdot\rangle\le v_1`$. Suppose that $`k_i(\lambda_v)\ne0`$ for a vertex $`v`$ which is not the root. If $`v`$ is good, we are done. If it is bad, its four letters are $`\ge\frac12\langle i\rangle`$, and by (3.2) there are four leaves $`\ge\langle i\rangle/(2R)>v_1`$, a contradiction. If there is no such $`v`$, we are in the situation (E). Let $`v\in𝒦`$. The letters of $`\lambda_v`$ other than the pair $`i`$ are mapped to leaves $`\le v_1`$, so they are $`\le Rv_1<\langle i\rangle`$. Thus $`i=i_1(\lambda_v)`$, $`v_1(\lambda_v)\le Rv_1`$ and $`V_1(\lambda_v)\ge V_1(\lambda)/R`$.

(b) Let $`v_2=v_2(\lambda)`$; we may assume $`\langle i\rangle>8R^4v_2`$. If $`j`$ does not exist or $`\langle j\rangle\le4R^2v_2`$, then $`V_2(\lambda)\le4R^2V_1(\lambda)`$, and the assertion follows from (a) and $`V_1\le V_2`$. So let $`\langle j\rangle>4R^2v_2`$. All leaves except the four *large leaves* $`(i,\pm),(j,\pm)`$ are $`\le v_2`$. A letter $`𝔠`$ of a vertex is called *large* if $`\langle𝔠\rangle>Rv_2`$; by (3.2) the large letters of a vertex are mapped injectively to large leaves.

*Claim.* Let $`𝔠`$ be a letter of a vertex $`v`$ with $`\langle𝔠\rangle>2Rv_2`$, which belongs to an edge and whose branch contains exactly one large leaf $`\ell`$, and let $`\ell\ne𝔠`$ (as letters). Then $`T_{𝔠}`$ contains a vertex $`v'`$ with $`w_1(k(\lambda_{v'}))\ge\langle𝔠\rangle`$; if $`v'`$ is not the root, it is good.

*Proof of the claim.* Let $`v_0=v,v_1,\dots,v_t`$ be the path from $`v`$ to the vertex which carries $`\ell`$, let $`𝔠_s`$ be the letter of $`v_s`$ which belongs to the edge from $`v_s`$ to $`v_{s+1}`$, $`𝔠_0=𝔠`$, and $`𝔠_t=\ell`$. For $`s\ge1`$ the letter of $`v_s`$ on the edge to $`v_{s-1}`$ is $`\bar{𝔠}_{s-1}`$, and all letters of $`v_s`$ except $`\bar{𝔠}_{s-1}`$ and $`𝔠_s`$ are not large, because they are mapped to leaves in $`T_{𝔠}`$ different from $`\ell`$. Let $`s\ge1`$ be the first index with $`𝔠_s\ne𝔠`$. The letters of $`v_s`$ with the mode of $`𝔠`$ are $`\bar{𝔠}`$ and possibly $`𝔠_s=\bar{𝔠}`$, but not $`𝔠`$. So this mode belongs to the support of $`k(\lambda_{v_s})`$, and $`v'=v_s`$ has the first property. It has at most two large letters. If it were bad, it would have four letters $`\ge\frac12w_1(k(\lambda_{v'}))\ge\frac12\langle𝔠\rangle>Rv_2`$, a contradiction. This proves the claim.

*Case 1: $`k_i(\lambda_v)\ne0`$ for a vertex $`v`$ which is not the root.* If $`v`$ is good, we are done. If $`v`$ is bad, its four letters are $`\ge\frac12\langle i\rangle>2Rv_2`$, so they are mapped bijectively to the four large leaves, and each of them is a leaf or has a branch with exactly one large leaf. At least three of the four letters are leaves or have branches which do not contain the root. If one of these three is different from its large leaf, the claim gives a good vertex $`v'`$ with $`w_1(k(\lambda_{v'}))\ge\frac12\langle i\rangle`$, not the root. Otherwise three of the letters of $`\lambda_v`$ are three different elements of $`\{(i,\pm),(j,\pm)\}`$, and two of them are conjugate. This is impossible by Lemma 3.2(a).

*Case 2: otherwise.* Then we are in the situation (E). Let $`v\in𝒦`$, and let $`O`$ be the set of the large letters of $`\lambda_v`$ other than the pair $`i`$. They are mapped injectively to the leaves $`(j,\pm)`$, so $`\#O\le2`$. If $`O=\emptyset`$, then $`i=i_1(\lambda_v)`$ and $`V_1(\lambda_v)\ge\langle i\rangle/(Rv_2)=V_2(\lambda)/R`$. If $`O`$ has one element, it is $`\le R\cdot Rv_2`$ by (2.2) for $`\lambda_v`$, where the pair $`i`$ cancels; so $`V_1(\lambda_v)\ge V_2(\lambda)/R^2`$. Let $`O=\{𝔠,𝔠'\}`$. If $`𝔠'=\bar{𝔠}`$, then the mode of $`𝔠`$ is a simple pair of $`\lambda_v`$, all letters of $`\lambda_v`$ except this pair and the pair $`i`$ are $`\le Rv_2`$, and $`V_2(\lambda_v)\ge\langle i\rangle/(Rv_2)`$. Let $`𝔠'\ne\bar{𝔠}`$. Each of the letters $`𝔠,𝔠'`$ is a leaf $`(j,\pm)`$ or has a branch with exactly one large leaf $`(j,\pm)`$, and the signs are different. By conservation of momentum in the branch $`|\langle𝔠\rangle-\langle j\rangle|\le Rv_2\le\frac14\langle j\rangle`$, and the same is true for $`𝔠'`$. So the letters of $`\lambda_v`$ other than the pair $`i`$ are $`\le2\langle j\rangle`$, and therefore $`\langle i\rangle\le2\langle j\rangle V_1(\lambda_v)`$ (if $`2\langle j\rangle<\langle i\rangle`$, then $`i=i_1(\lambda_v)`$ and $`v_1(\lambda_v)\le2\langle j\rangle`$). It remains to find $`v'`$. If $`v`$ is not the root, let $`v'=v`$: the mode of $`𝔠`$ belongs to the support of $`k(\lambda_v)`$, $`\langle𝔠\rangle\ge\frac12\langle j\rangle`$, and $`v`$ is good, since a bad vertex contains no pair of conjugate letters by Lemma 3.2(a). If $`v`$ is the root, then, as $`𝔠'\neq\bar{𝔠}`$, one of the letters $`𝔠,𝔠'`$ is different from its large leaf; it is $`\ge\frac12\langle j\rangle>2Rv_2`$, and the claim gives a good vertex $`v'`$, which is not the root, with $`w_1(k(\lambda_{v'}))\ge\frac12\langle j\rangle`$. ∎

### 3.4 The normal form

**Proposition 3.5.** *Let $`p\inℕ`$. There are $`\varepsilon_1>0`$, $`C\ge1`$ and $`c\in(0,1)`$, which depend only on $`p`$, with the following property. Let $`P`$ be a real Hamiltonian with (2.2), without simple pairs, with monomials of degree $`\ge4`$, and $`\varepsilon:=|P|_\rho\le\varepsilon_1`$ for some $`\rho\in(0,1]`$. Then there are finitely many real Hamiltonians $`F_{(1)},\dots,F_{(L)}`$ such that $`\Xi=\varphi^1_{F_{(1)}}\circ\dots\circ\varphi^1_{F_{(L)}}`$ satisfies $`(𝒩+P)\circ\Xi=𝒩+P'`$ with*

```math
|P'|_{c\rho},\quad|P'|_{W^p,c\rho},\quad|P'|_{V_2,c\rho}\ \le C\varepsilon; \qquad(3.3)
```

*$`P'`$ contains no monomials with $`|\lambda|=4`$, $`k(\lambda)\ne0`$, and its monomials with $`|\lambda|=4`$, $`k(\lambda)=0`$ are the same as those of $`P`$.*

*Proof.* $`C`$ denotes constants which depend on $`p`$. As $`\{𝒩,X^\lambda\}=-\mathrm iD(\lambda)X^\lambda`$, the function $`F=\sum_{\lambda\in𝒮}\frac{P_\lambda}{\mathrm iD(\lambda)}X^\lambda`$ satisfies $`\{𝒩,F\}=-P_{𝒮}`$, where $`P_{𝒮}`$ is the partial sum of $`P`$ over a set $`𝒮`$ of monomials with $`D\neq0`$, $`𝒮=\bar{𝒮}`$, and

```math
(𝒩+P)\circ\varphi_F^1=𝒩+P-P_{𝒮}+\Delta,\qquad\Delta=\sum_{n\ge1}\frac1{n!}\mathrm{ad}_F^n\bigl(P-\tfrac1{n+1}P_{𝒮}\bigr). \qquad(3.4)
```

(For given $`N`$ everything converges near $`u=0`$; the domains of the maps are considered in Lemma 3.6.)

*Step 0.* Let $`𝒮=\{|\lambda|=4,k(\lambda)\ne0\}`$ and $`F_{(1)}=F`$. By Lemma 3.2(a) all vertices of $`F`$ are good or bad, $`|D|\ge2`$, and $`\Delta`$ contains only degrees $`\ge4+4-2=6`$. This gives the last assertion of the proposition for $`P^0=P-P_{𝒮}+\Delta`$, and in the later steps only degrees $`\ge4+6-2`$ are produced. Let $`T`$ be a tree in $`\mathrm{ad}_F^n(\dots)`$. All $`\lambda_v`$ have no simple pairs. By Lemma 3.4, for $`l=1,2`$, $`V_l(\lambda(T))\le8R^4`$, or $`V_l(\lambda(T))\le\langle i_1\rangle\le2w_1(k(\lambda_v))\le16|D(\lambda_v)|`$ for a vertex $`v`$ of $`F`$, or $`V_2(\lambda(T))\le\langle i_1\rangle\le2\langle i_2\rangle\le4w_1(k(\lambda_{v'}))\le32|D(\lambda_{v'})|`$ for a vertex $`v'`$ of $`F`$. So $`V_l(\lambda(T))\le32R^4\prod_v|D(\lambda_v)|`$, and Lemma 3.1 with $`𝔴_0=1`$, $`𝔴_1=\max(1,|D|)`$ and a fixed $`\delta`$ gives $`|\Delta|_{V_l,\rho/e}\le C\varepsilon^2`$; the same holds for $`|\Delta|_{\rho/e}`$. Hence $`|P^0|_{V_2,\rho/e}\le2\varepsilon`$, if $`\varepsilon_1`$ is small.

*A sweep.* Let $`N_0=N_0(p)`$ be a large power of $`2`$, $`N_j=2^jN_0`$, $`\delta_j=\frac1{20}(j+1)^{-2}`$, and $`𝒮_j=\{\lambda\inℛ:N_j\le w_1(k(\lambda))<2N_j\}`$, $`j\ge0`$. Let $`P^{(0)}`$ be given. If $`P^{(j)}`$ has been defined, let $`F_j=\sum_{\lambda\in𝒮_j}\frac1{\mathrm iD(\lambda)}P_\lambda^{(j)}X^\lambda`$, and let $`P^{(j+1)}=P^{(j)}-P^{(j)}_{𝒮_j}+\Delta_j`$ be the result of (3.4). By Lemma 3.2(b) $`|D|\ge\frac12w_1(k)\ge\frac12N_j`$ on $`𝒮_j`$, so all vertices of $`F_j`$ are good. The sweep ends when $`N_j>N`$. Its result is $`P^{(\infty)}`$. For every $`\lambda`$ and $`j`$

```math
|\widetilde P^{(j)}(\lambda)|\le|\widetilde P^{(0)}(\lambda)|+\sum_{l< j}|\widetilde\Delta_l(\lambda)|,\qquad\widetilde P^{(\infty)}(\lambda)=\sum_{l\ge j}\widetilde\Delta_l(\lambda)\ \text{ if }\lambda\in𝒮_j . \qquad(3.5)
```

*(1) The norms with $`𝔴=W^{p'}`$, $`0\le p'\le p`$.* Let $`|P^{(0)}|_{𝔴,\rho_0}\le a\le1`$, $`\rho_{j+1}=e^{-3\delta_j}\rho_j`$; so $`\rho_j\ge\rho_\infty\ge e^{-1/2}\rho_0`$. By Lemma 3.3 $`𝔴(\lambda(T))\le R^{2p}\prod_v𝔴(\lambda_v)`$. If $`|P^{(j)}|_{𝔴,\rho_j}\le2a`$, then $`|F_j|_{𝔴,\rho_j}\le4a/N_j`$, and Lemma 3.1 gives

```math
|\Delta_j|_{𝔴,\rho_{j+1}}\le C\delta_j^{-C}N_j^{-1}a^2,\qquad\text{and the terms with }n\ge2\text{ in (3.4) contribute at most }C\delta_j^{-C}N_j^{-2}a^3. \qquad(3.6)
```

For $`N_0`$ large $`\sum_jC\delta_j^{-C}N_j^{-1}\le\frac12`$, so by induction $`|P^{(j)}|_{𝔴,\rho_j}\le2a`$ for all $`j`$.

*(2) From $`W^{p'}`$ to $`W^{p'+1}`$.* If $`w_1(k(\lambda))<N_0`$, then $`W(\lambda)\le N_0^{1/2}`$. If $`\lambda\in𝒮_j`$, then $`W(\lambda)\le(2N_j)^{1/2}`$, and by (3.5), (3.6) the contribution of all these $`\lambda`$ to $`|P^{(\infty)}|_{W^{p'+1},\rho_\infty}`$ is at most $`\sum_l(2N_l)^{1/2}C\delta_l^{-C}N_l^{-1}a^2\le Ca^2`$. For all other $`\lambda`$ $`W=1`$ or $`w_1(k(\lambda))<N_0`$. So $`|P^{(\infty)}|_{W^{p'+1},\rho_\infty}\le Ca`$.

*(3) The norm with $`V_1`$.* Let $`|P^{(0)}|_{V_1,\rho_0}\le a`$, and $`A_j=|P^{(j)}|_{V_1,e^{-1}\rho_j}`$. We decompose $`\widetilde\Delta_l(\lambda)`$ into the contributions of the trees which satisfy the first alternative in Lemma 3.4(a), and the others. For the first ones $`V_1(\lambda(T))\le2R^2\prod_vV_1(\lambda_v)`$, and Lemma 3.1 bounds their part of $`|\Delta_l|_{V_1,e^{-1}\rho_{l+1}}`$ by $`C\delta_l^{-C}N_l^{-1}A_l^2`$, as long as $`A_l\le1`$. For the others $`V_1(\lambda)\le\langle i_1(\lambda)\rangle\le w_1(k(\lambda_v))<2N_l`$. By (1) with $`p'=0`$ $`\sup_{|\lambda|=r}|\widetilde P^{(l)}(\lambda)|\le2a\rho_\infty^{2-r}`$. So by the last remark in Lemma 3.1 (with all weights $`1`$; the number $`a_1`$ is given by (3.1)) the terms with $`n=1`$ in $`V_1(\lambda)|\widetilde\Delta_l(\lambda)|`$ are bounded by

```math
C\,|\lambda|^3\,\rho_\infty^{2-|\lambda|}\,a^2\,\frac{\langle i_1(\lambda)\rangle}{N_l}\,𝟏_{\{\langle i_1(\lambda)\rangle<2N_l\}},
```

and the sum over $`l`$ of these numbers is at most $`C|\lambda|^3\rho_\infty^{2-|\lambda|}a^2`$. The terms with $`n\ge2`$ are at most $`2N_l`$ times the bound in (3.6), and the sum over $`l`$ is again bounded by $`Ca^2`$. As $`e^{-1}\rho_j\le e^{-1/2}\rho_\infty`$ and $`\sum_rr^3e^{-(r-2)/2}\le C`$, (3.5) gives $`A_j\le a+Ca^2+\sum_{l<j}C\delta_l^{-C}N_l^{-1}A_l^2`$. For $`N_0`$ large and $`a`$ small it follows that $`A_j\le2a`$ for all $`j`$.

*(4) The norm with $`V_2`$.* Let $`|P^{(0)}|_{V_2,\rho_0}\le a`$, and $`A'_j=|P^{(j)}|_{V_2,e^{-2}\rho_j}`$. The trees with the first two alternatives in Lemma 3.4(b) are treated as in (3). For the trees with the third alternative

```math
V_2(\lambda)\le\langle i_1(\lambda)\rangle\le2\langle i_2(\lambda)\rangle\,V_1(\lambda_v),\qquad\langle i_2(\lambda)\rangle\le2w_1(k(\lambda_{v'}))<4N_l.
```

By (3) $`\sup_{|\lambda|=r}V_1(\lambda)|\widetilde P^{(l)}(\lambda)|\le2a(e^{-1}\rho_\infty)^{2-r}`$. Therefore, by the last remark in Lemma 3.1 with $`𝔴_0=𝔴_1=V_1`$, the terms with $`n=1`$ contribute to $`V_2(\lambda)|\widetilde\Delta_l(\lambda)|`$ at most $`C|\lambda|^3(e^{-1}\rho_\infty)^{2-|\lambda|}a^2\langle i_2(\lambda)\rangle N_l^{-1}𝟏_{\{\langle i_2(\lambda)\rangle<4N_l\}}`$, and the sum over $`l`$ is at most $`C|\lambda|^3(e^{-1}\rho_\infty)^{2-|\lambda|}a^2`$; the terms with $`n\ge2`$ are again harmless. As in (3) we get $`A'_j\le2a`$.

*Conclusion.* We start with $`P^0`$ and carry out $`p`$ sweeps. In each sweep the radius decreases by a fixed factor and the bounds for the norms with the weights $`1`$, $`W^{p'}`$, $`V_2`$ are multiplied by constants, while $`p'`$ increases by $`1`$. If $`\varepsilon_1`$ is small enough, all smallness conditions are satisfied. ∎

### 3.5 The transformation

For $`M'\ge8`$ and $`\varpi>0`$ let $`𝔻_{M',\varpi}`$ be the set of the (complex) points $`(u,\bar u)`$ with $`|X_{𝔫}|\le\varpi\langle𝔫\rangle^{-M'/2}`$ for all letters $`𝔫`$.

**Lemma 3.6.** *In the situation of Proposition 3.5 let $`M'\ge8`$. There are $`c'\in(0,1)`$ and $`C'\ge1`$, which depend only on $`p`$ and $`M'`$, such that for $`0<\varpi\le c'\rho`$ and $`|m|<1`$ the maps $`\Xi`$ and $`\Xi^{-1}`$ are defined and holomorphic on $`𝔻_{M',2\varpi}`$, with values in $`𝔻_{M',3\varpi}`$, and*

```math
|\Xi_{𝔫}-X_{𝔫}|,\ |(\Xi^{-1})_{𝔫}-X_{𝔫}|\le C'(\varpi/\rho)^2\,\varpi\,\langle𝔫\rangle^{-M'/2-1}.
```

*For $`|m|\le\frac12`$ the function of $`(u;m)`$ which these transformations add to $`\theta_*`$ is bounded there by $`C'\varpi^4\rho^{-2}`$.*

*Proof.* Let $`F`$ be one of the generating functions, $`F=F_{(1)}`$ or $`F=F_j`$ in one of the sweeps. By (1) and (3) in the proof of Proposition 3.5 $`|\widetilde F_j(\lambda)|\le CN_j^{-1}\varepsilon(c\rho)^{2-|\lambda|}\min(1,V_1(\lambda)^{-1})`$, and $`|\widetilde F_{(1)}(\lambda)|\le\varepsilon\rho^{2-|\lambda|}/|D(\lambda)|`$. Consider

```math
\partial_{X_{𝔫}}F=\sum_rr\sum_\varkappa\widetilde F(𝔫+\varkappa)X^\varkappa
```

on $`𝔻_{M',3\varpi}`$, where $`\varkappa`$ runs over the $`(r-1)`$-tuples of letters. Let $`\lambda=𝔫+\varkappa`$, $`n`$ the mode of $`𝔫`$.

(A) *Terms with $`k_n(\lambda)\neq0`$.* By (2.2) $`\varkappa`$ contains a letter $`𝔠`$ with $`\langle𝔠\rangle\ge\langle n\rangle/r`$, and $`𝔠`$ is determined by the other letters of $`\varkappa`$. Since $`\sum_{𝔠}\langle𝔠\rangle^{-M'/2}\le C`$, $`\sum_\varkappa|X^\varkappa|\le r^{1+M'/2}(C\varpi)^{r-1}\langle n\rangle^{-M'/2}`$. For $`F_j`$ we have $`\langle n\rangle\le w_1(k(\lambda))<2N_j`$, so for $`\varpi\le c'\rho`$ these terms are bounded by $`C'N_j^{-1}𝟏_{\{\langle n\rangle<2N_j\}}(\varpi/\rho)^2\varpi\langle n\rangle^{-M'/2}`$, and the sum over $`j`$ is at most $`C'(\varpi/\rho)^2\varpi\langle n\rangle^{-M'/2-1}`$. For $`F_{(1)}`$ and good $`\lambda`$ we have the gain $`|D|^{-1}\le8/\langle n\rangle`$, and for bad $`\lambda`$ all letters of $`\varkappa`$ are $`\ge\frac12\langle n\rangle`$, which gives more than the factor $`\langle n\rangle^{-1}`$.

(B) *Terms with $`k_n(\lambda)=0`$.* They do not occur in $`F_{(1)}`$. Then $`\varkappa=\bar{𝔫}+\varkappa'`$, and $`|X_{\bar{𝔫}}|\le3\varpi\langle n\rangle^{-M'/2}`$. If $`n=i_1(\lambda)`$, then $`V_1(\lambda)^{-1}\le v_1(\lambda)/\langle n\rangle\le\langle n\rangle^{-1}\sum_{𝔠\in\varkappa'}\langle𝔠\rangle`$, and $`\sum_{𝔠}\langle𝔠\rangle^{1-M'/2}\le C`$. If $`n`$ is a simple pair different from $`i_1(\lambda)`$, then $`\varkappa'`$ contains the two letters of $`i_1(\lambda)`$, $`\langle i_1(\lambda)\rangle\ge\langle n\rangle`$. If $`n`$ is not a simple pair, $`\varkappa'`$ contains another letter of mode $`n`$. In all cases the sum over $`\varkappa'`$ has an additional factor $`\le C\langle n\rangle^{-1}`$, and because of the factor $`N_j^{-1}`$ the sum over $`j`$ is again at most $`C'(\varpi/\rho)^2\varpi\langle n\rangle^{-M'/2-1}`$.

So the sum over all generating functions of the bounds of $`|\partial_{X_{\bar{𝔫}}}F|`$ is at most $`C'(\varpi/\rho)^2\varpi\langle n\rangle^{-M'/2-1}\le\frac12\varpi\langle n\rangle^{-M'/2}`$ for $`\varpi\le c'\rho`$. Hence the successive flows, starting in $`𝔻_{M',2\varpi}`$, stay in $`𝔻_{M',3\varpi}`$, and the total displacement is bounded as asserted; the same is true for the inverse maps in the reversed order. The last assertion follows from $`\dot\theta_*=\partial_mF`$, Cauchy's estimate in $`m`$, and $`\sum_F\sup|F|\le C'\varpi^4\rho^{-2}`$, which is proved in the same way. For small $`c'`$ both sides of $`(𝒩+P)\circ\Xi=𝒩+P'`$ are holomorphic on the polydisc $`𝔻_{M',2\varpi}`$, so the identity holds there. ∎

### 3.6 Application to (1.1)

*Fixed numbers.* From now on

```math
q=10^8,\qquad p=4q,\qquad M\ge M_0:=10^{15} .
```

By Lemma 2.1 $`|P_{\rm red}|_\rho\le C(f)\rho^2`$ for $`\rho\le1`$ (without the terms of degree $`0`$). We choose $`\rho=\rho_0(f)`$ so small that Proposition 3.5 can be applied with $`p=4q`$, and get

```math
K\circ\Xi=𝒩+P'+(\text{a function of }m),\qquad|\widetilde P'(\lambda)|\le C_0^{|\lambda|}\min\bigl\{1,\ W(\lambda)^{-4q},\ V_2(\lambda)^{-1}\bigr\},\quad|m|<1, \qquad(3.7)
```

with $`C_0=C_0(f)`$; *the monomials of $`P'`$ satisfy (2.2), those of degree $`4`$ are $`-\frac12\beta(m)\sum_n|u_n|^4`$, $`\beta(m)=b+O(m)`$, and all others have degree $`\ge6`$.* Lemma 3.6 holds for $`\Xi=\Xi(\cdot;m)`$ with $`\varpi\le c'(f,M')`$, and constants which depend on $`f`$ and $`M'`$.

### 3.7 Dispersion of higher order

This section is not used later. *Theorems 1 and 2 are true also for the equations*

```math
\mathrm iu_t=(-\partial_x^2)^{𝖾}u+f(|u|^2)u,\qquad𝖾=2,3,4,\dots, \qquad(3.8)
```

*with $`n^{2𝖾}`$ in place of $`n^2`$ in (1.5), and with $`A_0,A_1`$ depending also on $`𝖾`$.* In the whole paper the special form of the numbers $`n^2`$ is used only in two ways: $`D(k)`$ is an integer, and Lemma 3.2 and the remark after its proof hold. Now let $`𝒩=\sum_nn^{2𝖾}|u_n|^2`$ and $`D(k)=\sum_nn^{2𝖾}k_n`$, again an integer. Let $`\lambda`$ satisfy (2.2), $`r=|\lambda|`$, $`k=k(\lambda)\ne0`$, $`w_1=w_1(k)`$. We show:

(a′) *if $`r=4`$, then $`\lambda`$ contains no pair of conjugate letters, $`|D(\lambda)|\ge2`$, and $`|D(\lambda)|\ge c_{𝖾}w_1`$ with a constant $`c_{𝖾}\in(0,\frac18]`$;*

(b′) *if $`w_4(\lambda)\le w_1^{1/2}/(8r)`$, then $`|D(\lambda)|\ge\frac12w_1`$.*

As after Lemma 3.2 it follows that $`|k|\ge6`$ if $`k\ne0`$ and $`D(k)=0`$: $`|k|`$ is even, $`|k|=2`$ is impossible by (2.2), and $`|k|=4`$ by (a′) applied to the reduced monomial. If a vertex is called good when $`|D(\lambda_v)|\ge c_{𝖾}w_1(k(\lambda_v))`$, then by (a′), (b′) all vertices of $`F_{(1)}`$ and of the functions $`F_j`$ are good; the notion of a bad vertex is not needed. In Step 0 of the proof of Proposition 3.5 the numbers $`16`$, $`32`$ in front of $`|D|`$ are replaced by $`2/c_{𝖾}`$, $`4/c_{𝖾}`$, and in the proofs of Lemmas 3.6 and 13.2 the gain $`8/\langle n\rangle`$ by $`1/(c_{𝖾}\langle n\rangle)`$. So Sections 3.3–3.6, and all the following sections, remain true with constants which depend also on $`𝖾`$. (Solutions of (3.8) are understood in the sense of Duhamel's formula in $`H^\sigma`$, equivalently for every Fourier coefficient, as in Section 10.3.)

*Proof of (a′).* Let $`\lambda=\{(a,+),(b,+),(c,-),(d,-)\}`$, $`s=a+b=c+d`$, $`x=a-b`$, $`y=c-d`$. As in Lemma 3.2 there is no conjugate pair, and $`x^2-y^2=4(a-c)(a-d)\ne0`$. We have $`a^{2𝖾}+b^{2𝖾}=2^{1-2𝖾}\sum_{l=0}^{𝖾}\binom{2𝖾}{2l}s^{2(𝖾-l)}x^{2l}`$, and the same for $`c,d`$ with $`y`$. Hence

```math
D(\lambda)=\pm2^{1-2𝖾}(x^2-y^2)\sum_{l=1}^{𝖾}\binom{2𝖾}{2l}s^{2(𝖾-l)}\sum_{i=0}^{l-1}x^{2i}y^{2(l-1-i)} .
```

All terms of the sum are $`\ge0`$; the terms with $`l=1`$ and $`l=𝖾`$ show that it is at least $`\max(|s|,|x|,|y|)^{2𝖾-2}\ge w_1^{2𝖾-2}\ge w_1`$ (each of the modes is half the sum or half the difference of $`s`$ and $`x`$, or of $`s`$ and $`y`$). As $`|x^2-y^2|\ge4`$, $`|D|\ge2^{3-2𝖾}w_1^{2𝖾-2}\ge c_{𝖾}w_1`$ with $`c_{𝖾}=\min(\frac18,2^{3-2𝖾})`$, so $`D\ne0`$, and $`D`$ is even, because $`n^{2𝖾}\equiv n`$ modulo $`2`$ and $`\sum nk_n=0`$.

*Proof of (b′).* As in the proof of Lemma 3.2(b) we cancel the conjugate pairs and have $`n_1=w_1\ge(8r)^2`$ (without loss of generality $`n_1>0`$), $`\varsigma_1=+`$, $`|n_3|\le|n_2|\le w_1`$, $`n_1+\varsigma_2n_2+\varsigma_3n_3=-s`$, $`|s|\le\frac18w_1^{1/2}`$, and $`\sum_{i\ge4}n_i^{2𝖾}\le r(w_1^{1/2}/(8r))^{2𝖾}\le\frac1{64}w_1^{𝖾}`$. Let $`D'=n_1^{2𝖾}+\varsigma_2n_2^{2𝖾}+\varsigma_3n_3^{2𝖾}`$. We use $`w_1^{2𝖾}-(w_1-1)^{2𝖾}\ge w_1^{2𝖾-1}`$. If $`\varsigma_2=\varsigma_3=+`$, then $`D'\ge w_1^{2𝖾}`$. If $`\varsigma_2=-`$, $`\varsigma_3=+`$, then $`n_2\ne n_1`$, since there is no conjugate pair, and $`n_2\neq-n_1`$, since otherwise $`|n_3|=|2w_1+s|>w_1`$. So $`|n_2|\le w_1-1`$ and $`D'\ge w_1^{2𝖾-1}`$. The case $`\varsigma_2=+`$, $`\varsigma_3=-`$ is the same with $`n_2`$ and $`n_3`$ interchanged. Let $`\varsigma_2=\varsigma_3=-`$, so $`n_2+n_3=w_1+s>0`$ and $`n_2\ge\frac12(w_1+s)`$; again $`n_2\ne n_1`$, so $`n_2\le w_1-1`$. The function $`t\mapsto t^{2𝖾}+(w_1+s-t)^{2𝖾}`$ is convex. So $`n_2^{2𝖾}+n_3^{2𝖾}`$ is at most the maximum of its values at $`t=\frac12(w_1+s)`$ and $`t=w_1-1`$, which are at most $`\frac12w_1^{2𝖾}`$ and $`(w_1-1)^{2𝖾}+(1+|s|)^{2𝖾}\le w_1^{2𝖾}-w_1^{2𝖾-1}+\frac1{16}w_1^{𝖾}`$ (because of $`w_1^{1/2}\ge8r\ge32`$ we have $`|s|\le w_1/256`$ and $`1+|s|\le\frac14w_1^{1/2}`$). Hence $`D'\ge\frac{15}{16}w_1^{2𝖾-1}`$. In all cases $`|D|\ge\frac{15}{16}w_1^{2𝖾-1}-\frac1{64}w_1^{𝖾}\ge\frac12w_1`$. ∎

---

Next part: [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-2.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-2.md) (Section 4).
