*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). Four other AI agents, who had no part in writing it, audited complementary parts of the first version in a hostile way: `AUDIT-A-GAP-EVEN-DIMENSIONS.md` (Sections 1 and 2), `AUDIT-B-GAP-EVEN-DIMENSIONS.md` (Sections 0, 3, 4, 7 and 8), `AUDIT-C-GAP-EVEN-DIMENSIONS.md` (Section 5) and `AUDIT-D-GAP-EVEN-DIMENSIONS.md` (Section 6 and the second half of Section 5). They found no gap. Their corrections are made in this version: the complete proofs of Lemma 5.4′ and of Proposition 6.2, which were only indicated as mirror images of other proofs; the statement (6.2), one line in Case 2, and the words "known from the left" and "known from the right" in Cases 3.1 and 3.2; a constant in Lemma 1.1(d), some reasons in Section 5, and a hypothesis in the last claim of Proposition 5.8, which holds wherever this claim is used; the definition of a constant in 3.3; two sentences of the discussion that were false as printed, in 0.1 (the end point of a range) and in 8.1 (δ_Γ has to be bounded from below); a constant in the proof of Theorem 2.1 and a reference after its statement, and the hypothesis of Lemma 1.3(c), which is now checked where this lemma is used; notation, scope and references. The reports also contain second derivations of critical steps: of Lemma 1.2 and Lemma 2.4 (A), of Lemma 4.2, of Proposition 3.3 and of 7.1–7.4, the last one without the external theorem (H) (B), of Lemma 5.4 and Lemma 5.6 (C), and of part (B2) of Proposition 6.1 (D). The corrections that the audits of `NOTE-GAP-DIMENSION-FOUR.md` asked for in sentences that stand in both texts are made here, too. The author added a hypothesis on the length of the windows to the statement of Proposition 3.2, fixed one choice of the function dir after Lemma 1.1, and described the dependence of the earlier bounds more exactly. There is no independent second proof of the whole, and the text depends on the notes that it uses, above all on [D3]. It is not refereed, and no human has checked it. sha256 of the audited version: 3bb30edfdd6ad00fceef9e9d3f6f69f15c616ede87935783007fac30f5b9499e.*

# The essential spectral gap in even dimensions for δ>d/2−2: an improvement that depends only on δ and d

31 December 2026. This text extends `NOTE-GAP-DIMENSION-FOUR.md` (the case d=4; compared with its first version, sha256 35fae4a0…) to all even dimensions: heavy round circles are replaced by heavy round p-spheres, where d=2p+2. It is complete, so the reader does not need the text for d=4; the places where the two texts differ in more than the dimensions are listed in 8.5. This text uses the following notes of this folder. In brackets: the beginning of the sha256 of the version with which this text was compared.

- [D3] = `NOTE-GAP-DIMENSION-THREE.md` (bf88a8f7…). *Its Sections 1, 4, 6 and 8 are the model of Sections 1, 3 and 7 of this text; the reader needs them.* (Section 2 also uses its Lemma 8(ii) and the proof of its Lemma 9, and Corollary 3 uses its Corollary 2 and 9.1.)
- [C] = `NOTE-SPHERES-OF-HALF-DIMENSION.md` (4e3ed020…). For Theorem X we use (0.2), Lemma 1 and Proposition 3.
- [E] = `NOTE-EVEN-DIMENSIONS.md` (e1392879…). For Theorem X we use, as in [D3], the formulas of Section 1, (2.1), (2.2), and Steps 1–4 of the proof of Proposition 1, which are written for every dimension.
- [O] = `NOTE-GAP-ODD-DIMENSIONS.md` (3af071b6…). For Theorem X we use its Lemma 4 on reflections, whose proof is repeated in 1.3.
- [U] = `NOTE-ODD-DIMENSIONS.md` (ac37f230…), ALLDIM = `NOTE-EVERY-DIMENSION.md` (bdab5535…), P402 = `NOTE.md` (ae588851…), OBS = `NOTE-OBSTRUCTION-DIMENSION-FIVE.md` (e3c02f21…): *directly* only for the corollaries, the history and the discussion. (Through [E, (T1), (T6), (T7)] and [D3, Lemma 5] the notes [U] and ALLDIM also enter the proof of Theorem X; [E, (T6)] is [U, Proposition 3.1].)

The numbers of theorems, lemmas, formulas and sections are those of these versions. (After the comparison pointers to later texts were added in these notes, and one credit in [O, 8.4] was corrected.)

## 0. Results

**The question.** Let Γ ⊂ Isom(H^{d+1}) be a torsion-free non-elementary convex cocompact group with limit set Λ_Γ ⊂ S^d and critical exponent δ_Γ ≤ d/2. The resolvent R(s)=(Δ−s(d−s))^{-1} of Γ\H^{d+1} has no poles with Re s>δ_Γ. Let i(Γ) be the improvement of the essential spectral gap, as in [D3, §0]: the supremum of all e ≥ 0 such that for each ε₁>0 there are only finitely many poles with Re s>δ_Γ−e+ε₁. *Is there a positive lower bound for i(Γ) that depends only on d and on a lower bound for δ_Γ?* Let e(Γ)=β_d^\*(Λ_Γ)−(d/2−δ_Γ) be the gain of the best exponent in the fractal uncertainty principle for Λ_Γ over the volume bound, see [U, §0]; e(Γ) ≤ i(Γ). For 0 ≤ j ≤ d−1 let α_j(Γ) be the sphere exponent of [C, §0]: the supremum of all α ≥ 0 such that the Patterson–Sullivan measure satisfies μ_Γ(Σ^{(w)}) ≤ Cw^α for all round j-spheres Σ ⊂ S^d and 0<w ≤ 1, *where C may depend on Γ.* By [C, (0.2)]

(0.1) δ_Γ=α_0(Γ) ≥ α_1(Γ) ≥ ⋯ ≥ α_{d−1}(Γ), α_j(Γ) ≥ δ_Γ−j.

**Theorem X.** *Let p ≥ 1, d=2p+2 and α₀ ∈ (0,1]. There is ε=ε(d,α₀)>0 with the following property. Let Γ ⊂ Isom(H^{d+1}) be a torsion-free non-elementary convex cocompact group with δ_Γ ≤ d/2 and*

 α_{p−1}(Γ) ≥ α₀.

*Then there is T₀=T₀(Γ,α₀) such that R(s) has no pole with Re s ≥ δ_Γ−ε and |Im s| ≥ T₀. In particular i(Γ) ≥ ε(d,α₀).*

Orientation reversing elements are allowed. ε does not depend on δ_Γ or on constants of Γ; T₀ does. The mass near round spheres of dimension ≥ p may be concentrated in any way. For p=1 we have α_0(Γ)=δ_Γ, and this is Theorem A of `NOTE-GAP-DIMENSION-FOUR.md`. Under the stronger hypothesis α_p(Γ) ≥ α₀ the statement follows from the uncertainty principle ([C, Theorem C]). The corresponding theorem for odd dimensions d=2p+1 ≥ 3 has the same hypothesis α_{p−1}(Γ) ≥ α₀ ([D3, Theorem V] and [O, Theorem W]).

**Corollary 1.** *Let d ≥ 1, t_d=max(0,⌊(d−3)/2⌋) and η ∈ (0,1]. There is ε(d,η)>0 with i(Γ) ≥ ε(d,η) for every torsion-free non-elementary convex cocompact Γ ⊂ Isom(H^{d+1}) with t_d+η ≤ δ_Γ ≤ d/2.*

*Proof.* For d=2p+2 ≥ 4 we have t_d=p−1, and α_{p−1}(Γ) ≥ δ_Γ−(p−1) ≥ η by (0.1); use Theorem X. For d ≤ 3 and for odd d the statement is [O, Corollary 1], since then max(0,⌊d/2⌋−1)=t_d. (d=1 is due to Bourgain–Dyatlov, arXiv:1704.02909v2; d=2 is P402, Theorem 6; d=3 is [D3].) ∎

*New are the even dimensions d ≥ 4 and d/2−2<δ_Γ ≤ d/2−1* (for d=4 see `NOTE-GAP-DIMENSION-FOUR.md`), for example d=6 and 1<δ_Γ ≤ 2. For d/2−1+η′ ≤ δ_Γ ≤ d/2, η′>0, [E, Corollary 2(a)] gives a bound that depends on d and η′; that the bound does not degenerate for δ_Γ↓d/2−1 is new. In the same way Theorem X, [D3, Theorem V], [O, Theorem W] and the known cases d ≤ 2 give: *for every d ≥ 1 there is ε(d,α₀)>0 with i(Γ) ≥ ε(d,α₀) whenever δ_Γ ≤ d/2 and α_{t_d}(Γ) ≥ α₀.*

**Corollary 2 (the gap and the uncertainty principle are different in every dimension ≥ 3).** *Let d ≥ 3 and ⌊(d−3)/2⌋<δ ≤ ⌊(d−1)/2⌋. The infimum of e(Γ) over all torsion-free non-elementary convex cocompact Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ is 0, and the infimum of i(Γ) over these groups is positive.*

*Proof.* The first statement is ALLDIM, Theorem D(b), which applies because δ ≤ ⌊(d−1)/2⌋ (by Selberg's lemma we may pass to a torsion-free subgroup of finite index; e(Γ) and δ_Γ depend only on the limit set). The second one is Corollary 1; note δ ≤ ⌊(d−1)/2⌋<d/2. ∎

So the uncertainty principle gives a gain that depends only on d and δ exactly for δ>⌊(d−1)/2⌋ ([E, Corollary 1]), and for the gap such a gain exists at least for ⌊(d−3)/2⌋<δ ≤ d/2. (For d ≥ 5 it exists even for ⌊(d−2)/3⌋<δ ≤ d/2; this was proved later, on 31 December 2026, in `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollaries 1 and 2.)

**Corollary 3 (limit sets in round spheres of even dimension).** *Let p ≥ 1, q=2p+2 and η ∈ (0,1]. There is ε′(q,η)>0 such that i(Γ) ≥ ε′(q,η) for every D ≥ q and every torsion-free non-elementary convex cocompact Γ ⊂ Isom(H^{D+1}) with p−1+η ≤ δ_Γ ≤ D/2 whose limit set is contained in a round q-sphere of S^D.*

The proof is in 7.5. For odd q ≥ 5 see the remark at the end of [O, 7.2], for q=3 [D3, Corollary 2]. (For q=7 and q ≥ 9 a larger range of δ_Γ was settled later, on 31 December 2026, in `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollary 3.)

**Corollary 4 (families with degenerating improvement).** *Let D ≥ 3, 0<δ ≤ D/2, and let Γ_n ⊂ Isom(H^{D+1}) be torsion-free non-elementary convex cocompact groups with δ_{Γ_n}=δ and i(Γ_n)→0. Let p_n be the smallest dimension of a round sphere that contains Λ_{Γ_n}. Then δ ≤ ⌊(p_n−3)/2⌋ for all large n. In particular p_n ≥ 5.*

(For odd p_n this is [O, Corollary 3]; for even p_n the bound there was δ ≤ p_n/2−1, and the new one is better by 1. For p_n=7 and p_n ≥ 9 a still better bound, δ ≤ ⌊(p_n−2)/3⌋, was proved later, on 31 December 2026, in `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollary 4.) The proof is in 7.6.

**0.1 What remains.** By OBS, for d ≥ 5, for a dense set of exponents δ<⌊(d−2)/3⌋ and for the end point δ=⌊(d−2)/3⌋ (as a limit from above) there are groups with *three* mutually linked round spheres for which every proof that bounds the iterated sum of [D3] by estimating classes of words separately needs an additional estimate that we do not have (uniform cancellation in short sums over groups that act on these spheres). (For circles and blocks of length (½+θ₀)log T with a fixed θ₀∈(0,½) it was proved later, on 31 December 2026: `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md`, Corollary 2. This is not a proof of a uniform gap.) This is not a counterexample to a uniform gap. We have ⌊(d−2)/3⌋=⌊(d−3)/2⌋ for d=3,4,5,6 and 8. *So in these dimensions Corollary 1 covers all exponents above the range of this obstruction.* In the other dimensions, d=7 and d ≥ 9, the exponents ⌊(d−2)/3⌋<δ ≤ ⌊(d−3)/2⌋ remained, for example d=7 and 1<δ ≤ 2. They were settled later, on 31 December 2026, in `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollary 1.

**0.2 The idea.** We use the notation of [D3, 0.1]. A resonance s=σ+iT with σ close to δ gives a distribution f on Λ_Γ with f(φ)=f(|γ′|^sφ∘γ). One writes f(|·−y|^{-2s}φ) as a sum over words e₁⋯e_n in letters of size r=T^{-1/N₀}, n=7N₀, and one has to win a fixed power of T by cancellation. We may choose a *window*, that is a middle part 𝐦=e_{u+1}⋯e_v of the word whose length is a little shorter than N₀. The phase is then the bilinear expression 2Tλ_𝐦⟨J(y_u−p_𝐦),O_𝐦J(x_v−q_𝐦)⟩ in a point y_u which depends on the letters before the window, and a point x_v which depends on the letters after it. *The first tool is an inverse theorem (Section 2):* if there is no cancellation, then for a proportion of the 𝐦 that is not very small there are sets of points y_u and x_v of not very small measure, such that all their chords, in the charts J(·−p_𝐦) and J(·−q_𝐦), are orthogonal to each other after the application of O_𝐦. This holds without any condition on μ. (This is true of Theorem 2.1 for the measures ν and P. The application also needs (2.1), which comes from [C, Proposition 3] and uses δ ≥ β=α₀/9.) The rest of the proof is geometry. The letters of a path give for each time i a backward point y_i and a forward point x_i. We call a time *free*, if y_i and x_i do not lie near a common round p-sphere that carries a non-negligible part of μ, and *pure* otherwise. By hypothesis round (p−1)-spheres carry only a negligible part of μ. In R^{2p+2} there are the following cases for a window without cancellation.

- *Both ends free.* Then the two families of chords span (p+1)-planes V and N, N=V^⊥ (here d=2p+2 is used), and y_u,x_v lie in (p+1)-spheres. We follow the plane N along the orbit of the path. It is determined by the letters on the left side and also by the letters on the right side, up to finitely many possibilities (their number is at most a small power of T). *This is only possible if at each free time i in the window the points y_i,x_i lie in one of a finite number of (p+1)-spheres (at most 2𝗁^{-2000}, a small power of T, see Lemma 1.4(a)), fixed once and for all, whose direction Π_i is N or N^⊥* (Lemma 5.6).
- *One end free, one end pure.* Here the chords on the pure side have almost a fixed direction 𝗍, a p-plane. But seen from the last free time before the pure end, these directions spread (Lemma 4.2), and it follows again that the chords on the other side span only a (p+1)-plane V, and 𝗍 ⊂ N=V^⊥ (Lemma 5.4).
- *Both ends pure.* Then the two directions are orthogonal.

*So a window without cancellation carries a rigid structure, and we show that this structure cannot exist for all windows of one path.* If there are no long intervals of pure times, we compare the windows (u₀,v₀) and (u₁,v₁) with u₀<u₁<v₁<v₀: the first one shows that all Π_i in between are the same plane along the orbit, while the second one, whose ends are now free times with known planes, needs orthogonal planes at its two ends. If there are long intervals of pure times ("gaps"), each of them has a direction, and we find relations between the directions of consecutive gaps and the planes Π_i, which contradict each other for a suitable choice of three windows (Section 6).

**0.3 Plan.** Section 1: spheres, reflections, heavy p-spheres and strongly heavy (p+1)-spheres. Section 2: the multilinear inverse theorem, in every dimension. Section 3: constants, paths, windows, the main estimate (Proposition 3.2), and what a bad window means (Proposition 3.3). Section 4: planes along the orbit of a path. Section 5: the structure of a bad window. Section 6: the decision tree. Section 7: resonances, proof of Theorem X and of Corollaries 3 and 4. Section 8: what is new, what is due to others, what is open.

## 1. Notation, spheres through two points, reflections

**1.1 Conventions.** *From now on p ≥ 1 and d=2p+2.* The conventions of [D3, 1.1] are used with R^d, R^{d+2}, O(d), CO(d) in the place of R³, R⁵, O(3), CO(3). Γ is torsion-free, non-elementary, convex cocompact and orientation preserving, Λ ≠ S^d, ∞ ∉ Λ, so Λ ⊂ R^d, δ=δ_Γ ≤ d/2, and μ is the conformal probability measure on Λ. The formulas (1.1)–(1.7) and Lemmas 2 and 5 of [D3] hold for every d (see [O, 1.1]); we cite them as [D3, (1.1)] etc. In particular

 𝐯(x)=(x,|x|²,1) ∈ R^{d+2}, 𝔅(𝐯(x),𝐯(y))=|x−y|², D_xh=(h,2⟨x,h⟩,0), F(x,U)=R𝐯(x)+D_xU, 𝐨=(0,1,0), J(v)=v/|v|², R_v=1−2vv^T/|v|²,

and F(x,R^d)={ω: 𝔅(ω,𝐯(x))=0}. For subspaces d(A,B)=‖P_A−P_B‖ if dim A=dim B. *We say that A ⊂ B up to ϵ, if ‖P_{B^⊥}P_A‖ ≤ ϵ, and A ⊥ B up to ϵ, if ‖P_BP_A‖ ≤ ϵ.* If dim A=dim B, "A ⊂ B up to ϵ" and "d(A,B) ≤ ϵ" are the same. For a subspace L ⊂ R^{d+2} and ϵ>0 let L^{[ϵ]}={x ∈ B₀: dist(𝐯(x),L) ≤ ϵ}. The elements of Gr(l+2,d+2) belong to round l-spheres; we work with the subspaces only, and we call them l-spheres (circles for l=1). Elements of Gr(l,d) are called l-planes.

*The parameter β.* Let β ∈ (0,1) be a number with β ≤ δ such that for 0<ϵ ≤ 1

(1.1) μ(B(x,ϵ)) ≤ Cϵ^β, μ(S₁^{[ϵ]}) ≤ Cϵ^β *for all subspaces S₁ ⊂ R^{d+2} with* dim S₁ ≤ p+1.

The first inequality follows from β ≤ δ. By [C, Lemma 1] with j=p−1 the second one holds with β=α₀/9, if α_{p−1}(Γ) ≥ α₀; and β<α₀ ≤ δ by (0.1). *From now on we use only (1.1) and β ≤ δ ≤ d/2, and we find an ε that depends only on d and β.* Subspaces of dimension p+1 belong to round (p−1)-spheres (pairs of points for p=1).

C, c may depend on Γ and on numbers fixed before, never on T; *exponents never depend on Γ.*

**1.2 Spheres through two points.** For x≠y in B₀ and U ∈ Gr(j,d), 1 ≤ j<d, let 𝕊(y,x;U)=F(y,U)+R𝐯(x) ∈ Gr(j+2,d+2). By [D3, (1.6)(i),(ii)]

(1.2) 𝕊(y,x;U)=𝕊(x,y;R_{x−y}U), γ̃𝕊(y,x;U)=𝕊(γy,γx;𝗈(γ,y)U), 𝗈(γ,y)=O_γR_{y−q_γ};

𝗈(γ,y) is the orthogonal part of γ′(y). (Here γ ≠ 1, x,y ≠ q_γ and γx,γy ∈ B₀; this holds wherever (1.2) is used.) Hence R_{γx−γy}𝗈(γ,y)U=𝗈(γ,x)R_{x−y}U.

**Lemma 1.1.** *Let c₁>0 be fixed, x,y ∈ B₀, |x−y| ≥ c₁, and let ϵ be small.*
 (a) *If L ∈ Gr(j+2,d+2) and x,y ∈ L^{[ϵ]}, there is U ∈ Gr(j,d) with d(L,𝕊(y,x;U)) ≤ Cϵ. U is determined by L and y up to an error Cϵ, also if x is replaced by another point of L^{[ϵ]} with distance ≥ c₁ from y. We write U=dir(L,y).* So dir(L,x)=R_{x−y}dir(L,y) up to Cϵ.
 (b) *d(U,U′) and d(𝕊(y,x;U),𝕊(y′,x′;U′)) differ at most by a constant factor and an additive error C(|x−x′|+|y−y′|), if also |x′−y′| ≥ c₁.*
 (c) (transversality) *Let L ∈ Gr(p+2,d+2), B ∈ Gr(j+2,d+2), x,y ∈ L^{[ϵ]}∩B^{[ϵ]}, and suppose that the p-plane dir(L,y) is not contained in dir(B,y) up to σ, where σ ≥ C₀ϵ. Then x,y ∈ S₁^{[Cϵ/σ]} with a (p+1)-dimensional subspace S₁ that depends only on L and B.*
 (d) *Let A,B ∈ Gr(p+3,d+2), x,y ∈ A^{[ϵ]}∩B^{[ϵ]}, and suppose that dir(A,y) ⊥ dir(B,y) up to ¾. Then x,y ∈ S₁^{[Cϵ]} with a two-dimensional subspace S₁ that depends only on A and B.*

*We fix one choice.* For L ∈ Gr(j+2,d+2) and y ∈ B₀ let L_y=R𝐯(y)+(L∩(P_L𝐯(y))^⊥). If P_L𝐯(y)≠0 and the functional 𝔅(𝐯(y),·) does not vanish on L_y, then dim L_y=j+2, the kernel of this functional in L_y has dimension j+1 and contains 𝐯(y), so it is F(y,U) for exactly one U ∈ Gr(j,d), and we put dir(L,y)=U. For all other (L,y) let dir(L,y) be a fixed element of Gr(j,d). *This is a Borel function of (L,y).* In the situation of (a) the first case occurs, and U=dir(L,y) has the property d(L,𝕊(y,x;U)) ≤ Cϵ; so by (a) every other choice differs from it by at most Cϵ. (Proof of the last sentence: |P_L𝐯(y)−𝐯(y)| ≤ ϵ, so L_y is within Cϵ of L; dist(𝐯(x),L_y) ≤ Cϵ and 𝔅(𝐯(y),𝐯(x)) ≥ c₁², so the functional has norm ≥ c on L_y. Now 𝐯(x)=ω+O(ϵ) with ω ∈ L_y, and span(F(y,U),ω)=L_y; so d(L_y,𝕊(y,x;U)) ≤ Cϵ.)

*Proof.* For fixed y ∈ B₀ the vectors 𝐯(y), D_yh_1,…,D_yh_d ((h_ν) an orthonormal basis of R^d) and 𝐨 are a basis of R^{d+2} with a bounded condition number, and with z=J(x−y) we have |z|²𝐯(x)=|z|²𝐯(y)+D_yz+𝐨 by [D3, (1.6)(iii)], c ≤ |z| ≤ C. Hence

(1.3) dist(D_yh,𝕊(y,x;U)) ≥ c|P_{U^⊥}h| for h ∈ R^d:

if D_yh−s(D_yz+𝐨)−D_yu−s′𝐯(y) is small, then s is small (coefficient at 𝐨), and then h−u is small. (a) The projections l_x,l_y of 𝐯(x),𝐯(y) to L satisfy |l_x∧l_y| ≥ c. Let L° be the span of 𝐯(x),𝐯(y) and of the orthogonal complement of span(l_x,l_y) in L. Then d(L,L°) ≤ Cϵ, dim L°=j+2, L° contains 𝐯(x),𝐯(y), and 𝔅(𝐯(y),𝐯(x)) ≥ c₁². So L°∩F(y,R^d) has dimension j+1, contains 𝐯(y), and L°=𝕊(y,x;U). If the same holds with x₁,U₁ instead of x,U, then every unit vector of F(y,U₁) is within Cϵ of a vector ω ∈ 𝕊(y,x;U), |𝔅(𝐯(y),ω)| ≤ Cϵ, so ω is within Cϵ of F(y,U); by (1.3), or by [D3, (1.7)(iii)], d(U,U₁) ≤ Cϵ. The last claim follows from (1.2). (b) If U,U′ have orthonormal bases u_ν,u_ν′ with |u_ν−u_ν′| ≤ Cd(U,U′), the bases (𝐯(y),D_yu_ν,𝐯(x)) and (𝐯(y′),D_{y′}u_ν′,𝐯(x′)) have bounded condition numbers and differ by O(d(U,U′)+|x−x′|+|y−y′|). The other direction follows from (1.3). (c) Let U=dir(B,y) and let t be a unit vector of dir(L,y) with |P_{U^⊥}t| ≥ σ. As D_yt has distance ≤ Cϵ from L and, by (1.3) and (a), distance ≥ cσ−Cϵ ≥ cσ/2 from B, σ₀:=‖P_{B^⊥}P_L‖ ≥ c′σ. Let f ∈ L be a unit vector with |P_{B^⊥}f|=σ₀, chosen as a function of L and B, and S₁=L∩f^⊥. If dist(ω,L),dist(ω,B) ≤ ϵ, and ω′=P_Lω, then by the singular value decomposition σ₀|⟨ω′,f⟩| ≤ |P_{B^⊥}ω′| ≤ 2ϵ. So dist(ω,S₁) ≤ Cϵ/σ₀. (d) Let s₁ ≥ ⋯ ≥ s_{p+3} be the singular values of P_{B^⊥}|\_A and S₁ the span of the right singular vectors of s_{p+2},s_{p+3} (a fixed choice). By (1.3) and (a) the unit vectors of a (p+1)-dimensional subspace of A, which is within Cϵ of D_ydir(A,y), have distance ≥ c from B; here c is the constant that belongs to ¾. So s_{p+1} ≥ c, and the claim follows as in (c). ∎

**1.3 Reflections.** We use Lemma 4 of [O]: *for 1 ≤ l<d, N,N₂ ∈ Gr(l,d), g=d(N,N₂), there is a set 𝔤(N,N₂) of four subspaces of dimension ≤ 1, depending only on N and N₂, such that for every unit vector e with d(R_eN,N₂) ≤ ϵ:* (i) *if g>0, then dist(e,G) ≤ 2ϵ/g for some G ∈ 𝔤(N,N₂);* (ii) *|P_Ne| ≤ g+ϵ or |P_{N^⊥}e| ≤ g+ϵ.*

*Proof* (repeated from [O]). Let a=|P_Ne|, b=|P_{N^⊥}e|, e=ae₁+be₂ with unit vectors e₁ ∈ N, e₂ ∈ N^⊥, f₁=R_ee₁ ∈ R_eN, f₂=R_ee₂ ∈ (R_eN)^⊥. As R_ew=w−2a⟨w,e₁⟩e for w ∈ N, we get P_{N^⊥}P_{R_eN}=−2ab e₂f₁^T and P_{(R_eN)^⊥}P_N=−2ab f₂e₁^T. So 2ab=d(N,R_eN) ≤ g+ϵ, and min(a,b) ≤ (g+ϵ)/√2, which is (ii). (i) Let A=P_{N^⊥}P_{N₂}, B=P_{N₂^⊥}P_N, ‖A‖=‖B‖=g. Choose, as functions of (N,N₂) only, unit vectors v₂ ∈ N₂, u₂ ∈ N^⊥ with Av₂=gu₂, A^Tu₂=gv₂ and v₁ ∈ N, u₁ ∈ N₂^⊥ with Bv₁=gu₁, B^Tu₁=gv₁, and let 𝔤(N,N₂) consist of R(v₁±v₂), R(u₁±u₂). A and B differ from the two matrices above by ≤ ϵ. So gu₂,gv₂,gv₁,gu₁ are within ϵ of the lines Re₂,Rf₁,Re₁,Rf₂. We may assume ϵ/g ≤ ½. A unit vector v with dist(v,Re₁) ≤ t ≤ 1 satisfies |v−σe₁| ≤ √2t for a sign σ. If a ≥ 1/√2, then 2ae=e₁−f₁ differs from σv₁−σ′v₂ for suitable signs by ≤ 2√2ϵ/g, so dist(e,R(v₁−σσ′v₂)) ≤ 2√2ϵ/(2ag) ≤ 2ϵ/g. If b ≥ 1/√2, use 2be=e₂−f₂ and u₂,u₁. ∎

**Lemma 1.2.** *Let c₁>0, l ∈ {p,p+1}, N,N′ ∈ Gr(l,d), x,y,y′ ∈ B₀, |x−y|,|x−y′| ≥ c₁, |y−y′| ≥ ς, and*

(1.4) d(R_{x−y}N,R_{x−y′}N′) ≤ ϵ, 0<ϵ ≤ ς ≤ 1. *Let ϵ₁=C₀ϵ^{1/2}ς^{-1} be small.*

*If C₀ is large enough (depending on c₁, d and B₀), one of the following statements holds.*
 (i) *x ∈ G^{[ϵ₁]} for one of four circles G ∈ Gr(3,d+2) with 𝐯(y) ∈ G, which depend only on y,y′,N,N′.*
 (ii) *x ∈ Σ^{[ϵ₁]} for Σ=F(y,N)+R𝐯(y′). Then d(Σ,𝕊(y,x;N)) ≤ C₀ϵ₁ and y′ ∈ 𝕊(y,x;N)^{[C₀ϵ₁]}.*
 (iii) *The same as* (ii) *with N^⊥ in the place of N.*

*Proof.* Let z=J(x−y), z₂=J(y′−y), e=(z−z₂)/|z−z₂|, N₂=R_{y′−y}N′. (z≠z₂, as x≠y′.) Then c ≤ |z| ≤ C, |z₂| ≤ ς^{-1}, |z−z₂| ≤ Cς^{-1}. By [D3, (1.6)(iv)] R_{x−y′}R_{x−y}=R_{y′−y}R_e, so (1.4) gives d(R_eN,N₂) ≤ ϵ. By [D3, (1.6)(iii)], used for x and y′,

(1.5) |z|²𝐯(x)=|z₂|²𝐯(y′)+(|z|²−|z₂|²)𝐯(y)+D_y(z−z₂).

Let g=d(N,N₂). If g ≥ ϵ^{1/2}, then z−z₂ has distance ≤ C(ϵ/g)ς^{-1} ≤ Cϵ^{1/2}ς^{-1} from some G₀ ∈ 𝔤(N,N₂), and (1.5) gives (i), where G ∈ Gr(3,d+2) is a subspace that contains F(y,G₀)+R𝐯(y′) (a fixed choice). If g<ϵ^{1/2}, then |P_{N^⊥}e| ≤ 2ϵ^{1/2} or |P_Ne| ≤ 2ϵ^{1/2}, and (1.5) gives the first claim of (ii) or (iii). In the case (ii) we have 𝐯(x)=f+s𝐯(y′)+O(ϵ₁) with f ∈ F(y,N), and the part of 𝐯(x) orthogonal to F(y,N) has a length ≥ c by [D3, (1.7)(iii)]. So |s| ≥ c, and the orthogonal parts of 𝐯(x) and s𝐯(y′) differ by O(ϵ₁). This gives the other claims. ∎

*Remark.* `AUDIT-A-GAP-EVEN-DIMENSIONS.md`, Section 4.1, contains a second derivation of this lemma, for every l<d: in the chart z=J(x−y) the spheres through y become affine planes, and R_e−1 has rank one.

**1.4 Heavy p-spheres.** Let c₂>0 be the constant of [D3, 4.2], c₁=c₂/20, and let ω₁=10^{-6}β/p. For w ∈ (0,1) let H_w be the set of all L ∈ Gr(p+2,d+2) such that

(1.6) μ(L^{[w]}) ≥ w^{ω₁}, *and L^{[2w]} contains two points of B₀ with distance ≥ c₂/6.*

H_w is compact. *A pair (y,x) of points of B₀ with |x−y| ≥ c₂/5 is called w-free, if no L ∈ H_w satisfies x,y ∈ L^{[w/2]}.* So

(1.7) *if (y,x) is w-free, L ⊂ R^{d+2} is a subspace with* dim L ≤ p+2 *and x,y ∈ L^{[w/2]}, then μ(L^{[w/2]})<w^{ω₁}.*

(We may enlarge L to a subspace of dimension p+2. In particular (1.7) can be used for circles.)

**Lemma 1.3.** *Let w be small (depending on Γ).*
 (a) *A subset of H_w with mutual distances ≥ w^{3/4} has ≤ 2w^{-ω₁} elements. We fix a maximal one, 𝓛_w.*
 (b) *Let w′ ∈ [w^{10³},w]. There is a Borel set 𝖤=𝖤_{w,w′} ⊂ R^d with μ(𝖤) ≤ w^{β/10} such that for x ∈ B₀∖𝖤: if L ∈ H_w, L′ ∈ H_{w′} and x ∈ L^{[w^{2/3}]}∩L′^{[w^{2/3}]}, then d(L,L′) ≤ w^{2/5}.*
 (c) *Let S be the set of letters and r their size, as in [D3, 4.2] (see 3.1 and 3.2); let e ∈ S and r^{-2} ≤ w^{-1/100}. There is a Borel set 𝖤_e with μ(𝖤_e) ≤ w^{β/10} such that for y ∈ B₀∖𝖤_e: if L,L′ ∈ H_w, y ∈ L^{[w^{2/3}]}∩(ẽL′)^{[w^{2/3}]}, then d(L,ẽL′) ≤ w^{2/5}.*

*Proof.* If L,L′ ∈ Gr(p+2,d+2), d(L,L′) ≥ s ≥ ϵ, then L^{[ϵ]}∩L′^{[ϵ]} ⊂ S₁^{[3ϵ/s]} with dim S₁=p+1 by [D3, (1.7)(ii)], so it has a measure ≤ C(ϵ/s)^β by (1.1). (a) With ϵ=w, s=w^{3/4}, C(w/s)^β=Cw^{β/4} ≤ w^{2ω₁}/16, and the claim follows as in [D3, Lemma 3(b)]. (b) Let 𝖤 be the union of the sets L₀^{[2w^{2/3}]}∩L₀′^{[2w^{2/3}]} over all L₀ ∈ 𝓛_w, L₀′ ∈ 𝓛_{w′} with d(L₀,L₀′) ≥ ½w^{2/5}. Its measure is ≤ 4w^{-ω₁}w′^{-ω₁}·Cw^{(2/3−2/5)β} ≤ w^{β/10}, because 1001ω₁<β/900. If L,L′ are as in the claim with d(L,L′)>w^{2/5}, let L₀,L₀′ be elements of 𝓛_w,𝓛_{w′} with distances ≤ w^{3/4} and ≤ w′^{3/4} from L and L′. Then x ∈ 𝖤. (c) The same proof with ẽL₀′, since ‖ẽ‖‖ẽ^{-1}‖ ≤ Cr^{-2}, so d(ẽL′,ẽL₀′) ≤ Cr^{-2}w^{3/4} ≤ w^{7/10}. ∎

**1.5 Strongly heavy (p+1)-spheres.** Let w be small and 𝗁 ∈ (0,1) with

(1.8) w^{ω₁} ≤ 𝗁^{10⁴}.

Here "small" does not depend on 𝗁. (The numerical factors in the proofs of Lemmas 1.4 and 1.5 follow from (1.8) and the smallness of w: w^{2ω₁}=w^{0.4ω₁}w^{1.6ω₁} ≤ w^{0.4ω₁}𝗁^{16000} ≤ 𝗁^{4000}/16 for small w; similarly in 1.5.)

A (p+1)-sphere may have a large mass only because it contains a heavy p-sphere. We are interested in the others. Let 𝒮_w=𝒮_w(𝗁) be the set of all Σ ∈ Gr(p+3,d+2) with

(1.9) (μ×μ){(y,x): |x−y| ≥ c₂/5, (y,x) *is w-free*, x,y ∈ Σ^{[w^{10}]}} ≥ 𝗁^{2000}.

**Lemma 1.4.** (a) *A subset of 𝒮_w with mutual distances ≥ w⁵ has ≤ 2𝗁^{-2000} elements. We fix a maximal one, 𝒮_w°.* (b) *The set of all w-free pairs (y,x), |x−y| ≥ c₂/5, for which there are Σ,Σ′ ∈ 𝒮_w° with d(Σ,Σ′) ≥ w² and x,y ∈ Σ^{[w^{7/2}]}∩Σ′^{[w^{7/2}]} has (μ×μ)-measure ≤ w^{ω₁}.*

*Proof.* Let Σ,Σ′ ∈ Gr(p+3,d+2), d(Σ,Σ′) ≥ s ≥ ϵ. By [D3, (1.7)(ii)] Σ^{[ϵ]}∩Σ′^{[ϵ]} ⊂ L^{[3ϵ/s]} for some L ∈ Gr(p+2,d+2). If 3ϵ/s ≤ w/2, then by (1.7) either there is no w-free pair with both points in this set, or its measure is <w^{ω₁}. So *the w-free pairs with x,y ∈ Σ^{[ϵ]}∩Σ′^{[ϵ]} have (μ×μ)-measure ≤ w^{2ω₁}.* With ϵ=w^{10}, s=w⁵ and w^{2ω₁} ≤ 𝗁^{4000}/16, (a) follows as in the proof of [D3, Lemma 3(b)], applied to the measure μ×μ. With ϵ=w^{7/2}, s=w², (b) follows, since there are ≤ 4𝗁^{-4000} pairs (Σ,Σ′) and 4𝗁^{-4000}w^{2ω₁} ≤ w^{ω₁}. ∎

**Lemma 1.5.** *Let 𝗓 ∈ B₀ and 0<ϵ ≤ w⁸. Consider the Σ ∈ Gr(p+3,d+2) with 𝗓 ∈ Σ^{[ϵ]} and*

(1.10) μ{y: |y−𝗓| ≥ c₂/5, (y,𝗓) *is w-free*, y ∈ Σ^{[ϵ]}} ≥ 𝗁^{100}.

(a) *A set of such Σ with mutual distances ≥ ϵ^{1/2} has ≤ 2𝗁^{-100} elements. We fix a maximal one, 𝔖_ϵ(𝗓).* (b) *The set of all y such that |y−𝗓| ≥ c₂/5, (y,𝗓) is w-free, and y ∈ Σ^{[ϵ^{2/5}]}∩Σ′^{[ϵ^{2/5}]} for two elements Σ,Σ′ of 𝔖_ϵ(𝗓) with d(Σ,Σ′) ≥ ϵ^{1/4} has measure ≤ w^{ω₁/2}.*

*Proof.* As before, Σ^{[ϵ]}∩Σ′^{[ϵ]} ⊂ L^{[3ϵ^{1/2}]}, and Σ^{[ϵ^{2/5}]}∩Σ′^{[ϵ^{2/5}]} ⊂ L^{[3ϵ^{3/20}]} ⊂ L^{[w/2]} in (b), with L ∈ Gr(p+2,d+2). These sets contain 𝗓. So by (1.7) the y in question have measure <w^{ω₁} for each pair Σ,Σ′. As w^{ω₁} ≤ 𝗁^{200}/16, (a) follows as before; in (b) there are ≤ 4𝗁^{-200} pairs, and 4𝗁^{-200}w^{ω₁} ≤ w^{ω₁/2}. ∎

By symmetry the same holds with x in the place of y (the pair (𝗓,x) is w-free).

**1.6 Comparison of two levels.**

**Lemma 1.6.** *Let w be small and w⁺=w^{4/5}. The set of all pairs (y,x), |x−y| ≥ c₂/5, such that y,x ∈ L^{[3w]} for some L ∈ H_w∖H_{w⁺} has (μ×μ)-measure ≤ 2(w⁺)^{3ω₁/4}.*

*Proof.* As in Lemma 1.3(a), a maximal subset 𝓛′ of H_w with mutual distances ≥ w^{9/10} has ≤ 2w^{-ω₁} elements, since C(w/w^{9/10})^β ≤ w^{2ω₁}/16. Let L₀ ∈ 𝓛′, and suppose that there is L ∈ H_w∖H_{w⁺} with d(L,L₀) ≤ w^{9/10}. As L ∈ H_w, the set L^{[2w]} contains two points with distance ≥ c₂/6; so L ∉ H_{w⁺} means μ(L^{[w⁺]})<(w⁺)^{ω₁}. If L₁ ∈ H_w, d(L₁,L₀) ≤ w^{9/10}, then L₁^{[3w]} ⊂ L^{[Cw^{9/10}]} ⊂ L^{[w⁺]}. So the pairs that belong to such L₁ have a measure ≤ (w⁺)^{2ω₁}. The sum over L₀ is ≤ 2w^{-ω₁}(w⁺)^{2ω₁}=2(w⁺)^{3ω₁/4}. ∎

## 2. A multilinear inverse theorem

In this section d ≥ 1 is arbitrary, M ≥ 1, ϱ=1/M. (Notation: β is an exponent in Section 1 and a bilinear form in Lemma 2.4; A is 2+⌈(d+2)/ε⌉ in Lemma 2.4 and (5/4)^{25} in 3.1; K is a convex set in 2.3 and a length in 3.1.) Let X₁,…,X_k ∈ CO(d) be independent random matrices, C₀^{-1} ≤ ‖X_j‖ ≤ C₀, with

(2.1) P(|‖X_j‖−t| ≤ ρ) ≤ M^{ε₅}ρ^κ *for* t ∈ R, ρ ∈ [M^{-1},1],

and let ν,P be *arbitrary* probability measures on B(0,C₀) ⊂ R^d;

 𝒥(ν;X₁,…,X_k;P)=∫∫|E e^{iM⟨ξ,X₁⋯X_ku⟩}|dν(ξ)dP(u).

**Theorem 2.1.** *Let κ,ω,ε ∈ (0,1). There are k ∈ N and ε₅,ε₆ ∈ (0,1), depending only on d,κ,ω,ε, such that for every C₀ and all M ≥ M₀(C₀) the following holds. If (2.1) holds and 𝒥(ν;X₁,…,X_k;P) ≥ M^{-ε₆}, then with probability ≥ M^{-ω} there are Borel sets D,D′ ⊂ R^d with ν(D),P(D′) ≥ M^{-ω} and*

(2.2) |⟨ξ−ξ′,X₁⋯X_k(u−u′)⟩| ≤ M^{-1+ε} *for all ξ,ξ′ ∈ D and u,u′ ∈ D′.*

So a sum without cancellation can only come from pairs of sets of large measure which are orthogonal on the scale of the uncertainty principle, up to a factor M^ε, after the random map has been applied. There is no condition on the dimensions of ν and P. The proof uses Steps 1–3 and the beginning of Step 4 of the proof of [E, Proposition 1]; the rest is new.

**Notation.** N(E),Q(ν),□_m are as in [E, §2]: N(E) is the ϱ-covering number, Q(ν)=Σ_mν(□_m)². A *box* is a set B={Σ_iz_ie_i: |z_i| ≤ r_i} with an orthonormal basis (e_i) and numbers r_i ∈ [ϱ,C]; tB={tz: z ∈ B}. We have N(B) ≍ ∏(r_i/ϱ), and gB is a box for g ∈ CO(d) (up to a constant factor of the r_i, if ‖g‖^{±1} ≤ C). For a linear map H and boxes B,B̃ let |H|\_{B,B̃}=max{|⟨ζ,Hu⟩|: ζ ∈ B, u ∈ B̃}.

**2.1 One side.**

**Lemma 2.2.** *Let κ,ε₁ ∈ (0,1). There are k₁ ∈ N and ε₅,ε₆ ∈ (0,1), depending only on d,κ,ε₁, such that for k ≥ k₁+1 and M ≥ M₀(C₀,k): if (2.1) holds and 𝒥(ν;X₁,…,X_k;P) ≥ M^{-ε₆}, then there are i ∈ {1,…,k₁}, a box B, a point ξ₁ and a probability measure ν^♮ on ξ₁+B with*
 (a) Q(ν^♮) ≤ ϱ^{-ε₁}N(B)^{-1}, (b) 𝒥(ν^♮;X_{i+1},…,X_k;P) ≥ ϱ^{ε₁},
 (c) E sup_ζν{ξ: (X₁⋯X_i)^Tξ ∈ ζ+B} ≥ ϱ^{ε₁}.

*Proof.* Let ε₀=ε₁/(4d), let s,ε₄ be the numbers of [E, (T6)] for κ,ε₀, ε₅=ε₄, and let ε₃>0 be small, depending on d,κ,ε₁; k₁=⌈(d+1)/ε₃⌉. A ⪅ B means A ≤ ϱ^{-C\*ε₃}B for small ϱ, where C\* depends only on d,κ,ε₁, not on ε₃; A ≈ B means A ⪅ B ⪅ A.

*Step 1: a sequence of measures.* Let ν₀=ν. If ν_j is defined, let J_j=𝒥(ν_j;X_{j+1},…,X_k;P), let ν_j′ be the law of X_{j+1}^Tξ, ξ ∼ ν_j, and

 Φ_{j+1}(ζ)=∫|E e^{iM⟨ζ,X_{j+2}⋯X_ku⟩}|dP(u) ≤ 1, G_{j+1}={ζ: Φ_{j+1}(ζ) ≥ J_j/2}.

As J_j ≤ ∫Φ_{j+1}dν_j′, ν_j′(G_{j+1}) ≥ J_j/2. Let ν_j^♭ be the normalised restriction of ν_j′ to G_{j+1}, and ν_{j+1}=ν_j^♭∗ν̌_j^♭. By [D3, Lemma 8(ii)] (valid in every dimension) J_{j+1} ≥ (∫Φ_{j+1}dν_j^♭)² ≥ J_j²/4. So, if ε₆ is small enough in terms of k₁ and ε₃, J_j ≥ 2ϱ^{ε₃/k₁} for 0 ≤ j ≤ k₁. Moreover ν_j^♭ ≤ (2/J_j)ν_j′, and with [E, (2.2)]

 Q(ν_{j+1}) ≤ CQ(ν_j^♭) ≤ C(2/J_j)²Q(ν_j′) ≤ Cϱ^{-2ε₃}Q(ν_j).

Since Q(ν_{k₁}) ≥ cϱ^d, there is j ∈ {0,…,k₁−1} with Q(ν_{j+1}) ≥ ϱ^{ε₃}Q(ν_j). We fix it; then Q(ν_j) ≈ Q(ν_j^♭) ≈ Q(ν_{j+1}). Let q=Q(ν_j^♭), and let θ be the law of X_{j+1}^T.

*Step 2: a set with small sums.* We apply Step 1 of the proof of [E, Proposition 1] to ν_j^♭ and ν_{j+1}=ν_j^♭∗ν̌_j^♭. It gives a union 𝖠′ of cubes □_m with

(2.3) N(𝖠′) ≈ q^{-1}, N(𝖠′±𝖠′) ⪅ N(𝖠′), ν_j^♭(□_m) ⪆ q *for the cubes □_m of 𝖠′,* ν_j^♭(𝖠′) ≈ 1.

As ν_j′ ≥ ½J_jν_j^♭, also ν_j′(𝖠′)=∫ν_j(g^{-1}𝖠′)dθ(g) ⪆ 1. Step 2 there (which uses Q(ν_j) ⪅ q) gives g₀ and a Borel set 𝒢₂ with θ(𝒢₂) ⪆ 1, such that N(𝖠+g^{-1}g₀𝖠) ⪅ N(𝖠) for g ∈ 𝒢₂, where 𝖠=g₀^{-1}𝖠′. If ε₃ is small, θ(𝒢₂) ≥ ϱ^{ε₄}, and Step 3 there gives N(𝖠+t𝖠) ⪅ N(𝖠) for 0 ≤ t ≤ ϱ^{ε₀}. (The non-concentration of ν₀ is not used in these steps.)

*Step 3: a box.* Let 𝖠_ϱ be a maximal ϱ-separated subset of 𝖠, N₁=#𝖠_ϱ ≈ N(𝖠). As at the beginning of Step 4 in [E] there is 𝒫 ⊂ 𝖠_ϱ², #𝒫 ⪆ N₁², such that for (a,b) ∈ 𝒫 the set 𝖳(a,b) of all t ∈ [0,ϱ^{ε₀}] with t(a−b) ∈ 𝖠_ϱ−𝖠_ϱ+B(0,2ϱ) has Lebesgue measure ⪆ ϱ^{ε₀}. *We choose the differences as large as possible:* let (a₁,b₁) ∈ 𝒫 be such that y₁=a₁−b₁ has maximal length r₁, and if y₁,…,y_{i−1} are chosen, choose (a_i,b_i) ∈ 𝒫 such that y_i=a_i−b_i has the largest possible distance r_i from span(y₁,…,y_{i−1}). We stop with y₁,…,y_{p′} when the next distance would be ≤ ϱ (or when p′=d), and put r_i=ϱ for p′<i ≤ d. (If already |a−b| ≤ ϱ for all (a,b) ∈ 𝒫, then p′=0.) Let e₁,…,e_d be an orthonormal basis such that e₁,…,e_i span the same space as y₁,…,y_i for i ≤ p′. By the choice of the y_i we have r₁ ≥ r₂ ≥ ⋯, and |⟨a−b,e_i⟩| ≤ r_i for all i and all (a,b) ∈ 𝒫. *So a−b ∈ B₁:={Σz_ie_i: |z_i| ≤ r_i} for (a,b) ∈ 𝒫.* The set

 𝖸={Σ_{i ≤ p′}t_iy_i: t_i ∈ 𝖳(a_i,b_i)} ⊂ p′𝖠−p′𝖠+B(0,2dϱ)

has p′-dimensional measure |y₁∧⋯∧y_{p′}|∏|𝖳(a_i,b_i)| ⪆ ϱ^{dε₀}∏_{i ≤ p′}r_i, so N(𝖸) ⪆ ϱ^{dε₀}N(B₁). By the Plünnecke–Ruzsa inequality N(𝖸) ⪅ N(𝖠). Hence

(2.4) N(B₁) ⪅ ϱ^{-dε₀}q^{-1}.

As #𝒫 ⪆ N₁², there is b with (a,b) ∈ 𝒫 for ⪆ N₁ points a, so N(𝖠∩(b+B₁)) ⪆ N(𝖠). We apply g₀: with a suitable constant C, the box B=Cg₀B₁ and ξ₁=g₀b, the cubes of 𝖠′ that are contained in ξ₁+B have the number ⪆ q^{-1}. Let 𝖠″ be their union. By (2.3) ν_j^♭(𝖠″) ⪆ 1. Let ν^♮ be the normalised restriction of ν_j^♭ to 𝖠″, and i=j+1. Then Q(ν^♮) ⪅ q ⪅ ϱ^{-dε₀}N(B)^{-1}, which is (a) for small ε₃. All points of the support of ν_j^♭ are (almost surely) in G_{j+1}; so 𝒥(ν^♮;X_{i+1},…,X_k;P)=∫Φ_{j+1}dν^♮ ≥ J_j/2, and (b) holds.

*Step 4: descent.* For 0 ≤ l ≤ j let a_l(g)=sup_ζν_l{ξ: gξ ∈ ζ+B}. We have 1 ⪅ ν_j′(ξ₁+B) ≤ E a_j(X_{j+1}^T). For l ≥ 1, ν_l=ν_{l−1}^♭∗ν̌_{l−1}^♭ and ν_{l−1}^♭ ≤ (2/J_{l−1})ν_{l−1}′, so

 a_l(g) ≤ sup_ζν_{l−1}^♭{ξ: gξ ∈ ζ+B} ≤ (2/J_{l−1})sup_ζE ν_{l−1}{ξ: gX_l^Tξ ∈ ζ+B} ≤ ϱ^{-ε₃/k₁}E a_{l−1}(gX_l^T).

As j ≤ k₁, 1 ⪅ ϱ^{-ε₃}E a₀(X_{j+1}^T⋯X₁^T), and this is (c) for small ε₃. (The suprema may be taken over a countable dense set of ζ if B is replaced by 2B; so there is no problem with measurability.) ∎

**2.2 Two boxes.**

**Lemma 2.3.** *Let B,B̃ be boxes, ν^♮,P^♮ probability measures on ξ₁+B and u₁+B̃ (|ξ₁|,|u₁| ≤ C) with Q(ν^♮) ≤ ϱ^{-e}N(B)^{-1}, Q(P^♮) ≤ ϱ^{-e}N(B̃)^{-1}, and H ∈ M_d, ‖H‖ ≤ C. Then* |∫∫e^{iM⟨ζ,Hu⟩}dν^♮(ζ)dP^♮(u)| ≤ C′ϱ^{-e}(1+M|H|\_{B,B̃})^{-1/2}.

*Proof.* As in [D3, proof of Lemma 9] the integral is ∫∫e^{iM⟨ζ,Hu⟩}F₁(ζ)F₂(u)dζdu, where F₁=ν^♮∗φ_ϱ up to a bounded factor that depends only on ζ, |F₂| ≤ 2P^♮∗φ_ϱ, supp F₁ ⊂ ξ₁+CB, supp F₂ ⊂ u₁+CB̃, and ‖F₁‖₂² ≤ Cϱ^{-d}Q(ν^♮) ≤ Cϱ^{-e}/|B|, ‖F₂‖₂² ≤ Cϱ^{-e}/|B̃|; |B| is the volume. Let e_i,r_i and f_l,s_l be the axes and the lengths of B and B̃, ζ=ξ₁+Σz_ie_i, u=u₁+Σt_lf_l. The phase is M(Σ_{i,l}h_{il}z_it_l+a(z)+b(t)), h_{il}=⟨e_i,Hf_l⟩. Choose (i,l) such that m=|h_{il}|r_is_l is maximal; then m ≥ d^{-2}|H|\_{B,B̃}. For fixed values of the other coordinates the kernel in (z_i,t_l) is e^{iMh_{il}z_it_l} times functions of absolute value 1 of z_i and of t_l; its norm L²([−Cs_l,Cs_l]) → L²([−Cr_i,Cr_i]) is ≤ C min((r_is_l)^{1/2},(M|h_{il}|)^{-1/2}) by Plancherel's theorem. By the Cauchy–Schwarz inequality in the other coordinates the integral is ≤ C(|B||B̃|)^{1/2}(1+Mm)^{-1/2}‖F₁‖₂‖F₂‖₂. ∎

**2.3 The box lemma.** A *body* is a convex set Z=−Z ⊂ R^d with B(0,ϱ) ⊂ Z ⊂ B(0,C). |Z| is the volume, tZ={tz}. We use two facts, with constants that depend only on d.

(2.5) *If K ⊂ Z are convex, symmetric, with interior, then Z ⊂ C_d(|Z|/|K|)K.* (By John's theorem there is an ellipsoid 𝓔 with 𝓔 ⊂ K ⊂ √d𝓔. In coordinates in which 𝓔 is the unit ball, z ∈ Z implies that Z contains the convex hull of 𝓔 and ±z, so |z||𝓔| ≤ C_d|Z|.)

(2.6) *If h ∈ CO(d), Z is a body, L ≥ 1, hZ ⊂ LZ and |1−‖h‖| ≥ ρ₀, then (1−h)^{-1}Z ⊂ C_d(L+1)^{d+1}ρ₀^{-d}Z.* (|(1−h)z| ≥ |1−‖h‖||z|, so |det(1−h)| ≥ ρ₀^d. The set (1−h)Z is contained in (L+1)Z and has volume ≥ ρ₀^d|Z|. By (2.5) (L+1)Z ⊂ C_d(L+1)^dρ₀^{-d}(1−h)Z.)

**Lemma 2.4.** *Let κ,ε′ ∈ (0,1). There are ℓ ∈ N and e,ε₅ ∈ (0,1), depending only on d,κ,ε′, such that for every C₀ and all M ≥ M₀(C₀) the following holds. Let X₁,…,X_ℓ be as above with (2.1), let B,B̃ be boxes, β a bilinear form on R^d, and suppose that |⟨ζ,X₁⋯X_ℓu⟩−β(ζ,u)| ≤ ϱ^{1−e} for all ζ ∈ B, u ∈ B̃ holds with probability ≥ ϱ^e. Then |X₁⋯X_ℓ|\_{B,B̃} ≤ ϱ^{1−ε′} with probability ≥ ϱ^{ε′}.*

*Proof.* Let ε₃=ε′/(40(d+1)), ℓ=⌈(2d+2)/ε₃⌉, ε=ε₃², A=2+⌈(d+2)/ε⌉; e>0 and ε₅>0 are so small that 4A^ℓe ≤ κε₃ and ε₅ ≤ κε₃. Constants C may depend on C₀, d, ℓ, A; ϱ is small. Let g_i=X_i^T, G_i=g_i⋯g₁, G₀=1, Y_i=X_{i+1}⋯X_ℓ, Y_ℓ=1; so ⟨ζ,X₁⋯X_ℓu⟩=⟨G_iζ,Y_iu⟩. For Y ∈ CO(d) let Z(Y)={z: |⟨z,Yu⟩| ≤ ϱ for u ∈ B̃}∩B(0,C). Then Z(g^TY)=g^{-1}Z(Y) up to the truncation. We write G ∈ c+Hom(B,Z) if (G−c)B ⊂ Z (G,c ∈ M_d). In the definitions of Z(Y), K^{(0)} and Z_i, B(0,C) is one fixed ball B(0,R₀), R₀=R₀(C₀,ℓ,d), with |G_iζ|,|Y_iu| ≤ R₀/4 for ζ ∈ B, u ∈ B̃.

*Construction.* For i=ℓ,ℓ−1,…,0 we construct a body Z_i, a matrix c_i, a set 𝒢_i of values of (X₁,…,X_i) and a set 𝒴_i of values of (X_{i+1},…,X_ℓ), both of probability ≥ ϱ^{a_i}, a_i=2A^{ℓ−i}e, such that

(2.7) G_i ∈ c_i+Hom(B,Z_i) *on* 𝒢_i, Z_i ⊂ ϱ^{-e_i}Z(Y_i) *for* (X_{i+1},…,X_ℓ) ∈ 𝒴_i, e_i=2e+2(ℓ−i)ε.

(𝒢₀ and 𝒴_ℓ consist of one point, the empty word.) For i=ℓ let 𝒢_ℓ be the event of the hypothesis, c_ℓ one value of G_ℓ on it, and Z_ℓ=(2ϱ^{-e}Z(1)+B(0,ϱ))∩B(0,C).

Suppose that everything is constructed for i+1. For g ∈ CO(d) let 𝒢(g) be the set of all (X₁,…,X_i) with (X₁,…,X_i,g^T) ∈ 𝒢_{i+1}. The set 𝒢^{(0)} of all (X₁,…,X_i) with P(g_{i+1}: (X₁,…,X_i) ∈ 𝒢(g_{i+1})) ≥ ½ϱ^{a_{i+1}} has probability ≥ ½ϱ^{a_{i+1}}. Let K^{(0)}=B(0,C). Suppose that 𝒢^{(m)} ⊂ 𝒢^{(0)} with P(𝒢^{(m)})>0 and a convex symmetric set K^{(m)} are constructed. By Fubini's theorem

 𝖦^{(m)}={g: P(𝒢^{(m)}∩𝒢(g)) ≥ ¼ϱ^{a_{i+1}}P(𝒢^{(m)})} *satisfies* P(g_{i+1} ∈ 𝖦^{(m)}) ≥ ¼ϱ^{a_{i+1}}.

If |K^{(m)}∩g^{-1}Z_{i+1}|<ϱ^ε|K^{(m)}| for some g ∈ 𝖦^{(m)}, we choose such a g, and put 𝒢^{(m+1)}=𝒢^{(m)}∩𝒢(g), K^{(m+1)}=K^{(m)}∩g^{-1}Z_{i+1}. Otherwise we stop. As all K^{(m)} contain B(0,cϱ), we stop at some m ≤ (d+1)/ε. If m=0, we do one more step with an arbitrary g ∈ 𝖦^{(0)} and then continue with the same rule; so m ≥ 1 at the end, and m ≤ (d+1)/ε+1. For these final objects let 𝒢_i=𝒢^{(m)}, 𝖦_i=𝖦^{(m)}, Z_i=(2K^{(m)}+B(0,ϱ))∩B(0,C), c_i one of the values of G_i on 𝒢_i, and

 𝒴_i={(X_{i+1},…,X_ℓ): X_{i+1}^T ∈ 𝖦_i, (X_{i+2},…,X_ℓ) ∈ 𝒴_{i+1}}.

If (X₁,…,X_i) ∈ 𝒢(g), then G_i ∈ g^{-1}c_{i+1}+Hom(B,g^{-1}Z_{i+1}). So two values of G_i on 𝒢_i differ by an element of Hom(B,2K^{(m)}): this is the first part of (2.7). For g ∈ 𝖦_i we have |K^{(m)}∩g^{-1}Z_{i+1}| ≥ ϱ^ε|K^{(m)}|, so K^{(m)} ⊂ Cϱ^{-ε}g^{-1}Z_{i+1} by (2.5), and

(2.8) gZ_i ⊂ Cϱ^{-ε}Z_{i+1} *for all* g ∈ 𝖦_i.

Hence Z_i ⊂ Cϱ^{-ε-e_{i+1}}g^{-1}Z(Y_{i+1}), and this gives the second part of (2.7). The probabilities are ≥ (¼ϱ^{a_{i+1}})^m·½ϱ^{a_{i+1}} and ≥ ¼ϱ^{2a_{i+1}}; so they are ≥ ϱ^{a_i} for small ϱ. By construction also

(2.9) |Z_i| ≤ C|Z_{i+1}|, *and for every g ∈ 𝖦_i there is a value G of G_i on 𝒢_i with gG ∈ c_{i+1}+Hom(B,Z_{i+1})*.

(The inequality |Z_i| ≤ C|Z_{i+1}|, and with it the extra step for m=0, is not used below.)

*A stable step.* As cϱ^d ≤ |Z_i| ≤ C and ℓε₃ ≥ 2d+2, there is i<ℓ with |Z_{i+1}| ≤ ϱ^{-ε₃}|Z_i|. We fix it and write Z=Z_i, Z⁺=Z_{i+1}, L=ϱ^{-3ε₃}. Let g ∈ 𝖦_i. By (2.8) the set K=Z∩g^{-1}Z⁺ contains cϱ^εZ, so |K| ≥ cϱ^{dε+ε₃}|Z⁺|, and by (2.5), applied to K ⊂ g^{-1}Z⁺ (note dε ≤ ε₃/40),

(2.10) g^{-1}Z⁺ ⊂ LZ, gZ ⊂ LZ⁺ *for g ∈ 𝖦_i.*

*The constant.* Let G_\*=c_i. By (2.9), (2.7) and (2.10) gG_\* ∈ c_{i+1}+Hom(B,Z⁺+gZ) ⊂ c_{i+1}+Hom(B,2LZ⁺) for g ∈ 𝖦_i. For g,g′ ∈ 𝖦_i and h=g^{-1}g′ we get (1−h)G_\*=g^{-1}(gG_\*−g′G_\*) ∈ Hom(B,4Lg^{-1}Z⁺) ⊂ Hom(B,4L²Z) and hZ ⊂ Lg^{-1}Z⁺ ⊂ L²Z. By (2.1) P(|‖g_{i+1}‖−t| ≤ ρ₁) ≤ ϱ^{-ε₅}ρ₁^κ<¼ϱ^{a_{i+1}} for all t if ρ₁=ϱ^{3ε₃} (because a_{i+1}+ε₅ ≤ 2κε₃). So there are g,g′ ∈ 𝖦_i with |‖g‖−‖g′‖| ≥ ρ₁, and |1−‖h‖| ≥ cρ₁. By (2.6) G_\* ∈ Hom(B,Z\*), Z\*=C(L²)^{d+1}ρ₁^{-d}L²Z ⊂ ϱ^{-(10d+13)ε₃}Z. By (2.7) G_iB ⊂ 2ϱ^{-(10d+13)ε₃}Z on 𝒢_i and Z ⊂ ϱ^{-e_i}Z(Y_i) on 𝒴_i, where e_i ≤ 2e+2ℓε ≤ (4d+8)ε₃. So |⟨G_iζ,Y_iu⟩| ≤ 2ϱ^{1−(14d+21)ε₃} ≤ ϱ^{1−ε′} for ζ ∈ B, u ∈ B̃, if (X₁,…,X_i) ∈ 𝒢_i and (X_{i+1},…,X_ℓ) ∈ 𝒴_i. These two events are independent, and the probability of their intersection is ≥ ϱ^{2a₀} ≥ ϱ^{ε′}. ∎

*Remark.* `AUDIT-A-GAP-EVEN-DIMENSIONS.md`, Section 4.2, contains a shorter proof of Lemma 2.4, without the matrices c_i and without the inner loop. Section 4.3 there contains an example which shows that for d ≥ 2 the lemma is false with ℓ=d−1 factors, and Theorem 2.1 with k=d−1; so the number of factors has to grow with d. (*Added on 31 December 2026:* this example has κ=½. If s∈[0,1] has the law for which (1+s²)^{1/2} is uniform on [1,√2], it works for every κ<1, and so does the example in `AUDIT-A-GAP-DIMENSION-FOUR.md`, Section 6.) (Another derivation is in `AUDIT-A-GAP-DIMENSION-FOUR.md`, Section 5. Section 2 of `NOTE-GAP-DIMENSION-FOUR.md` is the same as this section, up to the wording of some corrections.)

**2.4 Proof of Theorem 2.1.** Let ℓ,e,ε₅ be the numbers of Lemma 2.4 for κ and ε′=min(ε,ω)/4, let e₂=e/10, let k₁^{(2)},ε₅^{(2)},ε₆^{(2)} be the numbers of Lemma 2.2 for ε₁=min(e₂,ω/4), and k₁^{(1)},ε₅^{(1)},ε₆^{(1)} those of Lemma 2.2 for ε₁=min(e₂,ω/4,ε₆^{(2)}). Let k=k₁^{(1)}+k₁^{(2)}+ℓ+1, ε₆=ε₆^{(1)}, and let ε₅ be half of the smallest of the three numbers. Below, Lemmas 2.2–2.4 are applied with a constant C₀′=C₀′(C₀,k) in the place of C₀: ν^♮ lives on a ball of radius C(C₀,k), and a product of several X_j has its norm in [C₀^{-k},C₀^k]. This is allowed, because k₁, ℓ, e, ε₅, ε₆ do not depend on C₀; only M₀ changes. Suppose that 𝒥(ν;X₁,…,X_k;P) ≥ M^{-ε₆}. Lemma 2.2 gives i ≤ k₁^{(1)}, a box B and ν^♮ on ξ₁+B with (a), (b), (c). By transposition

 𝒥(P;X_k^T,…,X_{i+1}^T;ν^♮)=𝒥(ν^♮;X_{i+1},…,X_k;P) ≥ ϱ^{ε₆^{(2)}},

and k−i ≥ k₁^{(2)}+ℓ+1. So Lemma 2.2 gives i′ ≤ k₁^{(2)}, a box B̃ and P^♮ on u₁+B̃ with Q(P^♮) ≤ ϱ^{-e₂}N(B̃)^{-1}, 𝒥(ν^♮;X_{i+1},…,X_{k−i′};P^♮) ≥ ϱ^{e₂} and E sup_ζP{u: X_{k−i′+1}⋯X_ku ∈ ζ+B̃} ≥ ϱ^{ω/4}. Let X=X_{i+1}⋯X_{k−i′} and let X′ be an independent copy of X. By the Cauchy–Schwarz inequality in (ζ,u)

 ϱ^{2e₂} ≤ 𝒥(ν^♮;X_{i+1},…,X_{k−i′};P^♮)² ≤ E|∫∫e^{iM⟨ζ,(X−X′)u⟩}dν^♮dP^♮|.

By Lemma 2.3 the integrand is ≤ Cϱ^{-e₂+3.5e₂} if |X−X′|\_{B,B̃} ≥ ϱ^{1−7e₂}; so |X−X′|\_{B,B̃} ≤ ϱ^{1−7e₂} with probability ≥ ½ϱ^{2e₂}, and there is a fixed X_\* such that |X−X_\*|\_{B,B̃} ≤ ϱ^{1−e} with probability ≥ ϱ^e. The product X has k−i−i′ ≥ ℓ+1 factors; we combine superfluous factors into one factor (this is allowed, because (2.1) is preserved, up to a constant, if a factor is multiplied by an independent random conformal matrix of norm in [C₀^{-1},C₀]; the constant is absorbed by the choice of ε₅). Lemma 2.4 gives |X|\_{B,B̃} ≤ ϱ^{1−ε′} with probability ≥ ϱ^{ε′}. Let D={ξ: (X₁⋯X_i)^Tξ ∈ ζ+B}, D′={u: X_{k−i′+1}⋯X_ku ∈ ζ′+B̃}, with ζ a Borel function of (X₁,…,X_i) and ζ′ one of (X_{k−i′+1},…,X_k) such that ν(D),P(D′) are at least half of the suprema. The three events ν(D) ≥ ¼ϱ^{ω/4}, |X|\_{B,B̃} ≤ ϱ^{1−ε′}, P(D′) ≥ ¼ϱ^{ω/4} are independent, and have probabilities ≥ ¼ϱ^{ω/4}, ≥ ϱ^{ω/4}, ≥ ¼ϱ^{ω/4}. If they occur, then for ξ,ξ′ ∈ D, u,u′ ∈ D′ the vectors (X₁⋯X_i)^T(ξ−ξ′) and X_{k−i′+1}⋯X_k(u−u′) lie in 2B and 2B̃, and so |⟨ξ−ξ′,X₁⋯X_k(u−u′)⟩| ≤ 4ϱ^{1−ε′} ≤ ϱ^{1−ε}. ∎

## 3. Constants, paths, bilinear forms, bad windows

**3.1 The constants.** We choose, in this order and depending *only on d and β*:

- ω₁=10^{-6}β/p (as in Section 1); κ₁ ∈ (0,1), the exponent of [C, Proposition 3] for d and δ₀=β;
- A=(5/4)^{25} (so 264<A<265), b₁=10^{-5}, b₀=b₁/A, ω=10^{-5}b₀ω₁/(p+1);
- k ∈ N and ε₅,ε₆ ∈ (0,1) from Theorem 2.1 for d, κ=κ₁, this ω and ε=¼; c_\*=min(ε₅,ε₆,ω)/8;
- N₀ ∈ N such that K_S:=N₀/(10⁴k), K:=K_S/(10⁷k) and K/1000 are integers and K ≥ 200/ω.

Let T be large and r=T^{-1/N₀}. We work on two scales. A *scale* is one of the numbers K_\* ∈ {K,K_S}; to a scale belong

 ϱ_\*=r^{K_\*}, 𝗁₁=ϱ_\*^{10ω}, 𝗁=𝗁₁^{p+1}, K₈=K_\*/1000, and the *level* w:
 *for K_\*=K:* w=w₁:=ϱ_\*^{b₁}, and besides w₀:=ϱ_\*^{b₀}, so w=w₀^A;
 *for K_\*=K_S:* w=w_S:=w₁^{(5/4)^q}, q the smallest integer with w₁^{(5/4)^q} ≤ ϱ_\*^{b₁}. (Then ϱ_\*^{5b₁/4}<w_S ≤ ϱ_\*^{b₁}.)

In both cases, for large T,

(3.1) w^{ω₁} ≤ 𝗁^{10⁴}, r^{-1000d} ≤ 𝗁^{-1}, r^{K₈} ≤ w^{80}, ϱ_\*^{1/20} ≤ w^{4000}, 𝗁^{-100p/β} ≤ w^{-10^{-4}}; *for K_\*=K also* w₀^{ω₁} ≤ 𝗁^{10⁴}, w^{1/22} ≤ w₀^{12}.

(w^{ω₁} ≤ ϱ_\*^{b₁ω₁}, w₀^{ω₁}=ϱ_\*^{b₀ω₁} and 𝗁^{10⁴}=ϱ_\*^{b₀ω₁}; 10(p+1)ωK ≥ 1000d; w^{80} ≥ ϱ_\*^{100b₁}=ϱ_\*^{1/1000}; w^{4000} ≥ ϱ_\*^{5000b₁}=ϱ_\*^{1/20}; 𝗁^{-100p/β} ≤ w^{-100pω₁/(10⁴β)}=w^{-10^{-8}}; A/22>12.) Constants C (depending on Γ and on the numbers above) satisfy C ≤ 𝗁^{-1} for large T. Further lengths: K₃=100kK, K₄=100K₃, so K_S=1000K₄.

**3.2 Words and paths.** The letters S, the functions ψ_a,w_a, words, and [D3, (4.1)–(4.3)] are as in [D3, 4.2], now for words of length ≤ n:=7N₀. A *path* is a pair (y;𝐞), y ∈ Λ, 𝐞=(e₁,…,e_n) a word, |y−p_{e₁}| ≥ c₂; |𝒬|=r^{nδ}∫#{𝐞: (y;𝐞) ∈ 𝒬}dμ(y) ≤ C for sets of paths. For a scale K_\* and 0 ≤ i ≤ 5N₀ let

 X_i=X_i^\*=p_{e_{i+1}⋯e_{i+K_\*}}, Y_i=Y_i^\*=q_{e_{i−K_\*+1}⋯e_i} (i ≥ K_\*), Y_i=(e₁⋯e_i)^{-1}(y) (i<K_\*).

*The orbit* of the path (y;𝐞) is the sequence of the pairs (y_i,x_i), 0 ≤ i<n,

(3.2) y_i=(e₁⋯e_i)^{-1}(y), x_i=p_{e_{i+1}⋯e_n}; *so* y_{i+1}=e_{i+1}^{-1}(y_i), x_i=e_{i+1}(x_{i+1}).

By [D3, (4.2), (4.4)], for 0 ≤ i<i′<n, i ≤ 5N₀, and large T

(3.3) |y_{i′}−q_{e_{i+1}⋯e_{i′}}|,|x_i−p_{e_{i+1}⋯e_{i′}}| ≤ Cr^{i′−i}, |Y_i−y_i|,|X_i−x_i| ≤ Cϱ_\*,
 |x_i−y_i|,|y_i−p_{e_{i+1}}|,|x_{i+1}−q_{e_{i+1}}| ≥ c₂/3.

*Ranges.* We say that a function on the set of the paths has the *range* (i,i′], if it depends only on the letters e_j with i<j ≤ i′, and, in the case i<0, on these letters and on y. So X_i^\*,Y_i^\* have the ranges (i,i+K_\*] and (i−K_\*,i].

**Lemma 3.1 (counting).** (a) *Let 0 ≤ i ≤ i′ ≤ 5N₀, let 𝐠 be a word of length i′−i and 𝖠 ⊂ B₀×B₀ a Borel set. The set of the paths with e_{i+1}⋯e_{i′}=𝐠 and (y_i,x_{i′}) ∈ 𝖠 has measure ≤ Cr^{(i′−i)δ}(μ×μ)(𝖠′), where 𝖠′ is the C/T-neighbourhood of 𝖠.* (b) *Fix i, 0 ≤ i ≤ 5N₀, and write a path as a pair (l̂,R̂), l̂=(y;e₁,…,e_i), R̂=(e_{i+1},…,e_n). Let 𝗆₁=r^{iδ}Σ_{e₁,…,e_i}μ(dy), 𝗆₂=r^{(n−i)δ}Σ_{e_{i+1},…,e_n}, where the sums run over left and right parts of paths (words; |y−p_{e₁}| ≥ c₂ if i ≥ 1). Then |·| is the restriction of 𝗆₁⊗𝗆₂ to the pairs that form a path; 𝗆₁(1),𝗆₂(1) ≤ C, 𝗆₁{y_i ∈ A} ≤ Cμ(A), 𝗆₂{x_i ∈ A} ≤ Cμ(A^{(C/T)}).*

*Proof.* This is the proof of [D3, Lemma 14]. By [D3, (1.1)] ∫1[(e₁⋯e_i)^{-1}y ∈ A,|y−p_{e₁}| ≥ c₂]dμ(y)=∫_A1[…]|l′(z)|^δdμ(z), l=e₁⋯e_i, |l′(z)| ≤ Cr^{-i}, |z−q_l| ≤ Cr^i, and for given z there are ≤ C such words l. This gives the claims for 𝗆₁. The number of the words R=(e_{i′+1},…,e_n) with p_R ∈ A is ≤ Cr^{-(n−i′)δ}μ(A^{(C/T)}) by [D3, (4.3)], since r^{n−i′} ≤ T^{-2}. For general 𝖠 use Fubini's theorem. ∎

(The neighbourhoods play no role below: the sets that we use are neighbourhoods of subspaces of a width ≥ ϱ_\*^{1/2}, and we enlarge the constants; for w-free pairs see 5.6 and, in Lemma 5.6, (4.4).)

**3.3 Bilinear forms.** A *window* is a pair (u,v), 0 ≤ u<v ≤ 4N₀, v−u ≥ N₀/2. We write 𝐞=(l,𝐦,R), l=(e₁,…,e_u), 𝐦=(e_{u+1},…,e_v), R=(e_{v+1},…,e_n). A set 𝒬 of paths is *admissible* for (u,v), if it has the form 𝒬={(y;l,𝐦,R): (y,l,𝐦) ∈ 𝒬^-, (𝐦,R) ∈ 𝒬^+}. Then we put, as in [D3, 4.5],

 Y(𝐦)={l^{-1}(y): (y,l,𝐦) ∈ 𝒬^-}, X(𝐦)={x ∈ Λ: |x−p_R| ≤ C₃r^{n−v} *for some R with* (𝐦,R) ∈ 𝒬^+},

(3.4) 𝒮(𝒬;u,v)=sup Σ_𝐦r^{(v−u)δ}|∫∫α_𝐦(y′)β_𝐦(x)e^{2iTλ_𝐦⟨J(y′−p_𝐦),O_𝐦J(x−q_𝐦)⟩}dμ(y′)dμ(x)|,

the supremum over all Borel functions with |α_𝐦| ≤ 1_{Y(𝐦)}, |β_𝐦| ≤ 1_{X(𝐦)}. Here C₃ is the constant C′ of [D3, (4.3)]: for every m ≤ n the balls B(p_R,C₃r^m) of the words R of length m have μ-masses between cr^{mδ} and Cr^{mδ} and bounded overlap. As in [D3, (4.6)]

(3.5) 𝒮(𝒬;u,v) ≤ C|𝒬|.

**Proposition 3.2 (main estimate).** *There is ε\*>0, depending only on d and β, such that for T ≥ T₀(Γ,β) the set of all paths is the disjoint union of ≤ C sets 𝒬 with the following property: there is a window (u,v) with v−u ≥ N₀−3K_S, for which 𝒬 is admissible and 𝒮(𝒬;u,v) ≤ T^{-ε\*}.*

The proof is given in Section 6; the sets 𝒬 are the leaves of a decision tree. In Section 7 Theorem X is deduced from Proposition 3.2.

**3.4 Splittings.** Let (u,v) be a window, K′=N₀−(v−u), 𝖬=r^{-K′}, and suppose that K_\* ≤ K′ ≤ 3K_\* for a scale K_\*. So Tr^{v−u}=𝖬 and ϱ_\*^{-1} ≤ 𝖬 ≤ ϱ_\*^{-3}. A *splitting* consists of k intervals 𝖨_h=(j_h−6K′,j_h] with

(3.6) u+6K′ ≤ j₁−6K′, j_h+6K′ ≤ j_{h+1}−6K′ (1 ≤ h<k), j_k+6K′ ≤ v.

Let b_h be the part of 𝐦 with the letters e_j, j ∈ 𝖨_h; so 𝐦=a₀b₁a₁⋯b_ka_k, where the parts b_h have length 6K′ and the *fixed parts* a₀,…,a_k have lengths ≥ 6K′. Let A=(a₀,…,a_k). A path is described by A and by the k+2 *coordinates* (y,l),b₁,…,b_k,R. *A range (i,i′] is called compatible with the splitting, if it meets at most one of the k+2 sets (−∞,u],𝖨₁,…,𝖨_k,(v,∞).* (Then a function with this range depends only on A and on one of the coordinates.) If 𝒬 is defined by prescribing the values of finitely many functions whose ranges are compatible with a splitting, then 𝒬 is admissible for (u,v): each of these functions depends only on (y,l,𝐦) or only on (𝐦,R), and the same is true of the conditions in the definition of a path.

**Proposition 3.3 (bad windows).** *Let 𝒬 be defined by prescribing the values of functions f₁,…,f_ν whose ranges are compatible with a splitting of the window (u,v), and suppose that 𝒮(𝒬;u,v)>𝖬^{-c_\*}. Let T ≥ T₀(Γ,β), where T₀ does not depend on f₁,…,f_ν. Then there are a set 𝖥 of words 𝐦 of length v−u with r^{(v−u)δ}#𝖥 ≥ 𝗁₁, and for every 𝐦 ∈ 𝖥 sets 𝖣(𝐦) of pairs (y,l) and 𝖣′(𝐦) of words R with*

(3.7) r^{uδ}Σ_l∫1[(y,l) ∈ 𝖣(𝐦)]dμ(y) ≥ 𝗁₁, r^{(n−v)δ}#𝖣′(𝐦) ≥ 𝗁₁,

*such that all (y;l,𝐦,R) with 𝐦 ∈ 𝖥, (y,l) ∈ 𝖣(𝐦), R ∈ 𝖣′(𝐦) are paths on which f₁,…,f_ν have the same values as on 𝒬, and such that for (y,l),(ȳ,l̄) ∈ 𝖣(𝐦), R,R̄ ∈ 𝖣′(𝐦)*

(3.8) |⟨J(y_u−p_𝐦)−J(ȳ_u−p_𝐦),O_𝐦(J(x_v−q_𝐦)−J(x̄_v−q_𝐦))⟩| ≤ ϱ_\*^{1/2},

*where y_u=l^{-1}(y), ȳ_u=l̄^{-1}(ȳ), x_v=p_R, x̄_v=p_{R̄}.*

*Proof.* We follow [D3, 6.1–6.4]. *Projections of 𝒬.* For given A let 𝖯_A^-, 𝓑_h(A), 𝖯_A^+ be the sets of the values of the coordinates (y,l), b_h, R of the paths in 𝒬 with this A. *If (y,l) ∈ 𝖯_A^-, b_h ∈ 𝓑_h(A) for all h, and R ∈ 𝖯_A^+, then (y;l,a₀b₁⋯b_ka_k,R) is a path, and f₁,…,f_ν have on it the same values as on 𝒬,* because each of these functions, and each of the conditions |y−p_{e₁}| ≥ c₂, |p_{e_{j+1}}−q_{e_j}| ≥ c₂, depends only on A and on one of the coordinates. (This is the reason for the definition of compatible ranges.) Let Y_A={l^{-1}(y): (y,l) ∈ 𝖯_A^-} and X_A={x ∈ Λ: |x−p_R| ≤ C₃r^{n−v} for some R ∈ 𝖯_A^+}. If Y(𝐦) and X(𝐦) are not empty, then b_h ∈ 𝓑_h(A), Y(𝐦) ⊂ Y_A, X(𝐦) ⊂ X_A.

*Linearisation and Cauchy–Schwarz.* Let 𝓑_h be the set of the words b of length 6K′ with |p_b−q_{a_{h−1}}|,|q_b−p_{a_h}| ≥ c₂/2, τ=𝖬^{-6}=r^{6K′}, P_h(A)=#𝓑_h(A)/#𝓑_h, and let 𝖤_A be the average over ∏𝓑_h(A). By [D3, (6.1)] Σ_Ar^{|A|δ} ≤ C and Σ_𝐦r^{(v−u)δ}G(𝐦) ≤ CΣ_Ar^{|A|δ}∏_hP_h(A)·𝖤_AG for functions G ≥ 0 that vanish unless b_h ∈ 𝓑_h(A) for all h. With

 X_h=O_{a_{h−1}}Z(b_h;q_{a_{h−1}},p_{a_h}) ∈ CO(d), Z(b;y,x)=τ^{-1}λ_b|p_b−y|^{-2}|q_b−x|^{-2}R_{p_b−y}O_bR_{q_b−x}, σ_A=τ^kλ_{a₀}⋯λ_{a_k},

we have C^{-1} ≤ ‖X_h‖ ≤ C and, as all parts have lengths ≥ 6K′,

(3.9) λ_𝐦O_𝐦=σ_A(X₁⋯X_kO_{a_k}+O(τ)), |p_𝐦−p_{a₀}|,|q_𝐦−q_{a_k}| ≤ Cτ, t_A:=2Tσ_A/𝖬 ∈ [C^{-1},C].

Let ξ=J(y′−p_{a₀}) for y′ ∈ Y_A, 𝗎=t_AO_{a_k}J(x−q_{a_k}) for x ∈ X_A, let P_A,ν_A be the laws of ξ and 𝗎 under the normalised restrictions of μ to Y_A and X_A, and P_A⁰=P_A∗P̌_A, ν_A⁰=ν_A∗ν̌_A. The Cauchy–Schwarz inequality gives, as in [D3, (6.4), (6.5)],

(3.10) 𝒮(𝒬;u,v) ≤ C𝖬τ+CΣ_Ar^{|A|δ}∏_hP_h(A)μ(Y_A)μ(X_A)𝒥_A^{1/4}, 𝒥_A=𝒥(P_A⁰;X₁,…,X_k;ν_A⁰),

where the b_h are independent and uniformly distributed on the sets 𝓑_h(A), and 𝒥 is formed with 𝖬 in the place of M.

*Use of Theorem 2.1.* Let 𝒜 be the set of the A with 𝒥_A ≥ 𝖬^{-ε₆}, P_h(A) ≥ 𝖬^{-ε₅/2} for all h, and μ(Y_A),μ(X_A) ≥ 𝖬^{-ω}. The other A contribute at most C(𝖬^{-ε₆/4}+𝖬^{-ε₅/2}+𝖬^{-ω}) to (3.10). So 𝒮(𝒬;u,v)>𝖬^{-c_\*} implies Σ_{A ∈ 𝒜}r^{|A|δ}∏_hP_h(A) ≥ 𝖬^{-ω}. Let A ∈ 𝒜. By [C, Proposition 3] with c₁=c₂/2, δ₀=β, the number of the b ∈ 𝓑_h with |‖X_h‖−t| ≤ ρ is ≤ Cρ^{κ₁}#𝓑_h for 𝖬^{-1}=τ^{1/6} ≤ ρ ≤ 1. (That proposition counts elements of Γ, and here we count words; by [D3, (4.3)] every γ ∈ Γ is the product of ≤ C weak words of a given length.) So P(|‖X_h‖−t| ≤ ρ) ≤ CP_h(A)^{-1}ρ^{κ₁} ≤ 𝖬^{ε₅}ρ^{κ₁}, that is (2.1). By Theorem 2.1, with probability ≥ 𝖬^{-ω} there are D,D′ ⊂ R^d with P_A⁰(D),ν_A⁰(D′) ≥ 𝖬^{-ω} and

(3.11) |⟨ζ−ζ′,X₁⋯X_k(z−z′)⟩| ≤ 𝖬^{-3/4} for ζ,ζ′ ∈ D and z,z′ ∈ D′.

As P_A⁰ is the law of ξ−ξ′ with independent ξ,ξ′ ∼ P_A, there is ξ′ with P_A(ξ′+D) ≥ 𝖬^{-ω}; differences of elements of ξ′+D are differences of elements of D. So we may replace D by the set D₁={y′ ∈ Y_A: ξ(y′) ∈ ξ′+D}, μ(D₁) ≥ 𝖬^{-2ω}, and D′ by a set D₁′ ⊂ X_A with μ(D₁′) ≥ 𝖬^{-2ω}. Let 𝖥 be the set of all 𝐦=a₀b₁⋯b_ka_k with A ∈ 𝒜 and (b_h) in this event; for 𝐦 ∈ 𝖥 we fix D₁,D₁′ and put

 𝖣(𝐦)={(y,l) ∈ 𝖯_A^-: l^{-1}(y) ∈ D₁}, 𝖣′(𝐦)={R ∈ 𝖯_A^+: |x−p_R| ≤ C₃r^{n−v} for some x ∈ D₁′}.

As #𝓑_h ≥ cτ^{-δ}, r^{(v−u)δ}#𝖥 ≥ cΣ_{A ∈ 𝒜}r^{|A|δ}∏_hP_h(A)𝖬^{-ω} ≥ c𝖬^{-2ω}. For y′ ∈ D₁ there is (y,l) ∈ 𝖯_A^- with y=l(y′), and |l′(y′)| ≥ cr^{-u}, so r^{uδ}Σ_l∫1_{𝖣(𝐦)}dμ(y) ≥ cμ(D₁). The balls B(p_R,C₃r^{n−v}) with R ∈ 𝖣′(𝐦) cover D₁′ and have masses ≤ Cr^{(n−v)δ}. As 𝖬^{-3ω} ≥ ϱ_\*^{9ω} ≥ C𝗁₁, (3.7) follows. Finally (3.8) follows from (3.11) and (3.9), since σ_A^{-1}λ_𝐦 ∈ [C^{-1},C], 𝖬^{-3/4}+τ ≤ 2ϱ_\*^{3/4} and r^{n−v} ≤ T^{-2}. ∎

*Remark.* The sets 𝖣(𝐦),𝖣′(𝐦) depend on the word 𝐦 in an unknown way. The only information is the size of the sets and (3.8). The blocks b_h of a word 𝐦 ∈ 𝖥 are chosen independently of each other, each one from some path of 𝒬 with the same A. The composed word belongs again to paths of 𝒬, so all functions with compatible ranges have the right values. (This sentence was corrected on 31 December 2026, finding F7 of `AUDIT-PAPER-GAP-ABOVE-OBSTRUCTION-2.md`.)

## 4. Directions along the orbit of a path

In this section K_\* is a scale, w one of its levels (w ∈ {w₀,w₁} for K_\*=K, w=w_S for K_\*=K_S), and 𝗁=ϱ_\*^{10(p+1)ω}. So w^{ω₁} ≤ 𝗁^{10⁴} by (3.1). All sets of paths that occur are Borel sets for fixed words.

**4.1 Planes along the orbit.** Let (y;𝐞) be a path with the orbit (y_i,x_i). A family U=(U_i), U_i ∈ Gr(j,d), with

(4.1) U_i=𝗈(e_{i+1},y_{i+1})U_{i+1} for all i

is called a *j-plane along the orbit*. It is determined by one of its *values* U_i. We call U_i the value at y_i and U_i^x:=R_{x_i−y_i}U_i the value at x_i. By (1.2)

(4.2) U_i^x=𝗈(e_{i+1},x_{i+1})U^x_{i+1}, ẽ_{i+1}𝕊(y_{i+1},x_{i+1};U_{i+1})=𝕊(y_i,x_i;U_i).

*As all these maps are orthogonal, distances of planes along the same orbit, and the relations "U ⊂ U′ up to ϵ", "U ⊥ U′ up to ϵ", do not depend on the time i.* If y_i,x_i ∈ Σ^{[ϵ]}, Σ ∈ Gr(j+2,d+2), let dir_i(Σ) be the plane along the orbit with the value dir(Σ,y_i) at y_i; it is defined up to an error Cϵ. For i<i′ and 𝐠=e_{i+1}⋯e_{i′}

(4.3) d(U_i^x,O_𝐠U_{i′}) ≤ Cr^{i′−i}.

Indeed U_i^x=𝗈(𝐠,x_{i′})U_{i′}^x=O_𝐠R_{x_{i′}−q_𝐠}R_{x_{i′}−y_{i′}}U_{i′}, and |y_{i′}−q_𝐠| ≤ Cr^{i′−i} by (3.3). *So O_𝐠 is the transport from the value at the left end y_{i′} to the value at the right end x_i, and it depends only on the letters between these times.*

**4.2 Free times and pure times.** Let 𝓞 be a set of paths. A time i ∈ [0,5N₀] is called *w-free on 𝓞*, if for no path in 𝓞 there is L ∈ H_w with Y_i^\*,X_i^\* ∈ L^{[w]}, and *w-pure on 𝓞*, if there is such an L for every path in 𝓞. By (3.3) and as ϱ_\* ≤ w³:

(4.4) *if i is w-free on 𝓞, then all pairs (y,x) with |y−y_i|,|x−x_i| ≤ w² are w-free pairs; if i is w-pure on 𝓞, then y_i,x_i ∈ L^{[2w]} for some L ∈ H_w.*

**Lemma 4.1 (the direction of a gap).** *For all paths outside a set of measure ≤ w^{β/20} the following holds for all i, 0 ≤ i ≤ 5N₀ (in the second claim of (a): i+1 ≤ 5N₀).* (a) *If y_i,x_i ∈ L^{[2w]}∩L′^{[2w]}, L,L′ ∈ H_w, then dir_i(L) and dir_i(L′) have distance ≤ Cw^{2/5}. The same holds for L,L′ ∈ H_w with y_i,x_i ∈ L^{[2w]} and y_{i+1},x_{i+1} ∈ L′^{[2w]}, and the p-planes dir_i(L),dir_{i+1}(L′) along the orbit.* (b) *If K_\*=K and y_i,x_i ∈ L^{[2w₀]}∩L′^{[2w₁]}, L ∈ H_{w₀}, L′ ∈ H_{w₁}, then dir_i(L) and dir_i(L′) have distance ≤ Cw₀^{2/5}.* (In (b) the exceptional set has measure ≤ w₀^{β/20}.)

*Proof.* We exclude the paths with y_i ∈ 𝖤_{w,w}, or y_i ∈ 𝖤_{w₀,w₁} (note w₁=w₀^A ≥ w₀^{1000}), or y_i ∈ 𝖤_e, e=e_{i+1}, for some i. By Lemmas 1.3 and 3.1 their measure is ≤ C(w^{β/10}+w₀^{β/10}) and ≤ Σ_{e ∈ S}Cr^δw^{β/10} ≤ Cw^{β/10}. (Lemma 1.3(c) applies: by (3.1) r^{-1000d} ≤ 𝗁^{-1} ≤ w^{-ω₁/10⁴}, so r^{-2} ≤ w^{-1/100}.) If y_{i+1},x_{i+1} ∈ L′^{[2w]}, then y_i,x_i ∈ (ẽL′)^{[Cr^{-2}w]} by [D3, (1.6)], and Cr^{-2}w ≤ w^{2/3}. So d(L,L′), or d(L,ẽL′), is ≤ w^{2/5}. Use Lemma 1.1(a),(b) and (4.2). ∎

*For a path outside the exceptional set of Lemma 4.1 and a time i that is w-pure on 𝓞 let 𝗍_i=𝗍_i^w be the p-plane along the orbit defined by dir_i(L), L ∈ H_w, y_i,x_i ∈ L^{[2w]}.* On an interval of w-pure times all these p-planes agree up to Cw^{2/5}, since N₀ is fixed; so up to w^{1/3}. *Moreover the value of 𝗍_i at y_i is, up to Cw^{2/5}, a function of y_i alone (for a fixed measurable choice of L ∈ H_w with y_i ∈ L^{[2w]}), and its value at x_i a function of x_i alone.* (For y_i ∉ 𝖤_{w,w} all L ∈ H_w with y_i ∈ L^{[2w]} are within w^{2/5} of each other. For x_i we exclude in the same way the paths with x_i ∈ 𝖤_{w,w}.) The p-plane 𝗍_i is not defined for the paths in the exceptional set of Lemma 4.1. *In all statements on the p-planes 𝗍_i below these paths, a set of measure ≤ w^{β/21}, are excluded in addition to the exceptional sets that are mentioned.*

**4.3 At a free time the direction of the next gap spreads.** Let i ∈ [0,5N₀). As in Lemma 3.1(b) we write paths as pairs (l̂,R̂), where l̂=(y;e₁,…,e_i), R̂=(e_{i+1},…,e_n). It is often necessary to add parameters. Let 𝖭₁,𝖭₂ be measure spaces with total masses ≤ C; *left data* are pairs (l̂,ν), ν ∈ 𝖭₁, *right data* are pairs (R̂,ν′), ν′ ∈ 𝖭₂. The measure of a set of quadruples (l̂,ν,R̂,ν′) is that of 𝗆₁⊗𝖭₁⊗𝗆₂⊗𝖭₂.

**Lemma 4.2.** *Let 𝓔 be a measurable set of quadruples (l̂,ν,R̂,ν′), (l̂,R̂) a path, and let n(l̂,ν), t(R̂,ν′) ∈ Gr(p,d) be measurable functions. Suppose that for all elements of 𝓔*

(4.5) *(y_i,x_i) is a w-free pair,* d(R_{x_i−y_i}n(l̂,ν),t(R̂,ν′)) ≤ w⁶,

*and that one of the following conditions holds.*
 (R) *For all elements of 𝓔 there is L ∈ H_w with y_{i+1},x_{i+1} ∈ L^{[2w]}, and the value of dir_{i+1}(L) at x_i has distance ≤ 1/10 from t(R̂,ν′).*
 (L) *i ≥ 1, and for all elements of 𝓔 there is L ∈ H_w with y_{i−1},x_{i−1} ∈ L^{[2w]}, and the value of dir_{i−1}(L) at y_i has distance ≤ 1/10 from n(l̂,ν).*

*Then 𝓔 has measure ≤ w^{2ω₁/5}.*

So, if the time i is free and the time i+1 is pure, the p-plane of the gap that begins at i, seen from y_i (this is R_{x_i−y_i}t), is not a function of the left data, not even after the restriction to a set of measure w^{2ω₁/5}, and not even up to a finite number of possibilities: *if n and t depend in addition on indices from finite sets, and there are ≤ 𝗁^{-2500} pairs of indices, we apply the lemma for every pair of indices. As w^{ω₁} ≤ 𝗁^{10⁴}, the set of the (l̂,ν,R̂,ν′), for which* (4.5) *and* (R) *(or* (L)*) hold for some pair of indices, has measure ≤ w^{ω₁/7}.*

*Proof.* We treat (R); (L) is obtained by the exchange of left and right. Let (l̂,ν),(l̂′,ν̄) be two left data, y,y′ the points y_i for l̂,l̂′, n,n′ the two p-planes, and suppose first |y−y′| ≥ w. Let (R̂,ν′) be such that (l̂,ν,R̂,ν′),(l̂′,ν̄,R̂,ν′) ∈ 𝓔, and x=x_i. Then d(R_{x−y}n,R_{x−y′}n′) ≤ 2w⁶. We apply Lemma 1.2 with l=p, ς=w, so ϵ₁ ≤ Cw².
*(i), (ii):* x ∈ G^{[Cw²]}, where G is one of four circles or one p-sphere, 𝐯(y) ∈ G, and these five subspaces depend only on the two left data. As (y,x) is w-free, μ(G^{[w/2]})<w^{ω₁} by (1.7).
*(iii):* x ∈ B^{[Cw²]}, B=F(y,n^⊥)+R𝐯(y′) ∈ Gr(p+4,d+2), and d(B,𝕊(y,x;n^⊥)) ≤ Cw². So dir(B,x)=(R_{x−y}n)^⊥=t^⊥ up to Cw². Let e=e_{i+1}, let L be as in (R), and L₀ ∈ 𝓛_w with d(L,L₀) ≤ w^{3/4}. Then x,y ∈ (ẽL₀)^{[w^{7/10}]}, and dir(ẽL₀,x) is a p-plane with distance ≤ 1/9 from t, so it is not contained in dir(B,x) up to ½. By Lemma 1.1(c) x ∈ S₁^{[Cw^{7/10}]}, where dim S₁=p+1 and S₁ depends only on the two left data, on e and on L₀.

By Lemma 3.1(b), (1.1), #S ≤ Cr^{-d} and #𝓛_w ≤ 2w^{-ω₁}, the (𝗆₂⊗𝖭₂)-measure of the set of these (R̂,ν′) is

 ≤ C(w^{ω₁}+r^{-d}w^{-ω₁}w^{7β/10}) ≤ Cw^{ω₁}.

For given (l̂,ν) the left data (l̂′,ν̄) with |y−y′|<w have measure ≤ Cw^β. By the Cauchy–Schwarz inequality |𝓔|² is at most

 (𝗆₂⊗𝖭₂)(1)∫∫(𝗆₂⊗𝖭₂){(R̂,ν′): (l̂,ν,R̂,ν′),(l̂′,ν̄,R̂,ν′) ∈ 𝓔} ≤ C(w^{ω₁}+w^β) ≤ w^{4ω₁/5}. ∎

**4.4 Transversality.**

**Lemma 4.3.** *Let i,j ∈ [0,5N₀], |i−j| ≤ 4K₈, and let ϵ>0 with r^{-3|i−j|}ϵ ≤ w. For every left datum l̂=(y;e₁,…,e_i), in the case j ≥ i, or for every right datum R̂=(e_{i+1},…,e_n), in the case j ≤ i, let a set 𝓑 ⊂ Gr(p+3,d+2) with ≤ 𝗁^{-2500} elements be given. The set of all paths, for which there are L ∈ H_w with y_j,x_j ∈ L^{[2w]} and B ∈ 𝓑 with y_i,x_i ∈ B^{[ϵ]} such that the p-plane dir_j(L) is not contained in the (p+1)-plane dir_i(B) up to w^{1/4}, has measure ≤ w^{β/5}.*

*Proof.* Let j ≥ i; the other case is symmetric. We fix l̂, B ∈ 𝓑(l̂), the word 𝐠=e_{i+1}⋯e_j and L₀ ∈ 𝓛_w with d(L,L₀) ≤ w^{3/4}. As ‖𝐠̃‖‖𝐠̃^{-1}‖ ≤ Cr^{-2(j−i)}, y_j,x_j ∈ B₁^{[Cw]} for B₁=𝐠̃^{-1}B, and dir_j(B₁)=dir_i(B) up to Cw, by (4.2). So dir(L₀,y_j) is not contained in dir(B₁,y_j) up to ½w^{1/4}, and Lemma 1.1(c) gives x_j ∈ S₁^{[Cw^{1/2}]}, where the (p+1)-dimensional space S₁ depends only on L₀,B,𝐠. By Lemma 3.1, applied with fixed l̂, the measure is

 ≤ C𝗁^{-2500}·2w^{-ω₁}Σ_𝐠r^{(j−i)δ}w^{β/2} ≤ C𝗁^{-2500}w^{-ω₁+β/2} ≤ w^{β/5}. ∎

(For i=j the word 𝐠 is empty.) We use Lemma 4.3 for fixed sets 𝓑, for example 𝓑=𝒮_w°, with ϵ=w^{7/2} and |i−j| ≤ 1, and for sets of spheres through X_i^\* or Y_i^\*, with ϵ=ϱ_\*^{1/23} and |i−j| ≤ 4K₈; then r^{-3|i−j|}ϵ ≤ ϱ_\*^{-12/1000+1/23} ≤ ϱ_\*^{1/40} ≤ w by (3.1).

## 5. Windows that are not good

**5.1 Failing paths.** In this section K_\* is a scale, w=w₁ if K_\*=K, and w=w_S if K_\*=K_S. Let (u,v) be a window with K_\* ≤ K′ ≤ 3K_\* and with a splitting, and let 𝒬 be a set of paths that is defined by prescribing the values of finitely many functions with ranges compatible with the splitting. *We suppose that each of the times u and v is either w-free on 𝒬 or w-pure on 𝒬, and that this is contained in the definition of 𝒬* (the ranges (u−K_\*,u+K_\*] and (v−K_\*,v+K_\*] are compatible with every splitting). *We call (u,v) good for 𝒬, if* 𝒮(𝒬;u,v) ≤ 𝖬^{-c_\*}.

*From now on let (u,v) be not good for 𝒬.* We fix the sets 𝖥,𝖣(𝐦),𝖣′(𝐦) of Proposition 3.3. A *failing path* is a path (y;l,𝐦,R) with 𝐦 ∈ 𝖥, (y,l) ∈ 𝖣(𝐦), R ∈ 𝖣′(𝐦). *All functions which define 𝒬 have on the failing paths the same values as on 𝒬.* So the failing paths are elements of 𝒬, because 𝒬 is the set of all paths with the prescribed values, and everything that is true on 𝒬 is true on the failing paths. Let

 m^-(E)=r^{uδ}Σ_l∫1_E(y,l)dμ(y), m⁰(E)=r^{(v−u)δ}#E, m^+(E)=r^{(n−v)δ}#E

for sets of pairs (y,l), of words 𝐦 and of words R. So the measure of sets of paths is m^-⊗m⁰⊗m^+, all three measures have masses ≤ C, m⁰(𝖥),m^-(𝖣(𝐦)),m^+(𝖣′(𝐦)) ≥ 𝗁₁=𝗁^{1/(p+1)}, and by Lemma 3.1

(5.1) m^-{(y,l): y_u ∈ A} ≤ Cμ(A), m^+{R: x_v ∈ A} ≤ Cμ(A^{(C/T)}).

For (y,l),(ȳ,l̄) ∈ 𝖣(𝐦) and R,R̄ ∈ 𝖣′(𝐦) we call

 a=a(y,ȳ)=J(y_u−p_𝐦)−J(ȳ_u−p_𝐦), b=b(R,R̄)=J(x_v−q_𝐦)−J(x̄_v−q_𝐦)

(y_u=l^{-1}y, ȳ_u=l̄^{-1}ȳ, x_v=p_R, x̄_v=p_{R̄}) *chords*. By (3.8)

(5.2) |⟨a,O_𝐦b⟩| ≤ ϱ_\*^{1/2} *for all chords.*

*Frames.* A *frame* of 𝖣(𝐦) is a (p+1)-tuple 𝐲=((y⁰,l⁰),…,(y^p,l^p)) of elements of 𝖣(𝐦). Its chords are a_j=a(y^j,y⁰), 1 ≤ j ≤ p, and it is *long*, if

(5.2a) dist(a_j,span(a₁,…,a_{j−1})) ≥ 𝗁^{2/β} *for* 1 ≤ j ≤ p

(for j=1: |a₁| ≥ 𝗁^{2/β}). For a long frame let [𝐲]=span(a₁,…,a_p) ∈ Gr(p,d). In the same way we define frames 𝐑=(R⁰,…,R^p) of 𝖣′(𝐦), their chords b_j=b(R^j,R⁰), long frames, and [𝐑]=span(b₁,…,b_p). (For p=1 a frame is a pair of points, and [𝐲] is the line spanned by its chord.) We use two facts.

(i) *If the first j elements of a frame are given, 1 ≤ j ≤ p, then the set of the (y^j,l^j) that do not satisfy* (5.2a) *has m^--measure ≤ C𝗁²; the same holds for 𝖣′(𝐦) and m^+. So long frames exist.* For by [D3, (1.6)(iii)] the points y′ ∈ B₀ with |y′−p_𝐦| ≥ c₂/4 for which J(y′−p_𝐦) has distance ≤ ϵ from an affine (j−1)-plane z₀+U₀ lie in S₁^{[Cϵ]}, S₁=span(𝐯(p_𝐦),D_{p_𝐦}z₀+𝐨)+D_{p_𝐦}U₀, dim S₁=j+1 ≤ p+1; use (3.3), (5.1) and (1.1), and C𝗁² ≤ ½𝗁₁.

(ii) *If vectors a₁,…,a_l with |a_j| ≤ C satisfy dist(a_j,span(a₁,…,a_{j−1})) ≥ s_j>0, then every unit vector of their span is Σc_ja_j with |c_j| ≤ C∏_js_j^{-1}* (invert the triangular matrix of the Gram–Schmidt process). For a long frame ∏_js_j^{-1}=𝗁^{-2p/β} ≤ w^{-1/1000} by (3.1).

By (5.2) and (ii) [𝐲] ⊥ O_𝐦[𝐑] up to C𝗁^{-4p/β}ϱ_\*^{1/2} for long frames 𝐲,𝐑. We regard [𝐲] as the value at x_u, and [𝐑] as the value at y_v, of p-planes along the orbit of (y;l,𝐦,R). By (4.3) *these two p-planes along the orbit are orthogonal up to ϱ_\*^{1/3}, if both frames are long.*

**5.2 The two ends.**

**Lemma 5.1.** (a) *Let u be w-free, 𝐦 ∈ 𝖥, and let ℓ ⊂ R^d be an affine p-plane. Then m^-{(y,l) ∈ 𝖣(𝐦): dist(J(y_u−p_𝐦),ℓ) ≤ w^{6/5}} ≤ Cw^{ω₁}. If v is w-free, then m^+{R ∈ 𝖣′(𝐦): dist(J(x_v−q_𝐦),ℓ) ≤ w^{6/5}} ≤ Cw^{ω₁}.*
 (b) *Let u be w-pure. For all 𝐦 ∈ 𝖥 outside a set of m⁰-measure ≤ w^{β/50} there is L^-=L^-(𝐦) ∈ H_w such that for all failing paths with this 𝐦, outside a set of measure ≤ w^{β/50}, the value of 𝗍_u at x_u has distance ≤ Cw^{2/5} from dir(L^-,p_𝐦), and such that [𝐲] has distance ≤ w^{1/4} from dir(L^-,p_𝐦) for all long frames 𝐲 of 𝖣(𝐦). If v is w-pure, the same holds with L^+(𝐦) ∈ H_w, 𝗍_v, the values at y_v, dir(L^+,q_𝐦), and the long frames 𝐑 of 𝖣′(𝐦).* (For fixed 𝐦 "measure" means m^-⊗m^+.)

*Proof.* (a) Let ℓ=z₀+U₀, dim U₀=p, 𝗓=p_𝐦, z=J(y_u−𝗓) and dist(z,ℓ) ≤ w^{6/5}. Since |z|²𝐯(y_u)=|z|²𝐯(𝗓)+D_𝗓z+𝐨 by [D3, (1.6)(iii)], y_u ∈ L^{[Cw^{6/5}]} ⊂ L^{[w/2]} for L=span(𝐯(𝗓),D_𝗓z₀+𝐨)+D_𝗓U₀, dim L=p+2, and 𝗓 ∈ L^{[w/2]}. By (3.3) |x_u−𝗓| ≤ Cr^{v−u}, so (y_u,𝗓) is a w-free pair by (4.4), and μ(L^{[w/2]})<w^{ω₁} by (1.7). Use (5.1). The second claim is proved in the same way with the pairs (q_𝐦,x_v). (b) By Lemma 3.1 the paths with x_u ∈ 𝖤_{w,w}, or with an orbit in the exceptional set of Lemma 4.1, have measure ≤ w^{β/21}. So for all 𝐦 ∈ 𝖥 outside a set of measure ≤ w^{β/50} the failing paths with this 𝐦 that are exceptional have measure ≤ w^{β/50}, and there is a failing path with this 𝐦 which is not exceptional. For it let L^- ∈ H_w, Y_u^\*,X_u^\* ∈ L^{-[w]}. As v−u ≥ K_\*, the point X_u^\* depends only on 𝐦. For every failing path with this 𝐦 there is L ∈ H_w with Y_u^\*,X_u^\* ∈ L^{[w]}, so x_u ∈ L^{[2w]}∩L^{-[2w]}, where x_u ∉ 𝖤_{w,w} is the point of the chosen path, and d(L,L^-) ≤ w^{2/5}. So y_u,p_𝐦 ∈ L^{-[Cw^{2/5}]} for all (y,l) ∈ 𝖣(𝐦). The claim for 𝗍_u follows from Lemma 1.1(a),(b). Let a=z−z̄ be a chord, z=J(y_u−𝗓), z̄=J(ȳ_u−𝗓), 𝗓=p_𝐦, and U=dir(L^-,𝗓). By [D3, (1.6)(iii)] D_𝗓z=|z|²(𝐯(y_u)−𝐯(𝗓))−𝐨, and the same holds for z̄,ȳ_u; so D_𝗓a=|z|²(𝐯(y_u)−𝐯(𝗓))−|z̄|²(𝐯(ȳ_u)−𝐯(𝗓)) has distance ≤ Cw^{2/5} from L^-, hence from 𝕊(𝗓,y_u;U), and |P_{U^⊥}a| ≤ Cw^{2/5} by (1.3). By (ii) [𝐲] ⊂ U up to Cw^{2/5−1/1000} for a long frame 𝐲, and as the dimensions are equal, the claim follows. ∎

**Lemma 5.2 (two pure ends).** *Let u and v be w-pure. For all failing paths outside a set of measure ≤ w^{β/60} the p-planes 𝗍_u and 𝗍_v along the orbit are orthogonal up to w^{1/5}.*

*Proof.* Lemma 5.1(b), and the orthogonality of [𝐲] and [𝐑] for long frames, which exist. ∎

**Lemma 5.3 (two free ends).** *Let u and v be w-free. For every 𝐦 ∈ 𝖥 there are V(𝐦),W(𝐦) ∈ Gr(p+1,d) with d(V(𝐦)^⊥,O_𝐦W(𝐦)) ≤ ϱ_\*^{1/4}, and S^-(𝐦),S^+(𝐦) ∈ Gr(p+3,d+2) with 𝐯(p_𝐦) ∈ S^-(𝐦), 𝐯(q_𝐦) ∈ S^+(𝐦), dir(S^-(𝐦),p_𝐦)=V(𝐦), dir(S^+(𝐦),q_𝐦)=W(𝐦), such that*

(5.3) y_u ∈ S^-(𝐦)^{[ϱ_\*^{1/4}]} *for* (y,l) ∈ 𝖣(𝐦), x_v ∈ S^+(𝐦)^{[ϱ_\*^{1/4}]} *for* R ∈ 𝖣′(𝐦).

*Proof.* By Lemma 5.1(a) and w^{ω₁} ≤ 𝗁^{10⁴} there are a long frame of 𝖣(𝐦) with chords a₁,…,a_p and base point (y⁰,l⁰), and a further chord a_{p+1}=a(y^{p+1},y⁰) of 𝖣(𝐦) with dist(a_{p+1},span(a₁,…,a_p)) ≥ w^{6/5}, and chords b₁,…,b_{p+1} of 𝖣′(𝐦) with the same properties. Let V=span(a₁,…,a_{p+1}), W=span(b₁,…,b_{p+1}). By (5.2), (ii) and (3.1) ‖P_VP_{O_𝐦W}‖ ≤ Cϱ_\*^{1/2}w^{-4} ≤ ϱ_\*^{1/3}. As dim V+dim W=2p+2=d, d(V^⊥,O_𝐦W) ≤ Cϱ_\*^{1/3}. Every chord a=a(y,y⁰) satisfies |⟨a,O_𝐦b_j⟩| ≤ ϱ_\*^{1/2}, so |P_{O_𝐦W}a| ≤ ϱ_\*^{1/3} and dist(a,V) ≤ Cϱ_\*^{1/3}. So J(y_u−p_𝐦) has distance ≤ Cϱ_\*^{1/3} from J(y⁰_u−p_𝐦)+V, y⁰_u=(l⁰)^{-1}(y⁰), and by [D3, (1.6)(iii)] y_u ∈ S^{-[ϱ_\*^{1/4}]} for S^-=F(p_𝐦,V)+R𝐯(y⁰_u)=𝕊(p_𝐦,y⁰_u;V). The proof for 𝖣′(𝐦) is the same. ∎

**5.3 One free end and one pure end.** If u is free and v is pure, (5.2) says first only that the chords of 𝖣(𝐦) are orthogonal to a p-plane, so that 𝖣(𝐦) lies in a (p+2)-sphere. The following lemma shows that a large part of 𝖣(𝐦) lies in a (p+1)-sphere. The reason is Lemma 4.2: seen from the last free time c before v, the p-planes [𝐑] spread, and the sets 𝖣(𝐦) have to be orthogonal to many of them.

**Lemma 5.4.** *Let u be w-free and v w-pure on 𝒬, and let c ∈ (u,v), c−u ≥ K_\*/4, v−c ≥ K_\*/4. Suppose that on 𝒬 the time c is w-free and the times c+1,…,v are w-pure, and that this is contained in the definition of 𝒬. For every y\* ∈ B₀ there is a set 𝓟°(y\*) ⊂ Gr(p+1,d) with ≤ 𝗁^{-16} elements, which depends only on y\* (and on Γ,T,K_\*,c,v), with the following property. There is 𝖥₁ ⊂ 𝖥, m⁰(𝖥₁) ≥ 𝗁/2, and for 𝐦 ∈ 𝖥₁ there are 𝖣₁(𝐦) ⊂ 𝖣(𝐦) with m^-(𝖣₁(𝐦)) ≥ 𝗁^{18}, V(𝐦) ∈ Gr(p+1,d), and S^-(𝐦) ∈ Gr(p+3,d+2) with 𝐯(p_𝐦) ∈ S^-(𝐦), dir(S^-(𝐦),p_𝐦)=V(𝐦), such that*
 (a) y_u ∈ S^-(𝐦)^{[ϱ_\*^{1/10}]} *for all* (y,l) ∈ 𝖣₁(𝐦);
 (b) O_𝐦[𝐑] ⊂ V(𝐦)^⊥ *up to ϱ_\*^{1/10} for all long frames 𝐑 of* 𝖣′(𝐦);
 (c) *for every failing path with this 𝐦 the (p+1)-plane along the orbit with the value V(𝐦)^⊥ at x_u has at y_c a distance ≤ w^{30} from an element of 𝓟°(Y_c^{\*\*}), Y_c^{\*\*}=q_{e_{c−K₈+1}⋯e_c}.*

*Proof.* We write 𝐦=𝐥𝐤, 𝐥=(e_{u+1},…,e_c), 𝐤=(e_{c+1},…,e_v). Let 𝖱 be the set of all ℛ=(𝐤;R⁰,…,R^p), where 𝐤,R^j are words with the lengths v−c,n−v, all 𝐤R^j are words, and the vectors b_j^ℛ=J(p_{R^j}−q_𝐤)−J(p_{R⁰}−q_𝐤), 1 ≤ j ≤ p, satisfy

(5.3a) dist(b_j^ℛ,span(b₁^ℛ,…,b_{j−1}^ℛ)) ≥ 2𝗁^{2/β} *for* 1 ≤ j ≤ p.

Let m=r^{(v−c)δ+(p+1)(n−v)δ}# be the measure on 𝖱, m(𝖱) ≤ C. For ℛ ∈ 𝖱 and y\* ∈ B₀ let

 x_c(ℛ)=p_{𝐤R⁰}, t(ℛ)=O_𝐤span(b₁^ℛ,…,b_p^ℛ), n(y\*,ℛ)=R_{x_c(ℛ)−y\*}t(ℛ) *if* |x_c(ℛ)−y\*| ≥ c₂/6;

t(ℛ),n(y\*,ℛ) ∈ Gr(p,d). For given 𝐥 and λ=((y,l),(ȳ,l̄)) let a_λ=J(y_u−p_𝐥)−J(ȳ_u−p_𝐥). The points p_𝐥,q_𝐤 are close to p_𝐦,q_𝐦: the distances are ≤ Cr^{c−u} and ≤ Cr^{v−c}, so ≤ Cϱ_\*^{1/4}. *Hence, if 𝐦=𝐥𝐤 ∈ 𝖥, R⁰,…,R^p ∈ 𝖣′(𝐦) and ℛ=(𝐤;R⁰,…,R^p) ∈ 𝖱, then 𝐑=(R⁰,…,R^p) is a long frame of 𝖣′(𝐦), and d([𝐑],span(b₁^ℛ,…,b_p^ℛ)) ≤ Cϱ_\*^{1/4}𝗁^{-2p/β},* by (ii) in 5.1.

*Step 1. If (y,l),(ȳ,l̄) ∈ 𝖣(𝐦), R⁰,…,R^p ∈ 𝖣′(𝐦), 𝐦=𝐥𝐤 ∈ 𝖥, and ℛ=(𝐤;R⁰,…,R^p) ∈ 𝖱, then*

(5.4) |P_{n(q_𝐥,ℛ)}O_𝐥^{-1}a_λ| ≤ ϱ_\*^{1/5}.

The p-plane along the orbit of (y;l,𝐦,R⁰) with the value [𝐑] at y_v has at x_c the value O_𝐤[𝐑] up to Cr^{v−c} by (4.3), so t(ℛ) up to Cϱ_\*^{1/4}𝗁^{-2p/β}; at y_c it has the value n(q_𝐥,ℛ) up to the same error, since |y_c−q_𝐥| ≤ Cr^{c−u}; and at x_u it has the value O_𝐥n(q_𝐥,ℛ) up to the same error. On the other hand this value is O_𝐦[𝐑] up to Cr^{v−u}. So (5.4) follows from (5.2), (ii) and |a_λ−a(y,ȳ)| ≤ Cϱ_\*^{1/4}.

*Step 2. The p-planes n(q_𝐥,ℛ) spread.* Let 𝓧 be the set of all (y;l,𝐥𝐤,R⁰;R¹,…,R^p) with 𝐦=𝐥𝐤 ∈ 𝖥, (y,l) ∈ 𝖣(𝐦), R⁰,…,R^p ∈ 𝖣′(𝐦), ℛ=(𝐤;R⁰,…,R^p) ∈ 𝖱, for which

 m{ℛ′ ∈ 𝖱: |x_c(ℛ′)−q_𝐥| ≥ c₂/6, d(n(q_𝐥,ℛ′),n(q_𝐥,ℛ)) ≤ w⁶/6} ≥ 𝗁^{40}.

*We claim that* (m^-⊗m⁰⊗(m^+)^{p+1})(𝓧) ≤ 2w^{ω₁/7}. For given 𝐥 let (ℓ_ν)\_ν be a maximal set of p-planes with mutual distances >w⁶/3 and m{ℛ′: |x_c(ℛ′)−q_𝐥| ≥ c₂/6, d(n(q_𝐥,ℛ′),ℓ_ν) ≤ w⁶/6} ≥ 𝗁^{40}. There are ≤ C𝗁^{-40} of them, and for the elements of 𝓧 n(q_𝐥,ℛ) has distance ≤ w⁶/3 from one of them, ℓ_ν. We apply Lemma 4.2 at the time i=c with the left data (l̂,ν), l̂=(y;l,𝐥), n(l̂,ν)=ℓ_ν, and the right data ((𝐤,R⁰),(R¹,…,R^p)), t=t(ℛ). As |y_c−q_𝐥| ≤ Cϱ_\*^{1/4}, d(R_{x_c−y_c}ℓ_ν,t(ℛ)) ≤ w⁶. The pair (y_c,x_c) is w-free by (4.4). By Lemma 5.1(b) and Lemma 4.1 for all elements of 𝓧 outside a set of measure ≤ w^{β/60} the p-plane [𝐑] has distance ≤ 2w^{1/4} from the value of 𝗍_v at y_v, and 𝗍_v is within w^{1/3} of 𝗍_{c+1}; so the value of 𝗍_{c+1} at x_c has distance ≤ 1/10 from t(ℛ), and (R) holds. Now the claim follows from Lemma 4.2, applied for every ν.

*Step 3. Finite sets of planes.* For j=1,2 let (ς₁,κ₁′,κ₁″)=(w⁶/6,c₂/4,c₂/6), (ς₂,κ₂′,κ₂″)=(w⁶/8,c₂/5,c₂/5), and let 𝖱_j(y\*) be the set of all ℛ ∈ 𝖱 with |x_c(ℛ)−y\*| ≥ κ_j′ and

 m{ℛ′ ∈ 𝖱: |x_c(ℛ′)−y\*| ≥ κ_j″, d(n(y\*,ℛ′),n(y\*,ℛ)) ≤ ς_j}<𝗁^{40}.

For 0<ϵ ≤ w^{60} let 𝓟_{j,ϵ}(y\*) be the set of all P ∈ Gr(p+1,d) with m{ℛ ∈ 𝖱_j(y\*): n(y\*,ℛ) ⊂ P up to ϵ} ≥ 𝗁^{15}. *A subset of 𝓟_{j,ϵ}(y\*) with mutual distances ≥ ϵ^{2/3} has ≤ 𝗁^{-16} elements.* For let P,P′ ∈ Gr(p+1,d), d(P,P′) ≥ ϵ^{2/3}. There is a unit vector f ∈ P with |P_{P′^⊥}f| ≥ ϵ^{2/3} that is a singular vector of P_{P′^⊥}|\_P; so a unit vector which has distance ≤ ϵ from P and from P′ has a component ≤ Cϵ^{1/3} in the direction of f. So a p-plane that is contained in P and in P′ up to ϵ has distance ≤ Cϵ^{1/3} from the p-plane P∩f^⊥, and two such p-planes have distance ≤ Cϵ^{1/3} ≤ Cw^{20}<ς_j. So the ℛ ∈ 𝖱_j(y\*) with n(y\*,ℛ) ⊂ P and ⊂ P′ up to ϵ have m-measure <𝗁^{40}. If there were H=⌈𝗁^{-16}⌉ such planes, then H𝗁^{15}−H²𝗁^{40} ≤ m(𝖱) ≤ C, which is wrong for large T. We fix maximal subsets 𝓟°\_{j,ϵ}(y\*), and put 𝓟°(y\*)=𝓟°\_{2,w^{60}}(y\*).

*Step 4. Choice of P.* Let ϵ=ϱ_\*^{1/6}. For 𝐥 and 𝐳=((y⁰,l⁰),…,(y^p,l^p),(y′,l′)) let a_j=a_λ for λ=((y^j,l^j),(y⁰,l⁰)), 1 ≤ j ≤ p, and a′=a_λ for λ=((y′,l′),(y⁰,l⁰)). We say that 𝐳 is *independent*, if dist(a_j,span(a₁,…,a_{j−1})) ≥ 𝗁^{2/β} for 1 ≤ j ≤ p and dist(a′,span(a₁,…,a_p)) ≥ w^{5/4}; then P(𝐳) ∈ Gr(p+1,d) is the orthogonal complement of O_𝐥^{-1}span(a₁,…,a_p,a′). We consider the configurations

 𝔠=(𝐦;𝐳;R⁰,…,R^p), 𝐦=𝐥𝐤 ∈ 𝖥, *all components of* 𝐳 *in* 𝖣(𝐦), R⁰,…,R^p ∈ 𝖣′(𝐦),

with the measure m⁰⊗(m^-)^{p+2}⊗(m^+)^{p+1}. We call 𝔠 *regular*, if 𝐳 is independent, ℛ=(𝐤;R⁰,…,R^p) ∈ 𝖱₁(q_𝐥), and P(𝐳) has distance ≤ ϵ^{2/3} from 𝓟°\_{1,ϵ}(q_𝐥). For fixed 𝐦 ∈ 𝖥 the set 𝖣(𝐦)^{p+2}×𝖣′(𝐦)^{p+1} has a measure M(𝐦) ≥ 𝗁₁^{2p+3} ≥ 𝗁³. The configurations with ℛ ∉ 𝖱, or with dependent 𝐳, have a measure ≤ C(𝗁+w^{ω₁}𝗁^{-1})M(𝐦), by (i) in 5.1 (with p_𝐥,q_𝐤 in the place of p_𝐦,q_𝐦 and with other constant factors; C𝗁²/𝗁₁ ≤ C𝗁) and by Lemma 5.1(a), applied to the affine p-plane J(y⁰_u−p_𝐥)+span(a₁,…,a_p) (replace p_𝐥 by p_𝐦). For configurations with ℛ ∈ 𝖱 the first condition in the definition of 𝖱₁(q_𝐥) always holds: (y⁰;l⁰,𝐥𝐤,R⁰) is a path with x_c=x_c(ℛ), so |x_c−y_c| ≥ c₂/3 and |y_c−q_𝐥| ≤ Cr^{c−u} by (3.3), and |x_c(ℛ)−q_𝐥| ≥ c₂/4. So by Step 2 the configurations with ℛ ∈ 𝖱∖𝖱₁(q_𝐥) have altogether a measure ≤ Cw^{ω₁/7}. If 𝐳 is independent and ℛ ∈ 𝖱, then by (5.4), used for the p+1 pairs λ, and by (ii) n(q_𝐥,ℛ) ⊂ P(𝐳) up to Cϱ_\*^{1/5}𝗁^{-2p/β}w^{-5/4} ≤ ϵ. So if P(𝐳) ∉ 𝓟_{1,ϵ}(q_𝐥), then for fixed (𝐥,𝐳) the ℛ ∈ 𝖱₁(q_𝐥) that occur have a measure <𝗁^{15}. So all configurations with independent 𝐳, ℛ ∈ 𝖱₁(q_𝐥) and P(𝐳) ∉ 𝓟_{1,ϵ}(q_𝐥) have together a measure ≤ C𝗁^{15}. *Hence for all 𝐦 ∈ 𝖥 outside a set of m⁰-measure ≤ 𝗁⁸ the configurations with this 𝐦 that are not regular have measure ≤ ½M(𝐦).* Let 𝖥₁ be the set of these 𝐦.

Let 𝐦=𝐥𝐤 ∈ 𝖥₁. There are (y⁰,l⁰),…,(y^p,l^p),R⁰,…,R^p such that the (y′,l′) ∈ 𝖣(𝐦) for which 𝔠 is regular have measure ≥ ½m^-(𝖣(𝐦)) ≥ 𝗁/2. As #𝓟°\_{1,ϵ}(q_𝐥) ≤ 𝗁^{-16}, there are P ∈ 𝓟°\_{1,ϵ}(q_𝐥) and a set 𝖣₁(𝐦) of such (y′,l′) with m^-(𝖣₁(𝐦)) ≥ 𝗁^{18} and d(P(𝐳),P) ≤ ϵ^{2/3}=ϱ_\*^{1/9} for (y′,l′) ∈ 𝖣₁(𝐦). Let V=V(𝐦)=O_𝐥P^⊥.

*Step 5. Proof of* (a), (b), (c). (a) For (y′,l′) ∈ 𝖣₁(𝐦) the vector a′ lies in O_𝐥P(𝐳)^⊥, so dist(a(y′,y⁰),V) ≤ Cϱ_\*^{1/9}, and as in the proof of Lemma 5.3 y_u′ ∈ S^{-[ϱ_\*^{1/10}]} for S^-=F(p_𝐦,V)+R𝐯(y⁰_u). (b) As m^-(𝖣₁(𝐦)) ≥ 𝗁^{18}, the proof of (i) in 5.1 gives p+1 elements of 𝖣₁(𝐦) whose chords a₁,…,a_p (with a common base point) satisfy dist(a_j,span(a₁,…,a_{j−1})) ≥ 𝗁^{19/β}, and by Lemma 5.1(a) and w^{ω₁} ≤ 𝗁^{10⁴} there is a further chord a_{p+1} of 𝖣₁(𝐦) with the same base point and dist(a_{p+1},span(a₁,…,a_p)) ≥ w^{6/5}. They have distance ≤ Cϱ_\*^{1/9} from V, so by (ii) and (3.1) d(V,span(a₁,…,a_{p+1})) ≤ Cϱ_\*^{1/9}w^{-2}, and by (5.2) |P_VO_𝐦b| ≤ Cϱ_\*^{1/9}w^{-4} for every chord b of 𝖣′(𝐦). This and (ii) prove (b). (c) By (4.3) the (p+1)-plane in question has at y_c the value O_𝐥^{-1}V^⊥=P up to Cr^{c−u} ≤ Cϱ_\*^{1/4}. We have P ∈ 𝓟_{1,ϵ}(q_𝐥), and with y\*=Y_c^{\*\*} |q_𝐥−y\*| ≤ Cr^{K₈} ≤ Cw^{80} by (3.1). So n(y\*,ℛ′) and n(q_𝐥,ℛ′) have distance ≤ Cw^{80}, 𝖱₁(q_𝐥) ⊂ 𝖱₂(y\*), and P ∈ 𝓟_{2,w^{60}}(y\*). So P has distance ≤ w^{40} from 𝓟°(y\*). ∎

By symmetry (exchange of left and right; (5.2) is symmetric, and Lemma 4.2(L) replaces (R)) we get:

**Lemma 5.4′.** *Let u be w-pure and v w-free on 𝒬, c′ ∈ (u,v), c′−u,v−c′ ≥ K_\*/4, and suppose that on 𝒬 the time c′ is w-free and the times u,…,c′−1 are w-pure, and that this is contained in the definition of 𝒬. There are sets 𝓟°′(x\*) ⊂ Gr(p+1,d), x\* ∈ B₀, with ≤ 𝗁^{-16} elements, a set 𝖥₁ ⊂ 𝖥 with m⁰(𝖥₁) ≥ 𝗁/2, and for 𝐦 ∈ 𝖥₁ there are 𝖣₁′(𝐦) ⊂ 𝖣′(𝐦) with m^+(𝖣₁′(𝐦)) ≥ 𝗁^{18}, W(𝐦) ∈ Gr(p+1,d), S^+(𝐦) ∈ Gr(p+3,d+2) with 𝐯(q_𝐦) ∈ S^+(𝐦), dir(S^+(𝐦),q_𝐦)=W(𝐦), such that* (a) x_v ∈ S^+(𝐦)^{[ϱ_\*^{1/10}]} *for* R ∈ 𝖣₁′(𝐦); (b) [𝐲] ⊂ (O_𝐦W(𝐦))^⊥ *up to ϱ_\*^{1/10} for all long frames 𝐲 of* 𝖣(𝐦); (c) *the (p+1)-plane along the orbit with the value W(𝐦) at y_v has at x_{c′} a distance ≤ w^{30} from an element of 𝓟°′(X_{c′}^{\*\*}), X_{c′}^{\*\*}=p_{e_{c′+1}⋯e_{c′+K₈}}.*

(The mirror image of the proof gives planes P with O_{e_{c′+1}⋯e_v}W(𝐦)=P^⊥; 𝓟°′(x\*) is the set of their orthogonal complements.)

*Proof of Lemma 5.4′* (written out in `AUDIT-C-GAP-EVEN-DIMENSIONS.md`, Section 6). Write 𝐦=𝐥𝐤, 𝐥=(e_{u+1},…,e_{c′}), 𝐤=(e_{c′+1},…,e_v). Let 𝖫 be the set of all 𝓛=((y⁰,l⁰),…,(y^p,l^p);𝐥), where the (y^j,l^j𝐥) satisfy the conditions in the definition of a path, and where the vectors a_j^𝓛=J((l^j)^{-1}(y^j)−p_𝐥)−J((l⁰)^{-1}(y⁰)−p_𝐥), 1 ≤ j ≤ p, satisfy dist(a_j^𝓛,span(a₁^𝓛,…,a_{j−1}^𝓛)) ≥ 2𝗁^{2/β}. Let m′=(m^-)^{p+1}⊗r^{(c′−u)δ}#, m′(𝖫) ≤ C, and

 y_{c′}(𝓛)=(l⁰𝐥)^{-1}(y⁰), t(𝓛)=O_𝐥^{-1}span(a₁^𝓛,…,a_p^𝓛), n(x\*,𝓛)=R_{y_{c′}(𝓛)−x\*}t(𝓛) if |y_{c′}(𝓛)−x\*| ≥ c₂/6.

For λ=(R,R̄) let b_λ=J(p_R−q_𝐤)−J(p_{R̄}−q_𝐤). As |p_𝐥−p_𝐦|,|q_𝐤−q_𝐦| ≤ Cϱ_\*^{1/4}, the tuple 𝐲=((y^j,l^j))\_j of 𝓛 ∈ 𝖫 is a long frame if all (y^j,l^j) ∈ 𝖣(𝐦), and [𝐲] is span(a_j^𝓛) up to Cϱ_\*^{1/4}𝗁^{-2p/β}.

*Step 1′. If R,R̄ ∈ 𝖣′(𝐦), (y^j,l^j) ∈ 𝖣(𝐦), 𝐦=𝐥𝐤 ∈ 𝖥, 𝓛 ∈ 𝖫, then |P_{n(p_𝐤,𝓛)}O_𝐤b_λ| ≤ ϱ_\*^{1/5}.* The p-plane along the orbit with the value [𝐲] at x_u has at y_{c′} the value t(𝓛) (by (4.3) for u<c′), at x_{c′} the value n(p_𝐤,𝓛) (as |x_{c′}−p_𝐤| ≤ Cr^{v−c′}), and at y_v the value O_𝐤^{-1}n(p_𝐤,𝓛) (by (4.3) for c′<v), all up to Cϱ_\*^{1/4}𝗁^{-2p/β}. The last value is O_𝐦^{-1}[𝐲] up to Cr^{v−u}. Use (5.2), (ii) and |b_λ−b(R,R̄)| ≤ Cϱ_\*^{1/4}.

*Step 2′. The p-planes n(p_𝐤,𝓛) spread.* The set of the (y⁰;l⁰,𝐥𝐤,R;(y^j,l^j)\_{1≤j≤p}) with 𝐦 ∈ 𝖥, all components in 𝖣(𝐦) and 𝖣′(𝐦), 𝓛 ∈ 𝖫, and m′{𝓛′ ∈ 𝖫: |y_{c′}(𝓛′)−p_𝐤| ≥ c₂/6, d(n(p_𝐤,𝓛′),n(p_𝐤,𝓛)) ≤ w⁶/6} ≥ 𝗁^{40} has measure ≤ 2w^{ω₁/7}. For given 𝐤 let (ℓ_ν) be a maximal set as in Step 2; it has ≤ C𝗁^{-40} elements and depends only on 𝐤. Apply Lemma 4.2 at i=c′ ≥ 1 with the left data (l̂,(y^j,l^j)\_{j≥1}), l̂=(y⁰;l⁰,𝐥), n=t(𝓛), and the right data (R̂,ν), R̂=(𝐤,R), t=ℓ_ν. As |x_{c′}−p_𝐤| ≤ Cϱ_\*^{1/4}, d(R_{x_{c′}−y_{c′}}t(𝓛),ℓ_ν) ≤ w⁶. (L) holds: by Lemma 5.1(b) [𝐲] is 𝗍_u up to 2w^{1/4} outside a set of measure ≤ w^{β/60}, and 𝗍_u=𝗍_{c′−1} up to w^{1/3}, since u,…,c′−1 are w-pure.

*Step 3′.* Step 3 above with (𝖫,m′,x\*) in the place of (𝖱,m,y\*) gives sets 𝓟′\_{j,ϵ}(x\*) and maximal subsets 𝓟′°\_{j,ϵ}(x\*) with ≤ 𝗁^{-16} elements.

*Step 4′.* For 𝐳′=(R⁰,…,R^p,R′) let b_j=b_λ, λ=(R^j,R⁰), and b′=b_λ, λ=(R′,R⁰), independent as in Step 4, and P(𝐳′)=(O_𝐤span(b₁,…,b_p,b′))^⊥ ∈ Gr(p+1,d). By Step 1′ and (ii) n(p_𝐤,𝓛) ⊂ P(𝐳′) up to ϱ_\*^{1/6}. Consider the configurations (𝐦;(y^j,l^j)\_{0≤j≤p};𝐳′) with the measure m⁰⊗(m^-)^{p+1}⊗(m^+)^{p+2}. For fixed (𝐤,𝐳′) the plane P(𝐳′) is fixed and 𝓛, which contains 𝐥, varies. So the counting of Step 4 is the same (v is free, so Lemma 5.1(a) applies to b′) and gives 𝖥₁, and for 𝐦 ∈ 𝖥₁ elements R⁰,…,R^p, a plane P ∈ 𝓟′°\_{1,ϵ}(p_𝐤), ϵ=ϱ_\*^{1/6}, and 𝖣₁′(𝐦) ⊂ 𝖣′(𝐦), m^+(𝖣₁′(𝐦)) ≥ 𝗁^{18}, with d(P(𝐳′),P) ≤ ϱ_\*^{1/9} for R′ ∈ 𝖣₁′(𝐦). Let W(𝐦)=O_𝐤^{-1}P^⊥ and S^+(𝐦)=F(q_𝐦,W)+R𝐯(p_{R⁰}).

*Step 5′.* (a) b′ ∈ O_𝐤^{-1}P(𝐳′)^⊥ is within Cϱ_\*^{1/9} of W. (b) p+1 chords of 𝖣₁′(𝐦) span W up to Cϱ_\*^{1/9}w^{-2}, so by (5.2) |P_{O_𝐦W}a| ≤ Cϱ_\*^{1/9}w^{-4} for all chords a of 𝖣(𝐦); use (ii). (c) The (p+1)-plane with the value W at y_v has at x_{c′} the value O_𝐤W=P^⊥ up to Cr^{v−c′}. As |p_𝐤−X_{c′}^{\*\*}| ≤ Cr^{K₈} ≤ Cw^{80}, P is within w^{40} of 𝓟′°\_{2,w^{60}}(X_{c′}^{\*\*}). Put 𝓟°′(x\*)={P^⊥: P ∈ 𝓟′°\_{2,w^{60}}(x\*)}. ∎

**5.4 The plane N.** We combine the three cases. *Suppose that at least one of the times u,v is w-free on 𝒬. If v is w-pure, let c be a time as in Lemma 5.4; if u is w-pure, let c′ be a time as in Lemma 5.4′ (we suppose that they exist).* Let u°=u, v°=v at the free ends, and v°=c, u°=c′ at a pure end, and

 𝖨=[u°+K₈,v°−K₈].

If u and v are free, let 𝖥₁=𝖥, 𝖣₁=𝖣, 𝖣₁′=𝖣′; in the case of Lemma 5.4 let 𝖣₁′=𝖣′, and in the case of Lemma 5.4′ 𝖣₁=𝖣. The *refined failing paths* are the paths (y;l,𝐦,R) with 𝐦 ∈ 𝖥₁, (y,l) ∈ 𝖣₁(𝐦), R ∈ 𝖣₁′(𝐦). *Their measure is ≥ 𝗁^{21}.* (Note 𝗁₁ ≥ 𝗁.) Let N(𝐦)=V(𝐦)^⊥ (Lemmas 5.3, 5.4), or N(𝐦)=O_𝐦W(𝐦) (Lemma 5.4′), and let N=N(𝐦;·) be, for every refined failing path, the (p+1)-plane along the orbit with the value N(𝐦) at x_u.

**Proposition 5.5.** *For the refined failing paths the following holds.*
 (a) *If u is w-free, then y_u ∈ S^-(𝐦)^{[ϱ_\*^{1/10}]}, 𝐯(p_𝐦) ∈ S^-(𝐦), dir(S^-(𝐦),p_𝐦)=N(𝐦)^⊥. If v is w-free, then x_v ∈ S^+(𝐦)^{[ϱ_\*^{1/10}]}, 𝐯(q_𝐦) ∈ S^+(𝐦), and dir(S^+(𝐦),q_𝐦) has distance ≤ ϱ_\*^{1/10} from the value of N at y_v.*
 (b) *If u is w-pure, then 𝗍_u ⊥ N up to w^{1/5}, and [𝐲] ⊥ N(𝐦) up to 2ϱ_\*^{1/10} for the long frames 𝐲 of 𝖣₁(𝐦). If v is w-pure, then 𝗍_v ⊂ N up to w^{1/5}, and the p-plane along the orbit with the value [𝐑] at y_v is contained in N up to 2ϱ_\*^{1/10} for the long frames 𝐑 of 𝖣₁′(𝐦). For the p-planes 𝗍_u,𝗍_v we have to exclude a set of paths of measure ≤ w^{β/60}.*
 (c) *For every i ∈ [u°+K₈,v] there is a function n_i(l̂,ν) with values in Gr(p+1,d) of l̂=(y;e₁,…,e_i) and of an index ν from a set with ≤ 𝗁^{-150} elements, such that for every refined failing path the value N_i of N at y_i has distance ≤ w^{25} from n_i(l̂,ν) for some ν. For every i ∈ [u,v°−K₈] there is a function t_i(R̂,ν′) of R̂=(e_{i+1},…,e_n) and of an index ν′ from such a set, such that the value N_i^x of N at x_i has distance ≤ w^{25} from t_i(R̂,ν′) for some ν′.*

*Proof.* (a) is contained in Lemmas 5.3, 5.4, 5.4′ (for the value at y_v use (4.3)). (b) The statements on frames are (b) of these lemmas; the statements on 𝗍_u,𝗍_v follow with Lemma 5.1(b), since long frames exist. (c) *The function n_i, if u is free.* Let p\*=X_u^{\*\*}=p_{e_{u+1}⋯e_{u+K₈}}, so |p\*−p_𝐦| ≤ Cr^{K₈} ≤ Cw^{80}, and ϵ=w^{60}. Then p\* ∈ S^-(𝐦)^{[ϵ]}, y_u ∈ S^-(𝐦)^{[ϵ]} for (y,l) ∈ 𝖣₁(𝐦), and the pairs (y_u,p\*) are w-free by (4.4), |y_u−p\*| ≥ c₂/5. As m^-(𝖣₁(𝐦)) ≥ 𝗁^{18}, (5.1) gives (1.10) for Σ=S^-(𝐦), 𝗓=p\*. By Lemma 1.5(a) S^-(𝐦) has distance ≤ ϵ^{1/2}=w^{30} from an element S_ν of 𝔖_ϵ(p\*), a set with ≤ 2𝗁^{-100} elements which depends only on p\*. By Lemma 1.1(a),(b) N(𝐦)^⊥=dir(S_ν,p\*) up to Cw^{30}. For i ≥ u+K₈ the letters e_{u+1},…,e_{u+K₈} belong to l̂, and by (4.3) N_i=n_i(l̂,ν):=O_{e_{u+1}⋯e_i}^{-1}dir(S_ν,p\*)^⊥ up to C(w^{30}+r^{K₈}) ≤ w^{25}. *The function n_i, if u is pure.* By Lemma 5.4′(c) the value of N at x_{c′} has distance ≤ w^{30}+ϱ_\*^{1/10} from an element P_ν of 𝓟°′(X_{c′}^{\*\*}). For i ≥ c′+K₈ let n_i(l̂,ν)=O_{e_{c′+1}⋯e_i}^{-1}P_ν. The functions t_i are found in the same way: from S^+(𝐦) and 𝔖_ϵ(Y_v^{\*\*}), Y_v^{\*\*}=q_{e_{v−K₈+1}⋯e_v}, if v is free, and from 𝓟°(Y_c^{\*\*}), if v is pure; here t_i=O_{e_{i+1}⋯e_{v}}(⋯) or O_{e_{i+1}⋯e_c}(⋯), i ≤ v°−K₈. ∎

**5.5 Rigidity.** A (p+1)-plane that is, up to a finite number of possibilities, a function of the left data and also a function of the right data, must come from a strongly heavy (p+1)-sphere. Here we use that N and N^⊥ have the same dimension p+1=d/2.

**Lemma 5.6.** *Let i ∈ [0,5N₀), let 𝓞 be a set of paths on which i is w-free, and for every path in 𝓞 let N be a (p+1)-plane along the orbit. Suppose that there are functions n(l̂,ν),t(R̂,ν′) as in Proposition 5.5(c), with ≤ 𝗁^{-150} indices ν and ≤ 𝗁^{-150} indices ν′, such that for every path in 𝓞 d(N_i,n(l̂,ν)) ≤ w^{25} for some ν and d(N_i^x,t(R̂,ν′)) ≤ w^{25} for some ν′. Then for all paths in 𝓞 outside a set of measure ≤ 𝗁^{50} there is Σ ∈ 𝒮_w° with*

(5.5) y_i,x_i ∈ Σ^{[w⁴]}, *and* dir_i(Σ)=N *or* dir_i(Σ)=N^⊥ *up to w⁴.*

*Proof.* Let λ=(l̂,ν), ϱ̂=(R̂,ν′) and let 𝓔 be the set of the pairs (λ,ϱ̂) such that (l̂,R̂) is a path in 𝓞, d(N_i,n(λ)) ≤ w^{25}, d(N_i^x,t(ϱ̂)) ≤ w^{25}, and neither 𝕊(y_i,x_i;n(λ)) nor 𝕊(y_i,x_i;n(λ)^⊥) has distance ≤ w⁹ from an element of 𝒮_w. We use the measures 𝗆₁ and 𝗆₂ of Lemma 3.1 and the counting measures for ν,ν′; so the left data λ and the right data ϱ̂ have total masses ≤ C𝗁^{-150}. *We claim |𝓔| ≤ 𝗁^{60}.*

For (λ,ϱ̂) ∈ 𝓔 we have d(R_{x−y}n(λ),t(ϱ̂)) ≤ 2w^{25}, y=y_i, x=x_i. Suppose |𝓔|>𝗁^{60}. By Hölder's inequality the triples (λ,λ′,λ″;ϱ̂) with (λ,ϱ̂),(λ′,ϱ̂),(λ″,ϱ̂) ∈ 𝓔 have a measure ≥ |𝓔|³/(C𝗁^{-150})² ≥ 𝗁^{481}. Let y,y′,y″ be the points y_i of λ,λ′,λ″. The triples with |y−y′|<w or |y−y″|<w have a measure ≤ C𝗁^{-600}w^β. For the others we apply Lemma 1.2 to (λ,λ′;ϱ̂) and to (λ,λ″;ϱ̂) with l=p+1, ς=w, ϵ=4w^{25}; so ϵ₁ ≤ w^{11}. *Case* (i): x ∈ G^{[w^{11}]} for one of four circles G with 𝐯(y) ∈ G that depend only on two left data. As (y,x) is w-free, for given left data these x have measure <4w^{ω₁} by (1.7); so these triples have measure ≤ C𝗁^{-600}w^{ω₁}. For the remaining triples each of λ′,λ″ is of type (ii) or (iii) relative to (λ,ϱ̂). For fixed (λ,ϱ̂) at least one half of the remaining pairs (λ′,λ″) are of equal type (they form a product set M×M, M=M_ii ∪ M_iii, and a²+b² ≥ ½(a+b)²); so the triples for which λ′ and λ″ have the same type have a measure ≥ 𝗁^{482}. Hence there are λ,λ′ and a type, say (ii), such that the (λ″,ϱ̂) with this property have a measure ≥ 𝗁^{482}/(C𝗁^{-300}) ≥ 𝗁^{783}. Let Σ=F(y,n(λ))+R𝐯(y′). Then for these (λ″,ϱ̂)

 x ∈ Σ^{[w^{11}]}, d(Σ,𝕊(y,x;n(λ))) ≤ Cw^{11}, y″ ∈ 𝕊(y,x;n(λ))^{[Cw^{11}]} ⊂ Σ^{[w^{10}]},

and (y″,x) is a w-free pair, |y″−x| ≥ c₂/5, since (λ″,ϱ̂) ∈ 𝓔. By Lemma 3.1(b), and since there are ≤ 𝗁^{-300} pairs of indices, the set in (1.9) has (μ×μ)-measure ≥ c𝗁^{1083} ≥ 𝗁^{2000}; the C/T-neighbourhoods do not matter. (By (4.4) all pairs in the w²-neighbourhood of (y_i,x_i) are w-free, because i is w-free on 𝓞, and |y_i−x_i| ≥ c₂/3; so the C/T-neighbourhood of the set of our pairs is contained in the set in (1.9).) So Σ ∈ 𝒮_w. But 𝕊(y,x;n(λ)) has distance ≤ Cw^{11} from Σ, and (λ,ϱ̂) ∈ 𝓔, which is a contradiction. In the case (iii) n(λ) is replaced by n(λ)^⊥. This proves the claim.

Now let a path in 𝓞 be given and choose ν,ν′ for it. If (λ,ϱ̂) ∉ 𝓔, then there is Σ₁ ∈ 𝒮_w with distance ≤ w⁹ from 𝕊(y_i,x_i;U), U=n(λ) or U=n(λ)^⊥, and Σ ∈ 𝒮_w° with d(Σ,Σ₁) ≤ w⁵. So (5.5) holds by Lemma 1.1(a),(b). The other paths have measure ≤ |𝓔|. ∎

**5.6 The planes Π_i.** By Lemmas 1.4(b) and 3.1, for all paths outside a set of measure ≤ Cw^{ω₁} and all i for which (y_i,x_i) is a w-free pair, two elements Σ,Σ′ ∈ 𝒮_w° with y_i,x_i ∈ Σ^{[w^{7/2}]}∩Σ′^{[w^{7/2}]} have distance ≤ w². (By the proof of Lemma 1.4(b), if one w-free pair of points lies in Σ^{[w^{7/2}]} ∩ Σ′^{[w^{7/2}]} ⊂ L^{[3w^{3/2}]}, d(Σ,Σ′) ≥ w², then μ(L^{[w/2]})<w^{ω₁}, so all pairs of points of L^{[w/2]} together have measure <w^{2ω₁}. By Lemma 3.1 the paths with y_i,x_i ∈ L^{[3w^{3/2}]} then have measure ≤ Cw^{2ω₁}, and there are ≤ 4𝗁^{-4000} pairs (Σ,Σ′).) *If there is Σ ∈ 𝒮_w° with y_i,x_i ∈ Σ^{[w^{7/2}]}, we say that Π_i exists, and let Π_i=dir_i(Σ);* this is a (p+1)-plane along the orbit, well-defined up to Cw².

**Lemma 5.7.** *Let 𝓞 be a set of paths, 0 ≤ i<i⁺ ≤ 5N₀, and suppose that i and i⁺ are w-free on 𝓞 and all times between them are w-pure on 𝓞. For all paths in 𝓞 outside a set of measure ≤ w^{β/6}, for which Π_i and Π_{i⁺} exist, the following holds.*
 (a) *If i⁺=i+1, then Π_i and Π_{i⁺} are not orthogonal up to ½.*
 (b) *If i⁺ ≥ i+2, then 𝗍_{i+1} ⊂ Π_i up to 2w^{1/4} and 𝗍_{i⁺−1} ⊂ Π_{i⁺} up to 2w^{1/4}. The first statement does not use that Π_{i⁺} exists or that i⁺ is free, and conversely.*

*Proof.* (b) is Lemma 4.3 with 𝓑=𝒮_w°, ϵ=w^{7/2}, |i−j|=1. (a) Let Σ,Σ′ ∈ 𝒮_w° with y_i,x_i ∈ Σ^{[w^{7/2}]}, y_{i+1},x_{i+1} ∈ Σ′^{[w^{7/2}]}, e=e_{i+1}. Then y_i,x_i ∈ (ẽΣ′)^{[w^{10/3}]}, and dir_i(ẽΣ′)=Π_{i+1} up to w^{10/3} by (4.2), since Cr^{-2}w^{7/2} ≤ w^{10/3}. If the planes are orthogonal up to ½, then y_i ∈ S₁^{[w³]} by Lemma 1.1(d), where dim S₁=2 and S₁ depends only on Σ,Σ′,e. By Lemma 3.1 these paths have measure ≤ C𝗁^{-4000}w^{3β} ≤ w^β. ∎

**Proposition 5.8.** *Suppose, in the situation of Proposition 5.5, that each i ∈ 𝖨 is w-free on 𝒬 or w-pure on 𝒬, and that this is contained in the definition of 𝒬. For all refined failing paths outside a set of measure ≤ 𝗁^{45} the planes Π_i exist for all w-free times i ∈ 𝖨, for each of these i there is Σ ∈ 𝒮_w° with* y_i,x_i ∈ Σ^{[w⁴]} *(this is* (5.5)*), and*

 either (type T) Π_i=N up to w^{3/2} *for all w-free* i ∈ 𝖨, or (type N) Π_i=N^⊥ up to w^{3/2} *for all w-free* i ∈ 𝖨.

*Moreover, let i⁻<i⁺, i⁺−i⁻ ≥ 2, and suppose that all times between i⁻ and i⁺ are w-pure on 𝒬. If i⁻ ∈ 𝖨 is w-free on 𝒬, then 𝗍_{i⁻+1} ⊂ Π_{i⁻} up to 2w^{1/4}; if i⁺ ∈ 𝖨 is w-free on 𝒬, then 𝗍_{i⁺−1} ⊂ Π_{i⁺} up to 2w^{1/4}.*

*Proof.* By Proposition 5.5(c) and Lemma 5.6 for each free i ∈ 𝖨 the plane Π_i exists and is N or N^⊥ up to Cw² (outside a set of measure ≤ 𝗁^{50}; the number of the times is ≤ 5N₀). Let i<i⁺ be consecutive free times in 𝖨, and suppose that Π_i=N, Π_{i⁺}=N^⊥, or conversely. If i⁺=i+1, this contradicts Lemma 5.7(a). If i⁺ ≥ i+2, then 𝗍_{i+1} is contained in both planes up to 3w^{1/4}, because 𝗍_{i+1} and 𝗍_{i⁺−1} agree up to w^{1/3}; this is not possible. So the type is constant. The last claim is Lemma 5.7(b). ∎

**5.7 Comparison with known spheres.**

**Lemma 5.9.** *Let u be w-free, and suppose that S^-(𝐦) is given as in Proposition 5.5(a). For every 𝐦 ∈ 𝖥₁ let 𝓣(𝐦) ⊂ Gr(p+3,d+2) be a set with ≤ 𝗁^{-2500} elements. For all refined failing paths outside a set of measure ≤ w^{ω₁/2} the following holds: if y_u,x_u ∈ Σ^{[w³]} for some Σ ∈ 𝓣(𝐦), then dir_u(Σ)=N^⊥ up to w. If v is w-free, then in the same way, for sets 𝓣(𝐦) with ≤ 𝗁^{-2500} elements: if y_v,x_v ∈ Σ^{[w³]} for some Σ ∈ 𝓣(𝐦), then dir_v(Σ)=N up to w.*

*Proof.* Let 𝐦 ∈ 𝖥₁, Σ ∈ 𝓣(𝐦) and 𝖣_Σ the set of the (y,l) ∈ 𝖣₁(𝐦) with y_u ∈ Σ^{[w³]}. We may suppose p_𝐦 ∈ Σ^{[2w³]}, since |x_u−p_𝐦| ≤ Cr^{v−u}. If m^-(𝖣_Σ) ≤ C₁w^{ω₁}, we put the paths with (y,l) ∈ 𝖣_Σ into the exceptional set; altogether these paths have a measure ≤ C𝗁^{-2500}w^{ω₁} ≤ w^{ω₁/2}. Otherwise, if C₁ is large enough, there are by (i) in 5.1 (with w^{1/(100p)} in the place of 𝗁^{2/β}; note w^{β/(100p)}<w^{ω₁}) and Lemma 5.1(a) chords a₁,…,a_{p+1} of 𝖣_Σ with a common base point such that dist(a_j,span(a₁,…,a_{j−1})) ≥ w^{1/(100p)} for j ≤ p and ≥ w^{6/5} for j=p+1. As in the proof of Lemma 5.1(b), the a_j have distance ≤ Cw³ from dir(Σ,p_𝐦) and ≤ Cϱ_\*^{1/10} from N(𝐦)^⊥=dir(S^-(𝐦),p_𝐦). So by (ii) both (p+1)-planes have distance ≤ Cw³w^{-6/5−1/100} ≤ w^{3/2} from span(a₁,…,a_{p+1}). The proof at v is the same. ∎

**Lemma 5.10.** *Let u be w-pure and v w-free on 𝒬 (the existence of c′ is not needed). For all failing paths outside a set of measure ≤ w^{β/60}+w^{ω₁/2}: if Π_v exists, then 𝗍_u is not contained in Π_v up to w^{1/10}. The same holds, if u is w-free and v is w-pure, for Π_u and 𝗍_v.*

*Proof.* Let 𝐦 ∈ 𝖥 be outside the exceptional set of Lemma 5.1(b), and let 𝐲 be a long frame of 𝖣(𝐦). For Σ ∈ 𝒮_w° let 𝖣_Σ′ be the set of the R ∈ 𝖣′(𝐦) for which there is (y,l) ∈ 𝖣(𝐦) such that the path (y;l,𝐦,R) is not exceptional in Lemma 5.1(b), y_v,x_v ∈ Σ^{[w^{7/2}]}, and 𝗍_u ⊂ dir_v(Σ) up to w^{1/10}. The Σ with m^+(𝖣_Σ′) ≤ C₁w^{ω₁} give an exceptional set of measure ≤ w^{ω₁/2}, as before. Suppose that m^+(𝖣_Σ′)>C₁w^{ω₁}. Let U=dir(Σ,q_𝐦). For the chords b of 𝖣_Σ′ we have |P_{U^⊥}b| ≤ Cw^{7/2}, as in the proof of Lemma 5.1(b). Let G=O_𝐦^{-1}[𝐲] ∈ Gr(p,d); this is up to Cr^{v−u} the value at y_v of the p-plane along the orbit with the value [𝐲] at x_u, which is 𝗍_u up to 2w^{1/4}. So |P_{U^⊥}g| ≤ 2w^{1/10} and |P_Ug| ≥ ½ for all unit vectors g ∈ G. By (5.2) and (ii) in 5.1 |⟨b,g⟩| ≤ ϱ_\*^{1/2}w^{-1/100}, so |⟨P_Ub,P_Ug⟩| ≤ Cw^{7/2}. As dim U=p+1 and dim P_UG=p, all chords b of 𝖣_Σ′ have distance ≤ Cw^{7/2} from the line U∩(P_UG)^⊥. By Lemma 5.1(a) m^+(𝖣_Σ′) ≤ Cw^{ω₁}. For C₁>C this is a contradiction.

*The second case.* Let u be w-free and v w-pure, let 𝐦 ∈ 𝖥 be outside the exceptional set of Lemma 5.1(b), and let 𝐑 be a long frame of 𝖣′(𝐦). For Σ ∈ 𝒮_w° let 𝖣_Σ be the set of the (y,l) ∈ 𝖣(𝐦) for which there is R ∈ 𝖣′(𝐦) such that the path (y;l,𝐦,R) is not exceptional in Lemma 5.1(b), y_u,x_u ∈ Σ^{[w^{7/2}]}, and 𝗍_v ⊂ dir_u(Σ) up to w^{1/10}. The Σ with m^-(𝖣_Σ) ≤ C₁w^{ω₁} are treated as before. Otherwise let U=dir(Σ,p_𝐦) (note p_𝐦 ∈ Σ^{[2w^{7/2}]}) and G=O_𝐦[𝐑]. By (4.3) G is up to Cr^{v−u} the value at x_u of the p-plane along the orbit with the value [𝐑] at y_v, and this p-plane is 𝗍_v up to 2w^{1/4}. So |P_{U^⊥}g| ≤ 2w^{1/10} and |P_Ug| ≥ ½ for the unit vectors g ∈ G. The chords a of 𝖣_Σ satisfy |P_{U^⊥}a| ≤ Cw^{7/2} and, by (5.2) and (ii), |⟨a,g⟩| ≤ ϱ_\*^{1/2}w^{-1/100}. So they have distance ≤ Cw^{7/2} from the line U ∩ (P_UG)^⊥, and m^-(𝖣_Σ) ≤ Cw^{ω₁} by the first claim of Lemma 5.1(a), a contradiction for C₁>C. ∎

**Lemma 5.11 (S^± and the neighbouring gaps).** *We are in the situation of Proposition 5.5. For 𝗓 ∈ B₀ let 𝔖(𝗓)=𝔖_ϵ(𝗓) be the set of Lemma 1.5 with ϵ=ϱ_\*^{1/11}; it has ≤ 2𝗁^{-100} elements.*
 (a) *Let v be w-free. For every refined failing path there is B ∈ 𝔖(Y_v^\*) with y_v,x_v ∈ B^{[ϱ_\*^{1/23}]} and dir_v(B)=N up to ϱ_\*^{1/23}. If j ∈ [v,v+4K₈] is w-pure on 𝒬, then 𝗍_j ⊂ N up to 2w^{1/4} for all refined failing paths outside a set of measure ≤ w^{β/6}.*
 (b) *Let u be w-free. For every refined failing path there is B ∈ 𝔖(X_u^\*) with y_u,x_u ∈ B^{[ϱ_\*^{1/23}]} and dir_u(B)=N^⊥ up to ϱ_\*^{1/23}. If j ∈ [u−4K₈,u] is w-pure on 𝒬, then 𝗍_j ⊂ N^⊥ up to 2w^{1/4} for all refined failing paths outside a set of measure ≤ w^{β/6}.*

*Proof.* (a) Let 𝗓=Y_v^\*. It depends only on 𝐦, and |𝗓−q_𝐦| ≤ Cϱ_\*. By Proposition 5.5(a) 𝗓 ∈ S^+(𝐦)^{[ϵ]}, and x_v ∈ S^+(𝐦)^{[ϵ]} for R ∈ 𝖣₁′(𝐦). The pairs (𝗓,x_v) are w-free by (4.4), and |𝗓−x_v| ≥ c₂/5. As m^+(𝖣₁′(𝐦)) ≥ 𝗁^{18}, (5.1) and Lemma 1.5 (with x in the place of y) show that S^+(𝐦) has distance ≤ ϵ^{1/2}=ϱ_\*^{1/22} from an element B of 𝔖(𝗓). The statement on dir_v(B) follows from Proposition 5.5(a) and Lemma 1.1(b). The point 𝗓 is a function of the left datum l̂=(y;e₁,…,e_v). So the last claim is Lemma 4.3 with i=v ≤ j, 𝓑(l̂)=𝔖(Y_v^\*) and ϱ_\*^{1/23} in the place of ϵ. (b) is symmetric: X_u^\* is a function of the right datum (e_{u+1},…,e_n). ∎

*Remark.* The spheres S^+ are known from the left, and Lemma 5.11 concerns the gaps on the right of v; there is no such statement for the gaps on the left of v.

*Remark.* `AUDIT-C-GAP-EVEN-DIMENSIONS.md`, Sections 4 and 5, contains second derivations of Lemma 5.4 (p+2 independent chords of 𝖣(𝐦) would determine [𝐑], and the planes are counted with pairs, without the Bonferroni inequality) and of Lemma 5.6 (with pairs in place of triples).

## 6. The decision tree

**6.1 Statements over an interval.** To divide the set of the paths we need functions with short ranges. Let 0 ≤ i₁ ≤ i₂ ≤ 5N₀, and let a scale K_\* be given. The *truncated orbit over* [i₁,i₂] of a path is

 ŷ_i=(e_{i₁+1}⋯e_i)^{-1}(Y_{i₁}^\*), x̂_i=e_{i+1}⋯e_{i₂}(X_{i₂}^\*), i₁ ≤ i ≤ i₂.

A *statement over* [i₁,i₂] is a statement about the truncated orbit over [i₁,i₂] and the points Y_i^\*,X_i^\*, i₁ ≤ i ≤ i₂; *it is a function of the path with the range (i₁−K_\*,i₂+K_\*].* By (3.3), and since y_i=(e_{i₁+1}⋯e_i)^{-1}(y_{i₁}), x_i=e_{i+1}⋯e_{i₂}(x_{i₂}), we have |ŷ_i−y_i| ≤ Cϱ_\*r^{i−i₁}, |x̂_i−x_i| ≤ Cϱ_\*r^{i₂−i}. Planes along the truncated orbit are defined by (4.1) with ŷ_i instead of y_i. 𝗈(e_{i+1},y_{i+1})^{-1} is the orthogonal part of (e_{i+1}^{-1})′(y_i), a Lipschitz function of y_i for |y_i−p_{e_{i+1}}| ≥ c₂/4. *So, if two planes along the orbit and along the truncated orbit have at one time i ∈ [i₁,i₂] a distance ≤ ϵ, then they have at all these times a distance ≤ ϵ+Cϱ_\*.* We use the following notation for the truncated orbit. For a w-pure time i let 𝗍̂_i be the p-plane defined by dir(L,ŷ_i), where L=L(Y_i^\*,X_i^\*) ∈ H_w is a fixed measurable choice with Y_i^\*,X_i^\* ∈ L^{[w]}. For a w-free time i we say that Π̂_i *exists*, if there is Σ ∈ 𝒮_w° with ŷ_i,x̂_i ∈ Σ^{[2w⁴]}, and Π̂_i is the (p+1)-plane defined by dir(Σ,ŷ_i) for the first such Σ in a fixed enumeration of 𝒮_w°. *For all paths outside a set of measure ≤ w^{ω₁/2}* (Lemmas 4.1, 1.4(b)), and up to Cw^{2/5} and Cw²: 𝗍̂_i=𝗍_i; if Π̂_i exists, then Π_i exists and Π̂_i=Π_i; and if there is Σ ∈ 𝒮_w° with y_i,x_i ∈ Σ^{[w⁴]}, then Π̂_i exists.

**6.2 Classes.** We start with the set of all paths, and divide it step by step according to the values of finitely many functions with given ranges; which functions are used may depend on the values found before. The sets that occur are called *classes*. A class 𝒬 is *finished*, if there is a window (u,v) with a splitting such that the ranges of all functions used for 𝒬 are compatible with this splitting, and

 *either* |𝒬| ≤ w₀^{ω₁/9} (we say that 𝒬 is *small*), *or* (u,v) is good for 𝒬.

Then 𝒬 is admissible for (u,v) by 3.4, and by (3.5) and 5.1

(6.1) 𝒮(𝒬;u,v) ≤ C max(w₀^{ω₁/9},𝖬^{-c_\*}) ≤ T^{-ε\*}, ε\*=K min(c_\*,b₀ω₁/9)/(2N₀),

since 𝖬^{-1} ≤ ϱ_\* ≤ r^K. The number of the steps is bounded (it depends only on N₀). *We show that all classes can be finished;* this proves Proposition 3.2. (Splittings are defined only for K_\* ≤ N₀−(v−u) ≤ 3K_\*; so all windows satisfy v−u ≥ N₀−3K_S. In detail: those of Propositions 6.1, 6.2 and of Cases 1, 3 satisfy K′=N₀−(v−u) ≤ 3K<K_S, those of Case 2 satisfy K′ ≤ 3K_S, and the windows (0,N₀−2K), (0,N₀−2K_S) are used for small classes.) *We always consider classes that are not small:* a class that is small is finished, with any window which is used in the step where its last function was introduced (all functions used up to this step are compatible with a splitting of this window; if only basic functions were used, we take the window (0,N₀−2K), and in Case 2 below, after the introduction of the functions "i is w_S-free", the window (0,N₀−2K_S)). In order to show that a window is good for 𝒬, we suppose that it is not good and find a contradiction for the (refined) failing paths; for them all functions used for 𝒬 have the same values as on 𝒬, and they have measure ≥ 𝗁^{21}. So we may neglect sets of paths of measure ≤ 𝗁^{22}. By (3.1) all powers w^{cω₁},w^{cβ}, and for K_\*=K also w₀^{cω₁}, c ≥ 1/100, are smaller.

*Basic functions.* For the scale K and 0 ≤ i ≤ 5N₀ let the functions "i is w₀-free" and "i is w₁-free" be given; their ranges are (i−K,i+K]. *We write 0-free, 0-pure, 1-free, 1-pure.* As a range of length 2K meets at most one of the sets (−∞,u],𝖨₁,…,𝖨_k,(v,∞) of a splitting with K′ ≥ K, basic functions are compatible with every splitting. *In a class which is not small, every 1-pure time is 0-pure, and every 0-free time is 1-free.* For let i be 1-pure for a path, so y_i,x_i ∈ L^{[2w₁]}, L ∈ H_{w₁}. We apply Lemma 1.6 to w₁,w₁^{4/5},w₁^{(4/5)²},…; as w₀=w₁^{(4/5)^{25}}, for all paths outside a set of measure ≤ Cw₀^{3ω₁/4} L belongs to H_{w₀}, and as Y_i^\*,X_i^\* ∈ L^{[w₁]} ⊂ L^{[w₀]}, the time i is 0-pure. So a class with a time that is 1-pure and 0-free is small.

A *gap* g=(α,ω_g) consists of a 1-free time α<5N₀ and of ω_g ∈ (α+1,5N₀]∪{∞}, such that all times i with α<i<ω_g, i ≤ 5N₀, are 1-pure, and ω_g is 1-free or ω_g=∞. Its length is |g|=ω_g−α. We say that the times between α and ω_g are *in* g. By Lemma 4.1 the p-planes 𝗍_i=𝗍_i^{w₁} of all times i in g agree up to w₁^{1/3}, for all paths outside a set of measure ≤ w₁^{β/21}. *We write 𝗍_g for this p-plane along the orbit.* Every 1-pure time i ≤ 5N₀ that has a 1-free time before it belongs to exactly one gap.

*Remark (the two levels).* Let [i₁,i₂] be an interval of 0-pure times, and let i₁ and i₂ be 1-pure. By Lemma 4.1(a),(b) 𝗍_{i₁}=𝗍_{i₁}^{w₀}=𝗍_{i₂}^{w₀}=𝗍_{i₂} up to Cw₀^{1/3}, for all paths outside a set of measure ≤ w₀^{β/21}. So

(6.2) *let i₁<i₂ be 1-pure times such that all times in [i₁,i₂] are 0-pure; if 𝗍_{i₁} ⊥ 𝗍_{i₂} up to ½ for all paths in 𝒬 outside a set of measure ≤ w₀^{ω₁/8}, then 𝒬 is small.*

(For gaps g=(α,ω), g′=(α′,ω′) with ω ≤ α′ and no 0-free time in [ω,α′] we take i₁=ω−1, i₂=α′+1; these times are 1-pure, so 0-pure.)

*Complements.* For B ∈ Gr(p+1,d) and 𝗀 ∈ Gr(p,d) let f be a unit vector of 𝗀 for which |P_Bf| is maximal (a fixed measurable choice), and let B⊖𝗀 ∈ Gr(p,d) be the orthogonal complement of P_Bf in B, if P_Bf≠0, and a fixed p-plane otherwise. (For p=1 this is the line in the plane B that is orthogonal to the projection of the line 𝗀.) *Let 0<ϵ ≤ σ/2, and let 𝗋 ∈ Gr(p,d).*

(6.2a) *If 𝗋 ⊂ B up to ϵ, 𝗋 ⊥ 𝗀 up to ϵ, and ‖P_BP_𝗀‖ ≥ σ, then d(𝗋,B⊖𝗀) ≤ 3ϵ/σ.*

Indeed for a unit vector 𝗑 ∈ 𝗋 we have |⟨P_B𝗑,P_Bf⟩|=|⟨P_B𝗑,f⟩| ≤ |⟨𝗑,f⟩|+|𝗑−P_B𝗑| ≤ 2ϵ, so 𝗑 has distance ≤ ϵ+2ϵ/σ from B⊖𝗀. We use (6.2a) when B and 𝗀 are, up to small errors, functions of the data on one side of a time, and we apply it to these functions.

**6.3 A long gap near the beginning of the window.** In 6.3 and 6.4 the scale is K, w=w₁, and all basic functions are given on 𝒬. (The proofs use that 𝒬 is not small. At the scale K this is automatic: if a window is not good for 𝒬, all failing paths lie in 𝒬, so |𝒬| ≥ 𝗁³>w₀^{ω₁/9}.)

**Proposition 6.1.** *Let 𝒬 be a class on which all basic functions are constant. Let z ≤ 3N₀ be a 1-free time and g=(α,ω_g) a gap with z ≤ α ≤ z+3K₈, |g| ≥ K₃. Suppose that all other functions used for 𝒬 have ranges in (−∞,α+19K]. Let z⁺=α+K₈, J=[z+N₀−2K,z+N₀−K]. Then one of the following statements holds.*

(A) *There are 1-free times v₁,v₀ ∈ J, v₀−v₁ ≥ K/2. Let 𝖺 be the statement over [ω_g−1,v₁]: "Π̂_{v₁} exists, and 𝗍̂_{ω_g−1} ⊂ Π̂_{v₁} up to w^{1/9}." If 𝖺 is wrong on 𝒬, then (z,v₀) is good for 𝒬. If 𝖺 is true on 𝒬, then (z⁺,v₁) is good for 𝒬.*

(B) *There is a time v ∈ J such that all times in (v−K/4,v] are 1-pure. Let g_c=(i_c,·) be the gap that contains v; so v−i_c ≥ K/4.*
 (B0) *If g_c=g, then (z⁺,v) is good for 𝒬. Otherwise i_c ≥ ω_g.*
 (B1) *Let g_c≠g and let 𝖻 be the statement over [ω_g−1,i_c+1]: "𝗍̂_{ω_g−1} ⊥ 𝗍̂_{i_c+1} up to w^{1/7}." If 𝖻 is wrong on 𝒬, then (z⁺,v) is good for 𝒬.*
 (B2) *Let 𝖻 be true on 𝒬, and suppose that (z,v) is not good for 𝒬. Then* 𝗍_g ⊂ N^⊥ up to w^{1/16} *for all refined failing paths of (z,v) outside a set of measure ≤ w₀^{ω₁/8}.*
 (B3) *Let 𝖻 be true on 𝒬, and let 𝖼 be the statement over [ω_g−1,i_c+1]: "For every 1-free time i ∈ [ω_g,i_c−K₈] the (p+1)-plane Π̂_i exists, and 𝗍̂_{ω_g−1} ⊂ Π̂_i, Π̂_i ⊥ 𝗍̂_{i_c+1} up to w^{1/18}." If 𝖼 is wrong on 𝒬, then (z,v) is good for 𝒬.*

*In all cases the windows have K ≤ K′ ≤ 3K and have a splitting with all intervals* 𝖨_h ⊂ (α+20K,α+K₃−20K]*, and all functions used for 𝒬, and* 𝖺,𝖻,𝖼, *are compatible with it.*

*Proof. The windows.* If the 1-free times in J lie in an interval of length <K/2, then J contains an interval of 1-pure times with ≥ K/4 elements, and we take for v its last element; so (A) or (B) holds. We have u ∈ {z,z⁺}, z⁺ ≤ z+4K₈, and v ∈ J, so K ≤ K′ ≤ 2K+4K₈ ≤ 3K, and v ≤ 4N₀. The intervals 𝖨_h of length 6K′ with distances ≥ 6K′ fit into (α+20K,α+K₃−20K], since (2k−1)·18K ≤ 60kK ≤ K₃−40K; and u+6K′ ≤ α+K₈+18K ≤ α+20K, v−6K′ ≥ α+K₃. *Ranges:* 𝖺,𝖻,𝖼 have ranges in (ω_g−1−K,∞), and ω_g−1−K ≥ α+K₃−20K; so these ranges can meet only the set (v,∞) of the splitting. The other functions have ranges in (−∞,α+19K], which can meet only (−∞,u]. (If ω_g=∞, then J contains no 1-free time, and we are in the case (B0).) Since z is 1-free, there is a gap g_c that contains v. If g_c≠g, then v>ω_g, as v>α, and i_c ≥ ω_g.

(A) *Let 𝖺 be wrong on 𝒬 and suppose that (z,v₀) is not good.* Both ends are 1-free, and in 5.4 𝖨=[z+K₈,v₀−K₈]. Since v₁>α, we have ω_g ≤ v₁, so ω_g,v₁ ∈ 𝖨. By Proposition 5.8 for all refined failing paths outside a set of measure ≤ 𝗁^{44} Π̂_{v₁} exists, Π_{v₁}=Π_{ω_g} up to 2w^{3/2}, and 𝗍_g ⊂ Π_{ω_g} up to 2w^{1/4}. So 𝖺 is true for them, a contradiction. (By (5.5) there is Σ ∈ 𝒮_w° with y_{v₁},x_{v₁} ∈ Σ^{[w⁴]}, so that Π̂_{v₁} exists.) *Let 𝖺 be true on 𝒬 and suppose that (z⁺,v₁) is not good.* The time z⁺ lies in g, v₁ is 1-free. By Lemma 5.10 for most failing paths 𝗍_{z⁺} is not contained in Π_{v₁} up to w^{1/10}. But 𝗍_{z⁺}=𝗍_g up to w^{1/3}, and 𝖺 is true. This is a contradiction.

(B0),(B1) *Suppose that (z⁺,v) is not good.* Both ends are 1-pure. By Lemma 5.2 𝗍_{z⁺} ⊥ 𝗍_v up to w^{1/5} for most failing paths, where 𝗍_{z⁺}=𝗍_g, 𝗍_v=𝗍_{g_c} up to w^{1/3}. If g_c=g, this is impossible. If g_c≠g, then 𝖻 is true for these paths.

(B2) The time u=z is 1-free, v is 1-pure, and c=i_c is a time as in Lemma 5.4: i_c is 1-free, i_c+1,…,v are 1-pure, i_c−z ≥ ω_g−α ≥ K₃ and v−i_c ≥ K/4. So N is defined, and u°=z, v°=i_c. By (6.2) and 𝖻 there is a 0-free time in [ω_g,i_c]. *Let i₀ be the last one.* We consider the set 𝓧₁ of all pairs of a refined failing path (y;l,𝐦,R⁰) and a p-tuple 𝐑\*=(R¹,…,R^p) of words of 𝖣₁′(𝐦), for which 𝐑=(R⁰,…,R^p) is a long frame and ‖P_NP_{𝗍_g}‖>w^{1/16}. (This norm does not depend on the time.) Let 𝐤=e_{i₀+1}⋯e_v, R̂=(e_{i₀+1},…,e_n), and let

 t(R̂,𝐑\*)=O_𝐤span{J(p_{R^j}−q_𝐤)−J(p_{R⁰}−q_𝐤): 1 ≤ j ≤ p}.

As |q_𝐤−q_𝐦| ≤ Cr^{v−i₀} ≤ Cϱ^{1/5}, this is up to ϱ^{1/6} the value at x_{i₀} of the p-plane along the orbit with the value [𝐑] at y_v (use (ii) in 5.1). This p-plane is contained in N up to 2ϱ^{1/10} by Proposition 5.5(b), and by Lemma 5.1(b) it is equal to 𝗍_v, that is to 𝗍_{g_c}, up to 2w^{1/4}, except for a set of measure ≤ w^{β/60}. By 𝖻 it is orthogonal to 𝗍_g up to 2w^{1/7}. *Now N and 𝗍_g are known from the left:* by Proposition 5.5(c) N_{i₀} has distance ≤ w^{25} from n_{i₀}(l̂,ν) for one of ≤ 𝗁^{-150} indices ν, l̂=(y;e₁,…,e_{i₀}), as i₀ ≥ ω_g ≥ z+K₈; and by 4.2 the value of 𝗍_{ω_g−1} at y_{ω_g−1} is up to Cw^{2/5} a function of y_{ω_g−1}, so its value at y_{i₀} is up to Cw^{2/5} a function 𝗀(l̂) ∈ Gr(p,d) of l̂. Let n(l̂,ν)=n_{i₀}(l̂,ν)⊖𝗀(l̂). For an element of 𝓧₁ and the right index ν the value of our p-plane at y_{i₀} is contained in n_{i₀}(l̂,ν) up to 2w^{25} and orthogonal to 𝗀(l̂) up to 3w^{1/7}, and ‖P_{n_{i₀}(l̂,ν)}P_{𝗀(l̂)}‖ ≥ ½w^{1/16}. So it has distance ≤ Cw^{1/7−1/16} from n(l̂,ν) by (6.2a). Hence for the elements of 𝓧₁, with some ν,

 d(R_{x_{i₀}−y_{i₀}}n(l̂,ν),t(R̂,𝐑\*)) ≤ Cw^{1/7−1/16} ≤ w^{1/22} ≤ w₀⁶.

*We apply Lemma 4.2 at the time i₀ and the level w₀.* The pair (y_{i₀},x_{i₀}) is w₀-free, since i₀ is 0-free. All times i₀+1,…,i_c+1 are 0-pure (i_c+1 is 1-pure), so by Lemma 4.1 at the level w₀ the p-plane dir_{i₀+1}(L), L ∈ H_{w₀}, y_{i₀+1},x_{i₀+1} ∈ L^{[2w₀]}, is equal to 𝗍_{i_c+1}^{w₁}=𝗍_{g_c} up to Cw₀^{1/3}, and (R) holds. So 𝓧₁ has a measure ≤ 2w₀^{ω₁/7}; this includes the exceptional sets of Lemma 5.1(b) and of Lemma 4.1 for both levels, which have measures ≤ w^{β/60}+w₀^{β/21}. For every refined failing path the 𝐑\* for which 𝐑 is a long frame have (m^+)^p-measure ≥ (𝗁₁/2)^p ≥ 𝗁, by (i) in 5.1 (here 𝖣₁′=𝖣′). So the refined failing paths with ‖P_NP_{𝗍_g}‖>w^{1/16} have a measure ≤ 4𝗁^{-1}w₀^{ω₁/7}+w^{β/60} ≤ w₀^{ω₁/8}.

(B3) *Suppose that (z,v) is not good.* We have 𝖨=[z+K₈,i_c−K₈]. If there is no 1-free time i ∈ [ω_g,i_c−K₈], then 𝖼 is true. Otherwise ω_g ∈ 𝖨. By Proposition 5.8 for most refined failing paths the (p+1)-planes Π̂_i exist for all 1-free i ∈ [ω_g,i_c−K₈], they are all equal to N, or all equal to N^⊥, up to 2w^{3/2}, and 𝗍_g ⊂ Π_{ω_g} up to 2w^{1/4}. By (B2) 𝗍_g ⊂ N^⊥ up to w^{1/16}. So Π_{ω_g}=N is impossible, and Π_i=N^⊥ for all these i. By Proposition 5.5(b) 𝗍_{g_c}=𝗍_v ⊂ N up to 2w^{1/5}. So 𝖼 is true for these paths. ∎

*Remark.* `AUDIT-D-GAP-EVEN-DIMENSIONS.md`, Section 9, contains a second derivation of (B2) without the frames 𝐑: the p-plane 𝗍_{i_c+1} takes the place of the one with the value [𝐑] at y_v, so the right data are R̂ alone.

**6.4 A long gap near the end of the window.** We need the mirror image of a part of Proposition 6.1.

**Proposition 6.2.** *Let 𝒬 be a class on which all basic functions are constant. Let z ∈ [N₀,4N₀] be a 1-free time and g=(α,ω_g) a gap with z−3K₈ ≤ ω_g ≤ z, |g| ≥ K₃. Suppose that all other functions used for 𝒬 have ranges in (ω_g−19K,∞). Let z^-=ω_g−K₈, J^-=[z−N₀+K,z−N₀+2K]. Then one of the following statements holds.*

(A^-) *There are 1-free times u₀,u₁ ∈ J^-, u₁−u₀ ≥ K/2. Let 𝖺^- be the statement over [u₁,α+1]: "Π̂_{u₁} exists, and 𝗍̂_{α+1} ⊂ Π̂_{u₁} up to w^{1/9}." If 𝖺^- is wrong on 𝒬, then (u₀,z) is good for 𝒬. If 𝖺^- is true on 𝒬, then (u₁,z^-) is good for 𝒬.*

(B^-) *There is a time u ∈ J^- such that all times in [u,u+K/4) are 1-pure. Let ω_u ≤ ω_g be the first 1-free time after u; so ω_u−u ≥ K/4. If ω_u=ω_g, then (u,z^-) is good for 𝒬. If ω_u<ω_g, then ω_u ≤ α; let 𝖻^- be the statement over [ω_u−1,α+1]: "𝗍̂_{ω_u−1} ⊥ 𝗍̂_{α+1} up to w^{1/7}." If 𝖻^- is wrong on 𝒬, then (u,z^-) is good for 𝒬. If 𝖻^- is true on 𝒬, and if (u,z) is not good for 𝒬, then* 𝗍_g ⊂ N up to w^{1/16} *for all refined failing paths of (u,z) outside a set of measure ≤ w₀^{ω₁/8}.*

*The windows have K ≤ K′ ≤ 3K and a splitting with* 𝖨_h ⊂ (ω_g−K₃+20K,ω_g−20K]*, and all functions used for 𝒬, and* 𝖺^-,𝖻^-*, are compatible with it.*

*Proof.* This is the proof of Proposition 6.1 (A), (B0)–(B2) after the exchange of left and right. (It is written out in full in `AUDIT-D-GAP-EVEN-DIMENSIONS.md`, Section 6; here is that proof in the notation of this text.)

*The windows.* If the 1-free times in J^- lie in an interval of length <K/2, then J^- contains an interval of 1-pure times with ≥ K/4 elements, and we take for u its first element; so (A^-) or (B^-) holds. In (B^-) the time ω_g is 1-free and >u+K/4, so ω_u exists and u+K/4 ≤ ω_u ≤ ω_g. We have u ∈ J^- and v ∈ {z,z^-}, z−4K₈ ≤ z^- ≤ z−K₈, so K ≤ K′=N₀−v+u ≤ 2K+4K₈ ≤ 3K, u ≥ K and v ≤ 4N₀. The intervals 𝖨_h of length 6K′ with distances ≥ 6K′ fit into (ω_g−K₃+20K,ω_g−20K], since (2k−1)·18K ≤ 60kK ≤ K₃−40K; and u+6K′ ≤ z−N₀+20K ≤ ω_g−K₃+20K, v−6K′ ≥ z^-−18K ≥ ω_g−20K. *Ranges:* those of 𝖺^-,𝖻^- lie in (−∞,α+1+K], and α+1+K ≤ ω_g−K₃+20K, so they can meet only (−∞,u]. The other functions have ranges in (ω_g−19K,∞), which can meet only (v,∞).

(A^-) *Let 𝖺^- be wrong on 𝒬 and suppose that (u₀,z) is not good.* Both ends are 1-free, and in 5.4 𝖨=[u₀+K₈,z−K₈]. The time u₁ is 1-free and <ω_g, so u₁ ≤ α; and α ≤ ω_g−K₃ ≤ z−K₈. So u₁,α ∈ 𝖨. By Proposition 5.8 for all refined failing paths outside a set of measure ≤ 𝗁^{44} Π̂_{u₁} exists, Π_{u₁}=Π_α up to 2w^{3/2}, and 𝗍_g ⊂ Π_α up to 2w^{1/4} (the last claim with i⁻=α, i⁺=ω_g). So 𝖺^- is true for them, a contradiction. *Let 𝖺^- be true on 𝒬 and suppose that (u₁,z^-) is not good.* The time u₁ is 1-free, z^- lies in g. By the second claim of Lemma 5.10 for most failing paths 𝗍_{z^-} is not contained in Π_{u₁} up to w^{1/10}. But 𝗍_{z^-}=𝗍_g up to w^{1/3}, and 𝖺^- is true. This is a contradiction.

(B^-) *Suppose that (u,z^-) is not good.* Both ends are 1-pure. By Lemma 5.2 𝗍_u ⊥ 𝗍_{z^-} up to w^{1/5} for most failing paths. If ω_u=ω_g, then all times in [u,ω_g) are 1-pure, so 𝗍_u=𝗍_{z^-} up to w^{1/3}, and this is impossible. If ω_u<ω_g, then ω_u ≤ α, and 𝗍_u=𝗍_{ω_u−1}, 𝗍_{z^-}=𝗍_g up to w^{1/3}. So 𝖻^- is true for these paths. (All 1-pure times between u and ω_u lie in one gap, or before the first 1-free time; in both cases 𝗍_i is constant up to w^{1/3}.)

*Let 𝖻^- be true on 𝒬, and suppose that (u,z) is not good.* The time u is 1-pure, z is 1-free, and c′=ω_u is a time as in Lemma 5.4′: ω_u is 1-free, u,…,ω_u−1 are 1-pure, ω_u−u ≥ K/4 and z−ω_u ≥ ω_g−α ≥ K₃. So N is defined, N(𝐦)=O_𝐦W(𝐦), and u°=ω_u, v°=z. By (6.2) and 𝖻^- there is a 0-free time in [ω_u,α]. *Let i₀ be the first one.* We consider the set 𝓧₁^- of all pairs of a refined failing path (y⁰;l⁰,𝐦,R) and a p-tuple 𝐲\*=((y¹,l¹),…,(y^p,l^p)) of elements of 𝖣₁(𝐦)=𝖣(𝐦), for which 𝐲=((y⁰,l⁰),…,(y^p,l^p)) is a long frame and ‖P_{N^⊥}P_{𝗍_g}‖>w^{1/16}. Let 𝐥=e_{u+1}⋯e_{i₀}, l̂=(y⁰;e₁,…,e_{i₀}), R̂=(e_{i₀+1},…,e_n), y_u^j=(l^j)^{-1}(y^j), and let

 n(l̂,𝐲\*)=O_𝐥^{-1}span{J(y_u^j−p_𝐥)−J(y_u⁰−p_𝐥): 1 ≤ j ≤ p}.

As |p_𝐥−p_𝐦| ≤ Cr^{i₀−u} ≤ Cϱ^{1/5}, this is up to ϱ^{1/6} the value at y_{i₀} of the p-plane along the orbit with the value [𝐲] at x_u (use (ii) in 5.1). This p-plane is contained in N^⊥ up to 2ϱ^{1/10} by Proposition 5.5(b), and by Lemma 5.1(b) it is equal to 𝗍_u, that is to 𝗍_{ω_u−1}, up to 2w^{1/4}, except for a set of measure ≤ w^{β/60}. By 𝖻^- it is orthogonal to 𝗍_g up to 2w^{1/7}. *Now N^⊥ and 𝗍_g are known from the right:* by Proposition 5.5(c) N_{i₀}^x has distance ≤ w^{25} from t_{i₀}(R̂,ν′) for one of ≤ 𝗁^{-150} indices ν′, as i₀ ≤ α ≤ z−K₈; and by 4.2 the value of 𝗍_{α+1} at x_{α+1} is up to Cw^{2/5} a function of x_{α+1}, so its value at x_{i₀} is up to Cw^{2/5} a function 𝗀(R̂) ∈ Gr(p,d) of R̂, as i₀<α+1. Let t(R̂,ν′)=t_{i₀}(R̂,ν′)^⊥⊖𝗀(R̂). For an element of 𝓧₁^- and the right index ν′ the value of our p-plane at x_{i₀} is contained in t_{i₀}(R̂,ν′)^⊥ up to 2w^{25} and orthogonal to 𝗀(R̂) up to 3w^{1/7}, and the norm of P_{B}P_{𝗀(R̂)}, B=t_{i₀}(R̂,ν′)^⊥, is ≥ ½w^{1/16}. So it has distance ≤ Cw^{1/7−1/16} from t(R̂,ν′) by (6.2a). Hence for the elements of 𝓧₁^-, with some ν′,

 d(R_{x_{i₀}−y_{i₀}}n(l̂,𝐲\*),t(R̂,ν′)) ≤ Cw^{1/7−1/16} ≤ w^{1/22} ≤ w₀⁶.

*We apply Lemma 4.2 with the condition (L) at the time i₀ ≥ 1 and the level w₀.* The pair (y_{i₀},x_{i₀}) is w₀-free, since i₀ is 0-free. All times ω_u−1,…,i₀−1 are 0-pure (ω_u−1 is 1-pure), so by Lemma 4.1 at the level w₀ the p-plane dir_{i₀−1}(L), L ∈ H_{w₀}, y_{i₀−1},x_{i₀−1} ∈ L^{[2w₀]}, is equal to 𝗍_{ω_u−1}^{w₁} up to Cw₀^{1/3}, and (L) holds. So 𝓧₁^- has a measure ≤ 2w₀^{ω₁/7}; this includes the exceptional sets of Lemma 5.1(b) and of Lemma 4.1 for both levels, which have measures ≤ w^{β/60}+w₀^{β/21}. For every refined failing path the 𝐲\* for which 𝐲 is a long frame have (m^-)^p-measure ≥ (𝗁₁/2)^p ≥ 𝗁, by (i) in 5.1. So the refined failing paths with ‖P_{N^⊥}P_{𝗍_g}‖>w^{1/16} have a measure ≤ 4𝗁^{-1}w₀^{ω₁/7}+w^{β/60} ≤ w₀^{ω₁/8}. For the others 𝗍_g ⊂ N up to w^{1/16}. ∎

**6.5 The tree.** Let 𝒬 be a class on which the basic functions are constant and which is not small.

**Case 1: there is no 1-free time in [0,N₀].** The window (0,N₀−2K) is good: otherwise by Lemma 5.2 𝗍_0 ⊥ 𝗍_{N₀−2K} up to w^{1/5} for most failing paths, but both p-planes agree up to w^{1/3} by Lemma 4.1. (The intervals 𝖨_h can be chosen in the middle of the window.)

**Case 2: there is a 1-free time in [0,N₀], and all gaps that contain a time in [N₀,2N₀] have a length <K₄.** Then every interval of K₄ consecutive times in [N₀,2N₀] contains a 1-free time. We pass to the scale K_S=1000K₄; so K₈=K₄, w=w_S, 𝗁=ϱ_S^{10(p+1)ω}, ϱ_S=r^{K_S}. As new functions we use "i is w_S-free", 0 ≤ i ≤ 5N₀, with the points X_i^\*,Y_i^\* belonging to K_S letters. As w_S=w₁^{(5/4)^q}, Lemma 1.6 shows as in 6.2 that every 1-free time is w_S-free in a class which is not small (the exceptional set has measure ≤ Cw₁^{3ω₁/4} ≤ w₀^{ω₁/9}). (If i is w_S-pure for a path, then y_i,x_i ∈ L^{[2w_S]} with L ∈ H_{w_S}; outside the exceptional set L ∈ H_{w₁} by Lemma 1.6 (q steps); the points Y_i^\*,X_i^\* of the scale K have distance ≤ Cr^K from y_i,x_i, so they lie in L^{[2w_S+Cr^K]} ⊂ L^{[w₁]}, as w_S ≤ w₁^{5/4}. So i is 1-pure.) Let

 u₀=*the first w_S-free time* ≥ N₀, u₁=*the first w_S-free time* ≥ u₀+K_S/2,
 v₀=*the last w_S-free time* ≤ u₀+N₀−K_S, v₁=*the last w_S-free time* ≤ v₀−K_S/2.

So N₀ ≤ u₀<u₁<v₁<v₀ ≤ 2N₀, and for the windows (u₀,v₀) and (u₁,v₁) K_S ≤ K′ ≤ 2K_S+3K₄ ≤ 3K_S. For each of the two windows we choose a splitting with all 𝖨_h in (u₁+20K_S,v₁−20K_S]; there is enough space, because v₁−u₁ ≥ N₀−3K_S=(10⁴k−3)K_S. All functions with ranges of length ≤ 3K_S ≤ 6K′ are compatible with it. Consecutive w_S-free times i<i⁺ in [N₀,2N₀] satisfy i⁺−i ≤ K₄. For these, if u₁ ≤ i<i⁺ ≤ v₁, let 𝖽(i,i⁺) be the statement over [i,i⁺]: "Π̂_i and Π̂_{i⁺} exist, and Π̂_i=Π̂_{i⁺} up to w." The ranges have length ≤ 2K_S+K₄.

*If one of the statements 𝖽(i,i⁺) is wrong on 𝒬, then (u₀,v₀) is good.* Otherwise, as u₀,v₀ are w_S-free, Proposition 5.8 can be used with 𝖨=[u₀+K₄,v₀−K₄] ⊃ [u₁,v₁], and for most failing paths all Π̂_i, i ∈ [u₁,v₁] w_S-free, exist and are equal to N, or are all equal to N^⊥, up to 2w^{3/2}.

*If all statements 𝖽(i,i⁺) are true on 𝒬, then (u₁,v₁) is good.* Otherwise let N be the (p+1)-plane of Proposition 5.5 for (u₁,v₁). By Lemma 5.9 with 𝓣(𝐦)=𝒮_w°, Π_{u₁}=N^⊥ and Π_{v₁}=N up to w for most failing paths. But Π_{u₁}=Π_{v₁} up to Cw along the orbit. This is a contradiction, as N and N^⊥ have distance 1.

**Case 3: there is a 1-free time in [0,N₀], and there is a gap j=(z,t) with |j| ≥ K₄ that contains a time in [N₀,2N₀].** Then z<2N₀, t>N₀ (or t=∞). We return to the scale K, w=w₁, and apply Proposition 6.1 to z and g=j (so α=z). Either 𝒬 is finished after the use of 𝖺, 𝖻, 𝖼, or we are in the case (B), and 𝖻 and 𝖼 are true on 𝒬. *We keep the notation v ∈ J=[z+N₀−2K,z+N₀−K], g_c=(i_c,ω_c), i_c ≥ t.* So t<∞, and for the paths of 𝒬 outside a set of measure ≤ w^{ω₁/3}

(6.3) 𝗍_j ⊥ 𝗍_{g_c} up to 2w^{1/7}, *and for every 1-free i ∈ [t,i_c−K₈] the (p+1)-plane Π_i exists, and* 𝗍_j ⊂ Π_i, Π_i ⊥ 𝗍_{g_c} up to 2w^{1/18}.

The ranges of 𝖻,𝖼 lie in (t−1−K,i_c+1+K].

**Case 3.1: i_c ≤ t+3K₈.** By (6.2), (6.3) there is a 0-free time in [t,i_c]. Let z′ be the last one. It is 1-free, N₀<t ≤ z′ ≤ i_c<v ≤ 3N₀. We apply Proposition 6.2 to z′ (in the place of z) and the gap g=j, ω_g=t; the functions 𝖻,𝖼 have ranges in (t−19K,∞). Either 𝒬 is finished after the use of 𝖺^-,𝖻^-, or we are in the case (B^-), and 𝖻^- is true on 𝒬. *Then (u,z′) is good for 𝒬.* Suppose that this is wrong. By Proposition 6.2

 𝗍_j ⊂ N up to w^{1/16}

for most refined failing paths. *The next gap is also in N:* i_c+1 ∈ [z′,z′+4K₈] is 1-pure, so by Lemma 5.11(a), for v=z′, 𝗍_{g_c} ⊂ N up to 3w^{1/4}, and there is B ∈ 𝔖(Y_{z′}^\*) with dir_{z′}(B)=N up to ϱ^{1/23}. *The two planes are known from the left at the time z′:* let l̂=(y;e₁,…,e_{z′}), B̂=dir(B,y_{z′}), and let 𝗀(l̂) be the function of l̂ that has distance ≤ Cw^{2/5} from the value of 𝗍_{t−1}=𝗍_j at y_{z′}. By (6.3) the value of 𝗍_{g_c} at y_{z′} is contained in B̂ up to 4w^{1/4} and orthogonal to 𝗀(l̂) up to 3w^{1/7}, and ‖P_{B̂}P_{𝗀(l̂)}‖ ≥ ½. So by (6.2a) it has distance ≤ 18w^{1/7} from n(l̂,B)=B̂⊖𝗀(l̂), a function of l̂ and of the index B. The value of 𝗍_{i_c+1} at x_{z′} is a function of R̂=(e_{z′+1},…,e_n) up to Cw^{2/5}. As Cw^{1/7} ≤ w₀⁶, z′ is 0-free, and the times z′+1,…,i_c+1 are 0-pure, Lemma 4.2 (with the condition (R), at the level w₀) shows, as in the proof of (B2), that the paths with these properties have a measure ≤ 2w₀^{ω₁/7}. This is a contradiction.

**Case 3.2: i_c>t+3K₈.** Then t ∈ [t,i_c−K₈], and (6.3) is not empty.

(x1) *Suppose that there is a 1-free time i in [i_c−2K₈,i_c−K₈].* By (6.3) Π_i exists and Π_i ⊥ 𝗍_{g_c} up to 2w^{1/18}.

(x2) *Suppose that there is no such time.* As t<i_c−2K₈ and i_c are 1-free, there is a gap g_a=(i₁,i₅) with t ≤ i₁<i_c−2K₈, i_c−K₈<i₅ ≤ i_c. By (6.3) Π_{i₁} exists and Π_{i₁} ⊥ 𝗍_{g_c} up to 2w^{1/18}. By Lemma 5.7(b) 𝗍_{g_a} ⊂ Π_{i₁} up to 2w^{1/4}. So for all paths of 𝒬 outside a set of measure ≤ w^{ω₁/4}

(6.4) 𝗍_{g_a} ⊥ 𝗍_{g_c} up to w^{1/19},

and by (6.2) there is a 0-free time in [i₅,i_c].

*Case 3.2.1: |g_c| ≥ K₃.* We apply Proposition 6.1 again, with g=g_c, α=i_c, and with

 z̃=i in the case (x1), z̃=*the first 0-free time in* [i₅,i_c] in the case (x2)

in the place of z. The hypotheses hold: z̃ is 1-free, i_c−3K₈ ≤ z̃ ≤ i_c ≤ 3N₀, and the functions 𝖻,𝖼 used before have ranges in (−∞,i_c+1+K] ⊂ (−∞,α+19K]. We write 𝖺̃,𝖻̃,ṽ,g̃_c for the objects of this second application. Either 𝒬 is finished after the use of 𝖺̃,𝖻̃, or we are in the case (B), g̃_c≠g_c, and 𝖻̃ is true on 𝒬. *Then (z̃,ṽ) is good for 𝒬.* Suppose that this is wrong. By (B2) 𝗍_{g_c} ⊂ N^⊥ up to w^{1/16} for most refined failing paths of (z̃,ṽ).

In the case (x1) Lemma 5.9 with u=z̃=i and 𝓣(𝐦)=𝒮_w° gives Π_i=N^⊥ up to w. So 𝗍_{g_c} ⊂ Π_i up to 2w^{1/16}, but Π_i ⊥ 𝗍_{g_c} up to 2w^{1/18}. This is a contradiction.

In the case (x2) the time i₅−1 lies in g_a, and z̃−4K₈ ≤ i₅−1<z̃. By Lemma 5.11(b), for u=z̃, 𝗍_{g_a} ⊂ N^⊥ up to 3w^{1/4}, and there is B ∈ 𝔖(X_{z̃}^\*) with dir_{z̃}(B)=N^⊥ up to ϱ^{1/23}. The two planes are known from the right at the time z̃, since i_c+1>z̃: let R̂=(e_{z̃+1},…,e_n), B̂=dir(B,x_{z̃}), and let 𝗀(R̂) be the function of R̂ that has distance ≤ Cw^{2/5} from the value of 𝗍_{i_c+1}=𝗍_{g_c} at x_{z̃}. By (6.4) and (6.2a) the value of 𝗍_{g_a} at x_{z̃} has distance ≤ 12w^{1/19} from t(R̂,B)=B̂⊖𝗀(R̂), a function of R̂ and of the index B. The value of 𝗍_{i₅−1} at y_{z̃} is up to Cw^{2/5} a function of l̂=(y;e₁,…,e_{z̃}). The time z̃ is 0-free, and the times i₅−1,…,z̃−1 are 0-pure. By (3.1) Cw^{1/19} ≤ w₀⁶. So Lemma 4.2 with the condition (L), at the level w₀, shows that the paths with these properties have a measure ≤ 2w₀^{ω₁/7}. This is a contradiction.

*Case 3.2.2: |g_c|<K₃.* Then ω_c<∞ is 1-free and v<ω_c<v+K₃. We consider the window

 (z^♯,ω_c), z^♯=ω_c−N₀+3K, *so* K′=3K, z+K ≤ z^♯ ≤ z+2K+K₃.

As |j| ≥ K₄=100K₃, the times z^♯,…,z^♯+2K₃ lie in the gap j. We choose the intervals 𝖨_h in (z^♯+20K,z^♯+K₃−20K]; the functions 𝖻,𝖼 have ranges in (t−1−K,∞), so they are compatible with this splitting. *The window (z^♯,ω_c) is good for 𝒬.* Suppose that this is wrong. The left end is 1-pure, the right end is 1-free, and t is the first 1-free time after z^♯; t−z^♯ ≥ K/4 and ω_c−t ≥ v−i_c ≥ K/4. So we can use Proposition 5.8 with u°=c′=t, v°=ω_c, 𝖨=[t+K₈,ω_c−K₈]. We have i_c ∈ 𝖨, since i_c>t+3K₈ and i_c ≤ v−K/4. Therefore, for most refined failing paths, the (p+1)-planes Π_i of all 1-free times i ∈ 𝖨 exist and agree up to 2w^{3/2}, and

 𝗍_{g_c} ⊂ Π_{i_c} up to 2w^{1/4}.

In the case (x1) the time i belongs to 𝖨. So 𝗍_{g_c} ⊂ Π_i up to 3w^{1/4}, but Π_i ⊥ 𝗍_{g_c} up to 2w^{1/18}. This is a contradiction. In the case (x2) i₅ belongs to 𝖨, and by Proposition 5.8 also 𝗍_{g_a} ⊂ Π_{i₅} up to 2w^{1/4}. So 𝗍_{g_a} and 𝗍_{g_c} are contained in the same (p+1)-plane Π=Π_{i₅}=Π_{i_c}. Let i₀ be the last 0-free time in [i₅,i_c]. Then Π and 𝗍_{g_a} are known from the left at the time i₀: Π=dir_{i₅}(Σ) for one of ≤ 2𝗁^{-2000} elements Σ of 𝒮_w°. Let l̂=(y;e₁,…,e_{i₀}), let B̂ be the value at y_{i₀} of the (p+1)-plane along the orbit that has the value dir(Σ,y_{i₅}) at y_{i₅}, and let 𝗀(l̂) be the function of l̂ that has distance ≤ Cw^{2/5} from the value of 𝗍_{i₅−1}=𝗍_{g_a} at y_{i₀}. By (6.4) and (6.2a) the value of 𝗍_{g_c} at y_{i₀} has distance ≤ 12w^{1/19} from n(l̂,Σ)=B̂⊖𝗀(l̂), a function of l̂ and of the index Σ. Again Lemma 4.2 with the condition (R) at the level w₀ (the times i₀+1,…,i_c+1 are 0-pure) shows that these paths have a measure ≤ 2w₀^{ω₁/7}, a contradiction.

So all classes can be finished, and Proposition 3.2 is proved. ∎

*Remark (where d=2p+2 is used).* Two orthogonal subspaces V and N of R^{2p+2} whose dimensions are both >p have the dimension p+1, and V^⊥=N; this is Lemma 5.3. If one of them is a p-plane, the other one could be a (p+2)-plane, and here Lemma 4.2 and Lemma 5.4 are needed. For d>2p+2 there are more possibilities for the dimensions, and the planes V and N do not have to be determined by each other. (For p ≥ 2 two orthogonal p-planes cannot be contained in one (p+1)-plane. So in this case (6.3) and (6.4) contradict the inclusions in Case 3.1, in (x2) of Case 3.2.1 and in (x2) of Case 3.2.2 directly, without Lemma 4.2. We keep the argument that is valid for all p.)

## 7. From Proposition 3.2 to Theorem X

This is [D3, §8] with other lengths. We repeat the steps and give the changes. Let Γ be as in Theorem X, orientation preserving, with the notation of Section 3 (β=α₀/9); n=7N₀, r=T^{-1/N₀}, and all windows (u,v) of Proposition 3.2 satisfy 0 ≤ u<v ≤ 4N₀, v−u ≥ N₀−3K_S.

**7.1 Distributions.** *(H) Let s ∈ C∖R be a resonance of X=Γ\H^{d+1}, that is a pole of R(s)=(Δ−s(d−s))^{-1}. There is a distribution 0≠ω ∈ 𝒟′(S^d), supp ω ⊂ Λ, such that u(x)=∫P(x,y)^sω(y)dS(y) is Γ-invariant on H^{d+1}.* As in [D3, 8.1] this is taken from C. Hadfield, arXiv:1708.01200v1, Section 6, which treats convex cocompact groups without elliptic elements in SO₀(1,n+1) for every n; here n=d, m=0, j=1, λ₀=s−d. (§3(c) of `AUDIT-C-GAP-DIMENSION-THREE.md` checks this source for every n; §4.5 there gives a direct argument for (H) for every n, and §4.1 gives a proof of [D3, Theorem V] without (H). `AUDIT-B-GAP-EVEN-DIMENSIONS.md`, Section 4.3, gives a proof of 7.1–7.4 without (H) for every d.) By [D3, Lemma 21], whose proof does not depend on the dimension, there is a compactly supported distribution 0≠f ∈ 𝒟′(R^d), supp f ⊂ Λ, with

(7.1) f(φ)=f(|γ′|^s·φ∘γ) for γ ∈ Γ and φ ∈ C^∞ near Λ.

Let 0<ε<½, s=σ+iT, δ−ε ≤ σ ≤ δ, T large; constants C do not depend on s. By [D3, 8.2] f extends to C¹-functions near Λ. For y ∈ Λ, c>0 let F_c^\*(y)=sup|f(|·−y|^{-2s}φ)|, the supremum over all φ ∈ C¹(R^d) with ‖φ‖\_{C¹} ≤ 1, φ=0 on B(y,c), and F_max=sup_{y ∈ Λ}F_{2c₂}^\*(y). As in [D3, 8.2], 0<F_max<∞. Iteration of (7.1) with the partition of unity [D3, (4.1)] gives, for φ as in the definition of F_{2c₂}^\*(y) and m ≤ n,

(7.2) f(|·−y|^{-2s}φ)=Σ_𝐞|(g^{-1})′(y)|^sf(|·−g^{-1}(y)|^{-2s}Φ_𝐞), g=e₁⋯e_m,

where only those 𝐞 contribute for which (y;𝐞) is a path (of length m), and Φ_𝐞=c_𝐞(φ)w_{e_m}+O_{C¹}(r), c_𝐞(φ)=φ(p_{e₁})∏_{i<m}w_{e_i}(p_{e_{i+1}}); each value of f on the right side is ≤ CF_max, and |(g^{-1})′(y)| ∈ [cr^m,Cr^m].

**7.2 The lower bound.** Let {Q_j} be a finite partition of Λ into non-empty Borel sets of diameter ≤ ϵ₁/T, y_j ∈ Q_j, where ϵ₁>0 is a small constant. By [D3, Lemma 22] (its proof uses (7.2) with m=2N₀ only)

(7.3) F_max ≤ CT^{2ε}Σ_jμ(Q_j)F_{5c₂/2}^\*(y_j).

**7.3 The upper bound.** *We claim that*

(7.4) Σ_jμ(Q_j)F_{5c₂/2}^\*(y_j) ≤ CT^{7ε}F_max(Σ_𝒬𝒮(𝒬;u_𝒬,v_𝒬)+r),

*where 𝒬 runs through the sets of Proposition 3.2 and (u_𝒬,v_𝒬) are their windows.*

*Proof.* As in [D3, 8.4] there are functions ϑ on Λ, |ϑ|=1, and φ_y, ½φ_y admissible for F_{2c₂}^\*(y), ϑ constant on each Q_j, with ½Σ_jμ(Q_j)F_{5c₂/2}^\*(y_j) ≤ I:=∫ϑ(y)f(|·−y|^{-2s}φ_y)dμ(y). We use (7.2) with m=n. Let R₀=e_{4N₀+1}⋯e_n (3N₀ letters), y\* ∈ Λ a point with |y\*−p_{e_{4N₀+1}}| ≥ c₂ that depends only on e_{4N₀+1}, z\*=R₀^{-1}(y\*) ∈ Λ and G=f(|·−z\*|^{-2s}w_{e_n}); so |G| ≤ CF_max. For a path (y;𝐞), g=e₁⋯e_n, both g^{-1}(y) and z\* are within CT^{-3} of q_{R₀}, so f(|·−g^{-1}(y)|^{-2s}w_{e_n})=G+O(rF_max), as |s|T^{-3} ≤ r. Since Σ_𝐞|(g^{-1})′(y)|^σ ≤ Cr^{n(σ−δ)} ≤ CT^{7ε},

 I=∫ϑ(y)Σ_{𝐞:(y;𝐞) path}|(g^{-1})′(y)|^sc_𝐞(φ_y)G(e_{4N₀+1},…,e_n)dμ(y)+O(T^{7ε}rF_max).

We split the paths into the sets 𝒬, fix one of them with its window (u,v), and write 𝐞=(l,𝐦,R). As v ≤ 4N₀, *G is a function of R.* Let y′=l^{-1}(y), E_𝐦(y′,x)=⟨J(y′−p_𝐦),O_𝐦J(x−q_𝐦)⟩. As in [D3, 8.4]

 |(g^{-1})′(y)|=|(l^{-1})′(y)|·λ_R|𝐦′(p_R)|·|y′−𝐦(p_R)|^{-2}, |y′−𝐦(x)|^{-2s}=|y′−p_𝐦|^{-2s}(e^{2iTλ_𝐦E_𝐦(y′,x)}+O(λ_𝐦+Tλ_𝐦²)).

Here λ_𝐦+Tλ_𝐦² ≤ CT^{-1+6K_S/N₀} ≤ Cr, because v−u ≥ N₀−3K_S. For |x−p_R| ≤ C₃r^{n−v} we have Tλ_𝐦|E_𝐦(y′,x)−E_𝐦(y′,p_R)| ≤ CTr^{n−u} ≤ CT^{-2}, since n−u ≥ 3N₀. So p_R may be replaced by x with an error O(r). The coefficient c_𝐞(φ_y) is a product of φ_y(p_{e₁}) and of functions of two neighbouring letters, so it has the form c′(y,l,𝐦)c″(𝐦,R) with bounded factors. We substitute y=l(y′), dμ(y)=|l′(y′)|^δdμ(y′), and put

 α_𝐦(y′)=Σ_l1[(l(y′),l,𝐦) ∈ 𝒬^-]ϑ(ly′)c′(ly′,l,𝐦)|l′(y′)|^{δ−s}|y′−p_𝐦|^{-2s},
 β_𝐦(x)=Σ_R1[(𝐦,R) ∈ 𝒬^+]c″(𝐦,R)G(R)(λ_R|𝐦′(p_R)|)^s1[|x−p_R| ≤ C₃r^{n−v}]/μ(B(p_R,C₃r^{n−v})).

(Here we use that 𝒬 is admissible for (u,v).) They vanish outside Y(𝐦) and X(𝐦). For given y′ there are ≤ C words l in the sum and |l′(y′)| ∈ [cr^{-u},Cr^{-u}]; for given x there are ≤ C words R. So |α_𝐦| ≤ Cr^{-u(δ−σ)}, |β_𝐦| ≤ CF_maxr^{(v−u)δ}r^{-(n−u)(δ−σ)}. The part of I that belongs to 𝒬 is Σ_𝐦∫∫α_𝐦(y′)β_𝐦(x)(e^{2iTλ_𝐦E_𝐦(y′,x)}+O(r))dμdμ, and r^{-n(δ−σ)} ≤ T^{7ε}. By (3.4) and Σ_𝐦r^{(v−u)δ} ≤ C it is ≤ CT^{7ε}F_max(𝒮(𝒬;u,v)+r). ∎

**7.4 Proof of Theorem X.** Let ε\*,N₀ be the numbers of Sections 3 and 6 for d and β=α₀/9, and ε(d,α₀)=min(ε\*,1/N₀)/20. They depend only on d and α₀.

*Orientation preserving groups.* Suppose that s=σ+iT is a resonance, δ−ε(d,α₀) ≤ σ ≤ δ, |T| ≥ T₀(Γ,α₀). As R(s̄) is the complex conjugate of R(s), we may assume T>0. By (7.3), (7.4) and Proposition 3.2 with ε=ε(d,α₀)

 F_max ≤ CT^{9ε}(T^{-ε\*}+T^{-1/N₀})F_max ≤ CT^{-ε}F_max, 0<F_max<∞,

which is impossible if T₀ is large. For δ ≤ d/2 there are no poles with Re s>δ, and there are only finitely many in {δ−ε(d,α₀) ≤ Re s ≤ δ, |Im s| ≤ T₀}. So i(Γ) ≥ ε(d,α₀).

*The general case.* If Γ contains elements that reverse the orientation, we use the subgroup Γ⁺ of index 2, as in [D3, 8.5]: it has the same limit set, the same δ and the same sphere exponents, and every pole of the resolvent for Γ is a pole of the resolvent for Γ⁺. ∎

**7.5 Proof of Corollary 3.** Let S be the smallest round sphere that contains Λ_Γ, q′=dim S ≤ q=2p+2. As in the proofs of [E, Corollary 3] and [D3, 9.1], Γ preserves S, and it acts faithfully on the hyperbolic space H^{q′+1} bounded by S as a torsion-free convex cocompact group Γ_S with the same limit set and the same exponent. (If Λ_Γ=S, then e(Γ) ≥ q′/2 ≥ ½ as in [E, Corollary 3], and i(Γ) ≥ e(Γ). So let Λ_Γ≠S.)

*The uncertainty principle.* By the proof of [E, Corollary 3], i(Γ) ≥ e(Γ)=e(Γ_S), and by [E, Corollary 1] in dimension q′

(7.5) *if δ_Γ ≥ ⌊(q′−1)/2⌋+η₁, η₁ ∈ (0,1], then i(Γ) has a positive lower bound that depends only on q′ and η₁.*

*Case q′ ≤ q−2.* Then ⌊(q′−1)/2⌋ ≤ p−1 ≤ δ_Γ−η, and (7.5) holds with η₁=η.

*Case q′=q−1=2p+1.* For p=1 we have q′=3, and the claim is [D3, Corollary 2] with δ₀=η. Let p ≥ 2. If δ_Γ ≥ p+½, use (7.5) with η₁=½. If p−1+η ≤ δ_Γ ≤ p+½, the claim is the remark at the end of [O, 7.2].

*Case q′=q.* As ⌊(q−1)/2⌋=p, (7.5) with η₁=½ settles the case δ_Γ ≥ p+½. So let p−1+η ≤ δ_Γ<p+½; then δ_Γ<q/2, and α_{p−1}(Γ_S) ≥ δ_Γ−(p−1) ≥ η by (0.1). We argue as in [D3, 9.1]. We choose a point of S∖Λ_Γ as ∞; so S=R^q∪{∞} ⊂ R^D∪{∞}, the points p_γ,q_γ are in R^q, and λ_γ, O_γ|\_{R^q} are the data of the element of Γ_S. We may pass to the subgroup of index ≤ 2 of the elements which preserve the orientation of H^{D+1}. *Proposition 3.2 is a statement on Γ_S only; we use it with d=q and β=η/9.* (Orientation reversing elements of Γ_S do no harm: in Sections 1–6 we used only O_γ ∈ O(d).) The statement (H) holds for S^D instead of S^d, and gives 0≠f ∈ 𝒟′(R^D), supp f ⊂ Λ_Γ ⊂ R^q, with (7.1) for φ ∈ C^∞(R^D). In 7.1–7.3 we now use C¹-functions on R^D, and the functions ψ_a,w_a for points of R^D; all points y,y′,y_j,z\*,x,p_R,p_𝐦,q_𝐦 are in R^q, and the bilinear forms are those of Γ_S. As δ_Γ ≤ D/2, there are no poles with Re s>δ_Γ. So i(Γ) ≥ min(ε\*,1/N₀)/20 with the numbers for d=q and β=η/9.

In all cases the lower bound depends only on q′ ≤ q and η, and not on D. ∎

**7.6 Proof of Corollary 4.** Suppose that δ>⌊(p_n−3)/2⌋ for infinitely many n. We pass to a subsequence for which p_n=q is constant. By [O, Corollary 3] δ ≤ ⌊q/2⌋−1, so q ≥ 4. For odd q ⌊q/2⌋−1=⌊(q−3)/2⌋, a contradiction. So q=2p+2 is even, and p−1<δ ≤ p. By Corollary 3 with η=min(δ−p+1,1) i(Γ_n) ≥ ε′(q,η)>0 for all n of the subsequence. This contradicts i(Γ_n)→0. ∎

## 8. Complements

**8.1 What is settled and what is not.** Let δ_Γ ≤ d/2. By Corollary 1 the improvement of the essential gap over the Patterson–Sullivan gap has a positive lower bound that depends only on d and on a positive lower bound of δ_Γ−t_d, t_d=max(0,⌊(d−3)/2⌋):

- for d ≤ 4 and all δ_Γ>0 (d=1: Bourgain–Dyatlov; d=2: P402; d=3: [D3]; d=4: `NOTE-GAP-DIMENSION-FOUR.md`, and before that [E] for δ_Γ ≥ 1+η′ with a bound that depends on η′>0);
- for odd d ≥ 5 and δ_Γ>(d−3)/2 ([U], [O]);
- for even d ≥ 6 and δ_Γ>d/2−2 (this text, and before that [E] for δ_Γ ≥ d/2−1+η′ with a bound that depends on d and η′>0);
- for every d ≥ 5 and δ_Γ>⌊(d−2)/3⌋ (`NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollary 1, proved later, on 31 December 2026; this bound depends on d and on a positive lower bound of δ_Γ−⌊(d−2)/3⌋).

*Open:* d ≥ 5 and δ_Γ ≤ ⌊(d−2)/3⌋, for example d=5, 6 or 7 and δ_Γ ≤ 1, except for the groups with a limit set in a round q-sphere, q<d, and with δ_Γ>⌊(q−2)/3⌋ (Corollaries 1 and 3 of `NOTE-GAP-ABOVE-OBSTRUCTION.md`; when this text was written, ⌊(d−3)/2⌋ and ⌊(q−3)/2⌋ stood here in the place of these two numbers). We have neither a proof nor a family of groups *with δ_Γ bounded from below* for which the improvement degenerates. (If δ_Γ→0, it can degenerate, by the examples of Peng and Wu; see [C, §0].) By Theorem Y of `NOTE-GAP-ABOVE-OBSTRUCTION.md` the exponents α_j, j=⌊(d−2)/3⌋, of the groups in such a family tend to 0; if δ is fixed, the limit sets are by Corollary 4 of that note, up to finitely many, not contained in round spheres of dimension <3⌈δ⌉+2. For d ≥ 5 the bound may degenerate for δ_Γ↓⌊(d−2)/3⌋; we do not know whether it does. (When this text was written, this was known with t_d in the place of ⌊(d−2)/3⌋, by Theorem X, [D3, Theorem V], [O, Theorem W] and the known cases d ≤ 2, and with 2⌈δ⌉+3 in the place of 3⌈δ⌉+2, by Corollary 4.)

**8.2 Where d=2p+2 is used.** Theorem 2.1 is valid for every d; it says that without cancellation the subspaces spanned by the two families of chords are orthogonal. If both ends of the window are free, these subspaces have dimensions ≥ p+1. For d=2p+2 they are orthogonal complements of each other; so the plane N, which is known from the right side by its definition, is also known from the left side as V^⊥. This is what Lemma 5.6 needs. For d ≥ 2p+3 the two subspaces need not determine each other. For d ≥ 3p+2 three mutually linked p-spheres are possible, and OBS shows that for these d no argument that estimates classes of words separately can succeed without a new estimate for short sums. For 2p+3 ≤ d ≤ 3p+1 (so p ≥ 2, for example p=2 and d=7) there is no such example, and we do not know whether the method can be extended. (Another method works for all d ≤ 3p+1, p ≥ 2; it was found later, on 31 December 2026, see `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Theorem Y.)

**8.3 What the proof depends on.** (a) [D3], the parts of Sections 1, 3 (Lemma 8(ii) and the proof of Lemma 9), 4, 6 and 8 that are named in the text, and for Corollary 3 also Corollary 2 and 9.1 (each part audited by one of three AI agents), and through it the formulas of [E, §1] and [E, Lemma 4]. (b) [C, Lemma 1], which passes from round spheres to subspaces of R^{d+2}, and [C, Proposition 3], a counting estimate for the norms |γ′| that depends only on d and on a lower bound for δ (audited by one of two AI agents). (c) Steps 1–4 of the proof of [E, Proposition 1] in Section 2; they use the theorems of Balog–Szemerédi–Gowers, Plünnecke, Ruzsa and He–de Saxcé quoted in [E], [E, (T6)], which is [U, Proposition 3.1] with its proof in [U, Section 3], and Lemma 30 of W. He, arXiv:1611.09639v2 (quoted in [E, (T7)]). (d) Hadfield's theorem (H), or the direct argument for (H) in `AUDIT-C-GAP-DIMENSION-THREE.md`, §4.5, or the proof of 7.1–7.4 without (H) in `AUDIT-B-GAP-EVEN-DIMENSIONS.md`, Section 4.3. (e) For the corollaries, the cited results for other dimensions and exponents. No explicit value of ε(d,α₀) is given; it depends on the constants of a discretised sum-product theorem. T₀(Γ,α₀) is not uniform in Γ. The four audits of this text are described at its beginning.

**8.4 What is new and what is due to others.** *New, as far as we know:* Theorem X for p ≥ 2, Corollary 1 for even d ≥ 6 and d/2−2<δ_Γ ≤ d/2−1, and for these d the uniformity of the bound for δ_Γ↓d/2−1, Corollary 2 for even d ≥ 6, Corollary 3 for p ≥ 2, and Corollary 4 for even p_n ≥ 6 (for p=1 see `NOTE-GAP-DIMENSION-FOUR.md`, where the method was found). *The words and paths, the bilinear forms and the deduction of the gap from them are those of [D3].* The credits of [D3, 9.4] and [O, 8.4] apply without change: the idea of the gain that depends only on δ and the use of the sum-product theorem for |γ′| are due to J. Bourgain and S. Dyatlov, arXiv:1704.02909v2 (d=1); cancellation in iterated transfer operators is Dolgopyat's method, used for gaps by Naud (surfaces) and Stoyanov (also in higher dimensions); A. Backus, J. Leng and Z. Tao, arXiv:2302.11708v3, use it for a fractal uncertainty principle in every dimension and obtain the gap from it; S. Baker, O. Khalil and T. Sahlsten, arXiv:2407.16699v3, use L²-flattening; both texts assume that Γ is Zariski dense. The gains in the last two papers depend on further constants of the group, and the latter ask for the removal of such a dependence. Qian Peng and Peiwei Wu (doi:10.5281/zenodo.25736469, version 1.0.1, 29 December 2026) prove an essential gap for every non-elementary convex cocompact hyperbolic manifold of dimension ≥ 3 with an explicit bound that depends on the regularity constant and the spread of the limit set, and show that no gain is common to all groups of a given dimension. The distributions on the limit set are taken from C. Hadfield, arXiv:1708.01200v1. The growth argument in Section 2 rests on W. He and N. de Saxcé, arXiv:1806.06375v3.

**8.5 Differences from `NOTE-GAP-DIMENSION-FOUR.md`.** Section 2 is the same. In the other sections circles, 2-spheres and 3-spheres become p-spheres, (p+1)-spheres and (p+2)-spheres, lines and planes along the orbit become p-planes and (p+1)-planes, and η/3 becomes β=α₀/9. The following places are different in more than the dimensions.

1. *1.1:* the hypothesis is used only through (1.1), which is taken from [C, Lemma 1]. *Lemma 1.1(d):* two (p+1)-spheres with orthogonal directions; S₁ has dimension 2 for every p. *1.4:* (1.7) is stated for subspaces of dimension ≤ p+2, because the circles of Lemma 1.2(i) are not p-spheres for p ≥ 2.
2. *3.1:* the constants 𝗁₁=ϱ_\*^{10ω} and 𝗁=𝗁₁^{p+1}; ω₁ and ω are divided by p and p+1; Proposition 3.3 gives sets of measure ≥ 𝗁₁.
3. *5.1:* one long chord is not enough to determine a p-plane. It is replaced by a *frame*, that is p+1 points with p independent chords; facts (i), (ii). So the statements on Ra and Rb in Lemmas 5.1–5.4 and in Proposition 5.5(b) become statements on the p-planes [𝐲] and [𝐑].
4. *Lemma 5.4:* the triples (𝐤,R,R̄) become (𝐤;R⁰,…,R^p), and the pairs λ,λ′ become (p+2)-tuples 𝐳. In Step 3 two (p+1)-planes P,P′ have at most one p-plane in common, up to small errors. The two clarifications that the author added to `NOTE-GAP-DIMENSION-FOUR.md` after its first version are included.
5. *Lemmas 5.9 and 5.10:* p+1 independent chords; the p-plane G and the line U∩(P_UG)^⊥.
6. *6.2:* the complement B⊖𝗀 and (6.2a), which replace "the line in the plane N that is orthogonal to 𝗍_g" in (B2), in Proposition 6.2 and in Cases 3.1, 3.2.1 and 3.2.2.
7. *Section 7:* (H) for S^d; the corollaries.

The list compares the first versions of the two texts. Three small differences are not in it: the exponent 1/7 in the place of 1/16 in Case 3.1, a sentence on exceptional sets in (B2), and the Remark after the tree.

**8.6 Search and checks.** The searches of 30 December 2026 that are described in [D3, 9.5] and [O, 8.5] covered every dimension d ≥ 3; except for our own notes, no result on an essential gap with an improvement that depends only on δ and d was found for d ≥ 3. *Checks.* The formulas (1.2), (1.5), (3.9) for k=1, (4.2), (4.3), the identity R_{x−y′}R_{x−y}=R_{y′−y}R_e and the planes in Lemma 1.2, the inequalities (6.2a) and that of Step 3 of Lemma 5.4 for common p-planes, and the formula for |y′−𝐦(x)|² in 7.3 were tested in floating-point arithmetic with random data for d=4,6,8, and the inequalities between exponents in (3.1), Lemmas 1.3–1.6 and 2.4, Proposition 3.3, Lemmas 4.1–4.3, Sections 5.1–5.7, Proposition 6.1 and Cases 2 and 3 of 6.5 with rational arithmetic for 1 ≤ p ≤ 60 (`checks/gap-even-dimensions/check_even.py`). This is a protection against misprints and no part of the proofs. After the text was complete, all sections were re-read line by line with the purpose of finding an error, and all exponents were computed again.
