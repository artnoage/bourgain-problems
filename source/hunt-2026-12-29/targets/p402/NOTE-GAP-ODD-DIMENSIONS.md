*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Three other AI agents, who had no part in writing it, audited complementary parts of the first version in a hostile way: `AUDIT-A-GAP-ODD-DIMENSIONS.md` (Sections 0, 1, 2 and 8 and the claims of novelty), `AUDIT-B-GAP-ODD-DIMENSIONS.md` (Sections 3 and 4) and `AUDIT-C-GAP-ODD-DIMENSIONS.md` (Sections 5, 6 and 7). None of them found a gap or an error in the proofs. The corrections concern wording, hypotheses and conventions that had not been written out, references, credit (one attribution was wrong), and the description of an obstruction in 0.1 and 8.2, which had been too strong; they are made in this version. The reports contain second derivations of Proposition 8 (A, Section 7), of the critical steps of Proposition 13 (B, Section 9) and of Section 6 (C, Section 7). There is no independent second proof of the whole, and the text depends on the notes that it uses, above all on [D3]. It is not refereed, and no human has checked it. sha256 of the audited version: be6b1d7b71b4bdc379ae359dbe9c024ff307e1cbfa0293d45588bc95b0519d21.*

# The essential spectral gap for δ>⌊d/2⌋−1: an improvement that depends only on δ and d

30 December 2026. This text uses the following notes of this folder. In brackets: the beginning of the sha256 of the original, with which the text was written, and of the published version, with which it was compared afterwards.

- [D3] = `NOTE-GAP-DIMENSION-THREE.md` (the text was written with the published version f0dc5e50…; audited by three AI agents). *Its Sections 3–8 are the model of this text; the reader needs them.*
- [C] = `NOTE-SPHERES-OF-HALF-DIMENSION.md` (51cfc6ee…, 9f4698e8…; audited by two AI agents). For the main theorem we use its Lemma 1, Proposition 3 and Proposition 4 only; the first two are proved there completely, up to the facts quoted from [E, §1] and [E, Lemma 4].
- [E] = `NOTE-EVEN-DIMENSIONS.md` (3fb1fb5d…, a617cf52…), [U] = `NOTE-ODD-DIMENSIONS.md` (eefa6614…, 8f754fb4…), ALLDIM = `NOTE-EVERY-DIMENSION.md` (47630851…, d521fca5…), P402 = `NOTE.md` (954a6585…, ae588851…). For the main theorem we use from [E], as in [D3], only the formulas of Section 1, (2.1), (2.2), Lemma 1, Lemma 4 and the proof of Proposition 1, which are written for every dimension. (What this proof uses is named in 8.3(a).)
- `NOTE-OBSTRUCTION-DIMENSION-FIVE.md` (42de1878…, 94e6062f…) is mentioned in 0.1 and 8.2. It is not used in the proofs.

The numbers of theorems, lemmas, formulas and sections are those of the published versions. (After the comparison pointers to the present text were added in these notes, except in P402 and in the last one; in the first paragraph of the last one half a sentence was added.)

## 0. Results

**Notation.** Γ ⊂ Isom(H^{d+1}) is a non-elementary convex cocompact group with limit set Λ_Γ ⊂ S^d and critical exponent δ_Γ. For torsion-free Γ with δ_Γ ≤ d/2 let i(Γ) be the improvement of the essential spectral gap as in [D3, §0]: the supremum of all e ≥ 0 such that for each ε₁>0 the resolvent R(s)=(Δ−s(d−s))^{-1} of Γ\H^{d+1} has only finitely many poles with Re s>δ_Γ−e+ε₁. Let e(Γ) ≤ i(Γ) be the gain in the fractal uncertainty principle for Λ_Γ over the volume bound. For 0 ≤ j ≤ d−1 let α_j(Γ) be the sphere exponent of [C, §0]: the supremum of all α ≥ 0 such that the Patterson–Sullivan measure satisfies μ_Γ(Σ^{(w)}) ≤ Cw^α for all round j-spheres Σ ⊂ S^d and 0<w ≤ 1, *where C may depend on Γ.* By [C, (0.2)]

(0.1) δ_Γ=α_0(Γ) ≥ α_1(Γ) ≥ ⋯ ≥ α_{d−1}(Γ), α_j(Γ) ≥ δ_Γ−j.

**Theorem W.** *Let d=2p+1 ≥ 5 be odd and α₀∈(0,1]. There is ε=ε(d,α₀)>0 with the following property. Let Γ ⊂ Isom(H^{d+1}) be a torsion-free non-elementary convex cocompact group with δ_Γ ≤ d/2 and*

 α_{p−1}(Γ) ≥ α₀.

*Then there is T₀=T₀(Γ,α₀) such that R(s) has no pole with Re s ≥ δ_Γ−ε and |Im s| ≥ T₀. In particular i(Γ) ≥ ε(d,α₀).*

Orientation reversing elements are allowed. ε does not depend on δ_Γ or on constants of Γ; T₀ does. (For d=3, p=1 we have α_0(Γ)=δ_Γ, and the statement is [D3, Theorem V].)

**Corollary 1.** *Let d ≥ 1, t_d=max(0,⌊d/2⌋−1) and η∈(0,1]. There is ε(d,η)>0 with i(Γ) ≥ ε(d,η) for every torsion-free non-elementary convex cocompact Γ ⊂ Isom(H^{d+1}) with t_d+η ≤ δ_Γ ≤ d/2.*

*Proof.* For odd d ≥ 5 we have t_d=p−1 and α_{p−1}(Γ) ≥ δ_Γ−(p−1) ≥ η by (0.1); use Theorem W. The other cases are known: for d=1, d=2 and even d ≥ 4 we have t_d=⌊(d−1)/2⌋, and the statement is [E, Corollary 2(a)] (due to Bourgain–Dyatlov, arXiv:1704.02909v2, Theorems 1 and 2 with the remarks after them, for d=1, and to P402, Theorem 6, for d=2); for d=3 it is [D3, Theorem V] with δ₀=η. ∎

*New are the odd dimensions d ≥ 5 and (d−3)/2<δ_Γ ≤ (d−1)/2,* for example d=5 and 1<δ_Γ ≤ 2, or d=7 and 2<δ_Γ ≤ 3. For (d−1)/2<δ_Γ ≤ d/2 the statement was proved in [U]. In the same way Theorem W, [C, Theorem C] (for d=1 and even d) and [D3, Theorem V] give: *for every d ≥ 1 there is ε(d,α₀)>0 with i(Γ) ≥ ε(d,α₀) whenever δ_Γ ≤ d/2 and α_{t_d}(Γ) ≥ α₀.*

**Corollary 2 (the gap and the uncertainty principle are different in every odd dimension ≥ 3).** *Let d ≥ 3 be odd and (d−3)/2<δ ≤ (d−1)/2. The infimum of e(Γ) over all torsion-free non-elementary convex cocompact Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ is 0, and the infimum of i(Γ) over these groups is positive.*

*Proof.* The first statement is ALLDIM, Theorem D(b), which applies because δ ≤ ⌊(d−1)/2⌋ (by Selberg's lemma we may pass to a torsion-free subgroup of finite index; e(Γ) and δ_Γ depend only on the limit set). The second one is Corollary 1. ∎

**Corollary 3 (limit sets in round spheres).** *Let D ≥ 3, 0<δ ≤ D/2, and let Γ_n ⊂ Isom(H^{D+1}) be torsion-free non-elementary convex cocompact groups with δ_{Γ_n}=δ and i(Γ_n)→0. Let p_n be the smallest dimension of a round sphere that contains Λ_{Γ_n}. Then δ ≤ ⌊p_n/2⌋−1 for all large n.*

(Known were δ ≤ ⌊(p_n−1)/2⌋, [E, Corollary 3], and p_n ≥ 4, [D3]. For odd p_n the new bound is better by 1. For even p_n the bound can be improved by 1, too: `NOTE-GAP-EVEN-DIMENSIONS.md`, Corollary 4, proved later. For p_n=7 and p_n ≥ 9 there is a still better bound, δ ≤ ⌊(p_n−2)/3⌋: `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollary 4, proved on 31 December 2026.) The proof is in 7.2.

**0.1 The role of the exponent.** For the *uncertainty principle* the condition α_{(d−3)/2}(Γ) ≥ α₀ is not sufficient when d is odd ([C, Proposition S]); there one needs spheres of dimension (d−1)/2. The examples are groups whose limit sets are concentrated near two linked round p-spheres, d=2p+1. Theorem W says that for the *gap* such examples do no harm, exactly as in the case p=1 of [D3]. The remaining case for odd d is δ ≤ (d−3)/2, and for even d ≥ 6 it is δ ≤ d/2−2; for d=4 the case δ ≤ 1 was settled later, in `NOTE-GAP-DIMENSION-FOUR.md`, and for even d ≥ 6 the case d/2−2<δ ≤ d/2−1, in `NOTE-GAP-EVEN-DIMENSIONS.md`. For d=7 and d ≥ 9 the case ⌊(d−2)/3⌋<δ ≤ ⌊(d−3)/2⌋ was settled, too, on 31 December 2026, by another method, in `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollary 1. So d ≥ 5 and δ ≤ ⌊(d−2)/3⌋ remains. The method of [D3] and of this text cannot give everything. By `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`, for d ≥ 5 and a dense set of exponents δ<⌊(d−2)/3⌋ there are groups with *three* mutually linked spheres for which one would need an additional estimate, namely uniform cancellation in short sums over groups that act on these spheres, or cancellation between different classes of words. We do not know such an estimate. (For circles and blocks of length (½+θ₀)log T with a fixed θ₀∈(0,½) uniform cancellation in short sums was proved later, on 31 December 2026: `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md`, Corollary 2. This is not a proof of a uniform gap.) This is not a counterexample to a uniform gap. For d=5 these exponents are dense in (0,1). So for d=5 Corollary 1, which covers all δ_Γ>1, goes as far as the method without such an estimate can go in terms of δ_Γ alone, except for the end point δ_Γ=1 (on which see 4.5 there).

**0.2 Idea of the proof.** We follow [D3]. There d=3, circles may be heavy (that is, carry a non-negligible part of μ in a small neighbourhood) but points are not. Here p-spheres may be heavy but (p−1)-spheres are not, and circles have the role of p-spheres. In the bilinear form the points x on the right side can concentrate near p-dimensional planes, and the points y′ on the left side near (p+1)-dimensional planes, *because we start at a time at which y′ is not near a heavy p-sphere.* Since p+(p+1)=d, the multilinear estimates of [D3, §3] hold after a change of dimensions (Section 2). If there is no cancellation, then the random orthogonal matrix maps a p-plane V to the orthogonal complement of a (p+1)-plane. This happens for many words only if two different reflections map the same p-plane to the same p-plane. For p ≥ 2 this is a simpler condition than for p=1 (Lemma 4 and Section 4): it forces a point to be near a circle, which is not heavy for p ≥ 2, or near a p-sphere or a (p+1)-sphere that are determined by the data. As in [D3] we conclude that all later times are pure, i.e. everything happens near heavy p-spheres. In that case (Section 6) the bilinear form is reduced from R^d to R^p; the matrices become conformal matrices of R^p, and both measures are non-concentrated near (p−1)-planes. So the total dimension is almost 2p, which is larger than p, and there is cancellation. The new point in Section 6 is that for p ≥ 2 the directions of the p-spheres at *all* times between two random blocks have to be fixed, not only at the ends.

## 1. Notation, heavy p-spheres, directions, reflections

**1.1 Conventions.** *From now on p ≥ 2 and d=2p+1.* The conventions of [D3, 1.1] are used with R^d, R^{d+2}, O(d), CO(d) in the place of R³, R⁵, O(3), CO(3); Gr(l,n) is the set of the l-dimensional subspaces of R^n, and d(A,B)=‖P_A−P_B‖ for A,B ∈ Gr(l,n). We often use: *if dim A=dim B, then d(A,B)=‖P_{B^⊥}P_A‖=‖P_{A^⊥}P_B‖.* Γ is torsion-free, non-elementary and convex cocompact, Λ ≠ S^d is its limit set, ∞∉Λ, so Λ ⊂ R^d, δ=δ_Γ ≤ d/2, and μ is the conformal probability measure on Λ. **The formulas (1.1)–(1.7) of [D3, 1.2] and Lemmas 2 and 5 of [D3] hold for every d,** with the changes just named (they are quoted there from [E, §1], where d is arbitrary; the proofs of the two lemmas do not use d). We cite them as [D3, (1.1)] etc. In particular 𝐯(x)=(x,|x|²,1) ∈ R^{d+2}, 𝔅(𝐯(x),𝐯(y))=|x−y|², F(x,U)=R𝐯(x)+D_xU, dim F(x,U)=dim U+1, 𝐨=(0,1,0), J(v)=v/|v|², R_v=1−2vv^T/|v|². For fixed x ∈ B₀ the vectors 𝐯(x), D_xh_1,…,D_xh_d ((h_ν) an orthonormal basis of R^d) and 𝐨 are a basis of R^{d+2} whose condition number is bounded. C, c may depend on Γ and on numbers fixed before, never on T; *exponents never depend on Γ.* For a subspace L ⊂ R^{d+2} let L^{[w]}={x ∈ B₀: dist(𝐯(x),L) ≤ w}.

**The parameter β.** Let β ∈ (0,1) be a number with β ≤ δ and

(1.1) μ(S^{[w]}) ≤ C_Nw^β *for every subspace S ⊂ R^{d+2} with* dim S ≤ p+1 *and 0<w ≤ 1.*

By [C, Lemma 1] with j=p−1 this holds with β=α₀/9 if α_{p−1}(Γ) ≥ α₀; and β<α₀ ≤ δ by (0.1). *From now on we use only (1.1) and β ≤ δ, and we find an ε that depends only on d and β.* Subspaces of dimension p+1 belong to round (p−1)-spheres; as 3 ≤ p+1, (1.1) contains the case of circles.

**1.2 Planes after the inversion.**

**Lemma 1.** *Let c₁>0. There is C such that for q ∈ B₀, every affine subspace E ⊂ R^d with* dim E=l *and 0<w ≤ 1 there is S ∈ Gr(l+2,d+2) with 𝐯(q) ∈ S and {x ∈ B₀: |x−q| ≥ c₁, dist(J(x−q),E) ≤ w} ⊂ S^{[Cw]}. Hence for* l ≤ p−1 *the μ-measure of this set is ≤ Cw^β.*

*Proof.* Let E=z₀+U with a linear subspace U and S=R𝐯(q)+D_qU+R(D_qz₀+𝐨). For x in the set and z=J(x−q), [D3, (1.6)(iii)] gives |z|²𝐯(x)=|z|²𝐯(q)+D_qz+𝐨, which has distance ≤ Cw from S, and |z| ≥ c. The last claim is (1.1) (with Cw in the place of w; for Cw>1 it is trivial). ∎

**1.3 Heavy p-spheres.** These belong to L ∈ Gr(p+2,d+2).

**Lemma 2.** *(a) Let L,L′ ∈ Gr(p+2,d+2), d(L,L′) ≥ s, 0<w ≤ s ≤ 1. Then μ(L^{[w]}∩L′^{[w]}) ≤ C₂(w/s)^β. (b) Let h ∈ (0,1], C₂(w/s)^β ≤ h²/16, and let 𝓛 ⊂ Gr(p+2,d+2) be a set with mutual distances ≥ s such that μ(L^{[w]}) ≥ h for L ∈ 𝓛. Then #𝓛 ≤ 2/h.*

*Proof.* (a) By [D3, (1.7)(ii)] the intersection lies in S₁^{[3w/s]} with dim S₁=p+1; use (1.1). (b) As in [D3, Lemma 3(b)]. ∎

**Directions.** Let L ∈ Gr(p+2,d+2) contain 𝐯(x), and suppose that the functional 𝔅(𝐯(x),·) does not vanish on L. Then its kernel in L is a (p+1)-dimensional subspace of F(x,R^d) that contains 𝐯(x), so it is F(x,U) with a unique U=:dir(L,x) ∈ Gr(p,d).

**Lemma 3 (directions).** *Let c₁>0; x,y,… are points of B₀, U,U′ ∈ Gr(p,d), and ϵ is small.*
 (a) *If x≠y, then L=F(y,U)+R𝐯(x) has dimension p+2, dir(L,y)=U, dir(L,x)=R_{x−y}U. If γ≠1, x≠q_γ and dir(L,x) is defined, then dir(γ̃L,γx)=O_γR_{x−q_γ}dir(L,x).*
 (b) *Let 𝐯(x) ∈ L, 𝐯(x′) ∈ L′, L,L′ ∈ Gr(p+2,d+2), and let the norms of 𝔅(𝐯(x),·)|\_L, 𝔅(𝐯(x′),·)|_{L′} be ≥ c₁. Then d(dir(L,x),dir(L′,x′)) ≤ C(d(L,L′)+|x−x′|).*
 (c) *Let |x−y| ≥ c₁, x,y ∈ L^{[ϵ]}, L ∈ Gr(p+2,d+2). Then d(L,F(y,U)+R𝐯(x)) ≤ Cϵ for some U.*
 (d) *Let |x−q|,|y−q| ≥ c₁, x,y ∈ L^{[ϵ]}, 𝐯(q) ∈ L ∈ Gr(p+2,d+2), U=dir(L,q). Then dist(J(x−q)−J(y−q),U) ≤ Cϵ.*
 (e) *Let |x−y|,|x−y′| ≥ c₁. Then d(F(y,U)+R𝐯(x),F(y′,U′)+R𝐯(x)) ≤ C(|y−y′|+d(U,U′)).*

*Proof.* This is the proof of [D3, Lemma 4] with the space U in the place of the line Re. *If 𝐯(x) ∈ L and L contains a vector ω with |ω−𝐯(y)| ≤ ϵ, |x−y| ≥ c₁, then |𝔅(𝐯(x),ω)| ≥ c₁²−Cϵ, so the functional has norm ≥ c.* (a) 𝐯(x) ∉ F(y,R^d), as |x−y|²≠0; so dim L=p+2, L∩F(y,R^d)=F(y,U), and dir(L,x)=R_{x−y}U by [D3, (1.6)(ii)]. The last claim is [D3, (1.6)(i)], as γ̃ preserves 𝔅. (b) For a unit vector ω ∈ F(x,dir(L,x)) there is ω′ ∈ L′ with |ω−ω′| ≤ d(L,L′), so |𝔅(𝐯(x′),ω′)| ≤ C(d(L,L′)+|x−x′|), and ω′ is within C(d(L,L′)+|x−x′|)/c₁ of the kernel F(x′,dir(L′,x′)). Use [D3, (1.7)(i),(iii)]. (c) The projections l_x,l_y of 𝐯(x),𝐯(y) to L span a plane, |l_x∧l_y| ≥ c. Let L° be the span of 𝐯(x),𝐯(y) and of the orthogonal complement of this plane in L. Then d(L,L°) ≤ Cϵ and L°=F(y,U)+R𝐯(x) with U=dir(L°,y). (d) Let z=J(x−q), z₁=J(y−q). By [D3, (1.6)(iii)] D_q(z−z₁)=|z|²𝐯(x)−|z₁|²𝐯(y)−(|z|²−|z₁|²)𝐯(q); so there is ω ∈ L with |D_q(z−z₁)−ω| ≤ Cϵ. As 𝔅(𝐯(q),D_q·)=0, |𝔅(𝐯(q),ω)| ≤ Cϵ, and ω is within Cϵ of F(q,U). So |D_q(z−z₁)−t𝐯(q)−D_qu| ≤ Cϵ for some t ∈ R, u ∈ U. The last coordinate gives |t| ≤ Cϵ, and then the first d coordinates give |z−z₁−u| ≤ Cϵ. (e) Choose orthonormal bases (u_ν) of U and (u_ν′) of U′ with |u_ν−u_ν′| ≤ Cd(U,U′). The bases (𝐯(y),D_yu_ν,𝐯(x)) and (𝐯(y′),D_{y′}u_ν′,𝐯(x)) have bounded condition numbers and differ by O(|y−y′|+d(U,U′)). ∎

**1.4 Two p-planes and a reflection.** In [D3] (p=1) the equation R_en=±n₂ was solved for e. For p ≥ 2 we need:

**Lemma 4.** *Let 1 ≤ l<d, N,N₂ ∈ Gr(l,d), g=d(N,N₂), let e be a unit vector, R_e=1−2ee^T, ϵ>0 and d(R_eN,N₂) ≤ ϵ.*
 (i) *If g>0, then dist(e,G) ≤ 2ϵ/g for some G ∈ 𝔤(N,N₂), where 𝔤(N,N₂) is a set of four subspaces of dimension ≤ 1 which depends only on N and N₂.*
 (ii) *|P_Ne| ≤ g+ϵ or |P_{N^⊥}e| ≤ g+ϵ.*

*Proof.* Let a=|P_Ne|, b=|P_{N^⊥}e|, a²+b²=1. Choose unit vectors e₁ ∈ N, e₂ ∈ N^⊥ with e=ae₁+be₂, and let f₁=R_ee₁ ∈ R_eN, f₂=R_ee₂ ∈ (R_eN)^⊥. For w ∈ N we have R_ew=w−2a⟨w,e₁⟩e. So for v=R_ew ∈ R_eN, P_{N^⊥}v=−2ab⟨w,e₁⟩e₂=−2ab⟨v,f₁⟩e₂; and for w ∈ N, P_{(R_eN)^⊥}w=R_eP_{N^⊥}R_ew=−2ab⟨w,e₁⟩f₂. That is,

(1.2) P_{N^⊥}P_{R_eN}=−2ab e₂f₁^T, P_{(R_eN)^⊥}P_N=−2ab f₂e₁^T.

Hence d(N,R_eN)=2ab ≤ g+ϵ. As max(a,b) ≥ 1/√2, min(a,b) ≤ (g+ϵ)/√2. This is (ii).
(i) Let A=P_{N^⊥}P_{N₂} and B=P_{N₂^⊥}P_N; ‖A‖=‖B‖=g. Choose unit vectors v₂ ∈ N₂, u₂ ∈ N^⊥ with Av₂=gu₂, A^Tu₂=gv₂ and v₁ ∈ N, u₁ ∈ N₂^⊥ with Bv₁=gu₁, B^Tu₁=gv₁ (singular vectors for the largest singular value). *We choose them as functions of (N,N₂) only,* and let 𝔤(N,N₂) consist of R(v₁+v₂), R(v₁−v₂), R(u₁+u₂), R(u₁−u₂). By d(R_eN,N₂) ≤ ϵ the matrices A and B differ from those in (1.2) by ≤ ϵ. So gu₂=Av₂ is within ϵ of Re₂, gv₂=A^Tu₂ is within ϵ of Rf₁, gv₁ is within ϵ of Re₁ and gu₁ is within ϵ of Rf₂. A unit vector v with dist(v,Re₁) ≤ t ≤ 1 satisfies |v−σe₁| ≤ √2t for a sign σ. We may assume ϵ/g ≤ ½, since otherwise the claim is trivial. *If a ≥ 1/√2,* then 2ae=e₁−f₁ differs from σv₁−σ′v₂, σ,σ′ suitable signs, by ≤ 2√2ϵ/g; so dist(e,R(v₁−σσ′v₂)) ≤ 2√2ϵ/(2ag) ≤ 2ϵ/g. *If b ≥ 1/√2,* the same argument for 2be=e₂−f₂ gives the claim with u₂,u₁. ∎

## 2. Multilinear estimates

In this section d ≥ 1 is arbitrary, M ≥ 1, ϱ=1/M, Q(ν)=Σ_mν(□_m)² over the cubes □_m=m+[0,ϱ)^d, m ∈ ϱZ^d, and

 𝒥(ν;X₁,…,X_k;P)=∫∫|E e^{iM⟨ξ,X₁⋯X_ku⟩}|dν(ξ)dP(u)

for independent random X₁,…,X_k ∈ CO(d) with C₀^{-1} ≤ ‖X_j‖ ≤ C₀ and probability measures ν,P on B(0,C₀) ⊂ R^d. An affine l-plane is a translate of an l-dimensional subspace (0 ≤ l ≤ d). *Growth* is [C, Proposition 4]: for 1 ≤ l ≤ d, η ∈ (0,1], κ ∈ (0,1), ε ∈ (0,½] there are k₁ and ε₅, depending only on d,l,η,κ,ε, such that the following holds for ϱ ≤ ϱ₀(C₀). Let g₁,…,g_{k₁} ∈ CO(d) be independent random matrices with C₀^{-1} ≤ ‖g_j‖ ≤ C₀ and P(|‖g_j‖−t| ≤ ρ) ≤ ϱ^{-ε₅}ρ^κ for t ∈ R, ρ ∈ [ϱ,1], and let ν₀ be a probability measure on B(0,C₀) with ν₀(E^{(ρ)}) ≤ ϱ^{-ε₅}ρ^η for all affine (l−1)-planes E and ρ ∈ [ϱ,1]. If ν_j is the law of g_jξ−g_j′ξ′ with independent ξ,ξ′ ∼ ν_{j−1} and a copy g_j′ of g_j, then

(2.1) (a) Q(ν_j) ≤ ϱ^{l−ε} *for some* j ≤ k₁; (b) *if l<d and ν₀(E^{(ϱ^{1−ε})})<ϱ^ε for all affine l-planes E, then Q(ν_j) ≤ ϱ^{l+ε/8} for some* j ≤ k₁.

[D3, Lemma 8] (Cauchy–Schwarz) and [D3, (3.5)] hold for every d with the same proofs. *Let p₁,p₂ ≥ 1 be integers with p₁+p₂=d.* We consider the conditions

(2.2) P(|‖X_j‖−t| ≤ ρ) ≤ M^{ε₅}ρ^κ *for* t ∈ R, ρ ∈ [M^{-1},1];
(2.3) ν(E^{(ρ)}) ≤ M^{ε₅}ρ^η *for all affine (p₁−1)-planes E*, P(E^{(ρ)}) ≤ M^{ε₅}ρ^η *for all affine (p₂−1)-planes E, ρ ∈ [M^{-1},1].*

In [D3, §3] d=3 and (p₁,p₂)=(1,2). Conditions of the form (2.3) are inherited, with an additional factor C, by the laws of gξ−g′ξ′, because g^{-1}(E+g′ξ′) is again an affine plane of the same dimension.

**Lemma 5.** *Let H ∈ M_d, ‖H‖ ≤ C₀, I(H)=∫∫e^{iM⟨ζ,Hu⟩}dν(ζ)dP(u). C depends on C₀.*
 (i) *If |Hu| ≥ ρ₀|u| for all u, ϱ ≤ ρ₀ ≤ 1, then |I(H)| ≤ C(ϱρ₀)^{-d/2}Q(ν)^{1/2}Q(P)^{1/2}.*
 (ii) *Let V ∈ Gr(p₁,d), W ∈ Gr(p₂,d), ϱ ≤ w ≤ 1, supp ν ⊂ V^{(w)}, supp P ⊂ W^{(w)}, σ=‖P_VHP_W‖>0. Then |I(H)| ≤ Cϱ^{-d}w^{d/2}(ϱ/σ)^{1/2}Q(ν)^{1/2}Q(P)^{1/2}.*

*Proof.* (i) is [D3, Lemma 9(i)] with the same proof, with N>d in the place of N>3 and CR^d in the place of CR³ in [D3, (3.1)]; in [C, (4.1)] it is stated for every d. (ii) As in [D3, Lemma 9(ii)], I(H)=∫∫e^{iM⟨ζ,Hu⟩}F_ν(ζ)φ̂(H^Tζ)^{-1}F_P(u)dζdu with functions F_ν,F_P that live near the supports and satisfy ‖F_ν‖₂² ≤ Cϱ^{-d}Q(ν), ‖F_P‖₂² ≤ Cϱ^{-d}Q(P). Write ζ=ζ₁+ζ₂ ∈ V⊕V^⊥, u=u₁+u₂ ∈ W⊕W^⊥, |ζ₂|,|u₂| ≤ 2w. For fixed ζ₂,u₂ the phase is M⟨ζ₁,P_VHP_Wu₁⟩ plus a function of ζ₁ plus a function of u₁. By the singular value decomposition of P_VHP_W: W→V there are orthonormal coordinates ζ₁=(s,s′), u₁=(t,t′), s,t ∈ R, in which ⟨ζ₁,P_VHP_Wu₁⟩=σst+ψ(s′,t′). For fixed s′,t′ the kernel e^{iMσst} on bounded sets has norm ≤ C(ϱ/σ)^{1/2} by Plancherel's theorem. With the Cauchy–Schwarz inequality in s′,t′ the integral over ζ₁,u₁ is ≤ C(ϱ/σ)^{1/2}‖F_ν(·+ζ₂)‖\_{L²(V)}‖F_P(·+u₂)‖_{L²(W)}. The variables ζ₂ and u₂ vary in sets of volume ≤ Cw^{d−p₁} and ≤ Cw^{d−p₂}; since (d−p₁)+(d−p₂)=d, the Cauchy–Schwarz inequality gives the claim. ∎

**Proposition 6 (no heavy plane on one side).** *Let η,κ ∈ (0,1), ε ∈ (0,½]. There are k₂,ε₅,ε₆, depending only on d,η,κ,ε, such that for k ≥ k₂ and M ≥ M₀(C₀,k): if (2.2), (2.3) hold and if ν(E^{(ϱ^{1−ε})})<ϱ^ε for every affine p₁-plane E or P(E^{(ϱ^{1−ε})})<ϱ^ε for every affine p₂-plane E, then 𝒥(ν;X₁,…,X_k;P) ≤ M^{-ε₆}.*

*Proof.* As in [D3, Proposition 10]. Let k₁′ be the largest number k₁ in (2.1) for l ∈ {p₁,p₂} and the parameters ε, ε/16; k₂=2k₁′+1; ε₅ is at most the corresponding numbers ε₅ and ≤ κε/(80d). By (2.1), used for ν with l=p₁ and X₁^T,X₂^T,…, and for P with l=p₂ and X_k,X_{k−1},…, there are j,j′ ≤ k₁′ with Q(ν_j)Q(P_{j′}) ≤ ϱ^{(p₁+p₂)+ε/8−ε/16}=ϱ^{d+ε/16}. Let X=X_{j+1}⋯X_{k−j′}, X′ an independent copy, ρ₀=ϱ^{ε/(40d)}. If |‖X‖−‖X′‖| ≥ ρ₀, then by Lemma 5(i) |I(X−X′)| ≤ C(ϱρ₀)^{-d/2}ϱ^{d/2+ε/32}=Cϱ^{ε/32−ε/80}. The opposite event has probability ≤ CM^{ε₅}ρ₀^κ ≤ Cϱ^{κε/(80d)}. So 𝒥(ν_j;X_{j+1},…,X_{k−j′};P_{j′})² ≤ E|I(X−X′)| ≤ Cϱ^{κε/(80d)}, and [D3, Lemma 8] gives the claim. ∎

**Proposition 7 (a p₁-plane and a p₂-plane).** *Let η,κ ∈ (0,1), ε̂ ∈ (0,¼], a₀=ε̂/(4(d+2)), 0<ω ≤ κε̂/256, ε₅ ≤ κε̂/64, ℓ ≥ 2, M ≥ M₀(C₀,ℓ,ω,ε̂,κ). Let X₁,…,X_ℓ satisfy (2.2). Let V ∈ Gr(p₁,d), W ∈ Gr(p₂,d), supp ν ⊂ V^{(w)}, supp P ⊂ W^{(w)}, w=ϱ^{1−a₀}, Q(ν) ≤ ϱ^{p₁−a₀}, Q(P) ≤ ϱ^{p₂−a₀}. Then 𝒥(ν;X₁,…,X_ℓ;P) ≤ M^{-ω}, or P(‖P_VX₁⋯X_ℓP_W‖ ≤ ϱ^{1−3ε̂/4}) ≥ ½M^{-2ω}.*

*Proof.* This is the proof of [D3, Proposition 11]. If σ=‖P_V(X−X′)P_W‖ ≥ ϱ^{1−ε̂/2}, Lemma 5(ii) gives

 |I(X−X′)| ≤ Cϱ^{-d+(d/2)(1−a₀)+1/2+(p₁−a₀)/2+(p₂−a₀)/2}σ^{-1/2}=Cϱ^{1/2−a₀(d+2)/2}σ^{-1/2} ≤ Cϱ^{ε̂/4−ε̂/8}=Cϱ^{ε̂/8},

as there. The rest is the same word for word, *because dim V+dim W=d is all that is used:* G=(y₂−y₂′)W has dimension p₂, since |(y₂−y₂′)u| ≥ ρ₀|u|; the inclusion y₁^TV ⊂^{Cϱ^{1−ε̂/2}/ρ₀} G^⊥ and dim G^⊥=d−p₂=p₁=dim V give d(y₁^TV,G^⊥) ≤ Cϱ^{1−ε̂/2}/ρ₀, and the same for y₁′; and ‖P_Vy₁y₂P_W‖=‖y₁‖‖y₂‖‖P_{y₁^TV}P_{y₂W}‖ for conformal matrices. ∎

**Proposition 8.** *Let η,κ ∈ (0,1), ε̂ ∈ (0,¼], 0<ω ≤ κε̂/256. There are k ∈ N and ε₅,ε₆,β′ ∈ (0,1), depending only on d,η,κ,ε̂,ω, such that for every C₀ and all M ≥ M₀(C₀) the following holds. Let X₁,…,X_k satisfy (2.2), and let ν₀,P₀ satisfy (2.3). Put*

 𝒱(ν₀)={V ∈ Gr(p₁,d): ν₀((ξ+V)^{(ϱ^{1−ε̂})}) ≥ M^{-ω} for some ξ}, 𝒲(P₀)={W ∈ Gr(p₂,d): P₀((ξ+W)^{(ϱ^{1−ε̂})}) ≥ M^{-ω} for some ξ},
 π=sup{P(‖P_VX₁⋯X_kP_W‖ ≤ ϱ^{1−ε̂}): V ∈ 𝒱(ν₀), W ∈ 𝒲(P₀)} (sup∅=0).

*Then 𝒥(ν₀;X₁,…,X_k;P₀) ≤ M^{-ε₆}+(M^{4ω}π)^{β′}.*

*Proof.* The proof of [D3, Proposition 12] holds with the following replacements: Propositions 7, 10, 11 there by (2.1) and Propositions 6, 7 here; "affine line" and Gr(1,3) for ν by "affine p₁-plane" and Gr(p₁,d); "affine plane" and Gr(2,3) for P by "affine p₂-plane" and Gr(p₂,d); a₀=ε̂/20 by a₀=ε̂/(4(d+2)); "for p=1,2" in the choice of the constants by "for l=p₁ and l=p₂" (so k₁ is the larger and ε₅^{(1)} the smaller one of the constants of (2.1)(a) with ε=a₀); in Step 1 the letter p there means p₁, in Step 2 it means p₂; Gr(p,3) becomes Gr(p₁,d) or Gr(p₂,d). We go through the places where dimensions enter.
- *Step 0.* The sets D_i are neighbourhoods of affine p₁-planes, the sets D′\_{i′} of affine p₂-planes; the rests R,R′ are treated by the first and by the second alternative of Proposition 6. The convolutions ν_i∗ν̌_i, P_{i′}∗P̌_{i′} are supported near *linear* subspaces V_i ∈ Gr(p₁,d), W_{i′} ∈ Gr(p₂,d).
- *Step 1.* The condition (3.9) there is: supp ν ⊂ V^{(w_j)} and ν(E^{(ρ)}) ≤ CM^{ε₈+ε₅}ρ^η for all affine (p₁−1)-planes E. It passes to the children, because a conformal matrix maps affine planes to affine planes of the same dimension and changes distances by bounded factors. By (2.1)(a) with l=p₁, ε=a₀ every vertex of level k₁ is a leaf.
- *The set ∗ in the recursion.* Let E=ξ₀+V′ be an affine p₁-plane and x a value of X with d(x^TV,V′)>ϑ_{j+1}. Let α ∈ x^TV be a unit vector for which |P_{V′^⊥}α| is maximal; this maximum is d(x^TV,V′). By the singular value decomposition |P_{V′^⊥}w| ≥ d(x^TV,V′)|⟨w,α⟩| for all w ∈ x^TV. So the v ∈ V with |P_{V′^⊥}x^T(v−v₁)| ≤ Cw_j satisfy |⟨x^T(v−v₁),α⟩| ≤ Cw_j/ϑ_{j+1}, and they lie in the Cϱ^{a/2}-neighbourhood of an affine (p₁−1)-plane. Its measure is ≤ Cϱ^{aη/4} as there.
- *Step 2* is the same with p₂ (the words "on affine lines" become "on affine (p₂−1)-planes"), and in *Step 3* Proposition 7 is used. The last estimate ‖P_{V_i}X₁⋯X_kP_{W_{i′}}‖ ≤ Cϱ^{1−3ε̂/4}+Cϑ_{k₁} ≤ ϱ^{1−ε̂} holds, as ϑ_{k₁} ≤ ϱ^{1−a₀}. ∎

**Proposition 9 (both measures in dimension p).** *Let p ≥ 1, η,κ ∈ (0,1). There are k_A ∈ N and ε₅^A,ε_A ∈ (0,1), depending only on p,η,κ, such that for every C₀ and M ≥ M₀(C₀): if X₁,…,X_{k_A} ∈ CO(p) are independent, C₀^{-1} ≤ ‖X_j‖ ≤ C₀, P(|‖X_j‖−t| ≤ ρ) ≤ M^{ε₅^A}ρ^κ, and ν,P are probability measures on B(0,C₀) ⊂ R^p with ν(E^{(ρ)}),P(E^{(ρ)}) ≤ M^{ε₅^A}ρ^η for all affine (p−1)-planes E ⊂ R^p, all t ∈ R and ρ ∈ [M^{-1},1], then 𝒥(ν;X₁,…,X_{k_A};P) ≤ M^{-ε_A}.*

*Proof.* We use (2.1)(a) in R^p with l=p and ε=1/8; here l is equal to the dimension of the space, which is allowed in [C, Proposition 4(a)]. (This case also follows from the case l=p<p+1: regard ν and P as measures on R^p×{0} ⊂ R^{p+1} and replace X_j by X_j⊕‖X_j‖ ∈ CO(p+1); the projection of an affine (p−1)-plane to R^p lies in an affine (p−1)-plane.) With the numbers k₁,ε₅ for these parameters let k_A=2k₁+1, ε₅^A=min(ε₅,κ/8)/2. As before there are j,j′ ≤ k₁ with Q(ν_j),Q(P_{j′}) ≤ ϱ^{p−1/8}. Let X=X_{j+1}⋯X_{k_A−j′}, X′ an independent copy, ρ₀=ϱ^{1/4}. If |‖X‖−‖X′‖| ≥ ρ₀, Lemma 5(i) in R^p gives |I(X−X′)| ≤ C(ϱρ₀)^{-p/2}ϱ^{p−1/8}=Cϱ^{3p/8−1/8} ≤ Cϱ^{1/4}. The opposite event has probability ≤ CM^{κ/16}ϱ^{κ/4} ≤ Cϱ^{κ/8}. So the integral for ν_j,P_{j′} is ≤ Cϱ^{κ/16}, and [D3, Lemma 8] gives the claim. ∎

(For p=1 this is [D3, Proposition 13]. For p ≥ 2 the two measures together have almost the dimension 2p in R^p; so there is no exceptional set.)

## 3. Constants, words, paths, classes

**3.1 The constants.** We choose, in this order and depending *only on d and β*:

- κ₁ ∈ (0,1), the exponent of [C, Proposition 3] for the dimension d and δ₀=β; so κ₁=a₂β2^{-d-3} with a₂=1/(64(d+3));
- k_A,ε₅^A,ε_A from Proposition 9 for η=β/3, κ=κ₁;
- ε′=min(ε_A,ε₅^A,1)/(400d), ε̂=ε′/100, c₃=ε′/8, c₅=ε′/32, ε″=6ε̂+c₃+2c₅ (so ε″<ε′/2, and c₃−4ε̂−c₅>ε′/20);
- ω₁=ε′β/(2000d(k_A+2)), ω=min(ε̂ω₁/40,κ₁ε̂/256);
- k_B,ε₅^B,ε₆^B,β′ from Proposition 8 for (p₁,p₂)=(p+1,p), η=ω₁/2, κ=κ₁, ε̂, ω;
- q ∈ N so large that b₁:=(1−ε′)(4/5)^{q−1} ≤ ½min(ε₅^B/4,ω); 𝖡={b₁,…,b_q}, b_i=(1−ε′)(4/5)^{q−i};
- a rational number κ ∈ (0,1) with κ ≤ 1/(100(k_A+k_B+2)) (from now on κ has this meaning, as in [D3]);
- N₀ ∈ N with K:=κN₀ ∈ N and 1/N₀ ≤ 10^{-3}ε′βκb₁min(ε₅^B,ω)/(d(k_B+2)).

Let T ≥ 1 be large, r=T^{-1/N₀}, ϱ=r^K=T^{-κ}, M=ϱ^{-1}. *The differences to [D3, 4.1] are:* β in the place of δ₀, factors that depend on d, and the factor 1/(k_A+2) in ω₁, which is needed for the lists in Section 6. (In [D3] the inequality ω ≤ κ₁ε̂/256 followed from the other choices; here it is part of the definition. Where a lower bound for ε̂ω₁/ω or an upper bound for ω is used, the minimum does no harm.)

**3.2 Words and paths.** The definitions and statements of [D3, 4.2, 4.3] hold for every d with the same proofs: the letters S, the functions ψ_a,w_a, words and weak words, (4.1)–(4.3), paths (y;𝐞) with n=3N₀ letters, the measure |𝒬|, the forward point X_i=p_{e_{i+1}⋯e_{i+K}}, the backward point Y_i (=q_{e_{i−K+1}⋯e_i} for i ≥ K, =(e₁⋯e_i)^{-1}(y) for i<K), (4.4), and Lemma 14. In particular

(3.1) |X_i−e_{i+1}(X_{i+1})|,|Y_{i+1}−e_{i+1}^{-1}(Y_i)| ≤ Cϱ, |X_i−Y_i|,|Y_i−p_{e_{i+1}}| ≥ c₂/2, |X_i−q_{e_i}| ≥ c₂/2 (i ≥ 1);
(3.2) *the set of the paths with Y_i ∈ A and X_i ∈ A′ has measure ≤ Cμ(A^{(Cϱ)})μ(A′^{(Cϱ)}), and the set of the paths with e_{i+1}=e and Y_i ∈ A has measure ≤ Cr^δμ(A^{(Cϱ)}).*

(Only [D3, (1.1)–(1.5)], the fact that μ(B(x,ρ)) ≤ Cρ^δ, δ>0, and packing in R^d are used: every ball of radius Cr contains ≤ C of the points p_a.)

**3.3 Heavy p-spheres; the bits.** For w ∈ (0,1) let

 H_w={L ∈ Gr(p+2,d+2): μ(L^{[w]}) ≥ w^{ω₁}}.

For a path, 0 ≤ i ≤ 2N₀, b ∈ 𝖡 and w=ϱ^b let

- π_{i,b}=1 if there is L ∈ H_w with X_i,Y_i ∈ L^{[w]}, and π_{i,b}=0 otherwise (the time i is *pure*, or *not pure*, at the scale w);
- for i<2N₀ and b ∈ {b₁,b_q}: χ_{i,b}=1 if there are L,L′ ∈ H_w with X_i,Y_i ∈ L^{[w]}, X_{i+1},Y_{i+1} ∈ L′^{[w]} and d(L,ẽ_{i+1}L′) ≥ w^{1−ε′/2}, and χ_{i,b}=0 otherwise.

The paths with given values of all bits form a *class*; there are ≤ C classes.

**Lemma 10** (= [D3, Lemma 15]). *(N1) The paths with π_{i,b_{m+1}}=1 and π_{i,b_m}=0 for some m<q have measure ≤ Cϱ^{b₁ω₁/2}. (N2) The paths with χ_{i,b}=1 have measure ≤ Cϱ^{b₁ε′β/8} (b ∈ {b₁,b_q}, i<2N₀).*

*Proof.* The proof is that of [D3, Lemma 15] with Lemma 2 and (1.1) in the place of Lemmas 3 and 1(a) there. We repeat the exponents.
(N1) Let w=ϱ^{b_{m+1}}, so ϱ^{b_m}=w^{4/5}; s=w^{9/10}, 𝓛 a maximal subset of H_w with mutual distances ≥ s. As C₂(w/s)^β=C₂w^{β/10} ≤ w^{2ω₁}/16, Lemma 2(b) gives #𝓛 ≤ 2w^{-ω₁}. If π_{i,b_{m+1}}=1, there is L ∈ 𝓛 with X_i,Y_i ∈ L^{[Cs]}; if also π_{i,b_m}=0, then L ∉ H_{w^{4/5}}, so μ(L^{[w^{4/5}]})<w^{4ω₁/5}. By (3.2) the measure is ≤ C#𝓛·w^{8ω₁/5} ≤ Cw^{3ω₁/5}, and w=ϱ^{b_{m+1}} ≤ ϱ^{b₁}, so this is ≤ Cϱ^{b₁ω₁/2}.
(N2) Let w=ϱ^b, s=w^{1−ε′/4}, 𝓛 a maximal subset of H_w with mutual distances ≥ s. Now C₂(w/s)^β=C₂w^{ε′β/4} ≤ w^{2ω₁}/16, so

(3.3) #𝓛 ≤ 2w^{-ω₁}.

By the choice of N₀, r^{-2}=ϱ^{-2/(κN₀)} ≤ w^{-ε′/16}. If χ_{i,b}=1 with L,L′, let L₀,L₀′ ∈ 𝓛, d(L,L₀),d(L′,L₀′) ≤ s, e=e_{i+1}. As ‖ẽ‖‖ẽ^{-1}‖ ≤ Cr^{-2}, d(L₀,ẽL₀′) ≥ w^{1−ε′/2}−Cr^{-2}s ≥ ½w^{1−ε′/2}. As in [D3], 𝐯(Y_i) has distance ≤ Cs from L₀ and ≤ Cr^{-2}s from ẽL₀′. By [D3, (1.7)(ii)] Y_i ∈ S₁^{[ϵ]} with ϵ=Cr^{-2}s/w^{1−ε′/2} ≤ Cw^{3ε′/16} and a space S₁ of dimension p+1 that depends only on e,L₀,L₀′. By (3.2) and (1.1) the measure is ≤ Σ_{L₀,L₀′}Σ_eCr^δϵ^β ≤ Cw^{-2ω₁+3ε′β/16} ≤ Cw^{ε′β/8}, since #S ≤ Cr^{-δ}. ∎

A class is called *negligible* if it has a bit χ_{i,b}=1, or bits π_{i,b_{m+1}}=1, π_{i,b_m}=0. If a class is not negligible and π_{i,b₁}=0, then π_{i,b}=0 for all b ∈ 𝖡.

**3.4 Bilinear forms.** [D3, 4.5] does not depend on d. So every class has the form 𝒬={(y;l,𝐦,R): (y,l,𝐦) ∈ 𝒬^-, (𝐦,R) ∈ 𝒬^+}, where l,𝐦,R are the parts of the word with the letters i ≤ i₁, i₁<i ≤ i₂, i>i₂; and with the sets Y(𝐦),X(𝐦) of [D3, 4.5] we put

(3.4) 𝒮(𝒬;i₁,i₂)=sup Σ_𝐦r^{(i₂−i₁)δ}|∫∫α_𝐦(y′)β_𝐦(x)e^{2iTλ_𝐦⟨J(y′−p_𝐦),O_𝐦J(x−q_𝐦)⟩}dμ(y′)dμ(x)|,

the supremum over all Borel functions with |α_𝐦| ≤ 1_{Y(𝐦)}, |β_𝐦| ≤ 1_{X(𝐦)}; 𝐦 runs through all words of length i₂−i₁ ≥ 2K+2. As there, 𝒮(𝒬;i₁,i₂) ≤ C|𝒬|.

**Proposition 11 (main estimate).** *There is ε\*>0, depending only on d and β, such that for every class 𝒬 and all T ≥ T₀(Γ,β) there are 0 ≤ i₁ ≤ N₀+K, i₁<i₂ ≤ 2N₀−1, i₂−i₁ ≥ N₀−2K, with 𝒮(𝒬;i₁,i₂) ≤ T^{-ε\*}.*

*Proof, up to Propositions 14 and 15 below.* The distinction of cases is that of [D3, Proposition 16]. If 𝒬 is negligible, take i₁=0, i₂=N₀ and use 𝒮 ≤ C|𝒬| and Lemma 10. Let 𝒬 be not negligible.
*Case 1: π_{i,b₁}=1 for all 0 ≤ i ≤ N₀.* Take (i₁,i₂)=(0,N₀−⌈2b₁K⌉) and use Proposition 15 with w=ϱ^{b₁}.
*Case 2: otherwise.* Let u ∈ [0,N₀] be the smallest number with π_{u,b₁}=0, so π_{u,b}=0 for all b ∈ 𝖡; v=u+N₀−K. *Case 2a: π_{j,b_q}=0 for some j ∈ [u+K,v].* Take (i₁,i₂)=(u,v) and use Proposition 14. *Case 2b: π_{j,b_q}=1 for all j ∈ [u+K,v].* Take (i₁,i₂)=(u+K,v) and use Proposition 15 with w=ϱ^{b_q}=ϱ^{1−ε′}. ∎

## 4. Heavy (p+1)-planes and heavy p-spheres that are compatible

This section corresponds to [D3, §5]. Let m=N₀−K, let 𝐦=(e₁,…,e_m) be a *weak word* and 𝐤=(e₁,…,e_K).

**4.1 The left side.** For a weak word 𝐤 of length K let

 Y(𝐤)={y′ ∈ Λ: |y′−p_𝐤| ≥ c₂/3, and y′ ∉ L^{[w/2]} for all w=ϱ^b, b ∈ 𝖡, and all L ∈ H_w with p_𝐤 ∈ L^{[w]}}.

**Lemma 12.** *For every affine p-plane E ⊂ R^d and ρ ∈ [ϱ,1]: μ{y′ ∈ Y(𝐤): J(y′−p_𝐤) ∈ E^{(ρ)}} ≤ CM^{b₁}ρ^{ω₁/2}.*

*Proof.* By Lemma 1 (with l=p, q=p_𝐤) there is L ∈ Gr(p+2,d+2) with 𝐯(p_𝐤) ∈ L such that the set lies in L^{[C₄ρ]}. The rest is the proof of [D3, Lemma 17]: if 2C₄ρ>ϱ^{b₁}, the claim is trivial. Otherwise let i be the largest index with ϱ^{b_i} ≥ 2C₄ρ and w=ϱ^{b_i}. If the set is not empty, then L ∉ H_w by the definition of Y(𝐤), so its mass is ≤ μ(L^{[w]})<w^{ω₁}, and w^{ω₁} ≤ Cρ^{ω₁/2}, because w<(2C₄ρ)^{4/5} for i<q and w=ϱ^{1−ε′} ≤ ρ^{1−ε′} for i=q. ∎

Let 𝔑(𝐤) ⊂ Gr(p,d) be a maximal set of subspaces N̂ with mutual distances ≥ ϱ^{1−2ε̂} such that

(4.1) μ{y′ ∈ Y(𝐤): J(y′−p_𝐤) ∈ (ξ+N̂^⊥)^{(2ϱ^{1−ε̂})}} ≥ M^{-2ω} for some ξ ∈ R^d,

and let 𝔏 ⊂ Gr(p+2,d+2) be a maximal set with mutual distances ≥ ϱ^{1−3ε̂} such that μ(L^{[ϱ^{1−2ε̂}]}) ≥ M^{-2ω} for L ∈ 𝔏. (Note dim N̂^⊥=p+1.) *Then*

(4.2) #𝔑(𝐤) ≤ 2M^{2ω}, #𝔏 ≤ 2M^{2ω}.

For 𝔏 this is Lemma 2(b), as ϱ^{ε̂β} is much smaller than M^{-4ω}. For 𝔑(𝐤) let N̂,N̂′ be two elements, W=N̂^⊥, W′=N̂′^⊥, s₀=d(W,W′) ≥ ϱ^{1−2ε̂}, and let z,z₁ be in both slabs (ξ+W)^{(2ϱ^{1−ε̂})},(ξ′+W′)^{(2ϱ^{1−ε̂})}. Then v=P_W(z−z₁) satisfies |P_{W′^⊥}v| ≤ Cϱ^{1−ε̂}. If α ∈ W is a unit vector with |P_{W′^⊥}α|=s₀ (maximal), then |P_{W′^⊥}v| ≥ s₀|⟨v,α⟩|. So z−z₁ is within Cϱ^{ε̂} of the p-dimensional space W∩α^⊥, and the intersection of the slabs lies in E^{(Cϱ^{ε̂})} for an affine p-plane E. By Lemma 12 the corresponding set of y′ has mass ≤ CM^{b₁}ϱ^{ε̂ω₁/2} ≤ CM^{b₁−20ω} ≤ M^{-4ω}/16. Now argue as in the proof of Lemma 2(b).

**4.2 The set 𝓞.** Let 𝐦 be a weak word of length m, N̂ ∈ 𝔑(𝐤), and x ∈ Λ with |x−q_𝐦| ≥ c₂/4. For K ≤ i ≤ m let l_i=e₁⋯e_i, R_i=e_{i+1}⋯e_m (R_m=1), and

(4.3) y_i=q_{l_i}, x_i=R_i(x), N_i=O_{l_i}^{-1}N̂ ∈ Gr(p,d), L_i=F(y_i,N_i)+R𝐯(x_i) ∈ Gr(p+2,d+2).

By [D3, (4.2)] |x_i−y_i| ≥ c₂/5, |x_i−p_{e_{i+1}}|,|y_{i+1}−q_{e_{i+1}}| ≤ Cr and |x_{i+1}−q_{e_{i+1}}|,|y_i−p_{e_{i+1}}| ≥ c₂/5 for large T.

(4.4) *Let e=e_{i+1}, K ≤ i<m. Then ẽL_{i+1}=L_i. More generally, if 𝐯(y_{i+1}) ∈ L ∈ Gr(p+2,d+2) and dir(L,y_{i+1}) is defined, then 𝐯(y_i) ∈ ẽL and d(dir(ẽL,y_i),N_i)=d(dir(L,y_{i+1}),N_{i+1}).*

Indeed y_{i+1}=e^{-1}(y_i), x_i=e(x_{i+1}), and by Lemma 3(a) dir(ẽL,y_i)=O_eR_{y_{i+1}−q_e}dir(L,y_{i+1}). By [D3, (1.2)] y_i−p_e is a multiple of O_e(y_{i+1}−q_e), so O_eR_{y_{i+1}−q_e}=R_{y_i−p_e}O_e. By [D3, (1.5)] O_{l_{i+1}}=O_{l_i}R_{p_e−y_i}O_e, so N_{i+1}=O_e^{-1}R_{p_e−y_i}N_i and O_eR_{y_{i+1}−q_e}N_{i+1}=N_i. This proves the second claim. The first one follows, since L_i is determined by 𝐯(y_i),N_i and 𝐯(x_i).

Let 𝓞 be the set of all (𝐦,N̂,L,x), where 𝐦 is a weak word of length m, N̂ ∈ 𝔑(𝐤), L ∈ 𝔏, x ∈ Λ, |x−q_𝐦| ≥ c₂/4, and

(4.5) d(L_m,L) ≤ ϱ^{1−4ε̂}.

For 𝓞′ ⊂ 𝓞 let |𝓞′|=r^{mδ}Σ_{𝐦,N̂,L}μ{x: (𝐦,N̂,L,x) ∈ 𝓞′}.

**Proposition 13.** *There is a set 𝓞_exc ⊂ 𝓞 with |𝓞_exc| ≤ CM^{-ω₁/5} such that for every (𝐦,N̂,L,x) ∈ 𝓞∖𝓞_exc and every i with K ≤ i ≤ m there is L′ ∈ Gr(p+2,d+2) with*

 μ(L′^{[ϱ^{1−ε″}]}) ≥ ϱ^{ω₁/2} and x_i,y_i ∈ L′^{[ϱ^{1−ε″}]}.

*Proof.* Let h₂=ϱ^{ω₁/2}. Fix i, K ≤ i<m. We split o=(𝐦,N̂,L,x) ∈ 𝓞 into l̂=(l_i,N̂) and R̂=(R_i,L,x), where l_i,R_i are considered as weak words. Let 𝗆₁ be the measure that gives the mass r^{iδ} to each l̂, and let 𝗆₂=r^{(m−i)δ}Σ_{R,L}μ(dx) on the set of the R̂ with |x−q_{R_i}| ≥ c₂/5. (Every o ∈ 𝓞 satisfies this for large T, since |x−q_𝐦| ≥ c₂/4 and |q_𝐦−q_{R_i}| ≤ Cr^{m−i} ≤ Cr by [D3, (4.2)].) By (4.2) both have total masses ≤ CM^{2ω}, and |𝓞′|=(𝗆₁⊗𝗆₂)(𝓞′). By [D3, Lemma 2 and (4.3)]

(4.6) 𝗆₂{R̂: x_i ∈ A} ≤ CM^{2ω}μ(A) *for all Borel sets A.*

*Types.* We say that o has *tangent type* at i if there is L′ ∈ Gr(p+2,d+2) with 𝐯(y_i) ∈ L′, μ(L′^{[ϱ^{1−ε″}]}) ≥ h₂ and x_i ∈ L′^{[ϱ^{1−ε″}]}. We say that o has *normal type* at i if there is Σ ∈ Gr(p+3,d+2) with F(y_i,N_i^⊥) ⊂ Σ, μ(Σ^{[ϱ^{1−ε″}]}) ≥ h₂ and x_i ∈ Σ^{[ϱ^{1−ε″}]}. (dim F(y_i,N_i^⊥)=d−p+1=p+2.) Let 𝓞_i^0 be the set of all o ∈ 𝓞 that have neither type at i. (For fixed 𝐦,N̂,L these conditions define Borel sets of points x, since L′↦μ(L′^{[w]}) is upper semicontinuous on a compact set; the same holds for all sets below.)

**Step 1: |𝓞_i^0| ≤ CM^{-ω₁/5}.** Let l̂=(l,N̂) and l̂′=(l′,N̂′) belong to the same R̂=(R,L,x), that is, (l̂,R̂),(l̂′,R̂) ∈ 𝓞. We write y,N and y′,N′ for the points y_i and the spaces N_i of l̂ and l̂′. The point x_i=R(x) is the same for both. The spaces L_m for l̂ and l̂′ both contain 𝐯(x), and by (4.5) their distance is ≤ 2ϱ^{1−4ε̂}. By Lemma 3(b) their directions at x differ by ≤ Cϱ^{1−4ε̂}. By (4.4) and Lemma 3(a) the directions of the spaces L_i at x_i are obtained from them by one and the same orthogonal matrix O_RR_{x−q_R}, and they are R_{x_i−y}N and R_{x_i−y′}N′. Hence

(4.7) d(R_{x_i−y}N,R_{x_i−y′}N′) ≤ Cϱ^{1−4ε̂}.

Suppose that |y−y′| ≥ ϱ^{c₅}. Let z=J(x_i−y), z₂=J(y′−y), ê=(z−z₂)/|z−z₂|, N₂=R_{y′−y}N′ ∈ Gr(p,d); so |z|,|z|^{-1} ≤ C, |z₂| ≤ ϱ^{-c₅}, |z−z₂| ≤ Cϱ^{-c₅}. By [D3, (1.6)(iv)] R_{x_i−y′}R_{x_i−y}=R_{y′−y}R_ê. So (4.7) gives

(4.8) d(R_êN,N₂) ≤ ϵ:=Cϱ^{1−4ε̂}.

*N and N₂ depend only on l̂ and l̂′, while ê depends on x_i.* Moreover, by [D3, (1.6)(iii)], used for x_i and for y′,

(4.9) |z|²𝐯(x_i)=|z₂|²𝐯(y′)+(|z|²−|z₂|²)𝐯(y)+D_y(z−z₂).

Let g=d(N,N₂). *(a) g ≥ ϱ^{1−c₃}.* By Lemma 4(i) there is G ∈ 𝔤(N,N₂), dim G ≤ 1, with dist(ê,G) ≤ 2ϵ/g ≤ Cϱ^{c₃−4ε̂}. So z−z₂ has distance ≤ Cϱ^{c₃−4ε̂−c₅} from G, and by (4.9) x_i ∈ L_G^{[Cϱ^{c₃−4ε̂−c₅}]} with L_G=F(y,G)+R𝐯(y′), dim L_G ≤ 3 ≤ p+1. *(b) g<ϱ^{1−c₃}.* As 4ε̂<c₃, Lemma 4(ii) gives |P_{N^⊥}ê| ≤ 2ϱ^{1−c₃} or |P_Nê| ≤ 2ϱ^{1−c₃}. So z−z₂ has distance ≤ Cϱ^{1−c₃−c₅} from N or from N^⊥, and by (4.9), since ε″>c₃+c₅,

 x_i ∈ L_\*^{[ϱ^{1−ε″}]}, L_\*=F(y,N)+R𝐯(y′) ∈ Gr(p+2,d+2), or x_i ∈ Σ_\*^{[ϱ^{1−ε″}]}, Σ_\*=F(y,N^⊥)+R𝐯(y′) ∈ Gr(p+3,d+2).

The at most four spaces L_G and the spaces L_\*,Σ_\* depend only on l̂,l̂′, and 𝐯(y) ∈ L_\*, F(y,N^⊥) ⊂ Σ_\*. By (1.1) μ(L_G^{[Cϱ^{c₃−4ε̂−c₅}]}) ≤ Cϱ^{ε′β/20} ≤ h₂. If (l̂,R̂) ∈ 𝓞_i^0 and x_i ∈ L_\*^{[ϱ^{1−ε″}]}, then the mass of this set is <h₂, by the definition of the tangent type; the same holds for Σ_\*. So by (4.6), for fixed l̂,l̂′ with |y−y′| ≥ ϱ^{c₅},

 𝗆₂{R̂: (l̂,R̂),(l̂′,R̂) ∈ 𝓞_i^0} ≤ CM^{2ω}h₂.

For fixed l̂, 𝗆₁{l̂′: |y−y′|<ϱ^{c₅}} ≤ CM^{2ω}ϱ^{c₅β} by [D3, (4.3)] and (4.2), because r^i ≤ ϱ ≤ ϱ^{c₅} and β ≤ δ. By the Cauchy–Schwarz inequality

 |𝓞_i^0|² ≤ 𝗆₂(1)∫∫𝗆₂{R̂: (l̂,R̂),(l̂′,R̂) ∈ 𝓞_i^0}d𝗆₁(l̂)d𝗆₁(l̂′) ≤ CM^{8ω}(ϱ^{c₅β}+h₂).

As h₂^{1/2}=M^{-ω₁/4}, 4ω ≤ ω₁/1000 and c₅β/2=ε′β/64>ω₁/4, Step 1 is proved.

**Step 2: lists.** Let 𝔎 be a maximal set with mutual distances ≥ ϱ^{1/2} in {L ∈ Gr(p+2,d+2): μ(L^{[ϱ^{1−ε″}]}) ≥ h₂}. By Lemma 2(b) #𝔎 ≤ 2/h₂, as C₂ϱ^{(1/2−ε″)β} ≤ h₂²/16. For given l̂ let 𝔖(l̂) be a maximal set with mutual distances ≥ ϱ^{1/2} in {Σ ∈ Gr(p+3,d+2): F(y_i,N_i^⊥) ⊂ Σ, μ(Σ^{[ϱ^{1−ε″}]}) ≥ h₂}. *Then #𝔖(l̂) ≤ 2/h₂.* To see this let Σ≠Σ₁ be in 𝔖(l̂) and x′ ∈ Σ^{[ϱ^{1−ε″}]}∩Σ₁^{[ϱ^{1−ε″}]}. Both spaces contain F=F(y_i,N_i^⊥) as a subspace of codimension 1, and correspond to two lines in the orthogonal complement F^⊥, whose angle has the sine d(Σ,Σ₁) ≥ ϱ^{1/2}. So dist(𝐯(x′),F) ≤ Cϱ^{1/2−ε″}; as F ⊂ F(y_i,R^d), [D3, (1.7)(iii)] gives |x′−y_i| ≤ Cϱ^{(1/2−ε″)/2} ≤ Cϱ^{1/8}. Hence μ(Σ^{[ϱ^{1−ε″}]}∩Σ₁^{[ϱ^{1−ε″}]}) ≤ Cϱ^{β/8} ≤ h₂²/16, and we argue as in the proof of Lemma 2(b).

For subspaces A,B ⊂ R^{d+2}, dim A=p+2, with ‖P_{B^⊥}P_A‖=σ₀>0 we fix a unit vector f ∈ A with |P_{B^⊥}f|=σ₀ and put S(A,B)=A∩f^⊥, a space of dimension p+1. *If ω ∈ R^{d+2}, then*

(4.10) dist(ω,S(A,B)) ≤ (2/σ₀)(dist(ω,A)+dist(ω,B)).

(Let ω′=P_Aω. By the singular value decomposition σ₀|⟨ω′,f⟩| ≤ |P_{B^⊥}ω′| ≤ dist(ω,B)+dist(ω,A).)

We define two exceptional sets. Here C₅,c₆>0 depend only on Γ and the constants in 3.1; they are fixed in Step 3. Let 𝓞_i^1 be the set of all o ∈ 𝓞 such that, with e=e_{i+1}, there are K₁,K₂ ∈ 𝔎 with d(K₂,ẽK₁) ≥ ϱ^{1/4}, dist(𝐯(x_i),K₂) ≤ C₅ϱ^{1/2}, dist(𝐯(x_i),ẽK₁) ≤ C₅r^{-2}ϱ^{1/2}. Let 𝓞_i^2 be the set of all o ∈ 𝓞 such that there are K₁ ∈ 𝔎, Σ₀ ∈ 𝔖(l̂) with ‖P_{Σ₀^⊥}P_{ẽK₁}‖ ≥ c₆, dist(𝐯(x_i),Σ₀) ≤ C₅ϱ^{1/2}, dist(𝐯(x_i),ẽK₁) ≤ C₅r^{-2}ϱ^{1/2}. In both cases x_i ∈ S₁^{[ϵ₁]} with ϵ₁=Cr^{-2}ϱ^{1/4} and a space S₁ of dimension p+1 that is determined by e,l̂ and two elements of lists with ≤ 2/h₂ elements: for 𝓞_i^1 by [D3, (1.7)(ii)], for 𝓞_i^2 by (4.10) with S₁=S(ẽK₁,Σ₀). By (4.6) and (1.1), summing over e ∈ S, #S ≤ Cr^{-δ} ≤ Cr^{-d},

 |𝓞_i^1|+|𝓞_i^2| ≤ CM^{4ω}h₂^{-2}r^{-d}(r^{-2}ϱ^{1/4})^β ≤ CM^{4ω+ω₁+(d+2)/K−β/4} ≤ CM^{-ω₁/5},

because (d+2)/K ≤ β/100 by the choice of N₀.

**Step 3: backward induction.** Let 𝓞_exc be the union of 𝓞_i^0,𝓞_i^1,𝓞_i^2 for K ≤ i<m. For o ∈ 𝓞∖𝓞_exc we prove for i=m,m−1,…,K the assertion

(G_i) *there is L_i′ ∈ Gr(p+2,d+2) with 𝐯(y_i) ∈ L_i′, μ(L_i′^{[ϱ^{1−ε″}]}) ≥ h₂, x_i ∈ L_i′^{[ϱ^{1−ε″}]} and d(dir(L_i′,y_i),N_i) ≤ (m−i)ϱ^{1/5}.*

(The direction is defined, because |x_i−y_i| ≥ c₂/5.) This proves the proposition.

*i=m.* Take L_m′=L_m. By (4.5) L^{[ϱ^{1−2ε̂}]} ⊂ L_m^{[ϱ^{1−ε″}]}, so the mass is ≥ M^{-2ω} ≥ h₂; the other properties are clear, dir(L_m,y_m)=N_m.

*From i+1 to i.* Let e=e_{i+1}, L⁰=ẽL_{i+1}′, and K₁ ∈ 𝔎, d(K₁,L_{i+1}′) ≤ ϱ^{1/2}. By (4.4) 𝐯(y_i) ∈ L⁰ and

(4.11) d(dir(L⁰,y_i),N_i) ≤ (m−i−1)ϱ^{1/5}.

As ‖ẽ‖‖ẽ^{-1}‖ ≤ Cr^{-2}, d(L⁰,ẽK₁) ≤ Cr^{-2}ϱ^{1/2}; and dist(𝐯(x_i),L⁰) ≤ Cϱ^{1−ε″}, since 𝐯(x_i)=|e′(x_{i+1})|ẽ𝐯(x_{i+1}), |e′(x_{i+1})| ≤ Cr, ‖ẽ‖ ≤ C/r. As o ∉ 𝓞_i^0, o has tangent type or normal type at i.

*Tangent type.* Let L″ be the space in the definition and K₂ ∈ 𝔎, d(K₂,L″) ≤ ϱ^{1/2}. Then dist(𝐯(x_i),K₂) ≤ Cϱ^{1/2} and dist(𝐯(x_i),ẽK₁) ≤ Cr^{-2}ϱ^{1/2}. As o ∉ 𝓞_i^1, d(K₂,ẽK₁)<ϱ^{1/4}. So d(L″,L⁰) ≤ 2ϱ^{1/4}. Both spaces contain 𝐯(y_i) and a vector near 𝐯(x_i), so Lemma 3(b) gives d(dir(L″,y_i),dir(L⁰,y_i)) ≤ Cϱ^{1/4} ≤ ϱ^{1/5}. With (4.11) (G_i) holds for L_i′=L″.

*Normal type is impossible.* Let Σ be the space in the definition and Σ₀ ∈ 𝔖(l̂), d(Σ,Σ₀) ≤ ϱ^{1/2}; so dist(𝐯(x_i),Σ₀) ≤ Cϱ^{1/2}. *First, dist(D_{y_i}u,Σ₀) ≥ c for all unit vectors u ∈ N_i.* With z=J(x_i−y_i), |z|²𝐯(x_i)=|z|²𝐯(y_i)+D_{y_i}z+𝐨, and F(y_i,N_i^⊥) ⊂ Σ₀. So the vector 𝐠=D_{y_i}P_{N_i}z+𝐨 has distance ≤ Cϱ^{1/2} from Σ₀. The vectors 𝐯(y_i),D_{y_i}h_ν ((h_ν) an orthonormal basis of R^d which consists of bases of N_i and N_i^⊥) and 𝐨 are a basis of R^{d+2} with bounded condition number. Hence Σ₂:=F(y_i,N_i^⊥)+R𝐠 has dimension p+3, d(Σ₂,Σ₀) ≤ Cϱ^{1/2}, and dist(D_{y_i}u,Σ₂) ≥ c: a vector D_{y_i}u−t𝐠 has the coefficient −t at 𝐨 and the part u−tP_{N_i}z in N_i, and these two cannot both be small. *Second,* L⁰ contains D_{y_i}dir(L⁰,y_i). So by (4.11) and d(L⁰,ẽK₁) ≤ Cr^{-2}ϱ^{1/2} there is a bounded vector f ∈ ẽK₁ with dist(f,Σ₀) ≥ c/2, that is, ‖P_{Σ₀^⊥}P_{ẽK₁}‖ ≥ c₆ for a suitable c₆. So o ∈ 𝓞_i^2, if C₅ was chosen large enough. This is a contradiction. ∎

*Remark.* For p=1 the spaces L_G in Step 1(a) are circles, and they may be heavy; therefore [D3] needs there a finer distinction and a normal type with a low precision. For p ≥ 2 this difficulty disappears, and both types have the same precision.

## 5. The estimate when some time is not pure

**Proposition 14** (= [D3, Proposition 19]). *Let 𝒬 be a class, 0 ≤ u ≤ N₀, v=u+N₀−K, such that π_{u,b}=0 for all b ∈ 𝖡 and π_{j,b_q}=0 for some j with u+K ≤ j ≤ v. Then 𝒮(𝒬;u,v) ≤ M^{-c} for T ≥ T₀(Γ,β), where c>0 depends only on d and β.*

*Proof.* Let k=k_B, m=N₀−K, τ=M^{-6}=r^{6K}, w=ϱ^{1−ε′}. The parts 6.1–6.4 of [D3] do not depend on the dimension. We recall what is needed.

**5.1 Splitting, sets, linearisation** ([D3, 6.1–6.4]). The words are written as 𝐦=a₀b₁a₁b₂⋯b_ka_k, where all parts have length 6K, except a_k in the case (α) or a₀ in the case (β). (α) j ≥ u+12kK+K: then a_k consists of the letters e_i with u+12kK<i ≤ v. (β) j<u+12kK+K: then a₀ consists of the letters e_i with u<i ≤ v−12kK. As κ ≤ 1/(100(k+2)), all parts have length ≥ 6K, and j+K ≤ v−12kK in the case (β). In these cases all letters e_i with j−K<i ≤ min(j+K,v) belong to a_k, or to a₀. For A=(a₀,…,a_k) let 𝓑_h be the set of the words b of length 6K with |p_b−q_{a_{h−1}}|,|q_b−p_{a_h}| ≥ c₂/2; 𝖤 and P are the average over ∏𝓑_h. Then Σ_Ar^{|A|δ} ≤ C, and

(5.1) Σ_𝐦r^{mδ}G(𝐦) ≤ CΣ_Ar^{|A|δ}𝖤G(a₀b₁⋯b_ka_k) *for G ≥ 0.*

Let 𝐤 be the word of the first K letters of a₀, Y_A=Y(𝐤), and let X_A ⊂ {x ∈ Λ: |x−q_{a_k}| ≥ c₂/3} be defined as in [D3, 6.2], with p-spheres in the place of circles: in the case (α), X_A is the set of these x such that no L′ ∈ H_w satisfies x_j,Y_j ∈ L′^{[w/2]}, where x_j=e_{j+1}⋯e_v(x); in the case (β), X_A is the set of all these x if no L′ ∈ H_w satisfies X_j,Y_j ∈ L′^{[w]}, and X_A=∅ otherwise. As there, Y(𝐦) ⊂ Y_A and X(𝐦) ⊂ X_A for every word 𝐦 for which Y(𝐦) and X(𝐦) are not empty. With

(5.2) X_h=O_{a_{h−1}}Z(b_h;q_{a_{h−1}},p_{a_h}) ∈ CO(d), Z(b;y,x)=τ^{-1}λ_b|p_b−y|^{-2}|q_b−x|^{-2}R_{p_b−y}O_bR_{q_b−x}, σ_A=τ^kλ_{a₀}⋯λ_{a_k},

we have C^{-1} ≤ ‖X_h‖ ≤ C, for fixed A the matrices X₁,…,X_k are independent, t_A=2Tσ_A/M ∈ [C^{-1},C] and

(5.3) λ_𝐦O_𝐦=σ_A(X₁⋯X_kO_{a_k}+O(τ)), |p_𝐦−p_{a₀}|,|q_𝐦−q_{a_k}| ≤ Cτ.

Let ξ=J(y′−p_{a₀}) for y′ ∈ Y_A and 𝗎=t_AO_{a_k}J(x−q_{a_k}) for x ∈ X_A, let P_A be the law of ξ under μ|\_{Y_A}/μ(Y_A), ν_A the law of 𝗎 under μ|_{X_A}/μ(X_A), P_A⁰=P_A∗P̌_A, ν_A⁰=ν_A∗ν̌_A and 𝒥_A=𝒥(P_A⁰;X₁,…,X_k;ν_A⁰). Two applications of the Cauchy–Schwarz inequality, where the resulting integrals are ≥ 0 so that the average can be extended to all (b_h) ∈ ∏𝓑_h, give as in [D3, (6.5)]

(5.4) 𝒮(𝒬;u,v) ≤ CMτ+CΣ_Ar^{|A|δ}μ(Y_A)μ(X_A)𝒥_A^{1/4}.

**5.2 The multilinear estimate.** Let ε_g=¼min(ε₅^B,ω). The A with μ(Y_A)<M^{-ε_g} or μ(X_A)<M^{-ε_g} contribute ≤ CM^{-ε_g}. Let A be one of the others (*thick*). We use Proposition 8 for (p₁,p₂)=(p+1,p), ν₀=P_A⁰, P₀=ν_A⁰, η=ω₁/2, κ=κ₁.
- *(2.2):* by [C, Proposition 3] with c₁=c₂/2 and δ₀=β, the lower bound #𝓑_h ≥ cτ^{-δ}, and [D3, (4.3)], P(|‖X_h‖−t| ≤ ρ) ≤ Cρ^{κ₁} for all t and M^{-1}=τ^{1/6} ≤ ρ ≤ 1.
- *(2.3) for P_A⁰:* as |p_{a₀}−p_𝐤| ≤ Cϱ, Lemma 12 gives P_A⁰(E^{(ρ)}) ≤ CM^{ε_g+b₁}ρ^{ω₁/2} for all affine p-planes E, and ε_g+b₁<ε₅^B. Here p=p₁−1.
- *(2.3) for ν_A⁰:* by Lemma 1, with l=p−1 and q=q_{a_k}, ν_A⁰(E^{(ρ)}) ≤ CM^{ε_g}ρ^β for all affine (p−1)-planes E, and β ≥ ω₁/2. Here p−1=p₂−1.

So

(5.5) 𝒥_A ≤ M^{-ε₆^B}+(M^{4ω}π_A)^{β′}, π_A=sup P(‖P_WX₁⋯X_kP_V‖ ≤ ϱ^{1−ε̂}),

the supremum over all W ∈ Gr(p+1,d) and V ∈ Gr(p,d) for which there are ξ₀,ζ₀ ∈ R^d with P_A⁰((ξ₀+W)^{(ϱ^{1−ε̂})}) ≥ M^{-ω} and ν_A⁰((ζ₀+V)^{(ϱ^{1−ε̂})}) ≥ M^{-ω}.

**5.3 Use of Proposition 13.** *We show*

(5.6) Σ_{A thick}r^{|A|δ}π_A ≤ CM^{2ω−ω₁/5}.

Let A be thick and π_A>0. Choose V,W as above with P(‖P_WX₁⋯X_kP_V‖ ≤ ϱ^{1−ε̂}) ≥ π_A/2, and put N=W^⊥ ∈ Gr(p,d). As P_A⁰ and ν_A⁰ are convolutions, we may assume (after a change of ξ₀,ζ₀) that P_A((ξ₀+W)^{(ϱ^{1−ε̂})}) ≥ M^{-ω} and ν_A((ζ₀+V)^{(ϱ^{1−ε̂})}) ≥ M^{-ω}.

*The plane.* As ε_g ≤ ω and |p_{a₀}−p_𝐤| ≤ Cϱ, the space N satisfies (4.1). So there is N̂ ∈ 𝔑(𝐤) with d(N,N̂) ≤ ϱ^{1−2ε̂}.

*The p-sphere.* Let X_A′={x ∈ X_A: 𝗎 ∈ (ζ₀+V)^{(ϱ^{1−ε̂})}}, so μ(X_A′) ≥ M^{-2ω}. With q=q_{a_k} and U=O_{a_k}^{-1}V ∈ Gr(p,d) the vectors J(x−q), x ∈ X_A′, are within Cϱ^{1−ε̂} of an affine plane z₀+U. By Lemma 1 (and its proof) X_A′ ⊂ L_A^{[Cϱ^{1−ε̂}]} with L_A=F(q,U)+R(D_qz₀+𝐨) ∈ Gr(p+2,d+2). So μ(L_A^{[ϱ^{1−2ε̂}]}) ≥ M^{-2ω}, and there is L ∈ 𝔏 with d(L,L_A) ≤ ϱ^{1−3ε̂}. For x ∈ X_A′ the space L_A contains F(q,U), and 𝐯(x) has distance ≤ Cϱ^{1−ε̂} from L_A and ≥ c from F(q,U); so d(L_A,F(q,U)+R𝐯(x)) ≤ Cϱ^{1−ε̂}.

*The event.* Suppose that ‖P_WX₁⋯X_kP_V‖ ≤ ϱ^{1−ε̂}, and let 𝐦=a₀b₁⋯b_ka_k. For unit vectors u ∈ U the vector P_WX₁⋯X_kO_{a_k}u has length ≤ ϱ^{1−ε̂}. So by (5.3) O_𝐦U ⊂^{Cϱ^{1−ε̂}} W^⊥=N, and since dim U=dim N, d(O_𝐦U,N) ≤ Cϱ^{1−ε̂}. In the notation of (4.3) (with 𝐦 for the weak word (e₁,…,e_m) there) d(N_m,U)=d(O_𝐦^{-1}N̂,U) ≤ Cϱ^{1−2ε̂} and y_m=q_𝐦=q+O(τ). So for x ∈ X_A′ the space L_m=F(y_m,N_m)+R𝐯(x) has distance ≤ Cϱ^{1−2ε̂} from F(q,U)+R𝐯(x) by Lemma 3(e), and d(L_m,L) ≤ ϱ^{1−4ε̂}. *Hence (𝐦,N̂,L,x) ∈ 𝓞.* (|x−q_𝐦| ≥ c₂/3−Cτ ≥ c₂/4.)

Let 𝓞^♯ be the set of all these elements, for all thick A with π_A>0, all (b_h) in the event and all x ∈ X_A′. As N̂ and L depend only on A, and 𝐦 determines A and the b_h, |𝓞^♯| ≥ cΣ_{A thick}r^{|A|δ}(π_A/2)M^{-2ω}. *But 𝓞^♯ ⊂ 𝓞_exc.* For suppose that (𝐦,N̂,L,x) ∈ 𝓞^♯∖𝓞_exc. By Proposition 13, for the time j, that is, for i=j−u ∈ [K,m] in the numbering there, there is L′ ∈ Gr(p+2,d+2) with μ(L′^{[ϱ^{1−ε″}]}) ≥ ϱ^{ω₁/2} and x_j,y_j ∈ L′^{[ϱ^{1−ε″}]}, where y_j=q_{e_{u+1}⋯e_j}. As ε″<ε′/2, w=ϱ^{1−ε′} and w^{ω₁} ≤ ϱ^{ω₁/2}, we have L′ ∈ H_w. By [D3, (4.2)] |y_j−Y_j| ≤ Cϱ, because j−u ≥ K, and in the case (β) |x_j−X_j| ≤ Cϱ. So x_j,Y_j ∈ L′^{[w/2]}, and in the case (β) X_j,Y_j ∈ L′^{[w]}. This contradicts x ∈ X_A. So |𝓞^♯| ≤ CM^{-ω₁/5}, and (5.6) follows.

**5.4 Conclusion.** By (5.4), (5.5), (5.6) and Hölder's inequality (with Σ_Ar^{|A|δ} ≤ C)

 𝒮(𝒬;u,v) ≤ C(M^{-5}+M^{-ε_g}+M^{-ε₆^B/4}+(M^{6ω−ω₁/5})^{β′/4}),

and 6ω ≤ 6ε̂ω₁/40<ω₁/10. ∎

## 6. The estimate for blocks of pure times

This section corresponds to [D3, §7]. There the directions of circles are lines, and a product of matrices, restricted to lines, is a product of numbers. Here the directions are p-dimensional spaces, and we have to control them at all times between the random blocks.

**Proposition 15.** *Let 𝒬 be a class that is not negligible, b ∈ {b₁,b_q}, w=ϱ^b, 0 ≤ i₁<i₂ ≤ 2N₀−1, and suppose that π_{i,b}=1 for all i₁ ≤ i ≤ i₂. Let K′=N₀−(i₂−i₁), 𝖬=r^{-K′}, and suppose that 1 ≤ K′ ≤ 2K and*

(6.1) 1 ≤ w²𝖬 ≤ 𝖬^{ε′}.

*Then 𝒮(𝒬;i₁,i₂) ≤ 𝖬^{-ε′/4} for T ≥ T₀(Γ,β).*

*The two applications.* In Case 1 of Proposition 11, K′=⌈2b₁K⌉ and w=ϱ^{b₁}, so w²𝖬 ∈ [1,r^{-1}], and r^{-1} ≤ 𝖬^{ε′}, because K′ε′ ≥ 2b₁κN₀ε′ ≥ 1. In Case 2b, K′=2K, 𝖬=ϱ^{-2}, w=ϱ^{1−ε′}, so w²𝖬=𝖬^{ε′}. In both cases 𝖬 ≥ T^{2κb₁}. Hence Propositions 14 and 15 complete the proof of Proposition 11.

*Proof.* Let s=w^{1−ε′/4}, w₁=w^{1−ε′/2}, so s ≤ w₁. From (6.1) and w ≤ 1

(6.2) w^{-2} ≤ 𝖬, 𝖬w₁² ≤ 𝖬^{3ε′/2}, w₁ ≤ 𝖬^{-1/3}, ϱ ≤ w, r^{-2}w ≤ w₁.

(The second one: 𝖬w^{2−ε′} ≤ 𝖬^{ε′}w^{-ε′}; the third one: w ≤ 𝖬^{-(1−ε′)/2} and (1−ε′)(1−ε′/2)/2 ≥ 1/3; the last one as in the proof of Lemma 10.) Let 𝓛 be a maximal subset of H_w with mutual distances ≥ s. By (3.3) #𝓛 ≤ 2w^{-ω₁} ≤ 2𝖬^{ω₁/2}.

**6.1 Splitting.** Let k=k_A, τ=𝖬^{-6}=r^{6K′}, so τ ≤ w^{12}. We write the words 𝐦 of length i₂−i₁=N₀−K′ as 𝐦=a₀b₁a₁⋯b_ka_k, where a₀,b₁,a₁,…,a_{k−1},b_k have length 6K′. The rest a_k has length N₀−K′−12kK′ ≥ N₀/2 ≥ 12K ≥ 6K′, because K′ ≤ 2K=2κN₀ and κ ≤ 1/(100(k+2)). For 0 ≤ h ≤ k let

 j_h=i₁+12hK′,

so j₀=i₁, b_h consists of the letters e_i with j_h−6K′<i ≤ j_h (1 ≤ h ≤ k), and a_h begins with the letter e_{j_h+1} (0 ≤ h ≤ k). We use A, |A|, 𝓑_h, 𝖤, P, (5.1) and the matrices X_h of (5.2) with this τ; σ_A=τ^kλ_{a₀}⋯λ_{a_k}. As in (5.3), with Tr^{i₂−i₁}=𝖬,

(6.3) λ_𝐦O_𝐦=σ_A(X₁⋯X_kO_{a_k}+O(τ)), |p_𝐦−p_{a₀}|,|q_𝐦−q_{a_k}| ≤ Cτ, t_A:=2Tσ_A/𝖬 ∈ [C^{-1},C].

**6.2 Transport of directions.** Consider a path (y;l,𝐦,R) of the class 𝒬. For i₁ ≤ i ≤ i₂ let L_i ∈ H_w with X_i,Y_i ∈ L_i^{[w]}; such spaces exist, *and we may choose them arbitrarily among the spaces with this property.* As 𝒬 is not negligible, χ_{i,b}=0, and so for every choice

(6.4) d(L_i,ẽ_{i+1}L_{i+1}) ≤ w₁ *for i₁ ≤ i<i₂.*

Let i₁ ≤ i<i′ ≤ i₂, i′−i ≥ 6K′, and 𝐠=e_{i+1}⋯e_{i′}. For i ≤ ι ≤ i′ let x^ι=e_{ι+1}⋯e_{i′}(X_{i′}). By (3.1) |x^ι−X_ι| ≤ Cϱ. By Lemma 3(c) there are U_ι ∈ Gr(p,d) with d(L_ι,L_ι°) ≤ Cw for L_ι°=F(x^ι,U_ι)+R𝐯(Y_ι). *Then*

(6.5) d(dir(L_i°,x^i),O_𝐠dir(L_{i′}°,Y_{i′})) ≤ Cw₁.

Indeed, let e=e_{ι+1}. The space ẽL_{ι+1}° contains 𝐯(x^ι), its direction there is O_eR_{x^{ι+1}−q_e}U_{ι+1} by Lemma 3(a), and its distance from L_ι° is ≤ Cr^{-2}w+w₁+Cw ≤ Cw₁. So by Lemma 3(b) d(U_ι,O_eR_{x^{ι+1}−q_e}U_{ι+1}) ≤ Cw₁. By [D3, (1.2)] O_eR_{x^{ι+1}−q_e} is the orthogonal part of the derivative e′(x^{ι+1}), and by the chain rule the product of these matrices for i ≤ ι<i′ is O_𝐠R_{X_{i′}−q_𝐠}. *All errors are only added,* and d(U_i,O_𝐠R_{X_{i′}−q_𝐠}U_{i′}) ≤ Cw₁. By Lemma 3(a) R_{X_{i′}−Y_{i′}}U_{i′}=dir(L_{i′}°,Y_{i′}), and |Y_{i′}−q_𝐠| ≤ C(ϱ+r^{i′−i}) ≤ Cw by [D3, (4.2), (4.4)]. This proves (6.5).

**6.3 Lists of p-spheres.** We fix A. A constant C₆ is chosen below.

*At the times j_h.* Let 0 ≤ h ≤ k and L ∈ 𝓛. We call L *admissible at h* if p_{a_h} ∈ L^{[C₆s]} and if there is a point ŷ ∈ B₀ with |ŷ−p_{a_h}| ≥ c₂/3, ŷ ∈ L^{[C₆s]}. In this case we fix such a point ŷ and, by Lemma 3(c), a space 𝖵_h(L) ∈ Gr(p,d) with d(L,F(p_{a_h},𝖵_h(L))+R𝐯(ŷ)) ≤ Cs. *At the time i₂.* In the same way we call L ∈ 𝓛 admissible at the end if q_{a_k} ∈ L^{[C₆s]} and if there is x̂ ∈ B₀ with |x̂−q_{a_k}| ≥ c₂/3, x̂ ∈ L^{[C₆s]}, and we fix 𝖴(L) ∈ Gr(p,d) with d(L,F(q_{a_k},𝖴(L))+R𝐯(x̂)) ≤ Cs. *The spaces 𝖵_h(L),𝖴(L) depend only on A,h,L, not on b₁,…,b_k.*

For 𝐋=(L₀,L₁,…,L_k,L_{k+1}) ∈ 𝓛^{k+2} such that L_h is admissible at h for h ≤ k and L_{k+1} is admissible at the end let 𝖵_h=𝖵_h(L_h), 𝖴=𝖴(L_{k+1}),

 𝓑_h(𝐋)={b ∈ 𝓑_h: d(X_h(b)𝖵_h,𝖵_{h−1}) ≤ C₇w₁} (1 ≤ h ≤ k),
 D₁={y′ ∈ Λ: |y′−p_{a₀}| ≥ c₂/3, y′ ∈ L₀^{[C₆s]}}, D₂={x ∈ Λ: |x−q_{a_k}| ≥ c₂/3, x ∈ L_{k+1}^{[C₆s]}},

where X_h(b) is the value of X_h for b_h=b.

**Lemma 16.** *If C₆ and then C₇ are chosen large enough, depending on Γ and the constants in 3.1, then for every word 𝐦=a₀b₁⋯b_ka_k there are decompositions α_𝐦=Σα_{𝐦,(L₀,…,L_k)}, β_𝐦=Σ_{L_{k+1}}β_{𝐦,L_{k+1}} into Borel functions with |α_{𝐦,(L₀,…,L_k)}| ≤ 1_{D₁}, |β_{𝐦,L_{k+1}}| ≤ 1_{D₂}, such that the following holds. If α_{𝐦,(L₀,…,L_k)}≠0 and β_{𝐦,L_{k+1}}≠0, then all L_h are admissible,*

(6.6) b_h ∈ 𝓑_h(𝐋) *for* 1 ≤ h ≤ k, *and* d(𝖵_k,O_{a_k}𝖴) ≤ C₇w₁.

*Proof.* We may assume Y(𝐦)≠∅, X(𝐦)≠∅. Let y′ ∈ Y(𝐦). We choose l and y=l(y′) with (y,l,𝐦) ∈ 𝒬^- (the first possible l in a fixed order; this is a Borel function of y′). As a_k has length ≥ K, *the points X_{j_h},Y_{j_h}, 0 ≤ h ≤ k, are determined by (y,l,𝐦).* The path (y;l,𝐦,R) is in 𝒬 for every R with (𝐦,R) ∈ 𝒬^+, and there are such R. Let L_h(𝐦,y′) be the first element L of 𝓛 (in a fixed order) such that d(L_{j_h},L) ≤ s for some L_{j_h} ∈ H_w with X_{j_h},Y_{j_h} ∈ L_{j_h}^{[w]}. We put α_{𝐦,(L₀,…,L_k)}(y′)=α_𝐦(y′) if L_h(𝐦,y′)=L_h for all h ≤ k, and =0 otherwise. Let x ∈ X(𝐦). There is R with (𝐦,R) ∈ 𝒬^+ and |x−p_R| ≤ C₃r^{n−i₂}. The points X_{i₂},Y_{i₂} are determined by (𝐦,R), because i₂−i₁ ≥ K. Let L_{k+1}(𝐦,x) be the first L ∈ 𝓛 such that d(L_{i₂},L) ≤ s for the first possible R and some L_{i₂} ∈ H_w with X_{i₂},Y_{i₂} ∈ L_{i₂}^{[w]}, and define β_{𝐦,L_{k+1}} accordingly.

*Position of the points.* By [D3, (4.2), (4.4)] |y′−Y_{i₁}| ≤ Cϱ, |x−X_{i₂}| ≤ Cϱ, |Y_{i₂}−q_{a_k}| ≤ Cϱ and

(6.7) |X_{j_h}−p_{a_h}| ≤ C(ϱ+τ) ≤ Cw (0 ≤ h ≤ k), |Y_{j_h}−q_{b_h}| ≤ C(ϱ+τ) ≤ Cw (1 ≤ h ≤ k).

Since |X_i−Y_i| ≥ c₂/2 by (3.1), for large C₆ all L_h are admissible (the points Y_{j_h} and X_{i₂} have the properties of ŷ and x̂), and y′ ∈ D₁, x ∈ D₂.

*Proof of (6.6).* We use one path (y;l,𝐦,R) for y′ and x, and the spaces L_{j_h},L_{i₂} chosen above, *which is allowed by 6.2.* By Lemma 3(b), d(L_h,L_{j_h}) ≤ s, (6.7) and |x^{j_h}−X_{j_h}| ≤ Cϱ the space 𝖵_h differs from dir(L_{j_h}°,x^{j_h}) by ≤ Cs, whichever time i′ is used in the definition of x^{j_h}. Let 1 ≤ h ≤ k. By Lemma 3(a),(b) and (6.7) dir(L_{j_h}°,Y_{j_h}) differs from R_{q_{b_h}−p_{a_h}}𝖵_h by ≤ Cs. So (6.5) with i=j_{h−1}, i′=j_h, 𝐠=a_{h−1}b_h gives d(𝖵_{h−1},O_{a_{h−1}b_h}R_{q_{b_h}−p_{a_h}}𝖵_h) ≤ Cw₁. By [D3, (1.5)] O_{a_{h−1}b_h}=O_{a_{h−1}}R_{p_{b_h}−q_{a_{h−1}}}O_{b_h}. Hence

 O_{a_{h−1}b_h}R_{q_{b_h}−p_{a_h}}=‖X_h‖^{-1}X_h,

and b_h ∈ 𝓑_h(𝐋). In the same way (6.5) with i=j_k, i′=i₂, 𝐠=a_k and |Y_{i₂}−q_{a_k}| ≤ Cϱ gives d(𝖵_k,O_{a_k}𝖴) ≤ Cw₁. ∎

**6.4 Reduction to dimension p.**

**Lemma 17.** *Let 𝖵₀,…,𝖵_k ∈ Gr(p,d) and X_h ∈ CO(d), C₀^{-1} ≤ ‖X_h‖ ≤ C₀, d(X_h𝖵_h,𝖵_{h−1}) ≤ ε₁ ≤ ½ for 1 ≤ h ≤ k. For every h there is a linear map X̂_h: 𝖵_h→𝖵_{h−1}, equal to ‖X_h‖ times an isometry, which depends only on X_h,𝖵_h,𝖵_{h−1}, such that with 𝖷=X₁⋯X_k and C=C(C₀,k)*

(6.8) |P_{𝖵₀}𝖷v−X̂₁⋯X̂_kv| ≤ Cε₁²|v| *for v ∈ 𝖵_k*, ‖P_{𝖵₀^⊥}𝖷P_{𝖵_k}‖ ≤ Cε₁, ‖P_{𝖵₀}𝖷P_{𝖵_k^⊥}‖ ≤ Cε₁.

*Proof.* Let X_h=‖X_h‖O_h. For v ∈ 𝖵_h we have |P_{𝖵_{h−1}^⊥}O_hv| ≤ ε₁|v|, so (1−ε₁²)|v|² ≤ |P_{𝖵_{h−1}}O_hv|² ≤ |v|². Let P_{𝖵_{h−1}}O_h|\_{𝖵_h}=Ô_hS_h be the polar decomposition, Ô_h: 𝖵_h→𝖵_{h−1} an isometry; then 1−ε₁² ≤ S_h² ≤ 1, so ‖S_h−1‖ ≤ ε₁². Put X̂_h=‖X_h‖Ô_h. Then for v ∈ 𝖵_h

 X_hv=X̂_hv+ρ′+ρ″, ρ′ ∈ 𝖵_{h−1}, |ρ′| ≤ C₀ε₁²|v|, ρ″ ∈ 𝖵_{h−1}^⊥, |ρ″| ≤ C₀ε₁|v|.

Since O_h is orthogonal and dim 𝖵_h=dim 𝖵_{h−1}, d(O_h𝖵_h^⊥,𝖵_{h−1}^⊥)=d(O_h𝖵_h,𝖵_{h−1}) ≤ ε₁, so ‖P_{𝖵_{h−1}}X_hP_{𝖵_h^⊥}‖ ≤ C₀ε₁. By induction on h=k,k−1,…,1 we get X_h⋯X_kv=X̂_h⋯X̂_kv+ρ′\_h+ρ″\_h with ρ′\_h ∈ 𝖵_{h−1}, |ρ′\_h| ≤ Cε₁²|v|, ρ″\_h ∈ 𝖵_{h−1}^⊥, |ρ″\_h| ≤ Cε₁|v|: the matrix X_{h−1} maps the error ρ″\_h ∈ 𝖵_{h−1}^⊥ to a vector whose component in 𝖵_{h−2} is ≤ C₀ε₁·Cε₁|v|. For h=1 this gives the first and the second claim. The third one is the second one for 𝖷^T=X_k^T⋯X₁^T, since d(X_h^T𝖵_{h−1},𝖵_h)=d(𝖵_{h−1},X_h𝖵_h). ∎

We fix A and 𝐋 with d(𝖵_k,O_{a_k}𝖴) ≤ C₇w₁ and consider the part of (3.4) that belongs to α_{𝐦,(L₀,…,L_k)} and β_{𝐦,L_{k+1}}. By Lemma 16 only the 𝐦 with b_h ∈ 𝓑_h(𝐋) for all h contribute. Let ξ(y′)=J(y′−p_{a₀}) for y′ ∈ D₁ and 𝗎(x)=O_{a_k}J(x−q_{a_k}) for x ∈ D₂; these vectors are bounded. By Lemma 3(d), used for the spaces F(p_{a₀},𝖵₀)+R𝐯(ŷ) and F(q_{a_k},𝖴)+R𝐯(x̂), which have distance ≤ Cs from L₀ and L_{k+1},

(6.9) dist(ξ(y′)−ξ(y″),𝖵₀) ≤ Cs (y′,y″ ∈ D₁), dist(𝗎(x)−𝗎(x″),𝖵_k) ≤ Cs+Cw₁ ≤ Cw₁ (x,x″ ∈ D₂).

We divide D₁ into ≤ C𝖬^{2dε′} Borel sets D (*cells*), such that for y′,y″ ∈ D

 |P_{𝖵₀}(ξ(y′)−ξ(y″))| ≤ 𝖬^{-2ε′}, |P_{𝖵₀^⊥}(ξ(y′)−ξ(y″))| ≤ s𝖬^{-2ε′}.

Let y₀ ∈ D, x₀ ∈ D₂ be fixed points, ξ₀=ξ(y₀), 𝗎₀=𝗎(x₀), and

 ξ(y′)−ξ₀=s₁(y′)+η₁(y′), 𝗎(x)−𝗎₀=s₂(x)+η₂(x), s₁ ∈ 𝖵₀, η₁ ∈ 𝖵₀^⊥, s₂ ∈ 𝖵_k, η₂ ∈ 𝖵_k^⊥.

So |s₁| ≤ 𝖬^{-2ε′}, |η₁| ≤ s𝖬^{-2ε′}, |s₂| ≤ C, |η₂| ≤ Cw₁. By Lemma 17 with ε₁=C₇w₁, and s ≤ w₁,

(6.10) ⟨ξ−ξ₀,𝖷(𝗎−𝗎₀)⟩=⟨s₁,X̂₁⋯X̂_ks₂⟩+O(|s₁|w₁²+|s₁|w₁|η₂|+|η₁|w₁+|η₁||η₂|)=⟨s₁,X̂₁⋯X̂_ks₂⟩+O(𝖬^{-2ε′}w₁²).

By (6.3) the phase in (3.4) is 𝖬t_A⟨ξ(y′),𝖷𝗎(x)⟩+O(𝖬τ), and ⟨ξ,𝖷𝗎⟩=⟨ξ₀,𝖷𝗎⟩+⟨ξ,𝖷𝗎₀⟩−⟨ξ₀,𝖷𝗎₀⟩+⟨ξ−ξ₀,𝖷(𝗎−𝗎₀)⟩. As 𝖬·𝖬^{-2ε′}w₁² ≤ 𝖬^{-ε′/2} by (6.2), *for fixed 𝐦 the phase on D×D₂ is a function of y′ plus a function of x plus 𝖬t_A⟨s₁(y′),X̂₁⋯X̂_ks₂(x)⟩+O(𝖬^{-ε′/2}).* The first two functions are absorbed by α and β.

**6.5 Conclusion.** Let P_h=P(b_h ∈ 𝓑_h(𝐋)), and let 𝖤* be the average over ∏𝓑_h(𝐋). By (5.1) the part of (3.4) that belongs to A,𝐋,D is at most

(6.11) Cr^{|A|δ}(𝖬^{-ε′/2}μ(D)μ(D₂)+P₁⋯P_k𝖤*|∫_D∫_{D₂}α*(y′)β*(x)e^{i𝖬t_A⟨s₁(y′),X̂₁⋯X̂_ks₂(x)⟩}dμdμ|)

with functions |α*|,|β*| ≤ 1 that depend on 𝐦. Two applications of the Cauchy–Schwarz inequality as in 5.1 give

 |∫_D∫_{D₂}…|⁴ ≤ μ(D)²μ(D₂)²∫_{D²}∫_{D₂²}e^{i𝖬t_A⟨s₁(y′)−s₁(y″),X̂₁⋯X̂_k(s₂(x)−s₂(x″))⟩}.

The right side does not depend on α\*,β\*. Under the uniform distribution on ∏𝓑_h(𝐋) the maps X̂_h are independent, because X̂_h depends only on b_h (and on 𝖵_h,𝖵_{h−1}, which are fixed). We choose orthonormal bases of the spaces 𝖵_h. Then X̂_h ∈ CO(p), ‖X̂_h‖=‖X_h‖ ∈ [C^{-1},C]. Let P_D be the law of s₁ ∈ 𝖵₀=R^p on D under μ|\_D/μ(D), and ν the law of t_As₂ ∈ 𝖵_k=R^p on D₂ under μ|_{D₂}/μ(D₂). We get

(6.12) 𝖤*|∫_D∫_{D₂}…| ≤ μ(D)μ(D₂)𝒥(P_D∗P̌_D;X̂₁,…,X̂_k;ν∗ν̌)^{1/4},

where 𝒥 is formed with 𝖬 in the place of M. *If one of the numbers μ(D),μ(D₂),P₁,…,P_k is <𝖬^{-ε₅^A/4},* we use the trivial bound for the second term in (6.11). *Otherwise* we apply Proposition 9 with 𝖬 in the place of M, η=β/3, κ=κ₁. Its hypotheses hold for large T:
- by [C, Proposition 3], as in 5.2, P(|‖X_h‖−t| ≤ ρ) ≤ Cρ^{κ₁} for 𝖬^{-1}=τ^{1/6} ≤ ρ ≤ 1; so the conditional probability, given b_h ∈ 𝓑_h(𝐋), is ≤ C𝖬^{ε₅^A/4}ρ^{κ₁};
- let E ⊂ 𝖵₀ be an affine (p−1)-plane and 𝖬^{-1} ≤ ρ ≤ 1. If s₁(y′) ∈ E^{(ρ)}, then ξ(y′) is in the (ρ+s)-neighbourhood of the affine (p−1)-plane ξ₀+E ⊂ R^d. By Lemma 1 with l=p−1 and (6.2)

 P_D(E^{(ρ)}) ≤ Cμ(D)^{-1}(ρ+s)^β ≤ C𝖬^{ε₅^A/4}(ρ+𝖬^{-1/3})^β ≤ C𝖬^{ε₅^A/4}ρ^{β/3};

 in the same way, with |η₂| ≤ Cw₁ ≤ C𝖬^{-1/3}, ν(E^{(ρ)}) ≤ C𝖬^{ε₅^A/4}ρ^{β/3} for the affine (p−1)-planes E ⊂ 𝖵_k. These bounds pass to P_D∗P̌_D and ν∗ν̌.

So 𝒥 ≤ 𝖬^{-ε_A}. We sum over A, over the ≤ (2𝖬^{ω₁/2})^{k+2} ≤ C𝖬^{ε′/100} lists 𝐋 and over the ≤ C𝖬^{2dε′} cells, and use Σ_Ar^{|A|δ} ≤ C, Σ_Dμ(D) ≤ 1 and ε_A,ε₅^A ≥ 400dε′:

 𝒮(𝒬;i₁,i₂) ≤ C𝖬^{ε′/100}(𝖬^{-ε′/2}+𝖬^{2dε′−ε₅^A/4}+𝖬^{-ε₅^A/4}+𝖬^{-ε_A/4}) ≤ 𝖬^{-ε′/4}. ∎

*Remark (what is new in comparison with [D3, §7]).* For p=1 the spaces 𝖵_h are lines, X̂₁⋯X̂_k=±‖X₁‖⋯‖X_k‖, and only the directions at the times i₁ and i₂ are needed. For p ≥ 2 the restriction of X₁⋯X_k to 𝖵_k is a product of independent matrices in general only if all the spaces 𝖵₀,…,𝖵_k are fixed before the average is taken. This costs the factor 𝖬^{ω₁(k+2)/2}, and it is the reason for the choice of ω₁ in 3.1. As in [D3] the estimate is critical in Case 2b: the p-spheres are known with the precision ϱ^{1−ε′}, and the phase has the size ϱ^{-2}. It works, because errors of size w₁ in the directions change the scalar product only by O(w₁²) (Lemma 17).

## 7. End of the proofs

**7.1 Proof of Theorem W.** Let Γ be as in the theorem, d=2p+1, β=α₀/9 as in 1.1, and let ε*,N₀ be the numbers of Proposition 11 and 3.1 for d and β. We put

 ε(d,α₀)=min(ε*,1/N₀)/6.

[D3, §8] deduces [D3, Theorem V] from [D3, Proposition 16]. The statement of Proposition 11 is the same as that of [D3, Proposition 16], with the same bounds for i₁,i₂ and i₂−i₁, and the bilinear forms (3.4) are the same. In [D3, §8] the dimension occurs only in the following places.
- H⁴,S³,R³ and s(3−s) become H^{d+1},S^d,R^d and s(d−s).
- *The statement (H) of [D3, 8.1]* is needed for S^d instead of S³. As explained in [D3, 8.1], it follows from the last proposition of Section 6 ("Boundary Distributions and the Poisson Operator") of C. Hadfield, arXiv:1708.01200v1. This proposition is stated for smooth oriented convex cocompact Γ\H^{n+1}, n ≥ 2, Γ ⊂ SO₀(1,n+1) without elliptic elements, and λ₀ ∉ −n/2−½N₀. We use n=d, m=0, j=1, λ₀=s−d. The hypotheses hold because Γ is torsion-free, we have passed to the orientation preserving subgroup (see the end of 7.1), and s ∉ R. If s is a pole, there is a resonant state of order 1, so the space of quantum resonant states in this proposition is not 0. (`AUDIT-C-GAP-DIMENSION-THREE.md`, §3(c), confirms this for every n; its §4.5 contains a direct argument for (H) for every n, and its §4.1 another deduction, written for d=3, that does not use (H).)
- [D3, Lemmas 21–23] and their proofs hold for every d: they use conformal changes of variables, the partition of unity (4.1), the regularity (4.3) of μ, δ−ε ≤ Re s ≤ δ and the phase computation with [D3, (1.2)].
- For δ ≤ d/2 the resolvent has no poles with Re s>δ.

So a resonance s=σ+iT with δ−ε(d,α₀) ≤ σ ≤ δ and T ≥ T₀(Γ,α₀) leads to F_max ≤ CT^{5ε}(T^{-ε*}+T^{-1/N₀})F_max with 0<F_max<∞, which is impossible for large T₀. Groups with orientation reversing elements are treated as in [D3, 8.5] by the subgroup of index 2, which has the same limit set, the same δ and the same sphere exponents. ∎

**7.2 Proof of Corollary 3.** Suppose that δ>⌊p_n/2⌋−1 for infinitely many n. We pass to a subsequence for which p_n=q is constant. By [E, Corollary 3] δ ≤ ⌊(q−1)/2⌋. So q ≥ 3, and q is odd, since ⌊(q−1)/2⌋=⌊q/2⌋−1 for even q. If q=3, then i(Γ_n) is bounded below by a positive number that depends only on δ, by [D3, Corollary 2] with δ₀=min(δ,3/2); this contradicts i(Γ_n)→0. So q=2p+1 ≥ 5 and p−1<δ ≤ p<q/2.

Let Γ be one of the groups Γ_n and S the smallest round sphere that contains Λ_Γ, dim S=q. We argue as in [D3, 9.1]. Γ preserves S, it acts faithfully on the hyperbolic space H^{q+1} bounded by S as a torsion-free convex cocompact group Γ_S with the same limit set and the same exponent δ. (If q=D, then Γ_S=Γ.) By (0.1) for the group Γ_S in dimension q, α_{p−1}(Γ_S) ≥ δ−(p−1)=:η>0. We take a point of S∖Λ_Γ as ∞ (it exists, because δ<q), so that S=R^q∪{∞} ⊂ R^D∪{∞}; every γ ≠ 1 is loxodromic with both fixed points in Λ_Γ, so Γ and Γ_S are normalised, the points p_γ,q_γ are in R^q, and λ_γ, O_γ|_{R^q} are the data of the element of Γ_S. *We apply Proposition 11 to Γ_S, with d=q and β=min(η,1)/9.* After the passage to a subgroup of index ≤ 2 we may assume that Γ preserves the orientation of H^{D+1}. By 7.1 there is, for a resonance s ∉ R of Γ\H^{D+1}, a distribution 0≠f ∈ 𝒟′(R^D) with supp f ⊂ Λ_Γ ⊂ R^q and the equivariance [D3, (8.1)] for φ ∈ C^∞(R^D). In [D3, 8.2–8.5] we use C¹-functions on R^D; all points y,y′,y_j,z_𝐞,z*,x,p_R,p_𝐦,q_𝐦 are in R^q, and the bilinear forms are those of Γ_S. So i(Γ_n) ≥ ε(q,min(η,1)) for all n of the subsequence. This contradicts i(Γ_n)→0. ∎

*Remark.* The proof shows: *if Λ_Γ is contained in a round q-sphere of S^D, q=2p+1 ≥ 5, δ_Γ ≤ D/2 and p−1+η ≤ δ_Γ ≤ p+½, η ∈ (0,1], then i(Γ) ≥ ε(q,η)>0.* If q is the smallest dimension of such a sphere, this was proved above. If the smallest dimension is q′<q, then ⌊(q′−1)/2⌋ ≤ p−1 ≤ δ_Γ−η, and i(Γ) ≥ e(Γ) has a lower bound that depends only on q′ and η by the uncertainty principle in dimension q′ (as in the proof of [E, Corollary 3]).

## 8. Complements

**8.1 What is settled and what is not.** Let δ_Γ ≤ d/2. By Corollary 1 the improvement of the essential gap over the Patterson–Sullivan gap has a positive lower bound that depends only on δ_Γ and d

- for d ≤ 3 and all δ_Γ>0 (d=1: Bourgain–Dyatlov; d=2: P402; d=3: [D3]);
- for even d ≥ 4 and δ_Γ>d/2−1 ([E]);
- for odd d ≥ 5 and δ_Γ>(d−3)/2 ([U] for δ_Γ>(d−1)/2, this text for the rest).

*Open:* d ≥ 5 and δ_Γ ≤ ⌊(d−2)/3⌋, for example d=5, 6 or 7 and δ_Γ ≤ 1. (For d=4 there is such a bound for all δ_Γ>0, for even d ≥ 6 there is one for δ_Γ>d/2−2, and for every d ≥ 5 there is one for δ_Γ>⌊(d−2)/3⌋; this was proved later, in `NOTE-GAP-DIMENSION-FOUR.md`, in `NOTE-GAP-EVEN-DIMENSIONS.md` and, on 31 December 2026, in `NOTE-GAP-ABOVE-OBSTRUCTION.md`.) We have neither a proof nor a family of groups *with δ_Γ bounded from below* for which the improvement degenerates. (If δ_Γ→0, it can degenerate, by the examples of Peng and Wu; see [C, §0].) By Corollary 3 the limit sets of such a family with a fixed exponent δ are, up to finitely many, not contained in round spheres of dimension <2⌈δ⌉+2. By Theorem W and [C, Theorem C] the exponents α_{t_d} of the groups in such a family tend to 0. (By `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Theorem Y and Corollary 4, proved later, even the exponents α_j with j=⌊(d−2)/3⌋ tend to 0, and the number 2⌈δ⌉+2 can be replaced by 3⌈δ⌉+2.)

**8.2 Where p ≥ 2 and d=2p+1 are used.** In Section 2, p₁+p₂=d for the pair (p+1,p), which comes from the hypothesis that round (p−1)-spheres are not heavy: the right side of the bilinear form does not concentrate near (p−1)-planes, the left side not near p-planes. In Proposition 13 the sphere through q_{l_i} that is tangent to N_i and the p-sphere in the list have the same dimension. For δ ≤ p−1 round (p−1)-spheres may be heavy; then the right side may concentrate near a (p−1)-plane and the left side near a p-plane (we can only avoid heavy spheres of *one* dimension at the starting time), and p+(p−1)<d. Then the estimates of Section 2 give nothing. By `NOTE-OBSTRUCTION-DIMENSION-FIVE.md` this is not only a defect of these estimates: for d ≥ 5 and a dense set of exponents δ<⌊(d−2)/3⌋ the approach needs an additional estimate that we do not have. (For circles and blocks of length (½+θ₀)log T with a fixed θ₀∈(0,½) it was proved later, see 0.1.) (For ⌊(d−2)/3⌋<δ ≤ p−1 another method gives an improvement of the gap that depends only on d and δ: `NOTE-GAP-ABOVE-OBSTRUCTION.md`, proved later, on 31 December 2026.)

**8.3 What the proof depends on.** (a) [C], Lemma 1, Proposition 3 and Proposition 4. The first two are proved there completely, up to the facts quoted from [E, §1] and [E, Lemma 4]; Proposition 4 is [E, Proposition 1] with a weaker hypothesis on the measure and uses the theorems of Balog–Szemerédi–Gowers, Plünnecke, Ruzsa and He–de Saxcé quoted in [E], [U, Proposition 3.1] (that is [E, (T6)]) and Lemma 30 of W. He, arXiv:1611.09639v2 (quoted in [E, (T7)]). [C] was audited by two AI agents (`AUDIT-A-SPHERES-OF-HALF-DIMENSION.md`, `AUDIT-B-SPHERES-OF-HALF-DIMENSION.md`), who found no gap; their corrections do not change these three statements. The auditors of the present text checked the three statements again (`AUDIT-A-GAP-ODD-DIMENSIONS.md`, Section 4, `AUDIT-B-GAP-ODD-DIMENSIONS.md`, Section 6, and `AUDIT-C-GAP-ODD-DIMENSIONS.md`, Section 6). (b) [D3], Sections 1, 3–8, audited by three agents; we use the parts named in the text. (c) Hadfield's theorem (H), or the direct argument for (H) in `AUDIT-C-GAP-DIMENSION-THREE.md`, §4.5. (d) For Corollaries 1–3 in addition the cited theorems for the other dimensions and exponents. The sentence after Corollary 1 and the last sentence of 8.1 use, for even d ≥ 4, also [C, Theorem C]; on its audit see (a). No explicit value of ε(d,α₀) is given; it depends on the constants of a discretised sum-product theorem. T₀(Γ,α₀) is not uniform.

**8.4 What is new and what is due to others.** *New, as far as we know:* Theorem W and Corollaries 1 (for odd d ≥ 5 and δ_Γ ≤ (d−1)/2), 2 (for d ≥ 5) and 3 (for odd p_n ≥ 5); Lemma 4; Proposition 13 for p ≥ 2; the fixed directions at all intermediate times and Lemma 17 in Section 6. *The plan of the proof is that of [D3].* The credits of [D3, 9.4] apply without change: the idea of the gain that depends only on δ and the use of the sum-product theorem for |γ′| are due to J. Bourgain and S. Dyatlov, arXiv:1704.02909v2 (d=1); cancellation in iterated transfer operators is Dolgopyat's method, used for gaps by Naud (surfaces) and Stoyanov (also in higher dimensions). A. Backus, J. Leng and Z. Tao, arXiv:2302.11708v3, use it for a fractal uncertainty principle in every dimension and obtain the gap from it. S. Baker, O. Khalil and T. Sahlsten, arXiv:2407.16699v3, avoid this method and use L²-flattening. Both texts assume that Γ is Zariski dense. The gains in the last two papers depend on further constants of the group; the latter ask for the removal of such a dependence (Remarks 1.10(2) and 1.23). For exponential mixing of the geodesic flow O. Khalil, arXiv:2305.00527v3, Theorem 1.2 and Remark 1.3, obtains a strip whose width depends only on non-concentration parameters of the Patterson–Sullivan measures near proper generalised sub-spheres; these parameters contain constants of the group. Qian Peng and Peiwei Wu (doi:10.5281/zenodo.25736469, version 1.0.1, 29 December 2026) prove an essential gap for every non-elementary convex cocompact hyperbolic manifold of dimension ≥ 3 with an explicit bound that depends on the regularity constant and the spread of the limit set, and show that no gain is common to all groups of a given dimension. An idea related to the one in [D3] and Section 6 is used for another problem, the entropy of quantum limits on closed hyperbolic 3-manifolds, by P. Wu and Q. Peng, doi:10.5281/zenodo.25676373, version 1.0.0, 27 December 2026: if there is no cancellation, both sets concentrate near a common circle, and then the oscillation along this circle is used. The distributions on the limit set are taken from Hadfield (see 7.1). The growth theorem rests on W. He and N. de Saxcé, arXiv:1806.06375v3, Theorem 2.3, and on W. He, arXiv:1611.09639v2, Lemma 30.

**8.5 Search and checks.** The search of 30 December 2026 that is described in [D3, 9.5] covered every dimension d ≥ 3; except for our own notes, no result on an essential gap with an improvement that depends only on δ and d was found for d ≥ 3. A further search on the same day, by an auditor, had the same result (`AUDIT-A-GAP-ODD-DIMENSIONS.md`, Section 9).

*Checks.* The formulas of Lemmas 1 and 3(a), (4.4), (4.8), (4.9), the identity for X_h in the proof of Lemma 16, the chain rule used for (6.5), and the inequalities of Lemma 4, (4.10) and Lemma 17 were tested in floating-point arithmetic with random data for d=5 and d=7 (`checks/gap-odd-dimensions/check_odd_window.py`; the identities hold up to errors <10^{-11}, the inequalities without exception). This is a protection against misprints and no part of the proofs. After the text was complete, all sections were re-read line by line with the purpose of finding an error, and all exponents were computed again. The three audits are described at the beginning of this text. `AUDIT-A-GAP-ODD-DIMENSIONS.md`, Section 7, contains a second derivation of Proposition 8, `AUDIT-B-GAP-ODD-DIMENSIONS.md`, Section 9, second derivations of the critical steps of Proposition 13, and `AUDIT-C-GAP-ODD-DIMENSIONS.md`, Section 7, a second derivation of Section 6.
