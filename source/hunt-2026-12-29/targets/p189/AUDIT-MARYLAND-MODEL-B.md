*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-MARYLAND-MODEL.md` (Section 0 as far as it concerns Theorems 2 to 4 and Corollary 1, Lemma 4, Sections 4 to 6, and Sections 7.2 to 7.4). Its findings F1 to F8 are carried out in the published version. sha256 of the original report: 4fd380e954db56cd127bafeeecb51f76a1220c6cdf0bf11b9e991e8526b03a85.*

# Audit B of `NOTE-MARYLAND-MODEL.md`: the nonlinear part

**Result.** I found no mathematical error and no gap in my part. Lemma 4, Proposition 2, Lemma 5, Theorems 2, 3 and 4 and Corollary 1 are correct as stated, given Proposition 1, Theorem 1 and Lemma 3. One paper on the nonlinear Maryland model is missing in Sections 7.3 and 7.4 (F1). Seven other places need a small change of wording (F2 to F8). Verdict for the part as a whole: **VALID WITH MINOR FIXES**. No fix changes a statement, a constant or a proof.

## 1. Object, scope, method

- *Object:* the audited version of the note, 75215 bytes, sha256 `ed15d662dd7e3f057fc52c4f3f0ac44c02a54dc4398fffeab7fd8c501c70c492`. The hash was checked before and after the work.
- *My part:* Section 0 (Theorems 2, 3, 4, Corollary 1), Section 3 (Lemma 3 as given, Lemma 4 with proof), Sections 4, 5, 6, 7.2, the paragraphs of 7.3 on the nonlinear model, on numerical results and on the nonlinear part of the proof, 7.4, and the reference list.
- *Taken as given:* Proposition 1, Theorem 1, Lemma 3. I read them and checked that they are used exactly as stated. I noticed nothing wrong in them, but this is not an audit of them.
- *Method:* four readings of my part, two of them line by line with every constant recomputed; a second derivation of the critical step (Section 5); computer checks (Section 6); the quoted sources opened wherever an open version exists (Section 7).

Equation numbers such as (4.7) are those of the note. My own are (A.1), (A.2), ….

## 2. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 3 (given), Proposition 1, Theorem 1 | used exactly as stated |
| Lemma 4 | **VALID** |
| Proposition 2 | **VALID** |
| Lemma 5 | **VALID** |
| Theorem 2 | **VALID** |
| Theorem 3 | **VALID** |
| Corollary 1 | **VALID** |
| Theorem 4 (a), (b), (c), (d) and remark (vi) of 6.6 | **VALID** |
| 7.2, 7.3 (my paragraphs), 7.4, references | **VALID WITH MINOR FIXES** (F1, F2, F6, F7, F8) |
| Part B as a whole | **VALID WITH MINOR FIXES** |

## 3. Findings

**F1 (minor, credit). 7.3, "The nonlinear Maryland model", item "Long finite times"; 7.4, first parenthesis; reference list.** A paper on this model is missing: H. Cong, Z. Cui, Y. Shi, Z. Zhang, *Long-time localization for the discrete nonlinear Schrödinger equation with a quasi-periodic potential*, J. Math. Phys. 67 (2026) 012701, [doi:10.1063/5.0238889](https://doi.org/10.1063/5.0238889). Its whole abstract (Crossref) is: "In this paper we prove the long-time localization for the 1-dimensional Maryland model under the nonlinear perturbation." The note's own source [CZ] quotes it (version 1, pages 2 and 3, reference [16]). I found no open full text, so I cannot say which times and which hopping it covers. It does not touch the novelty of Theorems 2, 3 and 4, which are about all times. It can overlap with Corollary 1 for \(D=1\).

*Corrected text.* In 7.3 add: "H. Cong, Z. Cui, Y. Shi and Z. Zhang, *Long-time localization for the discrete nonlinear Schrödinger equation with a quasi-periodic potential*, J. Math. Phys. 67 (2026) 012701, for \(D=1\) (I could read only the abstract; it is quoted in [CZ, Introduction])." In 7.4 write: "(I could not check the papers of Cong, Sun, Zhang and Zhao and of Cong, Cui, Shi and Zhang. They may contain a lower bound for small denominators of fixed order, and results for long finite times that overlap with Corollary 1.)"

**F2 (cosmetic). 7.3, "I found no lower bound for the maximum and no upper bound … *for all times*".** Read literally this is not true, because of the trivial ballistic bounds. \(X_q(t)\le X_q(0)+q+2eD|\varepsilon||t|\) holds for every real potential ([M, Section 4.5]), and in the same way \(M(t)\ge c|t|^{-D}\) for large \(|t|\). *Corrected text:* "Apart from the trivial ballistic bounds [M, Section 4.5] I found no lower bound …".

**F3 (cosmetic). Section 0, the sentence after (0.2).** Existence, uniqueness and the conservation of \(\nu\) are stated without a proof, although the first line says that all proofs are complete. The facts are true. *Text that can be inserted:* "Proof. Put \(\mathcal F(u)=\lambda|u|^{2p}u\). Since \(|u(x)|\le\|u\|\), we have \(\|\mathcal F(u)-\mathcal F(w)\|\le(2p+1)|\lambda|\max\{\|u\|,\|w\|\}^{2p}\|u-w\|\) in \(\ell^2\). So \(v'=-ie^{itH}\mathcal F(e^{-itH}v)\), \(v(0)=u(0)\), is an ordinary differential equation in \(\ell^2\) with a right-hand side that is continuous, and Lipschitz in \(v\) on bounded sets, uniformly in \(t\). Its local solutions \(v\in C^1\) correspond to the solutions \(u=e^{-itH}v\) of Duhamel's formula. We have \(\frac d{dt}\|v\|^2=2\,\mathrm{Re}\bigl(-i\lambda\sum_x|u|^{2p+2}\bigr)=0\). So \(\nu\) is conserved and the solution is global."

**F4 (cosmetic). (4.7).** For pairs \((\alpha,\beta)\) with \((J_j^x)_{\alpha\beta}=0\) the divisor \(f_{\alpha-\beta}\) can be 0. *Add:* "and \((U_j^x)_{\alpha\beta}=0\) if \((J_j^x)_{\alpha\beta}=0\)". The sentence "So \(|f_{\alpha-\beta}|>\kappa\) by (3.1), and (4.7) makes sense" shows that this is meant.

**F5 (cosmetic). Theorem 4.** Say \(N\ge1\), because \(\frac1N\) occurs.

**F6 (cosmetic). 7.3, "The nonlinear part of the proof".** "there the weight is constructed from a first-passage distance between cuts" is not what [M, Section 3] does. There \(\mathsf T(x)\) is the smallest number of "active" points, that is, of good points outside of a box around 0, on a path from 0 to \(x\). This is the same idea as \(d_0\) here. *Corrected text:* "there the weight is constructed from a first-passage distance that counts good points on paths, as here, and the lower bound for this distance uses percolation estimates, which need independence".

**F7 (cosmetic). Same paragraph, on [DGHH].** Add "in dimension one, with a quartic nearest-neighbour coupling" ([DGHH, abstract, Theorem 1 and Remark 2]; the exponent there is \(\frac34\)).

**F8 (cosmetic). 7.2, last item.** "as in the best results for random potentials [H]" is true only for \(D=1\) (`NOTE-SHARP-DENOMINATORS.md`, Theorem B). For \(D\ge2\) the exponent in [H] is \(\frac{D+1}{2D+1}>\frac12\) (`NOTE-HIGHER-DIMENSIONS.md`, Theorem 2). *Corrected text:* "as in the best result for random potentials in dimension one [H]".

There is no gap, so no repair of a proof was needed.

## 4. The proof, point by point

### (a) The equation, (4.1), conservation of \(\nu\)

Correct; for the missing lines see F3. \(H\) is self-adjoint, because it is a real multiplication operator plus a bounded self-adjoint one. (4.1) does not need \(u(t)\) to be in the domain of \(H\): from \(H\varphi_y=E_y\varphi_y\) one gets \(a_y(t)=e^{-itE_y}\sum_x\varphi_y(x)v(x,t)\) with \(v\in C^1(\mathbb R;\ell^2)\), so \(a_y\in C^1\) and (4.1) holds. The function \(\overline{u(x,-t)}\) solves (0.2), because \(V\), \(\varepsilon\) and \(\lambda\) are real.

### (b) Proposition 2, Steps 1 and 2

- *Step 1.* \(\mathcal N_W=W_\infty\nu+\sum_y(W(y)-W_\infty)|a_y|^2\) with a finite sum, so \(\mathcal N_W\in C^1\). By (4.1) \(\frac d{dt}|a_y|^2=2\lambda\,\mathrm{Im}(\bar a_yP_y)\). Since \(\sum_y\mathrm{Im}(\bar a_yP_y)=0\), \(W-W_\infty\) can be replaced by \(W\). The term \(W(x)|u(x)|^2\) is real, so it can be subtracted, and (4.3) follows. The double series converge absolutely.
- *(4.4).* (W2) gives \(\varrho(x)^{1/2}\le\varrho(y)^{1/2}e^{g_1|x-y|/8}\) and \(|W(y)-W(x)|\le|x-y|\,\varrho(x)^{1/2}\varrho(y)^{1/2}e^{3g_1|x-y|/8}\). So the four kernels are bounded by \((1+|x-y|)e^{g_1|x-y|/2}|\varphi_y(x)|\), and 4.1 (Schur's test) gives the four bounds with the constants of the note.
- *(4.5).* \(|u|^{2p}\,\mathrm{Im}(G_xu)-|w_x|^{2p}\,\mathrm{Im}(G_x^\bullet w_x)=|u|^{2p}\,\mathrm{Im}((G_x-G_x^\bullet)u)+\mathrm{Im}\bigl(G_x^\bullet(|u|^{2p}u-|w_x|^{2p}w_x)\bigr)\). The bound is \(2|\lambda|\nu^p(1+(2p+1))C_2\eta Y=4(p+1)C_2|\lambda|\nu^p\eta Y\), as stated. \(|w_x|\le\nu^{1/2}\) holds because \(\sum_y\varphi_y(x)^2=1\).
- *(4.6).* The two parts give \(C_2\eta\) and \((2p+1)C_2\eta\), together \((2p+2)C_2\nu^p\eta Y^{1/2}\), as stated.

### (c) Proposition 2, Step 3

- *Signs.* Along a solution \(F'=\sum_{\alpha,\beta}F_{\alpha\beta}(-if_{\alpha-\beta})a^\alpha\bar a^\beta-i\lambda\sum_y[\partial_{a_y}F\,P_y-\partial_{\bar a_y}F\,\overline{P_y}]\). For \(U_j=-iJ_j/f\) the first part is \(-J_j\) and the second part is \(J_{j+1}+\mathcal E_j\). This is the identity before (4.9).
- *Antisymmetry.* \((J_1^x)^*=-J_1^x\), because the \(\varphi_y\) are real and \((G_x^\bullet w_x)^*=\overline{G_x^\bullet w_x}\). Since \(f_{-k}=-f_k\), \((U_j)^*=U_j\). Since \((\partial_{a_y}F)^*=\partial_{\bar a_y}F^*\) and \(P_y^\bullet\) has real coefficients, \((J_{j+1})^*=-J_{j+1}\). So \((J_j)_{\alpha\alpha}=0\) for all \(j\le K+1\).
- *Degrees and supports.* Bidegree \((q_j,q_j)\) with \(q_{j+1}=q_j+p\), so \(q_j=pj+1\). \(P_y^\bullet\) contains only variables at distance less than \(2r\) from \(y\), so the variables of \(J_j^x\) have distance less than \((2j-1)r\) from \(x\).
- *Divisors.* For \(j\le K\): \(0<|\alpha-\beta|_1\le2q_j\le2pK+2=m\), and \(|y-b|<(2j-1)r+r=2jr\le2Kr<R\) on the support. So one good point \(b\) with \(|b-x|<r\) covers all divisors that belong to \(x\). It exists if \(\operatorname{osc}(x)\ne0\), by (W1) on a path inside the cube.
- *(4.8).* \(\|w_x\|\le C_2\), \(\|P_y^\bullet\|\le C_2^{2p+2}\), \(\|J_1^x\|\le2|\lambda|C_2^{2p+2}\operatorname{osc}(x)\le\kappa\Gamma\operatorname{osc}(x)\), \(2q_j\le2(pK+1)\). Correct.
- *(4.9)* is exact. I also verified it in exact arithmetic (Section 6).

### (d) Proposition 2, Step 4

- A monomial of degree \(2pj+2\) is at most \(\mathsf m_x^2\mathsf a^{2pj}\). With \(\Gamma\mathsf a^{2p}=\varpi\) this gives \(|U_j^x|\le\varpi^j\operatorname{osc}(x)\mathsf m_x^2\) and \(|J_{K+1}^x|\le\kappa\varpi^{K+1}\operatorname{osc}(x)\mathsf m_x^2\). The variables of \(J_{K+1}^x\) have distance less than \((2K+1)r\) from \(x\), as in the definition of \(\mathsf m_x\). \(\sum_{j\ge1}\varpi^j\le2\varpi\) and \(\le1\) for \(\varpi\le\frac12\).
- (W3): \(\operatorname{osc}(x)\le2\cdot3(r-1)\varrho(x)\le6r\varrho(x)\), \(\sum_x\varrho(x)\mathsf m_x^2\le3(2R+1)^DY\), so \(S\le18r(2R+1)^DY\).
- The derivative of a monomial of \(U_j^x\) has degree \(2pj+1\), so \(\sum_j|\mathcal E_j^x|\le2(pK+1)|\lambda|\operatorname{osc}(x)\mathsf m_xH_x\). The Cauchy–Schwarz inequality and (4.6) give the bound of the note. \((pK+1)r\le pR\) and \((2R+1)^D\le(3R)^D\), so \(C_4\) depends only on \(D,p,C_2\).

### Lemma 4

(a) and (b): prolongation of paths. (c): the exit points satisfy \(|y-z_i|\ge|y-z|-i(\ell+1)\), so \(n=\lfloor|y-z|/(\ell+1)\rfloor\) of them exist. The \(n\) parts of the path have disjoint sets of indices. Each part lies in one box \(\Lambda_\ell(z_i)\) and contains at least \(\ell+1\) different points, of which at most \(Q\) are bad. Only the index 0 is not counted. This gives the stated bound, and \(\frac Q{\ell+1}\le\frac1Q\).

### (e) Lemma 5 and 5.2

- *(5.2).* \(m\le4pK\) and \(\log R\le2\log L\) give \(C_*m^2\log R\le32p^2C_*c_0^2L=\frac L8\le\frac L4=\log\frac1\kappa\). \(\log\ell=2\log Q\le C(L\log L)^{1/2}\).
- *The times.* \(M\) is continuous, \(M(0)\ge\mu>\mu^2>M(t_2)\), so the last time \(t_1<t_2\) with \(M(t_1)=\mu\) exists, and \(M\le\mu\) on \([t_1,t_2]\).
- *The number of points.* \(W(y)=1\) gives \(|y-z|\le2(r+\ell+2)\). \(\operatorname{osc}(x)\ne0\) gives \(|x-z|\le3r+2\ell+3\). Both numbers of points are at most \(n=(6r+4\ell+9)^D\le\mu^{-1/8}\).
- *Exponents.* \(\varpi=2(pK+1)|\lambda|C_2^{4p+2}\mu^{p-1/4}\le\mu^{5/8}\) for small \(\mu\) (depending on \(N_*\)). The three terms have the exponents \(\frac58+\frac78=\frac32\); \(-\frac K2+\frac14+\frac58(K+1)+\frac78=\frac K8+\frac74\); and \(\frac K2\ge3\). All are greater than 1, also with the factor \(R^{D+1}\le L^{2D+2}\).
- *Contradiction.* \(\mathcal N_W(t_1)\ge\frac\mu2\), \(\mathcal N_W(t_2)\le\frac\mu8\), but the difference is at most \(\frac\mu8\).
- *Dependence.* \(\mu_1\) depends on \(N_*\) and on \(D,\gamma,\tau,g,\varepsilon,p\) only. The phase does not occur, because all constants of Lemma 3 and (1.2) are uniform in \(\theta\).
- *5.2.* \(L\le\log|t|\) gives \(\log L\le\log\log|t|\), and with \(C_5=(4/c_0)^{2/3}\) one has \(\frac12KL\ge\log|t|\). So \(C=2C_5\) in Theorem 2. Lemma 5 for \(N_*\) covers all smaller values of \(|\lambda|\) and \(\nu\). So \(t^*\) depends only on upper bounds for \(|\lambda|\), \(\nu\) and a lower bound for \(M(0)\), and not on \(\theta\).

### (f) Section 6: Theorem 3 and Corollary 1

- *Weights.* From \(|d^\wedge(x)-d^\wedge(y)|\le|x-y|\) and \((1+\frac{|x-y|}{qR})^{q-1}\le e^{|x-y|/R}\) one gets (W2) (since \(R\ge4/g_1\)) and (W3) (since \(e\le3\)), uniformly in \(q\ge1\) and \(n_0\). \(W\) and \(\varrho\) are bounded, and \(W\) is constant outside of a finite set by Lemma 4(c).
- *Jensen.* \(\varrho=qW^{(q-1)/q}\), and \(x\mapsto x^{(q-1)/q}\) is concave, so \(Y\le q\nu Z^{q-1}\). For \(q=1\) it is an equality.
- *(6.1).* \(CR^{D+1}\varpi\le CL^{2D+2}s^{5/8}\le s^{1/2}\). The exponent \(\frac14+\frac58(K+1)\) exceeds \(\frac K2\) by \(\frac K8+\frac78\), and \(1+K\) exceeds it by \(1+\frac K2\). So powers of \(L\) are absorbed.
- *(6.2).* \(Z\) is continuous and \(Z\ge qR>0\), so the maximum exists and the division is allowed. \(Z(0)^q\le Z(0)Z_*^{q-1}\).
- *(6.3)* is correct for all \(q\ge1\), even with \(\frac{C_2}{2R}\) in place of \(\frac{C_2}R\). The second inequality needs a finite right-hand side; in 6.4 this is known, because \((d+qR)^q\) is summable against \(|a_y(t)|^2\) after the limit \(n_0\to\infty\) (monotone convergence; the bound (6.2) does not depend on \(n_0\)).
- *6.4.* \(\beta^{1/q}\le\beta\). \(|y|\le(1+\frac2Q)(d(y)+\ell+2)\) from Lemma 4(c) with \(Q\ge2\). \(\beta^2(1+\frac2Q)\le1+\frac1L\), because \(R\ge cK^2L\), \(K\to\infty\) and \(Q\ge R\). The remaining terms are at most \(2q(R+\ell+3)+2qs^{K/2}t\).
- *\(s_0\) and \(q\).* The conditions "\(s\) small" are (5.2), \(\varpi\le s^{5/8}\), the two conditions for (6.1), the one for \(\beta\), \(2s^{1/2}\le1\), and the last two lines of 6.4. None contains \(q\), \(n_0\) or \(\theta\). So \(s_0\) does not depend on \(q\).
- *Corollary 1.* \(X_q(t)\le2X_0+q\ell_1\). For \(\rho\ge2e\ell_1\) and \(q=\rho/(2e\ell_1)\): \(2X_0\le\frac{2\rho}{11}\le\frac\rho{2e}\) since \(4e<11\), so \(X_q(t)\le\rho/e\), and Chebyshev's inequality gives \(\nu e^{-q}\). For \(\rho<2e\ell_1\) the right-hand side is at least \(\frac3e\nu\ge\nu\), so nothing has to be shown. The cases \(X_0=0\) and \(\rho=0\) are included.

### (g) 6.6: Theorem 4

- *(ii).* With \(\mathfrak a\ge\log2\) all constants can be absorbed into \(e^{B\mathfrak a}\). \(C_*=B_3(B_3+2)\) gives the length \(e^{B_3\mathfrak a(2R)-(B_3+2)T}\le e^{-2T}\). The variant of Lemma 3 follows with \(T=\mathfrak a(2\ell)\ge\mathfrak a(2R)\).
- *(iii): is every property that is used contained in (6.5)?* Yes. Lemma 5 and 6.1 to 6.3 use: \(K\ge6\); \(\eta\le\mu^K\); \(R\le L^2\) (powers of \(R\) are absorbed); a bound of \(K\) by a power of \(L\), which follows from \(cK^2L\le R\le L^2\) and is trivial for fixed \(K\); \(R\ge4/g_1\); a bound for \(\ell\) that gives \(n\le\mu^{-1/8}\), here \(\ell\le L^{C_K}\); \(Q\ge2\); and the condition on \(\kappa\) for Lemma 3. Apart from this the lower bound for \(R\) is used only in 6.4, and (iv) treats that place separately. \(4R^{2Bm}\le4L^{4Bm}\le L^{C_K}\) for \(L\ge4\). \(b=\frac1{2C_K}\) gives \(\mathfrak a(2\ell)\le2L^{1/2}+\log\frac1{c_b}\), which is small compared with \(\log\frac1\kappa=\frac L4\).
- *(iv).* \(K=4N+2\): \(\frac4K<\frac1N\) and \(2s^{K/2}=2s^{2N+1}\le s^N\). (c) follows as in 6.5.
- *(v).* \(K^2\le L/\log L\) because \(a\ge1\) and \(c_0\le1\). \(\log(1+2\ell)\le C'K\log L\) with \(C'=16pB+1\). \(C'\) and \(C''\) do not depend on \(c_0\), so \(c_0\) can be chosen after them. The exponents \(\frac{2+a}{1+a}\), \(\frac a{1+a}\), \(\frac{1+a}{2+a}\), \(\frac a{2+a}\) and \(C_5=(4/c_0)^{\frac{1+a}{2+a}}\) are correct. For \(a=1\) they are those of Theorems 2 and 3.
- *(vi).* \(2C_K=8B(2p(4N+2)+2)+2=64pBN+32pB+16B+2\le114\,pBN\). \(b_0\le\frac1{C_0N}\) also gives \(b_0\le\frac12\), which (i) needs. Correct.
- *Remarks in Section 0.* For \(D=1\), (0.3) is equivalent to \(\log q_{j+1}\le q_j^b\) for every \(b>0\) and all large \(j\) (both directions checked). \(q_{j+1}\ge\exp((\log q_j)^2)\) gives \(\|q_j\omega\|\le q_j^{-\log q_j}\), so \(\omega\) is a Liouville number. The example for \(a=2\), the reflection for \(g<0\) and the resonances at \(\theta=0\) are correct.

### Order of the constants

There is no circle: \(C_1,g_1\); then \(C_2,C_3\); then \(B,C_*,R_0\); then \(c_0\); then \(K,m,\kappa,r,R,Q,\ell\) as functions of \(\mu\) (or \(s\)); then \(\mu_0\); then \(\mu_1(N_*)\); then \(t^*\). In 6.6: \(N\), \(K=4N+2\), \(C_K\), \(b=\frac1{2C_K}\), \(c_b\), \(s_N\). I found no unstated genericity, no unstated smallness, and no constant that depends on \(\theta\), \(q\), \(n_0\) or \(t\).

### (h) Is a sentence in 7.2 or 7.4 stronger than what is proved?

No, apart from the wording in F1, F2 and F8. "Settled" repeats Theorems 1 to 4 correctly. The following statements were checked separately:

- Question (1.4) of Bourgain and Wang is quoted correctly ([arXiv:0805.4632](https://arxiv.org/abs/0805.4632), page 2). A bounded moment gives a positive answer, and a positive answer (with \(\kappa^2<\nu\)) keeps \(M(t)\) away from 0. The theorems of the note do not answer the question, and the note says so.
- The argument of [KKFA] needs \(H\) bounded from above for \(\lambda>0\) and from below for \(\lambda<0\), as the note says.
- The quotation of [JL] on frequencies with \(\limsup\frac1{q_j}\log q_{j+1}=\infty\) is correct.
- "\(\frac12\) in place of \(\frac23\)": with \(\log\frac1\kappa\) of the order \(m\log R\) the same scheme allows \(K\) of the order \(L/\log L\), and then \(\log|t|\) is of the order \(L^2/\log L\). So the number \(\frac12\) is right, for every \(D\). Only the comparison with [H] is limited to \(D=1\) (F8).
- "By Theorem 2 the participation number … does not grow like a power of \(t\)" is correct.

## 5. Second derivation of the critical step (\(p=1\), every \(D\))

This replaces (4.3), (4.7)–(4.9) and Step 4, and it gives Lemma 5 again. It does not use the localization in \(x\), the star operation or one good point for each \(x\).

**5.1 Setting.** Since the \(\varphi_y\) are real, \(P_y=\sum c(y,y_1,y_2,y_3)\,a_{y_1}a_{y_2}\bar a_{y_3}\) with \(c(y_0,\dots,y_3)=\sum_x\varphi_{y_0}(x)\varphi_{y_1}(x)\varphi_{y_2}(x)\varphi_{y_3}(x)\). This is real and symmetric in the four arguments. Let \(A_1=C_1\sum_ze^{-g_1|z|/2}\le C_2\) and \(\operatorname{diam}=\max_{i,k}|y_i-y_k|\). For fixed \(y_0\)

\[ \sum_{y_1,y_2,y_3}|c|\le A_1^4,\qquad\sum_{\operatorname{diam}\ge r}|c|\le e^{-g_1r/4}A_1^4. \tag{A.1}\]

For the second bound: if \(\operatorname{diam}\ge r\), then for every \(x\) one of the \(|x-y_i|\) is at least \(\frac r2\), so \(\prod_i|\varphi_{y_i}(x)|\le e^{-g_1r/4}\prod_ie^{g_1|x-y_i|/2}|\varphi_{y_i}(x)|\).

Let \(\mathcal A\subset\mathbb Z^D\) be finite, with the property

\[ |y-y'|=1,\ y\in\mathcal A,\ y'\notin\mathcal A\ \Longrightarrow\ y\text{ or }y'\text{ is good}. \tag{A.2}\]

Let \(\chi\) be its indicator function, \(\mathcal N=\sum_{y\in\mathcal A}|a_y|^2\), \(n_{\mathcal A}\) the number of points at distance less than \(r\) from \(\mathcal A\), and \(|a_y(t)|\le\mathsf a\) for \(t\in\mathcal J\).

**5.2 Symmetrization.** \(\mathcal N'=2\lambda\,\mathrm{Im}\,T\) with \(T=\sum\chi(y_0)\,c\,X\), \(X=\bar a_{y_0}\bar a_{y_3}a_{y_1}a_{y_2}\). The exchange \(y_0\leftrightarrow y_3\) changes neither \(c\) nor \(X\). The exchange \((y_0,y_3)\leftrightarrow(y_1,y_2)\) changes \(X\) into \(\bar X\). With \(\sigma=\chi(y_0)+\chi(y_3)-\chi(y_1)-\chi(y_2)\) therefore \(\sum\sigma cX=2T-2\bar T=4i\,\mathrm{Im}\,T\), so

\[ \mathcal N'=\frac\lambda2\,\mathrm{Im}\sum\sigma\,c\,X=\mathrm{Im}\,G_1+F,\qquad G_1=\frac\lambda2\sum_{\operatorname{diam}<r}\sigma\,c\,X. \tag{A.3}\]

\(G_1\) is a polynomial of bidegree \((2,2)\) with *real* coefficients. As \(|\sigma|\le2\), (A.1) gives \(|F|\le|\lambda|\,\mathsf a^2e^{-g_1r/4}A_1^4\,\nu\).

*The good point.* Let \(\operatorname{diam}<r\) and \(\sigma\ne0\). Then some \(y_i\in\mathcal A\) and some \(y_k\notin\mathcal A\). A path from \(y_i\) to \(y_k\) inside the coordinate box spanned by these two points contains two consecutive points, one in \(\mathcal A\) and one not. By (A.2) one of them is a good point \(b\). Every coordinate of \(b\) lies between those of \(y_i\) and \(y_k\), so \(|b-y_l|<r\) for all four points \(y_l\). So *every monomial* of \(G_1\) has its own good point at distance less than \(r\) from all its variables.

**5.3 Iteration.** For \(\mathfrak m=a^\alpha\bar a^\beta\) equation (4.1) gives \(\mathfrak m'=-if_{\alpha-\beta}\mathfrak m-i\lambda\mathfrak Q\) with \(\mathfrak Q=\sum_y[\alpha_ya^{\alpha-e_y}\bar a^\beta P_y-\beta_ya^\alpha\bar a^{\beta-e_y}\overline{P_y}]\). The real part is

\[ (\mathrm{Re}\,\mathfrak m)'=f_{\alpha-\beta}\,\mathrm{Im}\,\mathfrak m+\lambda\,\mathrm{Im}\,\mathfrak Q. \tag{A.4}\]

Let \(G_j=\sum g_{\alpha\beta}a^\alpha\bar a^\beta\) have real coefficients and bidegree \((j+1,j+1)\), and let the variables of each monomial have distance less than \(jr\) from a good point \(b\) of this monomial. If \(\alpha=\beta\), then \(\mathfrak m=|a^\alpha|^2\) is real and does not contribute to \(\mathrm{Im}\,G_j\). *This is the whole treatment of the resonant monomials.* If \(\alpha\ne\beta\) and \(j\le K\), then \(0<|\alpha-\beta|_1\le2(j+1)\le2K+2=m\) and \(jr\le R\), so \(|f_{\alpha-\beta}|>\kappa\) by (3.1). Put

\[ U_j=-\sum_{\alpha\ne\beta}\frac{g_{\alpha\beta}}{f_{\alpha-\beta}}\,\mathrm{Re}\,\mathfrak m,\qquad G_{j+1}=-\lambda\sum_{\alpha\ne\beta}\frac{g_{\alpha\beta}}{f_{\alpha-\beta}}\,\mathfrak Q^\bullet,\qquad E_j=-\lambda\sum_{\alpha\ne\beta}\frac{g_{\alpha\beta}}{f_{\alpha-\beta}}\,\mathrm{Im}(\mathfrak Q-\mathfrak Q^\bullet), \]

where \(\mathfrak Q^\bullet\) contains only the part \(P_y^\bullet\) of \(P_y\) with \(\operatorname{diam}<r\). By (A.4) \(\mathrm{Im}\,G_j=-U_j'+\mathrm{Im}\,G_{j+1}+E_j\). \(G_{j+1}\) has real coefficients again, because \(c\) and \(f\) are real. Its bidegree is \((j+2,j+2)\), and its variables have distance less than \((j+1)r\) from \(b\). So

\[ \Bigl(\mathcal N+\sum_{j=1}^KU_j\Bigr)'=\mathrm{Im}\,G_{K+1}+\sum_{j=1}^KE_j+F. \tag{A.5}\]

**5.4 Bounds.** Let \(w=2(K+1)|\lambda|A_1^4\mathsf a^2/\kappa\le\frac12\) and \(\gamma_0=\frac{n_{\mathcal A}\mathsf a^2}{2(K+1)}\). If \(\sigma\ne0\) and \(\operatorname{diam}<r\), then \(y_0\) is one of the \(n_{\mathcal A}\) points. So \(\|G_1\|\le n_{\mathcal A}|\lambda|A_1^4\). Moreover \(\|G_{j+1}\|\le2(j+1)|\lambda|A_1^4\kappa^{-1}\|G_j\|\). Hence \(\|G_j\|\,\mathsf a^{2j+2}\le\kappa\gamma_0w^j\), and with (A.1)

\[ |U_j|\le\gamma_0w^j,\qquad|\mathrm{Im}\,G_{K+1}|\le\kappa\gamma_0w^{K+1},\qquad|E_j|\le\kappa\gamma_0w^{j+1}e^{-g_1r/4}. \]

So for \(t_1,t_2\in\mathcal J\)

\[ |\mathcal N(t_2)-\mathcal N(t_1)|\le n_{\mathcal A}\mathsf a^2w+|t_2-t_1|\Bigl[\kappa\,n_{\mathcal A}\mathsf a^2w^{K+1}+e^{-g_1r/4}\mathsf a^2\bigl(A_1^4|\lambda|\nu+n_{\mathcal A}\bigr)\Bigr]. \tag{A.6}\]

**5.5 Lemma 5 from (A.6).** Take the parameters (5.1) (with \(C_3\ge1\), so \(e^{-g_1r/4}\le\mu^K\)), \(t_1,t_2,z\) as in the proof of Lemma 5, \(\mathsf a=A_1\mu^{1/2}\) and \(\mathcal A=\{y:d_z(y)\le r\}\). By Lemma 4 the set \(\mathcal A\) is finite, satisfies (A.2) and contains all \(y\) with \(|y-z|\le r\). \(n_{\mathcal A}\le\mu^{-1/8}\) and \(w=2(K+1)|\lambda|A_1^6\mu^{3/4}\le\mu^{5/8}\) for small \(\mu\). For \(|t_2-t_1|\le\mu^{-K/2}\) the terms of (A.6) are at most constants times

\[ \mu^{\frac32},\qquad\mu^{\frac K8+\frac74},\qquad\mu^{\frac K2+\frac78}. \]

So the difference is at most \(\frac\mu8\) for small \(\mu\). As in the note \(\mathcal N(t_1)\ge\frac\mu2\) and \(\mathcal N(t_2)\le n_{\mathcal A}A_1^2\mu^2\le\frac\mu8\), a contradiction. The first two exponents are those of the note, the third one is slightly better. \(\square\)

**5.6 Dimension one without Lemma 4.** For \(D=1\) take good points \(b_1\in[z-r-Q,z-r]\) and \(b_2\in[z+r+1,z+r+1+Q]\). They exist by Lemma 3, because \(Q+1\) consecutive integers in \(\Lambda_\ell(z)\) cannot all be bad, and \(r+1+Q\le Q^2=\ell\). The set \(\mathcal A=\{b_1,\dots,b_2-1\}\) satisfies (A.2). So the distance \(d_z\) is not needed.

**5.7 Weights (sketch, not needed for a verdict).** With \(W\) in place of \(\chi\), (A.3) holds with \(\sigma=W(y_0)+W(y_3)-W(y_1)-W(y_2)\). If one groups the monomials by \(y_0\), then \(|\sigma|\le2\operatorname{osc}(y_0)\), (W1) gives the good points as above, and Step 4 of the note with \(y_0\) in place of \(x\) gives Proposition 2 again. The far part is bounded with (W2), with \(e^{-g_1r/16}\) in place of \(\eta\); this changes only the constant in the choice of \(r\).

*General \(p\).* The factor in (A.3) is \(\frac\lambda{p+1}\), and the sums run over \((2p+2)\)-tuples.

## 6. Computer checks

They are not a part of any proof. Scripts and outputs are in `checks/maryland-model-b`. All of them passed.

| Script | What it tests | Outcome |
|---|---|---|
| `exact49.py` | *exact* arithmetic over \(\mathbb Q(i)\) with a rational orthogonal matrix, rational energies and weights: (4.3), \(J_j^*=-J_j\), \(U_j^*=U_j\), no resonant monomials, bidegrees, supports, (4.8), (4.9), for \((N,p,K,r)=(4,1,1,2),(4,1,2,2),(5,1,2,2),(4,1,2,3),(3,1,3,2),(4,2,1,2),(3,2,2,2)\) (\(N\) sites) | all identities exact |
| `lemma4.py` | Lemma 4 (a), (b), (c) by shortest paths, \(D=1,2\), \(Q=2,3,5\), with random, clustered and adversarial bad sets that satisfy the conclusion of Lemma 3 | no violation at 491230 points |
| `prop2_numeric.py` | Maryland operator, \(D=1\), \(g=2\), \(\varepsilon=\frac14\), golden mean, \(p=1\), \(K=2\), \(r=2\), good points from (3.1), weights of 6.1 with \(q=1,2,3.7,12\) | (4.4)–(4.6) and all bounds of Proposition 2 hold; (4.9) with relative error at most \(10^{-13}\); every divisor has a good point \(b\) with \(|b-x|<r\) |
| `weights63.py` | (6.3) for \(q\) from 1 to 1000; (W2), (W3) for the weights of 6.1 with random functions \(d\) that are 1-Lipschitz | no violation; the norms are below \(1+\frac{C_2}{2R}\) |
| `second_derivation.py` | (A.5) integrated along a numerical solution, with supports, divisors and the recursion for the norms; \(D=1\), \(\theta=0.1234567\) and \(\theta=0\), \((K,r)\) up to \((3,2)\) and \((2,3)\). Eight runs with a large amplitude (\(w>\frac12\)) test the identity only. Six runs with \(w=0.4\) also test all bounds of 5.4 | the two sides of (A.5) differ by at most \(5\cdot10^{-15}\); the bounds hold with much room |
| `second_derivation_2d.py` | the same for \(D=2\), \(K=1\), \(r=2\), with the set \(\{d_0\le2\}\), \(\theta=0.1234567\) and \(\theta=0\) (identity only) | the two sides differ by at most \(5\cdot10^{-15}\); each of the 4172 (1152) quadruples that are cut has a good point as in 5.2 |

In the last two scripts "good" is (3.1) with the radius \(Kr\), because 5.3 needs no more. At \(\theta=0\) the exact resonances \(E_{-y}=-E_y\) are visible: all points near 0 are bad, and the cuts have to be taken away from 0, exactly as the note says. From the second order on, resonant monomials with nonzero coefficients occur in my scheme; they are real and drop out, as in 5.3.

## 7. Literature

**Is a result like Theorem 2 or Theorem 3 already known?** I found none. I searched arXiv, Crossref, OpenAlex, Semantic Scholar and zbMATH Open (last query on 31 December 2026, UTC). For a quasi-periodic potential, linear hopping and a nonlinearity that does not decay in space I found no bound for the maximum, the participation number or a moment that holds for all times and general data and is better than the ballistic one. The nearest results are:

- [DGHH] ([arXiv:2502.02344v1](https://arxiv.org/abs/2502.02344v1), 4 February 2025), Theorem 1: \(M(t)\ge e^{-2(\ln t)^{3/4}}\) for a random potential, \(D=1\), quartic nearest-neighbour coupling, no linear hopping.
- The notes [G], [M], [H] of the same folder, for random potentials.
- Results for long finite times: [CSW] ([arXiv:2309.15706v1](https://arxiv.org/abs/2309.15706v1)), [CZ] ([arXiv:2605.16624v1](https://arxiv.org/abs/2605.16624v1)), [MSWZ] ([arXiv:2612.26818v1](https://arxiv.org/abs/2612.26818v1)), [WZ], Cong–Sun–Zhang–Zhao, and the missing paper of F1.
- Special solutions for all times: [LSZ] ([arXiv:2502.16397v1](https://arxiv.org/abs/2502.16397v1)), [GZ].

A preprint that claimed a power bound for all times in the random case, H. Cong and Y. Shi, [arXiv:2008.10171](https://arxiv.org/abs/2008.10171), was withdrawn on 6 March 2023. It does not concern this note.

**Quotations.** I compared the following with the sources at the places that the note cites, and they are correct: [BW] (1.4); [LSZ] Theorems 1.1, 2.4, Remark 2.4 (2), Section 1.3; [CZ] version 1, Theorem 1.1, Remark 4.2, Lemmas 4.3 and B.1 (version 2, of 19 May 2026, is the withdrawal; its comment says that a submitted preprint covers the result); [MSWZ] Section 1.1, Theorem 1.2, Lemma 4.2; [CSW] Theorem 1.1; [WZ] introduction and Theorem 1.1 (the public part); [ZZ] and [GZ] abstracts; [DGHH] Theorem 1, Sections 4.2 and 6; [DHP] ([arXiv:2308.11243v2](https://arxiv.org/abs/2308.11243v2)) Sections 4.1, 4.2; [Huv] ([arXiv:1203.3587v5](https://arxiv.org/abs/1203.3587v5)) Sections 4.1, 4.2; [JL] ([arXiv:1611.10027v1](https://arxiv.org/abs/1611.10027v1)) Theorem 1.1, Remarks 1.3, 1.4; [KKFA] ([arXiv:0710.2621v1](https://arxiv.org/abs/0710.2621v1)); [LL] ([arXiv:1206.0833v2](https://arxiv.org/abs/1206.0833v2)) abstract and Section V; [G, Section 9.2], [M, Sections 2 to 4], [H]. The bibliographic data of the reference list agree with Crossref.

**The credit for the scheme** is fair: the increasing order and the removal of the resonant terms by an antisymmetry are in [DGHH, Sections 4.2 and 6], the use in the basis of eigenmodes is in [DHP, Sections 4.1 and 4.2], and the parity argument is in [Huv, Section 4.1].

## 8. What I could not open, and limits

- I found no open full text of Cong–Sun–Zhang–Zhao (J. Differential Equations 490 (2027) 114957), Cong–Cui–Shi–Zhang (F1), [ZZ] and [GZ], nor of the proofs in [WZ]. So I could not check the places that the note cites inside [GZ] (Theorem 1, Lemma 3.1, Appendix A). For [BLS], [FP], [KPS] and [Si], which belong to the linear part, I checked only the bibliographic data.
- A search cannot prove novelty. The words "as far as I could find" in 7.4 are right and should stay.
- I did not audit Sections 1, 2 and 7.1, nor the proofs of Theorem 1 and Lemma 3. All verdicts above are conditional on them.
- Explicit constants were not optimized. I only checked that they exist and what they depend on.
