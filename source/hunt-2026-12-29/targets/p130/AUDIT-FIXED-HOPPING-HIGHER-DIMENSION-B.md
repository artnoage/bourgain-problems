*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`, Section 1 without 1.3, and Section 3, together with Sections 1 and 4 to 10 of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md` for \(d\ge2\); the other sections are the subject of `AUDIT-FIXED-HOPPING-HIGHER-DIMENSION-A.md`. The findings 1 to 5 are carried out in the published version (with the words "most data" in place of "almost all data" in the text for item 8). Finding 6 concerns `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`: the two remarks which are out of date are replaced there, and its published version already says that the preprint arXiv:2008.10171 was withdrawn. The programs and their outputs are in `checks/fixed-hopping-higher-dimension-audit-b`. sha256 of the original report: 030ca0b1c082f2dce7d2ff652fc8d4a3b05693febb9e2611800c402514932e86.*

# Audit B of `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`: Sections 1 (without 1.3) and 3, with Sections 1 and 4 to 10 of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`

[H] is the audited version of `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`, [G] is the audited version of `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`; [A], [B], [D], [Tor], [Eig] are named as in these texts.

**Question.** Is Theorem 2 of [G] proved in every dimension under (H), so that the Theorem of [H] follows from Proposition 3?

**Answer.** Yes. Sections 4 to 10 of [G] contain no hidden use of dimension one, and they use nothing about the Anderson model except (4.6). I found no error in a proof. The findings concern the wording and completeness of Sections 1.4, 1.5, 1.6 and 3 of [H] and the list of texts on which it depends.

**Verdict for part B as a whole: VALID WITH MINOR FIXES.**

Auditor: AI agent, 30 December 2026. An audit by an AI agent is not a check by a human.

## 0. What was checked

* Object: [H], sha256 9b779cc2...6557, and [G], sha256 785bb065...89b6. Both hashes were checked.
* Read completely: [H]; [G], Sections 1 and 4 to 11, with d = 2 and d = 3 in mind, Sections 4 to 10 three times; [A], Sections 2.1 to 2.4; [D], Section 2 (Theorem 3 with its proof); [B] = `NOTE-NLS-RANDOM-POTENTIAL.md`, Sections 4.1 to 4.4, because Section 2 of [D] is built on them.
* Taken as given: Proposition 3 of [H]. So [Tor], [Eig] and Section 2 of [H] were not audited here, and neither were Sections 2 and 3 of [G].
* I did not open any other report on these texts.
* Sources for 1.5: Bourgain and Wang, arXiv:0805.4632v1 (29 May 2008), was read. Bourgain's survey of 2004 could not be opened (see (g)).

## 1. Verdicts

| Item | Verdict |
|---|---|
| [G], 4.1 to 4.3: numbers, (4.3) to (4.7), (R1) to (R4), every d | VALID |
| [G], Lemmas 5, 6, 7 | VALID |
| [G], Lemmas 8, 9, 10 (first exclusion) | VALID |
| [G], Lemmas 11, 12, 13 | VALID |
| [G], Section 9 with Theorem D, (9.1) to (9.10) | VALID |
| [G], Lemmas 14, 15, 16 and Sections 10.3 to 10.5 | VALID |
| [G], Theorem 2, every d >= 1, under (H) | VALID |
| Quotations: [A], Lemmas 1 and 2; [D], Theorem 3 | VALID (hypotheses satisfied where they are used) |
| [H], 1.1 | VALID |
| [H], Theorem (1.2), given Proposition 3 | VALID |
| [H], Corollary | VALID |
| [H], 1.4 | VALID WITH MINOR FIXES (finding 4) |
| [H], 1.5 | VALID WITH MINOR FIXES (finding 2) |
| [H], 1.6 | VALID WITH MINOR FIXES (finding 1) |
| [H], Section 3 | VALID WITH MINOR FIXES (findings 3 and 5) |

## 2. Findings

All are minor. None touches a proof.

**1. [H], 1.6: the list of what is not settled is incomplete.** Three restrictions of the Theorem are missing. Suggested text:

> 7. *Slower decay.* The profiles decrease at least like \(w_x^{-M_0}\), and \(M_0\ge400(56d+41)\) is very large. For \(\mathfrak a_x=w_x^{-M}\) with \(d<M<M_0\) nothing is proved.
>
> 8. *Given data and other laws of the data.* The statement is about almost all data for the product measure of Section 1.1, jointly with the potential. For a prescribed sequence (for example \(z_x=1\) for all \(x\)) and typical \(V\), and for other laws of \(z\) (Gaussian, or dependent on \(V\)), nothing is claimed.
>
> 9. *The size of the data.* \(A_0\) is not explicit. It depends on \(W\), and nothing uniform is claimed for \(W\to32d^2\) or \(W\to\infty\). In the normalisation (8) this means \(A'|\delta|\le|\varepsilon|A_0\) with \(A_0\) depending on \(\varepsilon\). So the range \(|\varepsilon|\ll A'|\delta|\) is not covered.

In item 4 one can add that hopping of infinite range is excluded already by Theorem 2 of [G].

**2. [H], 1.5: two restrictions should be repeated where the questions are answered.** The sentences are true, but a reader can take them for more than they say.

* P130: "polynomial decay" usually includes all powers. After "for every \(\varepsilon\ne0\) on \(\mathbb Z\)" add: "The profile may decrease like \(|x|^{-M}\), but only with \(M\ge M_0\), a very large number (Section 1.4)."
* P189: Bourgain and Wang take \(\varepsilon\) and \(\delta\) as independent small numbers. After "typical small data of the class in Section 1.1" add: "(in the normalisation (8): \(A'|\delta|\le|\varepsilon|A_0\), where \(A_0\) depends on \(\varepsilon\))".

**3. [H], Section 3: "The following list contains all places" is not literally true.** I checked the missing places for general d; they are harmless. Either write "the main places", or add:

* 6.3: the number of the \(\eta_j\) in \(h_x\) is \(\prec1\) by (R3).
* 8: in Lemma 6 and (8.3) the number of sites at a logarithmic distance from \(k\) is \(\prec1\) by (R3). The present item names only \(K_2\).
* 10.3: \(\sum_xa_x^{1-6\beta}<\infty\) gives the continuity of \(\mathcal K\) in \(\ell^2(\mathbb Z^d)\).
* 10.4: sums over \(i,x\in\mathbb Z^d\) with rates of at least \(\gamma_0/8\) in (10.3), (10.7), (10.8) and in the proof of (d), see (4.4).

**4. [H], 1.4: the quantifiers are missing in the second and third example.** Add "for \(A\le A_0\) and all \((V,z)\) outside of the exceptional set of the Theorem", in particular before (9).

**5. [H], "Texts that are used", Section 0 and 4.3: one text is not named.** Theorem 3 of [D] uses Sections 4.1 to 4.4 of [B] (`NOTE-GIVEN-DATUM.md`, "Conventions" and 2.1). [B] is not mentioned in [H]. I read these sections: \(\Lambda\) is an arbitrary finite set, the constants are absolute, and they quote nothing that depends on a dimension. Add one sentence.

**6. Remarks on [G] (no change needed for the proof).**

* Lemma 11(b): \(C(1+R)^{3d}\) monomials are enough. The summands \(2d\) in \(C_0\), \(K_1\), \(K_2\) are superfluous, because \(M_0\ge200d\) already makes \(\sum_xa_x^p\) finite for \(p\ge\frac1{128}\). See Section 5.1 below.
* The remark at the end of 1.3 and item 5 of Section 11 ("For \(d\ge2\) Theorem 2 is a conditional result") are out of date for \(W>32d^2\).
* Outside of my part: Section 12 quotes H. Cong and Y. Shi, arXiv:2008.10171v1, as a result. This preprint was withdrawn on 6 March 2023 (v2). The comment on arXiv says that "the derivatives estimates on page 19 can not be obtained without any prior estimates of type H^a for small a>0". The sentence in [G] should be removed or marked.

## 3. Nine groups of questions, (a) to (i)

**(a) Dimension one.** In Sections 4 to 10 there is no reference to formulas (2.x), (3.x), to Lemmas 1 to 4 or to a proposition of [G]. "(2.2)" in 9.1 belongs to [D], "Lemma 1, 2" and "Sections 2.2-2.4" in 7.1 belong to [A]. The word "interval" occurs only for intervals of potential values and of real parameters. No order of the sites is used. Diameters and (R1) to (R4) need only the triangle inequality and (4.3). Lemmas 1 and 2 of [A] hold for every finite index set and every family \(0<\mathsf I_k\le1\), which is true for \(I_j\) and \(\hat I_j\). Theorem 3 of [D] holds for every finite \(\Lambda\) and every \(I_j>0\), with an absolute \(m_*\). All sums and counts are in the table of Section 4.

**(b) The use of (H).** (H) is used once, in 4.2, with \(t=A^{-\beta/(4K_0)}\). After that only the three inequalities (4.6) are used: for \(V^0\) in Sections 5 to 9, and for \(V\) and \(V^0\) in Lemma 16. Sections 6 and 10 use in addition only that the \(V_x\) and \(z_x\) are independent and uniformly distributed, and that \(T\) is real, symmetric, bounded and of finite range. There is no Wegner or Minami estimate, no localisation theorem in infinite volume, and no independence at a distance. The basis for \(H_V\) comes from the compactness argument of Lemma 14. Its completeness follows from \(\sum_j\varphi_j(x)^2=1\) by dominated convergence.

**(c) The constants.** The order of the choices is: \(s,\kappa,n_*\); then \(K_1,K_2\) (from d); then \(\ell_0,\ell_1,\ell_2,n_{\max},L\); then \(\ell_*\); then \(\beta\) (from the numbers \(C'\), which depend only on d); then \(M_0=\max(4K_0/\beta,200d)\), \(C_0\), \(\rho_0=\beta/(\ell_*C_0)\); at last \(A_0\). There is no circle. (R1) to (R4) contain \(\beta\) and \(\ell_*\) before these are fixed in 10.5. This is legitimate, because the integers that determine them do not depend on \(\beta\), \(K_0\) or \(\gamma_0\). \(C'\) does not depend on \(K_0\), since \((1+\ell\varrho_k)^{K_0}\le Ca_k^{-\beta}\) with \(K_0\) only in \(C\). With \(K_0=56d+41\), \(M_0\) depends only on d, and \(\rho_0\) only on d and W. \(C_1\) and \(A_0\) depend on \(d,W,b_*,C_{\mathfrak a}\), and \(c_1\) can even be chosen depending only on d: the exponents are \(\beta c_H/(4K_0)\) from (4.7) and numbers from Lemma 10, (9.6) and 10.2, and \(c_H=1\).

* Large W: nothing fails. The cap \(\gamma_0\le1\) is required by (H) and only weakens the statement. \(Wa_x^{-1-\kappa}\ge1\), needed in 6.1, is automatic for \(W>32d^2\).
* W close to \(32d^2\): \(\gamma_0\to0\), so in the proof \(C_0\to\infty\), \(\rho_0\to0\), \(A_0\to0\). For every fixed W all conditions can be satisfied.

**(d) The assertions.** (5), (6), (7) and (a) to (d) agree with Theorem 2 of [G]. The factor \((3R_x)^{2d}\): \(\sqrt2(2R+1)^d\) plus a small term is at most \((3R)^d\) for large R, since \(\sqrt2(\frac23)^d<1\) for every d. The second inequality in (5) needs \((3R_x)^{2d}Ca_x^{1-10^{-4}}\le a_x^{99/100}\), which holds for small A. The lower bound uses \(|\mathsf J|\le(2r+1)^d\), \(\sum_{|y-x|>2r}e^{-\gamma_0|y-x|/2}\le Ca_x^2\) and \(2-2\beta>\frac74\). (6) follows from (10.8), since \(2+\kappa>\frac12+1+\kappa\). (7) has the errors \(a_j^{5/4}\), \(a_j^{2+2\kappa}\), \(a_j^{2+\kappa}\) up to small losses, and \(\frac98<\frac54\).

**(e) The Corollary.** The good set is a Borel set (Lemma 14), so Fubini applies. \(\mathbb P_V\{\mathbb P_z(\text{bad})>A^{c_1/3}\}\le C_1A^{2c_1/3}\), and this is summable over \(A=2^{-n}\). The second assertion follows from \(\sum_nC_12^{-nc_1}<\infty\), with the same z for all n. Correct.

**(f) The examples.** Large power: \(a_y\le(1+R_x)^Ma_x\) and \(1+R_x\le3R_x\) give the exponent \(M+2d\). The majorant of \(\sum_xw_x^{2\mathsf s}|q_x|^2\) converges exactly for \(\mathsf s<\frac{M-d}2\). The second moment is finite since \(M_0\ge200d>d+2\), and also for every other profile, since \(0.99\cdot200d-2>d\). Slow exponential and (9): correct, \(\sum_xa_x^{99/100}<\infty\). \(M_0\ge400(56d+41)\) means at least 38800, 61200, 83600 for d = 1, 2, 3.

**(g) The two questions.** Bourgain and Wang, (1.4), ask: "if \(u(0)\in\ell^2(\mathbb Z^d)\), \(\forall\kappa\), can one find \(R\), such that \(\|u(t)\|_{\ell^2(\{\mathbb Z\backslash[-R,R]\}^d)}<\kappa\), \(\forall t\)?" The paraphrase in 1.5 is right. It uses the complement of \([-R,R]^d\), which contains the region written there, so (9) gives the stronger statement. The survey of 2004 could not be opened: the publisher's version is closed, and the Math-Net.Ru server does not answer from this machine. The two quotations agree with the records in the repository (`source/catalog/zb_2000_2007.md`, ZC-036 and ZC-038). I could not check them, nor the words "in the case \(\varepsilon=0\)", against the original. The statements in 1.5 are not stronger than what is proved; see finding 2 for two missing restrictions.

**(h)** See finding 1. I found nothing wrong in the six items that are there. In item 2 one can add that the exceptional set depends also on \(b\), \(\mathfrak a\) and \(\alpha_0\), as [G] says in 1.2, item 3. The statement in item 5 about the hypotheses of [Tor] and [Eig] was compared only with the quotations in Section 4 of [H].

**(i) Attempts to break the Theorem (d = 2).** No contradiction.

* \(T=0\) (not covered by [H], but by [G] if (H) holds): (5) to (7) are consistent, (7) is exact.
* Very large W: two neighbours with nearly equal potential have eigenfunctions with values about \(2^{-1/2}\) on both sites. (c) allows this as soon as \(a_j^{-1/100}\ge e\). The exchange of mass stays inside of the ball of radius \(R_x\).
* Resonances far away: \(|V_x-V_y|<a_x^p\) for a neighbour y has a summable probability if \(pM_0>d\). So no argument with infinitely many resonant pairs applies. For data without decay it would.
* Non-radial profiles: a valley of the profile is at most as steep as \(e^{-\rho_0|x|}\), and \(e^{\rho_0R_x}=a_x^{-8\rho_0/\gamma_0}\) with \(8\rho_0/\gamma_0\le10^{-4}\). This is exactly what (5) needs.
* Large \(C_{\mathfrak a}\): only \(A_0\) becomes smaller.
* \(\alpha_0=0\): \(|q_x(0)|^2<a_x^{3/2}\) for some x has at most the probability \(\sum_x2a_x^{1/2}\). The second part of (6) fails for a given j with probability about \(\frac14a_j^{1/32}\) in the case \(T=0\); the sum over j is finite, since \(M_0/32>d\).

## 4. Sums over sites and numbers of sites for general d

\(M_0\ge200d\) is used throughout. \(C\) depends on d, \(\gamma_0\), \(C_{\mathfrak a}\) and the exponents.

| Place in [G] | Bound for general d | Result |
|---|---|---|
| 1.1 | \(\sum_xa_x\le CA\sum_xw_x^{-M_0}\), \(M_0>d\) | ok |
| 4.1 | \(\#\{\lvert j\rvert=n\}\le2d(2n+1)^{d-1}\); \(\sum_ja_j^p\le CA^p\) for \(p\ge\frac1{128}\), as \(pM_0\ge1.56\,d\) | ok |
| (4.4) | \(\sum_{z\in\mathbb Z^d}e^{-(\gamma-\lvert p\rvert\rho_0)\lvert z\rvert}\), \(\lvert p\rvert\rho_0\le10^{-3}\gamma_0\le\gamma/10\) | ok |
| (R3) | \((2\ell\varrho_k+1)^d\le Ca_k^{-\beta}\) | ok |
| Lemma 5 | pairs of monomials: at most \((3m)^{n+n'}\), \(m=(20(\ell+\ell')\varrho_k+1)^d\) | ok |
| Lemma 6 | at most \((2\ell\varrho_k+1)^d\) sites j | ok |
| (5.3) | \(\sum_xe^{-\gamma_0S(x)}\le Ce^{-\gamma_0\operatorname{diam}\mathsf A/2}\), as \(S(x)\ge\operatorname{diam}\mathsf A\) and \(S(x)\ge\lvert x-i\rvert\) | ok |
| (6.1) | (4.4) with \(p=\frac12\) | ok |
| Lemma 8 | \(\sum_xe^{-\gamma_0(\lvert i-x\rvert+\lvert j-x\rvert)}\le C\); exponent \(\gamma_0C_0/2\ge600\) | ok |
| (6.4), Lemma 9 | at most \((2\varrho_x+1)^d\) sites; number of monomials \(\prec1\) | ok |
| 6.5 (1) | distance to the maximum at most \(\frac{3\beta}{2\gamma_0}\log\frac1{a_j}\); \(\sum_ja_j^{1/64}\), \(M_0/64\ge3.1\,d\) | ok |
| 6.5 (2) | (4.4); \(8\sum_xa_x^{1/4}\) | ok |
| 6.5 (3), volume | \(\prod_x(1+4a_x^{1/64})(1+4a_x^{1/32})\le\exp(8\sum_xa_x^{1/64})\le2\) | ok |
| 6.5 (3), count | number of l at most \(((2L+1)(2L\varrho_j+1)^d)^L\prec1\); \(\sum_ja_j^{1/8}\), \(M_0/8\ge25d\) | ok |
| Lemma 11(a) | number of the sets \(\mathsf A\) that reach k: \(\prec1\) by (R3) | ok |
| Lemma 11(b), \(P^>\) | at most \(C(1+R)^{3d}\) monomials for k, R; \(\sum_R(1+R)^{4d}e^{7\rho_0R-\gamma_0R/40}<\infty\); \(\sum_ka_k^{23+2d}\) | ok |
| Lemma 11(b), \(T_2\) | \(\sum_ka_k^{-3n_*+K_1/10}\le\sum_ka_k^{23+2d}\) | ok |
| Lemma 12, (8.3) | number of the sites j that reach k: \(\prec1\) | ok |
| (8.5) | \(\sum_ka_k^{-3n_*+(K_2+1)\kappa/5}\le\sum_ka_k^{23+2d}\) | ok |
| 9.2 | \(\mathbb Z^J_{\rm fin}\) is countable; no further use of the lattice | ok |
| (9.10) | sums over \(x,m\in\mathbb Z^d\); exponent \(\gamma_0C_0/8\ge150\) | ok |
| 10.1 | \(\sum_ja_j^{-2\beta}e^{-2\gamma_0\lvert x-j\rvert}\), \(\sum_ia_i^{1-6\beta}e^{-\gamma_0\lvert i-j\rvert}\), uniform in N; \(\mathcal L_X\) finite as \(I_i\to0\) | ok |
| 10.2 | \(\sum_x2a_x^{1/2}\le CA^{1/2}\) | ok |
| 10.3 | \(\sum_xa_x^{1-6\beta}<\infty\); \((2R+1)^d\); \((2r+1)^d\) | ok |
| 10.4 | at most \((2\varrho_i+1)^d\) sites k; tails with exponents \(\gamma_0C_0/2\ge600\), \(\gamma_0C_0/16\ge75\); sums over \(i,x\in\mathbb Z^d\) | ok |

## 5. Second derivations

### 5.1 Lemma 11(b) for \(P^>\), with a sum over x in place of k and R

\([\cdot]_{\mathcal W,2}\) is subadditive, also if a coefficient is split into summands. \(P^>\) is the sum of the following terms.

* \(\frac12b_x\varphi_{j_1}\varphi_{j_2}\varphi_{j_3}\varphi_{j_4}(x)\,u_{j_1}u_{j_2}\bar u_{j_3}\bar u_{j_4}\) with \(\{j_1,\dots,j_4\}\notin\mathcal R_1\).
* \(\varphi_i(x)\varphi_j(x)\,h_xu_i\bar u_j\) with \(\{x,i,j\}\notin\mathcal R_1\).

Let \(\tau\) be the sum of the distances from x to the sites \(j_1,\dots,j_4\), respectively \(i,j\). It is at least the diameter of the support.

1. *\(\tau\) is large.* Some k in the support has \(\tau>\varrho_k=C_0\log\frac1{a_k}\), and \(\log\frac1{a_k}\ge\log\frac1{a_x}-\rho_0\tau-\log C_{\mathfrak a}\) by (4.3). As \(C_0\rho_0=\beta/\ell_*\le\frac1{100}\), we get \(\tau\ge\frac{100}{101}C_0(\log\frac1{a_x}-\log C_{\mathfrak a})\). With (4.8) \(e^{-\gamma_0\tau/20}\le Ca_x^m\), \(m=\frac{200}{101}(3n_*+24+2d)\ge59.6\).
2. *Weights.* \(\mathcal W(\mathsf A)\le\max_{\mathsf A}a^{-2.76}\), since \(\frac1{10}\cdot\frac{43}{32}+2\cdot\frac{42}{32}<2.76\). The monomials in \((\theta,y,\eta)\) contain the sites above and, for the second kind, at most one site \(i'\) with \(\{i',x\}\in\mathcal R_1\). For all of them \(a^{-1}\le Ce^{\rho_0\tau}a_x^{-1-\beta}\). So \(\mathcal W\le Ce^{3\rho_0\tau}a_x^{-2.8}\).
3. *Coefficients.* The s-th power is at most \(Ce^{\rho_0\tau}a_x^{-4s\beta}e^{-\gamma_0\tau/10}\), and the series of a monomial has a quasi-norm of at most C by part (a).
4. *Together.* One term contributes at most \(Ca_x^{m-2.81}e^{4\rho_0\tau-\gamma_0\tau/20}\le Ca_x^{56}e^{-\gamma_0\tau/25}\). Hence

\[ [P^>]_{\mathcal W,2}\le C\sum_xa_x^{56}\Bigl(\sum_{z\in\mathbb Z^d}e^{-\gamma_0|z|/25}\Bigr)^4\le CA^{56}\le A^{20}. \]

The dimension enters only through two convergent sums. Without the summand \(2d\) in \(C_0\) the exponent is still larger than 50.

### 5.2 Lemma 10(3), with an average in place of the division into intervals

Fix l and j as in the text. Let \(\Phi^\tau\) add \(\tau\) to \(v_j\) and keep g, \(\theta^0\) and the other \(v_i\). This means \(\xi_j\to\xi_j-\tau/G_j\), \(h_x\to h_x+2b_xS^\le_{jx}\tau/G_j\). In the coordinates \((h,\xi,\theta^0)\) it is a translation, so it preserves the volume.

By the estimates in the text \(\Phi^\tau(\mathcal E_l)\subset\mathcal U^+\) for \(|\tau|\le\mathsf t_j\), and along these orbits the derivative of \(l\cdot\omega^B\) has a constant sign and a modulus of at least \(\frac12\).

For \(p\in\mathcal U^+\) let \(\Theta(p)=\{\tau:|\tau|\le\frac12\mathsf t_j,\ \Phi^\tau(p)\in\mathcal E_l\}\). If \(\tau_0\in\Theta(p)\), all \(\Phi^\tau(p)\) with \(|\tau|\le\frac12\mathsf t_j\) are of the form \(\Phi^{\tau'}(\Phi^{\tau_0}(p))\) with \(|\tau'|\le\mathsf t_j\). So \(l\cdot\omega^B\) is monotone there with a slope of at least \(\frac12\), and \(|\Theta(p)|\le8\nu(l)\). Therefore

\[ \mathsf t_j\operatorname{Vol}(\mathcal E_l)=\int_{|\tau|\le\mathsf t_j/2}\operatorname{Vol}(\Phi^{-\tau}\mathcal E_l)\,d\tau\le\int_{\mathcal U^+}|\Theta(p)|\,dp\le8\nu(l)\operatorname{Vol}(\mathcal U^+)\le16\nu(l)\operatorname{Vol}(\mathcal U). \]

So \(\mathbf P(\mathcal E_l)\le16\nu(l)/\mathsf t_j\prec a_j^{7/32}\), as in [G]. There are \(\prec1\) vectors l for every j, and \(\sum_{j\in\mathbb Z^d}a_j^{1/8}\le CA^{1/8}\). The positions of the sites enter only through \((2L\varrho_j+1)^d\) and through the sums \(\sum a_x^{1/64}\) and \(\sum a_j^{1/8}\).

## 6. Computations (no proof)

The programs and their outputs are in `checks/fixed-hopping-higher-dimension-audit-b`.

* *Exponents.* The two identities in (4.2) and 29 inequalities between exponents from Sections 4 to 10 of [G], from 1.4 of [H] and from Section 5.1 above were checked in rational arithmetic for d = 1, 2, 3, 4, 10. No failure.
* *Identities.* On a 3 x 3 box with W = 200: (5.6), (6.3) and \(\{N_\lambda,F_B\}=Z_4-P^\le\) hold up to \(10^{-15}\). The remainder in (5.9) scales with the sixth power of the amplitude.
* *Dynamics.* Equation (1) with \(b_x=1\) on boxes of \(\mathbb Z^2\) (W = 200, 25 and 49 sites) and \(\mathbb Z^3\) (W = 400, 64 sites), with random data, also with nearly equal potentials planted at two neighbours or at the corners of a unit square. The times are 200 to 400, and 20000 in four long runs. The profile exponents are 4 and 6, far below \(M_0\).
  * The solutions keep their profile: \(\sup_t|q_x|^2/a_x^{99/100}\) was at most 17, while \((3R_x)^{2d}\) is larger than \(10^6\).
  * The error of (7), divided by \(a_j^{9/8}\), was below 0.3 for all j in 39 of 43 short runs. The other four are near resonances, and there it decreases with A. For a planted pair in \(\mathbb Z^2\) the maximum over j was 25, 1.6, 0.20 for \(A=10^{-1},10^{-2},10^{-3}\). For one potential in \(\mathbb Z^3\) two eigenvalues, with labels at the distance 1, differed by accident by \(1.4\cdot10^{-3}\) (and by \(0.8\cdot10^{-3}\) after two potentials near the origin had been changed). The two short runs with these potentials, at \(A=10^{-2}\), are too short to resolve this frequency (values 71 and 35). Long runs with the first one gave 7.7, 3.1, 1.2, 0.44 for \(A=10^{-3},3\cdot10^{-4},10^{-4},3\cdot10^{-5}\). Such potentials are the ones which (4.6) excludes for the larger A.

## 7. Decisive points of the line-by-line check

All for general d. The numbers of the formulas are those of [G].

* 4.2: \((tw_j)^{K_0}\le Ca_j^{-\beta/4}\), because \(K_0/M_0\le\beta/4\). So (4.6) holds with probability at least \(1-C_HA^{\beta c_H/(4K_0)}\).
* (5.6): the terms with \(\mathbf a=\mathbf a'\) have exactly the coefficients (5.4), with the factor \(2-\delta_{ij}\).
* Lemma 7: only divisors \(l\cdot\lambda\) with \(|l|\in\{2,4\}\), \(\sum_il_i=0\) occur, as in (4.6). \(F_B\) is real, and \(\{N_\lambda,F_B\}=Z_4-P^\le\).
* Lemma 8: every x that contributes has \(|i-x|+|j-x|>\frac12\min(\varrho_i,\varrho_j)\).
* Lemma 9: \(|u_j^{-1}\partial u_j/\partial v_j|\prec a_j^{-1-\kappa}\), so \(\partial r_i/\partial v_j\prec a_j^{1-\kappa}\).
* Lemma 10: the exceptional probabilities have the exponents \(\kappa\), \(\frac14\) and \(\frac7{32}\) per site.
* Lemma 11(a): the binomial series converges, since \(2^{-3/2}e^{1/5}<0.44<\frac12\).
* Lemma 12: \(I_k^2=\nu_kI_ka_k^{2\kappa}\) and \(a_k^3\le\nu_kI_ka_k^{4\kappa}\). In (7.10) \(n_*-1-2\kappa=\frac5{16}\).
* Lemma 13: the terms of order \(q\le K_2\) add up to \(Z^{(q)}\). The divisors are at least \(2\nu(l)\) at one point of the box, and they vary by \(\prec\nu_ja_j^\kappa\).
* 9.2: (H1) \(a_j^{1-\kappa}\) and \(a_j^\kappa\). (H2) \(CA^{20}\le A^{\kappa/20}\). (H3) \(CA^{0.06\kappa}\le A^{0.04\kappa}\). (H4) \(a_j^{2\kappa}\). All up to small losses.
* (9.9), (9.10): \(10\kappa>\frac14\). The largest error in the frequencies is \(a_k^{21/16}\), and \(\frac{21}{16}>\frac54\).
* Lemma 14: dominated convergence with (10.1), uniformly in N. The set \(\mathcal L_X\) is finite, because \(I_i\to0\) for \(|i|\to\infty\).
* Lemma 15: \(\mathbf P\) has a constant density in \((g,v,\theta^0)\), so (9.6) can be summed over the boxes \(\mathsf B\).
* Lemma 16: two values of k for one i are impossible, since \(a_i^{\beta+\beta^2}(1+2\varrho_i)^{-K_0}\) is much larger than \(a_i^{2\beta}\).
