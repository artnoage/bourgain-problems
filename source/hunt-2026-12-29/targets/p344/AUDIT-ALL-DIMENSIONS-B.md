*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-ALL-DIMENSIONS.md` (Part I, Sections 7 to 11). The findings are corrected in the published version. sha256 of the original report: a880a374e3e3b8ce223c2d0e9db0b5989a1e97f0fc4344c51c959188583c45f3.*

# Audit of `NOTE-ALL-DIMENSIONS.md`: Part I, Sections 7 to 11

30 December 2026.

Audited file: `NOTE-ALL-DIMENSIONS.md` in its first version, 107413 bytes, sha256 `35933828cd0fc23ca0cd1dea225952c9ccf1950aee0fc646eaef3da03c51adca`. Line numbers refer to this file. [P] is the paper `papers/p344-lossless-subcritical-decoupling-paraboloid.tex`, "the note" is `NOTE-DIMENSION-3.md`. The statements of Sections 2 to 6 and of [P] were taken as given; I checked that they are used exactly as stated.

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.** Sections 7 to 10 are correct as written. I found no gap, and no proof and no exponent has to change. All fixes are in the text of Section 11: four on credits, one missing reference, two sentences in 11.2.

| Statement | Verdict |
|---|---|
| Proposition 7.1 | VALID |
| Section 8: (8.1) to (8.4), number of blocks | VALID |
| 9.1: the exponents and (9.0) | VALID |
| 9.2: stopping time, (9.1), (9.2) | VALID |
| 9.3: exceptional set, disjoint balls, (9.3) | VALID |
| 9.4: the drops, (9.5) | VALID |
| 9.5: (D0) and (D1) | VALID |
| 9.6: (N1) and (N2) | VALID |
| Theorem 9.1 with 9.7 | VALID |
| Theorem 2.7 with Section 10 | VALID |
| 11.1, scope | VALID WITH MINOR FIXES (F4) |
| 11.2, no hidden logarithm | VALID WITH MINOR FIXES (F5, F6); the claim itself is right |
| 11.3, credits | VALID WITH MINOR FIXES (F1, F2, F3, F7) |

Theorem 1 and Corollary 2 then follow through Section 2.4, provided that Sections 1 to 6 and [P] are right. Those are not my part.

## 2. Findings

None of them touches a proof.

**F1. 11.3, "New", item (ii), line 759: special systems are not new for \(n=3\).** Condition (W5) is condition (S2) of Definition 2.3 in the note (for the ranks 1 and 2 see Appendix B.1 there): one \(T\) and one \(D_0\) for all waves, \(g=g_*+\mathcal L\xi/D_0\), \(w=(|\xi|^2-\eta)/D_0^2\). The name is also the same, and the note lists the special structure of these systems among its own new points ("New here", (ii)). *Seriousness:* minor, but it is a claim of novelty that the project's own note contradicts. *Corrected text:*

> (ii) Special systems for all \(n\) and all ranks. For \(n=3\) the observation that the systems produced by the recursion come from one paraboloid is Definition 2.3, (S2), of `NOTE-DIMENSION-3.md`. New are the coordinates \(U_ia\) of Section 3, in which the geometry is uniform although the \(\beta_i\) are arbitrary (no condition like (S1) there is needed), and the notion of an admissible slab.

**F2. 11.3, "New", item (iii), lines 759–760: Proposition 7.1 is presented without its predecessors.** (a) A power gain for light waves is Lemma 4.1 of the note (\(n=3\), one direction, factor \(\beta'^{(q-1)/2}\), with a tree and a sum over all scales). (b) The key step (7.7), a weighted Cauchy-Schwarz inequality at each frequency in which the overlap is the mass of a slab, is due to K. Yang, arXiv:2612.31158v1 (18 December 2026): Lemma 6.15, first inequality, with Lemma 6.18; for the square torus Lemma 5.8 with Step 2 of the proof of Lemma 5.9. In [P] it is Lemma 11(a) with (7.4). (c) The gain has a predecessor as well: for a layer of the tree in which slabs have mass at most about \(w\), Yang (Section 6.6, the estimate of the thin layers after Lemma 6.18) and [P] (Lemma 13 and class (A) in Section 7.3) gain the power \(w^{q-1}\). *Seriousness:* minor, but it should be corrected before publication. *Corrected text:*

> (iii) Proposition 7.1. The weighted almost orthogonality in which the overlap is the mass of a slab is due to Yang (arXiv:2612.31158v1, Lemmas 6.15 and 6.18; in [P] Lemma 11(a) and (7.4)). It gives there a gain \(w^{q-1}\) for each layer of a tree in which slabs have mass at most about \(w\) ([P], Lemma 13). A power gain for a whole wave that is light in the slabs of one direction is, for \(n=3\), Lemma 4.1 of `NOTE-DIMENSION-3.md`. New is that all admissible directions and all frequencies \(|\zeta|\le R/100\) are treated at once, without a tree and without a sum over scales, by interpolation with \(L^{1+}\) and one maximal function, with the exponent \(q-1-\varepsilon'\) and for all \(n\).

**F3. 11.3, "Due to others", lines 754–757: missing credits.** *Seriousness:* minor. The first two are already in Sections 1.3 and 1.4 of [P]. *Text to be added:*

> For \(n=2\) the restricted inequality with a mass of sup-norm type and an \(L^2\) energy is Theorem 1.2 of Guth, Maldague and Wang and, as a weak type inequality, Theorem 1.2 of Du. That a constant suffices for all \(p<\frac{2(n+1)}{n-1}\) is stated as a conjecture in the Introduction of Guth, Maldague and Wang and as Conjecture 1.1 of I. Oliveira and J. Ramos, arXiv:2612.38022v1. The high-low method of Guth, Maldague and Wang builds, as they say, on C. Demeter, L. Guth and H. Wang, arXiv:1908.09166, and L. Guth, H. Wang and R. Zhang, arXiv:1909.10693. For the paraboloid in \(\mathbb R^n\) the number of caps that share a frequency is not bounded; it is counted, for the full set of caps, in L. Guth, D. Maldague and C. Oh, arXiv:2307.06445v2 (27 March 2024), Lemma 3.6.

The list "Sources" (lines 763–769) should be extended accordingly. The credit for \(n=2\) is already in the corrections at the head of the note (item 4). The same item compares Lemma 6.1 with T. Tao, arXiv:1907.11342v2 (1 January 2020), Theorem 1.12 (multilinear restriction without loss by heat flow, above the endpoint; see also Theorem 1.7 there); this belongs here too. Optional: M. Lewko, Hexagon 2612.09974v2 (28 December 2026), Theorem 1, has the global estimate without loss at the endpoint exponent itself, for \(n\) functions in \(\mathbb R^n\) and the paraboloid; Z. Li and P.-L. Yung, arXiv:2609.33949v1, trace the high-low method back to Vinh (2011).

**F4. 11.1 (ii), line 738: "at \(p=p_c\) a constant is not possible" has neither proof nor reference.** The sentence is true. *Seriousness:* minor. *Corrected text:*

> at \(p=p_c\) a constant is not possible, already for exponential sums (L. Wei, arXiv:2612.43362v1, Theorem 1.2, (1.8); see also the Introduction of Oliveira and Ramos, arXiv:2612.38022v1).

*Short proof.* Let \(d=n-1\) and \(S(x,t)=\sum_{k\in\{1,\dots,N\}^d}e(k\cdot x+|k|^2t)\). For odd \(m\le N^{1/2}\), \((a,m)=1\), \(|t-\frac am|\le cN^{-2}\), \(|x_j-\frac{b_j}m|\le cN^{-1}\), Gauss sums and partial summation give \(|S|\ge(cN/\sqrt m)^d\). These sets are disjoint, and for fixed \(m\) their total measure is about \(\varphi(m)m^dN^{-d-2}\). As \(dp_c=2(d+2)\),
\[
\int_{[0,1]^n}|S|^{p_c}\ge cN^{d+2}\sum_{m\le\sqrt N,\ m\text{ odd}}\frac{\varphi(m)}{m^2}\ge cN^{dp_c/2}\log N .
\]
Rescaling (\(\rho=1/N\)) and a cutoff at a large scale show that the constant in (1.1) at \(p_c\) is at least \(c(\log\frac1\rho)^{1/p_c}\).

**F5. 11.2, first bullet, line 746: "The proof never sums over scales" is too strong.** It is right for the proof of Theorem 2.7. The recursion taken from [P] does sum over all depths ([P], Lemma 11(b)); these sums converge because mass and energy are additive. *Seriousness:* minor. *Corrected text:*

> The proof of Theorem 2.7 never sums over scales: each point \(x\) has one scale \(t(x)\), … (In the recursion over the rank, quoted from [P], sums over all dyadic scales occur. They converge because mass and energy are additive, [P], Lemma 11(b).)

It would help the reader to add: "The exceptional sets of the blocks in Section 9.3 are summed by their energies, \(\sum_IE(F_i^{Ch,I})\le YE(F_i)\), not by the number of blocks."

**F6. 11.2, second bullet, lines 748–749: the reason given is not sufficient.** The bound of the multipliers is indeed independent of the \(\sigma_j\), but not "because (4.2) is invariant under the dilations of the single coordinates": \(\Phi\) is a quotient of two quadratic forms, and a dilation removes the \(\sigma_j\) from one of them and puts them into the other. The proof in Step 3 has the right reason. *Seriousness:* minor. *Corrected text:*

> … does not depend on the \(\sigma_j\), because the operators \(y_j\partial_{y_j}\) map the bounded quotients \(\sigma_l^2y_l^2/|y'|^2\) and \(y_l^2/|y'|^2\) into polynomials in such quotients and \(\Phi\), without factors \(\sigma_j\).

**F7. 11.3, "New", item (iv), line 760: the forerunners of (6.4) are not mentioned.**

(a) For one slab, (6.4) has the geometry of the localised multilinear restriction theorem: one function has its frequencies near a surface of smaller dimension, and the estimate gains the corresponding power of the width. This is I. Bejenaru, arXiv:1601.03336v1 (13 January 2016), Theorem 1.3 (one function, near a plane), and arXiv:1912.06664v1 (13 December 2019), Theorem 1.3 (several functions, near submanifolds). A second proof and a generalisation are in D. Beltran, J. Duncan and J. Hickman, arXiv:2404.04754v1 (6 April 2024), Theorems 1.4 and 1.6. For balls of radius 1/width the power of the width is the same as in (6.4). These theorems are at the endpoint exponent and have a loss \(R^\varepsilon\). Kakeya inequalities for plates are in J. Bourgain, C. Demeter and L. Guth, arXiv:1512.01565v3, Proposition 6.2 and Theorem 6.5; fewer functions than dimensions, and functions that are constant in several directions, are in Sections 4 and 5 of Bennett, Carbery and Tao.

(b) F. Temur, *The endpoint k-linear restriction estimate for curved surfaces in \(\mathbb R^n\)*, arXiv:2612.45401v1 (27 December 2026), Lemma 8.1, is a heat-flow inequality for densities \(\rho_i>0\) with currents \(|J_{ij}|\le\varepsilon\rho_i\), \(|\partial_j\rho_i-\operatorname{div}J_{ij}|\le Cr^{-1}\rho_i\), \(j\in I_i\) (disjoint index sets). This is the structure of (6.1). The conclusion is integrated and for one exponent between \(\frac1k\) and \(\frac1{k-1}\); Lemma 6.1 is pointwise and for all \(\mathsf a<\frac1{k-1}\). Lemma 8.2 there applies it to exponential sums, with a vector on which multiplication by a label is a shift, the same device as the words in Section 5; Proposition 9.1 treats several direction constraints on one family.

*Seriousness:* minor; Temur's preprint is three days older and apparently independent. *Corrected text:*

> (iv) The \((n-1)\)-linear local inequality (6.4), without loss, for one wave cut into slabs of different directions. For one slab its geometry is that of the localised multilinear restriction theorem of I. Bejenaru (arXiv:1601.03336v1 and arXiv:1912.06664v1, Theorem 1.3 in both; see also D. Beltran, J. Duncan and J. Hickman, arXiv:2404.04754v1) and of the Kakeya inequalities for plates in J. Bourgain, C. Demeter and L. Guth, arXiv:1512.01565v3, Section 6. A recent, apparently independent heat-flow inequality of this type, for products of \(k\) densities each of which is almost constant in its own set of directions, with exponents between \(\frac1k\) and \(\frac1{k-1}\), is Lemma 8.1 of F. Temur, arXiv:2612.45401v1 (27 December 2026).

**Editorial suggestions** (the statements are correct as they stand)

* E1, lines 408–418. The constant \(C_4\) is announced in Proposition 7.1 but does not occur in the claim, and the smallness conditions stand outside the statement. Better: "There are \(\varepsilon_0(n)>0\) and constants \(C,\alpha_0\), depending on \(n,p,\varepsilon'\) only, with the following property. Let \(\kappa\le\frac1{64\sqrt n}\), \(\lambda\le\frac14\), \(\varepsilon\le\varepsilon_0(n)\). Let \(F\) be a wave of index \(i\) … with the same \(s,B,\beta_i,T,D_0\) as \(F_i\) …"
* E2, line 593. Each radius belongs to infinitely many balls. Better: "For each of the finitely many radii, from the largest to the smallest, choose a maximal family of balls \(B(x,\sqrt{t(x)})\), \(x\in\mathcal U_1\), of this radius which are disjoint from each other and from the balls already chosen."
* E3, line 510. "is much larger than" should be "can be much larger than". For the full grid both sets of cells have about \(R^{-(d-1)}\) elements.
* E4, lines 8 and 37. "was known" should say "was known with a constant ([P], same project, unrefereed)".
* E5. The repository now contains a paper for \(n=3\) (`papers/p344-lossless-decoupling-paraboloid-three-dimensions.tex`, commit 28a98832, 30 December 2026). It can be cited in place of the note. Its Section 1.6 has fuller credits for \(n=3\) (among them Tao, Theorem 1.12, and Lewko, Theorem 1) and can serve as a model for 11.3.
* E6, line 737 (11.1 (i)). "\(q<q_m\) is needed for the \((n-1)\)-linear inequality (D1)" is loosely phrased, since (D1) itself does not need \(q<q_m\). Better: "… and in Section 9.7, where \(q<q_m\) is needed so that the density \(\alpha^{-q_mh}\) given by (D1) is worth more than the cost \(\alpha^{qh}\) of the balls."
* E7, line 748 (11.2). "this happens if some \(\beta_i\) are small" names only one cause, and not exactly. The sine of the angle between \(\nu\) and \(H_i\) is about \(\beta_i/|(\beta_1,\dots,\beta_n)|\), and \(u_j\ge\|B\|^{-1/2}\). Better: "(for instance if one \(\beta_i\) is much smaller than another, or if \(B\) is small)".
* E8, line 741 (optional). The Hausdorff-Young inequality is named but not used in Part I (only Plancherel's theorem is); Schur's test, Lemma 4.1(b), is used and not named.

## 3. Section 7 (your item a)

### 3.1 Line by line

* **Step 1, cells.** If \(|k_j-k_j'|\ge2\), then \(|\Delta a\cdot\mathsf a_j|\ge\ell_j-2\lambda s\ge\frac12\ell_j\), so \(|U\Delta a|\ge\frac12R\). By (3.6) and \(|\Delta w|\le2\varepsilon s^2\) we get \(|\Delta z|\ge\frac15R\) if \(\varepsilon\le1/(8\sqrt nC_4)\), outside the spectrum of \(J_{(R)}\). (7.2) is \(|\langle F_Q,F_{Q'}\rangle|\le\frac12(|F_Q|^2+|F_{Q'}|^2)\) and \(J\ge0\). (7.4) is (2.4) for the partial sum \(F_Q\) and Young's inequality.
* **Step 2, off-diagonal frequencies.** \(|a_\zeta|\ge2s-2\lambda s\ge s\) and \(|Ua_\zeta|\le\frac R{40}\) if \(\varepsilon\le1/(160\sqrt nC_4)\). With the largest coordinate \(l\): \(R/u_l\ge40d^{-1/2}s\), which gives the second inequality of (7.5) and (7.6). For the first one, \(n_Q\cdot\zeta=(w-w')-(a+a'-2c_Q)\cdot a_\zeta\), and the coordinates of \(a-c_Q\), \(a'-c_Q\) are at most \(\ell_j\). The constant is correct, and it does not depend on \(C_4\).
* **Step 3, multipliers.** \((y_0,y')\) are linear coordinates because \(\ker\mathcal L^T=\mathbb R\nu\) and \(n_Q\cdot\nu=1\). One has \(y_j\partial_j(y_l^2/|y'|^2)=2\delta_{jl}y_l^2/|y'|^2-2y_j^2y_l^2/|y'|^4\) and the same formula with \(\sigma_l^2\). On the support of \(\chi_1(\Phi)\) all these quotients are at most 4. So (4.2) holds uniformly in \(\sigma_j\), hence in \(u_j,s,R\). Near \(y'=0\) the first factor vanishes.
* **Step 4, overlap.** \(D'\) and \(b\) depend on \(\zeta\) only, \(s|U^TD'|\le2C_5R\), and \(|D'\cdot U(c_\theta-c_Q)|\le dR+2dC_5R\). So all cells with \(\sigma_Q(\zeta)\ne0\) lie in one admissible slab of scale \(r_+\), and the overlap is at most its mass. The cells are disjoint, so no factor appears.
* **Step 5, interpolation.** \(\vartheta q/2\to q-1\) for \(r\to1\), and \(r\) is fixed by \(q,\varepsilon'\). The factor \(\sum m_Q\le2\) is the only place where the number of cells could enter, and it does not. For \(1<\beta\le2\) only the constant changes.
* **Step 6, balls of different sizes.** (H1) and (H2) lead from \(t_l\) to \(t'=2C_4^2t_l\ge2R^{-2}\); then \(p_{t'}\le Cp_{t'-R^{-2}}*J_{(R)}\), and the maximal function \(\mathcal M\) takes the supremum over all times. The constant is absorbed because \(2-k\ge1\). The exponent is \(-(2-k)q=-p+qk\). Correct.

*Order of the constants:* \(C_5\), \(C_6\), \(C_4=\max(C_6,2C_5)\), \(\varepsilon_0(n)\); then \(r(q,\varepsilon')\), \(C\), \(\alpha_0\). There is no circle.

### 3.2 Second derivation of the \(L^2\) bound

This argument works in the original coordinates \((\xi,\eta)\). It uses only (W1), (W5), (3.1) and (3.6), and none of the vectors \(n_Q\), the map \(\mathcal A\), the inequalities (7.5) to (7.8), or a multiplier.

Let \(\theta\ne\theta'\), \(c_\theta,c_{\theta'}\in Q\), \(z\in Z_\theta^\omega\), \(z'\in Z_{\theta'}^\omega\), \(\zeta=z-z'\), \(|\zeta|\le R/100\). Put \((\Delta\xi,\Delta\eta)=T\zeta\). This depends on \(\zeta\) only. By (W5) both frequencies satisfy \(\eta=|\xi|^2-D_0^2w\), so
\[
\Delta\eta=(\xi+\xi')\cdot\Delta\xi-D_0^2(w-w'),\qquad|w-w'|\le2\varepsilon s^2 .
\]
By (3.1), \(|(\xi/D_0-c_Q)_j|\le\frac12\ell_j+\lambda s\le\ell_j\), and the same for \(\xi'\). Put \(a_\zeta=\Delta\xi/D_0\), \(e=a_\zeta/|a_\zeta|\), \(\beta_\zeta=\Delta\eta/(2D_0^2|a_\zeta|)\). Since \(|a_\zeta|\ge s\), every \(\theta\) with \(c_\theta\in Q\) satisfies
\[
|e\cdot c_\theta-\beta_\zeta|\le\tfrac32\sum_j\ell_j|e_j|+\varepsilon s .\tag{A}
\]
So these \(\theta\) lie in a strip of \(\mathbb R^d\) whose normal and centre depend on \(\zeta\) only. It remains to compare its width with the slabs. Let \(\nu_e=(\sum_ju_j^{-2}e_j^2)^{1/2}\) and \(D=\nu_e^{-1}\sum_ju_j^{-1}e_j\mathsf b_j\). This is a unit vector in \(H_i\) with \(U^TD=e/\nu_e\). Hence \(\mathrm{Sl}(D,b,r)\) is the strip with normal \(e\) and half-width \(r\nu_e\), and it is admissible if and only if \(s\le r\nu_e\). By (3.6), \(|Ua_\zeta|\le\frac R{40}\), so
\[
|a_\zeta|^2=\sum_j\big(u_j(a_\zeta)_j\big)\frac{(a_\zeta)_j}{u_j}\le|Ua_\zeta|\,|a_\zeta|\,\nu_e,\qquad\text{hence}\quad s\le|a_\zeta|\le\tfrac1{40}R\nu_e .
\]
With \(\ell_j\le R/u_j+s\) the right side of (A) is at most \(\frac32\cdot\frac{41}{40}\sqrt d\,R\nu_e+\frac1{40}R\nu_e\le2\sqrt d\,R\nu_e\). So all cells with \(\hat h_Q(\zeta)\ne0\) lie in the one slab \(\mathrm{Sl}(D,\beta_\zeta/\nu_e,2\sqrt dR)\). It is admissible, and for \(C_4\ge2\sqrt d\) it is contained in an admissible slab of scale \(r_+\). Therefore \(\sum_{Q:\hat h_Q(\zeta)\ne0}m_Q\le\beta\), and
\[
\Big\|\sum_Qh_Q\Big\|_2^2\le\int\Big(\sum_{Q:\hat h_Q(\zeta)\ne0}m_Q\Big)\Big(\sum_Q\frac{|\hat h_Q(\zeta)|^2}{m_Q}\Big)d\zeta\le\beta\sum_Qm_Q^{-1}\|h_Q\|_2^2 .
\]
For the operator with the \(P_Q\) one has \(n_Q\cdot\zeta=2|a_\zeta|(e\cdot c_Q-\beta_\zeta)\) and \(|\mathcal A\zeta|=|a_\zeta|\nu_e\). So \(\sigma_Q(\zeta)\ne0\) means \(|e\cdot c_Q-\beta_\zeta|\le C_5R\nu_e\) and \(s\le2C_5R\nu_e\): the same strip with a larger constant. This is (7.7) again.

### 3.3 Second derivation of (7.9), with the exact exponent

Let \(r=1+\varepsilon'\), \(H_Q=h_Q/m_Q\), and split \(H_Q\) at the height \(\lambda/\beta\). Use the \(L^2\) bound for the small part and the \(L^r\) bound for the large part in Chebyshev's inequality for \(\{|\sum m_QP_QH_Q|>2\lambda\}\), multiply by \(\lambda^{q-1}\) and integrate over \(\lambda\). The two terms are
\[
\frac{\beta\cdot\beta^{q-2}}{2-q}\sum_Qm_Q\|H_Q\|_q^q\qquad\text{and}\qquad\frac{C_r\,\beta^{q-r}}{q-r}\sum_Qm_Q\|H_Q\|_q^q .
\]
So the exponent is exactly \(q-r=q-1-\varepsilon'\). The multipliers are needed here because the truncation destroys the frequency support.

## 4. Section 8 (your item b)

* (8.1), (8.2): after the step at scale \(r\) the remaining caps are exactly \(\{r_j(\theta)>r\}\), and each admissible slab of scale \(r\) has mass less than \(\beta_j\) of them. The removed sets are disjoint and have mass at least \(\beta_j\), so there are at most \(\beta_j^{-1}\) slabs over all scales together.
* A cap that lies in many heavy slabs, or in heavy slabs of very different directions, is assigned to the first slab that removes it. So nothing is counted twice in (8.4). The different directions are dealt with in (D1) by \(C(\mu,n)\) pieces of the sphere.
* Number of blocks: if a block cannot be prolonged, then for one of the \(nY\) pairs \((i,j)\) the mass of \(\{r_-<r_j\le2r_+\}\) is at least \(\alpha^{-\varepsilon_B}/Y\). The intervals \((r_-,2r_+]\) are disjoint. This gives at most \(1+nY^2\alpha^{\varepsilon_B}\) blocks, for any number of scales.
* (8.3): use (8.1) with \(j-1\) and \(r=r_+\); for \(j=1\) it is trivial and for \(j=\infty\) use \(j=Y\). (8.4): \(r_j\le r_-\). The groups form a partition and do not depend on \(r\in I\).

## 5. Section 9 (your item c)

**9.1, by hand for all \(n\ge3\).** (9.0): \(\frac{p+1}8<1\); \(Y\eta(q-1-\varepsilon')\ge\frac4{q-1}\cdot\frac{q-1}2=2\); \((n+2)c_0\le\frac{(n+2)c_3}{512(n-1)}\le c_3\); \(8c_0=(q-1)\varepsilon_B\le\varepsilon_B\). Further \(\frac{15}{16(n-1)}\le\mathsf a'\le\frac1{n-1}\), \(\mathsf a'k_\infty\ge15c_3\), \(\mathsf a'(5n-3)\le6\le8\), \(n\omega_0+\varepsilon'\le\frac{c_q}4\).

**9.2.** For \(\alpha\ge\alpha_0(n,p)\) one gets \(P_{t_0}|\hat F_i|^2(x)\ge\alpha^{2-(n+2)c_0}\), which contradicts Lemma 4.1(b) unless \(t_0<\frac1{16}s^{-2}\). The first element of \(\{4t_0,16t_0,\dots\}\) that is at least \(\frac1{16}s^{-2}\) is less than \(\frac14s^{-2}\), and (9.1) holds there. So \(t(x)\) exists and \(2s<r(x)\le1\). It takes finitely many values, and its level sets are measurable because \(P_t|\hat F_i|^2\) is continuous. (9.2) follows from (H1) with the factor \(4^{-n/2}\).

**9.3.** For fixed \(i,j\) each cap lies in \(Ch_{i,I}\) for at most one block, so the energies add up to at most \(YE(F_i)\). The exponent is \(-p+pc_0-(q-1)\varepsilon_B\le-p-c_1\). For the balls see E2; the inclusion \(\mathcal U_1\subset\bigcup2B_l\) holds since a ball that was not chosen meets a chosen one of at least the same radius. (9.3): \(w_0^2t_l<C_w^2s^4\cdot\frac14s^{-2}\le C_w^2\).

**9.4.** \(k_i\ge-3c_0\) holds because \(x_l\notin\mathcal N_0\), and \(k_{\max}>c_3\) because (9.1) holds at \(x_l\).

**9.5, which inequality is used where.** (D0) uses (6.3), that is Corollary 6.2. It is used in Cases 1 and 3a. (D1) uses (6.4), that is Corollary 6.3, only for \(j_i\ne\infty\), and only in Case 3b. The index \(j_0\) depends on the class of directions, and therefore \(\mathfrak s_i\) is a minimum over \(j_0\). (6.2) is only an intermediate inequality in the proof of Lemma 6.1. Case 2 uses only \(|A_l^{\mathbf j}|\le2^n|B_l|\). The powers of \(\alpha^{c_0}\) are right: \(2n\mathsf a'\) in (D0), and \(2(n-1)\mathsf a''\le2q_m\le4\) in (D1).

**9.6.** (N2) is Proposition 7.1 with \(\beta=2\alpha^{-y}\le2\) and the largest scale \(r_+\) of the block, once for each of the at most \(C\alpha^{\varepsilon_B}\) blocks. Its hypotheses hold by (8.3), (5.1) and (9.3).

**9.7.** The three cases cover all \(l\). If \(h_i<0\) or \(k_i<0\), then \(h=0\), and (9.6) and (9.8) remain true. The number of classes depends on \(n,p\) only. I recomputed all exponents:

* Case 1: \(qc_3+8c_0-15c_3\le-12c_3\).
* Case 2: \(\frac45+\varepsilon_B-2\le-1\).
* Case 3: at most \(-\frac34c_qc_3+5\eta+2\varepsilon_B=-\frac{17}{32}c_qc_3\le-c_1\).

The final exponent is negative for every \(q<q_m\), and the margin tends to 0 for \(q\to q_m\), as it must.

**Second derivation of 9.7, without the case distinction by \(\bar k/(2(n-1))\).** Both (D0) and (D1) hold, so for \(y<\bar h\) one may take a geometric mean with the weights \(1-\vartheta\) and \(\vartheta=\frac{q-1}{q_m-1}\). Without the small terms the exponents are

* (D0): \(-\frac{\bar k}{n-1}-\bar h\);
* (D1): \(-q_m\bar h+(q_m-1)y\);
* balls (9.8): \(-p+q\bar h-(q-1)y\).

Since \((1-\vartheta)+\vartheta q_m=q\) and \(\vartheta(q_m-1)=q-1\), all terms with \(\bar h\) and \(y\) cancel. As \(\frac{1-\vartheta}{n-1}=2(n-2)c_q\), what remains is
\[
-p-2(n-2)c_q\bar k+(n\omega_0+\varepsilon')(\bar k+\eta)+3\eta+\varepsilon_B+8c_0\le-p-\tfrac32c_qc_3 .
\]
For \(y\ge\bar h\), (D0) and (9.8) alone give \(-p-\frac{\bar k}{n-1}+(n\omega_0+\varepsilon')(\bar k+\eta)+2\eta+\varepsilon_B+8c_0\) (here \((q-1)\bar h-(q-1-\varepsilon')y\le\varepsilon'\bar h\)), and \(\frac1{n-1}>2c_q\), so the same bound holds. This confirms Theorem 9.1. It also shows where \(q<q_m\) is used: the gain \(2(n-2)c_q\bar k\) vanishes at \(q=q_m\).

## 6. Section 10 (your item d)

The three regions cover \(\mathbb R^n\). In the third one \(a_->a_+^{1-c_0}>\alpha^{1-c_0}\), so Theorem 9.1 applies at every level \(\alpha\ge A\ge\alpha_0\). The sum \(\sum_\alpha(2\alpha)^p\alpha^{-p-c_1}\) over \(\alpha\in\{A,2A,\dots\}\) is a geometric series, at most \(CA^{-c_1}\). The coefficient of \(K\) is \(C(A^{-c_1}+A^{-pc_0/n})\). It becomes at most \(\tau\) by the choice of \(A=A(n,p,\tau)\), and \(C_\tau=A^{p-2}+CA^{-c_1}\) depends on \(n,p,\tau\) only. \(K\) is finite and enters linearly, so \(\tau K\) can be absorbed in Section 2.4. This proves Theorem 2.7.

The number \(\alpha_0\) of Theorem 9.1 is the largest of finitely many lower bounds, namely those that absorb the constants of 9.2 to 9.5 in powers of \(\alpha^{c_0}\), and the \(\alpha_0(n,p,\varepsilon')\) of Proposition 7.1. It depends on \(n,p\) only.

## 7. Is there a hidden logarithm? (your item e)

No. I went through all places where a factor depending on the number of scales could enter:

* balls of all radii form one disjoint family, and (N1), (N2) use one maximal function for all of them;
* Proposition 7.1 treats all \(|\zeta|\le R/100\) together, without a dyadic decomposition;
* the multiplier bound is uniform in \(u_j,s,R\), and \(C_r\) is taken at one fixed \(r>1\);
* the number of blocks is absorbed by a power of \(\alpha\), and the exceptional sets are summed by energy;
* tuples \(\mathbf j\) and classes are bounded in number, and (4.1), the words and the levels are geometric series;
* \(K(\rho)\) occurs for one \(\rho\) only; there is no induction on scales in my part.

*Tests on models with very many scales (exact integers, supporting evidence only).* Section 8 on lacunary combs with one branching per scale, on Cantor sets and on clusters: for 102, 202, 402, 802, 1602 dyadic scales there are 13, 16, 16, 17, 15 blocks with \(\alpha^{\varepsilon_B}=4\) (bound 301) and 38, 48, 54, 56, 54 with \(\alpha^{\varepsilon_B}=16\) (bound 1201). The \(L^2\) step of Proposition 7.1 on products of lacunary and Cantor sets, up to 256 caps and 85 dyadic values of \(R\): up to 16 cells share one frequency, the overlap reaches the mass of one slab but never exceeds it, and the \(L^2\) bound holds with constant 1. Nothing grows with the number of scales.

## 8. Scope, credits, literature (your item f)

**11.1.** The settled statement, the table (critical exponents 4, 10/3, 3, 14/5; new ranges 4, 3, 8/3, 5/2; earlier 8/3, 5/2, 12/5), items (i), (iii), (iv) and "Dependence on other work" are supported. The commit 4044c33 quoted for [P] exists, its TeX file is identical to `P-paper.tex`, and an audit of [P] is in the repository. For (ii) see F4.

**11.3.** Supported at the sources: the credits to [P], Yang, Wang, Du (Section 3.1: squares selected at the first scale with a large average), Guth, Maldague and Wang (the sets \(\Omega_k\)), Bennett, Carbery and Tao, and the note. Lai and Xu (arXiv:2612.26385v1, 16 December 2026) are correctly said not to be used. Corrections: F1, F2, F3, F7. The later papers of Guth and Maldague on the high-low method (arXiv:2309.13759v1, moment curve in \(\mathbb R^n\), whose set-up is, as they say, analogous to the one of Guth, Maldague and Wang; arXiv:2206.01093v2, cone in \(\mathbb R^3\)) have losses \(R^\varepsilon\) and are not used here; a reference to them is optional.

**Search.** arXiv API (decoupling with paraboloid, lossless, "without loss", "epsilon-free"; Strichartz with lossless, subcritical, torus; discrete restriction; multilinear and localised multilinear restriction, multilinear Kakeya, heat flow, Loomis-Whitney, high-low, refined decoupling), the recent math.CA listings, two web searches, and titles and abstracts on Hexagon, up to 30 December 2026, about 15:00 UTC (newest entries seen: arXiv 29 December, Hexagon 30 December). I found no lossless \(\ell^2\) decoupling inequality for the paraboloid with \(n\ge4\) other than [P], Theorem B.

The range also seems to be new for \(n\ge4\) for exponential sums. Yang, arXiv:2612.31158v1, Theorem 1.7, has \(p\le2+\frac2d+\varepsilon_d\) for rational quadratic forms on \(\mathbb T^d\), \(d=n-1\); Wang, Hexagon 2612.09439v2 (27 December 2026), abstract, has \(2<p<2+\frac2d\) on every flat torus; Deng, Fan, Guo, Guo and Luo, arXiv:2609.18670v2, treat \(d=1\); Wei, arXiv:2612.43362v1 (27 December 2026), Remark 1.4, treats the whole subcritical range as open. Two papers of Wang of 30 December 2026 (Hexagon 2612.12197v1 and 2612.12326v1, abstracts) concern supercritical exponents. Log-power bounds for \(p\le\frac{2n}{n-1}\) follow from Temur, arXiv:2611.07085v1 (through [P]). Further recent abstracts that I checked (arXiv:2612.41542v1, 2612.39549v2, 2612.42554v1, 2612.46708v1, 2609.13105v1, 2612.20799v1, 2612.38910v1) contain no such result. So claim (i) of "New" stands as far as I can see.

*A consequence that could be mentioned (optional, not an error).* With \(n=d+1\), \(f_k=a_k\varphi(\cdot/T)e(\theta_k\cdot x+|\theta_k|^2t)\), \(\theta_k=\frac{k+(N,\dots,N)}{2N}\), \(T\to\infty\), and a Galilean change of variables, Theorem 1 bounds \(\sum_{k\in\mathbb Z^d}a_ke(k\cdot x+|k|^2t)\) from \(\ell^2\) to \(L^p(\mathbb T^{d+1})\) without loss for \(2\le p<2+\frac2{d-1}\). For \(d=3\), \(p=\frac{14}5<3\), this would answer Question 9.2(1) of Yang, arXiv:2612.31158v1; part (2), \(p=3\), is exactly the endpoint that Theorem 1 misses. By Yang's Theorem 1.3 (I read the statement, not the proof) the lossless global endpoint estimate on \(\mathbb R^m\times\mathbb T^d\), \(d\ge2\), \(p=2+\frac4{m+d}\), would follow for all \(m\ge d-1\); Yang's Theorem 1.9 has \(m\ge d\) and \((m,d)=(1,2)\). All this is conditional on Theorem 1, that is also on the parts that I did not audit.

## 9. Use of Sections 2 to 6, and the order of the constants

All quotations are exact and their hypotheses hold where they are used:

* (2.4) in (7.4), Lemma 4.1(c), 9.3 and Section 10, always for partial sums or enriched waves;
* (3.1), (3.2), (3.6) and the definition of admissible slabs in Section 7;
* (H1), (H2), (4.1) with \(H-n=10\), and Lemma 4.1 (which needs \(m(F)\le2\)) in Sections 7 and 9;
* the Marcinkiewicz theorem in the form of arXiv:1706.07201v1, Introduction;
* (5.1) for \(n+1\) and \(n+2\) letters;
* Corollary 6.2 with \(w_0^2t_l\le C_w^2\), and Corollary 6.3 with \((r_-^2+w_0^2)t_l\le1+C_w^2\) and \(A\subset B(x_l,2\sqrt{t_l})\).

*Order:* \(n,p\); the numbers of 9.1; \(\mu\); \(C_w(n)\); \(\kappa(\mu,n)\); \(\varepsilon(n),\lambda(n)\); then \(\alpha_0,C\) depending on \(n,p\); then \(A\) and \(C_\tau\) depending also on \(\tau\). Nothing depends on \(\rho,\Lambda,L,A_0,s,\beta_i,u_j,c_*,K\) or the number of caps. I found no unstated genericity or smallness assumption.

## 10. Attempts to break the statements

* *Full grid.* With \(N\) caps per direction, \(\alpha=N^{d/2}\) and \(\varrho=1/r_+\in[1,N]\), (7.1) with \(\varepsilon'\to0\) says \(N^{dq-d-2}\le C\varrho^{(d-1)q-d}\) (only \(\varrho\le N^{1/2}\) corresponds to \(k\le1\)). This is true for \(q\le1+\frac2d\), hence for all \(q<q_m\). For \(n=3\) and \(q\to2\) both sides tend to 1 for every \(\varrho\), so in this limit the exponent \(q-1\) of \(\beta\) is sharp.
* *Parallel lines* (\(N_1\) lines with \(N_2\) caps each): (7.1) holds with room.
* *Very anisotropic systems* (\(u_j\) up to about \(10^{13}\), \(\beta_i\) down to \(10^{-8}\)): no loss, see Section 11.
* *Smallest scale* \(r_+\approx2s\): if \(R<40s\) there are no off-diagonal frequencies, and (7.1) is trivial for large \(\alpha\).
* *Lacunary and Cantor sets*: see Section 7.

## 11. Programs

These support the hand computation; no step of the report rests on them.

* `check_exponents.py`: exact fractions, 398 pairs \((n,q)\) with \(n\in\{3,4,5,6,7,10,25,100\}\) and \(q\) within \(10^{-2},10^{-4},10^{-8}\) of \(1\), \(\frac n{n-1}\), \(\frac{n-1}{n-2}\) and in between. All inequalities of 9.1 and 9.7 hold. An independent linear program for the final exponent has its maximum at most \(-1.73\,c_qc_3\).
* `check_second_derivation.py`: exact fractions, 249 pairs, second derivation of 9.7, no failure.
* `check_geometry.py`, `check_geometry2.py`: 60 and 110 digits, random special systems for \(n=3,4,5\), 10 759 pairs of frequencies and about 129 000 pairs of a cell and a frequency. All claims of Steps 1, 2 and 4 of Section 7 hold.
* `check_marcinkiewicz.py`: the identities of Step 3 for \(d=2,3,4\) (exact), and a numerical supremum that does not grow for \(\sigma_j\) between \(10^{-11}\) and \(10^{11}\).
* `check_blocks.py`, `check_blocks_1d.py`, `check_overlap_lacunary.py`: the models of Section 7 of this report.

The programs and their outputs are in `checks-all-dimensions/audit-b`.

## 12. What I did not check

* Sections 1 to 6, [P] and Part II as such.
* The works of Vinh, of Demeter, Guth and Wang, and of Guth, Wang and Zhang themselves: I give these credits as Li and Yung and Guth, Maldague and Wang state them.
* The proofs in the papers of Yang (Theorem 1.3), Temur, Bejenaru, Lewko, and Beltran, Duncan and Hickman; I read the statements. Of Guth and Maldague, arXiv:2309.13759v1, I read the Introduction and the set-up section, of arXiv:2206.01093v2 the abstract only.
