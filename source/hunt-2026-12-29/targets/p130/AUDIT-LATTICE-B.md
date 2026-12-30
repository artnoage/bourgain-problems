*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-LATTICE-WITHOUT-PARAMETERS.md`, Sections 3 and 4.1. The finding F1 and the optional clarifications O1 to O4 are carried out in the published version. The programs are in `checks/lattice-audit-b`. sha256 of the original report: 1d3862fbcf76fca6e035a3246fd65a0f10bf73e38be60c1ee661babe74497b9b.*

# Audit B of `NOTE-LATTICE-WITHOUT-PARAMETERS.md`: Section 3 and Section 4.1

**Object.** The audited version of `NOTE-LATTICE-WITHOUT-PARAMETERS.md`, "Lattice systems without random parameters: tori of full dimension through most initial data of polynomial decay, and the critical power", 30 December 2026, 69229 bytes, sha256 `0a529255305656983dbcd6d4c07400460bae88bc4eee06729b20b13577f0c18c` (verified).

**Companions used.** [A] is `RESULT.md` (sha256 of the version which I read: `ea2064f7…`) with `CORRECTIONS.md` (`117a5de9…`), [B] is `NOTE-NLS-RANDOM-POTENTIAL.md` (`3a2e1dc6…`) with its author's list of corrections (`5ed4e88b…`), which are made in the public version, [D] is `NOTE-GIVEN-DATUM.md` (`c8d4eb30…`, the version before its audit).

**My part.** Section 3 (scales, coordinates, Lemmas 1, 2, 3, first exclusion of parameters, quotations from [A] and [D], application of Theorem 3 of [D], torus through the given point) and Section 4.1. I have not seen the report of the other auditor.

---

## 1. Result

**I found no error and no gap.** Section 3 and Section 4.1 prove what they claim, with the exponents they state. One hypothesis ("\(\varepsilon\) small") is missing in the statement of Lemma 3 (finding F1). This is a matter of a few words and has no consequence for any other statement. Four further remarks (O1 to O4) are optional clarifications.

| Item | Verdict |
|---|---|
| Section 3.1, scales, (3.1)–(3.3) | VALID |
| Section 3.2, coordinates, (3.4), (3.5), \(H_*=N_0+P_*\), the given point | VALID |
| Section 3.3, constants and boxes, (3.6)–(3.9) | VALID |
| Lemma 1 (a), (b) | VALID |
| Section 3.5, first exclusion of parameters, \(\mathbb P(v\notin\mathcal G_N^1)\le C\varepsilon\) | VALID |
| Lemma 2 | VALID |
| Lemma 3 | VALID WITH MINOR FIXES (F1) |
| Section 3.7, quotations (3.12), (3.13) from [A]; estimates (3.14)–(3.16) | VALID |
| Section 3.8, Theorem D as a quotation of Theorem 3 of [D] | VALID |
| Section 3.9, verification of (H1)–(H4), (3.17)–(3.20) | VALID |
| Section 3.10, torus through the given point, (3.21)–(3.23) | VALID |
| Section 4.1, the limit \(N\to\infty\) | VALID |
| **My part as a whole** | **VALID WITH MINOR FIXES** (only F1) |

What the verdict means: I derived every formula of my part from the definitions of the text, from Lemmas 1, 2 of [A] and from Theorem 3 of [D]. For the step I consider most critical (normal form, derivatives with respect to \(v\), hypotheses (H1)–(H4)) I give in Section 4 a second proof, which uses neither the quasi-norms of Section 3.4 nor the lemmas of [A], and which gives the same exponents.

---

## 2. Findings

### F1. Lemma 3: the hypothesis "\(\varepsilon\) small" is missing (minor)

*Place.* Section 3.6, first sentence of Lemma 3.

*What is wrong.* The lemma is stated for every box \(B_0\subset\mathcal G_N^1\). Its proof uses the bound of \(P_*\) in Lemma 1(a), which is stated and proved only for small \(\varepsilon\) (convergence of the binomial series, \(2\varepsilon^se^{2s}\le\frac12\)). The same silent assumption is used in Section 3.10, where \((C\varepsilon^{\kappa/50})^{1/s}\le1\) is needed for \(|\hat b_k(\theta)|\le1\).

*Seriousness.* None for the theorems: Theorem 2 is claimed only for \(\varepsilon\le\varepsilon_0\).

*Corrected text.* "**Lemma 3.** *Let \(\varepsilon\) be small, and let \(B_0\subset\mathcal G_N^1\). There are …*" And, for example at the end of Section 3.3: "From now on \(\varepsilon\) is small in the sense explained at the beginning of this section."

### Optional clarifications (nothing is wrong)

* **O1 (Sections 3.4 and 3.6).** \(\gamma_*\) and \(L'\) can be given: the terms of \(T''\) have orders up to \(K(K+1)+1\), so \(\gamma_*=(K^2+K+1)\kappa/4\) and \(L'=(K^2+K+1)L_1\).
* **O2 (Section 3.10, first paragraph).** The domain of \(\varphi_F^1\) is not mentioned. Add: "For real \(\theta\) the point \(S\circ\mathbf K(\theta)\) is real and, by the estimate below, its \(y\)-components have modulus at most \(1\). So it lies in \(D_{11/8}\), where \(\varphi_F^1\) is defined by (3.13)."
* **O3 (Section 3.1, last sentence).** "will be of the order \(\nu_j/\underline\xi_j\)" should be "will be at most of the order \(\nu_j/\underline\xi_j\)". Only an upper bound is proved and used, and \(\Delta_j\) can be much larger than \(\underline\xi_j\).
* **O4 (notation).** \(n_j\) is the number of the parts of an edge in Section 3.3, but the exponent \(a_j+a_j'\) in the proof of Lemma 1(a). This could be added to the list of double meanings in the "Conventions".

---

## 3. Line-by-line check

### 3.1 Order of the scales and constants

The constants are chosen in the order

\[ \kappa,\varsigma\ \to\ K\ \text{by (3.6)}\ \to\ L=KL_1\ \to\ \beta_1\ \to\ (\text{per site: }e_j,\mu_j,\nu_j,I_j\to n_j,\tau_j);\qquad\varepsilon\to m_0\to g_{0,j};\qquad\varepsilon_0\ \text{last}. \]

There is no circle. \(\beta_1\) depends only on \(L\) (and \(s=\frac1{10}\)). The constants \(C\) of (3.8) and of Lemmas 1 to 3 depend on \(\beta_1,K,L_1,G,d,b_*\), and \(\varepsilon_0\) is chosen after them and after the absolute constants \(c_1\) of [A] and \(m_*\) of [D]. \(e_j,\mu_j,\nu_j,I_j,\tau_j,n_j,g_{0,j}\) depend on the given intervals (of all sites of \(J\)), on \(|b_j|\) and \(\varepsilon\). None of them depends on \(N\), \(V\), \(v\), \(\theta^0\), nor on the signs of the \(b_j\). The independence of \(N\) is needed in Section 4.1 (the unit \(I_j\) and the weight \(W^\flat_j(l)\) must be the same for all \(N\)), and it holds.

*(3.1).* By (1.3) each ratio \(\varrho_j=\overline\xi_j^{\,r+1}/\underline\xi_j^{\,2+\varsigma}\) is at most \(\varepsilon^{1/(1/2-\kappa)}\le\varepsilon^2\), since \(1/(\frac12-\kappa)\ge2\). From \(\overline\xi_j^{\,r+1}\le\underline\xi_j^{\,2+\varsigma}\le\overline\xi_j^{\,2+\varsigma}\) and \(r+1>2+\varsigma\) we get \(\overline\xi_j\le1\). Then \(e_j=\varrho_j\underline\xi_j^{\,\varsigma}\) gives \(e_j\le\varepsilon^2\), \(e_j\le\underline\xi_j^{\,\varsigma}\), \(\sum e_j^{1/2-\kappa}\le\varepsilon\), and \(\frac{1-\kappa}2=(\frac12-\kappa)+\frac\kappa2\) gives \(\sum\mu_j\le\varepsilon\).

*(3.2).* The triangle inequality gives the ratio \(2^{|i-j|}\) for \(\overline\xi,\underline\xi\). The exponents of \(2\) for \(e,\mu,\nu,I\) are \(r+3\), \((r+3)\frac{1-\kappa}2\), \((r+3)\frac{1-\kappa}2+1\), \((r+3)(\frac12-\frac\kappa4)+1\), all at most \(r+3\). So \(G=2^{r+3}\) is sufficient.

*(3.3).* \(\nu_j^2=e_j^{1-\kappa}\underline\xi_j^{\,2}\), hence \(e_j^\kappa\nu_j^2=e_j\underline\xi_j^{\,2}=\overline\xi_j^{\,r+1}\), and \(\nu_j=e_j^{-\kappa/4}I_j\) gives \(e_j^{3\kappa/4}\nu_jI_j\). Correct. An independent confirmation of the exponent \(3\kappa/4\) by two explicitly integrable systems is in Section 5, item 1.

*(3.7).* \(\nu_j=\mu_j\underline\xi_j\le\underline\xi_j\) and \(\beta_1\le\frac12\) give \(\frac12|b_j|\Delta_j\ge\beta_1\nu_j\). If \(n_j=1\), then \(\tau_j=\frac12|b_j|\Delta_j\) is both \(\ge\) and \(\le\beta_1\nu_j\). If \(n_j\ge2\), minimality gives \(\tau_jn_j/(n_j-1)>\beta_1\nu_j\), so \(\tau_j>\frac12\beta_1\nu_j\).

*(3.8).* \(\tau_j\le\nu_j\le\varepsilon\le\varepsilon^{\kappa/10}\le2^{-m_0}\) gives \(g_{0,j}\ge1\). \(2^{-m_0}\le2\varepsilon^{\kappa/10}\) and (3.7) give \(g_{0,j}\le(4/\beta_1)\varepsilon^{\kappa/10}\nu_j^{-1}\) and the quotient \(\le2\nu_j/\nu_i\).

### 3.2 Coordinates which depend on \(v\)

*Equations.* With \(q=\mathcal J^{1/2}e^{-\mathrm i\theta}\) one has \(\partial H/\partial\bar q=(\mathcal J^{1/2}H_{\mathcal J}-\frac{\mathrm i}2\mathcal J^{-1/2}H_\theta)e^{-\mathrm i\theta}\), so \(\dot\theta=H_{\mathcal J}\), \(\dot{\mathcal J}=-H_\theta\). With \(\mathcal J_j=\xi_j+I_jy_j\) this is (3.5). The expansion of \(\frac12b_j\mathcal J_j^2\) gives \(v_jI_jy_j\) because \(v_j=b_j\xi_j\). The omitted constant \(\sum_j(V_j\xi_j+\frac12b_j\xi_j^2)\) depends on \(v\) only. I also checked (3.5) and the constant numerically, for \(b_j\) of both signs.

*Canonical at fixed \(v\).* At fixed \(v\) we have \(d\mathcal J_j=I_jdy_j\), so \(\sum d\mathcal J_j\wedge d\theta_j=\sum I_jdy_j\wedge d\theta_j\). \(v\) is a label of a family of coordinate systems and has no dynamics. All transformations (\(\varphi_F^{\pm1}\), \(S\)) are made at fixed \(v\). So no term with \(\partial_v\) can occur in the equations, in the Lie transformation or in (3.21).

*Where derivatives with respect to \(v\) are needed.* Only in (H1), in (H4), and in the norm \(\|\cdot\|_0\) of (H2), (H3). The objects which depend on \(v\) are: the frequencies \(V_j+v_j\) (exactly linear), the amplitudes \((\xi_j+I_jy_j)^{1/2}\), the divisors in \(F^{(p)}\), hence \(F,Z,T',T''\) and \(\varphi_F^{\pm1}\), the point \((\theta^*,y^*)\), the shift \(S\), and \(\zeta_j\). I followed each of them. All are expanded in the same variables \(\eta\), whose monomials are weighted like those of \(\theta,y\), with \(\sigma\ge1\) up to the last step, and (3.15) is applied only at the end. In particular \(\zeta_j=I_j^{-1}(\partial_{y_j}Z)(y^*(\eta),\eta)\) contains the dependence of \(y^*\) on \(v\), and (H4) contains the dependence of \(\varphi_F^{-1}\) on \(v\). \(I_j,\tau_j,g_{0,j}\) are constant on the whole box \(\mathcal Q_N\). No derivative is forgotten.

*"Most \(v\)" is "most points".* \(v=b\xi\) is a bijection between the box of the \(\xi\) and \(\mathcal Q_N\), and the law of \(v\) is the image of the law of \(\xi\). For a single good \(v\), the torus of the system written in the \(v\)-coordinates is a torus of the \(v\)-independent system \(H^{(N)}\) through the point with the actions \(v_j/b_j\) and the angles \(\theta^0\). No statement about two values of \(v\) at the same time is needed. So the idea of the paper is correct, and it is exact (there is no Fubini argument and no estimate of a union of tori in it).

### 3.3 Lemmas 1, 2, 3 and the first exclusion

**Lemma 1(a).** The twist term gives \(I_k^{-s}(\frac12b_*I_k^2)^se^{4s}\le CI_k^s=C(\nu_ke_k^{\kappa/4})^s\). For the coupling only \(P_x\) with \(|x-k|\le R\) matter. A monomial of degree \(|n|\in[2r+2,D]\) has the factor \(\prod_j(\xi_j^0)^{n_j/2}\le(2^{2R}\overline\xi_k)^{|n|/2}\le C\overline\xi_k^{\,r+1}\) (here \(\overline\xi_k\le1\) is used), and this is \(Ce_k^{3\kappa/4}\nu_kI_k\). The coefficients of \(X_j\) are at most \(\beta_1\nu_j/\underline\xi_j\) and \(I_j/\underline\xi_j\), both \(\le\mu_j\le\varepsilon\). So the weighted \(s\)-sum of \(X_j\) is at most \(2\varepsilon^se^{2s}\le\frac12\) for small \(\varepsilon\), and the binomial series is bounded. The numbers of monomials and of \(x\) are bounded. \(|l|\le D\) and \(\operatorname{diam}\le2R\) give the range \(L_1\). The estimate holds with \(\sigma=2\) for all three groups of variables.

**Lemma 1(b).** The coefficient \(\mathrm i(l_km_k'-m_kl_k')\) is correct and is at most \(|\lambda||\mu|\). \(n\le\frac4\delta e^{s\delta n}\) holds because \(e^x\ge ex\) and \(4es>1\). Since \(|\lambda+\mu|\le|\lambda|+|\mu|\) and \(\sigma-\delta\ge0\), the weights are treated correctly. If \(i\in\operatorname{supp}\lambda\), the sum over \(\mu\ni k\) with the factor \(I_k^{-s}\) of the bracket is \(N_{k,\sigma}(G)\), the sum over \(\lambda\ni i\) with \(I_i^{-s}\) is \(N_{i,\sigma}(F)\), and \(|k-i|\le\ell\). The other case is symmetric. The ranges add because both supports contain \(k\).

**First exclusion.** If (3.10) fails for \(l\) at the centre of the box of \(v\), then \(|l\cdot(V+v)|\le(1+L\beta_1)\nu(l)\le2\nu(l)\). For fixed \(v_i\), \(i\ne j\), this is an interval for \(v_j\) of length at most \(4\nu_j/|l_j|\). The mean value of \(\rho_j\) is \(1/\Delta_j\), so (1.4) gives \(\rho_j\le e^{C_2}/\Delta_j\), and the density of \(v_j\) is at most \(e^{C_2}/(|b_j|\Delta_j)\le e^{C_2}/\underline\xi_j\). Every \(l\) is counted at a site \(j\) with \(\nu(l)=\nu_j\), and the number of \(l\) per site is bounded in terms of \(d,L\). The sum is \(C\sum_j\mu_j\le C\varepsilon\), uniformly in \(N\) and \(V\). As the \(v_j\) are independent variables, no \(l\ne0\) gives \(l\cdot(V+v)\equiv\text{const}\). So arbitrary \(V\) (all equal, or \(V_j=-b_j\xi_j\) for some \(\xi\) in the box) only shifts the excluded intervals.

**Lemma 2.** For \(j\in\operatorname{supp}l\): \(\tau_j\le\beta_1\nu_j\le\beta_1\nu(l)\le\beta_1|l\cdot(V+v^0)|\). The condition (3.10) is available because \(Y\in\mathcal F_L\). The weighted \(s\)-sum of \(X\) is at most \(L\beta_1^se^{2s}\le\frac12\), so that of \(1/(1+X)\) is at most \(2\). The supports do not change, because \(X\) contains only \(\eta_j\) with \(j\in\operatorname{supp}l\). For \(k\in\operatorname{supp}\lambda\), \(j\in\operatorname{supp}l\) we have \(\nu_k\le G^L\nu_j\). The solution is real for real \(Y\), since \(\mathrm il\cdot(V+v)\) changes into its conjugate under \(l\mapsto-l\).

**Lemma 3.** The algebra is transparent with one formal variable \(t\). Let \(F_t=\sum_{p\le K}t^pF^{(p)}\), \(H_t=N_0+tP_*\). In \(\sum_n\frac1{n!}\mathrm{ad}_{F_t}^nH_t\) the coefficient of \(t^p\), \(1\le p\le K\), is \(Y^{(p)}+\mathrm{ad}_{F^{(p)}}N_0=Z^{(p)}\), and only \(n\le p\) contribute, so the truncation at \(n=K\) loses nothing. \(T'\) has orders \(K<p\le K^2+1\), \(T''\) has orders from \(K+1\) to \(K(K+1)+1\). \(N_0\) enters the estimates only through \(\mathrm{ad}_{F^{(p)}}N_0=Z^{(p)}-Y^{(p)}\), so \(V\) enters no estimate. Lemma 2 is used only for ranges \(pL_1\le KL_1=L\). The number of brackets, hence the loss in \(\sigma\), is bounded in terms of \(K\). The induction for the families \(\nu e^{p\kappa/4}\) and \(e^{p\kappa/4}\) is correct. The only defect is F1.

### 3.4 Quotations from [A]

* **(3.12)** is [A], Lemma 1, (2.7). The hypothesis there is \(c_su_k\le\frac{s\delta}4\). Here \(u_k=c_1\delta\) with the constant \(c_1\) of [A], Lemma 2, for which \(16c_1c_s\le\frac s8\), i.e. \(c_su_k\le\frac{s\delta}{128}\). \(\mu=0\) is excluded only for \([\cdot]_W\), as in [A]. The definition of a weight generated by two functions is the same.
* **(3.13)** is [A], Lemma 2, (2.9) and the first half of (2.10), with the same hypothesis \(\sup_k\langle F\rangle_{W,k,\sigma+\delta}\le c_1\delta^2\), the same domains and the same statement on real points.
* \(I_j\le1\) is a standing assumption of [A], Section 2. It holds, since \(I_j\le\nu_j\le\varepsilon\).
* The convention on series in \(t\) (sum over the powers of \(t\); \(|\int_0^1\psi t^n|\le1\)) is that of [A], Section 2.3. It is used for \(\int_0^1\frac{(1-t)^K}{K!}T''\circ\varphi_F^t\,dt\), correctly.
* Corrections of [A] (`CORRECTIONS.md`): item 14 (insert the parameter values before the lemma is used with another weight) concerns the analogue of Section 3.10, and it is respected there. Item 16 concerns Lemma 4 of [A], which is not used. No other item touches Section 2 of [A].

*(3.14)–(3.16).* \(W_k(\lambda)\le G^{sL'}(2G^{L'})^2\) and \(W(\lambda)=I_k^{-s}g_{0,k}^2W_k(\lambda)\) for \(k\in\operatorname{supp}\lambda\) give (3.14). \(\tau_i^{-1}=2^{m_0}g_{0,i}\) gives (3.15). \(W_k(\alpha)^{1/2}\ge\max_{\operatorname{supp}\alpha\cup\{k\}}g_{0,j}/g_{0,k}\) and \(g_{0,k}\ge1\) (for \(\alpha=0\)) give (3.16); the power \(W_k^{s/2}\) which appears is at most \(W_k\), since \(W_k\ge1\).

### 3.5 Theorem D against Theorem 3 of [D]

| | [D], Theorem 3 | Theorem D | |
|---|---|---|---|
| \(p_j\) | any \(p_j\ge1\) | \(p_j=1\) | allowed |
| \(g_{0,j}\) | \(\max(1,2^{-m_0}/\tau_j)\) | \(2^{-m_0}/\tau_j\) | equal, as \(\tau_j\le2^{-m_0}\) |
| \([\![\cdot]\!]_{0,1}\) | (2.2), weight \(\max(I_k/I_j)^{s/2}\) | the same, called \(W^\flat\) | identical |
| \(m_0,\tau_j,v^0,H_0,\theta^*\), (H1)–(H4) | | | identical |
| (a), (b), (d) | | | identical; \(m_{n+1}=\lceil\frac54m_n\rceil\) depends only on \(m_0\) |
| (c) | \(\sum_l\sup_k\) | \(\sup_k\sum_l\) | the quotation is weaker, as the text says |
| \(\lvert\mathsf x^*-\theta^*\rvert\), (e) | stated | not quoted | not needed in my part |

*Is anything needed there and not satisfied here?* No. \(\Lambda\) is finite, \(H_0\) is real, its coefficients are power series in \(\eta\) which converge beyond \(B_0\), hence \(C^1(B_0)\), \(R_0\) has no constant term, and \(m_0\ge m_*\) for small \(\varepsilon\). [D] assumes nothing about a lattice, about \(\mathsf e_j\) (here \(V_j\)) or about signs. The probability in [D] refers to the uniform law on \(B_0\), and Section 3.9 supplies the factor \(\le2\). To exclude a hidden hypothesis I read the complete proof of Theorem 3 in [D] (Sections 2.1–2.6) and the proofs of the facts used there ([B], Sections 4.1–4.4). They are consistent, and all constants are independent of \(\Lambda,I,\tau,\mathsf e\). In particular the small divisor estimate ([B], Lemma 4.4(b)) needs only the row sums \(\sum_i|\partial_{v_i}(\omega_j-v_j)|\le\frac12\), which is what (H1) provides: along the direction \((\operatorname{sgn}l_j)_j\) the derivative of \(l\cdot\omega\) is at least \(\frac12|l|\), and the flux through the faces gives the probability \(\le2\chi/\min_{\operatorname{supp}l}b_{n,j}\) in every dimension.

### 3.6 Application of Theorem D

*(3.17).* \(\langle F\rangle_{W,k,3/2}\le Ce_k^{\kappa s/4}\) by (3.14), and (3.13) with \(\sigma=\frac{11}8\), \(\delta=\frac18\), \(t=\pm1\). The constant \(\theta^0\) is real, so inserting it does not increase the quasi-norms. \(\theta^*,y^*\) are real, since \(F\) is real.

*(3.18).* \(\frac54+\frac14\cdot\frac12=\frac{11}8\) in (3.12), \(\frac{11}8+\frac18=\frac32\) in (3.13). By (3.14) and \(g_{0,k}^2\le C\nu_k^{-2}\), \(\nu_k^s\le1\), the sum is at most \(C\sum_k\nu_k^{-2}e_k^{(K+1)\kappa/40}\). As \(\underline\xi_k\ge e_k^{1/\varsigma}\), \(\nu_k^{-2}=e_k^{-(1-\kappa)}\underline\xi_k^{-2}\le e_k^{-1-2/\varsigma}\), and by (3.6) the total exponent is at least \(11\). \(\sum_ke_k^{11}\le\varepsilon^{2(10.5+\kappa)}\sum_ke_k^{1/2-\kappa}\le\varepsilon^{22}\). So \(C\varepsilon^{20}\) is correct. This is the only place where a sum over all sites enters the hypotheses of Theorem D.

*Structure of \(H_0\).* \(Z\) has only \(l=0\), so \(Z\circ S=Z(y+y^*(\eta),\eta)\). Its parts of degree \(0,1,\ge2\) in \(y\) are a function of \(\eta\), \(\sum_j\zeta_jI_jy_j\) and \((Z\circ S)_{\ge2}\). \(N_0\circ S-N_0\) is a function of \(\eta\).

*(H1).* (3.12) with \(\sigma=\delta=1\) and \(m_j^s\le Ce^{s|\lambda|/4}\) give (3.19). Then \(\sum_i\sup|\partial_{v_i}\zeta_j|\le2^{m_0}\cdot4g_{0,j}\cdot C\nu_je_j^{\kappa/4}=C\nu_je_j^{\kappa/4}/\tau_j\le(2C/\beta_1)e_j^{\kappa/4}\le C\varepsilon^{\kappa/2}\). Correct, including the factor \(1/\tau_j\).

*(H2).* For \(k\in\operatorname{supp}(l,m)\): \(I_k^{-s}W_k^\flat(l,m)=\max_j(I_kI_j)^{-s/2}\le\max_jI_j^{-s}\). As all \(g_{0,j}\ge1\), \(g_0(l)g_0(\alpha)^s\le\max g_{0,j}^2\). So \([\![G]\!]\le C[G]_{W,5/4}\), and \(C\varepsilon^{20}\le\varepsilon^{\kappa/20}\le2^{-m_0/2}\).

*(H3).* \((Z\circ S)_{\ge2}\) has only \(l=0\), so \([\![\cdot]\!]\) is a supremum over \(k\) and no sum over sites occurs. This is essential, because this term is only of the size \(\varepsilon^{0.06\kappa}\). The argument "\(k\in\operatorname{supp}m\) forces \(k\in\operatorname{supp}\mu\)" is correct since \(S\) does not mix sites. The powers are \((g_{0,k}\nu_ke_k^{\kappa/4})^s\le C(\varepsilon^{\kappa/10}\varepsilon^{\kappa/2})^{1/10}=C\varepsilon^{0.06\kappa}\) against \(2^{-0.4m_0}\ge\varepsilon^{0.04\kappa}\). Correct.

*(H4).* \(\tau_j2^{m_0}=1/g_{0,j}\) cancels the factor \(g_{0,j}\) of (3.16), and \(\theta_j^0\) is constant. The result is \(Ce_j^{\kappa/4}\le C\varepsilon^{\kappa/2}\). Correct.

*Law of \(v\) in the small boxes.* The conditional law is a product. Its density with respect to the uniform law is at most \(\prod_j\sup\rho_j/\inf\rho_j\le\prod_je^{C_2\mu_j}\le e^{C_2\varepsilon}\le2\), for any number of sites, because \(2\tau_j/|b_j|\le\nu_j\) and \(\nu_j/\Delta_j\le\mu_j\).

*Non-resonance and (3.20).* The \(n_l\) can be chosen by an enumeration of \(\mathbb Z^J_{\rm fin}\setminus\{0\}\), since \(m_n\to\infty\) depends only on \(m_0\) and \(\tau_j>0\) does not depend on \(N\). So \(t_l>0\) is independent of \(N\) and \(v\). \(C\varepsilon+4\varepsilon^{0.007\kappa}+2\varepsilon\le C\varepsilon^{0.005\kappa}\).

### 3.7 The torus through the given point

*(3.21).* \(S(\mathbf K(\mathsf x^{(N)}))=S(\theta^*,0)=(\theta^*,y^*)=\varphi_F^{-1}(\theta^0,0)\), and \(\varphi_F^1\) of it is \((\theta^0,0)\). At fixed \(v\) both maps preserve \(\sum I_kdy_k\wedge d\theta_k\), and \(H_0=H_*\circ\varphi_F^1\circ S\) up to a function of \(v\). So solutions are mapped to solutions.

*Bounds.* \(|z_k|^s\le2^{-0.26m_0}\), \(|y_k^*|^s\le C\varepsilon^{\kappa/20}\), \(2^{-0.2m_0}\le2\varepsilon^{\kappa/50}\). The substitution with \(W^\flat\) (generated by \(I_j^{-s/2}\) and \(1\)) and \(\sigma=\delta=\frac12\) needs quasi-norms \(\le\frac12c_1\), which is true for small \(\varepsilon\). Then \(\hat a_k=\mathsf a_k+a_k\circ(\dots)\), \(\hat b_k=z_k+y_k^*+\mathsf b_k+b_k\circ(\dots)\).

*Original variables.* \(1+g_k=(1+I_k\hat b_k/\xi_k)^{1/2}e^{-\mathrm i\hat a_k}\). \(|\cdot|_k^\flat\) is submultiplicative since \(W_k^\flat(l+l')\le W_k^\flat(l)W_k^\flat(l')\). \(|\hat b_k(\theta)|\le(C\varepsilon^{\kappa/50})^{10}\le1\) for small \(\varepsilon\), hence \(\bigl||K_k|^2-\xi_k\bigr|=I_k|\hat b_k|\le I_k\le\nu_k=\mu_k\underline\xi_k\). \(|\omega_k-V_k-v_k|\le3\cdot2^{-5m_0}+C\nu_k\le1\).

### 3.8 The limit

\(\{\xi:v|_N\in\mathcal G_N\}\) is a Borel cylinder set, because \(\mathcal G_N\) is a finite union of Borel sets on which \(\omega^{(N)}\) is Borel. \(\mathbb P(\limsup A_N)\ge\limsup\mathbb P(A_N)\) is correct for a finite measure. For fixed \(\xi\) the diagonal argument runs over the countable set of the \((j,l)\) and the \(j\). \(g^{(N)}_{j,l}\) and \(\omega_j^{(N)}\) are bounded for fixed \(j\) by (3.22), and \(\mathbb T\) is compact. The weight \(W_j^\flat(l)\) does not depend on \(N\), so Fatou's lemma gives (4.1). \(\mathcal L_X\) is finite: \(W_j^\flat(l)\le X\) confines \(\operatorname{supp}l\) to the finite set \(\{i:I_i\ge X^{-2/s}I_j\}\), and \(e^{s|l|/4}\le X\) bounds \(|l|\). For \(l\notin\mathcal L_X\) one has \(e^{s|l|/4}\le X^{-1}W_j^\flat(l)e^{s|l|/2}\), which is the tail estimate. Uniform convergence on \(\mathbb T^J\) and continuity in the product topology follow. The limit is taken along a subsequence which may depend on \(\xi\). This is harmless, because only the existence of the torus for each \(\xi\in\mathcal G\) is claimed.

---

## 4. Second derivation of the critical step

*The critical step* is that the normal form, the shift \(S\) and the point \((\theta^*,y^*)\) depend on \(v\), and that all derivatives with respect to \(v\), at the cost \(1/\tau_j\sim1/\nu_j\) each, are still small enough for (H1)–(H4). The following proof uses sup norms, Cauchy's estimate and complex coupling constants.

**Notation.** Scales, \(K,L,\beta_1,\tau_j,m_0\) as in Section 3.3; \(B_0\subset\mathcal G_N^1\) is fixed; \(v_j=v_j^0+\tau_j\eta_j\); \(D_\rho=\{|\mathrm{Im}\,\theta_j|\le\rho,\ |y_j|\le e^\rho,\ |\eta_j|\le e^\rho\}\). A *function of range \(\ell\)* is a finite sum \(U=\sum_AU_A\), \(A\subset\Lambda\), \(\operatorname{diam}A\le\ell\), where \(U_A\) is holomorphic on \(D_\rho\), depends only on the variables with index in \(A\), and is a trigonometric polynomial of degree \(\le\ell\) in \(\theta\). \(|U_A|_\rho=\sup_{D_\rho}|U_A|\), \(\|U\|_{h,\rho}=\max_k\max_{A\ni k}|U_A|_\rho/(I_kh_k)\).

**Step 1.** \(\|P_*\|_{\nu e^{\kappa/4},2}\le C\). On \(D_2\) we have \(|\xi_j+I_jy_j-\xi_j^0|\le2e^2\mu_j\xi_j^0\le\frac12\xi_j^0\) for small \(\varepsilon\), so \(|q_j|,|\bar q_j|\le C\overline\xi_j^{\,1/2}\) and \(|P_x|_2\le C\overline\xi_k^{\,r+1}=Ce_k^{3\kappa/4}\nu_kI_k\) for \(k\in B(x,R)\). The twist term is at most \(CI_k^2=CI_k\nu_ke_k^{\kappa/4}\).

**Step 2.** \(\|\{F,G\}\|_{hh',\rho-\delta}\le C\delta^{-2}\|F\|_{h,\rho}\|G\|_{h',\rho}\), and the ranges add. For \(k\in A\cap B\) Cauchy's estimate (note \(e^\rho-e^{\rho-\delta}\ge\delta\)) gives \(|I_k^{-1}\partial_{\theta_k}F_A\,\partial_{y_k}G_B|_{\rho-\delta}\le\delta^{-2}I_kh_kh_k'\|F\|\|G\|\). The values of \(Ihh'\) at \(k\) and at \(i\in A\cup B\) are comparable by (3.2), and the number of the \((A,B,k)\) with \(i\in A\cup B\) is bounded.

**Step 3.** Let \(0<|l|\le L\), \(\operatorname{diam}\operatorname{supp}l\le L\), \(|\eta_j|\le e^2\). \(L\beta_1^se^{2s}\le\frac12\) means \(\beta_1e^2\le(2L)^{-10}\). So \(|l\cdot(V+v)|\ge\nu(l)-L\beta_1e^2\nu(l)\ge\frac12\nu(l)\). As \(|U_{A,l}|_\rho\le e^{-\rho|l|}|U_A|_\rho\), division by \(\mathrm il\cdot(V+v)\) maps the norm with \(\nu h\) boundedly into the norm with \(h\).

**Step 4.** The algebra is the power series argument in \(t\) of Section 3.3 above. By Steps 1 to 3 and induction on \(p\), with a number of Cauchy losses which depends only on \(K\), we get functions of range \(L'\) with, for \(k\in B\), respectively \(k\in A\),

\[ |F_B|_{7/4}\le CI_ke_k^{\kappa/4},\quad|Z_A|_{7/4}\le CI_k\nu_ke_k^{\kappa/4},\quad|T'_A|_{7/4},|T''_A|_{7/4}\le CI_k\nu_ke_k^{(K+1)\kappa/4}. \tag{*}\]

**Step 5 (locality of the flow).** For complex numbers \(t=(t_B)\) let \(F_t=\sum_Bt_BF_B\). By (*) and Cauchy's estimate the vector field of \(F_t\) is on \(D_{13/8}\) at most \(C_4\max|t_B|\,\varepsilon^{\kappa/2}\). Let \(T=1/(8C_4\varepsilon^{\kappa/2})>1\). For \(|t_B|\le T\) and \(|\tau|\le1\) the flow \(\varphi^\tau_{F_t}\) maps \(D_{3/2}\) into \(D_{13/8}\), moves each component by at most \(\frac18\), and is holomorphic in \(t\), in the initial point and in \(\eta\). Let \((\theta_t^*,y_t^*)(\eta)=\varphi_{F_t}^{-1}(\theta^0,0,\eta)\) and \(S_t(\theta,y,\eta)=(\theta,y+y_t^*(\eta),\eta)\), which maps \(D_{11/8}\) into \(D_{3/2}\).

Let \(U_A\) be holomorphic on \(D_{7/4}\) and depend only on the variables in \(A\), \(M_A=|U_A|_{7/4}\). Then \(U_A\circ\varphi^\tau_{F_t}\circ S_t=\sum_\beta t^\beta\Upsilon_\beta\) is holomorphic for \(|t_B|<T\) and bounded by \(M_A\) on \(D_{11/8}\). Cauchy's estimate in the polydisc gives

\[ |\Upsilon_\beta|_{11/8}\le M_A\,\mathsf q^{|\beta|},\qquad\mathsf q=1/T=8C_4\varepsilon^{\kappa/2}. \]

*\(\Upsilon_\beta=0\) unless \(\{A\}\cup\operatorname{supp}\beta\) is connected (two sets are neighbours if they intersect), and \(\Upsilon_\beta\) depends only on the variables in \(C(\beta)=A\cup\bigcup_{B\in\operatorname{supp}\beta}B\).* Indeed, put \(t_B=0\) for \(B\notin\operatorname{supp}\beta\); this does not change \(\Upsilon_\beta\). Let \(C_0\) be the union of the sets in the component of \(A\). The equations of \(F_t\) for the sites in \(C_0\) contain only variables in \(C_0\) and the \(t_B\) of this component, and the same is true for \(y^*_{t,k}\), \(k\in C_0\). So the function does not depend on the other \(t_B\), \(B\in\operatorname{supp}\beta\); if there are any, the coefficient of \(t^\beta\) vanishes.

As each \(B\) meets a bounded number of others, there are at most \(C^{n+1}\) such \(\beta\) with \(|\beta|=n\), and \(\#C(\beta)\le C(n+1)\), \(\operatorname{diam}C(\beta)\le(n+1)L'\). At \(t=(1,\dots,1)\) the series is \(U_A\circ\varphi_F^\tau\circ S\). In the same way \(\theta_j^*-\theta_j^0=\sum_{|\beta|\ge1}\theta_{j,\beta}\) with \(|\theta_{j,\beta}|\le\frac18\mathsf q^{|\beta|}\) for \(|\eta_i|\le e^{3/2}\).

**Step 6.** Let \(k\in A\), \(n=|\beta|\), and let \(f(\eta)\) be the coefficient of \(e^{\mathrm il\cdot\theta}y^m\) in \(\Upsilon_\beta\). On \([-1,1]^\Lambda\) both \(|f|\) and \(|\partial_{\eta_i}f|\) are at most \(M_A\mathsf q^ne^{-\frac{11}8|(l,m)|}\), because \(e^{11/8}-1>1\), and \(\partial_{\eta_i}f=0\) for \(i\notin C(\beta)\). As \(2^{-m_0}\partial_{v_i}=g_{0,i}\partial_{\eta_i}\) and \(g_{0,i}\le C^{n+1}g_{0,k}\) on \(C(\beta)\),

\[ \|f\|_0\le C^{n+1}g_{0,k}M_A\,\mathsf q^n\,e^{-\frac{11}8|(l,m)|}. \tag{**}\]

* *(H1).* \(\zeta_j\) is \(I_j^{-1}\) times the coefficient of \(y_j\) in \(\sum_{A\ni j}Z_A\circ S\). By (**) with \(k=j\) and (*), \(\sum_i\sup|\partial_{v_i}\zeta_j|\le2^{m_0}\|\zeta_j\|_0\le C2^{m_0}g_{0,j}\nu_je_j^{\kappa/4}=C\nu_je_j^{\kappa/4}/\tau_j\le C\varepsilon^{\kappa/2}\).
* *(H4).* \(\tau_j\sum_i\sup|\partial_{v_i}\theta_j^*|\le\sum_{|\beta|\ge1}\sum_{i\in C(\beta)}\frac{\tau_j}{\tau_i}\mathsf q^{|\beta|}\le\sum_{n\ge1}C^{n+1}\mathsf q^n\le C\varepsilon^{\kappa/2}\).
* *(H3), part of \(Z\).* Only \(l=0\) occurs, and for \(k\in\operatorname{supp}m\) only the \(A\ni k\) contribute; \(W_k^\flat(m)\le C\) since \(\operatorname{supp}m\subset A\). By (**) this part is at most \(C\sup_k(g_{0,k}\nu_ke_k^{\kappa/4})^s\le C\varepsilon^{0.06\kappa}\).
* *(H2) and the part of \(T\) in (H3).* On \(C(\beta)\) the weights \(g_0(l)\) and \(I_{k'}^{-s}W_{k'}^\flat(l,m)\) are at most \(C^{n+1}g_{0,k}\) and \(C^{n+1}I_k^{-s}\), and \(\sum_{(l,m)}e^{-\frac38s|(l,m)|}\) over the \((l,m)\) supported in \(C(\beta)\) is at most \(C^{n+1}\). So \([\![\Upsilon_\beta]\!]\le C^{n+1}g_{0,k}I_k^{-s}(g_{0,k}M_A\mathsf q^n)^s\). Summation over \(n\), \(\beta\), \(A\) gives, by (*),

\[ [\![T\circ S]\!]\le C\sum_kg_{0,k}^{1+s}\bigl(\nu_ke_k^{(K+1)\kappa/4}\bigr)^s\le C\sum_k\nu_k^{-2}e_k^{(K+1)\kappa/40}, \]

which is the bound in (3.18). The integral over \(\tau\) of \(\Upsilon_\beta\) has the same bound.

So (H1)–(H4) hold with the exponents of the text. ∎

The dependence of \(\theta^*\) and \(y^*\) on \(v\) is included automatically, because \(S_t\) belongs to the holomorphic family. The number of sites enters only through the convergent sum in (H2).

---

## 5. Attempts to break the statements

All attempts failed. In each case I say why.

1. **All \(V_j\) equal, resonant coupling of degree \(2r+2\) between two neighbours, worst admitted divisor.** Take \(r=2\), \(V=0\), two sites with intervals of size \(X\), so \(e=X\), and \(P=q_0^3\bar q_1^3+\text{c.c.}\) for \(b=(1,1)\), \(P=q_0^3q_1^3+\text{c.c.}\) for \(b=(1,-1)\). Both systems are integrable by two conserved quantities, so the orbits are level curves and no KAM theorem is needed. For a point with \(|l\cdot v|=\nu\) exactly and the worst phase, the maximal change of \(|q_j|^2\) divided by \(I\) is \(40.5\,e^{3\kappa/4}\) up to higher order in both systems. The constant can be computed by hand: \(2(9X^2/4)^{3/2}\cdot2\cdot3/\nu=40.5\,X^3/\nu\) for \(\xi_0+\xi_1=3X\). This is exactly the factor \(e_j^{3\kappa/4}\) of (3.3), and it confirms (3.23) for small \(e\). Numerically (80 digits, `exact2site.py`, \(\kappa=\frac14\)) the bound \(\le I\) begins to hold between \(e=10^{-8}\) and \(e=10^{-12}\).

2. **\(b_j\) of different signs.** Then there are resonances \(l\) with \(\sum_jb_jl_j^2=0\), for which the twist does not confine the resonant motion. The proof uses only \(|b_j|\ge1\), and no convexity. In the example \(b=(1,-1)\) of item 1, \(|q_0|^2-|q_1|^2\) is conserved, and for equal actions \(x\) and \(\cos3(\theta_0+\theta_1)=0\) the equations reduce to \(\dot x=\pm6x^3\). So **there are solutions with arbitrarily small data which blow up in finite time**, and numerically the data with this property contain an open set of relative size \(\approx60e\). For \(e\le10^{-4}\) all of the blow-up data found lie inside the excluded zone \(|l\cdot v|<\nu\) of (3.10). This is consistent with Theorem 2, and it shows that "most" cannot be replaced by "all" there.

3. **\(V\) chosen against the theorem**, for instance \(V_j=-b_j\xi_j\) for a point \(\xi\) of the box, so that all frequencies vanish there. Without gauge invariance also \(l\) with \(|l|=1\) occur. They are among the \(l\) of (3.10), and \(\mathbb P(|V_j+v_j|\le2\nu_j)\le C\mu_j\) as for all other \(l\).

4. **One site with a much smaller interval.** Let all quantities near site \(0\) be of order \(X\), except \(\Delta_0=\delta\ll X\). Then \(e_0\sim X^{r+1}/\delta^2\), and (1.3) requires \(\delta\gtrsim X^{(r+1)/2}/\varepsilon\): the interval has to be wider than the resonances which the neighbours create at this site. If also \(\xi_0\sim\delta\), the strongest non-resonant effect is the response to monomials linear in \(q_0\), such as \(q_0\bar q_1|q_1|^{2r}\). It changes \(|q_0|^2\) by at most \(C\delta^{1/2}X^{r+1/2}/\nu_0\le CX^{r+1}/\nu_0=Ce_0^{3\kappa/4}I_0\), in agreement with (3.23). I tested this with an exactly integrable pair (`smallsite.py`): \(r=2\), \(P=|q_1|^4(q_0\bar q_1+\text{c.c.})\), \(\delta=X^a\) with \(a=1.1,\ 1.25,\ 1.4\) (the limit of (1.3) is \(a=\frac32\)), \(b=(1,1),(1,-1),(-1,1)\), and \(V_0-V_1\) chosen against the theorem, such that \(|l\cdot(V+v)|=\nu(l)\) for \(l=(1,-1)\). In all cases the maximal change of \(|q_0|^2\) is \(6.01\,(\delta/X)^{1/2}e_0^{3\kappa/4}I_0\) to leading order, and it is smaller than \(I_0\) for \(X\le10^{-8}\). A condition like (1.3) is needed: for \(r=2\), \(\xi_0\sim10^{-6}\), neighbours \(\sim10^{-2}\), (1.3) fails, and the forced amplitude \(X^{r-1/2}=10^{-3}\) is as large as \(\xi_0^{1/2}\).

5. **One site with much larger actions.** By \(\overline\xi_j\ge2^{-|i-j|}\xi_i^+\) a site \(i\) with large actions increases \(e_j\) at all sites \(j\) near \(i\), and (1.3) again excludes the dangerous case. The estimate of the monomials in Lemma 1(a) uses \(\overline\xi_k\), not \(\xi_k\), so nothing is lost. The test in item 4 covers this case too, since there the neighbour of the small site is larger by the factor \(X/\delta\to\infty\).

6. **Number of sites.** Sums over all sites occur at four places: the first exclusion (\(\sum\mu_j\)), (3.18) (\(\sum e_j^{11}\)), the density in small boxes (\(\prod e^{C_2\mu_j}\)) and the non-resonance condition (chosen summable). All converge uniformly in \(N\). For data without decay (1.3) fails, as it must, since then infinitely many pairs are resonant with probability one.

7. **A forgotten or underestimated derivative with respect to \(v\).** I computed \(\theta^*,y^*\) and their derivatives numerically (120 digits, first order normal form, three sites, point next to a resonance, \(\kappa=\frac14\), \(e=10^{-8},\dots,10^{-64}\), \(b=(1,-1,1)\) and \((1,1,1)\)). \(|y^*|\) and the sums in (H1) and (H4) decrease with the local exponents \(3\kappa/4\), \(\kappa\) and \((1+\kappa)/2\) (to three digits). These are the exponents of the leading terms \(y^*\sim\overline\xi^{\,r+1}/(I\nu)\), \(\zeta_j\sim b_jI_jy_j^*\), \(\theta^*-\theta^0\sim\overline\xi^{\,r}/\nu\) for \(r=2\), \(e=X\), with one derivative at the cost \(1/\nu\). All are better than the bound \(e^{\kappa/4}\) of the text.

---

## 6. Numerical and exact tests (evidence, not proof)

| Script | What it tests | Result |
|---|---|---|
| `scales.py` | (3.1)–(3.3), (3.7), (3.8), exponent in (3.18); 135 families of intervals with fluctuations up to \(10^{\pm10}\) between neighbours; 60 digits | all relations true |
| `lemma12_random.py` | Lemma 1(b) on 400 random pairs; Lemma 2 on 300 random divisors | largest quotient left/right: 0.025; 0.76 |
| `lemma3_exact.py` | Lemma 3 in rational arithmetic, all \(V_j\) equal, \(b=(1,-\frac32,2)\) | 3 sites with \(K=2\), 2 sites with \(K=3\): the identity "finite sum \(=N_0+Z+T'\)", the homological equations and reality hold exactly; the orders in \(T'\) run from \(K+1\) to \(K^2+1\); (3.11) with the integral has a defect \(\le3\cdot10^{-17}\) at 8 random points; (3.5) and \(H=H_*+\mathrm{const}(v)\) hold up to \(5\cdot10^{-10}\) (finite differences) |
| `exact2site.py` | item 1 of Section 5 | exponent \(3\kappa/4=0.1875\) reproduced, constant 40.5 |
| `smallsite.py` | item 4 of Section 5 | exponents of \((\delta/X)^{1/2}e_0^{3\kappa/4}\) reproduced to four digits, constant 6.01 |
| `vderiv.py` | item 7 of Section 5 | see there |
| `blowup.py` | item 2 of Section 5 | blow-up fraction \(0.475,\ 0.058,\ 0.0058,\ 0.00062\) for \(e=10^{-2},\dots,10^{-5}\); inside the excluded zone for \(e\le10^{-4}\) |
| `chain2.c` | chain of 3 sites, \(r=2\), 56 random monomials of degree 6, actions rescaled to \([1,2]\), coupling \(\epsilon=10^{-4},10^{-5}\) (this is \(e\)); \(b=(1,1,1)\) and \((1,-1,1)\); \(V=0\) and \(V_j=-\frac32b_j\); 800 initial points in each case, sorted by the smallest divisor \(d\) of the monomials; times \(5000\) and \(30000\) | for \(\epsilon=10^{-5}\) no orbit with \(d\ge40\sqrt\epsilon\) is phase locked or escapes, and there \(\max\lvert\Delta\mathcal J\rvert\,d/\epsilon\le261\). Locked or escaping orbits were found for \(d\le17.3\sqrt\epsilon\), and one more with \(d=25.9\sqrt\epsilon\) (\(\epsilon=10^{-4}\), \(V_j=-\frac32b_j\), where all resonances of the box meet in one point and the coupling is still too strong) |
| `chain3.c` | the same chains, every orbit starts at the edge of the excluded zone, \(\lvert l\cdot(V+v)\rvert\in[\nu,2\nu]\), \(\kappa=\frac14\), \(\epsilon=10^{-5},\dots,10^{-8}\), time \(4\pi/\nu\) | the mean of \(\lvert\Delta\mathcal J\rvert/\nu\) decreases per decade by a factor between \(0.46\) and \(0.62\), for both sign choices and both \(V\) (\(\epsilon^\kappa\) predicts \(0.56\)); \(\lvert\Delta\mathcal J\rvert\,\nu/\epsilon\le260\); no orbit escapes |
| `chain.c` | chain of 4 sites, gauge invariant coupling, \(b_j=1\), \(V=0\), \(\epsilon=10^{-3},\dots,10^{-6}\), 2000 points each | fraction of locked orbits \(0.20,\ 0.20,\ 0.10,\ 0.04\); \(\max\lvert\Delta\mathcal J\rvert\le31\sqrt\epsilon\) |

---

## 7. What was not checked

* Sections 1, 2, 4.2 and the following sections of the note (the subject of `AUDIT-LATTICE-A.md`). I read them, but I give no verdict.
* The size of the explicit constants (\(m_*\), \(\varepsilon_0\)). They are astronomically large or small, as the notes [A] say themselves.
* The Lemmas of [A] and the theorem of [D] are used as proved there. I read the proofs of Lemmas 1, 2 of [A], of Theorem 3 of [D] and of [B], Sections 4.1–4.4, in order to find hidden hypotheses. I found none, and no error, but this was not an audit of those texts.
