*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build): the family of the maximal round spheres, the points that are not spherical at many scales, and the deduction of the spectral gap. The audits `AUDIT-2-ALL-DIMENSIONS.md` (Sections 0, 1, 5, 6) and `AUDIT-3-ALL-DIMENSIONS.md` (Sections 2 to 4) are about this text (sha256 of the original file: ad3c82ec239fb999a646ee9ff48780e0a7e6aea6e4e7f33cd3235113882da182; only the line under the title, names of files and the credits are changed here). Their corrections are not carried out in this note; in particular Proposition 1.1 is contained in a theorem of Lee and Oh. The paper `papers/p399-essential-gap-convex-cocompact-hyperbolic-manifolds.pdf` contains the complete proof with all corrections. The proof is unrefereed and has not been checked by a human.*

# An essential spectral gap for every convex cocompact hyperbolic manifold of infinite volume

30 December 2026. The uncertainty principle for points that are spherical at almost all scales (Theorem I^d) is quoted from `NOTE-ALL-DIMENSIONS-1.md` and used as a black box, see (QE).

## 0. Statement

**Theorem A.** *Let d ≥ 2 and let Γ be a convex cocompact discrete group of isometries of H^{d+1} whose limit set Λ is not the whole sphere S^d. Then Λ satisfies the fractal uncertainty principle of Dyatlov–Zahl [DZ, Def. 1.1] with some exponent β=β(Γ)>0.*

**Theorem B.** *Let d ≥ 2 and let M=Γ\H^{d+1} be a convex cocompact hyperbolic manifold of infinite volume. There is β>0 such that the resolvent R(λ)=(−Δ−d²/4−λ²)^{-1} of M (continued meromorphically) has only finitely many poles in {Im λ>−β}; moreover, for χ∈C_c^∞(M) and ε>0, ‖χR(λ)χ‖\_{L²→L²} ≤ C_{χ,ε}|λ|^{−1−2min(0,Im λ)+ε} if −β ≤ Im λ ≤ 1 and |λ| ≥ C₀(ε).*

No assumption is made on Zariski density, on the dimension δ of Λ or on round spheres contained in Λ. β depends on Γ and is not computed. (For d=1 both theorems are due to Bourgain and Dyatlov.)

*Range of δ.* The standard (Patterson–Sullivan) gap is max(0,d/2−δ), see the introduction of [DZ]. For δ<d/2 the existence of *some* gap β>0 is the classical Patterson–Sullivan gap, and we do not claim that our β is larger than d/2−δ. For d/2 ≤ δ<d the standard gap is zero and Theorem B is an improvement of it. The proof does not distinguish these cases and uses nothing about δ except δ<d, i.e. Λ≠S^d. For d=2 the theorems are the content of `NOTE-3-MANIFOLDS.md`. If Λ contains no round circle, Theorem B is due to Zhongkai Tao (arXiv:2403.19550v2, appendix, Theorem A.1), as a consequence of A. Cohen's uncertainty principle; he states the case where Λ contains a round circle as an open problem.

**Plan of the proof.** 1. The round spheres in Λ that matter form a locally finite family 𝒮 (Proposition 1.1; Ratner's theorem). 2. A point x∈Λ and a scale s are called non-spherical if no S∈𝒮 of radius ≥s has distance <κs from x. *Theorem II^d* (Proposition 4.3): if at a positive proportion of the scales the points of one of the two sets are non-spherical, there is a gain h^β. The proof uses the method of Badalucco–Franchi with multipliers adapted to the point (§§2,3) and a lemma on holes on segments (Lemma 1.5). 3. The remaining points are spherical at almost all scales; Theorem I^d applies (§5).

**What is used from others.** (QA) Dyatlov–Zahl: uncertainty principle ⇒ gap, for H^{d+1} with every d ≥ 1. (QB) Kovrijkine's form of the Logvinenko–Sereda theorem on the line. (QC) Standard facts on convex cocompact groups. (QD) Ratner's measure classification for discrete subgroups (no lattice assumption); it is used only for Proposition 1.1. (QE) Theorem I^d of `NOTE-ALL-DIMENSIONS-1.md`. The exact statements are given below. The method of §§2,3 is that of Badalucco–Franchi [BF]; their lemma on Chebyshev amplifiers is reproduced with proof. Everything else is proved here.

**Conventions.** C ≥ 1, c∈(0,1] denote constants depending on d and Γ (normalised as in §1.2) and, where indicated in §4, on the cut-off χ; they change from line to line. Constants with an index are fixed. Other dependences are stated. û(ξ)=∫u(x)e^{-2πi⟨x,ξ⟩}dx, m(D)u=(mû)^∨. For F⊂R^d: F^{(r)}={dist(·,F)<r}, F(r)={dist(·,F) ≤ r}. S_{z,ϱ}(w)=(w−z)/ϱ, o₁=(0,1)∈H^{d+1}=R^d×(0,∞). B(y,r) are open balls.

*Spheres.* A *sphere* is a round sphere S⊂R^d of dimension p, 1 ≤ p ≤ d−1, with radius ρ_S∈(0,∞), or an affine p-plane together with ∞, and then ρ_S:=∞. Let 𝒩_S be the set of all functions g(ξ)=e_2|ξ|²+2⟨b,ξ⟩+e_0 (e_2,e_0∈R, b∈R^d) with |b|²−e_2e_0=1 that vanish on S. For such g, |½∇g|²=|e_2ξ+b|²=1+e_2g. Put g_S(ξ):=max_{g∈𝒩_S}|g(ξ)|. Then

(0.1) dist(ξ,S) ≤ g_S(ξ) ≤ dist(ξ,S)(2+dist(ξ,S)/ρ_S), *and* |e_2| ≤ 1/ρ_S *for* g∈𝒩_S;

(0.2) *if ρ_S<∞, there are z_S∈R^d and a function g_1(ξ)=(|ξ−z_S|²−ρ_S²)/ρ_S such that g_S² ≥ g_1², and the restriction of g_S² to a line is a polynomial of degree 4.*

*Proof.* Let D=dist(ξ,S)=|ξ−s|, s∈S. If ρ_S=∞, then 𝒩_S consists of the functions 2⟨ξ−s₀,ν⟩, s₀∈S, ν a unit vector normal to S, and g_S=2D. Let ρ=ρ_S<∞, z_S the centre of S, P the (p+1)-plane that contains S, and ξ−z_S=ξ_P+ξ_N the decomposition into the components parallel and orthogonal to P. A function g=e_2|ξ|²+2⟨b,ξ⟩+e_0 vanishes on S iff g=e(|ξ−z_S|²−ρ²)+2⟨b′,ξ−z_S⟩ with b′⊥P; then |b|²−e_2e_0=|b′|²+e²ρ² (this form is invariant under translations). So 𝒩_S={cos φ·g_1+2 sin φ⟨ξ−z_S,ν⟩: ν ⊥ P, |ν|=1}, hence |e_2| ≤ 1/ρ and g_S²=g_1²+4|ξ_N|². This proves (0.2). Moreover |∇g(s)|=2, so |g(ξ)|=|⟨∇g(s),ξ−s⟩+e_2D²| ≤ 2D+D²/ρ. For the lower bound put x=|ξ_P|−ρ, so D²=|ξ_N|²+x² and g_1=2x+D²/ρ. If x ≥ 0, then g_S² ≥ 4D². If x=−y, 0<y ≤ ρ, then g_S²=4|ξ_N|²+4y²−4yD²/ρ+D⁴/ρ²=4D²(1−y/ρ+D²/(4ρ²)) ≥ 4D²(1−y/(2ρ))² ≥ D², since D ≥ y. ∎

*Remez' inequality.* If f is a real polynomial of degree ≤k, J a bounded interval and F⊂J measurable with |F|>0, then sup_J|f| ≤ (4|J|/|F|)^k sup_F|f|.

**Quoted results.**

(QA) *Fractal uncertainty principle ⇒ gap.* [DZ] S. Dyatlov, J. Zahl, arXiv:1504.06589v3 (11 May 2016), Definition 1.1 and Theorem 3; they consider M=Γ\H^n for every n ≥ 2, Γ⊂PSO(1,n) convex cocompact (§4 there); here n=d+1. *Definition 1.1:* for χ₀∈C_c^∞({(y,y′)∈S^{n−1}×S^{n−1}: y≠y′}) let 𝓑_{χ₀}(h)v(y)=(2πh)^{(1−n)/2}∫_{S^{n−1}}|y−y′|^{2i/h}χ₀(y,y′)v(y′)dy′, |y−y′| the distance in R^n. Λ satisfies the uncertainty principle with exponent β>0 if for each ε>0 there is ρ∈(0,1) such that for all C₁ ≥ 1 and all χ₀: ‖1_{Λ(C₁h^ρ)}𝓑_{χ₀}(h)1_{Λ(C₁h^ρ)}‖_{L²→L²} ≤ Ch^{β−ε}, 0<h<1, with C depending on C₁,χ₀. *Theorem 3:* if this holds, then R(λ) has finitely many poles in {Im λ>−β+ε} for each ε>0, and the resolvent estimate in Theorem B holds for Im λ∈[−β+ε,1]. (Zh. Tao uses the same theorem in every dimension, loc. cit., Corollary A.5.)

(QB) *Kovrijkine's theorem*, as stated in [BF] V. Badalucco, L. Franchi, arXiv:2612.35433v1, Section 3 (label thm:thick; sketch of proof in their appendix): *there is an absolute C_K ≥ 1 such that, if 𝒯⊂R is measurable with |𝒯∩I| ≥ γℓ for every interval I of length ℓ, γ∈(0,1], and q∈L²(R) has q̂ supported in an interval of length λ, then ‖q‖\_{L²(𝒯)} ≥ (γ/C_K)^{C_K(ℓλ+1)}‖q‖_{L²(R)}.*

(QC) *Convex cocompact groups.* Γ is discrete and acts cocompactly on hull(Λ)⊂H^{d+1}, and Λ is not a single point. *Consequences:* Γ contains no parabolic elements, the translation lengths of its loxodromic elements are ≥ε_Γ>0, and, if Γ is non-elementary, Λ is nowhere dense or equal to S^d. [Let 𝒟₀ be compact with Γ𝒟₀⊃hull(Λ). Only finitely many γ∈Γ satisfy dist(x,γx) ≤ 1 for some x∈𝒟₀, and an element of infinite order has no fixed point in H^{d+1}. So there is ε_Γ>0 with dist(x,γx) ≥ ε_Γ for all x∈𝒟₀, hence for all x∈hull(Λ), and all γ∈Γ of infinite order. A parabolic γ would have points with arbitrarily small displacement on a geodesic ray in hull(Λ) that ends at its fixed point. If Γ is non-elementary, Λ is the smallest non-empty closed Γ-invariant subset of S^d; so its boundary is empty or equal to Λ.]

(QD) *Ratner's measure classification*, in the form given in [M] D. W. Morris, *Ratner's Theorems on Unipotent Flows*, arXiv:math/0310402v5 (24 February 2005), first theorem of Chapter 5: *Let G be a closed connected subgroup of SL(l,R), Γ a discrete subgroup of G, (u_t) a unipotent one-parameter subgroup of G, and η an ergodic (u_t)-invariant probability measure on Γ\G. Then there are a closed connected subgroup L of G and a point x∈Γ\G such that η is L-invariant and is carried by the orbit xL; and xL is closed.* It is not assumed that Γ is a lattice. This is the generality of the original papers (M. Ratner, Ann. of Math. 134 (1991), 545–607, and the papers quoted there); [M] says so explicitly: "In her original proof of the Measure Classification Theorem, Ratner only assumed that Γ is discrete, not that it is a lattice" (Notes to Chapter 1; see also the remark after the corollary "Ratner Measure Classification Theorem" in Section 1.3: the conclusion holds for every closed subgroup Γ). What fails for groups of infinite covolume is the classification of orbit closures; we do not use it. The hypothesis that η is a *probability* measure will be satisfied because our measures live on a compact set.

(QE) *Theorem I^d* (`NOTE-ALL-DIMENSIONS-1.md`, Section 0). *Let Γ be non-elementary, convex cocompact, Λ≠S^d, ∞∉Λ, and let 𝓜 be a Γ-invariant family of round spheres of dimensions 1,…,d−1 contained in Λ such that each compact subset of H^{d+1} meets hull(S) for only finitely many S∈𝓜. For W,ν>0 a point x∈R^d is called (W,ν)-spherical at the scale s if there is S∈𝓜 with dist(x,S) ≤ Ws and ρ_S ≥ s/ν. Let 𝒳_h(W,ν,α) be the set of all x∈R^d that are (W,ν)-spherical at all dyadic scales s=2^{-i}∈[h,1] with at most α log₂(1/h) exceptions. There are ε₁,ε₂∈(0,1), depending only on Γ and 𝓜, such that for Wν ≤ ε₁, 0 ≤ α ≤ ε₂ and every χ∈C_c^∞(R^d×R^d) that vanishes near the diagonal*

‖1_{𝒳_h(W,ν,α)}B_χ(h)1_{𝒳_h(W,ν,α)}‖_{L²→L²} ≤ Ch^{c₀}, 0<h<1, B_χ(h)f(x)=(2πh)^{-d/2}∫|x−y|^{2i/h}χ(x,y)f(y)dy,

*with an absolute constant c₀>0 (c₀=10^{-9} there) and C depending on Γ,𝓜,W,ν,α,χ.* (Section 9 of the paper named above contains this theorem for the family of the maximal spheres, with a shorter proof and the exponent 1/7200.) No maximality of the members of 𝓜 is assumed.

**Reductions.** (1) If Γ is elementary, Λ is empty or consists of two points, |Λ(C₁h^ρ)| ≤ Ch^{ρd}, and the Hilbert–Schmidt norm of the operator in (QA) is ≤Ch^{ρd−d/2}; so Theorem A is trivial (and in Theorem B the standard gap is d/2, since δ=0). From now on Γ is non-elementary. (2) *Theorem A implies Theorem B.* If Γ preserves the orientation, this is (QA), with half of the exponent of Theorem A as β; note that Λ≠S^d because M has infinite volume [if Λ=S^d, then hull(Λ)=H^{d+1} and M is compact by (QC)]. In general let Γ⁺⊂Γ be the subgroup of the orientation-preserving elements. The resolvent of M is the restriction of the resolvent of Γ⁺\H^{d+1} to functions that are invariant under Γ/Γ⁺, so Theorem B for Γ⁺ implies Theorem B for Γ.

## 1. Round spheres in the limit set

### 1.1 A locally finite family of spheres

In this subsection Λ⊂S^d=R^d∪{∞}=∂H^{d+1} is not normalised (∞∈Λ is allowed), and "round sphere" means a round sphere in S^d, i.e. the boundary of a totally geodesic subspace of H^{d+1}. *Notation.* G=SO°(d+1,1) is the group of orientation-preserving isometries of H^{d+1}, Γ⁺:=Γ∩G. Let p₀∈R^{d+1,1} be the vector of the hyperboloid that represents o₁. n_b (b∈R^d) and a_s (s∈R) are the isometries ξ→ξ+b and ξ→e^sξ; so

(1.1) a_sn_b=n_{e^sb}a_s, a_{−s}n_ba_s=n_{e^{−s}b}.

S₁:=Re₁∪{∞}, W₁⊂R^{d+1,1} is the 3-dimensional Lorentzian subspace that belongs to S₁, and H₁≅SO°(2,1) is the connected subgroup of G that acts on W₁ as SO°(W₁) and trivially on W₁^⊥. H₁ is transitive on S₁, it contains U={u_t:=n_{te₁}} and A={a_s}. For a round sphere Σ of dimension p let E_Σ be the Lorentzian subspace of dimension p+2 spanned by the null lines belonging to Σ, and π_Σ the orthogonal projection of R^{d+1,1} onto the positive definite space E_Σ^⊥. For points v of the hyperboloid |π_Σ(v)|=sinh dist(v,hull Σ), and |π_{γΣ}(γv)|=|π_Σ(v)|. For Σ let Γ_Σ={γ∈Γ: γΣ=Σ}, ΓΣ={γΣ: γ∈Γ}.

Let 𝒪 be the set of all round spheres Σ⊂Λ with 1 ≤ dim Σ ≤ d−1 for which Γ_Σ acts cocompactly on hull(Σ), and let 𝒮 be the set of those elements of 𝒪 that are maximal with respect to inclusion.

**Proposition 1.1.** *𝒮 is Γ-invariant and:*
(i) *𝒮 consists of finitely many Γ-orbits, and each compact subset of H^{d+1} meets hull(S) for only finitely many S∈𝒮;*
(ii) *every round circle contained in Λ is contained in an element of 𝒮.*

*Preparations.* The invariance is clear. (a) 𝒪 is countable: Γ_Σ is finitely generated and Σ is its limit set. (b) If Σ∈𝒪, then ΓΣ is locally finite: let γ_i hull(Σ), i∈N, meet a compact set F, γ_iq_i∈F, q_i∈hull(Σ). There are δ_i∈Γ_Σ such that δ_i^{-1}q_i lies in a fixed compact set. By discreteness {γ_iδ_i} is finite, and so is {γ_iΣ}={γ_iδ_iΣ}. (c) Let 𝒴:={g∈G: gS₁⊂Λ} and X:=Γ⁺\𝒴⊂Γ⁺\G. If 𝒴=∅, then 𝒪=𝒮=∅ and there is nothing to prove. 𝒴 is closed, and 𝒴H₁=𝒴. For g∈𝒴 the point go₁ lies in g hull(S₁)⊂hull(Λ). So by (QC) X is compact. X is invariant under right translations by H₁. (d) For Σ∈𝒪 put

O_Σ:={Γ⁺g: g∈𝒴, gS₁⊂Σ′ for some Σ′∈ΓΣ}, 𝒰_δ(Σ):={Γ⁺g: g∈𝒴, |π_{Σ′}(gp₀)|<δ for some Σ′∈ΓΣ} (δ>0).

O_Σ is closed in X [if g_i→g and g_iS₁⊂Σ_i∈ΓΣ, then hull(Σ_i)∋g_io₁→go₁, so by (b) Σ_i takes finitely many values] and H₁-invariant; 𝒰_δ(Σ) is open in X, and O_Σ⊂𝒰_δ(Σ), because gS₁⊂Σ′ implies go₁∈hull(Σ′).

**Lemma 1.2.** *Let ν be a probability measure on X that is invariant under U and A. Then ν(∪_{Σ∈𝒪}O_Σ)=1.*

*Proof.* Let ν=∫ν_ωdω be the decomposition into U-ergodic measures; almost all ν_ω are probability measures on X. By (QD) (G is a closed connected subgroup of SL(d+2,R), Γ⁺ is discrete, U is unipotent) ν_ω is invariant under a closed connected subgroup L and carried by a closed orbit x₀L. We may assume that U⊂L: let L′ be the identity component of the closed group {g∈G: ν_ωg=ν_ω}; it contains L and U. An L-invariant probability measure on x₀L is the Haar measure, so supp ν_ω=x₀L; hence x₀Ll=x₀L for l∈L′, i.e. x₀L′=x₀L, and we can replace L by L′. The orbit is contained in X, so it is compact. Consequently for ν-almost every x=Γ⁺g∈X there is a closed connected group L with U⊂L, xL⊂X, xL compact. We fix such x,g,L. Then Δ:=L∩g^{-1}Γ⁺g is a discrete cocompact subgroup of L.

*(1) L fixes no point of ∂H^{d+1}.* Suppose it does. As U⊂L, this point is ∞. So L consists of similarities ξ→e^sRξ+b, R∈SO(d); let s:L→R be the homomorphism that maps this similarity to s. Write u_t=δ_tc_t with δ_t∈Δ and c_t in a fixed compact set. Then s(δ_t)=−s(c_t) is bounded, and {δ_t: t∈R} is infinite because U is unbounded. An element δ∈Δ with s(δ)≠0 is loxodromic with translation length |s(δ)|, so |s(δ)| ≥ ε_Γ by (QC); hence s(Δ) is a discrete subgroup of R, and infinitely many δ_t lie in the same coset of Δ₀:=Δ∩ker s. So Δ₀ is an infinite discrete group of isometries of R^d. By Bieberbach's theorem it contains an element of infinite order. This element is conjugate to an element of Γ that is not loxodromic and not of finite order, i.e. parabolic; a contradiction to (QC).

*(2) There is b₀∈R^d, b₀⊥e₁, with n_{b₀}H₁n_{b₀}^{-1}⊂L.* By (1) there is l∈L with b₁:=l∞∈R^d. The unipotent group lUl^{-1}⊂L fixes b₁. So n_{b₁}^{-1}Ln_{b₁}, which contains U=n_{b₁}^{-1}Un_{b₁}, also contains a one-parameter unipotent group V conjugate to U that fixes 0, i.e. V={ι n_{tc}ι: t∈R} with ι(ξ)=ξ/|ξ|² and some c∈R^d∖{0}. If c∈Re₁, then U and V generate H₁. Otherwise U and V act on the 2-sphere P∪{∞}, P=span(e₁,c), and trivially on the orthogonal complement of its Lorentzian subspace. We identify P with C such that e₁=1. Then the Lie algebras of U and V are RE and R(c̄F), E=(0 1;0 0), F=(0 0;1 0) in sl₂(C), and c̄∉R. With H=diag(1,−1): [E,c̄F]=c̄H, [c̄H,E]=2c̄E; so the generated real Lie algebra contains CE, hence [CE,c̄F]=CH and [CH,c̄F]=CF, i.e. it is sl₂(C) and contains the Lie algebra of H₁. So in both cases H₁⊂n_{b₁}^{-1}Ln_{b₁}. Write b₁=b₀+τe₁ with b₀⊥e₁; as n_{τe₁}∈H₁ commutes with n_{b₀}, (2) follows.

*(3) Structure of L.* Let L₀:=n_{b₀}^{-1}Ln_{b₀}⊃H₁, with Lie algebra 𝔩₀. As an H₁-module so(d+1,1)=∧²R^{d+1,1}=∧²W₁⊕(W₁⊗W₁^⊥)⊕∧²W₁^⊥; the third summand is trivial, and the sum of the first two is isomorphic to W₁⊗(R⊕W₁^⊥), W₁≅∧²W₁ being absolutely irreducible. 𝔩₀ is a submodule that contains ∧²W₁. So 𝔩₀=∧²W₁⊕(W₁⊗F)⊕𝔨 with a subspace F⊂W₁^⊥ and 𝔨=𝔩₀∩∧²W₁^⊥. For w∈W₁, ⟨w,w⟩=1, f,f′∈F, the bracket of w⊗f and w⊗f′ is ±f∧f′; so ∧²F⊂𝔨, and with E:=W₁⊕F we have so(E)=∧²E⊂𝔩₀. As [𝔨,W₁⊗F]=W₁⊗𝔨F⊂𝔩₀, we get 𝔨F⊂F, so 𝔨⊂∧²F⊕∧²(E^⊥). Hence 𝔩₀=so(E)⊕𝔨₁ with 𝔨₁⊂so(E^⊥), and L₀=SO°(E)·C₁, where C₁ is a connected subgroup of the compact group SO(E^⊥). The Lorentzian space E belongs to a sphere V∪{∞}, V⊂R^d a linear subspace that contains e₁. L₀ acts transitively on V∪{∞} and on hull(V∪{∞}).

*(4) The sphere Σ:=gn_{b₀}(V∪{∞}).* L∞=n_{b₀}(V∪{∞}). As xL⊂X, we have glS₁⊂Λ, in particular gl∞∈Λ for all l∈L; so Σ⊂Λ, and dim Σ ≤ d−1 because Λ≠S^d. The group Δ is cocompact in L, and L is transitive on hull(n_{b₀}(V∪{∞})); so gΔg^{-1}⊂Γ_Σ acts cocompactly on hull(Σ). Hence Σ∈𝒪.

*(5) xa_s approaches O_Σ for s→∞.* By (1.1), ga_s=gn_{b₀}a_s·n_{−e^{−s}b₀}, and (gn_{b₀}a_s)S₁=gn_{b₀}S₁⊂Σ⊂Λ. So y_s:=Γ⁺gn_{b₀}a_s∈O_Σ, and xa_s=y_sn_{−e^{−s}b₀}; hence dist(xa_s,O_Σ)→0 for s→∞, where dist is the distance on Γ⁺\G that comes from a left invariant Riemannian metric on G.

For Σ∈𝒪 let 𝒜_Σ:={x∈X: dist(xa_s,O_Σ)→0 for s→∞}; this is a Borel set that contains O_Σ. We have shown ν(∪_{Σ∈𝒪}𝒜_Σ)=1. For ε>0 let 𝒱_ε be the set of all points of X with distance <ε from O_Σ. By dominated convergence and the A-invariance of ν, ν(𝒜_Σ)=lim_s∫_{𝒜_Σ}1_{𝒱_ε}(xa_s)dν(x) ≤ ν(𝒱_ε). For ε→0 we get ν(𝒜_Σ) ≤ ν(O_Σ), since O_Σ is closed. So ν(𝒜_Σ∖O_Σ)=0 for the countably many Σ∈𝒪, and the lemma follows. ∎

**Lemma 1.3.** *For Σ∈𝒪 there is N_Σ∈N with the following property. Let g∈𝒴, g∞∉Σ′ for all Σ′∈ΓΣ, and n ≥ 0. There is T₀=T₀(g,Σ,n) such that for all s∈[0,n], δ∈(0,1), T ≥ T₀*

|{t∈[0,T]: Γ⁺ga_su_t∈𝒰_δ(Σ)}| ≤ 4N_Σδ^{1/2}T.

*Proof.* For Σ′∈ΓΣ let F_{Σ′,s}(t)=|π_{Σ′}(ga_su_tp₀)|²=sinh²dist(ga_su_to₁,hull Σ′). As u_t is unipotent with (u_1−1)³=0 on R^{d+1,1}, this is a polynomial in t of degree ≤4. For t→±∞ the points ga_su_to₁=gu_{e^st}a_so₁ converge to g∞∉Σ′, uniformly in s∈[0,n]; so F_{Σ′,s}(t)→∞, uniformly in s∈[0,n]. Let N_Σ be the number of all Σ′∈ΓΣ for which hull(Σ′) meets the closed 1-neighbourhood of a compact set 𝒟₀ with Γ𝒟₀⊃hull(Λ). N_Σ is finite by (b). As ga_su_to₁∈hull(Λ) and ΓΣ is Γ-invariant, at each t at most N_Σ of the functions F_{Σ′,s} are <1.

The components of the sets {t: F_{Σ′,s}(t)<1} are bounded open intervals J with F_{Σ′,s}=1 at their end points. The spheres Σ′ with F_{Σ′,s}(0)<1 for some s∈[0,n] are finite in number, because hull(Σ′) meets a fixed compact set; so there is T₀ such that no component J (for any s∈[0,n], Σ′∈ΓΣ) contains [0,T₀]. Let T ≥ T₀, fix s, and let J be a component with J∩[0,T]≠∅. J′:=J∩[0,T] is an interval with at least one end point at which F_{Σ′,s}=1. By Remez' inequality 1 ≤ (4|J′|/|J′\_δ|)⁴δ² for J′\_δ:={t∈J′: F_{Σ′,s}(t)<δ²}, if |J′_δ|>0. So |J′_δ| ≤ 4δ^{1/2}|J′|. Sum over all components and all Σ′; each t lies in at most N_Σ of the intervals. ∎

*Proof of Proposition 1.1(i).* A family of finitely many orbits ΓΣ, Σ∈𝒪, is locally finite by (b). Suppose that there are pairwise Γ-inequivalent Σ_i∈𝒮, i∈N. Passing to a subsequence we may assume dim Σ_i=p for all i. Let Σ^0:=span(e₁,…,e_p)∪{∞}, Q:={g∈G: gΣ^0=Σ^0}⊃H₁, and h_i∈G with h_iΣ^0=Σ_i. The group h_i^{-1}Γ⁺h_i∩Q acts cocompactly on hull(Σ^0), on which Q acts transitively with compact stabilisers. So Γ⁺h_iQ is compact; it is contained in X; let λ_i be the Q-invariant probability measure on it. After passing to a subsequence λ_i converges weakly to a probability measure ν on X, which is H₁-invariant.
*Claim: ν(O_Σ)=0 for all Σ∈𝒪.* As O_Σ⊂O_{Σ̃} for Σ⊂Σ̃∈𝒮, we may assume Σ∈𝒮. For all but at most one i, Σ_i∉ΓΣ. For such i and Σ′∈ΓΣ the set Σ′∩Σ_i is a sphere of dimension <p, a point or empty; otherwise Σ_i⊂Σ′ and Σ_i=Σ′ by maximality. So for almost all q∈Q the point h_iq∞ lies in no Σ′∈ΓΣ, and Lemma 1.3 (with n=0) applies to g=h_iq. By the U-invariance of λ_i and Fatou's lemma

λ_i(𝒰_δ(Σ)) ≤ ∫limsup_{T→∞}(1/T)|{t∈[0,T]: xu_t∈𝒰_δ(Σ)}|dλ_i(x) ≤ 4N_Σδ^{1/2}.

As 𝒰_δ(Σ) is open, ν(O_Σ) ≤ ν(𝒰_δ(Σ)) ≤ 4N_Σδ^{1/2} for all δ∈(0,1). This proves the claim. As 𝒪 is countable, the claim contradicts Lemma 1.2. ∎

*Proof of Proposition 1.1(ii).* Let c⊂Λ be a round circle that is contained in no element of 𝒮. A round sphere that contains three points of c contains c; so c∩S has at most two points for S∈𝒮. As 𝒮 is countable, there is a point of c that lies in no S∈𝒮. Since H₁ is transitive on S₁, we can write c=gS₁ with g∈𝒴 such that g∞ is this point. Let Σ_1,…,Σ_k∈𝒮 represent the Γ-orbits in 𝒮 (by (i)). Choose T_n ≥ e^{2n} so large that T_n ≥ e^nT₀(g,Σ_j,n) for j ≤ k, and let ν_n be the probability measure

∫φdν_n=(1/(nT_n))∫_0^n∫_0^{T_n}φ(Γ⁺gu_ta_s)dt ds, φ∈C(X),

and ν a weak limit of a subsequence. ν is A-invariant, since a_sa_r=a_{s+r}. By (1.1), gu_ta_su_r=gu_{t+e^sr}a_s and e^s ≤ e^n ≤ T_ne^{−n}; so ν is U-invariant. For fixed s, gu_ta_s=ga_su_{e^{−s}t}; so by Lemma 1.3, applied with the length e^{−s}T_n ≥ T₀(g,Σ_j,n), ν_n(𝒰_δ(Σ_j)) ≤ 4N_{Σ_j}δ^{1/2}. As before ν(O_{Σ_j})=0 for j ≤ k, so ν(O_Σ)=0 for all Σ∈𝒪, a contradiction to Lemma 1.2. ∎

*Remark.* If Λ contains no round circle, then 𝒮=∅. Otherwise 𝒮≠∅ by (ii). In what follows only the two properties in Proposition 1.1 are used, not the cocompactness of Γ_S. [𝒮 is the set of all maximal round spheres of dimension ≥1 contained in Λ: if a round sphere Σ⊂Λ were contained in no element of 𝒮, then the circles of Σ that lie in one of the countably many proper subspheres Σ∩S, S∈𝒮, would form a null set, and some circle of Σ would contradict (ii). This is not used.]

### 1.2 Normalisation and model sets

We conjugate Γ such that ∞∉Λ; then Λ⊂B(0,R₀)⊂R^d is compact, and the elements of 𝒮 have radius ≤R₀. For x₀≠y₀ in Λ the geodesic between x₀ and y₀ lies in hull(Λ). So by (QC) there is γ∈Γ such that this geodesic, moved by γ, meets a fixed compact set, and then |γx₀−γy₀| ≥ 2c_χ with a constant c_χ=c_χ(Γ)>0. We take c_χ so small that c_χ<1/4 and 1/c_χ ≥ R₀+2.

For x₀∈B(0,R₀+1) let m_{x₀}(y)=(y−x₀)/|y−x₀|². We have |m_{x₀}(y)−m_{x₀}(y′)|=|y−y′|/(|y−x₀||y′−x₀|). Let ℳ consist of the identity and all maps m_{x₀}, −m_{x₀}. A *model set* is Λ′=m(Λ), m∈ℳ, together with the family of spheres 𝒮′=m(𝒮) (planes are possible). K_χ:=B(0,4/c_χ).

**Lemma 1.4.** *There are constants depending only on Γ, c_χ such that for every model set Λ′, z∈Λ′∩K_χ and 0<ϱ ≤ 1:*
(G0) *S_{z,ϱ}Λ′=gΛ and S_{z,ϱ}𝒮′=g𝒮 for some g in a fixed compact set 𝒢 of isometries of H^{d+1};*
(G1) *for D ≥ 1 at most N(D) spheres S∈𝒮′ with ρ_S ≥ ϱ meet B(z,Dϱ);*
(G2) *every ball of radius ϱ with centre in B(0,3/c_χ) contains a ball of radius ν₀ϱ disjoint from Λ′;*
(G3) *for every L₂ ≥ 1 there are L₁ ≥ 1 and c₁₁∈(0,1/16) (depending on Γ,c_χ,L₂) such that: if I is a segment of length L₁ϱ ≤ 1 with midpoint w∈B(0,3/c_χ) and dist(ξ,Λ′) ≤ c₁₁ϱ for all ξ∈I, then there is S∈𝒮′ with ρ_S ≥ L₂ϱ and dist(w,S) ≤ ϱ/8.*

*Proof.* (G0) *m=id:* the points (z,ϱ), z∈Λ, ϱ ≤ 1, are within bounded distance of hull(Λ) (for small ϱ a geodesic from z to a point of Λ at distance ≥c from z passes at height ϱ within horizontal distance Cϱ² of z), so dist((z,ϱ),γo₁) ≤ D₁ for some γ∈Γ. Then g=S_{z,ϱ}γ satisfies dist(go₁,o₁) ≤ D₁ and gΛ=S_{z,ϱ}Λ, g𝒮=S_{z,ϱ}𝒮. *m=±m_{x₀}, z=m(z₀):* |z| ≤ 4/c_χ gives |z₀−x₀| ≥ c_χ/4, and the extension p↦±(p−x₀)/|p−x₀|² of m to the half-space maps (z₀,ϱ) to a point within bounded distance of (z,ϱ). So g=S_{z,ϱ}mγ, with γ chosen for (z₀,ϱ), lies in a compact set.
(G1) Let S be a sphere with ρ_S ≥ 1 that meets B(0,D) in the point w. Then hull(S) contains a point at height 1 at horizontal distance ≤1 from w; so hull(S) meets the compact set F_D={(x,1): |x| ≤ D+1}. By (G0) the number in question is ≤#{S∈𝒮: hull(S)∩𝒢^{-1}F_D≠∅}<∞ (Proposition 1.1(i)).
(G2) If B(w,ϱ/2)∩Λ′=∅, the ball B(w,ϱ/2) has the desired property (we take ν₀ ≤ 1/2). Otherwise there is z∈Λ′∩B(w,ϱ/2), z∈K_χ, B(z,ϱ/2)⊂B(w,ϱ). If (G2) fails, (G0) gives g_i∈𝒢, g_i→g, such that g_iΛ meets every ball of radius 1/i in B(0,1/2). Then gΛ contains B(0,1/2), a contradiction to (QC).
(G3) If this fails for some L₂, there are L₁^{(i)}→∞, c₁₁^{(i)}→0, model sets Λ_i′, ϱ_i ≤ 1/L₁^{(i)} and segments I_i with midpoints w_i for which there is no such sphere. Let z_i∈Λ_i′, |z_i−w_i| ≤ c₁₁^{(i)}ϱ_i; so z_i∈K_χ. By (G0), S_{z_i,ϱ_i}Λ_i′=g_iΛ, and after passing to a subsequence g_i→g∈𝒢, and the segments S_{z_i,ϱ_i}(I_i) converge to a line ℓ through 0. Every point of ℓ is a limit of points of g_iΛ; so ℓ∪{∞}⊂gΛ. By Proposition 1.1(ii) there is S∈𝒮 with ℓ∪{∞}⊂gS. So gS is a plane through 0. The spheres g_iS∈g_i𝒮 converge to gS; hence for large i, ρ_{g_iS} ≥ L₂ and dist(0,g_iS) ≤ 1/16, and the sphere S_{z_i,ϱ_i}^{-1}(g_iS)∈𝒮_i′ has radius ≥L₂ϱ_i and distance ≤ϱ_i/16+c₁₁^{(i)}ϱ_i ≤ ϱ_i/8 from w_i, a contradiction. ∎

### 1.3 Holes on segments after removal of the large spheres

Let N₁:=N(1) from (G1), C₀:=86N₁² (so 4(3C₀)^{-1/2}N₁ ≤ 1/4), L₂:=2C₀, L₁ and c₁₁ the constants of (G3) for this L₂, C₁₈:=max(2L₁,8(2C₀)^{1/2}), γ₀:=c₁₁/(48L₁).

**Lemma 1.5.** *Let Λ′ be a model set, 0<H ≤ ϱ ≤ 1, ℓ:=C₁₈(Hϱ)^{1/2} ≤ 1, and*

Λ*:=Λ′∖∪{S^{(H)}: S∈𝒮′, ρ_S ≥ ϱ}.

*Then |{ξ∈I: dist(ξ,Λ\*) ≥ c₁₁H/2}| ≥ γ₀ℓ for every segment I⊂B(0,3/c_χ) of length ℓ.* (γ₀ does not depend on H/ϱ. Λ\*=∅ is allowed.)

*Proof.* Call ξ∈I *good* if dist(ξ,Λ*) ≥ c₁₁H/2. Let I′ be the middle half of I, and for ξ∈I′ let I_ξ be the segment with midpoint ξ, length L₁H and the direction of I. As L₁H ≤ L₁(Hϱ)^{1/2} ≤ ℓ/2, we have I_ξ⊂I and L₁H ≤ 1.

*(1)* If I_ξ contains a point ξ* with dist(ξ*,Λ′) ≥ c₁₁H, then the points of I_ξ with distance ≤c₁₁H/2 from ξ* are good; their measure is ≥c₁₁H/2=(c₁₁/2L₁)|I_ξ|.

*(2)* If I_ξ contains no such point, then by (G3) (with H instead of ϱ) there is S∈𝒮′ with ρ_S ≥ L₂H and dist(ξ,S) ≤ H/8. If ρ_S ≥ ϱ, then |ξ−z| ≥ 7H/8 for all z∈Λ*, and ξ is good. If ρ_S<ϱ, then g_S(ξ) ≤ (H/8)(2+1/8) ≤ H/3 by (0.1), so ξ belongs to the set

B₂:=∪{ {ξ∈I′: g_S(ξ) ≤ H/3}: S∈𝒮′, L₂H ≤ ρ_S<ϱ }.

This is a finite union by (G1), so B₂ is closed.

*(3) |B₂| ≤ ℓ/4.* Let S∈𝒮′, L₂H ≤ ρ_S<ϱ, and let J be a component of the set {g_S<C₀H} on the line through I which contains a point ξ∈I′ with g_S(ξ) ≤ H/3. By (0.2), |g_1|<C₀H on J, where g_1=(s²+e)/ρ_S in the parameter s of the arc length, measured from a suitable point, e∈R. So |s²+e|<C₀Hρ_S on J, and |J| ≤ 2(2C₀Hρ_S)^{1/2} ≤ 2(2C₀)^{1/2}(Hϱ)^{1/2} ≤ ℓ/4; hence J⊂I. g_S² is a polynomial of degree 4 on J, and sup_Jg_S²=C₀²H². By Remez' inequality the set J_1:={ξ∈J: g_S(ξ) ≤ H/3} satisfies C₀²H² ≤ (4|J|/|J_1|)⁴H²/9, i.e. |J_1| ≤ 4(3C₀)^{-1/2}|J|.
*Overlap.* Let ξ∈I, and let S₁,…,S_k∈𝒮′ be different spheres with L₂H ≤ ρ_{S_i}<ϱ and g_{S_i}(ξ)<C₀H. Let ρ₀ be the smallest of their radii, say ρ₀=ρ_{S₁}. By (0.1), dist(ξ,S_i)<C₀H ≤ ρ₀/2. Choose z∈S₁⊂Λ′ with |ξ−z|=dist(ξ,S₁)<ρ₀/2; so z∈K_χ. All S_i have radius ≥ρ₀ and meet B(z,ρ₀). By (G1) with ϱ replaced by ρ₀ ≤ 1, k ≤ N₁.
So the sum of |J| over all S and all components J in question is ≤N₁ℓ, and |B₂| ≤ 4(3C₀)^{-1/2}N₁ℓ ≤ ℓ/4.

*(4)* By (3), |I′∖B₂| ≥ ℓ/4. Let B₁ be the set of the good points in I′∖B₂ and B₃:=I′∖(B₁∪B₂). By (2) each ξ∈B₃ is as in (1). Take a maximal family of disjoint segments I_{ξ_i}, ξ_i∈B₃. The segments with the same midpoints and three times the length cover B₃; so the I_{ξ_i} have total length ≥|B₃|/3 and contain good points of total measure ≥c₁₁|B₃|/(6L₁). So the measure of all good points is ≥max(|B₁|,c₁₁|B₃|/(6L₁)) ≥ (c₁₁/(12L₁))(|B₁|+|B₃|) ≥ c₁₁ℓ/(48L₁). ∎

*Remark.* The number γ₀ depends only on the number N₁ of large spheres that can meet a ball and on (G3). Nothing about the mutual position of the spheres is used.

## 2. One scale

In this section x∈R^d is the physical and ξ∈R^d the frequency variable. ⟨x⟩=(1+|x|²)^{1/2}. We fix N₂:=d+2 and put ‖u‖_ω²=∫ω|u|², ‖u‖_y²=∫⟨x−y⟩^{-N₂}|u(x)|²dx. A weight ω>0 is called *admissible* (with constant C_ω) if for all x,x′

(2.1) ω(x) ≤ C_ω⟨x−x′⟩ω(x′), |ω(x)−ω(x′)| ≤ C_ω|x−x′|⟨x−x′⟩ω(x′).

The estimates of Lemma 2.1(a),(b) use only the first property, with ⟨x−x′⟩ replaced by any fixed power; so they hold for ⟨x−y⟩^{-N₂}.

**Lemma 2.1.** *There is α₀=α₀(d) such that for admissible ω and f,g,g_i∈L²(R^d):*
(a) *if Σ_i|∂^αb_i(ξ)|² ≤ B² for |α| ≤ α₀, then Σ_i‖b_i(D)f‖_ω² ≤ CB²‖f‖_ω²* and (b) *‖Σ_ib_i(D)g_i‖_ω² ≤ CB²Σ_i‖g_i‖_ω²;*
(c) *if b is real, |∂^αb| ≤ L^{-|α|} for |α| ≤ α₀, L ≥ 1, then |⟨[b(D),ω]f,g⟩| ≤ CL^{-1}‖f‖_ω‖g‖_ω.*
*C depends only on d,C_ω.*

*Proof.* Let 1=Σ_{k≥0}χ_k, χ_0∈C_c^∞(B(0,2)), χ_k=χ_\*(2^{-k}·) for k ≥ 1, supp χ_\*⊂{1/2 ≤ |x| ≤ 2}. The operator T_k with kernel χ_k(x−x′)b^∨(x−x′) is the multiplier b^{(k)}=χ̂_k\*b, and for k ≥ 1, b^{(k)}=(|x|^{-2m}χ_k)^\*((−Δ/4π²)^mb), where (|x|^{-2m}χ_k)^ has L¹ norm C_m2^{-2mk}. So |b^{(k)}| ≤ C2^{-2mk}B (values in ℓ²). Tile R^d by cubes Q of side 2^k. For x∈Q, T_kf(x) depends only on f on 5Q. So ‖1_QT_kf‖\_ω² ≤ sup_Qω·C2^{-4mk}B²∫_{5Q}|f|² ≤ C2^{kN−4mk}B²‖1_{5Q}f‖\_ω², N the exponent of the weight. Sum over Q and over k (4m>N). (b) is proved in the same way. (c) Use the partition χ_k(Lx) and cubes of side 2^k/L with centres x_Q. Now |b^{(k)}| ≤ C2^{-2mk}, and on Q we have [T_k,ω]f=T_k((ω−ω(x_Q))f)−(ω−ω(x_Q))T_kf. By (2.1), |ω−ω(x_Q)| ≤ C(2^k/L)2^kω(x_Q) and ω ≥ c2^{-k}ω(x_Q) on 5Q. So |⟨[T_k,ω]f,1_Qg⟩| ≤ C2^{-2mk}(2^k/L)2^{2k}‖1_{5Q}f‖_ω‖1_Qg‖_ω. Sum over Q and k. ∎

**Lemma 2.2 (Bernstein).** *If |b| ≤ 1 and b^∨ is supported in B(0,1), then |∂^αb| ≤ C_α.* (b=b*ψ̂ with ψ∈C_c^∞, ψ=1 on B(0,1).) ∎

**Lemma 2.3 ([BF], label lem:chebychev).** *There is c_d∈(0,1] such that for y∈R^d, r>0, δ∈(0,1/16], θ∈S^{d−1}, n ≥ 1 and z=y+rθ/2, b=(1/2+2δ)r, b′=(1/2+δ)r there is a function w with |w| ≤ 1 outside B(z,b), w ≥ ½exp(c_dn√δ) on B(z,b′), |w| ≤ 4^n, and ŵ is a finite measure supported in B(0,n/b).* 

*Proof (from [BF]).* Let ψ ≥ 0 be a Schwartz function with supp ψ̂⊂B(0,1), inf_{B(0,1)}ψ>0 and (1+|x|²)ψ ≤ 1; F(x)=1+(1−|x|²)ψ(x), w(z+bx)=T_n(F(x)) with the Chebyshev polynomial T_n. For |x| ≥ 1 we have 0 ≤ F ≤ 1, so |w| ≤ 1. For |x| ≤ b′/b we have 1−|x|² ≥ 1−b′/b=δ/(1/2+2δ) ≥ δ, so F ≥ 1+cδ, and T_n(1+t) ≥ ½e^{cn√t} for 0<t ≤ 1. |w| ≤ 4^n since 0 ≤ F ≤ 2. The Fourier transform of F^k, k ≤ n, is a finite measure supported in B(0,k); rescale. ∎

**Lemma 2.4 (enlargement of a ball).** *Let κ₀,r_\*∈(0,1). There are δ∈(0,1/16), C₃₁,C₃₃ ≥ 1, c₃₂,c₃₄∈(0,1), depending only on Γ,c_χ,κ₀,r_\*, such that the following holds. Let Λ′ be a model set, λ ≥ 1, 𝖸:=λΛ′, C₃₃ ≤ ϱ ≤ c₃₄λ, r_\* ≤ r ≤ 3, and ξ₀∈B(0,2λ/c_χ) with dist(ξ₀,𝖸) ≤ 3 and*

(2.2) dist(ξ₀,S) ≥ κ₀ϱ *for all S∈λ𝒮′ with ρ_S ≥ ϱ.*

*Then there is a multiplier m, 0 ≤ m ≤ 1, m ≥ 1/2 on B(ξ₀,2), m^∨ supported in B(0,δr/4), such that for all y∈R^d and u∈L²(R^d) with supp û⊂𝖸(1)*

(2.3) ‖m(D)u‖\_{L²(B(y,(1+δ/2)r))} ≤ C₃₁e^{C₃₁ϱ}‖u‖_{L²(B(y,(1+δ/4)r))}+C₃₁e^{−c₃₂ϱ}‖u‖_y.

*Proof.* *Constants.* Let φ∈C_c^∞(B(0,1)) be even, ≥0, ∫φ=1. Then φ̂ is real, φ̂(η) ≥ 1−2π²|η|², and |φ̂(η)| ≤ (1+c_φ|η|²)^{-1} for some c_φ∈(0,1). With the constants of §1.3 put

c₂₅=c₁₁/16, C_γ=C_K log(C_K/γ₀), c₂₇=min(1/4, c_dc₂₅/(40C_γC₁₈)), D_\*=1+80c₂₅/(c₂₇²√c_φ), N₅=N(D_\*+4) (see (G1)), q₁=2⌈5/(κ₀²c_φ)⌉.

These do not depend on the small number ν₁∈(0,κ₀/32), which is chosen such that

(2.4) Θ:=log₂(κ₀/(16ν₁)) ≥ max(1,160N₅q₁c₂₅/c₂₇²).

Put H=ν₁ϱ, δ=c₂₇²ν₁, n_T=⌊c₂₅rH⌋, N′=10n_T. In the following "ϱ large" means ϱ ≥ C₃₃ with C₃₃ depending on the constants above, on ν₁ and r_*.

*Step 1: the multiplier.* Let σ=δr/8 and m_loc(ξ)=φ̂(σ(ξ−ξ₀)/N′)^{N′} ≥ 0 (N′ is even). Its kernel is supported in B(0,σ), and |m_loc| ≤ (1+c_φσ²|ξ−ξ₀|²/N′²)^{-N′} ≤ 2^{-N′} for |ξ−ξ₀| ≥ N′/(σ√c_φ). As N′/σ ≤ 80c₂₅ν₁ϱ/δ=80c₂₅ϱ/c₂₇²,

(2.5) |m_loc(ξ)| ≤ 2^{-N′} *for |ξ−ξ₀| ≥ (D_\*−1)ϱ.*

Let 𝒦 be the set of all S∈λ𝒮′ with ρ_S ≥ ϱ that meet B(ξ₀,(D_*+1)ϱ). By (G1), applied at the scale ϱ/λ to a point of Λ′ at distance ≤3/λ from ξ₀/λ, #𝒦 ≤ N₅. For S∈𝒦 choose g=g^{(S)}∈𝒩_S with |g(ξ₀)|=g_S(ξ₀); so |g(ξ₀)| ≥ κ₀ϱ by (0.1) and (2.2). Write

g̃(ζ):=g(ξ₀+ϱζ)/ϱ=a′|ζ|²+2⟨b′,ζ⟩+e′.

If g(ξ)=e_2|ξ|²+2⟨b,ξ⟩+e_0, then a′=ϱe_2, b′=e_2ξ₀+b, e′=g(ξ₀)/ϱ. So |a′| ≤ ϱ/ρ_S ≤ 1 by (0.1), |e′| ≥ κ₀, |b′|²=1+e_2g(ξ₀)=1+a′e′, and |b′|²/e′² ≤ 1/κ₀²+1/κ₀ ≤ 2/κ₀². Define

F_S(ξ₀+ϱζ)=e′^{-2}g̃(ζ)g̃(−ζ)φ̂(ζ)^{q₁}.

We have |g̃(ζ)g̃(−ζ)|/e′²=|(1+a′|ζ|²/e′)²−4⟨b′,ζ⟩²/e′²| ≤ (1+|ζ|²/κ₀)²+8|ζ|²/κ₀² ≤ (1+5|ζ|²/κ₀²)², and |φ̂(ζ)|^{q₁} ≤ (1+5|ζ|²/κ₀²)^{-2} by the choice of q₁. So |F_S| ≤ 1. F_S is real, F_S(ξ₀)=1 and |F_S(ξ₀+ϱζ)−1| ≤ C(κ₀)|ζ|² for |ζ| ≤ 1. If ξ=ξ₀+ϱζ∈S^{(2H)}, then |g(ξ)| ≤ g_S(ξ) ≤ 2H(2+2H/ρ_S), so |g̃(ζ)| ≤ 2ν₁(2+2ν₁) ≤ 8ν₁; moreover |g̃(−ζ)/e′| ≤ 1+|ζ|²/κ₀+2√2|ζ|/κ₀ ≤ 2(1+5|ζ|²/κ₀²). So

(2.6) |F_S| ≤ 16ν₁/κ₀=2^{-Θ} *on S^{(2H)}.*

The kernel of F_S is supported in B(0,q₁/ϱ), because g̃(ζ)g̃(−ζ) is a polynomial. Let p=2⌈N′/(2Θ)⌉ ≤ N′/Θ+2 and

m:=m_loc∏_{S∈𝒦}F_S^p.

The kernel of the product over 𝒦 is supported in the ball of radius N₅pq₁/ϱ ≤ N₅q₁(10c₂₅rν₁/Θ+2/ϱ) ≤ δr/8, by (2.4) and for ϱ large. So m^∨ is supported in B(0,δr/4), 0 ≤ m ≤ 1. On B(ξ₀,2): m_loc ≥ 1−8π²σ²/N′ ≥ 3/4 and ∏F_S^p ≥ 1−C(κ₀)N₅p·4ϱ^{-2} ≥ 3/4 for ϱ large. So m ≥ 1/2 there.

*Step 2: where m is not small.* Let 𝖸_rem:=(𝖸∖∪{S^{(H)}: S∈λ𝒮′, ρ_S ≥ ϱ})∩B(ξ₀,D_*ϱ). Then

(2.7) |m(ξ)| ≤ 2^{-N′} *if dist(ξ,𝖸) ≤ 4 and dist(ξ,𝖸_rem)>4.*

Indeed there is s∈𝖸∖𝖸_rem with |ξ−s| ≤ 4. If |s−ξ₀| ≥ D_*ϱ, use (2.5). Otherwise s∈S^{(H)} for some S∈λ𝒮′ with ρ_S ≥ ϱ; so S∈𝒦, ξ∈S^{(H+5)}⊂S^{(2H)} for ϱ large, and (2.6) gives |F_S|^p ≤ 2^{-N′}.
Take ψ,ψ₂∈C^∞ with values in [0,1] and derivatives ≤C_α, ψ=1 on 𝖸_rem(6), ψ=0 off 𝖸_rem(8), ψ₂=1 on 𝖸(1), ψ₂=0 off 𝖸(3), and m̃:=m(1−ψ)ψ₂. For ξ∈supp m̃ we have |m| ≤ 2^{-N′} on B(ξ,1) by (2.7), and all derivatives of m are bounded (Lemma 2.2). By the Landau–Kolmogorov inequalities |∂^αm̃| ≤ C2^{-N′/2} for |α| ≤ α₀. If supp û⊂𝖸(1), then m(D)u=(mψ)(D)u+m̃(D)u.

*Step 3: the method of [BF].* Fix a Schwartz function φ₁ with φ̂₁ supported in B(0,1) and |φ₁| ≥ 1 on B(0,4), φ_y=φ₁(·−y), and let v:=φ_y·(mψ)(D)u. Then v̂ is supported in 𝖸_rem(9), and by Lemma 2.1(a)

(2.8) ‖v‖₂ ≤ C‖u‖_y, ‖φ_ym̃(D)u‖₂ ≤ C2^{-N′/2}‖u‖_y.

Let θ∈S^{d−1} and let z,b,b′,w be as in Lemma 2.3 with n=n_T; E:=B(z,b)∖B(y,r), E′:=B(z,b′)∖B(y,r). For x∈E we have (1−2δ−4δ²)r<⟨x−y,θ⟩<(1+2δ)r; so E lies in a slab of width ≤5δr orthogonal to θ. The Fourier transform of wv is supported in 𝖸_rem(9+n_T/b), and n_T/b ≤ 2c₂₅H=c₁₁H/8. So for ϱ large it vanishes on Ω:={ξ: dist(ξ,𝖸_rem) ≥ c₁₁H/2}.
*Each segment I of length ℓ:=C₁₈(Hϱ)^{1/2} satisfies |I∩Ω| ≥ γ₀ℓ.* If I does not meet B(ξ₀,(D_\*+1)ϱ), then I⊂Ω. Otherwise I⊂B(0,3λ/c_χ) and ℓ ≤ λ if c₃₄ is small, and Lemma 1.5, applied to λ^{-1}I, H/λ, ϱ/λ, gives the claim since 𝖸_rem⊂λΛ\*.
Let h:=1_Ewv. On each line parallel to θ, ĥ is the one-dimensional Fourier transform of a function supported in an interval of length ≤5δr. By (QB) and Fubini's theorem ‖h‖₂ ≤ e^{C_γ(1+5δrℓ)}‖ĥ‖\_{L²(Ω)}. On Ω, ĥ=−(1_{E^c}wv)^. As E^c=B(y,r)∪B(z,b)^c,

½e^{c_dn_T√δ}‖v‖\_{L²(E′)} ≤ ‖h‖₂ ≤ e^{C_γ(1+5δrℓ)}(4^{n_T}‖v‖_{L²(B(y,r))}+‖v‖₂).

Here 5C_γδrℓ=5C_γC₁₈c₂₇√δ·rH ≤ (c_dc₂₅/8)√δ·rH, because δν₁^{1/2}=c₂₇δ^{1/2}ν₁, while c_dn_T√δ ≥ c_dc₂₅√δ·rH−1. The sets E′ for a δ-net of ≤Cδ^{1−d} directions θ, together with B(y,r), cover B(y,(1+δ/2)r). [If r ≤ |x−y| ≤ (1+δ/2)r and |θ−(x−y)/|x−y||<δ, then |x−y−rθ/2|<|x−y|−r/2+δr/2 ≤ b′.] So with c:=c_dc₂₅√δν₁r_*/2

‖v‖\_{L²(B(y,(1+δ/2)r))} ≤ C4^{n_T}‖v‖_{L²(B(y,r))}+Ce^{−cϱ}‖v‖₂.

Since 1 ≤ |φ_y| ≤ C on B(y,4), (2.8) and (mψ)(D)u=m(D)u−m̃(D)u give

‖m(D)u‖\_{L²(B(y,(1+δ/2)r))} ≤ C4^{n_T}‖m(D)u‖_{L²(B(y,r))}+C(4^{n_T}2^{-N′/2}+e^{−cϱ})‖u‖_y.

Finally 4^{n_T}2^{-N′/2}=2^{-3n_T}, 4^{n_T} ≤ e^{Cϱ}, and ‖m(D)u‖\_{L²(B(y,r))} ≤ ‖u‖_{L²(B(y,(1+δ/4)r))} because |m| ≤ 1 and m^∨ is supported in B(0,δr/4). ∎

**Lemma 2.5 (chain).** *Let κ₀,r_\*∈(0,1). There are J∈N, C₃₈ ≥ 2, c₃₉>0, depending only on Γ,c_χ,κ₀,r_\*, and for every ε∈(0,1) a number ϱ_\*(ε), such that the following holds. Let Λ′,λ,𝖸,ξ₀ be as in Lemma 2.4, but with (2.2) for J numbers ϱ_\*(ε) ≤ ϱ₁<…<ϱ_J ≤ R, ϱ_{j+1} ≥ C₃₈ϱ_j, and R ≤ c₃₄λ. Let p=φ̂(r_\*·/100), p_{ξ₀}=p(·−ξ₀). There is a multiplier a with |∂^αa(ξ)| ≤ C_{α,k}⟨ξ−ξ₀⟩^{-k}, a ≥ c₃₉ on B(ξ₀,2), and for all y and all u∈L² with supp û⊂𝖸(1)*

(2.9) ‖a(D)u‖\_{L²(B(y,3))} ≤ A‖p_{ξ₀}(D)u‖\_{L²(B(y,r_\*))}+ε‖p_{ξ₀}(D)u‖_y.

*C_{α,k} depends only on α,k,Γ,c_χ,κ₀,r_\*; A depends in addition on R. (c₃₄ is the constant of Lemma 2.4 for r_\*/2 instead of r_\*.)*

*Proof.* Take δ,C₃₁,… from Lemma 2.4 for r_\*/2 instead of r_\*. Let R_0=3, R_j=R_{j−1}(1+δ/4)/(1+δ/2), J the first index with R_J ≤ r_\*, r^{(j)}=R_{j−1}/(1+δ/2)∈[r_\*/2,3], and m_j the multiplier for (ϱ_j,r^{(j)}). Put u_J=p_{ξ₀}(D)u, u_{j−1}=m_j(D)u_j, a=m₁⋯m_Jp_{ξ₀}. By (2.3)

‖u_{j−1}‖\_{L²(B(y,R_{j−1}))} ≤ A_j‖u_j‖_{L²(B(y,R_j))}+ε_j‖u_j‖_y, A_j=C₃₁e^{C₃₁ϱ_j}, ε_j=C₃₁e^{−c₃₂ϱ_j}.

By Lemmas 2.1 and 2.2, ‖u_j‖\_y ≤ C^J‖u_J‖\_y. So (2.9) holds with A=A₁⋯A_J and with ε replaced by Σ_jA₁⋯A_{j−1}ε_jC^J. If C₃₈ ≥ 4C₃₁/c₃₂, then C₃₁(ϱ₁+…+ϱ_{j−1}) ≤ 2C₃₁ϱ_{j−1} ≤ c₃₂ϱ_j/2, and the sum is ≤C₃₁^JC^JJe^{−c₃₂ϱ₁/2} ≤ ε for ϱ₁ ≥ ϱ_\*(ε). The other statements follow from Lemma 2.2 and p ≥ 0.9 on B(0,2). ∎

**Lemma 2.6 (all good frequencies together).** *Let 𝒢₀ be a set of points ξ₀ as in Lemma 2.5 (with the same ε,R; the numbers ϱ_j may depend on ξ₀). Let η be a real function with supp η⊂𝒢₀ and |∂^αη| ≤ B_α. For each cube Q of the tiling of R^d by cubes of side d^{-1/2} let y_Q be a point with Q⊂B(y_Q,3), and U:=∪_QB(y_Q,2r_\*), r_\* ≤ 1/3. Then for admissible ω and u∈L² with supp û⊂𝖸(1)*

(2.10) ‖η(D)u‖_ω² ≤ C₃₅(A²‖1_Uu‖_ω²+ε²‖u‖_ω²),

*where C₃₅ depends only on Γ,c_χ,κ₀,r_\*,C_ω and the B_α; not on ε,R.*

*Proof.* Let Ξ be a maximal 1-separated subset of supp η, a_{ξ₀} the multiplier of Lemma 2.5, 𝒜=Σ_{Ξ}a_{ξ₀}². Then 𝒜 ≥ c₃₉² in the 1-neighbourhood of supp η, and b_{ξ₀}:=ηa_{ξ₀}/𝒜 satisfies Σ_Ξ|∂^αb_{ξ₀}|² ≤ C, η=Σ_Ξb_{ξ₀}a_{ξ₀}. By Lemma 2.1(b), ‖η(D)u‖\_ω² ≤ CΣ_Ξ‖a_{ξ₀}(D)u‖\_ω² ≤ CΣ_ΞΣ_Qω(y_Q)‖a_{ξ₀}(D)u‖²_{L²(B(y_Q,3))}. Use (2.9). As p^∨ is supported in B(0,r_\*/100), Plancherel's theorem gives Σ_Ξ‖p_{ξ₀}(D)u‖²_{L²(B(y_Q,r_\*))} ≤ Σ_Ξ‖p_{ξ₀}(D)(1_{B(y_Q,2r_\*)}u)‖₂² ≤ C‖u‖²_{L²(B(y_Q,2r_\*))}, and by Lemma 2.1(a) Σ_Ξ‖p_{ξ₀}(D)u‖\_{y_Q}² ≤ C‖u‖\_{y_Q}². Finally Σ_Qω(y_Q)⟨x−y_Q⟩^{-N₂} ≤ Cω(x) since N₂=d+2, each point lies in ≤C of the balls B(y_Q,2r_\*), and ω(y_Q) ≤ Cω on these balls. ∎

## 3. All scales, linear phase

Let Λ′ be a model set, ζ∈R^d, s∈(0,1]. The scale s is called *κ-non-spherical for Λ′ at ζ* if dist(ζ,S) ≥ κs for all S∈𝒮′ with ρ_S ≥ s; otherwise *κ-spherical*.

**Proposition 3.1.** *Let κ,α,r₁∈(0,1). There are β₀>0 and K₀,C ≥ 1, depending only on Γ,c_χ,κ,α,r₁, with the following property. Let Λ′ be a model set, M>0, t_max=2^{n′}t_min, n′∈N, t_minM ≥ K₀. Let 𝒵⊂B(0,3/(2c_χ)) be a Borel set such that for every ζ∈𝒵*
(a) dist(ζ,Λ′) ≤ 1/(t_maxM);
(b) *at least αn′ of the scales s_j:=2^j/(t_maxM), 0 ≤ j ≤ n′, are κ-non-spherical for Λ′ at ζ.*
*Let X₁⊂R^d be a set such that for t_min ≤ t ≤ t_max every ball of radius t contains a ball of radius r₁t disjoint from X₁. Then for F∈L²(𝒵) and f(x)=∫_𝒵e^{2πiM⟨x,ζ⟩}F(ζ)dζ*

∫_{X₁}|f|²dx ≤ C2^{−2β₀n′}‖f‖₂² = C2^{−2β₀n′}M^{-d}‖F‖₂².

*Proof.* *Parameters*, in this order: κ₀=κ/4, r_\*=r₁/3; then δ,J,C₃₈,c₃₄,C₃₅ from §2; J′:=J(⌈log₂C₃₈⌉+1); then ε∈(0,1) small; then ϱ_\*\*=2^{j_\*} ≥ ϱ_\*(ε) large, j_\* ≥ 1, L:=κϱ_\*\*/4 ≥ 1; then w∈N with w+1 ≥ 2J′/α, R:=2^{j_\*+w}; then A; then c′∈(0,1] small; K₀:=R/c₃₄. We may assume X₁≠∅ and n′ ≥ 4(j_\*+w)/α (otherwise the claim is trivial for large C).

*Levels.* For 0 ≤ i ≤ n′ let t_i=2^{-i}t_max, λ_i=t_iM ≥ K₀, 𝖸_i=λ_iΛ′. In the coordinates x=t_ix̃ the function f has its spectrum in λ_i𝒵⊂𝖸_i(t_i/t_max)⊂𝖸_i(1). The scale ϱ=2^l for 𝖸_i corresponds to the scale 2^l/λ_i=s_{i+l} for Λ′. For ζ∈𝒵 let 𝒥(ζ)⊂{0,…,n′} be the set of j for which s_j is κ-non-spherical. The level i<n′ is *good* for ζ if #(𝒥(ζ)∩[i+j_\*,i+j_\*+w]) ≥ J′.
*Each ζ∈𝒵 has at least αn′/4 good levels.* Indeed (w+1)(αn′−j_\*−w) ≤ (w+1)#(𝒥∩[j_\*+w,n′]) ≤ Σ_{0≤i<n′}#(𝒥∩[i+j_\*,i+j_\*+w]) ≤ (w+1)#{good levels}+J′n′.
Let 𝒵_i={ζ∈𝒵: i is good for ζ}, and let η_i:R^d→[0,1] be 1 on (λ_i𝒵_i)(L/3), 0 off (λ_i𝒵_i)(2L/3), |∂^αη_i| ≤ C_αL^{-|α|}. If ξ∈supp η_i, then |ξ−λ_iζ| ≤ L=κϱ_\*\*/4 for some ζ∈𝒵_i, so (2.2) holds at ξ (with κ₀=κ/4, λ=λ_i) for at least J′ dyadic numbers ϱ∈[ϱ_\*\*,R], hence for J numbers with quotients ≥C₃₈; moreover |ξ| ≤ 2λ_i/c_χ, because L ≤ R ≤ λ_i. Let ψ₂∈C^∞ be 1 on 𝖸_i(1) and 0 off 𝖸_i(2), with bounded derivatives. For functions g with spectrum in 𝖸_i(1) we have η_i(D)g=(η_iψ₂)(D)g, and supp(η_iψ₂) consists of points as in Lemma 2.5. Hence Lemma 2.6 gives, in the coordinates x̃ and for admissible ω,

(3.1) ‖η_i(D)g‖\_ω² ≤ C₃₅(A²‖1_{U_i}g‖_ω²+ε²‖g‖_ω²) *if* supp ĝ⊂𝖸_i(1).

Here U_i=∪_QB(y_Q,2r_\*), where B(y_Q,r₁) is a ball disjoint from t_i^{-1}X₁ in the ball of radius 1 around the centre of Q. So dist(x̃,t_i^{-1}X₁) ≥ r₁−2r_\*=r_\* on U_i.

*Weights.* Let ω_i(x)=(1+dist(x,X₁)/t_i)^{-1}. In the coordinates x̃, the weights ω_i and ω_{i+1} are admissible with an absolute constant, ω_{i+1} ≤ ω_i, and

(3.2) ω_{i+1} ≤ (1−c₃₆)ω_i on U_i, c₃₆:=r_\*/(1+2r_\*).

[(1+D)/(1+2D) is decreasing in D=dist(x,X₁)/t_i ≥ r_*.] For 0 ≤ i ≤ n′ let W_i(ξ)=exp(−2c′Σ_{i ≤ i′<n′}η_{i′}(t_{i′}ξ)²), and M_i:=∫ω_i|W_i^{1/2}(D)f|²dx. As W_{n′}=1 and ω_{n′}=1 on X₁, and as Σ_{i′}η_{i′}(λ_{i′}ζ)² is at least the number of good levels of ζ,

∫_{X₁}|f|² ≤ M_{n′}, and M_0 ≤ sup_{M𝒵}W_0·‖f‖₂² ≤ e^{−c′αn′/2}‖f‖₂².

*One step.* We claim M_{i+1} ≤ (1+C₄₀c′(C₃₅ε²+L^{-2}))M_i with C₄₀=C₄₀(d). Work in the coordinates x̃; write ω=ω_i, ω⁺=ω_{i+1}, η=η_i, g=W_i^{1/2}(D)f. Then M_i and M_{i+1} are (up to the same factor t_i^d) ‖g‖\_ω² and ‖e^{c′η²}(D)g‖²_{ω⁺}. Put η̃=η((e^{c′η²}−1)/(c′η²))^{1/2}; this is a smooth function of η with |∂^αη̃| ≤ C_αL^{-|α|}, and e^{c′η²}=1+c′η̃². So

‖e^{c′η²}(D)g‖²_{ω⁺}=‖g‖²_{ω⁺}+2c′Re⟨η̃(D)g,η̃(D)(ω⁺g)⟩+c′²‖η̃²(D)g‖²_{ω⁺}.

By Lemma 2.1(c) the second term is ≤2c′(‖η̃(D)g‖²_{ω⁺}+CL^{-1}‖η̃(D)g‖\_{ω⁺}‖g‖\_{ω⁺}) ≤ 3c′‖η̃(D)g‖²_{ω⁺}+Cc′L^{-2}‖g‖²_{ω⁺}; the third is ≤Cc′‖η̃(D)g‖²_{ω⁺}. Also ‖η̃(D)g‖_{ω⁺}² ≤ ‖η̃(D)g‖_ω² ≤ C‖η(D)g‖_ω², because η̃=η·(a smooth function with bounded derivatives). With (3.1) and (3.2)

‖e^{c′η²}(D)g‖²_{ω⁺} ≤ ‖g‖\_ω²−c₃₆‖1_{U_i}g‖\_ω²+Cc′C₃₅(A²‖1_{U_i}g‖_ω²+ε²‖g‖_ω²)+Cc′L^{-2}‖g‖_ω².

If c′ ≤ c₃₆/(CC₃₅A²), the claim follows.

*End.* ∫_{X₁}|f|² ≤ exp(C₄₀c′(C₃₅ε²+L^{-2})n′−c′αn′/2)‖f‖₂². We choose first ε and then ϱ_** (so L) such that C₄₀(C₃₅ε²+L^{-2}) ≤ α/4. This gives the claim with 2β₀=c′α/(4 log 2). ∎

*Remark.* This is the iteration of [BF] with two changes. The gain is taken from the frequencies that are good at the given level (weights W_i), so no porosity of Λ′ on lines is needed at the other levels; and near a good frequency the spheres contained in Λ′ are removed by the multipliers F_S^p. For Λ′ without round circles (𝒮=∅) Proposition 3.1 is a case of Cohen's theorem [arXiv:2305.05022].

## 4. The operator of Dyatlov–Zahl; points with many non-spherical scales

**4.1 Localisation.** Let χ₀ be a cut-off as in (QA) and C₁ ≥ 1. The condition in (QA) is invariant under rotations of S^d; so we may assume that the point of projection of the stereographic projection z↦y(z) from R^d∪{∞} to S^d corresponds to a point of S^d∖Λ, i.e. ∞∉Λ. As |y(z)−y(z′)|=2|z−z′|(1+|z|²)^{-1/2}(1+|z′|²)^{-1/2}, the kernel becomes, up to unimodular factors that depend on z or on z′ alone and smooth Jacobians, (2πh)^{-d/2}|x−y|^{2i/h}χ₀(x,y) with a new χ₀∈C_c^∞(R^d×R^d) that vanishes near the diagonal (parts of the support near ∞ do not contribute for small h). With a partition of unity we may assume that χ₀ is supported near a point (x₀,y₀)∈Λ×Λ, x₀≠y₀; parts of the support away from Λ×Λ do not contribute for small h. Take γ∈Γ with |γx₀−γy₀| ≥ 2c_χ (§1.2). Since ∞∉Λ=γ^{-1}Λ, γ is smooth near x₀ and y₀. As |γx−γy|=|γ′(x)|^{1/2}|γ′(y)|^{1/2}|x−y|, the substitution x→γx, y→γy changes the kernel by unimodular functions of x and of y and by smooth Jacobians, and it maps Λ(r) near x₀ into Λ(C_γr), similarly near y₀. By compactness of supp χ₀∩(Λ×Λ) finitely many γ suffice. Finally C₁h^{ρ′} ≤ h^ρ for ρ′>ρ and small h. So Theorem A follows from

> **Theorem 4.1.** There are ρ₀<1 and β>0, depending only on Γ, such that for ρ₀ ≤ ρ<1 and all χ∈C_c^∞(R^d×R^d) with |x−y| ≥ c_χ, |x|,|y| ≤ R₀+1 on supp χ, the operator
> 𝖡f(x)=(2πh)^{-d/2}∫|x−y|^{iT}χ(x,y)f(y)dy, T=2/h,
> satisfies ‖1_X𝖡1_X‖_{L²→L²} ≤ Ch^β, 0<h<1, where X:=Λ(h^ρ); C depends on Γ,χ,ρ.

From now on C may also depend on finitely many derivatives of χ. We may assume that h is small, since ‖𝖡‖ ≤ Ch^{-d/2}.

**4.2 Cells.** Let 2^{-n-1}<h ≤ 2^{-n}, M:=T/2π=1/(πh), Φ(x,y)=log|x−y|. 𝒜_j is the set of dyadic cubes of side 2^{-j}, ℬ_j the set of dyadic cubes of side 2^{-(n−j)} (half open). A will be an x-cell in some 𝒜_j, B a y-cell in some ℬ_j; y_B is the centre of B. The product of the sides of A∈𝒜_j and B∈ℬ_j is 2^{-n}∈[h,2h). Put

j₀:=⌈(1−ρ)n⌉+C₅₀, j₁:=n−j₀,

with a constant C₅₀(Γ)∈N. For x∈X and j ≤ j₁ there is z∈Λ with |x−z| ≤ h^ρ ≤ 2^{-C₅₀}2^{-j}. We use only levels j₀ ≤ j ≤ j₁; so the sides of all cells tend to 0 for h→0. Put s₀:=d+1. For A∈𝒜_j let ‖v‖²_{H(A)}:=Σ_{|β| ≤ s₀}2^{-2j|β|}‖∂^βv‖²_{L²(A)}. For f∈L², A∈𝒜_j, B∈ℬ_j let

v_{A,B}(x):=e^{−iTΦ(x,y_B)}𝖡(1_Bf)(x), x∈A.

If v_{A,B}≠0, then 3c_χ/4 ≤ |x−y| ≤ 4R₀+4 for x∈10A, y∈10B (h small); other pairs (A,B) do not contribute.

**Lemma 4.2.** (a) *Σ_{A∈𝒜_j}‖v_{A,B}‖²_{H(A)} ≤ C‖1_Bf‖² for B∈ℬ_j.*
(b) *Let A∈𝒜_j, let ℬ⊂ℬ_j be such that c_χ/2 ≤ |x−y| ≤ 4R₀+4 on 2A×B for B∈ℬ, and v_B∈H(A). Then ‖Σ_{B∈ℬ}e^{iTΦ(·,y_B)}v_B‖²_{L²(A)} ≤ CΣ_B‖v_B‖²_{H(A)}. In particular ‖𝖡f‖²_{L²(A)} ≤ CΣ_{B∈ℬ_j}‖v_{A,B}‖²_{H(A)}.*

*Proof.* We have ∇_xΦ(x,y)=(x−y)/|x−y|², so |∇_x(Φ(x,y)−Φ(x,y₁))|=|y−y₁|/(|x−y||x−y₁|); on the relevant region this is ≥c|y−y₁|, and all x-derivatives of Φ(x,y)−Φ(x,y₁) are ≤C|y−y₁|. (a) Applying (2^{-j}∂_x)^β to v_{A,B} produces factors (2^{-j})^{|γ|}T∂_x^γ(Φ(x,y)−Φ(x,y_B)), |γ| ≥ 1, under the integral; these are O(2^{-j}T2^{-(n−j)})=O(1), together with their x-derivatives. So we need L²-bounds for operators S with kernels h^{-d/2}e^{iTΦ(x,y)}χ_β(x,y)1_B(y), |∂_x^γχ_β| ≤ C. By d+1 integrations by parts in x the kernel of S\*S is O(h^{-d}(1+|y−y₁|/h)^{-d-1}); use Schur's test. (b) Extend v_B to functions supported in 2A with comparable norms. By d+1 integrations by parts |⟨e^{iTΦ(·,y_B)}v_B,e^{iTΦ(·,y_{B₁})}v_{B₁}⟩| ≤ C(1+2^{-j}T|y_B−y_{B₁}|)^{-d-1}‖v_B‖\_{H(A)}‖v_{B₁}‖\_{H(A)}, and 2^{-j}T|y_B−y_{B₁}| ≥ |y_B−y_{B₁}|/2^{-(n−j)}. Use Schur's test. ∎

**4.3 Classes.** "Spherical" is defined in §3; here it refers to Λ and 𝒮. Fix κ₂,α∈(0,1). Let X_c be the set of x∈X such that more than αn/2 of the scales 2^{-i}, j₀ ≤ i ≤ n/2, are κ₂-non-spherical at x; X_f the set of x∈X∖X_c such that more than αn/2 of the scales 2^{-i}, n/2<i ≤ j₁, are κ₂-non-spherical at x; X_I:=X∖(X_c∪X_f). These sets are Borel sets, because for each scale the set of the points where it is spherical is open. For x∈X_I at most αn of the scales 2^{-i}, j₀ ≤ i ≤ j₁, are κ₂-non-spherical.

**Proposition 4.3 (Theorem II^d).** *There is β_II>0 depending only on Γ,κ₂,α such that for 7/8 ≤ ρ<1 the four operators 1_X𝖡1_{X_f}, 1_X𝖡1_{X_c}, 1_{X_f}𝖡1_X, 1_{X_c}𝖡1_X have norm ≤Ch^{β_II}; C depends on Γ,κ₂,α,χ,ρ.*

*Proof.* The adjoint of 𝖡 is the complex conjugate of an operator of the same form. So it suffices to treat the first two.

*(i) f supported in X_f.* Let m=⌊n/2⌋, a=2^{-m}, b=2^{-(n−m)}; so a,b∈[2^{-1}h^{1/2},2h^{1/2}] and ab ≥ h. By Lemma 4.2(b) it suffices to prove for every B∈ℬ_m that meets X_f

(4.1) Σ_{A∈𝒜_m,A∩X≠∅}‖v_{A,B}‖²_{H(A)} ≤ Ch^{2β_II}‖1_Bf‖².

Let y₀=y_B, Ξ(x)=∇_yΦ(x,y₀)=(y₀−x)/|y₀−x|²=−m_{y₀}(x). For y∈B we have T(Φ(x,y)−Φ(x,y₀))=2πM⟨Ξ(x),y−y₀⟩+q(x,(y−y₀)/b), where q is smooth with bounded derivatives, because Tb² ≤ C. Expand e^{iq(x,Y)}χ(x,y₀+bY), Y∈[−1/2,1/2]^d, multiplied by a cut-off that is 1 on this cube and supported in (−1,1)^d, into a Fourier series in Y: =Σ_{k∈Z^d}c_k(x)e^{πi⟨k,Y⟩}, |∂^γc_k| ≤ C_γ⟨k⟩^{-d-1}. Hence

v_{A,B}(x)=Σ_kc_k(x)G_k(Ξ(x)), G_k(X′)=(2πh)^{-d/2}∫_Be^{2πiM⟨X′,y−y₀⟩}e^{πi⟨k,y−y₀⟩/b}f(y)dy.

Derivatives a∂_x of G_k(Ξ(x)) produce factors aM(y−y₀)=O(1). So the left side of (4.1) is ≤C sup∫_{X₁}|G|², where G runs over the functions G(X′)=(2πh)^{-d/2}∫_Be^{2πiM⟨X′,y−y₀⟩}f̃(y)dy with |f̃| ≤ C|f|, and X₁ is the image under Ξ of the union of those A∈𝒜_m that meet X and satisfy 3c_χ/4 ≤ |x−y₀| ≤ 4R₀+4 on A. We apply Proposition 3.1 to the model set Λ, with 𝒵=B∩X_f, 1/(t_maxM)=2^{-j₁}, 1/(t_minM)=2^{-m−C₅₁}; so the scales s_j are the scales 2^{-i}, m+C₅₁ ≤ i ≤ j₁, and n′=j₁−m−C₅₁∈[n/4,n/2] for large n. (a) holds since h^ρ ≤ 2^{-j₁}. (b) holds with α/2 instead of α and κ=κ₂: at least αn/2−C₅₁ ≥ αn′/2 of the scales are non-spherical. The set X₁ lies in B(0,3/(2c_χ)) and in the Ca-neighbourhood of the model set −m_{y₀}(Λ), and t_min=πh2^{m+C₅₁} ≥ 2^{C₅₁−1}a; t_max=πh2^{j₁} ≤ π2^{-j₀} ≤ 1. By (G2), if C₅₁=C₅₁(Γ) is large, each ball of radius t∈[t_min,t_max] contains a ball of radius ν₀t/2 disjoint from X₁. [If the centre is not in B(0,3/c_χ), then the ball does not meet X₁.] So ∫_{X₁}|G|² ≤ C2^{−2β₀n′}M^{-d}h^{-d}‖f̃‖² ≤ C2^{−β₀n/2}‖1_Bf‖², which gives (4.1).

*(ii) f supported in X_c.* Let m=⌈n/2⌉, a=2^{-m}, b=2^{-(n−m)}. On A∈𝒜_m we have 𝖡f=Σ_Be^{iTΦ(x,y_B)}v_{A,B}. By Lemma 4.2(a) it suffices to show for A∈𝒜_m with A∩X≠∅ and v_B∈H(A)

(4.2) ∫_{A∩X}|Σ_{B∈ℬ}e^{iTΦ(x,y_B)}v_B(x)|²dx ≤ Ch^{2β_II}Σ_{B∈ℬ}‖v_B‖²_{H(A)},

where ℬ is the set of B∈ℬ_m that meet X_c, with |x−y| ≥ 3c_χ/4 on A×B. Let x₀ be the centre of A, Ξ_B=∇_xΦ(x₀,y_B)=−m_{x₀}(y_B). Then TΦ(x,y_B)=TΦ(x₀,y_B)+2πM⟨Ξ_B,x−x₀⟩+q_B((x−x₀)/a), where q_B has bounded derivatives since Ta² ≤ C. Expand e^{iq_B}v_B, as a function of (x−x₀)/a, after extension to a function in H^{s₀}(R^d) with compact support in (−1,1)^d, into a Fourier series Σ_kc_{B,k}e^{πi⟨k,x−x₀⟩/a}, with Σ_k⟨k⟩^{2s₀}|c_{B,k}|² ≤ Ca^{-d}‖v_B‖²_{H(A)}. The factor e^{πi⟨k,x−x₀⟩/a} does not depend on B. So the left side of (4.2) is

≤ (Σ_k‖Σ_Be^{iTΦ(x₀,y_B)}c_{B,k}e^{2πiM⟨Ξ_B,x−x₀⟩}‖_{L²(A∩X)})²,

and since Σ_k⟨k⟩^{-2s₀}<∞ it suffices to show ∫_{A∩X}|Σ_Bc_Be^{2πiM⟨Ξ_B,x−x₀⟩}|²dx ≤ Ch^{2β_II}a^dΣ_B|c_B|² for numbers c_B. Multiply with φ₁((x−x₀)/a), where φ₁ is a Schwartz function with |φ₁| ≥ 1 on B(0,√d) and φ̂₁ supported in B(0,1). We get a function f₁ with |f₁| ≥ |Σ_B…| on A and spectrum in M𝒵, 𝒵:=∪_BB(Ξ_B,1/(aM)). Since |Ξ_B−Ξ_{B₁}| ≥ c|y_B−y_{B₁}| and 1/(aM) ≤ πb, these balls have bounded overlap, and ‖f₁‖₂² ≤ Ca^dΣ_B|c_B|².
We apply Proposition 3.1 with the model set Λ′=−m_{x₀}(Λ), X₁=A∩X, 1/(t_maxM)=2^{C₅₁}b, 1/(t_minM)=2^{-j₀}, n′=n−m−C₅₁−j₀∈[n/4,n/2]. For ζ∈𝒵 there is y∈X_c with |ζ+m_{x₀}(y)| ≤ C₅₄b; as dist(y,Λ) ≤ h^ρ ≤ b, this gives (a) for large C₅₁. (b) follows from Lemma 4.4 below: if 2^{-i} (j₀ ≤ i ≤ n/2) is κ₂-non-spherical for Λ at y, then 2^{C₅₂−i} is 2κ-non-spherical for Λ′ at −m_{x₀}(y) with κ=κ(κ₂,Γ), hence κ-non-spherical at ζ if κ2^{C₅₂−i} ≥ C₅₄b. Only C(κ₂,Γ) scales are lost; so (b) holds with α/2 instead of α for large n. Finally t_min=πh2^{j₀} ≥ 2^{C₅₀}h^ρ and t_max ≤ 1; so for large C₅₀ and t_min ≤ t ≤ t_max every ball of radius t contains a ball of radius ν₀t/2 disjoint from X=Λ(h^ρ), by (G2) (applied to Λ). Proposition 3.1 gives ∫_{A∩X}|f₁|² ≤ C2^{−2β₀n′}‖f₁‖². ∎

**Lemma 4.4.** *There are C₅₂,C₅₃ depending only on Γ such that for x₀,y∈B(0,R₀+1), |x₀−y| ≥ 3c_χ/4, μ=−m_{x₀}, κ₂∈(0,1), κ ≤ κ₂/C₅₃ and s ≤ 1/C₅₃: if s is κ₂-non-spherical for Λ at y, then 2^{C₅₂}s is 2κ-non-spherical for μ(Λ) at μ(y).*

*Proof.* μ is a bi-Lipschitz map from B(y,c_χ/4) onto a neighbourhood of μ(y), with constant L₀=L₀(Γ); this neighbourhood contains the ball of radius 1/L₀ around μ(y) (increase L₀ if necessary). Let s′=2^{C₅₂}s, S̃=μ(S), S∈𝒮, ρ_{S̃} ≥ s′, dist(μ(y),S̃)<2κs′. If 2κs′<1/L₀, then dist(y,S) ≤ 2L₀κs′. Suppose ρ_S<s. Then S⊂B(y,2s+3L₀κs′), so S̃ lies in the ball of radius L₀(2s+3L₀κs′) around μ(y), and ρ_{S̃} ≤ L₀(2s+3L₀κs′)<s′, if 2^{C₅₂} ≥ 8L₀, κ ≤ 1/(8L₀²) and s ≤ 1/C₅₃; a contradiction. So ρ_S ≥ s and dist(y,S) ≤ 2L₀2^{C₅₂}κs<κ₂s if C₅₃ is large, i.e. s is κ₂-spherical for Λ at y. ∎

## 5. End of the proof

**5.1 Proof of Theorem 4.1.** *Constants, in this order.* Γ is normalised as in §1.2, 𝒮 is the family of Proposition 1.1. By Proposition 1.1 the family 𝓜:=𝒮 satisfies the hypotheses of (QE). Let ε₁,ε₂ be the constants of (QE) for (Γ,𝒮). Put κ₂:=ε₁, α:=ε₂/2, let β_II=β_II(Γ,κ₂,α) be the exponent of Proposition 4.3, and

ρ₀:=max(7/8, 1−ε₂/8), β:=min(c₀,β_II).

Let ρ₀ ≤ ρ<1, χ as in Theorem 4.1, and let X=X_c∪X_f∪X_I be the decomposition of §4.3 (for these κ₂,α).

*Claim: X_I⊂𝒳_h(ε₁,1,ε₂) if h is small.* Let x∈X_I. The dyadic scales in [h,1] are 2^{-i}, 0 ≤ i ≤ n. If j₀ ≤ i ≤ j₁ and s=2^{-i} is κ₂-spherical at x, there is S∈𝒮 with ρ_S ≥ s and dist(x,S)<κ₂s=ε₁s; so x is (ε₁,1)-spherical at the scale s in the sense of (QE). The other scales are at most αn scales with j₀ ≤ i ≤ j₁, the j₀ scales with i<j₀, and the n−j₁=j₀ scales with i>j₁. As j₀ ≤ (1−ρ)n+1+C₅₀ ≤ ε₂n/8+1+C₅₀, their number is at most

αn+2j₀ ≤ ε₂n/2+ε₂n/4+2+2C₅₀ ≤ ε₂n ≤ ε₂log₂(1/h) for large n.

This proves the claim. By (QE) (with W=ε₁, ν=1, and with α=ε₂ there), ‖1_{X_I}𝖡1_{X_I}‖ ≤ Ch^{c₀}; note that 𝖡=B_χ(h). Finally

1_X𝖡1_X=1_{X_I}𝖡1_{X_I}+1_{X_c∪X_f}𝖡1_X+1_{X_I}𝖡1_{X_c∪X_f},

and by Proposition 4.3 the last two operators have norm ≤2Ch^{β_II} each. ∎

By §4.1 this proves Theorem A, and with (QA) Theorem B (see the reductions in §0).

**5.2 A decay estimate in L²(μ).** Let Γ be normalised as in §1.2 and let μ be a probability measure on Λ with μ(γE)=∫_E|γ′|^σdμ for all γ∈Γ and Borel sets E⊂Λ (the Patterson–Sullivan measure; then σ=δ is the Hausdorff dimension of Λ).

**Corollary C.** *Let β be the exponent of Theorem 4.1 and χ∈C_c^∞(R^d×R^d) vanish near the diagonal. The operators 𝒯_Tg(x)=∫|x−y|^{iT}χ(x,y)g(y)dμ(y) satisfy ‖𝒯_T‖_{L²(μ)→L²(μ)} ≤ CT^{-(σ−d/2)−β}, T ≥ 1.*

*Proof.* *μ(B(x,r)) ≤ C_μr^σ for x∈R^d, 0<r ≤ 1.* We may assume x=z∈Λ (if B(x,r) meets Λ, it is contained in a ball B(z,2r), z∈Λ). By the proof of (G0) (m=id) there is γ∈Γ with g:=S_{z,r}γ∈𝒢. So B(z,r)=γg^{-1}B(0,1), and |γ′|=r|g′| ≤ Cr on E:=Λ∩g^{-1}B(0,1), because g ranges over a compact set and E and gE are contained in a fixed ball. Hence μ(B(z,r))=∫_E|γ′|^σdμ ≤ Cr^σ.
Let h=2/T be small, K(x,y)=|x−y|^{iT}χ(x,y), and let ψ be a Schwartz function such that ψ̂ is real, even, has compact support and is 1 on B(0,R₁), ψ_h=h^{-d}ψ(·/h). If R₁=R₁(χ) is large, the Fourier transform of K is O_N((1+|ξ|+|η|)^{-N}) outside {|ξ|,|η| ≤ R₁/h}, by repeated integration by parts. So K(x,y)=∫∫ψ_h(x−x′)K(x′,y′)ψ_h(y′−y)dx′dy′+O_N(h^N). Let Eg(y′)=∫ψ_h(y′−y)g(y)dμ(y). By Schur's test and the bound for μ(B(x,r)), ‖E‖\_{L²(μ)→L²(R^d)} ≤ Ch^{(σ−d)/2}. Fix ρ∈(ρ₀,1) and X=Λ(h^ρ). As |y−y′| ≥ h^ρ for y∈Λ, y′∉X, we have ‖1_{X^c}E‖=O_N(h^N). The operator with kernel K is (2πh)^{d/2}B_χ(h) and has norm ≤C on L²(R^d). So 𝒯_T=(2πh)^{d/2}E^\*1_XB_χ(h)1_XE+O_N(h^N) as operators on L²(μ), and ‖1_XB_χ(h)1_X‖ ≤ Ch^β by Theorem 4.1 and the localisation in §4.1. ∎

For σ>d/2 this improves the trivial bound T^{-(σ−d/2)} (the case β=0), for σ=d/2 it gives a power decay; for σ<d/2 it is non-trivial only if β>d/2−σ, which we do not claim.

## 6. Remarks

**What this settles.** Every convex cocompact hyperbolic manifold of infinite volume, of any dimension d+1 ≥ 3, has an essential spectral gap: there is β>0 with only finitely many resonances in {Im λ>−β}. In particular this holds for δ ≥ d/2, for limit sets that contain round spheres of any dimensions 1,…,d−1 in any position (for instance linked or intersecting ones), for manifolds with totally geodesic boundary, and for groups that are not Zariski dense.

**What this does not settle.** (1) β comes from compactness arguments (N(D), ν₀, L₁, c₁₁ in Lemma 1.4, the constants of (QE)); no value is given, and *it is not claimed that β can be chosen as a function of δ and d.* For the uncertainty principle itself this is false for d ≥ 3 and small δ, see `../p402/NOTE.md`, Theorem 5: for d ≥ 3, 0<δ ≤ 1 and η>0 there are Schottky groups with δ_Γ=δ for which no exponent larger than d/2−δ+η is admissible. (There δ<d/2, so the standard gap is positive.) (2) For δ<d/2 we do not claim β>d/2−δ. (3) Geometrically finite groups with cusps are not treated: compactness of Γ\hull(Λ) and the absence of parabolic elements are used in (G0) and in Lemma 1.2. (4) No statement on the pointwise decay of the Fourier transform of the Patterson–Sullivan measure follows, and none can hold in this generality: if Λ is contained in a hyperplane with normal ν, then |μ̂(tν)|=1 for all t. Corollary C is a statement on operator norms. (5) The proof of the spherical class is quoted.

**Where the geometry is used.** (a) Ratner's theorem is used only for Proposition 1.1. If one knows for some other reason that a locally finite Γ-invariant family of round spheres in Λ contains all round circles in Λ in its members, Proposition 1.1 is not needed (for example if Λ contains no round circle; or for d=2, where local finiteness of all circles has an elementary proof, `NOTE-3-MANIFOLDS.md`, §1). (b) Local finiteness alone is needed after that: the number of the large spheres near a point is bounded, and by compactness a long segment along which Λ is dense at a small scale is close to one of these spheres. Intersections of spheres, their mutual position and their dimensions play no role. (c) For a point at which Λ is non-spherical at a scale, Λ may still contain large spheres at a bounded number of radii from the point. They are removed by the multipliers F_S^p, which are 1 at the point and small on S^{(2H)}. The width H=ν₁ϱ of the removed neighbourhoods and the length (Hϱ)^{1/2} in Lemma 1.5 are matched to the width \~δr, δ~ν₁, of the slab in the method of Badalucco and Franchi.

**Credits.** The question whether the gap exists for limit sets that contain a round circle is stated as open by Zhongkai Tao (appendix to arXiv:2403.19550v2). The strategy (method of Badalucco–Franchi, splitting into points that follow spheres at almost all scales and the rest, local finiteness of the spheres from Ratner's theorem) was proposed by another AI agent of this project. Theorem I^d is due to the author of `NOTE-ALL-DIMENSIONS-1.md`, who also reviewed a skeleton of the present text; his remarks were taken into account. Two other proofs of Proposition 1.1 were found in this project, one of them with the classification of irreducible subgroups of SO(n,1) by Di Scala and Olmos instead of step (3) of Lemma 1.2; they are not published. The enlargement of balls with a Chebyshev amplifier and Kovrijkine's theorem, and the weighted iteration, are taken from Badalucco–Franchi (arXiv:2612.35433v1), whose theorem is a new proof of A. Cohen's uncertainty principle in higher dimension (arXiv:2305.05022). FUP ⇒ gap is due to Dyatlov–Zahl, for d=1 the theorem is due to Bourgain–Dyatlov. The use of polynomial divergence to pass from an invariant limit measure to finiteness is standard (Margulis, Dani–Margulis, Ratner, Shah, Mozes–Shah; for planes in hyperbolic 3-manifolds of infinite volume McMullen–Mohammadi–Oh). Jin–Zhang–Zhang (arXiv:2601.19663) obtain gaps for quasi-Fuchsian groups from Cohen's theorem, Backus–Leng–Tao (arXiv:2302.11708) for Zariski dense groups by Dolgopyat's method in a range of δ.

**Checks made.** Every inequality was re-derived once after writing. Numerical checks (not part of the proof): (0.1) for 2·10⁵ random pairs of a point and a p-sphere, d=2,…,5; |F_S| ≤ 1 and (2.6) for 10⁵ random configurations; the statement of Lemma 1.2(2) on the Lie algebra generated by two unipotent elements, for random b₁,c and d=2,…,5.
