*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the paper `papers/p136-almost-optimal-stability-times-perturbed-cubic-nls-circle.tex`. It is about the version of the paper before the corrections (sha256 of the .tex `913fdb5680ff57f3...`); line numbers refer to that version. The findings are carried out in the published version. The programs are in `checks/paper-2-audit-2`. No human has checked the paper or this report. sha256 of the original report: `1465ae6d9753a696c54238cd0ac4b4906e9c0340706df91ae4e1b1956df70eda`.*

# Second audit of the paper "Almost optimal stability times for the actions of small solutions of perturbed cubic Schrödinger equations on the circle"

**Object.** `p136-almost-optimal-stability-times-perturbed-cubic-nls-circle.tex` (PDF: 40 pages), sha256 `913fdb5680ff57f377bf16f89e48836cbfa1129222a384000a58a391da01e488` (checked). Line numbers refer to this file, numbers of statements and equations to the PDF.

## 1. Result

- **I found no mathematical error and no gap.** Every theorem, proposition, lemma and corollary is VALID.
- **The paper as a whole: VALID WITH MINOR FIXES.** The fixes concern two sentences that are not mathematics: one describes the program in Remark 4.2, the other is in the Provenance section and is now outdated. No statement, constant or proof has to change.

*How I worked.* My part was Sections 5 to 9. I derived Sections 4.3 to 9 three times from the text, line by line, the first two times before I opened any note or audit in the repository. Later I used the repository only to check the quotations in Remark 1.1, Remark 4.2 and the Provenance section. As an additional check I also derived Sections 2, 3, 4.1 and 4.2, which belong to the other auditor. No verdict rests on a numerical experiment.

## 2. Verdicts

| Statement | Lines | Verdict |
|---|---|---|
| **The paper as a whole** | | **VALID WITH MINOR FIXES** (Section 3) |
| Theorem 2 | 207–216 | VALID |
| Corollary 2.1 | 220–228 | VALID |
| Corollary 2.2 | 236–238 | VALID |
| Sections 4.3 to 4.5, (4.6) to (4.21) | 819–919 | VALID |
| Lemma 5.1 | 957–1013 | VALID |
| (5.9) to (5.13); (D1) to (D4); (5.14) to (5.18) | 1015–1078 | VALID |
| Lemma 6.1 | 1097–1137 | VALID |
| Lemma 6.2, with (6.15) to (6.18) | 1187–1251 | VALID |
| Lemma 6.3 | 1260–1290 | VALID |
| (6.22) to (6.24) | 1292–1306 | VALID |
| Lemma 7.1, both claims, and the remark after it | 1325–1382 | VALID |
| Lemma 7.2 | 1386–1445 | VALID |
| Lemma 8.1 | 1451–1497 | VALID |
| Proposition 8.2 | 1506–1552 | VALID |
| Proposition 8.3 | 1554–1568 | VALID |
| Sections 9.1 to 9.4 | 1572–1651 | VALID |
| Remark 9.1 | 1643–1645 | VALID |
| Table 3 and the three points after it | 1653–1679 | VALID |
| *Additional check (part of the other auditor):* | | |
| Theorem 1 (a) and (b) | 157–174 | VALID |
| Corollary 1.1 | 176–191 | VALID |
| Table 1 | 249–261 | VALID |
| Remark 1.1 | 277–279 | VALID (as a quotation; I did not check the two quoted results, which the paper does not use) |
| Lemma 2.1 | 405–444 | VALID |
| Lemma 3.1, Remark 3.2, Lemma 3.3 | 511–572 | VALID |
| Proposition 3.4 | 577–634 | VALID |
| Table 2, Lemma 4.1 | 732–770 | VALID |
| Remark 4.2 | 772–778 | VALID WITH MINOR FIXES (finding 1) |
| Lemma 4.3 | 803–813 | VALID |

## 3. Findings

**Finding 1. Remark 4.2, line 773. Wording, minor.** The text says that `configB.py` "uses only integer arithmetic and the standard library of Python". This is true for the part that proves (C3), but not for the whole file: an optional last part imports numpy and computes in floating point. The proof is not affected. I ran the program: 38584 sextics up to the sign, 353 elements of \(\mathcal K_0\) up to the sign, rank 69, all checks pass. The file in the repository has the same sha256. The second program named in the remark gives the same numbers, with the rank over \(\mathbb Q\).
*Suggested text:* "The program configB.py uses only integer arithmetic and the standard library of Python, apart from an optional last part, which is an illustration in floating point arithmetic and is not used here."

**Finding 2. Provenance, line 1682. Optional.** The text lists five points "which have not been examined after they were written". I have now examined all five: Lemma 6.3, the second claim of Lemma 7.1, Lemma 4.1, the correction \(\mathcal I_1\) in Proposition 3.4, and Lemma 6.1.
*Suggested text:* "… in the following points, which another AI agent examined after they were written: …". The author may prefer a sentence about both audits of this version.

I have no other correction.

## 4. The most delicate points

**(a) Lemma 6.1.** The truncation (4.14) makes (4.20) valid for all \((p,x)\). So \(\mathsf H(\cdot,x)\) is strictly convex on the whole space, and \(D_x\) lies between the balls of radius 0.49 and 0.51. The metric is comparable to the Euclidean one everywhere. There is no boundary and no degenerate point, because the energy \(\frac18\) is far above the potential, which is at most \(\varepsilon^{3/2}\).
- Condition (6.4) is necessary by Lagrange and sufficient by (6.1), which also gives uniqueness. The implicit function theorem applies, and (6.5) follows.
- The direct method is complete: common Lipschitz constant, freezing of \(x\) on a partition, Jensen, refinement.
- Regularity: du Bois-Reymond gives a Lipschitz momentum, then \(\dot\gamma=\nu\,\partial_p\mathsf H\) is Lipschitz, and one iterates. With \(d\sigma=\nu\,dt\) the curve is an orbit with \(\mathsf H=\frac18\).

**(b) Lemma 6.2.** I recomputed (6.15). The oscillating terms cancel by (6.11), and the rest is at most \(\mu\Gamma^{-70}\), smaller than \(\mathsf e=\mu\Gamma^{-64}\).
- (6.16) also holds at the weak modes. There \(v_i\) vanishes, so \(|p_{i,n}|\le C(m+1)^{1/2}\varepsilon^2\), and the quotient by \(J^0_n\ge\Gamma^{-101}\) is at most \(\varepsilon^{2/3}\).
- The terms that are linear in \(|Q|\) are absorbed by \(\mathcal S\ge\mu\Gamma^{98}\).
- A test with 80 digits and \(m=4,5\): the error of (6.15) has the size of \(|\nabla\psi_i|^2\), as in the proof. Without the corrector it would be larger by a factor of about \(10^{20}\).

**(c) Lemma 6.3 and (6.22) to (6.24).** Both inclusions between \(D_x-\hat p\) and the two balls are right, as are centre, radius and support function. The estimate covers every direction \(v\). The constants are right: the denominator lies in \([0.9,1.1]\), the second term lies between \(0.24\,\mathsf q_i-6\mathsf e\) and \(1.04\,\mathsf q_i+13\mathsf e\), and the 14 in (6.22) is \(1+3+10\). A test with 172,800 random pairs of a Hamiltonian and a direction, in dimensions 2 to 12, gave no violation. A second derivation is in Section 5.

**(d) Lemma 7.1.**
- *First claim.* \(Q'\) is the projection of \(\gamma'-\iota\hat v_i\) to \(V_2\), so \(|\mathsf N(Q(s))-\mathsf N(Q_0)|\le2\mathcal J\). Both alternatives give at least \(\frac14\mathsf N(Q_0)\).
- *Second claim.* The bound \(r\le2(m+1)\mathsf b\) uses \(y_{m+1}=0\). The set of bad times has measure at most \(\frac25\mathsf l\) for every speed: it is empty for \(|\mathsf u|\,\mathsf l\le\frac34\mathsf b\), and otherwise each bad interval follows a gap that is at least \(\frac32\) times as long. The constant is right: \(10^{-3}/16=6.25\cdot10^{-5}\ge c_3\).
- *Attempt to violate the claim.* I dropped the operator \(\mathcal S\) and the condition \(|\gamma'|=1\), and minimised numerically over the curves and the speeds. The smallest value of \(\mathcal J/\mu^{1/2}\) that I found is \(0.0624\,\mathsf b^4\), close to \(\mathsf b^4/16\). The proof needs only \(10^{-3}\mathsf b^4\).
- The remark in line 1382 is correct: without \(y_{m+1}=0\) the functional vanishes on certain translates of the edge.

**(e) Lemmas 7.2 and 8.1.**
- *Lemma 7.2.* The test curve has the right end points. The two cut-off functions have disjoint supports, since every edge is at least \(4\mathsf l\) long. \(U_{i,j}\le2(1-\cos k^\circ_{i,j}\cdot x)\) holds on slow and on fast levels. The two terms that \(\mathcal B\) does not cover are at most \(2\mu^{1/2}\Gamma^{-69}\) and \(C\mu^{1/2}\Gamma^{-32}\).
- *Lemma 8.1(a).* If \(|Q|\) reached \(\frac14\), the excess would be at least \(c\mu^{1/2}\Gamma^{49}-\mu^{1/2}\Gamma^{38}\). But it is at most \(\mu^{1/2}\Gamma^5\).
- *Lemma 8.1(b).* \(M^3\le16\int f^2\le\varepsilon^{9/10}\) is right. It uses that the \(\sigma\)-interval has at least the length 1, which is shown. So \(z\) increases with speed at least \(\frac1{12}\).

**(f) Propositions 8.2 and 8.3.**
- *Several bad corners in a row.* A block of \(n\) bad corners has \(n+1\) edges, and each bad corner is an end of exactly two of them. The barrier is used on disjoint end arcs, each time with the functional of the edge in question. The upper bound \(\mathcal B\) occurs only at the two outer neighbours, which lie in \(\mathcal G'\).
- *Gain by cutting corners.* The terms \(p_i\cdot(\mathsf c_{i+1}-\mathsf c_i)\) cancel. Summation by parts leaves at most \(2\mu^{1/2}\Gamma^{-31}\) per corner.
- *Final inequality.* It holds for \(n=1\) (\(2\Gamma^{-3}\) against \(2\Gamma^{-7}\)) and for \(n\ge2\) (with \(n+1\le3(n-1)\)). It is uniform up to \(n=N>\frac1\varepsilon\), because every error is an error per corner. So no corner lies on the part of the boundary of \(\mathcal G\) given by \(|y|_\infty=\frac1{10}\) or \(\mathsf N(Q)=\mu^{1/2}\).
- *Smoothness at the corners.* \(z\) increases strictly, so the curve meets the section \(\{z=z(\mathsf c_i)\}\) once. Nearby curves meet it at a point of \(\mathsf c_i+\mathcal G\), because the inequalities of Proposition 8.2 are strict. The constants \(6.24\le6.3\) and \(6.557\le6.6\) are right. Lemma 6.1(ii) then gives a smooth orbit.

**Sections 5 and 9.** In Lemma 5.1 the transfer from window to window, the locks and the switch modes are right. The power \((m+1)^{-4}\) seems to be sharp: numerically the gap times \((m+1)^4\) approaches 41.2. In Section 9 I checked:
- the inactive truncation (\(\frac13+\varepsilon^{1/8}<0.4\)), the return to \(\varphi\), and both signs of \(\lambda\);
- the exponents \(200+3+64=267\) and \(3\cdot268=804\), the weighted norm (9.4) and the three weights;
- \(88\cdot804=70752<71000\), \(88\cdot10^{-6}<10^{-4}\), and Remark 9.1.

**(g) Order of the constants.** The order is: \(c\) (Lemma 5.1), \(c_1\) (Lemma 6.2), \(c_2=\min(0.2,c_1)\) and \(C_5\), \(c_3=6\cdot10^{-5}\), \(C_6\) (from \(C_5\)), and last \(\varepsilon_0\). The parameters \(\kappa,\Gamma,\varsigma,\mu,m,\mathsf f_*,\mathsf e\) are functions of \(\varepsilon\) and \(\Omega(\varepsilon)\) alone. No constant is used before it is chosen. The smallness of \(\varepsilon\) is uniform in the weight, because \(\Gamma\ge\ell^3\) and \(\Gamma^{300}\le\varepsilon^{-0.09}\). Two programs check the inequalities: 49 inequalities between powers of \(\varepsilon,\mu,\Gamma,2^m\) in exact rational arithmetic, and 57 explicit numbers in rational or interval arithmetic. All hold.

| Statement | Constants depend on |
|---|---|
| Theorem 1(a) | \(\delta,\lambda,C_0\) |
| Theorem 1(b), Lemma 3.1(ii), Proposition 3.4 | \(\lambda,C_0\) |
| Lemma 3.1(i), Lemma 3.3 | absolute |
| Corollary 1.1 | \(\lambda,C_0,K_0\) and \(a\), \((a,\beta)\) or \(s\) |
| Lemma 2.1 | \(n_0,\lambda,C_0\) |
| Theorem 2 | \(C_0\) and \(F\) on \(\lambda\); \(C\) on \(K\); \(\varepsilon_0\) on \(K,\lambda\) |
| Corollary 2.1 | \(C,C'\) on \(s\), \((a,\beta)\) or \(a\); the bound for \(\varepsilon\) also on \(\lambda\) |
| Lemma 4.3 | \(C_0\) on \(\lambda\) |
| Lemmas 5.1 to 8.1, Propositions 8.2 and 8.3 | absolute, for \(\varepsilon\le\varepsilon_0(K,\lambda)\). In fact \(\varepsilon_0\) depends on \(K\) only through Section 9.3, and on \(\lambda\) only through (9.3) and Section 9.3. |

**(h) Does the argument prove too much?** No.
- *Integrable cases.* If \(P=0\) or \(P\) depends only on the actions, all \(\mathsf W_k\) vanish. Then there is no gap (5.10) and no barrier, and the proof stops there, as it must.
- *Wrong ratios.* Without \(k^P,k^M\), or with other ratios in (6.16), a slow moving phase costs about \(\mu2^m\ge\mu^{1/2}\Gamma^{32}\) along an edge, and Lemma 7.2 fails.
- *Few modes.* With a fixed number of modes \(2^{-m}\) cannot get below the barrier as \(\varepsilon\to0\).
- *Times that Theorem 1 excludes.* The proof needs \(2^{-m}\) below the barrier, which is at most \(\mu^{1/2}\le\varepsilon\). So the slow time is at least \(c\,4^m\ge c\,\varepsilon^{-2}\), and \(T\ge c\,\varepsilon^{-4}\). For data in \(H^1\) the four tent harmonics of the last cell have all six modes at frequencies of order \(m\), so their strength is at most \(C\varepsilon^2m^{-6}\). The construction therefore cannot get below about \(\varepsilon^{-4}\ell^6\), while (1.5) excludes only times below \(c\,\varepsilon^{-4}\ell^3\).
- *Theorem 1(b) for the data of Theorem 2* gives stability at most up to about \(\varepsilon^{-4}\Omega/\ell\), far below \(\varepsilon^{-4}\Omega^{804}\).
- *Conserved quantities.* Along the orbit \(|J|^2=|J^0|^2+|p|^2\) with \(|p|\approx\frac12\), in agreement with (2.12). All linear invariants in \(\mathcal N\) are constant because \(p\in\mathbb H=\mathcal N^\perp\).

## 5. Second derivations of the two most critical steps

### 5.1 The excess: (6.22) to (6.24) without balls

Fix \(x\), write \(\hat p=\hat p_i(x)\), \(b=\partial_p\mathsf H(\hat p,x)\), \(\Delta=\Delta_i(x)\). Let \(v\) be a unit vector and \(p\) the maximizer for \(v\). So \(\mathsf H(p,x)=\frac18\) and \(v=\nu\,\partial_p\mathsf H(p,x)\) with \(\nu\in[1.9,2.1]\).

*Lower bound.* (6.1) with the base point \(p\) and \(p'=\hat p\) gives \((p-\hat p)\cdot\partial_p\mathsf H(p,x)\ge\Delta+0.49|p-\hat p|^2\). Hence
\[
\mathcal L(x,v)-\hat p\cdot v\ \ge\ \nu\big(\Delta+0.49\,|p-\hat p|^2\big).
\]
By (6.8) and Lemma 6.2(b) \(|v-\hat v_i|\le4.1\,(|p-\hat p|+\mathsf e^{1/2})\), so \(\mathsf q_i(v)\le17|p-\hat p|^2+17\mathsf e\). Therefore \(\mathcal L(x,v)-\hat p\cdot v\ge0.05\,\mathsf q_i(v)+1.9\,\Delta^+-2.1\,\Delta^--2\mathsf e\).

*Upper bound.* Let \(d=p-\hat p\) and \(\hat b=b/|b|\). (6.1) with the base point \(\hat p\) gives \(b\cdot d+0.49|d|^2\le\Delta\). Hence
\[
\mathcal L(x,v)-\hat p\cdot v=\hat b\cdot d+(v-\hat b)\cdot d\ \le\ \frac{\Delta-0.49|d|^2}{|b|}+|v-\hat b|\,|d|\ \le\ \frac{\Delta}{|b|}+\frac{|b|\,|v-\hat b|^2}{1.96},
\]
which is at most \(1.1\,\mathsf q_i(v)+2.1\,\Delta^++13\mathsf e\).

With Lemma 6.2 this gives (6.22) to (6.24) with other absolute constants, and only such constants are used later.

### 5.2 The barrier: the second claim of Lemma 7.1 without the set of bad times

*For \(|\alpha|\le\frac14\) and every real \(w\)*
\[
A(\alpha,w):=\int_0^1\big(1-\cos(\alpha+wt)\big)\,dt\ \ge\ \tfrac1{10}\alpha^2 .
\]
- If \(|w|\le1\), then \(|\alpha+wt|\le\frac54\), and there \(1-\cos\theta\ge0.438\,\theta^2\). Since \(\int_0^1(\alpha+wt)^2dt=\alpha^2+\alpha w+\frac{w^2}3\ge\frac14\alpha^2\), we get \(A\ge0.109\,\alpha^2\).
- If \(|w|>1\), then \(A=1-\cos(\alpha+\frac w2)\,\frac{\sin(w/2)}{w/2}\ge1-\frac{\sin(1/2)}{1/2}>0.041\ge\frac1{10}\alpha^2\).

Now let the level \(j\) be slow and \(\mathsf h\le\mathsf b/8\), as in Case 2 of the paper. The phase \(Y(s)=k^\bullet_{i,j}\cdot\gamma(s)\) differs modulo \(2\pi\) from \(\alpha_\bullet+s\,\mathsf u\) by at most \(\mathsf h\). From \(|\sin(a-e)|\le|\sin a|+|\sin e|\) we get \(1-\cos Y\ge\frac12\big(1-\cos(\alpha_\bullet+s\,\mathsf u)\big)-\frac12\mathsf h^2\). So the mean of \(1-\cos Y\) over \([0,\mathsf l]\) is at least \(\frac1{20}\mathsf b^2-\frac1{128}\mathsf b^2\ge0.042\,\mathsf b^2\), for every speed \(\mathsf u\). With \(1-\cos(k^\circ_{i,j}\cdot\gamma)\ge0.3\,\mathsf b^2\) this gives \(\mathcal J\ge0.0126\,\mu^{1/2}\mathsf b^4\), better than the \(10^{-3}\mu^{1/2}\mathsf b^4\) that is needed. Case 1 and the fast levels are as in the paper.

## 6. Experiments (evidence only)

In the chain experiments the coefficients do not depend on \(p\), and the parameters are far from the range of the proof. I minimised the action of the whole curve with only its two end points and its duration fixed, starting from the polygon.

| Experiment | Outcome |
|---|---|
| Null space and gap of the permanent harmonics, \(m\le64\) | null space exactly \(\mathcal N+V_1\); gap times \((m+1)^4\) approaches 41.2 |
| Chain in \(V_1\) with \(N=8,16,32,64\) and \(\mu^{1/2}2^m=10\) | converges, \(z\) increases; largest \(\lvert y\rvert_\infty\) at a corner: 0.415, 0.465, 0.510, 0.549 |
| The same for \(m=4,5\) and \(\mu^{1/2}2^m\) between 0.9 and 17.5 | converges, \(z\) increases; the largest \(\lvert y\rvert_\infty\) behaves roughly like \((\mu^{1/2}2^m)^{-1/2}\) |
| Chain in the full space \(\mathbb H\) with all harmonics, \(m=3\) (dimension 158) and \(m=4\) (dimension 198) | converges, \(z\) increases; \(\lvert y\rvert_\infty\le0.66\) and \(0.54\), \(\lvert Q\rvert\le0.07\) and \(0.013\); \(J_{38}\) changes by 0.12, close to \(\varrho_N=0.114\) |

In these models the signs (4.3), the vectors of Table 2 and the switch modes do produce the network and the drift. The deviation at the corners grows slowly with \(m\) and does not add up over the corners, which fits Proposition 8.2.

## 7. Readability, and what I did not check

The paper is readable for an expert. Every estimate names the inequality that it uses, and Table 3 helps to follow the exponents. In Sections 5 to 9 I found no passage that is wrong, unclear or superfluous, and no sentence that claims more than is proved.

I did not check:
- the statements about the literature in Section 1.8 and in the list of references, and the claims of novelty;
- the proofs of the two results quoted in Remark 1.1.

The quotations of the first paper (Theorem 2, Corollaries 1.1 and 1.2, (1.6), Lemmas 3.1 and 7.1, Section 1.8) agree with its text.

## 8. Programs

All programs are in the folder `checks/paper-2-audit-2`.
- Exact or interval arithmetic: `t1_finite.py` (finite facts, and the directions for \(m\le10\)), `t3_exponents.py`, `t9_constants.py`.
- Floating point: `t2_gap.py`, `t4_lemma62.py`, `t5_lemma63.py`, `t6_barrier.py`, `t7_toychain.py`, `t8_fullchain.py`, `t10_longer_chains.py`.
- The outputs are the `.log` files.
