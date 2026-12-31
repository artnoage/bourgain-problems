*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. The text is self-contained; it continues `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` in this folder. Seven other AI agents, who had no part in writing the text, audited it, each of them a part: `AUDIT-NLS-INTERVAL-DIRICHLET-1.md` (Section 2 and Sections 3.1 to 3.5), `AUDIT-NLS-INTERVAL-DIRICHLET-2.md` (Sections 3.6 to 3.8), `AUDIT-NLS-INTERVAL-DIRICHLET-3.md` (Sections 4 and 5), `AUDIT-NLS-INTERVAL-DIRICHLET-4.md` (Sections 6 and 7), `AUDIT-NLS-INTERVAL-DIRICHLET-5.md` (Sections 8 and 9), `AUDIT-NLS-INTERVAL-DIRICHLET-6.md` (Sections 0, 1, 10, 11 and 12, with the literature) and `AUDIT-NLS-INTERVAL-DIRICHLET-7.md` (the architecture of the proof, all exponents and the order of the choices). They found no gap and no error in the mathematics. The author of the last report read the whole text and derived every lemma of Sections 2 to 10 again. There is no independent reconstruction of the proof, which is long (more than 260 kB). The reports contain second derivations of critical steps: Lemmas 3.6 and 3.7(b) (report 1), the increase of the order in Step 1 of the proof of Proposition 3.9 and the fact on functions of the actions which is used in Lemma 3.11(b) (report 2), Lemmas 4.4(b), 5.4(c) and 5.6(a) to (c) (report 3), Lemma 6.5 on the resonances of four high modes (report 4; report 7 derives its main term by perturbation theory), Lemma 8.1 (report 5), Lemma 10.1 and the limit $`N\to\infty`$ in Section 10.3 (report 6). The corrections of the auditors are made in this version. They concern hypotheses and reasons which had been used without being named, explanations (for instance on the inverse of the first transformation in Section 3.7, on the inductive statement in Section 6.1, and on the reason why the normal form, and not the equation, is restricted to finitely many modes, in Section 9.3), and the credits: a theorem of J. Geng (2012), a computation of J. Bernier, E. Faou and B. Grébert (2018) and questions of J. Pöschel and S. Kuksin had not been named in Section 12. The remark in Section 11 that the condition $`f'(0)\ne0`$ cannot be omitted is due to an auditor. This version also has the corrections which the auditors of the note on the circle had asked for at the parallel places. No theorem and no estimate has changed. It is not refereed, and no human has checked it. For display on GitHub the formulas have another typographic form than in the audited version, and the text is divided into seven files. sha256 of the version that was audited: 6fcefa69a89b778c9c12810d0392d98e17a08640eff043142c1907d95088b5f3.*

# The nonlinear Schrödinger equation on an interval with Dirichlet boundary conditions: invariant tori of full dimension through typical initial data with polynomially decaying coefficients

**Addenda**. `NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md` treats Gaussian and infinitely differentiable random data and constructs an invariant probability measure which is absolutely continuous with respect to a Gaussian measure on a space of smooth functions. `NOTE-NLS-INTERVAL-OTHER-CONDITIONS.md` treats Neumann and mixed boundary conditions. The addenda have their own audits.

**Contents.** The text is one proof. It is divided into seven files, because GitHub shows only a limited number of formulas in one file.

| Section | File |
|---|---|
| 0. Summary | this file |
| 1. Results | this file |
| 2. Odd functions, the Hamiltonian and the mass | this file |
| 3. A normal form without small divisors (3.1 to 3.5) | this file |
| 3. (continued: 3.6 to 3.8) | [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-2.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-2.md) |
| 4. Series, quasi-norms and flows | [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-3.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-3.md) |
| 5. Numbers, modes, and the initial Hamiltonian | [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-4.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-4.md) |
| 6. One step | [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-5.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-5.md) |
| 7. The probability of small divisors | [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-6.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-6.md) |
| 8. The weak terms and the good set | [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-6.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-6.md) |
| 9. The tori for finite $`N`$ | [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-7.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-7.md) |
| 10. The law of the parameters, and the limit $`N\to\infty`$ | [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-7.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-7.md) |
| 11. What this does and does not settle | [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-7.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-7.md) |
| 12. What is due to others | [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-7.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-7.md) |

## 0. Summary

We study the nonlinear Schrödinger equation with Dirichlet boundary conditions

```math
\mathrm iu_t=-u_{xx}+f(|u|^2)u,\quad0< x<\pi,\qquad u(t,0)=u(t,\pi)=0,\qquad f(y)=\sum_{p=1}^df_py^p,\quad f_p\inℝ,\quad f'(0)\ne0 .
```

There is no potential and no other parameter in the equation. We write $`u=\sqrt2\sum_{j\ge1}q_j\sin jx`$.

* **Theorem 1.** Let $`M\ge10^{15}`$, let $`A>0`$ be small, depending on $`f`$ and $`M`$, and let $`q_j(0)=(Aj^{-M})^{1/2}\zeta_j`$ with independent $`\zeta_j`$, which are uniformly distributed on the annulus $`\frac12\le|\zeta|^2\le1`$. Then with probability at least $`1-A^{1/1000}`$ the solution is almost periodic in time with values in $`H^\sigma`$ for all $`\sigma<\frac{M-1}2`$, it lies on an invariant torus of full dimension on which the flow is conjugate to a linear flow with rationally independent frequencies, and
```math
\bigl||q_j(t)|^2-|q_j(0)|^2\bigr|\le5A^{1/2}|q_j(0)|^2\qquad\text{for all }j\ge1\text{ and all }t\inℝ .
```

J. Bourgain proposed this equation in 1996, in a paper on Dirichlet boundary conditions, as "a natural example" for a proof of long time stability for typical small initial data, which exploits the dependence of the frequencies on the actions, the "twist" (Geom. Funct. Anal. 6, p. 214–215; the exact quotation is in Section 12). For the data of Theorem 1 the actions are almost conserved not only for long times, but for all times. The same equation on the circle, with typical data in the space of all periodic functions, was treated in [K]. The solutions of the Dirichlet problem correspond to the odd periodic functions, which form a null set for the measure in [K]; and the proof of [K] does not apply to them, for the following reason.

*The new difficulty.* On the circle the conservation of mass and momentum and the equation $`\sum k_nn^2=0`$ imply that a non-trivial resonant term contains at least six letters with a non-zero index. For odd functions the modes $`n`$ and $`-n`$ have the same action, the momentum is conserved only up to the signs of the modes, and there are resonances of four modes, for instance

```math
1^2+8^2=4^2+7^2,\qquad\text{in general}\quad a^2+b^2=c^2+d^2 .
```

They occur in the Hamiltonian in terms like $`|q_1|^2q_1q_8\bar q_4\bar q_7`$. (In degree $`4`$ they do not occur, since $`\pm1\pm8\pm4\pm7\ne0`$ for all signs.) If all four modes are high, a change of the actions of these modes gives only lower bounds for the divisor which are not larger than these very small actions, and this is not sufficient for removing the term; on the other hand the term is too large to be kept for ever (Section 1.3). On the circle the corresponding terms contain at least six letters of high modes, they are much smaller, and they are kept in [K]. The solution is that *the divisors of the quadruples are bounded from below by the actions of the low modes*. The frequency of the mode $`j`$ contains the term

```math
-\frac{f'(0)^2}8\sum_{l\ne j}|q_l|^4\Bigl(\frac1{(j-l)^2}+\frac1{(j+l)^2}\Bigr),
```

which comes from the terms of degree $`6`$ in the normal form (on the circle they were computed before by Bernier, Faou and Grébert, see Section 12), and for a quadruple $`a^2+b^2=c^2+d^2`$ of high modes the contributions of the modes $`l<a`$ to the divisor $`\omega_a+\omega_b-\omega_c-\omega_d`$ all have the same sign; the absolute value of their sum is at least $`\frac14f'(0)^2(\sum_{l<a}|q_l|^4)\,\kappa\cdot z`$, where $`\kappa\cdot z=a^{-2}+b^{-2}-c^{-2}-d^{-2}\ge\frac12a^{-4}>0`$. If $`a^{M-4}`$ is much larger than $`1/A`$, this is much larger than the actions $`Aa^{-M}`$ of the four modes; for the other quadruples a change of the actions of these modes is sufficient. All other contributions to this divisor have to be compared with $`\kappa\cdot z`$, and not only with $`a^{-2}`$; for quadruples with $`c-a\ll a`$ this is a much stronger condition. This requires more precise information on the normal form: the coefficients which belong to the action of a high mode $`h`$ must have an expansion in powers of $`1/h`$, in which the odd powers cancel between $`h`$ and $`-h`$.

*The proof* follows [K]; it is written down completely, because the new terms and the new bounds have consequences for all parts of the iteration. The main new points are the following.

1. *Odd points (Section 2).* We work with functions of all variables $`u_n`$, $`n\inℤ`$, for which charge and momentum are conserved, and evaluate them only at odd points. The resonances and divisors depend on the *folded index* $`\kappa_j=k_j+k_{-j}`$.

2. *A normal form with expansions in $`1/h`$ (Section 3).* The class of functions with such expansions is not obviously preserved by the transformations, because the divisors depend on $`h`$. It is preserved with an increasing order: after each of finitely many sweeps the coefficients which do not come from functions of the actions decrease faster by one power of $`1/h`$.

3. *The derivative in the direction of a quadruple (Sections 4–6).* The norms contain, besides the derivatives with respect to the actions of the high modes, the derivatives $`\partial_\kappa=(\kappa\cdot z)^{-1}\sum\kappa_j\partial_{I_j}`$.

4. *Weak terms (Sections 6, 8).* Resonant terms with a folded index of length $`\ge6`$ are kept until one of their modes has become active, as in [K]. Resonant quadruples are also kept until one of their modes has become active, but only as long as the scale $`2^{-m_n}`$ of the iteration is larger than $`2^{-2.1m_0}`$, where $`2^{-m_0}`$ is about $`A`$; after that also the quadruples without active modes are removed, by the lower bound above (Lemma 6.5).

5. *Neutral terms (Section 6).* There are terms with a non-zero index $`k`$ and the folded index $`0`$. At odd points they are functions of the actions, and change the frequencies. Their second derivatives with respect to the actions are not small in the sense of [K], but they are concentrated near the diagonal; this changes the estimate of the probability of small divisors (Section 7).

**Conventions.** [K] is the note "The nonlinear Schrödinger equation on the circle without external parameters: invariant tori of full dimension through typical initial data with polynomially decaying Fourier coefficients", `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` and its four further parts; [D] is `NOTE-GIVEN-DATUM.md`, [E] is `NOTE-LATTICE-WITHOUT-PARAMETERS.md`; all are in this folder. The present text is self-contained; [K] is quoted for comparison only. $`C,c`$ denote positive constants which may change from line to line; they are absolute, or they depend only on the quantities which are indicated. The letter $`n`$ denotes a mode in Sections 1–3, and the number of a generation in Sections 5–10; as the index of a component $`u_n`$, and in sums over all modes, it denotes a mode also in the later sections. $`Y_{(n)}`$ in Section 6.4 is a function and $`Y_n`$ a number. $`𝒩`$ denotes the quadratic Hamiltonian, the set of new modes in Lemma 4.5 and a set of indices in (6.12). The number $`p`$ in the proof of Lemma 7.2 has nothing to do with $`p_{n,i}`$ or with $`p=4q`$. The letter $`b`$ denotes $`f'(0)`$; only in quadruples $`a^2+b^2=c^2+d^2`$, where it is the largest mode, and in the proof of Lemma 3.2(a) it denotes a mode. $`\theta_n`$ (or $`\theta_h`$) are angles, $`\theta_*`$ is the angle which is conjugate to the mass $`m`$; $`m_n`$ are the exponents of the scales.

## 1. Results

### 1.1 The equation and the data

We consider the nonlinear Schrödinger equation

```math
\begin{gathered}\mathrm iu_t=-u_{xx}+f(|u|^2)u,\quad0< x<\pi,\qquad u(t,0)=u(t,\pi)=0,\\ f(y)=\sum_{p=1}^df_py^p,\quad f_p\inℝ,\quad b:=f_1=f'(0)\ne0.\end{gathered} \qquad(1.1)
```

There are no parameters in the equation; $`f`$ is fixed. We write

```math
u(t,x)=\sqrt2\sum_{j\ge1}q_j(t)\sin jx,\qquad\|u\|_{H^\sigma}^2=\sum_{j\ge1}j^{2\sigma}|q_j|^2 . \qquad(1.2)
```

(For $`\sigma\ge0`$ this is, up to a constant factor, the norm of the odd $`2\pi`$-periodic extension of $`u`$ in $`H^\sigma(ℝ/2\piℤ)`$; $`H^\sigma`$ is the space of all $`u`$ with a finite norm; for $`\sigma>\frac52`$ this includes the conditions $`\partial_x^{2k}u(0)=\partial_x^{2k}u(\pi)=0`$, $`2k<\sigma-\frac12`$.) The initial data are random,

```math
q_j(0)=a_j^{1/2}\zeta_j,\qquad a_j=Aj^{-M},\qquad0< A\le1, \qquad(1.3)
```

where the $`\zeta_j`$, $`j\inℕ=\{1,2,\dots\}`$, are independent and uniformly distributed, with respect to the area, on the annulus $`\{\zeta\inℂ:\frac12\le|\zeta|^2\le1\}`$. $`𝐏`$ is the distribution of $`\zeta=(\zeta_j)`$. The data belong to $`H^\sigma`$ for all $`\sigma<\frac{M-1}2`$, and never to $`H^{(M-1)/2}`$. $`𝕋^{ℕ}`$, $`𝕋=ℝ/2\piℤ`$, has the product topology. $`ℤ^{ℕ}_{\rm fin}`$ is the set of the $`k\inℤ^{ℕ}`$ with finite support.

**Theorem 1.** *Let $`f`$ be as in (1.1), and let $`M\ge M_0:=10^{15}`$. There is $`A_0=A_0(f,M)>0`$ such that for $`0<A\le A_0`$ with probability at least $`1-A^{1/1000}`$ the following is true.*

*(a) (Invariant torus of full dimension.) There are $`\widehat\omega\inℝ^{ℕ}`$ with*

```math
k\cdot\widehat\omega=\sum_jk_j\widehat\omega_j\ne0\qquad\text{for all }k\inℤ^{ℕ}_{\rm fin}\setminus\{0\}, \qquad(1.4)
```

*a point $`𝗑\in𝕋^{ℕ}`$ and an injective map $`𝒦:𝕋^{ℕ}\to\bigcap_{\sigma<(M-1)/2}H^\sigma`$, continuous into every $`H^\sigma`$, $`\sigma<\frac{M-1}2`$, such that for every $`\theta\in𝕋^{ℕ}`$ the function $`t\mapsto𝒦(\theta+t\widehat\omega)`$, $`t\inℝ`$, is a solution of (1.1), and such that $`u(t)=𝒦(𝗑+t\widehat\omega)`$ is the solution with the initial value (1.3). It is an almost periodic function of $`t`$ with values in $`H^\sigma`$, and its orbit is dense in the compact set $`𝒦(𝕋^{ℕ})`$.*

*(b) (Actions.) Let $`𝒦_j(\theta)`$ be the coefficient $`q_j`$ of $`𝒦(\theta)`$. For all $`j\ge1`$ and all* $`\theta\in𝕋^{ℕ}`$

```math
\bigl||𝒦_j(\theta)|^2-|q_j(0)|^2\bigr|\le5A^{1/2}\,|q_j(0)|^2; \qquad(1.5)
```

*in particular $`\bigl||q_j(t)|^2-|q_j(0)|^2\bigr|\le5A^{1/2}|q_j(0)|^2`$ for all $`j\ge1`$ and all $`t\inℝ`$. More precisely $`𝒦_j(\theta)=v_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))`$ with numbers $`v_j>0`$ and continuous functions $`g_j`$ on $`𝕋^{ℕ}`$, $`|g_j|\le A^{1/2}`$.*

*(c) (Frequencies.) There is $`\omega_*\inℝ`$, $`|\omega_*|\le A^{1/4}`$, such that for all* $`j\ge1`$

```math
|\widehat\omega_j-j^2-\omega_*|\le\frac{2A^{1/25}}j. \qquad(1.6)
```

**Corollary.** *Let $`M\ge M_0`$. For almost all $`\zeta`$ there is $`l_0(\zeta)`$ such that for all $`l\ge l_0(\zeta)`$ the assertions (a)–(c) are true for the initial data (1.3) with $`A=2^{-l}`$.*

*Proof.* $`\sum_l2^{-l/1000}<\infty`$, and the lemma of Borel and Cantelli. ∎

### 1.2 Comments

1. *The type of the statement.* We do not prescribe the actions or the frequencies of a torus. We prescribe the initial value, which is random, and show that with a probability close to $`1`$ it lies on an invariant torus of full dimension. So the union of these tori has nearly full measure with respect to the distribution of the data (1.3), which is a product measure on the set $`\{\frac12a_j\le|q_j|^2\le a_j\text{ for all }j\}`$. About the exceptional data nothing is said.

2. *The relation to the periodic problem.* The odd $`2\pi`$-periodic extension of a solution of (1.1) is a solution of the same equation on the circle. So Theorem 1 gives tori in the space of odd periodic functions. In the space of all periodic functions the typical data of [K] have $`|u_n|\ne|u_{-n}|`$ for all $`n\ne0`$; neither of the two results contains the other one.

3. *All times.* By (1.5) $`\sup_{t\inℝ}\|u(t)\|_{H^\sigma}\le(1+3A^{1/2})\|u(0)\|_{H^\sigma}`$ for every $`\sigma<\frac{M-1}2`$. So for these data there is no growth of the Sobolev norms.

4. *The number* $`M_0`$ has no significance. The proof needs $`M`$ to be large in comparison with the number $`q=10^8`$, which in turn is large in comparison with the reciprocal of the smallest margin in a list of inequalities for exponents.

5. *The lower bound* $`|\zeta_j|^2\ge\frac12`$ can be replaced by $`|\zeta_j|^2\ge\alpha_0`$ with a fixed number $`\alpha_0\in(0,1)`$ (with the obvious changes); the special value $`\frac12`$ is used only to simplify the notation; the constants and $`A_0`$ then depend on $`\alpha_0`$. In [K] also Gaussian data are treated, for which there is no lower bound. For Dirichlet boundary conditions this is not done in this note. It is done in the addendum `NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md`.

### 1.3 The resonances

This section explains the main idea; it is not used in the proofs. Let $`\omega_j`$ be the frequencies, and let $`\kappa\inℤ^{ℕ}_{\rm fin}\setminus\{0\}`$ be an index with $`\sum\kappa_j=0`$ and $`\sum j^2\kappa_j=0`$. If one of the modes of $`\kappa`$ has an action which is not too small, a lower bound for $`|\kappa\cdot\omega|`$ can be obtained by a change of this action, with a small probability of exceptions. Consider now the case that all modes of $`\kappa`$ have very small actions. On the circle the corresponding terms of the Hamiltonian contain at least six letters of such modes; they are so small that they can be kept until one of these modes becomes important for the iteration. For Dirichlet boundary conditions $`\kappa`$ can be a quadruple $`\pm(𝐞_a+𝐞_b-𝐞_c-𝐞_d)`$ with $`a<c\le d<b`$. For example, for all $`a\ge1`$ and

```math
b=3a+5,\quad c=a+3,\quad d=3a+4\qquad\text{we have}\qquad a^2+b^2=c^2+d^2,\quad a+b-c-d=-2 .
```

So the monomial $`u_1\bar u_{-1}u_au_b\bar u_c\bar u_d`$ satisfies the conservation of the momentum, and at odd points it is a multiple of $`|q_1|^2q_aq_b\bar q_c\bar q_d`$. If $`f_2\neq0`$, the Hamiltonian contains such a term already before any transformation. Its size $`A(a_aa_ba_ca_d)^{1/2}`$ is $`A`$ times the square of the smallest of the four actions, up to a factor which depends only on $`M`$. So its relative size does not tend to zero for $`a\to\infty`$, and there are infinitely many terms of this kind. If their divisors could vanish, one would have to expect that the resonances destroy the tori for a set of actions whose relative measure is not small in the sum over $`a`$. Therefore a lower bound for $`|\kappa\cdot\omega|`$ is needed for *all* quadruples of high modes.

By Lemma 3.12 the terms of degree $`6`$ of the normal form which are functions of the actions give in the frequency $`\omega_j`$ the term

```math
-\frac{f'(0)^2}8\sum_{l\ne j}I_l^2\Bigl(\frac1{(j-l)^2}+\frac1{(j+l)^2}\Bigr),\qquad I_l=|q_l|^2,\qquad\frac1{(j-l)^2}+\frac1{(j+l)^2}=\frac2{j^2}+\frac{6l^2}{j^4}+\dots\quad(l< j),
```

where the coefficients of the expansion are positive. For a quadruple all sums $`\sum_j\kappa_jj^{-2k}`$, $`k\ge1`$, have the same sign (Lemma 3.11). So the contributions of the low modes to $`\kappa\cdot\omega`$ cannot cancel each other, and they are at least of the size $`A^2a^{-4}`$, up to a constant which depends on $`f'(0)`$, whereas the actions of the four modes are at most $`Aa^{-M}`$. (Lower bounds of this kind, which do not contain the actions of the high modes, were used before by Bernier, Faou and Grébert on the circle, for generic data and long times; see Section 12.) The proof has to show that this is the main term of $`\kappa\cdot\omega`$. All other terms have to be compared with the number $`\kappa\cdot z=\sum_j\kappa_jj^{-2}`$, which is much smaller than $`a^{-2}`$, if $`c-a`$ is much smaller than $`a`$.

### 1.4 Plan of the proof

In Section 2 the odd functions are embedded into the space of all periodic functions, and the mass is introduced as an additional parameter. In Section 3 the Hamiltonian is transformed to a normal form with good properties of the coefficients. Section 4 contains the general tools: quasi-norms for series in action-angle variables, flows, and changes of the units. In Section 5 the Hamiltonian is restricted to the modes $`|n|\le N`$; all estimates up to the end of Section 9 are uniform in $`N`$. Section 5 also fixes all numbers, in particular the sequence of the generations $`n=0,1,2,\dots`$ with the scales $`2^{-m_n}`$, and estimates the initial Hamiltonian. Section 6 describes one step of the iteration. Section 7 estimates the probability of small divisors, Section 8 the resonant terms which are not removed immediately, and the probability of the exceptional set. Section 9 gives the tori for finite $`N`$, and Section 10 the limit $`N\to\infty`$ and the proof of Theorem 1. Sections 11 and 12 contain remarks on what is and what is not proved, and on what is due to others.

## 2. Odd functions, the Hamiltonian and the mass

### 2.1 Odd functions

$`\langle n\rangle=\max(1,|n|)`$ for $`n\inℤ`$; $`⨍=\frac1{2\pi}\int_0^{2\pi}dx`$. The odd $`2\pi`$-periodic extension of a solution of (1.1) is a solution of the same equation on $`𝕋=ℝ/2\piℤ`$, because $`f(|u|^2)u`$ is odd if $`u`$ is odd; and the restriction of an odd solution to $`(0,\pi)`$ satisfies the boundary conditions. We write $`u=\sum_{n\inℤ}u_ne^{\mathrm inx}`$. By (1.2)

```math
u_j=\frac{q_j}{\sqrt2\,\mathrm i},\qquad u_{-j}=-u_j\quad(j\ge1),\qquad u_0=0. \qquad(2.1)
```

A point $`u=(u_n)_{n\inℤ}`$ with $`u_{-n}=-u_n`$ for all $`n`$ is called an *odd point*. For $`j\ge1`$ let

```math
I_j=|u_j|^2+|u_{-j}|^2;\qquad\text{at odd points }I_j=2|u_j|^2=2|u_{-j}|^2=|q_j|^2. \qquad(2.2)
```

The equation on $`𝕋`$ reads $`\mathrm i\dot u_n=\partial_{\bar u_n}H`$ with

```math
H(u)=𝒩(u)+P(u),\qquad𝒩=\sum_nn^2|u_n|^2,\qquad P(u)=\sum_{p=1}^{d}\frac{f_p}{p+1}⨍|u|^{2p+2}dx. \qquad(2.3)
```

Let $`(𝖲u)_n=-u_{-n}`$. The odd points are the fixed points of $`𝖲`$, and $`H\circ𝖲=H`$. *All Hamiltonians in this paper are invariant under $`𝖲`$.* If $`F`$ is such a function, then $`\partial_{\bar u_{-n}}F=-\partial_{\bar u_n}F`$ at odd points. So the flow of $`\mathrm i\dot u_n=\partial_{\bar u_n}F`$ maps odd points to odd points, and because of $`\partial_{\bar q_j}=\frac{\mathrm i}{\sqrt2}(\partial_{\bar u_j}-\partial_{\bar u_{-j}})`$ the equations for odd points are equivalent to

```math
\mathrm i\dot q_j=\partial_{\bar q_j}F_{\rm odd},\quad j\ge1,\qquad F_{\rm odd}(q):=F(u(q)). \qquad(2.4)
```

*In particular two functions which are invariant under $`𝖲`$ and which coincide at all odd points have the same flow on the odd points.* We work with functions of all variables $`u_n`$, $`n\inℤ`$, because then the conservation of momentum can be used, and we evaluate the results at odd points.

### 2.2 Brackets and monomials

As usual $`u`$ and $`\bar u`$ are treated as independent variables, where complex values are needed. The brackets are

```math
\{G,F\}=-\mathrm i\sum_n\bigl(\partial_{u_n}G\,\partial_{\bar u_n}F-\partial_{\bar u_n}G\,\partial_{u_n}F\bigr),\qquad\tfrac d{dt}G\circ\varphi_F^t=\{G,F\}\circ\varphi^t_F,
```

where $`\varphi_F^t`$ is the flow of $`\mathrm i\dot u_n=\partial_{\bar u_n}F`$. For $`u_n=𝖨_n^{1/2}e^{-\mathrm i\theta_n}`$, $`𝖨_n=|u_n|^2`$ (one variable for every $`n\inℤ`$), the equations are $`\dot\theta_n=\partial_{𝖨_n}F`$, $`\dot{𝖨}_n=-\partial_{\theta_n}F`$. In the variables $`q_j=I_j^{1/2}e^{-\mathrm i\vartheta_j}`$ of the odd points we have in the same way $`\dot\vartheta_j=\partial_{I_j}F_{\rm odd}`$, $`\dot I_j=-\partial_{\vartheta_j}F_{\rm odd}`$ with $`I_j`$ as in (2.2).

*Letters and monomials.* A *letter* is a pair $`𝔫=(n,\pm)`$, $`n\inℤ`$; $`X_{(n,+)}=u_n`$, $`X_{(n,-)}=\bar u_n`$; $`\bar{𝔫}`$ is the letter with the other sign, $`\langle𝔫\rangle=\langle n\rangle`$. A *monomial* $`\lambda`$ is a finite multiset of letters, $`X^\lambda`$ is the product of the corresponding variables, $`|\lambda|`$ is the number of letters with multiplicity. Its *index* is $`k(\lambda)\inℤ^{ℤ}`$, $`k_n(\lambda)=\#(n,-)-\#(n,+)`$ (multiplicities in $`\lambda`$). Put $`|k|=\sum|k_n|`$, $`D(\lambda)=\sum_nn^2k_n(\lambda)`$. *All Hamiltonians in this paper contain only monomials with*

```math
\sum_nk_n(\lambda)=0,\qquad\sum_nn\,k_n(\lambda)=0, \qquad(2.5)
```

i.e. they are invariant under $`u\mapsto e^{\mathrm i\varphi}u`$ and under translations of $`x`$. This property is inherited by brackets, and so is the invariance under $`𝖲`$. We have $`\{𝒩,X^\lambda\}=-\mathrm iD(\lambda)X^\lambda`$. A mode $`n`$ is called a *simple pair* of $`\lambda`$ if $`\lambda`$ contains each of the letters $`(n,+)`$ and $`(n,-)`$ exactly once. For $`\lambda=\{(n_\nu,\pm)\}`$ let $`𝖲\lambda=\{(-n_\nu,\pm)\}`$. As $`|\lambda|`$ is even by (2.5), $`X^\lambda\circ𝖲=X^{𝖲\lambda}`$; so invariance under $`𝖲`$ means that $`\lambda`$ and $`𝖲\lambda`$ have the same coefficient.

*The folded index.* For $`k\inℤ^{ℤ}`$ (with finite support) let $`\kappa(k)\inℤ^{ℕ}`$, $`ℕ=\{1,2,\dots\}`$,

```math
\kappa_j(k)=k_j+k_{-j}\quad(j\ge1).
```

At odd points $`X^\lambda=0`$ if the mode $`0`$ occurs in $`\lambda`$; otherwise $`X^\lambda`$ is, up to a factor $`\pm\mathrm i^{\cdot}`$ and powers of $`2`$, equal to $`e^{\mathrm i\kappa(k(\lambda))\cdot\vartheta}`$ times a product of powers of the actions $`I_j^{1/2}`$. So *a monomial without the mode $`0`$ is at odd points a function of the actions if and only if* $`\kappa(k(\lambda))=0`$; this may happen also if $`k(\lambda)\ne0`$, for instance for $`u_a\bar u_{-a}u_{-c}\bar u_{c}\,u_{l}\bar u_{-l}`$ with $`a-c+l=0`$. We have $`D(\lambda)=\sum_{j\ge1}j^2\kappa_j`$, and $`\sum_{j\ge1}\kappa_j=0`$ if the mode $`0`$ does not occur.

### 2.3 The mass as a parameter

Let $`𝐦(u)=\sum_n|u_n|^2`$; at odd points $`𝐦=\sum_{j\ge1}I_j`$.

**Lemma 2.1.** *There is a polynomial $`P_{\rm red}(u,\bar u;m)`$, whose monomials $`\lambda`$ in $`(u,\bar u)`$ satisfy (2.5), have no simple pairs and have $`|\lambda|\in\{0,4,6,\dots,2d+2\}`$, such that*

```math
P(u)=P_{\rm red}(u;𝐦(u)).
```

*Its coefficients are polynomials in $`m`$ which are bounded for $`|m|\le1`$ by a constant $`C(f)`$; the constant depends on $`f`$ only. The coefficient of a monomial depends only on the multiplicities of its letters; it does not change if the modes are renamed injectively such that (2.5) remains true. The terms with $`|\lambda|=4`$ and $`k(\lambda)=0`$ are $`-\frac12\beta(m)\sum_n|u_n|^4`$ with $`\beta(m)=b+O(m)`$.*

*Proof.* $`⨍|u|^{2p+2}=\sum_{(\alpha,\beta)}\frac{((p+1)!)^2}{\alpha!\,\beta!}u^\alpha\bar u^\beta`$, the sum over $`|\alpha|=|\beta|=p+1`$, $`\sum_nn(\alpha_n-\beta_n)=0`$. For given $`(\alpha,\beta)`$ let $`S`$ be the set of its simple pairs and $`u^\alpha\bar u^\beta=X^\varkappa\prod_{h\in S}|u_h|^2`$. The coefficient $`((p+1)!)^2/(\alpha!\beta!)`$ depends on $`\varkappa`$ only. For given $`\varkappa`$ (without simple pairs), $`S`$ runs over all sets with $`t=p+1-|\varkappa|/2`$ elements which are disjoint from the set $`\mathrm{supp}\,\varkappa`$ of modes of $`\varkappa`$. So the sum over $`S`$ is the elementary symmetric polynomial of degree $`t`$ of the numbers $`𝖨_h=|u_h|^2`$, $`h\notin\,\mathrm{supp}\,\varkappa`$, i.e. the coefficient of $`z^t`$ in

```math
\prod_{h\notin\,\mathrm{supp}\,\varkappa}(1+z𝖨_h)=\exp\sum_{a\ge1}\frac{(-1)^{a-1}z^a}a\Bigl(\sum_h𝖨_h^a-\sum_{h\in\,\mathrm{supp}\,\varkappa}𝖨_h^a\Bigr).
```

Here we replace $`\sum_h𝖨_h`$ (the case $`a=1`$ of the first sum) by $`m`$. The result is a polynomial in $`m`$, in the sums $`\sum_h𝖨_h^a`$ with $`a\ge2`$, and in the $`𝖨_h`$ with $`h\in\,\mathrm{supp}\,\varkappa`$. Multiplied by $`X^\varkappa`$ these give monomials without simple pairs: a mode $`h`$ in a factor $`𝖨_h^a`$, $`a\ge2`$, has multiplicities $`\ge2`$, and a mode of $`\mathrm{supp}\,\varkappa`$, which is not a simple pair of $`\varkappa`$, does not become one if it is multiplied by a power of $`𝖨_h`$. The number of ways in which a given monomial arises is bounded in terms of $`p`$, and its coefficient depends only on the multiplicities. A monomial with $`|\lambda|=2`$ would be $`u_a\bar u_{a'}`$, $`a=a'`$ by (2.5), a simple pair; this is excluded. For $`p=1`$ we get $`\frac b2\bigl(2(m^2-\sum 𝖨_h^2)+\sum_h𝖨_h^2\bigr)=bm^2-\frac b2\sum_h𝖨_h^2`$ for the terms with $`k=0`$; for $`p\ge2`$ the terms with $`|\lambda|=4`$ contain a factor $`m^{p-1}`$, and those with $`k=0`$ are multiples of $`m^{p-1}\sum_h𝖨_h^2`$. ∎

$`P_{\rm red}`$ is a series with infinitely many monomials of degree at most $`2d+2`$. It converges absolutely if $`\sum_n|u_n|<\infty`$, and all identities are used only for such $`u`$.

Let $`K(u;m)=𝒩(u)+P_{\rm red}(u;m)`$, so that $`H(u)=K(u;𝐦(u))`$. In $`K`$ the number $`m`$ is an independent parameter. We regard $`m`$ as an action variable with a conjugate angle $`\theta_*`$: on the phase space of the points $`(u,m,\theta_*)`$ we consider the equations

```math
\mathrm i\dot u_n=\partial_{\bar u_n}K,\qquad\dot m=0,\qquad\dot\theta_*=\partial_mK. \qquad(2.6)
```

**Lemma 2.2.** *Let $`(w(t),m,\theta_*(t))`$ be a solution of (2.6) with $`m=𝐦(w(0))`$, $`\theta_*(0)=0`$. Then $`u(t)=e^{-\mathrm i\theta_*(t)}w(t)`$ is a solution of $`\mathrm i\dot u_n=\partial_{\bar u_n}H`$ with $`u(0)=w(0)`$.*

*Proof.* By (2.5) $`𝐦(w(t))=m`$ for all $`t`$, and $`\partial_{\bar u_n}H=\partial_{\bar u_n}K+u_n\partial_mK`$ at $`m=𝐦(u)`$. Since $`K`$ and $`\partial_mK`$ are invariant under $`u\mapsto e^{\mathrm i\varphi}u`$, $`\mathrm i\dot u_n=\dot\theta_*u_n+e^{-\mathrm i\theta_*}\partial_{\bar u_n}K(w)=\partial_mK(u)u_n+\partial_{\bar u_n}K(u)=\partial_{\bar u_n}H(u)`$. ∎

All transformations below are flows of functions $`F(u;m)`$ with (2.5) in this extended phase space; they leave $`m`$ fixed, they leave $`𝐦(u)`$ fixed, and they add to $`\theta_*`$ a function of $`(u;m)`$, which is estimated by $`\partial_mF`$. The variable $`\theta_*`$ itself never occurs in a Hamiltonian. If two functions of $`(u;m)`$ which are invariant under $`𝖲`$ coincide at all odd points for all $`m`$, then their derivatives $`\partial_m`$ coincide there, too. So on the odd points their flows have also the same component $`\theta_*`$.

## 3. A normal form without small divisors

The aim of this section is a preliminary transformation, for all small $`u`$ (no set of small measure is excluded) and without small divisors (all divisors are non-zero integers), after which (i) all non-integrable terms have degree at least $`6`$; (ii) terms which couple high modes to low modes only are very small; (iii) the dependence on the action of a high mode $`i`$ has a gain $`1/\langle i\rangle`$; and, this is new in comparison with [K], (iv) *the coefficients which belong to the action of a high mode $`h`$ have an expansion in powers of $`1/h`$ with a remainder $`O(|h|^{-6})`$, whose coefficients depend neither on $`|h|`$ nor on the sign of* $`h`$. The properties (i)–(iii) are those of [K, Section 3]; property (iv) is needed for the resonances $`a^2+b^2=c^2+d^2`$, which exist under Dirichlet conditions, see Section 3.8. In this section all modes $`n\inℤ`$ occur, and the coefficients are bounded holomorphic functions of $`m`$ in the disc $`|m|<1`$; $`|f|`$ stands for $`\sup_{|m|<1}|f(m)|`$ if $`f`$ is such a coefficient. All sets $`𝒮`$ of monomials that will be used satisfy $`𝖲𝒮=𝒮`$ and $`\bar{𝒮}=𝒮`$, so that the generating functions are real and invariant under $`𝖲`$.

### 3.1 A norm for the coefficients, brackets and trees

A Hamiltonian is written as $`F=\sum_{r\ge4}\sum_{𝔫_1,\dots,𝔫_r}\widetilde F(𝔫_1,\dots,𝔫_r)X_{𝔫_1}\cdots X_{𝔫_r}`$ with symmetric coefficients (terms with $`r=0`$ are functions of $`m`$; they play no role and are omitted). So $`\widetilde F`$ is a function $`\widetilde F(\lambda)`$ of the monomial $`\lambda=\{𝔫_1,\dots,𝔫_r\}`$, which vanishes unless (2.5) holds, and the usual coefficient of $`X^\lambda`$ is $`\widetilde F(\lambda)`$ times the number of different orderings of $`\lambda`$. For a function $`𝔴(\lambda)\ge1`$ and $`\rho>0`$ let

```math
|F|_{𝔴,\rho}=\sum_{r}\rho^{r-2}\sup_{|\lambda|=r}𝔴(\lambda)|\widetilde F(\lambda)|,\qquad|F|_\rho=|F|_{1,\rho}.
```

By the definition of the bracket

```math
\{G,F\}^\sim(𝔫_1,\dots,𝔫_{r})=-\mathrm i\sum_{r_1+r_2=r+2}r_1r_2\ \mathrm{Sym}\Bigl[\sum_{𝔠}\pm\widetilde G(𝔠,𝔫_1,\dots,𝔫_{r_1-1})\,\widetilde F(\bar{𝔠},𝔫_{r_1},\dots,𝔫_{r})\Bigr], \qquad(3.1)
```

where $`\mathrm{Sym}`$ is the mean over all permutations of $`𝔫_1,\dots,𝔫_r`$. *The essential point is that by (2.5) the letter $`𝔠`$ is determined by* $`𝔫_1,\dots,𝔫_{r_1-1}`$; there is no sum over $`𝔠`$.

*Trees.* Let $`\mathrm{ad}_FG=\{G,F\}`$. By (3.1) $`(\mathrm{ad}_F^nG)^\sim(\lambda)`$ is a sum over trees $`T`$ of the following kind. $`T`$ has $`n+1`$ vertices; each vertex $`v`$ carries a monomial $`\lambda_v`$ with (2.5); one vertex, the *root*, belongs to $`G`$, the others belong to $`F`$; every edge joins a letter $`𝔠`$ of one vertex with a letter $`\bar{𝔠}`$ of another one, and every letter belongs to at most one edge. The letters which belong to no edge are the *leaves*, and $`\lambda=\lambda(T)`$ is the multiset of all leaves. The contribution of $`T`$ is a combinatorial factor times $`\widetilde G(\lambda_{\rm root})\prod_v\widetilde F(\lambda_v)`$. Let $`R(T)=\sum_v|\lambda_v|=|\lambda(T)|+2n`$.

**Lemma 3.1.** *Let $`𝔴,𝔴_0,𝔴_1`$ be functions of $`\lambda`$, $`𝔴,𝔴_0\ge1`$, $`𝔴_1\ge1`$ on the support of $`F`$, and $`C_1\ge1`$ such that $`𝔴(\lambda(T))\le C_1R(T)^{C_1}𝔴_0(\lambda_{\rm root})\prod_{v}𝔴_1(\lambda_v)`$ (the product over the vertices of $`F`$) for every tree that occurs in $`\mathrm{ad}_F^nG`$. Let $`0<\delta\le1`$, $`\rho>0`$. Then with* $`C_2=C_2(C_1)`$

```math
\tfrac1{n!}|\mathrm{ad}_F^nG|_{𝔴,e^{-3\delta}\rho}\le C_2\delta^{-C_1}\bigl(C_2\delta^{-2}|F|_{𝔴_1,\rho}\bigr)^n|G|_{𝔴_0,\rho}\qquad(n\ge1).
```

*For $`n=1`$ we have moreover $`𝔴(\lambda)|\{G,F\}^\sim(\lambda)|\le C_1(r+2)^{C_1}\sum_{r_1+r_2=r+2}r_1r_2\,g(r_1)f(r_2)`$ for $`|\lambda|=r`$, where $`g(r)=\sup_{|\lambda|=r}𝔴_0|\widetilde G|`$ and $`f(r)=\sup_{|\lambda|=r}𝔴_1|\widetilde F|`$.*

*Majorants.* For two sequences $`g,f\ge0`$ let $`a_0=g`$, $`a_{n+1}(r)=\sum_{r_1+r_2=r+2}r_1r_2\,a_n(r_1)f(r_2)`$, and $`|g|_\rho=\sum_r\rho^{r-2}g(r)`$. Then for $`C_1\ge1`$, $`n\ge1`$

```math
\frac1{n!}\sum_r(e^{-3\delta}\rho)^{r-2}(r+2n)^{C_1}a_n(r)\le C_2\delta^{-C_1}\bigl(C_2\delta^{-2}|f|_\rho\bigr)^n|g|_\rho . \qquad(3.2)
```

*If $`g(r)\ge\sup_{|\lambda|=r}|\widetilde G(\lambda)|`$ and $`f(r)\ge\sup_{|\lambda|=r}|\widetilde F(\lambda)|`$, then the sum over all trees $`T`$ in $`(\mathrm{ad}_F^nG)^\sim(\lambda)`$ of the absolute values of their contributions, where each $`\widetilde G(\lambda_{\rm root})`$, $`\widetilde F(\lambda_v)`$ is replaced by $`g(|\lambda_{\rm root}|)`$, $`f(|\lambda_v|)`$, is at most $`a_n(|\lambda|)`$. In particular, with $`g(r)=\sup_{|\lambda|=r}𝔴_0|\widetilde G|`$ and $`f(r)=\sup_{|\lambda|=r}𝔴_1|\widetilde F|`$, the sum over all trees $`T`$ with $`\lambda(T)=\lambda`$ of the absolute values of the contributions, each multiplied by $`𝔴_0(\lambda_{\rm root})\prod_v𝔴_1(\lambda_v)`$, is at most $`a_n(|\lambda|)`$. So the estimates hold also for the sum of the absolute values of the contributions of any set of trees, if the hypothesis on the weights is satisfied for the trees of this set.*

*Proof.* The last statement follows from (3.1) by induction. Let $`\rho_1=e^{-\delta}\rho`$ and $`f'=\sum_rr\rho_1^{r-2}f(r)\le\frac3\delta|f|_\rho`$ (because $`re^{-\delta(r-2)}\le\frac1{e\delta}+2\le\frac3\delta`$). In the same way, with the loss $`\delta/n`$ for each bracket, $`\sum_r(e^{-\delta}\rho_1)^{r-2}a_n(r)\le(\frac{3n}\delta f')^n|g|_\rho`$. Finally $`(r+2n)^{C_1}\le(3n)^{C_1}r^{C_1}`$, $`\sup_rr^{C_1}e^{-\delta(r-2)}\le C(C_1)\delta^{-C_1}`$, and $`n^n\le e^nn!`$. This proves (3.2). For Lemma 3.1 let $`g(r)=\sup_{|\lambda|=r}𝔴_0|\widetilde G|`$, $`f(r)=\sup_{|\lambda|=r}𝔴_1|\widetilde F|`$; then $`𝔴(\lambda)|(\mathrm{ad}^n_FG)^\sim(\lambda)|\le C_1(|\lambda|+2n)^{C_1}a_n(|\lambda|)`$, which is the last assertion for $`n=1`$. ∎

*Leaves which belong to a letter.* Let $`T`$ be a tree, $`R=R(T)`$. To every letter $`𝔠`$ of a vertex $`v`$ we assign a leaf $`\ell(𝔠)`$ in the following way. If $`𝔠`$ is a leaf, $`\ell(𝔠)=𝔠`$. If $`𝔠`$ belongs to an edge, let $`T_{𝔠}`$ (the *branch* of $`𝔠`$) be the component not containing $`v`$ of the tree without this edge. Adding (2.5) over all vertices of $`T_{𝔠}`$ we see that the leaves in $`T_{𝔠}`$ have the same total charge $`\sum\pm1`$ and the same total momentum $`\sum\pm n`$ as the letter $`𝔠`$. So $`T_{𝔠}`$ contains leaves, and at least one of them satisfies

```math
\langle\ell(𝔠)\rangle\ge\frac{\langle𝔠\rangle}{\#\{\text{leaves of }T_{𝔠}\}}\ge\frac{\langle𝔠\rangle}{|\lambda(T)|}\ge\frac{\langle𝔠\rangle}R . \qquad(3.3)
```

Branches of different letters of the same vertex are disjoint. *So for each vertex $`v`$ the map $`𝔠\mapsto\ell(𝔠)`$ can be chosen injective on the letters of $`\lambda_v`$, with (3.3).* If $`𝔠`$ is a leaf we put $`T_{𝔠}=\{𝔠\}`$.

### 3.2 Divisors

For $`k\ne0`$ let $`w_1(k)=\max\{\langle n\rangle:k_n\ne0\}`$, and let $`w_4(\lambda)`$ be the fourth largest of the numbers $`\langle𝔫\rangle`$, $`𝔫\in\lambda`$, counted with multiplicity.

**Lemma 3.2.** *Let $`\lambda`$ satisfy (2.5), $`r=|\lambda|`$, $`k=k(\lambda)\neq0`$, $`w_1=w_1(k)`$.*

*(a) If $`r=4`$, then $`\lambda`$ contains no pair of conjugate letters, $`|D(\lambda)|\ge2`$, and either $`|D(\lambda)|\ge w_1/8`$, or all four letters satisfy $`\langle𝔫\rangle\ge w_1/2`$.*

*(b) If $`w_4(\lambda)\le w_1^{1/2}/(8r)`$, then $`|D(\lambda)|\ge w_1/2`$.*

*Proof.* (a) $`\lambda=\{(a,+),(b,+),(c,-),(d,-)\}`$, $`a+b=c+d`$. If $`\{a,b\}\cap\{c,d\}\ne\emptyset`$, then $`\{a,b\}=\{c,d\}`$ and $`k=0`$. We have $`|a^2+b^2-c^2-d^2|=2|a-c||a-d|`$, a non-zero even number. By symmetry let $`|a|=w_1`$. If $`|D|<w_1/8`$, then $`|a-c|,|a-d|\le w_1/16`$, hence $`|b-a|=|c-a+d-a|\le w_1/8`$, and all four modes have absolute value $`\ge\frac12w_1`$.

(b) Cancel pairs of conjugate letters in $`\lambda`$ until none is left. The remaining multiset $`\varkappa\ne\emptyset`$ has the same index $`k`$, satisfies (2.5), and by (2.5) $`|\varkappa|\ge4`$. Let $`\varsigma_1n_1,\varsigma_2n_2,\dots`$ be its letters, $`|n_1|\ge|n_2|\ge\dots`$, $`\varsigma_1=+`$. As $`w_1\ge(8r)^2>1`$, $`|n_1|=w_1`$. Let $`h=w_1^{1/2}/(8r)`$, so $`|n_i|\le h`$ for $`i\ge4`$, $`s=\sum_{i\ge4}\varsigma_in_i`$, $`|s|\le w_1^{1/2}/8`$, and $`\sum_{i\ge4}n_i^2\le rh^2\le w_1/64`$. We have $`n_1+\varsigma_2n_2+\varsigma_3n_3=-s`$ and estimate $`D'=n_1^2+\varsigma_2n_2^2+\varsigma_3n_3^2`$. If $`\varsigma_2=\varsigma_3=+`$, $`D'\ge w_1^2`$. If $`\varsigma_2=-`$, $`\varsigma_3=+`$, then $`n_2=n_1+n_3+s`$ and $`D'=-2(n_1+s)(n_3+s)+s^2`$; here $`n_3+s\ne0`$, since otherwise $`n_2=n_1`$ and $`\varkappa`$ contains a conjugate pair; so $`|D'|\ge2(w_1-|s|)-s^2\ge w_1`$. The case $`\varsigma_2=+`$, $`\varsigma_3=-`$ is the same. If $`\varsigma_2=\varsigma_3=-`$, then $`n_1=n_2+n_3-s`$ and $`D'=2(n_2-s)(n_3-s)-s^2`$; both factors are non-zero, since otherwise $`n_1=n_3`$ or $`n_1=n_2`$, and $`|n_2|\ge\frac12(w_1-|s|)`$; so $`|D'|\ge2(\frac12w_1-\frac32|s|)-s^2\ge\frac34w_1`$. In all cases $`|D|\ge|D'|-\frac1{64}w_1\ge\frac12w_1`$. ∎

In particular, *if $`k(\lambda)\neq0`$ and $`D(\lambda)=0`$, then $`|k(\lambda)|\ge6`$ and $`w_4(\lambda)>w_1(k)^{1/2}/(8|\lambda|)`$.* ($`|k|`$ is even, $`|k|=2`$ is impossible by (2.5), and $`|k|=4`$ by (a) applied to the reduced monomial $`\varkappa`$.)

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

*Proof.* Let $`\lambda=\lambda(T)`$, $`k(\lambda)\ne0`$. The letters of an edge cancel in $`\sum_vk(\lambda_v)`$, so $`k(\lambda)=\sum_vk(\lambda_v)`$, and there is a vertex $`v`$ with $`w_1(k(\lambda_v))\ge w_1(k(\lambda))`$. The four largest letters of $`\lambda_v`$ are mapped to four different leaves; by (3.3) $`w_4(\lambda)\ge w_4(\lambda_v)/R`$. Hence $`w_1(k(\lambda))^{1/2}/(8|\lambda|w_4(\lambda))\le R|\lambda_v|\,w_1(k(\lambda_v))^{1/2}/(8|\lambda_v|w_4(\lambda_v))\le R^2W(\lambda_v)`$. ∎

**Lemma 3.4.** *Let $`T`$ be a tree such that every vertex except possibly the root is good or bad. Let $`\lambda=\lambda(T)`$, $`R=R(T)`$, $`i=i_1(\lambda)`$, $`j=i_2(\lambda)`$ (if they exist).*

*(a) $`V_1(\lambda)\le2R^2V_1(\lambda_v)`$ for some vertex $`v`$, or there is a good vertex $`v`$, not the root, with $`w_1(k(\lambda_v))\ge\langle i\rangle`$.*

*(b) $`V_2(\lambda)\le8R^4V_2(\lambda_v)`$ for some vertex $`v`$; or there is a good vertex $`v`$, not the root, with $`w_1(k(\lambda_v))\ge\frac12\langle i\rangle`$; or $`j`$ exists, $`\langle i\rangle\le2\langle j\rangle V_1(\lambda_v)`$ for some vertex $`v`$, and there is a good vertex $`v'`$, not the root, with $`w_1(k(\lambda_{v'}))\ge\frac12\langle j\rangle`$.*

*Proof.* *Preparation.* Assume that the root is the only vertex $`v`$ for which $`k_i(\lambda_v)\ne0`$ is possible. Consider the graph whose vertices are the vertices of $`T`$ with a letter of mode $`i`$, and whose edges are the edges of $`T`$ which join letters of mode $`i`$. For a component $`𝒦`$ of this graph $`\sum_{v\in𝒦}k_i(\lambda_v)`$ is equal to the contribution of the leaves of mode $`i`$ in $`𝒦`$, since the edges cancel. The leaves of mode $`i`$ are one $`(i,+)`$ and one $`(i,-)`$. If they belonged to different components, both components would contain a vertex with $`k_i(\lambda_v)\ne0`$, which is impossible. So they belong to the same component $`𝒦`$, and $`k_i(\lambda_v)=0`$ for all $`v`$ (also for the root). Hence every vertex of the graph has an even number $`\ge2`$ of letters of mode $`i`$. A component with $`t`$ vertices has $`t-1`$ edges, thus $`2(t-1)`$ letters of mode $`i`$ which belong to edges; so there is no component besides $`𝒦`$, and every vertex of $`𝒦`$ has exactly two letters of mode $`i`$, one of each sign. So $`i`$ *is a simple pair of $`\lambda_v`$ for all* $`v\in𝒦\ne\emptyset`$, and $`𝒦`$ is a path; for $`v\in𝒦`$ we can choose the injective map $`\ell`$ such that the two letters of mode $`i`$ are mapped to the two leaves of mode $`i`$. We call this situation (E).

(a) We may assume $`\langle i\rangle>2R^2v_1`$, $`v_1=v_1(\lambda)`$. All leaves except the two of mode $`i`$ satisfy $`\langle\cdot\rangle\le v_1`$. Suppose that $`k_i(\lambda_v)\ne0`$ for a vertex $`v`$ which is not the root. If $`v`$ is good, we are done. If it is bad, its four letters are $`\ge\frac12\langle i\rangle`$, and by (3.3) there are four leaves $`\ge\langle i\rangle/(2R)>v_1`$, a contradiction. If there is no such $`v`$, we are in the situation (E). Let $`v\in𝒦`$. The letters of $`\lambda_v`$ other than the pair $`i`$ are mapped to leaves $`\le v_1`$, so they are $`\le Rv_1<\langle i\rangle`$. Thus $`i=i_1(\lambda_v)`$, $`v_1(\lambda_v)\le Rv_1`$ and $`V_1(\lambda_v)\ge V_1(\lambda)/R`$.

(b) Let $`v_2=v_2(\lambda)`$; we may assume $`\langle i\rangle>8R^4v_2`$. If $`j`$ does not exist or $`\langle j\rangle\le4R^2v_2`$, then $`V_2(\lambda)\le4R^2V_1(\lambda)`$, and the assertion follows from (a) and $`V_1\le V_2`$. So let $`\langle j\rangle>4R^2v_2`$. All leaves except the four *large leaves* $`(i,\pm),(j,\pm)`$ are $`\le v_2`$. A letter $`𝔠`$ of a vertex is called *large* if $`\langle𝔠\rangle>Rv_2`$; by (3.3) the large letters of a vertex are mapped injectively to large leaves.

*Claim.* Let $`𝔠`$ be a letter of a vertex $`v`$ with $`\langle𝔠\rangle>2Rv_2`$, which belongs to an edge and whose branch contains exactly one large leaf $`\ell`$, and let $`\ell\ne𝔠`$ (as letters). Then $`T_{𝔠}`$ contains a vertex $`v'`$ with $`w_1(k(\lambda_{v'}))\ge\langle𝔠\rangle`$; if $`v'`$ is not the root, it is good.

*Proof of the claim.* Let $`v_0=v,v_1,\dots,v_t`$ be the path from $`v`$ to the vertex which carries $`\ell`$, let $`𝔠_s`$ be the letter of $`v_s`$ which belongs to the edge from $`v_s`$ to $`v_{s+1}`$, $`𝔠_0=𝔠`$, and $`𝔠_t=\ell`$. For $`s\ge1`$ the letter of $`v_s`$ on the edge to $`v_{s-1}`$ is $`\bar{𝔠}_{s-1}`$, and all letters of $`v_s`$ except $`\bar{𝔠}_{s-1}`$ and $`𝔠_s`$ are not large, because they are mapped to leaves in $`T_{𝔠}`$ different from $`\ell`$. Let $`s\ge1`$ be the first index with $`𝔠_s\ne𝔠`$. The letters of $`v_s`$ with the mode of $`𝔠`$ are $`\bar{𝔠}`$ and possibly $`𝔠_s=\bar{𝔠}`$, but not $`𝔠`$. So this mode belongs to the support of $`k(\lambda_{v_s})`$, and $`v'=v_s`$ has the first property. It has at most two large letters. If it were bad, it would have four letters $`\ge\frac12w_1(k(\lambda_{v'}))\ge\frac12\langle𝔠\rangle>Rv_2`$, a contradiction. This proves the claim.

*Case 1: $`k_i(\lambda_v)\ne0`$ for a vertex $`v`$ which is not the root.* If $`v`$ is good, we are done. If $`v`$ is bad, its four letters are $`\ge\frac12\langle i\rangle>2Rv_2`$, so they are mapped bijectively to the four large leaves, and each of them is a leaf or has a branch with exactly one large leaf. At least three of the four letters are leaves or have branches which do not contain the root. If one of these three is different from its large leaf, the claim gives a good vertex $`v'`$ with $`w_1(k(\lambda_{v'}))\ge\frac12\langle i\rangle`$, not the root. Otherwise three of the letters of $`\lambda_v`$ are three different elements of $`\{(i,\pm),(j,\pm)\}`$, and two of them are conjugate. This is impossible by Lemma 3.2(a).

*Case 2: otherwise.* Then we are in the situation (E). Let $`v\in𝒦`$, and let $`O`$ be the set of the large letters of $`\lambda_v`$ other than the pair $`i`$. They are mapped injectively to the leaves $`(j,\pm)`$, so $`\#O\le2`$. If $`O=\emptyset`$, then $`i=i_1(\lambda_v)`$ and $`V_1(\lambda_v)\ge\langle i\rangle/(Rv_2)=V_2(\lambda)/R`$. If $`O`$ has one element, it is $`\le R\cdot Rv_2`$ by (2.5) for $`\lambda_v`$, where the pair $`i`$ cancels; so $`V_1(\lambda_v)\ge V_2(\lambda)/R^2`$. Let $`O=\{𝔠,𝔠'\}`$. If $`𝔠'=\bar{𝔠}`$, then the mode of $`𝔠`$ is a simple pair of $`\lambda_v`$, all letters of $`\lambda_v`$ except this pair and the pair $`i`$ are $`\le Rv_2`$, and $`V_2(\lambda_v)\ge\langle i\rangle/(Rv_2)`$. Let $`𝔠'\ne\bar{𝔠}`$. Each of the letters $`𝔠,𝔠'`$ is a leaf $`(j,\pm)`$ or has a branch with exactly one large leaf $`(j,\pm)`$, and the signs are different. By conservation of momentum in the branch $`|\langle𝔠\rangle-\langle j\rangle|\le Rv_2\le\frac14\langle j\rangle`$, and the same is true for $`𝔠'`$. So the letters of $`\lambda_v`$ other than the pair $`i`$ are $`\le2\langle j\rangle`$, and therefore $`\langle i\rangle\le2\langle j\rangle V_1(\lambda_v)`$ (if $`2\langle j\rangle<\langle i\rangle`$, then $`i=i_1(\lambda_v)`$ and $`v_1(\lambda_v)\le2\langle j\rangle`$). It remains to find $`v'`$. If $`v`$ is not the root, let $`v'=v`$: the mode of $`𝔠`$ belongs to the support of $`k(\lambda_v)`$, $`\langle𝔠\rangle\ge\frac12\langle j\rangle`$, and $`v`$ is good, since a bad vertex contains no pair of conjugate letters by Lemma 3.2(a). If $`v`$ is the root, then, as $`𝔠'\neq\bar{𝔠}`$, one of the letters $`𝔠,𝔠'`$ is different from its large leaf; it is $`\ge\frac12\langle j\rangle>2Rv_2`$, and the claim gives a good vertex $`v'`$, which is not the root, with $`w_1(k(\lambda_{v'}))\ge\frac12\langle j\rangle`$. ∎

### 3.4 Pairs of high letters

Let $`\lambda'`$ be a multiset of $`r-2\ge2`$ letters, $`r`$ even, and let

```math
v(\lambda')=\max_{𝔫\in\lambda'}\langle𝔫\rangle,\quad 𝗊(\lambda')=r\,v(\lambda'),\quad c'=\sum_nk_n(\lambda'),\quad p'=\sum_nnk_n(\lambda'),\quad D'=D(\lambda').
```

For $`h\inℤ\setminus\{0\}`$ we ask for pairs of letters, one of which has the mode $`h`$, such that $`\lambda'`$ together with this pair satisfies (2.5). They exist only if $`c'\in\{0,2,-2\}`$, and they are

```math
\mathrm{pair}_h(\lambda')=\begin{cases}\{(h,+),(h-p',-)\},&c'=0,\\ \{(h,+),(p'-h,+)\},&c'=2,\\ \{(h,-),(-p'-h,-)\},&c'=-2.\end{cases} \qquad(3.4)
```

(For $`c'=0`$ the monomials in which $`h`$ is the mode of the letter with the sign $`-`$ are obtained from $`h+p'`$ instead of $`h`$.) The divisor $`D`$ of $`\lambda'\cup\mathrm{pair}_h(\lambda')`$ is

```math
-2p'h+p'^2+D',\qquad-2h^2+2p'h-p'^2+D',\qquad2h^2+2p'h+p'^2+D' \qquad(3.5)
```

in the three cases. $`\lambda'`$ is called *diagonal* if $`c'=0`$ and $`p'=0`$, that is if $`\mathrm{pair}_h(\lambda')=\{(h,+),(h,-)\}`$, and *non-diagonal* if $`c'=0,p'\ne0`$ or $`c'=\pm2`$. We have $`|p'|\le(r-2)v\le𝗊`$ and $`|D'|\le(r-2)v^2`$.

**Lemma 3.5.** *Let $`\lambda'`$ be non-diagonal and $`𝗊=𝗊(\lambda')`$. There is a holomorphic function $`e(\zeta)`$ in the disc $`|\zeta|\le1/(2𝗊^2)`$, $`|e|\le1`$, such that $`D(\lambda'\cup\mathrm{pair}_h(\lambda'))^{-1}=\zeta e(\zeta)`$ with $`\zeta=1/h`$ for $`|h|\ge2𝗊^2`$.*

*Proof.* If $`c'=0`$, then $`D=-2p'\zeta^{-1}(1-\zeta(p'^2+D')/(2p'))`$, $`|(p'^2+D')/(2p')|\le\frac12(r-2)v+\frac12(r-2)v^2\le(r-2)v^2\le\frac18𝗊^2`$ because of $`8(r-2)\le r^2`$; hence $`|D^{-1}|\le\frac{16}{15}\cdot\frac12|\zeta|`$. If $`c'=2`$, then $`D=-2\zeta^{-2}(1-p'\zeta+\frac12(p'^2-D')\zeta^2)`$, and $`|p'\zeta|+\frac12|p'^2-D'||\zeta|^2\le\frac1{2𝗊}+\frac1{4𝗊^2}\le\frac14`$, since $`𝗊\ge4`$; hence $`|D^{-1}|\le|\zeta|^2\le|\zeta|`$. The case $`c'=-2`$ is the same. ∎

### 3.5 The class $`𝒢`$

For a Hamiltonian $`F`$ and a multiset $`\lambda'`$ as in Section 3.4 with $`c'\in\{0,\pm2\}`$ we consider the function

```math
F_{\lambda'}(h)=\widetilde F\bigl(\lambda'\cup\mathrm{pair}_h(\lambda')\bigr),\qquad h\inℤ\setminus\{0\}.
```

Let $`b_r(F)`$ be the infimum of the numbers $`B\ge\sup_{|\lambda|=r}|\widetilde F(\lambda)|`$ with the following property: *for every $`\lambda'`$ with $`r-2`$ letters and $`c'\in\{0,\pm2\}`$ there are numbers $`c_0,\dots,c_5`$ such that with* $`𝗊=𝗊(\lambda')`$

```math
|c_k|\le B𝗊^{2k}\ (0\le k\le5),\qquad\Bigl|F_{\lambda'}(h)-\sum_{k=0}^5c_kh^{-k}\Bigr|\le B\Bigl(\frac{𝗊^2}{|h|}\Bigr)^6\quad\text{for all }h\inℤ\setminus\{0\}. \qquad(3.6)
```

(The numbers $`c_k=c_k(F,\lambda')`$ are holomorphic functions of $`m`$, as uniform limits for $`|h|\to\infty`$: $`c_0=\lim F_{\lambda'}(h)`$, $`c_1=\lim h(F_{\lambda'}(h)-c_0)`$, and so on.) *The point is that the $`c_k`$ are the same for $`h>0`$ and for $`h<0`$.* They are uniquely determined by $`F_{\lambda'}`$, so the infimum is attained and $`c_k(F,\lambda')`$ depends linearly on $`F`$. Let

```math
\|F\|_{𝒢,\rho}=\sum_r\rho^{r-2}b_r(F)\ \ (\ge|F|_\rho).
```

Two remarks. (i) If $`|F_{\lambda'}|\le B`$ and $`|c_k|\le B𝗊^{2k}`$, then the second inequality in (3.6) holds for $`|h|\le K𝗊^2`$, $`K\ge1`$, with $`7K^6B`$ in place of $`B`$. So only large $`|h|`$ have to be considered. (ii) We say that $`F`$ *has the order* $`\mu`$, $`0\le\mu\le6`$, if $`c_k(F,\lambda')=0`$ for all $`k<\mu`$ and all *non-diagonal* $`\lambda'`$. So every $`F`$ with $`\|F\|_{𝒢,\rho}<\infty`$ has the order $`0`$, and $`F`$ has the order $`6`$ if and only if $`|F_{\lambda'}(h)|\le b_r(F)(𝗊^2/|h|)^6`$ for all non-diagonal $`\lambda'`$.

**Lemma 3.6.** *Let $`0<\delta\le1`$, $`\rho>0`$, $`n\ge1`$. With an absolute constant* $`C`$

```math
\tfrac1{n!}\|\mathrm{ad}_F^nG\|_{𝒢,e^{-3\delta}\rho}\le C\delta^{-C}\bigl(C\delta^{-2}\|F\|_{𝒢,\rho}\bigr)^n\|G\|_{𝒢,\rho}.
```

*If $`F`$ and $`G`$ have the order $`\mu`$, then $`\mathrm{ad}_F^nG`$ has the order $`\mu`$.*

*Proof.* Let $`\lambda'`$ with $`r-2`$ letters be given, $`c'\in\{0,\pm2\}`$, $`v=v(\lambda')`$, $`𝗊=rv`$, and $`\lambda=\lambda'\cup\mathrm{pair}_h(\lambda')`$. By (3.1) $`(\mathrm{ad}^n_FG)^\sim(\lambda)`$ is a sum over trees whose leaves are the $`r`$ letters of $`\lambda`$. We distinguish the leaves by numbers, and call a tree without the values of its letters, but with the assignment of the numbers $`1,\dots,r`$ to its leaves, a *scheme*. If the letters of $`\lambda`$ are given, then the letters on the edges are determined by the scheme (charge and momentum of the letter $`𝔠`$ are the sums over the leaves of its branch; if the charge is not $`\pm1`$, the scheme does not contribute). Therefore

```math
(\mathrm{ad}_F^nG)^\sim(\lambda)=\sum_{𝕋}\gamma(𝕋)\,\widetilde G(\lambda_{\rm root})\prod_w\widetilde F(\lambda_w), \qquad(3.7)
```

a finite sum over the schemes, where $`\gamma(𝕋)`$ and the charges of all letters do not depend on $`h`$. We fix a scheme; $`R=r+2n`$. The two leaves which belong to $`\mathrm{pair}_h(\lambda')`$ are joined by a path in the tree; its vertices are called *path vertices*, and the edges between them and these two leaves *path letters*. Every other letter $`𝔠`$ (seen from its vertex in the direction away from the path, and also its conjugate) has a branch whose leaves belong to $`\lambda'`$; so *it does not depend on* $`h`$, and $`\langle𝔠\rangle\le(r-2)v`$. In particular $`\lambda_w`$ does not depend on $`h`$ if $`w`$ is not a path vertex. A path vertex $`w`$ has exactly two path letters; the mode of each of them is $`\pm h+s`$ with a sign and a number $`s`$ which do not depend on $`h`$, $`|s|\le(r-2)v\le𝗊`$ (add the momenta over the component which contains the leaf with the mode $`h`$). So

```math
\lambda_w=\lambda'_w\cup\mathrm{pair}_{h_w}(\lambda'_w),\qquad h_w=\pm h+s_w,\ |s_w|\le𝗊,
```

$`\lambda_w'`$ does not depend on $`h`$, and $`𝗊_w:=𝗊(\lambda_w')\le|\lambda_w|(r-2)v\le R𝗊`$. Let $`B_w=b_{|\lambda_w|}(F)`$, or $`b_{|\lambda_w|}(G)`$ for the root, and $`\Pi=\prod_wB_w`$ over all vertices.

Let $`\zeta_*=1/(8R^2𝗊^2)`$. For $`|\zeta|\le\zeta_*`$ the function $`\zeta\mapsto\zeta/(\pm1+s_w\zeta)`$ is holomorphic and at most $`2|\zeta|`$ in absolute value, and it is $`1/h_w`$ for $`\zeta=1/h`$. So $`g_w(\zeta)=\sum_{k\le5}c_k(\lambda'_w)\bigl(\zeta/(\pm1+s_w\zeta)\bigr)^k`$ is holomorphic there and bounded by $`B_w\sum_k(2𝗊_w^2\zeta_*)^k\le\frac43B_w`$; and for $`|h|\ge\zeta_*^{-1}`$ we have $`\widetilde F(\lambda_w)=g_w(1/h)+\rho_w`$, $`|\rho_w|\le B_w(2R^2𝗊^2/|h|)^6`$, and the same for $`G`$. The product of the numbers $`\widetilde F(\lambda_w)`$ over the vertices which are not on the path is independent of $`h`$. Hence for $`|h|\ge2\zeta_*^{-1}`$ the product in (3.7) is equal to $`g(1/h)+\rho'`$ with a function $`g`$ which is holomorphic for $`|\zeta|\le\zeta_*`$, $`|g|\le(\frac43)^{n+1}\Pi`$, and $`|\rho'|\le(n+1)(\frac43)^{n+1}\Pi\,(2R^2𝗊^2/|h|)^6`$. The Taylor coefficients of $`g`$ are at most $`(\frac43)^{n+1}\Pi\,(8R^2𝗊^2)^k`$, and the remainder after the term with $`k=5`$ is at most $`2(\frac43)^{n+1}\Pi\,(8R^2𝗊^2/|h|)^6`$. By remark (i), for $`|h|\le16R^2𝗊^2`$, the scheme contributes a function of $`h`$ which satisfies (3.6) with $`B=C^{n+1}R^{C}\Pi`$. So by the last statement of Lemma 3.1 (the part *Majorants*)

```math
b_r(\mathrm{ad}_F^nG)\le C^{n+1}(r+2n)^{C}a_n(r)\qquad\text{with }g(r)=b_r(G),\ f(r)=b_r(F),
```

and (3.2) gives the first assertion.

Let $`\lambda'`$ be non-diagonal. If $`\lambda'_w`$ were diagonal for all path vertices $`w`$, then the two path letters of each path vertex would be conjugate to each other, hence also the two leaves in $`\mathrm{pair}_h(\lambda')`$ would be conjugate, and $`\lambda'`$ would be diagonal. So there is a path vertex $`w`$ with a non-diagonal $`\lambda'_w`$ (this property does not depend on $`h`$). If $`F`$ and $`G`$ have the order $`\mu`$, then $`g_w`$, and therefore $`g`$, has a zero of order $`\ge\mu`$ at $`\zeta=0`$. ∎

The last argument shows more:

```math
\begin{gathered}\text{if }g_w\text{ has a zero of order }\mu'\text{ at }\zeta=0\text{ for one path vertex }w\text{,}\\ \text{then the scheme contributes to }c_k\text{ only for }k\ge\mu'.\end{gathered} \qquad(3.8)
```

*Truncations and divisions.* Let $`\Gamma=2^{10}`$, and let $`𝒫`$ be the set of all $`\lambda=\lambda'\cup\mathrm{pair}_h(\lambda')`$ with a non-diagonal $`\lambda'`$ for which both modes of the pair are at least $`\Gamma𝗊(\lambda')^2`$ in absolute value. As $`\Gamma𝗊(\lambda')^2>v(\lambda')`$, the pair consists of the two largest letters of $`\lambda`$; so $`\lambda'`$ is determined by $`\lambda\in𝒫`$, and we can write $`𝗊(\lambda)=𝗊(\lambda')`$. The modes of the pair do not occur in $`\lambda'`$, and the pair is not a pair of conjugate letters. So $`k(\lambda)\ne0`$, $`w_1(k(\lambda))\ge\Gamma𝗊(\lambda)^2`$, and $`w_4(\lambda)\le v(\lambda')\le w_1(k(\lambda))^{1/2}/(32|\lambda|)`$. Hence $`𝒫\subsetℛ`$, and by Lemma 3.2(b)

```math
|D(\lambda)|\ge\tfrac12w_1(k(\lambda))\ge\tfrac12\Gamma𝗊(\lambda)^2\qquad(\lambda\in𝒫). \qquad(3.9)
```

**Lemma 3.7.** *Let $`\|F\|_{𝒢,\rho}<\infty`$, and let $`F`$ have the order $`\mu`$.*

*(a) Let $`Q\subset[4,\infty)`$. The partial sum $`F_{𝒮}`$ of $`F`$ over $`𝒮=\{\lambda\in𝒫:𝗊(\lambda)\in Q\}`$ has the order $`\mu`$, $`\|F_{𝒮}\|_{𝒢,\rho}\le C\|F\|_{𝒢,\rho}`$, and $`c_k(F_{𝒮},\lambda')`$ is $`c_k(F,\lambda')`$, if $`\lambda'`$ is non-diagonal and $`𝗊(\lambda')\in Q`$, and $`0`$ otherwise.*

*(b) If $`Q\subset[Q_0,\infty)`$, then $`F'=\sum_{\lambda\in𝒮}\frac{1}{\mathrm iD(\lambda)}F_\lambda X^\lambda`$ satisfies $`\|F'\|_{𝒢,\rho}\le CQ_0^{-2}\|F\|_{𝒢,\rho}`$, $`c_k(F',\lambda')=0`$ for $`k\le\mu`$ and for all $`\lambda'`$ (also for the diagonal ones), $`k\le5`$.*

*(c) Let $`𝒮=\{\lambda\inℛ:N'\le w_1(k(\lambda))<N''\}`$, $`1\le N'<N''\le\infty`$, and let $`F`$ have the order $`6`$. Then $`F_{𝒮}`$ and $`F'=\sum_{\lambda\in𝒮}\frac1{\mathrm iD(\lambda)}F_\lambda X^\lambda`$ have the order $`6`$, $`\|F_{𝒮}\|_{𝒢,\rho}\le C\|F\|_{𝒢,\rho}`$ and $`\|F'\|_{𝒢,\rho}\le CN'^{-1}\|F\|_{𝒢,\rho}`$.*

*Proof.* Let $`\lambda'`$ have $`r-2`$ letters, $`𝗊=𝗊(\lambda')`$, $`B=b_r(F)`$, $`\lambda=\lambda'\cup\mathrm{pair}_h(\lambda')`$.

(a), (b) Let $`|h|\ge4\Gamma𝗊^2`$. Both modes of the pair are $`\ge|h|-𝗊\ge2\Gamma𝗊^2`$ in absolute value. So the pair consists of the two largest letters of $`\lambda`$, and $`\lambda\in𝒮`$ if and only if $`\lambda'`$ is non-diagonal and $`𝗊\in Q`$. If this is not the case, the function in question vanishes for these $`h`$, and the assertions follow from remark (i), because $`|(F_{𝒮})_{\lambda'}|\le B`$, and $`|F'_{\lambda'}|\le B/(\frac12\Gamma Q_0^2)`$ by (3.9). Let $`\lambda'`$ be non-diagonal and $`𝗊\in Q`$. Then $`(F_{𝒮})_{\lambda'}(h)=F_{\lambda'}(h)`$ for $`|h|\ge4\Gamma𝗊^2`$, which gives (a). By Lemma 3.5 $`F'_{\lambda'}(h)=-\mathrm i\zeta e(\zeta)\bigl(\sum_{\mu\le k\le5}c_k\zeta^k+\rho(h)\bigr)`$ with $`\zeta=1/h`$, $`|\rho(h)|\le B(𝗊^2|\zeta|)^6`$. In the disc $`|\zeta|\le1/(2𝗊^2)`$ the function $`\zeta e(\zeta)\sum c_k\zeta^k`$ is holomorphic, bounded by $`B𝗊^{-2}`$, and it has a zero of order $`\ge\mu+1`$ at $`0`$. So its Taylor coefficients are at most $`B𝗊^{-2}(2𝗊^2)^k`$, and its Taylor remainder is at most $`2B𝗊^{-2}(2𝗊^2|\zeta|)^6`$ for $`|\zeta|\le1/(4𝗊^2)`$; and $`|\zeta e(\zeta)\rho(h)|\le B𝗊^{-2}(𝗊^2|\zeta|)^6`$. As $`𝗊\ge Q_0`$, and since $`|F'_{\lambda'}(h)|\le2B/(\Gamma Q_0^2)`$ for all $`h`$, (b) follows from remark (i).

(c) By Lemma 3.2(b) $`|D|\ge\frac12N'`$ on $`𝒮`$. If $`\lambda'`$ is non-diagonal, then $`|F_{\lambda'}(h)|\le B(𝗊^2/|h|)^6`$, and the same is true for $`F_{𝒮}`$, and for $`F'`$ with the factor $`2/N'`$. If $`\lambda'`$ is diagonal, then $`k(\lambda)=k(\lambda')`$, so that $`D(\lambda)`$ and $`w_1(k(\lambda))`$ do not depend on $`h`$, and for $`|h|\ge v(\lambda')`$ the number $`w_4(\lambda)`$ is the second largest of the numbers $`\langle𝔫\rangle`$, $`𝔫\in\lambda'`$, which does not depend on $`h`$ either. So for $`|h|\ge v(\lambda')`$ the functions $`(F_{𝒮})_{\lambda'}`$ and $`F'_{\lambda'}`$ are multiples of $`F_{\lambda'}`$ with factors which do not depend on $`h`$ and are bounded by $`1`$ and $`2/N'`$. The assertions follow from remark (i). ∎

---

Next part: [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-2.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-2.md) (Sections 3.6 to 3.8).
