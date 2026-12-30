*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-HIGHER-DIMENSIONS.md` (Section 0 as far as it concerns Theorem 1 and the localization property, Sections 1 to 5, and the statements about the linear problem in Section 7). The findings F1 to F12 are corrected or taken into account in the published version; the credit of F1 is also corrected in `RESULT-GENERAL.md`, Section 9.3. sha256 of the original report: 805b389e30c163abc84ccbc2e5ba526ce70fc5bb27bdea0652e9ba7e7678f3ee.*

# Audit A of `NOTE-HIGHER-DIMENSIONS.md`: the linear part

**Object.** `NOTE-HIGHER-DIMENSIONS.md` in its first version, 63770 bytes, sha256 `e5ba19050c92e3b769df3c2ed6293f9cd8a32f149ae86263178d98c49b9945aa` (checked). **Date:** 30 December 2026.

**Scope.** Section 0 as far as it concerns Theorem 1 and (LOC\(_{\rm fin}\)), "The idea of Theorem 1", Sections 1 to 5, and the linear part of Section 7. I read the whole text; Section 6 and Theorems 2 to 4 are not judged here. I have not seen any other report on this text.

## 1. Result

**Theorem 1 is correct, and its proof in Sections 1 to 5 is complete.** I re-derived every lemma line by line, and also the facts quoted from [H]. I found no gap, no circular choice of constants and no mathematical error. The critical step, the exploration in Section 4, is right. Section 4 of this report gives a second derivation of it that uses no random order at all.

What should be changed is text. Section 7.2 contains one wrong attribution and leaves out two earlier sources of the main idea. A few sentences need a small correction.

| Item | Verdict |
|---|---|
| (LOC\(_{\rm fin}\)) from [H, Proposition 1(a)], for all finite sets | VALID |
| "The idea of Theorem 1" | VALID |
| Quoted facts (1.1), (1.2), (P1), (P2); parameters (1.3), (1.4) | VALID |
| Lemma 1, (1.5), (1.6) | VALID |
| Lemma 2 | VALID |
| Lemma 3 | VALID |
| Lemma 4, (3.1), (3.2) | VALID |
| Lemma 5 | VALID |
| Lemma 6 | VALID |
| Lemma 7 | VALID |
| Sections 5.2 and 5.3 | VALID |
| **Theorem 1** | **VALID** |
| Remark (the exponent) | VALID WITH MINOR FIXES |
| Section 7.1, linear part | VALID |
| Sections 7.2 and 7.3, linear part | VALID WITH MINOR FIXES |
| **The part as a whole** | **VALID WITH MINOR FIXES** (credits and wording only) |

## 2. Findings

None of these touches the mathematics.

### Credits: should be corrected

**F1. Wrong attribution (7.2, "Several sites").** The text says: "The idea that such combinations are controlled by varying the potential at a site far from the centres is that of [G, Section 4]."

- For \(D=1\) this idea is already in Fishman, Krivolapov and Soffer, arXiv:0809.0121v1 (31 August 2008): formula (10), Corollary 3, Proposition 4, and the proof of Theorem 7 with (22) and (23). They take the derivative of \(\sum c_kE_{i_k}\) at sites far from the localization centres, where one eigenfunction dominates. They use a lower bound for eigenfunctions there (Proposition 2) and then change variables.
- The companion [O, Section 5.3] says so itself: "The derivative at a site beyond all centres is used already in [FKS1, (10) and Corollary 3]."
- [G, Section 9.3] needs the same correction ("New in the proof … are the choice of a site far from all centres"). It is not my object.

**F2. Missing credit for the main idea (7.2, "Several sites").** Theorem 1 rests on this principle: a small gradient forces a condition on the potential at each of many places, and the probabilities multiply. Two earlier sources are not mentioned.

- *\(D=1\), difference of two eigenvalues:* F. Klopp, *Decorrelation estimates for the eigenlevels of the discrete Anderson model in the localized regime*, arXiv:1004.1261v2 (5 September 2010), Lemma 2.4(2) and its proof. There at least \(cL^\beta\) independent conditions beat \(2^L\) partitions. Remark 2.1 notes that Hölder continuity is enough. [G, Section 9.3] and [O, Section 5.3] credit Klopp for this; the object never mentions him.
- *\(D\ge2\), two solutions \(U,V\) with fixed different energies:* [Ba, Section 2.2, (2.5)]. Let \(h\in(0,1)\) be the difference of the energies and \(\max(|U_x|,|V_x|)\ge1\). For every \(B\) there is a radius such that \(|U_z^2-V_z^2|\le ht\), \(0<t<1\), can hold at all sites \(z\) within this distance of \(x\) only on an event of probability at most \(C_Bt^B\). The proof uses a chain as in Lemma 3 and many disjoint patches. The object cites [Ba] only for Appendix B.

*Suggested text for F1 and F2:*

> That such a combination is controlled by its derivative at a site far from the centres, where one eigenfunction dominates and a lower bound for it is available, is for \(D=1\) already in [FKS1, (10), Corollary 3, Proposition 4 and the proof of Theorem 7]. From [G, Section 4] comes the observation that there the combination is, as a function of \(V_z\), nearly a rational function with few well separated poles. That a small gradient forces conditions on the potential at many places, so that the probabilities multiply, is for two eigenvalues and \(D=1\) the idea of Klopp [Kl, Lemma 2.4(2)]. For two solutions with fixed different energies and \(D\ge2\) an estimate of this kind is in [Ba, Section 2.2]. For several eigenvalues and \(D=1\) the idea is used in [O, Section 2].

[FKS1] and [Kl] should be added to the references. In 7.1, after "for \(D\ge2\) I cannot prove it", one could add that for two solutions with fixed different energies [Ba, (2.5)] gives such a bound, even with a power of \(N\).

**F3. Hypotheses of [Ba] (7.2 and 7.3).** The text says "for bounded densities and large disorder". Barez assumes \(\sup_u(1+|u|)^N\rho(u)<\infty\) for all \(N\) [Ba, (1.1)], and large disorder (1.2) or localization in the whole spectrum (1.3). Write "for bounded, rapidly decreasing densities" in both places. The description of (B.2), (B.3), (B.8) and of the tools is correct.

**F4. The bracket on J. Wen (7.2) can be made first-hand.** The record doi:10.5281/zenodo.25726469 (version 1.3.0, 29 December 2026) and its main file are openly readable. I read the statements and the argument, but did not verify the proofs. The bracket is right in substance. *Suggested text:*

> J. Wen [Wen, Theorem A and Appendix B, (D2)] has related results for \(D=3\) and the uniform distribution at every disorder. Almost surely every eigenvalue is simple and its eigenfunction vanishes nowhere, with \(\log|\varphi(x)/\varphi(0)|=-\mu_E(x)+o(|x|)\), where \(\mu_E\) is a deterministic norm in the localized region. At a fixed energy, the probability that \(k\) given separated pairs of neighbours all have a ratio \(\le\epsilon\) is at most \(e^{-A_0k}+(C_{A_0}k\epsilon)^k\), for every \(A_0>0\). The tools are again the Schur complement and polynomials that are affine in every variable.

A similar bound for many separated sites at once is in [Ba, Section 3.3].

### Wording

**F5. Theorem 1, the centre.** \(|\varphi_i|\) may have several maximum points. Add: "if there are several, any of them may be taken". This is true: (1.6), (2.1), Lemma 3 and \(\mathcal I_U\) use only that \(|\varphi_i(x_i)|\) is maximal, and the events that are estimated (Step 1 of Lemma 2, the \(\mathcal F_n\) in Section 4) contain no centres. So one exceptional event serves all choices.

**F6. Sentence after Lemma 4.** It says that \(\chi_i^U,\beta_i^U\) and \(\tau_i^U\) "depend only on the potential outside \(U\) and on the position of \(E_i^U\) among the eigenvalues of \(H_W\)". This is not true for the sign of \(\chi_i^U\), which (iii) chooses with the help of \(\varphi_i\). Add "up to the sign of \(\chi_i^U\)". Section 4 uses only \(\beta^2\), so nothing changes.

**F7. Remark (the exponent).**

- The last sentence, "an eigenfunction may be as small as \(N^{-C\rho}\)", is not proved. Lemma 3 gives only the lower bound. Write: "and at the distance \(\rho\) from its centre Lemma 3 bounds an eigenfunction from below only by \(N^{-C\rho}\)".
- The pigeonhole step needs one more line: with \(N'\ge6^{-D}N\) admissible indices and \(m\le N^{1/2}\), the number of \(k\) with \(|k|_1=m\) is at least \((N'/m)^m\ge N^{m/4}\) for large \(N\).

**F8. [NTV, Theorem 3.3] (7.2).** Add the hypothesis that the deterministic matrix has a polynomially bounded norm (\(\|F_n\|\le n^\gamma\)); \(B\) depends on \(A\) and \(\gamma\).

**F9. "Earlier results on several eigenvalues … need … or they give much smaller bounds" (7.2).** This list is not complete. By [G, Section 9.3] there are also results without a rate, and [FKS1, Theorem 7] has a constant whose dependence on the exceptional probability is not given. Add "for further results see [G, Section 9.3]".

### Optional

**F10.** For compact support the older condition \(\kappa\le\exp(-Cm^2\log R)\) of [G] is weaker, so better, than \(\kappa\le\exp(-Cm^{1+1/D}(\log R)^2)\) as long as \(m^{1-1/D}<\log R\). One could say so after Theorem 1.

**F11.** For 7.1, "Smaller disorder": in 2026 there are preprints that claim localization in \(D=2\) at every disorder for special laws, for example hexagon:2612.00422v1 (4 December 2026). Its finite-volume bound (6) contains the distances to the boundary, so it does not give (LOC\(_{\rm fin}\)) directly. The sentence in 7.1 stays correct.

**F12.** [GN, Remark 1.1] reports a proof, found by an AI system, that for Bernoulli potentials with high probability no eigenvector vanishes at any site. This could be mentioned next to [GN, Theorem 1].

## 3. Line-by-line checks: Sections 0 to 3

**(LOC\(_{\rm fin}\)).** The new point compared with [H] is that many sites are removed. I re-derived [H, Sections 2.2 and 2.4 to 2.6] for an arbitrary finite \(\Lambda\) with \(B=\Lambda\cap\Lambda_L(x)\). The shape of \(\Lambda\) is used nowhere:

- the induction for the fractional moments runs over all finite sets;
- the exceptional energies are counted by roots of polynomials;
- the Combes–Thomas bound uses only the range of \(\Delta\);
- the two-box estimate needs only \(B\cap B'=\emptyset\).

So one pair \(C_{\rm loc},g\) serves all finite sets. The threshold \(\frac1{32D^2}\) is quoted correctly.

**Sections 1.1 to 1.3, Lemma 1.**

- The reduction to \(\varepsilon=1\) is right; the factor \(|\varepsilon|\) in \(\kappa\) is absorbed by \(C_*\), because \(m,R\ge2\).
- The quotations of [H, (1.3), (1.4), Lemma 3] are exact, and I re-derived these facts. Their proofs use no density and no shape of the sets.
- Order of choice: \(a_0,a_1,a_2\); then \(C_2,a_6\); \(a_5\); \(a_7\); \(a_3\); \(a_4\); \(a_8\); \(C_*\). There is no circle. The only delicate point is that \(\kappa_2\) depends on \(a_4\) and \(a_7\). It is harmless, because in Lemma 6 \(\kappa_2\) cancels: \(\kappa_1/b_n\le25\gamma^{-2}N^{-2a_3m}\).
- All exponents in Lemma 1 are correct. In (A4) the union runs over at most \((N+1)^m\le N^{2m}\) sets \(U\), and \(2m+4-ga_4m\le-A-2\) if \(a_4\ge(A+8)/g\).
- The proof of (A3) also needs the distance from the spectrum of the ball without \(z\) and its neighbours. The text says this in brackets.

**Lemma 2.**

- *Step 1.* \(e_l,\beta_l,\mathcal S_l(e_l)\) are functions of \(V_W\) alone, so \(V_Y\) is independent of them. \(\mathsf D_l(e_l)\) and \(\mathsf P_l(e_l)\) are affine in each \(V_w\). The lower bounds at the two special points are right: \(|\mathsf D_l|\ge1\) and \(|\mathsf P_l|\ge\frac14|\beta_l|_\infty\). Then (P2) applies with at most \(2D\) variables. It needs only the Hölder condition. The case \(\beta_l=0\) is trivial.
- *Step 2.* I re-derived (2.2) and (2.3), also for \(y\) on the boundary of the box.
- *From one energy to all eigenvalues.* No net of energies is needed. The polynomials are evaluated only at the at most \(N\) numbers \(e_l\), which do not depend on \(V_Y\). Every \(E_i\) with \(|y-x_i|\ge2\ell_0\) lies within \(N^{C'}e^{-g\ell_0}\) of one of them, and \(\|\mathcal S_l(E)-\mathcal S_l(e_l)\|\le|E-e_l|(1+4D^2\gamma^{-2})\).
- \(a_6\) does not depend on \(a_5\). The counterexample with \(V\) constant on a diagonal is right.

**Lemma 3.** The chain has at most \(2\ell_0\) steps. Each step raises the first coordinate by 1 or 2 and loses at most the factor \(D_0\). All points stay in \(|x|\le\frac R2+4\ell_0+2\le R\). After that the path runs in a product of intervals in which (2.1) holds at *every* point, so it reaches the prescribed site. The loss is at most \(N^{a_6}\) per step, in at most \(D(|y-x_i|+4\ell_0)\) steps.

**Lemma 4.**

- (3.2) is exact, with the signs of the text: \(\varphi_U=a(\mathcal S-V_U)^{-1}\beta\).
- Normalisation: \(1-a^2=\|\varphi_U\|^2+\|G\mathsf T_U\varphi_U\|^2\) is negligible.
- Off-diagonal entries of \(\mathcal S\) are at most \(CN\gamma^{-1}e^{-g(12\ell-2)}\). For the diagonal, \((H_W-E)G\Gamma_z=\Gamma_z-\beta(z)\chi\) gives \(\Phi_z(E)\) up to a negligible error.
- Invertibility: \(|\tau_i^U(z)-V_z|\ge\frac\gamma4\) (the proof even gives \(\frac\gamma2\)), so \(\|\mathsf D^{-1}\|\le\frac4\gamma\).
- Size against \(N^{-Cm}\): negligible numbers are at most \(N^{C-ga_4m}\), with \(C\) independent of \(a_3,a_4,m\). So \(a_4\) can be chosen after \(a_3\).
- The error in (3.1) is relative to \(\max_{z'\in U}|\beta(z')|\). This is why \(z_n\) must be the maximum point in Section 4.
- (iv) is right: all other eigenvalues are at distance at least \(\frac\gamma4\) from \(E_i^U\).

## 4. Section 4: the exploration

**Lemma 5** is right. The case \(q=1\) is separate. For \(q\ge2\) one has \(|P(\tau_{j_0})|\ge\sigma^{2q-2}\), and (P1) with degree \(2q-2\le2m\) gives the bound \(p:=N^{C-\alpha a_3/2}\).

**The filtration of the text, made precise.** Fix \(Z\) and \(k'\). For \(1\le n\le m+1\) let \(\mathfrak F_n\) be the family of events \(\mathcal E\) such that \(\mathcal E\cap\{U_n=u\}\) is determined by \((V_x)_{x\notin u}\) for every \(u\subset Z\) with \(|u|=m-n+1\).

- The union formula in the text, \(\{U_{n+1}=u\}=\bigcup_z\{U_n=u\cup\{z\},z_n=z\}\), shows that \(\mathfrak F_n\) is a \(\sigma\)-algebra and \(\mathfrak F_n\subset\mathfrak F_{n+1}\).
- \(z_n,b_n,c_j,\tau_j\) are \(\mathfrak F_n\)-measurable, because the rule for \(z_n\) uses only the operator without the sites of \(U_n\), and \(\mathcal B_{z_n}\cap U_n=\{z_n\}\).
- Given \(\mathfrak F_n\), the variable \(V_{z_n}\) has the law \(\varrho\), and \(\mathcal F_n\in\mathfrak F_{n+1}\).

So \(\mathbb P(\mathcal F_n\mid\mathfrak F_n)\le p\) for each of the exactly \(m\) steps, and (4.3) follows.

**Order of quantifiers.** \(Z\) and \(k'\) are deterministic and fixed first; \(k'\) is indexed by the ordered eigenvalues of \(H_{\Lambda\setminus Z}\). The random objects (centres, support \(S\), the bijection \(i\mapsto j(i)\)) appear only in the inclusion \(\mathcal G(Z,k')\subset\mathcal F_1\cap\dots\cap\mathcal F_m\), which is deterministic. The union over at most \(N^m\) sets \(Z\) and \(N^{2m}\) vectors \(k'\) is taken at the end. This is correct.

**Second derivation, without a random order.** For a fixed bijection \(\pi:\{1,\dots,m\}\to Z\) put \(U_n^\pi=Z\setminus\{\pi(1),\dots,\pi(n-1)\}\), a *deterministic* set. Let \(\mathcal F_n^\pi\) be the event that \(\pi(n)\) is the point that the rule of the text selects in \(U_n^\pi\), and that the conditions of \(\mathcal F_n\) hold with \(U_n^\pi,\pi(n)\) in place of \(U_n,z_n\).

1. \(\mathcal F_n^\pi=\{V_{\pi(n)}\in M_n^\pi\}\), where the set \(M_n^\pi\subset\mathbb R\) depends only on the potential outside \(U_n^\pi\). It is empty if \(\pi(n)\) is not selected. By Lemma 5, \(\varrho(M_n^\pi)\le p\).
2. For \(l<n\) the event \(\mathcal F_l^\pi\) depends only on the potential outside \(U_n^\pi\), and \(\pi(n)\in U_n^\pi\). Integrating over \(V_{\pi(m)},V_{\pi(m-1)},\dots,V_{\pi(1)}\) in this order, Fubini's theorem gives \(\mathbb P(\bigcap_n\mathcal F_n^\pi)\le p^m\).
3. If \(\mathcal G(Z,k')\) occurs, the inclusion of the text gives \(\bigcap_n\mathcal F_n^\pi\) for the order \(\pi\) that is realised. So \(\mathbb P(\mathcal G(Z,k'))\le m!\,p^m\le N^mp^m\).
4. The union over \(Z\) and \(k'\) gives \(N^{4m}p^m\le N^{-(A+1)m}\), if \(\frac{\alpha a_3}2\ge C+A+5\) (the text has \(C+A+4\)).

So the adaptive order is not essential: even the crude union over all orders costs only one more factor \(N^m\). In fact the events "order \(\pi\) is realised" are disjoint, and backward induction over the decision tree gives \(p^m\) without \(m!\), which is the bound of the text.

**The inclusion.**

- \(|k_i|\beta_i^U(z')^2\le b_n\) for all \(z'\in U_n\) by the choice of \(z_n\), so (3.1) gives (4.4).
- \(b_n\ge(\gamma\kappa_2/5)^2>0\), because (4.1) gives some \(|\varphi_i(z_n)|\ge\kappa_2\).
- The error in (4.2) is at most \(25\gamma^{-2}N^{-2a_3m}+m\nu_*(\nu_*+\frac8\gamma)\le e^{-Q}\), if \(a_3>2a_1\) and \(a_4\) is large depending on \(a_3\).

## 5. Section 5, the Remark, and 7.1

**Lemma 7.** With \(\eta_0=\kappa_1\gamma/(4m)\), \(|\partial_v^2f_k|\le2m/\gamma\) and slope at least \(\kappa_1/2\), each of the at most \(2B_N/\eta_0+1\) intervals contributes at most \(C_1(4\kappa/\kappa_1)^\alpha\). The total \(N^{2m+1+C}\kappa_1^{-1-\alpha}\kappa^\alpha\le N^{2m+1+C-\alpha a_8m}\kappa_1\) is right.

**Counting and geometry.**

- There is always room. \(|z-x_*|\le6\ell+12\ell(\mathsf m-1)\le18\ell m^{1/D}\), and \(|z|+3\ell+1\le\frac R2+22\ell m^{1/D}\le R\) by (1.4). So \(R\ge Cm^{1+1/D}\log R\) is what the geometry needs.
- Spread centres, or centres near \(|x_i|=\frac R2\), do no harm. \(Z\) lies to the right of the rightmost centre, so \(z^{(1)}-x_i^{(1)}\ge6\ell\) for *all* \(i\in S\).
- \(m=2\) and \(D=2\) are covered.
- \(Z\) depends on the potential through \(x_*\). This is allowed, because Lemma 6 is uniform in \(Z\).
- Powers of the logarithm: \(\log\frac1{\kappa_1}\le C''m^{1+1/D}(\log N)^2\). One factor \(\log N\) comes from \(\ell\), the other from the loss per step in Lemma 3.

**Conclusion of 5.3.** \(4N^{-A-1}\le R^{-A}\), and all conditions of Lemma 6 hold for this \(Z\). Theorem 1 follows.

**Singular laws and heavy tails.** Theorem 1 is true for every law with (H) and (T): for singular continuous Hölder laws such as the Cantor law, because no density is used, and for heavy tails such as the Cauchy law (\(\zeta<1\)). (T) is used only for (A0), that is, for \(|V_x|\le N^{a_0}\) in the box. Through \(B_N\) it enters \(\mathcal K\), \(D_0\), the bound for \(|\tau_i^U(z)|\) and the interval \([-B_N,B_N]\) in Lemmas 5 and 7. Section 7.1 describes this correctly.

**Remark and 7.1.** The lower bound 1 for the exponent is right, with the additional line of F7. The sufficient condition in 7.1 (\(\max_x|\sum_ic_i\varphi_i(x)^2|\ge\exp(-(\log N)^C)\max|c_i|\)) does follow from Lemma 7.

## 6. Numerical tests: evidence, not proof

\(D=2\), small boxes. The formulas (2.2), (2.3), (3.1) and (3.2) were tested with 200 to 700 bits. If no law is named, it is the uniform one.

| Test | Result |
|---|---|
| Formula (3.2), 2 and 3 sites | relative residual at most \(5\cdot10^{-84}\) (300 bits) and \(9\cdot10^{-207}\) (700 bits); signs confirmed |
| Errors in Lemma 4 for \(6\ell=4,6,8,10,12\), medians of 72 samples | \(\lvert E^U-E\rvert\) falls from \(1\cdot10^{-6}\) to \(6\cdot10^{-12}\), off-diagonal entries from \(3\cdot10^{-4}\) to \(4\cdot10^{-9}\), relative error of (3.1) from \(3\cdot10^{-3}\) to \(1\cdot10^{-4}\) |
| Largest relative error of (3.1), \(6\ell=4,6,8\) | without conditions 57, 18, 12 (512 values each), always with a small gap. If the three gaps that (A1) and (A2) control are at least 0.1: 0.33, 0.08, 0.0003 (87, 25 and 11 values). So the good event is needed, and on it the error decays |
| Lemma 4(iv), 4 nested sets, 2400 runs | tracking correct in 96.4 %. All 86 failures have an eigenvalue gap of \(H_\Lambda\) below 0.03; only 173 runs have larger gaps |
| (2.2), (2.3), also at faces and corners; uniform, Cauchy, Cantor law | relative error at most \(2\cdot10^{-84}\) |
| Ratio \(\max_{w\sim y}\lvert\varphi_i(w)/\varphi_i(y)\rvert\), \(R=6\) | the probability of exceeding \(10^k\), \(k\le5\), is \(10^{-k}\) times 0.6 to 1.4 (uniform, Cantor) or 2 to 9 (Cauchy), a power law as in (2.1) |
| Lemma 5 with maximal cancellation, \(q\le5\) | exact measure \(\sim s^{\alpha/(q-1)}\) for the uniform and the Cantor law, always below the bound. So a loss \(e^{-Q}\) with \(Q\approx m\log N\) is really needed in this method |
| Lemma 7 | both derivative formulas agree with finite differences, the bound for \(\partial_v^2f_k\) was never violated; the covering bound was far from sharp, so this is a weak test |
| Exploration, 24000 runs, 3 sites | the uncovered values are uniform given the past (28 tests, smallest p-value 0.051); all 6 orders occur; a control in which the choice looks at \(V_z\) is detected at once |
| Geometry of 5.2, \(D=2,3,4\), \(m\le250\), exact integers | 3348 configurations, no violation |
| \(\min\lvert\sum k_iE_i\rvert\), \(m=2,3,4\), \(R\le12\), three laws | medians of \(\log(1/\min)\) are 0.66 to 0.88 times \(m\log N'\), the pigeonhole order (\(N'\) = number of admissible indices) |

## 7. Literature

**Opened and read at the cited places, described correctly** (apart from F3 and F8): [AW], [Ba], [Bor], [DS], [GL], [GN], [LLZ], [LSZ], [LZ], [NTV], [Si] (scan), the companion passages [G, 9.3], [O, 2 and 5.3], [S, 0.3 and 4.4], and Aizenman–Schenker–Friedrich–Hundertmark, arXiv:math-ph/9910022v3, Theorem 1.1, its Corollary and Lemma B.1. The last one covers Hölder laws, all regions and no moment condition, as 7.2 says.

**Is Theorem 1 known?** I found nothing that contains it, and no bound \(\exp(-Cm^b(\log R)^c)\) with \(b<2\) for \(D\ge2\). I searched arXiv (about 24 queries), the Hexagon catalogue (47 titles on the Anderson model and 8 further searches), Zenodo and the web. The closest results are:

- [Ba, Section 2.2]: two solutions with fixed different energies, \(D\ge2\);
- [Kl, Lemma 2.4]: two eigenvalues; \(D=1\), or energies more than \(2D\) apart;
- [FKS1, Theorem 7]: several eigenvalues, \(D=1\), constant not specified;
- [AW, Theorem 3.1]: needs different profiles;
- [Bor, Lemma II.5]: \(\exp(-CN4^N)\);
- [Ba, Appendix B] and Wen: lower bounds for Green functions and eigenfunctions.

So the claim in 7.3 is justified as far as I can see. I also did not find Lemmas 2 and 3 in the form used here.

**Not opened:** the supplement of Wen's preprint (the server answered "too many requests"); the 2026 preprint on \(D=2\) for the uniform law on which hexagon:2612.00422v1 is based; the papers on several eigenvalues that I know only through [G, Section 9.3].

## 8. Limits of this audit

I did not check Section 6 and Theorems 2 to 4, and I did not compute explicit constants. For Klopp, Wen, Barez and Fishman–Krivolapov–Soffer I checked what they state and how they argue, not the correctness of their proofs. The programs are in `checks/higher-dimensions-audit-a`.
