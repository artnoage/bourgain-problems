*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-TRANSFERENCE-AND-FINITE-GROUPS.md`: Sections 0 to 2, that is, the transference principle (Theorem 1) and Theorem 2 with Corollaries 1 to 3. Its verdict on this part is VALID in every point: no error and no gap. The findings F1 to F3, on credits and dates in Section 5, and the optional remarks O1, O2 (as a reference to Section 5.4 of this report), O3 and O5 are carried out in the published version; O4 needs no change. Section 5 contains second derivations of Theorem 1, of Theorem 2 (a) and of the partition in the proof of Corollary 2, and a direct proof of Theorem 2 (c), which is now also in the note. What the report calls the sheet is a text that was proposed for the problem sheet; the sheet itself has a shorter text, which refers to the earlier results for finite Γ_0. sha256 of the original report: afd673319bbeafb4aaa44c99a5db274b6507d915b96db4d7a2204be36832ffe1.*

# Audit of "Transference for sets with A(Λ) = B₀(Λ)", Sections 0, 1 and 2 (auditor 1)

**Object.** `NOTE-TRANSFERENCE-AND-FINITE-GROUPS.md`, v1, 43062 bytes, sha256 `036060a9ce6d3ff4d73f0b9de222ab16f526bd55dd56b5eeec2b848e1fbe0241`. This hash and those of the sheet (`3cf3fd24…91ab`) and of the background notes [BE] (`fcd3d17b…`), [FF] (`5271afe0…`), [N] (`e9b680f0…`) were checked; the background notes are identical with the files in the repository of the collection (commit 3645e7de, read only).

**Auditor.** An AI system that had no part in writing the text. I did not look for earlier checks of the text by other agents and have not seen them.

**Result.** Sections 0, 1 and 2 are correct, and everything in them is proved from the quoted facts. I found no error and no gap. All remarks on my part are optional. Two remarks on Section 5, which is outside my part, concern claims of novelty (F1, F2) and should be dealt with before publication.

## Verdicts

| Statement | Verdict |
|---|---|
| Section 0 (conventions; quotation and use of Facts 1 to 4) | VALID |
| Theorem 1 (a) | VALID |
| Theorem 1 (b) | VALID |
| Theorem 2 (a) | VALID |
| Theorem 2 (b) | VALID |
| Theorem 2 (c) | VALID |
| Corollary 1, with its two examples | VALID |
| Corollary 2 | VALID |
| Corollary 3 | VALID |
| Remark 1 | VALID |
| "Relation to earlier results" | VALID |
| **My part as a whole** | **VALID** |

Notation: 𝒟 = {κ̂ ≠ 0}; (μ)^∧ or μ̂ is the transform; p.d. = positive definite; all other notation is that of the text.

## 1. Section 0

* **Definitions.** M₀(G) requires decay on the whole of Γ. The norms on A(Λ), B₀(Λ), B(Λ) are the usual quotient norms. S(F) (for infinite F the supremum over finite subsets), P\_δ(G) and N\_δ(F) for finite F ∌ 0 agree with [FF] and [BE]. S(∅) = N\_δ(∅) = 0, so the supremum defining S₀(N,c) is over a nonempty family, and it is the least bound, as the text says.
* **Fact 1** is word for word Theorem 1 and Corollary 1 of [BE]. The finite form is really proved there with a constant that depends on N and the function c only. N and c are fixed first. If there were no bound, sets F\_m with N\_δ(F\_m) ≤ c(δ) and S(F\_m) → ∞ would give, by the paragraph "Moreover" of [FF], Theorem A, a set ⋃F\_m in ⊕Γ\_m (exponent dividing N) with (S) which is not a Sidon set, against Theorem 1 of [BE]. The bound is not effective, and the text does not say that it is.
* **Fact 2** is word for word [FF], Lemma 3.1. δ and Φ depend on Λ and c only, and 0 is excluded. Step 3 of Theorem 2 uses it with the exceptional set Φ ∪ {0}, as it must.
* **Fact 3.** (a) is 1 ⇒ 2, (b) is "Moreover" (proved as 2 ⇒ 1, for arbitrary Γ\_m), (c) is 2 ⇒ 3 (the sets may lie in different groups), (d) is in Section 0 of [FF]. All are quoted correctly.
* **Fact 4.** The quotation from Hare and Ramsey, arXiv:1602.04241v1, 26 January 2016, Section 2, page 2, is exact and holds for every Γ.
* **0 in Λ.** Where 0 ∈ Λ is allowed (Fact 1, Theorem 1 (a), Theorem 2 (b) and (c)) nothing in the proofs needs 0 ∉ Λ. Wherever N\_δ occurs, 0 is excluded.

I also followed the proofs of [FF], Lemma 3.1, Lemma 3.3 and 2 ⇒ 1 of Theorem A, because the text leans on them. They are right.

## 2. Theorem 1

**Preliminaries.** κ̂ is real and even, |κ̂| ≤ 1, κ̂(0) = 1, so 0 ∈ 𝒟 = −𝒟, and (1.3) is the injectivity applied to k and 0. |ρ̂| ≥ 1 on Λ″ ≠ ∅ gives ‖ρ‖ ≥ 1.

**W and U.** The sum for Uf is finite, because over every γ in the spectrum of f there is at most one k ∈ 𝒟. The transform of Ψ\_\*(f dx) at k is f̂(φ(k)), so Uf is the density of κ∗Ψ\_\*(f dx) and U is positive. U1 = 1 is (1.3). A positive map which fixes 1 and commutes with conjugation is a contraction in the maximum norm, also for complex functions; the argument with Re(zf) is right. In (1.4) the left side is Σ κ̂(k)ĥ(k)f̂(−φ(k)), the right side is Σ κ̂(k′)f̂(φ(k′))ĥ(−k′), and k′ = −k gives equality. The L¹ bounds follow by duality with polynomials.

**V and T.** For k ∈ 𝒟, (Vμ)^∧(k) = ∫W(−k)dμ = κ̂(k)μ̂(φ(k)); for k ∉ 𝒟 both sides of (1.5) are 0. U maps the character −γ to κ̂(k) times the character −k if γ = φ(k) with k ∈ 𝒟, and to 0 if γ ∉ φ(𝒟); this gives (1.6).

* *Well defined, positive, contractions:* yes, as adjoints of positive contractions C(G″) → C(G) and C(G) → C(G″).
* *L¹ → L¹:* V = U and T = W on polynomials (compare transforms); then density, continuity, and L¹ is closed in M.
* *M₀ → M₀:* {|(Vμ)^∧| ≥ ε} lies in {k ∈ 𝒟 : |μ̂(φ(k))| ≥ ε}, which φ maps injectively into a finite set. Outside 𝒟 the transform is exactly 0. Likewise {|(Tμ)^∧| ≥ ε} lies in φ({k ∈ 𝒟 : |μ̂(k)| ≥ ε}), and (Tμ)^∧ = 0 off φ(𝒟).

**(a)** ρ∗Vμ has the transform b∘φ on Λ″, and T(ρ∗μ″) has the transform b on Λ. M, M₀ and L¹ are stable under convolution with ρ. b ↦ b∘φ is a bijection from the functions on Λ to those on Λ″ which carries each of the three spaces onto the corresponding one; so A = B₀ holds for both sets or for neither. The Sidon statement is the case B = ℓ^∞.

**(b)** (1.2) and both inequalities for S are right, in the right direction. V maps P\_δ(G) into P\_δ(G″): the mass is 1; for 0 ≠ k ∈ 𝒟 we have φ(k) ≠ 0 by (1.3), so the coefficient is at most δ; for k ∉ 𝒟 it is 0, also if φ(k) = 0. T maps P\_δ(G″) into P\_δ(G) for the same reason. I computed the two integrals again; they are right, and the constants are ‖ρ‖ (from f = (ρ∗p)∘Ψ) and ‖ρ‖² (from h = ρ∗ρ∗Up).

**Special cases.** 0 ∈ F is harmless for S(F) and excluded for N\_δ(F). φ(k) = 0 with k ≠ 0 can happen only outside 𝒟, where V and T produce the coefficient 0. Elements with 2k = 0 need no separate treatment: only 𝒟 = −𝒟 and the injectivity are used. The symmetry of κ is used only for κ̂(−k) = κ̂(k) in (1.4) to (1.6); it is a convenience and not necessary (Section 5.1).

## 3. Theorem 2

**The group Γ″.** x and −x always occur together, since B\_i = −B\_i; they are represented by ±e\_{i,x}. If x = −x, then e\_{i,x} = −e\_{i,x} in ℤ/2. If 2x ≠ 0, the coordinate is ℤ even if x has finite order, for example 3. This is right, because φ₁ only has to be a homomorphism that is injective on 𝒟.

**The measures κ\_i.** The density contains |B\_i| − 1 unimodular terms with coefficient t ≤ 1/b, so it is at least 1/b > 0. The characters 0, ±e\_{i,x} are different from each other, so the transform is exactly 1, t, 0 as stated.

**Injectivity.** The elements of 𝒟 correspond one to one to all (γ₀,(x\_i)) in (2.1), J being any finite set. So the injectivity of φ₁ on 𝒟 is exactly the uniqueness of (2.1) for *all* finite sums, not only for sums with at most r or 2r summands. The Definition requires this, so the hypothesis is sufficient. The number r enters only in the choice of ρ.

**The measure ρ.** There are r+1 different numbers t\_j ∈ (0,1/b] and r+1 equations (s = 0,…,r); the solution depends on b and r only. ρ̂ = Σλ\_j t\_j^{|J|} = b^{|J|} for |J| ≤ r. ‖ρ‖ ≤ Σ|λ\_j| = C, because each κ^{(t\_j)} is a probability measure on the whole infinite product; so C does not depend on the number of indices i. C ≥ |Σλ\_j| = 1.

**The second homomorphism.** 0, 1, −1 are different modulo 3, so φ₂ is injective on the same 𝒟 and the same κ, ρ, Λ₁″ can be used. The exponent of Γ′ divides 6N.

**(a)** 0 ∉ F″ because φ₁(0) = 0 ∉ F; then 0 ∉ F′ by (1.3) for φ₂. The chain is right: N\_δ(F′) ≤ C²N\_δ(F″) is the second inequality of Theorem 1 (b) for φ₂, N\_δ(F″) ≤ C N\_δ(F) is the first for φ₁, S(F) ≤ C S(F″) is for φ₁ and S(F″) ≤ S(F′) for φ₂. min(1,C³c) is admissible, and N\_δ ≤ 1.

**(b)** Making δ\_m nonincreasing and Φ\_m increasing is possible, since N\_δ grows with δ. S(A) ≤ n + (1+n)S(A∖(Φ\_m∪{0})) is right. Choosing A\_m with S(A\_m) > n\_m + (1+n\_m)m, where n\_m = |Φ\_m ∪ {0}|, gives F\_m. F\_m avoids Φ\_j ∪ {0} for all j ≤ m, so N\_δ(F\_m) ≤ 1/j for δ ≤ δ\_j and m ≥ j, and Fact 3 (c) applies. The free system may change with m, because (a) is applied to one F\_m at a time and its bound does not depend on the system.

**(c)** is the case A = Λ. A part of Λ outside the image of φ₁ never matters: Step 1 is used for sets Λ₁ ⊂ X\_r = φ₁({k ∈ 𝒟 : |J| ≤ r}) only.

## 4. Corollaries 1 to 3, Remark 1, relation to earlier results

**Corollary 1.** Two representations with coefficients |j\_e|, |j\_e′| ≤ r differ by Σ(j\_e − j\_e′)e ∈ Γ₀ with |j\_e − j\_e′| ≤ 2r; so the hypothesis gives j\_e = j\_e′ for all e, and then γ₀ = γ₀′. |B\_e| = 2r+1. In the lacunary example Σ\_{l≥1}(2r+2)^{−l} = 1/(2r+1); correct.

**Corollary 2.** Every step was checked.

1. At most r−1 differences and r disjoint intervals [K^ι, K^{ι+1}), so one of them contains no difference.
2. A cluster has at most r elements with differences < g, so it lies in [v, v+rg).
3. It lies in an inner part if u+Lm ∈ [v+2rg−L, v−rg] for some m. This fails only if u lies modulo L in the open arc (v−rg, v+2rg) of length 3rg. The r+1 numbers u have distance at least 3rg modulo L = (r+1)·3rg, so a cluster excludes at most one of them, and at most r clusters leave at least one u.
4. Different clusters have distance at least L, so they lie in different blocks.
5. 0 ≤ u < L, so blocks with m ≤ −2 contain no j ≥ 0. The block m = −1 is cut at 0; both estimates remain true, and x₋₁ = 0 if no exponent j ≥ 0 is left in its inner part.
6. Uniqueness: at the largest m where two representations differ, |x\_m − x\_m′| ≥ q^{u+Lm+rg}; the differences with smaller index are together at most 4r q^{u+Lm−rg−1}; and q^{2rg+1} ≥ 2·4^r > 4r, also for q = 2.
7. Carries, negative digits and different representations of the same integer play no role, because the x\_m are integers in B\_m, not strings of digits. The fixed representation of a serves only to define D^{ι,u}.
8. |B\_m| ≤ (2r+1)^L with L = K^{ι+1} ≤ K^r, so b is bounded in terms of r alone. (S) passes to subsets, and Fact 4 joins r(r+1) Sidon sets.

**Corollary 3.** Pisier's criterion is quoted correctly from Kahane, arXiv:0709.4386v1, 27 September 2007, Section 4, (CP), and the exclusion of 0 is necessary with this definition of quasi-independence. It is used in both directions, each time for a set without 0. The number β exists by the argument with ⋃A′\_m ⊂ ⊕Γ, whose Sidon constant is at most πS\_\* by [FF], Lemma 3.3 (the mean values are 0, since 0 ∉ A′\_m). β depends on Λ, N, b, r only, and βε is the constant in the last step. Applying Theorem 2 (b) to subsets of Λ∖{0} is legitimate.

**Remark 1.** For M = r−1 ≥ 2 the sequence y\_{j+1} = My\_j + j is strictly increasing, and j = y\_{j+1} − My\_j has weight 1 + M = r. So the set in Corollary 1 is ℤ, and the assertion for this E is (P) for ℤ. The example shows what is claimed for every r ≥ 3. For r = 3: y = 1, 3, 8, 19, 42, …

**Relation to earlier results.** The description of Theorems A, B, Proposition D and the remark on blocks in [N] is correct; in particular that remark needs the uniqueness for 0 only. For finite Γ₀ the paragraph can be sharpened, see F2.

## 5. Second derivations

The step that I find most critical is Theorem 1 (a): the operator T has to exist, and V and T have to respect both the decay on the whole dual group and L¹. Section 5.1 derives it in a second way. Sections 5.2 to 5.4 do the same for Theorem 2 and Corollary 2.

### 5.1 Theorem 1 by positive definite functions

Let κ be any probability measure on G″, symmetric or not, such that φ is injective on 𝒟. For a function u on Γ″ which vanishes off 𝒟 let φ\_!u be the function on Γ with φ\_!u(φ(k)) = u(k) for k ∈ 𝒟 and φ\_!u = 0 off φ(𝒟).

**Lemma A.** *If u is p.d. and vanishes off 𝒟, then φ\_!u is p.d., and φ\_!u(0) = u(0).*

*Proof.* If u has finite support, then h = Σu(k)k ≥ 0 on G″, so h∘Ψ = Σu(k)φ(k) ≥ 0 on G, and φ\_!u is the coefficient function of this polynomial. In general take finitely supported p.d. functions e\_α → 1 on Γ″ with e\_α(0) = 1. Then φ\_!(e\_α u) is p.d. and tends pointwise to φ\_!u, because over every γ there is at most one k ∈ 𝒟. The last statement holds because 0 is the only element of 𝒟 over 0. ∎

*The operators.* For μ ≥ 0 on G″ the function κ̂μ̂ is p.d. and vanishes off 𝒟. By Bochner's theorem φ\_!(κ̂μ̂) is the transform of a measure Tμ ≥ 0 with ‖Tμ‖ = ‖μ‖. The linear extension satisfies |Tμ| ≤ T|μ|, so ‖Tμ‖ ≤ ‖μ‖. Let Vμ = κ∗Ψ\_\*μ, a positive contraction with transform κ̂·(μ̂∘φ).

*L¹ → L¹.* By injectivity T(dx″) = dx and V(dx) = dx″. (Ψ\_\*(dx) alone is the Haar measure of the subgroup Ψ(G), in general singular; the convolution with κ repairs this.) If 0 ≤ f ≤ c, then 0 ≤ V(f dx) ≤ c dx″, so V(f dx) has a bounded density. Bounded functions are dense in L¹, so V maps L¹ into L¹; the same for T. M₀ is treated as in the text. This proves (a).

*Part (b).* By Hahn–Banach ([FF], Lemma 3.2), N\_δ(F) = sup{‖ν̂|\_F‖\_{B(F)} : ν ∈ P\_δ} and S(F) = sup{‖z‖\_{B(F)} : |z\_k| = 1}. For b on φ(F) we have ‖b∘φ‖ ≤ ‖b‖ (use Ψ\_\*μ) and ‖b‖ ≤ ‖ρ‖‖b∘φ‖ (use T(ρ∗μ″)); this gives S(F) ≤ S(φ(F)) ≤ ‖ρ‖S(F). For ν ∈ P\_δ(G″) we have ν̂ = ρ̂·((Tν)^∧∘φ) on F, hence N\_δ(F) ≤ ‖ρ‖N\_δ(φ(F)). For ν ∈ P\_δ(G) we have ν̂∘φ = ρ̂·(Vν)^∧ on F, hence N\_δ(φ(F)) ≤ ‖ρ‖²N\_δ(F). ∎

These are the constants of the text.

### 5.2 Theorem 2 (c) and (b) without (a)

*(c)* Apply Step 1 to Λ₁ = Λ. By Theorem 1 (a) for φ₁ the set Λ₁″ has (S), and by Theorem 1 (a) for φ₂ so has φ₂(Λ₁″) ⊂ Γ′. As Γ′ has bounded exponent, φ₂(Λ₁″) is a Sidon set by the first statement of Fact 1. By Theorem 1 (a) again, Λ₁″ and Λ are Sidon sets. ∎

*(b)* If (b) fails, take F\_m and the free systems of Step 3. By Fact 3 (b), ⋃F\_m ⊂ ⊕\_mΓ has (S) and is not a Sidon set. It is contained in X\_r of the direct sum of these free systems, which is again a free system of type (N,b), since (2.1) can be read in each summand. This contradicts (c). ∎

So the qualitative statements need neither the finite form of Fact 1 nor any inequality for N\_δ under φ₁, φ₂.

### 5.3 Theorem 2 (a) directly between G and G′

For 0 < t ≤ 1/b let u\_t(k) = t^{|J(k)|} on 𝒟 and 0 elsewhere; this is the transform of κ^{(t)}. For ν′ ≥ 0 on G′ the function u\_t·(ν̂′∘φ₂) is p.d., as a product of two p.d. functions, and vanishes off 𝒟. By Lemma A for φ₁ there is a measure M\_tν′ ≥ 0 on G of the same mass with (M\_tν′)^∧(φ₁(k)) = t^{|J(k)|}ν̂′(φ₂(k)) on 𝒟 and transform 0 off φ₁(𝒟). By injectivity M\_t maps P\_δ(G′) into P\_δ(G). Exchanging φ₁ and φ₂ gives M′\_t from measures on G to measures on G′.

Let p′ = Σ\_{k∈F″}a\_kφ₂(k), ‖p′‖\_∞ ≤ 1, and ν′ ∈ P\_δ(G′). For x ∈ G, ∫p′ d(M′\_tδ\_x) = Σa\_k t^{|J(k)|}φ₁(k)(x). So q = Σa\_k b^{|J(k)|}φ₁(k) satisfies q(x) = Σ\_jλ\_j∫p′ d(M′\_{t\_j}δ\_x), and ‖q‖\_∞ ≤ C. For ν = M\_{1/b}ν′ ∈ P\_δ(G) we get ∫q dν = ∫p′ dν′. Hence N\_δ(F′) ≤ C N\_δ(F).

Let μ\_j = ∏\_{i≠j}(1−t\_i)/(t\_j−t\_i). Then Σμ\_jt\_j^s = 1 for s ≤ r, and |μ\_j| ≤ |λ\_j|, since λ\_j = ∏\_{i≠j}(b−t\_i)/(t\_j−t\_i). For p = Σa\_kφ₁(k) and y ∈ G′ we have Σa\_kφ₂(k)(y) = Σ\_jμ\_j∫p d(M\_{t\_j}δ\_y), so S(F) ≤ C S(F′). Therefore S(F) ≤ C S₀(6N, min(1, C·c)). ∎

This confirms (a) without (1.2) and without operators on polynomials on G″.

### 5.4 Corollary 2 with one scale

Let L = 2r²+1. Fix for a ∈ D\_r(q) a representation with support J, |J| ≤ r. For u ∈ {0,…,L−1} let the inner part of the block [u+Lm, u+L(m+1)) be [u+Lm+r, u+L(m+1)−r). Each j ∈ J lies outside all inner parts for exactly 2r values of u. As 2r·r < L, there is u such that J lies in the union of the inner parts. Let B\_m be the set of all Σn\_jq^j over integers j ≥ 0 in the m-th inner part with Σ|n\_j| ≤ r. Then a = Σx\_m with x\_m ∈ B\_m and at most r of them different from 0. Uniqueness follows as in the text with r in place of rg, because q^{2r+1} ≥ 2·4^r > 4r. So D\_r(q) is a union of 2r²+1 sets of the required kind. ∎

Neither clusters nor a choice of scale is needed.

## 6. Attempts to break the statements

* **φ injective near 0 but not on 𝒟.** For ℤ/12 → ℤ/4 and 𝒟 = {−2,…,2} the condition (1.3) holds, but 2 and −2 have the same image, so (1.6) would prescribe two values at one point and T does not exist. The theorem excludes this case.
* **No factor κ̂.** The function that is 1 on {0,±1} ⊂ ℤ/9 and 0 elsewhere is not p.d. So the mere restriction of transforms to 𝒟, without the factor κ̂, is not a positive operator.
* **Hypothesis on short sums only.** {0,±1}, {0,±2}, {0,±3} in ℤ have unique sums with one summand, but 1+2 = 3; φ₁ is not injective on 𝒟, and the Definition excludes it. With uniqueness required only for sums with one summand, Theorem 2 (c) for r = 1, Γ₀ = {0} and the blocks {0,±x}, x ∈ Γ, would be (P) for every Γ. So a hypothesis on longer sums is necessary.
* **Finite order.** Blocks with elements of order 2, 3 and 4, mixed blocks, and Γ₀ of order 11 inside ℤ/1001: all steps are correct.
* **Degenerate cases.** F = ∅, Λ = {0}, b = 1, I = ∅, B\_i = {0}, r = 1, a = 0: all are covered.
* **Digits.** q = 2, negative digits, a with several representations, the block m = −1: covered (Section 4, points 5 to 7).

## 7. Findings

None of the findings affects the validity of a statement or a proof.

### In my part (all optional)

**O1. Theorem 2, Step 3, and Section 4, "What the proofs depend on".** (c) is derived from (b), and so from the finite form of Fact 1 and from Facts 2 and 3 (c). This is correct, but the detour is not necessary. Possible text after Step 3:

> *A direct proof of (c).* Apply Step 1 to Λ₁ = Λ. By Theorem 1 (a), applied to φ₁ and to φ₂, the set φ₂(Λ₁″) ⊂ Γ′ has (S). It is a Sidon set by the first statement of Fact 1, and by Theorem 1 (a) so is Λ. Hence (c) and Corollary 1 depend only on Theorem 1 and on the first statement of Fact 1, and Corollary 2 in addition on Fact 4.

The sentence in Section 4 would then be: "Theorem 2 (a) depends on Fact 1, (b) in addition on Facts 2 and 3 (c), and (c) only on the first statement of Fact 1."

**O2. Corollary 2.** The partition can be made with one scale (Section 5.4), which shortens the proof.

**O3. Theorem 1.** "Symmetric" (κ(−E) = κ(E)) is not defined in the text. The assumption is not needed (Section 5.1), but it does no harm.

**O4. Constants.** For the spaces B one has ‖b∘φ‖ ≤ ‖b‖, and in Theorem 2 (a) C³ can be replaced by C (Section 5.3). Nothing depends on this.

**O5. "Relation to earlier results".** That the remark on blocks in [N], Section 8, covers Corollary 2 for Γ₀ = {0} deserves one line, since [N] speaks of digits 1,…,q−1 with signs. Possible text:

> (In a representation Σn\_jq^j for which Σ|n\_j| is minimal all |n\_j| are at most q−1, because replacing q·q^j by q^{j+1} lowers the sum by at least q−1.)

### Outside my part

**F1. Section 5, "New, as far as I know", and Corollary 4. Credit; minor, but it should be corrected.** The equivalence of statements 1 and 3 of Corollary 4 is not new in this collection. [FF] says after Theorem A: "The same is true for subsets of ℤ: there is a counterexample in ℤ if and only if there are finite sets F\_m ⊂ ℤ∖{0} as in 2; the short proof is in `AUDIT-FINITE-FORM-A.md`, Section 3, O2." I read that place; it proves this with dilations k\_mF\_m. By Fact 3 (c) the existence of such sets F\_m is the negation of statement 3 of Corollary 4. New in Corollary 4 is statement 2. Possible text for Section 5:

> The equivalence of 1 and 3 in Corollary 4 is stated in [FF] after Theorem A and proved in `AUDIT-FINITE-FORM-A.md`, Section 3, O2. New in Corollary 4 is that ℤ is sufficient for all torsion-free groups, and in Corollary 5 that finite groups are sufficient for all groups.

**F2. Section 5, "New, as far as I know", first sentence. Credit; minor, but it should be corrected.** The claim "Theorem 2 and its corollaries for Γ₀ ≠ {0}" is too strong for finite Γ₀. There Theorem 2 (c) and Corollaries 1 and 2 follow from the case Γ₀ = {0}, which the text itself calls not new: Λ is the finite union of the sets Λ ∩ (γ₀ + X\_r({0};(B\_i))), γ₀ ∈ Γ₀; (S) passes to subsets and is invariant under translation; so each of these sets is a Sidon set, and Fact 4 applies. For coefficients in {−1,0,1} this is Corollary B′ of [N]. Suggested changes:

> Section 5: "… Theorem 2 and its corollaries for infinite Γ₀ …" in place of "for Γ₀ ≠ {0}".
>
> "Relation to earlier results", after the first sentence: "The same is true for finite Γ₀, because then Λ is a finite union of translates of such sets (see Corollary B′ of [N], and Fact 4)."
>
> Sheet, "Open": "For finite Γ₀ statements (1) and (2) are not new."

**F3. Section 5, dates. Trivial.** [BE] and [FF] are dated 31 December 2026 there; both files say "Written on 30 December 2026". If the day of publication is meant, this should be said.

## 8. General questions

* *Is a constant used before it is chosen?* No. The order is b, r → t\_j, λ\_j, C → N, c → S₀(6N, ·). In Step 3 the function c is formed after the sets F\_m, and this is legitimate, because C does not depend on them.
* *Does a constant depend on something it must not depend on?* No. C depends on b, r only; b(q,r) = (2r+1)^L is bounded in terms of r alone; S\_\* on Λ, N, b, r; β on the same data.
* *Is a sentence stronger than what is proved?* In Sections 0 to 2: no. In Section 5: two claims of novelty, see F1 and F2.
* *Unstated smallness or genericity assumptions?* None. The free system is the only structural assumption, and it is stated.
* *Quoted theorems.* All are used within their hypotheses.

## 9. Programs (numerical evidence, not proof)

The programs are in the folder `checks/transference-1/`; their outputs are not published.

* `test_theorem1.py`: six homomorphisms of small groups (ℤ/24 → ℤ/8, ℤ/30 → ℤ/6, (ℤ/15)² → ℤ/15, ℤ/2×ℤ/12 → ℤ/12, (ℤ/9)² → (ℤ/3)², ℤ/20 → ℤ/10), with kernels, an element of order two and a κ̂ with negative values. V and T are nonnegative, keep the mass and map Haar measure to Haar measure up to rounding errors of about 3e-15. The minimal interpolation norms satisfy ‖b∘φ‖/‖b‖ ∈ [0.824, 1.000], with ‖ρ‖ between 1.5 and 6.67; the theorem allows [1/‖ρ‖, ‖ρ‖]. On finite groups A, B₀ and B coincide, so the statements on L¹ and M₀ are tested only through the property "Haar to Haar".
* `test_ndelta.py`: S(F) and N\_δ(F) by alternating maximisation with 12 starts, so strictly speaking lower estimates; for N\_δ the best value was always reached from at least 3 of the 12 starts. All inequalities of Theorem 1 (b) hold; N\_δ(φ(F))/N\_δ(F) lies between 0.948 and 1.535, with ‖ρ‖ between 2 and 4.
* `test_theorem2.py`: Step 1 for six free systems (𝒟, injectivity, φ₁(𝒟) and the Vandermonde identity with exact arithmetic, (1.2) by sampling); three systems which are not free are rejected.
* `test_second_derivation.py`: the maps M\_t, M′\_t of Section 5.3 for ℤ/9, ℤ/25, ℤ/40 and (ℤ/3)²: nonnegative kernels, the identity for q, and the bounds by C.
* `test_corollary2.py`: exact integers. 20000 random supports for each q ∈ {2,3,10}, r ≤ 4; all supports in [0,40) for r = 2 and in [0,14) for r = 3; the uniqueness inequality for q ∈ {2,3,5}, r ≤ 2, and for q = 2, r = 3; up to 31 673 075 sums over three consecutive blocks are pairwise different.
* `test_partition_simple.py`: the partition of Section 5.4 for r ≤ 6.
* `test_misc.py`: Lemma A on examples, Remark 1, the lacunary example of Corollary 1, minimal digit representations (O5), and Y\_t of Remark 2 for t ≤ 3.

No contradiction was found.

## 10. The rest of the text (read once, not my part)

I followed Section 3 step by step: the measures ρ\_i and their infinite product (‖ρ‖ ≤ e^{1/2} < 2), M\_i > 2R\_i, the choice of Q\_s, Corollaries 4 and 5 with the embedding into ⊕ℤ/N and the constant 4 = ‖ρ‖², and Remark 2. I found no mathematical error. The summary and the sheet agree with what is proved. My only remarks are F1 to F3.

## 11. Limits of this audit

* Theorem 1 of [BE] was taken as given, as was allowed for this audit. Theorem 2 and Corollaries 1 to 3 depend on it completely.
* Pisier's and Drury's theorems were compared with the places where they are quoted; their proofs were not checked.
* I made no search of the literature for the novelty of Theorem 2. A search by keywords in the published notes of this collection on the problem gave no earlier version of it for Γ₀ ≠ {0}.
* The second derivations were written with knowledge of the text; they are not blind reconstructions.
* This is an audit by an AI system. No human has checked it.
