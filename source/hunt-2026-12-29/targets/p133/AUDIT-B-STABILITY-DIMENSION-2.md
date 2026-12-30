*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object (`STABILITY-2D-v1.md`) is the version before `NOTE-STABILITY-DIMENSION-2.md`; the findings are carried out there. sha256 of the original report: 0c31fa4837c206779d1e20d4de046cc792f84e43c1f4bed73ca28cd0468fa1c0.*

# Audit B: stability of the pseudo-conformal blow-up solution, cubic NLS in the plane (version 1)

**Object.** `STABILITY-2D-v1.md`, 149141 bytes, sha256 `403d181a50a5e0fb7d93a7835838d4fa755863439e6260844bb1039f34bfd551`.
**My part.** The statements of Section 0; Sections 5, 6, 7, 8; the interface with Sections 1-4.
**Referee.** An AI agent (language model), not a human mathematician. I took no part in writing the text. I have read no report of the author's helpers on it, only the author's summary in 8.4. After my derivations were finished I read the findings of the two reports on the one-dimensional note; the points raised there are settled in the present text.
**Date.** 30 December 2026.

---

## 1. Result

**Part as a whole: VALID WITH MINOR FIXES.** The mathematics of Sections 0, 5, 6, 7 and 8.1 is VALID without any change. Every lemma, proposition and theorem follows from what is proved in Sections 1-4, and so from the one quoted theorem (Theorem 1.1, [FMR]). I found no gap, no wrong statement and no wrong exponent. The minor fixes concern only prose: credit (three places in the literature that should be named), the name of a norm, and one sentence that is out of date because of this audit.

| Item | Verdict |
|---|---|
| 0.1, 0.2 (transformation, spaces) | VALID |
| Theorem A, part 1 (solutions, (0.7)) | VALID |
| Theorem A, part 2 (scattering) | VALID |
| Theorem A, part 3 (submanifold, exact codimension) | VALID |
| Theorem A, part 4 (uniqueness class) | VALID |
| Theorem B, manifold and solution, and each of the parts 1, 2, 3, 4 | VALID (finding 5 is about the order of presentation) |
| 0.5, codimension; radial codimension \(N+4\) | VALID |
| 0.5, relation to the sentence of Bourgain and Wang | VALID WITH MINOR FIXES (finding 1) |
| Lemma 5.1 | VALID |
| Lemma 5.2 | VALID |
| (5.3), (5.4), the map \(\mathfrak T\) | VALID |
| Lemma 5.3 | VALID |
| Lemma 5.4 | VALID |
| 6.1, equation (6.2) for \(w\) and its source terms | VALID |
| Lemma 6.1 | VALID |
| Lemma 6.2 (steps 1-7) | VALID |
| Proposition 6.3 | VALID |
| 8.1, \(e^{i\theta}S(-1)\notin\mathcal M\) | VALID |
| 8.1, phase rotations, codimension \(N(N-1)+7\) | VALID |
| 8.1, other statements | VALID WITH MINOR FIXES (finding 3) |
| 8.2 | VALID WITH MINOR FIXES (findings 1, 2, 3, 6) |
| 8.3 | VALID |
| 8.4 | VALID WITH MINOR FIXES (finding 4) |
| Interface with Sections 1-4 | VALID |

The step I consider most critical is the weighted bound \(\||y|^NP_cw\|_{L^2}\le CT^{-1/2}\) in Lemma 6.1. Section 4 gives a second proof that shares no step with (6.7), (6.8), and a second derivation of the rate in Lemma 5.4.

---

## 2. Findings

None of them affects a statement or a proof.

**Finding 1. The norm of "stays close" is not named** (opening, "the difference \(u(t)-S(t)\) stays small up to the blow-up time"; 0.5, second bullet, last sentence; 8.2, "there is no loss"). *Seriousness: minor (wording).* The closeness and the convergence \(u-S\to z^*\) are proved in \(X_{N/2-1}\), not in \(X_N\), the space in which the manifold lives. Theorem B says this correctly; the summaries do not. The norm matters: in \(X_N\) the difference is not expected to stay bounded. Near the soliton \(\eta\) decays like \(\lambda^\kappa\), so this part of \(\nabla^b(u-S)\) has the size \(\lambda^{\kappa-b}\) in \(L^2\), and \(\kappa<N\); in the example of Section 6 \(\|\nabla^8(u-S-z)\|_{L^2}\) grows (numerically by a factor of about 3 between \(\tau=28\) and \(\tau=50\)), while the \(X_3\)-norm decays. The phrase "there is no loss" is right for the pair (regular part \(z^*\), initial data), but a reader may take it for more.
*Corrected text, 0.5:* "The solution stays close to \(S\) in \(X_{N/2-1}\) up to the blow-up time." (The same addition in the opening.)
*Corrected text, 8.2:* "there is no loss between the regular part and the initial data: \(z^*\) and the initial data are taken in the same space \(X_N\) (the convergence \(u(t)-S(t)\to z^*\) is proved in the weaker space \(X_{N/2-1}\), see (0.8))."

**Finding 2. Credit to [RSZ] is incomplete** (8.2, list "not new here"). *Seriousness: minor (credit).* Two facts are in [RSZ] (arXiv:2110.04107v1) for \(d=1,2\) and prescribed small flat \(z^*\), and they are not in the list. (a) Remark 1.5, p. 7: \(|v(t)|^2\rightharpoonup\sum_k\|Q\|_{L^2}^2\delta_{x_k}+|z^*|^2\). For given \(z^*\) this is Theorem B, part 3. (b) Theorem 1.6, p. 8: solutions that behave for large times like solitary waves plus a dispersive part with prescribed profile (convergence in the norm of \(\Sigma\)). For one solitary wave and given \(z^*\) this is the existence of solutions as in Theorem A, parts 1 and 2.
*Corrected text (add to the list):* "the weak convergence of \(|u|^2dx\) in Theorem B, part 3, for prescribed \(z^*\) ([RSZ, Remark 1.5]); in the variables \((\tau,y)\), the existence of solutions that behave like a soliton plus a dispersive wave with prescribed profile ([RSZ, Theorem 1.6])".

**Finding 3. A paper on non-flat regular parts should be cited** (8.1, "Non-flat regular parts"; 8.2, "Data without flatness"). *Seriousness: minor (credit).* Y. Martel, I. Naumkin, *Non-flat conformal blow-up profiles for the 1D critical nonlinear Schrödinger equation*, arXiv:2212.00064v1 (30 November 2022). Theorem 1 (p. 3), for \(d=1\): there are \(\kappa\in\mathbb R\), \(\delta_0>0\), \(C>0\) such that for every \(\delta\in(0,\delta_0)\) some solution on \([-\tau,0)\) satisfies \(|t|\,\|\partial_xu(t)\|_{L^2}\to\|Q'\|_{L^2}\) and \(u(t)-S(t)\to r_*\) in \(L^2\), where \(r_*(x)=|x|+i\kappa x^2\) for \(|x|<\delta\) and \(\|r_*\|_{L^2}\le C\delta^{3/2}\). Remark 1.1 stresses that the profile need not be flat at the blow-up point. This is existence for single profiles, not a manifold, and it does not touch the novelty claims.
*Corrected text (end of "Data without flatness"):* "Y. Martel and I. Naumkin [MN, Theorem 1] construct for \(d=1\) solutions with the conformal rate whose regular part is \(|x|+i\kappa x^2\) near the blow-up point, so it is not flat there; this is an existence result for single profiles."

**Finding 4. One sentence is out of date** (8.4: "There is no numerical test of Theorems A and B themselves (for example a computed solution with a datum on \(\mathcal M\))."). *Seriousness: trivial.* Section 6 below contains such a test for radial data. The sentence may be replaced by a reference to it, with the remarks that it proves nothing and that there is no such test for data without symmetry.

**Finding 5. Order of presentation in 7.2** ("The dilations by \(1/\lambda\) are bounded in \(X_N\) if \(\lambda\) is bounded from below"). *Seriousness: trivial.* The sentence stands between two statements about the datum, but it is used only later, in part 1 for \(\lambda\ge\frac12\). Move it to "For \(\lambda\ge\frac12\) this is clear from (6.4) and (3.10)".

**Finding 6. Two optional additions.** *Seriousness: trivial.* (a) 8.2 says, after [MRS, Theorem 1.2], "So a restriction of the data, as in Theorem B, is necessary." The curve of data in [MRS] is continuous in \(\Sigma\), not in \(X_N\). In \(X_N\) the statement is still true, for a simpler reason: \((1-\epsilon)S(-1)\) has less mass than \(Q\) and gives a global solution. One such sentence would close the argument. (b) The text never mentions the one-dimensional companion note in the repository, although "New here (for \(d=2\))" makes the reader ask for \(d=1\). One sentence would help.

---

## 3. What was derived again, statement by statement

I derived every statement of my part at least twice, and the proofs of Sections 1-4 once, from the text alone. Below are only the points where something could go wrong. \(\lambda=(1+\tau)^{-1}\), \(T=\langle\tau\rangle\), \(\kappa=\frac{N+1}2\).

**0.1, 0.2.** \(iu_t\) and \(\Delta u\) recomputed; \(iu_t+\Delta u+|u|^2u=E\lambda^{-2}(iv_\tau+\Delta v+|v|^2v)\) and the phases in (0.4), (0.5) are right. There are \(\frac{N(N-1)}2\) multi-indices with \(|\alpha|\le N-2\) in the plane, so \(N(N-1)\) real conditions. \(\mathcal P_N\) is (1.19) of [BW] for \(d=2\).

**Lemma 5.1.** (b) Sobolev's inequality on a disc of radius \(c\,\mathsf m_s(x)\); for \(b\le N-3\) it needs only derivatives of order \(\le N-1\). (c) \(-(N-1-b)+(N-2-b_2)+(N-2-b_3)=-(N-1-b_1)+2(N-2)\). (d) \(|A_b'|\le C\|\mathsf m_s^{-(N-b)}\nabla^{b+1}\cdot\|_{L^2}\le Cs^{-1}A_{b+1}\); descending induction from the constant \(A_{N-1}\).

**Lemma 5.2.** \(|t-t'|\le|t|\) and the monotonicity of \(\|\cdot\|_{[s]}\) in \(s\) are used in the right direction. Persistence of flatness is claimed and proved only in the weakened norm \(\|\cdot\|_{[|t|]}\) (for \(t\ne0\) the solution is not flat at \(0\)). \(\delta_1\) depends on \(N\) only.

**(5.3), (5.4).** Recomputed by hand, with the constant phase \(e^i/(4\pi i)\); confirmed numerically for radial \(g\) (error in \(L^2\) about \(10^{-14}\) for \(\tau\ge6\), and up to \(1.5\cdot10^{-7}\) for smaller \(\tau\), where the grid resolves \(z\) less well).

**Lemma 5.3.** For \(|x|\le1\) the exponent is \(2b'+(b-b')+(N-2-b')=N-2+b\); for \(|x|\ge1\) it is \(b-b'-(N-2-b')=b-N+2\le2\). The two orders \(b'\ge N-1\) go to \(R_b\), \(\|R_b\|_{L^2}\le C\lambda^{N-1}\).

**Lemma 5.4.** Near part: \(r_0^{3N-6-b}\) (\(b\le N-4\)) and \(r_0^{2N-5}\) (\(b=N-3,N-2\)) are \(\le r_0^{2(N-1-b)}\). Far part: \(N-b\) integrations by parts give \(|\sigma|^{N-1-b}\), and \(\int_{|x'|\le1}|x'|^{N-6+b}dx'<\infty\). So \(|\nabla_y^bZ|\le C\lambda^b\cdot\lambda\cdot\lambda^{N-1-b}=C\lambda^N\), \(\|\nabla_y^NZ\|_{L^2}\le C\lambda^N\); the prefactor \(\lambda\) gives \(\lambda^{N+1}\), that is \(T^{-N-1}\). Second derivation in Section 4.

**6.1.** Direct expansion of \(\partial_\tau\eta=A\eta+iF(\eta)\) with \(\eta=\zeta+\varpi+w\): the linear potential term \(i\mathsf V\zeta=i\mathsf VU_0g+i\mathsf V\zeta_r\) is split, the first part is the source of \(\varpi\), the second one is \(\mathsf S_1\). No term is missing in (6.2).

**Lemma 6.1.** *\(N_0\)-part:* growth \(\tau^3\) against decay \(T^{-N-1}\) gives \(T^{3-N}\le T^{-\kappa}\), which holds iff \(N\ge7\). *\(H^N\)-part:* (2.8) with \(m=N\) even, and Lemma 1.6. *(6.7):* scaling with \(\mu^{2N-2}\) and \(\mu^{-2}\), optimal \(\mu^{2N}\). *(6.8):* \(-\frac12(1-\frac1N)-\frac1N(N+\frac12)=-\frac32\); integration gives \(M\le C(M^{1-1/N}B^{1/N}+B)\), hence \(M\le C'B\) with \(C'\) independent of \(\tau_1\); \(M<\infty\) is known beforehand because \(v^{\tau_1}\in C([0,\tau_1];X_N)\). *Weights \(\mathsf w_\epsilon\):* \(|\nabla\mathsf w_\epsilon|\le(2N+2)|y|^{-1}\mathsf w_\epsilon\) uniformly in \(\epsilon\), and \(\mathsf w_\epsilon\bar v\,\partial_\tau v\) is integrable because \(|y|^Nv\) and \(|y|^{N-2}\partial_\tau v\) are in \(L^2\). *\(\tau_1\to\infty\):* \(T_1\cdot T_1^{-1-1/(2N)}=(T_1^{-1/2})^{1/N}\), so \(M_1\le CBT_1^{-1/2}\). *Uniqueness:* needs \(\kappa>3\).

**Lemma 6.2.** (1) \(T^{-N-1}\). (2) \(T^{-\kappa}\cdot T^{-N/2}=T^{-N-1/2}\) in \(L^2((\tau,\infty))\), exactly the borderline of (6.5). (3) \(T^{-3N/2}\). (4) \(T^{-N-3/2}\), exactly the borderline. (5) \(\lambda^{3N/2}\), \(\lambda^{N+2}\), and \(\lambda^{3N/2}\), \(\lambda^{2N-1}\) for the terms with \(R_b\), where \(b_2\ge N-1\) forces \(b_1,b_3\le1\); the factor \(\langle x\rangle^2\) occurs only for \(b_1\le1\) and is compensated by \(|x|^{-(N-b_1)}\). (6) \(T^{-2}\). (7) \(T^{-2\kappa}=T^{-N-1}\).

**Proposition 6.3.** \(\mathsf S\) is a polynomial with terms of degrees 2 to 6 in \((g,z,w)\); the contraction constant is \(O(\gamma_0+\gamma_1)\). First \(\gamma_1\) is chosen, then \(\gamma_0\).

**Theorem A.** Order of constants: \(\delta_1\), then \(\gamma_1\), \(\gamma_0\), then \(r\) with \(\|\Omega\|r<\gamma_0\) and \(\|\Psi(f)\|\le\frac12\|f\|\); \(\varepsilon_1=\gamma_1\) is fixed before \(r\), so there is no circle. Part 3: \(\beta=1+\pi\Psi\) is an analytic diffeomorphism of \(B_r\) onto an open set, and \(\mathcal M_0\) is a graph over it with values in \(Z_0\), \(\dim Z_0=N(N-1)+8\) by Proposition 4.3. Part 4: \(w\) and \(\mathcal I[\mathsf S]\) solve the same linear equation in \(\mathbb W\).

**Theorem B.** (7.3), (7.4) recomputed. Exponents of \(\lambda\) for \(a+b\le\frac N2-1\): (i) \(\frac{N+a-b-b'}2\ge\frac N2-b\ge1\); (ii) \(\frac{N+a-b}2\); (iii) \(\frac{N+1+a-b}2\); (iv) \(a-b+\kappa\ge\frac32\). Rate: up to a phase \(\nabla S=\lambda^{-2}(\nabla Q-\frac{i\lambda}2yQ)\). Mass: the cross term is split at \(|x|=\sqrt\lambda\). \(\|\nabla u(t)\|_{L^2}\to\infty\) as \(t\to0^-\), and \(u\in C([-1,0);X_N)\), so the blow-up time is exactly \(0\).

**0.5, radial data.** \(4\) real conditions from \(iQ,Q_1,i|y|^2Q,\rho\) and \(\frac N2\) complex ones: \(N+4\).

**8.1.** \(e^{i\theta}S-S\) has the constant norm \(|e^{i\theta}-1|\,\|Q\|_{L^2}\) and tends weakly to \(0\), which excludes \(e^{i\theta}S(-1)\in\mathcal M\). Phase rotations: \(D\Theta(0,0)(a,f)=iaQ+f\), and \(P_0(iQ)=iQ\ne0=P_0f\). The inverse function theorem gives codimension \(N(N-1)+7\).

**Interface.** My sections use Lemma 1.6, (1.12), Lemma 2.3 ((2.8) for \(m=N\), which is even), Lemma 2.4, Lemma 3.1(a), (3.1), (3.7), (3.10), (3.11) and Proposition 4.3. I compared each use with the statement proved there: all are used with their hypotheses and not in a stronger form. In particular, (2.8) is applied to \(\mathsf S_a1_{\{s<\tau_1\}}\), square integrable in time with values in \(\mathbb E'^N\); (3.11) is used only for \(\tau\ge1\); (3.7) in \(H^N\) is used only integrated in time.

**General questions.** No constant is used before it is chosen, and none depends on something it must not depend on. There is no unstated smallness or genericity assumption: \(N\ge8\) even, \(f\) small. Within my part \(N\ge7\) (from \(3-N\le-\kappa\)) and \(N>5\) (from \(\kappa>3\)) are needed only in Lemma 6.1; for Lemma 5.4 \(N\ge6\) and for step (5) of Lemma 6.2 \(N\ge4\) is enough. So the sentence about \(N\ge8\) in 8.1 is right. The textbook facts of Section 9 are used within their hypotheses.

---

## 4. Second derivations (own work, not the route of the text)

### 4.1 The weighted bound in Lemma 6.1

*Claim.* Under (6.5) \(v:=P_c\mathcal I[\mathsf S]\) satisfies \(\||y|^Nv(\tau)\|_{L^2}\le CBT^{-1/2}\). The proof does not use (6.7), (6.8), the weights \(\mathsf w_\epsilon\) or the limit \(\tau_1\to\infty\).

**Step 0, an estimate that the text does not state.** *For even \(m\) and \(F\in L^2((\tau_0,\infty);\mathbb E'^m)\) with \(P_0F=0\)*

\[ \Big\|\varrho\int_\tau^\infty U(\tau-s)F(s)ds\Big\|_{L^2((\tau_0,\infty);H^m)}\le C\|\varrho^{-1}F\|_{L^2((\tau_0,\infty);H^m)} . \tag{R}\]

Proof. As in Lemma 2.3 it is enough to take \(m=0\), and \(F=0\) for large \(s\). Put \(F=0\) for \(s<\tau_0\) and take the Fourier–Laplace transform in \(\tau\) on \(\mathrm{Im}z=-\epsilon\). By Plancherel's theorem (R) follows if \(\|\varrho(\mathcal H-z)^{-1}\vec F\|_{L^2}\le C\|\varrho^{-1}\vec F\|_{L^2}\) for \(\vec F\in\mathsf K\), uniformly for \(0<|\mathrm{Im}z|\le1\). For \(|\mathrm{Re}z|\le\frac34\) the resolvent on \(\mathsf K\) is bounded in \(L^2\). By conjugation and by \(\sigma_1\mathcal H\sigma_1=-\mathcal H\) it remains to treat \(\mathrm{Re}z\ge\frac34\), \(\mathrm{Im}z>0\), where \((\mathcal H-z)^{-1}=M(z)\mathbf R_0(z)\) and \(M(z)\) is uniformly bounded in \(\mathbb E\) (proof of Lemma 2.3). Away from \(z=1\) \(\mathbf R_0(z):\mathbb E'\to\mathbb E\) is bounded. Near \(z=1\) \(\mathbf R_0(z)\vec F=\lambda_k(\int F_1)\mathsf e_1+O(\|\vec F\|_{\mathbb E'})\), and the logarithm cancels: by (2.6) \(\lambda_kB(\lambda_k)^{-1}\mathsf e_1=\frac{\lambda_k}{1+\lambda_kt_0}\tilde\Psi_0\), which is bounded because \(t_0\ne0\), and \(M(z)=(1+B(\lambda_k)^{-1}\mathcal E_k)^{-1}B(\lambda_k)^{-1}\) with \(\mathcal E_k=O(k^2|\log k|)\). \(\square\)

**Step 1.** From \(y^\alpha U_0(\sigma)=U_0(\sigma)(y-2i\sigma\nabla)^\alpha\) and (3.1), scaled with \(\mu^2=|\sigma|\): \(\||y|^NU_0(\sigma)h\|_{L^2}\le C(\||y|^Nh\|_{L^2}+|\sigma|^N\|\nabla^Nh\|_{L^2})\).

**Step 2.** Since \(\|v(\tau)\|_{H^N}\le CBT^{-N-1/2}\to0\) by (6.6), \(v(\tau)=-\int_\tau^\infty U_0(\tau-s)F(s)ds\) with \(F=\mathsf S_b+F_{\rm loc}\), \(F_{\rm loc}:=\mathsf S_a-P_0\mathsf S+i\mathsf Vv\).

**Step 3.** \(\|\varrho^{-1}F_{\rm loc}\|_{L^2((\tau_0,\infty);H^N)}\le CB\langle\tau_0\rangle^{-N-1/2}\). For \(\mathsf S_a\) and \(P_0\mathsf S\) this is (6.5). For \(i\mathsf Vv\) it is the same bound for \(\varrho v\): the part of \(v\) that comes from \(\mathsf S_b\) is bounded with Minkowski's inequality and (2.7) by \(C\int_{\tau_0}^\infty\|\mathsf S_b\|_{H^N}ds\) (for negative times use \(\overline{U(\tau)f}=U(-\tau)\bar f\)), and the part that comes from \(\mathsf S_a\) with (R).

**Step 4.** For \(\mathsf S_b\) we have \(\||y|^N\mathsf S_b\|_{L^2}\le BT^{-2}+C\|\varrho^{-1}\mathsf S_a\|_{L^2}\), and \(\int_\tau^\infty\|\varrho^{-1}\mathsf S_a\|_{L^2}ds\le CBT^{-N}\). By Step 1 the contribution of \(\mathsf S_b\) to \(\||y|^Nv(\tau)\|_{L^2}\) is at most \(C\int_\tau^\infty\big(\||y|^N\mathsf S_b\|_{L^2}+(s-\tau)^N\|\mathsf S_b\|_{H^N}\big)ds\le CB(T^{-1}+T^{-1/2})\).

**Step 5.** \(F_{\rm loc}\) on \(\{2^jT\le\langle s\rangle<2^{j+1}T\}\): commute \(y^\alpha\) as in Step 1 and use the last statement of Lemma 2.3 with \(\varrho_1=\langle y\rangle^N\varrho\). The contribution is at most \(C(2^jT)^N\cdot B(2^jT)^{-N-1/2}\), and the sum over \(j\) is \(\le CBT^{-1/2}\). (With the triangle inequality in \(s\) in place of the smoothing estimate each block would give only \(O(B)\).) \(\square\)

So the exponent \(-\frac12\) is confirmed, and it comes from both kinds of sources. It is also what one expects for the source \(\mathsf S_2\) (heuristic): \(\hat g(\xi)=s_0^{-(N-1)/2}\varphi(\sqrt{s_0}\,\xi)\), \(\varphi\in C_c^\infty(\mathbb R^2\setminus0)\), is bounded in \(X_N\) for \(s_0\to\infty\), and \(\eta\) has the local size \(s_0^{-\kappa}\) at times \(s\sim s_0\). The part of \(\eta^2\) that oscillates like \(e^{-2is}\) radiates waves with \(|\xi|=1\) and \(L^2\)-norm \(\sim s_0^{1/2-2\kappa}=s_0^{-N-1/2}\), and at \(\tau=s_0/2\) these waves are at the distance \(\sim s_0\). This gives exactly the powers \(T^{-N-1/2}\) and \(T^{-1/2}\) of (6.4).

### 4.2 The rate in Lemma 5.4

Decompose \(G=|z|^2z\) at time \(t'\) into pieces \(G_d\) in \(|x'|\sim d\), \(d\in[r_0,1]\) dyadic, \(r_0=\sqrt\lambda\), and a part in \(|x'|\le r_0\). By Lemma 5.1(b) \(\|\nabla^NG_d\|_{L^2}\le Cd^{2N-5}\). At \(|x|\le r_0/4\) and time \(|\sigma|\le\lambda\le d^2\) only the frequencies \(|\xi|\sim d/|\sigma|\) of \(G_d\) arrive, so by the Cauchy–Schwarz inequality \(|\nabla^be^{i\sigma\Delta}G_d(x)|\le C(|\sigma|/d)^{N-1-b}\|\nabla^NG_d\|_{L^2}\le C|\sigma|^{N-1-b}d^{N-4+b}\). The sum over \(d\) converges for \(N>4\). Integration over \(t'\in(-\lambda,0)\), \(\nabla_y^b=\lambda^b\nabla_x^b\) and the prefactor \(\lambda\) give \(\lambda^{N+1}\), the rate of the text. (The other frequencies are what the integration by parts in the text controls; so this is a derivation of the exponent, and the proof is the one in the text.) For fixed \(\sigma\) the bound cannot be improved in \(H^N\): \(G=\sigma^Ne^{-i|x|^2/(4\sigma)}a(|x|)\), \(0\le a\in C_c^\infty((0,\infty))\), \(a\ne0\), is bounded in \(H^N\), and \(|e^{i\sigma\Delta}G(0)|\sim\sigma^{N-1}\).

---

## 5. Attempts to break the statements

* *Growth of the group on \(N_0\) against the source.* The worst case is a non-oscillating source in the direction of \(\rho\), which is integrated four times: \(T^{-N-1}\to T^{3-N}\). For \(N=8\) this is \(T^{-5}\) against the claimed \(T^{-9/2}\). There is room, but only \(\frac12\); for \(N=6\) this argument would fail.
* *Highest derivatives of \(\zeta\) in the cubic terms.* The terms \(\varpi\zeta^2\) with \(N\) derivatives on \(\zeta\) are the only place where \(\zeta\) is not bounded pointwise. There \(\varpi\) and the other \(\zeta\) carry at most one derivative, and the bound \(\lambda^{3N/2}\) is far from the border.
* *Uniqueness class.* If the class were defined with a constant that shrinks with \(r\), part 4 would be circular. It is not: \(\varepsilon_1=\gamma_1\).
* *Symmetries.* \(e^{i\theta}S\), and translated, boosted or rescaled copies of \(S\), are blow-up solutions near \(S\) that are not in \(\mathcal M\): for each of them \(u-S\) does not converge in \(L^2\), or the blow-up point or time is different. This is consistent with the exact codimension, and the text says so for \(e^{i\theta}S\).
* *Conservation laws.* Theorem B has exact consequences that can be tested without solving the equation. Let \(u_0\in\mathcal M\), \(H(u)=\frac12\|\nabla u\|_{L^2}^2-\frac14\|u\|_{L^4}^4\), \(\mathcal V(u)=\mathrm{Im}\int\bar u\,x\cdot\nabla u\,dx\). Then
\[ \|u_0\|_{L^2}^2=\|Q\|_{L^2}^2+\|z^*\|_{L^2}^2,\qquad H(u_0)=\tfrac18\|yQ\|_{L^2}^2+H(z^*),\qquad \mathcal V(u_0)=\mathcal V(z^*)-4H(u_0),\qquad \int|x|^2|u_0|^2+4\mathcal V(u_0)+8H(u_0)=\int|x|^2|z^*|^2 . \tag{5.1}\]
(Conservation of mass and energy and the virial identities on \([-1,t]\), then \(t\to0\) with (0.8). In the limit of the energy the mixed terms of \(S\) and \(u-S\) are \(O(\lambda^{\kappa-2})\) by the last bound in (6.12).) Without symmetry there are five more: with \(v_0=\mathcal C^{-1}u_0\) and \(g=\Omega f\)
\[ \mathrm{Im}\int\bar v_0\nabla v_0=\mathrm{Im}\int\bar g\nabla g,\qquad\int y|v_0|^2=\int y|g|^2,\qquad\mathrm{Im}\int\bar v_0\,y^\perp\!\cdot\nabla v_0=\mathrm{Im}\int\bar g\,y^\perp\!\cdot\nabla g . \tag{5.2}\]
Linearised at \(Q\), these laws fix seven of the eight components of \(\Psi(f)\) in \(N_0\) (at second order explicitly by \(f\) and \(g\)), all except the one in the direction \(iQ\). The laws are consistent with the formula for \(z^*\) in Theorem B, part 4, and with \(P_0=0\) on \(Y_0\). A wrong absolute value of the constant or a wrong quadratic phase in (5.4), a missing source term in (6.2), or a wrong component of \(\Psi\) in one of these seven directions would in general violate them (a wrong constant phase in (5.4) would not; it is covered by the check of (5.4) in Section 3). Section 6.3 below tests (5.1) numerically for radial data; (5.2) was not tested.

---

## 6. Numerical tests (evidence, not proof)

**Set-up.** \(N=8\), \(\kappa=\frac92\); radial data \(\hat g=\varepsilon c_0|\xi|^{7.2}e^{-2|\xi|^2}\) with \(\|g\|_{L^2}=\varepsilon\in\{0.3,\,0.15,\,0.075\}\). (\(|\xi|^s\) is in \(H^8\) near \(0\) iff \(s>7\), so \(g\) is close to the worst case in \(\mathbb F_8\).) The parts \(z_r\), \(\varpi\), \(w\) are computed separately from (5.2), (3.12), (6.2), backwards from \(\tau_1\), with the sources of \(\varpi\) and \(w\) switched off smoothly on \([\tau_1-L,\tau_1]\). For \(\tau\le\tau_1-L\) the function \(\eta=\zeta+\varpi+w\) solves (1.3) exactly. Two runs: \(\tau_1=40\), \(L=12\), and \(\tau_1=70\), \(L=20\). Method: Hankel collocation and an integrating-factor Runge–Kutta method of order 8.

**6.1 Rates.** Slopes in \((16+\tau^2)^{1/2}\) between \(\tau=28\) and \(\tau=50\), second run, \(\varepsilon=0.3\). (Local norms oscillate with \(e^{2i\tau}\); these two times have the same phase.)

| Quantity | Slope | Bound in the text |
|---|---|---|
| \(\|e^{-\langle y\rangle}U(\tau)\mathcal Wg\|_{L^2}\) | \(-4.7\) | \(-4.5\), (3.7) |
| \(\|\varpi\|_{L^2}\), \(\|\varpi\|_{H^8}\) | \(-4.6\), \(-6.1\) | \(-4\), (3.10) |
| \(\|\Delta^4\varpi\|_{L^2(|y|\ge\sqrt\tau)}\) | \(-11\) | \(-8\), (3.11) |
| \(\|e^{-\langle y\rangle}\zeta_r\|_{L^2}\) | \(-12.7\) | \(-9\), Lemma 5.4 |
| \(\|P_cw\|_{L^2}\), \(\|P_cw\|_{H^8}\) | \(-9.3\), \(-9.5\) | \(-8.5\), (6.4) |
| \(\||y|^8P_cw\|_{L^2}\) | see below | \(-0.5\), (6.4) |
| coefficient of \(iQ\) in \(P_0w\) (the largest one), \(22\le\tau\le40\) | \(-5.3\) to \(-6.3\) | \(-4.5\), (6.4) |

At the end of the interval the switching still has an influence: the two runs differ at \(\tau=28\) by at most 4 per cent in \(P_cw\), 20 per cent in the norms of \(\varpi\) and 30 per cent in \(P_0w\). The products of the norms in the table with the powers of \(T\) in the text are bounded over the whole interval \(0\le\tau\le50\), and so is the one for (0.8) in \(X_3\).

The weighted norm of \(P_cw\) can only be computed for \(|y|\le100\): farther out \(w\) is smaller than the rounding errors, which the factor \(|y|^8\) amplifies. In this region \(T^{1/2}\||y|^8P_cw\|_{L^2}\) decreases from \(2.7\cdot10^5\) at \(\tau=0\) to \(1.8\cdot10^3\) at \(\tau=10\) and \(3.4\cdot10^1\) at \(\tau=28\). The norm is determined by the outgoing tail and therefore depends on the switching (the first run gives \(2.5\cdot10^5\), \(6.3\cdot10^2\), \(2.7\cdot10^{-2}\)). So this is compatible with (6.4), but it is not a test of the rate \(T^{-1/2}\).

The bounds are upper bounds for all \(g\in\mathbb F_8\); this \(g\) is smooth away from \(\xi=0\), and that explains the faster decay in the high norms.

**6.2 \(w\) is quadratic in \(g\).** For \(\varepsilon=0.3,0.15,0.075\) the largest coefficient of \(P_0w\), divided by \(\varepsilon^2\), is \(1.592,\,1.601,\,1.605\cdot10^{-5}\) at \(\tau=8\), and \(\|P_cw\|_{L^2}/\varepsilon^2\) is \(8.95,\,8.83,\,8.77\cdot10^{-6}\); at \(\tau=28\) both are constant up to \(10^{-3}\).

**6.3 The identities (5.1)** for the computed datum \(u_0=\mathcal C(Q+f+\Psi(f))\), \(f=\mathcal Wg\) (first run). Shown is the quotient of the two sides, after the soliton part is subtracted; the last column is the same quotient for the uncorrected datum \(\mathcal C(Q+f)\), \(\varepsilon=0.075\).

| Identity | Datum on \(\mathcal M\), all three \(\varepsilon\) | \(\mathcal C(Q+f)\) |
|---|---|---|
| mass | \(1-5\cdot10^{-10}\) | \(1.31\) |
| energy | \(1\) up to \(6\cdot10^{-8}\) | \(2.32\) |
| virial | \(1\) up to \(2\cdot10^{-8}\) | \(1.42\) |
| second moment | \(1\) up to \(2\cdot10^{-8}\) | \(0.85\) |

I regard this as the strongest numerical evidence, because the right sides are explicit in \(g\) and no solution of the equation enters them.

**6.4 Forward evolution.** With \(\Psi(\varepsilon f)=\varepsilon^2\Psi_2+\varepsilon^3\Psi_3+\dots\) taken from the first run I solved the full equation (1.3) for \(\eta\) forward from data that are on \(\mathcal M_0\) to first, second and third order, and from the full datum. (The backward computation used the separate equations for \(z_r\), \(\varpi\) and \(w\); so the last line but one of the table also tests the decomposition (6.2).) Table: distance to the solution on the manifold in the norm \(\|e^{-\langle y\rangle/2}\cdot\|_{L^2}\), \(\varepsilon=0.075\).

| \(\tau\) | 0 | 4 | 8 | 12 | 20 |
|---|---|---|---|---|---|
| \(Q+f\) | 7.3e-3 | 6.3e-2 | 3.5e-1 | 1.0 | 3.4 |
| \(Q+f+\Psi_2\)-term | 1.6e-4 | 1.8e-2 | 1.1e-1 | 3.5e-1 | 1.4 |
| \(Q+f+\Psi_2,\Psi_3\)-terms | 2.1e-5 | 2.9e-3 | 1.9e-2 | 5.9e-2 | 2.7e-1 |
| full datum \(Q+f+\Psi(f)\) | 2e-17 | 7e-12 | 7e-12 | 9e-11 | 7e-10 |
| size of \(\eta\) on the manifold | 2.5e-2 | 3.6e-3 | 2.6e-4 | 5.4e-5 | 6.5e-6 |

The terms \(\Psi_2,\Psi_3,\Psi_4\) were found by solving a linear system for the three values of \(\varepsilon\). So it is partly built in that the first three distances scale at \(\tau=0\) approximately like \(\varepsilon^2\), \(\varepsilon^3\), \(\varepsilon^4\); that \(\Psi\) is quadratic is seen independently of this from \(\|\Psi(f)\|_{L^2}/\|f\|_{L^2}^2=1.83,\,1.87,\,1.89\) for \(\varepsilon=0.3,0.15,0.075\). Later the distances grow roughly like \(\tau^3\), the growth of the group on \(N_0\). The solution from the full datum follows the decaying solution. This is the behaviour that Theorem A describes: a finite-codimensional set of data, tangent to \(Y_0\), with a correction of second order.

**6.5** A run for data without symmetry was started, but it was stopped before it was finished and nothing from it is used here, so all tests in this section are for radial data only.

---

## 7. Literature

**Is the theorem already known?** I found no earlier proof of Theorem A or Theorem B for \(d=2\) (about 60 queries on arXiv, some general web searches, and zbMATH Open, Crossref and Zenodo; MathSciNet was not used). The closest results are statements about the *final* datum or about single solutions: [BW, Theorem 1′ and (3.47)], [MRS, Theorem 1.1], [RSZ, Theorems 1.4 and 1.6]; [KS, Theorem 1.3] for \(d=1\) without a manifold in the sense of Section 0.2; and manifolds of codimension one for other equations ([MMNR, Theorem 1.5], [KK, Theorem 1.3]). The text describes all of them correctly, apart from findings 2 and 3. What it claims as new (one fixed space \(X_N\) for \(z^*\) and for the initial data, a real-analytic submanifold, its exact codimension) is what it proves.

**The sentence of Bourgain and Wang.** The quotation from p. 201 is exact. That "data" means initial data is marked as a reading. The text says openly that its set of data is a graph over a subspace of finite codimension, not a subspace, that the codimension grows with \(N\), and that it need not be optimal. So the relation is described correctly; only the norm of "stays close" is missing (finding 1).

**Sentences stronger than what is proved.** Only those in finding 1. The statements on uniqueness (0.5, 8.1) name their class; codimension one, larger uniqueness classes and non-flat regular parts are listed as not proved.

**Quotations.** I compared with the sources: [BW] p. 200, 201, 209, (1.17), (1.19); [MRS] Theorems 1.1, 1.2, p. 3, 6; [KLR] p. 4, Theorem 2; [NS] p. 6; [KS] Conjecture 1.2, Theorem 1.3, abstract, p. 5 of the printed version and p. 4 of arXiv version 1; [MMRS] Section 2.7; [MMNR] Theorem 1.5; [KK] Theorem 1.3; [RSZ] Theorem 1.4; [Li] Theorem 1.1, Definition 3.1; [TK] Theorem 1.1; [MS] Theorem 1; [CT] (H4), (H7), Proposition 1.2, Lemmas 3.2, 3.3; [EG] Theorem 1.1, A1)–A5), Section 4; [Sch] Section 3; [CGNT] p. 11, Lemma 2.1, Section 2.1; [FMR] p. 3, Theorem 2, Propositions 1, 3, Lemmas 2, 4, Section 2.3, Remark 1; [YRZ] p. 18, 19, 36, 37, Table 27, Remark 3.7, Theorems 1.1, 1.2; the records of [Ano] and [Per]. All are correct.

---

## 8. What I did not check

* The numerical computations in [FMR], and the separate document with interval arithmetic on Theorem 1.1. All verdicts are conditional on Theorem 1.1, as the text says of its theorems.
* The proofs in the cited papers. [W1] and [Kw] were not consulted.
* Sections 1–4 are the part of audit A. I derived their proofs once and found no error, but I give no separate verdict on them.
* The full text of the one-dimensional note (I read its opening and the findings of its two reports).
* The author, the helpers and I are language models. Our errors need not be independent.

---

## 9. Files

The programs and logs are in `checks/stability-2d-audit-b`: `ground.py` (ground state), `radial.py` (Hankel collocation), `expC.py` (final-data problem), `anaC.py`, `highnorm.py` (rates), `tails2.py` (weighted norm), `cons.py`, `cons2.py` (identities (5.1)), `fwd2.py` (forward runs).
