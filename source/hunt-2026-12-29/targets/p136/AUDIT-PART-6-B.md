*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 6 of the note (now `NOTE-PART-6.md` and `NOTE-PART-6-2.md`), Sections 35 and 36, with Theorem 12 and Corollary 12.1,. Findings F1 to F5 and the remarks O1 to O3 are carried out in the published version of the note. sha256 of the original report: 8acfb1a9b5f13a3bd73db96355004a7b0a0a5b15fbf0d942733f4feef9553c6d.*

# Audit B of Part 6: Sections 35 and 36 (Birkhoff coordinates, the functional $`F`$, proof of Theorem 12)

Object: the audited version of Part 6 of the note, 65365 bytes, sha256 `dcf564f21ef74c1322f30e6c8555ca30c4def77543714a548ab7a2030220de00` (checked). Date: 31 December 2026. The auditor is an AI agent. I did not look at reports of other readers.

## 1. Verdict

**Part B as a whole: VALID WITH MINOR FIXES.** I found no gap and no error that touches a statement, an exponent or a constant of Sections 35 and 36. Proposition 34.1 is taken as given; its hypotheses are satisfied exactly.

| Item | Verdict |
|---|---|
| 35.1: quotation of [HK, Thm 3.2], equation (35.1) | VALID WITH MINOR FIXES (F1) |
| 35.2: formulas (35.2)–(35.6) | VALID |
| Lemma 35.1 | VALID WITH MINOR FIXES (F2; the statement is correct) |
| 35.3: (F1), (35.7), (F2), comments 1 and 2 of 33.3 | VALID |
| 36.1: (36.1), (36.2), order of the constants | VALID (wording: F4) |
| 36.2: invariance of $`h_E`$, (36.3) | VALID |
| 36.3: (36.4), (36.5), check of the quadratic term | VALID |
| 36.4: (36.6)–(36.8) | VALID |
| 36.5: (A1)–(A4), (36.9), (36.10) | VALID |
| 36.6: (36.11), (36.12), passage to the PDE | VALID WITH MINOR FIXES (F3, one missing line) |
| 36.7: (36.13), (36.14), actions, limit 106197.6…, exponent $`1196p+2820`$ | VALID |
| 36.8: uniqueness | VALID |
| **Theorem 12**, given Proposition 34.1 | VALID |
| **Corollary 12.1** | VALID |

Most important remark outside my part (O1): Kuksin's Problem 7.5 is about a *local* perturbation, so Theorem 12 does not answer it. The introduction and 33.3, item 3, have to say this.

## 2. Findings in my part

**F1 (minor). 35.1, property 3 and the sign in (35.1).**
*What is wrong.* The text quotes [HK, Thm 3.2] for the basis $`\sqrt2\cos2\pi nx`$, $`\sqrt2\sin2\pi nx`$. In [HK] the basis vector with index $`k<0`$ is $`\sqrt2\sin2\pi kx`$, i.e. $`-\sqrt2\sin2\pi nx`$ for $`k=-n`$. So property 3 is not literally [HK] (iii), and (35.1) has the sign opposite to [HK] (3.7), which a reader will take for an error.
*What is true.* Let $`R`$ be the reflection $`v_{-n}\mapsto-v_{-n}`$ for all $`n`$. The $`\Psi`$ of the text is $`R\circ\Psi_{HK}`$. It has the properties 1, 2, 3, 4 with the same actions. $`R`$ changes the sign of $`\sum dv_n\wedge dv_{-n}`$, and with the convention $`\omega(𝖷_{ℋ},\cdot)=dℋ`$ on both sides (35.1) is correct. I checked this by hand and symbolically (`audit_signs.py`). No influence on anything later.
*Corrected text* (after the list 1–4): "In [HK] the basis vector with the index $`-n`$ is $`\sqrt2\sin(-2\pi nx)`$. So our $`\Psi`$ is the map of [HK] followed by the reflection $`v_{-n}\mapsto-v_{-n}`$, $`n\ge1`$. The reflection preserves 1., 2., 4. and the actions and changes the sign of $`\sum dv_n\wedge dv_{-n}`$. The symplectic structure of (33.1) is here the form $`\omega`$ with $`\omega(\partial_x\nabla F(u),\cdot)=dF(u)`$. Therefore (35.1) has the opposite sign to [HK], (3.7)."
*Repair complete:* yes.

**F2 (minor). Proof of Lemma 35.1, "with uniform convergence on bounded sets of $`h^p`$ (complex)".**
*What is wrong.* This does not follow from the estimate given there. The estimate is linear in $`\max|v|_{(n')}`$, so the part of $`𝖷_{𝖯}`$ with $`j\ge j_0`$ is only bounded by $`C_p(1+|v|_0)^{78}\big(\sum_{n>24j_0}(2\pi n)^{2p+1}|v|_{(n)}^2\big)^{1/2}`$. This tends to $`0`$ for each $`v`$, but not uniformly on bounded sets.
*What is true.* For KdV the claim is correct, because all monomials have degree $`\ge18`$: a derivative is $`\le C(1+|v|_0)^{62}\max|v|_{(n')}^{17}`$, and $`|v|_{(n')}^{16}\le(2\pi n')^{-8}|v|_0^{16}`$, so the tail is $`\le C_pj_0^{-8}(1+|v|_0)^{78}|v|_p`$. It is better to replace the argument, because Section 37 uses the same proof on $`L^2`$ without the weight $`2\pi n`$, and there uniform convergence is false: the supremum over the unit ball of the terms $`I_{s_j}\,\mathrm{Re}\,\zeta^{Y_{j+1}}`$ does not depend on $`j`$ (`audit_convergence.py`).
*Corrected text* (instead of this sentence): "This gives the estimate for $`𝖷_{𝖯}`$ and for its partial sums, and for the sum over $`j\ge j_0`$ the bound $`C_p(1+|v|_0)^{78}\big(\sum_{n>24j_0}(2\pi n)^{2p+1}|v|_{(n)}^2\big)^{1/2}`$. So on the complexified space the partial sums are polynomial maps, bounded on bounded sets uniformly in the number of terms, and they converge at every point. By Cauchy's formula on complex lines and dominated convergence the limit is holomorphic on every complex line. As it is locally bounded, it is analytic."
*Repair complete:* yes, for both equations. In Section 37 the same argument has to be used for $`𝖯`$ itself.

**F3 (cosmetic). 36.6, last sentence.** Property 4 speaks about solutions of the unperturbed equation, but it is used for the vector field.
*Corrected text:* "Fix $`t_0`$. By 4. of 35.1, applied to the solution of the KdV equation through $`u(t_0)`$, we have $`d\Psi(u)^{-1}𝖷_{H_K}(\Psi(u))=-u_{xxx}+6uu_x`$ at $`u=u(t_0)`$. With (35.7) we get $`\dot u=d\Psi(u)^{-1}\dot v=-u_{xxx}+6uu_x+\varepsilon\partial_x\nabla F(u)`$, which is (33.2)."
(The solution through $`u(t_0)`$ is $`\Psi^{-1}`$ of the solution of the system with the Hamiltonian $`H_K`$ in $`h_E`$, so it is smooth.) *Repair complete:* yes.

**F4 (cosmetic). Wording.** 36.1: "powers of $`\ell`$, up to a factor $`\varepsilon`$" should be "up to absolute constants and a factor $`\varepsilon`$" ($`\Lambda`$ contains $`12^{40}`$). 36.4: $`n`$ denotes a mode and the dimension $`2m+3`$ in the same paragraph; write $`P\inℝ^{2m+3}`$.

**F5 (cosmetic, introduction, but it contradicts (36.4)).** "its Hamiltonian is a convex function of the actions near the origin": by (36.4) the quadratic part is $`-3\sum I_n^2`$, so $`H_K`$ is *concave*. [HK, Section 3.6] says "the Hamiltonian $`H_K(I)`$ is concave in $`h^1`$" (its Section 4.6 has the same slip as the text), and arXiv:1502.05857v1, Theorem 1.1, proves strict concavity of the nonlinear part near $`0`$ in $`\ell^2`$. Write "concave". For Nekhoroshev's theorem and for the proof the sign does not matter; (36.6) has the correct sign.

## 3. The delicate points

**(a) 35.1.** Properties 1, 2, 4, the norms of $`h^p`$, $`h^1_I`$ and $`I_n=\frac12|v_n|^2`$ agree with [HK, Thm 3.2]; (i) there holds for all real $`p\ge-1`$. $`H_K`$ is analytic in a neighbourhood of the octant $`h^1_{I+}`$ in $`h^1_I`$; this contains a full ball around $`0`$, with entries of both signs. This can also be seen directly. $`\hat H=H\circ\Psi^{-1}`$ extends to a bounded holomorphic function on a ball $`|v|_1<r`$ of the complexified $`h^1`$ and is invariant under the rotations. For complex $`I`$ put $`\zeta_n=|I_n|^{1/2}`$ and take $`I_n|I_n|^{-1/2}`$ in place of $`\bar\zeta_n`$; then $`|v|_1^2=|I|_{h^1_I}`$, so $`H_K`$ is bounded and holomorphic for $`|I|_{h^1_I}<r^2`$. (36.5) follows by Cauchy's estimates. $`dH_K(0)`$ and $`d^2H_K(0)`$ agree with [HK, Section 3.6 and Lemma 3.11 a)].

**(b) 35.2.** (35.2) holds for all $`t`$, checked as polynomial identities in $`t`$. The supports are as stated, disjoint, and do not contain any $`s_j`$. All six types of exponents $`k`$ satisfy $`\sum k_n=\sum nk_n=\sum n^2k_n=\sum n^3k_n=0`$. The four monomials of $`R_j`$ have equal moduli up to the factors $`1,1,\frac12,\frac12`$. (35.5) and (35.6) are correct.

**(c) Lemma 35.1, (F1), (F2).** Degrees 48, 18, 80 and $`n\le48n'`$ are correct; the exponent 79 holds (78 suffices). (35.7) follows because $`\omega`$ is weakly nondegenerate on $`H^0`$ and the right side lies in $`H^0`$. The compactness argument is correct: each derivative is a continuous map from $`H^p`$ to a space of bounded multilinear maps, and bounded sets of $`H^{p+1}`$ have compact closure in $`H^p`$. Translation: $`\varphi_n\mapsto\varphi_n-2\pi nt`$, first for $`u\in H^1`$, then by continuity on $`H^0`$. Comments 1 and 2 of 33.3 are correct for $`C^1`$ solutions.

**(d) 36.2.** The monomials supported in $`E`$ are exactly those in (36.3). Every other monomial has degree $`\ge2`$ in the modes outside $`E`$, also at both ends of the chain: for $`\zeta^{D_m-2D_{m+1}}`$ these are the modes of $`S(D_{m+1})`$, for $`I_{s_j}\,\mathrm{Re}\,\zeta^{Y_{j+1}}`$ with $`j\ne m`$ the mode $`s_j`$, for $`R_j`$ with $`j\ge m+1`$ the modes of $`S(D_j)`$. So $`h_E`$ is invariant. Checked by program for $`m\le6`$ and by hand in general.

**(e) 36.3.** The quadratic part is $`-3\sum I_n^2`$ without mixed terms. I confirmed this in three ways: the computation in the text, line by line; an own normal form program in rational arithmetic (modes $`\le12`$: diagonal exactly $`-3`$, mixed exactly $`0`$, no other resonant monomials); and a second derivation without normal forms (Section 4). It agrees with the literature: Kappeler, Maspero, Molnar, Topalov, arXiv:1502.05857v1, (1.4), (1.5) and Theorem 1.1 (the differential at $`0`$ of the nonlinear part of the frequency map is $`-6\,\mathrm{Id}`$).

**(f) 36.4–36.6.**
* (36.6) with 192 is correct: $`6I_n/(192\kappa)=J_n/32=\partial_{J_n}(|J|^2/64)`$. $`\sum n^3k_n=0`$ removes the linear frequencies in all monomials.
* $`J^0\perp\Delta(P)`$, $`|\Delta(P)|^2=32|P|^2`$, the affine space is invariant, and (36.7), (36.8) are correct with all powers ($`24-2`$, $`9-2`$, $`40-2`$); $`𝖧(0,0)=0`$. $`U_j,W_j,𝗁`$ are smooth on the whole space, as Proposition 34.1 requires.
* (A1): $`U_j/𝗎\in[1,12^{24}\rho^{-24}]`$ for $`j<m`$, $`U_m/𝗎\in[1,12^8\kappa^{-15}\rho^{-23}]`$, $`W_j/𝗐\in[1,12^{40}\rho^{-40}]`$; all $`\le\Lambda`$; $`𝗐\le𝗎`$.
* (A2): value $`C\kappa`$, gradient $`C\kappa K^{7/2}\le C\rho^2\ell^{-3/2}`$, second derivative $`C\kappa\rho^{-1}K^7\le C\ell^{-2p-1}`$; the amplitudes contribute $`\le C\varepsilon^{1/2}`$. (A3): $`C\varepsilon^{1/2}V`$. (A4): $`r_e=(\kappa\rho)^4`$, the other conditions by the choice of $`m`$ and $`K\le\ell`$.
* A second derivation of the $`V_3`$ bounds uses arXiv:1502.05857v1, Theorem 1.1: $`H_K-\sum(2\pi n)^3I_n`$ is analytic near $`\ell^2_+`$ in $`\ell^2`$. It gives $`C\kappa`$, $`C\kappa`$, $`C\kappa\rho^{-1}`$ without powers of $`K`$, so there is room.
* (36.11): $`\frac\rho{100}+\frac\rho{100}`$. (36.12): $`2\cdot1.04/6=0.3467\le0.35`$, so $`J_n/J_n^0\in[0.65,1.35]`$, inside $`[\frac12,\frac32]`$. The truncation is inactive on the orbit, and all actions are positive. The lift to $`\vartheta\inℝ^E`$ is correct because $`\partial_Jℋ`$ depends on $`\vartheta`$ only through $`X`$.
* Order of the constants: $`p`$; absolute constants ($`c_*`$, $`r_0`$, $`\Upsilon`$) and constants depending on $`p`$; $`\varepsilon_p`$; $`\varepsilon`$; $`\rho,\kappa,𝗎,𝗐,\Lambda`$; $`m`$; $`K`$; the orbit. No circle: $`\Lambda`$ does not depend on $`m`$, and $`F`$ depends on neither $`\varepsilon`$ nor $`p`$. All conditions hold at the same time for small $`\varepsilon`$ (`audit_parameters.py`). The threshold is extremely small: the constant in the bound for $`T`$ is $`16\pi c_*^{-2}12^{160}\approx10^{261}`$ and is absorbed by one factor $`\ell`$. The statement of the theorem allows this.

**(g) 36.7, 36.8.** Norm: correct. Actions: $`|\Delta J_n|=2|\Delta P_{y_0}|\ge0.6`$ (limit $`0.7385`$). $`𝒥_2`$: the coefficients $`172800j+46800`$ and $`172800j+133200`$ are correct, and the limit is
```math
\frac{658800\sqrt{66}}{11}-219600\sqrt3=106197.688200\ldots
```
Time: $`30+199(4p+11)+200(2p+3)=1196p+2819`$, plus 1 for the constant. Uniqueness: correct; $`\int w((u_1+u_2)w)_x=\frac12\int(u_1+u_2)_xw^2`$, and $`d𝒳`$ is bounded on balls of $`H^1`$, which are convex.

**(h) Existence and size.** $`T=\sigma_1/(192\kappa)>0`$, and the solution is defined on all of $`[0,T]`$, because it is the image of the finite-dimensional orbit on $`[0,\sigma_1]`$. The main term of the change of $`𝒥_2`$ is $`(2\pi)^5\cdot106197.7\,\kappa\approx1.04\cdot10^9\kappa`$; the error is $`O(|v|_2^3)=O(\kappa^{3/2})`$ with a constant independent of $`\varepsilon`$. So there is no cancellation for small $`\varepsilon`$.

## 4. Second derivation of the most critical step: the quadratic term in (36.4)

I consider this step the most critical one, because a mixed term or a coefficient depending on $`n`$ would destroy $`\frac12|P|^2`$ in (36.7). The following proof uses no normal form. The identity in step 3 is known: it is (4.9), (4.13) of arXiv:1502.05857v1, where $`8\pi nR_n=-16n\int_{g_n}q_n^3d\lambda`$; steps 1 to 3 derive it again.

Let $`u`$ be finite-gap with $`\int u=0`$, let $`\Delta(\lambda)`$ be the discriminant of $`-\partial_x^2+u`$ and $`k(\lambda)`$ the quasi-momentum, $`2\cos k=\Delta`$, $`k\sim\sqrt\lambda`$ in the upper half plane, $`k(\bar\lambda)=\overline{k(\lambda)}`$.

1. $`k`$ is real on the bands and purely imaginary on $`(-\infty,\lambda_0]`$. On the gap $`g_n`$ we have $`k_\pm=\pi n\pm iq_n`$ with $`q_n=\mathrm{arccosh}(|\Delta|/2)\ge0`$. So $`k^2`$ and $`k^4`$ are analytic outside $`\bigcup g_n`$.
2. The Riccati expansion gives $`k=\sqrt\lambda-\frac{\int u^2}{8\lambda^{3/2}}-\frac{H(u)}{16\lambda^{5/2}}-\dots`$. So the coefficients of $`\lambda^{-1}`$ in $`k^2`$ and $`k^4`$ are $`-\frac14\int u^2`$ and $`-\frac14H(u)`$.
3. By residues these coefficients are $`-\frac1\pi\sum_n\int_{g_n}\,\mathrm{Im}\,k_+^{2s}d\lambda`$, $`s=1,2`$, with $`\mathrm{Im}\,k_+^2=2\pi nq_n`$ and $`\mathrm{Im}\,k_+^4=4(\pi n)^3q_n-4\pi nq_n^3`$. The action formula of [HK, Section 3.2] gives after partial integration $`I_n=\frac2\pi\int_{g_n}q_nd\lambda`$. Hence $`\frac12\int u^2=\sum2\pi nI_n`$ and
```math
H(u)=\sum_n(2\pi n)^3I_n-16\sum_nn\int_{g_n}q_n^3\,d\lambda .
```
4. Let $`I\to0`$ in $`ℝ^N_+`$, let $`2r_n`$ be the length of $`g_n`$ and $`x`$ the signed distance from its centre (if $`I_n=0`$, the gap is closed and does not contribute). Near $`\pi^2n^2`$ we have $`\Delta^2-4=(\lambda-\lambda_n^-)(\lambda-\lambda_n^+)G_n`$ with $`G_n\to-\frac1{\pi^2n^2}`$, so $`q_n=\frac1{2\pi n}\sqrt{r_n^2-x^2}\,(1+o(1))`$. This gives $`I_n=\frac{r_n^2}{2\pi n}(1+o(1))`$ and $`16n\int q_n^3d\lambda=\frac{3r_n^4}{4\pi^2n^2}(1+o(1))=3I_n^2(1+o(1))`$.
5. $`H_K`$ is analytic at $`0`$. So its quadratic part equals $`-3\sum I_n^2`$ on $`ℝ^N_+`$, hence on $`ℝ^N`$ for every $`N`$, and by continuity on $`h^1_I`$. $`\square`$

Numerical test, not part of the proof: the identity in step 3 holds to better than $`10^{-12}`$ for a potential with the modes 1, 2, and $`16n\int q_n^3/I_n^2=3.00004`$ and $`3.00006`$ for a potential of size $`1/4`$.

## 5. Programs

The programs are in the folder `checks/part-6-audit-b`.

Exact arithmetic (rational or symbolic); a failed identity would stop the run or be reported:
* `audit_exact.py`: (35.2), the exponents, degrees and moduli in (35.3) and (35.4), the identity (35.5) ((35.6) follows by hand), the list of monomials in 36.2, all exponents of (36.1), (36.2), (A1), (A4) and of the time, 192, 2.08/6, the moments, the limit, the number 696.378… of Section 37. All correct.
* `audit_normalform.py`: quartic normal form of KdV. `audit_signs.py`: signs in 35.1.
* `audit_sec34_constants.py`: numerical constants of Section 34 (rational and interval arithmetic). All correct.

Floating point; tests only, no proof:
* `audit_hill.py`, `audit_second_derivation.py`: true actions from the Hill discriminant. $`H-\sum(2\pi n)^3I_n+3\sum I_n^2`$ scales like the third power of $`I`$ for three potentials. (The second program also checks symbolically that $`𝒥_0,𝒥_1,𝒥_2`$ are conserved.)
* `audit_reduction.py`: for $`m=1,2,3`$ the full system (35.1) with (35.3), (35.4) coded literally agrees with the reduced system with (36.8), up to about $`10^{-12}`$ in the actions and $`4\cdot10^{-11}`$ in the phases, while $`|P|`$ changes by more than $`0.5`$. $`\nabla𝖯`$ vanishes outside $`E`$ on $`h_E`$.
* `audit_parameters.py`: joint consistency of the conditions on the parameters. `audit_convergence.py`: F2. `audit_sec34_random.py`: 16000 random tests of Lemma 34.3, and tests of (34.6) and (34.12); no violation.

## 6. Remarks outside my part

**O1 (affects what is claimed). Introduction and 33.3, item 3.** According to an excerpt from Kuksin's lecture, Problem 7.5 refers to equation (4.8), $`\dot u=\frac14\partial_x(u''+3u^2+\varepsilon f(x,u))`$, with a *local* perturbation. $`F`$ of Theorem 12 is not local. So the theorem does not answer Problem 7.5, and the text must not suggest it. The same holds for Problem 7.6.
*Corrected text* (end of item 3): "Kuksin's Problem 7.5 asks to prove or disprove the corresponding statement, for times up to $`\exp(\varepsilon^{-b})`$, for his equation (4.8), in which the perturbation is local, $`\varepsilon\partial_xf(x,u)`$ up to a factor. Our $`F`$ is not of this form, so Theorem 12 does not answer this problem. It shows that the statement becomes false if local perturbations are replaced by arbitrary analytic functionals $`F`$." The introduction should be changed in the same way, and the sentence that the original text could not be opened should be replaced by the reference (ETH preprint of 2002, doi 10.3929/ethz-a-004447062, p. 22, according to that excerpt). The use of Problem 4.18 of [HK] is correct; its equation (4.1) allows any analytic functional.

**O2 (suggestion).** "it is not local" is stated without proof. A proof: the Taylor expansion of $`F`$ at $`0`$ begins with the terms $`-I_{s_j}\,\mathrm{Re}\,\zeta^{Y_{j+1}}`$ of degree 18. If $`F(u)=\int f(x,u)dx`$, then by (F2) one may average over translations and assume that $`f`$ does not depend on $`x`$; the part of degree 18 is then $`c\int u^{18}dx`$. For $`u=\cos2\pi x`$ this is $`0`$ only if $`c=0`$, but the part of degree 18 of $`F`$ vanishes there and is not identically $`0`$.

**O3.** Section 37 needs the argument of F2 ("As in 35.2 and 35.3 $`F`$ is real analytic on $`L^2`$").

**Other sections.** I read the whole text. In Section 34 I followed the proof line by line and found no error; this does not replace audit A. In Section 37 I checked the signs, $`\sigma=-64\kappa t`$, (37.1) and 696.3… and found nothing except O3.

## 7. What I did not check, and sources

Not checked: the proofs of the quoted theorems of [HK], [KM] and arXiv:1502.05857; the priority of the result; the literature in 38.3. I did not open Kuksin's original text, only an excerpt.

Read, at the places used: [HK] arXiv:1309.1597v2 (Sections 1, 3.2, 3.3, 3.5, 3.6, 4, 4.1, 4.6, with the TeX source); [KM] arXiv:1607.04454v1 (Section 1 up to Theorem 1.1 and the remarks after it); T. Kappeler, A. Maspero, J. Molnar, P. Topalov, arXiv:1502.05857v1 (Sections 1 and 4: Theorem 1.1, (1.4), (1.5), (4.8)–(4.13)); T. Kappeler, J. Molnar, arXiv:1605.06690v1 (Theorem 1.1, (6), Theorem D.1).
