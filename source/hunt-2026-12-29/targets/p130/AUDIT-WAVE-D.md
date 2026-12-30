*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is Appendix C in version 10 of `NOTE-WAVE-RANDOM-POTENTIAL.md`; it did not change in version 11. The findings F1 to F3 are corrected in the published version. sha256 of the original report: 22843c55ac78c12c07159e04d78513201be602a7db28cbdfbf64c5cf9dd89762.*

# Audit of `NOTE-WAVE-RANDOM-POTENTIAL.md`: Appendix C (Theorem 5)

Object: Appendix C, "Random potentials up to real analytic ones", lines 1191–1402 of version 10 of the note (206527 bytes, sha256 `52f210541052629a53b78764af4f890ef57d45284e941c8954bd12d0dbf61425`, checked). 30 December 2026. This audit was made by an AI system.

## 1. Result

**Appendix C as a whole: VALID WITH MINOR FIXES.** I found no gap. I re-derived the appendix line by line in several passes, each time together with the places of Sections 2 to 7 which it changes. The three findings (Section 2) concern wording. No constant, no exponent and no step of a proof has to be changed. What exactly is proved is said in Section 8.

| Statement | Verdict | Finding |
|---|---|---|
| Theorem 2′ | VALID WITH MINOR FIXES | F2 |
| Lemma C.1 | VALID | |
| Lemma C.2 | VALID | uses the convention of F2 |
| Lemma C.3 with (C.8) | VALID | |
| Lemma C.4 | VALID | |
| Proposition 5.2 in the new form (C.4) | VALID | |
| Lemma 6.1 for the new map \(\Xi\) (C.4) | VALID | |
| Theorem 5, assertions (i)–(v) and (vi′) with (C.2) | VALID | |
| Theorem 5, last assertion (disjoint tori) | VALID WITH MINOR FIXES | F1 |
| Lemma 7.1 with (C.1) in place of (1.4) | VALID WITH MINOR FIXES | F1 |
| Theorem 5 as a whole | VALID WITH MINOR FIXES | F1 |
| Corollary 1 in the setting of Theorem 5 | VALID | |
| Corollary 2(a) in this setting | VALID | |
| Corollary 2(b) in this setting | VALID WITH MINOR FIXES | F1 |
| Examples, "The meaning of (C.2)", remarks C.5.1–C.5.5 | VALID | |
| Sentences on Theorem 5 in Sections 0, 1.1, 8, 9 | VALID WITH MINOR FIXES | F3 |

## 2. Findings

**F1. Lemma 7.1 assumes a property which the tori of Theorem 5 do not have.**
- *Place:* line 888 (Lemma 7.1) and line 1390 (last paragraph of C.4).
- *What is wrong:* the lemma assumes tori with "the properties (i)–(vi) of Theorem 1". Theorem 5 gives (i)–(v) and (vi′), and (vi′) does not imply (vi). So line 1390 applies the lemma to tori which do not satisfy its hypothesis as written. The proof uses only (i), (ii), (iii), the injectivity and continuity of \(\mathcal K\), (6.3), and that \(|\mu|\) is small. All this is available in C.4.
- *Seriousness:* wording only.
- *Corrected text,* line 888: "… they have the properties (i)–(v) of Theorem 1 and satisfy (6.3)." Line 1390, after the first sentence: "(The property (vi) is not used in the proof.)"

**F2. Maximum over the empty set.**
- *Place:* the definitions of \(V_k(l)\) in Theorem 2′(b′) (line 1243), of \(V_{n,k}(\mu)\) (line 1281), and of \(\mathsf V_j(\lambda)\) in (C.11) (line 1375).
- *What is wrong:* for \(l=-\mathbf e_k\), \(\mu=0\) and \(\lambda=0\) the inner maximum is taken over the empty set, and no convention is given.
- *Seriousness:* minor. The intended value is clear, and C.4(b) uses it ("and also for \(\lambda=0\)").
- *Corrected text,* after (b′): "(The maximum over the empty set is \(0\), so \(V_k(-\mathbf e_k)=\beta_{0,k}^{-1}\). The same convention is used for \(V_{n,k}(0)\) and \(\mathsf V_j(0)\) below.)" With it all steps are correct as written, including Lemma C.2(a) and (c) for \(\mu=0\).

**F3. Description of the potentials in Sections 0 and 8.**
- *Place and what is missing:*
  - Line 924: "His potentials are "typical" real analytic periodic potentials." This is correct (p. 201), but it does not show where the two results differ. On p. 215 the potential is "periodic even real analytic". Section 6 of the paper (pp. 215–230, read completely) states no smallness condition on \(V\). What "typical" means is indicated only on p. 229, by the excision of a set of frequencies of small measure. Theorem 5 needs a small potential (or C.5.3 with (P) and (ND)), and independent uniform coefficients with a lower bound.
  - Lines 16 and 920: the smallness of the potential, which Theorem 5 assumes, is not mentioned. In line 920 it follows directly after a sentence on "potentials of arbitrary size". Line 924 has it ("*For small random real analytic potentials*").
- *Seriousness:* precision of the introduction and of the comparison. No statement of Appendix C is concerned.
- *Corrected text:*
  - Line 924: "His potentials are "typical" real analytic periodic potentials (p. 201; "periodic even", p. 215), without a smallness condition; what "typical" means is indicated only by the excision of a set of frequencies of small measure (p. 229)."
  - Line 16: "for *small* random potentials up to *real analytic* ones".
  - Line 920: "For smoother *small* random potentials our method needs actions which decrease faster".

*Observations which need no change.*
- "In Section 4.4 the numbers \(J_n\) are used only through (4.9), \(J_n\le J_{n+1}\) and \(J_n\to\infty\)" is correct. Lemma 4.6 itself uses only (4.9).
- In (C.2) the terms with \(\operatorname{supp}\lambda\subset\{1,\dots,j-1\}\) are excluded from the second estimate. This seems to be forced for Theorem 2′ in general and for the Fourier multipliers of C.5.4, where the divisor \(3\lambda_J-\lambda_{3J}\) can be of the size \(\kappa_J/J\). For (1.2) itself this divisor is about \(1/J\) or \(1/J^3\), and the exclusion may be an effect of the method. (This is heuristic and numerical, see (j). The text claims neither.)

## 3. The questions (a)–(j)

**(a) Numbers and weights.**
- \(\ell=4\log2/(15sc_2)=369678.5\) and \(\frac34\ell c_2=\log2/(5s)\), so \(e^{s\bar{\mathsf d}_n}=2^{m_n/5}\).
- \(J_n\le e^{c_2m_n}-1\le2^{m_n/1000}\) and \(\tilde\kappa_j\ge\frac12c_0e^{-\hat\Upsilon(j)}\), so (C.3) and (C.4) hold. \(\beta_{n,j}\) is nondecreasing in \(j\) and nonincreasing in \(n\).
- With \(m_{-1}=m_0/4\) the step from \(J_{-1}\) to \(J_0\) has the same factor \(\frac34\), so \(n=0\) is no exception. \(J_n<1\) is allowed; then there are no bad classes.
- Needed and true: \(r\ge2\ell=739357\), \(\frac M2-2\ell\ge260643\), \(\mathsf B\ge630321\), and \(M\ge4\ell=1478714\) (for \(\mathsf B\ge\frac M4\)).
- Use of \(J_n\): Lemma 4.6(a) uses no property of \(J_n\). Lemma 4.6(b), (c) use (4.9), in the form \(h_{n,j}\ge\frac122^{-m_n}\) for \(j\le J_n\). \(J_n\le J_{n+1}\) is used for "\(c_{n+1}\) determines \(c_n\)" and for \(a_{n+1}\le a_n\). \(J_n\to\infty\) is used for \(\beta_{n,j}=1\) (\(n\ge n_N\)) and for the rational independence. \(J_{n+1}\le2^{0.004m_n}\) is used in the count of the classes.
- (4.9) holds for \(m_0\) large depending on \(c_0\).

**(b) New types.**
- By (4.3) \(\{\mathcal N,e_\mu\}=-\mathrm i(l\cdot\omega)e_\mu\) for every \(m\). In (4.12)–(4.16) and in the majorants \(|m|\le1\) is not used.
- At the rescaling a monomial with \(l\ne0\), \(|m|\ge1\) gets a factor \(\rho_n^{|m|-1}\le1\), so the additional monomials in \(R\) do no harm.
- A monomial with \(l=0\), \(|m|\ge2\) has the class \(0\) at both levels, a quotient of weights \(\le1\) (as \(d_k=2m_k\ge2\)), and the factor \(2^{-0.1m_n}\) from \(\rho_n^s\). So it decreases by itself and never has to be removed.
- If \(l\ne0\) and \(a_n(\mu)\le2\), then \(c_n(l)\ne0\). So no term of the class \(0\) is ever solved for.
- The change of the types is needed: with the loss \(2^{0.205m_n}\) the old gain \(2^{-0.1m_n}\) for \(|m|\ge2\) would not be sufficient.

**(c) Lemma C.1 and the balance.** The quotient of the weights is \(\exp(2s\mathsf d_n(k)-s\sum_jd_j\mathsf d_n(j))\) times a factor \(\le1\).
- It is at most \(2^{m_n/5}\) in every case.
- It is at most \(1\) if \(d_k(\mu)\ge2\), so also if \(k\) occurs only in \(y_k\), or several times.
- It is at most \(2^{-(a-2)m_n/5}\) for \(a\ge3\).

The counts \(\nu_a\le J_{n+1}+1\) (\(a\le2\); \(l\) is then admissible) and \(\nu_a\le(2J_{n+1}+1)^a\) are correct, and \(\sum_{a\ge3}\Theta_a\le54\cdot2^{-0.188m_n}\). The transition to the next level:

| Term | Bound | Needed |
|---|---|---|
| \(\rho_n^{-1}Q'\), \(l=0\) | \(2^{-0.1m_n}\cdot2\epsilon_n\) | \(\le\frac18\epsilon_{n+1}=\frac14\cdot2^{-0.04m_n}\) |
| \(\rho_n^{-1}Q'\), \(a\ge3\) | \(2^{(0.1-0.18)m_n}\cdot2\epsilon_n\) | \(\le\frac18\epsilon_{n+1}\) |
| \(\rho_n^{-1}Y_{200}\) | \(3\cdot2^{-0.895m_n}\epsilon_n\) | \(\le\frac14\epsilon_{n+1}\) |
| \(\rho_n^{-1}B^{\rm bad}\) | \(3\cdot2^{0.305m_n}(S_1+S_2)\) | \(\le\frac14\epsilon_{n+1}\), see (d) |

So \(\|\hat q_{n+1}\|\le\frac14\epsilon_{n+1}\) and \(\|\hat r_{n+1}\|\le\frac34\epsilon_{n+1}\). The monomials of \(Q'\) which change to type \(R\) are taken into account. The numbers are not finely tuned: with a loss \(2^{xm_n}\) in place of \(2^{m_n/5}\) the balance holds for \(0.142<x<0.306\).

**(d) Section 4.8.** \(\hat b\) is \(\mathfrak F_n\)-measurable, because the majorants do not depend on the choice of the bad classes; the new types do not change this. So \(\mathbb E(S_1\mid\mathfrak F_n)\le16\cdot2^{-0.95m_n}\|\hat b\|\le64\cdot2^{-0.95m_n}\). The bound \(S_2\le2^{-m_n}\) needs Lemma C.1 with \(\sigma''=\sigma'-\delta_n\), which is admitted. Markov's inequality gives the probability \(768\cdot2^{-0.605m_n}\le2^{-0.6m_n}\) for \(m_0\ge1917\), and \(\sum_n2^{-0.6m_n}\le2^{-m_0/2}\).

**(e) The replacement of Section 4.9.**
- \([\![\cdot]\!]^\bullet_{n,\sigma}\le\|[\![\cdot]\!]_{n,\sigma}\|\) is clear. The widths for (C.6) are sufficient: two steps \(\delta_n\) after \(\sigma^{(199)}\) lead to \(\sigma_n-798\delta_n\ge\sigma_{n+1}+\delta_n\).
- \(\mathcal D_{n+1,\sigma}\subset\mathcal D_{n,\sigma}\) as sets of points, and the change of variables multiplies the coefficients by \(\rho_n^{|m|}\le1\).
- Lemma C.2(a), (b) follow from the displayed inequality for \(I_i^{1/2}\beta_{n,i}/(I_j^{1/2}\beta_{n,j})\), i.e. from (C.5) and the monotonicity in \(j\). (c) uses \(d_j\ge1\) on the support. In (d) the geometric series has a quotient \(\le2^{s/2}/4\le\frac12\).
- (C.7) follows from \(a_{n+1}\le2f_n+(1+Cf_n/\delta_n)a_n\). For \(n\ge n_N\) all weights are \(1\) and \(V_{n,k}(l+\mathbf e_k,0)=V_k(l)\), and \(0.004>\frac1{300}\) gives (b′). The uniform convergence and the assertions (a), (c), (d), (e) need only fixed \(N\).
- (b′) is strong enough. Later it is used only through (C.11), and (C.11) gives everything that is needed in Proposition 5.2(b), (c), in (6.3), in (iv) and in (C.2).

**(f) Lemma C.3.**
- (3.7) holds for all \(0\le s\le t\), and \(2\varepsilon\mathsf Tr_0\le\rho\varepsilon\), since \(2\mathsf Te^{-6\mathsf T}\le1\).
- In (C.8) the weights \(\Lambda_k\) are submultiplicative in the required sense, and the rows \(i>k\) of (3.3) give \(\sum_{i>k}i^{3/2-4}\le Ck^{-3/2}\). The iterates become stationary degree by degree, so the bound passes to the solution.
- On \(\mathsf T\) depend \(\varepsilon_1(\mathsf T)\), \(C(\mathsf T)\) and \(\rho=e^{6\mathsf T}r_0\), hence the constant of Lemma 2.2, \(\mu_0\) and \(C\). The numbers \(r_0,R,R_1,C_6\) do not depend on \(\mathsf T\).
- (C.8) is used at one place, for (5.11). The old proof of (5.11) cannot be repeated there, because \(|\mathbf q'_k|_1\le2I_k^{1/2}\) is no longer available.

**(g) Section C.4.** The order of the choices is admissible: \(\ell\) (absolute), \(\mathsf T(r,\Upsilon(1),M)\), \(r_0(M)\), then \(R,R_1,C_6\), then \(\rho\), \(\varepsilon_1(\mathsf T)\), \(\mu_0\), and at last \(m_0(\mu)\).
- (C.9), (C.5) and (C.10) are correct. The bound in (C.10) does not depend on \(m_0\).
- Lemma C.4: I re-derived \(\mathsf E\) and its second form. \(\mathsf u_1\) is concave with \(\mathsf u_1(0)=0\), hence subadditive, and \(\mathsf u_1(1)\le r\Upsilon(1)+\ell\). The momentum enters through \(n_1\le|p|+\sum_{i\ge2}n_i\). The term \((r\Upsilon(1)+\frac M2)|p|\) is absorbed by \(\mathsf T/4=r\Upsilon(1)+M\), and \(e^{(1+M/2)q}\) by \(r_0^{-q}\). The constant is uniform in \(N\), \(m_0\) and \(J_{-1}\).
- (5.5), (5.6): \(\frac1{1000}+\frac1{30}+\frac1{100}<\frac1{22}\) and \(\frac{22}{300}>\frac1{15}\).
- Proposition 5.2: (b) holds with \(\mathfrak w(\lambda)\le2j\beta_{0,j}\mathsf V_j(\lambda)e^{|\lambda|/2}\), (c) with \(|\mathbf q'_k|_{[j]}\le2I_j^{1/2}\) for all \(k\) and (C.8). (a) and (d) are unchanged.
- \(N\to\infty\): the tails are at most \(C(2^{-J}+J^{-1})\). \(\mathsf V_j\) does not depend on \(N\), so (C.11) passes to the limit. \(\mathsf V_j\ge\beta_{0,j}^{-1}\) gives the first part of (C.2), and \(\mathsf V_j\ge2^{-1/2}\) the second.
- \(\Xi\) is injective on the polydisc of radius \(R_1j^{-3/2}\), because \(R=2R_1\) gives the Lipschitz constant \(C|\mu|<1\) for \(\xi\). The values of \(\mathbf q'\) lie in it, as \(C_6\le R_1\). \(\Xi\) does not depend on \((I_j)\).

**(h) Disjoint tori and corollaries.** Lemma 7.1 holds with (C.1), see F1. Corollary 1 does not use it; its exceptional probabilities are \(Ci^{-2}\). Corollary 2(b) uses it. The measurability argument is unchanged, because \(\beta_{n,j}\), the normal form, \(m_0\), the boxes and \(n_i,\gamma_i\) do not depend on \(\mathfrak a\).

**(i) Remarks and sentences elsewhere.** All statements in the examples, in "The meaning of (C.2)" and in C.5 are correct.
- C.5.3 and C.5.4 are proof sketches. I checked C.5.3 against A.1–A.4: Lemmas A.1–A.3 use only the summability, (P) and (ND), and \(0.305-0.94+0.04=-0.595<-0.55\). I checked C.5.4 against the proof of Corollary 3.
- "\(\Upsilon\) may be replaced by a larger concave function" is correct for \(H/r\), since a nonnegative concave function on \([0,\infty)\) is nondecreasing.
- The quotations from Bourgain (p. 202, p. 230) and from Corsi, Gentile and Procesi (p. 4) are exact. Bourgain also has Dirichlet conditions; "periodic" refers to \(V\).
- Bourgain's own words for the decay are "strong decay assumption" (p. 202) and "sufficiently fast" (Proposition 6.1.3, p. 229). The text quotes the first, and it attributes "at least super-exponentially" to Corsi, Gentile and Procesi. This is exact.
- Small against arbitrary potentials, and the meaning of "typical": see F3.
- That polynomial decay for analytic potentials is open is said clearly (Section 8, item 3; C.5.5).

**(j) Numerical tests.** See Section 6. There is no contradiction to (C.2) or (C.11).

## 4. "Holds without change": what I checked at the quoted place

| Sentence in Appendix C | Result |
|---|---|
| Sections 4.1–4.3 hold for arbitrary weights \(\beta_j\ge1\) | correct; only \(\beta_j\ge1\) and (4.4) are used |
| Lemma 4.6 does not change | correct, see (a) |
| (4.12)–(4.16) hold without change | correct, see (b) |
| \(\nu_a(c)\) as in Lemma 4.7; \(S_1,S_2\) as in Section 4.7 | correct |
| \(\mathbb E(S_1\mid\mathfrak F_n)\) as before | correct |
| Lemmas 4.1–4.5 for \([\cdot]^\bullet\), \([\![\cdot]\!]^\bullet\); (C.6) as in Section 4.9 | correct; Lemma 4.8 and its factor \(\Gamma_n\) are no longer needed |
| Proof of Lemma 4.3 repeated in Lemma C.2(d) | correct |
| (a), (c), (d), (e) of Theorem 2 | correct with \(n\ge n_N\) in (a) |
| (3.7) and Section 3.2 for \(0\le t\le\mathsf T\) | correct |
| Sections 2.1, 2.2 do not depend on the lower bound for \(\kappa_i\) | correct |
| Steps 2 and 3 of the proof of Lemma 5.1 | correct with \(J_0+1\le2\cdot2^{m_0/1000}\) classes |
| (5.5), (5.6), the sets \(\mathcal G_N',\mathcal G_N\) | correct |
| Proposition 5.2(a), (d) | correct |
| Sections 6.1–6.3 use only Proposition 5.2 and one further estimate | correct |
| Lemma 6.1 by the same proof | correct |
| Lemma 7.1 and the corollaries | correct with F1 |

## 5. Second derivations of the critical steps

**5.1 The weights in Lemma C.1.** We have \(\mathsf d_n(j)=\min\{\mathsf S_n(j),\bar{\mathsf d}_n\}=\int_0^{\bar{\mathsf d}_n}\mathbf 1\{\mathsf S_n(j)>t\}dt\), hence

\[ 2\mathsf d_n(k)-\sum_jd_j\mathsf d_n(j)=\int_0^{\bar{\mathsf d}_n}\Bigl[2\cdot\mathbf 1\{\mathsf S_n(k)>t\}-\sum_jd_j\,\mathbf 1\{\mathsf S_n(j)>t\}\Bigr]dt . \]

For \(k\in\operatorname{supp}\mu\) the bracket is at most \(1\), at most \(0\) if \(d_k\ge2\), and at most \(2-a_n(\mu)\), because \(\mathsf S_n(j)\ge\bar{\mathsf d}_n>t\) for \(j>J_n\). These are the three bounds of the lemma.

**5.2 (b′) by backward induction, in the final variables only.** I consider the passage from (C.6) to (b′) the most critical step. Fix \(v\in G\), \(N\) and \(n\ge n_N\), so \(\beta_{n,j}=1\). All series are now in the monomials of level \(n\), with the submultiplicative norm \(\|f\|=\sum_\lambda|f_\lambda|^se^{s|\lambda|/2}\) (Lemma 4.1). Let \(\Theta_n=\mathrm{id}\) and \(\Theta_i=\Phi_i\circ\Theta_{i+1}\), so \(\Theta_0=\Psi_n\). Let \(\Phi_i=\mathrm{id}+u_i\); by (C.6) \([u_i]^\bullet_{i,3/4}\le f_i\). Let \(a_{i,x}=x\circ\Theta_i-x\) for \(x=z_k,\bar z_k\), and \(a_{i,x}=y_k^{(i)}\circ\Theta_i-(\varsigma_n/\varsigma_i)y_k^{(n)}\) for \(x=y_k^{(i)}\). Then \(a_{i,x}=a_{i+1,x}+u_{i,x}\circ\Theta_{i+1}\), with an additional factor \(\rho_i\le1\) at \(a_{i+1,x}\) if \(x=y_k\). Put

\[ A_i=\sup_x\beta_{i,k}^{-sd_x}\|a_{i,x}\|,\qquad B_i=\sup_x\beta_{i,k}^{-s(d_x-1)}\sum_\lambda V_k^{(i)}(\lambda)^s|a_{i,x,\lambda}|^se^{s|\lambda|/2},\qquad V_k^{(i)}(\lambda)=\max\Bigl\{\beta_{i,k}^{-1},\max_{j\in\operatorname{supp}\lambda}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}\Bigr\}. \]

*Bound for \(A_i\).* If \(A_{i+1}\le s/8\), then a factor \(x'\) (at the site \(k'\)) of a monomial \(e_\nu\) of \(u_{i,x}\) becomes a series of norm at most \(e^{sd_{x'}/2}+\beta_{i,k'}^{sd_{x'}}A_{i+1}\le(e^{5/8}\beta_{i,k'})^{sd_{x'}}\). Hence \(A_i\le A_{i+1}+f_i\). As \(A_n=0\), the condition \(A_{i+1}\le s/8\) holds for all \(i\), if \(m_0\) is large.

*Bound for \(B_i\).* Let \(\lambda\) be a monomial in the expansion of \(e_\nu\circ\Theta_{i+1}\). Each \(j\in\operatorname{supp}\lambda\) comes from one factor \(x'\) at some \(k'\in\operatorname{supp}\nu\) (with \(j=k'\), if \(x'\) was not replaced). By (C.5) and the monotonicity of \(\beta_{i,j}\) in \(j\)

\[ \Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}=\Bigl(\frac{I_k}{I_{k'}}\Bigr)^{1/2}\Bigl(\frac{I_{k'}}{I_j}\Bigr)^{1/2}\le\sqrt2\,\beta_{i,k}^{-1}W_k(\nu)^{1/s}\,\beta_{i,k'}\Bigl(\frac{I_{k'}}{I_j}\Bigr)^{1/2}. \]

The factor \(\beta_{i,k'}\) is paid by the weight of \(x'\): the contribution of \(x'\) is at most \(\beta_{i,k'}^s\bigl(e^{sd_{x'}/2}+\beta_{i+1,k'}^{s(d_{x'}-1)}B_{i+1}\bigr)\le(e^{1/2}\beta_{i,k'})^{sd_{x'}}(1+B_{i+1})\). There are at most \(|\nu|\le\frac8se^{s|\nu|/8}\) factors. As \(V^{(i)}\le V^{(i+1)}\) and \(\beta_{i+1,k}\le\beta_{i,k}\), we get

\[ B_i\le B_{i+1}+f_i\Bigl[1+2^{s/2}\,\frac8s\,(1+B_{i+1})\Bigr]\le B_{i+1}+\frac{17}sf_i\qquad\text{as long as }B_{i+1}\le1 . \]

Since \(B_n=0\), \(B_0\le\frac{17}s\sum_if_i\le2^{-0.004m_0}\) for \(m_0\) large. The terms with \(\lambda=(l+\mathbf e_k,0)\) give (b′) before the limit \(n\to\infty\), up to the factor \(e^{s/2}\). This proof uses neither Lemma C.2(b)–(d) nor a comparison of the norms of two levels.

**5.3 (C.8) by tails.** Let \(|f|^{>J}=\sum_{n_1(\gamma)>J}\|f_\gamma\|_{(0)}R^{|\gamma|}\Pi(\gamma)^{-3/2}\). Claim: for all iterates \(\eta\) and all \(J\ge l\), \(|\eta_l|^{>J}\le E\,l\,J^{-5/2}\) with \(E=C\mathsf T\varepsilon r_0\). Suppose it holds for \(\eta\), and let \(J\ge k\).
- The monomials of \(X_k\) which contain a mode \(i>J\) contribute at most \(C\varepsilon r_0k^{3/2}\sum_{i>J}i^{-4}\le C\varepsilon r_0kJ^{-5/2}\), by the rows \(i\) of (3.3).
- If a factor of a mode \(l\le J\) is replaced by the tail of \(\eta_l\), then the row \(k\) (for \(l\le k\)) and the rows \(l\) (for \(l>k\)) give at most \(C\varepsilon E\,k\,J^{-5/2}\).

After the integration over \([0,\mathsf T]\) the claim follows for the next iterate, if \(\varepsilon\) is small depending on \(\mathsf T\). The sum of \((2^{i+1})^{3/2}|\eta_k|^{>2^ik}\) over \(i\ge0\), together with (3.4) for the terms with \(n_1(\gamma)\le k\), gives (C.8).

## 6. Numerical tests

These are not proofs. The scripts are in `checks/wave-audit-d`.

| Test | Result |
|---|---|
| `test_weights_mp.py` (60 digits; 22 concave \(\Upsilon\); \(m_0=300,3000,18000\); \(n=0,1,2\)): (C.3), (C.4), quotients of Lemma C.1, (C.5), Lemma C.2(a)–(c) | no violation |
| `test_c4.py` (50 digits; 37440 random monomials): second form and bound of \(\mathsf E\), (C.9), (C.10), the inequalities in Proposition 5.2(b), (c) | no violation; for the control \(\Upsilon=x^2\) the bound for \(\mathsf E\) fails, as it should |
| `test_norm.py` (random series in the algebra (4.2)): Lemma C.2(d), (C.7), \(\Lambda_k\) | left side divided by right side at most 0.05 and 0.51; no violation for \(\Lambda_k\) |
| `test_backward.py`: the recursions of 5.2 | left side divided by right side at most 0.90 |
| `toy_first_order.py`, `toy2.py`: terms \(q_aq_b\bar q_c\bar q_d\) and \(q_aq_bq_c\bar q_{a+b+c}\), \(\lambda_j=j+\tilde v_j\), first order in \(\mu\) | terms with an angle \(\theta_i\), \(i\ge j\): below \(2\cdot10^{-2}\); weighted sum of (C.11): below \(5.1\); terms in lower angles only: growing for \(a=1.5,r=3,M=4\), from \(1.2\cdot10^4\) at \(j=12\) to \(7.6\cdot10^7\) at \(j=48\) |
| `wave_first_order.py`, `wave_low_part.py`: the cubic equation (1.2), first order in \(\mu\), \(a=1.5,r=3,M=4\) | terms with an angle \(\theta_i\), \(i\ge j\): below \(2.7\cdot10^{-7}\); terms in lower angles only, at \(j=48\): \(3.5\cdot10^3\) (mean value of \(V\) \(0\)), \(2.4\) (mean value \(0.005\)), \(2.4\cdot10^7\) (Fourier multiplier) |
| `toy_torus.py`: nonlinear torus with 5 modes and exact actions | residual at most \(3.5\cdot10^{-16}\); terms with an angle \(\theta_i\), \(i\ge j\): at most \(8.1\cdot10^{-6}\); terms in lower angles only: about \(2\cdot10^{-3}\) |

All sizes in the last three rows are relative to \(I_j^{1/2}\); in the two first-order tests they are also divided by \(\mu\). The tests use small values of \(r\) and \(M\), not those of the theorem. They agree with the form of (C.2): the part which depends on the lower angles only need not be small in comparison with \(I_j^{1/2}\), and all the rest is.

## 7. Sources and scope

- J. Bourgain, Geom. Funct. Anal. 6 (1996), 201–230, scan of the GDZ Göttingen, read on 30 December 2026: pp. 201–207 and 213–230 (this contains Section 6 completely).
- L. Corsi, G. Gentile, M. Procesi, arXiv:2309.14276v1 (25 September 2023), p. 4.
- I read Sections 0 to 9 and Appendices A and B, because Appendix C uses them or speaks about them. I found no error there. They are not covered by these verdicts, except for the changes which Appendix C makes to Sections 2 to 7.
- I read the author's list of changes only after I had formed my opinion, and no report of another referee. From another referee I used only a hint on Lemma 7.1.

## 8. For which potentials and which decay Theorem 5 is proved

Let \(V=V_1-2\sum_iv_i\cos2ix\) on \((0,\pi)\) with a fixed real \(V_1\in L^\infty\) and independent \(v_i\), uniform on \([-\kappa_i,\kappa_i]\), \(\|V_1\|_\infty+2\sum_i\kappa_i\le\tau_*\) (a small absolute constant), \(\kappa_i\ge c_0e^{-\Upsilon(i)}\), \(\Upsilon\) continuous, nondecreasing and concave, \(\Upsilon(0)=0\); then for fixed \(r\ge10^6\), \(M\ge2\cdot10^6\), \(G=\sum_{p=2}^{p_{\max}}g_py^{2p}\) with \(|g_p|\le1\), for \(0<|\mu|\le\mu_0(\Upsilon,c_0,r,M,p_{\max})\) and for every prescribed sequence \(\frac12j^{-M}e^{-2r\Upsilon(j)}\le I_j\le j^{-M}e^{-2r\Upsilon(j)}\), the equation (1.2) with Dirichlet conditions has, for all \(v\) outside a set of probability at most \(C|\mu|^{1/100}\) (\(C\) depends on the same data as \(\mu_0\); the set depends on \(V_1,(\kappa_i),G,\mu\) and \((I_j)\)), an invariant torus of full dimension (linear flow, rationally independent frequencies) whose action integrals are exactly the \(I_j\).

In particular this covers small random real analytic potentials with \(\kappa_i=c_0e^{-ai}\) and the exponential decay \(I_j\approx j^{-M}e^{-2raj}\), \(r\ge10^6\); it gives nothing for slower (subexponential or polynomial) decay with these potentials, nothing for \(\kappa_i\) which decrease faster than every exponential (concavity gives \(\Upsilon(i)\le i\Upsilon(1)\)), and nothing for every or for every "typical" analytic potential in the sense of Bourgain.
