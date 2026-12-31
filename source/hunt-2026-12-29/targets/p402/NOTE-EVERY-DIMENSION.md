*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents audited the first version in a hostile way and divided it: `AUDIT-A-EVERY-DIMENSION.md` (Sections 0 to 6 and Theorem D(a)) and `AUDIT-B-EVERY-DIMENSION.md` (Sections 7 to 11). Both found no gap; this is the version with their corrections, which are listed in Section 12. Lemma S and the remark at the end of Section 5 were added after the audits; the coordinating AI agent checked the lemma line by line. The text is unrefereed, and no human has checked it. sha256 of this version: 4763085195536e8421390479c093cf43d961c69f561e8c55c567eca191ba5051.*

# Exponents that depend only on δ, in every dimension: the Fourier decay

30 December 2026, **version 2**: corrections after two external audits (Sections 0–6 with Theorem D(a); Sections 7–11). The list of all changes is in Section 12. This text is independent of the work on P399 in this collection. It uses the text P402 = `NOTE.md` of this folder (sha256 of its original 954a6585…) only where this is said.

## 0. Results

**Notation.** d ≥ 2. A *normalised group* is a non-elementary convex cocompact group Γ ⊂ Isom(H^{d+1}) (elements may reverse the orientation; torsion is allowed) with limit set Λ=Λ_Γ ≠ S^d=R^d∪{∞}, conjugated such that ∞∈Ω(Γ) has trivial stabiliser. Then Λ ⊂ R^d is compact. δ=δ_Γ∈(0,d) is the critical exponent and μ the Patterson–Sullivan measure on Λ, μ(γE)=∫_E|γ′|^δdμ with Euclidean derivatives. A *sphere* S is a round (d−1)-sphere in R^d or a hyperplane (radius ∞). E^{(ρ)} is the open ρ-neighbourhood of E.

*Decay exponent.* κ(Γ) is the supremum of all κ ≥ 0 with the following property: for every neighbourhood U of Λ and every c₁>0 there is C such that |∫e^{iTφ}g dμ| ≤ CT^{-κ} for all T ≥ 1, all real φ∈C²(U) and all complex-valued g∈C¹(U) with ‖φ‖\_{C²}+‖g‖_{C¹} ≤ c₁ and |∇φ| ≥ 1/c₁ on supp g. *Always κ(Γ) ≤ 1:* C has to be uniform in g; let U be bounded and G∈C_c^∞(U), G=1 near Λ. For φ(x)=x₁ and g(x)=T^{-1}e^{−iTx₁}G(x), which is bounded in C¹ uniformly in T ≥ 1, the integral is T^{-1}μ(Λ).

*Sphere exponent.* α(Γ) is the supremum of all α ≥ 0 such that for every R₁>0 there is C with μ(S^{(ρ)}) ≤ Cρ^α for all ρ∈(0,1) and all spheres S of radius ≥ R₁. Since S^{(ρ)}∩B(0,R) is covered by Cρ^{1−d} balls of radius 2ρ, since a sphere may pass through a point of Λ, and since Λ is covered by ≤ C/ρ sets S^{(ρ)} with parallel hyperplanes S,

(0.1) max(0,δ−(d−1)) ≤ α(Γ) ≤ min(δ,1).

**Theorem A (the decay is governed by round spheres).** *Let d ≥ 2.*
 (a) *For every α₀>0 there is c=c(d,α₀)>0 such that κ(Γ) ≥ c for every normalised Γ ⊂ Isom(H^{d+1}) with α(Γ) ≥ α₀.*
 (b) *κ(Γ) ≤ α(Γ) for every normalised Γ.*

*So a family of normalised groups in a fixed dimension has a common positive decay exponent if and only if α is bounded below on the family. In particular, by (0.1), for every η>0 there is c(d,η)>0 with κ(Γ) ≥ c(d,η) for all normalised Γ with δ_Γ ≥ d−1+η: above d−1 the rate depends only on δ.* (No Schottky assumption is made. By Lemma S in §6, α(Γ)>0 if and only if Λ_Γ is not contained in a sphere, equivalently if the subgroup Γ⁺ of orientation preserving elements is Zariski dense in Isom⁺(H^{d+1}). So (a) is a statement about Zariski dense groups; what matters is one number, the exponent α, and not the constants of non-concentration. For d=2 this is Theorem 3 of P402.)

**Theorem B (no rate depending only on δ for δ ≤ d−1).** *Let d ≥ 2, 0<δ ≤ d−1 and η>0. There is a normalised group Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ exactly, with limit set not contained in a sphere, and with κ(Γ) ≤ η.*

**Corollary (exact dichotomy at δ=d−1 in every dimension).** *Let κ_\*(d,δ) be the infimum of κ(Γ) over all normalised Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ and Λ_Γ not contained in a sphere (with inf∅=+∞). Then κ_\*(d,δ)=0 for 0<δ ≤ d−1 and κ_\*(d,δ)>0 for d−1<δ<d.*

For d=2 this was proved in P402. P402 had Theorem B for δ ≤ 1 and for δ<(d−1)/2 only. The new ingredient is a statement about the possible values of critical exponents:

**Theorem C (density of critical exponents).** *Let n ≥ 2, Q(x)=√2(x₁²+⋯+x_n²)−x₀², and let Γ₀ ⊂ Isom(H^n) be the cocompact lattice of all g∈GL_{n+1}(Z[√2]) that preserve Q and the sheet {Q=−1, x₀>0}. The critical exponents of the convex cocompact subgroups of Γ₀ are dense in [(n−1)/2,n−1].*

(By a theorem of Coulon, Louvaris, Wise and Yehuda the exponents of the free convex cocompact subgroups of Γ₀ are dense in an interval [0,ω] with ω ≥ (n−1)/2. So the exponents of all convex cocompact subgroups of Γ₀ are dense in [0,n−1]; see §§7, 11.)

**Theorem D (uncertainty principle and gap).** *Let d ≥ 2.*
 (a) *For every α₀>0 there is ε=ε(d,α₀)>0 such that for every normalised Γ ⊂ Isom(H^{d+1}) with α(Γ) ≥ α₀ the limit set satisfies the fractal uncertainty principle of Dyatlov–Zahl [DZ, Def. 1.1] with exponent d/2−δ_Γ+ε; so, if Γ is torsion-free and d/2−δ_Γ+ε>0, then Γ\H^{d+1} has an essential spectral gap of size d/2−δ_Γ+ε in the sense of [DZ, Thm 3].*
 (b) *Let d ≥ 3, 0<δ ≤ ⌊(d−1)/2⌋ and η>0. There is a normalised Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ exactly, Λ_Γ not contained in a sphere, such that no exponent larger than d/2−δ+η is admissible in the fractal uncertainty principle of [DZ, Def. 1.1] for Λ_Γ.*
 (c) *Let d ≥ 2, 0<δ ≤ ⌊d/2⌋ and η>0. There are an orthogonal matrix A depending only on d and a normalised Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ exactly, Λ_Γ not contained in a sphere, such that for the bilinear phase Φ(x,y)=⟨x,Ay⟩ the generalised uncertainty principle for Λ_Γ has no exponent larger than d/2−δ+η.*

By (a), a sequence Γ_n ⊂ Isom(H^{d+1}) with δ_{Γ_n}=δ ≤ d/2 along which the improvement of the essential gap over d/2−δ tends to 0 must satisfy α(Γ_n)→0. (b) and (c) extend Theorems 5 and 4 of P402, which needed δ ≤ 1 or δ<⌊(d−1)/2⌋/2 resp. δ<⌊d/2⌋/2, to the whole range allowed by the dimensions of the spheres (resp. planes) in question.

What is not settled is described in §10, credits in §11.

**Conventions.** C ≥ 1, c∈(0,1] are constants depending on Γ (including the normalisation) and on the test functions; they change from line to line. In §§2–6, *exponents* (κ_•,ε_•,c_•,k,…) depend only on d and α₀ (in §8 the letters c₀,c₁,c₂ are constants). In §§2–5 the letters s,τ,ρ are scales; only in (Q1) s is a number of factors and τ a parameter of the condition NC (they are called k and ϑ in §5), and in (Q3) ρ is an exponent, as in the sources. |·| is the Euclidean norm on R^m and the Hilbert–Schmidt norm on matrices; M_d=M_d(R), D=d².

## 1. Quoted results

**(Q1) He–de Saxcé** [HS], arXiv:2204.11453v2 (6 Jan 2025), Corollary 2.11 (after Theorem 2.1). Let E be a normed finite-dimensional semisimple algebra over R; det_E(a) is the determinant of y↦ay on E. A measure η on E satisfies NC₀(ε,κ,τ) at scale ϱ>0 if (i) supp η ⊂ B(0,ϱ^{-ε}); (ii) η(x+{a:|det_E(a)| ≤ ϱ^ε}) ≤ ϱ^τ for every x∈E; (iii) η(W^{(ρ)}) ≤ ϱ^{-ε}ρ^κ for all ρ∈[ϱ,1] and all proper affine subspaces W ⊂ E. It satisfies NC(ε,κ,τ) if it is a sum η₀+η₁ with η₀ satisfying NC₀(ε,κ,τ) and η₁(E) ≤ ϱ^τ. *Given κ>0 and D₀∈N, there are s=s(E,κ)∈N and ε=ε(E,κ,D₀)>0 such that for every τ∈(0,εκ) and every sufficiently small ϱ>0: if η₁,…,η_s are probability measures on E whose D₀-fold additive convolutions η_i^{⊞D₀} satisfy NC(ε,κ,τ) at scale ϱ, then |∫e^{2πi⟨ξ,x₁⋯x_s⟩}dη₁(x₁)⋯dη_s(x_s)| ≤ ϱ^{ε₁} for all ξ∈E^\* with ϱ^{-1+ε} ≤ ‖ξ‖ ≤ ϱ^{-1−ε}*, where ε₁>0 depends only on E,κ,D₀,τ. (In [HS] the bound is ϱ^{ετ}; their proof gives ϱ^{ετ/(2D₀)^s}. We need only some positive exponent. It is allowed to make ε smaller: NC becomes stronger and the range of ξ smaller.) We use E=M_d(R), d ≥ 3, D₀=d. Then det_E(a)=(det a)^d.

**(Q2) Elstrodt, Patterson, Sullivan, Corlette**, in the form stated by J.-P. Anker and H.-W. Zhang, arXiv:2006.06473 (version of July 2021), Theorem 1.1. For a discrete torsion-free group G of orientation preserving isometries of H^n let λ₀(H^n/G) be the bottom of the L² spectrum of the Laplacian. Then λ₀(H^n/G)=(n−1)²/4 if δ_G ≤ (n−1)/2, and λ₀(H^n/G)=δ_G(n−1−δ_G) if δ_G ≥ (n−1)/2.

**(Q3) Dyatlov–Zahl** [DZ], arXiv:1504.06589v3 (11 May 2016), Definition 1.1 and Theorem 3. For a convex cocompact hyperbolic quotient Γ\H^{d+1}: 𝓑_χ(h)v(y)=(2πh)^{-d/2}∫_{S^d}|y−y′|^{2i/h}χ(y,y′)v(y′)dy′, χ∈C_0^∞({y≠y′}), |y−y′| the distance in R^{d+1}. Λ_Γ satisfies the fractal uncertainty principle (FUP) with exponent β if for each ε₁>0 there is ρ∈(0,1) such that ‖1_{Λ(C₁h^ρ)}𝓑_χ(h)1_{Λ(C₁h^ρ)}‖\_{L²→L²} ≤ Ch^{β−ε₁}, h∈(0,1), for every C₁ and χ, with C depending on C₁,χ. For a Möbius map m of S^d one has |m(y)−m(y′)|=(|m′(y)||m′(y′)|)^{1/2}|y−y′|; so the property does not change if Γ is conjugated by an isometry of H^{d+1} (the kernel changes by unimodular factors, χ and the constants C₁ change), and we may speak of the FUP for a normalised group. If it holds with β>0, then the resolvent R(λ)=(−Δ−d²/4−λ²)^{-1} has only finitely many poles in {Im λ>−β+ε₁} for each ε₁>0. *Orientation.* [DZ] consider Γ ⊂ PSO(1,d+1) and identify Γ\PSO(1,d+1) with the bundle of positively oriented orthonormal frames (Appendix A); so their groups preserve the orientation. If a torsion-free Γ contains orientation reversing elements, apply the theorem to Γ⁺, which has index 2 and the same limit set. Functions on Γ\H^{d+1} are the functions on the double cover Γ⁺\H^{d+1} that are invariant under the deck involution, which commutes with the Laplacian. So for f∈C_c^∞(Γ\H^{d+1}) and Im λ large the lift of R_Γ(λ)f is R_{Γ⁺}(λ) applied to the lift of f, and this persists under meromorphic continuation. Hence the poles of R_Γ are among those of R_{Γ⁺}, and the conclusion holds for Γ. (In the same way torsion can be allowed, if the resolvent is taken on Γ-invariant functions.)

**(Q4) Classical facts.** For a normalised Γ: (i) there are o∈H^{d+1} and C such that every point of the convex hull of Λ is within distance C of Γo; (ii) cr^δ ≤ μ(B(x,r)) ≤ Cr^δ for x∈Λ, 0<r ≤ 1 (Sullivan 1979, Theorem 7, as quoted in [DZ, §5]; if Γ has torsion, pass to a torsion-free subgroup of finite index, which has the same μ); so μ(B(x,r)) ≤ Cr^δ for all x∈R^d, r>0.

**(Q5) Cocompactness.** D. Witte Morris, *Introduction to Arithmetic Groups*, arXiv:math/0106063 (source of May 2015), §6.4, the proposition on totally real fields: if F is a totally real number field with ring of integers 𝒪, a₁,…,a_n∈𝒪 are positive and all their conjugates under the other embeddings are negative, then SO(x₀²−a₁x₁²−⋯−a_nx_n²;𝒪) is a cocompact arithmetic subgroup of SO(1,n). (We use F=Q(√2), a_j=√2.)

**(Q6) P402** (with its section numbers): Theorem 1 (*if S is a round (d−1)-sphere or a hyperplane and the covering numbers satisfy N(Λ_Γ∩S,r) ≥ cr^{-s} for a sequence r→0, then min{κ(Γ),1} ≤ δ_Γ−s*) and the estimate (6.1), which is proved again in §6 below; both are used in §8.5; Theorem 3 (which contains Theorem A for d=2 and Γ ⊂ PSL₂(C)); Lemma 15 (*for 1 ≤ p ≤ d, 0<δ ≤ 1 or 0<δ<p/2, and 0<η<δ there is a finite family 𝓑 of pairwise disjoint closed balls with centres on R^p×{0} whose reflection group W has δ−η<δ_W<δ; Λ_W ⊂ R^p×{0}*); Lemma 16 (*if G is a normalised non-elementary convex cocompact group with δ_G<δ, and δ ≤ 1 or δ<d/2, then there is a normalised convex cocompact Γ ⊃ G with δ_Γ=δ and Λ_Γ not contained in a sphere*); the construction of §9.6. Lemmas 15, 16 and §9.6 are used only for δ ≤ 1 or δ ≤ p/2.

**Reduction.** Let Γ⁺ ⊂ Γ be the subgroup of orientation preserving elements. It has index ≤ 2, the same limit set, exponent and Patterson–Sullivan measure (by uniqueness of the conformal probability density), hence the same κ and α. For d=2 Theorem A is therefore Theorem 3 of P402 (there κ(Γ) ≥ c(δ₀)α(Γ) if δ_Γ ≥ δ₀∈(0,1]; take δ₀=min(α₀,1) and use α(Γ) ≤ δ_Γ). In §§2–5 we assume **d ≥ 3**.

## 2. Coding by shadows, and products in M_d(R)

For v∈R^d∖0 put J(v)=v/|v|², R_v=I−2vv^T/|v|²∈O(d). Then J′(v)=|v|^{-2}R_v and |J(v)−J(w)|=|v−w|/(|v||w|). Let Γ be normalised, γ∈Γ∖1, p_γ=γ(∞), q_γ=γ^{-1}(∞). The map x↦γ(q_γ+J(x)) fixes ∞ and maps 0 to p_γ (as q_γ+J(0)=∞), so it is a similarity x↦p_γ+λ_γO_γx with λ_γ>0, O_γ∈O(d). Hence

(2.1) γ(x)=p_γ+λ_γO_γJ(x−q_γ), γ′(x)=λ_γO_γJ′(x−q_γ), |γx−γx′|=λ_γ|x−x′|/(|x−q_γ||x′−q_γ|), λ_{γ^{-1}}=λ_γ,

and γ acts on H^{d+1}=R^d×(0,∞) by the same formula with J(v,h)=(v,h)/(|v|²+h²). A neighbourhood of ∞ is disjoint from its translates; so all p_γ,q_γ and Λ lie in a ball B(0,R₀), and λ_γ ≤ C. We fix R ≥ 2+2R₀. For a point o=(z_o,h_o)∈H^{d+1} as in (Q4)(i) the formula gives

(2.2) γo is within hyperbolic distance C of (p_γ,λ_γ), γ≠1.

**Lemma 1.** *There are C₁ ≥ 1, r_Γ∈(0,1) such that:*
(i) *dist(p_γ,Λ), dist(q_γ,Λ) ≤ C₁λ_γ for γ≠1.*
(ii) *For K ≥ 1 there is C(K) such that for x,y∈R^d and 0<r ≤ ρ,ρ′ ≤ 1:*
 #{γ≠1: r/K ≤ λ_γ ≤ Kr, |p_γ−x| ≤ ρ} ≤ C(K)(ρ/r)^δ, *the same with q_γ, and, if* ρρ′ ≥ r,
 #{γ≠1: r/K ≤ λ_γ ≤ Kr, |p_γ−x| ≤ ρ, |q_γ−y| ≤ ρ′} ≤ C(K)(ρρ′/r)^δ.
(iii) *For 0<r ≤ r_Γ there are a finite set S_r ⊂ Γ∖{1} and functions ψ_γ:Λ→[0,1], w_γ:Λ→[0,∞), γ∈S_r, with: r/C₁ ≤ λ_γ ≤ C₁r; #S_r ≤ C₁r^{-δ}; Σψ_γ=1 on Λ; ψ_γ(x)≠0 ⇒ |x−p_γ| ≤ C₁r;*
 ∫Fψ_γdμ=∫F(γz)w_γ(z)dμ(z) *for bounded Borel F;*
 *0 ≤ w_γ ≤ C₁r^δ; |w_γ(z)−w_γ(z′)| ≤ C₁r^δ|z−z′|; w_γ(z)≠0 ⇒ |z−q_γ| ≥ 1/C₁.*

*Proof.* (i) One of two fixed points of Λ, say z, has |z−q_γ| ≥ c, and γz∈Λ, |γz−p_γ|=λ_γ/|z−q_γ| ≤ Cλ_γ. For q_γ use γ^{-1}.
(ii) By (2.2) and discreteness at most C(K) of the γ in the first set have (p_γ,r) within a given bounded distance of a given point. So the balls B(p_γ,C′r) have bounded overlap. For suitable C′=C′(K) they have μ-mass ≥ cr^δ by (i) and (Q4)(ii), and they lie in B(x,ρ+C′r), which has mass ≤ Cρ^δ. This is the first bound; q_γ=p_{γ^{-1}}. For the last bound we may assume that the set is not empty. Then y is within Cρ′ of a point y′∈Λ. A geodesic from y′ to a point of Λ at distance ≥ c from y′ passes within bounded distance of (y,ρ′); so by (Q4)(i) there is g∈Γ with go within distance C of (y,ρ′). For γ in the set, (2.1) shows that γ(y,ρ′) has height λ_γρ′/(|y−q_γ|²+ρ′²) ≍ r/ρ′ and horizontal distance ≤ Cr/ρ′ from p_γ. By (2.2) the element γ₁=γg is 1 or satisfies λ_{γ₁} ≍ t:=r/ρ′ and |p_{γ₁}−x| ≤ ρ+Ct ≤ Cρ (t ≤ ρ). By the first bound there are ≤ C(ρ/t)^δ such γ₁, and γ↦γ₁ is injective.
(iii) Let x∈Λ and r small. A geodesic from x to a point of Λ at distance ≥ c contains a point at height r at horizontal distance ≤ Cr² from x. By (Q4)(i) there is γ_x∈Γ with γ_xo within bounded distance of (x,r); γ_x≠1 for small r, λ_{γ_x} ≍ r and |p_{γ_x}−x| ≤ Cr by (2.2). Let {x_i} be a maximal r-separated subset of Λ and {ψ_i} a partition of unity on Λ with ψ_i(x)≠0 ⇒ |x−x_i| ≤ 2r and Lipschitz constants C/r. Put γ_i=γ_{x_i}, S_r={γ_i}, ψ_γ=Σ_{γ_i=γ}ψ_i (boundedly many i for each γ), w_γ(z)=ψ_γ(γz)|γ′(z)|^δ. The integral formula is the conformality of μ. If w_γ(z)≠0, then Cr ≥ |γz−p_γ|=λ_γ/|z−q_γ|, so |z−q_γ| ≥ c and |γ′(z)| ≤ Cr. On {|z−q_γ| ≥ c/2} the functions ψ_γ∘γ and |γ′|^δ have Lipschitz constants ≤ C and ≤ Cr^δ; if w_γ(z)≠0 and |z′−q_γ|<c/2, then |z−z′| ≥ c/2. This gives the Lipschitz bound; (ii) with ρ=1 bounds #S_r. ∎

For γ≠1 fix p̂_γ∈Λ with |p̂_γ−p_γ| ≤ C₁λ_γ.

**Words.** Let k ≥ 1, 0<s ≤ τ ≤ r_Γ. For A=(a₀,a₁,…,a_k)∈S_s×S_τ^k and B=(b₁,…,b_k)∈S_τ^k put E_{AB}=a₀b₁a₁b₂a₂⋯b_ka_k∈Γ. Iterating Lemma 1(iii),

(2.3) ∫Fψ_{a₀}dμ=Σ_{a₁,…,a_k}Σ_B∫F(E_{AB}z)W_{AB}(z)dμ(z), W_{AB}(z)=w_{a₀}(b₁a₁⋯a_kz)w_{b₁}(a₁b₂⋯a_kz)⋯w_{b_k}(a_kz)w_{a_k}(z).

For a∈S_r (r=s or τ), a′∈S_τ, b∈S_τ put

(2.4) ω_{a,a′}(b)=w_a(p̂_b)w_b(p̂_{a′}), θ_{a,a′}({b})=ω_{a,a′}(b)/(C₁³r^δ), W̃_{AB}=∏_{j=1}^kω_{a_{j−1},a_j}(b_j),
(2.5) Z(b;y,x)=τ^{-1}λ_bJ′(p_b−y)O_bJ′(x−q_b)∈M_d (y≠p_b, x≠q_b), Z_j(b)=Z(b;q_{a_{j−1}},p_{a_j}).

θ_{a,a′} is a measure on S_τ with θ_{a,a′}({b}) ≤ τ^δ and total mass ≤ 1.

**Lemma 2.** *Let τ be small (depending on Γ and k).*
(i) *|W_{AB}(z)−W̃_{AB}w_{a_k}(z)| ≤ Cτs^δτ^{2kδ} for z∈Λ.*
(ii) *If ω_{a,a′}(b)≠0, then |p_b−q_a| ≥ c and |q_b−p_{a′}| ≥ c; so |Z(b;q_a,p_{a′})| ≤ C.*
(iii) *Put m(z)=J(z−q_{a_k}), σ_A=τ^k∏_{j=0}^kλ_{a_j}. If W̃_{AB}≠0 and z,z′∈Λ satisfy w_{a_k}(z)≠0≠w_{a_k}(z′), then*
 |E_{AB}z−E_{AB}z′−σ_A·O_{a₀}Z₁(b₁)O_{a₁}Z₂(b₂)⋯O_{a_{k−1}}Z_k(b_k)O_{a_k}(m(z)−m(z′))| ≤ Cτσ_A|z−z′|,
 *and csτ^{2k} ≤ σ_A ≤ Csτ^{2k}, c|z−z′| ≤ |m(z)−m(z′)| ≤ C|z−z′|.*

*Proof.* (i) If w_g(z)≠0, then |gz−p̂_g| ≤ Cτ for g∈S_τ. Let f₁,…,f_{2k+1} be the factors of W_{AB}(z) from left to right. For i ≤ 2k the argument of f_i is gz″ with g the next letter, and f_{i+1}=w_g(z″). If f_{i+1}≠0, replacing the argument of f_i by p̂_g changes f_i by ≤ Cτ·(its maximal size). Replace the arguments one after the other, starting on the left (then f_{i+1} is still unchanged when f_i is treated); each step costs Cτs^δτ^{2kδ}.
(ii) w_a(p̂_b)≠0 gives |p̂_b−q_a| ≥ 1/C₁, and |p̂_b−p_b| ≤ Cτ; similarly for the other factor.
(iii) If |u−q_g| ≥ c, then |gu−p_g| ≤ Cλ_g. By (ii), the points a_kz, b_ka_kz, a_{k−1}b_ka_kz,…, b₁a₁⋯a_kz are successively within Cτ of p_{a_k}, p_{b_k}, p_{a_{k−1}},…, p_{b₁}, and these points have distance ≥ c from the pole q_g of the letter g that is applied next. For u,u′∈B(x₀,Cτ), |x₀−q_g| ≥ c, we have |gu−gu′−g′(x₀)(u−u′)| ≤ Cλ_gτ|u−u′| and |g′(x₀)| ≤ Cλ_g. Moreover a_kz−a_kz′=λ_{a_k}O_{a_k}(m(z)−m(z′)) exactly, and a_{j−1}′(p_{b_j})b_j′(p_{a_j})=λ_{a_{j−1}}O_{a_{j−1}}J′(p_{b_j}−q_{a_{j−1}})λ_{b_j}O_{b_j}J′(p_{a_j}−q_{b_j})=τλ_{a_{j−1}}O_{a_{j−1}}Z_j(b_j). Multiply the 2k derivatives; the errors add up to Cτσ_A|m(z)−m(z′)|. The last bounds follow from |z−q_{a_k}|,|z′−q_{a_k}| ≥ 1/C₁. ∎

## 3. Small values of polynomials

Let 0<α₁<α(Γ), α₁ ≤ 1. In this section constants C also depend on α₁ and on the degree n.

**Lemma 3.** *μ(B(x,r)∩H^{(w)}) ≤ Cr^δ(w/r)^{α₁} for x∈Λ, all hyperplanes H and 0<w ≤ r ≤ 1.*

*Proof.* If r ≥ r_Γ, this follows from the definition of α(Γ). Let r<r_Γ. As in the proof of Lemma 1(iii) there is γ∈Γ∖1 with λ_γ ≍ r, |p_γ−x| ≤ Cr. For ζ∈Λ put z=γζ, and let z∈B(x,r)∩H^{(w)}. Then |ζ−q_γ|=λ_γ/|z−p_γ| ≥ c, so |γ′(ζ)| ≤ Cr; and |z−p_γ|=λ_γ/|ζ−q_γ| ≥ c′r. We may assume w ≤ c′r/2. There is h∈H with |z−h|<w; then |h−p_γ| ≥ c′r/2 and |ζ−γ^{-1}h|=λ_γ|z−h|/(|z−p_γ||h−p_γ|) ≤ Cw/r. The set S=γ^{-1}(H∪∞) is a sphere through q_γ (or a hyperplane) and contains γ^{-1}h. If w ≤ c″r with small c″, then |γ^{-1}h−q_γ| ≥ c/2, so S has radius ≥ c/4. Hence, by conformality, μ(B(x,r)∩H^{(w)}) ≤ Cr^δμ(S^{(Cw/r)}) ≤ Cr^δ(w/r)^{α₁} by the definition of α(Γ) with R₁=c/4. For w ≥ c″r the bound is trivial. ∎

For a polynomial F on R^d or on R^d×R^d let ‖F‖ be its sup norm on B(0,R) or B(0,R)². On polynomials of degree ≤ n all norms are equivalent; so |∇F|+|∇²F| ≤ C‖F‖ on this set, and by compactness ‖FG‖ ≥ c‖F‖‖G‖ for F,G of degree ≤ n.

**Lemma 4.** *Let n ≥ 0 and a_n=4^{-n}α₁.*
(i) *μ{|F| ≤ ε‖F‖} ≤ Cε^{a_n} for polynomials F≠0 of degree ≤ n on R^d, 0<ε ≤ 1.*
(ii) *(μ×μ){(y,x): |F(y,x)| ≤ ε‖F‖} ≤ Cε^{a_n/2} for F≠0 of degree ≤ n on R^d×R^d, 0<ε ≤ 1.*
(iii) *Let 0<r ≤ τ ≤ r_Γ, τ^{1/2} ≤ ε ≤ 1, F as in (ii). Then*
 #{b∈S_τ: |F(p_b,q_b)| ≤ ε‖F‖} ≤ Cε^{a_n/2}τ^{-δ}, #{(a,a′)∈S_r×S_τ: |F(q_a,p_{a′})| ≤ ε‖F‖} ≤ Cε^{a_n/2}r^{-δ}τ^{-δ}.

*Proof.* (i) Induction on n; for n=0 the set is empty if ε<1. Let n ≥ 1, ‖F‖=1. If all ‖∂_iF‖ ≤ 1/(4dR), then |F| ≥ 1/2 on B(0,R) and the set is empty for ε<1/2. Otherwise fix i with ‖∂_iF‖ ≥ c. Let ε be small, g=ε^{1/4}, r=ε^{1/2}. By induction N₁={x∈Λ: |∂_iF(x)| ≤ g} has μ(N₁) ≤ Cg^{a_{n−1}}=Cε^{a_n}. Let N₂={x∈Λ: |F(x)| ≤ ε, |∂_iF(x)|>g}. For x∈N₂ and z∈N₂∩B(x,r) we have |⟨∇F(x),z−x⟩| ≤ 2ε+Cr² ≤ Cε, so z lies in H^{(w)}, H=x+∇F(x)^⊥, w=Cε/g=Cε^{3/4} ≤ r. By Lemma 3, μ(N₂∩B(x,r)) ≤ Cr^δε^{α₁/4}. A maximal r-separated subset of N₂ has ≤ Cr^{-δ} elements. So μ(N₂) ≤ Cε^{α₁/4} ≤ Cε^{a_n}.
(ii) Let ‖F‖=1, F(y,x)=Σ_βf_β(y)x^β. Some f_β has ‖f_β‖ ≥ c, and ‖F(y,·)‖ ≥ c|f_β(y)|. By (i) the set of y with |f_β(y)| ≤ ε^{1/2} has measure ≤ Cε^{a_n/2}; for the other y the set {x: |F(y,x)| ≤ ε} has measure ≤ C(ε^{1/2})^{a_n}.
(iii) Let ‖F‖=1. *First bound.* Let {(x_i,y_i)} be a maximal τ^{1/2}-separated subset of {(p_b,q_b): b∈S_τ, |F(p_b,q_b)| ≤ ε}. By Lemma 1(ii) with ρ=ρ′=τ^{1/2} and r=τ, at most C elements b∈S_τ have |p_b−x_i|,|q_b−y_i| ≤ τ^{1/2}. The sets B(x_i,Cτ^{1/2})×B(y_i,Cτ^{1/2}) have bounded overlap, μ×μ-mass ≥ cτ^δ (Lemma 1(i)), and |F| ≤ ε+Cτ^{1/2} ≤ Cε on them. So by (ii) there are ≤ Cτ^{-δ}ε^{a_n/2} indices i. *Second bound.* Let {(y_i,x_i)} be a maximal τ-separated subset of {(q_a,p_{a′}): |F(q_a,p_{a′})| ≤ ε}. For each i there are ≤ C(τ/r)^δ elements a∈S_r with |q_a−y_i| ≤ τ and ≤ C elements a′∈S_τ with |p_{a′}−x_i| ≤ τ. The sets B(y_i,Cτ)×B(x_i,Cτ) have bounded overlap, mass ≥ cτ^{2δ}, and |F| ≤ Cε on them. So the number of pairs is ≤ C(τ/r)^δτ^{-2δ}ε^{a_n/2}. ∎

## 4. The matrices Z(b;y,x) do not concentrate on affine hyperplanes

This is the only place where d ≥ 3 is used. (For d=2 and orientation preserving Γ all matrices in question lie in the two-dimensional subalgebra C ⊂ M₂(R).)

**Lemma 5.** *Let d ≥ 3. There is C_d such that for every O∈O(d) every X∈M_d with |X| ≤ 1 is a linear combination of D=d² matrices R_{v′}OR_v (v,v′ unit vectors) with coefficients of absolute value ≤ C_d.*

*Proof.* Let 𝖵 be the span of the R_v. Since ΣR_{e_i}=(d−2)I and d≠2, we have I∈𝖵, hence vv^T∈𝖵 for all unit vectors v. So the span 𝖵_O of the matrices R_{v′}OR_v contains v′v′^TOvv^T=⟨v′,Ov⟩v′v^T. The pairs with ⟨v′,Ov⟩≠0 are dense in the set of all pairs of unit vectors and 𝖵_O is closed; so v′v^T∈𝖵_O for all v,v′ and 𝖵_O=M_d. If D of these matrices form a basis of M_d for a given O, the same pairs (v′,v) give a basis for all O₁ near O, and the coefficients of X in this basis are bounded near O. O(d) is compact. ∎

Let 𝔼=M_d⊕Re_*, dim 𝔼=D+1. For b∈S_τ consider the polynomial map

(4.1) 𝖴_b(y,x)=|p_b−y|⁴|x−q_b|⁴·(Z(b;y,x),1)=(K(p_b−y)G_bK(x−q_b), |p_b−y|⁴|x−q_b|⁴)∈𝔼, K(v)=|v|²I−2vv^T, G_b=τ^{-1}λ_bO_b.

It has degree ≤ 8 and coefficients ≤ C, because τ^{-1}λ_b∈[1/C₁,C₁]. For 𝐛=(b₁,…,b_m)∈S_τ^m let Ω_𝐛=𝖴_{b₁}∧⋯∧𝖴_{b_m}, a polynomial map R^d×R^d→∧^m𝔼 of degree ≤ 8m, and ‖Ω_𝐛‖ the sup of its norm on B(0,R)². Put e_{D+1}=1/2 and e_m=e_{m+1}/10 for 1 ≤ m ≤ D.

**Lemma 6.** *Let c₃=1/2. There is an exponent c₂=c₂(d,α₁)>0 such that for 1 ≤ m ≤ D+1 and τ^{1/2} ≤ ρ ≤ 1*
 #{𝐛∈S_τ^m: ‖Ω_𝐛‖<c₃ρ^{e_m}} ≤ Cρ^{c₂}τ^{-mδ}.

*Proof.* Induction on m. For m=1 the last coordinate of 𝖴_b has sup norm ≥ 1; so the set is empty, as c₃<1. Let 1 ≤ m ≤ D, 𝐛∈S_τ^m with ‖Ω_𝐛‖ ≥ c₃ρ^{e_m}. We count the b∈S_τ with ‖Ω_𝐛∧𝖴_b‖<c₃ρ^{e_{m+1}}. Let b be such an element and s=ρ^{e_{m+1}/5}. For unit vectors v,v′ let y=p_b−sv′, x=q_b+sv. There K(p_b−y)=s²R_{v′}, K(x−q_b)=s²R_v, so 𝖴_b(y,x)=s⁴(R_{v′}G_bR_v,s⁴) and

 |Ω_𝐛(y,x)∧(R_{v′}G_bR_v,s⁴)|<c₃ρ^{e_{m+1}}s^{-4}=c₃s.

Since Ω_𝐛 has Lipschitz constant ≤ C on B(0,R)², |Ω_𝐛(p_b,q_b)∧(R_{v′}G_bR_v,0)| ≤ Cs for all v,v′. By Lemma 5 (applied to O_b)

(4.2) |Ω_𝐛(p_b,q_b)∧(X,0)| ≤ Cs for all X∈M_d, |X| ≤ 1.

Write Ω_𝐛=Ω′+Ω″∧e_* with polynomial maps Ω′,Ω″ into ∧^mM_d and ∧^{m−1}M_d. The component of (4.2) containing e_* gives |Ω″(p_b,q_b)∧X| ≤ Cs for |X| ≤ 1. As m−1<D=dim M_d, max_{|X| ≤ 1}|ζ∧X| is a norm on ∧^{m−1}M_d; so |Ω″(p_b,q_b)| ≤ Cs.

*‖Ω″‖ ≥ c‖Ω_𝐛‖.* Write 𝖴_{b₁}=A₁+t₁e_\*. The component of 0=𝖴_{b₁}∧Ω_𝐛 containing e_\* is (A₁∧Ω″+(−1)^mt₁Ω′)∧e_\*. So t₁Ω′=±A₁∧Ω″, and ‖t₁Ω′‖ ≤ C‖Ω″‖. Since ‖t₁‖ ≥ 1, also ‖Ω′‖ ≤ C‖Ω″‖ (‖FG‖ ≥ c‖F‖‖G‖), which proves the claim.

Let F be a coordinate of Ω″ (in a fixed basis) with the largest sup norm; it depends only on 𝐛, its degree is ≤ 8m, and ‖F‖ ≥ cρ^{e_m}. We have shown |F(p_b,q_b)| ≤ Cs=Cρ^{2e_m} ≤ Cρ^{e_m}‖F‖. By Lemma 4(iii) (note Cρ^{e_m} ≥ τ^{1/2}) there are ≤ Cρ^{e_ma_{8m}/2}τ^{-δ} such b. Together with the induction hypothesis this gives the bound for m+1, with c₂=min_{m ≤ D}e_ma_{8m}/2. ∎

**Proposition 7.** *There is κ₁=κ₁(d,α₁)∈(0,1) with the following property. Let ε_b∈(0,1), 0<s ≤ τ ≤ τ₀(Γ,ε_b), M=τ^{-1/4}, r∈{s,τ}. Call (a,a′)∈S_r×S_τ bad if there are ρ∈[M^{-1},M^{-ε_b}] and an affine hyperplane W ⊂ M_d with θ_{a,a′}{b: Z(b;q_a,p_{a′})∈W^{(ρ)}}>ρ^{κ₁}. There are at most CM^{-ε_bκ₁}r^{-δ}τ^{-δ} bad pairs.*

*Proof.* Fix ρ∈[M^{-1},2M^{-ε_b}]. Let W={X: ⟨N,X⟩=t₀}, |N|=1, and suppose that b₁,…,b_{D+1} satisfy ω_{a,a′}(b_i)≠0 and Z(b_i;q_a,p_{a′})∈W^{(ρ)}. Then the vectors (Z(b_i;q_a,p_{a′}),1)∈𝔼 have scalar product <ρ in absolute value with the vector (N,−t₀) of length ≥ 1; they are bounded (Lemma 2(ii)); so their determinant is ≤ Cρ in absolute value, and |Ω_𝐛(q_a,p_{a′})| ≤ C₄ρ. Hence θ_{a,a′}{Z∈W^{(ρ)}}^{D+1} ≤ Θ(a,a′):=θ_{a,a′}^{⊗(D+1)}{𝐛: |Ω_𝐛(q_a,p_{a′})| ≤ C₄ρ} for *every* W, and

 Σ_{(a,a′)∈S_r×S_τ}Θ(a,a′) ≤ τ^{(D+1)δ}#{(a,a′,𝐛): |Ω_𝐛(q_a,p_{a′})| ≤ C₄ρ}.

Here Ω_𝐛 is a scalar polynomial (∧^{D+1}𝔼 ≅ R) of degree ≤ n=8(D+1). By Lemma 6, ‖Ω_𝐛‖<c₃ρ^{1/2} for at most Cρ^{c₂}τ^{-(D+1)δ} tuples 𝐛; for the others Lemma 4(iii) with ε=Cρ^{1/2} (≥ τ^{1/2}, as ρ ≥ τ^{1/4}) gives ≤ Cρ^{a_n/4}r^{-δ}τ^{-δ} pairs. So the sum is ≤ Cρ^{2c₄}r^{-δ}τ^{-δ}, c₄=½min(c₂,a_n/4). By Chebyshev's inequality Θ(a,a′) ≤ ρ^{c₄} for all but Cρ^{c₄}r^{-δ}τ^{-δ} pairs. Sum over the ρ=2^{-i}∈[M^{-1},2M^{-ε_b}]. For the remaining pairs, for ρ∈[M^{-1},M^{-ε_b}] and a dyadic ρ₁∈[ρ,2ρ), θ_{a,a′}{Z∈W^{(ρ)}} ≤ ρ₁^{c₄/(D+1)} ≤ (2ρ)^{2κ₁} ≤ ρ^{κ₁} with κ₁=c₄/(2(D+1)), since ρ ≤ 1/4. ∎

## 5. Proof of Theorem A(a) for d ≥ 3

**Parameters.** Let α₀>0 and α(Γ) ≥ α₀; put α₁=min(α₀,1)/2, and κ₁=κ₁(d,α₁) from Proposition 7. Let k=s(M_d,κ₁) and ε=ε(M_d,κ₁,d)∈(0,κ₁) be given by (Q1) for E=M_d, κ=κ₁, D₀=d. Put

 ε_b=ε/(8d²), ε₂=εκ₁/(16d²), ϑ=εκ₁/(2^{d+3}d²), M=τ^{-1/4}.

All these numbers depend only on d and α₀. A tuple A=(a₀,…,a_k)∈S_s×S_τ^k is *good* if no pair (a_{j−1},a_j), 1 ≤ j ≤ k, is bad (for ε_b) and θ_j:=θ_{a_{j−1},a_j} has total mass |θ_j| ≥ M^{-ε₂} for all j.

**Proposition 8.** *There is ε₃=ε₃(d,α₀)>0 such that for τ ≤ τ₀(Γ), every good A and every N∈M_d with M^{1−ε/2} ≤ |N| ≤ M^{1+ε/2}*
 |Σ_BW̃_{AB}exp(i⟨N,O_{a₀}Z₁(b₁)O_{a₁}Z₂(b₂)⋯O_{a_{k−1}}Z_k(b_k)⟩)| ≤ M^{-ε₃}Σ_BW̃_{AB}.

*Proof.* Let η_j be the distribution of O_{a_{j−1}}Z_j(b) when b has the law θ_j/|θ_j|. By (2.4) the quotient of the left side by Σ_BW̃_{AB} is |∫e^{i⟨N,x₁⋯x_k⟩}dη₁(x₁)⋯dη_k(x_k)|. By (Q1) with ϱ=M^{-1} it suffices to verify NC₀(ε,κ₁,ϑ) for η_j^{⊞d}. Note ϑ<εκ₁. Left multiplication by an orthogonal matrix maps affine hyperplanes to affine hyperplanes and preserves distances. So, as A is good,

(5.1) η_j(W^{(ρ)}) ≤ M^{ε₂}ρ^{κ₁} for all affine hyperplanes W ⊂ M_d and ρ∈[M^{-1},M^{-ε_b}].

(i) η_j^{⊞d} is supported in B(0,C) ⊂ B(0,M^ε) by Lemma 2(ii).

(iii) For ρ∈[M^{-1},M^{-ε_b}] use (5.1), for ρ∈[M^{-ε_b},1] use 1 ≤ M^{ε_bκ₁}ρ^{κ₁}: in both cases η_j(W^{(ρ)}) ≤ M^ερ^{κ₁}. Conditioning on all summands but one we get the same for η_j^{⊞d}. Every proper affine subspace lies in a hyperplane.

(ii) Let X∈M_d, let Z₁,…,Z_d be independent with law η_j, t=M^{-ε/d} and P=P(|det(X+Z₁+⋯+Z_d)| ≤ t). (|det_E(a)| ≤ ϱ^ε means |det a| ≤ M^{-ε/d}.) Let 1_𝒵(Z₁,…,Z_d) be the indicator of this event and let (Z_i^0),(Z_i^1) be independent copies of (Z_i). By d applications of the Cauchy–Schwarz inequality (one for each variable)

 P^{2^d} ≤ E∏_{e∈{0,1}^d}1_𝒵(Z₁^{e₁},…,Z_d^{e_d}).

On the event on the right the alternating sum Σ_e(−1)^{d−|e|}det(X+Z₁^{e₁}+⋯+Z_d^{e_d}) is ≤ 2^dt in absolute value. This alternating sum only sees the monomials of the polynomial det(X+Z₁+⋯+Z_d) that contain all the variables Z₁,…,Z_d. These have degree one in each Z_i, and their sum is 𝖣(Z₁,…,Z_d)=∂^d/∂t₁⋯∂t_d det(t₁Z₁+⋯+t_dZ_d), a d-linear form, which *does not depend on X*. So the alternating sum is 𝖣(Y₁,…,Y_d), Y_i=Z_i^1−Z_i^0, and

(5.2) P^{2^d} ≤ P(|𝖣(Y₁,…,Y_d)| ≤ 2^dt).

For 0 ≤ j ≤ d let n_j be the norm (sup over unit matrices) of the (d−j)-linear form 𝖣(Y₁,…,Y_j,·,…,·); n₀ ≥ c_d:=𝖣(I/√d,…,I/√d)>0, n_d=|𝖣(Y₁,…,Y_d)|. Given Y₁,…,Y_{j−1} with n_{j−1}>0 there are unit matrices X_{j+1},…,X_d such that the linear form L(Y)=𝖣(Y₁,…,Y_{j−1},Y,X_{j+1},…,X_d) has norm ≥ n_{j−1}/2. If n_j ≤ n_{j−1}ρ/2, then |L(Y_j)| ≤ n_{j−1}ρ/2, i.e. Z_j^1 lies in the closed ρ-neighbourhood of the affine hyperplane Z_j^0+ker L. By (5.1) (with 2ρ) this has probability ≤ 2M^{ε₂}ρ^{κ₁} if M^{-1} ≤ 2ρ ≤ M^{-ε_b}. So |𝖣(Y₁,…,Y_d)| ≤ c_d(ρ/2)^d has probability ≤ 2dM^{ε₂}ρ^{κ₁}. Choose ρ with c_d(ρ/2)^d=2^dt, i.e. ρ=C_d′M^{-ε/d²}; the condition on ρ holds for large M, since ε_b<ε/d²<1. Hence P^{2^d} ≤ CM^{ε₂−εκ₁/d²} ≤ M^{-εκ₁/(2d²)} and P ≤ M^{-ϑ}. ∎

**End of the proof.** Let φ,g be as in the definition of κ(Γ), T large, s=T^{-2/3}, τ=T^{-ε₄} with ε₄=1/(6k+3/4). Then Tsτ^{2k}=T^{1/3−2kε₄}=T^{ε₄/4}=τ^{-1/4}=M, and s ≤ τ. Write ∫e^{iTφ}g dμ=Σ_{a₀∈S_s}∫e^{iTφ}gψ_{a₀}dμ. Fix a₀ with gψ_{a₀}≢0 on Λ and choose v₀∈Λ with g(v₀)ψ_{a₀}(v₀)≠0. On the support of ψ_{a₀} we have |v−v₀| ≤ Cs, g(v)=g(v₀)+O(s) and Tφ(v)=Tφ(v₀)+⟨𝖽,v−v₀⟩+O(Ts²), 𝖽=T∇φ(v₀), Ts²=T^{-1/3}, T/c₁ ≤ |𝖽| ≤ CT. As ∫ψ_{a₀}dμ ≤ Cs^δ, (2.3) and Lemma 2(i) give

 |∫e^{iTφ}gψ_{a₀}dμ| ≤ C Σ_{a₁,…,a_k}|S(A)|+C(s+T^{-1/3}+τ)s^δ, S(A)=Σ_BW̃_{AB}∫e^{i⟨𝖽,E_{AB}z⟩}w_{a_k}(z)dμ(z).

By (2.4), Σ_BW̃_{AB}=∏_jC₁³size_j|θ_j| with size₁=s^δ, size_j=τ^δ (j ≥ 2); so Σ_BW̃_{AB} ≤ Cs^δτ^{(k−1)δ}∏_j|θ_j| and |S(A)| ≤ Cs^δτ^{kδ}∏_j|θ_j|. There are ≤ Cs^{-δ}τ^{-kδ} tuples A. By Proposition 7 (r=s for j=1, r=τ for j ≥ 2) at most CM^{-ε_bκ₁}s^{-δ}τ^{-kδ} of them contain a bad pair. Hence the tuples A that are not good contribute ≤ CM^{-c} to Σ_A|S(A)|.

Let A be good. By Cauchy–Schwarz in B,

 |S(A)|² ≤ (Σ_BW̃_{AB})∫∫w_{a_k}(z)w_{a_k}(z′)|Σ_BW̃_{AB}e^{i⟨𝖽,E_{AB}z−E_{AB}z′⟩}|dμ(z)dμ(z′).

By Lemma 2(iii) the exponent is ⟨N,O_{a₀}Z₁(b₁)O_{a₁}⋯Z_k(b_k)⟩+O(τ|𝖽|σ_A) with the matrix N=σ_A𝖽u^T, u=O_{a_k}(m(z)−m(z′)), which does not depend on B. Here |𝖽|σ_A ≍ Tsτ^{2k}=M, so the error is O(τM)=O(τ^{3/4}), and |N|=σ_A|𝖽||m(z)−m(z′)| lies between cM|z−z′| and CM. (Whatever the directions of 𝖽 and u are, N is just a matrix of this norm: there are no bad directions.) If |z−z′| ≥ M^{-ε/4} and M is large, Proposition 8 applies, and the inner sum is ≤ (M^{-ε₃}+Cτ^{3/4})Σ_BW̃_{AB}. The pairs with |z−z′|<M^{-ε/4} have measure ≤ CM^{-εδ/4}. Since 0 ≤ w_{a_k} ≤ Cτ^δ, |S(A)|² ≤ C(s^δτ^{kδ})²M^{-c}. Summing over the ≤ Cs^{-δ}τ^{-kδ} good tuples and adding the errors we get |∫e^{iTφ}g dμ| ≤ CM^{-c}. Here M=T^{ε₄/4}, all exponents depend only on d and α₀ (as δ ≥ α(Γ) ≥ α₀), and C depends on Γ and on φ,g only through c₁ and U. ∎

*Remark (d=2; from audit A, not used).* The same proof gives Theorem A(a) for d=2 without P402. Let Γ=Γ⁺ ⊂ PSL₂(C) and write γ(x)=p_γ+ℓ_γ/(x−q_γ), |ℓ_γ|=λ_γ. Replace M_d by E=C (D=2), 𝔼 by C⊕R, the matrices O_γ by complex factors and Z(b;y,x) by τ^{-1}ℓ_b(p_b−y)^{-2}(x−q_b)^{-2}∈C. For y=p_b−sv′, x=q_b+sv with |v|=|v′|=1, 𝖴_b(y,x) becomes s⁴(G_b·conj(vv′)²,s⁴), G_b=τ^{-1}ℓ_b, and the numbers G_b·conj(vv′)² fill the circle of radius |G_b| ≍ 1; this replaces Lemma 5. In (Q1) one takes D₀=1: det_E(a)=|a|², and {|a+x|² ≤ ϱ^ε} lies in the ϱ^{ε/2}-neighbourhood of a real line, so condition (ii) follows from (5.1).

## 6. Proof of Theorem A(b)

Let d ≥ 2, let S be a sphere of radius R_S∈[R₁,∞] that meets the 1-neighbourhood of Λ (otherwise μ(S^{(ρ)})=0 for ρ<1), l(x)=(|x−a|²−R_S²)/(2R_S) if S has centre a, and l(x)=⟨x−x₀,ν⟩, |ν|=1, if S is a hyperplane. On a fixed ball containing the 2-neighbourhood of Λ we have |l|+|∇l|+|∇²l| ≤ C(R₁), |l(x)| ≤ 3r/2 if dist(x,S)<r ≤ R₁, and |∇l| ≥ 1/2 where |l| ≤ R₁/4. Let g=G∘l, G∈C_c^∞(R), 0 ≤ G, G=1 near 0, supp G ⊂ {|u| ≤ min(1,R₁)/4}. For κ<κ(Γ) the definition gives |∫e^{itl}g dμ| ≤ C min(1,|t|^{-κ}) with C independent of S. Let h ≥ 0 be integrable on R, h ≥ 1 on [−1,1], with continuous Fourier transform supported in [−1,1]. For small r

(6.1) μ(S^{(r)}) ≤ ∫h(l/2r)g dμ ≤ C∫_{−1}^1|∫e^{iul(x)/2r}g(x)dμ(x)|du ≤ Cr∫_{|t| ≤ 1/2r}min(1,|t|^{-κ})dt ≤ Cr^{min(κ,1)}(1+log(1/r)).

So α(Γ) ≥ min(κ,1) for all κ<κ(Γ), and κ(Γ) ≤ 1. Hence α(Γ) ≥ κ(Γ). ∎

**The meaning of α(Γ).** The following lemma is not used in the proofs of Theorems A–D. Isom⁺(H^{d+1}) is the identity component SO(d+1,1)₀.

**Lemma S.** *Let d ≥ 2 and let Γ be normalised.*
(i) *α(Γ)>0 ⇔ Λ is not contained in a sphere ⇔ Γ⁺ is Zariski dense in SO(d+1,1)₀.*
(ii) *α(Γ) is the supremum of all α ≥ 0 for which there is C with μ(W^{(εr)}∩B(x,r)) ≤ Cε^αμ(B(x,r)) for all x∈Λ, 0<r ≤ 1, ε>0 and all affine hyperplanes W, i.e. for which μ is (C,α)-affinely non-concentrated in the sense of Baker–Khalil–Sahlsten, arXiv:2407.16699v3, Definition 1.1 and Remark 1.2.*

*Proof.* (i) *First equivalence.* If Λ ⊂ S, then μ(S^{(ρ)})=μ(Λ) for all ρ, so α(Γ)=0. Let Λ be not contained in a sphere.

*Claim: there are ε₀,r₁∈(0,1) such that Λ∩B(x,r) ⊄ S^{(ε₀r)} for all x∈Λ, r ≤ r₁ and all spheres S.* Otherwise there are x_n∈Λ, r_n→0, ε_n→0 and spheres S_n with Λ∩B(x_n,r_n) ⊂ S_n^{(ε_nr_n)}. Let η>0. As in the proof of Lemma 1(iii) there are γ_n∈Γ∖1 with λ_{γ_n} ≍ c_ηr_n and |p_{γ_n}−x_n| ≤ Cc_ηr_n; if c_η is small, γ_nζ∈B(x_n,r_n) for ζ∈Λ, |ζ−q_{γ_n}| ≥ η, by (2.1). For such ζ and z=γ_nζ choose h∈S_n with |z−h|<ε_nr_n. Since |z−p_{γ_n}|=λ_{γ_n}/|ζ−q_{γ_n}| ≥ cr_n (c depends on η), (2.1) gives |ζ−γ_n^{-1}h|=λ_{γ_n}|z−h|/(|z−p_{γ_n}||h−p_{γ_n}|) ≤ Cε_n. So Λ∖B(q_{γ_n},η) is contained in the Cε_n-neighbourhood of γ_n^{-1}(S_n). We pass to a subsequence with q_{γ_n}→q such that the closures of γ_n^{-1}(S_n) in S^d converge to a round sphere or a point. So Λ∖B(q,2η) is contained in a round sphere or a point; if η is small, this is a non-empty relatively open subset of Λ, hence infinite.

So there are round spheres T ⊂ S^d of dimension ≤ d−1 that contain a non-empty relatively open subset of Λ. Take T of the smallest dimension, and an open V ⊂ S^d with ∅≠Λ∩V ⊂ T. The fixed points of loxodromic elements are dense in Λ; let g∈Γ be loxodromic with repelling fixed point in V and attracting fixed point a. For n ≥ 0 the set Λ∩V∩g^nV is relatively open in Λ, not empty, hence infinite, and contained in T∩g^nT, which is T or a sphere of smaller dimension or has at most one point. By the choice of T, g^nT=T. So Λ∩g^nV ⊂ T for all n ≥ 0. These sets exhaust Λ∖{a}, so Λ ⊂ T, a contradiction. This proves the claim.

Let S be a sphere of radius ≥ R₁, r ≤ r₁, and let {x_i} be a maximal r-separated subset of Λ∩S^{(ε₀r/2)}. By the claim there are x_i′∈Λ∩B(x_i,r) outside S^{(ε₀r)}. The balls B(x_i′,ε₀r/2) are disjoint from S^{(ε₀r/2)}, lie in S^{(3r)}, have bounded overlap and mass ≥ cr^δ, and μ(S^{(ε₀r/2)}) ≤ Σ_iμ(B(x_i,r)) ≤ C#{x_i}r^δ. So μ(S^{(3r)}) ≥ (1+c)μ(S^{(ε₀r/2)}) with c>0 independent of S and r. Iteration gives μ(S^{(ρ)}) ≤ Cρ^α with α=log(1+c)/log(6/ε₀)>0. So α(Γ)>0.

*Second equivalence.* Let V=R^{d+1,1} and let Λ̂ be the set of the isotropic lines in V that belong to the points of Λ. A hyperplane w^⊥ ⊂ V contains more than one isotropic line only if w is space-like, and then its isotropic lines form a round (d−1)-sphere. So Λ is contained in a sphere if and only if Λ̂ does not span V. In this case the span of Λ̂ is a proper Γ-invariant subspace, and Γ⁺ is not Zariski dense. Conversely let Λ̂ span V, let Γ′ ⊂ Γ⁺ have finite index (so Λ_{Γ′}=Λ), and let W be a Γ′-invariant subspace, 0≠W≠V. If W∩W^⊥≠0, this is an isotropic line, so Γ′ fixes a point of S^d; this is impossible for a non-elementary discrete group. Otherwise V=W⊕W^⊥, and one of the two subspaces, say W, contains time-like vectors; the Γ′-orbit of a point of H^{d+1}∩W stays in W, so Λ̂ ⊂ W, a contradiction. So Γ′ acts irreducibly on V. Let H be the Zariski closure of Γ⁺ and H₀ its identity component as a Lie group; it has finite index in H. By what we have shown Γ⁺∩H₀ acts irreducibly, so H₀ does. A connected irreducible subgroup of GL(n,R) that preserves a bilinear form of Lorentzian signature is conjugate to SO(1,n−1)₀ (Di Scala–Leistner–Neukirchner, arXiv:math/0507047v1, 4 July 2005, abstract). So H₀=SO(d+1,1)₀.

(ii) (From audit A.) Let α_aff be the supremum in (ii). Lemma 3, which holds for all d ≥ 2, and (Q4)(ii) give α_aff ≥ α(Γ). Conversely let μ be (C,α)-affinely non-concentrated, R₁>0, and let m(ρ) be the supremum of μ(S^{(ρ)}) over all spheres S of radius ≥ R₁. Let ρ<1 and let {x_i} be a maximal ρ^{1/2}-separated subset of Λ∩S^{(ρ)}. The balls B(x_i,ρ^{1/2}) cover Λ∩S^{(ρ)}, have bounded overlap and lie in S^{(2ρ^{1/2})}; in each of them S^{(ρ)} lies in the C(R₁)ρ-neighbourhood of a tangent hyperplane of S. So μ(S^{(ρ)}∩B(x_i,ρ^{1/2})) ≤ Cρ^{α/2}μ(B(x_i,ρ^{1/2})), and m(ρ) ≤ Cρ^{α/2}m(2ρ^{1/2}). By induction on j, m(ρ) ≤ C_jρ^{α(1−2^{-j})} for all j. Hence α(Γ) ≥ α. ∎

## 7. Density of critical exponents: proof of Theorem C

Let n ≥ 2, 𝒪=Z[√2], K=Q(√2), σ the conjugation of K, B(x,y)=√2(x₁y₁+⋯+x_ny_n)−x₀y₀, Q(x)=B(x,x), H^n={x∈R^{n+1}: Q(x)=−1, x₀>0}. The conjugate form Q^σ=−√2(x₁²+⋯+x_n²)−x₀² is negative definite. So Q has no zero in K^{n+1}∖0, and Γ₀ is discrete (if g∈Γ₀ is bounded, so is g^σ, and (g,g^σ) lies in a lattice). By (Q5), applied to −Q, Γ₀ is cocompact.

**Step 1: hyperplanes.** For v∈R^{n+1} with Q(v)>0 let h_v={x∈H^n: B(x,v)=0}. If Q(v)=Q(w)=m and |B(v,w)|>m, then h_v,h_w are disjoint and cosh dist(h_v,h_w)=|B(v,w)|/m. *There are v₁,…,v_r∈𝒪^{n+1} with Q(v_i)>0 such that the family 𝓗={h_v: v∈𝒱}, 𝒱=∪_iΓ₀v_i, is locally finite and all components of H^n∖∪𝓗 are bounded.*

*Proof.* Let F ⊂ H^n be compact with Γ₀F=H^n. Choose finitely many hyperplanes bounding a compact polytope P with F ⊂ int P. This remains true after a small change of the normal vectors; K^{n+1} is dense in R^{n+1}; so we may take the normal vectors v_i in K^{n+1} and then, after multiplication by integers, in 𝒪^{n+1}. *Local finiteness:* if v∈𝒱 and h_v contains a point x of a compact set, then |v| ≤ C, because B is positive definite on x^⊥, and |v^σ| ≤ C, because |Q^σ(v^σ)|=|Q(v)^σ| takes finitely many values; (v,v^σ) lies in a lattice. *Bounded components:* 𝓗 is Γ₀-invariant, so it is enough to consider a component C that meets F. It is connected and does not meet the hyperplanes h_{v_i}, so C ⊂ int P. ∎

By local finiteness the components of the complement of any subfamily of 𝓗 are open convex sets (intersections of half-spaces). The bounded components of H^n∖∪𝓗 are called *cells*. (This decomposition into bounded pieces by the translates of finitely many hyperplanes is that of Bergeron–Haglund–Wise, as described in Bergeron–Wise, arXiv:0908.3609v3, §4.)

**Step 2: congruence subgroups.** For an integer N ≥ 3 let Γ(N) be the group of all g∈Γ₀ with g ≡ 1 mod N𝒪. It is normal of finite index in Γ₀, it is torsion-free (Minkowski: Γ₀ ⊂ GL_{2n+2}(Z)), and det g=1 for g∈Γ(N) as −1 ≢ 1. *There is C₅ (depending on n and the v_i) such that for all large N, v∈𝒱 and g∈Γ(N)*

(7.1) gv=v, or dist(h_v,gh_v) ≥ 2L_N, L_N:=log N−C₅.

*Proof* (in the spirit of Millson; compare Belolipetsky–Thomson, arXiv:1008.2646v4, Lemma 3.1). Let m=Q(v) and a=B(v,gv)−m=B(v,(g−1)v)=Nb with b∈𝒪. By the Cauchy–Schwarz inequality for the definite form Q^σ, |a^σ| ≤ 2|m^σ|. If b≠0, then |bb^σ| ≥ 1, so |a|=N|b| ≥ N²/|a^σ| ≥ N²/(2|m^σ|) and dist(h_v,h_{gv})=arccosh(|m+a|/m) ≥ 2log N−C. If b=0, then Q(gv−v)=2m−2B(v,gv)=0, so gv=v. ∎

If gv=v, then g maps h_v and each of its two sides to itself.

**Step 3: cutting along one orbit at a time.** Fix a large N and put L=L_N. 𝓗 is the union of finitely many Γ(N)-orbits 𝓗₁,…,𝓗_m. For 0 ≤ t ≤ m let 𝓚_t be the set of components of H^n∖∪_{i>t}∪_{h∈𝓗_i}h. So 𝓚_m={H^n}, and 𝓚₀ is the set of the cells. For C∈𝓚_t let G_C={g∈Γ(N): gC=C} and δ_C the critical exponent of G_C (0 for the trivial group).

*G_C is convex cocompact.* The closure C̄ is the union of the closures of the cells contained in C. If c and gc (g∈Γ(N)) are cells in C, then gC∩C≠∅, so gC=C. There are finitely many Γ(N)-orbits of cells. So G_C acts cocompactly on the closed convex set C̄; if G_C is infinite, C̄ contains the convex hull of its limit set.

Put δ_t=max{δ_C: C∈𝓚_t} (a maximum over finitely many classes). Then δ₀=0 (cells are bounded, Γ(N) is torsion-free), δ_m=n−1, and δ_t ≤ δ_{t+1}. We claim

(7.2) max(δ_{t+1},(n−1)/2) ≤ max(δ_t,(n−1)/2)+π/L.

*Proof.* For a subgroup G ⊂ Γ(N) let λ(G)=λ₀(H^n/G), the infimum of ∫|∇f|²/∫f² over the Lipschitz functions f≠0 with compact support on H^n/G. By (Q2)

(7.3) λ(G)=(n−1)²/4−y_G², y_G=max(0,δ_G−(n−1)/2); so λ(G′) ≥ λ(G) for G′ ⊂ G.

Let C∈𝓚_{t+1} and 𝒮={h∈𝓗_{t+1}: h∩C≠∅}. If 𝒮=∅, then C∈𝓚_t. Let 𝒮≠∅. Two different elements of 𝓗_{t+1} have distance ≥ 2L by (7.1). So 𝒮 is a locally finite G_C-invariant family of pairwise disjoint hyperplanes, and the components W of H^n∖∪𝒮 are open convex sets bounded by hyperplanes of 𝒮.

(a) *W↦W∩C is a bijection of the set of these components onto {C′∈𝓚_t: C′ ⊂ C}, and {g∈G_C: gW=W}=G_{W∩C}.* W∩C is convex. It is not empty: let h∈𝒮 be in the boundary of W; near a point of h∩C the side of h on which W lies belongs to W∩C. So the sets W∩C are the components of C∖∪𝒮=C∖∪_{h∈𝓗_{t+1}}h, i.e. the elements of 𝓚_t contained in C. If g∈Γ(N) preserves W∩C, then gC∩C≠∅ and gW∩W≠∅, so g∈G_C and gW=W. The converse is clear.

(b) *If h∈𝒮, g∈G_C and gh=h, then g∈G_{W∩C} for the components W adjacent to h.* By (7.1) g preserves the sides of h, so gW=W.

Let r(x)=dist(x,∪𝒮), θ=(π/2)min(1,max(0,2−2r/L)), φ₁=sin θ, φ₂=cos θ. These are Lipschitz functions on H^n/G_C with φ₁²+φ₂²=1, |∇φ₁|²+|∇φ₂|²=|∇θ|² ≤ π²/L², φ₁=0 for r ≥ L and φ₂=0 for r ≤ L/2. For a Lipschitz function f with compact support on H^n/G_C

(7.4) ∫|∇f|²=∫|∇(φ₁f)|²+∫|∇(φ₂f)|²−∫|∇θ|²f².

Let λ_* be the minimum of λ(G_{C′}) over C′∈𝓚_t, C′ ⊂ C. The function φ₂f vanishes near ∪𝒮; it is a sum of functions supported in the images of the components W, and the one belonging to W is (extended by 0) a Lipschitz function with compact support on H^n/G_{W∩C}, by (a). So ∫|∇(φ₂f)|² ≥ λ_*∫(φ₂f)². The function φ₁f vanishes for r ≥ L, and {r<L} is the *disjoint* union of the sets {dist(x,h)<L}, h∈𝒮. So φ₁f is a sum of functions which are Lipschitz with compact support on H^n/{g∈G_C: gh=h}; by (b) and (7.3) ∫|∇(φ₁f)|² ≥ λ_*∫(φ₁f)². With (7.4), λ(G_C) ≥ λ_*−π²/L². By (7.3) this means y_{G_C}² ≤ max_{C′}y_{G_{C′}}²+π²/L², hence y_{G_C} ≤ max_{C′}y_{G_{C′}}+π/L. ∎

**Conclusion.** The numbers max(δ_t,(n−1)/2), 0 ≤ t ≤ m, increase from (n−1)/2 to n−1 in steps ≤ π/L_N, and L_N→∞. Let δ∈((n−1)/2,n−1] and ϵ>0. For large N take the largest t with max(δ_t,(n−1)/2)<δ; then δ_t ≥ δ−π/L_N>(n−1)/2. So:

(7.5) *for all δ∈((n−1)/2,n−1] and ϵ>0 there is a torsion-free convex cocompact group G ⊂ Γ₀ with δ−ϵ<δ_G<δ.*

This proves Theorem C. ∎

*Predecessors.* That n−1 is a limit of exponents of convex cocompact subgroups of infinite index was known for these lattices: C. McMullen's construction, described in Magee, arXiv:1112.2004v3, §6 (a compact arithmetic manifold is cut along a totally geodesic hypersurface, k copies of the piece are glued in a row, and the bottom of the spectrum tends to 0 as k→∞), and Brody–Reyes, arXiv:2404.01511v1, Corollary 1.10. The first is the direct predecessor of the cutting in Step 3. For n=2 and n=3 more than Theorem C is known (Bowen; Rao). See §11.

*The lower half.* For 0<δ<(n−1)/2 or 0<δ ≤ 1, and ϵ>0, Lemma 15 of P402 (with p=n−1) gives a finite family of disjoint closed balls centred on R^{n−1}=∂H^n∖∞ whose reflection group W ⊂ Isom(H^n) has δ−ϵ<δ_W<δ. (For free convex cocompact subgroups of an arbitrary hyperbolic group G the density of the exponents in [0,δ_G/2] is a theorem of Coulon–Louvaris–Wise–Yehuda, arXiv:2607.02147v1, Theorem B.) So the critical exponents of the convex cocompact subgroups of Isom(H^n) are dense in (0,n−1), for every n ≥ 2.

## 8. Reflections, uniform increments, and the proof of Theorem B

**8.0 Conventions.** In this section Isom(H^{d+1}) acts on the ball model; S^d ⊂ R^{d+1} is the sphere at infinity with its round metric, o the centre of the ball. For a discrete group G let Λ_G be the limit set, Ω(G)=S^d∖Λ_G and δ_G the exponent of Σ_ge^{−σd(o,go)}. |γ′| is the derivative in the round metric. We use

(8.1) |γ′(x)| ≥ e^{−d(o,γo)} for x∈S^d; and for compact A ⊂ Ω(G) there is C_A with |g′(x)| ≤ C_Ae^{−d(o,go)} for all x∈A, g∈G.

A *closed ball* is a closed round ball B ⊂ S^d which is neither a point nor S^d; ι_B is the reflection in ∂B, so ι_B(S^d∖B)=int B. For a convex cocompact non-elementary G and σ ≥ 0 a *σ-measure of G* is a Borel probability measure ν on S^d with ν(gE)=∫_E|g′|^σdν for all g∈G and all Borel sets E.

(8.2) *If G is convex cocompact and non-elementary and ν is a σ-measure of G with ν(Λ_G)>0, then σ=δ_G.*

*Proof.* The restriction of ν to Λ_G, normalised, is again a σ-measure; so let ν(Λ_G)=1. Its support is a non-empty closed invariant subset of Λ_G, hence Λ_G. So c:=inf{ν(B(η,c₁)): η∈Λ_G}>0 for each c₁>0. Let ξ∈Λ_G, ρ∈(0,1], and let x be the point on the ray from o to ξ with d(o,x)=log(1/ρ). By (Q4)(i) there is γ∈G with d(x,γo) ≤ C. On B(ξ,ρ) we have |(γ^{-1})′| ≍ 1/ρ, and γ^{-1}B(ξ,ρ) contains the ball of some radius c₁>0 about γ^{-1}ξ. So cρ^σ ≤ ν(B(ξ,ρ)) ≤ Cρ^σ. Hence the maximal number of disjoint balls of radius ρ with centres in Λ_G is ≍ ρ^{-σ}. The same holds for the Patterson–Sullivan measure and δ_G. ∎

**8.1 Lemma R (shrinking reflections).** *Let G ⊂ Isom(H^{d+1}) be convex cocompact and non-elementary, Λ_G ≠ S^d. For 1 ≤ j ≤ N let B_j(r), 0<r ≤ 1, be closed balls in Ω(G) that depend continuously on r, with B_j(r) ⊂ B_j(r′) for r<r′ and with radius tending to 0 as r→0. Suppose that the balls gB_j(1), g∈G, 1 ≤ j ≤ N, are pairwise disjoint (i.e. gB_j(1)∩g′B_k(1)=∅ for (g,j)≠(g′,k)). Let ι_j=ι_{B_j(r)}, Γ_r=⟨G,ι₁,…,ι_N⟩, O_r=S^d∖(Λ_G∪∪_{g,j}gB_j(r)), E_r=Ω(G)∖∪_{g,j}g(int B_j(r)).*
(i) *Γ_r=G∗⟨ι₁⟩∗⋯∗⟨ι_N⟩ is discrete and convex cocompact. O_r is open, dense in E_r, not empty, G-invariant, and γO_r∩O_r=∅ for γ∈Γ_r∖G. Λ(Γ_r)∩E_r=∅ and Ω(Γ_r)=Γ_rE_r.*
(ii) *r↦δ(Γ_r) is continuous on (0,1].* (iii) *δ(Γ_r)→δ_G as r→0.*

*Proof.* (i) G acts properly discontinuously on H^{d+1}∪Ω(G). So the family of the balls gB_j(r) is locally finite in Ω(G); O_r is open and G-invariant. O_r meets every component U of Ω(G): otherwise U would be a locally finite disjoint union of the sets U∩gB_j, which are closed in U, so U ⊂ gB_j for one ball by connectedness; as gB_j ⊂ Ω(G) is connected, U=gB_j, but gB_j is not open. Near a point of g∂B_j there is no other ball; so O_r is dense in E_r. Every element of Γ_r is a product

(8.3) γ=g₀ι_{j₁}g₁ι_{j₂}⋯ι_{j_n}g_n, g_i∈G, g_i≠1 if 1 ≤ i<n and j_i=j_{i+1}.

If n ≥ 1, then γO_r ⊂ g₀(int B_{j₁}): g_nO_r=O_r is disjoint from B_{j_n}, ι_j maps the complement of B_j into int B_j, and g_iB_{j_{i+1}} is disjoint from B_{j_i} for 1 ≤ i<n; go from right to left. So γO_r∩O_r=∅ if n ≥ 1. Hence (8.3) represents 1 only if n=0, g₀=1, and Γ_r is the free product. If γ_i→1 in Isom(H^{d+1}), then γ_iO_r∩O_r≠∅ for large i, so γ_i∈G and γ_i=1 for large i. So Γ_r is discrete, and O_r ⊂ Ω(Γ_r).

*Λ(Γ_r)∩E_r=∅.* Fix x_\*∈O_r and suppose ξ∈Λ(Γ_r)∩E_r. As x_\*∈Ω(Γ_r), ξ=lim γ_ix_\* with distinct γ_i∈Γ_r. Infinitely many γ_i∈G is impossible, since ξ∉Λ_G. So we may assume n ≥ 1 in (8.3) for all γ_i, with first letters g^{(i)},j^{(i)}; then γ_ix_\*∈g^{(i)}int B_{j^{(i)}}. By local finiteness near ξ∈Ω(G) we may assume that (g^{(i)},j^{(i)})=(g,j) is constant; then ξ∈gB_j, and ξ∈g∂B_j as ξ∈E_r. So gι_jg^{-1}ξ=ξ and ξ=lim gι_jg^{-1}γ_ix_\*. The elements gι_jg^{-1}γ_i are distinct, and by (8.3) each of them lies in G or has first letters different from (g,j). The same argument shows ξ∈g^\*∂B_{j^\*} with (g^\*,j^\*)≠(g,j), a contradiction to the disjointness of the balls.

*Convex cocompactness.* Let U_j ⊂ H^{d+1} be the open half-space with ideal boundary int B_j and P=H^{d+1}∖∪_{g,j}gU_j. The closed half-spaces gŪ_j are pairwise disjoint and locally finite in H^{d+1}∪Ω(G). As above there is o′∈H^{d+1} outside all of them. For x∈H^{d+1} choose γ∈Γ_r such that d(o′,γx) is minimal. If γx∈gU_j, then gι_jg^{-1}γx is closer to o′, since the hyperplane g∂U_j separates o′ from γx. So γx∈P, i.e. Γ_rP=H^{d+1}. Let 𝓒 be the closed convex hull of Λ(Γ_r) in H^{d+1}. The points of S^d in the closure of 𝓒 are those of Λ(Γ_r), and the points of Ω(G) in the closure of P belong to E_r. So 𝓒∩P is closed in H^{d+1}∪Ω(G), and its image in the compact space (H^{d+1}∪Ω(G))/G is compact and contained in H^{d+1}/G. So 𝓒∩P=GK with a compact K ⊂ H^{d+1}, and 𝓒=Γ_r(𝓒∩P)=Γ_rK.

*Ω(Γ_r) ⊂ Γ_rE_r.* Let ξ∈Ω(Γ_r), x_i∈H^{d+1}, x_i→ξ. By Γ_rP=H^{d+1} and the compactness of (P∪E_r)/G (P∪E_r is closed in H^{d+1}∪Ω(G)) there are γ_i∈Γ_r with γ_ix_i∈K′ for a compact K′ ⊂ P∪E_r ⊂ H^{d+1}∪Ω(Γ_r). Let γ_ix_i→y∈K′ (subsequence). Γ_r acts properly discontinuously on H^{d+1}∪Ω(Γ_r), so γ_i takes only finitely many values, and γξ=y∈E_r for one γ∈Γ_r.

(ii) Let r_i→r∈(0,1], δ(Γ_{r_i})→σ; we have to show that σ=δ(Γ_r). Let ν_i be the Patterson–Sullivan probability measure of Γ_{r_i} (a δ(Γ_{r_i})-measure on Λ(Γ_{r_i})). Passing to a subsequence, ν_i→ν weakly. The reflections ι_{B_j(r_i)} converge to ι_{B_j(r)} with their derivatives, uniformly on S^d. So ν is a σ-measure of Γ_r. *Each x∈E_r has a neighbourhood V with V∩Λ(Γ_{r_i})=∅ for large i.* Since gB_j(r_i) ⊂ gB_j(1), only finitely many balls gB_j(r_i) (g,j; all i) meet a given compact neighbourhood of x in Ω(G). If x∉∪gB_j(r), then for large i a neighbourhood V of x is disjoint from all gB_j(r_i), so V ⊂ E_{r_i} and (i) applies. If x∈g∂B_j(r), then a neighbourhood V₁ of x is for large i disjoint from all g′B_k(r_i), (g′,k)≠(g,j). Let ρ_i=gι_{B_j(r_i)}g^{-1}; it converges uniformly to a map that fixes x; so there is a neighbourhood V ⊂ V₁ of x with ρ_iV ⊂ V₁ for large i. For y∈V either y∈E_{r_i} or ρ_iy∈E_{r_i}; so y∈Ω(Γ_{r_i}). Hence ν(E_r)=0, by invariance ν(Ω(Γ_r))=ν(Γ_rE_r)=0, and ν(Λ(Γ_r))=1. By (8.2) σ=δ(Γ_r). (One can also deduce (ii) from (i) and a theorem of McMullen, J. Differential Geom. 51 (1999), 471–515, Theorem 7.1: if Γ_i→Γ algebraically and Γ is convex cocompact, then δ(Γ_i)→δ(Γ). Apply it to a torsion-free subgroup of finite index. It does not give (iii), because the reflections degenerate as r→0.)

(iii) δ(Γ_r) ≥ δ_G. Suppose σ_i:=δ(Γ_{r_i}) ≥ σ′>δ_G for a sequence r_i→0, and let ν_i be as before. ν_i is a σ_i-measure of G, so ν_i(Λ_G)=0 by (8.2); and ν_i(E_{r_i})=0 by (i). So ν_i is carried by the disjoint sets g int B_j(r_i), and by (8.1)

 1=Σ_jΣ_{g∈G}∫_{int B_j(r_i)}|g′|^{σ_i}dν_i ≤ Σ_jν_i(int B_j(r_i))·Σ_g(C e^{−d(o,go)})^{σ_i} ≤ C′Σ_jν_i(int B_j(r_i)),

with C′ independent of i, since σ_i∈[σ′,d]. Let a_j=lim_{r→0}B_j(r)∈B_j(1). The set Y_j=Λ_G∪∪_{(g,k)≠(1,j)}gB_k(1) is closed and does not contain a_j. So for large i dist(B_j(r_i),Y_j) ≥ c, hence |ι_j′| ≤ C rad(B_j(r_i))² on Y_j. As ν_i(S^d∖(Y_j∪int B_j(r_i)))=0, ν_i(int B_j(r_i))=∫_{S^d∖B_j(r_i)}|ι_j′|^{σ_i}dν_i ≤ (C rad(B_j(r_i))²)^{σ_i}→0. This is a contradiction. ∎

**8.2 Lemma U (uniform increment).** Let 2 ≤ n ≤ d, H^n ⊂ H^{d+1} a totally geodesic subspace through o, S^{n−1}=∂H^n, and let Γ₀ be a cocompact lattice in Isom(H^n). It acts on H^{d+1} by g⊕1, i.e. trivially in the normal directions. Then Λ_{Γ₀}=S^{n−1}. A subgroup G ⊂ Γ₀ is convex cocompact in H^n if and only if it is convex cocompact in H^{d+1} (the convex hull of Λ_G is the same), with the same δ_G. The fixed point set of g≠1 in S^d is nowhere dense, so the points of S^d∖S^{n−1} with trivial stabiliser in Γ₀ are dense. If b is such a point, then every sufficiently small closed ball B about b has pairwise disjoint translates gB, g∈Γ₀. Let D₀ be such that every point of H^n is within distance D₀ of Γ₀o.

*Let B ⊂ S^d∖S^{n−1} be a closed ball with pairwise disjoint translates gB, g∈Γ₀. There is c₀>0 depending only on d,Γ₀,B,D₀ such that for every convex cocompact non-elementary G ⊂ Γ₀ the following holds. Let 𝒬={g∈Γ₀: d(go,hull Λ_G) ≤ D₀}. Then G𝒬=𝒬, G\𝒬 is finite, and Ĝ=⟨G,ι_{gB}: g∈𝒬⟩ satisfies δ(Ĝ) ≥ δ_G+c₀.*

*Proof.* G\𝒬 is finite because G acts cocompactly on hull Λ_G. Let g₁,…,g_N represent G\𝒬. As ι_{hg_jB}=hι_{g_jB}h^{-1}, Ĝ=⟨G,ι_{g_jB}: 1 ≤ j ≤ N⟩, a group as in Lemma R (choose balls B_j(r) ⊂ g_jB with B_j(1)=g_jB). Let σ=δ(Ĝ), and let (ν_x)\_{x∈H^{d+1}} be the Patterson–Sullivan density of Ĝ: ν_{γx}=γ_\*ν_x for γ∈Ĝ and dν_x/dν_y(ξ)=e^{−σb_ξ(x,y)}, b_ξ(x,y)=lim_{z→ξ}(d(x,z)−d(y,z)). Let Φ(x)=ν_x(S^d)>0. Let D_B=d(o,ι_Bo). For g∈𝒬, ρ=gι_Bg^{-1}∈Ĝ we have d(ρgo,go)=D_B, so

 ν_{go}(S^d∖gB)=ν_{go}(ρ(int gB))=ν_{ρgo}(int gB) ≤ e^{σD_B}ν_{go}(gB), hence ν_{go}(gB) ≥ c₁Φ(go), c₁=(1+e^{dD_B})^{-1}.

As the balls gB are disjoint, for all x∈H^{d+1}

(8.4) Φ(x) ≥ Σ_{g∈𝒬}ν_x(gB) ≥ Σ_{g∈𝒬}e^{−σd(x,go)}ν_{go}(gB) ≥ c₁Σ_{g∈𝒬}e^{−σd(x,go)}Φ(go).

Let (m_x) be the Patterson–Sullivan density of G, φ(x)=m_x(Λ_G)>0. Let x∈𝒬o, ξ∈Λ_G, x′∈hull Λ_G with d(x,x′) ≤ D₀, s=2D₀+1, and let y_i be the point at distance is from x′ on the ray from x′ to ξ, i=0,1,2,…. The ray lies in hull Λ_G ⊂ H^n. Choose h_i∈Γ₀ with d(h_io,y_i) ≤ D₀. Then h_i∈𝒬, the points h_io are pairwise different, d(x,h_io) ≤ is+2D₀ and b_ξ(h_io,x) ≤ −is+2D₀. So

 Σ_{g∈𝒬}e^{−σd(x,go)}e^{−δ_Gb_ξ(go,x)} ≥ Σ_{i ≥ 0}e^{−σ(is+2D₀)+δ_G(is−2D₀)} ≥ e^{−4dD₀}Σ_{i ≥ 0}e^{−(σ−δ_G)is}.

This is infinite if σ=δ_G, and ≥ c₂/(σ−δ_G) with c₂=e^{−4dD₀}/s if σ>δ_G. Integration with respect to m_x gives

(8.5) Σ_{g∈𝒬}e^{−σd(x,go)}φ(go) ≥ c₂(σ−δ_G)^{-1}φ(x) for x∈𝒬o (=∞ if σ=δ_G).

φ and Φ are G-invariant, and G×{1,…,N}→𝒬, (h,k)↦hg_k is a bijection. Let I=Σ_jφ(g_jo)Φ(g_jo)∈(0,∞). By (8.4), the symmetry of the kernel, and (8.5)

 I ≥ c₁Σ_{j,k}Σ_{h∈G}φ(g_jo)e^{−σd(g_jo,hg_ko)}Φ(g_ko)=c₁Σ_kΦ(g_ko)Σ_jΣ_{h∈G}e^{−σd(g_ko,h^{-1}g_jo)}φ(h^{-1}g_jo)=c₁Σ_kΦ(g_ko)Σ_{g∈𝒬}e^{−σd(g_ko,go)}φ(go) ≥ c₁c₂(σ−δ_G)^{-1}I.

So σ>δ_G and σ−δ_G ≥ c₀:=c₁c₂. ∎ (That a free factor strictly increases the exponent of a group of divergence type is classical: Furusawa, Tohoku Math. J. 43 (1991), 1–7, Theorem 1. New is a lower bound for the increment that does not depend on G.)

**8.3 Lemma E (exact exponents).** *Let n,Γ₀,B,c₀ be as in 8.2 and X₁=∪_{g∈Γ₀}gB. Let G ⊂ Γ₀ and G_♯ ⊃ G be convex cocompact, G non-elementary, Λ(G_♯)≠S^d, such that*
 (a) *X₁ ⊂ Ω(G_♯) and γX₁∩X₁=∅ for all γ∈G_♯∖G;*
 (b) *there are a finite set 𝒜={a₁,…,a_m} ⊂ Ω(G_♯) such that the points γa_i (γ∈G_♯, 1 ≤ i ≤ m) are pairwise different and not in X₁, and such that no function f(x)=⟨b,x⟩+e, (b,e)∈R^{d+1}×R∖0, vanishes on 𝒜;*
 (c) *δ(G_♯)<δ<δ_G+c₀.*
*Then there is a convex cocompact Γ ⊃ G_♯ with δ_Γ=δ and Λ_Γ≠S^d not contained in a round (d−1)-sphere. Γ=⟨G_♯,ι_{B′}: B′∈𝓑⟩ with a finite family 𝓑 of closed balls in Ω(G_♯) with pairwise disjoint G_♯-translates, each of which is contained in X₁ or in a ball about a point a_i whose radius can be prescribed arbitrarily small.*

*Proof.* Let g₁,…,g_N represent G\𝒬 as in 8.2. The balls γg_jB (γ∈G_♯, 1 ≤ j ≤ N) are pairwise disjoint: if γg_jB∩γ′g_kB≠∅, then γ^{-1}γ′∈G by (a), and then γg_j=γ′g_k since the translates of B under Γ₀ are pairwise disjoint, i.e. j=k and γ=γ′. By (a) and the proper discontinuity of G_♯ on Ω(G_♯) their union is closed in Ω(G_♯); by (b) it does not contain the points a_i. So there is r₀>0 such that the closed balls b_i about a_i of radius r₀ are in Ω(G_♯), and the balls γb_i, γg_jB (γ∈G_♯; i ≤ m; j ≤ N) are pairwise disjoint; and (compactness of the sphere |b|²+e²=1) no f as in (b) vanishes at points a_i′∈b_i, 1 ≤ i ≤ m. By Lemma R(iii), applied to G_♯, we may choose r₀ so small that G_\*:=⟨G_♯,ι_{b_i}: i ≤ m⟩ has δ(G_\*)<δ. Let B(r), 0<r ≤ 1, be the closed ball with the same centre as B and r times its radius. The G_\*-translates of the balls g_jB are pairwise disjoint, and g_jB ⊂ Ω(G_\*): by the choice of r₀, g_jB lies in the set O of Lemma R for G_\*, for which γO∩O=∅ if γ∈G_\*∖G_♯, O ⊂ Ω(G_\*); and for γ∈G_♯ we have seen it. So Lemma R applies to G_\* and the balls g_jB(r); let Γ_r=⟨G_\*,ι_{g_jB(r)}: j ≤ N⟩. Γ₁ ⊃ Ĝ, so δ(Γ₁) ≥ δ_G+c₀>δ. δ(Γ_r)→δ(G_\*)<δ for r→0. By continuity δ(Γ_r)=δ for some r∈(0,1); Γ:=Γ_r. For each i, ι_{b_i}(Λ_G) ⊂ Λ_Γ∩b_i, so no f as in (b) vanishes on Λ_Γ, i.e. Λ_Γ is not contained in a round (d−1)-sphere. By Lemma R(i) Λ_Γ≠S^d. The balls of 𝓑={b_i}∪{g_jB(r)} have pairwise disjoint G_♯-translates. ∎

**8.4 Proposition 9.** *Let 1 ≤ p<d, 0<δ ≤ p and 0<η<δ. There are a normalised group Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ and Λ_Γ not contained in a sphere, and a non-elementary convex cocompact subgroup G ⊂ Γ with δ−η<δ_G<δ and Λ_G ⊂ V:=R^p×{0} ⊂ R^d.*

*Proof.* *Case 1: δ ≤ 1 or δ ≤ p/2.* If δ ≤ 1 or δ<p/2, Lemma 15 of P402 gives a finite family 𝓑 of disjoint closed balls with centres on V whose reflection group G has δ−η<δ_G<δ and Λ_G ⊂ V. If δ=p/2, apply that lemma to some δ̃∈(δ−η/2,δ) and η/2 instead of δ and η. As δ ≤ 1 or δ<d/2, Lemma 16 of P402 gives a normalised convex cocompact Γ ⊃ G with δ_Γ=δ and Λ_Γ not contained in a sphere.

*Case 2: p ≥ 2, p/2<δ ≤ p.* Let n=p+1 ≤ d and let Γ₀ ⊂ Isom(H^n) be the lattice of Theorem C, H^n ⊂ H^{d+1} as in 8.2, S^p=∂H^n. Choose successively points a₁,…,a_{d+2}∈S^d∖S^p with trivial stabilisers in Γ₀ and in different Γ₀-orbits such that no non-zero f(x)=⟨b,x⟩+e vanishes at all of them. (The admissible points are dense, and a non-zero f does not vanish on a non-empty open set; so in each step the dimension of the space of the f that vanish at the chosen points can be lowered.) The orbits Γ₀a_i are discrete in S^d∖S^p. So there is a closed ball B ⊂ S^d∖S^p with pairwise disjoint translates gB (g∈Γ₀) that do not contain any of the points ga_i. Let c₀ be the constant of Lemma U for this B. By (7.5) there is a torsion-free convex cocompact G ⊂ Γ₀ with

 δ−min(η,c₀/2)<δ_G<δ.

G is not elementary, as δ_G>0, and Λ_G ⊂ S^p. Lemma E with G_♯=G and 𝒜={a_i} gives a group Γ, and we may assume that all balls B′∈𝓑 are disjoint from S^p. By Lemma R(i), applied to G and 𝓑 (with fixed radii), γO∩O=∅ for all γ∈Γ∖G, where O=S^d∖(Λ_G∪∪_{g∈G,B′∈𝓑}gB′) ⊃ S^p∖Λ_G and O ⊂ Ω(Γ). An element g∈G∖1 acts non-trivially on S^p, so its fixed points are nowhere dense in S^p. As δ_G<p, S^p∖Λ_G is a non-empty open subset of S^p. So by Baire's theorem there is a point u∈S^p∖Λ_G which is not fixed by any γ∈Γ∖1. Take u as the point ∞: a stereographic projection with pole u maps S^p to a p-plane, and we may assume that it is V. Round (d−1)-spheres of S^d correspond to spheres in the sense of §0. ∎

**8.5 Proof of Theorem B.** Let 0<η<min(1,δ), p=d−1 and let Γ,G be as in Proposition 9. V is a hyperplane, i.e. a sphere in the sense of §0, and by (Q4)(ii) for G the covering numbers satisfy N(Λ_Γ∩V,r) ≥ N(Λ_G,r) ≥ cr^{−δ_G}. By Theorem 1 of P402, min{κ(Γ),1} ≤ δ−δ_G<η, so κ(Γ)<η. ∎ (One can also use (6.1): it gives cr^{δ−δ_G} ≤ μ(V^{(r)}) ≤ Cr^{min(κ,1)}(1+log(1/r)) for every κ<κ(Γ); the first inequality holds since V^{(r)} contains ≥ cr^{−δ_G} disjoint balls of radius r/2 with centres in Λ_G.)

*Remark (orientation, torsion).* By Selberg's lemma Γ has a torsion-free subgroup of finite index that consists of orientation preserving elements. It is normalised, and it has the same limit set, exponent and Patterson–Sullivan measure, hence the same κ and α, and the same uncertainty principles. So in Theorems B and D(b),(c) one can take Γ torsion-free and orientation preserving.

*Remark (ordinary Fourier transform).* V is a hyperplane, so only linear phases are needed in the proof of Theorem B. Let κ^F(μ) be the supremum of the κ ≥ 0 with |∫e^{i⟨ξ,x⟩}dμ(x)| ≤ C_κ(1+|ξ|)^{-κ} for all ξ∈R^d. With h ≥ 0 as in §6 and a unit normal e of V, μ(V^{(r)}) ≤ ∫h(⟨e,x⟩/2r)dμ ≤ Cr∫_{|t| ≤ 1/2r}|∫e^{it⟨e,x⟩}dμ|dt. So the groups of Theorem B also satisfy κ^F(μ) ≤ δ−δ_G<η: there is no lower bound in terms of δ even for the ordinary Fourier transform.

## 9. Proof of Theorem D

**9.1 Part (a).** *α(Γ) and κ(Γ) do not depend on the normalisation:* another normalisation of Γ is obtained by a Möbius map m which is a diffeomorphism of a neighbourhood of Λ onto a neighbourhood of m(Λ). It transforms μ into a measure with a smooth positive density with respect to the new Patterson–Sullivan measure, spheres of radius ≥ R₁ that meet a small neighbourhood of Λ into spheres of radius ≥ R₁′, and the test functions φ,g of the definition of κ into such functions.

*Step 1.* Let α(Γ) ≥ α₀, let χ∈C_c^∞(R^d×R^d) vanish near the diagonal, v₁,v₂∈B(0,1), μ_i=μ(·−v_i), and

 Bf(x)=∫|x−y|^{iT}χ(x,y)f(y)dμ₂(y), B: L²(μ₂)→L²(μ₁).

*Then ‖B‖ ≤ CT^{-ε}, T ≥ 1, with ε=ε(d,α₀)>0 and C independent of v₁,v₂.* Let c(d,α₀) be the constant of Theorem A(a) and κ′=½min{c(d,α₀),α₀}; so κ′<κ(Γ) and κ′<δ, because α₀ ≤ α(Γ) ≤ δ. By Schur's test ‖B‖²=‖B^*B‖ ≤ sup_y∫|K(y,y′)|dμ₂(y′), where y runs through supp μ₂ and

 K(y,y′)=∫e^{iTϱφ(x)}g(x)dμ₁(x), ϱ=|y−y′|, φ(x)=ϱ^{-1}(log|x−y′|−log|x−y|), g(x)=χ̄(x,y)χ(x,y′).

On supp g we have |x−y|,|x−y′| ≥ c_χ>0. Let ω be a smooth function equal to 1 where |x−y|,|x−y′| ≥ c_χ and equal to 0 where |x−y| ≤ c_χ/2 or |x−y′| ≤ c_χ/2. On bounded sets the C²-norm of ωφ is bounded by a constant C=C(χ) (for ϱ ≤ c_χ/4 by the mean value theorem in y, for larger ϱ trivially). On supp g, ∇φ=ϱ^{-1}(J(x−y′)−J(x−y)), so |∇φ|=1/(|x−y||x−y′|) ≥ c. So the definition of κ(Γ), applied to the functions ωφ(·+v₁), g(·+v₁), gives |K(y,y′)| ≤ C(1+T|y−y′|)^{-κ′}. As κ′<δ, ∫|y−y′|^{-κ′}dμ₂(y′) ≤ C. So ‖B‖² ≤ CT^{-κ′}; put ε=κ′/2.

*Step 2.* By the remark in (Q3) we may choose the ball model such that Γ is normalised with respect to the stereographic projection Π:S^d∖{north pole}→R^d. Then |y−y′|=2|z−z′|(1+|z|²)^{-1/2}(1+|z′|²)^{-1/2}, z=Π(y), z′=Π(y′). So |y−y′|^{2i/h} is |z−z′|^{2i/h} times a unimodular function of z and one of z′. For small h the sets Λ(C₁h^ρ) lie in a fixed compact subset of S^d without the north pole, where Π is bi-Lipschitz with smooth Jacobian. So for the FUP with exponent d/2−δ+ε it suffices to prove, with T=2/h, Λ(r)={z∈R^d: dist(z,Λ) ≤ r}, and 𝖡f(x)=(2πh)^{-d/2}∫_{R^d}|x−y|^{iT}χ(x,y)f(y)dy,

(9.1) ‖1_{Λ(C₁h^ρ)}𝖡1_{Λ(C₁h^ρ)}‖_{L²(R^d)→L²(R^d)} ≤ Ch^{d/2−δ+ε−2d(1−ρ)}, 0<ρ<1, C₁ ≥ 1;

given ε₁>0 choose ρ with 2d(1−ρ) ≤ ε₁. Let 𝒵 be a maximal h-separated subset of B(0,C₁h^ρ); #𝒵 ≤ Ch^{-d(1−ρ)} and Λ(C₁h^ρ) ⊂ ∪_{v∈𝒵}(Λ+v)(h). So it suffices to show ‖1_{X₁}𝖡1_{X₂}‖ ≤ Ch^{d/2−δ+ε} for X_i=(Λ+v_i)(h), |v_i| ≤ 1/2, with C independent of v₁,v₂. Let μ_i=μ(·−v_i); ch^δ ≤ μ_i(B(y,2h)) ≤ Ch^δ for y∈X_i. Let f be supported in X₂ and F=𝖡f. Insert 1=μ₂(B(y,2h))^{-1}∫1_{|y−y₁|<2h}dμ₂(y₁) and put y=y₁+w:

 F(x)=∫_{|w|<2h}F_w(x)dw, F_w(x)=(2πh)^{-d/2}∫|x−y₁−w|^{iT}χ(x,y₁+w)f_w(y₁)dμ₂(y₁), f_w(y₁)=f(y₁+w)/μ₂(B(y₁+w,2h)).

In the same way ‖1_{X₁}F‖² ≤ Ch^{-δ}∫_{|w′|<2h}∫|F(x₁+w′)|²dμ₁(x₁)dw′. For fixed w,w′ the map f_w↦F_w(·+w′) is (2πh)^{-d/2} times the operator B of Step 1 for the translates of μ by v₁+w′ and v₂+w. So ‖F_w(·+w′)‖\_{L²(μ₁)} ≤ Ch^{-d/2+ε}‖f_w‖\_{L²(μ₂)}. Since ∫_{|w|<2h}‖f_w‖²_{L²(μ₂)}dw=∫|f(y)|²μ₂(B(y,2h))^{-1}dy ≤ Ch^{-δ}‖f‖², the Cauchy–Schwarz inequality in w gives ‖F(·+w′)‖\_{L²(μ₁)} ≤ Ch^{-d/2+ε}h^{d/2}h^{-δ/2}‖f‖, and ‖1_{X₁}F‖² ≤ Ch^{-δ}h^dh^{2ε−δ}‖f‖². This proves (9.1). The statement on the gap is (Q3), applied to Γ⁺ if Γ contains orientation reversing elements, as explained there. ∎

**9.2 Part (b): two groups on linked spheres.** Let d ≥ 3, p=⌊(d−1)/2⌋ ≥ 1, R^{d+1}=R^{p+1}×R^{p+1}×R^{d−1−2p}, K₁=S^p×0×0, K₂=0×S^p×0 ⊂ S^d. Then

(9.2) |x−y|²=2 for x∈K₁, y∈K₂.

(For circles this is the configuration of Lenz; see Swanepoel, arXiv:0707.0213v1, p. 1.)

**Lemma 10.** *Let 0<δ ≤ p, 0<η<δ. There are a convex cocompact Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ, Λ_Γ≠S^d not contained in a round (d−1)-sphere, and non-elementary convex cocompact subgroups G₁,G₂ of Γ with Λ_{G_i} ⊂ K_i and δ_{G₁}=δ_{G₂}∈(δ−η,δ).*

*Proof.* *Case 1: δ ≤ 1 or δ ≤ p/2.* This is contained in P402, §9.6 (proof of Theorem 5), for δ ≤ 1 or δ<p/2. For δ=p/2 the same proof works, if the family 𝓑 is taken from Lemma 15 of P402 for some δ̃∈(δ−η/2,δ) and η/2: Lemma 16 only requires δ<d/2.

*Case 2: p ≥ 2, p/2<δ ≤ p.* Let n=p+1, let Γ₀ be the lattice of Theorem C acting on the n-dimensional subspace H₁ ⊂ H^{d+1} through o with ∂H₁=K₁, extended to H^{d+1} as in 8.2, and let s∈O(d+1), s(x₁,x₂,x₃)=(x₂,x₁,x₃); sK₁=K₂, so=o. We choose in this order:

1. points a₁,…,a_{d+2}∈S^d∖(K₁∪K₂) such that no non-zero f(x)=⟨b,x⟩+e vanishes at all of them;

2. a closed ball B ⊂ S^d∖K₁ with pairwise disjoint translates gB, g∈Γ₀, such that X₁=∪_{g∈Γ₀}gB is disjoint from K₂∪{a₁,…,a_{d+2}}. (Γ₀ acts properly discontinuously on S^d∖K₁, so the union of the translates of the compact nowhere dense set K₂∪{a_i} is closed in S^d∖K₁ and nowhere dense. Take a small ball about a point outside this set with trivial stabiliser.) X₁ is closed in S^d∖K₁;

3. the constant c₀ of Lemma U for B, and by (7.5) a torsion-free convex cocompact G ⊂ Γ₀ with δ−min(η,c₀/2)<δ_G<δ;

4. ε>0 so small that the closures of the open ε-neighbourhoods 𝒩₁,𝒩₂ of K₁,K₂ in S^d are disjoint and do not contain any a_i, and that 𝒩̄₂∩X₁=∅.

For the compact set A=S^d∖𝒩₁ ⊂ Ω(Γ₀) there is C_ε such that for all g∈Γ₀∖1, x∈A

(9.3) |g′(x)| ≤ C_εe^{−d(o,go)}, dist(gx,K₁) ≤ C_εe^{−d(o,go)}.

The first inequality is (8.1). For the second we may assume that d(o,go) is large. Since g^{-1}o is then close to K₁ and x∈A, the Gromov product (g^{-1}o|x)\_o=(o|gx)_{go} is bounded, so (go|gx)_o ≥ d(o,go)−C; so gx is within Ce^{−d(o,go)} of the endpoint of the ray from o through go∈H₁, a point of K₁.

5. For N ≥ 3 let G₁=G∩Γ(N), G₂=sG₁s^{-1}. G₁ has finite index in G, so Λ_{G₁}=Λ_G ⊂ K₁, δ_{G₁}=δ_G, and Λ_{G₂}=sΛ_G ⊂ K₂. For given R only finitely many g∈Γ₀ satisfy d(o,go) ≤ R, and an element g≠1 lies in Γ(N) for finitely many N only. So min{d(o,go): g∈G₁∖1}→∞ as N→∞, and for large N

(9.4) g(S^d∖𝒩_i) ⊂ 𝒩_i for all g∈G_i∖1, i=1,2.

*The group G_♯=⟨G₁,G₂⟩.* Every product γ of n ≥ 1 factors taken alternately from G₁∖1 and G₂∖1 satisfies, by (9.4),

(9.5) γ(S^d∖𝒩_j) ⊂ 𝒩_i if the first (left) factor is in G_i and the last one in G_j.

Let O′=S^d∖(𝒩̄₁∪𝒩̄₂), a non-empty open set. By (9.5) γO′∩O′=∅ for these γ. So G_♯=G₁∗G₂, G_♯ is discrete, and O′ ⊂ Ω(G_♯). Fix x_\*∈O′ and σ∈(δ_G,δ). By (8.1), the chain rule and (9.3) (and the same for G₂), e^{−d(o,γo)} ≤ |γ′(x_\*)| ≤ ∏C_εe^{−d(o,g_io)}, where g_i are the factors of γ. So

 Σ_{γ∈G_♯∖1}e^{−σd(o,γo)} ≤ 2Σ_{n ≥ 1}(C_ε^σΣ_{g∈G₁∖1}e^{−σd(o,go)})^n.

The inner sum tends to 0 as N→∞, since it is a part of a convergent series and min d(o,go)→∞. We fix N so large that the right side is finite; then δ(G_♯) ≤ σ<δ.

*G_♯ is convex cocompact.* A point ξ∈Λ(G_♯) is called conical if there are R>0 and distinct γ_k∈G_♯ with γ_ko→ξ and d(γ_ko,[o,ξ)) ≤ R. We show first that all points of Λ(G_♯) are conical. For ξ∈G_♯(Λ_{G₁}∪Λ_{G₂}) this follows from (Q4)(i) for G₁ and G₂. Let ξ∈Λ(G_♯) be another point, ξ=lim γ_ix_\* with distinct γ_i∈G_♯. We claim that there is a sequence u₁,u₂,… with factors taken alternately from G₁∖1 and G₂∖1 such that for every k infinitely many γ_i begin with u₁u₂⋯u_k. Consider the first factors u^{(i)} of the γ_i. If infinitely many different elements of G₁∖1 occur, then γ_ix_\*∈u^{(i)}(S^d∖𝒩₁) for these i (the remaining factors map x_\* into 𝒩₂, or there are none), and by the proof of (9.3), applied to G₁, these sets shrink to points of Λ_{G₁}; so ξ∈Λ_{G₁}, a contradiction. The same holds for G₂. So one factor u₁ occurs infinitely often. Apply the same argument to u₁^{-1}ξ=lim u₁^{-1}γ_ix_\*, which is again not in G_♯(Λ_{G₁}∪Λ_{G₂}), etc. Let w_k=u₁⋯u_k, u_k∈G_{j(k)}. By (9.5) w_k^{-1}x_\*=u_k^{-1}⋯u₁^{-1}x_\*∈𝒩_{j(k)}; and w_k^{-1}ξ is a limit of points u_{k+1}⋯x_\*∈𝒩_{j(k+1)}, so it lies in the closure of 𝒩_{j(k+1)}, j(k+1)≠j(k). So |w_k^{-1}x_\*−w_k^{-1}ξ| ≥ c for all k; hence o has distance ≤ R from the geodesic with endpoints w_k^{-1}x_\*, w_k^{-1}ξ, and w_ko has distance ≤ R from the geodesic with endpoints x_\*,ξ. The w_k are distinct and x_\*∈Ω(G_♯), so w_ko→ξ, and ξ is conical.

Let 𝓒 be the convex hull of Λ(G_♯) in H^{d+1}. If 𝓒/G_♯ were not compact, there would be y_i∈𝓒 with d(y_i,o)=min_{γ∈G_♯}d(y_i,γo)→∞, and we could assume y_i→ξ∈S^d; then ξ∈Λ(G_♯). Let γ_k,R be as in the definition of a conical point. For fixed k and i→∞, d(y_i,o)−d(y_i,γ_ko) tends to the Busemann function lim_{z→ξ}(d(z,o)−d(z,γ_ko)) ≥ d(o,γ_ko)−2R. For large k this is positive, a contradiction. So G_♯ is convex cocompact.

*Application of Lemma E* to Γ₀, B, G₁ ⊂ Γ₀ (in the role of G), G_♯ and 𝒜={a_i}. An element γ∈G_♯∖G₁ can be written as γ=uγ′v with u,v∈G₁, where γ′ is an alternating product whose first and last factors are in G₂. (a) Let Y=S^d∖(K₁∪Γ₀𝒩̄₂). As 𝒩̄₂ is a compact subset of S^d∖K₁, Y is open; it is Γ₀-invariant, and X₁ ⊂ Y, since X₁ is Γ₀-invariant and X₁∩𝒩̄₂=∅. For γ=uγ′v as above vY=Y ⊂ S^d∖𝒩₂, so γ′vY ⊂ 𝒩₂ and γY ⊂ u𝒩₂, which is disjoint from uY=Y. As G₁ acts properly discontinuously on Y ⊂ Ω(Γ₀), it follows that Y ⊂ Ω(G_♯) and γY∩Y=∅ for γ∈G_♯∖G₁. This contains (a). (b) a_i∈O′, so γa_i∉O′ for γ≠1, and the points γa_i are pairwise different. γa_i∉X₁: for γ∈G₁ this holds since a_i∉X₁=γ^{-1}X₁. For γ=uγ′v we have va_i∉𝒩₂ (v=1, or va_i∈𝒩₁ by (9.4)), so γa_i∈u𝒩₂, which is disjoint from uX₁=X₁. (c) δ(G_♯)<δ<δ_G+c₀/2<δ_{G₁}+c₀. By Lemma E there is a convex cocompact Γ ⊃ G_♯ with the required properties. ∎

**9.3 Part (b): conclusion.** Let Γ,G₁,G₂ be as in Lemma 10 (we may assume η<δ), δ′=δ_{G_i}. A rotation of S^d, which does not change |x−y|, makes Γ normalised for the stereographic projection from the north pole. Let χ∈C_0^∞({y≠y′}) be equal to 1 near K₁×K₂, and X_i=Λ_{G_i}(c₀′h) ⊂ S^d. By (9.2), log|x−y|²=log 2+O(c₀′h) on X₁×X₂; so |x−y|^{2i/h}=2^{i/h}e^{iθ(x,y)} with |θ| ≤ 1, if c₀′ is small. Hence |𝓑_χ(h)1_{X₂}| ≥ (2πh)^{-d/2}cos(1)|X₂| on X₁. By (Q4)(ii) for G_i, X_i contains ≥ ch^{−δ′} disjoint balls of radius ch, so |X_i| ≥ ch^{d−δ′}. Since X₁∪X₂ ⊂ Λ_Γ(C₁h^ρ) for all ρ∈(0,1), C₁ ≥ 1 and small h,

(9.6) ‖1_{Λ(C₁h^ρ)}𝓑_χ(h)1_{Λ(C₁h^ρ)}‖ ≥ (2πh)^{-d/2}cos(1)(|X₁||X₂|)^{1/2} ≥ ch^{d/2−δ′}.

If β is an admissible exponent, then β−ε₁ ≤ d/2−δ′ for all ε₁>0; so β ≤ d/2−δ′<d/2−δ+η. ∎

**9.4 Part (c).** Let p=⌊d/2⌋<d, V=R^p×{0}, and let A be the orthogonal matrix with Ae_i=e_{p+i}, Ae_{p+i}=e_i for i ≤ p, and Ae_d=e_d if d is odd. Then Φ(x,y)=⟨x,Ay⟩=0 for x,y∈V. Let η<δ, let Γ,G be as in Proposition 9, δ′=δ_G∈(δ−η,δ), Λ_G ⊂ V. For b∈C_c^∞(R^d×R^d), b=1 near Λ_Γ×Λ_Γ, let 𝓑_hf(x)=(2πh)^{-d/2}∫e^{iΦ(x,y)/h}b(x,y)f(y)dy. For x,y∈X:=Λ_G^{(c₀′h)}, |Φ(x,y)| ≤ Cc₀′h ≤ h if c₀′ is small. So |𝓑_h1_X| ≥ (2πh)^{-d/2}cos(1)|X| on X, and

(9.7) ‖1_{Λ_Γ^{(h)}}𝓑_h1_{Λ_Γ^{(h)}}‖_{L²→L²} ≥ (2πh)^{-d/2}cos(1)|X| ≥ ch^{d/2−δ′} ≥ ch^{d/2−δ+η} for small h.

This is the precise form of (c). ∎

## 10. What this does and does not settle

1. *Fourier decay.* The question for which δ the decay rate can be chosen to depend only on δ (and d) is answered in every dimension, in the class of all convex cocompact groups whose limit set is not contained in a sphere: exactly for δ>d−1. For all δ the necessary and sufficient additional information is a lower bound for the sphere exponent α(Γ); constants (of non-concentration, of the coding, …) do not matter. Not settled: the size of the optimal c(d,α₀). For d=2 and δ ≥ δ₀ it is comparable to α, with constants that depend only on δ₀ (P402, Theorem 3); for d ≥ 3 our c(d,α₀) comes from the theorem of He and de Saxcé and is not explicit. For δ∈(d−1,d) we do not discuss for which δ groups with δ_Γ=δ exist; by Theorem C with n=d+1 the critical exponents of convex cocompact groups are dense in this interval.

2. *Essential gap.* Theorem D(a) gives an improvement over d/2−δ that depends only on d and a lower bound for α(Γ). It is *not* proved here that the improvement of the *gap* degenerates for some fixed δ, and it is not proved that it does not. For d=2 it does not (P402, Theorem 6), and for d=3 it does not either (`NOTE-GAP-DIMENSION-THREE.md`). The same holds for d=4 (`NOTE-GAP-DIMENSION-FOUR.md`), and for d ≥ 5 and δ>⌊(d−2)/3⌋ (`NOTE-GAP-ABOVE-OBSTRUCTION.md`, 31 December 2026; for δ>⌊(d−3)/2⌋ also `NOTE-GAP-ODD-DIMENSIONS.md` for odd d and `NOTE-GAP-EVEN-DIMENSIONS.md` for even d). For d ≥ 3 and δ ≤ ⌊(d−1)/2⌋, Theorem D(b) shows that the fractal uncertainty principle alone cannot give a uniform improvement. For ⌊(d−1)/2⌋<δ ≤ d/2 even a uniform gain in the uncertainty principle is open (for d=3: 1<δ ≤ 3/2). (This was settled later: there the gain has a positive lower bound that depends only on d and δ, see `NOTE-ODD-DIMENSIONS.md` and `NOTE-EVEN-DIMENSIONS.md`.)

3. The statements are about convex cocompact groups; cusps are not considered. In Theorems B and D(b),(c) the groups may be taken torsion-free and orientation preserving (remark in 8.5). *When can they be taken free?* Let p=d−1 in Theorem B, p=⌊(d−1)/2⌋ in D(b), p=⌊d/2⌋ in D(c). For δ ≤ 1 or δ ≤ p/2 always: there Γ is a free product of groups of order 2. For p/2<δ ≤ p, p ≥ 2, they may be taken free whenever (7.5) can be satisfied by free groups G, because Γ is a free product of one or two copies of (a subgroup of finite index of) G and of groups of order 2. For p=2 this is always possible (Bowen, Geom. Topol. 13 (2009), Theorem 1.4 and Remark 1). For p ≥ 3 it is possible for δ up to some ω>p/2 (Coulon–Louvaris–Wise–Yehuda, Theorem B). If p+1 ≥ 4 is even and δ is close to p, the group G of our construction, hence Γ, is never virtually free (Bowen, arXiv:1303.5963v4, Duke Math. J. 164 (2015), 569–615, Corollary 1.4). For odd p+1 ≥ 5 and δ close to p we do not know.

## 11. What is new and what is due to others

**New, as far as we know:** Theorem A for d ≥ 3 (the rate depends only on d and a lower bound α₀ of the sphere exponent, and not on the constants of non-concentration; in particular only on d and δ if δ>d−1; α(Γ)>0 means that Λ is not contained in a sphere, i.e. that Γ⁺ is Zariski dense); Theorem B for the whole range δ ≤ d−1 with exact δ, hence the dichotomy at δ=d−1 for all d ≥ 3; Theorem C for n ≥ 4; Lemma U; Theorem D in the stated generality.

**Due to others.**
- *Bourgain–Dyatlov*, arXiv:1704.02909: d=1, uniform rate depending only on δ, and the scheme of proof (words with blocks, Cauchy–Schwarz, multiplicative convolution). In §1.1 (v2, 17 May 2017) they note for a cocompact Γ ⊂ SL₂(R), i.e. Λ=R∪{∞} ⊂ ∂H³ and δ=1, that the Fourier decay fails, that the uncertainty principle of [DZ, Def. 1.1] still holds, and that the general uncertainty principle fails for the phase Im(zw), which vanishes on R×R: forerunners of Theorems A(b) and D(c). *Li–Naud–Pan*, arXiv:1902.01103: its form for Schottky groups in PSL₂(C); they remark that for fixed δ<1 there is no uniform rate and that in higher dimensions extra quantities will appear.
- *He–de Saxcé*, arXiv:2204.11453v2: Fourier decay of multiplicative convolutions in semisimple algebras, here M_d(R). The use of the box (Gowers–Cauchy–Schwarz) inequality to verify the hypothesis on the determinant from the hypothesis on hyperplanes is ours, but both the inequality and the idea to pass to additive convolutions (their Corollary 2.11) are known.
- *Khalil*, arXiv:2404.09424, and *Baker–Khalil–Sahlsten*, arXiv:2407.16699v3: polynomial decay for Patterson–Sullivan measures of Zariski dense convex cocompact groups in all dimensions, and a gap d/2−δ+ε for δ ≤ d/2, by L²-flattening, with exponents that depend on the affine non-concentration constants (C,α) of μ. They observe that the exponents of Bourgain–Dyatlov and Li–Naud–Pan depend only on α, while theirs depend on C and α, and ask for the removal of the dependence on C (Remarks 1.10(2) and 1.23). Theorem A and Theorem D(a) do this (with round spheres and hyperplanes instead of affine hyperplanes at all scales; by Lemma S the exponents α are the same); by Theorems B and D(b) the dependence on α cannot be removed for δ ≤ d−1 resp. δ ≤ ⌊(d−1)/2⌋, for the decay resp. for the uncertainty principle; for the gap itself it can be removed for δ>⌊(d−2)/3⌋, as was proved later, and the rest is open (§10, item 2). *Khalil*, arXiv:2305.00527v3 (28 December 2024), Remark 1.3: the strip in his theorem on exponential mixing depends only on the non-concentration of μ near proper generalised sub-spheres. *Backus–Leng–Tao*, arXiv:2302.11708v3: gap d/2−δ+ε₀ for Zariski dense Γ by Dolgopyat's method, with explicit ε₀ depending on δ, the regularity constant and a nonorthogonality constant. *First gaps beyond d/2−δ:* Naud (Ann. Sci. École Norm. Sup. 38 (2005), 116–153) for surfaces, Stoyanov (Nonlinearity 24 (2011), 1089–1120) in higher dimensions, as quoted by Dyatlov–Zahl and Backus–Leng–Tao. *Dyatlov–Zahl*, arXiv:1504.06589: the uncertainty principle implies a gap.
- *P402* (first text of this project): d=2, Theorem B for δ ≤ 1 or δ<(d−1)/2, D(b),(c) for δ ≤ 1 or half of the range; the mechanisms (mass near spheres; planes on which the bilinear phase vanishes; linked spheres). Sources of the first two, named in P402: *Fraser*, arXiv:2606.13170v1 (11 June 2026), Corollaries 2.10, 2.11 and 4.2: mass near hyperplanes bounds the Fourier dimension; his Theorem 5.5 on Patterson–Sullivan measures uses parabolic points. *Backus–Leng–Tao*, Example 1.9: for two orthogonal segments the uncertainty principle fails. *Li–Zhang*, arXiv:2612.01951v1, Theorem 1.1: a pair of discrete self-similar Cantor sets satisfies an uncertainty principle if and only if the limit sets do not contain a pair of complementary orthogonal affine subtori (the discrete analogue).
- *Critical exponents.* λ₀=δ(n−1−δ): Elstrodt, Patterson, Sullivan, Corlette. The estimate (7.1) for hyperplanes in congruence covers is in the spirit of *Millson* (1976; this paper is not openly available and was not consulted); compare *Belolipetsky–Thomson*, arXiv:1008.2646v4 (17 March 2011), Lemma 3.1, a generalisation of a lemma of Margulis and Vinberg: a subgroup Γ′ of finite index (in the proof a congruence subgroup) such that for each h∈Γ′ the hyperplane hH₀ is equal to H₀ or disjoint from H₀∪⋯∪H_k. The proof is given in §7. The localisation (7.4) is the IMS formula. *Coulon–Louvaris–Wise–Yehuda*, arXiv:2607.02147v1 (2 July 2026): for free groups and closed surface groups acting convex cocompactly on a hyperbolic space the exponents of the finitely generated (free) subgroups are dense in [0,ω_G]; for every group G acting properly on a proper geodesic hyperbolic space the exponents of its free convex cocompact subgroups are dense in an interval [0,ω_𝓕], ω_𝓕 ≥ ω_G/2. Their geometric proof (a graph of large girth is changed at one edge at a time, each change costs O(1/girth)) has the same architecture as our proof of Theorem C; lattices in Isom(H^n), n ≥ 3, are not covered by their full density theorem, Theorem A (for n=3 see Bowen and Rao below). With their Theorem B, Theorem C gives density in the whole interval [0,n−1] for the convex cocompact subgroups of Γ₀. So "growth density" in the sense of their Problem 1.3 holds for every hyperbolic n-manifold whose group is commensurable with Γ₀; and by their Remark 4.18 and Corollary 4.20 every number in [0,n−1] is the exponent of a subgroup of Γ₀ (in general not finitely generated).
- *The endpoint n−1.* That n−1 is a limit of exponents of convex cocompact subgroups of infinite index was known for these lattices: C. *McMullen*'s construction, described in *Magee*, arXiv:1112.2004v3 (10 Oct 2013), §6, and *Brody–Reyes*, arXiv:2404.01511v1 (1 Apr 2024), Corollary 1.10 (torsion-free cocompact lattices of simplest type, n ≥ 3), by means of the theorem of Li–Wise on compact special cube complexes. Magee treats the forms x₁²+⋯+x_n²−√p·z², p prime; for p=2, Q(x,√2z)=√2(x₁²+⋯+x_n²−√2z²), so his lattice is commensurable with Γ₀. New in Theorem C is the density in between.
- *n=2 and n=3.* Here more than Theorem C is known: *Bowen*, arXiv:0802.0185v5, Geom. Topol. 13 (2009), 3021–3054, Theorem 1.4 and Remark 1 (free convex cocompact subgroups of every lattice), and *Rao*, arXiv:2302.01995v2, Geom. Topol. 29 (2025), 495–548, Theorem 1.2 (surface subgroups of cocompact Kleinian groups). In Isom⁺(H³) every value in (0,2) is the exponent of a free convex cocompact group (Bowen, Remark 1).
- *Changing a covering at one place at a time*, with a small effect on the bottom of the spectrum, is used for finite coverings by *Magee*, arXiv:2403.00928v2 (Theorem 1.1), and *Hide–Petri–Roig-Sanchis–Thomas*, arXiv:2512.13139v1 (Theorem 1.3 and §7).
- *Sections 7–9, smaller points.* Cells: Bergeron–Haglund–Wise. Continuity of the exponent: McMullen 1999. Strict increase of the exponent under free products: Furusawa 1991. Linked spheres: Lenz. (See the places in the text.)
- *Peng–Wu*, doi:10.5281/zenodo.25736469, v1.0.1 (29 December 2026): essential gaps for every non-elementary convex cocompact hyperbolic manifold of dimension d+1 ≥ 3 with 0<δ<d (Theorem 1.1), with an explicit lower bound for the improvement over the pressure line that depends on an Ahlfors constant and on the directional spread of Λ in the smallest round sphere containing it (Theorem 1.3); no improvement is common to all groups of a given dimension. (In their examples δ→0.) The bound depends on constants of μ and Λ, so it does not contain Theorem D(a). *Lequen–Sahlsten*, arXiv:2607.18010: explicit rates for Fuchsian Schottky groups with δ>1/2.

*Search* (30 December 2026): arXiv listings by title and abstract for critical exponents, growth spectra and Hausdorff dimensions of limit sets of subgroups of lattices, for Fourier decay of Patterson–Sullivan measures and for essential gaps, and the citation lists named in P402. No paper containing Theorem A, B or D, or Theorem C for n ≥ 4, was found.

## 12. Changes with respect to version 1

Version 1 is the file with sha256 8a20ead892438a1f2b13441626defc2bb7c8a0d0f9bd98185b08ecaff75c149a. It was read in two external audits: A (Sections 0–6 and Theorem D(a)) and B (Sections 7–11). Both found no gap: "valid with minor fixes". The statements of the theorems are the same, except that Theorem A(b) is now written without a superfluous minimum and the upper bound in (0.1) is sharper. In the proofs one paragraph was added (item 1). The sources named below were opened for this version, and only what was read there is quoted; Li–Wise, Naud, Stoyanov, Bergeron–Haglund–Wise, Margulis–Vinberg and Lenz are quoted from the papers named with them, and Millson's paper was not available.

*Mathematical content*
1. (Q3) and the end of §9.1: groups with orientation reversing elements. [DZ] treat orientation preserving groups; the passage from Γ⁺ to Γ is added (A: F1; B: 5).
2. §0: κ(Γ) ≤ 1 and α(Γ) ≤ 1 for every Γ, with proofs. So Theorem A(b) reads κ(Γ) ≤ α(Γ) (version 1: min{κ(Γ),1} ≤ α(Γ)), and min(δ,1) replaces δ in (0.1); end of the proof in §6 (A: F3).
3. §6: new Lemma S with proof: α(Γ)>0 if and only if Λ is not contained in a sphere, if and only if Γ⁺ is Zariski dense; α(Γ) is equal to the exponent of affine non-concentration of Baker–Khalil–Sahlsten. The words "no Zariski density" in §§0 and 11 are replaced (A: F4, remark R2). The lemma is not used in the proofs of Theorems A–D.
4. End of §5: remark on d=2, a second proof of Theorem A(a) in this case (A: remark R3). Not used.
5. Definition of κ(Γ): complex-valued g (A: F2).
6. Corollary in §0: inf∅=+∞ (A: F8; B: 6).
7. §10, item 3: a false sentence is corrected. Version 1 said that for the new range of δ the groups of Theorems B and D(b),(c) may not be taken free. The text now says when they can be taken free (B: 1). No proof was affected.
8. §10, item 1: for d=2 the constants depend on a lower bound δ₀ of δ (A: F5; B: 7).

*Notation*

9. Conventions: the double use of the letters s,τ,ρ,c_• is explained; in Lemma 6 c₃=1/2; in the proof of Lemma 3 the constants are called c′,c″ (A: F7). (Q4): a remark on torsion.
10. (Q6): Theorem 1 and (6.1) of P402, used in §8.5, are listed (B: 11).

*Credits*

11. §7 and §11: McMullen's construction (in Magee, arXiv:1112.2004v3, §6) and Brody–Reyes, Corollary 1.10, for the endpoint n−1; version 1 named Li–Wise for it. Bowen (2009) and Rao for n=2 and n=3 (B: 2, 3). The last sentence of "Search" is changed accordingly.
12. §7: the density theorem of Coulon–Louvaris–Wise–Yehuda used there is their Theorem B, not "Theorem 1.2"; §11: what their Theorems A and B cover, and the consequence for their Problem 1.3 (B: 4, 9).
13. (7.1): "in the spirit of Millson", with Belolipetsky–Thomson, Lemma 3.1 (B: 13).
14. §11: Peng–Wu described exactly (A: F6; B: 10). Baker–Khalil–Sahlsten: Remarks 1.10(2) and 1.23, and in what sense the dependence on α cannot be removed (A: F6; B: 8). Khalil, arXiv:2305.00527v3, Remark 1.3 (A: F6). Bourgain–Dyatlov on limit sets in a circle (A: F6; there the place is given as Section 1.3; in arXiv v2 it is Section 1.1, and (1.3) is the number of a formula in it).
15. §11: the credits named in P402 are restored: Fraser; Backus–Leng–Tao, Example 1.9; Li–Zhang; Naud; Stoyanov (A: F6; B: 12).
16. Optional credits of audit B: McMullen 1999, Theorem 7.1 (after Lemma R(ii); read in the author's version of 3 October 1997); Furusawa 1991, Theorem 1 (after Lemma U); Lenz, in Swanepoel's paper (after (9.2)); Bergeron–Haglund–Wise, in Bergeron–Wise, §4 (cells in §7); Magee, arXiv:2403.00928v2, and Hide–Petri–Roig-Sanchis–Thomas (§11).
