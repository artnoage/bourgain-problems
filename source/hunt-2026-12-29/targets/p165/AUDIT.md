*Written by an independent AI agent (Grok Bot using Grok Build) about version 3 of the proof, a working text of 30 December 2026 with the sha256 given below; line numbers refer to that text. The additions F1 to F6 are made in `RESULT.md` in this folder, which has a new heading and is otherwise the same text. No human has checked the proof or this report.*

# Audit of P165: Gibbs dynamics of the defocusing NLS on the line beyond the quintic power

Referee report, 30 December 2026.

**Object.** `RESULT.md`, version 3, sha256 `7397016b26e1e7fc9e8ab693957ef1badc1cfbd5f824e7c7ccc9500f0c93c022` (hash checked on my copy and on the shared file). Line numbers are lines of this file.

**Basis.** B. Bringmann, G. Staffilani, arXiv:2505.22478v2 (22 December 2026), called BS. I used the arXiv PDF and the LaTeX source of v2.

Symbols are those of the text: Λ = log R, 𝓛(x) = log(R+|x|), g = 2(p−1)/(p+3), γ = min(1, p−1), θ = Λ^{−3/4}, D_0 = exp(Λ^{1/4}).

---

## 1. Verdicts

| Theorem | Content | Verdict |
|---|---|---|
| A | 1 < p ≤ 21/4: the periodic solutions converge almost surely with a rate, for every coupling with (0.1); the limit solves (NLS) and has law μ at every time | **VALID** |
| B | 5 ≤ p ≤ 21/4: bound for the time average of the maximum of \|u_L\|^{p−1} over an interval of length exp(Λ^{1/4}) | **VALID** |
| C | all p > 1: (0.4) and (0.5) imply the conclusion of Theorem A | **VALID** |
| D | uniqueness in the class X for all p > 1; for 1 < p ≤ 21/4 a measure preserving flow on a Borel set of full measure, and a limit that does not depend on the coupling | **VALID** |

I derived every formula and every estimate of the text again, in several separate passes. I found no gap, no false statement and no wrong exponent. Nothing had to be repaired.

The proofs rest on four quoted facts, (Q1)–(Q4). They are quoted correctly and with all hypotheses, and their proofs in BS do not use p ≤ 5 (Section 6).

The findings below concern wording and literature. None of them changes a statement or a step of a proof. F4 should be done before the text is made public.

---

## 2. Findings

**F1. Lemma 2, proof of (G2), lines 180–181. Cosmetic.**
For |x| ≤ 2^k R and |x−y| ≤ 1 the point y can lie just outside the box [−2^k R, 2^k R]. The next box contains both points and the bounds hold for all k at once, so the argument is right.
*Text to add:* "For (G2) use the box with k+1 in place of k; it contains x and y, and log(2^{k+1}R) ≤ 2 log(2^k R)."

**F2. Lemma 0 and the use of (Q1), (Q2) for p > 5, lines 101–135. Cosmetic.**
BS prove Prop. 4.2 with the remark that the law of the whole process u_L is invariant under translations in time. For the new powers this must come from Lemma 0. It does, but the text does not say so.
*Text to add at the end of Lemma 0:* "The solution in (b) is an almost sure limit of continuous functions of φ. So u = S(φ) with a Borel map S on a Borel set of full μ_L-measure. If Law(φ) = μ_L, then (a) and (b) give u(t_0+·) = S(u(t_0)) almost surely. Hence the law of the process u is invariant under translations in time, as used in BS, Section 4."
(The laws at single times would also suffice, because the four moment bounds in the proof of BS Prop. 4.2 use only these.)

**F3. Proposition 8(d), estimate (4.12), lines 349–350. Cosmetic.**
The terms CR^{−5} come from the region |x| > R². The pointwise bounds used there are not written down.
*Text to add:* "On |x| > R² we use |w_h|+|W|+|W_x| ≤ C𝓛 and |f_h|+|𝒦f̄_h| ≤ C𝓛^{p+1}, together with ∫_{|x|>R²} σ𝓛^m ≤ C_m R^{−7}."

**F4. Section 8, "New and not new", lines 420–427. The novelty claim is incomplete; should be added.**
Weak solutions with invariant law were already known for p > 5, and the text does not say so.

- J. Bourgain, Comm. Math. Phys. 210 (2000), 605–620. The abstract, as quoted on the problem sheet P165, says: "For all p<∞ weak solutions are typically Hölder continuous on bounded space-time regions." (His p is our p+1.) I could not read the paper itself.
- F. Cacciafesta, A.-S. de Suzzoni, arXiv:1512.02069v3 (12 February 2019), Theorem 1: a random weak solution X(t) whose law does not depend on t, for a class of equations on the line. Their Assumption 1 (V ∈ C², polynomial growth) covers |u|^{p−1}u for p ≥ 3. In Remark 1.1 they say that the solution is possibly not unique.
- BS, Section 1.2, say that such methods give only convergence in law of a subsequence.

*Text to add:* "Weak solutions of (NLS) on the line whose law at every time is the Gibbs measure were known for p > 5 (Bourgain 2000, abstract; Cacciafesta–de Suzzoni, arXiv:1512.02069v3, Theorem 1). Such methods give convergence in law of a subsequence (BS, Section 1.2), but not convergence of the whole sequence u_L, uniqueness, or a flow. New for 5 < p ≤ 21/4 are the almost sure convergence of the whole sequence with a rate and for every coupling with (0.1), the uniqueness of the limit in X, and the measure preserving flow."

**F5. Section 8, last bullet, line 427. Update.**
The search page of hexagonmath.org now works without a sign-in. I used it on 30 December 2026 and found no paper on this problem. The bullet can be updated with Section 8 of this report.

**F6. Section 8. Optional.**
BS, Remark 1.5, refer to a Lean formalization by B. Bringmann (github.com/bbringmann/NLSInfiniteVolume, commit b7735c1). It contains BS Theorem 1.1 for 3 ≤ p ≤ 5, BS Theorem 1.3 and the coupling for all p > 1, and the periodic flow for 3 ≤ p ≤ 5. One sentence on it would be useful. Lemma 0 for p > 5 is not covered there.

---

## 3. Line-by-line check

### (a) Lemma 0 (periodic flow, all p > 1): correct

- *Normalization.* The law of Π_Mφ has density ∝ exp(−½∫(|v|²+|v_x|²)), so μ^{(M)} ∝ exp(−½∫|v|² − H)dv, and the truncated equation is iv_t = ∇H.
- *Uniqueness.* It uses only |f_p(z)−f_p(z')| ≤ p(|z|+|z'|)^{p−1}|z−z'|, Duhamel's formula for the Fourier coefficients, and Gronwall in L².
- *Truncated flow.* H is C² for every p > 1. So the vector field is C¹ with divergence 0, mass and energy are conserved, and Liouville's theorem applies.
- *Exponents* (r = 48, κ = 1/50). The supremum in t gives −(r−1)/2 + 3/2 = −r/2 + 2. The Hölder norm in t adds (2r−2)κ' = 1.92, with κ' = 48/2350 < 1/48. The supremum in x adds 1. The total is at most −r/2 + 5 = −19. The r-th root is N^{−19/48} ≤ N^{−1/3}, and N^{−1/3+1/50} is summable.
- *Gibbs and Gaussian measure.* P([v]_* > B) ≤ P(ρ_M < ε) + Cε^{−1}B^{−r} is right because ρ_M ≤ 1 and Z_M ≤ 1. Convergence is proved under g_L and passes to μ_L, which has a density with respect to g_L.
- *Convergence and invariance.* The source term (Π_{M'}−Π_M)f_p(v) is O(M^{−κ/2}) in L². The invariance passes to the limit by dominated convergence.

### (b) Good event and its probability: correct

- *Lemma 1.* The symbol of P_{>K} vanishes for |ξ| ≤ K, so ξ²m² + K²(1−m)² ≤ ξ². For s ≤ 1/8 the quadratic part of W_s is ≥ (1/4−s)∫|φ_x|² ≥ 0. For s ≤ 1/(2(p+1)) the rest of W_s is convex and even. So Brascamp–Lieb applies with the Gaussian ∝ e^{−q/4}, and E Q ≤ CK|{χ≠0}|. The integration in s and the limit M → ∞ (Fatou, dominated convergence) are right.
- *Union bound.* Each point lies in at most 5 of the intervals c**, and Kℓn_* ≤ Λ^{7/10−1/3+3/5} = Λ^{29/30}. There are at most 7R² windows, at most exp(2Λ^{17/20}) ≤ R families in each, and at most TR^{200}+1 times. So the failure probability is ≤ R^{−20} for large A_0.
- *All times.* Invariance is used only at the fixed times of the grid. Between grid times (G2) changes u by at most CΛ^{1/2}R^{−40}, each Y_c by at most R^{−30}, and the sum by at most 1.
- *Period.* L' ≥ 4R² gives [−4R²,4R²] ⊂ (−πL',πL'), so no cell is counted twice.
- *(2.1)* is right for all N ≥ 1, including the part |z| > 1.

### (c) Theorem B: correct

- *Lemma 3.* The forcing is the commutator of P_{≤K} with the nonlinearity f(z) = |z|^{p−1}z: F = P_{≤K}f(u) − f(v) = P_{≤K}(f(u)−f(v)) − P_{>K}f(v). The first part is the effect of the high frequencies. Both parts are ≤ CΛ^g K^{−1}Y_c^{1/2} in L²(c*), up to O(Λ^{−∞}); the tails are negligible because Kℓ ≥ ½Λ^{11/30}. The bound L_1 for v_t uses 2p/(p+3) ≤ 14/11 < 1.3 and the sum of N^{3/2+δ}Λ^{1/2} over N ≤ K.
- *Lemma 4 (Morawetz in one cell).* I derived ϱ_t, j_t, 𝒯, G and the formula for dℳ/dt with the forcing F. I checked each error term: the cut-off terms ℓ^{−1}ME and ℓ^{−3}M², the ϱ_yy-term after integration by parts, the terms with F, and |ℳ| ≤ M^{3/2}E^{1/2}. The step ℓ^{−2}M^{3/2}E^{1/2} ≤ ½(ℓ^{−3}M² + ℓ^{−1}ME) is right. Under v ↦ λ^{2/(p−1)}v(λx,λ²t) every term of the lemma scales like λ^{(9−p)/(p−1)}, as it must.
- *Lemma 5.* Both cases (|f| stays above m/2, or it drops) give m^{(p+3)/2} and m^{(p+7)/2}.
- *Intervals J.* A short J is first enlarged to an interval of length exactly θ inside [0,T], which is possible because θ ≤ 1 ≤ T. No J is cut at the ends.
- *Step 1 (number of cells).* The life-time τ = A_1/(2L_1) is ≤ θ/2 by E3. During this time Y_c ≥ cA_1^{(p+3)/2} by Lemma 3(a), Lemma 5(i) and E4. With (G3) this gives n_* ≤ CΛ^{−3/4+1+l_1−(p+5)a_1/2}, which contradicts E2.
- *Step 2.* (3.1) needs only (p+7)/2 > p−1, that is p < 9.
- *Step 3.* I derived the five powers again from E ≤ CŶ, M ≤ Cℓ^{(p−1)/(p+1)}Ŷ^{2/(p+1)} and ‖F‖ ≤ CΛ^gK^{−1}Ŷ^{1/2}. Case (i) uses p ≥ 5, so that (p+7)/(2(p+1)) ≤ 1. It stands at the two end points and has no factor θ; the other four have the factor θ. All five are below the target exponent by E5.
- *Step 4.* |u|^{p−1} ≤ C(|v|^{p−1}+V_1) by Lemma 3(d). The constant is absorbed by Λ^{−1/1000}.
- *Arithmetic at both ends:* Section 5.

### (d) Theorem C and Proposition 8: correct

- *Equation for w.* (4.2) agrees with BS (5.2)–(5.4). The functions |z|^{p−1} and |z|^{p−3}z² are homogeneous of degree p−1 and smooth away from 0. So |q(z)−q(z')| ≤ C(|z|+|z'|)^{p−1−γ}|z−z'|^γ with γ = min(1,p−1). This covers 1 < p < 3 and powers p > 5 that are not integers.
- *Weight e^{−φ}.* Put Γ = 4pΓ_0. Then Θ ≥ 2|b| for |x| ≤ R², 0 ≤ φ ≤ Γ and |∂_xφ| ≤ CΓ/D_0. The points z in the definition satisfy |z| ≤ 2R², which is exactly the range of (4.6). Also e^Γ ≤ 2N^{γ/50}.
- *Commutator of e^{−φ} with the frequency projections.* None occurs. The weight e^{−φ} is used only for w_l = P_{≤N}w, which satisfies its own equation. The part w_h, with frequencies up to R, carries only σ. The error g_l is measured in the larger norm ‖·‖_σ. Passing from ‖w_l‖_σ to ‖w_l‖_ω costs 2N^{γ/100}, and the factor N^{−γ(1/2−δ)} in (4.8) pays for it. The bound (4.7), needed for ‖∂_xw_l‖_ω ≤ CN‖w_l‖_ω, is right.
- *Weight σ.* |σ'| ≤ CR^{−1}σ and the Schur bound (Lemma 7) hold as stated. The region |x| > R² contributes at most CR^{−5} to the energy inequality.
- *(4.8).* It is right for all pieces. For w_> and P_{≤N} the frequency argument R − 9R/64 > 9N/8 is right.
- *(4.9).* The bad term 2 Im∫ωb w̄_l² is absorbed by −∫Θω|w_l|².
- *Normal form.* ∂_x²W = w̄_h, and dX/dt = −2i∫σb_♯w̄_h² + ℛ with ℛ as printed. The sign of Re X in 𝓔_k is right. The multiplier −ξ^{−2} acts only on functions with frequencies N ≤ |ξ| ≤ 9R/8. The losses s_0^{−2} = Λ^{20p/γ} are powers of Λ, and N^{−1} beats them.
- *Exponential factor.* Each change of weight costs 4e^Γ, and there are at most (T+1)/θ intervals. The total is exp(C(T+1)(1+Γ_0)/θ) = R^{o(1)} by (0.4), against the gain R^{−γ+7δ}. In the application it is exp(CΛ^{3/4} + CΛ^{1−κ_p}).
- *Order of constants.* First δ (from p, α), then A_0(p,T,δ), then C_*, C_{**}, R_0(p,δ,A_0). The last three do not depend on T, θ, D_0, Γ_0. There is no circular choice.
- *Pairs that are not periodic.* Prop. 8 uses only (4.1), (4.6) and the equation.
- *From (5.1) to (5.2).* With R ≈ L^{η/8} one has 8R² ≤ L, R² ≤ (L/2)^η and L^{−2η} ≤ R^{−16}, so ‖w(0)‖²_σ ≤ CR^{−6}. The low frequencies give ≤ R^{−γ/4}, the high ones ≤ CS^{α−1/2+δ}Λ^{1/2} with α−1/2+δ < 0.

### (e) Theorem A: correct

- *Hypotheses of Theorem C.* For p ≥ 5, (0.5) is Theorem B. For p < 5 it follows from (G1), because 1−g = (5−p)/(p+3) ≥ 2κ_p.
- *Dyadic summation.* Summing (5.2) over 2L, 4L, … gives (0.2) after decreasing η'; the exceptional probabilities are summable.
- *Limit.* The convergence is locally uniform, so |u_L|^{p−1}u_L converges and u is a distributional solution. u(0) = φ follows from (0.1) and Borel–Cantelli.
- *Law.* E Φ(u(t)) = lim ∫Φ dμ_L = ∫Φ dμ by Lemma 0 and (Q4).
- *Negative times.* The complex conjugate of u_L(−t) solves (NLS), its data have law μ_L, and (0.1) is invariant under conjugation.
- *Coupling (0.1).* C' and η' depend only on p, α, C, η, T, as claimed.

### (f) Theorem D: correct

- *(D1).* X and (NLS) are invariant under time translation and time reversal, so t_0 = 0 and [0,T] suffice. Prop. 8 with w(0) = 0 gives ‖P_{≤R}w‖²_σ ≤ R^{−γ+8δ_p}. For fixed N and R → ∞ this gives P_{≤N}w = 0, for every N.
- *The limit is in X.* The shift t ↦ t−T uses Lemma 0(b) and the bounds on [0,2T]. The conditions are closed, so P(ℬ_R) ≥ limsup_L P(ℬ_{R,L}) ≥ 1−CR^{−10}. Borel–Cantelli gives a random R_1.
- *Measurability.* X is a countable intersection of countable unions of closed sets, and the set of solutions is closed. The map u ↦ u(0) is continuous and, by (D1), injective. So Lusin–Souslin gives that Σ and the inverse map are Borel.
- *Flow and invariance.* The group property follows because the set 𝒮 of solutions in X is invariant under translations in time. μ(Σ) = 1, the invariance of μ and (D3) follow from Theorem A.

---

## 4. Attempts to break the statements

| Possible failure | Result |
|---|---|
| Hidden use of p ≤ 5 | None. The text uses p ≥ 5 in Step 3(i) and p < 9 in Step 2. In BS, p ≥ 3 or p ≤ 5 enters only in Sections 5 and 6, whose estimates the text does not quote. |
| Averaged quantity used pointwise | No. Θ and Γ_0 enter only through ∫Θ dt. Where a and b are bounded pointwise, the bound C𝓛^p is multiplied by a negative power of N, and N is at least ½exp(½Λ^{1/4}). |
| Overlooked loss exp((log R)^{>1}) | No. The only exponential losses are the factors 4e^{Γ+C} per interval of length θ. |
| Intervals J cut at the ends | No; see (c). In Prop. 8, [0,T] is divided into equal intervals of length ≤ θ. |
| Nonlinearity not smooth for 5 < p < 21/4 | Only f_p ∈ C¹ and Hölder bounds with exponent γ are used. |
| Invariance used for all times at once | No. The union bound is over a finite grid; the rest is deterministic on (G2). |
| Growth of u at infinity in Prop. 8 | Controlled by σ. |
| Measurability of Θ, of the events and of Σ | Fine as written. |
| Limit depending on the coupling | Excluded by (D1) and (D3). |
| Uniqueness overstated | No. The text says that uniqueness under (X1) alone is not claimed. |

---

## 5. Exponents: exact values

I computed the exponents again from θ, ℓ, K, n_*, A_1, L_1 with exact rational arithmetic, not from the printed table. For δ = 1/1000:

| | p = 5 | p = 21/4 | first zero for p > 5 |
|---|---|---|---|
| E1 | 247/2500 | 14301/170000 | 7.622 |
| E2 | 117/2500 | **471/170000 ≈ 0.00277** | **5.2668** |
| E3 | 689/1250 | 96199/170000 | none |
| E4 | 497/3000 | 497/3000 | none |
| E5(i) | 241/3000 | 617/17000 | 5.484 |
| E5(ii) | 473/9000 | 593/51000 | 5.328 |
| E5(iii) | 673/9000 | 1817/51000 | 5.512 |
| E5(iv) | 773/9000 | 2741/187000 | 5.305 |
| E5(v) | 973/9000 | 7229/187000 | 5.401 |

None of these functions vanishes on [5, 21/4], and except for the constant E4 none of their derivatives in p does (exact root counts). The table in the text shows these values, rounded down. (`exponents.py` prints E3 for δ → 0, where it is smallest: 1101/2000 and 1201/2125.) The brackets and derivative bounds in the proof of Lemma 6 are right. E2, the number of cells that see a peak, is the tightest condition.

---

## 6. Comparison with BS

| Quotation | Place in BS v2 | Result |
|---|---|---|
| (Q1) | Prop. 4.1 | agrees: p > 1, T ≥ 1, R ≥ 10, λ > 0, L ≥ 10 |
| (Q2) | Prop. 4.2 | agrees: p > 1, 2α+β < 1/2; the pairs (1/5, 0) and (0, 1/2−δ) are allowed |
| (Q3) | Lemma 3.9 | agrees |
| (Q4) | Lemma 3.15, Prop. 3.12 | agrees; BS even give the distance e^{−bL} on [−aL, aL] with probability ≥ 1−Ce^{−cL} |
| (4.2) | (5.2)–(5.4) | agrees |
| "technical difficulties", "minor modifications" for 1 < p < 3 | p. 3 | agrees |
| "neither a proof nor an obstruction" beyond p = 5 | p. 4 | agrees |
| BS do not discuss uniqueness of the limit in a class, or a flow | Theorem 1.1, Remark 6.1 | agrees |

*Do (Q1) and (Q2) hold for p > 5?* Yes. In the proof of BS Prop. 4.2 the frequencies are split at N_r ~ r^{(p−1)/(p+3)}. Let γ' > α be the time exponent used there. The high frequencies are summable if β+2γ' < 1/2. The low ones give the exponent 2/(p+3) + (β+2γ')(p−1)/(p+3), which is < 1/2 exactly if β+2γ' < 1/2, for every p > 1. Prop. 4.1 follows from Prop. 4.2, BS Theorem 1.3 (p > 1) and a time grid.

---

## 7. Numerical and machine checks (not used as proof)

- `morawetz_check.py`: both sides of the formula for dℳ/dt in Lemma 4, with forcing, agree to 1.5·10^{−14} for p = 5, 5.25 and 2.5.
- `morawetz_ineq_check.py`: 2880 random pairs (v,F) for each of p = 5, 5.25 and 2. The Morawetz term minus dℳ/dt stays below 1.1 times the error terms of Lemma 4, while the Morawetz term alone reaches more than 40 times these terms.
- `normalform_check.py`: the formula for dX/dt in Prop. 8(d) agrees to a relative error of 5·10^{−15}. The Hölder quotients of |z|^{p−1} and |z|^{p−3}z² stay ≤ 2 for p between 1.2 and 5.25.
- `exponents.py`: exact arithmetic of Section 5.
- `lp_check.py`: the linear program of the remark in Section 7 of the text is feasible for p < 5.3568. This agrees with "p < 5.35". The text rightly marks the remark as not proved.
- The two programs supplied with the text run and agree with it.
- *Lean* (`lean_check.txt`). In the repository of F6, the formal versions of BS Prop. 4.1 and 4.2 assume 3 ≤ p ≤ 5, but they use p ≤ 5 only to have 6−p > 0 in a constant. I removed this hypothesis in a private copy, and the files compile with the standard axioms only.
  - This confirms (Q1) for all p ≥ 3 and every measurable solution map that preserves μ_L; Lemma 0 provides such a map. The formal bound has λ² in place of λ^{1/2} in the term with (TR)^{−20}, which is harmless for (G1).
  - It also confirms a Hölder bound in time with every exponent < 1/4, with a weaker power of the logarithm. The coupling (Q4) compiles for all p > 1.
  - The Hölder bound in x from (Q2) is not covered. I checked it by hand (Section 6).

---

## 8. Literature

- **Earlier or simultaneous result for p > 5?** I found none. Searches on 30 December 2026: arXiv (44 queries on titles, abstracts and authors), Hexagon (15 queries), GitHub.
- **Nearest papers** (abstracts read, except BS): BS for 3 ≤ p ≤ 5; J. Forlano, F. Höfer, L. Tolomeo, arXiv:2612.22922v1 (14 December 2026), and L. Tolomeo, H. Weber, arXiv:2306.07697v3 (11 February 2026), both on focusing equations; K. Krishnan, G. Ray, arXiv:2509.25759v2 (1 October 2025), on a focusing discrete equation. None treats defocusing powers above 5 on the line.
- **Attributions.** Those to Bourgain (difference of u_L and u_{L/2}, localized frequency-truncated mass), BS and Brascamp–Lieb agree with BS. The attribution of the one-dimensional interaction Morawetz estimates to Colliander–Grillakis–Tzirakis (arXiv:0807.0871) and Planchon–Vega (arXiv:0712.4076) agrees with their abstracts.
- **New, as far as I can see:** Theorem B; Theorem C with the weight e^{−φ} and the normal form; Theorem A for 5 < p ≤ 21/4 and for 1 < p < 3; Theorem D for p ≠ 3. At p = 3 the text rightly claims no novelty for Theorem D. The existence of weak solutions with invariant law for p > 5 is not new (F4).

---

## 9. Limits of this audit

- Bourgain's paper of 2000 is not openly available. I know its content only from BS and from the abstract quoted on the problem sheet P165.
- BS is a preprint; arXiv lists no journal version. I read Sections 1–4 with the proofs, and Sections 5–6 as far as they are quoted or compared. I did not prove the Brascamp–Lieb theorem again.
- Of Cacciafesta–de Suzzoni I read the introduction, Theorem 1 with its remarks, and the assumptions, not the proofs.
- As instructed, I did not look at explicit constants and did not try to extend the range of p.

**Files:** the programs and `lean_check.txt` are in the folder `checks`.
