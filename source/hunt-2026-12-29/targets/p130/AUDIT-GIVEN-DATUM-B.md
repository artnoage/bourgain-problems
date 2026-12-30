*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-GIVEN-DATUM.md`, Sections 0, 1.1 to 1.3, 3, 4, 6 and 7. The findings F1 to F6, F8 to F10, F12 and F13 are carried out in the published version. F7 and the example in group (a) of Section 2 are added there as item 9 of Section 6. F11 is a remark on notation and is not carried out. The quotation which is named in Section 5 as not verified is replaced by the sentence of the abstract. The programs are in `checks/given-datum-audit-b`. sha256 of the original report: 51d90935aec3496bc7cf3bd918531de0d12403b344d606c3a74fb5536fb16232.*

# Audit B of `NOTE-GIVEN-DATUM.md`: Sections 1.1 to 1.3, 3, 4, 6 and 7

Object: the audited version of `NOTE-GIVEN-DATUM.md`, sha256 c8d4eb3019274bd119eeab5fe74fbc34185a724e0270d40d37e5d0623ee15906. Date of the report: 30 December 2026.

"D" is the text under audit, [A] and [B] are its companions `RESULT.md` and `NOTE-NLS-RANDOM-POTENTIAL.md`, "l." gives line numbers of the audited version of D. Theorem 3 is taken as given; it is a subject of `AUDIT-GIVEN-DATUM-A.md`.

## 0. Verdict

**The part as a whole: VALID WITH MINOR FIXES.** I found no gap and no error in any statement, constant or proof of my part. The fixes concern sentences in Sections 0, 1.3, 6 and 7, and two short additions to the proofs (F6, F12). Two fixes should be made in any case:

* **Credit (F2, F13).** The analogue of Theorem 1 of D (a given datum, most parameters) is contained implicitly in the paper of Biasco, Corsi, Gentile and Procesi, for Gevrey data and a convolution potential. D says only that the type of Corollaries 1 and 2 is not new. And "the first result of this kind for a partial differential equation" is right only for equations which are not integrable.
* **A wrong sentence (F1).** "The results here do not imply those of [A] and [B]" is not right for Theorem 1 of [A], which is a special case of Theorem 1 of D.

| Item | Verdict |
|---|---|
| Theorem 1 (given Theorem 3) | VALID |
| Corollary 1, (a) and (b) | VALID |
| Proposition 1, (a) and (b) | VALID |
| Lemma 3.1 | VALID |
| Lemma 3.2 | VALID |
| Lemma 3.3 | VALID |
| 3.3 first exclusion, 3.5 weights, 3.7 non-resonance, 3.8 torus through the point | VALID |
| 3.6 use of Theorem 3 | VALID (a half-sentence is missing, F12) |
| 4.1 limit, 4.2 proof of Theorem 1, 4.4 proof of Proposition 1 | VALID |
| 4.3 proof of Corollary 1 | VALID (a sentence on measurability is missing, F6) |
| Section 0, and the text of 1.1 to 1.3 outside the statements | VALID WITH MINOR FIXES (F4, F5) |
| Section 6 | VALID WITH MINOR FIXES (F1) |
| Section 7 | VALID WITH MINOR FIXES (F2, F3, F8, F9, F10, F13) |

For systems which are not integrable I found, in the literature up to 30 December 2026, no theorem which gives almost periodicity of the solution with a *given* datum of slow (polynomial) decay. For some integrable equations such theorems are known (F13).

## 1. Findings

No finding touches the mathematics of a theorem, lemma or corollary. "Minor" means that a sentence should be changed, "trivial" that a word or half a sentence is missing.

### F1 (minor). Section 6, l.684, last sentence: wrong, but an understatement

"The results here do not imply those of [A] and [B]." For Theorem 1 of [A] this is not right. Let \(I\) satisfy (1.2) of [A] and put \(z_j^0=I_j^{1/2}\). Sites at distance at most \(2R\) are joined by at most \(2R\) steps of length one, so \(M_j\le C_0^{2R}I_j\) and \((M_j^{r+1}/I_j)^\vartheta\le C_0^{2R(r+1)\vartheta}I_j^{r\vartheta}\). Hence (1.2) of D holds with \(C_0^{2R(r+1)\vartheta+1}\) in place of \(C_0\), and Theorem 1 of D gives (i) to (v) of Theorem 1 of [A], with the same probability and with the exponent \(\frac25\) in place of \(\min(1-\vartheta,\frac25)\). Nothing is lost: by item 8 of `CORRECTIONS.md` the actions in [A] are prescribed only up to a relative error. The sentence is right for Theorem 2 of [A] and for Theorem 1 of [B], where the actions of the torus are exactly the prescribed numbers.

*Text:* "Theorem 1, applied to \(z_j^0=I_j^{1/2}\), contains Theorem 1 of [A], where the actions are prescribed only up to a relative error, with the exponent \(\frac25\) in place of \(c\): under (1.2) of [A] we have \(M_j\le C_0^{2R}I_j\), so (1.2) of the present text holds with another \(C_0\). It does not contain Theorem 2 of [A], nor Theorem 1 of [B], where the actions of the torus are exactly the prescribed numbers."

### F2 (minor, the most important change). Section 7, l.710 and l.712: incomplete credit

D describes Theorems 2.3 and 2.11 of L. Biasco, L. Corsi, G. Gentile and M. Procesi, [arXiv:2412.02648v2](https://arxiv.org/abs/2412.02648v2) (25 January 2025). The paper contains more.

* Lemma 6.2 (p. 34), inequality (6.3), bounds the measure of the bad potentials for *every fixed* datum \(W\) in the closed ball of radius \(\frac12\) of \(\mathtt g(s,\alpha)\); some \(W_j\) may vanish. The proof varies only the coefficient \(V_{i_0}\), with the lower bound \(\frac12\) for the slope, which is uniform in \(W\) and \(\nu\). (Therefore the restriction \(\delta<\delta_0\) in the lemma is not needed: two values of \(V_{i_0}\) at which the modulus is at most \(\delta\) have a distance of at most \(4\delta\).) So the sum over \(\nu\) in the proof of Proposition 6.4 (p. 35) can be taken for fixed \(W\). It follows, for \(|\varepsilon|\) small enough depending on \(\gamma\), that for every given \(W\) the pair \((V,W)\) lies in \(\Gamma_N(\gamma)\) for all \(V\) outside of a set of measure at most \(C_*\gamma\). For such pairs "the function (5.2) is an almost periodic solution to the Cauchy problem (2.1)" (p. 32, after (5.20)), i.e. the solution with \(u(0)=W\). This is the analogue of Theorem 1 of D. It is not stated there as a theorem.
* Theorem 2.9 (p. 12): for every given sequence of radii \(\varrho_k\to0\) which decreases fast enough there is a set of potentials of full measure for which the relative measure of the good data in the balls of radius \(\varrho_k\) has the lower limit \(1\). This is the analogue of Corollary 1(b).

*Text for l.710:* "Their estimate of the small divisors (Lemma 6.2, p. 34, (6.3)) holds for each fixed datum \(W\) of the ball, also if some \(W_j\) vanish. Summed over \(\nu\) as in the proof of their Proposition 6.4 (p. 35) it shows that for every given datum of this class the solution is almost periodic for most potentials. This is not stated there as a theorem, but it is the analogue of our Theorem 1. Their Theorem 2.9 (p. 12) is the analogue of Corollary 1(b)."

*Text for l.712:* see the end of F13, where the changes of F2 and F13 are combined.

### F3 (minor). Section 7, l.708 and l.712: a remark of Pöschel should be mentioned

J. Pöschel, Commun. Math. Phys. 127 (1990), 351–393, Section 4 (p. 20 of the author's copy), considers "a lattice of identical harmonic oscillators with nearest neighbour couplings", \(H=\frac12\langle I,I\rangle+\sum_iP_{A_i}\), where the initial actions take the place of the random frequencies. He writes: "if \(\lambda>2\), then there are real analytic invariant tori localized like \(I_i^o\sim e^{-\log^\gamma|i|}\) and filling a set of positive measure. This improves the results in [36]." ([36] is a preprint of M. Vittot and J. Bellissard from 1985; I have not seen it.) This is a remark without details, and "positive measure" is less than "nearly full measure". But it is an early statement on a set of tori of positive measure for a lattice, and l.712 lists what is new for lattices.

*Text:* "Pöschel also remarks (Section 4, without details) that for a lattice of identical rotators with nearest neighbour couplings there are tori localised like \(e^{-\log^\gamma|i|}\) which fill a set of positive measure."

### F4 (trivial). Section 1.3, l.94

"In the situation of (b) the solution is almost surely not \(\eta\)-regular for any \(\eta<\frac1{96}\)." In the first alternative of (b) \(x_j=0\) may have positive probability, and "\(\eta\)-regular" is defined only for data without zero components. *Text:* add "if \(x_j\ne0\) almost surely for all \(j\)".

### F5 (trivial). Section 0, l.10

*Text:* "with independent \(x_j\) which satisfy two moment conditions, for instance complex Gaussian variables".

### F6 (trivial). Section 4.3, l.608 to l.622: measurability of the set in Corollary 1

Corollary 1 speaks about the \(\mathbf m\)-measure of the set of the \(z^0\) whose solution is not regular. The proof shows that this set is contained in the section of \(\mathcal A_\varepsilon^c\), so the estimates hold in any case for the outer measure. *Text to be added after "Measurability":* "For small \(\varepsilon\) (iv) and (v) follow from the other conditions. So, up to the null set of the unbounded data, the set of the \(z^0\) with an \(\varepsilon^{1/6}\)-regular solution is for every \(v\) the section of an analytic set (defined like \(\mathcal A_\varepsilon\), with \(|\omega_j-v_j|\le\varepsilon^{1/6}\)), hence measurable with respect to the completion of \(\mathbf m\)."

### F7 (remark, no error). Condition (1.2) is slightly stronger than the proof needs

Every monomial which is counted in \(N_{k,\sigma}(P_*)\) contains \(z_k\) or \(\bar z_k\). So its size is at most \(I_k^{1/2}M_k^{r+1/2}\), and Lemma 3.1(a) holds with \((M_j^{2r+1}/I_j)^{1/2}\) in place of the larger quantity \(M_j^{r+1}/I_j\) in the definition of \(e_j\). I checked all places where \(M_j\) occurs (Lemma 3.1(a), (3.1), Section 4.3). They work without change, because \(I_j^r\le(M_j^{2r+1}/I_j)^{1/2}\) and the scaling behaviour is the same. The first moment condition of Corollary 1 would become \(\sup_j\mathbb E|x_j|^{-\vartheta}<\infty\). This would include *real* Gaussian \(x_j\) for all \(M>d/r\). At present they are excluded, since \(\mathbb E|x_j|^{-2\vartheta}=\infty\) for \(\vartheta\ge\frac12\). The change is optional; see also 2(a).

### F8 (trivial). Section 7, l.716

"With a twist condition in place of external parameters" suggests that the earlier paper has external parameters. It has none: [arXiv:2404.09025v1](https://arxiv.org/abs/2404.09025v1), p. 4, says that "the twist condition of the unperturbed Hamiltonian allows to fix the frequency vector since the beginning, without the need to introduce any counterterm". *Text:* "extend this to more general unperturbed parts \(h(I)\) with a quantitative twist condition and to perturbations which depend also on the actions (neither paper uses external parameters)".

A note on the source, no error of D: before (2.31) of arXiv:2612.20670v1 the set \(\mathcal T(\bar\varepsilon)\) is defined with "\(\varepsilon_0(I_1)\le\bar\varepsilon\)". This must be "\(\ge\)", as the proof (Section 5.3, pp. 59–61) shows. D reports the intended statement.

### F9 (trivial). Section 7, l.718

"For *all* small data": Theorem 1.1 of [arXiv:0805.3520v1](https://arxiv.org/abs/0805.3520v1) is for all data in \(\ell^2\) and small couplings ("Given \(\delta>0\), \(A>1\), for all initial datum …", p. 1). *Text:* "For *all* data of a certain class (small data, or all \(\ell^2\) data and small couplings) it is known …".

A result of this month should be added here: L. Mi, Y. Sun, P. Wang and J. Zhao, [arXiv:2612.26818v1](https://arxiv.org/abs/2612.26818v1) (16 December 2026), Theorem 1.1 (p. 4). It treats \(\mathrm i\dot q_j=v_jq_j+\varepsilon_1(q_{j-1}+q_{j+1})+\varepsilon_2|q_j|^2q_j\) on \(\mathbb Z\) with independent \(v_j\), uniformly distributed on \([0,1]\). With high probability the norm \((\sum_j(1+j^2)|q_j|^2)^{1/2}\) stays below 11 times its initial value up to the time \(\exp(|\ln\varepsilon|^2/(6000\ln|\ln\varepsilon|))\), \(\varepsilon=\varepsilon_1+\varepsilon_2\), simultaneously for all data of norm at most \(1\). On the KAM constructions for such equations the authors write: "these constructions establish localization only for initial data in a set of very small measure" (p. 3). This supports the claim of novelty for Corollary 1.

### F10 (recommended additions). Section 7: related papers which are not named in D

* Z. Tong and Y. Li, [arXiv:2610.22072v4](https://arxiv.org/abs/2610.22072v4) (20 December 2026), Theorem 1.2 (p. 4): "Fix \(M>4\). For almost every \(v\)…", the periodic quintic Schrödinger equation with a random Fourier multiplier has a torus of full dimension with actions close to \(A\langle j\rangle^{-M}\), uniformly in \(j\), if \(\mu A^2\) is small. The actions are prescribed, not the datum. The paper is cited in [A] and [B]; one line should be added in D. (In Section 9 of [A] the initial is wrong: it must be Z. Tong; see item 21 of `CORRECTIONS.md`.)
* J. Bernier and M. Procesi, [arXiv:2610.26044v1](https://arxiv.org/abs/2610.26044v1) (19 October 2026), p. 2, on preservation of the actions for all times for most data: "Such a result has been recently proven in [BCGP24], for solutions in Gevrey space … However, apart from this particular case, this problem is still fully open." This supports the claim of novelty in D.
* D. Dolgopyat, B. Fayad and J. Paradela, [arXiv:2605.15928v1](https://arxiv.org/abs/2605.15928v1) (15 May 2026): particle systems with a coupling of all pairs and exponentially decreasing masses. By Theorem 3.2 (p. 10) the good frequencies have nearly full measure in a Hilbert cube with polynomially decreasing sides around a sequence of box dimension less than one. This is a statement on frequencies and actions, not on given points.
* For the paragraph "The question": J. Bourgain and W.-M. Wang, [arXiv:0805.4632v1](https://arxiv.org/abs/0805.4632v1) (29 May 2008), p. 2, on the random nonlinear Schrödinger equation on \(\mathbb Z^d\): "Given an initial condition \(u(0)\) in \(\ell^2(\mathbb Z^d)\), one of the central questions is whether \(u(t)\) remains localized for all \(t\)". They answer it "for appropriate initial conditions", by solutions with finitely many basic frequencies.
* D mentions none of the older tori of full dimension for equations with a Fourier multiplier or a convolution potential: J. Bourgain, J. Funct. Anal. 229 (2005), 62–94; arXiv:1705.01658v1; arXiv:2103.14777v1; arXiv:1903.07576v2; arXiv:2009.04312v1. There the frequencies or the actions are prescribed, see the table in 2(f). One sentence with a reference to Section 9 of [B], which describes all of them except the last, is enough.
* Optional. H. Cong, W. Ding, Z. Zhang and J. Zhao, [arXiv:2607.10259v1](https://arxiv.org/abs/2607.10259v1) (11 July 2026), p. 3: coupling of all pairs, tori with actions \(I_j\sim e^{-\ln^\sigma|j|}\), \(\sigma>2\), for uncountably many frequency vectors, without a statement on their measure. L. Corsi and M. Procesi, [arXiv:2607.17254v1](https://arxiv.org/abs/2607.17254v1) (19 July 2026), Theorem 2.11: the tori of arXiv:2404.09025 are stable over subexponentially long times. G. Huang, [arXiv:2612.03140v2](https://arxiv.org/abs/2612.03140v2) (14 December 2026), Theorem 1.1 (p. 4), and Y. Wu and X. Yuan, [arXiv:2611.24652v1](https://arxiv.org/abs/2611.24652v1) (18 November 2026), Theorem 1.1 (p. 4): perturbed Benjamin–Ono and modified Korteweg–de Vries equations without external parameters, tori on sparse sets of modes for sets of actions of positive measure. S. Aubry, [arXiv:2212.05771v1](https://arxiv.org/abs/2212.05771v1) (12 December 2022; a physical argument, only the abstract read), for the paragraph "The question".

### F11 (notation). \(K\) and \(T\)

\(K\) denotes the embedding, the order \(\lceil40/\kappa\rceil\) in Section 3 and the exponent of \(\kappa_i\) in 1.4; \(T\) denotes a remainder and a substitution. I found no place where this leads to an error.

### F12 (trivial). Section 3.6, l.510

"If \(\varepsilon\) is small" has to include \(m_0\ge m_*\) with the constant \(m_*\) of Theorem 3. [A], Section 5.5, says this explicitly. *Text:* "…, if \(\varepsilon\) is small; in particular \(\varepsilon_0\) is chosen such that \(m_0\ge m_*\) with the constant of Theorem 3."

### F13 (minor). Section 7, l.710 and l.712: "non-integrable" is missing

"The first result of this kind for a partial differential equation is due to …" For integrable equations stronger statements were known before.

* The cited paper says itself (arXiv:2412.02648v2, p. 3): "if one considers integrable Hamiltonian PDEs, such as the cubic NLS or the KdV on the circle, typical solutions are almost-periodic functions the images of whose hulls are invariant tori". Its own claim (p. 1) is about the "persistence" of tori.
* P. Gérard, T. Kappeler and P. Topalov, [arXiv:2004.04857v1](https://arxiv.org/abs/2004.04857v1) (9 April 2020), Theorem 3 (p. 5) and Remark 3 (p. 6): for the Benjamin–Ono equation on the circle the solution is almost periodic for *every* real initial datum in \(H^s\), \(s>-\frac12\).
* I. Binder, D. Damanik, M. Goldstein and M. Lukic, [arXiv:1509.07373v1](https://arxiv.org/abs/1509.07373v1) (24 September 2015), p. 2, on the Korteweg–de Vries equation on the circle: "the existence of action-angle variables implies that solutions are almost periodic in \(t\)". For small data with two-sided bounds \(|z_k|^2\approx e^{-2a|k|}\langle k\rangle^{-2p}\), \(p>2\), \(a\ge0\), on the normalised Fourier coefficients (so for \(a=0\) with a polynomial rate) see also L. Baroni, J. E. Massetti and M. Procesi, [arXiv:2611.36121v1](https://arxiv.org/abs/2611.36121v1) (26 November 2026), Theorem 1.1 (p. 7).
* For lattices: I. Binder, D. Damanik, M. Lukic and T. VandenBoom, [arXiv:1603.04905v3](https://arxiv.org/abs/1603.04905v3) (11 November 2017), Theorem 1.1 (p. 3), for the Toda lattice with almost periodic initial data, under conditions on the spectrum. The authors add there that Vinnikov and Yuditskii knew a stronger result.

*Text for l.710:* "The first result of this kind for a partial differential equation which is not integrable is due to …", and at the end of the paragraph: "For integrable equations it is known that all or typical data lie on tori; see p. 3 of the same paper and, for the Benjamin–Ono equation on the circle, P. Gérard, T. Kappeler and P. Topalov, arXiv:2004.04857v1, Theorem 3 and Remark 3."

*Text for l.712, together with F2:* "So the *type* of the statements of Theorem 1 and of Corollaries 1 and 2 is not new. New, as far as we know, are such statements for lattices which are in general not integrable, with a coupling of finite range and one coupling constant for all sites, for data with a polynomial rate of decay, for Gaussian data, and for a Schrödinger equation with a multiplicative potential." (The bracket on item 6 of Section 6, which follows in l.712, stays.)

## 2. Record of the check, in six groups of questions

### (a) Condition (1.2)

*Where it is used.* The maximum \(M_j\) enters the estimates at one place only, Lemma 3.1(a), in the form \(M_k^{r+1}\le I_ke_k\). The radius \(2R\) is right: it is the largest distance of two sites which occur in the same \(P_x\). The exponent \(\vartheta\) enters in the first exclusion (\(\sum_j\nu_j\le C\varepsilon^{1/10}\)), in \(g_{0,j}\le Ce_j^{-\vartheta}\), which is needed in (3.15), (H1) and (H3), and in the gain \(\kappa=1-\vartheta>0\) per order of the normal form. So \(\vartheta<1\) is essential for this proof. \(\vartheta\ge\frac12\) is only a normalisation: if the sum is finite for a smaller exponent, then its terms are bounded and it is finite for every larger exponent.

*Is it needed?* The neighbours cannot be dropped. Take the \(P\) of Proposition 1. Let \(I\) be the smaller of the two actions of a pair, say \(I=|z_i^0|^2\le\frac12N\), and let \(\mathsf t=\Delta/A\) with \(|\mathsf t|\ge1\) have the sign for which \(\mathsf tX\ge0\). As \(S\le0\), the formula for \(|p|^2\) in 4.4 gives \(|p|^2\ge Y^2+\frac12X^2\ge I/N\). So \(|z_i|^2\) changes at some time by at least

\[ \tfrac12N\,|p|\,(1+\mathsf t^2)^{-1/2}\ \ge\ \frac{(IN)^{1/2}}{2\sqrt2\,|\mathsf t|}\ \ge\ \tfrac1{32}I\qquad\text{if }1\le|\mathsf t|\le11(N/I)^{1/2}. \]

If \(\varepsilon N^r\le\frac18\), this has probability at least \(\min(\frac18,10\,\varepsilon(N^{2r+1}/I)^{1/2})\). The pairs are independent. So, if \(N_i\to0\) and \(\sum_{i\in J_0}\min(1,(N_i^{2r+1}/I_i)^{1/2})=\infty\), where \(I_i\) is the smaller action of the pair \(i\), then for fixed \(\varepsilon\) and almost every \(v\) there are infinitely many sites with a relative change of at least \(\frac1{32}\), and (iii) fails for small \(\varepsilon\). Example with \(r=1\): \(|z_i^0|^2=w_i^{-1.5d}\) and \(|z_{i'}^0|^2=w_i^{-1.1d}\) for \(i\in J_0\). Then \(\sum_jI_j^{\vartheta r}<\infty\) for \(\vartheta=0.95\), but (iii) fails almost surely. Together with F7 this shows that \((M_j^{2r+1}/I_j)^{1/2}\) is the natural quantity; \(M_j^{r+1}/I_j\) is somewhat larger, and the two are comparable if the quotients of neighbours are bounded.

*Examples.* \(|z_j^0|^2=w_j^{-M}\) is admitted for some \(C_0\), \(\vartheta\) exactly if \(M>d/r\). For \(M=d/r\) the sum diverges even for \(\vartheta=1\). Zero components are excluded, and this is said in (1.2) and in Section 6, item 3. Between (1.2) and Proposition 1 there remains a logarithmic range, for instance \(w_j^{-d/r}(\log(2+w_j))^{-b}\) with \(b>1/r\). D claims sharpness only for the exponent, so this is no error.

### (b) Section 3

Every formula of 3.1 to 3.8 was derived again. The points at which an error could have been expected:

* *Lemma 3.1(b).* The bracket contains the factor \(I_k^{-1}\) of the common site \(k\), the quasi-norm the factor \(I_i^{-s}\). By distinguishing \(i\in\operatorname{supp}\lambda\) and \(i\in\operatorname{supp}\mu\) the proof needs no quotient \(I_k/I_i\). This is the place at which data with unbounded quotients could fail. It is right. The inequality \(n\le\frac4\delta e^{s\delta n}\) holds because \(\max_xxe^{-s\delta x}=10/(e\delta)<4/\delta\).
* *First exclusion.* \(|l\cdot v|\le2\nu(l)\), probability at most \(4\nu(l)\), boundedly many \(l\) for each site at which the maximum is attained, sum at most \(C\varepsilon^{1/10}\). Right.
* *Lemma 3.2.* \(\tau_j\le\beta_1\nu_j\le\beta_1|l\cdot v^0|\) on \(\operatorname{supp}l\); the Neumann series does not change \(l\), \(m\) and the support. Loss \((0.1,\vartheta)\). Right.
* *Lemma 3.3.* The exponents \((1+0.9(p-1),1+(p-1)\kappa)\) for \(Y^{(p)}\) and \((0.9p,p\kappa)\) for \(F^{(p)}\) and the ranges \(pL_1\le L\) are right. So (3.4) covers all divisors. All terms of the orders \(1,\dots,K\) occur in (3.6), and their sums are \(Z^{(p)}\).
* *Weights.* (3.7) to (3.9) are (2.7) to (2.10) of [A]. The proofs of Lemmas 1 and 2 of [A] use only that the weights are generated by two positive functions; no bound on quotients of neighbours is used, so they apply here. In (3.10) the weight \(\max(I_k/I_j)^s\) is absorbed by passing to the site with the smallest action. Right.
* *Theorem 3.* It is used with exactly its hypotheses: \(p_j=1\), half-lengths \(\tau_j\le2^{-m_0}\), constants \(\mathsf e_j\), no monomials in \(\xi\) alone, \(\theta^*\) of class \(C^1\). The numbers, for small \(\varepsilon\):

| Hypothesis | Bound | Required |
|---|---|---|
| (3.15) | \(C\varepsilon^{7}\), exponent of \(e_k\) at least \(4.1-2\ge\vartheta\) | summable |
| (H1) | \(C2^{m_0}g_{0,j}\varepsilon^{1.9}e_j^{1+\kappa}\le C\varepsilon^{1.7}e_j^{2\kappa}\) | at most \(\frac14\) |
| (H2) | \(C\varepsilon^7\) | at most \(2^{-m_0/2}\), which is at least \(\varepsilon^{0.1}\) |
| (H3) | \(C\varepsilon^{0.1}\) | at most \(2^{-0.4m_0}\), which is at least \(\varepsilon^{0.08}\) |
| (H4) | \(C\varepsilon^{0.9}e_j^\kappa\) | at most \(\frac1{16}\) |

* *Exponent \(\frac1{100}\).* The three exceptional sets have the probabilities \(C\varepsilon^{1/10}\), \(2^{-0.07m_0}\le2\varepsilon^{0.014}\) and \(\varepsilon\). As \(0.014>\frac1{100}\), (3.17) is right.
* *Shift of the frequencies.* \(|\omega_j-v_j|\le|\hat\zeta_j|+3\cdot2^{-5m_0}\le C\varepsilon+96\varepsilon\). Right.
* *3.8.* \(\varphi_F^1\circ S\circ\mathbf K(\mathsf x^*)=\varphi_F^1(\varphi_F^{-1}(\theta^0,0))=(\theta^0,0)\). Right.
* *Uniformity.* The constants do not depend on \(N\): \(e_j\), \(\tau_j\) and \(n_l\) are defined with the infinite sequence, and all sums over \(\Lambda_N\) are bounded by sums over \(J\). They do not depend on \(P\in\mathcal P\): only the degree, the number of monomials and the bound of the coefficients enter.

### (c) Sections 4.1 and 4.2

* The good set is the upper limit of Borel sets which depend on finitely many coordinates, so it is a Borel set, and \(\mathbb P(\limsup)\ge\limsup\mathbb P\).
* The sets \(\mathcal L_X\) are finite because \(I_i\to0\). So the tails of the Fourier series are uniformly small, the convergence is uniform on \(\mathbb T^J\), \(K\) is continuous, and \(K(\mathsf x)=z^0\).
* Rational independence: \(|l\cdot\omega|\ge t_l>0\), and \(t_l\) does not depend on \(N\).
* Injectivity: \(K(\theta)=K(\theta')\) gives \((e^{-\mathrm i(\theta_j-\theta_j')}-1)(1+g_j(\theta))=g_j(\theta')-g_j(\theta)\), hence \(\frac2\pi d_j\le C\varepsilon^{2/5}\sup_id_i\) for all \(j\). As \(\sup_id_i\le\pi\) is finite, it is zero. Right.
* Uniqueness in the class of functions which are bounded in \(j\), locally uniformly in \(t\): Gronwall's lemma for the bounded, lower semicontinuous function \(u(t)=\sup_j|z_j-z_j'|\). Right.
* Strip: \(|l\cdot\omega|\,|\mathrm{Im}\,t|\le\frac54\cdot\frac13|l|\le\frac12|l|\). Right.

### (d) Section 4.3

* *Moments.* For complex Gaussian \(x\) with \(\mathbb E|x|^2=1\), \(\mathbb E|x|^{-2\vartheta}=\Gamma(1-\vartheta)\), which is finite for every \(\vartheta<1\). In \(\mathbb E(M_j^{r+1}/I_j)^\vartheta\) independence is used for \(i\ne j\), and for \(i=j\) the expectation is \(\mathbb E|x_j|^{2r\vartheta}\). So \(\mathbb ES_0<\infty\).
* *Constants and datum.* The scaling by \(\lambda=\max(1,S_0^{1/(2r\vartheta)})\) gives (1.2) with \(C_0=1\), so \(C\) and \(\varepsilon_0\) do not depend on the datum. The price is \(\tilde\varepsilon=\varepsilon\lambda^{D-2}\), and Markov's inequality with \(2p(D-2)\le2r\vartheta\) controls the data for which \(\tilde\varepsilon>\varepsilon^{1/2}\). \(c_3=p/2\) is right.
* *Measurability and Fubini.* The conditions (4.3) and the integrated equations on a countable dense set of \((\theta,t)\) define a Borel set in a Polish space. Its projection \(\mathcal A_\varepsilon\) is analytic, hence universally measurable, and so are its sections. Fubini's theorem for the completed measure can be applied. Right.
* *(b).* With \(z=A^{1/2}\hat z\) the coefficients are multiplied by \(A^{q/2-r-1}\le1\) and \(\varepsilon=A^r\). The function \(P\) changes with \(A\), so the uniformity in \(P\in\mathcal P\) is needed here, and it is available. \(\sum_i\varepsilon_i^p\) and \(\sum_i\varepsilon_i^{c_3}\) converge. Right.

### (e) Section 4.4

* The equations for \((X,Y,S)\), the axis and the angular velocity, the formula for \(|p|^2\), (4.4), \(|\mathcal T|\ge1\), the density \(1-|x|\) of \(v_i-v_{i'}\), \(\mathbb P(E_{i,k})\ge\varepsilon_kN_i^r\), the independence of the pairs, the step \(\varepsilon_k=(\frac78)^k\), \(\alpha(\mathsf t')\ge\frac1{16}\) and the constant \(\frac1{32}\) were derived again. All are right. Splitting off the phase factor gives a \(2\pi/\Omega\)-periodic function times one exponential, so there are at most two basic frequencies.
* *\(N_i=0\).* Such pairs are excluded in the statement and contribute nothing to the sum. If exactly one component vanishes, \(\alpha=\frac12\) for all \(\mathsf t\).
* *"For almost every \(v\) and for every \(\varepsilon\in(0,1]\)."* The exceptional null set is the union over the countably many \(k\ge1\), so it does not depend on \(\varepsilon\). Right.
* *Random data.* In both alternatives \(\sum_{i\in J_1}N_i^r=\infty\) almost surely, by Chebyshev's inequality for bounded independent terms. \(G\) is a Borel set. Right.
* *Sharpness.* What is claimed is what is proved: for integers \(r\), for one special \(P\) (in \(\mathcal P\) up to the factor \(2^{-r}\)) and for the estimate of the numbers \(|z_j(t)|^2\), the exponent \(d/r\) cannot be lowered, and \(M=d/r\) itself is excluded. D says clearly that the solutions of this system are quasi-periodic in each component, and that nothing is proved for other \(P\) with \(M\le d/r\) or for half-integers \(r\).

### (f) Sections 6 and 7, comparison with the literature

* *A known theorem for a given datum of slow decay?* For systems which are not integrable I found none. For Gevrey data and the Schrödinger equation with a convolution potential the statement is implicit in arXiv:2412.02648v2 (F2). For some integrable equations there are such theorems (F13). All other results which I found prescribe actions or frequencies, or have finitely many basic frequencies, or hold for finite times; see the table.
* *Is a sentence stronger than what is proved?* On the results of D only the trivial cases F4 and F5; on the literature the first sentence of l.710 (F13). The items 1 to 8 of Section 6 describe the limits of the results correctly, in particular: one datum at a time, "most" only with respect to the named measure, no finitely supported data, no linear coupling, no stability.
* *Item 8.* I checked the number \(33497\): it is the smallest \(m_0\) for which the estimate of \(X_2\) in Section 2.5 works for all \(n\). As \(5\cdot33497=167485\), "\(\varepsilon_0<2^{-160000}\)" is right.

*Comparison with the literature.*

| Work | System | What is prescribed | Decay of the actions | Times |
|---|---|---|---|---|
| D, Theorem 1 | lattice, random frequencies | *the datum* | polynomial, \(M>d/r\) | all |
| J. Fröhlich, T. Spencer, C. E. Wayne 1986 (after arXiv:1212.4559v1, Theorem 1, p. 2) | lattice, random frequencies | actions, up to an error | \(e^{-\lvert j\rvert^{d+\alpha}}\) | all |
| J. Pöschel 1990, Section 3 | lattice, random frequencies | actions, for most frequencies | \(e^{-\log^\gamma\lvert j\rvert}\), \(\gamma>1\) | all |
| J. Bourgain 2005 (after arXiv:1705.01658v1, p. 2, and arXiv:1903.07576v2, p. 3) | Schrödinger equation on the circle, random multiplier | frequencies; actions between two bounds | \(e^{-r\lvert n\rvert^{1/2}}\) | all |
| H. Cong, J. Liu, Y. Shi, X. Yuan, arXiv:1705.01658v1 (3 May 2017), Theorem 1.1 (p. 4) | the same | the same | \(e^{-2r\lvert n\rvert^\theta}\), \(0<\theta<1\) | all; near the torus long finite times |
| H. Cong, arXiv:2103.14777v1 (27 March 2021), Theorem 1.1 (p. 2) | the same | the same | \(e^{-2\ln^\sigma\lvert n\rvert}\), \(\sigma>2\) | all |
| L. Biasco, J. E. Massetti, M. Procesi, arXiv:1903.07576v2 (8 January 2020), Theorem 1 (p. 4) | Schrödinger equation, convolution potential | frequencies, and actions in normal form coordinates; the potential is found | Gevrey, zeros allowed | all |
| the same authors, arXiv:2009.04312v1 (9 September 2020), Theorem 1 (p. 3) | the same | actions on a sparse set of modes | Sobolev | all |
| L. Corsi, G. Gentile, M. Procesi, arXiv:2309.14276v1 (25 September 2023), Theorem 1.3 (p. 7) | the same, smooth potentials | the solution \(c\) of the linear equation; the datum is \(c+O(\varepsilon)\) | Gevrey | all |
| the same authors, arXiv:2404.09025v1 (13 April 2024), Theorem 2.6 (p. 6); R. Bottini, L. Corsi, arXiv:2612.20670v1 (13 December 2026), Theorem 2.21 (p. 13) | rotators, coupling decreasing fast with the index | frequencies; actions | polynomial | all |
| L. Biasco, L. Corsi, G. Gentile, M. Procesi, arXiv:2412.02648v2 (25 January 2025), Theorem 2.3 (p. 11), Lemma 6.2 (p. 34) | Schrödinger equation, convolution potential | *the datum*: most data; implicitly each datum | Gevrey | all |
| Z. Tong, Y. Li, arXiv:2610.22072v4 (20 December 2026), Theorem 1.2 (p. 4) | Schrödinger equation, random multiplier | actions, up to a small relative error | \(\langle j\rangle^{-M}\), \(M>4\) | all |
| J. Bourgain, W.-M. Wang, arXiv:0805.4632v1 (29 May 2008) | lattice, random potential, linear coupling | main coefficients of finitely many modes | finitely many basic frequencies | all |
| G. Benettin, J. Fröhlich, A. Giorgilli 1988, main theorem (p. 98); W.-M. Wang, Z. Zhang, arXiv:0805.3520v1, Theorem 1.1; L. Mi and others, arXiv:2612.26818v1, Theorem 1.1 | lattices, random frequencies | *every datum* of a class | depends on the class | finite, very long |
| W. De Roeck, F. Huveneers, O. A. Prośniak, arXiv:2308.11243v2 (2 January 2025), Theorem 1 (p. 8) | anharmonic chain, linear coupling | typical data of a Gibbs measure, mean over the modes | none | finite, up to each power of \(1/\lambda\) |
| P. Gérard, T. Kappeler, P. Topalov, arXiv:2004.04857v1; L. Baroni, J. E. Massetti, M. Procesi, arXiv:2611.36121v1 (see F13) | integrable equations | *every datum* of a class | polynomial decay included | all |

J. Bourgain, Uspekhi Mat. Nauk 59:2 (2004), p. 50 (I read the Russian original; it is p. 243 of the English translation according to [A]) names tori with actions of polynomial decay as an apparently open problem and says nothing on given data. Not accessible to me, so known only from others:

* J. Geng, J. Differential Equations 252 (2012), 1–34, tori of full dimension for a nonlinear Schrödinger equation; the actions "decay super-exponentially" ([B], Section 9, after Remark 4 there);
* J. Geng and X. Xu, J. Dynam. Differential Equations 25 (2013), 435–450, "analytic almost periodic solutions" with a Fourier multiplier as parameter (arXiv:1903.07576v2, p. 2);
* J. Geng, J. You and Z. Zhao, Geom. Funct. Anal. 24 (2014), 116–158, localised solutions of a one-dimensional quasi-periodic lattice model (arXiv:2612.26818v1, p. 3).

## 3. Second derivation of the most critical step

*Which step.* The parameters are \(v_i=v_i^0+\tau_i\xi_i\), so every derivative with respect to \(v_i\) costs a factor \(\tau_i^{-1}\), which is unbounded in \(i\), and the quotients \(I_i/I_j\) of neighbouring actions are not bounded in the present class of data. Nevertheless (H1), (H3) and (H4) have to hold uniformly in \(j\) and \(N\). D proves this with the weighted quasi-norms of [A]. Here is a proof with the variational equation. For (H1), (H4) and the main part of (H3) it does not use Lemmas 1 and 2 of [A]. It gives the same bounds as D.

*Notation.* \(\eta_k=\varepsilon^{0.9}e_k^\kappa\); \(L'\) is the range in Lemma 3.3; \(b\) is the number of sites in \(B(0,L')\); \(D_\sigma\) is the set with \(|\mathrm{Im}\,\theta_j|\le\sigma\), \(|y_j|,|\xi_j|\le e^\sigma\).

**1. The vector field.** From \(|||F|||_{0.9,\kappa,3/2}\le C\) and \(\sum x\le(\sum x^s)^{1/s}\) we get \(\sum_{\lambda\ni k}|F_\lambda|e^{\frac32|\lambda|}\le CI_k\eta_k\). Let \(f_k=I_k^{-1}\partial_{y_k}F\), \(h_k=-I_k^{-1}\partial_{\theta_k}F\). As \(n^2e^{-n/4}\) is bounded, \(f_k,h_k\) and their first derivatives with respect to all \(\theta_j,y_j,\xi_j\) are bounded by \(C_1\eta_k\) on \(D_{5/4}\), and they depend only on the variables with \(|j-k|\le L'\). No quotient \(I_j/I_k\) enters, because only monomials with \(k\) in the support contribute.

**2. The point.** Let \(w(t)=(\theta(t),y(t))\) be the solution of \(\dot\theta_k=f_k\), \(\dot y_k=h_k\) with \(w(0)=(\theta^0,0)\). For small \(\varepsilon\) it stays in \(D_{5/4}\) for \(|t|\le1\), and \(|\theta_k(t)-\theta_k^0|,|y_k(t)|\le C_1\eta_k\). In particular this holds for \((\theta^*,y^*)=w(-1)\).

**3. The derivative with respect to \(\xi_i\).** Let \(a_k\) be the supremum over \(|t|\le1\) and \(\xi\in[-1,1]^\Lambda\) of \(|\partial_{\xi_i}\theta_k(t)|\) and \(|\partial_{\xi_i}y_k(t)|\). The variational equation has zero initial values, so

\[ a_k\le C_1\eta_k\Bigl(2\sum_{|j-k|\le L'}a_j+1_{|i-k|\le L'}\Bigr). \]

Let \(u=2bC_1\sup_k\eta_k\le C\varepsilon^{0.9}\), and let \(\varepsilon\) be so small that \(u\le\frac12\) and \(2^{L'}u\le\frac12\). Then \(\sup_ka_k\le u/b\), hence \(a_k\le2C_1\eta_k\), and by induction on \(n\)

\[ a_k\le2C_1\eta_k\,u^n\qquad\text{if }|i-k|>nL'. \]

**4. (H4).** We have \(\partial_{v_i}=\tau_i^{-1}\partial_{\xi_i}\), and \(\tau_k/\tau_i\le2^{|i-k|+1}\) by (3.3). Therefore, with the numbers \(a_k=a_k^{(i)}\) of step 3,

\[ \tau_k\sum_i\sup_{B_0}|\partial_{v_i}\theta^*_k|\le\sum_i2^{|i-k|+1}a_k^{(i)}\le4C_1\eta_k\sum_{n\ge0}(2(n+1)L'+1)^d\,2^{(n+1)L'}u^n\le C\eta_k=C\varepsilon^{0.9}e_k^\kappa\le\tfrac1{16}, \]

and the same estimate holds for \(y^*_k\). The unbounded factors \(\tau_i^{-1}\) are harmless because \(\tau_i\) changes at most by the factor \(2\) per step, while the influence of the site \(i\) decreases by the factor \(u\) per distance \(L'\).

**5. (H1).** \(\zeta_j=f_j(y^*)-f_j(0)+h_j(y^*,\xi)\), now with \(f_j=I_j^{-1}\partial_{y_j}Z^{(1)}\) and \(h_j=I_j^{-1}\partial_{y_j}Z'\). As in step 1, the derivatives of \(f_j\) are at most \(C\varepsilon e_j\), and \(h_j\) and its derivatives are at most \(C\varepsilon^{1.9}e_j^{1+\kappa}\). With step 4 and \(\eta_k\le C\eta_j\) for \(|k-j|\le L'\)

\[ \tau_j\sum_i\sup_{B_0}|\partial_{v_i}\zeta_j|\le C\varepsilon e_j\,\eta_j+C\varepsilon^{1.9}e_j^{1+\kappa}\le C\varepsilon^{1.9}e_j^{1+\kappa}. \]

As \(\tau_j^{-1}=2^{m_0}g_{0,j}\le C\varepsilon^{-1/5}e_j^{-\vartheta}\) and \(1+\kappa-\vartheta=2\kappa\), the sum without \(\tau_j\) is at most \(C\varepsilon^{1.7}e_j^{2\kappa}\le\frac14\).

**6. (H3), the part of \(Z\circ S\).** Let \(G_m(\xi)\), \(|m|\ge2\), be the coefficient of \(y^m\) in \(Z(y+y^*(\xi),\xi)\). Only monomials \(\lambda=(0,m',\alpha)\) of \(Z\) with \(m'\ge m\) contribute. For small \(\varepsilon\)

\[ \tbinom{m'}m|y^*|_\infty^{|m'|-|m|}e^{\frac{11}8|m|}\le\bigl(e^{11/8}+|y^*|_\infty\bigr)^{|m'|}\le e^{\frac32|m'|}, \]

so \(|||Z|||_{1,1,3/2}\le C\) gives \(|G_m|\le CI_j\,\varepsilon e_j\,e^{-\frac{11}8|m|}\) for *every* \(j\in\operatorname{supp}m\). In \(\partial_{\xi_i}G_m\) there is one more factor \(|\lambda|\). It is absorbed if \(\frac{11}8\) is replaced by \(\frac54\), because \(|\lambda|(e^{5/4}+|y^*|_\infty)^{|\lambda|}\le|\lambda|e^{\frac{11}8|\lambda|}\le Ce^{\frac32|\lambda|}\). So

\[ |\partial_{\xi_i}G_m|\,e^{\frac54|m|}\le CI_j\,\varepsilon e_j\Bigl(\sum_{|k-j|\le L'}|\partial_{\xi_i}y^*_k|+1_{|i-j|\le L'}\Bigr). \]

As \(2^{-m_0}\tau_i^{-1}=g_{0,i}=g_{0,k}\tau_k/\tau_i\), step 4 gives \(\|G_m\|_0\le Cg_{0,j}I_j\,\varepsilon e_j\,e^{-\frac54|m|}\) for every \(j\in\operatorname{supp}m\). Now let \(k\in\operatorname{supp}m\), and let \(j_0\in\operatorname{supp}m\) be the site with the smallest action. Then \(I_k^{-s}W_k^\flat(m)=(I_kI_{j_0})^{-s/2}\le I_{j_0}^{-s}\), and with \(j=j_0\) and \(g_{0,j_0}e_{j_0}\le Ce_{j_0}^\kappa\le Ce_k^\kappa\)

\[ I_k^{-s}W_k^\flat(m)\,\|G_m\|_0^s\,e^{s|m|}\le C(\varepsilon e_k^\kappa)^s\,e^{-\frac s4|m|}. \]

There are at most \((q+1)^b\) multi-indices \(m\) with \(|m|=q\), \(k\in\operatorname{supp}m\) and \(G_m\ne0\), because their supports have a diameter of at most \(L'\). So the sum over \(m\ni k\) is at most \(C\varepsilon^{0.1}\le\frac12\cdot2^{-0.4m_0}\). The weights \(I_k^{-s}\) cause no loss, because the estimate of \(G_m\) can be made at the site of \(\operatorname{supp}m\) with the smallest action.

**7. (H2), and the part of \(T\circ S\) in (H3).** Here the margin is very large: \(\sum_kg_{0,k}^2(\varepsilon^{1+0.9K}e_k^{1+K\kappa})^s\le C\varepsilon^{7.3}\sum_ke_k^{2.1}\). I checked this part only in the way of D, with (3.7), (3.9) and (3.10).

**8. A second route for Section 4.2.** For good \(N\) let \(z^{(N)}(t)=K^{(N)}(\mathsf x^{(N)}+t\omega^{(N)})\). It solves the truncated system with the datum \(z^0|_{\Lambda_N}\), and \(|z_j^{(N)}(t)|^2\le2I_j\le2\) for all \(t\). For good \(N<N'\) let \(u_j=|z_j^{(N)}-z_j^{(N')}|\le3\). If \(|j|\le N-2R\), both functions satisfy the same \(j\)-th equation, so \(u_j(t)\le C'\int_0^{|t|}\max_{|i-j|\le2R}u_i(\pm t')\,dt'\). After \(n=\lfloor(N-|j|)/(2R)\rfloor\) iterations \(u_j(t)\le3(C'|t|)^n/n!\to0\). So \(z^{(N)}\) converges along *all* good \(N\), without a choice of a subsequence, to the unique bounded solution with the initial value \(z^0\), and the estimate of \(|z_j(t)|^2/|z_j^0|^2-1\) passes to the limit.

## 4. Numerical tests

They are tests, not proofs. The programs are in `checks/given-datum-audit-b`.

| Script | Test | Result |
|---|---|---|
| n1_pair | pair system for \(r=1,2,3\): numerical solution (Gauss method of order 16, 40 digits) against the rotation formula | largest deviation \(5.8\cdot10^{-23}\) |
| n1b_pair | (4.4), length of \(\mathcal T\), \(\alpha(\mathsf t')\), constant \(\frac1{32}\), for \(4\cdot10^6\) random initial vectors | no violation; smallest length 1.391 (claimed 1), smallest \(\alpha(\mathsf t')\) 0.0767 (claimed 0.0625), smallest change divided by \(N\) 0.0643 (claimed 0.03125) |
| n1c_mc | number of resonant pairs among up to \(2\cdot10^7\) sites, \(d=1\), \(\varepsilon=1,\,0.1,\,0.01\), fixed and Gaussian data | grows for \(Mr\le1\) (like a logarithm for \(Mr=1\)), stays bounded for \(Mr>1\) |
| n2_nf | Lemma 3.3 in exact rational arithmetic, 3 sites, \(K=5\) | the terms of order \(p\) sum to \(Z^{(p)}\) for \(p=1,\dots,5\) |
| n3_weights | inequalities between the weights in 3.5 and 3.6 (\(2\cdot10^5\) cases); Lemma 3.1(b) with \(I_j\) between \(10^{-14}\) and 1 (300 pairs) | no violation |
| n5_chain | chain of 17 sites, \(r=1\), \(M=3\), 256 realisations: share of the realisations in which some \(\lvert z_j(t)\rvert^2\) changes by more than a third | 0.99, 0.71, 0.27 for \(\varepsilon=0.01,\,0.003,\,0.001\) |
| n6_threshold | pair with \(\lvert a\rvert^2=I\ll\lvert b\rvert^2=M\): largest \(\lvert\Delta\rvert/A\) with a relative change of \(\lvert a\rvert^2\) by \(\delta\) | \(2.04\,(M/I)^{1/2}/\delta\), for \(I/M\) down to \(10^{-12}\) |
| n7_h4 | (H1) and (H4) for the generator of first order: 14 sites, all neighbouring pairs exactly at the threshold (3.4), quotients of neighbouring actions up to \(4.9\cdot10^{10}\), \(\varepsilon=10^{-3},\dots,10^{-9}\) | the constants in steps 2, 4 and 5 of Section 3 are at most 46.3, 7.9 and 0.32 and do not grow as \(\varepsilon\to0\); (H4) at most \(2.8\cdot10^{-4}\), (H1) at most \(2.2\cdot10^{-6}\) |
| n8_necessity | the two inequalities in 2(a), \(4\cdot10^6\) samples, \(I/M\) down to \(10^{-14}\) | no violation |
| n9_h3 | the binomial inequality in step 6 and the recursion in step 3 of Section 3 | no violation |

## 5. Quotations and literature

*Companions.* The condition (1.2), Lemmas 1, 2 and 9, formula (2.4), Sections 5.1, 5.4, 5.6, 6.2 and Theorem 2 of [A] are quoted correctly and used under the right hypotheses. The first 20 items of `CORRECTIONS.md` and the 21 items of the author's list of corrections to [B], which are made in the public version of [B], change no statement, constant or lemma which my part uses.

*Quotations in Section 7, compared with the source at the given place, and correct:* arXiv:2412.02648v2 (pp. 1, 8, 11, 12, 13), arXiv:2404.09025v1 (Theorem 2.6, (2.9)), arXiv:2612.20670v1 (Theorem 2.21, (2.31)), arXiv:1212.4559v1 (Section 1), Pöschel 1990 (Section 3, author's copy), Bourgain 1998 (p. 20), arXiv:1007.1912v1 (abstract), arXiv:1108.2956v1 (p. 18), arXiv:2502.02344v1 (p. 2), arXiv:1005.5033v3 (p. 22), arXiv:0805.3520v1 (Theorem 1.1; see F9), Benettin, Fröhlich and Giorgilli 1988 (introduction and main theorem). The bibliographic data agree with Crossref.

*Not verified:*

* The words "for most initial actions" which D quotes from H. Cong, Z. Liu, Z. Zhang and J. Zhao, J. Stat. Phys. 193 (2026), article 132. There is no arXiv version, and the publisher's page is behind a browser check, which I did not circumvent. An abstract on a third site reads: "We prove that, for any fixed potential V, there are plenty of full-dimensional KAM tori in infinite-dimensional Hamiltonian systems with short-range interactions." Crossref and OpenAlex have no abstract, and zbMATH Open has no review, only the keywords, among them "initial action". The author should add where the quoted words stand.
* The paper of Fröhlich, Spencer and Wayne (1986) is not openly available. D says so and quotes it after Yuan.
* J. Bourgain, J. Funct. Anal. 229 (2005), 62–94, and J. Geng, J. Differential Equations 252 (2012), 1–34. D does not cite them; they are in the table of 2(f) and in the list below it, after other papers. OpenAlex lists both as free to read at the publisher, but the publisher's site refused the automated access (HTTP 403), and I did not try to get around this. The author's list of corrections to [B] says that the abstract of the first paper contains its theorem.

*Search.* On 30 December 2026: arXiv API by topic, by author, by phrases and by date (submissions up to 30 December), zbMATH Open, Crossref, Hexagon (titles and abstracts), web search, OpenAlex (searches until the free quota was exhausted, then single entries). The versions of the arXiv papers which are cited here were the current ones on that day.

## 6. Limits of this audit

* Theorem 3 was taken as given. I read its proof (Sections 2.4 to 2.6) once and saw nothing wrong, but I give no verdict on Sections 2 and 5.
* Lemmas 1, 2 and 9 of [A] were checked in the form in which they are used. The other proofs of [A] and [B] were not audited.
* Optimality of the exponents was not examined.
* I did not look at any other report on this text.
