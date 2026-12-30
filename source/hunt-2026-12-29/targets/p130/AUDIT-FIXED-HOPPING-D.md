*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`, Sections 0, 1 and 10 to 12; the other sections are the subject of `AUDIT-FIXED-HOPPING-A.md`, `AUDIT-FIXED-HOPPING-B.md` and `AUDIT-FIXED-HOPPING-C.md`. The findings F1 to F4 are carried out in the published version. The sentence that Lemma 4 and Proposition 1 "seem to be new", which Section 7 of this report mentions, has been replaced there, because other texts of this collection contain such estimates. The programs of the numerical test and of the test of the unit square are in `checks/fixed-hopping-audit-d`. sha256 of the original report: eedd0ca414a14a88ffe18b20f294c359f19e52e26f01ac3fcb31b7ff1d5a8020.*

# Audit D of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`: Sections 0, 1, 10, 11, 12

Object: the audited version of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`, 144649 bytes, sha256 785bb065b9dfa6fc87026ecb99121eb422365fd35c7cbbf8e51efbc3c8c089b6 (checked). Written on 30 December 2026.

## 1. Verdict

**Sections 0, 1 and 10 to 12 as a whole: VALID WITH MINOR FIXES.** The fixes concern wording and references only (F1–F4 below). No statement, no step of a proof and no constant in Sections 1 and 10 has to be changed. The results of Sections 2–9 were used as they are stated there; they are the subject of the other three audits, and the verdict on Theorems 1 and 2 is conditional on them. I found no gap in these sections.

| item | verdict |
|---|---|
| Theorem 1 (from Theorem 2 and Proposition 2) | VALID |
| Theorem 2 (from Sections 4–9) | VALID |
| Corollary (Section 1.2) | VALID |
| Lemma 14 (compactness) | VALID |
| Lemma 15 (probability in finite volume), and the set \(\mathcal G\) | VALID |
| Section 10.3: assertions (a), (b), estimate (1.6) | VALID |
| Lemma 16, Section 10.4: assertions (c), (d), (1.7), (1.8) | VALID |
| Section 10.5: order of the choices | VALID (no circle) |
| Section 1: comments 1–6, remark after Theorem 2 | VALID (F2 is optional) |
| Section 0 | VALID WITH MINOR FIXES (F1) |
| Section 11 | VALID (F4 is optional) |
| Section 12 | VALID WITH MINOR FIXES (F3); all quotations are exact |

## 2. Findings

**F1 (Section 0, the sentence "We know of no other result for all times on a set of data of nearly full measure for this equation with a fixed hopping").** *What is wrong:* taken literally it is too general. G. Kopidakis, S. Komineas, S. Flach and S. Aubry, arXiv:0710.2621v1 (13 October 2007), pp. 1–2, prove with the conservation of norm and energy, for this equation with constant \(b\), every \(W\) and every dimension, that wave packets of sufficiently large amplitude cannot spread to arbitrarily small amplitudes. This is no localisation in the sense of (1.6), and it concerns large data, but it is a result for all times on a large set of data. *How serious:* wording. *Corrected text:* "We know of no other proof, for this equation with a fixed hopping, that the solutions stay localised near their initial profile for all times, or that they lie on invariant tori, on a set of data of nearly full measure. (Data of large amplitude cannot spread to arbitrarily small amplitudes, by the conservation of norm and energy: Kopidakis, Komineas, Flach and Aubry, arXiv:0710.2621v1, pp. 1–2.)"

**F2 (Sections 1.1, 1.2, constants for the examples).** The constants \(C_1,c_1,A_0\) depend on \(C_{\mathfrak a}\), and for the examples \(C_{\mathfrak a}\) depends on the profile: for \(\mathfrak a_x=e^{-\rho|x|}\) the first inequality in (1.4) forces \(C_{\mathfrak a}\ge\sup_ww^{M_0}e^{-\rho w}\), which tends to infinity for \(\rho\to0\); for \(\mathfrak a_x=w_x^{-M}\) it depends on \(M\) and \(\rho_0\). The theorem is correct; a reader of Section 0 may think that \(A_0\) is uniform in \(\rho\le\rho_0\). *How serious:* cosmetic. *Text to add after the examples:* "In these examples \(C_{\mathfrak a}\), and so also \(C_1,c_1,A_0\) in Theorem 1, depend on \(M\), \(\rho\) or \(\varsigma\)."

**F3 (Section 12, "Quasi-periodic solutions").** *Missing:* the time-periodic localised solutions \(\varphi(x)e^{-\mathrm iEt}\) of the same equation, found by C. Albanese and J. Fröhlich (Commun. Math. Phys. 116 (1988) 475–502) and by both with T. Spencer (Commun. Math. Phys. 119 (1988) 677–699). They are quoted in two texts which the note itself cites: arXiv:0805.4632v1, p. 4 (Remark), and arXiv:1108.2956v1, p. 4. These early rigorous results for all times on this equation should be named, "as quoted by Bourgain and Wang, arXiv:0805.4632v1, p. 4". *Optional* additions, all on solutions with finitely many frequencies (I read only the abstracts, for the second one only the review in zbMATH Open): J. Geng, Y. Sun and W.-M. Wang, "Quasiperiodic solutions to nonlinear random Schrödinger equations at fixed potential realizations", J. Math. Phys. (2023), doi 10.1063/5.0134120; the same authors, "KAM theorem for discrete nonlinear random equations at fixed potential realizations", Potential Anal. 65 (2026), no. 1, paper 5, doi 10.1007/s11118-026-10279-8; W.-M. Wang, "Anderson localized states of the nonlinear random Schrödinger equations revisited", Canad. Math. Bull. (9 November 2026), doi 10.4153/s0008439526102884. Also optional, in "Long times": the first diffusion bound of the kind of Cong and Shi is due to J. Bourgain and W.-M. Wang (Ann. of Math. Stud. 163 (2007), 21–42), for a nonlinearity whose coefficients decay in space, as quoted by Cong and Shi, arXiv:2008.10171v1, abstract, and by Mi, Sun, Wang and Zhao, arXiv:2612.26818v1, p. 2. *How serious:* credits, no influence on the mathematics.

**F4 (Section 11, item 3, optional).** The item speaks of \(M_0\) and \(\rho_0\) only. One could add: "\(A_0\) and \(c_1\) are extremely small as well." (Already the second inequality in (1.7) fails for a given \(j\) with a probability of the order \(a_j^{1/32}\); see the last item of the list in Section 8 for numbers.) *How serious:* cosmetic.

*Remark, no correction needed.* In Section 10.3 the bound \(|\langle\varphi_j,w-w'\rangle|\le Ca_x^{2-2\beta}\) is weaker than what the computation gives (nearly \(a_x^{4}\)); the weaker bound is sufficient.

## 3. Section 10 line by line

*Theorem D* is a literal quotation of Theorem 3 of [D] for \(p_j=1\) (hypotheses (H1)–(H4), conclusions (a)–(d)); the change in (c) is a consequence, as stated. The integers \(m_n\) depend only on \(m_0\), so the thresholds \(t_l\) of Section 9.2 do not depend on \(N\), and this is needed in 10.1. Lemmas 1 and 2 of [A] are quoted exactly in Section 7.1.

*10.1.* The five items in the definition of \(\mathcal A_N\) are exactly what Section 9 delivers: 1 from the first part of (9.9), 2 from (9.10), 3 from the definition of \(\mathbf G'\), 4 from (9.7), (6.5) and the second part of (9.9), 5 from the statement before (9.7). The definition is existential in \((V^0,\varphi,\omega,\mathsf x,g)\); so nothing has to be chosen measurably, and it does not matter that \(V^0\) depends on the box \(\mathsf Q\) and on \(N\).
Lemma 14(a): pointwise limits of the eigenvectors along a diagonal sequence; the eigenvalue equation at \(x\) contains finitely many values; orthonormality and the lower bound for \(\sum_x\varphi_j(x)^4\) by dominated convergence; completeness from \(\sum_j\varphi_j^{(n)}(x)^2=1\) with the bound \(a_j^{-2\beta}e^{-2\gamma_0|x-j|}\), which is summable in \(j\) by (4.4). This is the point where a naive argument fails (weak limits of orthonormal bases need not be complete), and it is treated correctly.
Lemma 14(b): 1. passes to the limit by Fatou's lemma; \(\mathcal L_X\) is finite since \(I_i\to0\) and \(|l|\) is bounded; the tail bound is uniform in \(n\); so \(g_j^{(n)}\to g_j\) uniformly on \(\mathbb T^{\Lambda_N}\), and 4., 5. follow. For \(N=\infty\) the components of \(\theta\) and \(\omega^{(n)}\) outside of \(\Lambda_{N_n}\) do not occur.

*10.2.* The conditional law of \((h,u)\), given a box \(\mathsf Q\), is uniform on \(\mathcal U\); in the coordinates \((g,v,\theta^0)\) the density is constant, since \(h\mapsto g\) is a translation for fixed \(u\) and \(d^2u_j=\frac12d\xi_jd\theta_j\). \(\mathcal U^2\) is compact, so all slices are measurable, and Fubini's theorem is used correctly; for non-admissible \((\mathsf B,g,\theta^0)\) the slice does not meet \(\mathcal U^1\). (9.6): \(2^{-0.07m_0}\le2^{0.07}A^{0.007\kappa}\). Summation over the boxes which contain a good potential gives \((1-CA^c)^2\) with (4.7). \(\mathcal G\) is an upper limit of closed cylinder sets, intersected with a closed set, hence a Borel set; \(\mathbb P(\limsup E_N)\ge\limsup\mathbb P(E_N)\) is the reverse Fatou inequality; \(\mathbb P(|z_x|^2<a_x^{1/2})\le2a_x^{1/2}\) holds for all \(\alpha_0\in[0,\frac12]\), and \(\sum_xa_x^{1/2}\le CA^{1/2}\).

*10.3.* The subsequence depends on \((V,z)\); this is harmless, because only the existence of \((\omega,\mathsf x,\mathcal K)\) is asserted. The tails of \(\mathcal K_x\) are dominated by \(Ca_x^{1/2-3\beta}\), uniformly in \(\theta\); so \(\mathcal K:\mathbb T^J\to\ell^2(J)\) is continuous. Uniqueness in \(\ell^2\) identifies \(\mathcal K(\mathsf x+t\omega)\) with \(q(t)\) for all \(t\in\mathbb R\), both signs (item 5 is stated for \(t\in\mathbb R\)). Injectivity: \(A^{\kappa/6}\le\frac1{10}\), \(\frac{10}9\cdot\frac1{10}=\frac19\), \(\frac\pi2\cdot\frac19=\frac\pi{18}<1\). \(l\cdot\omega\ne0\) from 3. in the limit (\(\ge t_l>0\)). Density: Kronecker's theorem for finitely many coordinates is sufficient in the product topology. Almost periodicity: uniform continuity on the compact group and Fejér means with values in \(\ell^2\). (1.6): \(D_{xy}\le1\), \(D_{xy}\le Ca_x^{-2\beta}e^{-\gamma_0|x-y|/2}\); \(\sqrt2(2R+1)^d+\dots\le(3R)^d\) for large \(R\), since \(\frac32>\sqrt2\); \(\max_{|y-x|\le R}a_y\le Ca_x^{1-8\rho_0/\gamma_0}\). The lower bound uses \(|q_x(0)|\ge a_x^{3/4}\) from the definition of \(\mathcal G\); all steps are right for every point \(\mathcal K(\theta)\).

*10.4.* All steps of Lemma 16 are right: (10.4), (10.5); exactly one \(k\) with \(|k-i|\le\varrho_i\), \(|E_k-\lambda_i|\le a_i^{2\beta}\) (for two of them the gap in (4.6) for \(V\) gives a contradiction, as \(\beta+\beta^2<2\beta\)); (10.6); injectivity from \(\sum_iO_{ki}^2=1\) and surjectivity by exchanging \(V\) and \(V^0\) (all assumptions are symmetric); (10.7) in both cases; (10.3). *Crossings of eigenvalues play no role:* the eigenfunctions of \(V\) and \(V^0\) are compared directly by their overlaps, not along a path of potentials, and \(\pi\) need not preserve the order of the eigenvalues. *Labels:* \((\psi_k)\) is an orthonormal basis of \(\ell^2(J)\) by Lemma 14(a) and \(\pi\) is a bijection of \(J\), so \((\hat\psi_j)\) is a basis labelled by the sites; the bound \(|\hat\psi_j(x)|\le a_j^{-1/100}e^{-\gamma_0|x-j|}\), with the full rate \(\gamma_0\), follows from (4.6) for \(V\), \(e^{\gamma_0|\pi(j)-j|}\prec1\) and (4.5). (1.7) and (1.8) then hold for the true eigenfunctions of \(H_V\) on \(\mathbb Z^d\): the changes are \(\prec a_j^{2+\kappa}\), to be compared with \(a_j^{1/5}|u_j|^2\ge\frac12a_j^{1/5+33/32}\) and \(a_j^{9/8}\).

*10.5.* The order is: \(K_1\) from (5.7) and \(K_2\) from (8.1), which depend on \(d\) only; then \(\ell_0,\ell_1,\ell_2,L,n_{\max}\); then \(\ell_*\) and the numbers \(C'\); then \(\beta\); then \(C_0\) (which contains neither \(\beta\) nor \(\ell_*\)); then \(M_0,\rho_0\); at last \(A_0\). (R1) needs \(\rho_0\ell_*C_0=\beta\), and this is the definition of \(\rho_0\). The factor 10 in (R2) needs only \(\varrho_j\le2\varrho_k\). Factors \((1+\ell\varrho_k)^{K_0}\) are absorbed by one factor \(a_k^{-\beta}\) for every \(K_0\), so \(\beta\) does not depend on \(K_0\). There is no circle. For \(d=1\) \(K_0=8\cdot576\) is absolute, so \(M_0\) is absolute, and \(\rho_0\) depends only on \(\gamma_0\).

## 4. Second derivations of the critical steps

### 4.1 Sections 10.1, 10.2: the good set can be taken compact, without upper limits

Let \(\Omega=[0,W]^J\times\{\alpha_0\le|\zeta|^2\le1\}^J\) with the product topology; it is compact and metrizable. For \(N\in\mathbb N\cup\{\infty\}\), \(N\ge N_0\), let \(E_N\) be the set of the \((V,z)\in\Omega\) such that \(V|_{\Lambda_N}\) is good, \((V|_{\Lambda_N},q(0)|_{\Lambda_N})\in\mathcal A_N\), and \(|z_x|^2\ge a_x^{1/2}\) for all \(x\in J\).

(i) \(E_N\) is compact for \(N\le\infty\). For \(N<\infty\) this is Lemma 14. For \(N=\infty\) the proof of Lemma 14 can be repeated with \(N_n=\infty\) for all \(n\): the bounds (10.1) and the bound of the tails of the Fourier series are uniform, and \(\sum_j\varphi_j^{(n)}(x)^2=1\) for all \(n\).

(ii) If \(O\subset\Omega\) is open and \(E_\infty\subset O\), then \(E_N\subset O\) for all large \(N\). Otherwise there are \(N_n\to\infty\) and \(p_n\in E_{N_n}\setminus O\); a subsequence converges to some \(p\notin O\), and \(p\in E_\infty\) by Lemma 14, a contradiction.

(iii) By Lemma 15 and \(\sum_x\mathbb P(|z_x|^2<a_x^{1/2})\le CA^{1/2}\) we have \(\mathbb P(E_N)\ge1-CA^{c'}\) for finite \(N\). So \(\mathbb P(O)\ge1-CA^{c'}\) for all open \(O\supset E_\infty\), and \(\mathbb P(E_\infty)\ge1-CA^{c'}\), since a Borel probability measure on a metrizable space is outer regular. ∎

This confirms the result of 10.2 without the upper limit of sets, and shows that all assertions of Theorem 2 hold on a *compact* set of this measure.

### 4.2 Section 10.4: approximate eigenvectors instead of (10.7)

Let \(V=V^0+h\), \(|h_x|\le a_x^{1+\kappa}\), both good, \(O_{ki}=\langle\psi_k,\varphi_i\rangle\). Let \(\mu_i=\langle\varphi_i,H_V\varphi_i\rangle=\lambda_i+(Sh)_i\) and \(r_i=(H_V-\mu_i)\varphi_i=h\varphi_i-(Sh)_i\varphi_i\). Then \(r_i\perp\varphi_i\), and \(\|r_i\|\le\|h\varphi_i\|\le Ca_i^{1+\kappa-\beta}\) by (4.6), (4.4).

*Step 1.* \(\sum_k(E_k-\mu_i)^2O_{ki}^2=\|r_i\|^2\). So the \(k\) with \(|E_k-\mu_i|>a_i^{2\beta}\) carry at most \(Ca_i^{2+2\kappa-6\beta}\) of the sum \(\sum_kO_{ki}^2=1\), and those with \(|k-i|>\varrho_i\) at most \(a_i^{10}\) by (10.5), (4.8). Hence there is a \(k\) with \(|k-i|\le\varrho_i\), \(|E_k-\mu_i|\le a_i^{2\beta}\). By the lower bound for \(|E_k-E_{k'}|\) in (4.6) it is unique; call it \(\pi(i)\). So \(1-O_{\pi(i)i}^2\le Ca_i^{2+2\kappa-6\beta}\).

*Step 2.* For \(k=\pi(i)\): \((E_k-\mu_i)O_{ki}=\langle\psi_k,r_i\rangle=\langle\psi_k-O_{ki}\varphi_i,r_i\rangle\), so \(|E_k-\mu_i|\le2(1-O_{ki}^2)^{1/2}\|r_i\|\le Ca_i^{2+2\kappa-4\beta}\). This is the second estimate in (10.3).

*Step 3.* \(\pi\) is injective, since \(O_{\pi(i)i}^2>\frac12\) and \(\sum_iO_{ki}^2=1\). It is surjective: if \(k\notin\pi(J)\), then \(O_{ki}^2\le1-O_{\pi(i)i}^2\) for every \(i\), so \(1=\sum_iO_{ki}^2\le C\sum_ia_i^{2+2\kappa-6\beta}\le CA^2<1\) for small \(A\), as \(6\beta\le0.06<2\kappa\). (No exchange of \(V\) and \(V^0\) is needed.)

*Step 4.* \(\frac12\le O_{\pi(i)i}^2\) and (10.5) give \(e^{\gamma_0|\pi(i)-i|}\prec1\), so \(|\hat\psi_i(x)|\prec e^{-\gamma_0|x-i|}\). For \(\delta_i=\hat\psi_i-\varphi_i\) we have \(\|\delta_i\|^2=2(1-|O_{\pi(i)i}|)\prec a_i^{2+2\kappa}\), and by \(|\delta_i(x)|\le\|\delta_i\|^{7/8}|\delta_i(x)|^{1/8}\)
\[ |\delta_i(x)|\prec a_i^{\frac78(1+\kappa)}e^{-\gamma_0|x-i|/8},\qquad\tfrac78(1+\kappa)>0.9 . \]
This is weaker than (10.3), but sufficient.

*Step 5.* For \(w=\mathcal K(\theta)\), \(|w_x|\prec a_x^{1/2}\), it follows that \(|\langle\hat\psi_j,w\rangle-\langle\varphi_j,w\rangle|\prec a_j^{1.4}\), so \(\bigl||\langle\hat\psi_j,w\rangle|^2-|K_j(\theta)|^2\bigr|\prec a_j^{1.9}\), while \(a_j^{1/5}|u_j|^2\ge\frac12a_j^{1.24}\). With item 4 of 10.1 this gives (1.7). In the same way \(\sum_i|\hat B_{ji}|\langle\hat\psi_i,q(0)\rangle|^2-B_{ji}|u_i|^2|\prec a_j^{1.9}\), and with item 2 and Step 2 we get (1.8), as \(\frac98<\frac54<1.9\). ∎

## 5. Sections 1, 0, 11

* *Setting.* \(H_V\) is bounded, the nonlinearity is locally Lipschitz continuous in \(\ell^2\), \(\sum|q_x|^2\) is conserved: one global solution. The three examples of profiles satisfy (1.4).
* *Comment 1:* right, see Section 7 below.
* *Comment 2:* \(a_y\le(1+|x-y|)^Ma_x\) gives the exponent \(M+2\); \(\sum_xw_x^{2\mathsf s-M}(\log)^{M+2}<\infty\) if and only if \(\mathsf s<\frac{M-1}2\) (\(d=1\)); the exponential case is the second inequality in (1.6).
* *Comment 3 and the Corollary:* Fubini and Chebyshev give \(\mathbb P_V(\mathbb P_z(\text{bad})>\lambda)\le C_1A^{c_1}/\lambda\); \(\lambda=C_1^{1/2}A^{c_1/2}\) is the statement in the comment; \(\lambda=A^{c_1/3}\) gives \(C_1A^{2c_1/3}\), summable for \(A=2^{-n}\); for pairs the sum of \(C_12^{-nc_1}\) converges. The laws for different \(A\) are mutually singular, since \(\sup_x|q_x(0)|^2/\mathfrak a_x=A\) almost surely.
* *Comment 4:* right (\(t\to\epsilon t\), \(q\to\epsilon^{1/2}q\), \(W=W'/\epsilon\), \(A\to A/\epsilon\)). *Comments 5, 6:* right.
* *Unit disc:* the case \(\alpha_0=0\) is covered. It is used that \(|z_x|^2\) has a density \(\le2\) and that the areas are at least \(\frac\pi2a_x\); small values of \(|z_x|\) are excluded with a summable probability.
* *Remark after Theorem 2:* right for \(t\ge t_0\), and for smaller \(t\) (H) is empty after enlarging \(C_H\).
* *A simple test of Theorem 2:* for \(T=0\) (H) is true, \(\psi_j=\delta_j\), \(E_j=V_j\), \(B_{ij}=b_j\delta_{ij}\), and \(q_j(t)=q_j(0)e^{-\mathrm i(V_j+b_j|q_j(0)|^2)t}\); all assertions are true, and (1.7), (1.8) hold with the error 0. In general \(\frac12\sum_{i,j}B_{ij}|u_i|^2|u_j|^2\) is the mean value of \(\frac12\sum_xb_x|q_x|^4\) over the angles, so the factor \(2-\delta_{ij}\) in (d) is right.
* *Section 0* says what is proved, apart from F1. "70 groups", "12 numbers", "six sites" agree with Section 3.
* *Section 11:* item 1 is right: \(a_x\ge(\mathfrak a_0/C_{\mathfrak a})Ae^{-\rho_0|x|}\). The explanation of the difference to finitely supported data is right: for such data \(|\langle\psi_j,q(0)\rangle|^2\) is of the size of the tails, \(e^{-2\gamma|j|}\), so the forcing of a distant eigenfunction by the core is not small in comparison with its own amplitude, and the distant actions cannot be varied independently. Item 5: for the unit square I recomputed the eigenvalues \(p,p',r_\pm\), \(r_++r_-=p+p'\), and the gradient \(\frac12+\frac12-\frac12-\frac12=0\) at all four sites (also numerically).

*General questions.* No constant is used before it is chosen (10.5). \(C_1,c_1,A_0\) do not depend on \(N\), \(b\), \(\alpha_0\) or \(V^0\), and on the profile only through \(C_{\mathfrak a}\). The only sentence which says more than is known is the one in F1. The smallness of \(A\) and the exceptional set of pairs \((V,z)\) are stated in the theorems; I found no other assumption of smallness or genericity in Section 10.

## 6. Is the theorem plausible?

Yes, I see no conflict with what is known.

*Numerics and physics.* The slow spreading in the numerical literature (review: arXiv:1108.2956v1) concerns data with small support and amplitudes of order one. The physical theories themselves predict localisation with a probability close to one for small amplitude: M. V. Ivanchenko, T. V. Laptyeva and S. Flach, arXiv:1108.0899v1 (3 August 2011), (8), (9), estimate the probability of localisation for a packet of fixed energy \(E\) in the limit of infinite size by \(e^{-6\kappa E}\) (from above, for a related chain), which is \(<1\) for \(E>0\) and tends to 1 for \(E\to0\); D. Basko, arXiv:1005.5033v3, p. 22, gives \(e^{-\bar wL}\) for the probability that a chain of length \(L\) with constant density contains no chaotic spot, where \(\bar w\sim\min\{\tau\rho,\rho^2\}\) and \(\rho\) is the density, and calls this the fraction of the phase volume occupied by KAM tori. For a decreasing density the expected number of resonant spots in the whole chain is then of the order \(\sum_xa_x^c\), which is finite for a large \(M_0\) and tends to \(0\) with \(A\). This is the form of the estimate \(1-C_1A^{c_1}\), and it explains why a power \(M_0\) (large, if \(c\) is small) is needed and why an exceptional set remains for every \(A\). M. Johansson, G. Kopidakis and S. Aubry (arXiv:1007.1912v1, abstract) suggested such tori.

*Rigorous results.* The upper bounds for long times (Wang–Zhang, Cong–Shi, Mi et al.) and the results on slow transport at positive density (De Roeck, Huveneers, Prośniak) do not contradict it. W. De Roeck, L. Giacomin, A. Hannani and F. Huveneers, arXiv:2502.02344v1 (4 February 2025), Theorem 1, prove a lower bound for the maximum of the packet in a related model with finitely supported data; this is no upper bound for the spreading in the sense of (1.6), and there is no conflict.

*Limits.* The result is of KAM type: \(A_0\) is extremely small, \(\rho_0\le10^{-5}\gamma_0\), \(M_0\ge4\cdot4608\cdot100\). It says nothing about the amplitudes in the numerical experiments.

## 7. Section 12 and the novelty claims

*Quotations.* I opened all 15 arXiv texts which Section 12 cites (1108.2956v1, 1007.1912v1, 2212.05771v1, 0805.3520v1, 0805.4632v1, 2201.00173v1, 2308.11243v2, 2008.10171v1, 2612.26818v1, 1107.1094v1, 0912.3568v1, 0804.3202v3, 1004.1261v2, 0809.0121v1, 0804.4231v2). Numbers, versions, dates, theorem and page numbers and the literal quotations are right.

*Search* (arXiv, Crossref, zbMATH Open, up to 30 December 2026; OpenAlex was not available because of its rate limit): two rounds, with the words almost periodic, full dimensional and infinite dimensional tori, invariant tori, KAM, Birkhoff normal form, product measure, typical data, each together with random, disordered, Anderson, lattice, nonlinear Schrödinger; and the names of the authors in this field. I found no other result on almost periodic solutions or tori of full dimension for the lattice NLS with a random potential and a fixed hopping, no other localisation result for all times for typical data of a product measure, and nothing which contradicts "seem to be new" for Lemma 4 and Proposition 1. The introduction of the most recent related paper (Mi, Sun, Wang and Zhao, arXiv:2612.26818v1, 16 December 2026, p. 3) says the same of the known KAM constructions for random and quasi-periodic lattice models: "these constructions establish localization only for initial data in a set of very small measure". All this is the result of a search, not a proof of novelty. See F1 and F3 for the additions.

## 8. Numerical test

*Set-up.* Chain \(|x|\le80\) (161 sites), \(W=4\), \(b_x=1\), \(\mathfrak a_x=e^{-\rho|x|}\), \(z_x\) uniform in the unit disc (\(\alpha_0=0\)). Strang splitting with the exact linear propagator, step 0.25 (4 pairs up to \(t=10^7\): relative error of the norm at most \(3\cdot10^{-8}\), of the energy at most \(10^{-4}\); compared with a Runge–Kutta method of order 8 on a short chain, and, for \(t\le10^4\), with half the step). 160 pairs \((V,z)\) up to \(t=10^6\) and 40 pairs up to \(t=10^7\), each for eight values of \(A\). The actions \(|\langle\psi_j,q(t)\rangle|^2\) of the eigenfunctions of \(H_V\) were recorded every 10 units of time; the labels \(j\) were given by the bijection which maximises \(\sum_j\psi_j(j)^2\).

*What cannot be tested.* \(\rho_0\le10^{-5}\gamma_0\) and \(A_0\) are far below everything that can be computed; I took \(\rho=0.1\), which is smaller than the rate of decay of \(\psi_j(x)^2\) (twice the Lyapunov exponent, which is at least 0.158 for \(W=4\)). The literal estimate (1.6) is trivial for such chains, because \(R_x\) is larger than the chain. So I tested a sharper form, without the factor \((3R_x)^2\) and with the fixed radius 20 in place of \(R_x\).

*Results for \(t\le10^7\), \(\rho=0.1\), 40 pairs:*

| \(A\) | \(\sup_{t,x}\lvert q_x\rvert^2/\max_{\lvert y-x\rvert\le20}a_y\), median (90 % quantile) | fraction with all relative changes of the actions \(\le a_j^{1/5}\) | fraction with all relative changes \(<\frac12\) |
|---|---|---|---|
| \(3\cdot10^{-2}\) | 8.6 (20), growing in time | 0 | 0 |
| \(10^{-2}\) | 2.9 (4.5) | 0 | 0 |
| \(10^{-3}\) | 2.9 (3.7) | 0.05 | 0.23 |
| \(10^{-4}\) | 2.9 (3.5) | 0.48 | 0.88 |
| \(10^{-5}\) | 2.8 (3.4) | 0.85 | 1.00 |

* For \(A\le10^{-3}\) the profile is preserved, and the first column hardly changes between \(t=10^5\) and \(t=10^7\) (2.5 to 2.9). For \(A=10^{-4}\) the last column is 0.95, 0.90, 0.90, 0.88 at \(t=10^4,10^5,10^6,10^7\).
* The mean number of places in the chain where an action changes by more than one half (160 pairs, \(t\le10^6\)) is 1.29, 0.12, 0.0125 for \(A=10^{-3},10^{-4},10^{-5}\), so it is roughly proportional to \(A\). This is the behaviour behind a bound of the form \(1-C_1A^{c_1}\).
* Lower bound in (1.6), with the radius 10: the ratio of the two sides without the factor \(\frac12\) was at least 2.5 in all runs with \(A\le10^{-3}\).
* (1.8): tested at the sites with \(a_j^{9/8}t\ge50\), \(t=10^7\). For \(A=10^{-4}\) (33 sites) it holds in all 40 cases, for \(A=10^{-3}\) (79 sites) in 93 %.
* Large amplitude: for \(A=0.1\) the first column grows (2.3, 3.4, 14.7 at \(t=10^4,10^5,10^6\)); the core spreads into the tails, as in the literature. This is no contradiction, since \(A\) must be small.
* Contrast, \(\rho=1\) (faster than the decay of the eigenfunctions, 80 pairs, \(t\le10^5\)): even for \(A=10^{-5}\) all relative changes are \(<\frac12\) in 9 % of the cases only. This suggests that the restriction to slowly decreasing data in (c) is not only an artefact of the proof, and it agrees with the explanation in item 1 of Section 11.
* Power profile \(\mathfrak a_x=w_x^{-4}\) (160 pairs, \(t\le10^6\); 4 is far below \(M_0\)): all relative changes are \(<\frac12\) in 49 %, 95 %, 99 % of the cases for \(A=10^{-3},10^{-4},10^{-5}\).
* Lemma 16 (301 sites, \(a_x=Ae^{-0.01|x|}\), \(|h_x|\le a_x^{33/32}\), 40 pairs \((V^0,h)\) for each \(A\)): for \(A=10^{-3}\) and \(10^{-4}\) the perturbation changes the rank of 75 and 2 eigenvalues, but \(O_{\pi(i)i}^2>\frac12\) for all \(i\); the medians of \(|\hat E_i-\lambda_i-(Sh)_i|\) and of \(1-O_{\pi(i)i}^2\) decrease like \(A^{2+2\kappa}\) for \(A=10^{-1},\dots,10^{-5}\).
* The second inequality in (1.7) for *all* \(j\) needs extremely small \(A\): for these 161 sites it holds in 0 of 160 cases for \(A=10^{-32}\), and in 55 % for \(A=10^{-64}\). See F4.

*Conclusion.* The numerical results agree with Theorem 1. For the smallest \(A\) the times are not long in the natural unit \(1/a_j\) of the distant sites, so this is a sanity check and nothing more.

## 9. What was not checked

* The proofs of Sections 2–9 (the subject of the other three audits); I used their statements, and checked only that Section 10 uses them as stated.
* The papers in F3 which are marked "abstract" or "review" were not available to me in full.
* The numerical computations are a sanity check in floating-point arithmetic, not a part of a proof.
