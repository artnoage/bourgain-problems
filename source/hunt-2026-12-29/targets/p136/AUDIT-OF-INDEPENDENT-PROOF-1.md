*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The findings F1 to F7 are carried out in `INDEPENDENT-PROOF-1.md`. The programs are in `checks`, with the prefix `audit3-`. sha256 of the original report: d74f1b68d856585c4e4307718b22f37849b0edba72fc707dd9dd0124a82fb45f.*

# Audit of the first independent proof (P136)

**Object.** `INDEPENDENT-PROOF-1.md`, sha256 `a35859fb70dbadfc49ac2e7eb6be1832e00e3467e34cb356bede30823d07446e` (checked), 482 lines. Audit of 30 December 2026.
**Part.** The whole note, with the weight on Theorem 1(a),(b), Theorem 3 and Theorem 4.
**Method.** I read the note three times completely and derived every displayed estimate again by hand. Algebraic formulas were checked with exact computer algebra, the combinatorial lemmas by enumeration and exact rational arithmetic. Numerical integration was used only for the consistency tests; it is a sanity check, not a proof.

---

## 1. Verdict

**I found no mathematical error and no gap. The note as a whole: VALID WITH MINOR FIXES.** All fixes concern the text of Sections 1 and 11: a few sentences that claim slightly too much, attribution, and references. No statement, proof, exponent or constant of a lemma, proposition or theorem has to be changed.

| Item | Verdict | Remark |
|---|---|---|
| (2.1)–(2.9), Lemma 2.1 | VALID | |
| Lemma 3.1, Lemma 3.2, Lemma 3.3 | VALID | |
| Proposition 4.1 | VALID | |
| Lemma 5.1 | VALID | |
| Proposition 6.1 | VALID | |
| Proposition 7.1 | VALID | |
| **Theorem 1(a), Theorem 1(b)** | **VALID** | |
| Corollary 1, Corollary 2 | VALID | not the weight of this audit; derived again, no error |
| Paragraph 9B (high modes) | VALID | used in the weighted part of Theorem 3 |
| Theorem 2 | VALID | not the weight of this audit; compactness proof 9C derived again, no error (Theorem 2 also follows from Theorem 3) |
| Lemma 10.1 | VALID | |
| Proposition 10.2 | VALID | |
| **Theorem 3** | **VALID** | |
| **Theorem 4** | **VALID** | |
| Text of Section 1 and Section 11 | VALID WITH MINOR FIXES | findings F1–F7 |

---

## 2. The points of special care

### (a) Section 2: \(H^1\) estimates, time derivatives, global existence

* (2.1): \(\sum\langle n\rangle^{-2}=\pi\coth\pi=3.153\ldots<4\) and \(\langle\sum n_i\rangle\le\sum\langle n_i\rangle\) give both bounds; (2.2) and (2.3) follow. (2.4) holds even with \(j^2\) in place of \(4j^2\).
* (2.5)–(2.7): the signs are right, also when the coefficients depend on \(J\).
* Lemma 2.1(a): \(\|u\|^2=L+h_0\) and conservation of \(H,L\) give \(4\eta^2\le\eta^2+17\Lambda\eta^4\) at a first time with \(\|u\|=2\eta\). This is impossible for \(17\Lambda\eta^2<3\). So \(\|u(t)\|\le2\eta\) holds for **all** \(t\in\mathbb R\), also for times much longer than \(\varepsilon^{-4}\), as Theorem 3 needs.
* Time derivatives of the actions are taken only for the truncated systems, which are ODEs. The final estimates pass to \(H^1\) data by letting \(\Gamma\to\infty\) at fixed \(t\), with Lemma 2.1(b) and \(\sum\langle n\rangle^2||u_n|^2-|u^\Gamma_n|^2|\le\|u-u^\Gamma\|(\|u\|+\|u^\Gamma\|)\). The hypotheses pass to \(\Pi_\Gamma u(0)\), and no constant depends on \(\Gamma\).

### (b) Section 3: coefficients that are functions of the actions

* Lemma 3.1: the five product-rule terms in (c) are complete. The Cauchy estimate \(4\sigma^{-2}\) for second derivatives is right (two steps of size \(\sigma/2\)). Only \(|k|_2\le|k|_1\le2j\) is used, so the number of modes never enters.
* Lemma 3.2: for fixed \((p,q)\) and fixed remaining index the deleted value is determined by momentum conservation. So each coefficient of \(\Theta_1\) is a sum of at most \(2ij\) products; this count is attained in examples and never exceeded. In \(\Theta_2\) there is one product per index.
* Lemma 3.3 needs \(\|DX_\chi\|\le\frac14\) only along the orbit. No convexity of the domain is used.
* Loss in Section 6: the radius goes from \(8\delta\) to \(5\delta\) in \(Q=2E\) steps of size \(3\delta/Q\). Each bracket costs radius \(\sigma/(Q+1)\), \(\sigma=\delta/Q\), and a factor \(C\delta^{-1}\); there are at most \(Q+1\) brackets per step. The degrees \(D_q\) depend only on \(M\). There is no hidden dependence on \(\#A\), \(\Gamma\) or \(\varepsilon\).

### (c) Section 4: first normal form

* The radii go from \(r_2=5R\) to \(r_{p+1}=4R\). In (3.2) with \(i_0=p\) the integral contains only terms of degree \(2j'\) with \(j'\ge p+2\), so its vector field is \(O(\varepsilon^{2p})\).
* \(\|X_{\mathcal R_1}\|\le C_1\varepsilon^{2p}\) with \(p=E=M+6\) is far more than what is needed for \(|t|\le\varepsilon^{-M}\).
* Of \(F\) only the constant \(C_0\) enters, so the result is uniform in \(F\in P(C_0)\). Locality of \(F\) is never used.
* The resonant part of the quartic term is \(\varepsilon^2Z_2=\lambda\varepsilon^2(L^2-\frac12|J|_2^2)\) (checked symbolically).

### (d) Section 5: greedy choice and Gram determinant

* The \(\kappa_j\) (that is, \(k_j\) with the entries outside \(A\) deleted) are integer vectors, because \(W_0\) is a coordinate subspace. They are linearly independent, \(k_j'\) is their Gram–Schmidt component, and \(\prod_j|k_j'|_2^2=\det(\kappa_i\cdot\kappa_j)\ge1\).
* A single \(|k_j'|_2\) can be small. Only the product matters, and only the product is used.
* Vectors \(k\) that reach outside the active set are handled correctly: their outer part lies in \(W_0\subset W\).
* There are at most \(\#A\) steps, since \(\dim W_j/W_0=j\). The total loss is \((K+4r)^{\#A}=B^{\#A}\), and (1.1) turns this into \(\delta\le\varepsilon^\tau\).
* I tried to break the lemma with 270 exact rational examples (geometric sequences, nearly resonant data, data nearly orthogonal to several integer vectors, up to 5 greedy steps). All satisfy (i), (ii), the Gram identity and the bound.

### (e) Sections 6 and 7: small denominators, domains, continuity, energy

* (6.3) holds on the whole complex ball \(B_{8\delta}\): \(|k\cdot J|\ge32r\delta-16r\delta\ge\delta\).
* The gain per step is \(C\varepsilon/\delta^2\le C\varepsilon^{1/2}\). Further \(\|DX_\chi\|\le C\varepsilon^2/\delta^3\le C\varepsilon^{5/4}\), and \(J\) moves by \(C\varepsilon^2/\delta\le C\varepsilon^{7/4}\ll\delta\). The flow of \(\chi\) preserves \(\|y\|\) exactly. So all domains fit.
* \(\mathcal K\) is only required to satisfy \(\mathcal K=-\mathcal K\) and (6.2). Closure under addition is never used; this matters for Section 10, where \(\mathcal K\) does not come from a subspace.
* Energy: \(\frac d{dt}(h_2+Z)=\{h_2+Z,\mathcal R_2\}\), because \(Z\) and \(h_2\) commute with \(h_0\). Hence \(||J(w(t))|_2^2-|J(w(0))|_2^2|\le C\varepsilon^2\) and \(|\Delta|_2^2\le\frac{11}5\delta|\Delta|_2+C\varepsilon^2\).
* Continuity argument: \(\frac\delta{20}+\frac{12}5\delta+\frac\delta{10}=2.55\,\delta<3\delta<4\delta\), so the solution cannot reach the boundary of \(\mathcal D(4\delta)\).
* Order of constants: \(\varepsilon_0\) depends only on \(M,R,\lambda,C_0\), not on \(\tau,A,\Gamma,F\). \(\lambda\ne0\) is used in (6.8) and (7.5).
* Theorem 1(b): the weighted sum outside \(A\) comes from conservation of energy and \(|d_n|\le d_n+2J_n(v(0))\). This is correct.

### (f) Section 10: re-centring

* **One interval.** The displacement is at most \(4\delta_i\) for a time \(\le c_1\delta_i/(\varepsilon^4\alpha)\le\varepsilon^{-5}\). The high resonant monomials are kept. Their total effect satisfies \(|\Delta_h|_1\le Cc_1\delta\), and \(|J(w(0))\cdot\Delta_h|\le Cc_1\delta^2\), because only high \(k\) with \(|k\cdot J^0|<K\delta\) remain. The term \(Cc_1\delta^2\) is absorbed by the choice of \(c_1\). The order of choice (first \(C\), then \(c_1\), then \(\varepsilon_0\)) is stated and respected.
* **Number of intervals, sum of errors.** The number is finite for every \(t\), since \(\delta_i\ge\varepsilon^{1/4}\), and it needs no bound. On a full interval \(4\delta_i=4c_1^{-1}\varepsilon^4\alpha\cdot(\text{length})\), so the sum is at most \(4c_1^{-1}\varepsilon^4\alpha(t-t_0)+4\varepsilon^{1/8}\). Nothing else accumulates: each interval starts again from the exact solution \(v\) with its exact conservation laws, and the normal form is not iterated.
* **Lemma 10.1.** \(\mu_2\ge N/(2r)\) and \(\mu_3\ge\sqrt N/r\) are correct in all four cases. In (10.2), two factors \(N^{-1/2}\) and one factor \(N^{-1/4}\) give \(N^{-5/4}\).
* **Exponent \(5/44\).** With \(\ell=\log(1/\varepsilon)\), the low part is \(N_1^{5/2}\ell^{-5/4}\) and the high part is \(N_1^{-1/4}\) (from 9B). They balance at \(N_1=\ell^{5/11}\), which gives \(\ell^{-5/44}\). Without weights \(N_1^{1/2}\ell^{-5/4}\) and \(N_1^{-2}\), at \(N_1=\ell^{1/2}\), give \(\ell^{-1}\).
* **Exponent \(1/2\) in Theorem 4.** It comes from \(\mu_3\ge\sqrt N/r\) and \(N\sim\vartheta\ell\): the tail factor is \(e^{-a\sqrt N/r}\). The power \(N^{9/4}\) is \(-\frac54+\frac52+1\).
* **All conditions at once.** \(B^{2N+1}\le\varepsilon^{-1/8}\), \(\alpha\ge\varepsilon^{1/2}\), \(N/(2r)\ge1\), \(\sqrt N/r\ge1\), \(\mathfrak s\varepsilon^{1/2}\le\varepsilon^{1/4}\) and the factor \(\le\frac12\) hold together for small \(\varepsilon\). The bootstrap in \(\Xi\) closes: \(\Xi(t_*)\le C\varepsilon^{2c_2}<\varepsilon^{c_2}\).
* **High modes with weights.** Theorem 3 uses 9B; Theorem 4 uses conservation of energy through (10.8). Both are correct.

### (g) Consistency tests

**(g1) Instability example: no contradiction.** I used the statement and the choice of parameters of Theorem 3 in the first version of `NOTE.md`; I did not audit it.
* The data there are essentially \(J_\nu=b^{-j}\) at \(\nu=10j+2c+2\), \(0\le c\le4\), with \(b\approx e^{20a}\). The action moves within a time \(\varepsilon^{-M}\), where \(M\ge80\,b\).
* Theorem 1 would need \(\#A\ge\frac{5}{4\log b}\log\frac1\varepsilon-O(1)\) active modes, so (1.1) would require \(108(M+6)<b^{1/5}\). This fails by a wide margin.
* Proposition 7.1 does not apply either. The vectors \(e_\nu-b\,e_{\nu+10}\) have length \(b+1\le2r\) and are resonant up to \(O(\varepsilon^2)\) (with a constant depending on \(b\)), and the last modes of the chain are far below the scale \(\delta\). So \(W\) contains all modes of the chain, and there is no gap at any scale \(\delta\le1\).
* The time \(\varepsilon^{-M}\) is much longer than \(\varepsilon^{-4}\exp(c(\log\frac1\varepsilon)^{1/2})\) (Theorem 4), and Theorem 3 is trivial for \(\varepsilon^4|t|\ge\log\frac1\varepsilon\).
* In general the note forces every such example to have \(M(a)\ge\max(4,\,e^a/108-7)\). This is compatible with the upper bound \(Ce^{20a}\) of the example.

**(g2) Exact resonances with four or six modes: no contradiction.** Let \(k\cdot J^0=0\) and let only the resonance \(k\) be present. Then \(J=J^0+xk\), and conservation of \(L\) and \(h_2+\varepsilon^4Z\) gives
\[
\tfrac{|\lambda|}2\varepsilon^2|k|_2^2x^2\le2\varepsilon^4\sup|Z|,\qquad\text{so }|x|\le2\varepsilon\Big(\frac{\sup|Z|}{|\lambda||k|_2^2}\Big)^{1/2}.
\]
The actions \(I\) do start to move with speed \(\varepsilon^6\), but the motion stops after a change of \(J\) of size \(O(\varepsilon)\), the width of the resonance. The same argument works for several resonances \(k\perp J^0\). Theorem 3 (bound \(1/\log\frac1\varepsilon\)) and Theorem 1 (bound \(\varepsilon^\tau\), \(\tau<\frac14\)) hold with much room. The numerical runs in Section 5 show this linear dependence on \(\varepsilon\).

### (h) Section 11 against the literature

**I did not find Theorem 1, 3 or 4 in the literature** (details in Section 4). Bourgain's survey of 2004 could not be read and should be checked by someone with library access. Two statements of Section 11 say more than is proved or than the cited papers support: F1 and F6 below.

---

## 3. Findings

All findings are minor. F1, F2, F3 and F6 should be fixed before the note is used. F4 and F5 are cosmetic. F7 is a list of references.

**F1. Section 11, "Settled": the sentence on Remark 3 of Pöschel's paper.** *Minor, but it concerns the headline.*
*What is wrong:* the note says that the question "has a positive answer for polynomially long times if the strip is wide enough, and for the times of Theorem 4 in general". Pöschel asks whether his Theorem 1.1 extends to general analytic data, and that theorem is about exponentially long times. So the note gives a partial answer. The note also does not say that his equation has Dirichlet conditions.
*Corrected text:* "Remark 3 of Pöschel's paper asks whether his theorem, which holds for exponentially long times, extends to general analytic data. Theorems 1 and 4 give a partial answer, for shorter times: stability for \(|t|\le\varepsilon^{-M}\) if the strip is wide enough, \(a>a_0(M)\), and for \(|t|\le\varepsilon^{-4}\exp(c(\log\frac1\varepsilon)^{1/2})\) in every strip. (Dirichlet conditions on \([0,\pi]\) correspond to odd data; for local \(F\) the odd functions form an invariant subspace, and the mass term is removed by a gauge transformation.) Exponentially long times are not reached."

**F2. Section 11, "Not settled (1)".** *Minor; an update.*
*What is wrong:* "Neither is a counterexample to stability" is correct for the two obstacles named there. But the paragraph reads as if stability for all \(M\) in a fixed strip were open for the whole class. If the instability theorem of (g1) is confirmed, it is false.
*Corrected text (to be added):* "For general \(F\in P(C_0)\), stability for all \(M\) in a fixed strip is false: there is \(F\) in the class such that for every \(a>0\) some data \(|u_n(0)|\le C\varepsilon e^{-a|n|}\) have an action that changes by \(c\varepsilon^2\) within \(\varepsilon^{-M(a)}\) [reference]. Theorems 1 and 4 show \(M(a)\ge\max(4,e^a/108-7)\). Open are the true size of \(M(a)\), whether some \(M>4\) is admissible for every \(a>0\), and local \(F\)."

**F3. Section 11, "Due to others": the fourth order normal form.** *Minor; attribution.*
*What is wrong:* the note credits Bambusi and Pöschel (1999) with the integrability of the fourth order normal form. Pöschel quotes it (Lemma 2.2) from Kuksin and Pöschel, and Bambusi refers to the same paper.
*Corrected text:* "The fourth order Birkhoff normal form of the cubic NLS, which contains only the terms \(|u_i|^2|u_j|^2\), is due to S. Kuksin and J. Pöschel (Ann. of Math. 143 (1996), 149–179, for Dirichlet conditions; quoted in Pöschel 1999, Lemma 2.2). D. Bambusi observed that it is convex on level sets of \(L\) and used this to prove long-time stability (…); J. Pöschel simplified the proof (…)."

**F4. Section 1, after Theorem 4: "Claim 3 is proved twice, by independent arguments".** *Cosmetic.*
Both proofs use Sections 2–4, and for the weighted sums both use 9B.
*Corrected text:* "So Claim 3 is proved twice, by two different arguments that share the first normal form (Sections 2–4) and, for the weighted sums, the high-mode estimate 9B: …"

**F5. Section 1, after Theorem 1: "wherever these modes are".** *Cosmetic.*
This is true for (a). In (b) the bound contains \(a_*=\max_{A\cup\{0\}}\langle n\rangle^2\).
*Corrected text:* add "(in (b) at the price of the factor \(a_*\))".

**F6. Section 11, "New": "for polynomial times Theorem 1(a) extends the theorem of Bambusi and Pöschel from finitely many modes to that many".** *Minor; the comparison is not accurate.*
*What is wrong:* (i) Bambusi's constants are explicit. His condition (1.3), \(\varepsilon<(\varepsilon_*/C(\mathcal J)^5)^n\) with \(C(\mathcal J)=\sum_{i\in\mathcal J}i^2\), already allows a number \(n\sim c\log\frac1\varepsilon/\log\log\frac1\varepsilon\) of lowest modes; the note says so itself one paragraph earlier. (ii) For \(n\le4\) modes the variation \(\varepsilon^{2+1/n}\) in both papers is smaller than \(\varepsilon^{2+\tau}\), \(\tau<\frac14\). So Theorem 1 does not contain their theorem even for polynomial times.
*Corrected text:* "For polynomial times Theorem 1(a) allows \(c(M)\log\frac1\varepsilon\) active modes, with constants that do not depend on their position, and a tail of relative size \(\varepsilon^{1/4}\). Bambusi's Theorem 1.1, whose constants are explicit in \(\sum_{i\in\mathcal J}i^2\), allows about \(\log\frac1\varepsilon/\log\log\frac1\varepsilon\) lowest modes and a tail of relative size \(\varepsilon\), but gives exponentially long times. Neither statement contains the other."

**F7. Missing references.** *Minor.* I suggest one sentence on each of these:
* J. Bourgain, J. Anal. Math. 80 (2000), 1–35: modulation of the resonant frequencies by the quartic term, for long-time stability of many *random* small data (so described in the introduction of Bernier–Faou–Grébert). He also uses "recentered actions" (see Bernier–Camps, Section 1.3); this is not the re-centring in time of Section 10, and a remark would avoid confusion.
* D. Bambusi, P. Gérard, arXiv:2312.02833 (Math. Z. 307 (2024), 54): exponentially long stability near \(N\)-gap states of the perturbed Benjamin–Ono equation, \(N\) fixed.
* J. Bernier, N. Camps, arXiv:2402.04122v2: most data in high regularity. They write that the work of Bourgain and Kaloshin "strongly suggests that such a result should not extend to the infinite dimensional setting", where "such a result" is stability of every small solution (Section 1.2.1). The note should be placed against this sentence.
* G. Huang, arXiv:2610.34601v3 (17 December 2026): actions of perturbed KdV near compact families of finite-gap tori, times \(T_0/\varepsilon\). The paper quotes S. Kuksin, "Three theorems on perturbed KdV" (2008), Theorem 2, and an unpublished draft of T. Kappeler and S. Kuksin (2009), where the increment of the actions is split into a vector in a resonance space and a remainder and then bounded by a quadratic energy estimate. This is the closest precedent for the mechanism on the averaging time scale. It treats data near finitely many open gaps, not all \(H^1\) data, and has no logarithmic rate.
* J. Bernier, M. Procesi, arXiv:2610.26044v1 (19 October 2026): full-dimensional tori for NLS on the circle without parameters. The introduction reports long-time preservation of the actions for most small data, and for *all* small data only in the integrable case (Grébert–Kappeler).
* R. Feola, J. E. Massetti, arXiv:2303.07459 (J. Funct. Anal. 287 (2024)): completely resonant NLS, all data with a smallness condition; bounds for Sobolev norms, no statement on the actions.

---

## 4. Literature: what I read and what it says

* **Bambusi, Math. Z. 230 (1999)**, read as mp_arc 98-153 (5 March 1998). Theorem 1.1: conditions (1.3) as in F6 and \(\sum_{k\notin\mathcal J}k^2|u_k^0|^2/2\le C_1C(\mathcal J)^2\varepsilon^3\); variation \(\le C_2C(\mathcal J)^3\varepsilon^{2+1/n}\); times \(\le C_3\exp(\varepsilon_*/(C(\mathcal J)^5\varepsilon^{1/n}))\). Corollary 1.4 treats data with \(\sum e^{\beta|k|^\alpha}|u_k|^2/2<\infty\), \(\alpha>1\), hence entire functions. Neither a fixed strip nor \(H^1\) data are covered.
* **Pöschel, Nonlinearity 12 (1999).** Theorem 1.1: tail \(\le\delta^{3/2}\) in \(L^2\), variation \(\le c_1\delta^{2+1/n}\), times \(\le\exp(1/(c_2\delta^{1/n}))\), \(c_i\sim\sqrt n\). Remark 3: "It is an open question, however, whether the result extends to general analytic initial data."
* **Bernier–Faou–Grébert, Annals of PDE 6 (2020)**, read as arXiv:1812.11414 (introduction and main statements): generic small data, high Sobolev regularity. The description in the note is correct.
* **Bernier–Camps**, arXiv:2402.04122v2, and **Bambusi–Gérard**, arXiv:2312.02833v1: see F7. Neither contains Theorem 1, 3 or 4.
* **Bourgain, Ergodic Theory Dynam. Systems 24 (2004), 1331–1357**: closed access; I saw only the abstract ("a partial survey … Some new results are also presented"). Papers that quote it attribute two things to it. (i) Equation (2.14): the time scale \(\exp(c(\log\frac1\varepsilon)^2/\log\log\frac1\varepsilon)\) for exponentially decaying data; according to arXiv:2610.29307v1, Section 1.1, this is for "independently variable frequencies", that is, with external parameters. (ii) Page 1348: the question what can be said about the actions of a discrete NLS with arbitrary on-site potential (quoted in arXiv:2303.01077, Problem 1.1). Neither is one of the theorems of the note, but **the survey itself should be checked before the word "new" is used in public.**
* **Pöschel, Math. Z. 213 (1993)**: seen only through A. Delshams' lecture notes (Section 1.3.4, Lemma 1.7), as in the note. The description there is correct.
* **Bounemoura, arXiv:1006.2296**, introduction: the note quotes the result of Bourgain and Kaloshin correctly, and its explanation why this does not contradict Theorem 1 is right.
* Searches for later work (arXiv up to December 2026) gave only results for generic data, for equations with external parameters, for data near finitely many modes or gaps, or for norms instead of actions.

**Conclusion.** Theorem 1 (about \(\log\frac1\varepsilon\) active modes at arbitrary positions), Theorem 3 (a rate for all \(H^1\) data) and Theorem 4 (every strip) appear to be new, subject to the check of Bourgain's survey.

---

## 5. Tests

| File | What was tested | Result |
|---|---|---|
| `t1_brackets.py` | exact arithmetic: (2.5)–(2.7); Lemma 3.2 with \(J\)-dependent coefficients; the count \(2ij\); \(\{h_2,\chi\}=-P^\#\); resonant part of \(T_4\) | all true |
| `t2_lemma101.py` | enumeration of resonant pairs for 9B and Lemma 10.1: \(j=3\), entries \(\le40\) (29122 pairs); \(j=4\), \(\le14\) (47117); \(j=5\), \(\le7\) (22421) | no violation |
| `t3_lemma51.py`, `t3b_multistep.py` | Lemma 5.1 in exact rational arithmetic, 270 examples, up to 5 greedy steps | no violation |
| `t4_resonance.c`, averaged system | exact resonances \((-1,-1,2)\vert(-2,1,1)\) and \((-3,1,2)\vert(-2,-1,3)\), \(\varepsilon=0.2,\ldots,0.0125\) | largest change of \(J\) in \(\ell^1\): \(0.1146\,\varepsilon\) and \(0.020\,\varepsilon\), linear in \(\varepsilon\) as in (g2) |
| `t4_resonance.c`, full truncated equation up to \(5\varepsilon^{-4}\) | the same two resonances, \(\varepsilon=0.3\to0.1\); then all four nontrivial resonances with \(\vert n\vert\le3\) | \(0.0177\to0.0065\) and \(0.0068\to0.0009\); at most \(0.0024\) |
| `t5_second_nf.py` | one step of Section 6: oscillation of \(J(y)\) and of \(J(w)\) | fitted orders \(\varepsilon^{2.00}\) and \(\varepsilon^{4.24}\): signs and gain are right |
| `t6_sums.py` | (2.1)–(2.4), (10.1), and (10.2) with \(j=3\), on test sequences | no violation; the ratio in (10.2) decreases with \(N\) |

---

## 6. Limits of this audit

* Bourgain (2000, 2004), Kuksin (2008), the Kappeler–Kuksin draft and Kuksin–Pöschel (1996) are known to me only through abstracts, reviews or quotations in other papers.
* The instability theorem of (g1) was used as given; its proof was not checked.
* The proofs of Corollaries 1, 2 and Theorem 2 were derived again step by step, but I did not test them with examples as I did for Theorems 1, 3 and 4.
* The author's own scripts were not rerun; the same facts were tested with my own programs.
* I did not open the two existing audits of the other version, nor `INDEPENDENT-PROOF-2.md`.
