*Written by an independent AI agent (Grok Bot using Grok Build) about `NOTE.md` in this folder, mainly about Theorem 2 (P319) and the credits. Line numbers refer to the audited file with the sha256 given below. Its findings are carried out in the paper. No human has checked the proof or this report.*

# Referee report on `p322/UNCONDITIONAL-v1.md` (slug `p322-audit-b`, second report)

30 December 2026. Written by an AI model (Claude Opus 5.6) acting as referee B. No human has checked this report.

**Object.** `NOTE.md` in this folder, sha256 `9d8315e214e4b19fb00f9e39d44d59319f6c2068dfa7410c16c927de1fb9eb3f` (checked). My part: Theorem 2, Sections 0–3, 6, 7 and the credits in Section 10. I also checked Sections 4 and 5 line by line, as second reader. I have not seen the report of referee A. Notation is that of the object. (T) is the theorem of P183 and is taken as given.

**Result.**

- **Theorem 2 (P319): VALID**, given (T).
- **Theorem 1 (P322): VALID**, given (T) (second reader).
- I found no mathematical error and no gap.
- (T) is quoted correctly, and nothing else is used from P183.
- Given (T), both questions of Bourgain are answered as they are stated (Section 3).
- All findings are editorial or concern credits. F1, F2, F9 (credits) and F8 (references to files that are perhaps not published) should be settled before publication. Corrected text is given for each finding.

I read the object four times and re-derived every step, read the cited sources at the cited places, and give a second proof of the Poisson limit inside the spectrum (Section 6).

---

## 1. Verdicts

Numbers 5.1–5.10 refer to Section 5 of this report, F1–F9 to Section 4.

| Statement | Verdict | Remark |
|---|---|---|
| (T) as quoted in 0.2 | quoted correctly | Section 2; F3, F7 |
| 1.1–1.4, (1.1)–(1.4), Lemma 1 | VALID | 5.1 |
| (2.1), Lemma 2 | VALID | |
| Lemma 3, contraction for all \(\lvert E\rvert\le2+\lvert\lambda\rvert\) | VALID | 5.2 |
| Lemma 4 | VALID | 5.3 |
| (3.1), Lemma 5(a), (b) | VALID | 5.4 |
| Lemma 6, Corollary 7 | VALID | second reader; 5.5 |
| Lemma 8 | VALID | second reader; 5.6 |
| **Theorem 1**, (0.1), (0.2), "Bourgain's form" | **VALID** | second reader; 5.6; wording F6 |
| Lemma 9, **Theorem 2(a)** | **VALID** | 5.7; credit F9 |
| Lemma 10(i), (ii) | VALID | 5.8; credits F1 |
| **Theorem 2(b)**, \(\lvert E_0\rvert\ge2+\lvert\lambda\rvert\) | **VALID** | 5.9 |
| **Theorem 2(b)**, \(\lvert E_0\rvert<2+\lvert\lambda\rvert\) | **VALID** | 5.9; editorial F4 |
| Remarks 1, 2, 3, 5, 6, 7 (not used in the proofs) | correct | F8 |
| Remark 4 (not used in the proofs) | correct after F5 | |
| Section 9 | correct | |
| Section 10 (credits) | VALID WITH MINOR FIXES | F1, F2, F9 |

---

## 2. The input (T)

I compared 0.2 with `../p183/NOTE-1-MAIN-PROOF.md` (sha256 `257282131a63…`, checked) and `../p183/NOTE-2-WINDOW-GAP.md` (sha256 `fd6b52a6a24f…`, checked).

| (T) | Source (core-b) |
|---|---|
| (T1) | Theorem 1: for every \(\lvert E\rvert\le2+\lvert\lambda\rvert\), density with respect to the angle on \(\mathbb R/\pi\mathbb Z\), \(\lVert f_E\rVert_{L^2}\le\lvert\lambda\rvert^{-2400}\), \(\lVert f_E\rVert_{L^4}\le\lvert\lambda\rvert^{-4800}\). Uniqueness of \(\nu_E\): "Setting" and Lemma 1.1(c). |
| (T2) | Theorem 2, constant \(\lvert\lambda\rvert^{-4800}\), all real \(E,E'\). |
| (T3) | Theorem 3: the same formula, with \(v=\pm1\) and \(\lambda v\) there for \(v=\pm\lambda\) here; \(F_E\) is the density of \(\tan x\), \(x\sim\nu_E\), that is \(f_E(\arctan t)/(1+t^2)\). |

The matrices, the action and the measure \(\nu_E\) are the same. The definition of \(N\) differs; F3 closes this.

**Where (T) is used.**

- (T1): in (2.1), and in Lemma 9 (existence of the density).
- (T2): in Cases 2 and 3 of Theorem 1, and as continuity of \(N\) in Lemma 8.
- (T3): in Theorem 2(a), and in Theorem 2(b) through \(N'(E_0)\) and \(N'(\pm E_*)=0\).
- \(\lambda_0\le\frac14\): in the constants \(9\) and \(2.75\), and in \(0<|t|\le\frac12\) in Lemma 9.

Nothing else from P183 enters a proof. The size of the constants, the \(L^2\) bound, Lemma 1.1(b) and Proposition 2.1 of core-b appear only in Remarks 1 and 2.

**P319 needs much less than (T).** This is useful if (T) should ever have to be weakened. Inside the spectrum the proof of Theorem 2(b) uses (T) only through the existence of \(N'(E_0)\in(0,\infty)\). Text that could be added as a remark (my addition, not needed):

> *Remark.* For \(|E_0|<2+|\lambda|\) one can replace Theorem 1 in Section 7 by (5.1), Corollary 7 and Lemma 5(a). With \(a'=E_0+\frac1n(\alpha-C_1(\beta-\alpha))\), \(b'=E_0+\frac1n(\beta+C_1(\beta-\alpha))\) one has \(n_i(N(b')-N(a'))\to(2C_1+1)\rho(\beta-\alpha)/m\) and \(\omega(b'-a')\to0\), so \(\limsup_n\mathbb P(Y_i\ge2)\le C(\rho(\beta-\alpha))^2m^{-2}\). Moreover \(\kappa(t)\to0\) and \(\omega(t)\to0\) as \(t\to0\) hold without (T), because \(\nu_E\) is unique and has no atoms. So the proof uses of (T) only that \(\rho=N'(E_0)\in(0,\infty)\) exists. With the changes in Remark 4 it gives the Poisson limit for every site law with compact support that is not a point mass, at every \(E_0\) at which \(N'(E_0)\in(0,\infty)\) exists; this proves [Han, Theorem 1.1(2)] again.

---

## 3. Comparison with Bourgain's questions

### 3.1 P322: arXiv:1308.4905v1, Section 5

**Text.** The potential is "independent \(\{0,1\}\)-valued". After recalling that \(k=\frac{d\mathcal N}{dE}\) is bounded for certain small algebraic \(\lambda\), Bourgain writes: "one could ask if Proposition 4 remains valid in this situation. One could actually conjecture that the analogue of Proposition 4 holds for the A-B model in 1D, at small disorder." Proposition 4 is
\[ \mathbb E[H_\Omega\text{ has at least two eigenvalues in }I]\le C|\Omega|^2|I|^2+C|\Omega|\log^2\Big(|\Omega|+\frac1{|I|}\Big)|I|^{1+\beta},\tag{1.14} \]
stated without a condition on \(\Omega\) or \(I\).

**Answer.** Given (T), Theorem 1 answers the conjecture as it is stated, for fair signs and all \(0<|\lambda|\le\lambda_0\) (in Bourgain's normalization \(0<|\lambda|\le2\lambda_0\)).

- *All boxes and all intervals* are covered. For \(|I|\ge\frac12\) the right side of (1.14) is at least \(C/4\), so \(|I|<\frac12\) is no restriction.
- *\(\beta\).* In Proposition 4, \(\beta\) is the Hölder exponent of the site law. A Bernoulli law has none, so "analogue" can only mean "with some \(\beta>0\)". Theorem 1 gives \(\beta=\frac12\) with the same power of the logarithm.
- *Stronger than asked:* the second term of (0.1) has no factor \(|\Omega|\).
- *Weights.* Bourgain does not state the weights of \(0\) and \(1\) in Section 5. In arXiv:1308.4562 he takes fair signs. For other weights nothing is claimed, because (T) is for fair signs.

### 3.2 P319: arXiv:1308.4562v1, Section 1

**Text.** \(V_n=\pm1\) are independent fair signs, and energies are restricted to \([-2+\delta_0,2-\delta_0]\). Proposition 2: "the rescaled eigenvalues of \(H_N\) \(\{N(E-E_0)\mathcal X_I(E)\}_{E\in\operatorname{Spec}H_N}\) where \(I=[E_0,E_0+\frac LN]\) and we let first \(N\to\infty\), then \(L\to\infty\), obey Poisson statistics." Then: "Again one could conjecture the above statement to hold under the sole assumption that \(\lambda\) be sufficiently small."

**Answer.** Given (T), Theorem 2 answers the conjecture as it is stated.

- *Quantifiers.* \(\lambda_0\) is absolute and does not depend on \(\delta_0\). No energy in \([-2+\delta_0,2-\delta_0]\) is excluded, and there is no arithmetic condition on \(\lambda\).
- *Order of limits.* First \(n\to\infty\) for fixed \(L\), then \(L\to\infty\), as in Proposition 2.
- *Meaning.* In arXiv:1308.4905v1, (4.6)–(4.7), "Poisson statistics" is meant "in a weak sense", with intensity \(k(E_0)\) in the variable \(N(E-E_0)\). Convergence in law of the point process with intensity \(N'(E_0)\) is at least as strong.
- *More than asked:* all real \(E_0\), including the edges and the energies between \(2-|\lambda|\) and \(2+|\lambda|\).

---

## 4. Findings

None of these affects the correctness of Theorems 1 and 2.

**F1 (Section 10; credits for Lemma 4 and Lemma 10; should be done).** The two estimates inside the proof of Lemma 10 are in Han's paper with the same arguments, and Section 10 lists Lemma 10 as new without saying so.

- (g1), that \(\theta_c(a)-\theta_c(b)\) is near \(\pi\mathbb Z\), is [Han, Lemma 3.5], proved by the perturbation argument of his Lemma 3.4.
- (g2), that \(\theta_c(a)\) is not near a given direction, is [Han, Lemma 4.5].
- The passage from phases to eigenvalue counts is [Han, Lemma 5.2].
- Lemma 4 is a quantitative form of [Han, Lemma 2.6].
- Han also divides the box into \(m\) blocks and lets \(n\to\infty\) before \(m\to\infty\) [Han, Proposition 5.1].

Text to add after "Han [Han, Lemma 2.3, Definition 2.2, Section 3].":

> Lemma 4 is a quantitative form of [Han, Lemma 2.6]. The estimates for (g1) and (g2) in the proof of Lemma 10 are those of [Han, Lemma 3.5] and [Han, Lemma 4.5], and the passage from phases to eigenvalue counts in Lemma 10(i) is as in [Han, Lemma 5.2]. The arc-mass function \(h_E\) is standard in random circle dynamics; see the references in [Han, Section 1.4].

Under "New", replace "Lemma 10 and the proof of the Poisson limit from two moments" by

> the form of Lemma 10 (the mean count up to \(o(1)\), and additivity of the eigenvalue counts when a box is cut, from the phases of both sides), and the proof of the Poisson limit from the first two moments

and add to the reference [Han]: "Lemmas 2.6, 3.5, 4.5, 5.2, Proposition 5.1".

**F2 (Section 10; credits for [HN]; should be done).** The object cites only Appendix D of [HN]. The closest earlier two-eigenvalue estimate is [HN, Theorem 3.14]. It covers the Anderson–Bernoulli model at every coupling, because "The standard AB RSO does not have critical energies" [HN, Section 1]. Text to add:

> Hislop and Nakano [HN, Theorem 3.14] prove an estimate of this kind for the Anderson–Bernoulli model at every \(\lambda\ne0\): for boxes of length \(L^{\beta'}\), intervals of length \(cL^{-\gamma'}\) and \(\beta'\le\rho_1\gamma'\), \(\sum_{k\ge2}\mathbb P(X\ge k)\le C_\varepsilon\big(L^{\beta'}/L^{\rho_1\gamma'/(1+\varepsilon)}\big)^2\), where \(\rho_1\) is a local Hölder exponent of \(N\). With (T2), \(\rho_1=1\), and only an arbitrarily small power of \(|I|\) is lost; because of this loss it does not give [B1, (1.14)] for \(|\Omega|\) close to \(|I|^{-1}\). They also prove the unfolded Poisson limit under a two-sided Hölder condition on \(N\) near \(E_0\) [HN, Theorem 3.3, Remark 3.4(1)], and they know no example in which it is satisfied. By (T3) and Lemma 9 it is satisfied with \(\rho_1=\rho_2=1\) at every \(|E_0|<2+|\lambda|\). So P319 also follows from (T3), Lemma 9 and [HN].

The paper has appeared: J. Spectral Theory, published online 7 July 2026, doi:10.4171/jst/608 (bibliographic data from Crossref; I read arXiv v1 only).

**F3 (0.1; definition of \(N\); editorial).** In P183, \(N(E)=\mathbb E\langle\delta_0,1_{(-\infty,E]}(H)\delta_0\rangle\); here \(N\) is the finite-volume limit. Text to add in 0.1 after the definition:

> This is the function \(N(E)=\mathbb E\langle\delta_0,1_{(-\infty,E]}(H)\delta_0\rangle\) of [P183]. For a polynomial \(p\), all but \(O(1)\) diagonal entries of \(p(H_n)\) have the law of \(\langle\delta_0,p(H)\delta_0\rangle\), so \(\frac1n\mathbb E\operatorname{Tr}p(H_n)\to\mathbb E\langle\delta_0,p(H)\delta_0\rangle\). Hence the two functions agree wherever the second is continuous, and by (T2) it is continuous everywhere.

**F4 (last lines of the proof of Theorem 2(b); editorial).** "This is convergence in law in the vague topology" is correct but has neither a proof nor a reference. Replace the sentences from "A function \(\psi\in C_c(\mathbb R)\)" to "in the vague topology" by

> Let \(0\le\psi\in C_c(\mathbb R)\) and \(\eta>0\). Choose \((\alpha,\beta]\supset\operatorname{supp}\psi\) and a step function \(\psi_\eta=\sum_lc_l1_{U_l}\) with \(c_l\ge0\), \(\bigcup_lU_l=(\alpha,\beta]\) and \(|\psi-\psi_\eta|\le\eta\) on \((\alpha,\beta]\). Then \(|\int\psi\,d\zeta_n-\int\psi_\eta\,d\zeta_n|\le\eta\,\zeta_n((\alpha,\beta])\), and the same holds for \(\Pi\). So
> \[ \limsup_n\big|\mathbb Ee^{-\int\psi\,d\zeta_n}-\mathbb Ee^{-\int\psi\,d\Pi}\big|\le2\,\mathbb E\min\big(1,\eta\,\Pi((\alpha,\beta])\big)\to0\qquad(\eta\to0). \]
> So the Laplace functionals converge. The numbers of points in compact sets are tight, so the laws of \(\zeta_n\) are relatively compact for the vague topology, and the Laplace functional determines the law of every limit. Hence \(\zeta_n\to\Pi\) in law.

**F5 (Remark 4; correction of a remark that is not used).** For a general site law the constant 9 becomes \(\Lambda=\sup\{\|A_{v,E}\|^2:v\in\operatorname{supp}\mu,E\in K\}\), and then the threshold \(\frac14\) is too large: one needs \(\Lambda g+(b-a)\le\pi-g\). Add after the first sentence of Remark 4:

> Here \(\frac14\) is replaced by a number \(g\in(0,\frac14]\) with \((\Lambda+1)g+\delta_0\le\pi\), \(\Lambda=\sup\{\|A_{v,E}\|^2:v\in\operatorname{supp}\mu,E\in K\}\), and \(C_1\) is chosen with \(C_1>3/\sin^2g\) and \(\kappa_K(5/(C_1\sin g))\le\frac12\). This is possible because \(\nu_E\) has no atoms and depends weakly continuously on \(E\), so \(\kappa_K(t)\to0\) as \(t\to0\).

(Corollary 7 then reads: \(\Delta\ge g\) implies \(\sin\Delta'\le\frac3{C_1\sin g}<\sin g\), so \(\pi-\Delta'\le\frac{3\pi}{2C_1\sin g}\le\frac5{C_1\sin g}\).)

**F6 (0.3, "Bourgain's form"; editorial).** Replace the last sentence, in parentheses, by

> (In [B1, Section 5] the Bernoulli potential takes the values \(0\) and \(\lambda\), and the weights are not stated; I take them equal, as in [B2]. This is the present model with \(\lambda/2\) in place of \(\lambda\), after a shift of the energy by \(\lambda/2\). In [B1, Proposition 4] \(\beta\) is the Hölder exponent of the site law. A Bernoulli law has none, so the analogue is the estimate with some \(\beta>0\).)

**F7 (header and 0.2; editorial).** "Judged VALID by two AI auditors" can be read as two audits of the whole input. Replace by

> each of its two files was judged VALID by one AI auditor; the audit of `core-b` takes the statements (I1)–(I5) from `edges` as given, and the audit of `edges` covers them

**F8 (Section 8; references to files that are perhaps not published; editorial).** Remarks 4, 5 and 6 refer to `RESULT.md`, and Remark 7 to `EDGE-NOTE.md` and `CHECK-EDGE-NOTE.md`. If only this file is published, Remark 5 has no proof, although it contains the claim that Theorem 1 fails for \(|\lambda|>\frac14\), and Remark 6 is about a lemma the reader cannot see. Either publish these files as well, or

- delete Remark 6 and the last sentence of Remark 4;
- in Remark 5 replace "(`RESULT.md`, Theorems E and F)" by a proof. A self-contained one, for every sentence of Remark 5, is in the Appendix below;
- keep Remark 7 only with a link to `EDGE-NOTE.md`.

**F9 (Section 10; credit for Lemma 9; should be done).** That an absolutely continuous stationary measure is equivalent to Lebesgue measure is a known fact for contracting systems, and the first line of the proof of Lemma 9 (the preimages of a null set are null sets) is the first step there too. Text to add to "Due to others":

> For contracting iterated function systems it is known that an absolutely continuous stationary measure is equivalent to Lebesgue measure on the attractor: Mauldin and Simon [MS, Theorem 2] for Bernoulli convolutions, Hu, Lau and Wang [HLW, Theorem 1.1] for self-conformal systems with bounded distortion. Lemma 9 is not a special case: for \(|E|<2+|\lambda|\) one of the two maps \(T_{\pm\lambda,E}\) is elliptic, so it maps no proper arc into itself. For site laws with a density that is bounded below on an interval, Hislop and Müller [HM, Theorem 1] prove a positive lower bound for the density of states.

> - [MS] R. D. Mauldin, K. Simon, *The equivalence of some Bernoulli convolutions to Lebesgue measure*, Proc. Amer. Math. Soc. 126 (1998), 2733–2736. Theorem 2, Lemma 1 (read in the version of 6 February 1997 on the first author's page).
> - [HLW] T.-Y. Hu, K.-S. Lau, X.-Y. Wang, *On the absolute continuity of a class of invariant measures*, Proc. Amer. Math. Soc. 130 (2002), 759–767. Theorem 1.1.
> - [HM] P. D. Hislop, P. Müller, *A lower bound for the density of states of the lattice Anderson model*, arXiv:0705.1707v2 (9 October 2007). Theorem 1.

The claim under "New" (positivity of \(N'\) on the whole open spectrum) can stay as it is.

**Optional.** In the proof of Lemma 8 write "removing the site \(\tau\) gives \(X_{[1,\tau-1]}+X_{[\tau+1,n]}\ge1\), and \(X_{[1,\tau-1]}=0\) by the choice of \(\tau\)".

After my second reading I saw the constructor's file `CHANGES.md` (02:13 UTC). It lists the points F5 and "Optional", a note on the definition of \(N\), and the bound \(|\lambda|\le0.109\) of Section 8 below, as possible changes of wording.

---

## 5. How the delicate points were checked

**5.1 Phases, Lemma 1.** \(F_{v,E}\) increases in \(t\) and does not increase in \(E\). So \(\varphi_j-\theta_j\) is strictly increasing in \(E\) for every \(0\le j\le n\): at \(j=0\) because of \(\varphi_0\), at \(j=n\) because of \(\theta_n\). At an eigenvalue \(\theta_n=\frac\pi2+k\pi\), and (1.3) gives \(k\), so the eigenvalue itself is not counted in \((E,\infty)\), as it should be. The two lifts in 1.3 agree because both send \(0\) to \(-\frac\pi2\). \(\|A_{v,E}\|^2\le(\frac52)^2+2=8.25<9\).

**5.2 Lemma 3 at the edges.** [BDF, Theorem 2.3] gives \(L(E)>0\) for every real \(E\). [BDF, Proposition 3.2] is stated for \(E\in[-\kappa,\kappa]\), \(\kappa=2+\max|\operatorname{supp}|\), so \(E=\pm(2+|\lambda|)\) is included. It is pointwise in \(E\) and uniform in the unit vector. The object uses exactly this, and gets uniformity in \(E\) from continuity at the fixed length \(m(E)\) and a finite cover of \(K_*\). The exponent \(s\) is chosen after \(k_0\), so nothing depends on \(E\). The inequality used is \(e^u\le1+u+\frac{u^2}2e^{|u|}\) with \(u=-2st\).

**5.3 Lemma 4.** The points \(x\) and \(0\) are moved by the same letters at the same energy \(b\). \(h_b\) has the same drift at both points. \(h_a\) has the same drift up to an error in \([0,\kappa(\delta)]\) per step, by (1.2) and Lemma 2 at \(a\). Since \(0\le x_i-y_i\le\pi\), closeness modulo \(\pi\) leaves only the alternatives "near \(0\)" and "near \(\pi\)", and they are the same for \(h_a\) and \(h_b\). The case \(|\sin(x_k-y_k)|\le\frac\delta2\) gives distance at most \(\frac\pi4\delta<\delta\).

**5.4 Lemma 5.** (a) The stopping time is bounded, \(m_\tau\ge0\) always and \(m_\tau\ge\frac12\) on the event. (b) The point is that no mass is gained when a level is crossed: one step before \(T_r\) the gap is less than \(r\pi\), and \(F_{v,a}\) commutes with the shift by \(\pi\), so \(\Delta_{T_r}<r\pi+\delta\) and \(m_{T_r}\le r+\kappa(\delta)\). This also shows that no level is skipped. Conditional optional stopping is applied to the bounded times \(\min(T_r,n)\le\tau\le n\) on \(\{T_r\le n\}\). The constant \(\eta_n=n\Delta N+2\omega+\kappa\) is right.

**5.5 Lemma 6 and Corollary 7.**

- *Signs.* \(\operatorname{Im}(E-v)>0\) and \(g\mapsto-1/g\) preserve \(\mathbb C_+\). \(G\) is a real Möbius image of \(\cot\theta_j\) with determinant \(\cos^2A+\sin^2A=1\), so it also preserves \(\mathbb C_+\). Hence its poles are real and simple, with terms \(\frac{\gamma_i}{p_i-E}\), \(\gamma_i>0\), and \(\alpha\ge0\).
- *Poles.* On \([a',b')\) the difference \(\theta_j(E)-A\) is in \((0,\pi)\), so there is no pole there. \(b'\) itself is a pole; this is the case \(p_i=b'\), which is allowed. For \(p_i\ge b'\) the quotient of the increments is \(\frac{b-a}{a-a'}\big(1+\frac{b-a'}{p_i-b}\big)\le Q\); for \(p_i<a'\) it is less than \(\frac{b-a}{a-a'}\le Q\).
- *Branch.* Only the continuous difference \(\theta_j(E)-\theta_j(b')\in(0,\pi)\) enters, so there is no ambiguity modulo \(\pi\).
- *Gap already at least \(\pi\).* Then Corollary 7 is trivial, and in Section 5 \(m'_j\ge1\).
- *Two solutions of "\(\sin\Delta'\) small".* \(\Delta'\) near \(0\) is excluded by \(\Delta'\ge\Delta\ge\frac14\) and \(\sin\Delta'<\sin\frac14\).
- *Numbers.* \(\frac{2C_1+1}{C_1^2}\le\frac3{C_1}\); \(\frac3{0.247}<12.2\); \(\frac{12.2}{80}<0.247\); \(\frac\pi2\cdot12.2<20\).

**5.6 Lemma 8 and Theorem 1.**

- *Lemma 8.* Removing a site leaves two independent boxes, and interlacing gives a loss of at most one eigenvalue \(\ge a\). \(\{\tau=j\}\) depends on \(v_1,\dots,v_j\). Superadditivity \(u_{n+1+l}\ge u_n+u_l\) gives \(u_{m(n+1)}\ge mu_n\).
- *Case 2.* \(b'>E_*\) means \(E_*-a<(C_1+1)\delta\). \(N(E_*)=1\), and \(n+1\le2n\).
- *Case 3, (5.1).* \(\Delta_\tau\le\frac94+\delta<2.75<\pi-\frac14\), so \(\Delta_\tau^+>\frac14\) by Lemma 1(i). For fixed \(j\) the events \(\{\tau=j\}\) and \(\{\Delta_j^+\ge\frac14\}\) are independent, and the second has the probability of \(\{\Delta_{n-j}\ge\frac14\}\).
- *From the gap for \(I\) to the mass for \(I'\).* If the path for \(I'\) is shorter than \(\pi\), its complement has length at most \(\frac{20}{C_1}\) and \(\sigma_{a'}\)-mass at most \(\kappa(\frac{20}{C_1})\le\frac12\). The mass is that of the stationary measure at \(a'\), and Lemma 5(a) is applied to \([a',b']\) with the same convention. \([a',b']\subset K_*\) and \(\delta'\le\frac12\) hold in this case.
- *Constants.* \(C_1\) depends only on \(\lambda\), and \(\log\frac1{\delta'}\le\log\frac1\delta\).

**5.7 Lemma 9.**

- *\(\mathcal S\) is a closed semigroup.* \(g\in\mathcal S\) means \(1_Z\circ g\le1_Z\) almost everywhere. This is stable under composition, because elements of \(SL_2(\mathbb R)\) preserve null sets, and under limits, because \(g\mapsto1_Z\circ g\in L^1\) is continuous.
- *One letter is elliptic at every \(|E|<2+|\lambda|\):* \(\big||E|-|\lambda|\big|<2\). The other one need not be. Only \(A^{-1}\in\mathcal S\) for the elliptic letter is used.
- *Matrices.* \(A_{-v,E}A_{v,E}^{-1}=\begin{pmatrix}1&2v\\0&1\end{pmatrix}\), \(A_{v,E}^{-1}A_{-v,E}=\begin{pmatrix}1&0\\-2v&1\end{pmatrix}\), \(\operatorname{tr}UY=2-t^2\in(-2,2)\). \((UY)^{-1}U=Y^{-1}\) and \(Y(UY)^{-1}=U^{-1}\).
- *Step 2.* \(|c_i|=|t|^{2^{i+1}-1}\to0\), \(c_i\ne0\), \(a_i\to1\), so \(B_i\to U\), \(B_i\ne U\), and \(\Gamma\) is not discrete. \(\operatorname{Ad}U\) and \(\operatorname{Ad}Y\) are unipotent, so an invariant subspace is invariant under their logarithms.
- *Step 3* is Fubini's theorem. No energy and no \(\lambda\) with \(0<|\lambda|\le\frac14\) is exceptional.

**5.8 Lemma 10.**

- *Order of choices:* \(\epsilon\) fixed, then \(\ell\to\infty\) with \((b-a)9^\ell\le\frac\epsilon4\), then \(c\to\infty\). All bounds are uniform in \(a,b\in K_*\), edges included.
- *Numbers.* \((\frac\pi2+\frac14)\epsilon\le2\epsilon\) in (g1); arcs of length \(2(5+\frac\pi2)\epsilon\le14\epsilon\) in (g2).
- *Random \(y_0\).* \(M_c(a)x\) has law \(\nu_a\) and is independent of \(y_0\), because \((x,v_1,\dots,v_c)\) is.
- *(i)* The discontinuities of \(r_E\) are at \(\frac\pi2+\pi\mathbb Z\), and (g2) with \(y_0=\frac\pi2\) keeps \(\theta_n(a)\) away from them.
- *(ii)* The lattices are \(\frac\pi2+\pi\mathbb Z\) for \(\theta_c\) and \(\pi\mathbb Z\) for \(\varphi_c\) and \(\varphi_c-\theta_c\). The starting distances exceed \(5\epsilon\) and the errors of the increments are at most \(4\epsilon\), so the counts are exactly \(k_1,k_2,k_1+k_2\). \(\varphi_c(a)\) is independent of \(v_1,\dots,v_c\).

**5.9 Theorem 2(b).**

- *\(|E_0|\ge E_*\).* By Lemma 8 the probability of a point in \([-r,\infty)\) is at most \((n+1)(1-N(E_0-\frac rn))=(n+1)\,o(\frac1n)\), because \(N(E_0)=1\), \(N'(E_0)=0\).
- *Second moment.* \(\mathbb E[Y;Y\ge2]=2\mathbb P(Y\ge2)+\sum_{k\ge2}\mathbb P(Y\ge k+1)\). The first term is \(O(m^{-2})\) by Theorem 1. Lemma 5(b) alone would give only \(O(m^{-1})\) for it, so Theorem 1 (or the remark in Section 2) is really needed here. The sum is at most \(2\eta^2\) for \(\eta\le\frac12\).
- *Order of limits.* \(m\) is fixed while \(n\to\infty\), and all \(o(1)\) terms are for fixed \(m\). \(C'\) does not depend on \(m\). Then \(m\to\infty\).
- *Characteristic functions.* \(|e^u-1-u|\le(e-2)|u|^2\) for \(|u|\le1\). \(|\mathbb Ee^{it\cdot Z_i}|\le1\) and \(|e^{w/m}|\le1\), so the products differ by at most the sum of the \(m\) differences.
- *Interval \([0,L]\).* The limit has almost surely no point at \(0\) or \(L\).

**5.10 No circularity.** Theorem 1 uses Sections 1–5. Theorem 2(a) uses (T1), (T3) and Section 6. Theorem 2(b) uses Sections 1–3, 7, Lemma 8, Theorem 1 and Theorem 2(a). No proof uses `RESULT.md`.

---

## 6. Independent derivations

**6.1 A second proof of Theorem 2(b) for \(|E_0|<2+|\lambda|\).** It uses Theorem 1, Lemma 5(b) and the estimates (g1), (g2), but neither Lemma 10(ii) nor characteristic functions. (It is Section 5 of my `REPORT.md`, adapted.)

*Step 1.* Let \(I=(a,b]\subset K_*\) and \(g_j=r_b(\theta_j(b))-r_a(\theta_j(a))\) with \(r_E\) from Lemma 10(i), so \(X_n(I)=W_n-g_n\). As in Lemma 10(i), \(r_j^*:=\mathbb E|g_j|\to0\) as \(j\to\infty\), \(|I|\to0\).

*Step 2.* Cut the box at \(c\), let \(A,B\) be the counts in the two parts, \(X=X_n(I)\), \(D=X-A-B\). As \(\mathbb E[W_n\mid\mathcal F_c]=W_c+(n-c)\Delta N\) and \(\mathbb E[B\mid\mathcal F_c]=(n-c)\Delta N-\mathbb Eg_{n-c}\),
\[ \mathbb E[D\mid\mathcal F_c]=g_c-\mathbb E[g_n\mid\mathcal F_c]+\mathbb Eg_{n-c}. \]
So \(\mathbb E\big|\mathbb E[D\mid\mathcal F_c]\big|\le\eta^*:=r_c^*+r_n^*+r_{n-c}^*\). By reflection the same holds for the conditional mean given \(v_{c+1},\dots,v_n\).

*Step 3.* Cutting one bond is a perturbation with eigenvalues \(\pm1\), so \(|D|\le2\). If \(D<0\), then \(A\ge1\) or \(B\ge1\). If \(D>0\) and \(A\ge1\), then \(X\ge2\). As \(\{A\ge1\}\in\mathcal F_c\), \(\mathbb E[D^-;A\ge1]=\mathbb E[D^+;A\ge1]-\mathbb E[D;A\ge1]\le2\mathbb P(X\ge2)+\eta^*\), and the same with \(B\). Hence \(\mathbb ED^-\le4\mathbb P(X\ge2)+2\eta^*\), \(\mathbb ED^+=\mathbb ED+\mathbb ED^-\le4\mathbb P(X\ge2)+3\eta^*\), and \(\mathbb E|D|\le8\,\mathbb P(X\ge2)+5\eta^*\).

*Step 4.* Let \(I_n=E_0+\frac1nU\), and divide \(U\) into \(M\) equal parts. \(D\) is additive in \(I\), so by Theorem 1 \(\limsup_n\mathbb E|D(I_n)|\le M\cdot C(|U|/M)^2\) for every \(M\). Hence \(\mathbb E|D(I_n)|\to0\) as \(n\to\infty\), \(\min(c,n-c)\to\infty\).

*Step 5.* Divide the box into \(m\) blocks. By Step 4 the counts are additive over the blocks with probability tending to \(1\). By Step 1 \(\mathbb EX_{\Omega_i}(I_l)\to\rho|U_l|/m\), and \(\limsup_n\mathbb E[Y_i;Y_i\ge2]\le C'/m^2\) as in the object. The vector \(Z_i\) differs from a vector of independent Poisson variables with means \(\mathbb P(Z_i=e_l)\) by at most \(\mathbb P(|Z_i|=1)^2+\mathbb P(|Z_i|\ge2)\) in total variation, and \(|\mathbb P(Z_i=e_l)-\mathbb EZ_{i,l}|\le\mathbb E[Y_i;Y_i\ge2]\). Summing over \(i\), the joint law of the counts is within \(C''/m\) of the product of the Poisson laws with means \(\rho|U_l|\), in the limit \(n\to\infty\), for every \(m\). \(\square\)

**6.2 A second proof of Lemma 9.** `REPORT.md`, Section 6: if \(A\) is the elliptic letter and \(A'\) the other one, then for a suitable \(m\ge1\) the word \(A'A^{m-1}\) is elliptic. So both inverses are in \(\mathcal S\). The object's choice of \(UY\) is simpler.

**6.3 A second proof of the estimate asked for in P322.** I read `EDGE-NOTE.md` (sha256 `eba6e73b23dd…`) once, line by line, and found no error. It avoids Lemma 6 and Lemma 8. Besides (T) it uses the contraction (Lemma 3 of the object, or Lemma 1.1(b) of core-b), Lemma 5(a), and the estimate (*) there, which is Lemma 1.3(c) of `RESULT.md`; I checked that one in `REPORT.md`. Its second term is \(C|\Omega||I|^{1+\beta}\), \(\beta<\frac12\), which is still (1.14). So P322 does not depend on Section 4 of the object.

---

## 7. Credits, checked at the sources

| Claim in the object | Source | Result |
|---|---|---|
| Lemma 2, \(W_j\), constant drift, crossings | [Han] v2: Lemma 2.3, Definition 2.2, Proposition 2.5, (3.11), Corollary 4.1 | correct |
| Poisson limit for every \(\lambda\ne0\), linear scale where \(N'\in(0,\infty)\) | [Han] v2, Theorem 1.1(1), (2) | correct; add F1 |
| Lemma 3 close to [Han, Lemma 3.3] | same | correct |
| Formula behind (T3) | [DGK] v1, Theorem 2.4, Corollary 2.5 | correct |
| "\(I\) is enlarged by a power of the length, or a power is lost" | [Kl] v4, Theorem 2.1 (\(\varepsilon\ell^4\)); [Sh] v1, Theorem 3.1 (\(L^4\)); [HN] v1, Lemma D.1; [B2] v1, Lemma 3 (\(CN^7\delta^2+e^{-c\sqrt N}\)) | correct; add F2 |
| Minimal distance of eigenvalues (Remark 3) | [RKFS] v1, Theorem 1 | correct |
| [BDF] as used in Lemma 3 | v2, Theorem 2.3, Proposition 3.2 | correct |
| Positivity of \(N'\) (Lemma 9) is new | [MS, Theorem 2], [HLW, Theorem 1.1], [HM, Theorem 1] | the general principle is known for contracting maps; add F9 |

**Han and Theorem 1.** Han's control of two crossings is asymptotic: for fixed windows on the scale of \(N\) he gets a bound \(O(m^{-2})\) after \(n\to\infty\), without a rate in \(|I|\). So Theorem 1 is not contained in his paper. He says himself that his proof "needs no additional near-resonance estimate for a pair of eigenfunctions".

**Novelty.** All cited arXiv versions are the latest ones (30 December 2026). I searched arXiv, OpenAlex (about half of the queries were refused for rate limits), Zenodo and the web for two-eigenvalue estimates with Bernoulli potentials, level spacing, and positivity of the density of states. I found nothing that contains Theorem 1, Lemma 9 or Theorem 2. The announcement of Paik and Shmalo (arXiv:2612.37168v1, 22 December 2026) on absolutely continuous Furstenberg measures does not overlap with the object. This search is not exhaustive.

---

## 8. Numerical tests (evidence only, not part of any proof)

Scripts and logs are in `num/`. (T1) can hold only for \(|\lambda|\le0.109\), since near \(|E|=2+|\lambda|\) an \(L^4\) density requires \(2+2|\lambda|\le2^{2/3}+2^{-2/3}\). So \(\lambda=0.25\) below is outside the theorem.

- **Formula (T3) where one letter is hyperbolic** (`s1`): formula and difference quotient of \(N\).

| \(\lambda,\ E\) | formula | quotient |
|---|---|---|
| 0.1, 1.95 | 0.6507 | 0.6508 |
| 0.1, 2.00 | 0.8600 | 0.8599 |
| 0.1, 2.05 | 0.2343 | 0.2364 |
| 0.1, 2.08 | 0.00191 | 0.00195 |
| 0.25, 1.80 | 0.3452 | 0.3452 |

  The computed density of \(\nu_E\) was positive in every cell, in agreement with Lemma 9.

- **Lemma 3 at the edges** (`s5`). The principal eigenvalue \(\varrho\) of \(g\mapsto\frac12\sum_v|A_{v,E}e_x|^{-2s}g(T_{v,E}x)\), \(\lambda=0.1\), \(s=0.1\): \(1-\varrho=2\cdot10^{-4}\) at \(E=0\), \(0.011\) at \(E=2\), \(0.058\) at \(E=\pm2.1\).
- **Lemma 6, Corollary 7** (`s3`). 5,722,381 cases, including maximization: largest quotient of the two sides \(0.982\). Corollary 7: 358,884 cases, no violation.
- **(5.1)** (`s6`). 24 cases with \(\lambda=0.1\) and \(0.25\): no violation, and every sample with two eigenvalues in \(I\) had a left gap \(\ge\frac14\).
- **The second step of the proof** (`s6b`). \(\mathbb P(\max_{j\le n}\Delta_j\ge\frac14)/(n|I|)\) stays bounded: for \(\lambda=0.1\), \(n=10^4\), \(|I|=10^{-6},10^{-7}\) it is \(1.9,1.7\) at \(E=0.5\); \(24.6,27.6\) at \(E=1.95\); \(3.9,4.0\) at \(E=2.05\).
- **Theorem 1** (`s4`). \(\mathbb P(X_n(I)\ge2)\big/\big(n|I|+|I|^{3/4}\log\frac1{|I|}\big)^2\le0.12\) in 30 cases with \(\lambda=0.1\), \(0.5\le E\le2.1\).
- **Theorem 2(b)** (`s2`). "Distance" is the total variation distance of the count in each of two adjacent windows to the Poisson law; "cut" is the frequency of \(X_n\ne X^{(1)}+X^{(2)}\).

| \(\lambda,\ E_0\) | \(n\) | distance | cut | covariance |
|---|---|---|---|---|
| 0.1, 1.95 | 500 | 0.101 / 0.103 | 0.26 | −0.136 |
| | 32000 | 0.005 / 0.005 | 0.015 | −0.012 |
| 0.1, 2.05 | 500 | 0.104 / 0.166 | 0.064 | −0.048 |
| | 32000 | 0.003 / 0.004 | 0.003 | −0.002 |

  At the edge \(E_0=2.1\), \(\lambda=0.1\), the mean number of points in \((-5,50]\) is \(0.18\), \(3\cdot10^{-5}\), \(0\), \(0\) for \(n=100,400,1600,6400\).

---

## 9. What I read, and what I did not check

**Read at the source.** Bourgain, arXiv:1308.4905v1 (Propositions 1–6, Section 4, beginning of Section 5) and arXiv:1308.4562v1 (Sections 1–2, Lemma 3, Proposition 5, last section). Han, arXiv:2610.21268v2 (complete). [BDF] arXiv:1706.06135v2 (Theorem 2.3, Proposition 3.2). [DGK] arXiv:2512.00195v1 (Theorem 2.4, Corollary 2.5). [HN] arXiv:2508.21215v1 (Section 1, Theorems 3.3 and 3.14, Remark 3.4, Appendix D). [Kl] arXiv:1101.0900v4 (Theorem 2.1). [Sh] arXiv:1311.6036v1 (Theorem 3.1). [RKFS] arXiv:1102.2109v1 (Theorem 1). [MS] (complete), [HLW] (Theorem 1.1 and its proof), [HM] arXiv:0705.1707v2 (Theorem 1). `core-b/RESULT.md` (statements, setting, Section 6), `edges/RESULT.md` (statements), and the verdicts of the two audits.

**Not checked.** The proof of (T). Han's Lean formalisation. Optimality of the second term in (0.1), which the object does not claim. The numerical checks of Section 11 of the object; I ran my own instead.

---

## Appendix. A self-contained proof of Remark 5 (for F8; my text, not needed for Theorems 1 and 2)

*General facts.* Let \(\lambda\ne0\) and let \(K\) be a compact interval. By Remark 4, Lemmas 1, 2, 3 and 5 and Lemma 10(i) hold on \(K\) with constants depending on \(\lambda,K\). \(\nu_E\) is unique by Lemma 3, so it depends weakly continuously on \(E\). It has no atoms: by stationarity the finite set of its heaviest atoms would be invariant under \(T_{\lambda,E}\) and \(T_{-\lambda,E}\), hence under the unipotent matrix \(A_{\lambda,E}A_{-\lambda,E}^{-1}\); so it would be the direction \((1,0)\), which \(A_{\lambda,E}\) moves. Hence \(\kappa_K(t)\to0\) and \(\omega_K(t)\to0\) as \(t\to0\), and \(N\) is continuous by Lemma 2. For \(a<b\),
\[ N(b)-N(a)=\mathbb P(a\le v+\tan x+\tan y\le b),\qquad x\sim\nu_a,\ y\sim\nu_b,\ v\ \text{independent}. \tag{A.1} \]
*Proof of (A.1).* \(h_a-h_b\) is \(\pi\)-periodic and \(\nu_b\) is stationary for \(b\), so \(\mathbb E[h_a(F_{v,b}(y))-h_a(y)]=\mathbb E[h_b(F_{v,b}(y))-h_b(y)]=1-N(b)\). By Lemma 2, \(\mathbb E[h_a(F_{v,a}(y))-h_a(y)]=1-N(a)\). So \(N(b)-N(a)=\mathbb E\,\sigma_a([F_{v,b}(y),F_{v,a}(y)])\) with \(y\in(-\frac\pi2,\frac\pi2]\). \(\frac\pi2-x\) has law \(\sigma_a\), both ends of the arc are in \([0,\pi]\), the cotangent decreases there, \(\cot(\frac\pi2-x)=\tan x\), and \(\cot F_{v,E}(y)=E-v-\tan y\). \(\square\)

**(a)** *If an estimate of the form (1.14) with some \(C,\beta>0\) holds for all boxes and all \(I\subset K\), \(0<|I|<\frac12\), then \(N\) is Lipschitz on \(K\).*

*Proof.* Let \(I=[a,b]\subset K\), \(\delta=b-a\), \(\Delta N=N(b)-N(a)>0\), and let \(\delta\) be so small that \(2\omega_K(\delta)+\kappa_K(\delta)\le\frac14\) and \(\Delta N\le\frac18\). Let \(p=\lfloor\frac1{4\Delta N}\rfloor\), so \(\frac18\le p\Delta N\le\frac14\). By Lemma 5(b) \(\mathbb P(X_p(I)\ge k+1)\le2^{-k}\), so \(\mathbb EX_p(I)^2\le\sum_{k\ge0}(2k+1)2^{-k}=6\). Let \(n=64p\) and \(X=X_n(I)\). Cutting a bond changes the number of eigenvalues in \(I\) by at most \(2\), so \((\mathbb EX^2)^{1/2}\le64\sqrt6+126<300\). By the formula \(X_n((a,b])=W_n+r_a(\theta_n(a))-r_b(\theta_n(b))\) of Section 7, \(\mathbb EX\ge n\Delta N-2\ge6\). Since \(\mathbb EX\le1+(\mathbb EX^2)^{1/2}\mathbb P(X\ge2)^{1/2}\), \(\mathbb P(X\ge2)\ge(5/300)^2\).

Suppose \(\Delta N\ge R\delta\) with \(R\ge1\). Then \(n\delta\le\frac{16}R\) and \(n+\frac1\delta\le\frac{17}\delta\), and the hypothesis gives \((5/300)^2\le C\frac{256}{R^2}+C\frac{16}R\sup_{0<t<1/2}t^\beta\log^2\frac{17}t\). So \(R\) is bounded by a number that depends only on \(C\) and \(\beta\). \(\square\)

**(b)** *Let \(K\) have interior points and \(\big||E|-|\lambda|\big|<2\) on \(K\). If \(N\) is Lipschitz on \(K\), then \(|E|+|\lambda|\le\frac52\) on \(K\).*

*Proof.* Otherwise there are an interior point \(E_0\) of \(K\) with \(|E_0|+|\lambda|>\frac52\), and \(w\in\{\lambda,-\lambda\}\), \(w'=-w\), with \(|E_0-w|>\frac52\), \(|E_0-w'|<2\). Let \(U\subset K\) be a compact interval around \(E_0\) on which the same inequalities hold. For \(E\in U\), \(A_{w,E}\) is hyperbolic with spectral radius \(r_E\), \(r_E+\frac1{r_E}=|E-w|\), so \(r:=\min_Ur_E>2\). Let \(x_+(E)\) be its expanding direction; \(\tan x_+(E)=\pm\frac1{r_E}\), and \(Sx_+(E)\) is the contracting direction, because \(A^{-1}\) is conjugate to \(A\) by the action of \(S\).

*A resonance.* \(A_{w',E}\) is conjugate to the rotation by \(\phi(E)=\arccos\frac{E-w'}2\), smoothly in \(E\in U\), and \(\phi'\ne0\). So for large \(m\) there is an interior point \(E_1\) of \(U\) with \(T_{w',E_1}^mx_+(E_1)=Sx_+(E_1)\): this is an equation \(m\phi(E)-\psi(E)\in\pi\mathbb Z\) with a smooth \(\psi\). Fix such \(m,E_1\). Let \(y_+(E)=T_{w',E}^{m-1}x_+(E)\), \(p(E)=\tan x_+(E)\), \(q(E)=\tan y_+(E)\). By (1.1) the equation says \(E_1-w'-q(E_1)=\cot(\frac\pi2-x_+(E_1))=p(E_1)\), that is
\[ w'+p(E_1)+q(E_1)=E_1 . \]
(\(q(E_1)\) is finite: \(y_+(E_1)=\frac\pi2\) would give \(T_{w',E_1}^mx_+(E_1)=0\), but \(\tan Sx_+(E_1)=\pm r_{E_1}\ne0\).) Moreover \(p'(E_1)=-D_1<0\), since \(p'=-\frac1{r_E^2-1}\), and \(q'(E_1)=-D_2<0\), since \(x_+\) decreases in \(E\) and \(F_{w',E}(t)\) increases in \(t\) and does not increase in \(E\).

*Lower bound for \(N\).* Let \(s>0\) be small, \(a=E_1-sD_2\), \(b=E_1+sD_1\). Then \(w'+p(a)+q(b)=E_1+O(s^2)\). By stationarity \(\nu_a\ge2^{-k}(T_{w,a}^k)_*\nu_a\) and \(\nu_b\ge2^{-k-m+1}(T_{w',b}^{m-1}T_{w,b}^k)_*\nu_b\). As \(\kappa_K(t)\to0\), a point with law \(\nu_a\) (or \(\nu_b\)) is with probability at least \(\frac12\) at distance at least \(d_0>0\) from the contracting direction, with \(d_0\) independent of \(k\) and \(s\). From such points \(T_{w,a}^k\) (or \(T_{w,b}^k\)) leads to a point at distance \(O(r^{-2k})\) from \(x_+(a)\) (or \(x_+(b)\)). So with \(x,y,v\) from (A.1),
\[ v=w',\qquad v+\tan x+\tan y=E_1+O(s^2+r^{-2k}) \]
with probability at least \(\frac12\cdot2^{-2k-m+1}\cdot\frac14=c\,4^{-k}\). Take \(s=Rr^{-2k}\) with a large constant \(R\). For large \(k\) the sum is then in \([a,b]\), and by (A.1)
\[ \frac{N(b)-N(a)}{b-a}\ge\frac{c\,4^{-k}}{(D_1+D_2)Rr^{-2k}}=c'\Big(\frac{r^2}4\Big)^k\to\infty . \]
So \(N\) is not Lipschitz on \(K\). \(\square\)

**(c)** For \(|\lambda|>\frac14\) take \(K\) just below \(2+|\lambda|\) (this works for every such \(\lambda\); the case distinction in Remark 5 is not needed). There \(\big||E|-|\lambda|\big|<2\) and \(|E|+|\lambda|>\frac52\). By (b) and (a) the estimate (1.14) fails for every choice of \(C,\beta>0\), and so does (0.1). Hence Theorem 1 cannot hold with a \(\lambda_0>\frac14\).

**(d)** *Let \(\lambda\ne0\), \(E_0\in\mathbb R\) and \(\rho\in(0,\infty)\). \(\zeta_n\) converges in law to the Poisson process with intensity \(\rho\,dx\) if and only if \(N'(E_0)=\rho\).* (This is the last sentence of Remark 5, without the condition \(\big||E_0|-|\lambda|\big|<2\).)

*Proof.* "If" is the remark in Section 2 above. Let \(\zeta_n\) converge to this Poisson process. For \(x>0\) let \(X_n^x=\zeta_n((0,x])\) and \(M_n(x)=n[N(E_0+\frac xn)-N(E_0)]\). By Lemma 10(i) \(\mathbb EX_n^x=M_n(x)+o(1)\), and by Lemma 5(b) \(\mathbb P(X_n^x\ge k+1)\le(M_n(x)+o(1))^k\), both uniformly for bounded \(x\). So if \(M_n(x)\le\frac14\) and \(n\) is large, then \(\mathbb E(X_n^x)^2\le6\) as in (a).

*Claim:* if \(x>0\) is so small that \(6(1-e^{-\rho x})<\frac1{16}\), then \(M_n(x)\le\frac14\) for all large \(n\). Otherwise there are infinitely many \(n\) with \(M_n(x)>\frac14\), and, since \(N\) is continuous, \(x_n\in(0,x)\) with \(M_n(x_n)=\frac14\). Then \(\frac14+o(1)=\mathbb EX_n^{x_n}\le\big(6\,\mathbb P(X_n^{x_n}\ge1)\big)^{1/2}\le\big(6\,\mathbb P(X_n^x\ge1)\big)^{1/2}\to\big(6(1-e^{-\rho x})\big)^{1/2}<\frac14\), a contradiction.

For such \(x\) the variables \(X_n^x\) are uniformly integrable and converge in law to a Poisson variable with mean \(\rho x\). So \(M_n(x)=\mathbb EX_n^x+o(1)\to\rho x\), that is \(\frac nx[N(E_0+\frac xn)-N(E_0)]\to\rho\). As \(N\) is nondecreasing and \(\frac{n+1}n\to1\), the right derivative of \(N\) at \(E_0\) is \(\rho\). The windows \((-x,0]\) give the left derivative. \(\square\)
