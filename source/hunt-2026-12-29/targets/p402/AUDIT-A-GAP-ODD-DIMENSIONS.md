*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-ODD-DIMENSIONS.md` (Sections 0, 1, 2 and 8). [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, all in this folder. The findings F1 to F9 are carried out in the published version. When the report was written, the audit of [C] was not finished; it is finished now (`AUDIT-A-SPHERES-OF-HALF-DIMENSION.md`, `AUDIT-B-SPHERES-OF-HALF-DIMENSION.md`). sha256 of the original report: 06c9002ddf8ca1d42316e0ebb453af9aa61bf2bb54dd49cbd0d721865cd5a8db.*

# Audit A of `NOTE-GAP-ODD-DIMENSIONS.md`: Sections 0, 1, 2, 8 and the claims of novelty

30 December 2026. Written by an AI agent. Object: the first version of `NOTE-GAP-ODD-DIMENSIONS.md` ("the object"), 75226 bytes, sha256 be6b1d7b71b4bdc379ae359dbe9c024ff307e1cbfa0293d45588bc95b0519d21 (checked). OBSTRUCTION is `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`. [C] and OBSTRUCTION were read in their first versions, [D3], [E], [U], ALLDIM and P402 in the published ones. Line numbers refer to the object. I did not look for reports of AI agents that assisted the author.

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.** I found no gap. All lemmas and propositions of Sections 1 and 2 are correct as they are used. The fixes concern one description that is stronger than its source (0.1, 8.2), the references in the proof of Corollary 1, omitted conventions in (2.1) and Proposition 8, and one wrong attribution in 8.4.

| Item | Verdict |
|---|---|
| (0.1) | VALID |
| Theorem W: statement, and "in particular i(Γ) ≥ ε" (for the proof, Sections 3–7, see `AUDIT-B-GAP-ODD-DIMENSIONS.md` and `AUDIT-C-GAP-ODD-DIMENSIONS.md`) | VALID |
| Corollary 1, given Theorem W | VALID WITH MINOR FIXES (F2) |
| Sentence after Corollary 1 | VALID WITH MINOR FIXES (F3) |
| Corollary 2 | VALID |
| Corollary 3, with 7.2 and the remark after it, given Proposition 11 | VALID |
| Section 0.1 | VALID WITH MINOR FIXES (F1) |
| Section 1.1 with (1.1) | VALID |
| Lemma 1, Lemma 2, Lemma 3, Lemma 4 | VALID (each) |
| (2.1) | VALID WITH MINOR FIXES (F4) |
| Lemma 5, Proposition 6, Proposition 7 | VALID (each) |
| Proposition 8 | VALID WITH MINOR FIXES (F5; wording only) |
| Proposition 9 | VALID |
| Section 8 | VALID WITH MINOR FIXES (F1, F3, F6, F7, F8, F9) |
| [C, Lemma 1], [C, Proposition 3], [C, Proposition 4] (own check) | VALID (each) |

## 2. Findings

No theorem depends on any of them. F1 is the only one that changes the meaning of a sentence about mathematics.

**F1. 0.1 (line 37, last two sentences) and 8.2 (line 510, last sentence): the obstruction is described too strongly.** The text says that the method "fails for d ≥ 5 and a dense set of exponents δ<⌊(d−2)/3⌋" and that for d=5 it "is used here in its whole range". OBSTRUCTION proves less. Its first paragraph says that arguments which bound the contribution of each class of words separately cannot give a gap that depends only on δ "unless one proves a new kind of estimate: uniform cancellation in *short* sums over Fuchsian groups", and: "It is not a counterexample". 4.1 says "*We do not know such an estimate*" and "This is an explanation, not a proof that such an estimate is impossible". 4.3 leaves another way open, "cancellation between different classes of words". Also, "whole range" is true only in terms of δ_Γ alone: Theorem W covers many groups with d=5 and δ_Γ ≤ 1, namely those with α_1(Γ) ≥ α₀. *Seriousness: minor.* Corrected text for 0.1:

> The method of [D3] and of this text cannot give everything. By `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`, for d ≥ 5 and a dense set of exponents δ<⌊(d−2)/3⌋ there are groups with *three* mutually linked spheres for which one would need an additional estimate, namely uniform cancellation in short sums over groups that act on these spheres, or cancellation between different classes of words. We do not know such an estimate. This is not a counterexample to a uniform gap. For d=5 these exponents are dense in (0,1). So for d=5 Corollary 1, which covers all δ_Γ>1, goes as far as the method without such an estimate can go in terms of δ_Γ alone, except for the end point δ_Γ=1.

For 8.2: "By `NOTE-OBSTRUCTION-DIMENSION-FIVE.md` this is not only a defect of these estimates: for d ≥ 5 and a dense set of exponents δ<⌊(d−2)/3⌋ the approach needs an additional estimate that we do not have."

**F2. Proof of Corollary 1 (line 25): an omitted reduction for d=2, and a detour for d=1.** P402, Theorem 6, is stated for δ₀ ∈ (0,1) and Γ ⊂ PSL₂(C). So for η=1, and for groups with orientation reversing elements, one first has to take δ₀=min(η,½) and to pass to the subgroup Γ⁺ of orientation preserving elements. The text does not say this; [C] (end of the proof of Theorem C) and [E] (proof of Corollary 1) do. The step is harmless: Γ⁺ has the same limit set and δ, and poles for Γ are poles for Γ⁺, so i(Γ) ≥ i(Γ⁺). For d=1 the reference to [C, Theorem C] is correct, but it is a detour through a text that is still being audited: the end of that proof refers to [E, proof of Corollary 1], and this to Bourgain–Dyatlov, arXiv:1704.02909v2, Remark 3 after Theorem 2 (the gain can be chosen increasing in δ; see also Remark 3 after Theorem 1). *Seriousness: cosmetic; the statement is true.* The shortest correction is to quote [E, Corollary 2(a)], which has exactly the required hypotheses for d=1, d=2 and all even d ≥ 4:

> The other cases are known: for d=1, d=2 and even d ≥ 4 we have t_d=⌊(d−1)/2⌋, and the statement is [E, Corollary 2(a)] (due to Bourgain–Dyatlov, arXiv:1704.02909v2, Theorems 1 and 2 with the remarks after them, for d=1, and to P402, Theorem 6, for d=2); for d=3 it is [D3, Theorem V] with δ₀=η.

**F3. Sentence after Corollary 1 (line 27) and last sentence of 8.1 (line 508): they depend on [C, Theorem C].** For even d ≥ 4 both sentences use [C, Theorem C]. Both sentences say so, but 8.3, "What the proof depends on", names only Lemma 1 and Propositions 3 and 4 of [C], and the audit of [C] is not finished. *Seriousness: cosmetic.* Add to 8.3(d): "The sentence after Corollary 1 and the last sentence of 8.1 use, for even d ≥ 4, also [C, Theorem C], which is being audited."

**F4. (2.1) (lines 93–95): hypotheses of [C, Proposition 4] are omitted.** *Seriousness: cosmetic; they hold at every place of use.* Corrected text:

> … the following holds for ϱ ≤ ϱ₀(C₀). Let g₁,…,g_{k₁} ∈ CO(d) be independent random matrices with C₀^{-1} ≤ ‖g_j‖ ≤ C₀ and P(|‖g_j‖−t| ≤ ρ) ≤ ϱ^{-ε₅}ρ^κ for t ∈ R, ρ ∈ [ϱ,1], and let ν₀ be a probability measure on B(0,C₀) with ν₀(E^{(ρ)}) ≤ ϱ^{-ε₅}ρ^η for all affine (l−1)-planes E and ρ ∈ [ϱ,1]. …

**F5. Proposition 8 (lines 122–133) and Lemma 5: the list of replacements is incomplete.** (i) In the definition of π the convention sup∅=0 of [D3] is missing. (ii) In the constants of [D3, Proposition 12] the words "for p=1,2" must become "for l=p₁ and l=p₂": k₁ is the larger and ε₅^{(1)} the smaller of the constants of (2.1)(a) with ε=a₀. (iii) The replacement of "affine line" is listed for ν only, which is right. But Step 2 of [D3] says in words "here (3.9) is the condition on affine lines"; for P this becomes "on affine (p₂−1)-planes". (iv) In Lemma 5(i) "the same proof" means N>d instead of N>3, and CR^d instead of CR³ in [D3, (3.1)]; [C, (4.1)], which is quoted there too, is already stated for every d. (v) In the proof of Lemma 5(ii) the letter φ denotes both the mollifier and the rest of the phase. (vi) In Lemma 5 C depends on C₀, and in Proposition 7 "M large" means M ≥ M₀(C₀,ℓ,ω,ε̂,κ), as in [D3]. *Seriousness: cosmetic.*

**F6. Header (line 7), 8.3(a), 8.4: ingredients that are named only indirectly.** The proof of [E, Proposition 1], on which (2.1) rests, uses [U, Proposition 3.1] (= [E, (T6)]) and Lemma 30 of W. He, arXiv:1611.09639v2 ([E, (T7)]). The object names neither of them ([D3, 1.1] names the first one). *Seriousness: optional.* Add both to 8.3(a), and He's paper to the last sentence of 8.4.

**F7. 8.1 (line 502).** The condition δ_Γ ≤ d/2, under which i(Γ) is defined, should be repeated before the list. *Seriousness: cosmetic.*

**F8. 8.4 (line 514): wrong attribution.** The text says that Dolgopyat's method was used for gaps in higher dimensions by Backus–Leng–Tao "and S. Baker, O. Khalil and T. Sahlsten, arXiv:2407.16699v3". The latter write, just before their Corollary 1.22, that their Theorem 1.9 "relies on the L²-flattening theorem and non-concentration estimates for PS measures while avoiding Dolgopyat's method". [D3, 9.4(b)] is correct. *Seriousness: minor; no mathematics is concerned.* Corrected text:

> … used for gaps by Naud, Stoyanov, and in higher dimensions by A. Backus, J. Leng and Z. Tao, arXiv:2302.11708v3. S. Baker, O. Khalil and T. Sahlsten, arXiv:2407.16699v3, avoid this method and use L²-flattening. The gains in the last two papers depend on further constants of the group; the latter ask for the removal of such a dependence (Remarks 1.10(2) and 1.23).

**F9. 8.4 (line 514): a related statement could be named.** The nearest known result about the gap in terms of non-concentration, Baker–Khalil–Sahlsten, Corollary 1.22 (the improvement depends on the constants (C,α) of non-concentration near affine hyperplanes), is credited in 8.4 (F8 apart) and [D3, 9.4(b)]. For mixing there is a statement whose wording is still closer to Theorem W: O. Khalil, arXiv:2305.00527v3, Theorem 1.2 with Remark 1.3. ALLDIM, §11, names it, the object and [D3] do not. It does not anticipate Theorem W: it concerns exponential mixing, and its parameters (Definition 11.1, Corollary 12.3) contain constants of Γ and refer to all proper subspaces of the horospherical group, whereas Theorem W uses only an *exponent*, and only for spheres of dimension (d−3)/2. *Seriousness: optional; credit only.* Possible addition:

> For exponential mixing of the geodesic flow O. Khalil, arXiv:2305.00527v3, Theorem 1.2 and Remark 1.3, obtains a strip whose width depends only on non-concentration parameters of the Patterson–Sullivan measures near proper generalised sub-spheres; these parameters contain constants of the group.

## 3. Section 0

*Definitions.* With s=d/2−iλ, the half-plane Re s>δ−e+ε₁ is {Im λ>−(d/2−δ+e)+ε₁}; so i(Γ) is the number of [U] and [E]. The value e=0 is admissible, because for δ ≤ d/2 there are no poles with Re s>δ. e(Γ) ≤ i(Γ) is Dyatlov–Zahl, Theorem 3 ([U, (Q8)]).

*(0.1).* α_0=δ by Ahlfors regularity. Every round j-sphere lies in a round (j+1)-sphere. A w-neighbourhood of a j-sphere is covered by Cw^{-j} balls of radius 2w, which gives α_j ≥ δ−j.

*Theorem W ⇒ i(Γ) ≥ ε.* The poles with Re s ≥ δ−ε and |Im s|<T₀ lie in a compact set, since Re s ≤ δ; so they are finitely many. This includes δ=d/2. I also checked in 3.1 and 7.1 that ε is chosen from d and β=α₀/9 only, and that no constant is used before it is chosen.

*End points.* δ=d/2 is included everywhere. δ=t_d is excluded in Corollary 1 by η>0, and the text says so.

*Quoted theorems, with their hypotheses.*
- [D3, Theorem V]: δ₀ ∈ (0,3/2], torsion-free, orientation reversing elements allowed. Used with δ₀=η.
- [E, Theorem E]: even d ≥ 4, δ_Γ ≥ d/2−1+η, normalised, torsion allowed. Used with e ≤ i. Since δ ≤ d/2<d, Γ can be normalised.
- P402, Theorem 6, and Bourgain–Dyatlov: see F2.
- ALLDIM, Theorem D(b): for *every* 0<δ ≤ ⌊(d−1)/2⌋ and every η′>0 there is a normalised Γ with δ_Γ *exactly* δ and e(Γ) ≤ η′. So it applies to the whole range (d−3)/2<δ ≤ (d−1)/2 of Corollary 2, end point included. By Selberg's lemma one passes to a torsion-free subgroup of finite index; limit set, δ and e do not change.

*Corollary 2.* The second half is Corollary 1 with η=min(1,δ−(d−3)/2), as t_d=(d−3)/2 for odd d ≥ 3. Correct.

*Corollary 3 and 7.2.* For even q, ⌊(q−1)/2⌋=⌊q/2⌋−1, so only odd q needs a proof. The case q=3 is [D3, Corollary 2]. For q=2p+1 ≥ 5 we get p−1<δ ≤ p<q/2, so Proposition 11 applies in dimension q to the group Γ_S that Γ induces on H^{q+1}. The restriction Γ→Γ_S is injective, because an element that is trivial on H^{q+1} has fixed points in H^{D+1} and Γ is torsion-free; so Γ_S is torsion-free, too. The remark after 7.2 is correct, also when Λ_Γ is a whole round sphere S^{q′}; then e(Γ) ≥ q′/2 by [U, Corollary 2(i)].

*8.1.* δ ≤ ⌊p_n/2⌋−1 gives p_n ≥ 2⌈δ⌉+2, as stated. The last sentence is correct, given F3.

*0.1.* The statement on [C, Proposition S] is correct: there m=(d−1)/2 and α_{m−1}(Γ) ≥ δ−m+1>0, but e(Γ) can be arbitrarily small.

## 4. Formula (1.1) and the parts of [C]

**[C, Lemma 1].** *Case 1:* if the functional 𝔅(·,𝐯(x₀)) has norm ≤ w^{1/4} on S for one x₀ of the set, the set lies in a ball of radius Cw^{1/8} (this also covers dim S=1). *Case 2:* the quadratic equation has a root t with |t| ≤ Cw^{3/4}, which gives an isotropic vector of S near 𝐯(x₀). The isotropic lines of S form a round sphere of dimension dim S−2, or one point if 𝔅 is degenerate on S; so the set lies within Cw^{3/4} of a round j-sphere. The exponent α/8 holds for every α<α_j(Γ). With j=p−1 and α=8α₀/9 this is (1.1) for *all* S with dim S ≤ p+1 and β=α₀/9. Moreover β<α₀ ≤ α_{p−1}(Γ) ≤ δ.

*Circles.* They belong to dim S=3 ≤ p+1 for p ≥ 2. For p=2 a circle is a (p−1)-sphere, and (1.1) is used for it with dim S=3=p+1, for example for L_G in Step 1(a) of Proposition 13. This is correct.

**[C, Proposition 3]** (derived twice). The chain (2.2), (2.5), (2.6), (2.4) is correct. L(2a+2a₂)=5/32<1, so d+3 vectors in R^{d+2} would be linearly independent. The value κ₁=a₂β2^{-d-3}, a₂=1/(64(d+3)) in 3.1 agrees with it. It needs only β ≤ δ. **[C, Proposition 4].** The three changes in the proof of [E, Proposition 1] are correct; for l=d only part (a) is claimed and used.

## 5. Section 1

**1.1.** The bold claim is true. I re-read [D3, 1.2] and [D3, Lemmas 2 and 5]: the formulas (1.1)–(1.7) and both proofs do not use d; only the signature of 𝔅 becomes (1,d+1). [D3, Lemma 1] (three points and a circle) is not used in the object; (1.1) replaces it.

**Lemma 1.** 𝐯(q), D_qu and D_qz₀+𝐨 are independent, so dim S=l+2 always. The identity |z|²𝐯(x)=|z|²𝐯(q)+D_qz+𝐨 is exact. C does not even depend on c₁.

**Lemma 2.** (a) follows from [D3, (1.7)(ii)] with dim S₁=p+1. (b) With N=⌊2/h⌋+1 ≤ 3/h sets, Nh−½N²h²/16 ≥ 2−9/32>1.

**dir(L,x)** is well defined exactly when 𝔅(𝐯(x),·) does not vanish on L; every subspace of F(x,R^d) that contains 𝐯(x) has the form F(x,U).

**Lemma 3.** All five parts are correct. (a) follows from the exact formulas [D3, (1.6)(i),(ii)]. In (b) the lower bound c₁ for *both* functionals is necessary and is stated. In (c) and (d) the bound for the functional comes from the second point, by the remark in italics at the beginning of the proof. In (d) the last coordinate controls t, and then the first d coordinates give the claim. In (e) 𝔅(𝐯(y),𝐯(x)) ≥ c₁² keeps the bases well conditioned. The constants depend on B₀, c₁ and d; this is allowed.

**Lemma 4.** (1.2) is exact, so d(N,R_eN)=2ab.
- *(ii)* min(a,b) ≤ (g+ϵ)/√2; the claim is even a little weaker.
- *(i)* gu₂, gv₂, gv₁, gu₁ are within ϵ of Re₂, Rf₁, Re₁, Rf₂. With 2ae=e₁−f₁ or 2be=e₂−f₂ one gets dist(e,G) ≤ 2ϵ/g.
- *Multiplicity:* any choice of singular vectors for the largest singular value works, because the proof never uses that they are unique. If the multiplicity is ≥ 2, then g ≤ ϵ, since the matrices in (1.2) have rank ≤ 1, and (i) is trivial.
- *g=1, l=1, l=d−1* need no change. If σv₁−σ′v₂=0 the "line" is {0}; this is allowed ("dimension ≤ 1") and consistent.
- *Dependence:* the four spaces depend on (N,N₂) only, not on e or ϵ. In Proposition 13 the pairs (N,N₂) run through a finite set, so there is no question of measurability.

## 6. Section 2

**(2.1)** agrees with [C, Proposition 4] (F4). (2.3) is inherited by gξ−g′ξ′ as stated.

**Lemma 5.** (i) is correct with N>d. (ii) is correct for all p₁,p₂ ≥ 1: the singular value decomposition isolates one pair (s,t) with phase Mσst; the other coordinates of V and W cost only a constant; the normal variables have volumes w^{d−p₁} and w^{d−p₂}. Here p₁+p₂=d is used only to write the exponent of w as d/2.

**Proposition 6.** Q(ν_j)Q(P_{j′}) ≤ ϱ^{d+ε/16}; |I| ≤ Cϱ^{ε/32−ε/80}=Cϱ^{3ε/160}; the opposite event has probability ≤ Cϱ^{κε/(80d)}. This is the first place where p₁+p₂=d is essential.

**Proposition 7.** The exponent is 1/2−a₀(d+2)/2=1/2−ε̂/8, and 8ω ≤ 2κε̂/64<3κε̂/64. "Because dim V+dim W=d is all that is used" is right for the *dimensions*: it is needed for dim G^⊥=d−p₂=dim V. Besides this the proof uses that the matrices are conformal, (2.2), and the bounds for Q(ν), Q(P). η is not used.

**Proposition 8.** I went through the proof of [D3, Proposition 12] line by line for general p₁,p₂ and checked every exponent. The critical point is the set ∗: α is a maximal singular vector of P_{V′^⊥} on x^TV; since x is conformal and α ∈ x^TV, the vector xα lies in V. So the bad ξ lie near an affine (p₁−1)-plane, which is exactly the object for which (2.3) is assumed. Correct.

**Proposition 9.** 3p/8−1/8 ≥ 1/4 for p ≥ 1. Both derivations are correct: l=p is allowed in [C, Proposition 4(a)], and the embedding X⊕‖X‖ ∈ CO(p+1) works.

**All places in [D3, §3] where 3, the dimension or p ∈ {1,2} is used:**

| Place in [D3] | What is used | In the object |
|---|---|---|
| (3.1) | cubes in R³, factor R³ | R^d; not listed, but [E, (2.1)] is stated for every d |
| Proposition 7 | p ∈ {1,2}, W ⊂ R³ | (2.1), 1 ≤ l ≤ d |
| (3.4), and (3.9) in Step 2 | points for ν, lines for P | (2.3); for Step 2 see F5(iii) |
| Lemma 9(i) | ϱ^{-3}, ρ₀^{-3}, N>3 | d, N>d; [C, (4.1)] is stated for every d |
| Lemma 9(ii) | dim V=1, dim W=2, volumes w², w | Lemma 5(ii), listed |
| Lemma 9(iii), Proposition 13 | one line in R³ | Proposition 9 |
| Proposition 10 | κε/400, ρ₀=ϱ^{ε/100}, 3+ε/16, p=1,2 | Proposition 6, listed |
| Proposition 11 | a₀=ε̂/20, 1/2−5a₀/2, dim G^⊥=1=dim V | Proposition 7, listed |
| Proposition 12 | a₀; "for p=1,2"; Gr(p,3); sup∅=0 | Proposition 8; "for p=1,2" and sup∅ not listed (F5) |

Lemma 8 and (3.5) of [D3] hold in every dimension without change.

**Interface.** I checked that the later uses satisfy the hypotheses: Lemma 1 in Lemma 12, 5.2, 5.3, 6.5; Lemma 2 in (4.2) and Step 2 of Proposition 13; Lemma 3 in (4.4), (4.7), Step 3, 5.3 and Section 6; Lemma 4 for (4.8), with N and N₂ independent of x_i; Proposition 8 in 5.2 with (p₁,p₂)=(p+1,p), η=ω₁/2, κ=κ₁, ω ≤ κ₁ε̂/256; Proposition 9 in 6.5 with η=β/3.

## 7. Second derivation of the critical step (Proposition 8)

**Claim (dichotomy).** There are k ∈ N and ε₅,τ ∈ (0,1), depending only on d,η,κ,ε̂,ω, such that for M ≥ M₀(C₀) one of the following holds: (A) 𝒥(ν₀;X₁,…,X_k;P₀) ≤ M^{-τ}; (B) P(‖P_VX₁⋯X_kP_W‖ ≤ ϱ^{1−ε̂}) ≥ M^{-4ω} for some V ∈ 𝒱(ν₀), W ∈ 𝒲(P₀).

It implies Proposition 8 with ε₆=τ and *every* β′ ∈ (0,1): in case (B) (M^{4ω}π)^{β′} ≥ 1 ≥ 𝒥.

*Constants, in this order.* a₀=ε̂/(4(d+2)). Let k₁ be the largest and ε₅^{(1)} the smallest constant of (2.1)(a) for l ∈ {p₁,p₂}, ε=a₀. Put a=a₀/(k₁+3), w_j=ϱ^{1−(j+1)a}, ϑ_j=ϱ^{1−(j+1/2)a}, ε″=min(ε₅^{(1)}/4, ω/(8(k₁+1))), ε₂=min(ε″,aη)/8; k₂,ε₅^{(2)},ε₆^{(2)} from Proposition 6 for ε₂; ε₈=min(ω,a,ε₅^{(1)}/4,ε₅^{(2)}/4,aη/8); k₃,ε₅^{(3)},ε₆^{(3)} from Proposition 6 for ε₈/2; ε₇=min(ε₅^{(3)},ε₈)/4; ε₅=¼min(ε₅^{(1)},ε₅^{(2)},ε₅^{(3)},κε̂/16,aη/2); k=2k₁+max(k₂,k₃)+2. Last, τ>0 with τ<min(ε₇,ε₆^{(3)}) and 5·9^{k₁}τ<min(ω,ε″/2,ε₆^{(2)}).

*Suppose that (A) is false.*

*Step 0.* Choose disjoint sets D_i ⊂ (ξ_i+V_i)^{(ϱ^{1−a/2})} with ν₀(D_i) ≥ ϱ^{ε₈}, dim V_i=p₁, and D′\_{i′} for P₀ with dim W_{i′}=p₂, as long as possible. By Proposition 6 the rests contribute ≤ 2M^{-ε₇}+2M^{-ε₆^{(3)}} ≤ ½M^{-τ}. The remaining sum has weights ν₀(D_i)P₀(D′\_{i′}) of total mass ≤ 1. So *one* pair of normalised restrictions satisfies 𝒥(ν_i;…;P_{i′}) ≥ ½M^{-τ}. By [D3, Lemma 8(ii)], used twice, 𝒥(ν⁰;…;P⁰) ≥ M^{-4τ}/16 ≥ M^{-5τ} for ν⁰=ν_i∗ν̌_i, P⁰=P_{i′}∗P̌_{i′}. These live in V_i^{(w₀)}, W_{i′}^{(w₀)} and satisfy (2.3) with CM^{ε₈+ε₅}. As ε₈ ≤ ω and a/2<ε̂, V_i ∈ 𝒱(ν₀) and W_{i′} ∈ 𝒲(P₀).

*Step 1: descent on the left.* Let h₀=5τ, h_{j+1}=3h_j. Suppose that (V^j,ν^j) is given with supp ν^j ⊂ (V^j)^{(w_j)}, the bound of (2.3) with CM^{ε₈+ε₅}, 𝒥(ν^j;X_{j+1},…,X_k;P⁰) ≥ M^{-h_j}, and Q(ν^j)>ϱ^{p₁−a₀}. Form disjoint classes 𝖼 of values x of X_{j+1} with P(𝖼) ≥ ϱ^{ε″} and d(x^TV^j,V_𝖼) ≤ ϑ_{j+1}, as long as possible; ∗ is the rest.
- *The part of ∗ is ≤ ϱ^{ε″/2}+M^{-ε₆^{(2)}}.* If P(∗)>ϱ^{ε″/2}, let ν^♭ be the law of X^Tξ given X ∈ ∗, and E₀=ξ₀+V′ an affine p₁-plane. The event d(X^TV^j,V′) ≤ ϑ_{j+1} has conditional probability ≤ ϱ^{ε″/2}. For every other x let α ∈ x^TV^j be a unit vector with |P_{V′^⊥}α| maximal, so >ϑ_{j+1}; it is a singular vector, so |P_{V′^⊥}w| ≥ ϑ_{j+1}|⟨w,α⟩| on x^TV^j. If ξ,ξ₁ ∈ (V^j)^{(w_j)} have x^Tξ,x^Tξ₁ ∈ E₀^{(w_j)}, their projections v,v₁ to V^j satisfy |⟨v−v₁,xα⟩| ≤ Cw_j/ϑ_{j+1}=Cϱ^{a/2}, and xα ∈ V^j, |xα|=‖x‖, because x is conformal. So ξ is near an affine (p₁−1)-plane, and the mass is ≤ CM^{ε₈+ε₅}ϱ^{aη/2} ≤ Cϱ^{aη/4}. Hence ν^♭(E₀^{(ϱ^{1−ε₂})})<ϱ^{ε₂}, and Proposition 6 applies with at least k₂ matrices left.
- *One class is good.* Since h_j<min(ε″/2,ε₆^{(2)}), the part of ∗ is ≤ ½M^{-h_j}. As ΣP(𝖼) ≤ 1, for one class 𝖼_{j+1} the form with X_{j+1} conditioned to it is ≥ ½M^{-h_j}. By [D3, Lemma 8(i)] the law ν^{j+1} of X^Tξ−X′^Tξ′ (X,X′ conditioned to this class, ξ,ξ′∼ν^j) satisfies 𝒥(ν^{j+1};X_{j+2},…;P⁰) ≥ ¼M^{-2h_j} ≥ M^{-h_{j+1}}. With V^{j+1}=V_𝖼 the support lies in (V^{j+1})^{(w_{j+1})}, and (2.3) is inherited.

By (2.1)(a) with l=p₁ there is a first j* ≤ k₁ with Q(ν^{j*}) ≤ ϱ^{p₁−a₀}. There we stop.

*Step 2: descent on the right.* The same for P⁰ with p₂, X_k,X_{k−1},… and the second alternative of Proposition 6, with ν^{j\*} on the left. The exponents start at 5·3^{k₁}τ and stay ≤ 5·9^{k₁}τ. We get classes for X_k,…,X_{k−j′\*+1}, j′\* ≤ k₁, a space W\* ∈ Gr(p₂,d) and P\* with Q(P\*) ≤ ϱ^{p₂−a₀} and 𝒥(ν^{j\*};X_{j\*+1},…,X_{k−j′\*};P\*) ≥ M^{-5·9^{k₁}τ}>M^{-ω}.

*Step 3.* Let V\*=V^{j\*}. The first alternative of Proposition 7 is false. So P(‖P_{V\*}X_{j\*+1}⋯X_{k−j′\*}P_{W\*}‖ ≤ ϱ^{1−3ε̂/4}) ≥ ½M^{-2ω}. The events that the outer matrices lie in the chosen classes are independent of this and have joint probability ≥ ϱ^{2k₁ε″} ≥ M^{-ω/4}. On the intersection X_{j\*}^T⋯X₁^T maps unit vectors of V_i to within Cϑ_{k₁} of V\*, and X_{k−j′\*+1}⋯X_k maps unit vectors of W_{i′} to within Cϑ_{k₁} of W\*. Hence ‖P_{V_i}X₁⋯X_kP_{W_{i′}}‖ ≤ Cϱ^{1−3ε̂/4}+Cϑ_{k₁} ≤ ϱ^{1−ε̂}, because ϑ_{k₁} ≤ ϱ^{1−a₀}. The probability is ≥ ½M^{-2ω−ω/4} ≥ M^{-4ω}. This is (B). ∎

*Comparison.* The text sums over all leaves of two trees and uses Hölder's inequality; here only one branch on each side is followed, and the losses are paid by a small τ. The ingredients (2.1), Propositions 6 and 7 and the argument for ∗ are the same, and I checked them separately. The dimensions enter only through l ∈ {p₁,p₂}, p₁+p₂=d, and "xα ∈ V".

## 8. Numerical tests and attempts to break the statements

The programs and their outputs are in `checks/gap-odd-dimensions-audit-a`. This is evidence, not proof; no conclusion above rests on it.
- *Inversion formulas* (60 digits; d=2,…,7 and 9): derivative, composition, γ̃, 𝔅, all of [D3, (1.6)], Lemma 1 with w=0, Lemma 3(a), the identity in Lemma 3(d), (4.8), (4.9), [C, (2.5)]. Errors ≤ 1.1·10^{-57}; for the finite-difference test of the derivative 9·10^{-37}.
- *Lemma 4* (d=2,…,9, all 1 ≤ l<d, 54000 random configurations and hill climbing): largest dist(e,G)·g/ϵ was 1.0000 (claim: ≤ 2); largest min(|P_Ne|,|P_{N^⊥}e|)/(g+ϵ) was 0.70711 (claim: ≤ 1). For multiplicity ≥ 2 the smallest ϵ/g was 1.0000, as predicted.
- *Lemmas 1, 2(a), 3(b)–(e)* (d=3,5,7,9; perturbations 10^{-1} to 10^{-5}): all quotients stay bounded (largest: 25.6, in 3(d) for d=3).
- *Lemma 5(ii)* (3000 point masses, also arithmetic progressions; d=2,…,5; ϱ from 0.05 to 0.002): |I|/bound ≤ 5.3 and not increasing as ϱ→0. *[C, Lemma 1], Case 2:* |x₁−x₀| ≤ 1.2w^{3/4}.

*Consistency.* (1) If ν is spread on V, P on W, and all X_j are scalars times fixed rotations with X₁⋯X_kW ⊥ V, then 𝒥=1; here π=1, in agreement with Proposition 8. (2) The groups of Peng and Wu along which every gain degenerates have δ→0, so α_{p−1}→0; no contradiction to Theorem W. The bound i(Γ) ≤ (d+1)δ behind their example (Guillarmou–Naud, as quoted by them) is respected by ε ≤ 1/(6N₀) in 7.1. (3) For the groups Γ^{(D)} of OBSTRUCTION in d=5, α_1 ≤ δ_Γ−δ₁→0; no contradiction. (4) If Λ_Γ lies in a round sphere of dimension q′ ≤ 2p, then ⌊(q′−1)/2⌋ ≤ p−1, and the hypothesis of Theorem W implies that of [C, Theorem C] in dimension q′; so the two results agree there.

## 9. Literature and novelty

*Search of 30 December 2026.* arXiv listings (convex cocompact, resonances, essential spectral gap, fractal uncertainty, Patterson–Sullivan, Kleinian, Selberg zeta, exponential mixing, limit set, critical exponent, sum-product), Hexagon, OpenAlex, Crossref and two web searches. On Zenodo I made about 25 phrase searches (convex cocompact, essential spectral gap, fractal uncertainty principle, Patterson–Sullivan, Kleinian, limit set, resonances, Dolgopyat, sum-product and others). Version 1.0.1 is the latest version of the record of Peng and Wu.

*Result.* Apart from the author's own notes I found no essential gap for d ≥ 3 whose improvement depends only on δ and d. The sentences on novelty in 0, 8.4 and 8.5 are supported, with their "as far as we know". Baker, Khalil and Sahlsten write (v3, before Corollary 1.22) that the question of an improvement independent of the doubling constant "à la Bourgain and Dyatlov remains open in higher dimensions". Their Corollary 1.22 removes the doubling constant, but not the constants (C,α); by their Remark 1.23 "a full generalization requires the removal of the dependence on the constant C". Nearest in form to Theorem W are results in which the size of a gap or strip depends only on non-concentration parameters near hyperplanes or sub-spheres, constants included (Baker–Khalil–Sahlsten; Khalil, F9).

*Read at the place of citation.* Bourgain–Dyatlov, arXiv:1704.02909v2 (F2). Backus–Leng–Tao, arXiv:2302.11708v3, Theorem 1.6: the gain depends on δ, the regularity and the nonorthogonality constants. Baker–Khalil–Sahlsten, arXiv:2407.16699v3: Remarks 1.10(2) and 1.23 are cited correctly (F8 apart). Khalil, arXiv:2305.00527v3 (F9), and arXiv:2404.09424v2, Theorem 1.1 with Remark 1.2 and the text after it. Peng–Wu, doi:10.5281/zenodo.25736469, version 1.0.1: the description in 8.4 is correct. He–de Saxcé, arXiv:1806.06375v3: Theorem 2.3 is the sum-product theorem that is meant.

*Nearest new papers, all on other subjects (abstracts read; of the last one also the introduction):* arXiv:2610.17276v1, 2609.30261v2, 2607.18010v1, Hexagon 2612.10012v1, doi:10.5281/zenodo.25705508 (version 1.1.0) and 10.5281/zenodo.25716828 (version 1.0.0) (surfaces); arXiv:2609.28853v1 (complex hyperbolic manifolds); arXiv:2601.19663v1 (quasi-Fuchsian groups, d=2); P. Wu and Q. Peng, doi:10.5281/zenodo.25676373, version 1.0.0, 27 December 2026 (entropy of quantum limits on closed hyperbolic 3-manifolds). The last paper has an idea in common with [D3] and Section 6: if there is no cancellation, both sets concentrate near a common circle, and then one uses the oscillation along this circle. The problem is a different one (closed manifolds, d=2), so no claim of novelty is touched; a mention in 8.4 is optional.

*Is anything claimed that is not proved?* Only F1. The credits are fair after F6, F8 and F9.

## 10. Limits of this audit

I read Sections 3–7 completely, but I audited there only the constants of 3.1, the use of my part, and 7.2. [D3], [E], [U], ALLDIM and P402 were used as given, except [D3, §1 and §3], which I re-derived because the object changes them. I did not read the papers of Naud, Stoyanov and Guillarmou–Naud.
