*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-SMOOTH-DATA.md` = [S]: Theorem S2 with its comments and its proof in Section S.5, Sections S.0 and S.7, the literature, and a second reading of Sections S.2 and S.3; the other parts are the subject of the reports `AUDIT-SMOOTH-DATA-A.md` and `AUDIT-SMOOTH-DATA-B.md`. [K], [P] and [Q] are the audited versions of `../p130/NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (one file at that time), of `NOTE-INVARIANT-MEASURE.md` and of `../p130/ADDENDUM-NLS-CIRCLE-FOURIER-MULTIPLIERS.md`; they are taken as given. The suggestions E1 and E3 to E7 and the first optional remark in Section 2.2 are carried out in the published version; the second optional remark is not. The second proof in Section 4 and the construction in Section 7 are not repeated there, only named. E2 has become unnecessary: the sentence of [P, Section 5, item 2] which is criticized in Section 2.1 is corrected in the published version of that note. After this report another remark was made: the density of the measure which is constructed in [S] is not positive almost everywhere on $`𝒳`$, if $`r_0`$ is small. What Sections 2.1 and 12 say about this question (not known, open) belongs to the audited version; see Comment 2 after Theorem S2 in the published one. The programs are in `checks/smooth-data-c`. sha256 of the original report: a1ea6c48f732057c9e5290cf7202ce96e60761eb4ebface687c1dfc06a23d0b8.*

# Audit C of `NOTE-SMOOTH-DATA.md`: Theorem S2 with its comments, Sections S.0, S.5 and S.7, the literature, and a second reading of Sections S.2 and S.3

The sha256 values of the four files [S], [K], [P], [Q] are those of the versions which I was asked to read. Formulas (S.…) are those of [S], [P, …] those of [P], numbers without a letter those of [K]. The auditor is an AI system, as is the author of the text.

[K] and [P] were taken as given where nothing changes. The questions were: do their proofs go through with the variances $`\bar a_n=A\exp(-ℒ(\log\langle n\rangle))`$, and is the list of changes complete? All derivations below were done by hand, twice for S.5, before any other opinion was read (I have read none).

## 1. Result

**The part as a whole: VALID, given [K] and Section S.4.** I found no gap and no false statement in my part. The list of changes is complete, for [P] and for [K]. There are seven editorial suggestions (Section 2); none of them has a mathematical effect. No finding of the types "gap" or "invalid", and none that needs a correction of a proof.

"Given" means: Theorem S2 uses the construction in [K] with the changes in S.3 and S.4, through the properties (U1)–(U4) of [P] and through Theorem S1(ii). [K] was not audited here, S.4 is the subject of the reports of the two other auditors.

| Statement | Verdict |
|---|---|
| **Theorem S2 (a)** invariance on $`C^\infty(𝕋)`$ | VALID (given [K], S.4) |
| **Theorem S2 (b)** $`0\le h_A\le1+A^{10^{-7}}`$, total variation | VALID (given [K], S.4) |
| **Theorem S2 (c)** invariant tori, ergodic components | VALID (given [K], S.4) |
| **Theorem S2 (d)** Gaussian measure nearly invariant, uniformly in $`t`$ | VALID (given [K], S.4) |
| **Theorem S2**, the case $`M_\infty<\infty`$ with $`ℋ`$ | VALID (given [K], S.4) |
| **[P, Proposition 3.1] for the new variances** ((S.15), Case 1, Case 2, (S.16)) | VALID (given (U1)–(U4)); second derivation in Section 4 |
| [P, Section 2], (U1)–(U4), with (S.2) | VALID (given [K], Lemma S.2, S.4) |
| [P, Section 4] on $`C^\infty(𝕋)`$ | VALID |
| S.5, first paragraph (the space $`ℋ`$, Borel sets) | VALID |
| S.1: (S.3), Examples 1–3, support of $`\rho_A`$ | VALID |
| Comment 1 (as far as S2 is concerned) | VALID |
| Comment 2 | VALID (the support is now treated correctly) |
| Comment 3 | VALID |
| Comment 4 (used for Comment 6) | VALID |
| Comment 5 | VALID |
| **Comment 6 and its proof** | VALID |
| S.0 (summary) | VALID: every sentence is covered by a proof. Suggestion E6 |
| S.7, including the estimate for $`n=3`$ | VALID, and honest. Suggestion E1 |
| "What is due to others" | VALID: agrees with the sources. Suggestions E3, E7 |
| Second reading: **Lemma S.1** (a), (b), (c) | VALID |
| Second reading: **Lemma S.2** | VALID |
| Second reading: **Lemma S.3** | VALID |
| Second reading: (S.5)–(S.8), (S.10), (S.11), (R′) | VALID |

*Not checked:* [K] and [P] themselves; [Q] and Section S.6 (another auditor). Section S.4 (another auditor) I compared line by line with [K] for completeness and recomputed the numbers in it; I found no problem there, but this was not a full audit of S.4.

## 2. Findings

### 2.1 Two points of the earlier audits of [P]

1. *Support of $`\mu_A`$.* [P, Section 5, item 2] says that it is not known whether $`h_A>0`$ almost everywhere. This is false: $`h_A=0`$ outside $`𝒳`$. [S] does not repeat the error. Comment 2 and S.7, item 2 say correctly that $`h_A=0`$ almost everywhere outside $`𝒳`$, that the support is not the whole space, and that positivity *on* $`𝒳`$ is not known. I checked: $`𝒳\subset\{\|\varphi\|_{H^1}\le2r_0\}`$; the set $`\{\|\varphi\|_{H^1}>2r_0\}`$ is open and not empty in $`C^\infty(𝕋)`$, has positive $`\rho_A`$-measure and $`\mu_A`$-measure $`0`$; and $`\rho_A(𝒳^c)\le\rho_A(\|\varphi\|_{H^1}\ge r_0)\le C(f)A`$.
2. *The missing sentence in the proof of (c).* It is there now (S.5, paragraph on [P, Section 4]): if $`\varphi\in𝒳`$ lies on the torus, the torus lies in $`𝒳`$. The proof given is correct (Section 5 below).

### 2.2 Editorial suggestions

**E1. S.7, item 1 (seriousness: presentation only).** The sentence "Our result is one answer …" does not say how the result relates to the clause in Bourgain's text of 2002 which excludes "Kolmogorov–Arnold–Moser-type results" as known. Since $`\mu_A`$ can be chosen as an integral over KAM-type tori, a critical reader will ask. [P, Section 5, item 1] has such a remark, [S] has it only in the last two sentences of Comment 2. Suggested addition: "*Bourgain mentions measures which come from KAM-type results as known. By Theorem S2(c) $`\mu_A`$ can also be chosen as an integral over invariant tori of this type. As far as we know the new point is that these tori fill a set of almost full measure with respect to a Gaussian measure whose support is the whole space $`C^\infty(𝕋)`$, and that the integral over them can be taken such that it is absolutely continuous with respect to this Gaussian measure and close to it.*"

**E2. Comment 2 (presentation).** Add at the end of the parenthesis: "*This corrects [P, Section 5, item 2].*" Otherwise a reader who has both texts finds two different statements.

**E3. "What is due to others" (presentation).** M. Sy writes in the introduction of arXiv:1601.05055v2, p. 2: "Concerning the space C∞, an obstruction to the construction of an invariant Gaussian type measure is the non-existence of a conservation law compatible with the regularity of that space." This is exactly the difficulty which Theorem S2 has to overcome, and it should be quoted. Suggested addition: "*In Theorem S2 there is no such conservation law either; its place is taken by the quadratic form $`ℰ`$ of the Gaussian measure, which for the Galerkin systems is nearly constant for all times along most orbits, uniformly in the number of modes ([P, Proposition 3.1]).*" (For the infinite system $`ℰ=\infty`$ almost surely.) In the same paper Theorem 1.2 (p. 3) is the statement $`\mu(C^\infty(𝕋))=1`$; so after a reading of pp. 1–4 [S] could cite more than the abstract.

**E4. S.5, Case 2 (clarity).** For $`\varsigma_2=\varsigma_1`$ the case $`n_1=-n_2`$, $`\sigma_3=0`$ is possible. It is covered by the text, since only $`|D|\ge w_1^2`$ and $`A|\Psi|\le3𝖶(w_1)`$ are used; half a sentence would help the reader.

**E5. S.1 (consistency).** [S] has $`r_0\in(0,1)`$, [P, Section 4.1] has $`r_0\in(0,\frac12)`$. Take the second one.

**E6. S.0 (honesty of the summary).** The summary does not say that $`A`$ has to be small for Theorem S2 and that "$`1+o(1)`$" refers to $`A\to0`$; [P, Section 0] has the sentence "The data are small", and S.7, item 2 says very clearly how small they are. Suggested addition at the end of the second bullet in S.0: "*(for $`A\to0`$; the data are small, see S.7, item 2)*".

**E7. "What is due to others", or S.7, item 1 (attribution).** In the paper of 1998 which is quoted in [P, Section 1] Bourgain writes on p. 20, in connection with KAM tori for equations with a typical potential: "One of the applications of the present work we believe is to produce new examples of NLS in which (inf. dimensional) invariant tori fill a part of phase space of positive Gibbs measure, hence failing ergodicity properties." His example (3.9) has a typical multiplier as external parameter and a nonlinearity which is smoothed by a convolution with a function $`V`$ whose Fourier coefficients decay very rapidly. None of the four files quotes this passage. It is the closest anticipation of the structure of $`\mu_A`$ which I know, so it should be quoted. Suggested addition: "*In the same paper, p. 20, Bourgain expects examples of equations \"in which (inf. dimensional) invariant tori fill a part of phase space of positive Gibbs measure\"; he has in mind equations with a typical multiplier as external parameter and a smoothing nonlinearity. In (1.1) there is no external parameter and the nonlinearity is not smoothing. The Gaussian measures considered here are not the Gibbs measure: they are carried by smooth functions.*"

*Optional.* (i) S. Kuksin's text of 1998 continues after the sentence quoted in [P] with a related question, "is it true that high Sobolev norms of typical solutions for a non-integrable Hamiltonian PDE grow with time unboundedly" (Doc. Math. Extra Vol. ICM II, p. 823). For typical small data in the sense of $`\rho_A`$ Theorem S1(b) says that they do not grow; one could mention this. (ii) For the borderline $`\exp(-c(\log\langle n\rangle)^2)`$ in S.7, item 3: tori with actions $`\exp(-(\log|n|)^\sigma)`$, $`\sigma>2`$, are known for equations with a convolution potential as external parameter (H. Cong, arXiv:2103.14777v1; Y. Wu, arXiv:2512.16283v1; abstracts read only).

## 3. Line-by-line check of S.5

Notation: $`𝖶(w)=e^{ℒ(\log w)}`$, $`\epsilon=10^{-5}`$, $`\ell(w)=(1+\log w)^{\alpha_*}`$; $`C`$ depends on $`f,C_*,\alpha_*`$ only.

### 3.1 The space $`ℋ`$

$`ℋ`$ is separable and metrizable. The sets $`\{\|u-v_j\|_{H^{\sigma_k}}<q\}`$ ($`v_j`$ a countable dense set, $`\sigma_k\uparrow(M_\infty-1)/2`$, $`q`$ rational) generate its topology, and each of them is the intersection of $`ℋ`$ with a Borel set of $`H^1`$, because $`\|\cdot\|_{H^\sigma}`$ is a supremum of continuous functions on $`H^1`$. The inclusion $`ℋ\to H^1`$ is continuous since $`(M_\infty-1)/2>1`$. $`ℋ=\bigcap_k\{\|u\|_{H^{\sigma_k}}<\infty\}`$ is Borel in $`H^1`$. So the claim in [S] is correct, the passage between measures on $`H^1`$ with $`\mu(ℋ)=1`$ and measures on $`ℋ`$ loses nothing, and the suprema over Borel sets in (b), (d) are the same on both spaces.

### 3.2 [P, Proposition 3.1] with $`ℰ(u)=A^{-1}\sum𝖶(\langle n\rangle)|u_n|^2`$

* *Part (i).* Only $`a_j/\bar a_j=s_j\le A^{-\epsilon}\langle j\rangle^{0.1}`$ occurs. $`\langle j\rangle\le Y_{\nu(j)}`$ gives $`2^{-0.7m_{\nu(j)}}\le2^{-0.6m_0}\langle j\rangle^{-q/30}`$; the sum over $`j`$ is $`\le CA^{-\epsilon}A^{0.6}\le A^{1/2}`$. Unchanged.
* *(S.15).* $`|X_{𝔫}|\le6(s_n\bar a_n)^{1/2}\le6A^{(1-\epsilon)/2}\langle n\rangle^{1/20}𝖶^{-1/2}`$ by (S.11). $`\{ℰ,X^\lambda\}=-\mathrm i\Psi(\lambda)X^\lambda`$ is linear in the weights. Correct. Since $`𝖶\ge w^{M_0}`$, $`\sum_{𝔫}|X_{𝔫}|\le CA^{(1-\epsilon)/2}`$.
* *[P, (2.3)]*, the only input on the generating functions, I verified again in [K, Section 3.4]: $`|\widetilde F_{(1)}|\le|\widetilde P_{\rm red}|/|D|`$; in a sweep $`|\widetilde F_j(\lambda)|\le2a\rho_\infty^{2-|\lambda|}/|D(\lambda)|`$ by step (1) with $`𝔴=1`$, and the sets $`𝒮_j=\{N_j\le w_1(k)<2N_j\}`$ of one sweep are disjoint; there are $`p=4q`$ sweeps. Nothing here contains $`\bar a_n`$.
* *Case 1.* $`|D|\ge1`$, $`A|\Psi|\le r𝖶(w_1)`$. The product with $`|X_{𝔫_1}X_{𝔫_2}X_{𝔫_3}|`$ is as displayed. $`\log\frac{𝖶(w_1)}{𝖶(w_2)}\le C_*\ell(w_1)\log r\le\log w_1+C(\log r)^{1/(1-\alpha_*)}+C\le\log w_1+Cr`$ (Young; here $`\alpha_*<1`$ is used). $`𝖶(w_3)^{-1/2}\le(8r)^{M_0/2}w_1^{-M_0/4}`$. Exponent of $`w_1`$: $`\frac3{20}+\frac12-\frac{M_0}4\le1-\frac{M_0}4`$. At most $`6w_1`$ letters $`𝔫_3`$; the mode $`n_2`$ is determined by the momentum. Correct.
* *Case 2.* $`w_1\ge64r^2\ge1024`$, $`|\sigma_3|\le rw_3\le\frac18w_1^{1/2}\le\frac1{256}w_1`$, $`\sum_{i\ge3}n_i^2\le\frac1{256}w_1`$, $`w_2\ge\frac12w_1`$. $`r𝖶(w_3)\le r(8rw_1^{1/2})^{-M_0}𝖶(w_1)\le𝖶(w_1)/w_1`$ (this needs only $`M_0\ge2`$).
  - *$`\varsigma_2=-\varsigma_1`$.* $`\sigma_3\ne0`$, otherwise $`𝔫_1,𝔫_2`$ are conjugate. $`n_1=-n_2`$ is impossible, since it would give $`|\sigma_3|=2w_1`$; in particular $`n_1,n_2`$ have the same sign. Equal moduli therefore do not occur here. $`|D|\ge|\sigma_3|(2w_1-|\sigma_3|)-\frac1{256}w_1\ge|\sigma_3|w_1`$. $`0\le w_1-w_2\le|\sigma_3|`$, and the integral formula holds because $`𝖶`$ is locally Lipschitz; the integrand is $`\le𝖶(w_1)C_*\ell(w_1)/w_2`$. As $`|\sigma_3|\ge1`$, the term $`r𝖶(w_3)`$ is absorbed. Correct.
  - *$`\varsigma_2=\varsigma_1`$.* $`n_1=n_2`$ is impossible ($`|\sigma_3|=2w_1`$); $`n_1=-n_2`$ with $`\sigma_3=0`$ is possible. $`|D|\ge n_1^2+n_2^2-\frac1{256}w_1\ge w_1^2`$, $`A|\Psi|\le3𝖶(w_1)`$ by monotonicity. Correct.
  - *(S.16)* follows in both cases. $`\log\frac{w_1}{w_2}\le\frac{2|\sigma_3|}{w_1}\le\frac14w_1^{-1/2}`$ and (S.5) give $`𝖶(w_1)/𝖶(w_2)\le\exp(\frac14C_*\ell(w_1)w_1^{-1/2})\le C`$.
  - *Exponent.* $`(w_1w_2)^{1/20}\le w_1^{1/10}`$; $`w_1^{-2+1/10}\ell(w_1)\le Cw_1^{-9/5}`$, summable over $`n_1`$. Positions, sign of $`𝔫_2`$, the $`r-2`$ other letters: $`Cr^2A^{-\epsilon}(CA^{(1-\epsilon)/2})^{r-2}`$. Correct.
* *Sum over $`r`$.* The factor $`C_1^r`$, the powers of $`r`$ and the $`C^r`$ of Case 1 are absorbed by $`(CA^{(1-\epsilon)/2})^{r-3}`$ for small $`A`$. The terms $`r=4`$ are $`A^{\frac12-\frac32\epsilon+\frac12(1-\epsilon)}=A^{1-2\epsilon}`$ and $`A^{-\epsilon+1-\epsilon}=A^{1-2\epsilon}`$. With the factor $`1+4q`$ the sum is $`\le CA^{1-2\epsilon}\le A^{1/2}`$.

So $`\rho_{A,N}(E_N)\ge1-2A^{\epsilon/2}`$ for all $`N`$, with $`A_3=A_3(f,C_*,\alpha_*)`$.

### 3.3 [P, Section 4] on $`C^\infty(𝕋)`$

The variances enter only through $`\int\|u\|^2_{H^1}d\rho_A=\sum\langle n\rangle^2\bar a_n\le CA`$, through $`\rho_A(ℋ)=1`$, through the density of $`\rho_{A,N}`$, and through Proposition 3.1. I checked with $`\delta=4A^{1/2}`$, $`\epsilon/2=5\cdot10^{-6}`$:

* $`\int\chi_Nd\rho\ge1-3A^{\epsilon/2}`$; Liouville and $`|ℰ\circ\Phi^N_t-ℰ|\le\delta`$ on $`E_N`$ give (4.2).
* $`L^1(\rho)`$ is separable, so the weak-$`*`$ limits exist. $`\chi=0`$ for $`\|u\|_{H^1}>\frac12r_0`$, so only initial values in $`ℬ`$ matter, where (4.1) holds; a weak-$`*`$ convergent bounded sequence times an $`L^1`$-convergent one converges. (4.4) for bounded continuous $`\psi\ge0`$, then closed sets, then Borel sets (inner regularity). Correct.
* Mean over the time: $`(t,u)\mapsto\psi(\Phi_tu)`$ is jointly measurable on $`ℝ\times𝒳`$; the error is $`\le2|\tau|\sup|\psi|/T`$; the limit may be taken for bounded Borel $`\psi`$, since $`\psi,\psi\circ\Phi_\tau\in L^1(\rho)`$. So $`\mu_\infty`$ is invariant and carried by $`𝒳`$. As $`\rho(ℋ)=1`$ and $`𝒳\capℋ`$ is invariant (persistence of regularity for every $`\sigma\ge1`$), it is an invariant measure on $`𝒳\cap C^\infty(𝕋)`$.
* $`h/\kappa\le e^\delta/(1-3A^{\epsilon/2})\le1+4A^{\epsilon/2}`$, total variation $`\le4A^{\epsilon/2}\le A^{10^{-7}}`$.
* (d): $`\rho(ℬ\cap\Phi_t^{-1}B)\le e^\delta\rho(B)+3A^{\epsilon/2}`$, and the lower bound by the complement; both are uniform in $`t`$ because (4.4) is. It also follows from (a), (b) alone, up to the term $`CA`$: $`\mu(ℬ\cap\Phi_t^{-1}B)`$ differs from $`\mu(\Phi_t^{-1}B)=\mu(B)`$ by at most $`\mu(ℬ^c)\le CA`$, so the difference in (d) is at most $`2\sup_B|\mu(B)-\rho(B)|+CA`$.
* For $`M_\infty<\infty`$ everything is the same with $`ℋ`$.

### 3.4 Constants, hypotheses, quoted theorems

* *Order of the constants.* $`r_0(f)`$, $`C_1(f)`$ and $`C=C(C_*,\alpha_*)`$ are fixed first, then $`A_3`$, then $`A_2`$. They do not depend on $`N`$, on $`A`$, on the sequence $`(s_n)`$, on the angles, or on $`ℒ`$ except through $`C_*,\alpha_*`$. The limits are taken in the order $`N\to\infty`$ (fixed $`A`$), then $`T\to\infty`$; all bounds are uniform in both.
* *Quoted theorems.* Liouville (the Galerkin systems are Hamiltonian in $`ℂ^{ℤ_N}`$ and their flow is global), Kronecker and unique ergodicity (only (1.3) is needed), weak-$`*`$ compactness ($`L^1(\rho)`$ separable), the law of large numbers, Young's inequality ($`\alpha_*<1`$): the hypotheses are satisfied at each place.
* I found no sentence which is stronger than what is proved, and no hypothesis which is used without being stated.

## 4. A second derivation of the critical step

This is an independent proof of [P, (3.3)] for the new weights. It uses no lower bound for the divisor except $`|D|\ge1`$, and no distinction by the size of $`w_3`$.

**(T)** *For every monomial with (2.1), $`k(\lambda)\ne0`$, $`D(\lambda)\ne0`$ (reduced letters $`𝔫_1,𝔫_2,\dots`$ as in [P], $`\ell_1=(1+\log w_1)^{\alpha_*}`$)*

```math
\frac{A|\Psi(\lambda)|}{|D(\lambda)|}\le2C_*\,r^2\,\ell_1\,w_3^2\,\frac{𝖶(w_1)}{w_1^2}+r\,𝖶(w_3).
```

*Proof.* Let $`G(x)=𝖶(x^{1/2})`$, $`x\ge1`$. Then $`G'(x)=𝖶(x^{1/2})ℒ'(\frac12\log x)/(2x)`$ almost everywhere. As $`ℒ'\ge2`$, $`𝖶(w)/w^2`$ is nondecreasing; so $`0\le G'\le g:=\frac12C_*\ell_1𝖶(w_1)/w_1^2`$ on $`[1,w_1^2]`$.

*Let $`\varsigma_2=-\varsigma_1`$.* Then $`D=\pm(n_1^2-n_2^2)+\sum_{i\ge3}\varsigma_in_i^2`$, hence $`|n_1^2-n_2^2|\le|D|+rw_3^2`$ and
```math
|𝖶(w_1)-𝖶(w_2)|=G(w_1^2)-G(w_2^2)\le g\,(w_1^2-w_2^2)\le g\,(|D|+rw_3^2).
```
So $`A|\Psi|\le g(|D|+rw_3^2)+r𝖶(w_3)`$. We divide by $`|D|\ge1`$ and use $`1+rw_3^2\le2rw_3^2`$.

*Let $`\varsigma_2=\varsigma_1`$.* If $`rw_3^2\le\frac12w_1^2`$, then $`|D|\ge\frac12w_1^2`$ and $`A|\Psi|\le2𝖶(w_1)+r𝖶(w_3)`$, so the quotient is at most $`4𝖶(w_1)/w_1^2+r𝖶(w_3)`$. If $`rw_3^2>\frac12w_1^2`$, then $`A|\Psi|/|D|\le r𝖶(w_1)\le2r^2w_3^2𝖶(w_1)/w_1^2`$. In both cases this is at most the right side of (T), because $`C_*\ge M_0\ge2`$. ∎

*Conclusion.* By (S.12) with $`n=n_1`$, $`c=n_2`$ and the other reduced letters as $`o_i`$ (there are at least two, their moduli are $`\le|n_2|`$, and $`|n_1|\le|n_2|+\sum_{i\ge3}|n_i|`$ is the conservation of momentum) we have $`(𝖶(w_1)/𝖶(w_2))^{1/2}\le C^rw_3^{M_0/8}`$. By (S.15) $`|X_{𝔫_1}X_{𝔫_2}X_{𝔫_3}|\le216A^{\frac32(1-\epsilon)}w_1^{3/20}(𝖶(w_1)𝖶(w_2)𝖶(w_3))^{-1/2}`$. So the two terms of (T), divided by $`A`$ and multiplied by this product, are at most

```math
C^rA^{\frac12-\frac32\epsilon}\,\ell_1w_1^{-\frac{37}{20}}\,w_3^{2+\frac{M_0}8-\frac{M_0}2}\le C^rA^{\frac12-\frac32\epsilon}\,w_1^{-9/5}\,w_3^{2-\frac38M_0}\qquad\text{and}\qquad216\,r\,A^{\frac12-\frac32\epsilon}\,w_1^{\frac3{20}-\frac{M_0}2},
```

the second one because $`𝖶(w_3)\le𝖶(w_2)`$. The first bound is summable over $`n_1`$ and $`n_3`$, the second one over $`n_1`$ with at most $`6w_1`$ letters $`𝔫_3`$. The mode $`n_2`$ is determined, the $`r-3`$ other letters give $`(CA^{(1-\epsilon)/2})^{r-3}`$. The sum over $`r\ge4`$, with the factor $`C_1^r`$ and the positions, is at most $`CA^{\frac12-\frac32\epsilon+\frac12(1-\epsilon)}=CA^{1-2\epsilon}`$. This is (3.3). ∎

So the critical step is confirmed in a second way. The reason why it works for the new weights: $`𝖶(\sqrt x)`$ has a derivative of size $`𝖶(w)/w^2`$ up to the factor $`\ell`$, which grows more slowly than every power.

## 5. Statement (c) of Theorem S2

* *Good data.* $`𝒯_*`$ (the points of $`𝒳\capℋ`$ which lie on a torus as in (c)) is the projection of a Borel subset of the Polish space $`ℋ\timesℝ^{ℤ}\times C(𝕋^{ℤ},ℋ)\times𝕋^{ℤ}`$: non-resonance is a $`G_\delta`$ condition; so is injectivity (countably many open conditions $`𝒦(F_1)\cap𝒦(F_2)=\emptyset`$ for disjoint compact sets of a countable family); "solution for every $`\theta`$" and $`\varphi=𝒦(𝗑)`$ are closed conditions. For $`M_\infty=\infty`$ the third factor is $`C(𝕋^{ℤ},C^\infty(𝕋))`$, which is Polish. So $`𝒯_*`$ is analytic, hence measurable for every completed Borel measure.
* *Invariance and mass.* $`𝒯_*`$ is invariant. By Theorem S1(ii), which holds for *every* $`A\le A_1`$ and not only for a sequence, $`\rho_A(𝒯_*)\ge1-A^{10^{-6}}-CA`$.
* *"Can be chosen".* $`\mu_*=\mu(\cdot\cap𝒯_*)/\mu(𝒯_*)`$ is invariant; its density is $`\le(1+4A^{\epsilon/2})/(1-2A^{10^{-6}})\le1+3A^{10^{-6}}`$ (note $`\epsilon/2=5\cdot10^{-6}>10^{-6}`$); so (a), (b), (d) hold for it as well.
* *Torus in $`𝒳`$.* $`t\mapsto𝒦(𝗑+t\widehat\omega)`$ is a solution in $`C(ℝ,H^1)`$ through $`\varphi=𝒦(𝗑)`$, so it is $`\Phi_t\varphi`$ by uniqueness; it meets $`ℬ`$; so $`𝒦(𝕋^{ℤ})\capℬ`$ is a non-empty relatively open subset of the torus. By (1.3) and Kronecker every orbit on the torus is dense in it and meets this set. Hence the torus lies in $`𝒳`$, and $`\Phi_t\circ𝒦=𝒦(\cdot+t\widehat\omega)`$. Correct.
* *Ergodic decomposition.* The linear flow is uniquely ergodic by (1.3). So $`m_\varphi=𝒦_*(\text{Haar})`$ is invariant and ergodic and is determined by the time averages of bounded continuous functions along the orbit of $`\varphi`$; hence it does not depend on the choice of $`𝒦`$, and $`\varphi\mapsto m_\varphi`$ is measurable as a limit of measurable maps. Invariance of $`\mu_*`$ and dominated convergence give $`\mu_*=\int m_\varphi\,d\mu_*(\varphi)`$. $`\mu_*`$ is not ergodic, because every single torus has $`\rho_A`$-measure $`0`$.

## 6. The comments and S.0, S.7

*Comment 2.* All assertions are correct. The mass is constant on a torus because it is constant on a dense orbit; under $`\rho_A`$ it has a continuous distribution, since $`|\varphi_0|^2`$ has a density and is independent of the rest.

*Comment 3.* The law of large numbers for the independent variables $`|\gamma_n|^2`$ with mean $`1`$. The limit is $`A`$ for $`\rho_A`$-almost all, hence for $`\mu_A`$-almost all $`\varphi`$. So the measures for different $`A\in(0,A_2]`$ (with one fixed $`ℒ`$) are carried by disjoint Borel sets.

*Comment 5.* $`ℒ(t)\le C_*(1+t)^{1+\alpha_*}`$ by (S.1). $`|\gamma_n|\ge1`$ infinitely often, so $`|\varphi_n|\ge A^{1/2}\exp(-\frac12C_*(1+\log\langle n\rangle)^{1+\alpha_*})`$ infinitely often, which excludes every Gevrey class. The list of the places where $`\alpha_*<1`$ is used is right: Lemma S.3, Case 1 (Young's inequality in both), and the third inequality in Lemma S.1(a) (constant of Lemma 5.3). ($`\frac1{1+\alpha_*}>\frac12`$ in the proof of Lemma S.1(a) is only a convenience.)

*Comment 6.*
* $`\widetilde{ℒ}`$ is convex (slope $`M_0`$ on $`[0,t_0]`$, then $`ℒ'\ge M_0`$, nondecreasing) and satisfies (S.1) if $`C_*\ge M_0`$. $`ℒ-\widetilde{ℒ}`$ is constant for $`t\ge t_0`$ and bounded as stated. So $`c_1\bar a_n\le b_n\le c_2\bar a_n`$.
* *Theorem S1 for* $`b_n`$ follows from Comment 4. I checked that Lemma 13.1 holds for $`s_n'=s_nb_n/\bar a_n`$ with other constants: $`𝐏(s_n'<x)\le x/c_1`$, $`𝐏(s_n'>y)\le e^{1-y/(2c_2)}`$, $`𝐄 s_n'\le2c_2`$, and the $`s_n'`$ are independent.
* *Theorem S2 for $`b_n`$.* $`a_n=s_nb_n`$, $`ℰ=\sum|u_n|^2/b_n`$. Part (i) uses $`a_j/b_j=s_j\le s_j'/c_1`$. In part (ii) $`𝖶=e^{ℒ(\log w)}`$ is nondecreasing, because a convex $`ℒ\ge0`$ with $`ℒ(0)=0`$ has $`ℒ'\ge0`$, and it is comparable with $`\widetilde{𝖶}`$. Case 1 uses the upper bound of $`ℒ'`$ for $`𝖶(w_1)/𝖶(w_2)`$ and comparability for $`𝖶(w_3)^{-1/2}\le Cw_3^{-M_0/2}`$. In Case 2 $`r𝖶(w_3)\le Cr\widetilde{𝖶}(w_3)\le C'𝖶(w_1)/w_1`$, and the difference $`𝖶(w_1)-𝖶(w_2)`$ and the quotient $`𝖶(w_1)/𝖶(w_2)`$ need only $`0\leℒ'(t)\le C_*(1+t)^{\alpha_*}`$ for all $`t`$. Correct.
* So the final statement of Comment 6 (all convex $`ℒ\ge0`$ with $`ℒ(0)=0`$, $`ℒ'\to\infty`$, $`ℒ'\le C_*(1+t)^{\alpha_*}`$, $`\alpha_*<1`$) is proved, with $`A_2`$ depending on $`f`$ and $`ℒ`$.

*S.0.* Every sentence is covered. The claim "equal to $`A\langle n\rangle^{-M}`$ for $`|n|\le N`$ with bounds for $`A`$ which do not depend on $`N`$" is right: take $`ℒ'(t)=M+(t-\log N)_+^{1/2}`$, $`C_*=M+1`$, $`\alpha_*=\frac12`$. The two Gaussian measures are then mutually singular, so "not in total variation" is right, too.

*S.7.* Items 1, 3, 4 say what is proved and not more. *Item 2, the estimate for $`n=3`$.* The equation for $`u_3`$ contains $`bu_1^2\bar u_{-1}`$, $`b=f'(0)`$, with the divisor $`1+1-1-9=-8`$; this gives $`|u_3|^2`$ an oscillation of amplitude $`\frac14|b||u_1|^2|u_{-1}||u_3|`$. A rigorous version from (a)–(c) of Theorem S1: let $`c`$ be the Fourier coefficient of $`𝒦_3`$ for the character of $`2\theta_1-\theta_{-1}`$. As $`|g_3|\le A^{1/2}`$, $`|c|\le v_3^{1/2}A^{1/2}`$. The equation gives $`(2\widehat\omega_1-\widehat\omega_{-1}-9)\,c=`$ the same coefficient of $`(f(|u|^2)u)_3`$; the factor is $`-8+o(1)`$ by (c), and the right side is $`bv_1v_{-1}^{1/2}(1+O(A^{1/2}))`$ plus terms which are smaller by a power of $`A`$ or contain $`v_3^{1/2}A`$. For typical data $`v_{\pm1}\sim A`$, $`v_3\sim\bar a_3`$. So $`|b|A^{3/2}\le C\bar a_3^{1/2}A^{1/2}`$, i.e. $`A\le C(f)\exp(-ℒ(\log3))\le C(f)3^{-10^{15}}`$. The sentence in [S] is correct, and it is good that it is there.

## 7. An independent check with exactly invariant measures of the Galerkin systems

*This compares the truncated Gaussian measures with exactly invariant measures. It uses only Proposition 3.1, Liouville's theorem and (4.1), and no mean over the time.*

Let $`\delta=4A^{1/2}`$, $`ℰ^+(u)=\sup_tℰ(\Phi_t^Nu)`$, $`ℰ^-(u)=\inf_tℰ(\Phi^N_tu)`$ and
```math
G_N=\bigl\{u\inℂ^{ℤ_N}:\ ℰ^+(u)-ℰ^-(u)\le2\delta,\ \sup_t\|\Phi_t^Nu\|_{H^1}\le\tfrac12r_0\bigr\}.
```
$`G_N`$ is closed and invariant. It contains $`E_N\cap\{\|u\|_{H^1}\le\frac14r_0\}`$, because the argument with the conservation laws in [P, Section 4.1] is true for every smaller radius, too: $`\|u(0)\|_{H^1}\le\frac14r_0`$ implies $`\sup_t\|\Phi_t^Nu(0)\|_{H^1}\le\frac12r_0`$. So $`\rho_{A,N}(G_N)\ge1-3A^{\epsilon/2}`$. Put
```math
\nu_N=\frac1{c_NZ_N}\,𝟏_{G_N}e^{-ℰ^+(u)}du,\qquad c_N=\frac1{Z_N}\int_{G_N}e^{-ℰ^+}du .
```
$`G_N`$ and $`ℰ^+`$ are invariant under $`\Phi_t^N`$, $`du`$ too; so $`\nu_N`$ is exactly invariant. On $`G_N`$ we have $`ℰ\leℰ^+\leℰ+2\delta`$. Hence $`c_N\ge e^{-2\delta}(1-3A^{\epsilon/2})`$, and

```math
0\le h_N:=\frac{d\nu_N}{d\rho_{A,N}}=\frac{𝟏_{G_N}e^{ℰ-ℰ^+}}{c_N}\le\frac{e^{2\delta}}{1-3A^{\epsilon/2}}\le1+4A^{\epsilon/2}\qquad\text{for all }N.
```

Let $`h`$ be a weak-$`*`$ limit of $`h_N\circ\Pi_N`$ in $`L^\infty(\rho_A)`$. Then $`0\le h\le1+4A^{\epsilon/2}`$, $`\int h\,d\rho_A=1`$, and $`h=0`$ for $`\|u\|_{H^1}>\frac12r_0`$. For bounded continuous $`\psi`$ on $`H^1`$ the invariance of $`\nu_N`$ reads $`\int h_N(\Pi_Nu)\psi(\Phi_t^N\Pi_Nu)d\rho_A=\int h_N(\Pi_Nu)\psi(\Pi_Nu)d\rho_A`$, and by (4.1) the limit is $`\int h\,\psi\circ\Phi_t\,d\rho_A=\int h\,\psi\,d\rho_A`$. So $`h\rho_A`$ is an invariant probability measure on $`𝒳\cap C^\infty(𝕋)`$ with (a), (b), and it is carried by $`\{\|u\|_{H^1}\le\frac12r_0\}\subsetℬ`$. (d) follows: $`|\rho_A(ℬ\cap\Phi_t^{-1}B)-\rho_A(B)|\le2\cdot4A^{\epsilon/2}`$. This confirms (a), (b), (d) by a different route from Proposition 3.1 on.

## 8. Second reading: S.2 and S.3

*(S.5)–(S.8)* are correct. ($`ℒ(t)\le C_*t(1+t)^{\alpha_*}`$; $`\Gamma`$ is the inverse of a convex function, so it is concave.)

*Lemma S.1.* (a) $`n\le1000.5\log m_n`$, $`2^n\le m_n^{693.5}`$; $`K_{n+1}`$ grows like $`\exp(c\,m_{n+1}^{1/2})`$ at least, which beats $`2^7m_{n+1}^{695}`$; $`𝖬_n\log_2(𝖬_n/\delta_n)\le C(1+m_n)^{\alpha_*}(1+\log m_n)\le10^{-5}m_n`$ for $`m_0`$ large. (b) $`y+m_0+4=0.99m_n+0.01m_0+1`$ for $`y>0`$, and $`m_n\le m_0+3.04`$ for $`y=0`$; then $`\frac12\Gamma(x)\le\Gamma(\frac12x)`$ and subadditivity. (c) $`y\ge\frac34m_{n+1}`$ gives $`\Gamma(m_{n+1})<20`$; $`y<\frac34m_{n+1}`$ gives $`m_n<4.14m_0+15.7`$. Correct.

*Lemma S.3.* $`c\ne0`$ if $`w>w'`$; $`w-w'\le(r-2)\max|o_i|`$, $`w\le(r-1)w'`$. The three cases ($`o\le w^{1/2}`$ with $`w'\ge\frac12w`$ or not; $`o>w^{1/2}`$) are complete and correct; Young's inequality with $`\eta=M_0/(8C_*)`$ gives exactly the coefficient $`\frac{M_0}4`$ of $`\log o`$ in (S.12).

*Lemma S.2.* The modes satisfy the hypotheses of Lemma S.3 by momentum and the choice of $`𝔠`$. $`\frac12M'-\frac18M_0=\frac38M_0-0.05\ge\frac14M_0`$. The factor $`\langle d\rangle^{-10}`$ and, for bad $`\lambda`$, the additional factor $`\langle n\rangle^{-1}`$ are paid from the exponent $`\frac14M_0`$. Part (B) and the bound for $`\theta_*`$ use only $`𝔻^{(6)}\subset𝔻_{M',3\varpi}`$. Correct.

*(S.10), (S.11), (R′), the Polish space, Theorem S1(i) as the case* $`s_n=1`$: correct.

## 9. Completeness of the list of changes

I went through every line of [K] and [P] in which $`M`$, $`a_j`$, $`\bar a_j`$, $`K_n`$, $`𝗐_n`$ occur, and looked up where [S] treats it. Nothing is missing.

*[P].*

| Place in [P] | What is used | Treated in [S] |
|---|---|---|
| (1.2), $`ℋ`$ | $`\bar a_n`$ | (S.2)–(S.4), S.5 first paragraph |
| (U1), (2.2) | $`s_n`$, $`a_n`$ | (S.11), S.3 |
| (U2), (2.3), $`𝔻^{(5)},𝔻^{(6)}`$ | (2.3) has no $`a_n`$ | Lemma S.2 |
| (U3), (U4) | [K, Sections 5–10] | S.4 |
| $`ℰ`$, $`\rho_{A,N}`$, $`Z_N`$ | $`\bar a_n`$ | definition of $`ℰ`$ in S.5 |
| (3.2) | $`a_j/\bar a_j=s_j`$ | "nothing changes": right |
| $`\Psi`$, (3.4), (3.5) | $`\bar a_n`$ | (S.15) |
| Case 1 | $`w_1\le rw_2`$, power law | S.5, Case 1 |
| Case 2, (3.6) | $`w_1^M-w_2^M`$, $`w_2\ge\frac12w_1`$ | S.5, Case 2, (S.16) |
| Section 4.2 | $`\int\Vert u\Vert _{H^1}^2d\rho`$ | S.5, last paragraph |
| Section 4.4, (c) | $`\sigma<\frac{M-1}2`$, [K, Theorem 2] | S.5, last paragraph, Theorem S1(ii) |
| Remarks 1, 2, 5 | finite order | Comments 2, 5 |

*[K].* Sections 2–4: no $`a_n`$; Lemma 3.6 with $`M'=M_0-0.1`$ and $`M'=\frac12M_0`$; Lemma 4.6(b) with the explicit constant (S.13). 5.1: $`K_n`$, (5.2). 5.2: $`𝒜_n`$, $`\Lambda_n^{\rm c}`$, (5.3), (5.5). 5.3: $`a_j^\pm`$, $`𝗆(v)`$, (5.6)–(5.8), Lemma 5.1. 5.4: Lemmas 5.2, 5.3. 5.5: (5.11), (5.12), Lemmas 5.4, 5.5. 6.1: only $`v_j\in(\frac14a_j,2a_j)`$. 6.2: Lemma 6.2(a), (b). 6.3: (6.8), Lemma 6.3(a), (b), (c). 6.4: nothing. 6.5: Lemma 5.3, (13.7), $`𝔲_h\le2^{-1.2m_n}`$. 7: $`𝒜_n=\{\langle j\rangle<𝗐_n\}`$, (6.8), case (3), (5.6). 8: (8.1), $`\delta_nK_{n+1}\ge m_{n+1}`$, Lemma 8.3. 9: (13.7), $`\sum_{S_n}𝔲_l`$, $`|m|`$, all modes become active, Proposition 9.5(b), (c), Lemma 9.6. 10: (10.1), the areas of the annuli, $`K_{n+1},𝗐_n\to\infty`$, (S.10). 13.1: the third property in (13.4), the Polish space. 13.2: exactly the two places named in S.3. All of these are treated in S.3 or S.4, or named there as places where only the definition of $`\Lambda_n^{\rm c}`$, (5.3), (5.5), (5.6) and $`v_j\in(\frac14a_j,2a_j)`$ are used.

## 10. Numerical tests (evidence, not proof)

* *Case 2, (S.16), (T).* 8240 reduced monomials for each of 10 functions $`ℒ`$ (slopes from $`2`$ to $`10^{15}`$, $`\alpha_*`$ up to $`0.95`$), exact integers $`D`$, 60 digits: all inequalities of Section 3.2 hold, about 160 examples with $`n_1=-n_2`$, equal signs, are included.
* *Lemma S.1(b), (c)* for 24 random convex piecewise linear $`ℒ`$, 18384 pairs $`(ℒ,n)`$, and *(S.12)* for 240000 random tuples: no violation.
* *The quartic part of (3.4)*, $`\sum|\Psi|/|D|\prod𝖶^{-1/2}`$ over $`|n_i|\le N`$, slope $`4+(1+t)^{1/2}`$: $`182.5,\,192.3,\,197.0,\,199.4,\,200.6,\,201.2`$ for $`N=16,32,\dots,512`$; the differences are halved each time. With $`\sum𝖶(w_i)`$ in place of $`|\Psi|`$ the sum grows by about $`37`$ for each doubling of $`N`$ (a logarithmic divergence). So the cancellation is needed, and it is there.
* *Galerkin systems* for $`f(y)=y+y^2`$, $`ℒ'(t)=4+(1+t)^{1/2}`$, the same random data for $`N=8,16,32`$: $`\sup_t|ℰ(u(t))-ℰ(u(0))|`$ is of the order $`A`$ and does not depend on $`N`$ (medians for $`A=0.01`$, $`t\le20/A`$: $`19.5A,19.6A,20.0A`$), while $`\sup_t\sum_n\bigl||u_n(t)|^2-|u_n(0)|^2\bigr|/\bar a_n`$ grows with $`N`$ ($`49A,53A,57A`$).
* *Long times* ($`N=8`$, four samples, $`A=0.01`$, $`t\le10^6=100/A^2`$): $`\sup_t|ℰ(u(t))-ℰ(u(0))|=17A,\,50A,\,49A,\,133A`$; for $`t\le20/A`$ the values are $`15A,\,28A,\,42A,\,126A`$. Third sample with $`A=0.003`$, $`t\le2\cdot10^6`$: $`49A`$. So there is a slow increase in some samples, but the size stays of the order $`A`$. (Second sample with half the step size, compared for $`t\le5\cdot10^5`$: the same values.)
* *The mechanism.* Let $`ℰ_4=\frac12\mathrm{Re}\,\sum\frac{\Psi}{D}u_au_b\bar u_c\bar u_d`$ (the correction from the first transformation, $`b=1`$). For times of order $`1`$ $`\sup_t|\Delta(ℰ+ℰ_4)|`$ is of the order $`A^2`$, uniformly in $`N=8,16,32`$. For the cubic equation this remains so for long times (second sample, $`t\le10^6`$: $`44A^2`$). For $`f(y)=y+y^2`$ there is in addition a slow part of the order $`A`$. It comes from resonant terms of higher degree, whose divisors are only differences of the squared amplitudes. I identified two of them: $`(-3,0,0;-2,-2,1)`$ in the third sample, with the divisor $`|u_{-3}|^2+2|u_0|^2-2|u_{-2}|^2-|u_1|^2\approx0.008A`$, and $`(-2,0,0,0;-1,-1,-1,1)`$ in the second one, with a divisor $`\approx0.01A`$ (the slow changes of $`|u_n|^2`$, $`n=-2,-1,0,1`$, are proportional to $`1,-3,3,-1`$). A slow exchange between the modes $`-7`$ and $`-5`$ in the second sample I did not explain. In the proof such terms belong to part (i), which bounds their effect by $`A^{0.6-\epsilon}`$ for data outside a small exceptional set.
* *S.7, item 2.* The computed amplitude of $`|u_3|^2`$ agrees with $`\frac14|b||u_1|^2|u_{-1}||u_3|`$ up to a factor between $`1.000`$ and $`1.05`$.

All these computations use slopes and amplitudes far outside the range of the theorem; they test the algebra and the mechanism, not the theorem.

## 11. Literature

*Read in the sources.*

* J. Bourgain, Publ. Math. IHES S88 (1998), 11–21, p. 15 (and p. 20 for E7); J. Bourgain, PNAS 99 (2002), 15262–15268, Section 11, Problem (i); S. B. Kuksin, Doc. Math. Extra Vol. ICM II (1998), 819–829, Section 2.1, p. 823: the quotations in [P, Section 1] are exact.
* M. Sy, arXiv:1601.05055v2 (18 August 2021), abstract, pp. 1–4, Theorem 1.2: $`\mu(C^\infty(𝕋))=1`$ for the Benjamin–Ono equation; p. 2 as quoted in E3. The statement in [S] is correct. The measure is not shown to be absolutely continuous with respect to a Gaussian measure; property 4 of Theorem 1.2 is only "of at least 2-dimensional nature".
* M. Sy, arXiv:1905.03866v7 (18 August 2021), Theorem 1.1: measures on $`H^s`$ for each fixed $`s\ge2`$; M. Sy, X. Yu, arXiv:2011.13904v2 (18 August 2021), Remark 1.7: quotation in [P] exact; M. Latocca, arXiv:2002.11086v4 (18 October 2022), Theorem 1.2 (two-dimensional Euler equation, every $`s>2`$); J. Földes, M. Sy, arXiv:2002.09555v1 (21 February 2020) (SQG equation, $`H^2`$). All of finite order. Z. Brzeźniak, M. Ferrari, arXiv:2409.17697v2 (25 June 2026), abstract only.
* T. Oh, N. Tzvetkov, arXiv:1508.00824v2 (28 November 2016), p. 2: apart from completely integrable equations the known invariant measures are mostly supported on rough functions. W.-M. Wang, arXiv:1007.0154v1 (1 July 2010), abstract: "the known invariant measure of smooth solutions are supported on KAM tori".
* G. Genovese, R. Lucà, N. Tzvetkov, arXiv:2103.04408v3 (30 June 2022), abstract: as described in [S].
* J. Bernier, M. Procesi, arXiv:2610.26044v1 (19 October 2026), p. 7: parameters "super-exponentially decreasing"; L. Biasco, L. Corsi, G. Gentile, M. Procesi, arXiv:2412.02648v2 (25 January 2025), Theorem 2.3: quintic equation, random convolution potential, subexponential decay. Both are described correctly in [S]; neither contains a statement on invariant measures of the equation (text search).

*Search.* About 85 queries by subject and 29 by author in arXiv (listings up to 31 December 2026), and several web searches. Authors: Sy, Latocca, Shirikyan, Kuksin, Burq, Thomann, Tzvetkov, Genovese, Lucà, Biasco, Corsi, Gentile, Procesi, Bernier, Grébert, Robert, Oh, Visciglia, Yu, Földes, Knezevitch, Forlano, Cong, Yuan, Wu, Xu, Deng, Staffilani, Bourgain. *I found no invariant measure on $`C^\infty(𝕋)`$ which is absolutely continuous with respect to a Gaussian measure, neither for a Schrödinger equation which is not integrable nor for the cubic one.* For integrable equations the measures which come from the higher conservation laws live on Sobolev spaces of finite order (M. Sy, arXiv:1601.05055v2, p. 2, for the Benjamin–Ono equation: $`\mu_n(C^\infty(𝕋))=0`$ for all $`n`$), and his own measure on $`C^\infty(𝕋)`$ is not shown to be absolutely continuous. Recent papers which could have been relevant and are not (abstracts): arXiv:2502.08812 (invariant measures on $`H^s`$, $`s\le d/2`$), arXiv:2612.23113 (limits of Gibbs measures on large tori, rough functions), arXiv:2409.17697v2 (finite order). So the cautious sentence at the end of S.7 is justified. Such a search cannot prove novelty.

## 12. Does Theorem S2 answer Bourgain's question?

*In the natural reading yes, for the class (1.1) in one space dimension and for small data, provided that [K] (with the changes in S.4) is right.* For every polynomial $`f`$ with $`f(0)=0`$, $`f'(0)\ne0`$ that is not linear, $`\mu_A`$ is an invariant probability measure on $`C^\infty(𝕋)`$ which is absolutely continuous with respect to a Gaussian measure whose support is the whole space, and nearly equal to it; so it is not one of the measures which Bourgain mentions as known (measures on rough functions, and measures on KAM tori "with very strong compactness properties", 1998, p. 15). Its ergodic components are still tori of KAM type, but this cannot be avoided here: by Theorem S1(ii) every invariant probability measure with a density $`\le K`$ with respect to $`\rho_A`$ is carried by such tori up to a mass $`\le K(A^{10^{-6}}+CA)`$. What remains open: large data and full support, positivity of the density on $`𝒳`$, uniqueness, faster decay ($`\exp(-c(\log\langle n\rangle)^2)`$, Gevrey, analytic), $`f'(0)=0`$, other dimensions and equations, a description of the exceptional set, and a realistic size of $`A`$.

(Bourgain's wording excludes only the cubic equation in one dimension, so no proof of non-integrability is needed for this answer. [S] says correctly that the equations with $`f`$ not linear are "generally believed" to be not integrable; it does not claim more.)

## 13. Reliability

The verdicts are conditional on [K] with the changes in S.3 and S.4: Proposition 3.1 uses this complete construction, for data with an extremely small $`A`$. From Proposition 3.1 on the proof of Theorem S2 is short and elementary, and I have confirmed it in two ways. The critical estimate (3.3) has been confirmed by a second proof. So if [K] and S.4 are right, I regard Theorem S2 as proved.
