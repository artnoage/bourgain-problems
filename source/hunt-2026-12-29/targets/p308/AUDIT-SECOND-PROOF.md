*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the texts, on `SECOND-PROOF.md` and `ADDENDUM-LOG-MOMENT.md` before the changes that this report recommends. Remarks 1 to 8 of Section 6 are carried out in the published versions. No human has checked it. sha256 of the original report: `9e7095c4566c8cd9b51abdcd8b44e3585f5b92797fdcf1e8132e4d5aace98062`.*

# Audit of `SECOND-PROOF.md` and `ADDENDUM-LOG-MOMENT.md`

30 December 2026. Written by an AI agent in the role of a referee. No human has checked this audit.

## 0. Result

**`SECOND-PROOF.md`, Theorem 1: VALID. `ADDENDUM-LOG-MOMENT.md`, Theorem 1': VALID.**

I found no gap, no circle in the choice of the constants, and no statement that is stronger than what is proved. Every lemma and proposition is VALID as stated. There are eleven minor remarks (Section 6); none of them affects a proof. The only one I recommend to act on is the first: part (b) of the addendum should cite a source that states the integrability condition. Such a source is quoted in Section 5.

*What is proved.* For every bounded density \(\rho\) with \(\int\log(1+|v|)\rho(v)\,dv<\infty\) and every real \(E\) there is \(c(\rho,E)>0\) with \(\gamma_W(E)\ge c\,W^{-C}\) for all \(W\ge3\), where \(C\) is absolute (with the constants written in the text \(C=C_6+1\ge3529\)). \(c(\rho,E)\) is not explicit, nothing is claimed about uniformity in \(E\) or \(\rho\), and for \(3\le W<W_0(\rho,E)\) the classical fact \(\gamma_W(E)>0\) is used.

*Objects.*

| file | bytes | sha256 |
|---|---|---|
| `SECOND-PROOF.md` | 108607 | `43d16096a92cb2408a4eb3b9ac2531f51196259ee79e70496dfd15230cdf43b0` |
| `ADDENDUM-LOG-MOMENT.md` | 4161 | `18746031d2b632fe6abd0b041df8829b1580a7e5a0993b0f7aa29bfb32cc8602` |

*Method.* Six complete readings, line by line. In all but the third I re-derived every displayed formula and every estimate by hand and kept track of the constants and of what they depend on. In the third I went through nine special points that had been named before the audit (Section 2). I opened no other file on this problem and no report of other agents, before or after forming this opinion. No argument uses my numerical tests (Section 7).

## 1. Verdicts

| Item | Verdict |
|---|---|
| 1.1–1.3, formulas (1.1), (1.2), null sets | VALID |
| Lemma 2.1, (2.1), (2.2) | VALID |
| Lemma 3.1; Lemma 3.2; (3.2); Lemma 3.3 | VALID; VALID; VALID; VALID |
| Lemma 4.1; Lemma 4.2; Lemma 4.3 | VALID; VALID; VALID |
| 5.2–5.4 with (5.1); Lemma 5.1; 5.6–5.7 with (5.2), (5.3) | VALID; VALID; VALID |
| Lemma 6.1; Lemma 6.2; facts (P), (L) | VALID; VALID; VALID |
| Proposition 7.1 with (7.1)–(7.5) | VALID |
| Lemma 8.1; Proposition 8.2 | VALID; VALID |
| Lemma 9.1 (i), (ii) with (U), (D) | VALID |
| Lemma 10.1; (10.1); (10.2); Lemma 10.2 | VALID; VALID; VALID; VALID |
| 10.4 (quotation and its hypotheses); 10.5 (case (H2)) | VALID; VALID |
| 11.1, 11.2 with (11.1); Proposition 11.1 with (11.2) | VALID; VALID |
| 11.3 (11.4); 11.4; 11.5; 11.6 | VALID; VALID; VALID; VALID |
| 11.7 with (11.5); 11.8 with (11.6); 11.9 with (11.7); 11.10 | VALID; VALID; VALID; VALID |
| Section 12 (order of the constants) | VALID |
| **Theorem 1** | **VALID** |
| Addendum (a); (b); (c) with Lemma 9.1 for larger \(D\) | VALID; VALID; VALID |
| **Theorem 1'** | **VALID** |
| **The part as a whole (both files)** | **VALID** |

Section 13 of the text (numerical tables) is declared there not to be part of the proof. It cannot be checked from the text and is not covered by these verdicts.

## 2. The special points

### Point 1: Lemma 3.2 and Lemma 3.3

*Lemma 3.2.* The dyadic intervals of length \(2^{-k}\le1\) that meet \([-L,L]\) have total length at most \(2L+2\), so step \(k\) removes at most \(\theta_k(2L+2)\), in total at most \(\omega_1|\mathsf A|/2\). The order \(k=n,\dots,0\) is what makes the argument work: a later step uses an interval which contains \(I\) or is disjoint from it, so it removes all or nothing of what is left in \(I\); hence \(|\mathsf A_n\cap I|=0\) or \(\ge\theta_k|I|\) for all \(k\le n\). A diagonal sequence fixes the alternative for each of the countably many \(I\), and \(\int_Ib=\lim|\mathsf A_n\cap I|\) because \(1_I\in L^1\). From \(\int_{\mathsf A}(1-b)\le\omega_1|\mathsf A|/2\) one gets \(|\{b\ge1-\omega_1\}|\ge|\mathsf A|/2>0\). The exceptional \(v_0\) lie in a countable union of null sets \(\{v\in I:b(v)>0\}\) with \(\int_Ib=0\). \(b\) is a function, not an indicator; only the properties stated in the lemma are used later.

*(3.2).* Writing \(P_w\) as a superposition of indicators of intervals \([-r,r]\) gives \(\int_{|v-v_2|\le h}P_w(v-v_2)|1-b/b(v_2)|\,dv\le\omega(h)\), as claimed.

*Lemma 3.3.* True for all \(\operatorname{Im}\zeta>0\) with one absolute constant, also for poles as close to the real axis (and to the interval) as one likes. I re-derived all cases with \(m=|\xi|+w\), \(r_2=\omega m\), \(\omega\le\frac1{100}\):

* \(D\ge1/(2r)\) with \(r=\max(\eta,8r_2)\): the mass of \(\hat b\) on \(\{|v-\xi|\le r\}\) is \(\ge2r-2\omega(m+r)\ge r\).
* Far part: \(|v|+m+\eta\le9.1\,|v-\zeta|\) (the text says 13), then dyadic shells; \(x^{-1}(1+\log x)^2\le C\) for \(x\ge1\).
* Near part, \(\eta\ge r_2\): \(|\Phi_{near}|\le12\omega/\eta\), \(D^{-1}\le16\eta\).
* Near part, \(\eta<r_2\): nothing blows up as \(\eta\to0\), because the singular part is controlled by \(D\) itself, \(\int_{|v-\xi|\le r_2}\hat b/|v-\zeta|\le(4r_2D)^{1/2}\), and because \(|\int_{|v-\xi|\le r_2}dv/(v-\zeta)|=2\arctan(r_2/\eta)\le\pi\); all bounded terms are absorbed by \(Dr_2\ge\frac1{16}\).
* Case 2: \(|\zeta|\ge h/8\), \(|\zeta-iw|\ge|\zeta|/2\), \(D\ge h/(81|\zeta|^2)\), and \(|\zeta|^{-2}\le81D/h\) for the constant term.

For a real pole there are two possibilities. Either \(\mathbb E_{\mathsf f}|F-F(z)|^2=\infty\) and there is nothing to prove, or \(D(\eta)\uparrow D(0)<\infty\) and \(\Phi(\eta)\to\Phi(0)\) by dominated convergence, so the inequality holds in the limit. So the lemma also holds for \(\operatorname{Im}\zeta=0\). The text does not need this: in Step 4 of 7.1 a function with a real pole must be constant, because \(w_j\sigma|G_{j0}|^2\le T\le1\) for all real values. (Real poles in gaps of \(\{b>0\}\) are also among the numerical tests of Section 7.)

### Point 2: Section 4 (a bound state at exactly \(E\) with all potentials in \(\mathsf A_0\))

*Lemma 4.1.* The trace formulas for \(T_1T_0^n\) and \(T_0T_1^n\) and the three cases \(\lambda e^\varepsilon>2\), \(=2\), \(<2\) are right. If \(\tau_0\) and \(\tau_1\) were both in \(\pi\mathbb Q\), then \(\varepsilon=\log(\cos\tau_1/\cos\tau_0)\) would be in the excluded countable set. Compactness of \([\lambda_0,2]\) gives a finite list of words. *Covering:* in the middle of the stretch \(w_i^{\mathsf r}\) a bounded Floquet solution is \(\le Ce^{-c\mathsf r}\max|\chi|\); cutting there produces finite matrices \(S^{(i)}\) which do not depend on \(\lambda\), so \(\operatorname{spec}S_p\cap[\lambda_0,2]\) lies in the \(Ce^{-c\mathsf r}\)-neighbourhood of at most \(JP\le C\mathsf r\) numbers. The bad \(\alpha\) then have measure \(\le C\mathsf r^2e^{-c\mathsf r}<|\mathcal U_\varepsilon|\). The change of variables to \(S\otimes S\) and \(\operatorname{spec}(S_p\otimes S_p)=\operatorname{spec}S_p\cdot\operatorname{spec}S_p\) are correct.

*Lemma 4.3.*

* Step 1: \(E\) is at most an eigenvalue of finite multiplicity of \((A+V^1)_{\mathsf C^c}\); each application of Lemma 4.2 lowers the multiplicity by one, with an arbitrarily small change to another point of \(\mathsf A_0\) (possible because all points of \(\mathsf A_0\) are density points).
* Step 2 (Rellich): on \(\mathsf C\) one has \(|V^1-v|\le5\le9\), so \(\|1_{\mathsf C}\psi\|\ge\frac{g_0}{36}\|\psi\|\) and \(\lambda'(v)\ge(g_0/36)^2\); the branch starts within \(K/R\) of \(E\), so it reaches \(E\) after a change of \(v\) of size \(K/R\).
* Step 3: \(3\cdot1+16=19\) and \(19\cdot13=247\), so \(c_2=1/248\).
* Step 4: \(m\) is monotone, \(m(v+s\mathbf 1)=m(v)+s\), hence 1-Lipschitz, so \(|s|\le r/4\). At a point of differentiability \(p_i=\partial_im\) is an eigenvalue of \(P1_{\mathsf C_i}P\), so \(0\le p_i\le1-c_2\), \(\sum p_i=1\). \(|\det DX^{(l)}|=p_l\): for \(l=5\) it is \(\det(1-\mathbf 1p^T)=1-\sum_{i\le4}p_i\); for \(l\le4\) subtract the last row \(-p^T\) from the others. Injectivity on \(\mathcal B_{il}\): two images that differ only in coordinate \(l\) force \(m=0\) on the segment between them, hence \(p_l=0\), against \(p_l\ge c_2/4\). The area formula and the 20 pairs \((i,l)\) give \(\sum|\mathcal B_{il}|\le20\cdot\frac4{c_2}(2r)^3o(r)=o(r^4)<(r/2)^4\).
* Step 5: a kernel of minimal dimension is one-dimensional by Lemma 4.2. *No coordinate vanishes identically:* on the set \(Y\) of coordinates that do not vanish identically the rows \(b\in Y\) recover \(V_b\) from \(\eta\), so \((V_b)_{b\in Y\setminus y_1}\mapsto(\eta_b)_{b\in Y\setminus y_1}\) is an immersion between spaces of equal dimension, its image contains an open set, and a non-trivial affine relation (row \(b_0\)) cannot hold on it. This is also right for \(Y=\{y_1\}\), where the relation reads \(\tilde Z_{b_0y_1}=0\). *Last step:* since \(\partial w/\partial V_{y_2}=-\eta_{y_2}^2\ne0\) near \(\hat V'\), preimages under \(w\) of sets of small relative measure have small relative measure, so \(\{\hat V\in\mathsf A_0^{\mathsf C\setminus y_1}:w(\hat V)\in\mathsf A_0\}\) has positive measure, while the zero sets of the analytic functions \(\eta_b\not\equiv0\) are null sets.
* The reflection \(V\mapsto2E-V\) with \(U=(-1)^{y_1+y_2}\) is correct, and \(U_0=1\) keeps \(\varphi^0_0=1\).

So the potentials may be taken in an arbitrary set of positive measure, and the bound state is at exactly \(E\).

### Point 3: Sections 5 and 6 (cluster coordinates, constants, every exterior)

* \(M(\varphi)\varphi=0\) by construction, \(\partial V_b/\partial\varphi_{b'}=-M_{bb'}/\varphi_b\) also for \(b'=b\), and \(M^0_{F'F'}\) is invertible because the kernel is one-dimensional with \(\varphi^0_0\ne0\). The map \(\varphi\mapsto V_{F'}(\varphi)\) is injective on the convex set \(\mathcal W_0\) because its differential is uniformly close to one invertible matrix.
* *Constants.* \(K^\natural\) occurs exactly where it must: in 5.4, in Lemma 5.1 and in \(\delta_1\). The constants there come from \(\varphi^0,M^0,V^0,a_1\) only. I found no place where a \(K\) depending on \(h_1\) is used to choose \(h_1\).
* *Lemma 5.1:* \(\frac1{32}+\frac1{16}\le\frac18\). The hypothesis \(\sigma\le\sigma_0(h_1)\) is one of the conditions "\(W\ge W_0\)".
* *(5.2)* can be satisfied since \(N=16\ell+12\) is linear in \(\ell\); \(\omega_1,\varepsilon\) depend on \(\nu\) only.
* *Lemma 6.1.* I recomputed (6.1) from \(M'\varphi=-\Xi\varphi\) and (6.3) from Sherman–Morrison; \(\frac{dg}{dv}=-\mathsf u_y^2\).
* *Lemma 6.2 holds for every exterior.* The vectors \(\psi^b\) solve the equation of the *fixed* operator \(H^\sharp\) on \(I^\flat\); the error \(r^b\) lives on \(Z\) only (on \(Y_1\) because of the changed diagonal entry and the cut-off, on \(Y_2\) because of the cut-off, and nowhere else because no site of \(Y_1\) has a neighbour outside \(\mathcal R\)). The only information about the exterior that enters is \(\|1_ZG^\circ1_Z\|\le1/w\), and this follows from the absorption \(w\) on the ring alone, whatever the exterior is.

### Point 4: Proposition 7.1

*Order of revealing.* Whether \(y\) is inert, and the number \(\zeta_y^\circ\), are functions of the exterior, of \(V_{I^\flat}\) and of the potentials already revealed. They do not involve \(\varphi\) (because \(G^\circ\) is the Green function without the cluster) nor the potentials not yet revealed. So the procedure is adapted: given its final state, the unrevealed \(V_y\) are still i.i.d. with density \(\mathsf f\), and \(\varphi\) is still uniform on \(\mathcal W\) and independent of them. The failure probability is \(\le N\cdot2s_1\|\mathsf f\|_\infty\le KNs_1\), and \(T\le1\).

*Same objects on both sides.* In (7.3) and (7.4) the numbers \(\bar\Theta_0,\bar\Theta_y\) are formed with the same weights \(w_j\), the same exterior, the same \(V_{I^\flat}\) and the same final state. The passage from "\(\varphi\in\mathcal G\)" to the supremum over \(\mathcal W_0\) (Step 1) is correct: \(\Pi\det X_*\,G_{*j0}\) and \(\Pi\det X_*\,G_{*jy}\) are polynomials in \(\varphi\) of bounded degree, and \(|\Pi\det X_*|\in[\sigma/K,K\sigma]\) on \(\mathcal W_0\).

*Step 2.* \(U\) is the harmonic measure of \(\{|s'|>\varrho\}\), which is \(\ge\frac12\) outside the half-disc and \(\le\frac{8|F|}{\pi\varrho}\) for \(|F|\le\varrho/2\); (3.2) and the Poisson formula, one variable after the other, give the claim.

*Step 3.* \(\mathsf f(v)|v-z|^2\le1\); the arc is at most \(\pi\) because \(g\) runs through a circle inside a disc of radius \(\frac12\); if \(\|\Xi(z)\|<S'\) and \(\|\Xi(v)\|\ge S\), then \(|g(v)|\le\sigma/S'\) unless \(|\hat{\mathsf k}\cdot\varphi|<\lambda\). The exponents are \(\frac23,\frac23,\frac16\), so the sum is \(\le K\mathsf L_0(\sigma/S)^{1/6}\).

*Step 4.* Correct. My own derivation of (7.5) is in Section 4. The powers of \(N\) add up to \(\mathsf L=KN^4(\dots)\theta^{-1}\).

*Attempts to break (7.5) and the arc bound.* (a) Pole \(\zeta^\circ\) almost real and inside \(\mathsf W\): the arc length is invariant under changes of scale, and the interval \(J\) is chosen at the scale \(\max(r,\varrho)\) of the pole, where (3.1) gives mass; only the logarithm \((k+1)^{-2}\) is lost. (b) Pole in a gap of \(\{b>0\}\): then either \(\Xi\) hardly moves on the support of \(b\) and \(y\) is inert, or there is \(v_0\) in the support at which it moves, and \(J\ni v_0\) has mass by (3.1). (c) \(\hat{\mathsf k}\cdot\varphi\) small: excluded for the lower bound by the choice of \(s_2\), and paid for in the upper bound by (L). (d) A source that reaches the root only through one ring site (\(\Theta_0=0\)): covered by the terms \(\Theta_y\operatorname{len}_y\). None of these gives a counterexample.

### Point 5: Section 8

*Lemma 8.1.* With \(q+\zeta=\xi\) the formula for \(\mu\) follows by partial fractions. Bounds: if \(|\zeta-\bar\xi|\ge\sigma/2\) then \(|q|\le5|\zeta-\bar\xi|\); otherwise \(|q|\le3\sigma\) and Cauchy's estimate in \(|\zeta'-\bar\xi|<\frac34\sigma\) gives \(\frac4\sigma\sup|\mathcal A-b_1|\). The limit statement about \(\mathsf M\) uses only that \(V_0^0\) is a Lebesgue point of \(\mathcal A^+\).

*Does the exterior really not react along \(e\)-lines?* Yes. \(\Xi\) and all \(\kappa_j\) are defined without the cluster, so they do not depend on \(\varphi\) at all, and their row and entry \(e\) vanish because all neighbours of \(e\) are in \(\mathsf C\). Hence \(\varphi^T\Xi\varphi\), \(\Xi\varphi\) and \(\kappa_j\cdot\varphi\) do not contain \(\varphi_e\), and \(q_1,T_1,T_2\) are constant along \(e\)-lines. The true \(q,T\) differ from them by \(O(S_2^2)\) and by the terms \(KT_2\) in (8.1) (the constants 5 and 4 there are right), because only \(\mathsf N(\varphi)\) depends on \(\varphi_e\). Along the line \(c=\text{const}-\varphi_e\), and \(\operatorname{Re}\zeta=c-\operatorname{Re}q\) is monotone with slope at least \(\frac12\) in modulus.

*Why may \(h_1\) be chosen before \(\sigma\)?* The bound \(\delta_1=\frac{K^\natural}{h_1}\int_{|u-V_0^0|\le K^\natural h_1}\mathsf M\) contains no \(\sigma\): \(\mathsf M(u)\) is a supremum over all heights in \((0,h_1]\), so it covers every small \(\sigma\) at once, and \(K^\natural\) does not depend on \(h_1\). For \(\delta_1\le\delta/120\) one only needs that \(V_0^0\) is a Lebesgue point. Afterwards \(\varepsilon_2\) and \(W_0\) (that is, the smallness of \(\sigma\)) may depend on \(h_1\); this is needed for \(\|\Xi\|<S_2\Rightarrow|q|\le h_1\) and for the terms \(KT_2\).

*Part (A):* \(\mathsf L\sigma^{1/12}\le KN^5(\log W)^2e^{\nu\ell/24-\nu\ell/6}\le KN^5(\log W)^{-1}\) with \(\ell\ge\frac{24}\nu\log\log W\). Correct.

### Point 6: Lemma 9.1

(U) and (D) are correct. *Graph argument:* \(m_a^T(PG^0-G^0P)m_{a'}=-1\), while the left side is at most \(\frac{(|E|+6)^2}{2(|E|+6)^2}=\frac12\) in modulus if \(\mathcal S\) is a component. It uses that \(\Sigma e_a=0\) for \(a\in I\cup Y_1\), which holds for every exterior. *Path:* at each step either nothing is changed or the value at the next site gains \((\frac{c_1s}3-\frac{c_1s}6)\) times the previous one; the total shift is \(\le s\) in norm, so \(|R(z^i)_{y_{i+1}y_i}|\ge c_1/2\). *Order of the coordinates:* \(I^\flat\), \(F'\), \(Z\), the root last. The root must be last because \(\xi=c(\varphi)-i\sigma\) is a function of the other coordinates; there \(\alpha=0\), so (D) has no exceptional set. For \(y\in F'\) the joint density of \(V_{F'}\) is bounded, so sets of length \(\eta\) determined by the previous coordinates have probability \(\le K\eta\). *Size:* \(K_1(W)=\exp(O((\log\log W)^4))\,\sigma^{-O(1)}=W^{o(1)}\).

### Point 7: Section 11

* *Marks and product law.* \(p_0\,\mathbb P_{cell}\le\frac12\prod\rho\), so \(\mathbb P_{gen}\) is a probability law with density \(\le2\prod\rho\), and the average over the marks is exactly the product law. \(1/p_0=W^{o(1)}\) because \(n_0=O((\log\log W)^2)\).
* *Proposition 11.1.* The weights \(w_j=4\sigma_j(f_j-f(x_B))^2\) are fixed numbers once the marks and \(O\) are given: the positions of the ports, \(\sigma_j\in\{\sigma,1\}\) and \(f\) do not depend on the potentials. The exterior of \(\mathcal R_B\) (including the centres \(c_{B'}\) of other open cells and the closed roots of cells already closed) is independent of the cell \(B\) given the marks. So Lemma 2.1 and Proposition 8.2 apply conditionally on the exterior, with \(T=M_{x_B}^O(f)\). The average over all subsets of size \(k\) and \(\prod_{k\le n}(1+\frac{2\delta}k)\le(en)^{2\delta}\) are right.
* *Crossing geometry (11.5, 11.7).* A bond that leaves \(\mathcal D^{(i_0)}\) ends in a dual tile \(\mathcal D'\) outside, all four tiles of which are normal, and both ends lie in the cross of one of them. This tile also touches a dual tile inside \(\mathcal D^{(i_0)}\), so \(i_0<i\le i_0+n_W+1\le m-2\), and column \(M\) is not reached. I also verified this by brute force in integer arithmetic (Section 7).
* *11.6.* \(8^n(4\varepsilon_0)^{n/9}=2^{-n}\), so \(\mathbb P(\mathcal C)\le(mW)^{-20}\).
* *Averaging over \(i_0\).* A tile belongs to \(\mathcal S_{i_0}\) for at most \(n_W+1\) values of \(i_0\); with (11.4) this gives the factor \(\frac1{m-n_W-3}\). With \(\lambda=m^{4/5}\), \(m=W^{400}\): \(\mathbb E\mathcal J\le W^{1-80+o(1)}\le W^{-78}\).
* *Bootstrapping.* (11.5): \(\frac43-\frac{77}{12}=-\frac{61}{12}<-4\). (11.6) then holds for *arbitrary* \(m\ge1\), because the blocks between the columns \(s_i'\) are copies of the fixed scale \(m_W=W^{400}\).
* *Independence in 11.8.* Conditioning on "\(j,k\) are ports" is conditioning on the marks of at most two tiles, which lie to the left of \(s_1'\) and to the right of \(s_n'\). The columns \(s_i'\), the middle blocks and the columns \(s_1'-1\), \(s_n'+1\) (which contain no site of any cell) are not affected. Integrating the potentials of \(s_1',s_2',\dots\) in this order, exactly one factor depends on each column.
* *11.9, 11.10.* \(C_5=802\) works in (11.7); \(C_6\ge4(C_5+80)\) and \(C_s=2C_6+100\) give the bound \(W^{-77}\). The gain \(m^{-1/2}\) from the linear profile beats the loss \(m^{2\delta}=m^{1/4}\).

### Point 8: Section 12

The order is free of circles. The dependencies that could have closed a circle are these:

* \(h_1\) needs only \(a,\mathcal A^+,V^0,Z^0,\varphi^0\) and \(\delta=\frac18\) (Point 5).
* \(s_2,c_3,\varepsilon_2\) use \(\|M_{F'F'}^{-1}\|\), (L), (P) on \(\mathcal W_0\), so they may depend on \(h_1\), but not on \(w,\sigma,c_0\).
* The conditions "\(c_0\) small" in 7.1 have constants from earlier items; \(1/c_0\) enters only \(\mathsf L\) (through the proof of (7.5)), and \(\mathsf L\) is used only for \(W\ge W_0\).
* \(s_1=W^{-C_s}\) enters \(\theta\) only through \(\log\frac1{s_1}\), which is harmless because \(\sigma\) is a power of \(1/\log W\) with an exponent fixed by \(\ell\ge\frac{24}\nu\log\log W\). \(C_5\) and \(C_6\) are determined by (11.6), (11.7), which do not contain \(s_1\); then \(C_s\) is chosen.

### Point 9: the addendum

*Is the list (a), (b), (c) complete?* Yes. I went through the text line by line and also searched it for every use of the moment, of \(b\) as an exponent, and of tails of \(\rho\). The moment condition is used in Lemma 10.2 (Oseledets), in 10.4 (hypothesis (A)) and in the first paragraph of 11.4 (choice of \(D(W)\)), and nowhere else. Lemma 10.1, 10.3 and 10.5 use the bounded density only; in Sections 3–8 only \(\mathsf A\) and \(\rho\ge\kappa_0\) on \(\mathsf A\) are used.

*Lemma 9.1 for \(D\le\exp((\log\log W)^3)\).* Correct. For the closed root the constant is \(2(2^{n_0}K^3D^2)^{n_0}\le\exp(Kn_0^2+2n_0\log D)\le\exp(K(\log\log W)^5)=W^{o(1)}\). Part (i) and the open cell use \(D=K\) only. In 11.4 the factor \((D+|E|+3)^4\) is again \(W^{o(1)}\).

*Choice of \(D(W)\).* \(\mathbb P(|V|>D)\le L_\rho/\log(1+D)\) and \((L_1+1)^2=O((\log\log W)^2)\) give \(\log D(W)=O((\log\log W)^2)\). Correct.

*Statement and closing remark.* \(\|Te_x\|\ge|V_x|-|E|\) and \(\|T\|\le\max_x|V_x|+|E|+3\), so (1) is equivalent to \(\mathbb E\log^+\|T\|<\infty\). The remark is right as well: \(\log D(W)=o(\log W/(\log\log W)^2)\) would keep all factors of size \(W^{o(1)}\); and without (1) one has \(\limsup\frac1n\log\|T_n\cdots T_1\|=\infty\) almost surely.

*Goldsheid–Margulis with \(\log\|g\|\) integrable only.* The statement is right; see Section 5 for a source with exactly this hypothesis and for a proof of the Zariski density.

## 3. The parts that are not covered by the special points

* **1.1–1.3.** (1.1) from \(G-G^*=G^*(\mathcal L^*-\mathcal L)G=G(\mathcal L^*-\mathcal L)G^*\). In (1.2) \(\zeta=E+p^TG^{(y)}p\) and \(k^TG(v)e_y=G_{yy}(v)(k_y-k^TG^{(y)}p)\), hence \(\alpha=0\) for \(l=e_y\). The null sets in 1.3 do not depend on the entries on \(F\), and in 7.1 only finitely many sets \(\mathcal F\) occur, so the adaptive choice is covered.
* **Lemma 2.1.** With \(B\bar{\mathsf g}=\mathsf g\) and \(\sum|\mathsf g_j|^2F_j=0\) I get \(Q'(v)=Q_\infty+4\operatorname{Im}\frac{\kappa'}{v-\zeta}\), \(Q(f)=Q_\infty+4\operatorname{Im}\frac{\kappa'}q-\frac{4\sigma\eta}{|q|^2}+M_x\), \(M_x\ge\frac{4\sigma\eta}{|q|^2}\) (second moment about \(f_x\) against the variance) and \(|\kappa'|\le\eta\). This is (2.1) with the constant stated. For \(\operatorname{Im}\zeta=0\) one has \(\mathsf g=0\).
* **Lemma 3.1.** \(\operatorname{Re}\mathsf h\in(0,1)\), so \(\mathsf w\) is in the open first quadrant and \(|B|<1\); \(B\) and \(\mathcal A/\pi\) have the same imaginary part and both tend to 0 at \(i\infty\).
* **Lemma 10.1.** \(2+2+4=8\), and \(\mathbb E|G|^\vartheta\le(8\|\rho\|_\infty)^\vartheta/(1-\vartheta)\) by integration.
* **(10.1), (10.2).** The signs in 10.3 are right. Hölder with three factors: \((KW^2)^{1/3}(KW^2)^{1/3}=KW^{4/3}\) and \((\mathbb E\|G^{oo}\|^{1/2})^{1/3}\le(\mathbb E\|G^{oo}\|_2^2)^{1/12}\).
* **Lemma 10.2.** \((K_3W^2)^{m-1}b_M^m\le e^{-m}\) since \(K_3W^2\ge1\); \(|u_{N_m+1}|\ge e^{3m}|a|\) for *all* \(a\); the space of initial data with growth rate \(\le\gamma_W\) has dimension \(\ge W+1\) and meets \(\{u_0=0\}\). Also right if \(\gamma_W=0\).
* **10.4.** I compared the quotation with arXiv:2110.00097v2, Corollary 3.2, p. 12: it is correct, and (A), (B), (C) hold here (for \(W\ge3\) the cycle is a simple connected graph).
* **10.5.** \(\lambda_0=cu_*R^{-3}\) follows with overlap at most 4; \(\frac12U+\frac12\lambda_0\ge\frac{\lambda_0}8(4+U)\); the Neumann series starts at \(n=|x_1-y_1|\). Correct.
* **11.1, 11.3, 11.4.** Columns \(3,\dots,2\ell+7\) of \(L_1=2\ell+9\), so the columns \(iL_1-1,iL_1,iL_1+1\) are free of cells. (11.4) uses only \(\sum\sigma_a|u_a|^2\le1\) and that \(\mathfrak a_B\) is independent of tile \(B\). In 11.4 the propagation needs \(\ell\ge5\), closed sites and \(1<i<m\), all of which are available.

## 4. Own second derivation of the most critical step, the lower bound (7.5)

I consider (7.5) the most critical step. Without it a hostile exterior could concentrate \(T\) on the event \(\{\|\Xi\|\ge S\}\); the rest of Proposition 7.1 is soft. The following derivation does not use the formula (6.3) for \(|\mathsf u_y|^2\), nor the trace bound \(\varrho\le K|D|\).

*Setting.* Final state, \(y\in Z\setminus\mathcal F\) not inert, \(\varphi\in\mathcal W\) with \(|\hat{\mathsf k}\cdot\varphi|\ge s_2\). \(G(v)\) is the Green function with \(V_y=v\); \(G_*=G(z)\), \(g(v)=\sigma G_{00}(v)\), \(g_*=g(z)\), \(u(v)=\sqrt\sigma G_{y0}(v)\), \(u_*=u(z)\), \(\beta=|\mathsf k|^2\), \(D=z-\zeta^\circ\), \(\lambda=\beta/(S_0|D|)\) (this is \(\varrho\) in the text).

**(1) An identity.** The \((0,0)\) entry of (1.2) is \(g(v)-g_*=-(v-z)\,u_*\,u(v)\). Hence
\[|u(v)|^2=\frac{|g(v)-g_*|^2}{|v-z|^2|u_*|^2}.\]
So the arc is long if \(g\) moves away from \(g_*\) on a set of sufficient \(b\)-measure and if \(|u_*|\) is not too large.

**(2) Size of \(u_*\).** By Lemma 6.1(i), (ii), \(u_*=\sqrt\sigma\,\mathsf k\cdot\tilde\varphi_*/(Dq_*)\). With \(\frac\sigma2\le|q_*|\le2\sigma\), \(|\hat{\mathsf k}\cdot\tilde\varphi_*|\ge\frac{s_2}2\) and \(|\tilde\varphi_*|\le K\) (all for \(c_0\) small, as in Step 1 of 7.1),
\[\frac{\beta s_2^2}{16\sigma|D|^2}\le|u_*|^2\le\frac{K\beta}{\sigma|D|^2}.\]
On the other hand (1.1) for the column \(y\) gives \(\sigma|G_{*0y}|^2+w|G_{*yy}|^2\le\operatorname{Im}G_{*yy}\le|G_{*yy}|\), so \(|u_*|^2\le\max_{x\ge0}(x-wx^2)=\frac1{4w}\). Together, \(\frac\beta{\sigma|D|^2}\le\frac4{ws_2^2}\), that is \(\lambda\le K|D|\) (this \(K\) contains \(1/c_0\); it is not used in a condition on \(c_0\)).

**(3) Displacement.** Let \(t(v)=\beta|\mathsf R(v)|\) and \(d=|q(v)-q_*|\). By the first formula of (6.3), \(d=\frac{|p\mathsf R|}{|1-\mathsf b\mathsf R|}\ge\frac{s_2^2}4\cdot\frac t{1+Kt}\), and
\[|g(v)-g_*|=\frac{\sigma d}{|q(v)||q_*|}\ge\frac{\sigma d}{2\sigma(2\sigma+d)}=\frac d{2(2\sigma+d)} .\]
Both lower bounds are increasing. So \(t(v)\ge c_5S_0/N\) implies \(|g(v)-g_*|\ge c_7/N\), with \(c_7>0\) depending on \(c_5,s_2,c_0,K\) only. (If \(1-\mathsf b\mathsf R(v)=0\), then \(g(v)=0\), \(|g_*|\ge\frac12\), and the bound holds.)

**(4) The scale.** \(y\) is not inert, so there is \(v_0\in\mathsf W\) with (3.1), \(r=|v_0-\zeta^\circ|\ge s_1\) and \(t(v_0)\ge S_0/N\); this means \(r\le N\beta|v_0-z|/(S_0|D|)\le3hN\lambda\). Let \(J\ni v_0\) be dyadic with \(\frac12\min(h,\max(r,\lambda))<|J|\le\min(h,\max(r,\lambda))\). Then \(J\subset\mathsf W\), and on \(J\) \(|v-\zeta^\circ|\le6N\lambda\), so
\[t(v)=\frac{\beta|v-z|}{|v-\zeta^\circ||D|}\ge\frac{\beta w}{6N\lambda|D|}=\frac{wS_0}{6N}.\]
So (3) applies on all of \(J\) with \(c_5=w/6\).

**(5) Conclusion.** By (3.1) \(\int_Jb\ge\theta|J|\) for \(W\ge W_0\), and \(|v-z|\le3h\). From (1), (2), (3) and \(\frac{\sigma|D|^2}\beta=\frac{|D|}{c_0\lambda}\),
\[\operatorname{len}_y\ge\int_Jb|u|^2\ge\theta|J|\frac{(c_7/N)^2}{9h^2|u_*|^2}\ge\frac{c\,\theta}{N^2}\cdot\frac{|J||D|}\lambda\ge\frac{c\,\theta}{2N^2}\min\Big(\frac{h|D|}\lambda,|D|\Big)\ge\frac{c'\theta}{N^2},\]
because \(|D|\ge w\) and \(|D|/\lambda\ge1/K\). This is (7.5). ∎

*A second way for Step 2 of 7.1.* If \(F\) has values in the upper half-plane, then \(|F|^{1/2}\le\sqrt2\operatorname{Re}(-iF)^{1/2}\), and the right side is a positive harmonic function in each variable, so it dominates the Poisson integral of its boundary values. With (3.2), \(\mathbb E'|F|^{1/2}\le\sqrt2(1-2\omega_1)^{-N}|F_*|^{1/2}\), so \(\mathbb P'(\|\Xi\|\ge s)\le K(1-2\omega_1)^{-N}(S_0/s)^{1/2}\). In Step 3 this gives \((S_0/S')^{1/2}\le(\sigma/S)^{1/3}\), which is still \(\le(\sigma/S)^{1/6}\). So the proposition does not depend on the exact form of Step 2.

*A consistency check.* Suppose that the ring consists of a single site \(y\). Then every port outside is connected with the root only through \(y\), and \(T\) is \(|u(v)|^2\) times a factor that depends on neither \(v\) nor \(\varphi\). On \(\{\|\Xi(v)\|\ge S\}\) one has \(|g(v)|\le K\sigma/(S|\hat{\mathsf k}\cdot\varphi|^2)\), so the ratio in 7.1 is at most \(K\theta^{-1}\mathbb E_\varphi\min(1,\frac\sigma{S|\hat{\mathsf k}\cdot\varphi|^2})\le K\theta^{-1}(\sigma/S)^{1/2}\). This agrees with (7.2) and shows that the small values of \(\hat{\mathsf k}\cdot\varphi\), not the exterior, limit the exponent.

## 5. The addendum, part (b): sources and a proof

**What the quoted source says.** Macera and Sodin, arXiv:2110.00097v2 (17 April 2022), Section 3.2, p. 12: "Goldsheid and Margulis showed [GM] that if \(g_j\) are independent, identically distributed random matrices in \(Sp(2W,\mathbb R)\), and the group generated by the support of \(g_1\) is Zariski dense in \(Sp(2W,\mathbb R)\), then the Lyapunov spectrum of a random matrix product \(\{g_N\cdots g_1\}\) is simple, i.e. \(\gamma_1>\cdots>\gamma_W>0\)", and "Goldsheid showed [G95] that if \(\mathcal V\) is irreducible and \(\mathcal V-\mathcal V\) contains a rank-one matrix, then for any \(E\in\mathbb R\) the group generated by \(Q(\mathbb 1,E\mathbb 1-V)\), \(V\in\mathcal V\), is Zariski dense in \(Sp(2W,\mathbb R)\)." The first sentence names no integrability condition; the power moment (A) is a standing assumption of that section. So this source alone does not support the words "with integrable \(\log\|g\|\)" of the addendum.

**A source with exactly the needed hypothesis.** Y. Benoist, J.-F. Quint, *Random walks on reductive groups*, authors' PDF ([walk.pdf](https://www.math.u-bordeaux.fr/~jquint/publications/walk.pdf), 307 pages, file dated 22 July 2015); numbers and pages of this file.

* Lemma 9.6, p. 150: "Let \(G\) be an algebraic reductive S-adic Lie group. Let \(\mu\) be a Borel probability measure on \(G\). The following statements are equivalent: (i) \(\int_G\|\kappa(g)\|\,d\mu(g)<\infty\) (ii) For any algebraic representation \((\rho,V)\) of \(G\), one has, (9.1) \(\int_G\log N(\rho(g))\,d\mu(g)<\infty\). (iii) There exists a finite family of algebraic representations \((\rho_i,V_i)\) of \(G\) such that \(\bigcap_i\operatorname{Ker}\rho_i\) is finite and (9.1) holds for each \((\rho_i,V_i)\). In this case, we say that \(\mu\) has finite first moment." Here \(N(g)=\max(\|g\|,\|g^{-1}\|)\).
* Theorem 9.9 (Law of Large Numbers on \(G\)), pp. 152–153: "Let \(G\) be an algebraic reductive S-adic Lie group and \(\mu\) be a Zariski dense Borel probability measure on \(G\) with finite first moment. […] f) In particular, when \(G\) is a real Lie group, the Lyapunov vector belongs to the open Weyl chamber: \(\sigma_\mu\in\mathfrak a^{++}\)."

For \(G=Sp(2W,\mathbb R)\) and its standard representation \(N(g)=\|g\|\), so "finite first moment" is \(\mathbb E\log\|T\|<\infty\), that is (1) of the addendum. The open Weyl chamber is \(\gamma_1>\dots>\gamma_W>0\). So (b) follows from Theorem 9.9 f) and Zariski density. The Zariski closure of the semigroup generated by the support is a group (Lemma 5.15, p. 92, there), so it does not matter whether one speaks of the semigroup or of the group.

**A second source, with the same hypothesis.** H. Boumaza, G. Stolz, Electron. J. Differential Equations 2007, No. 47.

* Proposition 2.2 and the lines after it, p. 4 (there \(G_\mu\) is the smallest closed subgroup of \(Sp_N(\mathbb R)\) that contains \(\operatorname{supp}\mu\)): "Suppose that \(G_\mu\) is \(p\)-contracting and \(L_p\)-strongly irreducible and that \(E(\log\|A_0^\omega\|)<\infty\). Then the following holds: (i) \(\gamma_p>\gamma_{p+1}\) […] As a corollary we have that if \(G_\mu\) is \(p\)-contracting and \(L_p\)-strongly irreducible for all \(p\in\{1,\dots,N\}\) and if \(E(\log\|A_0^\omega\|)<\infty\), then \(\gamma_1>\gamma_2>\cdots>\gamma_N>0\) (using the symmetry property of Lyapunov exponents)."
* Proposition 2.3 (Gol'dsheid–Margulis criterion), p. 5: "If \(G_\mu\) is Zariski dense in the group \(Sp_N(\mathbb R)\), then for all \(p\), \(G_\mu\) is \(p\)-contractive and \(L_p\)-strong irreducible."

Together these two are exactly the statement that the addendum uses. For the first they refer to the book of Bougerol and Lacroix ("This is [3, Proposition 3.4], where a proof can be found"; the definitions are quoted from A.IV.3.3 and A.IV.1.1 of that book), for the second to Goldsheid and Margulis. This is the route of the bracketed remark in the addendum, and it fits the place "Section IV.3" given there.

**Proof of the Zariski density for the case at hand** (every real \(E\), no moment; it needs only two different points \(t,t'\) in \(\operatorname{supp}\rho\)). Let \(A_0\) be the adjacency matrix of the cycle, \(a(v)=E-A_0-\operatorname{diag}v\), \(T(v)=\begin{pmatrix}a(v)&-1\\1&0\end{pmatrix}\), \(v\in(\operatorname{supp}\rho)^W\), and let \(\mathbf G\) be the Zariski closure of the group generated by these matrices, \(\mathfrak g\) its Lie algebra.

1. \(T(v)T(v')^{-1}=\begin{pmatrix}1&\operatorname{diag}(v'-v)\\0&1\end{pmatrix}\) and \(T(v')^{-1}T(v)=\begin{pmatrix}1&0\\\operatorname{diag}(v-v')&1\end{pmatrix}\). Let \(v,v'\) differ in one coordinate \(j\). The Zariski closure of the powers of a unipotent matrix \(\ne1\) is its one-parameter group. So \(\mathbf G\) contains \(\begin{pmatrix}1&se_je_j^T\\0&1\end{pmatrix}\) and \(\begin{pmatrix}1&0\\se_je_j^T&1\end{pmatrix}\) for all \(s\in\mathbb R\) and all \(j\), hence \(SL(2,\mathbb R)^W\), and in particular \(J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\).
2. \(T(v)J^{-1}=\begin{pmatrix}1&a(v)\\0&1\end{pmatrix}\). Multiplying by \(\begin{pmatrix}1&\operatorname{diag}(v)-E\\0&1\end{pmatrix}\in\mathbf G\) shows \(\begin{pmatrix}1&-A_0\\0&1\end{pmatrix}\in\mathbf G\). With \(X_B=\begin{pmatrix}0&B\\0&0\end{pmatrix}\), \(Y_B=\begin{pmatrix}0&0\\B&0\end{pmatrix}\), therefore \(X_{A_0}\in\mathfrak g\), and \(X_B,Y_B,\operatorname{diag}(B,-B)\in\mathfrak g\) for diagonal \(B\).
3. \([\operatorname{diag}(D,-D),X_B]=X_{DB+BD}\), so \(X_{E_{jk}+E_{kj}}\) has the weight \(\tau_j+\tau_k\) for \(D=\operatorname{diag}(\tau)\). These weights are different for different edges, so \(X_{E_{jk}+E_{kj}}\in\mathfrak g\) for every edge \(\{j,k\}\) of the cycle.
4. \([X_{E_{jk}+E_{kj}},Y_{E_{kk}}]=\operatorname{diag}(E_{jk},-E_{kj})\in\mathfrak g\) for neighbours \(j,k\). As the cycle is connected, commutators give \(\operatorname{diag}(M,-M^T)\in\mathfrak g\) for all \(M\in gl_W(\mathbb R)\).
5. \([\operatorname{diag}(M,-M^T),X_B]=X_{MB+BM^T}\), and similarly for \(Y\). Starting from \(B=E_{kk}\) one gets \(X_B,Y_B\in\mathfrak g\) for all symmetric \(B\). So \(\mathfrak g=sp(2W,\mathbb R)\), and \(\mathbf G=Sp(2W,\mathbb R)\) because this group is connected. ∎

So under condition (1) alone \(\gamma_1(E)>\dots>\gamma_W(E)>0\) for every real \(E\), and part (b) is right.

## 6. Findings

None of these affects a proof. "Text" gives a suggested wording where one is useful.

1. **Addendum (b), reference.** Section 5. Seriousness: editorial, but I recommend the change, because the source through which the theorem is quoted names no integrability condition. *Text:* "By Y. Benoist and J.-F. Quint, *Random walks on reductive groups*, Theorem 9.9 f) with Lemma 9.6 (numbers of the authors' PDF of 22 July 2015), the Lyapunov vector of a Zariski dense probability measure on a real reductive group with finite first moment lies in the open Weyl chamber; for \(Sp(2W,\mathbb R)\) this means \(\gamma_1>\dots>\gamma_W>0\), and finite first moment means \(\mathbb E\log\|T\|<\infty\)." Or: "By Propositions 2.2 and 2.3 of H. Boumaza and G. Stolz, Electron. J. Differential Equations 2007, No. 47."
2. **Head of the text, "larger than 150".** True, but with the constants of the text \(C=C_6+1\ge4(802+80)+1=3529\); Section 14 says this correctly. Cosmetic. *Text:* "absolute, about 3500 with the constants written here".
3. **7.1, Step 1, and proof of (7.5): "for \(c_0\) small".** The conditions \(K S_0\le s_2/2\) and \(\|M_{F'F'}^{-1}\|\|\Xi_*\|\le\frac12\) are about \(S_0\), not about \(S_0/\sigma\). They follow since \(S_0=c_0\sigma\le c_0\). *Text:* add "(note \(S_0=c_0\sigma\le c_0\))".
4. **7.1, Step 1.** "\(\varphi_bV_b(\varphi)\) is linear in \(\varphi\)" should be "affine", because \(\varphi_0=1\). Cosmetic.
5. **8.2 (B), "for every \(e\)-line \(L\) meeting \(\mathcal W\)".** It is used that then \(L\cap\mathcal W=L\cap\mathcal W_1\) and \(|L\cap\mathcal W|\ge h_1\). This follows from the definition of \(\mathcal W\) in 5.5, but it could be said.
6. **Lemma 5.1.** The hypothesis \(\sigma\le\sigma_0(h_1)\) should be named among the conditions that define \(W_0\) (item 9 of Section 12). It is covered by "for \(W\ge W_0(\rho,E)\)" in 5.7.
7. **11.6.** That dual tiles at index distance \(\ge2\) (cyclic) have disjoint quadruples needs \(W'\ge4\). This is assumed in 11.1 and could be recalled.
8. **11.9.** (11.6) is conditional on "\(j,k\) are ports". The sum over pairs is therefore over the possible *positions* of ports, of which there are at most \(mW'+2W\le3mW\). *Text:* "The number of possible positions of ports is at most \(3mW\)."
9. **11.4.** The inclusion \(\{|v|\le|E|+4\}\subset[-D,D]\) is not used, only \(\mathsf A\subset[-D,D]\). Harmless.
10. **Loose constants.** 13 may be replaced by 9.1 in Lemma 3.3 (far part), the count 13 by 12 in Step 3 of Lemma 4.3, \(4\sqrt{2D}\) by \(4\sqrt D\) in Lemma 9.1(ii). Harmless.
11. **Section 13.** The tables and the sentences on further tests cannot be verified from the text. They are not used.

## 7. Attempts to break the statements

By hand: see Points 1, 4 and 5. Numerically I wrote my own programs (folder `checks/second-proof-audit/`; double precision, except where stated). They support the statements, they prove nothing.

| program | test | result |
|---|---|---|
| `a_closing.py` | Lemma 2.1 on 3000 random graphs with random ports and discrete laws \(\varpi\) | unitarity to \(6\cdot10^{-15}\); no violation of (2.1); largest value of \((\int Q'\varpi-Q)/(\lvert\mu\rvert M_x)\): 0.964 |
| `b_lemma33.py` | Lemma 3.3 by linear programming over *all* weights with prescribed \(\omega\); 432 cases, poles down to height \(10^{-6}h\) | ratio \(\le0.35\,(\omega+(w/h)^{1/2})\) (the lemma allows a constant \(\ge100\)) |
| `e_design.py` | trace formulas of 4.1; colour masses; \(\lvert\det DX^{(l)}\rvert=p_l\); Step 4 with a set that has gaps at many scales | errors \(\le6\cdot10^{-9}\); colour mass \(\le0.81\); a zero with all five values in the set in 36 of 36 cases |
| `c_cell.py` | Lemma 6.2 on a true cell in a strip, \(\ell=5,\dots,9\), 60 hostile exteriors of five types (resonant, almost real, very large, …) for each \(\ell\) | \(\sup\lVert\Xi_{\rm base}\rVert\) from \(4.7\cdot10^{-3}\) to \(1.3\cdot10^{-7}\), always below the exterior-free bound of the proof (\(3.5\cdot10^{-2}\) to \(4.3\cdot10^{-6}\)); row \(e\) of \(\Xi\) and \(\kappa_{j,e}\) exactly 0 |
| `c2_cell.py` | (6.1)–(6.3) on 400 true cells with random exteriors | relative errors \(\le5\cdot10^{-12}\); \(\varphi^T\Xi\varphi\) and \(\kappa_j\cdot\varphi\) constant along \(e\)-lines |
| `l_identity.py` | identity (1) of Section 4 and the bound \(\lvert u_*\rvert^2\le\frac1{4w}\) on 120 random passive matrices, 50 digits | relative error \(\le2\cdot10^{-46}\); the bound holds |
| `h_arc.py` | (7.5) and the single steps of Section 4, one ring variable, a weight \(b\) with gaps at all scales around four points; 2996 non-inert configurations, \(\sigma\) from \(10^{-6}\) to \(10^{-2}\), height of the pole from \(10^{-9}\) to 1 | every inequality of the chain holds; \(\min\operatorname{len}_y/\theta\approx10^{-3}\), without a trend in \(\sigma\) or in the height of the pole |
| `d_ringlemma.py` (one ring variable), `d2_ringlemma.py` (two; same program, coarser grids) | Proposition 7.1, cluster of 4 sites, one or two ring variables, supremum over *all* sources, exterior optimised, \(S=\sigma^{1/2}\) | \(\sup\mathbb E[T;\lVert\Xi\rVert\ge S]/\mathbb ET\): 0.96, 0.54, 0.27 (one variable) and 0.46, 0.10, 0.025 (two) for \(\sigma=10^{-3},10^{-5},10^{-7}\); at most \(1.71(\sigma/S)^{1/6}\) |
| `i_prop82.py` | Proposition 8.2, one ring variable, root set with gaps at all scales around \(V_0^0\), \(\varphi\) restricted to \(\mathcal W\), fine averaging along \(e\)-lines, exterior optimised | see below |
| `j_highprec.py`, `k_maxA.py` | with 50 digits: (a) the formula for \(Q(f)\), the closed values \(Q'(v)\) and (2.1) on 60 random graphs; (b) (6.1)–(6.3) on 60 random clusters; (c) the formula for \(\mu\) in 8.1 against direct integration, and \(\lvert\mathcal A\rvert\le\pi\); (d) Lemma 3.3 with integrals in closed form, five profiles of gaps at scales down to \(2^{-43}\), 26280 poles, among them *real* poles in the gaps | (a) errors \(\le2\cdot10^{-49}\), ratio in (2.1) \(\le0.91\); (b) relative errors \(\le3\cdot10^{-32}\) (derivative in (6.3) by difference quotients \(\le3\cdot10^{-24}\)); (c) error \(\le4\cdot10^{-50}\), \(\lvert\mathcal A\rvert<\pi\) at 20000 points, with maximum \(\pi-6\cdot10^{-30}\); (d) ratio to \(\omega+(w/h)^{1/2}\) at most 0.34 for \(\operatorname{Im}\zeta>0\) and at most 0.45 for real poles |
| `f_geometry.py` | 11.1 and 11.4–11.7 by brute force in integers, random abnormal tiles, 40596 boundary bonds | all claims hold |
| `g_obs.py` | (U), (D), connectedness of the graph in Lemma 9.1, Lemma 10.1, (10.1), 10.3, flux identity of 11.7 | all hold; \(s\,\mathbb P(\lvert G_{xy}\rvert\ge s)/\lVert\rho\rVert_\infty\le1.86\) (proof: 8) |

*Proposition 8.2, and why the condition \(Z_\sigma(c)\ge a_1/2\) is there.* In a first version of this test I averaged over a coarse grid of \(\varphi\) that was not restricted to \(\mathcal W\). Then \(\sup\mathbb E[|\mu|T]/\mathbb ET\) *grew* when \(\sigma\) decreased (`d_ringlemma.py`, one ring variable: 0.27, 0.44, 0.77 for \(\sigma=10^{-3},10^{-5},10^{-7}\)). I looked into this, since it could have been a counterexample. The cause is the presence of points \(\varphi\) for which \(c(\varphi)\) lies in a gap of \(\mathsf A\): there \(Z_\sigma(c)\) is of order \(\sigma\), and \(|\mu|\) can be as large as \(|q|/\sigma\). These points are excluded from \(\mathcal W\) by the condition \(Z_\sigma(c)\ge a_1/2\) in 5.5, and Lemma 8.1 has this condition as a hypothesis. With the restriction and with fine averaging along \(e\)-lines the values are (gaps of relative length \(\frac12 2^{-k/3}\) at distance \(2^{-k}\) from \(V_0^0\)):

| | \(\sigma=10^{-4}\) | \(\sigma=10^{-6}\) | \(\sigma=10^{-8}\) |
|---|---|---|---|
| \(h_1=0.1\) | 0.065 | 0.0014 | \(<10^{-4}\) |
| \(h_1=0.02\) | 0.13 | 0.0078 | 0.0002 |
| \(h_1=0.004\) | 0.25 | 0.015 | 0.0003 |

while \(\sup|\mu|\) stays of order 1 to 3 in most of these cases. For gaps of relative length \(0.8\cdot2^{-0.7k}\) the values for \(h_1=0.1\) are 0.044, 0.0013, \(<10^{-4}\), and for \(h_1=0.02\) they are 0.078, 0.0046, 0.0001. The same program without the restriction to \(\mathcal W\) (option `all`, \(h_1=0.1\)) gives 1.44, 1.77, 2.32 for \(\sigma=10^{-4},10^{-6},10^{-8}\), with \(\sup|\mu|\) up to \(2\cdot10^4\). So the averaging along \(e\)-lines does what the proof says, and a pointwise bound on \(\mu\) would not suffice. In these tests the estimate fails without the hypothesis that keeps \(c\) out of the gaps; the proof has this hypothesis at the right places.

## 8. Sources, and what I could not check

Read by me, at the places cited: Macera–Sodin, arXiv:2110.00097v2 (17 April 2022), Section 3.2; Benoist–Quint, authors' PDF of 22 July 2015, pp. 92, 141, 150–154; Boumaza–Stolz, Electron. J. Differential Equations 2007, No. 47, Section 2, pp. 4–5; Bourgain, arXiv:1305.0176v1, Corollary 6: "Let \(H\) be a random SO on a strip of width \(W\) and site distribution of bounded density. Then its positive Lyapounov exponents are at least \(C^{-W(\log W)^4}\)" (the text's Section 15 reports this correctly).

Not readable from here: Goldsheid–Margulis, Russian Math. Surveys 44:5 (1989), 11–71 (the journal site refuses access, mathnet.ru did not answer); Goldsheid (1995), Comm. Math. Phys. (access refused); the book of Bougerol and Lacroix (not open). For these three I rely on the statements in the sources above. The Zariski density, for which Goldsheid (1995) is cited, is proved directly in Section 5. The printed book of Benoist and Quint may have other numbers than the PDF; I did not see it.

Limits of this audit: standard theorems (Rellich, Rademacher, area formula, Hardy–Littlewood, Oseledets, Combes–Thomas) were used as known, after checking their hypotheses. I did not look for better constants. I did not compare the text with the manuscript from which its strategy is taken, or with the other proof of the same theorem.
