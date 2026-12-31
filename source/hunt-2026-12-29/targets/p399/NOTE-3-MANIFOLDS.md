*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). The two audits `AUDIT-1-3-MANIFOLDS.md` and `AUDIT-2-3-MANIFOLDS.md` in this folder are about this text (sha256 of the original file: 58367fbfd2b34d7ee2a4f0d8abb75cd249da5c1223b626cdabab43692409414d; only the line under the title and one name of a file are changed here). Their small corrections are not carried out in this note. The paper `papers/p399-essential-gap-convex-cocompact-hyperbolic-3-manifolds.pdf` contains the complete proof with all corrections. The proof is unrefereed and has not been checked by a human.*

# An essential spectral gap for every convex cocompact hyperbolic 3-manifold

30 December 2026.

## 0. Statement

**Theorem G.** *Let Γ ⊂ PSL₂(C) be a non-elementary convex cocompact group with limit set Λ ≠ Ĉ (i.e. δ_Γ<2). Then Λ satisfies the fractal uncertainty principle of Dyatlov–Zahl [DZ, Def. 1.1] with some exponent β=β(Γ)>0. Hence, if Γ is torsion-free, M=Γ\H³ has an essential spectral gap: for some β>0 there are only finitely many resonances with Im λ>−β.*

Round circles in Λ are allowed; Zariski density is not assumed. β depends on Γ and is not computed.

**Structure.** §1: circles contained in Λ are locally finite and never tangent. §2: reduction to dyadic levels; the classes. §3: a point at which Λ is not circular at a positive proportion of the scales gives a gain (method of Badalucco–Franchi [BF] with multipliers adapted to the point). §4: points that are circular at almost all scales give a gain by one-dimensional oscillatory integrals. §5: end of the proof.

**Conventions.** C≥1, c∈(0,1] denote constants depending on Γ (normalised as below), on the cut-off χ and on N; they change from line to line. Constants with an index are fixed. Other dependences are stated. û(ξ)=∫u(x)e^{-2πi⟨x,ξ⟩}dx, m(D)u=(mû)^∨. A *circle* is a round circle in C or a line (radius ρ_C∈(0,∞]). For a circle C let g_C(z)=a|z|²+2Re(b̄z)+e, |b|²−ae=1, be its normalised equation (unique up to sign, |a|=1/ρ_C) and n_C(z)=az+b; so |n_C|²=1+ag_C,

(0.1) dist(z,C) ≤ |g_C(z)| ≤ dist(z,C)(2+dist(z,C)/ρ_C), ∇g_C=2n_C.

S^{(r)} is the open r-neighbourhood, S_{z,ϱ}(w)=(w−z)/ϱ, o₁=(0,1)∈H³=C×(0,∞).

**Quoted results.**
(QA) [DZ] Dyatlov–Zahl, arXiv:1504.06589v3, Definition 1.1 and Theorem 3 (quoted in `../p402/NOTE.md`, (Q3)).
(QB) Kovrijkine's theorem as stated in [BF] Badalucco–Franchi, arXiv:2612.35433v1, Section 3 ("Theorem (Kovrijkine)", label thm:thick, sketch of proof in their appendix): *there is an absolute C_K ≥ 1 such that, if 𝒯⊂R is measurable with |𝒯∩I| ≥ γℓ for every interval I of length ℓ, and q∈L²(R) has q̂ supported in an interval of length λ, then ‖q‖\_{L²(𝒯)} ≥ (γ/C_K)^{C_K(ℓλ+1)}‖q‖_{L²(R)}.*
(QC) Facts on convex cocompact groups: Γ acts cocompactly on hull(Λ) ⊂ H³, contains no parabolic elements, and Λ is nowhere dense if Λ≠Ĉ.

## 1. Circles in the limit set

We conjugate Γ such that ∞∈Ω(Γ); then Λ⊂B(0,R₀)⊂C is compact. 𝒞_Λ is the set of circles contained in Λ. For a circle C let P_C=hull(C)⊂H³ be the plane that it bounds. If C∈𝒞_Λ then P_C⊂hull(Λ).

**Proposition 1.1.** (i) *No two different circles of 𝒞_Λ are tangent.* (ii) *𝒞_Λ is locally finite: each compact subset of H³ meets P_C for only finitely many C∈𝒞_Λ.*

*Proof.* Let G=PSL₂(C), C₀=R∪{∞}, n_z=(1 z; 0 1), U={u_s=n_s: s∈R}, V={v_s=n_{is}: s∈R}, A={a_t=diag(e^{t/2},e^{-t/2})}, a_tn_za_{-t}=n_{e^tz}, H=PSL₂(R)⊃U,A. Let 𝒴={g∈G: gC₀⊂Λ}. It is closed, Γ𝒴H=𝒴, and for g∈𝒴 the point g·o₁ lies in P_{gC₀}⊂hull(Λ); so X:=Γ\𝒴 is a compact H-invariant subset of Γ\G. The circles g v_sC₀=g(R+is), s∈R, are tangent to gC₀ at g∞, and each pair of different tangent circles is of the form gC₀, gv_aC₀, a≠0.

(i) Suppose x₀,x₀v_a∈X, a≠0. Let Z be a minimal non-empty closed U-invariant subset of the closure of x₀U. As U and V commute, Z⊂X and Zv_a⊂X.

*Step 1. There are z∈Z and g_i→1 in G with g_i∉U, zg_i∈Z.* Otherwise zU is open in Z for z∈Z, so Z=zU by minimality; Z is compact, so zU is not homeomorphic to R and z has a non-trivial stabiliser in U. Then Γ contains a parabolic element, a contradiction.

*Step 2. Either Zv_s=Z for all s∈R, or there are l_i∈AN∖U (N=UV), l_i→1, with Zl_i=Z.* We use: if z_i∈Z, g_i∈G, z_ig_i∈Z and u_{s_i}g_iu_{-s_i′}→l, then z_iu_{-s_i}∈Z and (z_iu_{-s_i})(u_{s_i}g_iu_{-s_i′})∈Z, so Zl∩Z≠∅ by compactness; if moreover l normalises U, then Zl is a minimal U-invariant closed set, and Zl=Z.
 (a) *Suppose z_i∈Z, z_ig_i∈Z with g_i=(α_i β_i; 0 α_i^{-1})→1 and Im α_i^{-2}≠0 for all i.* We have u_sg_iu_{-s′}=(α_i, β_i+α_i(sα_i^{-2}−s′); 0, α_i^{-1}). For σ∈R choose s=σ/Im α_i^{-2}, s′=s Re α_i^{-2}+Re(β_i/α_i). Then the limit is v_σ. So Zv_σ=Z for all σ.
 (b) *Suppose g_i=(α_i β_i; γ_i δ_i) is as in Step 1 with γ_i=0 for infinitely many i.* If Im α_i^{-2}≠0 infinitely often, (a) applies. Otherwise (for large i) α_i is real, g_i∈AN∖U, and Zg_i=Z.
 (c) *Suppose γ_i≠0 for all i.* Put q_i(s)=(β_i+sδ_i)/(α_i+sγ_i) and E_i(s)=max(|sγ_i|,|Im q_i(s)|). For |sγ_i| ≤ 1/2 and large i, E_i is finite and continuous, E_i(0)→0, and E_i ≥ 1/2 at s=1/(2|γ_i|). For σ∈(0,1/2) let s_i>0 be the first s with E_i(s)=σ, s_i′=Re q_i(s_i). Then u_{s_i}g_iu_{-s_i′} has the entries α_i+s_iγ_i, i(α_i+s_iγ_i)Im q_i(s_i), γ_i, δ_i−s_i′γ_i, and determinant 1. After passing to a subsequence its limit is l_σ=(λ, iλη; 0, λ^{-1}) with max(|λ−1|,|η|)=σ. [The entry δ_i−s_i′γ_i is determined by the others and the determinant.] So l_σ∉U, l_σ→1 for σ→0, and Zl_σ∩Z≠∅. If Im λ^{-2}≠0 for a sequence σ→0, then (a) applies. Otherwise λ is real and Zl_σ=Z for small σ.

*Step 3.* Let L={g∈AN: Zg=Z}, a closed subgroup containing U. If the second case of Step 2 holds, L/U is a non-discrete closed subgroup of AN/U≅A⋉V, so it contains a one-parameter group: V or v_b^{-1}Av_b for some b∈R. So we have two cases.
 *Case V:* Zv_s=Z⊂X for all s. For z=Γg∈Z we get g(R+is)⊂Λ for all s∈R, so g(C)⊂Λ and Λ=Ĉ, a contradiction.
 *Case v_b^{-1}Av_b:* Z′:=Zv_b^{-1} satisfies Z′a_t=Z′ for all t, Z′v_b=Z⊂X, Z′v_{a+b}=Zv_a⊂X. One of b, a+b is ≠0; call it c. As X is A-invariant, X⊃Z′v_ca_t=Z′a_t(a_{-t}v_ca_t)=Z′v_{e^{-t}c} for all t. So for Γg′∈Z′ we have g′(R+is)⊂Λ for all s with the sign of c, and Λ contains an open set, a contradiction.

(ii) Suppose P_{C_i} meets a fixed compact set for different C_i∈𝒞_Λ. After passing to a subsequence C_i→C_∞, a circle; C_∞∈𝒞_Λ because Λ is closed, and we may assume C_i≠C_∞. In the hyperboloid model H³⊂R^{3,1} let u_i,u_∞ be unit normal vectors of the planes, u_i→u_∞, ⟨u_i,u_∞⟩→1. The function p↦|⟨p,u_∞⟩| on P_{C_i} takes values tending to 0 (near a fixed point of P_{C_∞}) and is unbounded (near a point of C_i∖C_∞). So there is p_i∈P_{C_i} with |⟨p_i,u_∞⟩|=1. Since p_i∈hull(Λ), there are γ_i∈Γ with γ_ip_i in a compact set F. The unit vectors γ_iu_i and γ_iu_∞ satisfy ⟨γ_iu_i,γ_ip_i⟩=0, |⟨γ_iu_∞,γ_ip_i⟩|=1, so they stay in a compact set. Pass to limits w′,w″ and γ_ip_i→p′∈F. The corresponding circles C′=lim γ_iC_i, C″=lim γ_iC_∞ are contained in Λ; C′≠C″ because ⟨p′,w′⟩=0≠⟨p′,w″⟩; and ⟨w′,w″⟩=1, so w′−w″ is a non-zero null vector orthogonal to w′ and w″, i.e. C′ and C″ are tangent. This contradicts (i). ∎

**Model sets.** Fix c_χ∈(0,1/4) with 1/c_χ ≥ R₀+2; it will be chosen in §4.1, depending only on Γ. For x₀∈B(0,R₀+1) let m_{x₀}(y)=1/conj(y−x₀)=(y−x₀)/|y−x₀|². Let ℳ consist of the identity and all m_{x₀}, −m_{x₀}. A *model set* is Λ′=m(Λ), m∈ℳ, with the set of circles 𝒞′=m(𝒞_Λ) (lines are possible); K_χ:=B(0,4/c_χ).

**Lemma 1.2.** *There are constants depending only on Γ, c_χ such that for every model set Λ′, z∈Λ′∩K_χ and 0<ϱ ≤ 1:*
(G0) *S_{z,ϱ}Λ′=gΛ and S_{z,ϱ}𝒞′=g𝒞_Λ for some g in a fixed compact set 𝒢⊂Isom(H³);*
(G1) *for D ≥ 1 at most N(D) circles C∈𝒞′ with ρ_C ≥ ϱ meet B(z,Dϱ);*
(G2) *for different C,C′∈𝒞′ with ρ_C,ρ_{C′} ≥ ϱ and w∈B(z,2ϱ): max{|g_C(w)|/ϱ, |g_{C′}(w)|/ϱ, |Im(n_C(w)conj n_{C′}(w))|} ≥ c₀;*
(G3) *every disc of radius ϱ with centre in B(0,3/c_χ) contains a disc of radius ν₀ϱ disjoint from Λ′;*
(G4) *for every L₂ ≥ 1 there are L₁ ≥ 2L₂ and c₁₁∈(0,1/8) (depending on Γ,c_χ,L₂) such that: if I is a segment of length L₁ϱ ≤ 1 with midpoint w∈B(0,3/c_χ) and dist(ξ,Λ′) ≤ c₁₁ϱ for all ξ∈I, then there is C∈𝒞′ with ρ_C ≥ L₂ϱ and dist(ξ,C) ≤ ϱ/8 for all ξ∈I with |ξ−w| ≤ L₂ϱ.*

*Proof.* (G0) For m=id: the points (z,ϱ), z∈Λ, ϱ ≤ 1, are within bounded distance of hull(Λ) (for small ϱ a geodesic from z to a point of Λ at distance ≥c from z passes at height ϱ within horizontal distance Cϱ² of z), so dist((z,ϱ),γo₁) ≤ D for some γ∈Γ; then g=S_{z,ϱ}γ satisfies dist(go₁,o₁) ≤ D and gΛ=S_{z,ϱ}Λ. For m=±m_{x₀}, z=m(z₀): |z| ≤ 4/c_χ gives |z₀−x₀| ≥ c_χ/4, and the extension p↦±(p−x₀)/|p−x₀|² of m to the half-space maps (z₀,ϱ) to a point within bounded distance of (z,ϱ). So g=S_{z,ϱ}mγ, with γ chosen for (z₀,ϱ), is in a compact set.
(G1) The plane of a circle of radius ≥1 that meets B(0,D) meets a compact set F_D⊂H³ (it has a point at height 1 above B(0,D+1)). By (G0) the number in question is ≤ #{C̃∈𝒞_Λ: P_{C̃}∩𝒢^{-1}F_D≠∅}<∞ (Prop. 1.1).
(G2) After rescaling by S_{z,ϱ} (g_C is replaced by g_C/ϱ, n_C does not change) the circles are gC̃,gC̃′ with g∈𝒢 and different C̃,C̃′ from a finite set. The maximum is a continuous function of (g,w)∈𝒢×closure of B(0,2) (on the compact set where both radii are ≥1). If it vanished somewhere, gC̃ and gC̃′ would have a common point with the same tangent there, and C̃,C̃′ would be equal or tangent.
(G3) Otherwise (G0) gives g_i→g in 𝒢 such that g_iΛ is 1/i-dense in a fixed disc; then gΛ contains a disc, a contradiction to (QC).
(G4) If this fails for some L₂, there are L₁^{(i)}→∞, c₁₁^{(i)}→0, model sets Λ_i′, ϱ_i ≤ 1/L₁^{(i)} and segments I_i. Rescale by S_{z_i,ϱ_i} with z_i∈Λ_i′ close to the midpoint. By (G0) the sets become g_iΛ, g_i→g after passing to a subsequence, and the segments converge to a line ℓ through 0, ℓ⊂gΛ. So ℓ∪{∞}=gC with C∈𝒞_Λ. The circles g_iC⊂g_iΛ converge to ℓ∪{∞}; for large i they have radius ≥L₂ and are within 1/8 of the segments on B(0,L₂), a contradiction. ∎

*Consequence (crossing).* There are κ_\*>0 and C₄₁ such that, in the situation of (G2), |g_C(w)|,|g_{C′}(w)| ≤ κϱ with κ ≤ κ_\* implies that C and C′ have a common point q with |q−w| ≤ C₄₁κϱ. (By (G2) the normals at w make an angle with |sin| ≥ c₀/4, and after rescaling the curvatures are ≤1; apply the inverse function theorem to (g_C,g_{C′}).)

**Lemma 1.3 (holes on segments after removal of the large circles).** *Let L₂:=65c₀^{-2}, let L₁,c₁₁ be the constants of (G4) for this L₂, C₁₈:=8L₁+24, γ₀:=c₁₁/(320L₁). Let Λ′ be a model set, 0<H ≤ ϱ, ℓ:=C₁₈(Hϱ)^{1/2} ≤ 1 and*
Λ\*:=Λ′∖∪{C^{(H)}: C∈𝒞′, ρ_C ≥ ϱ}.
*Then |{ξ∈I: dist(ξ,Λ\*) ≥ c₁₁H/2}| ≥ γ₀ℓ for every segment I⊂B(0,3/c_χ) of length ℓ.* (The constants do not depend on H/ϱ. Λ\*=∅ is allowed.)

*Proof.* Call ξ∈I *good* if dist(ξ,Λ*) ≥ c₁₁H/2. Let τ be the direction of I, I′ its middle half, and I_ξ the segment in direction τ with midpoint ξ and length L₁H. Note L₁H ≤ ℓ/8 ≤ 1.

*(1)* If I_ξ contains a point ξ* with dist(ξ*,Λ′) ≥ c₁₁H, then all points of I_ξ with distance ≤c₁₁H/2 from ξ* are good; they have measure ≥c₁₁H/2=(c₁₁/2L₁)|I_ξ|.

*(2)* If I_ξ has no such point, (G4) at the scale H gives a circle C_ξ∈𝒞′ with ρ_{C_ξ} ≥ L₂H and dist(ξ′,C_ξ) ≤ H/8 for ξ′∈I_ξ, |ξ′−ξ| ≤ L₂H. If ρ_{C_ξ} ≥ ϱ, then |ξ−z| ≥ 7H/8 for z∈Λ*, and ξ is good.

*(3)* Let ξ∈I′ be as in (2) with ρ:=ρ_{C_ξ}<ϱ. Write C=C_ξ. On the line through I, with the parameter s measured from the foot of the perpendicular from the centre of C, g_C (with a=1/ρ) equals f(s)=(s²−EρH)/ρ for some E∈R. By (0.1), |f| ≤ (H/8)(2+1/8) ≤ 3H/8 on an interval of length 2L₂H around ξ. Let J be the component of {|f| ≤ 3H/8} that contains ξ (we may assume that J contains points with s ≥ 0, and then ξ has s ≥ 0 or J is symmetric), and T:={s>0: H ≤ f(s) ≤ 8H}. In units of (ρH)^{1/2}: E ≥ −3/8, |T|=√(E+8)−√(E+1), and |J|=2√(E+3/8) if E ≤ 3/8, |J|=√(E+3/8)−√(E−3/8) if E>3/8. Elementary estimates give

(1.1) |T| ≥ |J|/2 ≥ L₂H, |hull(J∪T)| ≤ 3|T| ≤ 6(ρH)^{1/2}.

[For E ≤ 3/8: |J| ≤ √3 and |T| ≥ 1.72, |hull| ≤ √(E+8)+√(E+3/8) ≤ 3.77 and ≤ 3|T|; |T| ≤ 1.98 because E ≥ −3/8. For E>3/8: |T|/|J|=(7/0.75)(√(E+3/8)+√(E−3/8))/(√(E+8)+√(E+1)) ≥ 1.9, |hull|=√(E+8)−√(E−3/8) ≤ 1.7|T|.]

*Claim. If ξ′∈T∩I, then I_{ξ′} contains a point at distance ≥c₁₁H from Λ′.* Suppose not. Then (2) for ξ′ gives C′∈𝒞′ with ρ_{C′} ≥ L₂H and |g_{C′}| ≤ 3H/8 on the subsegment of half-length L₂H around ξ′. C′≠C because |g_C(ξ′)| ≥ H. For a quadratic polynomial p with |p| ≤ K on [−M,M] we have |p′(0)|=|p(M)−p(−M)|/(2M) ≤ K/M. So |⟨n_{C′}(ξ′),τ⟩| ≤ 3/(16L₂). For C: f′(s)=2s/ρ. If E ≤ 1, then s ≤ 3(ρH)^{1/2} on T and |f′| ≤ 6(H/ρ)^{1/2} ≤ 6L₂^{-1/2}. If E>1, then 2L₂H ≤ |J| ≤ (3/4)(ρH)^{1/2}E^{-1/2}, and s ≤ 3E^{1/2}(ρH)^{1/2} on T, so |f′| ≤ 6E^{1/2}(H/ρ)^{1/2} ≤ 9/(4L₂). So |⟨n_C(ξ′),τ⟩| ≤ 3L₂^{-1/2} in both cases. Moreover |n_C(ξ′)|²=1+g_C(ξ′)/ρ ≤ 1+8/L₂ ≤ 4, and |n_{C′}(ξ′)| ≤ 2. Hence |Im(n_C conj n_{C′})(ξ′)| ≤ 2(3L₂^{-1/2}+L₂^{-1/2})=8L₂^{-1/2}<c₀. Apply (G2) at the scale ϱ_G:=9H/c₀ ≤ L₂H ≤ 1, with a point z∈Λ′, |z−ξ′| ≤ c₁₁H: both radii are ≥ϱ_G, |g_C(ξ′)|/ϱ_G ≤ 8c₀/9 and |g_{C′}(ξ′)|/ϱ_G ≤ c₀/24. This is a contradiction.

Let Q_ξ be hull(J∪T), prolonged by L₁H/2 on both sides. As ξ∈I′ and |Q_ξ| ≤ 6(ρH)^{1/2}+L₁H ≤ ℓ/4, we have Q_ξ⊂I. Put k=max(1,⌊|T|/(L₁H)⌋), so |T| ≤ 2kL₁H. There are k points of T with mutual distances ≥L₁H (one point if k=1); by the claim and (1), the k non-overlapping segments I_{ξ′} around them contain good points of total measure ≥kc₁₁H/2, and |Q_ξ| ≤ 3|T|+L₁H ≤ 7kL₁H. So the good points have density ≥c₁₁/(16L₁) in Q_ξ.

*(4)* Let B₁⊂I′ be the (closed) set of all ξ with dist(ξ,C) ≤ H/8 for some C∈𝒞′ with ρ_C ≥ ϱ. All its points are good. Each ξ∈I′∖B₁ lies in an interval Q⊂I with |Q| ≤ ℓ/4 in which the good points have density ≥c₁₁/(16L₁). By Vitali's covering lemma there are disjoint such intervals of total length ≥|I′∖B₁|/5. Hence the measure of the good points of I is ≥max(|B₁|, c₁₁|I′∖B₁|/(80L₁)) ≥ c₁₁|I′|/(160L₁)=γ₀ℓ. ∎

## 2. One scale

In this section x∈R² is the physical and ξ∈R² the frequency variable. S(s)={ξ: dist(ξ,S) ≤ s}. ⟨x⟩=(1+|x|²)^{1/2}. We fix N₁=4, N₂=8 and put ‖u‖_ω²=∫ω|u|², ‖u‖_y²=∫⟨x−y⟩^{-N₂}|u(x)|²dx. A weight ω>0 is called *admissible* (with constant C_ω) if for all x,x′

(2.1) ω(x) ≤ C_ω⟨x−x′⟩^{N₁}ω(x′), |ω(x)−ω(x′)| ≤ C_ω|x−x′|⟨x−x′⟩^{N₁}ω(x′).

The estimates of Lemma 2.1 (a),(b) use only the first property, with N₁ replaced by any fixed exponent; so they hold for ⟨x−y⟩^{-N₂}.

**Lemma 2.1.** *There is an absolute α₀ such that for admissible ω and f,g,g_i∈L²(R²):*
(a) *if Σ_i|∂^αb_i(ξ)|² ≤ B² for |α| ≤ α₀, then Σ_i‖b_i(D)f‖_ω² ≤ CB²‖f‖_ω²* and (b) *‖Σ_ib_i(D)g_i‖_ω² ≤ CB²Σ_i‖g_i‖_ω²;*
(c) *if b is real, |∂^αb| ≤ L^{-|α|} for |α| ≤ α₀, L ≥ 1, then |⟨[b(D),ω]f,g⟩| ≤ CL^{-1}‖f‖_ω‖g‖_ω.*
*C depends only on C_ω.*

*Proof.* Let 1=Σ_{k≥0}χ_k, χ_0∈C_c^∞(B(0,2)), χ_k=χ(2^{-k}·) for k ≥ 1, supp χ⊂{1/2 ≤ |x| ≤ 2}. The operator T_k with kernel χ_k(x−x′)b^∨(x−x′) is the multiplier b^{(k)}=χ̂_k\*b, and for k ≥ 1, b^{(k)}=(|x|^{-2m}χ_k)^\*((−Δ/4π²)^mb), where (|x|^{-2m}χ_k)^ has L¹ norm C_m2^{-2mk}. So |b^{(k)}| ≤ C2^{-2mk}B (values in ℓ²). Tile R² by squares Q of side 2^k. For x∈Q, T_kf(x) depends only on f on 5Q. So ‖1_QT_kf‖\_ω² ≤ sup_Qω·C2^{-4mk}B²∫_{5Q}|f|² ≤ C2^{kN−4mk}B²‖1_{5Q}f‖\_ω², N the exponent of the weight. Sum over Q and over k (4m>N). (b) is proved in the same way. (c) Use the partition χ_k(Lx) and squares of side 2^k/L with centres x_Q. Now |b^{(k)}| ≤ C2^{-2mk}, and on Q we have [T_k,ω]f=T_k((ω−ω(x_Q))f)−(ω−ω(x_Q))T_kf. By (2.1), |ω−ω(x_Q)| ≤ C(2^k/L)2^{kN₁}ω(x_Q) and ω ≥ c2^{-kN₁}ω(x_Q) on 5Q. So |⟨[T_k,ω]f,1_Qg⟩| ≤ C2^{-2mk}(2^k/L)2^{2kN₁}‖1_{5Q}f‖_ω‖1_Qg‖_ω. Sum over Q and k. ∎

**Lemma 2.2 (Bernstein).** *If |b| ≤ 1 and b^∨ is supported in B(0,1), then |∂^αb| ≤ C_α.* (b=b*ψ̂ with ψ∈C_c^∞, ψ=1 on B(0,1).) ∎

**Lemma 2.3 ([BF], Lemma lem:chebychev).** *There is an absolute c_d∈(0,1] such that for y∈R², r>0, δ∈(0,1/16], θ∈S¹, n ≥ 1 and z=y+rθ/2, b=(1/2+2δ)r, b′=(1/2+δ)r there is a function w with |w| ≤ 1 outside B(z,b), w ≥ ½exp(c_dn√δ) on B(z,b′), |w| ≤ 4^n, and ŵ is a finite measure supported in B(0,n/b).* (w(z+bx)=T_n(1+(1−|x|²)ψ(x)), T_n the Chebyshev polynomial, ψ ≥ 0 a Schwartz function with ψ̂⊂B(0,1), inf_{B(0,1)}ψ>0, (1+|x|²)ψ ≤ 1.) ∎

**Lemma 2.4 (enlargement of a disc).** *Let κ₀,r_\*∈(0,1). There are δ∈(0,1/16), C₃₁,C₃₃ ≥ 1, c₃₂,c₃₄∈(0,1), depending only on Γ,c_χ,κ₀,r_\*, such that the following holds. Let Λ′ be a model set, λ ≥ 1, 𝒮=λΛ′, C₃₃ ≤ ϱ ≤ c₃₄λ, r_\* ≤ r ≤ 3, and ξ₀∈B(0,2λ/c_χ) with dist(ξ₀,𝒮) ≤ 3 and*

(2.2) dist(ξ₀,C) ≥ κ₀ϱ *for all C∈λ𝒞′ with ρ_C ≥ ϱ.*

*Then there is a multiplier m, 0 ≤ m ≤ 1, m ≥ 1/2 on B(ξ₀,2), m^∨ supported in B(0,δr/4), such that for all y∈R² and u∈L²(R²) with supp û⊂𝒮(1)*

(2.3) ‖m(D)u‖\_{L²(B(y,(1+δ/2)r))} ≤ C₃₁e^{C₃₁ϱ}‖u‖_{L²(B(y,(1+δ/4)r))}+C₃₁e^{−c₃₂ϱ}‖u‖_y.

*Proof.* *Constants.* Let φ∈C_c^∞(B(0,1)) be even, ≥0, ∫φ=1. Then φ̂ is real, φ̂(η) ≥ 1−2π²|η|², and |φ̂(η)| ≤ (1+c_φ|η|²)^{-1} for some c_φ∈(0,1). Put

c₂₅=c₁₁/16, C_γ=C_K log(C_K/γ₀), c₂₇=min(1/4, c_dc₂₅/(40C_γC₁₈)), D_\*=1+80c₂₅/(c₂₇²√c_φ), N₅=N(D_\*+4) (see (G1)), q₁=2⌈5/(κ₀²c_φ)⌉.

These do not depend on the small number ν₁∈(0,κ₀/32), which is chosen such that

(2.4) Θ:=log₂(κ₀/(16ν₁)) ≥ max(1,160N₅q₁c₂₅/c₂₇²).

Put H=ν₁ϱ, δ=c₂₇²ν₁, n_T=⌊c₂₅rH⌋, N′=10n_T. In the following "ϱ large" means ϱ ≥ C₃₃ with C₃₃ depending on the constants above, on ν₁ and r_*.

*Step 1: the multiplier.* Let σ=δr/8 and m_loc(ξ)=φ̂(σ(ξ−ξ₀)/N′)^{N′} ≥ 0. Its kernel is supported in B(0,σ), and |m_loc| ≤ (1+c_φσ²|ξ−ξ₀|²/N′²)^{-N′} ≤ 2^{-N′} for |ξ−ξ₀| ≥ N′/(σ√c_φ). As N′/σ ≤ 80c₂₅ν₁ϱ/δ=80c₂₅ϱ/c₂₇²,

(2.5) |m_loc(ξ)| ≤ 2^{-N′} *for |ξ−ξ₀| ≥ (D_\*−1)ϱ.*

Let 𝒦 be the set of all C∈λ𝒞′ with ρ_C ≥ ϱ that meet B(ξ₀,(D_*+1)ϱ); #𝒦 ≤ N₅. For C∈𝒦 the function g̃(ζ)=g_C(ξ₀+ϱζ)/ϱ=a′|ζ|²+2Re(b̄′ζ)+e′ is the normalised equation of the rescaled circle: a′=±ϱ/ρ_C, b′=n_C(ξ₀), e′=g_C(ξ₀)/ϱ, |b′|²−a′e′=1. So |a′| ≤ 1, |e′| ≥ κ₀ by (0.1) and (2.2), |b′|²/e′² ≤ 2/κ₀². Define

F_C(ξ₀+ϱζ)=e′^{-2}g̃(ζ)g̃(−ζ)φ̂(ζ)^{q₁}.

We have |g̃(ζ)g̃(−ζ)|/e′²=|(1+a′|ζ|²/e′)²−4(Re b̄′ζ)²/e′²| ≤ (1+|ζ|²/κ₀)²+8|ζ|²/κ₀² ≤ (1+5|ζ|²/κ₀²)², and |φ̂(ζ)|^{q₁} ≤ (1+5|ζ|²/κ₀²)^{-2} by the choice of q₁. So |F_C| ≤ 1. F_C is real, F_C(ξ₀)=1 and |F_C(ξ₀+ϱζ)−1| ≤ C(κ₀)|ζ|² for |ζ| ≤ 1. If ξ=ξ₀+ϱζ∈C^{(2H)}, then |g̃(ζ)| ≤ 2ν₁(2+2ν₁) ≤ 8ν₁ and |g̃(−ζ)/e′| ≤ 1+|ζ|²/κ₀+2√2|ζ|/κ₀ ≤ 2(1+5|ζ|²/κ₀²); so

(2.6) |F_C| ≤ 16ν₁/κ₀=2^{-Θ} *on C^{(2H)}.*

The kernel of F_C is supported in B(0,q₁/ϱ), because g̃(ζ)g̃(−ζ) is a polynomial. Let p=2⌈N′/(2Θ)⌉ ≤ N′/Θ+2 and

m:=m_loc∏_{C∈𝒦}F_C^p.

The kernel of the product over 𝒦 is supported in the disc of radius N₅pq₁/ϱ ≤ N₅q₁(10c₂₅rν₁/Θ+2/ϱ) ≤ δr/8, by (2.4) and for ϱ large. So m^∨ is supported in B(0,δr/4), 0 ≤ m ≤ 1. On B(ξ₀,2): m_loc ≥ 1−8π²σ²/N′ ≥ 3/4 and ∏F_C^p ≥ 1−C(κ₀)N₅p·4ϱ^{-2} ≥ 3/4 for ϱ large. So m ≥ 1/2 there.

*Step 2: where m is not small.* Let 𝒮_rem:=(𝒮∖∪{C^{(H)}: C∈λ𝒞′, ρ_C ≥ ϱ})∩B(ξ₀,D_*ϱ). Then

(2.7) |m(ξ)| ≤ 2^{-N′} *if dist(ξ,𝒮) ≤ 4 and dist(ξ,𝒮_rem)>4.*

Indeed there is s∈𝒮∖𝒮_rem with |ξ−s| ≤ 4. If |s−ξ₀| ≥ D_*ϱ, use (2.5). Otherwise s∈C^{(H)} for some C with ρ_C ≥ ϱ, so C∈𝒦, ξ∈C^{(H+4)}⊂C^{(2H)} for ϱ large, and (2.6) gives |F_C|^p ≤ 2^{-N′}.
Take ψ,ψ₂∈C^∞ with values in [0,1] and derivatives ≤C_α, ψ=1 on 𝒮_rem(6), ψ=0 off 𝒮_rem(8), ψ₂=1 on 𝒮(1), ψ₂=0 off 𝒮(3), and m̃:=m(1−ψ)ψ₂. For ξ∈supp m̃ we have |m| ≤ 2^{-N′} on B(ξ,1) by (2.7), and all derivatives of m are bounded (Lemma 2.2). By the Landau–Kolmogorov inequalities |∂^αm̃| ≤ C2^{-N′/2} for |α| ≤ α₀. If supp û⊂𝒮(1), then m(D)u=(mψ)(D)u+m̃(D)u.

*Step 3: the method of [BF].* Fix a Schwartz function φ₁ with φ̂₁ supported in B(0,1) and |φ₁| ≥ 1 on B(0,4), φ_y=φ₁(·−y), and let v:=φ_y·(mψ)(D)u. Then v̂ is supported in 𝒮_rem(9), and by Lemma 2.1(a)

(2.8) ‖v‖₂ ≤ C‖u‖_y, ‖φ_ym̃(D)u‖₂ ≤ C2^{-N′/2}‖u‖_y.

Let θ∈S¹ and let z,b,b′,w be as in Lemma 2.3 with n=n_T; E:=B(z,b)∖B(y,r), E′:=B(z,b′)∖B(y,r). For x∈E we have (1−2δ−4δ²)r<⟨x−y,θ⟩<(1+2δ)r; so E lies in a strip of width ≤5δr orthogonal to θ. The Fourier transform of wv is supported in 𝒮_rem(9+n_T/b), and n_T/b ≤ 2c₂₅H=c₁₁H/8. So for ϱ large it vanishes on Ω:={ξ: dist(ξ,𝒮_rem) ≥ c₁₁H/2}.
*Each segment I of length ℓ:=C₁₈(Hϱ)^{1/2} satisfies |I∩Ω| ≥ γ₀ℓ.* If I does not meet B(ξ₀,(D_\*+1)ϱ), then I⊂Ω. Otherwise I⊂B(0,3λ/c_χ) and ℓ ≤ λ if c₃₄ is small, and Lemma 1.3, applied to λ^{-1}I, H/λ, ϱ/λ, gives the claim since 𝒮_rem⊂λΛ\*.
Let h:=1_Ewv. On each line parallel to θ, ĥ is the one-dimensional Fourier transform of a function supported in an interval of length ≤5δr. By (QB) and Fubini ‖h‖₂ ≤ e^{C_γ(1+5δrℓ)}‖ĥ‖\_{L²(Ω)}. On Ω, ĥ=−(1_{E^c}wv)^. As E^c=B(y,r)∪B(z,b)^c,

½e^{c_dn_T√δ}‖v‖\_{L²(E′)} ≤ ‖h‖₂ ≤ e^{C_γ(1+5δrℓ)}(4^{n_T}‖v‖_{L²(B(y,r))}+‖v‖₂).

Here 5C_γδrℓ=5C_γC₁₈c₂₇√δ·rH ≤ (c_dc₂₅/8)√δ·rH, because δν₁^{1/2}=c₂₇δ^{1/2}ν₁, while c_dn_T√δ ≥ c_dc₂₅√δ·rH−1. The sets E′ for a δ-net of ≤10/δ directions θ, together with B(y,r), cover B(y,(1+δ/2)r). [If r ≤ |x−y| ≤ (1+δ/2)r and |θ−(x−y)/|x−y||<δ, then |x−y−rθ/2|<|x−y|−r/2+δr/2 ≤ b′.] So with c:=c_dc₂₅√δν₁r_*/2

‖v‖\_{L²(B(y,(1+δ/2)r))} ≤ C4^{n_T}‖v‖_{L²(B(y,r))}+Ce^{−cϱ}‖v‖₂.

Since 1 ≤ |φ_y| ≤ C on B(y,4), (2.8) and (mψ)(D)u=m(D)u−m̃(D)u give

‖m(D)u‖\_{L²(B(y,(1+δ/2)r))} ≤ C4^{n_T}‖m(D)u‖_{L²(B(y,r))}+C(4^{n_T}2^{-N′/2}+e^{−cϱ})‖u‖_y.

Finally 4^{n_T}2^{-N′/2}=2^{-3n_T}, 4^{n_T} ≤ e^{Cϱ}, and ‖m(D)u‖\_{L²(B(y,r))} ≤ ‖u‖_{L²(B(y,(1+δ/4)r))} because |m| ≤ 1 and m^∨ is supported in B(0,δr/4). ∎

**Lemma 2.5 (chain).** *Let κ₀,r_\*∈(0,1). There are J∈N, C₃₈ ≥ 2, c₃₉>0, depending only on Γ,c_χ,κ₀,r_\*, and for every ε∈(0,1) a number ϱ_\*(ε), such that the following holds. Let Λ′,λ,𝒮,ξ₀ be as in Lemma 2.4, but with (2.2) for J numbers ϱ_\*(ε) ≤ ϱ₁<…<ϱ_J ≤ R, ϱ_{j+1} ≥ C₃₈ϱ_j, and R ≤ c₃₄λ. Let p=φ̂(r_\*·/100), p_{ξ₀}=p(·−ξ₀). There is a multiplier a with |∂^αa(ξ)| ≤ C_{α,k}⟨ξ−ξ₀⟩^{-k}, a ≥ c₃₉ on B(ξ₀,2), and for all y and all u∈L² with supp û⊂𝒮(1)*

(2.9) ‖a(D)u‖\_{L²(B(y,3))} ≤ A‖p_{ξ₀}(D)u‖\_{L²(B(y,r_\*))}+ε‖p_{ξ₀}(D)u‖_y.

*C_{α,k} depends only on α,k,Γ,c_χ,κ₀,r_\*; A depends in addition on R.*

*Proof.* Take δ,C₃₁,… from Lemma 2.4 for r_\*/2 instead of r_\*. Let R_0=3, R_j=R_{j−1}(1+δ/4)/(1+δ/2), J the first index with R_J ≤ r_\*, r^{(j)}=R_{j−1}/(1+δ/2)∈[r_\*/2,3], and m_j the multiplier for (ϱ_j,r^{(j)}). Put u_J=p_{ξ₀}(D)u, u_{j−1}=m_j(D)u_j, a=m₁⋯m_Jp_{ξ₀}. By (2.3)

‖u_{j−1}‖\_{L²(B(y,R_{j−1}))} ≤ A_j‖u_j‖_{L²(B(y,R_j))}+ε_j‖u_j‖_y, A_j=C₃₁e^{C₃₁ϱ_j}, ε_j=C₃₁e^{−c₃₂ϱ_j}.

By Lemmas 2.1 and 2.2, ‖u_j‖\_y ≤ C^J‖u_J‖\_y. So (2.9) holds with A=A₁⋯A_J and with ε replaced by Σ_jA₁⋯A_{j−1}ε_jC^J. If C₃₈ ≥ 4C₃₁/c₃₂, then C₃₁(ϱ₁+…+ϱ_{j−1}) ≤ 2C₃₁ϱ_{j−1} ≤ c₃₂ϱ_j/2, and the sum is ≤C^{J+1}Je^{−c₃₂ϱ₁/2} ≤ ε for ϱ₁ ≥ ϱ_\*(ε). The other statements follow from Lemma 2.2 and p ≥ 0.9 on B(0,2). ∎

**Lemma 2.6 (all good frequencies together).** *Let 𝒢 be a set of points ξ₀ as in Lemma 2.5 (with the same ε,R; the numbers ϱ_j may depend on ξ₀). Let η be a real function with supp η⊂𝒢 and |∂^αη| ≤ B_α. For each square Q of the tiling of R² by unit squares let y_Q be a point with Q⊂B(y_Q,3), and U:=∪_QB(y_Q,2r_\*). Then for admissible ω and u∈L² with supp û⊂𝒮(1)*

(2.10) ‖η(D)u‖_ω² ≤ C₃₅(A²‖1_Uu‖_ω²+ε²‖u‖_ω²),

*where C₃₅ depends only on Γ,c_χ,κ₀,r_\*,C_ω and the B_α; not on ε,R.*

*Proof.* Let Ξ be a maximal 1-separated subset of supp η, a_{ξ₀} the multiplier of Lemma 2.5, 𝒜=Σ_{Ξ}a_{ξ₀}². Then 𝒜 ≥ c₃₉² near supp η, and b_{ξ₀}:=ηa_{ξ₀}/𝒜 satisfies Σ_Ξ|∂^αb_{ξ₀}|² ≤ C, η=Σ_Ξb_{ξ₀}a_{ξ₀}. By Lemma 2.1(b), ‖η(D)u‖\_ω² ≤ CΣ_Ξ‖a_{ξ₀}(D)u‖\_ω² ≤ CΣ_ΞΣ_Qω(y_Q)‖a_{ξ₀}(D)u‖²_{L²(B(y_Q,3))}. Use (2.9). As p^∨ is supported in B(0,r_\*/100), Plancherel's theorem gives Σ_Ξ‖p_{ξ₀}(D)u‖²_{L²(B(y_Q,r_\*))} ≤ Σ_Ξ‖p_{ξ₀}(D)(1_{B(y_Q,2r_\*)}u)‖₂² ≤ C‖u‖²_{L²(B(y_Q,2r_\*))}, and by Lemma 2.1(a) Σ_Ξ‖p_{ξ₀}(D)u‖\_{y_Q}² ≤ C‖u‖\_{y_Q}². Finally Σ_Qω(y_Q)⟨x−y_Q⟩^{-N₂} ≤ Cω(x) since N₂ ≥ N₁+3, and ω(y_Q) ≤ Cω on B(y_Q,2r_\*). ∎

## 3. All scales, linear phase

Let Λ′ be a model set, ζ∈R², s∈(0,1]. The scale s is called *κ-non-circular for Λ′ at ζ* if dist(ζ,C) ≥ κs for all C∈𝒞′ with ρ_C ≥ s; otherwise *κ-circular*.

**Proposition 3.1.** *Let κ,α,r₁∈(0,1). There are β₀>0 and K₀,C ≥ 1, depending only on Γ,c_χ,κ,α,r₁, with the following property. Let Λ′ be a model set, M>0, t_max=2^{n′}t_min, n′∈N, t_minM ≥ K₀. Let 𝒵⊂B(0,3/(2c_χ)) be a Borel set such that for every ζ∈𝒵*
(a) dist(ζ,Λ′) ≤ 1/(t_maxM);
(b) *at least αn′ of the scales s_j:=2^j/(t_maxM), 0 ≤ j ≤ n′, are κ-non-circular for Λ′ at ζ.*
*Let X₁⊂R² be a set such that for t_min ≤ t ≤ t_max every disc of radius t contains a disc of radius r₁t disjoint from X₁. Then for F∈L²(𝒵) and f(x)=∫_𝒵e^{2πiM⟨x,ζ⟩}F(ζ)dζ*

∫_{X₁}|f|²dx ≤ C2^{−2β₀n′}‖f‖₂² = C2^{−2β₀n′}M^{-2}‖F‖₂².

*Proof.* *Parameters*, in this order: κ₀=κ/4, r_\*=r₁/3; then δ,J,C₃₈,c₃₄,C₃₅ from §2; J′:=J(⌈log₂C₃₈⌉+1); then ε∈(0,1) small; then ϱ_\*\*=2^{j_\*} ≥ ϱ_\*(ε) large, L:=κϱ_\*\*/4 ≥ 1; then w∈N with w+1 ≥ 2J′/α, R:=2^{j_\*+w}; then A; then c′∈(0,1] small; K₀:=R/c₃₄. We may assume X₁≠∅ and n′ ≥ 4(j_\*+w)/α (otherwise the claim is trivial for large C).

*Levels.* For 0 ≤ i ≤ n′ let t_i=2^{-i}t_max, λ_i=t_iM ≥ K₀, 𝒮_i=λ_iΛ′. In the coordinates x=t_ix̃ the function f has its spectrum in λ_i𝒵⊂𝒮_i(t_i/t_max)⊂𝒮_i(1). The scale ϱ=2^l for 𝒮_i corresponds to the scale 2^l/λ_i=s_{i+l} for Λ′. For ζ∈𝒵 let 𝒥(ζ)⊂{0,…,n′} be the set of j for which s_j is κ-non-circular. The level i<n′ is *good* for ζ if #(𝒥(ζ)∩[i+j_\*,i+j_\*+w]) ≥ J′.
*Each ζ∈𝒵 has at least αn′/4 good levels.* Indeed (w+1)(αn′−j_\*−w) ≤ (w+1)#(𝒥∩[j_\*+w,n′]) ≤ Σ_{i<n′}#(𝒥∩[i+j_\*,i+j_\*+w]) ≤ (w+1)#{good levels}+J′n′.
Let 𝒵_i={ζ∈𝒵: i is good for ζ}, and let η_i:R²→[0,1] be 1 on (λ_i𝒵_i)(L/3), 0 off (λ_i𝒵_i)(2L/3), |∂^αη_i| ≤ C_αL^{-|α|}. If ξ∈supp η_i, then |ξ−λ_iζ| ≤ L=κϱ_\*\*/4 for some ζ∈𝒵_i, so (2.2) holds at ξ (with κ₀=κ/4, λ=λ_i) for at least J′ dyadic numbers ϱ∈[ϱ_\*\*,R], hence for J numbers with quotients ≥C₃₈. Let ψ₂∈C^∞ be 1 on 𝒮_i(1) and 0 off 𝒮_i(2). For functions g with spectrum in 𝒮_i(1) we have η_i(D)g=(η_iψ₂)(D)g, and supp(η_iψ₂) consists of points as in Lemma 2.5. Hence Lemma 2.6 gives, in the coordinates x̃ and for admissible ω,

(3.1) ‖η_i(D)g‖\_ω² ≤ C₃₅(A²‖1_{U_i}g‖_ω²+ε²‖g‖_ω²) *if* supp ĝ⊂𝒮_i(1).

Here U_i=∪_QB(y_Q,2r_\*), where B(y_Q,r₁) is a disc disjoint from t_i^{-1}X₁ in the disc of radius 1 around the centre of Q. So dist(x̃,t_i^{-1}X₁) ≥ r_\* on U_i.

*Weights.* Let ω_i(x)=(1+dist(x,X₁)/t_i)^{-N₁}. In the coordinates x̃, the weights ω_i and ω_{i+1} are admissible with an absolute constant, ω_{i+1} ≤ ω_i, and

(3.2) ω_{i+1} ≤ (1−c₃₆)ω_i on U_i, c₃₆:=1−((1+r_\*)/(1+2r_\*))^{N₁}.

For 0 ≤ i ≤ n′ let W_i(ξ)=exp(−2c′Σ_{i ≤ i′<n′}η_{i′}(t_{i′}ξ)²), and M_i:=∫ω_i|W_i^{1/2}(D)f|²dx. As W_{n′}=1 and ω_{n′}=1 on X₁,

∫_{X₁}|f|² ≤ M_{n′}, and M_0 ≤ sup_{M𝒵}W_0·‖f‖₂² ≤ e^{−c′αn′/2}‖f‖₂².

*One step.* We claim M_{i+1} ≤ (1+C₄₀c′(C₃₅ε²+L^{-2}))M_i with an absolute C₄₀. Work in the coordinates x̃; write ω=ω_i, ω⁺=ω_{i+1}, η=η_i, g=W_i^{1/2}(D)f. Then M_i=‖g‖\_ω² and M_{i+1}=‖e^{c′η²}(D)g‖²_{ω⁺}. Put η̃=η((e^{c′η²}−1)/(c′η²))^{1/2}; this is a smooth function of η with |∂^αη̃| ≤ C_αL^{-|α|}, and e^{c′η²}=1+c′η̃². So

M_{i+1}=‖g‖²_{ω⁺}+2c′Re⟨η̃(D)g,η̃(D)(ω⁺g)⟩+c′²‖η̃²(D)g‖²_{ω⁺}.

By Lemma 2.1(c) the second term is ≤2c′(‖η̃(D)g‖²_{ω⁺}+CL^{-1}‖η̃(D)g‖\_{ω⁺}‖g‖\_{ω⁺}) ≤ 3c′‖η̃(D)g‖²_{ω⁺}+Cc′L^{-2}‖g‖²_{ω⁺}; the third is ≤Cc′‖η̃(D)g‖²_{ω⁺}. Also ‖η̃(D)g‖_{ω⁺}² ≤ ‖η̃(D)g‖_ω² ≤ C‖η(D)g‖_ω². With (3.1) and (3.2)

M_{i+1} ≤ ‖g‖\_ω²−c₃₆‖1_{U_i}g‖\_ω²+Cc′C₃₅(A²‖1_{U_i}g‖_ω²+ε²‖g‖_ω²)+Cc′L^{-2}‖g‖_ω².

If c′ ≤ c₃₆/(CC₃₅A²), the claim follows.

*End.* ∫_{X₁}|f|² ≤ exp(C₄₀c′(C₃₅ε²+L^{-2})n′−c′αn′/2)‖f‖₂². We choose first ε and then ϱ_** (so L) such that C₄₀(C₃₅ε²+L^{-2}) ≤ α/4. This gives the claim with 2β₀=c′α/(4 log 2). ∎

*Remark.* This is the iteration of [BF] with two changes. The gain is taken from the frequencies that are good at the given level (weights W_i), so no porosity of Λ′ on lines is needed at the other levels; and near a good frequency the circles contained in Λ′ are removed by the multipliers F_C^p. For Λ′ without circles Proposition 3.1 is a case of Cohen's theorem [arXiv:2305.05022].

## 4. Reduction to dyadic cells; points with many non-circular scales

**4.1 The operator.** For x₀≠y₀ in Λ the geodesic between x₀ and y₀ lies in hull(Λ); so by (QC) there is γ∈Γ such that this geodesic, moved by γ, meets a fixed compact set, and then |γx₀−γy₀| ≥ 2c_χ for a constant c_χ=c_χ(Γ)∈(0,1/4), which we also take so small that 1/c_χ ≥ R₀+2. This is the number c_χ of §1.
Let χ₀ be a cut-off as in [DZ, Def. 1.1] and C₁ ≥ 1. As in `../p402/NOTE.md`, §8.5 (stereographic projection from a point of Ω(Γ); the factors (1+|z|²)^{-i/h} are unimodular) the operator of [DZ] becomes the operator with kernel (2πh)^{-1}|x−y|^{2i/h}χ₀(x,y) on C, χ₀∈C_c^∞(C²∖diagonal). With a partition of unity we may assume that χ₀ is supported near a point (x₀,y₀)∈Λ×Λ (parts of the support away from Λ×Λ do not contribute for small h). Take γ as above. Since |γx−γy|=|γ′(x)|^{1/2}|γ′(y)|^{1/2}|x−y|, the substitution x→γx, y→γy changes the kernel by unimodular functions of x and of y, by smooth Jacobians, and it maps Λ(r) near x₀ into Λ(C_γr). Finitely many γ suffice for χ₀. Finally C₁h^{ρ′} ≤ h^ρ for ρ′>ρ and small h. So it is enough to prove:

> **Theorem 4.1.** There are ρ₀<1 and β>0, depending only on Γ, such that for ρ₀ ≤ ρ<1 and all χ∈C_c^∞(C²) with |x−y| ≥ c_χ, |x|,|y| ≤ R₀+1 on supp χ, the operator 𝖡f(x)=(2πh)^{-1}∫|x−y|^{iT}χ(x,y)f(y)dy, T=2/h, satisfies ‖1_X𝖡1_X‖_{L²→L²} ≤ Ch^β, 0<h<1, where X:=Λ(h^ρ); C depends on Γ,χ,ρ.

(Then Λ satisfies the FUP with exponent β, and [DZ, Theorem 3] gives Theorem G.) From now on C may also depend on finitely many derivatives of χ. We may assume that h is small.

**4.2 Cells.** Let 2^{-n-1}<h ≤ 2^{-n}, M:=T/2π=1/(πh), Φ(x,y)=log|x−y|. 𝒜_j is the set of dyadic squares of side 2^{-j}, ℬ_j the set of dyadic squares of side 2^{-(n−j)} (half open); A will be an x-cell in some 𝒜_j, B a y-cell in some ℬ_j; the product of the sides of A∈𝒜_j and B∈ℬ_j is 2^{-n}∈[h,2h). y_B is the centre of B. Put

j₀:=⌈(1−ρ)n⌉+C₅₀, j₁:=n−j₀,

with a constant C₅₀(Γ). For x∈X and j ≤ j₁ there is z∈Λ with |x−z| ≤ h^ρ ≤ 2^{-C₅₀}2^{-j}. We use only levels j₀ ≤ j ≤ j₁. Sobolev norms are scaled to the cell: for A∈𝒜_j, ‖v‖²_{H⁴(A)}=Σ_{|β| ≤ 4}2^{-2j|β|}‖∂^βv‖²_{L²(A)}. For f∈L², A∈𝒜_j, B∈ℬ_j let

v_{A,B}(x):=e^{−iTΦ(x,y_B)}𝖡(1_Bf)(x), x∈A.

If v_{A,B}≠0, then |x−y| ≥ 3c_χ/4 for x∈10A, y∈10B (h small); we use only such pairs.

**Lemma 4.2.** (a) *Σ_{A∈𝒜_j}‖v_{A,B}‖²_{H⁴(A)} ≤ C‖1_Bf‖² for B∈ℬ_j.*
(b) *Let A∈𝒜_j, let ℬ⊂ℬ_j be such that |x−y| ≥ c_χ/2 on 2A×B for B∈ℬ, and v_B∈H⁴(A). Then ‖Σ_{B∈ℬ}e^{iTΦ(·,y_B)}v_B‖²_{L²(A)} ≤ CΣ_B‖v_B‖²_{H⁴(A)}. In particular ‖𝖡f‖²_{L²(A)} ≤ CΣ_{B∈ℬ_j}‖v_{A,B}‖²_{H⁴(A)}.*
(c) *If j ≤ j′, A′∈𝒜_{j′}, A′⊂A∈𝒜_j, B′∈ℬ_{j′}, then on A′*

(4.1) v_{A′,B′}=Σ_{B∈ℬ_j,B⊂B′}e^{iT(Φ(x,y_B)−Φ(x,y_{B′}))}v_{A,B}.

*Proof.* (c) is clear. We have ∇_x(Φ(x,y)−Φ(x,y₁))=conj((y−y₁)/((x−y)(x−y₁))) up to sign, so on the relevant region |∇_xT(Φ(x,y)−Φ(x,y₁))| ≥ cT|y−y₁|, and all x-derivatives of T(Φ(x,y)−Φ(x,y₁)) are ≤CT|y−y₁|. (a) Applying (2^{-j}∂_x)^β to v_{A,B} produces factors 2^{-j}T∂_x^γ(Φ(x,y)−Φ(x,y_B))=O(1) under the integral. So we need L²-bounds for operators with kernels h^{-1}e^{iTΦ(x,y)}χ_β(x,y)1_B(y), |∂_x^γχ_β| ≤ C. By three integrations by parts the kernel of S*S is O(h^{-2}(1+|y−y₁|/h)^{-3}); use Schur's test. (b) Extend v_B to functions supported in 2A with comparable norms. Three integrations by parts give |⟨e^{iTΦ(·,y_B)}v_B,e^{iTΦ(·,y_{B₁})}v_{B₁}⟩| ≤ C(1+2^{-j}T|y_B−y_{B₁}|)^{-3}‖v_B‖‖v_{B₁}‖, and 2^{-j}T|y_B−y_{B₁}| ≥ c|y_B−y_{B₁}|/2^{-(n−j)}. Use Schur's test. ∎

**4.3 Classes.** Circularity of a scale is defined in §3; here it refers to Λ. Fix κ₂,α∈(0,1). Let X_c be the set of x∈X such that more than αn/2 of the scales 2^{-i}, j₀ ≤ i ≤ n/2, are κ₂-non-circular at x; X_f the set of x∈X∖X_c such that more than αn/2 of the scales 2^{-i}, n/2<i ≤ j₁, are κ₂-non-circular at x; X_I:=X∖(X_c∪X_f). For x∈X_I at most αn of the scales 2^{-i}, j₀ ≤ i ≤ j₁, are κ₂-non-circular.

**Proposition 4.3.** *There is β_II>0 depending only on Γ,κ₂,α such that for ρ ≥ 7/8 the four operators 1_X𝖡1_{X_f}, 1_X𝖡1_{X_c}, 1_{X_f}𝖡1_X, 1_{X_c}𝖡1_X have norm ≤Ch^{β_II}.*

*Proof.* The adjoint of 𝖡 is the complex conjugate of an operator of the same form. So it suffices to treat the first two.

*(i) f supported in X_f.* Let m=⌊n/2⌋, a=2^{-m}, b=2^{-(n−m)}; so a,b∈[2^{-1}h^{1/2},2h^{1/2}]. By Lemma 4.2(b) it suffices to prove for every B∈ℬ_m

(4.2) Σ_{A∈𝒜_m,A∩X≠∅}‖v_{A,B}‖²_{H⁴(A)} ≤ Ch^{2β_II}‖1_Bf‖².

Let y₀=y_B, Ξ(x)=∇_yΦ(x,y₀)=(y₀−x)/|y₀−x|²=−m_{y₀}(x). For y∈B we have T(Φ(x,y)−Φ(x,y₀))=2πM⟨Ξ(x),y−y₀⟩+q(x,(y−y₀)/b), where q is smooth with bounded derivatives, because Tb² ≤ C. Expand e^{iq(x,Y)}χ(x,y₀+bY), Y∈[−1/2,1/2]², into a Fourier series in Y: =Σ_kc_k(x)e^{πi⟨k,Y⟩}, |∂^γc_k| ≤ C_γ⟨k⟩^{-4}. Hence

v_{A,B}(x)=Σ_kc_k(x)G_k(Ξ(x)), G_k(X′)=(2πh)^{-1}∫_Be^{2πiM⟨X′,y−y₀⟩}e^{πi⟨k,y−y₀⟩/b}f(y)dy.

Derivatives a∂ of G_k produce factors 2πiaM(y−y₀)=O(1). So the left side of (4.2) is ≤C sup∫_{X₁}|G|², where G runs over the functions G(X′)=(2πh)^{-1}∫_Be^{2πiM⟨X′,y−y₀⟩}f̃(y)dy with |f̃| ≤ C|f|, and X₁ is the image under Ξ of the union of those A∈𝒜_m that meet X and satisfy |x−y₀| ≥ 3c_χ/4 on A. We apply Proposition 3.1 to the model set Λ, with 𝒵=B∩X_f, 1/(t_maxM)=2^{-j₁}, 1/(t_minM)=2^{-m−C₅₁}; so the scales s_j are the scales 2^{-i}, m+C₅₁ ≤ i ≤ j₁, and n′=j₁−m−C₅₁∈[n/4,n/2]. (a) holds since h^ρ ≤ 2^{-j₁}; (b) holds with α/2 instead of α and κ=κ₂. The set X₁ lies in B(0,3/(2c_χ)) and in the Ca-neighbourhood of the model set −m_{y₀}(Λ), and t_min=πh2^{m+C₅₁} ≥ c2^{C₅₁}a. By (G3), if C₅₁=C₅₁(Γ) is large, each disc of radius t∈[t_min,t_max] contains a disc of radius ν₀t/2 disjoint from X₁. [If the centre is not in B(0,3/c_χ), then the disc does not meet X₁.] So ∫_{X₁}|G|² ≤ C2^{−2β₀n′}M^{-2}h^{-2}‖f̃‖², which gives (4.2).

*(ii) f supported in X_c.* Let m=⌈n/2⌉, a=2^{-m}, b=2^{-(n−m)}. By Lemma 4.2(a) and 𝖡f=Σ_Be^{iTΦ(x,y_B)}v_{A,B} on A, it suffices to show for A∈𝒜_m and v_B∈H⁴(A)

(4.3) ∫_{A∩X}|Σ_{B∈ℬ}e^{iTΦ(x,y_B)}v_B(x)|²dx ≤ Ch^{2β_II}Σ_B‖v_B‖²_{H⁴(A)},

where ℬ is the set of B∈ℬ_m that meet X_c, with |x−y| ≥ 3c_χ/4 on A×B. Let x₀ be the centre of A, Ξ_B=∇_xΦ(x₀,y_B)=−m_{x₀}(y_B). Then TΦ(x,y_B)=TΦ(x₀,y_B)+2πM⟨Ξ_B,x−x₀⟩+q_B((x−x₀)/a), where q_B has bounded derivatives since Ta² ≤ C. Expand e^{iq_B}v_B, as a function of (x−x₀)/a, after extension to a function in H⁴ with compact support in (−1,1)², into a Fourier series Σ_kc_{B,k}e^{πi⟨k,x−x₀⟩/a}, with Σ_k⟨k⟩⁸|c_{B,k}|² ≤ Ca^{-2}‖v_B‖²_{H⁴(A)}. The factor e^{πi⟨k,x−x₀⟩/a} does not depend on B. So the left side of (4.3) is

≤ (Σ_k‖Σ_Be^{iTΦ(x₀,y_B)}c_{B,k}e^{2πiM⟨Ξ_B,x−x₀⟩}‖_{L²(A∩X)})²,

and since Σ_k⟨k⟩^{-8}<∞ it suffices to show ∫_{A∩X}|Σ_Bc_Be^{2πiM⟨Ξ_B,x−x₀⟩}|²dx ≤ Ch^{2β_II}a²Σ_B|c_B|² for numbers c_B. Multiply with φ₁((x−x₀)/a), where φ₁ is a Schwartz function with |φ₁| ≥ 1 on B(0,1) and φ̂₁ supported in B(0,1). We get a function f₁ with |f₁| ≥ |Σ_B…| on A and spectrum in M𝒵, 𝒵:=∪_BB(Ξ_B,1/(aM)). Since |Ξ_B−Ξ_{B₁}| ≥ c|y_B−y_{B₁}| and 1/(aM) ≤ πb, these discs have bounded overlap, and ‖f₁‖₂² ≤ Ca²Σ_B|c_B|².
We apply Proposition 3.1 with the model set Λ′=−m_{x₀}(Λ), X₁=A∩X, 1/(t_maxM)=2^{C₅₁}b, 1/(t_minM)=2^{-j₀}, n′=n−m−C₅₁−j₀∈[n/4,n/2]. For ζ∈𝒵 there is y∈X_c with |ζ+m_{x₀}(y)| ≤ C₅₄b; this gives (a) for large C₅₁. (b) follows from Lemma 4.4 below: if 2^{-i} (j₀ ≤ i ≤ n/2) is κ₂-non-circular for Λ at y, then 2^{C₅₂−i} is 2κ-non-circular for Λ′ at −m_{x₀}(y) with κ=κ(κ₂,Γ), hence κ-non-circular at ζ if κ2^{C₅₂−i} ≥ C₅₄b. Only C(κ₂) scales are lost; so (b) holds with α/2 instead of α for large n. Finally t_min=πh2^{j₀} ≥ 2^{C₅₀}h^ρ; so for large C₅₀ and t ≥ t_min every disc of radius t contains a disc of radius ν₀t/2 disjoint from X=Λ(h^ρ), by (G3) (applied to Λ). Proposition 3.1 gives ∫_{A∩X}|f₁|² ≤ C2^{−2β₀n′}‖f₁‖². ∎

**Lemma 4.4.** *There are C₅₂,C₅₃ depending only on Γ such that for x₀,y∈B(0,R₀+1), |x₀−y| ≥ 3c_χ/4, μ=−m_{x₀}, κ₂∈(0,1), κ ≤ κ₂/C₅₃ and s ≤ 1/C₅₃: if s is κ₂-non-circular for Λ at y, then 2^{C₅₂}s is 2κ-non-circular for μ(Λ) at μ(y).*

*Proof.* μ is bi-Lipschitz on B(y,c_χ/4) with constant L₀=L₀(Γ). Let s′=2^{C₅₂}s, C̃=μ(C), C∈𝒞_Λ, ρ_{C̃} ≥ s′, dist(μ(y),C̃)<2κs′. Then dist(y,C) ≤ 2L₀κs′. If ρ_C<s, then C⊂B(y,2s+2L₀κs′), so ρ_{C̃} ≤ L₀(2s+2L₀κs′)<s′, if 2^{C₅₂} ≥ 8L₀ and κ ≤ 1/(8L₀²); a contradiction. So ρ_C ≥ s and dist(y,C) ≤ 2L₀2^{C₅₂}κs<κ₂s if C₅₃ is large, i.e. s is κ₂-circular for Λ at y. ∎

## 5. Norms of the blocks

Let j₀ ≤ i ≤ i′ ≤ j₁, w=i′−i, A∈𝒜_i, B′∈ℬ_{i′}, with |x−y| ≥ c_χ/2 on 10A×10B′. Write a=2^{-i}, a′=2^{-i′}=2^{-w}a, b′=2^{-(n−i′)}, b=2^{-(n−i)}=2^{-w}b′. So ab=a′b′=2^{-n}∈[h,2h) and ab′=2^{w−n}∈[2^wh,2^{w+1}h). Let 𝒮₁ be a set of cells A′∈𝒜_{i′}, A′⊂A, and 𝒮₂ a set of cells B∈ℬ_i, B⊂B′. The *block* 𝖳=𝖳(𝒮₁,𝒮₂) maps (v_B)\_{B∈𝒮₂}, v_B∈H⁴(A), to (v′\_{A′})_{A′∈𝒮₁},

v′\_{A′}=Σ_{B∈𝒮₂}e^{iT(Φ(x,y_B)−Φ(x,y_{B′}))}v_B|\_{A′}, ‖𝖳‖: ⊕_{𝒮₂}H⁴(A)→⊕_{𝒮₁}H⁴(A′).

In this section C depends only on Γ; the cut-off χ does not occur (also not in Lemma 4.2(b)).

**Proposition 5.1.**
(E0) ‖𝖳‖ ≤ C.
(E1) ‖𝖳‖ ≤ C(#𝒮₁·#𝒮₂)^{1/2}2^{-w}.
(E2) *Let C₁,C₂∈𝒞_Λ, ρ_{C₁} ≥ a, ρ_{C₂} ≥ b′, dist(A′,C₁) ≤ a′ for A′∈𝒮₁ and dist(B,C₂) ≤ b for B∈𝒮₂. If ρ_{C₁} ≤ c₂₃, then ‖𝖳‖ ≤ C2^{-w/4}(ρ_{C₁}/a)^{1/4}+C2^{-w/2}. If ρ_{C₂} ≤ c₂₃, then ‖𝖳‖ ≤ C2^{-w/4}(ρ_{C₂}/b′)^{1/4}+C2^{-w/2}. Here c₂₃=c₂₃(Γ)∈(0,1).*
(E3) *Let C₁,C₂ be as in (E2), ρ_{C₁},ρ_{C₂} ≥ c₂₃/4, and 3a′ ≤ h^{1/2}. Then ‖𝖳‖ ≤ C(h^{1/2}log(2/h)/(ab′))^{1/2}+C2^{-w/2}.*

*Proof of (E0), (E1).* For |β| ≤ 4,

(5.1) (a′∂)^βv′\_{A′}=Σ_{B∈𝒮₂}e^{iT(Φ(x,y_B)−Φ(x,y_{B′}))}Σ_{β′ ≤ β}2^{-w|β′|}g_{β,β′,B}(x)(a∂)^{β′}v_B,

where the g's are polynomials in a′T∂_x^γ(Φ(x,y_B)−Φ(x,y_{B′})), |γ| ≥ 1, and have bounded derivatives, because a′Tb′ ≤ C. (E0): the terms with β′≠0 are estimated on A by the Cauchy–Schwarz inequality (#𝒮₂ ≤ 2^{2w}): their norm is ≤C2^w2^{-w|β′|}(Σ‖v_B‖²)^{1/2}. The terms with β′=0 are estimated by Lemma 4.2(b). (E1): by Cauchy–Schwarz ‖v′\_{A′}‖²_{H⁴(A′)} ≤ C#𝒮₂Σ_BΣ_{|β′| ≤ 4}2^{-2w|β′|}‖(a∂)^{β′}v_B‖²_{L²(A′)}. For β′≠0 use 2^{-2w|β′|} ≤ 2^{-2w}; for β′=0 Sobolev's inequality gives ‖v_B‖²_{L²(A′)} ≤ a′²sup_A|v_B|² ≤ C2^{-2w}‖v_B‖²_{H⁴(A)}. Sum over A′∈𝒮₁. ∎

*Reduction of (E2), (E3) to integral operators.* We may assume that w is large (otherwise use (E0)). Then #𝒮₁,#𝒮₂ ≤ C2^w, because the length of C₁ in 10A is ≤Ca and that of C₂ in 10B′ is ≤Cb′. For z∈R, |z| ≤ 3a′, let C_z be the circle concentric with C₁ of radius ρ_{C₁}+z, and

𝒯_z: L²(C₂∩10B′)→L²(C_z∩10A), 𝒯_zc(x)=∫_{C₂∩10B′}e^{iTΦ(x,y)}c(y)|dy|.

(5.2) ‖𝖳‖ ≤ C2^{-w/2}+C(ab′)^{-1/2}sup_{|z| ≤ 3a′}‖𝒯_z‖.

Proof: Let P=∪𝒮₁. In (5.1) the terms with β′≠0 have norm ≤C2^{w/2}2^{-w}(Σ‖v_B‖²)^{1/2} by Cauchy–Schwarz. So consider ‖Σ_Be^{iTΦ(x,y_B)}g_Bv_B‖\_{L²(P)}, where g_Bv_B∈H⁴(A) has norm ≤C‖v_B‖. For B∈𝒮₂ choose an arc J_B⊂C₂∩B(y_B,4b) of length b/2 (possible as ρ_{C₂} ≥ b′ ≥ b). These arcs have bounded overlap. Let x_A be the centre of A. For y∈J_B the function T(Φ(x,y_B)−Φ(x,y))−T(Φ(x_A,y_B)−Φ(x_A,y)) and its derivatives (a∂_x)^γ are bounded on A, since Tab ≤ C. So

e^{iTΦ(x,y_B)}g_Bv_B(x)=|J_B|^{-1}∫_{J_B}e^{iTΦ(x,y)}E_B(x,y)|dy|, ‖E_B(·,y)‖\_{H⁴(A)} ≤ C‖v_B‖_{H⁴(A)}.

Expand E_B(·,y) (extended from A) in a Fourier series Σ_kc_{B,k}(y)e^{πi⟨k,x−x_A⟩/a}, Σ_k⟨k⟩⁸|c_{B,k}(y)|² ≤ Ca^{-2}‖v_B‖². The exponential factor is independent of B and y. So the sum over B equals Σ_ke^{πi⟨k,x−x_A⟩/a}∫e^{iTΦ(x,y)}c_k(y)|dy| with c_k=Σ_B1_{J_B}c_{B,k}/|J_B|, and (Σ_k‖c_k‖\_{L²(C₂)})² ≤ CΣ_k⟨k⟩⁸‖c_k‖² ≤ Cb^{-1}a^{-2}Σ_B‖v_B‖². As P⊂∪_{|z| ≤ 3a′}C_z∩10A, integration in polar coordinates gives ‖Σ_B…‖²_{L²(P)} ≤ Ca′sup_z‖𝒯_z‖²·b^{-1}a^{-2}Σ‖v_B‖², and a′/(ba²)=1/(ab′). ∎(5.2)

*The mixed derivative.* Let x(s) and y(r) be parametrisations of C_z and C₂ by arc length, τ=x′(s), τ′=y′(r) (complex numbers). From Φ=Re log(x−y),

(5.3) θ:=∂_s∂_rΦ=Re(ττ′/(x−y)²)=|x−y|^{-2}cos ϑ, ϑ:=arg(ττ′/(x−y)²).

(5.4) ∂_sϑ=±g_{C_z}(y)/|x−y|², ∂_rϑ=±g_{C₂}(x)/|x−y|².

[For x(s)=z₀+Re^{is/R}, u=x−z₀: τ=iu/R, so ∂_sϑ=Im(τ̇/τ−2τ/(x−y))=R^{-1}(1−2⟨u,x−y⟩/|x−y|²)=(|y−z₀|²−R²)/(R|x−y|²). The second formula follows by symmetry.] By (0.1), |∂_sϑ| ≤ C(1+1/ρ_{C₁}), |∂_rϑ| ≤ C(1+1/ρ_{C₂}). The arcs C_z∩10A and C₂∩10B′ have lengths ≤Cmin(a,ρ_{C₁}) and ≤Cmin(b′,ρ_{C₂}). So they can be divided into ≤C arcs S, S′ such that ϑ varies by at most 1/10 on each product S×S′. It suffices to estimate the operators 𝒯_{S,S′} with kernel e^{iTΦ} on S×S′.

*Proof of (E2).* Let ρ:=ρ_{C₁} ≤ c₂₃; the radius R of C_z satisfies ρ/2 ≤ R ≤ 2ρ. Since |x−y| ≥ c_χ/2, the distance of y∈S′ from the centre z₀ is ≥3c_χ/8 if c₂₃ is small, so g_{C_z}(y) ≥ c/ρ. The kernel of 𝒯\*\_{S,S′}𝒯_{S,S′} is

K(r₁,r)=∫_Se^{iψ(s)}ds, ψ(s)=T(Φ(x(s),y(r))−Φ(x(s),y(r₁))), ψ′(s)=T∫_{r₁}^rθ(s,r′)dr′.

*Case 1: |cos ϑ| ≥ 1/4 somewhere on S×S′.* Then |cos ϑ| ≥ 1/8 on S×S′ with a fixed sign, so |ψ′| ≥ cT|r−r₁|, while |ψ″| ≤ CT|r−r₁|/ρ. Integration by parts gives |K| ≤ C/(T|r−r₁|)·(1+|S|/ρ) ≤ Ch/|r−r₁|. Also |K| ≤ |S| ≤ Cρ. So |K| ≤ C(hρ/|r−r₁|)^{1/2}.
*Case 2: |cos ϑ|<1/4 on S×S′.* Then |sin ϑ| ≥ 0.9 and, by (5.4), ∂_sθ=−|x−y|^{-2}sin ϑ ∂_sϑ+cos ϑ ∂_s|x−y|^{-2} has a fixed sign and |∂_sθ| ≥ c/ρ, if c₂₃ is small. So |ψ″| ≥ cT|r−r₁|/ρ, and van der Corput's lemma gives |K| ≤ C(hρ/|r−r₁|)^{1/2}.
Schur's test: ‖𝒯_{S,S′}‖² ≤ sup_{r₁}∫_{S′}|K(r₁,r)|dr ≤ C(hρb′)^{1/2}. So (ab′)^{-1}‖𝒯_z‖² ≤ C(hρ/(a²b′))^{1/2} ≤ C(2^{-w}ρ/a)^{1/2}. With (5.2) this is the first claim. The second one is proved in the same way with 𝒯_{S,S′}𝒯\*\_{S,S′}, with kernel ∫_{S′}e^{iT(Φ(x(s),y(r))−Φ(x(s₁),y(r)))}dr and ∂_rϑ=±g_{C₂}(x)/|x−y|²: ‖𝒯_z‖² ≤ C(hρ_{C₂}a)^{1/2}, (ab′)^{-1}‖𝒯_z‖² ≤ C(2^{-w}ρ_{C₂}/b′)^{1/2}. ∎

*Proof of (E3).* The circles in 𝒞_Λ with radius ≥c₂₃/4 are finite in number (Proposition 1.1). So we fix C₁,C₂; constants may depend on them. We claim: for |z| ≤ h^{1/2}

(5.5) ‖𝒯_z‖² ≤ Ch^{1/2}log(2/h).

Consider first z=0 and a point (x,y)∈C₁×C₂ with |x−y| ≥ c_χ/2. At least one of the following holds at (x,y): (1) θ≠0; (2) θ=0, y∉C₁, and then ∂_sθ=−|x−y|^{-2}sin ϑ ∂_sϑ≠0; (3) θ=0, x∉C₂, and then ∂_rθ≠0; (4) θ=0 and x,y∈C₁∩C₂. In case (4) C₁≠C₂: for C₁=C₂, (5.4) shows that ϑ is constant, and for antipodal points x,y one gets ττ′/(x−y)²=±1/(4ρ²), so θ≠0. So in case (4) C₁ and C₂ intersect in the two points x=x(s₀), y=y(r₀), transversally. By (5.4) ∂_sϑ(s,r₀)=0 for all s; so ϑ(s,r₀) is constant and θ(s,r₀)=0 for all s. Moreover ∂_rg_{C₁}(y(r))=2⟨n_{C₁},τ′⟩≠0 at r=r₀. So ∂_sϑ(s,r)=(r−r₀)G(s,r), G(s₀,r₀)≠0, and cos ϑ(s,r)=O(|r−r₀||s−s₀|+|r−r₀|²) since ∂_rϑ=±g_{C₂}(x(s))/|x−y|²=O(|s−s₀|) at r=r₀. Hence ∂_sθ(s,r)=(r−r₀)G₁(s,r) with |G₁| ≥ c and a fixed sign in a neighbourhood of (s₀,r₀).
By compactness there are finitely many products of open arcs covering {(x,y)∈C₁×C₂: |x−y| ≥ c_χ/2}, such that on each of them (1) |θ| ≥ c, or (2) |∂_sθ| ≥ c, or (3) |∂_rθ| ≥ c, or (4) ∂_sθ=(r−r₀)G₁, |G₁| ≥ c. We divide C₁ and C₂ into finitely many arcs S,S′ so short that each S×S′ which meets this set lies in one of the products; in case (4) we divide S′ at r₀. Parametrise C_z by the angle, i.e. by s∈C₁. Then θ and its derivatives change by O(|z|). So for small |z| (1)–(3) remain true with c/2, and in case (4) ∂_sθ=(r−r₀)G₁+O(|z|).
(1): |ψ′| ≥ cT|r−r₁|, |ψ″| ≤ CT|r−r₁|; so |K| ≤ Cmin(1,h/|r−r₁|) and Schur's test gives ‖𝒯_{S,S′}‖² ≤ Ch log(2/h). (2): |ψ″| ≥ cT|r−r₁|, |K| ≤ C(h/|r−r₁|)^{1/2}, ‖𝒯_{S,S′}‖² ≤ Ch^{1/2}. (3): the same for 𝒯𝒯*. (4): put u=|r₁−r₀|, v=|r−r₀|; r,r₁ are on the same side of r₀. Then |ψ″| ≥ T|v−u|(c(u+v)−C|z|). So |K| ≤ C(h/(|v−u|(u+v)))^{1/2} if u+v ≥ C′|z|, and |K| ≤ C always. So

∫|K(r₁,r)|dr ≤ C|z|+Ch+Ch^{1/2}∫_h^C(|v−u|(u+v))^{-1/2}dv ≤ C|z|+Ch^{1/2}log(2/h),

because the integral over v ≤ 2u is ≤C and the integrand is ≤2/v for v ≥ 2u. This proves (5.5), and (E3) follows from (5.2). ∎

## 6. Points with few non-circular scales

**6.1 Following circles.** Let κ₁:=min(κ_\*/3,1/(6C₄₁)), with κ_\*,C₄₁ from the end of §1. Let κ₂<κ₁/4 (to be chosen) and s₁:=⌊log₂(κ₁/κ₂)⌋. Let x∈X_I. A level j∈[j₀,j₁] is called circular for x if the scale 2^{-j} is κ₂-circular for Λ at x. At most αn levels are not circular. For C∈𝒞_Λ with dist(x,C)<κ₁2^{-j₀} let e_x(C):=max{j∈[j₀,j₁]: dist(x,C)<κ₁2^{-j}}.

Let b₁ be the smallest circular level. If b_k is defined, let C_k=C_k(x) be a circle for which e_x(C) is maximal among all C∈𝒞_Λ with ρ_C ≥ 2^{-b_k} and dist(x,C)<κ₁2^{-b_k} (a finite non-empty set; ties are decided by a fixed enumeration of 𝒞_Λ); e_k:=e_x(C_k); b_{k+1} is the smallest circular level >e_k, if there is one. Let r_k ≥ 0 be the integer with 2^{-r_k} ≤ ρ_{C_k}<2^{1−r_k}; r_k:=0 if ρ_{C_k} ≥ 1. Let K be the number of circles.

(6.1) e_k ≥ min(b_k+s₁,j₁), *so K ≤ n/s₁+1.* [As b_k is circular, there is C with ρ_C ≥ 2^{-b_k}, dist(x,C)<κ₂2^{-b_k} ≤ κ₁2^{-b_k−s₁}.]

(6.2) r_k ≤ b_k, *and* b_{k−1}<r_k *for k ≥ 2.* [If r_k ≤ b_{k−1}, then C_k was admissible in step k−1, because dist(x,C_k)<κ₁2^{-b_k}<κ₁2^{-b_{k−1}}; but e_x(C_k) ≥ b_k>e_{k−1} contradicts the maximality of e_{k−1}.]

(6.3) *If k ≥ 2 and r_k ≤ e_{k−1}, then C_{k−1} and C_k have a common point q with |x−q| ≤ 2^{-(e_{k−1}+1)}.* [Put ϱ=2^{-e_{k−1}}. The circles are different since e_x(C_k)>e_x(C_{k−1}). Both have radius ≥ϱ and distance <κ₁ϱ from x, so |g_{C_{k−1}}(x)|,|g_{C_k}(x)| ≤ 3κ₁ϱ by (0.1). Apply the crossing property in §1.]

*Types.* A *step* is a pair (j,j+1) of consecutive levels; intervals [i,i′] of levels are regarded as sets of steps. Let

S_k:=[b_k,min(e_k,r_{k+1})] (S_K:=[b_K,e_K]); D_k:=[r_k,e_{k−1}+1] if k ≥ 2, r_k ≤ e_{k−1}; D_k:=∅ otherwise.

By (6.2) and e_{k−1}+1 ≤ b_k these intervals follow each other without overlap in the order S₁,D₂,S₂,D₃,…. The remaining steps are of type N; they lie in [j₀,b₁], [e_K,j₁] and between e_{k−1} and b_k. The levels strictly between e_{k−1} and b_k are not circular. So there are at most αn+K+1 steps of type N, and [j₀,j₁] is divided into at most 3K+2 intervals of constant type. Moreover

(6.4) *for k ≥ 2, R_k:=[r_k,b_k] lies between S_{k−1} and S_k, and all its steps have the type D_k or N; and b₁−r₁ ≤ b₁ ≤ j₀+αn.*

*Patterns.* The pattern of x is p=(b_k,e_k,r_k)\_{k ≤ K}; X_p is the set of all x∈X_I with pattern p. As b_k, e_k and (for k ≥ 2) r_k are increasing, the number of patterns is ≤(n+1)(Σ_{K ≤ n/s₁+1}binom(n+1,K))³ ≤ 2^{ϵ(s₁)n} for n ≥ n₀(s₁), with ϵ(s₁)→0 for s₁→∞.

(6.5) *Let i<i′, A∈𝒜_i, 𝒮₁={A′∈𝒜_{i′}: A′⊂A, A′∩X_p≠∅}. If [i,i′]⊂D_k, then #𝒮₁ ≤ C. If [i,i′]⊂S_k, there are at most C circles C∈𝒞_Λ with 2^{-i} ≤ 2^{-r_k} ≤ ρ_C (and ρ_C<2^{1−r_k} if r_k ≥ 1) such that each A′∈𝒮₁ satisfies dist(A′,C) ≤ 2^{-i′} for one of them.* Here C=C(Γ).

[Let x∈A′∩X_p. In the second case take C=C_k(x); then dist(x,C)<κ₁2^{-i′} as i′ ≤ e_k, and r_k ≤ b_k ≤ i. All these circles have radius ≥2^{-i} and meet the disc of radius 5·2^{-i} around a point of Λ; use (G1). In the first case |x−q| ≤ 2^{-i′} for a common point q of C_{k−1}(x) and C_k(x); both have radius ≥2^{-r_k} ≥ 2^{-i}, since ρ_{C_{k−1}} ≥ 2^{-b_{k−1}}; by (G1) there are at most C such points q for given A.]

*The variable y.* For y∈X_I we use the same construction and denote its data by b̂_l,ê_l,r̂_l, 1 ≤ l ≤ K̂. The cells B∈ℬ_j have side 2^{-(n−j)}; so we reflect the levels: S′\_l:=n−Ŝ_l, D′\_l:=n−D̂_l, R′\_l:=n−R̂_l=[n−b̂_l,n−r̂_l]. From left to right the order is now …,S′₂,D′₂,S′₁ (with N-steps in between), the right end of S′\_l is n−b̂_l, and for l ≥ 2 R′\_l lies between S′\_l and S′\_{l−1}. For B′∈ℬ_{i′} and 𝒮₂={B∈ℬ_i: B⊂B′, B∩X_{p′}≠∅}, (6.5) says: #𝒮₂ ≤ C if [i,i′]⊂D′_l; if [i,i′]⊂S′_l, there are at most C circles with radius ≥2^{-r̂_l} ≥ 2^{-(n−i′)} (and <2^{1−r̂_l} if r̂_l ≥ 1) such that each B∈𝒮₂ has distance ≤2^{-(n−i)} from one of them.

**6.2 Windows.** Fix patterns p for x and p′ for y. The end points of all intervals of constant type, for x and for y, divide [j₀,j₁] into *windows* W=[i,i′]; w=i′−i. In a window the types of x and of y are constant. There are at most 3(K+K̂)+4 ≤ 6n/s₁+10 windows. Put r₀:=⌈log₂(2/c₂₃)⌉.

**Lemma 6.1.** *The blocks 𝖳(𝒮₁,𝒮₂) of §5 for W, with 𝒮₁,𝒮₂ as above, satisfy ‖𝖳‖ ≤ C₄₃2^{-g(W)}, C₄₃=C₄₃(Γ), where*
(N) *g(W)=0 if one of the types is N;*
(D) *g(W)=w/2 if no type is N and at least one is a D_k or D′_l;*
(S) *g(W)=¼max(0, w−(i−r_k), w−(n−r̂_l−i′)) if the types are S_k and S′_l; the second entry is omitted if r_k<r₀, the third if r̂_l<r₀;*
(L) *but g(W)=n/20 if the types are S₁,S′₁, r₁,r̂₁<r₀, w ≥ ¾(j₁−j₀), j₀ ≤ n/32 (n large).*

*Proof.* (N) is (E0). (D): by (6.5) one of #𝒮₁,#𝒮₂ is ≤C and the other ≤C2^w. Use (E1). (S): divide 𝒮₁ and 𝒮₂ into ≤C parts according to the circles in (6.5) and use (E0) and (E2) for each pair of parts. If r_k ≥ r₀, then ρ_C<2^{1−r_k} ≤ c₂₃ and ρ_C/2^{-i} ≤ 2·2^{i−r_k}, i ≥ r_k. Similarly for y, where b′=2^{-(n−i′)}, ρ/b′ ≤ 2·2^{n−i′−r̂_l}. (L): all circles in question have radius ≥2^{1−r₀} ≥ c₂₃/2. We have i′ ≥ w ≥ ¾(n−2j₀) ≥ 0.7n, so 3·2^{-i′} ≤ h^{1/2}; and ab′=2^{w−n} ≥ 2^{-n/4−3n/64}. So (E3) gives ‖𝖳‖ ≤ C(n2^{-n/2+n/4+3n/64})^{1/2}+C2^{-0.35n} ≤ C2^{-n/20}. ∎

**6.3 The product.** *‖1_{X_p}𝖡1_{X_{p′}}‖ ≤ C·C₄₃^{#W}2^{−Σ_Wg(W)}.*

*Proof.* Let f be supported in X_{p′}, let j₀=i₀<i₁<…<i_q=j₁ be the end points of the windows, and N_s²:=Σ‖v_{A,B}‖²_{H⁴(A)}, the sum over all A∈𝒜_{i_s} that meet X_p and all B∈ℬ_{i_s}. By Lemma 4.2(a) N_0 ≤ C‖f‖. By Lemma 4.2(b) ‖1_{X_p}𝖡f‖ ≤ CN_q. If A′∈𝒜_{i_s} meets X_p, so does the cell A∈𝒜_{i_{s−1}} that contains A′; and v_{A,B}=0 if B∩X_{p′}=∅. So by (4.1), for each pair (A,B′)∈𝒜_{i_{s−1}}×ℬ_{i_s} the block 𝖳(𝒮₁,𝒮₂) maps (v_{A,B})\_{B⊂B′} to (v_{A′,B′})\_{A′⊂A}. Different pairs (A,B′) involve disjoint sets of indices. So N_s ≤ C₄₃2^{-g(W_s)}N_{s−1}. ∎

**6.4 Lemma 6.2.** *Let j₀ ≤ n/32 and n large. Let Λ_N be the number of steps whose x-type or y-type is N; so Λ_N ≤ 2αn+K+K̂+2. Then Σ_Wg(W) ≥ c₄₅n−C₄₆(Λ_N+αn+j₀) with absolute constants c₄₅,C₄₆>0.*

*Proof.* By (6.2), r_k>b_{k−1} ≥ j₀ ≥ r₀ for k ≥ 2 and n large. So r_k<r₀ is possible only for k=1; similarly r̂_l<r₀ only for l=1. Let G be the total length of all windows of kind (D) and of those of kind (S) with g(W) ≥ w/8. The other windows with types S_k,S′_l are called *bad*. A bad window W=[i,i′] satisfies

(6.6) w<2(i−r_k) if r_k ≥ r₀; w<2(n−r̂_l−i′) if r̂_l ≥ r₀.

*(α)* Bad windows with r_k ≥ r₀, i=b_k: there is at most one for each k, and w<2(b_k−r_k); this is 2|R_k| if k ≥ 2 and ≤2(j₀+αn) if k=1.
*(β)* Bad windows with r̂_l ≥ r₀, i′=n−b̂_l: at most one for each l, and w<2|R′\_l| if l ≥ 2, w<2(j₀+αn) if l=1.
By (6.4) the steps in ∪_{k ≥ 2}R_k have x-type D_k or N; so they lie in windows of the kinds (D),(N), and Σ_{k ≥ 2}|R_k| ≤ G+Λ_N. The same holds for y. Hence the total length of the bad windows in (α),(β) is ≤4(G+Λ_N)+4(j₀+αn).

*(γ)* Let W=[i,i′] be a bad window with r_k ≥ r₀ which is not in (α) or (β). So i>b_k, and the x-type is S_k on [b_k,i′]. Let W₁=[i₁,i₁′]⊂[b_k,i] be a window. Its x-type is S_k, and the x-type does not change at i₁′; so the y-type changes at i₁′. Suppose W₁ is bad, with y-type S′\_{l₁}. Then i₁′ is the right end n−b̂_{l₁} of S′\_{l₁}. As S′\_l lies to the right of S′\_{l₁}, we have l₁>l ≥ 1, so r̂_{l₁} ≥ r₀ and W₁ is in (β): w₁<2|R′\_{l₁}|. Here R′\_{l₁} lies between S′\_{l₁} and S′\_{l₁−1}, so R′\_{l₁}⊂[i₁′,i], and its steps have x-type S_k and y-type D′_{l₁} or N. So if G_k and Λ_k denote the numbers of steps in [b_k,i] that lie in windows counted in G, resp. have a type N, then the bad windows in [b_k,i] have total length ≤2(G_k+Λ_k), and i−b_k ≤ 3(G_k+Λ_k). By (6.6)

w<2(b_k−r_k)+2(i−b_k) ≤ 2(b_k−r_k)+6(G_k+Λ_k).

For given k there are at most two such windows W: if the y-type does not change at i′, then the x-type changes at i′ and W is the last window in S_k; if the y-type changes at i′, then i′=n−b̂_l, and since W is not in (β), r̂_l<r₀, l=1, and W is the last window in S′₁. Since the S_k are disjoint, the total length of these windows W is ≤4(G+Λ_N)+4(j₀+αn)+12(G+Λ_N).
*(γ′)* Bad windows with r̂_l ≥ r₀ that are not in (α),(β): the reflection j→n−j, which exchanges the roles of x and y, reduces them to (γ).
*(δ)* The remaining bad windows have r_k<r₀ and r̂_l<r₀. Then k=l=1 and W=W₀:=S₁∩S′₁; this is at most one window.

Let n′=j₁−j₀=n−2j₀ ≥ 15n/16. We have shown n′ ≤ C(G+Λ_N+j₀+αn)+|W₀| with an absolute C (|W₀|:=0 if (δ) does not occur). If |W₀| ≥ ¾n′, then g(W₀)=n/20 by (L). Otherwise G ≥ n′/(4C)−Λ_N−j₀−αn, and Σg(W) ≥ G/8. ∎

## 7. End of the proof of Theorem 4.1

By 6.3, Lemma 6.2 and the count of patterns, for n ≥ n₀ and j₀ ≤ n/32,

‖1_{X_I}𝖡1_{X_I}‖ ≤ Σ_{p,p′}‖1_{X_p}𝖡1_{X_{p′}}‖ ≤ C2^{2ϵ(s₁)n}C₄₃^{6n/s₁+10}2^{−c₄₅n+C₄₆(3αn+2n/s₁+4+j₀)}.

Now we choose the parameters. C₄₃=C₄₃(Γ), and c₄₅,C₄₆ are absolute.
1. Choose κ₂=κ₂(Γ) so small, i.e. s₁ so large, that 2ϵ(s₁)+(6/s₁)log₂C₄₃+2C₄₆/s₁ ≤ c₄₅/4.
2. Choose α=α(Γ)<1/4 with 3C₄₆α ≤ c₄₅/4.
3. Let β_II=β_II(Γ,κ₂,α)>0 be the number of Proposition 4.3.
4. Choose ρ₀ ≥ 63/64 with C₄₆(1−ρ₀) ≤ c₄₅/8. (Then j₀ ≤ n/32 for large n.)
For ρ₀ ≤ ρ<1 this gives ‖1_{X_I}𝖡1_{X_I}‖ ≤ C2^{−c₄₅n/4} ≤ Ch^{c₄₅/4}. Finally

1_X𝖡1_X=1_{X_I}𝖡1_{X_I}+1_{X_c∪X_f}𝖡1_X+1_{X_I}𝖡1_{X_c∪X_f},

and by Proposition 4.3 the last two terms have norm ≤Ch^{β_II}. (Multiplication with 1_{X_I} on the left does not increase the norm.) So Theorem 4.1 holds with β=min(c₄₅/4,β_II), which depends only on Γ. With §4.1 and [DZ, Theorem 3] this proves Theorem G. ∎
