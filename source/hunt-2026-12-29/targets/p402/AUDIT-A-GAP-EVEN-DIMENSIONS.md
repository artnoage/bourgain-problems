*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-EVEN-DIMENSIONS.md` (Sections 1 and 2). [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, OBS is `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`, all in this folder. The findings A1 to A9 are corrected in the published version, A10 to A12 are added as remarks (at the beginning of Section 2, after (2.9) and in 0.2), and the list named in A13 is no longer cited. The text now names the derivations in Section 4. sha256 of the original report: 8ac6efc71d2c953929bc4a367d40837247588e634abe1ebf85bc5552ec9f7466.*

# Audit A of `NOTE-GAP-EVEN-DIMENSIONS.md`: Sections 1 and 2

**Object.** The first version of `NOTE-GAP-EVEN-DIMENSIONS.md`, sha256 3bb30edf…9499e. "Part A" means its Sections 1 and 2. The notes that the text uses have the sha256 values that it quotes.

## 1. Verdict

**Part A as a whole: VALID WITH MINOR FIXES.** I re-derived every statement of Sections 1 and 2 line by line, for every p ≥ 1 (Section 1) and every d ≥ 1 (Section 2). I found no gap and no false step. Three small corrections are needed: a missing sentence (A1), a wrong reference (A2), and a hypothesis that is not checked where it is used (A3). They change no statement, no exponent and no constant.

| Statement | Verdict |
|---|---|
| (1.1) from [C, Lemma 1]; (1.2); (1.3) | VALID |
| Lemma 1.1 (a)–(d) | VALID |
| Reflection lemma in 1.3 (= [O, Lemma 4]) | VALID |
| Lemma 1.2 | VALID |
| (1.7) | VALID |
| Lemma 1.3 | VALID WITH MINOR FIXES (A3, only part (c)) |
| Lemma 1.4 | VALID |
| Lemma 1.5 | VALID |
| Lemma 1.6 | VALID |
| Lemma 2.2 | VALID |
| Lemma 2.3 | VALID |
| (2.5), (2.6) | VALID |
| Lemma 2.4 | VALID |
| Theorem 2.1 | VALID WITH MINOR FIXES (A1, A2) |
| **Part A** | **VALID WITH MINOR FIXES** |

Sections 1 and 2 contain no proposition and no corollary. For the two critical steps I give second derivations (Section 4): Lemma 1.2 in every dimension, and a different, shorter proof of Lemma 2.4.

## 2. Findings

*Minor* means: the text should be corrected, but the result is not affected. *Cosmetic* means: optional.

**A1 (2.4, proof of Theorem 2.1; minor, missing sentence).** Lemma 2.2 is applied a second time with ν^♮ in the role of P, but ν^♮ lives on ξ₁+B, that is on a ball of radius C(C₀,k), not on B(0,C₀). In the use of Lemma 2.4 the combined factor has its norm in [C₀^{-k},C₀^k], not in [C₀^{-1},C₀]; the text comments only on (2.1) for this factor. This is harmless, because the lemmas hold for every C₀ with exponents independent of C₀. (In [E, Section 3] the same remark is made explicitly; here it is missing.) *Insert after "let ε₅ be half of the smallest of the three numbers.":* "Below, Lemmas 2.2–2.4 are applied with a constant C₀′=C₀′(C₀,k) in the place of C₀: ν^♮ lives on a ball of radius C(C₀,k), and a product of several X_j has its norm in [C₀^{-k},C₀^k]. This is allowed, because k₁, ℓ, e, ε₅, ε₆ do not depend on C₀; only M₀ changes."

**A2 (sentence after Theorem 2.1; minor, wrong reference).** "up to its Step 3" is not correct: Step 3 of the proof of Lemma 2.2 also uses the beginning of Step 4 of [E, Proposition 1] (the set 𝒫). The header and 8.3(c) say correctly "Steps 1–4". *Corrected text:* "The proof uses Steps 1–3 and the beginning of Step 4 of the proof of [E, Proposition 1]; the rest is new."

**A3 (Lemma 1.3(c) and its use in Lemma 4.1; minor, hypothesis not checked).** 1.3(c) assumes r^{-2} ≤ w^{-1/100}. The proof of Lemma 4.1 uses 1.3(c) without checking this. It is true by (3.1). Moreover S and r appear in 1.3(c) before they are introduced (3.1, 3.2). *Corrected text in 1.3(c):* "Let S be the set of letters and r their size, as in [D3, 4.2] (see 3.1 and 3.2); let e ∈ S and r^{-2} ≤ w^{-1/100}." *Add in the proof of Lemma 4.1:* "(Lemma 1.3(c) applies: by (3.1) r^{-1000d} ≤ 𝗁^{-1} ≤ w^{-ω₁/10⁴}, so r^{-2} ≤ w^{-1/100}.)"

**A4 ((2.3); cosmetic).** "ν_j^♭(□_m) ≈ q" is stated, but [E, (2.5)] states only "⪆ q". The upper bound is true (𝖠′ comes from one level set) and is not used. *Write* "⪆ q".

**A5 (Lemma 1.1(d); cosmetic).** The proof of 5.7(a) needs 1.1(d) for planes that are orthogonal up to ½+Cw², since Π_i is defined only up to an error. *Write in 1.1(d)* "⊥ up to ¾"; the proof works for every fixed number <1.

**A6 (Lemma 2.4; cosmetic).** The letter C is at the same time the fixed radius of the truncation (in Z(Y), K^{(0)}, Z_i) and a changing constant. *Add at the start of the proof:* "In the definitions of Z(Y), K^{(0)} and Z_i, B(0,C) is one fixed ball B(0,R₀), R₀=R₀(C₀,ℓ,d), with |G_iζ|,|Y_iu| ≤ R₀/4 for ζ ∈ B, u ∈ B̃."

**A7 (Lemmas 1.4, 1.5; cosmetic).** The numerical factors do not follow from (1.8) alone if 𝗁 is close to 1. They follow from (1.8) and the smallness of w, which 1.5 assumes. *Add:* "(w^{2ω₁}=w^{0.4ω₁}w^{1.6ω₁} ≤ w^{0.4ω₁}𝗁^{16000} ≤ 𝗁^{4000}/16 for small w; similarly in 1.5)".

**A8 (Lemma 1.2; cosmetic).** C₀ depends on c₁, d and B₀, not only on c₁.

**A9 (sentence after Theorem 2.1; cosmetic).** "*exactly* orthogonal, on the scale of the uncertainty principle": (2.2) has M^{-1+ε}, not M^{-1}. *Write* "orthogonal on the scale of the uncertainty principle, up to a factor M^ε".

**A10 (notation; cosmetic).** β is an exponent in Section 1 and a bilinear form in Lemma 2.4. A is 2+⌈(d+2)/ε⌉ in Lemma 2.4 and (5/4)^{25} in 3.1. K is a convex set in 2.3 and a length in 3.1.

**A11 (Lemma 2.4 and (2.6); remark).** The forced step ("If m=0, we do one more step") and the first half of (2.9), |Z_i| ≤ C|Z_{i+1}|, are correct, but they are not used later: the stable step needs only cϱ^d ≤ |Z_i| ≤ C. Both can be deleted. The proof of (2.6) gives (L+1)^{d−1}; the stated (L+1)^{d+1} is weaker and correct.

**A12 (0.2; remark).** "This holds without any condition on μ" is true of Theorem 2.1 for ν and P. The application also needs (2.1), which comes from [C, Proposition 3] and uses δ ≥ β.

**A13 (8.5, item 4; remark).** A list of corrections of the author to `NOTE-GAP-DIMENSION-FOUR.md` is cited, but it was not among the files that I received.

## 3. The critical points

**(a) The hypothesis (1.1).** C may depend on Γ, because C enters only through "w small" and T₀(Γ). It must not depend on the subspace or on the radius, and it does not. [C, Lemma 1] with j=p−1 gives one constant for all subspaces of dimension ≤ p+1 and all 0<ϵ ≤ 1. Either the set S₁^{[ϵ]} lies in a ball of radius Cϵ^{1/8} (this covers small and degenerate spheres), or it lies in the Cϵ^{3/4}-neighbourhood of a round sphere of dimension ≤ p−1; planes are spheres through ∞. The exponent there is α/8 for every α<α_{p−1}(Γ); with 8α₀/9<α<α₀ this gives α/8>α₀/9=β. Every set called negligible through (1.1) lies near a subspace of dimension ≤ p+1: in 1.3 and 1.6 (p+1), 4.2(iii) and 4.3 (p+1), 5.1(i) (j+1 ≤ p+1), 5.7(a) (2). Larger subspaces occur only through (1.7), with dimension ≤ p+2 and a free pair.

**(b) Lemma 1.1.** The matrix of (𝐯(y),D_yh_1,…,D_yh_d,𝐨) has determinant ±1, so the condition number is bounded. The proof works for all 1 ≤ j<d, in particular j=p, p+1, p+2; the last case, n^⊥ in 4.2(iii), needs p+2<2p+2, true for p ≥ 1. (c) S₁=L∩f^⊥ depends only on L and B, and the error is ≤ 3ϵ/σ₀ with σ₀ ≥ c′σ; so small angles are covered. (d) At least p+1 singular values are ≥ c by the min-max principle, so dim S₁=2. If singular values coincide, a fixed choice is enough.

**(c) Lemma 1.2.** The list of cases is complete in every dimension; no additional case exists in R^6. A second principal angle between N and N₂ with a sine >ϵ excludes (1.4) (4.1 below). If the largest singular value g is multiple, then ϵ ≥ g and (i) of the reflection lemma is trivial. The circles and spheres depend only on y,y′,N,N′. The uses have admissible sizes: 4.2 (ϵ=2w⁶, ς=w, ϵ₁ ≤ Cw²) and 5.6 (ϵ=4w^{25}, ς=w, ϵ₁ ≤ w^{11}).

**(d) Lemmas 1.3–1.6.** All exponents are correct.
- 1.3: β/4>2ω₁; 4β/15−1001ω₁>β/10; Cr^{-2}w^{3/4} ≤ w^{7/10}.
- 1.4: 3w⁵ and 3w^{3/2} are ≤ w/2; 4𝗁^{-4000}w^{2ω₁} ≤ w^{ω₁}.
- 1.5: 3ϵ^{1/2} ≤ 3w⁴ and 3ϵ^{3/20} ≤ 3w^{6/5} are ≤ w/2.
- 1.6: w^{-ω₁}=(w⁺)^{-5ω₁/4} and 2−5/4=3/4.

The counting of [D3, Lemma 3(b)] is used for a measure of total mass ≤ 1. So it applies to μ×μ, and to its restriction to the free pairs, which is a Borel set because H_w is compact. The proofs of 1.3–1.6 use no frames of p+1 points. These enter first in 5.1, where the facts (i) and (ii) follow correctly from (1.1) and from the Gram–Schmidt process. The second condition in (1.6) guarantees that every sphere of H_w has a well-defined direction at each of its points. This is used in 4.2, where the value of 𝗍_i at y_i is a function of y_i alone.

**(e) Lemma 2.2.** I compared it with Steps 1–4 of [E, Proposition 1]. Steps 1–3 there use the non-concentration of ν₀ only for bounds of N(𝖠∩B(x,r)), which are not needed here. The second half of Step 4 there does need it; here it is replaced by the greedy choice. *Order of the constants:* ε₀=ε₁/(4d), then s and ε₄ from (T6), ε₅=ε₄, then ε₃, k₁, and ε₆ with 2^{k₁}ε₆<ε₃/k₁. Nothing is used before it is chosen. *Greedy choice:* r₁ ≥ r₂ ≥ ⋯, |y₁∧⋯∧y_{p′}|=∏r_i and |⟨a−b,e_i⟩| ≤ r_i are correct, also for p′=0. *Descent:* the total loss is ≤ ϱ^{-ε₃}.

**(f) Lemma 2.3.** The norm of the kernel in (z_i,t_l) is ≤ C·min((r_is_l)^{1/2},(M|h_{il}|)^{-1/2}). The other coordinates are treated with the Cauchy–Schwarz inequality, and nothing in the argument compares the side lengths. Sides of length ϱ do no harm because of the smoothing at the scale ϱ.

**(g) Lemma 2.4.** The construction is correct.
- *Number of steps and probabilities.* There are at most (d+1)/ε+1 inner steps; A=2+⌈(d+2)/ε⌉ leaves the factor ϱ^{-a_{i+1}/ε} for the constants. The forced step (m ≥ 1) is correct, but superfluous (A11).
- *Stable step.* It exists because ℓε₃ ≥ 2d+2. (2.10) uses dε ≤ ε₃/40, which holds.
- *Two different norms.* a_{i+1}+ε₅ ≤ 1.5κε₃<3κε₃, so 𝖦_i contains g,g′ with |‖g‖−‖g′‖| ≥ ϱ^{3ε₃}.
- *Final exponent.* Z\* costs (9d+12)ε₃ ≤ (10d+13)ε₃, e_i ≤ (4d+8)ε₃, and (14d+21)/(40(d+1))<1.
- *Independence.* 𝒢_i depends on X₁,…,X_i and 𝒴_i on X_{i+1},…,X_ℓ; the probability is ≥ ϱ^{2a₀} ≥ ϱ^{κε₃} ≥ ϱ^{ε′}.

**(h) The end of the proof (2.4).** The transposition and the order of the factors are right. k−i ≥ k₁^{(2)}+ℓ+1 leaves enough factors. The comparison is ϱ^{2e₂} against C′ϱ^{2.5e₂}, and ϱ^{1−7e₂} ≤ ϱ^{1−e} with e=10e₂. Combining factors costs a constant in (2.1), which is absorbed because ε₅ is half of the minimum. There is no circular choice: k₁, ℓ, e, ε₅, ε₆ do not depend on k or C₀. The three final events depend on disjoint groups of factors, and their joint probability is ≥ ϱ^{3ω/4}/16 ≥ M^{-ω}. The tests of Theorem 2.1 are in Section 5.

## 4. Second derivations

### 4.1 Lemma 1.2

*The chart.* Put y at ∞ by z=J(x−y). The derivative of this map at x is |x−y|^{-2}R_{x−y}, so 𝕊(y,x;U) becomes the affine plane z+U. Let z₂=J(y′−y), N₂=R_{y′−y}N′, e=(z−z₂)/|z−z₂|. The l-sphere through y′ and x with the direction N′ at y′ becomes the l-sphere through z₂ and z with the tangent space N₂ at z₂. Its tangent space at z is R_eN₂. So (1.4) says d(R_eN,N₂) ≤ ϵ.

*Exact case (ϵ=0).* Let R_eN=N₂.
- If N=N₂, then R_ew−w=−2⟨w,e⟩e ∈ N for w ∈ N, so e ∈ N or e ⊥ N. Then z−z₂ ∈ N or N^⊥: these are cases (ii) and (iii).
- If N≠N₂, then N∩e^⊥ ⊂ N∩N₂, because R_e fixes e^⊥. So M:=N∩N₂ has dimension l−1, M=N∩e^⊥, N=M⊕Rv₁, N₂=M⊕Rv₂ with unit vectors v₁,v₂ ⊥ M, and R_ev₁=±v₂. So e is parallel to v₁+v₂ or v₁−v₂, and z lies on one of two lines through z₂: case (i).
- If N≠N₂ and dim N∩N₂<l−1, there is no solution.

*Quantitatively.* Let g=d(N,N₂)=sin θ, P_Ne=ae₁, P_{N^⊥}e=be₂, a=cos φ, b=sin φ, 0 ≤ φ ≤ π/2. The matrix P_{N^⊥}P_{R_eN}=−2ab e₂(R_ee₁)^T has rank ≤ 1, and it differs from P_{N^⊥}P_{N₂} by ≤ ϵ. By Weyl's inequality |2ab−g| ≤ ϵ, and the second singular value of P_{N^⊥}P_{N₂} is ≤ ϵ.
1. If g<ϵ^{1/2}, then min(a,b) ≤ √2·ab ≤ √2ϵ^{1/2}: case (ii) or (iii).
2. If g ≥ ϵ^{1/2} and ϵ<¼, then ϵ<g/2 and the largest singular value is simple. For w ∈ N, |P_{N₂^⊥}(w−2⟨w,e⟩e)| ≤ ϵ|w|. So P_{N₂^⊥}|\_N is within ϵ of a rank-one map w ↦ ⟨w,e₁⟩q, and its top singular vector v₁ ∈ N is within ϵ/g of Re₁. In the same way the top singular vector u₂ ∈ N^⊥ of P_{N₂}|\_{N^⊥} is within ϵ/g of Re₂, and the top singular vector v₂ ∈ N₂ of P_{N^⊥}|\_{N₂} is within 2ϵ/g of R·R_ee₁.
3. Now sin 2φ=2ab=sin θ+O(ϵ) and |cos 2φ|=|⟨e₁,R_ee₁⟩|=|⟨v₁,v₂⟩|+O(ϵ/g)=cos θ+O(ϵ/g). So φ is within Cϵ/g of θ/2 or π/2−θ/2. Hence e is within Cϵ/g of one of the four lines R(cos(θ/2)v₁±sin(θ/2)u₂), R(sin(θ/2)v₁±cos(θ/2)u₂), which depend only on N and N₂.
4. As |z−z₂| ≤ Cς^{-1}, (1.5) gives (ii) or (iii) in case 1 and (i) in case 2, with the same ϵ₁=C₀ϵ^{1/2}ς^{-1}. The additional claims in (ii) and (iii) follow as in the text. ∎

This holds for all 1 ≤ l<d. So p=2 is not different from p=1 at this place.

### 4.2 Lemma 2.4 without the matrices c_i and without the inner loop

*Notation.* A word is (s,t), s=(x₁,…,x_i), t=(x_{i+1},…,x_ℓ). Let G(s)=(x₁⋯x_i)^T, Y(t)=x_{i+1}⋯x_ℓ, and Z(Y)={|z| ≤ R₀: |⟨z,Yu⟩| ≤ ϱ for u ∈ B̃} with a large fixed radius R₀. Let ε₃=ε′/(4d+4), ℓ=⌈(d+1)/ε₃⌉, e>0 with 8·4^ℓe ≤ κε₃, ε₅ ≤ κε₃, a_i=2·4^ie. Let 𝓔 be the event of the hypothesis, P(𝓔) ≥ ϱ^e.

1. *Regular event.* Let η=ϱ^e/(2(ℓ+1)). For i=0,…,ℓ, again and again, remove from 𝓔 all words (s,t) for which the fibre over t has mass <η. For each i every tail t is removed at most once, so the total loss is ≤ (ℓ+1)η=½ϱ^e. The limit 𝓔′ (after countably many rounds) has P(𝓔′) ≥ ½ϱ^e, and every non-empty fibre 𝓔′\_t has mass ≥ η. Let 𝒯_i={t: 𝓔′\_t≠∅}. Then P(𝒯_i) ≥ ½ϱ^e, and (x_{i+1},t′) ∈ 𝒯_i implies t′ ∈ 𝒯_{i+1}.
2. *Bodies.* For T ⊂ 𝒯_i let K(T)=∩_{t ∈ T}Z(Y(t)), and v_i=sup{|K(T)|: T ⊂ 𝒯_i, P(T) ≥ ϱ^{a_i}}. All K(T) contain B(0,cϱ), so v_i ∈ [cϱ^d,C].
3. *Stable level.* As ℓε₃ ≥ d+1, there is i<ℓ with v_{i+1} ≤ ϱ^{-ε₃}v_i. Fix it, and choose T ⊂ 𝒯_i with P(T) ≥ ϱ^{a_i} and |Z| ≥ ½v_i, Z=K(T).
4. *Two values of one factor.* Write g=x_{i+1}^T. The set 𝓕 of all (s,g,t′) with (g^T,t′) ∈ T and (s,g^T,t′) ∈ 𝓔′ has probability ≥ ϑ:=ηϱ^{a_i}. For independent s,g,g′ let R=R(s,g,g′)={t′: (s,g,t′),(s,g′,t′) ∈ 𝓕}. By the Cauchy–Schwarz inequality E P(R) ≥ ϑ², so P(R) ≥ ½ϑ² with probability ≥ ½ϑ². Here ½ϑ² ≥ ϱ^{a_{i+1}}, because 2e+2a_i ≤ 3a_i<a_{i+1}. By (2.1) |‖g‖−‖g′‖| ≤ ρ₁:=ϱ^{3ε₃} has probability ≤ ϱ^{3κε₃−ε₅}<¼ϑ². So the set S₀ of all s, for which there are g,g′ with P(R) ≥ ½ϑ² and |‖g‖−‖g′‖|>ρ₁, has P(S₀) ≥ ¼ϑ².
5. *Elimination of β.* Let s ∈ S₀ with such g,g′. As R ⊂ 𝒯_{i+1}, K=K(R) has |K| ≤ v_{i+1} ≤ 2ϱ^{-ε₃}|Z|. Subtract the hypotheses for (s,g^T,t′) and (s,g′^T,t′): β cancels, and (g−g′)G(s)B ⊂ 2ϱ^{-e}K. By the definition of Z also gZ,g′Z ⊂ C₀K, and by (2.5) g^{-1}K ⊂ Cϱ^{-ε₃}Z. So h=g^{-1}g′ satisfies hZ ⊂ Cϱ^{-ε₃}Z, |1−‖h‖| ≥ ρ₁/C₀ and (1−h)G(s)B ⊂ Cϱ^{-e−ε₃}Z. By (2.6) G(s)B ⊂ ϱ^{-(4d+3)ε₃}Z.
6. *End.* For s ∈ S₀ and t ∈ T we have Z ⊂ Z(Y(t)), so |⟨G(s)ζ,Y(t)u⟩| ≤ ϱ^{1−(4d+3)ε₃} ≤ ϱ^{1−ε′} for ζ ∈ B, u ∈ B̃. The two conditions are independent, and their probability is ≥ ¼ϑ²ϱ^{a_i} ≥ ϱ^{κε₃} ≥ ϱ^{ε′}. ∎

### 4.3 The number of factors must grow with d

*Algebraic model (ϱ → 0).* Let L_i be the span of all Y(t)u, u ∈ B̃. The dimensions do not decrease when i decreases, so for ℓ ≥ d two consecutive ones agree. There x_{i+1}L_{i+1}=L_i for every value of x_{i+1}. For two values x,x′ with different norms, (x−x′)L_{i+1}=x(1−x^{-1}x′)L_{i+1}=L_i. So a pairing that does not depend on the word is zero.

*Example with d−1 factors (d ≥ 2).* Let x_j(s) be the matrix ((1,−s),(s,1)) in the plane (e₁,e_{1+j}) and (1+s²)^{1/2} times the identity on its complement, 1 ≤ j ≤ d−1, with s uniform on [0,1]. The norms (1+s²)^{1/2} satisfy (2.1) with κ=½. But ⟨e₁,x₁(s₁)⋯x_{d−1}(s_{d−1})e₁⟩=1 for all s. So Lemma 2.4 is false for ℓ=d−1: take for B and B̃ the box with the side 1 along e₁ and the sides ϱ in the other directions, and β(ζ,u)=⟨ζ,e₁⟩⟨e₁,u⟩. Theorem 2.1 is false for k=d−1: take ν and P uniform on the segment {te₁: |t| ≤ 1}; then 𝒥=1, and (2.2) never holds if 2ω+ε<1. This does not contradict the text, where k and ℓ are large. It shows that the number of factors has to grow with d, as it does in the stable step.

## 5. Tests and attempts to find a counterexample

*Numerical evidence is not proof.* Programs and outputs are in the folder `checks/gap-even-dimensions-audit-a`.

- **Lemma 1.1, reflection lemma, Lemma 1.2** (d=4,6,8; l=p,p+1; about 10⁵ random and nearly degenerate configurations, and hill climbing for ϵ from 10^{-5} to 10^{-11}). All ratios between the two sides stay bounded: ≤ 11 in Lemma 1.1, ≤ 8.6 in Lemma 1.2, without growth as ϵ → 0. With two principal angles θ₁ ≥ θ₂ the smallest value of d(R_eN,N₂)/sin θ₂ was 1.0000, so no additional case appears. In 4.1 the largest value of dist(e, four lines)/(ϵ/g) was 1.000.
- **Identities** (60 digits, d=4,6,8): [D3, (1.6)(iii),(iv)], (1.2), (1.5), and the exact case (i) of Lemma 1.2 hold to about 10^{-60}. (2.6) held for all sampled boxes, d ≤ 6.
- **Lemma 2.3** (d=2, sides from ϱ to ½, regular and singular H): the quotient of the two sides was ≤ 1.73, also with unimodular weights adapted to H.
- **4.3:** checked in rational arithmetic for d=2,…,5.
- **Theorem 2.1** (Monte Carlo, M=4³,…,4⁶, k=1,…,4; the noise of the sums is about 0.013):

| Example | Result |
|---|---|
| ν, P on orthogonal lines in R², X real | 𝒥=1, (2.2) true |
| the same, X also turns by 0° or 90° | 𝒥 ≈ ½, (2.2) true with probability ½ |
| ν, P on R, X real in a Cantor set (d=1) | decay |
| ν, P on R in R², X=1+is | k=1: 𝒥=1 and (2.2) false; k ≥ 2: decay |
| lattices of step M^{-1/2}, X in a Cantor set or uniform | decay |
| random fractals of dimension 1, X real or on a logarithmic spiral | decay |
| boxes 1×M^{-1/2} and M^{-1}×M^{-1/2} | 𝒥 ≈ 1, (2.2) true |

I found no counterexample. The row with k=1 is the example of 4.3 for d=2.

The program `checks/gap-even-dimensions/check_even.py` of the author runs without errors, and all its checks are positive. It does not test Lemma 1.1(c),(d) or Lemma 1.2 under perturbation, and for Section 2 it tests only the final exponent.

## 6. Interface with the other parts

- **Proposition 3.3** uses Theorem 2.1 exactly as it is stated: 𝖬 for M, κ=κ₁, ε=¼, ν=P_A⁰, P=ν_A⁰. (2.1) follows from [C, Proposition 3] for ρ ≥ τ^{1/6}=𝖬^{-1}, with the loss P_h(A)^{-1} ≤ 𝖬^{ε₅/2}. k, ε₅, ε₆ are chosen after ω and κ₁ and before N₀. This is the right order.
- **Lemma 1.1** in 4.1–4.3, 5.1–5.11: dimensions, distances ≥ c₁=c₂/20 and the sizes of σ and ϵ are right (see A5 for 5.7(a)).
- **Lemma 1.2** in 4.2 and 5.6: see (c).
- **Lemmas 1.3–1.6:** (1.8) holds by (3.1), also for w₀. w₁=w₀^A with A<265 is in the range of 1.3(b). ϵ=w^{60} and ϵ=ϱ_\*^{1/11} are ≤ w⁸, as 1.5 demands. 1.6 is used for the 25 levels between w₁ and w₀ in 6.2, and in the same way in Case 2 of 6.5; the exceptional sets add up correctly.
- **[E, (T6)]=[U, Proposition 3.1]** and the other quoted statements are quoted correctly, and their hypotheses hold at the places of use for every p ≥ 1 (Section 2: every d ≥ 1).
- **8.5, items 1 and 2, and 8.3** describe Part A correctly. I found no step in Sections 1 and 2 that is left out with a reference to the text for d=4.

## 7. What I did not check

I did not read the original papers behind (T6) and (T7) (He–de Saxcé, He, Balog–Szemerédi–Gowers, Plünnecke–Ruzsa) again; I used them as they are quoted in the notes that were audited before. Of the other parts I read only the statements and proofs that use Part A. `NOTE-GAP-DIMENSION-FOUR.md` was not used, and I did not look for reports that had been written for the author.
