*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md` (Sections 0 to 4; Sections 5 and 6 as second reader). It found no gap; the proof of Theorem S is complete as it was written. Its findings concern two sentences outside of the proofs that said more than is proved (F1, F2), and conventions and wording (F3 to F8); they are carried out in the published version. Where the second report has a finding on the same place, the two texts are combined, or one of them is used. F9 needs no change. The programs are in `checks/short-sums-1`. sha256 of the original report: 9e485998d3d6d489d7f795fd7956cfd6cb277ae62506538ce067ef9c6345b575.*

# Audit of `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md`, Sections 0 to 4, and Sections 5 and 6 as second reader (auditor 1 of 2)

**Object.** `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md`, first version, 30427 bytes, sha256 `90214422372e56194e3eb1c42c8b1ba3b472ef8cd7dcf7ee51035b9f48f94cba`.  
**My part.** Sections 0–4 (Theorem S) line by line, three times; Sections 5 and 6 as second reader.  
**Read besides.** OBS = `NOTE-OBSTRUCTION-DIMENSION-FIVE.md` (complete); [BD] = J. Bourgain, S. Dyatlov, arXiv:1704.02909v2 (17 May 2017), arXiv source: introduction, Section 2, and the proof of Theorem 2. No search of the literature was made. I have seen no other report on this text.

## 1. Verdicts

| Place | Verdict |
|---|---|
| (0.1)–(0.4), the quotations from [BD] | VALID |
| Lemma 1 | VALID |
| 2.1 (constants), 2.2 (partition) | VALID |
| Lemma 2 | VALID |
| Lemma 3 | VALID |
| Lemma 4 | VALID |
| Theorem S (with 4.1–4.3) | VALID |
| **Sections 0–4 as a whole, with the introduction** | **VALID WITH MINOR FIXES** (F1, F3, F4, F5: one sentence of the introduction, one convention, two remarks; nothing in the proof) |
| Second reader: Lemma 5, Corollary 1, Corollary 2 | VALID |
| Second reader: Section 6 | VALID WITH MINOR FIXES (F2) |

I found no gap. The proof of Theorem S is complete as written. Two sentences outside the proofs say more than is proved (F1, F2). The repair of both is complete and is given below.

## 2. Findings

**F1. Introduction, second sentence of "What it is about". Minor: stronger than what is proved.** "for sums over elements g with λ_g≈T^{-κ}, κ>0 arbitrary". In OBS λ_g=1/cosh d(o,go). For these numbers only κ>½ is proved (Corollary 2), and Section 6, 2(iii) itself lists κ ≤ ½ as open. "κ>0 arbitrary" is proved for the derivatives γ_𝐚′(y₀) (Corollary 1). OBS needs only the range above ½, so nothing is lost. *Corrected text:*

> Here this estimate is proved for d=1: for sums over elements g with λ_g=1/cosh d(o,go)≈T^{-κ} for every κ∈(½,1] (Corollary 2; this contains the range that occurs in OBS), and with the derivatives γ_𝐚′(y₀)≈T^{-κ} in the place of λ_g for every κ∈(0,1] (Theorem S, Corollary 1).

**F2. Section 6, item 1, last two sentences. Minor: stronger than what is proved; the repair is complete.** (i) ε(δ₁,θ₀) has no lower bound for θ₀→0, and θ₀=0 is allowed in (2) of OBS (it is the only choice for L=3 in OBS, 4.2). So "the words 𝒲 are not an obstruction" is proved for each fixed θ₀∈(0,½) only. (ii) OBS, 4.1 asks for a saving that depends on a lower bound for δ_Γ. The text gives one that depends on δ₁, and δ_Γ is known to be close to δ₁ only if D is large in terms of the groups G_k (OBS, Lemma 1). This is easily repaired: if δ₁<δ_Γ/2, the trivial bound S_k(δ_Γ) ≤ CT^{-κ(δ_Γ−δ₁)} is already a uniform saving. *Corrected text:*

> Let δ_\* be a lower bound for δ_Γ. If δ₁ ≥ δ_Γ/2, the bound above holds with ε=ε(δ_\*/2,θ₀). If δ₁<δ_Γ/2, the trivial bound |S_k(δ_Γ+iT)| ≤ S_k(δ_Γ) ≤ CT^{-κ(δ_Γ−δ₁)} ≤ CT^{-δ_\*/4} is enough. So for every fixed θ₀∈(0,½) the uniform estimate that 4.1 of OBS asks for is true in the case of circles (p=1), with a saving that depends only on q, θ₀ and δ_\*; and the words 𝒲 with a fixed θ₀∈(0,½) are not an obstruction to a uniform gap. For θ₀=0, and uniformly for θ₀→0, nothing is proved (see 2(iii)).

**F3. Theorem S, statement. Cosmetic.** For T^κ ≤ C₀² the hypotheses allow z_𝐚=w, and then log|z_𝐚−w| is not defined. The same can happen in 2.2–2.3 for the added words with α_𝐛=0. *Add after (b):* "If z_𝐚=w, we read e^{iT log|z_𝐚−w|} as 0; for α_𝐚≠0 this can happen only for T^κ ≤ C₀², where the theorem is trivial."

**F4. Section 0, "Every convex cocompact … group is of this kind". Cosmetic.** This holds after a conjugation in SL₂(R): a group with ∞∈Λ has no such data. ([BD, §2.1] has the same short formulation.) It is harmless, because Corollary 2 is invariant under conjugation. *Corrected text:* "is, after a conjugation in SL₂(R), of this kind".

**F5. Remark 1 after Theorem S, "follows at once from (0.4) by the Cauchy–Schwarz inequality". Cosmetic; not used.** This needs also dist(z_𝐚,I_𝐚) ≤ CT^{-1} (true for κ=1, or if z_𝐚∈I_𝐚). Even then T(z_𝐚−y), y∈I_𝐚, is bounded but not small, so z_𝐚 cannot simply be replaced by y; one first expands e^{iT(log|z_𝐚−w|−log|y−w|)} in powers of T(z_𝐚−y). *Corrected text:* "If the intervals I_𝐚 have length ≤ T^{-1}, dist(z_𝐚,I_𝐚) ≤ C₀T^{-1}, and ν lives on R, the estimate follows from (0.4) by the Cauchy–Schwarz inequality, after an expansion in powers of T(z_𝐚−y)=O(1), y∈I_𝐚".

**F6. Introduction, first sentence. Cosmetic.** The first quotation stands in the first paragraph of OBS, not in 4.1 (the second one is in 4.1). OBS says this for small δ only (0<δ ≤ 1; for larger δ see 4.5 there). *Corrected text:* "OBS, first paragraph and 4.1, explains that for d ≥ 5 and small δ a proof …".

**F7. Section 6, item 3. Cosmetic.** "without further cost, at all larger scales down to T^{-1/(4k)}" should be "at the cost of a factor T^{-O(ε)} only, at all larger scales up to T^{-1/(4k)}".

**F8. 5.3, last sentence. Cosmetic.** For χ(v)v^s the difference is supported near the end points only if χ alone is convolved. *Add:* "(use χ_ρ(v)v^s)".

**F9. Notation. Cosmetic.** σ (signs and exponent), η (exponent and heights η_𝐠), ξ, θ and γ have two meanings each. I found no place where this leads to a mistake.

*Optional clarifications:* in 4.1 add "(there are fewer than 2/κ such j)"; in 2.2 the reason for the refinement is T^{-m_i}<C^{-1}T^{-m_{i+1}}, not the inequality with C₀T^{-κ}.

## 3. Nine groups of questions, (a) to (i)

**(a) (0.1)–(0.4).** The conventions agree with [BD, 2.1–2.4], and the lemma numbers are right. Theorem 2 of [BD] says: ε₁ depends only on δ, and C only on the surface and on the bound C_{φ,g}. This is the uniformity that is used. The third remark there states that ε₁ can be chosen increasing. I followed the constants through the proof: δ₀=δ/4, k and ε₂ depend on δ only, ε₁=ε₂δ/(40(2k+3/2)), and the numbers of Proposition 3.1 for one value of δ₁ serve for all larger ones. [BD] has |ξ|>1; |ξ|=1 is trivial.

**(b) Lemma 1.** The set {|p′|<ρR} has at most J components: with multiplicities there are at most 2(J−1)+2 end points, and an end point shared by two components is a double zero. The length bound follows from Lagrange's formula with exponent 1/(J−1), which is better than 1/J. For J=1 the set is empty. With ρ=R^{-1/4}, τ=c₁R^{-1/4} one has ξ ≥ C^{-1}c₁R^{1/2}, the variation of p′ on a good cell is ≤ Cc₁R^{3/4} ≤ ½ρR, and Rτ²/ξ ≤ Cτ/ρ=Cc₁; the other two terms of φ″ are O(τ) and O(1). c₁ depends on Γ and J only. The extension of φ′ (extend log|φ′|, then cut off) keeps |φ′| ≥ C^{-1} on all I_a, hence on Λ, as (0.4) requires. The extension of g is harmless. The bad cells lie in J intervals of length ≤ CR^{-1/(4J)}. So ε_F=min(ε₁(δ₀)/2,δ₀/(4J)) depends only on δ₀ and J, and C does not depend on 𝐜, y_\* or b_j.

**(c) 2.1.** The order is k; then J, m_lo, σ; then n₀; then ε_F; then ε. There is no circularity: ε_F needs only δ₀ and J, and n₀ does not depend on ε_F or ε. I checked every inequality where it is used, in exact rational arithmetic, for 1610 pairs (κ,γ), among them κ=1, κ=3/1000, γ=1/1000 and many non-integer 2/κ: no failure. T₀ depends on Γ,C₀,δ₀,κ,γ only. The number of words added in 2.2 is not bounded, but it is never used.

**(d) 2.2.** Correct. By minimality the intervals I_{𝐛(y)} are equal or disjoint. Their lengths are ≥ C^{-1}min(C₀T^{-κ},min|I_𝐚|), or they are single letters; so they are finitely many. The condition on w is used only in 2.3, for cells with α_𝐚≠0, and in (2.1), where it comes from one such cell. Each I_𝐚 lies in exactly one cell of 𝒫_i, because the cells of 𝒫_i are longer than C₀T^{-κ}.

**(e) Lemma 2.** Correct. {i(y)=i} is determined by A_j, j ≥ i, which are all 𝒫_i-measurable, so the integral of ξ over it equals that of A_i. The total loss over all i is ≤ T^{-2ε}. Fubini gives one y, and this y fixes the same chain for all w∈𝖶\*.

**(f) Lemma 3.** Correct. ∏α_{𝐚_i} does not depend on w and can be dropped after taking absolute values; independence gives the product ∏\_iΦ_i; the signs σ_l are right; T^{-4kn₁ε}=2c. Outside 𝒢 one factor is <c and the others are ≤ 1, so one set 𝒢 serves all scales. The second claim uses only Φ_i ≥ c on 𝒢, so it holds for every probability measure on 𝒢 and every i. For the cells with α_𝐚=0 in the chain, (2.1) gives |z_𝐚−w| ≥ (2C₀)^{-1}, because dist(z_𝐚,I_{𝐜_i}) ≤ C₀T^{-κ} ≤ T^{-m_i}. So the logarithm is finite there.

**(g) 3.2, Lemma 4.** Correct. y_\*∈I_{𝐜_0} lies in all cells of the chain; the Taylor error is O(T^{1−m_i(J+1)})=O(T^{-1}), since m_lo·8k=2; passing from z_𝐚 to the integral costs CT^{c₀+m_i−κ} ≤ CT^{-3κ/8} ≤ CT^{-c₀}; R is comparable with N_i, so R ≥ C^{-1}T^η, as Lemma 1 needs. The constant is the same for all i.

**(h) 4.1, 4.2.** Correct. The j with 1 ≤ j<2/κ are fewer than 2/κ, also if 2/κ is not an integer. For j ≥ 2/κ the intervals have length ≥ T^{c₀}, so one is enough. Each step costs the factor c²/2. N_{i+1} ≤ T^{J(m_i−m_{i+1})}N_i ≤ 2T^{c₀/2+c₀/4} ≤ T^{c₀}. There are n₁ steps, and (4.1) is right. The important point is that the cost T^{2/κ} does not depend on k.

**(i) 4.3.** Correct. For w in the closed upper half-plane also u=(y_\*−w)^{-1} is there, so |u−ū′| ≥ |u−u′|. A real u is a double root of Q. So real and non-real points w are treated at the same time. The constant in the step from power sums to coefficients depends on k and C₀ only, since |u| ≤ 2C₀ (explicitly in Section 4 below). Separation: |u−u′|=|w−w′||u||u′|. The exponent is ≤ 1/32−1/2+1/4=−7/32<−1/5. The final count contradicts kκ′γ ≥ 2/κ+3. The separation from 4.1 is really needed: without it one gets only balls of radius T^{-(1/2−η)/(2k)}, and the count fails.

**General points.** No constant is used before it is chosen. I found no hidden dependence. Stronger than proved: F1, F2 (and F5, F7 in wording). Unstated conventions: F3, F4. The only deep quoted theorem is [BD, Theorem 2]; its hypotheses are verified in Lemma 1.

## 4. Second derivations

**4.1. The step "power sums → points" of 4.3, without Newton's identities and with an explicit constant.** Let M=2C₀ ≥ |u_l|,|u_l^0|, r=M+1, let p_j,p_j^0 be the power sums of the 2k roots of Q,Q_0, and Δ=max_{j≤2k}|p_j−p_j^0| ≤ 4T^{η−1/2} ≤ 1. For |X|>M

 Q(X)=X^{2k}exp(−Σ_{j≥1}p_jX^{-j}/j).

Put S(X)=Σ_{j≤2k}(p_j−p_j^0)X^{-j}/j. The terms with j>2k change Q only by a factor 1+O(X^{-2k−1}); so Q−Q_0e^{−S}=O(X^{-1}) at ∞, and the polynomial Q−Q_0 is the polynomial part of F=Q_0(e^{−S}−1), which is analytic for X≠0. By Cauchy's formula on |X|=r its m-th coefficient is ≤ r^{-m}(2r)^{2k}Δ, because |S| ≤ Δlog(r/(r−1)) ≤ Δ/2 there. Hence for |X| ≤ M

 |Q(X)−Q_0(X)| ≤ 2k(2r)^{2k}Δ, so ∏\_{l′}|u_l−u_{l′}^0|² ≤ |Q_0(u_l)| ≤ 8k(4C₀+2)^{2k}T^{η−1/2}.

This is the inequality of the text. If all w are real, there is a still shorter way: Q_0 is a real polynomial of degree 2k and ≥ 0 on R, so Σ_lQ_0(u_l)=Σ_l(Q_0(u_l)−Q_0(u_l^0)) ≤ CT^{η−1/2} directly from (4.1). The square is sharp: for k=1 and u^0 real, u=u^0+i√t changes the power sums only by O(t).

**4.2. Lemma 3 with Gram matrices.** Let H=⊗\_iL²(𝖤_i). For x=(w_1,…,w_k)∈𝖶\*^k let v_x∈H be the function 𝐚⃗↦exp(iTΣ_iΣ_{l≤k}log|z_{𝐚_i}−w_l|). Then |⟨v_x,v_{x′}⟩|=∏\_iΦ_i(x,x′), where (x,x′) is the 2k-tuple with the signs of 3.1. Let X(𝐚⃗)=∫θ(w)exp(iTΣ_ilog|z_{𝐚_i}−w|)dλ₀(w). Then ∫∏\_lθ(w_l)v_xdλ₀^k(x)=X^k, and

 T^{-4kn₁ε} ≤ |𝖤[∏\_iα_{𝐚_i}·X]|^{2k} ≤ (𝖤|X|²)^k ≤ 𝖤|X|^{2k}=‖X^k‖\_H² ≤ ∫∫∏\_iΦ_i(x,x′)dλ₀^k(x)dλ₀^k(x′).

This confirms the signs, the exponent 4kn₁ε and the product over the scales. The product structure is essential: the sets {Φ_i ≥ c} for single i could have an empty intersection.

## 5. Attempts to break Theorem S

**Necessary conditions.** (1) If ν is one atom of mass T^{-κγ}, then |S|=T^{-κγ}μ(∪I_𝐚) is attained; one cell gives T^{-κδ}. (2) By Khintchine's inequality sup_{α,β}|S| ≥ cμ(∪I_𝐚)(Σ_lν_l²)^{1/2} for every atomic ν; so ε ≤ κγ/2 is necessary, and in the same way ε ≤ κδ₀/2. The ε of 2.1 is far below both. (3) ν on few balls: |S| ≤ ν(𝖶) is small because of (b).

**Lattices: the analogue for another phase is false, and the proof notices it.** Replace T log|z−w| by the bilinear phase Tzw and let κ<½. In windows of size T^{-κ} one can choose z_𝐚∈2πT^{-1/2}Z, and for ν atoms at points w∈T^{-1/2}Z near a Cantor set of dimension γ. Then all phases are multiples of 2π and |S|=μ(∪I_𝐚)ν(𝖶), without any saving. So for κ<½ the theorem must use the nonlinearity of log|z−w|. The proof does so in 4.3: it needs the power sums P_j for all j ≤ 2k. For Tzw only P_1 would be visible, and 4.3 would fail, as it must. For T log|z−w| suitable lattices of step ≈T^{-1/2} are almost fully coherent inside one pair of blocks of radius T^{-1/3} (tested up to T=10¹⁵), because there the phase is f(z)+h(w)+T dz dw/(z_0−w_0)² up to a small error. But such blocks have mass T^{-δ/3} and T^{-γ/3}, and the coupling (z_0−w_0)^{-2} is different for different pairs of blocks. So the saving must come from coarse scales, which agrees with the use of cells of size T^{-1/(4k)}. Numerically (G1, κ=0.4, T=10⁶,…,10¹⁰, α,β adapted): phase Tzw on the lattice: 1.00 for every T; phase T log|z−w| on the same lattice: 0.28, 0.22, 0.18, 0.14, 0.11; best of 40 lattices: 0.34, 0.29, 0.23, 0.18, 0.15.

**Adapted points.** Up to bounded phases, z_𝐚 has at most T^{1−κ} different positions in its window. This is about log T bits for each cell, so without arithmetic structure one expects |S| of size at most (log T/N)^{1/2} for N points w, which is no contradiction. For κ<½ I also tried progressions of points w with the smallest allowed distances, where only about 1/κ jets matter and z_𝐚 can correct one of them. They were not systematically better than random points.

**Numerical test (evidence, not proof).** Two Schottky groups with r=2: G1 with δ=0.4739, G2 with δ=0.2926 (δ and μ from the transfer operator). 𝒞=Z(T^{-κ}), restricted to two first letters; ν=μ on the cells with the other two first letters, one point w in each cell. The table shows the largest |S| that was found by alternating maximisation over α,β / also over z_𝐚 in its cell / also over w in its cell.

| group, κ | T | N | α,β | also z_𝐚 | also w | (log T/N)^{1/2} |
|---|---|---|---|---|---|---|
| G1, 1 | 10², 10³, 10⁴ | 48, 156, 464 | 0.56, 0.43, 0.25 | 0.57, 0.43, 0.25 | 0.58, 0.44, 0.26 | 0.31, 0.21, 0.14 |
| G1, 1/2 | 10³, 10⁴, 10⁵, 10⁶ | 28, 48, 92, 156 | 0.40, 0.31, 0.23, 0.18 | 0.49, 0.41, 0.30, 0.24 | 0.57, 0.47, 0.38, 0.32 | 0.50, 0.44, 0.35, 0.30 |
| G1, 1/4 | 10⁴, 10⁶, 10⁸ | 16, 28, 48 | 0.50, 0.36, 0.31 | 0.67, 0.62, 0.58 | 0.77, 0.71, 0.66 | 0.76, 0.70, 0.62 |
| G2, 1/2 | 10³, 10⁴, 10⁵, 10⁶, 10⁷ | 12, 16, 18, 26, 38 | 0.88, 0.48, 0.48, 0.36, 0.32 | 0.91, 0.53, 0.57, 0.47, 0.45 | 0.94, 0.64, 0.68, 0.61, 0.58 | 0.76, 0.76, 0.80, 0.73, 0.65 |
| G2, 1/4 | 10⁴, 10⁶, 10⁸, 10¹⁰ | 6, 12, 16, 18 | 0.64, 0.53, 0.51, 0.42 | 0.79, 0.74, 0.77, 0.81 | 0.90, 0.84, 0.86, 0.81 | 1.24, 1.07, 1.07, 1.13 |

The values decrease roughly like (log T/N)^{1/2} once the number N of points is well above log T. For G2 and κ=1/4 there are only 6 to 18 points, log T/N ≥ 1, and no decrease is visible after adapting z_𝐚. This is no contradiction, but it shows that for small κγ the constant C must be large: the theorem says nothing before T^{κγ} is larger than log T. Points w in the open half-plane and a measure ν of smaller dimension gave the same picture.

*Lemma 1.* Random polynomials, J ≤ 8: clear decay in every case (largest value found at R=10⁹: ≤ 0.07 for G1, ≤ 0.22 for G2). The slowest type is p=R(s−s₀)^J, s₀∈Λ (normalised to max|b_j|=R), for which no exponent better than δ/J is possible. For J=1,2,3,5,8 and R up to 10⁶,10⁷,10⁹,10¹²,10¹⁴ the maximum over 12 cells falls to 0.065, 0.11, 0.13, 0.21, 0.38 for G1 and to 0.22, 0.41, 0.28, 0.41, 0.44 for G2. For J=8 the decay only begins after R=10⁹ (0.999 there), because Λ∩I_𝐜 may fill only about 7 % of I_𝐜, so that p is almost constant on it for smaller R. This concerns the constant C(Γ,J), not the exponent. It is another reason why the proof, with J=8k ≥ 400, gives nothing for moderate T (the text claims nothing about the size of C).

*Other tests.* Lemma 2 on 4000 random finite models, the jet formula in Lemma 4 with 60 digits, (5.1) and (5.3) on 3000 random words: no deviation. Lemma 3 on 300 random finite models, and the explicit bound of 4.1 above on 101836 random configurations: no violation. Corollaries 1 and 2 directly for G1, X=10²,…,10⁶ (up to 742 words), maximum over 4000 values of T≈X^{1/κ}, divided by the sum of absolute values: Corollary 1, κ=1: 0.96, 0.68, 0.43, 0.26, 0.15; κ=1/2: 1.00, 0.79, 0.43, 0.27, 0.17; Corollary 2, κ=0.55: 0.98, 0.70, 0.48, 0.27, 0.17.

## 6. Sections 5 and 6 as second reader

- **Lemma 5.** Correct. Chains in 𝒱 have bounded length, so 𝒱 splits into boundedly many antichains.
- **5.2.** Correct. The decomposition 𝐚=𝐯𝐠 is unique (𝐠 is the shortest suffix with γ_𝐠′(y₀) ≤ T^{-κ_1}). For fixed letters a,c with c≠ā all pairs (𝐯,𝐠) are allowed, so the sum is really bilinear; #𝒬·#𝒱 ≤ CX^δ; the points x_𝐯 are different because ∞∉Λ; for T_1^{-κ_1} ≤ ρ<t one uses t ≤ 3T_1^{-κ_1} ≤ 3ρ. The constant of Theorem S is uniform in θ.
- **5.3.** Correct. The counting bound CX^δρ^ε uses 5.2 with |θ| ≤ 1/ρ ≤ T in the place of T, which is allowed since X ≥ T^κ ≥ |θ|^κ. The choice ρ=T^{-1/2} gives C(T^{-ε/2}+T^{-ε}log T). For χ(v)v^s see F8.
- **5.4.** Correct. I re-derived (5.3), the size of η_𝐠, cosh d_g≈η_𝐚^{-1}, t ≤ T^{-κ_2}, and the error O(Tη_𝐠²)=O(T^{1−2κ_1})=O(T^{-2κ_2}). κ>½ is needed exactly here. Theorem S is applied with κ_2, and |I_𝐠| ≤ CT^{-κ_1} ≤ CT^{-κ_2}.
- **Section 6.** The formula with C(T^{-3qε}+T^{-2θ₀}) follows from (3) of OBS and S_k(δ_Γ) ≤ C. The two sentences after it need F2. The list of what is not proved is fair. The text claims no gap in dimension d ≥ 5.

## 7. What was not checked

I read the proof of [BD, Theorem 2] for the dependence of the constants, but I did not re-derive it; its Proposition 3.1 (Bourgain's theorem from the discretised sum-product theory) was taken from [BD]. OBS was read, not audited. Whether the results are known was not searched. The numerical tests are lower bounds for suprema at moderate T.

The programs and their outputs are in `checks/short-sums-1`.
