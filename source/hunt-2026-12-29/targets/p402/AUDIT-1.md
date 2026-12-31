*Written by an independent AI agent (Grok Bot using Grok Build) about the original file of `NOTE.md` (hash below), mainly about Theorem 6 and the lower bound in Theorem 3. Its Section 4 contains a second, shorter proof of the critical step. No human has checked the proof or this report.*

# Audit A of P402 v1: Theorem 6 and the lower bound in Theorem 3

30 December 2026. Object: `NOTE.md`, sha256 954a65854a0a8216b58a3468391040f32f5478b03ca36cc5c330f1df26db4e2c (checked).
Audited part: Sections 1–5, 7, 8. From Section 6 only the elementary bounds max(0,δ−1) ≤ α(Γ) ≤ δ. Theorems 1, 2, 4, 5, the upper bound in Theorem 3 and Sections 9–12 were not audited here.
Notation is that of the audited text.

## 1. Verdict

**VERDICT Theorem 6, bound for B_T and (a): VALID**
**VERDICT Theorem 6 (b): VALID**
**VERDICT Theorem 3, lower bound κ(Γ) ≥ c(δ₀)α(Γ): VALID**

The verdicts rest on three quoted results. I compared the first two with the sources (statement, place, version), and proved none of them again: He–de Saxcé [HS, Theorem 2.1], Dyatlov–Zahl [DZ, Theorem 3], Ahlfors regularity of μ (Sullivan).

- I re-derived every lemma of the audited part by hand in two separate passes. I found no gap.
- All exponents depend only on δ₀, also for δ up to 2. I checked all exponent inequalities in exact rational arithmetic (`check_exponents.py`).
- For the critical step I give a second proof (Section 4). It is shorter and replaces Lemmas 10, 11, 13 and the set 𝔈_∞. It is complete, so Theorem 6 does not depend on those lemmas.
- I found no family with fixed δ for which the gain tends to 0. Section 5 explains why each candidate fails. Two circles that cross at a right angle at a point of Λ do lower the possible gain, but not to 0.
- The findings (Section 2) concern wording and notation only.

## 2. Findings

| # | Place | What | Seriousness | Correction |
|---|---|---|---|---|
| F1 | Theorem 6(a), 8.5 | [DZ, Def. 1.1] is stated for an exponent β>0. If δ_Γ ≥ 1+ε, then 1−δ_Γ+ε ≤ 0 and (a) is outside that definition. What is proved, (8.6), is true for all δ_Γ. | wording | "(a) For every ε₁>0 there is ρ<1 such that the estimate in [DZ, Def. 1.1] holds with h^{1−δ_Γ+ε−ε₁}. So Λ_Γ satisfies the FUP with exponent 1−δ_Γ+ε if this number is positive." |
| F2 | 8.3, Lemma 12 | 𝔈_j, 𝔈^♯_N, 𝔈_∞ are defined as subsets of 𝔛, later each is replaced by a finite union of discs. Then 𝔈 is no longer a subset of 𝔛. Harmless: Lemma 13 is used only for x∈𝔛∖𝔈, and 8.4 uses only μ₁(𝔈). | cosmetic | "Let 𝔈̃ ⊃ 𝔈 be the finite union of discs from the proof; from now on write 𝔈 for 𝔈̃." |
| F3 | 8.5, reduction to X₁,X₂ | The sum over 𝒵×𝒵 needs a disjoint partition. | cosmetic | "Choose disjoint Borel sets X′\_v ⊂ (Λ+v)(h) with union ⊃ Λ(C₁h^ρ); then the norm is ≤ Σ_{v,v′}‖1_{X′\_v}𝖡1_{X′_{v′}}‖." |
| F4 | 8.0 | After a translation that makes v₂=0 the other vector lies in B(0,2), not in B(0,1). | cosmetic | "v₁,v₂∈B(0,2)" |
| F5 | Lemma 8 | The hypothesis r ≤ 1/c₈ is not used: scaling keeps ν(B(z,ρ)) ≤ C₇ρ^δ and gives ν(Q) ≤ C₇. | cosmetic | Delete it. Then the fixed disc for 𝔈_∞ needs no condition. |
| F6 | Prop. 5, §7, §8 | C is the plane, a constant and a circle ("dist(x,C) ≤ CrN^{…}" in Lemma 9). C₂ is a constant in Prop. 5 and a circle in Lemmas 11–13. s_C, s_R, ε_C, ε_R are functions and values. | notation | Write S for circles, S₂ for the circle of Lemma 11, and C_\* for the constant in Prop. 5. |
| F7 | 8.0 Levels | "m is bounded in terms of δ₀" holds for T ≥ T₀(Γ,χ,δ₀). | cosmetic | Add "for large T". |

No finding changes a statement that is used later.

## 3. Line-by-line check

**(a) Q1, Q2.** Q1 is quoted exactly (arXiv:2204.11453v2, Theorem 2.1, p. 7). s and ε depend only on (E,κ). The threshold for the scale is chosen before the measures, so it is uniform. The η_i may be different. NC contains the case used here (no exceptional part). In Q2 a smaller ε₀ makes (i)–(iii) stronger, the range of ξ smaller and the bound weaker. τ=ε₀κ/4<ε₀κ. {|det_C a| ≤ N^{-ε₀}} is a disc of radius N^{-ε₀/2}, so (iii) gives mass ≤ 2N^{ε−ε₀κ/2} ≤ N^{-τ}. The dual norm is |ξ|/2π. The bound is N^{-ε₀²κ/4} ≤ N^{-ε}. N_* depends only on κ.

**(b) Lemmas 1, 2.** γ maps (q_γ,h) to (p_γ,|λ_γ|/h), which gives (2.3). (ii) is a packing argument with discs of mass ≥ cr^δ. In (iii) the case |z′−q_γ|<c/2 is needed and is treated. Lemma 2(i): the replacement from left to right uses only that the next factor is ≠0. (iii): V=−1−(u₀−p)/(v−u₀), so λ_{V∘a₀}=λ_{a₀}/(u₀−p), q_{V∘a₀}=q_{a₀}+O(s), and by (2.2) λ_{g_j}=λ_{g_{j−1}}·τλ_{a_j}ζ_j(b_j)(1+O(τ)). ω_j and ζ_j depend on A only through (a_{j−1},a_j).

**(c) Lemma 3, parameters, classes.**
- Lemma 3: h(p)−h(p₁)=(q_{b′}−q_b)(p−p₁)/((q_b−p)(q_b−p₁)). On 𝒯, h is near one of two roots. Both counts have the factor (ρ^{1/2}/τ)^δ, so #𝒯 ≤ Cτ^{-3δ}ρ^{δ/2}. Only δ ≥ δ₀ is used; nothing changes for δ up to 2.
- The sets F_i depend only on j and (a_{j−1},a_j). 𝒥 depends only on the label vector, which is constant on a class. So a class is a full product: 𝓕_j for j∈𝒥, one fixed letter for j∉𝒥. W̃_{AB} is a product, so the normalised sum over B∈𝒞 is a product measure.
- k is the sum of the quotas, so some type reaches its quota.
- Constants of Γ enter only through the thresholds τ₀, T₀ and through C, never in an exponent. c_* is a minimum of ε_bδ₀/4, ε_C/8, N_min-powers of ε′ and similar terms.
- (3.3) and (3.4) are correct.

**(d) Proposition 4.** (i) correct. *Type g*: N^{ε_C−κε₂}=1 makes the large ρ trivial; non-negligibility gives the factor M₁^{ε_C/4}. *Type (a,ν)*: transversal case: disc of radius Cρ^{1/2}. Parallel case: the argument on ℓ has derivative D/|z|², so z′ lies in two discs of radius Cρ^{1/2}N^{4c₃}. The exponent of N is 4κ+32c₃κ″−51c₃κ″=4κ−19ε″/17<0, better than claimed. *Type (o,ν)*: ζ_j=e^{iω_j}(x_j+iy_j), |y_j| ≤ 2N^{-2}; the real case of Q2 at N̂=|x| applies; the error is O(N^{-1+ε′}). ω(𝒞) depends only on (A,𝒞).

**(e) Proposition 5.**
- *q exists*: z=eη with e∈S_{t(𝒞)} is applied after the class is known, so t may depend on 𝒞. For F ≥ 0 the right side of (4.2) is a part of (2.4), hence between 0 and ∫Fψ_{a₀}dμ. So it is ∫F dν with ν ≤ ψ_{a₀}μ, and 1−q is a density with values in [0,1].
- *Restriction*: Q(A,𝒞,e) does not depend on B∈𝒞. This is what allows the full sum over B∈𝒞 inside for fixed η,η′.
- *Cauchy–Schwarz*: first in B (weight W̃) and e, then in (A,𝒞) with π=τ^δW̃(𝒞)/s^δ and Σπ ≤ C. Both give the stated powers s^{2δ}.
- *Freezing*: |Ξ| ≤ CN ≤ CM^{1/2} and the relative error τ=M^{-4} give O(τ^{1/2}).
- *Discarded terms* (1)–(3): each ≤ Cs^δM^{-c}. The set (B1) is treated correctly in the Remark.

**(f) Section 5.** Tsτ^{2k}=M is equivalent to ε₄=1/(6k+3/4). Ts²=T^{-1/3} is below τ^{1/2}. In case (B2) S=(m∘e)^{-1}(ℓ) contains η′ and e^{-1}(q_{a_k}), a point within Ct of q_e; these two points have distance ≥ c, so the radius of S is ≥ c. Then μ(S^{(ρ)}) ≤ Cρ^{α′} applies. The exponent is min(c,c′α′) with c,c′ from δ₀, and α′<2 gives c(δ₀)α′. All constants are uniform for φ,g in the class that defines κ(Γ).

**(g) Lemmas 6–8.** Lemma 6: q(g_K)=1 and ‖g_K‖ ≤ C/d give |c_l|=1+O(ρd^{-3}). Lemma 7: the three-point argument is correct; |a| ≤ C/d gives |n| ≤ 2. Lemma 8: with d=c₈θ^{2/δ} the two discs of radius d have mass ≤ θ²/(4C), so J ≤ Cθ^{-2}; c₈^δ ≤ c₈^{δ₀}. Scaling keeps the normalisation and the normals, so normals can be compared between levels. Lines are the case a=0, |b|=1, |g|=2dist.

**(h) Section 8.**
- *(8.1)*: the numerator of 1+UV is (u−v)(u₀−v₀). The terms log|x−v₀| and log|u₀−v| cancel in Ψ. The error is O(Tr²s²)=O(M²τ^{-4k}/T), independent of r. A linear approximation would give O(Trs²), which is too large for small r, so the exact form is needed.
- *(8.3)*: all three relations hold; the third with equality at worst.
- *Lemma 9*: C=U^{-1}(ℓ) contains x′, and x′∈P_j, so C is not heavy. This needs no information about y. The sums over a₀ and I lose nothing.
- *Lemma 10*: η′∉Z_i gives μ(H)<ϖ′^{ε₇′}. The loss i_max ≤ Cϖ′^{-ε₇} is compensated by ϖ′^{ε₇′/2}=ϖ′^{2ε₇}.
- *Lemma 11*: V(x₁)−V(x) has direction π/2−arg ℓ_i up to O(ϖ′^{1/4}), because arg∏ζ_j=ω(𝒞)+O(N^{-2}) for all B∈𝒞. U(y)(y−x₀)→x₀−y_J gives the tangent of C₂ at x₀, and L^* is orthogonal to it. Independent reason: for y,y′∈C₂ the function x↦log|x−y|−log|x−y′| has Apollonius circles as level curves, and these are orthogonal to every circle through y,y′.
- *Lemma 12*: radii ϖ^{0.0875}, ϖ^{0.2125}, ϖ^{0.243} against ϖ^{1/12}; numbers of classes ϖ^{-2ε₆} each. For 𝔈^♯_N, ϖ′^{1/5}s^♯ ≤ ϖr′ uses ϖ′ ≤ ϖ^{10}. Correct.
- *Lemma 13*: chain L^\* – C^{(j^\*)} – … – C^{(1)} with total turning ≤ mϖ^{1/8}, then C^{(1)} and C₂ cross at an angle ≥ 1 near x, so x∈𝔈_∞. j^\* exists, since r_m ≤ 2τ^{-2k-3/2}/T ≤ N′_min/T, and j^\* ≥ 2.
- *Measurability*: P_j, U_e, Z_i, Y_i are Borel; the 𝔈-sets are replaced by finite unions of discs. The statements for almost all x are sufficient for the Hilbert–Schmidt bound.
- *Number of levels*: ϖ is a power of T with exponent from δ₀, so m ≤ C(δ₀). *Final sum*: correct.

**(i) Section 8.5.** |y−y′|=2|z−z′|(1+|z|²)^{-1/2}(1+|z′|²)^{-1/2}, so the two phases differ by unimodular factors. The covering gives (#𝒵)² ≤ Ch^{-4(1−ρ)} pairs. The averaging over w,w′ gives ‖1_{X₁}F‖² ≤ Ch^{-δ}·h²·h^{2ε−δ}‖f‖², which is the square of h^{1−δ+ε}. ρ depends only on ε₁, as Def. 1.1 requires. Section 8.0–8.4 is uniform in the two translations: Lemma 9 uses the group only in y, Lemmas 10–13 only in x; the other measure enters only through ν(B(z,ρ)) ≤ Cρ^δ. For (b), n=3, (n−1)/2=1. The consequence with η=ε(1/2)/2 is correct: 1−δ_Γ+ε(1/2) ≥ η for 1 ≤ δ_Γ ≤ 1+η.

## 4. Second derivation of the critical step

This is my own argument. It replaces Lemmas 10, 11, 13, the lines ℓ_i, the sets Y_i, the splitting B=𝒢+ℛ and the set 𝔈_∞. From the text it uses Lemmas 1–3, Propositions 4 and 5, Lemmas 7, 8, 9, relation (8.3), and the sets P_j, 𝔛, 𝔈_j, 𝔈^♯_N. The exponents were checked in exact arithmetic (`check_alt.py`).

*Parameters.* ε₆ ≤ δ₀/2000, ϖ′^{ε₇′}:=ϖ^{6ε₆}, ϑ₀:=2(m+1)ϖ^{1/8}. Frame v₁=0, so μ₁=μ. *Goal:* ‖1_𝔛B‖ ≤ CT^{-c}, c=c(δ₀)>0. With Lemma 9 this gives the bound for B_T.

**Step 1 (fine and coarse directions agree).** Put 𝔈′=∪_j𝔈_j∪∪_N𝔈^♯_N, with the new ε₇′. The proof of Lemma 12 gives μ(𝔈′) ≤ Cϖ^{δ/12−14ε₆} ≤ Cϖ^{δ₀/20}. For each of the boundedly many squares I of side r₁ let 𝓗⁰(I) be the ≤ Cϖ^{-2ε₆} representatives of its heavy circles. For x∈𝔛∖𝔈′ choose a 1-admissible circle and its representative C⁰. This splits 𝔛∖𝔈′ into ≤ Cϖ^{-2ε₆} disjoint Borel sets 𝔛(C⁰). For x∈𝔛(C⁰):

(1) If s^♯=N/T for one of the values N, and a line L∋x satisfies μ(B(x,Cs^♯)∩L^{(Cϖ′^{1/4}s^♯)}) ≥ c(s^♯)^δϖ′^{ε₇′}, then ∠(dir L,dir_{C⁰}(x)) ≤ ϑ₀/2.

The chain is L – C^{(j^*)} – … – C^{(1)} – C⁰. Each link up to C^{(1)} costs <ϖ^{1/8}, the last one ≤ Cϖ^{1−1/40}.

**Step 2 (a restriction that depends only on C⁰).** Use the transposed scales. Fix C⁰ and a₀∈S_s with ψ_{a₀}≢0 on 𝔛(C⁰). Put x₀=p_{a₀}, θ₀=dir_{C⁰}(x₀); on B(x₀,Cs) the direction of C⁰ changes by less than ϖ. Take V(v)=v. For an origin class 𝒞 let Z(A,𝒞,e) be the union of the sets H_ℓ={η∈U_e: m(eη)∈ℓ^{(ϖ′^{1/4}t(𝒞))}} over all lines ℓ with μ(H_ℓ) ≥ ϖ′^{ε₇′} and ∠(arg σ_A+ω(𝒞)+dir ℓ,θ₀) ≥ 2ϑ₀. Put Q=Λ∖Z, and Q=Λ for the other classes. Q does not depend on B∈𝒞. Let q be the function (4.2).

*Claim 1: q=1 almost everywhere on 𝔛(C⁰)∩{ψ_{a₀}≠0}.* Otherwise x=E_{AB}eη with η∈H_ℓ for such an ℓ (up to a null set). By Lemma 2(iii) and Prop. 4(iii) E_{AB}e(H_ℓ) lies in B(x,Cs^♯)∩L^{(Cϖ′^{1/4}s^♯)}, L∋x the line of direction arg σ_A+ω(𝒞)+dir ℓ. Its mass is ≥ c(s^♯)^δϖ′^{ε₇′}. By (1) ∠(dir L,θ₀)<ϑ₀, a contradiction. ∎

*Claim 2.* Let D=T((x₀−y′)^{-1}−(x₀−y)^{-1}) and call (y,y′) *aligned* if ∠(arg D,π/2−θ₀)<2ϑ₀. Then
 ‖q^{1/2}ψ_{a₀}^{1/2}B‖⁴ ≤ Cs^{2δ}(M′^{-c}+ϖ′^{ε₇′}+(μ₂×μ₂){(y,y′) aligned, |x₀−y|,|x₀−y′| ≥ c_χ/2}).
*Proof.* As for Lemma 10, but the phase is linearised directly: Ψ(x)=const+Re(D(x−x₀))+O(Ts²), and Ts²=τ′^{-4k−1/2}/(Tr₁²) ≤ ½τ′^{1/2}. (B1) contributes ≤ CM′^{-c}. In case (B2) the direction of m(eη)−m(eη′) is within 2ϖ′^{3/2} of β₀=π/2−arg D−arg σ_A−ω(𝒞). So η,η′∈H_ℓ for the line ℓ through m(eη′) of direction β₀. If (y,y′) is not aligned, then ∠(arg σ_A+ω(𝒞)+β₀,θ₀)=∠(π/2−arg D,θ₀) ≥ 2ϑ₀; since η′∉Z, μ(H_ℓ)<ϖ′^{ε₇′}. ∎

*Aligned pairs lie on circles orthogonal to C⁰.* Put w=(x₀−y)^{-1}, w′=(x₀−y′)^{-1}. If (y,y′) is aligned, w is within Cϑ₀ of the line through w′ of direction π/2−θ₀. The image of this line under w↦x₀−1/w is a circle C₂ through y′ and x₀. Near x₀ we have y−x₀=−1/w, so the tangent of C₂ at x₀ has direction θ₀−π/2, orthogonal to C⁰. The radius of C₂ is ≥ c, and y∈C₂^{(Cϑ₀)}. Call a₀ *exceptional* if some circle C₂ of this kind has μ₂(C₂^{(Cϑ₀)}) ≥ ϖ^{6ε₆}. For the other a₀, Claims 1 and 2 give
 ∫_{𝔛(C⁰)}ψ_{a₀}|Bf|²dμ ≤ ‖q^{1/2}ψ_{a₀}^{1/2}Bf‖² ≤ Cs^δ(M′^{-c}+ϖ^{6ε₆})^{1/2}‖f‖².
The sum over ≤ Cs^{-δ} elements a₀ and ≤ Cϖ^{-2ε₆} circles C⁰ is ≤ C(ϖ^{-2ε₆}M′^{-c/2}+ϖ^{ε₆})‖f‖², a negative power of T if ε₆ is small in terms of δ₀.

**Step 3 (exceptional a₀).** Now x₀ lies on a circle C₂ that is heavy for μ₂ (thickness ≤ ϖ^{1/9}, mass ≥ ϖ^{6ε₆}) and orthogonal to C⁰ at x₀. By Lemma 8 there are ≤ Cϖ^{-12ε₆} representatives C₂⁰, and |g_{C₂⁰}(x₀)|,|g_{C⁰}(x₀)| ≤ Cϖ^{1/12}. By Lemma 7 x₀ lies in two discs of radius Cϖ^{1/48} for each pair (C⁰,C₂⁰). So these supports have total measure ≤ Cϖ^{δ/48−14ε₆} ≤ Cϖ^{δ₀/80}. This part of B, and 1_{𝔈′}B, have small Hilbert–Schmidt norm. ∎

**Geometric core.** For x∈C, y∈C′ the mixed arc-length derivative of log|x−y| is G=cos(dir_C(x)+dir_{C′}(y)−2arg(x−y))/|x−y|². If C′ passes through x, this is ±cos∠(C,C′ at x)/|x−y|², so it vanishes exactly for orthogonal circles.

*Claim A.* Let ν₁,ν₂ be measures on a fixed disc with ν_i(B(z,ρ)) ≤ C_νρ^δ. For all circles C,C′ of radius ≥ c₁ and 0<η ≤ 1, the set {(x,y)∈C×C′: |x−y| ≥ c₀, |cos(dir_C(x)+dir_{C′}(y)−2arg(x−y))| ≤ η} has (ν₁×ν₂)-measure ≤ Aη^{δ/5}, with A independent of C,C′.
*Proof.* Fix x; g=g_{C′}(x), n=n_{C′}(x), w=1/(y−x). Then w lies on the normalised circle Ĉ: g|w|²+2Re(nw)+a_{C′}=0 of radius 1/|g|, and dir_Ĉ(w)=dir_{C′}(y)−2arg(y−x). So the condition fixes the direction of Ĉ at w up to O(η). Put κ₀=η^{4/5}. If |g| ≥ κ₀, y lies in two discs of size Cη/κ₀. If |g|<κ₀, then dir_Ĉ(w)=−dir_{C′}(x)+O(κ₀), so C and C′ cross near x at an angle ≥ 1, and by Lemma 7 x lies in two discs of radius Cκ₀^{1/4}. ∎

*Model case.* If μ₁,μ₂ are δ-regular and carried by ≤ H circles each, and μ₂ has one-dimensional Fourier decay with exponent β along each of its circles, then ‖B‖ ≤ CH²T^{-c(β,δ₀)}: cut the circles into arcs of length T^{-2/5}; the pairs of arcs with |G| ≥ T^{-1/20} have a nondegenerate bilinear phase; the others have small Hilbert–Schmidt norm by Claim A. (The details are not published.) So circles in any position are no obstruction.

## 5. Attempts to break Theorem 6

1. **Λ inside a circle.** For a cocompact Fuchsian group (δ=1), Γ\H³=R×Σ with metric dr²+cosh²r g_Σ. Separation of variables gives −∂_r²+(1/4+r_j²)/cosh²r, with resonances ±r_j−i(l+1/2). So the essential gap is 1/2>0, in agreement with (b). For δ<1 the theorem reduces to the real case E=R.
2. **Two circles crossing at a right angle.** For R and iR, G=−2xη/(x²+η²)² at (x,iη). It vanishes only at the crossing point. If this point is not in Λ, nothing happens. If it is in Λ, the gain is really smaller. *Observation (mine, with proof):* let C₁,C₂ be orthogonal at x₀∈Λ, let x₀ be fixed by a loxodromic element that preserves C₁, and let Λ∩C_i have covering numbers ≥ cρ^{-δ_i} near x₀ (i=1) and away from x₀ (i=2). Then ‖B_T‖ ≥ cT^{-(3δ−δ₁−δ₂)/4} for suitable χ. Proof: on X=Λ∩B(x₀,aT^{-1/2})∩C₁^{(a/T)} and Y=Λ∩C₂^{(aT^{-1/2})} (away from x₀) the phase is a function of x plus a function of y up to O(a), because Re(τ/(x₀−y)), τ the tangent of C₁ at x₀, is constant on C₂. So ‖B_T‖² ≥ cμ(X)μ(Y), and self-similarity at x₀ gives the masses. So for such groups the gain is at most about δ/4 if δ₁,δ₂≈δ. This does not contradict the theorem, and larger numbers of circles do not make it worse (Section 4, Step 3).
3. **Directions that turn.** Let Λ look like a circle C₂ down to scale T^{-1/2} and like segments orthogonal to C₂ below. Then the fine part of x produces no oscillation in y∈C₂, but the coarse part does, with frequency ≥ T^{1/2}. In the proof such x lie in some P_j.
4. **Slow turning (nearly Fuchsian groups, spirals).** If the approximating circle turns by η per factor 2 in scale, it turns by about η log T between adjacent levels. If this is ≥ ϖ^{1/8}, x lies in P_j∪𝔈_j. If not, the total turning is ≤ mϖ^{1/8}. Only T₀ and C depend on η, not the exponent.
5. **Large Fuchsian subgroups F_n with δ(F_n)→δ_{Γ_n}=δ fixed.** Most points of Λ leave each circle at some level and lie in P_j. The points that stay near one circle form 𝔛 and are treated by the critical step. Neither exponent depends on n.
6. **δ→0 and δ→2.** By the remark after [DZ, Def. 1.1] the gain is at most δ/2, so ε(δ₀)→0 as δ₀→0 is necessary. For δ near 2 (a) says nothing, but the bound for B_T holds; no step uses δ<1.
7. **No family with fixed δ and gain →0 exists**, since the proof is correct. The reason: an obstruction needs a circle C₂∋x that carries many y, while Λ near x looks like a line orthogonal to C₂ on *all* scales from 1 to 1/T. On scale 1 this means that a circle heavy for x crosses C₂ at a right angle near x. There are few such circles, so this happens only in few small discs.

## 6. Numerical checks (floating point; not part of any proof)

- `group_checks.py`: Schottky group with 4 generic generators in PSL₂(C), δ≈0.77. (2.2) holds to 5·10^{-13}. In (2.3), Lemma 1(i),(ii) and Lemma 2(i),(iii) (k=3, τ from 2^{-5} to 2^{-13}) the ratios to the claimed bounds stay bounded.
- `lemma_checks.py`: (7.1), (8.1), the orthogonality in Lemma 11 and the chord–tangent relation hold to rounding error. Random near-extremal configurations give bounded constants in Lemma 6 (≤ 24) and Lemma 7 (≤ 0.23). The ratio in Claim A stays bounded.
- `kernel_direction.py`: for the part of μ near x₀ on a line of direction L, the kernel K(y,y′) stays near 1 only if |D|s|cos(arg D+L)| ≲ 1 (mean |K|: 0.89 for values <0.3, 0.24 for values >1000). This is the direction formula of Lemma 11.
- Norms ‖B_T‖ on L²(μ) for reflection groups (own code; it reproduces the author's values of δ). Average exponent = −Δlog‖B_T‖/Δlog T over the stated range:

| group | δ | T | norm, first → last | average exponent | exponent, second half | δ/2 |
|---|---|---|---|---|---|---|
| Fuchsian (circle) | 0.500 | 2^6…2^20 | 0.3174 → 0.0635 | 0.166 | 0.225 | 0.250 |
| two orthogonal lines | 0.500 | 2^6…2^20 | 0.3962 → 0.0670 | 0.183 | 0.181 | 0.250 |
| vertical pairs on a diagonal L=1 | 0.500 | 2^6…2^18 | 0.4324 → 0.0999 | 0.176 | 0.218 | 0.250 |
| vertical pairs on a diagonal L=3 | 0.389 | 2^6…2^20 | 0.3911 → 0.1598 | 0.092 | 0.187 | 0.194 |
| near Fuchsian eta=0 | 0.500 | 2^6…2^18 | 0.4048 → 0.0846 | 0.188 | 0.189 | 0.250 |
| near Fuchsian eta=0.01 | 0.500 | 2^6…2^18 | 0.4048 → 0.0845 | 0.188 | 0.189 | 0.250 |
| near Fuchsian eta=0.1 | 0.500 | 2^6…2^18 | 0.4042 → 0.0849 | 0.188 | 0.192 | 0.250 |
| generic 5 discs | 0.500 | 2^6…2^18 | 0.4614 → 0.0925 | 0.193 | 0.217 | 0.250 |
| Fuchsian triple + tiny disc t=0.3 | 0.500 | 2^6…2^18 | 0.4819 → 0.1017 | 0.187 | 0.208 | 0.250 |
| Fuchsian triple + tiny disc t=0.03 | 0.450 | 2^6…2^18 | 0.3722 → 0.1188 | 0.137 | 0.160 | 0.225 |
| Fuchsian triple + tiny disc t=0.003 | 0.435 | 2^6…2^18 | 0.3458 → 0.1275 | 0.120 | 0.156 | 0.218 |
| Fuchsian triple + tiny disc t=0 | 0.432 | 2^6…2^18 | 0.3425 → 0.1290 | 0.117 | 0.156 | 0.216 |
| orthogonal triples D=2.6 | 0.500 | 2^6…2^16 | 0.4513 → 0.1327 | 0.177 | 0.201 | 0.250 |
| orthogonal triples D=6 | 0.500 | 2^6…2^16 | 0.5259 → 0.1828 | 0.152 | 0.193 | 0.250 |
| three triples on orthogonal lines D=2.8 | 0.500 | 2^6…2^16 | 0.4314 → 0.1131 | 0.193 | 0.212 | 0.250 |
| crossing at a point of Λ, angle π/2, full | 0.500 | 2^6…2^18 | 0.4558 → 0.1391 | 0.143 | 0.162 | 0.250 |
| crossing at a point of Λ, angle π/2, crossing block | 0.500 | 2^6…2^18 | 0.0974 → 0.0449 | 0.093 | 0.119 | 0.250 |
| crossing at a point of Λ, angle π/4, full | 0.500 | 2^6…2^18 | 0.4795 → 0.0951 | 0.195 | 0.230 | 0.250 |
| crossing at a point of Λ, angle π/4, crossing block | 0.500 | 2^6…2^18 | 0.0806 → 0.0307 | 0.116 | 0.069 | 0.250 |
| crossing at a point of Λ, angle π/2, full | 0.300 | 2^6…2^22 | 0.4947 → 0.1962 | 0.083 | 0.111 | 0.150 |
| crossing at a point of Λ, angle π/2, crossing block | 0.300 | 2^6…2^22 | 0.1300 → 0.0795 | 0.044 | 0.098 | 0.150 |
| Fuchsian (circle) | 0.300 | 2^6…2^22 | 0.6411 → 0.1240 | 0.148 | 0.122 | 0.150 |
| two orthogonal lines | 0.300 | 2^6…2^22 | 0.4490 → 0.1787 | 0.083 | 0.143 | 0.150 |
| vertical pairs on a diagonal L=1 | 0.300 | 2^6…2^22 | 0.4701 → 0.1883 | 0.082 | 0.111 | 0.150 |
| vertical pairs on a diagonal L=3 | 0.300 | 2^6…2^22 | 0.5270 → 0.1931 | 0.091 | 0.131 | 0.150 |

All exponents are positive. None tends to 0 along a family.

## 7. Scope and files

Not audited: Theorems 1, 2, 4, 5, the upper bound in Theorem 3, Sections 9–12, questions of priority. The quoted theorems were compared with the sources, not re-proved.
The programs `check_exponents.py`, `check_alt.py`, `group_checks.py`, `lemma_checks.py`, `kernel_direction.py`, `crossfam.py`, `psnorm.py`, `norms.py`, `norms2.py`, `crossing.py` are in the folder `checks`, where their names begin with `audit1-`. The outputs and the working notes are not published.

Sources read: [HS] He, de Saxcé, arXiv:2204.11453v2, definition of NC and Theorem 2.1 with proof. [DZ] Dyatlov, Zahl, arXiv:1504.06589v3, Definition 1.1 with the following remark, Theorem 3 and Section 5.
