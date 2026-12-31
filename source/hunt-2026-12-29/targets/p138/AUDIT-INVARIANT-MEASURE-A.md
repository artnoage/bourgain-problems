*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-INVARIANT-MEASURE.md`, Sections 0 to 3 and 5; the other sections are the subject of the report `AUDIT-INVARIANT-MEASURE-B.md`. [K] is `../p130/NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`, whose theorems are taken as given. The findings F1 to F3 and the three optional remarks are carried out in the published version. (a) to (k) are groups of questions. The programs are in `checks/invariant-measure-audit-a`. sha256 of the original report: cbf7cd6833547bb1f1b0a3421dd9342d2941cc2b28dc1bebf12ac7c0bc5b7f36.*

# Audit A of `NOTE-INVARIANT-MEASURE.md`: Sections 0, 1, 2, 3 and 5

**Object.** The audited version of `NOTE-INVARIANT-MEASURE.md`, "Invariant measures on spaces of smooth functions for the nonlinear Schrödinger equation on the circle", 32459 bytes, sha256 `9d56f8237f5761fba45a8ec76005cacd9cf16ad57d0c513357a50c7fd34a6203`. It depends on [K], the audited version of `../p130/NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (one file at that time), 209266 bytes, sha256 `f50d5e5fe0cbe084bdd659a85e4d55eff4eced12f33b489ac20935b8ba968c0a`. I verified both hashes.

**Scope.** Sections 2 and 3 line by line, and Sections 0, 1 and 5. All verdicts are conditional on the theorems, lemmas and propositions of [K]. Where the text uses a proof in [K] and not only a statement, I read that proof and checked that it gives what is used.

## 1. Verdict

**Part A as a whole: VALID WITH MINOR FIXES.**

I found no mathematical error in Sections 2 and 3. Proposition 3.1 follows from what is quoted from [K], with the claimed constants and uniformly in $`N`$. I have a second, shorter derivation of its critical step (3.3) (Section 6 below). One sentence in Section 5 is false (F1); no proof uses it. The other two findings are missing restrictions or missing words.

| Item | Verdict |
|---|---|
| (U1), Gaussian law as a mixture, (2.2) | VALID |
| (U2), first transformation, (2.3), the domains | VALID |
| (U3), tori, (2.4), changes of the actions | VALID |
| (U4), probability | VALID |
| (3.1), (3.2), (3.3), (3.4), (3.5), (3.6) | VALID |
| **Proposition 3.1** | **VALID** |
| Theorem 1, as stated in Section 1 | VALID (its proof in Section 4 is not my part; I read it because of question (k) and found no error) |
| Section 0 | VALID |
| Section 1, text and remarks | VALID WITH MINOR FIXES (F2) |
| Section 5 | VALID WITH MINOR FIXES (F1) |

## 2. Findings

### F1. Section 5, item 2: a false sentence about $`h_A`$ (minor)

*Place.* "a measure whose support is the whole space $`H^\sigma`$ (we do not know whether $`h_A>0`$ almost everywhere; by (b) this can fail only on a set of small Gaussian measure)".

*What is wrong.* It is known that "$`h_A>0`$ almost everywhere" is false, for every measure as in Theorem 1. By Section 4.1 a solution which starts in $`ℬ`$ satisfies $`\|u(t)\|_{H^1}\le2r_0`$ for all $`t`$. So the set $`𝒳`$, the union of the orbits which meet $`ℬ`$, is contained in the ball $`\{\|u\|_{H^1}\le2r_0\}`$. By Theorem 1(a) $`\mu_A(𝒳)=1`$. Hence $`h_A=0`$ almost everywhere outside this ball, and the complement of the ball has a positive, though very small, Gaussian measure. In particular the support of $`\mu_A`$ is never the whole space.

*Seriousness.* Minor. Nothing in the proofs or in Theorem 1 is affected. The existence of some invariant measure with full support remains "not settled", as the text says.

*Corrected text.* "… a measure whose support is the whole space $`H^\sigma`$. (The measure $`\mu_A`$ is carried by the ball $`\{\|u\|_{H^1}\le2r_0\}`$, see Section 4.1. So $`h_A=0`$ almost everywhere outside this ball, on a set of positive but very small Gaussian measure. By (b) the set $`\{h_A=0\}`$ has at most the Gaussian measure $`A^{10^{-7}}`$. We do not know whether $`h_A>0`$ almost everywhere in a smaller ball, or whether the support of $`\mu_A`$ has interior points.)"

### F2. Section 1, Remarks 2 and 3: two statements hold only for the choice of $`\mu_A`$ in (c), and one needs a reason (minor)

*Place.* "By (c) no ergodic component of $`\mu_A`$ is carried by a periodic orbit or by an invariant torus of finite dimension." and "its ergodic components are carried by single tori."

*What is wrong.* (c) says that $`\mu_A`$ *can be chosen* such that almost every point lies on a torus of full dimension. For another measure with (a) and (b) nothing is known about the components outside these tori. The step to "finite dimension" also needs a sentence. The first half of Remark 3 ("$`\mu_A`$ is not ergodic") is true for every measure with (a) and (b), because the mass is conserved and has a continuous distribution under $`\mu_A\ll\rho_A`$.

*Corrected text.* Remark 2: "For the measure chosen in (c) no ergodic component is carried by a periodic orbit or by an invariant torus of finite dimension: the support of a component is $`𝒦(𝕋^{ℤ})`$, which is homeomorphic to $`𝕋^{ℤ}`$, because $`𝒦`$ is continuous and injective on a compact space. So it contains topological cubes of every dimension, which is impossible for a subset of a torus of finite dimension." Remark 3: "$`\mu_A`$ is not ergodic, because the mass is conserved and has a continuous distribution under $`\mu_A`$. For the choice in (c) the ergodic components are carried by single tori."

### F3. Section 2: the condition on $`A`$ is stated only in (U4) (nit)

(U1) uses Lemma 13.1 of [K] ("for small $`A`$"), (U2) uses Lemma 13.2 ($`A\le A_*(f,M)`$), and in (U3) the set $`𝒢`$ is only defined for $`m_0\ge m_*(f,M)`$. *Corrected text*, before (U1): "In this section $`A\le A_*(f,M)`$, so that the statements of [K] for small $`A`$ can be used." There is no gap, because Proposition 3.1 has its own $`A_3(f,M)`$.

### Optional remarks (no errors)

* (U2): one could say that the number $`L`$ of factors depends on $`N`$ (each sweep has about $`\log_2N`$ of them), while the number $`1+4q`$ of groups does not. This is the reason why (3.4) is uniform in $`N`$.
* Section 5, item 1: a pointer to the paragraph "Invariant measures on smooth functions" in Section 6 would be fair. A reader of Sections 0 and 5 only could think that no invariant measure on Sobolev spaces was known for any equation of this type which is not integrable.
* $`r_0\in(0,1)`$ in Section 1, but $`r_0\in(0,\frac12)`$ in Section 4.1. This is harmless.

## 3. How the check was done

I read both texts completely, and then, a second and a third time, the parts of [K] that are used: Sections 2.1, 3.1–3.6, 4.1, 4.2, 5.1–5.4, 6.1, 6.3–6.5, 8.3, 9.1–9.3, 10.1, 10.2, 13.1–13.3. I re-derived every formula of Sections 2 and 3. I did not look for reports of other readers.

## 4. Section 2: what is used from [K]

### Question (a): (U1)

*The law is exactly $`\rho_{A,N}`$.* If $`S`$ has the density $`xe^{-x}`$ and $`U`$ is uniform on $`(0,1)`$ and independent of $`S`$, then $`SU`$ has the density $`\int_t^\infty e^{-x}dx=e^{-t}`$. Given $`S`$ and the integer $`i`$ with $`2^{-i-1}<U\le2^{-i}`$, $`SU`$ is uniform on $`(\frac12s,s]`$, $`s=2^{-i}S`$. So for given $`s_n`$ the variable $`|\zeta_n|^2=|\gamma_n|^2/s_n`$ is uniform on $`(\frac12,1]`$. This law does not depend on $`s_n`$, and the phase of $`\gamma_n`$ is uniform and independent of $`S`$ and $`U`$; hence $`\zeta_n`$ is uniform in the annulus and independent of $`s_n`$. The pairs $`(s_n,\zeta_n)`$ are independent for different $`n`$. So $`(a_n^{1/2}\zeta_n)_{|n|\le N}=(\bar a_n^{1/2}\gamma_n)_{|n|\le N}`$ has exactly the law $`\rho_{A,N}`$, for every $`N`$.

*(2.2)* is the first property in [K, (13.4)], and its consequence for $`a_n`$ is the upper bound in [K, (13.5)]. The probability $`1-A^{\epsilon/2}`$ is [K, Lemma 13.1]. I re-derived it: the first property fails with probability $`\le CA^\epsilon`$, the second one fails in addition with probability $`\le A^{1/6}`$, and the third one holds almost surely.

### Question (b): (U2)

* *The factors.* In the proof of [K, Proposition 3.5] Step 0 gives $`F_{(1)}`$ with $`𝒮=\{|\lambda|=4,k(\lambda)\ne0\}`$. Then $`p=4q`$ sweeps follow. The $`F_j`$ of one sweep belong to $`𝒮_j=\{\lambda\inℛ:N_j\le w_1(k(\lambda))<2N_j\}`$, $`N_j=2^jN_0`$, and the sweep ends when $`N_j>N`$. So $`\Xi`$ is a composition of finitely many time-one flows, in $`1+4q`$ groups.
* *Disjoint sets, $`k\ne0`$, $`D\neq0`$.* The $`𝒮_j`$ of one sweep are disjoint by definition, and $`k\ne0`$ is part of the definitions. $`|D|\ge2`$ on $`𝒮`$ and $`|D|\ge\frac12w_1`$ on $`𝒮_j`$ by [K, Lemma 3.2]. I re-derived both parts of this lemma.
* *(2.3).* In symmetric coefficients $`\widetilde F(\lambda)=\widetilde P(\lambda)/(\mathrm iD(\lambda))`$. For $`F_{(1)}`$ the bound $`|P_{\rm red}|_\rho\le C(f)\rho^2`$ gives $`|\widetilde P_{\rm red}(\lambda)|\le C(f)`$ for $`|\lambda|=4`$. For the sweeps, (1) in the proof of Proposition 3.5 with the weight $`1`$ gives $`|P^{(j)}|_{\rho_j}\le2a`$, i.e. $`|\widetilde P^{(j)}(\lambda)|\le2a\rho_j^{2-|\lambda|}`$. In each sweep $`\rho`$ decreases by a fixed factor and $`a`$ increases at most by a fixed factor. As $`4q`$ is a fixed number, $`C_1=C_1(f)`$. There is no dependence on $`N`$, $`M`$ or $`l`$; $`M`$ enters Section 3 of [K] only in Lemma 3.6. The supremum over $`|m|<1`$ is part of the norm.
* *Order of the flows.* $`F_{(L)}`$ acts first and $`F_{(1)}`$ last. Let $`X^{(L)}=X`$ and $`X^{(l-1)}=\varphi^1_{F_{(l)}}(X^{(l)})`$, so $`X^{(0)}=\Xi(X;m)`$. With $`\frac d{dt}G\circ\varphi^t_F=\{G,F\}\circ\varphi_F^t`$ and telescoping
```math
ℰ(\Xi(X;m))-ℰ(X)=\sum_{l=1}^L\int_0^1\{ℰ,F_{(l)}\}\bigl(\varphi^t_{F_{(l)}}(X^{(l)})\bigr)dt .
```
The number $`m`$ is the same fixed real parameter in all factors, and the flows do not change it. The $`F_{(l)}`$ are real for real $`m`$, so real points stay real.
* *The domain.* The statement of [K, Lemma 13.2] is only that $`\Xi`$ maps $`𝔻^{(5)}`$ into $`𝔻^{(6)}`$. Its proof gives what is used here: the *sum over all generating functions* of the suprema of $`|\partial_{X_{\bar{𝔫}}}F|`$ on $`𝔻^{(6)}`$ is at most $`A^{1/3}\tau_na_n^{1/2}\le a_n^{1/2}`$. So along all successive flows together a letter moves by at most $`a_n^{1/2}`$, and curves which start in $`𝔻^{(5)}`$ stay in $`𝔻^{(6)}`$. I checked the parts (A) and (B) of that proof.

### Question (c): (U3)

* $`v\in𝒢`$ means that all boxes $`B_n(v)`$ are good [K, Section 8.3]. So the statement $`(𝒮_n)`$ of [K, Section 6.1] holds for all $`n`$.
* *Modes with $`\langle j\rangle>Y_n`$.* $`F_n`$ is a series in the letters of the modes $`\Lambda_n=\{\langle j\rangle\le Y_n\}`$ and depends on the other modes only through $`|u_i|^2`$ ([K, Section 4.1]). So its flow leaves $`|u_i|^2`$ constant for $`i\in S_n`$ ([K, (4.6)]). Hence $`\Phi_n`$ does not change $`I_j`$, and $`J^{(n+1)}_j=J_j^{(n)}`$, because $`u^{(n+1)}=\Phi_n^{-1}(u^{(n)})`$.
* *Modes with $`\langle j\rangle\le Y_n`$.* Both changes are at most $`2^{-0.7m_n}𝔲_{n,j}`$: for $`J`$ by [K, (6.1)], for $`\Phi_n`$ on $`𝒪_{n+1}`$ by [K, Lemma 9.1(a)]. Both follow from (6.15) there.
* *Units.* For far modes and spectators $`𝔲^{\rm a}_{n,j}=\frac1{50}a_j`$ by definition. For close modes $`a_j\ge2^{-(1.2+g)m_n}\langle j\rangle^{-q}`$, so $`𝔲_{n,j}=2^{-(1.2+2g)m_n}\langle j\rangle^{-q}\le2^{-gm_n}a_j\le\frac1{50}a_j`$ for large $`m_0`$. This is also true with $`a_j=s_j\bar a_j`$, because in [K, Section 13.3] $`\Lambda_n^{\rm c}`$ is defined with this $`a_j`$.
* *Section 13.3 of [K].* The paragraphs on Sections 6 and 9 change only auxiliary powers of $`Y_n`$ and $`A^{-2\epsilon}`$. (6.1) and Lemma 9.1(a) keep their form.
* *(2.4).* By [K, Proposition 9.5(a)] $`\Phi^N_tu=𝒦(𝗑+t\widehat\omega)`$ for $`\Xi(𝗊;m)`$, and this is the given $`u`$, since $`𝗊=\Xi^{-1}(u;m)`$; here $`m=\sum|u_n|^2=𝗆(v)`$, because $`\Xi`$ preserves the mass. The second formula in (2.4) is not (9.2) itself; it is derived from (9.2) in the proof of Proposition 9.5(a), by the invariance under $`u\mapsto e^{\mathrm i\varphi}u`$.
* *The phase* $`𝖺_1(\theta)`$ depends on $`\theta`$, but for given $`\theta`$ it is one real number for all modes. So $`|𝒦_j(\theta)|=|\Xi_j(𝒯(\theta);m)|`$ for all $`j`$, and $`ℰ(𝒦(\theta))=ℰ(\Xi(𝒯(\theta);m))`$ is correct.

### Question (d): (U4)

The probability is conditional on $`s`$, and the bound is uniform in $`s`$ and $`N`$. Statement (R) in [K, Section 13.1] has $`A_*=A_*(f,M)`$ "independent of $`s`$", Section 13.3 says that all constants are independent of $`s`$, and Lemma 10.2 is for all $`N\inℕ`$. The event "good" of Lemma 10.2 is contained in $`\{v\in𝒢\}`$. So for each fixed $`s`$ with (13.4) the conditional probability of $`E_N`$ is at least $`1-A^{0.0015}`$, and by Fubini's theorem $`\rho_{A,N}(E_N)\ge1-A^{\epsilon/2}-A^{0.0015}\ge1-2A^{\epsilon/2}`$. Only the measurability of $`E_N`$ is needed, and $`E_N`$ is closed.

## 5. Section 3, line by line

*From (3.1) to the proposition.* $`ℰ(\Phi_t^Nu)`$ and $`ℰ(u)`$ are values of $`ℰ\circ𝒦`$, and both differ from the same number $`\sum v_j/\bar a_j`$ by at most $`2A^{1/2}`$. This gives $`4A^{1/2}`$ for all $`t\inℝ`$. Correct.

### Question (e): step (i), (3.2)

* For $`n\le\nu(j)`$ the action of the mode $`j`$ in $`𝒯_n(\theta)`$ is $`v_j=J_j^{(n)}`$. For $`n>\nu(j)`$ each of the maps $`\Phi_{n'}`$, $`\nu(j)\le n'<n`$, and each of the corresponding steps of $`J`$ changes it by at most $`2^{-0.7m_{n'}}a_j/50`$; the points stay in the sets $`𝒪_{n'}`$.
* *Sum over the generations.* $`m_{n'+1}-m_{n'}\ge\mu m_0`$, so for large $`m_0`$ the sum over $`n'`$ is at most twice its first term. The total is at most $`\frac4{50}2^{-0.7m_{\nu(j)}}a_j`$.
* $`\langle j\rangle\le Y_\nu=2^{3m_\nu/q}`$ is the same as $`2^{m_\nu}\ge\langle j\rangle^{q/3}`$. With $`0.7=0.6+0.1`$ this gives $`2^{-0.7m_\nu}\le2^{-0.6m_0}\langle j\rangle^{-q/30}`$.
* *The constant $`8A`$.* The left inequality in [K, (5.1)] is $`2^{-0.99m_0}\le8A`$. So $`2^{-0.6m_0}\le(8A)^{0.606}`$.
* *Powers in (3.2).* $`\langle j\rangle^{0.1-10}\le\langle j\rangle^{-9}`$ and $`CA^{0.6-\epsilon}\le A^{1/2}`$ for small $`A`$. Correct, with a large margin.

### Question (f): signs, (3.4)

* With $`\{G,F\}=-\mathrm i\sum(\partial_{u_n}G\,\partial_{\bar u_n}F-\partial_{\bar u_n}G\,\partial_{u_n}F)`$ and $`k_n=\#(n,-)-\#(n,+)`$
```math
\{ℰ,X^\lambda\}=-\mathrm i\sum_n\bar a_n^{-1}\bigl(\bar u_n\partial_{\bar u_n}-u_n\partial_{u_n}\bigr)X^\lambda=-\mathrm i\Psi(\lambda)X^\lambda .
```
With $`n^2`$ in place of $`\bar a_n^{-1}`$ this is the formula for $`𝒩`$. So the conventions are consistent. A numerical test confirms sign and factor (Section 7, test 4).
* *Ordered tuples.* $`F=\sum\widetilde F(\lambda)X_{𝔫_1}\cdots X_{𝔫_r}`$ over ordered tuples is an identity for symmetric coefficients, and the bracket multiplies each term by $`-\mathrm i\Psi(\lambda)`$. So no multinomial coefficient is lost. A tuple belongs to at most one $`𝒮_{(l)}`$ of each group; this gives the factor $`1+4q`$. No monomial is counted too few times. The passage from $`|n|\le N`$ to all $`n\inℤ`$ only increases the right side.
* *$`X=𝒯(\theta)\in𝔻^{(2)}`$.* By (i) $`|X_j|^2\le v_j+2^{-0.7m_0}a_j`$, and $`v_j\le2a_j`$. Correct. So $`X\in𝔻^{(5)}`$, and (U2) can be used.

### Question (g): the reduced letters

* After the cancellation of conjugate pairs an even number of letters remains; $`0`$ and $`2`$ are impossible. So there are at least $`4`$, and they occupy different positions of the tuple. If a letter remains with a multiplicity $`\ge2`$, its copies are different positions. This includes the case $`n_1=n_2`$, $`\varsigma_1=\varsigma_2`$.
* $`\Psi(\lambda)`$ and $`D(\lambda)`$ depend only on $`k(\lambda)`$. So only the remaining letters enter their estimates.
* The cancelled letters can be larger than $`n_1`$. They are among the other $`r-3`$ (Case 1) or $`r-2`$ (Case 2) letters, and the sum over these is free, over all of $`ℤ\times\{\pm\}`$.
* Every tuple of $`\sum^*`$ is reached at least once: take the positions of its letters $`𝔫_1,𝔫_2,(𝔫_3)`$, and read off all its letters. Some tuples are reached several times, which only increases the bound.
* If the positions, the $`r-1`$ other letters and the sign of $`𝔫_2`$ are given, the momentum condition in (2.1) is a linear equation for $`n_2`$ with the coefficient $`\pm1`$. So $`n_2`$ is determined in every case.

### Question (h), Case 1

$`|D|\ge1`$, because $`D`$ is a non-zero integer. $`A|\Psi|\le\sum|k_n|\langle n\rangle^M\le rw_1^M`$, and $`w_2\ge w_1/r`$. The exponents are

* of $`w_1`$: $`M-2\bigl(\frac M2-\frac1{20}\bigr)-\frac12\bigl(\frac M2-\frac1{20}\bigr)=-\frac M4+\frac18`$;
* of $`r`$: $`1+2\bigl(\frac M2-\frac1{20}\bigr)=M+\frac9{10}\le M+1`$;
* of $`A`$: $`-1+\frac32(1-\epsilon)=\frac12-\frac32\epsilon`$.

There are $`2(2w_1+1)\le6w_1`$ letters with $`\langle n\rangle\le w_1`$. The sum over $`𝔫_1`$ converges for $`M>8.5`$. The total $`Cr^{M+4}A^{\frac12-\frac32\epsilon}(CA^{(1-\epsilon)/2})^{r-3}`$ is correct.

### Question (h), Case 2

* $`w_3\ge1`$ gives $`w_1^{1/2}\ge8r`$, so $`w_1\ge64r^2\ge1024`$.
* $`|\sigma_3|\le rw_3\le\frac18w_1^{1/2}\le\frac1{256}w_1`$, because $`w_1^{1/2}\ge32`$. $`\sum_{i\ge3}n_i^2\le rw_3^2\le w_1/(64r)\le\frac1{256}w_1`$.
* $`|n_2|\ge w_1-|\sigma_3|\ge\frac12w_1`$.
* *Opposite signs.* $`n_2=n_1\pm\sigma_3`$ has the same sign as $`n_1`$. $`\sigma_3\neq0`$, since otherwise $`𝔫_1,𝔫_2`$ would be conjugate. $`|D|\ge|\sigma_3|(2w_1-|\sigma_3|)-\frac1{256}w_1\ge\bigl(2-\frac1{128}\bigr)|\sigma_3|w_1`$. Large $`\sigma_3`$, of the size $`w_1^{1/2}`$, do no harm: the loss $`\sigma_3^2`$ is at most $`\frac1{256}|\sigma_3|w_1`$.
* $`|w_1-w_2|=\bigl||n_1|-|n_2|\bigr|\le|\sigma_3|`$, and the mean value theorem gives $`|w_1^M-w_2^M|\le M|\sigma_3|w_1^{M-1}`$.
* $`rw_3^M\le r(8r)^{-M}w_1^{M/2}\le w_1^{M/2}\le w_1^{M-1}`$.
* *Equal signs.* $`n_2=-n_1\mp\sigma_3`$ has the other sign. $`|D|\ge n_1^2+n_2^2-\frac1{256}w_1\ge w_1^2`$, and $`A|\Psi|\le3w_1^M\le(M+1)w_1^M`$. There is no cancellation in $`\Psi`$, and none is needed. $`n_1=n_2`$ is impossible here, because then $`2w_1=|\sigma_3|`$.
* *(3.6)* follows in both cases, since $`|\sigma_3|\ge1`$ in the first one. The final exponents are $`M-2-2\bigl(\frac M2-\frac1{20}\bigr)=-\frac{19}{10}`$ for $`w_1`$ and $`-1+(1-\epsilon)=-\epsilon`$ for $`A`$. The total $`Cr^2A^{-\epsilon}(CA^{(1-\epsilon)/2})^{r-2}`$ is correct.

### Question (i): the sum over $`r`$

For $`r=4`$ Case 1 gives $`A^{\frac12-\frac32\epsilon+\frac12(1-\epsilon)}=A^{1-2\epsilon}`$, and Case 2 gives $`A^{-\epsilon+(1-\epsilon)}=A^{1-2\epsilon}`$. For $`CC_1A^{(1-\epsilon)/2}\le\frac12`$ the factors $`r^{M+4}C_1^r`$ are absorbed, and the sum over $`r\ge4`$ is at most $`C(f,M)A^{1-2\epsilon}`$. After multiplication by the absolute constant $`1+4q`$ it is $`\le A^{1/2}`$ for $`A\le A_3(f,M)`$. $`C_1`$ depends only on $`f`$, the other constants only on $`M`$; none of them depends on $`N`$, $`s`$, $`v`$ or $`\theta`$. So $`A_3`$ is independent of $`N`$. Every constant is chosen before it is used.

## 6. Second derivation of (3.3)

This derivation has no distinction between the two cases of the text. It does not use Lemma 3.2 of [K], and no lower bound for the divisor except $`|D|\ge1`$.

**Lemma A.** *Let $`M\ge2`$, let $`\lambda`$ satisfy (2.1), $`r=|\lambda|`$, $`k(\lambda)\ne0`$, $`D(\lambda)\neq0`$. Let $`𝔫_1,𝔫_2,\dots`$ be the letters which remain after the cancellation of conjugate pairs, $`|n_1|\ge|n_2|\ge\dots`$, and $`w_i=\langle n_i\rangle`$. Then*
```math
A|\Psi(\lambda)|\le\bigl(\tfrac M2+1\bigr)\,r\,w_1^{M-2}\,w_3^2\,|D(\lambda)| .
```

*Proof.* Let $`\ell`$ be the number of the remaining letters, $`4\le\ell\le r`$. Let $`G(x)=\max(1,x)^{M/2}`$. Then $`\langle n\rangle^M=G(n^2)`$, and on $`[0,w_1^2]`$ the function $`G`$ has the Lipschitz constant $`\frac M2w_1^{M-2}`$. Let $`D_3=\sum_{i\ge3}\varsigma_in_i^2`$. Then $`|D_3|\le(\ell-2)w_3^2`$, and $`\sum_{i\ge3}w_i^M\le(\ell-2)w_1^{M-2}w_3^2`$.

*(α) $`\varsigma_2=-\varsigma_1`$.* Then $`D=\varsigma_1(n_1^2-n_2^2)+D_3`$, so $`|n_1^2-n_2^2|\le|D|+(\ell-2)w_3^2`$, and
```math
A|\Psi|\le|G(n_1^2)-G(n_2^2)|+\sum_{i\ge3}w_i^M\le w_1^{M-2}\Bigl[\tfrac M2|D|+\bigl(\tfrac M2+1\bigr)(\ell-2)w_3^2\Bigr]\le\bigl(\tfrac M2+1\bigr)(\ell-1)\,w_1^{M-2}w_3^2|D| ,
```
because $`|D|\ge1`$ and $`w_3\ge1`$.

*(β) $`\varsigma_2=\varsigma_1`$.* Then $`n_1^2+n_2^2\le|D|+(\ell-2)w_3^2`$, $`w_1^M+w_2^M\le w_1^{M-2}(n_1^2+n_2^2+1)`$, and
```math
A|\Psi|\le w_1^{M-2}\bigl[|D|+2(\ell-2)w_3^2+1\bigr]\le2(\ell-1)\,w_1^{M-2}w_3^2|D| .
```
As $`M\ge2`$, $`2\le\frac M2+1`$. ∎

*Proof of (3.3).* By the lemma, (3.5) and $`w_2\ge w_1/r`$
```math
\frac{|\Psi|}{|D|}\,|X_{𝔫_1}X_{𝔫_2}X_{𝔫_3}|\le C(M)\,r^{\frac M2+1}A^{\frac12-\frac32\epsilon}\,w_1^{-\frac{19}{10}}\,w_3^{-\frac M2+\frac{41}{20}} .
```
Choose the positions of $`𝔫_1,𝔫_2,𝔫_3`$ (at most $`r^3`$ possibilities), the letters $`𝔫_1`$ and $`𝔫_3`$, the $`r-3`$ other letters, and the sign of $`𝔫_2`$; $`n_2`$ is determined by (2.1). The sums over $`𝔫_1`$ and $`𝔫_3`$ converge for $`M>6.1`$. So the inner sum in (3.4) is at most $`C(M)r^{\frac M2+4}A^{\frac12-\frac32\epsilon}(CA^{(1-\epsilon)/2})^{r-3}`$. The sum over $`r\ge4`$ with the factors $`C_1^r`$ is at most $`C(f,M)A^{1-2\epsilon}`$ for small $`A`$. This is (3.3), with the same power of $`A`$ as in the text. ∎

*What the lemma says.* The weight $`\langle n\rangle^M`$ is a smooth function of $`n^2`$ for $`|n|\ge1`$, and the divisor is the sum of the numbers $`\pm n_i^2`$. So the large part of $`\Psi`$ is $`w_1^{M-2}`$ times the large part of $`D`$, and the rest costs only $`w_3^2`$, which the third letter pays. This confirms the cancellation in Case 2 independently.

## 7. Numerical tests (question (j))

Numerical evidence is not proof. All programs and outputs are in the folder `checks/invariant-measure-audit-a`. "With" means $`|\Psi|`$ as it is, "without" means that in $`\Psi`$ the absolute values of the terms are added.

**Test 1. Exact integer arithmetic.** Lemma A and all inequalities of Case 2 were tested, with no violation. Lemma A: all monomials with $`r=4`$, $`N=12`$ ($`M=4,\dots,12`$) and $`r=6`$, $`N=6`$ ($`M=6,8`$), and about 40000 random monomials for each pair of $`r=4,6,8,12`$ and $`M=6,8,10,20`$, modes up to $`10^5`$. The largest quotient of the two sides was $`0.23`$. Case 2: 20000 monomials for each pair of $`r=4,6,8,12`$ and $`M=6,8,20`$, modes up to $`10^7`$. The largest value of $`A|\Psi|/(w_1^{M-2}|D|)`$ was $`1.001\cdot\frac M2`$ (the text has the bound $`M+1`$), the smallest $`|D|/w_1`$ was $`1.998`$.

**Test 2. The quartic part of the sum in (3.4)**, over all $`a+b=c+d`$, $`|\cdot|\le N`$, $`\{a,b\}\ne\{c,d\}`$, of $`\frac{A|\Psi|}{|D|}(\langle a\rangle\langle b\rangle\langle c\rangle\langle d\rangle)^{-M/2}`$:

| $`N`$ | $`M=6`$ with | $`M=6`$ without | $`M=8`$ with | $`M=8`$ without |
|---|---|---|---|---|
| 64 | 223.79 | 348.56 | 386.07 | 487.77 |
| 128 | 225.78 | 383.52 | 388.15 | 518.91 |
| 256 | 226.77 | 418.22 | 389.19 | 549.82 |
| 512 | 227.27 | 452.79 | 389.70 | 580.62 |

With the cancellation the sum converges, and the increments halve. Without it the sum grows by a constant for each doubling of $`N`$, i.e. like $`\log N`$. With the exponent $`-\frac M2+\frac1{20}`$ of (3.5) and $`M=6`$ the values for these $`N`$ are 252.4, 255.5, 257.2, 258.1 with, and 414.8, 470.2, 529.0, 591.9 without the cancellation. In the region of Case 2 alone ($`r=4`$, $`M=6`$, $`N=2^{11},\dots,2^{18}`$) the sum is 0.0235, …, 0.0496, 0.0498 with, and 6.9, …, 56.3, 64.9 without the cancellation.

**Test 3. The sextic part** ($`r=6`$, cancelled pairs included), $`N=8,16,32,64,128`$, $`M=6`$: 4802, 5433, 5701, 5826, 5886 with, and 5581, 6781, 7732, 8611, 9465 without the cancellation. The behaviour is the same.

**Test 4. The mechanism.** For the Galerkin system with $`f(y)=y+y^2`$ and Gaussian data (8 data; for different $`N`$ the same Fourier coefficients) I compared $`ℰ(u(t))`$ with $`(ℰ-S_1)(u(t))`$, where
```math
S_1=\{ℰ,F_{(1)}\}=-\tfrac12\sum_{a+b=c+d,\ \{a,b\}\ne\{c,d\}}\frac\Psi D\,u_au_b\bar u_c\bar u_d
```
is the first order term of $`ℰ\circ\Xi-ℰ`$ (for the cubic part of $`f`$). Mean values over the data of the suprema of the changes over $`0\le t\le50`$, $`M=6`$:

| | $`N=8`$ | 16 | 32 | 64 |
|---|---|---|---|---|
| $`A=0.002`$: change of $`ℰ`$ | 0.0894 | 0.0899 | 0.0898 | 0.0899 |
| $`A=0.002`$: change of $`ℰ-S_1`$ | 0.00223 | 0.00225 | 0.00225 | 0.00224 |
| $`A=0.0005`$: change of $`ℰ`$ | 0.02185 | 0.02197 | 0.02197 | 0.02198 |
| $`A=0.0005`$: change of $`ℰ-S_1`$ | 0.000137 | 0.000138 | 0.000138 | 0.000138 |

So the fast part of the change of $`ℰ`$ is of the order $`A`$, it is given by $`\{ℰ,F_{(1)}\}`$ with the sign and the factor of the text, and the rest is of the order $`A^2`$ on this time interval. Everything is uniform in $`N`$.

**Test 5. Long times.** $`A=0.002`$, $`M=6`$, the same data, suprema over $`[0,T]`$:

| $`T`$ | change of $`ℰ`$: $`N=8`$ | 16 | 32 | change of $`ℰ-S_1`$: $`N=8`$ | 16 | 32 |
|---|---|---|---|---|---|---|
| 200 | 0.0901 | 0.0906 | 0.0914 | 0.0036 | 0.0036 | 0.0036 |
| 2000 | 0.1051 | 0.1043 | 0.1043 | 0.0078 | 0.0078 | 0.0078 |
| 20000 | 0.1300 | 0.1302 | 0.1303 | 0.0179 | 0.0178 | 0.0179 |
| 100000 | 0.1365 | 0.1360 | not computed | 0.0216 | 0.0215 | not computed |
| 200000 | 0.1376 | 0.1370 | not computed | 0.0227 | 0.0223 | not computed |

There is a slow part. It grows until $`T\approx10^5`$ and then hardly changes, and it does not depend on $`N`$. To see where it comes from I took the means of $`|u_n|^2`$ over time windows of length 100 up to $`T=20000`$, and $`\delta_n=(\max-\min)/\bar a_n`$, where the maximum and the minimum are taken over the windows. The sum of $`\delta_n`$ over all $`n`$ is 0.0816, 0.0830, 0.0831 for $`N=8,16,32`$, and $`\delta_n+\delta_{-n}`$ is 0.030, 0.016, 0.0015, 0.00004, 0.000005 for $`|n|=2,5,8,16,32`$. So the slow motion is a motion of the low modes and is summable over $`n`$. This is the picture of the proof: the iteration, step (i), gives a rapidly decreasing series, and only the first transformation, step (ii), needs the cancellation.

**Test 6. Proposition 3.1 itself.** Mean values over 8 data of $`\sup_t|ℰ(u(t))-ℰ(u(0))|`$ and of $`\sup_t\sum_n\bigl||u_n(t)|^2-|u_n(0)|^2\bigr|/\bar a_n`$:

| run | quantity | $`N=8`$ | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|
| $`y+y^2`$, $`A=0.002`$, $`M=6`$, $`t\le200`$ | $`ℰ`$ | 0.0907 | 0.0913 | 0.0915 | 0.0916 | 0.0916 |
| | sum of absolute values | 0.148 | 0.157 | 0.165 | 0.173 | 0.181 |
| $`y-y^2`$, $`A=0.002`$, $`M=6`$, $`t\le200`$ | $`ℰ`$ | 0.0871 | 0.0876 | 0.0878 | 0.0878 | 0.0878 |
| | sum of absolute values | 0.142 | 0.150 | 0.158 | 0.165 | 0.173 |
| $`y+y^2`$, $`A=0.002`$, $`M=8`$, $`t\le200`$ | $`ℰ`$ | 0.2036 | 0.2045 | 0.2047 | 0.2047 | 0.2047 |
| | sum of absolute values | 0.295 | 0.304 | 0.312 | 0.320 | 0.328 |
| $`y+y^2`$, $`A=0.02`$, $`M=6`$, $`t\le100`$ | $`ℰ`$ | 1.150 | 1.160 | 1.161 | 1.162 | 1.162 |
| | sum of absolute values | 1.816 | 1.920 | 2.024 | 2.133 | 2.241 |

With $`N=32,\dots,512`$ (4 data, $`t\le10`$, $`A=0.002`$, $`M=6`$) the values are 0.1304, 0.1306, 0.1306, 0.1305, 0.1305 for $`ℰ`$, and 0.209, 0.217, 0.225, 0.235, 0.243 for the sum of the absolute values.

This is what the text says: the change of $`ℰ`$ stays bounded as $`N`$ grows, although the sum of the absolute values of the changes of the actions grows like $`\log N`$. For $`A=0.002`$ the change exceeds $`4A^{1/2}=0.179`$ for two of the 8 data (0.26 and 0.33 up to $`t=20000`$). This is no contradiction, because the proposition is only for $`A\le A_3`$ and $`M\ge10^{15}`$, and the change decreases faster than $`A^{1/2}`$: for $`A=0.0005`$ and $`t\le20000`$ the largest value is 0.075, and $`4A^{1/2}=0.089`$.

## 8. Sections 0, 1 and 5 (question (k))

*The quotations* (in Section 1 of the text). I read all three sources at the places cited, and the quotations agree with them:

* J. Bourgain, Publ. Math. IHES S88 (1998), 11–21, p. 15 ([Numdam](http://www.numdam.org/item/PMIHES_1998__S88__11_0/)), including the displayed equation;
* J. Bourgain, Proc. Natl. Acad. Sci. USA 99 (2002), 15262–15268, Section 11, Problem (i) ([PMC137704](https://pmc.ncbi.nlm.nih.gov/articles/PMC137704/));
* S. B. Kuksin, Proc. ICM Berlin 1998, Doc. Math. Extra Vol. II, 819–829, Section 2.1, p. 823 ([scan of the IMU](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1998.2/ICM1998.2.ocr.pdf)).

*Is every claim what is proved?* Yes, except F1 and F2. In particular:

* "every $`\sigma`$" in Section 0 is right, because $`M`$ can be chosen after $`\sigma`$, $`M>\max(2\sigma+1,10^{15})`$. "The data are small" is said.
* Theorem 1 contains exactly what Section 4 proves from Proposition 3.1 and [K, Theorem 2], with room in the exponents ($`A^{5\cdot10^{-6}}`$ and $`A^{10^{-6}}`$ against $`A^{10^{-7}}`$).
* The heuristic remark after Proposition 3.1 (relative change $`A/\langle n\rangle`$, logarithmic divergence) agrees with test 6.
* The remarks on $`H^{(M-1)/2}`$, on $`C^\infty`$, on several dimensions and on small data are correct.

*Is the measure "not trivial" in the sense of Kuksin's formulation?* Yes, it satisfies his condition. He excludes measures supported by "a trivial invariant set like a periodic trajectory". As $`\mu_A\le(1+A^{10^{-7}})\rho_A`$, every set of Gaussian measure $`0`$ has $`\mu_A`$-measure $`0`$: all plane waves, all trigonometric polynomials, every single torus.

*Is the answer to the question described fairly?* Yes. Section 5 says that the answer is positive "in the following sense", for small data and finite smoothness, that the measure is an integral over invariant tori, and that Bourgain does not say which measures he admits. The new point compared with the examples which Bourgain mentions is the absolute continuity with respect to a Gaussian measure. The words "not concentrated on a small part of the phase space" have to be read with respect to the Gaussian measure; the words after the colon say this. Some compactness is unavoidable, since every Borel probability measure on a separable Hilbert space is tight. With F1 and the pointer to Section 6 the description is complete.

## 9. Outside my part

*[K].* I found no error in the parts of [K] which are used here (list in Section 3 above). This is not an audit of [K]: I took its theorems, lemmas and propositions as given and checked the quotations and the proofs which the present text uses.

*Section 4 of the text.* I read it line by line because of question (k), and found no error: global existence for small data, $`𝒳`$ open, (4.1), Liouville's theorem and (4.2), the weak-$`*`$ limit, (4.4) first for closed and then for Borel sets, the invariance of the mean, the bounds in (b), and the arguments for (c) and (d).

## 10. Limits

* Everything depends on [K], as the text itself says in Section 5, item 4.
* The dynamical tests have $`M=6`$ and $`8`$, not $`M\ge10^{15}`$, finite times, and values of $`A`$ which are not known to be $`\le A_3`$. They test the mechanism, not the theorem.
* I did not check the literature quoted in Section 6.

## 11. Files

In the folder `checks/invariant-measure-audit-a`:

* `exact.py`, `exact.txt` (test 1);
* `quartic.c`, `quartic_eta.c`, `case2sum.c` with the outputs `quartic_M4.txt`, `quartic_M6.txt`, `quartic_M8.txt`, `quartic_eta_M6.txt`, `quartic_eta_M8.txt`, `case2_M6.txt` (test 2);
* `sextic.c`, `sextic_M6.txt`, `sextic_M10.txt` (test 3);
* `mechanism.c`, `mechanism.txt` (test 4);
* `mechanism_long.c`, `runmech.sh`, `mechlong_*.txt`, `slowmodes.c`, `slowmodes_A0002_M6_T20000.txt` (test 5);
* `galerkin.c`, `runall.sh`, `runlong.sh`, `gal_*.txt` (test 6).
