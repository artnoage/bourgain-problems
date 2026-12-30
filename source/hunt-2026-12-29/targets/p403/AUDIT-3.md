*Report of an independent AI agent (Grok Bot using Grok Build) on `NOTE-2-SECOND-PROOF.md`. No human has checked it.*

# Referee report on `NOTE-2-SECOND-PROOF.md` (p403)

30 December 2026. Object: `NOTE-2-SECOND-PROOF.md`, 661 lines, sha256 `de95bf3808abef44f268544670852e63a6ef3cb25bbf55b4ddd7715b57b74947` (checked after copying and again before writing this report). References [B], [BL], [CD], [D], [DGL], [H], [AKM] are those of the text; in addition [KL] = J. Kim, M. Lemm, arXiv:1804.10260, and [DLP] = M. Duerinckx, M. Lemm, F. Pagano, arXiv:2406.09909v1 (14 June 2024).

## 0. Verdict

| Statement | Verdict |
|---|---|
| Theorem 1 (expansion to order \(2d\), error \(C_\eta\lvert p\rvert^{2d-\eta}\)) | **VALID** |
| Theorem 2 (error \(C\lvert p\rvert^{2d}\log(2+1/\lvert p\rvert)\)) | **VALID** |
| Corollary 3 (homogenized equations to order \(2d\)) | **VALID** |
| Theorem 4 (the logarithm cannot be removed) | **VALID** |

I found no false mathematical statement, no gap and no step that needs a repair. The findings in Section 2 are cosmetic or concern attributions; none of them touches a proof. One of them, F8, should be corrected before the text is shown to anyone: an earlier manuscript on the Gaussian case is not cited, and one historical sentence in Section 11 is therefore too strong. Section 5 gives a second derivation of the key estimate of Theorem 2 (a continuous flow in the scale). Section 6 gives a second derivation of Theorem 4 with real small contrast only; it uses neither the complex contrast of Lemma 10.1, nor the bootstrap of Section 3, nor Lemma 9.3. Both agree with the text, including the constant in front of the logarithm.

## 1. What was done

1. Eight complete line-by-line readings: four before the verdict was written down, one while this report was checked, and three after the other documents of the project had been opened. Each time every lemma, proposition and theorem was re-derived, not only read.
2. Exact tests in rational arithmetic of all algebraic identities, real and complex contrast (Section 7), and floating point tests of the logarithm for \(d=2\) and \(d=3\) and of the fluctuation bounds for \(d=2\) (Section 8). All scripts are my own.
3. Comparison of Section 11 with the sources (Section 9), and a short search for prior results.
4. `NOTE-1-FIRST-PROOF.md`, `AUDIT-1.md` and `AUDIT-2.md` were opened only after Sections 0–9 had been written and a first version of this report had been stored. The comparison is in Section 10. It changed no verdict. It led to finding F8 and to the sentences in Sections 0 and 9 that refer to it. The tests t4 and n5 were added after that first version and before the opening (n5 was still running while I read); t5 belongs to Section 10.

Limits. This is a check by one reader. The numerical tests are evidence, not proof. [H] and [BL] were read for the attributions; I did not referee them, and the text does not use them. "New" in Section 9 means: not found in the sources listed there, in arXiv and Hexagon searches for "Bourgain–Spencer" and "averaged Green's function", and in one general web search. This search had missed the manuscript named in F8.

## 2. Findings

No finding is of the kind "error" or "gap". Severity "cosmetic" means that the mathematics is correct as it stands.

**F1. Section 11, "New (iii)" (attribution, cosmetic).** The text does not say who first pointed at the fourth-order term. [KL, Remark 1.2(ii)] reports a conjecture of T. Spencer that \(-3d\) is the optimal exponent and supports it by the \(n=3\) term of the series, "which is the leading contribution in \(\delta\) when \(x\ne y\)". [BL, Appendix A] starts from this remark. [DLP, Remark 3.3] names the path \((x,y,x,y)\) as the leading term. Suggested addition at the end of "New (iii)":

> The role of the fourth-order term, i.e. of the path \((x,y,x,y)\), and the expected optimality of the exponent \(3d\) were pointed out before by Spencer and by Kim and Lemm [KL, Remark 1.2(ii)], and in [DLP, Remark 3.3].

**F2. Section 11, "Due to others" (attribution, cosmetic).** For Gaussian media the bound without loss \(|\mathcal C-\widetilde{\mathcal C}|\le CL^{-2d}\) on \(|p|\le1/L\) is already [H, Proposition 4.5]. The text cites that proposition only for the structure of the proof of Proposition 4.2, where the bound has a loss. Suggested addition after "has the structure of the proof of [H, Proposition 4.5]":

> For Gaussian media [H, Proposition 4.5] gives this bound without loss; Proposition 8.3(b) is its analogue for general laws.

**F3. Section 11, "The problem and the operator (0.1)" (attribution, cosmetic).** The sentence "Bourgain [B] (after Sigal, as he says there)" is correct (first remark in the introduction of [B] and the beginning of its Section 2). [BL, Section 1] and [DLP, Section 2.2] trace the Fourier approach back to Conlon and Naddaf. One may add: "The Fourier approach goes back to Conlon and Naddaf, see [BL, Section 1]."

**F4. Lemma 10.2(a), "iterated sums, absolutely convergent by Cauchy–Schwarz" (cosmetic).** Correct if the order of summation is understood. More precise:

> (iterated sums, the sum over \(u_{n-2}\) being the innermost one; for fixed values of the outer variables each sum converges absolutely in \(L^2(\Omega)\) by Cauchy–Schwarz, as \(K(\cdot)\in\ell^2\) and \((KQ\beta)^i\delta_ye_l\in\mathcal G\)).

**F5. Notation (cosmetic).** \(L_0\) is the starting scale of Proposition 3.2 and also \(2^0\) in Section 8; \(N\) is an integer in Lemmas 2.5 and 6.1 and an operator in Sections 8 and 9; \(\theta\) is a shift in Lemma 0.1, an exponent in Sections 2–4 and the number \(\frac1{16}\) in Section 8, where Proposition 8.3(b) again uses \(\theta=\frac12\). No ambiguity results, since each symbol is redefined where it is used.

**F6. Section 11, "Not settled" (optional).** The text could mention that some decay of correlations is necessary: for \(d<\gamma<2d\) and every \(s>\gamma\), Y. Hu, hexagon:2612.05313v1, Theorem 1.1, gives media on \(\mathbb R^d\), functions of a Gaussian field with covariance of order \(|x|^{-\gamma}\), for which no expansion of this kind has an error \(O(\varepsilon^s)\).

**F7. Reference [H] (trivial).** The date 20 December 2026 is the one printed in the paper; Hexagon shows 21 December 2026 for version 1.

**F8. Section 11, "Due to others", the sentence "Before [H] the non-perturbative result was the accuracy \(\varepsilon^{d-\eta}\) …" (attribution; to be corrected before the text is shown to anyone).** The sentence is too strong. Kaiwen Jin's manuscript *Bourgain–Spencer accuracy at finite ellipticity contrast* has been public in the GitHub repository MColbrook/AIM since 27 November 2026 ([pull request #204](https://github.com/MColbrook/AIM/pull/204), merged 24 December 2026), that is, before [H]. Its Theorem 1 claims, for the Gaussian media of [H] (\(d\ge2\), \(a=a_0(C_0*\xi)\) on \(\mathbb R^d\)) and every contrast, the error \(C_{f,\eta}\varepsilon^{2d-\eta}\) for every \(0<\eta<1\), by a different method. The pull request calls it "an analytic solution claim awaiting independent mathematical review"; the repository links an audit made by an AI. I read its statement and introduction, not its proof. It treats neither the lattice nor non-Gaussian laws and has no logarithmic rate, so it does not anticipate Theorems 1, 2 and 4. For the lattice the text could also mention that [D, Section 2.1] announces its result for i.i.d. discrete coefficients, and that Y. Gu, arXiv:1601.07958v3 (3 October 2016), Theorems 1.4 and 1.6, gives an expansion of lower order. I learned of the manuscript and of these two places from `AUDIT-1.md` and then checked them at the source. Suggested text:

> Before [H] the best non-perturbative result in the literature known to us was the accuracy \(\varepsilon^{d-\eta}\), in a mixed norm, for coefficients given by a Gaussian field on \(\mathbb R^d\), [D, Theorem 2]; [D, Section 2.1] says that the analysis carries over to i.i.d. discrete coefficients. A manuscript of K. Jin (*Bourgain–Spencer accuracy at finite ellipticity contrast*, GitHub repository MColbrook/AIM, [pull request #204](https://github.com/MColbrook/AIM/pull/204), 27 November 2026, unrefereed) claims the accuracy \(\varepsilon^{2d-\eta}\), \(0<\eta<1\), for the Gaussian media of [H], by a different method. For i.i.d. conductances on \(\mathbb Z^d\) with a logarithmic Sobolev inequality, and for the equation with a mass term, the results of Y. Gu, arXiv:1601.07958v3, Theorems 1.4 and 1.6, imply an expansion of \(\mathbb Eu_\varepsilon\) with error \(o(\varepsilon^n)\) if \(d\ge2n+1\).

## 3. The proof, section by section

What follows are the points where I looked for an error, with the numbers I obtained.

### 3.0 Section 0

* \(\|KQb\|\le q<1\) because \(KQ\) is an orthogonal projection on \(\mathcal G\); so (0.1) converges in norm for every \(\lambda>0\). \(U_yb=bU_y\) uses only stationarity.
* \(\langle g,\mathcal Bg\rangle=\langle g+w,a(g+w)\rangle\) needs \(Pw=0\), \(KQw=w\), \(KQa(g+w)=0\); all three hold. \(\mathcal B\le1\) since \(\mathcal A\ge0\).
* The paragraph on the definition is right: \(\mathbb E[a\nabla u]=\mathcal B\,\mathbb E[\nabla u]\) fixes \(\mathcal B(p)\xi(p)\) and, for self-adjoint \(\mathcal B\), everything except the block \((1-K)\mathcal B(1-K)\).

### 3.1 Section 1

* Lemma 1.1: the shift \(p\to p+i\alpha\), \(|\alpha_i|=1/\tau\), costs the factor \(e^{2td/\tau^2}\le e^{2d}\). (b), (c) follow by Cauchy–Schwarz with \(\sum|x|^{2i}e^{-|x|/\tau}\le C\tau^{d+2i}\). The case \(t\le1\) (small \(L\)) is covered by \(\tau=1\).
* Lemma 1.2: \(\kappa/L\le1/(2\tau)\) for \(t\le2L^2\) needs \(\kappa\le1/(2\sqrt2)\), and \(\frac14\) is smaller. \(\int_0^{2L^2}\max(1,\sqrt t)^{-1}dt\le CL\) cancels the factor \(1/L\).
* (1.3): \(q(1+C_1c_1)\le(1-\lambda)(1+\frac\lambda2)\le1-\frac\lambda2\).
* Lemma 1.3(iv): each factor \(L(i_m-j_m)+x_m'-y_m'\) has norm \(\le L(|i-j|+2)\) on a block; so the derivatives grow like \(C'(C''L)^{|\alpha|}|\alpha|!\). This analyticity in a strip of width \(\sim1/L\) is what Section 6 needs.

### 3.2 Section 2

* Lemma 2.1: \(D(q)\) has the symbol \(q(1-K)+\frac{q}{1-q+qS^2}K\le q/\lambda\), and \(\frac{qS^2}{1-q+qS^2}\le q\) is equivalent to \((1-q)(1-S^2)\ge0\).
* Lemma 2.3: re-derived twice, by the text's route and by expanding \(D'=D(1-\Pi D)^{-1}\). \((M\Pi)^2=\gamma M\Pi\) because \(\Pi(p)\) has rank one; \(1+q/\lambda^2\le\lambda^{-2}\) is \(\lambda^2\le\lambda\). In (2.4) nothing is expanded in the size of \(W\): (2.3) is exact, and \(\Gamma\) contains the full \(D'\).
* Lemma 2.5: only two properties of conditional expectations are used: contraction in \(L^m\), and measurability with respect to \(\mathcal F_{B(z,R_n)}\). No product structure and no density of the law are needed. Cells of side \(R_n=2^nL\), classes modulo \(\lceil\rho\rceil+4\): the \(R_n\)-neighbourhoods of two cells of one class have distance \(\ge(\lceil\rho\rceil+1)R_n>\rho\), also for \(L=1\) and large \(\rho\). The sum over \(n\) converges because \(2^{nd/2}\cdot2^{-nd}=2^{-nd/2}\). (2.5) is symmetrisation, Khinchine and Minkowski in \(L^{m/2}\), \(m\ge2\).

### 3.3 Section 3

* (3.2): \(A^*S_{L'/2}=S_{L/2}\Psi\), \(\Psi=A^*S_r\), \(r^2=\frac14(L'^2-L^2)\), \(r\in[\frac{\sqrt3}4L',\frac12L']\). (3.3) uses \(0\le\Gamma\le\lambda^{-1}\Pi\).
* Proposition 3.1. Linear term: \(L^{d/2}(L'^{-4d}L'^d)^{1/2}=(L/L')^{d/2}L'^{-d}\). Quadratic term: the mean is \(\le f^{2-\theta}L'^{-d}\); the fluctuation is again a sum of localised centred variables with the same gain \((L/L')^{d/2}\). The constant depends on \(d,\lambda,\rho,m,\theta\) only.
* Proposition 3.2. \(\sum_{j<J}\mathcal K_j(0)\le M_{\ell_J}(0)\le q/\lambda\) by monotonicity, because \(\Pi_j(0)=0\); so one \(j<J\) has \(\operatorname{tr}\mathcal K_j(0)\le C\delta\). This is information at \(p=0\) only. It is enough because \(\mathcal K_j\) has Lipschitz constant \(CL'\), while the test fields live on \(|p|\lesssim1/L''\) with \(L'/L''=\delta\). Linear term \(\delta^d\); second part of the quadratic term \((L/L')^d=\delta^d\). \(L^1(\Omega)\)-smallness and the deterministic bound of Lemma 2.2 give \(L^m\)-smallness \(\delta^{1/m}\). \(L_0\) depends on the law, but \(L_0\le C_\delta\); it does not depend on \(m\).
* Proposition 3.3. With \(L_{k+1}=\phi_k^{-2/d}L_k\) both terms of Proposition 3.1 are \(\le C_*\phi_k^{2-\theta}\); \(\sum_{i\ge1}(2-2\theta)^{-i}=(1-2\theta)^{-1}\); final exponent \(\frac d2(1-2\theta)(1-\theta)\ge\frac d2(1-3\theta)\). The interpolation to every \(L\ge2L_0\) is right.

### 3.4 Sections 4 and 5

* Lemma 4.1: (4.1), \(X\mathcal R_0X=QH\) and the third-order resolvent identity re-derived. Because \(PWP=0\), the terms with two and three factors are exactly \(\mathbb E[WHW]\) and \(\mathbb E[WHWHW]\), and the rest is the nonnegative form \(\langle Yg,\mathcal RYg\rangle\).
* Proposition 4.2: the input \(Uv\) depends on \(W\). Step 1 uses Hölder \(L^4\times L^4\to L^2\) in \(\Omega\), so no independence is claimed there. Step 2 has a deterministic input \(h\). The product gives \(f^{(1-\theta)+(1-\theta)^2}\).
* Lemma 5.1: \(H\) is not local (its symbol is discontinuous at \(p=0\)); the decay comes from independence alone. With \(t=\ell/8\) the distances are \(\frac34\ell\) for two factors, and \(\frac14\ell\), \(\frac14\ell\) for the two parts of the three-factor term; all exceed \(\rho\) when \(\ell>4\rho\). The middle factor is split by \(G=\{d_E\le\ell/2\}\), and in each part one *outer* factor is centred and independent of the two others. So \(\widetilde{\mathcal C}_L(p)\) is smooth at \(p=0\) although \(H\) is not.

### 3.5 Sections 6 and 7

* Lemma 6.1: \(N=\lceil\log_2(2C_0/\epsilon)\rceil\) gives the Taylor remainder \(\le\epsilon/2\); \(w\mapsto w^N\mathsf t(\frac12(w+w^{-1}))\) is a polynomial, so the maximum principle applies; Cauchy on circles of radius \(1/N\) gives \(N^\ell\).
* Lemma 6.2: the coefficients are \(\mathcal P_\ell=[F_0]_\ell+\sum_j[\Phi_j]_\ell\). The series converges absolutely for \(\ell\le k-1<s\), so \(\mathcal P_\ell\) does not depend on the scale. The three errors (\(\mathcal B-F_J\); Taylor remainder of \(F_J\); tail of the coefficients) are each \(\le C|p|^s(1+J)^{k+1}\).
* Proposition 6.3: \((1+\widetilde{\mathcal C}T)(F_j-\mathcal B)=(\mathcal C-\widetilde{\mathcal C})(1-T\mathcal A)\), hence the factor 4.
* Section 7: the change from \(p\) to \(\xi(p)\) by \(p_i=-i\log(1+\xi_i)\), the uniqueness (with estimates valid only almost everywhere) and the reality of \(B_\alpha\) are correct.
* Corollary 3: \(K\mathcal B(\sum_mG_m-\mathbb EF)=K\sum_m\mathcal E_mG_m\), \(|\mathcal E_m\hat G_m|\le C|\xi|^{2d-\eta}|\hat f_1|\). Only \(\mathcal B(p)n(p)\) enters. The Remark on the single equation is also correct.

### 3.6 Section 8

* (8.1) by induction from (2.4). Lemma 8.1: \(\sum_i|A_i-1|\le\lambda^{-2}\) by telescoping, so products of any length are bounded; derivatives fall on at most \(|\alpha|\) factors and \(\sum_{i<J}L_i^\mu\le L_J^\mu\).
* Lemma 8.2(b): \(f_{2m}^{2-2\theta'}\le CL_j^{-d+1/16}\) with \(\theta'=\frac1{32d}\), \(\eta=\frac1{64}\) (loss \(\frac1{32}+\frac1{32}\)).
* (8.2): for \(d=2\) the decisive number is \((2-\frac1{16})(\frac{15}{16})^3=1.596>1=\frac d2\); for larger \(d\) the margin grows, since \((\frac{15}{16})^3>\frac12\).
* Proposition 8.3(a): every scale \(j<J\) contributes \(\phi_j^{(1-\theta)^2}L_j^{d/2}\cdot L^{-3d/2}\), a convergent series; so no loss. The localisation bound (second line of (8.4)) was checked separately, including the approximations of \(X''_z\).
* Proposition 8.3(b): \(L^{-d/2}\) from each of the two steps, squared: \(L^{-2d}\).

### 3.7 Section 9

* Lemma 9.1: the composition uses \(L^{2m}\) norms and \(\sum_zw_{n+d+1}(x-z)w_{n+d+1}(z-y)\le CL^dw_n(x-y)\). The truncation \(Z^{[R]}\) is measurable with respect to both \(\mathcal F_{B(x,R/2)}\) and \(\mathcal F_{B(y,R)}\).
* Lemma 9.2, with \(R=\ell/8\): the distances are \(\frac{13}{16}\ell\) (two factors), \(\frac5{16}\ell\) and \(\frac38\ell\) (three factors), all \(>\rho\) for \(\ell>8\rho\). The size bound uses \(\|\widetilde H_2\|_{\ell^2}\le Ch_2L^{-d/2}\), which holds although \(\widetilde H_2\) has no pointwise decay.
* Lemma 9.3: (a)–(d) re-derived by hand and tested exactly. The point is (d): \(\widehat\Pi+H''-H\) is not merely bounded by \(S_L^2\) but by \(CL^{-d}S_L^2\).
* Proposition 9.4: sizes of the terms in (c): first term \(L^{-d}\cdot L^{-2d}\); second and third smaller by \(L^{-d/2}\); every other term has total order \(\ge4\), i.e. \(L^{-d-4d/2}=L^{-3d}\); \(\mathcal S\widehat\Pi\Sigma\) is \(L^{-2d}L^{-2d}L^{d}=L^{-3d}\). So \(\mathcal D\) and its derivatives are \(O(L^{-2d+|\alpha|})\).
* Proof of Theorem 2: \((1+\widetilde{\mathcal C}'T')(F_j-F_{j+1})=\mathcal DE_j\); then \(J\) scales contribute \(C|p|^{2d}\) each.

### 3.8 Section 10

* Lemma 10.1: I listed every use of positivity in Sections 1–9: Lemma 2.1; the inequality in (2.2) (used only in Proposition 3.2); \(0\le\Gamma\le\lambda^{-1}\Pi\) in (3.3) and Lemma 8.2(b); \(1\le\mathcal R\le\lambda^{-1}\); \(\mu'\ge\mu_+\) in Lemma 9.3(d); \(|1-T\mathcal A|\le2\). Each is replaced in (i)–(v). The denominators are \(\ge\frac34\), \(\ge\frac34\) and \(\ge\frac34/\frac54=\frac35\). Proposition 3.2 is replaced by \(f_2(1)\le|\mathfrak z|\), and \(f_m\le f_2^{2/m}\) then gives the start for every \(m\). \(\mathfrak z_0\) depends on \(d\) only.
* Analyticity: \([F_J]_\ell\) is analytic in \(\mathfrak z\) because the kernels of \(M_L\) and \(\widetilde{\mathcal C}_L\) decay exponentially, uniformly in \(\mathfrak z\); the limit \(J\to\infty\) is uniform by (9.1). The null set is handled by a countable dense set of \(\mathfrak z\).
* Lemma 10.2(a): for \(x\ne y\) both \(x\) and \(y\) must occur among \(u_1,\dots,u_{n-2}\); so \(n\ge4\), and for \(n=4\) the order \((x,y)\) gives 0, the order \((y,x)\) gives \(v^2\).
* Lemma 10.2(b): \(K_0=c_d|x|^{-d}(1-d\,\omega\omega^T)\) has the eigenvalues \(1-d\) and \(1\), so \(K_0^3=c_d^3|x|^{-3d}(1-(1+(d-1)^3)\omega\omega^T)\). With \(\int(e\cdot\omega)^{2d+2}/\int(e\cdot\omega)^{2d}=\frac{2d+1}{3d}\) one gets \(\kappa_d<0\) for every \(d\ge2\), since \((1+(d-1)^3)(2d+1)\ge2(2d+1)>3d\). For \(d=1\) the formula gives \(\kappa_1=0\), as it must, because then \(K=1\) and \(\mathcal B\) is constant. Values: \(\kappa_2=-\pi/2\), \(\kappa_3=-24\pi/7\).
* Proof of Theorem 4: \(R^{(0)}=\dots=R^{(3)}=0\); \(R^{(4)}=-v^2(\hat h-\tau)+O(|p|^{2d})\); \(\sum_{n\ge5}\delta^n|R^{(n)}|\le C\delta^5|p|^{2d}\log\) with \(C=C(d)\). So \(\delta_0=c(d)v^2\) works for every law with \(v>0\), in particular for two-valued laws. The second statement was re-derived: \(|n^*\mathcal E_0\hat G_0|\ge|n^*\mathcal E_0n||n^*\hat f_1|\) because \(n^*B_0n\le1\), and the terms with \(m\ge1\) are \(O(|p|^{2d})\).

### 3.9 The cross-cutting questions

* **Independence** is used at four places only: Lemma 2.5, Lemma 5.1, Lemma 9.2 (always for sets at distance \(>\rho\), distances above), and Lemma 10.2(a) (i.i.d.).
* **Constants**: Theorem 1: \(d,\lambda,\rho,\eta\). Theorem 2: \(d,\lambda,\rho\); all auxiliary exponents (\(\theta=\frac1{16}\), \(\theta'=\frac1{32d}\), \(\eta=\frac1{64}\)) are fixed. Finitely many moments and derivatives are used, their number depending on \(d\). Theorem 4: \(\mathfrak z_0,C,C'\) depend on \(d\); \(\delta_0\) on \(d,v\); \(c,r\) on \(d,v,\delta\).
* **Limits**: the Neumann series converge in norm; expectations are of bounded operators; sums over sites converge absolutely in \(L^m\); \(\lim_J[F_J]_\ell\) converges absolutely; the exceptional sets are countable unions of null sets.
* **Moment inequalities**: Khinchine (only in (2.5), with \(m\ge2\), so that Minkowski's inequality in \(L^{m/2}\) is available), contraction of conditional expectations, interpolation between \(L^m\) and \(L^\infty\), Hölder in \(\Omega\) together with Young's inequality in \(\mathbb Z^d\).
* **\(d=2\)**: enters critically only in (8.2) and in \(\kappa_d<0\); both hold.
* **Laws without smoothness**: no derivative with respect to the field is taken anywhere. Two-valued fields are allowed.
* **Small \(L\)**: all statements at \(L=1\) are trivial bounds (\(f_m\le1\), Lemma 2.2), and Lemma 1.1 is uniform for \(t\to0\).

## 4. Answers to the points (a)–(g)

**(a) Definition of the averaged operator.** Correct and discussed openly in the text. (0.1) fixes the full matrix. Theorems 1 and 2 are about this matrix; Corollary 3 depends only on \(\mathcal B(p)\xi(p)\), which is determined by \(\mathbb E[a\nabla u]=\mathcal B\,\mathbb E[\nabla u]\). The lower bound (10.1) is for \(e^T\mathcal E_0e\), which differs from \(n^*\mathcal E_0n\) only by \(O(|p|^{2d+1}\log(1/|p|))\); so Theorem 4 does not depend on the choice either.

**(b) Identity (2.3), recursion, start, bootstrap.** Correct (3.2, 3.3 above). The start needs neither smoothness of the law nor small contrast.

**(c) Four-factor expansion and locality.** Correct (3.4 above).

**(d) From all scales to one expansion.** Correct. The coefficients are limits of absolutely convergent telescoping sums for \(\ell<2d\). At \(\ell=2d\) the sum is \(\sum_j1\), and this is where the logarithm appears.

**(e) Estimates without loss.** Correct. The loss of Proposition 3.3 at the small scale \(L_j\) is beaten by the central limit gain \((L_j/L)^{d/2}\) between the scales \(L_j\) and \(L\).

**(f) Exact comparison, one power of the logarithm.** Correct. The terms with two and three factors are individually of size \(L^{-2d}\) and \(L^{-5d/2}\) (kernels), too large for (9.1); by Lemma 9.3 they cancel up to \(L^{-3d}\).

**(g) Section 10.** Correct for every \(d\ge2\) and every non-constant i.i.d. scalar law with values in \([0,1]\). The higher orders in \(\delta\) cannot cancel the logarithm of order \(\delta^4\), because they are bounded by \(C(d)\delta^5|p|^{2d}\log\).

## 5. Second derivation of the key estimate of Theorem 2: a flow in the scale

This replaces Lemma 9.3, Proposition 9.4 and the comparison of \(F_j\) and \(F_{j+1}\). It uses Proposition 8.3, Lemmas 9.1, 9.2, (5.2) and Lemma 4.1(a), and the abbreviation \(V^\natural\) for the kernel of \(S_{L/2}VS_{L/2}\). The mechanism (cancellation of the terms with two and three factors) is the same as in Section 9; the algebra is different and shorter, and it was tested separately (Section 7, test t3).

**Flow equations.** Let \(s=L^2\ge1\), a dot is \(d/ds\), \(S^2=e^{-2s|\xi|^2}\), \(T=K(1-S^2)\). Then \(\dot T=\tau K\), \(\tau=2|\xi|^2S^2\), i.e. \(\dot T=2\xi\xi^*S^2\). For \(D=b(1-Tb)^{-1}\) we have \(\dot D=D\dot TD\); with \(M=\mathbb ED\), \(W=D-M\) and \(R^\circ=R-\mathbb ER\)
\[
\dot M=M\dot TM+\mathbb E[W\dot TW],\qquad \dot W=M\dot TW+W\dot TM+(W\dot TW)^\circ. \tag{5.a}
\]
Let \(\mu=n^*Mn\), \(\nu=n^*\mathbb E[W\dot TW]n\). Then \(\dot\mu=\tau\mu^2+\nu\). Further \(H=hK\) with \(1/h=S^{-2}-\mu\), and \((S^{-2})^{\textstyle\cdot}=\tau S^{-4}\); so, using \(S^{-4}-\mu^2=h^{-2}+2\mu h^{-1}\),
\[
\dot h=-h^2(\tau S^{-4}-\tau\mu^2-\nu)=-\tau(1+2\mu h)+h^2\nu .
\]
As \(\dot TMH=HM\dot T=\tau\mu hK\), this gives
\[
\dot T+\dot TMH+HM\dot T+\dot H=h^2\nu K=:\mathcal Y=H\,\mathbb E[W\dot TW]\,H . \tag{5.b}
\]
Differentiate \(\widetilde{\mathcal C}=M+\mathbb E[WHW]+\mathbb E[WHWHW]\), insert (5.a) and collect. The terms with two factors are \(\mathbb E[W(\dot T+\dot TMH+HM\dot T+\dot H)W]\), those with three factors are \(\mathbb E[W(\cdots)WHW]+\mathbb E[WHW(\cdots)W]\) with the same bracket. With \(\Sigma=\widetilde{\mathcal C}-M\) one gets
\[
\dot{\widetilde{\mathcal C}}=\widetilde{\mathcal C}\dot T\widetilde{\mathcal C}+\mathcal E,
\]
\[
\begin{aligned}
\mathcal E={}&-\Sigma\dot T\Sigma+\mathbb E[W\mathcal YW]+\mathbb E[W\mathcal YWHW]+\mathbb E[WHW\mathcal YW]\\
&+\mathbb E[(W\dot TW)^\circ HWHW]+\mathbb E[WH(W\dot TW)^\circ HW]+\mathbb E[WHWH(W\dot TW)^\circ].
\end{aligned} \tag{5.c}
\]
For \(\mathbf A_s:=(1+\widetilde{\mathcal C}T)^{-1}\widetilde{\mathcal C}=1-F\) the Riccati term drops out:
\[
\dot{\mathbf A}_s=(1+\widetilde{\mathcal C}T)^{-1}\,\mathcal E\,(1+T\widetilde{\mathcal C})^{-1}. \tag{5.d}
\]
(For the exact \(\mathcal C\) one has \(\dot{\mathcal C}=\mathcal C\dot T\mathcal C\), i.e. \(\mathcal E=0\).)

**Size of \(\mathcal E\).** Proposition 8.3(a) holds for all real \(L\ge1\): repeat its proof with the scales \(L_j=2^jL_0\), \(L_0\in[1,2)\), \(L_{-1}:=L_0\), instead of \(2^j\). Write \(\dot T=S_{L/2}\dot T_\bullet S_{L/2}\), \(\dot T_\bullet=2\xi\xi^*e^{-\frac32L^2|\xi|^2}\); its kernel is \(\le C_nL^{-2-d}w_n\). Hence \((W\dot TW)^\natural=Z_L\circ\dot T_\bullet\circ Z_L\) is \(L^{-2}\) times a kernel of order 2. So \(S_{L/2}^2|\mathbb E[W\dot TW]|\le CL^{-2-d}\), and with \(h\le S_L^2/\lambda\)
\[
|\mathcal Y|\le CL^{-2-d}S_L^2 .
\]
By Lemma 9.2, \(\mathbb E[W\mathcal YW]^\natural\) is \(\le C_nL^{-2-d}L^{-2d}w_n\); the two following terms are smaller by \(L^{-d/2}\); the last three terms have total order 4 and the factor \(L^{-2}\), so they are \(\le C_nL^{-2-3d}w_n\); and \((\Sigma\dot T\Sigma)^\natural=\Sigma^\natural\circ\dot T_\bullet\circ\Sigma^\natural\le C_nL^{-2d}L^{-2-d}L^{-2d}L^{2d}w_n\). Altogether
\[
|\mathcal E^\natural(x)|\le C_nL^{-2-3d}w_n(x),\qquad\text{so}\qquad |\partial^\alpha\dot{\mathbf A}_s(p)|\le C_\alpha s^{-1-d+|\alpha|/2}\quad(|p|\le2\gamma_0s^{-1/2}), \tag{5.e}
\]
with \(\gamma_0\) as in Proposition 6.3 (there \(|\widetilde{\mathcal C}T|\le\frac12\)).

**Conclusion.** Let \([\,\cdot\,]_\ell\) be the homogeneous part of degree \(\ell\) of the Taylor series at \(p=0\). For \(0<|p|\le\gamma_0/2\) let \(R\ge1\) be dyadic with \(\frac{\gamma_0}{2|p|}<R\le\frac{\gamma_0}{|p|}\). Then \(\mathbf A_{R^2}(p)=\mathbf A_1(p)+\int_1^{R^2}\dot{\mathbf A}_s(p)\,ds\), and:

* Taylor remainder of order \(2d\): \(\le C|p|^{2d}\big(1+\int_1^{R^2}s^{-1-d+d}ds\big)=C|p|^{2d}(1+2\log R)\). This is the only logarithm.
* For \(\ell<2d\): \(\mathcal Q_\ell:=[\mathbf A_1]_\ell+\int_1^\infty[\dot{\mathbf A}_s]_\ell\,ds\) converges absolutely, and the tail is \(\le C\int_{R^2}^\infty s^{-1-d+\ell/2}ds\,|p|^\ell\le C|p|^{2d}\).
* \(|\mathcal A(p)-\mathbf A_{R^2}(p)|\le4|\mathcal C_R(p)-\widetilde{\mathcal C}_R(p)|\le CR^{-2d}\le C|p|^{2d}\) for a.e. \(p\) (Proposition 8.3(b), only dyadic \(R\)).

So \(|\mathcal A(p)-\sum_{\ell<2d}\mathcal Q_\ell(p)|\le C|p|^{2d}\log(2+1/|p|)\), which is Theorem 2. Integrating (5.e) over \([L^2,4L^2]\) gives (9.1) again. ∎

## 6. Second derivation of Theorem 4: real small contrast only

Here \(\beta(x)\) are i.i.d. with values in \([0,1]\) and variance \(v\); \(b=\delta\beta\), \(0<\delta\le\delta_*(d)\), \(\rho=0\), \(\lambda=\frac12\) in the definition of \(c_1\). Constants depend on \(d\) only. The derivation does not use Sections 2–3 of the text (except Lemma 2.5), Section 8 (except the short proof of 8.3(b)), Lemma 9.3 or Lemma 10.1.

**Step 1 (annealed pointwise bound without loss).** For \(2\le p\le16\), all \(L\ge1\) and all \(y,z\), the field \(u_y:=(1-T_Lb)^{-1}S_{L/2}\delta_ye_k\) satisfies
\[
\|u_y(z)\|_{L^p(\Omega)}\le CL^{-d}e^{-c_1|z-y|/L},\qquad \|(u_y-S_{L/2}\delta_ye_k)(z)\|_{L^p(\Omega)}\le C\delta L^{-d}e^{-c_1|z-y|/L}. \tag{6.a}
\]
*Proof.* \(K\) is bounded on \(\ell^p(\mathbb Z^d)\) (discrete Calderón–Zygmund theory), and \(S_L^2\) is convolution with a probability kernel; so \(\|T_L\|_{\ell^p\to\ell^p}\le2\|K\|_{\ell^p\to\ell^p}\). The proof of Lemma 1.2 bounds row and column sums, so \(\|e^\varphi T_Le^{-\varphi}-T_L\|_{\ell^p\to\ell^p}\le C\) for \(L\)-admissible \(\varphi\). Hence for \(\delta\le\delta_*\) and every realisation \(\|e^\varphi T_Lbe^{-\varphi}\|_{\ell^p\to\ell^p}\le C\delta\le\frac12\) and
\[
\|e^\varphi(1-T_Lb)^{-1}g\|_{\ell^p}\le2\|e^\varphi g\|_{\ell^p}. \tag{6.b}
\]
Write \(S_{L/2}=S_{L/4}S_{\sqrt3L/4}\). Then \(u_y=\sum_{y'}S_{L/4}(y'-y)\tilde u_{y'}\), \(\tilde u_{y'}=(1-T_Lb)^{-1}S_{\sqrt3L/4}\delta_{y'}e_k\). By stationarity \(\mathbb E|\tilde u_{y'}(z)|^p=G(z-y')\). The shift argument of Lemma 1.1 gives \(S_r(x)\le CL^{-d}e^{-|x|/L}\) for \(\frac L4\le r\le L\); so (6.b) with \(\varphi=c_1|\cdot-y'|/L\) (truncated) gives \(\sum_xe^{pc_1|x|/L}G(x)\le CL^{-d(p-1)}\). By Hölder's inequality in \(y'\), \(p'=p/(p-1)\),
\[
\|u_y(z)\|_{L^p}\le\Big(\sum_{y'}\big[S_{L/4}(y'-y)e^{-c_1|z-y'|/L}\big]^{p'}\Big)^{1/p'}\Big(\sum_{y'}e^{pc_1|z-y'|/L}G(z-y')\Big)^{1/p}\le CL^{-d/p}e^{-c_1|z-y|/L}\cdot L^{-d(p-1)/p}.
\]
The second bound follows in the same way from \(u_y-S_{L/2}\delta_ye_k=(1-T_Lb)^{-1}T_LbS_{L/2}\delta_ye_k\). ∎

**Step 2 (resampling one site).** Let \(b^{(z)}\) be \(b\) with \(\beta(z)\) replaced by an independent copy \(\beta'(z)\). From \(D(b)-D(\tilde b)=(1-bT)^{-1}(b-\tilde b)(1-T\tilde b)^{-1}\)
\[
Z_L(x,y)_{kl}-Z_L^{(z)}(x,y)_{kl}=\delta(\beta(z)-\beta'(z))\;u_{x,k}(z)\cdot u_{y,l}^{(z)}(z),
\]
so by (6.a) its \(L^m\) norm is \(\le C\delta L^{-2d}e^{-c_1(|z-x|+|z-y|)/L}\) for \(m\le8\). (Exact test of the identity: t4 in Section 7. Monte Carlo test of Steps 1, 3 and 4: n5 in Section 8.)

**Step 3 (order 1 without loss).** Reveal the sites one after the other. The martingale differences satisfy \(\|\Delta_z\|_{L^m}\le\|Z_L-Z_L^{(z)}\|_{L^m}\). By Burkholder's and Minkowski's inequalities, for \(2\le m\le8\),
\[
\|Z_L(x,y)\|_{L^m}\le C\Big(\sum_z\|Z_L-Z_L^{(z)}\|_{L^m}^2\Big)^{1/2}\le C\delta L^{-3d/2}e^{-c|x-y|/L}.
\]
If the sites of \(B(x,R)\) are revealed first, the same sum over \(|z-x|>R\) bounds \(Z_L-\mathbb E[Z_L|\mathcal F_{B(x,R)}]\) with the additional factor \(e^{-cR/L}\). So \(Z_L\) has order 1 with constants \(O(\delta)\), for every real \(L\ge1\), in the range \(m\le8\) of moments; Section 5 and the proof of Proposition 8.3(b) use no higher ones. This is Proposition 8.3(a) at small contrast, without any iteration over scales. The proof of Proposition 8.3(b) then applies word for word. (With Section 5 this already proves Theorem 2 for i.i.d. scalar laws of small contrast by an independent route.)

**Step 4 (leading order in \(\delta\)).** The second bound in (6.a) and the same martingale argument show that \(Z_L-\delta(\beta^\circ)^\natural\) has order 1 with constants \(O(\delta^2)\), where \(\beta^\circ=\beta-\mathbb E\beta\). Moreover \(|\partial^\alpha M_L|,|\partial^\alpha\widetilde{\mathcal C}_L|\le C_\alpha\delta L^{|\alpha|}\) and \(|H-N_s|\le C\delta S_L^2\), \(N_s:=S_L^2K\). Lemma 9.2 is linear in the constants of each kernel. Inserting this in (5.c) one gets \(\mathcal E=\delta^4\mathcal E_4+O(\delta^5)\), where \(O(\delta^5)\) means: \(\natural\)-kernel \(\le C_n\delta^5L^{-2-3d}w_n\). I compute \(\mathcal E_4(z)\) for \(z=x-y\ne0\); the independence of the \(\beta^\circ(x)\) leaves only pairings.

* \(\mathbb E[\beta^\circ N_s\beta^\circ]=vN_s(0)\), so \(-\Sigma\dot T\Sigma\) contributes \(-v^2N_s(0)\dot T(z)N_s(0)\).
* \(\mathbb E[W\mathcal YW]\) contributes at order \(\delta^4\) a kernel supported at \(z=0\); the other terms with \(\mathcal Y\) are \(O(\delta^5)\).
* \(\mathbb E[(\beta^\circ\dot T\beta^\circ)^\circ N_s\beta^\circ N_s\beta^\circ]\) contributes \(v^2\dot T(z)N_s(-z)N_s(z)\); its mirror image \(v^2N_s(z)N_s(-z)\dot T(z)\).
* The middle term contributes \(v^2N_s(0)\dot T(z)N_s(0)+v^2N_s(z)\dot T(-z)N_s(z)\); the first part cancels the contribution of \(-\Sigma\dot T\Sigma\).

As \(\dot N_s=-\dot T\), for \(z\ne0\)
\[
\mathcal E_4(z)=-v^2\,\frac{d}{ds}\big[N_s(z)N_s(-z)N_s(z)\big]. \tag{6.c}
\]
By (5.d) and \(\widetilde{\mathcal C}=O(\delta)\), \(|\partial^\alpha(\dot{\mathbf A}_s-\delta^4\mathcal E_4)|\le C_\alpha\delta^5s^{-1-d+|\alpha|/2}\) for \(|p|\le2\gamma_0s^{-1/2}\).

**Step 5 (conclusion).** Let \(E_{2d}(t)=e^{-it}-\sum_{k<2d}(-it)^k/k!\), so \(|E_{2d}(t)|\le\min(|t|^{2d},2|t|^{2d-1})\). As in Section 5, with \(R\sim\gamma_0/|p|\),
\[
\mathcal A(p)-\sum_{\ell<2d}\mathcal Q_\ell(p)=\delta^4v^2\sum_{z\ne0}\big[N_1^{(3)}(z)-N_{R^2}^{(3)}(z)\big]E_{2d}(p\cdot z)+O(|p|^{2d})+O\big(\delta^5|p|^{2d}\log R\big),
\]
\(N_s^{(3)}(z):=N_s(z)N_s(-z)N_s(z)\). Here \(N_1^{(3)}(z)-h(z)\), \(h(z)=K(z)K(-z)K(z)\), decays faster than every power, so it contributes \(O(|p|^{2d})\). Since \(|N_{R^2}(z)|\le C\min(R^{-d},|z|^{-d})\), the term with \(N_{R^2}^{(3)}\) is at most
\[
C\sum_{|z|\le R}R^{-3d}(|p||z|)^{2d}+C\sum_{|z|>R}|z|^{-3d}(|p||z|)^{2d-1}\le C|p|^{2d}.
\]
Therefore
\[
\mathcal B(p)-\sum_{|\alpha|<2d}B_\alpha\xi(p)^\alpha=-\delta^4v^2\big(\hat h(p)-\tau(p)\big)+O(|p|^{2d})+O\big(\delta^5|p|^{2d}\log(2+1/|p|)\big), \tag{6.d}
\]
with \(\hat h,\tau\) as in Lemma 10.2(b). By that lemma the longitudinal part is
\[
e^T(\cdots)e=-\frac{(-1)^d}{(2d)!}\,\delta^4v^2\,c_d^3\kappa_d\,|p|^{2d}\log\frac1{|p|}+O(|p|^{2d})+O\big(\delta^5|p|^{2d}\log\tfrac1{|p|}\big),
\]
and \(\kappa_d\ne0\). So Theorem 4 holds with \(\delta_0=c(d)v^2\). For \(d=2\) the leading term is \(+\delta^4v^2|p|^4\log(1/|p|)/(384\pi^2)\), for \(d=3\) it is \(-\delta^4v^2|p|^6\log(1/|p|)/(13440\pi^2)\). ∎

This agrees with the text's \(R^{(4)}=-v^2(\hat h-\tau)+O(|p|^{2d})\) and, for \(d\ge3\), with the kernel in the proof of [BL, Proposition A.1].

## 7. Exact tests (rational arithmetic, no rounding)

Finite tori \((\mathbb Z/N)^2\), finite probability spaces, my own code (`python-flint`). \(S_L^2\) was replaced by functions \((1+t|\xi|^2)^{-1}\), which are rational; all identities use only that the scales are ordered. Positivity was tested by exact elimination.

| Test | Setting | Result |
|---|---|---|
| t1, real | \(N=2\) and \(N=3\), law uniform on the translation orbit of a random matrix field (strongly dependent, not scalar), \(\lambda=\frac14\) | 44 checks each, 0 failures |
| t1, complex contrast with \(\sharp\) | \(N=2\) and \(N=3\) | 30 checks each, 0 failures |
| t2 | i.i.d. scalar \(\beta\), full enumeration: \(3\times3\) torus, 512 configurations, \(P(\beta=0)=\frac14\); \(2\times2\) torus also with a three-valued law | all true |
| t3 | flow equations of Section 5, \(N=2\) and \(N=3\) | all true |
| t4 | resampling identity of Section 6, Step 2, and the formula for \(u_y-S_{L/2}\delta_ye_k\) in Step 1, \(N=2\) and \(N=3\) | all true |
| t5 | (2.3) and the identity (11.4) of `NOTE-1-FIRST-PROOF.md` are the same (Section 10), \(N=2\) and \(N=3\) | all true |

* t1 covers (2.1), Lemma 2.1 with \(D_{L,V}\), (2.2)–(2.4), \(0\le\Gamma\le\lambda^{-1}\Pi\), \(M'-M\ge M\Pi M+\mathbb E[W\Pi W]\), (8.1) with \(J=3\), Lemma 9.3(a)–(d) with all formulas in the proof of (d), \(\lambda\le\mathcal B\le1\), \(\mathbb E[a\nabla u]=\mathcal B\,\mathbb E[\nabla u]\), (4.1), \(X\mathcal R_0X=QH\), Lemma 4.1(a), (b), \(0\le XDX\le q\), and \(\mathcal D=0\) for the exact \(\mathcal C\).
* t2: \(\mathcal A^{(1)},\mathcal A^{(2)},\mathcal A^{(3)}\) vanish off the diagonal; \(\mathcal A^{(4)}(x)=v^2K(x)K(-x)K(x)\); the coefficients of order \(k\le3\) of \(\mathcal C-\widetilde{\mathcal C}\) vanish and that of order 4 is \(v^2N(x)N(-x)N(x)\), \(N=S^2K\); so \((1-F_L)^{(4)}(x)=v^2[K(x)K(-x)K(x)-N(x)N(-x)N(x)]\), \(x\ne0\).
* t3: (5.a), (5.b), (5.c), (5.d); \(\mathcal E^{(k)}=0\) for \(k\le3\); (6.c); the cancellation of \(v^2N(0)\dot T(z)N(0)\).

## 8. Numerical tests (floating point; evidence, not proof)

**n1 (logarithm of Theorem 4 at order \(\delta^4\), \(d=2\)).** \(K\) on \(\mathbb Z^2\) from a one-dimensional integral representation, \(|x|\le1500\). Let \(r(p)=e^T(\hat h(p)-\tau(p))e\). Prediction: \(r(p)/|p|^4\) changes by \(-\frac{\log2}{384\pi^2}\) when \(|p|\) is halved. Ratio of the observed increment to the prediction:

| \(\lvert p\rvert\) | direction 0 | \(\pi/8\) | \(\pi/4\) | 1.0 rad |
|---|---|---|---|---|
| \(2^{-3}\) | 1.0322 | 1.0179 | 0.9941 | 1.0028 |
| \(2^{-5}\) | 1.0028 | 1.0016 | 0.9995 | 1.0003 |
| \(2^{-7}\) | 1.00017 | 1.00010 | 0.99996 | 1.00004 |

**n2 (one logarithm from equal contributions of the scales, \(d=2\)).** The coefficient of \(|p|^{2d}\) in \(e^T(1-F_L)^{(4)}(p)e/v^2\) is \(\frac{(-1)^d}{(2d)!}\sum_xe^T[h-N_LN_L^{-}N_L](x)e\,(e\cdot x)^{2d}\), \(N_L=S_L^2K\), \(N_L^-(x)=N_L(-x)\). For \(d=2\) it should change by \(-\frac{\log2}{384\pi^2}\) when \(L\) is doubled. Observed change divided by this number: 1.071, 1.017, 1.0043, 1.0011, 1.0003, 1.0001 for \(L=2,4,\dots,64\) (axis direction). \(L^6\sup_x|N_L(x)N_L(-x)N_L(x)|\) converges to \(7.87\cdot10^{-6}\), i.e. the exact size \(L^{-3d}\) of a kernel of order 4.

**n4 (the same for \(d=3\)).** Predicted change of the coefficient of \(|p|^6\) per unit of \(\log L\): \(+\frac1{13440\pi^2}=7.539\cdot10^{-6}\). Ratios for \(L=2,4,8\) on a torus of side 256: 1.062, 1.015, 1.005 (axis) and 1.030, 1.008, 1.001 (generic direction). From \(L=16\) on, the finite torus spoils the comparison.

**n3 (Proposition 8.3(a) at strong contrast, \(d=2\), Monte Carlo).** \(a\in\{1,0.1\}\) with probability \(\frac12\), i.i.d., torus of side \(16L\). \(L^3\) times the standard deviation of \(Z_L(0,0)_{11}\): 0.229, 0.155, 0.140, 0.142, 0.146 for \(L=1,2,4,8,16\) (statistical error of the last value about 2 %). The ratio of the \(L^4\) norm to the \(L^2\) norm tends to the Gaussian value \(3^{1/4}=1.316\) (1.088, 1.249, 1.284, 1.298, 1.313). This agrees with the scaling \(L^{-3d/2}\) without loss.

**n5 (Section 6, Steps 1, 3 and 4, \(d=2\), Monte Carlo).** \(\beta\in\{0,1\}\) with probability \(\frac12\), i.i.d. scalar, \(b=\delta\beta\), torus of side \(16L\), 16000 samples for \(L\le2\), then 8000, 4000 and 1600.

| \(\delta\) | quantity | \(L=1\) | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|---|
| 0.5 | \(L^2\sup_z\lVert u_0(z)\rVert_{L^8}\) | 0.535 | 0.499 | 0.437 | 0.430 | 0.430 |
| 0.5 | \(\delta^{-1}L^2\sup_z\lVert(u_0-S_{L/2}\delta_0e_1)(z)\rVert_{L^8}\) | 0.319 | 0.331 | 0.319 | 0.323 | 0.334 |
| 0.5 | \(\delta^{-1}L^3\operatorname{std}Z_L(0,0)_{11}\) | 0.120 | 0.074 | 0.064 | 0.063 | 0.062 |
| 0.5 | \(\delta^{-2}L^3\operatorname{std}(Z_L-\delta(\beta^\circ)^\natural)(0,0)_{11}\) | 0.066 | 0.044 | 0.038 | 0.038 | 0.038 |
| 0.25 | \(L^2\sup_z\lVert u_0(z)\rVert_{L^8}\) | 0.453 | 0.416 | 0.360 | 0.352 | 0.350 |
| 0.25 | \(\delta^{-1}L^2\sup_z\lVert(u_0-S_{L/2}\delta_0e_1)(z)\rVert_{L^8}\) | 0.236 | 0.242 | 0.229 | 0.231 | 0.237 |
| 0.25 | \(\delta^{-1}L^3\operatorname{std}Z_L(0,0)_{11}\) | 0.099 | 0.061 | 0.052 | 0.051 | 0.051 |
| 0.25 | \(\delta^{-2}L^3\operatorname{std}(Z_L-\delta(\beta^\circ)^\natural)(0,0)_{11}\) | 0.050 | 0.032 | 0.028 | 0.028 | 0.027 |
| 0.125 | \(L^2\sup_z\lVert u_0(z)\rVert_{L^8}\) | 0.431 | 0.395 | 0.341 | 0.333 | 0.331 |
| 0.125 | \(\delta^{-1}L^2\sup_z\lVert(u_0-S_{L/2}\delta_0e_1)(z)\rVert_{L^8}\) | 0.210 | 0.214 | 0.202 | 0.203 | 0.208 |
| 0.125 | \(\delta^{-1}L^3\operatorname{std}Z_L(0,0)_{11}\) | 0.093 | 0.057 | 0.049 | 0.048 | 0.048 |
| 0.125 | \(\delta^{-2}L^3\operatorname{std}(Z_L-\delta(\beta^\circ)^\natural)(0,0)_{11}\) | 0.044 | 0.029 | 0.025 | 0.025 | 0.024 |

Every row stays bounded in \(L\), and no row grows when \(\delta\) decreases, as (6.a) and Steps 3 and 4 say. For \(\delta\to0\), \(L\to\infty\) the first row should tend to \(\frac1\pi=0.318\) and the third to \(\frac1{4\pi^{3/2}}=0.0449\).

## 9. Attributions (Section 11 of the text)

I compared each statement with the source at the place cited.

* **[B]** (arXiv:1705.06174v1). Definition (2.5) and the sign misprint are as stated. The credit to Sigal is in the paper.
* **[DGL]** (arXiv:1903.05247v1). Conjecture 1.3, Proposition 2.1 with Step 1 of its proof, and Remark 2.2 are as used. The conjecture there is for \(\mathbb R^d\); the text proves the lattice version and says so.
* **[H]** (hexagon:2612.05308v1). The list of corresponding lemmas is correct. Theorem 1.1 there has the factor \(\log^{2d+1}(2/\varepsilon)\), as stated. The scheme (split of \(K\), four-factor remainder, vanishing of the products of two and three centred factors, two estimates for a deterministic and for a random input, comparison of \(L\) and \(2L\)) is described in the introduction of [H], and the text gives this credit. See F2 for one addition.
* **[BL]** (arXiv:2612.20372v1). Theorem 1.1 (\(d\ge3\), i.i.d. scalar, small \(\delta\)): \(|b_0(x)|\le C_d\delta^4(1+|x|)^{-3d}\). Corollary 1.2: rate \(\varepsilon^{2d}\log(2/\varepsilon)\). Proposition A.1: lower bound for \(|b_0(x)|\), with the kernel \(-\delta^4v^2AA^TA+O(\delta^5|x|^{-3d})\) in its proof and the asymptotics of \(K\). The text reports all this correctly and says that Theorem 4 is not new in substance for \(d\ge3\).
* **[CD]** (arXiv:2610.01656v1), **[D]** (arXiv:2102.06319v2, Theorem 2), **[AKM]** (arXiv:1602.00512v3, Section 1): as stated.

**Is anything claimed as new that is known?** I found nothing. Theorem 1 at every contrast for general laws on \(\mathbb Z^d\), Theorem 2 beyond small contrast, and the lower bound for \(d=2\) are in none of the sources. (Inside the project Theorem 1 is also contained in `NOTE-1-FIRST-PROOF.md`, see Section 10.) [DLP, Section 2.3] says, after quoting [D]: "Any further improvement in the non-perturbative setting, or any argument in favor of optimality, remains an open question." [BL] excludes \(d=2\). [KL, Theorem 1.3] has \(d=2\), with a mass term, but only upper bounds.

**Is any sentence stronger than the theorem behind it?** Not the sentences on the results of the text. The verdict line on top, the sentence before the plan ("for any \(\lambda<1\)") and "Settled" in Section 11 say what is proved, and the text claims neither the pointwise decay \(|x|^{-3d}\) nor the presence of the logarithm for other laws. One historical sentence is too strong, "Before [H] the non-perturbative result was …": see F8 (added after `AUDIT-1.md` had been opened).

## 10. Comparison with the other documents of the project

`NOTE-1-FIRST-PROOF.md` (sha256 `81d19eef9f6805a18896ea9b475450be67518562ce03fb19a7ae11944ae42e30`, the version to which both audits refer; "LR" below), `AUDIT-1.md` and `AUDIT-2.md` were opened after Sections 0–9 had been written.

**Statements.** The operator is the same (LR (1.1) and (0.1) here), and both expansions use the monomials \(\xi(p)^\alpha\); by uniqueness the matrices \(B_\alpha\) are the same.

| | LR | `NOTE-2-SECOND-PROOF.md` |
|---|---|---|
| expansion, all laws on \(\mathbb Z^d\) with finite range of dependence | Theorem 5, error \(C\lvert p\rvert^{2d}\log^{2d+1}\) | Theorem 1, \(C_\eta\lvert p\rvert^{2d-\eta}\); Theorem 2, \(C\lvert p\rvert^{2d}\log\) |
| homogenized equations | Theorem 3 (\(v_n\) there is \(v_{n-1}\) here), \(\log^{2d+1}\) | Corollary 3, \(\log\) |
| kernel bound \(\lvert x\rvert^{-3d}\log^{4d+11}\) | Theorem 2, for functions of i.i.d. variables | not claimed |
| lower bound | not claimed | Theorem 4 |
| media on \(\mathbb R^d\) | Theorems 4 and 5 | not claimed |

The two texts do not contradict each other. In particular Theorem 4 fits LR Theorem 2, because a kernel of size \(|x|^{-3d}\) produces \(|p|^{2d}\log(1/|p|)\).

**Proofs.** Common to both are the scheme of [H] and the change-of-scale identity: LR (11.4) and (2.3) are the same. With \(\mathcal W=(1-W\Pi A)^{-1}W\) one has \(D'=AM+A\mathcal WA^*\), \(\mathcal W=W+W\Gamma W\) and \(\Gamma=\Pi A+\Pi A\,\mathcal W\,\Pi A\) (exact test t5). Different are the start of the iteration (here the monotonicity of \(L\mapsto D_L\) and the choice of a good scale; there power weights and a corridor argument), the moment inequality (Lemma 2.5; LR Lemma 1.4 and (11.3)) and the removal of the loss. If the scale \(L_k\) of LR is \(\sqrt2L\), then \(T_k=T_L\), \(S_k^{1/4}=S_{L/2}\) and \(Z_k=Z_L\). So the bound \(\|Z_L(x,y)\|_{L^m}\le C_{m,n}L^{-3d/2}w_n(x-y)\), the first line of (8.4) in Proposition 8.3(a), is also LR (11.11) with (11.9), and for functions of i.i.d. variables LR Corollary 3.2(c). `AUDIT-1.md` checked the first of these proofs, `AUDIT-2.md` the second, and both accept them. So the bounds of the fluctuations behind Theorem 1 and Corollary 3, and the bound (8.4), on which Theorem 2 rests, have been proved in two different ways. The comparison of the scales in Section 9 and Theorem 4 have no counterpart in LR; for them the second derivations are Sections 5 and 6 above.

**Do the findings of the two audits apply here?** `AUDIT-1.md` (LR Theorems 3 and 5: VALID WITH MINOR FIXES) and `AUDIT-2.md` (LR Theorems 1, 2 and 4: VALID) found no error in a proof. Their corrections of wording concern places without a counterpart in `NOTE-2-SECOND-PROOF.md`: weights that are not truncated, the order in which constants are fixed, the word "equivalently" in LR Theorem 3, measurability on \(\mathbb R^d\). The corrections on the literature in `AUDIT-1.md` led to F8. Two further remarks are optional here: Section 0.1 could say that \(\lambda'\le a\le\Lambda'\) is reduced to the case treated by dividing by \(\Lambda'\); and the exponent \(-3d+\eta\) at small contrast is known also for \(d=2\), by [KL, Theorem 1.3] and [DLP, footnote 2].

**Numbers in the audits that agree with this report.**

* `AUDIT-1.md`, 4.1: \(\sum_{|x|\le R}x_1^4[K(x)K(-x)K(x)]_{11}\) changes by \(-0.0044\) when \(R\) is doubled; prediction \(-\frac{\log2}{16\pi^2}\). This is \(4!\) times the number \(-\frac{\log2}{384\pi^2}\) in n1 and n2, and it is \(c_2^3\kappa_2\log2\) of Lemma 10.2(b).
* `AUDIT-2.md`, 4(h): by exact enumeration the orders 1–3 of the series vanish off the diagonal, and the order 4 is \(v^2K(x)K(x)^tK(x)\), where \(K(x)^t=K(-x)\). This is Lemma 10.2(a) and test t2.
* `AUDIT-2.md`, 4(b): for independent conductances with values 1 and 0.1, \(L^4\) times the remainder at \(p=0\) levels off (0.0045, 0.0048, 0.0048 for \(L=4,8,16\) in the units of LR), as Proposition 8.3(b) says.

**Credit inside the project.** Both texts list the change-of-scale identity and the fluctuation bound without loss among their new points ("New (i)" here, item (6) there). According to its header `NOTE-2-SECOND-PROOF.md` was written from the statement alone. If the two texts are combined, both should be named.

**Effect on this report.** No verdict changed. F8 and the sentences that refer to it were added.

**Correction of my own report.** The first version, stored on 30 December at 00:37 UTC, had the wrong sign of the \(d=3\) coefficient at the end of Section 6. I found this before I opened the other documents. The sign is corrected here; n4 confirms it.

## 11. Files

`REPORT.md`; `checks/`: `common.py`, `t1_identities.py`, `t2_iid_orders.py`, `t3_flow.py`, `n1_log_d2.py`, `n2_scales_d2.py`, `n3_mc_order1.py`, `n4_scales_d3.py`, `n5_annealed_bound.py`, `t4_resampling.py`, `t5_comparison.py` and their outputs `out_*.txt` (for t1, t2, t3 the first number in the file name is \(N\)).
