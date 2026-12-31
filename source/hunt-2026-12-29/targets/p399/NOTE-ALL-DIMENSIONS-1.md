*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build): the uncertainty principle for points that follow round spheres, in every dimension. The audit `AUDIT-1-ALL-DIMENSIONS.md` is about this text (sha256 of the original file: 6701098b8a6eb6c64ecae950651281c7d12a75cea141283909ab0fc94fe48117; only the line under the title, the line "Verdict", names of files and the credits in Sections 0, 1, 11 and 12 are changed here). Its corrections are not carried out in this note. The paper `papers/p399-essential-gap-convex-cocompact-hyperbolic-manifolds.pdf` contains a shorter proof of the same theorem in Section 9, and the complete proof of the spectral gap with all corrections. The proof is unrefereed and has not been checked by a human. The programs named in Section 13 are not published.*

# An uncertainty principle for points that follow round spheres at almost all scales, in every dimension (Theorem I^d)

30 December 2026.

Verdict: complete proof of Theorem I^d, for every d ≥ 2, spheres of all dimensions 1,…,d−1 and every locally finite Γ-invariant family of round spheres in Λ. The combinatorial lemma is true in every dimension. Strata (intersections of spheres), transversality and bounds for degenerate sets are not needed.

## 0. Result

**Setting.** d ≥ 2. Γ ⊂ Isom(ℍ^{d+1}) is a non-elementary convex cocompact group with limit set Λ ≠ ℝ^d∪{∞}, conjugated such that ∞∉Λ; so Λ ⊂ ℝ^d is compact. 𝓜 is a family of round spheres in ℝ^d with

(M1) each S∈𝓜 is a round sphere of some dimension p(S)∈{1,…,d−1}, S ⊂ Λ, and γS∈𝓜 for γ∈Γ;
(M2) each compact subset of ℍ^{d+1} meets hull(S) for only finitely many S∈𝓜.

(The intended family is the set of all maximal round spheres of dimension ≥1 in Λ, or another family that suffices for the complementary class; for d=2 the set of all round circles in Λ. (M2) is a hypothesis here. 𝓜=∅ is allowed.) R(S) is the radius of S. For W,ν>0 a point x∈ℝ^d is *(W,ν)-spherical at scale ρ* if there is S∈𝓜 with dist(x,S) ≤ Wρ and R(S) ≥ ρ/ν. For 0 ≤ α<1, 0<h<1 let

 𝒳_h(W,ν,α) = set of all x∈ℝ^d that are (W,ν)-spherical at all dyadic scales ρ=2^{-i}∈[h,1], with at most α·log₂(1/h) exceptions.

For χ∈C_c^∞(ℝ^d×ℝ^d) that vanishes near the diagonal let B_χ(h)f(x)=(2πh)^{-d/2}∫|x−y|^{2i/h}χ(x,y)f(y)dy.

**Theorem I^d.** *There are ε₁,ε₂∈(0,1), which depend only on Γ and 𝓜, such that the following holds with the absolute constant c₀=10^{-9}. If Wν ≤ ε₁ and 0 ≤ α ≤ ε₂, then for every χ∈C_c^∞(ℝ^d×ℝ^d) that vanishes near the diagonal there is a constant M_χ=M(Γ,𝓜,W,ν,α,χ) such that*

 ‖1_{𝒳_h(W,ν,α)}B_χ(h)1_{𝒳_h(W,ν,α)}‖_{L²→L²} ≤ M_χh^{c₀}, 0<h<1.

**Remarks.**
1. For d=2 another proof, for the family of all round circles in Λ, is in Sections 5 to 7 of `NOTE-3-MANIFOLDS.md`. The proof below is simpler than the one given there: it uses no information about the intersections of the circles.
2. (W,ν)-spherical at scale ρ is the same as (1,Wν)-spherical at scale Wρ. A bound on Wν is needed (otherwise every point of Λ may be spherical at every scale). "κ-spherical" in the second note is the case W=κ, ν=1; so one needs κ ≤ ε₁. Order of the choices: Γ,𝓜; then W,ν with Wν ≤ ε₁; then α=ε₂.
3. The points of 𝒳_h need not lie in Λ(h). So the theorem also covers the points of Λ(C₁h^ρ), ρ<1 near 1, that are spherical at all but α′log₂(1/h) scales in [h^ρ,1]: they lie in 𝒳_h(W,ν,α′+1−ρ).
4. ε₁, ε₂, c₀ do not depend on χ. On the sphere S^d with the chordal distance the kernel differs only by unimodular factors and Jacobians (stereographic projection from a point outside Λ).

**Idea.** As for d=2 the operator is written as a product of ≤ log_K(1/h) steps with sharp cut-offs to K-adic cubes; each step has norm ≤ const (independent of K), and we may sum over all const^{log_K(1/h)} patterns "which spheres are followed at which levels". A gain K^{-cw} in a window of w levels, in which x follows S and y follows S′, comes from one direction only: if the points y lie near a hyperplane with normal ν′, then the function of x is band-limited in the direction ν′ (in suitable coordinates), so it cannot concentrate on a set that is thin in this direction. An exact formula shows that S itself is thin in such a direction unless a certain angle θ_{S,S′}(x,y) is small, and that {x∈S: θ_{S,S′}(x,y) ≤ ε} is always contained in a thin slab. So every window gains in which θ is not small, or in which one of the two spheres is young. If a maximal window has no gain, S (or S′) is old, and the levels just before (or after) the window lie in maximal windows that start (or end) at the birth of a sphere; these gain.

## 1. Conventions

q:=10⁶. **X ≲ Y** and X=O(Y) mean |X| ≤ const·Y with a constant that depends only on Γ and 𝓜 (and d); it never depends on K, W, ν, α, χ, h or on levels. K=2^k is chosen large in terms of Γ,𝓜; then ε₁,ε₂; then W,ν,α,χ; then h. M_χ, M_{χ,K} are constants that may depend on the indices (M_χ on everything except h) and may change from line to line.

R_Γ:=2+sup_{z∈Λ}|z|; so R(S) ≤ R_Γ for S∈𝓜. We take K ≥ R_Γ.

*Cubes* are half-open with sides parallel to the axes; for a cube Q with side s, tQ is the concentric cube with side ts, and Q^♯:=100d·Q. If Q ⊂ Q′ belong to nested grids, then 3Q ⊂ 3Q′. A point of Q and a point of 3Q have distance ≤ 2√d·s.

*Phase.* Φ(x,y)=2log|x−y|. For x≠y let ι_y(x)=(x−y)/|x−y|², e=(x−y)/|x−y|, and let R_e=I−2e⊗e be the reflection in e^⊥. Then

(1.1) ∇_yΦ(x,y)=−2ι_y(x), ∇_xΦ(x,y)=−2ι_x(y), Dι_y(x)=|x−y|^{-2}R_e;
(1.2) |∇_x(Φ(x,y₁)−Φ(x,y₂))|=2|y₁−y₂|/(|x−y₁||x−y₂|), and the same with x,y exchanged;
(1.3) |∂_x^β(Φ(x,y₁)−Φ(x,y₂))| ≲_β |y₁−y₂| for |β| ≥ 1 if |x−y| ≥ c_Γ/4 for all y in the segment [y₁,y₂]; the same with x,y exchanged.

((1.2) follows from ∇_xΦ(x,y)=2(x−y)/|x−y|² and |v/|v|²−w/|w|²|=|v−w|/(|v||w|). c_Γ is defined in Lemma 5.)

## 2. Spheres and the angle function

**2.1 Functions vanishing on a sphere.** Consider the functions g(x)=a|x|²+2⟨b,x⟩+c (a,c∈ℝ, b∈ℝ^d) with the symmetric bilinear form [g,g′]=⟨b,b′⟩−½(ac′+a′c), and put n_g(x)=ax+b=½∇g(x). We have g(x₁)=g(x)+2⟨n_g(x),x₁−x⟩+a|x₁−x|². The form is invariant under translations (g(·+z) has the coefficients a, b+az, g(z); insert and expand). For a round sphere S let 𝒱_S be the space of these functions that vanish on S. We call g∈𝒱_S *normalised* if [g,g]=1.

**Lemma 1.** *Let S={z+Rω: ω∈P, |ω|=1}, P a linear subspace of dimension p+1.*
(i) *[·,·] is positive definite on 𝒱_S. For x∈S the map g↦n_g(x) is a linear isometry from (𝒱_S,[·,·]) onto the normal space N_xS=(T_xS)^⊥. If g is normalised, then its leading coefficient satisfies |a| ≤ 1/R.*
(ii) *D_S(y):=max{|g(y)|: g∈𝒱_S normalised} = dist(y,S)·maxdist(y,S)/R, where maxdist(y,S)=max_{x∈S}|x−y|.*
(iii) *If x₀,x₁∈S and ν∈N_{x₀}S, |ν|=1, then |⟨x₁−x₀,ν⟩| ≤ |x₁−x₀|²/(2R).*

*Proof.* Let z=0. g vanishes on S iff aR²+2R⟨b,ω⟩+c=0 for all unit ω∈P, i.e. b⊥P and c=−aR². So 𝒱_S={a(|x|²−R²)+2⟨b,x⟩: a∈ℝ, b∈P^⊥} and [g,g]=|b|²+a²R². This proves the first and the last claim in (i). For x∈S, |n_g(x)|²=|ax+b|²=a²R²+|b|²=[g,g], and n_g(x) runs through ℝx⊕P^⊥=N_xS.
(ii) Write y=y₁+y₂, y₁∈P, y₂∈P^⊥. Then g(y)=(aR)(|y|²−R²)/R+2⟨b,y₂⟩, so D_S(y)²=(|y|²−R²)²/R²+4|y₂|² and
 R²D_S(y)²=(|y|²+R²)²−4R²|y₁|²=(|y|²+R²−2R|y₁|)(|y|²+R²+2R|y₁|)=dist(y,S)²·maxdist(y,S)².
(iii) Take the normalised g∈𝒱_S with n_g(x₀)=ν. Then 0=g(x₁)=2⟨ν,x₁−x₀⟩+a|x₁−x₀|². ∎

**2.2 The angle function.** For round spheres S,S′ and x∈S, y∈S′, x≠y let

(2.1) θ_{S,S′}(x,y)=max{|⟨ν,R_eν′⟩|: ν∈N_xS, ν′∈N_yS′, |ν|=|ν′|=1}∈[0,1], e=(x−y)/|x−y|.

θ_{S,S′}(x,y)=θ_{S′,S}(y,x). (R_eN_yS′ is the orthogonal complement of the image of T_yS′ under the mixed Hessian of Φ. If p(S)+p(S′) ≤ d−1, then θ=1, since dim N_xS+dim R_eN_yS′ ≥ d+1. For circles in the plane θ is |x−y|² times the function |θ_{C,C′}| that was used for d=2.)

**Lemma 2.** *Let x∈S, y∈S′, x≠y, g∈𝒱_S, g′∈𝒱_{S′}, and let a′ be the leading coefficient of g′. Then*

(2.2) ⟨n_g(x),R_en_{g′}(y)⟩=[g,g′]+g(y)g′(x)/(2|x−y|²);
(2.3) g′(x)/|x−y|²=2⟨n_{g′}(y),ι_y(x)⟩+a′.

*(2.3) holds for all x≠y and needs only g′(y)=0.*

*Proof.* Let ξ=x−y. From g(x)=0, g′(y)=0 we get g(y)=−2⟨n_g(x),ξ⟩+a|ξ|² and g′(x)=2⟨n_{g′}(y),ξ⟩+a′|ξ|²; the second formula is (2.3). So
 ⟨n_g(x),R_en_{g′}(y)⟩=⟨n_g(x),n_{g′}(y)⟩−(a|ξ|²−g(y))(g′(x)−a′|ξ|²)/(2|ξ|²)
 =⟨n_g(x),n_{g′}(y)⟩−½ag′(x)−½a′g(y)+½aa′|ξ|²+g(y)g′(x)/(2|ξ|²).
Inserting n_g(x)=ax+b, n_{g′}(y)=a′y+b′, g′(x)=a′|x|²+2⟨b′,x⟩+c′, g(y)=a|y|²+2⟨b,y⟩+c, all terms of the first four summands that contain x or y cancel (use |ξ|²=|x|²+|y|²−2⟨x,y⟩), and ⟨b,b′⟩−½ac′−½a′c=[g,g′] remains. ∎

**Lemma 3 (small θ confines x to a slab).** *Let S,S′ be round spheres, y∈S′, y∉S, g′∈𝒱_{S′} normalised and ν′=n_{g′}(y). There is λ∈ℝ (depending on S,S′,y,g′) such that*

 |⟨ν′,ι_y(x)⟩−λ| ≤ θ_{S,S′}(x,y)/D_S(y) *for all x∈S.*

*Proof.* Let g∈𝒱_S be normalised with |g(y)|=D_S(y)>0. By (2.1), Lemma 1(i), (2.2) and (2.3)
 θ_{S,S′}(x,y) ≥ |⟨n_g(x),R_en_{g′}(y)⟩|=|[g,g′]+g(y)(⟨ν′,ι_y(x)⟩+a′/2)|.
Divide by |g(y)| and put λ=−a′/2−[g,g′]/g(y). ∎

By symmetry the same holds with (x,S) and (y,S′) exchanged.

**Lemma 4 (continuity).** *Let R(S),R(S′) ≤ R_Γ, x,x₁∈S, y,y₁∈S′, and |x−y|,|x₁−y₁| ≥ c_Γ/4. If g∈𝒱_S is normalised, then |n_g(x)−n_g(x₁)| ≤ |x−x₁|/R(S). Moreover |θ_{S,S′}(x,y)−θ_{S,S′}(x₁,y₁)| ≲ |x−x₁|/R(S)+|y−y₁|/R(S′).*

*Proof.* n_g(x)−n_g(x₁)=a(x−x₁) and |a| ≤ 1/R(S). By Lemma 1(i) θ is the maximum over normalised g∈𝒱_S, g′∈𝒱_{S′} of |⟨n_g(x),R_en_{g′}(y)⟩|; e depends on (x,y) in a Lipschitz way, and 1 ≤ R_Γ/R(S). ∎

## 3. Local finiteness and normalisation

hull(S) ⊂ ℍ^{d+1}=ℝ^d×(0,∞) is the (p+1)-dimensional hemisphere over S. Γ acts cocompactly on hull(Λ): hull(Λ) ⊂ Γ𝒟₀ with 𝒟₀ compact.

**Lemma 5.** *There are N₀∈ℕ and c_Γ∈(0,1/2], depending only on Γ,𝓜, such that:*
(a) *if Q is a cube with side s∈(0,1], then at most N₀ spheres S∈𝓜 satisfy R(S) ≥ s and S∩3Q≠∅;*
(b) *for x≠y in Λ there is γ∈Γ with |γx−γy| ≥ c_Γ.*

*Proof.* (a) Let x₁=z+Rω∈S∩3Q, R=R(S) ≥ s, z the centre of S. The point (z+(R²−s²)^{1/2}ω,s) lies on hull(S), and |x₁−z−(R²−s²)^{1/2}ω|=R−(R²−s²)^{1/2} ≤ s. So hull(S) meets the ball of radius D(d) about w=(x_Q,s), x_Q the centre of Q. If there is such an S, then w has distance ≤ D(d) from hull(Λ), and an element of Γ maps w into the D(d)-neighbourhood of 𝒟₀. As S↦γS is a bijection of 𝓜, (M2) gives the bound. (b) Some γ∈Γ maps a point of the geodesic from x to y into 𝒟₀; if t₀ is the minimal height of 𝒟₀, then |γx−γy| ≥ 2t₀. ∎

**Lemma 6 (reduction).** *Suppose that there are ε₁′,ε₂′∈(0,1), depending only on Γ,𝓜, such that the conclusion of Theorem I^d holds whenever Wν ≤ ε₁′, α ≤ ε₂′ and |x−y| ≥ c_Γ/2 on supp χ. Then Theorem I^d holds with ε₁=ε₁′/20, ε₂=ε₂′/2.*

*Proof.* Let Wν ≤ ε₁, α ≤ ε₂, χ=0 for |x−y|<δ. For small h each x∈𝒳_h=𝒳_h(W,ν,α) is spherical at one of the scales in [h,2h^{1/2}], so dist(x,Λ) ≤ 2Wh^{1/2}. For (x₀,y₀) in the compact set E={(x,y)∈Λ²: |x−y| ≥ δ/2} choose γ∈Γ by Lemma 5(b) and r∈(0,1) such that γ^{-1}∞ has distance ≥ 16r from x₀ and y₀, the conformal factor |γ′| varies by a factor ≤√2 on each of B(x₀,8r), B(y₀,8r), and |γx−γy| ≥ c_Γ/2 for x∈B(x₀,8r), y∈B(y₀,8r). Finitely many products B(x_i,r_i)×B(y_i,r_i) cover E and hence {|x−y| ≥ δ, dist(x,Λ),dist(y,Λ) ≤ η} for some η>0. With a partition of unity, χ=Σχ_i on this set, 1_{𝒳_h}B_χ1_{𝒳_h}=Σ_i1_{𝒳_h}B_{χ_i}1_{𝒳_h} for small h. Fix i and drop it. Since |x−y|=|γ′(x)|^{-1/2}|γ′(y)|^{-1/2}|γx−γy|, the isometries f̃(γy)=f(y)|γ′(y)|^{-d/2−i/h} (input) and F̃(γx)=F(x)|γ′(x)|^{-d/2+i/h} (output) transform B_{χ_i} into B_{χ̃}, χ̃(γx,γy)=χ_i(x,y)(|γ′(x)||γ′(y)|)^{-d/2}, and |x̃−ỹ| ≥ c_Γ/2 on supp χ̃. We show γ(𝒳_h∩B(x₀,r)) ⊂ 𝒳_h(W,20ν,ε₂′) for small h (and the same for y₀); as 20Wν ≤ ε₁′ this proves the lemma.
 Let x∈𝒳_h∩B(x₀,r) be spherical at the dyadic scale ρ: S∈𝓜, p₁∈S, |x−p₁| ≤ Wρ, R(S) ≥ ρ/ν, and suppose Wρ ≤ r, ρ/ν ≤ 8r. Let q₀=γ^{-1}∞ and l=min(R(S),|p₁−q₀|) (l=R(S) if γ∞=∞, when γ is a Euclidean isometry); so l ≥ ρ/ν. As p(S) ≥ 1, S contains a point p₂ with |p₁−p₂|=l. Then |p₂−q₀| ≤ 2|p₁−q₀|, so |γ′(p₂)| ≥ |γ′(p₁)|/4 (|γ′(p)| is a constant times |p−q₀|^{-2}). Hence 2R(γS) ≥ |γp₁−γp₂|=|γ′(p₁)γ′(p₂)|^{1/2}l ≥ ½|γ′(p₁)|ρ/ν. With λ₀=|γ′(x₀)| we get R(γS) ≥ λ₀ρ/(6ν) and |γx−γp₁| ≤ √2λ₀Wρ. Let 2^m be the power of 2 with 2^{m−1}<√2λ₀ ≤ 2^m and ρ̃=2^mρ ≤ 2√2λ₀ρ. Then dist(γx,γS) ≤ Wρ̃ and R(γS) ≥ ρ̃/(20ν). So γx is (W,20ν)-spherical at the scale ρ̃. The number of ρ̃∈[h,1] for which ρ=2^{-m}ρ̃ is not in [h,1] or violates the two conditions is bounded independently of h. So γx has ≤ αlog₂(1/h)+O_{χ,W,ν}(1) ≤ ε₂′log₂(1/h) exceptional scales. For h not small the theorem is trivial. ∎

From now on: **|x−y| ≥ c_Γ/2 on supp χ**, Wν ≤ ε₁′, α ≤ ε₂′ (chosen in Section 6), 𝒳=𝒳_h(W,ν,α), and h is so small that 𝒳 ⊂ B(0,R_Γ−1). 𝒳 is a Borel set.

## 4. Block estimates

In this section A and B′ are cubes in B(0,R_Γ) with sides a and b′, a,b′ ≤ c₄ with a small c₄=c₄(Γ,𝓜)∈(0,1), L ≥ 2 is an integer and h=ab′/L. A is divided into L^d cubes A′ of side a′=a/L, B′ into L^d cubes B of side b=b′/L; so ab=a′b′=h. y_B,y_{B′} are the centres. We assume c_Γ/4 ≤ |x−y| ≤ 2R_Γ for x∈A^♯, y∈B′^♯. For y∈B′^♯ the map ι_y is a diffeomorphism of A^♯ onto its image; all its derivatives and those of its inverse are O(1), and (c₄ small) the preimage of a segment between two points of ι_y(A) lies in A^♯. The same holds for ι_x, x∈A^♯, on B′^♯.

**Lemma 7 (almost orthogonality).** (a) *Let y₀∈B′^♯, φ_B(x)=(Φ(x,y_B)−Φ(x,y₀))/h, let p_B be functions with |∂^βp_B| ≤ 1 on A^♯ and η∈C_c^∞(A^♯) with |∂^βη| ≤ C_ηa^{-|β|}, |β| ≤ d+1. Then ∫|ηΣ_Bc_Bp_Be^{iφ_B}|²dx ≲_{C_η} a^dΣ_B|c_B|².*
(b) *Let x₀∈A^♯, φ^x(y)=(Φ(x,y)−Φ(x₀,y))/h, |∂_y^βp(x,y)| ≤ 1 for x∈A, y∈B′^♯, η∈C_c^∞(B′^♯) with |∂^βη| ≤ C_ηb′^{-|β|}, |β| ≤ d+1. Then ∫|η(y)∫_Ap(x,y)e^{-iφ^x(y)}F(x)dx|²dy ≲_{C_η} h^d∫_A|F|²dx.*

*Proof.* (a) The left side is Σc_{B₁}c̄_{B₂}∫η²p_{B₁}p̄_{B₂}e^{iψ}dx, ψ=(Φ(x,y₁)−Φ(x,y₂))/h, y_i=y_{B_i}. By (1.2), (1.3) |∇ψ| ≳ D:=|y₁−y₂|/h and |∂^βψ| ≲ D for |β| ≥ 1. d+1 integrations by parts with the vector field ∇ψ/|∇ψ|²=O(1/D) show that the integral is ≲ a^dmin(1,(aD)^{-d−1}) (a ≤ 1), and aD=|y₁−y₂|/b. The y_B form a grid of mesh b; use Schur's test. (b) The left side is ∫∫F(x)F̄(x₁)k(x,x₁)dxdx₁, and in the same way |k(x,x₁)| ≲ b′^dmin(1,(b′|x−x₁|/h)^{-d−1}), ∫|k(x,x₁)|dx₁ ≲ b′^d(h/b′)^d=h^d. ∎

**The operator of a step.** Let N=⌊d/2⌋+1+2d and ‖v‖\_A²=Σ_{|β|≤N}a^{2|β|}∫_A|∂^βv|²dx for v∈H^N(A). Given m(A′,B)∈{0,1} let

(4.1) T:(v_B)\_B↦(v′\_{A′})\_{A′}, v′\_{A′}=Σ_Bm(A′,B)g_Bv_B|\_{A′}, g_B(x)=exp(i(Φ(x,y_B)−Φ(x,y_{B′}))/h),

with the norms ‖(v_B)‖²=Σ_B‖v_B‖\_A², ‖(v′\_{A′})‖²=Σ_{A′}‖v′\_{A′}‖²_{A′} (a′ in place of a). For x∈A let A′(x) be the cube A′ that contains x, and let N(m) be the smallest number such that

(4.2) (∫_A|Σ_Bm(A′(x),B)c_Bg_B(x)|²dx)^{1/2} ≤ N(m)a^{d/2}(Σ_B|c_B|²)^{1/2} for all numbers c_B.

**Lemma 8.** *‖T‖ ≲ N(m)+L^{-d}. If m(A′,B)=m₁(A′)m₂(B), then N(m) ≲ 1 and ‖T‖ ≲ 1. The constants do not depend on L.*

*Proof.* The second claim follows from the first and Lemma 7(a) (y₀=y_{B′}, p_B=1, η=1 on A). By (1.3), |∂^βφ_B| ≲ b′/h=1/a′ for φ_B=(Φ(·,y_B)−Φ(·,y_{B′}))/h, |β| ≥ 1. So a′^{|β|}∂^βg_B=p_{β,B}g_B, where p_{β,B} is a polynomial in a′^{|κ|}∂^κφ_B, 1 ≤ |κ| ≤ |β|, and has bounded derivatives. Hence a′^{|β|}∂^βv′\_{A′} is a combination with bounded coefficients of the functions S_γ=Σ_Bm(A′,B)g_Bw_B, γ ≤ β, with w_B=L^{-|γ|}p_{β−γ,B}a^{|γ|}∂^γv_B. Put s₀=⌊d/2⌋+1.
 If |γ|>N−s₀=2d, then Cauchy–Schwarz over the ≤L^d cubes B gives ‖S_γ‖²_{L²(A)} ≤ L^dΣ_B‖w_B‖²_{L²(A)} ≲ L^{d−2(2d+1)}Σ_B‖v_B‖\_A² ≤ L^{-2d}Σ_B‖v_B‖\_A².
 If |γ| ≤ 2d, then w_B∈H^{s₀}(A) and Σ_{|κ|≤s₀}a^{2|κ|}∫_A|∂^κw_B|² ≲ ‖v_B‖\_A². Extend w_B to w̃_B∈H^{s₀}(ℝ^d) with support in 2A and comparable (scaled) norm, and expand w̃_B on the cube 4A in a Fourier series Σ_{k∈ℤ^d}c_{B,k}e_k(x), e_k(x)=exp(2πi⟨k,x−x_A⟩/4a), x_A the centre of A; then Σ_k(1+|k|)^{2s₀}|c_{B,k}|² ≲ a^{-d}‖v_B‖\_A². Since e_k does not depend on B and |e_k|=1, (4.2) gives
 ‖S_γ‖\_{L²(A)} ≤ Σ_k‖Σ_Bm(A′(x),B)c_{B,k}g_B‖\_{L²(A)} ≤ N(m)a^{d/2}Σ_k(Σ_B|c_{B,k}|²)^{1/2} ≲ N(m)(Σ_B‖v_B‖_A²)^{1/2},
because 2s₀>d. ∎

**Lemma 9 (thin sets).** *Let m(A′,B)=m₁(A′)m₂(B), 𝒢=∪{A′: m₁(A′)=1}, 𝓗=∪{B: m₂(B)=1}, C₅ ≥ 1, δ>0. The constants depend on C₅ (and Γ,𝓜), not on L.*
(E1) *Let y₀∈B′^♯, ν′∈ℝ^d, |ν′|=1, and suppose b′ ≤ 1/L, |⟨y_B−y₀,ν′⟩| ≤ C₅b if m₂(B)=1, and |{t∈ℝ: X+tν′∈ι_{y₀}(𝒢)}| ≤ δ for all X∈ℝ^d. Then N(m) ≲ (δ/a)^{1/2}.*
(E2) *Let x₀∈A^♯, ν∈ℝ^d, |ν|=1, and suppose a ≤ 1/L, |⟨x−x₀,ν⟩| ≤ C₅a′ for x∈𝒢, and |{t∈ℝ: Y+tν∈ι_{x₀}(𝓗)}| ≤ δ for all Y∈ℝ^d. Then N(m) ≲ (δ/b′)^{1/2}.*

*Proof.* (E1) The function in (4.2) is 1_𝒢(x)U(x) up to a unimodular factor that does not depend on B, where U=Σ_Bm₂(B)c_Be^{iφ_B}, φ_B=(Φ(x,y_B)−Φ(x,y₀))/h. By (1.1) and Taylor's formula hφ_B(x)=−2⟨y_B−y₀,ι_{y₀}(x)⟩+r_B(x), |∂^βr_B| ≲_β |y_B−y₀|² ≲ b′² ≤ b′/L=b. Let 𝒰 be the vector field (Dι_{y₀}(x))^{-1}ν′ on A^♯; so 𝒰⟨v,ι_{y₀}(x)⟩=⟨v,ν′⟩ for each vector v. Then a𝒰φ_B=(a/h)(−2⟨y_B−y₀,ν′⟩+𝒰r_B), and since a/h=1/b, this function and its derivatives are O(1) if m₂(B)=1. Let η∈C_c^∞(A^♯), η=1 on A, 0 ≤ η ≤ 1, |∂^βη| ≲ a^{-|β|}. Applying Lemma 7(a) to ηU and to a𝒰(ηU)=(a𝒰η)U+iηΣ_Bm₂(B)c_B(a𝒰φ_B)e^{iφ_B} we get

 ∫|ηU|²+∫|a𝒰(ηU)|² ≲ a^dΣ_B|c_B|².

Let f=(ηU)∘ι_{y₀}^{-1} on ι_{y₀}(A^♯), f=0 elsewhere. Then ∂_tf(X+tν′)=(𝒰(ηU))(ι_{y₀}^{-1}(X+tν′)), and on each line sup_t|f|² ≤ 2∫|f||∂_tf|dt ≤ ∫(a^{-1}|f|²+a|∂_tf|²)dt. So the integral of |f|² over the part of the line in ι_{y₀}(𝒢) is ≤ δ∫(a^{-1}|f|²+a|∂_tf|²)dt. Integrate over the lines parallel to ν′ and change variables: ∫_𝒢|U|² ≲ (δ/a)a^dΣ_B|c_B|².

(E2) By duality N(m)²a^d is the smallest constant such that Σ_{B⊂𝓗}|∫_𝒢ḡ_BF dx|² ≤ N(m)²a^d∫_𝒢|F|² for all F∈L²(𝒢). Put F₁(x)=F(x)e^{iΦ(x,y_{B′})/h}, φ^x(y)=(Φ(x,y)−Φ(x₀,y))/h and H(y)=∫_𝒢e^{-iφ^x(y)}F₁(x)dx. Then |∫_𝒢ḡ_BF dx|=|H(y_B)|. As |x−x₀| ≲ a on A and ab=h, we have |b^{|κ|}∂_y^κφ^x| ≲ 1 for |κ| ≥ 1. So b^{|κ|}∂^κH(y)=∫_𝒢p_κ(x,y)e^{-iφ^x(y)}F₁(x)dx=:H_κ(y), where p_κ and its y-derivatives are O(1), and Sobolev's inequality on B gives |H(y_B)|² ≲ b^{-d}Σ_{|κ|≤s₀}∫_B|H_κ|²dy. By (1.1) and Taylor's formula hφ^x(y)=−2⟨x−x₀,ι_{x₀}(y)⟩+r^x(y), |∂_y^βr^x| ≲ |x−x₀|² ≲ a² ≤ a′. With 𝒰=(Dι_{x₀}(y))^{-1}ν on B′^♯ we see that for x∈𝒢 the function b′𝒰φ^x=(b′/h)(−2⟨x−x₀,ν⟩+𝒰r^x) and its y-derivatives are O(1), because b′/h=1/a′. With η∈C_c^∞(B′^♯), η=1 on B′, |∂^βη| ≲ b′^{-|β|}, Lemma 7(b) yields ∫|ηH_κ|²+∫|b′𝒰(ηH_κ)|² ≲ h^d∫|F|², and as in (E1) ∫_𝓗|H_κ|² ≲ (δ/b′)h^d∫|F|². So Σ_{B⊂𝓗}|H(y_B)|² ≲ b^{-d}(δ/b′)h^d∫|F|²=(δ/b′)a^d∫|F|². ∎

## 5. Factorisation

Let 0<h<K^{-10q}, K^{-n−1}<h ≤ K^{-n}. 𝒜_τ is the grid of cubes of side K^{-τ}, ℬ_τ the grid of cubes of side hK^τ (the origin is a vertex of both; the grids are nested). A_τ(x), B_τ(y) are the cubes that contain x,y. We use 2 ≤ τ ≤ n−2; then all sides are ≤ K^{-2}.

Let X,Y ⊂ B(0,R_Γ−1) be measurable. (A,B)∈𝒜_τ×ℬ_τ is *active* if A∩X≠∅, B∩Y≠∅, (A×B)∩supp χ≠∅. For K large we then have c_Γ/4 ≤ |x−y| ≤ 2R_Γ for x∈(3Â)^♯, y∈(3B̂)^♯, whenever Â∈𝒜_{τ₁}, B̂∈ℬ_{τ₂} (2 ≤ τ₁,τ₂ ≤ n−2) contain A and B.

A *partition* is a sequence 2=τ₀<τ₁<⋯<τ_m=n−2; its *steps* are the intervals s=[σ,σ′)=[τ_{i−1},τ_i). For each step let m_s:𝒜_{σ′}×ℬ_σ→{0,1} be given. For a *block* (A,B′)∈𝒜_σ×ℬ_{σ′} let T_{s,A,B′} be the operator (4.1) with L=K^{σ′−σ}, the cubes A′∈𝒜_{σ′}, A′ ⊂ A and B∈ℬ_σ, B ⊂ B′, and the cut-off

(5.1) m̂_s(A′,B)=m_s(A′,B)·1[(A,B) active]·1[(A′,B′) active].

If m̂_s≢0 on the block, the assumptions of Section 4 hold for (A,B′).

**Lemma 10.** *The operator with the kernel*
 𝒦(x,y)=(2πh)^{-d/2}|x−y|^{2i/h}χ(x,y)1_X(x)1_Y(y)∏_sm_s(A_{σ′}(x),B_σ(y)) (product over all steps)
*has norm ≤ M_{χ,K}∏_s‖T_s‖, ‖T_s‖:=sup_{A,B′}‖T_{s,A,B′}‖.*

*Proof.* Let f∈L²(Y). For (A,B)∈𝒜₂×ℬ₂, x∈A put v⁰_{A,B}(x)=1[(A,B) active]∫_Be^{i(Φ(x,y)−Φ(x,y_B))/h}χ(x,y)f(y)dy. As |y−y_B| ≲ hK², all derivatives of order ≤N are ≤ M_{χ,K}h^{d/2}‖f‖\_{L²(B)}, so Σ_{A,B}‖v⁰_{A,B}‖\_A² ≤ M_{χ,K}h^d‖f‖². For the i-th step s=[σ,σ′) let v^i_{A′,B′}(x)=Σ_{B⊂B′}m̂_s(A′,B)e^{i(Φ(x,y_B)−Φ(x,y_{B′}))/h}v^{i−1}\_{A,B}(x), x∈A′ ⊂ A. Different blocks act on disjoint sets of components; so (Σ‖v^i_{A′,B′}‖²_{A′})^{1/2} ≤ ‖T_s‖(Σ‖v^{i−1}\_{A,B}‖\_A²)^{1/2}. By induction v^i_{A,B}(x)=∫_Be^{i(Φ(x,y)−Φ(x,y_B))/h}χ(x,y)f(y)μ_i(x,y)dy, μ_i the product of all cut-offs m̂ of the first i steps (and of 1[active] at τ₀) for the cubes containing x and y. If x∈X, y∈Y, χ(x,y)≠0, all pairs (A_τ(x),B_τ(y)) are active, and μ_m(x,y)=∏_sm_s(A_{σ′}(x),B_σ(y)). So for x∈X
 ∫𝒦(x,y)f(y)dy=(2πh)^{-d/2}Σ_{B∈ℬ_{n−2}}e^{iΦ(x,y_B)/h}v^m_{A_{n−2}(x),B}(x).
The cubes of ℬ_{n−2} have side ≥ K^{-3}, so at most M_K of them meet Y; use Cauchy–Schwarz. ∎

## 6. Patterns

**6.1 Followed spheres.** Levels are the integers j∈𝕁={2,…,n−3}; level j is the step from τ=j to j+1. For j∈𝕁 let

 F_j(x)={S∈𝓜: R(S) ≥ K^{-j}, S∩3A_{j+1}(x)≠∅}, G_j(y)={S∈𝓜: R(S) ≥ hK^{j+1}, S∩3B_j(y)≠∅}

("x follows S at level j", "y follows S at level j"). Let u(S)=min{j∈𝕁: K^{-j} ≤ R(S)}, u′(S)=max{j∈𝕁: hK^{j+1} ≤ R(S)} (if these sets are not empty). As 3A_{j+1}(x) decreases and 3B_j(y) increases with j, the set of levels at which x follows S is empty or an interval [u(S),v], and the set of levels at which y follows S is empty or an interval [v′,u′(S)]. u(S) and u′(S) are the *birth levels* of S for x and for y (the cubes B_j(y) become finer when j decreases). Because of R(S) ≤ R_Γ ≤ K and K^{-1}<hK^n ≤ 1,

(6.1) K^{-u(S)} ≤ R(S) ≤ K^{3−u(S)}, hK^{u′(S)+1} ≤ R(S) ≤ hK^{u′(S)+5};
(6.2) *if R(S) ≥ K^{-2}, then u(S)=2 and u′(S)=n−3.*

[If u(S)>2, then R(S)<K^{1−u(S)}; if u(S)=2, then R(S) ≤ K. If u′(S)<n−3, then R(S)<hK^{u′(S)+2}; if u′(S)=n−3, then R(S) ≤ K<hK^{n+2}. For (6.2) note hK^{n−2} ≤ K^{-2}.]

**6.2 Names and patterns.** For A∈𝒜_j let Vis(A)={S∈𝓜: R(S) ≥ K^{-j}, S∩3A≠∅}, for B∈ℬ_{j+1} let Vis′(B)={S∈𝓜: R(S) ≥ hK^{j+1}, S∩3B≠∅}. By Lemma 5(a) they have ≤N₀ elements; fix injective maps λ_A:Vis(A)→{1,…,N₀}, λ′\_B:Vis′(B)→{1,…,N₀}. We have F_j(x) ⊂ Vis(A_j(x)), G_j(y) ⊂ Vis′(B_{j+1}(y)). The *name for x* of a sphere S that x follows at some level is (u,l)=(u(S),λ_{A_{u(S)}(x)}(S)), and the *pattern of x* is the set Π(x) of the triples 𝐜=(u,l,v), one for each such S, [u,v] the interval of levels at which x follows S. Similarly the name for y is (u′,l′)=(u′(S),λ′\_{B_{u′(S)+1}(y)}(S)), and Π′(y) is the set of the triples 𝐜′=(u′,l′,v′), [v′,u′] the interval of levels at which y follows S. For one point different spheres have different names. At each level x follows at most N₀ spheres; Π(x) is determined if we know for each j∈𝕁 which names (j,l) occur and which of the at most N₀ triples with u ≤ j ≤ v have v=j. So there are at most 4^{N₀n} patterns of x, and at most 4^{N₀n} patterns of y.
 Put X_Π={x∈𝒳: Π(x)=Π}, Y_{Π′}={y∈𝒳: Π′(y)=Π′}. For 𝐜=(u,l,v)∈Π and A∈𝒜_τ, τ ≥ u, A∩X_Π≠∅, let S_𝐜(A)=λ_{Â}^{-1}(l), Â∈𝒜_u the cube containing A; it is the sphere with the name (u,l) for all x∈A∩X_Π. For 𝐜′=(u′,l′,v′)∈Π′ and B∈ℬ_τ, τ ≤ u′+1, B∩Y_{Π′}≠∅, S_{𝐜′}(B) is defined similarly.

**6.3 Lost levels.** Fix Π,Π′. For j∈𝕁 let F_j={𝐜∈Π: u ≤ j ≤ v}, G_j={𝐜′∈Π′: v′ ≤ j ≤ u′}. The level j is *lost* if there is no 𝐜∈Π with [j−q,j] ⊂ [u,v], or no 𝐜′∈Π′ with [j,j+q] ⊂ [v′,u′]. 𝓛 is the set of the lost levels. (So the levels j<q+2 and j>n−3−q are lost.)

**Lemma 11.** *Let ε₁′=½K^{-q−1}, ε₂′=10^{-13}/k. If Wν ≤ ε₁′, α ≤ ε₂′, X_Π≠∅, Y_{Π′}≠∅, then #𝓛 ≤ 10^{-12}n for h ≤ h₀(Γ,𝓜,W,ν,α).*

*Proof.* Let x∈X_Π, j∈𝕁, j ≥ q+2, ρ_j the power of 2 in (K^{-j−1}/(2W),K^{-j−1}/W], and suppose that ρ_j∈[h,1] and x is (W,ν)-spherical at scale ρ_j, with the sphere S. Then dist(x,S) ≤ K^{-j−1}, so S∩3A_{i+1}(x)≠∅ for i ≤ j, and R(S) ≥ ρ_j/ν ≥ K^{-j−1}/(2Wν) ≥ K^{q−j}. So x follows S at the levels j−q,…,j. For y∈Y_{Π′}, j ≤ n−3−q, use the power of 2 in (hK^j/(2W),hK^j/W]: dist(y,S) ≤ hK^j gives S∩3B_i(y)≠∅ for i ≥ j, and R(S) ≥ hK^j/(2Wν) ≥ hK^{j+q+1}. Different levels belong to different scales. So #𝓛 ≤ 2αlog₂(1/h)+n_W ≤ 2ε₂′k(n+1)+n_W, where n_W does not depend on h. ∎

**6.4 Maximal windows.** For 𝐜=(u,l,v)∈Π, 𝐜′=(u′,l′,v′)∈Π′ let I_{𝐜,𝐜′}=[u,v]∩[v′,u′], the set of levels at which x follows the sphere 𝐜 and y follows 𝐜′. Let 𝓦 be the set of those intervals among the non-empty I_{𝐜,𝐜′} which are maximal with respect to inclusion; its elements are called *windows*. For each I∈𝓦 we fix one pair (𝐜,𝐜′) with I=I_{𝐜,𝐜′}, "the pair of I". We write I=[j₀,j₁) (j₀ the first and j₁−1 the last level), w=|I|=j₁−j₀, and with the pair (𝐜,𝐜′) of I

 δ₋(I)=j₀−u ≥ 0, δ₊(I)=u′−(j₁−1) ≥ 0.

(6.3) *No element of 𝓦 contains a different one; different elements have different left and different right end points; #𝓦 ≤ n. Each I_{𝐜,𝐜′}≠∅ is contained in an element of 𝓦; so each level j∉𝓛 lies in an element of 𝓦.*

(6.4) *Let 𝓢 be the union of all I∈𝓦 with w<q. Then #(𝓛∪𝓢) ≤ (2q+1)#𝓛.*
 Proof. Let I=[j₀,j₁)∈𝓦, w<q. If j₀=2, then I ⊂ [2,q+1) ⊂ 𝓛; if j₁−1=n−3, then I ⊂ 𝓛 as well. Otherwise j₀−1,j₁∈𝕁, and we claim that one of these two levels is lost. If not, there are 𝐜_\*∈Π with [j₁−q,j₁] ⊂ [u_\*,v_\*] and 𝐜′\_\*∈Π′ with [j₀−1,j₀−1+q] ⊂ [v′\_\*,u′\_\*]. Because of j₁−q ≤ j₀−1 and j₁ ≤ j₀−1+q both intervals contain [j₀−1,j₁], so I_{𝐜_\*,𝐜′_\*} contains I and is larger, a contradiction. By (6.3) each lost level is adjacent to at most two windows; so #(𝓢∖𝓛) ≤ 2q#𝓛.

**6.5 The pair pattern.** Let 𝓦_q be the set of all I∈𝓦 with w ≥ q. For I∈𝓦_q put

 s=s_I=⌊w/100⌋, r=r_I=⌈w/5000⌉, l₀=j₀+s, l₁=j₁−s.

Let (𝐜,𝐜′) be the pair of I. For A∈𝒜_{l₀}, A∩X_Π≠∅ and B∈ℬ_{l₁}, B∩Y_{Π′}≠∅ let S=S_𝐜(A), S′=S_{𝐜′}(B) (u ≤ j₀ ≤ l₀, l₁ ≤ j₁ ≤ u′+1). As l₀−1,l₁∈I, we have S∩3A≠∅, S′∩3B≠∅; we fix points x_\*(A)∈S∩3A and y_\*(B)∈S′∩3B. If (A,B) is active, let e_I(A,B)=(e₀,e₁,e₂)∈{0,1}³,

 e₀=1 iff θ_{S,S′}(x_\*,y_\*) ≥ K^{-w/200}; e₁=1 iff dist(y_\*,S) ≥ K^{-w/1000}; e₂=1 iff dist(x_\*,S′) ≥ K^{-w/1000};

otherwise e_I(A,B)=(0,0,0). For ω:𝓦_q→{0,1}³ let 𝒦_{Π,Π′,ω} be the kernel

 (2πh)^{-d/2}|x−y|^{2i/h}χ(x,y)1_{X_Π}(x)1_{Y_{Π′}}(y)∏_{I∈𝓦_q}1[e_I(A_{l₀(I)}(x),B_{l₁(I)}(y))=ω(I)]

(activity with respect to X_Π,Y_{Π′}). The sum of these kernels is the kernel of 1_𝒳B_χ(h)1_𝒳, and there are at most (4^{2N₀}·8)^n triples (Π,Π′,ω). **From now on (Π,Π′,ω) is fixed such that 𝒦_{Π,Π′,ω}≢0**, and (x°,y°) is a pair with 𝒦_{Π,Π′,ω}(x°,y°)≠0.

**6.6 Cut-offs for the steps.** Let a partition be given. For a step s=[σ,σ′) let 𝓦(s) be the set of all I∈𝓦_q with [l₀(I),l₁(I)]∩[σ,σ′]≠∅ (closed intervals), and

(6.5) m_s(A′,B)=1[A′∩X_Π≠∅]1[B∩Y_{Π′}≠∅]∏_{I∈𝓦(s)}1[e_I(A_{l₀(I)},B_{l₁(I)})=ω(I)],

where A_{l₀(I)} ⊃ A′, B_{l₁(I)} ⊃ B are the cubes of 𝒜_{l₀(I)}, ℬ_{l₁(I)} containing A′∈𝒜_{σ′}, B∈ℬ_σ (they exist, as l₀(I) ≤ σ′, l₁(I) ≥ σ). Every I∈𝓦_q belongs to some 𝓦(s); so 𝒦_{Π,Π′,ω} is the kernel of Lemma 10 for X=X_Π, Y=Y_{Π′} and these m_s.

(6.6) *m̂_s is of the product form m₁(A′)m₂(B) on every block, unless there is I∈𝓦_q with σ<l₀(I) ≤ l₁(I)<σ′.*
 [If l₀ ≤ σ ≤ l₁, then A_{l₀} contains A and is fixed in the block (A,B′), and B_{l₁} ⊃ B depends on B only. If l₀ ≤ σ′ ≤ l₁, then B_{l₁} ⊃ B′ is fixed and A_{l₀} ⊃ A′ depends on A′ only. The other factors in (5.1), (6.5) are of product form.]

(6.7) *‖T_s‖ ≲ 1 for every step of length 1.* (By (6.6) and Lemma 8.)

## 7. Good windows

I∈𝓦_q is *good* if one of the following holds:
 (g1) ω(I)₀=1;
 (g2) ω(I)₀=0, ω(I)₁=1, δ₋(I)<w/5000;
 (g3) ω(I)₀=0, ω(I)₂=1, δ₊(I)<w/5000;
 (g4) ω(I)=(0,0,0), δ₊(I)<w/5000.
For a good window (take the first case that applies) let

 s(I)=[j₀+⌈w/3⌉, j₀+⌈w/3⌉+⌊w/4⌋) in case (g1), s(I)=[j₀+r,l₀) in case (g2), s(I)=[l₁,j₁−r) in the cases (g3), (g4).

**Lemma 12.** *If I is good and the partition contains the step s(I) ⊂ I, then ‖T_{s(I)}‖ ≲ K^{-w/10000}.*

*Proof.* Let s(I)=[σ,σ′), (𝐜,𝐜′) the pair of I, 𝐜=(u,l,v), 𝐜′=(u′,l′,v′), and let (A,B′)∈𝒜_σ×ℬ_{σ′} be a block with m̂_{s(I)}≢0. As u ≤ j₀ ≤ σ and σ′ ≤ j₁ ≤ u′+1, S=S_𝐜(A) and S′=S_{𝐜′}(B′) are defined, u=u(S), u′=u′(S′), and by (6.1)

(7.1) R(S) ≥ K^{-u} ≥ K^{-j₀}, R(S′) ≥ hK^{u′+1} ≥ hK^{j₁}.

*Product form.* Suppose I₁∈𝓦_q satisfies σ<l₀(I₁) ≤ l₁(I₁)<σ′, w₁=|I₁|. Then 0.98w₁ ≤ l₁(I₁)−l₀(I₁) ≤ σ′−σ. In case (g1) σ′−σ ≤ w/4, so s_{I₁} ≤ w₁/100 ≤ w/390 and j₀(I₁)=l₀(I₁)−s_{I₁}>σ−w/390>j₀, j₁(I₁)=l₁(I₁)+s_{I₁}<σ′+w/390<j₁. In the other cases σ′−σ ≤ w/100, so s_{I₁} ≤ w/9800<r, and j₀(I₁)>σ−r ≥ j₀, j₁(I₁)<σ′+r ≤ j₁. So I₁ would be strictly contained in I, in contradiction to (6.3). By (6.6) m̂_{s(I)}=m₁(A′)m₂(B) on the block; we take m₁(A′)=1 iff m̂_{s(I)}(A′,B)=1 for some B, and similarly for m₂.

*Position of the cubes.* Let a=K^{-σ}, a′=K^{-σ′}, b′=hK^{σ′}, b=hK^σ be the sides, L=K^{σ′−σ}. Consider the statements

 (i) b′/R(S′) ≤ 1/L and b′ ≤ 1/L; (ii) a/R(S) ≤ 1/L and a ≤ 1/L.

By (7.1), b′/R(S′) ≤ K^{-(j₁−σ′)}, b′ ≤ K^{-(n−σ′)} ≤ K^{-(j₁−σ′)}, a/R(S) ≤ K^{-(σ−j₀)}, a=K^{-σ} ≤ K^{-(σ−j₀)}. In case (g1) σ′−σ ≤ w/4 ≤ min(σ−j₀,j₁−σ′), so (i) and (ii) hold. In case (g2) j₁−σ′=w−s ≥ s ≥ σ′−σ, so (i) holds. In the cases (g3), (g4) σ−j₀=w−s ≥ σ′−σ, so (ii) holds.
 If m₂(B)=1, then B∩Y_{Π′}≠∅ and σ∈I, so S′∩3B≠∅; if m₁(A′)=1, then A′∩X_Π≠∅ and σ′−1∈I, so S∩3A′≠∅. In particular S∩3A≠∅≠S′∩3B′; fix x₀∈S∩3A, y₀∈S′∩3B′. By Lemma 1(iii):

(7.2) *if (i) holds and ν′∈N_{y₀}S′, |ν′|=1, then |⟨y_B−y₀,ν′⟩| ≲ b for all B with m₂(B)=1;*
(7.3) *if (ii) holds and ν∈N_{x₀}S, |ν|=1, then |⟨x−x₀,ν⟩| ≲ a′ for all x∈A′ with m₁(A′)=1.*

[(7.2): let p∈S′∩3B. Then |y_B−p| ≲ b and |⟨p−y₀,ν′⟩| ≤ |p−y₀|²/(2R(S′)) ≲ b′²/R(S′) ≤ b′/L=b. (7.3) is proved in the same way.]

*Case (g1).* Here l₀ ≤ σ, σ′ ≤ l₁. The cubes A_{l₀} ⊃ A, B_{l₁} ⊃ B′ are fixed in the block, I∈𝓦(s(I)) and (A_{l₀},B_{l₁}) is active; so θ_{S,S′}(x_\*,y_\*) ≥ K^{-w/200} for x_\*=x_\*(A_{l₀}), y_\*=y_\*(B_{l₁}). As |x_\*−x₀| ≲ K^{-l₀}, |y_\*−y₀| ≲ hK^{l₁}, (7.1) and Lemma 4 give θ:=θ_{S,S′}(x₀,y₀) ≥ K^{-w/200}−O(K^{-s}) ≥ ½K^{-w/200}. Choose unit vectors ν∈N_{x₀}S, ν′∈N_{y₀}S′ with |⟨ν,R_eν′⟩|=θ, e=(x₀−y₀)/|x₀−y₀|. We apply (E1) with y₀,ν′. The first two assumptions are (i) and (7.2). For the third let X∈ℝ^d. The t with X+tν′∈ι_{y₀}(A) lie in an interval J on which x(t):=ι_{y₀}^{-1}(X+tν′)∈A^♯, and by (1.1)
 (d/dt)⟨x(t)−x₀,ν⟩=|x−y₀|²⟨R_{e(x)}ν′,ν⟩, e(x)=(x−y₀)/|x−y₀|, x=x(t); this is |x₀−y₀|²⟨R_eν′,ν⟩+O(a).
As a ≤ K^{-w/3}, the derivative has a constant sign and modulus ≳ θ on J. By (7.3) |⟨x(t)−x₀,ν⟩| ≲ a′ if x(t)∈𝒢=∪{A′: m₁(A′)=1}; so the set of these t has measure ≲ a′/θ. (E1) and Lemma 8 give ‖T_{s(I)}‖ ≲ (a′/(aθ))^{1/2}+L^{-d} ≲ (K^{1−w/4+w/200})^{1/2} ≤ K^{-w/10000}.

*Case (g2).* σ=j₀+r, σ′=l₀. The cube B_{l₁} ⊃ B′ and y_\*=y_\*(B_{l₁})∈S′ are fixed in the block. Fix a normalised g′∈𝒱_{S′} and put ν′\_\*=n_{g′}(y_\*), ν′=n_{g′}(y₀). Let m₁(A′)=1. Then (A′,B_{l₁}) is active and e_I(A′,B_{l₁})=ω(I), so x_\*=x_\*(A′)∈S∩3A′ satisfies θ_{S,S′}(x_\*,y_\*)<K^{-w/200}, and dist(y_\*,S) ≥ K^{-w/1000}; by Lemma 1(ii) D_S(y_\*) ≥ dist(y_\*,S)|x_\*−y_\*|/R(S) ≳ K^{-w/1000}/R(S). Lemma 3 gives |⟨ν′\_\*,ι_{y_\*}(x_\*)⟩−λ| ≲ K^{-w/200+w/1000}R(S), with λ fixed in the block. The function x↦⟨ν′\_\*,ι_{y_\*}(x)⟩−⟨ν′,ι_{y₀}(x)⟩ has gradient O(|ν′\_\*−ν′|+|y_\*−y₀|) on A^♯; by Lemma 4 and (7.1), since y_\*,y₀∈S′∩3B_{l₁}, this is O(hK^{l₁}/R(S′)+hK^{l₁})=O(K^{-s}). So all x∈A′ with m₁(A′)=1 satisfy, with some λ′ that is fixed in the block,
 |⟨ν′,ι_{y₀}(x)⟩−λ′| ≲ K^{-w/200+w/1000}R(S)+a′+aK^{-s}.
By (6.1) and δ₋(I)<w/5000, R(S) ≤ K^{3−u}=K^{3−j₀+δ₋(I)}<aK^{3+r+w/5000}. So in the variable ι_{y₀}(x) the set 𝒢 is contained in a slab orthogonal to ν′, and the third assumption of (E1) holds with δ/a ≲ K^{4−0.0036w}+K^{-(s−r)}+K^{-s} (note r ≤ w/5000+1). The other assumptions are (i) and (7.2). So ‖T_{s(I)}‖ ≲ (δ/a)^{1/2}+L^{-d} ≲ K^{-w/10000} (w ≥ 10⁶).

*Case (g3).* σ=l₁, σ′=j₁−r. The cube A_{l₀} ⊃ A and x_\*=x_\*(A_{l₀})∈S are fixed. Fix a normalised g∈𝒱_S, ν_\*=n_g(x_\*), ν=n_g(x₀). If m₂(B)=1, then (A,B), hence (A_{l₀},B), is active and e_I(A_{l₀},B)=ω(I); so y_\*=y_\*(B)∈S′∩3B satisfies θ_{S,S′}(x_\*,y_\*)<K^{-w/200}, and D_{S′}(x_\*) ≳ K^{-w/1000}/R(S′). By Lemma 3 with exchanged roles |⟨ν_\*,ι_{x_\*}(y_\*)⟩−λ| ≲ K^{-w/200+w/1000}R(S′). As |x_\*−x₀| ≲ K^{-l₀} ≤ K^{-s} and |ν_\*−ν| ≤ |x_\*−x₀|/R(S) ≲ K^{-s}, we get as before |⟨ν,ι_{x₀}(y)⟩−λ′| ≲ K^{-w/200+w/1000}R(S′)+b+b′K^{-s} for y∈B. By (6.1), R(S′) ≤ hK^{u′+5}=hK^{j₁+4+δ₊(I)}<b′K^{4+r+w/5000}. So (E2) applies (with (ii) and (7.3)) with δ/b′ ≲ K^{5−0.0036w}+K^{-(s−r)}+K^{-s}, and ‖T_{s(I)}‖ ≲ K^{-w/10000}.

*Case (g4).* The same block as in (g3). If m₂(B)=1, then for y_\*=y_\*(B), x_\*=x_\*(A_{l₀}): dist(y_\*,S)<K^{-w/1000} and dist(x_\*,S′)<K^{-w/1000}. As x_\*∈S, y_\*∈S′ and |x_\*−y_\*| ≥ c_Γ/4, both spheres have diameter ≥ c_Γ/8. Let g∈𝒱_S be normalised with leading coefficient a_g, and ν=n_g(x₀). By Lemma 1(ii) |g(y_\*)| ≤ D_S(y_\*) ≲ K^{-w/1000}, and by (2.3) (with g,x₀ in place of g′,y) g(y)/|x₀−y|²=2⟨ν,ι_{x₀}(y)⟩+a_g. So |⟨ν,ι_{x₀}(y)⟩+a_g/2| ≲ K^{-w/1000}+b for y∈B. Moreover c_Γ/16 ≤ R(S′)<b′K^{4+r+w/5000} by (6.1), so 1/b′ ≲ K^{4+r+w/5000}. Hence (E2) applies with δ/b′ ≲ K^{5−w/1000+2w/5000}+1/L, and ‖T_{s(I)}‖ ≲ K^{2.5−0.0003w}+K^{-(s−r)/2} ≲ K^{-w/10000}. ∎

## 8. The combinatorial lemma: good levels have positive density

Let 𝓖 be the union of the good windows.

**Lemma 13.** *#𝓖 ≥ n/20000 if h is small.*

*Proof.* Call I∈𝓦_q *bad* if it is not good. Then ω(I)₀=0, and (b1) if ω(I)₁=1, then δ₋(I) ≥ w/5000; (b2) if ω(I)₁=0, then δ₊(I) ≥ w/5000. Let m_I=⌊w/5000⌋ ≥ w/6000 and I^\*=[j₀−m_I,j₀) in case (b1), I^\*=[j₁,j₁+m_I) in case (b2).

**Claim.** *I^\* ⊂ 𝓛∪𝓢∪𝓖 for each bad window I.*

*Case (b2).* Let (𝐜,𝐜′) be the pair of I, 𝐜=(u,l,v), 𝐜′=(u′,l′,v′). As δ₊(I)>0, we have j₁−1=v, and I^\* ⊂ [v′,u′]. Let i∈I^\*, i∉𝓛; so F_i≠∅.
 Each 𝐜″=(u″,l″,v″)∈F_i satisfies u″>j₀: otherwise I_{𝐜″,𝐜′} ⊃ [j₀,i] (note v′ ≤ j₀, i ≤ u′), and this is strictly larger than I, in contradiction to the maximality of I.
 Choose 𝐜_\*=(u_\*,…)∈F_i with minimal u_\*. Then u_\*>j₀ ≥ v′, so I_{𝐜_\*,𝐜′} is an interval that contains i and has the left end point u_\*. Let Ĩ∈𝓦 contain it (6.3), let (𝐜₁,𝐜₁′) be the pair of Ĩ, 𝐜₁=(u₁,l₁,v₁). As i∈Ĩ, we have 𝐜₁∈F_i and u₁ ≥ u_\*. The left end point of Ĩ is ≥u₁ and ≤u_\*. So u₁=u_\* is the left end point of Ĩ, and δ₋(Ĩ)=0: *the window Ĩ begins with the birth of its x-sphere.*
 If |Ĩ|<q, then i∈𝓢. Let |Ĩ| ≥ q. If ω(Ĩ)₀=1 or ω(Ĩ)₁=1, then Ĩ is good by (g1) or (g2), and i∈𝓖. Suppose ω(Ĩ)₁=0. As the cubes of x° and y° are active, there are x_\*∈S₁ and y_\* with dist(y_\*,S₁)<K^{-|Ĩ|/1000}, |x_\*−y_\*| ≥ c_Γ/4, where S₁ is the sphere that x° follows with the name (u₁,l₁). So S₁ has diameter ≥ c_Γ/8, R(S₁) ≥ K^{-2}, and u₁=2 by (6.2). But u₁=u_\*>j₀ ≥ 2, a contradiction.

*Case (b1).* This is the mirror image. As δ₋(I)>0, we have j₀=v′ and I^\* ⊂ [u,v]. Let i∈I^\*, i∉𝓛. Each 𝐜″=(u″,l″,v″)∈G_i satisfies u″<j₁−1; otherwise I_{𝐜,𝐜″} ⊃ [i,j₁−1] is strictly larger than I. Choose 𝐜′\_\*=(u′\_\*,…)∈G_i with maximal u′\_\*. Then u′\_\*<j₁−1 ≤ v, so I_{𝐜,𝐜′\_\*} contains i and has the last level u′\_\*. Let Ĩ∈𝓦 contain it, with the pair (𝐜₁,𝐜₁′), 𝐜₁′=(u₁′,…)∈G_i. Then u₁′ ≤ u′\_\*, and the last level of Ĩ is ≤u₁′ and ≥u′\_\*; so it is u₁′=u′\_\*, and δ₊(Ĩ)=0. If |Ĩ|<q, then i∈𝓢. If |Ĩ| ≥ q and ω(Ĩ)₀=1 or ω(Ĩ)₂=1, then Ĩ is good by (g1) or (g3). If ω(Ĩ)₂=0, then there are y_\*∈S₁′ and x_\* with dist(x_\*,S₁′)<K^{-|Ĩ|/1000}, |x_\*−y_\*| ≥ c_Γ/4, S₁′ the sphere that y° follows with the name of 𝐜₁′; so R(S₁′) ≥ K^{-2} and u₁′=n−3 by (6.2). But u₁′=u′_\*<j₁−1 ≤ n−3, a contradiction. This proves the claim.

*Covering.* By Vitali's lemma there are bad windows I_i with pairwise disjoint sets I_i∪I_i^\* and #∪_{bad}I ≤ 3Σ_i#(I_i∪I_i^\*) ≤ 3·6001Σ_im_{I_i} ≤ 18003·#∪_{bad}I^\*. By (6.3) 𝕁 ⊂ 𝓛∪𝓢∪𝓖∪∪_{bad}I. So with the claim, (6.4) and Lemma 11
 n−4 ≤ 18004(#(𝓛∪𝓢)+#𝓖) ≤ 18004(2q+1)·10^{-12}n+18004·#𝓖 ≤ 0.04n+18004·#𝓖. ∎

## 9. End of the proof of Theorem I^d

By Vitali's lemma choose pairwise disjoint good windows of total length g ≥ #𝓖/3 ≥ n/60000. The partition consists of the steps s(I) for the chosen windows and of steps of length 1 for all remaining levels. By (6.7) and Lemma 12 there is a constant M₂, depending only on Γ,𝓜, with ‖T_s‖ ≤ M₂ for all steps and ‖T_{s(I)}‖ ≤ M₂K^{-|I|/10000} for the chosen windows. By Lemma 10

 ‖𝒦_{Π,Π′,ω}‖ ≤ M_{χ,K}M₂^nK^{-g/10000} ≤ M_{χ,K}M₂^nK^{-n/(6·10⁸)}.

Summing over at most (4^{2N₀}·8)^n triples we get ‖1_𝒳B_χ(h)1_𝒳‖ ≤ M_{χ,K}(4^{2N₀}·8·M₂)^nK^{-n/(6·10⁸)}. N₀ and M₂ do not depend on K; so we can choose K=K(Γ,𝓜) with 4^{2N₀}·8·M₂ ≤ K^{1/(24·10⁸)}. Then the norm is ≤ M_{χ,K}K^{-n/(8·10⁸)} ≤ M_{χ,K}(Kh)^{1/(8·10⁸)} ≤ M_χh^{10^{-9}}. This holds for h ≤ h₀(Γ,𝓜,W,ν,α,χ); for larger h the norm is ≤ M_χ. With Lemma 6 the theorem follows; ε₁=K^{-q−1}/40, ε₂=10^{-13}/(2k). ∎

## 10. Points that need care

1. *Constants per step* do not depend on L (Lemmas 7–9), hence not on K; they are lost at most n ≤ log_K(1/h) times. The factorisation is exact. At lost levels nothing is lost except such a constant, because Lemma 8 makes no assumption on X and Y.
2. *Product form.* The estimates of Lemmas 8 and 9 need cut-offs of product form. This is guaranteed by the choice of the levels l₀,l₁ close to the ends of the windows, by the margin r in s(I), and by the maximality of the windows. (For d=2 the gains (g2)–(g4) can be obtained by counting cubes, which is insensitive to further cut-offs. For p+q>d counting is useless: there are too many pairs of cubes.)
3. *Only one direction is used in each gain.* The orthogonality in the other directions is contained in Lemma 7.
4. *The pair of a window.* Several pairs (𝐜,𝐜′) can give the same maximal interval; one is fixed. The claim in Lemma 13 is proved for the fixed pair of Ĩ.
5. *Large and small spheres.* If y_\* is within K^{-w/1000} of S∋x_\*, then S is large, because |x_\*−y_\*| ≥ c_Γ/4; large spheres are born at the first level of 𝕁. This is the only place where the sizes of the spheres matter.
6. *What is used about 𝓜:* Lemma 5(a), S ⊂ Λ, and the invariance under Γ (Lemma 6). No property of intersections, no maximality.

## 11. What this does and does not settle

- Settled: the "spherical class" in all dimensions, for every family 𝓜 with (M1), (M2).
- Not settled here: (a) the existence of a family 𝓜 with (M1), (M2) that is large enough for the complementary class (for example the maximal round spheres in Λ); (b) the uncertainty principle for points that are non-spherical at a proportion ≥ε₂ of the scales (Theorem II^d). With (a) and (b) ((b) for one of the two sets, the other one being all of Λ(h)) the fractal uncertainty principle for Λ, and by Dyatlov–Zahl (arXiv:1504.06589, Theorem 3) an essential spectral gap for convex cocompact hyperbolic manifolds of every dimension, follow by writing 1_Λ=1_I+1_{II} on both sides.
- After Lemma 6 the proof uses only: spheres in a bounded region, Lemma 5(a), |x−y| ≥ c on supp χ. So the estimate holds for every such family of spheres, without a group.

## 12. New and known

- The plan (two classes, "young" and "old" spheres) is due to another AI agent of this project; it suggested to work with strata and with covering bounds for the degenerate set of a pair of strata, which turned out to be unnecessary. The scheme (exact factorisation with sharp cut-offs, patterns) was first used in this project for d=2. The reduction to scalar coefficients by a Fourier series in Lemma 8 is taken from `NOTE-3-MANIFOLDS.md`, proof of Proposition 4.3.
- The author of the second note found independently, at the same time, that single spheres suffice; his block estimate (Cotlar–Stein, "a round sphere does not contain a piece of a plane") is different from Lemmas 3 and 9. I read these notes after version 1 of this text was written.
- Formulas (2.2), (2.3) and Lemma 1(ii) are elementary facts of Möbius geometry (𝒱_S is the orthogonal complement of the Lorentzian subspace that belongs to S); I know no reference for their use in this context. I made no literature search for Theorem I^d.

## 13. Numerical tests (floating point, not used in the proof)

`scripts/check_hd.py`: Lemma 1(i),(ii), (2.2), (2.3), Lemma 3 and "θ=1 if p+q ≤ d−1" for random spheres, d=2,…,5, all p,q∈{0,…,d−1}: errors ≤10^{-12}. `scripts/block3d_b.py` (d=3, x on a piece of a surface S, y on a flat piece of S′, L=8,16,32,64): the block norm decays with exponent 0.49 for θ=1 (theory: 1/2), stays bounded (2.03, 2.18, 2.26, 2.29) for flat pieces with θ=0, and for a sphere S with radius equal to the side of A the exponents are −0.02, 0.17, 0.23 (theory for a fold: →1/3).
