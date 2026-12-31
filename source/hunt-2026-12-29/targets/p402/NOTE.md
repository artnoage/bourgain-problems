*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). The two audits in this folder are about the original file (sha256 954a65854a0a8216b58a3468391040f32f5478b03ca36cc5c330f1df26db4e2c). After the audits the wording of Theorem 6(a) and the text of Sections 10 and 11 were corrected here as the audits ask (scope, credit, simultaneous work); the proofs in Sections 1 to 9 are unchanged, and the small remarks of the audits on them are not carried out. The paper `papers/p402-uniform-fractal-uncertainty-kleinian-groups.pdf` contains all proofs with all corrections of both audits. Its Theorems 1 to 6 are here Theorems 6, 3, 1, 2, 4, 5. The proofs are unrefereed and have not been checked by a human.*

# P402: exponents that depend only on δ for Kleinian groups

30 December 2026.

Verdict line: **SOLVED-CLAIM** for H³ (Theorems 1, 2, 3, 6), **PARTIAL-CLAIM** for higher dimensions (Theorems 1, 2, 4, 5; see §10).

## 0. Results

**Notation.** Γ is a non-elementary convex cocompact group of isometries of H^{d+1} with limit set Λ=Λ_Γ ≠ S^d and critical exponent δ=δ_Γ ∈ (0,d). We conjugate Γ such that ∞ ∈ Ω(Γ) and the stabiliser of ∞ is trivial ("Γ is *normalised*"); then Λ ⊂ R^d is compact. μ is the Patterson–Sullivan measure, normalised by μ(γE)=∫_E|γ′|^δ dμ with the Euclidean derivative. For d=2 we write R²=C and Γ ⊂ PSL₂(C). A *circle* is a Euclidean circle or a real line in C (radius ∞). S^{(ρ)} is the open ρ-neighbourhood of a set S.

*Decay exponent.* κ(Γ) is the supremum of all κ ≥ 0 with the following property: for every neighbourhood U of Λ and every c₁>0 there is C such that |∫e^{iTφ}g dμ| ≤ C T^{-κ} for all T ≥ 1 and all real φ ∈ C²(U), g ∈ C¹(U) with ‖φ‖\_{C²}+‖g‖_{C¹} ≤ c₁ and |∇φ| ≥ 1/c₁ on supp g. (This is the form in which decay is stated by Bourgain–Dyatlov [BD, Thm 2] and Li–Naud–Pan [LNP, Thm 1.1].)

*Circle exponent* (d=2). α(Γ) is the supremum of all α ≥ 0 such that for every R₁>0 there is C with μ(S^{(ρ)}) ≤ Cρ^α for all ρ∈(0,1) and all circles S of radius ≥ R₁. One has max(0,δ−1) ≤ α(Γ) ≤ δ (§6).

**Theorem 6 (main result: uniform gain in H³).** *For every δ₀∈(0,1) there is ε=ε(δ₀)>0 with the following property. Let Γ ⊂ PSL₂(C) be a normalised non-elementary convex cocompact group with δ₀ ≤ δ_Γ < 2. (Zariski density is not assumed.) Let χ ∈ C_c^∞(C×C) vanish near the diagonal. Then the operators B_T f(x)=∫|x−y|^{iT}χ(x,y)f(y)dμ(y) satisfy ‖B_T‖_{L²(μ)→L²(μ)} ≤ C(Γ,χ) T^{-ε} for T ≥ 1. Consequently:*
 (a) *for every ε₁>0 there is ρ<1 such that the estimate in [DZ, Def. 1.1] holds with h^{1−δ_Γ+ε−ε₁}; so Λ_Γ satisfies the fractal uncertainty principle of Dyatlov–Zahl with exponent 1−δ_Γ+ε, if this number is positive;*
 (b) *if Γ is torsion-free and 1−δ_Γ+ε>0, then Γ\H³ has an essential spectral gap of size 1−δ_Γ+ε in the sense of [DZ, Thm 3]: for each ε₁>0 there are only finitely many resonances with Im λ > −(1−δ_Γ+ε)+ε₁.*

So in H³ the improvement over the Patterson–Sullivan gap max(0,1−δ) **can be chosen to depend only on δ** for all δ ≤ 1, and there is an absolute η>0 (η=ε(1/2)/2) such that all torsion-free Γ with 1 ≤ δ_Γ ≤ 1+η have an essential gap ≥ η, also when Λ contains round circles.

Since for δ_Γ>1 there are only finitely many resonances in Re s>1, this is the full analogue of [BD, Theorem 1] in H³, for all 0<δ<2. Tao [Tao, Appendix A] (arXiv:2403.19550v2) states as an open problem whether an essential gap exists when Λ_Γ contains a round circle and is not one; Theorem 6(b) gives it in H³ for 1<δ_Γ ≤ 1+η.

**Theorem 3 (Fourier decay in H³ is governed by δ and circles).** *For every δ₀∈(0,1] there is c(δ₀)>0 such that every normalised non-elementary convex cocompact Γ ⊂ PSL₂(C) with δ_Γ ≥ δ₀ satisfies*
  c(δ₀)·α(Γ) ≤ κ(Γ)  *and*  min{κ(Γ),1} ≤ α(Γ).
*Hence a family of such groups with δ_Γ ≥ δ₀ has a common positive decay exponent if and only if α is bounded below on the family. In particular κ(Γ) ≥ c(1)(δ_Γ−1) if δ_Γ>1: above 1 the rate depends only on δ, for all convex cocompact groups.*

**Theorem 1 (upper bound for the rate, d ≥ 1).** *Let S ⊂ R^d be a round (d−1)-sphere or a hyperplane, and suppose that for some c>0, s ≥ 0 the covering numbers satisfy N(Λ∩S,r) ≥ c r^{-s} for a sequence r→0. Then min{κ(Γ),1} ≤ δ_Γ−s.*

**Theorem 2 (no uniform rate for δ ≤ 1; sharpness at 1).** *Let d ≥ 2.*
 (a) *Let 0<δ ≤ 1, or 0<δ<(d−1)/2, and η>0. There is a classical Schottky group Γ ⊂ Isom⁺(H^{d+1}) whose limit set is not contained in a round (d−1)-sphere or hyperplane, with δ_Γ=δ exactly and κ(Γ) ≤ η. For d=2 it is Zariski dense in PSL₂(C) (as a real group).*
 (b) *Let G ⊂ Isom(H^d) be convex cocompact and non-elementary, or a cocompact lattice, and let Λ_G not be contained in a round (d−2)-sphere of ∂H^d (automatic for d=2 and for lattices). There is η_G>0 such that for every δ∈(δ_G,δ_G+η_G) there is a convex cocompact Γ ⊂ Isom(H^{d+1}), with limit set not contained in a round (d−1)-sphere or hyperplane, such that δ_Γ=δ exactly and κ(Γ) ≤ δ−δ_G.* (For a lattice δ_G=d−1.)

*Consequence for H³.* Let κ_\*(δ) be the infimum of κ(Γ) over all Zariski dense convex cocompact Γ ⊂ PSL₂(C) with δ_Γ=δ. Then κ_\*(δ)=0 for 0<δ ≤ 1 and κ_\*(δ)>0 for 1<δ<2: **exact dichotomy at δ=1**. By (b) with G a cocompact Fuchsian group, c(1)(δ−1) ≤ κ_\*(δ) ≤ δ−1 for δ slightly above 1.

**Theorem 4 (generalised FUP).** *Let d ≥ 2, 0<δ ≤ 1 or 0<δ<⌊d/2⌋/2, and η>0. There are an orthogonal matrix A (depending only on d) and a classical Schottky group Γ ⊂ Isom⁺(H^{d+1}) with δ_Γ=δ, limit set not contained in a round (d−1)-sphere or hyperplane, such that for Φ(x,y)=⟨x,Ay⟩ and b∈C_c^∞, b=1 near Λ×Λ, the operators 𝓑_h f(x)=(2πh)^{-d/2}∫e^{iΦ(x,y)/h}b(x,y)f(y)dy satisfy ‖1_{Λ^{(h)}}𝓑_h1_{Λ^{(h)}}‖_{L²→L²} ≥ c h^{d/2−δ+η} for small h.* So the gain over the trivial exponent d/2−δ is not bounded below in terms of δ.

**Theorem 5 (hyperbolic phase, d ≥ 3; linked spheres).** *Let d ≥ 3, 0<δ ≤ 1 or 0<δ<⌊(d−1)/2⌋/2, and η>0. There is a classical Schottky group Γ ⊂ Isom⁺(H^{d+1}) with δ_Γ=δ, limit set not contained in a round (d−1)-sphere, such that no exponent larger than d/2−δ+η is admissible in the FUP of [DZ, Def. 1.1] for Λ_Γ.* So for d ≥ 3 the analogue of Theorem 6(a) (with 1−δ replaced by d/2−δ) is false for every δ ≤ 1, and for such δ the FUP cannot give a gap in H^{d+1}, d ≥ 3, whose improvement over d/2−δ depends only on δ.

What is new and what is due to others: §11. What remains open: §10. Numerical checks (not used in proofs): §12.

## 1. Quoted results

**(Q1) He–de Saxcé** [HS], arXiv:2204.11453v2 (6 Jan 2025), Theorem 2.1, p. 7. *Let E be a normed finite-dimensional semisimple algebra over R and κ>0. There are s∈N and ε>0, depending on E,κ, such that for every τ∈(0,εκ) and every sufficiently small scale ϱ>0: if η₁,…,η_s are probability measures on E satisfying NC(ε,κ,τ) at scale ϱ, then |(η₁∗⋯∗η_s)^(ξ)| ≤ ϱ^{ετ} for all ξ∈E^\* with ϱ^{-1+ε} ≤ ‖ξ‖ ≤ ϱ^{-1-ε}.* Here ∗ is multiplicative convolution, the Fourier transform is ∫e^{2πi⟨ξ,x⟩}, and NC(ε,κ,τ) holds in particular if (i) supp η ⊂ B(0,ϱ^{-ε}); (ii) η(x+{a:|det_E a| ≤ ϱ^ε}) ≤ ϱ^τ for all x (det_E a is the determinant of y↦ay); (iii) η(W^{(ρ)}) ≤ ϱ^{-ε}ρ^κ for all ρ∈[ϱ,1] and all proper affine subspaces W. (They credit E=R to Bourgain and E=R⊕⋯⊕R to J. Li.) We use E=R and E=C, a two-dimensional real algebra; for E=C the relevant W are the real lines.

**Corollary Q2.** *Let E∈{R,C}, κ∈(0,1). There are s_E(κ)∈N, ε_E(κ)∈(0,κ/8] and N_\*(κ) such that for N ≥ N_\*: if η₁,…,η_s (s=s_E(κ)) are probability measures on {z∈E:|z| ≤ N^{ε}}, ε=ε_E(κ), with η_i(W^{(ρ)}) ≤ N^{ε}ρ^κ for all ρ∈[1/N,1] and all points W (E=R) resp. real lines W (E=C), then |∫exp(i Re(ξz₁⋯z_s))∏dη_i(z_i)| ≤ N^{-ε} for all ξ∈E with N^{1-ε} ≤ |ξ| ≤ N^{1+ε}.*

*Proof.* The conclusion of (Q1) for some ε₀ implies it for every smaller ε₀ (NC becomes stronger, the range of ξ smaller, the bound weaker). So let ε₀ ≤ κ/8 be admissible in (Q1), take τ=ε₀κ/4, ϱ=1/N and ε=ε₀²κ/16. (i), (iii) hold since ε<ε₀. The set x+{|det a| ≤ N^{-ε₀}} is contained in a disc (interval) of radius N^{-ε₀/2}, so (iii) with ρ=2N^{-ε₀/2} gives mass ≤ 2N^{ε−ε₀κ/2} ≤ N^{-τ}. The functional z↦Re(ξz)/2π has norm |ξ|/2π ∈ [N^{1-ε₀},N^{1+ε₀}]. The bound is N^{-ε₀τ} ≤ N^{-ε}. ∎ (Again ε_E(κ) may be decreased.)

**(Q3) Dyatlov–Zahl** [DZ], arXiv:1504.06589v3 (11 May 2016). For a convex cocompact hyperbolic quotient M=Γ\H^n: 𝓑_χ(h)v(y)=(2πh)^{(1−n)/2}∫_{S^{n−1}}|y−y′|^{2i/h}χ(y,y′)v(y′)dy′, χ∈C_0^∞({y≠y′}), |y−y′| the distance in R^n. Definition 1.1: Λ_Γ satisfies the FUP with exponent β>0 if for each ε₁>0 there is ρ∈(0,1) such that ‖1_{Λ(C₁h^ρ)}𝓑_χ(h)1_{Λ(C₁h^ρ)}‖_{L²→L²} ≤ Ch^{β−ε₁}, h∈(0,1), for every C₁ and χ, with C depending on C₁,χ. Theorem 3: *if Λ_Γ satisfies the FUP with exponent β>0, then R(λ)=(−Δ−(n−1)²/4−λ²)^{-1} has finitely many poles in {Im λ>−β+ε₁} for each ε₁>0* (and χR(λ)χ is polynomially bounded there). The standard gap is max(0,(n−1)/2−δ).

**(Q4) Classical facts.** For Γ convex cocompact: (i) there are o∈H^{d+1} and D such that every point of the convex hull of Λ in H^{d+1} is within distance D of Γo; (ii) μ is Ahlfors regular: c r^δ ≤ μ(B(x,r)) ≤ Cr^δ for x∈Λ, 0<r ≤ 1 (Sullivan 1979, Theorem 7, as quoted in [DZ, §5]). By (ii) and finiteness of μ, μ(B(x,r)) ≤ Cr^δ for *all* x∈R^d, r>0.

**Conventions.** C ≥ 1 and c∈(0,1] denote constants that depend on Γ (including its normalisation), on χ or φ,g, and on δ₀; they change from line to line. Exponents called κ_•,ε_•,s_•,k,n,c₃,c_* depend **only on δ₀**. "T large" means T ≥ T₀(Γ,χ,δ₀,…). Directions of lines are elements of R/πZ; ∠ is the distance in R/πZ, so ∠ ∈ [0,π/2].

## 2. Coding by shadows and products of group elements (H³)

Let Γ ⊂ PSL₂(C) be normalised. For γ≠1 put p_γ=γ(∞), q_γ=γ^{-1}(∞) and λ_γ=c^{-2} (c the lower left entry). Then

(2.1) γ(z)=p_γ−λ_γ/(z−q_γ), γ′(z)=λ_γ/(z−q_γ)², γ(z)−γ(z′)=λ_γ(z−z′)/((z−q_γ)(z′−q_γ)).

All p_γ,q_γ lie in a disc B(0,R₀) containing Λ, because a neighbourhood of ∞ is disjoint from its translates. For Möbius maps f,g of the form (2.1) with p_g≠q_f a matrix multiplication gives

(2.2) λ_{fg}=λ_fλ_g(p_g−q_f)^{-2}, q_{fg}=q_g−λ_g/(q_f−p_g).

**Lemma 1.** *There are C₁ ≥ 1, r_Γ>0 such that:*
(i) *dist(p_γ,Λ), dist(q_γ,Λ) ≤ C₁|λ_γ| for γ≠1.*
(ii) *For K ≥ 1 there is C(K) such that for all x∈C, 0<r ≤ ρ: #{γ≠1: r/K ≤ |λ_γ| ≤ Kr, |p_γ−x| ≤ ρ} ≤ C(K)(ρ/r)^δ, and the same with q_γ.*
(iii) *For 0<r ≤ r_Γ there are a finite set S_r ⊂ Γ∖{1} and functions ψ_γ:Λ→[0,1], w_γ:Λ→[0,∞) (γ∈S_r) with: r/C₁ ≤ |λ_γ| ≤ C₁r; #S_r ≤ C₁r^{-δ}; Σψ_γ=1 on Λ; ψ_γ(x)≠0 ⇒ |x−p_γ| ≤ C₁r; at most C₁ of the ψ_γ are ≠0 at a given point;*
 ∫Fψ_γdμ=∫F(γz)w_γ(z)dμ(z) *for bounded Borel F;*
 *0 ≤ w_γ ≤ C₁r^δ, |w_γ(z)−w_γ(z′)| ≤ C₁r^δ|z−z′|; w_γ(z)≠0 ⇒ |z−q_γ| ≥ 1/C₁.*

*Proof.* Let o=(z_o,h_o)∈H³=C×(0,∞) be as in (Q4). The height of γo is |λ_γ|h_o/(|z_o−q_γ|²+h_o²) ≍ |λ_γ|. The point o is within bounded distance of the vertical geodesic over q_γ∈B(0,R₀), which γ maps to the vertical geodesic over p_γ. So

(2.3) γo is within distance C of (p_γ,|λ_γ|), γ≠1.

(i) One of two fixed points of Λ, say z, has |z−q_γ| ≥ c, and γz∈Λ, |γz−p_γ|=|λ_γ|/|z−q_γ| ≤ C|λ_γ|. For q_γ use γ^{-1} (p_{γ^{-1}}=q_γ, λ_{γ^{-1}}=λ_γ).
(ii) By (2.3) and discreteness at most C(K) of the γ in question have (p_γ,r) within a given bounded distance of a given point. So the discs B(p_γ,C′r) have bounded overlap; for suitable C′=C′(K) they have mass ≥ cr^δ by (i); they lie in B(x,ρ+C′r), which has mass ≤ Cρ^δ.
(iii) Let x∈Λ and r small. A geodesic from x to a point y∈Λ with |x−y| ≥ c contains a point at height r at horizontal distance ≤ Cr² from x. By (Q4)(i) there is γ_x∈Γ with γ_xo within a bounded distance of (x,r); then γ_x≠1 for small r, |λ_{γ_x}| ≍ r and |p_{γ_x}−x| ≤ Cr by (2.3). Let {x_i} be a maximal r-separated subset of Λ and {ψ_i} a partition of unity on Λ with ψ_i(x)≠0 ⇒ |x−x_i| ≤ 2r, and Lipschitz constants C/r. Put γ_i=γ_{x_i}, S_r={γ_i}, ψ_γ=Σ_{γ_i=γ}ψ_i (boundedly many i for each γ) and w_γ(z)=ψ_γ(γz)|γ′(z)|^δ. The integral formula is the conformality of μ. If w_γ(z)≠0, then Cr ≥ |γz−p_γ|=|λ_γ|/|z−q_γ|, so |z−q_γ| ≥ c and |γ′(z)| ≤ Cr. On {|z−q_γ| ≥ c/2} the functions ψ_γ∘γ and |γ′|^δ have Lipschitz constants ≤ C and ≤ Cr^δ by (2.1); if w_γ(z)≠0 and |z′−q_γ|<c/2, then |z−z′| ≥ c/2. This gives the Lipschitz bound. The rest is clear ((ii) with ρ=C bounds #S_r). ∎

For each γ≠1 fix p̂_γ∈Λ with |p̂_γ−p_γ| ≤ C₁|λ_γ|.

**Words.** Fix k ≥ 1 and scales 0<s ≤ τ (small), and a₀∈S_s. For A=(a₀,a₁,…,a_k), B=(b₁,…,b_k) with a_j,b_j∈S_τ (j ≥ 1) put E_{AB}=a₀b₁a₁b₂a₂⋯b_ka_k∈Γ. Iterating Lemma 1(iii),

(2.4) ∫Fψ_{a₀}dμ=Σ_{a₁,…,a_k}Σ_B∫F(E_{AB}z)W_{AB}(z)dμ(z), W_{AB}(z)=w_{a₀}(b₁a₁⋯a_kz)w_{b₁}(a₁b₂⋯a_kz)⋯w_{b_k}(a_kz)w_{a_k}(z).

Put size₁=s^δ, size_j=τ^δ (j ≥ 2), and for b∈S_τ, 1 ≤ j ≤ k:

(2.5) ω_j(b)=w_{a_{j−1}}(p̂_b)·w_b(p̂_{a_j}), W̃_{AB}=∏_jω_j(b_j); ω_j(b)≠0 ⇒ ζ_j(b):=τ^{-1}λ_b(p_b−q_{a_{j−1}})^{-2}(q_b−p_{a_j})^{-2}.

ω_j and ζ_j depend on A only through (a_{j−1},a_j).

**Lemma 2.** *Let τ be small (depending on Γ,k).*
(i) *|W_{AB}(z)−W̃_{AB}w_{a_k}(z)| ≤ Cτs^δτ^{2kδ} for z∈Λ.*
(ii) *If ω_j(b)≠0, then |p_b−q_{a_{j−1}}| ≥ c, |q_b−p_{a_j}| ≥ c, hence c ≤ |ζ_j(b)| ≤ C. Moreover ω_j(b) ≤ C₁²size_jτ^δ and Σ_bω_j(b) ≤ C₁³size_j.*
(iii) *Let V(v)=v, or V(v)=(v−p_{a₀})/(u₀−v) with |u₀| ≤ C, |u₀−p_{a₀}| ≥ c. Put m(z)=−1/(z−q_{a_k}) and σ_A=ν λ_{a₀}τ^k∏_{j=1}^kλ_{a_j}, ν=1 resp. ν=(u₀−p_{a₀})^{-1}. If W̃_{AB}≠0 and z,z′∈Λ satisfy w_{a_k}(z)≠0≠w_{a_k}(z′), then*
 V(E_{AB}z)−V(E_{AB}z′)=σ_A·∏_jζ_j(b_j)·(m(z)−m(z′))·(1+O(τ)),
 *csτ^{2k} ≤ |σ_A| ≤ Csτ^{2k}, |E_{AB}′(z)| ≍ sτ^{2k}, and |E_{AB}z−p_{a₀}| ≤ Cs.*

*Proof.* (i) If w_g(z)≠0, then |gz−p̂_g| ≤ Cτ for g∈S_τ. Let f₁=w_{a₀}(b₁a₁⋯a_kz), …, f_{2k+1}=w_{a_k}(z) be the factors of W_{AB}(z) from left to right. For i ≤ 2k the argument of f_i is gz″, where g is the next letter and f_{i+1}=w_g(z″). So if f_{i+1}≠0, replacing the argument of f_i by p̂_g changes f_i by ≤ Cτ·(its maximal size). Replace the arguments one after the other, starting on the left (then f_{i+1} is still unchanged when f_i is treated); each step costs Cτs^δτ^{2kδ}.
(ii) w_{a_{j−1}}(p̂_b)≠0 gives |p̂_b−q_{a_{j−1}}| ≥ 1/C₁, and |p̂_b−p_b| ≤ Cτ; similarly for the other factor. The rest is Lemma 1(iii).
(iii) V has the form (2.1) in the second case with p_V=−1, q_V=u₀, λ_V=u₀−p_{a₀}. Put g₀=V∘a₀; by (2.2) λ_{g₀}=νλ_{a₀} and q_{g₀}=q_{a₀}+O(s). Let g_j=V∘a₀b₁a₁⋯b_ja_j, f_j=g_{j−1}b_j. By (2.2), (ii) and induction q_{f_j}=q_{b_j}+O(τ), q_{g_j}=q_{a_j}+O(τ) and λ_{g_j}=λ_{g_{j−1}}λ_{b_j}(p_{b_j}−q_{a_{j−1}})^{-2}λ_{a_j}(p_{a_j}−q_{b_j})^{-2}(1+O(τ))=λ_{g_{j−1}}·τλ_{a_j}ζ_j(b_j)(1+O(τ)). So λ_{g_k}=σ_A∏ζ_j(b_j)(1+O(τ)). Now apply (2.1) to g_k with |z−q_{a_k}|,|z′−q_{a_k}| ≥ 1/C₁, and note m(z)−m(z′)=(z−z′)/((z−q_{a_k})(z′−q_{a_k})). The size of E_{AB}′ is the case V=id, z′→z. Finally a_kz, b_ka_kz, … are successively within Cτ of p_{a_k},p_{b_k},… by (ii), so |b₁a₁⋯a_kz−q_{a₀}| ≥ c and |E_{AB}z−p_{a₀}| ≤ Cs. ∎

## 3. Decay of sums over the letters b₁,…,b_k

From now on δ ≥ δ₀, δ₀∈(0,1], M:=τ^{-1/4}, M₁:=M^{1/2}. For given (a_{j−1},a_j) let θ_j be the measure on the finite set {b∈S_τ: ω_j(b)≠0} with θ_j({b})=ω_j(b)/(C₁³size_j). Its mass is ≤ 1 and θ_j({b}) ≤ τ^δ.

**Lemma 3 (non-concentration on discs).** *Let κ₁=δ₀/16 and ε_b∈(0,1). For given a_{j−1} call a_j∈S_τ bad if θ_j{ζ_j∈B(z,ρ)}>ρ^{κ₁} for some z∈C, ρ∈[M^{-1},M^{-ε_b}]. For τ ≤ τ₀(Γ,ε_b) at most CM^{-ε_bδ/4}τ^{-δ} elements a_j∈S_τ are bad.*

*Proof.* Fix a_{j−1}, q=q_{a_{j−1}} and ρ∈[M^{-1},2M^{-ε_b}]. Then sup_zθ_j{ζ_j∈B(z,ρ)}² ≤ (θ_j×θ_j){|ζ_j(b)−ζ_j(b′)|<2ρ}, so Σ_{a_j}sup_z(…)² ≤ τ^{2δ}·#𝒯, where 𝒯 is the set of triples (a_j,b,b′) with ω_j(b)≠0≠ω_j(b′), |ζ_j(b)−ζ_j(b′)|<2ρ. Write p=p_{a_j}. The quotient ζ_j(b)/ζ_j(b′) equals R·h(p)², h(p)=(q_{b′}−p)/(q_b−p), R independent of a_j. On 𝒯 we have |h(p)| ≍ 1, |Rh(p)²−1| ≤ Cρ, hence |R| ≍ 1 and h(p) is within Cρ of one of the two roots of h²=1/R. Since |h(p)−h(p₁)|=|q_b−q_{b′}||p−p₁|/(|q_b−p||q_b−p₁|) ≥ c|q_b−q_{b′}||p−p₁|, for given b,b′ with |q_b−q_{b′}| ≥ ρ^{1/2} the points p lie in two sets of diameter ≤ Cρ^{1/2}; as ρ^{1/2} ≥ τ, Lemma 1(ii) allows ≤ C(ρ^{1/2}/τ)^δ elements a_j. For given (a_j,b) there are ≤ C(ρ^{1/2}/τ)^δ elements b′ with |q_b−q_{b′}|<ρ^{1/2}. So #𝒯 ≤ Cτ^{-3δ}ρ^{δ/2}, and by Chebyshev at most Cρ^{δ/4}τ^{-δ} elements a_j satisfy sup_zθ_j{ζ_j∈B(z,ρ)}>ρ^{δ/8}. Sum over the dyadic values ρ=2^{-i} in [M^{-1},2M^{-ε_b}]. For all other a_j and all ρ∈[M^{-1},M^{-ε_b}] we get θ_j{ζ_j∈B(z,ρ)} ≤ (2ρ)^{δ/8} ≤ ρ^{δ/16} ≤ ρ^{κ₁} (as ρ ≤ 1/4). ∎

**Parameters.** All of them depend only on δ₀ (s_E, ε_E from Q2):
- κ₁=δ₀/16; κ_R=κ₁/2, s_R=s_R(κ_R), ε_R=ε_R(κ_R); κ″=κ₁/8, s″=s_C(κ″), ε″=ε_C(κ″);
- c₃=ε″/(17κ″) (<1/100); κ=min{κ₁/16, ε″/16, c₃ε_R/16}; s_C=s_C(κ), ε_C=ε_C(κ), ε₂=ε_C/κ ≤ 1/8;
- n=⌊log₂(1/ε₂)⌋+1, k=s_C+2ns″+ns_R; ε_b=c₃ε₂ε_R/(16κ_R); ε′=¼min{ε_C,ε″,ε_R};
- u_i=2^iε₂log M₁ (0 ≤ i<n). Since 2^{n−1}ε₂ ≤ 1<2^nε₂, the intervals [u_i,2u_i) cover [ε₂log M₁,log M₁], and u_i ≤ log M₁;
- N_min=M^{c₃ε₂/4}.

A=(a₀,…,a_k) is *good* if no a_j is bad for a_{j−1}. By Lemma 3, for each a₀ at most CM^{-ε_bδ/4}τ^{-kδ} of the tuples (a₁,…,a_k) are not good.

**Heavy lines.** Let A be good and 1 ≤ j ≤ k. As long as there are a real line ℓ and ρ∈[M₁^{-1},M₁^{-ε₂}] such that {ζ_j∈ℓ^{(ρ)}} minus the sets already chosen has θ_j-measure >ρ^κ, choose such a pair (ℓ_i,ρ_i) and call this difference F_i. The process stops (θ_j(F_i) ≥ M₁^{-κ}); let F₀ be the remaining set. The F_i, i ≥ 0, partition {ω_j≠0}, and

(3.1) θ_j(F₀∩{ζ_j∈ℓ^{(ρ)}}) ≤ ρ^κ for all lines ℓ and ρ∈[M₁^{-1},M₁^{-ε₂}];
(3.2) F_i ⊂ {ζ_j∈ℓ_i^{(ρ_i)}}, θ_j(F_i)>ρ_i^κ (i ≥ 1).

The *label* of b∈{ω_j≠0} is the i with b∈F_i. A label i=0 has type g; a label i ≥ 1 with −log ρ_i∈[u_ν,2u_ν) (ν minimal) has type (a,ν) if dist(ℓ_i,0)>ρ_i^{c₃} and type (o,ν) if dist(ℓ_i,0) ≤ ρ_i^{c₃}. There are 2n+1 types. Call s_C, 2s″, s_R the *quota* of the types g,(a,ν),(o,ν).

**Classes.** Let 𝔅_A={B: W̃_{AB}≠0}. For B∈𝔅_A the letters b₁,…,b_k have labels; by the choice of k some type occurs at least as often as its quota. Take the first such type in a fixed order and let 𝒥=𝒥(B) be the set of the first [quota] indices j of this type. B,B′∈𝔅_A are in the same *class* 𝒞 if b_j,b_j′ have the same label for all j, and b_j=b_j′ for all j∉𝒥. So in a class b_j is fixed for j∉𝒥 and b_j runs through 𝓕_j=F_{i_j} independently for j∈𝒥. The classes partition 𝔅_A. Put W̃(𝒞)=Σ_{B∈𝒞}W̃_{AB}; then

(3.3) Σ_𝒞W̃(𝒞) ≤ ∏_jC₁³size_j=C s^δτ^{(k−1)δ}.

A class is *negligible* if for some j its label is 0 and θ_j(F₀)<M₁^{-ε_C/4}. Put N(𝒞)=M₁, e^{u_ν/2}, e^{c₃u_ν/2} if the popular type is g, (a,ν), (o,ν). Then

(3.4) N_min ≤ N(𝒞) ≤ M₁, and N(𝒞) takes at most 2n+1 values.

**Proposition 4.** *Let A be good, τ ≤ τ₀(Γ,δ₀).*
(i) *The negligible classes satisfy ΣW̃(𝒞) ≤ CM^{-ε_C/8}s^δτ^{(k−1)δ}.*
(ii) *Let 𝒞 be a non-negligible class of popular type g or (a,ν), N=N(𝒞). Then for N^{1−ε′} ≤ |Ξ| ≤ N^{1+ε′}*
 (3.5) |Σ_{B∈𝒞}W̃_{AB}exp(i Re(Ξ∏_{j=1}^kζ_j(b_j)))| ≤ N^{-ε′}W̃(𝒞).
(iii) *Let 𝒞 be a non-negligible class of popular type (o,ν) ("origin class"). There is a direction ω(𝒞)∈R/πZ with ∠(arg∏_jζ_j(b_j),ω(𝒞)) ≤ CN^{-2} for all B∈𝒞, and (3.5) holds for all Ξ with N^{1−ε′} ≤ |Ξ| ≤ N^{1+ε′} and |Re(Ξe^{iω(𝒞)})| ≥ N^{1/2+ε′}.*

*Proof.* (i) The sum is ≤ Σ_j M₁^{-ε_C/4}∏_iC₁³size_i.

(ii),(iii). For j∈𝒥 let η_j be the probability measure θ_j|\_{𝓕_j}/θ_j(𝓕_j), and Ξ_𝒞=Ξ∏_{j∉𝒥}ζ_j(b_j), so |Ξ_𝒞| ≍ |Ξ|. Because W̃_{AB} is a product, the left side of (3.5) equals W̃(𝒞)·|∫exp(i Re(Ξ_𝒞∏_{j∈𝒥}ζ_j(b_j)))∏_{j∈𝒥}dη_j(b_j)|. We have to bound this integral, I. All |ζ_j| ≍ 1.

*Type g.* N=M₁, θ_j(𝓕_j) ≥ M₁^{-ε_C/4}. By (3.1), η_j{ζ_j∈ℓ^{(ρ)}} ≤ N^{ε_C}ρ^κ for ρ∈[N^{-1},N^{-ε₂}]; for ρ∈[N^{-ε₂},1] this is trivial since N^{ε_C−κε₂}=1. Q2 (E=C, exponent κ, s_C factors) gives |I| ≤ N^{-ε_C}.

*Type (a,ν).* Put u=u_ν, N=e^{u/2}. For j∈𝒥: ρ_{i_j} ≤ e^{-u}=N^{-2}, θ_j(𝓕_j)>e^{-2uκ}=N^{-4κ}, and the line ℓ=ℓ_{i_j} has distance >ρ_{i_j}^{c₃} ≥ e^{-2uc₃}=N^{-4c₃} from 0. Let j≠j′ be in 𝒥. *Claim:* the law of ζ_j(b)ζ_{j′}(b′) under η_j×η_{j′} gives mass ≤ N^{ε″}ρ^{κ″} to W^{(ρ)}, for every line W and ρ∈[1/N,1]. This is trivial for ρ ≥ N^{-ε″/κ″}=N^{-17c₃}. Let ρ<N^{-17c₃}. For z′=ζ_{j′}(b′) the condition ζ_j(b)z′∈W^{(ρ)} means ζ_j(b)∈(z′^{-1}W)^{(Cρ)}; also ζ_j(b)∈ℓ_{i_j}^{(ρ)} (as N^{-2} ≤ ρ).
 – If ∠(z′^{-1}W,ℓ_{i_j}) ≥ ρ^{1/2}, then ζ_j(b) lies in a disc of radius Cρ^{1/2}.
 – Otherwise arg z′ is within ρ^{1/2} of a fixed direction. On the line ℓ_{i_{j′}}, at distance D>N^{-4c₃} from 0, the argument is a monotone function of arc length with derivative D/|z|² ≥ cD on |z| ≤ C. So (allowing for the thickness ρ_{i_{j′}} ≤ N^{-2} ≤ ρ of the strip and |z′| ≥ c) z′ lies in at most two discs of radius Cρ^{1/2}N^{4c₃}.
 Both radii are ≥ M^{-1}, and ≤ CN^{-17c₃/2+4c₃} ≤ CM^{-9c₃ε₂/8} ≤ M^{-ε_b} because N ≥ M^{ε₂/4} (and ε_b ≤ c₃ε₂/128). As A is good, the mass is ≤ CN^{4κ}ρ^{κ₁/2}(1+N^{4c₃κ₁}) ≤ CN^{4κ+32c₃κ″}ρ^{4κ″} ≤ CN^{4κ+32c₃κ″−51c₃κ″}ρ^{κ″} ≤ N^{ε″}ρ^{κ″}. This proves the claim. Q2 (E=C, exponent κ″) applied to s″ disjoint pairs from 𝒥 gives |I| ≤ N^{-ε″}.

*Type (o,ν).* Put u=u_ν, N=e^{c₃u/2}. For j∈𝒥 let e^{iω_j} be the direction of ℓ_{i_j}. Since dist(ℓ_{i_j},0) ≤ ρ_{i_j}^{c₃} and ρ_{i_j} ≤ e^{-u}, we have ζ_j(b)=e^{iω_j}(x_j+iy_j) with |y_j| ≤ 2ρ_{i_j}^{c₃} ≤ 2N^{-2}, x_j=x_j(b) real, |x_j| ≍ 1. Let ω(𝒞)=Σ_{j∉𝒥}arg ζ_j(b_j)+Σ_{j∈𝒥}ω_j mod π; this gives the first assertion of (iii). Moreover Re(Ξ_𝒞∏_𝒥ζ_j)=x∏_𝒥x_j+O(|Ξ|N^{-2}) with x=Re(Ξ_𝒞e^{iΣ_𝒥ω_j}), |x|=∏_{j∉𝒥}|ζ_j|·|Re(Ξe^{iω(𝒞)})| ≥ cN^{1/2+ε′} ≥ N^{1/2}. Put N̂=|x| ≤ CN^{1+ε′}. The error is O(N^{-1+ε′}). For real x₀ and ρ∈[1/N̂,1], |x_j−x₀|<ρ implies ζ_j∈B(e^{iω_j}x₀,3ρ). We claim η_j{|x_j−x₀|<ρ} ≤ N̂^{ε_R}ρ^{κ_R}. This is trivial if ρ ≥ N̂^{-ε_R/κ_R}. If ρ<N̂^{-ε_R/κ_R} ≤ N^{-ε_R/(2κ_R)}, then 3ρ ≤ M^{-ε_b} because N ≥ M^{c₃ε₂/4}, and 3ρ ≥ 1/M; since θ_j(𝓕_j) ≥ e^{-2uκ}=N^{-4κ/c₃} ≥ N̂^{-8κ/c₃} and A is good, the mass is ≤ N̂^{8κ/c₃}(3ρ)^{κ₁} ≤ N̂^{ε_R/2}·3ρ^{2κ_R} ≤ N̂^{ε_R}ρ^{κ_R}. Q2 (E=R, exponent κ_R, s_R factors, at N̂) gives |I| ≤ N̂^{-ε_R}+CN^{-1+ε′} ≤ N^{-ε′}. ∎

## 4. The averaged bound for one shadow

Let 0<s ≤ τ ≤ τ₀, a₀∈S_s, V as in Lemma 2(iii), and k,M,… as in §3. For a good A=(a₀,a₁,…,a_k) and a non-negligible class 𝒞 of 𝔅_A put

 t(𝒞)=N(𝒞)/M ≤ M^{-1/2}, and for e∈S_{t(𝒞)}: U_e=U_e(A)={η∈Λ: w_e(η)w_{a_k}(eη)≠0}.

For η,η′∈U_e: |η−q_e| ≥ c, |eη−p_e| ≤ Ct, |eη−eη′| ≍ t|η−η′|, |eη−q_{a_k}| ≥ c, so with m(z)=−1/(z−q_{a_k})

(4.1) c t(𝒞)|η−η′| ≤ |m(eη)−m(eη′)| ≤ C t(𝒞).

Let 𝒫_{a₀} be the set of all α=(A,𝒞,e,η,η′) with A good, 𝒞 non-negligible, e∈S_{t(𝒞)}, η,η′∈U_e, with the measure 𝐦 which is μ×μ in (η,η′) times the weight τ^{kδ}·W̃(𝒞)/(s^δτ^{(k−1)δ})·t(𝒞)^δ of (A,𝒞,e). By (3.3) and #S_r ≤ C₁r^{-δ} its total mass is ≤ C.

*Restrictions.* Suppose that for each (A,𝒞,e) a Borel set Q(A,𝒞,e) ⊂ Λ is given. For good A, non-negligible 𝒞, B∈𝒞 use in (2.4) in addition the decomposition z=eη, e∈S_{t(𝒞)}, and define a function q:Λ→[0,1] (up to ψ_{a₀}μ-null sets) by

(4.2) ∫F(1−q)ψ_{a₀}dμ=Σ_{(A,𝒞,e)}Σ_{B∈𝒞}∫_{Λ∖Q(A,𝒞,e)}F(E_{AB}eη)W_{AB}(eη)w_e(η)dμ(η).

This is possible because for F ≥ 0 the right side is between 0 and ∫Fψ_{a₀}dμ. Note that Q(A,𝒞,e) does not depend on B∈𝒞.

**Proposition 5.** *There is c_\*>0 depending only on δ₀ such that the following holds for every C₂ that is large enough in terms of Γ and for τ ≤ τ₀(Γ,C₂,δ₀), with a constant C=C(Γ,C₂). Let Ψ be a real Borel function on Λ and D∈C with |D|sτ^{2k} ≤ C₂M and*
(4.3) |Ψ(v)−Ψ(v′)−Re(D(V(v)−V(v′)))| ≤ τ^{1/2} *for v,v′∈Λ∩B(p_{a₀},C₂s)*.
*Then*
 |∫e^{iΨ}qψ_{a₀}dμ|² ≤ C s^{2δ}(M^{-c_\*}+𝐦{α∈𝒫_{a₀}: α is D-bad}),
*where α=(A,𝒞,e,η,η′) is D-bad if η,η′∈Q(A,𝒞,e) and, with Ξ=Dσ_A(m(eη)−m(eη′)) and N=N(𝒞), either* (B1) |Ξ|<N^{1−ε′}, *or* (B2) |Ξ| ≥ N^{1−ε′}, 𝒞 *is an origin class and |Re(Ξe^{iω(𝒞)})|<N^{1/2+ε′}.*

*Proof.* By (2.4) and (4.2) the integral is Σ_{a₁,…,a_k}Σ_B∫…; we discard, with an error ≤ Cs^δM^{-c}: (1) the A that are not good (they are ≤ CM^{-ε_bδ/4}τ^{-kδ} in number, and Σ_BW_{AB} ≤ Cτ^{-kδ}s^δτ^{2kδ}); (2) the B with W̃_{AB}=0 (Lemma 2(i): total ≤ Cτs^δ); (3) the negligible classes (Lemma 2(i), Proposition 4(i)). In the remaining terms we replace W_{AB}(eη) by W̃_{AB}w_{a_k}(eη), with total error ≤ Cτs^δ. There remains ΣΣ_{(A,𝒞)}S(A,𝒞),

 S(A,𝒞)=Σ_{B∈𝒞}W̃_{AB}Σ_{e∈S_t}∫_{Q}e^{iΨ(E_{AB}eη)}ϕ_e(η)dμ(η), ϕ_e(η)=w_{a_k}(eη)w_e(η) ≤ Cτ^δt^δ, t=t(𝒞), Q=Q(A,𝒞,e).

By Cauchy–Schwarz in B and in e, and expanding the square,
 |S(A,𝒞)|² ≤ W̃(𝒞)·#S_t·Σ_e∫∫_{Q²}ϕ_e(η)ϕ_e(η′)|Σ_{B∈𝒞}W̃_{AB}e^{i[Ψ(E_{AB}eη)−Ψ(E_{AB}eη′)]}|dμ(η)dμ(η′).
Here η,η′∈U_e. By Lemma 2(iii) and (4.3), the difference in the exponent is Re(Ξ∏_jζ_j(b_j))+O(τ|Ξ|+τ^{1/2}), and |Ξ| ≤ C|D|sτ^{2k}t ≤ CMt=CN ≤ N^{1+ε′}; so the error is O(τM+τ^{1/2})=O(τ^{1/2}). By Proposition 4 the inner sum is ≤ W̃(𝒞)(N^{-ε′}+Cτ^{1/2}) unless α is D-bad, and always ≤ W̃(𝒞). Put π=τ^{kδ}W̃(𝒞)/(s^δτ^{(k−1)δ}), so W̃(𝒞)τ^δ=πs^δ, Σ_{(A,𝒞)}π ≤ C. We get
 |S(A,𝒞)|² ≤ Cs^{2δ}π²Y, Y=Σ_{e∈S_t}t^δ∫∫_{U_e²}(1_{α D-bad}+M^{-c})dμdμ,
and by Cauchy–Schwarz (Σ|S(A,𝒞)|)² ≤ Cs^{2δ}(Σπ)(ΣπY) ≤ Cs^{2δ}(M^{-c}+𝐦{D-bad}). All exponents c are functions of δ₀ (as δ ≥ δ₀), since N ≥ N_min=M^{c₃ε₂/4}. ∎

**Remark (B1).** If |D| ≥ c·d₀·M/(sτ^{2k}) with some d₀∈(0,1], then (B1) and (4.1) give d₀|η−η′| ≤ CN^{-ε′}. So either d₀ ≤ CN^{-ε′/2} or |η−η′| ≤ CN^{-ε′/2}; the 𝐦-measure of the α with |η−η′| ≤ CN^{-ε′/2} is ≤ CN_min^{-ε′δ/2} ≤ M^{-c}.

## 5. Fourier decay in H³: proof of the lower bound κ(Γ) ≥ c(δ₀)α(Γ) in Theorem 3

Let φ,g be as in the definition of κ(Γ), T large, and 0<α′<α(Γ) (if α(Γ)=0 there is nothing to prove). Take k,… from §3 and s=T^{-2/3}, τ=T^{-ε₄} with ε₄=1/(6k+3/4), so that Tsτ^{2k}=T^{1/3−2kε₄}=τ^{-1/4}=M; also s ≤ τ. Write ∫e^{iTφ}g dμ=Σ_{a₀∈S_s}∫e^{iTφ}gψ_{a₀}dμ. Fix a₀ with gψ_{a₀}≢0 on Λ, v₀=p_{a₀}. On B(v₀,Cs) we have g=g(v₀)+O(s) and Tφ(v)=Tφ(v₀)+Re(D(v−v₀))+O(Ts²), D=T(∂₁φ−i∂₂φ)(v₀), Ts²=T^{-1/3} ≤ τ^{1/2}/4, and cT ≤ |D| ≤ CT. Apply Proposition 5 with V(v)=v, Ψ=Tφ, Q≡Λ, q≡1.

*Bad α.* By the Remark (d₀=1) case (B1) has 𝐦-measure ≤ M^{-c}. In case (B2), |cos(arg D+arg σ_A+arg(m(eη)−m(eη′))+ω(𝒞))|<N^{-1/2+2ε′}, so the direction of m(eη)−m(eη′) is within CN^{-1/2+2ε′} of a direction β that depends only on (a₀,A,𝒞). For fixed η′ the point m(eη) lies in ℓ^{(C t N^{-1/2+2ε′})}, ℓ the line through m(eη′) of direction β. The set S=(m∘e)^{-1}(ℓ) is a circle through η′. It passes through e^{-1}(q_{a_k}) (as m(q_{a_k})=∞), a point within Ct of q_e, at distance ≥ c from η′; so S has radius ≥ c. Since m∘e maps a c-neighbourhood of U_e onto its image with inverse of Lipschitz constant ≤ C/t (by (2.1)), η∈S^{(CN^{-1/2+2ε′})}. The μ-measure of these η is ≤ C(N^{-1/2+2ε′})^{α′} ≤ CN_min^{-α′/4}, because 2ε′ ≤ 1/4.

Hence |∫e^{iTφ}gψ_{a₀}dμ|² ≤ Cs^{2δ}(M^{-c}+N_min^{-α′/4}), and summing over the ≤ Cs^{-δ} elements a₀, |∫e^{iTφ}g dμ| ≤ C(M^{-c/2}+N_min^{-α′/8}). M and N_min are powers of T with exponents depending only on δ₀, and α′<δ<2. So the decay exponent is ≥ c(δ₀)α′. Let α′→α(Γ). ∎

## 6. Theorem 1, and the rest of Theorem 3

Let S ⊂ R^d be a sphere with centre a and radius R, l(x)=(|x−a|²−R²)/(2R), or a hyperplane, l(x)=⟨x−x₀,ν⟩, |ν|=1. If dist(x,S)<r ≤ R, then |l(x)| ≤ 3r/2; if |l(x)| ≤ R/4, then |∇l(x)| ≥ 1/2. Let g=G∘l, G∈C_c^∞(R), G=1 near 0, supported in {|u| ≤ min(1,R)/4}, G ≥ 0. For κ<κ(Γ) we have |∫e^{itl}g dμ| ≤ C min(1,|t|^{-κ}). Let h ≥ 0 be an integrable function on R with h ≥ 1 on [−1,1] and continuous Fourier transform supported in [−1,1] (a multiple of a Fejér kernel). For small r

(6.1) μ(S^{(r)}) ≤ ∫h(l/2r)g dμ ≤ C∫_{−1}^{1}|∫e^{iul(x)/2r}g(x)dμ(x)|du ≤ Cr∫_{|t| ≤ 1/2r}min(1,|t|^{-κ})dt ≤ C r^{min(κ,1)}(1+log(1/r)).

*Theorem 1.* A maximal 2r-separated subset of Λ∩S has ≥ cr^{-s} points for a sequence of r→0; the balls of radius r about them are disjoint, contained in S^{(2r)}, and have mass ≥ cr^δ. So μ(S^{(2r)}) ≥ cr^{δ−s}, and (6.1) gives min(κ,1) ≤ δ−s. ∎

*Theorem 3, upper bound.* For d=2 and circles S of radius R∈[R₁,∞] meeting a fixed neighbourhood of Λ the functions l,g (with one G, chosen for R₁) satisfy the bounds in the definition of κ(Γ) uniformly (|D²l| ≤ C/R). So (6.1) is uniform in S, and α(Γ) ≥ min(κ,1) for all κ<κ(Γ). ∎

*Bounds for α.* A circle through a point x∈Λ satisfies μ(S^{(ρ)}) ≥ μ(B(x,ρ)) ≥ cρ^δ, so α(Γ) ≤ δ. The part of S^{(ρ)} in a fixed disc containing Λ is covered by C/ρ discs of radius 2ρ, so μ(S^{(ρ)}) ≤ Cρ^{δ−1} and α(Γ) ≥ δ−1. With §5 this completes the proof of Theorem 3. ∎

## 7. Three lemmas on circles

Every circle C ⊂ C is the zero set of a function g_C(z)=a|z|²+2Re(b̄z)+e, a,e∈R, b∈C, |b|²−ae=1, unique up to sign (radius 1/|a|; line if a=0). Put n_C(z)=az+b (half the gradient). Then

(7.1) |n_C(z)|²=1+a g_C(z); dist(z,C) ≤ |g_C(z)| ≤ dist(z,C)(2+|a|dist(z,C)).

(For a≠0: |g_C(z)|=||z−z₀|²−R²|/R.) At points with |a g_C(z)| ≤ 3/4 the *direction of C at z* is dir_C(z)=arg n_C(z)+π/2∈R/πZ; on C it is the direction of the tangent. If C,C′ are circles, |Im(n_C(z)·conj n_{C′}(z))|=|n_C||n_{C′}|sin∠(dir_C(z),dir_{C′}(z)).

*Scaling.* If z=z₀+rw, then g̃(w)=g_C(z₀+rw)/r is again of the normalised form, and its n̂(w) equals n_C(z).

**Lemma 6 (three points).** *There is C₅ such that: let g₁,g₂ be normalised and w₁,w₂,w₃∈B(0,4) with mutual distances ≥ d, d ≤ 1, |g_l(w_i)| ≤ ρ (l=1,2; i=1,2,3), C₅ρ ≤ d⁴. Then for one choice of the sign |g₁∓g₂| ≤ C₅ρd^{-4} and |n₁∓n₂| ≤ C₅ρd^{-4} on B(0,4).*

*Proof.* Let 𝒬 be the 4-dimensional space of the functions a|w|²+2Re(b̄w)+e with norm max(|a|,|b|,|e|) and quadratic form q=|b|²−ae. L₁(w)=Re(e^{-iψ}(w−w₂)conj(w−w₃))/(|w₁−w₂||w₁−w₃|), ψ=arg((w₁−w₂)conj(w₁−w₃)), belongs to 𝒬, L₁(w₁)=1, L₁(w₂)=L₁(w₃)=0, ‖L₁‖ ≤ Cd^{-2}; similarly L₂,L₃. The functions of 𝒬 vanishing at w₁,w₂,w₃ are the multiples of g_K, K the circle through the three points. Its radius is ≥ d/2, so ‖g_K‖ ≤ C/d (use |a| ≤ 2/d, |n_K|=1 on K, g_K(w₁)=0). Hence g_l=c_lg_K+E_l, ‖E_l‖ ≤ Cρd^{-2}. From q(g_l)=q(g_K)=1: |1−c_l²| ≤ C|c_l|ρd^{-3}+Cρ²d^{-4}, so |c_l|=1+O(ρd^{-3}) and g_l=±g_K+O(ρd^{-4}). ∎

**Lemma 7 (crossing).** *There is C₆ such that for circles C,C′, a disc Q of radius r, 0<ρ ≤ 1, 0<φ ≤ 1 the set {z∈Q: |g_C(z)| ≤ ρr, |g_{C′}(z)| ≤ ρr, |Im(n_C(z)conj n_{C′}(z))| ≥ φ} is contained in two discs of radius C₆(ρ/φ)^{1/4}r.*

*Proof.* Scale to r=1. Put d=C₆(ρ/φ)^{1/4}; let d ≤ 1. If the claim fails, the set contains three points with mutual distances ≥ d. As d⁴ ≥ C₆⁴ρ, Lemma 6 gives n_C=±n_{C′}+O(φC₆^{-4}) on Q, and |n_C|,|n_{C′}| ≤ 2 at the points in question ((7.1) with |a| ≤ C/d, |g| ≤ ρ). So |Im(n_C conj n_{C′})| ≤ Cφ/C₆⁴<φ, a contradiction for large C₆. ∎

**Lemma 8 (few classes of heavy circles).** *Let ν be a measure on C with total mass ≤ C₇ and ν(B(z,ρ)) ≤ C₇ρ^δ for all z,ρ, δ₀ ≤ δ<2. There are c₈,C₈>0 (depending on C₇,δ₀) such that: let Q be a disc of radius r ≤ 1/c₈, 0<θ ≤ 1, d=c₈θ^{2/δ}, 0<w ≤ c₈d⁴, and let 𝓗 be the set of circles C with ν(Q∩C^{(wr)}) ≥ θr^δ. There is 𝓗⁰ ⊂ 𝓗 with ≤ C₈θ^{-2} elements such that for each C∈𝓗 there are C⁰∈𝓗⁰ and a sign with |g_C∓g_{C⁰}| ≤ C₈wd^{-4}r and |n_C∓n_{C⁰}| ≤ C₈wd^{-4} on Q. Moreover |g_C| ≤ 3wr on C^{(wr)} for C∈𝓗.*

*Proof.* Scale to r=1 (ν is replaced by r^{-δ}ν∘(scaling), restricted to Q; its mass is ≤ C). If C∈𝓗, then Q∩C^{(w)} has diameter ≥ cθ^{1/δ} ≥ 8d, so C has radius ≥ d ≥ w and |g_C| ≤ 3w on C^{(w)} by (7.1). Let 𝓗⁰ be a maximal subset of 𝓗 no two members of which are related as in the assertion. For different C,C′∈𝓗⁰ the set Q∩C^{(w)}∩C′^{(w)} does not contain three points with mutual distances ≥ d (Lemma 6 with ρ=3w), so it is contained in two discs of radius d and has ν-mass ≤ Cd^δ ≤ θ²/(4C) with C the bound for ν(Q). For C₁,…,C_J∈𝓗⁰: (Jθ)² ≤ (∫_QΣ1_{C_j^{(w)}}dν)² ≤ ν(Q)Σ_{i,j}ν(Q∩C_i^{(w)}∩C_j^{(w)}) ≤ CJ·C+J²θ²/4, so J ≤ Cθ^{-2}. ∎

## 8. Proof of Theorem 6

**8.0 Setting.** Let δ₀∈(0,1), δ=δ_Γ ≥ δ₀. For the FUP we need two translates of μ. Let v₁,v₂∈B(0,1), Λ_i=Λ+v_i, μ_i=μ(·−v_i). We bound B f(x)=∫|x−y|^{iT}χ(x,y)f(y)dμ₂(y) from L²(μ₂) to L²(μ₁), with constants independent of v₁,v₂. A simultaneous translation of both variables (and of χ) changes nothing, so we may assume v₂=0 or v₁=0 when convenient; "constants depend on χ" means: on ‖χ‖_{C¹}, supp χ and the distance c_χ of supp χ to the diagonal.

*Exact bilinear form of the phase.* For pairwise different points a direct computation gives

(8.1) log|u−v|=log|u−v₀|+log|u₀−v|−log|u₀−v₀|+log|1+U(u)V(v)|, U(u)=(u−u₀)/(u−v₀), V(v)=(v−v₀)/(u₀−v).

(1+UV=(u−v)(u₀−v₀)/((u−v₀)(u₀−v)).) V is as in Lemma 2(iii) if v₀=p_{a₀}. U is injective, U(v₀)=∞, and U(u)−U(u′)=(u₀−v₀)(u−u′)/((u−v₀)(u′−v₀)). If |u₀−v₀| ≥ c, |u−u₀| ≤ r, |v−v₀| ≤ Cs with small r,s, then |U| ≤ Cr, |V| ≤ Cs and, since log|1+w|=Re w+O(|w|²),

(8.2) T log|1+U(u)V(v)|=T Re(U(u)V(v))+O(Tr²s²).

U^{-1}(ℓ) is, for a line ℓ, a circle through v₀; U and U^{-1} are Lipschitz with constants C on the discs in question.

*Parameters.* k,n,… and all exponents ε_•,κ_•,c₃,ε′,c_* are those of §3 and Prop. 5; they depend only on δ₀. There are two sets of scales. The *transposed* one: τ′=T^{-ε₄′}, ε₄′=1/(8k+8), M′=τ′^{-1/4}, N′_min=M′^{c₃ε₂/4}, ϖ′=N′_min^{-1/4}. The *direct* one: τ=T^{-ε₄}, ε₄=ε₄′·min{1/10, c₃ε₂/(16(2k+2))}, M=τ^{-1/4}, N_min=M^{c₃ε₂/4}, ϖ=N_min^{-1/4}. So all these numbers are powers of T with exponents depending only on δ₀, and

(8.3) τ^{-4k-1},τ′^{-4k-1} ≤ T^{1/2}; ϖ′ ≤ ϖ^{10}; τ^{-(2k+2)} ≤ N′_min.

Further ε₆=δ₀/400, ε₇=ε₆ε₄/(4ε₄′), ε₇′=4ε₇; then ϖ′^{ε₇′}=ϖ^{ε₆} and ε₇′ ≤ ε₆. By decreasing ε₆ (if necessary, depending only on δ₀) we also have ϖ′^{-ε₇} ≤ M′^{c_*/8}. Let r₁=r_χ be a dyadic number, small in terms of Γ,χ, but independent of T.

*Levels.* Fix dyadic grids of half-open squares (their position plays no role; in a translation of the variables they are translated too). Let r₁>r₂>⋯>r_m be dyadic with r_{j+1}∈(½ϖ^{1/2}r_j,ϖ^{1/2}r_j] and r_m the last one with r_m ≥ Mτ^{-2k-1}/T. Then m is bounded in terms of δ₀. I_j(x) is the square of side r_j that contains x.

**8.1 Direct levels.** Let I be a square of side r=r_j. A circle C is *heavy for I* if μ₁(I∩C^{(ϖr)}) ≥ ϖ^{ε₆}r^δ. Let P_j be the set of all x∈Λ₁ such that x∉C^{(ϖr_j)} for all circles C that are heavy for I_j(x).

**Lemma 9.** ‖1_{P_j}B‖_{L²(μ₂)→L²(μ₁)} ≤ C(M^{-c}+ϖ^{ε₆})^{1/4}, 1 ≤ j ≤ m.

*Proof.* Let v₂=0. Put r=r_j, s=M/(Trτ^{2k}); then s ≤ τ by the choice of r_m. For a₀∈S_s let B_{a₀}f(x)=∫|x−y|^{iT}χ(x,y)ψ_{a₀}(y)^{1/2}f(y)dμ(y), so Bf=Σ_{a₀}B_{a₀}(ψ_{a₀}^{1/2}f), and for a square I
 ‖1_{P_j∩I}Bf‖² ≤ #S_s·Σ_{a₀}‖1_{P_j∩I}B_{a₀}‖²‖ψ_{a₀}^{1/2}f‖².
It suffices to show, with β:=M^{-c}+ϖ^{ε₆},

(8.4) ‖1_{P_j∩I}B_{a₀}‖² ≤ Cr^δs^δβ^{1/2},

because #S_s ≤ Cs^{-δ}, there are ≤ Cr^{-δ} squares I meeting Λ₁, and Σ‖ψ_{a₀}^{1/2}f‖²=‖f‖². The left side of (8.4) is at most the Hilbert–Schmidt norm of 1_{P_j∩I}B_{a₀}B_{a₀}^*1_{P_j∩I}, i.e. (∫∫_{(P_j∩I)²}|K|²dμ₁dμ₁)^{1/2}, K(x,x′)=∫e^{iΨ}χ(x,v)χ̄(x′,v)ψ_{a₀}(v)dμ(v), Ψ(v)=T log|x−v|−T log|x′−v|. Let v₀=p_{a₀} and let u₀ be the centre of I. If K≢0, then |u₀−v₀| ≥ c_χ/2 (r₁,s small). Replacing χ(x,v)χ̄(x′,v) by χ(x,v₀)χ̄(x′,v₀) costs O(s^{1+δ}). By (8.1), (8.2) Ψ satisfies (4.3) with D=T(U(x)−U(x′)), up to an additive constant and the error O(Tr²s²)=O(M²τ^{-4k}/T) ≤ ½τ^{1/2} by (8.3). As |D| ≤ CTr, |D|sτ^{2k} ≤ CM. Proposition 5 with Q≡Λ gives |K(x,x′)|² ≤ Cs^{2δ}(M^{-c}+𝐦{α D-bad}). So

 ∫∫_{(P_j∩I)²}|K|² ≤ Cs^{2δ}(M^{-c}r^{2δ}+sup-part), sup-part=∫𝐦(dα)(μ₁×μ₁){(x,x′)∈(P_j∩I)²: α is D-bad}.

(B1): |D| ≥ cT|x−x′| and M/(sτ^{2k})=Tr, so by the Remark in §4 with d₀=|x−x′|/(2r) either |x−x′| ≤ CN^{-ε′/2}r (for given x this has μ₁-measure ≤ CM^{-c}r^δ) or α lies in a set of 𝐦-measure ≤ M^{-c}. (B2): with Z=σ_A(m(eη)−m(eη′))e^{iω(𝒞)} we have |cos(arg(U(x)−U(x′))+arg Z)|<N^{-1/2+2ε′}. For given α and x′ let ℓ be the line through U(x′) of direction π/2−arg Z and C=U^{-1}(ℓ), a circle through x′. Then dist(U(x),ℓ) ≤ CrN^{-1/2+2ε′}, so dist(x,C) ≤ CrN^{-1/2+2ε′}<ϖr (ϖ=N_min^{-1/4}, 2ε′ ≤ 1/8). As x′∈C and x′∈P_j∩I, C is not heavy for I, so these x have μ₁-measure ≤ ϖ^{ε₆}r^δ. Together the sup-part is ≤ Cr^{2δ}β. This proves (8.4). ∎

**8.2 The transposed level.** Now let v₁=0, so Λ₁=Λ, μ₁=μ, and x is the fine variable. Put s=M′/(Tr₁τ′^{2k}); by (8.3) s ≤ T^{-1/2} ≤ τ′. Below, S_s,S_{τ′},t(𝒞)=N(𝒞)/M′,𝐦,… refer to the transposed scales. Let a₀∈S_s, x₀=p_{a₀}, and let J be a square of the grid of side r₁ with centre y_J, |y_J−x₀| ≥ c_χ/2 (for all other pairs (a₀,J) we have ψ_{a₀}(x)χ(x,y)=0 for y∈J, so they play no role). We use (8.1) with v=x, v₀=x₀, u=y, u₀=y_J: U(y)=(y−y_J)/(y−x₀), V(x)=(x−x₀)/(y_J−x).

*Heavy lines on the y-side.* Choose successively lines ℓ₁,ℓ₂,… and sets Y_i={y∈J∩Λ₂: U(y)∈ℓ_i^{(ϖ′)}}∖(Y₁∪⋯∪Y_{i−1}) with μ₂(Y_i) ≥ ϖ′^{ε₇}, as long as possible; there are i_max ≤ Cϖ′^{-ε₇} steps. Let Y₀ be the rest of J∩Λ₂. Every line ℓ satisfies μ₂{y∈Y₀: U(y)∈ℓ^{(ϖ′)}}<ϖ′^{ε₇}.

*Restrictions on the x-side.* Let Q₀≡Λ. For i ≥ 1 let Q_i(A,𝒞,e)=Λ if 𝒞 is not an origin class. If it is, put β_i=π/2−arg σ_A−ω(𝒞)−arg ℓ_i∈R/πZ and Q_i(A,𝒞,e)=Λ∖Z_i, where Z_i is the union of the sets {η∈U_e: m(eη)∈ℓ^{(ϖ′^{1/4}t(𝒞))}} over all lines ℓ of direction β_i for which this set has μ-measure ≥ ϖ′^{ε₇′}. Let q_i=q_i^{a₀,J} be the function (4.2) for Q_i; q₀=1.

Since Σ_{a₀}ψ_{a₀}=1 and the Y_i partition J∩Λ₂, B=𝒢+ℛ with
 𝒢f=Σ_{a₀,J}Σ_{i≥0}ψ_{a₀}q_iB(1_{Y_i}f), ℛf=Σ_{a₀,J}Σ_{i≥1}ψ_{a₀}(1−q_i)B(1_{Y_i}f).

**Lemma 10.** ‖𝒢‖_{L²(μ₂)→L²(μ₁)} ≤ C(ϖ′^{ε₇/4}+M′^{-c}).

*Proof.* ‖q_i^{1/2}ψ_{a₀}^{1/2}B1_{Y_i}‖⁴ ≤ ∫∫_{Y_i²}|K_i|²dμ₂dμ₂, K_i(y,y′)=∫e^{iΨ}χ̄(x,y)χ(x,y′)q_iψ_{a₀}dμ(x), Ψ(x)=T log|x−y′|−T log|x−y|. As in Lemma 9, Proposition 5 applies with D=T(U(y′)−U(y)), Q=Q_i: the error in (4.3) is O(Tr₁²s²) ≤ ½τ′^{1/2}, |D|sτ′^{2k} ≤ CM′. So ∫∫_{Y_i²}|K_i|² ≤ Cs^{2δ}(M′^{-c_\*}+∫𝐦(dα)(μ₂×μ₂){(y,y′)∈Y_i²: α D-bad}). (B1) contributes ≤ CM′^{-c} as before (we take c_\* so small that c=c_\* works). Consider (B2), with N=N(𝒞), N^{-1/2+2ε′} ≤ ϖ′^{3/2}:

(8.5) ∠(arg(U(y)−U(y′))+arg(m(eη)−m(eη′)), π/2−arg σ_A−ω(𝒞)) ≤ 2ϖ′^{3/2}.

If i=0, then for given α,y′ the point U(y) is within Cϖ′^{3/2}<ϖ′ of a line, so y lies in a set of measure <ϖ′^{ε₇}. Let i ≥ 1. The pairs with |U(y)−U(y′)|<ϖ′^{1/2} have measure ≤ Cϖ′^{δ/2}. For the other pairs U(y),U(y′)∈ℓ_i^{(ϖ′)} gives ∠(arg(U(y)−U(y′)),arg ℓ_i) ≤ Cϖ′^{1/2}, so by (8.5) the direction of m(eη)−m(eη′) is within Cϖ′^{1/2} of β_i. With ℓ the line through m(eη′) of direction β_i, both η and η′ belong to H={η₁∈U_e: m(eη₁)∈ℓ^{(ϖ′^{1/4}t(𝒞))}} by (4.1). Since η′∈Q_i, η′∉Z_i, we have μ(H)<ϖ′^{ε₇′}. So for given (A,𝒞,e),η′ and (y,y′) the bad η have measure <ϖ′^{ε₇′}. Altogether (note ε₇′<δ/2)
 ‖q_i^{1/2}ψ_{a₀}^{1/2}B1_{Y_i}‖² ≤ Cs^δ(M′^{-c_\*/2}+ϖ′^{ε₇′/2}) (i ≥ 1), and ≤ Cs^δ(M′^{-c_\*/2}+ϖ′^{ε₇/2}) (i=0).
At each x only boundedly many ψ_{a₀} are ≠0 and there are boundedly many J. By Cauchy–Schwarz over the ≤ 1+i_max values of i ≥ 1 and 0 ≤ ψ_{a₀}q_i ≤ 1,
 ‖𝒢f‖² ≤ CΣ_{a₀,J}{‖ψ_{a₀}^{1/2}B1_{Y₀}f‖²+i_maxΣ_{i≥1}‖q_i^{1/2}ψ_{a₀}^{1/2}B1_{Y_i}f‖²} ≤ C{M′^{-c_\*/2}+ϖ′^{ε₇/2}+ϖ′^{-ε₇}(M′^{-c_\*/2}+ϖ′^{2ε₇})}‖f‖²,
using #S_s ≤ Cs^{-δ} and Σ_i‖1_{Y_i}f‖² ≤ ‖f‖². As ϖ′^{-ε₇} ≤ M′^{c_\*/8} the claim follows. ∎

**Lemma 11 (where ℛ lives).** *The kernel of ℛ is bounded by C. For (μ₁×μ₂)-almost all (x,y) at which it is ≠0 there are: a point x₀ with |x−x₀| ≤ Cs, a circle C₂∋x₀ of radius ≥ c with y∈C₂^{(Cϖ′)} and μ₂(C₂^{(Cϖ′)}) ≥ ϖ′^{ε₇}; and a number s^♯=N/T, where N is one of the ≤ 2n+1 values N(𝒞) (so N′_min/T ≤ s^♯ ≤ M′/T), such that the line L^\* through x **orthogonal to the tangent of C₂ at x₀** satisfies*
 μ₁(B(x,Cs^♯)∩L^{\*(Cϖ′^{1/4}s^♯)}) ≥ c(s^♯)^δϖ′^{ε₇′}.

*Proof.* For given x,y the kernel is Σ_{a₀}ψ_{a₀}(x)(1−q_i(x))|x−y|^{iT}χ(x,y) with J∋y and i determined by a₀,y; so it is bounded. If it is ≠0, then for some a₀,J,i ≥ 1 we have y∈Y_i and, up to a null set, by (4.2) x=E_{AB}eη with A good, 𝒞 a non-negligible class, B∈𝒞, η∈Λ∖Q_i(A,𝒞,e) and W_{AB}(eη)w_e(η)≠0. So 𝒞 is an origin class and η∈Z_i: there is a line ℓ of direction β_i such that H={η₁∈U_e: m(eη₁)∈ℓ^{(ϖ′^{1/4}t)}} contains η and μ(H) ≥ ϖ′^{ε₇′} (t=t(𝒞), N=N(𝒞)=M′t). Put x₀=p_{a₀} and C₂=U^{-1}(ℓ_i). C₂ passes through x₀ and within Cϖ′ of y, and |y−x₀| ≥ c, so its radius is ≥ c; Y_i ⊂ C₂^{(Cϖ′)}.

For η₁∈H put x₁=E_{AB}eη₁∈Λ. By Lemma 2(iii) V(x₁)−V(x)=σ_A∏ζ_j(b_j)(m(eη₁)−m(eη))(1+O(τ′)). By Proposition 4(iii) arg∏ζ_j(b_j)=ω(𝒞)+O(N^{-2}) mod π, and N^{-2} ≤ ϖ′. So V(x₁)−V(x) lies within C|σ_A|t(ϖ′^{1/4}+ϖ′+τ′) of the line through 0 with direction arg σ_A+ω(𝒞)+β_i=π/2−arg ℓ_i. Here |σ_A|t ≍ sτ′^{2k}t=N/(Tr₁) ≍ s^♯ and τ′ ≤ ϖ′^{1/4}. By (2.1) for V, V(x₁)−V(x)=(y_J−x₀)(x₁−x)/((y_J−x)(y_J−x₁))=(x₁−x)(y_J−x₀)^{-1}(1+O(s)). Hence |x₁−x| ≤ Cs^♯ and x₁∈L^{\*(Cϖ′^{1/4}s^♯)}, where L^\* is the line through x with direction θ^\*=arg(y_J−x₀)+π/2−arg ℓ_i.

As y→x₀ along C₂, U(y)→∞ along ℓ_i and U(y)(y−x₀)→x₀−y_J; so the tangent of C₂ at x₀ has direction arg(y_J−x₀)−arg ℓ_i=θ^*−π/2.

Finally, by Lemma 2(iii) and |e′(η₁)| ≍ t on U_e, |(E_{AB}e)′| ≍ sτ′^{2k}t ≍ s^♯ on H, so μ(E_{AB}e(H))=∫_H|(E_{AB}e)′|^δdμ ≥ c(s^♯)^δϖ′^{ε₇′}. ∎

**8.3 Directions do not turn.** Let 𝔛=Λ₁∖(P₁∪⋯∪P_m). For x∈𝔛 and each j there is a circle C heavy for I_j(x) with x∈C^{(ϖr_j)}; call every such circle *j-admissible for x*. Its direction dir_C(x) is defined, since the radius of C is ≥ 4ϖr_j (Lemma 8 and its proof). By Lemma 8 with ν=μ₁ (or μ₂), θ=cϖ^{ε₆}, w=ϖ we have d ≥ cϖ^{2ε₆/δ}, wd^{-4} ≤ Cϖ^{1−8ε₆/δ} ≤ ϖ^{1−1/40}.

Let 𝔈 be the union of the following subsets of 𝔛 (the constants C,c in the second and the third set are those of Lemma 11):
 𝔈_j (1 ≤ j<m): there are a j-admissible C and a (j+1)-admissible C′ for x with ∠(dir_C(x),dir_{C′}(x)) ≥ ϖ^{1/8};
 𝔈^♯_N (for each of the ≤ 2n+1 values N, with s^♯=N/T and j^\*=min{j: r_j ≤ s^♯}): there are a j^\*-admissible C and a line L∋x with μ₁(B(x,Cs^♯)∩L^{(Cϖ′^{1/4}s^♯)}) ≥ c(s^♯)^δϖ′^{ε₇′} and ∠(dir_C(x),dir L) ≥ ϖ^{1/8};
 𝔈_∞: there are a 1-admissible C and a circle C₂ of radius ≥ c with μ₂(C₂^{(Cϖ′)}) ≥ ϖ′^{ε₇}, dist(x,C₂) ≤ Cs and ∠(dir_C(x),dir_{C₂}(x)) ≥ 1.

(j^\* exists: r_m ≤ 2ϖ^{-1/2}Mτ^{-2k-1}/T ≤ 2M²τ^{-2k-1}/T=2τ^{-2k-3/2}/T ≤ τ^{-2k-2}/T ≤ N′\_min/T ≤ s^♯. For large T, r₁>s^♯, so j^\* ≥ 2 and r_{j^\*} ≥ ½ϖ^{1/2}s^♯.)

**Lemma 12.** μ₁(𝔈) ≤ Cϖ^{δ₀/20}.

*Proof.* 𝔈_j. Let I′ be a square of side r′=r_{j+1}, I ⊃ I′ the square of side r=r_j, r ≤ 2ϖ^{-1/2}r′. Lemma 8 for the discs of radius r and r′ about the centres of I and I′ gives sets 𝓗⁰,𝓗′⁰ of ≤ Cϖ^{-2ε₆} circles. If x∈𝔈_j∩I′ with C,C′, take the corresponding C⁰,C′⁰. Then |g_{C⁰}(x)| ≤ Cϖ^{1−1/40}r ≤ Cϖ^{1/2−1/40}r′, |g_{C′⁰}(x)| ≤ Cϖ^{1−1/40}r′, and since the normals change by ≤ Cϖ^{1−1/40}, |Im(n_{C⁰}(x)conj n_{C′⁰}(x))| ≥ cϖ^{1/8}. By Lemma 7 x lies, for each of the ≤ Cϖ^{-4ε₆} pairs, in two discs of radius C(ϖ^{1/2−1/40−1/8})^{1/4}r′ ≤ ϖ^{1/12}r′. So μ₁(𝔈_j∩I′) ≤ Cϖ^{-4ε₆+δ/12}r′^δ. Sum over the ≤ Cr′^{-δ} squares I′ meeting Λ₁: μ₁(𝔈_j) ≤ Cϖ^{δ/12−δ₀/100} ≤ Cϖ^{δ₀/20}. (The proof shows that 𝔈_j is contained in a finite union of discs with this total measure; we replace 𝔈_j, and the sets below, by these Borel sets.)

 𝔈^♯_N. Let r′=r_{j^*}∈[½ϖ^{1/2}s^♯,s^♯] and I′ a square of side r′. If x∈I′, then B(x,Cs^♯) lies in a disc Q of radius C′s^♯ about the centre of I′. Lemma 8 for Q, w=C″ϖ′^{1/4}, θ=c″ϖ′^{ε₇′} gives ≤ Cϖ′^{-2ε₇′}=Cϖ^{-2ε₆} circles; wd^{-4} ≤ Cϖ′^{1/4−8ε₇′/δ} ≤ ϖ′^{1/5} (8ε₇′/δ ≤ 1/50; also w ≤ c₈d⁴). For the representative L⁰ of L: |g_{L⁰}(x)| ≤ Cϖ′^{1/5}s^♯ ≤ Cϖ²·ϖ^{-1/2}r′ ≤ ϖr′. The circle C is treated as before. Lemma 7 gives discs of radius C(ϖ^{1−1/40−1/8})^{1/4}r′ ≤ ϖ^{1/12}r′, and we conclude as for 𝔈_j.

 𝔈_∞. For C use Lemma 8 at level 1. For C₂ use Lemma 8 with ν=μ₂ and a fixed disc Q ⊃ Λ₁∪Λ₂, w=Cϖ′, θ=cϖ′^{ε₇}: ≤ Cϖ′^{-2ε₇} ≤ Cϖ^{-2ε₆} circles C₂⁰; |g_{C₂⁰}(x)| ≤ Cs+ϖ′^{1/2} ≤ ϖ. Now φ ≥ c, so Lemma 7 gives discs of radius Cϖ^{(1−1/40)/4}, and μ₁(𝔈_∞) ≤ Cϖ^{-4ε₆+δ/5}. ∎

**Lemma 13.** *If x∈𝔛∖𝔈, then the kernel of ℛ vanishes at (x,y) for μ₂-almost all y* (for μ₁-almost all such x).

*Proof.* Otherwise Lemma 11 gives x₀,C₂,s^♯=N/T,L^\*. Choose j-admissible circles C^{(j)} for x, 1 ≤ j ≤ j^\*. Since x∉𝔈, the direction of C^{(1)} at x differs from that of L^\* by ≤ (j^\*−1)ϖ^{1/8}+ϖ^{1/8} ≤ mϖ^{1/8}. The direction of C₂ at x₀ is orthogonal to L^\*; since C₂ has radius ≥ c and |x−x₀| ≤ Cs, ∠(dir_{C₂}(x),dir_{C₂}(x₀)) ≤ Cs. So ∠(dir_{C^{(1)}}(x),dir_{C₂}(x)) ≥ π/2−mϖ^{1/8}−Cs ≥ 1 and x∈𝔈_∞, a contradiction. ∎

**8.4 End of the proof.** By Lemmas 12, 13 and the boundedness of its kernel, ‖1_𝔛ℛ‖² ≤ ‖1_𝔛ℛ‖²_{HS} ≤ Cμ₁(𝔈)μ₂(Λ₂) ≤ Cϖ^{δ₀/20}. Since Λ₁=𝔛∪P₁∪⋯∪P_m,
 ‖B‖ ≤ Σ_{j=1}^m‖1_{P_j}B‖+‖𝒢‖+‖1_𝔛ℛ‖ ≤ C(M^{-c}+ϖ^{ε₆})^{1/4}+C(ϖ′^{ε₇/4}+M′^{-c})+Cϖ^{δ₀/40} ≤ CT^{-ε}
with ε=ε(δ₀)>0. For v₁=v₂=0 this is the first assertion of Theorem 6. ∎

**8.5 From B_T to the fractal uncertainty principle.** *Proof of (a).* Rotate the sphere S² ⊂ R³ such that the north pole lies in Ω(Γ) and has trivial stabiliser; this does not change |y−y′|. Under stereographic projection Π:S²∖{north pole}→C we have |y−y′|=2|z−z′|(1+|z|²)^{-1/2}(1+|z′|²)^{-1/2} for z=Π(y), z′=Π(y′). So |y−y′|^{2i/h} is |z−z′|^{2i/h} times a unimodular function of z and one of z′. The neighbourhoods Λ(C₁h^ρ) in S² lie, for small h, in a fixed compact part of S²∖{north pole}, on which Π is bi-Lipschitz with smooth Jacobian. Hence it suffices to prove, for T=2/h, Λ(r)={z∈C: dist(z,Λ) ≤ r}, 𝖡f(x)=(2πh)^{-1}∫_C|x−y|^{iT}χ(x,y)f(y)dy with χ∈C_c^∞ vanishing near the diagonal, 0<ρ<1 and C₁ ≥ 1:

(8.6) ‖1_{Λ(C₁h^ρ)}𝖡1_{Λ(C₁h^ρ)}‖_{L²(C)→L²(C)} ≤ Ch^{1−δ+ε−4(1−ρ)}.

Given ε₁>0 choose ρ with 4(1−ρ) ≤ ε₁; this is the FUP with exponent 1−δ+ε.

Let 𝒵 be a maximal h-separated subset of B(0,C₁h^ρ); #𝒵 ≤ Ch^{-2(1−ρ)}, and Λ(C₁h^ρ) ⊂ ∪_{v∈𝒵}(Λ+v)(h). So it suffices to show ‖1_{X₁}𝖡1_{X₂}‖ ≤ Ch^{1−δ+ε} for X_i=(Λ+v_i)(h), |v_i| ≤ 1/2, uniformly in v₁,v₂. Let μ_i be the translate of μ by v_i. For y∈X_i we have ch^δ ≤ μ_i(B(y,2h)) ≤ Ch^δ. Let f be supported in X₂, F=𝖡f. Writing 1=∫1_{|y−y₁|<2h}μ₂(B(y,2h))^{-1}dμ₂(y₁) and y=y₁+w we get

 F(x)=∫_{|w|<2h}F_w(x)dw, F_w(x)=(2πh)^{-1}∫|x−y₁−w|^{iT}χ(x,y₁+w)f_w(y₁)dμ₂(y₁), f_w(y₁)=f(y₁+w)/μ₂(B(y₁+w,2h)).

In the same way ‖1_{X₁}F‖² ≤ Ch^{-δ}∫_{|w′|<2h}∫|F(x₁+w′)|²dμ₁(x₁)dw′. For fixed w,w′ the map f_w↦F_w(·+w′) is, up to the factor (2πh)^{-1}, the operator of 8.0 for the translates of μ by v₁+w′ and v₂+w. So ‖F_w(·+w′)‖\_{L²(μ₁)} ≤ Ch^{-1+ε}‖f_w‖\_{L²(μ₂)}, and by Cauchy–Schwarz in w
 ‖F(·+w′)‖\_{L²(μ₁)} ≤ Ch^{-1+ε}·h·(∫‖f_w‖²_{L²(μ₂)}dw)^{1/2} ≤ Ch^{ε−δ/2}‖f‖,
since ∫∫|f(y₁+w)|²μ₂(B(y₁+w,2h))^{-2}1_{|w|<2h}dμ₂(y₁)dw=∫|f(y)|²μ₂(B(y,2h))^{-1}dy. Therefore ‖1_{X₁}F‖² ≤ Ch^{-δ}·h²·h^{2ε−δ}‖f‖². ∎

*Proof of (b).* This is (a) and (Q3) with n=3. For the consequences stated after Theorem 6: for δ ≤ 1 take δ₀=min(δ,1/2) (or any value ≤ δ in (0,1)); with η=ε(1/2)/2 every Γ with 1 ≤ δ_Γ ≤ 1+η has 1−δ_Γ+ε(1/2) ≥ η. ∎

## 9. Groups with prescribed δ: proofs of Theorems 2, 4, 5

**9.1 Conventions.** Isom(H^{d+1}) acts on R^d∪{∞}, d ≥ 2, by Möbius maps. If γ∞≠∞, then with p_γ=γ∞, q_γ=γ^{-1}∞ and some λ_γ>0

(9.1) |γ′(x)|=λ_γ|x−q_γ|^{-2}, |γx−p_γ|=λ_γ/|x−q_γ|, |γx−γy|=(|γ′(x)||γ′(y)|)^{1/2}|x−y|.

For a normalised discrete Γ let S_Γ(σ)=Σ_{γ≠1}λ_γ^σ. As in (2.3), dist(o,γo)=log(1/λ_γ)+O(1); so S_Γ(σ)<∞ for σ>δ_Γ and =∞ for σ<δ_Γ. If x_\*∈R^d has a neighbourhood without points q_γ, then |γ′(x_\*)| ≍ λ_γ, so S_Γ(σ)<∞ iff Σ_γ|γ′(x_\*)|^σ<∞. If Γ is convex cocompact and non-elementary, then S_Γ(σ)→∞ as σ↓δ_Γ: by the proof of Lemma 1(iii) (valid for all d), for each small r the balls B(p_γ,Cr) with r/C ≤ λ_γ ≤ Cr cover Λ; there are ≥ cr^{-δ} of them, so S_Γ(δ_Γ)=∞.

For a closed ball B=B̄(a,r) let ι_B(x)=a+r²(x−a)/|x−a|² be the inversion in ∂B (λ=r², p=q=a); it maps the complement of B in R^d∪{∞} onto int B. For a finite family 𝓑 of pairwise disjoint closed balls let W(𝓑)=⟨ι_B: B∈𝓑⟩.

**9.2 Lemma 14 (adding reflections).** *Let G be a normalised non-elementary convex cocompact group, or G={1}. Let Δ=B̄(0,R_G) be a ball such that every g∈G∖{1} maps the complement of int Δ into int Δ and satisfies |g′| ≤ 1 outside Δ (if |p_g|,|q_g| ≤ R₀ and λ_g ≤ L for all g≠1, take R_G ≥ R₀+L+2); for G={1} put Δ=∅ and δ_G=0. Let D be a closed ball disjoint from Δ, B₁,…,B_N ⊂ D pairwise disjoint closed balls (N ≥ 1; N ≥ 3 if G={1}), ι_j=ι_{B_j}, W=⟨ι₁,…,ι_N⟩, Γ=⟨G,W⟩.*
(i) *Γ=G∗⟨ι₁⟩∗⋯∗⟨ι_N⟩; Γ is discrete, normalised and convex cocompact.*
(ii) *There is C_D=C_D(G,D) such that S_G(σ)S_W(σ) ≥ C_D, 0 ≤ σ ≤ d, implies δ_Γ ≥ σ. If G≠{1}, then δ_Γ>δ_G.*
(iii) *If the centres a_j(t) and the radii r_j(t)>0 depend continuously on t∈I (I an interval; for each t the balls are pairwise disjoint and contained in D), then t↦δ(Γ_t) is continuous.*
(iv) *If r_j(t)→0 and a_j(t)→a_j⁰ as t→0, with distinct a₁⁰,…,a_N⁰, then δ(Γ_t)→δ_G.*

*Proof.* (i) Every γ∈Γ can be written as

(9.2) γ=g₀ι_{j₁}g₁ι_{j₂}⋯ι_{j_n}g_n, g_i∈G, g_i≠1 if 1 ≤ i<n and j_i=j_{i+1}.

Let O=(R^d∪∞)∖(Δ∪∪B_j)∋∞. If n ≥ 1, then γO ⊂ g₀(int B_{j₁}): g_nO is disjoint from B_{j_n}, ι_j maps the complement of B_j into int B_j, and g∈G∖1 maps D into int Δ; go from right to left. If n=0 and g₀≠1, then γO ⊂ int Δ. So γO∩O=∅ except for n=0, g₀=1. Hence (9.2) is unique, Γ is the free product, it is discrete, and ∞∈Ω(Γ) has trivial stabiliser.

Let U_j ⊂ H^{d+1} be the open half-ball over B_j, P=H^{d+1}∖∪_{g∈G,j}gU_j, o∈int P (a point high above Δ∪D; the gU_j are half-balls over balls in Δ∪D). *(a) ΓP=H^{d+1}.* For x∈H^{d+1} choose γ with dist(o,γx) minimal. If γx∈gU_j, then gι_jg^{-1}γx is closer to o, since the hyperplane g∂U_j separates o from γx. So γx∈P. *(b) Λ_Γ∩E=∅ for E=Ω(G)∖∪_{g,j}g(int B_j).* The closed balls gB_j are pairwise disjoint and locally finite in Ω(G), because the B_j are compact subsets of Ω(G). Let ξ∈Λ_Γ∩E, ξ=lim γ_i∞ with distinct γ_i. By (9.2), γ_i∞ lies in G∞ or in g₀(int B_{j₁}), g₀,j₁ the first letters of γ_i. As ξ∉Λ_G, we have (after passing to a subsequence) ξ∈g∂B_j and γ_i=gι_jγ_i′ with fixed g,j, where γ_i′ does not begin with ι_j. The reflection gι_jg^{-1} fixes ξ, so ξ=lim gγ_i′∞, and gγ_i′ does not begin with gι_j. The same argument gives ξ∈g^\*∂B_{j^\*} with (g^\*,j^\*)≠(g,j), a contradiction. *(c)* At infinity, the closure of the convex hull 𝓒 of Λ_Γ is Λ_Γ, and the closure of P meets Ω(G) only in E. So by (b) the image of 𝓒∩P in the compact space (H^{d+1}∪Ω(G))/G is closed; hence 𝓒∩P=GK with K ⊂ H^{d+1} compact, and 𝓒=ΓK by (a).

Below x_\*∈R^d∖(Δ∪D) is fixed; x_\*∈O, so |γ′(x_\*)| ≍ λ_γ.
(ii) The elements g₁w₁g₂w₂⋯g_nw_n, g_i∈G∖1, w_i∈W∖1, are distinct. By (9.1), |w_n′(x_\*)| ≥ cλ_{w_n}, |g_i′| ≥ cλ_{g_i} on D, |w_i′| ≥ cλ_{w_i} on Δ, with c=c(G,D,x_\*). So Σ_γ|γ′(x_\*)|^σ ≥ Σ_n(c^{2σ}S_G(σ)S_W(σ))^n. For the last assertion: S_W(σ) ≥ r₁^{2σ} and S_G(σ)→∞ as σ↓δ_G.
(iii) Let I′ ⊂ I be compact, t∈I′. For γ as in (9.2) put y_n=g_nx_\*, z_i=ι_{j_i}y_i∈B_{j_i}, y_{i−1}=g_{i−1}z_i. Then y_i∈Δ, or y_i=x_\* (i=n), or y_i∈B_{j_{i+1}} with j_{i+1}≠j_i. So dist(y_i,B_{j_i}) ≥ c and |ι_{j_i}′(y_i)| ≤ q<1 with c,q depending on I′ only. As |g_i′| ≤ 1 on D∪{x_\*} for all g_i∈G, |γ_t′(x_\*)| ≤ q^n. For t′∈I′ close to t let y_i′,z_i′ be the points for the same word, and ϖ=max_j(|a_j(t)−a_j(t′)|+|r_j(t)−r_j(t′)|). By the last formula in (9.1), |z_i−z_i′| ≤ q′|y_i−y_i′|+Cϖ (q′<1) and |y_{i−1}−y_{i−1}′| ≤ |z_i−z_i′|. So all differences are ≤ Cϖ, and the 2n+1 factors in the chain rule for γ_t′(x_\*) and γ_{t′}′(x_\*) have quotients between (1+Cϖ)^{-1} and 1+Cϖ. Thus |γ_{t′}′(x_\*)| ≤ (1+Cϖ)^{2n+1}|γ_t′(x_\*)| ≤ 2|γ_t′(x_\*)|^{1−ϑ}, ϑ=2log(1+Cϖ)/log(1/q), for all words, and (1−ϑ)δ(Γ_{t′}) ≤ δ(Γ_t). Exchange t and t′.
(iv) δ(Γ_t) ≥ δ_G. Let σ>δ_G and ρ=max r_j(t). For small t the points y_i of (iii) satisfy |y_i−a_{j_i}(t)| ≥ c, so Σ_γ|γ′(x_\*)|^σ ≤ Σ_{n ≥ 0}N^n(Cρ²)^{nσ}(1+CS_G(σ))^{n+1}<∞ for small t, and δ(Γ_t) ≤ σ. ∎

**9.3 Two families.** *(A)* For 0<u ≤ π/3 let 𝓦_u consist of the three balls with centres e^{2πik/3}/cos u, k=0,1,2, in the plane span(e₁,e₂)=C, and radius tan u. They lie in B(0,4), are orthogonal to the unit circle S¹ ⊂ C, disjoint for u<π/3 (√3/cos u>2tan u) and mutually tangent for u=π/3. W(𝓦_u) preserves S¹, so its limit set lies in S¹ and δ(W(𝓦_u)) ≤ 1. W(𝓦_{π/3}) acts on the unit disc as the reflection group of an ideal triangle, a lattice; so its exponent is 1 and S_{W(𝓦_{π/3})}(1)=∞. For a fixed word w the number λ_w is continuous in u∈(0,π/3]; by Fatou S_{W(𝓦_u)}(1)→∞ as u→π/3. (This is McMullen's family of symmetric three-geodesic reflection groups.)

*u↦δ(W(𝓦_u)) is continuous on (0,π/3), with limit 0 at 0 and limit 1 at π/3.* The first two assertions are Lemma 14(iii),(iv) with G={1}. Let u_i→π/3, δ(W(𝓦_{u_i}))→s, and let ν be a weak limit of the Patterson–Sullivan probability measures on S¹. The generators converge uniformly near S¹, so ν(gE)=∫_E|g′|^sdν for g∈W_∞=W(𝓦_{π/3}). ν is not a point mass since W_∞ has no fixed point on S¹; so ν(S¹∖B(q,c)) ≥ c for some c>0 and all q. By (9.1), ν(B(p_g,Cλ_g)) ≥ ν(g(S¹∖B(q_g,c))) ≥ cλ_g^s for g∈W_∞∖1. By discreteness the balls B(p_g,Cλ_g) with r ≤ λ_g<2r have multiplicity ≤ C. So there are ≤ Cr^{-s} such g, and 1=δ(W_∞) ≤ s ≤ 1.

*(B)* For 1 ≤ p ≤ d, M ≥ 2, 0<t ≤ 1 let 𝓖_{p,M,t} be the balls with centres in M^{-1}Z^p∩[0,1]^p ⊂ R^p×{0} and radius t/(4M). *If σ<p/2 and M ≥ M(σ,p), then δ(W(𝓖_{p,M,1})) ≥ σ*: at a point of one ball, the inversion in another ball has derivative ≥ (4M)^{-2}(√p+1)^{-2}, so Σ|w′(x_*)|^σ over the words of length n is ≥ c(((M+1)^p−1)(4M)^{-2σ}(√p+1)^{-2σ})^{n−1}, and the bracket is ≥ 1 for large M.

**Lemma 15.** *Let 1 ≤ p ≤ d, V=R^p×{0} ⊂ R^d, 0<δ ≤ 1 or 0<δ<p/2, and 0<η<δ. There is a finite family 𝓑 of pairwise disjoint closed balls with centres on V such that δ−η<δ(W(𝓑))<δ; and Λ(W(𝓑)) ⊂ V.*

*Proof.* If δ ≤ 1, choose u with δ−η<δ(W(𝓦_u))<δ and take 𝓑=ψ(𝓦_u), ψ a Möbius map with ψ(S¹)=Re₁∪{∞}, ψ(−1)=∞. (−1 lies outside the three closed balls. The centre of ψ(B) is ι_{ψ(B)}(∞)∈Re₁, since ι_{ψ(B)}=ψι_Bψ^{-1} preserves Re₁∪{∞}.) If δ<p/2, take 𝓖_{p,M,t} with δ(W(𝓖_{p,M,1})) ≥ σ∈(δ,p/2) and use the continuity in t and the limit 0 at t=0. Inversions in balls centred on V preserve V∪{∞}, and ∞∉Λ. ∎

**Lemma 16 (completion).** *Let G be a normalised non-elementary convex cocompact group, δ_G<δ, and δ ≤ 1 or δ<d/2. There is a normalised convex cocompact Γ ⊃ G, generated by G and finitely many inversions, with δ_Γ=δ exactly and Λ_Γ not contained in a round (d−1)-sphere or hyperplane. If G=W(𝓑₀) for a finite family 𝓑₀ of disjoint closed balls, then Γ=W(𝓑′) with such a family 𝓑′ ⊃ 𝓑₀.*

*Proof.* Let 𝒱(G) be the vector space of the functions f(x)=a|x|²+⟨b,x⟩+e that vanish on Λ_G. If 0≠f∈𝒱(G), choose a₁∉Δ with f(a₁)≠0 and a small ball B=B̄(a₁,r₁) on which f≠0, such that G₁=⟨G,ι_B⟩ has δ(G₁)<δ (Lemma 14(iv)). As ι_B(Λ_G) ⊂ Λ(G₁)∩B, dim 𝒱(G₁)<dim 𝒱(G). After ≤ d+2 steps we may assume 𝒱(G)=0, and this remains true for all larger groups. Now let D=B̄(a,1) be disjoint from Δ, and let 𝓑(t) ⊂ D be the image of 𝓦_t, t∈(0,π/3), under x↦a+x/4 if δ ≤ 1, and the image of 𝓖_{d,M,t}, t∈(0,1], under x↦a+x/(4√d) if 1<δ<d/2, M so large that δ(W(𝓑(1)))>δ. Let Γ_t=⟨G,W(𝓑(t))⟩. By Lemma 14 δ(Γ_t) is continuous and tends to δ_G<δ for t→0. In the second case δ(Γ₁)>δ. In the first case S_{W(𝓑(t))}(1)→∞ as t→π/3, so δ(Γ_t) ≥ 1 ≥ δ for t near π/3 by Lemma 14(ii). So δ(Γ_t)=δ for some t. For the last assertion choose Δ so large that it contains the balls of 𝓑₀. ∎

*Orientation.* For Γ=W({B₁,…,B_N}), N ≥ 3, let Γ⁺ be the subgroup of index 2 of orientation preserving elements; it has the same limit set and exponent. It is generated by s_j=ι₁ι_j, 2 ≤ j ≤ N; s_j maps the exterior of B_j onto the interior of ι₁(B_j), and the 2N−2 closed balls B_j,ι₁(B_j) are pairwise disjoint. So Γ⁺ is a *classical Schottky group* (free, torsion-free).

**9.4 Proof of Theorem 2.** (a) Let η<min(δ,1). Take 𝓑 from Lemma 15 with p=d−1, G=W(𝓑), Γ from Lemma 16; Γ⁺ is the required group. Λ_Γ∩V ⊃ Λ_G and N(Λ_G,r) ≥ cr^{-δ_G} by (Q4)(ii), so Theorem 1 gives min(κ,1) ≤ δ−δ_G<η.
*Zariski density for d=2.* Let H be the identity component of the real Zariski closure of Γ⁺ in PSL₂(C); Γ⁺∩H has finite index in Γ⁺ and is non-elementary. The Lie algebra of H is not solvable, hence contains a conjugate of su(2) or sl₂(R); these are maximal subalgebras of the real Lie algebra sl₂(C). So H is PSL₂(C), or compact (impossible), or conjugate to PSL₂(R); in the last case Γ⁺, which normalises H, preserves a circle, and Λ_Γ is contained in it, a contradiction.

(b) G acts on S^d=∂H^{d+1}, preserving S^{d−1} and its two sides; it is convex cocompact in H^{d+1}, with the same δ_G and limit set Λ_G ⊂ S^{d−1}. Choose ∞∈S^d∖S^{d−1} with trivial stabiliser and a ball D disjoint from Δ and S^{d−1}, with centre a and radius r₀. Let Γ_t=⟨G,ι_{B̄(a,t)}⟩, 0<t ≤ r₀. By Lemma 14, δ(Γ_t) is continuous, >δ_G, and tends to δ_G for t→0; so it takes all values in (δ_G,δ_G+η_G) for some η_G∈(0,1/2]. Theorem 1 with S^{d−1} gives κ(Γ_t) ≤ δ(Γ_t)−δ_G. By the assumption on Λ_G the only round (d−1)-sphere containing Λ_G is S^{d−1}, and Λ_{Γ_t} has points in D. For d=2, G ⊂ PSL₂(R), the group Γ_t⁺ ⊂ PSL₂(C) has the same properties and is Zariski dense as in (a). ∎

*Consequence for H³:* κ_\*(δ)=0 for δ ≤ 1 by (a); κ_\*(δ) ≥ c(1)(δ−1) for δ>1 by Theorem 3; κ_\*(δ) ≤ δ−1 for δ∈(1,1+η_G) by (b) with a cocompact Fuchsian group G.

**9.5 Proof of Theorem 4.** Let p=⌊d/2⌋, V=R^p×{0}, and let A be the orthogonal matrix with Ae_i=e_{p+i}, Ae_{p+i}=e_i (i ≤ p), and Ae_d=e_d if d is odd. Then Φ(x,y)=⟨x,Ay⟩=0 for x,y∈V. Let η<δ, 𝓑 from Lemma 15, G=W(𝓑), δ′=δ_G∈(δ−η,δ), Γ from Lemma 16 (or Γ⁺). For x,y∈X:=Λ_G^{(c₀h)}, Λ_G ⊂ V, we have |Φ(x,y)| ≤ Cc₀h ≤ h if c₀ is small. So |𝓑_h1_X| ≥ (2πh)^{-d/2}cos(1)|X| on X for small h, and |X| ≥ ch^dN(Λ_G,h) ≥ ch^{d−δ′}. As X ⊂ Λ_Γ^{(h)}, the norm is ≥ ch^{-d/2}|X| ≥ ch^{d/2−δ′} ≥ ch^{d/2−δ+η}. ∎

**9.6 Proof of Theorem 5.** Let p=⌊(d−1)/2⌋ ≥ 1, R^{d+1}=R^{p+1}×R^{p+1}×R^{d−1−2p}, K₁=S^p×0×0, K₂=0×S^p×0 ⊂ S^d. Then

(9.3) |x−y|²=2 for all x∈K₁, y∈K₂.

Identify S^d with R^d∪{∞} by stereographic projection from a point outside K₁∪K₂; K₁,K₂ are then disjoint round p-spheres in R^d. Let η<δ, 𝓑 from Lemma 15 (for this p), δ′=δ(W(𝓑))∈(δ−η,δ), δ′<σ<δ. Let ω_i (i=1,2) be a Möbius map with ω_i(V∪∞)=K_i, V=R^p×{0}. For small ϵ>0 the families 𝓑_i=ω_i(ϵ𝓑) consist of disjoint closed balls near ω_i(0)∈K_i. W(𝓑_i) is conjugate to W(𝓑) and preserves K_i, so Λ_i:=Λ(W(𝓑_i)) ⊂ K_i and δ(W(𝓑_i))=δ′. Let G=W(𝓑₁∪𝓑₂).

*δ_G<δ for small ϵ.* Let w=ω_iw̃ω_i^{-1}, w̃(z)=ϵg(z/ϵ), g∈W(𝓑)∖1, and |x−ω_i(0)| ≥ c. Then z=ω_i^{-1}(x) has |z| ≥ c′, |(ω_i^{-1})′(x)| ≤ C(1+|z|²), |w̃′(z)|=ϵ²λ_g|z−ϵq_g|^{-2} ≤ 4ϵ²λ_g|z|^{-2}, and w̃(z) is close to 0. So |w′(x)| ≤ Cϵ²λ_g (by continuity also if z=∞). Fix x_* away from K₁∪K₂. An element ≠1 of G is an alternating product of elements of W(𝓑₁)∖1 and W(𝓑₂)∖1, so Σ_{γ∈G∖1}|γ′(x_*)|^σ ≤ 2Σ_{n ≥ 1}(Cϵ^{2σ}S_{W(𝓑)}(σ))^n<∞ for small ϵ, and δ_G ≤ σ.

Let Γ ⊃ G be as in Lemma 16 (or Γ⁺), so δ_Γ=δ, Λ_Γ ⊃ Λ₁∪Λ₂. Choose χ∈C_0^∞, χ=1 near K₁×K₂, χ=0 near the diagonal, and X_i=Λ_i(c₀h) ⊂ S^d. By (9.3) ||x−y|²−2| ≤ Cc₀h on X₁×X₂, so |x−y|^{2i/h}=2^{i/h}e^{iθ(x,y)}, |θ| ≤ 1 if c₀ is small. So |𝓑_χ(h)1_{X₂}| ≥ (2πh)^{-d/2}cos(1)|X₂| on X₁, and for all ρ∈(0,1), C₁ ≥ 1 and small h

 ‖1_{Λ(C₁h^ρ)}𝓑_χ(h)1_{Λ(C₁h^ρ)}‖ ≥ ch^{-d/2}(|X₁||X₂|)^{1/2} ≥ ch^{-d/2}h^{d−δ′}=ch^{d/2−δ′}.

If β is an admissible exponent, then β−ε₁ ≤ d/2−δ′ for all ε₁>0, i.e. β ≤ d/2−δ′<d/2−δ+η. ∎

*Remark (d=2).* If |x−y| is constant on K₁×K₂ for K₁,K₂ ⊂ S² ⊂ R³ and K₁ has at least three points, then K₂ is orthogonal to a plane of differences x−x′, so K₂ has at most two points. So there are no linked circles in S², and by Theorem 6(a) no other obstruction either.

## 10. What this does and does not settle

**Settled.**
1. *The real question in H³ for δ ≤ 1 (and slightly above 1): yes.* The improvement of the essential gap over max(0,1−δ) can be chosen as a positive function of δ alone, for all torsion-free convex cocompact Γ ⊂ PSL₂(C), Fuchsian and Zariski dense ones alike (Theorem 6). So there is no sequence of groups in H³ with fixed δ ≤ 1 along which every admissible improvement tends to 0. In particular the FUP gain does not see the circles that destroy Fourier decay.
2. *Decay in H³:* the threshold is exactly δ=1 (Theorems 2, 3); for each δ₀ the decay rate is governed, up to constants depending on δ₀, by the circle exponent α(Γ).
3. *d ≥ 3:* the FUP gain (Theorem 5) and the generalised FUP gain (Theorem 4; also for d=2) cannot depend only on δ for δ ≤ 1 (and for the further δ stated there). Hence Theorem 6(a) has no analogue for d ≥ 3 and these δ.

**Ranges.** Theorems 4 and 5 are proved only for δ ≤ 1 or for δ below one half of ⌊d/2⌋, resp. ⌊(d−1)/2⌋, because we use reflection groups in many small balls centred on R^p; but δ_Γ=δ holds exactly. The range δ ≤ d−1 in Theorem 2(a) is complete for d=2 only. The dichotomy at δ=1 holds for all convex cocompact groups, not only for Schottky groups, and Zariski density is not needed.

**Not settled.**
1. *Essential gap in H^{d+1}, d ≥ 3.* For the δ of Theorem 5 (δ ≤ 1 or δ<⌊(d−1)/2⌋/2) the FUP (an operator norm bound for one step) cannot give an improvement depending only on δ. This does **not** show that the gap itself degenerates: we do not know a sequence with fixed δ along which the improvement of the essential gap over d/2−δ tends to 0. (Corrected on 31 December 2026: before, this sentence was about single resonances. For d ≥ 3 and δ>⌊(d−2)/3⌋ there is no such sequence of torsion-free groups with δ ≤ d/2; this was proved later, see `NOTE-GAP-DIMENSION-THREE.md`, `NOTE-GAP-DIMENSION-FOUR.md`, `NOTE-GAP-EVEN-DIMENSIONS.md` and `NOTE-GAP-ODD-DIMENSIONS.md`, and for δ ≤ ⌊(d−3)/2⌋ `NOTE-GAP-ABOVE-OBSTRUCTION.md` (31 December 2026).) What is missing is an argument that uses more than the norm ‖1_{Λ(h^ρ)}𝓑_χ(h)1_{Λ(h^ρ)}‖ (for example powers of the transfer operator, in which the functions concentrated on Λ₁ and Λ₂ of §9.6 would have to be reproduced), or a construction of resonances.
2. *Gap in H³ for δ well above 1.* Theorem 6 gives a positive FUP exponent only for δ<1+ε(δ₀). If Λ_Γ contains no round circle, an essential gap exists for every δ (Tao [Tao, Theorem A.1], by Cohen's FUP; for quasi-Fuchsian groups already in his thesis, Corollary 4.7.4, and with an explicit constant in [JZZ]), but its size depends on more than δ. If Λ_Γ contains a round circle and δ_Γ is not close to 1, the existence of a gap is not settled here. (It was settled later: there is a gap for every δ_Γ<2, see `../p399/NOTE-3-MANIFOLDS.md`.)
3. *Theorem 2(a)* for d=3, δ∈(1,2], and for d ≥ 4, δ∈[(d−1)/2,d−1], apart from the values just above exponents δ_G covered by (b). (Settled later, for convex cocompact groups: `NOTE-EVERY-DIMENSION.md`, Theorem B.)
4. The size of ε(δ₀), c(δ₀): effective in principle, but not computed.
5. *Decay for d ≥ 3 and δ>d−1.* We do not know whether the decay exponent is bounded below in terms of δ. (Settled later: it is, in terms of d and δ, see `NOTE-EVERY-DIMENSION.md`, Theorem A.)

## 11. What is new and what is due to others

**New, as far as we know** (search described below): Theorem 6 (the improvement of the FUP and of the gap in H³ depends only on a lower bound for δ; a gap for 1<δ_Γ ≤ 1+η also when Λ contains circles); Theorem 3 (the decay rate is comparable to the circle exponent; uniform rate for δ>1); Theorem 1 for limit sets of convex cocompact groups; Theorem 2 with exact δ; Theorem 4 with exact δ and limit sets not contained in a sphere; Theorem 5.

**Simultaneous work.** P. Wu and Q. Peng, "A uniform gap above half entropy for quantum limits on closed hyperbolic three-manifolds" (doi:10.5281/zenodo.25676373), Q. Peng and P. Wu, "A uniform gap above half entropy for quantum limits on closed hyperbolic manifolds" (doi:10.5281/zenodo.25679080) and "Essential spectral gaps beyond the pressure line on convex cocompact real hyperbolic manifolds" (doi:10.5281/zenodo.25736469), 27–29 December 2026, not refereed; we have not checked the proofs. The first paper proves entropy bounds for quantum limits on closed hyperbolic 3-manifolds. Its estimate for the operator with phase w log|x−y| and two sets of dimension close to 1 would give, for limit sets, a universal FUP gain at and slightly above δ_Γ=1, i.e. the critical case of Theorem 6. The third gives for every non-elementary Γ, in every dimension, an improvement of the gap that depends on the regularity constant and on the spread of Λ in the smallest round sphere containing it.

**Due to others.**
- *Bourgain–Dyatlov* [BD], arXiv:1704.02909: the uniform rate and the uniform improvement of the gap for surfaces (d=1), by the sum-product method. The scheme of §§2–5 (words with blocks, Cauchy–Schwarz, multiplicative convolution) is theirs, as adapted to C by *Li–Naud–Pan* [LNP], arXiv:1902.01103: decay for Zariski dense Schottky groups in PSL₂(C) with a rate depending on δ_Γ and a regularity exponent κ₈ of μ for neighbourhoods of real algebraic curves of bounded degree.
- [LNP, Remark 1.2(1)] states, without proof: "there is no uniform decay rate for any fixed δ_Γ<1. Indeed, a Zariski dense Schottky group with δ_Γ<1 can be arbitrarily close to a subgroup contained in PSL₂(R)". This is the idea of Theorem 2(a). (We use groups *containing* exact Fuchsian subgroups; closeness alone bounds the pair (exponent, constant), not the exponent.) Their Remark 1.2(3) deduces from decay an essential gap δ−ε₀ for Zariski dense Schottky groups in H³, with ε₀ depending only on the decay rate. They also write that "in higher dimensions extra quantities will appear in the characterization of the decay rate"; by Theorem 3 the extra quantity in H³ is α(Γ).
- *Baker–Khalil–Sahlsten* [BKS], arXiv:2407.16699v3: decay for PS measures of Zariski dense convex cocompact groups in all dimensions and, for δ ≤ d/2, a gap d/2−δ+ε, both with exponents depending on the affine non-concentration constants (C,α) of μ (earlier: *Khalil*, arXiv:2404.09424, abstract read). In their remark after the gap corollary they write: "A full generalization requires the removal of the dependence on the constant C coming from uniform non-concentration." Theorem 6 does this in H³ and also removes α. For d ≥ 3 and δ ≤ 1 Theorem 5 shows that no FUP exponent can depend on δ alone. In its examples α tends to 0 as well, so it leaves open whether a rate depending on (δ,α), but not on C, is possible. (It is, see `NOTE-EVERY-DIMENSION.md`, Theorem D(a), proved later.)
- *Backus–Leng–Tao*, arXiv:2302.11708: gap d/2−δ+ε₀ for Zariski dense Γ by Dolgopyat's method, ε₀ depending on δ_Γ, the regularity constant and a nonorthogonality constant; their example that nonorthogonality is necessary is the mechanism of Theorem 4; for d=2 Theorem 4 uses the phase Im(zw), for which [BD, Section 1.1] observe that the general FUP fails for cocompact Γ ⊂ SL(2,R), while the FUP of [DZ] holds. First gaps beyond d/2−δ: Naud (surfaces), Stoyanov (as quoted there).
- *Dyatlov–Zahl* [DZ]: FUP ⇒ essential gap. *He–de Saxcé* [HS], *Bourgain*, *J. Li*: decay of multiplicative convolutions. The family 𝓦_u is McMullen's (Hausdorff dimension and conformal dynamics III: Computation of dimension, version of 3 October 1997, Theorems 3.1 and 3.5; nothing is taken from it without proof).
- *Fraser*, arXiv:2606.13170v1, Theorems 2.16 and 2.17: mass near hyperplanes bounds the Fourier dimension. This is the mechanism of Theorem 1; his applications to Kleinian groups use parabolic points.
- *Jin–Zhang–Zhang* [JZZ], arXiv:2601.19663: explicit gaps for quasi-Fuchsian 3-manifolds (the existence of a gap is due to *Tao*, thesis, Corollary 4.7.4), using *Cohen*, arXiv:2305.05022 (FUP in higher dimensions). *Khalil*, arXiv:2305.00527: exponential mixing with a rate depending on non-concentration of μ near sub-spheres.
- Related recent work (abstracts read): Lequen–Sahlsten 2607.18010 (explicit rates, Fuchsian Schottky groups, δ>1/2); Cohen–Dyatlov 2609.30261 and Wu–Peng, Hexagon 2612.10012 (explicit gaps for surfaces with δ near 1/2); Cunningham 2602.20392, 2609.28853; Li–Zhang 2612.01951 (discrete Cantor sets satisfy an FUP iff they contain no pair of orthogonal affine subspaces: a discrete analogue of the mechanism of Theorems 4, 5); Gu–Miao 2612.22167; Badalucco–Franchi 2612.35433; Baker–Banaji 2602.05593; Algom–Rodriguez Hertz–Wang 2407.11688; Cladek–Tao 2012.02747; Han–Schlag 1805.04994.

- Lemma 14 is a version of results of S. J. Patterson (Tôhoku Math. J. 35 (1983), 357–373) and H. Furusawa (Tôhoku Math. J. 43 (1991), 1–7).

*Search* (30 December 2026): citation lists in OpenAlex of [BD] (98 works), [LNP] (33), [BKS] (22), [DZ] (121), Backus–Leng–Tao (13), Cohen (52), and arXiv full listing searches by title and abstract. No paper containing Theorems 1–6 was found.

## 12. Numerical checks (floating point; not used in any proof)

The programs are in the folder `checks`; their names begin there with `note-`.
1. *Identities* (2.1), (2.2), (8.1), (9.1), (9.3), Lemma 2(iii): random tests at 160 digits (`check_identities.py`).
2. *δ of 𝓦_u* (McMullen's algorithm, `refl.py`): u/(π/3)=0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 0.9, 0.95 give δ=0.099, 0.124, 0.164, 0.247, 0.354, 0.525, 0.669, 0.776, in accordance with the limits 0 and 1.
3. *Free products* (`delta_free_product.py`): for 𝓦_u, u=0.6·π/3, McMullen's algorithm and the growth of the Poincaré series over words (matrices in O(3,1)) give 0.353922 and 0.353922; with a fourth ball B(0.9+2.2i, 0.35) 0.452929 and 0.452928. For radius t=0.1, 0.03, 0.01, 0.003, 0.001, 10⁻⁴ of the fourth ball δ=0.39996, 0.37610, 0.36501, 0.35895, 0.35631, 0.35440 → 0.35392 (Lemma 14(iv)).
4. *Theorem 1* (`theorem1_test.py`): three unit balls with centres −2.2, 0, 2.2 (limit set on R, s=0.418035) and a fourth ball B(0.9+2.2i, t). For t=0.02: δ=0.429365, δ−s=0.0113; μ{|Im z| ≤ r}·r^{−(δ−s)} is between 0.9865 and 0.9903 for r=2^{-2},…,2^{-16}, and T^{δ−s}·(mean of |μ̂(se₂)| over s ≤ T) is between 0.9931 and 0.9951 for T=2⁴,…,2^{18}. At |ξ|≈2^{18}, |μ̂| reaches 0.88 in the direction normal to R but only 0.13 in the other directions tested. For t=0.35: δ−s=0.0910, corresponding ranges 0.893–0.922 and 0.960–0.974.
5. *Theorems 4 and 6* (`norm_test.py`): groups with δ=0.5 containing a Fuchsian subgroup of exponent s=0.40, 0.47, 0.49, 0.497, T ≤ 2^{12}. Observed exponents −log‖·‖/log T: for |x−y|^{iT} 0.199, 0.198, 0.206, 0.199 (no degeneration, as in Theorem 6); for e^{iT⟨x,Ay⟩} with A the rotation by π/2: 0.111, 0.034, 0.011, 0.003 (about δ−s, as in Theorem 4).
