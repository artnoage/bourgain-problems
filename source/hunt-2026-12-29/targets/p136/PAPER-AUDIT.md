*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the paper `papers/p136-actions-small-solutions-perturbed-cubic-nls-circle.tex`, about its version before the corrections (sha256 `cdf150373dfb1faf...`). The corrections F1 to F12 and the optional points O1, O2 are carried out in the published version. The programs are in `checks/paper-audit`. No human has checked the paper or this report. sha256 of the original report: `13f7d52813a3ea7af9f5681939ab5bc975914d58807db339ff3b25b166f39f0c`.*

# AUDIT of the paper "p136: actions of small solutions of the perturbed cubic NLS on the circle"

Auditor: an AI agent. No human has checked this audit. Date: 30 December 2026.

**Object.** `p136-actions-small-solutions-perturbed-cubic-nls-circle.tex`, 1666 lines, sha256 `cdf150373dfb1faf639369b7f776541a4d2c939bdffe48fab3cca7eb243b315c` (as expected). It compiles to the delivered PDF (36 pages) without warnings. "L938" means line 938 of this file.

**Method.** Eight complete readings, the last two with fresh eyes; every formula, constant and inequality was derived again by hand. Ten small programs (Section 8; evidence only). All open sources were read at the cited places. The two earlier audits of the first version (AUDIT-1, AUDIT-2) were compared point by point with the paper: all their corrections are carried out.

---

## 1. Verdict

**Paper as a whole: VALID WITH MINOR FIXES.**

**Every numbered statement: VALID, except Lemma 7.1, which is VALID WITH MINOR FIXES** (a definition must exclude curves with pauses, F12). I found no gap. The other fixes concern one wrong cross-reference, one "open question" which the theorems of the paper already answer, missing credit in four places, and a few sentences. None of them affects the validity of the proof of a theorem.

| Statement | Place | Verdict | Its constants depend on |
|---|---|---|---|
| Lemma 2.1, (2.9)-(2.13) | L363-443 | VALID | n_0, λ, C_0 |
| Lemma 3.1 | L457-482 | VALID | explicit: K and the number of elements of 𝒥_0 |
| Lemma 3.2 | L555-588 | VALID | N, λ, C_0 |
| Theorem 1 | L153-166, proof L484-629 | VALID | ε_0, c, C: N, λ, C_0 |
| Corollary 1.1 | L168-173, L634-651 | VALID | δ: M, N, a (every δ < ϑ(1 − log A/a)); C, ε_0: also Γ, λ, C_0 |
| Corollary 1.2 | L175-184, L656-678 | VALID | ϑ, N, a: M, δ; C, ε_0: also λ, C_0 and the one number Γ_a for this a |
| Corollary 1.3 | L188-190, L497, L629, L653 | VALID | as Theorem 1 and Corollary 1.1 |
| Remark 3.3 | L680-696 | VALID | C_0: λ |
| Lemma 4.1 | L708-724 | VALID | explicit |
| Lemma 4.2 | L726-746 | VALID | λ, C_0 |
| Theorem 2 | L194-200, L698-802 | VALID | no rate (compactness). The proof also gives uniformity in F ∈ 𝒫(C_0), which is not claimed |
| Remark 4.3 | L804-806 | VALID | - |
| F ∈ 𝒫(C_0); F is not local | L842-854 | VALID | C_0: λ |
| Lemma 6.1 | L902-927 | VALID | explicit; C in (c) absolute |
| (6.1), (6.2), Lemma 6.2, (6.5), (6.6) | L939-1015 | VALID | absolute constants, for m ≥ m_0(B) |
| Lemma 7.1 | L1038-1078 | VALID WITH MINOR FIXES (F12) | qualitative |
| Lemma 7.2 | L1097-1129 | VALID | absolute |
| Lemmas 8.1, 8.2, 8.3, 8.4 | L1164, L1198, L1270, L1294 | VALID | absolute, for m ≥ m_0(B) |
| Lemma 8.5 | L1346-1416 | VALID | c_1 = 0.004 absolute |
| Section 9, Steps 1, 2, 3 | L1444, L1470, L1479 | VALID | C' and then c_2 absolute |
| Theorem 3 | L205-211, Sections 5-10 | VALID | F and C_0: λ only; M and C: a; ε_0: a, λ; C_1 absolute |
| Remark 10.1 | L1544-1546 | VALID | - |
| (1.6) | L223-231, L1550-1557 | VALID for all a > 0 | C_1 absolute |
| Corollary 3.1 | L217-219, L1559-1574 | VALID | as Theorem 3 |
| Corollary 3.2 | L1590-1609 | VALID | M and c(a) = 0.08/K_a²: a |

No constant is used before it is chosen (Section 5).

---

## 2. Findings

F1-F12 are contained in `suggested_changes.diff` (14 hunks; `patch -p1`; the patched paper compiles without warnings, 37 pages).

**F1. L938 (Section 6.2). Wrong cross-reference. Minor, but at the delicate point (order of the choices).** The text says that c_2 is fixed in Section 9.1. It is fixed in Section 9.2, Step 1 (L1459). Correction: `\ref{subsec:gates}` → `\ref{subsec:step1}`. All other 308 cross-references are right.

**F2. L292 (Section 1.8, item 5). Minor (a sentence that is weaker than what the paper proves).** "We do not know whether for all bounded sets of entire functions the actions are stable for times longer than every power of 1/ε." Both natural readings of this question are settled by the theorems of the paper.

*(i) The time T(ε) may depend on the family (Γ_a): yes.* Let δ < δ' < 1. For every integer M Corollary 1.2 with δ' gives C_M and ε_M. Choose ε'\_M ≤ ε_M, decreasing to 0, with C_M (ε'\_M)^{δ'−δ} ≤ 1, and put T(ε) = ε^{−M} for ε'_{M+1} < ε ≤ ε'_M. Then ε^M T(ε) → ∞ for every M, and the weighted sum is at most ε^{2+δ} for |t| ≤ T(ε).

*(ii) One function T for all families (Γ_a): no, for the F of Theorem 3.* Let ε^M T(ε) → ∞ for every M. Theorem 3 with a = j gives M_j and C_j ≥ 1 and, for all small ε̂, data with Σ|u_n(0)|e^{j|n|} ≤ C_j ε̂ for which |u_4|² changes by at least ε̂²/20 within the time ε̂^{−M_j}. Put ε_j = C_j ε̂ with ε̂ so small that (C_j/ε_j)^{M_j} ≤ T(ε_j) and ε_j^{1/j} ≤ 1/(40 C_j²). The change is then at least ε_j²/(20C_j²) ≥ 2ε_j^{2+1/j}, within the time T(ε_j). By continuous dependence in H¹ we may cut off the data at some |n| ≤ D_j such that the change is still at least ε_j^{2+1/j}. For a ≤ j we have |u_n(0)| ≤ ε_j e^{−a|n|}, and for the finitely many j < a we have |u_n(0)| ≤ e^{aD_j} ε_j e^{−a|n|}. So all these data belong to one family, Γ_a = max(1, max_{j<a} e^{aD_j}), and ‖u(0)‖_1 ≤ Σ e^{|n|}|u_n(0)| ≤ ε_j. For this family the bound ε^{2+δ} up to the time T(ε) fails at ε = ε_j as soon as 1/j < δ.

What is open: an explicit T in terms of (Γ_a), and exponentially long times. The diff contains a new text of item 5 with this short proof.

**F3. L276 (Section 1.7). Missing reference; moderate for the credit.** J. Bernier and B. Grébert, J. Éc. polytech. Math. 9 (2022) 681-745, arXiv:2102.09852v2 (23 June 2021), Theorem 1.10 (Dirichlet conditions, typical small potential) and Theorem 1.17 (circle, weaker): the actions of the low modes of *all* small solutions in the energy space are almost constant for times which are arbitrary powers of 1/ε. This is the closest relative of Theorem 2 among the results with external parameters. It does not contain Theorem 2. Sentence in the diff.

**F4. L274 (Section 1.7). Missing reference; moderate for the credit.** G. Huang, arXiv:2610.34601v3 (17 December 2026), Theorem 2.2: for perturbations of size ε of KdV the change of the actions is bounded up to T_0/ε, near compact families of finite gap tori, resonant ones included, if the solution has a uniform bound in a higher Sobolev norm. Section 1.3 reports on Kuksin (2008) and on an unpublished draft of Kappeler and Kuksin (2009), where the increment of the actions is a vector in a resonance space plus a remainder and is bounded by a quadratic energy estimate. The time 1/ε corresponds to ε^{−4} in Theorem 2. So the mechanism of Theorem 2 has a precedent on the same time scale. The result is different (another equation; data near finitely many open gaps, whereas Theorem 2 treats all small data in H¹), and the novelty claim for Theorem 2 can stay. Sentence in the diff.

**F5. L249 and L282. Missing credit; moderate.** Lemma 3.1 is called "a variant of the usual geometry of resonances", and the Gram determinants are presented without a source. J. Pöschel, Math. Z. 213 (1993) 187-216, Geometric Lemma, p. 201: resonance zones of the width λ_d/|Λ|, where |Λ| is the volume of the lattice (square root of the Gram determinant), and λ_{d+1}/λ_d is of the order of K. Lemma 3.1 is a pointwise version of it. On p. 197 the confinement by convexity is called an idea of Gallavotti. Sentence and reference in the diff.

**F6. L361. Missing credit; minor.** That the quartic normal form Z_4 of the cubic equation depends only on the actions is due to S. Kuksin and J. Pöschel, Ann. of Math. 143 (1996) 149-179 (so quoted in [Pö99, Lemma 2.2] and [BC25, p. 3]). Sentence in the diff.

(The text `INDEPENDENT-PROOF-1.md` of the same project already gives the credits F4-F6 in its Section 11. The paper should not fall behind it.)

**F7. L280. Misleading description; minor.** Bounemoura's examples (arXiv:1006.2296v2, Theorem 2.1) have n degrees of freedom, a perturbation of size ε_n with log(1/ε_n) ~ 2n log n, and the drift time C(c/ε_n)^{γn}. "Polynomial" is his own word (p. 3), but the exponent grows with n. In a paper about fixed powers this must be said. New sentence in the diff.

**F8. L331. Slip in a formula; cosmetic.** |∂_{u_l}P| is bounded by d|P| times the l-th Fourier coefficient of the *same* function ũ^d ũ̄^{d−1}. With ũ and ũ̄ exchanged one gets the coefficient with the index −l. (2.3) is not affected.

**F9. L1510. Omission; cosmetic.** The angle of the mode n_* does not occur in the reduced system. It is found by an integration, like the component of φ orthogonal to ℍ. One sentence in the diff.

**F10. L1542. Superfluous parenthesis.** "The constant C(a) is locally bounded in a > 0, ..." is true, but it is not used anywhere. Deleted in the diff.

**F11. L99, abstract (3). Cosmetic.** The constant C in Σ|u_n(0)|e^{a|n|} ≤ Cε depends on a. The diff writes C = C(a).

**F12. L1036, L1041, L1073 (definition before Lemma 7.1, and part (ii)); L1442, L1490 (Section 9). Formal error in a definition; minor, repair complete.** A curve is called locally minimizing "if every interior point has a neighbouring arc around it which is minimal", and (ii) admits curves with "intervals on which it is constant". Taken literally, (ii) is then false: go along a minimal curve to a point, *stay there for a while*, and leave along any other minimal curve in another direction. Every interior point of this curve has a small minimal arc around it, but when the pause is removed a corner remains, and the curve is not the projection of a solution. The proof of the theorem is not affected, because Step 3 (Section 9.4) shows the right property: every short arc of the concatenation is minimal, also across the gates. *Repair:* call a curve locally minimizing only if it is not constant on any interval; drop the words on constant intervals in (ii), in its proof and in L1490; parametrize the minimal curves γ_l in L1442 by arc length. In the diff.

**Optional (not in the diff; the writer should decide).**

- O1, L290 (Section 1.8, item 3): "for a ≤ log(6√5), and for data in Sobolev spaces, we have only Theorem 2". This is true for the paper. The unrefereed text `INDEPENDENT-PROOF-1.md` of the same project claims more: a rate in Theorem 2 (its Theorem 3), and the bound Cε^{2+c} for |t| ≤ ε^{−4} exp(c (log 1/ε)^{1/2}) for every a > 0 (its Theorem 4). Another AI agent audited it and found it valid. I did not check it. There is no conflict with (1.6).
- O2, L1612 (Provenance): true, but it does not mention the two independent proofs by agents who knew only the statements (Corollaries 1.1, 1.2 and Theorem 2; Theorem 3). After this audit the sentence "The auditors have not seen these parts in the present form." can be replaced by "After the present version was written, a further AI agent audited the whole text, including these parts, and judged it valid with minor corrections."
- O3, L1372-1413: Case 2 of Lemma 8.5 can be replaced by the argument (A) in Section 6 below, which is shorter. Then Lemma 7.2(c), (d) and the function 𝓛° are not needed.
- O4, L235 (Section 1.5, first item): another unrefereed paper of the project (P191, `papers/p191-small-analytic-data-nls-circle.pdf`) claims that for *local* equations, e.g. cubic-quintic, analytic norms of some small solutions grow by any given factor within ε^{−4−δ}. This does not contradict Theorem 1, which controls only Σ⟨n⟩²|ΔI_n|. It explains why stronger norms are excluded there. A cross-reference would help the reader. I did not check that paper.

---

## 3. The parts which only the writer had checked

**3.1 Theorem 1 in the present form.**
- (3.2), (3.3): 𝒯_L + Cε² ≤ 2ρ_0, so Lemma 3.1 applies with 2ρ_0 and gives 2ρ_0 ≤ ρ ≤ 2A_Lρ_0, where A_L = A^{2L+1} (A^L for odd data). In the odd case it is applied on {1, 2, ...} to k^s_n = k_n + k_{−n}, with |k^s| ≤ |k|_1 ≤ K; going back to ℤ costs √2, and √2 < 3/2.
- (3.4): |k·(J − J*)| ≤ (3/2)Kρ < (3/4)|k·J*|, hence |k·J| > ¼|k·J*| > ½Kρ and |ω_k| < 4. Vectors k supported outside [−L, L] satisfy k·J* = 0. So the infinitely many harmonics of high modes never give a divisor.
- (3.6): the derivative of 1/(k·J) and of ω_k reproduces the factor and costs one denominator. (3.8): two derivatives on monomials give (d+d'−1, q+q'); one on a factor gives (d+d', q+q'+1) with a coefficient of modulus at most 2Kd'; two on factors cancel, because functions of J commute.
- (3.10): 2(j−1)+(2i−1)+1 = 2(i+j−1) and (2j−1)+(2i−1)+1 = 2(i+j)−1. h_j ∈ 𝓕_j, because j+2 ≤ 3j.
- Lemma 3.2: for j ≤ N the harmonics satisfy |k|_1 ≤ 6j ≤ 6N = K; this is the only reason for K = 6N. In (3.13) the factor k·J* cancels the new divisor and leaves the ratio ω_k. The remainder has at most 2(N−1)+1 = 2N−1 denominators; the terms with j = 0 have none.
- Confinement: |J(t)−J*|² ≤ 2ρ² + C'η + C'|t|η^{N+2}ρ^{−(2N−1)} ≤ (17/8)ρ² < (9/4)ρ². The constant C' comes first; then C in "ρ_0 ≥ Cε" with C² ≥ 4C', and c ≤ 1/(16C'). The exponent 2N+1 is 2 + (2N−1), and ρ_0^{2N+1}ρ^{−(2N−1)} ≤ ρ² since ρ_0 ≤ ρ.
- Weighted sum: Σ_{|n|≤L}⟨n⟩⁴ ≤ CL⁵ gives L^{5/2}ρ. The high modes follow from the conservation of ℳ and |ΔΛ| ≤ C|t|η^{N+3} ≤ Cη.
- The lower end ρ_0 = Cε gives a change of at most C(L)ε³ for |t| ≤ cε^{−3}. Remark 3.3 has a change ≥ ε³/200 at the time 1/(30|λ|ε³). So this end is sharp up to constants. For ρ_0 < ε the statement would be trivial, because |dI_n/dt| = O(ε⁶).

**3.2 Corollaries 1.1 and 1.2.**
- Corollary 1.1: 2L+1 ≤ 3 + ϑ log(1/ε)/a, A^{2L+1}ρ_0 ≤ Cε^{ϑ(1−log A/a)}. (3.15) can be solved with ϑ ∈ (0,1) exactly because M < 2N+4. The dependence of δ, C, ε_0 is as stated.
- Corollary 1.2: order ϑ ∈ (δ,1), N by (2N+1)(1−ϑ)+3 > M, a by (3.16), then Γ_a. Without the factor ε in the decay condition the loss is ε^{−2}; it is compensated by L ≈ (2+ϑ) log(1/ε)/(2a), and the exponent becomes ϑ − (2+ϑ) log A/a > δ. Both terms of the bound are O(ε^{2+δ}), since the logarithms are absorbed.
- Only one of the numbers Γ_a is used, for one a = a(M, δ).

**3.3 Remark 3.3.** Σk = Σnk = Σn²k = 0, |k|² = 6, ‖u(0)‖_1² = 88ε², p ≥ ε/120 at σ = 1/(30ε), and ε²·ε/120 − O(ε⁴) ≥ ε³/200. For λ > 0 the time is negative, which Corollary 1.2 allows. It excludes δ > 1 for M > 3. The case δ = 1 is not decided, and the paper does not claim it.

**3.4 Theorem 2 with the weight ⟨n⟩².**
- Lemma 4.1: L = L_1² + 2L_1 ≥ 5L_1. If l and q are on opposite sides and x = l − q ≠ 0, then |l| ≤ ½(|x| + 2L_1²/|x|) ≤ max(½ + L_1², (9/4)L_1) ≤ L, by convexity on [1, 4L_1]. If x = 0, then k_l = 0.
- Lemma 4.2: ⟨l_1⟩² ≤ 5⟨l_1⟩⟨l_2⟩ uses momentum; the third large index gives (Σ_{|l|>L_1}⟨l⟩^{−2})^{1/2} ≤ CL_1^{−1/2} ≤ CL^{−1/4}. So the weight ⟨n⟩² is allowed, uniformly on ‖v‖_1 ≤ 3.
- Compactness: J^j is uniformly Lipschitz in ℓ¹ on [−S, S] with values in a compact set. The bounds for Σ|k|_1|c_k| and for its tail C/l are closed convex conditions, so they pass to the weak-* limits. Step 3 gives c_k^∞(k·J^∞) = 0 almost everywhere. A Lipschitz function has derivative 0 at almost every point of its zero set. So |dJ^∞/ds|² = Σ_k c_k^∞ k·dJ^∞/ds = 0. The exceptional set is a countable union of null sets. The contradiction with (4.3) needs only the modes |n| ≤ L.
- The function S(ε): diagonal choice, correct.

**3.5 Explicit parameters of Theorem 3 and (8.8).** All inequalities between powers of κ, with the condition on B:

| Place | Needed | Holds for |
|---|---|---|
| ρ_Q² ≤ κ^{20}c_* | 10B + 8 > 20 | B ≥ 2 |
| (W4) | 40B > 8.4B + 54.5 | B ≥ 2 |
| (8.8), first part | 100B ≥ 40B + 1 | B ≥ 1 |
| (8.8), second part | 60B − 2 > 30B + 10 | B ≥ 1 |
| Lemma 8.4(b) in Step 1 | 300B − 1 > 80B + 2 | B ≥ 1 |
| Step 1, main error | 60B − 2 > 50B + 10 | B ≥ 2 |
| Step 1, other errors | 110B − 3/2 and 300B − 2 > 50B + 10 | B ≥ 2 |
| Time | 80(350B + 13) + 3 = 28000B + 1043 | - |

B = ⌊e^{20a}⌋ + 2 ≥ 3, so all conditions hold for every a > 0, and a' = (log B)/20 > a. (6.1) contains a power of 2, because the two ends of the interval for m have the quotient 2. (8.8) is now stated before it is used in Lemma 8.4(c); this was the demand F1 of AUDIT-2.

**3.6 Lemma 7.1.** Convexity gives p·∂_pℋ ≥ ℋ(p,x) − ℋ(0,x) ≥ E > 0 on ∂D_x, so ∂_pℋ ≠ 0. The maximizer is unique by (W3); the implicit function theorem gives smoothness for v ≠ 0. (i): Arzelà-Ascoli and Jensen on a partition. (ii): the first variation is allowed, because |γ̇| = 1 almost everywhere, so γ̇ + zζ̇ stays away from 0; then du Bois-Reymond, and a bootstrap with 𝗋 = 1/|∂_pℋ|. Complete and correct for curves without intervals of constancy; the definition must say so (F12).

**3.7 Corollary 3.1, (1.6), end of Section 5.1.**
- Corollary 3.1: P + P^- is even; on odd sequences P^- does not contribute to the equations for n ≥ 1, and only the constant ℳ changes, which enters only the definition of φ_n. Φ commutes with the reflection and with w ↦ −w. Correct.
- (1.6): for N ≥ 1 M_c ≥ 2N+4 ≥ 2(N+1) ≥ e^a/(3√5); for e^a ≤ 6√5 Theorem 2 gives M_c ≥ 4 > 2 ≥ e^a/(3√5). Upper bound: rescale by C(a) and use M' > M. Correct for all a > 0.
- Not local: the coefficient of |w_0|⁴|w_n|² in F is λ²/(2n²) (also checked exactly, c5). For the equations (1.3) it does not depend on n. Correct.

---

## 4. The other parts, line by line (what was re-derived)

- **Section 2.** Signs of the bracket and of (2.1); (2.3)-(2.8); {Λ, χ_j} = Z_{2j} − P_{2j}; n_1n_2 = m_1m_2 implies {n_1,n_2} = {m_1,m_2}; n_0 = N+3 gives ε^{−2}Z_{2j+4}(εv) = η^{j+1}h_j and the remainder η^{N+3}; ‖u(t)‖_1 ≤ 2ε; (2.11) by density of H³; (2.12), (2.13).
- **Lemma 3.1.** k' ∉ 𝒱_i because k'·J^{(i)} ≠ 0. The increments are orthogonal, so ρ_{i+1}² = ρ_i²(1 + 4K²/d²) ≤ 5K²ρ_i²/d² (d ≤ K). d_1···d_i is the square root of the Gram determinant of linearly independent integer vectors, hence ≥ 1.
- **Section 5.** k_P, k_i, Y_ι ∈ ℛ. The switch frequencies are odd (m is even), at least 9 and pairwise different. The degree of P is at least 2 + 16 = 18. |ad_χ^s G|/s! ≤ 2^j(8|χ|)^s|G|. The powers ε^{14}, ε^{16}, ε^{16B+14} and the equations (5.8), also for λ > 0 (checked numerically with 80 digits, c10).
- **Lemma 6.1.** Dimensions (5m−3) + 2 + 3 + 3 = 5m+5. log 24/log 2 = 4.585 < 4.6. The Gram matrix of y^{(1)}, y^{(2)} has the eigenvalues 5 and 35.
- **Lemma 6.2.** (W1): eight factors in [¼, 4]. (W2): |k_i|_1 ≥ 24, so two derivatives cost at most C_B; ε^{16B} ≤ ε^{32} ≤ κ^{0.4} absorbs 5mC_B. (W3): ν/κ² ≤ 1. (W4): 0.1 + (0.4B + 0.35) + (8B + 8) ≤ 8.4B + 8.5, plus 46 from Lemma 6.1(b).
- **Lemma 7.2.** (a) from (7.1) and (W4). (b) |v|² ≤ 1 + 2δ². (c) p = (1+τ)p° is admissible. (d) the gradient of 𝒦_Q at p° lies between ϱ/4 and 3ϱ.
- **Lemma 8.1.** The three parts of p are orthogonal; 𝒲_L ≥ c_*²|Q|² ≥ ½|∇𝒞|²; the set |Q| = ρ_1 is treated separately.
- **Lemma 8.2.** v_0 = ∇ℋ_\*(p\*); Δ ≥ cμν sin²q; |ξ| ≤ Cκ^{−1}μν sin²q and 2|ξ|² ≤ Δ because μν ≪ κ²; the tail exp(−c√μ τ_\*) comes from the differential equation for q.
- **Lemma 8.3.** 2 dist + 2𝒞(Q) ≤ Cρ_Q², hence |Q| ≤ κ⁹; a detour in q would cost c√μ ≥ cκ^{1/4}.
- **Lemma 8.4.** (a) δ_1² = 2c_\*^{−2}/ℓ_0 ≤ 2κ and c_\*^{−2} = κ·κ^{−M_0}. (b) ℓ_0 = |e−e'|^{−1/2}. (c) the excess of the straight segment is ≤ ϱ|Δ|²/ℓ'; in the lower bound c c_\*²κ^{−M_0}/2 = cκ^{−1}/2 > 1.
- **Lemma 8.5.** Case 1: 3ν√μ against 1.4ν√μ. Case 2: the surgery gives −2δ² against −δ²; 0.59·0.088 = 0.0519 ≥ 0.042; ½·0.3·0.03 = 0.0045 ≥ 0.004. The mirrored argument for 𝓑^- does not use a symmetry v ↦ −v, as stated.
- **Section 9.** Step 1: both brackets are ≥ c_1ν√μ; |Δ𝔡| ≤ (π/N_0 + C/(κℓ))C/κ. Step 2: the arc has length ≤ Cρ_Q²/μ ≤ ρ_Q/4. Step 3: a curve near γ̂ crosses q = π(l+½) inside the gate, so γ̂ is minimal among nearby curves, hence locally minimizing. No symmetry of 𝓛 is used.
- **Section 10.** (max 𝗁)³ ≤ 8∫𝗁² ≤ Cκ^{20}, so 𝗁 ≤ κ⁶; |ϖ| ≤ C√μ; the truncation is inactive, since J_n^0 ≥ κ ≫ κ⁶. |y*|² = 22/35, y_1 ≥ 0.686, 2ϱ·0.68 = 0.085 ≥ 0.08. |x'| ≥ ϱ/4. J_n ≤ 2J_n^0 gives |w_n| ≤ 2√B ε e^{−a'n} at all times.
- **Corollary 3.2.** Signs and factors (|z_k|² = 2I_k, |z_k| = √2 η^{−1/2}|w_k|, s = ηt) are right; 𝐅 = η^{−3}P(√η ŵ) = O(η⁶).

---

## 5. Constants and the order of the choices

- *Theorem 1:* N → K = 6N, A = √5K → C' of (3.14) → C in "ρ_0 ≥ Cε" and c → ε_0. One C serves for the hypothesis and for the conclusion (take the maximum).
- *Theorem 3:* λ → Φ, P, F, C_0 (before a and ε; the factor 50 in (5.3) is an absolute number). a → B → M_* = 20B, β = 50B, M_0 = 40B+1, M_1 = 300B. Absolute constants: C of (8.5) → C_2 = 2C+1; C_3 → c_3 → c_1 = 0.004; C' of Step 1 → c_2 with ϱC'c_2 ≤ ½c_1. Then m_0(B). Then ε → m by (6.1) → κ, μ, ν, ρ_Q, ℓ, N_0.
- There is no circle: c_2 enters N_0 in Section 6.2, but it is determined by the absolute constants c_1 and C', which do not depend on N_0, m or ε.
- "Absolute" is used correctly: constants which depend on B occur only inside the proof of (W2) and are absorbed there by m ≥ m_0(B).

---

## 6. Second derivations of the two most critical steps

**(A) Lemma 8.5, Case 2, by one explicit subsolution which depends on X.** Let Θ(X_0) ≥ 0.1, 0 < δ' ≤ ρ_Q², and let γ be a curve from g to Π_{l+1} with ℰ_e(γ) ≤ 𝓑_e^+(g) + δ'. By Lemma 8.3 |Q| ≤ κ⁹ and q ∈ [π(l+½) − 0.1, π(l+1) + 0.1] on γ. Put

f(X) = Σ_ι 𝖠_ι(ϱe) cos(2Y_ι·X) − 10^{−3},  S(X,q) = −∫_q^{π(l+1)} ϖ_{f(X)}(q') dq',  p = ϱe + ∂_X S + ϖ_{f(X)}(q) k_P.

Then p·γ̇ = d/dt (ϱe·X + S). *Claim: p ∈ D_x.*
1. |∂_X f| ≤ Cκ and |∂_f ϖ_f| ≤ Cν√μ|sin q|. With D = |q − π(l+1)| ≤ π/2 + 0.1 the integral of |sin| between q and π(l+1) is 1 − cos D = sin²D/(1 + cos D) ≤ 1.2 sin²q. So |∂_X S| ≤ Cκν√μ sin²q.
2. Hence ½|p|² ≤ ½ϱ² + 10ϖ² + Cκν√μ sin²q.
3. |𝖠_ι(p) − 𝖠_ι(ϱe)| ≤ Cκ^{−1}|∂_X S| ≤ Cν√μ and |2Y_ι·Q| ≤ Cκ⁹. So for m ≥ m_0 the bracket in 𝒲_P is at least 1 + ν(f(X) + ½·10^{−3}), and 𝒲_P(p,x) ≥ 10ϖ² + 4·10^{−4}μν sin²q.
4. So ℋ(p,x) − E ≤ ν√μ sin²q (Cκ − 4·10^{−4}√μ) ≤ 0, because √μ ≥ κ^{1/4}. This is the place where "the pendulum is much faster than the phases" is used.

Integration gives ℰ_e(γ) ≥ S(end) − S(start) = ½𝒮(f(X_0)), and f(X_0) ≥ 𝖿_e + 0.59·0.1 − 10^{−3} = 𝖿_e + 0.058. With (8.10), (8.2) and δ' → 0

𝓑_e^+(g) − 𝓑_e^+(g°) ≥ ½·0.3·(0.058 − 0.01)ν√μ − C exp(−c√μ/κ) ≥ 0.007ν√μ − (exponentially small) ≥ c_1ν√μ.

For 𝓑_e^- take S(X,q) = ∫_{πl}^q ϖ_{f(X)}. This confirms the lemma without the surgery argument and without Lemma 7.2(c), (d).

**(B) Lemma 3.2 and the exponent 2N+1 by counting and scaling.** A term of order η^j in the normalized Hamiltonian is built from s ≤ j factors h_{i_1}, ..., h_{i_s} with i_1 + ... + i_s = j by s − 1 compositions. Each composition consists of one division by k·J and one bracket, and the bracket costs at most one further denominator. So there are at most 2(s−1) ≤ 2(j−1) denominators. {h_0, χ_j} returns the divisor, and so does {ℐ, χ_j}, up to the ratio ω_k. Hence ℐ_j has at most 2(j−1) denominators, and its bracket with an h_i has at most 2j−1 ≤ 2N−1. So dℐ̃/dt = O(η·η^{N+1}ρ^{−(2N−1)}).
*Scaling.* At distance ρ from an exact resonance the frequencies are of the order ηρ, and the relative size of the perturbation is θ = η/ρ². The estimate of ℐ̃ reads η^jρ^{−2(j−1)} = ρ²θ^j, and its derivative is ηρ·ρ²·θ^{N+1}. A drift of size ρ² is allowed in |J − J*|². So the time is (ηρ)^{−1}θ^{−(N+1)} = ρ^{2N+1}η^{−N−2} = ρ^{2N+1}ε^{−2N−4}. This is the time in Theorem 1.
(A direct recursion {ℐ_j, h_0} + Σ{ℐ_{j−i}, h_i} = 0 meets the solvability condition for harmonics with k·J* = 0. The conjugation in Step 2 of the paper avoids this question. For N = 1, 2, 3 the identities were also checked exactly, c7.)

---

## 7. Attempts to break the statements

- *One mode, plane waves:* invariant; no contradiction.
- *Theorem 1 at ρ_0 = Cε:* compared with Remark 3.3; sharp up to constants, no contradiction (Section 3.1).
- *λ → 0:* by Grébert and Thomann [GT12, Theorem 1.3] Theorem 2 is false for λ = 0. Accordingly the constants of Theorems 1 and 2 depend on λ, and the proofs divide by λ in (3.12) and in Step 3 of Section 4.2.
- *Theorem 3 against Corollary 1.2:* the data of Theorem 3 leave every bounded set of entire functions. In the last block |w_n(0)|e^{a''n} ≥ e^{10(a''−1.05a')m}/√2, which is unbounded for a'' > 1.05a'.
- *Theorem 3 against the conservation laws:* every p ∈ ℍ satisfies Σp_n = Σnp_n = Σn²p_n = 0 (Lemma 6.1(a)), and J^0 ⊥ ℍ. So mass, momentum and Λ are constant along the orbit, |J|² = |J^0|² + |p|² is almost constant, and p_U runs along a half circle.
- *Theorem 3 against Nekhoroshev in finite dimension:* the number of degrees of freedom is of the order log(1/ε), where exp(ε^{−c/n}) is bounded. No contradiction.
- *Theorem 3 with fast phases:* in a model with one phase the amplitude of the barrier function is (𝒮(A) − 𝒮(−A))/2 as long as the phase is slow, and it disappears when the phase is as fast as the pendulum (c9). So κ ≪ √μ is really needed, and it holds.
- *m odd:* then the switch frequency would be even and would collide with the chain. The paper takes m = 2^s. Correct.
- *Small a:* a → 0 gives B = 3; all conditions of Section 3.5 hold.
- *Lemma 3.1, Lemma 4.1:* random exact trials and an exhaustive search; no violation.

---

## 8. Computations (evidence only; exact where marked)

| Program | Result |
|---|---|
| c1 (exact) | Lemma 6.1 for (B,m) = (2,4), (2,5), (3,4), (5,4), (7,5); switch frequencies distinct for B < 60; \|y*\|² = 22/35 |
| c2 | all inequalities between exponents of κ in Sections 6-10 have a positive margin for B = 2,...,39, 100, 1000 at both ends of (6.1) |
| c3 | constants in (6.5), (6.6), (8.2), Lemma 8.5; Lemma 3.1 in 300 exact random trials |
| c4 (exhaustive) | Lemma 4.1 for L = 15, 20, 24, 35, 48, all indices up to 60 or 70: no violation |
| c5 (exact) | coefficient of \|w_0\|⁴\|w_n\|² in F_6 is λ²/(2n²) |
| c6 | Remark 3.3: \|w_1\|² changes by 0.0333ε³ for ε = 0.05, 0.02, 0.01 (claimed: at least ε³/120) |
| c7 (exact) | Lemma 3.2 for N = 1, 2, 3: orders 1,...,N of {ℐ̃, h} vanish identically; at most 2N−1 denominators in the remainder |
| c8 | the subsolution of Section 6(A) with true parameters (2600 digits): max(ℋ − E)/(μν sin²q) ≈ −1.0·10^{−3} < 0 |
| c9 | barrier model: amplitude 0.03166 for slow phases (predicted 0.03166), 0.0035 for fast ones |
| c10 | (5.8), (5.9) against numerical derivatives of Λ + Z_4 + P in the variables w (80 digits, toy parameters, both signs of λ): differences below 10^{−48}ε^{14} |

---

## 9. Literature, credit, quotations

**Quotations.** All quotations are exact, and the pages and theorem numbers are right: Bourgain 1997 (p. 20 of the preprint, both quotations), Pöschel 1999 (Remark 3, p. 1588), Kuksin 2004 (pp. 20, 22 of the preprint), Bourgain-Kaloshin (abstract), Bernier-Camps (p. 3), Camps (p. III-9), Bernier-Camps-Grébert-Wang (p. 4), Kaloshin-Levi-Saprykina (p. 4), Bolotin-Treschev (Section 1). All 24 entries of the bibliography are right (22 published papers, compared with Crossref; two arXiv preprints).

**Descriptions.** Those of Bambusi (mp_arc 98-153: Theorem 1.1, Corollary 1.4, Remarks 1.5, 1.8), Pöschel, Kuksin, Faou-Grébert, Bernier-Faou-Grébert, Bernier-Camps, Bernier-Camps-Grébert-Wang, Bambusi-Gérard, Liu-Xiang, Yu-Li (both papers), Grébert-Thomann, Giuliani, Giuliani-Guardia, Berti-Bolle, Bolotin-Treschev and Maspero are correct. The sentence on F = 0 in Section 1.2 follows from Maspero, Theorem 1.2. Only the sentence on Bounemoura is misleading (F7).

**Is one of the theorems known?** To my knowledge no.
- *Theorem 1, Corollaries 1.1-1.3.* The closest results are Bambusi's Theorem 1.1 and Corollary 1.4. His bound ε^{2+1/n} for n modes is useless for n ≈ log(1/ε)/(2a), because then ε^{1/n} = e^{−2a}. For his classes of entire functions his times are longer and his bound for the change is weaker; the paper says so.
- *Theorem 2.* The closest results are Bernier-Grébert (with parameters, F3) and Huang (KdV near finite gap tori, F4). Neither contains it.
- *Theorem 3.* The closest results are Bourgain-Kaloshin (abstract only), Bounemoura and Yu-Li. None contains it.
- My own searches (arXiv and web, 30 December 2026, about a dozen queries) found no paper which contains one of the theorems. Recent related papers, not in conflict: arXiv:2610.26044v1 (Bernier-Procesi, invariant tori), arXiv:2610.29307v1 (= [YL2]), arXiv:2610.34601v3 (Huang), arXiv:2303.07459v1 (Feola-Massetti, Sobolev norms only).

**Is the credit fair?** Yes, after F3-F7. The paper says openly what could be read only in an abstract or a review.

---

## 10. Sentences stronger than the proofs?

I tested every claim of the abstract and of Sections 1.1-1.9 against the proofs. None is stronger than what is proved. In particular the following are correct: "for some of them it fails" (abstract); "how, for the class 𝒫(C_0), the answer depends on the decay of the data" (L280); "a positive answer cannot be based only on the properties which define the class" (L288); "no exponent M > C_1 is admissible for all a > 0" (L290); "All constants in these estimates are independent of the number of degrees of freedom" (L265); "No theorem of the papers in the list of references is used in the proofs" (L296). The restrictions in Section 1.5 (non-local F, data depending on ε, no fixed profile, no typical data, no exponentially long times) are complete and honest. One sentence is weaker than what is proved: F2.

---

## 11. Readability

An expert who sees the paper for the first time can follow it. Section 1.6, the list of parameters in Section 6.2 and the paragraph on their meaning (L955) help. The notation is heavy but consistent within each section; q is used for the number of denominators, for an index in Lemma 4.1 and for the angle of the pendulum, and p for the momentum and in Remark 3.3. No change is necessary. Superfluous: the parenthesis in F10. Possible simplification: O3. No passage is wrong apart from F1, F8 and F12.

---

## 12. What I could not check

- Bourgain 2000 (J. Anal. Math. 80; only a review), Bourgain 2004 and Bourgain-Kaloshin 2005 (only abstracts and descriptions by others), Kuksin-Pöschel 1996 (only quotations), Kuksin 2008 and the draft of Kappeler and Kuksin (only through Huang) are not openly available. If one of the first three contains related remarks, the novelty paragraph (L284) already allows for it. A human with library access should look at them before the results are called new.
- I did not check the rate and the narrow-strip theorem of `INDEPENDENT-PROOF-1.md`, nor other papers of the project.
- The "We read ..." remarks of the four new entries in the diff describe what I read. The writer must read these passages himself or change the remarks.
