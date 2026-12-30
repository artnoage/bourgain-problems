*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `ADDENDUM-NLS-RAPID-DECAY.md`, Sections 1 to 3. The findings F1 to F7, F9 and F10 are carried out in the published version (F10 together with F1 of `AUDIT-NLS-RAPID-DECAY-B.md`, which concerns the same place). F8 is a remark on letters with several meanings; nothing was renamed. The programs are in `checks/nls-rapid-decay-audit-a`. sha256 of the original report: 7bcb7583df4e629288584864f474bfb88ffd7e2e859de66fbaf0ad38ac808f3a.*

# Audit A of `ADDENDUM-NLS-RAPID-DECAY.md`: Sections 1 to 3

30 December 2026. Object: the audited version of `ADDENDUM-NLS-RAPID-DECAY.md`, called B2 below, 84834 bytes, sha256 `dd26299accf3147aad73afa2c92ee9649894767111541edb4849bbad3ad0ce15` (checked). The companions [B] = `NOTE-NLS-RANDOM-POTENTIAL.md`, [B′] = `ADDENDUM-NLS-RANDOM-POTENTIAL.md` and [C] = `NOTE-WAVE-RANDOM-POTENTIAL.md` have the hashes which are given in the header of the audited version; "v3" of [B′] and "v10", "v11" of [C] are versions of these texts before publication. Line numbers refer to the audited version.

## 1. Result

**I found no gap and no error in Sections 1 to 3. The part as a whole is VALID WITH MINOR FIXES.** The fixes concern the wording only. No statement, constant, exponent or proof has to be changed.

| Item | Verdict |
|---|---|
| Theorem of Section 1, with the changes in (ii), (iv), (vi) (given Proposition 5 and Lemma 6, which are a subject of `AUDIT-NLS-RAPID-DECAY-B.md`) | VALID (precision F5) |
| (ND) in the cases (F), (S) and for small potentials; Examples 1 to 4; comparison with [C], Theorem 4 | VALID |
| Corollaries 1 and 2 of [B] with the changes | VALID |
| Section 2.1: (4), (5), (6), and the claim that no lower bound for \(\kappa_i\) is used in their proofs | VALID |
| Proposition 1 | VALID |
| Section 3.1: (17) to (20), properties of \(c_n,\mathsf d_n,\mathsf b_n,\beta_{n,j},g_n\) | VALID |
| Lemma 2 | VALID |
| Theorem 2 | VALID (precision F2) |
| Lemma 3 (a), (b), (c) | VALID |
| Section 3.4: one level, transition, measure, torus, (d) | VALID |
| Remark after Lemma 2 (line 184) and comment after Lemma 3 (line 254) | VALID WITH MINOR FIXES (F4, F1) |
| **Sections 1 to 3 as a whole** | **VALID WITH MINOR FIXES** |

Method: several passes by hand, the last ones with [C] v11 (Sections 4.1 to 4.9, 5.1, B.2), [B′] v3 (Sections 1 to 4) and [B] (Theorem 1, Lemmas 2.1, 2.2, Sections 6, 7) next to the text; own second derivations of five steps (Section 5 below); attempts to break the statements (Section 7) and numerical tests (Section 9). I did not look for reports of other readers.

## 2. Findings

All of them are minor. F1 and F4 are the only places where a sentence, taken literally, is not right; both are comments, and nothing depends on them.

**F1. Section 3.3, comment after Lemma 3 (line 254).** The text says that the number of the divisors in a class "is bounded by a power of the energy", and that "classes with a large energy have to be postponed, and this is the reason for the second factor in the weight \(g_n\)".

* The number is bounded by \(|e_1|+1\le|e(c)|+J_n^2|c_{\rm low}|+1\), not by a power of the energy. Example: \(J_n=5\), \(c_{\rm low}=-6\mathbf e_4\), \(\sum_{j>J_n}l_j=0\), \(e_1=96\). The energy is \(0\), and the class contains \(-6\mathbf e_4+\mathbf e_{14}-\mathbf e_{10}\) and \(-6\mathbf e_4+\mathbf e_{25}-\mathbf e_{23}\).
* The postponement is not necessary. If \(0<|c_{\rm low}|\le K_n\), then (22) gives \(|l\cdot\omega|\ge|e(c)|-2C_0(K_n+2)\) on all of \(B_n\). With \(E_n=2^{0.055m_n}\) in place of \(2^{m_n/20}\) this is \(\ge1\) for \(|e(c)|>E_n\). Then these classes satisfy (a) and can be counted as good, (c) holds as before (\(2^{0.055m_n}+2^{0.052m_n}\le2^{0.06m_n}\)), \(S_3\) is empty, and \(g_n(l)=\exp(s\,\mathsf b_n\bar{\mathsf H}(e(l)))\) is sufficient. The proof as written is correct; only the comment claims a necessity which does not exist. (The same seems to apply to \(g_n\) in Section 6.3, which is not my part.)

Suggested text: "Here a class \(c\) contains at most \(|e(c)|+J_n^2|c_{\rm low}|+1\) divisors. The classes with \(0<|c_{\rm low}|\le K_n\), \(|e(c)|>E_n\) are postponed for convenience, and the second factor in \(g_n\) serves only this purpose. (With a slightly larger \(E_n\) they have no small divisors, because \(|l\cdot\omega|\ge|e(c)|-2C_0(K_n+2)\).)"

**F2. Theorem 2 (line 194).** "There is \(m_*\) with the following property": the theorem does not say on what \(m_*\) depends. Line 142 says it for the phrase "\(m_0\) large", but the uniformity in \(N\) is essential for Sections 4 and 5 and should be in the theorem. Suggested: "There is \(m_*\), which depends only on \(C_0,\mathsf h,a\) and \(\theta'\) or \(\sigma'\), in particular not on \(N,\Lambda',\Lambda_*,(\tau_i),(I_j)\) and \(H_0\), with the following property." (\(c_0\) is needed only for (20), i.e. for the verification of (21).) The proof gives this.

**F3. Section 2.1, sources of (4) to (6) (line 52).** (4) in the form with the sum over all derivatives and with \(2J_*\le C_0\) is not in the Lemmas 1 to 3 of [B′] but in the paragraph after the proof of Lemma 3. (6) for the present potentials, with the derivatives with respect to \(v_i'\), is [B], Lemma 2.2, together with the last sentence of [B′], Lemma 2. Suggested: "From [B′], Lemmas 1–3 and the paragraph after the proof of Lemma 3, and from [B], Lemma 2.2 (which holds here by [B′], Lemma 2), we take …"

**F4. Remark after Lemma 2 (line 184).** "This lemma is the place where the condition \(\theta<2\) is used." It is used also in the second inequality of (19), as line 158 says, and through it in Section 4. Suggested: "the essential place".

**F5. Section 1, sign of \(\psi_j\).** The assertions (iv) and (vi) depend on the signs of the \(\psi_j\). The Theorem does not fix them; "Notation" does it for \(\psi_j^{(N)}\) and Section 5 for \(\psi_j\) (\(\psi_j'(0)>0\)). [B] in its corrected version uses another choice, \(\int_0^\pi\psi_j\sin jx\,dx>0\), which may contradict it for large potentials: for \(V=-400\cdot\mathbf 1_{(3\pi/4,\pi)}\) and \(\psi_j'(0)>0\) this integral is \(0.334,-0.236,0.100,0.046,-0.185,\dots\) for \(j=1,2,3,4,5\). Suggested: add after the definition of \(\psi_j(V)\) "with the sign fixed by \(\psi_j'(0)>0\)". Nothing false is claimed: a change of signs replaces \(\theta_j\) by \(\theta_j+\pi\) and \(\Xi\) by \(S\Xi S\) with a diagonal matrix \(S\) of signs, so the Theorem holds for every choice.

**F6. Sections 3.2 to 3.4.** The types \(R\), \(Q\) of monomials are used in 3.4 but defined only in [C], Section 4.5. Suggested, after (H2): "As in [C], \(J_n\) is a real number, and \(e_\mu\), \(\mu=(l,m)\ne(0,0)\), is of type \(R\) at level \(n\) if \(|m|\le1\) and \(a_n(\mu)\le2\), of type \(Q\) otherwise. We may assume that \(R_0\) and \(Q_0\) are the parts of type \(R\) and \(Q\) at level \(0\); then (H2) holds with \(\epsilon_0=2\cdot2^{-m_0/100}\)."

**F7. Header.** The final versions should be quoted: v3 of [B′] (47599 bytes, sha256 `3122c6a4a58a609483a22c6d3ea6fa6919913c7cc89907b431b4e008314e729c`) and v11 of [C] (211877 bytes, sha256 `633eb8f6d2df85fdd166db544d9936a83df88d84d6b16008b5e77f150618f640`). No number of a lemma, theorem, section or formula changes.

**F8. Letters.** \(e\) (energy, vector in (5) and (H1), \(\mathbf e_j\), \(e_\mu\), \(e_1\), Euler's number), \(\varepsilon\) ((5), Proposition 1, \(1+\varepsilon=\theta/\theta'\)), \(\sigma,\mu,\eta,\theta,a,A\) have several meanings. I found no place where this leads to an error.

**F9. Introduction (line 9), optional.** "a little faster than the Fourier coefficients of the potential": \(V_1\) is only bounded, so this refers to the lower bound for \(\kappa_i\), as line 450 says correctly.

**F10. Interface with Section 4.1 (line 290), optional.** The equality \((\mathcal N+P)\circ\Xi=\mathcal N+P'\) of Proposition 1 holds on the polydisc \(|q_j|,|\bar q_j|\le Rj^{-3/2}\), and Section 4.1 passes to \(H_0\) without a word on the domain. The final version of [C] (v11, Section 5.1) has added a sentence at this place; the same is useful here: "(This identity is used only near the torus of Theorem 2. There \(|q_j|,|\bar q_j|\le C_4j^{-3/2}<Rj^{-3/2}\) by Proposition 5(b), so these points belong to the domain of \(\Xi\).)"

## 3. Results of the check, in five groups of questions

**(a) Section 1.** The hypotheses are sufficient in all cases which are claimed. Only lower bounds for \(\kappa_i\) and \(\sum(\kappa_i+\kappa_i')<\infty\) are used. In Example 1 \(V_v\) is holomorphic in \(|\mathrm{Im}\,x|<\frac a2\), because \(|\cos2ix|\le e^{2i|\mathrm{Im}\,x|}\), and every \(\theta\in(1,2)\) is possible. The \(I_j\) enter only through (3). The exponents \(\frac17,\frac1{15},\frac1{100}\) follow from (29), (30). The changes to Theorem 1 of [B] are complete (4.1 below).

**(b) Section 2.1.** Used are [B′], Lemmas 1, 2, 3 and the paragraph after Lemma 3, and [B], Lemma 2.2. I went through these proofs. They use the summability (compactness of the set of potentials), \(\kappa_i>0\) (each \(v_i\) is a parameter) and (ND), and nowhere a lower bound for \(\kappa_i\) or \(\kappa_i'\). All derivatives with respect to \(v_i\) and \(v_i'\) are contained in \(\|\cdot\|_*\) in (4), (5), (6), (8); for \(\xi\) only the supremum over \(v\) is claimed in (9), and only this is used.

**(c) Section 2.2.** The flow exists and is unique as a flow of formal series, degree by degree; (14) gives the convergence. Only \(0\le t\le1\) is used and no limit \(t\to\infty\). The energy enters through \(|D_\gamma|\ge\frac12|e(\gamma)|\) for fast \(\gamma\) and \(|e(\gamma)|<2C_0|\gamma|\) for slow \(\gamma\); the weight \(e^{t|e|/4}\) is compatible with brackets because \(e(\gamma)=e(\gamma')+e(\gamma'')\). Proposition 1 does not contain \(\mathsf h\). The conditions on \(\mathsf h\) which are used later are: \(\mathsf h\) is increasing, (17) (strict subadditivity of \(\mathsf H=\mathsf h(\sqrt\cdot)\)), (19) and (20). \(\theta<2\) is needed for (17) and for the second half of (19); for \(\theta=2\) one has \(\eta=0\). Second derivations: D1 and D2 below. D1 shows that the weighted norm does not increase for any \(t\ge0\).

**(d) Section 3.** The loss \(1/\kappa_i\) with \(i>J_n\) does not occur at all; see the table in Section 6. The finite number of divisors in a class is used only in the union bound of Lemma 3(c). (The count \(J_{n+1}+1\) of the subclasses for \(a\le2\) needs only that \(l\) is determined by \(c\) and its smallest high index, as in [C].) The constants are chosen without a circle (4.6).

**(e) Numerics.** See Section 9. All tests agree with the text.

## 4. Verification line by line

### 4.1 Section 1

* (ND), (F), (S) are identical with [B′], Theorem A. (F) and (S) follow from [B′], Lemma 1; I recomputed its identity \(\int_0^\pi\psi_j^2(\psi_m\chi)'dx=\frac12\delta_{jm}\). The case of small potentials is [B′], Section 6, Remark 1 with [B], Lemma 2.1(a): \(\|E(V)\|\le\frac14\), so \(1+E^{\mathsf T}\) is injective on \(\ell^1\).
* Exponents: \(\frac1{1000}+\frac1{30}+\frac1{100}<\frac1{22}\), so (29) gives \(2^{-m_0}\le C|\mu|^{22s}\), \(s=\frac1{1000}\). Hence \(2^{-8m_0}\le C|\mu|^{0.176}\) (claimed \(\frac17\)), \(2^{-m_0/(300s)}\le C|\mu|^{0.0733}\) (claimed \(\frac1{15}\)), \(2^{-m_0/2}\le C|\mu|^{0.011}\) (claimed \(\frac1{100}\)). (31) costs at most \(|\mu|\), and the upper limit of the sets \(\mathcal G_N\) keeps the bound.
* Theorem 1 of [B]: (i), (iii), (v) do not change (\(|\mathbf q_j|\le Cj^{-7/2}\) gives \(H^2\)). (ii), (iv), (vi) change as stated, also the second estimate in (iv), because \(\sum_j(|\mu|^{1/15}I_j^{1/2}+|\mu|j^{-3/2})\le C|\mu|^{1/15}\). \(|\xi_j|\le C|\mu|j^{-3/2}\) is (9). \(R_1=\frac12e^{-1}r_0\ge4C_4\ge4\), and \(R_1\) depends on \(\mathsf h,\mathfrak r\) only.
* \(\Xi\) depends on \(V,\mu,g\) and, through \(C_0\) in the definition of "fast", on the data; it does not depend on \((I_j)\), \(\rho\) or \(\mathfrak r\) (these determine only the domain and the bounds).
* Corollary 1: with \(A_i=i^{-200}\) the exceptional sets have the measures \(Ci^{-2}\); the scaling \(u=A^{1/2}w\) gives \(\tilde g(s)=\sum_pA^{p-2}g_ps^p\) with coefficients \(\le1\). Corollary 2: \(I_j^a=a_je^{-2\mathfrak r\mathsf h(j)}\) satisfies (3), and \(\Xi,m_0\), the boxes, \(n_i,\gamma_i\) do not depend on \(a\).
* Example 4: \(\mathsf h(j)-(\log j)^\sigma\to0\) for \(j\to\infty\), so it is bounded.

### 4.2 Section 2.1

* (4): \(|\lambda_j-j^2|\le b_*\) by the min–max principle; \(\partial_{v_i}\lambda_j=\sum_{a,b}U_{aj}U_{bj}\partial_{v_i}W_{ab}\) with \(\sum_i(|\partial_{v_i}W_{ab}|+|\partial_{v_i'}W_{ab}|)\le2\) and numbers \(\partial W_{ab}\) which do not depend on \(v\). The gaps are bounded from below by compactness.
* (5) is [B′], Lemma 3 with \(V=V^{(N)}_{v^*}\). Checked: uniform tails of the rows of \(E\) and \(B'\); the lower bound (5) of [B′] by compactness and (ND); Hahn–Banach; the residual is at most \(C_0\mathsf t(J_*)\) for \(j\le J_*\) and \(C_0C\log(J_*+1)/J_*\) for \(j>J_*\). \(C_0\) is fixed before \(J_*\) and enlarged afterwards with \(J_*,\delta_0\) fixed, which is allowed.
* (6) is the norm (3.1) of [B] with \(M=3\). Its proof uses only the bounds for \(\|U_{aj}\|_*\), which are true for large potentials and for the derivatives in \(v_i'\) by [B′], Lemma 2.

### 4.3 Proposition 1

* \(\{\mathcal N,q^\gamma\}=-\mathrm iD_\gamma q^\gamma\), \(\{\mathcal N,F\}=-\sum_{\rm fast}|D_\gamma|P_\gamma q^\gamma\), so (11). \(F\) is real because \(D_{\bar\gamma}=-D_\gamma\).
* (12): with \(|\gamma|-2\ge\frac12|\gamma|\) the exponent is at most \(-(\frac12C_0+3)\tau|\gamma|\) for slow \(\gamma\) and \(-3\tau|\gamma|-\frac14\tau|e(\gamma)|\) for fast \(\gamma\). So (12) holds even with \(e^{-3\tau|\gamma|}\).
* (13): Duhamel, \(w_\gamma(0)=\rho^{|\gamma|-2}\), \(w_\gamma\le w_{\gamma'}w_{\gamma''}\), coefficient of the bracket \(\le d_ld_l\).
* Summation: \(\Pi(\gamma)^{-3/2}=\Pi(\gamma')^{-3/2}\Pi(\gamma'')^{-3/2}l^3\); \(1/|\gamma|\le1/|\gamma'|\) compensates \(\sum_ld_l(\gamma')=|\gamma'|\). So \(u_r\le\varepsilon+2u_{r-2}^2\), and \(\varepsilon+8\varepsilon^2\le2\varepsilon\) for \(\varepsilon\le\frac18\). This gives (8) and (14).
* (15): the powers of \(k\) are \(k^{-3}k^{3/2}\). Contraction: \(|q_j+\eta_j|_R\le2Rj^{-3/2}=\frac2er_0j^{-3/2}\), and \(\max_{r\ge4}r(2/e)^{r-2}<3\). So \(\varepsilon_1\) is absolute.
* \(\frac{dx}{d\tau}=-X_F(x)\) and \(\frac d{d\tau}[(\mathcal N+P(\tau))(x(\tau))]=0\) have the right signs. The differentiation term by term is allowed, because \(N\) is finite and \(x(\tau)\) stays in the polydisc with the radii \(\frac2er_0j^{-3/2}\), in which the series for \(P\) and \(\dot P\) converge absolutely.
* No constant depends on \(N\). \(A\) depends on \(C_0\); \(\varepsilon_1\) does not.

### 4.4 Section 3.1 and Lemma 2

* (17) in (G): \((x+y)^p-x^p\) with \(p=\frac\theta2<1\) decreases in \(x\), at \(x=y\) it is \((2^p-1)y^p\). In (L): \(y\mathsf H'(y)\le\frac12\sigma(\log u)^{\sigma-1}\le\frac14\mathsf H(y)\) because of \(\log u\ge2\sigma\). (18) by induction. (19): \(x\mathsf h'(x)\to\infty\) needs \(\sigma>1\) in (L).
* (20): \(ac_2\le\frac18\) and \(e^{-1/8}\ge2^{-1/4}\); \(c_2\le10^{-4}<\frac{\log2}{1000}\) gives \(J_n\le2^{m_n/1000}\) also for \(\sigma'=1\).
* \(\mathsf d_n\le Cm_n^{-\varepsilon}\), so \(\mathsf b_n\le Cm_n^{-\varepsilon}\). \(c_n\) is a homomorphism, \(c_{n+1}\) determines \(c_n\), \(g_n\) is submultiplicative.
* Lemma 2: for \(d_k(\mu)\ge2\) it is clear. For \(d_k(\mu)=1\) one has \(k^2\le|e(l)|+\sum_{j\ne k}|l_j|j^2\), \(q\ge1\), and (18). At least \(a_n(\mu)-1\) of the other modes are high and at most one of them is \(x_1\), so at least \(a_n(\mu)-2\) contribute \(\eta\,\mathsf h(J_n)\).

### 4.5 Lemma 3

* \(\mathcal L_n(0)=\emptyset\) is right. \(\sum_i\sup|\partial_{v_i}D_l|\le(C_0+\frac18)(|c_{\rm low}|+2)\).
* (a): for \(c_{\rm low}=0\) \(|D_l|\ge J_n-4C_0\). Otherwise (24): \(2C_0(K_n+2)2^{-4m_n}\le\frac1{12}2^{-3.9m_n}\) for \(m_0\) large. The norm is at most \((\frac{12}{11}+\frac16)\chi_n^{-1}\).
* (b): the derivative along \(e\) is at least \(\frac34|c_{\rm low}|-\frac12\ge\frac14|c_{\rm low}|\). The entrance faces belong to \(i\in\Lambda_*\) or to \(i\le J_n\), \(l_i\ne0\); both have \(h_{n,i}\ge\frac122^{-m_n}\), by (21) also when \(\kappa_i\) is tiny. The sum is at most \(8C_0(1+C_0)2^{m_n}\chi\).
* (c): \(|e_1|\le2^{0.05m_n}+2^{0.052m_n}\le2^{0.06m_n}\), at most \(|e_1|+1\) vectors, and \((2^{0.06m_n}+1)\,32C_0^2\,2^{-2.9m_n}\le2^{-2m_n}\).

### 4.6 Theorem 2 and Section 3.4

* One level: Lemmas 4.1 to 4.5 of [C] hold for every homomorphism \(c\), every submultiplicative \(g\) with \(g(0)=1\), \(\beta_j\ge1\), \(\varkappa_k\ge1\), so also here. The homological equation, the majorants \(\hat y_i,\hat e_i,\hat b\) and (4.13) to (4.15) use of the small divisors only Lemma 3(a) and the symmetry of the set of bad classes. The hypothesis \(\|[\![G]\!]\|_g<\infty\), which v11 adds to Lemma 4.5, is satisfied for \(T^{(i)}\) and \(Y_i\).
* (25): \((2\epsilon_n)^{1/s}=4^{1000}2^{-10m_n}\le2^{-9m_n}\), and the derivatives lose \(2^{m_{n+1}}\). (22) is preserved because \(\sum_n2^{-5m_n}\le\frac1{8C_0}\).
* Transition: the quotient of the weights is as stated; for \(a\ge3\) it is at most \(2^{-(a-2)m_n/5}\). Number of subclasses \((3J_{n+1})^a\), and \(J_{n+1}+1\) for \(a\le2\); \(J_{n+1}\le2^{0.004m_n}\). So \(\Theta_a\le2^{0.005m_n}\) for \(a\le2\), \(\sum_{a\ge3}\Theta_a\le2^{-0.18m_n}\), and (4.17) holds.
* \(S_2\) and \(S_3\) are superexponentially small in \(m_n\). \(\mathbb E(S_1|\mathfrak F_n)\le2^{-2m_n}\|\hat b\|\), because \(\hat b\) is a function of the box \(B_n(v)\) and does not depend on the choice of the bad classes. Markov's inequality gives \(2^{(0.105+0.04-2)m_n}\) up to a constant, far below \(2^{-0.7m_n}\).
* Torus: \(\beta_{n,k}^2\le e^{\mathsf b_n\bar{\mathsf H}(e(l))}\prod_j\beta_{n,j}^{d_j(\mu)}\) is \(\Delta\ge0\), so Lemma 4.8 holds with \(\Gamma_n=1\). (c): \(2\cdot2^{-9m_0}\le2^{-8m_0}\). (d): Lemma 3(b) on the boxes of \(G_{n-1}\) gives \(32C_0^2\,2^{-m_n}\le2^{-0.9m_n}\).
* Order of the constants: data \(\to C_0,J_*,\delta_0\); \((\mathsf h,a,\theta')\to\eta,c_2,J_n,\mathsf d_n,\mathsf b_n\); \((\mathsf h,\mathfrak r)\to r_*,C_4,C_5\to r_0\to R,R_1\); then \(\rho=e^Ar_0\), \(C(\rho)\) in (6), \(C_2\); then the lower bound for \(m_0\), which depends also on \(\mathfrak r,c_0,\delta_0\) and on the sequences \((\kappa_i),(\kappa_i')\), in particular on their values for \(i\le J_*\); then \(\mu_0\) by (29). There is no circle, and nothing depends on \(N\) or on \((I_j)\).

## 5. Second derivations

**D1. (8) by a differential inequality.** Fix \(r\). Let \(\varphi_\gamma(t)=w_\gamma(t)\|P_\gamma(t)\|_*\), \(y_k=k^3\sum_{|\gamma|\le r}d_k(\gamma)\varphi_\gamma\Pi(\gamma)^{-3/2}\), \(Z_k\) the same sum with the additional factor \(|\gamma|\), \(Y=\max_ky_k\). Duhamel's formula on \([t,t+h]\), \(h\to0\), and (12) with the factor \(e^{-3\tau|\gamma|}\) give for the upper right derivative
\[ D^+\varphi_\gamma\le-3|\gamma|\varphi_\gamma+\sum_l\sum_{\gamma',\gamma''}d_l(\gamma')d_l(\gamma'')\varphi_{\gamma'}\varphi_{\gamma''},\qquad D^+y_k\le-(3-2Y)Z_k\le-4(3-2Y)y_k . \]
So for \(\varepsilon<\frac32\) all \(y_k\) are nonincreasing for all \(t\ge0\), and \(y_k(t)\le e^{-4(3-2\varepsilon)t}\varepsilon\). For \(r\to\infty\), \(t=1\) this is (8) with \(\varepsilon e^{-4(3-2\varepsilon)}\) in place of \(2\varepsilon\).

**D2. (9) without a contraction.** Let \(f'=\{f,F(t)\}\), \(f(0)=q_k\). Then \(f(\tau)\circ x(\tau)\) is constant, so \(f(1)=q_k\circ\Xi\). With \(R(t)=r_0e^{-t}\) let \(N_k=\sum_\gamma\sup|f_\gamma|R(t)^{|\gamma|}\Pi(\gamma)^{-3/2}\) and \(M_k\) the same sum with the factor \(|\gamma|\). By (14) the bracket contributes at most \(2\varepsilon M_k\), so \(D^+N_k\le-(1-2\varepsilon)M_k\), \(\int_0^1M_kdt\le r_0k^{-3/2}/(1-2\varepsilon)\) and
\[ |\xi_k|_R\le\int_0^12\varepsilon M_kdt\le\frac{2\varepsilon}{1-2\varepsilon}\,r_0k^{-3/2}\le2\rho\,\varepsilon\,k^{-3/2}. \]

**D3. (18) by concavity.** \(\mathsf H\) is increasing and concave with \(\mathsf H(2y)\le(2-\eta)\mathsf H(y)\) for \(y\ge1\). Hence
\[ \mathsf H\Bigl(\sum x_i\Bigr)-\mathsf H(x_1)\le\sum_{i\ge2}[\mathsf H(x_1+x_i)-\mathsf H(x_1)]\le\sum_{i\ge2}[\mathsf H(2x_i)-\mathsf H(x_i)]\le(1-\eta)\sum_{i\ge2}\mathsf H(x_i). \]

**D4. Lemma 3(b) by disjoint translates.** Let \(\mathsf A=\{v\in B_n:|D_l|\le\chi\}\) and \(t_0>8\chi/|c_{\rm low}|\). \(D_l\) increases along \(e\) with a slope \(\ge\frac14|c_{\rm low}|\) and \(B_n\) is convex, so the sets \(\mathsf A+kt_0e\), \(0\le k<K\), are disjoint. They lie in a box with the half-sides \(h_{n,i}+\frac12(K-1)t_0|e_i|\). With \(\Sigma=\sum_i|e_i|/(2h_{n,i})\le C_02^{m_n}(|c_{\rm low}|+C_0)\) this gives \(\mathbb P(\mathsf A)\le K^{-1}e^{(K-1)t_0\Sigma}\). For \(K=1+\lfloor1/(t_0\Sigma)\rfloor\) the result is \(\mathbb P(\mathsf A)\le16\mathrm e\,C_0^2\,2^{m_n}\chi\), which is (b) up to the factor \(\mathrm e\). No parametrisation of the boundary is used.

**D5. The measure without \(S_3\).** This is the second item of F1.

## 6. The measure estimate for every type of \(l\) at level \(n\)

The list is complete: the first two rows are the type \(Q\), the others the type \(R\) (\(|m|\le1\), \(a_n(\mu)\le2\)). \(a_n(\mu)\) is the number of factors in modes \(>J_n\) ("high").

| Type of \(\mu=(l,m)\) | Treatment | Parameters used, loss and gain |
|---|---|---|
| \(\lvert m\rvert\ge2\), any \(l\) | not divided at this level | none; gain \(2^{-m_n/10}\) from the change of the scale |
| \(\lvert m\rvert\le1\), \(a_n(\mu)\ge3\); any \(e(l)\), also \(0\) | not divided at this level | none; gain \(2^{-(a-2)m_n/5}\) by Lemma 2, against \((3J_{n+1})^a\) and \(2^{m_n/10}\) |
| \(l=0\), \(\lvert m\rvert=1\) | added to the frequencies, (25) | none |
| \(l\ne0\), \(l_{\rm low}=0\) (one or two high entries) | divided | none: \(\lvert l\cdot\omega\rvert\ge J_n-4C_0\) |
| \(0<\lvert l_{\rm low}\rvert\le K_n\), \(\lvert e(l)\rvert\le E_n\); this includes \(l\) supported in low modes and \(e(l)=0\) | divided, or postponed if the class is bad | only \(v_i\) with \(i\le J_n\), \(l_i\ne0\), and the parameters in \(\Lambda_*\); loss \(2^{m_n}\) because \(\kappa_i\ge2^{-m_n/2}\) for \(i\le J_n\), against \(\chi_n=2^{-3.9m_n}\) |
| \(\lvert l_{\rm low}\rvert>K_n\) | postponed | none; factor \(e^{-s\delta_nK_n}\) |
| \(0<\lvert l_{\rm low}\rvert\le K_n\), \(\lvert e(l)\rvert>E_n\) | postponed (not necessary, F1) | none; factor \(e^{-s2^{-n-7}E_n}\) |

* A parameter \(v_i\) with \(i>J_n\) is never used at level \(n\), so its tiny range does no harm. The term waits until \(J_{n'}\ge i\); then \(\kappa_i\ge2^{-m_{n'}/2}\). The waiting is paid by the weights, and this is where \(\mathsf h(J_n)/m_n\to\infty\) (i.e. \(\theta>\theta'\)) and \(\eta>0\) (i.e. \(\theta<2\)) are needed.
* Example for \(e=0\): \(l=\mathbf e_5-\mathbf e_4-\mathbf e_3\). For \(J_n<3\) it has three high entries and is not divided. For \(J_n\ge3\) it has \(l_{\rm low}\ne0\), and its divisor, whose integer part vanishes, is moved by \(v_3\) (and \(v_4,v_5\)) and the parameters in \(\Lambda_*\).
* \(e(l)=0\) with \(l_{\rm low}=0\) does not occur for admissible \(l\).
* Tiny \(\kappa_i\), \(\kappa_i'\) with \(i\le J_*\) only make the lower bound for \(m_0\) larger. This is why \(\mu_0\) depends on the sequences.

## 7. Attempts to break the statements

* *\(\theta\ge2\) in Lemma 2.* It fails for \(\theta>2\) at \(5^2=3^2+4^2\), and there is no gain (\(\Delta=0\), \(\eta=0\)) for \(\theta=2\). For \(\theta<2\) and \(\theta'<\theta\) arbitrarily close to these limits \(\eta\) and \(\varepsilon\) are small but fixed; only \(m_0\) grows.
* *A smaller \(A\) in Proposition 1.* In the majorant system the norm grows for \(A\le0.5\), so the slow terms do need the factor \(e^{-At}\). For \(A=2C_0+6\) there is a large margin.
* *Fast terms whose sign changes with \(v\).* Impossible by (7).
* *Resonances with \(e(l)=0\).* See Section 6. An admissible \(l\) with \(e(l)=0\) has \(l_{\rm low}\ne0\).
* *Two divisors in one class at energy \(0\).* They exist (F1); Lemma 3(c) counts them correctly.
* *Tiny \(\kappa_i\) or \(\kappa_i'\) in low modes, \(\kappa_i'=0\) for some \(i\).* Only \(m_0\) and \(\mu_0\) are affected; for \(i\in\Lambda'\), \(i>J_*\), no lower bound is needed.
* *Large negative potentials.* Negative eigenvalues do no harm in Sections 2 and 3; the signs of the eigenfunctions do matter (F5).
* *(5) with small \(J_*\).* In the two examples it is false for \(J_*\le16\) and \(J_*\le32\), respectively, and true for the larger values which were tested. So \(J_*\) has to be large, as in the text.
* *\(N\to\infty\).* No constant of Sections 2 and 3 depends on \(N\). The only sum in which this has to be watched is (6); there the proof gives it, and the tests agree (Section 9).

## 8. Quotations

By script: [C] v10 and v11 have the same formula tags (76), the same labels of lemmas, propositions, theorems and corollaries, and the same headings (52). The same is true for [B′] in the quoted version and v3 (10 tags, 7 headings). The differences of Section 4 of [C] between v10 and v11 are two precisions (Lemma 4.5: \(G\) with finite norm; the domain \(\mathcal D_\sigma\)) and the explicit choice \(\sigma''=\sigma'-\delta_n\) for \(S_1,S_2\); they agree with the use in B2. Section 5.1 has a new sentence on the domain of \(\Xi\) (F10). Sections 3, B.2 and Appendix C are identical in both versions.

| Place in B2 | Quoted | Result |
|---|---|---|
| (ND), (F), (S), small potentials | [B′], Theorem A, Lemma 1, Section 6 Remark 1 | exact |
| Theorem of Section 1 | [B], Theorem 1 (ii), (iv), (vi), Lemma 6.1, Corollaries 1, 2 | exact; sign convention: F5 |
| \(\theta<1\) for the wave equation | [C], Theorem 4 | exact |
| (4), (5), (6) | [B′], Lemmas 1–3; [B], Lemma 2.2 | right; source to be completed: F3 |
| Proposition 1 | [C], Proposition 3.1 | right; the proof in B2 is complete |
| Section 3, numbers, norms, boxes | [C], Sections 4.1–4.4, (4.1), (4.6), Lemmas 4.1–4.5 | exact, hypotheses satisfied |
| (H1) | (H1′) in [B′], Section 4, with \(\lvert\omega_j^{(0)}-j^2\rvert\le C_0\) added | consistent |
| Section 3.4 | [C], Sections 4.6–4.9, (4.10), (4.15)–(4.17), (4.20), Lemmas 4.6(a), 4.7, 4.8 | exact, hypotheses satisfied; types \(R,Q\): F6 |
| Weights | [C], Appendix B.2 | same structure with \(\mathsf H\), \(e(l)\) in place of \(\mathsf h\), \(p(l)\), and the second factor in \(g_n\) |

## 9. Numerical tests

The programs and their logs are in `checks/nls-rapid-decay-audit-a`. All runs were repeated from scratch at the end. This is evidence, not proof.

| Test | Result |
|---|---|
| Flow (11) for the NLS with random potentials, \(N=3\) (degree \(\le8\), \(\le10\)) and \(N=4\) (degree \(\le8\)), with all derivatives in \(v_i,v_i'\) | \((\mathcal N+P)\circ\Xi-(\mathcal N+P(1))\) has the order 10.01, 11.98, 10.02 in the amplitude (expected 10, 12, 10); symplectic defect \(\le6\cdot10^{-9}\); \(P(t)\) real; (8), (9), (14) hold; every \(y_k(t)\) is nonincreasing as in D1 |
| Majorant system with all 2919 monomials, \(\varepsilon\) up to 1.5 | \(\max_tY(t)/Y(0)=1.000000\); with \(A=0.5\) it is 1.13, with \(A=0\) it is 14.5, so the test has content |
| (17), Lemma 2: 9 cases, \(\theta\) up to 1.99, \(\sigma\) from 1.05, \(2\cdot10^5\) monomials each | \(\min\Delta=0\) (attained), \(\min\Delta/(\eta(a-2)\mathsf h(J_n))=1.24\). For \(\theta=2.2\) Lemma 2 fails (\(5^2=3^2+4^2\): \(\Delta/\mathsf h(5)=-0.063\)); for \(\theta=2\) \(\Delta=0\) there |
| \(\lvert\mathcal L_n(c)\rvert\), number of subclasses, quotient of the weights (enumeration) | bounds of the text hold; the formula for the quotient is exact to \(6\cdot10^{-16}\) |
| Transition estimate and Lemma 4.8 with \(\Gamma_n=1\), norms (4.6) from the definition | hold in all cases |
| (5) for two random analytic potentials (\(\|E\|\) up to 4), \(J_*=2,4,\dots,128\) | residual 0.70, 0.58, 0.27, 0.13, 0.062, 0.031, 0.015 and 2.1, 2.6, 1.3, 0.50, 0.20, 0.094, 0.044: true for large \(J_*\), false for small \(J_*\) |
| Lemma 3(b), Monte Carlo, 400 vectors \(l\) | \(\mathbb P/(2^{m_n}\chi)\le1.22\) (bound \(16C_0^2\)) |
| (6), cubic term, \(N\le40\) with derivatives (three potentials); \(V=0\) up to \(N=3200\) | the growth with \(N\) dies out; for \(V=0\) the values 8.9, 10.3, 11.7, 12.3, 12.5 (\(N=40,\dots,3200\)) fit \(13.0-28N^{-1/2}\) for \(N\ge100\) |
| Forcing of the mode \(n=3,\dots,6\) divided by \(n^2I_n\), before and after the flow | before: 0.0066, 0.043, 0.32, 2.3; after: 0.0066, 0.0013, 0.0009, 0.0006. This is the purpose of Section 2 |
| F1 (large energy, energy 0), F5 (signs, 30 digits) | confirmed |

## 10. Not checked

* Sections 4 to 7, the subject of `AUDIT-NLS-RAPID-DECAY-B.md`. I read them for what they take from my part: (4) to (9), (17) to (20), Lemma 3, Theorem 2, the count \(J_{n+1}+1\) and the transition estimate are used there as they are proved. I rederived the exponents (29), (30) and the order of the constants. I also went through the proofs of Lemma 4, Proposition 5 and Lemma 6 once and found nothing wrong; this does not replace the other audit. I did not check Section 6.
* [B], [B′], [C] beyond the places which are used here.
* Treschev's paper. The proof of Proposition 1 in B2 is self-contained.
