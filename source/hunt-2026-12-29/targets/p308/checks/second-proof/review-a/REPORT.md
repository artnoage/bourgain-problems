*Report of an AI agent that read a draft of `SECOND-PROOF.md` at the request of its author. Its remarks are worked into the final text; the numbers of lines refer to the draft, which is not included. No human has checked it. sha256 of the original report: 0ce29f208168fa9a9b5af09d4094e03e71771920d275aee330d18b1e5656be2e.*

**Verdict.** I found no genuine error in Sections 1–6. Seven steps need one to three more lines, supplied in (B). B1 and B2 matter most; the rest are routine. None of them changes a result or the order of choices in Section 12.

I re-derived every formula by hand and tested the quantitative ones numerically. Line numbers refer to `RESULT_draft.md`.

## (A) Genuine errors

None found.

## (B) Incomplete justifications

**B1. Invertibility with open roots (1.3, line 40; used from 5.6 on and in Section 11).**
- *Gap.* 1.3 treats entries with negative imaginary part as fixed. An open root has the entry \(c(\varphi)-i\sigma-E\), and \(c(\varphi)\) is a function of \(V_{I^\flat},V_{F'}\) of the same cell. Conditioned on it, these potentials have no density, so 1.3 does not cover \(\mathcal L_\Lambda\).
- *Repair.* Let \(P_o\) be the set of open roots.
  - Without \(P_o\), all remaining random real parts have a joint density (5.4, 5.6), so \(\mathcal L_{\Lambda\setminus P_o}\) is invertible a.e. by 1.3.
  - The Schur complement of \(\mathcal L_\Lambda\) on \(P_o\) has \(-\operatorname{Im}\ge\sigma\), because \(\operatorname{Im}(\mathcal L_{\Lambda\setminus P_o})^{-1}\ge0\). So it is invertible for all values of \(c\), and hence \(\mathcal L_\Lambda\) is too.
  - The same argument covers the submatrices used later.

**B2. Constants that must not depend on \(h_1\) (5.1, 5.4, Lemma 5.1; lines 152, 163, 172).**
- *Gap.* By 5.1, \(K\) may depend on \(h_1,h_0\). But "\(\le Kh_1\) for \(h_1\) small enough" and "\(\frac K{h_1}|[V_b^0-Kh_1,V_b^0+Kh_1]\setminus\mathsf A|=o(1)\)" need \(K\) independent of both. Section 12, item 3, asserts this, but it is never argued.
- *Repair.* The claim is true.
  - On \(\mathcal W_0\), \(|\varphi_b|\ge\frac12|\varphi^0_b|\) and \(\|Z^\sharp-Z^0\|\le K_0h_0\le K_0h_1\), with \(K_0\) depending only on \(\mathsf C\) and (5.1).
  - So on the convex set \(\mathcal W_0\) the differential \(-\operatorname{diag}(\varphi_b^{-1})M_{F'F'}(\varphi)\) is uniformly close to the fixed invertible matrix \(-\operatorname{diag}((\varphi_b^0)^{-1})M^0_{F'F'}\).
  - This gives injectivity, the Jacobian bounds and the bound on \(M_{F'F'}^{-1}\). The constants depend only on \(Z^0,\varphi^0,V^0_{\mathsf C}\), (5.1) and, in Lemma 5.1, \(a_1\).
  - Using the \(K^\natural\) of Section 8(B) already in 5.4 would settle it.

**B3. Hypothesis of Lemma 3.3 not secured (5.6, line 178).**
- *Gap.* Lemma 3.3 assumes \(\omega(h)\le\frac1{100}\). The choice \(C_1(\omega(h)+(w/h)^{1/2})\le\varepsilon\le\frac14\) with \(C_1\ge1\) gives only \(\omega(h)\le\frac14\).
- *Repair.* Take \(C_1\ge100\) and delete the hypothesis. If \(\omega(h)>\frac1{100}\), then \(\varepsilon\ge1\), and the first inequality is just Cauchy–Schwarz for the probability density \(f\).

**B4. Lemma 4.3, Step 4 (lines 138–142).**
- Measurability of \(\mathcal B_{il}\) needs \(\mathsf A_0\) to be Borel, because a Lipschitz preimage of a Lebesgue set need not be measurable. Choose Borel representatives of \(a\) and \(\mathcal A^+\).
- Step 3 is applied at \(v_i=X_i(\eta)\), which needs \([v_1-r,v_1+r]\subset[E-4,E+4]\). This holds for large \(R\), since \(v_1\in(E-4,E)\), but it should be said.

**B5. Lower bound for \(Z_w\) (line 80).** It is stated without proof. Since \(P_w\) is radially decreasing, \(\int_{|v-v_2|\le h}P_w(v-v_2)\,|1-b/b(v_2)|\,dv\le\omega(h)\). Hence \(Z_w\ge(1-\omega_1)\big(1-\frac{2w}{\pi h}-\omega(h)\big)\ge1-2\omega_1\) once \(\frac{2w}{\pi h}+\omega(h)\le\omega_1\).

**B6. Reduction to \(\mathsf A_0\subset(E-4,E)\) (line 102).** Part (c) of Lemma 4.3 must be transported too. One has \(\operatorname{diag}(V_{\mathsf C})-Z^0[V]=-U\big(\operatorname{diag}(2E-V_{\mathsf C})-Z^0[2E-V]\big)U\). So the kernel is multiplied by \(U\), and \(U_0=1\) keeps \(\varphi^0_0=1\).

**B7. Density bound \(K^{n_0}\sigma^{-1}\) (line 174).** The reason given covers only the sites of \(I^\flat\). Add:
- for \(F'\): the Jacobian bound and \(|\mathcal W|\ge\frac78|\mathcal W_0|\);
- for the root: \(f_c\le\frac2{\pi\sigma a_1}\);
- for the ring: \(f\le\frac1{\pi w(1-2\omega_1)}\).

## (C) Small slips

1. **1.2 and line 48.** Read literally with the entry \(V_x-E-i\sigma_x\) of 1.1, the \(\zeta\) of (1.2) at a port contains \(+i\sigma_x\). Lemma 2.1 means \(\zeta=E+p^TG^\circ p\). Say in 1.2 that the entry at \(y\) is \(v-E\), with \(v\) possibly complex.
2. **Lemma 2.1.** \(f_x\) is a density in (2.1) but the value of \(f\) at \(x\) in (2.2) and in the proof.
3. **Lemma 3.2.** It allows \(\omega_1=\frac12\), for which (3.2) is void.
4. **Lemma 4.1.** \(C,c\) depend on \(\mathsf A_0,\varepsilon\), against Section 1. \(K\) is also the number of repetitions. \(\theta_0\) is an angle here but the constant of Lemma 3.2 elsewhere.
5. **Lemma 4.3.**
   - In Step 2, \(V\) in \((V^1-V)\psi\) is undefined; it should be \(\tilde V1_{\mathsf C^c}+v1_{\mathsf C}\).
   - In Steps 3–4, \(v_1\) is both the density point and the first variable of \(\mathfrak M\) and \(m\).
   - The 9 in Step 2 could be 5, and the 13 in Step 3 could be 12 (both harmless).
6. **5.4.** \(M^0\) is not defined; it is \(\operatorname{diag}(V^0_{\mathsf C})-Z^0\).
7. **(L), line 216.** "\(c=c(\varphi^0)\) small" collides with the function \(c(\varphi)\) of 5.4.
8. **5.1 and 5.7.**
   - \(K\) is said to depend on objects of Sections 3–5 only, but in the proof of (7.5) it depends on \(s_2\) and \(c_0\). Section 12 has the right wording.
   - \(c_0\) is said to be chosen "in Sections 7, 8", but Section 8 puts no condition on it.
   - Say that the conditions "\(c_0\) small" involve only constants independent of \(c_0\). This is true.
9. **(6.3).** It holds for \(v\ne\zeta^\circ\) and \(\mathsf b\mathsf R(v)\ne1\), so at most two real \(v\) are excluded (harmless).
10. **Numbering.**
    - 5.1 and 10.2 each name a subsection, an equation and a lemma; 3.3 names a subsection and a lemma; there is no subsection 3.2.
    - In 11.8 (line 419), "(10.2)" for the factor \(K_3W^2\) means the subsection, not the equation.
    - In 5.6, \(v_2\) comes from subsection 3.3, not Lemma 3.3.
11. **Double use of letters.** \(G^\circ\) (Lemma 2.1 and Section 6), \(\Lambda\) (set of sites and constant in Proposition 7.1), \(\eta_0\), \(p\).

## (D) Verified completely, considered correct

With the repairs above:
- **Sections 1–2:** (1.1), (1.2), 1.3 for fixed complex entries, unitarity of \(S\), Lemma 2.1 with (2.2).
- **Section 3:** Lemmas 3.1, 3.2, 3.3, the "good points", (3.2).
- **Section 4:** Lemmas 4.1, 4.2, 4.3.
- **Section 5:** all claims of 5.2–5.7, Lemma 5.1.
- **Section 6:** the opening identities, Lemma 6.1 (i)–(iii), Lemma 6.2, (P), (L).

Numerical support:
- **Lemma 2.1:** in 3000 random systems all formulas agree up to rounding (worst \(2\cdot10^{-6}\), near a resonance). (2.1) is never violated, and the two sides can be equal.
- **Lemma 3.3:** I tried 444 linear programs plus explicit near-extremisers. The largest value of \(\frac{|\mathbb E\mathsf X|^2}{\mathbb E|\mathsf X|^2}\big/\big(\omega+(w/h)^{1/2}\big)\) was 0.78. The order \(\omega\) is sharp.
- **Lemma 4.3:** \(|\det DX^{(l)}|=p_l\) to \(2\cdot10^{-8}\), and \(\partial w/\partial V_y=-\eta_y^2\) to \(4\cdot10^{-9}\).
- **Section 6:** I used strips with \(W=2\ell+7\), \(\ell=5,\dots,8\), and random, resonant or very large exteriors. The formulas hold to about \(4\cdot10^{-10}\) (\(|dg/dv|\), by finite differences, to \(10^{-4}\)). The largest \(\|\Xi_*\|/(Ne^{-2\nu\ell})\) was 15.0, 10.5, 6.3, 6.3, so it stays bounded.
- **B2:** the constants of 5.4 are stable for \(h_1=10^{-2},\dots,10^{-5}\).

**Not verified:**
- I took the classical theorems (Fatou, Rellich, Rademacher, area formula) as known.
- I did not check the theorem quoted in 10.4.
- I read Sections 7–11 only to see whether the lemmas above are used within their hypotheses. I found no mismatch, but this is not a referee check of those sections.

The test scripts `t1_sec12.py` to `t7_small_points.py` are in `review-a/`; I changed nothing outside that folder.
