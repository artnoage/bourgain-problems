*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`, Sections 4 to 6; the other sections are the subject of `AUDIT-FIXED-HOPPING-A.md`, `AUDIT-FIXED-HOPPING-C.md` and `AUDIT-FIXED-HOPPING-D.md`. The five optional clarifications of Section 2 are carried out in the published version. The programs are in `checks/fixed-hopping-audit-b`. sha256 of the original report: 5e4209af3b4dddd17f79529882becd7de49c65ab184e7563764c7d5b966a3482.*

# Audit B of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`: Sections 4, 5, 6 (Lemmas 5–10)

30 December 2026. Object: the audited version of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`, sha256 `785bb065…c089b6` (checked). The companions are called [A] = `RESULT.md` and [D] = `NOTE-GIVEN-DATUM.md`, as in the note. I read the whole text once and Sections 4 to 6 twice, line by line; the second pass was a search for errors. I did not look for or read any other report on this text.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Sections 4.1–4.3: numbers, relation \(\prec\), (4.6), (4.7), (R1)–(R4) | VALID |
| Lemma 5 | VALID |
| Lemma 6 | VALID |
| Section 5.1, (5.2)–(5.6), and Lemma 7 | VALID |
| Section 6.1, (6.1), and the coordinates of Section 6.2 | VALID |
| Lemma 8 | VALID |
| Lemma 9 (a), (b) | VALID |
| Lemma 10 (1), (2), (3) and the Borel remark | VALID |
| **Sections 4 to 6 as a whole** | **VALID** |

I found no gap and no false statement. Nothing has to be changed. Section 2 lists five optional clarifications.

## 2. Findings (all optional, none affects the proof)

1. **After (6.3).** (6.3) bounds \(\Delta_{ij}\) by \(a_j^{10}\), but (6.7) and Lemma 9 use \(|\Delta_{ji}|\le a_j^{10}\). This is true because \(\Delta\) is symmetric. Possible addition: "\(\Delta\) is symmetric."
2. **Lemma 7.** The statement says that all polynomials are real; the proof shows it only for \(F_B\). Possible addition: "The bracket (4.9) of two real functions is real, so \(T_1,T_2\) are real."
3. **Lemma 10(3).** Lemma 9(a) is used at the moved points and needs \(|\tilde h_x|\le a_x\) there. This follows at once from \(|h_x|\le a_x^{1+\kappa}\) and \(|\tilde h_x-h_x|\prec a_x^{1+2\kappa}\), but it is not said.
4. **Definition of \(\prec\).** After \(n\) brackets the exponent \(C'\) contains factors \((1+\beta)^n\). So "depends only on \(d\)" means: uniformly for \(\beta\in(0,\frac1{100}]\). One could say so.
5. **(1.3)/(5.5).** The sign condition is used only through \(|G_j|\ge a_j^\beta\). I found no place where it matters that all \(G_j\) have the same sign (searched in the whole text, audited only in Sections 4 to 6).

## 3. What was re-derived

**4.1.** \(A^{\kappa/10}\le2^{-m_0}<2A^{\kappa/10}\). In units of \(\frac1{32}\) the exponents of \(\hat I,\nu,\tau,I,a^{n_*}\) are 33, 41, 42, 43, 44, and (4.2) reads \(86=41+43+2\), \(88=41+43+4\). \(C_0\gamma_0\ge40\cdot30.125=1205\), so \(\rho_0\le8.3\cdot10^{-6}\gamma_0\). The sum \(\sum a_j^x\), \(x\ge\frac1{128}\), converges because \(M_0x\ge\frac{200}{128}d>d\). In (4.4) the remaining rate is at least \(\frac{\gamma_0}{100}-\frac{\gamma_0}{1000}>0\).

**4.2.** \((t\,w_j)^{K_0}\le Ca_j^{-\beta/4}\le a_j^{-\beta/2}\). So (1.9) gives (4.6) even with \(\beta/2\) in place of \(\beta\), and (4.7) holds with \(c=\beta c_H/(4K_0)\). \(M_0\) depends on \(d,K_0\) and \(\rho_0\) on \(d,\gamma_0\), as Theorem 2 claims.

**4.3.** (R1): \(\rho_0\ell_*C_0=\beta\), so the loss \(a_k^{-|x|\beta}\) does not depend on \(\ell\le\ell_*\). (R2): the diameters are \(5\ell\varrho_k\) for \(k\in\mathsf A\), and \(5\ell\varrho_j\le10\ell\varrho_k\) for \(k\in\mathsf A_i\); the number of the sets plays no role. (R3), (R4): as in the text.

**Lemma 5.** With \(C'_G,C'_H\) for the factors one gets \(C'\le(C'_G+C'_H)(1+\beta)+1\). The derivatives and the sum over the common index give at most \(nn'\).

**Lemma 6.** \(n\le\frac4\delta e^{\delta n/10}\) holds since \(\sup_{t>0}te^{-t/10}=10/e<4\). The two starred sums are complete: \(k\) lies in \(\operatorname{supp}\lambda\) or in \(\operatorname{supp}\mu\).

**Section 5.** The coefficient bound \(2b_*\sum_x|\varphi_i\varphi_j\varphi_m\varphi_n|\) comes from \(\frac12\cdot2\cdot2\). (5.3), (5.5), (5.6) are correct, and the cut-offs in \(S^\le,B^\le\) are exactly the supports of the diagonal monomials of \(P^\le\). The sign of \(F_B\) is right: \(\{N_\lambda,F_B\}=Z_4-P^\le\). The formulas for \(T_1,T_2\) and the degrees \(\ge6\) and \(\ge2K_1+4\) are right, with \(n_{\max}=2K_1+6\).

**Section 6.** (6.1), (6.4)–(6.7), Lemmas 8, 9, 10: see Sections 4 and 5 of this report.

## 4. Results of the check, in eight groups of questions

**(a) Constants.** The order is \(s,\kappa,n_*\); then \(K_1,K_2,\ell_0,n_{\max},\ell_1,\ell_2,L\) (functions of \(d\)); then \(\ell_*\); then the numbers \(C'\); then \(\beta\); then \(C_0,M_0,\rho_0\); then \(A_0\). There is no circle: \(C'\) does not depend on \(\ell_*\) (see (R1)), and \(L\) is defined without reference to Lemma 10. "\(A\) small" uses \(a_j\le A\) only in the direction \(Ca_j^c\le1\), so it is uniform in \(j,N\), the box, \(V^0\), \(b\), \(\alpha_0\) and the profile. Extreme profiles: if \(\mathfrak a\) is flat on a long stretch, \(\varrho\) is constant there. If \(\mathfrak a_x=e^{-\rho_0|x|}\), then \(\varrho_k=C_0\log\frac1A+\frac\beta{\ell_*}|k|\), so \(\varrho\) has the small Lipschitz constant \(\beta/\ell_*\), and the number of the sites within \(\ell\varrho_k\) is polynomial in \(|k|\) while \(a_k^{-\beta}\) is exponential. (R1)–(R4) hold in both cases.

**(b) The relation \(\prec\).** The number of iterations is bounded in terms of \(K_1,K_2\) (292 and 4659 for \(d=1\)) and the number of factors. It depends only on \(d\), and on nothing that is chosen later.

**(c) First normal form.** Removed are all monomials of \(P^\le\) with \(\mathbf a\ne\mathbf a'\). For \(h_xu_i\bar u_j\) this gives \(l=e_i-e_j\). For \(u_iu_j\bar u_m\bar u_n\) it gives \(|l|=4\), or \(|l|=2\) if one index cancels. So \(|l|\in\{2,4\}\), \(\sum l_i=0\) is enough. \(F_B\) contains the \(h\)-monomials, and \(h\) is constant under its flow. With \(\frac{K_1}{10}\ge3n_*+23+2d\) the remainder \(T_2\) has the size \(a_k^{K_1+2}\), which is what Lemma 11(b) needs. \(P^>\) is kept and treated there.

**(d) Section 6.1.** For fixed \(N\) there are finitely many boxes, so \(V^0(\mathsf Q)\) is a function on a finite set and there is no measurability problem. A potential in a box without a good potential is not good, so (4.7) bounds the measure of these boxes. Given the box, \(U\) is a fixed orthogonal matrix, so \((h,u)\) is uniform on \(\mathcal U\). (6.1) is (4.4) with \(p=\frac12\).

**(e) Section 6.2.** \(d^2u_j=\frac12d\xi_jd\theta_j^0\), \(dv_j=|G_j|d\xi_j\), and \(h\mapsto g\) is a translation for fixed \(u\). So the Jacobian is constant, \(\prod_j2|G_j|\). In Lemma 8 both cases are right: every \(x\) that contributes satisfies \(|i-x|+|j-x|>\frac12\min(\varrho_i,\varrho_j)\), and \(\gamma_0C_0/2=20(3n_*+24+2d)>600\). The bound \(1\le|b_x|\) enters only in \(|G_j|\ge\sum_x\varphi_j(x)^4\ge a_j^\beta\), and from there in (6.4), (6.5), Lemma 9 and Lemma 10(2), (3).

**(f) Lemma 9.** When \(v_j\) moves with \(g\) fixed, \(\xi_j\) changes, and so do all \(h_x\) with \(\{j,x\}\in\mathcal R_1\). The change of \((S^\le h)_i\) is treated exactly by Lemma 8, and the change of the \(h\)-monomials in \(\xi'\) by the factor \(a_j^{-1}\prec a_j^{-1-\kappa}\). \(F_B,S,B,G\) depend only on \(V^0\). So nothing is forgotten.

**(g) Lemma 10.** Exponents: (1) \(\kappa\). (2) \(\frac{42-33}{32}\) before and \(\frac{42-34}{32}=\frac14\) after the constants are absorbed; the step for \(\tilde q\) needs \(\frac{51}{64}>\frac12\). (3) \(\frac{41-34}{32}=\frac7{32}\). For \(\mathcal U^+\): \(\sum_xa_x^{\kappa/2}\) with \(\frac\kappa2=\frac1{64}\ge\frac1{128}\) converges. The factor per site is \((1+4a_x^{\kappa/2})(1+4a_x^\kappa)\), also when \(\alpha_0a_x<a_x^{1+\kappa}\). Boxes near \(v_j=0\) are excluded by (1), boxes near the boundary of \(\mathcal U\) by the distances \(\epsilon_x\). The number of the \(l\) with \(j\in\operatorname{supp}l\) is at most a power of \(\varrho_j\), so \(\prec1\).

**(h) Numerical test.** See Section 6; both claims are confirmed.

## 5. Second derivation of the most critical step (Lemma 10(3), with Lemma 8 and Lemma 9(a))

I use neither the coordinates \((g,v,\theta^0)\) nor Lemma 8 nor a division into intervals. Take the coordinates \((h,\xi,\theta)\), in which the volume is \(2^{-|\Lambda|}dh\,d\xi\,d\theta\). Fix \(l\), and \(j\in\operatorname{supp}l\) with \(|l_j|\) maximal. Let

\[ \Phi_t(h,\xi,\theta)=\Bigl(h_x+\frac{2b_xS^\le_{jx}}{G_j}t,\ \xi_i-\frac{\delta_{ij}}{G_j}t,\ \theta\Bigr),\qquad X=\frac1{G_j}\Bigl(-\partial_{\xi_j}+2\sum_xb_xS^\le_{jx}\partial_{h_x}\Bigr). \]

\(\Phi_t\) is a translation, so it preserves the volume.

*(i) The derivative.* Directly from (6.6),

\[ X\omega_i^B=\frac1{G_j}\Bigl(2\sum_xb_xS^\le_{ix}S^\le_{jx}-B^\le_{ij}\Bigr)+\sum_mB^\le_{im}X(\xi_m'-\xi_m). \]

* For \(i=j\) the bracket is \(G_j-2\sum_{x:\{j,x\}\notin\mathcal R_1}b_xS_{jx}^2\).
* For \(i\ne j\), \(\{i,j\}\in\mathcal R_1\), it is \(-2\sum b_xS_{ix}S_{jx}\) over the \(x\) with \(\{i,x\}\notin\mathcal R_1\) or \(\{j,x\}\notin\mathcal R_1\).
* For \(\{i,j\}\notin\mathcal R_1\) it is \(2\sum_xb_xS^\le_{ix}S^\le_{jx}\), where \(|i-x|+|x-j|\ge|i-j|>\frac12\varrho_j\).

All these sums are at most \(a_j^{10}\) by (5.5). A monomial of degree \(n\ge4\) in \(\xi_m'-\xi_m\) gives at most \(a_j^{n/2}(a_j^{-1-\kappa}+a_j^{-1})\prec a_j^{1-\kappa}\), the first term from \(u_j\) and the second from the \(h_x\). So \(X(l\cdot\omega^B)=l_j+O(a_j^{1-\kappa-\kappa/500})\), and its modulus is at least \(\frac12\).

*(ii) A transport lemma.* Let \(\Phi_t\mathsf E\subset\mathsf E^+\) for \(0\le t\le\mathsf t\), \(|f|<2\nu\) on \(\mathsf E\), and let \(Xf\) be continuous with \(|Xf|\ge\frac12\) on all \(\Phi_t\mathsf E\). Then \(\mathsf t\operatorname{Vol}(\mathsf E)\le8\nu\operatorname{Vol}(\mathsf E^+)\).

Proof. By invariance and Fubini \(\mathsf t\operatorname{Vol}(\mathsf E)=\int_0^{\mathsf t}\operatorname{Vol}(\Phi_t\mathsf E)dt=\int_{\mathsf E^+}|T(p)|dp\) with \(T(p)=\{t\in[0,\mathsf t]:\Phi_{-t}p\in\mathsf E\}\). Let \(t_*\in T(p)\), \(p_*=\Phi_{-t_*}p\in\mathsf E\). For \(t\in T(p)\), \(t\le t_*\), we have \(\Phi_{-t}p=\Phi_{t_*-t}p_*\). The function \(\tau\mapsto f(\Phi_\tau p_*)\) has on \([0,\mathsf t]\) a derivative of constant sign with modulus \(\ge\frac12\), so it is in \((-2\nu,2\nu)\) on a set of length at most \(8\nu\). Let \(t_*\to\sup T(p)\). ∎

*(iii) The moved points.* For \(\mathsf t=a_j^{1+2\kappa}\) and \(\mathsf E=\mathcal E_l\) the changes are \(\prec a_j^{1+2\kappa}\) in \(\xi_j\) (allowed: \(\frac12a_j^{1+\kappa}\)), \(\prec a_x^{1+2\kappa}\) in \(h_x\) (allowed: \(a_x^{1+3\kappa/2}\)), and \(\prec a_x^{1+3\kappa/2}\) in \(|q_x|^2\) (allowed: \(a_x^{1+\kappa}\)). So \(\Phi_t\mathcal E_l\subset\mathcal U^+\).

*(iv) Result.* \(\mathbf P(\mathcal E_l)\le\frac{8\nu(l)}{\mathsf t}\frac{\operatorname{Vol}\mathcal U^+}{\operatorname{Vol}\mathcal U}\le\frac{16\nu(l)}{\mathsf t}\prec a_j^{7/32}\), the bound of the text. What is needed is \(\nu_j\ll\mathsf t\ll a_j^{1+\kappa}\), i.e. \(41>34>33\).

*Why both \(h\) and \(\xi_j\) must move.* Take two sites, \(\varphi_1=(c,s)\), \(\varphi_2=(-s,c)\), \(b=1\), \(l=(1,-1)\). Then \(S^{\mathsf T}l=(c^2-s^2)(1,-1)\) vanishes for \(c^2=\frac12\), and \(Bl=(1-6c^2s^2)l\) vanishes for \(c^2s^2=\frac16\). So neither the potential alone nor the actions alone are sufficient. Both cannot vanish together, because \(B=2SbS^{\mathsf T}-\operatorname{diag}(G)\) (with \(b\) the diagonal matrix) gives \(Bl=-Gl\) if \(S^{\mathsf T}l=0\). This is the reason why the device of Section 6.2 works.

## 6. Tests (evidence, not proof)

**Exact algebra** (Gaussian rationals, 4 sites, rational orthogonal \(U\), arbitrary downward closed cut-offs, 12 trials). All of the following hold exactly: signs in (4.9), (4.10); (5.2) and its coefficient bound; (5.6); \(F_B\) real; \(\{N_\lambda,F_B\}=Z_4-P^\le\); \(T_1,T_2\) for \(K_1=2,3\) with their degrees; (6.3) with the formula for \(\Delta\); symmetry of \(\Delta\).

**(R1)–(R4)** by brute force (200000 configurations each) for \(w^{-200}\), \(e^{-\rho_0|x|}\), a profile that is flat and then exponential, and a triangle wave of slope \(\pm\rho_0\): no violation.

**Lemma 8 with active cut-offs** (61 sites, true eigenvectors, artificially small \(C_0\)): error of the identity below \(10^{-15}\), \(\Delta=0\) outside \(\mathcal R_{10}\), and the bound of the proof holds.

**Frequencies of the true nonlinear system** (symplectic integration, frozen \(V^0\), \(h\ne0\), derivatives by differences):

| \(N\) | \(W\) | \(A\) | \(g\) fixed: \(\max\lvert\partial\omega_i/\partial v_j-\delta_{ij}\rvert\) | \(h\) fixed: largest off-diagonal column sum |
|---|---|---|---|---|
| 6 | 5 | 1e-3 / 1e-4 / 1e-5 | 1.6e-2 / 1.6e-3 / 1.5e-4 | 14.6 |
| 8 | 6 | 1e-4 / 1e-5 | 2.3e-4 / 5.6e-5 | 6.9 |
| 8 | 2 | 1e-5 / 1e-6 | 4.8e-4 / 6.7e-5 | 19.8 |
| 8 | 12 | 1e-4 | 8.8e-4 | 3.7 |
| 10 | 8 | 1e-4 / 1e-5 | 1.4e-3 / 2.3e-4 | 10.8 |

**Lemma 9(a) directly** (5 sites, \(K_1=1,2\), \(A=10^{-3},\dots,10^{-6}\)): \(\max|\partial r_i/\partial v_j|\le2.6A^{1-\kappa}\), also with one action \(\frac12A^{1+\kappa}\) and with strongly overlapping eigenfunctions. With \(h\) fixed the error is 2.0–2.3. The Jacobian is \(\prod2|G_j|\) to 8 digits.

**(6.6) along a true orbit:** the oscillation of \(\xi_j'\) falls from \(O(A^2)\) for \(K_1=0\) to \(O(A^3)\) for \(K_1\ge1\). This confirms the sign of \(F_B\) and the direction of the flow.

**Lemma 10** (9 sites, \(a_x=Aw_x^{-4}\), \(A=10^{-16},\dots,10^{-160}\)):

* P(not (1)) divided by \(\sum a_x^\kappa\) tends to about 1.1.
* P(not (2)), computed with the displacements linearised in the box, divided by \(\sum a_x^{9/32}\) is nearly constant (513 to 497). So in this example the displayed bound \(8\sum a_x^{1/4}\) is true only below \(A\approx10^{-57}\), and the volume factor of \(\mathcal U^+\) is at most 2 only below \(A\approx10^{-90}\). This is no error, but it shows how small "\(A\) small" is.
* (3), with the linear part of \(\omega^B\) only (without \(r\)) and the worst value of \(l\cdot\lambda\): \(\mathsf t_j\sup(\text{density})/4\) is at most 0.014 for 200 random \(l\), and at most 0.061 in the two-site example, also where \(S^{\mathsf T}l=0\) or \(Bl=0\). The claim needs at most 1. (A first Monte Carlo run gave larger ratios, up to 2.5. They were noise from windows with 2–4 samples and disappeared with a resolved density.)

## 7. Limits of this audit

* (H), the definitions of Section 1, and the well-posedness statement were taken as given. (H) for \(d=1\) is the subject of `AUDIT-FIXED-HOPPING-A.md`.
* I compared the later uses of Lemmas 7–10 (Sections 7, 8, 9, 10) with their statements, and they match. I did not audit those sections.
* The quotations of [A] Lemmas 1, 2 and [D] Theorem 3 are not used in Sections 4–6. I read them but did not audit them.

The programs are in `checks/fixed-hopping-audit-b`: `exact_algebra.py`, `test_R2.py`, `nls_freq.c`, `test_freq.py`, `test_xiprime.py`, `test_lemma9.py`, `test_lemma10.py`, `test_lemma10_small.py`, `test_two_sites.py`.
