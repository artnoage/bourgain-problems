*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the note. No human has checked it. The report is about the first version of `RESULT-GENERAL.md`; the present version contains the additions F1 to F3. sha256 of the original report: 59f64866992f8efb9d33a2c03cff347d10d7d212803e3486be42727844633373.*

# Audit of RESULT-GENERAL.md (v1), Sections 0 to 4

Date: 30 December 2026.

**Object.** The first version of `RESULT-GENERAL.md`, sha256 `13c7602e5e09f82adedaf2d67f2d7a4ff705d4a063cbdad6bf28de09536096b2` (checked at the start and at the end).

**Scope.** Sections 0 to 4: the reductions, the four elementary tools, Proposition 1 with both proofs, Proposition 2. I derived every displayed formula of Sections 1 to 4 again by hand, in four complete passes. Sections 5 to 9 I read for the logic only; they are not part of my verdict. I did not look at reports of other readers or at the companion note.

## 1. Verdict

**Sections 0 to 4 as a whole: VALID.** I found no gap and no error. Section 2 lists six remarks on the text. All are optional; none changes a statement.

| Item | Verdict |
|---|---|
| Section 1: reduction to \(\varepsilon=1\), regular potentials, geometry | VALID |
| 2.1: one site, (2.1)–(2.3) | VALID |
| 2.2: spectral averaging (2.4) | VALID |
| 2.3: Wegner and Minami estimates (2.5), consequence (2.6) | VALID |
| 2.4: Lemma 1(a) and Lemma 1(b) | VALID |
| Proposition 1(b) (Section 3.1) | VALID |
| Proposition 1(a) (Section 3.2) | VALID |
| Lemma 2 | VALID |
| Lemma 3 | VALID |
| Lemma 4 | VALID |
| Lemma 5 | VALID |
| Proposition 2 (Section 4.5) | VALID |
| Corollary A, as a consequence of Theorem A (one line in Section 0) | VALID |

Theorem A, Theorem B and Corollary B are only stated in my part. Their proofs belong to the other referee.

## 2. Findings

All six are cosmetic: the mathematics is right without them.

**F1. Section 3.2, "Outside a null set of \(V\in\mathbb R^n\) no eigenvector vanishes at any site."** True, but no reason is given. Possible addition:

> If \(H_\Lambda\varphi=E\varphi\), \(\varphi\ne0\) and \(\varphi(z)=0\), then \(1<z<n\) and \(\varphi(z\pm1)\ne0\), because two consecutive zeros, or a zero at an end point, force \(\varphi=0\). So \(E\) is a common eigenvalue of \(H_{\{1,\dots,z-1\}}\) and \(H_{\{z+1,\dots,n\}}\). The resultant of the two characteristic polynomials is a polynomial in \(V\) that does not vanish identically (take \(V=0\) on the left and \(V=10\) on the right). So this happens only on a null set.

**F2. Section 3.2, Jacobian.** Cramer's rule is applied before it is said that \(\det\mathcal J\ne0\). This is true, because \(V\mapsto(E,\xi)\) and (3.1) are smooth and inverse to each other. It also follows directly:

> Multiply \((\varphi(z)^2)_z\,\mathcal J=(1,0,\dots,0)\) from the right by \(\operatorname{adj}\mathcal J\). The entry \(c\) gives \(\varphi(c)^2\det\mathcal J=(\operatorname{adj}\mathcal J)_{E,c}=\pm1\).

**F3. Section 4.5.** The argument is right, but it is short at the place where a reader will ask about the random choice of \(z\). Possible addition before "For fixed \(z\), \(k'\)":

> For \(z\in\Lambda^0\) and \(k'\in\mathbb Z^{N-1}\) with \(0<|k'|_1\le m\) let \(F_{z,k'}\) be the event that \((V_y)_{y\ne z}\) has the properties in the first item, with \(J=\operatorname{supp}k'\), and that \(V_z\in\{v\in\mathcal D_J:|F(v)|\le\kappa\}\). We have shown that the assertion of Proposition 2 can fail only on \(\mathcal A^c\cup\bigcup_{z,k'}F_{z,k'}\). The definition of \(F_{z,k'}\) contains neither the centres nor the rule by which \(z\) was found.

**F4. Conventions on exceptional sets.**
- Section 2.2: in \(h\) the terms with \(c_l=0\) must be omitted; otherwise \(h\) is \(0/0\) at \(E=\lambda_l\notin\mathcal S\).
- Section 3.1: put \(G^\circ=0\) at the finitely many eigenvalues of \(H_{\Lambda\setminus\{x\}}\).
- Section 0: \(Q_\Lambda\) has to be fixed in some way on the null set where the spectrum is not simple.

**F5. "For large \(N\)" in Lemmas 4 and 5.** This should be read as "for \(N\ge N_0\) with \(N_0\) independent of \(m\)". It is true at every place. The number \(m\) enters only through \(\sqrt m\le N^{1/4}\), through \(m^2\le N\), and through exponents that improve when \(m\) grows. One sentence in Section 4.3 would be enough: "For large \(N\)" means \(N\ge N_0\), where \(N_0\) depends on \(A,D,B,\rho_0,C_{\rm loc},g,a_1,\dots,a_5\), but not on \(m\) and \(k\).

**F6. Small things.** In Lemma 5 the distance "\(3d+2\)" is in fact at most \(3d+1\). The letter \(b\) is the centre of the box in Proposition 2 and an exponent in Section 4.5, and \(b_j\) in Lemma 3 is something else.

## 3. The points of special care

### (a) Sections 2.2 and 2.3

*Exceptional values.* Fix the other variables. An eigenpair of \(H_v\) with \(\varphi(z)\ne0\) and \(E\in\sigma(H')\) exists if and only if \(v=h(\lambda_l)\) for some \(\lambda_l\notin\mathcal S\). These are finitely many \(v\). For every other \(v\) the eigenvalues with \(\varphi_i(z)\neq0\) are exactly the solutions of \(h(E)=v\); they are simple, and their weight is \(\varphi_i(z)^2=1/h'(E)\).

*Eigenvectors that vanish at the site, multiplicities.* They have weight 0 in \(\langle\delta_z,G(H_v)\delta_z\rangle\) and do no harm. As \(h\) maps each component of \(\mathbb R\setminus\mathcal S\) onto \(\mathbb R\), (2.4) is even an equality. An example with all the special cases is the square \(\{0,1\}^2\) with \(z=(0,0)\) and equal potential \(a\) at the two neighbours of \(z\). The antisymmetric mode of \(H'\) has \(c_l=0\), and at \(v=h(a)\) the operator \(H_v\) has a double eigenvalue. The integral over \(v\) is still \(|I|\).

*Independent copy.* The factor \(\langle\delta_x,1_I(H_\Lambda)\delta_x\rangle\) is nonnegative, so \(\mathcal N_I-1\) may be replaced by the larger \(\mathcal N_I(V^{x,\tau})\). This number does not depend on \(V_x\), so the average over \(V_x\) can be taken first. \(V^{x,\tau}\) has the same law as \(V\). The bound "at most one" holds for rank one perturbations of either sign, so no order between \(\tau\) and \(V_x\) is needed. ([CGK] shift the copy to have such an order; here this is not necessary.) Finally \(\mathbb P(\mathcal N_I\ge2)\le\frac12\mathbb E\,\mathcal N_I(\mathcal N_I-1)\).

### (b) Section 3

*3.1, induction.* The claim is for all finite sets, and this class is closed under removal of a point. So the induction is correct. The constants fit: \(4\rho_0^{1/2}\cdot2D\cdot4\rho_0^{1/2}=4\rho_0^{1/2}q_0\) with \(q_0=8D\rho_0^{1/2}\), and \(q_0<1\) is the same as \(\rho_0<1/(64D^2)\).

*3.1, from \(G\) to \(Q\).* \(A_i=\varphi_i(x)^2\,G^\circ(E_i)\) holds for all but finitely many \(V_x\), and \(G^\circ\) does not depend on \(V_x\), so (2.4) applies. Hölder with exponents \(3/2\) and \(3\) is correct: \(A_i^{2/3}(\varphi_i(y)^2)^{1/3}=|\varphi_i(x)||\varphi_i(y)|\). One gets \(C=(2(B+2D)\rho_0)^{2/3}\) and \(g=\frac23\log(1/q_0)\).

*3.2, bijection and Jacobian.* For each \(i\) the map \(V\mapsto(E,\xi)\) is injective, because (3.1) gives \(V\) back. The images for different \(i\) are disjoint, because \(i\) is the position of \(E\) in the spectrum. The complement of the image is a null set, because (3.1) is a local diffeomorphism and the exceptional \(V\) form a null set. \(|\det\mathcal J|=\varphi(c)^{-2}\) is correct, also for \(c=1\).

*3.2, transfer operators.* I repeated the integration. From the right there are \(n-y\) factors \(T_0\) and then \(y-c-1\) factors \(T_1\). From the left there are \(c-1\) factors \(T_0\), and the result is evaluated at \(\xi_{c+1}^{-1}\). The remaining weight \(|\xi_{c+1}|^{-1}\) gives the operator \(\mathsf U\). The formula for \(\Xi(E)\) is right.

*3.2, \(\|T_1^2\|<1\).* The proof is complete.
- \(T_1=\mathsf K_E\mathsf U\) with \(\mathsf U\) unitary, so \(\|T_1^2\|=\|\mathsf K_E\mathsf U\mathsf K_E\|\). This norm does not depend on \(E\).
- For a probability density, \(|\hat\rho|<1\) outside \(0\), \(\hat\rho\) is continuous and tends to 0. So \(C_\delta<\infty\) for every bounded density.
- (3.2): \((2\delta/\pi)^{1/2}=0.1784\) for \(\delta=\frac1{20}\). At \(\epsilon=0\) the last inequality would read \(1\le2\cdot0.18^2=0.065\), so a small \(\epsilon(\rho)>0\) gives a contradiction, uniformly in \(E\).

*3.2, punctured boxes.* For \(D=1\) they are two intervals without coupling. Almost surely the spectrum is simple, so each mode lives in one of them, and \(Q_\Lambda=0\) across. The constants do not depend on the length of the interval.

### (c) Section 4

*Pole and coupling.* With \(E=\lambda_j+e\), (2.2) becomes \(v=v_j+\tau_j(e)-c_j/e\), exactly. \(\lambda_j,c_l,v_j,\tau_j\) are functions of \(H'\) alone, so the pole does not depend on \(v\).

*Range and error.* The formula holds for \(|v-v_j|\ge\sigma_1\) and \(c_j\le\sigma_1^2\gamma^2/(40D)\). On \([-e_*,e_*]\) the derivative of the left-hand side of (4.3) differs from \(v_j-v\) by at most \((\frac14+\frac9{20})\sigma_1=\frac7{10}\sigma_1\). At \(\pm e_*\) the left-hand side is in modulus at least \(\frac3{80D}\sigma_1^2\gamma^2\), which is larger than \(\frac1{40D}\sigma_1^2\gamma^2\). The error constant is \(80/9<9\). The cases \(e=0\) and \(c_j=0\) are treated correctly. For every \(v\) in this range \(\lambda_j+e_j(v)\) is indeed an eigenvalue of \(H_v\).

*Why \(V_z\) is in the range.* If \(|V_z-v_j|<\sigma_1\), Lemma 2(iii) gives two eigenvalues of \(H_\Lambda\) at distance at most \(4(\sigma_1+\vartheta)<\gamma\), against (E1). The two trial vectors in the proof of (iii) are orthogonal, and both formulas for \((H_v-\lambda_j)\) applied to them are right.

*Equal or nearly equal poles.* This can happen: \(v_i\approx v_j\) means \(\Phi_z(\tilde\lambda_i)\approx\Phi_z(\tilde\lambda_j)\). For example, for \(D=1\) and \(d=1\)
\[ \Phi_z(E)-\Phi_z(E')=(E-E')\Bigl(1+\sum_{y\sim z}\frac1{(E-V_y)(E'-V_y)}\Bigr), \]
and for all \(E\ne E'\) this vanishes for suitable \(V_{z-1},V_{z+1}\). (E3) excludes a neighbourhood of this set of potentials, and Lemma 1(b) bounds its probability.

*Lemma 3.*
- \(P\) is a polynomial of degree at most \(q=|J|\le m\). No normalisation is needed: the proof uses only one value of \(P\), and \(a_0\) may be 0.
- In \(\mathsf r(v_-)-\mathsf r(v_+)\) the constant \(a_0\) cancels. The term of \(j_0\) is \(2k_{j_0}c_*/\sigma_1\), and all others together are at most \(2c_*/(3\sigma_1)\), because \(\sigma^2=4m\sigma_1^2\). So one of \(|a_0+\mathsf r(v_\pm)|\) is at least \(2c_*/(3\sigma_1)\ge c_*/(2\sigma_1)\).
- Both points \(v_\pm\) have distance at least \(\sigma_1\) from all poles and lie in \(I\). They may lie outside the support of \(\rho\), but this does no harm: only the size of \(P\) at these points is used.
- The factor \((2L_1/\sigma_1)^q\) becomes \(2L_1/\sigma_1\) after the \(q\)-th root, and \(\omega^{1/q}\le\omega^{1/m}\) since \(\omega\le1\).
- Poles inside \(\operatorname{supp}\rho\) are allowed. Their neighbourhoods are cut out by \(\mathcal D_J\), and \(V_z\in\mathcal D_J\), as explained above.

*Separation of the poles, (E3).* The points of \(Y_z\) are not neighbours of each other, so \(V_y\) occurs only in the diagonal entry \(y\) of \(E-V_Y-\Sigma(E)\). Hence \(\mathcal D_E,\mathcal P_E\) have degree at most 1 and \(\mathcal N\) has degree at most 2 in each \(V_y\). \(E,E'\) and \(\Sigma\) do not depend on \(V_Y\) and \(V_z\). At \(V_y=\mathcal L\) one gets \(|\mathcal N|\ge\frac\gamma2-\frac{8D}{\mathcal L}\ge\frac\gamma4\). The exponents give \(CN^{3+3a_1-(A+5+3a_1)}=CN^{-A-2}\).

*The site \(z\).* Each step of the path loses at most the factor \(D_0^{-1}\), since \(|E-V_{y^+}|+(2D-1)\le2B+4D-1\). There are at most \(3d\) steps, and the path stays in \(\Lambda\) because \(R/2\ge4d+3\). All centres \(x_i\), \(i\in S\), have first coordinate at most \(a\), and all points of \(\Lambda_{d+1}(z)\) have first coordinate at least \(a+2d-1\). So (4.9) holds for all \(i\in S\) at once, however far the other centres are and however much the path moves sideways.

*Lower bound for \(c_j\).* It is needed only for one index: \(c_{j(i_1)}\ge\frac9{16}\sigma_1^2\varphi_{i_1}(z)^2\ge\xi\). The other \(c_j\) may be arbitrarily small or 0.

*Lemma 5(b).* I checked the three steps. All smallness conditions in the proof follow from (4.7) with a constant \(C_1(D)\):
- \(N\eta^2\le\frac12\) and \(\|r\|^2\le\frac14\);
- \(2\sqrt D\,\eta<\gamma/4\) and \(2\sqrt D\,\eta\le e_*\);
- \(4(\sigma_1+\vartheta)<\gamma\) and \(\vartheta^2\le\sigma_1^2\gamma^2/(40D)\);
- \(4DN^{1/2}\eta\le\gamma/4\) and \(CN^{1/2}\eta/\gamma^2\le\sigma/2\).

*Event and vectors \(k\).* \(\mathcal A\) is defined without \(k\). The union over \(k'\) has at most \((2N-1)^m\le N^{2m}\) terms. Vectors with sum zero, with one entry, and \(m=2\) are covered, because Lemma 3 uses only that one \(k_{j_0}\) is a nonzero integer.

### (d) The site \(z\) as a function of the potential

This is legitimate, because nothing is conditioned on the choice of \(z\). By Lemma 5 a failure inside \(\mathcal A\) implies that at least one of the events \(F_{z,k'}\) of remark F3 happens, for a \(z\) and a \(k'\) from a fixed finite list.

For a fixed pair \((z,k')\), the first group of properties concerns \((V_y)_{y\ne z}\) only: gaps of \(H'\), size of the \(c_j\), distances of the \(v_j\). Given these variables, \(V_z\) still has density \(\rho\le\rho_0\), and Lemma 3 bounds the measure of the bad set of \(V_z\). The centres \(x_i\), which depend on \(V_z\), are used only in the deterministic Lemma 5. They do not occur in \(F_{z,k'}\). Measurability is clear: all quantities in \(F_{z,k'}\) are continuous where the gaps are positive.

The union bound gives \(N\cdot N^{2m}\cdot48\rho_0L_1^2\sigma_1^{-1}\omega_0^{1/m}\). This is (4.10), with exponent \(1+2m+2a_1+(a_2+1)\).

### (e) Attempts to break Proposition 2

- *Mirror symmetric potentials.* Pairs of modes have exponentially small splitting, and \(k=(1,-1)\) violates the assertion. These potentials violate (E1), and the set where (E1) fails has probability at most \(CN^3\gamma\).
- *Nearly degenerate pairs, two bumps.* If the gap is at least \(\gamma\), the second bump at distance \(d\) has size about \(e^{-gd}/\gamma\). The choice \(a_4=(a_3+A+5)/g\) makes this smaller than \(\eta\). Larger second bumps violate (E4), whose probability is controlled by (LOC) alone.
- *\(D=2\) with a far site.* See "The site \(z\)" above. Tested on boxes with up to 3721 points.
- *Small \(R\).* \(R\ge C_*m^2\log R\) with \(m\ge2\) forces \(R\ge2.7\,C_*\). For smaller \(R\) nothing is claimed.
- *Pigeonhole.* Sums of \(m\) of \(N'\) eigenvalues always give some \(k\) with \(|k|_1\le2m\) and \(|\sum_ik_iE_i|\le Cm(m/N')^m\). This is much larger than \(R^{-C_*m^2}\), so there is no contradiction.
- *Structured potentials.* See Section 5. No violation.

## 4. General points

*Order of the constants.* \(a_1(A)\), then \(a_2(A,D,a_1)\), then \(C_1(D)\) and \(a_3(A,D,a_1,a_2)\), then \(a_4(A,g,a_3)\), then \(a_5(A,B,D,a_1,a_2,a_4)\), then \(C_*\). Nothing is used before it is chosen, and nothing depends on \(m\), \(R\), \(\kappa\), \(k\) or \(p\). The two conditions on \(a_3\) do not involve \(a_4\) or \(a_5\).

*End of Section 4.5.* With \(b=A+4+2a_1+a_2\) one has \((2+b)m\ge2m+b\), so \(\omega_0\le N^{-(2+b)m^2}\) gives \(CN^{-A-2}\). Both estimates for the two parts of \(\omega_0\) are correct. The step from \(N\) to \(R\) uses \(R\le N\le R^{2D}\), which holds for \(R\ge3\).

*Section 1.* The change of \(\kappa\) by the factor \(|\varepsilon|\) is absorbed in \(C_*\), because \(R^{m^2}\ge16\).

*Lemma 4, other parts.* (E1) fails with probability at most \((N+1)CN^2\gamma\), (E2) at most \(4\rho_0\gamma N^3\), (E4) at most \(N^{5/2}C_{\rm loc}e^{-gd}/\eta\), (E5) at most \(2DN^2C_{\rm loc}e^{-g(d-1)}/\eta\). (LOC) is used only for the box \(\Lambda\) and the punctured boxes \(\mathcal B_z'\), as the hypothesis allows.

*Strength of the sentences.* I found no sentence in Sections 0 to 4 that says more than what is proved. This includes the informal text after Proposition 2.

*Use in Sections 5 to 9 (read only for the logic).* Lemma 9(i) uses Proposition 2 with \(A=5D\), \(R\ge\frac L4\ge C_*m^2\log R\) and \(\kappa=e^{-L/4}\le R^{-C_*m^2}\); this is the form in which it is proved. Lemma 9(iii) uses (LOC) for boxes only. I saw no inconsistency.

## 5. Tests (not proof)

Scripts and logs are in the folder `checks/general-audit-a`.

| What | Result |
|---|---|
| Identity behind (2.2), resolvent recursion in 3.1 | exact (symbolic) |
| (2.4) for a symmetric chain and the symmetric square | equality |
| At most one eigenvalue more or less in an interval, 20000 samples | no violation |
| (2.5), second bound, two interval lengths | 0.0645 against 0.405; 0.00138 against 0.0253 |
| Constant in Lemma 1(a), extremal case (Chebyshev polynomials) | at most 3.93, claimed 6 |
| Claim of 3.1 for \(D=2\), \(q_0=0.956\) | ratio to the bound at most 0.71 |
| Jacobian in 3.2 | relative error below \(10^{-9}\) |
| \(\mathbb E\,Q=\int\Xi\), \(n=2\) | 0.93431 (simulation), 0.93432 (integral) |
| \(\mathbb E\,Q=\int\Xi\), \(n=3\) | 0.9140 (simulation), 0.9134 (integral, extrapolated) |
| \(\lVert\mathsf K_E\mathsf U\mathsf K_E\rVert\), uniform density on \([-B,B]\), \(B=0.3;1;3\) | about 0.962; 0.934; 0.767 |
| Lemma 2, 400 random and extreme configurations, 60 digits | no violation |
| Lemma 3, lower bound at \(v_\pm\) in units of \(c_*/\sigma_1\) | at least 0.78, needed 0.5 |
| (E3): formula and degrees for \(D=1\) and \(D=2\) | exact (symbolic) |
| (T1) Lemma 5 step by step, \(D=1\), \(N=661\), \(d=40\), up to 1300 digits: 10 random, 20 structured potentials | no violation |
| (T2) Lemma 5(b), \(\lvert v_j-\Phi_z(\tilde\lambda_j)\rvert\), \(D=1\), \(N=1321\), \(d=80\), 1500 digits: 24 samples | at most \(10^{-22}\) times the bound of the proof |
| (T3) Lemma 5, second implementation, \(D=1\), \(N\) from 2261 to 6421, \(d\) from 140 to 400: 28 samples, all modes of the inner half at once; in 15 samples all hypotheses hold | all conclusions hold, in all 28 samples |
| (T4) Lemma 5, \(D=2\), \(N\) up to 3721, \(B\le60\): path, (a) and (c) for 6 random, 4 structured potentials | no violation |
| (T5) Lemma 5, \(D=2\), \(N=3721\), \(B=10^6\) and \(10^7\), 800 digits, (b) included: 8 samples | no violation |
| Smallest \(\lvert\sum k_iE_i\rvert\) for \(m\le4\), \(D=1,2\), small boxes | distribution function linear near 0, no anomaly |

"Structured" means mirror symmetric, periodic blocks, plateaus or two values, each with a small random perturbation. In (T1), (T2), (T4) and (T5) a nearly degenerate pair was often forced into the combination.

*Which hypotheses hold in these tests.* \(\gamma,\sigma,\eta\) were measured on the sample. (4.7) was tested with \(C_1=1000\); for \(D\le2\) this is large enough for all steps of the proof.

- (T3): the numbers were measured in such a way that (E1) to (E5) hold for the \(z\) of the lemma, so only (4.7) can fail. It holds for 15 samples: 4 random, 4 symmetric, 3 two-level, 3 plateau, 1 with periodic blocks.
- (T1), (T2), (T4), (T5): here \(\eta\) is only the maximum in (4.9) for the modes of the combination, in (T2) and (T5) together with (E5). With this \(\eta\), (4.7) holds for 9 of 30 samples in (T1), for 3 of 8 in (T5), and for none in (T2) and (T4). In (T4) part (b) was therefore not tested.

*Flags in the logs.* In `t4_2_1.log` the box (\(R=5\)) is smaller than (4.6) allows, so \(z\notin\Lambda^0\). In `t8_sym_2.log` and in one line of `t9.log` (symmetric, seed 1) the test of (4.4) is flagged for a mode with \(c_j^2\) below the last digit; with more digits both samples pass (`t8_sym_2_1300digits.log`, `t9_sym_1_3000digits.log`). The lines `transfer = nan` in `t2_section3.log` and the values in `t2c.log` come from first, unsuitable discretisations of the integral in 3.2 for \(n\ge3\); the value above is the extrapolation from `t2f.log`.

## 6. Sources read

- [CGK] arXiv:0804.3202v3 (19 March 2009), Theorem 2.1 and its proof in Section 4: the independent copy.
- [Dam] arXiv:1107.1094v1 (6 July 2011), Section 4.1: change of variables and transfer operators. There \(\|T_1^2\|<1\) is shown by compactness; the direct proof in the note is different and complete.
- [Stolz] arXiv:1104.2317v1 (12 April 2011), Section 6: Hölder step from \(G\) to \(Q\); with \(s=\frac12\) the exponents are \(\frac32\) and \(3\).
- For the paragraph on known results in Section 0: [WZ] arXiv:0805.3520v1, Theorem 1.1; [CSZ] arXiv:2006.04332v2, Section 1 and Theorem 1.2; [MSWZ] arXiv:2612.26818v1, Section 1 and Theorem 1.1; [FKS2] arXiv:0901.4951v2, Section 1; [DGHH] arXiv:2502.02344v1, Section 1. The statements and both quotations in Section 0 agree with these texts.

## 7. Not checked

Sections 5 to 9 line by line; the literature statements of Section 9.3 other than those on the tools of Sections 2 and 3; the paper of Cong, Shi and Wu and the paper of Fishman, Krivolapov and Soffer of 2008, which the note itself quotes only at second hand.
