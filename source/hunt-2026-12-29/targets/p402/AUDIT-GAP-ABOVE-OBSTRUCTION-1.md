*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-ABOVE-OBSTRUCTION.md` (Sections 1 and 2). [X] is `NOTE-GAP-EVEN-DIMENSIONS.md`, [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, OBS is `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`, all in this folder. All nine findings are corrected in the published version, and the two optional remarks are added there; the second derivations needed no change. sha256 of the original report: ed0bc1a72ceb1d4f10dba40844318017093f314c1b1d690303b4fa7a9ae1fcce.*

# Audit of Sections 1 and 2 of "The essential spectral gap for δ>⌊(d−2)/3⌋: an improvement that depends only on δ and d, in every dimension"

*Object.* The first version of `NOTE-GAP-ABOVE-OBSTRUCTION.md`, 92815 bytes, sha256 575feda0ab36625064515e9496c682cafa78bff44b2be4161305f17a3e15c6e8 (checked). The three corrections that the author had made before this audit do not concern Sections 1 and 2. I went through Sections 1 and 2 line by line three times and read the whole text once.

## 1. Verdict

**The part as a whole (Sections 1 and 2): VALID WITH MINOR FIXES.** I found no gap and no false statement of a lemma. One finding (number 1) concerns a true estimate whose reason is missing and which is used at essential places; the missing argument has three lines and is given below. All other findings are small.

| Item | Verdict |
|---|---|
| 1.1, formulas (1.1), (1.2) | VALID |
| Lemma 1.1 | VALID |
| Lemma 1.2 | VALID |
| Lemma 1.3 | VALID |
| Lemma 1.4 | VALID |
| 1.2, definitions | VALID WITH MINOR FIXES (finding 4, a reference) |
| Lemma 1.5 | VALID |
| 2.1, Lemma 2.1 | VALID (findings 6 and 9 are about wording) |
| 2.2, formula (2.1) | VALID WITH MINOR FIXES (findings 1, 5) |
| Lemma 2.2 | VALID WITH MINOR FIXES (findings 1, 2, 3) |

## 2. Findings

**1. The bound for Ad(h).** *Place:* 2.2, "For h ∈ 𝖶_a we have cr^a ≤ λ_h ≤ Cr^a, so the norms of h̃^{±1} and Ad(h^{±1}) are ≤ Cr^{−a}." *What is wrong:* the bound is true, but for Ad the word "so" has no basis. The quoted fact [D3, (1.6)], ‖γ̃^{±1}‖ ≤ C/λ_γ, gives only ‖Ad(h^{±1})‖ ≤ Cr^{−2a}, because Ad(h)(a∧b)=h̃a∧h̃b is quadratic in h̃. The better bound is not stated in the notes that the text uses. *Why it matters:* it is used for long words, where a loss of r^{−a} would be fatal: "r^aAd(h) is bounded" in 2.2, hence (R1) in 4.1, (5.3), and ‖β‖ ≤ 1 in 6.4; also t_k ≥ cr^{2s} in Lemma 2.2 (with r^{−2s} for each factor one gets only cr^{4s}, not t_k ≥ r^{3s}). *Seriousness:* minor, but it should be repaired. *Corrected text:*

> For h ∈ 𝖶_a we have cr^a ≤ λ_h ≤ Cr^a. The norms of h̃^{±1} and of Ad(h^{±1}) are ≤ Cr^{−a}. Indeed h is the composition of the translation by −q_h, of J, of λ_hO_h, and of the translation by p_h. The maps of V that belong to translations by bounded vectors, to J and to O_h are bounded together with their inverses, and so are their actions on Λ²V. To x ↦ λx belongs diag(1,…,1,λ,λ^{−1}); for λ ≤ 1 its norm on V and its norm on Λ²V are both λ^{−1}, since λ·λ^{−1}=1. The map h^{−1} has the same form.

**2. The number 10 in the proof of Lemma 2.2.** *Place:* "the following sets have masses ≤ Cϑ^β<ϱ^c/10". *What is wrong:* for the choice of h_k′ up to 2p+4 of these sets have to be avoided at the same time: p+2 balls around the p_{h_j}, at most p+1 balls around the p_{h_j′}, j<k, and one ball around q_{h_k}. So 10 is not enough for p ≥ 4 (d ≥ 11). *Seriousness:* trivial, since the masses are ≤ Cϱ^{2c}. *Corrected text:* "≤ Cϑ^β<ϱ^c/(2p+4)"; and in the statement "Let ϱ ∈ (0,1) be small, depending on Γ, c, d and β" (the constant C of (3.1) enters).

**3. The last sentence of Lemma 2.2.** *Place:* "The same holds for suitable h_k,h_k′ ∈ H and the maps h_k^{−1}h_k′ …". *What is wrong:* Proposition 4.3(i) needs for B_t⁺ that h₁ is again the *given* element. The proof gives this, the sentence does not say it. *Seriousness:* minor (wording). *Corrected text:*

> The same holds, with the same given h₁ and suitable h₂,…,h_{p+2},h₁′,…,h_{p+2}′ ∈ H, for the maps h_k^{−1}h_k′ with the points q_{h_k},q_{h_k′} in the place of p_{h_k},p_{h_k′}; in particular dist(𝐯(q_{h₁}),B) ≤ r^sϱ^{−C₁c}.

**4. References to [D3].** B₀, p_γ, q_γ, J, 𝐯, D_xk and the formulas (1.1)–(1.7) are in [D3, 1.2]; [D3, 1.1] contains only conventions. *Correction:* "1.1" → "1.2" in the list of notes at the beginning, in 1.2 ("the ball B₀ of [D3, 1.1]") and in 8.3(b). [D3] is written for d=3; it would help to add in 2.2 "(for every d and for words of length ≤ 7N₀ by [X, 1.1, 3.2])". I checked that [X] says this. *Seriousness:* cosmetic.

**5. (2.1) for subspaces of V.** (2.1) is stated for 𝔤 only, but it is used also for subspaces of V, with h̃ in the place of Ad(h), for example in 6.4 (Z1), in Step 2 of Section 5 (the spaces g₁^{−1}Z) and in Section 7, (I) ("We apply h\* to the second relation"). *Add after (2.1):* "The first statement holds in the same way for 𝒜,𝒰 ⊂ V and h̃^{±1}." The proof is the same. *Seriousness:* cosmetic.

**6. "Orthogonal complement".** *Place:* last paragraph of 2.1, and the proof of (R2) in 4.1: "the projection T to the orthogonal complement". In 1.1 "orthogonal" in 𝔤 is reserved for κ, which is indefinite; a κ-orthogonal projection need not exist or be bounded by 1. *Correction:* "the *Euclidean* projection to the *Euclidean* orthogonal complement" (6.2 says it correctly). *Seriousness:* cosmetic.

**7. Proof of Łojasiewicz's inequality in 1.5.** φ(t)=max{g(x): f(x) ≤ t} is defined only for t ≥ min f. If f has no zero, the claim is trivial. *Add:* "(if f has a zero; otherwise the claim is trivial)". *Seriousness:* cosmetic.

**8. Notation.** In 2.2 and in the proof of Lemma 2.2, h′ is the derivative of h (in |h′(x)|) and also a second word (h′=h_k′). Write h̄_k for the second word. *Seriousness:* cosmetic.

**9. Lemma 2.1(c).** A_𝒱 is an arbitrary subset, so either assume that it is measurable or read "measure" as outer measure. In all applications G is a finite set of words. *Seriousness:* cosmetic.

*Optional, no change is necessary.* (i) In Lemma 1.2(a) one has −𝔅(w₁,w₁)=2c₁e₁𝔅(c,e) and −𝔅(w₂,w₂)=2c₂e₂𝔅(c,e), so w₁,w₂≠0 at once. Then a∧w₁ and [c′∧e′,a∧w₁]=a∧u already span a∧span(c′,e′), and the spaces W₊,W₋ are not needed. (ii) In Lemma 1.5(c) e₁=e holds also for a=1, because dim B=dim B₁: for 𝒱 invariant under B̂=B+B₁ with â=1 both numbers are dim Ê+dim B̂−(p+2). So the types are equal.

## 3. Points that were checked with special attention

**(a) Lemma 1.1.** so(1,l−1) is a simple real Lie algebra for every l ≥ 4. For l=4 it is sl₂(C) as a real algebra; then Λ²B is irreducible over R, but not absolutely irreducible. This does no harm, because Λ²B occurs with multiplicity one, so its only submodules are 0 and Λ²B. B is absolutely irreducible, so End(B)=R and the submodules of B⊗B^⊥ are exactly the B⊗E. The dimensions l(l−1)/2>l>1 separate the three types, and complete reducibility gives (1.3). For (b): the Λ²B-part Py̌∧Pw=0 gives w=ty̌+w′ with w′ ∈ B^⊥, then Py̌∧w′ ∈ B∧E and Py̌≠0, so w′ ∈ E. (c) follows from Py̌⊗w_⊥=Pw⊗y̌_⊥. (d): B=R𝐯(x)⊕D_xU⊕R𝐯(z), L_x(𝐯(z)∧D_xu)=−2|z−x|²u, L_x(b∧e)=−2𝔅(b,𝐯(x))k_e with k_e ⊥ U and e ↦ k_e injective; so dim L_x(𝒱)=ap+dim E. The point z ∈ R^d exists, because the light vectors of B that are not multiples of 𝐯(x) have infinitely many directions.

**(b) Lemma 1.2.** (a) is true for any four different points, also if they lie on one circle (then dim span=3) and in the case (c₁,e₁)∥(c₂,e₂), which the proof treats separately. a=c has to be excluded: then the algebra has dimension 2, not 3. The text excludes it. In (b) the case a=c is harmless, since 𝐯(a)∧𝐯(c)=0, and in 1.5(b) all 2(p+2) points are different. For several pairs (a_k,b_k) of different points the algebra is Λ² of the span of all 𝐯(a_k),𝐯(b_k), by (a) for each two pairs.

**(c) Lemma 1.3.** The rotation plays no role. g̃ is an isometry of the definite space (N,−𝔅), so the eigenvalues of Ad(g) on 𝐯(P)∧N, R𝐯(P)∧𝐯(Q)⊕Λ²N, 𝐯(Q)∧N have the absolute values t^{−1},1,t. These three numbers are different, each of the three spaces is a sum of generalised eigenspaces, and every invariant subspace is the sum of its intersections with them. This is true for rotations of finite order, for the identity and for eigenvalue −1. No recurrence of the powers of the rotation is used.

**(d) Lemma 1.4 and d ≤ 3p+1.** The proof is correct. The condition cannot be weakened. Let d ≥ 3p+2 and let f₀,…,f_{d+1} be a basis of V with 𝔅=diag(1,−1,…,−1); note d+1 ≥ 3p+3.
- (a) fails for B=B₁=⟨f₀,…,f_{p+1}⟩, E=⟨f_{p+2},…,f_{2p+2}⟩, E₁=⟨f_{2p+3},…,f_{3p+3}⟩.
- (b) fails for B₁=⟨f₀,…,f_{p+1}⟩, E₁=⟨f_{p+2},…,f_{2p+2}⟩, B=⟨ω,f_{2p+3},…,f_{3p+3}⟩ with ω=2f₀+f_{p+2}: here 𝔅(ω,ω)=3, 𝔅(ω,f_{p+2})=−1, and 𝔅 on B×(B₁⊕E₁) has rank 1.
- (c) fails for B=⟨f₀,…,f_{p+1}⟩, B₁=⟨f₀,f_{p+2},…,f_{2p+2}⟩, E₂=⟨f_{2p+3},…,f_{3p+3}⟩.

These were checked exactly for (d,p)=(5,1),(7,1),(8,2),(9,2),(10,2), and randomly moved versions also for (11,3). For (d,p)=(5,2),(6,2),(7,2),(8,3),(9,3),(10,3) the lemma holds.

**(e) Lemma 1.5.** All parameter spaces are compact: Grassmannians, B₀, O(d), [0,½], and the closures X_τ. X_τ⁰ is relatively closed in {n(B)>0}, as the text says, because O(𝔅) acts transitively on the Lorentzian subspaces of a given dimension with continuous local sections, and the types (a,e,c) are preserved by limits there. The factor n(B) makes the functions continuous on X_τ. In (b), t|P−Q|^mAd(g) has a continuous extension to t=0 and P=Q (m=8 is enough). ν does not occur in the compact sets; it enters only through lower bounds for the factors of g. So N and C are fixed before ν and ϵ, and they depend only on d (finitely many p, dimensions and types). B₀ is the unit ball after a similarity; so nothing depends on Γ. (a) does give an invariant subspace of the *same dimension*: Inv(B) consists of subspaces of dimension dim 𝒱, and if it were empty, then dist=1 and η<1 would be contradicted. "Not orthogonal up to ϵ" in (g) follows in the same way from ν² ≤ g ≤ Cf^{1/N}. A lower bound for n(B₁) is really necessary in the third claim of (g). *Example, d=3p+1:* let 𝐳,𝐳′ be isotropic, 𝔅(𝐳,𝐳′)=1, and let P₁,P₁′,P₂ be negative definite, orthogonal to each other and to 𝐳,𝐳′, of dimensions p+1,p,p. For B₁=R(𝐳+ν𝐳′)⊕P₁, E₁=R(𝐳−ν𝐳′)⊕P₁′ ⊂ B₁^⊥ and B=R𝐳⊕R𝐳′⊕P₂ all numbers κ(b∧b′,b₁∧e₁) for the basis vectors are ≤ 2ν, but 𝔅(𝐳′,𝐳−ν𝐳′)=1. The lemma has this hypothesis, and it is satisfied where the lemma is used.

**(f) Lemma 2.1.** Every item is correct.
- ϵ_{l−1}^l=ϵ_l^{l/M} ≥ ϵ_l^{1/4}, because l ≤ D₀=M/4. So the coefficients are ≤ Cϵ_l^{−1/4}, the errors are ≤ Cϵ_l^{3/4} in (b) and ≤ Cϵ_l^{1/2} in (c), and Cϵ₀^{1/2} ≤ ϵ°=ϵ₀^{1/8} for small ϵ_\*. (ϵ_l ≤ ϵ₀ and ϵ_\* ≤ ϵ_l for all l.)
- The exceptional mass is ≤ Σ_l(C₀/θ_l)θ_{l−1}=C₀Σθ_l² ≤ Cθ_\*². The number of spaces is ≤ ΣC₀/θ_l ≤ Cθ_\*^{−3^{D₀−1}}, so the exponent 3^{D₀} is more than enough. This is the precise sense of "only few values".
- Measurability: G(𝒱) and {g: |T_𝒱ω| ≤ ϵ_\* on 𝔳(g)} are preimages of closed sets.
- Uniqueness: the list depends on choices, but once it is chosen, 𝒱(g) is a function of g. Only this is used.
- l=1 is treated correctly: G({0}) is empty, since ϵ₀<1.

**(g) 2.2 and Lemma 2.2.** (3.1) is used only for the spans of k ≤ p+1 vectors 𝐯(p_{h_j}) and for balls. The transition from p_h ∈ S₁^{[ϑ]} to μ costs only a constant, since 𝐯 is Lipschitz on B₀. One gets |𝐯(p_{h₁})∧⋯∧𝐯(p_{h_{p+2}})| ≥ ϑ^{p+1}, ϑ=ϱ^{2c/β}; the fixed points differ from p_{h_k},p_{h_k′} by ≤ Cr^s/ϑ, which is much less than ϑ^{p+1} for C₁ ≥ 2(p+4)/β. The multiplier satisfies cr^{2s} ≤ t_k ≤ C(r^s/ϑ²)² ≤ ½; the lower bound needs finding 1. P_k,Q_k ∈ B₀, because all p_γ,q_γ lie in the concentric ball of half the radius; this is needed for Lemma 1.5(b). (2.1) is correct; for ι even r^{−3a} is enough.

*Order of constants.* In Section 1: N, C depend on d only. In 2.1: M=4D₀, then ϵ_\* small depending on D₀, C on C₀ and D₀. In Lemma 2.2: C₁(d,β), then ϱ. No constant is used before it is chosen, and no exponent depends on Γ.

## 4. Second derivations

**4.1 Lemma 1.4 (ranks).** *Fact R: if S ⊂ V, 𝔅|\_S is nondegenerate and F,F₁ ⊂ S, then rank 𝔅|\_{F×F₁} ≥ dim F+dim F₁−dim S.* (The rank is dim F−dim(F∩F₁^⊥), and the orthogonal complement of F₁ in S has dimension dim S−dim F₁.)

(a) Take S=V, F=B⊕E, F₁=B₁⊕E₁. The matrix M of 𝔅 on F×F₁, with the blocks M₁₁ (B×B₁), M₁₂ (B×E₁), M₂₁ (E×B₁), M₂₂ (E×E₁), has rank ≥ 4p+6−(d+2)=4p+4−d ≥ p+3. M₁₁≠0, since two Lorentzian spaces are not orthogonal. If B∧E ⊥ B₁∧E₁, then M₁₁⊗M₂₂=M₁₂⊗M₂₁ as functions of (b,b₁,e,e₁). If M₂₂=0, then M₁₂=0 or M₂₁=0, and rank M ≤ p+2. If M₂₂≠0, then M₁₁=u⊗v and M₂₂=w⊗z have rank 1, M₁₂=s·u⊗z, M₂₁=s^{−1}w⊗v, and M=(u,s^{−1}w)⊗(v,sz) has rank 1. Both are contradictions.

(b) Λ²B ⊥ B₁∧E₁ means that the functionals 𝔅(·,b₁)|\_B and 𝔅(·,e₁)|\_B are proportional for all b₁ ∈ B₁, e₁ ∈ E₁. By Fact R rank 𝔅|\_{B×(B₁⊕E₁)} ≥ (p+2)+(2p+3)−(d+2)=3p+3−d ≥ 2. If 𝔅|\_{B×E₁}≠0, then, as also 𝔅|\_{B×B₁}≠0, all these functionals are multiples of one functional and the rank is 1, a contradiction.

(c) If E₂ ⊥ B,B₁, then 𝔅 is negative definite on E₂, and S=E₂^⊥ is nondegenerate, has dimension d+1−p and contains B,B₁. So rank 𝔅|\_{B×B₁} ≥ 2(p+2)−(d+1−p)=3p+3−d ≥ 2. But Λ²B ⊥ Λ²B₁ means that all 2×2 minors vanish, so the rank is ≤ 1. ∎

In all three items the inequality that is needed is exactly d ≤ 3p+1.

**4.2 Lemma 2.1 (from above, with a maximal determinant).** *Construction.* Start with the node (𝖤,G). For a node (𝒱,A), A ⊂ G(𝒱), l=dim 𝒱 ≥ 2, choose successively hyperplanes 𝒱_i ⊂ 𝒱 such that A_i=A∩G(𝒱_i)∖(A₁∪…∪A_{i−1}) has measure ≥ θ_{l−1}; the pairs (𝒱_i,A_i) are the new nodes; for g in the rest A° of A put 𝒱(g)=𝒱. Nodes of the same dimension l have disjoint sets A, so there are ≤ C₀/θ_l of them (one for l=D₀). Here 𝒱(g) exists for every g.

*Exceptional nodes.* Let A′ ⊂ A° be the set where the condition on 𝔳(g) holds. If A′ ⊂ G(𝒱₁) for a hyperplane 𝒱₁ ⊂ 𝒱, then ν(A′)<θ_{l−1}, since the choice has stopped. The sum over all nodes is ≤ CΣθ_l² ≤ Cθ_\*².

*Other nodes.* Let K be the set of the projections to 𝒱 of the unit vectors of the 𝔳(g), g ∈ A′. K spans 𝒱, since otherwise A′ ⊂ G(𝒱₁). Choose w₁,…,w_l ∈ K such that |w₁∧⋯∧w_l| is at least half of the supremum. By Cramer's rule every w ∈ K is Σc_jw_j with |c_j| ≤ 2. Let H_k=span(w_j: j≠k) and h_k=dist(w_k,H_k); so dist(w,H_k) ≤ 2h_k for w ∈ K. As A′ is not contained in G(H_k), 2h_k ≥ ϵ_{l−1}−ϵ_l ≥ ϵ_{l−1}/2. A unit vector of 𝒱 is Σγ_kw_k with |γ_k| ≤ 1/h_k ≤ 4/ϵ_{l−1}=4ϵ_l^{−1/M}. If ω_k ∈ 𝔳(g^k) is the unit vector with the projection w_k, then |w_k−ω_k| ≤ ϵ_l, and this gives |T_𝒱ω| ≤ Cϵ_l^{1−1/M} in (b) and |β_𝒱(ω,ω̄)| ≤ Cϵ_l^{1−2/M} in (c), both ≤ ϵ°. ∎

This is a different list and a different linear algebra step, with the same conclusion and smaller losses (ϵ_l^{−1/M} instead of ϵ_l^{−l/M}).

**4.3 The step that I find most critical: Lemma 1.5(b), without Łojasiewicz's inequality.** (Here the invariance under finitely many group elements, with errors, becomes invariance under a Lie algebra; Proposition 4.3 and everything after it rests on this.) *Claim: ι(B′,𝒱) ≤ Cν^{−C}ϵ^{1/2}, C=C(d).* Call X ∈ 𝔤, |X| ≤ Cν^{−C}, *good*, if dist([X,ω],𝒱) ≤ Cν^{−C}ϵ for all unit vectors ω ∈ 𝒱. Combinations of good elements with coefficients ≤ Cν^{−C} are good, and so are brackets of good elements (Jacobi identity).

*Step 1: X=𝐯(P)∧𝐯(Q) is good for every pair (P,Q)=(P_k,Q_k).* Let S=Ad(g_k), t=t_k, N={𝐯(P),𝐯(Q)}^⊥, τ=|P−Q|². S preserves 𝐯(P)∧N, RX⊕Λ²N, 𝐯(Q)∧N and acts there as t^{−1}, 1, t times an isometry of a definite form. So the characteristic polynomials χ₋,χ₀,χ₊ of these parts are real, their roots have the absolute values t^{−1},1,t, and as t ≤ ½, two roots of different polynomials have distance ≥ ½. So the resultants are ≥ c(d), and by the Chinese remainder theorem the projections to the three parts are Π_•=q_•(S) with real polynomials q_• of degree <dim 𝔤 and coefficients ≤ Cν^{−C}. As S maps 𝒱 into 𝒱 up to ϵ and ‖S‖ ≤ Cν^{−C}, S^kω, hence Π_•ω, has distance ≤ Cν^{−C}ϵ from 𝒱. Finally [X,ω]=τ(Π₋ω−Π₊ω).

*Step 2.* Let j≠k, a=𝐯(P_j), b=𝐯(Q_j), c=𝐯(P_k), e=𝐯(Q_k), and use the notation of the proof of Lemma 1.2(a). All c_i,e_i are in [cν²,Cν^{−2}]. X=a∧b and c∧e are good. Applying ad X once and twice to c∧e we see that a∧w₁, b∧w₂ and A=c′∧e′ are good. From 𝔅(c,c)=𝔅(e,e)=0 one computes −𝔅(w₁,w₁)=2c₁e₁𝔅(c,e)=2c₁e₁|P_k−Q_k|² ≥ cν⁶. Let u=Aw₁. Then [A,a∧w₁]=a∧u is good. Let ‖·‖ be the norm of −𝔅 on N, which differs from |·| by factors ≤ Cν^{−C}, and let ‖A‖ be the area of the parallelogram of c′,e′ for this norm. In the plane span(c′,e′) the map A is ‖A‖ times a rotation by a right angle; so u ⊥ w₁ and ‖u‖=‖A‖‖w₁‖.

*Step 3: dist([a∧c,ω],𝒱) ≤ Cν^{−C}ϵ^{1/2}.* We have a∧c=c₂a∧b+a∧c′. If ‖A‖ ≥ ϵ^{1/2}, then c′=αw₁+βu with |α| ≤ Cν^{−C}, |β| ≤ ‖c′‖/‖u‖ ≤ Cν^{−C}ϵ^{−1/2}, and the error for a∧c′ is ≤ Cν^{−C}(1+ϵ^{−1/2})ϵ. If ‖A‖<ϵ^{1/2}, then c′∧w₁=c₁A shows that c′ has distance ≤ Cν^{−C}ϵ^{1/2} from Rw₁, and a∧w₁ is good. As |𝐯(P₁)∧⋯∧𝐯(P_{p+2})| ≥ ν, every unit vector of Λ²B′ is a combination of the 𝐯(P_j)∧𝐯(P_k) with coefficients ≤ Cν^{−C}. ∎

The case distinction in Step 3 is the quantitative form of the case distinction "c′,e′ linearly dependent or not" in Lemma 1.2(a); the points may come arbitrarily close to a common circle without any loss except the exponent ½.

**4.4 Lemma 1.5(a), by averaging.** *Claim: there is a B-invariant 𝒱̂ of the same dimension with 𝒱̂=𝒱 up to Cν^{−C}ι(B,𝒱), if this number is <1.* Let f₀ ∈ B, 𝔅(f₀,f₀)=1, |f₀| ≤ ν^{−1/2}, and extend f₀ by bases of B∩f₀^⊥ and of B^⊥ to a basis (f_i) of V with 𝔅=diag(1,−1,…,−1). The Euclidean norm for which (f_i) is orthonormal is |x|\_\*²=2𝔅(x,f₀)²−𝔅(x,x); it differs from |x| by factors ≤ Cν^{−1/2} in both directions, because the Gram matrices satisfy G_\*^{−1}=G_𝔅^{−1}G_\*G_𝔅^{−1}. So ι and the distances change only by factors ≤ Cν^{−C}, and it is enough to work with |·|\_\*; then B is one fixed space for every d and p. The maps ad(f_i∧f_j), f_i,f_j ∈ B, are symmetric (i=0) or skew (i,j ≥ 1). So the associative algebra 𝒜 with 1 that they generate is closed under transposition, and it is spanned by the compact group U of its orthogonal elements (a symmetric element is a combination of the elements 2Π−1 ∈ U, Π a spectral projection, and a skew element K is the derivative of e^{tK} ∈ U at t=0). Every u ∈ U is a combination, with coefficients ≤ C(d), of boundedly many products of the ad(f_i∧f_j). Let P be the projection to 𝒱 and ι the defect. Then ‖(1−P)uP‖ ≤ Cι for u ∈ U, also for u^{−1}=u^T, so ‖uPu^{−1}−P‖ ≤ Cι. Q=∫_UuPu^{−1}du commutes with 𝒜, and ‖Q−P‖ ≤ Cι. If Cι<¼, the sum 𝒱̂ of the eigenspaces of Q for eigenvalues >½ is B-invariant, has the dimension of 𝒱, and has distance ≤ Cι from it. ∎

So (a) holds with N=1 and (b) with N=2. The text does not need this; it only confirms the two statements independently of the semialgebraic argument.

## 5. Attempts to break the statements, and tests

*Exact rational arithmetic (own library), random rational subspaces, points and Möbius maps, all tests passed:*
- formulas for κ, for the action and the bracket, (1.1), (1.2): 30 of 30 each, d=5,6,7,8,10;
- Lemma 1.1: (1.3) for cyclic modules 36/36 and for modules with two generators 33/33 (dim B=4,5,6,8); (b) 96/96, case of equality 65/65; (c) 48/48; (d) 96/96. For dim B=3 the vector X+(∗X)∧e generates a module of dimension 3 which is not of the form (1.3); so dim B ≥ 4 is necessary, as the text says;
- Lemma 1.2(a): generic points, four points on a circle, (c₁,e₁)∥(c₂,e₂): 60/60 each; a=c: dimension 2 in 60/60. (b): 108/108; the numbers a equal 114/114, the spaces E equal 42/42;
- Lemma 1.3: 160/160, with rotations −1, of order 3, products of reflections, and of infinite order;
- Lemma 1.4: rank bounds of 4.1 for d ≤ 3p+1: 72/72; the counterexamples for d ≥ 3p+2; the example in 3(e) for p=1,2,3;
- the identities of 4.3, and the short proof of Lemma 1.2(a) in the optional remark (i): 180/180.

*Floating point or high precision (evidence, not proof):*
- Minimisation over SO(1,d+1) of the squared defect in Lemma 1.4: the smallest value found is 1.00 for (a) and 4.00 for (c), if (d,p)=(4,1),(7,2), and 0 (about 10^{−15}) for both, if (d,p)=(5,1),(8,2). For (b), with |𝔅|=1 on B×E₁ and the group element bounded by R=6, 12, 24, it is about 2/R² for (4,1),(7,2), and 0 for (5,1),(8,2). This agrees with the lemma and with the example in 3(e).
- Lemma 1.5(a), linearised, d=5,6,7, p=2, five types: the kernel has the dimension of the family (1.3) in 15 of 15 cases, and the smallest non-zero singular value decreases at most like n(B) down to n(B)=2·10^{−4}. The averaging proof 4.4: dist(𝒱,𝒱̂)/ι ≤ 1.4 in 651 random cases, d=5,6,7.
- Lemma 1.5(b): Step 1 of 4.3 with t=0.5, 0.1, 0.01, ϵ=10^{−4},10^{−6},10^{−8}, rotations random, of order 2 and 3, identity: error/ϵ ≤ 6.1. Step 3 for quadruples at the distance h=10^{−1},…,10^{−7}, 0 from a circle: error/ϵ^{1/2} stays bounded.
- Lemma 2.1: 1620 exact experiments in finite models (subspaces of F₂³, F₃³, F₂⁴): the exceptional mass is always ≤ Σ#𝓛_lθ_{l−1} ≤ Σθ_l²; one metric model with D₀=2 and the true widths. (4.2 is a proof; the experiments concern the construction in the text.)
- 2.2: ‖Ad(h)‖λ_h (Frobenius norm) stays between 4.4 and 5.4 for λ_h=10^{−2},…,10^{−16} (finding 1). Lemma 2.2: 40 pairs with λ about 10^{−20}, ϑ=10^{−2}.

## 6. Sections 3 to 8 (read once)

I followed every use of Lemmas 1.1–2.2 in 3.4, 3.6, 3.7, 4.1–4.3, Sections 5, 6, 7 and 8.2, and found no error. In particular: Lemma 1.5 is applied only with n(B) ≥ ϱ^{Qσ} and errors that are powers ϱ^{c(d)b} with σ ≪ b, so η<1; Lemma 2.1(b) is applied for each value of the other parameters, and the number of values times the exceptional mass stays small; Lemma 2.2 is applied with 4c_♯ in the place of c, and σ is large enough for r^s ≤ ϱ^{4C₁c_♯}; the comparisons over long words use only r^aAd(h), or L_x with (1.2), and not (2.1). 8.2 says correctly where d ≤ 3p+1 and p ≥ 2 are used. This is a reading for consistency with Sections 1 and 2, not an audit of Sections 3 to 8.

## 7. Limits

- [D3], [X], [C] are taken as given. I looked up the places that Sections 1 and 2 quote ([D3, 1.2, 4.2], [X, 1.1, 3.2], [C, Lemma 1]); apart from finding 4 they are quoted correctly, and their hypotheses are satisfied.
- Standard facts used without proof: complete reducibility, Tarski–Seidenberg, Puiseux expansion of semialgebraic functions of one variable.
- I have not seen the author's own test program; my tests are independent of it.
- The test programs and their outputs are in the folder `checks/gap-above-obstruction-1`.
