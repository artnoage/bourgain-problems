*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md`, the whole text. The findings F1 to F10 are carried out in the published version. The credits (F7) and the remark on $`\lambda\mu^2`$ (F8) are in its summary, in the sentence before the proof of Lemma 5 and in its Section 7, which is new. Its title now says "pure point spectrum", as recommended in Section 1. The two closed papers that are named at the end of Section 1 were not read; Section 7 of the note says so. On F9: the first auditor read [G]. The programs are in `checks/audit-b`. On 31 December 2026 the words "[Lemma 4 in the cited version]" were added at two places in Section 7, because the number 6 is wrong. sha256 of the original report: ac82e3a107f0d635edfeb98a74204876fca19c64f3e7b482aff2ec5cb56264cd.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit B of "Moebius Schroedinger operators: localization for almost every boundary condition"

Object: the audited version of `NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md`, 28470 bytes, sha256 `a3561d09b65400c89c2aadd648c91c516326f95fc1188768d8dd200b8b564803` (checked). "The text" below means this file. Auditor B, 30 December 2026.

## 1. Outcome

**Verdict on the whole text: VALID WITH MINOR FIXES.**

I re-derived every line. Theorems 1, 2, 4, Propositions 3, 9, 10 and Lemmas 5–8, 8a, 11 are proved. There is no gap, so nothing had to be repaired. The fixes are one missing word ("real") in the proof of Proposition 9, a few conditions that are used but not written down, and missing credits.

**Literature.** I found no published theorem that contains Theorem 1, 2 or 4, or that gives one of them directly. Four points limit how the result may be announced:

1. *The question of Bourgain stays open.* It is about the operator (1.0), that is $`t=0`$. The text says so in Section 6. An announcement should say so in its first sentence.
2. *The decay is not exponential.* What is proved is pure point spectrum with decay $`\exp(-n^{1-o(1)})`$. Bourgain and Goldstein (Ann. of Math. 152 (2000), p. 836) define Anderson localization as pure point spectrum with exponentially decaying eigenfunctions. I recommend "pure point spectrum" instead of "localization" in the title.
3. *The type of theorem is known.* Dense pure point spectrum for almost every boundary condition was known for other fixed bounded potentials: $`\cos(x^\nu)`$, certain constructed potentials of size $`O(n^{-c})`$, and $`\lambda n^{-\alpha}\cos(\pi\omega n^\beta)`$ (Section 7.1). For the last two it was also known that "almost every" cannot be replaced by "every". The outline of the proof is that of Remling 1998. New are the potential and the estimate for barriers with unknown values (Proposition 9).
4. *For the special potential $`\lambda\mu^2`$ there is a short independent proof* from known theorems and Lemmas 5–8, by the scheme of Simon and Zhu 1996 (Section 5.4). It does not work for $`\lambda\mu`$. So the new content of Sections 3–5 of the text is that nothing need be known about the signs and values at the squarefree numbers.

Two closed papers should be read in a library before publication: Bourgain 2000, and Kirsch, Molchanov, Pastur and Vainberg 2003 (Section 7.4).

## 2. Verdicts

| Statement | Verdict | Remark |
|---|---|---|
| Lemma 5 and (2.2) | VALID | Lemma 5 is known (F7); second proof in 5.1 |
| Lemma 6 | VALID | |
| Lemma 7 | VALID | |
| Lemma 8 | VALID | F4 concerns only the citation |
| Lemma 8a | VALID | second proof in 5.2 |
| Proposition 9 | VALID WITH MINOR FIXES | F1, F2; second proof of (3.5) in 5.3 |
| Proposition 10 | VALID | F3 is a clarification |
| Theorem 4 | VALID | |
| Lemma 11 | VALID | |
| Theorem 2 | VALID | confirmed by another method for $`\lambda\mu^2`$ in 5.4 |
| Theorem 1 | VALID | |
| Proposition 3 | VALID | |
| Section 6 | VALID | |
| **Whole text** | **VALID WITH MINOR FIXES** | |

The text contains no corollaries.

## 3. Findings

**F1. Proposition 9, case B, Step 1. Minor.** "For a solution $`\psi`$ of (2.1)" must read "For a **real** solution $`\psi`$ of (2.1)", and before (3.3) "for every solution" must read "for every real solution". The identity $`\mathrm{Im}(e^{ik}\psi(n)-\psi(n-1))=\sin k\,\psi(n)`$ is false for complex solutions (take $`V=0`$, $`\psi(n)=e^{ikn}`$). Nothing else changes: (3.1)–(3.3) are used only for $`\psi_E`$ and for the real-linear maps $`S_i(k)`$.

**F2. Proposition 9, Step 3 of case B, and case A. Cosmetic.** Lemma 8a is applied with a lower bound $`s`$ for the norm instead of the norm itself, and in case B its hypothesis $`s\ge2/\delta`$ is not mentioned. Corrected text for case B: "Let $`s'=\|S_m(k)\cdots S_1(k)\|\ge s`$. For $`m`$ large $`s'\ge s\ge2s^{1/4}=2/\delta`$, so Lemma 8a gives $`|w_m|\ge s'\delta^2|w_0|/(2(1+m\varkappa))\ge s^{1/2}|w_0|/(2(1+m\varkappa))`$." In case A add: "$`\|S^L\|\ge e^{\kappa_0L}\ge2/\delta`$ for $`L`$ large".

**F3. Proposition 10. Cosmetic.** Say that Proposition 9 is applied with the constants $`c_0,C_0`$ of (P), and that $`m_1\ge\max(m_0,4/c)`$.

**F4. Lemma 8. Cosmetic.** [S, Theorem 1.8] is formulated for an operator $`A\ge0`$ and for $`f\in L^1(ℝ,dE)`$. Add: "$`H`$ is bounded, so we may add a constant; take $`f=1_B`$". Only the case $`|B|=0`$ is used.

**F5. Section 1, idea (b). Wording.** "whatever the values at the isolated places are" is too strong. Correct: "whatever the values at the isolated places are, as long as their modulus is in $`[c_0,C_0]`$". Proposition 9 itself is stated correctly.

**F6. Notation. Cosmetic.** $`\Lambda`$ is the radius of the contour in the proof of Lemma 5 and also the constant in (P). Rename the first one.

**F7. Missing credits. Needed for publication; no effect on the truth.** Corrected text is in 7.3.

- Theorems of the same type for other bounded potentials are not mentioned (7.1).
- The outline of the proof is that of Remling 1998: exceptional energies of summable measure, Borel–Cantelli, a growing solution, an $`\ell^2`$ solution, spectral averaging, and singular continuous spectrum for a dense $`G_\delta`$.
- Lemma 5 names Carmona without a reference. It is exactly B. Simon, arXiv:math/0603099v1 (3 Mar 2006), Theorem 2.1 with (2.7), p. 5, applied to the polynomial $`\psi_E(a)^2`$ of degree $`2a-2\le2b-2`$.
- Lemmas 7 and 8, the averaging over the phase, and criteria with rare deterministic barriers are known methods.

**F8. The example $`\lambda\mu^2`$. Matters for the claim of novelty.** For this potential known theorems and Lemmas 5–8 already give the result, by the scheme of Simon and Zhu (5.4). The text should say so. Text in 7.3.

**F9. The reference [G].** I could not open it (closed journal). Two open sources support the credit. [DMS, p. 60] says that Gordon "has independently obtained these results by different methods". The obituary of Gordon (arXiv:1910.08374v1, 17 Oct 2019, p. 2) names [G] for the theorem on absence of eigenvalues for generic boundary conditions. The proof of Proposition 3 does not use [G].

**F10. Optional remarks.** (i) $`\kappa`$ can be chosen uniformly on each compact interval $`I`$: every $`\kappa<1/B(I)`$ works. (ii) Bourgain's Theorem 1 together with (2.4) gives, for $`V=\lambda\mu`$ and almost every $`t`$, exponential decay of each eigenfunction along a subsequence of $`n`$.

## 4. Record of the check, in ten groups of questions

**(a) Lemma 5.** The recursion gives $`\det(E-H_{[1,n]})=\psi_E(n+1)`$, hence $`\det(E-D)=\psi_E(b+1)+i\psi_E(b)`$.

- *Entry and sign.* For $`X_{ab}`$ one deletes row $`b`$ and column $`a`$. Row $`b`$ contains the only complex entry, so the minor is real. It is block triangular with the blocks $`E-H_{[1,a-1]}`$ and a triangular block of size $`b-a`$ with diagonal entries $`-1`$. The signs cancel: $`X_{ab}=+\psi_E(a)/(\psi_E(b+1)+i\psi_E(b))`$.
- *Imaginary part.* $`D-D^*=-2i\delta_b\delta_b^T`$ gives $`-\mathrm{Im}\,X_{aa}=|X_{ab}|^2`$.
- *Contour.* The eigenvalues of $`D`$ lie in the open lower half plane, also for $`b=1`$. The contour integral is $`-i\pi`$.
- *Factor.* The integral of $`R_E(a)^2/R_E(b)^2`$ is $`2\pi`$ for $`1\le a<b`$, and $`\pi`$ for $`a=0`$ because $`R_E(0)^2=1=\psi_E(1)^2`$. Chebyshev's inequality gives $`2\pi\delta^2`$ for all pairs $`0\le a<b`$. The factor $`\delta^2`$ is right.

**(b) Lemmas 6 and 7.** For each $`b`$ there are $`b`$ values of $`a`$, so the sum over all pairs is $`\sum_b b\cdot2\pi b^{-4}<\infty`$. The infinite total measure of $`ℝ`$ does no harm. Only finitely many pairs violate the bound, and all $`R_E(n)>0`$, so $`c_E>0`$ exists. In Lemma 7 the recursion for $`\alpha_n`$ is the inner product with $`w_n`$. For $`n<j\le n^3`$, (2.3) is used for the pairs $`(n,j-1)`$ and $`(n,j)`$; $`n^3`$ terms of size $`j^4\le n^{12}`$ give $`n^{15}`$. For $`j>n^3`$ one has $`R_E(n)^2\le\exp(2j^{1/3}\log M_E)`$ against $`\exp(-2(j-1)^{1/2})`$, which is summable uniformly in $`n`$. So the hypothesis $`\exp(n^{1/2})`$ is enough. Every solution is $`c_1w_n+c_2U_n`$, so all solutions are covered.

**(c) Lemma 8.** $`𝒩`$ is defined through the solution of (2.1) with $`\psi(0)=0`$, so it does not depend on $`t`$. The shift $`\varphi(0):=t`$ turns the eigenvalue equation of $`H_t`$ into (2.1). The identity $`\int\varphi(n,E)^2d\rho_t=1`$ gives the polynomial bound for $`\rho_t`$-almost every $`E`$. Since $`\delta_1`$ is cyclic, "$`\rho_t`$ is a pure point measure" means that $`H_t`$ has no other spectral component; the conclusion is complete. $`𝒩`$ is Borel, because its complement is built from closed conditions by countable unions and intersections.

**(d) Lemma 8a and Proposition 9.**

- *Case A.* (2.2) is used for the pairs $`(a',a'+i)`$ and $`(x,a')`$. The exponents fit: $`\frac12-\frac1{16}>\frac14`$.
- *Case B, blocks.* The first block has length $`g_1=K`$, the others $`K^i-K^{i-1}`$; (3.3) is right.
- *Constants.* $`D_i\le3\varkappa^2g_i`$ holds for $`K\ge\max(2D_*,6\varkappa^2)`$. $`\eta_1=e^{12\pi\varkappa^2/K}-1`$, $`\eta_2=4\pi D_*/K`$ and $`\eta_3=\eta_2(1+\eta_1)+\varkappa\eta_1`$ are right. They and $`K_0`$ depend only on $`c_0,C_0,I`$, not on $`i,m,x`$ or on the signs. $`\beta_0\le k_2+8\pi/K`$ is right.
- *$`\Phi(v)<1`$.* Confirmed by the closed form $`\Phi(v)=1/\mathrm{AGM}(s,1/s)`$ with $`s-1/s=|v|`$ (AGM is the arithmetic-geometric mean).
- *Initial vector.* (3.4) is an integral for the fixed vector $`\zeta_0=1`$, and it is used only through $`\|S_m\cdots S_1\|\ge|\zeta_m|`$.
- *$`ℬ_2`$.* The true solution enters only here, through (2.2) for the pairs $`(x,x+K^i)`$. The constant $`2\pi`$ in (2.2) is universal, so $`V`$ to the left of $`x`$ has no influence on the bound.

**(e) Proposition 10.** $`b_j\le x_{j+1}`$ follows from disjointness and from containment in $`[1,N]`$. The sum telescopes from $`\log R_E(0)=0`$. $`J\ge N\exp(-\Lambda^m)\ge1`$, hence $`J+1\le2J`$. The negative parts are bounded one pair at a time by (2.2), and their sum only by linearity of the integral. Chebyshev's inequality gives $`5e^{-cm}+12\pi e^{-cm/2}/(cm)`$. Independence is not used anywhere.

**(f) Section 4.** $`\Lambda^{m_k}\le\Lambda(k+1)^{B-2}\le k^{B-1}`$ for large $`k`$, and $`\sum(k+1)^{-2}<\infty`$. (2.3) is used for the pairs $`(N_k,n)`$ with $`N_{k+1}/N_k\le\exp(B2^Bk^{B-1}+1)`$. $`\kappa`$ depends on the energy interval through $`\Lambda_K`$ and $`c`$; the statements allow this. (1.1) holds for every eigenfunction because for almost every $`t`$ all eigenvalues lie outside $`𝒩`$. No constant is used before it is chosen: $`c_0,C_0,I`$ determine $`K_0`$ and $`c`$; then $`K\ge K_0`$ is taken from (P) and determines $`\Lambda_K,m_0,m_1`$; then $`B,m_k,N_k`$ follow. No smallness of $`\lambda`$ is assumed or used.

**(g) Lemma 11.** $`q_j>A\ge z`$, so the moduli are pairwise coprime. $`Q\le2^{16m+4A^2}\le\exp(K^{3m})`$ is right. Every prime is $`\le z`$, or one of the $`q_j`$, or another prime $`>z`$ (this includes primes $`>z`$ that divide $`K`$). The first two kinds are excluded by the congruences. The third kind removes at most $`T/p^2+1`$ values of $`l`$ if $`p^2\le N`$, and none if $`p^2>N`$. So at most $`T/4+m\sqrt N\le T/2`$ values are lost. $`N^{7/18}\ge8m`$ holds since $`\log N\ge576`$ and $`m\le\log N`$. The intervals lie in $`[1,N]`$, and they are disjoint because $`Q>A`$. All $`m\ge1`$ and all $`N\ge\exp(\Lambda_K^m)`$ are covered.

**(h) Proposition 3 and the quoted theorems.** I opened [S], [DMS], [R] and [B] at the cited places.

- [S, Theorem 1.8], p. 117: as used (see F4).
- [DMS, Corollary 4.2], p. 65: no absolutely continuous spectrum, an interval in the spectrum, a cyclic vector. All three hold for $`A_0=H_{t_0}`$.
- [R, Theorem 1.1]: "takes only finitely many values and $`\sigma_{ac}\ne\emptyset`$" implies eventually periodic. As quoted.
- Bourgain's sentence, as it was given to me, is quoted exactly. Proposition 3 is correct.

**(i) Does the argument prove too much?** No. In each case a hypothesis fails, and it must fail.

- *$`V=0`$.* $`|V|\ge c_0`$ fails and $`\Phi(0)=1`$, so there is no gain. Lemmas 5–8a stay true. It must fail: the spectrum is absolutely continuous.
- *Values $`c`$ only at $`K,K^2,K^3,\dots`$.* (P) fails, because up to $`N`$ there are only $`O(\log N)`$ nonzero places. Proposition 9 with $`x=0`$ gives only $`R_E(K^m)\ge e^{cm}`$, a power of the distance. So the hypothesis $`\exp(n^{1/2})`$ of Lemma 7 fails, and a power gain would also be lost against the factor $`n^{15}`$ in (2.4). It must fail:
  - Zlatoš (arXiv:math-ph/0210054v1, 30 Oct 2002, Theorem 4.1, p. 14): value $`v`$ at $`\gamma^n`$, closed $`J\subset(-2,2)`$, $`0<|v|<v_0`$, $`\gamma\ge\gamma_0`$: purely singular continuous spectrum in $`J`$ for every boundary condition.
  - Kiselev, Last and Simon (Comm. Math. Phys. 194 (1998), Theorem 1.7, p. 6): the same on $`(-2,2)`$ if $`x_n/x_{n+1}\to0`$ and $`\sum a_n^2=\infty`$.
  - Zlatoš, Theorem 6.3, p. 23, random shifts of the places, almost every boundary condition: singular continuous for $`|E|<\sqrt{4-v^2/(\gamma-1)}`$, dense pure point in the rest of $`[-2,2]`$. The solutions behave like powers of $`n`$.
- *Periodic $`V\ne0`$.* The runs of zeros are bounded, so (P) fails for large $`m`$. If one pattern of level $`m`$ is repeated periodically, Proposition 10 for this $`m`$ says only that the bands in $`I`$ have measure at most $`e^{-cm/3}`$. It must fail.
- *Patterns of finite range (levels $`m\le M`$ only).* The exceptional measure stays fixed, so Borel–Cantelli is not available. It must fail, by the periodic example.

**(j) Section 6.** Both "not settled" points are stated correctly. "One cannot have every in place of almost every" is proved by Proposition 3. No theorem in Section 1 is stronger than its proof; only the informal sentence in F5 is.

## 5. Second derivations

### 5.1 Lemma 5 by averaging over the right boundary condition

I found afterwards that this is the method of B. Simon, arXiv:math/0603099v1, Theorem 2.1, pp. 4–6.

For real $`s`$ let $`H^{(s)}=H_{[1,b]}+s\,\delta_b\delta_b^T`$. Then $`\det(E-H^{(s)})=\psi_E(b+1)-s\,\psi_E(b)`$. So $`E`$ is an eigenvalue of $`H^{(s)}`$ exactly if $`s=s(E):=\psi_E(b+1)/\psi_E(b)`$, with eigenvector $`(\psi_E(1),\dots,\psi_E(b))`$. The Christoffel–Darboux formula gives
```math
s'(E)=\frac{\sum_{n\le b}\psi_E(n)^2}{\psi_E(b)^2}>0 .
```
Hence, up to the $`b-1`$ zeros of $`\psi_E(b)`$, $`ℝ`$ is the disjoint union over $`s`$ of the eigenvalues $`E_1(s),\dots,E_b(s)`$. Completeness of the eigenvectors gives, for $`1\le a\le b`$,
```math
\sum_j\frac{\psi_{E_j(s)}(a)^2}{\sum_{n\le b}\psi_{E_j(s)}(n)^2}=1 .
```
Integrate against $`ds/(\pi(1+s^2))`$ and substitute $`s=s(E)`$:
```math
1=\int_{ℝ}\frac{\psi_E(a)^2}{\pi(1+s(E)^2)\psi_E(b)^2}\,dE=\frac1\pi\int_{ℝ}\frac{\psi_E(a)^2}{\psi_E(b)^2+\psi_E(b+1)^2}\,dE .\qquad\square
```

### 5.2 Lemma 8a without the vectors z<sub>i</sub>

Let $`|w_0|=1`$, let $`e`$ be a unit vector, and write $`e=c_0w_0+r_0`$ with $`r_0\perp w_0`$. Define $`c_i,r_i`$ by $`S_ir_{i-1}=c_iw_i+r_i`$, $`r_i\perp w_i`$. Then $`S_m\cdots S_1e=(c_0+\dots+c_m)w_m+r_m`$. Areas are preserved, so $`|r_i||w_i|=|r_0|\le1`$. Hence $`|c_i|\le\varkappa|r_{i-1}|/|w_i|\le\varkappa/(|w_{i-1}||w_i|)\le\varkappa\delta^{-2}`$, and
```math
s\le|w_m|(1+m\varkappa\delta^{-2})+|w_m|^{-1}.
```
This is the inequality of the text, and the rest is the same. $`\square`$

### 5.3 The averaging step (3.5) by an exact change of variables

Let $`\theta(k)=g_ik+\arg\zeta_{i-1}(k)`$. Then $`|\zeta_i|=|\zeta_{i-1}|\,|U_{v_i(k)}(e^{i\theta(k)})|`$ exactly, and $`\theta'\in[g_i(1-\varepsilon),g_i(1+\varepsilon)]`$ with $`\varepsilon=D_{i-1}/g_i\le6\varkappa^2/K`$. On an interval starting at $`k'`$ on which $`\theta`$ grows by exactly $`2\pi`$, substitute $`dk=d\theta/\theta'`$. There $`|\zeta_{i-1}|`$ changes at most by the factor $`e^{2\pi\varepsilon/(1-\varepsilon)}`$, and $`v_i`$ by at most $`\eta=4\pi D_*/(K(1-\varepsilon))`$. So
```math
\frac{\int|\zeta_i|^{-1}dk}{\int|\zeta_{i-1}|^{-1}dk}\le\Phi(v_i(k'))\,\frac{(1+\varepsilon)\,e^{2\pi\varepsilon/(1-\varepsilon)}}{(1-\varepsilon)(1-\varkappa\eta)} .
```
As $`K\to\infty`$ the last factor tends to 1, uniformly in $`i,m,x`$ and the signs, so the quotient is $`\le q`$ for $`K\ge K_0`$. The intervals have length at most $`2\pi/(g_i(1-\varepsilon))`$, so the covering in step (iii) of the text works as before. $`\square`$

### 5.4 An independent proof of the result for V = λμ<sup>2</sup>

This proof uses Lemmas 5–8 of the text but not Sections 3–5. The scheme is that of Simon and Zhu (J. Funct. Anal. 140 (1996), pp. 542, 549–555), who used it for $`\cos(x^\nu)`$: a rate of convergence of the density of states gives the Lyapunov exponent as a limit for almost every energy, and from this the result for almost every boundary condition. I have not found it applied to $`\lambda\mu^2`$.

1. *The limit system.* Let $`G=\prod_pℤ/p^2ℤ`$ with Haar measure and the ergodic rotation $`x\mapsto x+1`$. Put $`V_x(j)=\lambda`$ if $`x_p+j\not\equiv0`$ mod $`p^2`$ for all $`p`$, and $`V_x(j)=0`$ otherwise. Almost surely $`V_x`$ has arbitrarily long runs of zeros and is not zero, so it is not periodic. By Kotani's theorem of 1989 (as stated in Damanik's survey, arXiv:math-ph/0605054v1, 17 May 2006, Theorem 9, p. 17) the Lyapunov exponent $`\gamma(E)`$ is positive for almost every $`E`$. By the Thouless formula $`\gamma(E)=\int\log|E-E'|\,dk(E')`$, where $`dk`$ is the density of states.
2. *The potential itself.* $`\frac1N\log|\psi_E(N+1)|=\int\log|E-E'|\,d\nu_N(E')`$, where $`\nu_N`$ is the normalised counting measure of the eigenvalues of $`H_{[1,N]}`$.
3. *Frequencies of patterns, with a rate.* Let $`1\le L\le\log N`$, $`P=\frac18\log N`$, $`W=\prod_{p\le P}p^2\le N^{0.35}`$. The primes $`p\le P`$ produce the same law for $`(\mu^2(n+j))_{|j|\le L}`$ ($`n`$ uniform in $`\{1,\dots,N\}`$) and in the limit system, up to an error $`O(W/N)`$. Larger primes matter with probability $`O(L/P+LN^{-1/2})`$. So the total variation distance of the two laws is $`\le CL/\log N`$.
4. *Density of states.* By Jackson's theorem a 1-Lipschitz function on $`[-2-|\lambda|,2+|\lambda|]`$ is within $`C/L`$ of a polynomial $`f`$ of degree $`\le L`$. The number $`f(H)(n,n)`$ depends only on the pattern in $`[n-L,n+L]`$. With $`L=(\log N)^{1/2}`$, the Wasserstein distance satisfies $`W_1(\nu_N,dk)\le C(\log N)^{-1/2}`$.
5. *Averaging over $`E`$.* For a compact interval $`I`$, $`\int_I\bigl|\log|E-E'|-\log|E-E''|\bigr|dE\le Ch(1+\log^+(1/h))`$ with $`h=|E'-E''|`$. Hence

   $`\displaystyle \Bigl\|\tfrac1N\log|\psi_E(N+1)|-\gamma(E)\Bigr\|_{L^1(I)}\le C(\log N)^{-1/2}\log\log N .`$
6. *All scales.* For $`N_k=\lceil\exp(k^4)\rceil`$ these norms are summable, so for almost every $`E`$ one has $`\frac1{N_k}\log|\psi_E(N_k+1)|\to\gamma(E)>0`$. As in Section 4 of the text, (2.3) carries this to all $`n`$, because $`N_{k+1}/N_k\le\exp(C(\log N_k)^{3/4})`$. This gives (1.3) for every $`\kappa<1/4`$. Lemmas 7 and 8 finish the proof. $`\square`$

*Why this does not reach $`\lambda\mu`$.* The frequencies of the sign patterns of $`\mu`$ are not known to converge. For every possible limit measure Kotani's theorem gives a positive exponent for almost every energy, but compactness gives no rate, and Borel–Cantelli needs one. Proposition 10 of the text supplies such a rate.

## 6. Attempts to break the statements numerically (not proof)

- *Lemma 5.* The sign of $`X_{ab}`$ was checked in rational arithmetic ($`b=4`$, all $`a`$). The integral divided by $`\pi`$ equals 1 to about 38 digits for 13 pairs $`(a,b)`$.
- *(2.2).* 28 pairs and 5 values of $`\delta`$: the measure is at most 0.233 of the bound.
- *Lemma 8a.* 55277 adversarial products: the left side is at least 2.67 times the right side.
- *(3.1), (3.3).* Relative errors $`3\cdot10^{-15}`$ and $`9\cdot10^{-14}`$.
- *(3.4), values chosen as badly as possible.* At each step the value was taken from $`\{\pm0.5,\pm0.75,\pm1,\pm1.5,\pm2\}`$ so as to make the integral largest, for $`K=4,6,8,12,16,32`$. The quotient of consecutive integrals tends to 0.9814, below $`q_0=0.98490`$. The worst value is always the smallest one, $`|V|=c_0`$.
- *Proposition 9.* With random $`V`$ to the left of $`x\in\{0,37,500,3000\}`$, the mean logarithmic growth per isolated place is 0.14. This is the average of $`\frac12\log(1+\lambda^2/(4-E^2))`$. The measure of the bad set decreases with $`m`$.
- *Lemma 11.* Exact computations for $`(K,m)=(4,1),(4,2),(4,3),(5,1),(6,2),(7,2),(12,1)`$ confirm the congruences and the bound for $`Q`$. For $`K=4`$, $`m=1`$, $`N=10^{10}`$: $`T=1874`$, and 1836 values of $`l`$ are good; the proof needs 937.
- *$`V=\mu`$.* For 256 energies in $`[-1.98,1.98]`$ the smallest value of $`\frac1n\log R_E(n)`$ at $`n=3\cdot10^6`$ is 0.065.
- *$`V=\mu^2`$ (5.4).* The $`L^1`$ distance of $`\frac1N\log|\psi_E(N+1)|`$ from its value at $`10^7`$ is .0147, .0033, .0008, .0003 for $`N=10^3,\dots,10^6`$.
- *A test of 5.4 that can fail.* For $`V=\mu^2`$ and $`N=2\cdot10^6`$ the growth rate on $`[1,N]`$ was compared with $`\int\log|E-E'|\,dk(E')`$, where $`dk`$ was computed from the numbers $`10^{12}+1,\dots,10^{12}+N`$. The mean difference over 236 energies in $`[-1.9,2.8]`$ is 0.00012. After a random permutation of $`V`$ it is 0.030.

## 7. Literature

### 7.1 Nearest known results

**Theorems of the same type for other fixed potentials.** Each gives pure point spectrum on an interval for almost every boundary condition (for Stolz 1997: almost every coupling).

| Source and place read | Potential | Remark |
|---|---|---|
| Simon, Zhu, J. Funct. Anal. 140 (1996), Theorem 4.1, p. 555 | $`-d^2/dx^2+\cos(x^\nu)`$, $`0<\nu<1`$, on $`(-1,1)`$ | exponential decay. The authors credit the pure point part to unpublished work of Kirsch and Stolz, and the decay to Stolz's thesis (1994). Another proof: Last, Simon, J. Funct. Anal. 154 (1998), p. 514 |
| Remling, Helv. Phys. Acta 71 (1998), pp. 200–202, Theorem 2.1 | built for this purpose, $`V(n)=O(n^{-c})`$, on $`[-2,2]`$ | p. 200 also contains the analogue of Proposition 3. Continuous case: Comm. Math. Phys. 186 (1997) (abstract only) |
| Krüger, Contemp. Math. 552 (2011), Theorem 1.2, p. 110; Frank, Larson, arXiv:2108.05083v2 (13 Dec 2022), Proposition 1.2(3), p. 3 | $`\lambda n^{-\alpha}\cos(\pi\omega n^\beta)`$, $`1<\beta<2`$, $`0<\alpha<(2-\beta)/2`$, on $`[-2,2]`$ | decay $`\exp(-n^\varepsilon)`$ for some $`\varepsilon>0`$ (Krüger, Remark 1.4). Both papers also contain the analogue of Proposition 3. Frank and Larson correct the proof of one lemma (Appendix A) |
| Gordon, Math. Notes 48 (1990), and Kirsch, Molchanov, Pastur 1990 and 1992 (reviews only); Last, Simon 1998, Theorem 2.1, p. 518; Gordon, Holt, Laptev, Molchanov, J. Math. Phys. Anal. Geom. 4 (2008), Theorem 1.5 | high barriers | unbounded potentials. Gordon was the first (Last, Simon 1998, p. 514) |
| Stolz, J. Funct. Anal. 146 (1997), Theorems 1, 2, pp. 417–418 | bounded, long barriers | only energies in gaps of a comparison operator |

**Results on the Moebius function.**

| Source and place read | What it proves | Why it does not give Theorem 1 |
|---|---|---|
| Bourgain, arXiv:1012.5217v1 (23 Dec 2010), Theorem 1 and (3.15) | $`\limsup\frac1n\log^+\lvert\psi_n\rvert>0`$ for almost every $`E`$. By (3.15), for every $`\varepsilon`$ there is $`b_\varepsilon>0`$ with $`\lvert\psi_E(\ell+1)\rvert\ge e^{b_\varepsilon\ell}`$ outside a set of measure $`\varepsilon`$, for all $`\ell>\ell_\varepsilon`$ | no rate in $`\varepsilon`$, so no Borel–Cantelli and no bound at all scales |
| Remling, Ann. of Math. 174 (2011), Theorem 1.1, p. 127 | finitely many values and absolutely continuous spectrum imply eventually periodic | only excludes absolutely continuous spectrum |
| Krüger, arXiv:0904.4226v1 (27 Apr 2009), Theorem 4.1, pp. 6–7 | limsup of $`\frac1{N_j}\log\lVert T_E(N_j)\rVert`$ for almost every $`E`$, if the pattern frequencies converge along $`N_j`$ | only a limsup, nothing on localization |
| Dal Negro et al., arXiv:2208.10239v2 (9 Dec 2022), abstract | numerics for Moebius and Liouville potentials: all eigenmodes strongly localized | no proof |

Cellarosi and Sinai (Bull. Math. Sci. 1 (2011), introduction) quote Bourgain's theorem and repeat that localization is not known.

**From almost every energy to almost every boundary condition.** Simon, Wolff, Comm. Pure Appl. Math. 39 (1986), Theorem 2, p. 76; del Rio, Simon, Stolz, Math. Res. Lett. 1 (1994), Corollary 3.2; for the doubling map Damanik, Killip, arXiv:math-ph/0405061v2 (30 Dec 2014), Corollary 1, p. 2; Kotani 1986 (review only). The ergodic results hold for almost every member of a family, not for the single sequence $`\mu`$.

**Also read; none of these gives the theorems.** Molchanov, Zheng, J. Spectr. Theory 7 (2017), Theorem III, p. 761, and Corollary 6.5 (general criterion with a sequence of barriers, see 7.2). Becker, Yang, arXiv:2610.31637v1 (22 Oct 2026), Proposition 2.1, p. 3 (dimension at least 2). Avila, Damanik, arXiv:2606.12121v1 (10 Jun 2026), Theorem 1.1, p. 1 (generic bounded potentials, nothing for a given one). Damanik, Gan, arXiv:1003.1695v3 (3 May 2010), pp. 1–3 (limit-periodic potentials on the whole line; $`\mu^2`$ is not a uniform limit of periodic sequences). Simon, Spencer, Comm. Math. Phys. 125 (1989), and Simon, Stolz, Proc. AMS 124 (1996) (no pure point result).

### 7.2 Why the known criteria do not apply here

- *Comparison operators with gaps (Stolz 1997).* Every long interval contains long runs of zeros (Chinese remainder theorem). So every comparison operator has $`[-2,2]`$ in its spectrum.
- *Local gaps (Krüger 2011, Theorem 2.2, p. 112).* On a window of length $`N`$ he needs an operator close to $`H`$ without spectrum within $`N^{-(1-\varepsilon)}`$ of $`E`$. More than half of a window of (P) is one run of zeros. So each $`E\in[-2,2]`$ is within $`C/N+1/(2N^{1-\varepsilon})`$ of the spectrum of every such operator, and for large $`N`$ no window of (P) has a local gap.
- *Convergence of the pattern frequencies with a rate (Simon and Zhu 1996).* This works for $`\lambda\mu^2`$ (5.4). For $`\mu`$ not even convergence is known.
- *Barriers that must be good one by one (Remling 1998; Molchanov and Zheng 2017; Becker and Yang 2026).* Every barrier that is used must be good for the given energy from some point on. A window of level $`m`$ is bad on a set of measure about $`e^{-cm}`$, and the measures of all bad sets must have a finite sum. So at most about $`e^{cm}`$ windows of level $`m`$ can be used, and the logarithm of the growth they give is about $`e^{cm}`$. Windows of level $`m`$ are guaranteed only from the distance $`\exp(\Lambda^m)`$ on, and the growth must beat this distance. That would require $`\Lambda\le e^c`$. In the text $`e^c<2\le\Lambda`$. Better constants do not help (explanation, not a proof): the arithmetic forces $`\Lambda\ge K`$, the exceptional measure cannot be much smaller than $`(1+v^*)^{-m}`$, and the averaging needs $`K\ge6(1+v^*)^2`$. Remling can choose the free distances between his barriers; here the potential is given.

Proposition 10 avoids the last difficulty. It uses all windows and allows a small proportion of them to be bad. This is where the text goes beyond the criteria I could read. Bourgain's Lemma 6 [Lemma 4 in the cited version] (quoted by him from Bourgain 2000) has a similar purpose, but it needs decay that is exponential in the length of a block. Here a window of length $`K^m`$ gives only $`e^{cm}`$.

One caution: Gordon, Holt, Laptev and Molchanov announce without proof (p. 119, "One can prove also") a result, their Theorem 1.5(b), that seems to need a similar averaging of losses. So the idea of Proposition 10 should be claimed carefully.

### 7.3 Recommended sentences

*On novelty:*

> Bourgain's question concerns the operator (1.0), that is the boundary condition $`\psi(0)=0`$, and it remains open. We prove pure point spectrum, with eigenfunctions decaying like $`\exp(-n^{1-o(1)})`$, for Lebesgue almost every boundary condition. Theorems of this type are known for other fixed bounded potentials: for $`\cos(x^\nu)`$, $`0<\nu<1`$ (Kirsch and Stolz, unpublished; Stolz 1994; Simon and Zhu 1996, Theorem 4.1; Last and Simon 1998), for potentials $`O(n^{-c})`$ built for this purpose (Remling 1997, 1998), and for $`\lambda n^{-\alpha}\cos(\pi\omega n^\beta)`$, $`1<\beta<2`$, $`0<\alpha<(2-\beta)/2`$ (Krüger 2011; Frank and Larson 2024). For random potentials and for the doubling map see Kotani 1986, Simon and Wolff 1986, and Damanik and Killip 2005, Corollary 1. We do not know of an earlier theorem of this kind for the Moebius potential or for another potential supported on the squarefree numbers. Known before for the Moebius potential were the absence of absolutely continuous spectrum (Remling 2011, as Bourgain remarks) and $`\limsup\frac1n\log^+|\psi_n|>0`$ for almost every energy (Bourgain 2010, Theorem 1; compare Krüger 2010, Theorem 4.1).

*On $`\lambda\mu^2`$:*

> For the special potential $`\lambda\mu^2`$ the frequencies of all patterns are known with a rate. There the method of Simon and Zhu 1996, Kotani's theorem on potentials with finitely many values and Lemmas 5–8 already give pure point spectrum for almost every boundary condition. Sections 3–5 are needed because Theorem 2 assumes nothing on the signs and values at the squarefree numbers.

*On methods:*

> The outline of the proof is that of Remling 1998; compare Krüger 2011. Lemma 5 is contained in Simon (arXiv:math/0603099v1, Theorem 2.1 and (2.7)), who presents it as an analogue of Carmona's formula for Jacobi matrices. Lemma 7 is Ruelle's argument (Last and Simon 1999, Theorems 8.1–8.3). Lemma 8 is the argument of Simon and Wolff 1986, Theorem 2; see also del Rio, Simon and Stolz 1994, Corollary 3.2. For Proposition 3 compare Remling 1998, p. 200, and Krüger 2011, p. 110. Averaging over the phase on free stretches is used for sparse potentials by Kiselev, Last and Simon 1998 and by Zlatoš 2004. Criteria for pure point spectrum from rare deterministic barriers, for almost every boundary condition or coupling, are due to Gordon 1990, Kirsch, Molchanov and Pastur 1990, Stolz 1997, Kirsch, Molchanov, Pastur and Vainberg 2003, and Molchanov and Zheng 2017. In the criteria that we could read, the barriers must be good one by one, and strong compared with the growth of the distances. A lemma on good blocks with a similar purpose is Lemma 6 [Lemma 4 in the cited version] of Bourgain 2010.

*What may be called new, as far as I found:* Proposition 9 (a barrier with exceptional set $`e^{-cm}`$, uniform in the values at the isolated places and in $`V`$ elsewhere), its combination with (2.2), whose constant does not depend on the distance, and Theorems 1, 2 and 4. For Proposition 10 see the caution in 7.2.

### 7.4 What I could not read

- **Bourgain, Positive Lyapounov exponents for most energies, Lecture Notes in Math. 1745 (2000), 37–66.** Closed. Krüger (2011, p. 110) writes that Bourgain's proof there is closest to his own. The abstract, which I saw only in a garbled copy, speaks of positive Lyapunov exponents for $`\lambda\cos(2\pi n^\rho\omega+\theta)`$, $`1<\rho<2`$. It is a different potential, but the lemma on good blocks there should be compared with Proposition 10.
- **Kirsch, Molchanov, Pastur and Vainberg, Markov Process. Relat. Fields 9 (2003), 687–708.** Only the abstract is open. I read the later general form of the criterion (Molchanov–Zheng) instead. The full paper should be read before Theorem 4 is called new as a criterion.
- Remling, Comm. Math. Phys. 186 (1997) (abstract only); Stolz's thesis (1994); Gordon, Comm. Math. Phys. 164 (1994) and Math. Notes 48 (1990); Kirsch–Molchanov–Pastur 1990 and 1992; Kotani 1986 and 1989; Carmona 1983; Lecture Notes in Math. 1581. For these I used reviews or the quotations in the papers listed above.

### 7.5 Search record (30 December 2026)

- Papers citing Bourgain's paper: none in Crossref, OpenAlex, OpenCitations and Semantic Scholar. A web search found one, Cellarosi and Sinai 2011.
- Papers citing Krüger 2011, Bourgain 2000, Remling 1997, and Simon and Zhu 1996: nothing closer than 7.1.
- arXiv: no paper on Schroedinger operators with Moebius, Liouville, von Mangoldt, squarefree or $`ℬ`$-free potentials besides those in 7.1.
- Hexagon: nothing for "Moebius Schrodinger", "squarefree Schrodinger", "sparse potential" or "almost every boundary condition localization". Three papers on Anderson localization, all quasi-periodic.
- zbMATH Open and web searches: nothing closer than 7.1.

## 8. Remarks on this audit

I did not open any other text of the author or any other report on this question. Project Euclid, the Wayback Machine, Springer and the pages with Bourgain's papers refused my requests or asked for a browser check, and OpenAlex refused further queries after its free daily budget was used. I did not try to get around this. E-Periodica was read through the link that it offers for automated clients.
