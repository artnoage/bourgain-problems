*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). The text continues the first note on P258. It does not answer the question of P258 itself, which concerns the operator $`\Delta+\lambda\mu`$ with the boundary condition $`\psi(0)=0`$: pure point spectrum for this operator is not proved here. The words "every boundary condition" in the title refer to statements on the size of a set that carries the spectral measure. Pure point spectrum for every boundary condition is false, and for no explicitly given boundary condition is it decided here whether the spectrum is pure point, not even for the potential $`\lambda\mu^2`$. An exact rate of exponential decay means here the limit of $`\frac1n\log|(u(n),u(n+1))|`$, and not more. Exponential decay at all scales for the potential $`\lambda\mu`$ stays open, too. Results that depend on Chowla's conjecture are marked as conditional.*

*Three other AI agents, who had no part in writing the text, audited it in a hostile way, each of them a part: Sections 1, 2 and 5 (`AUDIT-EVERY-BOUNDARY-CONDITION-1.md`); Sections 3.1 to 3.5 (`AUDIT-EVERY-BOUNDARY-CONDITION-2.md`); and Sections 3.6, 3.7, 4 and 6 to 8, the credits and the logic of the whole text (`AUDIT-EVERY-BOUNDARY-CONDITION-3.md`). All three found their part valid with minor fixes; no gap was found, and no proof had to be changed. After the audits the author corrected formulations, added the hypothesis $`\lambda\ne0`$ at some places in Sections 1, 2, 4 and 6 where it was missing, named the null set in a remark of Section 3.7 exactly, stated which form of Chowla's conjecture is meant, and added references and credits; in particular Theorem 3.1(a) is essentially known (Simon; Poltoratski and Remling), an estimate of the same type as Theorem 4.2(b) is due to Liaw, Treil and Volberg, and the counting argument in the proof of Proposition 3.16(b) is that of Halperin. One computation in the proof of Proposition 3.8 was replaced by a shorter one from the second report, and the remark on reflection symmetries in Section 3.7 is from the third report. No assertion or constant of a theorem changed. Two further AI agents compared these changes with the reports. Four passages, one at the end of Section 2.1 and three in Section 7, were written after the audits and are only credits, above all to the proof of Bourgain's Theorem 1; a further AI agent checked these passages against the sources. The reports contain second derivations of some statements, and one additional statement (Proposition R in Section 6.3 of the first report), which nobody else has checked. This is not a reconstruction of the whole text: there is no independent second proof. The text is not refereed, and no human has checked it. sha256 of the audited version: 23f8bfbed7c8a43650d631de401c9a86e1379070e9aebee46ac479a16ce562a4.*

# Moebius Schroedinger operators II: every boundary condition, exponential decay, the whole line, and potentials without zeros

Problem P258 (J. Bourgain, *Moebius Schroedinger*, arXiv:1012.5217). This is the second text on this problem.

This text continues the first note on this problem, [`NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md`](NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md) of 30 December 2026, which is quoted as "version 1". The paper [`papers/p258-moebius-schroedinger-operators-almost-every-boundary-condition.pdf`](../../../../papers/p258-moebius-schroedinger-operators-almost-every-boundary-condition.pdf) of 31 December 2026 is quoted as "the paper"; it contains the proofs of
version 1 in greater detail and, in addition, a remark on exponential growth along a subsequence (remark (ii) at the end of its Section 6) and a second proof of Theorem 2 for the potential $`\lambda\mu^2`$ (its Section 9).

Statements with a single number (Theorem 1, Lemma 8a, Proposition 10, ...) and equation numbers like (2.3) refer to version 1. The statements of the present text have double numbers (Theorem 3.1, ...), its equations are called (E1), (E2), ... Statements of the paper are always quoted with the words "of the paper". The correspondence is:

| version 1 | Theorems 1, 2, 4 | Proposition 3 | Lemma 5, (2.2) | Lemma 6, (2.3) | Lemma 7 | Lemma 8 | Lemma 8a | Proposition 9 | Proposition 10 | Lemma 11 |
|---|---|---|---|---|---|---|---|---|---|---|
| the paper | Theorems 1, 2, 4 | Theorem 3 | Lemma 3.1, Corollary 3.2 | Lemma 3.3 | Lemma 3.4 | Lemma 3.6 | Lemma 4.1 | Proposition 4.2 | Proposition 5.1 | Lemma 7.1 |

Lemma 8a is used in the form of Lemma 4.1 of the paper: $`|w_m|/|w_0|\ge s\delta^2/(2+m\varkappa)`$, without the hypothesis $`s\ge2/\delta`$.

Notation as in version 1: $`ℤ_+=\{1,2,\dots\}`$, $`H_t=\Delta+V+t\langle\delta_1,\cdot\rangle\delta_1`$ on $`\ell^2(ℤ_+)`$ with $`\psi(0)=0`$, i.e. $`\Delta+V`$ with the boundary condition $`\psi(0)=t\,\psi(1)`$; $`t=0`$, $`V=\lambda\mu`$ is the operator (1.0) of Bourgain's paper; $`|B|`$ is the Lebesgue measure;
(P) is the pattern condition of version 1. It holds for $`V=\lambda\mu`$, $`V=\lambda\mu^2`$ $`(\lambda\ne0)`$ and for all $`V`$ of Theorem 2 (Lemma 11).

**Contents.** This text is divided into three files.

| Section | File |
|---|---|
| **Part 1. Results, and exponential decay** | |
| 1. Results in short | this file |
| 2. True exponential decay | this file |
| – 2.1. Exponential behaviour at most scales, for all $`V`$ with (P) | this file |
| – 2.2. A criterion for exact Lyapunov behaviour at all scales | this file |
| – 2.3. The potential $`\lambda\mu^2`$ | this file |
| – 2.4. The potential $`\lambda\mu`$: what is missing (conditional theorem) | this file |
| **Part 2. Spectral measures for every boundary condition** | |
| 3. Every boundary condition, in particular $`\psi(0)=0`$ | [`NOTE-EVERY-BOUNDARY-CONDITION-2.md`](NOTE-EVERY-BOUNDARY-CONDITION-2.md) |
| – 3.1. Results | [`NOTE-EVERY-BOUNDARY-CONDITION-2.md`](NOTE-EVERY-BOUNDARY-CONDITION-2.md) |
| – 3.2. Proof of Theorem 3.1 | [`NOTE-EVERY-BOUNDARY-CONDITION-2.md`](NOTE-EVERY-BOUNDARY-CONDITION-2.md) |
| – 3.3. A covering lemma, and the proof of Theorem 3.2 | [`NOTE-EVERY-BOUNDARY-CONDITION-2.md`](NOTE-EVERY-BOUNDARY-CONDITION-2.md) |
| – 3.4. Energies with Lyapunov exponent 0; proof of Theorem 3.3(a) | [`NOTE-EVERY-BOUNDARY-CONDITION-2.md`](NOTE-EVERY-BOUNDARY-CONDITION-2.md) |
| – 3.5. Proof of Theorem 3.3(b), (c) | [`NOTE-EVERY-BOUNDARY-CONDITION-2.md`](NOTE-EVERY-BOUNDARY-CONDITION-2.md) |
| – 3.6. The potential $`\lambda\mu`$ and Chowla's conjecture | [`NOTE-EVERY-BOUNDARY-CONDITION-2.md`](NOTE-EVERY-BOUNDARY-CONDITION-2.md) |
| – 3.7. Obstacles for $`t=0`$ | [`NOTE-EVERY-BOUNDARY-CONDITION-2.md`](NOTE-EVERY-BOUNDARY-CONDITION-2.md) |
| **Part 3. The whole line, the Liouville function, what remains open, and credits** | |
| 4. The whole line | [`NOTE-EVERY-BOUNDARY-CONDITION-3.md`](NOTE-EVERY-BOUNDARY-CONDITION-3.md) |
| 5. Potentials without zeros: the Liouville function | [`NOTE-EVERY-BOUNDARY-CONDITION-3.md`](NOTE-EVERY-BOUNDARY-CONDITION-3.md) |
| 6. What this does and does not settle | [`NOTE-EVERY-BOUNDARY-CONDITION-3.md`](NOTE-EVERY-BOUNDARY-CONDITION-3.md) |
| 7. What is new and what is due to others | [`NOTE-EVERY-BOUNDARY-CONDITION-3.md`](NOTE-EVERY-BOUNDARY-CONDITION-3.md) |
| 8. References | [`NOTE-EVERY-BOUNDARY-CONDITION-3.md`](NOTE-EVERY-BOUNDARY-CONDITION-3.md) |

## 1. Results in short

Version 1 proves for $`V=\lambda\mu`$, $`V=\lambda\mu^2`$ $`(\lambda\ne0)`$ and other potentials pure point spectrum for Lebesgue almost every $`t`$, with eigenfunctions bounded by $`\exp(-n\,e^{-(\log n)^{1-\kappa}})`$. It does not decide for any given $`t`$ whether $`H_t`$ has pure point spectrum, and this bound is weaker than exponential decay. Nor does the present text decide for a given $`t`$ whether the spectrum is pure point; for a given $`t`$ it bounds the size of a set which carries the spectral measure. The words "every boundary condition" in the title refer to these statements on the spectral measure: pure point spectrum for *every* $`t`$ is false (Proposition 3; Theorem 3 of the paper for all potentials of Theorem 2). We prove the following.

**1. The potential $`\lambda\mu^2`$, every $`\lambda\ne0`$, every boundary condition** (Theorem 3.3). The Lyapunov exponent $`L(E)`$ of the limit measure (the image of the Mirsky measure under multiplication by $`\lambda`$) vanishes at most on a set of energies of Hausdorff dimension 0. For **every** $`t\inℝ`$, in particular for $`\psi(0)=0`$, the spectral measure of $`H_t`$ is carried by a set of Hausdorff dimension 0.
For every $`t`$ outside of a set of Hausdorff dimension 0 the operator $`H_t`$ has pure point spectrum, and all its eigenfunctions decay exponentially, exactly with the Lyapunov exponent: $`\lim\frac1n\log(u(n)^2+u(n+1)^2)^{1/2}=-L(E)<0`$. The proof uses the independent positions of the zeros of $`\mu^2`$ that are caused by the primes $`p\approx\sqrt n`$ in windows of length $`n`$
(Proposition 3.8), an estimate which bounds the dimension of the set of energies with exponent 0 by the growth of the transfer matrices (Proposition 3.6), and an estimate for the discrepancy of the eigenvalue counting measures together with a covering lemma (Lemma 3.11).

**2. The potential $`\lambda\mu`$, every $`\lambda\ne0`$, every boundary condition** (Section 3). Without any hypothesis: for every $`t`$ the spectral measure $`\rho_t`$ is carried by the union of a set of capacity 0 and of the set $`𝒵_\nu`$ of the energies at which the Lyapunov exponent of $`\nu`$ is 0; here $`\nu`$ can be any limit measure of the potential, and $`𝒵_\nu`$ is a Lebesgue null set and does not depend on $`t`$ (Theorem 3.1; this is essentially known, see Section 7).
For large $`|\lambda|`$ the $`\alpha`$-dimensional content of $`𝒵_\nu`$ is $`O_\alpha(|\lambda|^{-\alpha/2})`$ for every $`\alpha\in(0,1]`$ (Theorem 3.2). *If Chowla's conjecture is true* (Section 2.4 says which form of it is meant), the Lyapunov exponent is bounded from below by a positive constant for all energies, and for every $`t`$, in particular for (1.0), the spectral measure is carried by a set of capacity 0;
a quantitative form of the conjecture for tuples of length $`O(\log\log N)`$ gives for $`\lambda\mu`$ the same result as in 1. for all $`t`$ outside of a set of dimension 0 (Proposition 3.12).

**3. The condition $`\psi(0)=0`$: obstacles** (Section 3.7). Let $`\lambda\ne0`$. Pure point spectrum for $`t=0`$ itself is **not** proved, neither for $`\lambda\mu`$ nor for $`\lambda\mu^2`$. The class of Theorem 2 contains potentials $`V_1`$ which differ from $`\lambda\mu`$ at one place only, by arbitrarily little, and for which $`\Delta+V_1`$ with the condition $`\psi(0)=0`$ has purely singular continuous spectrum in $`(-2,2)`$. For $`\lambda\mu^2`$ there are
resonances between the origin and distant places which are present for *all* $`\lambda`$ at once, because 0 is a centre of symmetry of $`\mu^2(|n|)`$ which is approximately repeated infinitely often. As a consequence $`t=0`$ is an exceptional boundary condition: there is a set of energies, defined by the density of states and the norms of the transfer matrices only, which carries the spectral measure of $`H_t`$ for all $`t`$ outside of a set
of dimension 0, but which is a null set for the spectral measure of $`H_0`$ (Proposition 3.16). This does not decide whether the spectrum for $`t=0`$ is pure point.

**4. Exponential decay for $`\lambda\mu`$ at most scales** (Section 2). "At most scales" always has the following meaning here: for every $`\eta>0`$ there is $`c>0`$ such that the exceptional $`n`$ form a set of *lower* logarithmic density at most $`\eta`$; so for arbitrarily large $`N`$ most $`n\le N`$, in the logarithmic measure, are good. For every $`V`$ with (P), in particular $`\lambda\mu`$ with $`\lambda\ne0`$, and a.e. $`t`$ every eigenfunction
is $`\le e^{-cn}`$ at most scales $`n`$ (Theorem 2.1). A criterion for exact exponential decay at all scales, for a.e. $`t`$, is Theorem 2.2: if $`V`$ has finitely many values and satisfies (P), it is enough that the frequencies of the words of length $`C\log\log N`$ in $`V|_{[1,N]}`$ approach those of one shift-invariant measure in total variation, for every $`C`$. For $`\lambda\mu^2`$ this is easy (Theorem 2.4), for $`\lambda\mu`$ it is not known (Theorem 2.5 is conditional).

**5. The whole line** (Section 4). Let $`\lambda\ne0`$. For a.e. $`(t_0,t_1)\inℝ^2`$ the operator $`\Delta+\lambda\mu(|n|)+t_0\langle\delta_0,\cdot\rangle\delta_0+t_1\langle\delta_1,\cdot\rangle\delta_1`$ on $`\ell^2(ℤ)`$ has pure point spectrum with the decay of version 1 (Theorem 4.1). For $`\lambda\mu^2(|n|)`$ the spectral measures are carried by sets of Hausdorff dimension 0 for *every* $`(t_0,t_1)`$, in particular for
$`\Delta+\lambda\mu^2(|n|)`$ itself, and there is pure point spectrum with the exact rate of decay $`-L(E)`$ for all $`(t_0,t_1)`$ outside of a set of Hausdorff dimension 1 (Theorem 4.2); this dimension is sharp. Pure point spectrum for $`t_0=t_1=0`$ is at least as difficult as for the half-line operator with $`t=0`$.

**6. The Liouville function $`\ell`$** (Section 5). Let $`\lambda\ne0`$. For a.e. $`E`$ the transfer matrices of $`\Delta+\lambda\ell`$ grow exponentially at most scales, and for a.e. $`t`$ and $`\rho_t`$-almost every energy the generalised eigenfunction is exponentially small at most scales (Theorem 5.2). We cannot deduce pure point spectrum from this; by Proposition 5.3 an extremely weak rate would be sufficient.

**What stays open:** pure point spectrum for the condition $`\psi(0)=0`$ (for $`\lambda\mu`$, which is Bourgain's question, and also for $`\lambda\mu^2`$), and exponential decay at all scales for $`\lambda\mu`$. Section 6 has the complete list, Section 7 says what is new and what is due to others.

---------------------------------------------------------------------------------------------------

## 2. True exponential decay

Notation of version 1: $`\Psi_E(n)=(\psi_E(n+1),\psi_E(n))^T`$, $`R_E(n)=|\Psi_E(n)|`$, $`A_n(E)=\begin{pmatrix}E-V(n)&-1\\1&0\end{pmatrix}`$, $`\|A_n(E)^{\pm1}\|\le M_E=1+|E|+C_0`$. For
$`x\ge0`$, $`n\ge1`$ let $`M_n(x,E)=A_{x+n}(E)\cdots A_{x+1}(E)`$ be the transfer matrix from $`x`$ to $`x+n`$.

### 2.1. Exponential behaviour at most scales, for all $`V`$ with (P)

**Theorem 2.1.** *Let $`V`$ satisfy (P) (e.g. $`V=\lambda\mu`$, $`\lambda\ne0`$, or any $`V`$ of Theorem 2 of version 1).*

*(a) For every compact interval $`I\subsetℝ\setminus\{-2,2\}`$ and every $`\varepsilon>0`$ there are $`c_1>0`$ and $`n_0`$ with*
```math
|\{E\in I:\ \log R_E(n)< c_1n\}|\le\varepsilon\qquad\text{for all }n\ge n_0 .
```
*(b) For a.e. $`E\inℝ`$: $`\limsup_{n\to\infty}\frac1n\log R_E(n)>0`$, and the lower logarithmic density*
```math
\underline d_E(c):=\liminf_{N\to\infty}\frac1{\log N}\sum_{n\le N}\frac1n1\{\log R_E(n)< cn\}\qquad\text{tends to }0\text{ as }c\to0 .
```
*(c) For a.e. $`t\inℝ`$ (for which $`H_t`$ has pure point spectrum by Theorem 4) every eigenfunction $`u`$ of $`H_t`$ has the following property: for every $`\eta>0`$ there is $`c>0`$ such that*
```math
|u(n)|+|u(n+1)|\le e^{-cn}\quad\text{for all } n \text{ outside a set of lower logarithmic density at most }\eta .
```
*In particular $`\liminf_{n}\frac1n\log(|u(n)|+|u(n+1)|)<0`$.*

*Proof.* (a) Let $`\Lambda,c,m_1`$ be the constants of Proposition 10 for $`I`$. Choose $`m\ge m_1`$ with $`e^{-cm/3}\le\varepsilon`$ and put $`c_1=\exp(-\Lambda^m)`$, $`n_0=\lceil\exp(\Lambda^m)\rceil`$; this is
Proposition 10. (b) It is enough to consider $`E`$ in a compact interval $`I\subsetℝ\setminus\{-2,2\}`$. Let $`f_c(E)=\underline d_E(c)`$; it is non-decreasing in $`c`$. By Fatou's lemma and (a), for given $`\varepsilon`$ and
$`c\le c_1(\varepsilon)`$, $`\int_If_c\,dE\le\liminf_N\frac1{\log N}\sum_{n\le N}\frac1n|\{E\in I:\log R_E(n)<cn\}|\le\varepsilon`$. So the monotone limit $`\lim_{c\to0}f_c`$ has integral 0 and vanishes a.e. If
$`\limsup\frac1n\log R_E(n)\le0`$, then for every $`c>0`$ all large $`n`$ satisfy $`\log R_E(n)<cn`$, and $`f_c(E)=1`$; so this happens only on a null set. (c) Add to the null set $`𝒩`$ used in the proof of
Theorem 4 (version 1, Section 4) a Borel null set outside of which (b) holds. By Lemma 8, for a.e. $`t`$ every eigenvalue $`E`$ of $`H_t`$ lies outside the new $`𝒩`$, and the eigenfunction is a multiple of $`u_E`$, so
$`|u(n)|+|u(n+1)|\le C n^{15}/R_E(n)`$ by (2.4). If $`\log R_E(n)\ge2cn`$, this is $`\le e^{-cn}`$ for large $`n`$. $`\square`$

(What was known: $`\limsup\frac1n\log R_E(n)>0`$ for a.e. $`E`$ is, for $`V=\lambda\mu`$, Theorem 1 of Bourgain's paper [B]; for all $`V`$ with (P) it is remark (ii) at the end of Section 6 of the paper, with the same proof from Proposition 10 and Fatou's lemma, which does not use the theorems of Kotani and Remling.
That remark also contains the last sentence of (c). (a) is Proposition 10 in other words; for $`V=\lambda\mu`$ it is also contained in the proof of [B, Theorem 1], see Section 7. New are the statements on the logarithmic density in (b) and (c).)

### 2.2. A criterion for exact Lyapunov behaviour at all scales

For $`V:ℤ_+\to[-C_0,C_0]`$ with finitely many values, let $`𝒜`$ be the set of values. For $`n,N\ge1`$ let $`P_{N,n}`$ be the empirical distribution of the words of length $`n`$:
$`P_{N,n}(w)=\frac1N\#\{0\le x<N:\ V(x+i)=w_i,\ 1\le i\le n\}`$, $`w\in𝒜^n`$. For a shift-invariant probability measure $`\nu`$ on $`𝒜^{ℤ_+}`$ let $`\nu_n`$ be its marginal on the first $`n`$
coordinates, and
```math
L_\nu(E)=\lim_{n\to\infty}\frac1n\int\log\|M_w(E)\|\,d\nu_n(w)=\inf_{n}\frac1n\int\log\|M_w(E)\|\,d\nu_n(w)\ \ge0 ,
```
where $`M_w(E)`$ is the product of the matrices of the word $`w`$ (the sequence $`n\mapsto\int\log\|M_w\|d\nu_n`$ is subadditive). $`d_{TV}(P,Q)=\sup_A|P(A)-Q(A)|`$.

**(F)** *There is a shift-invariant $`\nu`$ such that for every $`C>0`$: $`d_{TV}(P_{N,n},\nu_n)\to0`$ as $`N\to\infty`$, with $`n=n(N)=\lceil C\log\log N\rceil`$.*

**Theorem 2.2.** *Let $`V`$ have finitely many values and satisfy (P) and (F). Then for a.e.* $`E\inℝ`$
```math
\lim_{n\to\infty}\frac1n\log R_E(n)=L_\nu(E)>0.
```
*For a.e. $`t\inℝ`$ the operator $`H_t=\Delta+V+t\langle\delta_1,\cdot\rangle\delta_1`$ has pure point spectrum, and every eigenfunction $`u`$, with eigenvalue $`E`$, satisfies*
```math
\lim_{n\to\infty}\frac1n\log\bigl(u(n)^2+u(n+1)^2\bigr)^{1/2}=-L_\nu(E)<0.
```

(In the proof (P) is used only at the end of Step 1, for $`L_\nu(E)>0`$ a.e.; if $`V`$ satisfies (F) and the condition (NP) of Section 5, this is true by (E7) there, so that the hypothesis (P) can be replaced by "(P) or (NP)".)

*Proof.* *Step 1 (upper bound, every $`E`$).* Let $`n\ge1`$ be fixed, $`N\ge n`$. For every $`s\in\{0,\dots,n-1\}`$ we have $`\log\|M_N(0,E)\|\le\sum_{j\ge0,\,s+(j+1)n\le N}\log\|M_n(s+jn,E)\|+2n\log M_E`$. The average over $`s`$ is
$`\log\|M_N(0,E)\|\le\frac1n\sum_{0\le x\le N-n}\log\|M_n(x,E)\|+2n\log M_E`$. By (F) the empirical distributions $`P_{N,n}`$ converge to $`\nu_n`$ for fixed $`n`$ (marginals of longer words). So
$`\limsup_N\frac1N\log R_E(N)\le\limsup_N\frac1N\log\|M_N(0,E)\|\le\frac1n\int\log\|M_w(E)\|d\nu_n`$, and $`\limsup_N\frac1N\log R_E(N)\le L_\nu(E)`$. With Theorem 2.1(b): $`L_\nu(E)>0`$ for a.e. $`E`$.

*Step 2 (a lower bound with exceptional blocks).* Let $`I`$ be a compact interval, $`M=\sup_IM_E`$, $`\varepsilon\in(0,1)`$. For $`n\ge1`$, $`x\ge0`$ let
```math
ℬ_x^{(n)}=\{E\in I:\ R_E(x+i)\le e^{-\varepsilon n}R_E(x)\text{ for some }1\le i\le n\},\qquad|ℬ_x^{(n)}|\le2\pi n\,e^{-2\varepsilon n}\ \text{ by (2.2)}.
```
For $`E\in I\setminusℬ_x^{(n)}`$ apply Lemma 8a (in the form of Lemma 4.1 of the paper: $`|w_m|/|w_0|\ge s\delta^2/(2+m\varkappa)`$) to $`w_i=\Psi_E(x+i)`$, $`0\le i\le n`$, with $`\delta=e^{-\varepsilon n}`$, $`\varkappa=M`$:
```math
\log R_E(x+n)-\log R_E(x)\ \ge\ \log\|M_n(x,E)\|-2\varepsilon n-\log(2+nM).
```
For $`E\inℬ_x^{(n)}`$ we use $`\log R_E(x+n)-\log R_E(x)\ge-n\log M\ge\log\|M_n(x,E)\|-2n\log M`$. Let $`N\ge n`$ and add these inequalities for $`0\le x\le N-n`$. The sum of the left sides is
```math
\sum_{y=N-n+1}^N\log R_E(y)-\sum_{y=0}^{n-1}\log R_E(y)\ \le\ n\log R_E(N)+2n^2\log M ,
```
because $`|\log R_E(y)-\log R_E(y')|\le|y-y'|\log M`$ and $`R_E(0)=1`$. With $`Z_{N,n}(E)=\#\{0\le x\le N-n:\ E\inℬ_x^{(n)}\}`$ we get for all $`E\in I`$, $`N\ge n`$
```math
\log R_E(N)\ \ge\ \frac1n\sum_{0\le x\le N-n}\log\|M_n(x,E)\|-N\Bigl(2\varepsilon+\frac{\log(2+nM)}n\Bigr)-2\log M\,Z_{N,n}(E)-2n\log M. \qquad(E1)
```

*Step 3 (exceptional energies).* $`\int_IZ_{N,n}dE\le2\pi Nn\,e^{-2\varepsilon n}`$, so
```math
|\{E\in I:\ Z_{N,n}(E)>Ne^{-\varepsilon n}\}|\le2\pi n\,e^{-\varepsilon n}. \qquad(E2)
```
Let $`\theta\in(0,1)`$, $`N_k=\lceil(1+\theta)^k\rceil`$, $`n_k=\lceil\frac2\varepsilon\log(k+1)\rceil`$. The right side of (E2) for $`N=N_k`$, $`n=n_k`$ is $`O(\log(k+1)\,(k+1)^{-2})`$, which is summable. So for a.e. $`E\in I`$ we have
$`Z_{N_k,n_k}(E)\le N_ke^{-\varepsilon n_k}`$ for all large $`k`$.

*Step 4 (the main term).* On $`I`$ we have $`0\le\log\|M_w(E)\|\le n\log M`$ for words of length $`n`$. Hence
```math
\frac1{nN}\sum_{0\le x\le N-n}\log\|M_n(x,E)\|\ge\frac1n\int\log\|M_w(E)\|d\nu_n-\log M\,d_{TV}(P_{N,n},\nu_n)-\frac{n\log M}N\ge L_\nu(E)-\log M\Bigl(d_{TV}(P_{N,n},\nu_n)+\frac nN\Bigr).
```
For $`N=N_k`$, $`n=n_k`$ we have $`n_k\le C\log\log N_k`$ for a constant $`C=C(\varepsilon,\theta)`$ and all large $`k`$; as the total variation distance of marginals does not increase when the words are shortened, (F) shows that the last
bracket tends to 0. So for a.e. $`E\in I`$, by (E1) and Step 3, $`\liminf_k\frac1{N_k}\log R_E(N_k)\ge L_\nu(E)-2\varepsilon`$.

*Step 5 (all $`n`$).* Let $`E`$ also satisfy (2.3) of version 1, and $`N_k\le n<N_{k+1}`$. Then $`\log R_E(n)\ge\log R_E(N_k)-2\log n-\log(1/c_E)`$, and $`N_k/n`$ is between $`(1+\theta)^{-1}-o(1)`$ and 1. If $`L_\nu(E)>2\varepsilon`$, then
$`\liminf_n\frac1n\log R_E(n)\ge(L_\nu(E)-2\varepsilon)/(1+\theta)`$. Let $`\varepsilon,\theta\to0`$ along a sequence, and let $`I`$ run through a sequence of intervals exhausting $`ℝ`$: since $`L_\nu>0`$ a.e.,
$`\liminf\frac1n\log R_E(n)\ge L_\nu(E)`$ for a.e. $`E`$.

*Step 6 (eigenfunctions).* Apply Lemma 8 with a Borel null set $`𝒩`$ which contains all $`E`$ for which (2.3) fails or $`\lim\frac1n\log R_E(n)=L_\nu(E)>0`$ fails. For a.e. $`t`$ the spectrum of $`H_t`$ is pure point and every eigenfunction is a
multiple of $`u_E`$, $`E\notin𝒩`$. By (2.4) $`\limsup\frac1n\log|(u_E(n),u_E(n+1))|\le-L_\nu(E)`$. On the other hand the determinant of the vectors $`\Psi_E(n)`$, $`(u_E(n+1),u_E(n))^T`$ is a constant $`\ne0`$, so
$`|(u_E(n),u_E(n+1))|\ge c/R_E(n)`$, and the $`\liminf`$ is $`\ge-L_\nu(E)`$. $`\square`$

### 2.3. The potential $`\lambda\mu^2`$

For this potential Section 9 of the paper proves, by the method of Simon and Zhu [SZ] and without barriers, $`\log R_E(n)\ge n\,e^{-(\log n)^{1-\kappa}}`$ for a.e. $`E`$, every $`\kappa<\frac14`$ and all large $`n`$. Here we show that $`\frac1n\log R_E(n)`$ has a positive limit for a.e. $`E`$.

**Lemma 2.3.** *Let $`\eta(n)=\mu^2(n)`$ and $`V=\lambda\mu^2`$. There is a shift-invariant measure $`\nu`$ (the image of the Mirsky measure [CS, (10)] under multiplication by $`\lambda`$) and an absolute constant $`C`$ with $`d_{TV}(P_{N,n},\nu_n)\le Cn/\log N`$ for $`2\le n\le N`$. So (F) holds.* (This is, up to the notation, (9.1) of the paper.)

*Proof.* For $`y\ge1`$ let $`\eta_y(n)=1`$ if $`p^2\nmid n`$ for all primes $`p\le y`$, and 0 otherwise. $`\eta_y`$ is periodic with period $`Q_y=\prod_{p\le y}p^2\le16^y`$. Let $`P^y_n`$ be the law of
$`(\eta_y(x+1),\dots,\eta_y(x+n))`$ for $`x`$ uniform modulo $`Q_y`$, and $`P_{N,n}`$ the law of $`(\eta(x+1),\dots,\eta(x+n))`$, $`x`$ uniform in $`\{0,\dots,N-1\}`$. The number of $`x<N`$ for which the two words
differ is at most $`n\sum_{y<p\le\sqrt{N+n}}(\frac{N+n}{p^2}+1)\le n(\frac{2N}y+\sqrt{2N})`$, because $`\sum_{p>y}p^{-2}\le1/y`$; and the law of $`x`$ mod $`Q_y`$, $`x`$ uniform in $`\{0,\dots,N-1\}`$, differs from the uniform law by at most $`Q_y/N`$ in total variation. So
```math
d_{TV}(P_{N,n},P_n^y)\le\frac{2n}y+2nN^{-1/2}+\frac{16^y}N\qquad(n\le N).
```
Letting $`N\to\infty`$ and then $`y\to\infty`$ we see that $`(P_{N,n})_N`$ is a Cauchy sequence; let $`\nu_n`$ be its limit. Then $`d_{TV}(P_n^y,\nu_n)\le2n/y`$, the $`\nu_n`$ are consistent and shift-invariant (limits of empirical distributions), and
$`d_{TV}(P_{N,n},\nu_n)\le\frac{4n}y+2nN^{-1/2}+\frac{16^y}N`$. Take $`y=\frac{\log N}{2\log16}`$ (if this is $`<1`$, the claim is trivial for $`C`$ large). $`\square`$

**Theorem 2.4 (exact exponential decay for $`\lambda\mu^2`$).** *Let $`\lambda\ne0`$, $`V=\lambda\mu^2`$, and let $`L=L_\nu`$ be the Lyapunov exponent for the measure $`\nu`$ of Lemma 2.3 ($`\lambda`$ times the Mirsky sequence). Then $`L(E)>0`$ and
$`\lim\frac1n\log R_E(n)=L(E)`$ for a.e. $`E`$; and for a.e. $`t\inℝ`$ the operator $`\Delta+\lambda\mu^2+t\langle\delta_1,\cdot\rangle\delta_1`$ has pure point spectrum, its eigenvalues are dense in $`[-2,2]`$, and every eigenfunction $`u`$ with
eigenvalue $`E`$ satisfies $`\lim\frac1n\log(u(n)^2+u(n+1)^2)^{1/2}=-L(E)<0`$.*

*Proof.* (P) holds by Lemma 11 of version 1 (Theorem 2 there), (F) by Lemma 2.3; the density of the eigenvalues was proved in version 1, Section 5. $`\square`$ (Theorem 3.3 will give a smaller exceptional set, with another proof.)

### 2.4. The potential $`\lambda\mu`$: what is missing (conditional theorem)

For $`V=\lambda\mu`$, $`\lambda\ne0`$, the condition (P) is known (version 1). Only (F) is not known. Let $`\nu`$ be the *Chowla measure*: the law of $`(\lambda\eta_n\epsilon_n)_{n\ge1}`$, where $`(\eta_n)`$ has the Mirsky law and the signs $`\epsilon_n`$ are
independent of it, independent of each other, and take the values $`\pm1`$ with probability $`\frac12`$.

**Theorem 2.5 (conditional).** *Let $`\lambda\neq0`$ and suppose that (F) holds for $`V=\lambda\mu`$ with the Chowla measure $`\nu`$. Then $`\lim\frac1n\log R_E(n)=L_\nu(E)>0`$ for a.e. $`E`$, and for a.e. $`t`$ the operator $`H_t`$ of
version 1 has pure point spectrum and all its eigenfunctions satisfy $`\lim\frac1n\log(u(n)^2+u(n+1)^2)^{1/2}=-L_\nu(E)<0`$.*

*Proof.* Theorem 2.2. $`\square`$

*Remark.* (F) for $`\lambda\mu`$ follows from the following quantitative form of Chowla's conjecture for very short tuples:

**(Ch)** *for every $`A>0`$ there is $`N_0`$ such that for $`N\ge N_0`$, $`n\le A\log\log N`$ and all disjoint $`T,T'\subset\{1,\dots,n\}`$, $`T\ne\emptyset`$:*
$`\bigl|\frac1N\sum_{0\le x<N}\prod_{i\in T}\mu(x+i)\prod_{i\in T'}\mu^2(x+i)\bigr|\le(\log N)^{-A}.`$

Indeed, let $`w\in\{-1,0,1\}^n`$ have support $`S`$, and let $`P_{N,n}`$ be the law of the words of $`\mu`$, $`P^{\eta}_{N,n}`$ that of the words of $`\mu^2`$. Then $`P_{N,n}(w)=2^{-|S|}\sum_{T\subset S}\prod_{i\in T}w_i\, \frac1N\sum_x1\{\eta(x+i)=1_S(i)\ \forall i\le n\}\prod_{i\in T}\mu(x+i)`$, and the indicator function is $`\sum_{S'\supset S}(-1)^{|S'\setminus S|}\prod_{i\in S'}\mu^2(x+i)`$. Hence
$`\sum_w|P_{N,n}(w)-2^{-|S|}P^\eta_{N,n}(1_S)|\le4^n\max|\dots|`$, where the maximum is over the sums in (Ch) with $`T\cup T'\subset\{1,\dots,n\}`$, $`T\ne\emptyset`$. For $`n\le C\log\log N+1`$ and large $`N`$ this is $`\le(\log N)^{2C-A}\to0`$ if $`A>2C`$; and
$`d_{TV}(P^\eta_{N,n},\eta\text{-marginal of }\nu_n)=O(n/\log N)`$ by Lemma 2.3. With $`A=2C+1`$ we see that (Ch) even implies $`d_{TV}(P_{N,n},\nu_n)=O(\log\log N/\log N)`$ for $`n=\lceil C\log\log N\rceil`$, for every $`C>0`$; this is used in Proposition 3.12(b).

*Chowla's conjecture* means in this text: $`\sum_{n\le N}\mu^{i_0}(n)\mu^{i_1}(n+a_1)\cdots\mu^{i_r}(n+a_r)=o(N)`$ for all $`r\ge0`$, $`1\le a_1<\dots<a_r`$ and all exponents $`i_0,\dots,i_r\in\{1,2\}`$ which are not all equal to 2 (El Abdalaoui, Kułaga-Przymus, Lemańczyk and de la Rue [ALR, (3), p. 3]).
By the identities above (for words of a fixed length $`n`$) and Lemma 2.3 this is equivalent to the statement that the Chowla measure (for $`\lambda=1`$ it is the relatively independent extension of the Mirsky measure in [ALR]) is the only limit measure of $`\lambda\mu`$, $`\lambda\ne0`$, in the sense of Section 3; see also [ALR, Remark 4.8]. The conjecture for the Liouville function implies it [ALR, Corollary 6.6].
For Proposition 3.12(a) the conjecture with logarithmic averages is sufficient: the Chowla measure is ergodic, because the Mirsky measure is [CS, Main Theorem] and the signs are independent, and by a result of Gomilko, Kwietniak and Lemańczyk [GKL, Corollary 2.2] it is then still a limit measure along a subsequence.

By Theorem 2.5, for $`\lambda\mu`$ and a.e. $`t`$ the passage from (1.1) to true exponential decay at all scales would follow from information on the frequencies of the sign patterns of $`\mu`$ of length $`O(\log\log N)`$ alone. (We do not claim that (F) is necessary.)

---

Next part: [`NOTE-EVERY-BOUNDARY-CONDITION-2.md`](NOTE-EVERY-BOUNDARY-CONDITION-2.md) (Section 3).
