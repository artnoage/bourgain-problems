*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (one file at that time), Sections 1.1, 10 and 13; the other sections are the subject of the reports `AUDIT-NLS-CIRCLE-1.md`, `AUDIT-NLS-CIRCLE-2.md`, `AUDIT-NLS-CIRCLE-3.md`, `AUDIT-NLS-CIRCLE-4.md`, `AUDIT-NLS-CIRCLE-6.md`. The findings 1 to 4 concern v0 and were settled before the audited version; the findings 5 to 7 are carried out in the published version. In this report v1 is the audited version, and v0 is an earlier version of the same day; v0 and the author's list of the 18 small changes from v0 to v1 ("items") are not published. The programs are in `checks/nls-circle-audit-5`. sha256 of the original report: be27f5bdc6576a199cb35f54122d6132db7d9af308f4736e468a341867b8c8bb.*

# Audit 5 of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`: Sections 10, 13 and 1.1

**Object.** v0 = an earlier version (205988 bytes, sha256 `48f451ed…fdb553`, checked) and v1 = the audited version (209266 bytes, sha256 `f50d5e5f…68c0a`, checked). A script applied the 18 replacements of the author's list of changes to v0. Every old text occurs exactly once, and the result is v1 byte by byte, so there are no undeclared changes. Section 10 is identical in both versions. Line numbers refer to v1.

**Result.** I found no gap and no error in my part. **v1: VALID.** v0: VALID WITH MINOR FIXES, and v1 contains all of these fixes. So Theorems 1 and 2 follow from the statements of Sections 2–9, which the other auditors check. Beyond my part I re-derived Sections 2, 3.1–3.6 and 4 line by line, read Sections 5–9 completely several times, and recomputed every place in them where the numbers $`a_j`$ enter. I know of no error there except the incomplete reason in number 3 below, which v1 repairs.

## 1. Verdicts

| Item | v0 | v1 |
|---|---|---|
| Section 1.1, Theorem 1 (statement) and Section 10.3 (its proof from Sections 2–9 and Lemma 10.2) | VALID | VALID |
| Section 1.1, Corollary | VALID | VALID |
| Section 1.1, Theorem 2 (statement) | VALID WITH MINOR FIXES (wording, item 3) | VALID |
| Lemma 10.1 | VALID | VALID |
| Lemma 10.2 | VALID | VALID |
| Section 13.1: mixture (13.1), estimates (13.2) | VALID | VALID |
| Lemma 13.1 | VALID | VALID |
| Section 13.1: reduction of Theorem 2 to (R), measurability, density at $`A=0`$ | VALID | VALID |
| Lemma 13.2 | VALID | VALID |
| Section 13.3, assertion (R) | VALID WITH MINOR FIXES (list of places incomplete as a text, item 17) | VALID |
| Remarks 1 and 2 at the end of Section 13 | VALID | VALID |
| **The part as a whole** | **VALID WITH MINOR FIXES** | **VALID** |

## 2. Findings

None of them affects a theorem. Numbers 1–4 concern v0 only and are settled in v1. Numbers 5–7 are optional for v1. I had noted number 1 before I saw the change list. Numbers 2–4 were found by earlier readers of the text, not by me; I checked and confirm them.

1. **Section 13.3, first paragraph, v0.** The list of the places where $`a_n=A\langle n\rangle^{-M}`$ is used was incomplete. All omitted places are trivial. *Cosmetic; settled by item 17.*

2. **Theorem 2, second paragraph, v0.** "This is true" and "it is wrong" could be read as referring to (1.7) only. The proof gives (a), (b), (c). *Wording; settled by item 3.*

3. **Proof of Lemma 9.1, last estimate, v0 (outside my part).** The reason $`𝔲_l\le𝔲_n^+`$ is not sufficient for the spectators $`l\in S_n`$. It leaves $`\sum_{Y_n<\langle l\rangle\le N}\langle l\rangle^{-1}\sim\log N`$, which would destroy the uniformity in $`N`$ that Section 10.3 needs. The conclusion is right, because $`\sum_{l\in S_n}𝔲_l\le𝔲_{n,*}`$. *A real but small incompleteness; the repair in item 12 is complete.* I then looked at all other sums over modes in Sections 5–10. They are bounded uniformly in $`N`$.

4. **Section 11, item 7, v0 (outside my part).** "Infinitely often differentiable" was not justified. The new statement ($`C^k`$ for $`2k<\sigma<\frac{M-1}2`$) is correct. *Not used anywhere; settled by item 13.*

5. **Section 13.3, first paragraph, v1.** Two trivial places are still not named, and (5.5) itself concerns only modes in $`\Lambda_n\setminus\Lambda_{n'}`$, while (5.8) needs the estimate from its proof for spectators. *Cosmetic.* Suggested text: insert after "the domains in Section 9.1,"
   > the sum $`\sum_{l\in S_n}𝔲_l`$ in the proof of Lemma 9.1, the estimate $`𝔲_{n,h}\le2^{-1.2m_n}\langle h\rangle^{-q}`$ in the proof of Lemma 9.3,

   and write "(5.3), (5.4), (5.5) with its proof, (5.6)" for "(5.3), (5.5), (5.6)". Reason: the proof of (5.5) gives $`a_l\le p_{n,l}\langle l\rangle^{-M/2}`$ for $`l\in S_n`$. With (5.4) the sum is $`\le2^{-2.4m_n}\le𝔲_{n,*}`$. The estimate in Lemma 9.3 uses only the definition of $`\Lambda_n^{\rm c}`$.

6. **Section 10.3, first lines.** Nothing is said on measurability. *Optional.* Suggested sentence:
   > By Lemma 8.3 $`ℰ`$ is measurable up to a null set. The event in Theorem 1 contains $`ℰ`$ up to a null set, and by the argument in Section 13.1 (for fixed $`A`$) it is measurable for the completion of $`𝐏`$.

7. **Size of $`A_0(f,M)`$.** *Information for the reader, not an error.* The mode 3 is forced by the term $`b\,u_1^2\bar u_{-1}`$, which has the frequency 1 against 9. For all data (1.2) this changes $`|u_3|^2`$ by a relative amount $`\ge c|b|A3^{M/2}`$ within the time $`\pi/4`$, as long as $`A3^{M/2}`$ is small. So (1.4) fails for all data if $`C(f)3^{-M}<A<c(f)3^{-M/2}`$, and every version of Theorem 1 has $`A_0(f,M)\le C(f)3^{-M}`$. With $`M\ge10^{15}`$ the word "small" is therefore extremely restrictive, and this lies in the statement (1.4), not only in the proof. One sentence in Section 1.2, comment 4, or in Section 11, item 3, would be fair to the reader.

General questions: I found no constant that is used before it is chosen. No constant depends on $`N`$, on $`\zeta`$ or, in Section 13, on the sequence $`s`$, except $`\varepsilon_j(L)`$, which may depend on $`s`$. I found no unstated genericity or smallness assumption. The quoted theorems (Jacobi, Fatou, Arzelà–Ascoli, Kronecker, Fejér, Borel–Cantelli, Fubini, measurability of analytic sets) are used where their hypotheses hold. I tried to break the statements with simple examples (image of $`\Theta`$ not a product, $`J_2=\emptyset`$, $`N<L_\iota`$, very small $`s_n`$, small $`N`$ numerically, the forced modes 2 and 3). None of them contradicts a statement.

## 3. Second derivation of the density bound (Lemma 10.1)

This proof uses neither $`\det D\Theta=1`$ nor Jacobi's identity, nor any information on the shape of $`\Theta(𝒰_N)`$.

Let $`J_1=\{\langle j\rangle\le Y\}`$, $`J_2=ℤ_N\setminus J_1`$, $`u=(u_1,u_2)`$, $`\Theta=(\Theta_1,\Theta_2)`$. Under $`𝐏`$ the parts $`u_1,u_2`$ of $`𝐮_N`$ are independent, and $`u_1`$ has the density $`\prod_{J_1}\frac2{\pi a_j}`$ on $`U_1=\{\frac12a_j\le|u_j|^2\le a_j,\ j\in J_1\}`$.

*Step 1.* Fix $`u_2`$ with $`\frac12a_j\le|u_j|^2\le a_j`$ for $`j\in J_2`$, and let $`T(u_1)=\Theta_1(u_1,u_2)`$. On the convex set $`\{|u_j|^2\le2a_j,\ j\in J_1\}\supset U_1`$ estimate (10.1), integrated along segments, gives for $`\|x\|=\max_ja_j^{-1/2}|x_j|`$
```math
\|(T-\mathrm{id})(u_1)-(T-\mathrm{id})(u_1')\|\le C(f,M)A\,\|u_1-u_1'\| .
```
So $`T`$ is injective for small $`A`$.

*Step 2.* The Jacobian determinant of $`T`$ is the determinant of the block of $`D\Theta`$ with rows and columns in $`J_1`$. In the letters $`u_j,\bar u_j`$, conjugated with $`\mathrm{diag}(a_{𝔫}^{1/2})`$, this block is $`1+T'`$ with row sums $`\sum_{𝔠}|T'_{𝔫𝔠}|\le t_{𝔫}=C(f,M)A/\langle𝔫\rangle`$ by (10.1). By diagonal dominance $`|\det(1+T')|\ge\prod_{𝔫}(1-t_{𝔫})\ge(eY)^{-CA}`$.

*Step 3.* So for every such $`u_2`$ the conditional law of $`𝗊_1=T(u_1)`$ given $`u_2`$ has a density $`\le(eY)^{CA}\prod_{J_1}\frac2{\pi a_j}`$, and this density vanishes unless $`|𝗊_j|^2\in(a_j^-,a_j^+)`$ for $`j\in J_1`$. The bound does not depend on $`u_2`$. Averaging over $`u_2`$ gives the same bound for the law of $`𝗊_1`$.

*Step 4.* $`ℙ_{\rm unif}`$ has the density $`\prod_{J_1}\bigl[\frac{\pi a_j}2(1+3A^{1/2}/\langle j\rangle)\bigr]^{-1}`$ for $`𝗊_1`$. The quotient is at most $`(eY)^{CA+CA^{1/2}}\le(eY)^{A^{1/3}}`$. ∎

For Gaussian data the proof is the same with $`t_{𝔫}=A^{1/3}\tau_{𝔫}`$, Lemma 13.2 and the second property in (13.4). The author could use this shorter proof, but the proof in the text is also correct.

## 4. Nine groups of questions, (a) to (i)

**(a) Section 10.1.** I re-derived all steps.

* $`\Theta`$ and $`\Theta^{-1}`$ are holomorphic, and they are inverse to each other because $`\Xi(\cdot;m)^{\pm1}`$ preserve $`𝐦`$. So $`\Theta`$ is a diffeomorphism of $`𝒰_N`$ onto its image.
* *Role of the mass.* On $`𝔻_{M,2\varpi}`$ we have $`|𝐦|\le CA<1`$, so Lemma 3.6 may be used with $`m=𝐦(u)`$. The components of $`\Theta^{\pm1}-\mathrm{id}`$ are holomorphic in all letters. So Cauchy's estimate (10.1) contains the derivative through $`m`$, and no separate estimate of $`\partial_m\Xi`$ is needed.
* *Volume.* $`D\Theta`$ is a rank one perturbation of a symplectic matrix, and $`\det D\Theta=1+d𝐦(𝗊)𝖻=1`$.
* *Image not a product.* Only the volume of the fibres $`𝒲(𝗊_1)`$ is needed, and they may be arbitrary measurable sets. $`\tau`$ is injective by the Lipschitz bound on the larger convex set, and it maps the fibre into a product of annuli.
* *Jacobi.* The two index sets are the same for rows and columns, so there is no sign, and $`\det D\Theta=1`$.
* The exponents add up to $`CA+CA^{1/2}\le A^{1/3}`$. The cases $`J_2=\emptyset`$ and $`Y=1`$ are trivial.

**(b) Section 10.2.**

* The boxes $`B_{n'}(v)`$, $`n'\le n`$, are determined by the $`v_j`$ with $`\frac12a_j>2^{-m_n}`$, hence $`\langle j\rangle\le2^{m_n/M}\le Y_n`$. The functions $`F_{n'}`$ contain spectators only through their actions, so $`J^{(n)}`$ and $`r_n(B_n)`$ depend only on the angles $`\vartheta_j`$, $`j\in\Lambda_{n-1}`$. $`r_n`$ is a supremum over the whole box. So Lemma 8.3 is right and is used correctly.
* $`𝐏(𝔅_n)\le(eY_n)^{A^{1/3}}\,2\cdot2^{-0.0027m_n}\le2^{-0.0026m_n}`$. The sum over $`n\ge1`$ is $`\le\frac12A^{0.0015}`$, because $`0.0026>0.0015\cdot0.99`$.
* $`ℭ_\iota`$: $`n_\iota`$ depends only on $`f,M,A,\iota`$. The mode $`i'=L_\iota\le N`$ exists in $`ℤ_N`$, is active and is not in $`\mathrm{supp}\,k`$. I re-derived Lemma 7.2 in both cases. The sum over $`\iota`$ is $`\le\frac{32}{|b|}A`$.
* All bounds are uniform in $`N`$.

**(c) Section 10.3.**

* $`ℰ`$ is the upper limit of the good events, and $`𝐏(\limsup E_N)\ge\limsup𝐏(E_N)\ge1-A^{0.0015}`$. The subsequence may depend on $`\zeta`$, which is harmless.
* Compactness: Proposition 9.5(b), (c) give equicontinuity in the *product* topology with a modulus which does not depend on $`N`$. This is the essential point, and it is why $`\varepsilon_j(L)`$ must not depend on $`N`$.
* Convergence in $`H^\sigma`$, $`\sigma<\frac{M-1}2`$, follows by domination with $`2a_j^{1/2}`$. $`𝒦(𝗑)=u(0)`$ follows from (10.3).
* The integrated Galerkin equations pass to the limit coefficient by coefficient. The solution is unique in $`H^1`$.
* Injectivity: $`v_j\ge\frac14a_j>0`$ and $`\pi A^{1/2}<1`$.
* (1.3): $`|k\cdot\widehat\omega|\ge\frac12\chi_{n_\iota+1}`$ holds for *every* finite $`k\ne0`$, also for $`\sum k_n\ne0`$. This is the reason for Lemma 7.2 and for the condition (10.2), which does not assume $`\sum k_n=0`$.
* Kronecker's theorem for the flow gives the density of every orbit, and Fejér means give the almost periodicity.

**(d) Measurability.** The good events are Borel sets up to null sets (Lemma 8.3), so $`ℰ`$ is measurable up to a null set. The event in the theorem is a projection of a Borel set in a product of Polish spaces, hence analytic and universally measurable. I checked the conditions one by one: the equation, (1.4), (1.5), $`|g_n|\le A^{1/2}`$, $`|\omega_*|\le A^{1/4}`$ and $`𝒦(𝗑)=u(0)`$ are closed. $`k\cdot\widehat\omega\ne0`$, $`v_n>0`$ and injectivity are countable intersections of open conditions.

**(e) (1.4), (1.5).** $`\bigl(\frac{1+x}{1-x}\bigr)^2-1\le5x`$ for small $`x=A^{1/2}`$. The estimate holds for all $`\theta,\theta'`$, hence for all $`t`$. (1.5) is the limit of Proposition 9.5(d), with $`\kappa=\frac1{25}`$.

**(f) Corollary and density.** Borel–Cantelli is applied to the measurable events $`ℰ_l`$. For Theorem 2: $`𝐄\lambda_l\le2^{-10^{-6}l}`$, then Markov's inequality and Borel–Cantelli give $`\lambda_l\to0`$ almost surely. For $`2^{-l-1}<h\le2^{-l}`$ the exceptional set in $`(0,h)`$ has measure $`\le\sum_{l'\ge l}\lambda_{l'}2^{-l'-1}\le2h\sup_{l'\ge l}\lambda_{l'}`$.

**(g) Section 13.1.**

* $`SU`$ has the density $`\int_t^\infty x^{-1}xe^{-x}dx=e^{-t}`$. Given $`(S,i)`$, $`SU`$ is uniform on $`(\frac12s,s]`$. This law depends on $`(S,i)`$ only through $`s`$, so $`|\zeta|^2`$ is independent of $`s`$. The argument of $`\gamma_n`$ is independent of $`|\gamma_n|`$. So the two sequences $`(s_n)`$ and $`(\zeta_n)`$ are independent.
* (13.2) holds for both laws. In the Gaussian case $`𝐄s_n=\frac43`$.
* Lemma 13.1: the first property fails with probability $`\le CA^\epsilon`$. $`𝐄(s_n^*)^{-1}\le1+\log(1/\delta)`$ with $`\delta=A^\epsilon\langle n\rangle^{-1.1}`$. At most three $`n'`$ are dependent on a given $`n`$ ($`n`$, $`\pm n+d`$, $`\pm(n-d)`$). The variance bound and Chebyshev's inequality are right, and the total failure probability is $`\le A^{\epsilon/2}`$.
* Conditioning on the whole sequence is legitimate. It is Fubini's theorem for a product measure and a universally measurable set, and (R) holds for every fixed $`s`$ with (13.4), with $`A_*`$ independent of $`s`$.
* $`A^{\epsilon/2}+A^{0.0015}\le A^{10^{-6}}`$.

**(h) Lemma 13.2.** The unrefined Lemma 3.6 is not sufficient for small $`s_n`$; in a numerical example it fails by a factor of more than $`10^3`$. The refined proof is right.

* $`𝔻^{(6)}\subset𝔻_{M-0.1,\,3\varpi}`$ with $`\varpi=2A^{(1-\epsilon)/2}`$.
* If $`k_n(\lambda)\ne0`$, the largest other letter has the mode $`\pm n+d`$ and gives $`6r^{M/2}(s_{\pm n+d}/s_n)^{1/2}a_n^{1/2}`$. The remaining letters give $`r^{10}\langle d\rangle^{-10}(C\varpi)^{r-2}`$, $`r-2\ge2`$. The factor $`\langle n\rangle^{-1}`$ comes from $`N_j^{-1}`$, from $`|D|^{-1}`$, or for bad $`\lambda`$ from the two remaining letters, which are $`\ge\frac12\langle n\rangle`$.
* If $`k_n(\lambda)=0`$, the letter $`\bar{𝔫}`$ gives $`a_n^{1/2}`$, and $`\tau_n\ge A^{1/2}/\langle n\rangle`$.
* Together: $`C\varpi^2A^{-1/2}\tau_na_n^{1/2}\le A^{1/3}\tau_na_n^{1/2}`$. Large $`s_n`$ are covered by the choice of $`\varpi`$.

**(i) Section 13.3.** See Section 5.

## 5. My own list of the places where $`a_j=A\langle j\rangle^{-M}`$ is used in Sections 5–10

I made the list from v0, before I knew item 17, and recomputed each place with $`a_j=s_j\bar a_j`$ and (13.4). **All places go through.** The last column says where Section 13.3 of v1 treats the place.

| Line | Place | Why it holds for $`a_j=s_j\bar a_j`$ | In Section 13.3 |
|---|---|---|---|
| 510 | (5.1) | relation between $`A`$ and $`m_0`$ only | nothing to change |
| 524–532 | $`𝒜_n`$, $`\Lambda_n^{\rm c}`$, (5.3), inclusions, monotonicity in $`n`$, $`𝒜_0=\emptyset`$ | $`𝒜_n`$ is defined with $`\bar a_j`$; (13.5), (13.6) | "Section 5.2" |
| 542–546 | (5.5) | $`a_i\le p_{n',i}\langle i\rangle^{-M/2}`$ for $`\langle i\rangle>Y_{n'}`$ | "Section 5.2" |
| 552–554 | $`a_j^\pm`$, $`𝗆(v)`$ | $`\tau_j\le A^{1/3}`$; $`𝗆\le CA^{1-\epsilon}`$ | "Section 5.3" |
| 556–558 | boxes, (5.6) | $`a_j\ge2^{-0.99002m_n}`$ for active $`j`$ | "Section 5.3" |
| 570–572 | $`0.2a_j\le J_j\le2.1a_j`$, $`J_j\ge8𝔲_{n,j}`$, (5.8) also for spectators | definition of $`\Lambda_n^{\rm c}`$, proof of (5.5) | item 17 |
| 574–578, 584–597 | Lemmas 5.1, 5.2 | only (5.3), (5.5) and the definition of $`\Lambda_n^{\rm c}`$ | item 17 |
| 599–607 | polar units, Lemma 5.3, (4.9) | $`s_{j'}/s_j\le A^{-2\epsilon}Y_n^2`$, so $`C_L=A^{-2\epsilon}Y_n^22^{2gm_n}`$ | "Lemma 5.3", item 17 |
| 627–639 | (5.11), (5.12), Lemma 5.4 | $`a_j\le A^{1-\epsilon}\langle j\rangle^{-M+0.1}`$ | "Section 5.5" |
| 651–663 | Lemma 5.5(a), (b) | $`a_j\le2^{-0.98999x^-}`$ for non-active $`j`$; remaining margins $`7.6\cdot10^{-5}m_0`$ and $`1.7\cdot10^{-4}m_n`$ | "Section 5.5" |
| 665–671 | Lemma 5.5(c) | only the units | "Section 5.5" |
| 705 | (6.1) implies (5.7) | $`a_h\le4v_h`$ | item 17 |
| 723–737 | Lemma 6.2 | definition of $`\Lambda_n^{\rm c}`$, proof of (5.5); $`\lvert m\rvert\le CA^{1-\epsilon}+𝔲_{n,*}`$ | item 17, "Section 6" |
| 741–745 | $`𝗐_n`$, (6.8) | defined with $`\bar a_j`$ | "Section 5.2" |
| 759 | Lemma 6.3(a) | $`\sum_i\min(2^{-m_{n+1}},A^{1-\epsilon}\langle i\rangle^{-M+0.1})`$ | "Section 6" |
| 761–765 | Lemma 6.3(b), sum over far modes | definition of $`\Lambda_n^{\rm c}`$ | item 17 |
| 815 | polar norm of $`F_n`$ | new factor $`2^{s(2g+3\epsilon)m_n}`$; remaining margin $`6.7\cdot10^{-5}m_n`$ | "Section 6" |
| 831 | $`𝔲_l\ge𝔲_h`$, $`𝔲_n^{\rm a-}\ge𝔲_h\langle h\rangle/Y_n`$ | replaced by (13.7), for all blocks of $`\Delta`$ | "Section 6" |
| 839 | $`𝔲^{\rm a}_{n+1,h}\le𝔲^{\rm a}_{n,h}`$ | definitions | item 17 |
| 843–895 | Section 7 | only $`𝒜_n`$, $`𝗐_n`$, (5.6) | "Section 7" |
| 907–913 | (8.1), assumptions (i), (ii) | (13.6), (5.3); in the first case the intermediate estimate has the margin $`4.9\cdot10^{-6}x`$ | "Section 8", item 17 |
| 921–923 | Lemma 8.1, cases (3), (4) | (5.3) | nothing to change |
| 967 | Lemma 8.3 | $`\langle j\rangle\le2^{m_{n'}/(M-0.1)}\le Y_{n'}`$ | "Section 8" |
| 977–993 | domains, Lemma 9.1 | (13.7), with $`A^{-2\epsilon}Y_n^4`$ for $`Y_n`$; for $`\sum_{S_n}𝔲_l`$ see finding 5 | "Section 9", item 17; the sum is not named |
| 1027 | Lemma 9.3 | $`𝔲_{n,h}\le2^{-1.2m_n}\langle h\rangle^{-q}`$ by definition; $`\lvert m\rvert\le CA^{1-\epsilon}`$ | "Section 9"; the first estimate is not named |
| 1029 | $`n_N`$: all modes active and close | $`𝒜_n`$ with $`\bar a_j`$, $`𝒜_n\subset\Lambda_n^{\rm c}`$ | "Section 5.2" |
| 1065–1071 | Proposition 9.5(b), (c) | Lemma 13.2; for (c) Lemma 3.6 with $`M'=M/2`$ and $`\varpi=A^{0.4}`$ | "Section 9" |
| 1085–1109 | Lemma 10.1 | Lemma 13.2 and (13.4) | "Section 10" |
| 1113–1125 | $`n_\iota`$, $`i'=L_\iota`$ active | $`𝒜_n`$ with $`\bar a_j`$ | item 17 |
| 1141 | $`\sum\langle j\rangle^{2\sigma}a_j<\infty`$ | third property in (13.4) | "Section 10" |

The monotonicity of $`a_j`$ in $`\langle j\rangle`$ is used only in Lemma 5.3 and in line 831, and Section 13.3 replaces both arguments. It is nowhere used that $`a_j=a_{-j}`$, that $`\Lambda_n^{\rm c}`$ is an interval, or that close modes are lower than far modes. The interval property *is* used for $`𝒜_n`$: all modes with $`\langle j\rangle<𝗐_n`$ are active (Lemma 7.1, case (1), and Section 10.2). So the definition of $`𝒜_n`$ with $`\bar a_j`$ in Section 13.3 is essential, and it is the right one.

**Item 17 is correct.** At each place which it names only the facts quoted there are used, with the small precision in finding 5.

## 6. The 18 changes

I checked all of them, and all are correct. Items 1, 2, 9, 11 and 14 are editorial. For my part:

* **3:** the proof gives exactly the new wording.
* **15:** the spaces are Polish ($`\bigcap_\sigma C(𝕋^{ℤ},H^\sigma)`$ is a separable Fréchet space).
* **16:** see (f). **17:** see Section 5.
* **18:** in the proof of Proposition 9.5(c) $`\varepsilon_j(L)`$ depends on $`f,M,A,j,s`$, not on $`N,v,\vartheta`$.

Outside my part:

* **4** agrees with Remark 1 of Section 13. **5–8:** I redid (a′), (b′), the constants and $`|k|\ge6`$ by hand.
* **10:** $`Y_{n+1}^{1/8}\le Y_n^{0.4}`$. **12, 13:** see findings 3 and 4.

## 7. Computations

The exponent check uses exact rational arithmetic. The other scripts are illustrations and prove nothing. The scripts are in `checks/nls-circle-audit-5`.

* A script which needs the two unpublished files, and is not published for this reason: v0 plus the 18 items equals v1.
* `check_exponents.py`: about 55 inequalities between exponents of Sections 5–10 and 13 hold. The smallest margin which must absorb a constant is the second inequality in (13.6): $`9.7\cdot10^{-8}m_n`$ against $`3\cdot10^{-5}`$, so $`m_0\ge310`$ is sufficient there.
* `test_theta.py` ($`N\le5`$, $`f=y+y^2`$, first normal form step): $`|\det D\Theta-1|\le2\cdot10^{-15}`$ including the derivative through $`𝐦(u)`$. The complementary minors agree to $`2\cdot10^{-15}`$.
* `test_sec13.py`: mixture formula, (13.2), "at most three $`n'`$", behaviour of $`T_b`$, and Lemma 13.2 against Lemma 3.6 for $`s\in[10^{-4},10]`$.
* `test_gain.py` ($`N\le200`$): the gain $`1/\langle n\rangle`$ in the first transformation is uniform in $`N`$ for (1.2). For Gaussian data the displacement is bounded by $`C(M)A^{1/2}\tau_na_n^{1/2}`$, with the numbers $`\tau_n`$ of (13.3).
* `test_dynamics.py` ($`N=6`$, $`M=6`$, $`T=400`$): for annulus data the relative change of the actions is roughly proportional to $`A`$ and below $`5A^{1/2}`$. For Gaussian data the median behaves in the same way, and some data violate the bound for the two larger values of $`A`$, as an exceptional set allows. The frequencies are consistent with (1.5) in both cases.
* `test_A0.py` ($`M=12,16,20`$): the first order prediction for $`|u_3|^2`$ in finding 7 is met within 3%. (1.4) is violated for 81–94% of the data when $`A3^M`$ is between 350 and 530, and for none when $`A3^M\le53`$.

## 8. Limits of this audit

* I did not read the reports of the earlier readers. I know their findings only from the author's list of changes. I read this list after my first complete pass through my part and after I had made the list in Section 5.
* My verdicts take the statements of Sections 2–9 as given. In Sections 5–9 I verified in detail what enters my part and every use of $`a_j`$; the full audit of these sections belongs to the other auditors.
* I did not check the statements on the literature in Section 12, nor the comments in Sections 1.2 and 11 beyond those mentioned above.
