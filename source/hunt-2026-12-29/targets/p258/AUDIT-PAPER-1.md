*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p258-moebius-schroedinger-operators-almost-every-boundary-condition.tex`. It is about the version of the paper before the corrections (19 pages, sha256 of the .tex `3a9af4713a179bc066cad4ada90b15c273c36a4a49eb24bcfc984e784812800b`); line numbers refer to that version. F1 and F2 are carried out in the published version, and for F3 a half sentence was added in its Section 4.4. Its Sections 4.5 and 4.6 refer to the second derivations in Sections 5.1 and 5.2 of this report. The programs are in `checks/paper-audit-1/`. No human has checked the paper or this report. sha256 of the original report: `fdf79eb3a035a34c70ab49ce8c80748da2ae5c32f40229986d55953b3b3fd8fe`.*

# Audit 1 of "Möbius Schrödinger operators: pure point spectrum for almost every boundary condition"

Object: `p258-moebius-schroedinger-operators-almost-every-boundary-condition.tex`, the version before the corrections, sha256 `3a9af4713a179bc066cad4ada90b15c273c36a4a49eb24bcfc984e784812800b`, PDF with 19 pages.

Audit of 31 December 2026 by an AI agent. I read the whole paper twice, line by line, with the main weight on Sections 2 to 7. I opened the public note `NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md` and its two audits (`AUDIT-ALMOST-EVERY-BOUNDARY-CONDITION-A.md` and `-B.md`) only after I had written down my own opinion. I did not open the files of the second auditor. Line numbers are those of the .tex.

## 1. Outcome

**The paper as a whole: VALID WITH MINOR FIXES. Every numbered statement: VALID.**

I derived every step again. I found no mathematical error, no gap, and no constant that is used before it is chosen, so nothing had to be repaired. I recommend one fix. It concerns an informal sentence in the introduction (F1). A second change of wording is optional (F2). No theorem, hypothesis, estimate or constant changes.

All places that the writer of the paper had changed in comparison with the public note (Definition 2.2, Lemmas 3.1, 3.5, 3.6, 4.1, 4.4, 7.1, Proposition 4.2, Section 6, (7.4), Theorem 3) and Section 9 are correct in their present form.

## 2. Findings

**F1. Line 112, Section 1.2, informal description of Theorem 4. Minor, recommended.**
The sentence says that the criterion assumes stretches, "possibly very rare ones, on which the potential vanishes except at the $`m`$ places $`K,K^2,\dots,K^m`$". Two hypotheses of Definition 2.2 are lost: the frequency is at least $`\exp(-\Lambda^m)`$, and $`|V|\ge c_0`$ at the $`m`$ places. Without them the sentence describes a false statement:

- For the second one take $`V(n)=\mu(n)/n^2`$. It has the zeros of $`\mu`$, so the stretches are there, even with the frequency of (P). But $`V\in\ell^1`$, so the spectrum in $`(-2,2)`$ is purely absolutely continuous for every $`t`$.
- For the first one let $`V`$ consist of barriers of the levels $`m_1,m_2,\dots`$ at places $`X_1<X_2<\dots`$, with every level infinitely often, and let $`V=0`$ elsewhere. Let $`E=2\cos k\in(-2,2)`$. By (4.4) every place with $`V\ne0`$ changes $`|\zeta|`$ at most by the factor $`M=1+C_0/\sin k`$. So every solution satisfies $`|\Psi(j)|\ge c(k)M^{-S_n}|\Psi(0)|`$ for $`X_n+K^{m_n}\le j<X_{n+1}`$, where $`S_n=m_1+\dots+m_n`$. If $`X_{n+1}-X_n-K^{m_n}\ge n^{S_n}`$, then $`\sum_j|\Psi(j)|^2=\infty`$. So no $`H_t`$ has an eigenvalue in $`(-2,2)`$, although $`(-2,2)`$ belongs to the spectrum.

Definition 2.2 and Theorem 4 themselves are correct. Corrected text:

> Roughly speaking, it assumes that for every $`m`$ there are stretches of length $`K^m`$ on which the potential vanishes except at the $`m`$ places $`K,K^2,\dots,K^m`$, where it is bounded away from zero, and that the frequency of these stretches is at least $`\exp(-\Lambda^m)`$, which may be very small. It gives (i) and (iii) for almost every $`t`$.

**F2. Line 135, Section 1.5. Optional.**
"In our proof the loss in (1.3) comes from Lemma 7.1." The size of the loss does. But a loss would remain even with the best possible frequency. Disjoint barriers of level $`m`$ have frequency at most $`K^{-m}`$, each of them gives a gain of at most $`m\log M+O(1)`$, and $`m`$ must tend to infinity, because for a fixed level the bound $`e^{-cm/3}`$ for the exceptional set cannot be summed over the scales. Corrected text: "In our proof the size of the loss in (1.3) comes from Lemma 7.1, which guarantees …".

**F3. Lines 370 and 389. Optional.**
$`M`$ is $`1+\max_I|E|+C_0`$ in Section 4.3 and $`1+v_*`$ from Section 4.4 on. Both are local, and no argument mixes them.

Corrected texts for F1 and F2 are given above.

## 3. Verdicts, and on what the constants depend

| Statement | Verdict | Constants |
|---|---|---|
| Theorem 1 | VALID | $`\kappa`$ depends on the eigenfunction; every $`\kappa<1/B(I)`$ works for eigenvalues in $`I`$ |
| Theorem 2 | VALID | as Theorem 1; $`B(I)`$ depends only on $`c_0,C_0,I`$ |
| Theorem 3 | VALID | the $`G_\delta`$ set depends on $`V`$ |
| Definitions 2.1, 2.2 | VALID | $`c_0,C_0`$ are the same for all $`K`$; $`\Lambda_K`$ may depend on $`K`$ and $`V`$, not on $`m,N`$ |
| Theorem 4 | VALID | $`\kappa`$ depends on $`E`$ or on the eigenfunction |
| Lemma 3.1 | VALID | $`\pi`$, universal |
| Corollary 3.2 | VALID | $`2\pi`$, universal |
| Lemma 3.3 | VALID | $`c_E`$ on $`V,E`$ |
| Lemma 3.4 | VALID | $`C_E`$ on $`V,E`$; $`c`$ on the solution |
| Lemma 3.5 | VALID | none |
| Lemma 3.6 | VALID | the null set $`𝒩`$ is given before $`t`$ and does not depend on $`t`$ |
| Lemma 4.1 | VALID | $`2+mM`$, explicit |
| Proposition 4.2 | VALID | $`K_0,m_0,c`$ only on $`c_0,C_0,I`$ |
| Lemma 4.3 | VALID | none |
| Lemma 4.4 | VALID | $`q,K_0`$ only on $`c_0,C_0,I`$; $`q`$ not on $`K,m,x`$ or signs |
| Proposition 5.1 | VALID | $`\Lambda,c,m_1`$ on $`I,c_0,C_0`$ and on $`K\mapsto\Lambda_K`$ |
| Section 6 with remarks (i), (ii) | VALID | $`B,j_0`$ on $`I`$ and the constants in (P) |
| Lemma 7.1 | VALID | $`\Lambda_K=9K^3`$ for every $`K\ge4`$, all $`m`$, all $`V`$ |
| (7.4), proof of Theorems 1 and 2 | VALID | (7.4) holds for every $`t`$ |
| Section 8, proof of Theorem 3 | VALID | – |
| Section 9, (9.1) to (9.3) and growth | VALID | $`C`$ on $`\lambda,I`$; every $`\kappa<\frac14`$ |
| **Whole paper** | **VALID WITH MINOR FIXES** | F1 |

**Order of the choices.** $`(c_0,C_0)`$ from (P); $`I`$; then $`r,\sigma,v_*,D,M,\tau`$; then $`q_0,q`$; then $`K_0`$; then $`c,m_0`$; then $`K\ge K_0`$ from (P) and $`\Lambda=\Lambda_K`$; then $`m_1`$; then $`B`$; then $`j_0`$. There is no circle.

## 4. Record of the check, in nine groups (a) to (i)

**(a) Lemma 3.1 and Corollary 3.2.** As in the paper let $`H^{(s)}`$ be the $`b\times b`$ matrix with $`V(b)+s`$ in place of $`V(b)`$, $`Z`$ the zero set of $`\psi_E(b)`$, and $`s(E)=\psi_E(b+1)/\psi_E(b)`$. For every real $`s`$ the matrix $`H^{(s)}`$ has exactly $`b`$ simple eigenvalues. The set $`ℝ\setminus Z`$ consists of at most $`b`$ intervals, and $`s(E)`$ is strictly increasing on each of them, because $`W_b=\sum_{n\le b}\psi_E(n)^2>0`$. So there are exactly $`b`$ intervals, and each one is mapped onto $`ℝ`$, also the two unbounded ones (directly: $`s(E)\sim E`$ at $`\pm\infty`$, and $`s`$ goes to $`+\infty`$ on the left and to $`-\infty`$ on the right of each zero of $`\psi_E(b)`$). For $`b=1`$ the set $`Z`$ is empty and there is one interval. The zeros of $`\psi_E(b)`$ are a null set. The case $`a=b`$ is included and is needed for $`b=a+1`$ in the corollary. For $`a\ge1`$ the integral of $`R_E(a)^2/R_E(b)^2`$ is $`2\pi`$, for $`a=0`$ it is $`\pi`$.

**(b) Lemmas 3.4 and 3.6.** The sum in (3.8) has at most $`n^3`$ terms with $`n<j\le n^3`$, each at most $`c_E^{-2}n^{12}R_E(n)^{-2}`$. This gives $`n^{15}`$. For $`j>n^3`$ we have $`R_E(n)^2\le\exp(2j^{1/3}\log M_E)`$ against $`\exp(-2(j-1)^{1/2})`$, so the sum converges. With the factor $`M_ER_E(n)`$ in (3.8) the bound $`n^{15}/R_E(n)`$ follows.
In Lemma 3.6 the equation at $`n=1`$ is the only one that contains the value at $`0`$; the new value $`t`$ gives exactly the term $`t\varphi(1)`$. Uniqueness of the decaying solution follows from $`\det(w_n,U_n)=1`$. Every eigenvalue is an atom of $`\rho_t`$, because $`u(1)\ne0`$, so all eigenvalues (not only almost all) lie outside $`𝒩`$. The functions $`t\mapsto\rho_t(ℬ)`$ and the set $`𝒢`$ are Borel.

**(c) Lemma 4.1.** The proof is correct. The condition $`|w_i|\ge\delta|w_0|`$ is used for $`i=1,\dots,m`$, and $`\delta\le1`$ covers $`i=0`$. Numerically the left side divided by the right side is at least $`1.02`$ (Section 6).

**(d) Proposition 4.2 and Lemma 4.4.**

- *$`|E|>2`$.* The exponents are $`\frac12-\frac1{16}>\frac14`$, and $`L\ge\frac12K^m`$. For $`m=1`$ one has $`a=x+1`$, which is fine.
- *Coordinates.* (4.4) and (4.5) are correct; $`|\zeta|^2`$ is the quadratic form with the eigenvalues $`1\pm|\cos k|`$.
- *(4.13).* From $`\omega_i'=U_{v_i}(\xi_i')-v_i'\mathrm{Im}\,\xi_i`$ one gets $`D_i\le M^2(g_i+D_{i-1})+MD`$. The induction goes upward in $`i`$. It uses $`K\ge2D`$ and $`K\ge12M^2`$, and both are assumed.
- *One turn.* $`\theta`$ is strictly increasing by (4.14), so the substitution is exact. The integral over one turn is $`2\pi\Phi(v)`$. All errors are factors that tend to $`1`$ as $`K\to\infty`$, uniformly in $`i,m,x`$ and the signs.
- *Covering.* Each interval of one turn has length at most $`4\pi/g_i`$. The last one starts at or before $`\beta_i`$. So all of them lie in $`[k_1,\beta_{i-1}]\subset\hat I`$, because $`\beta_0\le k_2+16\pi/K\le k_2+r`$.
- *Direction.* The integrals are compared from $`i=m`$ down to $`1`$, and the interval grows in each step. This is the right order.
- $`q=(1+q_0)/2`$ does not depend on $`K`$ and $`m`$.
- *$`\omega_0=1`$ is enough*, because $`\|P\|\ge|P1|`$ for the product $`P`$. A fixed vector is the right choice here, because the derivative in $`k`$ of the direction of $`\zeta(x)`$ is not controlled. The true vector $`\zeta(x)`$ enters only through Lemma 4.1 and $`ℬ_2`$.

**(e) The set $`ℬ_2`$.** Corollary 3.2 with the pairs $`(x,x+K^i)`$ and the threshold $`\sqrt2\,\delta/\tau`$ gives $`4\pi m\tau^{-2}q^{m/4}`$. Outside of it $`|w_i|\ge\tau R_E(x+K^i)\ge\sqrt2\,\delta R_E(x)\ge\delta|w_0|`$. The gain is $`q^{-m/2}\cdot q^{m/4}=q^{-m/4}`$ up to the factors $`2+mM`$ and $`\sqrt2/\tau`$. So $`c=\frac16\log(1/q)`$ works for the measure and for the gain, if $`m\ge m_0(q,\tau,M)`$.

**(f) Proposition 5.1 and Section 6.** The places are $`0=b_0\le x_1<b_1\le x_2<\dots<b_J\le x_{J+1}=N`$. In general $`N`$ is not the end of the last barrier; $`Y_J`$ takes care of this. Only the linearity of the integral is used. No independence of barriers is needed or claimed. The means of the losses add up to at most $`(2J+1)\pi e^{-cm/2}`$, and the bad barriers contribute at most $`\frac54Jcm\,e^{-cm}`$. Chebyshev's inequality gives $`5e^{-cm}+\frac{12\pi}{cm}e^{-cm/2}\le e^{-cm/3}`$.
In Section 6 the bound $`\Lambda^{m_j}\le\Lambda(j+1)^{B-2}\le j^{B-1}`$ and the measures $`(j+1)^{-2}`$ are correct. "Almost every $`E`$" is used for countably many pairs in (3.5), countably many scales and countably many intervals $`I`$. "Almost every $`t`$" is used once, for $`\rho_t(𝒩)=0`$. Both remarks at the end are correct.

**(g) Lemma 7.1.** (7.1) is correct. If $`p\le z`$ and $`p\mid K`$, then $`x+K^i\equiv1`$ mod $`p`$. A prime $`p>z`$ that divides $`K`$ does not divide $`Q`$ (all $`q_j>K^m`$); it is treated in the count, where $`p\nmid Q`$ fixes $`l`$ modulo $`p^2`$. At most $`T/4+m\sqrt N\le T/2`$ of the numbers $`l`$ are removed. The one constant $`\Lambda=9K^3`$ serves for all $`m`$; it is used for $`Q\le N^{1/9}`$, $`8m\le N^{7/18}`$ and $`\frac14e^{-K^{3m}}\ge\exp(-9^mK^{3m})`$. Different $`x`$ differ by at least $`Q>K^m`$, so the barriers are disjoint.

**(h) Theorem 4 is true as stated.** Condition (P) excludes what it must exclude:

- $`V=0`$: $`|V|\ge c_0`$ fails.
- Very sparse potentials: (P) with $`m=1`$ forces a positive lower density of $`\{|V|\ge c_0\}`$.
- Periodic $`V`$ with period $`d`$: if $`K^m-K^{m-1}-1\ge d`$, then a barrier of level $`m`$ contains a full period of zeros. So $`V=0`$, a contradiction.
- Potentials with barriers only up to a finite level: (P) asks for all $`m`$.

There is also a test in the other direction. Independent random values $`0`$ and $`1`$ satisfy (P) almost surely, and the conclusion agrees with the known localization. Near $`x+K^i`$ with $`i<m`$ and $`i\to\infty`$ the shifts of $`V`$ have limits with a single nonzero value. Such a limit is not reflectionless, so by Remling's theorem there is no absolutely continuous spectrum, in agreement with Theorem 4.

**(i) Form.** The author line and the PDF metadata are exactly "Curated by Paata Ivanisvili". There is no affiliation, address or e-mail. The abstract and "Provenance" say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them. The only path that appears is the folder in the public repository, and it exists. What "Provenance" says about the origin of the single proofs agrees with the two public reports. The abstract and the introduction claim nothing unproved, apart from the rough sentence in F1.

## 5. Second derivations

I find two steps most critical: the averaging (4.11), and the passage from the norm of the product to the given solution $`\psi_E`$. A third derivation concerns Lemma 3.1.

**5.1. (4.11) by integration by parts, without the covering by turns.** Let $`f(v,\theta)=1/|U_v(e^{\mathrm i\theta})|`$ and $`h(v,\theta)=\int_0^\theta(f(v,s)-\Phi(v))\,ds`$. Then $`h`$ is smooth and $`2\pi`$-periodic in $`\theta`$, so $`h,\partial_vh,\partial_\theta h`$ are bounded for $`|v|\le v_*`$. Let $`\theta_i`$ be an argument of $`e^{\mathrm ig_ik}\omega_{i-1}`$. Then $`|\omega_i|^{-1}=|\omega_{i-1}|^{-1}(\Phi(v_i)+\partial_\theta h(v_i,\theta_i))`$ and
```math
g_i\,\partial_\theta h(v_i,\theta_i)=\frac{d}{dk}\bigl[h(v_i,\theta_i)\bigr]-\partial_vh\,v_i'-\partial_\theta h\,(\theta_i'-g_i).
```
By (4.13), $`|\theta_i'-g_i|\le\varepsilon g_i`$ and $`|(|\omega_{i-1}|^{-1})'|\le\varepsilon g_i|\omega_{i-1}|^{-1}`$. Multiply by $`|\omega_{i-1}|^{-1}/g_i`$ and integrate by parts over $`[k_1,k_2]`$. The boundary terms are at most $`CM^{i-1}/g_i`$. For $`J_i=\int_{k_1}^{k_2}|\omega_i|^{-1}dk`$ this gives
```math
J_i\le\Bigl(q_0+\frac CK\Bigr)J_{i-1}+C\Bigl(\frac MK\Bigr)^i .
```
If $`q_0+C/K\le q`$ and $`M/K\le q/2`$, then $`J_m\le C'q^m`$ with the $`q`$ of the paper. Neither $`q`$ nor $`C'`$ depends on $`K`$ or $`m`$.

**5.2. From the norm to $`\psi_E`$, without $`\delta`$ and $`ℬ_2`$.** Let $`P=S_m\cdots S_1`$, $`w_i=\zeta(y_i)`$, $`\rho_i=|w_i|/|w_0|`$ and $`u_i=|w_i|^{-2}w_i^\perp`$. Then $`S_iu_{i-1}=u_i+s_iw_i`$ with $`|s_i|\le M/(|w_{i-1}||w_i|)`$. If $`P`$ is applied to unit vectors in the basis $`w_0,u_0`$, one gets
```math
|\omega_m|\le\|P\|\le\rho_mF,\qquad F=1+\rho_m^{-2}+M\sum_{i=1}^m\frac1{\rho_{i-1}\rho_i}.
```
By (4.5) and the integral behind Corollary 3.2, $`\int_I\rho_i^{-2}dE\le4\pi/\tau^2`$ for $`i\ge1`$. By the Cauchy–Schwarz inequality $`\int_IF\,dE\le4+4\pi\tau^{-2}(1+mM)`$. With (4.11) and $`|dE/dk|\le2`$,
```math
\int_I\rho_m^{-1/2}dE\le\Bigl(\int_IF\,dE\Bigr)^{1/2}\Bigl(\int_I\frac{dE}{|\omega_m|}\Bigr)^{1/2}\le C(m\,q^m)^{1/2}.
```
By (4.5) and Chebyshev's inequality the set where $`R_E(x+K^m)<e^{cm}R_E(x)`$ has measure at most $`Ce^{cm/2}m^{1/2}q^{m/2}`$. This is at most $`e^{-cm}`$ for large $`m`$ and every $`c<\frac13\log(1/q)`$. The paper has $`\frac16\log(1/q)`$. So Proposition 4.2 is confirmed in a second way, with constants that depend only on $`c_0,C_0,I`$.

**5.3. Lemma 3.1 with a dissipative matrix.** Let $`J`$ be the $`b\times b`$ matrix with $`V(b)+\mathrm i`$ in place of $`V(b)`$, and $`G=(J-E)^{-1}`$. It exists for real $`E`$, because $`\mathrm{Im}\,\langle v,Jv\rangle=|v(b)|^2`$. Since $`\det(E-J)=\psi_E(b+1)-\mathrm i\psi_E(b)`$, Cramer's rule gives $`|G(a,b)|^2=\psi_E(a)^2/R_E(b)^2`$. From $`G-G^*=-2\mathrm iG\delta_b\delta_b^TG^*`$ we get $`\mathrm{Im}\,G(a,a)=-|G(a,b)|^2`$. The function $`G(a,a)`$ is analytic for $`\mathrm{Im}\,E\le0`$ and equal to $`-1/E+O(|E|^{-2})`$. Closing the contour below gives $`\int_{ℝ}G(a,a)\,dE=-\mathrm i\pi`$. So the integral in Lemma 3.1 is $`\pi`$.

I had all three before I opened the older files. 5.3 turned out to be the original proof in the public note, and 5.1 is close to Section 4 of the first public audit. 5.2 is in none of them.

## 6. Numerical tests (evidence, not proof)

The programs and their outputs are in `checks/paper-audit-1/`; the file `README.md` there says which program belongs to which line of the table.

| Statement | Test | Result |
|---|---|---|
| Lemma 3.1 | residues, all $`1\le a\le b\le9`$, 12 random potentials | error at most $`2.2\cdot10^{-47}`$ |
| Corollary 3.2 | real roots, all $`0\le a<b\le8`$, $`\delta`$ from 0.01 to 2 | at most 0.44 of the bound; 0.28 for $`a=0`$ |
| Lemma 4.1 | 168000 random products ($`m\le20`$, $`M\le50`$), and minimisation for $`m\le6`$ | left side / right side $`\ge1.02`$ |
| (4.4), (4.5), Lemma 4.3 | direct | hold; error at most $`3.4\cdot10^{-40}`$ in (4.4) |
| Lemma 4.4, $`K=50`$, $`\lvert V\rvert=1`$, $`k\in[0.6,2.4]`$ | $`m=1,2,3,4`$ | 1.676, 1.553, 1.440, 1.336; bound $`\pi q^m`$: 3.055, 2.971, 2.890, 2.810 |
| Lemma 4.4, $`K=50`$, $`m=3`$, other values | $`\lvert V\rvert=0.3`$ and $`\lvert V\rvert=5`$ | holds; factor per step 0.99 and 0.53 |
| Lemma 4.4, $`K=61958`$ (allowed by the proof), $`\lvert V\rvert=1`$ | $`m\le60`$, 60000 random $`k`$, exact phases | holds; factor per step 0.934, $`q=0.9725`$ |
| Proposition 4.2 | $`K=50`$, $`m`$ up to 400, random potential before $`x`$ | 1 bad energy in 3000 for $`\lvert V\rvert=0.5`$, none for $`\lvert V\rvert=1`$ |
| Lemma 7.1 | 9 pairs $`(K,m)`$, up to $`K=30`$ or $`m=3`$, explicit primes | all congruences and bounds hold; 0.83 to 1.0 of the $`l`$ remain (needed: 0.5) |
| Constants | whole chain for three examples | every "for large $`m`$" and "for large $`j`$" inequality holds at the computed threshold and at the larger values tested |

$`K=50`$ is below the $`K_0`$ of the proof. For $`|V|=1`$ and $`k\in[\pi/4,3\pi/4]`$ the chain gives $`q=0.9725`$, $`K_0=61958`$, $`c=0.0046`$, $`m_0=m_1=5373`$, $`\Lambda=2.1\cdot10^{15}`$ and $`1/B=2.2\cdot10^{-5}`$. So $`\kappa`$ is very small, but positive, as claimed.

## 7. Sources read at the cited places

All of them say what the paper says that they say.

- *Used in the proofs:* Bourgain arXiv:1012.5217v1 (Theorem 1, the quotation word for word); Remling arXiv:0706.1101 (Theorem 1.1); del Rio–Makarov–Simon (Corollary 4.2, whose hypotheses are met, Theorem 5.1, p. 60); Damanik arXiv:math-ph/0605054 (Theorem 9, formula (4)); Simon's survey [S] (Theorem 1.8).
- *Credits:* Bourgain–Goldstein; Krüger arXiv:0904.4226 (Theorem 4.1); Simon–Zhu (Theorem 4.1); Last–Simon [LS98] (Theorems 1.1, 2.1, p. 520) and [LS99] (Theorems 8.1 to 8.3, (3.12), (3.13)); [S07] (Theorem 2.1, (2.7)); [DSS] (Corollary 3.2); Simon–Wolff (Theorem 2); [KLS] (Theorem 1.7); Zlatoš (Theorems 4.1, 6.3); [GJMS] (Lemma A.1); [DK] (Corollary 1); [FL] (Proposition 1.2(3)); [GHLM] (Theorem 1.5(b), p. 119); Molchanov [M] (Theorems 1, 2); [R97] (abstract and introduction of the preprint).
- The remark in 10.3 that for $`|E|>2`$ pure point spectrum also follows from [M, Theorem 1] is correct. By (P) the $`j`$-th disjoint barrier of level $`m`$ ends at a place $`\le j\exp(\Lambda^m)+1`$. So one can choose runs of zeros with $`x_n<c^n`$ and $`\sum\delta_n<\infty`$, as Molchanov requires.

## 8. Readability

An expert who sees the paper for the first time can read it without other files. It is always clear on what the constants depend. I found no wrong or unclear passage apart from F1. Section 9 is not needed for the theorems, but it is an independent check for $`\lambda\mu^2`$ and can stay. I would not cut anything.

Text proposed for "Provenance": "An AI agent that had no part in the writing read the present paper twice, line by line, and derived every step again. It found no error in the mathematics and no gap. One sentence in Section 1.2 was made more precise."

## 9. What was not checked

- Not opened: [R98], [Kr11] (seen only through [FL]), [St] and [MZ] (no open copy found), [KMPV], [C], and the works that the paper itself marks as not read.
- The theorems of Kotani, Thouless, del Rio–Makarov–Simon, Kantorovich–Rubinstein and Jackson, Bertrand's postulate and $`\prod_{p\le z}p\le4^z`$ were taken as cited.
- I made no new search of the literature. I came across one numerical study of the Möbius potential, arXiv:2208.10239 (Dal Negro and others, "Wave localization in number-theoretic landscapes"; only the abstract was read). It proves no theorem, so line 115 stays correct. A citation is optional.
