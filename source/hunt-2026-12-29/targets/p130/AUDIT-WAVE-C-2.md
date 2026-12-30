*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. It is the second report of the author of `AUDIT-WAVE-C.md`. It concerns the addendum to `NOTE-NLS-RANDOM-POTENTIAL.md`, that is an earlier version of `ADDENDUM-NLS-RANDOM-POTENTIAL.md`. `NOTE-WAVE-RANDOM-POTENTIAL.md` uses Lemmas 4 and 5 and Proposition 4 of that addendum in Remark 3 at the end of its Section A.4, and nowhere else. sha256 of the original report: 348de04ce2a435be66b83e1aa5a4bb73842ca239115b153714313c284a62ef0f.*

# Audit of the changes of the addendum to [B] after version 9 of the note: items 1–5, 10–12, 14, 15, 19

**Result.** Ten of the eleven items are VALID. Item 3 is VALID WITH MINOR FIXES: its assertion is correct, but the written reason skips one step. The replacement text in Section 2 closes it completely. I found no gap and no false statement.

Object: version 2 of the addendum (46457 bytes, sha256 39524825f7725a6e87ba41c5e3bd7f5fc9f3d13c652e9c11806735432cb2c22a) and Section 2 of the author's list of changes. The 19 replacements of that section turn the old addendum into the new one byte for byte, so there are no unlisted changes. As in the addendum, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md` and [C] is `NOTE-WAVE-RANDOM-POTENTIAL.md` (here version 10).

## 1. Verdicts

| Item | Place | Verdict |
|---|---|---|
| 1 | Lemma 5, reason for (9) | VALID |
| 2 | Lemma 5, \(\psi_j^2\) analytic with values in \(L^1\) | VALID |
| 3 | Lemma 5, analyticity of \(E(V_s)\) in the Hilbert–Schmidt norm | **VALID WITH MINOR FIXES** |
| 4 | Lemma 5, (9) for complex \(s\) | VALID |
| 5 | Proposition 4, Fejér means | VALID |
| 10 | Theorem B, dependence of \(\Xi\) on \(\eta\) | VALID |
| 11 | Theorem B, choice of \(\mathcal W_\eta\) | VALID |
| 12 | Theorem B, second inequality in (10) | VALID |
| 14 | Remark 2, Lemma 3 is false at the exceptional potential | VALID |
| 15 | Remark 3, the ball of radius \(b^*\) | VALID |
| 19 | Remark 5, admissible boxes for the wave equation | VALID |

## 2. The one correction: item 3

**What is missing.** The text approximates \(E(V_s)\) by the operators which consist of the rows \(j\le Y\). The convergence is uniform, but these operators still have infinitely many columns. So one has to know that each row is an analytic function with values in \(\ell^2\). This does not follow from the analyticity of the entries alone. Item 2 does not give it either, because \(\psi_j^2\) is analytic there only with values in \(L^1\), and Bessel's inequality needs \(L^2\). The missing ingredient is boundedness, which (9) provides.

**Replacement text** (for the new text of item 3):

> So the entries of \(E(V_s)\) are analytic functions of \(s\), and by (9) the Hilbert–Schmidt norm of \(E(V_s)\) is bounded for these \(s\). A bounded function on an open subset of \(\mathbb C^n\) with values in a Hilbert space is analytic, if its coordinates with respect to an orthonormal basis are analytic (by Cauchy's formula the Taylor coefficients of the coordinates at a point, taken together, are vectors of norm \(\le Cr^{-|\alpha|}\) with some \(r>0\)). Hence \(s\mapsto E(V_s)\) is an analytic map into the Hilbert–Schmidt operators.

*Proof of the quoted fact.* Let \(\|f\|\le C\) on a closed polydisc of radius \(r\) about \(s^0\), and let \(f_k\) be the coordinates, with Taylor coefficients \(a_{k,\alpha}\). For every finite unit vector \(c\), Cauchy's formula for \(\sum_k\bar c_kf_k\) gives \(|\sum_k\bar c_ka_{k,\alpha}|\le Cr^{-|\alpha|}\). So \(a_\alpha=(a_{k,\alpha})_k\) is a vector of norm \(\le Cr^{-|\alpha|}\). The series \(\sum_\alpha a_\alpha(s-s^0)^\alpha\) converges in norm in the open polydisc and has the same coordinates as \(f\). ∎

**Alternative**, if the text of item 3 is to be kept. As in the proof of Lemma 2, \(P_j(s)\) is analytic with values in the operators from \(L^2\) into \(H^2(0,\pi)\).
* In item 2, replace "with values in \(L^1(0,\pi)\)" by "with values in \(L^2(0,\pi)\), because \(P_j(s)\) is analytic with values in the operators from \(L^2\) into \(H^2(0,\pi)\)".
* In item 3, replace "So the entries of \(E(V_s)\) are analytic functions of \(s\)" by "So by Bessel's inequality the rows of \(E(V_s)\) are analytic functions of \(s\) with values in \(\ell^2\)".

In my first audit I accepted Lemma 5 with the old text, which gave no reason at this place. The lemma is correct, and that verdict stands.

## 3. Reasons for the other items

**Item 1.** From \(2\sin ax\sin bx=\cos(a-b)x-\cos(a+b)x\) one gets \(-2\int_0^\pi\cos(2ix)\varphi_a\varphi_bdx=\mathbf 1_{\{a+b=2i\}}-\mathbf 1_{\{|a-b|=2i\}}\), and the term with \(\delta_{aj}\delta_{bj}\) is \(\delta_{ij}\). So the formula for \(E_{ji}\) is right. Each pair \((a,b)\) meets at most two values of \(i\), and \(|U_{jj}^2-1|=\sum_{a\ne j}U_{aj}^2\). With \(\bar u_{aj}=2b/|a^2-j^2|\) and sums over \(a\ne j\) this gives
\[ \sum_i|E_{ji}|\le2\Bigl[\sum\bar u_{aj}^2+2\sum\bar u_{aj}+\Bigl(\sum\bar u_{aj}\Bigr)^2\Bigr],\qquad\sum_{a\ne j}|a^2-j^2|^{-1}\le\frac1j\sum_{i\le2j}\frac1i , \]
which is (9). The gap estimate (4) is not used, so a single potential is sufficient.

**Item 2.** \(P_j(s)g=\psi_j\int\psi_jg\,dx\), so \((P_jf)^2=\psi_j^2(\int\psi_jf)^2\) and \(\int fP_jf=(\int\psi_jf)^2\). At \(s^0\) the denominator is \(1\), because \(f\) is real and normalised. It changes by at most \(\|P_j(s)-P_j(s^0)\|\le\frac14\). Squaring turns analytic functions with values in \(L^2\) into analytic functions with values in \(L^1\). The normalisation \(\int\psi_j^2dx=1\) is possible because \(P_j\) is symmetric for the bilinear form and \(P_j^2=P_j\).

**Item 4.** We have \((\lambda_j-a^2)U_{aj}=\int\varphi_aV_s\psi_jdx\) and \(|\lambda_j(s)-j^2|\le C\). Hence \(|U_{aj}|\le C/|a^2-j^2|\) for \(a\ne j\); where \(|a^2-j^2|\) is small, \(|U_{aj}|\le\|\psi_j\|_{L^2}\) is sufficient. The identity \(\sum_aU_{aj}^2=\int\psi_j^2dx=1\) holds without conjugation and gives \(|1-U_{jj}^2|\le\sum_{a\ne j}|U_{aj}|^2\). The rest is the computation of item 1, with \(|U_{jj}|\le C\). The four facts listed in the text are used, and no others.

**Item 5.** The cosine series of the symmetric function \(S^*\) contains only \(\cos2ix\), \(i\ge0\). A constant does not change the \(\psi_j\), hence neither \(E\) nor \(F\). The Fejér means are bounded by \(\|S^*\|_\infty\) and converge in \(L^2\), so the continuity statement of Lemma 5 applies. The limit is \(V_1+S^*=A+G^2(x-\frac\pi2)^2\), and Lemma 4 gives the contradiction for \(G\ge G_0\).

**Item 10.** Correct as written, because the text uses one constant \(C_0\) throughout, and \(N_0\) depends on it. The proof of Corollary 2(b) in [B] compares two tori with the same \(v\), \(\mu\) and \(\eta\), hence with the same \(\Xi\).

**Item 11.** \(\mathcal V\setminus\mathcal Z\) is open in the compact metrisable space \(\mathcal V\) and has probability \(1\), so a compact \(\mathcal W_\eta\) exists. With one fixed choice for each \(\eta\) the constants are functions of \(\eta\) and the data, as the theorem says.

**Item 12.** \(\mathcal W_\eta\setminus\mathcal G\) is the lower limit of the sets \(\mathcal W_\eta\setminus\mathcal G_N\). So Fatou's lemma gives \(\mathbb P(\mathcal W_\eta\setminus\mathcal G)\le\liminf_N\mathbb P(\mathcal W_\eta\setminus\mathcal G_N)\), and with \(\mathbb P(\mathcal W_\eta)\ge1-\eta\) the final estimate follows.

**Item 14 (new proof).** Every step holds:
* \(c+E^{\mathsf T}c=0\) means \(\sum_jc_jB_{ji}(V)=0\) for all \(i\).
* At \(v=0\) the potential \(V_v^{(N)}\) equals \(V\) for every \(N\), and \(\partial_{v_i}\lambda_j^{(N)}=B_{ji}(V)\) for \(i,j\le N\). So the assertion of Lemma 3 would give the vector \(e\) as stated, for every \(N\ge J_*\).
* \(\sum_jc_jz_j=0\), as a finite sum over \(i\) of series which converge absolutely in \(j\).
* \(|z_j|\le C_0\sup_j\sum_i|B_{ji}(V)|\) for all \(j\ge1\), and this is finite by (9).
* For \(N\to\infty\) the left hand side tends to \(\frac78\|c\|_{\ell^1}>0\). The right hand side tends to \(0\), because \(C_0\) does not depend on \(N\).

**Item 15.** \(\|V_v\|_\infty\le b^*\), so the ball contains \(\mathcal K_0\), and in the case (S) all \(V_v\) are symmetric. The rest of Remark 3 is correct with \(b^*\): the ball is weak-\(*\) compact and metrisable, Lemma 1 gives the implication in (ND) at each of its points in the cases (F) and (S), and \(b^*\) depends on \(V_1\) only through \(\|V_1\|_\infty\).

**Item 19.** The boxes are now boxes in the variables \(\tilde v_i=v_i/(2i)\).
* *The estimate.* Two points of a box satisfy \(|\tilde v_i-\tilde v_i^*|\le2\cdot2^{-m_0}\), hence \(|v_i-v_i^*|\le\min(2\kappa_i,4i2^{-m_0})\), and the same holds for \(v_i'\). The factor \(2\) comes from (1), and the sum over \(i>N\) comes from the coefficients of \(V_{v^*}\).
* *The limit.* The first sum tends to \(0\) for \(m_0\to\infty\), uniformly in \(N\) (dominated convergence), and the second for \(N\to\infty\).
* *Agreement with [C].* The end of A.4 has the same formula. Lemma A.3 with \(J=\min(\lfloor J_n\rfloor,N)\) gives (H1′) on the admissible boxes as soon as \(J_0\ge J_*+1\), \(N\ge J_*\) and \(\kappa_i'/(2i)>2^{-m_0}\) for the \(i\le J_*\) with \(\kappa_i'>0\); this is true for \(m_0\) and \(N\) large. (ND) of [C] is weaker than (ND) here.
* *Corollary 2(b).* Its new proof in version 10 of [C] uses Lemma 7.1(b). It also works here, because it needs only (6.3) with the constant \(C_\eta\) and small \(\mu\).

## 4. Optional improvements

1. *Items 10 and 19.* The dependence of \(\Xi\) on \(\eta\) can be avoided. Section 3 of [B] uses only bounds for \(|\lambda_j-j^2|\) and for the sums of the derivatives of \(\lambda_j\). By Lemma 2 both hold on all of \(\mathcal K_0\), with constants which do not depend on \(\eta\). Possible text: "(If in Section 3 of [B] one uses, in place of \(C_0\), a separate constant which bounds only these two quantities, then \(N_0\) and \(\Xi\) do not depend on \(\eta\).)" The same is possible for the definition of "fast" in A.4 of [C].
2. *Item 11.* No choice is needed with \(\mathcal W_\eta=\{v\in\mathcal V:|F(V_v)|\ge2^{-k}\}\), \(k\) the smallest natural number for which \(\mathbb P(\mathcal W_\eta)\ge1-\eta\). These sets are compact, because \(v\mapsto F(V_v)\) is continuous, and they increase to \(\mathcal V\setminus\mathcal Z\).
3. *Item 1.* After "which hold for every single potential" add "(with \(\|V\|_\infty\) in place of \(b_*\))".
4. *Item 14.* \(z_j\) is used also for \(j>N\); one could write "the numbers \(z_j=\sum_{i\le N}B_{ji}(V)e_i\), \(j\ge1\)". \(c\) can be taken real, since \(B\) is real.
5. *Item 15.* \(b^*\) and \(b_*\) are easily confused; another letter is safer. (3) is proved for the potentials \(V^{(N)}\); for the other elements of the ball the computation which gives (9) yields the same bound, also for \(B'\). Remark 3 could say so.
6. *Parallel places in version 10 of the note.* In Remark 3 of A.4 the reason of item 12 is still missing. In Remark 2 of A.4 the ambiguous sentence of item 13 ("so it is not surjective and hence not injective") is still there.

## 5. Numerical tests (evidence, not proof)

Script and output: `checks/wave-audit-c/check_changes.*`.

* **Items 1 and 4.** The double sum and the integral for \(E_{ji}\) agree up to \(4\cdot10^{-15}\), for three real potentials of size up to about 6 and for two complex values of \(s\). In all cases \(\sum_i|E_{ji}|\le5.5\,\log(j+1)/j\) for \(j\le60\).
* **Items 2 and 3.** The quotient formula holds up to \(5\cdot10^{-15}\). In the Hilbert–Schmidt norm the Cauchy–Riemann equations for \(E(V_s)\) hold up to about \(10^{-8}\), with derivatives of size \(0.25\).
* **Item 5.** For one \(V_1\) and \(G=3\), \(F(V_1+\sigma_k)=1.38,\ 3.37,\ 4.19,\ 4.43\) for \(k=4,16,64,256\), and \(F(V_1+S^*)=4.51\). The constant term has no influence.
* **Item 14.** At \(V=\frac38\pi^2\cos x\) the matrix \((B_{ji})_{i,j\le120}\) has the smallest singular values \(9\cdot10^{-16}\) and \(0.57\). With \(\varepsilon_j=\operatorname{sgn}c_j\) and \(|e_i|\le1000\) the smallest possible value of \(\max_{j\le N}|z_j-\varepsilon_j|\) is at least \(0.99\) for \(N=4,6,8,10,14\). Lemma 3 would need \(\frac18\).
* **Item 19.** For 1200 random pairs of points in a common box the distance was at most \(0.56\) times the bound. For \(\kappa_i=\frac12i^{-1.5}\), \(\kappa_i'=\frac15i^{-1.3}\), \(N=3000\) the first sum is \(4.96,\ 2.33,\ 0.78,\ 0.06\) for \(m_0=6,12,20,30\).

## 6. Limits

* I read items 6–9, 13 and 16–18, and Sections 1–4 of the addendum (Theorem A), only for the context and give no verdict on them.
* The proof of Lemma 4 did not change. I checked it in my first audit and did not derive it again.
* I did not open any report of another referee.
