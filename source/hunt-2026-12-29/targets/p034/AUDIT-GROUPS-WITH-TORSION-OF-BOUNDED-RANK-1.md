*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-GROUPS-WITH-TORSION-OF-BOUNDED-RANK.md`: Sections 0, 1, 2, 4, 5 and 6, that is, Theorem A, the corollaries with the examples, the remarks and the credits, and Section 3 as second reader. The verdict on this part is VALID WITH MINOR FIXES: no error and no gap was found, and no theorem and no proof had to be changed. The findings F1 to F5, on credits and wording, and the optional remarks are carried out in the published version. F6 concerns a text that was proposed for the problem sheet; the sheet has the version of three lines from Section 3 and the two additions. Section 5 contains second derivations: Theorem A without Theorem 1 of [T] (5.1), Lemma 1 from the structure of the group (5.2), and a direct proof of "only if" in Corollary 2 and of Theorem B (5.3). sha256 of the original report: b7f417b02d390b316d567a5b56dad4882577e435dba8bd1820270058d9e81ba6.*

# Audit of "Sets with A(Λ) = B₀(Λ) in groups of unbounded exponent with torsion of bounded rank" (auditor 1)

**My part.** Sections 0, 1, 2, 4, 5, 6 and the sheet text line by line; Section 3 (Lemma 2 and Theorem B) as second reader; the whole text once.

**Object.**
* `NOTE-GROUPS-WITH-TORSION-OF-BOUNDED-RANK.md`, 24276 bytes, sha256 `8765150bc3b9d58d3a93efcb31c81f77c8bb988a2c8403d03c717f90a9ac5479`.
* The text that was proposed for the problem sheet, 938 bytes, sha256 `959e2a502b24986e80c5c37696c85869491b806a0356852e0c312befb203c141`.
* Background: [T] = `NOTE-TRANSFERENCE-AND-FINITE-GROUPS.md` (52927 bytes, `d025e8c8…739d`) and [FF] = `NOTE-FINITE-FORM.md` (60944 bytes, `b34ee8b4…2a9f`). Both are byte-identical with the published files of the collection (commit 981c8722).

**Auditor.** An AI system (Grok Bot using Grok Build) that had no part in writing the text. I did not look for earlier checks of the text by other agents and have not seen any.

**Result.** The mathematics is correct. Theorems A and B, Lemmas 1 and 2, both corollaries and all examples are proved from the quoted facts. These facts are quoted correctly and used within their hypotheses. I found no error and no gap, so nothing had to be repaired. What should be changed before publication are a few sentences on credit and wording:

* the construction of Lemma 1 is known from a paper of Pigno and Saeki of 1980 (F1);
* one sentence of the summary is wrong if it is read literally (F2);
* the sheet text uses N\_δ(F) without an explanation and should be shorter (F6).

Notation: λ⋆ is the λ^\* of the text, ∗ is convolution, 𝒟 = {κ̂ ≠ 0}, and (P)\_ℤ means "(P) holds for ℤ".

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Section 0: conventions, quotations, their use | VALID (trivial remark: F5) |
| Lemma 1 | VALID |
| Theorem A | VALID |
| Corollary 1, with all examples | VALID |
| Corollary 2, with the addition on one infinite set of N | VALID |
| Lemma 2 (second reader) | VALID |
| Theorem B (second reader) | VALID |
| Section 5 | VALID |
| Section 6 and "In plain words" | VALID WITH MINOR FIXES (F1 to F4) |
| Sheet text | VALID WITH MINOR FIXES (F6) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

The fixes concern credit and wording only. No statement of a theorem and no proof has to be changed.

## 2. Findings, with corrected text

**F1. Lemma 1 and Section 6, first item: a source is missing (credit; minor; should be added).** The text calls Lemma 1 elementary and names no source. The same construction is in L. Pigno, S. Saeki, *Constructions of singular measures with remarkable convolution properties*, Studia Math. 69 (1980), 133–141, doi:10.4064/sm-69-2-133-141, proof of Lemma 5, p. 138. I read this page in the scan of the journal. There G is a compact abelian group of unbounded order, S\_{m−1} is the finite spectrum of the product of the first kernels, and it says: "Since G is of unbounded order and since S\_{m−1} is a finite set, there exists an element θ\_m of Γ such that (1) {jθ\_m : j = ±1, ±2, …, ±2r\_m} ∩ (S\_{m−1} − S\_{m−1}) = ∅." This is the choice of x\_m in Lemma 1, with the same factor 2 and for the same purpose, namely products of kernels with spectrum in {jθ\_m : |j| ≤ r\_m}. The existence of θ\_m, which is the claim that the text proves with n!Γ, is stated there without proof. Suggested addition after "in place of a rapidly increasing sequence in ℤ":

> The successive choice of the x\_m in Lemma 1 is known. For the duals of compact abelian groups of unbounded order it is made in the same way in L. Pigno, S. Saeki, *Constructions of singular measures with remarkable convolution properties*, Studia Math. 69 (1980), 133–141, proof of Lemma 5, formula (1) on p. 138; the existence of such elements is stated there without proof.

**F2. "In plain words", third point (wording; minor; should be corrected).** The text says that "the question for the integers is equivalent to a uniform bound for the subsets of finite cyclic groups". Read literally this is false, because the Sidon constants of all subsets have no common bound: for primes N > 2 Gauss sums give S((ℤ/N)∖{0}) ≥ (N−1)/√N. Corollary 2 is about the sets F with N\_δ(F) ≤ c(δ). Suggested text:

> Third, the question for the integers is equivalent to a uniform statement on finite cyclic groups. The answer is yes if and only if the following holds for every prescribed rate: the Sidon constants of those subsets F of the groups ℤ/N for which the numbers N\_δ(F), defined in Section 0, tend to 0 with δ at least at this rate have a common bound that does not depend on N (Corollary 2). One half of this is in [T].

**F3. Section 6, first item: which part of Theorem A is new (credit; minor; recommended).** The text says correctly that the proof follows [T], Theorem 3 (b). But for many groups the statement itself is also trivial or already contained in [T]:

* If Γ has an element of infinite order, Theorem A is trivial, because ℤ ⊂ Γ.
* If Γ contains a direct sum ⊕\_jℤ/N\_j with N\_j → ∞ (for example Γ = ℚ/ℤ or ⊕\_pℤ/p), then Theorem A follows from the proof of the last statement of [T], Corollary 5, together with Fact 3 (b).
* The other groups of unbounded exponent are exactly the groups B ⊕ ℤ(p₁^∞) ⊕ … ⊕ ℤ(p\_r^∞) with B of bounded exponent and r ≥ 1 (see 5.2).

Suggested addition:

> If Γ has an element of infinite order, Theorem A is trivial. If Γ contains a direct sum of finite cyclic groups of unbounded orders, it follows already from the proof of the last statement of [T], Corollary 5, and Fact 3 (b). The remaining groups are the direct sums of a group of bounded exponent and of finitely many groups ℤ(p^∞), at least one.

**F4. Section 6, dates (trivial).** [T] and [FF] are dated 31 December 2026. Both files say "Written on 30 December 2026".

**F5. Section 0, Drury's theorem (trivial).** It has no source. Write "**Drury's theorem** ([T], Fact 4; for the source see [T], Section 5)."

**F6. Sheet text (minor).** Every sentence is true. But N\_δ(F) is used without an explanation, and (P) is defined although the sheet already has words for it. The text can only stand after the paragraph "A finite form of the question" of the sheet, where S(F) and N\_δ(F) are defined. Section 3 has a version of three lines.

**Optional remarks**

* **O1 (Section 1, after Theorem A).** "So for no group of unbounded exponent is the question easier than for ℤ" is proved only for the answer yes. A counterexample might be easier to find in ⊕\_Nℤ/N than in ℤ. Better: "So a positive answer for a group of unbounded exponent is never easier to obtain than for ℤ."
* **O2 (Section 3).** Theorem B can be proved directly for the given set Λ (see 5.3). Fact 3 and the numbers N\_δ are then used only inside [T], Corollary 4, and [FF], Lemma 3.3, is not needed. A sentence on this would help the reader.
* **O3 (Corollary 1).** The hypothesis says the same as: for every prime p the group {x ∈ Γ : px = 0} has at most p^s elements. This makes the examples obvious and explains the words "bounded rank" of the title.
* **O4 (Section 5).** "Because the constant C in Lemma 2 grows with k" is shown for the constant of the proof, not for the best one. Better: "because the constant C in the proof of Lemma 2, and the number of the parts, grow with k".
* **O5 (Section 6, first item).** "These results are quoted here": quoted are Theorem 1 (a) and parts of Corollaries 4 and 5, not Theorem 3. And Lemma 1 is not quite "the only change": ρ is also simpler than in [T], because Λ″ lies on the coordinate axes.
* **O6 (Section 6, Ramsey).** Refer also to [T], Section 5, where earlier uses of this device are listed (Meyer 1968; Harrison and Ramsey 1995, Theorems 8 and 13). One more, for sets of integers and quasi-independent sets, is D. Grow, W. C. Whicher, *Finite unions of quasi-independent sets*, Canad. Math. Bull. 27 (1984), 490–493, pp. 491–492.
* **O7 (Section 6, roots of unity).** The classical fact has no source. `NOTE-SETS-OF-SMALL-DOUBLING.md`, Section 7, names S. N. Bernstein and J. Marcinkiewicz for it and gives a reference.
* **O8 (last example of Corollary 1).** If Γ₁ ≠ {0} is torsion-free of finite index, Theorem B is not needed. A set Λ ⊂ Γ with (S) is a finite union of sets t\_j + Λ\_j with Λ\_j ⊂ Γ₁. (S) and the Sidon constant do not change under translation, so [T], Corollary 4, and Drury's theorem are enough.

## 3. The sheet text

**Each sentence against the theorems.** The definition of (P) is right. (1) is Theorem A. (2) is Corollary 1. (3) is Corollary 2; the common bound may depend on c, and the sentence says this correctly. "If" is the last statement of [T], Corollary 5. The two open points agree with Section 5.

**Version of three lines.** It is a new item directly after "General groups". I set it in a private copy of the sheet (`problem.tex` of commit 981c8722); it takes exactly three printed lines.

> *Groups of unbounded exponent.* If the answer is yes for one of them, it is yes for ℤ, and then for every group whose finite subgroups are generated by s elements, s fixed (for example ℚ/ℤ). It is yes for ℤ if and only if the condition on finite groups in (*General groups*) holds for finite cyclic groups.

```latex
\item\label{i:rank} \emph{Groups of unbounded exponent.} If the answer is yes for one of them, it is yes for \(\Z\), and then for every group whose finite subgroups are generated by \(s\) elements, \(s\) fixed (for example \(\Q/\Z\)). It is yes for \(\Z\) if and only if the condition on finite groups in (\ref{i:general}) holds for finite cyclic groups.
```

The condition in the item "General groups" is: for every c(δ) → 0, the sets F in finite groups with N\_δ(F) ≤ c(δ) for all δ have bounded S(F). For cyclic groups this is exactly Corollary 2. Two small additions belong to it:

* In the heading of the paragraph "A finite form of the question": the name of the new file for (\ref{i:rank}).
* In "What stays open", after "such as ℤ": "; we do not know whether yes for ℤ implies yes for all groups".

A version that does not refer to the item "General groups" takes five printed lines:

```latex
\item \emph{Groups of unbounded exponent.} If the answer is yes for one of them, it is yes for \(\Z\); if it is yes for \(\Z\), it is yes for every group whose finite subgroups are generated by \(s\) elements, \(s\) fixed (for example \(\Q/\Z\)). It is yes for \(\Z\) if and only if, for every \(c(\delta)\to0\), the sets \(F\subset(\Z/N)\setminus\{0\}\), \(N\ge2\), with \(N_\delta(F)\le c(\delta)\) for all \(\delta\) have bounded \(S(F)\). Whether yes for \(\Z\) implies yes for all groups is open.
```

## 4. Line by line

### 4.1 Section 0

* **Definitions.** (S), S(F), N\_δ(F) for finite F ∌ 0, "admissible" and "bounded exponent" agree with [T] and [FF]. The decay of μ̂ is required on the whole of Γ, as it must be.
* **[T], Theorem 1 (a).** All hypotheses are there: φ is a homomorphism, κ a symmetric probability measure on G″, φ injective on the whole set 𝒟, ∅ ≠ Λ″ ⊂ 𝒟, ρ ∈ M(G″), ρ̂κ̂ = 1 on Λ″. Both equivalences are in [T].
* **[T], Corollary 4.** Quoted is the step 1 ⇒ 2.
* **[T], Corollary 5, last statement.** Quoted is the special case in which the infinite set of N is {N ≥ 2} for every c. In [T] this set may even depend on c. The remark in brackets is right.
* **Fact 3.** (a), (b) and (d) are word for word those of [T], with 0 ∉ F\_m. Part (c) is omitted, and it is not needed in this text.
* **[FF], Lemma 3.3.** The consequence is right. If p = Σp\_m has its spectrum in ⋃F\_m, then Σ|p̂| ≤ Σ\_m S(F\_m)‖p\_m‖ ≤ sup\_m S(F\_m) · π‖p‖. The p\_m have mean 0 because 0 ∉ F\_m.
* **Drury's theorem** holds in every discrete abelian group, as it is used (see F5).

### 4.2 Lemma 1

* **Claim.** If it fails for Q and n, then n!γ lies in the finite set {(n!/j)q : q ∈ Q, 1 ≤ j ≤ n} for every γ. As n!Γ is a subgroup, it is a finite group, of order t say, and then t·n!·Γ = {0}. This is right.
* **Order of the choices.** The numbers L\_m are given first. x\_m is chosen after x\_1, …, x\_{m−1}, and Q\_m depends on these and on L\_1, …, L\_{m−1} only.
* **Largest index.** A relation with largest index m gives n\_mx\_m ∈ −Q\_m = Q\_m, hence |n\_m|x\_m ∈ Q\_m with 1 ≤ |n\_m| ≤ 2L\_m. This contradicts the choice of x\_m.
* Unbounded exponent is necessary: if NΓ = {0}, the lemma fails as soon as 2L\_m ≥ N for one m.

### 4.3 Theorem A

* **Fact 3** is used correctly. The F\_m of (a) lie in the same ℤ and may overlap. In (b) they are put into different summands, with Γ\_m = ℤ for every m; (b) allows this.
* **κ** is an infinite product of probability measures. Its transform is the product of the transforms, 𝒟 is {n : |n\_m| ≤ L\_m for all m}, and κ is symmetric. On ke\_m the transform is 1 − |k|/(L\_m+1) > 0.
* **ρ.** The characters ke\_m (k ∈ F\_m, k ≠ 0) are pairwise different and ≠ 0. So ρ̂(ke\_m) = κ̂(ke\_m)⁻¹. The series converges in norm, and ‖ρ‖ ≤ 1 + Σ2^{−m} = 2.
* **Injectivity.** The coordinates of n − n′ are at most 2L\_m in modulus for n, n′ ∈ 𝒟, and this is what Lemma 1 covers.
* **Range.** Only the statement of Lemma 1 is used about Γ. So the proof covers every group of unbounded exponent: groups with elements of infinite order, ℚ/ℤ, ℤ(p^∞), ⊕ℤ/p, and uncountable groups.

### 4.4 Corollary 1 and the examples

* A finitely generated abelian group is ℤ^r ⊕ T with T finite. A finite abelian group with s generators is a quotient of ℤ^s, so it is a direct sum of at most s cyclic groups (Smith normal form). An element of Λ₀ lies in one Γ\_m and has at most s components ≠ 0. For s = 0 the choice k = max(s,1) is right.
* The direction "(P)\_ℤ implies (P) for Γ" does not use that the exponent is unbounded.
* **Examples.** All are right.
  * Finite subgroups of ℚ/ℤ, ℤ(p^∞) and ℝ/ℤ are cyclic. Those of ⊕\_pℤ/p have squarefree order, so they are cyclic.
  * The dual of the discrete group ℝ/ℤ is the Bohr compactification of ℤ.
  * Finite subgroups of the multiplicative group of a field are cyclic. An infinite field has unbounded exponent, because x^N = 1 has at most N solutions.
  * If Γ₁ ≠ {0} is torsion-free of finite index, a finite subgroup E satisfies E ∩ Γ₁ = {0} and embeds in Γ/Γ₁. The exponent is unbounded because Γ₁ has elements of infinite order.

### 4.5 Corollary 2

* **Logical form.** For each c there is a bound S₁(c), uniform in N and F. This is what the proof gives and what [T], Corollary 5, needs.
* **"If".** This is the last statement of [T], Corollary 5, with the same infinite set for every c.
* **"Only if".** If there is no bound for c, one gets N\_m and F\_m with S(F\_m) ≥ m and N\_δ(F\_m) ≤ c(δ). Then lim\_{δ→0} limsup\_m N\_δ(F\_m) ≤ lim c(δ) = 0, and Fact 3 (b) and Theorem B with Φ = {0}, k = 1 give the contradiction.
* **One infinite set 𝒫.** (P)\_ℤ ⇒ bound for all N ⇒ bound for N ∈ 𝒫 ⇒ (P)\_ℤ. So the statement for each single infinite set is equivalent to (P)\_ℤ, as claimed.

### 4.6 Section 3 as second reader

I derived every step again.

* **Step 1.** ω\_θ ≥ 0, because the triangle function is positive definite. The formula for W\_θ holds, also for |λ|\_M = M/2. γ\_M ≥ M/3 for all M ≥ 2, so W\_{θ₁}(±γ\_M) = 0 for θ₁ ≥ 3 and K\_z has mass 1. The four coefficients in (3.1) are ≥ 0 with sum at most 1, and for λ ≢ 0 no trivial character occurs. (a) follows, also for elements with χ ≠ 0 and all λ\_i ≡ 0, where w^l is nontrivial.
* **Step 2.** One of the k+1 disjoint intervals contains none of the at most k numbers t\_i. For big i, u > M/3 gives u ≥ (M+1)/3, both distances are at most (M+1)/6, and (M+1)/6 ≤ M/4 for M ≥ 2. (3.2) is right.
* **Step 3.** The combination over α selects the products with a′ = a. The mean over v^{2k+1} = 1 selects c − d = b, and with c + d ≤ b this gives c = b, d = 0. The factor (1 − θ₀t\_i)₊ is 0 for big i, so only the set J of all big i remains. On the chosen intervals no positive part cuts anything off, and the factor is a polynomial in θ₀ and θ₁. Lagrange's formula gives (3.3) with constants that depend on k, g, a, b only.
* **Step 4** is right. The same translation is applied to all y\_i, and it does not change the moduli of the coefficients of ν.
* **Proof of Theorem B.** Infinite cyclic groups go to Φ and trivial ones are dropped. The pigeonhole argument with Drury's theorem and Lemma 3.3 is right, and so are N\_δ(F′) ≤ N\_δ(F) for F′ ⊂ F, the passage to a subsequence, and the use of Fact 3 (b) and [T], Corollary 4.

### 4.7 Section 5

* Every sentence is right. ℤ ⊕ (ℤ/2)^(ℕ), (ℚ/ℤ)^(ℕ) and ⊕\_Nℤ/N have finite subgroups that need arbitrarily many generators. That ⊕\_Nℤ/N decides the question for all groups is 1 ⇔ 2 of [T], Corollary 5.
* The list of dependences is right. Theorem B uses [T], Theorem 1, only through Corollary 4. The theorem on bounded exponent is not used, also not through [T], Corollaries 4 and 5.
* The constant C of the proof does grow with k, whichever points are chosen: for b = k one has C ≥ 2^k T\_k(7), T\_k the Chebyshev polynomial, because θ₁ is extrapolated from [3,4] to 0. See O4 for the wording.

### 4.8 Section 6, summary, overlap with [T] and [FF]

* The credits to [T], [FF], Bourgain, Pigno and Saeki (Math. Z. 141, Remark (1) on p. 91) and Ramsey (Theorems 16 and 17) are right and fair, up to F1, F3 and F4. The statement on the literature is cautious enough.
* **Theorem A.** The proof is that of [T], Theorem 3 (b), with Lemma 1 in place of the numbers Q\_s. For the statement see F3. A related tool is Lemma A in Section 6 of `AUDIT-TRANSFERENCE-AND-FINITE-GROUPS-2.md`: with Fact 3 it gives (P) for Γ^(ℕ) ⇒ (P)\_ℤ for Γ of unbounded exponent, but not Theorem A.
* **Theorem B and Lemma 2.** New is the passage from ℤ/M to ℤ³ with positive kernels, also for elements near M/2. In [T] the reductions go in the other direction, from ℤ^d to finite groups.
* **Corollary 1.** For torsion-free Γ it is [T], Corollary 4.
* **Corollary 2.** "If" is in [T], and the text says so. The corollary is the analogue for ℤ/N of 1 ⇔ 3 in [T], Corollary 4.
* I searched the text of all published notes and reports on this problem in the collection. None contains Theorem A, Theorem B or "only if" in Corollary 2.

## 5. Second derivations

They were written with knowledge of the text, so they are not blind.

### 5.1 Theorem A without [T], Theorem 1

Let F\_m, L\_m, κ, ρ, x\_m, φ and Λ″ be as in the text, let G be the dual of Γ, and let Ψ: G → 𝕋^ℕ, Ψ(g) = (x\_m(g))\_m. Then n∘Ψ = φ(n) for n ∈ ℤ^(ℕ).

*φ(Λ″) is not a Sidon set.* φ is injective on Λ″. For p = Σa\_n n with spectrum in Λ″ we have p∘Ψ = Σa\_nφ(n) and ‖p∘Ψ‖\_∞ ≤ ‖p‖\_∞. So S(φ(Λ″)) ≥ S(Λ″) = ∞.

*An operator.* For g ∈ C(𝕋^ℕ) and x ∈ G let Tg(x) = ∫ g(Ψ(x)t⁻¹) dκ(t). T is positive, and Tg = Σ\_{n∈𝒟} κ̂(n)ĝ(n)φ(n) for polynomials g. As φ is injective on 𝒟 ∋ 0, ∫Tg = ĝ(0) = ∫g for polynomials, hence for all continuous g. With |Tg| ≤ T|g| this gives ‖Tg‖₁ ≤ ‖g‖₁. So T extends to a contraction L¹(𝕋^ℕ) → L¹(G), and (Tg)^(φ(n)) = κ̂(n)ĝ(n) for n ∈ 𝒟 and g ∈ L¹(𝕋^ℕ).

*φ(Λ″) has (S).* Let μ ∈ M₀(G), let Ψ(μ) be its image under Ψ, and μ″ = κ∗Ψ(μ). The transform of μ″ is κ̂(n)μ̂(φ(n)). It vanishes off 𝒟, and φ is injective on 𝒟, so μ″ ∈ M₀(𝕋^ℕ). Since Λ″ has (S), there is f″ ∈ L¹(𝕋^ℕ) with f̂″ = μ̂″ on Λ″. Let f = T(ρ∗ρ∗f″) ∈ L¹(G). For n ∈ Λ″

f̂(φ(n)) = κ̂(n) · ρ̂(n)² · κ̂(n)μ̂(φ(n)) = μ̂(φ(n)). ∎

Only Fact 3 (a), (b) and Lemma 1 are used. T and μ ↦ μ″ are the operators W and V of [T], Theorem 1; the bound on L¹ is obtained here without the adjoint operator and without the symmetry of κ.

### 5.2 Lemma 1 from the structure of Γ

*Every group Γ of unbounded exponent contains ℤ, or a direct sum ⊕\_jℤ/N\_j with N\_j → ∞, or some ℤ(p^∞).* Let Γ be a torsion group without a subgroup of the second kind. Then only finitely many p-components Γ\_p are ≠ {0}. A basic subgroup B\_p of Γ\_p is a direct sum of cyclic groups. It has bounded exponent, because otherwise it would contain a sum of the second kind. So it is a direct summand, and Γ\_p = B\_p ⊕ D\_p with D\_p divisible, a direct sum of r\_p groups ℤ(p^∞). r\_p is finite, because infinitely many copies contain ⊕\_jℤ/p^j. As the exponent of Γ is unbounded, some r\_p ≥ 1. This is also the description in F3; the converse there holds because in B ⊕ ℤ(p₁^∞) ⊕ … ⊕ ℤ(p\_r^∞) the multiples by the exponent of B lie in a group with finite socle.

In the three cases explicit x\_m are:

* **ℤ:** x\_m = Q\_m with Q\_m > 2Σ\_{i < m} L\_iQ\_i, as in [T].
* **⊕\_jℤ/N\_j:** x\_m is a generator of the summand ℤ/N\_{j\_m}, with j\_1 < j\_2 < … and N\_{j\_m} > 2L\_m.
* **ℤ(p^∞):** x\_m = p^{−n\_m} + ℤ with n\_0 = 0 and p^{n\_m−n\_{m−1}} > 2L\_m. If m is the largest index in a relation Σ\_i k\_ix\_i = 0 with |k\_i| ≤ 2L\_i, multiply by p^{n\_{m−1}}. Then p^{n\_m−n\_{m−1}} divides k\_m, so k\_m = 0, a contradiction. ∎

### 5.3 The critical step: from cyclic groups to a torsion-free group

The most critical step is the passage from ℤ/M to ℤ³ in Lemma 2. The transfer has to keep positivity and decay, also for elements near M/2, which have no lift near 0. Here is a second proof of "only if" in Corollary 2. It works on the level of (S), with two explicit combinations, and it uses no N\_δ of the lifted sets, no Lemma 3.3 and no subsequences. The same argument proves Theorem B.

**The principle.** Let H be the dual of Γ, let Z be a compact group with torsion-free dual Δ, and let φ: Δ → Γ be a homomorphism. For Q in a finite set let κ^Q\_z (z ∈ Z) be probability measures on H with

∫χ dκ^Q\_z = Σ\_{φ(ψ)=χ} k\_Q(ψ)ψ(z) for all χ ∈ Γ,

where the sums are finite, k\_Q ≥ 0, k\_Q(0) = 1, and k\_Q(ψ) = 0 for 0 ≠ ψ ∈ ker φ. For z = 1 one sees that Σ\_{φ(ψ)=χ} k\_Q(ψ) ≤ 1. The function z ↦ ∫f dκ^Q\_z is continuous for polynomials f, hence for all f ∈ C(H). Let A\_Qν = ∫κ^Q\_z dν(z) for ν ∈ M(Z), and B\_Qf(z) = ∫f dκ^Q\_z for f ∈ C(H).

* (A\_Qν)^(χ) = Σ\_{φ(ψ)=χ} k\_Q(ψ)ν̂(ψ). If this has modulus > ε, then χ ∈ φ({|ν̂| > ε}). So A\_Q maps M₀(Z) into M₀(H).
* B\_Q is positive, B\_Q1 = 1 and ∫\_ZB\_Qf = ∫\_Hf. So B\_Q extends to a contraction L¹(H) → L¹(Z), and (B\_Qf)^(ψ) = k\_Q(ψ)f̂(φ(ψ)).

For v ∈ 𝕋 let R\_v be translations of Z with ψ(R\_vz) = v^{s(ψ)}ψ(z), where s: Δ → ℤ is a homomorphism. Suppose that for Λ′ ⊂ Γ and a map χ ↦ χ̃ ∈ Δ with φ(χ̃) = χ there are numbers c\_Q ∈ ℂ and v\_Q ∈ 𝕋 such that for all χ ∈ Λ′ and all ψ with φ(ψ) = χ

(∗) Σ\_Q c\_Q v\_Q^{s(ψ)} k\_Q(ψ) = 1 if ψ = χ̃, and = 0 if ψ ≠ χ̃.

Let Λ̃′ = {χ̃ : χ ∈ Λ′}. Then:

1. *S(Λ′) ≤ (Σ|c\_Q|) S(Λ̃′).* For p = Σa\_χχ and p̃ = Σa\_χχ̃ we have p̃ = Σ\_Q c\_Q (B\_Qp)∘R\_{v\_Q} by (∗), so ‖p̃‖\_∞ ≤ Σ|c\_Q| ‖p‖\_∞.
2. *If Λ′ has (S), then Λ̃′ has (S).* Let ν ∈ M₀(Z), let ν\_Q be the image of ν under the inverse of R\_{v\_Q}, so ν̂\_Q(ψ) = v\_Q^{s(ψ)}ν̂(ψ), and let μ = Σ\_Q c\_QA\_Qν\_Q ∈ M₀(H). By (∗) μ̂(χ) = ν̂(χ̃) on Λ′. By (S) there is f ∈ L¹(H) with f̂ = μ̂ on Λ′. Then g = Σ\_Q c\_Q (B\_Qf)∘R\_{v\_Q} ∈ L¹(Z), and by (∗) ĝ(χ̃) = f̂(χ) = ν̂(χ̃).

Hence, if (P)\_ℤ holds and Λ′ has (S), then Λ̃′ is a Sidon set by [T], Corollary 4, and so is Λ′.

**Corollary 2, "only if".** Suppose that there is no bound for c. As in the text, Fact 3 (b) gives a set Λ ⊂ Γ = ⊕\_mℤ/N\_m with (S) that is not a Sidon set and whose elements have exactly one component λ ≠ 0. Write N for the N\_m that belongs to λ and γ = ⌊N/2⌋. Let Λ^s be the set of the elements with |λ|\_N ≤ 3N/8 and Λ^b the rest. Both have (S).

*Small part.* Let Z = 𝕋^ℕ, Δ = ℤ^(ℕ), φ the reduction modulo N\_m in the m-th coordinate, and let κ^θ\_z be the product of the measures on the groups R\_{N\_m} with the densities ω\_θ(z̄\_mζ\_m), where M = N\_m in the definition of ω\_θ. Then k\_θ(ψ) = Π\_m (1 − θ|ψ\_m|/N\_m)₊. Take θ = 2 and θ = 8/3 with the weights 4 and −3, without translations, and let χ̃ = λ⋆e\_m. With t = |λ|\_N/N ≤ 3/8

4(1 − 2t) − 3(1 − 8t/3) = 1,

and k\_θ(ψ) = 0 for the other ψ over χ, because each of them has a component with |ψ\_j| ≥ N\_j/2. So (∗) holds, and S(Λ^s) ≤ 7 S(Λ̃^s).

*Big part.* Let Z = (𝕋²)^ℕ with the coordinates (x\_m,y\_m), Δ = ℤ^(ℕ) ⊕ ℤ^(ℕ), φ(n,e) = (n\_m + e\_m⌊N\_m/2⌋)\_m and s(n,e) = Σe\_m. Let κ^θ\_z be the product of the measures on the groups R\_{N\_m} with the densities (1 + Re(y\_mζ\_m^{−⌊N\_m/2⌋}))ω\_θ(x̄\_mζ\_m), θ = 3 or 4. Then k\_θ(n,e) = Π\_m 2^{−|e\_m|}(1 − θ|n\_m|/N\_m)₊ if all e\_m ∈ {0,1,−1}, and k\_θ(n,e) = 0 otherwise. This vanishes on ker φ∖{0}, since ⌊N/2⌋ ≥ N/3. Let χ̃ = (λ−γ)⋆e\_m + e′\_m, where e′\_m are the unit vectors of the second summand. Take the mean over the v with v³ = 1, with the weights 8v⁻¹ for θ = 3 and −6v⁻¹ for θ = 4. A ψ over χ with k\_θ(ψ) ≠ 0 has no component ≠ 0 outside of the m-th place, so s(ψ) = e\_m ∈ {0,1,−1}. After the mean only e\_m = 1 remains, then n\_m = (λ−γ)⋆, and so ψ = χ̃. With ϱ = |λ−γ|\_N/N ≤ 1/4 (Step 2 of the text) its coefficient is

8·½(1 − 3ϱ) − 6·½(1 − 4ϱ) = 1.

So (∗) holds, and S(Λ^b) ≤ 14 S(Λ̃^b).

By the principle both parts are Sidon sets if (P)\_ℤ holds. By Drury's theorem Λ is a Sidon set, a contradiction. ∎

**Theorem B.** Let Z = W × (𝕋³)^I, where W is the dual of Φ. Comparing the coefficients of the characters of Z, one sees that (3.3) is (∗) for the part of Λ∖{0} given by g, a, b; the numbers B\_Q of the text are the c\_Q here. So the principle applies directly to the (k+1)³ parts of the given set Λ, and Drury's theorem joins them (and the element 0). Besides (3.1) to (3.3) this needs only [T], Corollary 4, and Drury's theorem.

**Where the difficulty lies.** In Corollary 2 the variable y is needed only for even N. For odd N multiplication by 2 is an automorphism of ℤ/N and maps {|λ|\_N > 3N/8} into {|λ|\_N < N/4}, so the big part can be treated like the small one. The real obstacle is the element N/2 of order 2 with its neighbours.

## 6. Attempts to break the statements

No contradiction was found.

* **Lemma 1 in small groups:** ℚ/ℤ, ℤ(2^∞), ⊕\_pℤ/p, ⊕\_jℤ/2^j and ℤ ⊕ ℤ/2, for short sequences L\_1, L\_2, L\_3 and with all relations checked. In ⊕ℤ/6 the choice is impossible for L = 3, as it must be.
* **Boundary cases of Lemma 2:** M = 2, M = 3 (t = 1/3 is small, g ≥ 1), λ = M/2, odd and even M, elements without torsion component, a = 0, b = 0, empty parts F′.
* **Formulas of Lemma 2, in exact arithmetic:** (3.1) from the definition for M ≤ 40; the claim on big i for M < 2000; (3.3) for all elements with k = n = 1, M ≤ 60, and with k = n = 2, M\_i ≤ 12; random elements for k ≤ 4.
* **Theorem B:** infinite or trivial C\_i, Φ = {0}, infinitely many C\_i, elements with arbitrary components in Φ, 0 ∈ Λ.
* **Corollary 1:** s = 0; groups of bounded exponent with s generators for each finite subgroup (they are finite, so (P) is trivial).
* **Corollary 2:** F = {N/2}; functions c so small that only F = ∅ remains; all N\_m equal (then the theorem on bounded exponent gives a bound, in agreement with the statement); infinite sets of N such as the primes or the powers of 2.

## 7. General questions

* **Constants used before they are chosen:** none. L\_m depends on F\_m only, x\_m on L\_1, …, L\_m and x\_1, …, x\_{m−1}. The intervals, the points θ₀, θ₁, α\_u, the weights and C in Lemma 2 depend on k only (finitely many g, a, b).
* **Wrong dependences:** none. C does not depend on r, n, M\_i, F or δ, and S₁ depends on c only.
* **Sentences stronger than what is proved:** F2; in a weaker sense O1 and O4.
* **Unstated assumptions:** none that matters. (If some F\_m is empty, L\_m ≥ 1 has to be chosen; this is trivial.)

## 8. Literature search (short)

I found no earlier version of Theorem A, of Theorem B or of the corollaries, and no result that compares the answers to a question of this type in two different groups, except by passing to subgroups.

* **L. Pigno, S. Saeki,** Studia Math. 69 (1980), 133–141, pp. 138–139: the choice of Lemma 1, see F1 (read in the scan).
* **L. T. Ramsey,** *Comparisons of Sidon and I₀ sets*, Colloq. Math. 70 (1996), 103–132, Theorems 16 and 17 (read in the manuscript of 23 May 1995 and in the text of the printed version, with the same numbers). Theorem 16 is for ℤ, with dilations; Theorem 17 is for all groups, with direct sums. The credit in Section 6 is right.
* **K. J. Harrison, L. T. Ramsey,** *On partitioning Sidon sets with quasi-independent sets*, Colloq. Math. 69 (1995), 117–131, Theorems 7, 8, 12, 13 (read in the text of the printed version): the same device, for ℤ and for the class of all groups separately.
* **D. Grow, W. C. Whicher,** Canad. Math. Bull. 27 (1984), 490–493 (read completely): for ℤ the infinite question on quasi-independent sets is equivalent to a uniform finite one (pp. 491–492), by dilations and Rado's selection lemma.
* **D. J. Hajela,** *Construction techniques for some thin sets in duals of compact abelian groups*, Ann. Inst. Fourier 36, no. 3 (1986), 137–166, Section 3, Proposition 3.4 (read in a machine-made transcript): constructions of Λ(p) sets are reduced to ℤ, ⊕ℤ/p\_n, ℤ(p^∞) and ⊕ℤ/p by passing to subgroups. The result on Sidon sets to which he refers is in a paper of Edwards, Hewitt and Ross (1972) that I did not read.
* **C. C. Graham, K. E. Hare,** *Characterizing Sidon sets by interpolation properties of subsets*, Colloq. Math. 112 (2008), no. 2, 175–199, abstract and introduction: a sharper form of Pisier's theorem holds if Γ has only finitely many elements whose order is a power of 2, and fails in general if there are infinitely many elements of order 2. So for related questions torsion does matter. This fits the caution of Section 5.
* **Not openly available and not read:** J. M. López, K. A. Ross, *Sidon sets* (1975); C. C. Graham, K. E. Hare, *Interpolation and Sidon Sets for Compact Groups* (2013).

## 9. Programs, and limits of this audit

The programs `test_lemma1_theoremA.py`, `test_lemma2_exact.py`, `test_second_derivation_cor2.py` and `test_remarks.py` are in the folder `checks/bounded-rank-1/`, with their outputs. They use exact rational arithmetic, except where norms and Fourier transforms are compared numerically. `test_second_derivation_cor2.py` checks both combinations of 5.3 exactly for all N ≤ 300. The programs are not a part of any proof.

* The numbered statements of [T] and [FF] were taken as given. I had checked [T], Theorem 1, and Fact 3 in an earlier audit. The proof of Drury's theorem was not checked.
* The second derivations are not blind reconstructions.
* The literature search was short and limited to openly available texts.
* This is a report of an AI system. No human has checked it.
