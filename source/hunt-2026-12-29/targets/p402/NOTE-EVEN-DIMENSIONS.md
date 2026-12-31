*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents audited complementary parts of the first version in a hostile way: `AUDIT-A-EVEN-DIMENSIONS.md` (Sections 1 to 3) and `AUDIT-B-EVEN-DIMENSIONS.md` (Sections 4 to 8 and 0). Both reports say "valid with minor fixes": no gap was found. One sentence in the proof of Proposition 4 and a superfluous hypothesis in (5.7) were corrected; the other fixes concern wording, a convention about constants, and credit. They are made in this version. There is no independent second proof. The text is unrefereed, and no human has checked it. sha256 of the audited version: 3fb1fb5d6cd7ea465c341e0d79efffbc9d8a5c81ec06525a125f5b8a918fc842.*

# The uncertainty principle for limit sets: when can the gain depend only on δ? The answer in every dimension

30 December 2026. This text uses [U] = `NOTE-ODD-DIMENSIONS.md` (sha256 of its original eefa6614…), ALLDIM = `NOTE-EVERY-DIMENSION.md` (sha256 of its original 47630851…) and P402 = `NOTE.md` (sha256 of its original 954a6585…), all in this folder. What is taken from them is listed in §1.

## 0. Results

**Notation** (as in [U, §0]). For a compact set Λ ⊂ S^d let β_d^*(Λ) be the best exponent in the fractal uncertainty principle (FUP) of Dyatlov and Zahl (arXiv:1504.06589v3, Definition 1.1). For a non-elementary convex cocompact Γ ⊂ Isom(H^{d+1}) with limit set Λ_Γ and critical exponent δ_Γ put

 e(Γ)=β_d^*(Λ_Γ)−(d/2−δ_Γ) ≥ 0.

This is the improvement over the volume bound. Γ is *normalised* if Λ_Γ≠S^d and ∞∈S^d∖Λ_Γ has trivial stabiliser. Every non-elementary convex cocompact Γ with Λ_Γ≠S^d is conjugate to a normalised group, and e(Γ) is invariant under conjugation ([U, §7]). Orientation reversing elements and torsion are allowed. For torsion-free Γ with δ_Γ ≤ d/2 let i(Γ) ≥ e(Γ) be the improvement of the essential spectral gap over d/2−δ_Γ ([U, §0]).

**Theorem E.** *Let d ≥ 4 be even and η∈(0,1]. There is ε=ε(d,η)∈(0,½] such that every normalised Γ ⊂ Isom(H^{d+1}) with δ_Γ ≥ d/2−1+η satisfies the FUP with exponent d/2−δ_Γ+ε. In other words, e(Γ) ≥ ε(d,η).*

No Zariski density is assumed; Λ_Γ may contain round spheres or be contained in one. In [U] this was proved for odd d ≥ 3 and δ_Γ ≥ (d−1)/2+η. Together with earlier results we obtain the complete answer for the uncertainty principle.

**Corollary 1 (dichotomy in every dimension).** *Let d ≥ 1 and 0<δ<d, and let e_\*(d,δ) be the infimum of e(Γ) over all normalised Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ (inf∅=+∞). Then*

 e_*(d,δ)>0 *if and only if* δ>⌊(d−1)/2⌋.

*Moreover, for every η>0 the infimum of e_\*(d,δ) over ⌊(d−1)/2⌋+η ≤ δ<d is positive.*

The parts of this statement are due to: Bourgain–Dyatlov, arXiv:1704.02909v2 (d=1); P402, Theorem 6 (d=2); [U], Theorem U (odd d ≥ 3); Theorem E (even d ≥ 4); ALLDIM, Theorem D(b) (e_*(d,δ)=0 for d ≥ 3, δ ≤ ⌊(d−1)/2⌋).

**Corollary 2 (spectral gap).** *Let d ≥ 1.*
 (a) *For every η>0 there is ε(d,η)>0 such that i(Γ) ≥ ε(d,η) for all torsion-free non-elementary convex cocompact Γ ⊂ Isom(H^{d+1}) with ⌊(d−1)/2⌋+η ≤ δ_Γ ≤ d/2.*
 (b) *There is ε(d)>0 such that for every torsion-free non-elementary convex cocompact Γ ⊂ Isom(H^{d+1}) with δ_Γ ≤ d/2+ε(d) and every ε₁>0 the resolvent of Γ\H^{d+1} has only finitely many poles in {Im λ>−ε(d)+ε₁}.*

(For d=1 this follows from Bourgain–Dyatlov, for d=2 from P402, for odd d ≥ 3 it is [U, Corollary 1]. New are the even d ≥ 4; for (b) see also Peng–Wu in §8.)

**Corollary 3 (families with degenerating gap).** *Let d ≥ 3, 0<δ ≤ d/2, and let Γ_n ⊂ Isom(H^{d+1}) be torsion-free, non-elementary convex cocompact groups with δ_{Γ_n}=δ and i(Γ_n)→0. Let p_n be the smallest dimension of a round sphere that contains Λ_{Γ_n}. Then δ ≤ ⌊(p_n−1)/2⌋ for all large n. In particular δ ≤ ⌊(d−1)/2⌋.*

So for the gap the question whether the improvement can be bounded below by a positive function of δ and d remains open exactly for 0<δ ≤ ⌊(d−1)/2⌋, d ≥ 3. (This was the state when this text was written; for the cases that were settled later see §7.)

**Why even dimensions need another proof.** Let d=2p. As in [U], differences of images under independent conformal matrices increase the dimension of a measure up to p−ε′. This can be done for both measures in the bilinear estimate, but the final estimate needs a total dimension >d=2p, and 2(p−ε′) just fails. If the dimension of one of the measures could be increased beyond p, the proof would be complete. We show that it can fail to increase only if the *original* measure gives a mass ≥ M^{-ω} to the neighbourhood of an affine p-plane (Proposition 1). For the measures that come from Λ_Γ this means that Λ_Γ has a large part near one of a few p-spheres. For pairs of p-planes V,W, a Cauchy–Schwarz argument shows that there is a gain unless ⟨v,X₁⋯X_kw⟩ is very small for v∈V, w∈W and a large proportion of the matrices X₁⋯X_k (Proposition 4). For the group this means: for many g∈Γ the orthogonal part O_g of g maps the tangent space at q_g of one p-sphere to the *normal* space at p_g of another one. In §4 we show that this is impossible. If one follows the word g from the left to the right, then at each time there is a p-sphere to which the condition is related, either by tangent or by normal spaces; at the left end the relation is of one kind, at the right end of the other kind, and it cannot change on the way. For p=1 (d=2) the argument would have to be modified, because on a circle all fields of lines that make a constant angle with it have the same property; there P402 used another argument.

## 1. Tools

**Conventions.** M_d is the space of real d×d matrices with the operator norm ‖·‖; CO(d)={tO: t>0, O∈O(d)}, ‖tO‖=t. E^{(σ)} is the closed σ-neighbourhood of E. Gr(m,n) is the set of the m-dimensional linear subspaces of R^n; P_A is the orthogonal projection to A, and d(A,B)=‖P_A−P_B‖ for A,B∈Gr(m,n). C ≥ 1 and c>0 are constants that may depend on Γ, on the cut-off function χ and on numbers which have been fixed (such as k), and that change from line to line. *Exponents never depend on Γ.*

**1.1 Quoted results.** Let Γ be normalised, δ=δ_Γ, μ the Patterson–Sullivan measure on Λ=Λ_Γ ⊂ R^d.

(T1) *Coding* (ALLDIM, §2, quoted in [U, (Q1)(a)–(c)]). For γ∈Γ∖{1} let p_γ=γ(∞), q_γ=γ^{-1}(∞); then γ(x)=p_γ+λ_γO_γJ(x−q_γ) with λ_γ>0, O_γ∈O(d), J(v)=v/|v|². There is C₁=C₁(Γ) with the following properties.
- For K ≥ 1, x∈R^d, 0<r ≤ ρ ≤ 1: #{γ≠1: r/K ≤ λ_γ ≤ Kr, |p_γ−x| ≤ ρ} ≤ C(K)(ρ/r)^δ, and the same with q_γ. For suitable C′=C′(K) the balls B(p_γ,C′r) of all γ≠1 with r/K ≤ λ_γ ≤ Kr have bounded overlap and μ-mass ≥ cr^δ; the same for the q_γ.
- For small r there are a finite set S_r ⊂ Γ∖{1} with #S_r ≤ C₁r^{-δ}, λ_a∈[r/C₁,C₁r] for a∈S_r, and functions ψ_a:Λ→[0,1], w_a:Λ→[0,C₁r^δ] (a∈S_r) with Σ_aψ_a=1; ψ_a(x)≠0 ⇒ |x−p_a| ≤ C₁r; w_a(z)≠0 ⇒ |z−q_a| ≥ 1/C₁.
- Let k ≥ 1, 0<s ≤ τ small. For A=(a₀,…,a_k)∈S_s×S_τ^k, B=(b₁,…,b_k)∈S_τ^k put E_{AB}=a₀b₁a₁b₂a₂⋯b_ka_k. There are weights W_{AB}:Λ→[0,∞) with ∫Fψ_{a₀}dμ=Σ_{a₁,…,a_k}Σ_B∫F(E_{AB}z)W_{AB}(z)dμ(z) for F ≥ 0; W_{AB}(z)≠0 ⇒ w_{a_k}(z)≠0.
- There are numbers ω_{a,a′}(b) ≥ 0 (a∈S_r, r∈{s,τ}; a′,b∈S_τ) such that with W̃_{AB}=∏_{j=1}^kω_{a_{j−1},a_j}(b_j): |W_{AB}(z)−W̃_{AB}w_{a_k}(z)| ≤ Cτs^δτ^{2kδ}; and θ_{a,a′}({b})=ω_{a,a′}(b)/(C₁³r^δ) defines a measure on S_τ of total mass |θ_{a,a′}| ≤ 1. If ω_{a,a′}(b)≠0, then |p_b−q_a|,|q_b−p_{a′}| ≥ c.
- Z(b;y,x)=τ^{-1}λ_bJ′(p_b−y)O_bJ′(x−q_b)∈CO(d), Z_j(b)=Z(b;q_{a_{j−1}},p_{a_j}), σ_A=τ^k∏_{j=0}^kλ_{a_j} ≍ sτ^{2k}, m(z)=J(z−q_{a_k}). If W̃_{AB}≠0 and w_{a_k}(z)≠0≠w_{a_k}(z′), then |E_{AB}z−E_{AB}z′−σ_AO_{a₀}Z₁(b₁)O_{a₁}⋯O_{a_{k−1}}Z_k(b_k)O_{a_k}(m(z)−m(z′))| ≤ Cτσ_A|z−z′|.
- μ is conformal of dimension δ: ∫Fdμ=∫F(γz)|γ′(z)|^δdμ(z) for γ∈Γ.

(T2) *Reduction.* By Step 2 of ALLDIM, §9.1, the FUP with exponent d/2−δ+ε follows from

(1.1) ‖B‖_{L²(μ₂)→L²(μ₁)} ≤ CT^{-ε}, Bf(x)=∫|x−y|^{iT}χ(x,y)f(y)dμ₂(y), μ_i=μ(·−v_i),

for every χ∈C_c^∞(R^d×R^d) that vanishes near the diagonal, with C independent of v₁,v₂. There T=2/h, and the translations that occur are v₁+w′,v₂+w with |v_i| ≤ C₁h^ρ, |w|,|w′|<2h, where ρ<1 is fixed and may be taken ≥ 3/4. So *it suffices to prove (1.1) for T ≥ T₀ and |v₁|,|v₂| ≤ T^{-1/2}.*

(T3) cr^δ ≤ μ(B(x,r)) for x∈Λ, and μ(B(x,r)) ≤ Cr^δ for all x∈R^d, 0<r ≤ 1.

(T4) [U, Lemma 2.1] For x∈R^d let 𝐯(x)=(x,|x|²,1)∈R^{d+2} and 𝔅((x,s,t),(x′,s′,t′))=st′+s′t−2⟨x,x′⟩, so 𝔅(𝐯(x),𝐯(y))=|x−y|². *Let p=⌈d/2⌉ and δ ≥ p−1+η, η∈(0,1]. For every linear subspace S₁ ⊂ R^{d+2} with dim S₁ ≤ p+1 and ϵ∈(0,1]: μ{x: dist(𝐯(x),S₁) ≤ ϵ} ≤ Cϵ^{η/8}.*

(T5) [U, Proposition 2.3] *Let p=⌈d/2⌉ and δ ≥ p−1+η. There is κ₁=κ₁(d,η)∈(0,1) such that for ε_b∈(0,1), 0<s ≤ τ ≤ τ₀(Γ,ε_b), M=τ^{-1/4}, r∈{s,τ}, a∈S_r all but CM^{-ε_bκ₁}τ^{-δ} of the elements a′∈S_τ have the property* θ_{a,a′}{b∈S_τ: | ‖Z(b;q_a,p_{a′})‖−t | ≤ ρ} ≤ ρ^{κ₁} *for all t∈R, ρ∈[M^{-1},M^{-ε_b}].*

(T6) [U, Proposition 3.1] *Let κ,ε₀∈(0,1). There are s∈N, ε₄∈(0,1), depending only on d,κ,ε₀, such that for C₀ ≥ 1 and 0<ϱ ≤ ϱ₀(C₀): if θ is a probability measure on {g∈CO(d): C₀^{-1} ≤ ‖g‖ ≤ C₀} with θ{|‖g‖−t| ≤ ρ} ≤ ϱ^{-ε₄}ρ^κ for t∈R, ρ∈[ϱ,1], and θ(𝒢) ≥ ϱ^{ε₄} for a Borel set 𝒢, then every tI, 0 ≤ t ≤ ϱ^{ε₀}, is within ϱ of a sum of at most s terms ±h, where each h is a product of at most s matrices (g^{-1}g′)^{±1}, g,g′∈𝒢.*

(T7) The theorem of Balog–Szemerédi–Gowers [U, (Q4)], the Plünnecke–Ruzsa inequality for covering numbers and Lemma 30 of W. He, arXiv:1611.09639v2 [U, (Q5)], and Ruzsa's triangle inequality N(X−Z)N(Y) ≤ CN(X−Y)N(Y−Z) for covering numbers.

**1.2 Group elements.** For v∈R^d∖0 let R_v=I−2vv^T/|v|²; then J′(v)=|v|^{-2}R_v. For γ∈Γ∖{1} we have γ′(x)=λ_γ|x−q_γ|^{-2}O_γR_{x−q_γ}, and p_{γ^{-1}}=q_γ, λ_{γ^{-1}}=λ_γ, O_{γ^{-1}}=O_γ^{-1}. All p_γ,q_γ and Λ lie in a fixed ball, and λ_γ ≤ C.

(1.2) *Let g₁,g₂,g₁g₂≠1 and e=p_{g₂}−q_{g₁}. Then e≠0 and*
 λ_{g₁g₂}=λ_{g₁}λ_{g₂}|e|^{-2}, O_{g₁g₂}=O_{g₁}R_eO_{g₂}, p_{g₁g₂}=g₁(p_{g₂}), q_{g₁g₂}=g₂^{-1}(q_{g₁}), |p_{g₁g₂}−p_{g₁}|=λ_{g₁}/|e|, |q_{g₁g₂}−q_{g₂}|=λ_{g₂}/|e|.

*Proof.* If e=0, then g₁g₂(∞)=∞, so g₁g₂=1. The formulas for p and q are clear, and p_{g₁g₂}−p_{g₁}=λ_{g₁}O_{g₁}J(e); similarly for q. Let |u|=1. As t→∞, t²γ′(tu)→λ_γO_γR_u for γ=g₂ and γ=g₁g₂, and (g₁g₂)′(tu)=g₁′(g₂(tu))g₂′(tu) with g₂(tu)→p_{g₂}. So λ_{g₁g₂}O_{g₁g₂}R_u=g₁′(p_{g₂})λ_{g₂}O_{g₂}R_u=λ_{g₁}|e|^{-2}O_{g₁}R_eλ_{g₂}O_{g₂}R_u. ∎

(1.3) *For γ∈Γ∖{1} there is γ̃∈GL(R^{d+2}), preserving 𝔅, with γ̃𝐯(x)=|γ′(x)|^{-1}𝐯(γx) for x≠q_γ and ‖γ̃‖,‖γ̃^{-1}‖ ≤ C/λ_γ.*

*Proof.* The maps x↦x+b, x↦λOx, x↦J(x) have this property with (x,s,t)↦(x+tb,s+2⟨x,b⟩+t|b|²,t), (Ox,λs,λ^{-1}t), (x,t,s), and γ is a composition of a translation, a similarity with factor λ_γ, J, and a translation, where the translations are bounded. ∎

**1.3 Planes and spheres.** For x∈R^d and a subspace U ⊂ R^d let D_xh=(h,2⟨x,h⟩,0) (the derivative of 𝐯 at x) and

 F(x,U)=R𝐯(x)+D_xU ⊂ R^{d+2}, dim F(x,U)=dim U+1.

We have 𝔅(D_xh,𝐯(x))=0, so F(x,U) ⊂ {ω: 𝔅(ω,𝐯(x))=0}=F(x,R^d). (If x≠y, the points z with 𝐯(z)∈F(x,U)+R𝐯(y) form the sphere through x and y with tangent space U at x.) The following identities are exact.

(1.4) γ̃F(x,U)=F(γx,O_γR_{x−q_γ}U) *for γ≠1, x≠q_γ.*
(1.5) F(y,R_{y−x}U) ⊂ F(x,U)+R𝐯(y) *for x≠y.*
(1.6) |z|²𝐯(x+J(z))=|z|²𝐯(x)+D_xz+𝐨, 𝐨=(0,1,0), *for z≠0.*
(1.7) R_{w−y}R_{w−x}=R_{y−x}R_{J(w−x)−J(y−x)} *for three different points x,y,w.*

*Proof.* (1.4): differentiate γ̃𝐯(x)=|γ′(x)|^{-1}𝐯(γx): γ̃D_xh=|γ′(x)|^{-1}D_{γx}(γ′(x)h)+(a multiple of 𝐯(γx)). (1.5): with e=y−x and c=2⟨h,e⟩/|e|² one has D_yR_eh=D_xh−c(𝐯(y)−𝐯(x)). Indeed the first components are h−ce on both sides, and the second ones are 2⟨y,h⟩−2c⟨y,e⟩ and 2⟨x,h⟩−c⟨x+y,e⟩; their difference is 2⟨e,h⟩−c|e|²=0. (1.6) is |x+J(z)|²=|x|²+2⟨x,z⟩|z|^{-2}+|z|^{-2}. (1.7): Let φ be a conformal map with |φ(w)−φ(y)|²=|φ′(w)||φ′(y)||w−y|² (a Möbius map) and φ̂=φ′/|φ′|. The mixed derivative ∂_w∂_y of log|w−y|² is −2|w−y|^{-2}R_{w−y}. Differentiating the logarithm of the identity for φ we get φ̂(w)^TR_{φ(w)−φ(y)}φ̂(y)=R_{w−y}. For φ=J(·−x), φ̂(w)=R_{w−x}, this is R_{w−x}R_{J(w−x)−J(y−x)}R_{y−x}=R_{w−y}. So R_{w−x}R_{w−y}=R_{J(w−x)−J(y−x)}R_{y−x}; take the transposed matrices. ∎

**1.4 Linear algebra.** For subspaces A,B of a Euclidean space we write A ⊂^ϵ B if dist(a,B) ≤ ϵ|a| for all a∈A.

(L1) If dim A=dim B and A ⊂^ϵ B, then d(A,B)=‖P_{B^⊥}P_A‖ ≤ ϵ (if ϵ<1), so also B ⊂^ϵ A. If dim A>dim B, then A ⊂^ϵ B implies ϵ ≥ 1. If A ⊂^ϵ B and B ⊂^{ϵ′} B′, ϵ ≤ 1, then A ⊂^{ϵ+2ϵ′} B′. If g is invertible and A ⊂^ϵ B, then gA ⊂^{ϵ₁} gB with ϵ₁=‖g‖‖g^{-1}‖ϵ.

(L2) *Let dim S=dim S′, d(S,S′) ≥ ϵ₁>0. There is a subspace S₁ ⊂ S with dim S₁=dim S−1 such that dist(x,S),dist(x,S′) ≤ ϵ₂ implies dist(x,S₁) ≤ 3ϵ₂/ϵ₁.* Proof: let T=P_{S′^⊥}|\_S, σ=‖T‖=d(S,S′), α∈S and β unit vectors with Tα=σβ, T^Tβ=σα, S₁=S∩α^⊥. Write x=l+r, l∈S, |r| ≤ ϵ₂. Then σ|⟨l,α⟩|=|⟨Tl,β⟩| ≤ |P_{S′^⊥}l| ≤ 2ϵ₂. ∎

(L3) *Let F be a subspace, x∉F, dist(y,F) ≥ c₁>0 and dist(y,F+Rx) ≤ ϵ<c₁. Then d(F+Rx,F+Ry) ≤ ϵ/c₁.* Proof: for a unit vector z=f+ty∈F+Ry we have |t|dist(y,F)=dist(z,F) ≤ 1, so dist(z,F+Rx) ≤ |t|ϵ ≤ ϵ/c₁; use (L1). ∎

(L4) For x,y,x′ in a fixed ball: dist(𝐯(y),F(x,U)) ≥ c|x−y|², because |x−y|²=𝔅(𝐯(y)−f,𝐯(x)) for f∈F(x,U). If dim U=dim U′, then d(F(x,U),F(x′,U′)) ≤ C(|x−x′|+d(U,U′)) and d(U,U′) ≤ C(|x−x′|+d(F(x,U),F(x′,U′))) (for the second bound: if h∈U, |h|=1, and |D_xh−t𝐯(x′)−D_{x′}h′| ≤ ϵ, then the last coordinate gives |t| ≤ ϵ, and the first d coordinates give |h−h′| ≤ Cϵ).

(L5) *There is c₀=c₀(d,R)>0 such that for |x| ≤ R, a subspace U ⊂ R^d and a subspace S ⊂ R^{d+2} with dim S ≤ d the relations F(x,U) ⊂^ϵ S and F(x,U^⊥) ⊂^ϵ S imply ϵ ≥ c₀.* Proof: write z∈F(x,R^d) as z=(t𝐯(x)+D_xh₁)+D_xh₂, h₁∈U, h₂∈U^⊥. The last coordinate of z is t, so |t| ≤ |z| and |h₁|,|h₂| ≤ C|z|. Hence F(x,R^d) ⊂^{Cϵ} S, and dim F(x,R^d)=d+1>dim S; use (L1). ∎

## 2. Growth, or a heavy plane

Let 0<ϱ<1, □_m=m+[0,ϱ)^d for m∈ϱZ^d, N(E) the smallest number of balls of radius ϱ that cover E ⊂ R^d, and Q(ν)=Σ_mν(□_m)² for a finite measure ν on R^d. Comparing cubes and balls we have

(2.1) c∫ν(B(x,ϱ))dν(x) ≤ Q(ν) ≤ C∫ν(B(x,ϱ))dν(x), ∫ν(B(x,Rϱ))dν(x) ≤ CR^dQ(ν) for R ≥ 1.

For g∈M_d with ‖g‖,‖g^{-1}‖ ≤ C₀, probability measures ν,ν″, a family ν_ω and a probability measure P(dω)

(2.2) Q(gν) ≤ CQ(ν), Q(∫ν_ωdP(ω)) ≤ ∫Q(ν_ω)dP(ω), Q(ν∗ν″) ≤ CQ(ν).

gν is the image of ν, ν̌ the image under x↦−x. An *affine p-plane* is a set ξ+V, V∈Gr(p,d).

**Proposition 1.** *Let 1 ≤ p<d be integers, η∈(0,1], κ∈(0,1), ε∈(0,½]. There are k₁∈N and ε₅∈(0,1), depending only on d,p,η,κ,ε, and for every C₀ ≥ 1 there is ϱ₀>0 with the following property for 0<ϱ ≤ ϱ₀. Let θ₁,…,θ_{k₁} be probability measures on {g∈CO(d): C₀^{-1} ≤ ‖g‖ ≤ C₀} and ν₀ a probability measure on B(0,C₀) with*

(2.3) θ_j{g: |‖g‖−t| ≤ ρ} ≤ ϱ^{-ε₅}ρ^κ, ν₀(B(ξ,r)) ≤ ϱ^{-ε₅}r^{p−1+η} *for t∈R, ξ∈R^d, ρ,r∈[ϱ,1].*

*Let ν_j be the law of gξ−g′ξ′, where ξ,ξ′,g,g′ are independent, ξ,ξ′ with law ν_{j−1}, g,g′ with law θ_j.*
 (a) *Q(ν_j) ≤ ϱ^{p−ε} for some j∈{0,…,k₁}.*
 (b) *If ν₀(E^{(ϱ^{1−ε})})<ϱ^ε for every affine p-plane E, then Q(ν_j) ≤ ϱ^{p+ε/8} for some j∈{0,…,k₁}.*

*Proof.* The proof extends that of [U, Proposition 4.1]; we give all steps. Put ε₀=c₆=ε/(8p), and let s,ε₄ be the numbers of (T6) for κ,ε₀. Let ε₃>0 be small, depending on d,p,η,κ,ε; the conditions are imposed at the places marked (*). Put k₁=⌈(p+2)/ε₃⌉ and ε₅=min(ε₄,c₆η/2). We write A ⪅ B if A ≤ ϱ^{-Cε₃}B for all small ϱ, where C depends only on d,p,η,κ,ε, *not on ε₃*; "small ϱ" may depend on everything including C₀, so constants are absorbed. A ≈ B means A ⪅ B ⪅ A.

Suppose that Q(ν_j)>ϱ^{p+ε/8} for *all* 0 ≤ j ≤ k₁. We show that then (a) holds, and that ν₀(E^{(ϱ^{1−ε})}) ≥ ϱ^ε for some affine p-plane E. This proves the proposition: if Q(ν_j) ≤ ϱ^{p+ε/8} for some j, both conclusions are clear.

There is j∈{1,…,k₁} with Q(ν_j) ≥ ϱ^{ε₃}Q(ν_{j−1}), for otherwise Q(ν_{k₁})<ϱ^{ε₃k₁} ≤ ϱ^{p+2}. Fix it, write ν=ν_{j−1}, θ=θ_j, ν′=∫gν dθ(g), so that ν_j=ν′∗ν̌′, and q=Q(ν′). By (2.2), q ≤ CQ(ν) ≤ Cϱ^{-ε₃}Q(ν_j) ≤ C²ϱ^{-ε₃}q. Hence

(2.4) Q(ν) ≈ Q(ν_j) ≈ q, q ⪆ ϱ^{p+ε/8}.

By induction ν and ν′ are supported in a ball of radius C and have mass ≤ Cϱ^{-ε₅}r^{p−1+η} on balls of radius r∈[ϱ,1], C depending on C₀,k₁.

**Step 1: a structured set.** Let f(m)=ν′(□_m), f^-(m)=f(−m), so Σf=1, Σf²=q. If x∈□_a, y∈□_b, x−y∈□_m, then a−b−m∈{−ϱ,0,ϱ}^d. So Q(ν_j) ≤ C‖f∗f^-‖₂², and ‖f∗f^-‖₂² ≥ K₀^{-1}q with K₀=Cϱ^{-ε₃}. Write f=f₁+f₂+f₃, where f₁ is the part with f ≤ q/(100K₀) and f₃ the part with f ≥ 100K₀q. Then ‖f₁‖₂² ≤ q/(100K₀), ‖f₃‖₁ ≤ 1/(100K₀), and by Young's inequality ‖f∗f^-‖₂ ≤ ‖f₂∗f₂^-‖₂+2‖f₁‖₂+2‖f₃‖₁‖f‖₂; so ‖f₂∗f₂^-‖₂ ≥ ½K₀^{-1/2}q^{1/2}. The values of f₂ lie in ≤ C log(1/ϱ) dyadic intervals. So there are two level sets A_i={2^iq ≤ f<2^{i+1}q}, A_{i′} with 2^i,2^{i′}∈[K₀^{-2},K₀²] and ‖1_{A_i}∗1_{−A_{i′}}‖₂² ⪆ q^{-3}. Since |A_i|,|A_{i′}| ⪅ q^{-1} and ‖1_A∗1_B‖₂² ≤ |A||B|min(|A|,|B|), also |A_i|,|A_{i′}| ≈ q^{-1}. By the theorem of Balog, Szemerédi and Gowers there are A′ ⊂ A_i, B′ ⊂ −A_{i′} with |A′|,|B′| ≈ q^{-1}, |A′+B′| ⪅ q^{-1}. By Ruzsa's triangle inequality |A′−A′||B′| ≤ |A′+B′|², so |A′−A′| ⪅ |A′|, and |A′+A′| ⪅ |A′| by the Plünnecke–Ruzsa inequality. For 𝖠′=∪_{m∈A′}□_m we have

(2.5) N(𝖠′) ≈ q^{-1}, N(𝖠′±𝖠′) ⪅ N(𝖠′), ν′(□_m) ⪆ q (m∈A′), ν′(𝖠′) ≈ 1,

and N(𝖠′∩B(x,r))q ⪅ ν′(B(x,Cr)), so N(𝖠′∩B(x,r)) ⪅ ϱ^{-ε₅}r^{p−1+η}N(𝖠′) for ϱ ≤ r ≤ 1.

**Step 2: many matrices almost preserve one set.** Let u=ν′(𝖠′)=∫ν(g^{-1}𝖠′)dθ(g) ≈ 1. By the Cauchy–Schwarz inequality ∫∫ν(g^{-1}𝖠′∩g₀^{-1}𝖠′)dθ(g)dθ(g₀) ≥ u². So there is g₀ such that 𝒢₂={g: ν(g^{-1}𝖠′∩g₀^{-1}𝖠′) ≥ u²/2} has θ(𝒢₂) ≥ u²/2 ≈ 1. By (2.1) the set H of all x with ν(B(x,ϱ))>λ:=C′u^{-2}Q(ν) has ν(H) ≤ u²/4 if C′ is large, and λ ⪅ q. For g∈𝒢₂ the set (g^{-1}𝖠′∩g₀^{-1}𝖠′)∖H has ν-mass ≥ u²/4, and every ball of radius ϱ/2 that meets it has mass ≤ λ. So with 𝖠=g₀^{-1}𝖠′ we have N(g^{-1}𝖠′∩𝖠) ⪆ q^{-1} ≈ N(𝖠) for g∈𝒢₂. 𝖠 inherits from 𝖠′ the bounds N(𝖠±𝖠) ⪅ N(𝖠) and N(𝖠∩B(x,r)) ⪅ ϱ^{-ε₅}r^{p−1+η}N(𝖠). For g∈𝒢₂ put g̃=g^{-1}g₀, so g^{-1}𝖠′=g̃𝖠, and 𝖡=g̃𝖠∩𝖠. By Ruzsa's triangle inequality for covering numbers

 N(𝖠+g̃𝖠) ≤ CN(𝖠−𝖡)N(𝖡+g̃𝖠)/N(𝖡) ⪅ N(𝖠−𝖠)N(g̃(𝖠+𝖠))/N(𝖠) ⪅ N(𝖠).

**Step 3: scalars.** Let 𝓡 be the set of all f∈M_d with ‖f‖ ≤ C and N(𝖠+f𝖠) ⪅ N(𝖠). By [U, (Q5), Lemma 30], sums, differences and products of a bounded number of elements of 𝓡, inverses of elements of 𝓡 with bounded norm, and matrices within ϱ of such matrices satisfy a bound of the same form. Let ε₃ be so small (*) that θ(𝒢₂) ≥ ϱ^{ε₄} for small ϱ. By (2.3) and (T6) every tI, 0 ≤ t ≤ ϱ^{ε₀}, is within ϱ of a sum of ≤ s terms ±h, h a product of ≤ s matrices (g^{-1}g′)^{±1}, g,g′∈𝒢₂. As g^{-1}g′=g̃(g̃′)^{-1} and s depends only on d,κ,ε₀,

(2.6) N(𝖠+t𝖠) ⪅ N(𝖠) for all t∈[0,ϱ^{ε₀}].

**Step 4: a large part of a p-dimensional subspace.** Let 𝖠_ϱ be a maximal ϱ-separated subset of 𝖠, N₁=#𝖠_ϱ ≈ N(𝖠). Let t∈[0,ϱ^{ε₀}]. By (2.6) and the Cauchy–Schwarz inequality there are ⪆ N₁³ quadruples (a,a′,b,b′)∈𝖠_ϱ⁴ with |a+ta′−b−tb′| ≤ 2ϱ; for given a,a′,b′ there are ≤ C choices of b. So t(a′−b′)∈𝖠_ϱ−𝖠_ϱ+B(0,2ϱ) for ⪆ N₁² pairs (a′,b′). Integrating over t we find 𝒫 ⊂ 𝖠_ϱ² with #𝒫 ⪆ N₁² such that for (a′,b′)∈𝒫

 T(a′,b′)={t∈[0,ϱ^{ε₀}]: t(a′−b′)∈𝖠_ϱ−𝖠_ϱ+B̄(0,2ϱ)} *has Lebesgue measure* ⪆ ϱ^{ε₀}.

Let W ⊂ R^d be a subspace with dim W ≤ p−1. For fixed b′ the points a′∈𝖠_ϱ with dist(a′−b′,W) ≤ ϱ^{c₆} lie in ≤ Cϱ^{-c₆(p−1)} balls of radius ϱ^{c₆}, so their number is ⪅ ϱ^{c₆η−ε₅}N₁ ≤ ϱ^{c₆η/2}N₁. If ε₃ is small (\*), the number of all pairs (a′,b′)∈𝖠_ϱ² with dist(a′−b′,W) ≤ ϱ^{c₆} is therefore <#𝒫. So we find successively (a′\_i,b′\_i)∈𝒫, 1 ≤ i ≤ p, such that y_i=a′\_i−b′\_i has distance >ϱ^{c₆} from span(y₁,…,y_{i−1}). Let V=span(y₁,…,y_p)∈Gr(p,d) and

 Y={Σ_it_iy_i: t_i∈T(a′_i,b′_i)} ⊂ V∩(p𝖠−p𝖠+B(0,2pϱ)).

The map (t_i)↦Σt_iy_i, R^p→V, has the Jacobian |y₁∧⋯∧y_p| ≥ ϱ^{pc₆}. So the p-dimensional measure of Y is ⪆ ϱ^{p(c₆+ε₀)}=ϱ^{ε/4}, and

(2.7) N(Y) ⪆ ϱ^{-p+ε/4}, N(𝖠+Y) ⪅ N(𝖠),

the second relation by the Plünnecke–Ruzsa inequality. In particular q^{-1} ≈ N(𝖠) ⪆ ϱ^{-p+ε/4}, so Q(ν_j) ≈ q ⪅ ϱ^{p−ε/4}, and (a) follows if ε₃ is small (*).

**Step 5: a heavy plane.** (Ruzsa's covering argument.) Let F ⊂ 𝖠 be a maximal set such that the sets (f+Y)^{(ϱ)}, f∈F, are pairwise disjoint. They lie in (𝖠+Y)^{(ϱ)}, and the volume of X^{(ϱ)} is comparable with ϱ^dN(X); so by (2.7) and (2.4) #F ≤ CN(𝖠+Y)/N(Y) ⪅ q^{-1}ϱ^{p−ε/4} ⪅ ϱ^{-3ε/8}. For a∈𝖠 the set (a+Y)^{(ϱ)} meets some (f+Y)^{(ϱ)}, so a∈f+Y−Y+B(0,2ϱ) ⊂ (f+V)^{(2ϱ)}. Hence 𝖠′=g₀𝖠 is covered by the sets (g₀f+g₀V)^{(Cϱ)}, f∈F, and as ν′(𝖠′) ≈ 1, there is an affine p-plane E′ with ν′(E′^{(Cϱ)}) ⪆ ϱ^{3ε/8}.

This descends to ν₀ *without loss*: ν′ is the law of gξ, g∼θ_j, ξ∼ν_{j−1}; so for some g the affine p-plane g^{-1}E′ has ν_{j−1}((g^{-1}E′)^{(Cϱ)}) ≥ ν′(E′^{(Cϱ)}). If i ≥ 1, ν_i is the law of gξ−g′ξ′, ξ,ξ′∼ν_{i−1}; so for every affine p-plane E″ and σ>0 there are g,g′,ξ′ with ν_{i−1}((g^{-1}(E″+g′ξ′))^{(Cσ)}) ≥ ν_i(E″^{(σ)}). After at most k₁ steps we get an affine p-plane E with ν₀(E^{(C″ϱ)}) ⪆ ϱ^{3ε/8}, C″ depending on C₀,k₁. For small ε₃ (*) and small ϱ this gives ν₀(E^{(ϱ^{1−ε})}) ≥ ϱ^ε. ∎

## 3. The multilinear estimate for even d

In this section d=2p, p ≥ 1, η∈(0,1], κ∈(0,1), M ≥ 1, ϱ=1/M. We consider independent random matrices X₁,…,X_k∈CO(d) with C₀^{-1} ≤ ‖X_j‖ ≤ C₀ and probability measures ν,P on B(0,C₀), and the conditions

(3.1) P(|‖X_j‖−t| ≤ ρ) ≤ M^{ε₅}ρ^κ *for all t∈R, ρ∈[M^{-1},1],*
(3.2) ν(B(x,r)) ≤ M^{ε₅}r^{p−1+η} *for all x∈R^d, r∈[M^{-1},1]* (the same for P).

The statements below, and those of §2, are applied with C₀ replaced by a larger constant that depends only on C₀ and k. This changes only the lower bounds M₀ for M, which depend also on p, η, κ and, in Proposition 2, on ε.

Let 𝒥(ν;X₁,…,X_k;P)=∫∫|E e^{iM⟨ξ,X₁⋯X_ku⟩}|dν(ξ)dP(u)∈[0,1]. By transposition 𝒥(ν;X₁,…,X_k;P)=𝒥(P;X_k^T,…,X₁^T;ν).

**Lemma 1.** *Let ν^♭ be the law of X₁^Tξ and ν^{(1)} the law of X₁^Tξ−X₁′^Tξ′, where ξ,ξ′∼ν and X₁′ is a copy of X₁, all independent. Then*
 (i) 𝒥(ν;X₁,…,X_k;P) ≤ 𝒥(ν^♭;X₂,…,X_k;P) ≤ 𝒥(ν^{(1)};X₂,…,X_k;P)^{1/2};
 (ii) 𝒥(ν;X₁,…,X_k;P) ≤ 𝒥(ν∗ν̌;X₁,…,X_k;P)^{1/2}.

*Proof.* Let g(ζ)=∫e^{i⟨ζ,w⟩}dm(w), m a probability measure, and let ν′ be a probability measure. With a function σ, |σ|=1, σg=|g|,

 ∫|g|dν′=∫(∫σ(ζ)e^{i⟨ζ,w⟩}dν′(ζ))dm(w) ≤ (∫|∫σ(ζ)e^{i⟨ζ,w⟩}dν′(ζ)|²dm(w))^{1/2} ≤ (∫∫|g(ζ−ζ′)|dν′(ζ)dν′(ζ′))^{1/2}.

For fixed u apply this to g_u(ζ)=E e^{iM⟨ζ,X₂⋯X_ku⟩}, ν′=ν^♭ (note that E e^{iM⟨ξ,X₁⋯X_ku⟩}=E_{X₁}g_u(X₁^Tξ) and ν^♭∗ν̌^♭=ν^{(1)}), and for (ii) to g_u(ξ)=E e^{iM⟨ξ,X₁⋯X_ku⟩}, ν′=ν; then integrate over u. ∎

By transposition there are the same inequalities for P, with X_ku−X_k′u′.

**Lemma 2.** *Let ν,P be probability measures on B(0,C₀), H∈M_d, ‖H‖ ≤ C₀, I(H)=∫∫e^{iM⟨ζ,Hu⟩}dν(ζ)dP(u).*
 (i) *If |Hu| ≥ ρ₀|u| for all u, ϱ ≤ ρ₀ ≤ 1, then |I(H)| ≤ Cϱ^{-p}ρ₀^{-p}Q(ν)^{1/2}Q(P)^{1/2}.*
 (ii) *Let V,W∈Gr(p,d), ϱ ≤ w ≤ 1, supp ν ⊂ V^{(w)}, supp P ⊂ W^{(w)} and σ=‖P_VHP_W‖>0. Then |I(H)| ≤ Cϱ^{-2p}w^p(ϱ/σ)^{1/2}Q(ν)^{1/2}Q(P)^{1/2}.*
*(C depends on d and C₀.)*

*Proof.* Let φ ≥ 0 be smooth, ∫φ=1, supported in a small ball B(0,c), such that φ̂(z)=∫φ(x)e^{i⟨x,z⟩}dx has |φ̂(z)| ≥ ½ for |z| ≤ C₀(C₀+1), and φ_ϱ=ϱ^{-d}φ(·/ϱ), F_ν=ν∗φ_ϱ; so ‖F_ν‖₂² ≤ Cϱ^{-d}Q(ν). As Mϱ=1, ∫e^{iM⟨ζ,Hu⟩}F_ν(ζ)dζ=φ̂(Hu)∫e^{iM⟨ζ,Hu⟩}dν(ζ).
(i) So I(H)=∫∫e^{iM⟨ζ,Hu⟩}F_ν(ζ)dζdP″(u), P″=φ̂(H·)^{-1}P, |P″| ≤ 2P. By the Cauchy–Schwarz inequality in ζ (with a Schwartz function that is ≥ 1 on the support of F_ν)
 |I(H)|² ≤ ‖F_ν‖₂²·C_N∫∫(1+M|H(u−u′)|)^{-N}dP(u)dP(u′) ≤ Cϱ^{-d}Q(ν)Σ_{i ≥ 0}2^{-iN}(P⊗P){|u−u′| ≤ 2^iϱ/ρ₀} ≤ Cϱ^{-d}Q(ν)ρ₀^{-d}Q(P)
by (2.1), if N>d.
(ii) Put also F_P=P″∗φ_ϱ. Then |F_P| ≤ 2P∗φ_ϱ, ‖F_P‖₂² ≤ Cϱ^{-d}Q(P), and I(H)=∫∫e^{iM⟨ζ,Hu⟩}F_ν(ζ)φ̂(H^Tζ)^{-1}F_P(u)dζdu. Write ζ=ζ₁+ζ₂∈V⊕V^⊥, u=u₁+u₂∈W⊕W^⊥; on the supports |ζ₂|,|u₂| ≤ 2w. For fixed ζ₂,u₂ the phase M⟨ζ,Hu⟩ is M⟨ζ₁,P_VHP_Wu₁⟩ plus a function of ζ₁ plus a function of u₁. The kernel e^{iM⟨ζ₁,P_VHP_Wu₁⟩} on bounded balls of V×W is, by the singular value decomposition, a product of p kernels e^{iMσ_ist}, s,t∈[−C,C], with σ₁=σ; the first one has norm ≤ C(ϱ/σ)^{1/2} on L² by Plancherel's theorem, the others ≤ C. So the integral over ζ₁,u₁ is ≤ C(ϱ/σ)^{1/2}‖F_ν(·+ζ₂)‖\_{L²(V)}‖F_P(·+u₂)‖_{L²(W)}. We integrate over ζ₂ and u₂, which vary in sets of volume ≤ Cw^p, with the Cauchy–Schwarz inequality. ∎

(3.3) *Norms of products.* If (3.1) holds for X₁,…,X_ℓ and ℓ ≤ k, then P(|‖X₁⋯X_ℓ‖−t| ≤ ρ) ≤ CM^{ε₅}ρ^κ for all t and ρ∈[M^{-1},1], C=C(C₀,k): since ‖X₁⋯X_ℓ‖=∏‖X_i‖, condition on X₂,…,X_ℓ.

(3.4) *For X,X′∈CO(d), |(X−X′)u| ≥ |‖X‖−‖X′‖||u|. If X′ is an independent copy of X=X₁⋯X_k, then 𝒥(ν;X₁,…,X_k;P)² ≤ E|I(X−X′)|* (Cauchy–Schwarz in (ξ,u)).

**Proposition 2 (no heavy plane).** *Let ε∈(0,½]. There are k₂∈N and ε₅,ε₆∈(0,1), depending only on p,η,κ,ε, such that for all C₀,k with k ≥ k₂ and all M ≥ M₀(C₀,k): if X₁,…,X_k satisfy (3.1), ν and P satisfy (3.2), and if ν(E^{(ϱ^{1−ε})})<ϱ^ε for every affine p-plane E, or the same holds for P, then 𝒥(ν;X₁,…,X_k;P) ≤ M^{-ε₆}.*

*Proof.* By transposition we may assume that ν has the property. Let k₁′ and k₁″ be the numbers k₁ of Proposition 1 for ε and for ε/16, k₂=k₁′+k₁″+1, and let ε₅ be at most the two numbers ε₅ of Proposition 1 and at most κε/(128p). Let ν_j be the measures of Proposition 1 for ν and the laws of X₁^T,X₂^T,…, and P_j those for P and the laws of X_k,X_{k−1},…. There are j ≤ k₁′ with Q(ν_j) ≤ ϱ^{p+ε/8} and j′ ≤ k₁″ with Q(P_{j′}) ≤ ϱ^{p−ε/16}. By Lemma 1, 𝒥(ν;X₁,…,X_k;P) ≤ 𝒥(ν_j;X_{j+1},…,X_{k−j′};P_{j′})^{2^{-j−j′}}. Let X=X_{j+1}⋯X_{k−j′}, X′ an independent copy and ρ₀=ϱ^{ε/(64p)}. If |‖X‖−‖X′‖| ≥ ρ₀, then by (3.4) and Lemma 2(i)
 |I(X−X′)| ≤ Cϱ^{-p}ρ₀^{-p}ϱ^{(p+ε/8)/2+(p−ε/16)/2}=Cϱ^{ε/32−ε/64}=Cϱ^{ε/64}.
By (3.3) the opposite event has probability ≤ CM^{ε₅}ρ₀^κ ≤ Cϱ^{κε/(128p)}. So 𝒥(ν_j;…;P_{j′})² ≤ Cϱ^{κε/(128p)}, and the assertion follows, for instance with ε₆=κε·2^{−(k₁′+k₁″)}/(512p). ∎

**Proposition 3 (two planes).** *Let ω₀=min(κ/2000,1/100), 0<ω ≤ ω₀, ε₅ ≤ ω₀, ℓ ≥ 2 and M ≥ M₀(C₀,ℓ,ω). Let X₁,…,X_ℓ satisfy (3.1). Let V,W∈Gr(p,d), and let ν,P be probability measures on B(0,C₀) with supp ν ⊂ V^{(w)}, supp P ⊂ W^{(w)}, w=ϱ^{1−1/(64p)}, Q(ν),Q(P) ≤ ϱ^{p−1/4}. Then 𝒥(ν;X₁,…,X_ℓ;P) ≤ M^{-ω}, or*

 P(‖P_VX₁⋯X_ℓP_W‖ ≤ M^{-1/12}) ≥ ½M^{-2ω}.

*Proof.* Suppose that 𝒥>M^{-ω}. Let X=X₁⋯X_ℓ. By Lemma 2(ii), if σ=‖P_V(X−X′)P_W‖ ≥ ϱ^{1/8}, then |I(X−X′)| ≤ Cϱ^{-2p+p−1/64+1/2+p−1/4}σ^{-1/2} ≤ Cϱ^{11/64}. So by (3.4) P(‖P_V(X−X′)P_W‖ ≤ ϱ^{1/8}) ≥ M^{-2ω}−CM^{-11/64} ≥ ω₁:=½M^{-2ω}, and there is a fixed matrix c (a value of P_VX′P_W) with

(3.5) P(‖P_VXP_W−c‖ ≤ ϱ^{1/8}) ≥ ω₁.

*We show that c is small.* Let Y₁=X₁, Y₂=X₂⋯X_ℓ, and let 𝒮 be the set of all (y₁,y₂) with ‖P_Vy₁y₂P_W−c‖ ≤ ϱ^{1/8}. Let Y₁′,Y₂′ be independent copies. Applying the Cauchy–Schwarz inequality twice we see that (Y₁,Y₂),(Y₁′,Y₂),(Y₁,Y₂′),(Y₁′,Y₂′) are all in 𝒮 with probability ≥ ω₁⁴ ≥ M^{-8ω}/16. Let ρ₀=ϱ^{1/96}. By (3.3), |‖Y_i‖−‖Y_i′‖| ≤ ρ₀ has probability ≤ CM^{ε₅}ρ₀^κ ≤ CM^{-κ/96+κ/2000}, which is <M^{-8ω}/64 for large M, as 8ω ≤ κ/250. So there are values y₁,y₁′,y₂,y₂′ such that all four pairs are in 𝒮 and |‖y_i‖−‖y_i′‖|>ρ₀ for i=1,2.

Let G=(y₂−y₂′)W∈Gr(p,d); |(y₂−y₂′)w| ≥ ρ₀|w|. For a unit vector v∈V and w∈W we have |⟨y₁^Tv,(y₂−y₂′)w⟩| ≤ 2ϱ^{1/8}|w|. So |P_Gy₁^Tv| ≤ 2ϱ^{1/8}/ρ₀, that is, y₁^TV ⊂^{Cϱ^{1/8}/ρ₀} G^⊥. *Since d=2p, dim G^⊥=p*, and so d(y₁^TV,G^⊥) ≤ Cϱ^{1/8}/ρ₀. The same holds for y₁′. Hence d(y₁^TV,y₁′^TV) ≤ Cϱ^{1/8}/ρ₀.

Let α=‖P_{y₁^TV}P_{y₂W}‖ and α′=‖P_{y₁′^TV}P_{y₂W}‖, so |α−α′| ≤ Cϱ^{1/8}/ρ₀. As the matrices are conformal, ‖P_Vy₁y₂P_W‖=‖y₁‖‖y₂‖α, ‖P_Vy₁′y₂P_W‖=‖y₁′‖‖y₂‖α′. The two matrices P_Vy₁y₂P_W, P_Vy₁′y₂P_W differ by ≤ 2ϱ^{1/8}. So

 ρ₀α ≤ |‖y₁‖−‖y₁′‖|α ≤ |‖y₁‖α−‖y₁′‖α′|+‖y₁′‖|α−α′| ≤ Cϱ^{1/8}/ρ₀,

and α ≤ Cϱ^{1/8}ρ₀^{-2}=Cϱ^{5/48}. Hence ‖c‖ ≤ Cϱ^{5/48}, and on the event in (3.5) ‖P_VXP_W‖ ≤ Cϱ^{5/48} ≤ ϱ^{1/12} for large M. ∎

**Proposition 4.** *Let d=2p, η∈(0,1], κ∈(0,1). There are k₁∈N and ω₀∈(0,1), depending only on d,η,κ, and for every ω∈(0,ω₀] there are k∈N and ε₅,ε₆∈(0,1), depending only on d,η,κ,ω, such that for every C₀ and all M ≥ M₀(C₀,ω) the following holds. Let X₁,…,X_k satisfy (3.1), and let ν₀,P₀ be probability measures on B(0,C₀) that satisfy (3.2). Put*

 𝒱(ν₀)={V∈Gr(p,d): ν₀((ξ+V)^{(M^{-1/2})}) ≥ M^{-ω} for some ξ∈R^d},
 π=sup{P(‖P_VX₁⋯X_kP_W‖ ≤ M^{-1/13}): V∈𝒱(ν₀), W∈𝒱(P₀)} (sup∅=0).

*Then 𝒥(ν₀;X₁,…,X_k;P₀) ≤ M^{-ε₆}+(M^{4ω}π)^β, β=4^{-(k₁+1)}.*

*Proof. Constants*, chosen in this order. ω₀ is the number of Proposition 3. Let k₁,ε₅^{(1)} be the constants of Proposition 1 for ε=¼, and

 a=1/(64p(k₁+3)), w_j=ϱ^{1−(j+1)a}, ϑ_j=ϱ^{1−(j+1/2)a}, ε″=ε₅^{(1)}/4, ε₂=min(ε″,aη)/8.

Let k₂,ε₅^{(2)},ε₆^{(2)} be the constants of Proposition 2 for ε=ε₂. Now let ω be given, ε′=min(ω,a,ε₅^{(1)}/4,ε₅^{(2)}/4,aη/8), and let k₃,ε₅^{(3)},ε₆^{(3)} be the constants of Proposition 2 for ε=ε′/2. Finally

 ε₇=min(ε₅^{(3)},ε′)/4, ε₅=¼min(ε₅^{(1)},ε₅^{(2)},ε₅^{(3)},ω₀,aη/2), k=2k₁+max(k₂,k₃)+2.

In the proof C depends on C₀ and all these constants, and M is large in terms of them.

*Step 0: planes in ν₀ and P₀.* 𝒥 is the integral of a fixed non-negative function with respect to ν₀⊗P₀, hence additive in both measures. As long as this is possible we choose disjoint Borel sets D₁,D₂,… of the form D_i=E_i^{(ϱ^{1−a/2})}∩B(0,C₀)∖(D₁∪…∪D_{i−1}) with ν₀(D_i) ≥ ϱ^{ε′}, E_i=ξ_i+V_i an affine p-plane. The procedure ends. For the rest R=B(0,C₀)∖∪D_i we have ν₀(R∩E^{(ϱ^{1−a/2})})<ϱ^{ε′} for every affine p-plane E. If ν₀(R) ≤ ϱ^{ε₇}, the part of 𝒥 that belongs to R is ≤ ϱ^{ε₇}. Otherwise ν₀(R)^{-1}ν₀|\_R has ball masses ≤ M^{ε₅+ε₇}r^{p−1+η} and gives mass <ϱ^{ε′−ε₇} ≤ ϱ^{ε′/2} to E^{(ϱ^{1−ε′/2})}, and Proposition 2 shows that this part is ≤ M^{-ε₆^{(3)}}. In the same way we choose D′\_{i′},E′\_{i′}=ξ′\_{i′}+W_{i′} for P₀. With the normalised restrictions ν_i of ν₀ to D_i and P_{i′} of P₀ to D′_{i′}

(3.6) 𝒥(ν₀;X₁,…,X_k;P₀) ≤ 2M^{-ε₇}+2M^{-ε₆^{(3)}}+max_{i,i′}𝒥(ν_i;X₁,…,X_k;P_{i′}).

As ε′ ≤ ω and ϱ^{1−a/2} ≤ M^{-1/2}, we have V_i∈𝒱(ν₀), W_{i′}∈𝒱(P₀). By Lemma 1(ii), used for both measures,

(3.7) 𝒥(ν_i;X₁,…,X_k;P_{i′}) ≤ 𝒥(ν_i⁰;X₁,…,X_k;P_{i′}⁰)^{1/4}, ν_i⁰=ν_i∗ν̌_i, P_{i′}⁰=P_{i′}∗P̌_{i′}.

ν_i⁰ and P_{i′}⁰ are supported in V_i^{(w₀)} and W_{i′}^{(w₀)} — *neighbourhoods of linear subspaces*; this is the reason for the symmetrisation — and have ball masses ≤ M^{ε′+ε₅}r^{p−1+η}. We fix i,i′.

*Step 1: a tree for ν_i⁰.* A vertex of level j∈{0,…,k₁} is a pair (V,ν), V∈Gr(p,d), ν a probability measure with

(3.8) supp ν ⊂ V^{(w_j)}∩B(0,C), ν(B(x,r)) ≤ CM^{ε′+ε₅}r^{p−1+η} (ϱ ≤ r ≤ 1).

The root is (V_i,ν_i⁰). (V,ν) is a *leaf* if Q(ν) ≤ ϱ^{p−1/4}. Let (V,ν) be a vertex of level j that is not a leaf. As long as this is possible we choose disjoint *classes*: sets c of values of X_{j+1} with P(X_{j+1}∈c) ≥ ϱ^{ε″}, consisting of all values x with d(x^TV,V_c) ≤ ϑ_{j+1} for some fixed V_c∈Gr(p,d) which are not in the classes chosen before. Let ∗ be the set of the remaining values, so P(X_{j+1}∈∗, d(X_{j+1}^TV,V′) ≤ ϑ_{j+1})<ϱ^{ε″} for all V′∈Gr(p,d). For a class c let ν^{(c)} be the law of X^Tξ−X′^Tξ′, where X,X′ have the law of X_{j+1} under the condition X_{j+1}∈c, ξ,ξ′∼ν, all independent. For x∈c and ξ∈V^{(w_j)}, |ξ| ≤ C, dist(x^Tξ,V_c) ≤ C₀w_j+Cϑ_{j+1}. So (V_c,ν^{(c)}) satisfies (3.8) with j+1 for j. The children of (V,ν) are the pairs (V_c,ν^{(c)}).

*Every vertex of level k₁ is a leaf.* The measures along a branch arise as in Proposition 1 from θ_j=law of X_j^T under the condition X_j∈c_j. By (3.1), θ_j{|‖g‖−t| ≤ ρ} ≤ ϱ^{-ε″−ε₅}ρ^κ, and ε″+ε₅,ε′+ε₅ ≤ ε₅^{(1)}/2. So Proposition 1(a) with ε=¼ applies. So every branch ends at a level ≤ k₁, either in a leaf or in a vertex without classes; in the second case the sum in (3.9) below is empty.

*Recursion.* Let P be a probability measure on B(0,C) with ball masses ≤ CM^{ε′+ε₅}r^{p−1+η}, let m ≤ k and let (V,ν) be a vertex of level j, not a leaf, with m−j−1 ≥ k₂. By conditioning on the class of X_{j+1}, Lemma 1(i) and the Cauchy–Schwarz inequality

(3.9) 𝒥(ν;X_{j+1},…,X_m;P) ≤ e₀+(Σ_cP(c)𝒥(ν^{(c)};X_{j+2},…,X_m;P))^{1/2}, e₀=ϱ^{ε″/2}+M^{-ε₆^{(2)}},

c running through the classes ≠∗. We have to show that the contribution of ∗ is ≤ e₀. We may assume P(∗)>ϱ^{ε″/2}. Let X have the law of X_{j+1} under the condition X_{j+1}∈∗, let ν^♭ be the law of X^Tξ, ξ∼ν; by Lemma 1(i) the contribution is ≤ 𝒥(ν^♭;X_{j+2},…,X_m;P). Let E=ξ₀+V′ be an affine p-plane. The event d(X^TV,V′) ≤ ϑ_{j+1} has probability ≤ ϱ^{ε″/2}. If x is a value of X with d(x^TV,V′)>ϑ_{j+1}, let α be a unit vector in x^TV with |P_{V′^⊥}α|=‖P_{V′^⊥}|\_{x^TV}‖>ϑ_{j+1}, a maximal singular vector. If ξ,ξ₁∈V^{(w_j)} are such that x^Tξ,x^Tξ₁∈E^{(w_j)}, and v,v₁ are their projections to V, then |P_{V′^⊥}x^T(v−v₁)| ≤ Cw_j, and so |⟨x^T(v−v₁),α⟩| ≤ Cw_j/ϑ_{j+1}=Cϱ^{a/2}. So all these ξ lie in the Cϱ^{a/2}-neighbourhood of one affine (p−1)-plane, and by (3.8) they have ν-measure ≤ Cϱ^{-(p−1)a/2}M^{ε′+ε₅}ϱ^{(p−1+η)a/2} ≤ Cϱ^{aη/4}. Hence ν^♭(E^{(ϱ^{1−ε₂})}) ≤ ν^♭(E^{(w_j)}) ≤ ϱ^{ε″/2}+Cϱ^{aη/4}<ϱ^{ε₂}. ν^♭ has ball masses ≤ CM^{ε′+ε₅}r^{p−1+η} ≤ M^{ε₅^{(2)}}r^{p−1+η}, and Proposition 2 gives 𝒥(ν^♭;X_{j+2},…,X_m;P) ≤ M^{-ε₆^{(2)}}.

*Iteration.* For a leaf λ reached through the classes c₁,…,c_{j} let j(λ)=j, P(λ)=∏P(c_i), and let (V_λ,ν_λ) be the pair. As Σ_λP(λ) ≤ 1, induction with (3.9), (x+y)^{1/2} ≤ x^{1/2}+y^{1/2} and Hölder's inequality Σ_cP(c)x_c^θ ≤ (Σ_cP(c)x_c)^θ (0<θ ≤ 1) give, if m ≥ k₁+k₂,

(3.10) 𝒥(ν_i⁰;X₁,…,X_m;P) ≤ k₁e₀^{2^{-k₁}}+(Σ_λP(λ)𝒥(ν_λ;X_{j(λ)+1},…,X_m;P))^{2^{-k₁}}.

*Step 2: a tree for P_{i′}⁰.* In the same way we define a tree with root (W_{i′},P_{i′}⁰), using X_k,X_{k−1},… and the planes X_kW,… in the place of X₁^T,X₂^T,…. It does not depend on the first tree. Its leaves λ′ have the pairs (W_{λ′},P_{λ′}) and levels j′(λ′). For each leaf λ of the first tree we apply the transposed form of (3.10) with ν_λ in the place of P; the number of remaining matrices is always ≥ k−2k₁ ≥ k₂. Together with (3.10) for m=k, P=P_{i′}⁰, and Hölder's inequality we get

(3.11) 𝒥(ν_i⁰;X₁,…,X_k;P_{i′}⁰) ≤ Ce₀^{4^{-k₁}}+(Σ_{λ,λ′}P(λ)P(λ′)𝒥_{λλ′})^{4^{-k₁}}, 𝒥_{λλ′}=𝒥(ν_λ;X_{j(λ)+1},…,X_{k−j′(λ′)};P_{λ′}).

*Step 3: pairs of leaves.* By (3.8), w_j ≤ ϱ^{1−1/(64p)} and the definition of a leaf, Proposition 3 applies to 𝒥_{λλ′}. So 𝒥_{λλ′} ≤ M^{-ω}, or the pair is *bad*, that is, P(‖P_{V_λ}X_{j(λ)+1}⋯X_{k−j′(λ′)}P_{W_{λ′}}‖ ≤ M^{-1/12}) ≥ ½M^{-2ω}. For a bad pair let 𝓔_{λλ′} be the event that this norm is ≤ M^{-1/12} and that X₁,…,X_{j(λ)} and X_k,…,X_{k−j′(λ′)+1} lie in the classes that lead to λ and λ′. By independence P(𝓔_{λλ′}) ≥ ½M^{-2ω}P(λ)P(λ′), and these events are disjoint. On 𝓔_{λλ′}, for unit vectors v∈V_i, u∈W_{i′}, the vector X_{j(λ)}^T⋯X₁^Tv has distance ≤ Cϑ_{k₁} from a vector of V_λ of length ≤ C, and X_{k−j′(λ′)+1}⋯X_ku has distance ≤ Cϑ_{k₁} from a vector of W_{λ′} of length ≤ C. So

 ‖P_{V_i}X₁⋯X_kP_{W_{i′}}‖ ≤ CM^{-1/12}+Cϑ_{k₁} ≤ M^{-1/13}.

Hence Σ_{bad}P(λ)P(λ′) ≤ 2M^{2ω}π, and Σ_{λ,λ′}P(λ)P(λ′)𝒥_{λλ′} ≤ M^{-ω}+2M^{2ω}π. We insert this in (3.11), then (3.11) in (3.7) and (3.7) in (3.6), and obtain 𝒥(ν₀;X₁,…,X_k;P₀) ≤ 2M^{-ε₇}+2M^{-ε₆^{(3)}}+Ce₀^β+M^{-ωβ}+(2M^{2ω}π)^β. ∎

## 4. Counting group elements

In this section d=2p with **p ≥ 2**, Γ is normalised, δ=δ_Γ ≥ p−1+η, η∈(0,1]. We use the constants

 c₂=η/20000, c₃=1/50, c₄=1/25, c₅=1/72, a₁=1/800.

**Proposition 5.** *For K,n₀ ≥ 1 there are C ≥ 1, ρ₀>0, depending on Γ,K,n₀, with the following property. Let 0<ρ ≤ ρ₀, ρ^{n₀} ≤ r ≤ ρ³, L,L′∈Gr(p+2,d+2), and let 𝒢=𝒢(L,L′;r,ρ) be the set of all g∈Γ∖{1} with r/K ≤ λ_g ≤ Kr for which there are V,W∈Gr(p,d) with*

(4.1) F(p_g,V) ⊂^{ρ⁴} L, F(q_g,W) ⊂^{ρ⁴} L′, ‖P_VO_gP_W‖ ≤ ρ.

*Then #𝒢 ≤ Cρ^{c₂}r^{-δ}.*

By (T1) the number of all g with λ_g ≍ r is ≤ Cr^{-δ}. The meaning of (4.1): L and L′ belong to p-spheres Σ,Σ′; p_g is close to Σ, q_g is close to Σ′, V and W are the tangent spaces, and O_g maps W into the *normal* space V^⊥. It is important that the exponent c₂ does not depend on n₀. Constants C,c in this section may depend on Γ,K,n₀, and ρ is small in terms of them.

**4.1 Two lemmas.**

**Lemma 3.** *Let 0<t ≤ ϵ ≤ 1 and let S₁ ⊂ R^{d+2} be a subspace, dim S₁ ≤ p+1. Then #{γ≠1: t/C ≤ λ_γ ≤ Ct, dist(𝐯(p_γ),S₁) ≤ ϵ} ≤ C′ϵ^{η/8}t^{-δ}, and the same holds with q_γ.*

*Proof.* By (T1) the balls B(p_γ,C″t) have bounded overlap and μ-mass ≥ ct^δ. They lie in {x: dist(𝐯(x),S₁) ≤ Cϵ}. Use (T4), and for q_γ replace γ by γ^{-1}. ∎

(4.2) *Consequence.* Let 𝒦 be a set of at least cρ^bt^{-δ} elements γ≠1 with t/C ≤ λ_γ ≤ Ct, t ≤ ρ, and let S,S′∈Gr(p+2,d+2) satisfy dist(𝐯(p_γ),S),dist(𝐯(p_γ),S′) ≤ Cρ^{b′} for γ∈𝒦 (or the same with q_γ), where 1/100<b′ ≤ 1 and b<(b′−1/100)η/8. *Then d(S,S′)<ρ^{1/100} if ρ is small.* Otherwise by (L2) all 𝐯(p_γ) would be within Cρ^{b′−1/100} of a subspace of dimension p+1, and Lemma 3 would give #𝒦 ≤ Cρ^{(b′−1/100)η/8}t^{-δ}.

**Lemma 4 (factorisation).** *There are C_F ≥ 1, c_F∈(0,1), depending only on Γ, such that: if g∈Γ∖{1}, t₁>⋯>t_n>0, t₁ ≤ c_F, λ_g/t_n ≤ c_F and t_{i+1}/t_i ≤ c_F for 1 ≤ i<n, then there are l₁,…,l_n∈Γ such that l_i, R_i=l_i^{-1}g and e_i=l_i^{-1}l_{i+1} are ≠1, λ_{l_i}/t_i, λ_{R_i}t_i/λ_g, λ_{e_i}t_i/t_{i+1}∈[C_F^{-1},C_F], and |p_{R_i}−q_{l_i}|,|p_{e_i}−q_{l_i}|,|p_{R_{i+1}}−q_{e_i}| ≥ c_F.*

*Proof.* Let H_Γ ⊂ H^{d+1} be the convex hull of Λ and o∈H_Γ. As Γ is convex cocompact, every point of H_Γ has distance ≤ C from Γo. By ALLDIM, (2.2), γo has hyperbolic distance ≤ C from the point (p_γ,λ_γ) of the upper half-space for all γ≠1; so dist(o,γo)=log(1/λ_γ)+O(1). For small c_F the segment [o,go] ⊂ H_Γ contains a point x_i with dist(o,x_i)=log(1/t_i). Choose l_i with dist(l_io,x_i) ≤ C. Then dist(o,l_io)=log(1/t_i)+O(1), dist(o,R_io)=dist(l_io,go)=log(t_i/λ_g)+O(1), dist(o,e_io)=dist(l_io,l_{i+1}o)=log(t_i/t_{i+1})+O(1). For small c_F these numbers are large, so l_i,R_i,e_i≠1, and the first three claims follow. By (1.2) |p_{g₂}−q_{g₁}|²=λ_{g₁}λ_{g₂}/λ_{g₁g₂}. For the products g=l_iR_i, l_{i+1}=l_ie_i and R_i=e_iR_{i+1} the right side is ≍ 1. ∎

**4.2 Preparations.** For g∈𝒢 fix V(g),W(g) with (4.1).

*(a) V(g) is almost a function of p_g.* For x∈R^d let ℓ_x be the linear functional 𝔅(𝐯(x),·) on L. Suppose first that ‖ℓ_{p_g}‖<ρ^{1/2} for one g∈𝒢. By (4.1), dist(𝐯(p_{g′}),L) ≤ Cρ⁴ for g′∈𝒢, so |p_g−p_{g′}|²=𝔅(𝐯(p_g),𝐯(p_{g′})) ≤ C‖ℓ_{p_g}‖+Cρ⁴ ≤ Cρ^{1/2}. So all p_{g′} lie in one ball of radius Cρ^{1/4}, and #𝒢 ≤ Cρ^{δ/4}r^{-δ} by (T1); as δ ≥ 1, the proposition holds in this case. In the same way we can treat the case that the functional 𝔅(𝐯(q_g),·) on L′ has norm <ρ^{1/2} for one g∈𝒢. *So we assume from now on that all these norms are ≥ ρ^{1/2}.* Then for g,g′∈𝒢

(4.3) |p_g−p_{g′}| ≤ Cρ ⇒ d(V(g),V(g′)) ≤ C′ρ^{1/2}; |q_g−q_{g′}| ≤ Cρ ⇒ d(W(g),W(g′)) ≤ C′ρ^{1/2}.

Indeed, 𝔅(𝐯(p_g),·)=0 on F(p_g,V(g)). So ℓ_{p_g} is ≤ Cρ⁴ on the unit ball of the (p+1)-dimensional subspace P_LF(p_g,V(g)) of L, hence this subspace is within Cρ^{7/2} of the hyperplane ker ℓ_{p_g} of L. Since ‖ℓ_{p_g}−ℓ_{p_{g′}}‖ ≤ Cρ, the kernels have distance ≤ Cρ^{1/2}. So F(p_g,V(g)) and F(p_{g′},V(g′)) have distance ≤ Cρ^{1/2}, and (L4) gives the first claim. The second one is proved in the same way.

*(b) Times.* Choose t₁=ρ>t₂>⋯>t_n=r/ρ with ρ^{a₁} ≤ t_{i+1}/t_i ≤ ρ^{a₁/2} and n ≤ C(n₀); this is possible since r/ρ ≤ ρ². Put t_i′=r/t_i. So t_i,t_i′ ≤ ρ. For each g∈𝒢 fix elements l_i(g),R_i(g),e_i(g) as in Lemma 4. Then g=l_i(g)R_i(g), R_i(g)=e_i(g)R_{i+1}(g), λ_{l_i(g)} ≍ t_i, λ_{R_i(g)} ≍ t_i′, λ_{e_i(g)} ≍ t_{i+1}/t_i ≥ ρ^{a₁}. By (1.2) and Lemma 4, |p_g−p_{l_i(g)}| ≤ Cρ and |q_g−q_{R_i(g)}| ≤ Cρ. By (4.3) there are V_i°(l),W_i°(R)∈Gr(p,d) such that d(V(g),V_i°(l)) ≤ Cρ^{1/2} whenever l_i(g)=l, and d(W(g),W_i°(R)) ≤ Cρ^{1/2} whenever R_i(g)=R. Put

 V_i(l)=O_l^{-1}V_i°(l)^⊥, U_i(R)=O_RW_i°(R).

(4.4) *If g∈𝒢, l=l_i(g), R=R_i(g), then d(R_{p_R−q_l}V_i(l),U_i(R)) ≤ ρ^{1/3}.*

By (1.2) O_g=O_lR_eO_R, e=p_R−q_l. So |⟨R_eO_l^{-1}v,O_Rw⟩|=|⟨v,O_gw⟩| ≤ ρ for unit vectors v∈V(g), w∈W(g); that is, O_RW(g) ⊂^ρ (R_eO_l^{-1}V(g))^⊥=R_eO_l^{-1}V(g)^⊥. *Since d=2p, both spaces have dimension p*, and by (L1) their distance is ≤ ρ. Replace V(g),W(g) by V_i°(l),W_i°(R).

*(c) Two types.* For A∈Gr(p,d) let A^T=A and A^N=A^⊥ (tangent, normal). For g∈𝒢, l=l_i(g), R=R_i(g) and X∈{T,N} let

 L_X(l,R)=F(q_l,V_i(l)^X)+R𝐯(p_R)∈Gr(p+2,d+2).

(The dimension is p+2, because dist(𝐯(p_R),F(q_l,·)) ≥ c|p_R−q_l|² ≥ c by (L4) and Lemma 4. In geometric language: L_T(l,R) belongs to the p-sphere through q_l and p_R which is tangent to V_i(l) at q_l; it has the tangent space ≈U_i(R) at p_R. L_N(l,R) belongs to the p-sphere through q_l and p_R which is orthogonal to V_i(l) at q_l.) By (1.5) and (4.4)

(4.5) F(p_R,U_i(R)^X) ⊂^{Cρ^{1/3}} L_X(l,R).

**4.3 Rigidity.** Fix i and write t=t_i, t′=t_i′, so tt′=r. Let ℛ_i be the set of all R∈Γ∖{1} with λ_R/t′∈[C^{-1},C], where C is chosen such that all R_i(g), g∈𝒢, are in ℛ_i; #ℛ_i ≤ Ct′^{-δ}. A subspace S∈Gr(p+2,d+2) is called *rich* (at the time i) if

 #{R∈ℛ_i: dist(𝐯(p_R),S) ≤ ρ^{c₄}} ≥ ρ^{3c₂}t′^{-δ}.

Let 𝒮_i be a maximal set of rich subspaces with mutual distances ≥ ½ρ^{c₃}. We say that g∈𝒢 is *of type X at the time i*, X∈{T,N}, if d(L_X(l_i(g),R_i(g)),S) ≤ ρ^{c₃} for some S∈𝒮_i. (An element can be of both types, or of none.)

**Lemma 5.** *(i) #𝒮_i ≤ Cρ^{-3c₂}. (ii) All but at most ρ^{c₂}r^{-δ} elements g∈𝒢 are of type T or of type N at the time i.*

*Proof.* (i) For S∈𝒮_i let A_S={R∈ℛ_i: dist(𝐯(p_R),S) ≤ ρ^{c₄}}, and let Σ=Σ_S#A_S, m=#𝒮_i. For S≠S′, (L2) with ϵ₁=½ρ^{c₃}, ϵ₂=ρ^{c₄} and Lemma 3 give #(A_S∩A_{S′}) ≤ Cρ^{(c₄−c₃)η/8}t′^{-δ}=Cρ^{η/400}t′^{-δ}. By the Cauchy–Schwarz inequality

 Σ² ≤ #ℛ_i·Σ_{S,S′}#(A_S∩A_{S′}) ≤ Ct′^{-δ}(Σ+Cm²ρ^{η/400}t′^{-δ}).

Since Σ ≥ mρ^{3c₂}t′^{-δ} and 6c₂<η/400, the second term is ≤ Σ²/2 for small ρ. So Σ ≤ Ct′^{-δ}, and m ≤ Cρ^{-3c₂}.

(ii) Let 𝒬 be the set of the pairs (l,R)=(l_i(g),R_i(g)) of the g∈𝒢 that are of neither type. g is determined by (l,R). Suppose #𝒬>ρ^{c₂}r^{-δ}. The number of l that occur is ≤ Ct^{-δ}. By the Cauchy–Schwarz inequality

 Σ_{l₁,l₂}#{R: (l₁,R),(l₂,R)∈𝒬} ≥ (#𝒬)²/#ℛ_i ≥ cρ^{2c₂}t^{-2δ}t′^{-δ}.

The pairs with |q_{l₁}−q_{l₂}| ≤ ρ^{c₅} contribute at most Cρ^{c₅δ}t^{-2δ}t′^{-δ} by (T1), and c₅δ ≥ c₅>2c₂. So there are l₁,l₂ with |q_{l₁}−q_{l₂}|>ρ^{c₅} such that the set ℬ={R: (l₁,R),(l₂,R)∈𝒬} has at least c′ρ^{2c₂}t′^{-δ} elements. Write q_j=q_{l_j}, V_j=V_i(l_j), and

 z₂=J(q₂−q₁), V₂′=R_{q₂−q₁}V₂, *and for R∈ℬ:* y_R=J(p_R−q₁), ê=(y_R−z₂)/|y_R−z₂|.

Since |p_R−q_j| ≥ c, we have |y_R|∈[c,C], |z₂| ≤ ρ^{-c₅}, c ≤ |y_R−z₂|=|p_R−q₂|/(|p_R−q₁||q₂−q₁|) ≤ Cρ^{-c₅}. By (4.4), R_{p_R−q₁}V₁ and R_{p_R−q₂}V₂ both have distance ≤ ρ^{1/3} from U_i(R). By (1.7) with x=q₁, y=q₂, w=p_R, R_{p_R−q₂}R_{p_R−q₁}=R_{q₂−q₁}R_ê. Hence

(4.6) d(R_êV₁,V₂′) ≤ 2ρ^{1/3} *for all R∈ℬ. Here V₁,V₂′,z₂ do not depend on R.*

*What (4.6) says about ê.* Let a=P_{V₁}ê, b=P_{V₂′^⊥}ê, a′=P_{V₂′}ê, so ê=a′+b, and let Θ=P_{V₂′^⊥}|\_{V₁}, σ=‖Θ‖=d(V₁,V₂′). For x∈V₁, R_êx=x−2⟨x,a⟩ê, so by (4.6) P_{V₂′^⊥}x=2⟨x,a⟩b+O(ρ^{1/3})|x|, that is

(4.7) Θ=2b⊗a+O(ρ^{1/3}), σ=2|a||b|+O(ρ^{1/3}).

As R_ê²=1, also d(R_êV₂′,V₁) ≤ 2ρ^{1/3}, and so P_{V₁^⊥}|\_{V₂′}=2(P_{V₁^⊥}ê)⊗a′+O(ρ^{1/3}). Finally |a|=|a′|+O(ρ^{1/3}), because P_{V₁}=R_êP_{V₂′}R_ê+O(ρ^{1/3}) and R_êê=−ê.

*Case 1: σ ≥ ρ^{1/9}.* Let β∈V₂′^⊥ be a unit vector with Θα=σβ for a unit vector α∈V₁, and α′∈V₂′ a unit vector with (P_{V₁^⊥}|_{V₂′})^Tβ′=σα′ for a unit vector β′∈V₁^⊥ (the norm of this map is also σ). By (4.7) β=2σ^{-1}⟨a,α⟩b+O(ρ^{1/3−1/9}), so b=±|b|β+O(ρ^{2/9}). In the same way a′=±|a′|α′+O(ρ^{2/9}). Write |a′|=cos φ, |b|=sin φ, φ∈[0,π/2]. Then sin 2φ=2|a′||b|=σ+O(ρ^{1/3}), so |φ−φ_j| ≤ Cρ^{1/6} for φ₁=½arcsin σ or φ₂=π/2−φ₁. (For φ,φ₁∈[0,π/4], sin 2φ−sin 2φ₁=2cos(φ+φ₁)sin(φ−φ₁) and π/2−φ−φ₁ ≥ |φ−φ₁|, so |sin 2φ−sin 2φ₁| ≥ c|φ−φ₁|²; the other half is symmetric.) So ê or −ê is within Cρ^{1/6} of one of the four vectors u=cos φ_jα′±sin φ_jβ, *which do not depend on R*. By (1.6) with x=q₁, z=y_R

(4.8) |y_R|²𝐯(p_R)=|y_R|²𝐯(q₁)+(D_{q₁}z₂+𝐨)+|y_R−z₂|D_{q₁}ê.

So 𝐯(p_R) is within Cρ^{1/6−c₅}=Cρ^{11/72} of the subspace spanned by 𝐯(q₁), D_{q₁}z₂+𝐨, D_{q₁}u, which has dimension ≤ 3 ≤ p+1. By Lemma 3 the number of such R is ≤ Cρ^{11η/576}t′^{-δ}. This is less than #ℬ, a contradiction.

*Case 2: σ<ρ^{1/9}.* By (4.7) |a||b| ≤ ρ^{1/9}, and |a|²+|b|²=1+O(ρ^{1/3}). So |a| ≤ 2ρ^{1/9} or |b| ≤ 2ρ^{1/9}. In the first case dist(ê,V₁^⊥) ≤ 2ρ^{1/9}; in the second case dist(ê,V₂′) ≤ 2ρ^{1/9}, so dist(ê,V₁) ≤ 3ρ^{1/9}. So for each R∈ℬ there is X∈{T,N} with dist(ê,V₁^X) ≤ 3ρ^{1/9}. By (1.6) with x=q₁, z=z₂ we have D_{q₁}z₂+𝐨=|z₂|²(𝐯(q₂)−𝐯(q₁)). So (4.8) gives

 dist(𝐯(p_R),S_X) ≤ C|y_R−z₂|ρ^{1/9} ≤ Cρ^{7/72} ≤ ρ^{c₄}, S_X=F(q₁,V₁^X)+R𝐯(q₂)∈Gr(p+2,d+2).

One X∈{T,N} belongs to at least half of the R∈ℬ. As ½c′ρ^{2c₂} ≥ ρ^{3c₂}, S_X is rich, and by the maximality of 𝒮_i there is S∈𝒮_i with d(S_X,S) ≤ ½ρ^{c₃}. Take one R∈ℬ that belongs to X. By (L3) with F=F(q₁,V₁^X), x=𝐯(q₂), y=𝐯(p_R), where dist(y,F) ≥ c, we get d(S_X,L_X(l₁,R)) ≤ Cρ^{7/72}. So d(L_X(l₁,R),S) ≤ ½ρ^{c₃}+Cρ^{7/72} ≤ ρ^{c₃}. This contradicts (l₁,R)∈𝒬. ∎

**4.4 The type does not change.**

**Lemma 6.** *For 1 ≤ i<n at most ρ^{c₂}r^{-δ} elements g∈𝒢 are of type N at the time i and of type T at the time i+1.*

*Proof.* Suppose that there are more. The number of pairs (l,e)=(l_i(g),e_i(g)) is ≤ Ct_i^{-δ}(t_{i+1}/t_i)^{-δ}=Ct_{i+1}^{-δ}. By Lemma 5(i) there are l,e,S∈𝒮_i,S′∈𝒮_{i+1} and a set 𝒦 of ≥ cρ^{7c₂}t_{i+1}′^{-δ} elements R′ such that for R′∈𝒦 the element g=leR′ is in 𝒢, l_i(g)=l, e_i(g)=e, R_{i+1}(g)=R′, d(L_N(l,eR′),S) ≤ ρ^{c₃}, d(L_T(le,R′),S′) ≤ ρ^{c₃}. We have cρ^{a₁} ≤ λ_e<1 and use ẽ from (1.3).

*S and ẽS′ are close.* Let R′∈𝒦. Since p_{eR′}=e(p_{R′}), |p_{R′}−q_e| ≥ c, the vector 𝐯(p_{eR′}) is a multiple of ẽ𝐯(p_{R′}) with a factor ≍ λ_e. So dist(𝐯(p_{eR′}),S) ≤ Cρ^{c₃} implies dist(𝐯(p_{R′}),ẽ^{-1}S) ≤ Cλ_e^{-2}ρ^{c₃} ≤ Cρ^{c₃−2a₁}=Cρ^{7/400}. Also dist(𝐯(p_{R′}),S′) ≤ Cρ^{c₃}. As 7c₂<(7/400−1/100)η/8, (4.2) gives d(ẽ^{-1}S,S′)<ρ^{1/100}. By (L1)

(4.9) ẽS′ ⊂^{ϵ} S with ϵ=Cλ_e^{-2}ρ^{1/100} ≤ C′ρ^{3/400}.

*Contradiction.* Take one R′∈𝒦, let R=eR′, x₁=p_R=e(p_{R′}) and U=U_i(R). By (4.5), F(x₁,U^⊥) ⊂^{Cρ^{c₃}} S. Again by (4.5), F(p_{R′},U_{i+1}(R′)) ⊂^{Cρ^{c₃}} S′. We apply ẽ. By (1.4) and (4.9)

 F(x₁,O_eR_{p_{R′}−q_e}U_{i+1}(R′))=ẽF(p_{R′},U_{i+1}(R′)) ⊂^{C(λ_e^{-2}ρ^{c₃}+ρ^{3/400})} S.

By (1.2) O_R=O_eR_{p_{R′}−q_e}O_{R′}, and W_i°(R),W_{i+1}°(R′) both have distance ≤ Cρ^{1/2} from W(g), g=leR′. So O_eR_{p_{R′}−q_e}U_{i+1}(R′)=O_RW_{i+1}°(R′) has distance ≤ Cρ^{1/2} from U=O_RW_i°(R). Therefore F(x₁,U) ⊂^{Cρ^{3/400}} S and F(x₁,U^⊥) ⊂^{Cρ^{3/400}} S. *As p ≥ 2, dim S=p+2 ≤ 2p=d*, and for small ρ this contradicts (L5). ∎

**4.5 The two ends.**

**Lemma 7.** *(i) At most ρ^{c₂}r^{-δ} elements g∈𝒢 are of type T at the time 1. (ii) At most ρ^{c₂}r^{-δ} elements g∈𝒢 are of type N at the time n.*

*Proof.* (i) Suppose that there are more. There are ≤ Cρ^{-δ} elements l with λ_l ≍ t₁=ρ. So by Lemma 5(i) there are l, S∈𝒮₁ and a set 𝒦 of ≥ cρ^{4c₂}t₁′^{-δ} elements R such that for R∈𝒦, g=lR∈𝒢, l₁(g)=l, R₁(g)=R, d(L_T(l,R),S) ≤ ρ^{c₃}. Let R∈𝒦, g=lR, e=p_R−q_l and U*=R_eO_l^{-1}V(g). By (1.4) F(p_g,V(g))=l̃F(p_R,U*). As ‖l̃‖‖l̃^{-1}‖ ≤ Cρ^{-2}, (4.1) gives

(4.10) F(p_R,U*) ⊂^{Cρ²} L₁:=l̃^{-1}L.

So dist(𝐯(p_R),L₁) ≤ Cρ² and dist(𝐯(p_R),S) ≤ Cρ^{c₃} for all R∈𝒦. As 4c₂<(1/50−1/100)η/8, (4.2) gives d(L₁,S)<ρ^{1/100}, so F(p_R,U*) ⊂^{Cρ^{1/100}} S. On the other hand V₁(l)=O_l^{-1}V₁°(l)^⊥ has distance ≤ Cρ^{1/2} from O_l^{-1}V(g)^⊥, so R_eV₁(l) has distance ≤ Cρ^{1/2} from U*^⊥; and F(p_R,R_eV₁(l)) ⊂ L_T(l,R) by (1.5). So F(p_R,U*^⊥) ⊂^{Cρ^{c₃}} S. This contradicts (L5).

(ii) Now we fix R with λ_R ≍ t_n′=ρ. If the claim is false, there are R, S∈𝒮_n and a set 𝒦 of ≥ cρ^{4c₂}t_n^{-δ} elements l such that for l∈𝒦, g=lR∈𝒢, l_n(g)=l, R_n(g)=R, d(L_N(l,R),S) ≤ ρ^{c₃}. Let l∈𝒦, e=p_R−q_l. We have q_l=R(q_g) and q_g−q_R=λ_RO_R^{-1}J(q_l−p_R), so O_RR_{q_g−q_R}=R_eO_R, and by (1.4) R̃F(q_g,W(g))=F(q_l,U*) with U*=R_eO_RW(g). By (4.1) F(q_l,U*) ⊂^{Cρ²} L₂:=R̃L′. So dist(𝐯(q_l),L₂) ≤ Cρ² and, as 𝐯(q_l)∈L_N(l,R), dist(𝐯(q_l),S) ≤ Cρ^{c₃} for all l∈𝒦. By (4.2), d(L₂,S)<ρ^{1/100}, and F(q_l,U*) ⊂^{Cρ^{1/100}} S. By (4.4) V_n(l) has distance ≤ 2ρ^{1/3} from R_eO_RW(g)=U*. So V_n(l)^⊥ has distance ≤ 2ρ^{1/3} from U*^⊥, and as F(q_l,V_n(l)^⊥) ⊂ L_N(l,R), F(q_l,U*^⊥) ⊂^{Cρ^{c₃}} S. This contradicts (L5). ∎

**4.6 End of the proof of Proposition 5.** Omit from 𝒢 the exceptional elements of Lemma 5(ii) for i=1,…,n, of Lemma 6 for i=1,…,n−1, and of Lemma 7. These are at most (2n+1)ρ^{c₂}r^{-δ} elements. Suppose that an element g remains. At every time it is of type T or N. It is not of type T at the time 1, so it is of type N at the time 1. If it is of type N at the time i<n, then it is not of type T at the time i+1, so it is of type N at the time i+1. Hence it is of type N at the time n, a contradiction. So #𝒢 ≤ (2n+1)ρ^{c₂}r^{-δ}, and n ≤ C(n₀). ∎

*Remark (p=1).* The hypothesis p ≥ 2 is used in Case 1 of Lemma 5 and at the end of Lemmas 6 and 7. For d=2 Case 1 is a real alternative: the three-dimensional subspaces there belong to circles, which are not negligible for δ ≤ 1, and on a circle every field of lines that makes a constant angle with the circle is compatible with (4.4). So there one would have to use this angle in the place of the two types. We do not need this, because d=2 is settled by another argument in P402, Theorem 6.

## 5. Proof of Theorem E

Let d=2p ≥ 4, η∈(0,1], and let Γ be normalised with δ=δ_Γ ≥ d/2−1+η=p−1+η.

**5.1 Constants.** Let κ=κ₁(d,η) be the number of (T5), let k₁,ω₀ be the numbers of Proposition 4 for d,η,κ, c₂=η/20000, ω=min(ω₀,c₂/1000), let k,ε₅,ε₆ be the numbers of Proposition 4 for this ω, β=4^{-(k₁+1)}, and ε_b=ε_g=min(ε₅/4,ω/(k+2)). *All these numbers depend only on d and η.* C,c may now depend on Γ and on the function χ in (1.1); "c" in an exponent depends only on d and η. For large T let

 s=T^{-2/3}, τ=T^{-1/(6k+3/4)}, M=τ^{-1/4}, ρ=M^{-1/16}, r=sτ^{2k}.

Then Tsτ^{2k}=M, s=τ^{4k+1/2} ≤ τ, τ=ρ^{64}, r=ρ^{384k+32}. By (T2) it suffices to show ‖B‖ ≤ CT^{-ε}, ε=ε(d,η)>0, for |v₁|,|v₂| ≤ T^{-1/2}.

**5.2 Reduction to one estimate for the numbers π_A.** For a₀∈S_s let B_{a₀}f=B(ψ_{a₀}(·−v₂)^{1/2}f), and let K_{a₀}(x,x′) be the kernel of B_{a₀}B_{a₀}^*. As Σψ_{a₀}=1 on Λ, Bf=Σ_{a₀}B_{a₀}(ψ_{a₀}(·−v₂)^{1/2}f), and

(5.1) ‖B‖² ≤ Σ_{a₀}‖B_{a₀}‖² ≤ (#S_s)^{1/2}(Σ_{a₀}‖B_{a₀}B_{a₀}^*‖²)^{1/2} ≤ Cs^{-δ/2}(Σ_{a₀∈S_s}∫∫|K_{a₀}(x,x′)|²dμ₁(x)dμ₁(x′))^{1/2}.

So it suffices to show

(5.2) Σ_{a₀∈S_s}∫∫|K_{a₀}|²dμ₁dμ₁ ≤ Cs^δM^{-c}.

(In [U] the corresponding bound was proved for each a₀. Here we use the average over a₀.) For a₀∈S_s fix v₀∈Λ with ψ_{a₀}(v₀)≠0 (if there is none, B_{a₀}=0) and let 𝒳 be the set of all (x,x′) with x,x′∈supp μ₁ and |x−v₂−v₀|,|x′−v₂−v₀|∈[c,C]. By [U, (5.7)], whose proof does not use the parity of d,

(5.3) |K_{a₀}(x,x′)|² ≤ Cτ^{-kδ}1_𝒳(x,x′)Σ_{a₁,…,a_k}|S_A(x,x′)|²+Cs^{2δ}T^{-c}, S_A(x,x′)=Σ_BW̃_{AB}∫e^{i⟨𝖽,E_{AB}z⟩}w_{a_k}(z)dμ(z),

A=(a₀,a₁,…,a_k), 𝖽=T(J(x′−v₂−v₀)−J(x−v₂−v₀)), and Σ_BW̃_{AB} ≤ Cs^δτ^{(k−1)δ}∏_j|θ_j|, θ_j=θ_{a_{j−1},a_j}, |θ_j| ≤ 1.

Let ν_A be the image of 1_𝒳μ₁⊗μ₁ under (x,x′)↦ξ=M^{-1}σ_A𝖽, and P_A the image of τ^{-2δ}w_{a_k}(z)w_{a_k}(z′)dμ(z)dμ(z′) under (z,z′)↦u=O_{a_k}(m(z)−m(z′)), m(z)=J(z−q_{a_k}). As in [U, §5], M^{-1}σ_AT ≍ 1, and ν_A,P_A have masses ≤ Cϱ₁^δ on balls of radius ϱ₁ ≤ 1. |ν_A|,|P_A| are the total masses. We call A *good* if the pairs (a_{j−1},a_j), 1 ≤ j ≤ k, have the property of (T5) (that is, [U, (2.4)] with ε_b) and if |θ_j|,|ν_A|,|P_A| ≥ M^{-ε_g} for all j.

*The A that are not good.* We always have |S_A| ≤ (Σ_BW̃_{AB})∫w_{a_k}dμ=(Σ_BW̃_{AB})τ^δ|P_A|^{1/2} ≤ Cs^δτ^{kδ}∏_j|θ_j|·|P_A|^{1/2}. By [U, Proposition 2.3] at most CM^{-ε_bκ}s^{-δ}τ^{-kδ} tuples A contain a pair without the property of (T5). The number of all A is ≤ Cs^{-δ}τ^{-kδ}. So the A that are not good contribute at most

 Cs^{-δ}τ^{-2kδ}(s^δτ^{kδ})²(M^{-ε_bκ}+M^{-2ε_g}+M^{-ε_g}+M^{-ε_g}) ≤ Cs^δM^{-c}

to the sum Σ_{a₀}τ^{-kδ}Σ_{a₁,…,a_k}∫∫_𝒳|S_A|²dμ₁dμ₁.

*The good A.* Let B=(b₁,…,b_k) have the law ⊗_jθ_j/|θ_j| and X_j=O_{a_{j−1}}Z_j(b_j). By the Cauchy–Schwarz inequality in B and Lemma 2(iii) of ALLDIM, as in [U, §5],

(5.4) ∫∫_𝒳|S_A|²dμ₁dμ₁ ≤ C(s^δτ^{kδ})²(𝒥(ν̂_A;X₁,…,X_k;P̂_A)+τ^{3/4}), ν̂_A=ν_A/|ν_A|, P̂_A=P_A/|P_A|.

The X_j∈CO(d) are independent, C₀^{-1} ≤ ‖X_j‖ ≤ C₀. (3.1) holds: for ρ₁∈[M^{-1},M^{-ε_b}] because of (T5) and |θ_j| ≥ M^{-ε_g}, for ρ₁∈[M^{-ε_b},1] because 1 ≤ M^{ε_bκ}ρ₁^κ. (3.2) holds for ν̂_A,P̂_A, because CM^{ε_g}ϱ₁^δ ≤ M^{ε₅}ϱ₁^{p−1+η}. Let π_A be the number π of Proposition 4 for ν̂_A,P̂_A and X₁,…,X_k. By Proposition 4, 𝒥(ν̂_A;X₁,…,X_k;P̂_A) ≤ M^{-ε₆}+(M^{4ω}π_A)^β. We shall prove

(5.5) Σ_{A good}π_A ≤ s^{-δ}τ^{-kδ}M^{-c₂/32} *for large T.*

Then, by Hölder's inequality, Σ_{A good}π_A^β ≤ (Cs^{-δ}τ^{-kδ})^{1−β}(s^{-δ}τ^{-kδ}M^{-c₂/32})^β, and since 4ω ≤ c₂/250, the sum of (5.4) over the good A is ≤ C(s^δτ^{kδ})²s^{-δ}τ^{-kδ}(M^{-ε₆}+M^{-βc₂/64}+τ^{3/4}) ≤ Cs^δτ^{kδ}M^{-c}. With (5.3) we get (5.2). As M is a power of T whose exponent depends only on d and η, Theorem E follows.

**5.3 Planes in ν_A and P_A come from few subspaces.** Call L∈Gr(p+2,d+2) *heavy* if μ{z: dist(𝐯(z),L) ≤ M^{-1/3}} ≥ M^{-2ω}. Let ℒ be a maximal set of heavy subspaces with mutual distances ≥ M^{-7/24}. Then

(5.6) #ℒ ≤ CM^{2ω}.

Indeed, let A_L be the set in the definition. For L≠L₁ in ℒ, (L2) and (T4) give μ(A_L∩A_{L₁}) ≤ C(M^{-1/3+7/24})^{η/8}=CM^{-η/192}. For a finite subset of ℒ with m elements let Σ=Σμ(A_L) ≥ mM^{-2ω}. By the Cauchy–Schwarz inequality Σ² ≤ C(Σ+m²CM^{-η/192}), and m²M^{-η/192} ≤ Σ²M^{4ω−η/192}, 4ω<η/192. So Σ ≤ C.

(5.7) *Let A,B be such that W̃_{AB}≠0, and let g=E_{AB}. Then g≠1, λ_g/r∈[K^{-1},K] with K=K(Γ,k), |p_g−p_{a₀}| ≤ Cs, |q_g−q_{a_k}| ≤ Cτ, and X₁⋯X_kO_{a_k}=ζ(O_g+O(τ)) for the values X_j=O_{a_{j−1}}Z_j(b_j), with a number ζ∈[C^{-1},C].*

*Proof.* Write g=g₀g₁⋯g_{2k}, g_{2j}=a_j, g_{2j−1}=b_j. By ALLDIM, Lemma 2(ii), |p_{g_{i+1}}−q_{g_i}| ≥ c for all i. Let h_i=g_ig_{i+1}⋯g_{2k}. By (1.2) and downward induction, h_i≠1 and |p_{h_i}−p_{g_i}|=λ_{g_i}/|p_{h_{i+1}}−q_{g_i}| ≤ Cλ_{g_i}; so |p_{h_{i+1}}−q_{g_i}| ≥ c/2 at each step, if τ is small. So with e_i=p_{h_{i+1}}−q_{g_i}=p_{g_{i+1}}−q_{g_i}+O(τ)

 O_g=O_{g₀}R_{e₀}O_{g₁}R_{e₁}⋯R_{e_{2k−1}}O_{g_{2k}}, λ_g=∏_iλ_{g_i}∏_i|e_i|^{-2} ≍ sτ^{2k}=r, |p_g−p_{a₀}| ≤ Cs.

The same argument for g^{-1} gives |q_g−q_{a_k}| ≤ Cτ. On the other hand Z_j(b_j)=ζ_jR_{p_{b_j}−q_{a_{j−1}}}O_{b_j}R_{p_{a_j}−q_{b_j}} with ζ_j=‖X_j‖. So X₁⋯X_kO_{a_k}=O_{a₀}Z₁(b₁)O_{a₁}⋯Z_k(b_k)O_{a_k} is ∏ζ_j times the product for O_g, with e_i replaced by p_{g_{i+1}}−q_{g_i}. As v↦R_v is Lipschitz for |v| ≥ c/2, the claim follows. ∎

(5.8) *Let A be good, V∈𝒱(ν̂_A), W∈𝒱(P̂_A), W₁=O_{a_k}^{-1}W. There are L,L′∈ℒ, depending on A,V,W, such that F(p_g,V) ⊂^{ρ⁴} L and F(q_g,W₁) ⊂^{ρ⁴} L′ for all g=E_{AB} with W̃_{AB}≠0.*

*Proof.* There is ξ₀ with ν_A((ξ₀+V)^{(M^{-1/2})}) ≥ M^{-ω−ε_g}. So for some x′ the set of the x with (x,x′)∈𝒳, ξ∈(ξ₀+V)^{(M^{-1/2})}, has μ₁-measure ≥ cM^{-ω−ε_g}. Write x=x₁+v₁, x₁∈Λ. For these x the points J(x−v₂−v₀) lie in the CM^{-1/2}-neighbourhood of one translate of V, by the definition of ξ. *Since |v₁|,|v₂| ≤ T^{-1/2}* and |v₀−p_{a₀}| ≤ Cs ((T1)), the same holds for the points y(x₁)=J(x₁−p_{a₀}). Let z₀ be one of the points x₁, y₀=y(z₀). By (1.6) at the point p_{a₀}, for each of these x₁, with y=y(x₁),

 |y|²𝐯(x₁)=|y|²𝐯(p_{a₀})+D_{p_{a₀}}(y−y₀)+|y₀|²(𝐯(z₀)−𝐯(p_{a₀})),

|y| ≍ 1 and dist(y−y₀,V) ≤ CM^{-1/2}. So dist(𝐯(x₁),L₀) ≤ CM^{-1/2} ≤ M^{-1/3} for L₀=F(p_{a₀},V)+R𝐯(z₀)∈Gr(p+2,d+2). As cM^{-ω−ε_g} ≥ M^{-2ω}, L₀ is heavy, and there is L∈ℒ with d(L₀,L) ≤ M^{-7/24}. By (5.7) and (L4), F(p_g,V) has distance ≤ Cs from F(p_{a₀},V) ⊂ L₀. So F(p_g,V) ⊂^{CM^{-7/24}} L, and CM^{-7/24} ≤ M^{-1/4}=ρ⁴.

In the same way P_A((u₀+W)^{(M^{-1/2})}) ≥ M^{-ω−ε_g} for some u₀. As τ^{-δ}w_{a_k} ≤ C, there is z′ such that the set of all z∈Λ with w_{a_k}(z)≠0, O_{a_k}(m(z)−m(z′))∈(u₀+W)^{(M^{-1/2})} has μ-measure ≥ cM^{-ω−ε_g}. For these z the points m(z)=J(z−q_{a_k}) lie in the M^{-1/2}-neighbourhood of one translate of W₁. The rest is as before, with q_{a_k},W₁ in the place of p_{a₀},V, and |q_g−q_{a_k}| ≤ Cτ ≤ ρ⁸. ∎

**5.4 Proof of (5.5).** Let A be good, V∈𝒱(ν̂_A), W∈𝒱(P̂_A), W₁=O_{a_k}^{-1}W, and let L,L′ be as in (5.8). If ‖P_VX₁⋯X_kP_W‖ ≤ M^{-1/13} for the value B, then by (5.7), since P_W=O_{a_k}P_{W₁}O_{a_k}^{-1},

 ‖P_VO_gP_{W₁}‖ ≤ CM^{-1/13}+Cτ ≤ M^{-1/16}=ρ, g=E_{AB}.

So g satisfies (4.1) with V,W₁, that is, g∈𝒢(L,L′;r,ρ), the set of Proposition 5 for K=K(Γ,k) and n₀=384k+33. The probability of B is ∏_jθ_j({b_j})/|θ_j| ≤ CM^{kε_g}s^{-δ}τ^{-(k−1)δ}W̃_{AB}. Taking the supremum over V,W we get

 π_A ≤ CM^{kε_g}s^{-δ}τ^{-(k−1)δ}Σ_{L,L′∈ℒ}Σ_{B: W̃_{AB}≠0, E_{AB}∈𝒢(L,L′;r,ρ)}W̃_{AB}.

As |P_A| ≥ M^{-ε_g}, ∫w_{a_k}dμ=τ^δ|P_A|^{1/2} ≥ τ^δM^{-ε_g/2}. So Lemma 2(i) of ALLDIM ((Q1)(c)(i) of [U]) gives

 W̃_{AB} ≤ M^{ε_g/2}τ^{-δ}∫W̃_{AB}w_{a_k}dμ ≤ M^{ε_g/2}τ^{-δ}(∫W_{AB}dμ+Cτs^δτ^{2kδ}).

There are ≤ Cs^{-δ}τ^{-2kδ} pairs (A,B). Hence

(5.9) Σ_{A good}π_A ≤ CM^{(k+1)ε_g}s^{-δ}τ^{-kδ}Σ_{L,L′∈ℒ}(τ+Σ_{g∈𝒢(L,L′;r,ρ)}w(g)), w(g)=Σ_{(A,B): W̃_{AB}≠0, E_{AB}=g}∫W_{AB}dμ.

*w(g) ≤ Cr^δ.* Summing the formula of words in (T1) over a₀ we have ∫Fdμ=Σ_{A,B}∫F(E_{AB}z)W_{AB}(z)dμ(z) for all F ≥ 0. The part of the right side with E_{AB}=g is ≤ ∫Fdμ=∫F(gz)|g′(z)|^δdμ(z), because μ is conformal of dimension δ. This holds for all F, so Σ_{(A,B):E_{AB}=g}W_{AB}(z) ≤ |g′(z)|^δ for μ-almost all z. If W̃_{AB}≠0, E_{AB}=g and W_{AB}(z)≠0, then w_{a_k}(z)≠0, |z−q_{a_k}| ≥ c, hence |z−q_g| ≥ c by (5.7) and |g′(z)| ≤ Cr.

By Proposition 5, #𝒢(L,L′;r,ρ) ≤ Cρ^{c₂}r^{-δ}=CM^{-c₂/16}r^{-δ}. With (5.6) and (k+1)ε_g ≤ ω, (5.9) gives

 Σ_{A good}π_A ≤ CM^{ω+4ω}s^{-δ}τ^{-kδ}(τ+M^{-c₂/16}) ≤ s^{-δ}τ^{-kδ}M^{-c₂/32}

for large T, because 5ω ≤ c₂/200 and τ=M^{-4}. This is (5.5). ∎

*Order of the constants.* The number k, and so the ratio n₀ of the scales log r/log ρ, depends on ω, and ω depends on c₂. This is no circle, because c₂ in Proposition 5 does not depend on n₀.

## 6. Proofs of the corollaries

**Proof of Corollary 1.** Let m=⌊(d−1)/2⌋. By [U, Lemma 6.2], e(Γ) ≥ 0 always. If 0<δ ≤ m, then d ≥ 3, and by ALLDIM, Theorem D(b), for every η′>0 there is a normalised Γ with δ_Γ=δ such that no exponent larger than d/2−δ+η′ is admissible; so e(Γ) ≤ η′, and e_*(d,δ)=0.

Now let η∈(0,1] and m+η ≤ δ_Γ<d. We need a positive lower bound for e(Γ) that depends only on d and η.
- d=1, m=0. By Selberg's lemma Γ has a torsion-free subgroup of finite index that preserves the orientation; it has the same limit set and the same exponent. By Bourgain–Dyatlov, arXiv:1704.02909v2, proof of Theorem 1 (last subsection of the paper's section on the fractal uncertainty principle), Λ_Γ satisfies the FUP with exponent 1/2−δ_Γ+ε₁/4, where ε₁>0 is the number of their Theorem 2; it depends only on δ_Γ and can be chosen as an increasing function of δ_Γ (remark 3 after Theorem 2). So e(Γ) ≥ ε₁(η)/4.
- d=2, m=0. After passing to the orientation preserving subgroup, P402, Theorem 6(a), applies with δ₀=min(η,1/2).
- d ≥ 3 odd, m=(d−1)/2: [U, Theorem U].
- d ≥ 4 even, m=d/2−1: Theorem E.

This proves the second statement (for η>1 use η=1). For δ>m apply it with η=min(1,δ−m) to get e_*(d,δ)>0. ∎

**Proof of Corollary 2.** For η∈(0,1] let ε(d,η)∈(0,½] be a lower bound for e(Γ) as in Corollary 1.
(a) As δ_Γ ≤ d/2<d, Λ_Γ≠S^d and we may normalise Γ. By Dyatlov–Zahl, arXiv:1504.06589v3, Theorem 3 (see [U, (Q8)]; there also groups with orientation reversing elements are discussed), i(Γ) ≥ e(Γ) ≥ ε(d,η).
(b) Let η₀=1/4 for odd d and η₀=3/4 for even d, so that ⌊(d−1)/2⌋+η₀=d/2−1/4. Let ε(d)=½ε(d,η₀) ≤ 1/4. If δ_Γ<d/2−1/4, then the resolvent is holomorphic in {Im λ>−1/4} ⊃ {Im λ>−ε(d)}. If d/2−1/4 ≤ δ_Γ ≤ d/2+ε(d), then δ_Γ<d, and the FUP holds with the exponent d/2−δ_Γ+ε(d,η₀) ≥ ε(d)>0; use the same theorem of Dyatlov and Zahl. ∎

**Proof of Corollary 3.** It is enough to consider a value p that p_n takes for infinitely many n, and only these n. Let S_n be the round p-sphere containing Λ_{Γ_n}. By [U, (Q8)], e(Γ_n) ≤ i(Γ_n)→0, and by [U, (7.1)], e(Γ_n)=β_{S_n}^\*(Λ_{Γ_n})−(p/2−δ). If Λ_{Γ_n}=S_n, then δ=p and e(Γ_n) ≥ p/2 by [U, Corollary 2(i)], which is possible only for finitely many n. For the other n, by [U, Lemma 7.1], the group Γ_n|\_{S_n} ⊂ Isom(H^{p+1}) is non-elementary and convex cocompact with limit set Λ_{Γ_n}≠S_n and exponent δ, p ≥ 1. We normalise it. Then e(Γ_n)=e(Γ_n|\_{S_n}) ≥ e_\*(p,δ). If δ>⌊(p−1)/2⌋, the right side is a positive constant by Corollary 1 in dimension p, a contradiction. So δ ≤ ⌊(p−1)/2⌋ ≤ ⌊(d−1)/2⌋. ∎

(In particular p_n ≥ 3 for all large n. By [U, Corollary 3] also the sphere exponents α_{S_n}(Γ_n) tend to 0.)

## 7. What this does and does not settle

**Settled.** (1) For the fractal uncertainty principle of limit sets of convex cocompact groups the question "can the gain over d/2−δ depend only on δ and d?" is answered in every dimension d and for every δ: yes if and only if δ>⌊(d−1)/2⌋. (2) For ⌊(d−1)/2⌋<δ ≤ d/2 the improvement of the essential spectral gap is bounded below by a positive function of δ and d.

**Not settled.** (1) *The gap for 0<δ ≤ ⌊(d−1)/2⌋, d ≥ 3* (for example d=3, δ ≤ 1; but this case was settled later: for d=3 the improvement of the gap depends only on δ, for every δ>0, see `NOTE-GAP-DIMENSION-THREE.md`; for d=4 it depends only on δ, for every δ>0, see `NOTE-GAP-DIMENSION-FOUR.md`; and for d ≥ 5 and δ>⌊(d−2)/3⌋ it depends only on d and δ, see `NOTE-GAP-ABOVE-OBSTRUCTION.md` (31 December 2026), and for δ>⌊(d−3)/2⌋ also `NOTE-GAP-ODD-DIMENSIONS.md` for odd d and `NOTE-GAP-EVEN-DIMENSIONS.md` for even d). By ALLDIM, Theorem D(b), the uncertainty principle cannot give a uniform improvement there. This does not show that the improvement of the gap degenerates. We know no family of groups along which it degenerates and no proof that there is none; Corollary 3 and [U, Corollaries 2 and 3] describe what such a family would have to look like.
(2) The numbers ε(d,η) are not explicit. The proofs use the constants of the sum-product theorem of He and de Saxcé.
(3) For δ_Γ ≥ d/2+ε(d,η) Theorem E is trivial, because β_d^*(Λ_Γ) ≥ 0 always ([U, Lemma 6.2]). Its content lies in d/2−1+η ≤ δ_Γ<d/2+ε(d,η).
(4) Only limit sets are treated. For the Fourier transform the analogous statement is false for d=2p and sets of dimension p, because of pairs of orthogonal p-dimensional subspaces (Example 6.1 in the survey of *Dyatlov*, arXiv:1903.02599v2, who notes that the example does not carry over to the phase log|x−y| and conjectures an uncertainty principle for this phase and porous sets in dimension 2; the example is also in Backus–Leng–Tao, see §8). The proof of Theorem E uses the group in §4 (factorisation of the elements) and in (T5).

## 8. What is new and what is due to others

**New, as far as we know:** Theorem E and Corollary 1 for even d ≥ 4; Corollary 2 for even d ≥ 4 (for Corollary 2(b) see also Peng–Wu on closed manifolds below); the sharper form of Corollary 3. In the proof: Proposition 1(b) (the growth of dimension beyond p can stop only if the *original* measure has a large part near an affine p-plane), Propositions 3 and 4 (pairs of planes), and Proposition 5 (few elements of Γ map tangent spaces of one p-sphere to normal spaces of another one).

**Due to others** (details in [U, §9] and ALLDIM, §11). *Bourgain–Dyatlov*: d=1, the scheme of proof, and the idea that the gain can depend on δ only. *He*, *He–de Saxcé*: the sum-product theorem and approximate rings, which enter through (T6) and (T7). *Balog, Szemerédi, Gowers, Plünnecke, Ruzsa* (his covering argument is Step 5 of Proposition 1), *Bourgain–Gamburd*: the growth argument. *Dyatlov–Zahl*: the uncertainty principle and its consequence for the gap. *Khalil*, arXiv:2305.00527, and *Baker–Khalil–Sahlsten*, arXiv:2407.16699v3: flattening of measures and gaps in all dimensions, with constants that depend on the non-concentration near affine hyperplanes. *Cladek–Tao*, arXiv:2012.02747v4: uncertainty principles for regular sets in odd dimensions near δ=d/2, with a gain that depends on the regularity constant. *Peng–Wu*, doi:10.5281/zenodo.25736469, v1.0.1 (29 December 2026): a gap for every non-elementary convex cocompact manifold of dimension ≥ 3 with Λ_Γ≠S^d, with an explicit improvement that depends on the regularity constant and on the directional spread of the limit set, but not only on δ and d. *Peng–Wu*, *A uniform gap above half entropy for quantum limits on closed hyperbolic manifolds*, doi:10.5281/zenodo.25677508, version 2.0.0 (27 December 2026): quantum limits on closed hyperbolic manifolds. The deterministic part of their proof (§§2.4–9) concerns two sets with covering exponents close to d/2 and the phase log|x−y|. An auditor of this text observed that, applied to Λ_Γ, it would give a gain that depends only on d for |δ_Γ−d/2| ≤ c(d), and so Corollary 2(b). This is not stated there, and we have not checked the proof. Not covered are Theorem E for δ_Γ<d/2−c(d), Corollary 1 and Corollary 2(a). *Backus–Leng–Tao*, arXiv:2302.11708v3: the uncertainty principle under a nonorthogonality condition, and a gap for all Zariski dense groups in every dimension, with an improvement that depends on δ, the regularity constant and the nonorthogonality constant. The first gaps beyond d/2−δ are due to *Naud* (surfaces) and *Stoyanov* (higher dimensions); see P402, §11. *Li–Zhang*, arXiv:2612.01951v1: a discrete analogue with pairs of orthogonal affine subspaces. The coding and the matrices Z(b;y,x) are those of ALLDIM.

**Search** (30 December 2026): arXiv listings for "fractal uncertainty principle", "convex cocompact" with "resonances", "Patterson–Sullivan" with "uniform", "uncertainty principle" with "limit set", in addition to the search described in [U, §9]. No statement about a gain for limit sets that depends only on δ was found for d ≥ 3. An auditor searched again on the same day, with the same result (`AUDIT-B-EVEN-DIMENSIONS.md`, Section 6). Baker, Khalil and Sahlsten write that an improvement independent of the non-concentration constant "remains open in higher dimensions".

**Checks.** The script `checks/even-dimensions/even_check.py` tests the exact identities (1.2)–(1.7) in floating-point arithmetic for d=4,6 (errors below 10^{-13}), and the statement about the four lines in Case 1 of Lemma 5 for d=4 (1056 numerical solutions of R_êV₁=V₂′ for random V₁,V₂′; the largest angle to the predicted lines was 2·10^{-6}). This is no part of the proofs.
