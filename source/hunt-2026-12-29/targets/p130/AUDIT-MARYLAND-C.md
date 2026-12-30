*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-MARYLAND-MODEL.md`, Sections 0 and 9 to 12. The findings F1 to F9 are carried out in the published version, with two exceptions. In F9 the sentence on the order of the coupling in the article of Cong, Liu, Zhang and Zhao is left out: it relies on a description in the version of [E] before its audit, which was removed there because it could not be verified. In F8 the words "with external parameters" are left out, because Theorem A of arXiv:2605.15928v1 has none. The programs are in `checks/maryland-audit-c`. sha256 of the original report: 82198861a316d57a25ecada0f97bf180090378bae5528e09d9c60c0ad49c4cb4.*

# Audit C of `NOTE-MARYLAND-MODEL.md`: Sections 9 and 10, and Sections 0, 11, 12

Object: the audited version of `NOTE-MARYLAND-MODEL.md`, 118194 bytes, sha256 ac94fb2b273eee5f14d12255a61a187bb745e3fb6168762cc80aeb419071ed5b. Companions: [A] = `RESULT.md` (ea2064f7…), [B] = `NOTE-NLS-RANDOM-POTENTIAL.md` (3a2e1dc6…), [D] = `NOTE-GIVEN-DATUM.md` (c8d4eb30…), [E] = `NOTE-LATTICE-WITHOUT-PARAMETERS.md` (0a529255…); the hashes are those of the versions before publication.

Date of the audit: 30 December 2026.

## 1. Verdict

**The part as a whole: VALID WITH MINOR FIXES.** I found no gap and no error in the mathematics of Sections 9 and 10. The fixes are one missing convention in Section 9.1, three small changes in Section 0, and attributions in Section 12. No statement of a theorem or lemma, no exponent and no constant has to be changed.

The verdict on Theorem 3 is conditional on Sections 4–8, which are the subject of `AUDIT-MARYLAND-A.md` (Section 5) and `AUDIT-MARYLAND-B.md` (Sections 4, 6, 7, 8). I used from there (R1)–(R3), Lemmas 9–14 and (7.2)–(7.11), (8.4), (8.5). I re-checked these formulas only as far as Section 9 needs them, and found them consistent.

| Item | Verdict |
|---|---|
| Section 9.1: (9.1), (9.2), definition of \([\![\cdot]\!]\) | VALID WITH MINOR FIXES (F1) |
| Theorem D (quotation of [D], Theorem 3, and its use) | VALID |
| Section 9.2: (9.3)–(9.6), (H1)–(H4), non-resonance | VALID |
| Section 9.3: (9.7)–(9.10) | VALID |
| Lemma 15 | VALID |
| Lemma 16 (given Lemma 11) | VALID |
| Section 10.3, proof of Theorem 3 (i)–(v) (given Sections 4–8) | VALID |
| Theorem 3 (given Sections 4–8) | VALID |
| Theorem 1(b) and Theorem 2, only the point "almost periodic, in which space" | VALID |
| Section 0 | VALID WITH MINOR FIXES (F2, F3, F4) |
| Section 11 | VALID |
| Section 12 | VALID WITH MINOR FIXES (F5, F6, F9; suggestions F7, F8) |

## 2. Findings

**F1. Section 9.1, definition of \([\![F]\!]\). Minor, missing convention.** \(g_0(l)=\max_{\operatorname{supp}l}g_{0,j}\) is not defined for \(l=0\). The value is needed in (H3), where only monomials with \(l=0\) occur. In [D], Section 2.1, \(g_n(0)=1\) is stated.
*Corrected text:* "Let \(g_0(l)=\max_{\operatorname{supp}l}g_{0,j}\) for \(l\ne0\), \(g_0(0)=1\), and for a series …".

**F2. Section 0, bullet on Theorem 2. Minor, stronger than what is proved.** "The same is true for *every* \(M>0\), in particular for data of infinite \(\ell^2\)-norm" includes, by reference to the bullet on Theorem 1, "almost periodic with values in \(\ell^2(\mathbb Z^d)\)". This is false for \(M\le d\). Theorem 2 itself is correct, because it replaces \(\ell^2\) by \(c_0\).
*Corrected text:* "… the same is true for *every* \(M>0\), if for \(M\le d\) the space \(\ell^2(\mathbb Z^d)\) is replaced by the space \(c_0(\mathbb Z^d)\) of the sequences which tend to \(0\). This includes data of infinite \(\ell^2\)-norm."

**F3. Section 0, bullet on Theorem 3. Minor, wording.** "A non-degenerate quartic resonant part" suggests \(\det B\ne0\). Assumption (T) is diagonal dominance (\(|B_{jj}|\ge b_0\), \(\sum_{i\ne j}|B_{ij}|\le b_0/8\)), and the proof uses it in this form (Lemma 11, (H1)).
*Corrected text:* "… a quartic resonant part \(\frac12\sum B_{ij}|u_i|^2|u_j|^2\) with a diagonally dominant matrix \(B\) …".

**F4. Section 0, Conventions. Minor, incomplete list of what is used.** "The proof uses Theorem 3 of [D] and Section 2 of [A]." The proof of Theorem 3 in [D] uses Sections 4.1–4.4 of [B] ([D], Section 2.1, first line).
*Corrected text:* add "(the proof of Theorem 3 of [D] uses Sections 4.1–4.4 of [B])".

**F5. Section 12, "The Maryland model". Minor, attribution.** The authors who introduced and solved the model are not named, although both sources which are quoted there name them ([arXiv:1909.12336v1](https://arxiv.org/abs/1909.12336v1), p. 1; [arXiv:2502.16397v1](https://arxiv.org/abs/2502.16397v1), pp. 3–4). In addition, Bellissard–Lima–Scoppola are quoted through a withdrawn preprint.
*Corrected text:* "The model was introduced by S. Fishman, D. R. Grempel and R. E. Prange (Phys. Rev. Lett. 49 (1982), 509–512 and 833–836), and the second paper shows that it is solvable. Localisation for small \(|\varepsilon|\) is due to J. Bellissard, R. Lima and E. Scoppola (Comm. Math. Phys. 88 (1983), 465–477), and for all couplings to A. L. Figotin and L. A. Pastur (Comm. Math. Phys. 95 (1984), 401–425) and B. Simon (Ann. Physics 159 (1985), 157–183); all as quoted in arXiv:2502.16397v1, pp. 2–4."

**F6. Section 12, "The question". Minor, the regime of the older theorem.** "Small \(\varepsilon\)" hides that Theorem 1.1 of Liu–Shi–Zhang requires \(0<\varepsilon<\tilde\varepsilon(\delta)\) with \(\tilde\varepsilon(\delta)\to0\) for \(\delta\to0\); by their Remark 1.1 (2) "\(\tilde\varepsilon(\delta)\) can be \(\delta^{\frac18+}\)". Theorem 1 of the object has the opposite order: \(\varepsilon\) is fixed and the amplitude tends to 0. This is an advantage which the text does not mention. (S. Hu and Y. Sun, [arXiv:2603.09243v1](https://arxiv.org/abs/2603.09243v1), p. 4, call the dependence of the hopping on the strength of the nonlinearity a limitation of the results for the Maryland model.) On the other hand the solutions of Liu–Shi–Zhang decay exponentially in \(x\), those of Theorem 1 polynomially.
*Corrected text:* "… for the nonlinearity \(\delta|u|^{2p}u\), small \(\delta\), a set of phases of measure close to \(1\) and \(0<\varepsilon<\tilde\varepsilon(\delta)\), where \(\tilde\varepsilon(\delta)\to0\) for \(\delta\to0\), quasi-periodic solutions with \(b\) frequencies and exponential decay in \(x\) … (In Theorem 1 above \(\varepsilon\) is fixed and the amplitude is small, and the decay is polynomial.)"

**F7. Section 12. Suggestion.** Geng–Zhao can be quoted from [arXiv:2502.16397v1](https://arxiv.org/abs/2502.16397v1), p. 4, in place of the withdrawn [arXiv:2605.16624v1](https://arxiv.org/abs/2605.16624v1). One clause could say that the equation of Liu–Shi–Zhang with \(p=1\), \(\delta\ne0\) is (1.3) with \(b_x=\operatorname{sgn}\delta\) after \(q=|\delta|^{1/2}u\).

**F8. Section 12. Suggestion: related work which is not named.** None of it anticipates the theorems.
- Long times, tangent potential, \(d=1\): Wu–Zhang (Discrete Contin. Dyn. Syst. 56 (2026), 476–500, [doi 10.3934/dcds.2026114](https://doi.org/10.3934/dcds.2026114)) and Cong–Cui–Shi–Zhang (J. Math. Phys. 67 (2026), 012701, [doi 10.1063/5.0238889](https://doi.org/10.1063/5.0238889)). By its introduction, the first paper also bounds the divisors by a Wronskian of Vandermonde type. It could be named next to Liu–Shi–Zhang in the remark on Lemmas 3–5.
- Quasi-periodic solutions for other fixed quasi-periodic potentials: Geng–You–Zhao (Geom. Funct. Anal. 24 (2014), 116–158, \(d=1\)) and Shi–Wang ([arXiv:2405.17513v2](https://arxiv.org/abs/2405.17513v2); Forum Math. Sigma 14 (2026), e88, all \(d\)).
- Full-dimensional tori with external parameters and faster decay: Cong–Ding–Zhang–Zhao, [arXiv:2607.10259v1](https://arxiv.org/abs/2607.10259v1), and Dolgopyat–Fayad–Paradela, [arXiv:2605.15928v1](https://arxiv.org/abs/2605.15928v1).

**F9. Section 12, "Tori of full dimension". Minor, attribution: the closest result for a fixed potential is not named.** It is H. Cong, Z. Liu, Z. Zhang and J. Zhao, *The Existence of Full Dimensional KAM Tori for Infinite Dimensional Hamiltonian Systems Without External Parameters*, J. Stat. Phys. 193 (2026), article 132 ([doi 10.1007/s10955-026-03701-3](https://doi.org/10.1007/s10955-026-03701-3)). Abstract: "We prove that, for any fixed potential V, there are plenty of full-dimensional KAM tori in infinite-dimensional Hamiltonian systems with short-range interactions." [E], Section 7, calls it "the result which is closest to ours", and [D], Section 7, names it. Section 12 of the object refers only in general terms to [A], [B] and [D].
The paper does not contain Theorem 1 or Theorem 3. According to [E], Section 7, its coupling is at least of the order 4 in the actions, every site of a monomial occurs at least to the order 2, and the actions are \(\sim e^{-\ln^\sigma|j|}\), \(\sigma>1\). The quartic coupling of the eigenfunctions, which the hopping produces, is not of this kind. (The paper is not openly available, and I have not read it. I rely on its abstract and on the description in [E].)
*Corrected text:* add "For lattices with a fixed potential and without external parameters the closest result is due to H. Cong, Z. Liu, Z. Zhang and J. Zhao (J. Stat. Phys. 193 (2026), article 132). There the coupling is at least of the order 4 in the actions, so that a hopping term is not admitted, and the actions decay faster than every power. See Section 7 of [E], where results on infinitely many rotators are described too."

## 3. Theorem D

*Quotation.* I compared it word by word with [D], Section 2.1 and Theorem 3. It is the special case \(p_j=1\).
- \(m_*\) is absolute. The order of the quantifiers is the same: \(\Lambda,I_j,m_0,\tau_j,v^0\), then \(H_0\) and \(\theta^*\), then \(\mathbf G\).
- \(\mathbf G\) depends on \(H_0,\theta^*,\mathsf B\). The bound of its complement depends only on \(m_0\).
- \(m_{n+1}=\lceil\frac54m_n\rceil\), so the \(m_n\) depend only on \(m_0\).
- \(W^\flat_k\) is the \(W_k\) of [D], and \(g_{0,j}=\max(1,2^{-m_0}/\tau_j)=2^{-m_0}/\tau_j\).
- (c) follows from \(|\cdot|^\circ_{1/2}\le2^{-0.2m_0}\), where the supremum over \(k\) stands inside the sum over \(l\).
- The omitted parts, the estimate of \(\mathsf x^*-\theta^*\) and (e), are not used.

*Actions at given angles as parameters: allowed.* Theorem D concerns an abstract family \(H_0(\cdot\,;v)\), \(v\in\mathsf B\). It does not ask where the dependence on \(v\) comes from. For each \(v\), \(H_0(\cdot\,;v)\) is the same \(H^{(N)}\) in coordinates which depend on \(v\) and \(\theta^0\). The conclusion is used for one \(v\) at a time, at the point which belongs to this \(v\). That this point moves with \(v\) is admitted by \(\theta^*(v)\) and controlled by (H4).

*Dependence on \(N\).* \(\kappa,m_0,\tau_j,\nu_j,I_j,g_{0,j},K_1,K_2,L\) and all constants \(C_\delta\) in "\(\prec\)" do not depend on \(N\), on \(\lambda\) or on the pair \((\mathsf B,\theta^0)\). Only \(\Lambda_N\), \(E_N\), the law of \(u^{(N)}\) and the sets \(\mathbf G,\mathbf G'\) depend on \(N\).

## 4. Hypotheses (H1)–(H4), non-resonance

All recomputed.
- **(9.1), (9.2).** Correct, also for \(\alpha=0\). They use \(W_k(\alpha)^{1/2}\ge g_0(\alpha)/g_{0,k}\), \(W_k\ge1\) and \(1/s=10\ge\frac12\).
- **(9.3), (9.4).** (7.2) with \(\sigma=\frac54\), \(\delta=\frac12\) needs the norms at \(\frac54+\frac18=\frac{11}8\), and these are given by (8.4), (8.5). \(\theta^*,y^*\) are real.
- **(H1).** \(\sum_{m\ne j}|B_{jm}|/|B_{mm}|\le\frac18\); \(r_j\) gives \(\prec a_j^{1-\beta}\); \(\zeta^{(2)}_j\) gives \(\prec\tau_j^{-1}\nu_ja_j^{2\kappa}=a_j^\kappa\). The sum is \(\le\frac14\).
- **(H2).** \(I_k^{-s}W_k^\flat(l,m)g_0(l)g_0(\alpha)^s\le W(\lambda)\) for \(k\in\operatorname{supp}(l,m)\). So \([\![R_0]\!]\le CA^{20}\le A^{\kappa/20}\le2^{-m_0/2}\).
- **(H3).** \((2^{-m_0}a_k^{\kappa/2})^{1/10}\le CA^{0.06\kappa}\le A^{0.04\kappa}\le2^{-0.4m_0}\).
- **(H4).** \(\prec a_j^{2\kappa}\).
- **Non-resonance, (9.6).** \(n_l,t_l\) depend on \(A\) and the given data only, not on \(N\), \(\lambda\) or the box. This is needed for property 3 in the limit, and it holds.

## 5. Section 9.3

- *Domains.* \(\varphi_F^{\pm1}\) on \(D_{11/8}\), \(\Psi\) with values in \(|\hat y_j|\le1\), \(\varphi^1_{F_B}\) on \(D_{15/8}\). All compositions are defined.
- *The torus passes exactly through the given point.* \(\mathbf K(\mathsf x^*)=(\theta^*,0)\) and \(S(\theta^*,0)=(\theta^*,y^*)=\varphi_F^{-1}(\theta^1,y^1)\). By the group property of the flows (9.7) is an identity. The approximation \(\xi'\) of the actions enters only through the choice of the origin of \(y\). It is compensated exactly by \(y^1\).
- *Original variables.* For fixed \(\eta\) every map carries the symplectic form into the next one, so solutions go to solutions. The signs in (7.5), (7.9) are consistent with \(\mathrm i\dot u=\partial H/\partial\bar u\).
- *Bounds.* \(2^{-0.2m_0}\le2A^{\kappa/50}\) gives \(|g_k|^\flat_k\le A^{\kappa/60}\). The modulus is better, \(\prec a_k^{2\kappa}\), because \(1-\beta>2\kappa\) and \(n_*-1-\kappa>2\kappa\). Theorem 3 states exactly this difference between phase and modulus.
- *Frequencies.* \(\theta(t)-t\omega\) is bounded, so \(\omega_k\) is the mean of \(\dot\theta_k\). The errors are \(\prec a_k^{n_*-\kappa}\) from \(P_*\), \(\le\tau_k\) from \(T_4\), \(\prec a_k^{2-\beta}\) from (6.7), and \(\le Ca_k^2\) from the pairs outside \(\mathcal R_1\). So (9.10) holds. A second proof is in Section 8.2 below.

## 6. Lemmas 15 and 16, end of the proof

**Lemma 15.**
- *Compactness.* For fixed \(j\) condition 2. bounds the numbers \(\omega^{(n)}_j\), because \(\lambda_j\) is fixed. It is irrelevant that \(\sup_j|\lambda_j|\) may be infinite, since only componentwise convergence is used.
- *Uniform convergence.* \(\mathcal L_X\) is finite, because \(W_j^\flat(l)\ge(I_j/I_i)^{s/2}\) and \(I_i\to0\). This is where the weight \(W^\flat\) is needed. It gives uniform convergence of \(g_j^{(n)}\) on \(\mathbb T^{\Lambda_N}\), and hence property 4.
- *Equations.* The \(j\)-th integrated equation contains \(\lambda_j\) and an absolutely and uniformly convergent series. The limit is legitimate in each component.
- *Closed conditions.* 1., 2., 4. and 3. (with \(\ge\)) are closed. So \(\mathcal A_N\) is closed for \(N<\infty\), which gives all measurability that is used later.

**Uniqueness.** The factor \(e^{\mathrm i\lambda_jt}\) removes the unbounded linear part. \(C(X)\) is independent of \(j\) by (P). \(\sup_j|u_j-u_j'|\) is a supremum of countably many continuous functions and bounded, so Gronwall's inequality applies.

**Lemma 16.** For fixed \(\theta^0\) the bound (9.6) holds on every admissible box. The set in the integral is Borel in \((v,\theta^0)\), because \(\mathcal A_N\) is closed, so no joint measurability of \(\mathbf G'\) is needed. The density is constant on \(\mathcal U_N\), and only boxes with \(\mathsf B\times\{\theta^0\}\subset\mathcal U_N\) are counted. The bound is uniform in \(N\).

**Passage \(N\to\infty\).** \(\mathbf m(\limsup E_N)\ge\limsup\mathbf m(E_N)\) for the Borel sets \(E_N=\{u^{(N)}\in\mathcal A_N\}\). The semicontinuity which is needed is "limits of points of \(\mathcal A_{N_n}\), \(N_n\to\infty\), lie in \(\mathcal A_\infty\)". This is exactly Lemma 15. No openness of a good set is needed.

## 7. Statements (ii), (iv), (v) and "almost periodic"

- (ii) \(|l\cdot\omega|\ge t_l>0\) for every \(l\ne0\).
- (iv) The constants \(\frac{10}9\cdot\frac1{10}=\frac19\) and \(\frac\pi2\cdot\frac19=\frac\pi{18}<1\) are right. \(K\) is injective and continuous on a compact space. Density follows from Kronecker's theorem, since the product topology involves finitely many coordinates at a time.
- *Notion.* It is Bohr almost periodicity everywhere.
  - Theorem 3: for the components.
  - Theorem 1: with values in \(\ell^2(\mathbb Z^d)\), because \(\mathcal K:\mathbb T^J\to\ell^2\) is continuous for \(M>d\), and a continuous function on a compact group along \(\mathsf x+t\omega\) is almost periodic.
  - Theorem 2: with values in \(\ell^2\) for \(M>d\) and in \(c_0\) for \(M\le d\). Only the summary in Section 0 omits this (F2).

## 8. Second derivations

The most critical step of my part is that the actions of the *original* datum at fixed angles can be used as the parameters of the KAM theorem after two normal forms, i.e. (H1) and (H4). Section 8.1 proves this again without quasi-norms and without the weight \(W\). Sections 8.2 and 8.3 give second proofs of the frequency formula and of the limit \(N\to\infty\).

### 8.1 (H1) and (H4) by Gronwall's inequality

For \(f\in C^1(\mathsf B)\) let \(V_k(f)=\tau_k\sum_i\sup_{\mathsf B}|\partial_{v_i}f|=\sum_i\frac{\tau_k}{\tau_i}\sup|\partial_{\eta_i}f|\). (H4) says \(V_j(\theta^*_j)\le\frac1{16}\), and (H1) says \(V_j(\zeta_j)\le\frac14\tau_j\).

**Lemma.** *Let \(U\in\mathcal F_\ell\) be real, \(h=I\) or \(\hat I\), \(h_k^{-1}\mathsf n_{k,3/2}(U)\prec a_k^x\), \(x>0\). Let \((\theta(t),y(t))\), \(|t|\le1\), be solutions of \(\dot\theta_k=h_k^{-1}\partial_{y_k}U\), \(\dot y_k=-h_k^{-1}\partial_{\theta_k}U\) with real \(\theta\), \(|y_k(t)|\le1\), which are \(C^1\) in \(\eta\in[-1,1]^\Lambda\), and let \(V_k(\theta_k(0)),V_k(y_k(0))\le1\). Then \(V_k(\theta_k(t)-\theta_k(0)),V_k(y_k(t)-y_k(0))\prec a_k^x\).*

*Proof.* Let \(D_k(t)\) be the larger one of the two numbers to be estimated. At real points with \(|y_j|,|\eta_j|\le1\) all second derivatives of \(U\) which contain \(\partial_{\theta_k}\) or \(\partial_{y_k}\) are at most \(C\mathsf n_{k,3/2}(U)\). They vanish unless the second index \(m\) satisfies \(\{k,m\}\in\mathcal R_\ell\). For these \(m\) we have \(\tau_k/\tau_m\prec1\), and their number is \(\prec1\), by (R1), (R3). Differentiate the integrated equations with respect to \(\eta_i\), multiply by \(\frac{\tau_k}{\tau_i}=\frac{\tau_k}{\tau_m}\frac{\tau_m}{\tau_i}\), and sum over \(i\):

\[ D_k(t)\le C_\delta a_k^{x-\delta}\Bigl(2+\Bigl|\int_0^t\sup_mD_m(t')\,dt'\Bigr|\Bigr)\qquad\text{for every }\delta>0 . \]

With \(\delta=x/2\) and small \(A\) this gives \(\sup_mD_m\le1\). Insert this again. ∎

*Application.*
1. \(U=F_B\), \(h=\hat I\), \(x=1-\beta\), initial point \((\theta^0,0)\), which does not depend on \(\eta\). So \(V_k(\theta^1_k)\prec a_k^{1-\beta}\).
2. \(I_ky_k^1\) is the remainder \(\pm\int_0^1\frac{(1-t)^{K_1}}{K_1!}(\mathrm{ad}_{F_B}^{K_1+1}\mathcal J_k)\circ\varphi^{-t}_{F_B}dt\) at \((\theta^0,0)\). Its integrand has logarithmic range and the size \(\prec a_k^{n_*+3}\). By 1. and the chain rule \(V_k(I_ky_k^1)\prec a_k^{n_*+3}\), so \(V_k(y^1_k)\prec a_k^3\).
3. \(U=F\), \(h=I\), \(x=2\kappa\), initial point \((\theta^1,y^1)\). As \(1-\beta\ge4\kappa\), \(V_k(\theta_k^*),V_k(y_k^*)\prec a_k^{2\kappa}\). **This is (H4).**
4. \(r_j\) is a sum of \(\prec1\) monomials in \(u,\bar u\) of size \(\prec a_j^{2-\beta}\), and \(\partial_{v_i}\) at fixed angles costs a factor \(Ca_i^{-1}\prec a_j^{-1}\). So \(\sum_i\sup|\partial_{v_i}r_j|\prec a_j^{1-\beta}\).
5. \(\zeta_j^{(2)}=I_j^{-1}(\partial_{y_j}Z)(y^*(\eta),\eta)\). By 3. and the chain rule \(V_j(\zeta_j^{(2)})\prec I_j^{-1}\nu_jI_ja_j^{2\kappa}=\tau_ja_j^\kappa\).
6. With \(\sum_{m\ne j}|B_{jm}|/|B_{mm}|\le\frac18\) the left side of **(H1)** is at most \(\frac18+C_\delta(a_j^{1-\beta-\delta}+a_j^{\kappa-\delta})\le\frac14\).

The exponents \(1-\beta\), \(2\kappa\), \(\kappa\) are those of Section 9.2.

### 8.2 The frequency formula from (i), (iii), (P), (N) alone

Let \(u(t)=K(\mathsf x+t\omega)\) and let \(\langle\cdot\rangle\) be the mean over \(t\in[0,T]\), \(T\to\infty\). As \(\log(1+g_j)\) is bounded, and \(\frac{d}{dt}\log u_j=-\mathrm i(\lambda_j+u_j^{-1}\partial P/\partial\bar u_j)\),

\[ \omega_j=\lambda_j+\Bigl\langle\frac1{u_j}\frac{\partial P}{\partial\bar u_j}\Bigr\rangle . \]

- *Diagonal quartic part.* It gives \(\sum_iB_{ij}\langle|u_i|^2\rangle\). By (iii) this differs from \(\sum_iB_{ij}|u_i^0|^2\) by at most \(\sum_i|B_{ij}|\,a_i^c|u_i^0|^2\le Ca_j^{1+c}\).
- *Other quartic monomials.* Let \(\mathbf a\ne\mathbf a'\), \(l=\mathbf a-\mathbf a'\), \(\mathbf a'_j\ge1\), \(R\) the diameter of the support, and \(\mathsf m=u^{\mathbf a}\bar u^{\mathbf a'}/|u_j|^2\), \(|\mathsf m|\le C(1+R)^Ca_j\). The equations give \(\mathrm i\dot{\mathsf m}=(l\cdot\lambda)\mathsf m+\rho\) with \(|\rho|\le C(1+R)^Ca_j^2\). The mean of \(\dot{\mathsf m}\) is \(0\). By (N), used for \(|l|\le4\le p\), \(|\langle\mathsf m\rangle|\le|l\cdot\lambda|^{-1}\sup|\rho|\le C(1+R)^C\Omega(R)a_j^{2-\beta}\). With \(|P_{\mathbf a\mathbf a'}|\le c_0e^{-\gamma R}\) the sum over all monomials is \(\le Ca_j^{2-\beta}\).
- *Degree \(\ge5\).* At most \(Ca_j^{3/2}\).

So \(|\omega_j-\lambda_j-\sum_iB_{ij}|u_i^0|^2|\le C(a_j^{1+c}+a_j^{2-\beta}+a_j^{3/2})\), which is the second half of (ii) with a smaller \(c\). No normal form is used.

### 8.3 The limit \(N\to\infty\) with closed sets

Let \(\mathcal C_n\) be the closure in \(\operatorname{supp}\mathbf m\) (compact, metrisable) of \(\bigcup_{N\ge n}\{z:u^{(N)}(z)\in\mathcal A_N\}\). These sets decrease, and \(\mathbf m(\mathcal C_n)\ge1-CA^c\) by Lemma 16. So \(\mathbf m(\bigcap_n\mathcal C_n)\ge1-CA^c\).

Let \(z\in\bigcap_n\mathcal C_n\). There are \(N_n\to\infty\) and \(z^{(n)}\to z\) with \(u^{(N_n)}(z^{(n)})\in\mathcal A_{N_n}\). By (E) and dominated convergence \(u_j^{(N_n)}(z^{(n)})\to u_j^0(z)\) for every \(j\), and Lemma 15 gives \(u^0(z)\in\mathcal A_\infty\). So the good set even contains a compact set of measure at least \(1-CA^c\).

## 9. Attempts to break the statements

*By argument.*
- **\(\varepsilon=0\).** The sites decouple, \(g=0\), \(\omega_x=V_x+b_x|q_x^0|^2\). Theorem 1 holds trivially, and all formulas are consistent.
- **Spreading of wave packets.** Such results concern data on few sites. These form an \(\mathbf m\)-null set, since \(|z_x|^2\ge\frac12\) at all sites. Section 11, item 4, says that they are not treated.
- **Conservation laws.** Norm and energy are constant on each torus by density of the orbits. For \(M\le d\) in Theorem 2 the norm is infinite, but the vector field is locally Lipschitz in \(\ell^\infty\), so there is no conflict.
- **Exact resonance \(|l|=6\) with \(p=5\)** (\(2\lambda_1+\lambda_2-3\lambda_3=0\), coupling \(\mathrm{Re}\,u_1^2u_2\bar u_3^3\)). The reduced system has a libration zone of relative width \(a^{1/2}=a^{(p-3)/4}\), where \(2\omega_1+\omega_2-3\omega_3=0\). It belongs to the exceptional set. With one such group near every site the sum of the probabilities converges if and only if \(M>2d=\frac{4d}{p-3}\). This agrees with (1.8) for \(\varsigma=0\).
- **Tong–Li, [arXiv:2610.22072v4](https://arxiv.org/abs/2610.22072v4), Theorem 1.1** (no torus near a prescribed one, for a special multiplier). No contradiction. The equation is the quintic NLS on the circle: it has no quartic part, so (T) fails, its coupling does not decay in the mode index, so (P) fails, and it has near resonances with \(|l|=4\).

*Numerically (double precision, evidence only; files `maryland.py`, `run1.py`, `run2.py`, `run3b.py` in `checks/maryland-audit-c`).*
- Maryland model, \(d=1\), 17 sites, \(\varepsilon=0.05\): at the 7 central sites the eigenvalues agree with the explicit solution to rounding error. The off-diagonal row sums of \(B\) are at most \(0.006\).
- DNLS, 15 sites, \(M=5\), \(A=0.4,0.1,0.02\), time 1500, 6 random data each. At the sites with \(a_j<0.02\): \(\max_t||u_j|^2/|u_j(0)|^2-1|\approx a_j^{0.5\ldots2.1}\), and \(|\omega_j-\lambda_j-\sum B_{ij}|u_i(0)|^2|\approx a_j^{1.6\ldots3.3}\). This is consistent with (ii), (iii) and Theorem 1(d).
- In the same runs the lower bound \(\frac14\) of Theorem 1(c) is missed at one site: \(\min|q_x|^2/a_x=0.243\) at \(x=1\), where \(a_0/a_1=2^5\). This is no contradiction: Theorem 1 requires \(\varepsilon\le\varepsilon_0(M)\), and \(0.05\) is evidently too large for \(M=5\).
- Jacobian of the measured frequencies with respect to \(|u_i(0)|^2\) at fixed angles, 7 sites: its difference to \(B\) has row sums \(\approx a_j^{0.85\ldots3.3}\). This supports (H1).
- The exact resonance above: the librating fraction of the data is about \(5.5\,a^{1/2}\) for \(a=10^{-2},\dots,10^{-6}\).

I found no counterexample to any statement of the part.

## 10. Literature

*Quotations in Sections 0 and 12.* I opened every arXiv paper which is cited there. All quotations are exact and at the stated place.
- [arXiv:2502.16397v1](https://arxiv.org/abs/2502.16397v1) (Liu, Shi, Zhang, 23 February 2025; the only version).
  - Remark 1.1 (3), p. 3: exact.
  - Theorem 1.1, p. 3: described correctly up to F6.
  - Theorem 2.4 (p. 10), (2.16) (p. 14), Remark 2.4 (2) (p. 18): as described. The Wronskian of the cotangents reduces to a Vandermonde determinant.
  - The differences claimed for Lemmas 3–5 are correct. The paper bounds combinations of cotangents for finite, \(\delta\)-dependent ranges, passes to the eigenvalues by \(|\mu_j-V_j|\le2d\varepsilon\), and does not use \(\sum l_i=0\).
- [arXiv:1909.12336v1](https://arxiv.org/abs/1909.12336v1), p. 1: exact.
- [arXiv:2605.16624v1](https://arxiv.org/abs/2605.16624v1): Theorem 1.1 and p. 2 as described. Version 2 is a withdrawal, and the quoted words are in its comment.
- [arXiv:2612.26818v1](https://arxiv.org/abs/2612.26818v1), pp. 2–3: exact. The journal data of Cong–Sun–Zhang–Zhao (J. Differential Equations 490 (2027), 114957) are confirmed by Crossref.
- [arXiv:1007.1912v1](https://arxiv.org/abs/1007.1912v1) and [arXiv:1207.5881v1](https://arxiv.org/abs/1207.5881v1), Theorem 4.1: described correctly. An index slip in Definition 3.1 of the latter is silently repaired in the object.

*Is Theorem 1 known in any case?* I found no case except the trivial one \(\varepsilon=0\).
- For the nonlinear Maryland model I found quasi-periodic solutions (Geng–Zhao, \(d=1\); Liu–Shi–Zhang, all \(d\)) and results for long finite times. Wu–Zhang write in June 2026 that Geng–Zhao and Liu–Shi–Zhang "focused on solutions with only a finite number of frequencies in time" (introduction, open page of the journal).
- I found no almost periodic solutions and no tori of full dimension for a lattice NLS with hopping and a fixed quasi-periodic, limit-periodic or Maryland potential. The closest result, for a fixed potential without hopping, is the one in F9.
- The question of Remark 1.1 (3) appears to be open before this text.

*Search, up to 30 December 2026.*
- arXiv API: about 85 queries by subject and by author, many of them sorted by date.
- Crossref: 13 queries. OpenAlex: about 20 queries, among them the lists of the papers which cite Geng–Zhao (13 titles) and Liu–Shi–Zhang (6 titles). Two general web searches.
- Hexagon: the complete monthly title lists from September to December 2026 (14262 titles), searched with regular expressions. The search page of Hexagon was not used, because its robots.txt disallows it. (One request was sent before I had read that file.)

*Is any sentence in Sections 0, 11, 12 stronger than what is proved?* Only F2, and in wording F3. The seven items of Section 11 are correct. In particular the holomorphic extension in item 7 follows from (iii) for \(|\mathrm{Im}\,t|\le(2\sup_j|\omega_j|)^{-1}\), and item 2 is right that (T) fails at a resonant pair, where \(B_{12}=b\) and \(B_{11}=b/2\).

## 11. What was not checked

- Sections 1–8, except for the formulas which Sections 9 and 10 use.
- The proofs of Theorem 3 of [D] and of Lemma 4.4(b) of [B] are not part of the object. I read both proofs, recomputed the exponents, and found no error. This is not a full audit of [D] and [B].
- Not read in the original (only quotations, abstracts or bibliographic data): Fishman–Grempel–Prange, Bellissard–Lima–Scoppola, Figotin–Pastur, Simon, Pöschel, Geng–Zhao, Geng–You–Zhao, Cong–Sun–Zhang–Zhao, Cong–Cui–Shi–Zhang, Cong–Liu–Zhang–Zhao. Of Wu–Zhang, Shi–Wang and Hu–Sun I read only the introduction with the main theorem.
