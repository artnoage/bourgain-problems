*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). Four other AI agents, who had no part in writing it, audited complementary parts of the first version in a hostile way: `AUDIT-GAP-ABOVE-OBSTRUCTION-1.md` (Sections 1 and 2), `AUDIT-GAP-ABOVE-OBSTRUCTION-2.md` (Sections 3 and 4), `AUDIT-GAP-ABOVE-OBSTRUCTION-3.md` (Sections 5 to 7) and `AUDIT-GAP-ABOVE-OBSTRUCTION-4.md` (Sections 0 and 8, the reduction of the gap to the main estimate, the corollaries, and the logic of the whole). They found no gap. Two of them also checked that the parts of `NOTE-GAP-EVEN-DIMENSIONS.md` that are used here hold for every d (`AUDIT-GAP-ABOVE-OBSTRUCTION-2.md`, Section 3(c); `AUDIT-GAP-ABOVE-OBSTRUCTION-4.md`, Section 3(a), with a table). Their corrections are made in this version: in 2.2 the reason for the bound of Ad(h), which is used at several places, was missing; in Section 7 two lower bounds that a lemma needs were not mentioned; a half-sentence in 3.6, on which nothing depends, was false; sentences in 0.2 and 6.1 said more than is proved; the list of the notes that enter the proof was incomplete; the other corrections concern wording, notation, references and trivial cases. The reports also contain second derivations: of Lemmas 1.4 and 2.1 and of 1.5(a), (b), the last two with explicit exponents and without Łojasiewicz's inequality (`AUDIT-GAP-ABOVE-OBSTRUCTION-1.md`, Section 4), of Proposition 4.3 without Łojasiewicz's inequality (`AUDIT-GAP-ABOVE-OBSTRUCTION-2.md`, Section 5), of Claim 2 (`AUDIT-GAP-ABOVE-OBSTRUCTION-3.md`, Section 5, and `AUDIT-GAP-ABOVE-OBSTRUCTION-4.md`, Section 4.1, a slightly stronger form with a shorter proof), and of the hypothesis (3.1) and of the passage to the resonances (`AUDIT-GAP-ABOVE-OBSTRUCTION-4.md`, Sections 4.2 and 4.3). They were written with knowledge of the text, so they are not an independent reconstruction. The author corrected the last sentence of 0.1 (δ_Γ has to be bounded from below) and added in 3.5 that a constant does not depend on the functions that are used there. One sentence in 8.4 was corrected as in `NOTE-GAP-EVEN-DIMENSIONS.md`, where it also stands. Two bounds in the proof of Claim 2 were written out on 31 December 2026. On the same day a remark at the end of 3.6, which is not used, was corrected: the mass that it names belongs to a neighbourhood of the sphere (finding F2 of `AUDIT-PAPER-GAP-ABOVE-OBSTRUCTION-3.md`). Theorem Y and Corollary 1 are also the subject of the paper `papers/p402-essential-spectral-gap-above-obstruction.pdf`, which contains the parts of the other notes that the proof uses. There is no independent second proof of the whole. For d=5, 6 and 8 the result was known before, by other methods (`NOTE-GAP-ODD-DIMENSIONS.md`, `NOTE-GAP-EVEN-DIMENSIONS.md`). The text depends on the notes that it uses, above all on `NOTE-GAP-EVEN-DIMENSIONS.md` and `NOTE-GAP-DIMENSION-THREE.md`. It is not refereed, and no human has checked it. sha256 of the audited version: 575feda0ab36625064515e9496c682cafa78bff44b2be4161305f17a3e15c6e8.*

# The essential spectral gap for δ>⌊(d−2)/3⌋: an improvement that depends only on δ and d, in every dimension

31 December 2026. This text uses the following notes of this folder. In brackets: the beginning of the sha256 of the version with which this text was compared.

- \[X\] = `NOTE-GAP-EVEN-DIMENSIONS.md` (62752547…). *We use Theorem 2.1, 3.2–3.4 with Lemma 3.1 and Proposition 3.3, and Section 7.* They hold for every d (see 3.1 below). For Theorem Y and Proposition 3.1 Sections 1 and 4–6 of [X], in particular its decision tree, are not used, except for the conventions in 1.1. (Corollaries 1 and 3 quote [X, Corollaries 1 and 3] for d ≤ 4 and for limit sets in a round 4-sphere.)
- [D3] = `NOTE-GAP-DIMENSION-THREE.md` (90f4fd4f…): formulas of 1.2, words and (4.1)–(4.4), and through [X] also Lemma 8(ii), the proof of Lemma 9, 4.5, Lemma 14, 6.1–6.4 and Section 8.
- [C] = `NOTE-SPHERES-OF-HALF-DIMENSION.md` (02e5e381…): (0.2), Lemma 1 and Proposition 3.
- Only through [X, Theorem 2.1], [D3] and [C]: [E] = `NOTE-EVEN-DIMENSIONS.md` (0abf50f8…; Section 1, (2.1), (2.2), Lemma 4, Steps 1 to 3 and the beginning of Step 4 of the proof of Proposition 1), [U] = `NOTE-ODD-DIMENSIONS.md` (1dbfb439…; Proposition 3.1), ALLDIM = `NOTE-EVERY-DIMENSION.md` (dc5a1a3e…; Section 2).
- Only for the corollaries, the history and the discussion: [O] = `NOTE-GAP-ODD-DIMENSIONS.md` (5bb1731b…), P402 = `NOTE.md` (4850246f…), OBS = `NOTE-OBSTRUCTION-DIMENSION-FIVE.md` (544c3858…), [E, Corollaries 1 and 3] and ALLDIM, Theorem D(b).

The numbers of theorems, lemmas, formulas and sections are those of these versions. (After the comparison, pointers to later texts were added in these notes.)

## 0. Results

**The question.** Let Γ ⊂ Isom(H^{d+1}) be a torsion-free non-elementary convex cocompact group with limit set Λ_Γ ⊂ S^d and critical exponent δ_Γ ≤ d/2. The resolvent R(s)=(Δ−s(d−s))^{-1} of Γ\H^{d+1} has no poles with Re s>δ_Γ. Let i(Γ) be the improvement of the essential spectral gap, as in [D3, §0]: the supremum of all e ≥ 0 such that for each ε₁>0 there are only finitely many poles with Re s>δ_Γ−e+ε₁. *Is there a positive lower bound for i(Γ) that depends only on d and on a lower bound for δ_Γ?* For 0 ≤ j ≤ d−1 let α_j(Γ) be the sphere exponent of [C, §0]: the supremum of all α ≥ 0 such that the Patterson–Sullivan measure satisfies μ_Γ(Σ^{(w)}) ≤ Cw^α for all round j-spheres Σ ⊂ S^d and 0<w ≤ 1, *where C may depend on Γ.* By [C, (0.2)]

(0.1) δ_Γ=α_0(Γ) ≥ α_1(Γ) ≥ ⋯ ≥ α_{d−1}(Γ), α_j(Γ) ≥ δ_Γ−j.

**Theorem Y.** *Let d ≥ 5, p=⌈(d−1)/3⌉, so p ≥ 2 and p−1=⌊(d−2)/3⌋, and let α₀ ∈ (0,1]. There is ε=ε(d,α₀)>0 with the following property. Let Γ ⊂ Isom(H^{d+1}) be a torsion-free non-elementary convex cocompact group with δ_Γ ≤ d/2 and*

 α_{p−1}(Γ) ≥ α₀.

*Then there is T₀=T₀(Γ,α₀) such that R(s) has no pole with Re s ≥ δ_Γ−ε and |Im s| ≥ T₀. In particular i(Γ) ≥ ε(d,α₀).*

Orientation reversing elements are allowed. ε does not depend on δ_Γ or on constants of Γ; T₀ does. The mass near round spheres of dimension ≥ p may be concentrated in any way. The proof works for all p with 2 ≤ p ≤ d ≤ 3p+1. For d=5,6,8 we have ⌊(d−2)/3⌋=⌊(d−3)/2⌋, and the statement is [O, Theorem W] or [X, Theorem X]; the proof is a different one. *For d=7 and d ≥ 9 the hypothesis is weaker than in* [O] *and* [X], where it is α_j(Γ) ≥ α₀ with j=⌊(d−3)/2⌋.

**Corollary 1.** *Let d ≥ 1, t_d=max(0,⌊(d−2)/3⌋) and η ∈ (0,1]. There is ε(d,η)>0 with i(Γ) ≥ ε(d,η) for every torsion-free non-elementary convex cocompact Γ ⊂ Isom(H^{d+1}) with t_d+η ≤ δ_Γ ≤ d/2.*

*Proof.* For d ≥ 5 we have t_d=p−1, and α_{p−1}(Γ) ≥ δ_Γ−(p−1) ≥ η by (0.1); use Theorem Y. For d ≤ 4 we have t_d=0, and the statement is [X, Corollary 1]. (d=1 is due to Bourgain–Dyatlov, arXiv:1704.02909v2; d=2 is P402, Theorem 6; d=3 is [D3]; d=4 is [X] with p=1.) ∎

*New are d=7 and d ≥ 9 with ⌊(d−2)/3⌋<δ_Γ ≤ ⌊(d−3)/2⌋,* for example d=7 and 1<δ_Γ ≤ 2, d=9 or 10 and 2<δ_Γ ≤ 3, d=11 and 3<δ_Γ ≤ 4, d=13 and 3<δ_Γ ≤ 5; *and for these d also the fact that the bound does not degenerate for δ_Γ ↓ ⌊(d−3)/2⌋.* (For δ_Γ ≥ ⌊(d−3)/2⌋+η see [O, Corollary 1] and [X, Corollary 1].) At the end point δ_Γ=⌊(d−2)/3⌋, d ≥ 5, and for δ_Γ ↓ ⌊(d−2)/3⌋ nothing is proved.

**Corollary 2 (the gap and the uncertainty principle).** *Let d ≥ 3 and t_d<δ ≤ ⌊(d−1)/2⌋. The infimum of the gain e(Γ) in the fractal uncertainty principle over all torsion-free non-elementary convex cocompact Γ ⊂ Isom(H^{d+1}) with δ_Γ=δ is 0, and the infimum of i(Γ) over these groups is positive.*

*Proof.* The first statement is ALLDIM, Theorem D(b), as in [X, Corollary 2]. The second one is Corollary 1; note δ ≤ ⌊(d−1)/2⌋<d/2. ∎

**Corollary 3 (limit sets in round spheres).** *Let q ≥ 1 and η ∈ (0,1]. There is ε′(q,η)>0 such that i(Γ) ≥ ε′(q,η) for every D ≥ q and every torsion-free non-elementary convex cocompact Γ ⊂ Isom(H^{D+1}) with t_q+η ≤ δ_Γ ≤ D/2 whose limit set is contained in a round q-sphere of S^D.*

**Corollary 4 (families with degenerating improvement).** *Let D ≥ 3, 0<δ ≤ D/2, and let Γ_n ⊂ Isom(H^{D+1}) be torsion-free non-elementary convex cocompact groups with δ_{Γ_n}=δ and i(Γ_n)→0. Let p_n be the smallest dimension of a round sphere that contains Λ_{Γ_n}. Then δ ≤ ⌊(p_n−2)/3⌋ for all large n. In particular p_n ≥ 5, and p_n ≥ 3⌈δ⌉+2.*

The proofs are in 8.1.

**0.1 What remains.** OBS constructs, for d ≥ 5 and a dense set of exponents δ<⌊(d−2)/3⌋ (and with δ_Γ ↓ ⌊(d−2)/3⌋), groups with *three* mutually linked round spheres, for which every proof that bounds the iterated sum of [D3] by estimating classes of words separately needs an additional estimate that we do not have. (For circles and blocks of length (½+θ₀)log T with a fixed θ₀∈(0,½) it was proved later, on 31 December 2026: `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md`, Corollary 2. This is not a proof of a uniform gap.) *So Corollary 1 covers in every dimension all exponents above the range of this obstruction.* OBS is not a counterexample to a uniform gap. For d ≥ 5 and δ_Γ ≤ ⌊(d−2)/3⌋ the question is open; we have neither a proof nor a family of groups with δ_Γ bounded from below for which the improvement degenerates. (If δ_Γ → 0, it can degenerate, by the examples of Peng and Wu; see [C, §0].)

**0.2 The idea.** As in [D3] and [X] one writes the values of a distribution on Λ_Γ, which belongs to a resonance s=σ+iT, as a sum over words e₁⋯e_n in letters of size r=T^{-1/N₀}, and chooses a *window*, a middle part 𝐦=e_{u+1}⋯e_v whose length is a little shorter than N₀. The phase is then a bilinear expression in the chords J(y−p_𝐦)−J(ȳ−p_𝐦) of the points y before the window, and the chords O_𝐦(J(x−q_𝐦)−J(x̄−q_𝐦)) of the points x after it. By [X, Theorem 2.1] there is cancellation, unless large sets of these two families of chords are orthogonal to each other. *We call such a window bad.* The new point is the following way to use a bad window.

*The Lie algebra.* Let 𝔤=Λ²R^{d+2}=so(1,d+1) with its invariant form κ. The orthogonality of the chords means κ(𝐯(y)∧𝐯(ȳ),Ad(𝐦)(𝐯(x)∧𝐯(x̄)))≈0. So at every time i in the window there is a subspace 𝔳_i ⊂ 𝔤, known from the letters before i, and a subspace 𝔫_i ⊂ 𝔤, known from the letters after i, and 𝔳_i ⊥ 𝔫_i. By hypothesis round (p−1)-spheres carry only a small part of μ, and so 𝔳_i and 𝔫_i have dimensions ≥ p.

*Rigidity.* We enlarge 𝔳_i and 𝔫_i to *minimal heavy subspaces* 𝒱_i and 𝒩_i, which have only a small number of values; the relation 𝒱_i ⊥ 𝒩_i remains true (Section 2, Lemma 4.1). In every block of 2 dim 𝔤 short steps there is a step h, from i to i+s, with 𝒱_i=Ad(h)𝒱_{i+s} and 𝒩_i=Ad(h)𝒩_{i+s}, and as there are few values, *this is true for many words h with the same subspaces.* So 𝒱_i and 𝒩_i are invariant under many loxodromic elements, hence under the Lie algebra so(B)=Λ²B of a round p-sphere, B ⊂ R^{d+2}, dim B=p+2 (Proposition 4.3). By representation theory 𝒱_i=aΛ²B⊕(B∧E)⊕𝒞 with a ∈ {0,1}, E ⊂ B^⊥, 𝒞 ⊂ Λ²B^⊥, and in the same way 𝒩_i.

*Two states.* If a=0, then dim E ≥ p+1 (Section 5; this needs an argument, if only p independent chords are available). As d ≤ 3p+1, it is not possible that a=0 for both spaces, and since κ is not 0 on Λ²B, it is not possible that a=1 for both. So either 𝒱_i ⊃ Λ²B (state A: the letters before i know the p-sphere B) or 𝒩_i ⊃ Λ²B (state B: the letters after i know it). In increasing time a state B is never followed by a state A. *So inside a bad window there is at most one change of the state, from A to B.*

*Linked spheres.* A change from A to B gives two round p-spheres B,B₁ with Λ²B ⊥ Λ²B₁, that is, two linked spheres. We define this as a property of the path that depends only on a few letters ("linking pair", 3.4). *Claim 1: near every bad window there is a linking pair. Claim 2: a bad window does not contain two linking pairs that follow each other;* for then the state would change from A to B twice. (For d ≥ 3p+2 a third space of dimension p+1 can be orthogonal to B and B₁, and this argument fails. This is the obstruction of OBS.) Now take a first window; if it is bad, there is a linking pair near it; take a second window behind this pair; if it is bad, there is a second linking pair; and then a third window that contains both pairs is not bad. As the linking pairs are functions of a few letters, the three windows can be used for the same class of paths, and no decision tree is necessary.

**0.3 Plan.** Section 1: linear algebra in Λ²R^{d+2}. Section 2: minimal heavy subspaces; words. Section 3: hypotheses, constants, windows, linking pairs, the main estimate and its reduction to Claims 1 and 2; the data of a bad window. Section 4: families of minimal subspaces, persistent steps, rigidity. Section 5: the type (0,p) does not occur. Section 6: states, proof of Claim 1. Section 7: proof of Claim 2. Section 8: Corollaries 3 and 4, credits, what the proof depends on.

## 1. Linear algebra in Λ²R^{d+2}

**1.1 Notation.** V=R^{d+2} with the Euclidean norm and with the form 𝔅, 𝔅(𝐯(x),𝐯(y))=|x−y|², of signature (1,d+1); so 𝔅(ω,ω′)=ω_{d+1}ω′\_{d+2}+ω_{d+2}ω′\_{d+1}−2⟨(ω₁,…,ω_d),(ω′₁,…,ω′\_d)⟩. *In V the words orthogonal, ⊥ and A^⊥ always refer to 𝔅.* A subspace B ⊂ V is *Lorentzian*, if it contains a vector ω with 𝔅(ω,ω)>0. Then 𝔅|\_B is nondegenerate, V=B⊕B^⊥, and −𝔅 is positive definite on B^⊥; so B^⊥ contains no vector 𝐯(x), and two Lorentzian subspaces are never orthogonal. A subspace that contains 𝐯(x),𝐯(y), x≠y, is Lorentzian. Let n(B)=max{𝔅(ω,ω)^+: ω ∈ B, |ω| ≤ 1}; B is Lorentzian if and only if n(B)>0.

𝔤=Λ²V with a Euclidean norm, and κ(a∧b,c∧e)=𝔅(a,c)𝔅(b,e)−𝔅(a,e)𝔅(b,c), a nondegenerate symmetric form. *In 𝔤 the words orthogonal, ⊥ and 𝒜^⊥ always refer to κ.* With (a∧b)ω=𝔅(b,ω)a−𝔅(a,ω)b, 𝔤 is the Lie algebra of O(𝔅), and [X,c∧e]=Xc∧e+c∧Xe. For γ ∈ O(𝔅) let Ad(γ)(a∧b)=γa∧γb; this preserves κ and the bracket. For a Möbius map γ let γ̃ ∈ O(𝔅) be the map with γ̃𝐯(x)=|γ′(x)|^{-1}𝐯(γx); we write Ad(γ) for Ad(γ̃), and γA for γ̃A, A ⊂ V. For A,A′ ⊂ V let A∧A′ be the span of the a∧a′.

For x,k ∈ R^d let 𝔢(x,k)=𝐯(x)∧D_xk, and let L_x: 𝔤 → R^d be the linear map with ⟨L_xW,k⟩=κ(W,𝔢(x,k)). As 𝔅(𝐯(y),D_xk)=−2⟨y−x,k⟩,

(1.1) L_x(𝐯(y)∧𝐯(ȳ))=2|y−x|²|ȳ−x|²(J(y−x)−J(ȳ−x)).

Differentiation of γ̃𝐯(x)=|γ′(x)|^{-1}𝐯(γx) in the direction k shows that γ̃D_xk=|γ′(x)|^{-1}D_{γx}(γ′(x)k)+s𝐯(γx), s ∈ R. Let γ′(x)=|γ′(x)|𝗈(γ,x). So Ad(γ)𝔢(x,k)=|γ′(x)|^{-1}𝔢(γx,𝗈(γ,x)k), and, as κ is invariant,

(1.2) L_{γx}(Ad(γ)W)=|γ′(x)|𝗈(γ,x)L_x(W).

For a Lorentzian subspace B we have the orthogonal decomposition 𝔤=Λ²B⊕(B∧B^⊥)⊕Λ²B^⊥, B∧B^⊥ ≅ B⊗B^⊥. *We call a linear subspace 𝒱 ⊂ 𝔤 B-invariant, if [Λ²B,𝒱] ⊂ 𝒱.*

**Lemma 1.1.** *Let B be Lorentzian, dim B ≥ 4.* (a) *𝒱 is B-invariant if and only if*

(1.3) 𝒱=aΛ²B⊕(B∧E)⊕𝒞, *a ∈ {0,1}, E ⊂ B^⊥, 𝒞 ⊂ Λ²B^⊥ linear subspaces.*

*Let y ∈ R^d, W ⊂ V a subspace, 𝔳=𝐯(y)∧W≠0.* (b) *If 𝒱 is B-invariant, a=0 and 𝔳 ⊂ 𝒱, then dim E ≥ dim 𝔳; and if dim E=dim 𝔳, then 𝔳=𝐯(y)∧E.* (c) *If 𝔳 ⊂ Λ²B⊕Λ²B^⊥, then 𝐯(y) ∈ B and W ⊂ B.* (d) *If 𝒱 is B-invariant, dim B=p+2 and 𝐯(x) ∈ B, then dim L_x(𝒱)=ap+dim E.*

*Proof.* (a) Λ²B ≅ so(1,l−1), l=dim B ≥ 4, is a simple real Lie algebra. Under it Λ²B is irreducible, B is absolutely irreducible, and it acts trivially on B^⊥ and Λ²B^⊥. As l(l−1)/2>l>1, the modules Λ²B,B,R are pairwise non-isomorphic. So 𝒱 is the sum of its intersections with the three isotypic parts Λ²B, B⊗B^⊥, Λ²B^⊥, and the submodules of B⊗B^⊥ are the B⊗E.

Let P be the projection V → B along B^⊥, ω_⊥=ω−Pω, y̌=𝐯(y). Then Py̌≠0. (b) Let w ∈ W. The part of y̌∧w in Λ²B is Py̌∧Pw=0, so Pw=tPy̌ with t ∈ R. For w′=w−ty̌ ∈ B^⊥ we have y̌∧w=y̌∧w′, and its part in B∧B^⊥ is Py̌∧w′ ∈ B∧E. So w′ ∈ E. Hence 𝔳 ⊂ y̌∧E, and the claims follow, since dim y̌∧E=dim E. (c) The part of y̌∧w in B∧B^⊥ is Py̌⊗w_⊥−Pw⊗y̌_⊥=0. If y̌_⊥≠0, then w_⊥=ty̌_⊥ and Pw=tPy̌, so w=ty̌ for all w ∈ W, and 𝔳=0. So y̌_⊥=0, and then w_⊥=0. (d) B∩𝐯(x)^⊥=R𝐯(x)⊕D_xU with dim U=p. B is spanned by this space and some 𝐯(z), z≠x. For b=𝐯(x) or b,b′ ∈ D_xU we have L_x(b∧b′)=0, and L_x(𝐯(z)∧D_xu)=−2|z−x|²u, because 𝔅(D_xu,D_xk)=−2⟨u,k⟩. So L_x(Λ²B)=U. A vector e ∈ B^⊥ is orthogonal to 𝐯(x), so e=D_xk_e+s𝐯(x), and k_e ⊥ U in R^d, k_e≠0 for e≠0. As L_x(b∧e)=−2𝔅(b,𝐯(x))k_e, L_x(B∧E)={k_e: e ∈ E} has dimension dim E and is orthogonal to U. Finally L_x(Λ²B^⊥)=0. ∎

**Lemma 1.2.** (a) *Let a,b,c,e ∈ R^d be four different points. The Lie algebra generated by 𝐯(a)∧𝐯(b) and 𝐯(c)∧𝐯(e) is Λ²span(𝐯(a),𝐯(b),𝐯(c),𝐯(e)).*
 (b) *Let B,B₁ be Lorentzian of dimension ≥ 4, and let 𝒱 ⊂ 𝔤 be B-invariant and B₁-invariant. Then 𝒱 is (B+B₁)-invariant, the numbers a in* (1.3) *for B and for B₁ are equal, and if a=0, then the spaces E for B and for B₁ are equal.*

*Proof.* (a) We write a,b,c,e for the vectors 𝐯(a),…. Let 𝔩 be the Lie algebra, τ=𝔅(a,b)>0, X=a∧b, N={a,b}^⊥; −𝔅 is positive definite on N. As Xa=τa, Xb=−τb, XN=0, ad X has the eigenvalue τ on a∧N, −τ on b∧N and 0 on RX⊕Λ²N, and 𝔩 is the sum of its intersections with these spaces. Let c=c₁a+c₂b+c′, e=e₁a+e₂b+e′ with c′,e′ ∈ N. So with w₁=c₁e′−e₁c′, w₂=c₂e′−e₂c′

 c∧e=(c₁e₂−c₂e₁)X+a∧w₁+b∧w₂+c′∧e′, *and* a∧w₁, b∧w₂, c′∧e′ ∈ 𝔩.

Here c₁=𝔅(c,b)/τ≠0, and likewise c₂,e₁,e₂≠0. If w₁=0, then e′=(e₁/c₁)c′, and 𝔅(c,c)=𝔅(e,e)=0, that is 2c₁c₂τ=−𝔅(c′,c′), 2e₁e₂τ=−𝔅(e′,e′), gives e₂=(e₁/c₁)c₂, so e is a multiple of c, a contradiction. So w₁≠0, and in the same way w₂≠0. (One has even −𝔅(w₁,w₁)=2c₁e₁𝔅(c,e) and −𝔅(w₂,w₂)=2c₂e₂𝔅(c,e).) Let W₊={w ∈ N: a∧w ∈ 𝔩}, W₋={w ∈ N: b∧w ∈ 𝔩}. For w ∈ W₊, w′ ∈ W₋

 [a∧w,b∧w′]=−τw∧w′−𝔅(w,w′)X, *so* w∧w′ ∈ 𝔩, *and* [w∧w′,a∧w]=a∧(𝔅(w′,w)w−𝔅(w,w)w′) ∈ 𝔩.

If w≠0, then 𝔅(w,w)≠0 and w′ ∈ W₊. So W₋ ⊂ W₊, by symmetry W₊=W₋=:W, and Λ²span(a,b,W) ⊂ 𝔩. We show that c′,e′ ∈ W. This is clear, if (c₁,e₁),(c₂,e₂) are linearly independent, and also if c′,e′ are linearly dependent, because 0≠w₁ ∈ W. Otherwise [c′∧e′,a∧w₁]=a∧u with u=𝔅(e′,w₁)c′−𝔅(c′,w₁)e′ ∈ W; u is orthogonal to w₁ and ≠0, since −𝔅 is definite on span(c′,e′) ∋ w₁. So w₁,u span span(c′,e′).

(b) 𝔩={X: [X,𝒱] ⊂ 𝒱} is a Lie algebra that contains Λ²B and Λ²B₁. B is spanned by vectors 𝐯(a), and B₁ by vectors 𝐯(c). If a≠c, we choose 𝐯(b) ∈ B, 𝐯(e) ∈ B₁ such that the four points are different, and obtain 𝐯(a)∧𝐯(c) ∈ 𝔩. So Λ²(B+B₁) ⊂ 𝔩. Let 𝒱=âΛ²B̂⊕(B̂∧Ê)⊕𝒞̂ be (1.3) for B̂=B+B₁. If â=1, then Λ²B,Λ²B₁ ⊂ 𝒱, and a=1 for B and for B₁. If â=0, then B̂=B⊕(B̂∩B^⊥) shows that 𝒱=(B∧Ê)⊕𝒞 with 𝒞 ⊂ Λ²B^⊥, so a=0 and E=Ê for B, and likewise for B₁. ∎

**Lemma 1.3.** *Let g be a loxodromic Möbius map with the attracting and the repelling fixed point P,Q ∈ R^d, and Ad(g)𝒱=𝒱. Then [𝐯(P)∧𝐯(Q),𝒱] ⊂ 𝒱.*

*Proof.* g̃𝐯(P)=t^{-1}𝐯(P), g̃𝐯(Q)=t𝐯(Q), 0<t<1, and g̃ is an isometry of N={𝐯(P),𝐯(Q)}^⊥ for −𝔅. So the eigenvalues of Ad(g) on 𝐯(P)∧N, R𝐯(P)∧𝐯(Q)⊕Λ²N, 𝐯(Q)∧N have the absolute values t^{-1},1,t. So 𝒱 is the sum of its intersections with these three spaces, and these are the eigenspaces of ad(𝐯(P)∧𝐯(Q)). ∎

**Lemma 1.4.** *Let p ≥ 1, d ≤ 3p+1, B,B₁ Lorentzian of dimension p+2, E ⊂ B^⊥, E₁ ⊂ B₁^⊥, E₂ ⊂ V of dimension p+1.*
 (a) *B∧E is not orthogonal to B₁∧E₁ (also if B=B₁).*
 (b) *If Λ²B ⊥ B₁∧E₁, then B ⊥ E₁.*
 (c) *If Λ²B ⊥ Λ²B₁, then E₂ is not orthogonal to both B and B₁.*

*Proof.* If F is Lorentzian and dim F ≥ 2p+3, then dim F^⊥ ≤ d+2−(2p+3) ≤ p. (∗) So no subspace of dimension p+1 is orthogonal to F. We use this for F=B⊕E, B₁⊕E₁, B+B₁.

(a) Suppose that 𝔅(b,b₁)𝔅(e,e₁)=𝔅(b,e₁)𝔅(e,b₁) for all b ∈ B, e ∈ E, b₁ ∈ B₁, e₁ ∈ E₁. If E ⊥ E₁, then the right side vanishes identically, so B ⊥ E₁ or E ⊥ B₁; then E₁ ⊥ B⊕E or E ⊥ B₁⊕E₁, contrary to (∗). Otherwise let 𝔅(e\*,e₁\*)≠0. Then 𝔅(b,b₁)=𝔅(b,e₁\*)𝔅(e\*,b₁)/𝔅(e\*,e₁\*). As B is not orthogonal to B₁, 𝔅(e\*,·) does not vanish on B₁. Let B°={b ∈ B: 𝔅(b,e₁\*)=0}, dim B° ≥ p+1. Then B° ⊥ B₁, and for b ∈ B° we get 𝔅(b,e₁)𝔅(e\*,b₁)=0 for all e₁,b₁, so B° ⊥ E₁. So B° ⊥ B₁⊕E₁, contrary to (∗).

(b) Now 𝔅(b,b₁)𝔅(b′,e₁)=𝔅(b,e₁)𝔅(b′,b₁) for b,b′ ∈ B. Suppose that 𝔅(b\*,e₁\*)≠0, and let B°={b ∈ B: 𝔅(b,e₁\*)=0}. With e₁=e₁\*, b′=b\* we get B° ⊥ B₁. There are b′ ∈ B, b₁ ∈ B₁ with 𝔅(b′,b₁)≠0; for b ∈ B° this gives 𝔅(b,e₁)=0 for all e₁. So B° ⊥ B₁⊕E₁, contrary to (∗).

(c) 𝔅|\_{B×B₁} has rank ≤ 1, 𝔅(b,b₁)=ℓ(b)ℓ₁(b₁). If b ∈ B∩B₁ and ℓ(b)=0, then b ∈ B₁∩B₁^⊥=0. So dim(B∩B₁) ≤ 1, dim(B+B₁) ≥ 2p+3, and (∗) gives the claim. ∎

**1.2 Quantitative versions.** For subspaces 𝒜,𝒰 of 𝔤 (or of V) we say that 𝒜 ⊂ 𝒰 *up to ϵ*, if every unit vector of 𝒜 has Euclidean distance ≤ ϵ from 𝒰, and 𝒜 ⊥ 𝒰 *up to ϵ*, if |κ(ω,ω′)| ≤ ϵ (|𝔅(ω,ω′)| ≤ ϵ) for all unit vectors ω ∈ 𝒜, ω′ ∈ 𝒰. If dim 𝒜=dim 𝒰 and ϵ<1, the first relation is symmetric, and we say that 𝒜=𝒰 up to ϵ. Let ι(B,𝒱) be the maximum of the distances of [X,ω] from 𝒱, X ∈ Λ²B, ω ∈ 𝒱, |X|=|ω|=1. So ι(B,𝒱)=0 means that 𝒱 is B-invariant. If 𝒱 is B-invariant, B Lorentzian of dimension p+2 ≥ 4, we call (a,e), a and e=dim E as in (1.3), the *type* of (B,𝒱). After a similarity the ball B₀ of [D3, 1.2] is the closed unit ball; all points below are in B₀.

**Lemma 1.5.** *Let p ≥ 2, d ≤ 3p+1. There are N ≥ 1 and C ≥ 1, depending only on d, with the following property. Let 0<ν,ϵ ≤ 1, and suppose that η=Cν^{-C}ϵ^{1/N}<1. Let B,B₁ ∈ Gr(p+2,V), n(B),n(B₁) ≥ ν, let 𝒱,𝒱₁ ⊂ 𝔤 be subspaces, and 𝔳=𝐯(y)∧W≠0, W ⊂ V a subspace.*
 (a) *If ι(B,𝒱) ≤ ϵ, there is a B-invariant subspace 𝒱̂ with 𝒱̂=𝒱 up to η.*
 (b) *Let g₁,…,g_{p+2} be loxodromic with attracting fixed points P_k, repelling fixed points Q_k and multipliers t_k ∈ [ν,½]. Suppose that the 2(p+2) points P_k,Q_k have mutual distances ≥ ν, that |𝐯(P₁)∧⋯∧𝐯(P_{p+2})| ≥ ν, and that Ad(g_k)𝒱 ⊂ 𝒱 up to ϵ for all k. Then ι(B′,𝒱) ≤ η for B′=span(𝐯(P₁),…,𝐯(P_{p+2})).*
 *In* (c)–(f) *let 𝒱 be B-invariant, and let (a,e) be the type of (B,𝒱).*
 (c) *If 𝒱₁ is B₁-invariant and 𝒱₁=𝒱 up to ϵ, then the type (a₁,e₁) of (B₁,𝒱₁) satisfies a₁=a, and e₁=e if a=0.*
 (d) *If a=0 and 𝔳 ⊂ 𝒱 up to ϵ, then e ≥ dim 𝔳; if e=dim 𝔳, then 𝐯(y)∧E=𝔳 up to η.*
 (e) *If (a,e)=(1,0) and 𝔳 ⊂ 𝒱 up to ϵ, then 𝔳 ⊂ Λ²B up to η, and dist(𝐯(y),B) ≤ η.*
 (f) *Let dist(𝐯(x),B) ≤ ϵ. If (a,e)=(0,p), there is U ∈ Gr(p,d) with |P_{U^⊥}L_xω| ≤ η for all unit vectors ω ∈ 𝒱. If there is U ∈ Gr(p,d) with |P_{U^⊥}L_xω| ≤ ϵ for all unit vectors ω ∈ 𝒱, then ap+e ≤ p.*
 (g) *Let E ⊂ B^⊥, E₁ ⊂ B₁^⊥, E₂ ⊂ V have dimension p+1. Then B∧E is not orthogonal to B₁∧E₁ up to ϵ, and Λ²B is not orthogonal to Λ²B up to ϵ. If Λ²B ⊥ B₁∧E₁ up to ϵ, then B ⊥ E₁ up to η. If Λ²B ⊥ Λ²B₁ up to ϵ, then E₂ is not orthogonal to both B and B₁ up to ϵ.*
 (h) *There are no E₂ ∈ Gr(p,V) and y¹,y²,y³ ∈ B₀ with mutual distances ≥ ν such that E₂ ⊂ B up to ϵ, and dist(𝐯(y^j),B) ≤ ϵ, E₂ ⊥ R𝐯(y^j) up to ϵ for j=1,2,3.*

*Proof.* We use Łojasiewicz's inequality: *Let X be a compact semialgebraic set and f,g: X → [0,∞) continuous semialgebraic functions, such that f(x)=0 implies g(x)=0. Then g^N ≤ Cf for some N,C.* (Proof: if f has no zero, the claim is trivial. Otherwise φ(t)=max{g(x): f(x) ≤ t} is a nondecreasing semialgebraic function by the theorem of Tarski and Seidenberg, and φ(t) → 0 for t → 0 by compactness. A semialgebraic function of one variable has a Puiseux expansion at 0+. So φ(t) ≤ Ct^{1/N} for small t; for large t enlarge C.) We use it for finitely many triples (X,f,g) for every d, so N and C depend only on d. In every case f ≤ Cϵ in our situation, and g is the product of numbers that are ≥ cν^C and of the quantity in question.

*The sets X_τ.* For τ=(a,e,c) let X_τ⁰ be the set of the pairs (B,𝒱), B ∈ Gr(p+2,V), n(B)>0, 𝒱 as in (1.3) with dim E=e, dim 𝒞=c, and X_τ its closure. Near a Lorentzian subspace B⁰ we have B=γB⁰, where γ ∈ O(𝔅) depends continuously on B, and 𝒱 is B-invariant if and only if Ad(γ^{-1})𝒱 is B⁰-invariant. Hence X_τ⁰={(B,𝒱) ∈ X_τ: n(B)>0}, and E,𝒞 depend continuously on (B,𝒱) ∈ X_τ⁰. If g₁ is a bounded, continuous, semialgebraic function on X_τ⁰, then n(B)g₁, extended by 0, is continuous on X_τ. *So in* (c)–(f) *we may use n(B)g₁ and n(B)n(B₁)g₁, and we need the exact statements only for n(B),n(B₁)>0.* Maxima are taken over unit vectors.

(a) f=ι(B,𝒱), g=n(B)·dist(𝒱,Inv(B)), where Inv(B) is the set of the B-invariant subspaces of dimension dim 𝒱 (dist=1, if it is empty); g is continuous as before.

(b) Let g=g_{P,Q,t,O}=A(tO·)A^{-1}, A^{-1}(x)=J(x−Q)−J(P−Q); every loxodromic map with the fixed points P,Q has this form. The matrix of the similarity tO· is ω ↦ (O(ω₁,…,ω_d),tω_{d+1},t^{-1}ω_{d+2}). So for some m=m(d) the entries of t|P−Q|^mAd(g) are continuous functions of (P,Q,t,O) ∈ B₀²×[0,½]×O(d). Let f=Σ_kt_k|P_k−Q_k|^m max_ω dist(Ad(g_k)ω,𝒱), and let g be the product of all t_k, of all mutual distances of the 2(p+2) points, and of the maximum of the distances of [𝐯(P_j)∧𝐯(P_k),ω] from 𝒱, ω ∈ 𝒱, j<k. (With Ad(g_k)ω, |ω|=1, ω ∈ 𝒱, f ≤ C max_k‖t_k|P_k−Q_k|^mAd(g_k)‖ϵ.) If f=0 and all t_k and all distances are positive, then Ad(g_k)𝒱=𝒱. By Lemma 1.3 the Lie algebra {X: [X,𝒱] ⊂ 𝒱} contains all 𝐯(P_k)∧𝐯(Q_k), so by Lemma 1.2(a) all 𝐯(P_j)∧𝐯(P_k), and g=0. Finally ι(B′,𝒱) is at most Cν^{-C} times the last maximum.

(c) For each of the finitely many pairs τ,τ₁ which contradict the claim let f=d(𝒱,𝒱₁) on X_τ×X_{τ₁}, g=n(B)n(B₁); Lemma 1.2(b). (Also for a=1 one has e₁=e, because dim B=dim B₁; we do not need this.) (d) The variables are (B,𝒱) ∈ X_τ, y and 𝔳 ∈ Gr(j,𝔤), 𝔳 ⊂ 𝐯(y)∧V, j=dim 𝔳; f=max dist(𝔳,𝒱). For e<j let g=n(B), for e=j let g=n(B)max_{w ∈ E}dist(𝐯(y)∧w,𝔳); Lemma 1.1(b). (If f=0 and e=j, 𝐯(y)∧E=𝔳. The space 𝐯(y)∧E has dimension e, because 𝐯(y) ∉ B^⊥, and in the quantitative statement we use |𝐯(y)∧w| ≥ cν^C|w| for w ∈ B^⊥, which follows in the same way.) (e) f as in (d), g=n(B)(max dist(𝔳,Λ²B)+dist(𝐯(y),B)); Lemma 1.1(c). (f) The variables are (B,𝒱) ∈ X_τ and x. For the first claim f=dist(𝐯(x),B), g=n(B)min_U max_ω|P_{U^⊥}L_xω|. For the second one we add the variable U, f=dist(𝐯(x),B)+max_ω|P_{U^⊥}L_xω|, g=n(B), for the finitely many τ with ap+e>p; Lemma 1.1(d).

(g) Here the variables are B,B₁,E,E₁,E₂ with E ⊥ B, E₁ ⊥ B₁ in Grassmannians, f is the maximum of |κ| or |𝔅| on the products in question, and g=n(B)n(B₁), for the third claim g=n(B)n(B₁)max|𝔅| on B×E₁; Lemma 1.4. (Here we use max|κ| over the vectors b∧e, b′∧e₁,… with unit vectors b,e,…. κ is not 0 on Λ²B for Lorentzian B, since it is nondegenerate there.)

(h) f is the sum of the quantities that are ≤ ϵ, g=|y¹−y²||y²−y³||y¹−y³|. If f=0 and the three points are different, F=span(𝐯(y¹),𝐯(y²),𝐯(y³)) ⊂ B is Lorentzian of dimension 3 and E₂ ⊂ B∩F^⊥, so dim B ≥ p+3, a contradiction. (The lower bound for n(B) is not used in this proof; in Lemma 5.2, where (h) is applied to B₁, this is the lower bound for n(B₁).) ∎

(The condition p ≥ 2 is needed for dim B=p+2 ≥ 4 in Lemmas 1.1 and 1.2(b). For p=1 the modules Λ²B and B are isomorphic.)

## 2. Minimal heavy subspaces; words

**2.1 Minimal heavy subspaces.** Let 𝖤 be a Euclidean space of dimension D₀ ≥ 2, M=4D₀, (G,ν) a measure space with ν(G) ≤ C₀, and 𝔳: G → Gr(j,𝖤), j ≥ 1, a measurable map. Let θ_\*,ϵ_\* ∈ (0,1), and let ϵ_\* be small, depending on D₀. *The list with the width ϵ_\* and the mass θ_\* is defined in the following way.* For 0 ≤ l ≤ D₀ let

 ϵ_l=ϵ_\*^{M^{l−D₀}}, θ_l=θ_\*^{3^{D₀−l}}; *so* ϵ_{D₀}=ϵ_\*, ϵ_{l−1}=ϵ_l^{1/M}, θ_{D₀}=θ_\*, θ_{l−1}=θ_l³,

and G(𝒱)={g ∈ G: 𝔳(g) ⊂ 𝒱 up to ϵ_l} for 𝒱 ∈ Gr(l,𝖤). For l=1,2,…,D₀ we choose successively subspaces 𝒱 ∈ Gr(l,𝖤) such that the set of the g ∈ G(𝒱) that belong to none of the sets G(𝒱′) with 𝒱′ chosen before (of a smaller dimension, or of the dimension l) has measure ≥ θ_l. For every l this stops after ≤ C₀/θ_l steps. Let 𝓛 be the set of all chosen subspaces, and for g ∈ G let 𝒱(g) be the first of them with g ∈ G(𝒱(g)), if there is one. We put ϵ°=ϵ₀^{1/8}=ϵ_\*^{M^{−D₀}/8}.

**Lemma 2.1.** (a) *#𝓛 ≤ Cθ_\*^{−3^{D₀}}. Outside a set of measure ≤ θ_\* 𝒱(g) exists; then 𝔳(g) ⊂ 𝒱(g) up to ϵ°.*
 (b) *For every 𝒱 ∈ 𝓛 let T_𝒱 be a linear map of 𝖤 into a Euclidean space, ‖T_𝒱‖ ≤ 1. The set of the g such that |T_{𝒱(g)}ω| ≤ ϵ_\* for all unit vectors ω ∈ 𝔳(g), but |T_{𝒱(g)}ω|>ϵ° for some unit vector ω ∈ 𝒱(g), has measure ≤ Cθ_\*².*
 (c) *Let j=1, 𝔳(g)=Rω(g), |ω(g)|=1. For every 𝒱 ∈ 𝓛 let A_𝒱 be a measurable subset of {g: 𝒱(g)=𝒱} and β_𝒱 a bilinear map of 𝖤×𝖤 into a Euclidean space, ‖β_𝒱‖ ≤ 1, such that |β_𝒱(ω(g),ω(ḡ))| ≤ ϵ_\* for all g,ḡ ∈ A_𝒱. The union of the sets A_𝒱, for which |β_𝒱(ω,ω̄)|>ϵ° for some unit vectors ω,ω̄ ∈ 𝒱, has measure ≤ Cθ_\*².*
 *C depends only on C₀ and D₀.*

*Proof.* (a) As G(𝖤)=G, the set where 𝒱(g) does not exist has measure <θ_{D₀}. The rest is clear. (b),(c) In (b) let A_𝒱 be the set of the g with 𝒱(g)=𝒱 and |T_𝒱ω| ≤ ϵ_\* for all unit vectors ω ∈ 𝔳(g). Let 𝒱 ∈ 𝓛, l=dim 𝒱. We call 𝒱 exceptional, if A_𝒱 ⊂ G(𝒱₁) for a subspace 𝒱₁ ⊂ 𝒱 of dimension l−1. (For l=1 this means that A_𝒱 is empty, since ϵ₀<1.) Let l ≥ 2 and let 𝒱 be exceptional. By the definition of 𝒱(g) no element of A_𝒱 belongs to G(𝒱′) for a chosen subspace 𝒱′ of dimension ≤ l−1. As the choice in the dimension l−1 has stopped, ν(A_𝒱)<θ_{l−1}. So the union of these sets A_𝒱 has measure ≤ Σ_l(C₀/θ_l)θ_{l−1}=C₀Σ_lθ_l² ≤ Cθ_\*².

Let 𝒱 not be exceptional. We choose successively g¹,…,g^l ∈ A_𝒱 and unit vectors ω_k ∈ 𝔳(g^k) with orthogonal projections w_k to 𝒱: if w₁,…,w_k are chosen, k<l, let 𝒱₁ ⊂ 𝒱 be a subspace of dimension l−1 that contains them. As A_𝒱 is not contained in G(𝒱₁), there are g^{k+1} ∈ A_𝒱 and a unit vector ω_{k+1} ∈ 𝔳(g^{k+1}) with distance >ϵ_{l−1} from 𝒱₁. As |ω_{k+1}−w_{k+1}| ≤ ϵ_l ≤ ϵ_{l−1}/2, w_{k+1} has distance ≥ ϵ_{l−1}/2 from 𝒱₁. So |w₁∧⋯∧w_l| ≥ (ϵ_{l−1}/2)^l, and every unit vector ω ∈ 𝒱 has the form ω=Σc_kw_k with |c_k| ≤ (2/ϵ_{l−1})^l ≤ 2^lϵ_l^{−1/4}, because ϵ_{l−1}^l=ϵ_l^{l/M} ≥ ϵ_l^{1/4}. Hence

 ω=Σ_kc_kω_k+ω′, |c_k| ≤ Cϵ_l^{−1/4}, |ω′| ≤ Cϵ_l^{3/4}.

As ϵ_\* ≤ ϵ_l, this gives |T_𝒱ω| ≤ Cϵ_l^{3/4} in (b) and |β_𝒱(ω,ω̄)| ≤ Cϵ_l^{1/2} in (c), and Cϵ_l^{1/2} ≤ Cϵ₀^{1/2} ≤ ϵ°. ∎

So the subspaces 𝒱(g) are minimal in the following sense: on most of G, a linear condition which holds for 𝔳(g), and which depends on g only through 𝒱(g), holds for the whole of 𝒱(g). The number of the subspaces is at most a power of θ_\*^{-1}. *If the condition also depends on another parameter with N₁ values, we use the lemma for each of the values; the exceptional set has measure ≤ CN₁θ_\*².* We often use (b) with the Euclidean projection T_𝒱 to the Euclidean orthogonal complement of a subspace 𝒰_𝒱; then the condition is 𝔳(g) ⊂ 𝒰_𝒱 up to ϵ_\*, and the result is 𝒱(g) ⊂ 𝒰_𝒱 up to ϵ°.

**2.2 Words.** We use the letters S, the words, the numbers p_g,q_g,λ_g,O_g, and the constant c₂ of [D3, 1.2, 4.2] and [X, 3.2] (for every d and for words of length ≤ 7N₀ by [X, 1.1, 3.2]); r>0 is small, r → 0 for T → ∞. Let 𝖶_a be the set of the words of length a with the measure ν_a that gives the mass r^{aδ} to every word; ν_a(𝖶_a) ≤ C by [D3, (4.3)]. A word of length a+b is a pair (g,h) of words, and ν_{a+b} is a restriction of ν_a⊗ν_b; similarly for three and more parts. For h ∈ 𝖶_a we have cr^a ≤ λ_h ≤ Cr^a. The norms of h̃^{±1} and of Ad(h^{±1}) are ≤ Cr^{-a}. Indeed h is the composition of the translation by −q_h, of J, of λ_hO_h, and of the translation by p_h. The maps of V that belong to translations by bounded vectors, to J and to O_h are bounded together with their inverses, and so are their actions on Λ²V. To x ↦ λx, 0<λ ≤ 1, belongs the map diag(1,…,1,λ,λ^{-1}) in a fixed basis of V; its norm on V and its norm on Λ²V are both ≤ Cλ^{-1}, since λ·λ^{-1}=1 and the eigenvalue λ^{-1} is simple. The map h^{-1} has the same form. Hence

(2.1) *if 𝒜 ⊂ 𝒰, or 𝒜 ⊥ 𝒰, up to ϵ, then the same holds for Ad(h^{±1})𝒜, Ad(h^{±1})𝒰 up to Cr^{-2a}ϵ; if B is Lorentzian, n(h^{±1}B) ≥ cr^{2a}n(B), and ι(h^{±1}B,Ad(h^{±1})𝒱) ≤ Cr^{-4a}ι(B,𝒱).*

(For the second relation: |Ad(h)ω| ≥ cr^a|ω|, and κ is invariant if h is applied to both sides. The first statement holds in the same way for 𝒜,𝒰 ⊂ V and h̃^{±1}.) For 𝒜,𝒰 ⊂ 𝔤 and h ∈ 𝖶_a we write

 𝒜 ⊥_h 𝒰 *up to ϵ*, *if* r^a|κ(ω,Ad(h)ω′)| ≤ ϵ *for all unit vectors ω ∈ 𝒜, ω′ ∈ 𝒰.*

Then 𝒜 ⊥ Ad(h)𝒰 up to Cr^{-2a}ϵ. This is useful for short words h. For long words 𝒜 ⊥_h 𝒰 is the natural relation, because r^aAd(h) is bounded, as we have just seen.

By [D3, (4.3)] the mass of the h ∈ 𝖶_a with p_h ∈ A is ≤ Cμ(A^{(Cr^a)}), where A^{(t)} is the t-neighbourhood of A, and the same is true for q_h. For x ∈ B₀ with |x−q_h| ≥ c₂/3 we have |h′(x)| ∈ [cr^a,Cr^a] and |h(x)−p_h| ≤ Cr^a.

**Lemma 2.2.** *Let c>0, let ϱ ∈ (0,1) be small, depending on Γ, c, d and β, and let H ⊂ 𝖶_s, ν_s(H) ≥ ϱ^c, h₁ ∈ H, and r^s ≤ ϱ^{C₁c}, where C₁=C₁(d,β) is large. There are h₂,…,h_{p+2},h₁′,…,h_{p+2}′ ∈ H such that the maps g_k=h_kh_k′^{-1} are loxodromic with multipliers t_k ∈ [r^{3s},½], their attracting and repelling fixed points P_k,Q_k have distances ≤ r^sϱ^{−C₁c} from p_{h_k} and p_{h_k′}, the 2(p+2) points P_k,Q_k have mutual distances ≥ ϱ^{C₁c}, and |𝐯(P₁)∧⋯∧𝐯(P_{p+2})| ≥ ϱ^{C₁c}. For B=span(𝐯(P₁),…,𝐯(P_{p+2})) we have n(B) ≥ ϱ^{C₁c} and dist(𝐯(p_{h₁}),B) ≤ r^sϱ^{−C₁c}. The same holds, with the same given h₁ and suitable h₂,…,h_{p+2},h₁′,…,h_{p+2}′ ∈ H, for the maps h_k^{-1}h_k′ with the points q_{h_k},q_{h_k′} in the place of p_{h_k},p_{h_k′}; in particular dist(𝐯(q_{h₁}),B) ≤ r^sϱ^{−C₁c}.*

*Proof.* Let ϑ=ϱ^{2c/β}. If C₁ is large, then r^s ≤ ϑ^{p+8}. By (3.1) below the following sets have masses ≤ Cϑ^β<ϱ^c/(2p+4): the words h ∈ 𝖶_s with p_h ∈ S₁^{[ϑ]} for a given subspace S₁ ⊂ V of dimension ≤ p+1; those with p_h, or with q_h, in a given ball of radius ϑ. So we find successively h₂,…,h_{p+2} ∈ H with dist(𝐯(p_{h_{k+1}}),span(𝐯(p_{h₁}),…,𝐯(p_{h_k}))) ≥ ϑ for 1 ≤ k ≤ p+1, and then h₁′,…,h_{p+2}′ ∈ H such that p_{h_k′} has distance ≥ ϑ from all p_{h_j} and from the p_{h_j′} with j<k, and |q_{h_k′}−q_{h_k}| ≥ ϑ.

(The h_k′ are words and not derivatives; the size of the derivative of h at x is always written with the point, |h′(x)|.) Let h=h_k, h̄=h_k′. As |h̄^{-1}(x)−q_h̄|=λ_h̄/|x−p_h̄|, h̄^{-1} maps the complement of the ball B(p_h̄,ϑ/8) into a ball with centre q_h̄ and radius Cr^s/ϑ ≤ ϑ/8, so into the complement of B(q_h,ϑ/2), and h maps this into B(p_h,Cr^s/ϑ). So g_k maps the complement of B(p_h̄,ϑ/8) into B(p_h,Cr^s/ϑ), which is disjoint from B(p_h̄,ϑ/4). Hence g_k is loxodromic, and its attracting fixed point is in B(p_h,Cr^s/ϑ). In the same way g_k^{-1}=h̄h^{-1} shows that the repelling fixed point is in B(p_h̄,Cr^s/ϑ). As ‖Ad(g_k)‖ ≥ t_k^{-1} and ‖Ad(g_k)‖ ≤ Cr^{-2s} by the bound for Ad(h^{±1}) above, t_k ≥ cr^{2s}; and t_k=|g_k′(P_k)| ≤ C(r^s/ϑ²)² ≤ ½. All claims follow, if C₁ is large; n(B) ≥ cϑ², because 𝐯(P₁),𝐯(P₂) ∈ B. For the last claim replace h by h^{-1}, p_h by q_h. ∎

## 3. Constants, paths, linking pairs, bad windows

**3.1 The hypothesis on Γ.** *From now on p ≥ 2 and d ≤ 3p+1.* Γ is as in [X, 1.1]: torsion-free, non-elementary, convex cocompact, orientation preserving, ∞ ∉ Λ ≠ S^d, δ=δ_Γ ≤ d/2; μ is the conformal probability measure on Λ ⊂ R^d. Let β ∈ (0,1), β ≤ δ, be such that for 0<ϵ ≤ 1

(3.1) μ(B(x,ϵ)) ≤ Cϵ^β, μ(S₁^{[ϵ]}) ≤ Cϵ^β *for all subspaces S₁ ⊂ V with* dim S₁ ≤ p+1,

where S₁^{[ϵ]}={x ∈ B₀: dist(𝐯(x),S₁) ≤ ϵ}. By [C, Lemma 1] with j=p−1 this holds with β=α₀/9, if α_{p−1}(Γ) ≥ α₀. *From now on we use only (3.1).* Constants C,c may depend on Γ and on numbers fixed before, never on T; exponents never depend on Γ.

*Parts of* [X] *which are used.* We use Theorem 2.1, 3.2 with Lemma 3.1, 3.3, 3.4 with Proposition 3.3, and Section 7 of [X]. There d=2p+2 is assumed. But Theorem 2.1 is stated and proved for every d; in 3.2–3.4 only p_g,q_g,λ_g,O_g, the counting (4.3) of [D3], Proposition 3 of [C] (for every d) and Theorem 2.1 are used; and in 7.1–7.4 the number p does not occur, and the only property of the windows that is used is stated at the beginning of [X, Section 7]. So these parts hold for all d, with every ω ∈ (0,1) in the definition of the constants [X, 3.1].

**3.2 The constants.** Let D=dim 𝔤=(d+1)(d+2)/2 and m=2D. We write a ≪ b, if a ≤ b/Q₀ with a number Q₀=Q₀(d,β) which is large enough for all (finitely many) inequalities that are used below. The numbers N, C of Lemma 1.5, C₁ of Lemma 2.2, Q₁, Q₂, Q₃, all c(d), C(d), C(d,β), and the numbers that are denoted by Q in exponents such as r^{−Qs}, ϱ^{Qσ}, r^{−QL} depend only on d and β. They are fixed before Q₀. We choose numbers in (0,1), which depend *only on d and β*, with b₀=1/100 and

(3.2) ω ≪ c₀ ≪ c₁ ≪ c_𝒞 ≪ c₂ ≪ c₂′ ≪ σ₂′ ≪ b₂′ ≪ σ₂ ≪ c₁′ ≪ σ₁′ ≪ b₁′ ≪ σ₁ ≪ b_ℓ ≪ b_𝒞 ≪ b ≪ b₀,

from the right to the left, σ₁,σ₂,σ₁′,σ₂′ being powers of 1/(2m). (In conditions like |x−q_h| ≥ c₂/3 the letter c₂ denotes the constant of [D3, 4.2], which depends on Γ. It has nothing to do with the exponent c₂ in (3.2).) *(The letters mean: c exponents of masses, b exponents of widths, σ exponents of lengths of steps. Everywhere below masses are much larger than the contraction in a step, and this is much larger than the widths.)* Then we take k,ε₅,ε₆ from [X, Theorem 2.1] for d, κ=κ₁ (the exponent of [C, Proposition 3] for δ₀=β), this ω and ε=¼, c_\*=min(ε₅,ε₆,ω)/8, and N₀ such that K_\*=N₀/(10⁴k) is an integer multiple of 1/σ for each of the four numbers σ. T is large, and

 r=T^{−1/N₀}, ϱ=r^{K_\*}, s₁=σ₁K_\*, s₂=σ₂K_\*, L=10ms₁; *so* r^{σK_\*}=ϱ^σ, L ≤ K_\*/100.

Powers ϱ^a, a>0 fixed, are smaller than any constant c, if T is large. We use this without comment.

**3.3 Paths and windows.** n=7N₀; paths (y;𝐞), 𝐞=(e₁,…,e_n), the measure |·| on the set of paths, and ranges are as in [X, 3.2]. A *window* is a pair (u,v) of multiples of s₁ with N₀/2 ≤ u<v ≤ 4N₀ and K_\* ≤ K′ ≤ 3K_\*, where K′=N₀−(v−u). We write 𝐞=(l,𝐦,R) with 𝐦=(e_{u+1},…,e_v). Admissible sets of paths 𝒬 and the numbers 𝒮(𝒬;u,v) are defined in [X, 3.3].

For every window we choose a splitting as in [X, 3.4], that is k intervals 𝖨_h ⊂ (u,v] of length 6K′ with distances ≥ 6K′ from each other and from u and v; this is possible, since (k+1)·18K′ ≤ N₀/2. *A range (i,i′] with i′−i ≤ 2L meets at most one of the k+2 sets (−∞,u],𝖨₁,…,𝖨_k,(v,∞), so it is compatible with every splitting.* This is the main point of the following definition: all functions that we prescribe have short ranges, so we may use as many windows as we like.

**3.4 Linking pairs.** For h ∈ 𝖶_{s₁} let 𝒞(h) be the subspace 𝒱(h) of Lemma 2.1 for G=𝖶_{s₁}, 𝖤=End(𝔤), j=1, 𝔳(h)=R·Ad(h), with the width ϱ^{b_𝒞} and the mass ϱ^{c_𝒞}; if it does not exist, we say that 𝒞(h) is not defined. So 𝒞(h) ⊂ End(𝔤) is a linear subspace, it has at most ϱ^{−C(d)c_𝒞} values, it is defined outside a set of measure ≤ ϱ^{c_𝒞}, and Ad(h) ∈ 𝒞(h) up to a relative error ϱ^{b_𝒞°}, where b_𝒞°=c(d)b_𝒞 ≫ b_ℓ.

*Definition.* A subspace 𝒱 ⊂ 𝔤 is *full*, if there is B ∈ Gr(p+2,V) with

 n(B) ≥ ϱ^{σ₁}, ι(B,𝒱) ≤ ϱ^{b_ℓ}, Λ²B ⊂ 𝒱 *up to* ϱ^{b_ℓ}.

Let 𝐞 be a word of length n, and let j,j′ be multiples of s₁ with j+s₁ ≤ j′ ≤ j+L, h_j=e_{j+1}⋯e_{j+s₁}, w=e_{j+s₁+1}⋯e_{j′} (empty for j′=j+s₁). We call (j,j′) a *linking pair* of 𝐞, if 𝒞(h_j) and 𝒞(h_{j′}) are defined, and if there are subspaces 𝒱,𝒱′,𝒩,𝒩′ of 𝔤 with dim 𝒱=dim 𝒱′, dim 𝒩=dim 𝒩′ such that 𝒱 and 𝒩 are full and

(3.3) dist(Xω,𝒱) ≤ ϱ^{b_ℓ} *for unit vectors* X ∈ 𝒞(h_j), ω ∈ 𝒱′, dist(Xω,𝒩) ≤ ϱ^{b_ℓ} *for unit vectors* X ∈ 𝒞(h_{j′}), ω ∈ 𝒩′, *and* 𝒱′ ⊥ Ad(w)𝒩 *up to* ϱ^{b_ℓ}.

This is a condition on 𝒞(h_j), w and 𝒞(h_{j′}) only. So "(j,j′) is a linking pair" is a function of 𝐞 with the range (j,j′+s₁], and j′+s₁−j ≤ 2L. We say that the linking pair (j,j′) *lies in* (a,b], if a ≤ j and j′+s₁ ≤ b.

*The idea.* 𝒱=Ad(h_j)𝒱′ contains Λ²B and is orthogonal to Ad(h_jw)𝒩 ⊃ Λ²(h_jwB₁); so it links a round p-sphere at the time j with a round p-sphere at the time j′, in the sense of [OBS]. But it is essential that the condition speaks of 𝒞(h_j), so of *most* words with the same 𝒞, and not of the word h_j alone.

**Proposition 3.1 (main estimate).** *Let T ≥ T₀(Γ,β). Divide the set of all paths into the sets 𝒬 on which all functions "(j,j′) is a linking pair", N₀/4 ≤ j, j′+s₁ ≤ 5N₀, are constant. For every such 𝒬 ≠ ∅ there is a window (u,v), for which 𝒬 is admissible and 𝒮(𝒬;u,v) ≤ T^{−ε\*}, ε\*=c_\*/(10⁴k).*

*Proof that Proposition 3.1 implies Theorem Y.* The number of the sets 𝒬 is ≤ C, and v−u ≥ N₀−3K_\*, v ≤ 4N₀. So the statement of [X, Proposition 3.2] holds with K_S=K_\*, and [X, 7.1–7.4] gives Theorem Y with ε(d,α₀)=min(ε\*,1/N₀)/20 for β=α₀/9, first for groups that preserve the orientation and then in general. ∎

By 3.3 every 𝒬 of Proposition 3.1 is admissible for every window. *We say that a window (u,v) is bad for 𝒬, if 𝒮(𝒬;u,v)>r^{K′c_\*}.* As r^{K′c_\*} ≤ r^{K_\*c_\*}=T^{−ε\*}, we have to find a window that is not bad. This follows from two claims, which are proved in Sections 6 and 7.

**Claim 1.** *Let (u,v) be a window that is bad for 𝒬 ≠ ∅. Then the paths of 𝒬 have a linking pair that lies in (u−L,v+L].*

**Claim 2.** *Let (u,v) be a window that is bad for 𝒬 ≠ ∅. Then the paths of 𝒬 do not have two linking pairs (j₁,j₁′),(j₂,j₂′) that lie in (u+s₁,v−s₁] (it holds in the same way for pairs in (u,v]) and satisfy j₁′+2s₁ ≤ j₂.*

*Proof of Proposition 3.1 from the claims.* Let 𝒬≠∅. *First window:* u₀=N₀, v₀=2N₀−K_\*. If it is bad, let (j₀,j₀′) be a linking pair in (u₀−L,v₀+L]. *Second window:* u₁=j₀+4L, v₁=u₁+N₀−3K_\*. If it is bad, let (j₁,j₁′) be a linking pair in (u₁−L,v₁+L]. *Third window:* u₂=j₀−L, v₂=u₂+N₀−K_\*. We have j₀ ≥ u₂+s₁, j₀′+2s₁ ≤ j₀+L+2s₁<j₀+3L ≤ j₁, and j₁′+s₁ ≤ v₁+L=j₀+5L+N₀−3K_\* ≤ v₂−s₁, because 7L ≤ 2K_\*. So by Claim 2 the third window is not bad. All windows have K′ ∈ {K_\*,3K_\*}, and N₀/2 ≤ N₀−2L ≤ u_i, v_i ≤ 4N₀. ∎

**3.5 The data of a bad window.** *In the rest of Section 3 and in Sections 4–7 (u,v) is a window that is bad for 𝒬≠∅.* By [X, Proposition 3.3] (T₀ does not depend on the functions that define 𝒬) there are a set 𝖥 ⊂ 𝖶_{v−u} with ν(𝖥) ≥ ϱ^{10ω} (we write ν for all measures ν_a), and for every 𝐦 ∈ 𝖥 sets 𝖣(𝐦) of pairs (y,l) and 𝖣′(𝐦) of words R of length n−v, with masses

(3.4) r^{uδ}Σ_l∫1[(y,l) ∈ 𝖣(𝐦)]dμ(y) ≥ ϱ^{10ω}, ν(𝖣′(𝐦)) ≥ ϱ^{10ω},

such that *all (y;l,𝐦,R) with 𝐦 ∈ 𝖥, (y,l) ∈ 𝖣(𝐦), R ∈ 𝖣′(𝐦) belong to 𝒬*, and

(3.5) |⟨J(y_u−p_𝐦)−J(ȳ_u−p_𝐦),O_𝐦(J(x_v−q_𝐦)−J(x̄_v−q_𝐦))⟩| ≤ ϱ^{1/2}

for (y,l),(ȳ,l̄) ∈ 𝖣(𝐦), R,R̄ ∈ 𝖣′(𝐦), where y_u=l^{-1}(y), ȳ_u=l̄^{-1}(ȳ), x_v=p_R, x̄_v=p_{R̄}. All these points have distances ≥ c₂/3 from p_𝐦, or from q_𝐦. By [X, Lemma 3.1(b)] and [D3, (4.3)]

(3.6) *the mass of the pairs (y,l) with y_u ∈ A is ≤ Cμ(A), the mass of the words R with p_R ∈ A is ≤ Cμ(A^{(C/T)}).*

*The mirror image.* Inversion of the words exchanges the two sides: g ↦ g^{-1}, p_g ↔ q_g, u ↔ v, y ↔ x, and the direction of time is reversed. All arguments of Sections 3–5 are symmetric in this sense, and of two symmetric statements we prove only one.

**3.6 Tuples.** *There are r₀,r₀′ ∈ {p,p+1}, points y⁰,…,y^{r₀} of Λ and points x⁰,…,x^{r₀′} of B₀, and a set 𝖥₁ ⊂ 𝖥 with ν(𝖥₁) ≥ ϱ^{Q₁ω}, Q₁=Q₁(d,β), such that for all 𝐦 ∈ 𝖥₁:*

(T1) *y^j=l^{-1}(y) for some (y,l) ∈ 𝖣(𝐦) that does not depend on 𝐦, x^j=p_R for some R ∈ 𝖣′(𝐦) that does not depend on 𝐦;*

(T2) |𝐯(p_𝐦)∧𝐯(y⁰)∧⋯∧𝐯(y^{r₀})| ≥ ϱ^{2b₀}, |𝐯(q_𝐦)∧𝐯(x⁰)∧⋯∧𝐯(x^{r₀′})| ≥ ϱ^{2b₀}, *and if r₀=p, or r₀′=p, then ϱ^{2b₀} may be replaced by* ϱ^{Q₁ω};

(T3) *if r₀=p, there is Z ∈ Gr(p+2,V), independent of 𝐦, such that 𝐯(p_𝐦),𝐯(y⁰),…,𝐯(y^p) have distances ≤ ϱ^{b_Z} from Z, where b_Z=c(d)b₀; if r₀′=p, there is Z′ with the same property for 𝐯(q_𝐦),𝐯(x⁰),…,𝐯(x^p).*

*Proof.* We construct the left tuple. Let ν₁=ϱ^{40ω/β}. For 𝐦 ∈ 𝖥 we call a tuple of p+1 pairs in 𝖣(𝐦) with the points y⁰,…,y^p *general*, if for 1 ≤ j ≤ p 𝐯(y^j) has distance ≥ ν₁ from span(𝐯(p_𝐦),𝐯(y⁰),…,𝐯(y^{j−1})). The dimension of this space is ≤ p+1, so by (3.6) and (3.1) the pairs which violate one of these conditions have mass ≤ Cν₁^β ≤ ϱ^{30ω}. Hence for every subset 𝖣₁ ⊂ 𝖣(𝐦) of mass ≥ ϱ^{11ω} the general tuples in 𝖣₁ have mass ≥ ϱ^{12(p+1)ω}. For a general tuple let 𝖫=span(𝐯(p_𝐦),𝐯(y⁰),…,𝐯(y^p)), dim 𝖫=p+2.

*Case I: for all general tuples in 𝖣(𝐦) the pairs in 𝖣(𝐦) with dist(𝐯(y_u),𝖫) ≥ ϱ^{b₀} have mass ≥ ϱ^{11ω}.* Then the tuples of p+2 pairs, for which the first p+1 are general and the last one has this property, have mass ≥ ϱ^{13(p+2)ω}, and they satisfy (T2) with r₀=p+1.

*Case II: for some general tuple the pairs in 𝖣(𝐦) with dist(𝐯(y_u),𝖫)<ϱ^{b₀} have mass ≥ ϱ^{11ω}.* We fix such a space 𝖫=𝖫(𝐦). Then μ(𝖫^{[ϱ^{b₀}]}) ≥ cϱ^{11ω}. We use Lemma 2.1 for (Λ,μ), 𝖤=V, 𝔳(x)=R𝐯(x), the width ϱ^{b₀} and the mass ϱ^{20ω}. By (b), with 𝒰_𝒱=𝖫 for all 𝒱, there is x ∈ 𝖫^{[ϱ^{b₀}]} such that 𝒱(x) ⊂ 𝖫 up to ϵ°=ϱ^{b₀M^{−d−2}/8}. Here dim 𝒱(x) ≥ p+2, because μ(𝒱(x)^{[Cϵ_l]}) ≥ θ_l with l=dim 𝒱(x), and for l ≤ p+1 this contradicts (3.1), as ω ≪ b₀. So 𝖫=𝒱(x) up to ϵ°, and 𝒱(x) is one of ≤ ϱ^{−Q₁ω/8} subspaces Z that do not depend on 𝐦. The general tuples of pairs in 𝖣(𝐦) with dist(𝐯(y_u),𝖫(𝐦))<ϱ^{b₀} have mass ≥ ϱ^{12(p+1)ω}; they satisfy (T2) with r₀=p and the lower bound cν₁^p ≥ ϱ^{Q₁ω}, and 𝐯(p_𝐦),𝐯(y^j) have distances ≤ Cϵ° ≤ ϱ^{b_Z} from Z.

One of the two cases, and in the second one also one space Z, occurs for a set of 𝐦 of measure ≥ ϱ^{Q₁ω/4}. By Fubini's theorem there is a tuple that has the required properties for all 𝐦 in a set 𝖥₀ with ν(𝖥₀) ≥ ϱ^{Q₁ω/2}, if Q₁ is large enough. Then we apply the same argument to 𝖥₀ and the sets 𝖣′(𝐦). (On the right side the sets A have to be replaced by their C/T-neighbourhoods, because of (3.6); so 𝖫^{[ϱ^{b₀}]} becomes 𝖫^{[2ϱ^{b₀}]}. This changes only constants.) ∎

(If r₀=p, the spheres that belong to Z are heavy: the points x ∈ Λ with dist(𝐯(x),Z) ≤ ϱ^{b_Z} have mass ≥ ϱ^{Q₁ω}. The number r₀ is the dimension of the space of chords on the left side that we can use.)

**3.7 The spaces 𝔳_i and 𝔫_i.** *A time is an integer i with u ≤ i ≤ v.* (By (3.2) b_Z ≫ b.) For g ∈ 𝖶_{i−u}, i<v, and g′ ∈ 𝖶_{v−i}, i>u, let

 𝔳_i(g)=Ad(g^{-1})(𝐯(y⁰)∧span(𝐯(y¹),…,𝐯(y^{r₀}))), 𝔫_i(g′)=Ad(g′)(𝐯(x⁰)∧span(𝐯(x¹),…,𝐯(x^{r₀′}))).

They have the dimensions r₀ and r₀′, 𝔳_i(g)=𝐯(y_i)∧W with y_i=g^{-1}(y⁰), 𝔫_i(g′)=𝐯(x_i)∧W′ with x_i=g′(x⁰), and for h ∈ 𝖶_{i′−i}

(3.7) 𝔳_{i′}(gh)=Ad(h^{-1})𝔳_i(g), 𝔫_i(hg′)=Ad(h)𝔫_{i′}(g′).

**Lemma 3.2.** *Let 𝐦=ghg′ ∈ 𝖥₁, g ∈ 𝖶_{i−u}, h ∈ 𝖶_{i′−i}, g′ ∈ 𝖶_{v−i′}, u ≤ i ≤ i′ ≤ v.*
 (a) *If i<v and i′>u, then 𝔳_i(g) ⊥_h 𝔫_{i′}(g′) up to ϱ^{1/4}.*
 (b) *Let i<i′=v, v−i ≤ L, w ∈ 𝖶_a, a ≤ L, (w,R₁),(w,R̄₁) ∈ 𝖣′(𝐦), x=p_{R₁}, x̄=p_{R̄₁}. Then |κ(ω,Ad(hw)(𝐯(x)∧𝐯(x̄)))| ≤ ϱ^{1/4} for all unit vectors ω ∈ 𝔳_i(g). The mirror image is true for 𝔫_i(g′), i>u, i−u ≤ L, and pairs (y,l₁w),(ȳ,l̄₁w) ∈ 𝖣(𝐦): with 𝐦=hg′, h ∈ 𝖶_{i−u}, z=l₁^{-1}(y), z̄=l̄₁^{-1}(ȳ) we have |κ(Ad((wh)^{-1})(𝐯(z)∧𝐯(z̄)),ω)| ≤ ϱ^{1/4} for all unit vectors ω ∈ 𝔫_i(g′).*
 (c) *Let r₀=p. If 𝐯(y_i)∧w₁ ∈ 𝔳_i(g), i<v, then |𝔅(𝐯(y_i),w₁)| ≤ r^{i−u}ϱ^{−2Q₁ω}|𝐯(y_i)∧w₁|.*

*Proof.* Let 𝗉=p_𝐦, 𝗊=q_𝐦, λ=λ_𝐦, z_j=J(y^j−𝗉), W₀=𝐯(y⁰)∧Σ_{j ≥ 1}c_j𝐯(y^j), |c|=max|c_j|. By [D3, (1.6)(iii)] |z_j|²𝐯(y^j)=|z_j|²𝐯(𝗉)+D_𝗉z_j+𝐨, 𝐨=(0,1,0). So the wedge product in (T2) is a bounded multiple of 𝐯(𝗉)∧(D_𝗉z₀+𝐨)∧D_𝗉(z₁−z₀)∧⋯∧D_𝗉(z_{r₀}−z₀), and |(z₁−z₀)∧⋯∧(z_{r₀}−z₀)| ≥ cϱ^{2b₀}. By (1.1) L_𝗉W₀=2Σ_jc_j|y⁰−𝗉|²|y^j−𝗉|²(z₀−z_j). So |L_𝗉W₀| ≥ cϱ^{2b₀}|c|. Let 𝐡=hg′, a word of length v−i>0, 𝐦=g𝐡, x\*=p_𝐡=g^{-1}(𝗉). By (1.2) for γ=g^{-1} and the point 𝗉, |L_{x\*}(Ad(g^{-1})W₀)|=|(g^{-1})′(𝗉)||L_𝗉W₀|, and |(g^{-1})′(𝗉)|=|g′(x\*)|^{-1} ≥ cr^{−(i−u)}, because |x\*−q_g| ≥ c₂/2. Hence

(3.8) |Ad(g^{-1})W₀| ≥ cr^{−(i−u)}ϱ^{2b₀}|c|, *and by symmetry* |Ad(g′)W₀′| ≥ cr^{−(v−i′)}ϱ^{2b₀}|c′| *for* W₀′=𝐯(x⁰)∧Σc_l′𝐯(x^l);

*if r₀=p, or r₀′=p, then ϱ^{2b₀} may be replaced by* ϱ^{Q₁ω}.

Let x=p_R, x̄=p_{R̄}, R,R̄ ∈ 𝖣′(𝐦), ζ=O_𝐦J(x−𝗊), ζ̄=O_𝐦J(x̄−𝗊). Then 𝐦(x)=𝗉+λζ, and |y^j−𝐦(x)|²=|y^j−𝗉|²(1−2λ⟨z_j,ζ⟩+O(λ²)). As Ad(𝐦)(𝐯(x)∧𝐯(x̄))=|x−𝗊|²|x̄−𝗊|²λ^{−2}𝐯(𝐦x)∧𝐯(𝐦x̄),

 κ(𝐯(y⁰)∧𝐯(y^j),Ad(𝐦)(𝐯(x)∧𝐯(x̄)))=|x−𝗊|²|x̄−𝗊|²λ^{−2}(|y⁰−𝐦x|²|y^j−𝐦x̄|²−|y⁰−𝐦x̄|²|y^j−𝐦x|²)
 =2|x−𝗊|²|x̄−𝗊|²|y⁰−𝗉|²|y^j−𝗉|²λ^{−1}(⟨z_j−z₀,ζ−ζ̄⟩+O(λ)).

By (3.5) and λ ≥ cr^{v−u} this gives

(3.9) |κ(W₀,Ad(𝐦)(𝐯(x)∧𝐯(x̄)))| ≤ Cr^{−(v−u)}ϱ^{1/2}|c|.

(a) For ω=Ad(g^{-1})W₀, ω′=Ad(g′)W₀′ we have κ(ω,Ad(h)ω′)=κ(W₀,Ad(𝐦)W₀′), and by (3.9), (3.8) this is ≤ Cr^{−(i′−i)}ϱ^{1/2−4b₀}|ω||ω′|. (b) We have w̃𝐯(x)=|w′(x)|^{-1}𝐯(wx), |w′(x)| ≥ cr^a, and wx=p_{(w,R₁)}. So for ω=Ad(g^{-1})W₀, 𝐦=gh, κ(ω,Ad(hw)(𝐯(x)∧𝐯(x̄))) is ≤ Cr^{−2a}r^{−(v−u)}ϱ^{1/2}|c| ≤ Cr^{−2a−(v−i)}ϱ^{1/2−2b₀}|ω|, and r^{−3L} ≤ ϱ^{−3/100}. (c) Let ω=𝐯(y_i)∧w₁=Ad(g^{-1})W₀. With t=|(g^{-1})′(y⁰)| we have g̃^{-1}𝐯(y⁰)=t^{-1}𝐯(y_i), so w₁=t^{-1}Σc_jg̃^{-1}𝐯(y^j)+t₁𝐯(y_i), t₁ ∈ R. Hence 𝔅(𝐯(y_i),w₁)=Σc_j𝔅(g̃^{-1}𝐯(y⁰),g̃^{-1}𝐯(y^j))=Σc_j|y⁰−y^j|² is ≤ C|c| ≤ Cr^{i−u}ϱ^{−Q₁ω}|ω|. ∎

## 4. Families of minimal subspaces, persistent steps, rigidity

**4.1 Families.** A *family* 𝔽=𝔽(σ,c,b) is given by three of the numbers in (3.2) with c ≪ σ ≪ b. We use the *main families* 𝔽₁=𝔽(σ₁,c₁,b), 𝔽₂=𝔽(σ₂,c₂,b), and for each of them an *auxiliary family* 𝔽₁′=𝔽(σ₁′,c₁′,b₁′), 𝔽₂′=𝔽(σ₂′,c₂′,b₂′). For a family let s=σK_\*, ℓ=ms. *Grid times* are the times i with i−u ∈ sZ; so v is a grid time, and the grid times of 𝔽₁ are grid times of all families. For 0 ≤ a ≤ m and 0 ≤ j ≤ 2m+2 let

 c^{(a)}=(3^D+2)^{a+1}c, b^{(0)}=b, b^{(j+1)}=(4D)^{−D}b^{(j)}/32.

For a grid time i<v let 𝒱_i^{(a)}(g), g ∈ 𝖶_{i−u}, be the subspaces of Lemma 2.1 for 𝖤=𝔤, 𝔳=𝔳_i, the width ϱ^{b^{(2a)}} and the mass ϱ^{c^{(a)}}. For a grid time i>u let 𝒩_i^{(a)}(g′), g′ ∈ 𝖶_{v−i}, be the subspaces of Lemma 2.1 for 𝔳=𝔫_i, the width ϱ^{b^{(2a+1)}} and the mass ϱ^{c^{(a)}}. We call a the *level*. By the definition of b^{(j)}, ϵ°=ϱ^{4b^{(j+1)}} for the width ϱ^{b^{(j)}}. So with the level the widths increase, the 𝒱- and the 𝒩-lists being interleaved, and the masses decrease. Every list has ≤ ϱ^{−c_♯} elements, where c_♯=C(d)c.

*Small numbers.* A number is called *𝔽-small*, if it is ≤ ϱ^{c(d)b}, where c(d)>0 may change from one statement to the next one (a bounded number of times). As σ ≪ b, an 𝔽-small number remains 𝔽-small, if it is multiplied by r^{−Qs}, by constants, by ν^{−C} with ν ≥ ϱ^{Qσ}, or if it is replaced by its N-th root, N as in Lemma 1.5. So if we apply Lemma 1.5 with 𝔽-small ϵ and ν ≥ ϱ^{Qσ}, then η is 𝔽-small, in particular <1. Relations between subspaces are said to hold up to 𝔽-small errors, if they hold up to ϵ with an 𝔽-small ϵ.

**Lemma 4.1.** *For all 𝐦 ∈ 𝖥₁ outside a set of measure ≤ ϱ^{3c}, all spaces 𝒱_i^{(a)},𝒩_i^{(a)} exist, and for all decompositions 𝐦=ghg′ at grid times i ≤ i′, g ∈ 𝖶_{i−u}, h ∈ 𝖶_{i′−i}, g′ ∈ 𝖶_{v−i′}, i<v, i′>u:*

(R1) 𝒱_i^{(a)}(g) ⊥_h 𝒩_{i′}^{(a′)}(g′) *up to an 𝔽-small error, for all levels a,a′;*

(R2) *if i′=i+s, a<m, then up to 𝔽-small errors* 𝒱_i^{(a+1)}(g) ⊂ Ad(h)𝒱_{i+s}^{(a)}(gh) *(for i+s<v), and* 𝒩_{i+s}^{(a+1)}(g′) ⊂ Ad(h^{-1})𝒩_i^{(a)}(hg′) *(for i>u).*

*Proof.* We use Lemma 2.1(b) and Fubini's theorem for the product measures of 2.2. The number of grid times is ≤ C, and the spaces exist outside a set of measure ≤ Cϱ^{c^{(0)}}, c^{(0)} ≥ 5c. (R1) Let a ≤ a′. *First step.* Fix h,g′, and let (ω_ν′) be an orthonormal basis of 𝔫_{i′}(g′) and Tω=C^{-1}(r^{i′−i}κ(ω,Ad(h)ω_ν′))\_ν, ‖T‖ ≤ 1 by the bound for Ad(h) in 2.2. If ghg′ ∈ 𝖥₁, then |Tω| ≤ ϱ^{1/4} ≤ ϱ^{b^{(2a)}} for unit vectors ω ∈ 𝔳_i(g) by Lemma 3.2(a). So outside a set of g of measure ≤ Cϱ^{2c^{(a)}}, |Tω| ≤ ϱ^{4b^{(2a+1)}} for unit vectors ω ∈ 𝒱_i^{(a)}(g). *Second step.* Fix g,h, and let (ω_ν) be an orthonormal basis of 𝒱_i^{(a)}(g), T′ω′=C^{-1}(r^{i′−i}κ(ω_ν,Ad(h)ω′))\_ν. By the first step |T′ω′| ≤ ϱ^{b^{(2a+1)}} ≤ ϱ^{b^{(2a′+1)}} for unit vectors ω′ ∈ 𝔫_{i′}(g′). So outside a set of g′ of measure ≤ Cϱ^{2c^{(a′)}} |T′ω′| ≤ ϱ^{4b^{(2a′+2)}} for unit vectors ω′ ∈ 𝒩_{i′}^{(a′)}(g′). If a>a′, we use the two steps in the other order: first we pass from 𝔫_{i′} to 𝒩_{i′}^{(a′)}, with the width ϱ^{b^{(2a′+1)}} and the result ϱ^{4b^{(2a′+2)}}, and then from 𝔳_i to 𝒱_i^{(a)}, with the width ϱ^{b^{(2a)}} ≥ ϱ^{b^{(2a′+2)}}.

(R2) Let 𝒱′=𝒱_{i+s}^{(a)}(gh). By (3.7) and (2.1) 𝔳_i(g)=Ad(h)𝔳_{i+s}(gh) ⊂ Ad(h)𝒱′ up to Cr^{−2s}ϱ^{4b^{(2a+1)}} ≤ ϱ^{b^{(2a+2)}}. For fixed h and for each of the values of 𝒱′ we use Lemma 2.1(b) with the Euclidean projection T to the Euclidean orthogonal complement of Ad(h)𝒱′. By Lemma 2.1(a) the set of the g, for which 𝒱_i^{(a+1)}(g) ⊂ Ad(h)𝒱_{i+s}^{(a)}(gh) up to ϱ^{4b^{(2a+3)}} is not true, has measure ≤ Cϱ^{−3^Dc^{(a)}}ϱ^{2c^{(a+1)}} ≤ ϱ^{c^{(a+1)}}. The second relation is the mirror image. ∎

**4.2 Persistent steps.** *Blocks* of 𝔽 are the intervals [i₀,i₀+ℓ] with i₀−u ∈ ℓZ, u<i₀, i₀+ℓ<v. Let 𝐦 ∈ 𝖥₁ satisfy the conclusions of Lemma 4.1. For a block let t_k=i₀+ks, h_k=e_{t_k+1}⋯e_{t_k+s}, and for 0 ≤ k ≤ m let 𝒱^k=𝒱_{t_k}^{(m−k)}, 𝒩^k=𝒩_{t_k}^{(k)}, taken at the parts of 𝐦 before and after the time t_k. By (R2) 𝒱^k ⊂ Ad(h_k)𝒱^{k+1} and 𝒩^{k+1} ⊂ Ad(h_k^{-1})𝒩^k up to 𝔽-small errors, so

 dim 𝒱⁰ ≤ dim 𝒱¹ ≤ ⋯ ≤ dim 𝒱^m, dim 𝒩⁰ ≥ dim 𝒩¹ ≥ ⋯ ≥ dim 𝒩^m.

These numbers are in [1,D], and m=2D. So there is k<m with dim 𝒱^k=dim 𝒱^{k+1} and dim 𝒩^k=dim 𝒩^{k+1}. For the first such k we call t=t_k the *persistent time* of the block, (t,t+s] its *persistent step*, h=h_k the word of the step, and we write

 𝒱_t=𝒱^k, 𝒱_t⁺=𝒱^{k+1}, 𝒩_t=𝒩^k, 𝒩_t⁺=𝒩^{k+1}; *so* 𝔳_t ⊂ 𝒱_t, 𝔳_{t+s} ⊂ 𝒱_t⁺, 𝔫_t ⊂ 𝒩_t, 𝔫_{t+s} ⊂ 𝒩_t⁺, *and*

(4.1) 𝒱_t=Ad(h)𝒱_t⁺, 𝒩_t=Ad(h)𝒩_t⁺,

all up to 𝔽-small errors. Every block has exactly one persistent time; so consecutive persistent times have a difference between s and 2ℓ.

If 𝐦=ghg′ at the times t,t+s, then 𝒱_t depends only on g (and k), 𝒩_t⁺ only on g′; 𝒱_t⁺ is a function of gh, and 𝒩_t a function of hg′, but they have only a few values. This is used in the following way.

**Lemma 4.2.** *For every step (t,t+s] of grid times let 𝖿_t be a function on 𝖶_{v−u} with ≤ ϱ^{−c} values. For all 𝐦 ∈ 𝖥₁ outside a set of measure ≤ ϱ^{2c} the conclusions of Lemma 4.1 are true, and for every persistent time t of 𝐦=ghg′ the set H_t(𝐦) of all h₁ ∈ 𝖶_s with the following properties has measure ≥ ϱ^{4c_♯}: 𝐦₁=gh₁g′ belongs to 𝖥₁ and satisfies the conclusions of Lemma 4.1, t is also a persistent time of 𝐦₁, and 𝒱_t⁺,𝒩_t,𝖿_t have the same values for 𝐦₁ and for 𝐦.* (Where no function is named, 𝖿_t is constant.)

*Proof.* Fix the block, t, g and g′. The words h₁, for which gh₁g′ ∈ 𝖥₁ satisfies the conclusions of Lemma 4.1 and has the persistent time t, are divided into ≤ ϱ^{−3c_♯} classes by the values of 𝒱_t⁺,𝒩_t,𝖿_t. The classes of measure <ϱ^{4c_♯} together have measure ≤ ϱ^{c_♯}. ∎

**Proposition 4.3 (rigidity).** *Let 𝐦 be as in Lemma 4.2, t a persistent time, h the word of the persistent step. There are subspaces B_t=B_t(𝐦), B_t⁺=B_t⁺(𝐦) ∈ Gr(p+2,V) such that, with a number c_♮=C(d,β)c ≪ σ, c_♮ ≥ 4C₁c_♯ and c_♮ ≥ 5c_♯/β (C₁ as in Lemma 2.2),*
 (i) *n(B_t),n(B_t⁺) ≥ ϱ^{c_♮}; dist(𝐯(x_t),B_t) ≤ ϱ^{σ/2} and dist(𝐯(y_{t+s}),B_t⁺) ≤ ϱ^{σ/2}, where x_t and y_{t+s} are the points of 3.7;*
 (ii) *ι(B_t,𝒱_t), ι(B_t,𝒩_t), ι(B_t⁺,𝒱_t⁺), ι(B_t⁺,𝒩_t⁺) are 𝔽-small;*
 (iii) *if 𝒳,𝒳′ ⊂ 𝔤 are subspaces of the same dimension with 𝒳=Ad(h₁)𝒳′ up to ϵ for all h₁ ∈ H_t(𝐦), then ι(B_t,𝒳) ≤ ϱ^{−Q₂σ}ϵ^{1/N}, Q₂=Q₂(d), N as in Lemma 1.5.*

*Proof.* We apply Lemma 2.2 to H_t(𝐦) and h₁=h, with 4c_♯ in the place of c, and define B_t as the space B of this lemma. As x_t=h(x_{t+s}) and |x_{t+s}−q_h| ≥ c₂/3, we have |x_t−p_h| ≤ Cr^s, and (i) follows for B_t. (In the same way |y_{t+s}−q_h| ≤ Cr^s, since y_{t+s}=h^{-1}(y_t).) (iii) Let g_k=h_kh_k′^{-1} be as in Lemma 2.2. By (2.1) Ad(h_k′^{-1})𝒳=𝒳′ up to Cr^{−2s}ϵ, so Ad(g_k)𝒳=Ad(h_k)𝒳′=𝒳 up to Cr^{−4s}ϵ. Lemma 1.5(b) with ν=r^{3s}=ϱ^{3σ} gives (iii). (If η ≥ 1 in Lemma 1.5(b), then the right side of (iii) is larger than every possible value of ι, provided that Q₂ is large.) (ii) for B_t follows from (iii) with 𝒳=𝒱_t, 𝒳′=𝒱_t⁺ and with 𝒳=𝒩_t, 𝒳′=𝒩_t⁺, because (4.1) holds for all 𝐦₁=gh₁g′, h₁ ∈ H_t(𝐦), with the same four spaces. The space B_t⁺ is defined by the second part of Lemma 2.2, that is by the maps h_k^{-1}h_k′. ∎

**4.3 Types.** By (ii) and Lemma 1.5(a) there are B_t-invariant subspaces 𝒱̂_t and 𝒩̂_t with 𝒱̂_t=𝒱_t, 𝒩̂_t=𝒩_t up to 𝔽-small errors. Let (a_t,e_t) be the type of (B_t,𝒱̂_t) and (a_t′,e_t′) the type of (B_t,𝒩̂_t). By Lemma 1.5(c) a_t is the same number for all B ∈ Gr(p+2,V) such that n(B) ≥ ϱ^{Qσ} and ι(B,𝒱_t) is 𝔽-small, and if a_t=0, the same is true of e_t. By (4.1) and (2.1) we can also use the spaces 𝒱_t⁺,𝒩_t⁺ with B_t⁺ and transport the result with h.

## 5. The type (0,p) does not occur

**Proposition 5.1.** *Let 𝔽=𝔽(σ,c,b) be one of the two main families. For all 𝐦 ∈ 𝖥₁ outside a set of measure ≤ ϱ^{2Q₁ω} the following holds for all persistent times t of 𝔽: if a_t=0, then e_t ≥ p+1; if a_t′=0, then e_t′ ≥ p+1.*

*Reduction.* By the mirror image (and the last remark of 4.3) it suffices to prove the statement on 𝒱_t. (The proof uses of a persistent time t only (4.1), Lemma 4.2, Proposition 4.3, that t is a grid time, and t−u ≥ s, v−t−s ≥ s, s ≥ 101ℓ′ (ℓ′ is defined below). So it is symmetric, although the choice of t in the block is not.) As 𝔳_t ⊂ 𝒱̂_t up to an 𝔽-small error, Lemma 1.5(d) gives

(5.1) *if a_t=0, then e_t ≥ r₀.*

So the claim is true, if r₀=p+1. *In the rest of this section r₀=p, and Z is the space in* (T3). We have to exclude (a_t,e_t)=(0,p). Let 𝔽′=𝔽(σ′,c′,b′) be the auxiliary family of 𝔽, s′=σ′K_\*, ℓ′=ms′. By (3.2) c ≪ c′ ≪ σ′ ≪ b′ ≪ σ ≪ b; so 𝔽-small numbers and the number ϱ^{σ/2} are 𝔽′-small. The objects of Section 4 for 𝔽′ are denoted by 𝒱_{t′}^♭,B_{t′}^♭,(a_{t′}^♭,e_{t′}^♭),…. As b₀ ≫ σ′, also r^{−Qℓ′}ϱ^{b_Z} is 𝔽′-small.

*Why this is not obvious.* In the case r₀=p the points p_𝐦,y⁰,…,y^p lie near the p-sphere Z. So near the time u we have 𝔳_i ⊂ Λ²(g^{-1}Z), and one expects 𝒱_i ⊃ Λ²B with a (p+2)-dimensional space B, that is a=1. The type (0,p) means that 𝔳_t=𝐯(y_t)∧E with a fixed p-dimensional space E, as if the words of the persistent step fixed a round (d−p)-sphere pointwise. This cannot be compared with the situation at the time u directly, since the words between u and t are long. We compare the two situations by a chain of short steps.

**Lemma 5.2.** *Let u ≤ i₁ ≤ i₂<v, a=i₂−i₁, h ∈ 𝖶_a, and let 𝖦 ⊂ 𝖶_{i₁−u} be a set of words g₁ such that every g₁h is the beginning of a word in 𝖥₁. Let B₁,B₂ ∈ Gr(p+2,V), n(B₁),n(B₂) ≥ ν₀, let E₂ ⊂ B₂^⊥ be a subspace of dimension p, and suppose that for all g₁ ∈ 𝖦, with y_{i₁}=g₁^{-1}(y⁰), y_{i₂}=(g₁h)^{-1}(y⁰),*

(5.2) 𝔳_{i₁}(g₁) ⊂ Λ²B₁ *up to* ϵ, dist(𝐯(y_{i₁}),B₁) ≤ ϵ, *and* dist(𝐯(y_{i₂})∧w₂,𝔳_{i₂}(g₁h)) ≤ ϵ *for all unit vectors* w₂ ∈ E₂.

*Let η=Cν₀^{−C}(r^{−4a}(ϵ+r^{i₂−u}ϱ^{−2Q₁ω}))^{1/N}<1, C and N as in Lemma 1.5 with a larger C. Then the points y_{i₁}, g₁ ∈ 𝖦, are contained in two balls of radius ν₀.*

*Proof.* Let g₁ ∈ 𝖦, y₁=y_{i₁}, y₂=y_{i₂}=h^{-1}(y₁), and let w₂ ∈ E₂ be a unit vector. There is 𝐯(y₂)∧w ∈ 𝔳_{i₂}(g₁h) with |𝐯(y₂)∧(w−w₂)| ≤ ϵ. By Lemma 3.2(c) |𝔅(𝐯(y₂),w)| ≤ Cr^{i₂−u}ϱ^{−2Q₁ω}, and |𝔅(𝐯(y₂),w−w₂)| ≤ C|𝐯(y₂)∧(w−w₂)|, because 𝔅(𝐯(y₂),𝐯(y₂))=0. So |𝔅(𝐯(y₂),w₂)| ≤ Cϵ₂, ϵ₂=ϵ+r^{i₂−u}ϱ^{−2Q₁ω}.

Let w₁=h̃w₂, |w₁| ≥ cr^a. As h̃𝐯(y₂)=|h′(y₂)|^{-1}𝐯(y₁) and |h′(y₂)| ≤ Cr^{−a}, we have |𝔅(𝐯(y₁),w₁)|=|h′(y₂)||𝔅(𝐯(y₂),w₂)| ≤ Cr^{−a}ϵ₂. And 𝐯(y₁)∧w₁=|h′(y₂)|Ad(h)(𝐯(y₂)∧w₂) has distance ≤ Cr^{−2a}ϵ from Ad(h)𝔳_{i₂}(g₁h)=𝔳_{i₁}(g₁), so distance ≤ C r^{−2a}ϵ from Λ²B₁. The contraction a₁∧b₁ ↦ ⟨a₁,𝐯(y₁)⟩b₁−⟨b₁,𝐯(y₁)⟩a₁ maps Λ²B₁ into B₁, and 𝐯(y₁)∧w₁ to |𝐯(y₁)|²w₁−⟨w₁,𝐯(y₁)⟩𝐯(y₁). As dist(𝐯(y₁),B₁) ≤ ϵ and |𝐯(y₁)| ≥ 1, this shows that dist(w₁,B₁) ≤ Cr^{−2a}ϵ.

So E₂′=hE₂ ∈ Gr(p,V) satisfies E₂′ ⊂ B₁ up to Cr^{−3a}ϵ, and for all g₁ ∈ 𝖦 E₂′ ⊥ R𝐯(y_{i₁}) up to Cr^{−2a}ϵ₂. If the points y_{i₁} are not contained in two balls of radius ν₀, there are three of them with mutual distances ≥ ν₀, contrary to Lemma 1.5(h). ∎

**Lemma 5.3 (classes).** *For all 𝐦 ∈ 𝖥₁ outside a set of measure ≤ ϱ^{c′} the following is true for all grid times i₁<v of 𝔽′. Write 𝐦=g₁𝐡, g₁ ∈ 𝖶_{i₁−u}. Let 𝖿 be a function on 𝖶_{i₁−u} with ≤ ϱ^{−Q₁²ω} values, or one of the functions*

 g₁ ↦ 𝒱_{i₁}^{♭(a)}(g₁), g₁ ↦ 𝒱_{i₂}^{♭(a)}(g₁h), g₁ ↦ 𝒱_{i₂}^{(a)}(g₁h),

*where i₂ ≥ i₁ is a grid time of 𝔽′, or of 𝔽 in the last case, and h is the part of 𝐡 between i₁ and i₂. For every pair of such functions the set 𝖦 of all g̃₁ ∈ 𝖶_{i₁−u}, for which g̃₁𝐡 ∈ 𝖥₁ and both functions have the same values as for g₁, is not contained in a set {g̃₁: g̃₁^{-1}(y⁰) ∈ A}, where A is the union of two balls of radius ϱ^{c_♮′}, if i₁−u ≥ s′.*

*(𝖿 is one fixed function for each i₁. c_♮′ is the number c_♮ of Proposition 4.3 for 𝔽′.)*

*Proof.* For fixed 𝐡 the words g̃₁ with g̃₁𝐡 ∈ 𝖥₁ are divided into ≤ ϱ^{−3c_♯′} classes by the values of the two functions, since c_♯,ω ≪ c′. The classes of measure <ϱ^{4c_♯′} together have measure ≤ ϱ^{c_♯′}. The other classes are not contained in such a set: for g̃₁𝐡 ∈ 𝖥₁ we have |y⁰−p_{g̃₁}| ≥ c, so |g̃₁^{-1}(y⁰)−q_{g̃₁}| ≤ Cr^{i₁−u} ≤ ϱ^{σ′/2}, and the measure of the set in question is ≤ Cϱ^{c_♮′β}<ϱ^{4c_♯′}, if c_♮′=C(d,β)c′ is large enough compared with c_♯′. ∎

**Step 1: the types of the auxiliary family.** Let 𝐦 ∈ 𝖥₁ be outside the exceptional sets of Section 4 for 𝔽 and 𝔽′ and of Lemma 5.3, and suppose that (a_t,e_t)=(0,p) for a persistent time t of 𝔽. *We claim that, outside another set of 𝐦 of measure ≤ ϱ^{c′}, (a_{t′}^♭,e_{t′}^♭) ∈ {(1,0),(0,p)} for all persistent times t′ of 𝔽′ whose block is contained in (u,t].*

Let x_i be the points of 3.7. By Proposition 4.3(i) dist(𝐯(x_t),B_t) ≤ ϱ^{σ/2}. So Lemma 1.5(f), with ν=ϱ^{c_♮}, c_♮ ≪ σ, N as in Lemma 1.5, gives U ∈ Gr(p,d) such that |P_{U^⊥}L_{x_t}ω| ≤ ϱ^{σ/(4N)} for all unit vectors ω ∈ 𝒱̂_t, hence with 2ϱ^{σ/(4N)} for unit vectors ω ∈ 𝒱_t. We choose U for given x_t and 𝒱_t such that the maximum of |P_{U^⊥}L_{x_t}ω| over the unit vectors of 𝒱_t is minimal. *So U depends only on x_t and 𝒱_t.*

Let t′<t be a grid time of 𝔽′, 𝐦=g₁𝐡, g₁ ∈ 𝖶_{t′−u}, and let h₁ be the part of 𝐡 between t′ and t. Then x_{t′}=h₁(x_t). For ω₁ ∈ 𝔳_{t′}(g₁) we have ω=Ad(h₁^{-1})ω₁ ∈ 𝔳_t(g₁h₁), and by (1.2)

 L_{x_{t′}}(ω₁)=|h₁′(x_t)|𝗈(h₁,x_t)L_{x_t}(ω), |h₁′(x_t)| ≤ Cr^{t−t′}, |ω| ≤ Cr^{−(t−t′)}|ω₁|.

(The last bound is the one for Ad(h₁^{-1}) in 2.2.) So there is no loss of precision, although h₁ is long: with U₁=𝗈(h₁,x_t)U

(5.3) |P_{U₁^⊥}L_{x_{t′}}ω₁| ≤ Cϱ^{σ/(4N)}|ω₁| *for* ω₁ ∈ 𝔳_{t′}(g₁).

For fixed 𝐡 and for each of the ≤ ϱ^{−2c_♯} possible values of 𝒱_t the map T=C^{-1}P_{U₁^⊥}L_{x_{t′}} is fixed. As σ ≫ b′, Lemma 2.1(b) for the lists of 𝔽′ shows: outside a set of g₁ of measure ≤ Cϱ^{−2c_♯}ϱ^{10c′} ≤ ϱ^{2c′} the number |P_{U₁^⊥}L_{x_{t′}}ω| is 𝔽′-small for all unit vectors ω ∈ 𝒱_{t′}^{♭(a)}(g₁), for all levels a. If t′ is a persistent time of 𝔽′, the same holds for the unit vectors of 𝒱̂_{t′}^♭; and dist(𝐯(x_{t′}),B_{t′}^♭) ≤ ϱ^{σ′/2}, n(B_{t′}^♭) ≥ ϱ^{c_♮′}, c_♮′ ≪ σ′. So the second part of Lemma 1.5(f) gives a_{t′}^♭p+e_{t′}^♭ ≤ p. By (5.1) for 𝔽′, e_{t′}^♭ ≥ p if a_{t′}^♭=0. This proves the claim.

**Step 2: the first persistent time.** Let i₁=u+100ℓ′, and let i₂ be the persistent time of 𝔽′ in the block [i₁,i₁+ℓ′]. *We claim that, outside a set of 𝐦 of measure ≤ ϱ^{3Q₁ω}, (a_{i₂}^♭,e_{i₂}^♭)≠(0,p).* (So under the hypothesis of Step 1 the type of i₂ is (1,0).)

Let 𝐦=g₁𝐡, g₁ ∈ 𝖶_{i₁−u}. The g₁, for which the set of the 𝐡 with g₁𝐡 ∈ 𝖥₁ has measure <ϱ^{4Q₁ω}, contribute at most Cϱ^{4Q₁ω} to 𝖥₁; we exclude them. For the other g₁ and all these 𝐡 we have p_𝐦=g₁(p_𝐡), so by (T3) dist(𝐯(p_𝐡),g₁^{-1}Z) ≤ Cr^{−200ℓ′}ϱ^{b_Z}; hence μ((g₁^{-1}Z)^{[ϱ^{b_Z/2}]}) ≥ cϱ^{4Q₁ω}. As in Case II of 3.6, now with the width ϱ^{b_Z/2} and the mass ϱ^{8Q₁ω}, we find that g₁^{-1}Z=Z₁ up to ϱ^{c(d)b_Z} for one of ≤ ϱ^{−Q₁²ω} subspaces Z₁ ∈ Gr(p+2,V). We choose Z₁ as a function of g₁, with a special value for the excluded g₁. The set Z₁^{[ϱ^{c(d)b_Z}]} has a mass ≥ cϱ^{4Q₁ω}, so it contains two points x,x̄ with |x−x̄| ≥ ϱ^{Q₁²ω}; as 𝔅(𝐯(x)+𝐯(x̄),𝐯(x)+𝐯(x̄))=2|x−x̄|², n(Z₁) ≥ ϱ^{3Q₁²ω} ≥ ϱ^{c_♮′}. (Q₁ is large compared with C(d)/β.)

By (T3) every W₀=𝐯(y⁰)∧Σc_j𝐯(y^j) has distance ≤ Cϱ^{b_Z}max|c_j| from Λ²Z, and by (3.8), r₀=p, |Ad(g₁^{-1})W₀| ≥ cr^{−100ℓ′}ϱ^{Q₁ω}max|c_j|. So 𝔳_{i₁}(g₁) ⊂ Λ²(g₁^{-1}Z) up to an 𝔽′-small error, and dist(𝐯(y_{i₁}),g₁^{-1}Z) is 𝔽′-small, since 𝐯(y_{i₁}) is a multiple of g̃₁^{-1}𝐯(y⁰). The same is true with Z₁ in the place of g₁^{-1}Z.

Now suppose that (a_{i₂}^♭,e_{i₂}^♭)=(0,p). Let B₂=B_{i₂}^♭(𝐦), and let E₂ be the space E in (1.3) for 𝒱̂_{i₂}^♭. We use Lemma 5.3 with the functions Z₁ and 𝒱_{i₂}^{♭(a)}(g₁h), a being the level of 𝒱_{i₂}^♭ and h the part of 𝐦 between i₁ and i₂. For g̃₁ in the class 𝖦 of g₁ we have 𝔳_{i₂}(g̃₁h) ⊂ 𝒱_{i₂}^♭ with the same space 𝒱_{i₂}^♭, so by Lemma 1.5(d) 𝐯(y)∧E₂=𝔳_{i₂}(g̃₁h) for y=(g̃₁h)^{-1}(y⁰), up to an 𝔽′-small error. So the conditions of Lemma 5.2 are satisfied for 𝖦,B₁=Z₁,B₂,E₂, ν₀=ϱ^{c_♮′} and an 𝔽′-small ϵ. Here a=i₂−i₁ ≤ ℓ′ and i₂−u ≥ 100ℓ′, so r^{−4a}(ϵ+r^{i₂−u}ϱ^{−2Q₁ω}) ≤ ϱ^{50mσ′}, and η<1, because c_♮′ ≪ σ′. So the points g̃₁^{-1}(y⁰), g̃₁ ∈ 𝖦, are contained in two balls of radius ϱ^{c_♮′}, contrary to Lemma 5.3. This proves the claim.

**Step 3: end of the proof.** Let 𝐦 ∈ 𝖥₁ be outside of all exceptional sets, and suppose that (a_t,e_t)=(0,p). As t−u ≥ ℓ and v−t ≥ s are much larger than ℓ′, the blocks [i₁+qℓ′,i₁+(q+1)ℓ′], 0 ≤ q ≤ q₁, are contained in (u,t], where i₁=u+100ℓ′ and i₁+(q₁+1)ℓ′=t. (t−u is a multiple of s, and s is a multiple of ℓ′.) Let t_q′ be the persistent times of 𝔽′ in these blocks. By Step 1 all their types are (1,0) or (0,p), and by Step 2 the type of t₀′ is (1,0).

*Let t_q′ have the type (1,0), and let t\* be t_{q+1}′, or t if q=q₁. Then t\* does not have the type (0,p)* (for 𝔽′ or for 𝔽). For this we use Lemma 5.2 with i₁,i₂ replaced by t_q′,t\*. Let B₁=B_{t_q′}^♭(𝐦), and let B₂,E₂ be B_{t\*}^♭ and the space E for 𝒱̂_{t\*}^♭, or B_t and the space E for 𝒱̂_t. Let h be the part of 𝐦 between t_q′ and t\*, and 𝖦 the class of Lemma 5.3 for the functions g₁ ↦ 𝒱_{t_q′}^♭ and g₁ ↦ 𝒱_{t\*}^♭ (or 𝒱_t), at the levels that occur for 𝐦. For g̃₁ ∈ 𝖦 we have 𝔳_{t_q′}(g̃₁) ⊂ 𝒱_{t_q′}^♭ up to an 𝔽′-small error; so Lemma 1.5(e) gives the first two relations in (5.2). If t\* has the type (0,p), Lemma 1.5(d) gives the third one. As a=t\*−t_q′ ≤ 2ℓ′ and t\*−u ≥ 100ℓ′, we get η<1 as in Step 2, and a contradiction to Lemma 5.3.

So by induction t₀′,…,t_{q₁}′ have the type (1,0), and t does not have the type (0,p). This contradiction proves Proposition 5.1; all exceptional sets together have measure ≤ ϱ^{2Q₁ω}, because ω ≪ c ≪ c′. ∎

## 6. States; proof of Claim 1

**6.1 States.** Let 𝔽 be a main family. (For 𝔽₁ and for the auxiliary families we take constant functions 𝖿_t in Lemma 4.2; for 𝔽₂ they are given in Section 7.) *In this section and in Section 7 we call 𝐦 ∈ 𝖥₁ typical (for 𝔽), if it does not belong to the exceptional sets of Lemma 4.2 and Proposition 5.1.* The other 𝐦 ∈ 𝖥₁ have measure ≤ 2ϱ^{2Q₁ω}, which is much less than ν(𝖥₁). Let 𝐦 be typical.

(6.1) *For every persistent time t one of the following two statements is true: a_t=1, a_t′=0, e_t′ ≥ p+1 (state A); a_t=0, a_t′=1, e_t ≥ p+1 (state B).*

*Proof.* By (R1) with i=i′=t, 𝒱_t ⊥ 𝒩_t, so 𝒱̂_t ⊥ 𝒩̂_t up to an 𝔽-small error. If a_t=a_t′=1, then Λ²B_t ⊥ Λ²B_t up to an 𝔽-small error, contrary to Lemma 1.5(g). If a_t=a_t′=0, then e_t,e_t′ ≥ p+1 by Proposition 5.1. So there are E ⊂ B_t^⊥, E₁ ⊂ B_t^⊥ of dimension p+1 with B_t∧E ⊂ 𝒱̂_t, B_t∧E₁ ⊂ 𝒩̂_t, again contrary to Lemma 1.5(g). In the other cases use Proposition 5.1 again. ∎

(6.2) *In state A 𝒱_t is full, and in state B 𝒩_t is full* (see the definition in 3.4): by Proposition 4.3 and (1.3), Λ²B_t ⊂ 𝒱̂_t or Λ²B_t ⊂ 𝒩̂_t, and σ₁ ≪ b_ℓ ≪ b, c_♮ ≪ σ₁.

(6.3) *If t₁<t₂ are persistent times, then it is not possible that t₁ has the state B and t₂ the state A.*

*Proof.* As consecutive persistent times have a difference ≤ 2ℓ, we may assume t₂−t₁ ≤ 2ℓ. (If the claim holds for consecutive persistent times, it holds in general.) Let h be the part of 𝐦 between t₁ and t₂. By (R1) 𝒱_{t₁} ⊥_h 𝒩_{t₂}, so 𝒱_{t₁} ⊥ Ad(h)𝒩_{t₂} up to an 𝔽-small error, because r^{−4ℓ}=ϱ^{−4mσ}. If t₁ has the state B and t₂ the state A, there are E ⊂ B_{t₁}^⊥, E₁ ⊂ B_{t₂}^⊥ of dimension p+1 with B_{t₁}∧E ⊂ 𝒱̂_{t₁} and B_{t₂}∧E₁ ⊂ 𝒩̂_{t₂}. So B_{t₁}∧E ⊥ hB_{t₂}∧hE₁ up to an 𝔽-small error, n(hB_{t₂}) ≥ cr^{4ℓ}ϱ^{c_♮} ≥ ϱ^{Qσ}, contrary to Lemma 1.5(g). ∎

*So the states of the persistent times of a typical word are, in increasing order,* A,…,A,B,…,B. This order is the reason why two linking pairs that follow each other cannot exist in one bad window.

**6.2 The local spaces 𝒞(h).** *In the rest of this section 𝔽=𝔽₁, s=s₁, ℓ=ℓ₁=ms₁; so L=10ℓ.* We claim that for all typical 𝐦 outside a set of measure ≤ ϱ^{c₁} the following holds for all persistent times t with the word h of the persistent step: 𝒞(h) is defined and

(6.4) dist(Xω,𝒱_t) ≤ ϱ^{b_ℓ} *for unit vectors* X ∈ 𝒞(h), ω ∈ 𝒱_t⁺, dist(Xω,𝒩_t) ≤ ϱ^{b_ℓ} *for unit vectors* X ∈ 𝒞(h), ω ∈ 𝒩_t⁺.

*Proof.* Let 𝐦=ghg′ at the times t,t+s. We fix t, the position k of the step in the block, g and g′; so 𝒱_t and 𝒩_t⁺ are fixed. We also fix one of the ≤ ϱ^{−2c_♯} values of (𝒱_t⁺,𝒩_t). Let T: End(𝔤) → Hom(𝒱_t⁺,𝔤)⊕Hom(𝒩_t⁺,𝔤), TX=C^{-1}(P∘X|\_{𝒱_t⁺},P′∘X|\_{𝒩_t⁺}), where P,P′ are the Euclidean projections to the orthogonal complements of 𝒱_t and 𝒩_t, ‖T‖ ≤ 1. For X=Ad(h)/|Ad(h)| the number |TX| is 𝔽-small by (4.1), hence ≤ ϱ^{b_𝒞}, as b_𝒞 ≪ b. By Lemma 2.1(b) for the list of the spaces 𝒞(h), |TX| ≤ ϱ^{b_𝒞°} for all unit vectors X ∈ 𝒞(h), except for a set of h of measure ≤ Cϱ^{2c_𝒞}. The sum of these exceptional measures is ≤ Cϱ^{2c_𝒞−2c_♯} ≤ ϱ^{c_𝒞}, as c₁ ≪ c_𝒞; and b_ℓ ≪ b_𝒞. The set where 𝒞(h) is not defined has measure ≤ ϱ^{c_𝒞}. ∎

**6.3 Claim 1, first case: some typical 𝐦 as in 6.2 has both states.** Then by (6.3) there are consecutive persistent times t₁<t₂, t₂−t₁ ≤ 2ℓ, such that t₁ has the state A and t₂ the state B. We put 𝒱=𝒱_{t₁}, 𝒱′=𝒱_{t₁}⁺, 𝒩=𝒩_{t₂}, 𝒩′=𝒩_{t₂}⁺. By (6.2) 𝒱 and 𝒩 are full. By (R1), for the times t₁+s ≤ t₂, 𝒱′ ⊥_w 𝒩, w=e_{t₁+s+1}⋯e_{t₂}, up to an 𝔽-small error, so 𝒱′ ⊥ Ad(w)𝒩 up to ϱ^{b_ℓ}. With (6.4) for t₁ and t₂ we have (3.3). So (t₁,t₂) is a linking pair of 𝐦, that is, of every path (y;l,𝐦,R), and it lies in (u,v]. For (y,l) ∈ 𝖣(𝐦), R ∈ 𝖣′(𝐦) this path belongs to 𝒬. So (t₁,t₂) is a linking pair for all paths of 𝒬. ∎

**6.4 Claim 1, second case: no typical 𝐦 as in 6.2 has both states.** Then there is a set 𝖥₂ ⊂ 𝖥₁ of typical 𝐦 as in 6.2 with ν(𝖥₂) ≥ ϱ^{2Q₁ω}, for which all persistent times have the state A, or a set for which all have the state B. *We consider the first possibility; the second one is its mirror image (see the end of the proof).* Let t be the persistent time of the last block. As v is a grid time, v−2ℓ ≤ t ≤ v−2s. By making 𝖥₂ smaller by a constant factor we may assume that t and its position in the block do not depend on 𝐦. *We shall find a full space 𝒩 on the right side of v, by looking at the points p_R, R ∈ 𝖣′(𝐦).*

*The points on the right side.* For 0 ≤ a ≤ d+2 let j_a=v+as. We write R=(w_a,R_a) with w_a ∈ 𝖶_{as}, and R_a=(h_a,R_{a+1}), h_a ∈ 𝖶_s. Let Z_a(R_a) ⊂ V be the subspaces of Lemma 2.1 for G=𝖶_{n−j_a}, 𝖤=V, 𝔳(R_a)=R𝐯(p_{R_a}), with the widths ϱ^{b^{[a]}} and the masses ϱ^{c^{[a]}}, where b^{[0]}=b₀, b^{[a+1]}=(4(d+2))^{−(d+2)}b^{[a]}/32, c^{[a]}=(3^{d+2}+2)^{a+1}c₀. So all b^{[a]} ≫ b, and Q₁ω ≪ c^{[a]} ≪ c₁. The number of all these spaces is ≤ ϱ^{−Q₃c₀}, Q₃=Q₃(d). For all R outside a set of measure ≤ ϱ^{c₀} the following is true.

 (Z1) *The spaces Z_a(R_a) exist, and Z_{a+1}(R_{a+1}) ⊂ h_a^{-1}Z_a(R_a) up to an 𝔽-small error, 0 ≤ a ≤ d+1.* This is proved as (R2): 𝐯(p_{R_a}) is a multiple of h̃_a𝐯(p_{R_{a+1}}).

 (Z2) *dim Z_a(R_a) ≥ p+2, n(Z_a(R_a)) ≥ ϱ^{σ₁}.* Indeed, if 𝒱 is an element of the list, l=dim 𝒱, then the R_a with dist(𝐯(p_{R_a}),𝒱) ≤ Cϵ_l have mass ≥ θ_l ≥ ϱ^{Q₃c₀}. So by (3.1) l ≥ p+2, since c₀ ≪ b₀; and there are two such points p_{R_a},p_{R̄_a} with a distance ≥ ϱ^{2Q₃c₀/β}. As in Step 2 of Section 5 this gives n(𝒱) ≥ ϱ^{5Q₃c₀/β} ≥ ϱ^{σ₁}.

 (Z3) *If dim Z_a(R_a)=dim Z_{a+1}(R_{a+1}), then 𝒞(h_a) is defined, and dist(Xω,Λ²Z_a(R_a)) ≤ ϱ^{b_ℓ} for unit vectors X ∈ 𝒞(h_a), ω ∈ Λ²Z_{a+1}(R_{a+1}).* This is proved as (6.4): now Ad(h_a)Λ²Z_{a+1}=Λ²Z_a up to an 𝔽-small error, R_{a+1} and the value of Z_a are fixed.

By (Z1), (Z2) p+2 ≤ dim Z_{d+2} ≤ ⋯ ≤ dim Z₀ ≤ d+2. So there is a ≤ d+1 with dim Z_a=dim Z_{a+1}. Hence for every 𝐦 ∈ 𝖥₂ there is a ≤ d+1 such that the set 𝖣₁(𝐦) of the R ∈ 𝖣′(𝐦) with (Z1)–(Z3) and dim Z_a=dim Z_{a+1} has mass ≥ ϱ^{11ω}. We may assume that a does not depend on 𝐦. For w_a ∈ 𝖶_{as} let 𝖱(𝐦,w_a)={R_a: (w_a,R_a) ∈ 𝖣₁(𝐦)}, and let 𝖯 be the set of all pairs (𝐦,w_a), 𝐦 ∈ 𝖥₂, for which 𝖱(𝐦,w_a) has mass ≥ ϱ^{12ω}. By Fubini's theorem (ν⊗ν)(𝖯) ≥ ϱ^{3Q₁ω}. *(So we compare only pairs R,R̄ with the same first letters w_a, but we need not count these pairs in 𝖣′(𝐦)×𝖣′(𝐦), where they have a very small measure.)*

*Orthogonality.* Let (𝐦,w_a) ∈ 𝖯, 𝐦=ghh₀ at the times t,t+s, where h is the word of the persistent step. By Lemma 3.2(b), for i=t+s<v, we have for unit vectors ω ∈ 𝔳_{t+s}(gh) and all R_a,R̄_a ∈ 𝖱(𝐦,w_a)

 |κ(ω,Ad(h₀w_a)(𝐯(p_{R_a})∧𝐯(p_{R̄_a})))| ≤ ϱ^{1/4}.

For Z in the list of the spaces Z_a let A_Z be the set of the R_a ∈ 𝖱(𝐦,w_a) with Z_a(R_a)=Z. We use Lemma 2.1(c) with the bilinear map β(z,z̄)=C^{-1}r^L(κ(ω_ν,Ad(h₀w_a)(z∧z̄)))\_ν, (ω_ν) an orthonormal basis of 𝔳_{t+s}(gh); ‖β‖ ≤ 1 by the bound for Ad(h) in 2.2, since h₀w_a has a length ≤ 2ℓ+(d+1)s ≤ L. As ϱ^{2c^{[a]}} is much smaller than ϱ^{12ω}, there is R_a ∈ 𝖱(𝐦,w_a) such that for Z=Z_a(R_a)

(6.5) 𝔳_{t+s}(gh) ⊥ Ad(h₀w_a)Λ²Z *up to* ϱ^{b^{[a+1]}}.

*From 𝔳 to 𝒱.* For fixed h₀,w_a and for each Z in the list we use Lemma 2.1(b) for the space 𝒱_t⁺, which is the space 𝒱_{t+s}^{(·)}(gh) of a certain level, and with Tω=C^{-1}r^L(κ(ω,Ad(h₀w_a)ω_ν′))\_ν, (ω_ν′) an orthonormal basis of Λ²Z. The width of the list is ≥ ϱ^b ≥ ϱ^{b^{[a+1]}}. So the set 𝖡 of all pairs (𝐦,w_a), for which there is an element Z of the list with (6.5), but not with

(6.6) 𝒱_t⁺ ⊥ Ad(h₀w_a)Λ²Z *up to an 𝔽-small error,*

has measure ≤ Cϱ^{−Q₃c₀}ϱ^{2c₁} ≤ ϱ^{c₁}. This is less than the measure of 𝖯. So there are (𝐦,w_a) ∈ 𝖯 and R_a=(h_a,R_{a+1}) ∈ 𝖱(𝐦,w_a) with (6.6) for Z=Z_a(R_a).

*The linking pair.* Let 𝒱=𝒱_t, 𝒱′=𝒱_t⁺, 𝒩=Λ²Z_a(R_a), 𝒩′=Λ²Z_{a+1}(R_{a+1}), j=t, j′=v+as, R=(w_a,R_a) ∈ 𝖣′(𝐦). 𝒱 is full, because t has the state A. 𝒩 is full: let B ⊂ Z_a(R_a) be a subspace of dimension p+2 that contains a unit vector ω with 𝔅(ω,ω)=n(Z_a(R_a)); then n(B) ≥ ϱ^{σ₁}, Λ²B ⊂ 𝒩, and [Λ²B,𝒩] ⊂ 𝒩. The word between j+s and j′ is w=h₀w_a. So (3.3) follows from (6.4), (Z3) and (6.6). Moreover j+s ≤ j′ ≤ j+2ℓ+(d+1)s ≤ j+L. So (j,j′) is a linking pair of (y;l,𝐦,R) for (y,l) ∈ 𝖣(𝐦). As this path belongs to 𝒬, it is a linking pair for all paths of 𝒬. It lies in (u,v+L].

*The mirror image.* If all persistent times have the state B for 𝐦 ∈ 𝖥₂, let t be the persistent time of the first block, u+ℓ ≤ t ≤ u+2ℓ. 𝒩_t is full. The points p_{R_a} are replaced by the points l_a^{-1}(y) for (y,l) ∈ 𝖣(𝐦), where l_a=e₁⋯e_{u−as}; this is possible, because u−(d+3)s>N₀/4, and by [X, Lemma 3.1(b)] we have (3.6) also for the time u−as in the place of u. We obtain a and 𝒱=Λ²Z_{a+1}, 𝒱′=Λ²Z_a, where Z_{a+1} belongs to the time j=u−(a+1)s, and Z_a to the time j+s, with 𝒱=Ad(h_j)𝒱′ up to an 𝔽-small error, h_j=e_{j+1}⋯e_{j+s}. Now (Z3) says that dist(Xω,Λ²Z_{a+1}) ≤ ϱ^{b_ℓ} for unit vectors X ∈ 𝒞(h_j), ω ∈ Λ²Z_a; this is proved as (6.4), with fixed (y,l_{a+1}) and a fixed value of Z_a. The analogue of (6.6) is 𝒱′ ⊥ Ad(w)𝒩_t, where w is the word between j+s and t. So (j,t) is a linking pair, with 𝒩=𝒩_t, 𝒩′=𝒩_t⁺, and it lies in (u−L,v]. This completes the proof of Claim 1. ∎

## 7. Proof of Claim 2

*In this section 𝔽=𝔽₂, s=s₂, ℓ=ℓ₂=ms₂.* The steps are now short compared with s₁; s₁ is a multiple of 2ℓ. We use Lemma 4.2 with the following functions: for a step (t,t+s] of grid times let j be the multiple of s₁ with j ≤ t<j+s₁, and

 𝖿_t(𝐦)=𝒞(e_{j+1}⋯e_{j+s₁}) *(or "not defined").*

It has ≤ ϱ^{−C(d)c_𝒞} ≤ ϱ^{−c₂} values. (This is the reason for the order c_𝒞 ≪ c₂ in (3.2).)

**Lemma 7.1.** *Let (j,j′) be a linking pair for the paths of 𝒬, which lies in (u,v]. Let 𝐦 ∈ 𝖥₁ be typical for 𝔽₂, let i be a persistent time of 𝐦 with j ≤ i, i+s ≤ j+s₁, and i′ a persistent time with j′ ≤ i′, i′+s ≤ j′+s₁. Then with h\*=e_{i+1}⋯e_{i′}*

(7.1) Λ²B_i ⊥ Λ²(h\*B_{i′}) *up to* ϱ^{c(d)b_ℓ}.

*Proof.* As 𝐦 ∈ 𝖥, (j,j′) is a linking pair for 𝐦. Let 𝒱,𝒱′,𝒩,𝒩′ be the subspaces in (3.3), which we choose as functions of 𝒞(h_j), w, 𝒞(h_{j′}), and let B be the space in the definition of "full" for 𝒱. In the proof "small" means ≤ ϱ^{c(d)b_ℓ}. As σ₂ ≪ σ₁ ≪ b_ℓ, small numbers remain small, if they are multiplied by r^{−QL} or ϱ^{−Qσ₁}.

We write h_j=a₁ha₂, where h=e_{i+1}⋯e_{i+s} is the word of the persistent step. *Let h₁ ∈ H_i(𝐦).* By the choice of 𝖿_i we have 𝒞(a₁h₁a₂)=𝒞(a₁ha₂). So by (3.3) and Ad(a₁h₁a₂)/|Ad(a₁h₁a₂)| ∈ 𝒞(a₁h₁a₂) up to ϱ^{b_𝒞°}

 Ad(a₁h₁a₂)𝒱′ ⊂ 𝒱 *up to* Cr^{−2s₁}(ϱ^{b_ℓ}+ϱ^{b_𝒞°}),

with equality because of the dimensions. Hence 𝒳:=Ad(a₁^{-1})𝒱=Ad(h₁)𝒳′ with 𝒳′:=Ad(a₂)𝒱′ up to a small error *for all h₁ ∈ H_i(𝐦)*, and by Proposition 4.3(iii) ι(B_i,𝒳) is small. *(At this point we need that the definition of a linking pair speaks of 𝒞(h_j) and not of h_j: the subspaces 𝒱,𝒱′ do not change, if h is replaced by h₁.)*

By (2.1) n(a₁^{-1}B) ≥ ϱ^{4σ₁}, ι(a₁^{-1}B,𝒳) is small, and Λ²(a₁^{-1}B) ⊂ 𝒳 up to a small error. Let 𝒳₁ be a₁^{-1}B-invariant and 𝒳₂ B_i-invariant, both equal to 𝒳 up to small errors (Lemma 1.5(a)). The type of (a₁^{-1}B,𝒳₁) has a=1; otherwise 𝒳₁ would be orthogonal to Λ²(a₁^{-1}B) by (1.3), and Λ²(a₁^{-1}B) would be orthogonal to itself up to a small error, contrary to Lemma 1.5(g). By Lemma 1.5(c) the type of (B_i,𝒳₂) has a=1, so

 Λ²B_i ⊂ Ad(a₁^{-1})𝒱 *up to a small error, and in the same way* Λ²B_{i′} ⊂ Ad(a₃^{-1})𝒩, a₃=e_{j′+1}⋯e_{i′}.

By (3.3) 𝒱=Ad(h_j)𝒱′ ⊥ Ad(h_jw)𝒩 up to a small error. As a₁^{-1}h_jwa₃=e_{i+1}⋯e_{i′}=h\*, we get Ad(a₁^{-1})𝒱 ⊥ Ad(h\*)Ad(a₃^{-1})𝒩, and (7.1) follows. (It is not claimed that 𝒱 and 𝒩 are the spaces 𝒱_i and 𝒩_{i′} of the window; only the words connect them.) ∎

**Proof of Claim 2.** Let (u,v) be bad for 𝒬, and let (j₁,j₁′),(j₂,j₂′) be linking pairs for the paths of 𝒬 that lie in (u+s₁,v−s₁], j₁′+2s₁ ≤ j₂. Let 𝐦 be typical for 𝔽₂. Let (j,j′) be one of the two pairs. As s₁ is a multiple of ℓ and j−u is a multiple of s₁, [j,j+s₁] and [j′,j′+s₁] contain blocks of 𝔽₂. Let i,i′ be persistent times as in Lemma 7.1, let i₋ be the persistent time of the block [j−ℓ,j], and i₊ the persistent time of the block [j′+s₁,j′+s₁+ℓ]. These blocks are contained in the open interval (u,v), and i₋<i<i′<i₊.

*(I) i₊ has the state B.* Suppose that i₊ has the state A. By (6.3) i and i′ also have the state A. So Λ²B_i ⊂ 𝒱̂_i, Λ²B_{i′} ⊂ 𝒱̂_{i′}, and there is E₁ ⊂ B_{i₊}^⊥, dim E₁=p+1, with B_{i₊}∧E₁ ⊂ 𝒩̂_{i₊}. Let h₂=e_{i+1}⋯e_{i₊}, h₂′=e_{i′+1}⋯e_{i₊}, so h₂=h\*h₂′. All these words have lengths ≤ 2L. By (R1) 𝒱_i ⊥_{h₂} 𝒩_{i₊} and 𝒱_{i′} ⊥_{h₂′} 𝒩_{i₊}. Hence, up to small errors (≤ ϱ^{c(d)b_ℓ}),

 Λ²B_i ⊥ h₂B_{i₊}∧h₂E₁, Λ²B_{i′} ⊥ h₂′B_{i₊}∧h₂′E₁.

By Proposition 4.3(i) and (2.1) n(B_i), n(B_{i′}), n(h\*B_{i′}), n(h₂B_{i₊}), n(h₂′B_{i₊}) ≥ ϱ^{Qσ₁}, since all these words have lengths ≤ 2L. So by the third statement of Lemma 1.5(g) B_i ⊥ h₂E₁ and B_{i′} ⊥ h₂′E₁ up to small errors. We apply h\* to the second relation: h\*B_{i′} ⊥ h₂E₁. So the subspace E₂=h₂E₁ of dimension p+1 is orthogonal to B_i and to h\*B_{i′}, while Λ²B_i ⊥ Λ²(h\*B_{i′}) by (7.1), up to small errors. This contradicts the last statement of Lemma 1.5(g).

*(II) i₋ has the state A.* This is the mirror image of (I): if i₋ has the state B, then i and i′ have the state B, Λ²B_i ⊂ 𝒩̂_i, Λ²B_{i′} ⊂ 𝒩̂_{i′}, there is E₁ ⊂ B_{i₋}^⊥ of dimension p+1 with B_{i₋}∧E₁ ⊂ 𝒱̂_{i₋}, and (R1) for the pairs of times (i₋,i),(i₋,i′) shows that E₁ is orthogonal to h₃B_i and to h₃h\*B_{i′}, h₃=e_{i₋+1}⋯e_i, contrary to (7.1) and Lemma 1.5(g). (As in (I), n(B_{i₋}), n(h₃B_i), n(h₃h\*B_{i′}) ≥ ϱ^{Qσ₁} by Proposition 4.3(i) and (2.1).)

Now let i₊ belong to the first pair (j₁,j₁′), and i₋ to the second pair (j₂,j₂′). Then i₊<j₁′+s₁+ℓ ≤ j₂−ℓ ≤ i₋, because 2ℓ ≤ s₁. By (I) i₊ has the state B, by (II) i₋ has the state A. This contradicts (6.3). ∎ (A shorter proof of a slightly stronger statement is in `AUDIT-GAP-ABOVE-OBSTRUCTION-4.md`, Section 4.1.)

With Claims 1 and 2 Proposition 3.1 is proved, and so is Theorem Y (see 3.4). ∎

## 8. Complements

**8.1 Proofs of Corollaries 3 and 4.** *Corollary 3.* We follow [X, 7.5]. Let S be the smallest round sphere that contains Λ_Γ, q′=dim S ≤ q; so t_{q′} ≤ t_q. Γ preserves S, and it acts faithfully on the hyperbolic space H^{q′+1} bounded by S as a torsion-free convex cocompact group Γ_S with the same limit set and the same exponent; if Λ_Γ=S, then i(Γ) ≥ e(Γ) ≥ ½ as in [X, 7.5]. So let Λ_Γ≠S. If q′ ≤ 3 and D ≤ 3, use Corollary 1 for d=D (t_D=0). If q′ ≤ 4 and D ≥ 4, Λ_Γ is contained in a round 4-sphere, and the claim is [X, Corollary 3] with p=1. Let q′ ≥ 5.

If δ_Γ ≥ q′/2−¼, then δ_Γ ≥ ⌊(q′−1)/2⌋+¼, and by [X, (7.5)] i(Γ) has a positive lower bound that depends only on q′. If t_{q′}+η ≤ δ_Γ<q′/2−¼, let p′=⌈(q′−1)/3⌉ ≥ 2; so t_{q′}=p′−1 and α_{p′−1}(Γ_S) ≥ δ_Γ−(p′−1) ≥ η by (0.1), and δ_Γ<q′/2. *Proposition 3.1 is a statement on Γ_S only; we use it with d=q′, p=p′ and β=η/9.* (We may pass to the subgroup of index ≤ 2 of the elements that preserve the orientation of H^{D+1}. Orientation reversing elements of Γ_S do no harm: in Sections 1–7 we used only O_γ ∈ O(d).) The deduction of the gap for Γ from this proposition is that of [X, 7.5], case q′=q: we choose a point of S∖Λ_Γ as ∞, so S=R^{q′}∪{∞} ⊂ R^D∪{∞}, and in 7.1–7.3 of [X] we use C¹-functions on R^D, while all points y,y′,y_j,z\*,x,p_R,p_𝐦,q_𝐦 are in R^{q′} and the bilinear forms are those of Γ_S. As δ_Γ ≤ D/2, there are no poles with Re s>δ_Γ. So i(Γ) ≥ min(ε\*,1/N₀)/20 with the numbers for d=q′ and β=η/9. In all cases the bound depends only on q′ ≤ q and η. ∎

*Corollary 4.* Suppose that δ>⌊(p_n−2)/3⌋ for infinitely many n. We pass to a subsequence for which p_n=q is constant. As δ>0, δ>t_q, and Corollary 3 with η=min(1,δ−t_q) gives i(Γ_n) ≥ ε′(q,η)>0 for all n of the subsequence, a contradiction. So δ ≤ ⌊(p_n−2)/3⌋ for all large n; as δ>0 and the right side is an integer, it is ≥ ⌈δ⌉ ≥ 1. ∎

**8.2 Where the hypotheses are used.** *d ≤ 3p+1* is used only in Lemma 1.4, through the fact that a Lorentzian subspace of dimension 2p+3 has no orthogonal subspace of dimension p+1. *p ≥ 2* is used in Lemma 1.1 and Lemma 1.2(b): the algebra so(1,p+1) has to be simple, and its modules Λ²B and B have to be different. For p=1, that is d ≤ 4, B has dimension 3, and Λ²B ≅ B as so(1,2)-modules; then there are other invariant subspaces. These dimensions are covered by the results quoted in the proof of Corollary 1; we have not tried to adapt the proof to them. *The non-concentration* (3.1) near subspaces of dimension p+1 is used in 3.6, Lemma 2.2, Lemma 5.3 (only for balls), 5 (Step 2) and 6.4. *δ ≤ d/2* is used only in the deduction of the gap ([X, 7.4]); there it guarantees that there are no poles with Re s>δ.

**8.3 What the proof depends on.** (a) [X], Theorem 2.1, 3.2–3.4 with Lemma 3.1 and Proposition 3.3, and Section 7; four AI agents audited complementary parts of [X]; all four reports say "valid with minor fixes", and the one on Sections 1 and 2 checked Theorem 2.1 for every d ≥ 1. Our remark in 3.1 that the parts of [X] used here hold for every d was checked in two of the four audits of this text (`AUDIT-GAP-ABOVE-OBSTRUCTION-2.md`, Section 3(c); `AUDIT-GAP-ABOVE-OBSTRUCTION-4.md`, Section 3(a), with a table). (b) [D3], the formulas of 1.2, the words of 4.2, and through [X] also Lemma 8(ii), the proof of Lemma 9, 4.5, Lemma 14, 6.1–6.4 and Section 8. (c) [C, Lemma 1 and Proposition 3]. (d) Through (a) to (c): [E], Section 1, (2.1), (2.2), Lemma 4, Steps 1 to 3 and the beginning of Step 4 of the proof of Proposition 1; [U, Proposition 3.1]; ALLDIM, Section 2; the theorems of Balog–Szemerédi–Gowers, Plünnecke, Ruzsa and He–de Saxcé quoted in [E], and Hadfield's theorem (H) of [X, 7.1]. (e) For the corollaries the results that are cited there. Sections 1–7 are complete up to these facts and to standard facts on semisimple Lie algebras (complete reducibility) and on semialgebraic functions (Tarski–Seidenberg, Puiseux expansion). No value of ε(d,α₀) is given; it depends on the constants of a discretised sum-product theorem and, through the exponents in (3.2), on exponents in Łojasiewicz's inequality. T₀(Γ,α₀) is not uniform in Γ.

**8.4 What is new and what is due to others.** *New, as far as we know:* Theorem Y and Corollaries 1, 2 for d=7 and d ≥ 9, Corollary 3 for q=7 and q ≥ 9, Corollary 4 for p_n=7 and p_n ≥ 9; a proof of [O, Theorem W] for d=5 and of [X, Theorem X] for d=6,8 without a decision tree. In the proof: minimal heavy subspaces of the Lie algebra and their rigidity (Sections 2 and 4), the two states (6.1)–(6.3), and linking pairs (3.4). *The words and paths, the bilinear forms and the deduction of the gap are those of* [D3]; *the inverse theorem and the analysis of a bad window are those of* [X]. The use of many words with the same values, in order to show that a subspace is invariant under a large group, is a common idea in the theory of random walks and of stationary measures; we do not know a source for the form that is used here. The credits of [D3, 9.4], [O, 8.4] and [X, 8.4] apply without change: the gain that depends only on δ and the use of the sum-product theorem for |γ′| are due to J. Bourgain and S. Dyatlov, arXiv:1704.02909v2 (d=1); cancellation in iterated transfer operators is Dolgopyat's method, used for gaps by Naud (surfaces) and Stoyanov (also in higher dimensions); A. Backus, J. Leng and Z. Tao, arXiv:2302.11708v3, use it for a fractal uncertainty principle in every dimension and obtain the gap from it; S. Baker, O. Khalil and T. Sahlsten, arXiv:2407.16699v3, use L²-flattening; both texts assume that Γ is Zariski dense; Qian Peng and Peiwei Wu (doi:10.5281/zenodo.25736469, version 1.0.1) prove an essential gap for every non-elementary convex cocompact hyperbolic manifold of dimension ≥ 3 with a bound that depends on further constants of the limit set, and show that no gain is common to all groups of a given dimension. The distributions on the limit set are taken from C. Hadfield, arXiv:1708.01200v1.

**8.5 Checks.** *Literature:* the searches of 30 December 2026 that are described in [D3, 9.5] and [O, 8.5] covered every dimension d ≥ 3; except for our own notes, no result on an essential gap with an improvement that depends only on δ and d was found for d ≥ 3. No new search was made for this text. *Numerical tests:* the program `checks/gap-above-obstruction/check_above.py` tests in floating-point arithmetic, for d=5,7,8,10 and random data, the formulas (1.1), (1.2), the dimension in Lemma 1.1(d), the dimension of the algebra in Lemma 1.2(a), the example that shows that d ≤ 3p+1 is necessary in Lemma 1.4, and the identity before (3.9); and it tests 40 of the relations between the constants that are used against the order (3.2). This is a protection against misprints and no part of the proofs. *Reading:* after the text was complete, all sections were read again line by line with the purpose of finding an error; the order of the constants (3.2) was checked against every inequality that uses it.
