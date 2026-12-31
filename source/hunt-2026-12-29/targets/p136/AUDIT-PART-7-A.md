*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 7 of the note (now `NOTE-PART-7.md`), Lemma 40.2, Proposition 40.4 and Remark 40.5. Findings F1 to F4 are carried out in the published version of the note. sha256 of the original report: d87bb13714a81dfc83b92f849e68aba09ce81acdaed5cb7068d80106bb8c96c9.*

# Audit 1 of Part 7: Lemma 40.2, Proposition 40.4, Remark 40.5

Outside audit by an AI agent, 31 December 2026. Object: the audited version of Part 7 of the note (49247 bytes, sha256 e9fbdf097dabf677d077f3b6baee5dd4b5dd2119b9d7059ea9fd63e6d6fd956c, checked). The statement of Section 34 of Part 6 was taken as given; its hypotheses were checked here. I did not look for reports of other readers. The author's `check7.py` was opened only after my first four test programs had run.

Notation: l = log(1/ε), S_n(γ) = Σ_{k≥n} γ_k, "a" is the position in a block t, ..., t+11.

## 1. Verdict

| Statement | Verdict |
|---|---|
| Lemma 40.2 | **VALID** |
| Proposition 40.4 | **VALID WITH MINOR FIXES** (two short additions, F1 and F2) |
| Remark 40.5 | **VALID** (one optional half-sentence, F3) |
| My part as a whole | **VALID WITH MINOR FIXES** |

I found no error and no gap: every formula, sign, factor, exponent and limit in my part is correct. The two fixes are omissions in the proof of Proposition 40.4. Both are repaired completely by the sentences below. F1 is not used anywhere else in the text: 40.5 takes ν = 0, and 40.6 takes one fixed ν.

## 2. Findings

**F1. Proposition 40.4, independence of ν (minor, omission).** The statement says that T and P(t) depend "on ε, κ and ρ but not on ν". The proof fixes ν and never returns to this. The claim is true: the product of J^0+Δ(P) over a block with reference action r and component p is

Q(r,p) = (6r+2p)² (12r+2p)² (6r−2p)⁴,

so the Hamiltonian (40.11) and its truncated version contain only ε, κ, ρ and the numbers ρ_j, and no ν. *Add at the end of Step 3:* "By (40.3) and (40.8) the functions 𝓗(P,X) and H(P,X) do not depend on ν. We take the same solution of Proposition 34.1 for all ν; so T and P do not depend on ν."

**F2. Proposition 40.4, Step 2, the low modes (very minor, omission).** "Let ζ_n(t), n ≤ 24N', be the solution of ..." uses that this solution exists on all of [0,T]. This is not said. *Add:* "It exists for all t, because Σ_{n≤24N'} |ζ_n|² is constant, by the invariance of each term of P_low, as in Lemma 40.3(a)."

**F3. Remark 40.5 (optional).** The proof lists ρ ≤ l^{-1/2} among the properties which are used, but verifies only the last item of the list. It is immediate. *One could add:* "and ρ ≤ 2^{-βm} ≤ ε^{β/2}, because 2^m ≥ ε^{-1/2} for small ε".

**F4. Section 40.7, outside my part (minor, for auditor 3).** Theorem 2.2 of [BG] asks that P and X_P extend to real analytic functions near G_N which are bounded on bounded sets. Its proof (Lemma 3.5 there) uses these bounds on *complex* balls. Section 40.7 constructs a real neighbourhood O. The same compactness argument works with complex ζ: near the compact set {|ζ'|_1 ≤ R, ζ'' = 0} the extensions of Φ^{-1}, P and X_P are holomorphic and bounded. One sentence would cover this reading.

## 3. Line by line, with the answers to (a) to (g)

**(a) Lemma 40.2.** Correct.
* The entries of q(t) at a = 0..11 are +1,−1,−1,0,+1,0,0,+1,0,−1,−1,+1. Their sums from the right are 0,−1,0,1,1,0,0,0,−1,−1,0,1. They vanish outside the block because Σq = 0. So the support of S(q(t)) is inside the block.
* The blocks of all D_c, Y_c (all c, all chains) are disjoint. So the form is diagonal, with the value 2²·6 = 24.
* The weights in (c) are Σ_{n≤k} S_n(q). They are −1 at a = 1,2,9,10, +1 at a = 4,5,6,7 and 0 elsewhere. They are also 0 to the right of the block, because Σ n q_n = 0. So neither other blocks nor low modes enter.
* The switch mode b_{c_m} is a = 3 in the block of D_{c_m}, with weight 0. The reference actions give 12ρ_j + 12ρ_j − 4·6ρ_j = 0, and a = 5, 6 are not in E. So neither disturbs. The position 24c+6 of Part 6 is a = 5 and would leave the term −4κρ. Undoubled actions would leave −2κ·2·(12−24)ρ_j ≠ 0.
* Second check of the linear term with the table in 40.5: S_{t+a}(J^0) = 6ρ_j w_a + R, plus ρ for a ≤ 3 in the block of D_{c_m}. We have Σσ_a w_a = −9+7+7−3−3+1 = 0, Σσ_a = 0, and −1+1 = 0 for the switch mode.

**(b) Step 1.** Correct. c_0 = 2^ν − 1 ≥ N', and the modes ≤ 24N' are the cells 0, ..., N'−1. So all cells of the ν-th chain are larger. The two cells of a term lie in one chain, so terms of other chains never contain modes of E. The terms which drop out contain a vanishing mode at least twice, so value and gradient vanish:

| Term | Reason |
|---|---|
| D_{c_j} − 2D_{c_{j+1}}, j ≥ m | the modes of D_{c_{j+1}} are not in E |
| γ_b Re ζ^{Y_{c_{j+1}}}, b = b_{c_j}, j ≠ m | γ_b = ζ_b ζ̄_b with b not in E |
| all four monomials of R_{c_j}, j ≥ m+1 | the modes of D_{c_j} are not in E |
| other chains, c⁺ ≥ N' | the modes of D_{c⁺} or Y_{c⁺} vanish |

What remains in E is j < m for the first kind, j = m for the second, j ≤ m for R. This is the list in the text. The cell c_0 has no predecessor.

**(c) Step 2.** Correct.
* (B2) gives φ̇ = ∂K/∂γ and γ̇ = −∂K/∂φ.
* For n in E and k ≤ 24N' we have min(k,n) = k. So the low modes give the same term for all n in E, and ΣD_n = 0 removes it.
* For low n the modes of E give −2nM. Here M = κ Σ_E J_n^0 is constant, because ΣΔ(P)\_n = 0.
* −2Σ_l S_l(γ)S_l(D) = −48κP for the component which belongs to D, by (a).
* ε D·∂_γ P_E = 48κ·(ε/(48κ²))·κ D·∂_γ P_E, so D·φ̇ = −48κ ∂_P 𝓗. As φ(0) = 0 and X(0) = 0, D·φ is the component of X for all t.
* γ̇ = 48κ² Δ(∂_X 𝓗) = −ε ∂_φ P_E.
* The switch action is constant, since b_{c_m} is in no D or Y. Uniqueness (Lemma 40.3) then identifies the solution.
* Positivity: the actions in E are at least 0.65 κJ_n^0.

**(d) Step 3.** The form is (34.2) with the forms (34.1). The degrees are 8+16 = 24, 1+8 = 9 and 8+16+16 = 40. Division by 48κ² gives κ^22, κ^7, κ^38; and w/u = (κρ)^16. With the truncation J̃_n lies in [1.5ρ_j, 24ρ_j].

| Hypothesis | What it amounts to |
|---|---|
| (A1) below | U_m ≥ (κρ)^{-15} u: needs κρ ≤ 1 |
| (A1) above | 24^24 ρ^{-24}, 24^8 κ^{-15} ρ^{-23}, 24^40 ρ^{-40} are ≤ ρ^{-41} |
| (A2), (40.13) | C K ε κ^22 ρ^{-19} ≤ ε^{1/2} ≤ ρ/100 |
| (A3) | \|∂_P V\| ≤ Cρ^{-1}V and V ≤ 6KΛu, so C K ε κ^22 ρ^{-19} ≤ 10^{-4} |
| (A4), first | (κρ)⁴ ≤ κ⁴ l^{-12} ≤ 1/(20K) |
| (A4), second and third | K ε κ^22 ρ^{-17} and K ε^{1/2} κ^19 ρ^{-21} small |
| (A4), fourth | the choice of m together with K ≤ l |
| δ_* ≤ ρ/100 | K ε^{1/2} κ^19 ρ^{-24} small |

The constants C do not depend on m or ν, because each J̃_n depends on one component of P and each U_j, W_j on at most three. All conditions hold for ε ≤ ε_0(κ, choice of ρ).

*Smallness of κ is not used.* Large κ enters through κρ ≤ 1, κ⁴, κ^19, κ^22. Small κ enters through κ^{-15}, through the term −19 log₂ κ in m (for K ≤ l), and through (40.9). Each time a power of ρ, l or ε compensates. For κ ≤ 10 the condition behind (40.9) is the most restrictive one: 16π c_*^{-2} κ^{-39} ≤ l, i.e. l ≥ 4·10^88 κ^{-39}. This is allowed, because the statement is only for ε ≤ ε_0.

**(e) Orbit and time.** Correct.
* X̂(0) = g_0 + ξ_0 = 0 by the construction in 34.6. This is not in the statement of Proposition 34.1; the text says so.
* (40.14): δ_* ≤ ρ/100 and |P_i − ∇h(P_i)| ≤ ρ/100.
* 1.02·2^{-j} + ρ/50 ≤ 1.04ρ_j and 2.08ρ_j ≤ 0.35·6ρ_j. So the argument of Υ stays in [0.65, 1.35] and the truncation is not active.
* 𝓗 contains X only in cosines, so it is even in X. With P(t) = P̂(48κt), X(t) = −X̂(48κt) both equations of (40.12) hold with the right signs.
* h(P_i) = ½ and (40.13) give |P_i| → 1 and μ_i|v_i| → 1. With |v_0|² → 4/3 and |v_N|² → 11/6 the limits are √3/2 and √(6/11). The range [0.70, 1.02] is from 34.2.
* 2^m < 2c_*^{-1} l^15 Λ² w^{-1/2}. So T ≤ C(κ) ε^{-1} l^30 ρ^{-164−40}, which is (40.9).
* m = ½ log₂(1/ε) + O(log l + log(1/ρ)), where the constant depends on κ, and 1/(2 log 2) = 0.7213 < 1. So K ≤ l.

**(f) Remark 40.5.** Correct.
* Λ² w^{-1/2} is a constant times ε^{-1/2} ρ^{-82−20}, so the exponent is 102β = 0.88696 b ≤ 0.0887.
* The condition is m(1−102β) ≥ const, so it is monotone in m and a smallest m exists.
* 1/(1−102β) ≤ 1 + 0.9733 b. This leaves room for the powers of l in T ≤ ε^{-1-b}.
* K ≤ 0.7916 l + o(l) ≤ l.
* The powers of ρ^{-1} which are compared with a power of ε are at most ρ^{-24} (from δ_* ≤ ρ/100); the text allows ρ^{-30}, and ρ^{-30} ≤ ε^{-0.015} for small ε.
* The proof of Proposition 40.4 never uses ρ_j = max(2^{-j}, ρ). It uses ρ ≤ ρ_j ≤ 1 in (A1), 2^{-j} ≤ ρ_j in the orbit bounds, and ρ → 0.
* The series Σ_j e^{96σj} 2^{-βj} converges exactly for σ < β log 2 / 96.

**(g) Independence of ν.** True, see F1.

## 4. Second derivation of Step 2

*1. Splitting.* Let γ' be the part of γ on the modes ≤ 24N' and γ'' the part on E. Let G = Σ_E γ_n and L = Σ_{k≤24N'} kγ_k. For l ≤ 24N' we have S_l(γ) = S_l(γ') + G and S_l(γ'') = G. For l > 24N' we have S_l(γ) = S_l(γ''). Since Σ_l S_l(γ') = L, this gives

Σ S_l(γ)² = Σ S_l(γ')² + Σ S_l(γ'')² + 2GL, hence K = K' + K'' − 2GL,

with K' = H_BO(γ') + εP_low and K'' = H_BO(γ'') + εP_E.

*2. Decoupling.* G generates φ_n → φ_n + α on E, and L generates φ_k → φ_k + kβ on the low modes. By (40.1) each monomial of P_E and of P_low is invariant. So G, L, K', K'' commute. The flow of K is the product of the flows of K' and K'', composed with the rotations ζ_k → e^{−2ikGt} ζ_k (low) and ζ_n → e^{−2iLt} ζ_n (E). The actions do not see the rotations. The first rotation is the term −2nM of the text.

*3. Reduction of K''.* γ̇'' = −ε ∂_φ P_E lies in the span of the vectors D_i (all D_{c_j}, Y_{c_j}), so γ'' stays in κ(J^0 + Δ(P)), with P_i = D_i·(γ''/κ − J^0)/32. Let X_i = D_i·φ. As D_i·D_k = 32δ_ik, the brackets are {X_i, P_k} = δ_ik/κ, so Ẋ = κ^{-1} ∂_P K'' and Ṗ = −κ^{-1} ∂_X K''. By (40.1) and Lemma 40.2

K'' = const − 24κ²|P|² + εP_E = const − 48κ² 𝓗(P,X).

These are the equations (40.12), with the sign and the factor 48κ of the text. The signs come only from (B2), (B3) and (40.2).

## 5. Computer tests (own programs, in the folder `checks/part-7-audit-a`; no part of a proof)

| Program | Test | Result |
|---|---|---|
| `check_exact.py` | Lemma 40.2; Step 1 for ν ≤ 4, m ≤ 5, all N' ≤ 2^ν − 1; vector field from (40.2) monomial by monomial against (40.12); all in rational arithmetic | exact equality in all 78 random cases of Step 2, with low modes, also for other reference actions |
| same, negative controls | undoubled reference actions; action vector off the affine space; switch mode at 24c+6 | fail, as they should |
| `flow_test.py` | full system (40.5) with all phases against the reduced system: m = 1 with ν = 0, 1, 2; m = 2 with ν = 0, 1; κ = 1/7 and 3; N' up to 3 | actions agree to 1e-9 ... 3e-7 while P moves by up to 0.4; same orbit for all ν |
| `chain_demo.py` | full system over the long time σ = 48κt = 56, from (40.10) with X(0) = 0, m = 1 | the eight actions of Y_{c_0} change by ±0.723κ, for ν = 0 and for ν = 1 with random low modes; deviation 1.5e-4 and 6.4e-4 (unstable orbit) |
| `param_check.py` | all conditions of (d), (e), (f) in logarithmic form, l up to 10^700, κ = 1e-12 ... 1e12, s = 0, 1, 5, 20, ρ = exp(−l^{1/2}), Remark 40.5 with b = 0.1, 0.01, 0.001 | all hold for large l |
| `lax_test.py` | (B3), (B4), (39.3), (40.17) with the matrix of L_u; limit in (iv) | agree |

The orbit in `chain_demo.py` is not a chain of Proposition 34.1. For m = 1 the angle between v_0 and v_1 is too large, and the hypotheses (A1) to (A4) are far from being satisfied. The test concerns only the signs, the direction of time and the exactness of the reduction. `check7.py` runs, passes, and does what 41.4 says.

## 6. General points

* No constant is used before it is chosen. The order is κ, choice of ρ, ε_0, then ε, ρ, Λ, m, K. In Remark 40.5 m is chosen before ρ, by a condition which has a solution.
* ε_0 does not depend on ν, N' or the low modes. C does not depend on m.
* No genericity is used, and no smallness except that of ε.
* No sentence in my part is stronger than what is true. Only the independence of ν is claimed without a word of proof.
* Proposition 40.4 uses from Section 34 more than the statement of Proposition 34.1, namely X(0) = 0, ∇h(P_i) = μ_i v_i and μ_i in [0.70, 1.02]. All three are proved there (34.1, 34.2, 34.6).

## 7. The rest of the text (read, not audited)

I found no error. (B2), (B3), (B4), (39.3) and ω_n agree with [BG] (2.4) to (2.7), (3.1) to (3.3) and with [GK] Lemma 2.5, Proposition 3.1, (3.13), Proposition 8.1, (8.4), which I opened in the arXiv versions. The description of Theorem 2.2 of [BG] in 39.3 agrees with the paper. The limits −4320/11 and −14580/11 in 40.5 are reproduced. The argument in 40.6 is in order: κ is fixed before ε, 0.68κ > 0.61κ, and T ≤ 𝒯(ε). My only remark is F4.

## 8. Limits of this audit

Section 34 was not audited again here. Lemma 40.1, Lemma 40.3 and 40.5 were read and spot-checked, not refereed. [GKT] and [K] were not opened. The numerical tests support the formulas; they prove nothing.
