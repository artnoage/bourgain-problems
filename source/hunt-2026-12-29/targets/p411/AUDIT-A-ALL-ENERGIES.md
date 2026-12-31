*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-ALL-ENERGIES.md`; the three findings of Section 9 are carried out there. The programs are in `checks/audit-a-all-energies`. sha256 of the original report: 5eca2e0c0907efe7854608d9872fbd5ec723bddfbf9f61dfa5c003f58557dee8.*

# Audit A of `NOTE-ALL-ENERGIES.md`: Sections 1 to 5, Section 9, and the interface to Sections 6 to 8

**Object.** The first version of `NOTE-ALL-ENERGIES.md`, sha256 3f7ef748127a15bd672ec7c36f6f1b8952ded428169435defe4eea538f509f47. It builds on `RESULT.md`, sha256 9e9cdf0ed423cca54ed65cf491a31edeadee7c93c20a589bbb9ac5d82544eeaf, called V1 below. Both hashes were checked at the start and again at the end.

**Date.** 30 December 2026.

**Method.** I read both texts completely. I went through Sections 1–5 and 9 line by line by hand in six passes, the last ones with the text and V1 side by side. I also re-derived the proofs of [V1, Prop. 4.1, Prop. 5.1, Lemmas 5.2 and 6.1–6.4], because the new text uses or modifies them. For the three steps I consider most critical I give a derivation of my own (Section 5 below). The quoted papers were opened at the quoted places. I tested the statements on explicit examples and numerically; the numerical results are evidence only and carry no part of the verdict. I did not look at any other report on this text.

## 1. Verdict

**My part as a whole: VALID.** I found no mathematical error, no gap, no circular choice of constants and no hidden smallness or genericity assumption. There are three cosmetic remarks (Section 9 below); none of them affects a proof.

| Statement | Verdict | Remark |
|---|---|---|
| Section 1: examples (i)–(iii), remarks (0)–(5), 1.3 | VALID | |
| Theorem 1 (0), estimate (1.3), closed sets {𝗆 ≤ 𝗊} | VALID | |
| Theorem 1 (a)–(d) | VALID | as far as my part is concerned; rests on Sections 6–8 (Audit B) |
| Corollary 2, with (i) and (ii) (proof in 8.7) | VALID | as far as my part is concerned; rests on Sections 6–8 (Audit B) |
| 1.4, every use of V1 | VALID | all hypotheses are satisfied, see Section 3 below |
| Proposition 2.1 | VALID | |
| Lemma 2.2 | VALID | |
| (2.6), Proposition 2.3 | VALID | |
| (3.1)–(3.3), Lemma 3.1 | VALID | |
| Lemma 3.2 | VALID | |
| Lemma 3.3 | VALID | |
| (4.0), (4.1), Lemma 4.1 | VALID | |
| Lemma 4.2 | VALID | |
| Lemma 4.3 | VALID | |
| Lemma 4.4, remark on the constants | VALID | |
| Lemma 5.1 | VALID | |
| Lemma 5.2 | VALID | |
| Lemma 5.3 | VALID | |
| Theorem 3 (Steps 1–5, cases (i), (ii), (iii)) | VALID | |
| Section 9: list of interactions, comparison with ε = 0, consequences (1), (2), (3) | VALID | |
| Section 9: credit and description of the literature | VALID | accurate and fair |
| Interface between Sections 1–5, 9 and Sections 6–8 | VALID | |

**Limits of this audit.** Theorem 1 (a)–(d) and Corollary 2 rest on Sections 6–8. I read those sections and Section 10 completely and checked what they take from Sections 1–5 and in which form. While doing so I saw no error there, but this is not an audit of them. The complete audit of Sections 6, 7, 8 and 10 is Audit B. The one-particle theorems quoted in [V1, Section 2] and Theorem 5.1 of Bourgain–Kachkovskiy (BK) are quoted results. I compared the one-particle theorems with the sources and did not re-prove them. For BK Theorem 5.1 I also went through the proof.

## 2. The points of special care

### (a) 1.2, 1.3 and 1.4

**Closed sets, measurability.** 𝒦_𝗊 is defined by four conditions. "ω ∈ DC(1/𝗊)" and "(Φ) with c₀ = e^{−𝗊}" are closed. For (L)_M and (F)_M the function 𝒥 is continuous in all variables, so {𝒥 > const} is open. In (F)_M one also needs that the set {(ω,θ) : θ ∈ 𝔉_M(𝔬)} is closed, which is true because it is a finite union of sets given by non-strict inequalities. The measure of the t-section of an open set is lower semicontinuous, so "measure ≤ const" is a closed condition, and intersections stay closed. All four conditions become weaker when 𝗊 increases, so {𝗆 ≤ 𝗊} = 𝒦_𝗊. Hence 𝗆 is lower semicontinuous, in particular Borel measurable. The sets do not depend on U, because (L)_M is required for all U ∈ 𝒱(C_int) with sup|U| ≤ e^{−𝗊}.

**(1.3).** With M₂ = C₁₆𝔡^{2/ε} one needs 𝗊 ≥ max(M₂, 2γ₃M₂^{2/ε}), and M₂^{2/ε} = C₁₆^{2/ε}𝔡^{4/ε²}. This gives C₁₇ = 4/ε². Here ε = min{σ²/100, 1/(200C₉), c₃ε_a/20}. The number C₉ depends only on C_int: the count in Lemma 4.3 is a polynomial in M of degree C_int+5 whose coefficients depend on λ through Υ, and these are absorbed by M ≥ C. The number ε_a is absolute. So C₁₇ depends only on C_int, as claimed. C(ω) contains the constant of Ge–You–Zhou, which is not uniform in ω, and the scale from which on (F)_M holds. The text says this correctly and claims no uniformity.

**Order of the choices.** σ₀, σ, b, ϖ, c₃ are numbers; then Υ, C₉, ε_a; then ε; then C₁₆. No constant is used before it is chosen.

**Conversely**, 𝗆(ω,φ) = 𝗊 < ∞ gives ω ∈ DC(1/𝗊) and c₀ ≥ e^{−𝗊}, so 𝗆 = ∞ if c₀ = 0 or ω ∉ DC_*. For fixed φ ∉ ½+Z, c₀ > 0 for a.e. ω follows from Borel–Cantelli for j ≠ 0 and from ‖φ−½‖ > 0 for j = 0.

**Examples and remarks.**
- The counts in (i) and (ii) are right (4M+2R+2 and (2M+1)^{C′}(4M+2R+1)+1).
- In Remark (3) the exclusion of E = 0 in (a) is really necessary: for p = 0 and θ₁+θ₂ = ½ the bounded solution exists for every ω.
- In Remark (4) the set in question is estimated by a sum over j. If the threshold exceeds ½, the condition for j = 0 cannot be satisfied, so the statement is empty and correct.

**Corollary 2.** A_{𝗊,c} is a Borel set (its complement is a projection of a σ-compact set), and |A_{𝗊,c}| → 1 because (1.3) is uniform in all φ′ with 𝖽(ω,φ′) ≥ c. The excluded measure is ≤ η/2+η/2. In (i), ‖½+jω‖ ≥ ½‖2jω‖. In (ii), 2η+η = 3η.

**1.4.** See the table in Section 3.

### (b) Section 2

**V1, Proposition 4.1.** I re-derived all eight steps. Steps 1–7 use no lower bound for |E|. The only place where V1 excludes Q ≡ 0 is Step 7, and this is now supplied by (2.3).

**Case μ ≥ ½.** 𝒩(X) lies in an interval of length ≤ 2ε/μ ≤ 4ε. Correct.

**Gap edges, case μ < ½, |E| ≤ R.** The gap −G_k has the label −k, hence the same order, and 𝒩 = 1−𝔫′ on −G′. If E−G̃_k meets I₀ then −G̃_k meets I₀−E ⊂ I₀⁺. The argument of Step 2 of V1 gives at most one gap of order ≤ 4k₁ in I₀⁺; the constant C₂ has to be large also for the interval I₀⁺ of length 6R instead of 4R, which changes only a constant in "CR^{1/2}". So the choice 𝔫″ = 1−𝔫′ is admissible, also if there is no such gap.

**Uniformity near E = 0.** (2.5) is right. I recomputed it from the definitions v = w−log λ−iπ(1−𝔫′), v₂ = w(·−E)−log λ−iπ𝔫″, c′ = iπ(𝔫″−β−μ𝔫′). (2.3) holds with a constant that depends on λ and ω only. My own proof is in 5.1 below.

**Exponent.** R^{−7}𝓛 ≤ C𝓛^{36}, and the factor 1+log(1/𝔬₁) with 𝔬₁ = R costs one more 𝓛. So 37 is right.

**Lemma 2.2.** The exponents are 75−12 > 60 for the cut-off errors and 50−24 > 25 for the tail sum.

**Proposition 2.3.** I re-derived the pigeonhole step, the inequality d𝒩(X) ≥ cp₀M^{−2} (via |𝒩(X)|), and the claim max(|E|,|1+μ|,|1−β|) ≥ 𝔬/2. The final comparison is M^{0.95} against M^{2/5+0.37} = M^{0.77}.

### (c) Section 3

**Lemma 3.1.** |m−m′| ≥ cr^{−1/τ}, |A_m| ≤ 6c₅κ(1+|m|)^{−τ}, and the powers of r add up to 1/τ+(τ−1)/τ = 1. So c₅ depends on ω only.

**Lemma 3.2.** It is valid for every x ∈ 𝒟, not only almost every x. The limit argument needs (3.2), which excludes that 𝒩 takes the same value at the two edges of a gap; this is where x ∈ 𝒟 is used. Dominated convergence is justified by (3.4), because the approximating phases lie in one class DC_ω(c₅κ).

**Lemma 3.3.**
- *Is ℰ differentiable?* The text does not claim it. ℰ′(x) is defined as ⟨Ψ_x, ℎ′(x)Ψ_x⟩, and only this number is estimated and used later.
- *Is the formula right?* Yes. The first order term of the symmetric difference ℰ(x+t)−ℰ(x−t) is 2tℰ′(x), along those t for which x±t are nonresonant (5.2 below, and numerically).
- *Is the bound uniform in the phases used later?* Yes. It is applied in 6.1 to x_a ∈ DC_ω(κ_a), κ_a = c₀(1+|p−2a|)^{−τ} ≤ ½, and gives |g_a| ≥ (k/c₀)^{−C} for |a−p/2| ≤ k.
- The symmetric difference is essential. A one-sided difference has an error t²κ^{−C}, which is larger than the lower bound ct² from (3.1). In the symmetric difference the terms of order t in ⟨ψ_−,ℎ′ψ_+⟩ cancel and the error is t³κ^{−C}.
- I checked all estimates in (a)–(d), including B ≥ cr^{−3/4} (from (6/7)/1.01 = 0.849), the range |b| > B, and dist(x,½Z) ≥ κ/2 > t.

### (d) Section 4

- **(4.0), (4.1).** Correct. In (4.1) the exponent is −20(1+γ₃)M+γ_MM+M^b ≤ −19(1+γ₃)M.
- **Lemma 4.1.** The "+" sign in (2.6) costs a set of measure 2(M+1)𝔬. The "−" sign is excluded by (Φ), since log(1/c₀) ≤ (M/C)^{1/6} and 1/6 < 1/5.
- **Lemma 4.2.** The initial scales are right: strip sites satisfy ΥM ≤ exp(M^{1/6}), and 2e^{−M^{σ₀}} ≤ e^{−M^σ}.
- **Lemma 4.3.** Number of patterns: at most (2M+2R+1)^{C_int} restrictions of U_{R′} with R′ ≤ R = (Υ+2)M, times at most (4M+3)² positions of the two levels α, β (4M+2 for each level would be enough). Number of arcs: at most twice the degree 2(2M+1)². Each arc is visited at most once, because two visits give 0 < |n₁−n₁′| ≤ exp(M^σ/4) and ‖(n₁−n₁′)ω‖ ≤ e^{−M^σ}. The whole circle cannot be an arc, because |𝒪| < 1.
- **Lemma 4.4.** The reduction to 𝔬 = 2e^{−M^{1/5}} is right, because both alternatives in (4.2) become weaker. The offset is needed exactly where the text says. Proposition 2.3 is applied with 𝔬/2 = e^{−M^{1/5}}, the smallest admissible value. A segment in 𝒜 has length ≤ √2e^{−M^{σ₀}} < min_{1≤|k|≤2L}‖kω‖. The count is CM^{C′}L^{0.78} ≤ ½L^{0.8} with an absolute C′, so ε_a is absolute.
- **Remark on the constants.** Correct: they depend on λ, C_int, on c with ω ∈ DC(c), and on the scale from which on (F)_M holds. The non-uniform constant C₁ of (3.7) does not enter separately. This is what Section 8 needs.

### (e) Section 5

- **Lemma 5.1.** The proof of [V1, Lemma 6.1] works for complex z₁, since D(z₁,7/8) ⊂ D(0,1) and |s−z₁| ≤ ¼.
- **Lemma 5.2.** The constants do not depend on the number P of zeros. Dependence on P could enter at three places, and it does not:
  1. The matching of zeros and poles (Hall's condition is verified correctly; see also 5.3 below).
  2. The estimate of Q_j from below: Boole's identity involves only Σc_i ≤ 2u_*, and the number of groups is n′ = 𝗇+1.
  3. The function F₁: only the at most n′ unmatched poles are multiplied out. This gives 192^{−n′} ≥ e^{−6n′}, and the final exponent is 30K(Ξ+6n′)+2Kn′ ≤ 200K(Ξ+n′).

  The limit case π_i = ζ_i or ζ_i = π_{i+n′} is handled correctly by Fatou's lemma. The signs c_i > 0 and c′_i > 0 are right.
- **Lemma 5.3.** Correct: ρ/2r₁ ≥ 8 and log 8 > 2; r/r₁ ≤ 2 ≤ r₁/u_m; at most 51 steps on the half circle; all discs stay in {r/2 < |u| < 3r/2}; the sum of the radii is ≤ 17ρ/16 for each sign.
- **Tests with explicit polynomials.** See Section 8 below. I could not break any of the three lemmas.

### (f) Section 9

- **Step 1.** Correct.
- **Step 2.** Correct. (9.2) holds because e^{−itH} is given by a series that converges in ℓ² and in ℓ^∞. The condition q > 1 is needed exactly for r(R) → 0 on a line. Only the mean of 𝖬^{1/2} is used.
- **Step 3.** The map ψ ↦ X is unitary, and (9.3) is right with the sign and the shift k+a−b.
- **Step 4.** The vectors |𝖰|^{1/2}X_ε are pairwise orthogonal, because 𝖰 is semidefinite. I recomputed all diagonal numbers in (9.4).
  - Case (i): right in both directions.
  - Case (ii): two neighbouring zero diagonals force the next one on each side to be constant, hence 0.
  - Case (iii): for a−b even the relation is 0 = 0, so the potential disappears and Δ₁X = XΔ₁; the Fourier transform of X vanishes a.e.
- **Step 5.** 𝒮 is a Borel set, because the time averages are limits of Borel functions. An uncountable Borel set carries an atomless probability measure. Tonelli's theorem gives the contradiction.
- **"Which interactions and which k?"** The list is right, also the statement that for w = 1_{{0}} and k ≠ 0 none of the three conditions holds. Constant w satisfies none of them either, as it must be.
- **Consequences.** (1): the count of centres and the condition δ < c/8 are right. (2): the polynomial approximation gives f(H)ψ = ψ for bounded ψ. (3): lower semicontinuity of a supremum of continuous functions; the bound C_te^{−|m−n|} is uniform in the phases.
- **Comparison with ε = 0.** Correct: θ₂ ∈ 𝒟 if θ₁ ∈ 𝒟, and the bound (1+|n|)⁵e^{−γ₂|m−n|/2} follows from (3.6), (3.7). The remark 0 ∈ 𝒞 is right, since X = |ψ_a⟩⟨ψ_a| commutes with h.
- **Credit.** Accurate and fair; details in Section 7 below.

## 3. Use of V1 (Section 1.4), item by item

| Item of V1 | Where it is used | Result of the check |
|---|---|---|
| Section 3: Hölder continuity, (3.6)–(3.9) | Sections 2–4, 6, 9 | Needs ω ∈ DC_*, λ > 1, κ ≤ ½. No U, E, σ. |
| Prop. 4.1 and its proof | Prop. 2.1 | Same E_max = 4λ+5. Steps 1–7 are used without a lower bound for \|E\|. \|c′\| ≤ 5π remains true. |
| (5.1) | 8.1–8.3 | The energy and the potential differ by at most ¼exp(−γ_MM−M^b): in 8.1 by (8.1), in 8.2 by e^{−γ₃M₄}, in 8.3 by (8.2). |
| (5.2) | (7.3), 8.2, 8.3 | No hypothesis on U or E. |
| (5.3) | 4.1, 4.3, 8.1 | Covariance under translations. |
| (5.4) | 4.3, 4.4, 7.3 | Degree ≤ 2(2M+1)² in V(y)−E, positive denominator. |
| (5.5) | Lemma 2.2 | The bounds derived from it need κ ≥ e^{−6γ₃M}; this is assumed in the lemma. |
| Lemma 5.2 | 4.1, 4.2, 4.4, 7, 8 | Only the potential in the window Q_M(n) matters, as the text says after (4.0). |
| (6.1) | 6.3, 6.5 | Holds for all u ∈ ℓ², because supp g ⊂ Q_M(n). |
| Lemma 6.1 | Lemma 5.1 | The proof works for complex z₁. |
| Lemma 6.2 | 7.2, 8.1 | V1 assumes \|I\| ≥ 1. In 7.2 the intervals can be as short as cN^{−1.01}. The proof needs only \|I ∩ [s₀−r/8, s₀+r/8]\| ≥ r/8 and \|I\| ≤ 2. The text says so, and it is right. |
| Lemmas 6.3, 6.4 | 7.1, 7.2, 8.1 | b, ϖ, c₃ are the same numbers in both texts; σ, σ₀ do not occur; ε₁ = 6ε is small enough. |
| (Q5) = BK Theorem 5.1, Remark 5.2 | Lemma 4.4 | δ₀ = 0.01, 𝒜 closed, short segments, constant depends on ω only through DC(c). |
| Lemma 7.1 | Lemma 4.4 | Used only as a pattern of proof; all changes are written out. |
| Section 8, Step 1 | 8.1 | Uses nothing about ω, θ, U. For boxes with centre y the coordinates are ≤ 2N. |
| 9.2 | 8.5 | General statement. |

The statements of V1 that involve σ₀, σ, the class 𝒰(C_int) or a lower bound for |E| (Prop. 5.1, Lemma 7.1, Prop. 7.2, Prop. 8.1) are never quoted as black boxes. They are proved again with the new constants. The numerical conditions for the new constants are satisfied:
- 2/5+37σ₀ = 0.77 < b = 0.95,
- σ < σ₀,
- M₁^{σ₀} ≥ N^{3σ} (0.03·0.01 = 3·10⁻⁴; equality is enough),
- c₃/25 = 0.0038 > 2σ.

BK Theorem 5.1: I also went through its proof. Step (4) there needs the comment in V1's appendix, which is correct. BK count short vectors with the Diophantine bound for |k| up to 4N while their hypothesis is stated for |k| ≤ N; this does not matter here, because ω ∈ DC(c) holds for all k.

## 4. Interface to Sections 6–8

- **6.1.** y_{p−a} ≡ ½−x_a, κ_a, (6.2)–(6.4) and the slopes g_a = ℰ′(x_a) follow from Sections 3 and 4 as stated. Lemma 3.2 is needed at the special phase t_*, where "a.e. x" would not be enough; this is why it is proved for every x ∈ 𝒟.
- **(6.7)** uses Lemma 4.3 with W_k ∈ 𝒲, E = 0, j = p, |n₁+n₂−p| ≤ k/4 ≤ exp(m₀^σ/4). This is inside its hypotheses. It is also the reason why (L)_M must be formulated for all truncations.
- **6.4–6.6** deliver exactly the hypotheses of Lemma 5.2: zeros of g real and in [−u_\*,u_\*]; u_\* ≤ ρ/64; 𝗇 = 2𝗋; |F| ≤ e^Ξ on |u| = ρ/2; u₁ ∈ [ρ/32,ρ/16]. They also deliver those of Lemma 5.3 (u_m = e^{−K/4} ≤ ρ/64, F holomorphic for u_m/2 < |u| < ρ).
- **Section 7.** Lemma 4.4 (ii) is used at M = M₀, L ≥ l₀ ≥ M₀^{1/ε_a}, with |j−j₀| ≤ 5N. Lemma 2.2 is used at scale m₀ with κ ≥ cc₀N^{−1.01} ≥ e^{−6γ₃m₀}. Lemma 4.1 is used at scale M₁. All conditions follow from (6.1), (7.2).
- **Section 8** uses from my part only DC(1/𝗊), (Φ) with e^{−𝗊}, (F)_M and (L)_M for M ≥ 𝗊. By the remark at the end of Section 4 its constants are uniform on 𝒦_𝗊. The offset 𝔬 = δ′/2, resp. 2exp(−M₀^{1/5}), is admissible in both cases (I) and (II).
- The author's correction of wording in 8.1, Step 1 ("for real ω, ω′ in this disc") was reported to me during the audit. It is right, lies outside my part and does not touch the interface.

## 5. Second derivations of the most critical steps

### 5.1 The lower bound (2.3), without the derivative Q′ and without the distinction C′|E| ≤ c₁α

Let g_E(z) = −∫₀¹w′(z−sE)ds. This is (w(z−E)−w(z))/E for E ≠ 0, it is −w′ for E = 0, and it is jointly continuous in (E,z), Im z > 0. For ς = ς′, |E| ≤ R, (2.5) says

  ςQ = E·g_E + (1+μ)(w−log λ−iπκ_ς) + ς(1−β)·iπ.

*Claim.* For all real E, κ and real (α₀,α₁,α₂) ≠ 0 the function α₀g_E+α₁(w−log λ−iπκ)+α₂iπ does not vanish identically on a disc. If it did, it would vanish in the whole upper half plane. For z = iy, y → ∞, we have w = log y+iπ/2+O(y^{−2}) and g_E = −1/z+O(|z|^{−2}). The real part forces α₁ = 0, then α₂ = 0, then α₀ = 0.

By compactness in |E| ≤ E_max, κ ∈ [−1,1], |x₀| ≤ 2+2λ, Y ∈ [1,2], max|α_i| = 1, and by homogeneity,

  sup{|Q(z)| : |z−x₀−iY| < 1/8} ≥ c·max(|E|,|1+μ|,|1−β|) ≥ c𝔬.

For ς = −ς′ we have ςQ = E·g_E+(1−μ)w+const with a complex constant. The functions g_E, w, 1 are linearly independent over C by the same expansion, so sup|Q| ≥ c(1−μ) ≥ c/2. For |E| > R the same argument with ςQ = E·g_E+(1+ςς′μ)w+const gives sup|Q| ≥ c|E| ≥ cR. This proves (2.3) in all cases, with a constant that depends on λ and ω only. ∎

### 5.2 Lemma 3.3, with a quasi-mode of second order

Let x ∈ DC_ω(κ), ψ = Ψ_x, ψ_b = ψ_b^x, ℰ_b = ℰ(x+bω), A₁ = ℎ′(x), and let A₂ be the multiplication by −4π²λcos2π(x+nω). So h(x+t) = h(x)+tA₁+t²A₂+O(|t|³). Put

  S = Σ_{b≠0}(ℰ₀−ℰ_b)^{−1}|ψ_b⟩⟨ψ_b|, χ = SA₁ψ, ℰ₁ = ⟨ψ,A₁ψ⟩, ℰ₂ = ⟨ψ,A₂ψ⟩+⟨ψ,A₁χ⟩, χ₂ = S[A₂ψ+(A₁−ℰ₁)χ].

By (3.1) |ℰ₀−ℰ_b| ≥ cκ²(1+|b|)^{−2τ}. So S maps exponentially localized functions to exponentially localized functions, with bounds κ^{−C}. By Lemma 3.2, (h(x)−ℰ₀)Sf = −(f−⟨ψ,f⟩ψ). Hence for both signs of t

  (h(x+t)−e_t)(ψ+tχ+t²χ₂) = O(|t|³κ^{−C}), e_t = ℰ₀+tℰ₁+t²ℰ₂.

Let x+t ∈ DC_ω(c₅κ) and |t| ≤ c′κ^{C}, with C large and c′ small. Expand φ_t = ψ+tχ+t²χ₂ in the eigenbasis (ψ_b^{x+t})_b (Lemma 3.2).
- For 0 < |b| ≤ B′ = (cκ²/|t|)^{1/(2τ)} we have |ℰ(x+t+bω)−e_t| ≥ cκ²(1+|b|)^{−2τ}, so these components are O(|t|³κ^{−C}(1+|b|)^{2τ}); the sum of their squares is O(|t|^{3}κ^{−C}).
- For |b| > B′ the components are ≤ κ^{−C}e^{−cB′} in ℓ² by exponential decay.

So |⟨ψ_0^{x+t},φ_t⟩| ≥ ½, and therefore ℰ(x+t) = e_t+O(|t|³κ^{−C}). By Lemma 3.1 there is t ∈ [r/2,r] with x±t ∈ DC_ω(c₅κ). Subtracting and using (3.1) we get

  4ct² ≤ |ℰ(x+t)−ℰ(x−t)| ≤ 2t|ℰ₁|+Ct³κ^{−C}.

With r = c′κ^{C} this gives |ℰ₁| ≥ ct ≥ c″κ^{C}. As ℰ₁ = ℰ′(x), this is Lemma 3.3. It also shows in which sense ℰ′ is a derivative: it is the first coefficient of an expansion of ℰ along the nonresonant phases near x. ∎

### 5.3 Step 1 of Lemma 5.2, with an explicit matching instead of Hall's theorem

Let N_f, N_g be the counting functions of the zeros in [−u_*,y], D = N_f−N_g and 𝖬(y) = max(0, max_{x≤y}D(x)). Hypothesis (5.1) says D(y) ≥ D(x)−𝗇 for x < y, and D ≥ −𝗇. So 0 ≤ 𝖬−D ≤ 𝗇.

Put N′ = N_f−𝖬. The function 𝖬 increases only when D reaches a new record, and then by at most the jump of N_f. So N′ is the counting function of a part ζ₁ ≤ ζ₂ ≤ … of the zeros of f, with multiplicities respected. Moreover N_g−𝗇 ≤ N′ ≤ N_g, and this means

  π_i ≤ ζ_i ≤ π_{i+𝗇} for 1 ≤ i ≤ P−𝗇.

This is Step 1, even with 𝗇 in place of 𝗇+1. In words: delete one zero of f at each new record of N_f−N_g. The rest of the proof is the weak-type estimate (Boole) for the positive measures Σc_iδ_{ζ_i} of mass ≤ 2u_*, which does not see the number of points. ∎

I tested this matching in exact rational arithmetic on 20 000 random configurations with multiple zeros, with the defect 𝗇 computed by brute force: no failure.

## 6. Constants and hidden assumptions

- No constant in Sections 2–5 depends on E, θ, t, U or on the number of modes or zeros. The dependence on φ is only through M ≥ C𝔡^{C′} and through explicit powers of c₀.
- All "for M ≥ C" conditions are asymptotic. I did not chase explicit constants.
- The null sets depend on U. This is said in Remark (5) and in the summary.
- Theorem 3 needs no Diophantine condition and no lower bound for λ. This is right. The comparison with ε = 0 needs λ > 1, ω ∈ DC_* and θ₁ ∈ 𝒟; this is said.
- I found no sentence in Sections 0, 1–5, 9 that claims more than what is proved. The summary is consistent with Theorem 1, Corollary 2 and Theorem 3.

## 7. Literature and credit

All sources were opened at the quoted places.

- **BK**, arXiv:1811.09692v2 (24 December 2018): the quotations from the Introduction, Definition 2.1, Remark 2.4(5), the announced joint work with Jitomirskaya, Theorem 5.1 and Remark 5.2 are reproduced correctly. The remark that the phases printed in Remark 2.4(5) contain a sign error is right: θ₁ = θ₂ = ¼ does not work, one needs θ₂−θ₁ = ±½.
- **De Roeck, Hannani, Lerose, Vandenbosch**, arXiv:2602.23352v2 (15 December 2026), Theorem 2.3, Lemma 7.1, Lemma 8.1: described correctly, including "smaller than the slope" (0 < |u| < 2|h| for V(x) = 2hx). The text says clearly that Steps 1, 2 and both arguments of Step 4 are in this paper. This is fair.
- **Elgart, Sodin**, arXiv:1409.8009v3 (10 January 2015), Theorem 3 and Lemma 1.4: described correctly, including their warning that the behaviour is not necessarily a sign of delocalization and their reference to earlier one-dimensional work.
- **P412** of this project (its coupling λ is 2λ here): Theorems 1, 2(b), 5 and Remark 7 say what Section 9 attributes to them. (For contact interaction the version of Theorem 3 with 𝒞* is Theorem 2(b) there; the version for one fixed θ₁ is Theorem 5 there, which the text quotes in the next sentence.) Theorem 1 there covers θ₂−θ₁ = ½ exactly, so the claim on absolutely continuous spectrum in consequence (1) is covered for k = 0, and for k ≠ 0 after a translation.
- **One-particle results** quoted in [V1, Section 2]: Avila–Jitomirskaya math/0503363v1 and 0805.1761v1, Leguil–You–Zhao–Zhou 1712.04700v1, Ge–You–Zhou 1901.04258v2 are quoted with the right hypotheses. The restriction κ ≤ ½ avoids the degenerate factor |log κ| at κ = 1.

The sentence "New here is only that the shape w of the interaction is fixed and the coupling constant ε alone varies" describes the novelty of Theorem 3 correctly.

## 8. Tests (double precision unless stated; evidence only, not proof)

The programs and logs are in `checks/audit-a-all-energies`.

- **t1, one particle** (λ = 1.3, 2, 4; golden mean; 400 phases each). ℰ(x+½) = −ℰ(x) to 10⁻⁶. The symmetric difference quotient with step t = 10⁻⁵ agrees with ⟨Ψ_x,ℎ′(x)Ψ_x⟩ to a relative error 10⁻³ in all but 7 of the 1200 cases. In these 7 cases x is close to a resonance (‖2x−mω‖ between 8·10⁻⁶ and 1.6·10⁻⁴), and with t = 10⁻⁷ the agreement is better than 2·10⁻⁵; the error decreases like t², as the proof predicts (t1b). The minimum of |ℰ′(x)|/κ(x) was about 33, 71 and 153. This is consistent with Lemma 3.3.
- **t2, Lemma 5.2** (P = 10, 100, 1000 zeros; n′ = 1, 3, and for P ≥ 100 also 10; uniform, clustered, geometric and multiple zeros). Boole's identity to 2·10⁻¹⁰. The matching always existed. Even with 200 replaced by 1 the exceptional set was at most 1 % of the bound, and it did not grow with P.
- **t3, t3b, Theorem 3** (λ = 1.5, θ₁ = 0.1234). Box of 121² sites for k = 0 and for all runs with ε = 0 (t3), box of 81² sites that is symmetric about the line 𝓁_k for the other runs (t3b). Time averages of the moment q = 2 over [0,T], from T = 10 to the largest T:

| Interaction | ε = 0 | ε = 0.3 | ε = 1.5 | largest T |
|---|---|---|---|---|
| contact, k = 0 (case (i)) | 8.0 → 8.1 | 7.6 → 87 | 8.6 → 122 | 5120 |
| 1_{−1,0,1}, k = 2 (case (ii)) | 16.6 → 16.8 | 15.6 → 89 | 14.8 → 66 | 1280 (5120 for ε = 0) |
| (−1)^d, k = 1 (case (iii)) | not run | 11.9 → 80 | 21 → 281 | 1280 |
| contact, k = 3 (no claim in the text) | not run | 24 → 33 | 23 → 46 | 1280 |

  In these runs the moments stay bounded for ε = 0 and grow in the three cases of the theorem. The conservation law (9.2) holds to about 10⁻¹¹. For k = 0 the mass near the edge of the box stayed below 1 %.
- **t4, Proposition 2.1** (periodic approximant 377/610; λ = 1.2, 2, 5). Identity (2.5) to 3·10⁻¹⁵. Over 4000 random parameter sets for each λ (with |E| down to 3·10⁻⁷) the minimum of sup|Q|/max(|E|,|1+μ|,|1−β|) was 3.7·10⁻², 1.4·10⁻², 8.5·10⁻³. At E = 0 the three functions −w′, w−log λ−iπκ, iπ are uniformly independent (smallest singular value ≥ 3·10⁻⁴). This is consistent with 5.1.
- **t5, interface to Section 6** (three parameter sets). |e_{a,p−a}| ≤ 2·10⁻¹⁴, reflection (6.3) to 10⁻¹⁵, identity (6.8) to 3·10⁻¹⁴, slopes g_a and gaps (6.4) bounded away from 0 as predicted.
- **t6.** The matching of 5.3 above, in exact rational arithmetic: 20 000 tests, no failure. Lemma 5.3 on 300 random functions in an annulus: no violation even with C₀ = 1.
- **t7, interface with Lemma 5.2** (a toy version of 6.3–6.6 with moderate numbers instead of the asymptotic scales; λ = 2, 3, 4; six parameter sets; matrices of dimension 289 or 361; 𝗋 = 5 to 9). In the disc |u| < ρ all zeros of g = det T̂ (8 to 14 of them) were real, with imaginary parts below 10⁻²⁹, and their number agreed with the winding number of g on |u| = ρ. The defect in (5.1) was 1 or 2, while the proved bound 2𝗋 is 10 to 18.

## 9. Findings

All three are cosmetic. None affects a proof or a statement.

1. **Sections 0, 1 and Remark (0): file names.** The text calls V1 "RESULT.md … in the same folder". The file there is `RESULT-V1.md` (the hash agrees). "RESULT-GENERAL-V.md in the same folder" is not there. *Suggestion:* use the name RESULT-V1.md; add the second file or give its location.
2. **Section 2, sentence after Proposition 2.1:** "For 𝔬 = |E| this is [V1, Prop. 4.1]." This is true only up to the exponent (37 here, 36 in V1). *Suggested text:* "For 𝔬 = |E| this is [V1, Prop. 4.1], up to the value of the exponent."
3. **Section 2.2:** 𝒟 and ψ_a^x are used before Section 3 recalls them, and Lemma 3.2 is used before it is proved. The text announces the second point, and there is no circularity: Section 3 does not use Section 2. *Suggestion:* add "(𝒟 and ψ_a^x as in [V1, 3.3])".

No repair was necessary.
