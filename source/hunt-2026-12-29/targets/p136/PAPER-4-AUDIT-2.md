# Audit 2 of the paper "Drift of the actions of the KdV, NLS and Benjamin–Ono equations on the circle under analytic Hamiltonian perturbations which are not local"

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper; the same agent had written one of the reports on each of the Parts 6, 7 and 9 of the note, and the last step in the proof of Proposition 4.5 of the paper follows a second derivation in the last of these reports. No human has checked the paper or this report. The object is the paper `papers/p136-drift-of-actions-non-local-perturbations.tex` in the version before the corrections (43 pages, sha256 of the .tex `2d8c15d7646ca8b4...`); line numbers refer to that version. The part of this auditor: Section 4, that is, the proofs of Theorem 1 and Corollary 2. Findings F1 to F4 and the optional remarks 1 and 2 are carried out in the published version, partly in other words. The programs are in `checks/paper-4-audit-2/`. sha256 of the original report: `9605e0a7a91d2e4473d9f975e86c18eda65b28993f0d3fb676659dbc5da3e3b2`.*

**Part:** Section 4, Theorem 1, Corollary 2, line by line; the statement of Proposition 3.3; the rest as a reader.

**Object:** `p136-drift-of-actions-non-local-perturbations.tex`, sha256 `2d8c15d7646ca8b497b9069ac135daccae63a9fc01381f5d9277a2d7ae99fed1`, and its PDF (43 pages). Line numbers below are those of this .tex.

**Date and author:** 31 December 2026, an AI agent who had no part in writing the paper. No human has checked this report.

## 1. Result

**I found no mathematical error and no gap in Section 4, in Theorem 1, in Corollary 2 and in Proposition 3.3.** There are four findings. All four concern single phrases, and all are cosmetic.

| Statement | Verdict |
|---|---|
| Theorem 1 | VALID |
| Corollary 2 | VALID |
| Proposition 3.3 | VALID WITH MINOR FIXES (F1: one clause in the hypothesis (3.14)) |
| Lemma 4.1 | VALID (F2 concerns one sentence of its proof) |
| Lemma 4.2 | VALID (F3 concerns the sentence which introduces $`V_3`$) |
| Remark 4.3 | VALID |
| Lemma 4.4 | VALID |
| Proposition 4.5 | VALID |
| Lemma 4.6 | VALID |
| Lemma 4.7 | VALID |
| Lemmas 3.1, 3.2, 3.5, Remark 3.4, (N1)–(N3), which Section 4 uses | VALID |
| **The paper as a whole** | **VALID WITH MINOR FIXES** (wording only) |

For the paper as a whole this rests on my part and on three readings of the rest (Sections 1, 2, 5, 6, 7), in which I found no contradiction. I give no verdict on the single statements of those sections; auditors 1 and 3 have them.

**How I worked.** I passed Section 4 five times and re-derived every formula by hand. I opened the quoted sources. I wrote my opinion down before I looked at the public notes and their audits. I am not completely independent of the text: I was one of the auditors of Parts 6, 7 and 9, and the contour integral in Step 6 of Proposition 4.5 follows a second derivation in my report on Part 9. For this reason I checked Step 6 also in the other way (Section 6, B) and numerically.

## 2. Findings

**F1. Hypothesis (3.14) of Proposition 3.3; l. 729–732, also l. 1190 and l. 1355. Cosmetic.** (3.14) is demanded for $`0<\varepsilon<1`$. But $`8\le\beta\le\ell=\log\frac1\varepsilon`$ is impossible for $`\varepsilon>e^{-8}`$, so read literally no functions $`\rho,\kappa,\beta`$ satisfy the hypothesis. The numbers (4.33) for KdV satisfy $`\beta\le\ell`$ only for $`\ell\ge4097`$, and $`\rho\le\kappa`$ only for $`\varepsilon\le\varepsilon_0(\kappa)`$; those for NLS need $`\ell\ge8`$. The assertion of the proposition is about small $`\varepsilon`$, so nothing else changes.

Corrected text: l. 729 "… which depend on $`\varepsilon`$ and satisfy, for all sufficiently small $`\varepsilon`$,"; l. 1190 "For small $`\varepsilon`$ these numbers and the fixed number $`\kappa`$ satisfy (3.14)."; l. 1355 "… and (3.14) holds for small $`\varepsilon`$."

**F2. Proof of Lemma 4.1; l. 881. Cosmetic.** The text says that $`\omega(\partial_x\nabla F(u),\cdot)`$ and $`dF(u)`$ "agree up to the sign convention". With the form $`\omega`$ of Section 4.1 they are equal. The sign matters, because (4.3) is an identity with a definite sign.

Corrected text: "For the constant symplectic form $`\omega`$ of (1.4) we have $`\omega(\partial_x\nabla F(u),\cdot)=dF(u)=d𝖯(\Psi(u))\circ d\Psi(u)`$, see Section 4.1; so the right side …"

**F3. The sentence after (4.4); l. 899. Cosmetic.** $`V_3`$ is introduced only in a ball around $`0`$ of $`\ell^2`$, but Lemma 4.2 speaks about $`V_3(I)`$ for all $`I\in(0,\infty)^E`$. By [KMMT16], Theorem 1.1, the function defined by (4.4) is analytic near all nonnegative sequences, so only the words are missing.

Corrected text: "where $`V_3`$ is analytic in the same complex neighbourhood of the set of the nonnegative sequences in $`\ell^2`$, in particular in a ball around $`0`$, and vanishes at $`0`$ to the third order."

**F4. L. 1186. Cosmetic.** "$`C'`$ denotes constants which may depend on $`\kappa`$": $`C'`$ does not occur again in Section 4. Delete it.

**Optional remarks; no change is necessary.**
1. Four conditions at four places fix $`\kappa_*`$. One sentence at l. 1186 would help the reader, for instance: "The conditions are $`\kappa_*\le\kappa_1`$, $`\kappa_*|\tilde J(P)|\le r_0`$ for all $`P`$, (3.20), and the last inequality in Section 4.10."
2. With the constants of this proof $`\kappa_*`$ is extremely small, like $`\varepsilon_0`$: the last condition for $`j_1`$ in Step 6 needs $`\lambda_{j_1}\ge46.25`$, so $`j_1>2^{46}`$, and $`C_1`$ contains the factor $`1/\rho_{j_1}>2^{267}`$. One could add this at l. 1671: "The numbers $`\varepsilon_0`$ in the theorems, and the number $`\kappa_*`$ which our proof of Theorem 1 gives, are extremely small".
3. Some letters have two meanings: $`q`$ (the number 1536; the square root in the proof of Lemma 4.4; the function $`q(z)`$ in Step 6) and $`\lambda`$ (the spectral parameter; $`\log_2(\ell+1)`$ in 4.9). I found no place where this is ambiguous.

## 3. Answers to single questions

**(a) 4.1, 4.2: quoted theorems, normalisations, Lemma 4.1.** All numbers, hypotheses and normalisations agree with the sources (versions in Section 8).
- [HK14], Theorem 3.2 is stated for real $`p\in[-1,\infty)`$, so (B1) and (F1) are covered for every $`p\ge0`$. (B2)–(B4) are its parts (ii)–(iv). Also (3.7), Sections 3.2 and 3.6, (4.1) and Problem 4.18 are quoted correctly.
- Sign: [HK14] uses the basis vector $`\sqrt2\sin(-2\pi nx)`$, so $`\Psi`$ is their map followed by $`v_{-n}\mapsto-v_{-n}`$, and (4.1) has the opposite sign to their (3.7). This is right. The test with $`u_t=-u_{xxx}`$ gives $`\frac d{dt}\hat u_n=(2\pi n)^3\hat u_{-n}`$, as (4.1) says.
- [KMMT16] has the same equation, bracket and period. Theorems 1.1 and 2.3(iii), (2.4), (2.6), (4.3), Lemmas 4.2–4.4 and Proposition 4.5 are quoted correctly, and the actions are the same functions of $`u`$.
- Lemma 4.1: (4.3), (F2), the constant norm and $`|\dot I_n|\le C\varepsilon I_n`$ are correct. The bound for the derivatives in (F1) follows from the compact embedding $`H^{p+1}\subset H^p`$. The proof that $`F`$ is not local is correct: the lowest degree is $`2+2\cdot64=130`$, each monomial of this degree contains 65 modes, and $`u=\cos2\pi x`$ excites one.

**(b) 4.3–4.6: Lemmas 4.2 and 4.4, Remark 4.3.** Correct. The two lemmas need no smallness of $`I`$.
- The argument for joint analyticity in $`(\lambda,I)`$ is complete. Away from $`(-\infty,\lambda_0]`$ and the gaps, $`w`$ is continued along paths on which $`𝔇^2\ne4`$. Cauchy's formula over fixed circuits gives $`(w-\pi k)^2`$ near the $`k`$-th gap, $`w^2`$ near $`\lambda_0`$ and $`w^2-\lambda`$ near $`\infty`$. At points of $`(-\infty,\lambda_0)`$ the two continuations of $`w`$ are opposite, so $`w^2`$ is analytic there.
- What follows is exactly what the contraction of the circuits needs: $`\dot w=O(z^{-3})`$, $`z\dot w`$ is analytic at $`z=0`$, and $`|\dot w|\le C|(\lambda-\lambda_k^-)(\lambda-\lambda_k^+)|^{-1/2}`$ near an open gap.
- I recomputed (4.8)–(4.16), in particular the factors $`-48`$ and $`8𝗋_n`$, and the signs in (4.10).
- Remark 4.3: the places in [KMo18] (Lemmas 3.2 and 4.11, Theorem D.1(ii)), [KK16] ((2.14), (2.25), Lemma 4.1) and [KST13] (Remark 1.2) contain what the paper says. The credits are fair.

**(c) 4.7: Proposition 4.5.** Correct, with $`\kappa_1,j_1,C_1`$ absolute, so uniform in $`m`$, in $`\kappa`$ and in the number of open gaps.
- Hypothesis $`I_n\le15\kappa\rho_{j(n)}`$: the number 15 enters only through absolute constants, in (4.19), in (4.25), in $`\delta_n^2\le C\kappa\rho_j`$ and for the modes $`k\in E_\ge`$. For these (N3) gives $`\rho_{j'}\le2\rho_j`$, hence $`I_k\le30\kappa\rho_j`$, as the text says.
- Step 6, geometry. Let $`x=\theta n_0\ge10`$. Then $`0.2\pi x-0.1\ge\frac x2`$. (4.28) needs $`0.005\pi x\ge\frac1{20}`$, which holds for $`x\ge3.2`$. The inequality $`0.4\pi x+0.15\le0.405\pi x`$ holds for $`x\ge9.55`$.
- Step 6, the function $`𝖦`$. The zero of $`w_<-x`$ in the disc is unique and simple by Rouché's theorem, the residue is $`G_<`$, and $`|𝖦(x_n)-𝖦(\pi n)|\le C\kappa^{5/2}\rho_j`$. The length of the circle and the factor $`1/\varrho`$ are taken into account correctly.
- Step 6, the constant: $`2\pi/\varrho=2/(0.145\,\theta n_0)=13.8/(\theta n_0)\le14/(\theta n_0)`$. The chain of inequalities for $`\log_2\Xi_j`$ is right, and $`\Xi_j\le2^{-\lambda_j^2/4}\le\rho_j`$ for $`j\ge j_1`$.
- There is no circle: $`j_1`$ depends only on inequalities for $`\lambda_j`$, and $`\kappa_1`$ and $`C_1`$ are chosen after it.

**(d) 4.8 and 4.10: Lemma 4.6, sign and size of the change.** Correct.
- The recursion gives $`\psi_3\simeq-u^2`$, $`\psi_5\simeq u_x^2+2u^3`$, $`\psi_7\simeq-(u_{xx}^2+10uu_x^2+5u^4)`$. The coefficient of $`\lambda^{-1}`$ in $`w^6`$ is $`-\frac6{64}𝒥_2+\frac{15}{64}(\int u^2)^2`$. The factor in (4.30) is $`\frac{640}3\cdot\frac3{16}=40`$, and the error is $`O(\kappa^{5/2})`$.
- $`𝖭(Y_0)+𝖭(Y_1)=15494016\ge14.5\,𝖰`$; $`\sum4^{-j}(2j+1)^2=\frac{164}{27}`$; $`\frac3{22}\cdot14.5-\frac9{44}\cdot\frac{164}{27}=\frac{97}{132}\ge\frac23`$; $`160\pi^2\cdot\frac23=1052.8\ge1000`$. So $`𝒥_2`$ decreases, and by at least $`\kappa^2`$. (In the limit $`\varepsilon\to0`$, $`\kappa\to0`$ the size is about $`1.86\cdot10^9\,\kappa^2`$.)

**(e) 4.9–4.11: the application of Proposition 3.3.** All hypotheses hold for small $`\varepsilon`$.
- (3.14): see F1. (3.17): $`\beta_j\le64(j+1)^{1/2}\le\beta`$, $`𝖼_j\le(j+1)^{1/2}\le K^{1/2}`$, and $`\rho\le\rho_j`$ because $`j+1\le K\le\ell`$. (3.20): from (4.35) and the formula for the second derivatives. There $`\kappa\tilde J_n\le9\kappa\rho_j`$, inside the hypothesis (4.17).
- (4.34) is right: $`\frac6{1536}=\frac2{512}`$, and $`q=1536`$, $`A=1`$ fit (3.21).
- (A1)–(A4) are proved inside Proposition 3.3. I re-derived this, with the powers of $`\rho`$: $`r_e=\rho^{(A+1)\beta/2}\le\rho^8`$ and $`K_{𝖼}^{15}=K^{75/4}\le\ell^{20}`$; also (3.16) and (iv).
- $`𝒱_\kappa`$: $`v_n^2+v_{-n}^2=2I_n\le30\kappa\rho_j`$ is the same as $`J_n\le15\rho_j`$, which is (3.22); at $`b_m`$ use $`\rho\le\rho_m`$. $`𝒦_\kappa`$ is compact in $`C^\infty`$ and does not depend on $`\varepsilon`$; $`C_p`$ depends only on $`p`$.
- Theorem 1(ii): $`P_{y_0}`$ grows from at most $`0.02`$ to at least $`0.33`$, so $`I_n`$ changes by at least $`0.62\,\kappa`$.
- The time (1.7): $`\sigma_1\le\varepsilon^{-1}\ell^{41}\rho^{-90\beta}`$, whose logarithm is $`\log\frac1\varepsilon+O(\ell^{1/2}(\log\ell)^2)`$.
- Convergence of $`u^\varepsilon(0)`$: (4.39) follows from (A2). $`P^*`$ exists because closed bounded convex sets are weakly compact, and $`P_0\to P^*`$ by uniform convexity. The mode $`b_m`$ contributes at most $`C_pK^{3p+2}\kappa\rho\to0`$. The convergence holds in every $`H^p`$.

**(f) Lemma 4.7 and Corollary 2.** Correct. In the lemma $`𝒳`$ is Lipschitz in the $`L^2`$ norm on bounded subsets of $`H^1`$ by (F1) with $`p=0`$, and $`(u_1+u_2)_x`$ is bounded. In the corollary $`\kappa\le\frac12`$ gives $`0.6\kappa\ge\kappa^2=\delta`$.

**(g) Numerical test.** Done, see Section 7. The second derivative of $`H_K`$ in the actions is $`-6\,\mathrm{Id}`$ plus entries of size at most $`0.04\,|I|`$, and the differences of the frequencies are smaller than the bound (4.18).

**General questions.** No constant is used before it is chosen. No sentence about KdV is stronger than what is proved; I checked this for the abstract, for the text after Theorem 1 and Corollary 2, for comments (1)–(4) and (6) of the introduction, and for Section 7.

## 4. Proposition 3.3 where it is applied

| | KdV, Section 4.9 | NLS, Section 5.3 | Benjamin–Ono, Section 6.4 |
|---|---|---|---|
| $`A`$, $`q`$, $`\beta`$ | $`1`$, $`1536`$, $`64(\ell+1)^{1/2}`$ | $`3`$, $`64`$, $`8`$ | $`1`$, $`48`$, $`8`$ |
| $`\rho`$ | $`2^{-(\log_2(\ell+1))^2/8}`$ | $`\ell^{-(2p+3)}`$ | $`\ell^{-(2s+3)}`$ or $`\exp(-\ell^{1/2})`$ |
| $`\kappa`$ | fixed | $`\rho^2\ell^{-5}\ge\rho^3`$ | fixed |
| $`\rho_j`$ | $`2^{-\lambda_j^2/8}`$ | $`\max(2^{-j},\rho)`$ | $`\max(2^{-j},\rho)`$ |
| $`𝖼_j`$ | $`\beta_j/64`$ | $`1`$ | $`1`$ |
| $`\omega_n`$ | $`6`$ | $`6`$ | $`6`$ or $`12`$ |
| $`\Phi`$ and (3.20) | $`V_3(\kappa\tilde J)/(1536\kappa^2)`$; Proposition 4.5 | $`V_3(\kappa\tilde J)/(64\kappa^2)`$; $`\lvert\partial_P\Phi\rvert\le C\kappa K^{5/2}\le\rho/200`$ | $`\Phi=0`$ |
| power of $`\rho^{-1}`$ in (iv) | $`90\beta`$ | $`1440`$ | $`720`$ |

In all three cases (3.14), (3.17) and (3.20) hold for small $`\varepsilon`$.

## 5. On what the constants depend

| Statement | Constants |
|---|---|
| Lemma 4.1 | $`C`$ depends on $`\lVert u(0)\rVert_0`$ |
| (4.5) | $`r_0`$, $`C`$ absolute |
| Lemmas 4.2, 4.4 | exact identities, no constants |
| Proposition 4.5 | $`\kappa_1`$, $`j_1`$, $`C_1`$ absolute |
| Lemma 4.6 | absolute |
| Proposition 3.3 | the bound for $`\varepsilon`$ depends only on $`A`$, $`q`$ and the functions $`\rho,\kappa,\beta`$ |
| Theorem 1 | $`F`$ and $`\kappa_*`$ absolute; $`C_p`$ only on $`p`$; $`𝒦_\kappa`$, $`u_0^*`$, $`\varepsilon_0`$ only on $`\kappa`$ |
| Lemma 4.7 | norms of $`u_1,u_2`$ in $`C([0,T],H^2)`$ |
| Corollary 2 | $`𝒦`$, $`\delta`$ on $`𝒰`$; $`\varepsilon_1`$ on $`𝒰`$ and $`b`$ |

Order of choice: $`F`$; $`r_0`$; $`j_1`$; $`\kappa_1`$, $`C_1`$; $`\kappa_*`$; $`\kappa`$; $`\varepsilon_0(\kappa)`$.

## 6. Two second derivations

**A. The frequency formula (4.9), without (W4), $`𝗋_n`$ and $`\Gamma`$.** By [KMMT16], Lemma 4.4, $`-\frac14H_K`$ is the coefficient of $`\lambda^{-1}`$ in $`w^4`$. With a fixed large circle, counterclockwise,

```math
\frac{\partial H_K}{\partial I_n}=-\frac{16}{2\pi i}\oint w^3\,\dot w\,d\lambda,\qquad w^3=ℰ-G.
```

$`G\dot w`$ is even in $`z`$, analytic in $`\lambda`$ outside the open gaps (also at $`\lambda_0`$, because $`G`$ is odd) and $`O(\lambda^{-2})`$. So its integral is $`0`$. We contract the circle in the integral of $`ℰ\dot w`$ to the gaps. On the two sides of the $`k`$-th gap $`ℰ=e_k\pm i\eta`$ and $`\dot w=\pm i\dot{𝗏}`$; the terms with $`\eta`$ cancel, and by (4.10)

```math
\ointℰ\,\dot w\,d\lambda=\sum_{k\in E}(-2i)\,e_k\int\dot{𝗏}\,d\lambda=-i\pi e_n .
```

Hence $`\partial H_K/\partial I_n=8e_n`$, which is (4.9), since $`e_n=(\pi n)^3+𝗋_n`$. (A close relative is in `AUDIT-PART-8-B.md`, Section 5. I opened that report only after I had written this down.)

**B. Step 6 of Proposition 4.5 with the inverse function.** For complex $`x`$ with $`|x-\pi n_0|\le0.69\,\pi\theta n_0`$ and $`z`$ on the circle $`|z-\pi n_0|=0.7\,\pi\theta n_0`$ we have $`|z-x|\ge0.01\,\pi\theta n_0>0.3>\frac1{20}\ge|q(z)|`$. By Rouché's theorem $`w_<-x`$ has exactly one zero $`z(x)`$ inside the circle; it is simple and analytic in $`x`$. So $`𝖦(x)=G_<(z(x))`$ is analytic and bounded by $`C\kappa^{3/2}`$ for these $`x`$, and $`𝖦(w_<(c_n))=G_<(c_n)`$. By Cauchy's estimate $`|𝖦'|\le C\kappa^{3/2}/(\theta n_0)`$ for real $`x`$ with $`|x-\pi n_0|\le0.405\,\pi\theta n_0`$, so $`𝖦(x_n)=𝖦(\pi n)+O(\kappa^{5/2}\rho_j)`$. Lemma 3.2(b), applied directly to $`𝖦`$ with the radius $`0.28\,\pi\theta n_0`$, bounds the sum by $`C\kappa^{3/2}\Xi_j`$, with $`7.2`$ in the place of $`14`$. The kernel $`𝗄`$ is not needed. (The public notes argue in this way.)

## 7. Numerical tests

This is evidence, not proof. Only items 7 and 8 are exact or concern finite lists. Programs and outputs are in `checks/paper-4-audit-2/`.

1. **Hill's discriminant without finite gap formulas**, 34 digits, four trigonometric polynomials (`test_hill.py`). (B2), (W4) and (4.32) hold with relative errors at most $`7\cdot10^{-13}`$, $`7\cdot10^{-12}`$ and $`6\cdot10^{-11}`$; the gaps $`n\ge8`$ were left out. The quadratic part of $`𝒥_2`$ divided by $`-40\pi^2\sum n^2I_n^2`$ is between $`0.9985`$ and $`1.00002`$.
2. **Two and three open gaps**, Abelian integrals, actions $`0.01`$ to $`0.9`$ (`test_fg.py`). The numerical derivative of $`H_K`$ agrees with $`8e_n`$ to 12 digits or more. The Hessian is $`-6\delta_{nk}`$ plus entries of modulus at most $`0.038\,|I|`$, and $`|\partial V_3/\partial I_n|\le0.024\,|I|^2`$.
3. **The chain of the paper with all gaps open**: 449, 833 and 1345 gaps, actions up to $`15\kappa\rho_j`$, up to seven patterns, $`\kappa=10^{-2},10^{-3},10^{-4}`$ (`test_chain15.cpp`). The maximum of $`|S\cdot\partial V_3|/(\beta_j\kappa^{3/2}\rho_j)`$ is $`0.0163`$. The values are proportional to $`\kappa^2`$ and do not grow with the number of gaps.
4. **Open gaps 1, 3, 5** and $`S=D_j,Y_j`$ for nine values of $`j`$ from 1 to 100 (`test_3gaps.cpp`). The same quotient is at most $`3.1\cdot10^{-13}`$; without the cancellation its maximum would be about $`4.6\cdot10^{-7}`$.
5. **Step 6 for $`j=24,40,80,200`$** (`test_far15.cpp`). The contour integral equals the direct sum (relative difference at most $`10^{-10}`$ for $`j\le80`$, $`2.3\cdot10^{-7}`$ by rounding for $`j=200`$). The minimum of $`|w_<-x|/(\pi\theta n_0)`$ is $`0.322\ge0.29`$. The sums are at least 12 orders of magnitude below the bound with $`\Xi_j`$.
6. **Change of $`𝒥_2`$** between the end states $`\mu_0v_0`$ and $`\mu_Nv_N`$, $`m=8`$, from the expansion of $`w`$ at infinity (`test_J2.cpp`). It is $`-1.8639\cdot10^9\,\kappa^2`$. The relative difference to (4.38) is $`4\cdot10^{-8}`$ for $`\kappa=10^{-3}`$ and $`4\cdot10^{-10}`$ for $`\kappa=10^{-5}`$.
7. **Exact arithmetic** (`check_numbers.py`): moments of $`D_j`$, $`Y_j`$ for eight values of $`j`$ up to 19000, supports, $`𝖭(Y_0)`$, $`𝖭(Y_1)`$, $`\frac{97}{132}`$.
8. **(N3) for $`1\le j\le30000`$** (`check_N3.py`): the maximum of $`\log_2(\rho_{j'}/\rho_j)`$ is $`0.19`$; the proof gives $`\frac58`$.

## 8. Sources, and comparison with the public notes

**Sources opened:** Huang and Kuksin [HK14], arXiv:1309.1597v2 (23 October 2013); Kappeler, Maspero, Molnar and Topalov [KMMT16], arXiv:1502.05857v1 (20 February 2015); Kappeler and Molnar [KMo18], arXiv:1605.06690v1 (21 May 2016); Korotyaev and Kuksin [KK16], arXiv:1110.4475v1 (20 October 2011); Kappeler, Schaad and Topalov [KST13], arXiv:1110.0455v4 (14 June 2013). I took the proofs in these papers as given. The book of Kappeler and Pöschel [KP03] I did not open.

**Comparison with Parts 8 and 9.** Theorem 1 is Theorem 17 of Part 9. These differences in Section 4 are all correct:
- $`15\kappa\rho_j`$ in the place of $`9\kappa\rho_j`$, and $`30`$ in the place of $`18`$ in $`𝒱_\kappa`$, because Proposition 3.3 gives $`J_n\le15\rho_j`$;
- the contour integral in Step 6, with $`14/(\theta n_0)`$ in the place of $`10/(\theta n_0)`$;
- pure powers of $`\rho`$ in the place of powers of $`\kappa\rho`$, which changes only the constants in the exponent of the time;
- $`𝖭(S_k)\le10^7(j+1)^{7/2}`$ in the place of $`C(j+1)^4`$.

Sections 4.4–4.8 follow Section 44 of Part 8. What the audits of Part 8 asked for there (joint analyticity across the ray, the exact place in [KMMT16], the credits, $`\kappa|\tilde J|\le r_0`$) has been carried out. The audits 8-A, 8-B and 9-A do not contradict my findings.

## 9. Readability

An expert who sees the text for the first time can follow it. The paragraph at l. 1050 explains well why Proposition 4.5 is needed. I found no superfluous passage in Section 4. The densest places are Step 6 and the paragraph on joint analyticity (l. 965); both are complete.

## 10. What I did not check

- the proofs in the quoted literature;
- the proof of Proposition 2.1 as carefully as Section 4 (I recomputed its constants once, tested the elementary inequalities of Section 2 numerically in `check_section2.py`, and found no error; it is the part of auditor 1);
- Sections 5, 6 and 7, the Provenance and the bibliography line by line;
- the PDF was not compiled again; I compared the numbering and the pages of Section 4 with the .tex.
