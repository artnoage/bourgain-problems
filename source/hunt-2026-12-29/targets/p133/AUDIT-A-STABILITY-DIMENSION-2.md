*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object (`STABILITY-2D-v1.md`) is the version before `NOTE-STABILITY-DIMENSION-2.md`; the findings are carried out there. sha256 of the original report: 0052e49b1298239361e2b7fb3ed931ce9ad1b6c2b3124c13a174798059f6d8f6.*

# Audit A (Sections 0–4) of "Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data: the cubic NLS in the plane"

**Object.** `STABILITY-2D-v1.md`, version 1, 30 December 2026, 149141 bytes, sha256 `403d181a50a5e0fb7d93a7835838d4fa755863439e6260844bb1039f34bfd551` (checked before and after the audit).
**Scope.** Sections 0 to 4, the statements of Section 9 that they use, and the interface with Sections 5 to 8. I read the whole text.
**Auditor.** One AI agent working alone. No human has checked this report. I did not look for the reports of the author's readers. Numbers such as (2.13) or Step 4 are those of the text.

## 1. Result

**The part as a whole is VALID.** I derived every displayed formula and every proof in Sections 0 to 4 again, line by line, in several separate passes, the last one after the first draft of this report. I found no mathematical error, no missing hypothesis, no constant that is used before it is chosen, and no statement that is stronger than its proof. (Theorems A and B are judged here only as far as Sections 1 to 4 deliver them.) For the critical steps I give second derivations (Section 4 of this report). My own programs confirm the main formulas numerically; that is evidence, not proof.

The verdicts concern the mathematics. One sentence of credit in Section 8.2 should be added (Finding 1). Findings 2 and 3 are optional.

The result is conditional exactly as the note says. Lemma 1.3(c), Lemma 1.4 and everything built on them, so also Theorems A and B, depend on the quoted Theorem 1.1. Its published proof uses numerical computations without rigorous error bounds. I checked that the theorem is quoted exactly and used correctly. I did not examine its proof.

### Verdicts

| Item | Verdict | What decides |
|---|---|---|
| 0.1–0.2: (0.3)–(0.5), spaces, definitions | VALID | transformation recomputed; \(\mathcal P_N\) is the space of [BW, (1.19)] |
| Theorem A, as far as Sections 1–4 deliver it (\(Y_0\) closed, codimension exactly \(N(N-1)+8\), \(\Omega:Y_0\to\mathbb F_N\) an isomorphism) | VALID | Proposition 4.3; the nonlinear part belongs to audit B |
| Theorem B, same restriction (codimension, parametrisation by \(z^*\)) | VALID | Proposition 4.3 and (5.4), which I recomputed |
| 0.5, radial data, codimension \(N+4\) | VALID | 4 radial elements of \(N_0\), \(N/2\) complex conditions, averaging over \(O(2)\) |
| Theorem 1.1 (quoted) | VALID as a quotation | operators, constants, eight conditions, weight \(e^{-\lvert y\rvert}\) are those of [FMR, p. 3 and Theorem 2] |
| Corollary 1.2 | VALID | logarithmic cut-off, correction by \(C_c^\infty\) functions |
| Lemma 1.3 (a), (b), (c) | VALID | |
| Lemma 1.4 (i), (ii) | VALID | boundary terms for \(\nu=1\); all eight conditions; value of the form exactly 0 |
| Lemma 1.5 | VALID | Jordan chains of lengths 4, 2, 2 |
| Lemma 1.6 | VALID | |
| Lemma 2.1 | VALID | |
| Proposition 2.2 (a), (b), (c) | VALID | \(t_0\ne0\); no logarithmic loss |
| Lemma 2.3 | VALID | also with the weight \(\varrho_1=\langle y\rangle^N\varrho\) that is used later |
| Lemma 2.4 | VALID | only real-linear, and used only so |
| Lemma 2.5 | VALID | \(M_-\) in (2.13), (2.14); \(M_+\) in (2.15); all factors and conjugates |
| (3.1), (3.2), remark on multipliers | VALID | |
| Lemma 3.1 (a), (b) | VALID | parity of \(N-1\) and Wirtinger's inequality at the order \(N-1\) |
| Lemma 3.2 | VALID | end point \(M=\frac N2+m\) in (3.9) |
| Proposition 3.3, with (3.11), (3.14) | VALID | |
| Lemma 4.1 (a), (b) | VALID | |
| Lemma 4.2, structure formula (4.4) | VALID | |
| Proposition 4.3 | VALID | \(\hat g\in H^N\) across \(\xi=0\); independence of the \(8+N(N-1)\) functionals |
| Section 9, facts used in Sections 0–4 | VALID | true as stated |
| Interface with Sections 5–8 | VALID | table in Section 5 of this report |
| **Part as a whole** | **VALID** | |

## 2. Findings

### Finding 1. Credit to Z. Li (minor, should be added)

*Place.* The item on [Li] in Section 8.2; it concerns Steps 3 and 4 of the proof of Lemma 1.4.

*What is wrong.* Section 8.2 says only that Li's proof "uses the Spectral Property, too, together with what he calls a linear Liouville argument". In fact the two corrections of Step 4, \(\varepsilon_1=a-\frac{(a,Q_1)}{q_1}Q_1\) and \(\varepsilon_2=b+\frac{(b,Q_2)}{q_1}Q\), are the functions \(\tilde u,\tilde w\) of [Li, (3.7)] with the same coefficients. The eight conditions that they satisfy are [Li, (3.9)]. Li then applies a truncated virial identity with \(\Lambda_R\), [Li, (3.12)–(3.17)] (arXiv:2507.11259v1, pp. 11–12). So the core of Steps 3 and 4 is in his paper.

*What is new in the note.* The argument is stationary, without a time-dependent functional. It also covers solutions with a non-zero constant limit at infinity, which Proposition 2.2 needs. For \(d=2\) they are not covered by Li's Definition 3.1, as the note says, and also his bound for the truncation error, by the norm of \(|x|^{-1}\tilde u\) in \(L^2(R<|x|<2R)\), does not tend to 0 for them.

*Seriousness.* Credit only; no effect on the mathematics.

*Corrected text* (after "… a linear Liouville argument."): "The corrections by multiples of \(Q_1\) and \(Q\) in Step 4 of the proof of Lemma 1.4, the eight conditions that they produce, and the use of the virial identity for \(\Lambda\) are also in his proof ([Li, (3.7)–(3.9) and (3.12)–(3.17), pp. 11–12])."

### Finding 2. Further credit (optional)

*Place.* Section 8.2, "Spectral facts" and "Linear theory".

* Step 1 of Lemma 1.4 (reality of \(\nu\) from the two quadratic forms) is the argument of the Lemma in [CGNT, p. 13].
* Faster local decay when the threshold is regular is classical: M. Murata, J. Funct. Anal. 49 (1982), 10–56, Theorem 7.6, in weighted \(L^2\)-spaces, in the plane with the rate \(|t|^{-1}(\log|t|)^{-2}\). I know this from [EG, p. 2] and from the introduction of Erdoğan–Green, arXiv:1202.0050v1; I have not seen Murata's paper. For the matrix operators the same rate, with logarithmic weights, is [EG, (7)], the second half of the theorem that the note already cites. Lemma 3.2 rests on the same mechanism, for flat data.
* Wave operators between polynomially weighted \(L^2\)-spaces, for scalar two-body operators: A. Jensen, S. Nakamura, Lett. Math. Phys. 24 (1992), 295–305. I know only the review Zbl 0761.35074, which mentions neither the threshold nor flat data.

The sentence "We have not found the results of Sections 3 and 4 in the literature" can stay. In a short search of my own (arXiv, zbMATH Open, web) I found nothing that contradicts it.

### Finding 3. A shorter proof of Step 4 (i), (ii) of Proposition 4.3 (optional)

*Place.* Section 4.3, Step 4, and item 4 in Section 8.4, which says that Lemma 1.4(i) for \(\nu=1\) "is used once more". This use is correct, but not necessary. The argument in 4.2 below gives \(n_0=0\) and \(\Theta=0\) at once, without decay of \(\Theta\) and without Lemma 1.4. (Lemma 1.4(ii) remains necessary, for the existence of \(\tilde\Psi\).)

### Doubts that I checked and that are not findings

* *Section 0.3 calls \(\tilde h_\alpha(f)/\alpha!\) the Taylor coefficients of the function (4.2), although (4.2) contains \(\lambda_k\Gamma_2\).* This is correct, also in the classical sense. By (4.4) \(\|\partial_k^l\phi_2(k)\|_{\mathbb E'}=o(k^{N-1-l})\) for \(l\le N-1\). So the derivatives of order \(\le N-2\) of \(\lambda_k\Gamma_2\) tend to 0 at \(\vec k=0\), \(\tilde h_f\) is of class \(C^{N-2}\) near 0, and its Taylor polynomial of degree \(N-2\) is that of \(a_f\).
* *Is the parity of \(N-1\) really needed in Lemma 3.1(a)?* Yes. If \(N-1\) were even, \(G=|\xi|^{N-1}\chi\) would be a counterexample: it is radial, smooth and flat to the order \(N-2\), but \(|\xi|^{-1}\nabla^{N-1}\overline G\notin L^2\) near 0. For odd \(N-1\) this \(G\) is not in \(H^N\). For functions that are not averaged, the loss of one power in the first sum of the lemma is necessary (\(G=\xi_1^{N-1}\chi\)).
* *Order of the constants.* \(c_*\) is fixed after Proposition 2.2(b). Then \(k_0\), \(k_1\), \(k_2\), \(k_3<\frac12k_2\) are chosen one after the other. They depend on \(Q\), \(N\), \(c_*\) and the earlier ones, never on \(f\) or \(g\).
* *Real-linearity.* \(U\), \(P_c\), \(\mathcal W\), \(\Omega\) are only real-linear. Every formula is read for the pair \((f,\bar f)\), and interpolation in Lemma 1.6 is applied to the complex-linear and the antilinear part separately. I found no place where a factor \(i\) is taken out of one of these operators.
* *Genericity.* No genericity assumption is hidden. The exceptional value of \(c_*\) in Proposition 2.2(b) is avoided by a choice, not by an assumption.

## 3. What was re-derived

### (a) Section 1

* **Theorem 1.1.** Source read: journal version of [FMR] on an author's page, p. 3. There \(V_1=\frac2N(\frac4N+1)Q^{4/N-1}rQ'\), \(V_2=\frac2NQ^{4/N-1}rQ'\), \(Q_1=\frac N2Q+y\cdot\nabla Q\), \(Q_2=\frac N2Q_1+y\cdot\nabla Q_1\). For \(N=2\) this gives \(3QrQ'\), \(QrQ'\), \(\Lambda Q\), \(\Lambda^2Q\). The eight conditions and the right-hand side are identical.
* **Corollary 1.2.** \(\|\nabla\chi_R\|^2=2\pi/\log R\), and \(\varepsilon\) bounded gives \(\varepsilon\nabla\chi_R\to0\) in \(L^2\). Dual functions in \(C_c^\infty\) exist because the four functions in each group are linearly independent. Non-zero constants at infinity are allowed.
* **Lemma 1.3.** The coefficient of \(\epsilon^2\) in the Gagliardo–Nirenberg functional is \(\|Q\|^2(L_+f,f)\). In (c), \((\mathsf L_1a,Q_1)=\alpha\), \((\mathsf L_1Q_1,Q_1)=2q_1\), so \(H=-2\alpha^2/q_1+2\alpha^2/q_1=0\).
* **Lemma 1.4, Steps 1, 2.** \(\langle L_+a,a\rangle=\frac\nu{\bar\nu}\langle L_-b,b\rangle\) with \(\langle L_-b,b\rangle>0\) gives \(\nu\in\mathbb R\). For \(\nu>1\), \(\hat f_1=0\) on \(|\xi|=k\) removes the term \(|y|^{-1/2}\). For \(\nu=1\) in case (i), \(\hat p\in L^2\) forces \(\hat f_1(0)=0\) and \(\nabla\hat f_1(0)=0\), since \(|\xi|^{-1}\notin L^2\) near 0 in the plane.
* **Step 3.** Both identities on \(B_R\) and the divergence formula with \(2(1-\nu)p^2+2(1+\nu)q^2\) are right. For \(\nu\ne1\) all boundary terms are \(O(R^{-1})\). For \(\nu=1\) in case (ii) the term \(R\oint p^2\) has the coefficient \(1-\nu=0\), \(\oint|p||\nabla p|=O(R\cdot R^{-2})\), and \(R\oint|\nabla p|^2=O(R^{-2})\). So a non-zero constant limit of \(p\) does no harm.
* **Step 4.** Before the correction: \((a,Q)=(a,y_jQ)=(b,Q_1)=(b,\partial_jQ)=0\). After it: \((\varepsilon_1,Q)=(\varepsilon_1,Q_1)=(\varepsilon_1,y_jQ)=0\), \((\varepsilon_2,Q_1)=(\varepsilon_2,Q_2)=(\varepsilon_2,\partial_jQ)=0\). The form is \(-\frac{2\alpha^2}{q_1}-\frac{\nu\alpha\beta}{q_1}+\frac{2\alpha^2}{q_1}+\frac{\nu\alpha\beta}{q_1}=0\).
* **Lemma 1.5.** \(\rho\mapsto-i|y|^2Q\mapsto4Q_1\mapsto8iQ\mapsto0\) and \(iy_jQ\mapsto-2\partial_jQ\mapsto0\) under \(A\): dimension \(4+2+2=8\), \(A^4=0\). The chains cannot be continued because \((\rho,Q)\ne0\) and \((y_jQ,\partial_iQ)=-\frac12\delta_{ij}\|Q\|^2\). The pairings that make \(\omega\) non-degenerate are right.
* **Lemma 1.6.** Coercivity by compactness, conservation of \(\langle\mathfrak Lv,v\rangle\), powers of \(A\), duality with respect to \(\omega\), interpolation: all correct for \(\tau\in\mathbb R\).

### (b) Section 2

* **Lemma 2.1.** The constants \(\frac i4\), \(-\frac1{2\pi}\log k\), \(c'\), and \(R_0^-=R_0^+-\frac i2\mathcal J\) are right. The kernels grow at most like \(e^{r/16}\), which the weights absorb.
* **Proposition 2.2.** (a) The imaginary part is \(\pm\frac1{8\pi}\int_{S^1}|\hat f_1(k\omega)|^2d\omega\). (b) The claim is exactly Lemma 1.4(ii): \(\varphi(\Psi)=0\) removes the logarithm and leaves \(\psi_1=\beta+O(|x|^{-1})\). Two values of \(c_*\) cannot both be exceptional. (c) The factor \(\lambda_k\) occurs only in \(\frac{\lambda_k}{1+\lambda_kt_0}=\frac1{t_0}\big(1-\frac1{1+\lambda_kt_0}\big)\), which is bounded and has \(j\)-th derivatives \(O(k^{-j})\). The remainder \(\mathcal E_k\) has \(j\)-th derivatives \(O(k^{2-j}(1+|\log k|))\). So there is no logarithmic loss.
* **Lemma 2.3.** The cases \(|\nu|\le\frac34\), \(\nu\ge\frac34\) and \(\nu\le-\frac34\) cover the line. The symmetry \((\mathcal H-z)^{-1}\vec f=-\sigma_1\overline{(\mathcal H+\bar z)^{-1}\vec f}\) is right. The bound for \(M(z)\) is uniform near \(z=1\) also for complex \(k\) in the closed first quadrant. Later uses: \(\varrho\) with \(m=N\) even in (3.12) and (6.6); \(\varrho\) with \(m=0\) and the free group in Step 3 of Proposition 3.3; \(\varrho_1=\langle y\rangle^N\varrho\in L^2\cap L^\infty\) with \(m=0\) and the free group in Step 2 of the same proof. All are covered by the statement.
* **Lemma 2.4.** Existence of the limits by (2.7), (2.8), the identities (2.10), and the sign in Duhamel's formula are right.
* **Lemma 2.5.** \(\int_0^\infty e^{i\sigma(-\Delta-k^2+i\epsilon)}d\sigma=i(-\Delta-k^2+i\epsilon)^{-1}\to iR_0^-(k)\), so (2.13), (2.14) carry \(R_0^-\) and \(M_-\). Duality with respect to \(\omega\) and \(\overline{\Psi_-(y;\vec k)}=\Psi_+(y;-\vec k)\) give \(M_+\) in (2.15). The factors \((2\pi)^{-2}\) cancel as stated.

### (c) Section 3

* **Lemma 3.1.** \(|\nabla^bG|\le C|\xi|^{N-2-b+1/2}\) for \(b\le N-2\). For the circle mean, \(\partial^\alpha\overline G\) with \(|\alpha|=N-1\) is odd, so its circle means vanish and Wirtinger's inequality replaces the critical Hardy inequality. Below that order Hardy's inequality has \(s=N-b\ge2\). In (b) the exponential contributes either \(1\), which gives the circle mean, or a factor \(k|y|\), which gives the missing power.
* **Lemma 3.2.** \(k^{2p+l-2a}\le k^{l-N}+k^{N-l}\) holds for \(a-\frac N2\le p\le\frac N2\), \(l\le a\). The extension by zero has no contribution at \(\rho=0\), because \(\rho^{i-M}\partial_\rho^iu\in L^2(0,1)\) for \(i<M\), including \(M=\frac N2+m\). From \(s^{N/2}u\) and \(s^{N/2+1}\partial_su\) in \(L^2\) one gets \(\|u(s)\|\le Cs^{-(N+1)/2}\). Test of the end point: \(\hat g=k^{N-1}(\log\frac1k)^{-\sigma}\) near 0 is in \(H^N\), has \(k^{-N}\hat g\in L^2(k\,dk)\), and gives \(s^{N/2}h\in L^2\), each under the same condition \(\sigma>\frac12\).
* **Proposition 3.3.** \(|y|^2J[H]=J[4it\partial_t(tH)]\) is right, and \((t\partial_tt)^{N/2}H=\sum c_jt^{N/2+j}\partial_t^jH\). (3.14) loses nothing at infinity: for \(H\sim t^{-b}\), \(t\to\infty\), both sides are finite exactly for \(b>\frac{N+1}2\). In Step 2 at most \(t^N\) occurs, and it is balanced by \(\|s^N\partial_s^{N/2}G_2\|+\|\partial_s^{N/2}G_2\|\le C\). Step 3 gives \(\tau^{-N}\). The scaling in Step 4 is \(-\kappa+\frac{N-b}2-\frac b2+\frac12=-b\), which is (3.11).

### (d) Section 4

* **Lemma 4.1.** The moments of \(f\in\mathbb F_N\) remove all terms \(k^{2i}\log k\) with \(2i\le N-2\). For \(l=N\) the kernel \(K_N\) is an integrable function plus \(c\,e^{iz}z^{-1/2}\), which (F2) covers.
* **Lemma 4.2 and (4.4).** Recomputed; the signs of \(\phi_1,\phi_2\) are right.
* **Proposition 4.3, Steps 1–3.** \(\mathcal G\subset H^N\) across 0. The factor \(\lambda_k\) meets \(\overline{\Gamma_2}\) only in the combination \(\lambda_kc\), and it meets \(\Gamma_2-\overline{\Gamma_2}\) together with an additional factor \(|\xi|\). \(\mathcal S_k\) carries \(k^2\lambda_k\), more than the one power that is missing in (G3). So \(\hat g\in\mathsf A+\mathcal G\). The map onto the Taylor coefficients is well defined because \(\tilde h_f=a_f+o(k^{N-2})\).
* **Step 4.** (4.9), the symmetry with respect to \(\int F\cdot\sigma_3G\), and the identity \([\mathcal P(\partial)(|\vec k|^{2i}u)](0)=[(\Delta^i\mathcal P)(\partial)u](0)\) are right. The target has the real dimension \(8+2\cdot\frac{N(N-1)}2\).
* **Radial data.** \(4+2\cdot\frac N2=N+4\), and averaging over \(O(2)\) shows independence on radial functions.

## 4. Second derivations

### 4.1 Most critical step: \(\hat g\in H^N\) across \(\xi=0\) (Proposition 4.3, Step 2), with scalar multipliers only

Let \(f\in X_N\), \(\tilde h_\alpha(f)=0\) for \(|\alpha|\le N-2\), \(g=\Omega f\). Write \(F(k\omega)=\sum_mF_m(k)e^{im\theta}\). As \(Q\) is radial, \(t(k\omega,k\omega')=T(k,\theta-\theta')\). With \(t_m(k)=\frac1{2\pi}\int_0^{2\pi}T(k,\theta)e^{-im\theta}d\theta\), equation (4.3) becomes

\[ (1+\lambda_kt_m(k))\,\hat g_m(k)=\tilde h_m(k)\qquad(m\in\mathbb Z). \]

By (4.1) \(t_0(k)=t_0+O(k^2)\) and \(t_m(k)=k^2\tau_m(k)\) for \(m\ne0\), all smooth in \(k\), with \(|\partial_k^j\tau_m|\le C_{j,q}\langle m\rangle^{-q}\) for every \(q\). For \(k<k_3\), \(k_3\) small:

* \(\mu_0:=(1+\lambda_kt_0(k))^{-1}\) and \(\lambda_k\mu_0=t_0(k)^{-1}(1-\mu_0)\) have \(j\)-th derivatives \(O(k^{-j})\); here \(t_0\ne0\) is used;
* for \(m\ne0\), \(\mu_m:=(1+\lambda_kk^2\tau_m)^{-1}\) exists and \(|\partial_k^j(\mu_m-1)|\le C_{j,q}\,k^{2-j}(1+|\log k|)\langle m\rangle^{-q}\) for every \(q\).

Insert (4.4), \(\tilde h_f=\mathsf A+\Gamma_1+\lambda_k\Gamma_2\) with \(\mathsf A=a_f+\hat f_1\), and use (G1)–(G3).

1. *\(m=0\).* \(\hat g_0=\mu_0(\overline{\mathsf A}+\overline{\Gamma_1})+(\lambda_k\mu_0)\overline{\Gamma_2}\in\mathcal G\), since \(\overline{\mathsf A}\in\mathcal G\) by (G3).
2. *\(m\ne0\), main part.* \(\sum_{m\ne0}\tilde h_me^{im\theta}=(\mathsf A-\overline{\mathsf A})+(\Gamma_1-\overline{\Gamma_1})+\lambda_k(\Gamma_2-\overline{\Gamma_2})\in\mathsf A+\mathcal G\). In the last term \(e^{-i\xi\cdot y}-J_0(|\xi||y|)\) vanishes at \(\xi=0\), so \(|\xi|^{-1}(\Gamma_2-\overline{\Gamma_2})\in\mathcal G\), and \(k\lambda_k\) is an admissible multiplier.
3. *\(m\ne0\), rest.* By item 2 and (G3), \(k^{l-N+1}\partial_k^l\) of the function in item 2 is in \(L^2\) for \(l\le N\). In \(k^{l-N}\partial_k^l\partial_\theta^{m'}\sum_{m\ne0}(\mu_m-1)\tilde h_me^{im\theta}\) a derivative of order \(j\) of the multiplier gives \(k^{2-j}(1+|\log k|)\). One power of \(k\) is needed for the missing power in (G3), and the bounded factor \(k(1+|\log k|)\) remains. The factor \(\langle m\rangle^{-q}\) absorbs \(\partial_\theta^{m'}\). So this sum is in \(\mathcal G\).

Hence \(\hat g\in\mathsf A+\mathcal G\subset H^N(|\xi|<k_3)\), with vanishing derivatives of order \(\le N-2\) at 0. This is Step 2 without the operators \(\mathcal S_k\) and without (4.7). It also shows that a logarithm could survive only in the sector \(m=0\), and only if \(t_0\) were 0.

*Count by sectors.* In the sector \(m\) the Taylor polynomial of degree \(N-2\) has the coefficients of \(k^{|m|+2i}\), \(|m|+2i\le N-2\). Their number is \(\frac{N(N-1)}2\) in total and \(\frac N2\) for \(m=0\). \(N_0\) contributes 4 real dimensions for \(m=0\) and 4 for \(|m|=1\). For \(N=8\) the numbers of real conditions are 12, 16, 12, 8, 8, 4, 4 for \(|m|=0,\dots,6\), in total 64.

### 4.2 Independence of the functionals (Proposition 4.3, Step 4), without Lemma 1.4 and without decay

Let (4.8) hold and let \(\Theta=\sum_\alpha c_\alpha\partial^\alpha_{\vec k}[\tilde\Psi(-\vec k)]_{\vec k=0}\in\mathbb E\); it is smooth. For \(f\in C_c^\infty\), \(\omega(f,n_0)=\frac1{2i}\int\vec f\cdot\sigma_3\overline{\vec n_0}\) and \(\mathrm{Re}\sum c_\alpha\tilde h_\alpha(f)=\frac12\int\vec f\cdot\sigma_3(\Theta-\sigma_1\overline\Theta)\). So

\[ \int\vec f\cdot\sigma_3G\,dy=0,\qquad G:=\tfrac1i\,\overline{\vec n_0}+\Theta-\sigma_1\overline\Theta . \]

As \(\sigma_1\overline G=-G\), this says \(2\,\mathrm{Re}\int fG_1=0\) for all \(f\in C_c^\infty\), so \(G=0\). Now \(\mathcal H^4\overline{\vec n_0}=0\). For \(2M>N-2\), \((\mathcal H-1)^M\Theta=0\), and by \(\sigma_1\mathcal H\sigma_1=-\mathcal H\) also \((\mathcal H+1)^M\sigma_1\overline\Theta=0\). The polynomials \(x^4\), \((x-1)^M\), \((x+1)^M\) are pairwise coprime, so the three summands of \(G\) vanish separately: \(n_0=0\) and \(\Theta=0\).

\(\Theta=0\) means \(\mathcal P(\partial_{\vec k})\tilde\Psi|_0=0\) with \(\mathcal P(p)=\sum c_\alpha(-p)^\alpha\). If \(\mathcal P\ne0\), take the largest \(i\) with \(\mathcal P':=\Delta^i\mathcal P\ne0\). Then \(\Delta\mathcal P'=0\) and \(\mathcal P'(\partial)\tilde\Psi|_0=(\mathcal H-1)^i\mathcal P(\partial)\tilde\Psi|_0=0\). Apply \(\mathcal P'(\partial)\) at 0 to \(\tilde D(|\vec k|^2)\tilde\Psi(\vec k)=e^{i\vec k\cdot y}\mathsf e_1\). Because \(\mathcal P'\) is harmonic, only \(\tilde D(0)\) contributes on the left, and \(\mathcal P'(iy)\mathsf e_1=\tilde D(0)\,\mathcal P'(\partial)\tilde\Psi|_0=0\). So \(\mathcal P'=0\), a contradiction.

### 4.3 \(H(a,b)=0\) in Lemma 1.4, Step 3, without boundary integrals

Let \(\Phi_R(y)=y\chi(|y|/R)\) with \(\chi\in C_c^\infty\), \(\chi=1\) near \([0,1]\), and \(\Lambda_Ra:=\Phi_R\cdot\nabla a+\frac12(\mathrm{div}\,\Phi_R)a\). \(\Lambda_R\) is skew, with compactly supported coefficients. In \((L_+a-\nu b,\Lambda_Ra)+(L_-b-\nu a,\Lambda_Rb)=0\) the terms with \(\nu\) and with the constant 1 cancel exactly, and

\[ \sum_{u=a,b}\int D\Phi_R(\nabla u,\nabla u)+3\int Q\,\Phi_R\cdot\nabla Q\,a^2+\int Q\,\Phi_R\cdot\nabla Q\,b^2=\tfrac14\int(\Delta\,\mathrm{div}\,\Phi_R)(a^2+b^2) . \]

\(\Delta\,\mathrm{div}\,\Phi_R=R^{-2}\psi(y/R)\) with \(\psi\in C_c^\infty(\mathbb R^2\setminus0)\) and \(\int\psi=0\). So the right side tends to 0 as soon as \(a\) and \(b\) have constant limits at infinity, and the left side tends to \(H(a,b)\) as soon as \(\nabla a,\nabla b\in L^2\). This covers both cases of the lemma and needs less than (1.10). It is the stationary form of [Li, (3.12)–(3.17)], and \(\int\psi=0\) is what admits non-zero constants.

### 4.4 Which resolvent belongs to which formula (Lemma 2.5)

\(U(\tau)\mathcal Wg-U_0(\tau)g\) has to vanish for \(\tau\to+\infty\). At large \(r=|y|\) the kernel of \(R_0^-(k)\) behaves like \(r^{-1/2}e^{-ikr}\). With \(e^{-i\tau k^2}\) the phase is \(-(kr+\tau k^2)\), which has no stationary point for \(k,\tau>0\); the wave vanishes. With \(R_0^+(k)\) the phase \(kr-\tau k^2\) is stationary at \(r=2\tau k\), and an outgoing wave of fixed size remains. So (2.13), (2.14) must contain \(R_0^-\), \(M_-\). \(\Omega\) is the adjoint of \(\mathcal W\) with respect to \(\omega\), and the complex conjugate in \(\omega\) turns \(M_-\) into \(M_+\).

### 4.5 The number \(t_0\) (Proposition 2.2)

By (2.6), applied to a change of \(c_*\), the number \(\frac1{t_0}+c_*\) does not depend on \(c_*\). For \(c_*=\frac i4-\frac1{2\pi}(\gamma-\log2)\) the operator \(\tilde D(0)\) is real, so \(\mathrm{Im}(\frac1{t_0}+c_*)=\frac14\) always. Hence \(\mathrm{Im}(\frac1{t_0}+\lambda_k)=\frac14\), and \(-\frac14\) for \(M_-\). So \(1+\lambda_kt_0\ne0\) for every \(k>0\), not only for small \(k\). This agrees with \(R_0^-=\overline{R_0^+}\).

### 4.6 Scaling check of \(\kappa\) and (3.11) (heuristic)

In the borderline case \(\hat g\sim k^{N-1}\) one has \(\int e^{-isk^2}k^{N-1}k\,dk\sim s^{-(N+1)/2}=s^{-\kappa}\). For \(r=|y|\ge\sqrt\tau\) the incoming wave \(\int e^{-i\tau k^2}H_0^{(2)}(kr)k^N\,dk\) is of the size \(r^{-(N+1)}\), and each derivative costs \(r^{-1}\). So \(|y|^{N-b}|\nabla^b\varpi|\sim r^{-1-2b}\), whose norm in \(L^2(r>\sqrt\tau)\) is \(\sim\tau^{-b}\) (for \(b=0\) up to a logarithm, which the condition \(g\in X_N\) removes). So (3.11) has the right power of \(\tau\).

## 5. Interface with Sections 5–8

I compared every use with the hypotheses of the statement that is used. All fit.

| Place | What it uses from Sections 1–4 | Fits because |
|---|---|---|
| Lemma 5.1(a) | Lemma 3.1(a), first sum | \(u\in\mathcal P_N\) is flat to the order \(N-2\) |
| Lemma 5.3; (5.4), \(\mathfrak T:\mathbb F_N\to\mathcal P_N\) | (3.1); (3.2) | (5.4) recomputed |
| (6.1), (6.2) | Lemma 2.4, \(A-A_0=i\mathsf V\) | equation for \(\varpi\) recomputed |
| Lemma 6.1 | (2.8) with \(m=N\) even; Lemma 1.6; (1.12); \(U\) of degree \(\le3\) on \(N_0\) | \(3-N\le-\kappa\) for \(N\ge7\), \(\kappa>3\) |
| (6.10) | both parts of (3.7) | \(\kappa-\frac12=\frac N2\) |
| global and local bounds in 6.3 | (3.10) | valid for all \(\tau\ge0\) |
| Lemma 6.2, step (5); 7.2, part 1 (ii) | (3.11) | used only for \(\tau\ge1\), \(0\le b\le N\) |
| Lemma 6.2, steps (3), (7) | (1.12), elements of \(N_0\) are \(O(e^{-\lvert y\rvert/2})\) | |
| 7.1; 7.2, part 4 | Proposition 4.3; Lemma 2.4 | \(Y_0\) closed, codimension, isomorphism |
| 8.1, phase rotations | \(P_0(iQ)=iQ\), \(P_0=0\) on \(Y_0\) | codimension \(N(N-1)+7\) is right |

While checking the interface I also recomputed the exponents in Sections 5 to 7 once and found no error. This is not a verdict on Sections 5 to 8; they belong to audit B.

## 6. Literature for this part

Read at the cited places, in the versions of the reference list.

| Source | Statement in the note | Result |
|---|---|---|
| [FMR], p. 3, Theorem 2 | Theorem 1.1 | exact |
| [BW], (1.17), (1.19), p. 199; Theorem 1′, p. 200; p. 201 | spaces, theorem, quotation | exact |
| [Li], Theorem 1.1, Definition 3.1 | Section 8.2 | correct, but see Finding 1 |
| [CGNT], Lemma 2.1, Section 2.1, p. 13 | kernel of \(L_+\), generalised kernel | correct; Finding 2 |
| [EG], A1)–A5), Theorem 1.1, Section 4 | expansion at the threshold; A4), A5) follow from Lemma 1.4 for the cubic equation | correct |
| [Sch], Section 3 | expansion for \(-\Delta+V\), after Jensen–Nenciu | correct |
| [CT], (H4), (H7), Proposition 1.2, Lemmas 3.2, 3.3 | wave operators in \(L^p\); hypotheses exclude the cubic equation | correct |
| [MS], Theorem 1, p. 4; [TK], Theorem 1.1 | embedded eigenvalues | correct |

The credit for Sections 0 to 4 is fair, except for the sentence that Finding 1 supplies.

## 7. Numerical checks (evidence only, own programs)

The programs are in `checks/stability-2d-audit-a`. Radial Gauss–Legendre discretisation, sectors of angular momentum \(m\), double precision.

* **Ground state.** \(Q(0)=2.206200865\), \(\|Q\|^2=\|\nabla Q\|^2=\frac12\int Q^4=11.700896525\), \(q_1=6.947430818\), \((Q,Q_2)=-q_1\).
* **Theorem 1.1.** Smallest quotient of the two sides under (1.6), \(m=0,\dots,6\): about 0.276, attained for \(\mathsf L_2\), \(m=0\). The note reports about 0.28.
* **Lemma 1.4.** The smallest singular value of \(1+(\mathcal H_0-\nu)^{-1}V\) does not vanish for the tested \(\nu\in(0,1)\) and complex \(\nu\), \(m\le5\). For \(\nu\to0\) it behaves like \(\nu^4\) (\(m=0\)) and \(\nu^2\) (\(m=1\)), the chain lengths of Lemma 1.5.
* **Proposition 2.2.** \(\tilde D(0)\) is invertible in the sectors 0 to 4. \(\frac1{t_0}+c_*=-0.184506+0.25i\) for three values of \(c_*\) (compare 4.5). \(\|M_+(k)\|\le25.1\) for \(k\) from \(10^{-6}\) to 8.
* **Lemma 2.5, true operator, general complex data, \(m=0,1,2\).** (2.13) with \(M_-\) agrees with the direct evolution \(U(-T)P_cU_0(T)g\), \(T=30\), up to \(8.6\cdot10^{-6}\), \(1.1\cdot10^{-6}\), \(6.1\cdot10^{-7}\). With \(M_+\) in its place the difference is 0.49, 0.75, 0.69. (2.15) with \(M_+\) returns \(\hat g\) up to \(1.8\cdot10^{-7}\).
* **(4.3) and (4.9).** Relative error at most \(4\cdot10^{-14}\) for random data, \(m\le4\), \(k\) from 0.02 to 1, three values of \(c_*\).
* **Section 3, \(N=4\)** (that section needs only that \(N\) is even). The local decay has the rate \(\kappa\) for \(m=0\), up to the margin built into the data. \(\tau^b\||y|^{N-b}\nabla^b\varpi\|_{L^2(|y|>\sqrt\tau)}\) stays bounded for \(b\le4\), \(\tau\) up to \(4\cdot10^6\).
* **Proposition 4.3, \(N=8\).** The conditions have rank 64, and 12 for radial data. If \(f\) satisfies all of them, \(\hat g_m\) from (2.15) vanishes at 0 to the orders 8 (with logarithms), 7, 8, 7 for \(m=0,\dots,3\). If the condition of highest degree is dropped, the orders are 6, 5, 6, 5.

## 8. Not examined

The numerical part of [FMR]; the separate document that proves Theorem 1.1 with interval arithmetic; the proofs in the other cited papers; Sections 5 to 8 beyond the interface; novelty beyond the sources named above and one short search. I did not see the originals of Murata and of Jensen–Nakamura.
