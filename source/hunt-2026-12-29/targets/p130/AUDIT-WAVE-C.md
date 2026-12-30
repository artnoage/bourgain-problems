*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is version 9 of `NOTE-WAVE-RANDOM-POTENTIAL.md`. The addendum to [B] = `NOTE-NLS-RANDOM-POTENTIAL.md` that is mentioned here is `ADDENDUM-NLS-RANDOM-POTENTIAL.md`; the version read here was an earlier one, and `AUDIT-NLS-ADDENDUM.md` is an audit of the whole addendum. The findings on the note are corrected in the published version, among them finding 1, a false bound in the wording of Theorem 4. sha256 of the original report: 75bbf00dc3dd368cad4f72489245867a3fe389f884b7b8c20f5b0acc78d1301b.*

# Audit of `NOTE-WAVE-RANDOM-POTENTIAL.md`: Appendices A and B, Sections 8 and 9, second reading of Sections 4.4–4.8

**Verdict for my part as a whole: VALID WITH MINOR FIXES.** I found no gap and no error in a proof. Six places need corrected wording: the statements of Theorems 3 and 4, three places in Section 8 and one in Section 9. The most important is finding 1: as worded, Theorem 4 contains a bound which is false for small \(\mathfrak r\). Its proof gives the correct bound.

I re-derived every step of my part by hand at least twice, with the text open. The file has the sha256 6f07fe66…a0711dc. I did not open any report of another referee. Appendix C, and so Theorem 5, was not audited.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 4.6 (a), (b), (c) | VALID |
| Section 4.6, one level, (4.12)–(4.16) | VALID |
| Lemma 4.7, (4.17), the estimates of \(S_1\) and \(S_2\) | VALID |
| Section 4.8, \(\mathbb P(B_0\setminus G)\le2^{-m_0/2}\) | VALID |
| Lemma A.1 with (A.2) | VALID |
| Lemma A.2 | VALID |
| Lemma A.3 | VALID |
| Theorem 2 under (H1′), Section A.4 | VALID |
| Theorem 3, with Corollaries 1 and 2 in its setting | VALID WITH MINOR FIXES (finding 2) |
| Remarks 1 and 2 after A.4 | VALID |
| Remark 3, with Lemmas 4, 5 and Proposition 4 of the addendum to [B] | VALID |
| Lemma B.1 | VALID |
| Theorem 2 with the weights of B.2 (new Lemmas 4.7 and 4.8) | VALID |
| Lemma B.2 | VALID |
| Theorem 4, with Corollaries 1 and 2 in its setting | VALID WITH MINOR FIXES (finding 1) |
| Final remark of Appendix B (Theorems 3 and 4 combined) | VALID |
| Section 8 | VALID WITH MINOR FIXES (findings 3–5) |
| Section 9 | VALID WITH MINOR FIXES (finding 6) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

### To be corrected (all minor)

**1. Theorem 4, assertion (vi).** The theorem changes only the domain of \(\Xi\). But (vi) also contains the bound \(|\mathbf q_j'|\le4j^{-3/2}\), and for small \(\mathfrak r\) this contradicts \(|\mathbf q_j'|^2\approx I_j\). Example: \(\mathsf h(x)=x^{1/2}\), \(\mathfrak r=\frac1{10}\), \(j=900\). Then \(I_j^{1/2}\ge0.035\), but \(4j^{-3/2}<0.0002\). The proof in B.3 gives \(|\mathbf q_j'|\le R_1j^{-3/2}\), and nothing more is used. *Replace by:* "where in (vi) the domain of \(\Xi\) is \(\{|q_j|\le R_1j^{-3/2}\}\) and the bound for \(\mathbf q_j'\) is \(|\mathbf q_j'|\le R_1j^{-3/2}\)". (Theorem 5 is already worded in this way.)

**2. Theorem 3, assertion (vi).** Theorem 1 says that \(\Xi\) depends on \(V,\mu,G\) only. In A.4 the definition of "fast" contains \(C_0\), so \(\Xi\) also depends on \(C_0\). The proofs need only that \(\Xi\) does not depend on \((I_j)\), and this is true. *Add to Theorem 3:* "In (vi) the map \(\Xi\) depends also on the constant \(C_0\) of A.4, i.e. on \(V_1,(\kappa_i),(\kappa_i')\), but not on \((I_j)\)."

**3. Section 8, "What is proved", fourth sentence.** "For smoother random potentials the actions have to decrease faster" claims a necessity which is not proved. *Replace by:* "For smoother random potentials we obtain only actions which decrease faster; we do not prove that this is necessary. If \(\kappa_i\ge c_0e^{-\Upsilon(i)}\) …" The same words in B.1 ("Then the actions have to decay faster than every power, too") should get the addition "in this proof".

**4. Section 8, Kuksin's problem, last sentence.** His Example 3.3 has a potential which is smooth in \(x\). For such potentials polynomial decay is not obtained, and the text should say so. *Replace by:* "For smaller \(M\) the problem is not answered here. Nor is it answered for potentials which are smooth in \(x\), as in his Example 3.3: there we have, under lower bounds for the \(\kappa_i\), only actions which decrease faster than every power of \(j\) (Theorem 4)."

**5. Section 8, Bourgain's question.** "A first answer" (twice) can be read as a claim of priority, and "remains open" is a statement on the whole literature. Section 9 says that a preprint exactly on the subject could not be read, so neither is established. *Replace* "a first answer" by "a partial answer", and "remains open" by "is not known to us".

**6. Section 9, Bourgain, J. Funct. Anal. 229 (2005), 62–94.** "Not openly available" is wrong. Crossref lists the publisher's open-access user licence for the published version since 17 July 2013, and OpenAlex marks the article as free to read. *Either* read the paper and quote it directly, *or* write only "we quote it after the introductions of the following papers". (My own request was answered by a robot check, so I have not read it.)

### Optional

* Section 8, "The exact quantifiers": "there is one torus" should be "there is at least one torus", since item 6 claims no uniqueness.
* Section 8, item 3: the actions are smaller than a large power of \(\kappa_j\) only for large \(j\).
* Section 8, last paragraph: the nonlinearity also enters through \(P\) being real, \(|\gamma|\ge4\), and \(P=\mu\int G(y)\,dx\), which gives the equation in Section 6.2.
* B.3: \(J_n\to\infty\) is used in Section 5.2 for the choice of \(n_i\). It holds trivially, but it is not mentioned.
* Section 9: for Dong–Jian–Yuan the text says "introduction and theorem read", but it also quotes their Appendix A.2.
* Section 9: Tong and Li (abstract, p. 2, p. 6) name a second source of the question, Bourgain, Russian Math. Surveys 59 (2004), 231–246, Section 3. I found no open copy.
* Terminology: Bernier and Procesi (p. 4) call their tori "full-dimensional" but "not maximal", because they do not expect a two-sided bound for each mode. By Section 1.3, item 3, the same applies here in the coordinates \(q\). One sentence would help.
* Section 1.4, last sentence, rests on Remark 1 in C.5, which is still being revised.

## 3. Special care (a): my list of the places in Sections 3–6

No place is missing in A.4, B.2 or B.3, apart from the trivial \(J_n\to\infty\) above.

| Used | Place | Treated in |
|---|---|---|
| Small potential, or derivative matrix close to 1 | (3.1), definition of "fast"; (3.7) | A.4, Section 3 |
| | (H1), (4.10) | (H1′), (A.6) |
| | Lemma 4.6(a) and (4.11); (b); (c) | A.4 (a), (b), (c) |
| | Section 4.8 (Markov); Theorem 2(d) | A.4 |
| | 5.1, (H1) for \(\lambda_j^{(N)}\); 5.2, choice of \(n_i\) | A.4, Sections 5 and 6 |
| | 6.1: sign of \(\psi_j\), (6.1), \(L>0\) | A.4, Lemma A.2, (P) |
| \(J_n,\beta_{n,j},g_n\) | (4.9) | (B.5) |
| | (4.8), Lemma 4.7, number of classes | B.2, Lemma B.1 |
| | (4.16): only \(g_n(0)=1\) | B.2 |
| | Lemma 4.8, (4.18), "Dynamics" | B.2, \(\Gamma_n=1\) |
| | Lemma 5.1, (5.5), (5.6) | Lemma B.2, B.3 |
| Power form of \(I_j\) | (5.1), Lemma 5.1 | Lemma B.2 |
| | (5.10); Proposition 5.2(b), (c) | B.3 |
| | 6.3 (iv); 6.4, domain and tail | B.3, last paragraph |

Lemma 2.1 is replaced by Lemma A.2. Lemma 2.2 uses only Lemma 2.1(b), (c), as claimed. Sections 4.1–4.3 assume of the weights only \(\beta\ge1\), \(g(0)=1\) and the submultiplicativity of \(g\).

## 4. Special care (b): Appendix A

* **(A.2).** With \(f=\psi_j\), \(g=\psi_m\) one gets \(2\int f^2(g\chi)'=\int(f\chi[f,g]+fg[f,\chi])\). This is \(1\) for \(j=m\). For \(j\ne m\) it is the integral of an exact derivative with zero boundary values.
* **Lemma A.1** needs only simple eigenvalues and the completeness of the cosines. (P) is not used.
* **Lemma A.2.** The exceptional pairs are finitely many because \(|a^2-j^2|\ge a+j\). The constants are uniform: perturbation bounds for large indices, continuity on the compact set \(\mathcal K_0\) for the others.
* **Lemma A.3.** All steps are correct. \(C_0,J_*,\delta_0\) depend only on \(\mathcal K_0\) and on which \(\kappa_i'\) vanish, and they are fixed before \(m_0\).
* **Small \(\kappa_i'\)** are harmless. \(e'\) uses only finitely many \(i\le J_*\), and \(m_0\) is chosen afterwards with \(2^{-m_0}<\kappa_i'/(2i)\) for them.
* **(H1′) for every \(n\)** follows from Lemma A.3 with \(J=\min(\lfloor J_n\rfloor,N)\ge J_*\), with the same constants for all \(n\).
* **Lemma 4.6(b) with the direction \(e\).** There are at most \(2J_n\) entering faces, \(|e\cdot\nu|\le C_0\), and the sides are at least \(2^{-m_n}\). The bound is \(8C_0J_n2^{m_n}\chi\), so only the factor \(2C_0J_n\) is lost. The exponents become \(-0.94\) in (c), \(-0.795<-0.7\) in Markov's inequality and \(-0.9\) in (d).
* **Remark 2.** \(\Phi\), Green's formula, the boundary values and the index argument are correct.
* **Remark 3.** Proposition 4 of the addendum to [B] is correct, including the gap estimate for the harmonic potential, the regularised determinant, its analyticity, and the null set by Fubini. The passage to compact sets \(\mathcal V_\eta\) is correct, because (ND) is used only for the limit \(V\) in (A.4).

## 5. Special care (c): Appendix B

* **(B.2)–(B.5)** hold in both cases, with \(\eta=2-2^\theta\) in (G) (sharp at \(x=y\)) and \(\eta=\frac12\) in (L).
* **Lemma B.1** holds in all cases: \(d_k\ge2\); \(d_k=1\), whether or not \(|p(l)|\) is the largest \(x_i\); \(a_n(\mu)\ge3\) with multiplicities.
* **New Lemma 4.7:** the quotient of the weights is \(e^{-s\mathsf d_n\Delta}\) times the old exponential factor. **New Lemma 4.8:** \(\Delta\ge0\) gives \(\Gamma_n=1\).
* **Lemma B.2 and Proposition 5.2:** all exponents are correct. The order of choices is not circular: \(c_2\); then \(C_5,C_6,C_7\), which depend on \(\mathsf h,\mathfrak r\) only; then \(r_0\); then \(m_0\) and \(\mu_0\).
* **Is \(\theta'<\theta\) (\(\sigma'<\sigma\)) used?** Yes, exactly once: \(\varepsilon>0\) gives \(\mathsf d_n\le Cm_n^{-\varepsilon}\), so \(\mathsf b_n\) is finite, decreasing, and small for large \(m_0\). Lemma B.2 needs \(\mathsf b_0\le\frac14\mathfrak r\eta\) for arbitrary \(\mathfrak r>0\).
* **Is it needed?** For this proof, yes: for \(\theta=\theta'\) the \(\mathsf d_n\) are bounded below and \(\mathsf b_n=\infty\). Whether the statement itself needs it is not decided here. Theorem 5 (not audited) treats equal functions with other weights and a large factor \(r\).
* **Theorems 3 and 4 combined.** The two sets of changes meet only in \(J_n\). A.4 needs \(J_n\to\infty\), \(J_0\) large and \(J_n\le2^{0.001m_n}\), and all three hold for the new \(J_n\).

## 6. Special care (d): Section 8

Apart from findings 3–5 and the optional points, every sentence which does not rest on Theorem 5 is correct.

* The comparison with Bourgain is fair. The text says clearly that his potentials are typical real analytic ones, and that polynomial decay is proved here only for finite smoothness.
* The remark that (1.4) may be replaced by \(cj^{-M}\le I_j\le j^{-M}\) is true. The lower bound enters only through constants, in Lemma 5.1, (5.10) and the end of Proposition 5.2(c).
* Item 5 is correct. For periodic conditions Lemma 4.6 really fails: a pair of neighbouring eigenvalues gives a vector \(l\) of charge and momentum 0 whose divisor tends to 0.
* The heuristics in item 3 and the sizes in item 7 are correct.
* The first-order formula in Section 1.3, on which item 2 rests, is correct. The text rightly calls it a computation and not a proof.

## 7. Special care (e): Section 9

**Quotations.** Exact: Bourgain 1996, p. 202 and p. 230 (GDZ scan); Kuksin, Problem 7.1, p. 21; Corsi–Gentile–Procesi, p. 4; Biasco–Massetti–Procesi, p. 3.

**Theorem numbers, rates and versions.** Correct for Treschev, Cong–Yuan, Cong–Li–Wu, Tong–Li v4, Cong, both papers of Biasco–Massetti–Procesi, Cong–Mi–Shi–Wu, Wu, Bernier–Procesi and Dong–Jian–Yuan. The credits to Tong–Li and Treschev are accurate.

**SSRN 5554672.** I found neither text nor abstract. SSRN refuses access (403), and I did not go around this. Crossref confirms title, authors and date (1 October 2025). "We know only its title" is fair.

**Is the result already known?** I found no earlier result with polynomial decay of the actions for full-dimensional tori of a wave equation, with a potential or a multiplier. I searched arXiv, zbMATH Open and Crossref up to 30 December 2026, and made two web searches. In OpenAlex one search succeeded; the others were refused (HTTP 429). The nearest results are Cong–Yuan (wave equation, multiplier, subexponential decay) and Tong–Li (Schrödinger equation, multiplier, polynomial decay).

## 8. Second derivations

**Lemma A.3**, for me the most critical step, because it is the only non-quantitative one and all of Appendix A rests on it.

1. Let \(T(V)(\hat e,\hat e')=(1+E(V))\hat e+B'(V)\hat e'\), from \(\ell^\infty\oplus\ell^\infty\) to \(\ell^\infty\). It is the adjoint of \(T_*c=(c+E^{\mathsf T}c,B'^{\mathsf T}c)\) on \(\ell^1\).
2. The rows \(j>Y\) of \(E,B'\) have norm at most \(C/Y\), so \(T_*\) is the isometry \(c\mapsto(c,0)\) plus a compact operator. Its range is closed. By (ND), applied to \(c_j/\lambda_j\), it is injective. So \(T(V)\) is onto.
3. Suppose that \(Tx=r\) always has a solution with \(\|x\|\le C\|r\|\), and \(\|T'-T\|\le\frac1{2C}\). Then \(T'x=r\) always has one with \(\|x\|\le2C\|r\|\) (iteration). Omitting the parameters \(\hat e_i'\), \(i>X\), changes \(T(V)\) by at most \(\eta(X)\to0\), and \(T\) is continuous in \(V\) in the operator norm. So finitely many \(\hat e_i'\) suffice at \(V\) and in a neighbourhood of \(V\).
4. A finite cover of \(\mathcal K_0\) gives one \(C_0\) and one \(J_*\). Cutting \(\hat e\) at \(J\) costs at most \(C_0\eta(J)\) for \(j\le J\) and \(C_0C/J\) for \(j>J\). The change from \(V\) to \(V_v^{(N)}\) is covered by uniform continuity. ∎

The closed range theorem replaces the contradiction argument and the explicit use of Hahn–Banach.

**Lemma 4.6(b)** with a single parameter. Let \(l\) be \(n\)-admissible, \(c_{\rm low}\ne0\), and \(S_i=\sum_j|l_j|\sup_{B_n}|\partial_{v_i}(\omega_j-v_j)|\). By (4.10) \(\sum_iS_i\le\frac18(|c_{\rm low}|+2)<\frac12|c_{\rm low}|\). So there is \(i\le J_n\) with \(l_i\ne0\) and \(S_i\le\frac12|l_i|\), hence \(|\partial_{v_i}D_l|\ge\frac12|l_i|\) on all of \(B_n\). For fixed other coordinates \(\{|D_l|\le\chi\}\) is an interval in \(v_i\) of length at most \(4\chi\), and the side of \(B_n\) is at least \(2^{-m_n}\). This gives the same bound \(4\cdot2^{m_n}\chi\), without the boundary argument. ∎

## 9. Numerical checks (evidence, not proof)

* **Theorem 4 (vi):** for \(\mathsf h(x)=x^{1/2}\) the quantity \(j^{3/2}|\mathbf q_j'|\) reaches at least about 950 for \(\mathfrak r=0.1\) and 7.6 for \(\mathfrak r=0.5\), so the bound 4 fails.
* **(A.2)**, for \(V=5+3\cos x-2\cos2x+x\), \(j,m\le3\): correct up to \(1.1\cdot10^{-7}\).
* **Remark 2:** \(\int f\psi_j^2\) is at most \(1.1\cdot10^{-15}\) for \(j\le6\) at \(t=\frac38\pi^2\), and up to \(0.2\) at \(0.9\,t\). The smallest singular value of \(1+E\) is \(4\cdot10^{-16}\) there and \(1.5\cdot10^{-2}\) at \(t=3.5\) and \(3.9\).
* **Lemma A.3 at this exceptional potential:** with the even parameters alone, for 34 of 36 random sign vectors no \(e\) with \(|e_i|\le200\) reaches the tolerance \(\frac1{16}\). With one odd parameter a sup-norm of 6.3 suffices, with ten 1.13, without growth for \(J=10,20,40\).
* **Lemma 4 of the addendum to [B]:** the distance from the identity decreases from 0.158 to 0.004 for \(G=5,\dots,40\) (\(3\cos x\)), and from 1.23 to 0.027 for a step function.
* **Lemmas 4.7 and 4.8:** 1.5 million cases. The largest \(\Omega/|\mu|\) is 1.96 (claim: at most 3); no violation.
* **(B.2), (B.3), Lemma B.1, the exponent in Lemma B.2:** five values of \(\theta\) and five of \(\sigma\), no violation beyond rounding errors.

A first version of the script for Lemma A.3 reported solver failures as "no solution". This was an error of my script. The final output has no solver failures.

## 10. Not checked or not accessible

* Appendix C, Theorem 5, and the sentences in Sections 0, 1.4, 8 and 9 which rest on them.
* `RESULT.md` and `NOTE-NLS-RANDOM-POTENTIAL.md`: not read. No proof in my part needs them, but the sentence in Section 9 on what was taken from them is not verified.
* Sections 0–3, 4.1–4.3, 4.9 and 5–7 belong to the other referees. I read them for the dependencies and give no verdict.
* S. Marrocco's thesis (JavaScript barrier) and the text of M. Al Ghafli's dissertation (403): the theorems quoted from them are not verified.
* Bourgain 2005 (robot check) and Bourgain 2004 (no open copy; Math-Net.Ru did not answer): not read.

Scripts and outputs are in `checks/wave-audit-c`.
