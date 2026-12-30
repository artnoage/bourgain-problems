*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-DIMENSION-THREE.md`; [E] is `NOTE-EVEN-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, all in this folder. The findings are carried out in the note. sha256 of the original report: d999ca91a8fef87842aa905cc010cf1552df3302057f72ab6f1d50b6bf2c0d1c.*

# Audit C of `NOTE-GAP-DIMENSION-THREE.md`: Section 0 and Sections 6 to 9

30 December 2026. The auditor is an AI system.

**Object.** The first version of the note, 755 lines, sha256 bd7ac01e…b740 (checked). Companions [E], [U], ALLDIM, P402 with the hashes 3fb1fb5d…, eefa6614…, 8a20ead8…, 954a6585… (checked). Sections 1 to 5 of the object are taken as given; I checked how they are used.

**Result.** I found no gap. If Sections 1 to 5 are correct, then Propositions 19 and 20, Lemmas 21 to 23, Theorem V and Corollaries 1 and 2 are correct, and ε(δ₀) depends only on δ₀. The part as a whole is **VALID WITH MINOR FIXES**. The fixes concern one sentence of Section 0 (false for elementary groups, because a hypothesis is missing), the credits, and some wording. No proof has to be changed. The remaining risk lies in Sections 1 to 5 and in the growth theorem quoted there.

Section 4 contains a second proof of the step from Proposition 16 to Theorem V. It does not use the statement (H) on resonant states and needs no assumption on orientation or on the order of poles.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Section 0, definitions, Theorem V as stated, 0.1, 0.2 | VALID WITH MINOR FIXES (F1, F7) |
| Proposition 19 | VALID |
| Proposition 20 | VALID |
| Completion of the proof of Proposition 16 by both | VALID |
| (H), quoted from Hadfield | VALID (quoted correctly, hypotheses satisfied) |
| Lemma 21 | VALID |
| 8.2: extension of f to C¹, 0<F_max<∞, (8.2), (8.3) | VALID |
| Lemma 22 | VALID |
| Lemma 23 | VALID |
| Theorem V (8.5) | VALID, given Sections 1 to 5 |
| Corollary 1 | VALID |
| Corollary 2 (proof in 9.1) | VALID |
| Sentence after Corollary 2 (line 21) | VALID WITH MINOR FIXES (F1) |
| Section 9 | VALID WITH MINOR FIXES (F2 to F5) |
| **Part as a whole** | **VALID WITH MINOR FIXES** |

No statement of my part has the verdict GAP or INVALID.

## 2. Findings

**F1. Line 21, the sentence after Corollary 2. Minor, but false as printed.** The hypotheses d ≥ 3, δ>0 and "non-elementary" of [E, Corollary 3] are missing. Counterexample: Γ_n=Γ=⟨γ⟩, γ loxodromic. Then δ=0, the points 2πim/ℓ (m∈Z, ℓ the length of the closed geodesic) are resonances with Re s=0, so i(Γ)=0, but Λ_Γ consists of two points and the smallest sphere has dimension 0. Corrected text:

> *If d ≥ 3, 0<δ ≤ d/2, and Γ_n ⊂ Isom(H^{d+1}) are torsion-free non-elementary convex cocompact groups with δ_{Γ_n}=δ and i(Γ_n)→0, then for large n the smallest round sphere that contains Λ_{Γ_n} has a dimension p_n ≥ 4 with δ ≤ ⌊(p_n−1)/2⌋; in particular d ≥ 4.* (For d ≤ 2 there is no such sequence, by Bourgain–Dyatlov and P402, Theorem 6.)

With these hypotheses the sentence follows from [E, Corollary 3] and Corollary 2.

**F2. 9.4(f). Minor.** The authors are Qian Peng and Peiwei Wu, not "J.-T. Peng and W. Wu". The description of their result is right (see 3(g)).

**F3. 9.4(b), credits incomplete. Minor.**
- The first essential gap beyond the line Re s=δ in higher dimensions is attributed to L. Stoyanov (Nonlinearity 24 (2011), 1089–1120) by both arXiv:2302.11708v3 and arXiv:2407.16699v3. The text names him only among the references for surfaces. (I have not read his paper.)
- J. Li, F. Naud and W. Pan, arXiv:1902.01103v1, extended the method of Bourgain and Dyatlov to Kleinian Schottky groups for d=2. This is not mentioned.
- The gap of Baker, Khalil and Sahlsten (their Corollary 1.22) needs Γ Zariski dense. The text says this only for Backus, Leng and Tao.

Proposed text: "*With it F. Naud proved an improvement for hyperbolic surfaces that depends on the surface, and L. Stoyanov extended this to higher dimensions (so the introductions of arXiv:2302.11708v3 and arXiv:2407.16699v3). J. Li, F. Naud and W. Pan, arXiv:1902.01103v1, extended the method of Bourgain and Dyatlov to Schottky groups with d=2; according to arXiv:2302.11708v3 the gain there depends on a further quantity of the group.*" In the sentence on arXiv:2407.16699v3 add "for Zariski dense Γ".

**F4. 9.4(d). Minor.** "the sum-product theorem of W. He" should read "of W. He and N. de Saxcé" (arXiv:1806.06375v3, Theorem 2.3), as in 1.1 and in [U, (Q3)].

**F5. 9.3(1). Minor.**
- "For d ≥ 4 and δ_Γ ≤ ⌊(d−1)/2⌋ the question is open, except for the groups of Corollary 2" overlooks groups whose limit set lies in a round p-sphere with p ≥ 4 and δ_Γ>⌊(p−1)/2⌋, for example d=5, p=4, 1<δ_Γ ≤ 2. For them the proof of [E, Corollary 3] gives i(Γ) ≥ e(Γ) ≥ e_*(p,δ_Γ)>0. Add: "*and for groups whose limit set is contained in a round p-sphere with δ_Γ>⌊(p−1)/2⌋ (proof of [E, Corollary 3])*".
- The list of the places where d=3 is used omits Section 2. In Step 3(b) of the proof of Proposition 6 a certain subspace has dimension d, and the argument needs that this is 3.

**F6. Wording. Cosmetic, no effect on a proof.**
- 6.5 and 7.4: Proposition 6 counts elements of Γ, but P counts words. The bridge is (4.3) (every element is the product of ≤ C weak words) together with #𝓑_h ≥ cτ^{-δ}. Say so.
- Before (7.7) three of the four error terms are listed. The fourth is ⟨η₁,Oη₂⟩=O(s²𝖬^{-2ε′}), which is also O(𝖬^{-2ε′}w₁²).
- 7.2: in Case 1 the word a₀ may be shorter than K. Then |p_{a₀}−X_{i₁}| ≤ C(τ+ϱ), and τ=𝖬^{-6} ≤ w^{12} is harmless.
- The letter κ denotes the number of 4.1 and also the parameter of Propositions 7 and 10 to 13.
- 8.2: S_t exists only for small t. For the finitely many other scales 2^{-j} use the order N of f. The constant C_f depends on f and on s; this is enough, since it is used only for F_max<∞.
- 8.1 quotes arXiv:1708.01200 without version. It is v1, and the statement is the only proposition of Section 6 there.
- 4.2: ψ_a ≥ 0 needs h ≥ 0. Theorem V: T₀ depends on Γ and on δ₀.

**F7. Line 3 and 1.1. Minor.** "This text uses [E], [U] and ALLDIM only at the places indicated there; the quoted parts are formulas …, counting …, and the proof of one growth proposition" and "*Sections 4 and 5 of [E] are not used*" are true for Theorem V only. Corollary 1 uses ALLDIM, Theorem D(b). Corollary 2 uses [U, Corollary 2(ii),(iii) and Lemma 7.1], and through them the main theorem of [U] and P402, Theorem 6. The sentence after Corollary 2 uses [E, Corollary 3], hence the main theorem of [E]. Add "*for the proof of Theorem V*" in both places.

## 3. Answers to the special questions

### (a) Proposition 19

*From words to the multilinear integral.* With A=(a₀,…,a_k) fixed, the b_h are independent and uniform on 𝓑_h, and X_h depends only on A and b_h. So the X_h are independent for fixed A. The passage from words to all (b_h) is legitimate: after two applications of the Cauchy–Schwarz inequality the integral in (6.4) is ∫∫|∫…|² ≥ 0, and α_𝐦, β_𝐦, which depend on the b_h, have disappeared. The sets Y_A, X_A depend only on A. In case (α) the letters e_i, j−K<i ≤ v, lie in a_k; in case (β) the letters with j−K<i ≤ j+K lie in a₀. This holds because N₀ ≥ 100(k+2)K.

*Errors.* All parts have length ≥ 6K, so (6.3) holds with the relative error O(τ), τ=M^{-6}. The phase has size M, so the phase error is O(M^{-5}).

*Non-concentration.* The measure on the side of x satisfies the ball condition by (1.4), with loss M^{ε_g}. The measure on the side of y′ satisfies the condition for affine lines by Lemma 17, with loss M^{ε_g+b₁}, and ε_g+b₁<ε₅^B. (3.3) holds with exponent κ₁ for ρ ≥ M^{-1}, since M^{-1}=τ^{1/6} is the smallest scale of Proposition 6. So the hypotheses of Proposition 12 hold in the transposed form.

*Small proportions.* Proposition 18 is used only through the absolute bound |𝓞_exc| ≤ CM^{-ω₁/5}. The set 𝓞^♯ has measure ≥ cΣ_Ar^{|A|δ}(π_A/2)M^{-2ω}, because (A,(b_h))↦𝐦 is injective, and 𝓞^♯ ⊂ 𝓞_exc. A proportion M^{-2ω} is therefore harmless as soon as 2ω<ω₁/5, and ω=ε̂ω₁/40 is far smaller. I re-derived the inclusion 𝓞^♯ ⊂ 𝓞: |O_𝐦e−n|_± ≤ Cϱ^{1−ε̂}, d(L_m,L) ≤ ϱ^{1−4ε̂}. I also re-derived the use of Proposition 18 at the relative time j−u∈[K,m]: L′∈H_w because ϱ^{1−ε″} ≤ w/4 and w^{ω₁} ≤ ϱ^{ω₁/2}. The final exponent is 6ω<ω₁/10.

### (b) Proposition 20

*Two applications.* Case 1: K′=⌈2b₁K⌉, w²𝖬∈[1,r^{-1}], and r^{-1} ≤ 𝖬^{ε′} since K′ε′ ≥ 1. Case 2b: K′=2K, w²𝖬=𝖬^{ε′}. (7.2) follows from (7.1). The last block a_k has length ≥ 6K′.

*Circles.* χ_{i,b}=0 means that (7.4) holds for all admissible pairs, so L_{i₁} and L_{i₂} may be chosen freely. The directions are transported by orthogonal matrices, so the errors only add up and no factor r^{-2} per step occurs. For (7.6) one needs one path that has the pair (X_{i₁},Y_{i₁}) of one path and the pair (X_{i₂},Y_{i₂}) of another one. It exists, because 𝒬 is the product 𝒬^-×_𝐦𝒬^+, X_{i₁} and Y_{i₂} depend only on 𝐦 (i₂−i₁ ≥ K), Y_{i₁} only on (y,l), and X_{i₂} only on R.

*Phase.* The four terms of ⟨ξ−ξ₀,O_𝐦(𝗎−𝗎₀)⟩ are ±s₁s₂ up to O(𝖬^{-2ε′}w₁²). After multiplication by 𝖬 the error is ≤ C𝖬^{-2ε′}·𝖬^{3ε′/2}=C𝖬^{-ε′/2}. The two separated terms may depend on 𝐦; they are absorbed by α and β. The sign disappears after the Cauchy–Schwarz inequality.

*Cells and factors.* There are ≤ C𝖬^{2ε′}·𝖬^{4ε′} cells and ≤ 4𝖬^{ω₁} pairs (L₁,L₂). Proposition 13 is used with k_A independent factors ζ_h=‖X_h‖ and with 𝖬 instead of M. Its hypotheses hold: P(|ζ_h−t| ≤ ρ) ≤ Cρ^{κ₁} for ρ ≥ 𝖬^{-1}=τ^{1/6}, and an interval of length ρ in s₁ has P_D-mass ≤ C𝖬^{ε₅^A/4}(ρ+s)^{δ₀} ≤ C𝖬^{ε₅^A/4}ρ^{δ₀/3}, because s ≤ 𝖬^{-1/3} ≤ ρ^{1/3}. The gains are 𝖬^{-ε_A/4} and, for sets D, D₂ of small mass, 𝖬^{-ε₅^A/4}. Both are ≤ 𝖬^{-100ε′}, and the numbers of cells and pairs cost at most C𝖬^{6ε′+ω₁}.

*Begin at time 0.* Then Y_i=(e₁⋯e_i)^{-1}(y) for i<K. At i=K the definition changes, which costs only Cϱ. *Begin at u+K.* In Case 2b the block starts at u+K, where the circles are known with precision ϱ^{1−ε′}; the times u ≤ i<u+K are not used. Both cases are covered by the same proof.

### (c) The statement (H)

*Source read:* C. Hadfield, arXiv:1708.01200v1 (3 August 2017), introduction and Section 6.
- *Statement.* For Γ ⊂ SO₀(1,n+1) discrete, convex cocompact, without elliptic elements, n ≥ 2, and λ₀∉−n/2−½N₀, the push-forward is an isomorphism from Res^j_{A,m}(λ₀)∩ker tr∩ker ∇_- onto Res^j_{Δ,m}(λ₀+n). The text quotes this correctly, with m=0, j=1, λ₀=s−n. It covers n=3 and every n=d for Corollary 2.
- *Normalisation.* The operator is Δ−s(n−s) with s=λ₀+n, as in the text. The excluded values s=n/2−½N₀ are real, so all s with Im s≠0 are covered.
- *Order of poles.* The principal part at s₀ consists of the terms (Δ−s₀(n−s₀))^{j−1}Π/(s(n−s)−s₀(n−s₀))^j with a finite-rank operator Π≠0, and Δ−s₀(n−s₀) is nilpotent on the image of Π. So Res¹≠0 at every pole of any order. j=1 is enough.
- *Poles.* These are the poles of the meromorphically continued resolvent, the same as in the definition of i(Γ) (s=d/2−iλ in [U]).
- *Orientation.* The source needs Γ ⊂ SO₀(1,n+1). The passage to the subgroup of index ≤ 2 in 8.5 and 9.1 is correct.

I also checked (H) by an independent argument (4.5).

### (d) Lemmas 22 and 23, proof of Theorem V

- *(8.2), (8.3).* Correct. Only paths contribute, all functions Φ_𝐞 vanish near g^{-1}(y), and g^{-1}(y)∈Λ, so every term is ≤ CF_max.
- *F_max.* It is finite, because f extends to C¹ (the series converges as δ−σ<1) and the functions |·−y|^{-2s}φ, φ∈𝒳_{y,2c₂}, are bounded in C¹ for fixed s. It is positive by the argument in the text.
- *Lemma 22* replaces points y₀ by averages over Λ and loses r^{2N₀(σ−δ)} ≤ T^{2ε}. *Lemma 23* loses r^{3N₀(σ−δ)} ≤ T^{3ε}. The change of base points costs a factor 1+O(|s|ϵ₁/T).
- *Replacement of f by numbers.* G=f(|·−z*|^{-2s}w_{e_n}) depends only on e_{2N₀},…,e_n. The error is O(rF_max), because g^{-1}(y) and z* are both within Cr/T of q_{R₀}. As i₂ ≤ 2N₀−1, G is a function of R. This is why N₀+1 letters are kept.
- *Phase.* The error terms are λ_𝐦+Tλ_𝐦² ≤ CT^{-1+4κ} ≤ Cr and CTr^{2N₀−K} ≤ Cr.
- *Trivial bound.* Σ_𝐞|(g^{-1})′(y)|^σ ≤ Cr^{n(σ−δ)} holds with C depending on Γ, N₀ and an upper bound for σ only. So it is uniform in s in the strip.
- *Order of choice.* δ₀, then the constants of 4.1 (each one depends only on earlier ones), then ε* and N₀, then ε(δ₀)=min(ε*,1/N₀)/6, then Γ with its constants, then T₀(Γ,δ₀). No constant is used before it is chosen.
- *Contradiction.* F_max ≤ CT^{5ε}(T^{-ε*}+T^{-1/N₀})F_max ≤ 2CT^{-ε}F_max with 0<F_max<∞. Correct.

### (e) Places where a constant may depend on Γ

| Place | Quantity | Effect |
|---|---|---|
| 1.1, 1.2 | general C, c; the ball B₀; λ_γ ≤ C | constants only |
| (1.3), (1.4) | C(K), C′, C₁, regularity constants of μ | constants only |
| (1.6), (1.7), Lemmas 1 to 4 | C, c, C₀, C₂ | constants only; exponents δ/3 ≥ δ₀/3 |
| Lemma 5 | C_F, c_F | constants only |
| Section 2 | C and the smallest scale in Proposition 6 | exponent δ/1080 ≥ κ₁ |
| Section 3 | C₀ in the hypotheses | only the threshold M₀(C₀) |
| 4.2, (4.2), (4.3) | C₁, c₂, C′, C₃, constants like C^{3N₀} | constants only; N₀ depends on δ₀ |
| 4.4 | number of classes | bounded by a number that depends on δ₀ only |
| Section 5 | C₄, C₅ | constants only |
| Section 6 | c₂/2 in place of c₁, bounds for t_A and ‖X_h‖ | constants only |
| Section 7 | C₆, bounds for ζ_h and σ_A | constants only |
| Section 8 | ϵ₁, C₃, C_f (on f and s), T₀(Γ,δ₀) | no exponent |

All exponents (κ₁, ε′, ω₁, ω, b_i, κ, 1/N₀, ε*, ε(δ₀)) are functions of δ₀. Where δ occurs in an exponent, it enters through δ ≥ δ₀ in the favourable direction. The regularity constant and the concentration near circles and spheres enter only T₀. So the words "depends only on δ₀" are justified. No genericity assumption (Zariski density, distance from circles or spheres) is used, stated or unstated; "T large" is the only smallness assumption, and it is stated.

### (f) Corollaries 1 and 2

*Corollary 1.* ALLDIM, Theorem D(b), gives for d=3 and every exact value 0<δ ≤ 1 groups without a uniform gain in the FUP. The passage to torsion-free subgroups by Selberg's lemma is right, since e(Γ) and δ_Γ depend only on Λ_Γ. The second half is Theorem V with δ₀=δ.

*Corollary 2.* If Λ_Γ lies in a 2-sphere, [U, Corollary 2(ii)] applies with min(δ₀,½); if δ_Γ ≥ 5/4, [U, Corollary 2(iii)] applies with p=3, η=1/4. The constants there do not depend on d. In the remaining case an element that is trivial on S lies in a compact group, so it is 1. The faithful action, the normalisation (∞∈S∖Λ_Γ), the data p_γ,q_γ∈R³, O_γ(R³)=R³ and the cut-off functions on R^d are all right. f may contain derivatives normal to R³; this does no harm, because Section 8 works with C¹-functions on R^d. All points that enter Proposition 16 are in R³. (H) holds for n=d.

*Sentences after Corollary 2.* See F1. "We do not know whether such a family exists for some d ≥ 4" is a fair statement.

### (g) Literature

| Statement of the text | Checked with | Result |
|---|---|---|
| Bourgain–Dyatlov: gain depends only on δ, d=1 | arXiv:1704.02909v2 (17 May 2017), Theorem 1, remarks, §1.1 | correct; for higher dimensions §1.1 there discusses only d=2 |
| Backus–Leng–Tao: Zariski dense, gain depends on δ, regularity and non-orthogonality | arXiv:2302.11708v3 (9 October 2023) | correct |
| Baker–Khalil–Sahlsten: dependence on (C,α), Remarks 1.10(2) and 1.23 | arXiv:2407.16699v3 (20 December 2024) | correct, numbering correct; "Zariski dense" missing (F3) |
| Peng–Wu | doi:10.5281/zenodo.25736469, v1.0.1 (29 December 2026), stored source | content correct (Theorems 1.1 and 1.3, reduction to the smallest sphere in §1.3); names wrong (F2) |
| Hadfield; Dyatlov–Faure–Guillarmou and the history there | arXiv:1708.01200v1; arXiv:1403.0256v2 (21 March 2015), end of the introduction | correct |
| He, sum-product | arXiv:1806.06375v3, as quoted in [U, (Q3)] | co-author missing (F4) |
| Cohen–Dyatlov, Soares, Cunningham | abstracts of arXiv:2609.30261v2, 2610.17276v1, 2609.28853v1 | descriptions agree |

*Is a uniform gap known for d=3?* I found none. Baker, Khalil and Sahlsten write that an improvement independent of the regularity constant "remains open in higher dimensions". My own search (nine queries to arXiv; OpenAlex answered three of five) found no gap for d=3 that depends only on δ. 9.3(2) is right: Peng and Wu show that no gain is common to all groups of a given dimension, and with Theorem V this forces ε(δ₀)→0 for δ₀→0.

*Is a sentence of Section 0 stronger than what is proved?* Only the sentence of F1, and the remark on sources of F7.

### (h) Attempts to break Theorem V

- *Fuchsian groups Γ ⊂ Isom(H²) ⊂ Isom(H⁴).* All times are pure, and the proof reduces to products of real numbers, as for d=1. If Γ is cocompact in Isom(H²), then δ=1, and every eigenvalue ¼+μ² of the surface gives resonances ½±iμ of Γ\H⁴. So there are infinitely many on Re s=δ−½. This is consistent and shows i(Γ) ≤ ½ for these groups.
- *Groups in a 2-sphere.* O_𝐦 preserves the plane of the sphere, so a line in it is never mapped to its normal. Consistent with d=2.
- *Groups near two linked circles K₁, K₂.* For g in the group of K₁ and x∈K₂ the factor |g′(x)| (round metric) is constant. A naive model with exactly constant factors would give resonances with Re s→δ for almost periodic T. For a fixed group it fails as T→∞, since the factor is constant only within distance about 1/T from K₂. If the words change between the two groups, some times are not pure and Case 2a applies; if they stay in one group for a long block, the gain is the one-dimensional one. If neither side of the bilinear form is near a line, then at worst both are near planes, and two planes in R³ are never orthogonal to each other, so there is cancellation. In R⁴ two planes can be orthogonal, and the case d ≥ 4 is open.
- *δ small.* The examples of Peng and Wu have a gain ≤ 4δ for d=3. This is consistent with ε(δ₀)→0.
- *Elementary groups* show that "non-elementary" (δ>0) is needed.
- *Numerics near linked circles:* Section 6. No evidence against the theorem.

## 4. Second derivations

I consider two steps most critical: the passage from Proposition 16 to resonances, because it rests on an external source, and Case 2b, because there the phase has size ϱ^{-2} while the circles are known only with precision ϱ^{1−ε′}.

### 4.1 Theorem V from Proposition 16 without (H)

**Setup.** Let Z=R³×[0,∞), h(z) the last coordinate, H⁴={h>0}, Λ ⊂ R³×{0}. For γ≠1 let γ(z)=p_γ+λ_γ(O_γ⊕1)J(z−q_γ), |γ′(z)|=λ_γ|z−q_γ|^{-2}, and |1′|=1. Then

(C1) |γz−γz′|²=|γ′(z)||γ′(z′)||z−z′|², h(γz)=|γ′(z)|h(z), |(γη)′(z)|=|γ′(ηz)||η′(z)|.

Fix T, r=T^{-1/N₀}, and S, ψ_a, w_a=ψ_a∘a as in 4.2, now as functions on Z (φ radial). So Ψ=Σ_aψ_a=1 where dist(z,Λ) ≤ r, the w_a have bounded gradients, and w_a=0 on B(q_a,4c₂). Let ℬ be the space of bounded Lipschitz functions on Z with ‖F‖=max(sup|F|,T^{-1}Lip F). For Re s>0

(C2) L_sF(z)=Σ_{a∈S}|a′(z)|^sw_a(z)F(az)

is a holomorphic family of bounded operators on ℬ. Let D_T={δ−1.01ε(δ₀)<Re s<δ+1, |Im s−T|<1} and σ=Re s. By the chain rule

(C3) L_s^mF(z)=Σ_{𝐟∈S^m}|g′(z)|^sW_𝐟(z)F(gz), g=f₁⋯f_m, W_𝐟(z)=∏_{i≤m}w_{f_i}(f_{i+1}⋯f_mz),

and only words 𝐟 contribute (as for (8.2)).

**Step 1 (trivial bounds).** For s∈D_T and m ≤ 4N₀+2

 sup|L_s^mF| ≤ Cr^{m(σ−δ)}sup|F|, T^{-1}Lip(L_s^mF) ≤ Cr^{m(σ−δ)}(sup|F|+r^mT^{-1}Lip F).

There are ≤ Cr^{-mδ} words, |g′| ≤ Cr^m on supp W_𝐟, the gradients of log|g′| and W_𝐟 are bounded there, and |s| ≤ 3T.

**Step 2 (the gain).** Let m=4N₀+1. Then sup|L_s^mF| ≤ Cr^{m(σ−δ)}(T^{-ε*}+r)‖F‖.

*Proof.* Write 𝐟=(𝐣,𝐞), where 𝐣 has k₀=N₀+1 letters and 𝐞 has n=3N₀ letters; j=∏𝐣, g=∏𝐞. Let z be fixed with W_𝐟(z)≠0.
1. |jgz−p_j|=λ_j/|gz−q_j| ≤ Cr/T, so F(jgz)=F(p_j)+O(r‖F‖).
2. W_𝐟(z)=w_{e_n}(z)∏_{i<m}w_{f_i}(p_{f_{i+1}})+O(r).
3. By (C1) |(jg)′(z)|=λ_j|(g^{-1})′(q_j)||z−g^{-1}(q_j)|^{-2}. Let B_j=Λ∩B(q_j,C′r^{k₀}). For y∈B_j we may replace q_j by y in the second factor, and g^{-1}(q_j) by q_{R₀}, R₀=e_{2N₀}⋯e_n, in the third one. The points move by ≤ Cr/T, so the s-th power changes by a factor 1+O(r).
4. Average over B_j. The B_j have mass ≥ cr^{k₀δ} and bounded overlap, so

 L_s^mF(z)=∫_ΛΣ_{𝐞:(y;𝐞) path}A(y,e₁)|(g^{-1})′(y)|^s∏_{i<n}w_{e_i}(p_{e_{i+1}})G_z(e_{2N₀},…,e_n)dμ(y)+O(r·r^{m(σ−δ)}‖F‖),

 A(y,e₁)=Σ_𝐣1[y∈B_j]μ(B_j)^{-1}λ_j^sF(p_j)∏_{i<k₀}w_{j_i}(p_{j_{i+1}})·w_{j_{k₀}}(p_{e₁}), |A| ≤ Cr^{k₀(σ−δ)}sup|F|,

 G_z=|z−q_{R₀}|^{-2s}w_{e_n}(z), |G_z| ≤ C.

 If A(y,e₁)≠0, then |p_{e₁}−q_{j_{k₀}}| ≥ 4c₂ and |y−q_{j_{k₀}}| ≤ Cr, so |y−p_{e₁}| ≥ c₂ and (y;𝐞) is a path.
5. This is the main term of (8.5) with A in the place of ϑ(y)φ_y(p_{e₁}) and G_z in the place of G. The computation of 8.4 (classes, 𝐞=(l,𝐦,R), y′=l^{-1}(y), the identity for |(g^{-1})′(y)|, the expansion of |y′−𝐦(x)|^{-2s}) applies word for word. It gives |α_𝐦| ≤ Cr^{(k₀+i₁)(σ−δ)}sup|F| and |β_𝐦| ≤ Cr^{(n−i₁)σ−(n−i₂)δ}. So the class 𝒬 contributes ≤ Cr^{(k₀+n)(σ−δ)}(𝒮(𝒬;i₁,i₂)+r)sup|F|, and k₀+n=m. The condition |Im s−T|<1 instead of Im s=T changes the phase by O(λ_𝐦). Now use Proposition 16. ∎

**Step 3.** By Steps 1 and 2, applied to L_s·L_s^{4N₀+1},

 ‖L_s^{4N₀+2}F‖ ≤ CT^{(4+2/N₀)·1.01ε(δ₀)}(T^{-ε*}+T^{-1/N₀})‖F‖ ≤ ½‖F‖ for T ≥ T₀(Γ,δ₀),

because (4+2/N₀)·1.01ε(δ₀) ≤ 5ε(δ₀) and ε(δ₀)=min(ε*,1/N₀)/6. So 1−L_s is invertible on ℬ, and its inverse is holomorphic in s∈D_T.

**Step 4.** For Re s>δ and z∈H⁴ let P_sF(z)=Σ_{γ∈Γ}|γ′(z)|^sF(γz). By the chain rule P_s(L_sF)=P_s(ΨF), hence

(C4) P_s((1−L_s)F)=P_s((1−Ψ)F)=:Q_sF.

The sum Q_sF(z) has only finitely many terms, locally uniformly in z, since γz→Λ and 1−Ψ=0 near Λ. So Q_s is defined for all s and preserves holomorphy in s.

**Step 5.** The resolvent kernel of H⁴ is G_s(ρ)=c·2^{-s}Γ(s)(cosh ρ)^{-s}𝐅(s/2,(s+1)/2;s−½;(cosh ρ)^{-2}), 𝐅=₂F₁/Γ(third parameter). It is holomorphic for Re s>0, ρ>0. Let χ₀ be a smooth cut-off, 0 on [0,1] and 1 on [2,∞), and F_{s,w}(ζ)=χ₀(dist(ζ,w))h(ζ)^{-s}G_s(dist(ζ,w)). As cosh dist(ζ,w)=(|x_ζ−x_w|²+h_ζ²+h_w²)/(2h_ζh_w), the function F_{s,w} is smooth up to h=0, lies in ℬ and is holomorphic in s. By (C1) and (C4), for s∈D_T with Re s>δ,

 R(s;z,w)=Σ_γG_s(dist(γz,w))=Σ_γ(1−χ₀(dist(γz,w)))G_s(dist(γz,w))+h(z)^s(Q_s(1−L_s)^{-1}F_{s,w})(z).

The first sum is finite, and the second term is holomorphic in all of D_T. So for z∉Γw the kernel of R(s) is holomorphic in D_T. The coefficients of the principal part at a pole have smooth kernels, so there is no pole in D_T for T ≥ T₀. For Im s<0 use complex conjugation. ∎

This proof uses Sections 4.2 to 4.5, the phase computation of 8.4 and Proposition 16. It does not use (H), Lemmas 21 and 22, the extension of f to C¹, F_max, or orientation. With z∈R^d×[0,∞) and all other points in R³ it also proves Corollary 2 in its main case. The loss T^{5ε} is the same as in the text. *It confirms Section 8 independently and could replace 8.1 to 8.3.*

### 4.2 The circles in Proposition 20: (7.5) by invariance of angles

Let C_i be the circle that belongs to L_i°; it passes through x^i and Y_i. The circles C_i and e_{i+1}(C_{i+1}) both pass through x^i=e_{i+1}(x^{i+1}), and by (7.4) and Lemma 4(b) their angle there is ≤ Cw₁. Möbius maps preserve angles at common points. We apply e_{i₁+1}⋯e_i, which maps x^i to x^{i₁}, and add up: the angle at x^{i₁}=𝐦(X_{i₂}) between C_{i₁} and 𝐦(C_{i₂}) is at most the sum of the angles at x^i between C_i and e_{i+1}(C_{i+1}), i₁ ≤ i<i₂, so ≤ CN₀w₁. The circle C_{i₂} passes through Y_{i₂}, which is within Cϱ of q_𝐦=𝐦^{-1}(∞). So 𝐦(C_{i₂}) has, at the distance ≤ Cλ_𝐦 from p_𝐦, the direction O_𝐦dir(L_{i₂}°,Y_{i₂}) up to O(ϱ). This is (7.5). No norm of a matrix on R⁵ enters, except in the comparison of neighbouring times, where it costs r^{-2}w ≤ w₁.

### 4.3 The phase in Proposition 20: why the error is w₁² and not w₁

For y₀,y′ on a circle through p the vector a=J(y′−p)−J(y₀−p) is parallel to the tangent of the circle at p, because the inversion maps the circle to a line of this direction. In the same way b=J(x−q)−J(x₀−q) is parallel to the tangent at q for a circle through q. If O_𝐦 maps the second direction to the first one up to the angle θ=O(w₁), then ⟨a,O_𝐦b⟩=±|a||b|cos θ=±|a||b|(1+O(w₁²)), and |a||b| ≤ C𝖬^{-2ε′} in a cell. In Proposition 20 the points are only within s of the circles. So a and b have normal components of length ≤ s𝖬^{-2ε′} and ≤ Cs. Each of them meets either a tangential vector, to which it is orthogonal up to the angle O(w₁), or the other normal component. They contribute O(𝖬^{-2ε′}(w₁s+s²)), and s ≤ w₁. This is (7.7). In Case 2b an error of the first order in w₁ would give the phase error 𝖬^{1−2ε′}w₁, which is large. So the quadratic error is necessary, and the proof has it.

### 4.4 The end of the proof of Proposition 19 by Chebyshev's inequality

By (6.7) the thick A with π_A>M^{-7ω} have total weight ≤ CM^{9ω−ω₁/5} ≤ CM^{-ω₁/10}. For the other thick A, (6.6) gives 𝒥_A ≤ M^{-ε₆^B}+M^{-3ωβ}. So 𝒮(𝒬;u,v) ≤ C(M^{-5}+M^{-ε_g}+M^{-ε₆^B/4}+M^{-3ωβ/4}+M^{-ω₁/10}), without Hölder's inequality.

### 4.5 A direct argument for (H), any n and any order of the pole

Let s₀∉R be a pole of order N ≥ 1 of R(s) on X=Γ\H^{n+1}, and A_N≠0 the coefficient of (s−s₀)^{-N}. Then (Δ−s₀(n−s₀))A_N=0. Choose ψ∈C_c^∞(X) with u=A_Nψ≠0. As R(s)ψ∈ρ^sC^∞(X̄), u∈ρ^{s₀}C^∞(X̄). The lift ũ to the ball is a Γ-invariant eigenfunction of moderate growth. For non-real s₀ it is therefore the Poisson transform of a unique distribution, ũ(x)=ω(P(x,·)^{s₀}) (theorem of Oshima–Sekiguchi and van den Ban–Schlichtkrull, as quoted in arXiv:1403.0256v2). In the asymptotic expansion of a Poisson transform the term (1−|x|)^{n−s₀} has the coefficient c(s₀)ω with c(s₀)=const·Γ(s₀−n/2)/Γ(s₀)≠0. Near Sⁿ∖Λ only powers s₀+k occur, and 2s₀−n∉Z. So ω=0 on Sⁿ∖Λ. This is (H), without an assumption on orientation.

## 5. Use of Sections 1 to 5

| Used | Where | Hypotheses checked |
|---|---|---|
| Proposition 6 | 6.5, 7.4 | c₁=c₂/2; the points q_{a_{h−1}}, p_{a_h} are in B₀; scales ≥ τ^{1/6}; #𝓑_h ≥ cτ^{-δ} |
| Proposition 12 | 6.5 | transposed form, η=ω₁/2, κ=κ₁, k=k_B; (3.3), (3.4) as in 3(a) |
| Proposition 13 | 7.4 | η=δ₀/3, κ=κ₁, k=k_A, 𝖬 for M |
| Lemma 17 | 6.5 | change of base point from p_𝐤 to p_{a₀} costs Cϱ |
| Proposition 18 | 6.6 | m=N₀−K, weak words, n̂∈𝔑(𝐤), L∈𝔏, time j−u∈[K,m] |
| Lemma 15 | proof of Proposition 16 | negligible classes only |
| (4.5), (4.6) | 6, 7, 8.4 | support conditions with C₃=C′ of (4.3), fixed before T |

Outside my task I re-derived Lemmas 1 to 5, 8, 9, 14, 15, 17 and Propositions 6, 10 to 13 and 18, and found no error. For Proposition 7 I read the whole proof of [E, Proposition 1]: the ball condition is used there only in Step 4 for one claim, and that claim follows from the condition on affine subspaces, as the text says. I did not re-derive [U, Proposition 3.1] or the quoted sum-product, Balog–Szemerédi–Gowers and Plünnecke–Ruzsa theorems. I leave the verdict on Sections 1 to 5 to the audits A and B.

## 6. Numerical checks

These are a protection against misprints and attempts to find counterexamples. They are not part of any proof.

The scripts are in `checks/gap-dimension-three-audit-c`.

*Identities* (own scripts check_c.py, check_c2.py, 60 digits): (1.5), (8.1)-type equivariance, the formulas for |(g^{-1})′(y)| and |y′−𝐦(x)|² in 8.4 and those of 4.1, errors ≤ 3·10^{-61}. The phase error in 8.4 divided by λ_𝐦+Tλ_𝐦² is about 0.08 for T=10⁴,10⁶,10⁸. The error in (6.3) is about 10τ relative to the norm of the product. The error in (7.5) divided by w₁ is 0.6, 0.7 and 5.2 for chains of 5, 20 and 60 letters of size 10^{-3}, so there is no factor r^{-2} per step. The error in (7.7) divided by 𝖬^{-2ε′}w₁² is about 1.

*(C4)* for a Schottky group in Isom(H⁴), δ≈0.43, 42 letters (check_c3.py): both sides agree to about 4·10^{-16}.

*Author's script* check_d3.py: largest error 8.8·10^{-10}; the statement in 9.5 is confirmed.

*Groups near two linked circles* (linked*.py). Free products of two Schottky groups, one along each of two linked round circles, all generators with displacement D. "Gain" is −log(spectral radius of L_{δ+iT}), divided by the Lyapunov exponent, with functions constant on cylinders, in floating-point arithmetic.

| Group | Range of T | Smallest gain found |
|---|---|---|
| D=6, 16 letters, δ≈0.53 | T<2^8; 2^8 to 2^{20} | 0.04; 0.158 |
| D=8, 40 letters, δ≈0.54 | T<2^{10}; 2^{11} to 2^{22} | 0.08; 0.174 |
| D=10, 112 letters, δ≈0.56 | T<2^{12}; 2^{14} to 2^{22} | 0.08; 0.19 |
| D=10, 16 letters in symmetric position, δ≈0.29, T chosen as almost periods | 10² to 10^{3.5}; 10⁵ to 10^{7.5}; 10⁸ to 10^{10.5} | 0.0001; 0.0004; 0.033 |
| Semigroup of all products a_ib_i with a_i, b_i along the two circles (no group, no pure times), D=4, δ≈0.62 | T<2^4; 2^6 to 2^{20} | 0.0001; 0.278 |

In the line with almost periods T is chosen so that T log cosh D, T log 2 and T log(1+√½) are close to 2πZ. There are frequencies with almost no gain (≤ 0.004) far beyond e^D=2.2·10⁴; the largest one found is T≈1.4·10⁷. For T ≥ 10⁸ all samples have a gain ≥ 0.03, and the medians are 0.11 to 0.13. This agrees with 9.3(3) (T₀(Γ) is not uniform), and I see no evidence against Theorem V.

## 7. Limits of this audit

- Sections 1 to 5 are taken as given for the verdicts.
- Zenodo answered HTTP 429. I read Peng–Wu from the stored source of version 1.0.1 and its DataCite record, not from the live page. OpenAlex refused two of five queries.
- Stoyanov's paper was not read. Of arXiv:1902.01103v1, 2609.30261v2, 2610.17276v1 and 2609.28853v1 I read only the abstracts.
- I looked for corrections of the author after I had formed my opinion; there were none. I read no other report on this text.
