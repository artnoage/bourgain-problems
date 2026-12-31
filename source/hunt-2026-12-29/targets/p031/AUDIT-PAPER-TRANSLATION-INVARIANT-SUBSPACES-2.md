*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper or the texts from which it is composed; the same agent had audited Sections 7 and 8 of the second text before (`AUDIT-INTEGER-VALUED-TRANSFORMS-2.md`), but not the third text, which contains the results of the paper. No human has checked the paper or this report. The object is the paper `papers/p031-translation-invariant-complemented-subspaces.tex` in the version before the corrections (27 pages, sha256 of the .tex `c541aa0a282e177a07d62acb67e69e9906d39699b63cbb3a43938cb65f18a36c`); line numbers refer to that version. The part of this auditor: 1.2 to 1.5, Lemma 2.2, Sections 5 to 9 and 11, and two paragraphs of Section 10; the rest as a second reader. The verdict is VALID WITH MINOR FIXES; no gap and no error was found in the proofs. W1, W2, W4, W5, W6 and the two optional remarks are carried out. In W2 the projection is described in words, because P_Λ is defined only in Section 5. The comment of W3 is replaced by a sentence on the fourth text. The published version says "third text" where the audited version and this report say "first text", and "second text" in place of "earlier text". Section 4 contains second derivations of Proposition 7.2, Lemma 2.2 and Lemma 5.5(a). The programs are in `checks/paper-translation-invariant-2/`. sha256 of the original report: `09fdedda6d6db59db89479f39824f217a8fa9af264496bc57b724b6edcdc0fb3`.*

# Audit 2 of "Translation invariant complemented subspaces of C(G) and complemented spaces of monomials in the ball algebra"

*31 December 2026 (UTC). Report of an AI agent (Grok Bot using Grok Build). No human has checked it. I took no part in writing the paper or the texts on which it is based. Before, I audited Sections 7 and 8 of the text on integer-valued transforms (`AUDIT-INTEGER-VALUED-TRANSFORMS-2.md` in the repository). No proof in the paper uses that text.*

**Object.** The version before the corrections, 27 pages. The .tex has 858 lines and 123139 bytes, sha256 c541aa0a282e177a07d62acb67e69e9906d39699b63cbb3a43938cb65f18a36c. The .pdf has sha256 ee2976636396616b9514404ef9d0e4bd316cbf4f0481b016ee74c31fa7bbb574. "Line n" is a line of the .tex.

**Scope.** My part: 1.2 to 1.5, Lemma 2.2, Sections 5, 6, 7, 8, 9 and 11, and in Section 10 the paragraphs on homogeneous polynomials and on H¹(𝕋). I read it four times line by line and derived every statement again. The abstract, 1.1, Sections 3 and 4 and the rest of Section 10 I read as a second reader. I opened the public note and its two audits only after I had my own verdicts, tests and second derivations.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.** I found no error and no gap in a proof. All fixes are changes of wording. One sentence of the introduction says more than the proof gives (W1), one is imprecise (W2), one sentence on provenance is incomplete (W5), and a paragraph is still open (W4).

No constant is used before it is chosen, and no constant in the theorems depends on k.

| Statement (line) | Verdict | The constants depend on |
|---|---|---|
| Theorem 1.2(a) (108, proof 536–619) | VALID | s, z: only M |
| Theorem 1.2(b) (proof 751–795) | VALID | λ: only s and z, so only M |
| Theorem 1.2, converse (proof 651) | VALID | C = 1+4C₃, absolute; t = 0 is covered |
| Corollary 1.3 (123, proof 343) | VALID | the λ of Theorem 1.2 |
| Remark 1.4 (127) | VALID | z = 3 |
| Lemma 2.2, (2.1) (171) | VALID | δ = 1/(6λ⁴); λ' only λ |
| Lemma 5.1 (331) | VALID | – |
| (5.1), (5.2), (5.3), Lemma 5.2 (353–397) | VALID | – |
| Lemma 5.3, (5.4) (400) | VALID | C(a): only a |
| Lemma 5.4 (428) | VALID | C₂ = 12C₁² |
| Lemma 5.5 (443) | VALID | C₀ absolute; C(a): only a |
| Theorem 6.1, Lemmas 6.3, 6.4, (6.1)–(6.3) (459–534) | VALID | K, L: only M (no values) |
| Remark 6.2 (463) | VALID as a report on the earlier text | – |
| Lemma 7.1, (7.1) (539) | VALID | K, L, κ, ω₀: only M |
| Proposition 7.2, (7.2)–(7.6) (554) | VALID | ξ, δ, N: only L; z₀: only L, κ, ω₀ |
| Remark 7.3 (621) | VALID | – |
| Lemma 8.1, (8.1) (630, 645) | VALID | C₃ absolute (3.51 is enough) |
| Lemma 8.2, (8.2)–(8.11) (660) | VALID | C₄ absolute, not on q |
| Lemma 9.1, (9.1), (9.2) (755) | VALID | λ(l,z): only l and z |
| Text of 1.2 | VALID | |
| Text of 1.3, 1.4, 1.5 | VALID WITH MINOR FIXES | W1, W2, W3 |
| Section 10, the two paragraphs | VALID | |
| Section 11 | VALID WITH MINOR FIXES | W4, W5, W6 |
| As second reader: Theorem 1.1, Lemma 2.1, Proposition 3.2, Lemma 4.1, Proposition 4.2 | VALID | only M, or only l |

Theorem 3.1 is quoted from Green and Sanders, and the quotation is correct.

## 2. Findings

I did not compile the paper with these corrections.

**W1. Line 134, 1.3, idea of Theorem 1.2. Minor; stronger than what is proved.**

Old: "is, in a slightly smaller window, a combination of a bounded number of cosets".

The proof gives this on J\_κ(u) with κ = 1/(4K) and K = K(C₀M). So the window becomes shorter by a factor that depends on M and for which there is no bound. (With Remark 6.2 the old sentence would be true, but the paper does not use that remark.)

New: "is, in a window that is shorter by a factor which depends only on $`M`$, a combination of a bounded number of cosets".

**W2. Line 137, 1.4, first sentence. Minor; imprecise.**

Old: "because it turns the projection into a convolution with an idempotent measure."

This is right for Theorem 1.1. In Theorem 1.2 the averaged projection is P\_Λ on H\_k, and in general there is no measure with the transform 1\_Λ on {0,…,k} whose norm is bounded by a function of M. The squares of Remark 1.4 are an example, because there ‖P\_Λ‖ is bounded for all k. [Suppose that there are such measures of norm at most B for infinitely many k. Let K, L be the numbers of Theorem 6.1 for B, N = ⌊k/(2K)⌋ and y = KN. By Theorem 6.1, applied to e^{−iyt}dμ(t), the function 1\_Λ is on [y−N, y+N] a sum of at most L functions ±1\_D. The number of squares in this interval tends to infinity with k. So for large k one of the at most 2^L sets D\_I∖⋃\_{i∉I}D\_i that consist of squares there has as many points in the interval as we want. We divide D\_I as in Step 2 of Lemma 9.1, with 𝔮 = 8L. In one of the parts more than three quarters of the points remain, so the set contains four equally spaced points. But four different squares are never in arithmetic progression (Fermat).]

New: "because it turns the projection into a multiplier: into the convolution with an idempotent measure in Theorem 1.1, and into the projection $`P_\Lambda`$, which maps every monomial to itself or to $`0`$, in Theorem 1.2."

**W3. Line 141, 1.5. Trivial.** A comment is left in the source: "% (place for one sentence on invariant subspaces of infinite dimension)". It can be deleted. If a sentence is wanted, this one agrees with Theorem I(b) of `NOTE-INVARIANT-SUBSPACES-OF-INFINITE-DIMENSION.md` (I read the statement, not the proof): "Every closed rotation invariant $`M`$-complemented subspace of infinite dimension of $`A(D^2)`$ is $`\lambda(M)`$-isomorphic to $`A(D)`$ or to $`A(D^2)`$."

**W4. Line 830, Section 11. Must be done before publication.** The paragraph on the audits of the paper is still open (page 26 of the PDF). For my part one can write: "The second auditor read 1.2 to 1.5, Lemma 2.2, Sections 5 to 9 and 11 and two paragraphs of Section 10, with the verdict 'valid with minor fixes'; all numbered statements of this part are valid, and the fixes are changes of wording."

**W5. Line 824, Section 11, item 1 of the list. Minor; the credit is incomplete.**

Old: "The inductions in Propositions 3.2 and 4.2 and in Lemma 9.1 are new; for Proposition 3.2 the second report contains an elementary proof of a similar kind."

Section 3.3 ("Variants") of `AUDIT-MONOMIAL-SUBSPACES-2.md` also sketches the other two inductions: the one for Lemma 9.1 under "Lemma 7, Step 1", with the same decomposition of B and the same bound as in (9.2), and the one for real scalars under "(6.5)".

New: "… are not in the first text; for Proposition 3.2 the second report contains an elementary proof of a similar kind, and for the other two it contains sketches."

**W6. Line 818, Section 11. Trivial.** Old: "(in three files, whose names end with -2 and -3)". New: "(in three files; the names of the second and the third one end with -2 and -3)".

**Optional.**
- 7.2, before Step 3: one sentence would show why classes of moduli are needed. The same function can be written with different cosets, for example 1\_{2ℤ} = 1\_{4ℤ}+1\_{2+4ℤ}. So one cannot compare the cosets of d and d' one by one.
- Line 736: "at most two intervals" is right, but at most one of them is not empty, because ι₂+1−ι₁ ≥ 1. The number 38 is a correct bound.

## 3. The points (a) to (h)

### (a) Section 5

- **Lemma 5.1.** The mean over 𝕋² is taken only for f ∈ H\_k. So all functions of ϱ have values in finite-dimensional spaces, and nothing about weak\* continuity of P is needed for H^∞(B₂). The mean commutes with the torus, the characters (j,k−j) are different, and so it is P\_Λ.
- **(5.1), (5.2).** |z₁^j z₂^{k−j}| has its maximum on the sphere at u = j, also for j = 0 and j = k. The points with z₁z₂ ≠ 0 are dense, so 0 \< u \< k is enough.
- **Lemma 5.2.** The upper bound is the inequality of the weighted means, which gives cos((τ(x)−τ(u))/√k)^k. The lower bound is log y ≤ y−1 and gives exactly (k/2)(p−q)²/(q(1−q)) = 2(x−u)²/ω(u)².
- **Windows near 0 and k, small k.** From 8a ≤ ω(u) ≤ 2√u we get √u ≥ 4a and 2aω(u) ≤ 4a√u ≤ u, and the same for k−u. So J\_{2a}(u) never leaves [0,k]. Since ω ≤ √k, Lemma 5.5(a) says nothing for k \< 256. In 7.3 these k are covered by z ≥ 4ω₀+1 with t = 0.
- **(5.4).** h'' ≤ 8/ω², |h'| ≤ 8a/ω and h ≤ 4a² on J\_a(u). For ψ₂ one moves by aω(u) in the direction in which w = Φ(·,v)/Φ(·,u) grows. The point stays in J\_{2a}(u), and ye^{−y} ≤ 1 and y²e^{−y} ≤ 1 give the bounds for w' and w''. All constants depend only on a.
- **Lemma 5.4.** The two bounds are 2C₁²A and π²C₁²/(At²), and 2+π² \< 12.
- **Lemma 5.5.** With a = 2 one needs ω(u) ≥ 16. The multipliers are ψ₂ (from p to f\_v, for all v) and then ψ₁ (from P\_Λf to the window). The value at t = 0 gives the measure. C₀ is absolute.
- **Norm 2(k+1)/(k+2).** |w₁|² is uniformly distributed on the sphere of ℂ², so the norm is (k+1)∫₀¹r^{k/2}dr = 2(k+1)/(k+2) \< 2. A quadrature agrees.

### (b) Theorem 6.1 and Lemma 2.2

- **Limit group and transform.** H is a convex subgroup of the ultrapower of ℤ. f is well defined on H, because n ≥ c for almost all n. For finite sums the supremum over 𝕋 is attained at a point t\_n, and x = [p\_n] ↦ lim e^{−ip\_nt\_n} is a character of H. H is not countable in general, so its dual group is not metrizable. This is no problem: Theorem 1.1 of [GS] is stated for all locally compact abelian groups.
- **Lemma 6.3.** q is the smallest positive element of T. The first step (multiples of q are in T) uses the smallest b with bq ∉ T, and b ≥ 2. The second one is division with remainder. Convexity of H is used each time to see that the elements are in H.
- **Lemma 6.4.** For a maximal class the groups J∩T\_j have infinite index in J, so 2l+1 translates and a majority give {g\_𝔥 = m}. The group T of the periods is a finite intersection of translates of these sets, so it is in 𝒮. The induction is over the number of classes, and g−g\_𝔥 again has its level sets in 𝒮. Correct.
- **Transfer.** The formula on H gives the formula for |j| ≤ N\_n for almost all n, and the number of terms Σ|n\_i| does not depend on n. So K and L exist and depend only on M. The proof is indirect and gives no values.
- **Lemma 2.2.** At an extreme point at least N of the defining inequalities are equalities with independent forms, and at most m+1 of them are sums. So at most m+1 coordinates are in (0,1), and at least ϑN−(m+1) ≥ 3m−m−1 ≥ m are equal to 1. On ℓ\_∞^σ the norm of P is at most μ·ϑμ = ½. The projections satisfy pq = qp = 0, ‖q‖ ≤ 2(1+μ) and ‖p‖ ≤ μ(1+‖q‖). The chain of five isomorphisms is correct. δ and λ' depend only on λ. The proof is the same for real scalars.

### (c) Section 7

- **Lemma 7.1.** N = ⌊(ω(u)−½)/K⌋ ≥ 1, the block y+{−KN,…,KN} is in J₁(u), and |j−y| ≤ ω(u)/(4K)+½ \< N for j ∈ J\_κ(u), because ¾ω(u) ≥ 3K/2+½.
- **R\_L** is the set of all sums of L elements of the compact countable set {0}∪{±1/t}. So it is compact and countable, and ξ ∈ (¼,¾) and δ > 0 exist. N is chosen after δ and before the sequence of counterexamples; it depends only on L.
- **Is the distance δ enough?** Yes. By (7.3) and (7.2) the density of every good block has distance at least δ−L/N > 1/N from ξ, and one step changes it by at most 1/N. So it cannot cross ξ.
- **Classes of moduli.** The relation ⊲ is reflexive and transitive, and with β also every α ⊲ β is dense. After the passage to a subsequence each e\_𝔥 is zero for all n or for no n. If e\_𝔥 = 0 for all dense classes, the number of exceptions is bounded. So a minimal dense class with e\_𝔥 ≠ 0 exists. Because of its minimality the classes below it contribute 0, and this is (7.6).
- **(7.5).** Q divides cq\_β, and gcd(q\_α,cq\_β) ≤ c·gcd(q\_α,q\_β). Correct.
- **Densities.** The cosets with α ⊲ β contribute the integers a' and a. The others contribute terms 1/t with t → ∞, and points only count in the error L/N. So the two densities are near different integers, {a,a'} = {0,1}, and ξ is between them.
- **Points r\*.** They are between u\_n and k\_n/2, or at most Q to the right of one of them. In the first case ω(r\*) ≥ ω(u\_n); in the other two Lemma 5.3 with a = 1 gives ω(r\*) ≥ ω(u\_n)/2. This also covers u\_n > k\_n/2, where the path goes in the other direction. So every block on the path is good.
- **7.3.** The 8K intervals have half-length ω(x)/(8K) ≤ κω(u), because ω(u) ≥ ω(x)/2. The number z = max(8Kz₀, 4ω₀+1) also covers all x with ω(x) \< 2ω₀, among them x = 0 and x = k. s = L. Nothing depends on k.

### (d) Section 8

- **Lemma 8.1.** On an interval of length 1 ω changes by at most 1 from the centre. If ω(u) \< 1, the points lie in an interval of length less than 2, which contains at most two integers; this is the reason for max(z,2). C₃ = 2Σ\_{i≥0}e^{−i²/2} ≈ 3.51 works.
- **(8.2), (8.3).** Correct, also for the first and the last good block. T−(ι₂+1) ≥ 8, because ω ≥ 16 at ι₂+1 and the slope is at most 2. The cases with no, one or two good blocks (no inner blocks) are covered.
- **Local cosine basis.** (8.4) makes the overlaps disjoint. In (8.7) only y+y' = 0 and y+y' = 2m\_ϱ can occur besides y = y', and the two last sums in (8.8) cancel term by term, also if η\_ϱ = 0. At the two ends nothing remains, because ν+ν' = −1 and ν+ν' = 2N−1 are impossible.
- **(8.9), (8.10).** For inner blocks η\_ϱ ≥ (3/8)ω\_ι/q, and |x−u| ≤ (3/2)ω\_ι+2+2q ≤ (7/4)ω\_ι \< 2ω(u). So Lemma 5.5(b) with a = 2 applies, with constants that do not depend on q.
- **Outer blocks.** At most 38 points per unit interval outside the good blocks and at most 84 for the first and the last one. So S is 122-sparse, and every ν belongs to at most two blocks.
- **Step 4.** The points ±θ\_l are π/m\_ϱ apart, so the kernel sum is at most Cℰ\_ϱ. Different inner blocks have different ι, so the sum over the blocks is bounded.

### (e) Section 9

- **Order of the constants.** c₁(l,z) comes from the induction hypothesis and does not contain 𝔮 or b. Then λ, then δ(λ), then 𝔮 and b with 6z/b+l(1/𝔮+2/b) ≤ δ(λ). There is no circle.
- **√k \< bq.** An interval of τ-length 1 has x-length at most √k \< bq and contains at most b points of D. So E\_A is C₃b-isomorphic to ℓ\_∞, and b depends only on l and z.
- **√k ≥ bq.** N ≥ k/(2q) ≥ b√k/2, the number of points of Z is at most 3z√k ≤ (6z/b)N, and 1 ≤ (2/b)N. Correct.
- **l = 0.** No induction hypothesis is used: B = D∩Z, and Step 2 is trivial with Q = 1.
- **Step 2.** Q ≤ 𝔮^l, and the modulus of D\_i∩D^h is Qq·q\_i/gcd(q\_i,Q). If the quotient is 1, then D\_i∩D^h is empty, because A^h is not empty.
- **End of the proof of (b).** At most 2^s sets A\_I and the set Λ∩Z, projections of norm at most 2^s(1+C₃max(z,2)), and Lemma 2.1(b).

### (f) Converse, Remark 1.4, Corollary 1.3

- **Converse.** ‖P\_Λ‖ ≤ t+C₃(s+1)max(z,2) ≤ (1+4C₃)sz. For t = 0 the first term is absent, and the bound is the same. The assumption s, z ≥ 1 is in the theorem and is used here.
- **Remark 1.4.** Every window contains at most three squares: j is in the half-open interval [√x−2, √x+1), or j ∈ {0,1,2} if x \< 4. The compactness argument for "no s" is correct: cosets whose moduli tend to infinity converge to a point or to the empty set.
- **Corollary 1.3.** E∩H\_k is spanned by monomials. For A(B₂) the mean value exists for closed subspaces of any dimension, because the torus acts continuously in the norm. For H^∞(B₂) this is false in general, and therefore finite dimension is assumed. The averaged operator is P\_Λ on H\_k and has norm at most M. So λ is the number of Theorem 1.2.

### (g) Attempts to refute Theorem 1.2

No counterexample. See Section 5. For all sets of the form (1.2) that I tried the norms stay bounded. For all others they grow with k, but slowly, as one expects.

### (h) Introduction, Sections 10 and 11

- 1.2 is right, also the consequence that E\_Λ is 2M-complemented in C(∂B₂), and "the same theorem holds with H\_k or H^∞(B₂)".
- 1.3 describes the proof correctly except for W1. 1.4 is right except for W2. In particular it says that the way in which different degrees fit together is not described.
- 1.5: both quotations are exact. The sentence on the polydisc agrees with Theorem C of the earlier text.
- Section 10: what is said about Bourgain (1989), Klemes and [DGMMM] agrees with the sources (Section 6 below). The reformulation of Klemes' theorem with windows [y,2y) is correct: a set with at most B points in every such window is a finite union of lacunary sets and a finite set.
- Section 11: the parts, verdicts and numbers of the earlier audits agree with the repository, except for the incomplete credit in W5.

## 4. Second derivations

### 4.1 Proposition 7.2 without sequences, with an explicit z₀

Let ξ, δ be as in the paper (they depend only on L), and choose

- N > max(8L, (L+1)/δ), G = (8L)^{2L}, η = κ/(2NG),
- z₀ ≥ max(4κω₀+1, 2L(4NG+1)).

*Proof.* If ω(u) \< 2ω₀, then J\_κ(u) contains at most 4κω₀+1 integers. Let ω(u) ≥ 2ω₀. Let d' be the sum for J\_κ(u), and let 𝒜₀ be the set of all residue classes in d and d', at most 2L, with ε̃ = ε for d' and ε̃ = −ε for d. For S ⊂ 𝒜₀ let Q\_S be the least common multiple of the moduli in S (Q\_∅ = 1), and F(S) = Σ\_{α∈S}ε̃\_α1\_{D\_α}. We call S *closed* if q\_β/gcd(q\_β,Q\_S) ≥ 8L for all β ∈ 𝒜₀∖S, and *good* if moreover NQ\_S ≤ κω(u)/2.

(i) *The intersection of good sets is good.* The number Q of the intersection divides the number Q of each of the sets. So for β outside one of these sets the quotient does not become smaller, and it stays at least 8L.

(ii) *F(S) = 0 on ℤ for every good S.* Let r ∈ ℤ and Q = Q\_S. Let a' and a be the values at r of the parts of S that come from d' and from d, so F(S)(r) = a'−a. Take r₁ ≥ u and r₂ ≥ k/2 as in Step 5 of the paper. In (7.3) the cosets in S have t = 1, and all others have t ≥ 8L. So |A(r₁,Q)−a'| and |A(r₂,Q)−a| are at most L/N+L/(8L) \< ¼. All blocks between r₁ and r₂ lie in windows with ω ≥ ω(u)/2 ≥ ω₀, so by (7.4) both densities are on the same side of ξ ∈ (¼,¾). Since densities are in [0,1], the integers a and a' are 0 or 1, and they are equal.

(iii) *Small moduli are in good sets.* Start with {α} and add any β with quotient less than 8L. After at most 2L−1 steps we have a closed set S\_α with Q ≤ Gq\_α. It is good if q\_α ≤ ηω(u).

(iv) Let U be the union of these sets S\_α. By inclusion and exclusion F(U) is a signed sum of the functions F(S), where S runs through the intersections of the sets S\_α. By (i) and (ii) it is 0. So on J\_κ(u) the function 1\_Λ−d = d'−d is a sum of at most 2L functions ±1\_D, where D is a point or a residue class with modulus greater than ηω(u). Each of them has at most 2κ/η+1 = 4NG+1 points in J\_κ(u). ∎

This needs no subsequences, no limits and no minimal class. The bound is explicit but far from sharp; compare the exact values for windows of constant length in Section 5.

### 4.2 Lemma 2.2 with rounding and one explicit isomorphism

After the reduction to X = ℓ\_∞^N with μ = λ² let t\_{iν}, ϑ, σ, R, p, q be as in the paper.

*The set σ.* Start with x = (ϑ,…,ϑ). As long as more than m+1 coordinates are in (0,1), there is a vector h ≠ 0, supported on these coordinates, with Σh\_ν = 0 and Σ|t\_{iν}|h\_ν = 0 for i = 1,…,m, because these are only m+1 linear equations. Move x along h until a coordinate becomes 0 or 1. All these sums stay the same. At the end Σx\_ν = ϑN and at most m+1 coordinates are in (0,1). So at least ϑN−(m+1) ≥ m coordinates are 1, and (2.1) follows as in the paper.

*The isomorphism.* Let w be an isomorphism of Y onto ℓ\_∞^σ with ‖w‖ ≤ 1 and ‖w^{−1}‖ ≤ μ, and V = 1−p−q+wp+w^{−1}q. V exchanges Y and ℓ\_∞^σ and is the identity on S. So V² = 1, and V maps ker p onto ker q. By Lemma 2.1(a)

U = (1−R)V(1−p) maps ker P onto ker R = ℓ\_∞^{N−m}, with the inverse U^{−1} = (1−P)V(1−q),

and ‖U‖‖U^{−1}‖ ≤ ‖V‖²(1+‖p‖)(1+‖q‖)(1+μ), where ‖V‖ ≤ 1+2‖p‖+(1+μ)‖q‖. This is an explicit function of μ. ∎

### 4.3 Lemma 5.5(a) in one step

Let ω = ω(u) ≥ 16, and let χ be a C² function with χ = 1 on J₁(u), χ = 0 outside J₂(u), 0 ≤ χ ≤ 1 and |χ''| ≤ Cω^{−2}. For p = Σc\_je^{ijt} with ‖p‖\_∞ ≤ 1 let f = Σχ(j)Φ(j,u)^{−1}c\_je\_j. For 0 \< v \< k the function f\_v comes from p by the multiplier χw\_v with w\_v(x) = Φ(x,v)/Φ(x,u) = e^{α+βx}. On J₄(u) ⊂ [0,k] we have w\_v ≤ 1/Φ(x,u) ≤ e^{32}. If x ∈ J₂(u), then x+2ω or x−2ω (according to the sign of β) is in J₄(u). So w\_v(x)e^{2ω|β|} ≤ e^{32}, and |w\_v'| ≤ e^{32}/(2ω), |w\_v''| ≤ e^{32}/(4ω²) on J₂(u). By Lemma 5.4 ‖f\_v‖\_∞ ≤ C for all v, so ‖f‖ ≤ C and ‖(P\_Λf)\_u‖\_∞ ≤ CM. The value of (P\_Λf)\_u at t = 0 is Σ\_{j∈Λ}χ(j)c\_j. So this functional of p has norm at most CM, and the theorem of Riesz gives the measure. ∎

Neither part (b) nor the factor ℰ of (5.4) is needed for this. Both are needed in Section 8, so I do not suggest a change.

## 5. Tests

These are tests, not proofs. No verdict depends on them. The programs and a part of the outputs are published with this report.

**Steps of the proofs.**

| Program | What was tested | Result |
|---|---|---|
| `sec5_tests.py` | Lemma 5.2 (20000 cases, k up to 10⁶, u near 0 and k), (5.3), Lemma 5.3, Lemma 5.4 (300 cases), 2(k+1)/(k+2) | no violation |
| `sec8_basis.py` | the whole construction of 8.2 for 1892 triples (k,q,p), k up to 10⁶: (8.2)–(8.4), supports, (8.7), (8.10), the number 122 | no violation; orthogonality up to 6·10^{−15}; the ratio of ‖f‖ and the maximum of the X\_{ϱ,l} is at most 40 on grids, without growth in k or q |
| `lemma91_test.py` | (9.1), (9.2), the disjoint union B, b-sparse sets, the choice of Q, the sets A\_I, Lemma 8.1(a) (about 30000 random cases, integers) | no violation |
| `second_derivations.py` | 4.1: 3000 random systems of moduli; exact gaps ξ = 5/12, δ = 1/12 for L = 1 and ξ = 732/1009, δ ≥ 0.0245 for L = 2. 4.2: 120 random projections. 4.3: norm of the multiplier | no violation; largest constant in 4.2: 22.5; multiplier norm at most 15.4 |

**Exact search for the core of Proposition 7.2** (`window_walk.cpp`, `window_walk2.cpp`, `window_walk0.cpp`). The proof in 7.2 also covers the simpler case of windows of constant length: on every window t, …, t+W−1 (t ≥ 0) the function 1\_Λ is a sum of at most L functions ±1\_D, and d is such a sum for the first window. Then the number of the j in a later window with 1\_Λ(j) ≠ d(j) is bounded by a number that depends only on L. I computed its largest value over all Λ, all d and all later windows by a complete search through all states.

| L | sums d | largest number of exceptions in a window |
|---|---|---|
| 1 | all | 4, for nine values of W from 6 to 27 |
| 2 | all | W for W ≤ 16; then 16, 18, 19, 20, 18 for W = 18, 20, 22, 24, 26, and 18, 19 or 20 for thirteen values of W from 28 to 64 |
| 2 | d = 0 | 9 or 10 for W from 26 to 64 |
| 3 | d = 0 | W for W ≤ 32; then 26, 29, 32, 34, 35, 37, 40, 42 for W = 36, 40, …, 64 |

(For L = 2 and W ≥ 28 the single points of d are not counted; this changes the number by at most 2.) So for L = 2 the number stays bounded, as the proposition says. For short windows the cosets can really drift away completely, and for L = 2 no bound below 20 is possible. For L = 3 the range W ≤ 64 is too short to show a bound. A separate program, written directly from the definition (`window_walk_check.py`), gives the same values for W ≤ 12 (L = 1) and W ≤ 9 (L = 2).

**Norm of P\_Λ for k up to 512** (`families.py`). Upper values from a convex program on grids, maximum over 7 points u near the middle.

| Λ | k = 64 | 128 | 256 | 512 |
|---|---|---|---|---|
| *of the form (1.2)* | | | | |
| 0 mod 2 or 0 mod 3 | 1.70 | 1.70 | 1.70 | 1.71 |
| 0, 1 mod 5 | 1.32 | 1.32 | 1.32 | 1.32 |
| squares | 1.13 | 1.10 | 1.09 | 1.08 |
| (0 mod 3) xor squares | 1.81 | 1.89 | 1.95 | 1.99 |
| (0 mod 2) xor one point per window | 1.84 | 1.89 | 2.04 | 2.11 |
| *not of the form (1.2) with bounded s, z* | | | | |
| j ≤ k/2 | 1.54 | 1.64 | 1.75 | 1.86 |
| even on the left, odd on the right | 1.83 | 1.93 | 2.06 | 2.18 |
| modulus grows by 1 in each window | 1.72 | 1.88 | 2.09 | 2.29 |
| class mod 3 moves in each window | 1.64 | 1.77 | 1.90 | 2.04 |
| ⌊nφ⌋, φ the golden ratio | 1.90 | 2.06 | 2.21 | 2.33 |
| {j²φ} \< 1/2 | 2.07 | 2.40 | 2.79 | 3.19 |
| random, density 1/2 | 2.09 | 2.42 | 2.72 | 3.24 |

Five more sets of the second kind (among them a random set with density 1/6) grow in the same way, with some fluctuation. For the fifth set the estimate in the proof of the converse gives the bound 1+√(2π) ≈ 3.5, up to a small error.

**Large k** (`large_k.py`). Here N(Λ) is the norm of the orthogonal projection of C(∂B₂) onto E\_Λ, sampled at 5 points u; ‖P\_Λ‖ ≤ N(Λ) ≤ 2‖P\_Λ‖.

| Λ | k = 10² | 10³ | 10⁴ | 10⁵ | 10⁶ |
|---|---|---|---|---|---|
| 0 mod 2 or 0 mod 3 | 3.28 | 3.33 | 3.33 | 3.33 | 3.33 |
| (0 mod 3) xor squares | 2.92 | 3.31 | 3.46 | 3.53 | 3.56 |
| (0 mod 2) xor one point per window | 3.00 | 3.60 | 3.73 | 3.78 | 3.78 |
| j ≤ k/2 | 2.41 | 2.84 | 3.35 | 3.86 | 4.38 |
| even on the left, odd on the right | 2.91 | 3.48 | 4.01 | 4.54 | 5.06 |
| modulus grows by 1 in each window | 2.05 | 2.58 | 3.80 | 5.18 | 6.60 |
| class mod 3 moves in each window | 2.62 | 3.64 | 4.41 | 5.17 | 5.86 |
| ⌊nφ⌋ | 3.29 | 4.26 | 5.18 | 6.12 | 7.05 |
| a pseudo-random set, density 1/2 | 3.44 | 5.65 | 9.40 | 16.0 | 27.9 |

The difference is clear. The first three rows converge. The next five gain about a constant amount for each factor 10, and the last one grows like a power of k.

**Search for a cheap transition** (`transition_search.py`). Λ consists of the even numbers on the left and the odd numbers on the right, and for |j−k/2| ≤ 2√k it is changed by a local search so that ‖P\_Λ‖ becomes small. The best values for k = 36, 64, 100, 144, 196 are 1.34, 1.42, 1.49, 1.54, 1.60 (each with an empty gap in the middle). They grow about like log k. This agrees with Theorem 1.2(a), which excludes a bounded transition.

## 6. Literature

Read at the places that are cited:

- J. Bourgain, Proc. ICM 1983, vol. 2, p. 947, and Acta Math. 152 (1984), p. 4: both quotations are exact. Theorem 5.1 of the second paper is reported correctly.
- J. Bourgain, preprint IHES/M/89/40: the windows (Section 2, (2.6)), the weight and its history, "natural candidates for a counterexample", and the larger class of P\_λ-spaces are as reported. Subsets Λ do not occur. The paper says correctly that Lemma 8.2 with q = 1 is his theorem.
- I. Klemes, Canad. J. Math. 39 (1987), pp. 1223–1224: the theorem and its origin as a conjecture of Pełczyński are as reported.
- B. Green, T. Sanders, arXiv:math/0611286v2, Theorems 1.1 and 1.2: as quoted.
- A. Defant et al., arXiv:2208.06467v1, Proposition 3.1.1: as reported. Chapter 3 does not describe the sets with bounded norm.

Only abstracts or reviews were available to me for Ryll–Wojtaszczyk, Bourgain (1985), Gröchenig–Walnut and Johnson–Schechtman. The sites of the AMS and of Project Euclid refused the automatic download, and I did not try again. The Acta paper and the preprint of 1989 I read as machine-readable text. I did not check the number "Proposition 1.1" in [RW] and the words "in a weak form for p = ∞" for [GW]. What the paper needs from [RW] is proved in 1.2 for B₂.

## 7. Comparison with the public note and its audits (after my own verdicts)

- The theorems are the same as in the first public text. My verdicts agree with its two audits ("valid with minor fixes" and "valid", no error in a proof).
- The parts that are new in the paper and belong to my part are Lemma 2.2, Theorem 6.1, the version of Proposition 7.2 with sequences, Lemma 5.4 and Step 1 of Lemma 9.1. I checked them as carefully as the rest. They are correct.
- Report 1 contains in its Section 4 another finite version of Proposition 7.2, with a minimal class and a pigeonhole argument for the scales. The one in 4.1 above is different. Remark 7.3 refers to report 1 correctly.
- Where report 1 and I computed the same number N(Λ), the values agree (k = 1000: 2.84 for j ≤ k/2, 3.48 for even and odd).

## 8. Is the paper readable?

Yes, for an expert. The proofs are complete, and the constants are named where they are chosen. The hardest passage is Step 3 of Proposition 7.2; the example in Section 2 (optional remarks) would help. No passage is superfluous. Remarks 6.2 and 7.3 are not needed for the proofs, but they are useful and short.

## 9. What I did not check

- The theorem with K = 1 in Remark 6.2 and the statement on the polydisc in 1.5: I only compared them with the statements in the repository.
- The theorems of Cohen and of Green and Sanders are taken as known.
- The claims in Section 10 that no earlier answer was found: I did not repeat the search.
- The .tex was not compiled again. In the given PDF there are no broken references.
