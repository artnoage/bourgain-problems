*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents, who had no part in writing it, audited complementary parts of the first version in a hostile way: `AUDIT-A-SPHERES-OF-HALF-DIMENSION.md` (Sections 0, 1, 2, 6 and 7) and `AUDIT-B-SPHERES-OF-HALF-DIMENSION.md` (Sections 3, 4 and 5 with the end of the proof of Theorem C). Both reports say "valid with minor fixes": no gap was found, and no proof needed a repair. The fixes concern wording, scope, credit, sources, and trivial or formal cases; they are made in this version. Report A, Section 5, has a second derivation of the main step (Step 3) of Proposition 3; report B, Section 9, has second derivations of the growth step of Proposition 4(a), of (4.3) and of the step ∗ in 5.1. There is no independent second proof of the whole, and the text depends on the notes that it uses. It is not refereed, and no human has checked it. sha256 of the audited version: 51cfc6ee3a9a27f83c367ee2aa6d9f09c898a84196c4a52f287a8c4fe5a259ef.*

# The gain in the uncertainty principle and in the spectral gap is controlled by non-concentration near round spheres of dimension ⌊(d−1)/2⌋

30 December 2026. This text uses the following notes of this folder. In brackets: the beginning of the sha256 of the original, with which the text was written, and of the published version, with which it was compared afterwards.

- ALLDIM = `NOTE-EVERY-DIMENSION.md` (47630851…, d521fca5…),
- [U] = `NOTE-ODD-DIMENSIONS.md` (eefa6614…, 8f754fb4…),
- [E] = `NOTE-EVEN-DIMENSIONS.md` (3fb1fb5d…, a617cf52…),
- P402 = `NOTE.md` (954a6585…, ae588851…),
- [D3] = `NOTE-GAP-DIMENSION-THREE.md` (published version f0dc5e50…).

The numbers of theorems, lemmas, formulas and sections are those of the published versions.

## 0. Results

**Notation** (as in [E, §0]). Γ ⊂ Isom(H^{d+1}) is a non-elementary convex cocompact group with limit set Λ_Γ ⊂ S^d and critical exponent δ_Γ. It is *normalised* if Λ_Γ≠S^d and ∞∈S^d∖Λ_Γ has trivial stabiliser; torsion and orientation reversing elements are allowed. β_d^*(Λ) is the best exponent in the fractal uncertainty principle (FUP) of Dyatlov and Zahl (arXiv:1504.06589v3, Definition 1.1), and

 e(Γ)=β_d^*(Λ_Γ)−(d/2−δ_Γ) ≥ 0

is the gain over the volume bound. For torsion-free Γ with δ_Γ ≤ d/2 let i(Γ) ≥ e(Γ) be the improvement of the essential spectral gap over d/2−δ_Γ ([U, §0, (Q8)]).

**Sphere exponents.** A *round m-sphere*, 0 ≤ m ≤ d−1, is the intersection of S^d ⊂ R^{d+1} with an affine (m+1)-plane, if it has more than one point (a round 0-sphere is a pair of points). Σ^{(w)} is the closed w-neighbourhood of Σ in S^d. Let μ_Γ be the Patterson–Sullivan probability measure of Γ on S^d with respect to the centre of the ball. We define α_m(Γ) as the supremum of all α ≥ 0 for which there is a constant C with

(0.1) μ_Γ(Σ^{(w)}) ≤ Cw^α *for all round m-spheres Σ ⊂ S^d and 0<w ≤ 1.*

The constant C may depend on Γ. A Möbius map is bi-Lipschitz on S^d, maps round m-spheres to round m-spheres, and transforms the Patterson–Sullivan measure into a measure with a density bounded above and below with respect to that of the conjugate group; so α_m(Γ) is a conjugacy invariant. Every round m-sphere lies in a round (m+1)-sphere. So

(0.2) δ_Γ=α_0(Γ) ≥ α_1(Γ) ≥ ⋯ ≥ α_{d−1}(Γ), *and* α_m(Γ) ≥ δ_Γ−m *for* 0 ≤ m ≤ d−1.

(α_0=δ_Γ by the bounds cr^{δ_Γ} ≤ μ_Γ(B(x,r)) ≤ Cr^{δ_Γ}, x∈Λ_Γ. For the last inequality cover Σ^{(w)} by Cw^{-m} balls of radius 2w.)

**Theorem C.** *Let d ≥ 1, m=⌊(d−1)/2⌋ and α₀∈(0,1]. There is ε=ε(d,α₀)>0 such that*

 e(Γ) ≥ ε(d,α₀) *for every normalised Γ ⊂ Isom(H^{d+1}) with α_m(Γ) ≥ α₀.*

*Hence i(Γ) ≥ ε(d,α₀) for every torsion-free non-elementary convex cocompact Γ ⊂ Isom(H^{d+1}) with δ_Γ ≤ d/2 and α_m(Γ) ≥ α₀.*

The number ε does not depend on δ_Γ, on the constant C in (0.1) or on any other property of Γ.

For d ≤ 2 this is known: there m=0, α_0(Γ)=δ_Γ, and the statement is the theorem of Bourgain and Dyatlov (arXiv:1704.02909v2) for d=1 and P402, Theorem 6, for d=2. (e(Γ) depends only on Λ_Γ and δ_Γ; so by Selberg's lemma one can pass to a torsion-free and orientation preserving subgroup of finite index.) For d ≥ 3 the following known results are special cases.
- By (0.2), α_m(Γ) ≥ η if δ_Γ ≥ m+η. So Theorem C contains [U, Theorem U] (d odd) and [E, Theorem E] (d even).
- Let α(Γ) be the sphere exponent of ALLDIM, §0: there m=d−1, and only spheres in R^d of radius ≥ R₁, R₁>0 arbitrary, are considered. For d ≥ 2 we have m ≤ d−2, so every round m-sphere that is close to Λ_Γ lies in a hyperplane or in a (d−1)-sphere of radius ≥ 1 of R^d. Hence α_m(Γ) ≥ α(Γ), and Theorem C contains ALLDIM, Theorem D(a), the bound in terms of α(Γ).

*New are the groups with δ_Γ ≤ ⌊(d−1)/2⌋ and small or vanishing α(Γ), except for those with limit set in a round sphere of smaller dimension that are covered by [U, Corollary 2(ii)–(iv)] or the proof of [E, Corollary 3].* For example Λ_Γ may be contained in a round (d−1)-sphere, or have large parts near spheres of any dimension >m. (If Λ_Γ lies in a round p-sphere S, p<d, then [U, Corollary 2(ii)–(iv)] bounds e(Γ) from below if p ≤ 2 (in terms of a lower bound for δ_Γ), if p is odd and δ_Γ ≥ (p−1)/2+η, or if p is minimal and the sphere exponent α_S(Γ) inside S is ≥ α₀. For even p and δ_Γ>p/2−1 see the proof of [E, Corollary 3].) For d=3 the statement on i(Γ) is contained in [D3, Theorem V], because α_1(Γ) ≤ δ_Γ; only the bound for e(Γ) is new there. If Λ_Γ lies in a round 3-sphere, the statement on i(Γ) is known for every d ≥ 3, by [D3, Corollary 2].

**Corollary 1.** *Let d ≥ 1 and m=⌊(d−1)/2⌋. For 0 ≤ j ≤ d−1, α_j(Γ)>0 if and only if Λ_Γ is not contained in a round j-sphere. So e(Γ) ≥ ε(d,min(1,α_m(Γ)))>0 for every normalised Γ whose limit set is not contained in a round m-sphere.*

**Corollary 2 (families with degenerating gain).** *Let Γ_n ⊂ Isom(H^{d+1}) be torsion-free, non-elementary convex cocompact groups with δ_{Γ_n} ≤ d/2 and i(Γ_n)→0. Let S_n be a round sphere of the smallest possible dimension p_n that contains Λ_{Γ_n} (S_n=S^d is allowed), and m_n=⌊(p_n−1)/2⌋. Then α_{m_n}(Γ_n)→0. In other words, for every η>0 and every large n there are round m_n-spheres Σ and arbitrarily small w>0 with μ_{Γ_n}(Σ^{(w)}) ≥ w^η.*

(In [E, Corollary 3] it was shown that δ ≤ m_n for large n if δ_{Γ_n}=δ is fixed, and in ALLDIM that α(Γ_n)→0. If p_n=3 for infinitely many n, then even δ_{Γ_n}→0 for these n, by [D3, Corollary 2].)

**Proposition S (the dimension m is optimal).** *Let d ≥ 3, m=⌊(d−1)/2⌋ and m−1<δ ≤ m. For every ε₁>0 there is a normalised Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ, α_{m−1}(Γ) ≥ δ−m+1>0 and e(Γ) ≤ ε₁. So Theorem C is false with α_{m−1} in the place of α_m.*

So for the *uncertainty principle* spheres of dimension m=⌊(d−1)/2⌋, and not smaller ones, are the obstacle. For the *gap* it remains open for d ≥ 5 whether α_m(Γ_n)→0 with δ_{Γ_n} bounded below can make the improvement tend to 0; for d=3 and d=4 (m=1, circles) it cannot, by [D3, Theorem V] and by `NOTE-GAP-DIMENSION-FOUR.md`, Theorem A (proved later). (For d ≥ 5 it cannot either if δ_{Γ_n} ≥ ⌊(d−2)/3⌋+η with a fixed η>0; this was proved later, for δ_{Γ_n} ≥ ⌊(d−3)/2⌋+η in `NOTE-GAP-ODD-DIMENSIONS.md` for odd d and in `NOTE-GAP-EVEN-DIMENSIONS.md` for even d, and for all these exponents, on 31 December 2026, in `NOTE-GAP-ABOVE-OBSTRUCTION.md`.) (If δ_{Γ_n}→0, the improvement can tend to 0 in every dimension d ≥ 2, by the examples of Peng and Wu, doi:10.5281/zenodo.25736469, v1.0.1.)

**Idea of the proof.** The proofs of [U, Theorem U] and [E, Theorem E] use the lower bound for δ mainly at three kinds of places: for the non-concentration of measures near affine (p−1)-planes (p=m+1), for the non-concentration of μ near round spheres of dimension ≤ p−1, and for the statement that the norms of the random conformal matrices do not concentrate. (Two further places are in 5.2, items 2 and 3; there δ ≥ β is enough, with the number β of §1.) The first two can be replaced by α_m(Γ) ≥ α₀. The third one was proved in [U] from the second one, for most pairs of parameters. We prove it here for every Γ and all parameters, with an exponent that depends only on d and a lower bound for δ (Proposition 3); this extends [D3, Proposition 6] to all dimensions.

## 1. Non-concentration near spheres and planes

From now on Γ is normalised, Λ=Λ_Γ ⊂ R^d, δ=δ_Γ, and μ is the Patterson–Sullivan measure on Λ ⊂ R^d as in [E, §1]. The stereographic projection is bi-Lipschitz near Λ, and there μ and μ_Γ correspond to each other up to a density which is bounded above and below. We use the conventions and the tools (T1)–(T3), (T6), (T7), (1.2)–(1.7), (L1)–(L5) and Lemma 4 of [E]. None of them needs a lower bound for δ. In particular 𝐯(x)=(x,|x|²,1)∈R^{d+2}, 𝔅((x,s,t),(x′,s′,t′))=st′+s′t−2⟨x,x′⟩, 𝔅(𝐯(x),𝐯(y))=|x−y|², J(v)=v/|v|². *Exponents never depend on Γ; constants C,c may.* Let

 p=m+1=⌊(d−1)/2⌋+1=⌈d/2⌉.

**Lemma 1.** *Let 0 ≤ j ≤ d−1 and 0<α<α_j(Γ). There is C such that for every linear subspace S ⊂ R^{d+2} with dim S ≤ j+2 and 0<w ≤ 1*

(1.1) μ{x∈R^d: dist(𝐯(x),S) ≤ w} ≤ Cw^{α/8}.

*Proof.* We may assume that w is small. By (0.2) α<δ. Let E={x∈Λ: dist(𝐯(x),S) ≤ w}, and for x₀∈E let ℓ₀ be the linear functional 𝔅(·,𝐯(x₀)) on S.
*Case 1: ‖ℓ₀‖ ≤ w^{1/4} for some x₀∈E.* For x∈E choose l∈S with |𝐯(x)−l| ≤ w. Then |x−x₀|²=𝔅(𝐯(x),𝐯(x₀))=ℓ₀(l)+O(w) ≤ Cw^{1/4}. So E ⊂ B(x₀,Cw^{1/8}) and μ(E) ≤ Cw^{δ/8} ≤ Cw^{α/8}.
*Case 2: ‖ℓ₀‖>w^{1/4} for all x₀∈E.* We may assume E≠∅. Let x₀∈E, l₀∈S with |𝐯(x₀)−l₀| ≤ w, and let u∈S be a unit vector with 𝔅(u,𝐯(x₀))=‖ℓ₀‖. Consider f(t)=𝔅(l₀+tu,l₀+tu)=𝔅(l₀,l₀)+2t𝔅(l₀,u)+t²𝔅(u,u). As 𝔅(𝐯(x₀),𝐯(x₀))=0, |𝔅(l₀,l₀)| ≤ C₂w; and 𝔅(l₀,u) ≥ w^{1/4}−Cw ≥ ½w^{1/4}. For t₀=2C₂w^{3/4} and small w we have t₀w^{1/4}=2C₂w and t₀²|𝔅(u,u)| ≤ Cw^{3/2}, so f(t₀)>0>f(−t₀). Hence there is t∈[−t₀,t₀] with f(t)=0. The vector l₁=l₀+tu∈S is isotropic and |l₁−𝐯(x₀)| ≤ Cw^{3/4}. Its last coordinate is not 0, so l₁ is a multiple of some 𝐯(x₁) (because 𝔅((x,s,1),(x,s,1))=2(s−|x|²)), and |x₁−x₀| ≤ Cw^{3/4}. So E lies in the Cw^{3/4}-neighbourhood of Σ_S={x: 𝐯(x)∈S}≠∅. The points of S^d that correspond to isotropic lines in S form a round sphere of dimension dim S−2 ≤ j, or a single point (if 𝔅 is degenerate on S); so Σ_S is contained in a round j-sphere of S^d. By (0.1) μ(E) ≤ Cw^{3α/4} ≤ Cw^{α/8}. ∎

**Lemma 2.** *Let β>0, and suppose that for some C_N*

(1.2) μ{x: dist(𝐯(x),S) ≤ w} ≤ C_Nw^β *for every subspace S ⊂ R^{d+2} with dim S ≤ p+1 and 0<w ≤ 1.*

*Then for R ≥ 1 there is C with the following property. Let |x₀| ≤ R, let E be an affine subspace of R^d with dim E ≤ p−1, and 0<w ≤ 1. Then*

 μ{x: 1/R ≤ |x−x₀| ≤ R, dist(J(x−x₀),E) ≤ w} ≤ Cw^β.

*Proof.* Let E=y₀+V with a linear subspace V, and let x be in the set. For y=J(x−x₀) we have x=x₀+J(y), y=y₀+v+e with v∈V, |e| ≤ w, and |y| ≥ 1/R. By [E, (1.6)], |y|²𝐯(x)=|y|²𝐯(x₀)+D_{x₀}y+𝐨, 𝐨=(0,1,0). So 𝐯(x) has distance ≤ Cw from the subspace spanned by 𝐯(x₀), D_{x₀}y₀+𝐨 and D_{x₀}V, whose dimension is ≤ 2+(p−1)=p+1. Now use (1.2) (with Cw in the place of w; for Cw>1 the claim is trivial). ∎

**The parameter β.** Let α₀∈(0,1] and α_m(Γ) ≥ α₀. We put β=α₀/9. By Lemma 1 with j=m=p−1 and some α∈(8α₀/9,α₀), (1.2) holds with this β. Moreover β<α₀ ≤ α_0(Γ)=δ, that is,

(1.3) β ≤ δ, 0<β<1.

*From now on we use only (1.2) and (1.3), and we prove that e(Γ) is bounded below by a positive number that depends only on d and β.*

**Proof of Corollary 1.** The second statement follows from the first one and from Theorem C. If Λ_Γ=S^d, then α_j(Γ) ≥ d−j>0 by (0.2), and Λ_Γ is not contained in a round j-sphere. So let Λ_Γ≠S^d; as α_j(Γ) is a conjugacy invariant, we may assume that Γ is normalised. If Λ is contained in a round j-sphere, then α_j(Γ)=0. Let Λ be not contained in a round j-sphere. Then α_j(Γ)>0 is proved word for word as the first equivalence in ALLDIM, Lemma S(i), with round j-spheres in the place of (d−1)-spheres:
- *There are ε₀,r₁∈(0,1) with Λ∩B(x,r) ⊄ Σ^{(ε₀r)} for all x∈Λ, r ≤ r₁ and all round j-spheres Σ.* Otherwise, as shown there, one obtains by renormalisation and passage to a limit (a limit of round j-spheres of S^d is a round j-sphere or a point) a round sphere of dimension ≤ j that contains a non-empty relatively open subset of Λ. Let T be such a sphere of the smallest dimension. With a loxodromic g∈Γ with repelling fixed point in this open subset one gets Λ ⊂ T, a contradiction.
- Let Σ be a round j-sphere, r ≤ r₁, {x_i} a maximal r-separated subset of Λ∩Σ^{(ε₀r/2)}, and x_i′∈Λ∩B(x_i,r) outside Σ^{(ε₀r)}. The balls B(x_i′,ε₀r/2) are disjoint from Σ^{(ε₀r/2)}, lie in Σ^{(3r)}, have bounded overlap and mass ≥ cr^δ, while μ(Σ^{(ε₀r/2)}) ≤ C#{x_i}r^δ. So μ(Σ^{(3r)}) ≥ (1+c)μ(Σ^{(ε₀r/2)}) with c>0 independent of Σ and r. By iteration μ(Σ^{(w)}) ≤ Cw^α with α=log(1+c)/log(6/ε₀)>0. ∎

## 2. The norms of the random conformal matrices do not concentrate

For b∈Γ∖{1} and x,y∈R^d with q_b≠x, p_b≠y let ζ_τ(b;y,x)=τ^{-1}λ_b|p_b−y|^{-2}|q_b−x|^{-2}; this is the norm of the conformal matrix Z(b;y,x) of (T1). In this section Γ is an arbitrary normalised group and B₀ a fixed ball that contains Λ and all p_γ,q_γ.

**Proposition 3.** *Let d ≥ 1, 0<δ₀ ≤ δ, L=d+3, a=1/(16L), a₂=a/4 and κ₁=a₂δ₀2^{-L}. For K ≥ 1, c₁>0 there are C and ρ₀>0 (depending on Γ,K,c₁) such that for all x,y∈B₀, t∈R, 0<τ ≤ 1 and τ^{1/6} ≤ ρ ≤ ρ₀ the set*

 𝓑={b∈Γ∖{1}: τ/K ≤ λ_b ≤ Kτ, |p_b−y| ≥ c₁, |q_b−x| ≥ c₁, |ζ_τ(b;y,x)−t| ≤ ρ}

*has at most Cρ^{κ₁}τ^{-δ} elements.*

(The coding in [U, (Q1)] and [E, (T1)] is formulated for d ≥ 2. For d=1 the facts from [E, §1] that are used here have the same proofs, and this case is not used below.)

*Proof.* Let 𝓑≠∅. For b∈𝓑, ζ_τ(b;y,x)∈[C^{-1},C]; so t∈[C^{-1},C] if ρ₀ is small. Let ς=ρ^a=ρ^{4a₂}. We have τ ≤ ρ⁶.

*Step 1: factorisation.* We apply [E, Lemma 4] to b∈𝓑 with t₁=ρ² and t_{i+1}=ρ²ς^i, 1 ≤ i ≤ L. This is possible for small ρ₀, since λ_b/t_{L+1} ≤ Kρ^{6−2−La}. With b₁=l₁, c_i=e_i=l_i^{-1}l_{i+1} and b₃=R_{L+1} we obtain b=b₁c₁c₂⋯c_Lb₃, λ_{b₁} ≍ ρ², λ_{c_i} ≍ ς, λ_{b₃} ≍ t₃:=τρ^{-2}ς^{-L} ≤ ρ³. For 0 ≤ i ≤ L let g_i=b₁c₁⋯c_i (=l_{i+1}) and h_i=c_{i+1}⋯c_Lb₃ (=R_{i+1}). By [E, Lemma 4]

(2.1) λ_{g_i} ≍ ρ²ς^i, λ_{h_i} ≍ τρ^{-2}ς^{-i}, |p_{h_i}−q_{g_i}| ≥ c_F (0 ≤ i ≤ L), |p_{c_{i+1}}−q_{g_i}|,|p_{h_{i+1}}−q_{c_{i+1}}| ≥ c_F (0 ≤ i<L).

We fix one such factorisation for every b∈𝓑, and let 𝒯 be the set of the sequences (b₁,c₁,…,c_L,b₃). By [E, (1.2)] |p_b−p_{b₁}| ≤ Cρ² and |q_b−q_{b₃}| ≤ Cρ³, so λ_b=τζ_τ(b;y,x)|p_b−y|²|q_b−x|²=τt|p_{b₁}−y|²|q_{b₃}−x|²(1+O(ρ)). By [E, (1.2)] also |p_{h_i}−q_{g_i}|²=λ_{g_i}λ_{h_i}/λ_b. Hence for the elements of 𝒯 and 0 ≤ i ≤ L

(2.2) |p_{h_i}−q_{g_i}|²=F_i(g_i)G_i(h_i)(1+O(ρ)), F_i(g_i)=λ_{g_i}/(ρ²ς^i), G_i(h_i)=ρ²ς^iλ_{h_i}/(τt|p_{b₁}−y|²|q_{b₃}−x|²),

and all values of F_i and G_i are in [C^{-1},C]. (G_i depends also on b₁ and b₃; these will be fixed.)

*Step 2: a configuration.* Let N₁=⌈C₃ρ^{-2δ}⌉, N₂=⌈C₃ς^{-δ}⌉, N₃=⌈C₃t₃^{-δ}⌉, with C₃ so large that by (T1) the numbers of the b₁, of the c_i (for each i) and of the b₃ which occur in 𝒯 are ≤ N₁,N₂,N₃. We embed these sets into sets 𝖠₀,𝖠₁,…,𝖠_L,𝖠_{L+1} with N₁,N₂,…,N₂,N₃ elements (dummy elements do not occur in 𝒯). Let #𝒯=κ̃N₁N₂^LN₃. As N₁N₂^LN₃ ≤ Cτ^{-δ} and b is determined by its sequence, #𝓑 ≤ Cκ̃τ^{-δ}. We choose b₁∈𝖠₀, b₃∈𝖠_{L+1} and c_i^0,c_i^1∈𝖠_i (1 ≤ i ≤ L) at random, uniformly and independently. *With probability ≥ κ̃^{2^L} all 2^L sequences (b₁,c₁^{ω₁},…,c_L^{ω_L},b₃), ω∈{0,1}^L, are in 𝒯.* Indeed, for functions f ≥ 0 on a product 𝖠×𝖡 of finite probability spaces 𝖤_v𝖤_{c,c′}f(c,v)f(c′,v)=𝖤_v(𝖤_cf(c,v))² ≥ (𝖤f)². We use this for f=1_𝒯 and the variable c₁, then, for fixed c₁^0,c₁^1, for the product of the two functions and the variable c₂, and so on, and Jensen's inequality.
 The probability that for some i the elements c_i^0,c_i^1 are not dummy elements and |p_{c_i^0}−p_{c_i^1}|<ρ^{a₂} or |q_{c_i^0}−q_{c_i^1}|<ρ^{a₂} is ≤ Cρ^{a₂δ} by (T1), as ς ≤ ρ^{a₂}. *We show: for small ρ₀ there is no configuration with all sequences in 𝒯 for which*

(2.3) |p_{c_i^0}−p_{c_i^1}| ≥ ρ^{a₂}, |q_{c_i^0}−q_{c_i^1}| ≥ ρ^{a₂} *for* 1 ≤ i ≤ L.

This gives κ̃^{2^L} ≤ Cρ^{a₂δ}, so κ̃ ≤ Cρ^{κ₁}, and the proposition is proved.

*Step 3: a vector space.* Suppose that there is such a configuration. For 0 ≤ i ≤ L let g_{i,0}=b₁c₁^0⋯c_i^0 and, for 1 ≤ j ≤ i, g_{i,j}=b₁c₁^0⋯c_{j−1}^0c_j^1c_{j+1}^0⋯c_i^0. For 0 ≤ i<L let h_i′=c_{i+1}^1c_{i+2}^0⋯c_L^0b₃. All g_{i,j}h_i′ belong to sequences in 𝒯. Let 𝗐_{i,j}=𝐯(q_{g_{i,j}})/F_i(g_{i,j})∈R^{d+2} and

 𝔪_i=min{|Σ_{j=1}^iσ_j(𝗐_{i,j}−𝗐_{i,0})|: σ∈R^i, max_j|σ_j|=1} (1 ≤ i ≤ L), 𝔪₀=1.

*We show*

(2.4) 𝔪_{i+1} ≥ cρ^{2a+2a₂}𝔪_i−Cρ (0 ≤ i<L).

Since L(2a+2a₂)=5La/2=5/32<1, it follows for small ρ that 𝔪_L>0. So the L=d+3 vectors 𝗐_{L,j}−𝗐_{L,0}∈R^{d+2} are linearly independent. This contradiction completes the proof.

*Proof of (2.4).* Let c=c_{i+1}^0. For j ≤ i we have g_{i+1,j}=g_{i,j}c, so q_{g_{i+1,j}}=c^{-1}(q_{g_{i,j}}), and by [E, (1.2)] λ_{g_{i+1,j}}=λ_{g_{i,j}}λ_c|p_c−q_{g_{i,j}}|^{-2}=λ_{g_{i,j}}|(c^{-1})′(q_{g_{i,j}})|. With the linear map c̃ of [E, (1.3)], for which c̃^{-1}𝐯(x)=|(c^{-1})′(x)|^{-1}𝐯(c^{-1}x), we get

(2.5) 𝗐_{i+1,j}=ς c̃^{-1}𝗐_{i,j} (0 ≤ j ≤ i).

Let u=p_{h_i′} and z=c^{-1}(u). By [E, (1.2)] and (2.1) |u−p_{c_{i+1}^1}| ≤ Cς, |q_{g_{i+1,j}}−q_c| ≤ Cς for j ≤ i, and |q_{g_{i+1,i+1}}−q_{c_{i+1}^1}| ≤ Cς. Since ς=ρ^{4a₂}, (2.3) gives |u−p_c| ≥ ½ρ^{a₂}, hence

 |z−q_c|=λ_c/|u−p_c| ≤ Cρ^{3a₂}, |(c^{-1})′(u)|=λ_c/|u−p_c|² ≤ Cρ^{2a₂} ≤ C.

For j ≤ i, since c̃ preserves 𝔅, (2.5) and (2.2) for g_{i,j}h_i′ give

 𝔅(𝐯(z),𝗐_{i+1,j})=ς|(c^{-1})′(u)|𝔅(c̃^{-1}𝐯(u),c̃^{-1}𝗐_{i,j})=ς|(c^{-1})′(u)||u−q_{g_{i,j}}|²/F_i(g_{i,j})=ς|(c^{-1})′(u)|G_i(h_i′)(1+O(ρ)).

*Up to O(ρ) this does not depend on j ≤ i.* On the other hand 𝔅(𝐯(z),𝗐_{i+1,0})=|z−q_{g_{i+1,0}}|²/F_{i+1}(g_{i+1,0}) ≤ Cρ^{6a₂}, and 𝔅(𝐯(z),𝗐_{i+1,i+1}) ≥ c|z−q_{g_{i+1,i+1}}|² ≥ cρ^{2a₂}, because |z−q_{c_{i+1}^1}| ≥ ρ^{a₂}−Cρ^{3a₂}. Now let S=Σ_{j=1}^{i+1}σ_j(𝗐_{i+1,j}−𝗐_{i+1,0}), max|σ_j|=1, |S|=𝔪_{i+1}. Then C𝔪_{i+1} ≥ |𝔅(𝐯(z),S)| ≥ c|σ_{i+1}|ρ^{2a₂}−Cρ, so

(2.6) |σ_{i+1}| ≤ Cρ^{-2a₂}(𝔪_{i+1}+ρ).

If |σ_{i+1}|=1 (in particular if i=0), (2.4) follows, as 𝔪_i ≤ C. Otherwise max_{j ≤ i}|σ_j|=1, and by (2.5) and ‖c̃‖ ≤ C/ς

 cς²𝔪_i ≤ |ςc̃^{-1}Σ_{j=1}^iσ_j(𝗐_{i,j}−𝗐_{i,0})|=|Σ_{j=1}^iσ_j(𝗐_{i+1,j}−𝗐_{i+1,0})| ≤ 𝔪_{i+1}+C|σ_{i+1}| ≤ Cρ^{-2a₂}(𝔪_{i+1}+ρ).

This is (2.4), since ς²=ρ^{2a}. ∎

**Corollary (replacement of (T5)).** *Let β be as in (1.3), κ₁ the number of Proposition 3 for δ₀=β, and κ=κ₁/2; so κ depends only on d and β. Let ε_b∈(0,1), 0<s ≤ τ ≤ τ₀(Γ,ε_b), M=τ^{-1/4}. For all r∈{s,τ}, a∈S_r and a′∈S_τ*

(2.7) θ_{a,a′}{b∈S_τ: | ‖Z(b;q_a,p_{a′})‖−t | ≤ ρ} ≤ ρ^κ *for all t∈R and ρ∈[M^{-1},M^{-ε_b}].*

*Proof.* If θ_{a,a′}({b})≠0, then |p_b−q_a|,|q_b−p_{a′}| ≥ c by (T1), and θ_{a,a′}({b}) ≤ τ^δ by [U, (Q1)(b)]. We apply Proposition 3 with ρ₁=max(ρ,τ^{1/6}) and the points y=q_a, x=p_{a′}. As ρ ≥ τ^{1/4}, ρ₁ ≤ ρ^{2/3}. So the left side is ≤ Cρ₁^{κ₁} ≤ Cρ^{2κ₁/3} ≤ ρ^κ, if τ₀(Γ,ε_b) is small enough. ∎

In contrast to (T5) there are no exceptional a′.

## 3. Growth of measures that do not concentrate near planes

Notation as in [E, §2]: ϱ∈(0,1), N(E) is the smallest number of balls of radius ϱ that cover E, Q(ν)=Σ_mν(□_m)² over the cubes □_m=m+[0,ϱ)^d, m∈ϱZ^d. An *affine l-plane* is a translate of an l-dimensional linear subspace of R^d (0 ≤ l ≤ d; for l=0 a point).

**Proposition 4.** *Let 1 ≤ p ≤ d be integers, β∈(0,1], κ∈(0,1), ε∈(0,½]. There are k₁∈N and ε₅∈(0,1), depending only on d,p,β,κ,ε, and for every C₀ ≥ 1 there is ϱ₀>0 with the following property for 0<ϱ ≤ ϱ₀. Let θ₁,…,θ_{k₁} be probability measures on {g∈CO(d): C₀^{-1} ≤ ‖g‖ ≤ C₀} and ν₀ a probability measure on B(0,C₀) with*

(3.1) θ_j{g: |‖g‖−t| ≤ ρ} ≤ ϱ^{-ε₅}ρ^κ, ν₀(E^{(r)}) ≤ ϱ^{-ε₅}r^β *for t∈R, ρ,r∈[ϱ,1] and all affine (p−1)-planes E.*

*Let ν_j be the law of gξ−g′ξ′, where ξ,ξ′,g,g′ are independent, ξ,ξ′ with law ν_{j−1}, g,g′ with law θ_j.*
 (a) *Q(ν_j) ≤ ϱ^{p−ε} for some j∈{0,…,k₁}.*
 (b) *If p<d and ν₀(E^{(ϱ^{1−ε})})<ϱ^ε for every affine p-plane E, then Q(ν_j) ≤ ϱ^{p+ε/8} for some j∈{0,…,k₁}.*

This is [E, Proposition 1] with one change: there the hypothesis on ν₀ was ν₀(B(ξ,r)) ≤ ϱ^{-ε₅}r^{p−1+η}, which implies (3.1) with β=η up to a constant factor (so with any larger ε₅, if ϱ is small).

*Proof.* The proof of [E, Proposition 1] uses the hypothesis on ν₀ at three places only. We put ε₅=min(ε₄,c₆β/2) (β in the place of η) and change them as follows; everything else remains as it is.
 1. *After (2.4) there:* "By induction ν and ν′ are supported in a ball of radius C and ν(E^{(r)}),ν′(E^{(r)}) ≤ Cϱ^{-ε₅}r^β for all affine (p−1)-planes E and r∈[ϱ,1]." Indeed, for fixed g,g′,ξ′ the condition gξ−g′ξ′∈E^{(r)} means that ξ lies in the C₀r-neighbourhood of the affine (p−1)-plane g^{-1}(E+g′ξ′); so ν_i(E^{(r)}) ≤ sup_{E₁}ν_{i−1}(E₁^{(C₀r)}).
 2. *Last line of Step 1 there, and its use in Step 2:* N(𝖠′∩E^{(r)}) ⪅ ϱ^{-ε₅}r^βN(𝖠′) for all affine (p−1)-planes E and ϱ ≤ r ≤ 1. Indeed the cubes □_m, m∈A′, that meet E^{(r)} lie in E^{(Cr)} and have ν′-mass ⪆ q, so their number is ⪅ q^{-1}ν′(E^{(Cr)}). The set 𝖠=g₀^{-1}𝖠′ inherits this bound.
 3. *Step 4 there, choice of independent directions:* let W ⊂ R^d be a subspace with dim W ≤ p−1. For fixed b′ the points a′∈𝖠_ϱ with dist(a′−b′,W) ≤ ϱ^{c₆} lie in E^{(ϱ^{c₆})} for an affine (p−1)-plane E ⊃ b′+W. So their number is ⪅ ϱ^{c₆β−ε₅}N₁ ≤ ϱ^{c₆β/2}N₁, and the conclusion is the same as there.
 In [E] it was assumed that p<d. This is used only in the statement (b), where affine p-planes occur; Steps 1–4, which give (a), are correct for p=d, too. (The case p=d of this proposition and the case d=1 of Proposition 5 are not needed for Theorem C, because for d=1 the theorem is quoted.) ∎

## 4. Proof of Theorem C for odd d ≥ 3

Let d=2p−1. For independent random X₁,…,X_k∈CO(d) and probability measures ν,P on B(0,C₀) let 𝒥(ν;X₁,…,X_k;P)=∫∫|E e^{iM⟨ξ,X₁⋯X_ku⟩}|dν(ξ)dP(u), as in [E, §3]. The following facts from [E, §3] and their proofs do not depend on the parity of d: Lemma 1 (Cauchy–Schwarz), (3.3), (3.4), and the first part of Lemma 2 in the form

(4.1) *if |Hu| ≥ ρ₀|u| for all u, ‖H‖ ≤ C₀, ϱ=1/M ≤ ρ₀ ≤ 1, then |∫∫e^{iM⟨ζ,Hu⟩}dν(ζ)dP(u)| ≤ C(ϱρ₀)^{-d/2}Q(ν)^{1/2}Q(P)^{1/2}.*

As in [E], after (3.2), these statements are applied with C₀ replaced by a larger constant that depends only on C₀ and k. This changes only the lower bounds for M.

**Proposition 5.** *Let d=2p−1 ≥ 1, β∈(0,1], κ∈(0,1). There are k∈N and ε₅,ε₆∈(0,1), depending only on d,β,κ, and for every C₀ ≥ 1 there is M₀ with the following property for M ≥ M₀. Let X₁,…,X_k∈CO(d) be independent, C₀^{-1} ≤ ‖X_j‖ ≤ C₀, and let ν,P be probability measures on B(0,C₀) with*

(4.2) P(|‖X_j‖−t| ≤ ρ) ≤ M^{ε₅}ρ^κ, ν(E^{(r)}) ≤ M^{ε₅}r^β, P(E^{(r)}) ≤ M^{ε₅}r^β

*for t∈R, ρ,r∈[M^{-1},1] and all affine (p−1)-planes E. Then 𝒥(ν;X₁,…,X_k;P) ≤ M^{-ε₆}.*

*Proof.* Let k₁ and ε₅^{(1)} be the numbers of Proposition 4 for ε=1/8, k=2k₁+1, ε₅=min(ε₅^{(1)},κ/(8d)), and ϱ=1/M. Let ν_j be the measures of Proposition 4 for ν and the laws of X₁^T,X₂^T,…, and P_j those for P and the laws of X_k,X_{k−1},…. There are j,j′ ≤ k₁ with Q(ν_j),Q(P_{j′}) ≤ ϱ^{p−1/8}. By [E, Lemma 1], applied j times to ν and j′ times to P,

 𝒥(ν;X₁,…,X_k;P) ≤ 𝒥(ν_j;X_{j+1},…,X_{k−j′};P_{j′})^{2^{-j−j′}}.

Let X=X_{j+1}⋯X_{k−j′} (at least one factor), X′ an independent copy, and ρ₀=ϱ^{1/(4d)}. If |‖X‖−‖X′‖| ≥ ρ₀, then |(X−X′)u| ≥ ρ₀|u|, and by (4.1) the integral with H=X−X′ is

 ≤ C(ϱρ₀)^{-d/2}ϱ^{p−1/8}=Cϱ^{-(2p−1)/2+p−1/8−1/8}=Cϱ^{1/4}.

By [E, (3.3)] the opposite event has probability ≤ CM^{ε₅}ρ₀^κ ≤ Cϱ^{κ/(4d)−κ/(8d)}=Cϱ^{κ/(8d)}. So by [E, (3.4)] 𝒥(ν_j;…;P_{j′})² ≤ Cϱ^{κ/(8d)}, and the assertion follows with ε₆=2^{-2k₁−5}κ/d for large M. ∎

(In [U, Proposition 5.1] the growth was used for ν only; for P the bound P(B(x,r)) ≤ Cr^{p−1+η} was used. Here growth is used on both sides.)

**Proof of Theorem C for odd d ≥ 3.** We follow the proof of Theorem U in [U, §5]. Let β be as in §1, κ the number of the Corollary in §2, and k,ε₅,ε₆ the numbers of Proposition 5 for d,β,κ; ε_b=ε₂=ε₅/4. By [E, (T2)] it suffices to prove ‖B‖ ≤ CT^{-ε} with ε=ε(d,β)>0 for all large T and |v₁|,|v₂| ≤ T^{-1/2}. The numbers s=T^{-2/3}, τ=T^{-1/(6k+3/4)}, M=τ^{-1/4}, the reduction to [U, (5.6)] for every a₀∈S_s and the estimate [U, (5.7)] do not change; they do not use the lower bound for δ.
 *Good tuples.* We call A=(a₀,a₁,…,a_k) good if |θ_j| ≥ M^{-ε₂} for all j. By (2.7) every pair (a_{j−1},a_j) has the property [U, (2.4)] with κ in the place of κ₁. So the A that are not good contribute ≤ Cs^{2δ}M^{-2ε₂}, as in [U].
 *The good A.* Let ν₀,P₀,X_j be as in [U, §5]: X_j=O_{a_{j−1}}Z_j(b_j), where b_j has the law θ_j/|θ_j|; ν₀ is the image of 1_𝒳μ₁⊗μ₁ under (x,x′)↦ξ=M^{-1}σ_A𝖽(x,x′), 𝖽(x,x′)=T(J(x′−v₂−v₀)−J(x−v₂−v₀)); P₀ is the image of τ^{-2δ}w_{a_k}(z)w_{a_k}(z′)dμ(z)dμ(z′) under u=O_{a_k}(J(z−q_{a_k})−J(z′−q_{a_k})). Their total masses are ≤ C. As in [U] we get from (2.7) and |θ_j| ≥ M^{-ε₂} that P(|‖X_j‖−t| ≤ ρ) ≤ M^{ε₂+ε_bκ}ρ^κ ≤ M^{ε₅/2}ρ^κ for ρ∈[M^{-1},1]. We claim that

(4.3) ν₀(E^{(r)}),P₀(E^{(r)}) ≤ Cr^β *for all affine (p−1)-planes E and r∈[M^{-1},1].*

 For ν₀ fix x′. As M^{-1}σ_AT ≍ 1, the condition ξ∈E^{(r)} means that J(x−v₂−v₀) lies in the Cr-neighbourhood of an affine (p−1)-plane E₁. Write x=x₁+v₁, x₁∈Λ. As |x−v₂−v₀|∈[c,C] and |v₁−v₂| ≤ 2T^{-1/2} ≤ CM^{-1} (note that M ≤ T^{1/27}), J(x₁−v₀) lies in E₁^{(Cr)}, and |x₁−v₀|∈[c/2,2C]. By Lemma 2 with x₀=v₀ the μ-measure of these x₁ is ≤ Cr^β. For P₀ fix z′. Then u∈E^{(r)} means that J(z−q_{a_k}) lies in the r-neighbourhood of an affine (p−1)-plane; here w_{a_k}(z)≠0, so |z−q_{a_k}| ≥ c, and τ^{-δ}w_{a_k} ≤ C. Lemma 2 with x₀=q_{a_k} gives the claim.
 *Normalisation.* Let C₀ be large, and add to ν₀ and to P₀ multiples of the normalised Lebesgue measure of B(0,1) such that both total masses become C₀; then divide by C₀. Since Lebesgue measure gives mass ≤ Cr ≤ Cr^β to E^{(r)}, (4.2) holds for the resulting probability measures if M is large, and ∫∫|E e^{iM⟨ξ,X₁⋯X_ku⟩}|dν₀dP₀ ≤ C₀²𝒥 for them.
 So Proposition 5 gives ∫∫|E e^{iM⟨ξ,X₁⋯X_ku⟩}|dν₀dP₀ ≤ CM^{-ε₆}, and the proof is finished as in [U]: ∫∫_𝒳|S_A|²dμ₁dμ₁ ≤ C(s^δτ^{kδ})²(M^{-ε₆}+τ^{3/4}) for the good A, there are ≤ Cτ^{-kδ} of them for given a₀, and [U, (5.6)] follows. As M is a power of T whose exponent depends only on d and β, this proves e(Γ) ≥ ε(d,β). ∎

## 5. Proof of Theorem C for even d ≥ 4

Let d=2p, p ≥ 2, and β as in §1. We go through [E, §§3–5] and list every place where the lower bound δ ≥ p−1+η or the hypothesis [E, (3.2)] on ball masses is used, and what replaces it. In all constants of [E, §§3–5] the number η is replaced by β. (3.2) is replaced by

(5.1) ν(E^{(r)}) ≤ M^{ε₅}r^β, P(E^{(r)}) ≤ M^{ε₅}r^β *for all affine (p−1)-planes E and r∈[M^{-1},1].*

**5.1 The multilinear estimate** ([E, §3]).

*Lemmas 1 and 2, (3.3), (3.4), Proposition 3.* These do not use (3.2). (The hypotheses of Proposition 3 are (3.1), the supports in V^{(w)}, W^{(w)}, and Q(ν),Q(P) ≤ ϱ^{p−1/4}.)

*Proposition 2 (no heavy plane)* holds with (5.1) in the place of (3.2). In the proof (3.2) is used only as hypothesis of [E, Proposition 1]; use Proposition 4 above.

*Proposition 4* holds with (5.1) in the place of (3.2): *there are k₁,ω₀ depending only on d,β,κ, and for ω∈(0,ω₀] numbers k,ε₅,ε₆ depending only on d,β,κ,ω, such that 𝒥(ν₀;X₁,…,X_k;P₀) ≤ M^{-ε₆}+(M^{4ω}π)^{β′}, β′=4^{-(k₁+1)}*, with π as there. (β′ is called β in [E].) The changes in the proof:
 1. *Constants.* The same formulas with β for η; in particular ε₂=min(ε″,aβ)/8, ε′=min(ω,a,ε₅^{(1)}/4,ε₅^{(2)}/4,aβ/8), ε₅=¼min(ε₅^{(1)},ε₅^{(2)},ε₅^{(3)},ω₀,aβ/2).
 2. *Step 0.* The normalised restriction of ν₀ to R (if ν₀(R)>ϱ^{ε₇}) gives mass ≤ M^{ε₅+ε₇}r^β to E^{(r)}, E an affine (p−1)-plane, and ε₅+ε₇ ≤ ε₅^{(3)}; so Proposition 2 applies as before. The measures ν_i⁰,P_{i′}⁰ give mass ≤ M^{ε′+ε₅}r^β to E^{(r)}, because this holds for the normalised restrictions ν_i,P_{i′} and is inherited by convolutions.
 3. *Step 1, condition (3.8).* It now reads: supp ν ⊂ V^{(w_j)}∩B(0,C), ν(E^{(r)}) ≤ CM^{ε′+ε₅}r^β for all affine (p−1)-planes E and ϱ ≤ r ≤ 1. The children (V_c,ν^{(c)}) inherit it, as in item 1 of the proof of Proposition 4 above. "Every vertex of level k₁ is a leaf" follows from Proposition 4(a) with ε=1/4. So every branch ends at a level ≤ k₁, either in a leaf or in a vertex without classes; in the second case the sum in (3.9) is empty.
 4. *Step 1, recursion, the contribution of ∗.* There it is shown that, if x is a value of X with d(x^TV,V′)>ϑ_{j+1}, all ξ∈V^{(w_j)} with x^Tξ∈E^{(w_j)} (E a translate of V′, dim V′=p) lie in the Cϱ^{a/2}-neighbourhood of one affine (p−1)-plane. By the new (3.8) their ν-measure is ≤ CM^{ε′+ε₅}ϱ^{aβ/2} ≤ Cϱ^{aβ/4}, since ε′+ε₅ ≤ aβ/8+aβ/8. The rest is unchanged; ν^♭ gives mass ≤ CM^{ε′+ε₅}r^β ≤ M^{ε₅^{(2)}}r^β to E^{(r)}.
 5. Steps 2 and 3 do not use (3.2) in any other way.

**5.2 Counting group elements** ([E, §4]). *[E, Proposition 5] holds with c₂=β/20000.* The lower bound for δ is used there as follows.
 1. *Lemma 3* (#{γ: λ_γ ≍ t, dist(𝐯(p_γ),S₁) ≤ ϵ} ≤ Cϵ^{η/8}t^{-δ} for dim S₁ ≤ p+1): its proof uses (T4). By (1.2) it holds with ϵ^β, hence with ϵ^{β/8}. So Lemma 3 and its consequence (4.2) hold with β in the place of η.
 2. *4.2(a)*: if one of the functionals 𝔅(𝐯(p_g),·)|\_L, 𝔅(𝐯(q_g),·)|_{L′} has norm <ρ^{1/2}, then #𝒢 ≤ Cρ^{δ/4}r^{-δ}. There δ ≥ 1 was used. By (1.3) δ/4 ≥ β/4>c₂, which is enough.
 3. *Lemma 5(ii)*: the pairs (l₁,l₂) with |q_{l₁}−q_{l₂}| ≤ ρ^{c₅}, c₅=1/72, contribute ≤ Cρ^{c₅δ}t^{-2δ}t′^{-δ}. There c₅δ ≥ c₅ was used. By (1.3) c₅δ ≥ β/72>2c₂, which is enough.
 4. *All other places* (Lemma 5(i), Case 1 of Lemma 5(ii) with a subspace of dimension ≤ 3 ≤ p+1, Lemmas 6 and 7) use only Lemma 3 and (4.2), and numerical relations between c₂ and η which are now relations between c₂ and β. The hypothesis p ≥ 2 is used there, not a bound for δ.

**5.3 The end of the proof** ([E, §5]).
 1. *5.1 there:* κ is now the number of the Corollary in §2 (it depends only on d and β); k₁,ω₀,k,ε₅,ε₆ are the numbers of the new Proposition 4; the number 4^{-(k₁+1)}, which is called β in [E, §5], is called β′ here, as in 5.1; c₂=β/20000, ω=min(ω₀,c₂/1000), ε_b=ε_g=min(ε₅/4,ω/(k+2)).
 2. *5.2 there, the A that are not good.* By (2.7) every pair (a_{j−1},a_j) has the property of (T5) with κ. So the tuples counted there with [U, Proposition 2.3] do not occur, and A is good if |θ_j|,|ν_A|,|P_A| ≥ M^{-ε_g} for all j. The other contributions are as there.
 3. *5.2 there, the good A.* (3.1) follows from (2.7) as before. (3.2) is replaced by (5.1): by the proof of (4.3) above, which does not depend on the parity of d, ν_A(E^{(r)}),P_A(E^{(r)}) ≤ Cr^β for r∈[M^{-1},1] and affine (p−1)-planes E. So (5.1) holds for ν̂_A,P̂_A, because CM^{ε_g}r^β ≤ M^{ε₅}r^β.
 4. *(5.6) there* (#ℒ ≤ CM^{2ω} for a maximal set ℒ of M^{-7/24}-separated heavy subspaces L∈Gr(p+2,d+2)): (T4) is used for the subspaces of dimension p+1 given by (L2). By (1.2) the bound μ(A_L∩A_{L₁}) ≤ CM^{-β/192} holds, and 4ω<β/192.
 5. *(5.7), (5.8), 5.4 there* do not use a bound for δ, except through Proposition 5 and (5.6), see item 4.

So for large T, |v₁|,|v₂| ≤ T^{-1/2}, ‖B‖ ≤ CT^{-ε} with ε>0 depending only on d and β, and by [E, (T2)] e(Γ) ≥ ε. ∎

**End of the proof of Theorem C.** For d ≥ 3 the bound for e(Γ) is proved in §§4, 5, since β=α₀/9 depends only on α₀. For d ≤ 2 we have m=0, and δ=α_0(Γ) ≥ α₀. For d=1 see the case d=1 in the proof of [E, Corollary 1], where a lower bound for e(Γ) is given that increases with δ. (For d=1 and α₀=1 there is nothing to prove, because δ_Γ<1.) For d=2 pass to the subgroup of orientation preserving elements (it has the same limit set and exponent) and use P402, Theorem 6(a), with δ₀=min(α₀,1/2). Finally let Γ be torsion-free, δ_Γ ≤ d/2 and α_m(Γ) ≥ α₀. As δ_Γ<d, Λ_Γ≠S^d, and Γ is conjugate to a normalised group. By the theorem of Dyatlov and Zahl (arXiv:1504.06589v3, Theorem 3; see [U, (Q8)]) i(Γ) ≥ e(Γ) ≥ ε(d,α₀). ∎

## 6. Proofs of Corollary 2 and Proposition S

**Corollary 2.** It is enough to consider a value n₀ that p_n takes for infinitely many n, and only these n; m′=⌊(n₀−1)/2⌋. By [U, (Q8)] e(Γ_n) ≤ i(Γ_n)→0. By [U, (7.1)] e(Γ_n)=β_{S_n}^*(Λ_{Γ_n})−(n₀/2−δ_{Γ_n}). If Λ_{Γ_n}=S_n, then e(Γ_n) ≥ n₀/2 by [U, Corollary 2(i)], which is possible only for finitely many n. ([U, Corollary 2] is stated for d ≥ 3. For d ≤ 2 the two facts that are used here, (7.1) and e(Γ) ≥ δ_Γ−p/2 for Λ_Γ in a round p-sphere, follow directly from [U, Theorem G and Lemma 6.2], which hold for all d.) For the other n, by [U, Lemma 7.1], the restriction Γ_n′ of Γ_n to the hyperbolic subspace with boundary S_n is a non-elementary convex cocompact subgroup of Isom(H^{n₀+1}) with limit set Λ_{Γ_n}≠S_n and exponent δ_{Γ_n}. After a normalisation we get e(Γ_n′)=e(Γ_n)→0, and by Theorem C in dimension n₀, α_{m′}(Γ_n′)→0. It remains to compare α_{m′}(Γ_n′), which is defined with round m′-spheres in S_n, and α_{m′}(Γ_n). Since α_{m′} is invariant under conjugation, we may assume that S_n is the intersection of S^d with a linear subspace of R^{d+1}. Then the Patterson–Sullivan measures of Γ_n and Γ_n′ with respect to the centre of the ball are the same, and every round m′-sphere in S_n is one in S^d; so α_{m′}(Γ_n) ≤ α_{m′}(Γ_n′)→0. The last statement of the corollary is the definition of α_{m′}: if α_{m′}(Γ_n)<η, then for every C there are Σ and w with μ(Σ^{(w)})>Cw^η, and w→0 as C→∞. ∎

**Proposition S.** By ALLDIM, Theorem D(b), there is a normalised Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ such that no exponent larger than d/2−δ+ε₁ is admissible in the FUP for Λ_Γ; so e(Γ) ≤ ε₁. By (0.2) α_{m−1}(Γ) ≥ δ−(m−1)>0. If Theorem C were true with α_{m−1} in the place of α_m, then e(Γ) ≥ ε(d,min(1,δ−m+1)) for all these Γ, a contradiction for small ε₁. ∎

## 7. Remarks

**What is settled.** For the fractal uncertainty principle of limit sets of convex cocompact groups in H^{d+1}, d ≥ 3, the gain over d/2−δ is bounded below by a positive function of d and of the exponent α_m(Γ) of non-concentration near round spheres of dimension m=⌊(d−1)/2⌋, and an exponent for spheres of smaller dimension is not sufficient. For the improvement of the essential spectral gap the first statement holds, too.

**What is not settled.** (1) Whether for d ≥ 5 and 0<δ ≤ ⌊(d−1)/2⌋ the improvement of the *gap* can be bounded below by a function of δ and d alone. By Theorem C this is a question on groups for which α_m(Γ) is small, that is, for which a large part of the limit set (at some small scale) is close to a round m-sphere. For d=3 and d=4 the answer is yes ([D3, Theorem V]; `NOTE-GAP-DIMENSION-FOUR.md`, Theorem A, proved later). For d ≥ 5 and ⌊(d−2)/3⌋<δ ≤ ⌊(d−1)/2⌋ the answer is yes, too; this was proved later, for δ>⌊(d−3)/2⌋ in `NOTE-GAP-ODD-DIMENSIONS.md` for odd d and in `NOTE-GAP-EVEN-DIMENSIONS.md` for even d, and for all these exponents, on 31 December 2026, in `NOTE-GAP-ABOVE-OBSTRUCTION.md`. So the question remains open for d ≥ 5 and δ ≤ ⌊(d−2)/3⌋. (2) A small α_m(Γ) does not imply that e(Γ) is small: if Λ_Γ is contained in a round circle, then α_m(Γ)=0 for d ≥ 3, but e(Γ) is bounded below by a function of δ_Γ ([U, Corollary 2(ii)]). The examples with small e(Γ) in ALLDIM have parts near *two* linked m-spheres. (3) The function ε(d,α₀) is not explicit.

**What the proof depends on.** Theorem C uses ALLDIM, [U] and [E]. In particular it depends on the correctness of [U, §§3–5] and [E, §§2–5] at all places which are not changed here. Lemmas 1, 2 and Proposition 3 are complete in this text, up to the facts quoted from [E, §1] and [E, Lemma 4]. Corollary 1 uses ALLDIM, Lemma S(i). The Corollary in §2 uses [U, (Q1)(b)]. Proposition 5 uses Proposition 4, hence the proof of [E, Proposition 1] and [U, Proposition 3.1], and [E, Lemmas 1, 2, (3.3), (3.4)]. For d ≤ 2 Theorem C is quoted from Bourgain–Dyatlov and P402, and the step from e(Γ) to i(Γ) is the theorem of Dyatlov and Zahl.

**What is new, and what is due to others.** New, as far as we know: Theorem C for d ≥ 3 (in the cases which are not contained in ALLDIM, [U], [E] and [D3], see §0; for d=3 only the bound for e(Γ), because the statement on i(Γ) is contained in [D3, Theorem V]), the optimality of the dimension ⌊(d−1)/2⌋ (Proposition S, a direct consequence of the examples in ALLDIM), and Proposition 3 for d ≥ 4 (for d=3 it is [D3, Proposition 6]; for d=1 and d=2 comparable statements are in Bourgain–Dyatlov, arXiv:1704.02909v2, and in P402). The scheme of proof, the sum-product theorem, the growth argument and the relation between uncertainty principle and gap are due to the authors named in [E, §8]. Among them Baker–Khalil–Sahlsten, arXiv:2407.16699v3, use non-concentration near affine hyperplanes, and Khalil, arXiv:2305.00527v3 (28 December 2024), Remark 1.3, non-concentration near proper generalised sub-spheres, with constants that enter the result. This remark is the earlier statement that is closest to the title of this text: the exponent of mixing "depends only on non-concentration parameters of Patterson-Sullivan (PS) measures near proper generalized sub-spheres of the boundary at infinity" (see Definition 11.1 and Corollary 12.3 there). It does not contain Theorem C: the parameters there are three functions and not one exponent, and the hypothesis is on all proper sub-spheres, so in effect on those of dimension d−1. For j=d−1 the first statement of Corollary 1 follows from a theorem of Stratmann and Urbański (Math. Proc. Cambridge Philos. Soc. 140 (2006), 297–304), quoted here from Das–Fishman–Simmons–Urbański, arXiv:1508.05592v3, Theorem 1.11. Peng–Wu, doi:10.5281/zenodo.25736469, v1.0.1 (29 December 2026), prove a gap for every non-elementary convex cocompact manifold of dimension ≥ 3 with Λ_Γ≠S^d, with an explicit improvement that depends on the regularity constant and on the directional spread of the limit set in the smallest round sphere that contains it. The coding and the matrices Z(b;y,x) are those of ALLDIM.

**Checks.** The program `checks/spheres-of-half-dimension/class_check.py` tests in floating-point arithmetic, for d=4,5,6 and random products of Möbius maps, the identities behind Proposition 3: λ_{gh}=λ_gλ_h|p_h−q_g|^{-2}, the relation (2.5), and the first two equalities in the formula for 𝔅(𝐯(z),𝗐_{i+1,j}). This is no part of the proof.

**Search** (30 December 2026). arXiv listings, newest first, for "fractal uncertainty principle", "convex cocompact" with "spectral gap", "convex cocompact" with "resonances", "limit set" with "uncertainty principle", and "Patterson-Sullivan" with "spheres", in addition to the searches described in [U, §9] and [E, §8]. One paper found there is not mentioned in [U], [E] (but in P402, §11): Badalucco–Franchi, arXiv:2612.35433v1 (an elementary proof of Cohen's theorem in R^d); only the abstract was read. Jin–Zhang–Zhang, arXiv:2601.19663v1 (explicit exponents in Cohen's theorem in terms of porosity, and a gap for quasi-Fuchsian groups), is quoted in [U, §9]; the exponents there depend on porosity constants. No statement about a gain that depends only on an exponent of non-concentration near spheres of intermediate dimension was found. One of the auditors searched again on the same day and found no such statement either (`AUDIT-A-SPHERES-OF-HALF-DIMENSION.md`, Section 7).
