*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 8 of the note (now `NOTE-PART-8.md` and `NOTE-PART-8-2.md`), Sections 42, 43, 45 and 46. Findings F1 to F7 are carried out in the published version of the note, F4 together with finding F3 of the second report, F5 together with a correction of the author, and F8 and F9 on the problem sheet. The optional simplification of the proof of Lemma 43.2 is not carried out. sha256 of the original report: d359853af4a09e393b9dcabc920ea0aacc1ea3d103a4e06dc6291e26de84682d.*

# Audit of Part 8 of P136, auditor 1: Sections 42, 43, 45, 46 and the sheet text

*31 December 2026. Written by an AI agent. No human has checked this report. I had no part in writing the text, and I looked for no other report on it.*

**Object.** The audited version of Part 8 of the note (66271 bytes, sha256 8534aa60…efba1) and the proposed text for the problem sheet (2004 bytes, sha256 a0b0239e…e19cc).

**My part.** Sections 42, 43, 45 and 46 line by line, and the sheet text. Proposition 34.1 is taken as given. I also read Section 44 twice, re-derived it by hand and tested it numerically, and found no error; the line-by-line verdict on it belongs to auditor 2.

## 1. Result

**The part as a whole: VALID WITH MINOR FIXES.** I found no gap, no false statement, and no wrong constant or exponent. Theorem 16 and Corollary 16.1 are proved, given Proposition 34.1 and Section 44. No constant is used before it is chosen, and none depends on something it must not depend on. The findings F1 to F9 concern credits, wording and two missing half-sentences. The credits (F4) and the sheet (F8, F9) should be corrected before publication.

| Statement | Verdict |
|---|---|
| Lemma 43.1 (a), (b) | VALID |
| 43.2, chains of modes, (43.3) | VALID |
| Lemma 43.2 | VALID |
| (F1), (F2) for the new F | VALID |
| Invariance of h_E and formula (43.8) | VALID |
| 45.1 and 45.2, parameters, slow variables, truncation | VALID |
| 45.3, hypotheses (A1) to (A4) | VALID WITH MINOR FIXES (F3) |
| 45.4, orbit, norm, actions, time | VALID |
| 45.5, change of J_2 | VALID |
| 45.6, limit of the initial values | VALID |
| **Theorem 16** | **VALID** |
| **Corollary 16.1** | **VALID** |
| 42.2, comments 2, 4, 5, 6, 7 | VALID |
| 42.2, comments 1 and 3 | VALID WITH MINOR FIXES (F1, F2) |
| Section 46 | VALID WITH MINOR FIXES (F4 to F7) |
| Sheet text | VALID WITH MINOR FIXES (F8, F9) |

## 2. Findings

**F1. 42.2, comment 3, the "elementary example". Minor.**
The text reports an example with the time ε^(-5) and says that it was not checked. An unchecked claim should not stand in a section "Results".

A count of powers agrees with it. Take the modes 12m, m, 10m, 9m (12³+1³ = 10³+9³), actions of size m^(-5), and a coefficient of size m, which (F1) allows. The resonance has the width ε^(1/2) m^(-9/2) in the actions. This is at least m^(-5) if m ≥ 1/ε, and the time is m⁴/ε. This count is not a proof.

What can be proved is the first half, and there is an open source for it: T. Kappeler, J. Kramer, *On number theoretic properties of the KdV frequencies*, Oper. Matrices 18 (2024), no. 3, 641–663, [doi:10.7153/oam-2024-18-38](https://doi.org/10.7153/oam-2024-18-38) (reprint on J. Kramer's page), formulas (2.13), (2.16) and (2.17), pp. 648–649. Replace everything from "The invariance (F2) excludes" to the end of the comment by:

> The invariance (F2) excludes the simplest mechanism, resonant terms of degree four. Let j = n stand for a factor ζ_n and j = −n for a factor ζ̄_n. There are no integers j₁, …, j₄ ≠ 0 with Σj_k = Σj_k³ = 0 and j_k + j_l ≠ 0 for all k, l, because (j₁+j₂+j₃)³ − j₁³ − j₂³ − j₃³ = 3(j₁+j₂)(j₁+j₃)(j₂+j₃) ([KKr], (2.16), (2.17)). Without (F2) only Σj_k³ = 0 is needed, and this has solutions, for instance 12³+1³ = 10³+9³.

**F2. 42.2, comments 1 and 3: facts quoted from 33.3 for another F. Trivial.**
|İ_n| ≤ Cε and the statements on J_0 and J_1 are proved in 35.3 for the F of Part 6. The argument is the same for the new F, but this should be said. Add to "(F1) and (F2)" in 43.3:

> As in 35.3, |İ_n| = ε|∂P/∂φ_n| ≤ ε|v|_0 |X_P(v)|_0. By Lemma 43.2 this is bounded by a constant which depends only on |v|_0 = ‖u‖_0, and ‖u‖_0 is constant by (F2). So comments 1 and 2 in 33.3 hold for the present F.

**F3. 45.3, (A2): the domain of (44.1). Minor, half a sentence.**
(44.1) holds only for |I| ≤ r_0. The text never says that κ_p is chosen with this in mind. Add after "|J̃(P)| ≤ C in ℓ²":

> We choose κ_p so small that κ|J̃(P)| ≤ r_0 for all P and all κ ≤ κ_p. So (44.1) can be used, and Φ_3 is smooth on ℝ^(2m+3).

The same choice serves J̃^∞ in 45.6. It depends only on p.

**F4. 46.3, credits for (44.5) and (44.28). Minor for the mathematics, but to be corrected before publication.**
The text says that no source was opened. Open sources exist, and I read them at these places:

- [KST] T. Kappeler, B. Schaad, P. Topalov, *Qualitative features of periodic solutions of KdV*, [arXiv:1110.0455v4](https://arxiv.org/abs/1110.0455v4), Remark 1.2 (p. 3): "In case u(0) is a finite gap potential, there are formulas, due to Its-Matveev [6], for the frequencies ω_n in terms of periods of an Abelian differential, defined on the spectral curve associated to u(0)."
- [KMo] T. Kappeler, J.-C. Molnar, *On the extension of the frequency maps of the KdV and the KdV2 equations*, [arXiv:1605.06690v1](https://arxiv.org/abs/1605.06690v1). The journal version has another title: *On the wellposedness of the KdV/KdV2 equations and their frequency maps*, Ann. Inst. H. Poincaré C 35 (2018), no. 1, 101–160, [doi:10.1016/j.anihpc.2017.03.003](https://doi.org/10.1016/j.anihpc.2017.03.003). I read the arXiv version.
  - Lemma 3.2 (p. 26) writes ∂H*/∂I_n as a sum of contour integrals around the gaps, with the square of the shifted quasi-momentum.
  - **Lemma 4.11 (p. 49) is (44.28)**, with R_n^(3) = (2/π)∫v³dλ, R_n^(5) = (2/π)∫v⁵dλ and 10H_0² = (5/2)(∫u²)². It is proved in the same way, by the residue of the sixth power of the quasi-momentum.
  - Formulas (7) and (9) (pp. 3–4) contain the quadratic terms of (44.26).

Replace "We have not opened a source for them; … The same holds for (44.28)." by:

> They are attributed to A. R. Its and V. B. Matveev in [KST], Remark 1.2 (we did not open the original paper). A formula for ∂H*/∂I_n by contour integrals with the quasi-momentum is Lemma 3.2 of [KMo]. We prove (44.5), because we need this form of the formula. (44.28) is Lemma 4.11 of [KMo]; the short proof is included for completeness.

**F5. 46.3, "Not in contradiction … see 38.3". Minor.**
38.3 gives as a reason that "the solutions tend to 0". This is no longer true in Part 8. The conclusion is right, but the reason has to be replaced:

> *Not in contradiction:* the KAM theorem ([HK], Theorem 4.1) has a fixed number n of open gaps and ε < ε_0(n); here the number of open gaps grows like log(1/ε). The averaging theorems ([HK], Section 4) concern typical data and times T_0/ε. Huang's theorem quoted in 38.3 concerns a fixed finite set A of open gaps and times T_0/ε, and its bound contains the square of the initial size of the other modes. For the solutions of Theorem 16 and a fixed A this size does not tend to 0 with ε. (The reason given in 38.3, that the solutions tend to 0, does not apply here.)

**F6. Head of the text, 45.4 and 46.3: references that a reader cannot follow. Editorial.**
- The list of corrections to Part 6, which the head names, is not in the published folder. The corrections are contained in the published `NOTE-PART-6.md`.
- The list of what is used from Part 6 omits formula (36.4) and its check in 36.3.
- "The agent who refereed Sections 33 and 35 to 38 of Part 6" fits none of the three published reports (A: Section 34; B: 35 and 36; C: 33, 37 and 38). Say who is meant.
- In 45.4, "0.70 ≤ μ_i ≤ 1.02 (34.2)" refers to Section 34.2, not to formula (34.2).

**F7. 46.2, item 2: "For them one needs cells of growing length". Trivial.**
Necessity is not shown. Write "With the present method one would need cells of growing length".

**F8. Sheet, the new item: quantifiers and notation. Minor.**
- "Every small κ" and "all small ε" hide that the thresholds depend on p, and on p and κ.
- "Fixed actions" should say that their numbers depend only on p.
- In (1) to (10) of the sheet ε is the size of the datum, so the item should say which ε is meant, as (12) does.

Corrected text:

```latex
\item \emph{KdV, a change that does not tend to $0$, for one nonlocal perturbation constructed for this purpose.} Here $\varepsilon$ and $L$ are as in (11). There is one analytic, translation invariant functional $F$, not local, such that for $u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_x\nabla F(u)$ on the circle, every integer $p\ge2$, every $0<\kappa\le\kappa_p$ and all $0<\varepsilon\le\varepsilon_0(p,\kappa)$ there is a smooth solution on $[0,T]$, $T\le\varepsilon^{-1}L^{C(p)}$, with $\|u\|_{H^p}\le C_p\sqrt\kappa$, along which certain actions, whose numbers depend only on $p$, change by at least $0.6\,\kappa$ and the third integral in (11) decreases by at least $\kappa^2$. So for this class a bound $o(1)$ for these changes up to the time $\varepsilon^{-1-b}$, $b>0$, uniform for smooth data in a ball of $H^p$ around $0$, is impossible. The solutions depend on $p$. Nothing follows for local perturbations.
```

**F9. Sheet, the text around the item. Minor.**
I compared with the sheet as published on 31 December (`main`, commit 7866aa63). Its paragraph "What remains open" is worded differently from the sentences in the proposed text, and it goes on with a sentence that is incomplete once the new item is there. It is enough to change two places:

- "In (11) and (12) the coefficients of the resonant terms are prescribed one by one" becomes "In (11) to (13) …".
- "The changes in (11) tend to $`0`$ like a power of $`1/L`$." becomes:

```latex
The changes in (11) tend to $0$ like a power of $1/L$; for KdV those in (13) do not, but for the cubic NLS we have not proved such a statement.
```

In "What this means for the question", after "by (11), already for single actions, that is, also in the weak topology", one can add "For KdV this remains true if changes of a small fixed size are allowed, by (13)." The label, the paragraph on the method and the list of proofs need the number (13) as well.

**Optional simplification (not an error), proof of Lemma 43.2.** Every monomial has degree 2 or 4 in each of its modes. So ∂P_ν/∂v_(±n) still contains a factor of the same mode n and is bounded by C(1+|v|\_0)^(10B)|v|\_(n). Then |X_(P_ν)(v)|\_p ≤ C(1+|v|\_0)^(10B)|v|\_p. The neighbouring blocks and the factors (4L)^(p+1/2)(3L)^(1/2) are not needed.

## 3. The delicate points

**(a) Section 43.**
- *Lemma 43.1.* The product Π(1−T_(2^i h)) and the integral formula are right. The arguments stay in [x_0, x_0+(B−1)h], and Cauchy's estimate gives the stated constant.
- *Disjoint modes.* n = 2^ν(2i+1) and i = jL+c with 0 ≤ c < L are both unique, so different chains and different blocks have no common mode. I also checked this exactly for 18066 modes of four chains.
- *One F for all p.* a_ν = exp(−100B_ν²) dominates (1+R)^(10B_ν+2)(4L_ν)^(p+1) for every R and p. So the series for P and X_P converge uniformly on bounded sets of the complex spaces h^0 and h^p. F does not depend on p; the index p only selects the chain ν = p−2.
- *Translations.* (F2) needs only (43.3) with k = 1.
- *Invariant subspaces.* Each monomial with a mode outside E has degree at least 2 in such a mode. So its gradient vanishes on h_E, and exactly the terms of (43.8) remain. Checked exactly, too.

**(b) 45.1 and 45.2.**
- *Order.* p fixes ν, r, B, L, M and a. Then come κ_p and κ, then ε_0(p,κ) and ε, then ℓ, ρ, u, w, Λ, then m, then K. There is no circle: m is defined with ℓ^15, not with K^15, and K ≤ ℓ follows.
- *Slow variables.* The signs in (45.3), the factor 24Bκ, the relation J^0 ⊥ Δ(P) and the powers of κ in (45.6) are right.
- *Truncation.* Along the orbit |P_k| ≤ 1.02ρ_k + 0.02ρ_k = 1.04ρ_k < 1.1ρ_k. So the truncated and the true Hamiltonian agree, up to a constant, in a neighbourhood of the orbit. The actions stay above 3.9κρ_j.

**(c) 45.3 against the printed hypotheses of Proposition 34.1.**
- *(A1).* All factors J̃_n lie between ρ and 9. This gives u ≤ U_j ≤ Λu and w ≤ W_j ≤ Λw on the whole space. Also w ≤ u, since w/u = (κρ)^(2B).
- *(A2).* By Proposition 44.3 the first derivatives of the V_3 term are at most Cκ^(1/2)ρ_k. Its second derivative is a matrix of norm at most Cκ plus a diagonal matrix of norm at most Cκ^(1/2); here the factor ρ_k cancels the ρ_k^(-1) from the truncation. The terms U_j and W_j contribute at most CKΛuρ^(-2) ≤ Cε^(1/2). All constants depend only on p, so quasi-convexity is uniform in m.
- *(A3).* |∂_P V| ≤ Cρ^(-1)V and V ≤ 6KΛu.
- *(A4).* r_e = (κρ)^(B/2) ≤ ℓ^(-2). The last condition is the choice of m.
- *"As in Part 6".* This is used for the properties of F (35.1, 35.3), the slow variables (36.4), the way back to u (36.6), the end directions v_0 and v_N (36.7) and uniqueness (36.8). At each place it is the same argument with the changes that the text states. X(0) = 0 is in 34.6, so (45.11) is justified.

**(d) 45.4.**
- *(i)* Σ(j+1)^(2p+1)ρ_j < ∞, because 2p+1−M = −2. The mode b_m contributes at most CK^(2p+1)κρ, which tends to 0. So the bound is uniform in ε.
- *(ii)* All n in N_p = S(Y_0) change by at least 2(0.33−0.02)κ = 0.62κ. N_p depends only on p, not on ε or κ. The true size is 0.7385κ, see Section 4.
- *Time.* 30 + 20BM + 5BM + 1 = 25(2p+3)4^(p+1) + 31 = C(p). Conversely, |X'| ≤ 1.02 and the first coordinate of X(σ_1) is (N+1)2π2^m ≥ π4^m, so σ_1 ≥ 3·4^m. Hence εT_ε → ∞ in this construction, and there is no conflict with results for times T_0/ε.

**(e) 45.5.** The hypotheses of Lemma 44.4 are those of Proposition 44.3 and hold for all t. The linear part Σ(2πn)⁵I_n is constant because r ≥ 5, and ∫u² is constant. The sign is right: P_(y0)² and P_(y1)² grow, the P_(dj)² decrease, and the first effect is larger. All numbers in the paragraph are right (164/27, 1.48, 3.48, 14, 2/3, Q ≥ 10⁶). For p = 2 the change is −1.86·10⁹κ² + O(κ^(5/2)), so "at least κ²" is correct and very generous.

**(f) 45.6 and Corollary 16.1.** The strict convexity argument is right, also in ℓ². P_0 → P*, the point P* is unique, and dominated convergence gives the limit in h^p. In the corollary 0.6κ ≥ κ² because κ ≤ 1/2. Existence on [0,T] is part of Theorem 16, and uniqueness is 36.8.

**(g) 42.2.**
- *Quotations.* I compared them word by word: Kuksin's (4.8) and Problems 7.5 and 7.6 (ETH preprint, pp. 17 and 22), Huang–Kuksin (4.1), Section 4.6 and Problem 4.18 (arXiv:1309.1597v2), and Kappeler–Maspero–Molnar–Topalov, Theorem 1.1 (arXiv:1502.05857v1). They are correct.
- *Comment 4* is right: Σj^(2p'+1−2p−3) diverges exactly for p' ≥ p+1/2.
- *Comment 6* is right: the lowest degree is 2·64+2 = 130, and each such monomial has 65 different modes.
- *Theorems 14 and 15* of Part 7 are cited as they are stated in the published Part 7.
- *No contradiction* with KAM or averaging (F5), nor with Nekhoroshev estimates in finite dimension: the number of degrees of freedom grows like log(1/ε), and the exponent in those estimates tends to 0.
- *The limits* (F constructed, F not local, Problems 7.5 and 7.6 not decided, solutions depend on p) are all stated, in the text and on the sheet.
- *Strength.* Apart from F1, F7 and F8 no claim is too strong. A stability whose threshold for ε depends on the datum is not excluded, and the text does not claim this.

**(h) Credits and literature.** See F4 to F6 and Section 6.

## 4. Second derivation of the critical step: (ii), and (iii)

I consider the amount of the change to be the most critical step. The text gets it componentwise from Proposition 44.3. The following argument uses only the distance of h from ½|P|², and it gives the exact limit. (Proposition 44.3 is still needed for the existence of the orbit and for the positivity of the actions.)

Let η = sup_P |h(P) − ½|P|²|. By |V_3| ≤ C|I|³ and (45.6), η ≤ Cκ + Cε^(1/2). Let e_i = v_i/|v_i|.

*Step 1: |P_i − e_i| ≤ (6η)^(1/2).* P_i maximizes P·e_i on {h ≤ ½}. This set contains the ball |P|² ≤ 1−2η, so P_i·e_i ≥ (1−2η)^(1/2) ≥ 1−2η. It is contained in the ball |P|² ≤ 1+2η. Hence |P_i − e_i|² = |P_i|² + 1 − 2P_i·e_i ≤ 6η.

*Step 2: the orbit.* By (34.4), |P(σ) − e_i| ≤ (6η)^(1/2) + δ_* for τ_i ≤ σ ≤ τ_(i+1).

*Step 3: the actions.* v_0 = (2^(-j); 0) has |v_0|² → 4/3, and v_N = (2^(-j); ½, ½, 0, …) has |v_N|² → 11/6. So P_(y0) goes from 0 to ½(6/11)^(1/2), up to O(κ^(1/2)) + o(1) as ε → 0. For n in S(Y_0) the action is I_n = κ(6 ± 2P_(y0)). Therefore

> |ΔI_n| = (6/11)^(1/2) κ + O(κ^(3/2)) + o(1)κ = 0.7385κ + …

for every n in N_p. The same holds for S(Y_1). On S(D_j) the change is 0.2550·2^(-j)κ. Half of the actions in N_p increase and half decrease, according to the Thue–Morse sign. This confirms 0.6κ.

*Step 4: J_2.* By |P_k| ≤ 1.04ρ_k, |(e_i)_k| ≤ ρ_k and the Cauchy–Schwarz inequality,

> |Σ N(S_k)(P_k² − (e_i)_k²)| ≤ 2.04 (Σ N(S_k)² ρ_k²)^(1/2) |P − e_i| = O(κ^(1/2)) + o(1).

The sum converges, because N(S_k)²ρ_k² ≤ C(j+1)^(4−2M) for large j and 2M ≥ 14. With the components of e_0 and e_N this gives the bracket of 45.5 with the same main term, (6/44)(N(Y_0)+N(Y_1)) − (9/44)Σ4^(-j)N(D_j).

## 5. Numerical tests

These are tests, not proofs. The scripts are in the folder `checks/part-8-a`.

**The reduced system** (`orbit.py`). This is the boundary value problem from g_0 to g_(N+1) for a system of the form (34.2). "Full" means amplitudes that depend on P, the truncation, and a non-quadratic h, all with toy coefficients. The prediction for small κ and large m is 0.7385κ.

| m | (u, w) | system | P_(y0), start → end | change of I_n, n in N_p |
|---|---|---|---|---|
| 2 | (0.15, 0.05) | constant amplitudes | 0.017 → 0.359 | 0.68κ |
| 3 | (0.15, 0.05) | constant amplitudes | 0.002 → 0.366 | 0.73κ |
| 3 | (0.04, 0.015) | constant amplitudes | 0.013 → 0.362 | 0.70κ |
| 3 | (0.02, 0.01) | constant amplitudes | 0.020 → 0.359 | 0.68κ |
| 4 | (0.02, 0.006) | constant amplitudes | 0.006 → 0.366 | 0.72κ |
| 2 | (0.15, 0.05) | full | 0.038 → 0.351 | 0.62κ |
| 3 | (0.02, 0.01) | full | 0.022 → 0.351 | 0.66κ |
| 4 | (0.02, 0.006) | full | −0.013 → 0.348 | 0.72κ |

On the full orbits the energy is ½ within 1.4·10⁻⁴ (m = 2), 1.5·10⁻⁶ (m = 3) and 8·10⁻⁶ (m = 4). Two further full runs for m = 3 did not reach the end of the continuation: (0.04, 0.015) stopped at 90%, and (0.15, 0.05) was cut off at 42% by my time limit.

These runs only illustrate the mechanism. The hypothesis (A4) needs m ≥ 303. In the toy runs u is not small compared with ρ_k², so the truncation is active in the last groups (|P_k|/ρ_k up to 2.2); under (45.2) this cannot happen.

**The other tests.**
- `check_reduction.py`: the original system (35.1) against the reduced equations (45.4) and (45.6), for a short chain and a toy V_3. Relative agreement 10⁻²⁶ or better.
- `a2_test.py`: the estimates (45.8) with the **true** V_3 of KdV on the actual chain for p = 2 (321 and 449 modes, κ = 10⁻² and 10⁻³), also where the truncation is active. The first derivatives are at most 1.2·10⁻⁴κ^(1/2)ρ_k, and the second derivative has norm at most 3·10⁻⁴κ^(1/2). Finite differences of V_3 agree with (44.5) to about 5 digits or better.
- `freq_chain.py`: (44.15) on the same chain. The quotient |S_k·∂V_3|/(κ^(3/2)ρ_j) is at most 0.24 and does not grow with j or m.
- `freq.py`: (44.5), (W4) and (44.28) against direct computations with the discriminant, for five potentials.
- `checkJ2.py`: an exact Birkhoff normal form, independent of Section 44. It gives the quadratic part (5/2)(∫u²)² − 40π²Σn²I_n² of J_2 for nine sets of modes.
- `check43.py`, `check45.py`, `check_second.py`: checks of Section 43, of all numbers in 45.4 to 45.6, and of Section 4 of this report.

## 6. Literature

- I searched arXiv and the web on 31 December 2026. I found no earlier result with changes of a fixed size for Hamiltonian perturbations of KdV of size ε. This agrees with [HK], Section 4 (p. 17), where the authors say that there are no rigorously proven instability results for the perturbed KdV.
- To add: [KST] and [KMo] (F4) and [KKr], the paper of Kappeler and Kramer in F1, of which I read Section 2.
- G. Huang, [arXiv:2610.34601](https://arxiv.org/abs/2610.34601). I read v2 up to Theorem 2.2, and of v3 the abstract and part of Section 1. It is consistent with Theorem 16 (F5).
- B. Yu, Y. Li, arXiv:2610.29307v1, is already cited in Part 6; the linear frequencies are constructed there as well.
- J. Bourgain, V. Kaloshin, J. Funct. Anal. 229 (2005): I read only the abstract. It concerns finite dimension.

## 7. What I did not check

- The proof of Proposition 34.1 was taken as given. I re-read 34.1, 34.2 and 34.4 to 34.6 only to see that they are used correctly.
- `check8.py` was not among the files.
- The original papers of Its–Matveev and of Prouhet were not opened.
