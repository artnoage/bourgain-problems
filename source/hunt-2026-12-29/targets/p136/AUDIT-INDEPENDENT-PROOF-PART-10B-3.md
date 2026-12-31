*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of the independent proof (now `INDEPENDENT-PROOF-PART-10B.md` and `INDEPENDENT-PROOF-PART-10B-2.md`), Section 4 (Theorem 4) and the sentences on it in Sections 0, 5 and 6. All findings (F1 to F7) are carried out in the published version. sha256 of the original report: fd4c4c32a519585b706a7d96efcf4f43fa2432d353ebad4365d78db624362f40.*

# Audit 3 of the independent text on Part 10B: Section 4 (Theorem 4, strict concavity of the KdV Hamiltonian) and the sentences on it in Sections 0, 5 and 6

Auditor 3, an AI agent, 31 December 2026.

Object: `INDEPENDENT-PROOF-PART-10B.md`, 72036 bytes, sha256 `6c5587a14833d03066db8c660a9c16b3a456381179fe378769a17af5932a5260`, with the author's programs `check_*.py`.

**What I knew before.** I know Part 10A (Theorem 18: the nonlinear part of the KdV Hamiltonian is strictly concave at all actions) from an earlier audit of mine. I have not read Part 10B or the reports of its auditors, and I have not looked for any other report on this text. My verdict was written down before I opened Part 10A again.

Notation as in the text: $`E=E_3`$, $`\nu=\sqrt\lambda`$, prime $`=\partial_\lambda`$, dot $`=\partial_\tau`$ at $`\tau=0`$, $`p`$ quasi-momentum, $`W`$ quasi-energy, $`V=W'/p'`$, $`S`$ = set of the open gaps.

## 1. Result

**Theorem 4 is proved. I found no gap and no wrong statement, formula, sign or constant in Section 4.** The findings concern credits and wording only. I recomputed every line of Section 4 several times, the last time after all tests and without my notes; the result was the same each time.

| Item | Verdict |
|---|---|
| 4.1, (D1), (D3), formulas (4.1) to (4.4) | VALID |
| 4.1, (D2) | VALID WITH MINOR FIXES (two words, F5) |
| Lemma 4.1 | VALID |
| Lemma 4.2 (a), (b), (c) | VALID |
| Proposition 4.3 with Steps 1 to 5, (4.6) to (4.11) | VALID |
| 4.4 (a), (b), (c) and inequality (4.12) | VALID |
| Theorem 4 | VALID |
| Section 0, the sentences on Theorem 4 | VALID |
| Section 3.3, use of Theorem 4 for (H1), (H2) of KdV (not my part, checked in passing) | VALID |
| Section 5, the sentences on Theorem 4 | VALID WITH MINOR FIXES (F1) |
| Section 6, the sentences on Theorem 4 | VALID WITH MINOR FIXES (F1 to F4) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

None of them touches the proof. F1 to F4 should be carried out before publication, F5 costs two words, F6 and F7 are optional.

**F1. Relation to Part 10A (credit; necessary).**
*Place:* Section 6, "New, as far as I know" and the last sentence; Section 5, "Not settled", item 4.
*What is wrong:* The text says that the problem of [KMMT] is "still open" and that the bound $`-c\sum J_n^2`$ "is not proved here". Part 10A (published on 31 December 2026, commit `09c1335a`, `source/hunt-2026-12-29/targets/p136/NOTE-PART-10A.md`) proves this bound for all $`I\in\ell^2_+`$. The author could not know it.
*Corrected text, Section 6:* "*New, as far as I know* (…): Theorem 1 with its proof; Theorems 2 and 3 for all smooth data; in Section 4 the inequality $`r_n\le-12m_n`$, the inequality (4.12) for infinitely many open gaps, and the strict concavity on all of $`E_3^+`$. The strict concavity was proved independently and at the same time in Part 10A (Theorem 18), in a stronger form: $`d^2H^*(I)[h,h]\le-c(M)\sum h_n^2`$ for all $`I\in\ell^2_+`$ with $`\sum I_n^2\le M^2`$ and all $`h\in\ell^2`$. For finitely many open gaps both proofs use the same identity and the same argument for the signs ((4.6) is (53.3) with (53.4) there); the passage to infinitely many open gaps is different. [KMMT, Introduction] (2015): "The problem whether $`H^*`$ is strictly concave on all of $`\ell^2_+(ℕ)`$ is still open" ($`H^*`$ is $`H`$ minus its linear part at 0; "strictly concave" means there a bound $`-c\sum J_n^2`$, see [KMMT, (1.8)]). By Theorem 4, $`H^*`$ is a strictly concave function on the dense convex subset $`E_3^+=\ell^{3,1}_+`$, the actions of the $`H^1`$ potentials. The bound $`-c\sum J_n^2`$, $`J\in\ell^2`$, is not proved here; it is Theorem 18 of Part 10A."
*Corrected text, Section 5, item 4, end:* "… not even for one fixed $`I`$ with infinitely many open gaps. Such a bound, for all $`I\in\ell^2_+`$ and all $`h\in\ell^2`$, is Theorem 18 of Part 10A."
(The same comparison is needed for Theorems 1 to 3 and Part 10B. I have not read Part 10B.)

**F2. The tools of Proposition 4.3 are known and not credited (credit; necessary).**
*Place:* Section 6, "Due to others"; Section 7. Levermore and Bikbaev are not mentioned in the text, Krichever only for the non-degeneracy.
*What is missing:*
(i) The function $`Y=\dot W-(W'/p')\dot p`$ of Step 4 is the derivative of the quasi-energy at fixed quasi-momentum. It is the tool in the proof of Krichever's non-degeneracy theorem. It is written out in [Bi2], pages 50 and 51, (10) to (13), for the KdV equation; the idea is credited there to Krichever.
(ii) The first part of (4.6) is a case of Krichever's residue formula for the third derivatives of the $`\tau`$-function of the Whitham hierarchy, [Kr], Theorem 7.7, (7.50), page 32 (take $`dE=dp`$, $`Q=\lambda`$, twice the direction of the actions and once the KdV time: $`\sum_n\mathrm{res}_{c_n}(\dot p\,d\lambda)^2dW/(d\lambda\,dp)=\sum_nr_n\dot p(c_n)^2`$).
(iii) The count of zeros in Step 5 ("$`2P-\mu Q`$ has a zero in every gap, so all its zeros are real"), which gives $`r_n\le0`$, is the argument in the proof of the strict hyperbolicity of the Whitham equations by Bikbaev (preprint, Ufa 1988) and, independently, by Levermore (1988). See [Bi1], pages 24, 26, 27 (for the sinh-Gordon equation; the history for KdV is on pages 23, 24: a first proof of Bikbaev and Novokshenov used determinants), and Kodama, arXiv:solv-int/9709012v1, Lemma 4.1.
The inequality $`r_n\le-12m_n`$ is in none of the sources that I could read; [H] takes the sign of the coefficients from Krichever's theorem and the concavity, not from a formula. But three papers of Bikbaev with a related subject could not be opened by me (see Section 7 of this report), and the published Part 10A names them as not read, too. So "as far as I know" must stay in front of this inequality, and the three papers should be named in Section 7 of the text as not read.

**F3. The date of [H] (credit; necessary).**
*Place:* Section 6: "Huang [H, Proposition A.4, Theorem A.1] (preprint of December 2026 …)".
*What is wrong:* Both statements are already in version 1 of 25 October 2026 (Theorem A.1 on page 68, Proposition A.4 with (A.23) on page 72). December is the date of version 3 (pages 69 and 74). The statement "on the support of $`I`$ equivalent to (4.6)" is right: with $`r_n=W'(c_n)/p''(c_n)`$ and the relation $`b_n=W'(c_n)/4`$ of Section 4.1 below, the numbers $`\eta_n`$ of [H] are the $`r_n`$.

**F4. Finitely many gaps: the definiteness was known (credit and wording; small).**
*Place:* Section 6: "Non-degeneracy of the Hessian for finitely many gaps: Krichever, Bobenko–Kuksin".
*What is missing:* From the non-degeneracy, [KK] (page 4, (1.14), and page 5) concludes that the Hessian in the first $`N`$ variables is definite; see also [HK], page 15, and [H] v3, page 6. So for finitely many open gaps Theorem 4 itself was known, and what (4.6) adds there is the size of the coefficients. For the non-degeneracy Bikbaev and Kuksin, Lett. Math. Phys. 28 (1993), 115–122, should be named, as in [KMMT, page 6], [HK, page 14] and [H].

*Corrected text for F2, F3, F4 together* (Section 6, "Due to others", in the place of the sentences from "Non-degeneracy …" to "… the priority is his)"): "For finitely many open gaps the Hessian in the directions of these gaps is non-degenerate (Krichever, Bobenko–Kuksin, as reported in [KK]; see also Bikbaev–Kuksin, Lett. Math. Phys. 28 (1993), 115–122) and therefore negative definite [KK, pages 4, 5]. So for such actions Theorem 4 was known. The tools of Proposition 4.3 are known, too. The function $`Y`$, the derivative of the quasi-energy at fixed quasi-momentum, is the tool in the proof of Krichever's theorem ([Bi2, pages 50, 51]; the idea is Krichever's). The first part of (4.6) is a case of Krichever's residue formula [Kr, Theorem 7.7, (7.50)]. For the KdV equation Huang [H, Proposition A.4] has a formula for the Hessian at finite-gap actions which on the support of $`I`$ is equivalent to it and which also contains the directions of the closed gaps, and he proves coercivity there [H, Theorem A.1] (unrefereed preprint; both statements are in version 1 of 25 October 2026; I found (4.6) independently, the priority is his). The count of zeros in Step 5, which gives $`r_n\le0`$, is the argument with which Bikbaev and, independently, Levermore proved the strict hyperbolicity of the Whitham equations ([Bi1, pages 24, 26, 27])."
*To be added in Section 7:* [Kr] I. M. Krichever, *The $`\tau`$-function of the universal Whitham hierarchy, matrix models and topological field theories*, arXiv:hep-th/9205110v1 (29 May 1992). [Bi1] R. F. Bikbaev, *Hyperbolic Whitham systems and integrable equations* (Russian), Zap. Nauchn. Semin. LOMI 180 (1990), 23–35. [Bi2] R. F. Bikbaev, *On the local coordinates on the manifold of finite-gap solutions of the KdV equation* (Russian), Zap. Nauchn. Semin. POMI 210 (1994), 47–56. Not open, quoted from [Bi1]: C. D. Levermore, Comm. Partial Differential Equations 13 (1988), 495–514. Not read (no access; an inequality like $`r_n\le-12m_n`$ for finitely many gaps could be there): R. F. Bikbaev, Mat. Zametki 59 (1996), 53–61 (English: Math. Notes 59 (1996), 39–44); Algebra i Analiz 5 (1993), no. 4, 67–82; Russ. J. Math. Phys. 4 (1996), no. 1, 3–12.

**F5. Circuits (wording; small).**
*Place:* (D2): "Let $`\Gamma_n`$ be a counterclockwise circuit around $`G_n`$ that encloses no other open gap."
*What is wrong:* The circuit must also not cross $`G_0`$ or another open gap, because $`p`$ has two values there.
*Corrected text:* "Let $`\Gamma_n`$ be a counterclockwise circuit in $`D`$ around $`G_n`$ that encloses no other open gap."

**F6. Meaning of $`d^2H`$ at points of $`E_3^+`$ (wording; optional).**
*Place:* Theorem 4. $`E_3^+`$ has no interior points in $`E_3`$, and for infinitely many open gaps the points $`I+\tau h`$, $`\tau\ne0`$, need not lie in $`E_3^+`$. The statement is nevertheless clear, because $`H`$ is analytic in a neighbourhood.
*Possible addition:* "$`d^2H(I)[h,h]`$ is the second derivative of $`\tau\mapsto H(I+\tau h)`$ at $`\tau=0`$ for this analytic function $`H`$. By step (v) of the proof of Lemma 4.1 it is determined near $`E_3^+`$ by its values on $`E_3^+`$."

**F7. Section 8, numerical checks (wording; optional).**
"For a potential with twelve open gaps": the program `check_many_gaps.py` takes an even cosine polynomial of degree 12; twelve gaps are resolved, the others are negligible, but in general not closed. In `check_finite_gap.py` the line "r_n<=-12m_n: False" for $`S=\{2\}`$ is rounding: for one open gap $`r_n=-12m_n`$ exactly. The numbers given in Section 8 for Section 4 are right (I ran the programs).

**The later wording.** There is a later wording of the text, of 10:10 UTC (72212 bytes, sha256 `0a1e83634f0592cb4a0adf3b2f5bdd3a426ddefb2714b565465d0a4cc190ffe6`). I compared it with the audited version after my verdict. It differs in five lines (242, 252, 364, 368, 394 of the audited version). All these changes are right; they carry out F5 and the first half of F7. F1, F2, F3 and F4 remain to be done there, too.

## 3. The delicate points

**(a) (D1) to (D3), (4.3), (4.4).** I compared every quotation with [KMMT], arXiv:1502.05857v1: (2.4), (2.5), page 7; isolating neighbourhoods and (2.6), page 8; Theorems 2.2, 2.3, page 9; (4.3), Lemmas 4.1, 4.2, page 26; Lemma 4.3, page 27; Lemma 4.4, page 28; Lemma 4.6, page 29. The normalizations agree (period 1, $`\Delta=2\cosh F`$, $`F(\lambda_n^\pm)=-in\pi`$, so $`p=iF=n\pi`$). Sign of (4.3): on the upper side of $`G_n`$ $`p=n\pi+iv_n`$, so $`\oint_{\Gamma_n}p=-2i\int_{G_n}v_n`$ and $`I_n=\frac2\pi\int_{G_n}v_n\,d\lambda\ge0`$, as it must be. In (4.4) the factors with $`m\notin S`$ cancel, and $`p^4=F^4`$ gives $`p^2=\lambda-\frac1{4\lambda}\int q^2-\frac1{8\lambda^2}H+\dots`$, hence $`a_1=-\frac18\int q^2`$, $`a_2=-H/16`$. I checked this independently with the Riccati expansion $`w=\kappa+\sum w_k(2\kappa)^{-k}`$, $`w_1=q`$, $`w_{k+1}=-w_k'-\sum_jw_jw_{k-j}`$: $`\int w_3=-\int q^2`$, $`\int w_5=\int(q'^2+2q^3)=2H`$, which gives the same $`a_1`$, $`a_2`$.

**(b) Lemma 4.1.** (i) $`𝔹\cap\sigma𝔹`$ is convex and contains $`\mathrm{Re}\,x`$ with $`x`$, because the centre is real; so the identity theorem in $`\zeta`$ applies. (ii) $`|x_n+x_n^\circ|^2-|x_n-x_n^\circ|^2=4x_n^\circ\,\mathrm{Re}\,x_n\ge0`$, hence $`|x_n-x_n^\circ|^2\le|I_n-I_n^\circ|`$; this is the step that makes the ball in $`E`$ have radius $`\varrho^2`$, and it is right. (iii) Right: $`y^j`$ depends on $`x`$, not on the centre, and (i) makes the value independent of the choice. (iv) Holomorphy in infinitely many variables: Osgood for finitely many variables; for a general direction the truncated functions are holomorphic on one common disc, bounded by $`\sup|𝐠|`$ and pointwise convergent; so $`G`$ is continuous and holomorphic on complex lines, which is the usual definition. (v) $`(\mathrm{Re}\,I_n)_+`$ is not farther from $`I_n^\circ\ge0`$ than $`I_n`$, so $`I^+`$ lies in both balls; $`(0,\varepsilon)^N`$ is a set of uniqueness for holomorphic functions of $`N`$ variables on a connected open set; the truncations converge in $`E`$. All right.

**(c) Lemma 4.2.** $`\nabla_q\Delta=N_{12}`$; from $`N'=[A,N]`$ one gets $`-g'''+4(q-\lambda)g'+2q'g=0`$. The operator $`-\partial^3+4q\partial+2q'`$ is skew-symmetric, so $`(\lambda-\mu)\int g_\lambda'g_\mu=0`$. $`\nabla I_n=-\frac1\pi\oint g_\lambda(2\sinh F)^{-1}d\lambda`$ is right: $`\Delta^2-4\ne0`$ on $`\Gamma_n`$, and $`F`$ is analytic in $`(\lambda,q)`$ there. Passage from smooth $`q`$ to $`H^1`$: the relation $`\int g_\mu\partial_x\nabla I_n=0`$ is extended first to $`q\in H^0_0`$ by the continuity of $`\nabla I_n:H^0_0\to H^1_0`$ in (Φ2) (which holds even from $`H_0^{-1}`$), and only then used along the $`C^1`$ curve $`q(r)`$ in $`H^1_0`$. This order is right. (4.5): the arguments of the sines in $`\Delta_k`$ add up to $`\nu`$, $`\Delta_1=0`$ because of the mean value, and the only constant is a bound of $`\|q\|_{L^1}`$, which is uniform on the complex ball. (c) is right; $`H`$ is real at real points.

**(d) Proposition 4.3.** Recomputed line by line. *Step 1:* for complex $`\tau`$ only $`R`$, $`Q`$ and $`p`$ are used, not the discriminant; the closed gaps stay closed for real $`\tau`$, and all derivatives can be taken along real $`\tau`$. The edges $`\lambda_0,\lambda_n^\pm`$ are simple zeros, so they are analytic in $`\tau`$. *Step 2:* the condition at infinity fixes the coefficient of $`\lambda^g`$, and the homogeneous system has only the zero solution; $`W=4\nu^3+O(\nu^{-1})`$ has no constant term, because $`W`$ is odd across $`G_0`$. *Step 3:* $`8\pi i\,\dot a_2=-i\pi\sum\alpha_nh_n`$, so $`\partial H/\partial I_n=2\alpha_n`$; control: for $`q\to0`$ this is $`8n^3\pi^3`$. *Step 4:* at an edge the terms with $`\dot e(\lambda-e)^{-1/2}`$ in $`\dot W`$ and $`V\dot p`$ cancel, because $`V=A/a+O(|\lambda-e|)`$; so $`Y-\dot\alpha_n=O(|\lambda-e|^{1/2})`$, and the product with $`\dot p`$ is bounded. At infinity $`Y\dot p=O(\lambda^{-2})`$. Residue at $`c_n`$: $`-r_n\dot p(c_n)^2=+r_n\dot v_n(c_n)^2`$, because $`\dot p=\pm i\dot v_n`$. *Step 5:* for every real $`\mu`$ the polynomial $`2P-\mu Q`$ has degree $`g+1`$ and at least one zero in the interior of each of the $`g`$ disjoint gaps; the last zero is then real. (A common zero of $`P`$ and $`Q`$ at $`c_n`$ would only mean $`r_n=0`$; the argument allows it, and the bound excludes it afterwards.) So $`\mathrm{Im}\,V`$ has one sign in the upper half plane, the sign at infinity. The identity for $`r_n\int\sigma_n`$ and the signs of $`c_n-c_m`$ and $`\lambda-c_m`$ are right. The logical order (first all $`r_m\le0`$, then the bound) is right. For one open gap $`r_n=-12m_n`$.

**(e) 4.4.** There is no problem with infinitely many closed gaps, and none with different sets of open gaps of $`I^N`$ and $`I`$. For $`n\in S`$ only $`N\ge n`$ is used, and only the terms with $`n\le n_0`$ are kept before $`N\to\infty`$; this is allowed because all terms have the same sign. For $`n\notin S`$ the gap $`n`$ is closed for $`I`$ and for every $`I^N`$; for fixed $`N`$ and small real $`\tau`$ the sequence $`I^N+\tau h^N`$ lies in $`E^+`$ (this can fail for $`I+\tau h`$ if infinitely many gaps are open; the text avoids it correctly). Hence $`\dot\Delta^N(c_n^N)=0`$ also for the closed gaps, and $`c_n^N\to c_n`$. The zeros of $`\Delta'`$ are exactly the $`c_n`$, all simple, by (4.1), so $`\Psi=\dot\Delta/\Delta'`$ is entire. The bounds on the circles $`|\nu|=\pi(k+\frac12)`$ are right, including the estimate $`|\sqrt{\lambda'}-\sqrt\lambda|\le1`$ for a suitable root. In the last step the circle $`\Gamma_n`$ contains no other periodic eigenvalue and meets the real axis only in open bands, so $`\Delta^2-4\ne0`$ on it. The choice of the constants ($`\kappa`$, then $`N`$, then $`n_0`$) is in order. No genericity or smallness is hidden.

**(f) Is more said than proved? Is the credit fair?** The text does not say more than it proves: the domain $`E_3^+`$, the missing uniform bound and the restriction on $`h`$ are stated in Theorem 4, in Section 5, item 4, and in Section 6. $`H^*-H`$ is linear and finite on $`E_3`$, so the sentence on $`H^*`$ is right. Theorem 4 is exactly the statement (SC) of the question (I looked at the statements which the author was given for this comparison). The credits to [KK] (Corollary 1.2, Remark 5), [KMMT] and [KMol, Theorem 1.3] are right, the priority sentence on [H] is fair. Not fair yet: Krichever, Bikbaev and Levermore, the date of [H], and the finite-gap case (F2 to F4).

**(g) Own programs:** Section 5.

## 4. Second derivations

### 4.1 Formula (4.6), without $`Y`$, $`\dot\alpha_n`$ and (4.10)

Only Step 1 of the text is used. Values at $`c_n`$ are taken on the upper side of $`G_n`$. Consider on the curve $`y^2=R(\lambda)`$ the differential
```math
\Theta=\Big(\ddot p-\Big(\frac{\dot p^2}{p'}\Big)'\Big)d\lambda .
```
It is odd under the exchange of the sheets, because $`p\mapsto2\pi n-p`$ across $`G_n`$.

*Edges.* From $`p=n\pi+(\lambda-e(\tau))^{1/2}a`$: $`\ddot p=-\frac14\dot e^2a(e)(\lambda-e)^{-3/2}+(\lambda-e)^{-1/2}\cdot`$analytic, and $`\dot p^2/p'=\frac12\dot e^2a(e)(\lambda-e)^{-1/2}+(\lambda-e)^{1/2}\cdot`$analytic. The terms with $`(\lambda-e)^{-3/2}`$ cancel in $`\Theta`$, so $`\Theta`$ is holomorphic at the branch points.

*The points $`c_n`$.* The principal part is $`s_n(\lambda-c_n)^{-2}d\lambda`$, without residue, $`s_n=\dot p(c_n)^2/p''(c_n)`$.

*Infinity.* $`\ddot p=\ddot a_1\nu^{-3}+\ddot a_2\nu^{-5}+O(\nu^{-7})`$, $`(\dot p^2/p')'=O(\nu^{-7})`$. So $`\Theta`$ is holomorphic there, and $`\ddot a_2`$ is its coefficient of $`\nu^{-5}`$.

*Periods.* $`\oint_{\Gamma_n}\ddot p\,d\lambda=-i\pi\,\partial_\tau^2(I_n+\tau h_n)=0`$, and the other term is exact.

Let $`D_n`$ be the odd differential with the only principal part $`(\lambda-c_n)^{-2}d\lambda`$ over $`c_n`$ and with zero periods over all $`\Gamma_j`$; it exists and is unique, because the linear system of Step 2 is uniquely solvable. Then $`\Theta=\sum_ns_nD_n`$. Write $`D_n=(d_3\nu^{-3}+d_5\nu^{-5}+\dots)d\lambda`$ at infinity. With $`W=4\nu^3+O(\nu^{-1})`$
```math
2\pi i\cdot4d_5=\oint_{|\lambda|=\varrho}WD_n=\sum_j\oint_{\Gamma_j}(W-\alpha_j)D_n=2\pi i\,W'(c_n),\qquad d_5=\tfrac14W'(c_n).
```
Since $`r_n=W'(c_n)/p''(c_n)`$, we get $`\ddot a_2=\frac14\sum r_n\dot p(c_n)^2`$ and
```math
d^2H(I)[h,h]=-16\,\ddot a_2=-4\sum_{n\in S}r_n\dot p(c_n)^2=4\sum_{n\in S}r_n\dot v_n(c_n)^2 .
```
This is the first part of (4.6). (The variation formula for $`\Theta`$ is the way of [H], Appendix A; the evaluation $`d_5=W'(c_n)/4`$ connects it with $`r_n`$.)

### 4.2 The bound $`r_n\le-12m_n`$ in one line

When all $`r_m\le0`$ is known, $`V_{(n)}=V-r_n/(\lambda-c_n)`$ is smooth on $`G_n`$ with $`V_{(n)}'=12+\sum_{m\ne n}|r_m|(\lambda-c_m)^{-2}\ge12`$, so $`(V_{(n)}(\lambda)-V_{(n)}(c_n))(\lambda-c_n)\ge12(\lambda-c_n)^2`$. Insert this in $`0=\int_{G_n}(V-V_{(n)}(c_n))(\lambda-c_n)\sigma_n=r_n\int\sigma_n+\int(V_{(n)}(\lambda)-V_{(n)}(c_n))(\lambda-c_n)\sigma_n`$.

### 4.3 The equality case 4.4 (c), without truncation (the step that I consider most critical)

*Closed gaps.* Let $`n\notin S`$, so $`h_n=0`$. In a small ball about $`I`$ in $`E^{ℂ}`$ the function $`\Delta(\cdot\,;J)^2-4`$ has exactly two zeros inside a fixed small circle around $`c_n`$, and the square $`s(J)`$ of their difference is holomorphic in $`J`$. It vanishes for $`J\in E^+`$ with $`J_n=0`$, hence, by the uniqueness argument of Lemma 4.1 (v) in the subspace $`\{J_n=0\}`$, for all $`J`$ with $`J_n=0`$. So along $`I+\tau h`$ the zero $`\lambda_n(\tau)`$ stays double, $`\Delta(\lambda_n(\tau);I+\tau h)=2(-1)^n`$, and $`\dot\Delta(c_n)=0`$. For $`n\in S`$ the same equation follows from (4.12) in the equality case.

*$`\dot\Delta=0`$.* As in the text. Another way: $`\nu\dot\Delta(\nu^2)`$ is an entire function of exponential type 1 that is square integrable on the real axis and vanishes at $`0`$ and at all $`\pm\sqrt{c_n}`$, the simple zeros of the sine-type function $`\nu\Delta'(\nu^2)`$; so it is 0. The circles of the text also give the interpolation formula
```math
\dot\Delta(\mu)=\sum_{n\ge1}\frac{\dot\Delta(c_n)\,\Delta'(\mu)}{\Delta''(c_n)(\mu-c_n)} .
```

*$`\dot\Delta=0`$ implies $`h=0`$.* Let $`\Gamma_n`$ be the circle of the text. For $`J`$ near $`I`$ in $`E^{ℂ}`$ we have $`\Delta(\lambda;J)^2\ne4`$ near $`\Gamma_n`$. So the function $`F(\lambda;I)`$ of (D2) has a continuation $`F(\lambda;J)`$ with $`2\cosh F=\Delta(\lambda;J)`$; it stays single-valued on $`\Gamma_n`$, because the number of zeros of $`\Delta^2-4`$ inside $`\Gamma_n`$ and the increment of $`F`$ along $`\Gamma_n`$ cannot jump. Hence $`f_n(J)=-\frac1\pi\oint_{\Gamma_n}F(\lambda;J)\,d\lambda`$ is holomorphic near $`I`$. By (4.3) $`f_n(J)=J_n`$ for $`J\in E^+`$, hence for all $`J`$ near $`I`$ by the argument of Lemma 4.1 (v). Differentiate in the direction $`h`$:
```math
h_n=-\frac1\pi\oint_{\Gamma_n}\frac{\dot\Delta(\lambda)}{2\sinh F(\lambda;I)}\,d\lambda\qquad(n\ge1).
```
So $`\dot\Delta=0`$ implies $`h_n=0`$ for every $`n`$, also at closed gaps and without the assumption on $`h`$. This confirms 4.4 (c) by a way that uses no $`I^N`$. (The text need not be changed.)

## 5. Own numerical tests (floating point, 45 to 50 digits; not a proof)

| Program | Test | Result |
|---|---|---|
| `hess_delta.py` | Finite $`S`$: $`\{1,2\}`$ (two actions), $`\{1,3\}`$, $`\{2,3,5\}`$, $`\{1,2,3\}`$ (two actions), $`\{1,4,6\}`$, $`\{3\}`$. Left side of (4.6): second difference of $`H=-16a_2`$, nothing of 4.3 used. Right side: $`\dot\Delta(c_n)`$ at fixed $`c_n`$, $`P`$ from (4.8). | (4.10) to $`3\cdot10^{-22}`$; (4.6) to $`5\cdot10^{-13}`$ or better, which is the error of the second difference; $`r_n/(-12m_n)`$ between 1.0006 and 1.089, and 1 for one gap |
| `second_kind.py` | Section 4.1 above: $`d_5=W'(c_n)/4`$; $`\Theta=\sum s_nD_n`$ at a complex point | $`10^{-23}`$ or better; $`10^{-10}`$ |
| `mathieu.py` | $`q_a=2a\cos2\pi x`$: all gaps open. $`\lambda_n^\pm`$, $`I_n`$, $`\Delta`$, $`\dot\Delta`$ from the differential equation. $`H(q_a)=4\pi^2a^2`$, so $`d^2H(I)[h,h]=8\pi^2-\sum2\alpha_nI_n''(a)`$ for $`h=I'(a)`$. $`a=20`$: $`I_1=53.2`$, first gap 37.6 | $`d^2H=-117.871709641726`$ both from the curve $`q_a`$ and from (4.6); lower bound (4.12) 114.8806; $`r_n/(-12m_n)`$ from 1.0003 to 1.082. $`a=5`$: $`-13.9903335604442`$ both ways |
| `whittaker_hill.py`, `wh_more_nodes.py` | $`q_s=\pi^2(4s\cos2\pi x-2s^2\cos4\pi x)`$: infinitely many open gaps ($`n`$ odd) and infinitely many closed gaps ($`n`$ even), the case of question (e) | $`s=0.5`$: $`d^2H=-26532.2851909071`$ both ways, lower bound 26531.865. $`s=1.5`$ (gaps 79.0, 0, 21.2, 0, 1.41, …): $`-416087.750913395`$ both ways (260 nodes for the actions of the first two gaps), lower bound 413446.260; $`\dot\Delta(c_n)=O(10^{-20})`$ at the closed gaps |
| `closed_direction.py` | Section 4.3 above, base point $`I=(2,0,1,0,\dots)`$, $`h=(0.3,1,-0.7,0,\dots)`$, so the closed gap 2 opens | formula for $`h_n`$, $`n=1,\dots,4`$: errors $`3\cdot10^{-7}`$ (few nodes on the circle), $`10^{-13}`$, $`7\cdot10^{-12}`$, $`3\cdot10^{-14}`$; interpolation formula: 11 digits |
| author's `check_hessian.py`, `check_finite_gap.py`, `check_many_gaps.py` | run once | the claims of Section 8 on Section 4 are right |

I tried to break Theorem 4 and (4.6) with large actions, with closed gaps between open ones and with a very thin first band. Nothing broke. Three disagreements appeared, all caused by my own programs: a wrong sign in my polynomial $`P`$ in the first run of `hess_delta.py`, and two quadrature errors (the action next to a very thin band; the bands beside a gap of width 0.007). They disappeared after the correction, with more nodes, and with a wider gap.

## 6. How independent is this proof of Part 10A?

This may matter for the way in which the text is announced. I made this comparison after my verdict.

- *Finitely many gaps (4.3):* the same proof as in Section 53 of Part 10A, found independently: the same function ($`Y`$ here, $`F`$ there), the same contour integral, the same count of zeros, the same identity for the bound. Dictionary: $`W=4ℰ`$, $`P=6𝖰`$, $`V=12m`$, $`r_n=12\rho_n`$. Only the treatment of the edges is different.
- *Infinitely many gaps (4.4):* different. Part 10A proves bounds that do not depend on the number of the gaps and gets the uniform constant $`c(M)`$. Here the equality case is excluded by a Liouville argument for $`\dot\Delta/\Delta'`$; no estimates for the gaps are needed, and the result is the strict inequality without a constant.
- *Functions of the actions (4.2):* here with own proofs (Lemma 4.1, and Lemma 4.2 (a) by the skew-symmetric operator and the flows of the actions).

So "independent second proof" is right for the origin of the text and for the passage to infinitely many gaps, but the core for finitely many gaps is the same argument. The corrected text in F1 says this.

## 7. Sources, and what I did not check

Opened and read at the places cited: [KMMT] [arXiv:1502.05857v1](https://arxiv.org/abs/1502.05857v1), Sections 1, 2, 4.1 to 4.3; [KK] [arXiv:1110.4475v1](https://arxiv.org/abs/1110.4475v1), pages 4, 5; [HK] [arXiv:1309.1597v2](https://arxiv.org/abs/1309.1597v2), pages 14, 15; [KMol] [arXiv:1605.06690v1](https://arxiv.org/abs/1605.06690v1), page 5; [H] [arXiv:2610.34601](https://arxiv.org/abs/2610.34601), v1 (25 October 2026), pages 68, 72, 73, v3 (17 December 2026), page 6 and Appendix A; [Kr] [arXiv:hep-th/9205110v1](https://arxiv.org/abs/hep-th/9205110v1), pages 31, 32; Y. Kodama, [arXiv:solv-int/9709012v1](https://arxiv.org/abs/solv-int/9709012v1) (30 September 1997), Lemma 4.1; [Bi1], pages 23, 24, 26, 27 and the references ([scan](https://gdz.sub.uni-goettingen.de/download/pdf/PPN502657707/LOG_0010.pdf)); [Bi2], pages 47, 50 to 52 ([scan](https://gdz.sub.uni-goettingen.de/download/pdf/PPN502834420/LOG_0013.pdf)). Of Levermore's paper only the abstract is open to me.

- The way to [Kr], [Bi1], [Bi2] was the list of credits in the published Part 10A, which I looked at after my verdict was written down; a search in the repository also showed me lines of its two published audit reports. I then read the sources myself.
- Not checked: the proofs inside [KMMT] (only the statements and their hypotheses), and the facts that are quoted there from Kappeler, Möhr, Topalov. Not read, because not open: Levermore 1988, Bikbaev–Kuksin 1993, Bobenko–Kuksin 1991, Bikbaev's preprint of 1988. Bikbaev, Mat. Zametki 59 (1996), 53–61, is free at mathnet.ru, but this server does not answer from here, and the web archive has no copy; Bikbaev, Algebra i Analiz 5 (1993), no. 4, 67–82, and Russ. J. Math. Phys. 4 (1996), no. 1, 3–12 (both quoted from the list in Part 10A) are not accessible to me either.
- Sections 1, 2 and 3 are not my part. I read them once and found nothing; I did not check the energies for BO in detail. In 3.3 I checked that (H1) and (H2) for KdV follow from Lemma 4.2 (c) and Theorem 4: they do.

The programs named in Section 5 and their outputs are in the folder `checks/part-10B-second-audit-3`.
