*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SECOND-PROOF-GAP.md`, Sections 5 to 9; the other sections were given to another auditor. Its corrections F1 to F7 are carried out in `SECOND-PROOF-GAP.md`, with three changes: the scope in the heading (F1) had been corrected before, and only the addition on part (a) is new; the remark of F2 on torsion and orientation stands there in the words of the first report; one phrase of F5 is reworded. The sentence named in finding 7 is changed, too, and the sentence of the sheet that is quoted in Section 3 (1) has been made more exact after the first report. The programs are in `checks/second-proof-gap-audit-2`. sha256 of the original report: 4f664159eb236913585d417b66867e5cdb68636bc19c83429eead5ea41ccfdb2.*

# Audit of `SECOND-PROOF-GAP.md` (P402), Sections 5 to 9

Auditor: an outside AI agent, 31 December 2026. I did not take part in the work on this problem and I have not seen drafts or

other reports. I formed my opinion before I looked at the first proof; of the paper with the first proof I read only the introduction (for the statements) and the provenance paragraph.

**Object.** `SECOND-PROOF-GAP.md`, 84392 bytes, sha256 `78026faa497272248bf01372e0ba29623a81a46b6e3bda9a0272fd074fc341d5` (checked; the file in the public

folder `source/hunt-2026-12-29/targets/p402` is identical), and the sheet of P402 (`problem.tex`). My part: Section 5 (proof of Theorem C), Section 6 (Theorems B and A,

Corollary D, the example), Sections 7, 8, 9, and the interface with Sections 1 to 4.

## 1. Verdict

**Part as a whole: VALID WITH MINOR FIXES.** I found no error and no gap in a proof. The proofs of Theorems C, B, A and of Corollary D are complete,

given the quoted literature, and no step of a proof has to be changed. The fixes concern the scope stated in the header, a missing credit, a

claim of novelty and some wordings (exact pairs in Section 7). As far as my part goes, item (1) of the sheet has a complete second proof.

| item | verdict |
|---|---|
| 5.1, order and choice of the parameters (P1)–(P7) | VALID |
| 5.2, reduction of Theorem C to the Claim (5.6), with (5.1)–(5.5) | VALID |
| Lemma 5.1 and (5.7) | VALID |
| 5.4, case (a), (5.8)–(5.10), verification of (S0)–(S2) | VALID (one wording, pair F3) |
| 5.5, case (b), (5.11)–(5.14), use of (Q2) and of Lemma 4.3 | VALID |
| Claim (5.6) | VALID |
| Theorem C | VALID |
| Theorem B | VALID |
| Theorem A | VALID |
| Corollary D | VALID |
| example after Corollary D | VALID |
| Section 7 (which constant depends on what) | VALID WITH MINOR FIXES (F4) |
| Section 8 (critical examples; no part of the proof) | VALID |
| Section 9 (settled / not settled, credits) and the header | VALID WITH MINOR FIXES (F1, F2, F5, F6, F7) |

Interface: Proposition 2.1 and Lemmas 3.1, 3.2, 4.1, 4.2, 4.3 are stated in the form in which my part uses them. They belong to the other auditor. I

re-derived them once, quickly, and found no gap. For Lemma 4.2, on which the case "orthogonal total direction" rests, I give a second proof (Section 5).

## 2. Findings

None of them touches a proof.

1. **Header: "second proof of Theorem 1 and of Corollary 1" is slightly too strong** (scope; minor). In this text "group" means torsion-free. In the paper,
   parts (a) (bound for the operators B\_T on L²(μ)) and (b) (fractal uncertainty principle) of Theorem 1 are stated for all non-elementary convex
   cocompact Γ ⊂ PSL₂(ℂ) with δ₀ ≤ δ \< 2, torsion allowed; only (c), the gap, assumes that Γ is torsion-free. The paper itself describes the second
   proof correctly ("Theorem 1(b), (c), for torsion-free groups, and of Corollary 1").
   *Repair (complete):* by Selberg's lemma Γ has a torsion-free subgroup Γ′ of finite index; it has the same limit set and critical exponent, and the measure with
   (3.6) for Γ satisfies (3.6) for Γ′, which is all that the proof uses. Part (a) is the bound ‖B\_{0,0}‖ ≤ Ch^{ε₁} in Section 6. Pairs F1, F2.
   The sheet is not affected: its item (1) is about torsion-free groups.
2. **Orientation** (minor). The claim was given to me for groups of isometries of ℍ³; the text, like the sheet and the paper, treats Γ ⊂ PSL₂(ℂ). For
   torsion-free Γ with orientation-reversing elements Theorem A follows by passing to the double cover. Included in F2.
3. **"B implies A by [DZ, Theorem 3]"** in Section 0 (wording). If 1−δ+ε₁ ≤ 0, Theorem B gives nothing to which Theorem 3 of [DZ] applies, and A is [DZ, (1.2)].
   Section 6 says this correctly. Included in F2.
4. **Missing credit** in Section 9, "Related results" (minor). For single groups the first improvements of the Patterson–Sullivan gap are due to Naud (surfaces)
   and to Stoyanov (Nonlinearity 24 (2011), higher dimensions): see the introduction of [DZ], Backus–Leng–Tao (after Theorem 1.6) and
   Baker–Khalil–Sahlsten (subsection on gaps). The text names only later work. Pair F5.
5. **"New here … Theorems A–C and Corollary D"** in Section 9 (minor). Theorems A, B and Corollary D are Theorem 1(b), (c) and Corollary 1 of the paper in the
   same collection. New compared with it are Theorem C and the method. Pair F6.
6. **Wordings** (optional). In the proof of (S2), "none of them is popular" should be "the one that contains arg ζ\_{c,d}(b) is not popular" (F3; the count
   4τ^{λ−δ} is right). The list in Section 7 omits C₁ and ρ, on which the constants of Section 6 depend (F4; the convention at the start of Section 3 names
   them). "Exact analogue of [BD, Theorem 1]": that theorem is about zeros of the Selberg zeta function, this text is about resonances (F7).
7. The sentence "Nobody has read the text after the last edits" (end of Section 9) is out of date after the present audits.

## 3. Answers to the additional questions

**(1) What of the sheet has this second proof?** Item (1), and all of it. The sheet says: for every δ₀ ∈ (0,1) there is ε(δ₀) > 0 such that for torsion-free Γ

with δ₀ ≤ δ \< 2 and 1−δ+ε > 0, for each ε₁ > 0 only finitely many resonances have Im λ > −(1−δ+ε)+ε₁. As Re s = 1+Im λ, Theorem A gives this with

the same ε, even with ε₁ = 0. The addition "there is an absolute constant η > 0 such that all these manifolds with 1 ≤ δ ≤ 1+η have a gap of size at least η" is Corollary D with η = ε\_D

(which needs no lower bound for δ). Theorem B is the uncertainty principle behind it. Items (2) and (3) have other second proofs, which I did not audit; items (4) to (11)

are not touched by this text. The sentence of the sheet "Four other AI agents, who were given only the statements, found independent proofs of (1), (2) and

(3)" is right as far as (1) is concerned. (That the author saw only the statement cannot be checked from the file, and I have not compared the two proofs.)

**(2) Unpublished input?** None is used in a proof. (Q1)–(Q6) are published. The preprints of Peng–Wu, Baker–Khalil–Sahlsten, Jin–Zhang–Zhang and Z. Tao are

named only as related work. No result of this collection is used.

**(3) The delicate steps named at the end of the text.** Points 2, 3 and 5 are in my part: correct, see 4.1, 4.4, 4.5. Points 1 and 4 (interface): correct, see 4.7 and Section 5.

**(4) Interface.** See 4.7.

**(5) Corrections.** Section 7.

**What exactly is proved about resonances.** For each torsion-free Γ with δ\_Γ ≥ δ₀ there are finitely many poles of the resolvent in {Re s > δ\_Γ−ε}, ε = ε(δ₀). Their

number, and the height |Im s| above which there are none, depend on Γ; the text does not claim more. Every pole has finite multiplicity, so the statement is the same with and without

multiplicities. The text does not use a bound for a transfer operator; the chain is Theorem C → bound on L²(μ) → uncertainty principle → [DZ, Theorem 3].

**Fuchsian groups and groups near them.** If Λ lies in a circle Q, then for given (c,d) all numbers ζ\_{c,d}(b) have the same argument mod π up to Cτ, so they lie in at most four

arcs, and the letters in unpopular arcs have mass ≤ 4τ^λ. So the types of case (a) have small mass, case (b) carries the sum, and S is, mod π, the angle at y between Q

and the circle through X, X′, y. For groups near a Fuchsian group nothing changes in the exponents; the deviation from Q enters only C and τ₀. The proof never asks

which case occurs: types (2^m) and classes (Cτ^{−λk\_R}) are summed trivially.

## 4. The check, line by line

### 4.1 Parameters

I first wrote down, without using (P1)–(P7), the inequalities that the argument needs. Let N = τ^{−ν} be the frequency in case (a).

| needed for | inequality | satisfied because |
|---|---|---|
| (S2): the strip of width N^{−ε\_∗} has angle ≤ Cτ | νε\_∗ ≥ 1 | ν = n₂+0.95, n₂ = ⌈1/ε\_∗⌉ |
| (S2): τ^{λ/2} ≤ N^{−λ′} | νλ′ ≤ λ/2 | λ′ = λ/(2n₂+2) |
| (S1) down to scale 1/N by Lemma 5.1 | 2n₀ ≥ ν | n₀ ≥ n₂+2 |
| error of the linearisation Nτ^{n₀} ≤ τ | n₀ ≥ ν+1 | n₀ ≥ n₂+2 |
| case (a): k\_C free words with gaps | n₀k\_C+1 non-flat blocks among the first m−n₁; 3(n₀−n₁)+1 ≥ n₀ | m = k\_R+n₀k\_C+n₁, n₀ = 3n₁−1 |
| case (a): range of the frequency η | 2ε₆ \< νε\_C | ε₆ ≤ ε\_C/4 |
| case (b): frequency τ^{−0.95} | h^{−1}τ^{n\_b} = τ^{−0.95} | definition of τ |
| (b1): frequency after multiplication by cos S | 0.05−2ε₆ > 0.04 | ε₆ ≤ 1/500 |
| (b1): regularity in the range of σ in (Q2) | 0.04ε\_R > ε₇ | ε₇ ≤ 0.03ε\_R |
| (b1): number of classes against the gain | λk\_R \< 0.04ε\_R | λk\_R = 0.01ε\_R |

So the order that has to be respected is: (k\_R, ε\_R) from κ₁; λ from (k\_R, ε\_R); ε\_∗ from κ alone; n₂, n₁, n₀ from ε\_∗; λ′ from λ and n₂; (k\_C, ε\_C) from (κ, λ′); then m and the word

lengths; ε₅ from n\_b. This is the order (P1)–(P7). There is no circle: λ is fixed by the *real* theorem, ε\_∗ does not depend on λ, and n₀, which enters m through n₀k\_C, depends on ε\_∗ only.

No exponent depends on Γ: the exponents are chosen for δ₀, and δ enters through r^δ ≤ r^{δ₀} for r ≤ 1.

### 4.2 Reduction (5.2)

* φ′ = 2(X−X′)/((y−X)(y−X′)) and the Taylor formula: checked.
* (5.1): the arcs are disjoint and #S\_τ ≤ Cτ^{−δ}. This is right also if λ > δ (then every arc that contains a letter is popular).
* Types: the type is a function of the first M₀ letters. (3.9) is applied with l = M₀ and then, for each type separately, with l = n(ω)−M₀ to a bounded Borel function of z; W(𝐠;𝐠′z)W(𝐠′;z) = W(𝐠𝐠′;z) by
  definition. So different lengths for different types are allowed.
* Replacement by W₀: at most Cτ^{−nδ} words, error Cτ^{nδ+1} for each, and |a(x,𝐠z)−a(x,x\_{g₁})| ≤ C\_aCτ. Correct.
* (5.2), (5.3): Cauchy–Schwarz with the weights τ^δW₀ (total mass ≤ C) leaves the factor τ^{−δ}W₀|aa′|²w\_{g\_n}(z)w\_{g\_n}(z̃) ≤ Cτ^{nδ}. Correct.
* (5.4), (5.5): from (3.1), Lemma 3.2(b) and |x\_{g₁}−X|, |x\_{g₁}−X′| ≥ 2c₁. The constants depend on c₁, as announced.
* The removed sets have measure ≤ Cτ^{ε₆δ₀}. The final exponent is right because τ^ε = h^{ε/(n\_b+0.95)} ≤ h^{ε/(n\_b+1)}.

### 4.3 Lemma 5.1 and (5.7)

ζ̂(𝐛)/ζ̂(𝐛̃) = ϰ²(1+(p−p̃)/(X\_𝐝−p))² with ϰ² = c\_{𝐚𝐛}/c\_{𝐚𝐛̃}: checked. If |p−p̃| ≤ σ^{1/2}, then for fixed 𝐛̃ there are at most Cτ^{−l₂δ}σ^{δ/2} words 𝐛, because

p\_{𝐚𝐛} = p\_𝐛+O(τ^{l₂}) and σ^{1/2} ≥ τ^{l₂}. If |p−p̃| > σ^{1/2}, the square root is within Cσ of ±1; for each sign the points X\_𝐝 lie in a disc of radius Cσ/|p−p̃| ≤ Cσ^{1/2}, and σ^{1/2} ≥ τ^{l₃}. In both cases

the contribution to τ^{l₃δ}Σ\_𝐝A\_σ is ≤ Cσ^{δ/2} ≤ Cσ^{δ₀/2}. The two signs are the point that is new compared with [BD, Lemma 2.16]; they are treated. (5.7): the sum of σ^{δ₀/2−κ₁} = σ^{δ₀/4} over dyadic

σ ≤ τ^{ε₇}; the factor 2 in the definition of "regular" covers the other σ. Correct.

### 4.4 Case (a)

* Blocks: there are fewer than k\_R flat blocks, so at least (m−n₁)−(k\_R−1) = n₀k\_C+1 non-flat ones among the first m−n₁; every n₀-th of them gives j₁ \< … \< j\_k with gaps ≥ n₀.
* Lengths: 𝐛\_i has 2+3(n₁−1) = n₀ letters; |𝐚\_i| = 3(j\_{i+1}−j\_i−n₁)+1 ≥ 6n₁−2 ≥ n₀ for 1 ≤ i \< k; |𝐚₀| ≥ n₀+1; |𝐚\_k| ≥ n₀+3.
* Product structure: every block lies in one 𝐛\_i or in one 𝐚\_i, except the blocks j\_i, whose first letter c is the last letter of 𝐚\_{i−1} and whose other two letters begin 𝐛\_i. Flatness of a triple depends on the triple only, admissibility and
  W₀ on pairs of neighbours, a(x,x\_{g₁}) on 𝐚₀, and w\_{g\_n}(z)w\_{g\_n}(z̃) on 𝐚\_k. So for fixed 𝐀 the condition and the weight are products over i. Correct.
* (5.8): y\_{i+1} = 𝐚\_i(v) is within Cτ^{|𝐚\_i|} ≤ Cτ^{n₀} of X\_{𝐚\_i} by Lemma 3.2(a),(d); the exponents add up to n\_a; the error is O(τ^{n₀−ν}+τ^{n\_a−ν}) = O(τ). Correct.
* (S1): ν\_i(B(w,r))² ≤ CA\_{2r} ≤ Cr^{κ₁} for 1/N ≤ r ≤ ½τ^{ε₇}, which gives the exponent κ = κ₁/2; for larger r the right side of (S1) is ≥ 1, because κε₇ \< ε\_C. Correct.
* (S2): 𝐛\_i = (b,d,𝐛⁺). By the chain rule arg ζ̂\_i = arg ζ\_{c,d}(b) + (a function of 𝐚\_{i−1}, d, 𝐛⁺, 𝐚\_i) + O(τ). So for fixed (d,𝐛⁺) the number arg ζ\_{c,d}(b) lies in two fixed arcs of length Cτ, hence in at most four arcs of 𝒥, and
  since the triple is non-flat each of them contributes fewer than τ^{λ−δ} letters. Mass ≤ Cτ^{n₀δ}·τ^{−(n₀−1)δ}·4τ^{λ−δ} = Cτ^λ. Correct. It is essential, and it is the case, that the free word begins with the middle letter of the non-flat block.
* Pairs (𝐚\_{i−1},𝐚\_i) that are not regular: (5.7) for each fixed 𝐚\_{i−1}, trivial sums over the rest. Correct.

### 4.5 Case (b)

* The free letters b\_j, j ∈ ℐ, are the middle letters of disjoint triples. So they are not neighbours of each other, and the types of all other blocks depend on 𝐀 only. Neither g₁ nor g\_n is free (n₀ \< index ≤ M₀ \< n\_b). Product structure: correct.
* (5.11): the points y\_{i+1}, ỹ\_{i+1} are within Cτ of x\_f, where f is the first letter of the next syllable and never free. For e\_i = c\_jb\_j this gives exactly ζ\_{c\_j,d\_j}(b\_j). (5.12): |η|τ ≤ Cτ^{0.05}, h^{−1}τ^{2n\_b} ≤ τ. (5.13): |η|τ^{0.97} ≤ Cτ^{0.02}. Correct.
* (b1): |η′| ≥ C^{−1}τ^{−0.05+2ε₆} ≥ τ^{−0.04}. For σ in the range of (Q2) one has σ ≥ C^{−1}τ^{0.95}, so the error τ^{0.97} of the arcs is harmless, and σ\_min = τ² ≤ 2σ ≤ τ^{ε₇}. Hypothesis and conclusion of (Q2) are absolute bounds, so classes of small mass do
  no harm. The choice of C₀ is not circular: a larger C₀ only shrinks the range of σ. Sum over ≤ Cτ^{−0.01ε\_R} classes: Cτ^{0.03ε\_R}. Correct.
* (b2): S is constant on a class (for fixed 𝐀, z, z̃, x, x′); ‖S−π/2‖ ≤ (π/2)τ^{0.9}, and ⟨φ′(y)(y−ỹ)⟩ = S+O(τ^{0.97}) mod π by (5.11). So (4.11) holds. The other conditions in 𝒟(X,u) follow from w(𝐠) ≠ 0. Every word belongs to one class, so the sum
  of the weights is at most the counting term in (5.14), and Lemma 4.3 with n = n\_b bounds its integral over (x′,z,z̃) by Cτ^{ε₅}. Correct.

### 4.6 Sections 6 to 9

* *Theorem B.* The unitary map v ↦ (2/(1+|w|²))·v∘Σ gives the kernel G as stated; the three unimodular factors split off. The product of B\_{t,s} and its adjoint has the kernel in (0.1) with u = t−s, |u| ≤ 4H ≤ 1, a(x,y) = G(x+t,y+s); C\_a and c₁ depend on χ only. Schur's test and
  Cauchy–Schwarz give ‖B\_{t,s}‖ ≤ Ch^{ε₀/4}. From μ to Lebesgue measure I recomputed every power: ∫\_{Λ(H)}|ℬf|² ≤ CH^{−δ}·H²·(h^{−2}H^{−2δ}h^{2ε₁}H²·H^δ)‖f‖² = CH^{4−2δ}h^{−2+2ε₁}‖f‖². This is (6.1), and ρ(2−δ)−1+ε₁ = (1−δ+ε₁)−(1−ρ)(2−δ). It
  holds for every ρ ∈ (0,1), with ε₁ independent of ρ, C₁, χ. This is what [DZ, Definition 1.1] asks for (for each ϵ one ρ, then all C₁, χ). Correct.
* *Theorem A.* If δ \< 1+ε₁, then β = 1−δ+ε₁ > 0, and [DZ, Theorem 3] with ϵ = ε₁/2 gives finitely many poles in Im λ > −β+ε₁/2, that is, Re s > δ−ε₁/2. If δ ≥ 1+ε₁, then δ−ε > 1 and [DZ, (1.2)] applies. Correct.
* *Corollary D.* The cases δ \< 1−ε\_D and 1−ε\_D ≤ δ ≤ 1+ε\_D, with ε\_D ≤ ½ and 2ε\_D ≤ ε(½). Correct.
* *Example.* Klein's combination theorem applies because the Γ₁-translates of the two discs are disjoint. For s > 1 the sums over alternating words are bounded by Σ\_k(C\_s|c|^s)^k, so δ\_Γ → 1; δ\_Γ > 1 because Γ₁ is of divergence type and Λ\_{Γ₁} ≠ Λ\_Γ. Correct.
* *Section 7.* I followed each exponent through the text; the list is right, up to F4. The exponents c\_∗, c₃, ε₅ use only γ = δ₀ and n. Constants of Γ enter Υ = Cρ^{−c} only as factors.
* *Section 8.* All statements on circles checked by hand. For Λ ⊂ Q and u ≠ 0 Lemma 4.3 can be seen directly: for y ∈ Q there is exactly one circle O\_y through X that is orthogonal to Q at y; a bad x′ has x′+u ∈ O\_y ∩ (Q+u), which contains at most one point different
  from X, unless O\_y = Q+u, and this happens for at most two points y.

### 4.7 Quoted theorems and interface

Read in the arXiv versions named in the text: [DZ] 1504.06589v3 (Definition 1.1, (1.2), (1.3), Theorem 3; Section 4: M = Γ\ℍⁿ a convex cocompact hyperbolic manifold), [BD] 1704.02909v2 (Theorem 1, Lemma 2.16, Proposition 3.2, Section 4), He 1611.09639v2 (Theorem 3 and its proof), Tao

math/0601431v3 (Theorem 5.2), Petridis 1101.3507v3 (Theorem 1.2, triangle inequality), Li–Naud–Pan 1902.01103v1 (2.2, Remark 1.2). All are quoted correctly, and their hypotheses hold where they are used; a web search showed no erratum to [BD] or to He's paper. In particular: (Q2) is used for measures of mass ≤ C₀ on [C₀^{−1},C₀] with the energy form of

the hypothesis, as in [BD]; (Q3) asks for irreducibility only at the one scale t^ϵ, and its proof covers sets A ⊂ ℂ ⊂ End(ℝ²) (one of the model algebras there is M\_{n/2}(ℂ)), so ε\_∗ depends on κ only. Z. Tao, 2403.19550v2, Appendix A: "It is an open problem whether such manifolds have an essential

spectral gap": quoted correctly. The Zenodo record of Peng–Wu was not accessible from my machine; I read its abstract at DataCite, which agrees with what the text says.

My part uses: Proposition 2.1 for N ≥ N₀(κ,λ′) and measures of mass ≤ 1; (3.1)–(3.9); Lemma 3.1(c),(d); Lemma 3.2(a)–(e), including X\_𝐠 and the bound for the number of words with the same product; Lemma 4.3 for n = n\_b and all |X| ≤ R₀+1, |u| ≤ 1. Each is stated in this form.

## 5. A second derivation of the critical step

The step without which the theorem would fail is the exclusion of an orthogonal total direction (case (b2)). It rests on Lemma 4.2: if many b ∈ S\_τ have q\_b near a circle Q₁ and p\_b near a circle Q₂, with precision τ^{0.85}, and b(Q₂) meets Q₁ under one and the same angle β, then β ≈ 0.

Here is a proof that does not use the contact lemma 4.1. Notation and hypotheses are those of Lemma 4.2. Υ = Cρ^{−c} may grow a bounded number of times, and e := τ^{0.35}.

**(i) Three points.** Let M(w) = A−B/(w−P), and N likewise, with |A|, |B|, |B|^{−1}, |P| ≤ Υ. Let w₁, w₂, w₃ ∈ B(0,Υ) have mutual distances ≥ Υ^{−1} and distances ≥ Υ^{−1} from both poles, and let |Im M(w\_a)|, |Im N(w\_a)| ≤ e. Let w ∈ B(0,Υ) have distance ≥ Υ^{−1} from the pole of M.

(α) If w has distance ≥ Υ^{−1} from the pole of N and |Im N(w)| ≤ e, then |Im M(w)| ≤ Υe and ‖⟨M′(w)⟩−⟨N′(w)⟩‖ ≤ Υe.

(β) If w is the pole of N, then |Im M(w)| ≤ Υe.

*Proof.* Number the points such that w is not close to w₂, w₃. The cross ratio κ = (w−w₁)(w₂−w₃)/((w−w₃)(w₂−w₁)) equals the cross ratio of the images under N. These are within e of real numbers (in case (β) N(w) = ∞ and κ = (N(w₂)−N(w₃))/(N(w₂)−N(w₁))), so κ is within Υe of a real number. The same

holds for κ′ = κ(M(w₂)−M(w₁))/(M(w₂)−M(w₃)), and M(w) = M(w₃)+(M(w₁)−M(w₃))/(1−κ′) with |1−κ′| ≥ Υ^{−1}. This gives the bound for Im M(w). For the directions write the second identity in (4.3), with p = w, z₁ = w₂, z₂ = w₃, for M and for N, and divide: M′(w)/N′(w) is a product of numbers with

modulus in [Υ^{−1},Υ] that are within Υe of real numbers. ∎

**(ii) The maps.** For b = b′b″ ∈ ℬ (Lemma 3.1(e)) put N\_{b′} = τ^{−1/2}(M₁∘b′−Re M₁(q\_{b′})) and K\_{b″} = τ^{−1/2}(M₂∘b″^{−1}−Re M₂(p\_{b″})). They have the form in (i): the coefficients B are τ^{−1/2}c\_{b′}M₁′(q\_{b′}) and τ^{−1/2}c\_{b″}M₂′(p\_{b″}), the poles are p\_{b′}+O(Υ√τ) and q\_{b″}+O(Υ√τ), and the

values at ∞ are O(Υ). Since b′(q\_{b″}) = q\_b and b″^{−1}(p\_{b′}) = p\_b, (4.6) gives

(1) |Im N\_{b′}(q\_{b″})| ≤ e and |Im K\_{b″}(p\_{b′})| ≤ e (this is τ^{0.85}/√τ),

and (4.7), (4.8) give

(2) ⟨(N\_{b′})′(q\_{b″})⟩+⟨(K\_{b″})′(p\_{b′})⟩+2⟨q\_{b″}−p\_{b′}⟩ = β+O(Υ√τ).

Geometrically N\_{b′} describes the circle b′^{−1}(Q₁), and K\_{b″} the circle b″(Q₂). Recall |q\_{b″}−p\_{b′}| ≥ A₀^{−1}.

**(iii) Popular circles.** Let 𝒢 be the set of the pairs (b′,b″), b ∈ ℬ. Its measure is ≥ ρ, if S\_{√τ} carries the measure τ^{δ/2}#. By Cauchy–Schwarz there are b′₀ and a set I₁ of letters b′, of measure ≥ Υ^{−1} and with |p\_{b′}−p\_{b′₀}| ≥ Υ^{−1}, such that for b′ ∈ I₁ the set {b″ : (b′,b″), (b′₀,b″) ∈ 𝒢} has measure

≥ Υ^{−1}. Let 𝒢₁ be the set of the pairs (b′,b″) with b′ ∈ I₁ and (b′,b″), (b′₀,b″) ∈ 𝒢. In the same way there are b″₀ and a set L₁ of letters b″, of measure ≥ Υ^{−1} and with |q\_{b″}−q\_{b″₀}| ≥ Υ^{−1}, such that for b″ ∈ L₁ the set {b′ : (b′,b″), (b′,b″₀) ∈ 𝒢₁} has measure ≥ Υ^{−1}. Put N = N\_{b′₀} and

K = K\_{b″₀}. By (3.7) a set of measure ≥ Υ^{−1} contains three letters whose points q (or p) have mutual distances ≥ Υ^{−1}. So, by (1), (i) applies to N\_{b′} and N for b′ ∈ I₁, with three points q\_{b″}, and to K\_{b″} and K for b″ ∈ L₁, with three points p\_{b′}.

**(iv) The two circles coincide.** Let b″ ∈ L₁. The pole of K\_{b″} is within Υ√τ of q\_{b″}, so (i)(β) for M = K and N = K\_{b″} gives |Im K(q\_{b″})| ≤ Υe. Also |Im N(q\_{b″})| ≤ e, because (b′₀,b″) ∈ 𝒢. As L₁ has measure ≥ Υ^{−1}, there are three such points with mutual distances ≥ Υ^{−1}. So (i) applies to K and N.

**(v) The angle.** Take b″ ∈ L₁ and b′ with (b′,b″), (b′,b″₀) ∈ 𝒢₁, and put q = q\_{b″}, p = p\_{b′}. By (i)(α) ⟨(N\_{b′})′(q)⟩ = ⟨N′(q)⟩+O(Υe) and ⟨(K\_{b″})′(p)⟩ = ⟨K′(p)⟩+O(Υe) = ⟨N′(p)⟩+O(Υe), and |Im N(q)|, |Im N(p)| ≤ Υe. By (2) and the first identity in (4.3)

β = ⟨N′(q)⟩+⟨N′(p)⟩+2⟨q−p⟩+O(Υe) = 2⟨N(q)−N(p)⟩+O(Υe) = O(Υe), because N(q) and N(p) are nearly real and |N(q)−N(p)| ≥ Υ^{−1}. ∎

In words: for most b′, b″ the circles b′^{−1}(Q₁) and b″(Q₂) are one and the same circle, so b(Q₂) = b′(b″(Q₂)) and Q₁ = b′(b′^{−1}(Q₁)) form no angle. This confirms the lemma with its exponent 0.35 = 0.85−0.5, and it shows why a precision better than √τ is needed.

## 6. Attempts to break the statements

* *Does the argument prove too much?* For the phase Im(xy) and Λ ⊂ ℝ the analogue of Theorem C is false. The argument stops where it should: in Step 0 of Lemma 4.3 the condition for two points X′ then says nothing about y, and there is no circle through y. On S³, with two linked circles, where
  the gain in the uncertainty principle is not uniform, it stops at the same place: two circles through X and y that are orthogonal to the same direction at y need not coincide. So the special phase and the dimension d = 2 are really used.
* *Upper bounds.* For suitable a the left side of (0.1) is ≥ ch^δ (take |x−x′| ≤ c′h), so ε₀ ≤ δ₀ is necessary; the text has ε₀ ≤ ε₆δ₀/(n\_b+1). The exponent in [DZ, Definition 1.1] is at most 1−δ/2, so ε₁ ≤ δ₀/2 is necessary; this holds, too.
* *Cocompact Fuchsian groups, exactly.* Separation of variables on dr²+cosh²r·g\_S gives the resonances s = ½−k±i(μ\_j−¼)^{1/2}, k = 0, 1, …, for the eigenvalues μ\_j > 0 of the surface, and s = 1. So there are finitely many with Re s > ½ and infinitely many with Re s = ½. This agrees with Theorem A for δ = 1 and shows
  ε(δ₀) ≤ ½.
* *Computer experiments (no proof; the programs are in `checks/second-proof-gap-audit-2`).* Exact rational arithmetic, about 3000 random cases: (3.1)–(3.3), (4.3), (4.13), the derivative of the phase, the ratio in Lemma 5.1, the chain rule in (5.9). Four Schottky groups with δ ≈ 0.63 (Fuchsian; one or two generators that turn ℝ by a right angle;
  near Fuchsian): the left side of (0.1), maximised over 70 pairs (x,u), falls like h^{0.36} to h^{0.53} for 10^{−3} ≤ h ≤ 10^{−1}. (5.11) holds with a median relative error between 1.0τ and 1.3τ (10^{−4} ≤ τ ≤ 10^{−2}). The averages in Lemma 5.1 (for l₁ = l₂ = l₃ = 1) are at most 2.5σ^{δ/2}. The measure in Lemma 4.3 is of the order τ^{0.87} for n = 1, 2, 4, also for u ≠ 0. For
  Lemma 4.2: with precision τ^{0.85} the share of letters near ℝ at both ends whose angle is not small tends to 0; with precision τ^{0.45} it stays near 0.2 in one example. So the condition "better than √τ" is natural.

## 7. Corrections (each old text occurs exactly once in the file)

**F1** (header, scope of the claim; should be made)

old:

````text
It is an independent second proof of Theorem 1 and of Corollary 1 of `papers/p402-uniform-fractal-uncertainty-kleinian-groups.pdf`, by a different route.
````

new:

````text
It is an independent second proof, by a different route, of Theorem 1 for torsion-free groups and of Corollary 1 of `papers/p402-uniform-fractal-uncertainty-kleinian-groups.pdf`. (Part (a) of that Theorem 1 is the bound for B<sub>t,s</sub> in Section 6 with t = s = 0, with χ in the place of G and T = 2/h; for groups with torsion see the remark after Corollary D.)
````

**F2** (Section 0, after Corollary D: when (1.2) of [DZ] is needed; torsion and orientation; should be made (the remark closes the difference between the scope of this text and Theorem 1(a),(b) of the paper))

old:

````text
C implies B (Section 6, as in [BD, §4]), B implies A by [DZ, Theorem 3], and D follows from A with δ<sub>0</sub> = ½ and [DZ, (1.2)].
````

new:

````text
C implies B (Section 6, as in [BD, §4]), B implies A by [DZ, Theorem 3] (and by [DZ, (1.2)] if δ<sub>Γ</sub> is so large that the exponent in B is not positive), and D follows from A with δ<sub>0</sub> = ½ and [DZ, (1.2)].

*Remark (torsion and orientation).* Theorems B and C hold also for groups with torsion. By Selberg's lemma such a group Γ has a torsion-free subgroup Γ′ of finite index; Γ′ is convex cocompact and has the same limit set and the same critical exponent, and the measure with (3.6) for Γ has the property (3.6) for Γ′, which is all that the proof uses. Theorem A and Corollary D hold also for torsion-free convex cocompact groups Γ of isometries of ℍ<sup>3</sup> that contain orientation-reversing elements: the subgroup Γ<sup>+</sup> of the orientation-preserving elements has index 2 and the same limit set and critical exponent, and every resonance of Γ\\ℍ<sup>3</sup> is a resonance of the double cover Γ<sup>+</sup>\\ℍ<sup>3</sup>.
````

**F3** (5.4, verification of (S2), wording; optional)

old:

````text
hence in at most four arcs J ∈ 𝒥; none of them is popular for (c,d), because (c,b,d) is non-flat.
````

new:

````text
hence in at most four arcs J ∈ 𝒥 that do not depend on b; the one that contains it is not popular for (c,d), because (c,b,d) is non-flat.
````

**F4** (Section 7, list of the parameters on which the constants C depend; optional)

old:

````text
* **On Γ (and c<sub>1</sub>, C<sub>a</sub>, χ):**
````

new:

````text
* **On Γ (and c<sub>1</sub>, C<sub>a</sub>, and in Section 6 χ, C<sub>1</sub>, ρ):**
````

**F5** (Section 9, related results: missing credit; should be made)

old:

````text
That some gain ε(Γ) > 0 exists for each single group is known: for Zariski dense groups see
````

new:

````text
That some gain ε(Γ) > 0 exists for each single group is known. The first such gains are due to Naud (surfaces) and to Stoyanov (Nonlinearity 24 (2011), higher dimensions), by Dolgopyat's method; I quote this from the introduction of [DZ] and from the text after Theorem 1.6 of Backus–Leng–Tao. For Zariski dense groups see
````

**F6** (Section 9, claim of novelty; should be made (Theorems A, B and Corollary D are also in the paper of the same collection))

old:

````text
the contact, angle and direction lemmas, Theorems A–C and Corollary D.
````

new:

````text
the contact, angle and direction lemmas, and Theorem C. (Theorems A and B and Corollary D are also proved, by another route, in the paper named at the top of this file.)
````

**F7** (Section 9, 'Settled'; optional)

old:

````text
The claim, i.e. the exact analogue in ℍ<sup>3</sup> of [BD, Theorem 1],
````

new:

````text
The claim, i.e. the analogue in ℍ<sup>3</sup>, for resonances, of [BD, Theorem 1],
````


## 8. What I did not check

The quoted theorems were compared with their sources, not proved again. I read Sections 2 to 4 and re-derived their statements only as far as my part needs them. I did not audit the first proof, the other second proofs, or items (2) to (11) of the sheet. This is a report of an AI agent; no human has checked it.
