*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the paper `papers/p308-lyapunov-exponents-strip-every-bounded-density.tex`, about its version before the corrections (sha256 `d9914c4bae79a22c...`). The corrections F1 to F10 are carried out in the published version. No human has checked the paper or this report. sha256 of the original report: `b8fe00626090e6161e25cc737a92d8b1f13177fb878f8afd2ce7a59c90df78e5`.*

# Audit of the paper "A polynomial lower bound for the Lyapunov exponents of the Anderson model on strips with a bounded single-site density" (P308)

*Report of an AI agent, 30 December 2026. The auditor had no part in writing the paper. No human has checked this report.*

**Object.** `p308-lyapunov-exponents-strip-every-bounded-density.tex`, 1848 lines, sha256 `d9914c4bae79a22c818f987968950c49d91519b5937340c7751522004a762662` (the expected value), and the PDF with 43 pages, sha256 `69d4173333627092aefa954d8be6536edd06a86df2927669a9b45ddd08e56e45`. The TeX file compiles without errors, and its text is the text of the PDF. Line numbers (l.) belong to the .tex. Numbers of statements and formulas are the printed ones.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.**

**Every numbered statement: VALID.** Each one is true as stated and completely proved, if one accepts the theorems that the paper quotes (Goldsheid–Margulis, Goldsheid, Macera–Sodin, and textbook facts). I found no mathematical error, no gap, no circle in the choice of the constants, and no theorem that is stronger than its proof.

The fixes are ten small corrections of the text (F1–F10 in Section 9). No statement, constant or proof changes. Three of them matter:

- **F1.** The paper does not say that an inequality of the type of its main Theorem 19 is already in the OpenAI manuscript for uniform laws. The earlier paper P308a of the same collection says it.
- **F2.** One formula is credited to the OpenAI manuscript that is not there in this form.
- **F3.** The sentence on the independent proof is out of date.

All corrections were delivered as a patch, which has been applied. In the open sources I found no earlier proof of the theorem outside this collection.

## 2. How I worked

- I read the paper completely several times and derived every formula again.
- My opinion on every section was written down (12:04 UTC) before I opened the older text and its three audits.
- I wrote my own programs for the identities and for attempts to find counterexamples. They are evidence only.
- I opened the open sources and compared the quotations, theorem numbers and hypotheses.
- I wrote second derivations of the two steps that I consider most critical, and of two more.
- After the draft of this report was finished, I read the whole .tex once more and derived every step again without my notes. This pass found nothing new.

## 3. Verdict for every statement

"Constants" says on what the constants of the statement depend.

| Statement | l. | Verdict | Constants |
|---|---|---|---|
| Theorem 1 | 138 | VALID | \(c(\rho,E)\) |
| Theorem 2 | 147 | VALID | explicit bound \(\log(1/\zeta)\), \(\zeta=\zeta(\rho,E)\); a bounded density is not needed |
| Theorem 3 | 156 | VALID | (a) \(c(\rho)\); (b) \(\delta_0,c\) depend on \(\rho,E_*\); (c) \(E_1(\rho)\) |
| Corollary 4 | 165 | VALID | \(c(\rho)\) of Theorem 3(a) |
| Section 2.1, 2.2: (2.1)–(2.8) | 240–305 | VALID | none |
| Lemma 5 | 309 | VALID | none |
| (2.12) | 383 | VALID | \(2C_0/\mathcal N\), absolute otherwise |
| (G1)–(G5) | 426–431 | VALID | \(K=20\), \(L\ge100\) |
| Section 3.2: (3.1)–(3.4) | 445–478 | VALID | none; no bound for \(\Theta\) is used |
| Lemma 6 | 480 | VALID | \(5+C_1\) |
| Lemma 7 | 498 | VALID | explicit |
| Lemma 8 | 506 | VALID | none |
| Lemma 9 | 543 | VALID | \(C(C_1)\); dimension \(\ge k-6\) |
| Lemma 10 | 575 | VALID | \(C(C_1)\) |
| Lemma 11 | 585 | VALID | \(L_0(C_1)\); \(K=20\) |
| Lemma 12 | 633 | VALID | \(L_0(C_1)\) |
| Lemma 13 | 689 | VALID | \(\nu,C_2,C_3,C_1,K\) |
| Section 5.3: (5.5)–(5.10) | 729–768 | VALID | the same; no bound for \(\Theta\) |
| Lemma 14 | 776 | VALID | absolute |
| Lemma 15 | 788 | VALID | explicit |
| Proposition 16 | 840 | VALID | \(\mathfrak a_0,C_{\rm p}\): \(\nu,C_2,C_3,C_1,K\); \(L_0\) also on \(\omega\) |
| Section 7.1, 7.2: (7.1)–(7.3) | 953–990 | VALID | \(F_*,\omega,c_\Phi\) depend on \(F\) |
| Lemma 17 | 992 | VALID | \(C(c_E)\); \(L_0\) from \(10s_0\le2\varepsilon\le1\) |
| Section 7.3: (7.4)–(7.6) | 1012–1049 | VALID | \(\varpi\) depends on \(L\) and the good cell; \(H_\mu=4\pi/c_\Phi\) |
| Lemma 18 | 1053 | VALID | \(L_0(\nu,C_2,C_3,c_E,C_1,K)\) |
| Theorem 19 | 1087 | VALID | \(\theta_L,L_0\): \(\nu,C_2,C_3,c_E,c_\Phi,\omega\) |
| Lemma 20 | 1158 | VALID | \(c_4\): only the sequence \((\varrho_j)\) and its period \(q\) |
| Lemma 21 | 1227 | VALID | \(q,\mathsf a\) depend on \(F_*,E\) |
| Lemma 22 | 1263 | VALID | no rate is claimed |
| Proposition 23 | 1285 | VALID | \(\nu,C_3,c_E,L_0\) depend on \(F,F_*,E\); \(C_2=6\) |
| Lemma 24 | 1333 | VALID | \(l_0\) absolute |
| Corollary 25 | 1365 | VALID | \(l,\mathcal K_0\): \(\rho,E,\varepsilon_1\), good cell; not \(W,N,z\) |
| Lemma 26 | 1404 | VALID | \(C\) absolute |
| Lemma 27 | 1424 | VALID | \(C_5=256\,\mathcal K_1^4l^2\), \(\mathcal K_1^2=560\,\mathcal K_0^2/\sigma\) |
| (9.5)–(9.8) | 1448–1478 | VALID | \(C_6(l,L)\), \(C_7(C_6,H_\mu)\) |
| Proposition 28 | 1482 | VALID | \(W_0=9l\), \(l\), \(C_8\): \(\rho,E\), good cell |
| Theorem 29 | 1512 | VALID | \(c(\rho,E)\) |
| Lemma 30 | 1520 | VALID | the absolute number 8 |
| (10.1)–(10.7) | 1531–1595 | VALID | \(W_1\) depends on \(\Vert\rho\Vert_\infty,C_8,l\) |
| Section 10.6 (small widths) | 1597–1614 | VALID | quotation correct and applicable |
| Remarks of Section 12 | 1642–1653 | VALID | – |
| (A.1), claim and Steps 1–5 of A.2 | 1685–1749 | VALID | \(L\) before \(\delta_1\); then \(l,\mathcal K_0\) uniform in \(\delta\) |
| (A.4)–(A.7), Steps 1–4 of A.3, remark | 1751–1795 | VALID | \(\ell\) before \(\delta_0\); \(W_2=2\ell+5\) |
| A.4 | 1797–1813 | VALID | \(q(E)=48\,C_9\,e(E)\) |

## 4. The order of the constants

There is no circle. The order is:

1. \(\rho,E\); then \(c_\rho\) and the compact set \(F\subset(E-4,E+4)\); then \(h,\Phi,F_*,\omega,c_\Phi\).
2. \(q,\mathsf a\), \(C_1=5\), \(C_2=6\), \(C_3=\varrho_+/\varrho_-\), \(c_E=|\mathsf a-E|/2\); then \(t,\nu\) and the set \(\mathsf U\) of Proposition 23. None of them depends on \(L\).
3. \(K=20\), \(\Delta=2C_2+30\), \(\kappa=\frac1{40}\); then \(\mathfrak a_0,C_{\rm p}\), then \(\mathfrak a_1=2C_{\rm p}\mathfrak a_0^2+1\), then \(L_0\).
4. \(L\) with \(\theta_L\le\frac1{64}\). This fixes \(\varepsilon,\sigma,s_0\), the design, the law \(\mathcal P\), \(\varpi\) and \(H_\mu\).
5. \(\varepsilon_1=32^{-510}\); then \(l\), then \(\mathcal K_0\) and \(W_0=9l\). Now \(W\ge W_0\) and \(N\ge\max(W,16l)\) are arbitrary.
6. \(N=\lceil W^{150}\rceil\), \(W\ge W_1\).

The point at which a circle could hide is \(\Delta\): it enters the density bound \(1/r_x\le CL^\Delta\) near the boundary, and so \(\mathfrak a_0\). But \(\Delta\) depends only on \(C_2=6\), and \(C_2\) comes from (P3) and not from Proposition 16. In the list of Section 1.7 only the description of \(L_0\) is not exact (F6).

## 5. The parts that only the writer had checked

**5.1. Lemma 20, (P3).** Correct.
- (8.1): a bond with both ends in \(U^{\circ*}\) gives \(-\hat\psi_x\hat\psi_y(g_x-g_y)^2\). A bond with one end in \(U^{\circ*}\) has \(g_y=0\) at the other end and gives the same.
- (8.2): \(\partial_\varkappa(\hat\psi_x\hat\psi_y)=(\mathsf f_j+\mathsf f_{j+1})\hat\psi_x\hat\psi_y=\mathsf s_j\hat\psi_x\hat\psi_y=|\hat\psi_x\hat\psi_y|\).
- (8.3): \(\mathsf h_x^2\le2L(\varrho_+/\varrho_-)^2\mathfrak E\) and at most \(5L^2\) sites give \(|\mathsf h|^2\le10L^3(\varrho_+/\varrho_-)^2\mathfrak E\). So \(c_5=(\varrho_-/\varrho_+)^2/10\).
- (8.5): \(-l'=2\delta/\tau_*=\frac12c_5L^{-3}\) and \(2|l\sum\mathsf f\,\mathsf h^2|\le q\delta|\mathsf h|^2\). The sum is \(\le0\) exactly for \(\delta\le c_5L^{-3}/(2q)\).
- (8.4): for fixed \(g\) the form decreases, and \(g\mapsto\mathsf h(\varkappa)\) is bijective. So a negative space of dimension \(N_\delta(\varkappa_0)\) stays negative. Multiple eigenvalues do no harm, because no eigenvector is followed.
- The bad set has measure \(\le\tau_*|U^\circ|\le20L^5\delta/c_5\). So \(c_4=\min(c_5/(2q),c_5/20)\) depends only on \((\varrho_j)\) and \(q\), and not on \(L,U,\nu\).
- The use of the law of inertia is not new: it is in the proof of [OAI26, Lemma 4.2] (F8).

**5.2. Section 4.** Correct.
- *The cut corners are different.* Suppose that \(\tau_0,\dots,\tau_{i-1}\) are different. Lemma 11 with \(m=i\) says that each of them is open for \((U_i,\Theta_i)\). So the next closed corner is a new one, its number \(k\) is still \(K\), and \(U_{i+1}\) is a shape by (G5).
- *The event \(\{U=U'\}\).* All \(U_i\) contain \(U'\), and \(\Theta_i\) is a function of the exterior and of \(v\) on \(Q\setminus U_i\subset Q\setminus U'\). So the event is decided there.
- *Measurability.* The set \(\mathfrak K_{\mathsf x}\) is the intersection of an open and a closed set in a \(\sigma\)-compact space. So it is \(\sigma\)-compact, and so is its projection. Tarski–Seidenberg is not needed.
- *Dimensions.* Lemma 9 loses \(2+3+1\). For \(U'\) one has \(\dim\ge K-5\), then \(-2\) for \(\alpha_0=\alpha_K=0\) and \(-4\) for the first sites of the removed fronts. \((K-6)+(K-11)=23>20\). The argument needs \(K\ge18\).

**5.3. Section 9.** Correct.
- *Candidate roots.* An interval of length \(m\) contains at least \(m/\bar L-1\) first coordinates and \(m/(2\bar L)-1\) second ones. The gap across the seam is smaller than \(2\bar L\). For \(m\ge4\bar L\) the product is at least \(3m^2/(16\bar L^2)\).
- *Patterns.* \(W\ge9l>6l+1+2\bar L\), so no tile meets the box from two sides. The number of patterns depends only on \(l,L\).
- *Null set.* In the proof of Lemma 24 only \(v_x=V_x\) with \(u_x\ne0\) occurs, and such an \(x\) is not in \(O\). So the null set does not contain the \(s_o\). This is needed in A.2, Step 4.
- *Lemma 26.* \(n+1\ge i_*-3\ge N/l-7\ge N/(2l)\) for \(N\ge14l\). Index distance \(\ge9\) gives a distance \(\ge8l\) across the seam, because \(W>(B-1)l\). \(255=15\cdot17\). The sum is \(\frac W4\sum4^{-(n+1)}\).
- *Constants.* \(56=7\cdot8\); \((a-b)^2\le2(\tilde a-\tilde b)^2+8C_6^2N^{-2}\); \(\frac1{64}\cdot2\cdot2=\frac1{16}\); \(\mathbb E\,\mathrm{Sh}_o\le2e_k/k\); factor \(1+\frac1{4k}\).
- *Cost of a path.* It is well defined, and (9.4) holds for all configurations. The function \(\varphi\) does not contain the \(V_o\), \(o\in O\). This is needed in (9.6).

**5.4. Section 10.** Correct.
- *Lemma 30.* The three parts give \(4\Vert\rho\Vert_\infty/t+4\Vert\rho\Vert_\infty^2/t^2\). The constant \(8\Vert\rho\Vert_\infty\) is the one of [ASFH01, (B.5)] for \(\tau=1\).
- *(10.3).* The additional term is \(\int_{W^{10}}^\infty8\Vert\rho\Vert_\infty W^3s^{-2}ds=8\Vert\rho\Vert_\infty W^{-7}\). The exceptional probabilities are \(24\Vert\rho\Vert_\infty W^{-7}\) and \(CW^{98+5/4-112.5}=CW^{-13.25}\).
- *Macera–Sodin.* (A) holds with \(\eta=\min(\beta,1)\), (B) since \(L_x=1\), (C) since \(\mathcal V-\mathcal V\) contains multiples of all \(\delta_i\delta_i^{T}\) and the cycle is connected.

**5.5. Section 12.** Correct.
- Moments enter only in the existence of the exponents and in the theorem for small widths. So \(\mathbb E\log^+|V_x|<\infty\) is enough for all sufficiently large \(W\).
- The remark on regular subsets: the induction works, \(|F|\ge1-\sum4^{-j}=\frac23\), and \(F\) is compact for closed intervals.

**5.6. Appendix A.1, A.2.** Correct.
- *Continuity.* Three events with probability \(>\frac23\) each have a common point. So \(|\gamma_W(E)-\gamma_W(E')|\le3\epsilon\).
- *Positivity of \(\omega\).* Replacing \(\omega(r)\) by \(\max(\omega(r),r)\) keeps all properties and makes \(\delta_1>0\) possible.
- *Normalisation.* \(\mathcal N_s^\delta\ge c_\Phi-\pi^{-1}\mathsf d_\delta(\mathsf c_s+i\sigma)\), because the comparison is with \(h^*(\mathsf c_0)\) and not with \(h_\delta^*(\mathsf c_0)\).
- (A.2): the constant is \(\pi\cdot1\cdot\frac12\cdot2\pi=\pi^2\).
- (A.3) is needed only for radii in \([r_L,1]\), and \(L\) is fixed before \(\delta_1\).

**5.7. Section 7.** Correct.
- \(h=\pi\tanh(g_F/2)\) with \(0<\operatorname{Im}g_F<\frac\pi2\): so \(|h|<\pi\), \(\operatorname{Im}h>0\) and \(0\le\Phi\le1\).
- (7.5): the integral is at most \(2s_0\cdot\frac2{\pi c_\Phi\sigma}\cdot C(L)\). So \(\varpi=\min(\frac12,c_\rho^{|Q|}\pi c_\Phi\sigma/(4s_0C(L)))\) is right.
- Lemma 17: for \(5s_0\le t\le\varepsilon\) the average is \(\le2\omega(2\varepsilon)\). Smaller radii occur only in the maximal function on \(I_0\). This is what A.2 needs.
- (7.12): Cauchy's estimate with radius \(\frac14\) and Harnack's constant \(7\) give \(4\cdot7=28\).

## 6. The questions of special care

- **Is a bound for \(\Theta\) used?** No. \(\Theta\) enters only through three facts. First, \(\operatorname{Im}\Theta\ge0\) gives \(\Vert(1-i\Theta)^{-1}\Vert\le1\). Second, \(\mathsf K\) is a contraction. Third, the rows of sites in \(U^\circ\) contain no entry of \(\Theta\). The bound \(\Vert(G_0)_{\partial\partial}\Vert\le\varepsilon^{-\kappa}\) in Lemma 18 is not a hypothesis on the exterior. It fails only on the set \(\mathcal B\), and the weight of \(\mathcal B\) is controlled by Proposition 16(ii) with \(\mathfrak a=\mathfrak a_1(\log L)^2\).
- **Null sets.** The reference potentials at ports depend on other potentials. By the argument for (2.7) the invertibility of \(\mathcal D\) does not contain them. For a fixed parameter \(s\) and fixed potentials on \(\mathcal N_0\), Section 5.3 gives invertibility for almost all \((v_z)_{z\in\partial}\). So no exceptional set can hide here.
- **Are the choices of the constants free of circles?** Yes, see Section 4.
- **Is the inequality for one cell proved with the weight that the closing needs?** Yes. The weight is \(|\mathsf t|^2=\frac14|S_{ja}|^2\), for each source \(j\) separately. In the proof of (9.7) it is multiplied by \((\tilde\varphi_o(x(j))-\tilde\varphi_o(o))^2\), which does not depend on the tile. Then one sums over \(j\).
- **Does the random order really cost only a small power?** Yes. The factor is \(\prod_{k\le n}(1+\frac1{4k})\le2n^{1/4}\le2(NW)^{1/4}\) for every fixed value of the coins. No average over the coins is used for this factor. The coins are averaged only in \(\mathbb P(\mathcal G^c)\le CW4^{-N/l}\).
- **Are the quoted theorems used within their hypotheses?** Yes: [MS22] Theorems 1 and 2, Corollary 3.2 and Proposition 3.3 under (A)–(C). [GM89] and [G95] are used only in the form in which [MS22, Section 3.2] quotes them. Fatou, Lebesgue, Egorov, Hardy–Littlewood in \(L^2\), Harnack, Fejér, Riemann–Lebesgue and Sylvester are used in standard form.

## 7. Second derivations

I consider two steps most critical: Lemma 11, on which the treatment of an arbitrary exterior rests, and the mean over \(s\) in Theorem 19 for a merely measurable boundary function.

**7.1. Lemma 11 by Green's formula.** (Audit A, Section 6.1, has the same idea. I wrote mine down before I opened it.)

Notation of the paper; \(\delta:=L^{-1/2}\), \(\mathcal E:=\Lambda\setminus U\), and \(f^+_z:=\sum_{b\in\mathcal E,\,b\sim z}f_b\) for \(z\in\partial\).

*(1)* If \(\mathcal Df=\mathcal Dg=0\) on \(\mathcal E\), then \(\sum_{z\in\partial}(f^+_zg_z-g^+_zf_z)=0\). For the proof multiply the equation for \(f\) by \(g\) and the one for \(g\) by \(f\), sum over \(\mathcal E\) and subtract. As \(\mathcal D\) is symmetric, only the bonds between \(\mathcal E\) and \(\partial\) remain.

*(2)* Let \(\tau\) be closed for \(U\). For \(\alpha\in\mathcal W\), \(\dim\mathcal W\ge K-6\), put \(f:=\mathsf y_\alpha\) on \(\partial\) and \(f:=-\mathsf T^{-1}M^T\mathsf y_\alpha\) on \(\mathcal E\). Then \(\mathcal Df=0\) on \(\mathcal E\), \(|f_\partial|\le C\delta|\alpha|\) and \(f^+=-\Theta\mathsf y_\alpha=\mathsf q_\alpha+O(\delta|\alpha|)\).

*(3)* Let \(\tau\) be closed for \(U'\) too. For \(\alpha'\in\mathcal W'\) with \(\alpha'_0=\alpha'_K=0\) let \(g\) be the function \(\mathsf h\) of (4.2). Then \(\mathcal Dg=0\) on \(\Lambda\setminus U'\supset\mathcal E\), and \(g(x_i)+g(x_{i+1})=\mathsf p_i+O(\delta|\alpha'|)\) with \(\mathsf p_i=\alpha'_i+\alpha'_{i+1}\). On the subspace where \(g\) vanishes at the first site of each removed front we have \(|g_\partial|+|g^+|\le C|\alpha'|\). Its dimension is at least \(K-11\), and \(|\alpha'|\le C|\mathsf p|\).

*(4)* Insert both functions in (1). The second term is \(O(\delta|\alpha||\alpha'|)\), so \(|\sum_i\alpha_i\mathsf p_i|\le C\delta|\alpha||\mathsf p|\). Since \((K-6)+(K-11)>K\), there is \(\mathsf p\ne0\) with \(\bar{\mathsf p}\in\mathcal W\). For \(\alpha=\bar{\mathsf p}\) this gives \(|\mathsf p|^2\le C\delta|\mathsf p|^2\), which is false for large \(L\). ∎

Only the symmetry of \(\mathcal D\) and \(|v-E|\le C_1\) on \(U\setminus U'\) are used.

**7.2. The mean over \(s\) by exact identities.** (Audit B, Sections 5.1 and 5.2, has similar identities and also uses Carleson's theorem. The error terms below are smaller.)

Fix \(\eta\) and the other potentials outside \(\mathcal B\). Put \(\mathsf y:=-G_0p\) and \(\mathsf e_x:=\mathsf y(x)-\psi_x\) for \(x\in\mathcal N_0\). Then \(|\mathsf e|\le\varepsilon^{1-2\kappa}\) by (5.7) and (5.3). Because of \(\varsigma_x(s)=s/((1+s)\psi_x)\),
\[
(\mathcal H_v+\Sigma_s)(1+s)\mathsf y=-p+s\,(\mathsf e/\psi)\mathbf 1_{\mathcal N_0},\qquad\text{so}\qquad -G_sp=(1+s)\mathsf y-s\,G_s(\mathsf e/\psi).
\]
With \(\sum_x\mathsf e_x=\mathsf c_0-\xi_0(0)\) this gives, without any error term,
\[
\xi_0(s)-\mathsf c_s=(1+s)^2(\xi_0(0)-\mathsf c_0)-s(1+s)\sum_x\frac{\mathsf e_x^2}{\psi_x}+s^2(\mathsf e/\psi)^TG_s(\mathsf e/\psi),
\]
\[
p^T\mathsf z_s=(1+s)\,p^T\mathsf z_0+s\sum_x\frac{\mathsf e_x}{\psi_x}\,\mathsf z_s(x).
\]
Hence \(X_s=(1+s)^2X_0+O(\varepsilon^{3/2-4\kappa})\) and \(\hat p^T\mathsf z_s=(1+s)\hat p^T\mathsf z_0+O(\varepsilon^{3/2-4\kappa})|\mathsf r|\). So \(|\mathsf t_s-\mathsf t_0|\le C\varepsilon^{3/2-7\kappa}|\mathsf r|\), which is better than Lemma 18, and \(\xi_0'(s)=\mathsf c_0-E+O(\varepsilon^{2-4\kappa})\).

*The mean.* Let \(\zeta(s)=a(s)+ib(s)\) be one of the curves \(\xi_0(s)\), \(\mathsf c_s+i\sigma\). As \(a\) is monotone with \(|a'|\ge c_E/2\), the image of \(ds\) gives to the box over an interval \(I\) at most the mass \((2/c_E)|I|\), whatever \(b\) is. So it is a Carleson measure with the constant \(2/c_E\). Split \(\mathsf d=\mathsf d\mathbf 1_{I_0}+\mathsf d\mathbf 1_{I_0^c}\) with \(I_0=[\mathsf c_0-10s_0,\mathsf c_0+10s_0]\).
- For the first part Carleson's embedding theorem in \(L^2\) and Cauchy–Schwarz give \(\int P[\mathsf d\mathbf 1_{I_0}](\zeta(s))ds\le Cs_0^{1/2}\Vert\mathsf d\mathbf 1_{I_0}\Vert_2\le Cs_0\,\omega(10s_0)^{1/2}\).
- In the second part the Poisson kernel is at most \(Cs_0/|y-\mathsf c_0|^2\). A dyadic sum gives \(C(\omega(2\varepsilon)+\varepsilon^{1/2})\).

Together with (7.12) this is again \(\mathbb E_s|\mu_s|\le C\theta_1(L)\). ∎

**7.3. Closing in random order by thinning.** (The same idea as in [OAI26, Theorem 7.3].) Fix the coins. Let \(\mathcal A_p\) contain each \(o\in O\) with probability \(p\), independently, and let \(e(p):=\mathbb E\,\mathrm{En}(\mathcal A_p)\). Russo's formula, Lemma 5, (C2) for every source and (9.5) give
\[
p\,e'(p)=\mathbb E\sum_{o\in\mathcal A_p}\bigl[\mathrm{En}(\mathcal A_p)-\mathrm{En}(\mathcal A_p\setminus\{o\})\bigr]\ge-2\,\mathbb E\sum_{o\in\mathcal A_p}|\mu_o|\mathrm{Sh}_o\ge-\tfrac14e(p)-CnpN^{-2}.
\]
So \((p^{1/4}e(p))'\ge-Cnp^{1/4}N^{-2}\), and \(p^{1/4}e(p)\le e_n+CnN^{-2}\). For \(p=1/n\), \(n\ge2\), the set \(\mathcal A_p\) is empty with probability \((1-\frac1n)^n\ge\frac14\). Hence \(e_0\le4n^{1/4}(e_n+CnN^{-2})\). This is the power of (9.8), with exactly the weight of (C2). ∎

**7.4. (P3) by crossings.** \(N_0(\varkappa)\) is non-decreasing with values in \(\{0,\dots,|U^{\circ*}|\}\). By (8.4) an eigenvalue in \([0,\delta)\) at \(\varkappa_0\) gives \(N_0(\varkappa_0+\tau_*)\ge N_0(\varkappa_0)+1\), and one in \((-\delta,0)\) gives \(N_0(\varkappa_0-\tau_*)\le N_0(\varkappa_0)-1\). So a bad \(\varkappa_0\) is within \(\tau_*\) of a jump of \(N_0\) or of an end point of \([-1,1]\). The bad set has measure at most \(2\tau_*|U^\circ|\le40L^5\delta/c_5\). ∎

## 8. Literature and credit

**Is the theorem known?** I found no open text that proves a polynomial bound for every bounded density, except the texts of this collection. (Searches on 30 December 2026: the arXiv lists up to 29 December, the phrase search of Hexagon, the code search of GitHub, and the web. The search of Zenodo answered "429", so Zenodo is covered only through the web search.) The theorem seems to be new. The nearest texts are these; except for one they are unrefereed. I read their abstracts, and of the OpenAI manuscript also the parts that the paper quotes.
- *Planar manuscripts.* They treat special classes of laws: uniform laws (the OpenAI manuscript), a class of densities that are positive and regular on finitely many intervals ([Zenodo 24404912](https://zenodo.org/records/24404912), 20 November 2026), laws with a Gaussian component ([Hexagon 2612.00422v1](https://hexagonmath.org/2612.00422v1)), laws with a Cauchy component (S. Hokanson, 22 December 2026, in the repository [shok-ing/maths-2026](https://github.com/shok-ing/maths-2026)), and Gaussian laws ([Hexagon 2612.01988v3](https://hexagonmath.org/2612.01988v3), 24 December 2026, with the companion [2612.03368v1](https://hexagonmath.org/2612.03368v1)). A text search found no theorem on \(\gamma_W\) in them. If they are correct, bounds that do not depend on \(W\) follow for these laws through the criterion [P308a, Theorem 3]. The paper says this in Section 1.3 and refers to the list in [P308a, Section 8].
- *Other models.* [arXiv:2611.09776v1](https://arxiv.org/abs/2611.09776v1) and [arXiv:2611.00598v1](https://arxiv.org/abs/2611.00598v1) treat block models with full Gaussian blocks. [arXiv:2612.36895v1](https://arxiv.org/abs/2612.36895v1) treats finite volumes in dimensions \(d\ge3\).
- *The exact rate.* I. Goldsheid and S. Sodin ([arXiv:2012.03017v2](https://arxiv.org/abs/2012.03017v2), Comm. Math. Phys. 392 (2022), 125–144, refereed) call it a conjecture that no eigenfunction decays faster than with the rate \(\gamma_W(E)\), and they prove for sufficiently regular laws that this rate is attained along a subsequence. S. Hokanson, "The exact decay rate of localized eigenfunctions on random strips" (same repository as above, December 2026), claims the conjecture. Neither text gives a bound in terms of \(W\). Corollary 4 needs only the other direction, which is the theorem of Macera and Sodin. The authors could mention these two texts after Corollary 4; this is optional and not in the diff.

**Is the credit fair and complete?** Yes, after F1, F2, F7 and F8.

**Are the quotations exact?** Yes. I compared them with these versions:

| Source | Version | Result |
|---|---|---|
| Bourgain, strip | [arXiv:1305.0176v1](https://arxiv.org/abs/1305.0176v1) | the long quotation, Corollary 6 and the remark on Schenker's technique are exact |
| Bourgain, compact groups | [arXiv:1501.01597v2](https://arxiv.org/abs/1501.01597v2) | exact |
| Binder–Goldstein–Voda | [arXiv:1310.0514v2](https://arxiv.org/abs/1310.0514v2), [arXiv:1408.0538v1](https://arxiv.org/abs/1408.0538v1) | Theorem 1.2, the remark after it, and the abstract on \(W^{-1}\): exact |
| Schulz-Baldes | [math-ph/0405018v1](https://arxiv.org/abs/math-ph/0405018v1) | Theorem 1: exact |
| Schenker | [arXiv:0809.4405v2](https://arxiv.org/abs/0809.4405v2) | correct |
| Drogin | [arXiv:2508.05802v2](https://arxiv.org/abs/2508.05802v2), [arXiv:2608.22543v1](https://arxiv.org/abs/2608.22543v1) | Theorem 1, the list of open problems, Theorem 1.2: exact |
| Macera–Sodin | [arXiv:2110.00097v2](https://arxiv.org/abs/2110.00097v2) | (A)–(C), Theorems 1 and 2, Corollary 3.2, Proposition 3.3, continuity in Section 1.1: exact |
| Aizenman–Schenker–Friedrich–Hundertmark | [math-ph/9910022v3](https://arxiv.org/abs/math-ph/9910022v3) | (B.5), Theorem 1.1, the factor \(2d(2d-1)\) in the Corollary, the end of the proof of Theorem 4.1: exact |
| OpenAI manuscript | [openai/math](https://github.com/openai/math), family 261 | exact except for F1, F2, F8 |
| P308a | `papers/` of [paatai/bourgain-problems](https://github.com/paatai/bourgain-problems) | exact except for F7; the comparison \(90/149\) is right |

**The announcement of Shmalo and Sodin** ([Zenodo 25156700](https://zenodo.org/records/25156700), restricted, withdrawn on 24 December 2026). The public abstract agrees with l.182. The page answered "403" and the interface "410"; I did not try again. A search tool showed me snippets of the restricted text and stored cached copies. I did not open these copies, and I use nothing from them. The public metadata also name a manuscript of M. Lohmann and S. Sodin, "On the Lloyd-Anderson model in a strip" (December 2026). I found no open copy.

## 9. Findings

There are no mathematical findings. Severity: *minor* means that it should be corrected before publication; *cosmetic* means optional. The corrected texts are quoted here in short form.

**F1. The inequality for one cell has a predecessor that is not named. Minor (credit).** Places: l.121 (abstract), l.191 (list of sources), l.199 (new point (2)), l.772 (Source of Section 6), l.951 ("This section is new.").
[OAI26, Proposition 6.1, (6.5)] states \(\mathbb E|\mu||t|^2\le e^{-cL}\,\mathbb E|t|^2\) "uniformly in the fixed exterior data and allowed corner boxes", and its Section 6.1 says that "no bound on \(\Vert T\Vert\) or \(\Vert k\Vert\) is assumed". This is an inequality of the type of Theorem 19, for uniform laws, a smooth cut-off function and an average over a common shift of the potentials near the boundary. P308a names it (l.197 of its .tex). New in the present paper are the sets of positive measure, the closing law with a bounded Cauchy transform, the average over \(s\), and the closed corners.
*Corrected text.*
- Abstract: "The main new part is an inequality for one cell with a narrow resonance at its centre, for potentials in an arbitrary set of positive measure and for an arbitrary environment of the cell; for uniform laws such an inequality is contained in that work."
- l.191, added: "the inequality for one cell itself, that is, the smallness of the closing error relative to the share of the port for every exterior, in the case of uniform laws and a smooth cut-off function [OAI26, Proposition 6.1];"
- l.199: "*Propagation* through the cell for independent potentials in sets of positive measure (Proposition 16). As in [OAI26, Section 6.1], the exterior is arbitrary and no norm bound is assumed."
- l.772: "The form with a parameter \(\mathfrak a\) and for potentials in a set of positive measure is new. As in [OAI26, Section 6.1], the matrix \(\Theta\) is arbitrary."
- l.951: "*Source.* For uniform laws and a smooth cut-off function, an inequality of the type of Theorem 19, which also holds for every exterior, is [OAI26, Proposition 6.1, (6.5)]. There one averages over a common shift of the potentials near the boundary of the cell. The closing law for a general density, the average over the parameter \(s\) and the proofs in this section are new."

**F2. The widths \(e^{-2\nu\operatorname{dep}(x)}\) are not in the source. Minor (not exact).** l.647, also l.191. In [OAI26, (4.20)] only two half-widths occur: \(L^{-D_3}\) for \(L-|x|_\infty\le D_2\log L+5\), and \(\epsilon L^{-D_3}\) deeper in the cell.
*Corrected text:* "The calibrated reference potential, and the independent variation of the potentials in small intervals whose lengths are exponentially small in the interior of the cell, are from [OAI26, Sections 4.2 and 4.3]; there only two different lengths occur [OAI26, (4.20)]. The widths \(r_x\) in (5.1) and the variable \(s\) in Section 5.2 are new."

**F3. The sentence on the independent proof is out of date. Minor.** l.1658: "An independent proof from the bare statement is still being written." It is public.
*Corrected text:* "Another AI agent, which was given only the statement and the open literature, wrote an independent proof. Its power of \(W\) is absolute, but larger than 150, and its constant may depend on the energy. It is in the file `source/hunt-2026-12-29/targets/p308/SECOND-PROOF.md` of the repository named in [P308a], and it is not used here."

**F4. The place of the test programs is not given. Cosmetic.** l.1655. *Added:* the folders `every-density`, `every-density-audit-a`, `every-density-audit-b` and `every-density-appendix` of `source/hunt-2026-12-29/targets/p308/checks`.

**F5. "Theorem 2 concerns the complement of the spectrum" is not exact. Minor (wording).** l.154. For odd \(W\) there are energies outside the spectrum with a distance smaller than 4. Example: for \(W=3\) the spectrum of \(A\) is \([-3,4]\). If \(\operatorname{supp}\rho\) is bounded below, then \(E=\min\operatorname{supp}\rho-3.9\) is almost surely outside the spectrum of \(H\), and Theorem 2 does not treat it. For even \(W\) the sentence is right.
*Corrected text:* "So the energies in Theorem 2 are almost surely outside the spectrum, except possibly those whose distance to \(\operatorname{supp}\rho\) is exactly 4."

**F6. The dependence of \(L_0\) in Section 1.7. Cosmetic.** l.230. The function \(\omega\) already belongs to item 1, and \(c_\Phi\), \(c_4\) and \(|\mathsf U|\) are not mentioned.
*Corrected text:* "The numbers \(\mathfrak a_0,C_{\rm p},\mathfrak a_1\) depend only on 2 and on \(K\), and \(L_0\) depends in addition on \(c_\Phi\), on the function \(\omega\) and, through Proposition 23, on the numbers \(c_4\) and \(|\mathsf U|\) that occur there."

**F7. The proof of Lemma 30. Minor (credit).** l.1499. The elementary proof is, up to small changes, the proof of [P308a, Lemma 6]. *Corrected text:* "the elementary proof given here is the one of [P308a, Lemma 6]."

**F8. The law of inertia. Cosmetic (credit).** l.1149; see also l.1658. The proof of [OAI26, Lemma 4.2] says: "Congruence by the invertible real diagonal matrix Ψ(u) preserves the numbers of negative, zero, and positive eigenvalues." *Corrected text:* "… by the monotonicity of a Dirichlet form in the parameter \(\varkappa\) and by the law of inertia, are from [OAI26, …]".

**F9. "Besides these two properties, only \(\sigma\le1\) and \(\varpi\le\frac12\) are used." Cosmetic.** l.1305. The size \(L\) of the cell is used too, for example in \(\bar L=2L+9\). *Corrected text:* "only the size \(L\) of the cell and the bounds \(\sigma\le1\) and \(\varpi\le\frac12\) are used".

**F10. Section 11 has no source sentence. Cosmetic.** After l.1614. *Added:* "*Source.* The expansion of the Green function in lattice paths is standard. The proof is given."

## 10. Attempts to break the statements, and numerical tests

These tests are evidence only. The programs are in `checks/paper-every-density-audit`.

- **Section 2.** Unitarity, the exact identity in the proof of Lemma 5 and formula (2.12) hold up to \(10^{-14}\), also for isolated ports, several ports at one site and \(X\) near \(i\).
- **Section 3.** (G1)–(G5) hold by brute force for \(L=100,\dots,103\) and all 16 shapes. In real cells with random exteriors, also with extremely large \(\Theta\), the identities hold up to \(10^{-13}\), and \(\Vert\mathsf K\Vert\le1\).
- **Section 4.** I counted the directions that are blocked before and after a cut. In all tests the sum was at most \(K+1\) for \(K=5,8,12,20\). "Closed twice" would need 29 for \(K=20\).
- **Proposition 16 needs open corners.** For a closed corner of strength \(R\) (\(L=12\), \(K=4\)) the median of \(|\mathsf t|/|\mathsf r|\) is \(4\cdot10^{-5}\), \(4\cdot10^{-7}\), \(4\cdot10^{-8}\) for \(R=10^2,10^4,10^5\). After the cut it is about \(3\cdot10^{-2}\), independent of \(R\). In random extreme exteriors the medians are between \(9\cdot10^{-4}\) and \(0.11\).
- **Section 7.** For sets with gaps on all scales the mean of \(|\mu_s|\) over \(s\) decreases slowly if \(\mathsf c_0\) is a point of density, and it does not decrease if the gaps have a constant relative size at all scales around \(\mathsf c_0\). So the choice of \(\mathsf c_0\) in \(F_*\) is essential, and no rate can be expected.
- **Section 8.** (8.1), (8.3), (8.4) hold for random profiles with \(q=3,5,7\). The two-valued profile (8.9) is exact for \(q=3,\dots,11\).
- **Sections 9, 10.** The counts at the seam: at most 7 of the allowed 8 rows of boxes, and an index distance of 9 gives at least \(8l\), while 8 does not. In Lemma 30 the largest ratio to the bound was 0.22. (10.2), (10.4), (10.6), (10.7) hold up to \(10^{-13}\).
- **Theorem 2 at the distance exactly 4.** Uniform law on \([-1,1]\), \(E=5\): the bound is \(0.21\), the computed exponent is \(0.93\) for \(W=3,\dots,12\).
- **Theorem 1 for a set of fat Cantor type** (relative measure 0.39 in \([-3,3]\)), \(E=0\) and \(1.3\): \(W\gamma_W\) increases for \(3\le W\le16\). There is no contradiction.
- **Smaller lemmas.** Lemma 7: 4000 random cases, no violation. Lemma 8: both bounds are attained. (A.7) and the formula in A.4 hold up to \(2\cdot10^{-13}\). In (11.1) the computed mean is far below the bound. For the strip with a net of ports the energy of a linear function is between \(0.87\,W/N\) and \(1.51\,W/N\), as in Lemma 27.
- **Lemma 24 needs \(l\ge l_0\).** I took the sparsest net that (9.1) allows, a perfect code of density \(\frac1{13}\) in \(B_{2l}\). For \(l=4,6,8,10\) there are solutions that vanish on the net and not on \(B_l\) (norm on \(B_l\): \(0.4\) down to \(1.5\cdot10^{-4}\)). For \(l=12,14,16\) there are none. This agrees with the lemma, and it shows that the condition on \(l\) cannot be dropped.
- **Section 7 of this report.** The exact identities of 7.2 hold up to \(4\cdot10^{-16}\) (300 random systems), and Russo's formula agrees.

## 11. Is the paper readable?

Yes. An expert can follow it without other texts, and Sections 1.5 and 1.7 help very much. Nothing is wrong or unclear in a way that stops the reader. Suggestions, all optional and not in the diff:

- A picture of the cut corner with \(x_i\), \(a_i\) and the new front (Section 3.1) would save time.
- A short list of notation would help. The letter a stands for the port, for the sites \(a_i\), for the real part \(a(s)\), for the block in (10.6) and for the value \(\mathsf a\); and \(r\), \(r_x\), \(|\mathsf r|\) are three different things.
- l.209: the cells are boxes with cut corners, not boxes "of a fixed side \(2L+1\)".
- Superfluous but correct: the last remark of A.3 and the long remark on regular subsets in Section 12.

## 12. Comparison with the older audits

I opened them only after my own verdicts were fixed. Section numbers in the paper are the old ones plus one. Audit A (old Sections 0–5 and 7) says VALID WITH MINOR FIXES, audit B (old Sections 1, 6, 8–10) says VALID, and the audit of the appendix says VALID WITH MINOR FIXES. They agree with mine, and all their corrections are carried over. Both audits of the main text say that they did not check the claims of novelty. My findings F1, F2, F7 and F8 are in this part.

The mathematical changes against the older text are correct: \(\sigma\)-compact sets in Lemma 12, Sylvester's law in (P3), the explicit weight in (7.5), \(W\ge9l\) in Corollary 25, the additional term in (10.3), and the proof of continuity in A.1.

## 13. Limits of this audit

- The proofs of the quoted theorems were not checked. I read [GM89] and [G95] only as they are quoted in [MS22].
- The proofs in the OpenAI manuscript and in P308a were not checked. The paper does not use their theorems.
- I read only the beginning of `SECOND-PROOF.md` (header, statement, plan, Sections 1 and 2, the start of Section 3). It is not audited here.
- The numerical tests are for small cells and small widths, far from \(L\ge L_0\) and \(W\ge W_1\).
- This is a machine reading. No human and no proof assistant has checked it.
