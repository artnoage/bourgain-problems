*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-EVERY-LAW.md` (Section 5). The findings are corrected in the published version. sha256 of the original report: 1fd5ee4f14a0aa1b102f34f11e35c7e925b340a0d91a49159d7dad1c8d79e43e.*

# Audit of `RESULT-EVERY-LAW.md`: Section 5 (small denominators) and Proposition C

**Object.** `RESULT-EVERY-LAW.md` in its first version, sha256 `322d5b84…cb61e001`. Checked part: Section 5 completely (Lemmas 6, 7, 8, Sections 5.4 to 5.6, Claims 1 and 2, proof of Proposition C, the three remarks after it), and in Section 0 the statement of Proposition C and "The idea of Proposition C".

**Taken as given:** Propositions A and B, Corollary A, Lemmas 1 to 4 (referee A). I checked that they are used with the right hypotheses and constants. Lemma 5 is also given, but I derived it again, because its signs and the definitions of \(u^+,u^0,\mathfrak g\) matter for Claims 1 and 2; it is correct.

**Not checked:** Sections 6 to 9, the notes [G], [M], [O], [R], and the claim that Proposition C is new.

## 1. Verdicts

| Item | Verdict | Remarks |
|---|---|---|
| Lemma 6 (two energies) | VALID | |
| Lemma 7 (products of diagonal matrices) | VALID | wording: E3, E4 |
| Lemma 8 (many energies) | VALID | |
| 5.4 (parameters, typical potentials) | VALID | |
| 5.5, statements (i) to (v) | VALID | |
| 5.6, Claim 1 | VALID | wording: E5 |
| 5.6, Claim 2 | VALID | |
| Proposition C (statement in Section 0, proof in Section 5) | VALID | |
| "The idea of Proposition C" (informal text in Section 0) | VALID | wording: E1, E2 |
| Remarks (1) to (3) after the proof | VALID | |
| **The part as a whole** | **VALID** | given Propositions A, B and Lemmas 1 to 5 |

I found no error and no gap, no constant that is used before it is chosen, and no hidden genericity or smallness assumption. For the step that I consider most critical (Lemma 7) Section 5 below gives a complete second proof by another method; Section 6 gives a second proof of (5.1).

## 2. Findings

All findings are editorial. None of them affects a proof.

**E1.** *Section 0, idea of Proposition C.* "cut the interval at points \(z_1<z_2<\dots<z_J\)". With \(J\) cuts there are only \(J-1\) steps, but the bound \((1-\frac cm)^J\) needs \(J\) steps; the proof uses \(J+1\) cuts. Seriousness: none (informal text). Corrected text: "cut the interval at points \(z_1<z_2<\dots<z_{J+1}\) to the right of \(y_0\)".

**E2.** *Same paragraph*, "with a probability at least \(\frac cm\), whatever happened before". Claim 1 proves this if the eigenvalues of the operator to the left of \(z_j\) have gaps at least \(\gamma\) (event \(\mathcal E_j\)). Corrected text: "whatever happened before, as long as the eigenvalues of the operator on \([b-R,z_j]\) have gaps of at least a fixed power of \(\frac1R\)".

**E3.** *5.2, introduction.* "one can choose \(q-1\) indices \(k\)": they have to be different, otherwise the proportion \(2^{-(q-1)}\) does not follow in this way. This is possible, because there are many \(k\) for every pair. Corrected text: "one can choose \(q-1\) different indices \(k\)". (The sentence is not used in the proof.)

**E4.** *Proof of the second inequality in (5.6).* If \(v\) belongs to both ellipsoids, one also needs \(v\in\mathsf Q\vee\mathsf Q'\), so that the right-hand side is 2. Corrected text: "If \(v\) belongs to both, then \(v\in\mathsf Q\vee\mathsf Q'\), because \(\mathsf Q\le\mathsf Q\vee\mathsf Q'\), and with \(y=\mathsf W^{-1}v\) …".

**E5.** *5.6, "Then \(\mathcal B_j\in\mathfrak F_{j+1}\)".* The reason is not given. One can add: "because \(\psi_\lambda(z_j)^2=P_{[-R,z_j-1]}(\lambda)/P_{[-R,z_j]}'(\lambda)\) (notation of (2.3), derivative with respect to \(e\)) and the ordered eigenvalues are continuous functions of the potential; the same formula gives \(\mathfrak g_\lambda\)".

## 3. Line-by-line check

### 3.1 Lemma 6
- (5.2), (5.3): \(\mathsf R\) is a representation, and the product telescopes to \(P_{k_l}\cdots P_{k_1}\) with increasing \(k_i\). The map \(X\mapsto\mathsf R_b^{-1}X\mathsf R_b\) on the 81-dimensional space has determinant \(\det(\mathsf R_b)^{-9}\det(\mathsf R_b)^{9}=1\), so the constant coefficient in Cayley–Hamilton is \(\pm1\), and one can solve for \(P_k\) with bounded coefficients.
- \(\mathsf J\mathsf F\mathsf J^{-1}=-\mathsf E\), \(\mathsf J\mathsf E\mathsf J^{-1}=-\mathsf F\), \(U_y\mathsf FU_y^{-1}=\mathsf F+y\mathsf H-y^2\mathsf E\); hence \(\ell_1,\ell_2\) as stated, \(\frac12[\ell_0-\ell_2,\ell_1]=\frac12d\mathsf R(y[\mathsf H,\mathsf E],y'[\mathsf H,\mathsf E])=d\mathsf R(y\mathsf E,y'\mathsf E)\), and \((\lambda-\lambda')d\mathsf R(\mathsf E,0)=\frac12[\ell_0-\ell_2,\ell_1]+y'\ell_1\). All correct. The only loss is one factor \(\gamma^{-1}\) for each use of \(d\mathsf R(\cdot,0)\), \(d\mathsf R(0,\cdot)\).
- Step 3: outer tensor product of two irreducible modules, Burnside over \(\mathbb C\), then real span because the operators are real. The substitution "\(P_{-j_i}\) by \(P_k\), \(81(i-1)\le k<81i\)" makes all products ordered; \(h=81\nu_1\). The rank-one operator \(X\) exists by Hahn–Banach.
- Step 4: degree at most 4 in each \(w_j\) is right (2 from \(\zeta\), 2 from \(\zeta'\)); \(\|Q\|_2=0\) implies \(Q=0\) on \((\operatorname{supp}\varrho)^h\) by continuity; Paley–Zygmund gives \(p_2=\frac1{4C'^2}\). So \(h\) is absolute, and \(p_2,c_5,C_8\) depend only on \(\varrho\).

### 3.2 Lemma 7
- (1) \(\mathsf n_{\mathsf Q}\) is the stated convolution; \(\int_s^\infty\mathsf n_{\mathsf Q}=\log\det(1+e^{-s}\mathsf Q)\); \(\partial_i\partial_j\mathsf f=-e^{-2s}\langle\mathsf w_i,(\cdot)^{-1}\mathsf w_j\rangle^2\le0\), and the two increments are compared in the right direction.
- (2) \(\mathsf p(q-1)=1-\frac{q+1}{2q^2}\). In (5.7) the decomposition into three terms is an identity; \(\mathsf p'(\mathsf n'(s))\) is non-decreasing and positive, so the integration by parts gives a nonnegative first term; the second term costs at most \(\frac1q\int(\mathsf n(s-c)-\mathsf n(s))ds=c\).
- (3) \(\mathsf Q_T\in\mathcal Q_g\), both new ellipsoids are in \(\mathcal Q_g\); (5.8) needs \(\mathsf l+\frac12\log2+2n_0\mathsf l\le4n_0\mathsf l\), true for \(n_0,\mathsf l\ge1\). It holds for every fixed \(k\in\mathsf K_{g+1}\).
- (4) \(\int_0^1\frac{e^y}{(1+e^y)^2}dy=0.2310…\ge\frac15\); at most \(2q-1\) intervals, the short ones contribute at most \(2q(2q-1)\).
- (5) The Lagrange product is the projection \(\mathsf E_i\), also if some \(k(j)\) coincide. \(\|\mathsf Q^{-1/2}\mathsf E_i\mathsf Q^{1/2}\|^2=\mathsf Q_{ii}(\mathsf Q^{-1})_{ii}\). \(k\) depends on \(\mathsf Q\), not on \(T\). The \(\rho_i\) are the eigenvalues of \(\mathsf M\mathsf M^T\) and do not depend on \(T\). \(\ell_T\ge\frac{\mathsf L_1}q-4q\mathsf l\) needs \(\mathsf l+1\le q\mathsf l\), true for \(q\ge2\). The last step needs \(\mathsf L_1\ge1600q^3n_0\mathsf l\); we have \(20000m^4n_0\mathsf l\).
- (6) Correct; \(s_->-\mathsf L_0\) holds because \(\mathsf L_0=8m\mathsf L_1\).
- (7) \(n\frac{\mathsf L_1}{400q^3\mathsf L_0}=(m/q)^3\ge1\). The bound of \(\mathsf F(\mathsf Q)\) is correct (I obtain \((1-\frac1{2q})\mathsf L_0+\frac74h_n+\log2q+1.04\)). \(\mathsf L_1+3h_n+2\log2q+2\le2\mathsf L_1\). The final value is \(1-\frac1{2q}+\frac1{4m}\le1-\frac1{4q}\).

### 3.3 Lemma 8
- *Resampling.* For every fixed \(S\), \(w^S\) has the law of \(w\); \(\tilde S\) is independent of \((w,w')\); this gives (5.10). The event \(\mathcal G\) and the numbers \(\vartheta_{ik},b_i,Z_i\) depend only on \((w,w')\), so Lemma 7 is used for fixed \((w,w')\in\mathcal G\), with \(\tilde S\) as the only randomness.
- (5.11), (5.12): Wronskians, correct with signs.
- *Hypotheses of Lemma 1.* Lemma 1(c) needs \(\delta\ge M_0^{-n}\): \(\delta_0=N^{-\mathsf a_0}\ge M_0^{-d}\) since \(d\ge\mathsf a_0\log N\) and \(\log M_0>1\), and the last interval has \(G-y\ge\mathsf a_0\log N\) points. In (G3) one needs \(\delta=M_0\delta_0\), as stated. In (G2) to (G4) the two vectors are always independent, or one of them is fixed (\(\mathbf c_i\)).
- (G6): \(\mathcal D_k\in\mathfrak A_{k+1}\), \(\mathbb P(\mathcal D_k'|\mathfrak A_k)\ge c_0p_2\); \(\|f\|\ge d_0^2\delta_0^4M_0^{-4}\); \(\frac{m^2}2\cdot3200m^4\cdot\frac{c_0}{12800m^6}=\frac{c_0}8\). Altogether \(\mathbb P(\mathcal G)\ge c_0-\frac{c_0}8-CmrN^{-2}\ge\frac{c_0}2\), because \(mr\le Cm^6\) and \(N\ge C_{11}m^3\).
- Step 4: the formula for \(T\) is \(\det T=1\) written out; the induction for \(\mathsf h_k\) is correct; (5.14), (5.15) with \((1-x)^{-2}-1\le3x\) for \(x\le\frac1{12}\).
- Steps 5, 6: the error \(m\frac{3\varepsilon_1}{\delta_0}\Theta_*^r\) is at most half of the main term \(\frac12e^{-\mathsf L_0/2}\) by (5.9). (5.9) can be satisfied, because \(r\log\frac{2M_0}{\delta_0}\), \(r\log\Theta_*\), \(\mathsf L_0\) are \(O(m^5\log(2m)\log N)\) and do not contain \(d\). The lower bound of \(|b_{i_0}|\) is correct. \(c_{10}=\frac{c_0}{16}\).

### 3.4 Sections 5.4 to 5.6
- *Order of choice:* \(\mathsf a_1,\gamma\to C_{11}(\mathsf a_1)\to\mathsf a_2,\mathsf a_3\to\mathsf a_4,G,\eta\to J\to C_*\). No circularity. (5.17) and (5.18) can be satisfied: the exponents \(\mathsf a_2,\mathsf a_3\) are \(O(m^{10})\), and \(\eta=e^{-g_2G}\) with \(G=\mathsf a_4m^{10}\log N\).
- *Typical potentials.* (T1) to (T3) are counted over all \(y_0\) and \(j\): the sum is at most \(CN^{-A-2}\).
- (i) to (v): all constants are correct (for example \(2(\eta+\frac{2\eta}\gamma)\le\frac{6\eta}\gamma\le\frac\gamma8\); \(\operatorname{dist}(E,\sigma(H_{\Lambda_j^+}))\ge\frac{3\gamma}4\)). In (iii), \(\varphi(z_{j+1})=-\varphi(z_j)\langle\delta_{z_{j+1}},(H_{\Lambda_j^+}-E)^{-1}\delta_{z_j+1}\rangle\), and each \(\chi_l\) is small at one of the two end points.
- *Claim 1.* Conditionally on \(\mathfrak F_j\) everything in (5.19) except \(u^+_\lambda,u^0_\lambda\) is fixed, \(|\mathfrak g_\lambda|\le\frac1\gamma\), \(\max|\beta_\lambda|\ge\omega>0\). Lemma 8 applies with \(\mathsf a=\mathsf a_1\).
- *Claim 2.* The three terms are each at most \(N^{-\mathsf a_2-1}\omega_j\): \(\kappa\) by (iv) and (5.18), \(\frac{2m}\gamma\omega_{j+1}\) by (iii), \(\frac{8m}{\gamma^3}\omega_j^2\) by (i) and (5.17).
- *End.* \(\mathbb P(\bigcap\mathcal B_j)\le(1-\frac{c_{10}}m)^J\le N^{-A-2m-3}\), and \(N(2N+1)^m\le N^{2m+1}\).
- *Reduction to \(\varepsilon=1\):* the combination is multiplied by \(\varepsilon\); this is absorbed in \(C_*\).

## 4. Answers to the special questions

**(a) Lemma 7.** Derived again completely, see 3.2, and proved a second time in Section 5. Coefficients \(b_i\) of very different size are covered (every unit vector \(b\) is allowed, the slab ellipsoid in (7) treats them all). For complex \(b\) apply the lemma to the real or the imaginary part (a factor \(\frac1{\sqrt2}\)); in Lemma 8 all \(b_i\) are real. Equal rows are excluded by the hypothesis; without it the lemma is false (\(b=(1,-1)/\sqrt2\)), and (G6) is exactly what excludes them. \(q=1\) is trivial and treated separately. I could not break the lemma by examples or by programs.

**(b) Lemma 8.** See 3.3. The proportion \(\frac1{4q}\) comes only from Lemma 7, the factor \(\frac12\) from the choice between \(S\) and \(S\cup\{r+1\}\), and \(\frac{c_0}2\) from \(\mathcal G\); so \(c_{10}\) depends only on \(\varrho\). The exponent \(C_{11}m^{10}\) comes from \(M_0^{2y}\) with \(y=(r+1)(d+1)=O(m^9(\log2m)^2\log N)\).

**(c) Parameters.** \(\mathsf a_1,\gamma,C_{11},\mathsf a_2,\mathsf a_3,\mathsf a_4,G,\eta,J,C_*\) depend on \(A\); \(c_{10}\) does not. \(R\ge C_*m^{13}\) is used to put \(J+1=O(m^2\log N)\) blocks of length \(G=O(m^{10}\log N)\) between \(y_0\) and \(R\), and to make \(N\) large.

**(d) From cut to cut.** Close eigenvalues of one operator are excluded by (T1). All centres in \(\operatorname{supp}k\) are at most \(y_0\), so their distance from every cut is at least \(G\). Other eigenvectors may have their centre near a cut; they enter only through \(|\mathfrak g_\lambda|\le\frac1\gamma\). Several \(k_i\) near \(y_0\), or \(\psi_\lambda(z_j)^2\) of very different size, need no special treatment, because Lemma 8 allows all \(\beta\). Injectivity of \(k\mapsto\mathbf k^{(1)}\) is not needed: the union bound runs over all fixed pairs \((y_0,\mathbf k^{(1)})\).

**(e) Conditioning.** \(\mathcal B_j\) depends only on \((V_x)_{x\le z_{j+1}}\). The combination \(\mathbf k^{(j)}\) is defined from the left part only, not from \(E_i,x_i\), which depend on the whole potential. Claim 1 would be meaningless otherwise; the text does this correctly. The union costs \(N^{2m+1}\), the gain is \(N^{-A-2m-3}\).

**(f) Use of \(|x_i-b|\le\frac R2\).** Only \(x_i\le b+\frac R2\) is used, and only once: \(z_{J+1}\le R-2\). Combinations with \(\sum k_i=0\) are not special (the energy is never shifted in the proof). For a single \(k_i\ne0\) the claim \(|E_i|\ge\kappa\) is proved by the same argument with \(q=1\), for every distribution, including the symmetric Bernoulli distribution; it is weaker than Lemma 4 at \(e=0\). The energy 0 is not exceptional, because \(q_0\) in (1.4) does not depend on the energy. An exact eigenvalue 0 has positive but exponentially small probability (Section 7).

**(g)** Section 7.

**Other attempts to break the proof.** (1) Long constant stretches of a Bernoulli potential: they have length \(O(\log R)\), and exact relations between the eigenvalues of the isolated stretch are destroyed by its surroundings; to keep a combination below \(\exp(-Cm^{12}(\log R)^2)\) all \(J\) blocks would have to cooperate, which is what the proof excludes. (2) \(w_{\mathsf x_k}=w'_{\mathsf x_k}\) with positive probability (Bernoulli): then \(\vartheta_{ik}=1\) for all \(i\); this is allowed, (G6) needs one good \(k\) per group. (3) A denominator \(u^0+\mathfrak gu^+=0\) with positive probability: \(X=\infty\) counts as "not small", and in Claim 2 Lemma 5 shows that it does not occur. (4) \(\mathfrak g\) large: \(\mathfrak m=1/(\mathfrak g+u^0/u^+)\) has a spread of order \(\mathfrak g^{-2}\); this is the factor \(N^{2\mathsf a}\) in Step 6.

## 5. Second derivation of the critical step (Lemma 7)

This proof does not use the submodularity in (5.6), the function \(\mathsf p\), the functional \(\mathsf F\), (5.7), (5.8) or step (4). It takes from the text only the projection argument in step (5), the simple estimate in step (6) and the ellipsoid in step (7). The powers of \(m\) are worse.

**Lemma 7\*.** *Let \(1\le q\le m\), \(m\ge2\), \(n_0\ge1\), \(\mathsf l\ge1\), \(n=82000\,m^7\), \(r=nn_0\), and let \(\vartheta_{ik}\), \(S\) be as in Lemma 7, with this \(n\). Put \(\mathsf L_1=328000\,m^7n_0\mathsf l\) and \(\mathsf L_0=24m\mathsf L_1\). Then \(\mathbb P(|\sum_ib_i\prod_{k\in S}\vartheta_{ik}|\ge\frac12e^{-\mathsf L_0/2})\ge\frac1{2q}\) for every unit vector \(b\).*

*Proof.* For \(q=1\) the sum is at least \(e^{-r\mathsf l}\) and \(r\mathsf l=\frac14\mathsf L_1\). Let \(q\ge2\). Use \(\Theta_T,\mathsf v_g\), \(h_g=2gn_0\mathsf l\), \(\mathcal Q_g\), \(\mathsf H\) and "\(v\in\mathsf Q\)" as in the text; \(h_n=\frac12\mathsf L_1\). Let \(\pi_g(\mathsf Q)=\mathbb P(\mathsf v_g\in\mathsf Q)\) and \(M(\mathsf Q)=\log\det\mathsf Q+q\mathsf L_0\). On \(\mathcal Q_g\) we have \(M\ge0\).

*1. Two ellipsoids.* For \(\mathsf Q_1,\mathsf Q_2\in\mathcal Q\) let \(\mathsf A_+=\mathsf Q_1+\mathsf Q_2\) and \(\mathsf A_-=2(\mathsf Q_1^{-1}+\mathsf Q_2^{-1})^{-1}\). Then \(1_{v\in\mathsf Q_1}+1_{v\in\mathsf Q_2}\le1_{v\in\mathsf A_+}+1_{v\in\mathsf A_-}\): we have \(\mathsf Q_1,\mathsf Q_2\le\mathsf A_+\), and if \(v\) is in both, \(\langle v,\mathsf A_-^{-1}v\rangle=\frac12(\langle v,\mathsf Q_1^{-1}v\rangle+\langle v,\mathsf Q_2^{-1}v\rangle)\le1\). Since \(\mathsf Q_1^{-1}+\mathsf Q_2^{-1}=\mathsf Q_1^{-1}(\mathsf Q_1+\mathsf Q_2)\mathsf Q_2^{-1}\),
\[ \det\mathsf A_+\det\mathsf A_-=2^q\det\mathsf Q_1\det\mathsf Q_2,\qquad\frac{\det\mathsf A_+}{\det\mathsf A_-}=\prod_i\frac{(1+\rho_i)^2}{2\rho_i}, \]
where \(\rho_i\) are the eigenvalues of \(\mathsf Q_1^{-1}\mathsf Q_2\). Every factor is at least 2 and at least \(\frac1{2\rho_i}\).

*2. One group.* Let \(\mathsf Q\in\mathcal Q_{g+1}\), \(k\in\mathsf K_{g+1}\). For \(T\subset\mathsf K_{g+1}\setminus\{k\}\) let \(\mathsf A^T_\pm\) be formed with \(\mathsf Q_1=\mathsf Q_T\), \(\mathsf Q_2=\mathsf Q_{T\cup\{k\}}\), \(\mathsf Q_T=\Theta_T^{-1}\mathsf Q\Theta_T^{-1}\). Then \(\mathsf A_\pm^T\in\mathcal Q_g\), \(\|\mathsf A_\pm^T\|\le2e^{2n_0\mathsf l}\|\mathsf Q\|\), and by 1
\[ \pi_{g+1}(\mathsf Q)\le\text{mean over }T\text{ of }\tfrac12\bigl(\pi_g(\mathsf A_+^T)+\pi_g(\mathsf A_-^T)\bigr),\qquad\Bigl|\tfrac12\bigl(M(\mathsf A_+^T)+M(\mathsf A_-^T)\bigr)-M(\mathsf Q)\Bigr|\le e_0:=2qn_0\mathsf l, \]
because the difference is \(\frac q2\log2-2\log\det\Theta_T-\log\det\Theta_k\), at most \(\frac q2\log2+2q(n_0-1)\mathsf l+q\mathsf l\).

*3. If \(\log\mathsf H(\mathsf Q)\ge\mathsf L_1\)*, the projection argument of step (5) of the text gives \(k\in\mathsf K_{g+1}\) such that for all \(T\) the smallest \(\rho_i\) is at most \(e^{-2\mathsf s}\), \(\mathsf s=\frac{\mathsf L_1}{2q}-\mathsf l-1\ge\frac{\mathsf L_1}{4q}\). By 1, \(\frac12(M(\mathsf A_+^T)-M(\mathsf A_-^T))\ge\frac12\log(2^{q-1}\cdot\frac12e^{2\mathsf s})\ge\mathsf s\).

*4. If \(\log\mathsf H(\mathsf Q)<\mathsf L_1\) and \(\mathsf Q\in\mathcal Q_g\)*, then \(\pi_g(\mathsf Q)=0\), or all \(\mathsf Q_{ii}\ge e^{-h_g}\), \(\operatorname{tr}\mathsf Q^{-1}\le qe^{\mathsf L_1+h_g}\) and so \(M(\mathsf Q)\ge M_*:=q(\mathsf L_0-\mathsf L_1-h_n-\log q)\).

*5. A random process.* Start with \(\mathsf Q^{(0)}=e^{h_n-\mathsf L_0}bb^T+2qe^{h_n}(1-bb^T)\in\mathcal Q_n\). Let \(\mathsf Q^{(t)}\in\mathcal Q_{n-t}\) be given. If \(t=n\) or \(\log\mathsf H(\mathsf Q^{(t)})<\mathsf L_1\), stop, \(\tau=t\). Otherwise take \(k\) from 3, a random \(T\) and a random sign, and let \(\mathsf Q^{(t+1)}=\mathsf A_\pm^T\in\mathcal Q_{n-t-1}\). By 2 and 4
\[ \pi_n(\mathsf Q^{(0)})\le\mathbb E\,\pi_{n-\tau}(\mathsf Q^{(\tau)})\le\mathbb P(\tau=n)+\mathbb P(M(\mathsf Q^{(\tau)})\ge M_*). \]
Let \(M_t=M(\mathsf Q^{(t)})\). We have \(\|\mathsf Q^{(t)}\|\le2^ne^{h_n}\cdot2qe^{h_n}\) and \(n\log2\le h_n\), so \(0\le M_t\le K:=q(\mathsf L_0+3h_n+\log2q)\). By 2 and 3, before the process stops, \(\mathbb E[M_{t+1}|\text{past}]\le M_t+e_0\) and \(\mathbb E[M_{t+1}^2|\text{past}]\ge M_t^2-2Ke_0+\mathsf s^2\). Hence
\[ \mathbb EM_\tau\le M_0+ne_0=M_0+qh_n,\qquad n\,\mathbb P(\tau=n)\,(\mathsf s^2-2Ke_0)\le K^2. \]

*6. Numbers.* \(K\le1.05\,q\mathsf L_0=25.2\,qm\mathsf L_1\). \(2Ke_0\le\frac12\mathsf s^2\), because \(\mathsf L_1\ge3226\,mq^4n_0\mathsf l\). So \(\mathbb P(\tau=n)\le\frac{(25.2\,qm\mathsf L_1)^2\cdot32q^2}{n\mathsf L_1^2}\le\frac{20322\,m^2q^4}n\le\frac1{4q}\). Moreover \(M_0=(q-1)\mathsf L_0+qh_n+(q-1)\log2q\), and by Markov's inequality
\[ \mathbb P(M_\tau\ge M_*)\le\frac{(q-1)\mathsf L_0+2qh_n+(q-1)\log2q}{q(\mathsf L_0-\mathsf L_1-h_n-\log q)}\le\Bigl(1-\frac1q\Bigr)\Bigl(1+\frac{3.6}{23.2\,m}\Bigr)\le1-\frac1q+\frac1{4q}. \]
So \(\mathbb P(\mathsf v_n\in\mathsf Q^{(0)})\le1-\frac1{2q}\), and \(\mathsf v_n\notin\mathsf Q^{(0)}\) implies \(|\langle b,\mathsf v_n\rangle|>\frac12e^{-\mathsf L_0/2}\) as in step (7) of the text. \(\square\)

*Consequence.* With Lemma 7\* in place of Lemma 7 the rest of Section 5 works, if only the parameters are changed: in Lemma 8 \(n_0=\lceil\frac1{p_3}\log\frac{328000m^9}{c_0}\rceil\) and \(N\ge C_{11}m^5\); then \(d=O(m^8\log(2m)\log N)\), \(y=O(m^{16}\log N)\), \(G=O(m^{16}\log N)\), \((J+1)G=O(m^{18}(\log N)^2)\). This proves Proposition C with \(R\ge C_*m^{19}\) and \(\kappa\le\exp(-C_*m^{18}(\log R)^2)\). So Proposition C, up to the powers of \(m\), does not depend on the argument with \(\mathsf p\) and \(\mathsf F\).

## 6. Second derivation of (5.1) (the algebraic part of Lemma 6)

For \(p=(\zeta,\zeta')\) let \(\delta_p\in\mathcal P^*\), \(\delta_p(f)=f(p)\), and let \(T_v\) be the linear map of \(\mathcal P^*\) with \(T_v\delta_{(\zeta,\zeta')}=\delta_{(A_\lambda(v)^T\zeta,A_{\lambda'}(v)^T\zeta')}\). Let \(W_h\) be the span of the functionals \(f\mapsto f(A_\lambda(w)^T\xi,A_{\lambda'}(w)^T\xi')\), \(w\in\{a,b\}^h\). Then \(W_{h+1}=T_aW_h+T_bW_h\), so \(\dim W_h\) does not decrease; it is at least 1.

*If \(\lambda\ne\lambda'\) and \(\dim W_h=\dim W_{h+1}=\dim W_{h+2}=\dim W_{h+3}\), then \(W_{h+1}=\mathcal P^*\).* Indeed, then \(W_{l+1}=T_aW_l=T_bW_l\) for \(l=h,h+1,h+2\). So \(u=T_aT_b^{-1}\) maps \(W_{h+1}\), \(W_{h+2}=T_bW_{h+1}\) and \(W_{h+3}=T_b^2W_{h+1}\) onto themselves, and \(W_{h+1}\) is invariant under \(u\), \(T_b^{-1}uT_b\), \(T_b^{-2}uT_b^2\). With \(A_\lambda(b)^T=\mathsf J^{-1}e^{y\mathsf F}\), \(y=\lambda-b\), \(y'=\lambda'-b\), these are the exponentials of \((a-b)\) times
\[ D(\mathsf E,\mathsf E),\qquad-D(\mathsf F,\mathsf F),\qquad D(\mathsf E+y\mathsf H-y^2\mathsf F,\ \mathsf E+y'\mathsf H-y'^2\mathsf F), \]
where \(D\) is the representation of \(\mathfrak{sl}_2\oplus\mathfrak{sl}_2\) on \(\mathcal P^*\). These operators are nilpotent, so \(W_{h+1}\) is invariant under them (logarithm of a unipotent operator), hence under \(\frac12[\,\cdot\,,\cdot\,]\) of (third minus first) with \(D(\mathsf F,\mathsf F)\), which is \(-D(y\mathsf F,y'\mathsf F)\). As \(y\ne y'\), it is invariant under \(D(\mathsf F,0)\), \(D(0,\mathsf F)\), and by commutators with \(D(\mathsf E,\mathsf E)\) under the whole Lie algebra. \(\mathcal P^*\) is irreducible, so \(W_{h+1}=\mathcal P^*\).

So the dimension grows at least once in three steps until it is 9, and \(W_{24}=\mathcal P^*\) for all \(\lambda\ne\lambda'\) and all \(\xi,\xi'\ne0\). The Gram determinant of the \(2^{24}\) functionals is a polynomial in \((\lambda,\lambda',\xi,\xi')\), nonnegative, and on the compact set \(\mathsf I^2\times(S^1)^2\) it vanishes at most for \(\lambda=\lambda'\). By Łojasiewicz's inequality it is at least \(c|\lambda-\lambda'|^C\), and so is the smallest eigenvalue of the Gram matrix, because the others are bounded. This gives (5.1) with \(h=24\), without Burnside's theorem and without ordered products. (In exact tests \(h=4\) or \(5\) is always enough.)

## 7. Numerical tests

They are not proofs. All programs and outputs are in `checks/every-law-audit-b`.

- **Lemma 6** (`lemma6.py`, `lemma6_dims.py`). Exact rational arithmetic: (5.2), (5.3), \(\ell_1,\ell_2\) and all commutators are right; the products of at most four of the six operators span all 81 dimensions. \(W_h=\mathcal P^*\) for \(h=4\) (20988 cases) or \(h=5\) (1188 cases) in 22176 exact cases, including \(\lambda-b\in\{0,\pm1,\pm2\}\), \(\lambda'=-\lambda\), \(\xi=\xi'\in\{e_1,e_2\}\); for \(\lambda=\lambda'\), \(\xi=\xi'\) the dimension stays at 5. The smallest singular value behaves like \(\gamma^2\) for \(\gamma=10^{-1},…,10^{-6}\).
- **Lemma 7** (`lemma7_ineq.py`, `submod.py`, `constants.py`, `lemma7_brute.py`). No violation of (5.6), (5.7) and steps (4) to (7) in 400 random cases (\(q\le5\), eigenvalues \(e^{\pm60}\)); 4500 tests of the submodularity with 150 digits, no violation. All numerical inequalities between the constants of the proof and of Section 5 above: 350460 checks for \(2\le q\le m\le60\) in rational arithmetic, no failure. Largest proportion of exact zeros of \(\sum_ib_i\prod_{k\in S}\vartheta_{ik}\) over all \(b\) and many integer \(\vartheta\): \(q=3\): \(\frac34\) for \(n=2,3\), \(\frac58\) for \(n=4,5\), \(\frac{35}{64}\) for \(n=6\); \(q=4\): \(\frac78\) for \(n=3,4\), \(\frac{25}{32}\) for \(n=5\). The random walk bound of the "idea of the proof" (\(\frac34,\frac{11}{16},\frac{43}{64}\) and \(\frac78,\frac{13}{16}\)) is attained for small \(n\) and never exceeded.
- **Second derivation of Lemma 7** (`second.py`). Items 1 to 3 in 250 random cases with 120 digits, and the inequality for \(\pi_n\) in item 5 by complete enumeration in 60 small cases (\(n\le8\)): no violation.
- **Lemma 8** (`lemma8_test.py`, `lemma8_conc.py`). Bernoulli letters \(\{1,-1\},\{0,1\},\{2,-2\},\{0,3\}\), \(q\le4\), \(r\le5\), 1200 digits, also energies at distance \(10^{-6}\) and \(10^{-10}\): (5.11), (5.12) hold up to rounding; the errors in (5.14), (5.15) are at most \(10^{-7}\) times the stated bounds; the lower bound of Step 6 holds. For adversarial \(\beta,\mathcal L\) (hyperplanes through sample points, finite differences at close energies) the proportion of small \(|X|\) is far below \(1-\frac cm\) (at most 0.032 at the scale \(10^{-12}\omega\)).
- **Condition (G6) and Lemma 7 together** (`g6.py`). The same Bernoulli letters, segments of 60 sites. For energies at distance \(10^{-2},10^{-4},10^{-6}\) the inequality \(|\vartheta_{ik}-\vartheta_{jk}|\ge10^{-2}|\lambda_i-\lambda_j|\) holds for 49 to 52 per cent of the sites \(k\), that is, for almost all sites with \(w_{\mathsf x_k}\ne w'_{\mathsf x_k}\). For random energies and for the special pairs \(\{0,1\}\), \(\{\pm\frac12\}\), \(\{\pm1\}\) the inequality \(|\vartheta_{ik}-\vartheta_{jk}|\ge10^{-2}\) holds for 48 to 53 per cent. For 14 sites, random energies and adversarial \(b\) (orthogonal to \(q-1\) of the \(2^{14}\) vectors) the largest proportion of sums below \(10^{-6}\max|b_i|\) is \(0.09\), \(0.38\), \(0.75\) for \(q=2,3,4\), always less than \(1-\frac1{4q}\).
- **5.5 and Claim 2** (`cuts.py`). 12 Bernoulli samples, \(n\) between 320 and 460, 3 to 5 cuts, 420 digits: (i), (iii), (iv), (v), Lemma 5(a)(b)(c) and \(|F_{j+1}-X_j|\le\frac{8m}{\gamma^3}\omega_j^2\) hold with large margins; \(|X_j-F_\infty|/\omega_j\) lies between \(10^{-33}\) and \(10^{-8}\).
- **Smallest combinations** (`combos.py`). Four Bernoulli laws, \(m=2\) (\(n\le321\)), \(m=4\) (\(n\le161\)), \(m=6\) (\(n\le61\)). The median of \(\min|\sum k_iE_i|\) is between \(n^{-0.7m}\) and \(n^{-1.35m}\); for \(\pm1\): \(10^{-5.2}\) (\(m=2,n=321\)), \(10^{-7.9}\) (\(m=4,n=161\)), \(10^{-9.1}\) (\(m=6,n=61\)). This is far above the bound of Proposition C.
- **Exact zeros** (`zero_energy.py`, `pairs.py`). For \(V\in\{0,1\}\) the number 0 is an eigenvalue with probability 0.12, 0.062, 0.021, 0.0085, 0.0036, 0.0016, 0.0008 for \(n=20,40,80,120,160,200,240\). Both \(E\) and \(-E\ne0\) are eigenvalues with probability 0.017 (\(n=20\)), 0.002 (\(n=40\)), 1 of 6000 samples (\(n=80,81\)). So no such statement can hold for short intervals. The observed decay is exponential (about \(e^{-0.02n}\) for \(\{0,1\}\)), in agreement with Lemma 1.

## 8. Quoted theorems

Cayley–Hamilton, Burnside, Hahn–Banach, Paley–Zygmund, simultaneous diagonalisation of two positive definite forms, resolvent identity: all are used with their hypotheses satisfied. No theorem from the research literature is used in Section 5.
