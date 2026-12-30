*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-EVERY-LAW.md` (Sections 1 to 4 and 5.1, and the linear results in Sections 0, 9.2 and 9.3). The findings are corrected in the published version. sha256 of the original report: 59ad9f53a59b697b1ad86b7ef689bdbfaa669ad86a1ab30d518ccad938634a41.*

# Audit of `RESULT-EVERY-LAW.md`: the linear part (Sections 1 to 4 and 5.1)

**Object.** `RESULT-EVERY-LAW.md` in its first version, 161299 bytes, sha256 `322d5b844118580d14bf047ea760697aed3c00204fed90b5a66aeb06cb61e001` (checked).
**My part.** Lemmas 1 to 6, Propositions A and B, Corollary A, and the statements about the linear results in Sections 0, 9.2 and 9.3; also whether the statements of my part are used later exactly as they are proved.
**Date.** 30 December 2026. I read the whole text once and my part six times line by line. I have not looked at reports of other readers.

## 1. Result

**The part as a whole is VALID.** I found no error and no gap. In particular:

- Lemma 1(a) is true for *every* nonconstant law, for all real energies with the same number \(q_0<1\), without any moment. The norm of the averaged two-step operator really does not depend on the energy.
- The rate \(g\) in Proposition A(b) depends on the law only through \(q_0\), and \(q_0\) is Lipschitz continuous in the total variation. This is what Section 6 needs.
- Propositions A and B hold with the probabilities that are claimed, for Bernoulli laws and for every other nonconstant law with compact support.
- Lemma 5 is exact, with the claimed error term. Lemma 6 is true with a power of \(\gamma\), also for laws with two atoms and at special energies.
- Everything from my part is used later as it is proved.

There are two places where a half-sentence would help the reader (F1, F2). They are not needed for the correctness.

## 2. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 1(a) (contraction \(q_0<1\), every law, every energy) | VALID |
| Lemma 1(b) (large deviations) | VALID |
| Lemma 1(c) (angles) | VALID |
| Lemma 2(a), (b), (c), (d) (regular boxes) | VALID |
| Lemma 3 (two disjoint boxes) | VALID |
| Proposition A(a), (b) | VALID |
| Corollary A | VALID |
| Lemma 4 (Wegner type) | VALID |
| Proposition B (level spacing) | VALID |
| Lemma 5 (growth of the interval) | VALID |
| Lemma 6 (two energies) | VALID |
| Section 0, "The linear results" (Propositions A, B, reduction to \(\varepsilon=1\)) | VALID |
| Sections 9.2 and 9.3, linear results | VALID (the numbers of the theorems of [CKM] checked only at second hand) |
| **My part as a whole** | **VALID** |

## 3. Findings

None of them affects the truth of a statement or the completeness of a proof in a serious way. All are cosmetic.

**F1. Section 1, proof of Lemma 1(a), definition of \(\mathsf Q_e\) and \(\mathsf M\).** It is not said why the averages of the operators \(\pi(\cdot)\) exist. *Suggested addition* after "So \(\pi(G)\) is unitary": "and \(s\mapsto\pi(U_s)f\) is continuous for every \(f\in L^2(S^1)\) (this is clear for continuous \(f\), and these are dense), so the averages below are well defined."

**F2. Section 3, Case 1, "Moreover \(\|\varphi|_Q\|\ge\frac12\)".** No reason is given. It is immediate. *Suggested addition:* "(outside of \(Q\) we have \(|\varphi|\le e^{-g_2(w+1)}\le N^{-g_2C_6/3}\le N^{-8/3}\) by Corollary A, at not more than \(N\) points)". Here \(g_2C_6\ge4(a'+1)\ge8\) is used.

**F3. Section 1, after Lemma 1, "the constants \(c_1,c_4,C_1\) do not have this property".** What is shown is that the constants *obtained in the proof* depend on \(\varrho\) also in other ways (through \(B\) and \(n_1\)). That no better choice exists is neither proved nor used. *Possible wording:* "the proof gives constants \(c_1,c_4,C_1\) that depend on \(\varrho\) also in other ways."

**F4. Section 9.3, credit for Lemma 1(b) (optional).** [BDF, Theorem 3.1] and [GSo, Lemma 2.1] are statements about the norm of the product, [JZ, Lemma 2.3] about the determinants \(P_{[a,b]}\). The version for a fixed vector, uniformly in the vector and the energy, which is what Lemma 1(b) says, is [BDF, Proposition 3.6]. One could cite it too.

## 4. The check, line by line

### 4.1 Lemma 1(a)

- \(\pi(GG')=\pi(G)\pi(G')\); the angle map \(v\mapsto G^{-1}v/\|G^{-1}v\|\) has the derivative \(\|G^{-1}v\|^{-2}\), so \(\pi(G)\) is unitary and (1.3) holds.
- (1.4): \(A_e(v)=U_eU_{-v}\mathsf J\), so \(\mathsf Q_e=\pi(U_e)\mathsf M\pi(\mathsf J)\). Since \(\pi(U_{e'})\) is unitary and commutes with \(\mathsf M\), \(\|\mathsf Q_e\mathsf Q_{e'}\|=\|\mathsf M\pi(\mathsf J)\pi(U_{e'})\mathsf M\|=\|\mathsf M\pi(\mathsf J)\mathsf M\,\pi(U_{e'})\|=\|\mathsf M\pi(\mathsf J)\mathsf M\|\) for *all* \(e,e'\in\mathbb R\). The independence of the energy is correct.
- \(q_0<1\): (1.5) is an identity for every probability measure, so no moment enters. A pair \(v\ne v'\) in the set of full measure exists, because \((\varrho\otimes\varrho)(v\ne v')=1-\sum_a\varrho(\{a\})^2>0\). The weak limit of \(|\mathsf Mf_n|^2d\theta\) is a probability measure that is invariant under \(U_\sigma\), \(\sigma\ne0\), so it is carried by \(\{\pm e_1\}\). Its image under \(\mathsf J\) is carried by \(\{\pm e_2\}\). The second use of (1.5), for \(h_n\), is allowed because \(\|h_n\|\to1\) and \(\|\mathsf Mh_n\|\to1\), and it gives \(\{\pm e_1\}\). Contradiction.
- \(\langle1,\pi(G)1\rangle\ge2\pi\|G\|^{-1}\), \(\mathbb E\,\pi(A_I(e))=\mathsf Q_e^n\), \(\|\mathsf Q_e^n\|\le q_0^{\lfloor n/2\rfloor}\): correct.
- Total variation: \(\|\mathsf M_\varrho-\mathsf M_{\varrho'}\|\le|\varrho-\varrho'|(\mathbb R)\) and all these norms are at most 1, so \(|q_0(\varrho)-q_0(\varrho')|\le2|\varrho-\varrho'|(\mathbb R)\). For \(\varrho'=\varrho_B\) the total variation is \(2\tau_B\), so the bound is \(4\tau_B\), as in Section 6. For a point mass \(\mathsf M\) is unitary and the number (1.4) is 1; so \(q_0(\varrho_B)<1\) implies that \(\varrho_B\) is not a point mass.

A second, quantitative proof is in 5.1 below.

### 4.2 Lemma 1(b), (c)

- Jensen and \(\lfloor n/2\rfloor\ge n/3\) for \(n\ge2\) give \(L_0=\frac13\log\frac1{q_0}\).
- *Step 1 (atoms).* The masses of the points \(A_e(v)^{-1}z\) are at most \(m_0\) and their average is \(m_0\); so \(A_e(v)^{-1}\mathcal Z=\mathcal Z\) for almost every \(v\), in particular for two different \(v,v'\). \(A_e(v)A_e(v')^{-1}=U_{v'-v}\) and \(A_e(v)^{-1}A_e(v')=\mathsf J^{-1}U_{v-v'}\mathsf J\) are correct. Their only finite invariant sets are \(\{[e_1]\}\) and \(\{[e_2]\}\). This works for every real \(e\).
- *Step 2.* On \(\{|\sin|\ge\delta\}\), which has mass at least \(\frac78\), the logarithm is at least \(\log(\delta\|G\|)\), elsewhere at least \(-\log\|G\|\). This gives \(\frac34\log\|G\|-\log\frac1\delta\) if \(\delta\|G\|\ge1\). If \(\delta\|G\|<1\), then "right-hand side \(<0\)" gives \(\frac34\log\|G\|-2\log\frac1\delta<-\log\frac1\delta\le\) left-hand side. So \(\gamma_e(\mu)\ge\frac34L_0\).
- *Step 3 (compactness).* Used are: \(\mathsf I\times P^1\) is compact; \((e,w)\mapsto\int\phi(A_e(v)w)\,d\varrho(v)\) and \((e,w)\mapsto\int\log\|A_e(v)w\|\,d\varrho(v)\) are continuous (here the compact support is needed); Steps 1 and 2 hold for every \(e\in\mathsf I\). The limit measure is stationary and has \(\gamma_e(\mu)\le\frac12L_0<\frac34L_0\). Energies outside of the spectrum need no separate treatment, because Lemma 1(a) holds for all energies.
- *Step 4.* \(|\xi|\le b_1\), \(a\le b_1\), \(\alpha|\xi|\le\frac12\), \(\mathbb Ee^{-\alpha\xi}\le1-\frac{\alpha a}2\); \(g_1\le\frac1{24}\log\frac1{q_0}=\frac18L_0\); the exponent \(-\frac18\alpha L_0n\) is correct. The transposed products have the law of \(\mathsf PA_I\mathsf P\).
- *(c).* \(1\le\ell\le n\) and \(\delta M_0^\ell\le\frac12\) are correct for \(\delta\in[M_0^{-n},1]\), \(\ell\ge1/g_1\). \(G\) is independent of \(w\). \(G^{-1}=\mathsf J^{-1}G^T\mathsf J\) and \(\|G^{-1}\mathsf J\eta\|=\|G^T\eta\|\). The final inequality would give \(e^{-1}\ge\frac{\sqrt3}2e-\frac12>1.8\). So the exponent is \(c_4=c_1/\log M_0\).
- *\(\varepsilon\) of any size.* The reduction to \(\varepsilon=1\) replaces \(\varrho\) by the law of \(V_0/\varepsilon\). All constants, also \(q_0\) and \(g\), then belong to this law. Section 0 says correctly that they depend on \(\varepsilon,\varrho\). No smallness of \(\varepsilon\) is used.

### 4.3 Section 2

- *Definition.* If both sides were cut, then \(n\le2\ell-1\); so \(2\ell+1\le n\) excludes this. In each case the condition that is required, (2.1) or (2.2), belongs to a side on which the box has its full length.
- *Lemma 2(a).* (2.3) holds for every nonempty interval, its first column and first row also for the empty one. In (2.4) the sign is \(+\), because the cofactor of \(e-H\) gives \((-1)^{y+y'}(-1)^{y'-y}=1\). The points \(\alpha-1,\beta+1\) enter with the value 0, so the maximum over \(y\in\Lambda\) is enough. The factor is \(4/\tau\) for uncut boxes and \(\sqrt2/\tau\) for cut ones.
- *Lemma 2(b).* \(A_{[a,b]}\Xi^-=A_{[x,b]}Z\), \(Z\) is independent of \(A_{[x,b]}\), and \([x,b]\) has \(\ell+1\) points. \(e^{g_1\ell}/\sqrt2\ge16e^{g\ell}\) for \(e^{g_1\ell/2}\ge16\sqrt2\); so \(\ell_*\) depends only on \(g_1\), and \(C_2=2C_1\).
- *Lemma 2(c).* The telescoping sum is correct, and \(2\cdot\frac34/\frac54=1.2\ge1\).
- *Lemma 2(d).* If \(\{P<0\}\) has \(k\) components, \(P\) has zeros of total multiplicity at least \(2(k-1)\). So \(k\le2\ell+2\) for each condition, and the union has at most \(4\ell+4\le8\ell\) components. This also covers constant \(P\).
- *Lemma 3.* The boxes are disjoint, because \(|x-x'|\ge(\mathsf k+2)\ell\). First the potential in the box of \(x'\) is fixed. This fixes at most \(8\mathsf k\ell\) midpoints \(e_h\in\mathsf I\). The potential in the other box is independent of them, and Lemma 2(b) with \(\tau=8\) is applied at each of these *finitely many* energies. Lemma 2(c) carries the property from \(e_h\) to all \(e\) in the component (distance at most \(\frac12e^{-C_3\ell}\)). So the estimate is uniform in \(e\in\mathsf I\), and nothing is lost.
- *Proposition A(a).* At the centre a regular box would give \(|\varphi_i(x_i)|\le\frac12|\varphi_i(x_i)|\). The event does not depend on \(i\), so all eigenvectors are treated at once.
- *Centres near the ends.* They are handled correctly. The box \((x_i,\mathsf k\ell)\) may be cut; Lemmas 2 and 3 hold for cut boxes with the same constants, and only the maximality of \(|\varphi_i(x_i)|\) is used.
- *Proposition A(b).* \(k\) steps are possible, because \((k-1)(\ell+1)<|x-x_i|-r_0\ell\). The rate is \(g\cdot\frac23\cdot\frac34=\frac g2\), with \(g=\frac12\min\{1,\frac1{24}\log\frac1{q_0}\}\). It depends on \(q_0\) only. The support enters only in \(C_A\).
- *Corollary A.* \(\lfloor t\rfloor\ge t/2\) for \(t\ge1\); the sum over \(\ell\ge\ell_A\) is the total failure probability. Correct.

### 4.4 Lemma 4 and Proposition B

*Lemma 4.* If \(\ell\ge1\), then \(n\ge\log\frac1\delta\ge C_3\ell\ge4\ell\), so \(2\ell+1\le n\). The chain "\((x_i,\ell)\) is not \((E_i,8)\)-regular, hence not \((e,16)\)-regular" uses Lemma 2(c) in the right direction, and \(e,E_i\in\mathsf I\). The centre depends on the potential; the union over all points of \(\Lambda\) takes care of this and gives the factor \(n\). The condition \(\delta\ge e^{-n}\) is used and stated (for laws with atoms the estimate cannot hold for \(\delta\to0\) at fixed \(n\)).

*Proposition B, order of the constants.* \(a'\) (from \(A,c_3\)), then \(C_6\), then \(C_7\), then \(a_1\ge\max\{a',C_7\log M_0+2\}\), then \(N_0\). \(\delta=N^{-a_1}\) appears before \(a_1\) is fixed, but the text says at the beginning why \(a_1\) may be enlarged. This is in order.

*Case 1 (centres far apart).* \(w\ge1\) and \(|y-y'|>3w\), so \(Q\cap Q'=\emptyset\) and \(H_Q,H_{Q'}\) are independent. \(\operatorname{dist}(E,\sigma(H_Q))\le2\sqrt2\,e^{-g_2w}\), and \(8e^{-g_2w}\le8e^{g_2}N^{-\frac43(a'+1)}\le N^{-a'}\) for large \(N\). \(Q'\) cannot be cut on both sides, because it does not contain \(y\in\Lambda\); so \(|Q'|\ge w+1\ge a'\log N\) and \(2N^{-a'}\ge e^{-|Q'|}\). Lemma 4 is applied for *fixed* \(y,y'\) and conditionally on the potential in \(Q\); the sum over at most \(N^2\) pairs is \(C(\log N)^2N^{-A-2}\le N^{-A-1}\).

*Case 2 (centres close).* \(\mathcal W(z)-\mathcal W(z-1)=(E-E')\varphi(z)\varphi'(z)\), \(\mathcal W(y)=-\varphi(y)h(y+1)\) and (3.1) are correct. Forward iteration gives \((j+1)M_0^jN^{1/2}\delta\), backward iteration \((j+2)M_0^jN^{1/2}\delta\), so the bound \(2(d+1)M_0^dN^{1/2}\delta\) holds on both sides. Outside, \(|z-y|\ge C_7\log N\) and \(|z-y'|\ge(C_7-C_6)\log N\), so \(|\varphi|,|\varphi'|\le N^{-3}\). Then \(\|h\|^2\le4N^{-4}+4(d+1)^2M_0^2N^{-2}<1\), a contradiction. This case is deterministic.

The failure probability is at most \(2N^{-A-1}\le N^{-A}\), for every \(A\ge1\).

### 4.5 Lemma 5

- The off-diagonal part has the norm \(|\psi(z)|\). By Weyl's inequality the gaps of \(H^0\) are at least \(\frac34\gamma\), so \(\operatorname{dist}(\lambda_0,\sigma(H^\perp))\ge\frac34\gamma\) and \(\operatorname{dist}(E,\sigma(H^\perp))\ge\frac58\gamma\). Only the gaps of \(H_\Lambda\) are assumed, not those of \(H_{\Lambda'}\); this is enough.
- (4.2) is exact. \(\theta\ne0\), because otherwise \(E\in\sigma(H^\perp)\). The error in (b) is \(\psi(z)^2\cdot|E-\lambda_0|\,(2/\gamma)^2\le8\gamma^{-3}\psi(z)^4\). (a) and (c) follow, with \(\gamma\le1\).
- The formula \(\mathfrak m(\lambda_0)=u^+/(u^0+\mathfrak gu^+)\): I checked the signs in \(f(z)=-\mathfrak g f(z+1)\) and \(-\rho(u^0+\mathfrak gu^+)=\sigma\), also for \(\beta=z+1\) and for an empty sum \(\mathfrak g\). If the denominator were 0, \(\rho=1,\sigma=0\) would give \(\lambda_0\in\sigma(H^\perp)\). Correct.
- Dependence: \(\mathfrak g\) is a function of \(\lambda_0\) and \((V_x)_{x\in\Lambda'}\); \((u^+,u^0)\) is a function of \(\lambda_0\) and \((V_x)_{x\in\Lambda''}\). So \(\mathfrak m\) depends on the left block only through \((\lambda_0,\mathfrak g)\), as Section 0 says.

### 4.6 Lemma 6

- *Step 1.* \(\mathsf R\) is a representation, (5.2) and (5.3) are correct (the factor with the largest \(k\) stands on the left). \(X\mapsto\mathsf R_b^{-1}X\mathsf R_b\) has the determinant \(\det(\mathsf R_b)^{-9}\det(\mathsf R_b)^9=1\); so the constant term of its characteristic polynomial is \(\pm1\), and \(P_k\) can be expressed by \(P_{k+1},\dots,P_{k+81}\). This does not need that the \(P_k\) are different; so energies at which \(A_\lambda(b)\) has finite order (for example \(\lambda-b\in\{0,\pm1\}\)) are included.
- *Step 2.* I recomputed all identities by hand and with a computer algebra system: \(A_\lambda(b)^{-1}A_\lambda(a)=\exp((a-b)\mathsf F)\), \(\ell_1,\ell_2\), \(\frac12[\ell_0-\ell_2,\ell_1]=d\mathsf R(y\mathsf E,y'\mathsf E)\), and the formulas for the six operators. Each of the six contains exactly one division by \(\lambda-\lambda'\). So the coefficients are at most \(C\gamma^{-1}\).
- *Step 3.* The module is irreducible over \(\mathbb C\); by Burnside's theorem products of the six operators span \(\operatorname{End}(\mathcal P_{\mathbb C})\), and since they are real, also \(\operatorname{End}(\mathcal P)\). The choice of the 81 products does not depend on any parameter; so \(\nu_1,\nu_2\) and \(h=81\nu_1\) are absolute and the loss is \(\gamma^{-\nu_2}\), a power. The substitution with \(81(i-1)\le k<81i\) makes all products ordered. The operator \(X\) of rank one exists (a functional of norm 1 with the value \(\|f\|\) at \(f\)).
- *Step 4.* The degree in each \(w_i\) is at most 4. If \(\mathbb EQ^2=0\), then \(Q=0\) on \((\operatorname{supp}\varrho)^h\); so both expressions are norms. Paley and Zygmund with \(\theta=\frac12\) gives \(\frac14\). For two atoms the space is the space of all functions on \(\{a,b\}^h\), and everything remains true. The constants do not depend on \(\lambda,\lambda',\xi,\xi',f\).
- The factor \(\gamma^{C_8}\) cannot be dropped. For \(\lambda=\lambda'\), \(\xi=\xi'\) and \(f(\zeta,\zeta')=\det(\zeta,\zeta')^2\) the number in the lemma is 0 for every \(w\), and it is continuous in \(\lambda'\). (For \(\lambda=\lambda'\) the operators \(\mathsf R_v\) preserve the decomposition of \(\mathcal P\) into \(SL_2\)-modules of the dimensions 5, 3, 1; so the span has dimension at most \(25+9+1=35<81\).)

A second proof is in 5.2 below.

### 4.7 On what the constants depend

| Constant | Depends on |
|---|---|
| \(q_0,\ g_1,\ g,\ \ell_*\) | \(q_0(\varrho)\) only |
| \(n_1\) | \(\varrho\) (compactness, not explicit) |
| \(\alpha,c_1,C_1,C_2,c_4\) | \(q_0,B,n_1\) |
| \(C_3\) | \(B\) |
| \(\mathsf k,c_2,C_4,r_0,c,C,C_A\) | the constants above |
| \(g_2=g/(2r_0)\), \(\mathsf D_A\) | the constants above, and \(A\) for \(\mathsf D_A\) |
| \(c_3=c_1/C_3,\ C_5\) | the constants above |
| \(a',C_6,C_7,a_1,N_0\) | \(A,\varrho\), chosen in this order |
| \(h,\ C_8=\nu_2\) | absolute |
| \(p_2,c_5\) | \(\varrho\) |

No constant is used before it is chosen, and none depends on \(n,N,\ell,e,\lambda,\lambda',\gamma,\delta\) or on the interval.

### 4.8 General points

- No assumption of genericity or smallness is used without being stated. "\(n\) large" in Proposition A(b), "\(\ell\ge\ell_*\)" and "\(N\) large" are absorbed in \(C_A,C,C_5,N_0\), as the text says.
- Sentences stronger than what is proved: only the one in F3, and it has no consequences.
- The textbook facts in my part (Cayley–Hamilton, Burnside, irreducibility of the tensor product, Weyl, Paley–Zygmund, compactness of the probability measures on a compact space) are quoted correctly, and their hypotheses are satisfied.

## 5. Second derivations of the two steps that I find most critical

### 5.1 \(q_0<1\), with a bound, without weak limits

*Claim.* Let \(\sigma_0,p_0>0\) with \((\varrho\otimes\varrho)(|v-v'|\ge\sigma_0)\ge p_0\) (such numbers exist for every nonconstant law), and let \(k_0=\lceil2/\sigma_0\rceil+1\). Then
\[ q_0(\varrho)^2\ \le\ 1-\frac{p_0}{7200\,k_0^2}. \]

*Proof.* Let \(\|f\|=1\) and \(\eta=1-\|\mathsf M\pi(\mathsf J)\mathsf Mf\|^2\); we may assume \(\eta<\frac12\). Let \(g=\mathsf Mf\), \(h=\pi(\mathsf J)g\), \(\omega=(2\eta/p_0)^{1/2}\). Then \(\|g\|^2=\|h\|^2\ge\|\mathsf Mh\|^2=1-\eta\).

By (1.5) for \(f\), the double integral of \(\|\pi(U_{v-v'})f-f\|^2\) is \(2-2\|g\|^2\le2\eta\). So there is \(\sigma\) with \(|\sigma|\ge\sigma_0\) and \(\|\pi(U_\sigma)f-f\|\le\omega\). As \(\pi(U_\sigma)\) commutes with \(\mathsf M\) and \(\|\mathsf M\|\le1\), \(\|\pi(U_{j\sigma})g-g\|\le j\omega\) for \(j\in\mathbb N_0\). By (1.5) for \(h\), the double integral is \(2\|h\|^2-2\|\mathsf Mh\|^2\le2\eta\), so there is \(\sigma'\) with \(|\sigma'|\ge\sigma_0\) and \(\|\pi(U_{j\sigma'})h-h\|\le j\omega\).

Let \(\mathsf K=\{v\in S^1:|v_1|\le|v_2|\}\). In the coordinate \(x=v_1/v_2\) this is \([-1,1]\), and \(U_s\) acts as \(x\mapsto x+s\). So the 16 images \(\mathsf K_j\) of \(\mathsf K\) under \(U_{jk_0\sigma}\), \(0\le j\le15\), are disjoint, because \(k_0|\sigma|>2\). One of them satisfies \(\|g1_{\mathsf K_j}\|\le\frac14\). By (1.3) \(\|g1_{\mathsf K}\|=\|(\pi(U_{jk_0\sigma})g)1_{\mathsf K_j}\|\le\frac14+15k_0\omega\). In the same way \(\|h1_{\mathsf K}\|\le\frac14+15k_0\omega\).

\(\mathsf J\) maps \(\mathsf K\) onto \(\mathsf K'=\{|v_2|\le|v_1|\}\), and \(\mathsf K\cup\mathsf K'=S^1\). By (1.3) \(\|h1_{\mathsf K'}\|=\|g1_{\mathsf K}\|\). So \(\|h\|^2\le2(\frac14+15k_0\omega)^2\). If \(15k_0\omega\le\frac14\), this is at most \(\frac12<1-\eta\), a contradiction. So \(\omega>\frac1{60k_0}\), that is \(\eta>\frac{p_0}{7200k_0^2}\). \(\square\)

This confirms (a) independently: no moment, no compact support, no dependence on the energy. For \(\varrho_B\) one has \((\varrho_B\otimes\varrho_B)(|v-v'|\ge\sigma_0)\ge p_0-2\tau_B\), so it also shows directly that \(q_0(\varrho_B)\) stays away from 1 for large \(B\). For the Bernoulli law on \(\{0,\sigma\}\) it gives \(1-q_0\ge c\sigma^2\) for small \(\sigma\), the order in [SVW, Theorem 4.5] and in the computations below.

### 5.2 Lemma 6: another proof of (5.1)

Notation of the text; \(\lambda\ne\lambda'\), \(y=\lambda-b\), \(y'=\lambda'-b\).

*(i) The spans stabilise.* Let \(\mathcal S_h\subset\operatorname{End}(\mathcal P)\) be the span of the operators \(\mathsf R_{w_h}\cdots\mathsf R_{w_1}\), \(w\in\{a,b\}^h\), \(\mathcal S_0=\mathbb R\cdot1\). Then \(\mathcal S_{h+1}=\mathsf R_a\mathcal S_h+\mathsf R_b\mathcal S_h=\mathcal S_h\mathsf R_a+\mathcal S_h\mathsf R_b\), and the dimensions do not decrease. If \(\dim\mathcal S_{h+1}=\dim\mathcal S_h\), then \(\mathcal S_{h+1}=\mathsf R_a\mathcal S_h=\mathsf R_b\mathcal S_h=\mathcal S_h\mathsf R_b\), so \(\mathsf R_a\mathcal S_{h+1}=\mathsf R_a\mathcal S_h\mathsf R_b=\mathcal S_{h+1}\mathsf R_b=\mathsf R_b\mathcal S_h\mathsf R_b=\mathsf R_b\mathcal S_{h+1}\). Hence \(\mathcal S_{h+2}=\mathsf R_a\mathcal S_{h+1}=\mathsf R_b\mathcal S_{h+1}\) has the same dimension again. So the dimension grows strictly until it is constant, and it is constant from \(h=80\) on, because it is between 1 and 81. Let \(\mathcal S=\mathcal S_{80}\). For all \(j\ge0\) we have \(\mathcal S_{80+j}=\mathsf R_b^j\mathcal S\) and \(\mathsf R_a\mathsf R_b^j\mathcal S=\mathcal S_{81+j}=\mathsf R_b^{j+1}\mathcal S\), that is, \(P_j\mathcal S=\mathcal S\).

*(ii) A Lie algebra.* \(P_j=\exp((a-b)\,d\mathsf R(X_j))\), \(X_j=(x_j,x_j')\), \(x_j=A_\lambda(b)^{-j}\,\mathsf F\,A_\lambda(b)^{j}\), and \(x_j'\) in the same way with \(\lambda'\). The operator \(d\mathsf R(X_j)\) is nilpotent. For \(s\in\mathcal S\) the polynomial \(t\mapsto\exp(t(a-b)\,d\mathsf R(X_j))s\) has values in \(\mathcal S\) for all integers \(t\), hence for all real \(t\). So \(d\mathsf R(X_j)\mathcal S\subset\mathcal S\). Let \(\mathfrak s\) be the Lie algebra of all \(X\in\mathfrak{sl}_2\oplus\mathfrak{sl}_2\) with \(d\mathsf R(X)\mathcal S\subset\mathcal S\); it contains \(X_0,X_1,X_2\).

*(iii) \(\mathfrak s\) is everything.* We have \(x_0=\mathsf F\), \(x_1=-\mathsf E+y\mathsf H+y^2\mathsf F\), \(c:=[x_1,x_0]=-\mathsf H-2y\mathsf F\) and \(x_2=x_0+yc+y^2x_1\), and the same with \(y'\). Therefore
\[ X_2-X_0-y[X_1,X_0]-y^2X_1=\bigl(0,\ (y'-y)\,(c'+(y+y')\,x_1')\bigr)\in\mathfrak s . \]
This is not 0, because \(y\ne y'\) and \(c',x_1'\) are linearly independent. The projection of \(\mathfrak s\) to the second factor contains the basis \(x_0,x_1',c'\) of \(\mathfrak{sl}_2\); so \(\mathfrak s\cap(0\oplus\mathfrak{sl}_2)\) is a nonzero ideal of the simple algebra \(\mathfrak{sl}_2\), hence all of it. Then also \((x_0,0),(x_1,0),(c,0)\in\mathfrak s\), and \(\mathfrak s=\mathfrak{sl}_2\oplus\mathfrak{sl}_2\).

*(iv) Conclusion.* By Burnside's theorem \(\operatorname{End}(\mathcal P)\,\mathcal S\subset\mathcal S\). Since \(\mathcal S\) contains the invertible operator \(\mathsf R_b^{80}\), \(\mathcal S=\operatorname{End}(\mathcal P)\). So *for \(\lambda\ne\lambda'\) the words of length 80 in the letters \(a,b\) span \(\operatorname{End}(\mathcal P)\).*

*(v) The power of \(\gamma\).* Let \(\Gamma\) be the Gram matrix \(\sum_w\operatorname{vec}(\mathsf R_w)\operatorname{vec}(\mathsf R_w)^T\), \(w\in\{a,b\}^{80}\), \(\mathsf R_w=\mathsf R_{w_{80}}\cdots\mathsf R_{w_1}\). It is an \(81\times81\) matrix, and \(\det\Gamma\) is a polynomial in \((\lambda,\lambda')\), which by (iv) is positive outside of the diagonal. By the inequality of Łojasiewicz \(\det\Gamma\ge c|\lambda-\lambda'|^{C}\) on the compact set \(\mathsf I\times\mathsf I\), with \(c,C\) depending only on \(a,b,B\). Since \(\|\Gamma\|\le C\), the smallest eigenvalue of \(\Gamma\) has a lower bound of the same form. So every \(X\) is a combination \(\sum_wc_w\mathsf R_w\) with \(|c_w|\le C\gamma^{-C}\|X\|\). Taking \(X\) of rank one with \(Xf=\|f\|g_0\), \(\|X\|=1\), and evaluating at \((\xi,\xi')\) we get (5.1) with \(h=80\) and an exponent that depends on \(a,b,B\). This is enough for Lemma 6 (then Step 4 as in the text). \(\square\)

The proof in the text gives more: an absolute exponent. I checked the identities in (iii) also symbolically.

## 6. Later use of the statements of my part

I compared every later use with the statement that is proved.

| Place | Used | Check |
|---|---|---|
| Lemma 8, (G1) | Lemma 1(b), \(n=d\), \(\lambda_i\in\mathsf I\) | as proved |
| Lemma 8, (G2), (G4) | Lemma 1(c), \(\delta=\delta_0=N^{-\mathsf a_0}\) | \(\delta_0\ge M_0^{-d}\), because \(d\ge\mathsf a_0\log N\); for (G4) \(G-y\ge\mathsf a_0\log N\); the fixed vector is independent of the product; as proved |
| Lemma 8, (G3) | Lemma 1(c) for the transposed product, \(\delta=M_0\delta_0\) | as proved |
| Lemma 8, (5.13) | Lemma 6, \(\gamma=N^{-\mathsf a}\), first \(h\) letters of the block, \(d\ge h+1\) | \(f\in\mathcal P\), \(\xi_i,\xi_j\) are fixed before \(\tilde w\) is drawn; as proved |
| 5.4, (T1) | Proposition B with \(A+4\), for intervals with at most \(N\) points | as proved |
| 5.4, (T2) | Corollary A with \(A+4\) | as proved |
| 5.4, (T3) | Lemma 4 for \(\Lambda_j^+\), \(\delta=\gamma\ge e^{-G}\), conditionally on \(\Lambda_j\) | as proved |
| 5.5 (iii), (v), 5.6 Claim 2 | Lemma 5(c), (a), (b) | hypotheses: gaps of the *larger* interval by (T1), \(|\psi(z_j)|\le\frac\gamma8\) by (i); as proved |
| 5.6 Claim 1 | dependence of \(\mathfrak g_\lambda\) and \(u_\lambda\) on the two blocks | as stated in Lemma 5 |
| Section 6, choice of \(B_0,\bar g\) | Lemma 1(a) for the unbounded law; continuity of \(q_0\); definition of \(g\) | as proved; a smaller rate \(\bar g\le g(\varrho_B)\) is allowed |
| Section 6, (L) | Proposition A(b) for \(\varrho_B\) with \(\bar g\) | \(C_A\sqrt n\le r\) by (6.4), \(e^{-\bar gr/2}\le\theta\); as proved |
| Section 6, (G) | Proposition B, \(A=4\), for \(\varrho_B\) | \(n\ge N_0\) by (6.4); as proved |

Only Lemma 1(a) is applied to laws without compact support, and it is proved for them.

## 7. Attempts to break the statements; numerical tests

*These are tests, not proofs.* Bernoulli law on \(\{0,\sigma\}\), \(p=\varrho(\{\sigma\})\). Lemmas 2 and 5 were tested with 60 and 90 digits, the polynomials for Lemma 2(d) exactly; the rest is in double precision with stable algorithms, if nothing else is said. The scripts are in `checks/every-law-audit-a`.

**The number \(q_0\).**

| \(\sigma\) | 0.1 | 0.3 | 1 | every \(\sigma\ge2\) |
|---|---|---|---|---|
| \(p=\frac12\) | 0.99972 | 0.99745 | 0.97692 | 0.91856 |
| \(p=0.1\) | 0.99990 | 0.99909 | 0.99209 | 0.97439 |

For \(\sigma=0.1\) and \(0.3\) two different discretisations give the same digits. For \(\sigma=1\) and \(\sigma\ge2\) there is an independent way: \(\mathsf J\) and \(U_\sigma\) generate the discrete groups \(PSL_2(\mathbb Z)\cong\mathbb Z_2*\mathbb Z_3\) and \(\mathbb Z_2*\mathbb Z\), the representation on \(L^2(P^1)\) is weakly equivalent to their regular representation, and \(q_0\) is a norm in the reduced C*-algebra of a free product. For \(p=\frac12\), \(\sigma\ge2\) one can do this by hand: \(X=|\mathsf M|^2\) has the arcsine law on \([0,1]\), whose S-transform is \(\frac{2+y}{1+y}\); \(X\) and \(\mathsf JX\mathsf J\) are free; so \(q_0^2\) is the maximum of the support of the free multiplicative convolution of this law with itself, that is, the inverse of \(\max_{y>0}\frac{y(2+y)^2}{(1+y)^3}=\frac{32}{27}\) (at \(y=2\)). This gives *exactly* \(q_0=\sqrt{27/32}\). The other values with \(\sigma\ge1\) were computed with the subordination equations of free probability and checked with exact moments in the group algebra; the discretisations approach all these values slowly from below. For small \(\sigma\) and \(p=\frac12\), \(1-q_0\approx0.028\,\sigma^2\). The norm \(\|\mathsf Q_e^2\|\) computed for \(e=0,\ 0.5,\ 2\) is the same up to the error of the truncation. All this agrees with Lemma 1(a) and with the bound in 5.1.

**Lemma 1(a), uniformity in the energy.** I computed \(\langle1,\mathsf Q_e^n1\rangle\) for 53 energies in \([-2.6,2.6+\sigma]\) and \(n\le400\). No value exceeds \(2\pi q_0^{\lfloor n/2\rfloor}\). The largest decay rate over \(e\) is, for \((\sigma,p)=(0.3,\frac12),(1,\frac12),(2,\frac12),(1,0.1),(2,0.1)\): 0.99873, 0.9852, 0.9420, 0.9951, 0.9836; \(\sqrt{q_0}\) is 0.99873, 0.9884, 0.9584, 0.9960, 0.9871. So the bound is nearly sharp for weak disorder. The smallest Lyapunov exponent on the grid is 0.0025, 0.030, 0.125, 0.010, 0.034, above \(\frac12\log\frac1{q_0}\) = 0.0013, 0.012, 0.042, 0.0040, 0.013. An exact enumeration for \(n\le16\) agrees.

**A possible trap that the text avoids.** For a *fixed* unit vector \(v\) the number \(\mathbb E\|A_I(e)v\|^{-1}\) can grow exponentially in \(n\) (take \(v\) in the contracting direction of a hyperbolic matrix \(A_e(a)\)). So Lemma 1(a) is false with \(\|A_I(e)v\|\) in place of \(\|A_I(e)\|\). The text uses the power \(-1\) only for the norm, and a small power \(-\alpha\) for vectors (Step 4). This is correct.

**Lemma 1(c).** Exact enumeration at \(n=17\) (29 energies, four vectors \(v\)) is consistent with a Hölder bound; the exponents that I saw are at least about 0.14. For \(e=0\), \(V_x\in\{0,1\}\) the law of the direction of \(A_I(0)e_1\) has atoms (exact integer arithmetic); the largest one has the mass 0.0635 at \(n=40\) and decays by the factor 0.97 per site. So the condition \(\delta\ge M_0^{-n}\), or a similar one, is necessary.

**Lemma 2.** (a): 22932 random boxes, among them cut ones, 60 digits: no violation; the largest quotient of the two sides is 0.590 for uncut and 0.35333 for cut boxes, where the proof gives \(\sqrt2/4=0.35355\). (d): exact polynomials, \(\ell\le7\): at most 10 components for one condition (bound \(2\ell+2=16\)).

**Proposition A(b).** Minimum of \(-\log|\varphi_i(x)|/|x-x_i|\) over all eigenvectors and all \(x\) with \(|x-x_i|\ge4\sqrt n\) (tails from a stable two-sided recursion):

| \(n\) | 100 | 200 | 400 | 800 | 1600 | 3200 | 6400 | claimed \(g/2\) |
|---|---|---|---|---|---|---|---|---|
| \(\sigma=1,p=\frac12\) | 0.0134 | 0.0079 | 0.0053 | 0.0043 | 0.0044 | 0.0029 | 0.0042 | 0.00024 |
| \(\sigma=1,p=0.1\) | 0.0138 | 0.0081 | 0.0047 | 0.0029 | 0.0022 | 0.0022 | 0.0022 | 0.00008 |
| \(\sigma=2,p=\frac12\) | 0.0140 | 0.0157 | 0.0087 | 0.0078 | 0.0111 | 0.0431 | 0.0497 | 0.00088 |

The claimed rate holds with much room. Eigenvectors with a centre near an end are not worse.

**Lemma 4.** Exact enumeration of all \(2^n\) potentials for \(n\le16\) is consistent. For \(V_x\in\{0,1\}\) the probability that \(e=0\) is an eigenvalue of \(H_\Lambda\) is 0.0617 at \(n=40\) (exact integer arithmetic) and decays by the factor 0.97 per site. So such events are exponentially rare, but possible, and the condition \(\delta\ge e^{-n}\), or a similar one, is necessary.

**Proposition B.** *Samples*, \(n=50\) to \(1600\), \(p=\frac12\), \(V_x\in\{0,1\},\{-1,1\},\{-2,2\},\{0,0.3\}\): the median, the 10% and the 1% quantile of the smallest gap follow power laws with exponents between 2.4 and 3.3. The most extreme samples with \(n\le800\) were computed again with 60 digits. *Enumeration* of all \(2^n\) potentials for \(n\le18\): the smallest gap over *all* potentials decays exponentially; for \(V_x\in\{-1,1\}\) it is \(4.3\cdot10^{-7}\) at \(n=18\), for the symmetric potential \(1,1,-1,\dots,-1,1,1\), and the factor is 2.8 per site. So a power law with probability one is impossible. But only the proportion \(1.4\cdot10^{-4}\) of all potentials with \(n=18\) has a gap below \(n^{-4}\). This is what Proposition B says.

**Lemma 5.** 4683 cases with 5 Bernoulli laws, 90 digits. The quotients of the left and right sides are at most 0.466 in (a), 0.109 in (b), 0.162 in (c).

**Lemma 6.** The products of the six operators have ranks 7, 26, 56, 81 for the degrees up to 1, 2, 3, 4. The span of the words of length \(h=0,1,2,\dots\) has the dimensions 1, 2, 4, 8, 16, 32, 64, 81 at generic energies. At special integer energies it reaches 81 at \(h=7\) to 9. For \(\lambda=\lambda'\) it stops at 35. The statement itself (\(h=10\); supports \(\{0,1\},\{0,2\},\{0,0.3\}\); \(\lambda\in\{0,0.37,1,2.6\}\); \(\gamma\) from 1 to 0.003; 400 pairs \(\xi,\xi'\)): the smallest singular value of \(f\mapsto(f(A_\lambda(w)^T\xi,A_{\lambda'}(w)^T\xi'))_w\) is always positive and behaves like \(\gamma^{1.4}\) to \(\gamma^{2.1}\).

I found no counterexample to any statement of my part.

## 8. The literature quoted for the linear results (9.2, 9.3)

I compared the quotations with the open versions.

- [B1] arXiv:1308.4905v1, (5.1) and Proposition 6: correct. (5.1) is stated there without proof, with a probability larger than \(1-N^{-A}\); Proposition 6 "with large probability", which is not specified.
- [BDF] arXiv:1706.06135v2, Theorems 1.1 and 3.1: correct (compact support, at least two points); see F4.
- [JZ] arXiv:1803.10697v1, Theorem 2.1 and Lemma 2.3: correct (compact support, at least two points).
- [GSo] arXiv:1707.02181v2, Lemma 2.1, Remark 2.6, Lemma 4.3 and (4.5): correct.
- [SVW], preprint (http://math.caltech.edu/papers/svws2.pdf, 48 pages, file date 20 October 1997), Theorem 4.5, Proposition 3.3 with (25), and the text after it: correct.
- [Hae] arXiv:2208.01646v3, Propositions 3 and 6, Lemma 2.1: correct. With \(\varepsilon=K(\log q)/q\) Proposition 6 gives the separation \(q^{-K}\) with probability larger than \(1-q^{2-cK}\).
- [MS] arXiv:2110.00097v2, Proposition 2.1; [Sod] arXiv:2112.14662v4, Section 3; [Han] arXiv:2610.21268v2, Theorem 1.1; [Hur] arXiv:2505.09079v1, Theorem 1.3; [LPPS] arXiv:2611.41745v1, Theorem 1.10; [BGS] arXiv:2502.17218v3, Theorem 1; [Ek] arXiv:1612.08303v3, Theorem 4 and Case (a) of its proof: correct. The argument with the permutation \((ab)(cd)\) is correct.
- [CKM]: I could not read it. The open archive refuses automated access, and I did not try to go around this. At second hand: Theorem 2.1 is quoted as the localization theorem by Gorodetski and Kleptsyn, arXiv:1809.00416v2, Remark 1.12; its hypotheses (not one point, some finite moment) are in [Hur, Theorem 1.2]; Theorem 4.1 is quoted as the finite-volume estimate in [Hur, Section 4] and in [SVW] after Proposition 3.3. All this agrees with the text.

The credits are fair: Propositions A and B are presented as known in similar forms, and it is right that no localization theorem is used as an input. The remark on \(\lambda=0\) at the end of 9.2 is correct (choose \(s=t^{-1/K}\) with \(K\to\infty\) slowly).

## 9. What I did not check

- Lemmas 7 and 8, Proposition C and Sections 6 to 9 beyond the use of my part (referees B and C). I read them, but this is not an audit of them.
- [CKM] in the original.
- The companion notes [G], [M], [O], [R].
