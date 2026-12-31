*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the paper `papers/p344-lossless-decoupling-paraboloid-three-dimensions.tex`, on Appendix B with Sections 3.1 to 3.4 and 5 of its version before the corrections (sha256 `6609ed07af32a969...`). The corrections are carried out in the published version. No human has checked the paper or this report. sha256 of the original report: `b448f7705b951a58343d29eaf27e6c0ca929568abfcab11af4b19219ad574b27`.*

# Audit C: Appendix B with Sections 3.1 to 3.4 and Section 5

*Report of an AI agent, 30 December 2026. No human and no proof assistant has checked it.*

Object: `p344-lossless-decoupling-paraboloid-three-dimensions.tex`, sha256 `6609ed07af32a96939a5e6c4afd6e1ce39d80e4de2578260d3025dee03d37c09`, 63 pages. "l. 881" means line 881 of this file. The notation is that of the paper.

## 1. Verdict

**The paper as a whole, as far as my part decides it: VALID WITH MINOR FIXES.** One correction is needed, a wrong section number in a citation (F1). It does not touch the mathematics. Every numbered statement of my part is **VALID**. I found no gap, no false step, and no statement that claims more than its proof gives.

What my part proves: for 2 < p < 4 and every τ in (0,1], K ≤ C_τ + τK + C_τM^♯ (Proposition 3.7), and Theorem A follows from Propositions 3.1 and 3.7 and Theorem 3.8. I did not check Theorem 3.8 (Sections 6 to 12 and Appendix A).

I went through every step eight times. The first two readings were finished, and my opinion was written down, before I opened an earlier audit.

| Statement | Line | Verdict | Its constants depend on |
|---|---|---|---|
| Proposition 3.1 | 414 | VALID | p, p_0, L, A_0, Λ, K_0 |
| Definition 3.2, identity (3.7) | 466, 481 | VALID (well posed; (3.7) is exact) | none |
| Lemma 3.3 | 501 | VALID | (a) none; (b) the function A; (c) 𝔫, N_0, the bounded set |
| Lemma 3.4, (3.10) | 525, 540 | VALID | none, the factor is K itself |
| Definitions 3.5, 3.6 | 546, 565 | VALID (well posed) | none |
| Proposition 3.7 | 571 | VALID | b_*: p. σ: p, κ. C_τ: p, κ, ε, λ, τ. Λ_0: p, L, A_0, κ, ε, λ |
| Theorem A from 3.1, 3.7, 3.8 | 589 | VALID | p, L, A_0 |
| (5.1) to (5.5) | 889 to 908 | VALID | none, all absolute |
| Lemma 5.1, (5.9) to (5.13) | 946 to 1061 | VALID | window data (see below) |
| Lemma 5.2 | 1001 | VALID | (a) window data and C_*; (b) η only, the constant is 2/η |
| Lemma 5.3 | 1065 | VALID | window data, not β_i |
| Lemma 5.4 with (5.14) to (5.16) | 1082 to 1124 | VALID | window data, C_1, C_2 |
| (5.17), (5.18) | 1136 | VALID | window data |
| Lemma B.1 | 2135 | VALID | C_0: p. Λ_0: L, A_0, ε_1, λ_1 (κ_1 is not needed) |
| Proposition B.2 | 2163 | VALID | τ, p, the tolerances that are named |
| Lemma B.3 with (B.1) to (B.11) | 2215 | VALID | μ̃, c_1, c_2, C: p. C_ϑ: p, ϑ |
| Lemma B.4 with (B.12) to (B.22) | 2271 | VALID | p, c_1, ε_0 |
| (B.23) to (B.39), in particular (B.25) | 2402 to 2535 | VALID | p, ν_0, τ', the tolerances of rank r+1 |
| Lemma B.5 with (B.40) to (B.52) | 2542 | VALID | σ_1, b_1, b_*: p. σ_2: p, κ. C_δ: p, δ |

*Window data* are p, N_2, c_𝒰, C_𝒰, δ, L_0, L_1 and finitely many derivatives of Ψ̂. No constant depends on ρ, K, the number of caps or the functions. The constants of Sections 5 and B.2 to B.6 also do not depend on s, B, β_i, or on the tolerances of the rank under consideration.

I also checked the tools that my part uses: (H1) to (H4), Lemma 4.1(i),(ii), (4.4), Lemma 4.6(b), Lemma 3.9. They are right.

*Order of the constants.* Some constants are named before they are chosen (N_2, μ̃, b_1, δ, σ_r). The text announces each of them, and the order in Section B.9 is right. The tolerances of all ranks are fixed before τ. This is possible because the constants of Lemma B.4 depend on p only. The numbers ϑ, ν_0, τ', Q_*, α_1, Y, Z_0, Z_1 enter only C_τ.

## 2. Findings

Corrected text for all six points was delivered as a patch, which has been applied (F6 with the wording of the report on Sections 1 to 6). Only F1 is necessary.

**F1. Wrong section number (must be corrected; citation only).** Introduction of Section 5, l. 881. The text cites [Wan26, Section 5] for the method of windows and trees. In version 2 of that preprint this is Section 4, "Frequency windows and weighted orthogonality", with 4.1 on pairs of windows, 4.2 on thin slabs and 4.3 on small layers. Section 5 is "Raising the rank with a quadratic defect". Corrected text: `\cite[Section~4]{Wan26}`.

**F2. Two borrowed ingredients are not named (recommended; credit).** Section 1.6, l. 265. Line 261 promises to say precisely what is taken from whom. Two ingredients of Appendix B are missing:
- the two truncations in Section B.6, that is (B.32) and the exceptional set 𝒳'_t. They are Yang's (Sections 6.6 and 6.8); Wang, Section 6.1, also credits them to him;
- the stopping time t_* = ϑs^(−2). It is Wang's (Section 3.2).

The earlier paper [PI26, Section 1.4] names both. Corrected text: "…the weighted square estimate, the averages that turn a pair of windows into a new normal, and the two truncations in the sum over the remaining pairs are due to Yang […]. The version with a quadratic error, a separation parameter s, a stopping time of the heat flow that is fixed by s, and a continuous modulation variable is due to Wang […]."

**F3. An earlier result for the top rank (optional; credit).** Section 1.6, l. 275. The text says that (1.9) for n = 3 is proved in [PI26] for p ≤ 3 and, for each fixed τ, up to an exponent larger than 3 that depends on τ. For exponential sums an inequality of this kind for 3 ≤ p ≤ 3 + c_τ is Yang's Proposition 6.8. One sentence was added.

**F4. (4.4) is stated for special systems only (optional; precision).** Section 4.5, l. 800 and 806. Section 5.1 and Appendix B use (4.4) for waves that belong to no special system. Its proof needs only Lemma 3.3(b) and is right for every wave. It is now stated in this generality.

**F5. The conditions on α_2 and κ_2 are scattered (optional; readability).** Section B.9, l. 2709, names (5.7), (B.50) and (B.51), and then says only "κ_2 small". The conditions on κ_2 are κ_2 ≤ c_μμ̃ (Lemma B.3), ‖𝖭^(−1)‖ ≤ 2 and R ≤ 1 (Step 1 of Section B.7), and those of Section B.8. The number α_2 must also be small for (W3) in Section B.7. All these conditions have constants that depend on p only, so there is no circle. They are listed now.

**F6. Source of the induction over the tree (optional; provenance).** l. 2714. The Provenance says that the layers were replaced by an induction, but not that one of the three reports had proposed it (`AUDIT-1-DIMENSION-3.md`, Section 7.1, with the same claim V ≤ (2/η)𝔢 and the same two inequalities).

## 3. The four points to be checked first

**(1) Lemma 5.2(b) with η = 1, and class (A).** Both uses are right.
- For η = 1 the two brackets in the proof are x + 2(1−x) = 2 − x ≤ 2 and 1 + 2x ≤ 2 for 0 < x ≤ ½. So the constant is 2.
- The proof uses only 0 < x_A ≤ ½. It does not need x_A to be computed from the measure that is summed. So it holds for 𝔢, although x_A is defined by 𝔪.
- Retained pairs have Q_A ≥ Q_\*. Hence, for one colour, Σ𝔪(A_−) ≤ Q_\*^(−1)ΣQ_A𝔪(A_−) ≤ 2𝔪(ℝ³)/Q_\*, and the same with 𝔢. At most C pairs belong to one parent, and there are at most C colours. This is (B.31).
- Class (A): Q_A^(q−1) ≤ Q_\*^((q−1)/2)·Q_A^((q−1)/2), and Lemma 5.2(b) with η = (q−1)/2 > 0 sums the second factor.
- The classes may be treated separately, because Lemma 5.4 holds for arbitrary sets 𝒫_A of pairs.

**(2) Rank two without smallness of b.** This is right. The matrix is B = b(e_1−e_2)(e_1−e_2)^T + e_3e_3^T, so ζ·Bζ ≥ ζ_3² for every b ≥ 0. The bound b ≤ ½ is needed only for uniformity.
- Let ζ, ζ' be in a ball of radius ϱ_0 on which |ζ_3| ≥ 4ϱ_0, and let x = ζ_1−ζ_2, x' = ζ_1'−ζ_2'. Then ζ_3ζ_3' ≥ 16ϱ_0² (the text uses only 8ϱ_0²) and b·xx' ≥ −ϱ_0². So ζ·Bζ' ≥ 15ϱ_0², and the text claims 4ϱ_0².
- Lemma B.3 uses only ‖B‖ = max(2b,1) = 1 and κ_2 ≤ c_μμ̃.
- Lemma B.4 concerns scalar functions, so b cannot enter.
- The finite set 𝔉 and the balls 𝒰 of rank two are chosen for all b ≤ ½ at once. The number b_1 comes from the balls of rank one and is used only for b_*. So there is no circle.

**(3) σ_1, b_1, σ_2 and N_1 = 7/2.** All are right.
- σ_1 = √2·c_d < 1 because c_d ≤ ½. From c_d ≤ |d_0'| ≤ C_d we get b = σ_1²/(4|d_0'|²) = c_d²/(2|d_0'|²) ∈ [b_1, ½] with b_1 = c_d²/(2C_d²). These numbers depend on p only.
- σ_2 = b_*√κ gives ‖B_new‖ = σ_2²‖𝓛_1‖² ≤ σ_2²/b_*² = κ.
- Step 3 of Lemma B.4 needs N_1 ≥ 1/a + (3/2)(r−1). For r = 1 the right side is 1/q < 1. For r = 2 it is 2/q + 3/2 < 7/2.
- (B.27) needs 2N_1 < N_2 − 3, that is 7 < 17.

**(4) Raising the rank (Sections B.7 and B.8).** I derived all formulas by hand and confirmed them with exact symbolic computation (`test_exact.py`) and with 6000 random numerical cases (`test_raise.py`).
- *Form of the functions.* g_new = B_new·Z + const, and w_new has the gradient 2g_new + e_ι/β_ι with β_i = β_(r+1) = 1 and β_l = R. The three gradient identities behind this hold identically in the labels, as long as 𝖭 and 𝖬 are invertible.
- *Rank one to two.* The rows of 𝓛_new are exactly −b^(1/2)ê, b^(1/2)ê, ê^⊥.
- *Rank two to three.* The minors {i,l} and {l,3} of 𝓛_1 have the absolute value b^(1/2)/|𝐦_(3,3)| + O(κ_2) with 𝐦_(3,3) → 2d_3. The minor {i,3} tends to 0. After renaming i→1, l→2 this is (S1). By Lemma 3.9(a), which uses only these two minors, F_1 and F_3 are tight, with a constant that depends on b_* only.
- *(S2)* holds with one common T𝖯, one D_(0,new) = D_0Rσ_r, and the labels g_(*,new) + 𝓛_newθ/D_(0,new).
- *(W1) to (W4).* (W1) and (W2) follow from (B.50) and (B.51), (W3) from the smallness of α_2, which depends on p only, and (W4) from the common matrix T𝖯. The delicate point is |Z_1−Z_2| ≤ C(δ+ε_r)/σ_r². With Δ = (z_1−z_2)/R, the i-th component of 𝖴^(−1)Δ is 𝐧·(z_1−z_2), and (B.45) bounds it for all three families.
- So **every** system of rank three that comes out is special in the sense of Definition 3.5, with the parameters (κ,ε,λ,b_*,σ_2), β_1 = β_3 = 1 and β_2 = R ≤ 1.

## 4. Points of special care

**(a) Is K always the constant of the same class? Yes.** Every use of K goes through Lemma 3.4. The changes of variables only replace T by T𝖯. The pieces still lie in caps with the old ρ, L, A_0, and all index sets Θ are subsets of one Λρ-separated set.

**(b) Mass and energy.** Both stay additive.
- 𝔪 and 𝔢 are measures on the space of labels. All further indices (words, v, 𝐳, ν, y') are coordinates of the Hilbert space, not separate waves.
- U_h^♭ has mass ≤ Cm_h with C independent of δ, and Ū_(h'')^♭ has mass ≤ C_δ·m̄_(h''). The functions that enter M_(r+1) are normalised, so their mass is ≤ 1.
- The energies come back through √(m_+m_−)(E_+/m_+ + E_−/m_−) ≤ C√(E_+E_−), which uses (B.30), and the Cauchy–Schwarz inequality.

**(c) Hidden log(1/ρ)? No.** Sums over scales use Lemma 5.2(b) only. Integrals in time use Lemma 4.1(ii). The other series run over ratios of scales and converge: Σ(k+1)^(−2) for (B.20), Σk²2^(−k/2) in Step 3 of Lemma B.4, Σ2^(−10k) in (B.27). The number of colours is bounded in terms of p only.

**(d) The hypothesis (r−1)p < 2r.** It is used at one place, in (B.11) for r = 2, as a = q/2 < 1. The constant there grows like 1/(4−p), which is harmless because p is fixed. Separately, q < 2 is used in Lemma 5.4 (convergence of c_q) and in (5.17), p/(r+1) ≤ 2 in Section B.6, and q > 1 in the classes and for Z_0, Z_1. Theorem A uses the recursion at p_0 = (p+4)/2 < 4.

**(e) Comparison with the sources.** See Section 8.

## 5. The other steps

**Is the compactness argument (Lemma B.4) complete? Yes**, also for functions with values in a Hilbert space and uniformly in ρ.
- Only the scalar functions u_i = |U_i|² enter, and the lemma holds for all bounded integrable u_i ≥ 0. So the Hilbert space, ρ and the caps cannot matter.
- The exceptional set is defined with constants that are fixed before the contradiction hypothesis (B.21): the constant in (B.20) by Chebyshev's inequality, and C_1 in Step 3. Its measure is at most ε_0𝒟.
- (B.12), (B.20), (B.21) and the definition of ℬ_j are invariant under translation, parabolic scaling and multiplication of each u_i by a constant. The factors u_i^(iς) in 𝒱 change only by a constant phase.
- (B.12), (B.20) and (B.22) bound f_i in L² on balls by a power of the radius, uniformly along the sequence. So weak limits exist, and the test against the rapidly decaying Ψ̃_l passes to the limit.
- The limit f_i^∞ has its spectrum in {ξ_j = 0}. So f̄_i = h_(1/2)*f_i^∞ is a polynomial along e_j, and |∂_jf̄_i(0)| ≥ c_1 for every i, by the definition of ℬ_j.
- Both cases are treated. If G_0 = 0, divide (B.20) by G². If G_0 > 0, the functions 1 + G_0f̄_i are nonnegative nonconstant polynomials along e_j, and √Φ grows. Both contradict the bound C·log⁴(2R_1).

**Decisive checks in the remaining steps:**

| Place | What had to hold |
|---|---|
| Proposition 3.1 | m ≤ C and E ≤ Cν(G) for the weighted functions; p < p_1 < p_0 makes both sums converge; the weights give CA^p |
| Proof of Theorem A | K ≤ C + K/2 with K finite by (3.2) |
| (5.5) | integration by parts in v with \|ϱ'\| ≤ 5ϱ, no boundary terms |
| (5.10), (5.11) | 1 − 6√3/100 = 0.896 ≥ 4/5, and 0.8 − 2√3/32 = 0.69 ≥ 1/4 |
| Five grids | each of the three statements fails for at most one family |
| Lemma 5.2(a) | P_+ and P_− both meet the slab for boundedly many scales only |
| Lemma 5.3 | the long translation is a bounded multiplier and a shift of v by at most \|a\|, since s ≤ R; β_i cancels |
| (5.17) | (p−2)q' = p, (q−1)/q = 1/q', and the powers of 𝔪(A) add up: (q−1)/q' + 1/q' = q−1 |
| Lemma B.1 | Λ ≥ 4L, Λ ≥ 2L/λ_1, Λ² ≥ 4(L²+A_0)/ε_1, and D_0 large in terms of L, A_0, κ_1 |
| Lemma B.3 | order η, μ̃, c_1; the error s⁴t_* = ϑs² ≤ ϑ; cutoffs in the integrations by parts |
| Section B.4 | C·2ε_0 = c_2/2 absorbs the exceptional sets; t ≤ t_* gives R ≥ s |
| (B.33) | (m_−/m_+)E_+ ≤ (Y/α_1)E_− |
| (B.36) | 𝒳'\_t is counted with Σ𝗆_R ≤ C/Q_\*, not with the number of scales |
| (B.38) | total power of S: q − 2 + 2 − 𝗉 − (r−1)𝗉/2 = 0 |

## 6. Two second derivations

I consider the sum over all scales and the raising of the rank the most critical steps.

**(I) Lemma 5.2 by telescoping.** For a label g let q_k(g) be the product of the factors along the path of g down to level k. So q_k = Q_A on each parent A of level k. Let N_k = ∫q_k^η d𝔫. From level k to k+1 only the children P_± of parents P with a group change q_k. Hence

N_k − N_(k+1) = Σ_P Q_P^η[(1−(1−x_P)^η)𝔫(P_+) + (1−x_P^η)𝔫(P_−)] ≥ (η/2)Σ_P Q_P^η[x_P𝔫(P_+) + 𝔫(P_−)],

because 1−(1−x)^η ≥ ηx and 1−x^η ≥ 1−2^(−η) ≥ η/2. The sum over k telescopes and is at most 𝔫(ℝ³). This is (b), and it shows why no logarithm appears.

For (a) let J_k = Σ𝔪(A)/Q_A over the parents A of level k that meet the slab and have 𝔪(A) > 0. Since 𝔪(P_+)/(1−x_P) = 𝔪(P_−)/x_P = 𝔪(P_+) + 𝔪(P_−), a parent P contributes to J_(k+1) at most 𝔪(P)/Q_P if only one of P_± meets the slab, and at most twice this otherwise. By (5.11) the second case occurs at boundedly many levels only. So J_k ≤ C𝔪(ℝ³).

**(II) The change of variables is forced.** A function with the new index ι needs ∇w_new − 2g_new = e_ι/β_ι. For r = 2 and σ = σ_2 this means

𝖯^T(e_i+2g_i) = (Rσ)²e_i, 𝖯^T(e_i+2g_3) = (Rσ)²e_3, 𝖯^T(e_l+2g_l) = Rσ²e_l.

These nine linear equations determine 𝖯. Put y = 𝖯^T/(Rσ), so 𝓛_new = y𝓛. The difference of the first two equations is y·Bd_0 = (σ/2)(e_3−e_i). In the limit κ_2 → 0 the others give ye_i = 0 and ye_l = σe_l, hence ye_3 = (σ/(2d_3))(e_3−e_i) − σ((Bd_0)_l/d_3)e_l. So the rows of 𝓛_new are

- row i: −(σ/(2d_3))ê^⊥,
- row l: σ(±b^(1/2)ê − ((Bd_0)_l/d_3)ê^⊥),
- row 3: (σ/(2d_3))ê^⊥.

The minors {i,l} and {l,3} have the absolute value σ²b^(1/2)/(2|d_3|), and the minor {i,3} is 0. This agrees with Section B.8. It also explains why F_1 and F_3 are tight and F_2 need not be. For r = 1 the same equations give y(0,ê) = (σ_1/(2|d_0'|))(e_2−e_1). The remaining freedom is used for y(0,ê^⊥) = e_3, and this is the normal form of rank two, exactly.

## 7. Attempts to break the statements

None of them succeeded. *Numerical evidence is not proof; no step of my verdict rests on it.*

- **Lemma 5.2(b).** Balanced binary trees, chains with x_A = 1/N over N scales, energy concentrated in A_− at every scale, and random trees. The best constant is 1/(1−2^(−η)) ≤ 2/η, with equality at η = 1. Chains with x_A = ½ and 𝔫 concentrated in A_− at every scale approach it.
- **Rank two up to b = ½.** The smallest value of ζ·Bζ' over all balls that Section B.4 allows is 16ϱ_0², for every b ≤ ½ (the text claims 4ϱ_0²). Indeed ζ·Bζ' is the scalar product of the vectors (√b(ζ_1−ζ_2), ζ_3) of ζ and ζ'. These lie in a planar disc of radius ϱ_0 whose centre has a distance d ≥ 5ϱ_0 from 0, and the smallest scalar product of two points of such a disc is (d−ϱ_0)².
- **p → 4.** The constant in (B.11) is about 2 for p = 3, 130 for p = 3.96 and 1330 for p = 3.996. At p = 4 the form is no longer bounded below in this way, in agreement with Proposition E.
- **(5.5).** In 300 random cases with all words summed, the identity holds up to 6·10^(−14), with |H_ℓ| ≤ 0.39|U|² (claimed 2) and |H_0| ≤ 3.1|U|² (claimed 5).
- **(B.10).** The evolution formula behind it is exact up to rounding for r = 1 and 2.
- **Lemma B.4.** The constant in (B.15) was at most 2.4, and G² ≤ 3.1·𝔮_k^(1/2) in Step 3.
- **Lemma 5.4.** In a scalar model the ratio of both sides stays below 1.8 for q from 1.05 to 1.98.
- **Raising the rank.** In 6000 random cases the form (3.6) holds up to 4·10^(−14), and the minors agree with b^(1/2)/|𝐦_(3,3)| within 0.6 percent.

## 8. Comparison with the works that Appendix B follows

I read these at the source: K. Yang, arXiv:2612.31158v1 (18 December 2026), Lemma 5.2 and Section 6; Z. Wang, hexagon:2612.09439v2 (27 December 2026), Sections 2 to 6; the earlier paper [PI26] of the repository (30 December 2026); Guth–Maldague–Wang, arXiv:2009.07953v1, Theorem 1.2; J. Du, arXiv:2612.14426v1 (9 December 2026), Theorem 1.2 and Section 5.

I also checked the other citations of Section 1.6 at the source: Bennett–Carbery–Tao, arXiv:math/0509262v1, Sections 3 and 4; Tao, arXiv:1907.11342v2, Theorem 1.12; Lewko, hexagon:2612.09974v2 (28 December 2026), Theorem 1; Lai–Xu, arXiv:2612.26385v1 (16 December 2026), Theorem 1.2 and Sections 2 to 4; Oliveira–Ramos, arXiv:2612.38022v1 (22 December 2026), Theorem 1.3.

- **Correspondence.** Lemmas B.1, B.3, B.4, 5.2, 5.3, 5.4, B.5 are Lemmas 7, 9, 10, 11, 12, 13, 14 of [PI26]. Lemma B.4 is Yang's Proposition 6.11 and Wang's Lemma 3.1. Lemma 5.4 is Yang's Lemma 5.2, the tree is his Lemma 6.15, and the raising of the rank his Lemma 6.19.
- **New compared with Yang and Wang.** Functions with spectra in caps and the norm ‖·‖_*; two measures 𝔪 and 𝔢 on one tree; the classes (B) and (C); windows in the labels only, with 𝐳 as a coordinate of the Hilbert space. All this is from [PI26], as the paper says. New compared with [PI26] are the powers of Q_A in place of layers, the exact normal forms (S1) and (S2), and that no smallness of b is needed. Wang uses the smallness of the corresponding part of B for the analogue of (5.6) (his (4.1)).
- **Independence.** No step of Appendix B rests on a quotation of the unrefereed preprints. Everything is proved in the text.
- **Is Section 1.6 fair?** Yes. Every credit that it gives is right, and all statement and section numbers in the citations of these ten works are right except F1. F2 is a real, small omission. F3 would be a courtesy.

## 9. Earlier audits

I opened them after my opinion was fixed. The three reports on the first text (one VALID, two VALID WITH MINOR FIXES) find no gap. Of the two reports on [PI26], `AUDIT.md` found one gap in the first version, the uniformity in p of the detection lemma, and repaired it by its addition A1. It matters only for the exponents at and beyond 2n/(n−1) in [PI26, Theorem B]. Here p is fixed, so it plays no role. All corrections that concern my part are in the present text. I do not disagree with these reports on any point. Two of my observations are not new: `AUDIT-3-DIMENSION-3.md` had noted that b need not be small, and that the change of variables is forced.

## 10. Readability

An expert can follow my part on a first reading. No passage is superfluous. Three remarks, none of them necessary:
- One sentence at the start of Section B.7 would help: "The change of variables is forced: a wave of index ι needs ∇w_new − 2g_new = e_ι/β_ι, and (B.47), (B.48) solve these equations."
- In Appendix B the letter X has three meanings (∇log u_i in Lemma B.3, log u_i(½,·) in Lemma B.4, the cost in (B.28)), and b has two (the entry of B, and the scale of Lemma 3.3(c) at l. 2598).
- The proof of Lemma 5.2(b) could be replaced by the shorter one in Section 6 (I).

## 11. Limits

- I did not check Sections 6 to 12 and Appendix A. From Section 4 I checked only what my part uses.
- This is the work of an AI agent, not a formal verification.
- No step was stopped by the platform. I changed no file of the repository and pushed nothing.

The test programs `test_*.py` are in `checks-dimension-3/paper-audit-c`.
