*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper or the notes from which it is composed; the same agent had written `AUDIT-QUASI-INDEPENDENT-SUBSETS-2.md` before. No human has checked the paper or this report. The object is the paper `papers/p034-pigno-saeki-question-groups-of-bounded-exponent.tex` in the version before the corrections (44 pages, sha256 of the .tex `35d8a978ad52413eac7aef7c52569f99b89e0628bafa0b91e2fd7827adc2604a`); line numbers refer to that version. The part of this auditor: the abstract, Sections 1, 9, 11 and 12, "Provenance" and the bibliography line by line; it also derived all numbered statements of the other sections again. The findings 1 to 9 and 11 are carried out in the paper. Of finding 10 the paper has the book of López and Ross and one sentence on the dichotomy problem. Version 2, which is described in Section 10, differs from the published paper only in the description of the audits and in two references (in the remark after Corollary 11.4 and in the entry [TN]). The programs are in `checks/paper-question-4/`. sha256 of the original report: `46be2909e8e7de8c3fa37d38805c2a2f203db934d222206e088d20f55b6d3eec`.*

# Audit 4: "The question of Pigno and Saeki on Sidon sets for groups of bounded exponent"

**Object.** `p034-pigno-saeki-question-groups-of-bounded-exponent.tex` (1767 lines, sha256 `35d8a978ad52413eac7aef7c52569f99b89e0628bafa0b91e2fd7827adc2604a`) and the PDF (44 pages), the version before the corrections. Line numbers are those of this .tex.

**Auditor.** No. 4, an AI agent. I had no part in finding the proofs or in writing the paper. Date: 31 December 2026.

**My part.** Abstract, Sections 1, 9, 11, 12, Provenance and bibliography, line by line; the other sections as a reader. In the end I re-derived the other sections, too, because Theorem 1 rests on them. I opened the public notes and their audit reports only after I had formed my own opinion on my part.

## 1. Result

**The paper as a whole: VALID WITH MINOR FIXES.**

I found no error and no gap in a numbered statement or in a proof. All numbered statements are VALID. No constant is used before it is chosen. The statements on Z, on "all other groups" and on "we do not know a single group of unbounded exponent" are correct. I found no earlier proof of Theorem 1.

Two things must be changed before publication:

1. **Line 150 (Section 1.2).** The description of Theorem 7 in words is stronger than Theorem 7. Read literally, it would answer the question of Pigno and Saeki for all groups. Theorem 7 itself is stated and proved correctly.
2. **Line 1710.** The open place for the audits of this paper.

I recommend five more small changes (credits and wording, findings 3 to 7). I proposed exact texts for findings 1 and 3 to 7. The rest is optional.

**Version 2.** While I was finishing this report, a corrected version of the paper appeared (version 2). I compared it with the audited version (version 1). Its 39 numbered statements are the same letter for letter, so the verdicts hold for it, too. It takes up all my findings, and I found no error in the changes (Section 10).

## 2. Verdicts

"Re-derived" means: every step checked by hand, all constants recomputed.

| Statement | Verdict | What the constants depend on |
|---|---|---|
| Theorem 1 | VALID, re-derived | no bound is claimed; the proof gives Sid(Λ) ≤ n + (1+n)·64(K\_0 log N)^4 with n = \|Φ\|, K\_0 = max(1/ρ, k(Λ,C+1)/c), so it depends on N and on Λ |
| Corollary 1.1 | VALID, both proofs re-derived | S\_0: N and the function c |
| Theorem 2 | VALID, re-derived | κ/16, absolute; N and δ only in the hypothesis |
| Theorem 3 | VALID, re-derived | c, C: N and ρ |
| Theorem 4, Corollary 1.2 | VALID, re-derived | k: Λ and L |
| Lemmas 2.1, 2.2, 2.3 | VALID, re-derived | none |
| Lemma 2.4 (Bourgain) | VALID, re-derived | δ, Φ: Λ and c |
| Lemmas 3.1, 3.2, 3.3 | VALID, re-derived | 3.3: absolute; r\_M in 3.1 depends on M, which is harmless |
| Lemmas 4.1, 4.2, 4.3 | VALID, re-derived | absolute |
| Lemmas 5.1, 5.2, 5.3 | VALID, re-derived | n\_0: m, d; C(a): a |
| Theorem 5 (counting) | VALID, re-derived | θ, d\_0: a and η |
| Lemmas 6.1, 6.2, 6.3 | VALID, re-derived | m, θ, d\_0, k\_0: δ; n\_1: δ and the number of elements of Φ |
| Proposition 7.1 | VALID, re-derived | k: L, δ', δ'', ν |
| Lemma 8.1 | VALID, re-derived | 64(D log N)^4 |
| Proposition 10.1, Lemmas 10.2, 10.3, 10.4 | VALID, re-derived | 10.3: π |
| Proposition 10.5 | VALID, re-derived | none |
| Theorem 6 (transference) | VALID, re-derived | (b): 1 and ‖τ‖; (c): ‖τ‖ and ‖τ‖² |
| Theorem 7 (i), (ii) | VALID, re-derived | S\_\*: Λ, N, b, r (not the free system) |
| Corollaries 11.1, 11.2 | VALID, re-derived | no bound is claimed |
| Lemma 11.3 | VALID, re-derived | ‖τ‖ ≤ e^{1/2} \< 2; n\_i = 2R\_i+1 depends on i and F\_i |
| Corollaries 11.4, 11.5 and the remark on Z/n | VALID, re-derived | S\_1: the function c |
| Theorem 8 (Rider), Corollary A.1 (Drury) | VALID, re-derived | 4α^{-4}; 4(nS)^4 |

The quoted result in 12.3 agrees with [BE2], Proposition 1. I did not audit its proof.

## 3. Findings

### Must be changed

**Finding 1. Line 150, Section 1.2 (description of Theorem 7). Informal sentence stronger than the theorem. No effect on any proof.**

The text says: "First, let Λ be a set with property (S) in an arbitrary group. If the elements of Λ are sums of an *arbitrary* element of a fixed subgroup of bounded exponent and of boundedly many summands from given sets of bounded size, and if different choices of the summands always give different sums, then Λ is a Sidon set (Theorem 7)."

Two hypotheses of Theorem 7 are missing:

* The uniqueness must hold for sums with ANY finite number of summands, not only for sums with boundedly many. Counterexample to the literal reading: r = 1, Γ\_0 = {0}, and B\_x = {0, x, −x} for one element x of each pair {x, −x} that meets Λ∖{0}. Sums with at most one summand are always unique, so every set Λ would satisfy the hypothesis, and the whole question would be answered.
* The sets must be symmetric, B\_i = −B\_i. The proof needs this, because the set D of Theorem 6 is symmetric.

Corrected text (from "If the elements" on):

```latex
Let $\Gamma_0$ be a subgroup of bounded exponent, and let $B_i=-B_i\ni0$ $(i\in I)$ be finite sets with a
bounded number of elements such that different choices of $\gamma_0\in\Gamma_0$ and of $x_i\in B_i$, almost
all $x_i=0$, always give different sums $\gamma_0+\sum_ix_i$. If every element of $\Lambda$ is such a sum with
an \emph{arbitrary} $\gamma_0\in\Gamma_0$ and with at most $r$ summands $x_i\ne0$, where $r$ is fixed, then
$\Lambda$ is a Sidon set (Theorem \ref{thm:free}).
```

**Finding 2. Line 1710, Provenance.** The open place for the audits of this paper must be filled.

### Recommended

**Finding 3. Line 157, Section 1.3, "Criteria". Credits no longer up to date.** The sentence on Lewko's paper [L] (bounded exponent) is right. But in December 2026 the decomposition of Sidon sets into finitely many quasi-independent sets was announced for ALL discrete abelian groups: Y. Yu, preprint, Zenodo, 12 December 2026, doi:10.5281/zenodo.25136562 (the theorem is on proportionately dissociated sets in abelian groups; Pisier's theorem gives the rest); M. Lewko, formal proof in Lean 4, registry entry PALOMAR-2026-12-15-000051, version 1. I read the statements and did not check the proofs. Corrected text in place of "We do not use it.":

```latex
In December 2026 the decomposition of Sidon sets into quasi-independent sets was announced for all discrete
abelian groups, by Yu \cite{Y} in a preprint and by Lewko \cite{L2} as a formal proof in Lean; we have not
checked these proofs. We do not use any of these results.
```

I also proposed the two entries for the bibliography.

**Finding 4. Line 153, Section 1.3. A trap for the claim of novelty.** At the end of Section 5 of [B85] there is a remark that for bounded groups "the proof of Theorem 3 simplifies" and that "the result was obtained independently by T. Ramsey". Theorem 3 of [B85] is another statement: B(Λ) = B\_d(Λ) (discrete measures) implies that Λ is a Sidon set. Two other sources confirm this reading: M. Déchamps-Gondim, Séminaire Bourbaki, exposé 623 (1983/84), Théorème 3.6, and the review Zbl 0538.43004 of L. T. Ramsey and B. B. Wells, Houston J. Math. 10 (1984), 117–125. It is easy to take the remark for an earlier proof of Theorem 1; the automatic summary of a search engine did so. One sentence prevents this:

```latex
The remark on groups of bounded order at the end of \cite[Section~5]{B85} concerns another theorem: if on
$\Lambda$ the transform of every measure coincides with that of a discrete measure, then $\Lambda$ is a Sidon
set.
```

**Finding 5. Line 1618, Section 12.2. The list "What is known in all groups" is not complete.** Two notes of the same folder are missing. Proposed text after "for a special class of sets.":

```latex
By \cite[Theorem~1]{QI} there is also a positive answer for the sets $\Lambda$ for which there are $N\ge2$ and
$C$ with $\abs Q\le C\log\abs{\gen Q/N\gen Q}$ for all finite nonempty quasi-independent $Q\subset\Lambda$. If
$\Gamma$ has bounded exponent, this condition always holds; no infinite set of integers satisfies it. Further
necessary conditions for property (S) in all groups, which have content for sets of integers, are in
\cite{SD}.
```

[QI] is NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md, [SD] is NOTE-SETS-OF-SMALL-DOUBLING.md. The sentence "There is no independent second proof of Theorem 1" stays right, because [QI] uses the same scheme.

**Finding 6. Line 267, Section 2.6. Very minor.** "The only way in which property (S) is used in this paper is the following lemma" is not true for Section 11: Theorem 6 (a) transfers property (S) itself, and Theorem 7 uses that. Corrected text: "In the proof of Theorem 1 property (S) is used only through the following lemma." (This is also what 12.2 says.)

**Finding 7. Line 1604, Section 11.4. Very minor.** Among the things not found in the literature the text lists "the case of groups with torsion". But in Schneider's result, quoted in line 1602, the target groups Z/m(j) have torsion. Corrected text: "the case in which the groups Γ\_i in Lemma 11.3 have torsion".

### Optional

**Finding 8. After Corollary 11.4 (line 1578). A small addition that supports the abstract, 1.2, 1.5 and 12.1.** *If (P) holds for ONE group of unbounded exponent, then it holds for Z, and so for all torsion-free groups.* Here (P) is the statement of 11.3: every set with property (S) is a Sidon set. So the question is at least as hard for every other group of unbounded exponent as for Z.

Proof. If Γ has an element of infinite order, then Γ contains a copy of Z. Otherwise Γ is a torsion group with elements of arbitrarily large order. Suppose that (P) fails for Z. Take finite F\_m ⊂ Z∖{0} with ∪F\_m ⊂ ⊕Z as in Propositions 10.5 (a) and 10.1, and σ, τ, R\_m as in Lemma 11.3 for F\_m ∪ {0}. Choose successively y\_m ∈ Γ of order larger than 2R\_m·h, where h is the order of the finite group ⟨y\_1,...,y\_{m−1}⟩. Then n·y\_m is not in this group for 1 ≤ n ≤ 2R\_m. So φ(k) = Σ k\_m y\_m is injective on {k : |k\_m| ≤ R\_m for all m}, and Theorem 6 gives a counterexample in Γ. ∎

I also wrote out the full text.

*Credit.* I found this proof while I was auditing the paper. Later I saw that the statement is Theorem A of `NOTE-GROUPS-WITH-TORSION-OF-BOUNDED-RANK.md` in the public repository, with nearly the same proof. According to that note the successive choice of the elements y\_m is known: Pigno and Saeki, Studia Math. 69 (1980), 133–141, proof of Lemma 5 (I have not read this paper). So the remark must be credited to the note.

**Finding 9. Line 1458, proof of Theorem 6.** "Tν ≥ 0 if ν ≥ 0" has no reason in the text. One line is enough: (Tν)(G) = ∫U1 dν = ‖ν‖ ≥ ‖Tν‖.

**Finding 10. Sections 1.1 and 1.3.** For the question one could also cite López and Ross, *Sidon sets*, p. 165 (after [B85]). One could mention the dichotomy problem, the context of [GM] and [B85]; for the integers a solution was announced by A. Uyar, preprint, Zenodo, 28 December 2026, doi:10.5281/zenodo.25705883. This text does not mention A(E) = B\_0(E), and I see no direct consequence for the question on Z.

**Finding 11. Cosmetic.** The entry [B2] is the only published source for which the bibliography does not say what was read. In line 173 "All bounds depend on N" is loose: k(Λ,L) in Theorem 4 and the bound κ/16 do not. Better: "Our bound for the Sidon constant depends on N, and we do not compute it."

## 4. Record of the check, in seven groups (a) to (g)

**(a) Section 9.** The order of choice is

N → s\_0, κ → (δ, Φ) for κ/17 → ρ = κ²e^{−λ\_δ} → c, C(N,ρ) → k\_\* = k(Λ, C+1) → K\_0 = max(1/ρ, k\_\*/c).

There is no circle.

* Test and claim: 3κ² = s\_0, so the hypothesis of Theorem 2 is exactly the negation of (9.2), and κ/16 > κ/17.
* Hypothesis (1.1): A has maximal ratio among ALL nonempty subsets of A\_0, so (1.1) holds for every subgroup U of ⟨A⟩ (A∩U is empty or one of these subsets). K > K\_0 ≥ 1/ρ gives the other hypothesis.
* End: m ≤ log|V|/(C+1) ≤ Cm/(C+1) \< m, with m ≥ 1.
* 0 is in Φ if it is in Λ. The finite set Φ is added back at the end with the explicit constant n + (1+n)Sid(Λ'). An empty Λ' is harmless. Λ may be infinite, since only finite subsets are tested.
* N = 1 is trivial. For N = 2, log N \< 1 causes no problem: s\_0 \< 0.023, κ \< 0.09, and 2D log N > 1 in Lemma 8.1.

**(b) Theorem 6.** (11.1) to (11.5) are all right with the conventions of the paper. V, U and T are positive and have norm at most 1; V(dx) = dx by (11.2) and (11.3). The coefficient of Tν at φ(k) is σ^(k) ν^(k) for k in D, and 0 outside φ(D). T maps M\_0 to M\_0, because |σ^| ≤ 1 and φ is injective on D (finite fibres would be enough); it maps L¹ to L¹ and P\_δ to P\_δ (here (11.2) is needed). Metrizability is used nowhere.

**(c) Theorem 7 and Corollaries 11.1, 11.2.**

* (i) The density 1 + tΣe is at least 1 − t(b−1) > 0. φ\_1 is injective on D by the definition of a free system, φ\_2 because −1, 0, 1 are different modulo 3. The exponent of Γ' divides 6N.
* (ii) The constant does not depend on the free system. The direct sum of the counterexamples is again a free system with the same N and b; the number of summands may be infinite.
* Corollary 11.2: with L = 2r²+1 every position is outside of the inner parts for exactly 2r of the L shifts, and r·2r \< L. Carries do no harm, because the uniqueness is proved for the integers x\_m by divisibility and size: 4r \< q^{2r+1}. Negative exponents are harmless.
* The statement covers exactly the sets of integers with a signed base-q representation of weight at most r, for fixed q and r. These sets are thin: D\_r(q) has at most C(q,r)(log x)^r elements in [−x, x] for x ≥ 2.
* My program confirmed the partition for r up to 7 (counts of shifts) and the uniqueness by complete enumeration for r = 1, 2 and q = 2, 3.

**(d) Section 11.3.** All implications are right. The bound ‖τ‖ \< 2 does not depend on the number of coordinates. Torsion in the Γ\_i is allowed in (i). The function c in (3) ⇒ (1) is min(1, 4 sup\_m N\_δ(F\_m)). In (2) ⇒ (3) different cyclic groups can be embedded into different summands Z/N.

**(e) Credits.** All quotations and attributions that I could check are right (Section 7).

* Pigno and Saeki asked for all compact abelian groups whether the property characterizes Sidon sets ([PS], p. 91; verbatim in the paper).
* Bourgain: the results quoted from [B85] are there. For [B84] only the review could be compared; the paper says so.
* Malliavin-Brameret and Malliavin, Rider, Pisier, Drury and Lewko are credited correctly; Lewko's result on bounded exponent is no longer the newest one (finding 3).
* "We have found no earlier proof of Theorem 1 in the sources that we could read" is not too strong. My own searches found none either: arXiv, OpenAlex, Crossref and the web; the works that cite [PS], [PS0], [B85] and [P83], and the 200 most recent ones that cite [GM]; and all 687 entries of zbMATH Open in the class 43A46 (thin sets, Sidon sets). In that class, apart from [PS] itself, only the reviews of [B84] and [B85] treat property (S). For 253 of the entries no review is readable; these I could judge only by their titles.
* It is said clearly what was read (one exception: finding 11). The changes are findings 3, 4, 7 and 10.

**(f) Sentences against proofs.**

* Lines 150 and 267 are stronger than what is proved (findings 1 and 6).
* The abstract (line 70) and the sketch in 1.4 (line 168) leave out hypothesis (1.1) when they speak of "many relations". I had judged this harmless in a summary. But Theorem 3 is false without (1.1), as an example of the second auditor in version 2 shows. So the more careful wording of version 2 ("all of whose nonempty subsets have many relations") is better. All other sentences of the abstract are right.
* "For all other groups the question stays open" and "We do not know a single ..." are right; finding 8 supports them.
* In 12.1 "three places" and in 12.2 "three values of c" are right.

**(g) Attempts to refute.** All failed:

* An infinite subgroup or coset never has (S): lift a singular measure in M\_0 of the quotient and average over the annihilator. In finite form N\_δ → 1 for large finite groups.
* Λ = Γ finite is trivial.
* Γ\_0 × {q^j} with infinite Γ\_0 contains infinite cosets and does not have (S).
* {(γ\_j, q^j)} is quasi-independent for every choice of γ\_j, hence a Sidon set.
* {q^i + q^j} contains sums of two large sets, so it does not have (S), in accordance with Corollary 11.2.
* In a family H\_j × {q^j} with growing finite groups H\_j one finds N\_δ ≥ 1/4 for all δ, so it does not have (S).

## 5. Second derivations

### A. Theorem 6 without the functional f ↦ ∫Uf dν

For continuous g on G\~ put Tg = (σ∗g)∘Ψ. Then T1 = 1 and |Tg| ≤ T|g|.

1. *T is a contraction of L¹.* Let λ be the image of dx under Ψ. Then λ^(k) = 1 if φ(k) = 0, and 0 otherwise. So (σ∗λ)^(k) = σ^(k)·1{φ(k)=0} = 1{k=0} by (11.2), that is, σ∗λ is the Haar measure dy of G\~. As σ is symmetric, ∫Tg dx = ∫(σ∗g) dλ = ∫g d(σ∗λ) = ∫g dy. Hence ‖Tg‖\_1 ≤ ∫T|g| dx = ‖g‖\_1.
2. *Coefficients.* For a polynomial g, Tg = Σ σ^(k) g^(k) φ(k), because k∘Ψ = φ(k). As φ is injective on D, the coefficient at φ(k), k ∈ D, is σ^(k) g^(k), and outside φ(D) it is 0. By continuity this holds for all g in L¹.
3. *Measures.* Let h\_α ≥ 0 be polynomials with integral 1 and h\_α^ → 1 pointwise. The functions T(ν∗h\_α) have norm at most ‖ν‖ and coefficients σ^(k) ν^(k) h\_α^(k) at φ(k). So they converge weak\* to a measure Tν with norm at most ‖ν‖ and the coefficients (11.4), and Tν ≥ 0 if ν ≥ 0. Nets are allowed, so metrizability is not needed.
4. *Part (b) by duality.* For p = Σ a\_k k and q = Σ a\_k φ(k), k ∈ F, and continuous g: ∫ q·conj(Tg) dx = Σ a\_k σ^(k) conj(g^(k)) = ∫ (σ∗p)·conj(g) dy. So ‖σ∗p‖\_∞ ≤ ‖q‖\_∞, and p = τ∗(σ∗p) gives ‖p‖\_∞ ≤ ‖τ‖ ‖q‖\_∞. The inequality ‖q‖\_∞ ≤ ‖p‖\_∞ is clear from q = p∘Ψ. ∎

### B. Section 9 as a statement on a sequence

Let N ≥ 2, let Λ have (S), and suppose that Λ is not a Sidon set. Fix κ, s\_0 and (δ, Φ) as in the paper. Then Λ' = Λ∖Φ is not a Sidon set. So by Lemma 8.1 there are finite nonempty subsets of Λ' with ratio larger than n, for every n. In each of them choose a nonempty subset A\_n of maximal ratio K\_n > n; then (1.1) holds for A\_n.

* Theorem 2 gives F\_{A\_n}(s\_0) > ρ log|⟨A\_n⟩| with ρ = κ²e^{−λ\_δ}, which does not depend on n.
* For n ≥ 1/ρ Theorem 3 gives V\_n and m\_n ≥ 1 cosets γ\_i + V\_n, quasi-independent modulo V\_n, each with at least cK\_n > cn elements of Λ, and log|V\_n| ≤ Cm\_n. Here c and C do not depend on n.
* As soon as cn ≥ k(Λ, C+1), Corollary 1.2 with L = C+1 says that there are at most log|V\_n|/(C+1) ≤ Cm\_n/(C+1) \< m\_n such cosets. Contradiction. ∎

This shows the only thing that matters for the constants: ρ, c and C are fixed before n tends to infinity.

### C. Proposition 10.1 as a statement on a c\_0-sum

Let Λ = ∪F\_m ⊂ ⊕Γ\_m, 0 ∉ F\_m, with sup\_m N\_δ(F\_m) → 0 for δ → 0, and let a\_m(b) = ‖b|F\_m‖\_{A(F\_m)} for functions b on Λ. By Lemma 10.3 and duality, sup\_m a\_m(b) ≤ ‖b‖\_{B(Λ)} ≤ π sup\_m a\_m(b). The finitely supported functions are dense in A(Λ), and for them the norms of A(Λ) and B(Λ) are equal. Hence A(Λ) = {b ∈ B(Λ) : a\_m(b) → 0}. So Λ has (S) if and only if a\_m(μ^) → 0 for all μ ∈ M\_0(G). For μ ≥ 0 this holds, because a\_m(μ^) ≤ ‖μ‖ N\_{δ\_m}(F\_m) with δ\_m → 0. For general μ use Lemma 10.4. ∎

## 6. Programs (numerical evidence is not proof)

My own programs, in the folder `checks/paper-question-4/`; all ran without a failure.

* `partition_test.py` (exact integers): the partition and the uniqueness in Corollary 11.2.
* `transference_test.py` (floating point): Theorem 6 and the measures of Theorem 7 (i) for Z/3 × Z/101: injectivity of φ\_1, φ\_2, positivity and mass of the operator, (b) and (c).
* `fejer_test.py` (floating point): Lemma 11.3 (ii) with Theorem 6 (b), two coordinates.
* `examples_test.py` (floating point): lower bounds for N\_δ for simple families in (Z/2)^n, n = 4, 6, 8, in accordance with Corollary 1.1.
* `remark_test.py` (exact): the injectivity in finding 8 and the literal reading in finding 1.
* `constants_test.py` (exact): elementary inequalities between the constants in Sections 5 to 9 and 11.2.

I also compiled the audited .tex and the versions with my changes: 44 pages each, no undefined reference or citation.

## 7. Sources

**Opened and compared; the paper quotes them correctly.**

* [PS], p. 90 and 91 (scan): the quotation in 1.1 is verbatim.
* [GM], Chapter 13, [PS0] and [P83], p. 89: text in the index of a search engine.
* [B85]: preprint IHES/M/85/11 in the index of a search engine (formulas partly garbled): Lemma 6, Propositions 14 and 16, Theorems 1, 3 and 4, Proposition 2, Corollary 6.
* [B84]: only the review Zbl 0565.43006.
* [B2], [M1], [M2], [Sch]: PDF files of the journals. [SV]: text in the index of a search engine.
* [BLNT]: arXiv:1805.10918v3, Proposition 4. [L]: arXiv:2606.06669v1, Theorem 1.2.
* [HR], [Ra]: manuscripts of the authors, Theorems 8, 13 and 16, 17.

The bibliographic data agree with Crossref and zbMATH Open. (For [HR] Crossref gives the year 1996, zbMATH 1995 as in the paper.)

**No open copy found:** [Dr], [G], [HMP], [MM], [R], Pisier 1981, [GM] Chapter 12, López and Ross. The paper says "Not read" or "quoted after" where it cites them.

**Provenance.** I compared every sentence with the notes and audit reports in the public repository (commit 402d7448): numbers of auditors, who found what, what was taken from which report. All of it is right.

## 8. Readability

An expert who sees the paper for the first time can follow it. The plan of the proof in 1.4 is good. The order of the sections is right, and the dependence of the constants is always stated. I found no superfluous passage. The only passage that misleads is line 150.

## 9. What I did not check

* The proofs in the cited notes [TN], [N], [BE2], [FF], [SD]; I only compared the statements. ([QI] I had audited before.)
* The proofs of Yu, Lewko and Uyar.
* The original papers that are not openly available (Section 7).
* About 80 older works that cite [GM]: OpenAlex answered no more requests, because its free daily budget was used up.
* The reports of the other three auditors. I have not read them, so that my report stays independent.

## 10. Version 2 of the paper

Version 2 (.tex with 1802 lines, sha256 `f0b415bf65a1faa7fa1ced5e187e33f9100000f40a32e9ad29f88990dd02c349`; 46 pages) was not the object of this audit. I compared it with version 1 word by word (43 changed places) and checked every change, and I read its Sections 1, 2, 9, 10 and 11 once more in full.

* The numbers of the statements and formulas have not changed. The .tex compiles without an undefined reference, and the PDF belongs to it.
* The new mathematical text is right:
  * the example after Theorem 3, which shows that (1.1) cannot be omitted (it uses 256 log 2 \< 179);
  * nn(F) ≥ log|F|, and N\_δ(A) ≥ min(δ, 1/2), so that Theorem 2 has content only for δ \< κ/16;
  * one admissible pair is enough in Proposition 7.1, because c\_L ≤ 1/(128√5) \< 1/33;
  * Theorem 1 once more from the second proof of Corollary 1.1, with three admissible pairs;
  * the remark after Corollary 11.4 (finding 8).
* The quotations from the notes [BR], [BW], [QI], [SD], [SR] and the new sentences on the history of the proofs agree with the notes and reports in the public repository.

Three points remain. None of them is mathematical.

1. The entry [TN] refers to `papers/p034-tilde-problem-discrete-abelian-groups.pdf` "in the same repository", and Provenance refers to the four reports `AUDIT-PAPER-QUESTION-OF-PIGNO-AND-SAEKI-1.md` to `-4.md`. At commit 97f9b594 (31 December 2026, 09:09 UTC) none of these files was in the public repository. They must be published before the paper or together with it.
2. Line 1727 says that the corrections "have not been audited". This can now be made more precise: "The corrections and the last paragraphs of Sections 11.3 and 12.2, which quote later notes, were written after the audits. The fourth auditor compared the two versions and checked these changes. This description of the audits has not been audited."
3. I did not check what version 2 says about the other three auditors and their reports.

The programs and their outputs are in `checks/paper-question-4/`; the file `README.md` there says which program belongs to which part of this report.
