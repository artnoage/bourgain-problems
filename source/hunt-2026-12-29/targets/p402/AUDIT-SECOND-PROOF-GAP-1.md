*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SECOND-PROOF-GAP.md`, Sections 0 to 4; the other sections were given to another auditor. Its corrections F1 to F4 are carried out in `SECOND-PROOF-GAP.md`, F2 also on the sheet and in the paper of P402; the heading named in F1 had been corrected before. The programs are in `checks/second-proof-gap-audit-1`. sha256 of the original report: 0b33e4bdc98ba8245a5c198230654c17df330532a7fb8fa6da0df8fe9317947c.*

# Audit 1 of `SECOND-PROOF-GAP.md` (P402): Sections 0 to 4

31 December 2026. Report of an AI agent that had no part in writing the text and saw no other report on it. No human has checked this report.

**Object.** `SECOND-PROOF-GAP.md`, 84392 bytes, sha256 `78026faa497272248bf01372e0ba29623a81a46b6e3bda9a0272fd074fc341d5` (checked after copying), and the sheet of P402 (`problem.tex`), sha256 `e737da19…`. During the audit (12:21 UTC, commit 59af46bd) the public copy of the text changed in line 1 only (new sha256 `b63929a2…`), and the sheet in half a sentence about item (3). What I say about Sections 0 to 9 holds for both versions.

**What I did.** I re-derived every statement of Sections 0 to 4 line by line, compared every quoted theorem with its source, read Sections 5 to 9 once for the interface, wrote a second derivation of the step that I find most critical (Section 6 below), and ran symbolic and numerical tests (Section 9). Another auditor has Sections 5 to 9.

## 1. Verdict

**Sections 0 to 4 as a whole: VALID.** I found no error, no gap and no hidden assumption. All findings (F1 to F4) concern scope or wording. None of them touches a proof, and nothing in my part is a reason to take back the green disk of P402 in the README.

| Statement | Verdict |
|---|---|
| Quoted results (Q1) to (Q6) | VALID (quoted correctly; hypotheses satisfied where they are used) |
| Lemma 2.2 (flattening) | VALID |
| Proposition 2.1 (sum-product estimate in ℂ, ε\_∗ independent of λ) | VALID |
| 3.1, formulas (3.1) to (3.6) | VALID |
| Lemma 3.1 (a) to (e), (3.7) | VALID |
| 3.2, formulas (3.8), (3.9) | VALID |
| Lemma 3.2 (a) to (e) | VALID |
| Lemma 4.1 (contact lemma) | VALID |
| Lemma 4.2 (angle lemma) | VALID, also by a second derivation |
| Remark after Lemma 4.2 (every precision τ^θ would do) | true; stated without proof and not used; proof in Section 6(B) below |
| Lemma 4.3 (direction lemma) | VALID, also by a second derivation |
| Theorems A, B, C, Corollary D (Section 0) as statements | VALID, given Sections 5 and 6, in which I found no error in one reading |
| Header line of the audited version ("second proof of Theorem 1 and of Corollary 1") | too strong, see F1; already corrected in the public version |

## 2. What is proved, compared with the sheet and with the first paper

**Sheet, item (1).** The second proof covers all of item (1):

* Theorem A: for every δ₀ ∈ (0,1) one ε(δ₀) > 0 such that for all torsion-free, non-elementary, convex cocompact Γ ⊂ PSL₂(ℂ) with δ₀ ≤ δ < 2 only finitely many resonances have Re s > δ − ε. With Re s = 1 + Im λ this is Im λ > −(1−δ+ε), so it gives the gap of size 1−δ+ε of the sheet, with the same quantifiers and the same range. Zariski density is not assumed, and limit sets with round circles are allowed. For δ ≥ 1+ε Theorem A only repeats the known bound (1.2) (see also item (ii) under "Not settled" in the text); the sheet excludes exactly this range by the condition 1−δ+ε > 0.
* Corollary D is the sentence "In particular there is an absolute constant η > 0 …", with η = ε\_D. It also includes δ < 1.

Items (2) to (11) are not treated in this text. The sheet's sentence "Four other AI agents, who were given only the statements, found independent proofs of (1), (2) and (3)" is right for (1), up to F2.

**First paper** (`p402-uniform-fractal-uncertainty-kleinian-groups`; I read its statements and the section "Provenance", and the list of results at the head of `NOTE.md`, not the proofs).

* Theorem 1(c) is Theorem A.
* Theorem 1(b) is Theorem B, but the paper allows torsion and the second proof does not.
* Theorem 1(a), the bound for B\_T on L²(μ), is not stated in the second proof. For torsion-free groups it is contained in the proof of Theorem B: take t = s = 0 and h = 2/T in ‖B\_{t,s}‖ ≤ Ch^{ε₁}.
* Corollary 1(i) is Theorem A with δ₀ = δ/2. Corollary 1(ii) is Corollary D.

The restriction to torsion-free groups in (a) and (b) can be removed with one remark (F1). The section "Provenance" of the paper in its present public version describes the second proof correctly: Theorem 1(b), (c), for torsion-free groups, and Corollary 1.

**Common inputs of the two proofs.** Both use the scheme of Bourgain and Dyatlov and Theorem 3 of Dyatlov and Zahl. The sum-product inputs differ: the paper uses Theorem 2.1 of He and de Saxcé (arXiv:2204.11453) for ℝ and ℂ; the second proof uses Theorem 3 of He's paper of 2019 for ℂ and Proposition 3.2 of Bourgain and Dyatlov for ℝ. As far as I can see from the statements in the paper, the treatment of circles is different too.

## 3. The quoted results

I compared each quotation with the version that the text names.

| | Source | Result |
|---|---|---|
| (Q1) | Dyatlov–Zahl, arXiv:1504.06589v3, Definition 1.1, Theorem 3, (1.2), (1.3) | correct. ρ depends on ϵ only, C on C₁, χ; both are respected in Section 6. The setting there is a convex cocompact hyperbolic manifold, so "torsion-free" is needed for Theorem A |
| (Q2) | Bourgain–Dyatlov, arXiv:1704.02909v2, Proposition 3.2 | correct. k and the exponent depend on κ₁ only, C₁ on C₀ and κ₁. This separation is essential, because C₀ depends on Γ |
| (Q3) | He, arXiv:1611.09639v2, Theorem 3 | correct, for n = 2. In condition (iii) the bound t^ϵ is enough, instead of a constant; the source names this as its main improvement over Bourgain and Gamburd. I found no erratum. The remark on smaller ϵ is right |
| (Q4) | Tao, arXiv:math/0601431v3, Theorem 5.2 | correct (counting measure, additive notation) |
| (Q5) | Petridis, arXiv:1101.3507v3, (3) and Theorem 1.2 | correct |
| (Q6) | Li–Naud–Pan, arXiv:1902.01103v1, Section 2.2, (4) | correct; stated there for convex cocompact groups, not only for Schottky groups |

The remarks on the literature in Sections 0 to 2 are right as well: Li–Naud–Pan, Remark 1.2(1); Tao, arXiv:2403.19550v2, Appendix A ("It is an open problem whether such manifolds have an essential spectral gap"); He–de Saxcé, condition (iii) of the definition before Theorem 2.1.

**Unpublished material.** The proof uses none, and no result of this collection. The first paper is named in the header only. The preprints in Section 9 are marked as not used, and they are not used.

## 4. Line-by-line check

### Section 2

*Lemma 2.2.*

* (i) At most N³ squares, i₁ ≥ 12 log₂N, hence ρ\_∞(ℂ) ≤ N^{−9}. The pair (i,i′) and so X, X′ are fixed before a, a′. Good.
* (ii) Replacing points by centres costs ≤ 2√2 K/N, plus √2/N for the square; 6K/N is enough. The bounds (2.3), (2.4) follow as stated.
* (iii) The rounding maps are CK⁴-to-one, the difference of roundings is one of C lattice points, and Σf(w+v)f(w) ≤ Σf(w)². (Q4) is applied to U and −U′. The sets depend on a′ through finitely many Borel cells, so there is no measurability problem.
* (iv) Cauchy–Schwarz on X×X′, then Ruzsa's triangle inequality. I checked the chain a₁Y ∼ a₀(X\_{a′}∩X\_{a₁}) ∼ a′(X′\_{a′}∩Y) ∼ a′Y and the use of a₁Y ∼ a₁Y for X\_∗+X\_∗ (Plünnecke–Ruzsa with B = −A, k = 2, l = 0).
* (v) All six hypotheses of (Q3) hold. For (iii): d(bw,W) = |Im b| for unit w ∈ W and every line W. If |Im b| < N^{−ε\_H} for all b ∈ A, then 𝒜₁ lies in one strip of (S2). This uses (S2) at one scale and only the lower bound ν(𝒜₁) ≥ K^{−C}. So ε\_∗ = ε\_H/2 depends on κ only, and λ enters only through Cε₂ < λ. This is the point of the proposition, and it is right.
* I counted the powers of K. By my count (2.6) holds with K^{2076}, up to absolute constants, so the remark "c₂ = 1/2200 would do" is right.

*Proposition 2.1.*

* Step 1: supports and ball bounds by induction; (3s+1)ε < ε₂. If M(ρ\_j) ≥ N^{−σ} for all j ≤ s, then M(ρ\_s) ≤ K^{−s} ≤ N^{−2}, a contradiction.
* Step 2: R = N^{1+2ε₂}, R₁ = 2K|ξ| ≥ N. The exponents give K⁷N^{2−κ−σ} = K⁷N^{−κ/2}.
* Step 3: positivity of ρ̂\_j for j ≥ 1 and mass ≤ 1 of ν^{(i)}. The iteration ends at ν^{(j∗+2)}. The range of ξ is kept because (k+1)ε ≤ ε₂.
* Step 4: ν\_t satisfies (S0) to (S2) with the same constants.

*Attempt to break it.* Let the directions of ν be spread evenly over a group of N^λ roots of unity, and let the radii be a Cantor set of dimension κ. Then the r-neighbourhoods of lines have mass about N^{−λ} at all small scales, the known theorem with all lines and all scales does not apply, and multiplication never improves the directions. The claim still holds, with an exponent that tends to 0 with λ, because only a small share of the directions is orthogonal to ξ. This agrees with the order of the quantifiers.

### Section 3

* (3.1) to (3.4) are exact identities (Section 9).
* Lemma 3.1. The constants in (b) and (e) do not depend on A₀, so A₀ can be chosen afterwards; no constant is used before it is chosen. The upper bound in (c) uses (b) only, the lower bound uses the upper bound, and (d) uses both. (e) cuts the segment [o,bo] in hull(Λ) at its midpoint.
* (3.8), (3.9). The functions χ\_g are a partition of unity on Λ, so (3.9) is an identity. Words need not represent elements uniquely; Lemma 3.2(c) bounds the multiplicity.
* Lemma 3.2. I checked the inductions in (b), in particular that all partial products are ≠ 1, and the comparison of the factors in (e), where both arguments lie in Λ as (3.8) requires.

### Section 4

* Lemma 4.1. The Hölder step gives i₁, i₂ with |p₁−p₂| ≥ r₁. The two solutions ϑ of 2ϑ = 𝗀₁−𝗀₂ are separated by a second pigeonhole. In (ii) three partners l₁, l₂, l₃ are needed and used: with only two partners the statement is false (two circles that touch each other at p and touch the line at x₁, x₂, with a right angle at p). The exponent is 15/γ. The regularity constant D enters C\_∗ only, not c\_∗. This is what makes the gain independent of the regularity constant of μ.
* Lemma 4.2. (4.8) and (4.7) give a contact relation with error Υ√τ. Claim 1 and Claim 2 use pairs b′b″₁, b′b″₂ ∈ ℬ, resp. b′₁b″, b′₂b″ ∈ ℬ, at distance about √τ, so precision τ^{0.85} leaves τ^{0.35}. All signs are right, also on data (Section 9).
* Lemma 4.3. Step 0, the induction and the last step are right. The pairs in Lemma 4.1 have |z\_{j+1}−p\_g| ≥ c₀ by admissibility. (4.4) holds from r = e ≥ τ on. For the use of Lemma 4.2 each g ∈ I′ needs a partner, which is Lemma 4.1(i). β\_{j+1} = β\_j − β keeps the distance to π/2 below Υτ^{0.35}. The number of enlargements of Υ is bounded in terms of n, and each exponent depends on δ₀ only. So ε₅ = ε₅(δ₀,n), independent of Γ, c₁, X, u.

## 5. Uniformity, normalisation, and groups that are not free

**Which constants are uniform?** The exponents are; the constants C and τ₀ are not, and the text does not claim it.

| Depends on | Quantities |
|---|---|
| κ only | σ, ε\_H, ε\_∗ |
| κ, λ | ε₂, s, k, ε, N₀ in Proposition 2.1 |
| γ = δ₀ only | c\_∗ (Lemma 4.1), c₃ (Lemma 4.2) |
| δ₀, n | ε₅ (Lemma 4.3) |
| Γ (and n\_max, δ₀, later c₁, C\_a, χ) | R₀, o, D₁, A₀, c₀, regularity constants of μ, D and C\_∗ in the applications of Lemma 4.1, all C, τ₀ |

This is sufficient. In Definition 1.1 of Dyatlov and Zahl the constant C may depend on the group, and Theorem A claims only that the number of resonances is finite. Constants of the second kind enter as factors: Cr^κ ≤ N^ε r^κ for N ≥ N₀(Γ); C₀ in (Q2) changes C₁ but not ε\_R; D changes C\_∗ but not c\_∗.

**Normalisation.** Only ∞ ∉ Λ is needed. If Λ is close to a point, to two points or to a circle, the constants R₀, diam(Λ)^{−1}, D₁, A₀ may be large, and τ₀ small. No exponent sees this. Λ is infinite because Γ is non-elementary, so diam(Λ) > 0. No normalisation could make these constants uniform: D₁ is at least half the diameter of the convex core, which does not depend on coordinates and is not bounded on the set of all groups with δ ≥ δ₀. The proof does not need such a normalisation.

**Surface groups and other groups that are not free.** No coding and no free generators are used. The decomposition rests on (3.9), on the counting bound 3.1(d) and on the midpoint splitting 3.1(e), and these hold for every convex cocompact group. I tested them on a torsion-free cocompact Fuchsian group of genus 2 (Section 9). Torsion-freeness is used only for g(∞) ≠ ∞ in 3.1 and for M to be a manifold.

## 6. Second derivation of the critical step

I regard Lemmas 4.2 and 4.3 as the most critical step: this is where circles enter, and it replaces what fails for Fuchsian groups. Here is another proof of both. (A) does not use Lemma 4.1. (B) uses Lemma 4.1 but not the induction over the letters. As in the text, Υ stands for numbers Cρ^{−c}, where c depends on δ₀ (in (B) also on the number of steps).

### (A) Lemma 4.2 without the contact lemma

Let b = b′b″ (b ∈ ℬ), I = L = S\_{√τ}, ℙ = ℚ = τ^{δ/2}# and 𝒢 ⊂ I×L be as in the text, so (ℙ⊗ℚ)(𝒢) ≥ ρ.

1. *Two times three points.* By Hölder and Cauchy–Schwarz the measure of the set of all (b′₁,b′₂;b″₁,b″₂,b″₃) with all six pairs in 𝒢 is ≥ ρ⁶/C. By (3.7) at the scale √τ the tuples in which two of the points q\_j := q\_{b″\_j} or the two points p\_i := p\_{b′\_i} have distance < r contribute ≤ Cr^{δ₀}. So there is such a tuple with |p₁−p₂|, |q\_j−q\_k| ≥ Υ^{−1}. Also |q\_j−p\_i| ≥ A₀^{−1}.
2. *Fix i.* The points y\_j := b′\_i(q\_j) = q\_{b′\_i b″\_j} belong to elements of ℬ, so |Im M₁(y\_j)| ≤ τ^{0.85}. By (3.1) their distances lie between Υ^{−1}√τ and C√τ. By (4.2), M₁(y\_j)−M₁(y\_k) = M₁′(y₁)(y\_j−y\_k)(1+O(Υ√τ)). This number has modulus ≥ Υ^{−1}√τ and imaginary part ≤ 2τ^{0.85}. Hence, for j ≠ k,

   (a) ⟨M₁′(y₁)⟩ + ⟨c\_{b′\_i}⟩ + ⟨(q\_j−q\_k)/((q\_j−p\_i)(q\_k−p\_i))⟩ = O(Υτ^{0.35}).

   The difference of (a) for (j,k) = (1,3) and (2,3) is ⟨R\_i⟩ = O(Υτ^{0.35}), where R\_i := (q₁−q₃)(q₂−p\_i)/((q₂−q₃)(q₁−p\_i)), i = 1, 2. (So p₁, p₂ are close to the circle through q₁, q₂, q₃.)
3. *Fix j = 1.* In the same way, with M₂, b″₁^{−1} and (3.2),

   (b) ⟨M₂′(p\_{b′₁b″₁})⟩ + ⟨c\_{b″₁}⟩ + ⟨(p₁−p₂)/((p₁−q₁)(p₂−q₁))⟩ = O(Υτ^{0.35}).
4. *Insert (a) for i = 1, (j,k) = (1,2), and (b) in (4.7) for b = b′₁b″₁*, with c\_b = c\_{b′₁}c\_{b″₁}/(q₁−p₁)². This gives

   β = −⟨𝖢⟩ + O(Υτ^{0.35}), with the cross-ratio 𝖢 := (q₁−q₂)(p₁−p₂)/((q₂−p₁)(p₂−q₁)).
5. *The cross-ratio is almost real.* One has the identity 𝖢 = (R₁−R₂)/R₁. The numbers R₁, R₂ have modulus in [Υ^{−1},Υ] and imaginary part O(Υτ^{0.35}), and |R₁−R₂| = |𝖢||R₁| ≥ Υ^{−1}. So ⟨𝖢⟩ = O(Υτ^{0.35}) and ‖β‖ ≤ Υτ^{0.35}. □

This gives Lemma 4.2 with the same exponent 0.35.

### (B) Every precision, and Lemma 4.3 without the induction over the letters

**Lemma 4.2⁺.** Let K ∈ ℕ and θ\_j := 2^{−j}(0.86 + 0.01 j/K) for 0 ≤ j ≤ K. There are c = c(δ₀,K), η = η(K) > 0 and C with the following property. Let 0 ≤ j ≤ K, 0 < T ≤ T₀, 0 < ρ ≤ 1, Υ := Cρ^{−c} ≤ T^{−η}. Let ℬ ⊂ S\_T with T^δ#ℬ ≥ ρ, and let M₁, M₂, β satisfy the hypotheses of Lemma 4.2 for τ = T, with T^{θ\_j} in the place of τ^{0.85} in (4.6) and (4.7). Then ‖β‖ ≤ ΥT^{0.35·2^{−j}}.

*Proof.* Induction on j. For j = 0 this is Lemma 4.2, because θ₀ = 0.86. Let j ≥ 1; then θ\_j < ½. Put T₁ = √T and split b = b′b″ as before. As |q\_b−q\_{b′}|, |p\_b−p\_{b″}| ≤ CT₁ ≤ CT^{θ\_j}, the contact relation of the text holds with e = ΥT^{θ\_j}. Lemma 4.1 gives M, P, β₀, I′, L′. Let ℬ₁ = I′, and let ℬ₂ be the set of the b″ ∈ L′ that have a partner in I′. By Lemma 4.1(i) both have measure ≥ Υ^{−1}. By Lemma 4.1(ii), (iii) and because of the partners,

* ℬ₁ ⊂ S\_{T₁} satisfies the hypotheses with (M₁, M, β₀),
* ℬ₂ ⊂ S\_{T₁} satisfies the hypotheses with (M, M₂, β−β₀),

both with precision ΥT^{θ\_j} = ΥT₁^{2θ\_j} ≤ T₁^{θ\_{j−1}}, because 2θ\_j−θ\_{j−1} = 2^{−(j−1)}·0.01/K > 0. By induction ‖β₀‖, ‖β−β₀‖ ≤ ΥT₁^{0.35·2^{−(j−1)}} = ΥT^{0.35·2^{−j}}. □

(This proves the remark after Lemma 4.2.)

**Lemma 4.3.** Suppose the measure of 𝒟 is > ρ = τ^{ε₅}. Put T = τⁿ and K = ⌈log₂n⌉+1. By Lemma 3.2(b), (c) the products g of the admissible words of length n satisfy C^{−1}T ≤ |c\_g| ≤ CT, and at most C words have the same product. So the set 𝒟′ of all (x′,g,z,z̃) that come from 𝒟 has measure ≥ ρ/C for μ⊗T^δ#⊗μ⊗μ, and |z−p\_g|, |z̃−p\_g| ≥ c₀/2 on it. Use Cauchy–Schwarz twice, in x′ and in z̃, and remove tuples with near points by Lemma 3.1(c). This gives x′₁, x′₂, z, z̃₁, z̃₂ such that X, X′₁, X′₂ have mutual distances ≥ Υ^{−1}, z, z̃₁, z̃₂ too, and the set ℬ of the g with (x′\_i,g,z,z̃\_j) ∈ 𝒟′ for all i, j ∈ {1,2} has T^δ#ℬ ≥ Υ^{−1}. For g ∈ ℬ and y = gz, (4.11) and (3.1) say

⟨(X−X′\_i)/((y−X)(y−X′\_i))⟩ + ⟨c\_g⟩ + ⟨(z−z̃\_j)/((z−p\_g)(z̃\_j−p\_g))⟩ = π/2 + O(τ^{0.87}).

Differences in i and in j, |y−q\_g| ≤ CT, and (4.13) used twice, as in Step 0 and in the last step of the text, give |Im M₁(q\_g)|, |Im M\_{n+1}(p\_g)| ≤ Υτ^{0.87} and

⟨c\_g⟩ + ⟨M₁′(q\_g)⟩ + ⟨M\_{n+1}′(p\_g)⟩ = π/2 + O(Υτ^{0.87}).

Since Υτ^{0.87} = ΥT^{0.87/n} ≤ T^{θ\_K} (note 2^{−K} ≤ 1/(2n)), Lemma 4.2⁺ with β = π/2 (and A₀ enlarged) gives π/2 ≤ ΥT^{0.35·2^{−K}}. For small ε₅ = ε₅(δ₀,n) and small τ this is false. □

So the exponent in Lemma 4.3 is confirmed by a route with log₂n halvings instead of n steps over the letters.

## 7. Interface with Sections 5 and 6 (one reading, not an audit)

Everything that Sections 5 and 6 take from my part is stated and proved in the form in which it is used.

* Proposition 2.1 in 5.4: (S0) to (S2) are verified there for κ = δ₀/8, λ′, N = τ^{−(n₂+0.95)}. (S2) is needed at the one scale N^{−ε∗} ≤ τ, which is why n₂ ≥ 1/ε\_∗ must be fixed before λ′ and k\_C. The order (P1) to (P7) has no circle, because ε\_∗ depends on κ only. I checked the inequalities between the parameters that are used in Section 2 and in 5.2 to 5.5; they hold for all admissible values of the unknown constants (`params.py` tests 200000 random choices in exact arithmetic).
* Lemma 3.2(a), (d), (e) for the linearisation; 3.2(b), (c), (d) for Lemma 5.1.
* Lemma 4.3 in (5.14), with n = n\_b, |X| ≤ R₀+1 and |z−p\_{g\_n}| ≥ 4c₀ on the support of the weights. The precision τ^{0.87} follows from |cos S| < τ^{0.9} and the error O(τ^{0.97}).
* The bounds that are uniform in x and u use only constants that do not depend on them.

I found no error in Sections 5 and 6.

## 8. Findings

Each old text below occurs exactly once in its file. The first pair of F1 refers to the audited version; all other pairs fit the audited version and the public version of 12:21 UTC.

**F1. Scope of the header (minor; already corrected in the public version).** The audited version calls the text "an independent second proof of Theorem 1 and of Corollary 1" of the first paper. The text assumes that Γ is torsion-free. Theorem 1(a), (b) of the paper does not, and (a) is not stated in the text. The public version now says "of Theorem 1(b), (c), for torsion-free groups, and of Corollary 1". This is exactly right.

```text
OLD: It is an independent second proof of Theorem 1 and of Corollary 1 of
NEW: It is an independent second proof of Theorem 1(b), (c), for torsion-free groups, and of Corollary 1 of
```

*Complete repair (optional).* With the following remark at the end of the proof of Theorem B the text proves all of Theorem 1.

```text
OLD: with exponent 1−δ+ε<sub>1</sub>. □
NEW: with exponent 1−δ+ε<sub>1</sub>. □

*Remark (torsion; operators on L²(μ)).* Let Γ ⊂ PSL<sub>2</sub>(ℂ) be non-elementary and convex cocompact with δ<sub>0</sub> ≤ δ<sub>Γ</sub> < 2, possibly with torsion. By Selberg's lemma Γ has a torsion-free subgroup Γ′ of finite index. Γ′ is convex cocompact and non-elementary and has the same limit set and the same critical exponent, and Theorem B is a statement about the limit set; so it holds for Γ. If ∞ ∉ Λ, the measure μ of Γ satisfies (3.6) for all g ∈ Γ′, and the proof uses no other property of μ; so the bound for B<sub>t,s</sub> holds for Γ too. For t = s = 0 and h = 2/T it says that the operator with the kernel |x−y|<sup>iT</sup>G(x,y) has norm ≤ CT<sup>−ε<sub>1</sub></sup> on L²(μ), if G is smooth and vanishes near the diagonal.
```

**F2. "Given only the statement" (minor, wording).** The instructions of the author contain, besides the statement, references to the known results, a suggested route (the uncertainty principle of Dyatlov and Zahl with exponent 1−δ+ε, and their Theorem 3), the remark that the mass near circles is the difficulty, the permission to quote decay theorems for multiplicative convolutions in ℝ and ℂ, and three test cases, one of them two circles at a right angle. The dichotomy of flat and non-flat blocks, Proposition 2.1 and Lemmas 4.1 to 4.3 are not suggested there. The suggested route is the known reduction from the literature. I see no influence on the independence of the new parts, so in my view the label "second proof" is justified. But the description should be exact, because the rule of the collection asks for an author that was given only the statement.

```text
OLD: limit set") and the open literature. It is
NEW: limit set"), a suggested route (the fractal uncertainty principle and Theorem 3 of Dyatlov and Zahl), three critical examples for testing, and the open literature. It is
```

The same applies to the sheet:

```text
OLD: Four other AI agents, who were given only the statements, found independent proofs of (1), (2) and (3), two of them of (2)
NEW: Four other AI agents, who were given the statements but not the proofs (for (1) also a suggestion for the route), found independent proofs of (1), (2) and (3), two of them of (2)
```

I cannot check what the author looked at. Its instructions give the time 02:20 UTC on 30 December; the first proof entered the public repository at 03:42 UTC (commit 032a1b9f). The texts use different sum-product theorems.

**F3. Theorem C, "the probability measure with (3.6)" (minor, optional).** That this measure is unique is a known theorem, but the text neither quotes nor needs it. The proof uses only (3.6).

```text
OLD: i.e. the probability measure with (3.6).
NEW: i.e. a probability measure on Λ with (3.6) (Section 3.1; no other property of μ is used).
```

**F4. Orientation-reversing isometries (optional).** The text, like the sheet, treats Γ ⊂ PSL₂(ℂ). For torsion-free groups of all isometries of ℍ³ one more sentence in Section 0 is enough.

```text
OLD: Resonances are the poles of the meromorphic continuation of $`(-\Delta_M-s(2-s))^{-1}`$.
NEW: Resonances are the poles of the meromorphic continuation of $`(-\Delta_M-s(2-s))^{-1}`$. (If a torsion-free convex cocompact group of isometries of ℍ<sup>3</sup> contains orientation-reversing elements, apply the results to its orientation-preserving subgroup of index 2: Λ and δ are the same, and every resonance of M is a resonance of the orientation cover.)
```

## 9. Computations (evidence only, except the exact identities)

The scripts are in the folder `checks/second-proof-gap-audit-1`.

* `ident.py`, `crossratio.py` (sympy): (3.1), (3.2), (3.3), (4.2), (4.3), (4.13), the quotients in Step 0 and in the last step of Lemma 4.3, and the identities 𝖢 = (R₁−R₂)/R₁ and in step 4 of Section 6(A) hold exactly. `h3.py`: (3.4) on 2000 random points with rational coordinates, exact arithmetic.
* `octagon.py`, `oct_test.py`, `oct_split.py`, `oct_words.py`, `oct_words2.py`: a genus-2 surface group (600632 elements), which is torsion-free and not free, δ = 1. |c\_g|e^{d(o,go)} lies in [4, 4.41]. The coverings in 3.1(b) and the counts in (3.7) are uniform for 10^{−3} ≤ τ ≤ 10^{−1}. In 3.1(e) the smallest |q\_{b″}−p\_{b′}| in the samples is 0.417. (3.9) holds for a test function (0.49999998 instead of 0.5). For words of length 2 and τ = 2·10^{−3}, 10^{−3}, 5·10^{−4} the quotients in 3.2(b), (d) and the multiplicity (at most 42 in the sample) stay bounded.
* `oct_angle.py`: for this group the angle in (4.7), with both circles equal to the limit circle, is O(τ) with β = 0. So the signs in (4.6), (4.7) are right.
* `contact.py`: Lemma 4.1 with 50 % arbitrary outliers and e from 10^{−3} to 10^{−9}: all errors ≤ 2.5e. The example with two partners (Section 4 above) is included.
* `k23.py`: step 4 of Section 6(A) with 40 digits. `halving.py`: the angles in the halving step of Section 6(B) (β₀ for b′, β−β₀ for b″, up to O(√T)). `params.py`: see Section 7.
* `direction.py`: Lemma 4.3 for five Schottky groups (real; all generators turn ℝ by a right angle; mixed; two orthogonal circles; general), words of 6 and 12 letters. The probability that the total direction is within ϵ of orthogonal is 0 in the real case and about proportional to ϵ in the others, down to ϵ = 10^{−4}.

## 10. Further questions

1. **Sheet.** The whole item (1) has this second proof, with the range δ₀ ≤ δ < 2 and the quantifiers of the sheet. The sentence on the sheet is right for (1), up to the wording in F2.
2. **Unpublished results.** None are used.
3. **The delicate steps named by the author.** Step 1 (quantifiers in Proposition 2.1): right. Step 2 (order of the parameters) and Step 3 (product structure): right on one reading; they belong to the other auditor. Step 4 (Lemma 4.2): right, second derivation in 6(A). Step 5 (ε₅ depends on n\_b, nothing earlier depends on ε₅): right.
4. **Interface.** In order (Section 7).
5. **Corrections.** F1 (made), F2, and F3, F4 (optional).
