*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents audited complementary parts of the first version in a hostile way: `AUDIT-A-ODD-DIMENSIONS.md` (Sections 2, 3 and 6) and `AUDIT-B-ODD-DIMENSIONS.md` (Sections 4, 5, 7, 8, 9 and 0). Both reports say "valid with minor fixes": no gap was found, one definition was corrected (Möbius in place of conformal for circles), and the other fixes concern wording and credit. They are made in this version. There is no independent second proof. The text is unrefereed, and no human has checked it. sha256 of the audited version: eefa661450b6fb608fa7e968b7d51582049f46e994fa38ed88569859ba5a8b4e.*

# Exponents that depend only on δ: the uncertainty principle in odd dimensions, and the spectral gap

30 December 2026. This text uses P402 = `NOTE.md` (sha256 of its original 954a6585…) and ALLDIM = `NOTE-EVERY-DIMENSION.md` (sha256 of its original 47630851…), both in this folder; everything that is taken from them is quoted in §1.

## 0. Results

**The question.** Let Γ ⊂ Isom(H^{d+1}) be convex cocompact with limit set Λ_Γ and critical exponent δ_Γ. Can the improvement over the volume bound d/2−δ_Γ in the fractal uncertainty principle (FUP), or the improvement of the essential spectral gap over the Patterson–Sullivan gap d/2−δ_Γ, be bounded from below by a positive number that depends only on δ_Γ and d? For d=1 the answer is yes (Bourgain–Dyatlov), for d=2 it is yes (P402, Theorem 6). For d ≥ 3 and δ_Γ ≤ ⌊(d−1)/2⌋ the answer for the FUP is no (ALLDIM, Theorem D(b)). This text proves that for every odd d the answer is yes as soon as δ_Γ>(d−1)/2. So for odd d the question is settled for the FUP, and for the gap it is settled for (d−1)/2<δ_Γ ≤ d/2. For the gap with δ_Γ ≤ (d−1)/2 (odd d) or δ_Γ ≤ d/2 (even d ≥ 4) we have only partial results: the answer is yes for some classes of groups with limit set in a round sphere (Corollary 2), and a family along which the improvement tends to 0 must have a special form (Corollary 3). See §8 for what remains open. References such as [DZ] are explained in §1.

**Notation.** S^n is the unit sphere of R^{n+1}, |y−y′| the distance in R^{n+1}. For χ∈C^∞(S^n×S^n) vanishing near the diagonal put

 𝓑_χ(h)v(y)=(2πh)^{-n/2}∫_{S^n}|y−y′|^{2i/h}χ(y,y′)v(y′)dy′, 0<h<1.

For a compact set Λ ⊂ S^n let Λ(r)={y∈S^n: dist(y,Λ) ≤ r} and N_n(h;χ,r,Λ)=‖1_{Λ(r)}𝓑_χ(h)1_{Λ(r)}‖_{L²(S^n)→L²(S^n)}. Following [DZ, Def. 1.1], *Λ satisfies the FUP with exponent β∈R* if for every ε₁>0 there is ρ∈(0,1) such that for all C₁ ≥ 1 and all χ there is a C with N_n(h;χ,C₁h^ρ,Λ) ≤ Ch^{β−ε₁} for 0<h<1. Let β_n^\*(Λ) be the supremum of these β. By Lemma 6.2 below β_n^\*(Λ) ≥ 0; if it is finite, it is itself an admissible exponent (use the exponent β_n^\*(Λ)−ε₁/2 with ε₁/2). By Lemma 6.1, β_n^\* is invariant under Möbius maps. So for a round p-sphere S ⊂ S^d and a compact Λ ⊂ S the number β_S^\*(Λ):=β_p^\*(φΛ), where φ:S→S^p is the restriction of a Möbius map of S^d that maps S onto S^p, is well defined: two such φ differ by a Möbius map of S^p.

For a non-elementary convex cocompact group Γ ⊂ Isom(H^{d+1}) put

 e(Γ)=β_d^*(Λ_Γ)−(d/2−δ_Γ);

this is the improvement of the FUP over the volume bound. By Lemma 6.2 and (Q2), 0 ≤ e(Γ) ≤ δ_Γ (in fact e(Γ) ≤ δ_Γ/2, by the remark after Definition 1.1 in [DZ]). A *normalised group* is, as in ALLDIM, a non-elementary convex cocompact Γ ⊂ Isom(H^{d+1}) with Λ_Γ≠S^d, conjugated such that ∞∈S^d∖Λ_Γ has trivial stabiliser; elements may reverse the orientation, and torsion is allowed. Every non-elementary convex cocompact Γ with Λ_Γ≠S^d is conjugate to a normalised group (§7), and e(Γ) does not change under conjugation.

For a torsion-free convex cocompact Γ ⊂ Isom(H^{d+1}) with δ_Γ ≤ d/2 let i(Γ) be the supremum of all e ≥ 0 such that for each ε₁>0 the resolvent of Γ\H^{d+1} has only finitely many poles in {Im λ>−(d/2−δ_Γ+e)+ε₁}. (Here R(λ)=(−Δ−d²/4−λ²)^{-1}; e=0 has this property, because R(λ) is holomorphic for Im λ>δ_Γ−d/2.) This is the improvement of the essential gap. By (Q8), i(Γ) ≥ e(Γ).

**Theorem U (uniform gain in odd dimensions).** *Let d ≥ 3 be odd and η∈(0,1]. There is ε=ε(d,η)∈(0,½] such that for every normalised Γ ⊂ Isom(H^{d+1}) with δ_Γ ≥ (d−1)/2+η the limit set Λ_Γ satisfies the FUP with exponent d/2−δ_Γ+ε. In other words, e(Γ) ≥ ε(d,η).*

No Zariski density is assumed; Λ_Γ may be contained in a round sphere, or contain round spheres. (For δ_Γ ≥ d/2+ε(d,η) the statement follows from β_d^* ≥ 0; its content is the range (d−1)/2+η ≤ δ_Γ<d/2+ε(d,η).) For d=1 the corresponding statement is due to Bourgain and Dyatlov (arXiv:1704.02909v2, Theorems 1 and 2 and the remarks after them: the gain depends only on δ_Γ∈(0,1) and can be chosen as an increasing function of δ_Γ).

**Corollary 1.** *Let d ≥ 3 be odd.*
 (a) *(Dichotomy for the FUP.) For 0<δ<d let e_\*(d,δ) be the infimum of e(Γ) over all normalised Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ (inf∅=+∞). Then e_\*(d,δ)=0 for 0<δ ≤ (d−1)/2, and e_\*(d,δ)>0 for (d−1)/2<δ<d.*
 (b) *(Gap.) If Γ is torsion-free and (d−1)/2+η ≤ δ_Γ ≤ d/2, then i(Γ) ≥ ε(d,η).*
 (c) *There is ε(d)>0 such that for every non-elementary torsion-free convex cocompact Γ ⊂ Isom(H^{d+1}) with δ_Γ ≤ d/2+ε(d) and every ε₁>0 the resolvent of Γ\H^{d+1} has only finitely many poles in {Im λ>−ε(d)+ε₁}.*

*For example, for d=3 the improvement of the essential gap of a convex cocompact hyperbolic 4-manifold with 1+η ≤ δ_Γ ≤ 3/2 is bounded below by a positive number that depends only on η.*

**Theorem G (reduction of dimension).** *Let 1 ≤ p<d, S ⊂ S^d a round p-sphere and ∅≠Λ ⊂ S compact. Then β_d^\*(Λ)=β_S^\*(Λ)+(d−p)/2.*

**Corollary 2 (limit sets in round spheres).** *Let d ≥ 3, Γ ⊂ Isom(H^{d+1}) non-elementary and convex cocompact, and S a round p-sphere, 1 ≤ p ≤ d, with Λ_Γ ⊂ S.*
 (i) *e(Γ)=β_S^\*(Λ_Γ)−(p/2−δ_Γ) ≥ δ_Γ−p/2.*
 (ii) *If p ≤ 2 and δ_Γ ≥ δ₀∈(0,1), then e(Γ) ≥ min{ε(δ₀),1}, where ε(δ₀)>0 is the number of P402, Theorem 6.*
 (iii) *If p ≥ 3 is odd and δ_Γ ≥ (p−1)/2+η, η∈(0,1], then e(Γ) ≥ ε(p,η), the number of Theorem U in dimension p.*
 (iv) *If p ≥ 3 is the smallest dimension of a round sphere containing Λ_Γ, Λ_Γ≠S and α_S(Γ) ≥ α₀∈(0,1], then e(Γ) ≥ ε′(p,α₀), the number of ALLDIM, Theorem D(a), in dimension p.* (α_S(Γ) is the sphere exponent of ALLDIM §0 of the group Γ|_S, which acts on H^{p+1} by Lemma 7.1, with respect to the round (p−1)-spheres of S.)
 *If Γ is torsion-free and d/2−δ_Γ+e(Γ)>0, then for each ε₁>0 the resolvent of Γ\H^{d+1} has only finitely many poles in {Im λ>−(d/2−δ_Γ+e(Γ))+ε₁}.*

*So, for every d ≥ 3 and every torsion-free Γ with limit set in a round 2-sphere and δ₀ ≤ δ_Γ ≤ d/2, the improvement of the essential gap is at least min{ε(δ₀),1}: it depends neither on Γ nor on d.*

**Corollary 3 (families with degenerating gap).** *Let d ≥ 3, 0<δ ≤ d/2, and let Γ_n ⊂ Isom(H^{d+1}) be torsion-free, non-elementary convex cocompact groups with δ_{Γ_n}=δ and i(Γ_n)→0. Let S_n be the round sphere of smallest dimension p_n which contains Λ_{Γ_n}. Then for all large n: p_n ≥ 3; p_n ≥ 2δ; if p_n is odd, then δ ≤ (p_n−1)/2; and α_{S_n}(Γ_n)→0. In particular, for d=3 such a family can exist only if δ ≤ 1, and then for large n no Λ_{Γ_n} is contained in a round 2-sphere, and α(Γ_n)→0.*

We do not know whether such families exist. (For d=3 and d=4 they do not, and for d ≥ 5 there are none with δ>⌊(d−2)/3⌋; this was proved later, see §8. For d ≥ 5 and δ ≤ ⌊(d−2)/3⌋ the question is open.)

**Remark 1 (no Fourier decay).** For p ≤ d−1 the Patterson–Sullivan measure μ of a group as in Corollary 2 has no Fourier decay at all. Indeed, for a normalisation of Γ in R^d, Λ_Γ lies in a round (d−1)-sphere or hyperplane Σ. Let φ be a smooth function which is constant on Σ and has ∇φ≠0 near Λ_Γ (a linear function, or |x−c|² with c the centre of Σ), and let g=1 near Λ_Γ. Then |∫e^{iTφ}g dμ|=μ(Λ_Γ) for all T; so κ(Γ)=0 in the notation of ALLDIM. The same happens in Theorem U: a uniform gain in the FUP does not need any Fourier decay.

**Remark 2 (explicit numbers for circles).** By a theorem of Cohen and Dyatlov (Q9), β_1^*(Λ_Γ) ≥ 2/5−3δ_Γ/4 for the limit set of every convex cocompact hyperbolic surface. So, if Λ_Γ lies in a round circle, then e(Γ) ≥ δ_Γ/4−1/10 for every d. For example, for every torsion-free Γ ⊂ Isom(H^{d+1}) with limit set in a round circle and δ_Γ=1/2, Γ\H^{d+1} has an essential spectral gap of size d/2−1/2+β for every β<1/40.

**Remark 3 (where the threshold comes from).** Two round spheres Σ₁,Σ₂ ⊂ S^d on which |x−y| is constant (x∈Σ₁, y∈Σ₂) satisfy dim Σ₁+dim Σ₂ ≤ d−1. So one of them has dimension ≤ ⌊(d−1)/2⌋, and a measure of dimension δ>⌊(d−1)/2⌋ cannot concentrate near it. This is used in §2. The last step (§5) uses that d is odd: of two measures of dimension ≥ (d−1)/2+η one can be made to grow, by sums of images under conformal matrices, to dimension (d+1)/2−ε′ with ε′<η, and then the two dimensions add up to more than d.

**The proof of Theorem U in outline.** ALLDIM reduces the FUP to oscillating sums over products X₁X₂⋯X_k of independent random *conformal* matrices X_j=O·Z(b;y,x). There it was assumed that these matrices do not concentrate near hyperplanes of M_d(R); this fails in general if δ ≤ d−1. Here we use only the conformal factors ‖X_j‖. In §2 we show that they do not concentrate near a point (a statement about cross ratios and the rank of a Gram matrix). In §3 we show that from a set of conformal matrices whose norms do not concentrate one obtains, by boundedly many sums and products, all matrices tI, 0 ≤ t ≤ ϱ^{ε₀}, up to an error ϱ, where ε₀>0 may be prescribed; this uses the sum-product theorem of He and de Saxcé. In §4 we deduce, with the theorem of Balog, Szemerédi and Gowers, that the dimension of a set grows under the maps (ξ,ξ′)↦X_jξ−X_j′ξ′ until it reaches the next integer. §5 contains the final estimate.

## 1. Quoted results

**(Q1) ALLDIM, §2 and §9.1 (coding).** Let d ≥ 2 and let Γ be normalised. For v∈R^d∖0 put J(v)=v/|v|², R_v=I−2vv^T/|v|²; J′(v)=|v|^{-2}R_v and |J(v)−J(w)|=|v−w|/(|v||w|). For γ≠1 let p_γ=γ(∞), q_γ=γ^{-1}(∞); then γ(x)=p_γ+λ_γO_γJ(x−q_γ) with λ_γ>0, O_γ∈O(d), and all p_γ,q_γ,Λ lie in a fixed ball. There are C₁ ≥ 1, r_Γ∈(0,1) with the following properties.

 (a) (Lemma 1) dist(p_γ,Λ),dist(q_γ,Λ) ≤ C₁λ_γ. For K ≥ 1, x∈R^d, 0<r ≤ ρ ≤ 1: #{γ≠1: r/K ≤ λ_γ ≤ Kr, |p_γ−x| ≤ ρ} ≤ C(K)(ρ/r)^δ, and the same with q_γ. (In the proof: the balls B(p_γ,C′r) of the first set have bounded overlap and, for suitable C′, μ-mass ≥ cr^δ; the same for q_γ=p_{γ^{-1}}.) For 0<r ≤ r_Γ there are a finite set S_r ⊂ Γ∖{1} and functions ψ_γ:Λ→[0,1], w_γ:Λ→[0,∞), γ∈S_r, with r/C₁ ≤ λ_γ ≤ C₁r; #S_r ≤ C₁r^{-δ}; Σψ_γ=1 on Λ; ψ_γ(x)≠0 ⇒ |x−p_γ| ≤ C₁r; ∫Fψ_γdμ=∫F(γz)w_γ(z)dμ(z); 0 ≤ w_γ ≤ C₁r^δ; w_γ(z)≠0 ⇒ |z−q_γ| ≥ 1/C₁. For γ≠1 a point p̂_γ∈Λ with |p̂_γ−p_γ| ≤ C₁λ_γ is fixed.

 (b) (Words.) For 0<s ≤ τ ≤ r_Γ, A=(a₀,…,a_k)∈S_s×S_τ^k, B=(b₁,…,b_k)∈S_τ^k let E_{AB}=a₀b₁a₁b₂a₂⋯b_ka_k. Then ∫Fψ_{a₀}dμ=Σ_{a₁,…,a_k}Σ_B∫F(E_{AB}z)W_{AB}(z)dμ(z), with the weight W_{AB} of ALLDIM (2.3). For a∈S_r (r=s or τ), a′,b∈S_τ put ω_{a,a′}(b)=w_a(p̂_b)w_b(p̂_{a′}), θ_{a,a′}({b})=ω_{a,a′}(b)/(C₁³r^δ), W̃_{AB}=∏_{j=1}^kω_{a_{j−1},a_j}(b_j), and Z(b;y,x)=τ^{-1}λ_bJ′(p_b−y)O_bJ′(x−q_b), Z_j(b)=Z(b;q_{a_{j−1}},p_{a_j}). Here θ_{a,a′}({b}) ≤ τ^δ, and θ_{a,a′} has total mass ≤ 1.

 (c) (Lemma 2) For τ small (depending on Γ and k): (i) |W_{AB}(z)−W̃_{AB}w_{a_k}(z)| ≤ Cτs^δτ^{2kδ} on Λ. (ii) If ω_{a,a′}(b)≠0, then |p_b−q_a|,|q_b−p_{a′}| ≥ c. (iii) Put m(z)=J(z−q_{a_k}), σ_A=τ^k∏_{j=0}^kλ_{a_j}. If W̃_{AB}≠0 and w_{a_k}(z)≠0≠w_{a_k}(z′), then |E_{AB}z−E_{AB}z′−σ_AO_{a₀}Z₁(b₁)O_{a₁}Z₂(b₂)⋯O_{a_{k−1}}Z_k(b_k)O_{a_k}(m(z)−m(z′))| ≤ Cτσ_A|z−z′|, csτ^{2k} ≤ σ_A ≤ Csτ^{2k}, and c|z−z′| ≤ |m(z)−m(z′)| ≤ C|z−z′|.

 (d) (§9.1, Step 2) For χ∈C_c^∞(R^d×R^d) vanishing near the diagonal, v₁,v₂∈B(0,1), μ_i=μ(·−v_i), let Bf(x)=∫|x−y|^{iT}χ(x,y)f(y)dμ₂(y). If ‖B‖_{L²(μ₂)→L²(μ₁)} ≤ CT^{-ε} for T ≥ 1, with C independent of v₁,v₂ (but depending on χ,Γ), for every such χ, then Λ_Γ satisfies the FUP with exponent d/2−δ_Γ+ε.

**(Q2) Classical facts.** For a normalised Γ and the Patterson–Sullivan measure μ: cr^δ ≤ μ(B(x,r)) ≤ Cr^δ for x∈Λ, 0<r ≤ 1 (Sullivan 1979, Theorem 7, as quoted in [DZ, §1.3]; if Γ has torsion, pass to a torsion-free subgroup of finite index, which has the same μ); so μ(B(x,r)) ≤ Cr^δ for all x∈R^d, r>0, and Λ_Γ is covered by ≤ Cr^{-δ} balls of radius r∈(0,1).

**(Q3) He–de Saxcé** [HS1], arXiv:1806.06375v3 (27 Jan 2021), Theorem 2.3 (read in the source). For a connected real Lie group G with a left-invariant Riemannian metric, a normed G-module V, A ⊂ G and X ⊂ V, ⟨A,X⟩\_s is the set of the elements of V that can be obtained as combinations of sums, differences and products of at most s elements from A and X; p_{V′}:G→GL(V′) is the representation on a subquotient V′; N(·,ρ) is the covering number by ρ-balls. *There is a neighbourhood U of 1 in G such that for all ε₀,κ>0 there are s ≥ 1 and ε>0 such that the following holds for all sufficiently small δ>0. Let A ⊂ U and X ⊂ B_V(0,1) satisfy: (i) there is a Jordan–Hölder sequence 0=V₀<⋯<V_ℓ=V with N(p_{V_{i+1}/V_i}(A),ρ) ≥ δ^ερ^{-κ} for all i and ρ ≥ δ; (ii) for every subspace W ⊂ V which is not a submodule there is a∈A with d(a,(Stab_GW)^∘) ≥ δ^ε; (iii) for every proper submodule W there is x∈X with d(x,W) ≥ δ^ε. Then B_V(0,δ^{ε₀}) ⊂ ⟨A,X⟩_s+B_V(0,δ).*

**(Q4) Balog–Szemerédi–Gowers**, asymmetric form of Tao–Vu (Additive Combinatorics, Corollary 2.36), as quoted in O. Khalil, arXiv:2305.00527 (V3), subsection "Asymmetric Balog–Szemerédi–Gowers Lemma" (read there): *let A,B ⊂ R^d be finite, ‖1_A∗1_B‖₂² ≥ 2α|A||B|², |A| ≤ L|B|, 0<α ≤ 1, L ≥ 1, and ε′>0. Then there are A′ ⊂ A, B′ ⊂ B with |A′| ≫ α^{O(1)}L^{-ε′}|A|, |B′| ≫ α^{O(1)}L^{-ε′}|B|, |A′+B′| ≪ α^{-O(1)}L^{ε′}|A′|*, with constants depending on ε′. We use it with ε′=1.

**(Q5) W. He** [He], arXiv:1611.09639v2 (17 Oct 2017) (read in the source). N(·) is the covering number by δ-balls. *Lemma 10 (Plünnecke–Ruzsa):* if A ⊂ R^n is bounded, 0<ρ ≤ ½ and N(A+A) ≤ ρ^{-1}N(A), then N(kA−lA) ≪ ρ^{-O(k+l)}N(A) for all k,l ≥ 0. *Theorem 13 (Łojasiewicz):* if M is a real analytic manifold with a Riemannian distance d, f:M→R real analytic, Z={f=0} and K ⊂ M compact, then |f(x)| ≥ C^{-1}min{d(x,Z)^C,1} for x∈K, with C=C(K,f) (the minimum is 1 if Z=∅). *Lemma 30:* for X ⊂ B(0,δ^{-ε}) ⊂ R^n let 𝒮(X;δ^{-ε})={f∈End(R^n): ‖f‖ ≤ δ^{-ε}, N(X+fX) ≤ δ^{-ε}N(X)}. (i) If a∈𝒮(X;δ^{-ε}) and ‖a−b‖ ≤ δ^{1−ε}, then b∈𝒮(X;δ^{-O(ε)}). (ii) If I,a,b∈𝒮(X;δ^{-ε}), then a±b,ab∈𝒮(X;δ^{-O(ε)}). (iii) If a∈𝒮(X;δ^{-ε}) is invertible and ‖a^{-1}‖ ≤ δ^{-ε}, then a^{-1}∈𝒮(X;δ^{-O(ε)}).

**(Q6) P402, Theorem 6(a).** For every δ₀∈(0,1) there is ε(δ₀)>0 such that for every normalised Γ′ ⊂ PSL₂(C) with δ₀ ≤ δ_{Γ′}<2 (Zariski density is not assumed) Λ_{Γ′} ⊂ S² satisfies the FUP with exponent 1−δ_{Γ′}+ε(δ₀).

**(Q7) ALLDIM, Theorem D.** (a) Let n ≥ 2. For every α₀∈(0,1] there is ε′(n,α₀)>0 such that for every normalised Γ′ ⊂ Isom(H^{n+1}) with α(Γ′) ≥ α₀ the limit set satisfies the FUP in S^n with exponent n/2−δ_{Γ′}+ε′(n,α₀). (b) Let d ≥ 3, 0<δ ≤ ⌊(d−1)/2⌋ and η>0. There is a normalised Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ such that no exponent larger than d/2−δ+η is admissible in the FUP for Λ_Γ.

**(Q8) Dyatlov–Zahl** [DZ], arXiv:1504.06589v3 (11 May 2016), Theorem 3. If Γ is torsion-free and convex cocompact and Λ_Γ satisfies the FUP with an exponent β>0, then the resolvent R(λ)=(−Δ−d²/4−λ²)^{-1} of Γ\H^{d+1} has only finitely many poles in {Im λ>−β+ε₁} for each ε₁>0. (If Γ contains orientation reversing elements, apply this to the subgroup Γ⁺ of index 2 of the orientation preserving elements: Λ and δ do not change, and R_Γ(λ) is the restriction of R_{Γ⁺}(λ) to the functions lifted from Γ\H^{d+1}, so its poles are poles of R_{Γ⁺}(λ).)

**(Q9) A. Cohen, S. Dyatlov**, arXiv:2609.30261v2 (18 December 2026), Theorem 1.2 (read in the source): for a convex cocompact hyperbolic surface Γ\H² with exponent δ and β<2/5−3δ/4 there is ρ∈(0,1), depending only on δ,β, such that ‖1_{Λ_Γ(h^ρ)}𝓑_χ(h)1_{Λ_Γ(h^ρ)}‖ ≤ Ch^β, 0<h ≤ 1, for every χ, with C depending on Γ,β,χ. (Since C₁h^ρ ≤ h^{ρ′} for ρ′<ρ and small h, this gives β_1^*(Λ_Γ) ≥ 2/5−3δ/4.)

**Conventions.** C ≥ 1 and c>0 depend on Γ (or Λ), χ, C₁, ρ and change from line to line; they do not depend on h or T. ω_m is the volume of the unit ball in R^m. Ruzsa's triangle inequality |X−Z||Y| ≤ |X−Y||Y−Z| for finite sets, and its form for covering numbers of bounded sets, N(X−Z)N(Y) ≤ C_dN(X−Y)N(Y−Z), are used freely.

## 2. The conformal factor of Z(b;y,x) does not concentrate

We use the coding of ALLDIM, §2, quoted in (Q1): the sets S_r ⊂ Γ∖{1}, the points p_γ=γ(∞), q_γ=γ^{-1}(∞), the numbers λ_γ, the functions w_γ, ψ_γ, the points p̂_γ, the weights ω_{a,a′}, the measures θ_{a,a′} on S_τ and the matrices Z(b;y,x) of (2.4), (2.5) there. Lemma 1 and Lemma 2 of ALLDIM hold for every normalised Γ and all d ≥ 2. The matrix Z(b;y,x) is conformal: Z(b;y,x)=ζ(b;y,x)R_{p_b−y}O_bR_{x−q_b} with the *conformal factor*

(2.1) ζ(b;y,x)=τ^{-1}λ_b|p_b−y|^{-2}|x−q_b|^{-2}.

In this section p=⌈d/2⌉ (so 2p ≥ d), η∈(0,1], and δ=δ_Γ ≥ p−1+η. Constants C may depend on Γ, exponents depend only on d and η.

For x∈R^d let 𝐯(x)=(x,|x|²,1)∈R^{d+2}, and let 𝔅((x,s,t),(x′,s′,t′))=st′+s′t−2⟨x,x′⟩. This is a non-degenerate symmetric bilinear form on R^{d+2}, and

(2.2) 𝔅(𝐯(x),𝐯(y))=|x−y|².

(The points with dist(𝐯(x),L)=0 for a linear subspace L of dimension m form a sphere or an affine subspace of dimension ≤ m−2, a point, or the empty set.)

**Lemma 2.1 (no concentration near spheres of dimension ≤ p−1).** *There is C such that for every linear subspace L ⊂ R^{d+2} with dim L ≤ p+1 and all ϵ∈(0,1]*
 (i) *μ{x∈Λ: dist(𝐯(x),L) ≤ ϵ} ≤ Cϵ^{η/8};*
 (ii) *if ϵ ≥ τ, then #{a∈S_τ: dist(𝐯(p_a),L) ≤ ϵ} ≤ Cϵ^{η/8}τ^{-δ} and #{b∈S_τ: dist(𝐯(q_b),L) ≤ ϵ} ≤ Cϵ^{η/8}τ^{-δ}.*

*Proof.* (i) We may assume that ϵ is small. Let E={x∈Λ: dist(𝐯(x),L) ≤ ϵ}. For x₀∈E let ℓ₀ be the linear functional 𝔅(·,𝐯(x₀)) on L.

*Case 1: ‖ℓ₀‖ ≤ ϵ^{1/4} for some x₀∈E.* For x∈E choose l∈L with |𝐯(x)−l| ≤ ϵ; then |x−x₀|²=𝔅(𝐯(x),𝐯(x₀))=ℓ₀(l)+O(ϵ) ≤ Cϵ^{1/4}. So E ⊂ B(x₀,Cϵ^{1/8}) and μ(E) ≤ Cϵ^{δ/8}.

*Case 2: ‖ℓ₀‖>ϵ^{1/4} for all x₀∈E.* Fix x₀∈E, let r=ϵ^{1/2} and x=x₀+h∈E with |h| ≤ r. Then 𝐯(x)−𝐯(x₀)=Dh+O(r²) with Dh=(h,2⟨x₀,h⟩,0), and 𝔅(Dh,𝐯(x₀))=0. As r²=ϵ, there is l∈L with |Dh−l| ≤ Cϵ, so |ℓ₀(l)| ≤ Cϵ, and l is within ϵ^{-1/4}Cϵ=Cϵ^{3/4} of L₁=ker ℓ₀, dim L₁=dim L−1. In the same way, since 𝔅(𝐯(x₀),𝐯(x₀))=0, there is l₁∈L₁ with |𝐯(x₀)−l₁| ≤ Cϵ^{3/4}; its last coordinate is ≥ 1/2. So the last coordinate, as a functional on L₁, has norm ≥ c, and Dh, whose last coordinate is 0, is within Cϵ^{3/4} of L₂={l∈L₁: last coordinate 0}, dim L₂=dim L−2 ≤ p−1. Projecting to the first d coordinates we see that E∩B(x₀,r) lies in the Cϵ^{3/4}-neighbourhood of an affine subspace of dimension ≤ p−1. With w=Cϵ^{3/4} this set is covered by C(r/w)^{p−1} balls of radius w (if w ≤ r), so

 μ(E∩B(x₀,r)) ≤ C(r/w)^{p−1}w^δ=Cr^δ(w/r)^{δ−p+1} ≤ Cr^δϵ^{η/4}.

E is covered by ≤ Cr^{-δ} such balls, so μ(E) ≤ Cϵ^{η/4}.

(ii) By ALLDIM, Lemma 1(i),(ii), the balls B(p_a,Cτ), a∈S_τ, have μ-mass ≥ cτ^δ and bounded overlap, and the same holds for B(q_b,Cτ), b∈S_τ. If dist(𝐯(p_a),L) ≤ ϵ, then dist(𝐯(x),L) ≤ ϵ+Cτ ≤ Cϵ on B(p_a,Cτ). So (ii) follows from (i). ∎

**Lemma 2.2 (rank one).** *Let n=p+1. There is C such that for all x₀,…,x_n,q₀,…,q_n∈B(0,R) with |x_i−q_j| ≥ 1/R and all ρ∈(0,1]: if*

(2.3) | |x_i−q_j|²|x₀−q₀|²/(|x_i−q₀|²|x₀−q_j|²) − 1 | ≤ ρ *for 0 ≤ i,j ≤ n,*

*then |𝐯(x₀)∧⋯∧𝐯(x_n)|·|𝐯(q₀)∧⋯∧𝐯(q_n)| ≤ Cρ. (C depends on d and R.)*

*Proof.* Let m_{ij}=𝔅(𝐯(x_i),𝐯(q_j))=|x_i−q_j|². By (2.3), m_{ij}=m_{i0}m_{0j}/m_{00}+O(ρ). Let V_x=|𝐯(x₀)∧⋯∧𝐯(x_n)|>0. The linear map Ψ: R^{d+2}→R^{n+1}, Ψ(ω)=(𝔅(𝐯(x_i),ω))\_i, is surjective; its singular values are ≤ C, and the smallest one is ≥ cV_x, because V_x is the product of the n+1 singular values of the matrix with the rows 𝐯(x_i), which are ≤ C, and 𝔅 is non-degenerate. Its kernel N has dimension d+2−(n+1)=d−p ≤ p=n−1. The space 𝖪={c∈R^{n+1}: Σ_jc_jm_{0j}=0} has dimension n>dim N. For c∈𝖪 put ω_c=Σ_jc_j𝐯(q_j). The orthogonal projection of ω_c to N vanishes for some c∈𝖪 with |c|=1. For this c, Ψ(ω_c)\_i=Σ_jc_jm_{ij}=(m_{i0}/m_{00})Σ_jc_jm_{0j}+O(ρ)=O(ρ), and ω_c ⊥ N, so |ω_c| ≤ Cρ/V_x. Hence the smallest singular value of the matrix with the rows 𝐯(q_j) is ≤ Cρ/V_x, and |𝐯(q₀)∧⋯∧𝐯(q_n)| ≤ Cρ/V_x. ∎

**Proposition 2.3.** *There is κ₁=κ₁(d,η)∈(0,1) with the following property. Let ε_b∈(0,1), 0<s ≤ τ ≤ τ₀(Γ,ε_b), M=τ^{-1/4}, r∈{s,τ} and a∈S_r. Then for all but CM^{-ε_bκ₁}τ^{-δ} of the elements a′∈S_τ*

(2.4) θ_{a,a′}{b∈S_τ: |ζ(b;q_a,p_{a′})−t| ≤ ρ} ≤ ρ^{κ₁} *for all t∈R and all ρ∈[M^{-1},M^{-ε_b}].*

*Proof.* Fix ρ∈[M^{-1},2M^{-ε_b}], write y=q_a and Θ(a′)=(θ_{a,a′}⊗θ_{a,a′}){(b,b′): |ζ(b;y,p_{a′})−ζ(b′;y,p_{a′})| ≤ 2ρ}. The square of the left side of (2.4) is ≤ Θ(a′) for every t. Since θ_{a,a′}({b}) ≤ τ^δ, Σ_{a′}Θ(a′) ≤ τ^{2δ}#𝒯, where 𝒯 is the set of all (b,b′,a′)∈S_τ³ with ω_{a,a′}(b)≠0≠ω_{a,a′}(b′) and |ζ(b;y,p_{a′})−ζ(b′;y,p_{a′})| ≤ 2ρ. Put #𝒯=κ̃τ^{-3δ}. We claim

(2.5) κ̃ ≤ Cρ^{c₅}, c₅=η/(16n²(n+1)), n=p+1.

*Tuples.* On 𝒯 all the distances |p_b−y|,|p_{b′}−y|,|p_{a′}−q_b|,|p_{a′}−q_{b′}| are ≥ c (ALLDIM, Lemma 2(ii); this part needs only that τ is small depending on Γ), so c ≤ ζ ≤ C and ζ(b)/ζ(b′)=1+O(ρ), that is, with x=p_{a′},

(2.6) R_{bb′}|x−q_{b′}|²/|x−q_b|²=1+O(ρ), *where R_{bb′}=λ_b|p_{b′}−y|²/(λ_{b′}|p_b−y|²) does not depend on a′.*

#S_τ ≤ Cτ^{-δ}. By Hölder's inequality the number of (b,b′;a′₀,…,a′_n) with (b,b′,a′_i)∈𝒯 for all i is ≥ (#𝒯)^{n+1}/(#S_τ²)^n ≥ cκ̃^{n+1}τ^{-(n+3)δ}. For given (b;a′₀,…,a′_n), at most Cτ^{-(n+2)δ} choices, we apply Hölder's inequality to the number of b′. So the number of tuples (b₀,b₁,…,b_n;a′₀,…,a′_n) with (b₀,b_j,a′_i)∈𝒯 for all 1 ≤ j ≤ n, 0 ≤ i ≤ n is

 ≥ (cκ̃^{n+1}τ^{-(n+3)δ})^n/(Cτ^{-(n+2)δ})^{n−1}=cκ̃^{n(n+1)}τ^{-(2n+2)δ}.

For each such tuple x_i=p_{a′\_i} and q_j=q_{b_j} satisfy (2.3) with Cρ instead of ρ: divide (2.6) for (b₀,b_j,a′_i) by (2.6) for (b₀,b_j,a′₀). By Lemma 2.2 one of the numbers V_x=|𝐯(x₀)∧⋯∧𝐯(x_n)|, V_q=|𝐯(q₀)∧⋯∧𝐯(q_n)| is ≤ Cρ^{1/2}.

*Counting.* V_x=|𝐯(x₀)|∏_{i=1}^n dist(𝐯(x_i),L_i), L_i=span(𝐯(x₀),…,𝐯(x_{i−1})), dim L_i ≤ i ≤ p+1, |𝐯(x₀)| ≥ 1. If V_x ≤ Cρ^{1/2}, then dist(𝐯(x_i),L_i) ≤ Cρ^{1/(2n)} for some i. By Lemma 2.1(ii) (note that ρ^{1/(2n)} ≥ ρ ≥ τ^{1/4} ≥ τ) for given a′₀,…,a′_{i−1} there are ≤ Cρ^{η/(16n)}τ^{-δ} such a′_i. So V_x ≤ Cρ^{1/2} holds for at most Cρ^{η/(16n)}τ^{-(2n+2)δ} tuples, and the same bound holds for V_q ≤ Cρ^{1/2}. Hence κ̃^{n(n+1)} ≤ Cρ^{η/(16n)}, which is (2.5).

*Conclusion.* So Σ_{a′}Θ(a′) ≤ Cρ^{c₅}τ^{-δ}, and Θ(a′) ≤ ρ^{c₅/2} for all but Cρ^{c₅/2}τ^{-δ} elements a′∈S_τ. Sum over the ρ=2^{-i}∈[M^{-1},2M^{-ε_b}]. For the remaining a′, for ρ∈[M^{-1},M^{-ε_b}] and dyadic ρ₁∈[ρ,2ρ), the left side of (2.4) is ≤ ρ₁^{c₅/4} ≤ (2ρ)^{c₅/4} ≤ ρ^{c₅/8}, as ρ ≤ 1/4. So κ₁=c₅/8 has the property. ∎

*Remark.* The proof uses δ>p−1 only to exclude concentration near spheres of dimension ≤ p−1. If |x−q| is constant on Σ₁×Σ₂ for two spheres Σ₁,Σ₂, then dim Σ₁+dim Σ₂ ≤ d−1, so one of the dimensions is ≤ ⌊(d−1)/2⌋=p−1. This is the reason for the threshold.

## 3. Scalar matrices from conformal matrices with non-concentrated conformal factor

CO(d)={tO: t>0, O∈O(d)}. In this section ‖·‖ is the operator norm on M_d=M_d(R), so ‖tO‖=t, and E^{(σ)} is the closed σ-neighbourhood. For 𝒢 ⊂ CO(d) and s∈N let ⟨𝒢⟩\_s be the set of all sums ±h₁±⋯±h_m, m ≤ s, in which every h_i is a product of at most s elements of 𝒢∪𝒢^{-1} (the empty product is I). Then ⟨𝒢⟩\_s±⟨𝒢⟩\_{s′} ⊂ ⟨𝒢⟩\_{s+s′} and ⟨𝒢⟩\_s·⟨𝒢⟩\_{s′} ⊂ ⟨𝒢⟩_{ss′+s+s′}. D=d².

**Proposition 3.1.** *Let κ,ε₀∈(0,1). There are s∈N and ε₄∈(0,1), depending only on d,κ,ε₀, and for every C₀ ≥ 1 there is ϱ₀>0 such that for 0<ϱ ≤ ϱ₀: let θ be a probability measure on {g∈CO(d): C₀^{-1} ≤ ‖g‖ ≤ C₀} with*

(3.1) θ{g: |‖g‖−t| ≤ ρ} ≤ ϱ^{-ε₄}ρ^κ *for all t∈R, ρ∈[ϱ,1],*

*and let 𝒢 be a Borel subset of this set with θ(𝒢) ≥ ϱ^{ε₄}. Then dist(tI,⟨𝒢^{-1}𝒢⟩_s) ≤ ϱ for all t∈[0,ϱ^{ε₀}], where 𝒢^{-1}𝒢={g^{-1}g′: g,g′∈𝒢}.*

The conformal parts may be anything (for example all equal to I, or a set generating a dense subgroup of SO(d)). First we find a scale ϱ^{c} and an algebra that is adapted to 𝒢 at this scale, and apply the theorem of He and de Saxcé (Q3). Then we improve the scale.

**3.1 Algebras closed under transposition.** A *\*-subalgebra* is a subalgebra E∋I of M_d with E^T=E.

(A1) *There are finitely many of them up to conjugation by O(d).* This is classical. R^d is an orthogonal sum of irreducible E-submodules, since orthogonal complements of submodules are submodules. If T: V→W is an isomorphism of irreducible submodules, T^TT commutes with E and is self-adjoint, so it is a scalar, and T is a multiple of an isometry. The commutant K of E in End(V) is a division algebra with K^T=K; for x∈K the element xx^T is again a scalar, so K is R, C or H acting by multiples of isometries, V is isometric to K^n with the standard action, and E|\_V=End_K(V) by the density theorem. So up to an orthogonal change of coordinates E consists of all ⊕_i(x_i⊕⋯⊕x_i) (m_i equal blocks), x_i∈Mat_{n_i}(K_i), with Σm_in_i dim_RK_i=d.

(A2) If x∈E is invertible, then x^{-1}, |x|=(x^Tx)^{1/2} and |x|^{-1} are in E (they are polynomials in x or x^Tx).

(A3) *As a left E-module, E is a direct sum of simple modules, and each of them is isomorphic to a submodule of R^d:* x↦(xe₁,…,xe_d) embeds E into the semisimple module (R^d)^d.

(A4) *There are a ≥ 1 and c>0, depending only on d, with the following property. Let E be a \*-subalgebra, A ⊂ E∩CO(d), ½ ≤ ‖g‖ ≤ 2 for g∈A, and σ∈(0,1]. If A is not contained in F^{(σ)} for any proper \*-subalgebra F of E, then A is not contained in F^{(cσ^a)} for any proper subalgebra F∋I of E.*

*Proof of (A4).* By (A1) we may fix E; let m=dim E ≥ 2 (for m=1 there is no proper subalgebra containing I). Let 1 ≤ l<m, let Gr be the Grassmannian of the l-dimensional subspaces of E and P_F the orthogonal projection to F (Hilbert–Schmidt), which depends analytically on F∈Gr. The function

 φ(g₁,…,g_m,F)=Σ_i|(1−P_F)g_i|²+Σ_i|g_i^Tg_i−d^{-1}tr(g_i^Tg_i)I|²+|(1−P_F)I|²+Σ_{i,j}|(1−P_F)((P_Fu_i)(P_Fu_j))|²,

(u_i) a basis of E, is real analytic on E^m×Gr. φ(g,F)=0 means that F is a subalgebra, I∈F, and that the g_i lie in F and are 0 or in CO(d)∪(−CO(d))=CO(d). By the Łojasiewicz inequality ([He, Theorem 13]) there are C,a with dist((g,F),{φ=0}) ≤ Cφ(g,F)^{1/(2a)} for ‖g_i‖ ≤ 2 and small φ(g,F). Now let A be as in the statement, F a proper subalgebra with I∈F, dim F=l, A ⊂ F^{(σ₁)}. Choose g₁,…,g_m∈A such that every g∈A is Σt_ig_i with |t_i| ≤ 2 (take linearly independent elements for which the volume |g₁∧⋯∧g_{m′}|, m′=dim span A, is at least half of the supremum, use Cramer's rule, and repeat elements if m′<m). Then φ(g₁,…,g_m,F) ≤ Cσ₁², so there is a zero (g′,F′) of φ with |g_i−g_i′| ≤ Cσ₁^{1/a}. If σ₁ is small, g_i′≠0, so g_i′∈CO(d)∩F′. Then g_i′^{-1}∈F′ and g_i′^T=‖g_i′‖²g_i′^{-1}∈F′. So the algebra F_\* generated by I,g₁′,…,g_m′ is a \*-subalgebra, it is contained in F′ and therefore proper, and dist(g,F_\*) ≤ Σ|t_i||g_i−g_i′| ≤ Cσ₁^{1/a} for all g∈A. Hence σ<Cσ₁^{1/a}. ∎

**3.2 The first scale.** *Constants.* Let c_D=1. For n=D,D−1,…,1 let successively ε₀(n)=ε₀c_n/16, let ε(n)∈(0,1), s(n)∈N be numbers ε,s for which (Q3) holds with ε₀(n),κ instead of ε₀,κ for all pairs G_E=(E^×)^∘ (identity component), V=E with the left multiplication and the norm ‖·‖, where E is a *-subalgebra with dim E=n, and let c_{n−1}=ε(n)c_n/(4a). By (A1) there are finitely many pairs up to isometric isomorphism, so this is possible; also there is r_U∈(0,½) such that {x∈E: ‖x−I‖ ≤ r_U} lies in the neighbourhood U of (Q3) for all these E. Put ε₄=min_nε(n)c_n/8. All these numbers depend only on d,κ,ε₀. Constants C, and "ϱ small", may depend on C₀, too.

Cover {g∈CO(d): C₀^{-2} ≤ ‖g‖ ≤ C₀²} by N_U Borel sets of diameter ≤ r_U/(4C₀²) and put c_U=1/N_U. For 1 ≤ n ≤ D let 𝒫(n) be the statement: *there are a \*-subalgebra E with dim E=n, a Borel set 𝒢_\* ⊂ 𝒢 with θ(𝒢_\*) ≥ c_U^{D−n}θ(𝒢), and h∈𝒢_\*, such that h^{-1}𝒢_\* ⊂ E^{(ϱ^{c_n})}.* 𝒫(D) is true (E=M_d). Let n be the smallest number for which 𝒫(n) is true, and let E,𝒢_\*,h be as in 𝒫(n).

There is 𝒢_{\*\*} ⊂ 𝒢_\* with θ(𝒢_{\*\*}) ≥ c_Uθ(𝒢_\*) such that h^{-1}𝒢_{\*\*} has diameter ≤ r_U/(4C₀²). Fix g₀∈𝒢_{\*\*}. For g∈𝒢_{\*\*} we have ‖g₀^{-1}g−I‖ ≤ r_U/4, and since g₀^{-1}g=(h^{-1}g₀)^{-1}(h^{-1}g) and E is closed under inverses, there is x∈E with ‖g₀^{-1}g−x‖ ≤ Cϱ^{c_n}. Let t=‖g₀^{-1}g‖=‖g‖/‖g₀‖. Then x^Tx=t²I+O(ϱ^{c_n}), |x|=tI+O(ϱ^{c_n}), and

 y_g:=t·x|x|^{-1}∈E∩CO(d), ‖y_g‖=‖g‖/‖g₀‖, ‖y_g−g₀^{-1}g‖ ≤ C₂ϱ^{c_n}.

Let A₀={y_g: g∈𝒢_{**}} ⊂ {x∈E: ‖x−I‖ ≤ r_U}. We apply (Q3) with G=G_E, V=E, A=A₀, X={½I} and ϱ′=ϱ^{c_n} instead of δ. Since G_E is open in E, the G_E-submodules of E are the left ideals. We check the hypotheses.

(i) Let 0=V₀<V₁<⋯<V_ℓ=E be a Jordan–Hölder sequence obtained from (A3). The quotient V_{i+1}/V_i is isomorphic to a submodule U of R^d. If T is an isomorphism, then ‖π(g)−π(g′)‖ ≥ c‖g|\_U−g′|\_U‖ ≥ c|‖g‖−‖g′‖| for the action π on the quotient and g,g′∈E∩CO(d), because g|\_U is ‖g‖ times an isometry. So if π(A₀) is covered by m balls of radius ρ∈[ϱ′,1], then {‖g‖: g∈𝒢_{\*\*}} is covered by Cm intervals of length ρ, and (3.1) gives c_U^Dϱ^{ε₄} ≤ θ(𝒢_{\*\*}) ≤ Cmϱ^{-ε₄}ρ^κ. Hence m ≥ cϱ^{2ε₄}ρ^{-κ} ≥ ϱ′^{ε(n)}ρ^{-κ} for small ϱ. For ρ ≥ 1 this is trivial.

(ii) *A₀ is not contained in F^{(σ)}, σ=½ϱ^{c_{n−1}}, for any proper \*-subalgebra F of E.* Otherwise g₀^{-1}𝒢_{\*\*} ⊂ F^{(σ+C₂ϱ^{c_n})} ⊂ F^{(ϱ^{c_{n′}})}, n′=dim F ≤ n−1, because c_{n′} ≤ c_{n−1}<c_n; as θ(𝒢_{\*\*}) ≥ c_U^{D−n+1}θ(𝒢) ≥ c_U^{D−n′}θ(𝒢), 𝒫(n′) would be true (with g₀ in the role of h). By (A4), A₀ is not contained in F^{(c′ϱ^{ac_{n−1}})} for any proper subalgebra F∋I of E, and ac_{n−1}=ε(n)c_n/4. Now let W ⊂ E be a subspace that is not a left ideal, and F={x∈E: xW ⊂ W}, a proper subalgebra with I∈F. If all a∈A₀ had distance <ϱ′^{ε(n)} from the group (Stab_{G_E}W)^∘ ⊂ F in the left-invariant metric of G_E, then, since this metric is comparable with ‖·‖ near I, A₀ ⊂ F^{(Cϱ′^{ε(n)})}=F^{(Cϱ^{ε(n)c_n})}, a contradiction for small ϱ. So the hypothesis (ii) of (Q3) holds.

(iii) A proper left ideal W contains no invertible element, so dist(½I,W) ≥ ½ ≥ ϱ′^{ε(n)}.

By (Q3), for t∈[0,ϱ′^{ε₀(n)}) the matrix (t/2)I is within ϱ′ of a sum of at most s(n) terms ±½a₁⋯a_m, m ≤ s(n), a_i∈A₀. (Expand the products of sums; this may enlarge s(n), but it still depends only on d,κ,ε₀,n.) Replacing y_g by g₀^{-1}g in these products we obtain

(3.2) dist(tI,⟨𝒢^{-1}𝒢⟩_{s(n)}) ≤ C₇ϱ^{c_n} for 0 ≤ t<ϱ^{c_nε₀(n)}.

(For n=1 we have E=RI, and (ii) is empty.)

**3.3 Improving the scale.** The error in (3.2) need not lie in E, so we cannot repeat 3.2 at smaller scales; but the errors themselves are almost additive and satisfy an approximate Leibniz rule.

**Lemma 3.2.** *Let f:[0,t₀]→R be bounded and |f(x)+f(y)−f(x+y)| ≤ h whenever x,y,x+y∈[0,t₀]. Then |f(x)−cx| ≤ 3h on [0,t₀] with c=f(t₀)/t₀.*

*Proof.* (This is a simple case of a theorem of Skof.) g(x)=f(x)−cx satisfies the same inequality and g(t₀)=0. Let S=sup|g|. For x ≤ t₀/2, |2g(x)| ≤ |g(2x)|+h ≤ S+h. For x>t₀/2, |g(x)| ≤ |g(t₀−x)|+h ≤ (S+h)/2+h. So S ≤ (S+3h)/2. ∎

**Lemma 3.3.** *There is C₈=C₈(d) with the following property. Let 𝒢 ⊂ CO(d), s∈N, 0<r ≤ 1, 0<t₀ ≤ 1/26, and dist(tI,⟨𝒢⟩\_s) ≤ r for all t∈[0,t₀]. Then dist(tI,⟨𝒢⟩_{s′}) ≤ C₈r² for all t∈[0,t₀⁴], where s′=20(D+1)s³.*

*Proof.* For t∈[0,t₀] choose G_t∈⟨𝒢⟩_s with ‖G_t−tI‖ ≤ 2r and write G_t=tI+rE_t, ‖E_t‖ ≤ 2. Consider the matrices

 D₁(t,t′)=E_t+E_{t′}−E_{t+t′} (t,t′,t+t′∈[0,t₀]), D₂(t,t′)=tE_{t′}+t′E_t−E_{tt′} (t,t′∈[0,t₀]).

They are bounded, and up to O(r²) their multiples by r are in ⟨𝒢⟩\_{6s²}: G_t+G_{t′}−G_{t+t′}=rD₁(t,t′), G_tG_{t′}−G_{tt′}=rD₂(t,t′)+r²E_tE_{t′}. Let 𝒦 be the closed convex hull of all ±D₁,±D₂.

(a) *If X∈𝒦 and t∈[0,t₀], then dist(rtX,⟨𝒢⟩\_{17(D+1)s³}) ≤ Cr².* By Carathéodory's theorem X is within r of Σ_{i=0}^Dc_iσ_iD^{(i)}, c_i ≥ 0, Σc_i=1, σ_i=±1, with D^{(i)} among the D₁,D₂. Let H_i∈⟨𝒢⟩\_{6s²}, H_i=rD^{(i)}+O(r²). Then Σ_iσ_iG_{tc_i}H_i=Σ_iσ_i(tc_iI+rE_{tc_i})(rD^{(i)}+O(r²))=rtX+O(r²).

(b) *E_t∈13𝒦 for 0 ≤ t ≤ t₀².* Let ℓ be a linear functional on M_d, h=max_𝒦ℓ=max_𝒦|ℓ|, f(t)=ℓ(E_t). By the definition of 𝒦, f satisfies the hypothesis of Lemma 3.2, and |tf(t′)+t′f(t)−f(tt′)| ≤ h for t,t′∈[0,t₀]. So f(t)=ct+O(3h), and with t=t′=t₀ we get |c|t₀² ≤ h+2t₀·3h+3h ≤ 10h. Hence |ℓ(E_t)| ≤ |c|t+3h ≤ 13h for t ≤ t₀². As ℓ is arbitrary, E_t∈13𝒦.

(c) For t,t₁∈[0,t₀²] we have G_{t₁}G_t=t₁tI+r(t₁E_t+tE_{t₁})+O(r²), and by (b) t₁E_t+tE_{t₁}∈13(t+t₁)𝒦 ⊂ t₀𝒦, because 26t₀² ≤ t₀. By (a) (with t=t₀) t₁tI is within Cr² of ⟨𝒢⟩_{s′}. The products t₁t fill [0,t₀⁴]. ∎

*End of the proof of Proposition 3.1.* Start with r₀=C₇ϱ^{c_n} and t₍₀₎=½ϱ^{c_nε₀(n)} from (3.2), and apply Lemma 3.3 j times (to 𝒢^{-1}𝒢), where j is the smallest integer with 2^jc_n ≥ 2; so 2^j<4/c_n. We get the resolution r_j with C₈r_j=(C₈r₀)^{2^j} ≤ (C₇C₈)^{4/c_n}ϱ², which is ≤ ϱ for small ϱ, for all t ≤ t₍₀₎^{4^j}. Since 2^j<4/c_n, we have 4^j<16/c_n², so t₍₀₎^{4^j} ≥ 2^{-16/c_n²}ϱ^{ε₀·4^jc_n²/16} ≥ ϱ^{ε₀} for small ϱ, since 4^jc_n²/16<1. The number of terms and factors is bounded in terms of s(n), j and D. Take the maximum over n. ∎

## 4. Growth

Let 0<ϱ<1, □_m=m+[0,ϱ)^d for m∈ϱZ^d, N(E) the smallest number of balls of radius ϱ that cover E ⊂ R^d, and for a finite measure ν on R^d

 Q(ν)=Σ_{m∈ϱZ^d}ν(□_m)².

Then c∫ν(B(x,ϱ))dν(x) ≤ Q(ν) ≤ C∫ν(B(x,ϱ))dν(x), and ∫ν(B(x,Rϱ))dν(x) ≤ CR^dQ(ν) for R ≥ 1 (compare cubes and balls, 2uv ≤ u²+v²). For a linear map g with ‖g‖,‖g^{-1}‖ ≤ C₀, for probability measures ν,ν″, and for a family ν_ω and a probability measure P(dω)

(4.1) Q(gν) ≤ CQ(ν), Q(∫ν_ωdP(ω)) ≤ ∫Q(ν_ω)dP(ω), Q(ν∗ν″) ≤ CQ(ν)

(C depends on d and C₀; the last bound follows from the second one, applied to translates). gν is the image of ν, ν̌ the image under x↦−x.

**Proposition 4.1.** *Let 1 ≤ p ≤ d be integers, η∈(0,1], κ,ε′∈(0,1). There are k₁∈N and ε₅∈(0,1), depending only on d,η,κ,ε′, and for every C₀ ≥ 1 there is ϱ₀>0 with the following property for 0<ϱ ≤ ϱ₀. Let θ₁,…,θ_{k₁} be probability measures on {g∈CO(d): C₀^{-1} ≤ ‖g‖ ≤ C₀} with*

(4.2) θ_j{g: |‖g‖−t| ≤ ρ} ≤ ϱ^{-ε₅}ρ^κ *for all t∈R, ρ∈[ϱ,1],*

*and ν₀ a probability measure on B(0,C₀) with ν₀(B(ξ,r)) ≤ C₀r^{p−1+η} for all ξ and r∈[ϱ,1]. Let ν_j be the law of gξ−g′ξ′, where ξ,ξ′,g,g′ are independent, ξ,ξ′ with law ν_{j−1} and g,g′ with law θ_j. Then Q(ν_j) ≤ ϱ^{p−ε′} for some j∈{0,…,k₁}.*

*Proof.* **Constants.** Put ε₀=c₆=ε′/(4p) and let s,ε₄ be the numbers of Proposition 3.1 for κ,ε₀. Let ε₃>0 be small, depending on d,η,κ,ε′ (three conditions will be imposed: (4.6), (4.8), (4.9)), k₁=⌈(p+1)/ε₃⌉ and ε₅=ε₄. We write A ⪅ B if A ≤ ϱ^{-Cε₃}B for all small ϱ, with C depending only on d,η,κ,ε′ (*not on ε₃*); "small ϱ" may depend on everything including C₀, so constants are absorbed. A ≈ B means A ⪅ B ⪅ A.

Suppose that Q(ν_j)>ϱ^{p−ε′} for all 0 ≤ j ≤ k₁. Then there is j∈{1,…,k₁} with Q(ν_j) ≥ ϱ^{ε₃}Q(ν_{j−1}); otherwise Q(ν_{k₁})<ϱ^{ε₃k₁}Q(ν₀) ≤ ϱ^{p+1}. We fix this j and write ν=ν_{j−1}, θ=θ_j, ν′=∫gν dθ(g); so ν_j=ν′∗ν̌′. Let q=Q(ν′). By (4.1) and the choice of j, q ≤ CQ(ν) ≤ Cϱ^{-ε₃}Q(ν_j) ≤ C²ϱ^{-ε₃}q, so

(4.3) Q(ν) ≈ Q(ν_j) ≈ q, q^{-1} ⪅ ϱ^{-(p−ε′)}.

By induction, ν and ν′ are supported in a ball of radius C and have masses ≤ Cr^{p−1+η} on balls of radius r∈[ϱ,1], C depending on C₀,k₁.

**Step 1: a structured set.** Let f(m)=ν′(□_m), m∈ϱZ^d; Σf=1, Σf²=q, and f^-(m)=f(−m). If x∈□_a, y∈□_b and x−y∈□_m, then a−b−m∈{−ϱ,0,ϱ}^d. So Q(ν_j) ≤ C‖f∗f^-‖₂² (ℓ² norm), and by (4.3) ‖f∗f^-‖₂² ≥ K₀^{-1}q with K₀=Cϱ^{-ε₃}. Write f=f₁+f₂+f₃, where f₁ is the part with f ≤ q/(100K₀) and f₃ the part with f ≥ 100K₀q. Then ‖f₁‖₂² ≤ q/(100K₀), ‖f₃‖₁ ≤ 1/(100K₀). By Young's inequality ‖f∗f^-‖₂ ≤ ‖f₂∗f₂^-‖₂+2‖f₁‖₂+2‖f₃‖₁‖f‖₂, so ‖f₂∗f₂^-‖₂ ≥ ½K₀^{-1/2}q^{1/2}. The values of f₂ lie in ≤ C log(1/ϱ) dyadic intervals; so there are two level sets A_i={2^iq ≤ f<2^{i+1}q}, A_{i′}, with 2^i,2^{i′}∈[K₀^{-2},K₀²], such that ‖1_{A_i}∗1_{−A_{i′}}‖₂² ⪆ q^{-3}. Since |A_i|,|A_{i′}| ⪅ q^{-1} (Σf=1) and ‖1_A∗1_B‖₂² ≤ |A||B|min(|A|,|B|), also |A_i|,|A_{i′}| ≈ q^{-1}. By the theorem of Balog–Szemerédi–Gowers (Q4) there are A′ ⊂ A_i, B′ ⊂ −A_{i′} with |A′|,|B′| ≈ q^{-1}, |A′+B′| ⪅ q^{-1}. By Ruzsa's triangle inequality |A′−A′||B′| ≤ |A′+B′|², so |A′−A′| ⪅ |A′|, and |A′+A′| ⪅ |A′| by the Plünnecke–Ruzsa inequality. Let 𝖠′=∪_{m∈A′}□_m. We have

(4.4) N(𝖠′) ≈ q^{-1}, N(𝖠′+𝖠′) ⪅ N(𝖠′), ν′(□_m) ⪆ q (m∈A′), ν′(𝖠′) ≈ 1.

By the third relation and the mass bound for ν′, N(𝖠′∩B(x,r))·q ⪅ ν′(B(x,Cr)) ⪅ r^{p−1+η}; so N(𝖠′∩B(x,r)) ⪅ r^{p−1+η}N(𝖠′) for ϱ ≤ r ≤ 1.

**Step 2: many matrices almost preserve one set.** Let u=ν′(𝖠′)=∫ν(g^{-1}𝖠′)dθ(g) ≈ 1. By the Cauchy–Schwarz inequality

 ∫∫ν(g^{-1}𝖠′∩g₀^{-1}𝖠′)dθ(g)dθ(g₀)=∫(∫1_{𝖠′}(gx)dθ(g))²dν(x) ≥ u².

So there is g₀ with ∫ν(g^{-1}𝖠′∩g₀^{-1}𝖠′)dθ(g) ≥ u², and 𝒢₂={g: ν(g^{-1}𝖠′∩g₀^{-1}𝖠′) ≥ u²/2} has θ(𝒢₂) ≥ u²/2 ≈ 1. Since ∫ν(B(x,ϱ))dν(x) ≤ CQ(ν), the set H of all x with ν(B(x,ϱ))>λ:=4Cu^{-2}Q(ν) has ν(H) ≤ u²/4, and λ ⪅ q. For g∈𝒢₂ the set (g^{-1}𝖠′∩g₀^{-1}𝖠′)∖H has ν-mass ≥ u²/4, and every ball of radius ϱ/2 that meets it has mass ≤ λ. So with 𝖠=g₀^{-1}𝖠′

(4.5) N(g^{-1}𝖠′∩𝖠) ⪆ q^{-1} ≈ N(𝖠) *for g∈𝒢₂.*

𝖠 inherits from 𝖠′: N(𝖠±𝖠) ⪅ N(𝖠) and N(𝖠∩B(x,r)) ⪅ r^{p−1+η}N(𝖠), ϱ ≤ r ≤ 1. For g∈𝒢₂ put g̃=g^{-1}g₀; then g^{-1}𝖠′=g̃𝖠. The set 𝖡=g̃𝖠∩𝖠 has N(𝖡) ⪆ N(𝖠), and by Ruzsa's triangle inequality for covering numbers, N(X+Z)N(Y) ≤ CN(X−Y)N(Y+Z),

 N(𝖠+g̃𝖠) ≤ CN(𝖠−𝖡)N(𝖡+g̃𝖠)/N(𝖡) ⪅ N(𝖠−𝖠)N(g̃(𝖠+𝖠))/N(𝖠) ⪅ N(𝖠).

So all g̃=g^{-1}g₀, g∈𝒢₂, belong to the set 𝓡 of all matrices f with ‖f‖ ≤ C and N(𝖠+f𝖠) ⪅ N(𝖠).

**Step 3: scalars.** By [He, Lemma 30] (Q5) sums, differences and products of a bounded number of elements of 𝓡, and inverses of elements of 𝓡 with bounded norm, satisfy a bound of the same form (with a larger C), and the same is true for matrices within ϱ of such a matrix. We choose ε₃ so small that for small ϱ

(4.6) θ(𝒢₂) ≥ ϱ^{ε₄}.

By (4.2) and Proposition 3.1 every tI, 0 ≤ t ≤ ϱ^{ε₀}, is within ϱ of a sum of ≤ s terms ±h, h a product of ≤ s matrices (g^{-1}g′)^{±1}, g,g′∈𝒢₂. As g^{-1}g′=g̃(g̃′)^{-1}, we get, with constants C depending also on s, i.e. on d,κ,ε′ only,

(4.7) N(𝖠+t𝖠) ⪅ N(𝖠) for all t∈[0,ϱ^{ε₀}].

**Step 4: segments.** Let 𝖠_ϱ be a maximal ϱ-separated subset of 𝖠, N₁=#𝖠_ϱ ≈ N(𝖠). Let t∈[0,ϱ^{ε₀}]. By (4.7) and the Cauchy–Schwarz inequality there are ⪆ N₁³ quadruples (a,a′,b,b′)∈𝖠_ϱ⁴ with |a+ta′−b−tb′| ≤ 2ϱ. For given a,a′,b′ there are ≤ C choices of b. So t(a′−b′)∈𝖠_ϱ−𝖠_ϱ+B(0,2ϱ) for ⪆ N₁² pairs (a′,b′)∈𝖠_ϱ². Integrate over t: there is a set 𝒫 ⊂ 𝖠_ϱ² with #𝒫 ⪆ N₁² such that for (a′,b′)∈𝒫

 T(a′,b′)={t∈[0,ϱ^{ε₀}]: t(a′−b′)∈𝖠_ϱ−𝖠_ϱ+B̄(0,2ϱ)} *has Lebesgue measure* ⪆ ϱ^{ε₀}.

*Independent directions.* Let W ⊂ R^d be a linear subspace with dim W ≤ p−1 and w=ϱ^{c₆}. For fixed b′ the points a′∈𝖠_ϱ with dist(a′−b′,W) ≤ w lie in ≤ Cw^{-(p−1)} balls of radius w, so their number is ⪅ w^{-(p−1)}w^{p−1+η}N₁=ϱ^{c₆η}N₁. Hence

(4.8) #{(a′,b′)∈𝖠_ϱ²: dist(a′−b′,W) ≤ ϱ^{c₆}} ⪅ ϱ^{c₆η}N₁² ⪅ ϱ^{c₆η}#𝒫.

The constants hidden in ⪅ do not depend on ε₃. So, if ε₃ is small (depending on d,η,κ,ε′) and ϱ is small, the left side is <#𝒫, and for every such W there is (a′,b′)∈𝒫 with dist(a′−b′,W)>ϱ^{c₆}. So we find successively (a′\_i,b′\_i)∈𝒫, 1 ≤ i ≤ p, such that y_i=a′\_i−b′\_i has distance >ϱ^{c₆} from span(y₁,…,y_{i−1}).

*Conclusion.* Let T_i=T(a′_i,b′_i). For t_i∈T_i we have Σt_iy_i∈p𝖠−p𝖠+B(0,2pϱ). The linear map (t_i)↦Σt_iy_i, R^p→R^d, is injective with Jacobian |y₁∧⋯∧y_p| ≥ ϱ^{pc₆}. So the image of ∏T_i is a subset of a p-dimensional subspace of p-dimensional measure ⪆ ϱ^{pc₆+pε₀}, and N(p𝖠−p𝖠) ⪆ ϱ^{-p+pc₆+pε₀}=ϱ^{-p+ε′/2}. By the Plünnecke–Ruzsa inequality and (4.3), N(p𝖠−p𝖠) ⪅ N(𝖠) ≈ q^{-1} ⪅ ϱ^{-p+ε′}. Hence

(4.9) ϱ^{ε′/2} ⪅ ϱ^{ε′},

which is false if ε₃ is small. ∎

*Remark.* The proposition says that the dimension of ν_j at the scale ϱ increases to p−ε′, as long as ν₀ has no concentration on sets of dimension p−1. It cannot increase beyond p in general (take all θ_j on multiples of I and ν₀ on a p-dimensional subspace).

## 5. The multilinear estimate, and proof of Theorem U

**Proposition 5.1.** *Let d=2p−1 be odd, p ≥ 1, η∈(0,1], κ∈(0,1). There are k∈N and ε₅,ε₆∈(0,1), depending only on d,η,κ, and for every C₀ ≥ 1 there is M₀ with the following property for M ≥ M₀. Let X₁,…,X_k be independent random elements of CO(d) with C₀^{-1} ≤ ‖X_j‖ ≤ C₀ and*

(5.1) P(|‖X_j‖−t| ≤ ρ) ≤ M^{ε₅}ρ^κ *for all t∈R, ρ∈[M^{-1},1],*

*and let ν₀,P₀ be Borel measures on B(0,C₀) with masses ≤ C₀ and ν₀(B(x,r)),P₀(B(x,r)) ≤ C₀r^{p−1+η} for all x and r∈[M^{-1},1]. Then*

 ∫∫|E e^{iM⟨ξ,X₁X₂⋯X_ku⟩}|dν₀(ξ)dP₀(u) ≤ M^{-ε₆}.

*Proof.* We may assume that ν₀,P₀ are probability measures: add to each of them a multiple of the normalised Lebesgue measure of B(0,1) such that the total mass becomes C₀, and divide by C₀. The mass bounds remain true with another constant (p−1+η ≤ d), and the double integral decreases at most by the factor C₀². Put ϱ=1/M.

*(a) Moving to differences.* Let k₁,ε₅ be the numbers of Proposition 4.1 for ε′=η/2 (we decrease ε₅ at the end), let θ_j be the law of X_j^T (note ‖X^T‖=‖X‖), and let ν_j be as in that proposition; k=k₁+1. For 0 ≤ j<k let g_{u,j}(ζ)=E e^{iM⟨ζ,X_{j+1}⋯X_ku⟩}. This is the Fourier transform of a probability measure. If g(ζ)=∫e^{i⟨ζ,w⟩}dm(w), m a probability measure, and ν′ is a probability measure, then with a function σ, |σ|=1, σg=|g|,

(5.2) ∫|g|dν′=∫(∫σ(ζ)e^{i⟨ζ,w⟩}dν′(ζ))dm(w) ≤ (∫|∫σ(ζ)e^{i⟨ζ,w⟩}dν′(ζ)|²dm(w))^{1/2} ≤ (∫∫|g(ζ−ζ′)|dν′(ζ)dν′(ζ′))^{1/2}.

Since g_{u,j−1}(ζ)=E g_{u,j}(X_j^Tζ), we get, with ν′\_j the law of gξ, g∼θ_j, ξ∼ν_{j−1},

 ∫|g_{u,j−1}|dν_{j−1} ≤ ∫|g_{u,j}|dν′\_j ≤ (∫|g_{u,j}|dν_j)^{1/2}.

Integrating over u and iterating (Jensen's inequality) we obtain

(5.3) ∫∫|g_{u,0}(ξ)|dν₀(ξ)dP₀(u) ≤ (∫∫|g_{u,j}(ζ)|dν_j(ζ)dP₀(u))^{2^{-j}}, 0 ≤ j ≤ k₁.

By Proposition 4.1 there is j ≤ k₁ with Q(ν_j) ≤ ϱ^{p−η/2}. We fix it and write X=X_{j+1}, Y=X_{j+2}⋯X_k (Y=I if j=k₁), ν=ν_j.

*(b) The last step.* The double integral on the right side of (5.3) is ≤ E_Y𝒲_Y, 𝒲_Y=∫∫|E_Xe^{iM⟨ζ,XYu⟩}|dν(ζ)dP₀(u). Fix Y and let P be the law of Yu; P(B(x,r)) ≤ Cr^{p−1+η} for r∈[ϱ,1]. Let X′ be an independent copy of X. By the Cauchy–Schwarz inequality

 𝒲_Y² ≤ E_{X,X′}|I(X−X′)|, I(H)=∫∫e^{iM⟨ζ,Hu⟩}dν(ζ)dP(u).

(5.4) *Let H∈M_d, ‖H‖ ≤ 2C₀, |Hu| ≥ ρ₀|u| for all u, ϱ ≤ ρ₀ ≤ 1. Then |I(H)| ≤ Cϱ^{-d/2}Q(ν)^{1/2}(ϱ/ρ₀)^{(p−1+η)/2}.*

Indeed, let φ ≥ 0 be a smooth function with ∫φ=1, supported in a small ball B(0,c) such that |φ̂(w)| ≥ ½ for all w=Hu in question, φ̂(w)=∫φ(x)e^{i⟨x,w⟩}dx, and φ_ϱ=ϱ^{-d}φ(·/ϱ). Then, P_H being the law of Hu and P″=φ̂^{-1}P_H, I(H)=∫∫e^{iM⟨ζ,w⟩}(ν∗φ_ϱ)(ζ)dζdP″(w), and

 |I(H)|² ≤ ‖ν∗φ_ϱ‖₂²∫_{B(0,C)}|∫e^{iM⟨ζ,w⟩}dP″(w)|²dζ ≤ Cϱ^{-d}Q(ν)·C_N∫∫(1+M|w−w′|)^{-N}dP_H(w)dP_H(w′),

where we inserted a Schwartz function in ζ. For every w∈supp P_H and R ≥ 1, P_H(B(w,Rϱ))=P{u: |Hu−w| ≤ Rϱ} ≤ sup_xP(B(x,2Rϱ/ρ₀)) ≤ C(Rϱ/ρ₀)^{p−1+η}. So the last double integral is ≤ C(ϱ/ρ₀)^{p−1+η}, which proves (5.4).

For X=tO, X′=t′O′ we have |(X−X′)u| ≥ |t−t′||u|. So if |‖X‖−‖X′‖| ≥ ρ₀, then by (5.4) and d=2p−1

 |I(X−X′)| ≤ Cϱ^{-(2p−1)/2+(p−η/2)/2+(p−1+η)/2}ρ₀^{-(p−1+η)/2} ≤ Cϱ^{η/4}ρ₀^{-p/2}.

By (5.1) the probability of |‖X‖−‖X′‖|<ρ₀ is ≤ ϱ^{-ε₅}ρ₀^κ. With ρ₀=ϱ^{η/(4p)} we get 𝒲_Y² ≤ Cϱ^{η/8}+ϱ^{κη/(4p)−ε₅}. We decrease ε₅ such that ε₅ ≤ κη/(8p). Then 𝒲_Y ≤ Cϱ^{c} with c=κη/(16p), and by (5.3) the integral in question is ≤ (Cϱ^{c})^{2^{-k₁}} ≤ M^{-ε₆} with ε₆=2^{-k₁−1}c for large M. ∎

**Proof of Theorem U.** Let d=2p−1 ≥ 3, η∈(0,1], and let Γ be normalised with δ=δ_Γ ≥ (d−1)/2+η=p−1+η. Let κ=κ₁(d,η) be the number of Proposition 2.3, let k,ε₅,ε₆ be the numbers of Proposition 5.1 for d,η,κ, and ε_b=ε₂=ε₅/2. All exponents below depend only on d and η, constants C may depend on Γ and χ.

Let χ∈C_c^∞(R^d×R^d) vanish near the diagonal, v₁,v₂∈B(0,1), μ_i=μ(·−v_i), Bf(x)=∫|x−y|^{iT}χ(x,y)f(y)dμ₂(y). We show

(5.5) ‖B‖_{L²(μ₂)→L²(μ₁)} ≤ CT^{-ε}, T ≥ 1, *with ε=ε(d,η)>0 and C independent of v₁,v₂.*

By Step 2 of ALLDIM, §9.1, which uses nothing else about B, (5.5) implies the FUP with exponent d/2−δ+ε.

Let T be large, s=T^{-2/3}, τ=T^{-1/(6k+3/4)}, M=τ^{-1/4}; then Tsτ^{2k}=M and s ≤ τ. For a₀∈S_s let B_{a₀}f=B(ψ_{a₀}(·−v₂)^{1/2}f). As Σψ_{a₀}=1 on Λ and #S_s ≤ Cs^{-δ},

 ‖Bf‖ ≤ Σ_{a₀}‖B_{a₀}‖‖ψ_{a₀}(·−v₂)^{1/2}f‖ ≤ Cs^{-δ/2}max_{a₀}‖B_{a₀}‖·‖f‖, ‖B_{a₀}‖⁴=‖B_{a₀}B_{a₀}^*‖² ≤ ∫∫|K(x,x′)|²dμ₁(x)dμ₁(x′),

 K(x,x′)=∫e^{iT(log|x−v₂−v|−log|x′−v₂−v|)}χ(x,v+v₂)χ̄(x′,v+v₂)ψ_{a₀}(v)dμ(v).

So (5.5) follows from

(5.6) ∫∫|K(x,x′)|²dμ₁(x)dμ₁(x′) ≤ Cs^{2δ}M^{-c} *for every a₀∈S_s.*

Fix a₀ and v₀∈Λ with ψ_{a₀}(v₀)≠0. If K(x,x′)≠0, then |x−v₂−v₀| and |x′−v₂−v₀| lie in [c,C]; let 𝒳 be the set of these pairs. On supp ψ_{a₀} we have |v−v₀| ≤ Cs; there the product χχ̄ is constant up to O(s), and the phase is constant+⟨𝖽,v−v₀⟩+O(Ts²) with 𝖽=T(J(x′−v₂−v₀)−J(x−v₂−v₀)), Ts²=T^{-1/3}. As in ALLDIM, §5 ("End of the proof"), (2.3) and Lemma 2(i) there give, for (x,x′)∈𝒳 and A=(a₀,a₁,…,a_k),

 |K(x,x′)| ≤ CΣ_{a₁,…,a_k}|S_A(x,x′)|+C(s+T^{-1/3}+τ)s^δ, S_A(x,x′)=Σ_BW̃_{AB}∫e^{i⟨𝖽,E_{AB}z⟩}w_{a_k}(z)dμ(z),

Σ_BW̃_{AB} ≤ Cs^δτ^{(k−1)δ}∏_j|θ_j|, |S_A| ≤ Cs^δτ^{kδ}∏_j|θ_j|, θ_j=θ_{a_{j−1},a_j}, |θ_j| ≤ 1 its total mass. There are ≤ Cτ^{-kδ} tuples (a₁,…,a_k), so

(5.7) |K(x,x′)|² ≤ Cτ^{-kδ}Σ_{a₁,…,a_k}|S_A(x,x′)|²+Cs^{2δ}T^{-c}.

Call A *good* if (2.4) holds for all pairs (a_{j−1},a_j), 1 ≤ j ≤ k, and |θ_j| ≥ M^{-ε₂} for all j. By Proposition 2.3, applied to the *fixed* a₀∈S_s and to every a_{j−1}∈S_τ (j ≥ 2), at most CM^{-ε_bκ}τ^{-kδ} tuples (a₁,…,a_k) contain a pair violating (2.4). So the contribution of the A that are not good to the first term of (5.7) is ≤ Cs^{2δ}(M^{-ε_bκ}+M^{-2ε₂}).

Let A be good. By the Cauchy–Schwarz inequality in B

 |S_A(x,x′)|² ≤ (Σ_BW̃_{AB})∫∫w_{a_k}(z)w_{a_k}(z′)|Σ_BW̃_{AB}e^{i⟨𝖽,E_{AB}z−E_{AB}z′⟩}|dμ(z)dμ(z′).

Let B=(b₁,…,b_k) have the law ⊗θ_j/|θ_j| and put X_j=O_{a_{j−1}}Z_j(b_j), ξ=M^{-1}σ_A𝖽(x,x′), u=O_{a_k}(m(z)−m(z′)). By Lemma 2(iii) of ALLDIM the exponent is M⟨ξ,X₁⋯X_ku⟩+O(τM), τM=τ^{3/4}. The X_j are independent, X_j∈CO(d), ‖X_j‖=ζ(b_j;q_{a_{j−1}},p_{a_j})∈[C₀^{-1},C₀], and (5.1) holds: for ρ∈[M^{-1},M^{-ε_b}] by (2.4) and |θ_j| ≥ M^{-ε₂}, for ρ∈[M^{-ε_b},1] because 1 ≤ M^{ε_bκ}ρ^κ. Let ν₀ be the image of 1_𝒳μ₁⊗μ₁ under (x,x′)↦ξ, and P₀ the image of τ^{-2δ}w_{a_k}(z)w_{a_k}(z′)dμ(z)dμ(z′) under (z,z′)↦u. For fixed x′ the map x↦ξ is an affine function of J(x−v₂−v₀) with the factor M^{-1}σ_AT ≍ 1, and J is bi-Lipschitz on {c ≤ |w| ≤ C}; so ν₀(B(ξ,r)) ≤ Cr^δ. For fixed z′ the map z↦u is bi-Lipschitz on supp w_{a_k}, and w_{a_k} ≤ Cτ^δ; so P₀(B(u,r)) ≤ Cr^δ. As δ ≥ p−1+η, Proposition 5.1 applies and gives

 ∫∫_𝒳|S_A|²dμ₁dμ₁ ≤ (Σ_BW̃_{AB})²τ^{2δ}(∫∫|E e^{iM⟨ξ,X₁⋯X_ku⟩}|dν₀dP₀+Cτ^{3/4}) ≤ C(s^δτ^{kδ})²M^{-c}.

Insert this into (5.7), sum over the ≤ Cτ^{-kδ} good tuples, and add the other contributions: this is (5.6). As M=T^{c}, (5.5) follows. ∎

*Remark.* Where the hypotheses are used: d odd only in the last step of Proposition 5.1; δ>⌈d/2⌉−1 in Proposition 2.3 and in the growth to dimension p. For even d=2p the same proof gives growth to dimension p−ε′, but (5.4) would need p+1−η+ε″. For d=2 the case 0<δ ≤ 1 is settled by a different argument in P402, Theorem 6.

## 6. Reduction of dimension: proof of Theorem G

**6.1 Preliminaries.**

**Lemma 6.1.** *Let m be a Möbius map of S^n and Λ ⊂ S^n compact. Then β_n^\*(mΛ)=β_n^\*(Λ).*

*Proof.* For y,y′∈S^n, |m(y)−m(y′)|=(|m′(y)||m′(y′)|)^{1/2}|y−y′|, where |m′| is the conformal factor. The map (Uv)(z)=|m′(z)|^{n/2}v(m(z)) is unitary on L²(S^n), and U𝓑_χ(h)U^{-1} has the kernel (2πh)^{-n/2}|m′(z)|^{i/h}|m′(z′)|^{i/h}|z−z′|^{2i/h}χ₁(z,z′) with χ₁(z,z′)=|m′(z)|^{n/2}|m′(z′)|^{n/2}χ(m(z),m(z′)). The unimodular factors commute with 1_{Λ(r)}, and χ₁ is smooth and vanishes near the diagonal. As m^{-1}((mΛ)(r)) ⊂ Λ(Lr), L ≥ 1 a Lipschitz constant of m^{-1}, we get N_n(h;χ,r,mΛ) ≤ N_n(h;χ₁,Lr,Λ). So β_n^\*(mΛ) ≥ β_n^\*(Λ), and the converse follows by exchanging m and m^{-1}. ∎

**Lemma 6.2.** *‖𝓑_χ(h)‖_{L²(S^n)→L²(S^n)} ≤ C(χ) for 0<h<1; hence β_n^\*(Λ) ≥ 0. If Λ is covered by ≤ C_Λr^{-δ} balls of radius r for every r∈(0,1), then β_n^\*(Λ) ≥ n/2−δ. If Λ has at least two points, then β_n^\*(Λ) ≤ n/2.*

*Proof.* 𝓑_χ^\*𝓑_χ has the kernel K(y,y′)=(2πh)^{-n}∫_{S^n}e^{iTΦ(x)}χ̄(x,y)χ(x,y′)dx, T=2/h, Φ(x)=log|x−y′|−log|x−y|. For x∈S^n, y≠x, the gradient of x↦log|x−y| along S^n is −P_xy/|x−y|², P_x the orthogonal projection onto T_xS^n=x^⊥; this is −½ times the image of y under the stereographic projection σ_x from x onto x^⊥, and |σ_x(y)−σ_x(y′)|=2|y−y′|/(|x−y||x−y′|). So |∇Φ(x)|=|y−y′|/(|x−y||x−y′|) ≥ |y−y′|/4 on the support of the amplitude, where |x−y|,|x−y′| ≥ c_χ. There all derivatives of Φ are ≤ C|y−y′| (for |y−y′| ≤ c_χ/2 integrate along the geodesic from y to y′, which stays at distance ≥ c_χ/2 from x; for larger |y−y′| this is trivial). Integrating by parts n+1 times, |K(y,y′)| ≤ Ch^{-n}(1+|y−y′|/h)^{-n−1}, and Schur's test gives ‖𝓑_χ‖² ≤ C. The kernel of 1_{Λ(r)}𝓑_χ1_{Λ(r)} is bounded by Ch^{-n/2}; so N_n(h;χ,r,Λ) ≤ Ch^{-n/2}|Λ(r)| ≤ Ch^{-n/2}r^{n−δ} under the covering hypothesis; with r=C₁h^ρ and ρ→1 we get β_n^\* ≥ n/2−δ. Let x₀≠x₁ be in Λ, χ=1 near (x₀,x₁), f=1_{B(x₁,c₀h)} with a small c₀∈(0,1], and h small. For x∈B(x₀,c₀h) the phase (2/h)log|x−y| varies by ≤ 1/2 for y∈B(x₁,c₀h), so |𝓑_χ(h)f(x)| ≥ ch^{-n/2}h^n. Hence the norm of 𝓑_χ(h)f in L²(B(x₀,c₀h)) is ≥ ch^{n}, while ‖f‖ ≤ Ch^{n/2}. Both balls lie in Λ(C₁h^ρ) for C₁ ≥ 1, 0<ρ<1. So N_n(h;χ,C₁h^ρ,Λ) ≥ ch^{n/2}, and β_n^\* ≤ n/2. ∎

**Lemma 6.3 (smooth amplitudes).** *Let χ̃∈C^∞(S^p×S^p) vanish near the diagonal, and let M∈N, 2M ≥ 3p. There is C such that for all a∈C^{2M}(S^p×S^p) with a=χ̃a, all h∈(0,1) and all Borel sets X ⊂ S^p, ‖1_X𝓑_a(h)1_X‖ ≤ C‖a‖\_{C^{2M}}‖1_X𝓑_{χ̃}(h)1_X‖.*

*Proof.* Let {Y_{j,m}} be an orthonormal basis of spherical harmonics, Y_{j,m} of degree j, −ΔY_{j,m}=j(j+p−1)Y_{j,m}; there are ≤ C(1+j)^{p−1} of degree j, and ‖Y_{j,m}‖\_∞ ≤ C(1+j)^{(p−1)/2}. Expand a(x,y)=Σa_{jmkm′}Y_{j,m}(x)Y_{k,m′}(y). Applying Δ^M in x if j ≥ k and in y if j<k, and integrating by parts, |a_{jmkm′}| ≤ C(1+j+k)^{-2M}‖a‖\_{C^{2M}}. So Σ|a_{jmkm′}|‖Y_{j,m}‖\_∞‖Y_{k,m′}‖\_∞ ≤ C‖a‖\_{C^{2M}}Σ_{j,k}(1+j)^{3(p−1)/2}(1+k)^{3(p−1)/2}(1+j+k)^{-2M} ≤ C‖a‖\_{C^{2M}}. Since a=aχ̃, 1_X𝓑_a1_X=Σa_{jmkm′}M_{Y_{j,m}}1_X𝓑_{χ̃}1_XM_{Y_{k,m′}} with multiplication operators M_Y; the series converges in operator norm. ∎

**Lemma 6.4 (coordinates near S^p).** *Let 1 ≤ p<d and S^p=S^d∩(R^{p+1}×0). For y∈S^d with |y″|<1 write y=(b y′,y″), y′∈S^p, y″∈R^{d−p}, b=(1−|y″|²)^{1/2}.*
 (a) *dy=(1−|y″|²)^{(p−1)/2}dy′dy″.*
 (b) *For Λ ⊂ S^p compact, Λ_p(r)={y′∈S^p: dist(y′,Λ) ≤ r} and 0<r ≤ 1/3: Λ(r) ⊂ {y′∈Λ_p(2r), |y″| ≤ r} and {y′∈Λ_p(r), |y″| ≤ r} ⊂ Λ(3r).*
 (c) *Let |x″|,|y″| ≤ r. Then ||x−y|²−|x′−y′|²| ≤ 4r². For c₀∈(0,1] there is r₀(c₀)>0 such that for r ≤ r₀(c₀) and |x′−y′| ≥ c₀: |x−y|^{2i/h}=|x′−y′|^{2i/h}e^{iϑ(x′,y′)}, where all derivatives of ϑ of order ≤ 2M in (x′,y′) on {|x′−y′| ≥ c₀} are ≤ C(c₀)r²/h.*

*Proof.* (a) |dy|²=b²|dy′|²+|dy″|²+⟨y″,dy″⟩²/b²; the determinant of the last two terms is 1+|y″|²/b²=b^{-2}. (b) If |y−λ| ≤ r, λ∈Λ, then |y″| ≤ r, 1−b ≤ r², and |y′−λ| ≤ |y′−by′|+|by′−λ| ≤ r²+r ≤ 2r. If |y′−λ| ≤ r and |y″| ≤ r, then |y−λ| ≤ (1−b)+|y′−λ|+|y″| ≤ 3r. (c) With a=(1−|x″|²)^{1/2} and t=⟨x′,y′⟩, |x−y|²−|x′−y′|²=2(1−ab)t−2⟨x″,y″⟩, and 0 ≤ 1−ab ≤ r². So |x−y|²=|x′−y′|²(1+ω), ω=(2(1−ab)t−2⟨x″,y″⟩)/(2−2t), which on {2−2t ≥ c₀²} is a function of t with all derivatives ≤ Cr². For small r, |ω| ≤ 1/2, and ϑ=h^{-1}log(1+ω). ∎

**6.2 The proof.** By Lemma 6.1 (in dimensions d and p) we may assume S=S^p=S^d∩(R^{p+1}×0). Write N_d(h;χ,r)=N_d(h;χ,r,Λ) and N_p(h;χ,r) for the operators on S^d and S^p. If Λ is one point, then 𝓑_χ(h)=0 on Λ(r) for small r and both sides are +∞. Otherwise both sides are finite (Lemma 6.2).

**Step 1: β_d^\*(Λ) ≥ β_p^\*(Λ)+(d−p)/2.** *Claim.* Let 1/2 ≤ ρ<1, C₁ ≥ 1, χ∈C^∞(S^d×S^d) with χ(x,y)=0 for |x−y|<c_χ, c_χ ≤ 1. Let χ̃∈C^∞(S^p×S^p), χ̃=1 for |x′−y′| ≥ c_χ/2, χ̃=0 for |x′−y′| ≤ c_χ/4. There are h₀∈(0,1), C with
 N_d(h;χ,C₁h^ρ) ≤ Ch^{(d−p)/2−(1−ρ)(d−p)}N_p(h;χ̃,2C₁h^ρ), 0<h ≤ h₀.

*Proof.* Let r=C₁h^ρ, h small. For |x″|,|y″| ≤ r put a_{x″y″}(x′,y′)=e^{iϑ(x′,y′)}χ(x,y) with ϑ of Lemma 6.4(c) for c₀=c_χ/2. If χ(x,y)≠0, then |x′−y′|² ≥ c_χ²−4r² ≥ c_χ²/4; so a_{x″y″}=χ̃a_{x″y″} is well defined, and its C^{2M}-norm is ≤ C, uniformly in x″,y″,h, since r²/h ≤ C₁²h^{2ρ−1} ≤ C. Let v∈L²(S^d), supp v ⊂ Λ(r). By Lemma 6.4(b), v(·,y″)=0 unless |y″| ≤ r, and v(·,y″) is supported in Λ_p(2r). For x∈Λ(r) we have x′∈Λ_p(2r), |x″| ≤ r and by Lemma 6.4(a)
 𝓑_χ(h)v(x)=(2πh)^{-(d−p)/2}∫_{|y″| ≤ r}\[𝓑^p_{a_{x″y″}}(h)v(·,y″)](x′)(1−|y″|²)^{(p−1)/2}dy″,
𝓑^p the operator on S^p. By Lemma 6.3, ‖1_{Λ_p(2r)}𝓑^p_{a_{x″y″}}1_{Λ_p(2r)}‖ ≤ CN_p(h;χ̃,2r). So ‖𝓑_χv(·,x″)‖\_{L²(Λ_p(2r))} ≤ Ch^{-(d−p)/2}N_p∫_{|y″| ≤ r}‖v(·,y″)‖dy″ ≤ Ch^{-(d−p)/2}N_pr^{(d−p)/2}‖v‖. Taking the L²-norm over |x″| ≤ r gives ‖1_{Λ(r)}𝓑_χv‖ ≤ Ch^{-(d−p)/2}r^{d−p}N_p(h;χ̃,2r)‖v‖. ∎(claim)

Let β be an admissible exponent for Λ in S^p, ε₁>0, and ρ₀ the number of the definition for ε₁/2. Let ρ=max{ρ₀,1/2,1−ε₁/(2(d−p))}<1. For all C₁,χ and 0<h ≤ h₀, N_p(h;χ̃,2C₁h^ρ) ≤ N_p(h;χ̃,2C₁h^{ρ₀}) ≤ Ch^{β−ε₁/2}, so N_d(h;χ,C₁h^ρ) ≤ Ch^{β+(d−p)/2−ε₁}. For h∈(h₀,1), N_d ≤ C by Lemma 6.2. So β+(d−p)/2 is admissible in S^d.

**Step 2: β_p^\*(Λ) ≥ β_d^\*(Λ)−(d−p)/2.** *Claim.* Let 1/2 ≤ ρ<1, C₁ ≥ 1, and χ∈C^∞(S^p×S^p) with χ(x′,y′)=0 for |x′−y′|<c₁, c₁ ≤ 1. There are χ^{(1)}∈C^∞(S^p×S^p) and 𝛘∈C^∞(S^d×S^d), both vanishing near the diagonal, and h₀,C with
 N_p(h;χ,C₁h^ρ) ≤ Ch^{-(d−p)/2}N_d(h;𝛘,3C₁h^ρ)+ChN_p(h;χ^{(1)},C₁h^ρ), 0<h ≤ h₀.

*Proof.* Let χ^{(1)}=1 for |x′−y′| ≥ c₁ and =0 for |x′−y′| ≤ c₁/2. Let ζ∈C_c^∞(R^{d−p}), ζ=1 near 0, ζ(z)=0 for |z| ≥ c₁/4. Then 𝛘(x,y)=χ(x′,y′)ζ(x″)ζ(y″) (0 if |x″| ≥ 1 or |y″| ≥ 1) is smooth on S^d×S^d, and where it is not 0, |x−y|² ≥ c₁²−4(c₁/4)² ≥ c₁²/2 by Lemma 6.4(c). Let r=C₁h^ρ ≤ 1/3; note h ≤ r. Let g∈L²(S^p) with supp g ⊂ Λ_p(r), and v(y)=h^{-(d−p)/2}1_{|y″|<h}g(y′). Then ‖v‖ ≤ C‖g‖, and supp v ⊂ Λ(3r) by Lemma 6.4(b). Let x′∈Λ_p(r), |x″|<h, h small. By Lemma 6.4(c) with c₀=c₁ and with h in place of r, for |y″|<h
 e^{iϑ}χ(x′,y′)(1−|y″|²)^{(p−1)/2}=χ(x′,y′)+hψ_{x″y″}(x′,y′), ψ_{x″y″}=χ^{(1)}ψ_{x″y″}, ‖ψ_{x″y″}‖\_{C^{2M}} ≤ C,
because the derivatives of ϑ are O(h²/h) and 1−(1−|y″|²)^{(p−1)/2}=O(h²). So, with c₂=(2π)^{-(d−p)/2}ω_{d−p}>0 and the average over |y″|<h,
 𝓑_𝛘(h)v(x)=c₂[𝓑^p_χ(h)g(x′)+h·avg_{|y″|<h}𝓑^p_{ψ_{x″y″}}(h)g(x′)].
By Lemma 6.3, ‖1_{Λ_p(r)}𝓑^p_{ψ_{x″y″}}g‖ ≤ CN_p(h;χ^{(1)},r)‖g‖. The set {x′∈Λ_p(r),|x″|<h} is contained in Λ(3r). Integrating over it, ‖1_{Λ(3r)}𝓑_𝛘v‖ ≥ ch^{(d−p)/2}(‖1_{Λ_p(r)}𝓑^p_χg‖−ChN_p(h;χ^{(1)},r)‖g‖). On the other hand ‖1_{Λ(3r)}𝓑_𝛘v‖ ≤ CN_d(h;𝛘,3r)‖g‖. Take the supremum over g. ∎(claim)

Starting with a given χ and applying the claim k times (to χ, χ^{(1)}, χ^{(2)}=(χ^{(1)})^{(1)},…), and using N_p(h;χ^{(k)},r) ≤ Ch^{-p/2}, we get functions 𝛘_0,…,𝛘_{k−1} on S^d×S^d with
 N_p(h;χ,C₁h^ρ) ≤ C Σ_{j<k}h^{j−(d−p)/2}N_d(h;𝛘_j,3C₁h^ρ)+Ch^{k−p/2}, 0<h ≤ h₀.
Let β be admissible for Λ in S^d, ε₁>0, ρ=max(ρ₀,1/2) with ρ₀ the number for ε₁, and k ≥ p/2+|β|+d. Then N_p(h;χ,C₁h^ρ) ≤ Ch^{β−(d−p)/2−ε₁} for h ≤ h₀, and N_p ≤ C for h∈(h₀,1). So β−(d−p)/2 is admissible in S^p. This proves Theorem G. ∎

## 7. Proofs of the corollaries

*Normalisation.* Let Γ ⊂ Isom(H^{n+1}) be non-elementary and convex cocompact, Λ_Γ≠S^n. An element ≠1 of Isom(H^{n+1}) is a Möbius map of S^n different from the identity, so its fixed point set in S^n is closed and has no interior point. Γ is countable. By Baire's theorem there is a point of the open set S^n∖Λ_Γ which is fixed by no element of Γ∖{1}. After a conjugation this point is ∞, and Γ is normalised. By Lemma 6.1, β_n^*(Λ_Γ) and e(Γ) do not change.

**Proof of Corollary 1.** (a) e(Γ) ≥ 0 always. For δ ≤ (d−1)/2=⌊(d−1)/2⌋ and every η′>0, (Q7)(b) gives a normalised Γ with δ_Γ=δ and e(Γ) ≤ η′; so e_*(d,δ)=0. For δ>(d−1)/2 use Theorem U with η=min{1,δ−(d−1)/2}. (b) As δ_Γ<d, Λ_Γ≠S^d, and we may normalise Γ. By Theorem U and (Q8), i(Γ) ≥ e(Γ) ≥ ε(d,η).
(c) Let ε₀=ε(d,1/4) ≤ ½ and ε(d)=ε₀/2 ≤ 1/4. Let Γ be as in (c). If δ_Γ<d/2−1/4, then R(λ) is holomorphic in {Im λ>−1/4} ⊃ {Im λ>−ε(d)}. If d/2−1/4 ≤ δ_Γ ≤ d/2+ε(d), then δ_Γ ≥ (d−1)/2+1/4 and δ_Γ<d; by Theorem U the FUP holds with the exponent d/2−δ_Γ+ε₀ ≥ ε₀−ε(d)=ε(d)>0, and (Q8) gives the assertion. ∎

**Lemma 7.1.** *Let Γ ⊂ Isom(H^{d+1}) be non-elementary and convex cocompact, and let S be the round sphere of smallest dimension p that contains Λ_Γ; 1 ≤ p ≤ d. Let H_S be the totally geodesic (p+1)-dimensional subspace with ∂H_S=S. Then ΓS=S, the restriction Γ→Isom(H_S)≅Isom(H^{p+1}) has a finite kernel, and its image Γ|\_S is discrete, non-elementary and convex cocompact, with limit set Λ_Γ and exponent δ_Γ. If S₁ ⊃ S is a round q-sphere, p<q ≤ d, then there is a non-elementary, convex cocompact and orientation preserving group Γ₁ ⊂ Isom(H_{S₁})≅Isom(H^{q+1}) with limit set Λ_Γ and exponent δ_Γ.*

*Proof.* The intersection of two round spheres is a round sphere, a point or empty, and Λ_Γ is infinite. So S is unique, and ΓS=S because ΓΛ_Γ=Λ_Γ. Hence ΓH_S=H_S. Let o∈H_S. The elements of the kernel fix o, so the kernel is finite. Γ acts properly discontinuously on H_S, so Γ|\_S is discrete. The convex hull of Λ_Γ is contained in H_S, and Γ acts on it cocompactly; so Γ|\_S is convex cocompact, and its limit set is Λ_Γ. The Poincaré series of Γ at o is the one of Γ|\_S multiplied by the order of the kernel. For the last statement use the hyperboloid model: H_{S₁} ⊂ R^{1,q+1}=R^{1,p+1}⊕R^{q−p} and H_S=H_{S₁}∩R^{1,p+1}. Let r be a reflection of R^{q−p}. For g∈Γ|\_S let ĝ=g⊕1 or g⊕r such that ĝ preserves the orientation of H_{S₁}; g↦ĝ is an injective homomorphism into Isom(H_{S₁}). Its image Γ₁ preserves H_S and acts there as Γ|_S; so Γ₁ is discrete, its limit set is Λ_Γ, it acts cocompactly on the convex hull of Λ_Γ, and it has the exponent δ_Γ. ∎

**Proof of Corollary 2.** Let S be a round p-sphere containing Λ_Γ. By Theorem G (for p=d there is nothing to prove) and the definition of e(Γ),

(7.1) e(Γ)=β_S^\*(Λ_Γ)+(d−p)/2−d/2+δ_Γ=β_S^\*(Λ_Γ)−(p/2−δ_Γ).

(i) β_S^*(Λ_Γ) ≥ 0 by Lemma 6.2. If Λ_Γ=S, then δ_Γ=p, and (i) gives e(Γ) ≥ p/2. This proves (ii) for Λ_Γ=S with p=2, and (iii) for Λ_Γ=S.

(ii) Since d ≥ 3, we may enlarge S if p=1; so let p=2, Λ_Γ≠S and δ_Γ<2. If S is not the smallest sphere, let Γ₁ ⊂ PSL₂(C) be the group of Lemma 7.1 for S₁=S; otherwise let Γ₁ be the subgroup of index ≤ 2 of the orientation preserving elements of Γ|_S, which has the same limit set and exponent. Normalise Γ₁. By (Q6), β_S^*(Λ_Γ) ≥ 1−δ_Γ+ε(δ₀), and (7.1) gives e(Γ) ≥ ε(δ₀).

(iii) Let Λ_Γ≠S. Let Γ₁ be Γ|_S if S is the smallest sphere, and the group of Lemma 7.1 for S₁=S otherwise. Normalise Γ₁. By Theorem U in dimension p, β_S^*(Λ_Γ) ≥ p/2−δ_Γ+ε(p,η); use (7.1).

(iv) Normalise Γ₁=Γ|_S and use (Q7)(a) with n=p, and (7.1). The statement on the resolvent is (Q8). ∎

**Proof of Corollary 3.** As 1 ≤ p_n ≤ d, it is enough to consider a value p which p_n takes for infinitely many n, and only these n. By (Q8), i(Γ_n) ≥ e(Γ_n). If p<2δ, then e(Γ_n) ≥ δ−p/2>0 by Corollary 2(i). If p ≤ 2, then e(Γ_n) is bounded below by a positive number by (ii) with δ₀=min(δ,1/2). If p ≥ 3 is odd and δ>(p−1)/2, then e(Γ_n) ≥ ε(p,min{1,δ−(p−1)/2})>0 by (iii). Each of these three cases contradicts i(Γ_n)→0. So p ≥ 3 and δ ≤ p/2<p, hence Λ_{Γ_n}≠S_n. If α_{S_n}(Γ_n) ≥ α₀>0 for infinitely many of these n, then e(Γ_n) ≥ ε′(p,min(α₀,1))>0 for them by (iv), a contradiction. For d=3 we get p_n=3 for all large n, δ ≤ 1, and α_{S_n}(Γ_n)=α(Γ_n). ∎

**Proof of the statement in Remark 2.** Let Λ_Γ lie in a round circle S. By Lemma 7.1 and Selberg's lemma there is a torsion-free convex cocompact group of orientation preserving isometries of H² with limit set Λ_Γ and exponent δ_Γ. By (Q9), β_S^*(Λ_Γ) ≥ 2/5−3δ_Γ/4, and (7.1) with p=1 gives e(Γ) ≥ 2/5−3δ_Γ/4−1/2+δ_Γ=δ_Γ/4−1/10. ∎

## 8. What this does and does not settle

**Settled.** (1) For odd d ≥ 3 the uncertainty principle: a gain over d/2−δ_Γ that depends only on δ_Γ and d exists if and only if δ_Γ>(d−1)/2 (Corollary 1(a)). (2) For odd d ≥ 3 and torsion-free Γ with (d−1)/2<δ_Γ ≤ d/2 the improvement of the essential gap is bounded below by a positive function of δ_Γ and d (Corollary 1(b)). (3) In every dimension d ≥ 3 the same for the groups of Corollary 2(ii),(iii).

**Not settled.** (1) *The gap for small δ.* For d ≥ 3 and δ_Γ ≤ ⌊(d−1)/2⌋ we do not know whether the improvement of the essential gap can be bounded below in terms of δ_Γ and d only. (For d=3 it can, for every δ_Γ>0: `NOTE-GAP-DIMENSION-THREE.md`. For odd d ≥ 5 it can if δ_Γ>(d−3)/2: `NOTE-GAP-ODD-DIMENSIONS.md`. For d=4 it can, for every δ_Γ>0: `NOTE-GAP-DIMENSION-FOUR.md`. For even d ≥ 6 it can if δ_Γ>d/2−2: `NOTE-GAP-EVEN-DIMENSIONS.md`. For every d ≥ 5 it can if δ_Γ>⌊(d−2)/3⌋: `NOTE-GAP-ABOVE-OBSTRUCTION.md` (31 December 2026). What follows then concerns d ≥ 5 and δ_Γ ≤ ⌊(d−2)/3⌋.) The FUP cannot give this (ALLDIM, Theorem D(b)): on two linked spheres |x−y| is constant. This does not show that the gap degenerates. The FUP is a statement about one operator, and the gap is a statement about all powers of a transfer operator, where the points on the two linked spheres would have to be used again and again. (This is only a heuristic remark.) We have neither a proof of a uniform gap nor a family of groups with fixed δ_Γ along which it degenerates; Corollary 3 lists what we can say about such a family.
(2) *Even dimensions d ≥ 4.* For δ_Γ ≤ d/2−1 the FUP gain cannot depend only on δ_Γ (ALLDIM, Theorem D(b)). For d/2<δ_Γ<d the bound β_d^* ≥ 0 gives e(Γ) ≥ δ_Γ−d/2. For d/2−1<δ_Γ ≤ d/2 this text does not decide it, except for α(Γ) ≥ α₀ and for the groups of Corollary 2. (This range is settled in `NOTE-EVEN-DIMENSIONS.md`: also for even d ≥ 4 the gain has a positive lower bound in terms of δ_Γ and d for all δ_Γ>d/2−1.) Sections 2, 3 and 4 hold for every d ≥ 2 and δ_Γ ≥ ⌈d/2⌉−1+η; they give growth to dimension d/2−ε′, while the last step of §5 needs two measures whose dimensions add up to more than d. For δ_Γ close to d/2 the argument of Peng–Wu on closed manifolds (see §9) would settle the case of even d. For d=2 this difficulty was overcome in P402 by an argument with circles.
(3) No explicit value of ε(d,η) is given. The proof uses compactness (the Łojasiewicz inequality) and the constants of He and de Saxcé.
(4) For δ_Γ>d/2+ε(d,η) Theorem U gives no gap, because the exponent d/2−δ_Γ+ε is then <0. If Λ_Γ contains no round circle, Tao's theorem (see §9) gives a gap without a condition on δ_Γ.

## 9. What is new and what is due to others

**New, as far as we know** (search described below): Theorem U and Corollary 1 for d ≥ 3 (for δ_Γ close to d/2 see the item on Wu–Peng and Peng–Wu below); Proposition 2.3 (non-concentration of the conformal factor without any hypothesis except δ>⌈d/2⌉−1); Proposition 3.1 (scalars from conformal matrices with non-concentrated norms, whatever their rotational parts are); Theorem G in the exact form β_d^\*(Λ)=β_S^\*(Λ)+(d−p)/2 (the case Λ=S¹ ⊂ S² was known, see below); Corollaries 2 and 3.

**Due to others.**
- *Bourgain–Dyatlov*, arXiv:1704.02909v2: the case d=1, and the idea that the gain can depend on δ only, by the discretised sum-product theorem applied to the derivatives of the group elements. In their §1.1 they consider a group which acts on H³ and preserves a circle; this is an instance of the phenomenon behind Theorem G. *Jin–Zhang–Zhang*, arXiv:2601.19663v1, Proposition 3.16, prove the exponent 1/2 for Λ=S¹ ⊂ S² by treating the normal variable as a parameter; this is the inequality ≥ of Theorem G for d=2, p=1, Λ=S.
- *He* and *He–de Saxcé* [He], [HS1]: the sum-product theorem (Q3), approximate rings (Q5), and the scheme "find the smallest algebra that contains the set at some scale" (used in §3.2). *Bourgain–Gamburd*: the growth argument by the theorem of Balog, Szemerédi and Gowers (Q4), used in §4. *Tao–Vu*, *Ruzsa*, *Plünnecke*, *Łojasiewicz*, *Skof* (Lemma 3.2).
- *Khalil*, arXiv:2305.00527, and *Baker–Khalil–Sahlsten*, arXiv:2407.16699v3: flattening of measures under convolution and its use for the decay of Patterson–Sullivan measures and for spectral gaps in all dimensions, with constants that depend on the non-concentration of the measure near affine hyperplanes. Baker, Khalil and Sahlsten say of an improvement that is independent of the doubling constant "à la Bourgain and Dyatlov" that the question "remains open in higher dimensions". Theorem U answers it for odd d and δ_Γ>(d−1)/2. For the works of Backus–Leng–Tao, Naud, Stoyanov and Khalil (arXiv:2404.09424v2) see ALLDIM, §11.
- *Tao*, arXiv:2403.19550v2, Theorem A.1, obtains from the theorem of *Cohen* (arXiv:2305.05022v2) an essential gap if Λ_Γ contains no round circle, without a condition on δ_Γ; its size depends on Γ. Corollary 1(c) has no condition on Λ_Γ, but needs odd d and δ_Γ ≤ d/2+ε(d).
- *Cladek–Tao*, arXiv:2012.02747v4: for odd d and δ close to d/2 an uncertainty principle with a gain for *all* δ-regular sets (for the Fourier transform; proved by bounds for the additive energy). There the gain depends on the regularity constant of the set. For limit sets Theorem U removes this dependence, and it holds in the whole range δ>(d−1)/2. For the Fourier transform and arbitrary regular sets the gain has to depend on the regularity constant, already for d=1. (This example is due to *Dyatlov–Jin*, arXiv:1608.02238v3, Proposition 3.17, who obtain a gain O(M^{2δ−1}/log M); centring the digits gives the sharper bound below. For 1/2<δ<1 see *Kangabire*, arXiv:2406.06815v1, Theorem 1, whose gain is exponentially small in M^{2δ−1}. Take the Cantor sets with the digits 0,…,K−1, K=⌊M^δ⌋, δ<1/2, in base M, on both sides of the discrete Fourier transform of size M^k. After multiplication by functions of modulus 1 on these sets the digits may be replaced by centred ones, and testing with these functions gives a norm ≥ M^{-k(1/2−δ_M)}(1−CM^{4δ−2})^k, δ_M=log K/log M; so the gain is O(M^{4δ−2}/log M).) For the phase log|y−y′| of this text that is not so in general: for d=1 and 2/5<δ<8/15 see Cohen–Dyatlov, arXiv:2609.30261v2, Theorem 1.4.
- *Dyatlov–Zahl*, arXiv:1504.06589v3: the FUP and (Q8). *Cohen–Dyatlov*, arXiv:2609.30261v2: (Q9).
- *Peng–Wu*, doi:10.5281/zenodo.25736469, version 1.0.1 (29 December 2026) (read in the source): for every non-elementary convex cocompact hyperbolic manifold of dimension ≥ 3 with Λ_Γ≠S^d they bound the improvement of the gap from below by c_da^{4δ+4}/(A^8(1+log(A/a))), where A is the regularity constant of the Patterson–Sullivan measure and a measures the spread of Λ_Γ in the directions of the smallest round sphere S^m that contains it; and they show that no gain is common to all manifolds of a given dimension, by groups with δ→0. Our question is whether A and a can be removed when δ is fixed. They also reduce the gap of a group with limit set in a round sphere to the smallest such sphere, by comparing orbit sums up to a function holomorphic for Re s>δ−1 (paragraph "Reduction to the smallest sphere"). So for the *gap itself* the reduction of dimension is due to them; Theorem G is the corresponding exact statement for the exponent of the uncertainty principle, with a different proof.
- *Wu–Peng* (doi:10.5281/zenodo.25676373, version 1.0.0, and *An explicit polynomial excess over half entropy on closed real hyperbolic manifolds*, version 1.0.0) and *Peng–Wu* (*A uniform gap above half entropy for quantum limits on closed hyperbolic manifolds*, version 2.0.0), of 27 and 28 December 2026, bound the entropy of quantum limits from below. For this they exclude a norm ≥ h^{o(1)} of the operator with the phase w log|x−y| between two sets with covering bounds and total dimension close to d, for every d ≥ 2. They do not treat limit sets. An auditor of this text observed that with f(t)=g(t)=max(δ_Γ,d/2)t their argument would give Corollary 1(c), and Theorem U for δ_Γ close to d/2, also for even d (`AUDIT-B-ODD-DIMENSIONS.md`, F13). We have not checked these proofs. Theorem U contains in addition the range (d−1)/2<δ_Γ<d/2−c(d), d odd.
- The coding, the matrices Z(b;y,x) and the reduction in (Q1) are taken from ALLDIM, which follows Bourgain–Dyatlov.

**Search.** arXiv listings up to 30 December 2026 for "fractal uncertainty principle", "essential spectral gap" with "hyperbolic", "resonance" with "convex cocompact", "Patterson–Sullivan" with "uniform", "sum-product" with "Fourier decay", and the papers that cite the works above, as far as they were found for P402 and ALLDIM. We found no statement about a gain for limit sets that depends only on δ for d ≥ 3. An auditor searched again on 30 December 2026 (arXiv, Zenodo, Hexagon, public repositories of the authors above), with the same result.

**Checks.** Theorem G was tested in a flat model (`checks/odd-dimensions/check3.py`): Λ the middle-thirds Cantor set, in R and in R×{0} ⊂ R², kernel (2πh)^{-n/2}|x−y|^{2i/h}χ, neighbourhoods of radius h=3^{-3},3^{-4},3^{-5}. The quotient of the norm in R² by h^{1/2} times the norm in R was 0.7984, 0.7977, 0.7979; the proof in §6 predicts the limit 2/√(2π)=0.7979. The remark on Cantor sets above was tested for M ≤ 1024 (`checks/odd-dimensions/cantor_gain.py`). This is no part of the proofs. §§2–6 were read a second time, line by line and against the quoted sources.
