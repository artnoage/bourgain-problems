*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the version before `NOTE-TWO-FURTHER-THEOREMS.md`; the findings are carried out there. The programs are in `checks/further-theorems-audit`. sha256 of the original report: 1dad6f2e8f07c90f0c48afd7b9bc2c7e41d15ad054975a22f99d09ebb5c9ff46.*

# Audit of "P133, Appendices A and B (final text)"

Referee report, 30 December 2026.

Object: `APPENDICES.md`, 616 lines, sha256 `d4d87e41f7e169c138a19576fe7da99edba9f711bcfc3cf9ce26b557a3a5ba0a` (checked). "l. 341" means line 341 of this file. The notation is that of the file.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Theorem 9 (two angular momenta, \(d\ge4\)) | **VALID** |
| Corollary 10 (density modulo \(q\), \(d\ge4\)) | **VALID** |
| Theorem 11 (residual for every bound state, \(d=2\)) | **VALID** |
| The file as a whole | **VALID WITH MINOR FIXES** |

I derived every lemma, proposition, corollary and theorem and every displayed formula again, in two separate passes, and then read the whole text twice more against my notes. I found no gap, no circular argument, and no constant that depends on something it must not depend on. The two fixes concern text outside the proofs:

* **F1.** One sentence of Remark A.9 is wrong as it stands. The remark is not used anywhere.
* **F2.** The credits in Section 5 are incomplete, above all for Theorem 11 (Merle 1990; Côte and Le Coz 2011).

## 2. Findings

### F1. Remark A.9 (l. 341): the error term when \(m_1/m_2\) is not bounded. Minor, no effect on the proofs.

*Text.* "In the same way \(a_1,a_2\) enter the proof only through \(\varepsilon_i\le\varepsilon\); so the statement should hold for all integers \(m_1,m_2\ge m_0(d)\), with \(o(1)\to0\) as \(\min(m_1,m_2)\to\infty\)."

*What is wrong.* The existence part is a fair expectation: \(a_1,a_2\) do enter only through \(\varepsilon_i\le\varepsilon\), with \(\varepsilon=1/\min(m_1,m_2)\). The error term is wrong. The proof gives \(E_m(R)=b+(\varepsilon_1^2+\varepsilon_2^2)\hat\Sigma+o(\varepsilon^2)\), and (A.4) multiplies this by \(8\pi^2m_1m_2\). Since \(m_1m_2\varepsilon^2=\max(m_1,m_2)/\min(m_1,m_2)\), the additive error is \(o(\max/\min)\), not \(o(1)\).

A better proof would not help. If the sentence were true, one could fix a large \(m_1\), divide (A.1) by \(m_2\) and let \(m_2\to\infty\). This would give \(\lim M(W_{m_1,m_2})/m_2=c\,m_1+c'/m_1\) exactly, for every large \(m_1\). So the energy of the limit problem \(\varepsilon_2=0\) would have no term after \(\varepsilon_1^2\). Numerically (\(d=4\)) there is such a term: the additive error is about \(62.7\,m_2/m_1^3\) for \(m_2\gg m_1\) (Section 6).

*Corrected text.* "In the same way \(a_1,a_2\) enter the proof only through \(\varepsilon_i\le\varepsilon\). So for all integers \(m_1,m_2\ge m_0(d)\) one expects \(M(W_{m_1,m_2})=c\,m_1m_2+(c'+o(1))\big(\frac{m_1}{m_2}+\frac{m_2}{m_1}\big)\) as \(\min(m_1,m_2)\to\infty\); the additive error is \(o(1)\) if \(m_1/m_2\) stays in a compact subset of \((0,\infty)\). This is not used either."

*Status of the repair:* complete. Theorem 9 itself fixes the quotient and is not touched.

### F2. Credits (Section 5.1, l. 581–586, and the list of references). Minor, no effect on the proofs.

The file is meant to be read without RESULT.md, but several references that RESULT.md (version 2) has are missing here, and one paper is in neither of them.

**(a) Merle 1990.** F. Merle, *Construction of solutions with exactly k blow-up points for the Schrödinger equation with critical nonlinearity*, Comm. Math. Phys. 129 (1990), 223–240. The file names it only inside a quotation (l. 581), and it is not in the list of references. Its Theorem (p. 225) says: for given points \(x_1,\dots,x_k\) and radially symmetric solutions \(Q_1,\dots,Q_k\) of (BS) there is a solution which blows up exactly at these points, with mass \(\|Q_i\|^2\) at \(x_i\) and no mass elsewhere. Remark 2 (p. 225): "We only need that the functions \(Q_i\) are solutions of Eq. (5) and decrease exponentially at infinity." So conformal blow-up around *arbitrary* bound states, also at several points, but without residual, has been known since 1990. This is the closest predecessor of Theorem 11. RESULT.md credits it correctly.

**(b) Côte and Le Coz.** R. Côte, S. Le Coz, *High-speed excited multi-solitons in nonlinear Schrödinger equations*, J. Math. Pures Appl. 96 (2011), 135–166; arXiv:1007.3034v2 (24 February 2011), Theorem 1. They construct multi-solitons in \(H^1\) on arbitrary bound states, with large relative speeds, for all \(H^1\)-subcritical powers and without any spectral assumption. For \(p=1+\frac4d\) this is the pseudo-conformal counterpart of Merle's theorem (compare his Corollary 2, p. 226). They credit Merle in the same way (p. 2): "The first existence result of multi-solitons in a non-integrable setting was obtained by Merle [32] for multi-solitons composed of ground states or excited states for the \(L^2\)-critical nonlinear Schrödinger equation." Not cited in RESULT.md either.

**(c) One angular momentum.** For the states of Theorem 9 the file cites only P.-L. Lions. For one momentum the concentration on a circle, and with it the leading term of the mass, is known:

* \(d=2\), equation (BS): R. L. Pego, H. A. Warchall, arXiv:nlin/0108009v2, Appendix A.1 (formal); T. Mizumachi, arXiv:math/0605032v1, Theorem 1 (proof; circle \(r=\sqrt2\,m\) for \(p=3\)); G. Fibich, N. Gavish, *Critical power of collapsing vortices*, arXiv:0803.2933v1, p. 2 (formal; \(M_m\approx8\sqrt3\,\pi m\)). All three are cited in RESULT.md.
* Semiclassical equations with a potential: V. Benci, T. D'Aprile, *The semiclassical limit of the nonlinear Schrödinger equation in a radial potential*, J. Differential Equations 184 (2002), 109–138 (\(\mathbb R^2\); I have read only the review MR1929149); T. D'Aprile, *On a class of solutions with non-vanishing angular momentum for nonlinear Schrödinger equations*, Differential Integral Equations 16 (2003), 349–384 (\(\mathbb R^3\); introduction read).

I found no such result for two momenta, and none with a second term as in (A.1).

**(d) Krieger and Schlag.** *Non-generic blow-up solutions for the critical focusing NLS in 1-D*, J. Eur. Math. Soc. 11 (2009), 1–125; arXiv:math/0508576v1, Theorem 1.3. It is cited in RESULT.md, but not in this file. It concerns \(d=1\) and the ground state, so nothing in the file depends on it, but it belongs next to [BW].

**(e) Optional.** For "well known" in Section 1.2 the best reference is [Caz], Remark 6.7.3: for *every* non-trivial solution \(\psi\) of (BS) it states \(|v(t)|^2\to\|\psi\|^2\delta\), and it says that the loss of \(L^2\) norm is larger if \(\psi\) is an excited state. For concentration on a two-dimensional torus by a Lyapunov reduction see also B. B. Manna, B. Ruf, A. K. Sahoo, P. N. Srikanth, J. Funct. Anal. 282 (2022), 109459 (another equation, in \(\mathbb R^4\); I have read only a review). The sentence "The method … is standard" (l. 582) has no reference; RESULT.md gives three for it ([AMN], [BCN], [BDV]).

*Proposed text for 5.1.*

> * Blow-up at several given points around arbitrary bound states, *without* residual, is due to Merle ([Mer], Theorem and Remark 2, p. 225): for given points \(x_1,\dots,x_k\) and given solutions \(Q_1,\dots,Q_k\) of (BS) (radially symmetric; by Remark 2 only their exponential decay is used) there is a solution which blows up exactly at these points, with mass \(\|Q_i\|^2\) at \(x_i\) and no mass elsewhere. Côte and Le Coz ([CLC], Theorem 1) construct multi-solitons on arbitrary bound states with large relative speeds for all \(H^1\)-subcritical powers. In both papers the interaction decays exponentially (in \(1/|t|\) in [Mer], in \(t\) in [CLC]), at a rate which is made larger than the growth rate of the linearised flow by the choice of the parameters, so no spectral information is needed. New in Theorem 11 is the residual \(z^*\); its interaction with \(u_W\) decays only like \(\exp(-c|t|^{-\gamma})\) with \(\gamma<1\).
> * For one angular momentum the concentration on a circle is known: for (BS) with \(d=2\) see [PW], Appendix A.1, [Miz], Theorem 1, and [FG]; for semiclassical equations with a potential see [BD] and [D].
> * For \(d=1\) and \(W=Q\) see also Krieger and Schlag ([KS], Theorem 1.3).

*Status of the repair:* complete, if the entries [Mer], [CLC], [PW], [Miz], [FG], [BD], [D], [KS] are added to the list of references, with the data given in (a)–(d).

### F3. Remarks which need no change

* "If \(2m_1/d\) and \(2m_2/d\) are integers" (l. 71) could be "if and only if"; see 3.1.
* \(z^*=0\) belongs to \(\mathcal G_s\); for it Theorem 11 is trivial. This does no harm.
* Some letters have two meanings (\(\kappa\), \(\sigma\), \(P\), \(\mathcal F\)). I found no place where this leads to an error.

## 3. Answers to the special questions

### 3.1 Theorem 9

**Reduced problem (Lemma A.1).** Correct. \(\|W\|_{H^1}^2=4\pi^2m_1m_2\|f\|_m^2\), and the set \(\{\rho_1\rho_2=0\}\) is removable because \(W/\rho_i\in L^2\). The group is compact, \((\mathbb T^2\rtimes\mathbb Z_2)\times O(d-4)\), acts by real-linear isometries, and its fixed space is \(e^{i(m_1\theta_1+m_2\theta_2)}H_m\). So a critical point of \(E_m\) solves the complex equation (BS), and (A.4) follows from Pohozaev's identity.

**Uniform Sobolev inequality (Lemma A.2).** The exponents \(\frac Dd\) and \(\frac{d+2-D}d\) are right for \(D=d-2,d-1,d\). The remaining factors \((X_1X_2w^2)^{-2/d}\), \((X_2^2w^3/m_1^2)^{-1/d}\) and \((m_1m_2/(m_1^2+m_2^2))^{2/d}\) are \(\le1\). So \(C_0\) depends only on \(d\). A second proof is in 5.3.

**Invertibility (Lemma A.4).** Only two facts are used.

1. (K3): the kernel of \(L_\omega\) on \(\mathbb R^{d-2}\) is spanned by the first derivatives of \(U_\omega\). This is [CGNT], Lemma 2.1, stated and proved for all \(n\ge1\) and all \(1<p<p_{\max}\). I read the proof (arXiv v1, pp. 11–12): spherical harmonics, Sturm–Liouville theory, and \(L_+\ge0\) on \(\{Q^p\}^\perp\). It does not use \(p\ge2\). In Theorem 9, \(1<p\le2\) and \(p<1+\frac4{n-2}\), so (K3) is a theorem for all powers that occur.
2. The symmetry in \(z\), which removes \(\partial_{z_l}U_\omega\).

The compactness argument is complete. The sign and the Morse index of \(L_\omega\) are not needed, because \(\mathcal A_\tau\) is self-adjoint and only a lower bound for \(\|\mathcal A_\tau f\|_m\) is claimed.

**The case \(p<2\) (\(d\ge5\)).** \(D^2E_m\) is only Hölder continuous of order \(\sigma=\frac4d\), see (A.7). This is enough: the errors are \(O(\varepsilon^{1+\sigma})\) in the equation and \(O(\varepsilon^{2+\sigma})\) in the energy. No third derivative of \(E_m\) and no derivative of \(U^{p-1}\) is used.

**Reduction to \(\tau\) (Lemmas A.5, A.6).** Correct. Uniqueness in the ball and the implicit function theorem give a \(C^1\) family. The formula \(\partial_{\tau_l}s=-m_l\sum_i\lambda_i(\langle\zeta_i,\zeta_l\rangle_m+O(\varepsilon))\) is right, since the bounded terms are \(m_lO(\varepsilon)\). \(s_0\) has the unique minimum point \((\sqrt2,\sqrt2)\), by the inequality of the means.

**Second order and the sign of \(c'\) (Lemmas A.7, A.8, (A.18)).** Correct. \(L\Psi_i=h_i\) uses \(d+2-n=4\) and \(d(p-1)=4\). Only \(\tau_m\to\tau_*\) is needed, without a rate: the value follows from \(s(\tau_m)\le s(\tau_*)\) and \(s_0\ge b\). The four integrals and \(a\ge\frac b2\), \(e\ge\frac n4b\) are right, so \(c'\ge\frac3{32}c\). A second computation of the coefficient is in 5.1.

**Small reduced dimension.** For \(d=4\), \(n=2\): all exponents in (A.6) are allowed (\(D=2\), \(p+1=3\)), "symmetric" means "real", and the kernel consists of the two translations which are parameters. For \(d=5\), \(n=3\): \(O(1)=\{\pm1\}\), so symmetric functions are even in \(z\), which removes \(\partial_zU\).

**Positivity (A.8).** Correct; it uses the uniform constant \(C_0\) and \(\|\varphi_{\tau_m}\|_m\to0\).

**Regularity (A.9): which divisibility is needed?** \(2m_i/d\in\mathbb N\) is sufficient. The lift to \(\mathbb R^{2m_1+2}\times\mathbb R^{2m_2+2}\times\mathbb R^{d-4}\), the removal of sets of codimension \(\ge4\), the induction for \(C^\infty\) and the decay of all derivatives are correct. The condition is also necessary. If \(W\in C^\infty\), then \(|W|^{p+1}=\overline W(-\Delta W+W)\in C^\infty\). Near a point with \(\rho_1=0<\rho_2\) this function is \(\rho_1^{m_1(p+1)}g\) with \(g>0\) continuous (Harnack's inequality for \(\rho_1^{-m_1}R\), which is available for every \(m_1\)). On a line through the point a smooth function can be comparable to \(|r|^\nu\) only if \(\nu\) is an even integer, and \(m_1(p+1)=2m_1+\frac{4m_1}d\).

### 3.2 Corollary 10

* \(2m/d\in\mathbb N\) if and only if \(N\mid m\), \(N=d/\gcd(d,2)\). So \(m_i\in N\mathbb N\) is the right choice.
* *\(c/q\) irrational.* \(M=cN^2j^2+2c'+o(1)\), and \(\alpha=cN^2/q\) is irrational. Weyl's theorem gives infinitely many \(j\) with distance \(<\frac\eta2\), so the \(o(1)\) does not matter.
* *\(c/q=r/s\).* For \(j\in s\mathbb N\), \(cm_1m_2=q\,r\,a_1a_2\,j^2/s\in q\mathbb Z\). The limit modulo \(q\) is \(c'(t+\frac1t)\), and \(t=a_1/a_2\) takes every positive rational value also with \(a_i\in N\mathbb N\). These numbers are dense in \([2c',\infty)\), and this half-line meets every class modulo \(q\).
* The order of the choices is right: \(l_0\), then \(t\), then \(j\). So it does no harm that "\(j\) large" depends on \(a_1,a_2\).
* Nothing about the arithmetic of \(c/q\) is assumed.

### 3.3 Theorem 11

**Lin–Zeng.** [LZ], Theorem 2.2, is quoted correctly (arXiv v4), and its hypotheses hold for every complex-valued \(W\) without symmetry:

* (H1): \(J=-i\) from \(D(J)=H^1\subset H^{-1}\) to \(H^1\) satisfies \(J^*=-J\).
* (H2): \(\mathcal L:H^1\to H^{-1}\) is a symmetric compact perturbation of \(1-\Delta\).
* (H3): automatic, because \(\dim\ker\mathcal L<\infty\) (Remark 2.3 there).

\(W\) enters only through the bounded decaying coefficients \(|W|^2\) and \(W^2\). The theorem is no longer needed, because Proposition B.2 is proved directly. The bound \(k_0\le2\mathsf n_c+1\) that the direct proof gives equals the bound in [LZ].

**Direct proof of Proposition B.2.** Complete. The points at which such proofs usually fail are all right:

* the contour which is symmetric under \(\mu\mapsto-\bar\mu\) (the reflection reverses the orientation, and this cancels the sign of the resolvent);
* the weak continuity of \(\Phi_\sigma\) (it needs \(\dim Y_-<\infty\));
* the invariant flag \(\hat W_0\subset\hat W_0^\perp\subset Y_c\);
* the eigenvalues of \(\mathsf a'\) lie in \(i\mathbb R\) although the kernel \(N\) was divided out;
* the exponents \(\mathsf m-1\), \(\mathsf m\), \(2\mathsf m\) and \(2\mathsf m+1\).

A different proof of steps (4) and (5) is in 5.2.

**Regular part (B.1).** The induction for (B.3) works with \(\Lambda=4(2s)^{2s}+4C_3K^2\rho^{2s}\), and \(\gamma=\frac1{2s-1}\) is what it gives. As a check: for the free flow, non-stationary phase gives at \(x=0\) the better exponent \(\frac1s>\frac1{2s-1}\), so (B.2) is plausible. The derivatives \(\partial_t^jz(0,\cdot)\) vanish near \(0\) because the nonlinearity is a polynomial in \(u,\bar u\). This is the place where \(d=2\) is essential (\(d=1\) would also do); the file says so.

**Spaces, loss of regularity or decay.** \(Y=H^3\cap\{|y|f\in L^2\}\) is an algebra, \(F\) contains no derivatives, and \(e^{\sigma\mathsf A}\) acts on \(Y\). So no derivative is lost. The weight costs one power of \(1+|\sigma|\), which is the \(+1\) in \(k_0+1\) in (B.11). Every term of \(F(\tau,0)\) contains a factor \(W\). The only coefficients of \(w,\bar w\) which are not exponentially small are \(2|\tilde\zeta|^2\) and \(\tilde\zeta^2\). They are \(O(\tau^{-2})\), and Lemma B.4 covers this.

**Fixed point and construction backwards.** The stable part is integrated from \(\tau_0\), the rest from \(\infty\). The second estimate (B.11) is used only for \(\sigma\le0\), where it holds. \((1-\gamma)(k_0+2)<1\) for \(s<s_W\) is right. The contraction constant is \(C/\tau_0\) with \(C\) independent of \(\tau_0\). The mild solution is a classical one. The number \(s_W\ge1+\frac1{4\mathsf n+6}\) in 5.3 is right.

**Conditions on \(z^*\).** \(\mathcal G_s\) is a vector space of infinite dimension and contains non-zero functions supported in any given ball whose closure does not contain \(0\). \(s_W\) depends only on \(W\). No smallness of \(z^*\) is assumed or needed; \(\delta\) depends on \(z^*\).

**Sense of convergence.** \(u-u_W\to z^*\) in \(H^1\), and \(|u(t)|^2dx\) converges against every bounded continuous \(\varphi\). The mixed term and the terms with \(r\) are treated correctly.

### 3.4 Hidden assumptions, circular arguments, constants, special dimensions

* *Circularity:* none. Theorem 9 uses (K1)–(K3); Corollary 10 uses Theorem 9, Lemma 1.1 and (K4); Theorem 11 uses Lemma 1.1 and (K1). RESULT.md is not used in any proof (only in Remark B.5(ii)).
* *Constants:* in Section 2 they may depend on \(a_1,a_2\), as stated; \(c,c',C_0\) depend only on \(d\). In Section 3, \(c_3\) is fixed before \(\tau_0\), and \(s_W\) is fixed before \(s\) and \(z^*\).
* *Dimension:* Section 2 uses \(n=d-2\ge2\) and \(p\le2\), true for \(d\ge4\). Section 3 uses that \(H^3(\mathbb R^2)\) is an algebra, that the nonlinearity is a polynomial, and that \(W\in C^\infty\), all true for \(d=2\).

## 4. Literature

**Is one of the three theorems known?** In about a dozen searches (web, arXiv, Project Euclid, and the papers below) I found none of them. The sentence "we did not find" in 5.2 is fair. The nearest results are Merle 1990 and Côte–Le Coz (F2) for Theorem 11, and the one-momentum results (F2) for Theorem 9. I found nothing close to Corollary 10.

**Are the citations correct?**

| Reference | What I read | Result |
|---|---|---|
| [BW] | pp. 197–202 | Theorems 1 and 1' quoted correctly; only the ground state is treated |
| [Caz] | Theorems 8.1.1, 8.1.6, Remarks 6.7.3, 6.7.5 | correct |
| [CGNT] | Section 1, Lemma 2.1 with proof, p. 31 | correct |
| [LZ] | (H1)–(H3), Remark 2.3, Theorem 2.2 | correct |
| [SZ], [RSZ1], [TY], [KK1] | the quoted theorems | correct |
| [HZ] | Lemma 10.9 | correct |
| [MR] | – | preprint not found by me; the quoted sentence is, almost word for word, in Raphaël's lecture notes ([coursjapon.pdf](https://www.math.utoronto.ca/colliand/NLSCourse/coursjapon.pdf)) |

**Is a sentence of the introduction stronger than what is proved?** No (l. 7–11). Section 5.3 states the limits of the results correctly. The credit for Bourgain–Wang and for Lin–Zeng is fair. For Merle 1990, Côte–Le Coz, Krieger–Schlag, Benci–D'Aprile and the other papers on one angular momentum see F2.

## 5. Second derivations

I consider two steps the most critical ones: the coefficient \(\hat\Sigma\), because Corollary 10 with rational \(c/q\) needs \(c'\ne0\), and the growth on \(E^c\), because Theorem 11 rests on it.

### 5.1 The coefficient \(\hat\Sigma\) by conjugation

Put \(R=(t_1t_2)^{-1/2}g\) and \(q=\frac2d=\frac{p-1}2\). An integration by parts removes the weight and all terms of first order:

\[ E_m=\tfrac12\int\big(|\nabla g|^2+Vg^2\big)dx-\tfrac1{p+1}\int(t_1t_2)^{-q}|g|^{p+1}dx,\qquad V=1+\sum_i\frac{1-\varepsilon_i^2/4}{t_i^2}. \]

At \(\tau=(\sqrt2,\sqrt2)\) let \(g=\sqrt2\,G\) and \(\eta_i=\varepsilon_ix_i/\sqrt2\). Then

\[ V=2+\sum_i\Big(-\eta_i+\tfrac32\eta_i^2-\tfrac{\varepsilon_i^2}8\Big)+\dots,\qquad\Big(\frac{t_1t_2}2\Big)^{-q}=1-q\sum_i\eta_i+\tfrac{q(q+1)}2\sum_i\eta_i^2+q^2\eta_1\eta_2+\dots \]

The terms of first order are odd. The corrector is \(\sum_i\frac{\varepsilon_i}{\sqrt2}\Phi_i\) with \(L\Phi_i=x_i(U-qU^p)\). From \(L(x_iU)=-(p-1)x_iU^p-2\partial_iU\) and \(L(x_iV_0)=-\partial_iU-x_iU\), \(V_0=\frac18(dU+x\cdot\nabla U)\), one gets \(\Phi_i=x_i(\frac12U-V_0)\). The right-hand side is orthogonal to \(\partial_iU\), so terms in the kernel do not matter. With \(a_P=\int x_1^2U^{p+1}\) second-order perturbation theory gives

\[ \hat\Sigma=\tfrac34a-\tfrac b8-\tfrac{a_P}{2d}-\tfrac12\int x_1(U-qU^p)\Phi_1=\frac{(d+16)a-4b}{32}-\frac{(d+4)\,a_P}{16(d+2)}. \]

Two identities follow by testing \(-\Delta U+2U=U^p\) with \(x_1^2U\) and with \(|x|^2x\cdot\nabla U\):

\[ a_P=e-b+2a,\qquad\frac{6-d}2\,e=d\,a-\frac{d^2a_P}{2(d+2)}. \]

They turn the formula into \(\hat\Sigma=\frac{(d+8)a-db+2e}{32}\), which is (A.18). I checked the algebra also with a computer algebra system. (This is a check of the coefficient. The error terms are those of Lemma A.8.)

### 5.2 Growth on the centre space (steps (4) and (5) of Proposition B.2)

The text uses the fixed point theorem of Schauder and Tychonoff and the flag of \(\hat W_0\). Here is a proof which uses neither: an invariant subspace by damping, then induction on the index.

**(i) The invariant subspace.** For \(\epsilon>0\) let \(\mathsf A_\epsilon=-(i+\epsilon)\mathcal L\). It generates an analytic semigroup \(T_\epsilon(\sigma)\), \(\sigma\ge0\), on \(X\). Its essential spectrum lies in \(\{\operatorname{Re}\mu\le-\epsilon\}\), and it has only finitely many eigenvalues with \(\operatorname{Re}\mu\ge-\frac\epsilon2\), all of finite multiplicity. For \(w(\sigma)=T_\epsilon(\sigma)w_0\)

\[ \frac d{d\sigma}B(w,w)=2B(-i\mathcal Lw,w)-2\epsilon B(\mathcal Lw,w)=-2\epsilon\|\mathcal Lw\|^2. \]

For an eigenvector this reads \(\operatorname{Re}\mu\,B(f,f)=-\epsilon\|\mathcal Lf\|^2\). So the only eigenvalue on \(i\mathbb R\) is \(0\), with eigenspace \(N\), and it is semisimple. Let \(X=E^u_\epsilon\oplus N\oplus E^s_\epsilon\) be the spectral decomposition. Integration of the identity up to \(\sigma=\mp\infty\) gives \(B<0\) on \(E^u_\epsilon\setminus\{0\}\) and \(B\ge0\) on \(N\oplus E^s_\epsilon\). Hence \(\dim E^u_\epsilon=\mathsf n\) for every \(\epsilon>0\).

In \(X/N\cong X_-\oplus X_+\) the image of \(E^u_\epsilon\) is the graph of a contraction \(\mathsf k_\epsilon:X_-\to X_+\). Take a sequence \(\epsilon\to0\) for which \(\mathsf k_\epsilon\to\mathsf k\) weakly. By Trotter–Kato \(T_\epsilon(\sigma)\to e^{\sigma\mathsf A}\) and \(T_\epsilon(\sigma)^*\to(e^{\sigma\mathsf A})^*\) strongly. So the graph of \(\mathsf k\) is a non-positive subspace of dimension \(\mathsf n\) in \(X/N\), and it is invariant under the group induced by \(e^{\sigma\mathsf A}\). Its part with \(\operatorname{Re}\mu\ne0\) lies in \(E^s\oplus E^u\) (for \(\mu\ne0\) an eigenvector modulo \(N\) lifts to an eigenvector, as in the text), and there \(B\) has index \(\dim E^u\). So its part with \(\operatorname{Re}\mu=0\) is an invariant non-positive subspace of \(E^c/N\) of dimension at least \(\mathsf n-\dim E^u=\mathsf n_c\), and this is the maximal dimension. So it is a space \(\hat W\) as in step (4) of the text.

**(ii) The growth.** *Claim.* Let \(\hat U\) be a \(C^0\) group on a complex Hilbert space \(\mathcal H\) which preserves a non-degenerate hermitian form \(B\) (identity minus compact) of index \(\kappa\). Let \(\mathcal W\) be an invariant non-positive subspace of dimension \(\kappa\) on which all eigenvalues of the generator are in \(i\mathbb R\). Then \(\|\hat U(\sigma)\|\le C(1+|\sigma|)^{2\kappa}\).

For \(\kappa=0\), \(B\) is an equivalent scalar product. For \(\kappa\ge1\) take a common eigenvector \(f\in\mathcal W\).

* If \(B(f,f)<0\), then \(\mathcal H=\mathbb Cf\oplus f^\perp\), and the claim for \(f^\perp\) and \(\mathcal W\cap f^\perp\) (index \(\kappa-1\)) gives the claim for \(\mathcal H\).
* If \(B(f,f)=0\), then \(\mathcal W\subset f^\perp\) by the Cauchy–Schwarz inequality, and \(\mathbb Cf\subset f^\perp\subset\mathcal H\) is an invariant flag. On \(\mathbb Cf\) and on \(\mathcal H/f^\perp\), which is dual to \(\mathbb Cf\), the group acts by numbers of modulus 1. On \(f^\perp/\mathbb Cf\) the index is \(\kappa-1\), \(\mathcal W/\mathbb Cf\) is invariant, and the growth is at most \((1+|\sigma|)^{2\kappa-2}\) by induction. The sums for the off-diagonal entries add at most two powers.

Going back from \(E^c/N\) to \(E^c\) adds one power. So \(k_0\le2\mathsf n_c+1\), as in the text and in [LZ]. For \(W=Q\), \(\mathsf n=\mathsf n_c=1\), and the generalised kernel gives exactly \(|\sigma|^3\) ([BW], (2.7)); so the exponent is attained.

### 5.3 The uniform Sobolev inequality with dyadic cells (additional)

This is a second proof of Lemma A.2, for any number \(k\le\frac d2\) of momenta. Let \(r_i\in2^{\mathbb Z}\), \(S=\{r_i<\rho_i<2r_i,\ i\le k\}\times\mathbb R^{d-2k}\), \(D=d-k\), \(X_i=r_i/m_i\), \(\delta=\prod_iX_i\), \(w=1+\sum_iX_i^{-2}\), and let \(A_S\) be the part of \(\|f\|_m^2\) which comes from \(S\). Extend \(f|_S\) to \(\mathbb R^D\) by reflection and cut-off. The cut-off costs only \(r_i^{-2}f^2\le4m_i^2\rho_i^{-2}f^2\). So the Gagliardo–Nirenberg inequality on \(\mathbb R^D\) gives

\[ \int_S|f|^{p+1}d\mu\le C\delta\Big(\frac{A_S}\delta\Big)^{\frac Dd}\Big(\frac{A_S}{\delta w}\Big)^{\frac{d+2-D}d}=C\big(\delta^2w^{k+2}\big)^{-\frac1d}A_S^{\frac{p+1}2},\qquad\delta^2w^{k+2}\ge\prod_iX_i^2\Big(\sum_iX_i^{-2}\Big)^k\ge k^k. \]

Sum over the cells. This also confirms the sentence on dyadic cells in Remark A.9.

## 6. Numerical tests (evidence, not proof)

**(A.1) and \(c'\).** I solved the reduced problem with full accuracy in space (spectral discretisation, Newton's method; Pohozaev's identity holds to about \(10^{-11}\)). \(d=4\): \(c=4895.8248\), \(c'=620.2184\). \(d=5\) (so \(p=1.8<2\)): \(c=34321.2044\), \(c'=4341.6572\). The table shows \(\Delta=M-c\,m_1m_2-c'\big(\frac{m_1}{m_2}+\frac{m_2}{m_1}\big)\).

| \((m_1,m_2)\) | \(\Delta\), \(d=4\) | \(\Delta\,m_1m_2\) | \(\Delta\), \(d=5\) | \(\Delta\,m_1m_2\) |
|---|---|---|---|---|
| (12,12) | 1.3410 | 193.1 | 9.9543 | 1433.4 |
| (24,24) | 0.34014 | 195.9 | 2.5179 | 1450.3 |
| (48,48) | 0.08533 | 196.6 | 0.6298 | 1451.1 |
| (12,24) | 1.1466 | 330.2 | 8.6013 | 2477.2 |
| (24,48) | 0.2916 | 336.0 | 2.1801 | 2511.5 |
| (12,36) | 1.448 | 625.5 | 10.9417 | 4726.8 |
| (24,72) | 0.3694 | 638.3 | 2.7796 | 4803.2 |

So \(\Delta\to0\) like \(1/(m_1m_2)\) for a fixed quotient, which confirms \(c\), \(c'\) and (A.18), also for \(p<2\). For \(d=4,\dots,12\), \(c'/c\) decreases from \(0.1267\) to \(0.1257\); the proved bound is \(\frac3{32}=0.09375\).

**Remark A.9 (F1), \(d=4\).** For the problem with \(\varepsilon_2=0\), \(8\pi^2(E-b-\varepsilon_1^2\hat\Sigma)/\varepsilon_1^4=60.78,\ 61.62,\ 62.00,\ 62.21,\ 62.41\) for \(m_1=12,16,20,24,32\). A direct computation for \((12,100)\) gives \(\Delta=3.578\).

**Linearised flow, \(d=2\), \(W=e^{im\theta}R_m\).** For \(m=1\): \(\mathsf n=9\), \(\dim E^u=6\). For \(m=2\): \(\mathsf n=15\), \(\dim E^u=12\). In both cases there is also an eigenvalue on \(i\mathbb R\) with an eigenvector of negative energy (\(m=1\), sector \(l=4\): \(\mu\approx-0.312i\); \(m=2\), sector \(l=7\): \(\mu\approx-0.820i\)). So exponential instability and an indefinite form on \(E^c\) really occur, and the generality of Proposition B.2 is needed. The operator \(-(i+\epsilon)\mathcal L\) of 5.2 has the predicted number of unstable eigenvalues in every sector, for \(\epsilon=0.3,\,0.1,\,0.03\).

The programs are in the folder `num/` next to this report.

## 7. What I did not check

* The proofs of the cited theorems, except [CGNT], Lemma 2.1.
* The page number of the quotation from [MR] (preprint not found), and P.-L. Lions 1986 (not accessible).
* Merle 1990 I read only as text which a search tool extracted from the Project Euclid PDF.
* The full texts of Benci–D'Aprile and of Manna–Ruf–Sahoo–Srikanth (only reviews read), and of D'Aprile 2003 (only the introduction read).
* RESULT.md itself. I looked only at its cross-references and its list of references.
* I did not read the authors' notes and the other audit in the project folder, so that this report is independent.
