*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the note. No human has checked it. The report is about the first version of `RESULT-ONE-DIMENSION.md`; the corrections are made in the present version. The programs are in `checks/onedim-audit`. sha256 of the original report: 90d9d437bb7cb4bf9c04c75187d71d04ee252cb216406822a24be1b8ebfa924d.*

# Audit of RESULT-ONE-DIMENSION.md, version 1

30 December 2026. Audited file: the first version of `RESULT-ONE-DIMENSION.md`, sha256 `00a75a5d099096fc4f2ba4eb6d739f47ea37d9100b4b3243f0c4018fb53f8364` (checked on my copy). "The note" is this file. [G], [M], [V1] and the literature keys are those of the note.

## 1. Verdict

**The note as a whole: VALID WITH MINOR FIXES.** I went through it several times and derived every inequality again. I found no error in any proof. The fixes are one clarifying sentence, one list that is less complete than the text says, one label in a table, and credits. No statement changes.

| Statement | Verdict |
|---|---|
| 1.2 (a), (b), (c) | VALID |
| 1.3 | VALID |
| 1.4 | VALID |
| Lemma 2 with Claims 1 and 2 | VALID |
| Proposition 1 | VALID (F1 clarifies one sentence) |
| Theorem 1 | VALID, given [G] |
| Theorem 2, and the form of [G, Corollary B] stated in 4.2 | VALID, given [G] |
| Theorem 3 | VALID, given [M] and the facts from [G] that [M] uses |
| 5.1, upper bound for the smallest combination | VALID |
| 5.1, last paragraph (consequence for the equation) | informal, and the note says so; consistent |

"Given [G]" and "given [M]" mean: I read the proofs there completely and checked every size of a parameter, but I did not referee them again.

## 2. Findings

None of these affects the validity of a statement.

**F1. Section 3.2, paragraph "(E5), if (E1) and (E2) hold". Wording.** The text fixes the \(V_x\) with \(x\notin I_z\) and then says "If (E1) and (E2) hold, these numbers have mutual distances at least \(\gamma\)". But (E1) also contains the statement for \(\Lambda'=\Lambda\), which depends on the potential in \(I_z\), so (E1) is not determined by what is fixed. The estimate is correct, because only two parts are used, and both are determined outside \(I_z\). Let \(\mathcal A_z\) be the event that the gaps of \(\sigma(H_{\Lambda_z^-})\) are at least \(\gamma\) and that this set has distance at least \(\gamma\) from \(\sigma(H_{\Lambda_z^+})\). Then \(\mathbb P(\text{(E1), (E2) hold, (E5) fails})\le\sum_z\mathbb E\bigl[1_{\mathcal A_z}\,\mathbb P(\text{a bad }c\text{ exists for }z\mid V_x,\,x\notin I_z)\bigr]\).
*Suggested addition* after "\(|M_i|=|G_z(e_i)|\le1/\gamma\)": "(Only the part of (E1) for \(\Lambda_z^-\) and the part of (E2) for this \(z\) are used here, and both are determined by the \(V_x\) with \(x\notin I_z\).)"

**F2. Introduction ("Section 4 lists every place where the parameters enter") and beginning of Section 4 ("We go through all places where the sizes of the parameters are used"). Slightly too strong.** Some places are missing, almost all of them in [G]; in [M] only the harmless term \(C_D(R+1)\) at the end of [M, Section 5] is not mentioned. I checked all of them, and the new sizes are admissible everywhere (Section 4 below).
*Suggested addition* at the end of 4.2: "Sizes are also used at the following places of [G]; no new argument is needed. Lemmas 6 and 8: \(R-2Kr\ge r\) and \((2K+1)r\le R/2\), which follow from \(R=8(K+1)r\) for every \(K\). Lemma 7: \(\ell\ge8(2R+1)\). Lemma 10, last term: \(TKn^{p+3}\theta\) is smaller than every fixed power of \(\mu\), because \(K\to\infty\). Section 7.3: \(r+1\le T^4\), \(r+2+\lfloor\ell/8\rfloor+R\le\ell\), \(n\mu\le\frac18\), \(\theta(n\nu)^{1/2}\le(1-2^{-1/2})\mu^{1/2}\). Section 8.1: \(6n^{3/2}\theta\le\frac34\mu^{p+1/2}\), because \(K\to\infty\). Section 8.2: \(\sum_j1/\mathcal T(2^{-j})<\infty\)."

**F3. Table in Section 0, last column, and the paragraph "How good is this?". Labels.** The entries of the last column for \(-\log M(t)\) and \(\Theta(s)\) rest on the informal paragraph at the end of 5.1; only the entry for \(\log\frac1\kappa\) is proved. *Suggested header:* "limit of the scheme (Section 5.1; the last two rows are informal)". In "optimal up to the factor \(\log m\)" add "and a constant".

**F4. Section 5.3, credits. Fair, but three sources deserve a sentence in the note itself.** (i) [FKS1, (10) and Corollary 3] already use the derivative of a combination with respect to the potential at sites beyond all centres, and argue there that one term dominates. (ii) [AW] ask, directly after Theorem 3.1, whether the profiles of overlapping eigenfunctions "should typically be distinguishable"; in dimension one this is close to what Lemma 2 shows. (iii) [LW, Theorems 2.1 and 2.5] and [LPPS, Theorem 1.10] are described in [G, 9.3] but not named in the note.
*Suggested addition* to "Combinations of eigenvalues": "The derivative at a site beyond all centres is used already in [FKS1, (10) and Corollary 3]. Aizenman and Warzel ask, after their Theorem 3.1, whether overlapping eigenfunctions typically have distinguishable profiles; Lemma 2 is related to this question. At fixed hopping, Liu and Wang [LW, Theorems 2.1 and 2.5] treat a fixed number of eigenvalues with far separated centres together with at most two more eigenvalues, and Li, Pham, Pham and Shen [LPPS, Theorem 1.10] prove, without a rate, that \(\sum_jc_jE_j\) has an absolutely continuous distribution if the \(c_j\) are not all equal."

**F5. Section 5.3, references.** Cong, Shi and Zhang are named in the text, but [CSZ] (arXiv:2006.04332v2) is not in the reference list. Add it, and [LW], [LPPS] if F4 is adopted.

**Optional.**
- **O1.** The Gram determinant (Section 5 below) makes the choice of the rows in Claim 1, and with it the question of its measurability, unnecessary.
- **O2.** One could say why Lemma 2 needs randomness. For all \(e_1\ne e_2\), \(M_1,M_2\) the potential \(v_1=\frac12(e_1+e_2-M_1-M_2)\), \(v_j=\frac12(e_1+e_2)\) for \(j\ge2\) gives \(\psi_2(j)=(-1)^{j-1}\psi_1(j)\) for all \(j\ge1\) (induction). So the squares are equal, and Lemma 2 has no deterministic version.
- **O3.** (Not asked for; I mention it because 5.2 lists this range as open.) The range in which the factor \(\log m\) can be removed is larger than stated: \(\log R\ge cm\) is enough instead of \(\log R\ge m^2\). For a fixed unit vector \(c\) use Claim 1 with \(K=\mathbb Rc\) (degree 2, exponent \(\frac14\)) in \(8q\) consecutive blocks of \(2q\) sites. The probability that all entries are at most \(\delta\Sigma\) in all blocks is at most \((C_1^{2q}\delta^{1/4})^{8q}=C_1^{16q^2}\delta^{2q}\), where now \(\Sigma\ge N^{-Cq}e^{-Cq^2}\). A net of the unit sphere with mesh \(\delta\Sigma N^{-C}e^{-Cq^2}\) has at most \((N^{Cq}e^{Cq^2}/\delta)^q\) points. With \(\delta=N^{-C'q}e^{-C'q^2}\), \(C'\) large, the union bound gives Lemma 2 with \(J_q=16q^2\) and \(\log\frac1{\eta_q}=C(q^2+q\log N)\). Then Section 3 gives Proposition 1 for \(\log\frac1\kappa\ge C(m^2+m\log R)\), \(R\ge C(m^2+m\log R)\). I checked the exponents but did not write out a full proof. It does not help in Section 4, where \(\log R\) is of the order \(\log m\), and nothing in the note depends on it.

## 3. The proof step by step

### 3.1 Section 1 (special care (a), (b))

- **1.1.** The centres and \(|\varphi_i|\) do not change under the two reductions. The factor \(1/\varepsilon\) in \(\kappa\) is absorbed by a larger \(C_*\), because \(R^{m\log m}\ge2^{2\log2}\).
- **1.2(a).** Take \(t_0=\inf E\) and \(t_j=\min\{t:|E\cap(-\infty,t]|\ge j|E|/\mathfrak n\}\). These points lie in the closure of \(E\) and have the required distances. Lagrange's formula with \(\mathfrak n+1\) nodes is exact for every degree \(\le\mathfrak n\), so a smaller degree does no harm.
- **1.2(b).** If the degree is smaller than \(\mathfrak n\), then \(a=0\). Otherwise Chebyshev gives \(2(B_2/2)^{\mathfrak n}|a|\ge|a|\), since \(B_2\ge3\).
- **1.2(c).** The bad set has measure at most \(12B_2\delta^{1/\mathfrak n}\) and \(\int_1^\infty(y^{-2\mathfrak n})^{1/\mathfrak n}dy=1\). Only the bound \(\mathfrak n\) for the degree enters.
- **1.3.** \(F_j\) is continuous, the supremum is attained by compactness, and \(F_j=0\) only on a null set because \(P\ne0\). The maximiser depends on \(v_{j+2},\dots,v_l\) but not on the variable \(v_{j+1}\) over which one integrates. The inequality is pointwise in \(v_{j+2},\dots\), so no measurable choice is needed. The induction gives \(\mathbb E|P|^{-\tau}\le C_1^lS^{-\tau}\).
- **1.4.** \(Q_s(e_i)=0\) for \(i\le s\), \(Q_s(e_{s+1})\ge\gamma^{2s}\), and by the ordering all quotients \(Q_s(e_i)/Q_s(e_{s+1})\) with \(i>s\) are at most 1. The recursion \(S_s\le2S_{s+1}+\gamma^{-2q}|w|_\infty\) gives \(S_0\le(2^q-1)\gamma^{-2q}|w|_\infty\), which is (1.2).

### 3.2 Lemma 2 (special care (c))

- **Range of the variables.** (2.2) is used only at actual values \(|v_j|\le B\), where the norms are at most \(2B+3\le D_0\). The supremum over \(|v|\le B_2\) occurs only in Claim 1. There \(\varrho_i\) depends on the past alone, and \(g_i(2)\) is bounded below directly, so (2.2) is never needed for \(|v|>B\).
- **Choice of \(w_0\).** The excluded set in \([-2,2]\) consists of at most \(q\) intervals of length at most \(2/q\) each, total at most \(2<4\). In the first case \(|g_i(2)|\ge(\frac9{10}-\frac14)\varrho_i\ge h\varrho_i\). Also \([-2,2]\subset[-B_2,B_2]\) and \(w_s=e_s\in[-B_2,B_2]\), so all values are allowed.
- **Degree and leading coefficient.** \(g_i(2s+2)\) has degree at most 1 in each of \(T_1,\dots,T_s\), and the coefficient of \(T_1\cdots T_s\) is \((-1)^s\prod_{l\le s}(e_i-w_l)\,g_i(2)\). Hence \(\deg_{T_s}\mathfrak D\le2\#\{l:s_l\ge s\}\). The monomial in which all these exponents are attained can arise only if every row contributes its own top monomial. So its coefficient is exactly \(\mathfrak D_0\). (Also checked exactly by computer, Section 6.)
- **Cauchy–Binet.** \(\det(\mathsf M^T\mathsf M)\ge N^{-2Cqd}\), and there are at most \(2^q\) minors. So one of them is at least \(2^{-q/2}N^{-Cqd}\).
- **Measurability.** For each of the finitely many row sets \(\sup|\mathfrak D|\) is a continuous function of past quantities, so the first maximiser is measurable. \(K'\) is the range of a spectral projection of \(\mathsf N^T\mathsf N\), hence measurable.
- **At least half of the singular values are not small.** The exponent \(1/(4d)\) and \(\delta=N^{-C_5qd}\) give the probability \(C_1^{2q}N^{-C_5q/4}\le N^{-(A_1+1)q}\) for \(C_5=4(A_1+2)\), \(N\ge C_1^2\). If more than \(d/2\) singular values were below \(\omega\), then \(|\mathfrak D|<\omega^{d/2}N^{C_6qd}=N^{-(C_3+C_5+1/2)qd}\), a contradiction.
- **Stages and sites.** Stage \(\sigma\) uses \(v_{y+1},\dots,v_{y+2q-1}\) and rows up to \(r(y+2q)\); the last row is \(r(J_q)\). \(\dim K_{\sigma_*}\le q2^{-\sigma_*}<1\). For \(q=1\) the lemma is trivial, since \(\psi_1(1)=1\).
- **Uniformity.** The exceptional event is \(\{|\mathfrak D|\le\delta\Sigma\}\) in one of the stages. It depends neither on \(c\) nor on \(\zeta\).
- The factor \(q\) in the exponent of \(N^{-A_1q}\) is really needed, because (E5) sums over \(N^q\) positions. It is there because the loss \(N^{-Cqd}\) in the determinant meets the exponent \(1/(4d)\).

### 3.3 Section 3 (special care (d))

- **(E1)–(E3).** The probabilities are at most \(CN^{3-a}=CN^{-A-3}\), \(2\rho_0N^{3-a}\) and \(C_{\rm loc}N^{-A-2}\).
- **(E4).** For every real \(v\) the matrix is a Jacobi matrix with simple spectrum, so eigenvalues never cross, and the ordering by size is an analytic labelling. Near \(v_0\in Z\) the gaps stay at least \(\gamma/2\), so \(|\partial_v^2f_k|\le4m/\gamma\) and \(\alpha_k(x)\) changes by at most \(\kappa_1/2\). The sum over \(x\) and \(k\) and (3.3) give at most \(CN^{-m-A-1}\).
- **(E5).** The potential in \(I_z\) is independent of \(\sigma(H_{\Lambda_z^-})\), of \(G_z\), and hence of all \(e_i\) and \(M_i=-G_z(e_i)\) once the positions are fixed. Lemma 2 is applied separately for every \(z\), \(q\) and every choice of positions. The sum is at most \(N\sum_qN^{q-A_1q}\le2N^{-A-3}\). Moreover \(J\ge J_q\) and \(\eta\le\eta_q\) for \(q\le m\). See F1 for the wording.
- **3.3 (a)–(c).** \(z\) lies in the allowed range by (3.2). \(\|\varphi_i^-\|^2\ge\frac34\) gives \(|E_i-e_i|\le2\zeta\), and the \(e_i\) are different because \(4\zeta<\gamma\). The resolvent identity gives \(|M_i-M_i'|\le4\zeta\gamma^{-2}\). (E2) is used for \(e_i\) and, with the loss \(2\zeta\), for \(E_i\).
- **(d), (e).** \(\varphi_i(z+J+1-j)=\varphi_i(z+J)\psi_i'(j)\) follows from (1.1). From \((\varphi_{i_*}(x_*),\varphi_{i_*}(x_*+1))\) to \((\varphi_{i_*}(z+J),\varphi_{i_*}(z+J+1))\) there are exactly \(\ell+J\) steps. With \(|k_{i_*}|\ge1\) this gives (3.5).
- **(f), (g).** The recursion for \(|W-W'|\) is right; \(|\psi_i+\psi_i'|\le\frac5\gamma D_0^J\). \(\kappa_1/|c'|\le\eta/2\) is exactly the definition of \(\kappa_1\), and the third condition in (3.1) gives the other half.

### 3.4 Facts quoted from [G] (special care (e))

- [G, (2.5)], both bounds: for every finite set and every interval \(I\), constant \(\rho_0\).
- [G, (2.6)]: \(CN^2\gamma\) for every set with at most \(N\) points, \(C=C(B,\rho_0)\).
- [G, Proposition 1(a), proof in 3.2]: \(C_{\rm loc}=2(B+2)\rho_0e^{2g}\), and \(g>0\) comes from the bound for \(T_1^2\), which depends only on \(\rho\) (after the reduction to hopping 1).

So the three facts are quoted correctly, for every hopping, and the constants do not depend on the interval.

### 3.5 Order of the constants

\(A\to a,A_1\to C_3,C_5,C_6,\omega\to C_4\to C_2\to C_7\to\kappa_1\to C_*\to c_0\to c,s_0\). No constant is used before it is chosen. None depends on \(q,m,N,z,\Lambda'\), on \(c\) or on \(k\). \(C_*\) is taken for \(A=5\) in 4.1 and 4.2 and for \(A=2\) in 4.3. In Theorem 2, \(s_0\) depends on \(p\), as stated.

### 3.6 Section 5.1 (special care (g))

- **Count of the modes.** There are \(2\lfloor R/3\rfloor+1\) points with \(|x|\le R/3\). The modes with \(|x_i|>R/2\) contribute at most 1 to \(\sum_{|x|\le R/3}\sum_i\varphi_i(x)^2\), and every mode contributes at most 1. So at least \(\frac{2R}3-2\ge\frac R4\) modes have \(|x_i|\le R/2\).
- **Pigeonhole.** There are at least \((R/(4h))^h\ge(R/(2m))^h\) sums in an interval of length \(2hB_2\), and \(h\ge m/3\). The prefactor is absorbed if \(R/m\ge C\). The difference of two different indicator vectors is not 0 and has \(|k|_1\le2h\le m\).
- **Remark on \(\log R\ge m^2\).** [V1, Proposition 3] (probability at most \(C_Wn^2\kappa^{1/(16m)}\) if \(\log\frac1\kappa\ge C_W(m^3+m\log n)\)) gives what is claimed.
- **Last paragraph.** Informal, but consistent: \(R/m\ge cKL\) and \(\log\frac1\kappa\ge cm\log\frac Rm\) give \(K\le CL/\log L\). For small hopping, times with \(L^2/\log L\) in the exponent are known ([CSZ], [MSWZ]), which agrees with the last column of the table.

## 4. Section 4: every place where a size is used (special care (f))

\(n\) is the number of points of the box. "Listed" says whether the note mentions the place.

| Place in [G] | What is used | Why it holds with (4.1) | Listed |
|---|---|---|---|
| Lemmas 6, 8 | \(R-2Kr\ge r\), \(R-r\ge r\), \((2K+1)r\le\frac R2\) | \(R=8(K+1)r\), any \(K\) | no |
| Lemma 6 | \(12mn\theta\le\min\{\kappa,\gamma_0\}\) | \(m\le L\), \(\theta\le\mu^9\), \(\gamma_0\ge L^{-30}\) | yes |
| Lemma 7 | \(\ell\ge8(2R+1)\) | \(\ell=40R\lceil L^2\rceil\) | no |
| Lemma 9(i) | \(C_*m\log m\log R\le\frac L4\le R\); \(C(2R+1)^2R^{-10}\le R^{-5}\) | (4.2) | yes |
| Lemma 9(ii) | \(\lfloor\ell/(8(2R+1))\rfloor\ge L^2\); \((\ell+1)p_0\le CR^{-2}\le e^{-1}\) | \(L^2\le16R^2\) | yes |
| Lemma 9(iii) | \(e^{-gr}\le\theta^2\) | definition of \(r\) | yes |
| Lemma 10, first three terms | \(4(pK+1)\lambda_*\le\mu^{-1/16}\); \(\varpi\le\mu^{p-3/8}\); \(4n^2\mu\varpi\le4\mu^{p+19/32}\); \(\frac{15}{16}+K(p-\frac58)\ge p+\frac{11}{16}\) | \(4(pK+1)=2m\le2L\); bound for \(n\); \(K\ge2\) | yes |
| Lemma 10, last term | \(K(\lceil\log L\rceil-\frac14)-\frac1{16}\to\infty\) | \(K\to\infty\) | no |
| 7.2 | \(K_j\) non-decreasing; \(T_{j+1}\ge2T_j\); \(T_j\ge\mu_j^{-2}\) | \(x(\log x)^{-2}\) increases for \(x\ge e^2\); \(K_j\ge9\) gives \(T_{j+1}/T_j\ge2^{9/4}\), and \(T_j\ge2^{9j/4-3}\ge2^{2j}\) for \(j\ge12\) | yes |
| (7.3) | \(CT_j^4(\ell_j^{5/2}\theta_j+e^{-L_j^2})\le T_j^{-q}\le2^{-j}\) | \(\theta_j\le T_j^{-4\lceil\log L_j\rceil}\); \(L_j^2\ge\frac4{c_0}(\log L_j)^2\log T_j\) | yes |
| 7.3(a) | \(X\le T^4\); \(\mu^2T\to\infty\) | \(K\ge9\) | yes |
| 7.3(c) | \(\ell\le\frac12T^2\); \(n\le CL^5\le\mu^{-1/(32(p+1))}\) | powers of \(L\) | yes |
| 7.3(c) | \(r+1\le T^4\); \(r+2+\lfloor\frac\ell8\rfloor+R\le\ell\) | powers of \(L\); \(r\le\frac R8\) | no |
| 7.3(d) | \(n\mu\le\frac18\); \(\theta(n\nu)^{1/2}\le(1-2^{-1/2})\mu^{1/2}\) | \(\theta\le\mu^9\) | no |
| 7.4 | \(\log T_{j-1}\ge\frac{cj^2}{(\log j)^2}\ge j\); \(T_{j+1}\le T_j^2\) | \((j+1)K_{j+1}/(jK_j)\to1\) | yes |
| 8.1 | \(n\le2s^{-c}+2\ell+1\le\mu^{-1/(32(p+1))}\); probability \(\le1/\mathcal T(s)\); \(W'\le L^5\); \(\varepsilon\mathcal T(s)\le T\) | \(\ell\le8L^5\); \(c\) small | yes |
| 8.1, (8.3) and conclusion | \(6n^{3/2}\theta\le\frac34\mu^{p+1/2}\) | \(\theta\le\mu^K\), \(K\ge p+1\) for \(s\le s_0(p)\) | no |
| 8.2 | \(\sum_j1/\mathcal T(2^{-j})<\infty\); \(W(2^{-j})\le C(\log\frac1{\lvert\lambda\rvert})^5\) | \(\log\mathcal T(2^{-j})\ge cj^2/(\log j)^2\) | second one |

| Place in [M] | What is used | Why it holds with (4.3) | Listed |
|---|---|---|---|
| Definition, Lemma 1 | \(R\ge(2K+2)r\), \((2K+1)r\le\frac R2\) | \(R=8(K+1)r\) | yes |
| Proposition 1 | \(\frac{16}gK^2L\le R\le\frac{40}gK^2L\le L^3\); (N) with \(A=2\); \(p_0\le CR^{-2}\le R^{-3/2}\) | \(K\ge3\); \(\kappa=e^{-L/4}\) | yes |
| Lemma 2 | \((6R+3)p_0\le CR^{-1/2}\to0\) | \(p_0\le R^{-3/2}\), \(R\to\infty\) | yes |
| (2.1), (4.2) | powers of \(L\) are small against \(s^{-1/4}\) | \(R\le L^3\), \(K\le L\) | yes |
| (4.5), (4.6) | \(CR^6\le L^{19}\); \(10A_3\delta\le s^{K/2}\le v_c(s)\) | \(R\le L^3\); \(KL\ge c\,\Theta(s)\) | yes |
| 4.3 | \(X_*\le(4L^2+4)(2L^3+1)\le L^6\), \(C_0=20\) | \(k=\lceil4L^2\rceil\), \(R\le L^3\) | yes |
| 4.4 | \(2R_i+1\le3i^3\); \(\frac y{i^3}+\frac{i^3}2\ge\sqrt{2y}\); \(\Theta(s_i)\ge\frac13\Theta(s)\) | the bound \(e^{-k}\) in Lemma 2 gives the tail \(Ce^{-\sqrt y/3}\) as claimed | yes |
| Section 5 | \(\eta^{-1}=4C_UA_3\le L^{19}\); \(i^5\to i^6\); \(C_D(R+1)\le L^4\) | \(R\le L^3\) | yes, except the last one |
| Reduction to \(\varepsilon=1\) | \(\Theta\) changes by a factor that tends to 1 | \(\log\frac1s\) changes by \(O(1)\) | yes |
| 4.1, 4.5–4.7 | no sizes | – | – |

So Theorems 1 to 3 follow with the stated exponents, for example \(j\le C(\log t)^{1/2}\log\log t\) from \(\log t\ge cj^2/(\log j)^2\).

As an illustration (not a proof) I evaluated 52 of these inequalities on a logarithmic scale for 12 sets of sample constants. All hold at \(L=10^{14},10^{20},10^{30},10^{60}\). As a control I took \(K=c_0L/\log L\) instead of \(c_0L/(\log L)^2\) for one set of constants. Then exactly one inequality fails for [G] and one for [M], in both cases the one for the small denominators.

## 5. Second derivation of the decisive step

The decisive step is one stage of Lemma 2 (Claims 1 and 2). Here is a derivation that chooses no rows. Condition on the past. Let \(\beta\) be the \(q\times d\) matrix whose columns are an orthonormal basis of \(K\), let \(\mathcal R\) be the \(q\times q\) matrix with the rows \(r(y+2),r(y+4),\dots,r(y+2q)\), and put

\[ W=\det\bigl((\mathcal R\beta)^T\mathcal R\beta\bigr)=\prod_{h=1}^ds_h^2, \]

where \(s_1,\dots,s_d\) are the singular values of \(c\mapsto\mathcal Rc\) on \(K\).

1. *Degree.* By Cauchy–Binet \(W=\sum_S\mathfrak D_S^2\), where \(S\) runs over the sets of \(d\) rows. Each \(\mathfrak D_S\) has degree at most \(2d\) in each of the \(2q-1\) new variables. So \(W\) has degree at most \(4d\) in each of them.

2. *\(W\) is not small everywhere.* A very large value \(T_s\) at the site \(y+2s\) decouples the two sides: \(g_i(2s+1)\approx-T_sg_i(2s)\) and \(g_i(2s+2)\approx(e_i-w_s)g_i(2s+1)\). So \(g_i(2s+2)^2/(T_1\cdots T_s)^2\to\prod_{t\le s}(e_i-w_t)^2\,g_i(2)^2\) as all \(T_t\) tend to infinity. By the degree bound of Claim 1 the coefficient of the top monomial of \(\mathfrak D_S\) in the \(T_t\) is therefore the minor \(\mathfrak D_{0,S}\) of \(\mathsf M=\bigl(\prod_{t\le s}(e_i-w_t)^2g_i(2)^2\bigr)_{s,i}\,\beta\). By 1.2(b), one variable after the other, \(\sup|\mathfrak D_S|\ge|\mathfrak D_{0,S}|\). With \(w_0\) as in (i), \(w_t=e_t\) in Leja's order, and (1.2),

\[ \sup W\ \ge\ \max_S\mathfrak D_{0,S}^2\ \ge\ 2^{-q}\sum_S\mathfrak D_{0,S}^2=2^{-q}\det(\mathsf M^T\mathsf M)\ \ge\ N^{-C'qd}. \]

3. *Probability.* Use 1.3 with \(\mathfrak n=4d\), \(l=2q-1\), \(\delta=N^{-8(A_1+2)qd}\). Outside an event of probability at most \(C_1^{2q}\delta^{1/(8d)}=C_1^{2q}N^{-(A_1+2)q}\le N^{-(A_1+1)q}\) (for \(N\ge C_1^2\)) we have \(W>N^{-C''qd}\), \(C''=C'+8(A_1+2)\).

4. *Halving.* All \(s_h\) are at most \(N^{C_6q}\). Let \(\omega=N^{-(C''+2C_6+1)q}\). If more than \(d/2\) of the \(s_h\) were below \(\omega\), then \(W<\omega^dN^{2C_6qd}=N^{-(C''+1)qd}\), a contradiction. Let \(K'\subset K\) be the span of the right singular vectors with \(s_h<\omega\); so \(\dim K'\le d/2\). If \(|c|\le1\), \(\operatorname{dist}(c,K)\le\zeta\) and \(|\langle r(j),c\rangle|\le\zeta\) for the rows used, let \(c'\) be the projection of \(c\) to \(K\) and \(c'''\) the part of \(c'\) orthogonal to \(K'\). Then \(\omega|c'''|\le|\mathcal Rc'|\le q^{1/2}(1+N^{Cq})\zeta\), and \(\operatorname{dist}(c,K')\le|c-c'|+|c'''|\le N^{C_4q}\zeta\).

This is Claim 2 with other constants, and the rest of the proof does not change. The identities in steps 1 and 2 were also checked in exact arithmetic for \(q\le3\).

## 6. Attempts to break the statements (special care (h))

Numerical results are evidence only. Scripts and outputs are in the folder `checks/onedim-audit`.

- **Extreme cases by hand.** \(q=1\); \(d=1\) and \(d=q\); \(K=\{0\}\) before the last stage; constant polynomials in 1.2 and 1.3; energies at distance exactly \(\gamma\); \(|M_i|=1/\gamma\); \(e_i=\pm B_2\); \(k=m\delta_i\); all centres at \(\pm R/2\). Nothing fails.
- **Special potentials, exact.** For \(V\) constant \(=v_0\), energies \(v_0\pm e\) and \(M=\pm M_0\) the squares are proportional (rank 1). O2 gives such a potential for every pair of energies and all \(M_1,M_2\) (verified exactly for 199 random quadruples). So for \(q=2\) the probability in Lemma 2 is positive for every \(\eta_q>0\) when these values lie in the support of \(\rho\). This does not contradict the lemma. For two energies this is the configuration with alternating signs in the proof of [Kl, Lemma 2.4(2)].
- **Leading coefficient, exact rational arithmetic.** Claim 1(ii) for \(q=1,\dots,4\), all \(d\), all row sets, random data: 340 determinants, no failure. A deliberately falsified value is rejected.
- **Second derivation, exact rational arithmetic.** For \(q=1,2,3\) and all \(d\), with all new variables free: \(W=\sum_S\mathfrak D_S^2\), degree at most \(4d\) in each variable, and the top coefficient of \(\mathfrak D_S\) in the \(T_s\) equals \(\mathfrak D_{0,S}\) as a polynomial in \(w_0,\dots,w_{q-1}\) (54 minors, 32 Gram determinants, no failure; falsified values are rejected).
- **(1.2) with 120 digits.** 400 clustered configurations; the left-hand side is always at least twice the right-hand side.
- **Size of the smallest singular value.** For \(q\le8\) (spread energies, clusters with gaps \(10^{-3}\), pairs \(\pm e\), \(|M_i|=1/\gamma\)) it is always far above the claimed bound. For clusters its median goes from \(10^{-2.1}\) (\(q=2\)) to \(10^{-9.5}\) (\(q=8\)).
- **Lower tail for \(q=2\), \(J=8\), \(4\cdot10^6\) samples.** Local exponents between about 5 and 8; the expected codimension is \(J-q+1=7\). The proof needs only the exponent \(1/(4d)\). Numerical minimisation over the potential finds values that are 0 within the precision of the optimiser for \(q=2\) (as O2 predicts) and for \(q=3\).
- **Proposition 1.** \(R=8\) (\(m\le6\)), \(R=16\) (\(m\le5\)), \(R=32\) (\(m\le4\)), uniform potential on \([-1,1]\) and on \([-3,3]\): \(\log(1/\text{median of the minimum})/(m\log R)\) is between 0.69 and 0.87, and the lower tail is linear in \(\kappa\) within the accuracy of the samples. This agrees with Proposition 1 and with 5.1.
- **Section 3.3 from end to end, in high precision.** All identities hold up to rounding, and all bounds in (b), (c), (f), (3.5) hold with a large margin. My first run was vacuous for the bounds that need \(\zeta\le\gamma/8\); in the second run (\(B=7\), \(R=30\), \(\ell=11\), \(J=3\)) this hypothesis is true in 19 of 22 trials.

## 7. Literature (special care (i))

I read the following at the places named, in the versions given. All quotations and theorem numbers in the note are accurate.

| Source | What is there | Relation to the note |
|---|---|---|
| [AW] arXiv:0804.4231v2 (4 November 2008), Theorem 3.1 and the text after it | eigenvalues whose eigenfunctions have distinct profiles; overlapping eigenfunctions left open | asks the question; see F4 |
| [FKS1] arXiv:0809.0121v1 (31 August 2008), (10), Corollary 3, Theorem 7 | fractional moment of \(1/\lvert\sum c_kE_{i_k}\rvert\) outside a set of measure \(\delta\); the constant \(D_\delta\) is said not to depend on the box and on the number of terms, its dependence on \(\delta\) is not given; partly heuristic | precursor; see F4 |
| [Kl] arXiv:1004.1261v2 (5 September 2010), Lemma 2.4(2) and its proof | two eigenvalues, dimension one, fixed \(E<E'\) | origin of the dichotomy, credited |
| [DHP] arXiv:2308.11243v2 (2 January 2025), introduction, Theorem 5 | \(\mathbb P\le C_m\lvert I\rvert^m\epsilon^{1/(2m(m+1))}\) for combinations of *square roots* of eigenvalues; its introduction says the approach would not have worked for the nonlinear Schrödinger equation | credited; \(C_m\) not controlled |
| [DGHH] arXiv:2502.02344v1 (4 February 2025), Theorem 1, Lemma 5 | \(M(t)\ge e^{-2(\ln t)^{3/4}}\), quartic coupling, elementary denominators | origin of the scheme, credited |
| [CSZ] arXiv:2006.04332v2 (19 November 2020), Theorem 1.2 | small hopping, norm outside a ball, \(\lvert t\rvert\le\delta\exp(\lvert\ln\epsilon\rvert^2/(200\ln\lvert\ln\epsilon\rvert))\) | credited via [G]; see F5 |
| [MSWZ] arXiv:2612.26818v1 (16 December 2026), Theorem 1.1, Section 1.3 | small hopping, second moment, \(\exp(\lvert\ln\epsilon\rvert^2/(6000\ln\lvert\ln\epsilon\rvert))\); fixed hopping called "a more challenging problem" | quoted correctly |
| [LW] arXiv:2201.00173v1 (1 January 2022), Theorems 2.1, 2.5 | fixed hopping, dimension one, a fixed number of eigenvalues with far separated centres and at most two more eigenvalues | see F4 |
| [LPPS] arXiv:2611.41745v1 (30 November 2026), Theorem 1.10 | absolutely continuous distribution of \(\sum c_jE_j\) for a finite Jacobi matrix, no rate | see F4 |
| [Huv] arXiv:1203.3587v5 (16 April 2014), Sections 4.1, 5.1; [CGK] arXiv:0804.3202v3 (19 March 2009), Theorem 2.1, Section 4 | as described in the note | cited correctly |

- **Is Proposition 1 known?** I did not find it, also not with ten additional searches on arXiv on 30 December 2026. The closest results have no rate ([LPPS]), a fixed number of terms with separated centres ([LW]), an uncontrolled \(C_m\) and square roots ([DHP]), or a conditional and partly heuristic form ([FKS1]).
- **Are Theorems 1 to 3 known?** I did not find them. For small hopping the longer times of [CSZ] and [MSWZ] are known, and the note says so. For fixed hopping I found nothing beyond what [G, 9.3] and [M, 7.3] describe.
- **Is the credit fair?** Yes; F4 and F5 would complete it.
- **Is any sentence stronger than what is proved?** Only those in F2 and F3. "New, as far as I could find" is worded with the right caution.

I also saw three qualitative results that do not contain Proposition 1 and need not be cited: Privat and Sigalotti, arXiv:0809.2889v3 (11 September 2009), and Poláčik and Valdebenito, Proc. Roy. Soc. Edinburgh A 149 (2019) 1435–1451 (of both I read only the abstract; generic non-resonance and generic independence of the squares of eigenfunctions, or of the eigenfunctions), and arXiv:2609.22808v1 (19 September 2026), Theorem 3.3 (white noise, almost sure non-resonance, no rate).

## 8. What this audit does not cover

- The correctness of [G], [M] and [V1] themselves, as instructed. From [G] I checked the statements used here and, in Section 3.2 there, that the constants are uniform.
- Papers that are not openly available. The note's statements about them go through [G, 9.3] and [M, 7.3].
- I have not looked at the reports of the author's helpers or of other referees.
- Nothing was pushed, published or sent outside this project.
