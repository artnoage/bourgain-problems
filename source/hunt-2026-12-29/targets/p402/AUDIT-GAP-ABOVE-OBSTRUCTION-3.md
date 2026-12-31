*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-ABOVE-OBSTRUCTION.md` (Sections 5 to 7). [X] is `NOTE-GAP-EVEN-DIMENSIONS.md`, [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, OBS is `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`, all in this folder. The remarks R1, R3, R4, R6, R7 and R8 are taken into account in the published version, and R2 by a remark in the proof of Lemma 1.5(h); R5 is right, too, but the case distinction was not changed. sha256 of the original report: ee4abb351e52df78ec1b11325e5f51cdb0902dfdb224f4f69c729a4333260d74.*

# Hostile audit, part 3: Sections 5, 6 and 7 of `NOTE-GAP-ABOVE-OBSTRUCTION.md`

Object: the first version of `NOTE-GAP-ABOVE-OBSTRUCTION.md`, 92815 bytes, sha256 `575feda0ab36625064515e9496c682cafa78bff44b2be4161305f17a3e15c6e8` (checked), with
three corrections of the author (none in my part). "l. n" is line n of this first version, and line n+6 of the published version. I read the whole text once and Sections 5 to 7 three times,
twice of them line by line with all errors.

## 0. Verdict

| Item | Place | Verdict |
|---|---|---|
| Reduction and (5.1) | l. 344–348 | VALID |
| Lemma 5.2 | l. 352–362 | VALID |
| Lemma 5.3 | l. 364–372 | VALID |
| Section 5, Step 1 with (5.3) | l. 374–386 | VALID |
| Section 5, Step 2 | l. 388–394 | VALID |
| Section 5, Step 3 | l. 396–400 | VALID |
| **Proposition 5.1** | l. 342 | **VALID** |
| (6.1), exactly one of the states A, B | l. 406–408 | VALID |
| (6.2) | l. 410 | VALID |
| (6.3), a state B is never followed by a state A | l. 412–416 | VALID |
| 6.2, (6.4) | l. 418–422 | VALID |
| **Claim 1**, first case (6.3) | l. 424 | **VALID** |
| **Claim 1**, second case (6.4) with (Z1)–(Z3), (6.5), (6.6), and its mirror image | l. 426–454 | **VALID** |
| **Lemma 7.1** | l. 464–480 | **VALID** |
| **Claim 2** | l. 482–494 | **VALID** |
| **Part as a whole (Sections 5, 6, 7)** | | **VALID** |

"VALID" means: the statement follows from Sections 1 to 4 and from the quoted parts of [X] and [D3]. I found no gap and no error. Section 6 of this report has eight remarks on wording;
none of them changes a statement or a proof.

The verdict is about the proofs. The computations in Section 7 are tests of statements and of my own understanding, and they prove nothing.

## 1. Conventions

D = dim 𝔤, m = 2D, N = the exponent in Lemma 1.5, c = c(d) > 0 may change. "𝔽-small" is ≤ ϱ^{cb}. r^{-a} for a = σK_\* is ϱ^{-σ}; so r^{-ℓ} = ϱ^{-mσ}, r^{-L} = ϱ^{-10mσ₁}.

Losses that are used all the time, for |h| = a: ‖Ad(h^{±1})‖ ≤ Cr^{-a}; "⊂ up to ϵ" and "⊥ up to ϵ" lose Cr^{-2a}, if Ad(h) is applied; "⊥_h up to ϵ" gives "⊥ Ad(h)…" up to Cr^{-2a}ϵ;
n(h^{±1}B) ≥ cr^{2a}n(B).

## 2. Section 5: the type (0,p) does not occur

**Reduction, (5.1).** 𝔳_t ⊂ 𝒱_t (2.1(a)), 𝒱_t = 𝒱̂_t up to 𝔽-small, n(B_t) ≥ ϱ^{c_♮}, c_♮ ≪ σ ≪ b: 1.5(d) gives e_t ≥ dim 𝔳_t = r₀, if a_t = 0. Correct. For 𝒩 the mirror image gives the type of
(B_t⁺, 𝒩_t⁺), which is transported by h (4.3, last remark; n(hB_t⁺) ≥ cϱ^{2σ+c_♮}). Correct; see remark R1 on the blocks.

**Lemma 5.2.** With a = i₂−i₁, y₂ = h^{-1}(y₁), ϵ₂ = ϵ + r^{i₂−u}ϱ^{−2Q₁ω}:
1. |𝔅(𝐯(y₂),w)| ≤ Cr^{i₂−u}ϱ^{−2Q₁ω} by 3.2(c) (r₀ = p, i₂ < v, g₁h is the beginning of a word of 𝖥₁). Since 𝐯(y₂) is a null vector, |𝔅(𝐯(y₂),w−w₂)| ≤ C|𝐯(y₂)∧(w−w₂)| ≤ Cϵ. So |𝔅(𝐯(y₂),w₂)| ≤ Cϵ₂.
2. w₁ = h̃w₂, |w₁| ≥ cr^a; 𝔅(𝐯(y₁),w₁) = |h′(y₂)|𝔅(𝐯(y₂),w₂), ≤ Cr^{−a}ϵ₂.
3. 𝐯(y₁)∧w₁ = |h′(y₂)|Ad(h)(𝐯(y₂)∧w₂) is within Cr^{−2a}ϵ of 𝔳_{i₁}(g₁), and |𝐯(y₁)∧w₁| ≤ Cr^{−a}; so it is within Cr^{−2a}ϵ of Λ²B₁.
4. Contraction with 𝐯(y₁): dist(w₁,B₁) ≤ Cr^{−2a}ϵ. Division by |w₁|: hE₂ ⊂ B₁ up to Cr^{−3a}ϵ, hE₂ ⊥ 𝐯(y_{i₁}) up to Cr^{−2a}ϵ₂.
5. Three points y_{i₁} at mutual distances ≥ ν₀ contradict 1.5(h): exactly, B₁ (dimension p+2) would contain a Lorentzian 3-space and p dimensions orthogonal to it.

Correct. The geometric content: E₂′^⊥ ∩ B₁ is a plane of signature (1,1), and it has two null lines; so "two balls" is the right conclusion.

**Lemma 5.3.** For fixed 𝐡 there are ≤ (ϱ^{−c_♯′}+1)² ≤ ϱ^{−3c_♯′} classes (one value is "not defined"); the classes of mass < ϱ^{4c_♯′} have together mass ≤ ϱ^{c_♯′}. Integration over 𝐡 and the ≤ C choices of
i₁, i₂, levels and pairs: ≤ Cϱ^{c_♯′} ≤ ϱ^{c′}. A class of mass ≥ ϱ^{4c_♯′} is not in {g̃₁^{-1}(y⁰) ∈ A}: |g̃₁^{-1}(y⁰)−q_{g̃₁}| ≤ Cr^{i₁−u} ≤ Cϱ^{σ′}, so this set has mass ≤ Cϱ^{βc_♮′} ≤ Cϱ^{5c_♯′}. Correct.

**Step 1.** 1.5(f), first part, with ν = ϱ^{c_♮}, ϵ = ϱ^{σ/2}: η ≤ ϱ^{σ/(4N)}. U is a function of (x_t, 𝒱_t). The point of (5.3): |h₁′(x_t)| ≤ Cr^{t−t′} and |Ad(h₁^{-1})ω₁| ≤ Cr^{−(t−t′)}|ω₁| cancel, so there is no loss
although h₁ is long. For fixed 𝐡 the points x_t, x_{t′} and the word h₁ are fixed, so T depends only on 𝐡 and on the value of 𝒱_t. 2.1(b) for the lists of 𝔽′ (widths ϱ^{b′(2a)} ≥ ϱ^{b′} ≥ Cϱ^{σ/(4N)}):
exceptional ≤ ϱ^{−2c_♯}·Cϱ^{2c′^{(a)}} ≤ Cϱ^{10c′−2c_♯} ≤ ϱ^{2c′} for each (t,t′), and after summation ≤ ϱ^{c′}. 1.5(f), second part, with ν = ϱ^{c_♮′} and ϵ = max(ϱ^{σ′/2}, 𝔽′-small): a^♭p+e^♭ ≤ p. With (5.1): (1,0) or (0,p). Correct.

**Step 2.** Excluded g₁: ≤ Cϱ^{4Q₁ω}. For the others μ((g₁^{-1}Z)^{[ϱ^{b_Z/2}]}) ≥ cϱ^{4Q₁ω}, because Cr^{−200ℓ′}ϱ^{b_Z} ≤ ϱ^{b_Z/2}/2 (σ′ ≪ b₀) and r^{v−i₁} is much smaller. The list of subspaces of V with the width ϱ^{b_Z/2} and the mass
ϱ^{8Q₁ω} has ≤ Cϱ^{−8·3^{d+2}Q₁ω} ≤ ϱ^{−Q₁²ω} elements; those of dimension ≤ p+1 are excluded by (3.1) (ω ≪ b₀). n(Z₁) ≥ cϱ^{2Q₁²ω}. 𝔳_{i₁}(g₁) ⊂ Λ²(g₁^{-1}Z) up to
Cr^{−100ℓ′}ϱ^{b_Z}/(cr^{−100ℓ′}ϱ^{Q₁ω}) = Cϱ^{b_Z−Q₁ω}: again no loss from the length 100ℓ′. In 5.2: r^{−4a} ≤ ϱ^{−4mσ′}, r^{i₂−u} ≤ ϱ^{100mσ′}, ϵ ≤ ϱ^{cb′} ≤ ϱ^{100mσ′}; so the number in η is ≤ ϱ^{50mσ′}, and η < 1 as c_♮′ ≪ σ′. Correct.
(Q₁ may be enlarged at this place, because b_Z = c(d)b₀ does not depend on Q₁. There is no circle.)

**Step 3.** Blocks of 𝔽′ from u+100ℓ′ to t; t−u is a multiple of s, and s of ℓ′. a = t\*−t_q′ ≤ 2ℓ′ and t\*−u ≥ 100ℓ′: the number in η is ≤ 2ϱ^{92mσ′−2Q₁ω} ≤ ϱ^{50mσ′}. For g̃₁ in the class of 5.3 only 2.1(a) and 3.2(c) are used, so g̃₁𝐡 need not be typical.
Induction from (1,0) at t₀′. Correct.

*The role of the auxiliary family.* The points x_t are within ϱ^{σ/2} of B_t only, so (5.3) has the precision ϱ^{σ/(4N)}. It must be better than the widths (b′ ≪ σ), and these must beat the losses of the chain of short steps (σ′ ≪ b′). With the main family alone (σ ≪ b) this is impossible.

## 3. Section 6

**(6.1).** (R1) for i = i′ = t (h is empty): 𝒱̂_t ⊥ 𝒩̂_t up to 𝔽-small. a = a′ = 1: κ is nondegenerate on Λ²B_t; 1.5(g), second statement. a = a′ = 0: by 5.1 there are (p+1)-dimensional E, E₁ ⊂ B_t^⊥ (exactly orthogonal, since 𝒱̂_t, 𝒩̂_t are exactly
B_t-invariant); 1.5(g), first statement with B = B₁. ν = ϱ^{c_♮}, so η < 1. The states exclude each other because a_t = 1 or 0. Correct.

**(6.2).** B = B_t: n ≥ ϱ^{c_♮} ≥ ϱ^{σ₁} for both main families; the other two errors are 𝔽-small ≤ ϱ^{b_ℓ}. Correct.

**(6.3).** If some B is followed later by an A, then a consecutive pair B, A exists; its distance is ≤ 2ℓ−s. B_{t₁}∧E ⊥ hB_{t₂}∧hE₁ up to Cϱ^{cb−8mσ}, n(hB_{t₂}) ≥ cϱ^{4mσ+c_♮} ≥ ϱ^{5mσ}, σ ≪ b: contradiction to 1.5(g), first statement. Correct.

**6.2, (6.4).** For fixed t, k, g, g′ and one of ≤ ϱ^{−2c_♯} values of (𝒱_t⁺, 𝒩_t) the map T is fixed, and the condition (4.1) is |TX| ≤ 𝔽-small ≤ ϱ^{b_𝒞} for X = Ad(h)/|Ad(h)|. 2.1(b) for the list of the 𝒞(h) moves it to all of 𝒞(h). Exceptional: ≤ Cϱ^{2c_𝒞−2c_♯}+Cϱ^{c_𝒞} ≤ ϱ^{c₁}. Correct.

**Claim 1, first case.** t₁ (A), t₂ (B) consecutive, s₁ ≤ t₂−t₁ ≤ 2ℓ₁, both multiples of s₁. 𝒱′ = 𝒱_{t₁}⁺ belongs to the time t₁+s₁ ≤ t₂, so (R1) applies to (𝒱′, 𝒩_{t₂}); loss ϱ^{−4mσ₁} against 𝔽₁-small and b_ℓ ≪ b. Full spaces by (6.2), (3.3) by (6.4). Correct.

**Claim 1, second case.** ν(𝖥₂) ≥ ¼ϱ^{Q₁ω}; v−2ℓ ≤ t ≤ v−2s.
- (Z1): condition with error Cr^{−2s}ϱ^{4b^{[a+1]}} ≤ ϱ^{b^{[a+1]}}; exceptional ≤ Cϱ^{2c^{[a+1]}−3^{d+2}c^{[a]}} ≤ ϱ^{c^{[a+1]}}. Correct.
- (Z2): the Cϵ_l-neighbourhood of an element of the list has mass ≥ ϱ^{Q₃c₀}; (3.1) excludes l ≤ p+1; two points at distance ≥ ϱ^{2Q₃c₀/β}; n ≥ ϱ^{5Q₃c₀/β} ≥ ϱ^{σ₁}. Correct.
- (Z3): as (6.4), with R_{a+1} and the value of Z_a fixed: ≤ Cϱ^{2c_𝒞−Q₃c₀}+Cϱ^{c_𝒞}. Correct.
- d+3 dimensions in [p+2, d+2], non-increasing in a: equality for some a ≤ d+1. Correct.
- Masses: ν(𝖣₁(𝐦)) ≥ ϱ^{11ω}; (ν⊗ν)(𝖯) ≥ cϱ^{2Q₁ω+11ω} ≥ ϱ^{3Q₁ω}. Correct (Q₁ ≥ 12).
- (6.5): 3.2(b) with i = t+s < v and *common* first letters w_a; ϱ^{1/4} ≤ ϱ^{b^{[a]}}. 2.1(c): bad classes ≤ Cϱ^{2c^{[a]}} < ϱ^{12ω} ≤ ν(𝖱(𝐦,w_a)). Loss Cr^{−2L} = Cϱ^{−20mσ₁}. Correct.
- (6.6): T depends on (h₀, w_a, Z) only, the width of the 𝒱-list is ≥ ϱ^b ≥ ϱ^{b^{[a+1]}}; ν(𝖡) ≤ Cϱ^{2c₁−Q₃c₀} ≤ ϱ^{c₁} < ϱ^{3Q₁ω}. So 𝖯∖𝖡 ≠ ∅, and then R_a is chosen by (6.5). The order of the choices is right.
- 𝒩 = Λ²Z_a is full: a (p+2)-dimensional B ⊂ Z_a through a vector with 𝔅 = n(Z_a); 𝒩 is a Lie algebra that contains Λ²B. Lengths: 2ℓ+(d+1)s ≤ L, (d+2)s ≤ L, since m > d+2. Correct.
- Mirror image: 𝐯(y_j) ∝ h̃_j𝐯(y_{j+s}), so Z_{a+1} = h_jZ_a. As 𝒞(h) is defined by Ad(h) and not by Ad(h^{-1}), (Z3) is not a literal mirror image. The text proves it again (fixed (y,l_{a+1}) and fixed value of Z_a), and this is right. 𝔫_t → 𝒩_t
 is at the time t. (3.6) for the time u−as is [X, Lemma 3.1(b)], which is stated for every i ≤ 5N₀. Correct.

## 4. Section 7

**The functions 𝖿_t.** s₂ divides s₁, so (t,t+s₂] ⊂ (j,j+s₁]; u, v are multiples of s₁, so u ≤ j, j+s₁ ≤ v. Values ≤ ϱ^{−Cc_𝒞} ≤ ϱ^{−c₂}. Correct.

**Lemma 7.1.** For h₁ ∈ H_i(𝐦): the subword a₁h₁a₂ of gh₁g′ ∈ 𝖥₁ has the same 𝒞, and w, h_{j′} are unchanged, because i+s ≤ j+s₁. So 𝒳 = Ad(h₁)𝒳′ for all h₁ ∈ H_i(𝐦) *with the same 𝒳, 𝒳′*, and 4.3(iii) applies. Types: ν = ϱ^{4σ₁}, σ₁ ≪ b_ℓ. The composition a₁^{-1}h_jwa₃ = h\* is right. Correct.

**Claim 2.** The two blocks [j₁′+s₁, j₁′+s₁+ℓ] and [j₂−ℓ, j₂] lie between the pairs; all distances that are used are ≤ L+s₁+ℓ₂ ≤ 2L. (I), (II) and the end are correct; Section 5 below is my own derivation with the errors.

## 5. Second derivation of Claim 2, with the errors

I use one inequality instead of the three applications of 1.5(g) in (I), and an ideal argument instead of the comparison of types in Lemma 7.1. (N ≥ 1 is so large that it also serves in the following three inequalities; it depends only on d.)

**(E1)** *Let B, B° be Lorentzian of dimension p+2 ≥ 4, let 𝒳 be B-invariant and B°-invariant, and Λ²B° ⊂ 𝒳. Then Λ²B ⊂ 𝒳.* The Lie algebra 𝔩 = {X: [X,𝒳] ⊂ 𝒳} contains Λ²B, Λ²B°, and as in the proof of 1.2(b) also Λ²(B+B°). So 𝒳∩Λ²(B+B°) is an ideal ≠ 0 of
Λ²(B+B°) ≅ so(1,l−1), l ≥ 4, which is simple. ∎ *With errors:* Łojasiewicz's inequality on Gr×Gr×Gr for f = ι(B,𝒳)+ι(B°,𝒳)+max{dist(ω,𝒳): ω ∈ Λ²B°, |ω| = 1} and g = n(B)n(B°)max{dist(ω,𝒳): ω ∈ Λ²B, |ω| = 1} gives g ≤ Cf^{1/N}.

**(E2)** *Let d ≤ 3p+1. There are no Lorentzian B, B₁, B₂ of dimension p+2 and E₂ ⊂ B₂^⊥ of dimension p+1 with Λ²B ⊥ Λ²B₁, Λ²B ⊥ B₂∧E₂, Λ²B₁ ⊥ B₂∧E₂.*
*Proof.* Λ²B ⊥ B₂∧E₂ means that for all b₂ ∈ B₂, e ∈ E₂ the functionals 𝔅(·,b₂) and 𝔅(·,e) are linearly dependent on B. Not all 𝔅(·,b₂) are 0 on B. If some 𝔅(·,e) is not 0 on B, it follows that all these functionals, for b₂ ∈ B₂ and for e ∈ E₂, are multiples of one φ ≠ 0. So ker φ, of dimension p+1,
is orthogonal to B₂⊕E₂; but dim(B₂⊕E₂)^⊥ = d−2p−1 ≤ p. So E₂ ⊥ B, and in the same way E₂ ⊥ B₁. On the other hand 𝔅 has rank ≤ 1 on B×B₁; if dim(B∩B₁) ≥ 2, some x ≠ 0 in B∩B₁ is orthogonal to B₁, which is impossible. So dim(B+B₁) ≥ 2p+3, and E₂ ⊂ (B+B₁)^⊥ has dimension ≤ d−2p−1 ≤ p. Contradiction. ∎
*With errors:* n(B)n(B₁)n(B₂) ≤ C(sum of the maxima of |κ| on the three products)^{1/N}.

**(E3)** 1.4(a) with errors: n(B)n(B₂) ≤ C(max|κ| on (B∧E)×(B₂∧E₂))^{1/N} for E ⊂ B^⊥, E₂ ⊂ B₂^⊥ of dimension p+1.

Let 𝐦 be typical for 𝔽₂, s = s₂, ℓ = ℓ₂, ε₀ = ϱ^{b_ℓ}. For a persistent time t and |h| ≤ 2L: n(h^{±1}B_t) ≥ cr^{4L}ϱ^{c_♮} ≥ ν₁ := ϱ^{41mσ₁}, because c_♮ = C(d,β)c₂ ≪ σ₁.

**Step 1: what a linking pair (j,j′) says about 𝐦.** Let i, i′ be persistent times with steps in (j,j+s₁], (j′,j′+s₁], h_j = a₁ha₂, h_{j′} = a₃h′a₄, h\* = e_{i+1}⋯e_{i′}. *Then Λ²B_i ⊥ Λ²(h\*B_{i′}) up to ϱ^{κ₀/2}, κ₀ = b_ℓ/(4N²).*
1. Let h₁ ∈ H_i(𝐦), A = Ad(a₁h₁a₂). As 𝒞(a₁h₁a₂) = 𝒞(h_j), there is X ∈ 𝒞(h_j), |X| ≤ 1, with |A/|A|−X| ≤ ϱ^{b_𝒞°} ≤ ε₀. By (3.3) dist(Aω,𝒱) ≤ 2|A|ε₀ ≤ Cϱ^{b_ℓ−σ₁} for unit vectors ω ∈ 𝒱′.
2. Let 𝒳 = Ad(a₁^{-1})𝒱, 𝒳′ = Ad(a₂)𝒱′. By 1. and |a₁|+|a₂|+s = s₁, 𝒳 = Ad(h₁)𝒳′ up to Cϱ^{b_ℓ−3σ₁}, for *every* h₁ ∈ H_i(𝐦) and with the same 𝒳, 𝒳′. So 4.3(iii): ι(B_i,𝒳) ≤ ϱ^{−Q₂σ₂}(Cϱ^{b_ℓ−3σ₁})^{1/N} ≤ ϱ^{b_ℓ/(2N)}.
3. Let B be the space for the full space 𝒱, B° = a₁^{-1}B: n(B°) ≥ ϱ^{4σ₁}, ι(B°,𝒳) ≤ Cϱ^{b_ℓ−4σ₁}, dist(ω,𝒳) ≤ Cϱ^{b_ℓ−2σ₁} for unit vectors ω ∈ Λ²B°. By (E1) dist(ω,𝒳) ≤ Cϱ^{−c_♮−4σ₁}ϱ^{b_ℓ/(2N²)} ≤ ϱ^{κ₀} for unit vectors ω ∈ Λ²B_i.
 In the same way, with 𝒴 = Ad(a₃^{-1})𝒩, dist(ω,𝒴) ≤ ϱ^{κ₀} for unit vectors ω ∈ Λ²B_{i′}.
4. 𝒱 = Ad(h_j)𝒱′ up to Cϱ^{b_ℓ−2σ₁} and 𝒱′ ⊥ Ad(w)𝒩 up to ε₀ give 𝒱 ⊥ Ad(h_jw)𝒩 up to Cϱ^{b_ℓ−2σ₁}, and, since a₁^{-1}h_jw = h\*a₃^{-1}, 𝒳 ⊥ Ad(h\*)𝒴 up to Cϱ^{b_ℓ−4σ₁}.
5. |h\*| ≤ L+s₁ ≤ 2L. So Λ²B_i ⊥ Λ²(h\*B_{i′}) up to Cϱ^{b_ℓ−4σ₁}+Cr^{−4L}ϱ^{κ₀} ≤ ϱ^{κ₀/2}, since r^{−4L} = ϱ^{−40mσ₁} and σ₁ ≪ b_ℓ.

**Step 2: a persistent time τ with i′ < τ ≤ j′+s₁+ℓ does not have the state A.** Suppose it has. Then there is E_τ ⊂ B_τ^⊥, dim E_τ = p+1, with B_τ∧E_τ ⊂ 𝒩̂_τ. Let h₂ = e_{i+1}⋯e_τ, |h₂| ≤ L+s₁+ℓ ≤ 2L.
(a) i does not have the state B: otherwise B_i∧E ⊂ 𝒱̂_i, dim E = p+1, and (R1) gives B_i∧E ⊥ h₂B_τ∧h₂E_τ up to Cr^{−4L}ϱ^{cb} = Cϱ^{cb−40mσ₁}; by (E3) ν₁² ≤ C(…)^{1/N}, which is false as σ₁ ≪ b. The same for i′. So Λ²B_i ⊂ 𝒱̂_i, Λ²B_{i′} ⊂ 𝒱̂_{i′}.
(b) (R1) for (i,τ) and (i′,τ), the second relation transported by h\*: Λ²B_i and Λ²(h\*B_{i′}) are orthogonal to h₂B_τ∧h₂E_τ up to Cϱ^{cb−80mσ₁}. With Step 1 and (E2) for B_i, h\*B_{i′}, h₂B_τ, h₂E_τ:

 ϱ^{123mσ₁} = ν₁³ ≤ C(ϱ^{κ₀/2}+Cϱ^{cb−80mσ₁})^{1/N},

which is false for small ϱ, because σ₁ ≪ b_ℓ ≪ b.

**Step 3: a persistent time τ with j−ℓ ≤ τ < i does not have the state B.** Suppose it has: B_τ∧E_τ ⊂ 𝒱̂_τ. By (R1) for (τ,i), (τ,i′) and (E3) i and i′ do not have the state A, so Λ²B_i ⊂ 𝒩̂_i, Λ²B_{i′} ⊂ 𝒩̂_{i′}. With h₃ = e_{τ+1}⋯e_i: Λ²(h₃B_i) and Λ²(h₃h\*B_{i′}) are orthogonal to B_τ∧E_τ and, by
Step 1, to each other, up to Cr^{−4L}(ϱ^{κ₀/2}+ϱ^{cb−80mσ₁}). (E2) for h₃B_i, h₃h\*B_{i′}, B_τ, E_τ gives the same contradiction.

**Step 4: the end.** Let (j₁,j₁′), (j₂,j₂′) be linking pairs in (u,v], j₁′+2s₁ ≤ j₂. Let τ₁, τ₂ be the persistent times of the blocks [j₁′+s₁, j₁′+s₁+ℓ] and [j₂−ℓ, j₂]. These blocks are in (u,v), and τ₁ ≤ τ₂. By Step 2 for the first pair and (6.1), τ₁ has the state B. By Step 3 for the second pair and (6.1), τ₂ has the state A.
This contradicts (6.3). ∎

(6.3) is needed in its long form, for all persistent times between the pairs, because τ₂−τ₁ may be of the size N₀. This is the only place where the distance is not ≤ 2L, and there no error is transported: (6.3) is a statement about the states of consecutive times.

## 6. Findings (all cosmetic; none changes a statement or a proof)

- **R1 (l. 344, reduction by the mirror image).** Literally, the mirror image speaks of blocks counted from v and of the *last* k with equal dimensions, and not of the persistent times of 4.2. For the windows that are used, v−u = N₀−K_\* or N₀−3K_\* is a multiple of ℓ, so the blocks agree; and the
 proof uses only (4.1), Lemma 4.2, Proposition 4.3 and the lengths. *Suggested addition:* "The proof uses of a persistent time t only (4.1), Lemma 4.2, Proposition 4.3 and t−u ≥ s, v−t−s ≥ s, s ≥ 101ℓ′. So it is symmetric, although the choice of t in the block is not." (The widths b^{(2a)} and b^{(2a+1)} of the two sorts of lists are not symmetric either. This does not matter, because only their order of magnitude is used.)
- **R2 (l. 352, Lemma 5.2).** The hypotheses n(B₂) ≥ ν₀ and E₂ ⊂ B₂^⊥ are not used. n(B₁) ≥ ν₀ is used only because it is a general hypothesis of Lemma 1.5; the proof of 1.5(h) does not use it. If one says this in 1.5(h), all three can be deleted, and the lower bound for n(Z₁) in Step 2 is not needed.
- **R3 (l. 404 and the use of Section 4 for 𝔽₁, 𝔽₁′, 𝔽₂′).** Lemma 4.2 needs functions 𝖿_t; they are given only in Section 7. *Addition in 6.1:* "For 𝔽₁ and for the auxiliary families we take constant functions 𝖿_t."
- **R4 (l. 416, a sentence outside the proofs).** "two linked pairs of spheres cannot exist in one bad window" is too strong as it stands: by the proof in 6.3 *all* pairs (t,t′) of persistent times of 𝔽₁ with the states A, B and t′ ≤ t+L are linking pairs of the same window. *Better:* "two linking pairs that follow each other cannot exist in one bad window".
- **R5 (l. 426).** Only the state of the last persistent time is used (in the mirror image that of the first one). So the case distinction can be: last one A; first one B; otherwise first one A and last one B. This is shorter, but nothing is wrong.
- **R6 (l. 227, 482).** Claim 2 holds for pairs in (u,v]: only blocks between the pairs and inside the four steps of length s₁ are used. Since all times are multiples of s₁, "j₁′+2s₁ ≤ j₂" is the same as "j₁′+s₁ < j₂".
- **R7 (l. 480).** One could say that 𝒱 and 𝒩 are not claimed to be the spaces 𝒱_i, 𝒩_i of the window, see 8(e).
- **R8 (l. 488).** The third statement of 1.5(g) needs here also n(h₂B_{i₊}), n(h₂′B_{i₊}) ≥ ϱ^{Qσ₁}. This is true by (2.1), since |h₂|, |h₂′| ≤ 2L, but the text mentions only n(B_i) and n(h\*B_{i′}). The hypothesis is really necessary, already for d = 3p+1: let 𝔅(e₀,e₀) = 1, let M, M₁, M₂ ⊂ e₀^⊥ be mutually orthogonal of the dimensions p+1, p+1, p, let f ∈ M, 𝔅(f,f) = −1, z = e₀+f,
 B = Re₀⊕M, B₁ = Rz⊕M₁, E₁ = Rz⊕M₂. Then B₁ is degenerate (n(B₁) = 0), E₁ ⊥ B₁ and Λ²B ⊥ B₁∧E₁, but 𝔅(e₀,z) = 1, so B is not orthogonal to E₁. *Suggested text:* "by (2.1) n(B_i), n(h\*B_{i′}), n(h₂B_{i₊}), n(h₂′B_{i₊}) ≥ ϱ^{Qσ₁}".

## 7. Tests (they are not proofs)

All programs and outputs are in the folder `checks/gap-above-obstruction-3`.

1. `order_check.py`: 83 relations "≪" that are used in Sections 5 to 7, written down from my own derivation. None is against the order (3.2).
2. `lemma15g_check.py`: minimisation of the forms in Lemma 1.4 for p = 2, with Euclidean orthonormal bases, n(B) = 1 and n(B₁) ≥ ν. At d = 7 = 3p+1 the minimal sum of the κ² is 1.00 in (a) and 0.94 in (c), for all ν between 0.5 and 10⁻⁴. In (b), divided by the sum of the 𝔅² on B×E₁, it is 2.0·10⁻², 2.0·10⁻⁴, 2.0·10⁻⁶ for ν = 0.1, 0.01, 0.001, so about 2ν²:
 here is a loss that is a power of n(B₁), as 1.5(g) allows (see R8). At d = 8 = 3p+2 all three minima are ≤ 7·10⁻¹¹, with n(B₁) ≥ 0.4.
 *A false alarm.* In my first run (`lemma14_opt.py`, `lemma14b_check.py`) the function for (b) went down to 7·10⁻⁸ at d = 7. This is no counterexample to 1.4(b): I had no lower bound for n(B₁) there, and I used bases that are orthonormal for 𝔅 and not for the Euclidean product. The values in these two files should not be used.
3. `claim2_euclid.py`: the three relations of (E2) together, Euclidean orthonormal bases, n(B₂) = 1, n(B), n(B₁) ≥ ν, for ν = 0.5, 0.1, 0.01, 0.001. The minimal sum of the κ² is 1.49, 1.10, 1.01, 1.00 for (p,d) = (2,7) and also for (3,10), and ≤ 7·10⁻¹¹ for (2,8), (3,11). So I see no loss at all in the main step of Claim 2. (`claim2_opt.py` is an earlier version with other bases and the same result.) The example in R8 is checked there with integers.
4. `model_spheres.py`, exact rational arithmetic: groups G_k acting on mutually linked p-spheres. See 8(g).
5. `counterexamples.py`, exact: Lemma 1.4(a), (b), (c) are false for d = 3p+2 (p = 2, 3); two spheres that are linked up to an angle; the points behind the window with equal and with different first letters.
6. `formulas_check.py`, 80 digits: (1.2), Lemma 1.1(d), the transformation of 𝐯(x)∧𝐯(x̄), and the factor r^{i−u} in 3.2(c).

## 8. Particular questions

**(a) Proposition 5.1.** Correct, see Section 2. Here is the argument without errors, in my own words. Let r₀ = p. For long g the chords become tangent vectors: 𝔳_i(g) = 𝐯(y_i)∧D_{y_i}U, U the tangent space at y_i of the p-sphere that belongs to g^{-1}Z (this is 3.2(c)). Type (1,0) at the time i means that all spheres g^{-1}Z of a class of words are
one sphere B_i. Type (0,p) means that they all meet one fixed (d−p)-sphere, that of E^⊥, orthogonally in y_i. If the type is (1,0) at i₁ and (0,p) at i₂ > i₁, we apply the word h between i₁ and i₂: the *one* p-sphere B₁ meets the *one* (d−p)-sphere of (hE₂)^⊥ orthogonally in y_{i₁}, for all words of the class. Then hE₂ ⊂ B₁, the space B₁∩(hE₂)^⊥ is a plane, and y_{i₁} is one of two points.
Lemma 5.3 says that every class has more such points. Near u the type is (1,0), because there are only few spheres g₁^{-1}Z; and backwards from t only the types (1,0), (0,p) are possible, because the condition "L_xω ∈ U, dim U = p" is transported by (1.2). The exceptional sets are listed in (f). The auxiliary family is necessary (Section 2, end).

**(b) The states.** Exactly one of A, B holds at every persistent time of a typical word, and B is never followed by A. Both statements were checked with the errors. d ≤ 3p+1 is used through dim F^⊥ ≤ p for Lorentzian F of dimension ≥ 2p+3.

**(c) 𝒞(h).** Yes. A relation Ad(h)𝒱′ ⊂ 𝒱 is linear in Ad(h) ∈ End(𝔤). By minimality it holds for the whole space 𝒞(h), except for few h. Conversely, every word with the same 𝒞 then satisfies the same relation with the same 𝒱, 𝒱′. (6.4) is proved for all typical 𝐦 outside a set of measure ≤ ϱ^{c₁}.

**(d) Claim 1.** In the second case the sphere of the other side is really there: by (3.1) every minimal heavy space Z_a has dim Z_a ≥ p+2 and n(Z_a) ≥ ϱ^{σ₁}. 3.2(b) holds for pairs of points p_{R_a}, p_{R̄_a} of continuations with *common* first letters w_a, these have mass ≥ ϱ^{12ω}, and so 2.1(c) gives an R_a ∈ 𝖱(𝐦,w_a) for which the relation holds for the
whole space Z_a(R_a). The points x^j of 3.6 are not used here; the points y^j are used through 𝔳_{t+s} (in the mirror image it is the other way round). The word R = (w_a,h_a,R_{a+1}) is in 𝖣′(𝐦), so the path is in 𝒬. The function "(j,j′) is a linking pair" depends only on e_{j+1}, …, e_{j′+s₁} and is constant on 𝒬. So the pair is a linking pair for *all* paths of 𝒬. Exact test: if the change of the sphere is one element g₀″ behind v, the form vanishes for pairs with the same g₀″ and is ≥ 0.02 in
the sample for different g₀″. So such a window is not bad, and it is right to compare only R with common first letters.

**(e) Claim 2.** Yes: every linking pair well inside a bad window forces the state A just before it and the state B just after it. The spaces 𝒱, 𝒱′, 𝒩, 𝒩′ of the pair can be different from 𝒱_i, 𝒩_i: they may come from another window, or be Λ²Z_a with dim Z_a > p+2. This does no harm. The connection is made by the *words*: B_i is generated by the words
h₁ ∈ H_i(𝐦), and 𝒞(a₁h₁a₂) = 𝒞(h_j) for exactly these words. So Ad(a₁^{-1})𝒱 is B_i-invariant and contains Λ²B_i, and nothing else is used.

**(f) Exceptional sets.** Everything is in the right order:

| Place | Removed | Remains or compared with |
|---|---|---|
| Lemma 5.3 | ϱ^{c_♯′}, total ϱ^{c′} | a class has mass ≥ ϱ^{4c_♯′}, two balls carry ≤ Cϱ^{5c_♯′} |
| Step 1 | Cϱ^{10c′−2c_♯} for each (t,t′), total ϱ^{c′} | |
| Step 2 | Cϱ^{4Q₁ω}+ϱ^{c′}+ϱ^{2c′} ≤ ϱ^{3Q₁ω} | |
| Proposition 5.1 | ϱ^{2Q₁ω} (both sides) | ν(𝖥₁) ≥ ϱ^{Q₁ω} |
| typical words | 2ϱ^{2Q₁ω} | ν(𝖥₁) ≥ ϱ^{Q₁ω} |
| 6.2 | ϱ^{c₁} | ϱ^{Q₁ω} |
| (Z1)–(Z3) | ϱ^{c₀} | ν(𝖣′(𝐦)) ≥ ϱ^{10ω} |
| 2.1(c) in 6.4 | Cϱ^{2c^{[a]}} | ν(𝖱(𝐦,w_a)) ≥ ϱ^{12ω} |
| 𝖡 in 6.4 | ϱ^{c₁} | (ν⊗ν)(𝖯) ≥ ϱ^{3Q₁ω} |
| Lemma 4.2 for 𝔽₂ with 𝖿_t | ϱ^{2c₂} | ν(𝖥₁) ≥ ϱ^{Q₁ω}; classes ≥ ϱ^{4c_♯} |

| Use of Lemma 1.5 | ν | ϵ | needs |
|---|---|---|---|
| (5.1), (6.1) | ϱ^{c_♮} | ϱ^{cb} | c_♮ ≪ b |
| Step 1 (f), first / second part | ϱ^{c_♮} / ϱ^{c_♮′} | ϱ^{σ/2} / max(ϱ^{σ′/2},ϱ^{cb′}) | c_♮ ≪ σ, c_♮′ ≪ σ′ ≪ b′ |
| Steps 2, 3 (5.2) | ϱ^{c_♮′} | ϱ^{50mσ′} | c_♮′ ≪ σ′ ≪ b′ |
| (6.3) | ϱ^{5mσ} | ϱ^{cb−8mσ} | σ ≪ b |
| Lemma 7.1 | ϱ^{4σ₁} | ϱ^{cb_ℓ} | σ₁ ≪ b_ℓ |
| Claim 2 | ϱ^{41mσ₁} | ϱ^{cb_ℓ}, ϱ^{cb−80mσ₁} | σ₁ ≪ b_ℓ ≪ b |

No constant is used before it is chosen. Q₁, Q₂, Q₃, N and all c(d), C(d) do not depend on the numbers in (3.2).

**(g) d ≥ 3p+2, and two linked spheres.** The first statement that fails is dim F^⊥ ≤ p for dim F = 2p+3, so (∗) in Lemma 1.4. In my part d ≤ 3p+1 is used only through the first, third and fourth statement of 1.5(g), that is in (6.1), (6.3), (I) and (II). (The proofs of Proposition 5.1, (6.2), (6.4), Lemma 7.1 and of (Z1)–(Z3), (6.5), (6.6) do not use it.)
With B_k = Re₀⊕P_k and three mutually orthogonal (p+1)-dimensional P₀, P₁, P₂ (this needs d ≥ 3p+2) the following fails; the relations are exact. (For such d the number p of Theorem Y is larger, and its hypothesis excludes groups that live near these spheres. So there is no contradiction to OBS.)
- (6.1): B₁∧P₀ ⊥ B₁∧P₂. In the model of OBS (d = 8, p = 2), words with the pattern of blocks 0,1,2: the form in (3.5) is exactly 0. In block 0 the state is A, in block 2 it is B, and in block 1 there is a *third state* a = a′ = 0 with the types (0,3), (0,3).
- (I) in Section 7: E₂ = P₂ is orthogonal to B₀+B₁ while Λ²B₀ ⊥ Λ²B₁; after the linking pair 0→1 the state is the third one and not B. In the same way (II).
- Claim 2 itself: these words satisfy (3.5) and contain the two linking pairs 0→1 and 1→2 that follow each other. So for d = 3p+2 the conclusion of Claim 2 does not follow from (3.5); it is not only the proof that fails. (OBS, Proposition 3 and 4.5, says that such words are not negligible, if δ_Γ is close to δ(G_k). I did not work out that 𝒮(𝒬;u,v) is really large for them.)
- Lemma 1.4(b) is also false: B = P₀⊕R(e₀+½f), 𝔅(e₀,e₀) = 1, f ∈ P₂, 𝔅(f,f) = −1, B₁ = Re₀⊕P₁, E₁ = P₂.

*A limit set in a union of two linked p-spheres S, S′.* Then Λ is in one round p-sphere. (S∩S′ = ∅; so Λ∩S is open in Λ; say it is not empty. Let g ∈ Γ be loxodromic with the repelling fixed point in Λ∩S and the attracting fixed point P. For every ball U around P, Λ∖U ⊂ g^nS for large n, so the span of the 𝐯(x), x ∈ Λ∖U, has dimension ≤ p+2. For U → P the claim follows.) Let B be the span of all 𝐯(x), x ∈ Λ.
Then dim B = p+2 by (3.1), B is invariant under Γ, 𝔳_i, 𝔫_i ⊂ Λ²B, and B_i = B, since B_i is spanned by vectors 𝐯(x), x ∈ Λ. By 2.1(b) 𝒱_i, 𝒩_i ⊂ Λ²B up to small errors for most words; they are not 0 and B-invariant, so both are equal to Λ²B (the types are (1,0), (1,0)). This is impossible by 𝒱_i ⊥ 𝒩_i: no window is bad, as one expects.

*Close to two linked p-spheres* (d = 5, p = 2, products of elements of two groups on two linked spheres; exact arithmetic, a few random elements for each pattern): pattern 0,0: the form in (3.5) has the relative size 2.3, so it is not small. Pattern 0,1: exactly 0, states A in block 0 and B in block 1, one change, and Λ²B₀ ⊥ Ad(w)Λ²B₁. Pattern 0,1,0: relative size 3.7, not small, although there are
the two linking relations 0→1 and 1→0. So the bad patterns in the sample are those with exactly one change. This is what Claims 1 and 2 say. If the second sphere is rotated by ε (four values between 0.47 and 0.00012), the form of the pattern 0,1 and the defect of Λ²B₀ ⊥ Λ²B₁ are both between 0.9ε and 2.1ε: so if two spheres are linked only up to a fixed ε > 0, then for large T there is neither a small form nor a linking pair in this sample.

## 9. What I did not check

- Sections 1 to 4 are the parts of other auditors. I went through the statements that I use (1.1 to 1.5, 2.1, 2.2, 3.2, 4.1 to 4.3) and their proofs on the way, and I found no error; this is not a line-by-line audit of these sections. The reduction of Theorem Y to Proposition 3.1 I checked only as far as the three windows (l. 229) are concerned: correct.
- Theorem 2.1, Proposition 3.3 and Section 7 of [X], and the results of [D3] and [C], are taken as given. I compared the statements of [X, Lemma 3.1] and [X, Proposition 3.3] with their use in 3.5 and 6.4 (masses ϱ^{10ω}, exponent ½, "every i ≤ 5N₀", T₀ independent of the functions): they are quoted correctly.
- Corollaries, Section 8, and the author's text for the problem sheet: read, not checked.
- I did not search the literature, and I did not compute explicit constants.
