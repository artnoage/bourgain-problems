*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-ALL-DIMENSIONS.md` (Part I, Sections 1 to 6). The findings are corrected in the published version. sha256 of the original report: 8d37610bdd45fea73ca82461acb5f04d0b545434533cea180c38300b0c8061ab.*

# Audit of `NOTE-ALL-DIMENSIONS.md`: Part I, Sections 1 to 6

Referee A. Date: 30 December 2026.

**Object.** `NOTE-ALL-DIMENSIONS.md` in its first version, 107413 bytes, sha256 `35933828cd0fc23ca0cd1dea225952c9ccf1950aee0fc646eaef3da03c51adca` (checked). **[P]** is the paper `papers/p344-lossless-subcritical-decoupling-paraboloid.tex` (sha256 `fe0d6593e9cd2cdc321615ac724012dfa8561003d0b1d4b8cbd72e7b2d183388`).

**Scope.** Part I, Sections 1 to 6. I read Part I of the note completely at least three times (Sections 1 to 6 six times), and [P], Sections 1 to 9, three times with all derivations redone; [P, Section 10] was only read. Sections 7 to 10 of Part I belong to referee 2; I read them to check that the interfaces fit, and I give no verdict on them. Part II was not read as a referee. Of `NOTE-DIMENSION-3.md` I looked at the headings only.

Line numbers refer to the first version of the note. "\(\mathsf W_i\)" etc. are its notations; \(d=n-1\), \(q=p/2\), \(q_m=\frac{n-1}{n-2}\).

---

## 1. Verdicts

| Statement | Lines | Verdict |
|---|---|---|
| Theorem 1, as deduced from Theorem 2.7 in Section 2.4 | 26-30, 154-160 | VALID |
| Corollary 2, as deduced from Theorem 1 | 32-35, 162 | VALID WITH MINOR FIXES |
| Fact 2.1 ([P, Prop. 1]) | 66 | VALID |
| Definitions 2.2, 2.4, 2.5, identity (2.3) | 73-93, 103-114 | VALID |
| Fact 2.3(a), (b), (c) ([P, Lemmas 3, 4]) | 95-101 | VALID |
| Proposition 2.6(a) ([P, Lemma 7] with (W5)) | 118, 126-129 | VALID |
| Proposition 2.6(b) ([P, Prop. 6(a)] with (W5)) | 120-126, 131-144 | VALID |
| Section 3: (3.1) to (3.8), maps \(U_i\), slabs | 167-233 | VALID |
| (H1), (H2), (4.1) | 238-250 | VALID |
| Lemma 4.1(a), (b), (c) | 254-261 | VALID |
| Section 4.3 (Marcinkiewicz, dilations) | 263-267 | VALID |
| Lemma 5.1 and (5.1) | 285-301 | VALID |
| Lemma 5.2(a), (b) | 303-332 | VALID |
| Lemma 6.1 | 336-377 | VALID |
| Corollary 6.2 | 385-389 | VALID |
| Corollary 6.3 | 391-401 | VALID |
| **Part I, Sections 1 to 6, as a whole** | 19-401 | **VALID WITH MINOR FIXES** |

Theorem 2.7 is *stated* in my part (lines 148-152) and *proved* in Sections 3 to 10. The part of its proof in Sections 3 to 6 is valid. The rest is in Sections 7 to 10. So my verdict on Theorem 1 means: Theorem 2.7 implies Theorem 1. No gap was found, so no repair was necessary.

---

## 2. Findings

No false step was found. All findings are small.

**F1. Corollary 2, lines 32-35 (minor; the statement should be made precise).** The class of \(f\) and the range of \(\delta\) are not stated. The first half of the statement ("In inequality (3) ... the factor \(\delta^{-\varepsilon}\) can be replaced by a constant") is, taken literally, about all \(f\) with Fourier support in the \(\delta\)-neighbourhood of the paraboloid. But the second half, which is what is proved, is about \(f\) whose Fourier transform vanishes outside \(\bigcup_\theta R_\theta\). This is not the same: \(\bigcup_\theta R_\theta\) does not cover the whole neighbourhood (for \(n\ge4\) the neighbourhood contains, near points with \(|\xi|^2\ge\frac34\), points with \(|\eta|>2\delta\); and in every dimension, for some \(\delta\), a thin layer at the sides of the cube is missing). [P, Section 1.1] says so itself. For \(\hat f\) in the uncovered part all \(f_\theta\) are 0, so there the literal inequality is false even with \(\delta^{-\varepsilon}\), and cannot be meant. The theorem is not affected.

*Corrected text:* "Let \(n\ge3\) and \(2\le p<\frac{2(n-1)}{n-2}\). There is \(C=C(n,p)\) such that for all \(0<\delta\le1\) and all \(f\in L^2(\mathbb R^n)\) whose Fourier transform vanishes outside the union of the regions \(R_\theta=\dots\), \(\|f\|_p\le C(\sum_\theta\|f_\theta\|_p^2)^{1/2}\). So for such \(f\) the factor \(\delta^{-\varepsilon}\) in inequality (3) of Bourgain and Demeter can be replaced by a constant."

**F2. "Idea of the proof", lines 39-45 (cosmetic, not part of the proof).** The sketch says that at the first radius *one* of the averages has dropped by \(\alpha^{-h}\), and then that Loomis-Whitney gives the density \(\alpha^{-\frac n{n-1}h}\). With one drop only, one gets \(\alpha^{-\frac1{n-1}h}\); the density \(\alpha^{-\frac n{n-1}h}\) needs all \(n\) averages to have dropped by \(h\). In the proof (Sections 9.2, 9.4, 9.7) this is done correctly: the stopping time is governed by the *largest* of the \(n\) drops \(k_i\), and \(h\) is, up to \(h_i\), the *smallest* one; it is the smallest drop that enters the density \(n\) times and the cost \(\alpha^{qh}\) once. *Suggested text:* "... a first radius \(r^{-1}\) at which one of the averages has dropped by a small power. Let \(\alpha^{-h}\) be the smallest of the \(n\) drops at this radius. ..."

**F3. Proof of Corollary 6.3, line 397 (trivial).** Lemma 6.1 has one number \(\varpi\), and the proof uses \(\varpi=w_0\) in the directions \(e_l\) and \(\varpi=r_-+w_0\) in the direction \(D_*\). Take \(\varpi=r_-+w_0\) everywhere and replace \(J_l\) by \(\frac{w_0}{r_-+w_0}J_l\) in the other directions. Also note \(\|\mathsf H\|\ge1\), so that \(t'=t/\|\mathsf H\|^2\le t\), which is used in "for all \(t'\le t\)".

**F4. Definition of \(M_r^\sharp\), lines 112-113 (trivial).** Add "(\(\sup\emptyset=0\))" for data for which no special system exists.

**F5. Lemma 6.1, hypotheses (remark, no change needed).** The integrability of the \(v_l\) is never used. The identity (6.1) may be evolved by \(P'_\sigma\) because all functions in it are bounded, so it is an identity of tempered distributions. The number \(\mu_0\) necessarily tends to 0 when \(\mathsf a\to\frac1{k-1}\) (Section 7.3 below). Therefore \(\mu\) must be chosen after \(\omega_0\), and the text does it in this order.

---

## 3. Item (a): Section 2

### 3.1 The facts quoted from [P]

* **Fact 2.1 = [P, Proposition 1].** Same hypotheses (\(2<p<p_0<\infty\), constants \((2L,2A_0)\) in \(K_0\), \(\sup\) over all \(0<\rho\le1\)), same conclusion, same class (Hilbert space valued \(f_\theta\in L^2\cap L^\infty\) in the definition of \(K\)). I redid the proof: splitting into \(\le C_n\Lambda^d\) families that are \(\Lambda\rho\)-separated; multipliers \(P_\theta\) with symbol equal to 1 on the cap and supported in the cap for \((2L,2A_0)\), in the coordinates \(\xi'=(\xi-\theta)/\rho\), \(\eta'=(\eta-|\theta|^2-2\theta\cdot(\xi-\theta))/\rho^2\), in which \(\eta-|\xi|^2=\rho^2(\eta'-|\xi'|^2)\), so that all \(P_\theta\) are one operator up to affine changes; the operator \(Tu=\sum a_\theta P_\theta u_\theta\) on the measure \(\sum a_\theta^2\delta_\theta\otimes dx\), its strong type \((2,2)\) and its restricted type \((p_0,p_0)\) from (2.1); real interpolation with \((1-\alpha)p_0>p\); weights \(a_\theta=\|f_\theta\|_p/A\). No constant depends on the weights. Correct.
* **Fact 2.3 = [P, Lemma 3(a), (b) and Lemma 4].** Same statements. (a) is Minkowski's inequality; the addition about translations is clear; it is needed because in Lemma 5.1 the kernels are measures on the subspace \(\mathcal L\mathbb R^d\) and not functions. (b): \(e(yw/(\varepsilon s^2))\) is a translation in the variable \(v\), and \(1+|v-y|\le(1+|v|)(1+|y|)\). (c): by (W4) the functions \(e(\zeta_0^\omega\cdot y)f_\theta^\omega(T^Ty)\) have spectrum in \(\operatorname{cap}(\theta)\); both sides of (2.1) get the factor \(|\det T|^{-1}\); \(\|f_\theta\|_\infty\le\|f_\theta\|_*\). Only (W4) is used, so (c) holds for *every* wave.
* **The Hilbert space valued class is not a hidden strengthening.** The Hilbert space valued inequality (2.1) follows from the scalar inequality (1.1) for the same caps: with Gaussian randomisation and Minkowski's inequality in \(L^{p/2}\) of the probability space one gets (1.1) for Hilbert space valued functions, and then \(\sum\|f_\theta\|_p^2\le\sum(\|f_\theta\|_\infty^2)^{1-2/p}(\|f_\theta\|_2^2)^{2/p}\le m^{1-2/p}E^{2/p}\). So the proof does not try to show more than (1.1). In any case it bounds the constant \(K\) of the Hilbert space valued inequality directly.
* The labels and numbers of the quoted statements in lines 53-54 agree with [P].

### 3.2 Proposition 2.6(a)

In [P, Lemma 7]: \(z=(-\eta/A_1^2,\xi/A_1)\), \(B=\operatorname{diag}(0,I_d)\), \(\beta_1=1\), \(g_0=0\), \(w_0=0\), \(s=\Lambda\rho/(2A_1)\), \(w(z)=(|\xi|^2-\eta)/A_1^2\). So (W5) holds with \(Tz=(\xi,\eta)\), \(\zeta=0\), \(D_0=A_1\) and \(sD_0=\frac12\Lambda\rho\), i.e. \(c_*=\frac12\), whatever \(A_1=A_1(n,\kappa_1)\) is. The hypotheses on \(\Lambda\) in Proposition 2.6(a) are exactly [P, (Lambda)]. I redid (W1) to (W4) and the bound \(\|f_\theta\|_*\le C_n'\|f_\theta\|_\infty\). The condition \(p<4\) is used only for \(C_0=C_n'^{\,2}\).

### 3.3 Proposition 2.6(b): is (W5) preserved?

Yes. The following argument is coordinate free and independent of the formulas in lines 131-144.

Let \(\mathcal Q(\xi,\eta)=|\xi|^2-\eta\). (W5) says that \(w_j^\omega=D_0^{-2}\,\mathcal Q\circ\mathcal A_j^\omega\) with affine maps \(\mathcal A_j^\omega(z)=Tz+\zeta_j^\omega\) whose *linear part \(T\) is the same for all waves, all components and all \(\theta\)*, and that \(sD_0=c_*\Lambda\rho\). (W4) says \(\mathcal A_j^\omega(Z_\theta^\omega)\subset\operatorname{cap}(\theta)\).

1. *Where new systems occur.* In [P], \(M_{r+1}\) is used only in Lemma 14 (`lem:raise`), whose conclusion is then summed over pairs of windows, layers and depths. \(K\) is used only through [P, Lemma 4], i.e. (2.4), and this holds for all waves. The functions which occur before (windows \(U_h\), pieces of layers, truncated sums) are partial sums and multipliers of the given \(F_j\). So (W5) has to be checked for the \(r+1\) functions of Lemma 14 only.
2. *Operations that change nothing in (W5).* Letters \(g_\ell(D)/\mu\), modulations \(e(v\,w(D)/(\varepsilon s^2))\), windows in \(g\), localisation in \(z\), \(\partial_\nu\) (which on a component is multiplication by \(2\pi i(\mathbf y_i-\mathbf y_{i,\rm ref})\)), slots, translations, constants, and averages over additional parameters: the new Hilbert space index is \(\omega\) together with parameters, each new component is a multiplier (or translate) of one old component \(f_\theta^\omega\), its spectrum is contained in \(Z_\theta^\omega\), and \(w^\omega\), \(T\), \(\zeta_j^\omega\) are kept.
3. *Operations that change the variable.* The character \(e(-z_{\rm ref}\cdot x)\) and the linear change of variables amount to the substitution \(z=\mathcal B(\mathbf z)=z_{\rm ref}+\alpha R\,\mathsf U\Gamma\mathbf z\). Its linear part \(\alpha R\,\mathsf U\Gamma\) is common to all \(r+1\) functions, all components and all \(\theta\) (in [P, Sections 9.1-9.4], \(\mathsf U\) and \(\Gamma\) are built from the reference labels of the \(r+1\) windows, the numbers \(\beta_j\) and \(R\), the matrix \(B\) and the vector \(d_0\), which all belong to the given tuple of windows). It is invertible. By [P, Section 9.4], \(w_{\rm new}=w/(\alpha R)^2\), so
\[
w_{\rm new}=(\alpha R)^{-2}\,w_j^\omega\circ\mathcal B=(\alpha RD_0)^{-2}\,\mathcal Q\circ(\mathcal A_j^\omega\circ\mathcal B).
\]
This is (W5) for the new system, with \(T_{\rm new}=\alpha R\,T\mathsf U\Gamma\), \(\zeta_{\rm new}=\zeta_j^\omega+Tz_{\rm ref}\), \(D_{0,\rm new}=\alpha RD_0\). (W4) holds with the same map since \(\mathcal A\circ\mathcal B(\mathcal B^{-1}(Z))=\mathcal A(Z)\).
4. *The number \(c_*\).* \(s'=\alpha_1s/R\) gives \(s'D_{0,\rm new}=\alpha\alpha_1\,sD_0\). The scale \(R\) of the pair of windows *cancels*. This is the decisive point: \(\gamma_r=\alpha\alpha_1\) does not depend on the depth, on the pair, on \(\rho\) or on the system. By [P, Section 9.6], \(\alpha,\alpha_1\) are chosen depending on \(n\), \(I\) and the tolerances of rank \(r+1\) only, before \(\kappa_r,\varepsilon_r,\lambda_r\), and \(\tau\) is chosen later. So \(\gamma_r\) does not depend on \(\tau\), as stated.

5. *The new form (2.2).* The new functions have the form (2.2) with the index \(i\) (for \(\mathsf A_h\)), \(r+1\) (for \(\mathsf A_l\)) and \(j\) (for \(\mathsf A_{h_j}\)). This is [P, Section 9.4]. A short way to see it, in the notation of [P]: \(\nabla_zw=e_j/\beta_j+2g\), and with the reference label \(g_\bullet\) of the window, \(g=g_\bullet+R\,\mathbf g\),
\[
\nabla_{\mathbf z}w_{\rm new}=\frac1{\alpha R}\Gamma^T\mathsf U^T\Big(\frac{e_j}{\beta_j}+2g_\bullet\Big)+2g_{\rm new},\qquad g_{\rm new}=\alpha^{-1}\Gamma^T\mathsf U^T\mathbf g .
\]
By the definition of \(\mathsf U\), \(\mathsf U^T(\frac{e_j}{\beta_j}+2g_\bullet)\) is \(Re_i\) for \(h\), \(R\,\mathbf m_{r+1}\) for \(l\) (there \(g_\bullet=g_i+RBd_0\)), and \(\frac{e_j}{\beta_j}\) for \(h_j\); and \(\Gamma^T\mathbf m_j=\alpha e_j\). So the first term is \(e_i\), \(e_{r+1}\), \(\frac{e_j}{\beta_jR}\), that is \(e_j/\beta_j'\) with the numbers \(\beta'_i=\beta'_{r+1}=1\), \(\beta'_j=\beta_jR\) of [P]. Since \(w_{\rm new}\) is a polynomial of degree 2 with the quadratic part \(\mathbf z^TB_{\rm new}\mathbf z\), (2.2) follows.

I also checked all this numerically: `check_raise.py` builds random special systems of rank 1 and raises the rank up to \(n=3,4,5\) with 60 digits; (2.2), the block form of \(B\), (W5) and \(s'D_{0,\rm new}=\gamma c_*\Lambda\rho\) hold with errors \(<10^{-49}\).

### 3.4 The range of \(p\)

[P, Proposition 6(a)] assumes a compact interval \(I\subset(2,4)\), which may be one point, and \((r-1)p<2r\) on \(I\), for \(1\le r<n\).

* \(r=1\): no condition. For \(2\le r\le n-1\) the condition is \(p<\frac{2r}{r-1}\); this decreases in \(r\), and for \(r=n-1\) it is exactly \(p<\frac{2(n-1)}{n-2}\). So *every rank \(r\le n-1\) is reached for every \(p<\frac{2(n-1)}{n-2}\)*, and the last rank uses the whole range.
* \(p<4\): \(\frac{2(n-1)}{n-2}=4\) for \(n=3\) and \(\le3\) for \(n\ge4\). Correct.
* I checked where the two conditions enter in [P]: \((r-1)p<2r\) in the energy inequality ([P, Lemma 9], \((r-1)a<1\) with \(a=\frac p{2r}\)) and in the step from averages of \(\mathsf W_j^b\) to averages of \(\mathsf W_j^2\) ([P, Section 9.3], \((r-1)b\le2\), \(b=\frac p{r+1}\)); \(p<4\) in the weighted estimate ([P, Lemma 13], \(q<2\)) and for \(b\le2\); \(p>2\) in [P, Lemma 8], in the maximal theorem and in the sum over the layers. For a fixed \(p\) all these are strict inequalities, and no other condition on \(p\) is used. In particular the condition \(p<\frac{2n}{n-1}\) enters only in [P, Proposition 6(b)], which is not used here. (I went through [P, Sections 4 to 9] once more with this single question. The detection lemma needs only that \(\mathsf a=\frac p{2r}\) lies in a compact subset of \((0,\infty)\).)
* The power count of the recursion, \(q-2+2-b-\frac{(r-1)b}2=0\) with \(b=\frac p{r+1}\), holds for all \(p\).

### 3.5 Theorem 2.7 implies Theorem 1

* *Order of choices:* \(p<p_0<\frac{2(n-1)}{n-2}\); tolerances of rank \(n\) (Theorem 2.7 at the exponent \(p_0\)); then tolerances and \(\gamma_r\) for \(r=n-1,\dots,1\); then \(c_{*,1}=\frac12\), \(c_{*,r+1}=\gamma_rc_{*,r}\); then \(\Lambda\). There is no circle, because in Proposition 2.6(b) the tolerances of rank \(r\) and \(\gamma_r\) do not depend on \(c_*\) or \(\Lambda\), and the inequality holds for all \(c_*\in(0,\frac12]\).
* *\(\Lambda\):* with \((2L,2A_0)\) in place of \((L,A_0)\) the conditions are those of Proposition 2.6(a) and \(\Lambda\ge2L/(c_{*,n}\lambda_n)\). They are lower bounds depending on \(n,p_0,L,A_0\).
* *Size of \(K\):* \(K(\rho)\le\max_\Theta(\#\Theta)^q<\infty\) for each \(\rho\) (Cauchy-Schwarz: \(|\sum f_\theta|^2\le\#\Theta\sum|f_\theta|^2\), and \(\int(\sum|f_\theta|^2)^q\le m^{q-1}E\)). This bound is not uniform in \(\rho\), and nothing more is claimed; it is only used that \(K<\infty\), to subtract \(\frac12K\). If \(\Lambda\rho>1\), then \(\#\Theta\le C_n\).
* *Absorption:* choose \(\tau_1\) with \(C_0\tau_1\le\frac1{2n}\); this fixes \(C_{\tau_1}\); choose \(\tau_2\) with \(C_0C_{\tau_1}\tau_2\le\frac1{2n}\); and so on. The sum of the coefficients of \(K\) is \(\le\frac12\), \(K\le C+\frac12K\), \(K\le2C\), with \(C\) independent of \(\rho\).
* \(p=2\): Plancherel and bounded overlap. Correct.

### 3.6 Corollary 2

I redid the deduction in [P, Section 2.1]: a partition \(\psi_\theta\) in the first \(d\) variables, adapted to the grid, where at the two ends \(\pm j_*\) of each coordinate one more bump is added; \(g_\theta=\psi_\theta(D)f_\theta\), \(\sum g_\theta=f\), \(\|g_\theta\|_p\le C\|f_\theta\|_p\); the regularisation \(\varphi(\epsilon x)g_\theta\); the affine map that moves \([-\frac12,\frac12]^d\) to \([0,1]^d\) and preserves \(\eta-|\xi|^2\); splitting into \(2^d\) families; \(L=\sqrt n\), \(A_0=3\). It uses the statement of Theorem 1 as a black box and works for every exponent for which this is known. Correct, for the class of \(f\) in F1.

---

## 4. Item (b): Section 3

All formulas (3.1) to (3.8) are correct with the stated constants. The points that needed care:

* (3.1): \(sD_0=c_*\Lambda\rho\) gives \(\frac{L\rho}{D_0}=\frac{Ls}{c_*\Lambda}\le\lambda s\), and \(|c_\theta-c_{\theta'}|=\frac{s\operatorname{dist}(\theta,\theta')}{c_*}\ge2s\). This is the only place where \(c_*\) and the lower bound for \(\Lambda\) are used, and afterwards \(c_*\) has disappeared.
* (3.2): both sides are the gradient of the same polynomial \(w_i^\omega\); the quadratic parts give \(B=\mathcal L\mathcal L^T\), hence \(B\ge0\) and \(\|\mathcal L\|^2=\|B\|\le\kappa\) (rank \(n\), so \(B=B_W\)). \(N_0\) is common to all waves because \(T_\eta\) and \(D_0\) are.
* (3.3): the matrix with rows \(e_i+2\beta_ig\) differs from \(I\) by at most \(2\kappa\sqrt n\le\frac1{32}\).
* (3.4): \(|g_\theta|\le\kappa+\lambda s\le2\kappa\); \(|\beta_in_i-e_i|=2\beta_i|g_i^*|\le4\kappa\); \(n_i\cdot\nu=2c_{\theta_i}\cdot\mathcal L^T\nu+N_0\cdot\nu=1\).
* (3.6): \(2\sqrt n\cdot8\kappa\le\frac14\) for \(\kappa\le\frac1{64\sqrt n}\).
* *No lower bound for \(\beta_i\) and no bound for the singular values of \(U_i\) is used*, except \(u_j\ge1\). \(|n_i|\) may be as large as \(1/\beta_i\); only \(\beta_in_i\approx e_i\) and \(n_i\cdot\nu=1\) are used. \(|\nu|\le2\sqrt n\), but if \(\beta_i\) is small, \(\nu\) may be almost tangent to \(H_i\), and \(|U_i|\) may be huge. This does no harm: \(U_i\) is applied only to differences \(\Delta a\) of positions of two frequencies of one component, and for them (3.6) gives \(|U_i\Delta a|\le\frac54|\Delta z|+2\sqrt n|\Delta w|\), however large \(|U_i|\) is; or to the error \(a^\omega(z)-c_\theta\) in a direction \(D\) of an admissible slab, see the next point.
* *Admissible slabs.* The comparison of \(U_ic_\theta\) with \(U_ia^\omega(z)\), \(z\in Z_\theta^\omega\), is not controlled by \(\lambda s\) alone, since \(|U_i|\) is not bounded; for a direction \(D\) the error is \(\lambda s|U_i^TD|\), and this is \(\le\lambda r\) exactly for admissible slabs. So the condition \(s|U_i^TD|\le r\) is not a convenience but necessary for (3.7), and it is assumed wherever (3.7) is used (Lemma 5.1, Section 7, Step 4, where it is *derived* from the symbol). The remark in line 228 is right: \(|D\cdot U_ic_\theta-b|\le r\) is a slab in \(\theta\) of width \(2rD_0/|U_i^TD|\ge2sD_0=2c_*\Lambda\rho\).

**Second derivation of the main identity (3.5)**, in the coordinates of the paraboloid. The map \(z\mapsto(A,b)=(\mathcal L^Tz,\,-N_0\cdot z)=(T_\xi z/D_0,\,T_\eta z/D_0^2)\) is an isomorphism \(\mathbb R^n\to\mathbb R^d\times\mathbb R\). In these coordinates \(\nu=(0,-1)\), \(n_i\cdot z=2c\cdot A-b\) with \(c=c_{\theta_i}\), so \(H_i=\{b=2c\cdot A\}\) is the direction of the tangent plane of \(b=|A|^2\) at \(c\), and \(U_iA=(A,2c\cdot A)\). For a frequency let \(a=A+a_0^\omega\), and \(w=|a|^2-b-b_0^\omega\). For two frequencies \(\Delta b=(a+a')\cdot\Delta a-\Delta w\). Hence
\[
\Delta z=(\Delta a,\Delta b)=U_i\Delta a+\big[\Delta w-(a+a'-2c)\cdot\Delta a\big]\nu ,
\]
and \((a+a'-2c)\cdot\mathcal L^T\Delta z=(g+g'-2g_i^*)\cdot\Delta z\), because \(g-g_i^*=\mathcal L(a-c)\). This is (3.5). It shows what \(U_i\) is (projection of a chord to the tangent plane at \(c_{\theta_i}\) along the \(\eta\)-axis) and that the identity is exact for all frequencies.

Numerical check on the rank \(n\) systems produced by `check_raise.py`: (3.2) to (3.6) hold with errors \(<10^{-32}\), with singular values \(u_j\) up to \(2.6\cdot10^{14}\) and \(\beta_i\) down to \(1.7\cdot10^{-9}\).

---

## 5. Item (c): Section 4

* (H1), (H2), (4.1): direct comparison of kernels; for (H2), \(\frac{|x+y-z|^2}{8t}\le\frac{|x-z|^2}{4t}+\frac{|y|^2}{4t}\le\frac{|x-z|^2}{4t}+4\); for (4.1), on \(|y|\sim2^k\sqrt t\), \(J_t(y)\le Ct^{-n/2}2^{-Hk}\le C2^{-(H-n)k}p_{4^kt}(y)\).
* Lemma 4.1(a): \(|z-z'|\le\kappa\le1\) in (W1) gives a ball of radius 1 with a centre depending on \(\omega\); the modulation does not matter for the modulus; Cauchy-Schwarz and integration in \(\omega\).
* Lemma 4.1(b): (W3) for the products \(\langle f_\theta,f_{\theta'}\rangle\); \(\|P_t\|\le Ce^{-ctx^2}\) on functions with spectrum in \(|\zeta|\ge x\), for \(tx^2\ge\frac1{16}\); Schur's test and the packing bound. The diagonal is bounded by \(m(F)\).
* Lemma 4.1(c): maximal theorem in \(L^q\), \(q>1\), and (2.4) with \(m(F)\le2\). The constant does not depend on \(K\).
* 4.3: the hypothesis (4.2) implies the one of the classical Marcinkiewicz theorem (integrals of \(|\partial^\gamma\sigma|\) over dyadic rectangles in the variables with \(\gamma_j=1\) are \(\le A(2\log2)^{|\gamma|}\)). I read the Introduction of Grafakos and Slavíková, arXiv:1706.07201v1 (22 June 2017); the theorem is stated there as used. A symbol that is smooth away from the origin only is admitted. *Independence of dilations:* (4.2) is invariant under \(y_j\mapsto\lambda_jy_j\) for every \(j\) separately, and the \(L^r\) norm of a multiplier operator is invariant under composition of the symbol with an invertible linear map. So the constant depends on \(A,r,n\) only. The text claims exactly this.

---

## 6. Item (d): Section 5

**Lemma 5.1.** On \(Z_\theta^\omega\), \(|a^\omega(z)-c_\theta|\le\lambda s\), so a linear form \(h\cdot(a^\omega(z)-c_\theta)\) may be replaced by \(\lambda s\,A(\cdot/(\lambda s))\), \(A(x)=(h\cdot x)\chi(x)\), and \(\int|\check A|\le C|h|\). Norms, for \(\|\cdot\|_*\) and \(\|\cdot\|_2\):

* \(\ell\le n\): \(\mathfrak a_\ell=\mu^{-1}\big((g_\theta)_\ell+(\mathcal L^Te_\ell)\cdot(a^\omega-c_\theta)\big)\): \(\le\mu^{-1}(2\kappa+C\lambda s)\le C\kappa/\mu\), since \(\|\mathcal L\|\le1\), \(s\le\kappa\);
* \(\ell=n+1\): \(\le C\varepsilon s^2/w_0=C\varepsilon/C_w\) (Fact 2.3(b));
* \(\ell=n+2\): \(\le(r_a+C\lambda s|U_i^TD|)/(C_wr_-)\le C/C_w\), *by admissibility* and \(r_a\le r_-\).

All constants depend on \(n\) only. They are \(\le(2n+4)^{-1/2}\) if \(C_w\ge C(n)\) and \(\kappa/\mu\le c(n)\). (5.1) follows with \(\sum_k(n+2)^k(2n+4)^{-k}=2\); for \(\|\cdot\|_*\) one uses \(\sup\sum_W\le\sum_W\sup\). The multipliers of different letters commute and keep the spectra, so the lemma can be iterated along a word. \(\hat F\) satisfies (W1) to (W5) with the same data, since the word is only an additional index of the component.

**Lemma 5.2.** I redid all signs. With \(v=\sum_W\langle G_W,G_W\rangle\) a factor \(\mathfrak a_\ell(z)\pm\mathfrak a_\ell(z')\) on the Fourier side produces \(2\operatorname{Re}\) resp. \(2i\operatorname{Im}\) of \(\sum_W\langle G_{\ell W},G_W\rangle\), bounded by \(2v\) because \(W\mapsto\ell W\) is injective (this is why infinite sets of words are used: they are closed under adding a letter).

* (a): from (2.3), \(H_\ell=-2\beta_i\operatorname{Re}\sum_W\langle G_{\ell W},G_W\rangle\), \(J_0=-4\pi\beta_i\operatorname{Im}\sum_W\langle G_{(n+1)W},G_W\rangle\). Constants 2 and \(4\pi\), since \(\beta_i\le1\).
* (b): from (3.5). The contributions to \(H_\ell\): \(2|D_a\cdot\nu|\le4\sqrt n\) from the letters; \(2|D_a\cdot\nu||g_i^*|\le8\sqrt n\,\kappa\le\mu\) from the reference vector; \(|D_*-D_a|\le\mu\) from the change of direction. So \(C_1=4\sqrt n+2\). \(|J_0|\le(4\pi C_w+8\pi\sqrt n)S\).

*Are the error terms harmless?* Yes. (i) \(\mu\sum\partial_\ell H_\ell\) with \(|H_\ell|\le C_1v\) is a full derivative with a small factor; it is *not* small pointwise compared with \(|\nabla v|\), and the lemma does not claim this; Lemma 6.1 uses only the divergence form and \(|H_\ell|\le C_1v\), where \(C_1\) depends on \(n\) only, in particular not on \(C_w\). (ii) \((r_-+w_0)J_0\) is used on balls of radius \(\sqrt t\) with \((r_-^2+w_0^2)t\le1+C_w^2\) (this is (9.3)); there it costs a factor \(e^{C(1+C_w^2)}\) once. The constant of \(J_0\) depends on \(C_w\), so it must not enter the choice of \(\mu\); it does not.

Numerical check (`check_lemma52.py`, random special systems, \(n=3,4,5\), the sums over all words evaluated in closed form \(\sum_W\mathfrak a_W(z)\mathfrak a_W(z')=(1-\langle\mathfrak a(z),\mathfrak a(z')\rangle)^{-1}\)): (a) holds with relative error \(<10^{-14}\), (b) with \(<10^{-10}\) (rounding in double precision); the bounds for \(H_\ell,J_0\) and for the letters are satisfied with a margin.

---

## 7. Item (e): Section 6

### 7.1 My own proof of Lemma 6.1, with all error terms

It uses an exponential correction instead of the factor \(1-\eta\sum\varphi^2\).

*Setting.* \(\nabla'=(h_1\cdot\nabla,\dots,h_n\cdot\nabla)=\mathsf H^T\nabla\), \(|\nabla f|\le C_2|\nabla'f|\). For \(\sigma>0\): \(v_l=P'_\sigma v_l>0\), \(\mathsf h_{j\ell}=P'_\sigma H_{j\ell}\), \(\mathsf h_{j0}=P'_\sigma J_j\). Since \(P'_\sigma\) is positive, \(|\mathsf h_{j\ell}|\le C_1v_{\iota(j)}\), \(|\mathsf h_{j0}|\le C_3v_{\iota(j)}\), and (6.1) holds for the evolutions. Put \(X_l=\nabla'\log v_l\), \(\varphi_{j\ell}=\mathsf h_{j\ell}/v_{\iota(j)}\), \(X^2=\sum_l|X_l|^2\), \(Y^2=\sum_{j,\ell\le n}|\nabla'\varphi_{j\ell}|^2\), \(b=\mathsf a(k-1)<1\), and
\[
\mathcal W=\prod_lv_l^{\mathsf a}\,\exp\Big(-\eta\sum_{j,\ell\le n}\varphi_{j\ell}^2\Big).
\]

*The equation.* From \((\partial_\sigma-\Delta')\log v_l=|X_l|^2\), \((\partial_\sigma-\Delta')\varphi_{j\ell}=2\nabla'\varphi_{j\ell}\cdot X_{\iota(j)}\) and \(\frac{(\partial_\sigma-\Delta')\mathcal W}{\mathcal W}=(\partial_\sigma-\Delta')\log\mathcal W-|\nabla'\log\mathcal W|^2\),
\[
\frac{(\partial_\sigma-\Delta')\mathcal W}{\mathcal W}=\sum_{j=1}^nQ_j+2\eta Y^2-4\eta\sum\varphi\nabla'\varphi\cdot X_{\iota(j)}+4\eta\mathsf a\Big(\sum_lX_l\Big)\cdot\sum\varphi\nabla'\varphi-4\eta^2\Big|\sum\varphi\nabla'\varphi\Big|^2,\qquad Q_j=\mathsf a\sum_lX_{lj}^2-\mathsf a^2\Big(\sum_lX_{lj}\Big)^2 .
\]

*Error terms of the correction.* As \(\sum_{j,\ell}|\varphi||\nabla'\varphi|\le nC_1Y\):
\[
\Big|4\eta\sum\varphi\nabla'\varphi\cdot X_{\iota(j)}\Big|\le\tfrac12\eta Y^2+8\eta n^2C_1^2X^2,\qquad\Big|4\eta\mathsf a\Big(\sum X_l\Big)\cdot\sum\varphi\nabla'\varphi\Big|\le\tfrac12\eta Y^2+8\eta\mathsf a^2kn^2C_1^2X^2,\qquad4\eta^2|\cdot|^2\le4\eta^2n^2C_1^2Y^2\le\tfrac12\eta Y^2,
\]
the last one if \(8\eta n^2C_1^2\le1\). Together: \(\ge\sum_jQ_j+\frac12\eta Y^2-C'\eta X^2\) with \(C'=8n^2C_1^2(1+\mathsf a^2k)\).

*The quadratic form.* For any index \(l_0\), with \((x+y)^2\le(1+\delta)x^2+(1+\frac1\delta)y^2\), \(\delta=\frac{1-b}{2b}\), and \((\sum_{l\ne l_0}x_l)^2\le(k-1)\sum_{l\ne l_0}x_l^2\):
\[
\mathsf a\sum_lx_l^2-\mathsf a^2\Big(\sum_lx_l\Big)^2\ge c_Q\sum_lx_l^2-C_Qx_{l_0}^2,\qquad c_Q=\frac{\mathsf a(1-b)}2,\quad C_Q=\mathsf a^2\,\frac{1+b}{1-b}.
\]
Used in the direction \(j\) with \(l_0=\iota(j)\).

*The almost constant directions.* Dividing (6.1) for the evolutions by \(v_{\iota(j)}\),
\[
X_{\iota(j)j}=\mu\sum_{\ell\le n}\big(\partial_\ell\varphi_{j\ell}+\varphi_{j\ell}\partial_\ell\log v_{\iota(j)}\big)+\varpi\varphi_{j0},\qquad\sum_jX_{\iota(j)j}^2\le3nC_2^2\mu^2Y^2+3n^2C_1^2C_2^2\mu^2X^2+3nC_3^2\varpi^2 .
\]

*Choice of the constants.* \(\eta=\min\big(\frac1{8n^2C_1^2},\frac{c_Q}{4C'}\big)\), and \(\mu_0\) with \(3nC_QC_2^2\mu_0^2\le\frac\eta4\) and \(3n^2C_QC_1^2C_2^2\mu_0^2\le\frac{c_Q}4\). These depend on \(n,k,\mathsf a,C_1,C_2\) only. Then for \(\mu\le\mu_0\)
\[
(\partial_\sigma-\Delta')\mathcal W\ge\Big(\frac{c_Q}2X^2+\frac\eta4Y^2-C_4\varpi^2\Big)\mathcal W\ge-C_4\varpi^2\mathcal W,\qquad C_4=3nC_QC_3^2 .
\]

*Conclusion.* For a cutoff \(\chi_\varrho=\chi(\cdot/\varrho)\), \(\frac d{d\sigma}\int p'_{t-\sigma}(x-y)\mathcal W\chi_\varrho=\int p'_{t-\sigma}\chi_\varrho(\partial_\sigma-\Delta')\mathcal W+\int\mathcal W(2\nabla'p'_{t-\sigma}\cdot\nabla'\chi_\varrho+p'_{t-\sigma}\Delta'\chi_\varrho)\); \(\mathcal W\) is bounded, so the second integral tends to 0, locally uniformly in \(\sigma\in(0,t)\). (No bound for \(X\) or \(Y\) at infinity is needed.) Hence \(e^{C_4\varpi^2\sigma}P'_{t-\sigma}\mathcal W(\sigma)(x)\) is non-decreasing on \((0,t)\). For \(\sigma\to t\) it tends to \(e^{C_4\varpi^2t}\mathcal W(t,x)\le e^{C_4\varpi^2t}\prod(P'_tv_l(x))^{\mathsf a}\). For \(\sigma\to0\) use Fatou's lemma and \(\mathcal W\ge e^{-\eta n^2C_1^2}\prod v_l^{\mathsf a}\ge e^{-1/8}\prod v_l^{\mathsf a}\). Result:
\[
P_t'\Big(\prod_lv_l^{\mathsf a}\Big)(x)\le e^{1/8+C_4\varpi^2t}\prod_l\big(P'_tv_l(x)\big)^{\mathsf a}.\qquad\square
\]

This is Lemma 6.1 with 2 replaced by \(e^{1/8}\). All constants are explicit, so there is no hidden dependence: \(\mu_0\) does not depend on \(C_3\), \(\varpi\), \(t\), and nothing depends on the functions. (The displayed equation for \(\mathcal W\) and the algebraic inequalities were also tested numerically, see 11.2.)

### 7.2 The proof in the text

Also correct. I checked: \((\partial_\sigma-\Delta')V=V\sum_jQ\); the formula for \((\partial_\sigma-\Delta')\Psi\), including the sign of the term with \(\nabla'\log V\); (6.2), where the factor \(1-\eta\sum\varphi^2\in[\frac12,1]\) multiplies a form that may be negative (so \(\frac12c_Q\) but the full \(C_Q\), as written); the two choices (\(\eta\), then \(\mu_0\)); \(-C\varpi^2V\ge-2C\varpi^2\Psi\); the two limits.

### 7.3 The hypothesis \(\mathsf a<\frac1{k-1}\) is sharp, and \(\mu_0\) must depend on it

Take \(v_l=\exp(-|\pi_l(y-y_0)|^2/w^2)\) with orthogonal projections \(\pi_l\), \(w\) small, \(t=1\). Then
\[
\frac{P_1(\prod v_l^{\mathsf a})(0)}{\prod(P_1v_l(0))^{\mathsf a}}\approx c(w)\exp\Big(-\tfrac14\Big(|y_0|^2-\mathsf a\sum_l|\pi_ly_0|^2\Big)\Big),
\]
which is bounded in \(y_0\) if and only if \(\mathsf a\,\lambda_{\max}(\sum_l\pi_l)\le1\). In the exactly transversal case every direction \(h_j=e_j\) is missing in exactly one \(\pi_l\), \(\sum_l\pi_l=(k-1)I\), and the condition is \(\mathsf a\le\frac1{k-1}\). If the directions are tilted by \(\mu\), then \(\lambda_{\max}=k-1+O(\mu)\), and this is attained; so \(\mu_0\lesssim\frac1{\mathsf a}-(k-1)\) is necessary. This is the reason for the loss \(\omega_0\) in \(\mathsf a',\mathsf a''\), and it confirms that \(\mu\) has to be chosen after \(\omega_0\). The numerical maximisation (`test_lemma61.py`, sums of 5 or 6 tubes and planks, Section 11) agrees with this criterion in all cases.

Scaling and Finner's inequality give the same exponents: for the coordinates dual to the basis \((h_j)\), \(v_l\) does not depend on the coordinates \(j\) with \(\iota(j)=l\); each coordinate is seen by \(k-1\) functions, so \(\frac1{k-1}\) is the endpoint exponent; for Corollary 6.3, one function of \(n-2\) variables and \(n-2\) functions of \(n-1\) variables: \((n-2)+(n-2)(n-1)=n(n-2)\).

### 7.4 Corollary 6.2

\(h_j=e_j\), \(v_j=|\hat G_j|^2\), \(\iota(j)=j\), \(\varpi=w_0\), \(k=n\), (6.1) is Lemma 5.2(a), with constants \(2\le C_1\) and \(C_3=4\pi\); \(|G_i|\le|\hat G_i|\). The index \(i\) of the wave (the direction \(e_i\)) is the index of the direction. Correct.

### 7.5 Corollary 6.3

* *The index \(j_0\).* By (3.8) \(|D_*\cdot e_i|\le4\kappa\le\frac1{16}\), so \(\max_{j\ne i}|D_*\cdot e_j|\ge\big(\frac{1-1/256}{n-1}\big)^{1/2}\ge\frac1{2\sqrt n}\).
* *The basis.* \(\{e_l:l\ne j_0\}\cup\{D_*\}\), determinant \(\pm D_*\cdot e_{j_0}\), so \(\|\mathsf H\|+\|\mathsf H^{-1}\|\le C_2(n)\).
* *Who is almost constant where.* \(k=n-1\) functions: \(S\) in the two directions \(e_i\) and \(D_*\); \(|\hat G_l|^2\), \(l\ne i,j_0\), in the direction \(e_l\). These are \(2+(n-2)=n\) directions, all directions of the basis. So the exponent \(\frac1{k-1}=\frac1{n-2}\) is the endpoint, and \(\mathsf a''=\frac1{n-2}-\omega_0\) is admitted. For \(n=3\), \(k=2\). The wave \(F_{j_0}\) is not used.
* *\(D_*\) is one of the \(D_a\)*, so it lies in \(H_i\), and (3.8) may be applied to it. If one takes any unit vector near the \(D_a\) this would still be true up to \(\mu\).
* *Kernels.* \(t'=t/\|\mathsf H\|^2\): \(|\mathsf H^{-1}x|\ge|x|/\|\mathsf H\|\) gives \(p'_{t'}\le Cp_t\); \(|\mathsf H^{-1}x|^2/(4t')\le\|\mathsf H^{-1}\|^2\|\mathsf H\|^2\) for \(|x|\le2\sqrt t\) gives the lower bound. \(\varpi^2t'\le(r_-+w_0)^2t\le2C_3'\).

### 7.6 Why there is no loss from the number of slabs, except \(N^{\mathsf a''}\)

The conditions in (6.1), \(h\cdot\nabla v=\mu\sum\partial_\ell H_\ell+\varpi J\), \(|H_\ell|\le C_1v\), \(|J|\le C_3v\), define a *convex cone* of functions \(v\): if \(v_a\) satisfies them with \((H^a_\ell,J^a)\), \(a\in\mathcal C\), then \(\sum_av_a\) satisfies them with \((\sum_aH_\ell^a,\sum_aJ^a)\) and the *same* constants \(C_1,C_3\). So Lemma 6.1 is applied once, to \(S=\sum_a|\hat F_a|^2\), and not to the single \(|\hat F_a|^2\) with a subsequent summation, which would produce sums of the type \(\sum_a(P_t|\hat F_a|^2)^{\mathsf a''}\) with \(\mathsf a''<1\) and hence a factor like \(N^{1-\mathsf a''}\). The slabs have different directions \(D_a\); each of them satisfies the condition in the direction \(D_a\) and, with \(D_*\cdot\nabla v_a=D_a\cdot\nabla v_a+\sum_\ell\partial_\ell((D_*-D_a)_\ell v_a)\), also in the common direction \(D_*\), at the price of one more term of the type \(\mu\partial_\ell(\dots)\). The number of classes of directions depends on \(\mu\) and \(n\) only. Hence the constant in (6.4) does not depend on \(\#\mathcal C\), on \(D_a,b_a,r_a\), or on \(U_i\).

The number \(N\) of the slabs enters at one place only, before the corollary is applied: \(|\sum_aF_a|^2\le N\sum_a|F_a|^2\) (Section 9.5, (D1)), which gives \(N^{\mathsf a''}\). This is Cauchy-Schwarz, and at a point where all \(F_a\) are equal it is sharp.

Numerical check (`check_cor63.py`, table in 11.3): on genuine waves of random special systems the quotient of the two sides of (6.4), without \(C\), is at most 1.34 for \(n=3\) and at most 0.90 for \(n=4\), and it does not grow when the number of slabs goes from 2 to 12 and 40.

---

## 8. Order and dependence of the constants

I looked for constants that are used before they are chosen, and for forbidden dependence. The order is

\(n,p\) \(\to\) exponents including \(\omega_0\) \(\to\) \(\mu\) (the smaller \(\mu_0\) of Lemma 6.1 for \((k,\mathsf a)=(n,\mathsf a')\) and \((n-1,\mathsf a'')\), with \(C_1=4\sqrt n+2\), \(C_2=C_2(n)\)) \(\to\) \(C_w\) (depending on \(n\)) \(\to\) \(\kappa\) (\(\le\frac1{64\sqrt n}\), \(\le\frac\mu{8\sqrt n}\), \(\kappa/\mu\) small) \(\to\) \(\varepsilon,\lambda\) \(\to\) lower ranks \(\to\) \(c_{*,r}\) \(\to\) \(\Lambda\).

* \(C_3\) in Lemma 6.1 depends on \(C_w\). It enters only the factor \(e^{C\varpi^2t}\), not \(\mu_0\). So there is no circle \(\mu\to C_w\to C_3\to\mu\). (This would have been a real trap; the text notes it in brackets, line 372.)
* \(C_1\) does not depend on \(C_w\) or \(\mu\). It needs \(8\sqrt n\,\kappa\le\mu\), which is a condition on \(\kappa\), chosen later than \(\mu\).
* \(C_2\) is needed for the bases with \(|D_*\cdot e_{j_0}|\ge\frac1{2\sqrt n}\), so it depends on \(n\) only.
* No constant depends on \(\rho,\Lambda,L,A_0,s,\beta_i,c_*,K,B\), the singular values, the number of the caps or slabs. \(L,A_0\) enter through \(K\) and \(\Lambda\) only.
* Implicit assumptions that I checked: no \(f_\theta=0\) and no empty \(\Theta_{F_i}\) (stated in line 170, harmless); \(\varepsilon\le\varepsilon_0(n)\) is needed in Section 7 and announced there.

---

## 9. Item (f): Theorem 1 for \(n=4\), \(p\) close to 3, and examples

For \(n=4\), \(p_c=\frac{10}3\). I know no example with a loss for \(p<3\), or for any \(p<p_c\), and I found none. That there is no loss for all \(p<p_c\) in every dimension is stated as a conjecture in the literature: Bhargava, Chan, Lim and Pang, arXiv:2402.14756v1 (22 February 2024), Remark 1.2.2, and Oliveira and Ramos, arXiv:2612.38022v1 (22 December 2026), Conjecture 1.1 (both read). So Theorem 1 does not contradict anything known. The families I tested ("exponential sums" means \(f_\theta=a_\theta e(x\cdot\theta+x_n|\theta|^2)\varphi(\rho^2x)\)):

1. **Full lattice**, \(\Theta=[N]^3/N\), \(a_\theta=1\). Near \(x_4\equiv\frac ab\) the sum is a product of three quadratic Gauss sums, and for \(\frac83<p\) the major arcs give \(\int|S|^p\sim N^{3p-5}\sum_{b\le N}b^{4-3p/2}\). For \(p<\frac{10}3\) this is \(\sim N^{3p/2}\), i.e. no loss, with a relative correction \(N^{-(5-3p/2)}\), i.e. \(N^{-1/2}\) for \(p=3\); for \(p=\frac{10}3\) there is a factor \(\log N\); for \(p>\frac{10}3\) a power. The numbers in Section 11 show exactly this, for flat and for gaussian weights.
2. **Arithmetic progressions, points on a line:** reduces to \(n=2\) as in 3; no loss for \(p<6\) (Du, quoted in [P]).
3. **Caps in a hyperplane** \(\{\theta\cdot v=c\}\), or within \(O(\rho)\) of it, general functions. After a rotation and a Galilean transformation \(v=e_3\), \(c=0\), so \(|\xi_3|\le C\rho\) on all caps. For fixed \(x_3\) the functions have their spectra in caps of the paraboloid in \(\mathbb R^3\) (with \(A_0+C^2\) in place of \(A_0\)); apply the inequality for \(n=3\), then Minkowski's inequality in \(x_3\) (\(p\ge2\)). No loss for \(p<4\) if one uses Theorem 1 for \(n=3\); for \(p<3+\varepsilon_3\) already by [P, Theorem B].
4. **Caps near a lower-dimensional paraboloid**, \(\theta_3=|\theta'|^2\), exponential sums. For fixed \(x_4\) the sum is an exponential sum for the paraboloid in \(\mathbb R^3\) in the variables \((x',x_3)\), with coefficients of modulus \(|a_\theta|\). No loss for \(p<4\). (The sections of the paraboloid itself by vertical hyperplanes are lower-dimensional paraboloids, this is 3; the other hyperplane sections are ellipsoids, this is 8.)
5. **Tensor type**, exponential sums with \(\Theta=\Theta_1\times\Theta_2\times\Theta_3\) and product coefficients. By Hölder in \(x_4\), \(\int|F|^p\le\prod_j\|f_j\|_{L^{3p}_{x_4}L^p_{x_j}}^p\), and interpolation between \(L^\infty L^2\) (trivial) and \(L^{p_1}L^{p_1}\) with \(p_1=3p-4\) gives no loss if \(p_1<6\), i.e. exactly for \(p<\frac{10}3\). For \(\Theta_{12}\times\Theta_3\) the same with \(L^{3p/2}L^p\) for the first factor, \(p_1=\frac{3p}2-1<4\), i.e. again exactly \(p<\frac{10}3\) (here one needs the case \(n=3\) at the exponent \(p_1\): Theorem 1, or [P] for \(p_1<3+\varepsilon_3\)).
6. **Lacunary sets:** Littlewood-Paley in the lacunary coordinate and Minkowski's inequality; no loss for any \(p<\infty\).
7. **Sparse sets** (squares, Cantor sets, random subsets): numerically bounded, below the full lattice.
8. **Caps on a sphere** \(|\theta|^2=\) const, or \(|\theta-\theta_0|^2=\) const (not of tensor type, the points \(\theta\) not near a hyperplane of \(\mathbb R^3\)). With \(\theta=\frac12(\xi/\lambda+(1,1,1))\), \(\xi\in\mathbb Z^3\), \(|\xi|=\lambda\), \(\rho=\frac1{2\lambda}\), Theorem 1 for \(n=4\) contains the statement \(\|e_\lambda\|_{L^p(\mathbb T^3)}\le C_p\|e_\lambda\|_{L^2(\mathbb T^3)}\) for all Laplace eigenfunctions on \(\mathbb T^3\) and \(p<3\). This is a strong consequence, so I looked for a contradiction. The usual lower bound (all coefficients 1, near the origin) forces a loss only for \(p>6\). In arXiv:2508.05573v3 (11 November 2026; read: Section 1.1) the bound \(\lambda^\epsilon\) for \(p\le6\) is stated as Conjecture B, with the remark that the factor \(\lambda^\epsilon\) might be superfluous for \(p<\infty\). So no lower bound is known there which contradicts Theorem 1. The numerical suprema over all coefficients do not grow (Section 11).
9. **Random signs, arbitrary \(f_\theta\)** (bushes and other Kakeya type arrangements of tubes). By the inequalities of Khinchin and Minkowski (\(p\ge2\)) the mean over the signs of \(\|\sum\pm f_\theta\|_p^p\) is \(\le C_p\|(\sum|f_\theta|^2)^{1/2}\|_p^p\le C_p(\sum\|f_\theta\|_p^2)^{p/2}\). So for no arrangement of tubes and no \(p\ge2\) is there a loss with typical signs; a loss can come only from constructive interference. (Example: for all \(N^3\) tubes of width \(N=1/\rho\) and length \(N^2\) through the origin the left side is \(\lesssim N^{3p/2}N^4+N^8\) for \(p\ne\frac83\), and the right side is \(N^{3p/2}N^5\).)
10. **Arbitrary functions, small \(N=1/\rho\).** The norm of the operator \((u_\theta)\mapsto\sum_\theta P_\theta u_\theta\) from \(\ell^2(L^p)\) to \(L^p\) on a torus of side \(\rho^{-2}\), with smooth multipliers \(P_\theta\) of the caps, is up to constants the constant in (1.1). I maximised it over all functions by a monotone ascent (\(n=2,3,4\); start with exponential sums, with a bush, with random tubes, with noise). In all cases the largest value found agrees within 1 percent with the supremum over exponential sums (table in 11.5). So in this range of \(N\) general functions are not worse than exponential sums.

*Interpretation for Theorem 1.* At \(p<3\) the text needs neither a tensor structure nor lattices. The families that are not covered by the simple arguments above are those where the mass is concentrated near several hyperplanes at several scales, without product structure. This is what the slabs in Sections 5 to 9 are for. The restriction \(p<\frac{2(n-1)}{n-2}\) comes from two places at once: the \((n-1)\)-linear inequality (Corollary 6.3) and the rank \(n-1\) in the recursion of [P]. No example shows that it is necessary.

---

## 10. Interfaces with Sections 7 to 10 (no verdict)

* Section 7 uses (3.1) to (3.7) for a wave with other Hilbert space, but the same \(T,D_0,s,B\) and \(\Theta_F\subset\Theta_{F_i}\). This is legitimate: \(\mathcal L,N_0,\nu,g_i^*,U_i,c_\theta\) depend on \(T,D_0,\beta_i,\theta_i\) only.
* Section 9.5 uses Corollary 6.2 with \(w_0^2t_l\le C_w^2\) and Corollary 6.3 with \((r_-^2+w_0^2)t_l\le1+C_w^2\) (from \(r_l\ge r_-\) and \(r_l\ge2s\), \(s\le1\)), with slabs of scales \(r_a\le r_-\) (from (8.4)) that are admissible. So all hypotheses of Section 6 are satisfied.
* The index \(j_0\) in Corollary 6.3 depends on the class \(\mathcal C\); in (D1) the minimum over \(j_0\) is taken. Correct.
* \(\hat F_i^\flat\), \(F_i^\oplus\) are waves with (W5) and mass \(\le2\), so that Lemma 4.1 and Proposition 7.1 can be applied.
* I read Sections 7 to 10 several times and noticed no error.

---

## 11. Computer checks

These are tests, not proofs. All scripts and outputs are in `checks-all-dimensions/audit-a`.

**11.1 Identities.** `check_raise.py` (60 digits): random special systems of rank 1 are raised to rank \(n=3,4,5\) with the formulas of [P, Section 9]. The form (2.2), the block form of \(B\), \(B_V=I\), the polynomial \(w_{\rm new}\) and \(s'D_{0,\rm new}=\gamma c_*\Lambda\rho\) hold with errors \(<10^{-49}\). On the resulting systems of rank \(n\): (3.2) to (3.6) with errors \(<10^{-32}\), \(u_j\) up to \(2.6\cdot10^{14}\), \(\beta_i\) down to \(1.7\cdot10^{-9}\), \(|\nu|\le0.41\cdot2\sqrt n\). `check_lemma52.py` (\(n=3,4,5\), six seeds, \(C_w=60\)): Lemma 5.2(a) and (b) as identities; largest \(|H_\ell|/S=0.064\,C_1\), largest \(|J_0|/S=15.3\) (allowed: \(4\pi C_w+8\pi\sqrt n>750\)), largest letter \(0.062\,(2n+4)^{-1/2}\).

**11.2 Lemma 6.1.** `test_lemma61.py`: numerical maximum of \(P_1(\prod v_l^{\mathsf a})(0)/\prod(P_1v_l(0))^{\mathsf a}\) over sums of 5 or 6 gaussian tubes and planks that are tilted by at most \(\mu\); `planks_criterion.py`: the largest \(\mathsf a\lambda_{\max}\) for such tilts (Section 7.3; bounded if and only if \(\le1\)). Two numbers in the row "maximum" belong to two smallest widths.

| Case | \(\mathsf a\) | | \(\mu=0.02\) | \(\mu=0.1\) | \(\mu=0.3\) |
|---|---|---|---|---|---|
| \(n=3\), \(k=3\) (tubes) | 0.35 | \(\mathsf a\lambda_{\max}\) | 0.720 | 0.795 | 0.944 |
| | | maximum | 1.000, 1.000 | 1.000, 1.000 | 1.002, 1.000 |
| | 0.45 | \(\mathsf a\lambda_{\max}\) | 0.925 | 1.022 | 1.213 |
| | | maximum | 1.000, 1.000 | 1.144, 1.105 | 70.6 |
| \(n=3\), \(k=2\) (planks, tube) | 0.7 | \(\mathsf a\lambda_{\max}\) | 0.734 | 0.866 | 1.147 |
| | | maximum | 1.000, 1.000 | 1.006, 1.006 | 9.23, 9.85 |
| | 0.9 | \(\mathsf a\lambda_{\max}\) | 0.943 | 1.114 | 1.475 |
| | | maximum | 1.002, 1.002 | 6.56, 7.88 | 24306 |
| \(n=4\), \(k=3\) (planks, 2 tubes) | 0.35 | \(\mathsf a\lambda_{\max}\) | 0.722 | 0.807 | 0.966 |
| | | maximum | 1.000 | 1.000 | 1.000 |
| | 0.45 | \(\mathsf a\lambda_{\max}\) | 0.929 | 1.038 | 1.242 |
| | | maximum | 1.000 | 1.012 | not run |

So the lemma is not contradicted where it applies, and its conclusion does fail (as it must) when \(\mu\) is too large for the exponent.

`check_own_proof61.py` tests the formulas of my own proof in Section 7.1 on 40 random configurations (\(n=2,3,4\); sums of heat-evolved gaussians; automatic differentiation): the displayed equation for \((\partial_\sigma-\Delta')\mathcal W/\mathcal W\) holds with relative error \(<2\cdot10^{-15}\), and the two inequalities that follow it are never violated.

**11.3 Corollary 6.3.** `check_cor63.py`, quotient of the two sides of (6.4) without \(C\), on genuine waves of random special systems, 72 tests per entry, two seeds (Monte Carlo for the left side):

| | 2 slabs | 12 slabs | 40 slabs |
|---|---|---|---|
| \(n=3\), aligned phases | 1.14, 1.29 | 1.34, 1.14 | 1.14, 1.30 |
| \(n=3\), random phases | 1.06, 1.02 | 1.02, 1.04 | 1.03, 1.05 |
| \(n=4\), aligned phases | 0.84, 0.87 | 0.84, 0.89 | 0.90, 0.87 |
| \(n=4\), random phases | 0.80, 0.84 | 0.81, 0.84 | 0.83, 0.83 |

**11.4 Theorem 1, exponential sums.** \(R_p=\int|\sum_\theta a_\theta e(x\cdot\theta+x_n|\theta|^2)|^p\big/(\sum|a_\theta|^2)^{p/2}\), mean over one period. For \(\Theta=[N]^{n-1}\):

| \(n=4\) | \(p=2.5\) | \(p=2.9\) | \(p=3\) | \(p=3.2\) | \(p=\frac{10}3\) | \(p=3.5\) |
|---|---|---|---|---|---|---|
| \(a=1\), \(N=4\) | 1.386 | 1.941 | 2.134 | 2.610 | 3.010 | 3.632 |
| \(N=16\) | 1.457 | 2.293 | 2.643 | 3.659 | 4.700 | 6.686 |
| \(N=64\) | 1.474 | 2.450 | 2.915 | 4.481 | 6.421 | 11.03 |
| \(N=256\) | 1.477 | 2.514 | 3.051 | 5.105 | 8.144 | 17.18 |
| gaussian weight \(e^{-k^2/2\sigma^2}\), \(\sigma=4\) | 1.481 | 2.398 | 2.786 | 3.914 | 5.062 | 7.224 |
| \(\sigma=16\) | 1.507 | 2.646 | 3.210 | 5.135 | 7.523 | 13.12 |
| \(\sigma=64\) | 1.512 | 2.746 | 3.421 | 6.061 | 9.984 | 21.47 |

For \(p=3\) the increments from \(\sigma\) to \(2\sigma\) are 0.352, 0.248, 0.176, 0.124, 0.087 (\(\sigma=2,\dots,32\)): each is \(2^{-1/2}\) times the one before, as predicted, so the limit is finite (about 3.6). For \(p=2.9\), inside the range of Theorem 1, they are 0.238, 0.151, 0.097, 0.061, 0.039: each is \(2^{-0.65}\) times the one before, as predicted, limit about 2.8. For \(p=\frac{10}3\) the increments are constant (1.23), a logarithm; for \(p=3.5\) they grow. So the loss begins at \(p_c\), not at 3. (`test_f_examples.py`, `test_f_gauss.py`.)

*Supremum over all coefficients* (monotone ascent, `test_f_power.py`, `test_f_power_n4.py`), \(n=4\): \(p=2.9\): 1.954, 2.209, 2.333 for \(N=4,8,12\); \(p=3\): 2.152, 2.508, 2.691, 2.803 for \(N=4,8,12,16\); \(p=\frac{10}3\): 3.059, 4.079, 4.733, 5.206. \(n=3\): \(p=3\): 1.634, 1.745, 1.815, 1.855 for \(N=4,8,16,32\); \(p=3.5\): 2.279, 2.650, 2.952, 3.179. The maximisers have flat or gaussian profile.

*Other sets,* \(n=4\), \(p=3\), products of three equal sets, \(a=1\): squares \(\le2.33\), powers of 2 \(\le2.24\), Cantor sets \(\le2.46\), random subsets of \([256]\) \(\le2.37\). The same sets at \(p=\frac{10}3\): \(\le3.9\).

*Sphere* (`test_f_sphere.py`), frequencies \(\xi\in\mathbb Z^3\), \(|\xi|^2=m\), largest value found over all coefficients:

| \(m\) (number of points) | 5 (24) | 14 (48) | 41 (96) | 101 (168) | 194 (240) | 461 (360) | 689 (480) | 1001 (480) |
|---|---|---|---|---|---|---|---|---|
| \(p=2.9\) | 1.825 | 1.933 | 1.796 | 1.781 | 1.776 | 1.744 | 1.750 | 1.735 |
| \(p=3\) | 1.964 | 2.091 | 1.933 | 1.932 | 1.897 | 1.891 | 1.879 | 1.884 |
| \(p=4\) | 4.375 | 4.813 | 5.244 | 5.271 | 4.961 | 4.693 | 4.588 | 4.312 |

**11.5 Theorem 1, arbitrary functions.** `test_f_opnorm.py`: the \(p\)-th power of the norm of \((u_\theta)\mapsto\sum_\theta P_\theta u_\theta\), \(\ell^2(L^p)\to L^p\), on the torus of side \(N^2\) (item 10 in Section 9), largest value found from seven (for \(N\ge4\), \(n=4\): five) starting configurations; in brackets the supremum over exponential sums.

| | \(N=2\) | \(N=3\) | \(N=4\) | \(N=5\) | \(N=6\) | \(N=8\) |
|---|---|---|---|---|---|---|
| \(n=4\), \(p=2.9\) | 1.627 (1.627) | 1.821 (1.813) | 1.954 (1.954) | 2.031 (2.031) | | |
| \(n=4\), \(p=\frac{10}3\) | 2.139 (2.139) | 2.661 (2.654) | 3.059 (3.059) | 3.353 (3.353) | | |
| \(n=3\), \(p=3.5\) | 1.787 (1.787) | 2.085 (2.084) | 2.279 (2.279) | | 2.508 (2.508) | 2.650 (2.650) |
| \(n=3\), \(p=3.8\) | 2.049 (2.049) | 2.528 (2.528) | 2.853 (2.853) | | 3.280 (3.280) | 3.576 (3.576) |

For \(n=2\) and \(N=2,4,8,16\): \(p=4\): 1.500, 1.750, 1.875, 1.938, that is \(2-\frac1N\), the known value for exponential sums; \(p=5\): 1.921, 2.585, 3.028, 3.334. Both are below the critical exponent 6, and the increments decrease.

Starts with bushes, random tubes or noise begin with much smaller values and end, up to 1 percent, at the value of the exponential sums or below it. So in this range of \(N\) the exponential sums are the worst case, and for them there is no sign of a loss for \(p<\frac{10}3\) (11.4).

---

## 12. What was not checked

* Sections 7 to 11 of Part I and all of Part II: no formal verdict (Sections 7 to 10 were read, see Section 10 above).
* [P, Section 10] (top rank beyond \(\frac{2n}{n-1}\)): only read; it is not used in the note, Part I.
* The literature quoted in [P] and in the note, except for the places named above, and the priority claims.
* Explicit constants. The numerical tests cover \(n\le5\) and few scales.
* The Marcinkiewicz theorem and the Hardy-Littlewood maximal theorem were used as known.
