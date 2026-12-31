*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the original version of the independent proof (now `INDEPENDENT-PROOF-PART-10A.md`), the whole text. All findings are carried out in the published version; the argument of finding 3 is Remark 3.2 there, and the last point of finding 8 is Remark 8.2. sha256 of the original report: c2a877bc197fe9fd9949b60d57ec6d94af9215e1ebc484f91d5778bcdd19616d.*

# Audit of `INDEPENDENT-PROOF-PART-10A.md` (KdV on the circle, $`D^2H^*\le-c`$ on bounded sets of actions)

31 December 2026. Object: version v1, 52483 bytes, sha256 `490c6646c6e57f8f0cf38c45f2a37225cc63769acd77b01d941eec3b23d55099` (checked).
I did not open the other proof of the theorem, nor any report on it or on this text.

## 1. Result

**The proof is correct.** I went through the text three times and re-derived every step of Sections 1 to 9, including all of Theorem 5. I found no gap and no mathematical error. No proof has to be changed.
The corrections concern two sentences of Section 0.2, Sections 10 and 11, the references and some wording. Three of them are needed before publication: one sentence on G. Huang's preprint is not right (finding 1), and two sources are not credited, Krichever's residue formula (finding 2) and the positivity argument of the Whitham theory (finding 3).

| Part | Verdict |
|---|---|
| Section 1: quotations (F1) to (F6), potential $`u_I`$ | VALID |
| Lemma 2.1, Remark 2.2 | VALID |
| Proposition 3.1, formulas (3.1) to (3.3) | VALID |
| Lemma 4.1 | VALID |
| Lemma 4.2 | VALID |
| **Theorem 1**, Remark 5.1 | VALID |
| Proposition 6.1 | VALID |
| Lemma 7.1 | VALID |
| Lemma 7.2 | VALID |
| **Theorem 2** | VALID |
| Corollary 3 | VALID |
| Remark 8.1 | VALID |
| Corollary 4 | VALID |
| **Theorem 5** (Section 9, Steps 0 to 4) | VALID |
| Summary of Theorem 5 in Section 0.2 | VALID WITH MINOR FIXES (finding 4) |
| Section 10 (numerical control) | VALID WITH MINOR FIXES (finding 7) |
| Section 11 (scope, credits) | VALID WITH MINOR FIXES (findings 1, 2, 3, 5, 6) |
| **The text as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

None of them touches a proof.

**1. Section 11, item on G. Huang. One sentence is not right. Must be corrected.**
"Actions with infinitely many open gaps are not treated there." In arXiv:2610.34601v3, Corollary A.6 gives $`D^2V\ge\frac{m_K}2`$ on a whole real $`\ell^2`$-neighbourhood of a compact set $`K`$ of finite gap actions, hence also at actions with infinitely many open gaps, and the paper uses it for such actions. (In v1 of 25 October 2026 the same bound is in the proof of Corollary A.6. The end of Appendix A of v1 says that a precompact set "whose closure contains an infinite-gap action is not covered".)
*Corrected text:* "Actions with infinitely many open gaps are covered there only in an $`\ell^2`$-neighbourhood, of non-explicit size, of a compact set of finite gap actions (Corollary A.6); balls of $`\ell^2_+`$ are not treated. At finite gap actions the formula there contains the directions of the closed gaps too (v1, (A.30)), as (9.3) does."
The rest of this item is right (Theorem A.1; Proposition A.4 with $`\alpha_k=4r_k`$, compared entry by entry; the sign from nondegeneracy and convexity; the dates).

**2. Section 5 and Section 11. Missing credit to I. M. Krichever for the formula over the edges. Must be added.**
Before the residues are moved to the $`\mu_k`$, Section 5 proves $`\ddot H=16\sum_{e\in E}\mathrm{Res}_e\frac{dq}{d\kappa}\dot\kappa^2d\lambda`$. This is, up to normalisation, a case of a known formula. In I. M. Krichever, *The τ-function of the universal Whitham hierarchy, matrix models and topological field theories*, hep-th/9205110 (Comm. Pure Appl. Math. 47 (1994) 437–475), Theorem 7.7, (7.50) (genus 0: Theorem 5.1, (5.5)), one has $`\partial^3_{ABC}F=\sum\,\mathrm{res}\,\frac{d\Omega_Ad\Omega_Bd\Omega_C}{dQ\,dE}`$ over the zeros of $`dE`$, plus a term $`\eta_{ABC}`$ that vanishes in the case at hand. Take $`dE=d\lambda`$, $`dQ=d\kappa`$, $`d\Omega_A=dq`$, $`d\Omega_B=d\Omega_C=\dot\kappa\,d\lambda`$: the zeros of $`dE`$ are the edges, the actions are the periods of $`dS=\kappa\,d\lambda`$, and $`H`$ is a coefficient of $`dS`$ at infinity, so second derivatives of $`H`$ in the actions are third derivatives of $`F`$.
Also: I. M. Krichever, *"Hessians" of integrals of the Korteweg–de Vries equation and perturbations of finite-gap solutions* (Russian), Dokl. Akad. Nauk SSSR 270 (1983) 1312–1317 (Soviet Math. Dokl. 27 (1983) 757–761; I read the scan of the Russian original on the author's page), Theorem 1, (6): $`\delta^2H=\sum_i\frac12Q(E_i)(\delta E_i)^2+\sum_s\frac14Q(e_s)(\delta e_s)^2`$ for the functional whose extremals are the $`n`$-gap potentials ($`Q`$ is $`\chi`$ of the text, $`e_s`$ the closed gaps). With $`\eta=R'`$ the edge formula $`\ddot H=4\sum_e\frac{\eta(e)\chi(e)}{R'(e)}\dot e^2`$ of Section 5 gives exactly this shape. $`Q`$ changes sign in the gaps, so no definiteness follows there.
*Text to add in Section 11:* "The formula over the edges that is obtained in Section 5 before the residues are moved to the points $`\mu_k`$ is a case of Krichever's residue formula for the third derivatives of the τ-function of the Whitham hierarchy (hep-th/9205110, (7.50)); for functionals with finite gap extremals a sum of squares over the edges and closed gaps is in Krichever (1983), Theorem 1. The step from the edges to the $`\mu_k`$, where all coefficients have one sign, and the bound $`r_k\ge3\sigma_k^2`$ seem to be new."

**3. Section 3 and Section 11. The positivity of the $`r_k`$ alone follows from a known argument. Should be credited.**
For real $`c`$ the polynomial $`\eta-c\chi`$ has a zero in every open gap, because $`dq-c\,d\kappa`$ has vanishing periods; so all its zeros are real, and $`V=dq/d\kappa`$ is increasing between its poles. In the Whitham theory of KdV the values of $`V`$ at the edges are (up to normalisation) the characteristic velocities, and this argument proves strict hyperbolicity and genuine nonlinearity. Sources: C. D. Levermore, Comm. Partial Differential Equations 13 (1988) 495–514, and independently R. F. Bikbaev (preprint 1988). The argument is written out for the sinh-Gordon equation in R. F. Bikbaev, J. Math. Sci. 68 (1994) 177–185, Section 1, "Version 2"; there one also reads that the first proof for KdV, with determinants, is due to Bikbaev and Novokshenov. An open source for the result is arXiv:2208.04472v2, Section 4.2 (it cites Levermore; zeros in every gap: Remark 3.1). The two journal papers are not openly available: of Levermore I read only the abstract, of Bikbaev only the text shown by a search index. Look at the originals before citing them.
The argument gives a second, short proof of (3.2); see Section 5 below. What seems to be new in Proposition 3.1 is the quantitative bound $`r_k\ge3\sigma_k^2`$.
*Text to add in Section 11:* "That the $`r_k`$ are positive also follows from the argument with zeros by which Levermore and Bikbaev proved the hyperbolicity of the Whitham equations."

**4. Section 0.2, summary of Theorem 5. Two inaccuracies. Minor.**
"A closed gap $`G_n=\{\mu_n\}`$ contributes $`-(6+2\sum_{k:I_k>0}r_k(\mu_n-\mu_k)^{-2})J_n^2`$." (i) For infinitely many open gaps $`r_k`$ is not defined; it has to be $`\gamma_k^2\hat r_k`$, as in (9.3). (ii) $`J_n`$ also enters the $`\xi_k`$ of the open gaps through (9.2), so this is not the whole contribution. Example $`I_1=5`$, $`J=(0,1)`$: the term is $`-6.09620`$, the value of the form is $`-6.10278`$.
*Corrected text:* "A closed gap $`G_n=\{\mu_n\}`$ enters this sum with the term $`-\big(6+2\sum_{k:I_k>0}\gamma_k^2\hat r_k(\mu_n-\mu_k)^{-2}\big)J_n^2`$ (where $`\gamma_k^2\hat r_k=r_k`$ if finitely many gaps are open); $`J_n`$ enters also the $`\xi_k`$ of the open gaps."

**5. Section 0.2, "Theorem 2 is the conjecture of Korotyaev and Kuksin". Wording. Minor.**
The conjecture is strict convexity of $`V=-H^*`$ everywhere in $`\ell^2_+`$; Theorem 2 is a stronger, uniform statement.
*Corrected text:* "Theorem 2 proves the conjecture of Korotyaev and Kuksin (…), in a form that is uniform on bounded sets." The quotation itself is literal.

**6. Working language and references. Minor.**
* Remove two words of the internal working language in the second line, "the Claim" (never stated separately; it is Corollary 3) and "the two weaker targets" (Section 11).
* Marchenko–Ostrovskii are named without a reference: V. A. Marchenko, I. V. Ostrovskii, *A characterization of the spectrum of Hill's operator*, Mat. Sb. 97(139) (1975) 540–606 = Math. USSR Sb. 26 (1975) 493–554. Full references are missing for Kato, for Kappeler–Pöschel, for Krichever, for Bobenko–Kuksin (Phys. Lett. A 161 (1991) 274–276); add Bikbaev–Kuksin (Lett. Math. Phys. 28 (1993) 115–122).
* In the published version of Korotyaev–Kuksin (author's page) the nondegeneracy formula is (1.15), not (1.14), and the repair of Krichever's proof is attributed there to Bikbaev–Kuksin, not to Bobenko–Kuksin as in arXiv:1110.4475. Say which version is meant and cite both papers.

**7. Section 10 and the programs. Minor.**
* The two values with a closed gap are produced by none of the five programs. (They are right: my own program gives $`-6.10277772814671`$ and $`-8.83849954848938`$.) Add the program.
* `check_formula.py` never ends: its fourth case, $`I=(20,15)`$, is an endless loop, so its cases 5 and 6 are not reached. The same happens in `check_fast.py` for the cases 0, 3, 5. Reason: for $`I_1>\pi^3/2\approx15.5`$ the start values of Newton's method have $`\lambda_0>a_1`$, and the loop `while True` that halves the step cannot restore the order. The table is not affected: `check_large.py`, which increases the actions step by step, produces all rows concerned. Remove these cases or use the same continuation.
* `check_fast.py` and `check_large.py` stop with an error without a case number as argument (0 to 5, 0 to 7). Say so.
* "This does not use Theorem 1" is right, but the computation uses Lemma 2.1 (the action integral and $`H=-16e_3`$); so the table is no test of (2.4), (2.5). My direct test (Section 6) is one.

**8. Small additions that help the reader. Optional.**
* Corollary 3, proof: the Parseval identity need not be quoted. The proof of (2.5) works for every real finite gap potential of mean value 0; these are dense in $`L^2_0`$ by (F1), and both sides of $`\frac12\|u\|^2=\sum2\pi nI_n`$ are continuous on $`L^2_0`$. (The quotation is right: arXiv:1605.06690v1, Section 1.)
* Lemma 4.1 (c): say that $`\sqrt{\lambda-e}`$ is the branch that is analytic on $`D`$ near $`e`$, and that the sign of $`\varrho`$ is chosen so that $`\sqrt R=\sqrt{\lambda-e}\,\varrho`$.
* Section 0.1 introduces the spectral data for $`u\in L^2_0`$ only; Lemma 7.2 and Section 9 use them for $`u\in H^{-1}_0`$ ([KMMT, Section 2]).
* Section 0.1: $`\ell^2_+`$ has empty interior, so a reader may ask whether $`d^2_IH^*`$ depends on the extension. It does not: the finite sequences $`J`$ with $`J_n\ge0`$ where $`I_n=0`$ form a cone, one-sided second derivatives of $`H^*`$ along them are determined on $`\ell^2_+`$, and by polarisation and density they determine $`d^2_IH^*`$.
* $`\omega_n`$ denotes the frequencies in Section 0.1 and a weight in Section 6. Rename the weight.
* Section 11 may add that $`d^2_IH^*\le0`$ on all of $`\ell^2_+`$ was known ([KMMT, Remark 1.1], together with Korotyaev–Kuksin). Theorem 2 adds the strict sign at every point, with a constant that is uniform on balls.
* Section 10, "$`c(\rho)`$ seems to decrease to $`0`$ (not proved here)": there is a short proof. For $`u`$ with the single action $`I_1=\rho\ge1`$, $`\|u\|^2=4\pi\rho`$ and $`\|u\|_\infty^2\le2\|u\|\|u_x\|`$, so $`H\ge\frac12\|u_x\|^2-\sqrt2\|u\|^{5/2}\|u_x\|^{1/2}\ge-C\|u\|^{10/3}`$ and $`H^*(\rho e_1)\ge-C'\rho^{5/3}`$. Theorem 2 with $`H^*(0)=0`$, $`\Omega(0)=0`$ gives $`H^*(\rho e_1)\le-\frac12c(\rho)\rho^2`$. So $`c(\rho)\le2C'\rho^{-1/3}`$: the restriction to bounded sets cannot be dropped.

## 3. What was checked, point by point

**(a) Section 1.** Compared with the TeX source and the PDF of arXiv:1502.05857v1: (F1) Theorem 2.2 (ii), (iii); (F2) Theorem 2.3 (iii); (F3) formulas (2.4) to (2.6) with the sign rule of the canonical root; (F4) Lemma 4.4; (F5) Theorem 1.1; (F6) Theorem 2.1 (i) and pp. 7–8. The normalisations are the same: period 1, spectrum on $`ℝ/2ℤ`$, $`I_n=z_nz_{-n}`$, $`H=\int(\frac12u_x^2+u^3)`$, $`\partial^2H/\partial I_n\partial I_m(0)=-6\delta_{nm}`$. (F5) speaks of a neighbourhood in $`\ell^2_{ℂ}`$ of the whole quadrant $`\ell^2_+`$, boundary included. In (F6) $`W_q`$ is a neighbourhood in $`H^{-1}_{0,ℂ}`$; the sets $`U_n`$, $`n\ge0`$, and the constant $`c`$ are common to all potentials in $`W_q`$; $`G_0=(-\infty,\lambda_0]`$, so the index 0 is included; the map to the gap lengths is stated as locally bounded. The hypotheses hold wherever the facts are used. The continuity of $`I\mapsto u_I`$ from $`\ell^{2s+1,1}_+`$ to $`H^s_0`$ is right.

**(b) Section 2.** (2.1) and (2.2) recomputed from the products. $`\Delta\pm i\sqrt Rℰ=2e^{\pm i\kappa}`$; $`\kappa`$ is single valued because $`\oint_{C_n}\kappa'd\lambda=0`$; the constant of integration vanishes because $`\kappa`$ and $`\lambda^{1/2-j}`$ both change sign across $`(-\infty,\lambda_0)`$; $`\kappa^4`$ gives $`e_1=0`$, $`4e_2=-P`$, $`4e_3=-H/4`$. (2.5): $`\oint_{C_n}\kappa\,d\lambda=-2i\int_{G_n}y`$ and the sum over the open gaps with the factor $`2\pi n`$ are right. Remark 2.2: $`w_3=u''-u^2`$, $`\int w_3=-2P`$, $`\int w_4=0`$, $`\int w_5=\int(u'^2+2u^3)=2H`$, hence $`y=\nu-\frac P{4\nu^3}+\frac H{16\nu^5}+O(\nu^{-6})`$: the same coefficients, and the sign of $`H`$ is right.

**(c) Section 3.** In (3.1) the term $`k=n`$ gives $`+m_nx_n`$ and the terms $`k\ne n`$ give $`-m_nM_{nk}x_k`$; $`M_{nk}>0`$. To the right of $`G_k`$ lie exactly $`\nu_k`$ of the $`N-1`$ points $`\beta_i`$ and $`\nu_k`$ of the $`\mu_j`$, so $`x_k>0`$; $`\deg p<\deg\chi`$ gives $`W_x=p/\chi`$; the integrand is $`|p|/(2|R|^{1/2})`$. So $`Mx<x`$ componentwise, the spectral radius is $`<1`$, and $`r=\sum_jM^j(3\sigma^2)\ge3\sigma^2`$. $`N=1`$: $`p=1`$, $`M=0`$. Closed gaps lie inside bands and play no role.

**(d) Section 4.** The components $`\sqrt{I_n+th_n}`$ are analytic since $`I_n>0`$ on $`A`$. $`\lambda_0,a_n,b_n`$ are simple eigenvalues, $`\mu_n`$ is a simple zero of $`\Delta'`$. The closed gaps stay closed along the line by (F2); their double eigenvalues enter only through $`ℰ`$, which cancels in $`\kappa'=\chi/(2\sqrt R)`$, so nothing is needed about them. Lemma 4.2: $`𝒢=\dot\kappa\sqrt R`$ has equal values on the two sides of each cut, the singularities at the edges are removable, $`𝒢=O(|\lambda|^{N-1})`$; $`2g(e)=-\chi(e)\dot e`$, (4.1) and (4.2) recomputed with all factors.

**(e) Section 5.** $`q`$ is single valued by (3.3) (the poles of $`V`$ at $`\mu_k`$ cancel in $`V\kappa'=\eta/(2\sqrt R)`$), $`q(a_n)=q(b_n)`$, opposite values of $`q-q(a_n)`$ on the two sides of $`G_n`$, order $`\frac32`$ and constant 0 at infinity. $`\ddot e_2=0`$ since $`P`$ is affine in $`t`$; $`\ddot e_3=-\ddot H/16`$. The straight line enters exactly in $`\oint_{C_n}\ddot\kappa=-i\pi\ddot I_n=0`$, on a contour. At an edge $`q-q_e`$ is $`(\lambda-e)^{1/2}`$ times an analytic function and $`\ddot\kappa`$ is $`(\lambda-e)^{-3/2}`$ times an analytic function, so the product is meromorphic with at most a simple pole; residue $`-\eta(e)g(e)^2/(\chi(e)R'(e))`$. The degree of $`\eta g^2/(\chi R)`$ is $`(N+1)+2(N-1)-N-(2N+1)=-2`$; $`E`$ and the $`\mu_k`$ are disjoint. Final sign and the factor 16 are right. Second derivation: Section 4 below.

**(f) Section 6.** Constants recomputed: $`K=e^{C^2/2}`$; $`m_n\le\pi KC^{1/2}/(2n)`$; $`w_n(\mu_n)\ge(KC^{1/2}n\gamma_n)^{-1}`$; $`\sigma_n^2\ge\gamma_n^2/(8K^2C)`$; $`M_{nk}\le C^4n^2(n^2-k^2)^{-2}`$; $`\sqrt{r_k}w_k(\mu_k)\ge(2K^2Ck)^{-1}`$ (the factors $`\gamma_k`$ cancel); $`\|h\|\le8K^3C^{11/2}\|s\|`$; $`c_1=e^{-3C^2}C^{-11}`$. The number of gaps enters nowhere: the products are controlled by (G2), the sums by $`\sum_{j\ne0}j^{-2}<4`$ and Young's inequality.

**(g) Section 7.** Lemma 7.1: Step 1 (min-max with the form bound $`\epsilon(T)=2\rho(1+T^{1/4})`$), Step 2 (weak continuity of the eigenvalues, because $`\{\phi^2:\|\phi\|_{H^1}\le1\}`$ is relatively compact in $`L^2`$; positive minimum of $`\lambda^-_{n+1}-\lambda^+_n`$, also for $`n=0`$), Step 3 (large and small indices; the sum in (G2)): right, constants depend only on $`\rho`$. Lemma 7.2: $`K_\rho`$ is compact in $`\ell^{-1,1}`$ (uniform tails), its image is compact in $`H^{-1}_0`$, a finite cover by neighbourhoods $`W_q`$ suffices, and a larger $`C`$ is always admissible in (G1), (G2). Upper bound for the finitely many small $`n`$, lower bound for $`\lambda_0`$ and (G2) by Cauchy–Schwarz: right.

**(h) Section 8.** $`I^{(m)}\to I`$, $`J^{(m)}\to J`$ in $`\ell^2`$; $`I^{(m)}\in(0,\infty)^{A_m}`$, so closed gaps are opened a little and Proposition 6.1 applies with a constant that does not depend on $`m`$. On the segment in $`(0,\infty)^{A_m}`$ the extension of (F5) is $`H^*`$ itself. Continuity of $`d^2H^*`$ in operator norm at $`I\in\ell^2_+`$ is what (F5) gives. $`c(\rho)=c_1(C(\rho+1))`$. Corollary 3: absolute convergence, dependence on $`\|u\|_{L^2}`$ only, and the variant without (F6) are right. Remark 8.1 and Corollary 4 are right.

**(i) Section 9.** Checked completely. The identities between $`(w_n,m_n,\sigma_n,M)`$ and $`(v_n,m_n,\theta_n,N,\tau_n)`$; the values for closed gaps ($`s_n=\frac12`$, $`\theta_n=\frac18`$, $`\tau_n=2v_n`$, $`m_n=\pi v_n`$); (9.1), (9.2) as rescaled forms of $`(1-M)r=3\sigma^2`$ and of (4.1); the bounds (9.4), with $`\gamma_n^2\le C_2nI_n`$ from $`I_n=\frac2\pi m_n\gamma_n^2\theta_n`$; the convergence of all spectral quantities (Hurwitz in the common sets $`U_n`$; $`\lambda_0^{(m)}`$ stays bounded by Lemma 7.2); the bound for $`\hat r^{(m)}_k`$ from test vectors; tightness of $`\xi^{(m)}`$; the second equality in (9.3); uniqueness ($`S`$ is a contraction in the norm weighted with $`\hat r`$; $`T`$ is compact, $`1-T`$ is onto, hence injective).

**(j) Sections 10 and 11.** Findings 1 to 7. Right as stated: Korotyaev–Kuksin (Theorem 1.1, Corollary 1.2, (1.14), Remark 5 in arXiv:1110.4475); [KMMT, p. 6] ("still open", literal); Kappeler–Molnar (arXiv:1605.06690v1: Theorem 1.2 (iv), Theorem 1.3, earlier title); journal data (Crossref). Apart from the sentence on Huang's preprint (finding 1) and the summary of Theorem 5 (finding 4) I found no sentence that is wrong or stronger than what is proved. No constant is used before it is chosen; no genericity or smallness assumption is hidden.

## 4. Second derivation of the formula of Theorem 1

It uses first derivatives only, not $`\ddot\kappa`$. Notation of Sections 2 to 5; $`I(t)=I+th`$; a dot is $`\partial_t`$ at fixed $`\lambda`$. Known: $`\dot\kappa=g/\sqrt R=O(\lambda^{-3/2})`$, $`2g(e)=-\chi(e)\dot e`$, $`\oint_{C_n}\dot\kappa\,d\lambda=-i\pi h_n`$.

*Step 1: $`\omega_n=8q(a_n)`$ for $`n\in A`$.* Since $`e_1=0`$ and $`V=3\lambda+O(\lambda^{-1})`$, $`q=\lambda^{3/2}(1+O(\lambda^{-2}))`$. So $`\frac1{2\pi i}\oint_{|\lambda|=\Lambda}q\dot\kappa\,d\lambda=\dot e_3=-\frac1{16}\dot H`$. On the other hand $`q\dot\kappa`$ is analytic across $`(-\infty,\lambda_0)`$ and bounded at $`\lambda_0`$, and $`(q-q(a_n))\dot\kappa`$ is analytic across $`\mathrm{int}\,G_n`$ and bounded at $`a_n,b_n`$. So the integral is $`\sum_n\frac{q(a_n)}{2\pi i}\oint_{C_n}\dot\kappa\,d\lambda=-\frac12\sum_nq(a_n)h_n`$. Hence $`\dot H=8\sum_nq(a_n)h_n`$. (Check at $`u=0`$: $`8(\pi n)^3=(2\pi n)^3`$.)

*Step 2.* The system $`\oint_{C_n}V\kappa'd\lambda=0`$ for $`r`$ has coefficients analytic in $`t`$ and an invertible matrix, so $`r(t)`$ and $`q(\lambda,t)`$ are analytic in $`t`$. Put $`Q_n(t)=q(a_n(t),t)`$, $`Q_{\lambda_0}=0`$. For fixed $`\lambda\in\,\mathrm{int}\,G_n`$, $`Q_n=\frac12(q(\lambda+i0)+q(\lambda-i0))`$; so $`\dot q-\dot Q_n`$ has opposite values on the two sides of $`G_n`$. As $`h`$ is constant, $`\ddot H=8\sum_nh_n\dot Q_n`$. (Here the straight line enters.)

*Step 3.* $`\dot q=O(\lambda^{-1/2})`$, so $`\dot q\dot\kappa=O(\lambda^{-2})`$ and $`\oint_{|\lambda|=\Lambda}\dot q\dot\kappa\,d\lambda=0`$. Splitting this integral as in Step 1,
```math
0=\sum_{e\in E}\mathop{\mathrm{Res}}_{\lambda=e}(\dot q-\dot Q_e)\dot\kappa-\tfrac12\sum_n\dot Q_nh_n,\qquad\text{so}\qquad\ddot H=16\sum_{e\in E}\mathop{\mathrm{Res}}_{\lambda=e}(\dot q-\dot Q_e)\dot\kappa .
```

*Step 4.* Near $`e`$: $`q=Q_e+\sqrt{\lambda-e}\,\psi`$ with $`\psi(e)=\eta(e)/\varrho(e)`$, so $`\dot q-\dot Q_e=-\frac{\dot e\,\psi}{2\sqrt{\lambda-e}}+\sqrt{\lambda-e}\,\dot\psi`$, and $`\dot\kappa=\frac g{\sqrt{\lambda-e}\,\varrho}`$. The residue is
```math
-\frac{\dot e\,\eta(e)g(e)}{2R'(e)}=\frac{\eta(e)g(e)^2}{\chi(e)R'(e)}=\mathop{\mathrm{Res}}_{\lambda=e}\frac{\eta g^2}{\chi R}.
```

*Step 5.* The residue theorem for $`\eta g^2/(\chi R)=O(\lambda^{-2})`$, with $`\eta(\mu_k)=-r_k\chi'(\mu_k)`$ and $`R(\mu_k)<0`$, gives $`\ddot H=-16\sum_kr_k\,g(\mu_k)^2/|R(\mu_k)|=-16\sum_kr_k(\partial_hY_k)^2`$. $`\square`$

*A consistency check with closed gaps.* For small actions, (9.3) with $`J=e_n`$ and one open gap $`k`$ gives $`\partial^3H^*/\partial I_n^2\partial I_k(0)=-\frac{6k}{\pi^3(n^2-k^2)^2}`$ (from $`r_k\approx3\pi kI_k`$). Theorem 1 with two small open gaps gives $`\frac{\partial\Omega_n}{\partial I_k}\approx-\frac{6(kI_n+nI_k)}{\pi^3(n^2-k^2)^2}`$ from the entries of $`M`$, hence the same third derivative.

## 5. Second proof of $`r_k\ge3\sigma_k^2`$ (the step on which everything rests)

*Existence.* If $`x\inℝ^A`$ and $`(1-M)x=0`$, then by (3.1) the polynomial $`W_x\chi`$ of degree $`\le N-1`$ has integral 0 against $`|R|^{-1/2}`$ over each of the $`N`$ gaps, so it has a zero in each gap and vanishes. So $`1-M`$ is invertible and $`r`$ is defined by (3.3).
*Sign.* For $`c\inℝ`$, (3.3) and $`\int_{G_n}(\lambda-\mu_n)w_n=0`$ give $`\int_{G_n}(\eta-c\chi)|R|^{-1/2}d\lambda=0`$ for all $`n\in A`$. So the real polynomial $`\eta-c\chi`$ of degree $`N+1`$ has a zero of odd order in each of the $`N`$ gaps; the last zero is then real too. So $`V=\eta/\chi`$ takes no real value in the upper half-plane; since $`V\sim3\lambda`$, $`\mathrm{Im}\,V>0`$ there; near $`\mu_k`$ this forces $`r_k\ge0`$.
*Bound.* By (3.3) $`r_n=3\sigma_n^2+\sum_{k\ne n}M_{nk}r_k\ge3\sigma_n^2>0`$, since $`M_{nk}\ge0`$. $`\square`$
This proof uses neither the test vector of Proposition 3.1 nor the spectral radius.

## 6. Attempts to break the statements, computer tests (evidence, not proof)

**Theorem 1, own program, without the formula** (`own_theorem1.py`, `own_theorem1_b.py`, `own_cross.py`). Unknowns are the $`2N+1`$ edges with the constraints $`\kappa(a_n)=\pi n`$, $`e_1=0`$. The left side is the second derivative of $`H-\omega\cdot I-l\cdot(\text{constraints})`$ along the tangent vector of the edges (Lagrange multipliers); the right side uses numerically differentiated heights $`Y_k`$.

| open gaps | gap lengths or actions | $`h`$ | $`\ddot H`$ | relative difference of the two sides |
|---|---|---|---|---|
| 1 | gap 2 | 1 | −5.99424016077854 | 2e−30 |
| 3 | gap 25 | 1 | −5.98891552472670 | 2e−27 |
| 1, 2 | gaps 6, 9 | (1, −0.7) | −8.83356396620470 | 2e−29 |
| 1, 2 | gaps 6, 9 | (0.4, 1.3) | −11.2381418490727 | 9e−30 |
| 1, 2 | gaps 19, 30 | (1, −1) | −10.5389076457418 | 2e−28 |
| 2, 5 | gaps 14, 0.5 | (1, 1) | −12.0028624045811 | 2e−24 |
| 1, 2, 3 | gaps 7, 15, 20 | (1, −1, 0.5) | −13.3012553448116 | 2e−27 |
| 1, 2, 3 | gaps 18, 33, 38 | (1, 0.2, −0.6) | −8.66751252498299 | 1e−26 |
| 1, 3, 4 | gaps 12, 30, 8 | (−0.3, 0.8, 1.1) | −12.0860369245685 | 2e−26 |
| 1, 3 | $`I=(8,3)`$ | (0.3, 1) | −6.58368985658538 | 3e−27 |
| 1, 2, 3 | $`I=(100,80,60)`$ | (1, −1, 1) | −12.1765892680704 | 2e−27 |

In all cases also $`\omega_n=8q(a_n)`$ and $`\sum r_k=\frac32P`$. The last two rows are rows of the author's table. (Gaps 2, 5: a first run with too few quadrature nodes gave a relative difference of 5e−4; the table shows the run with 420 nodes.)

**Other tests.**
* `own_direct.py`: from the potential itself (one gap, $`n=2`$, length 17): $`\frac12\int u^2=72.1459354599463=2\pi nI_n`$, $`\int(\frac12u_x^2+u^3)=11294.0879717764=-16e_3`$, $`\Delta=2`$ at the three edges, and the expansion of $`\kappa`$.
* `own_closed_gap.py`: (9.3) with gap 1 open and gap 2 closed against one-sided differences: $`I_1=5`$, $`J=(0,1)`$: $`-6.10277772814671`$; $`I_1=40`$, $`J=(0.5,1)`$: $`-8.83849954848938`$; $`I_1=40`$, $`J=(-1,0.7)`$: $`-6.94133684410269`$; relative differences below $`10^{-34}`$.
* `own_cross.py`: for $`I=(0.0004,0.0007)`$ the off-diagonal entry divided by the leading term of Section 4 is $`0.99999`$.
* `own_section6.py`: 3000 random configurations with 1 to 5 gaps, $`C`$ the smallest admissible constant (between 1.002 and 5.99): every inequality used in Section 6 holds (largest ratios of the two sides 0.61 for (6.1), 0.37 for $`\sigma_n^2`$, 0.05 for $`M_{nk}`$), and for random real $`c`$ all zeros of $`\eta-c\chi`$ are real, one in each gap.
* `own_krichever.py`: the edge formula of Section 5 for $`H`$, and its special case $`\eta=R'`$ in the shape of Krichever (1983), to 25 digits.

**The author's programs**, run once: all nine rows of the table, $`-3.446`$ for $`I_1=300`$, the ranges for $`5/n`$ and $`40/n`$, and the largest spectral radius 0.40498 are reproduced; none of the 4000 random trials is skipped (`count_positivity.py`). The cases that do not end are described in finding 7 (`check_fast_loop_limit.py` shows the reason).

## 7. What was not checked

* The proofs of the quoted theorems (F1) to (F6) in [KMMT] and [KMT]. Theorem 2 rests on (F1) to (F6), Corollary 3 on (F1) to (F5).
* Krichever's review (Sov. Sci. Rev. C 9), Bobenko–Kuksin and Bikbaev–Kuksin: not openly available to me; the text cites them only through Korotyaev–Kuksin.
* My search for earlier proofs of Theorem 2 was short (a few web searches and the papers named above). I found none.
* The numbers of Section 6 are observations, not proofs.

The programs of this audit and their outputs are in the folder `checks/part-10A-second-audit`.
