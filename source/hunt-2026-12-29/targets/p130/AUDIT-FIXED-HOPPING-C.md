*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`, Sections 7 to 9; the other sections are the subject of `AUDIT-FIXED-HOPPING-A.md`, `AUDIT-FIXED-HOPPING-B.md` and `AUDIT-FIXED-HOPPING-D.md`. The four editorial remarks E1 to E4 are carried out in the published version. The programs are in `checks/fixed-hopping-audit-c`. sha256 of the original report: 6aa17584de3fbdd9e243c6d61e616f7648d936e31179eacc03e68e1560768de1.*

# Audit C of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`: Sections 7, 8, 9

30 December 2026.

**Object.** The audited version of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`, sha256 `785bb065b9dfa6fc87026ecb99121eb422365fd35c7cbbf8e51efbc3c8c089b6` (checked). Companions: [A] is `RESULT.md` with `CORRECTIONS.md`, [D] is `NOTE-GIVEN-DATUM.md`, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`.

**Method.** I read the whole text once and Sections 7, 8, 9 four times line by line, with my own computations. The results of Sections 2 to 6 were used. I rechecked those of their statements that enter here: (R1)–(R4), (4.1)–(4.6), Lemmas 5 to 9, and Lemma 10 as it is used. I did not look for other reports.

**Notation** as in the text: \(s=\frac1{10}\), \(\kappa=\frac1{32}\), \(n_*=\frac{11}8\), \(\nu=a^{41/32}\), \(\tau=a^{42/32}\), \(I=a^{43/32}\), \(\hat I=2^{-16}a^{33/32}\). The sign \(\prec\) means "up to a factor \(Ca_k^{-C'\beta}\)" with \(C'\beta\le\kappa/1000\).

---

## 1. Verdicts

| Item | Verdict |
|---|---|
| 7.1: quotation and use of [A], Section 2 (weights, Lemmas 1 and 2); (7.4) | VALID |
| Lemma 11 (a), (b); (7.6), (7.7) | VALID |
| Coordinate change \(\Psi\), (7.8)–(7.10); Lemma 12 | VALID |
| Coordinates of the given point, (7.11) | VALID |
| Lemma 13; (8.3), (8.4), (8.5) | VALID |
| 9.1: (9.1), (9.2); Theorem D as a quotation of Theorem 3 of [D] | VALID |
| 9.2: (9.3)–(9.5), (H1)–(H4), non-resonance and (9.6) | VALID |
| 9.3: (9.7)–(9.10) | VALID |
| Sum over the boxes \(\mathsf B\) (only this step of the proof of Lemma 15) | VALID |
| **Sections 7 to 9 as a whole** | **VALID** |

Sections 7 to 9 contain no other lemma, proposition, theorem or corollary.

## 2. Findings

I found no error and no gap. The four remarks below are editorial. With the obvious reading every proof is correct as it stands, so they do not change a verdict.

**E1. Section 9.1, definition of \([\![F]\!]\).** The convention \(g_0(0)=1\) is stated only for \(g_0(\alpha)\). It is also needed for \(l=0\), because all of \(Z\circ\mathsf S\) has \(l=0\). ([D] states it: \(g_n(0)=1\).)
*Text:* "Let \(g_0(l)=\max_{\operatorname{supp}l}g_{0,j}\) for \(l\ne0\) and \(g_0(0)=1\), and …"

**E2. Section 9.2, first formula.** Theorem D needs \(\theta^*:\mathsf B\to\mathbb R^\Lambda\), but \(\theta^0\) was introduced as an element of \(\mathbb T^\Lambda\).
*Text (first paragraph of Section 7):* "We fix representatives \(\theta^0_j\in\mathbb R\) of the angles."

**E3. Section 7.2, before (7.7).** (5.9) was proved for \(u\in\mathbb C^\Lambda\), i.e. at real \((\theta,y)\). It is used on the complex domain \(D_{15/8}\).
*Text:* "By (5.9) at the real points, and since both sides are analytic, we have on \(D_{15/8}\) …"

**E4. Section 9.1, before Theorem D.** For readers who compare with [D], add: "\(\mathcal W^\flat_k\) is the weight \(W_k\) of [D], and \(\|\cdot\|_0\) is the norm \(\|\cdot\|_0\) of [D]."

---

## 3. Section 7.1

**The quotation.**

| The note | [A] | Comparison |
|---|---|---|
| (7.1) | (2.3), first inequality | same |
| (7.2) | (2.7) | Same conclusion. The hypothesis in [A] is \(c_su_k\le s\delta/4\) with \(c_s=\sum_{q\ge1}(q!)^{-s}\); it follows from \(u_k\le c_\star\delta\) if \(c_\star\le s/(4c_s)\). |
| (7.3) | (2.9), (2.10) | Same. The hypothesis is \(\sup_k\langle F\rangle\le c_1\delta^2\) in [A], \(c_\star\delta^2\) here. |

(2.8) and (2.11) of [A] are neither quoted nor used. None of the 25 items of `CORRECTIONS.md` concerns Sections 2.1 to 2.4 of [A], so Lemmas 1 and 2 are quoted in their valid form. Item 16 adds the hypothesis \(l\cdot\omega(0)\ne0\) to Lemma 4 of [A] (Section 2.6). The note does not use that lemma, and its own version (8.3) has \(|l\cdot\omega^B(0)|\ge\nu(l)>0\). Item 14 (insert the values of the parameters before (2.7) is used with a second weight) is respected in Section 9.3: "for fixed \(\eta\in[-1,1]^\Lambda\)".

**The two lemmas are correct;** I derived them again.

* *Lemma 1.* Let \(1+\eta_k^\pm=e^{\pm\mathrm ia_k}\). Then \(|\eta_k^\pm|_{\mathcal W,k,\sigma}\le c_su_k\). With (7.1), used once per factor, \([e_\mu\circ\mathsf T]\le\mathcal W(\mu)e^{s\sigma|\mu|}\prod_k(1+c_su_k)^{|l_k|+m_k}\le\mathcal W(\mu)e^{s(\sigma+\delta/4)|\mu|}\).
* *Lemma 2.* The coefficients of the powers of \(t\) are determined recursively. (7.2) for the truncated series bounds all partial sums by induction. No factor \(n!\) occurs, because the quasi-norm contains the sum over the powers of \(t\). The family \(\mathsf I\) occurs only in the equations and in \(\langle F\rangle\), and no relation between \(\mathcal W\) and \(\mathsf I\) is used. So the same \(\mathcal W\) may be used with \(\mathsf I=\hat I\) and with \(\mathsf I=I\).

**The hypotheses hold at every place of use.**

| Place | \(\sigma,\ \delta\) | What must be small | Its size |
|---|---|---|---|
| (7.6), (7.7), (7.11), family \(\hat I\) | \(\frac{15}8,\frac18\) | \(\langle F_B\rangle\) | \(\prec(a_k^2/\hat I_k)^s\prec a_k^{31s/32}\) |
| (8.4), (8.5), family \(I\) | \(\frac{11}8,\frac18\) | \(\langle F\rangle\) | \(\prec a_k^{2\kappa s}=a_k^{1/160}\) |
| (9.3) | \(\frac54,\frac12\) | \(\theta^1-\theta^0\), \(y^1\) | \(\prec a_k^{31s/32}\), \(a_k^{3s}\) |
| (9.4); \(\frac54+\frac18=\frac{11}8\) | \(\frac54,\frac12\) | \(y^*\) | \(\prec a_k^{1/160}\) |
| (9.5), (H3); \(1+\frac14\le\frac32\) | \(1,1\) | \(y^*\) | \(\prec a_k^{1/160}\) |
| (9.8), weight \(\mathcal W^\flat\) | \(\frac12,\frac12\) | \(\mathsf a\), \(z^*+y^*+\mathsf b\) | \(\le CA^{\kappa/50}\) |
| last step before (9.9), weight \(\mathcal W^\flat\) | \(\frac12,\frac12\) | \(a^{(1)}\), \(b^{(2)}\) | \(\le CA^{\kappa/50}\), \(\prec a_k^{1/32}\) |

\(\mathcal W^\flat\) is generated by two functions (\(I^{-s/2}\) and \(1\)), so the lemmas apply to it, and \(\mathcal W_k^\flat\le\mathcal W_k\).

**(7.4).** For \(\lambda\ni k\), \(\operatorname{supp}\lambda\in\mathcal R_\ell\), (R1) gives \(\mathcal W_k(\lambda)\le Ca_k^{-2.76\beta}\prec1\); the common factor \(2^{-m_0}\) of the \(g_{0,j}\) cancels. \(\mathcal W(\lambda)\le\max_ja_j^{-2.1n_*}\le a_k^{-3n_*}\). Every \(\lambda\ne0\) contains some \(k\). This is (7.4).

## 4. Sections 7.2 and 7.3

**Coordinates.** For \(u=\mathcal J^{1/2}e^{-\mathrm i\theta}\) one computes \(\{\theta,\mathcal J\}=1\) in the bracket (4.9). So \(\mathrm i\dot u=\partial H/\partial\bar u\) becomes \(\dot\theta=\partial_{\mathcal J}H\), \(\dot{\mathcal J}=-\partial_\theta H\). With \(\mathcal J=\xi+\hat Iy\) the bracket is \(\{\cdot,\cdot\}_{\hat I}\). On \(D_2\) the root is well defined, since \(|X_j|\le2^{-15}e^2+2a_j^{1/4}e^2<1\).

**Lemma 11(a).** \(\hat I_j/\xi_j^0\le2^{-15}\). Moreover \(|\tau_j/(G_j\xi_j^0)|\le2a_j^{9/32-\beta}\le2a_j^{1/4}\), because \(\frac9{32}-\frac1{100}=\frac{217}{800}>\frac14\). \(2^{-3/2}e^{1/5}=0.432<\frac12\), so the binomial series has a bounded quasi-norm. \(h_x\) is affine in the \(\eta_i\) with \(\{i,x\}\in\mathcal R_1\). A monomial of degree \(n\) has the size \(a^{n/2}\), its support is in \(\mathcal R_{10\ell}\), \(|l|\le n\), and only \(\prec1\) monomials are near \(k\). Correct.

**Lemma 11(b).**

* \(P^>\): if \(\mathsf A\notin\mathcal R_1\), there is \(k\in\mathsf A\) with \(R=\operatorname{diam}\mathsf A>\varrho_k\). The weight is at most \(Ce^{6\rho_0R}a_k^{-3n_*}\) (as \(2\cdot2.1\,n_*=5.775\le6\) and \(2.1(1+\beta)<3\)). The coefficient contributes \(e^{-\gamma_0R/20}\le e^{-\gamma_0R/40}a_k^{\gamma_0C_0/40}\). The exponent of \(a_k\) is \((3n_*+24+2d)-3n_*-4s\beta\ge23+2d\). The sum over \(R\) converges, since \(7\rho_0\le7\cdot10^{-5}\gamma_0\).
* \(T_2\): the degree is at least \(2K_1+4\), so \(\mathsf n_{k,2}\prec a_k^{K_1+2}\), and \(\frac1{10}K_1-3n_*\ge23+2d\). The additional \(2s\) absorbs the losses. (For \(d=1\): \(K_1=292\).)

**The flow of \(F_B\) as a series and as a map; (7.6), (7.7).** Lemma 2 of [A] constructs \(a^B(t),b^B(t)\) as power series in \(t\), whose coefficients are series in \((\theta,y,\eta)\). For \(|t|\le1\) the whole series converges absolutely on \(D_{15/8}\), its sum solves the equations of \(F_B\), and the values lie in \(D_2\). For fixed \(\eta\) and real \((\theta,y)\) (7.5) is a symplectic change of variables. So this map is the flow of \(\mathrm i\dot u_j=\partial F_B/\partial\bar u_j\), and (5.8), (5.9) apply to it. Both sides are analytic, so the identities hold on \(D_{15/8}\) (remark E3). \([T_3]_{\mathcal W,15/8}\le[T_2]_{\mathcal W,2}+[P^>]_{\mathcal W,2}\le2A^{20}\) by (7.3), because the quasi-norm contains the powers of \(t\).

**Domains.** \(\mathsf S\circ\mathbf K\) has small \(y\)-components; \(\varphi_F^{\pm1}:D_{11/8}\to D_{3/2}\); \(\Psi:D_{15/8}\to D_{15/8}\), with \(|\hat y_j|\le1\); \(\varphi_{F_B}^{\pm1}:D_{15/8}\to D_2\). So all compositions in (7.7), (8.2), (9.7) and (9.8) are defined.

**\(\Psi\) is symplectic.** For fixed \(\eta\), \(\theta\) is unchanged and \(\hat I_jd\hat y_j=I_jdy_j\). (7.10): \(\hat I^{-1}\mathsf n(\xi'-\xi)\prec a^{2-33/32}=a^{31/32}\) and \(I/\hat I=2^{16}a^{10/32}\). So \(|\hat b_j|_{\mathcal W,j,2}\le1\), and \(\Psi\) maps \(D_\sigma\) into itself for \(\sigma\le2\).

**Lemma 12.**

* *Linear part:* \(\sum_j(\lambda_j+(S^\le h)_j)I_jy_j+\frac12\sum_{i,j}B_{ij}^\le(\xi_i'I_jy_j+\xi_j'I_iy_i)=\sum_j\omega_j^BI_jy_j\), with \(\omega^B\) exactly as in (6.6), since \(B^\le\) is symmetric.
* *Quadratic part:* \(\prec I_k^2=\nu_kI_ka_k^{2\kappa}\) (\(\frac{86}{32}=\frac{84}{32}+\frac2{32}\)).
* *\(T_1\circ\Psi\):* \(\prec a_k^3\le a_k^{11/4}=\nu_kI_ka_k^{4\kappa}\) (\(\frac{88}{32}=\frac{84}{32}+\frac4{32}\)). If \(k\) is in the support of a monomial of \(e_\mu\circ\Psi\), then \(k\in\mathsf A_j\cup\{j\}\) for some \(j\in\operatorname{supp}\mu\), and only \(\prec1\) values of \(j\) occur.
* *\(T_4=T_3\circ\Psi\):* \([T_4]_{\mathcal W,15/8}\le[T_3]_{\mathcal W,15/8}\) by (7.1) and \(|\hat b_j|_{\mathcal W,j,2}\le1\).

**The given point.** Taylor's formula with \(\varphi^{-1}\) (signs \((-1)^n\), remainder \((-1)^{K_1+1}\int\cdots\circ\varphi^{-t}\)) is correct. At \((\theta^0,0)\) the finite sum is \(\xi_j'\) by definition, and the remainder is \(\prec a_j^{K_1+2}\). So \(y_j^1\prec a_j^{K_1+2-43/32}\prec a_j^3\), and \(\varphi_{F_B}^{-1}(u^0(\eta))=\Psi(\theta^1,y^1,\eta)\). The given point has the claimed coordinates.

## 5. Section 8

* **What is removed.** In the grading of the proof (\(F^{(q)}\) has order \(q\), \(P_*\) order \(1\)) all monomials with \(l\ne0\) of order at most \(K_2\) are removed. All monomials with \(l=0\) stay in \(Z\), with their dependence on \(y\) and \(\eta\).
* **Divisors.** \(F^{(q)}\) comes from \(Y^{(q)}-Z^{(q)}\in\mathcal F_{\ell^{(q)}}\). So only \(l\) with \(|l|\le\ell^{(q)}\le L\) and \(\operatorname{supp}l\subset\operatorname{supp}\lambda\in\mathcal R_{\ell^{(q)}}\) occur. These belong to the \(l\) of Lemma 10(3).
* **From one point to the whole box.** Lemma 10(3) gives \(|l\cdot\omega^B|\ge2\nu(l)\) at \(\eta^1\). Over the box \(l\cdot\omega^B\) varies by \(\prec\tau_j=\nu_ja_j^\kappa\), hence by at most \(\frac14\nu(l)\). So \(|l\cdot\omega^B(0)|\ge\nu(l)\), and the geometric series for \(1/(l\cdot\omega^B(\eta))\) has the ratio \(\mathsf n(X)^s\le\frac12\), uniformly for \(|\eta_i|\le e^2\). The range grows only to \(10\max(\ell,\ell_1)\). This is (8.3).
* **Signs.** \(\{N_0,F\}_I=-\sum_j\omega_j^B\partial_{\theta_j}F=-Y\) for \(F=Y/(\mathrm il\cdot\omega^B)\). This is exact in \(\eta\), because the same function \(\omega^B(\eta)\) stands in \(N_0\) and in the divisor.
* **Recursion.** For \(1\le q\le K_2\) all terms of order \(q\) of the finite Taylor sum occur (\(n\le q\)), and their sum is \(Y^{(q)}+\{N_0,F^{(q)}\}_I=Z^{(q)}\). Every bracket with \(F^{(q_i)}\) multiplies the size by \(I_k^{-1}\cdot I_ka_k^{2q_i\kappa}\). So \(Y^{(q)}\prec\nu_kI_ka_k^{2q\kappa}\) and \(F^{(q)}\prec I_ka_k^{2q\kappa}\).
* **Remainder.** \(T'\) and \(T''\) have orders at least \(K_2+1\). In (8.5) the exponent is \(-3n_*+\frac15(K_2+1)\kappa\ge23+2d\). For \(d=1\): \(K_2+1=4660\) and \(\frac{4660}{160}=29.125=4.125+25\). The factor \((\nu_kI_k)^s=a_k^{21/80}\) absorbs the losses.
* **\(L\)** is the maximum of finitely many ranges, which depend on \(K_2,\ell_1,\ell_2\), i.e. only on \(d\), and are defined without \(L\). So its use in Lemma 10 is not circular.
* **All terms with \(h\) are treated.** Diagonal and in range: \((S^\le h)_j|u_j|^2\) is in \(Z_4\), hence in \(\omega^B\). Off-diagonal and in range: removed by \(F_B\) with the divisors \(\lambda_i-\lambda_j\). Brackets with \(h\): in \(T_1,T_2\) (\(h\) counts with the degree \(2\)). Out of range: in \(P^>\). The difference \(S-S^\le\) is restored in (9.10).
* **Dependence on \(\eta\).** \(\xi_j,h_x\) are affine in \(\eta\). \(\omega^B\), \(1/(l\cdot\omega^B)\), \(P_*\), \(F\), \(Z\) are power series in \(\eta\) of logarithmic range, and the quasi-norms contain the powers of \(\eta\).

## 6. Section 9.1

**Theorem D compared with Theorem 3 of [D].**

| Point | [D], Theorem 3 | Theorem D | Result |
|---|---|---|---|
| Constant | \(m_*\) absolute | the same | same |
| Data | \(\Lambda\) finite, \(I_j>0\), \(m_0\ge m_*\), \(0<\tau_j\le2^{-m_0}\), any \(v^0\) | the same | same |
| Weights \(p_j\ge1\) | enter only through \(p(l)\) in (2.2), (2.3) | \(p(l)=1\) | special case |
| \(H_0,\omega^{(0)},R_0,Q_0,\theta^*\) | \(C^1\) coefficients on the closed box, \(\omega^{(0)}=\mathsf e+v+\zeta\), \(R_0\) of degree \(\le1\) without constant term, \(Q_0\) of degree \(\ge2\) | the same | same |
| Norms | \(\lVert f\rVert_0=\sup\lvert f\rvert+2^{-m_0}\sum_i\sup\lvert\partial_{v_i}f\rvert\); \([\![\cdot]\!]_{0,1}\) | the same | same |
| (H1) | \(\sum_i\sup\lvert\partial_{v_i}\zeta_j\rvert\le\frac14\) (rows only) | the same | same |
| (H2), (H3) | \(2^{-m_0/2}\), \(2^{-0.4m_0}\) | the same | same |
| (H4) | \(\tau_j\sum_i\sup\lvert\partial_{v_i}\theta_j^*\rvert\le\frac1{16}\) | the same | same |
| Exceptional set | Borel, probability \(\le2^{-0.07m_0}\) in the box | the same | same |
| (a), (b) | solution for every \(\theta\); \(\mathbf K(\mathsf x^*)=(\theta^*(v),0)\) | the same | same |
| (c) | bound \(2^{-0.2m_0}\) with \(\sup_k\) inside \(\sum_l\); \(\lvert z_j\rvert\le2^{-2.6m_0}\) | for fixed \(k\) | weaker, as stated there |
| (d) | \(3\cdot2^{-5m_0}\); \(8\cdot2^{-m_n}\) for \(\lvert l\rvert\le2^{m_n}\), \(2^{-m_n}\le\min\tau_j\); \(m_{n+1}=\lceil\frac54m_n\rceil\) | the same; "\(m_n\) depends only on \(m_0\)" is true | same |
| (e), \(\mathsf x^*-\theta^*\) | present | omitted, as stated there | fine |

*No constant depends on the number of degrees of freedom.* I read the proof in [D] and Section 4 of [B] and found no error. The critical point is the measure of \(\{|l\cdot\omega|\le\chi\}\), because (H1) controls only the rows of \(\partial\zeta\). The argument (Lemma 4.4(b) of [B]) is correct; I wrote it out again: in the direction \(e=(\operatorname{sign}l_i)_i\) the derivative of \(l\cdot\omega\) is at least \(|l|-\frac12|l|\). So every line in this direction meets the set in a length of at most \(4\chi/|l|\). These lines enter the box through the faces with \(i\in\operatorname{supp}l\). With the half-lengths \(b_i\) the probability is at most \(\frac{4\chi}{|l|}\sum_{i\in\operatorname{supp}l}\frac1{2b_i}\le\frac{2\chi}{\min b_i}\le4\cdot2^{m_n}g_n(l)\chi\), independently of \(\#\Lambda\).

**(9.1), (9.2).** \(\partial_{v_i}=\tau_i^{-1}\partial_{\eta_i}=2^{m_0}g_{0,i}\partial_{\eta_i}\); \(\mathcal W_k(\alpha)\ge\bigl(\max_{\operatorname{supp}\alpha\cup\{k\}}g_{0,j}/g_{0,k}\bigr)^2\); \(1+n\le4e^{n/4}\); \(g_{0,k}\ge1\) covers \(\alpha=0\). Correct.

## 7. Section 9.2

| Hypothesis | Required | Available |
|---|---|---|
| \(m_0\ge m_*\) | absolute constant | \(m_0=\lfloor\frac1{320}\log_2\frac1A\rfloor\to\infty\) |
| \(\tau_j\le2^{-m_0}\) | \(2^{-m_0}\ge A^{\kappa/10}=A^{1/320}\) | \(\tau_j=a_j^{21/16}\) |
| coefficients in \(C^1(\mathsf B)\) | – | power series in \(\eta\) with \(\sum\lvert f_\alpha\rvert(1+\lvert\alpha\rvert)g_0(\alpha)<\infty\) |
| (H1), part \(r_j\) | both parts together \(\le\frac14\) | \(\tau_j^{-1}\tau_ja_j^{1-\kappa}=a_j^{31/32}\) |
| (H1), part \(\zeta_j^{(2)}\) | see above | \(\tau_j^{-1}\nu_ja_j^{2\kappa}=a_j^\kappa=a_j^{1/32}\) |
| (H2) | \(2^{-m_0/2}\ge A^{\kappa/20}=A^{1/640}\) | \(CA^{20}\) |
| (H3), part \(Z\circ\mathsf S\) | \(2^{-0.4m_0}\ge A^{0.04\kappa}=A^{1/800}\) | \(C\sup_k(2^{-m_0}a_k^{\kappa/2})^{1/10}\le CA^{0.06\kappa}=CA^{3/1600}\) |
| (H3), part \(T_5\circ\mathsf S\) | see above | \(CA^{20}\) |
| (H4) | \(\frac1{16}\) | \(a_j^{2\kappa}=a_j^{1/16}\) |
| excluded \(v\in\mathsf B\) | – | \(2^{-0.07m_0}+A\le3A^{0.007\kappa}=3A^{7/32000}\) |

In (H1) and (H4) there are losses of at most \(a_j^{-\kappa/500}\). In (H3) they are contained in the exponent \(\kappa/2\) in place of \(\kappa\).

* **Frequency map.** The row sums of \(\partial\omega_j^{(0)}/\partial v_i-\delta_{ij}\) are \(\prec a_j^\kappa\). This rests on (6.7): for fixed \(g\), \(\omega_j^B=\lambda_j+(S^\le g)_j+v_j+r_j\), where the first two terms are constant and \(v_j\) has the coefficient \(1\). (Theorem D needs only the row sums. The column sums are small too, since \(\sum_ja_j^{\kappa/2}\le CA^{\kappa/2}\).)
* **(H2).** \(R_0\) comes only from \(T_5\circ\mathsf S\). In \(Z\circ\mathsf S\) nothing depends on \(\theta\), the part of degree one is in \(\omega^{(0)}\), and the part of degree zero depends only on \(\eta\).
* **Summability.** \(I_k^{-s}\mathcal W_k^\flat(l,m)=\max_j(I_kI_j)^{-s/2}\le\max_jI_j^{-s}\) and \(g_0(l)g_0(\alpha)^s\le\max_jg_{0,j}^2\), so \([\![G]\!]\le C[G]_{\mathcal W,5/4}\). For \(Z\circ\mathsf S\) only \(l=0\) occurs, so \([\![\cdot]\!]\) is a supremum over \(k\) and not a sum over all sites. If \(k\in\operatorname{supp}m\), the monomial comes from an \(e_\mu\) with \(k\in\operatorname{supp}\mu\), and \(\mathcal W_k^\flat(m)g_0(\alpha)^s\le g_{0,k}^s\mathcal W_k(m,\alpha)\). Correct.
* **Non-resonance.** \(m_n\) depends only on \(m_0\). So \(n_l\) and \(t_l\) can be chosen independently of \(N,\mathsf Q,V^0,\mathsf B,g,\theta^0\). The condition \(\sum_l8\cdot2^{-m_{n_l}}\le A\) can be satisfied, because \(\mathbb Z^J_{\rm fin}\) is countable and \(m_n\to\infty\). (9.6) is \((2A^{\kappa/10})^{0.07}+A\le3A^{0.007\kappa}\).

## 8. Section 9.3

* **The torus contains the given point exactly.** \(K(\mathsf x^*)=\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1\circ\mathsf S(\theta^*,0)=\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1(\theta^*,y^*)=\varphi_{F_B}^1\circ\Psi(\theta^1,y^1)=u^0\). The orbits stay in the domains of the flows, so \(\varphi^1\circ\varphi^{-1}=\mathrm{id}\) at these points, and all points are real.
* **Dynamics.** \(\mathsf S\) and \(\varphi_F^1\) preserve \(\sum I_kdy_k\wedge d\theta_k\), \(\Psi\) maps it to \(\sum\hat I_kd\hat y_k\wedge d\theta_k\), and \(\varphi_{F_B}^1\) preserves the latter. \(H_0\) differs from \(H^{(N)}\circ(\dots)\) only by a function of \(\eta\).
* **Size relative to \(u_k\).** \(|a^{(1)}_k|^\flat_k,|b_k^{(1)}|_k^\flat\le CA^{\kappa/50}\), and \(b_k^{(2)},b_k^{(3)}\prec a_k^{10\kappa s}\) in the quasi-norm. We have \(1+g_k=(1+\hat I_kb_k^{(3)}/\xi_k)^{1/2}e^{-\mathrm ia_k^{(3)}}\) and \(\hat I_k\le\xi_k\). So \(|g_k|_k^\flat\le A^{\kappa/60}\) uniformly in \(k\). The relative change of the action is \(\prec a_k^{10\kappa}\), hence at most \(a_k^{8\kappa}=a_k^{1/4}\).
* **Frequencies.** \(\omega_k\) is the mean of \(\dot\theta_k\). \(I_k^{-1}\partial_{y_k}P_*\prec\nu_ka_k^{2\kappa}=a_k^{43/32}\). \(I_k^{-1}|\partial_{y_k}T_4|\le CA^{200}(2^{m_0}\tau_k)^{20}\le\tau_k=a_k^{42/32}\). \(\xi'-\xi\) contributes \(\prec a_k^2\), and the parts of \(S\) and \(B\) out of range at most \(a_k^2\). Altogether at most \(a_k^{40/32}=a_k^{5/4}\).
* **Sum over the boxes \(\mathsf B\).** \((h,u)\mapsto(g,v,\theta^0)\) is injective where all \(u_j\ne0\), and the Lebesgue measure is a constant multiple of \(dg\,dv\,d\theta^0\), because \(h\mapsto g\) is a translation for fixed \(u\) and \(v_j=-G_j\xi_j\). For fixed \((g,\theta^0)\) the boxes are disjoint up to null sets, and only those with \(\mathsf B\times\{(g,\theta^0)\}\subset\mathcal U\) are used. So the sum of the excluded parts is at most \(3A^{0.007\kappa}\); the number of the boxes does not enter. The set of the bad points is measurable, because \(\mathcal U^2\) is compact.

## 9. Constants

*Order of choice.* \(K_1,K_2\), then \(\ell_0,\ell_1,\ell_2,L\), then \(\ell_*\) and the numbers \(C'\), then \(\beta\): all of these depend only on \(d\). Then \(C_0,M_0,\rho_0\) (also on \(\gamma_0,K_0\)), then \(A_0\). No constant is used before it is chosen. \(L\) appears in Lemma 10 before it is fixed in Section 8; the text announces this.

*Independence of \(N\).* \(c_\star,C_\star,m_*\) are absolute. (R1)–(R4) and \(\prec\) are statements on \(J\). Sums over \(\Lambda\) are bounded by sums over \(J\). The polynomials and the series \(\xi',\omega^B,P_*,F,Z,T',T''\) have logarithmic range. The flows, and with them \(\theta^*,y^*,T_3,T_4,T_5\), have no finite range; there the weights \(\mathcal W_k\) take over (this is why \(\mathcal W\) contains the factor \(g_0^2\), see (9.2)). Theorem D does not depend on \(\#\Lambda\), and \(t_l\) does not depend on \(N\). The same holds for \(\mathsf Q\), \(V^0\) and the admissible triple.

## 10. Consistency checks

**\(T=0\).** Then \(\varphi_j=\delta_j\), \(S=1\), \(G_j=b_j\), \(P^>=0\), \(F_B=0\), \(\xi'=\xi\), \(r=0\), \(P_*=Z=\frac12\sum b_jI_j^2y_j^2\), \(F=0\), \(y^*=0\), \(\theta^*=\theta^0\), \(T_5=0\), \(R_0=0\). \([\![Q_0]\!]\le C\sup_kI_k^s\le CA^{43/320}\), so (H3) holds. \(\omega_j^{(0)}=V_j^0+g_j+v_j=V_j^0+h_j+2b_j|q_j|^2-b_j|q_j|^2=V_j+b_j|q_j|^2\), which is the exact frequency, and \(|q_j|e^{-\mathrm i\theta_j}\) is the exact torus.

**\(b=0\).** Then (1.1) is linear, and almost periodicity and localisation follow from the localisation of \(H_V\) alone. The method of the text does not apply: \(G_j=0\), so \(v_j=-G_j\xi_j\) is no coordinate. \(|b_x|\ge1\) and the common sign are used only for \(|G_j|=\sum_x|b_x|\varphi_j(x)^4\ge a_j^\beta\) in (5.5). From there they enter

* the coordinates (6.2), (6.4), and (6.5), i.e. \(\tau_j/|G_j|\ll a_j^{1+\kappa}\);
* Lemma 9, through \(|\partial_{v_j}u_j|=|u_j|/(2|G_j|\xi_j)\) and \(\partial_{v_j}h_x\), and Lemma 10 (2), (3);
* Lemma 11(a), through \(\tau_j/(G_j\xi_j^0)\);
* the coefficient \(1\) of \(v_j\) in \(\omega_j^{(0)}\), i.e. the twist in (H1).

The number \(1\) is a normalisation. If \(b_{\min}\le|b_x|\le b_*b_{\min}\), the substitution \(q\to b_{\min}^{-1/2}q\) replaces \(A\) by \(b_{\min}A\). So the statement improves for \(b_{\min}\to0\), in agreement with the linear case.

## 11. Second derivation of the most critical step (Section 9.2)

The text verifies (H1)–(H4) with the weight \(\mathcal W\), which contains \(g_0^2\), and with Lemma 1 of [A]. Here is a different proof: variational equations in the sup norm for (H1) and (H4), and a direct expansion for (H2) and (H3).

**Input** (only sizes and ranges).

* (i) \(F,Z\in\mathcal F_L\), \(\mathsf n_{k,3/2}(F)\prec I_ka_k^{2\kappa}\), \(\mathsf n_{k,3/2}(Z)\prec\nu_kI_ka_k^{2\kappa}\), \(Z\) without \(\theta\), and \([T_5]_{\mathcal W,11/8}\le3A^{20}\).
* (ii) \(F_B\) has logarithmic range and \(\mathsf n_{k,2}(F_B)\prec a_k^2\). \(\Theta_j:=\mathrm{ad}_{F_B}^{K_1+1}\mathcal J_j\) consists of monomials near \(j\) and has the size \(\prec a_j^{K_1+2}\).
* (iii) \(|\partial r_j/\partial v_i|\prec a_j^{1-\kappa}\), and this derivative is \(0\) if \(\{i,j\}\notin\mathcal R_{\ell_1}\) (Lemma 9(a)).

Let \(D_i=\partial_{v_i}=\tau_i^{-1}\partial_{\eta_i}\). For functions \(x_p\) of \(v\in\mathsf B\), belonging to the site \(p\), let

\[ M[x]_p=\tau_p\sum_i\sup_{\mathsf B}|D_ix_p| . \]

The supremum stands inside the sum, as in (H1) and (H4).

**Step 1 (a linear inequality).** Let \(\dot x=f(x,v)\), \(0\le t\le1\), with solutions in a domain where \(|\partial_{x_q}f_p|\le k_{pq}\). For fixed \(i\) the functions \(m_p(t)=\sup_v|D_ix_p(t;v)|\) satisfy

\[ m_p(t)\le m_p(0)+\sup|D_if_p|+\int_0^t\sum_qk_{pq}m_q(t')\,dt' . \]

The matrix \((k_{pq})\) does not depend on \(i\). So we may multiply by \(\tau_p\) and sum over \(i\). Let \(R_p=\sum_q\tau_pk_{pq}\tau_q^{-1}\), \(\Phi_p=\tau_p\sum_i\sup|D_if_p|\), \(M_\circ=\sup_p(M[x(0)]_p+\Phi_p)\). If \(\sup_pR_p\le1\), Gronwall's inequality in the sup norm gives \(M[x(t)]_p\le3M_\circ\), and, inserted once more,

\[ M[x(t)]_p\le M[x(0)]_p+\Phi_p+3R_pM_\circ\qquad(0\le t\le1). \tag{A} \]

No constant depends on \(\#\Lambda\).

**Step 2 (the vector fields).** For real \(\theta\) and \(|y_q|,|\eta_q|\le1\) all first and second derivatives of \(F\) in \((\theta,y,\eta)\) with one index \(p\) are at most \(C\sum_{\lambda\ni p}|F_\lambda||\lambda|^2\le C\,\mathsf n_{p,3/2}(F)\prec I_pa_p^{2\kappa}\). They vanish unless the other index has a logarithmic distance from \(p\), and there \(\tau_q\) and \(\tau_p\) agree up to \(\prec\). So for the vector field of \(F\) (components \(\pm I_p^{-1}\partial F\)) we have \(|f_p|,R_p,\Phi_p\prec a_p^{2\kappa}\). In the same way for \(F_B\) with \(\hat I\): \(|f_p|,R_p,\Phi_p\prec a_p^2/\hat I_p\prec a_p^{1-\kappa}\). In particular the orbits below stay in \(|y_q|\le1\), and \(R_p\le1\) for small \(A\).

**Step 3 (first normal form).** \(x(t)=\varphi_{F_B}^{-t}(\theta^0,0)\) starts at a point which does not depend on \(v\). So (A) gives \(M[x(t)]_p\prec a_p^{1-\kappa}\); in particular \(|\theta_p^1-\theta_p^0|,M[\theta^1]_p\prec a_p^{1-\kappa}\). From \(y_j^1=\pm I_j^{-1}\int_0^1\frac{(1-t)^{K_1}}{K_1!}\Theta_j(x(t),\eta)\,dt\) we get

\[ |y_j^1|,\ M[y^1]_j\prec I_j^{-1}a_j^{K_1+2}\bigl(1+\sup_{q,t}M[x(t)]_q\bigr)\prec a_j^3 . \]

**Step 4 (second normal form).** \((\theta^*,y^*)=\varphi_F^{-1}(\theta^1,y^1)\). Here \(M_\circ\le A^\kappa\) for small \(A\), and (A) gives

\[ |\theta_p^*-\theta_p^0|,\ |y_p^*|,\ M[\theta^*]_p,\ M[y^*]_p\prec a_p^{1-\kappa}+a_p^{2\kappa}+a_p^{2\kappa}A^\kappa\prec a_p^{2\kappa}. \]

*(H4)* is the statement \(M[\theta^*]_j\prec a_j^{2\kappa}\), and this is at most \(\frac1{16}\).

*(H1).* Since \(\zeta_j^{(2)}=I_j^{-1}(\partial_{y_j}Z)(y^*(v),\eta)\), the chain rule gives

\[ \sum_i\sup|D_i\zeta_j^{(2)}|\prec\tau_j^{-1}\nu_ja_j^{2\kappa}+\nu_ja_j^{2\kappa}\max_{p\text{ near }j}\tau_p^{-1}M[y^*]_p\prec a_j^\kappa+a_j^{3\kappa}. \]

By (iii) \(\sum_i\sup|D_ir_j|\prec a_j^{1-\kappa}\). The sum is at most \(\frac14\) for small \(A\).

**Step 5 ((H2) and (H3)).** Let \(Y_p=\max(\sup|y_p^*|,M[y^*]_p)\prec a_p^{2\kappa}\), so \(Y_p\le A^\kappa\). Then \(2^{-m_0}\sum_i\sup|D_iy_p^*|\le2^{-m_0}\tau_p^{-1}Y_p=g_{0,p}Y_p\). Let \(\lambda=(l,m,\alpha)\), \(m'\le m\), \(n=m-m'\), \(g_0(\lambda)=\max(1,\max_{\operatorname{supp}\lambda}g_{0,p})\). By the product rule

\[ \|(y^*)^n\eta^\alpha\|_0\le Y^n\Bigl(1+\sum_pn_pg_{0,p}+\sum_i\alpha_ig_{0,i}\Bigr)\le(1+|\lambda|)\,g_0(\lambda)\,Y^n . \]

The factor \(g_0\) occurs only once, because only one factor is differentiated. The coefficient of \(e^{\mathrm il\cdot\theta}y^{m'}\) in \(G\circ\mathsf S\) is \(\sum_{m\ge m',\alpha}G_\lambda\binom m{m'}(y^*)^{m-m'}\eta^\alpha\), and \(\sum_{m'}\binom m{m'}Y^{s(m-m')}e^{s|m'|}\le(e^s+A^{\kappa s})^{|m|}\le e^{\frac98s|m|}\). Hence

\[ [\![G\circ\mathsf S]\!]\le C\sum_{\lambda\ne0}\max_{j\in\operatorname{supp}\lambda}I_j^{-s}\;g_0(\lambda)^{1+s}\,|G_\lambda|^s\,e^{\frac54s|\lambda|}\le C\,[G]_{\mathcal W,\frac54}. \]

For \(G=T_5\) this is at most \(CA^{20}\). It proves (H2) and the \(T_5\)-part of (H3). For \(G=Z\) only \(l=0\) occurs, and \(k\in\operatorname{supp}m'\) implies \(k\in\operatorname{supp}\lambda\). As \(\mathcal W_k^\flat(\lambda)\prec1\) and \(g_0(\lambda)\prec g_{0,k}\) for these \(\lambda\),

\[ [\![(Z\circ\mathsf S)_{\ge2}]\!]\le C\sup_kI_k^{-s}\sum_{\lambda\ni k}\mathcal W_k^\flat(\lambda)g_0(\lambda)^s|Z_\lambda|^se^{\frac54s|\lambda|}\le C\sup_k\bigl(2^{-m_0}a_k^{\kappa/2}\bigr)^{1/10}\le CA^{0.06\kappa}\le2^{-0.4m_0}, \]

since \(g_{0,k}\nu_ka_k^{2\kappa}=2^{-m_0}a_k^\kappa\) and the losses are covered by \(a_k^{-\kappa/2}\). ∎

All exponents agree with those of the text. The derivation is complete. For (H1), (H4) and the main part of (H3) it uses neither Lemma 1 of [A] nor the weight \(\mathcal W\).

## 12. Exact and numerical checks (not part of any proof)

The programs are in `checks/fixed-hopping-audit-c`.

* `exponents.py` (exact rational arithmetic, \(d=1,2,3\)): all exponent relations of 4.1, 7, 8, 9 hold.
* `nf_test.py` (60 digits, 3 sites, polynomial algebra in \(u,\bar u,h\), random \(V,b,h,u\)): (5.6) and \(\{N_\lambda,F_B\}=Z_4-P\) hold up to \(10^{-60}\). \((N_\lambda+P)\circ\varphi_{F_B}^1-N_\lambda-Z_4\) has the order \(6\) in the amplitude, and \(8\) after subtraction of the part of degree \(6\). \(\mathcal J_j\circ\varphi_{F_B}^{-1}(u^0)\) minus the sum in (6.6) up to \(n=K\) has the orders \(4,6,8,10\) for \(K=0,1,2,3\). This confirms the signs in (4.9), (5.9), (6.6).
* `homol_test.py`: signs of Section 8; \((N_0+\varepsilon P)\circ\varphi_F^1=N_0+\varepsilon Z+O(\varepsilon^2)\) (ratios 4.03 and 4.02 when \(\varepsilon\) is halved).
* `dyn_test.py` (4 sites, true orbits): \(|u_j|^2\) varies by \(O(\varepsilon^4)\) (ratio 16.0), the actions \(\mathcal J_j\circ\varphi_{F_B}^{-1}\) of the normal form by \(O(\varepsilon^6)\) (ratio 64). \(F_B=0\) for \(T=0\).
* `freq_test.py` (4 sites, frequencies of true orbits by weighted averages): \(|\omega-(\lambda+Sh+B\xi)|=O(\varepsilon^4)\) (ratio 16), in agreement with (9.10).
* `jacobian_test.py` (4 sites): for fixed \(g,\theta^0\) the true frequencies satisfy \(\max|\partial\omega_i/\partial v_j-\delta_{ij}|=9.6\cdot10^{-3}\) for \(\varepsilon=0.1\) and \(2.4\cdot10^{-3}\) for \(\varepsilon=0.05\), i.e. \(O(\varepsilon^2)\). This is the mechanism behind (6.7) and (H1).

## 13. Limits of this audit

* I did not check Sections 2, 3 and the hypothesis (H). Of Sections 4 to 6 I checked what Sections 7 to 9 use.
* I compared Theorem 3 of [D] word by word and read its proof with the facts from Section 4 of [B]. I did not write a new proof of it.
* \(m_0\ge m_*\) alone forces \(A\le2^{-320m_*}\). The constants are extremely small. This is no objection to the statements.
