*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is version 1 of `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS.md`: Sections 4 to 6, that is, random sets of integers (Theorem 3), the remarks and the credits, and Section 2 as second reader. The verdict on this part is VALID WITH MINOR FIXES; no proof had to be corrected. The findings are carried out in the published version 2, with two exceptions of form: for Finding 1 the theorem of the first auditor was taken in place of the corrected theorem that is proposed here, which is another form of the condition; version 2 refers to its proof and to Proposition R in Section 5. Finding 6 concerns a text that was proposed for the problem sheet; the sheet has a shorter text. In Finding 5 (and F3 in the first appendix) the clause on an unpublished draft was not taken over. Section 4 contains a second derivation of the count in Section 4.2 (d). The first appendix is the second reading of version 2, that is, of those parts that are not in version 1; this auditor had no part in them. Its result: the new mathematics is right, and there is no gap. The small corrections F1, F3 and F4 are carried out; F2 is no longer needed, because the condition |A| ≤ d² can be dropped. Sections 5 and 6 of this appendix are additions by this auditor; the first auditor has checked them and found no gap; a credit that was missing in Section 6 is added there. The second appendix, written on 31 December 2026, is the second auditor's check of the two texts in `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`, which are versions of these additions by the first auditor. Its result: Theorem 4 and its proof are VALID WITH MINOR FIXES, the lemma and the corollary in Section 2 of that file are VALID, and there is no gap. The fixes are carried out there. sha256 of the original texts: eead853fc791d88163f410d75e0bbfdb1b01278922f7137686d2a038c28d4660 (report), 8987174a9daaf49bf28acfa6171d69f7a293dbe29c539649b018f63f0533a7a6 (appendix 1), 3a36fe1dee7eb4ceed399248deac1f90dd0d78b613572904bd4ead5d251c7aef (appendix 2).*

# Audit report (auditor 2): "Short relations, random sets of integers, and the property A(Λ) = B\_0(Λ)" (P034)

Written by an AI agent that had no part in writing the text. No human has checked this report.

**Object.** Version 1: `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS.md` (38807 bytes, sha256 67c2ee5af85f8c8db507103c318a6f17413fd39b3f77bf15917ef91b88ae5945) and `SHEET-SHORT-RELATIONS.md` (1033 bytes, sha256 7046ce3c1bf7c4e3d3cbaed566f79ffe001b7311eaafcefb1fe247c610e78c77). Both hashes agree.

**My part.** Section 4 (Theorem 3); the text and the examples after Theorem 3 in Section 1; Sections 5 and 6; "In plain words"; the sheet text; Section 2 (Theorem 1) as second reader. I read the whole text. I did not look for other reports on it.

## 1. Result

**I found no error in a proof.** Theorem 1 and Theorem 3 are right, with the constants and the order of the quantifiers as stated. Nothing in the proofs has to be changed. But two claims about what the text achieves are wrong or misleading and have to be corrected before publication:

1. **Theorem 2 is true, but it is no restriction on the sets with (S).** Its conclusion holds for every set Λ, with or without (S), as soon as K ≥ e^{C/η}; and the theorem says nothing on the size of K(Λ, η). For integers and d = C log n this is the pigeonhole principle. So Theorem 2, the Example after it and item (1) of the sheet have no content as a "necessary condition for (S)" (Finding 1, with proof and a corrected theorem). Theorem 3 uses Theorem 1 and not Theorem 2; it is not affected.
2. **Theorem 3 (a) is known for nonincreasing p\_n**: Fan, Queffélec and Queffélec 2023, Theorem 5.12, with a similar method and with the same example N\_j = 2^(2^j) (Finding 2).

### Verdicts

| Item | Verdict |
|---|---|
| 4.1, norm estimate (4.1) | VALID |
| 4.2, Proposition: (a) number of elements | VALID |
| 4.2 (b) exponential integral | VALID |
| 4.2 (c) the number k | VALID |
| 4.2 (d) relations | VALID |
| 4.2 as a whole, with its quantifiers | VALID |
| 4.3, part (b) for p\_n ≤ C\_0 n^(−α) | VALID |
| 4.4, part (a) for p\_n ≤ C\_0 n^(−α) | VALID |
| 4.5, nonincreasing p\_n, and the remark on measurability | VALID |
| **Theorem 3 (a) and (b)** | **VALID** |
| Text and examples after Theorem 3 | VALID WITH MINOR FIXES (mathematics right; credit: Findings 2, 3, 4) |
| Section 2, **Theorem 1** (second reader) | **VALID** |
| Section 5 | VALID WITH MINOR FIXES (Findings 1, 8) |
| Section 6 | VALID WITH MINOR FIXES (Findings 1 to 5, 7, 9) |
| "In plain words" | VALID WITH MINOR FIXES (Finding 1) |
| Sheet text | VALID WITH MINOR FIXES (Findings 1, 2, 3, 4, 6) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

"Minor" means: no proof has to be repaired, and the corrected texts are given below. For what the text claims to achieve Findings 1 and 2 are not minor; without them I would not publish it. Theorem 2, its remark and its example belong to the other auditor; I read them once and found their proofs right.

## 2. Findings

### Finding 1. The conclusion of Theorem 2 holds for all sets, also without (S)

*Place.* Title and statement of Theorem 2; the Example after it; "In plain words" ("First, in every group a set with (S) …" and the last sentence); Section 5, first item; Section 6, last paragraph ("New here … Theorems 1 and 2"); sheet, item (1), "New as far as we know: (1)", and the last line.

*What is wrong.* The proof is right. But the theorem only says that there is a number K(Λ, η), and such a number exists for every Λ.

(a) *Integers, d = C\_2 log(n+1) with C\_2 = 40 as in (4.1).* Let 0 < η ≤ 1, A ⊂ [−n, n] ∖ {0}, |A| ≥ e^{1/η} d, and let B ⊂ A have at least |A|/2 elements. (As |A| ≤ 2n, we have 1/η ≤ log(2n/d) < log(n+1), so ηd > 40.) Put l = ⌊ηd/2⌋. Then ηd/4 ≤ l ≤ ηd/2 ≤ |B|. The set B has at least (|B|/l)^l ≥ (e^{1/η}/η)^l ≥ e^{l/η} ≥ e^{d/4} = (n+1)^10 subsets with l elements. Their sums are integers in [−ln, ln], so they take at most 2ln + 1 ≤ 40 n log(n+1) + 1 < (n+1)^10 values. Hence two different subsets have the same sum, and the difference of their indicator functions is a relation with coefficients 0, ±1 and length ≤ 2l ≤ ηd. This is the conclusion of Theorem 2; (S) was not used. In the same way the Example after Theorem 2 holds for every Λ ⊂ ℤ ∖ {0} for which |Λ ∩ [−n, n]|/log n is not bounded. (In vector spaces over F\_2, with d = C log |W|, the argument is the Hamming bound of coding theory.)

(b) *All groups, every admissible d.* There is an absolute constant C such that K(η) = e^{C/η} is sufficient for every Λ in every compact abelian group; the condition |A| ≤ d² is not needed for this. This is the consequence of Proposition R in Section 5 below, with a complete proof.

(The proof in the note gives a value of K(Λ, η) in terms of δ and Φ from Fact 1; among other things it needs K ≥ 225κ²/δ² with κ² = η/(24C\_1). With this value the statement would say something about a set Λ for which the value is much smaller than e^{1/η}. But the theorem does not state the value, and nothing is known about δ.)

The content is lost where 𝓕\_A(C\_1κ²/K) is replaced by its trivial bound C\_1κ²d. If this term is kept, the condition has content: typical random sets violate it (proof at the end of Section 5 below), and this is how Theorem 3 (b) is proved.

*Seriousness.* No proof is affected, and neither is Theorem 1 or Theorem 3. But this is the first of the two results that the text announces. It must be corrected before publication.

*Is the repair complete?* Yes. The following theorem is proved in Section 5 below with the proof of the author, only without the last estimate. That proof has to replace the first paragraph of Section 3 of the note (up to "This proves the first assertion"); the second paragraph, on disjoint supports, stays, with (1.2) in place of ηd.

*Corrected text for Section 1* (in place of Theorem 2 and the Example; the Remark on |A| ≤ d² can stay without its last sentence):

> **Theorem 2 (a necessary condition for (S)).** *Let G be a compact abelian group, let Λ ⊂ Γ have (S), and let κ ∈ (0,1). There are numbers K\_0 ≥ 1 and C\_4, which depend only on Λ and κ, with the following property. Let A ⊂ Λ∖{0} be a finite nonempty set with entropy dimension at most d, K := |A|/d ≥ K\_0 and |A| ≤ d². Then every subset A″ ⊂ A with at least |A|/2 elements contains a relation of length at most*
>
> 2𝓕\_A(9C\_1κ²/K) + 54C\_1κ⁴d/K + C\_4.  (1.2)
>
> *Consequently there are relations in A with pairwise disjoint supports and lengths at most (1.2), whose supports together contain at least half of the elements of A.*
>
> *What this says.* Relations of length ≤ ηd, with a fixed η ∈ (0,1], exist in every finite set A ⊂ Γ∖{0} with |A| ≥ e^{C/η}d, also without (S); for sets of integers and d = C\_2 log(n+1) this is the pigeonhole principle. So the theorem says something only about sets for which 𝓕\_A(9C\_1κ²/K) is smaller than a constant times d/log K. An example are typical random sets A as in 4.2, if κ is small (depending on α), K is large and n is large: then (1.2) is at most an absolute constant times κ⁴d/K, by the computation in 4.2 (b), but A has no relation of length ≤ c d/log K, where c > 0 depends on α only, by the count in 4.2 (d).

The sentence before Theorem 2 ("And the relations in question are short: … This leads to") should be replaced by "This gives the following condition."

*Corrected text for "In plain words"* ("First, …" and the last sentence):

> First, a necessary condition for (S) in every group: a finite part A of a set with (S) which is much larger than its entropy dimension contains linear relations whose length is bounded in terms of an exponential integral of A. This says more than the pigeonhole principle, by which every set of this size has relations of a certain length: sets that look like random sets have no relations much shorter than that, but the condition requires them; so such sets, if they are dense enough, do not occur in a set with (S). … What stays open, in groups of unbounded exponent, is the case of sets whose dense finite parts contain still shorter relations, or have a large exponential integral.

*Corrected text for Section 5, first item:*

> Theorem 2 is a necessary condition for (S) in every compact abelian group, also in the circle group. It excludes sets with arbitrarily dense finite parts A for which 𝓕\_A is small and which have no very short relations. It does not answer the question of Pigno and Saeki, neither for ℤ nor for any other group of unbounded exponent. By the theorems of Rider and Pisier and the remark after Theorem 2, a set with (S) which is not a Sidon set would have to contain, for every K ≥ 1, finite sets A with Kd ≤ |A| ≤ d², where d ≥ d(A); and for every κ, if |A|/d ≥ K\_0(Λ, κ), at least half of each such A would be covered by disjoint relations with lengths at most (1.2). (For 0 < η ≤ 1 disjoint relations of length ≤ ηd which cover half of A exist in every finite A ⊂ Γ∖{0} with |A| ≥ e^{C/η}d.) I know no set with (S) for which Theorem 2 is not vacuous for large K: …

For Section 6 see Finding 5, for the sheet Finding 6.

### Finding 2. Theorem 3 (a) is known for nonincreasing p\_n, and so is the example

*Place.* Section 1 after Theorem 3 ("For p\_n = O(1/n) part (a) is a theorem of Katznelson and Malliavin; Section 6 says what else is known"); the Example with N\_j = 2^(2^j); Section 6, first item, last sentence ("Part (a) of Theorem 3 is a routine extension to P\_n = O(log n) with the same ideas; I did not find it stated"); sheet, "Known before".

*What is wrong.* A. Fan, H. Queffélec, M. Queffélec, *Old and new results on the Furstenberg sets*, arXiv:2303.06850v1 (13 March 2023; published in Trends in Mathematics (2025), 181–217, doi 10.1007/978-3-031-80453-3\_7), Theorem 5.12: "Assume that δ\_k is decreasing and m\_N = O(log N). Then R is almost surely Sidon, hence not Hartman-distributed." Here R is the set of independent selection with probabilities δ\_k, and m\_N = δ\_1 + … + δ\_N. The abstract announces it: "It is also proved that a class of random sets of integers are Sidon sets when Bourgain's condition is not satisfied; this generalizes a result of Kahane-Katznelson." The proof is similar to 4.4: a count of relations (lemma of Li, Queffélec and Rodríguez-Piazza), splitting into residue classes in place of colours, Drury's theorem, and in addition Pisier's criterion. The remark after the theorem has the example x\_j = 2^(2^j), δ\_n = log x\_{j+1}/x\_{j+1} for x\_j < n ≤ x\_{j+1}, and says that nδ\_n is not bounded. This is the example of the note. So in part (a) only the case p\_n ≤ C\_0 n^(−α) without monotonicity can be new, and this is a routine variant.

*Seriousness.* Credit; must be corrected before publication. The proof in 4.4 can stay (it is short and complete).

*Corrected text, Section 1:* "Part (a) is known for nonincreasing p\_n (Fan, Queffélec and Queffélec 2023, Theorem 5.12) and, before that, for p\_n = O(1/n) (Kahane and Katznelson 2007); see Section 6." At the end of the Example: "(This example is in the paper of Fan, Queffélec and Queffélec, in the remark after Theorem 5.12.)" *Section 6:* see the text under Finding 3.

### Finding 3. The case p\_n = O(1/n) with independent selection: attribution

*Place.* Section 1 after Theorem 3; Section 6, first item; sheet.

*What is wrong.* The text says that this is a theorem of Katznelson and Malliavin (1966). Li, Queffélec and Rodríguez-Piazza say so ("a well-known result of Y. Katznelson and P. Malliavin"). But Kahane and Katznelson (arXiv:0705.4261v1), whose reference [1] is the paper of 1966, write: "The class of random sequences studied in this work is different from those appearing in earlier work, [1], [2], [3]." Also C. C. Graham and O. C. McGehee, *Essays in Commutative Harmonic Analysis* (1979), Theorem 13.1.2, state the result of Katznelson and Malliavin for another model: p\_j points are chosen at random in finite arithmetic progressions Q\_j, and if the Q\_j are independent, Σ(#Q\_j)^(−ε) < ∞ for some ε > 0 and p\_j/log #Q\_j is bounded, then the closure of the union is almost surely a Helson set. They add that the idea of the proof reappears in later papers of Katznelson, where a probability space is constructed whose points are almost all Sidon sets. (I read this only in an extracted text of the chapter; one half of the theorem is missing there.) For independent selection the sources that I could read are Kahane and Katznelson 2007, Theorem 1, and Li, Queffélec and Rodríguez-Piazza, Remark 2. The introduction of M. Lupini, *Bohr separation and interpolation for Fourier Sidon sets* (Zenodo, 24 December 2026, doi 10.5281/zenodo.25598614; read in an extracted text), also names Kahane and Katznelson, Theorem 1, for the case O(1/n). The paper of 1966 is not openly available; I have not read it.

*Seriousness.* Small, but it concerns three places.

*Corrected text for Section 6, first item* (its middle part, on the dichotomy of Li, Queffélec and Rodríguez-Piazza and on Katznelson 1973, is right and can stay):

> *Nonincreasing p\_n with P\_n = O(log n), in particular p\_n = O(1/n).* Then Λ is almost surely a Sidon set. For p\_n = O(1/n) (without monotonicity) this is Theorem 1 of J.-P. Kahane and Y. Katznelson, *Entiers aléatoires, ensembles de Sidon, densité dans le groupe de Bohr et ensembles d'analyticité* (arXiv:0705.4261v1, 29 May 2007; C. R. Acad. Sci. Paris, Ser. I 345 (2007), 21–24, doi:10.1016/j.crma.2007.06.001; read in the arXiv version, which gives sketches of proofs; the detailed paper, J. Anal. Math. 105 (2008), 363–378, was not read). They write Λ as a finite union of quasi-independent sets and show also that Λ is almost surely not dense in the Bohr group. D. Li, H. Queffélec and L. Rodríguez-Piazza, *Some new thin sets of integers in harmonic analysis* (arXiv:0912.4214v1, 21 December 2009; J. Anal. Math. 86 (2002), 105–138), Remark 2 in Section 2, give a proof by a count of relations and Pisier's criterion. They attribute the result to Y. Katznelson and P. Malliavin (C. R. Acad. Sci. Paris 262 (1966), 490–492; not read); according to Kahane and Katznelson the random sets in that paper belong to another class. For nonincreasing p\_n with P\_n = O(log n) it is Theorem 5.12 of A. Fan, H. Queffélec and M. Queffélec, *Old and new results on the Furstenberg sets* (arXiv:2303.06850v1, 13 March 2023; Trends in Mathematics (2025), 181–217), with a similar method; the example after Theorem 3 is in the remark after that theorem. For another model (O(log n\_j) random points in progressions of length n\_j) K. J. Harrison and L. T. Ramsey, *On partitioning Sidon sets with quasi-independent sets*, Colloq. Math. 69 (1996), 117–131, Theorem 1, prove that the random set is almost surely a finite union of quasi-independent sets. So part (a) of Theorem 3 is known for nonincreasing p\_n. For p\_n ≤ C\_0 n^(−α) without monotonicity it is a routine variant with the same ideas.

(I read the paper of Fan, Queffélec and Queffélec in the arXiv version and the paper of Harrison and Ramsey in an extracted text. The author should look at both before quoting them.)

### Finding 4. A part of Theorem 3 (b) follows from a published note of this collection

*Place.* Section 1, last paragraph before Section 2 ("and (b) would be a statement about all sets of integers which, as far as I know, is open"); Section 6, last item ("So part (b) of Theorem 3 is new only as far as I know"); sheet.

*What is missing.* `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, Corollary 3 (b): if Λ has (S), then |Λ ∩ P| ≤ C(1 + log L)² for every arithmetic progression P of length L. If P\_n/(log n)² is not bounded, then almost surely |Λ ∩ [1,n]| ≥ P\_n/2 for infinitely many n of a sequence with P\_n/(log n)² → ∞ (Chebyshev, Borel–Cantelli). So Λ does not have (S), and no hypothesis on the size or the regularity of the p\_n is needed. For still larger P\_n (larger than exp(C(log log n)²)) this follows already from Bourgain's estimate log D(F) > exp(c(log|F|)^(1/2)) for the arithmetical diameter D(F) of all sufficiently large finite subsets F of a set with (S) (Proposition 16 of the preprint IHES/M/85/11, read in an extracted text; for F ⊂ [1, n] we have D(F) ≤ Cn). New in part (b) is the range in which P\_n/log n is unbounded and P\_n = O((log n)²).

*Seriousness.* Small (credit inside the collection).

*Corrected text.* Section 1: "… which, as far as I know, is open (it is known if P\_n/(log n)² is not bounded: `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, Corollary 3 (b))." Section 6, last item: "In the papers that I could read I found no statement on A(Λ) = B\_0(Λ) for random sets. If P\_n/(log n)² is not bounded, part (b) of Theorem 3 follows from Corollary 3 (b) of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, for arbitrary p\_n. The case P\_n = O((log n)²) is new as far as I know."

### Finding 5. The header line and the paragraph "Other AI agents …"

*Place.* Line 3; last paragraph of Section 6. I was told that the paragraph has to be replaced.

*What is wrong.* The paragraph gives no places for the earlier texts, and it does not say that a bound for the fourth powers of the coefficients in terms of 𝓕\_A is already in the published `NOTE-BOUNDED-EXPONENT.md`. *Seriousness.* Editorial, and credit inside the collection.

*Proposal for the header:* "Written on 31 December 2026 by an AI agent. Two other AI agents, who had no part in writing the text, audited it. No human has checked it. It does not answer the question of Pigno and Saeki."

*Proposal for the paragraph:*

> **What comes from earlier texts of this collection, and what is new.** The earlier notes on this question in this collection and the audit reports on them were also written by AI agents. For vector spaces over F\_2 random sets A had been considered there before: with normalised products ∏(1 + θε\_γγ), ε\_γ random signs, as test measures (`AUDIT-TILDE-PROBLEM-B.md`, Section 7, item 3, with a short second moment computation for each single coefficient and for the property A(Λ) = Ã(Λ); `AUDIT-TILDE-PROBLEM-A.md`, Section 5.1, numerically), and with Gibbs measures e^{βp}/Z (`AUDIT-TILDE-PROBLEM-C.md`, Section 5, with a sketch of a moment computation and the remark that random sets give no counterexample; `AUDIT-TILDE-PROBLEM-B.md`, Section 7, numerically). A bound for the sum over all characters of the fourth powers of the coefficients of a random density, in terms of the exponential integral of A, is in `NOTE-BOUNDED-EXPONENT.md`, Section 2.5, for Gibbs measures; for the products over F\_2 another AI agent had used a bound for the sum of the fourth moments in a draft that is not published. New here, as far as I know, are the following points: the restriction to words with more than k letters, which gives the factor e^{−4k} in (2.1); the use of Steinhaus variables, which makes the estimate independent of the group; Theorem 1 and the necessary condition in Theorem 2; part (b) of Theorem 3 in the range P\_n = O((log n)²).

I checked these places in the published texts. The clause on the unpublished draft I cannot check; the author has to confirm it or to delete it.

### Finding 6. The sheet text

*Place and what is wrong.* Item (1) is true, but see Finding 1. Besides: A must not contain 0; d is any upper bound of the entropy dimension, which is not defined on the sheet; the coefficients (0, ±1, ±2) and the disjoint supports should be named. Item (2) is right. "Known before" is not right (Findings 2, 3, 4). "The missing case is that of many short relations" is too coarse after Finding 1. *Seriousness.* As Findings 1 and 2.

*Corrected text* (a shorter form of (1) would be: "A necessary condition for (S) in every group (Theorem 2): dense finite parts of Λ contain linear relations shorter than a bound given by an exponential integral; sets that behave like random sets violate it."):

> **P034, partial results in all groups, in particular in Z** (`NOTE-SHORT-RELATIONS-AND-RANDOM-SETS.md`). Property (S): A(Λ) = B\_0(Λ). Question of Pigno and Saeki: is every set with (S) a Sidon set?
> (1) A necessary condition for (S) in every group. For a finite set A of characters different from 0 let d be an upper bound of (E‖Σ ω\_a a‖)²/|A| (maximum norm; ω\_a independent and uniform on the unit circle), K = |A|/d and F(t) = log ∫ exp(t Σ\_A Re a). If Λ has (S) and 0 < κ < 1, there are K\_0 and C, depending only on Λ and κ, such that every finite A ⊂ Λ∖{0} with K ≥ K\_0 and |A| ≤ d² is covered at least to one half by linear relations with coefficients 0, ±1, ±2, disjoint supports and lengths ≤ 2F(9C\_1κ²/K) + 54C\_1κ⁴d/K + C (C\_1 is an absolute constant). Typical random sets violate this for large K. (For 0 < η ≤ 1 relations of length ≤ ηd exist in every finite set A of characters different from 0 with |A| ≥ e^{C/η}d, also without (S).)
> (2) Random sets of integers, n selected independently with probability p\_n, where p\_n ≤ C n^(−α) for some α > 0 or p\_n is nonincreasing: almost surely Sidon if p\_1 + … + p\_n = O(log n), and almost surely without (S) otherwise. So they give no counterexample.
> Known before: the Sidon part of (2) for nonincreasing p\_n (Fan, Queffélec and Queffélec 2023) and for p\_n = O(1/n) (Kahane and Katznelson 2007); the statement on (S) in (2) if (p\_1 + … + p\_n)/(log n)² is not bounded (`NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, Corollary 3). New as far as we know: (1), and the statement on (S) in (2) for smaller sums.
> Open: the question itself for Z and for every group of unbounded exponent. What is missing is the case of sets whose dense finite parts have relations shorter than the bound in (1), or a large F.

### Finding 7. References for Pisier's theorem and for "quasi-independent sets are Sidon sets"

*Place.* End of 4.4; Section 6, first paragraph ("The theorems of Rider, Pisier and Drury are standard; see the sources of `NOTE-SETS-WITH-PROPERTY-S.md`"). That note has no entry for Pisier's theorem. *Seriousness.* Small.

*Corrected text.* Section 6: "For the theorems of Rider and Drury see the sources of `NOTE-SETS-WITH-PROPERTY-S.md`. The theorem of Pisier is in G. Pisier, *De nouvelles caractérisations des ensembles de Sidon*, Adv. in Math. Suppl. Stud. 7B (1981), 685–726, and *Arithmetic characterizations of Sidon sets*, Bull. Amer. Math. Soc. 8 (1983), 87–89; see Section 11 of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`." End of 4.4: "Quasi-independent sets are Sidon sets (for instance Theorem B of `NOTE-SETS-WITH-PROPERTY-S.md` with r = 1) …".

### Finding 8. Section 5, second and fourth item: small wording

The comparison with `NOTE-BOUNDED-EXPONENT.md` is right in substance. (i) Second item: "to a subgroup and to many independent cosets of it" should be "to a finite subgroup V and to many cosets x\_i + V, where the x\_i form a set that is quasi-independent modulo V" (Theorem 3 there). (ii) Fourth item: "Let Γ have exponent N" should be "Let N ≥ 2, let Γ have exponent dividing N, δ ∈ (0,1)" (Theorem 2 there). *Seriousness.* Very small.

### Finding 9. Bibliographic data; an optional remark

Kahane–Katznelson: C. R. Acad. Sci. Paris, Ser. I 345 (2007), 21–24. Li–Queffélec–Rodríguez-Piazza: J. Anal. Math. 86 (2002), 105–138, doi 10.1007/BF02786646. Optional: Kahane and Katznelson give already a simple example with np\_n not bounded and Λ almost surely a Sidon set (probability 1/2 at the powers of 3, 1/n otherwise); it is not monotone. Optional: Fan, Queffélec and Queffélec write (Problem 8) that they do not know whether in their Theorem 5.12 the condition lim inf m\_N/log N < ∞ is enough. For the Sidon property it is not: if lim sup m\_N/log N = ∞, the set is almost surely not a Sidon set, by the count in the second item of Section 6 of the note, and there are nonincreasing sequences with both properties (p\_n = i/n for N\_i < n ≤ N\_i², p\_n = (i+1)/N\_{i+1} for N\_i² < n ≤ N\_{i+1}, with N\_i growing fast). This is elementary.

## 3. The derivation, line by line

### Section 4.1

The points x\_j have distance 2π/(8n), so every x is within π/(8n) of one of them, and Bernstein's inequality gives an error ≤ n‖q‖·π/(8n) = (π/8)‖q‖. As 1 − π/8 = 0.607 > 1/2, ‖q‖ ≤ 2 max|q(x\_j)|. The largest of the four numbers Re(i^l z) is ≥ |z|/√2. Each of the 32n variables is a sum of |A| independent variables Re ω\_0, so E e^{tX} = I\_0(t)^{|A|} ≤ e^{t²|A|/4}. With t = 2(log(32n)/|A|)^{1/2} the expected maximum is ≤ (|A| log(32n))^{1/2}. The factor 2√2 gives (8|A| log(32n))^{1/2}. 32n ≤ (n+1)^5 for all n ≥ 1, with equality for n = 1; so C\_2 = 8·5 = 40, also for n = 1. That 0 may belong to A does no harm.

### Section 4.2

*Quantifiers.* κ depends on α only (C\_1, C\_2 are absolute). The conditions on K are K ≥ 1, K ≥ 50κ²/δ², K ≥ 2C\_1, s ≤ x, and the last one in (d); they depend on δ and α only. "Large n" depends on δ, K, α, C\_0 and not on the numbers q\_m. No constant is used before it is chosen.

*(a)* The variance is Σq\_m(1 − q\_m) ≤ Kd. Chebyshev gives failure ≤ Kd/(Kd/2)² = 4/(Kd) ≤ 1/8 for Kd ≥ 32. K\_A ≥ K/2 ≥ 25κ²/δ².

*(b)* |τr| ≤ 1 and e^u ≤ 1 + u + u² for |u| ≤ 1 give e^{τr} − 1 ≤ τr + τ². The expectation over the random set factorises into 1 + q\_m(e^{τcos(mx)} − 1) > 0, and 1 + t ≤ e^t gives e^{τ²Kd}∫e^{τQ}. ∫Q = 0 and ∫Q² = ½Σq\_m², because the m ∈ I are positive and different. ‖Q‖ ≤ Kd. τKd = 2C\_1κ²d = 2C\_1C\_2κ² log(n+1) = (α/8) log(n+1) ≤ (α/4) log n for n ≥ 2. So the second term of the integral is at most a constant times (log n) n^{−α/4}, and the integral is ≤ 2 for large n. Markov with the factor 16: probability of failure ≤ 2/16. The exponent τKd ≤ (α/4) log n is needed: see the numerical test in Section 6.

*(c)* C\_1κ²/K\_A ≤ 2C\_1κ²/K = τ and 𝓕\_A is nondecreasing. The second term is ≤ 2C\_1κ⁴d/K. The log⁺ term is 0 as soon as d ≥ 2K. The constants log 16 + C\_1 log(2/(κδ)) are ≤ C\_3κ⁴d/K for large n. k depends on n, K and α only, it is not random, and k ≥ 1.

*(d)* A relation is determined by its support and its nonzero coefficients, because ℤ has no torsion. So a relation with l elements in its support gives exactly l! elements of T\_l. l = 1 is impossible, and l ≤ length ≤ 2k. For given coefficients and n\_2, …, n\_l the equation determines n\_1, with m\_1 ∈ {±1, ±2} at most one integer. The count includes all relations with l ≤ 2k, also longer ones; this is an upper bound. k < 2C\_3κ⁴d/K + 1 gives 2k ≤ s. s ≤ x = 4Kd holds if K² ≥ 2C\_3κ⁴ and Kd ≥ 1. Σ\_{l≤s} x^l/l! ≤ (x/s)^s e^s. ex/s ≤ eK²/(C\_3κ⁴) = b, and b ≥ e because s ≤ x. (ex/s)^s ≤ b^s = b²·b^{4C\_3κ⁴d/K}. With d ≤ 2C\_2 log n the inequality (4C\_3κ⁴d/K) log b ≤ (α/4) log n follows from (log b)/K ≤ α/(32C\_2C\_3κ⁴) = 8C\_1²C\_2/(C\_3α). As b grows only like K², this holds for all large K, with a bound that depends on α only. So the expected number is ≤ C\_0b²n^{−α/4} → 0.

The three events have probability ≥ 1 − 3/8, and then Theorem 1 applies to A with d, K\_A, κ, δ, k (0 ∉ I, κ < 1).

### Section 4.3

n\_i ≥ P\_{n\_i} ≥ B log n\_i ≥ B log 2 gives n\_i > n\_{i−1}², n\_i ≥ r\_i and n\_i ≥ 4. So 2 ≤ n′ = ⌊√n\_i⌋ < n\_i, and the minimality of n\_i gives P\_{n′} < B log n′ ≤ ½B log n\_i. Hence the sum over I\_i is ≥ ½B log n\_i ≥ 2K\_iC\_2 log n\_i ≥ K\_iC\_2 log(n\_i + 1). The I\_i are disjoint since √n\_i > n\_{i−1}. p\_m ≤ C\_0m^{−α} < C\_0n\_i^{−α/2} on I\_i, and thinning makes q\_m smaller. λ\_i ∈ (0,1]. A\_i has the distribution required in 4.2, with K = K\_i ≥ K\_{δ\_i} and n\_i ≥ n(δ\_i, K\_i). N is monotone in the set, so the event for Λ ∩ I\_i has probability ≥ 1/2. It depends only on Λ ∩ I\_i; so the events are independent, and the second Borel–Cantelli lemma applies. Fact 1 with c = κ/400 gives the contradiction, because P\_{δ\_i} ⊂ P\_δ for δ\_i ≤ δ and because the finite set Φ meets only finitely many I\_i.

### Section 4.4

P\_n = O(log n) for n ≥ 2 gives P\_n ≤ C(1 + log n) for n ≥ 1. 0 and repeated elements are impossible, since Λ\_c is a set of positive integers. l = 1 and l = 2 are impossible (positive, different). n\_l is determined by the others and the signs, n\_l > n\_{l−1}, so p\_{n\_l} ≤ C\_0n\_{l−1}^{−α}. There are 2^{l−1} sign choices after σ\_l = 1. Σ\_{l≥3} 2^{l−1}y^{l−2}/(l−2)! ≤ 2e^{2y}. 2P\_n/r ≤ (α/2)(1 + log n) and e^{α/2} ≤ e^{1/2} < 2. The dyadic sum: 1 + (j+1) log 2 ≤ 2 + j. So P(E\_M) → 0 for each colour. The sets E\_M decrease, so almost surely Λ is a finite set and r quasi-independent sets. Finite subsets of ℤ and quasi-independent sets are Sidon sets; Drury's theorem gives the union.

### Section 4.5 and the remark on measurability

(a) np\_n ≤ P\_n for nonincreasing p\_n; so p\_n ≤ C(1 + log n)/n ≤ C\_0n^{−1/2}. (b) If p\_n ≥ n^{−1/2} for infinitely many n, then for these n p′\_m ≥ n^{−1/2} for all m ≤ n and P′\_n ≥ n^{1/2}; otherwise P\_n − P′\_n is constant for large n. The thinned set has the hypotheses of 4.3 with α = 1/2, C\_0 = 1. (S) passes to subsets. This includes p\_n = 1 for all n. The remark on Fubini's theorem is right: for almost every Λ the section of the null set is a null set, so there is a choice of the colours or deletions outside of it.

### Text and examples after Theorem 3

Sidon sets have (S), so "Λ has (S) if and only if Λ is a Sidon set" holds almost surely, and "both true", "both false" is right. p\_n = min(1, f(n)/n) with 0 ≤ f(n) ≤ n^{1/2}, f → ∞ satisfies p\_n ≤ n^{−1/2} and P\_n/log n → ∞. The Example: (log t)/t decreases for t ≥ e and N\_1 = 4, so p\_n is nonincreasing, p\_1 = 1, all p\_n ≤ 1. For N\_{j−1} < n ≤ N\_j, n ≥ 3, the last block contributes ≤ n·(log n)/n = log n, the earlier blocks ≤ Σ\_{i\<j} log N\_i = (2^j − 2) log 2 ≤ log N\_j = 2 log N\_{j−1} ≤ 2 log n, and Σ1/m ≤ 1 + log n; so P\_n ≤ 1 + 4 log n. The set {2^(j²) + i : 1 ≤ i ≤ j} has at most ½(log\_2 n + (log\_2 n)^{1/2}) elements up to n and contains progressions of every length; so it is not a Sidon set.

### Section 2 (second reader)

θ ≤ δ/5 and θ\_1 = √3eθ ≤ 0.942. *(2.1):* Bonami's inequality with 3^{−|S|/2} is applied to the coefficients (√3θ)^{|S|}c\_S = (θ\_1/e)^{|S|}c\_S, |S| > k; the restriction |S| > k gives e^{−4k}ρ². The induction for real coefficients and the step to complex ones are right. ρ is the transform of Φ, Φ is a trigonometric polynomial, and Parseval's formula is applied to it. The variables ω\_a²a(2y+u) are uniform for fixed y, u, also for elements of order 2. *2.3:* if two sets represent χ, the difference of the sign vectors has coefficients in {−2, …, 2} and length ≤ 2k; a letter in only one of the sets would give a = 0. *(2.2)* is right in both cases. *2.4:* the three complements have probabilities ≤ 1/16, 3/4, 1/16. The two inequalities for ϑ follow from (1.1) with C\_1 = 31: 3e² = 22.2 ≤ 31 and 9e⁴/16 = 30.7 ≤ 31, and 124 log(2/(κδ)) is larger than log 16 plus either term of the maximum. *2.5:* Z ∈ [3/4, 5/4], |ν̂(χ)| ≤ (4/3)(δ/5 + δ/4) = 0.6δ; Hölder gives |A|^{3/4}ϑ ≤ θ|A|/8; the end is κ/160. Theorem 1 is VALID.

### Section 5

Every sentence was checked. First item: see Finding 1. Second and fourth item: right, up to Finding 8. In the notation of `NOTE-BOUNDED-EXPONENT.md` the function F\_A at 3κ² is 𝓕\_A(3κ²/K) here, and Theorem 2 there has the hypothesis F\_A(3κ²) ≤ κ²e^{−L}d with L = 1 + 4δ^{−4} log N; so β = κ²e^{−L} depends on κ, δ, N only, and the conclusion is N\_δ(A) ≥ κ/16. Theorem E of `NOTE-LAYERED-SETS.md` holds in every group. The heuristic part of the fourth item is called heuristic. Third item: right.

### Section 6: quotations

I compared every quotation with the sources that are open. Kahane–Katznelson, Theorems 1 and 2 and the O(log N) argument: right. Li–Queffélec–Rodríguez-Piazza, Theorems 1.9, 1.10, 2.2 and Remark 2: right. Neuwirth, Theorem 5.5: right.

*The dichotomy.* Their text after Remark 2 says: "taking selectors of mean δ\_1, δ\_2, …, with (δ\_n)\_n decreasing, one has: (a) either almost surely Λ is a Sidon set (if nδ\_n is bounded); (b) or almost surely C\_Λ contains c\_0 (if nδ\_n is not bounded), and Λ is even uniformly distributed." Taken literally, (b) contradicts the example after Theorem 3. Their Section 2 begins with the assumption that δ\_n = α\_n/n with (α\_n) tending to infinity. So the reading of the note (np\_n → ∞) is right.

*Their Theorem 2.2 and (S).* There p\_n = c(log log n)/n and the properties hold with positive probability. np\_n → ∞ gives P\_n/log n → ∞, and Theorem 3 (b) with p\_n ≤ C\_0n^{−1/2} shows that almost surely Λ does not have (S). So sets with all these properties and without (S) exist. The sentence of the note is right.

"Almost surely |Λ ∩ [1,n]| ≥ ½P\_n for infinitely many n of a sequence with P\_n/log n → ∞" is right (Chebyshev and Borel–Cantelli along a sparse subsequence).

## 4. Second derivation of the count in 4.2 (d)

This derivation does not count tuples. Let 0 < ρ ≤ 1 and let W\_ρ(A) be the sum of ρ^{Σ|m\_a|} over all nonzero m ∈ {−2, …, 2}^A with Σm\_aa = 0. The number of relations of length ≤ s in A is at most ρ^{−s}W\_ρ(A). Let v(y) = 2ρ cos y + 2ρ² cos 2y. The integral of ∏\_{a∈A}(1 + v(ax)) is 1 + W\_ρ(A). By independence

1 + E W\_ρ(A) = ∫ ∏\_{n∈I}(1 + q\_n v(nx)) dx.

v ≥ −1/4 − 2ρ² ≥ −9/4, so the factors are ≥ 0 if all q\_n ≤ 4/9 (large n). Let g(x) = Σq\_nv(nx). Then ∫g = 0, |g| ≤ 4ρKd, and since the coefficient of cos(Nx) in g is 2(ρq\_N + ρ²q\_{N/2}), ∫g² ≤ 8ρ²Σq\_n² ≤ 8ρ²C\_0n^{−α/2}Kd. So

E W\_ρ(A) ≤ ∫(e^g − 1 − g) ≤ ½e^{4ρKd}∫g² ≤ 4ρ²C\_0Kd·n^{−α/2}e^{4ρKd}.

With x = 4Kd, s ≤ x and ρ = s/x the expected number of relations of length ≤ s is at most (s²/x)C\_0n^{−α/2}(ex/s)^s ≤ s·C\_0b²n^{−α/4} for s and b as in the text. This is the bound of the text up to the factor s = O(log n), and it tends to 0. So the count in (d) is confirmed by an independent method.

## 5. Proofs for Finding 1

### Proposition R (short relations in arbitrary sets; no property (S))

*There are absolute constants c ∈ (0,1) and C ≥ 1 with the following property. Let G be a compact abelian group, B ⊂ Γ∖{0} finite, and let j be an integer with 1 ≤ j ≤ |B|/C. If B has no relation with coefficients in {−1, 0, 1} and length ≤ 2j, then d(B) ≥ c·j·log(|B|/(Cj)).*

*Consequence.* *There is an absolute constant C′ such that for every η ∈ (0,1] the following holds in every compact abelian group. Let A ⊂ Γ∖{0} be a finite set with entropy dimension at most d and |A| ≥ e^{C′/η}d. Then every A″ ⊂ A with at least |A|/2 elements contains a relation (with coefficients 0, ±1) of length ≤ ηd.* So every such A has the property of Theorem 2.

I do not claim that these statements are new; I did not search for them.

*Proof of the consequence.* Let K(η) = 2C e^{8/(cη)} and C′ = log(2C) + 8/c; so e^{C′/η} ≥ K(η). If A\_1 ⊂ A has at least |A|/2 elements, then [[A\_1]] ≤ [[A]] gives d(A\_1) ≤ |A|d/|A\_1| ≤ 2d. *First, ηd ≥ 2.* Choose B ⊂ A with |B| ≥ |A|/2 which for no a ≠ −a contains both a and −a. Then B has no relation with coefficients 0, ±1 and length ≤ 2, and |B| ≥ C. The proposition with j = 1 gives 2d ≥ d(B) ≥ c log(|A|/(2C)) ≥ c(C′/η − log(2C)) ≥ 8/η. *Second,* let j = ⌊ηd/2⌋; so j ≥ 1 and ηd/4 ≤ j ≤ ηd/2. Suppose that A″ has no such relation. |A″| ≥ K(η)d/2 ≥ (K(η)/η)j ≥ Cj. The proposition gives 2d ≥ d(A″) ≥ c(ηd/4) log(K(η)/(Cη)) > c(ηd/4)·8/(cη) = 2d, a contradiction.

*Proof of the proposition.* Let M = |B|, ε = 1/576, C = 2^{5+4/ε}ε^{−2}, c = ε/3200.

*(i) The set where Σ\_B Re a is large.* Claim: m{x : Σ\_{a∈B} Re a(x) ≥ εM} ≤ (Cj/M)^{εj/4}. Let q = ⌊M/j⌋. As M/j ≥ C ≥ 2/ε, we have q ≥ M/(2j) and j ≤ εM/2. Choose disjoint B\_1, …, B\_j ⊂ B with q elements each; fewer than j elements are left. For x in the set, Σ\_i Re Σ\_{B\_i} a(x) ≥ εM − j ≥ ½εqj. Each of the j summands is ≤ q, so at least εj/4 of them are ≥ εq/4. With h = ⌈εj/4⌉ there is J ⊂ {1, …, j}, |J| = h, such that F\_J = ∏\_{i∈J} Σ\_{a∈B\_i} a satisfies |F\_J(x)| ≥ (εq/4)^h. The integral of |F\_J|² is the number of pairs of families (a\_i), (b\_i), i ∈ J, a\_i, b\_i ∈ B\_i, with Σa\_i = Σb\_i. If the families are different, then Σ(a\_i − b\_i) over the i with a\_i ≠ b\_i is a relation with coefficients ±1 and length ≤ 2h ≤ 2j, since the B\_i are disjoint. This is excluded. So ∫|F\_J|² = q^h. By Chebyshev's inequality and since there are at most 2^j ≤ 2^{4h/ε} sets J, the measure is at most 2^{4h/ε}q^h(εq/4)^{−2h} ≤ (2^{4/ε}·32j/(ε²M))^h = (Cj/M)^h ≤ (Cj/M)^{εj/4}.

*(ii)* Let L = (εj/4) log(M/(Cj)) and τ = L/M. Outside of the set in (i) the exponential exp(τΣRe a) is ≤ e^{ετM}, on it ≤ e^{τM}. So the integral is ≤ e^{ετM} + e^{τM−L} ≤ 2e^{ετM}, that is, 𝓕\_B(τ) ≤ εL + log 2.

*(iii)* The number c·j·log(M/(Cj)) is L/800. If L < 800, the assertion is trivial, as d(B) ≥ 1. Let L ≥ 800 and β = (2τ)^{1/2}. Since t log(1/t) ≤ 1/e, τ ≤ ε/(4eC) ≤ 1/144; so β² ≤ 1/72, β²M = 2L ≥ 1600, and 𝓕\_B(β²/2) ≤ L/576 + L/576 = β²M/576.

*(iv)* Let p = Σ\_{a∈B} ω\_aa, X = max Re p, I = ∫exp(β Re p(x))dx. With I\_0(t) = Σ(t/2)^{2i}/(i!)² we have E I = I\_0(β)^M and E I² = ∬∏\_a I\_0(β|a(x) + a(y)|)dxdy. From I\_0(t) ≤ e^{t²/4} and |a(x) + a(y)|² = 2 + 2Re a(x−y) we get E I² ≤ exp(β²M/2 + 𝓕\_B(β²/2)). From log I\_0(β) ≥ log(1 + β²/4) ≥ β²/4 − β⁴/32 we get (E I)² ≥ exp(β²M/2 − β⁴M/16). By the Paley–Zygmund inequality P(I ≥ ½E I) ≥ ¼(E I)²/E I² ≥ ¼exp(−β⁴M/16 − 𝓕\_B(β²/2)). If I ≥ ½E I, then βX ≥ log I ≥ M(β²/4 − β⁴/32) − log 2, so X ≥ βM/6. If one ω\_a is changed, X changes by at most 2; McDiarmid's inequality gives P(X ≥ E X + t) ≤ exp(−t²/(2M)). Suppose E X < βM/12. With t = βM/12 we get ¼exp(−β⁴M/16 − 𝓕\_B(β²/2)) ≤ exp(−β²M/288), hence 𝓕\_B(β²/2) ≥ β²M/288 − β⁴M/16 − log 4. But β⁴M/16 ≤ β²M/1152 and log 4 < 1600/1152 ≤ β²M/1152. So 𝓕\_B(β²/2) > β²M/576, in contradiction to (iii). Hence [[B]] ≥ E X ≥ βM/12, and d(B) = [[B]]²/M ≥ β²M/144 = L/72 ≥ L/800. ∎

The bound is of the right order: for the columns (x, x³, …, x^{2t−1}) of the BCH codes in F\_2^{st} (no relation of length ≤ 2t, |B| = 2^s − 1) d(B) ≤ C st, and j log(|B|/j) with j = t is about st log 2 if log t is small compared with s. In the consequence e^{C′/η} cannot be replaced by a function of smaller order, that is, by e^{o(1/η)}: typical random sets in ℤ have no relation of length ≤ c\_1 d/log K, see the end of this section.

### Proof of the corrected Theorem 2

Let δ ∈ (0,1) and the finite set Φ ⊂ Λ be as in Fact 1 for c = κ/400. Let K\_0 = max(1, 6|Φ|, 225κ²/δ²) and C\_4 = 2C\_1 log(2/(κδ)) + 2. Let A, d, K, A″ be as in the theorem and A\_1 = A″∖Φ. As d ≥ 1, |A| ≥ K ≥ 6|Φ|, so |A\_1| ≥ |A|/3. As in Section 3 of the note, A\_1 has entropy dimension at most d\_1 = 3d, and K\_1 = |A\_1|/d\_1 ≥ K/9 ≥ 25κ²/δ². The terms on the right of (1.1) for A\_1, d\_1, K\_1 are: 𝓕\_{A\_1}(C\_1κ²/K\_1) ≤ 𝓕\_{A\_1}(9C\_1κ²/K) ≤ 𝓕\_A(9C\_1κ²/K); C\_1κ⁴d\_1/K\_1 ≤ 27C\_1κ⁴d/K; log⁺(|A\_1|/d\_1²) = 0; and C\_1 log(2/(κδ)). (𝓕 is monotone in the set, because all Fourier coefficients of e^{τRe a} are ≥ 0 and the one at 0 is ≥ 1.) Let k be the smallest integer which is at least the sum of these bounds; k ≥ 1. If A\_1 had no relation of length ≤ 2k, Theorem 1 would give N\_δ(A\_1) ≥ κ/160, but N\_δ(A\_1) ≤ κ/400. So A\_1 contains a relation of length ≤ 2k, and 2k is at most the number (1.2). The second assertion follows as in Section 3 of the note. ∎

The printed Theorem 2 follows from this with 𝓕\_A(τ) ≤ τ|A| (κ small, K large, d ≥ K).

### Typical random sets violate the condition in the corrected Theorem 2

Let A be a random set as in 4.2, with parameters K and n. *(i)* Let c\_1 = α/(24C\_2), K ≥ 4e/c\_1, s = c\_1d/log K and x = 4Kd. By the count in 4.2 (d) the expected number of relations of length ≤ s is at most C\_0n^{−α/2}(ex/s)^s. Here ex/s = 4eK(log K)/c\_1 ≤ K³, so (ex/s)^s ≤ e^{3c\_1d} ≤ n^{α/4}, and the expected number tends to 0 for n → ∞. *(ii)* Let κ² ≤ α/(144C\_1C\_2), K ≥ 18C\_1 and τ′ = 18C\_1κ²/K ≤ 1. If |A| ≥ Kd/2, the argument 9C\_1κ²d/|A| of 𝓕\_A in (1.2) is at most τ′. As τ′Kd ≤ (α/4) log n, the computation in 4.2 (b) gives 𝓕\_A(τ′) ≤ log 16 + τ′²Kd with probability at least 7/8 for large n. So (1.2) is at most C\_5κ⁴d/K for large n (depending also on C\_4), with an absolute constant C\_5. For large K this is smaller than s. So for large K and n, with probability at least 1/2, A has at least Kd/2 and at most d² elements and no relation of length at most (1.2).

## 6. Numerical tests

They are evidence only; no proof uses them. The programs are in the folder `checks/short-relations-2/`; their outputs are not published. The constants of the text (C\_1 = 31, C\_2 = 40, κ² = α/19840) make the regime of the theorems unreachable for moderate n. So the inequalities themselves were tested.

* **4.2 (b)** (`check_42b.py`). E e^{𝓕\_A(τ)} by quadrature (relative error < 10^(−14)) for n = 10², …, 10⁵, four profiles of the q\_m, Kd = 1, 3, 8 times log n, τ from 0.05 to 1: every step of the chain holds in all 192 cases. In the 85 cases in which the bound for the integral is ≤ 2, 𝓕\_A(τ) ≤ log 16 + τ²Kd held in every sample. In the other cases the frequency goes down to 0.025; so the condition τKd ≤ (α/4) log n is really used.
* **4.2 (d)** (`check_42d.py`). The correspondence of a relation with l! ordered tuples by brute force in three intervals; the exact expected number of relations by dynamic programming for n ≤ 500, five profiles: at most 0.25 times the bound of the text for every size of the support. (ex/s)^s: no violation for 10200 pairs.
* **Second derivation** (`check_second_derivation.py`). All inequalities of Section 4 hold and agree with the dynamic programming (n = 120, 250; three profiles; five values of ρ).
* **Shortest relation in random samples** (`check_minrel.py`), n = 10³, …, 10⁷: it grows with n for fixed K. Only an illustration.
* **Section 2** (`check_21.py`, `check_21_steps.py`). The identities of 2.2 and the Bonami step on three sets, exact over all signs; (2.1) by Monte Carlo for six sets, three values of θ\_1, k = 0, …, 3: no violation. The construction of Section 2 for random sets with n = 10³, 10⁴, 10⁵ and |A| ≈ K log n, K = 2, 8, 20, θ = 0.9K^{−1/2}: Re∫p dν/‖p‖ ≥ 0.32 in every sample, and the largest nontrivial coefficient of ν falls from about 0.4 for K = 2 to about 0.2 for K = 20 (0.28 for n = 10³).
* **Finding 1** (`check_content_thm2.py`, `check_dim_lower.py`). Pigeonhole bound for 18 sets of integers of different kinds (17 of them satisfy its hypothesis); the identity ∫|F\_J|² = q^h; the second moment bound of (iv) in 30 cases: no violation. For BCH columns in F\_2^(st), Bose–Chowla sets in ℤ and intervals the quotient of d(B) and j log(e|B|/j) lies between 0.88 and 1.13.

## 7. Sources

*Read (at the places quoted).* Kahane–Katznelson, arXiv:0705.4261v1 (29 May 2007), whole note. Li–Queffélec–Rodríguez-Piazza, arXiv:0912.4214v1 (21 December 2009), Sections 1 and 2. Fan–Queffélec–Queffélec, arXiv:2303.06850v1 (13 March 2023), introduction, Sections 5.3 and 6. S. Neuwirth, *Two random constructions inside lacunary sets*, Ann. Inst. Fourier 49 (1999), 1853–1867 (doi 10.5802/aif.1740), introduction and Sections 2, 4.7–4.10, 5. Only in extracted texts: Harrison–Ramsey, Colloq. Math. 69 (1996), 117–131 (doi 10.4064/cm-69-1-117-131), introduction and Theorem 1 with its proof; Graham–McGehee, Section 13.1; Bourgain, IHES/M/85/11 (February 1985), Section 6; Lupini, Zenodo (24 December 2026), introduction. In the collection: the three background notes, `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, and parts of the published audit reports on P034. Bibliographic data: Crossref.

*Not read, because not openly available to me.* Katznelson–Malliavin 1966; Katznelson 1973; the detailed paper of Kahane and Katznelson (2008); Kashin–Tzafriri 1993; Bourgain, Israel J. Math. 61 (1988).

*Search.* I looked for statements on A(Λ) = B\_0(Λ) for random sets and for Sidon sets from random selection with P\_n = O(log n) (arXiv, Crossref, a general web search, the collection itself). For the first I found nothing outside of the collection; for the second, Finding 2. A search of this kind cannot prove that something is new.

## 8. What this report does not cover

Section 3, the Remark and the Example after Theorem 2 were read once and not derived line by line (other auditor). Fact 1, the theorems of Rider, Pisier and Drury and the numbered statements of the three background notes were taken as given. I did not try to improve constants or results; the corrected Theorem 2 only keeps a term which the proof in the note throws away.

## Appendix 1: second reading of version 2

*I had no part in writing the note and no part in Theorem 2, whose proof is due to the first auditor. No human has checked this report.*

*Objects:* the note, version 2 (50100 bytes, sha256 6cc75f0b13cd3e4afd5575db88261bad4a1e38c852b6a0a303528b06d713da43); a text that was proposed for the problem sheet (sha256 12e46b5872097f714f384e15b4b1f6ff72b020b519bbb21ec20a7d709c7e0511); a list of the new passages (sha256 79f8afe2ce03d61a3fc851414a7dba0aab54f16f7950efc4327cb347ae9dc906); report 1 (sha256 173bf7c60ac36325767f97b327625a2003e616a7b0913f2dd803cc7a43f1ea24). "Line" means a line of this state of the note.

### 1. Result

**The new mathematics of version 2 is right, and there is no gap. Theorem 2 is now a real condition. Before publication the text needs small corrections (F1 to F4).** One claim must not be published as it stands in the list of the new passages: the second example after Theorem 3 answers only one half of Problem 8 of arXiv:2303.06850v1.

| Item | Verdict |
|---|---|
| 3.1 Lemma | VALID |
| Theorem 2 with its proof 3.2 | VALID |
| 3.3 (all sets of integers) | VALID |
| 3.4 (random sets violate the condition) | VALID |
| Example for ℤ after Theorem 2 | VALID |
| "What is true for every set" (all groups) | VALID WITH MINOR FIXES (the statement is right; one sentence, F4) |
| Paragraph after Theorem 1; Remark on \|A\| ≤ d² | VALID |
| (b) Is Theorem 2 a real condition? | VALID: yes. It fails for random sets, so it is not true for every set |
| (c) second example after Theorem 3: the computation | VALID |
| (c) the reading of Problem 8 | VALID WITH MINOR FIXES (F1) |
| "In plain words" | VALID WITH MINOR FIXES (F2) |
| Other changed wording and credits (second part of the list) | VALID WITH MINOR FIXES (F3, F4) |
| Sheet, sentences (1) and (2), status text, deduction of (1) | VALID |

I compared version 1 and version 2 line by line. The changed lines are only those that are in the list.

Sections 5 and 6 contain two additions of my own, with proofs: the other half of Problem 8 has a positive answer, and the condition |A| ≤ d² in Theorem 2 can be dropped. They are optional, and nobody has checked them. (Added for the publication: the first auditor of the note has checked both sections and found no gap; see the appendix of `AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-1.md`.)

### 2. Findings, with corrected texts

#### F1. Problem 8 has two halves, and the example answers only the first

*Place.* Line 61, the sentence in parentheses; list of the new passages, row "the second example after Theorem 3".

*The source* (read in the PDF of arXiv:2303.06850v1, 13 March 2023, pp. 27 and 30). Theorem 5.12: "Assume that δ\_k is decreasing and m\_N = O(log N). Then R is almost surely Sidon, hence not Hartman-distributed." Problem 8: "A simple argument shows that, in Theorem 5.12, we can replace m\_N = O(log N) by m\_{N\_j} = O(log N\_j) where (N\_j) is an increasing sequence of integers such that N\_{j+1} = O(N\_j). But we do not know if the assumption lim inf\_{N→∞} m\_N/log N < ∞ is enough."

*What is wrong.* The theorem has two assertions, "almost surely Sidon" and "not Hartman-distributed".

- For the first one the answer is no, and the example is right. But this is immediate: a Sidon set has only O(log n) elements in [1, n], so m\_N = O(log N) is also necessary, as Section 6 of the note says itself. Theorem 3 (b) is not needed for it.
- For the second one the example says nothing. Section 5.3 of the paper is about the sharpness of Bourgain's condition for Hartman distribution. So the authors probably mean this half (my reading; they do not say it).

So the claim that the example answers Problem 8 in the negative is right only for the Sidon half. The sentence in the note is not false, but the reader will understand too much.

*Seriousness.* Small for the note (nothing depends on it), but a wrong public claim about an open problem of other authors has to be avoided.

*Corrected text* (replaces the first two sentences of line 61):

> In part (a) it is not enough that $`P_n/\log n`$ is bounded for the numbers $`n`$ of some infinite sequence, not even if $`(p_n)`$ is nonincreasing; for a Sidon set has only $`O(\log n)`$ elements in $`[1,n]`$, so $`P_n=O(\log n)`$ is also necessary (Section 6). (In Problem 8 of the arXiv version of the same paper the authors write that they do not know whether $`\liminf P_n/\log n<\infty`$ is enough in their Theorem 5.12, whose conclusion is that $`\Lambda`$ is almost surely a Sidon set and hence not Hartman-distributed. For the first assertion the following example shows that it is not enough. The example says nothing about the second assertion.) *Example:* let …

If the proof in Section 5 below is accepted after a check, the last sentence in the parentheses can become: "For the second assertion it is enough, if $`P_n\to\infty`$."

#### F2. "In plain words": the condition |A| ≤ d² is missing

*Place.* Line 5, "If Λ has (S), then C can be replaced by an arbitrarily small number η > 0 as soon as |A|/d is large enough".

*What is wrong.* Theorem 2 assumes |A| ≤ d². The sentence before it (all sets, constant C) is right without this condition. For this one the note has no proof without it. (Section 6 below contains a proof, but nobody has checked it.) (Added for the publication: this finding is not carried out, because the condition can be dropped, see Section 2 of `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`.) *Seriousness.* Small.

*Corrected text:*

> If $`\Lambda`$ has (S) and $`|A|\le d^2`$, then $`C`$ can be replaced by an arbitrarily small number $`\eta>0`$ as soon as $`|A|/d`$ is large enough (depending on $`\Lambda`$ and $`\eta`$), and at least half of $`A`$ is covered by disjoint relations of this length.

#### F3. The paragraph "What comes from earlier texts of this collection, and what is new" is incomplete

*Place.* Line 232. The editor used an earlier state of my report. In the final state Finding 5 is more complete.

*What is missing.* (i) The products ∏(1 + θε\_γγ) for random sets are also in `AUDIT-TILDE-PROBLEM-B.md`, Section 7, item 3, with a short second moment computation, not only numerically. (ii) A bound for the sum over all characters of the fourth powers of the coefficients of a random density by the exponential integral of A is in `NOTE-BOUNDED-EXPONENT.md`, Section 2.5. (iii) For Lemma 3.1 "new, as far as I know" says too much, because neither auditor reports a search for it. (iv) I cannot check the sentence on the unpublished draft; the author has to confirm or delete it. *Seriousness.* Small, credit inside the collection.

*Corrected text:*

> **What comes from earlier texts of this collection, and what is new.** The earlier notes on this question in this collection and the audit reports on them were also written by AI agents. For vector spaces over $`𝔽_2`$ random sets had been considered in these reports: with normalised products $`\prod(1+\theta\varepsilon_\gamma\gamma)`$ as test measures (`AUDIT-TILDE-PROBLEM-B.md`, Section 7, item 3, with a short second moment computation for each single coefficient and for the property $`A(\Lambda)=\tilde A(\Lambda)`$; `AUDIT-TILDE-PROBLEM-A.md`, Section 5.1, numerically), and with Gibbs measures $`e^{\beta p}/Z`$ (`AUDIT-TILDE-PROBLEM-C.md`, Section 5, with a sketch of a moment computation and the remark that random sets give no counterexample; `AUDIT-TILDE-PROBLEM-B.md`, Section 7, numerically). A bound for the sum over all characters of the fourth powers of the coefficients of a random density, in terms of the exponential integral of $`A`$, is in `NOTE-BOUNDED-EXPONENT.md`, Section 2.5, for Gibbs measures. [Only if the author confirms it: For the products over $`𝔽_2`$ another AI agent had used a bound for the sum of the fourth moments in a draft that is not published.] New here, as far as I know, are the following points: the restriction to words with more than $`k`$ letters, which gives the factor $`e^{-4k}`$ in (2.1); the use of Steinhaus variables, which makes the estimate independent of the group; Theorem 1; Theorem 2, which is due to the first auditor of this note; part (b) of Theorem 3 in the range $`P_n=O((\log n)^2)`$. Lemma 3.1 is also due to the first auditor; it is elementary, and no search for it was made. The statement on all sets after Theorem 2 is a form of the pigeonhole principle, and nothing new is claimed for it.

#### F4. Small points

1. *Line 45*, "For sets of integers the proof is short, and it is given in 3.3." The statement before it is about every d ≥ d(A). In 3.3 the number log n, with A ⊂ [−n, n], stands in place of d, and d(A) can be much smaller. *Corrected:* "For sets of integers $`A\subset[-n,n]`$, with $`\log n`$ in place of $`d`$, the proof is short, and it is given in 3.3."
2. *Line 127*, "1 ≤ l ≤ N": add that l is an integer.
3. *Line 227*, Harrison and Ramsey, "(1995)": the publisher's page, Crossref and EuDML give 1996 for vol. 69, no. 1; one bibliography that I saw has 1995. I would write 1996.
4. *Line 59*, "This example is in the paper": the sequence there is δ\_n = log x\_{j+1}/x\_{j+1} for x\_j < n ≤ x\_{j+1}, x\_j = 2^(2^j), without the maximum with 1/n. *Corrected:* "Essentially this example is in the paper …".
5. *Optional, end of 3.4*, to make the point explicit: "The union of a sequence of such sets with $`|A|/d\to\infty`$ violates the conclusion of Theorem 2 for this $`\eta`$, whatever $`K`$ is."
6. The report that is published as `AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-2.md` should be the final state eead853fc791d88163f410d75e0bbfdb1b01278922f7137686d2a038c28d4660. The references of the note to its Section 5 are right for this state.

### 3. The new passages, line by line

#### 3.1 Lemma. VALID

- *Blocks.* Sizes ⌊N/l⌋ or ⌈N/l⌉ lie in [N/(2l), 2N/l] for integers 1 ≤ l ≤ N.
- *Identity.* If two different families (a\_j), (a′\_j), j ∈ J, have the same sum, then Σ(a\_j − a′\_j) over the j with a\_j ≠ a′\_j is 0. The A\_j are disjoint, so the coefficients are ±1, equally often, and the length is at most 2|J| ≤ 2l. Since 0 ∉ A, m\_a a = ±a ≠ 0, also for elements of order two. So this is a balanced relation, which is excluded. The ∏|A\_j| characters are different, and the integral is ∏|A\_j|^(−1).
- *Level sets.* The j with |q\_j| < s/2 give at most sN/2; each other j gives at most 2N/l; so there are at least sl/4 others. m = ⌈sl/4⌉ satisfies 1 ≤ m ≤ l. The constants: (4e/s)(4/s²)(2l/N) = 32el/(s³N). 3 log(1/s) ≤ λ/2 for s ≥ e^(−λ/6), and m ≥ sl/4 gives e^(−slλ/8).
- *Exponential integral.* 2τN ≤ lλ/8 gives |{S ≥ sN}| ≤ e^(−2τNs) for s ≥ s\_1. So the integral is at most e^(τNs\_1) + 1 ≤ 2e^(τNs\_1).

#### Theorem 2 and its proof 3.2. VALID

- *Order of the constants.* κ depends only on η (C\_1 is absolute). Then δ and Φ come from Fact 1 with c = κ/400. Then K is chosen. Then A, d, A″ are given, and L and k are defined by them. Nothing is circular, and K depends only on Λ and η. The four conditions can be satisfied because K/log K → ∞.
- *Reduction to A\_1.* N ≥ |A|/2 − |A|/6 = |A|/3. Entropy dimension at most d\_1 = 3d. K\_1 ≥ |A|/(9d) ≥ K/9 ≥ 25κ²/δ². A relation in A\_1 is, extended by 0, a relation in A″.
- *k.* d ≥ K ≥ 1000 and L ≤ log d give d/L ≥ K/log K. The last condition on K gives ηd/(2L) ≥ 20(log 2 + C\_1 log(2/(κδ))) > 1. So k ≥ 1 and k ≥ ηd/(4L) ≥ ηK/(4 log K).
- *First term of (1.1).* τN = 3C\_1κ²d = ηd/128. N/(32ek) ≥ Le^L/(48e) ≥ e^(L/2), because Le^(L/2) ≥ 218 > 130.5 > 48e for L ≥ log 1000. So λ ≥ L/2, k ≤ N, and kλ/16 ≥ ηd/128 = τN. Lemma 3.1 with l = k applies, because A\_1 has no relation of length ≤ 2k at all. λe^(−λ/6) ≤ 6/e and 6/(16e) = 0.138 < 1/7.
- *Second term.* C\_1κ⁴d\_1/K\_1 = 9C\_1κ⁴d²/N ≤ 27C\_1κ⁴de^(−L), and C\_1κ⁴ = η²/(384²C\_1). So it is at most (108/384²)Le^(−L)k, which is much less than k/100.
- *Third term.* 0, since |A\_1| ≤ d² ≤ d\_1².
- *Fourth term with the log 2 of the first one.* At most ηK/(40 log K) ≤ k/10.
- *Sum.* At most 0.253k < k. Theorem 1 gives N\_δ(A\_1) ≥ κ/160, Fact 1 gives N\_δ(A\_1) ≤ κ/400, because A\_1 ⊂ Λ∖Φ. Contradiction.
- *From every half to a covering of half of A.* A maximal family exists, because A is finite and supports are not empty by definition. If |U| < |A|/2, then A∖U has more than |A|/2 elements and contains a relation, whose support is not empty and disjoint from U.
- *Elements of order two.* A coefficient ±2 at an element of order two does not belong to the support (m\_a a = 0). The definition of a relation asks for m\_a a ≠ 0 for at least one a. All steps respect this.

#### 3.3. VALID

log 8 = 2.079 > 2 gives M ≤ 2n/log n ≤ n. l ≤ 5 log n/log M ≤ (log n)/2. |A″|/l ≥ (M log M)/10 ≥ M. The number of l-element subsets is at least (|A″|/l)^l ≥ M^l ≥ n⁴, and 2ln + 1 ≤ n log n + 1 < n⁴. Two different l-element subsets with the same sum give a balanced relation of length ≤ 2l ≤ 10 log n/log M.

#### 3.4. VALID

s = ηd/log(K/2) ≤ x = 4Kd, so the estimate of 4.2 (d) applies with s in place of 2k. 4eK log(K/2)/η ≤ (K/2)² if and only if K ≥ 16e log(K/2)/η, which is true for large K. Hence (ex/s)^s ≤ e^(2ηd), and 2ηd ≤ (α/8) log(n+1) ≤ (α/4) log n. Since |A|/d ≥ K/2, ηd/log(|A|/d) ≤ s. The remark in parentheses (another proof of Theorem 3 (b)) is right: for blocks I\_i as in 4.3 and K\_i → ∞ the events "Λ ∩ I\_i contains such a set A" are independent and have probability at least 1/2 for suitable n\_i.

#### Example for ℤ after Theorem 2. VALID

K may be enlarged, so K ≥ 4C\_2 is allowed. ⌊d²⌋ ≥ Kd and ⌊d²⌋ ≥ η^(−1) log n for large n. M ≥ KC\_2 ≥ 4C\_2², |A|/d ≥ M/(2C\_2) ≥ M^(1/2), and (η/(4C\_2)) · 2C\_2 log n/(½ log M) = η log n/log M. By 3.4 the length 10 log n/log M for all sets cannot be improved in order.

#### "What is true for every set", all groups. The statement is VALID

I read the first auditor's Proposition B and Corollary C and found no error. A half A″ has entropy dimension at most 2d; so for |A| ≥ 4e^80 d there is a relation of length at most 48004 d/log(|A|/(4d)). It also follows from the consequence of my Proposition R with η := C′/log(|A|/d). Neither proof uses |A| ≤ d². The two proofs are independent: I saw report 1 only after my own report was finished.

#### Paragraph after Theorem 1, and the Remark on |A| ≤ d². VALID

With the bound C\_1κ²d for the first term, k ≥ C\_1κ²d. Every A with |A|/d ≥ e^(C/κ²) has a relation of length at most C\_1κ²d, by Corollary C. In the Remark, K d(A) ≤ K² d(A) ≤ |A|, and K|A|^(1/2) ≤ |A|, because |A| ≥ K².

### 4. Questions (b), (c), (d)

#### (b) Theorem 2 is a real condition

*It fails for random sets.* For η = α/(16C\_2) and every large K there are, by 3.4, sets A of integers with |A|/d ≥ K/2, |A| ≤ d² and no relation of length ≤ ηd/log(|A|/d). Take such sets A\_i in disjoint intervals with |A\_i|/d\_i → ∞. Their union Λ violates the conclusion of Theorem 2 for this η and for every K. Moreover, the random sets of Theorem 3 (b) violate it almost surely.

*So it is not true for every set.* With an absolute constant C in place of η it is true for every set. The content is exactly the arbitrarily small factor. This agrees with my own count (Section 5 of my report: typical random sets have no relation of length ≤ c\_1d/log K, c\_1 = α/(24C\_2)).

The condition is necessary. The note does not say that it is sufficient, and neither do I.

#### (c) The second example after Theorem 3

*Computation: right.* N\_1 = 4, N\_2 = 2^16, N\_3 = 2^512. p\_n ≤ p\_1 = 0.347 and (p\_n) is nonincreasing. P\_{N\_j} ≥ (1 − N\_{j−1}/N\_j) j log N\_j ≥ ½ j log N\_j. (j+1)² − 1 = j² + 2j gives N\_{j+1}^(1/2) = N\_j^(4^j). Since log N\_i grows at least by the factor 8, Σ\_{i≤j} i log N\_i ≤ 2j log N\_j. For n = N\_{j+1}^(1/2) the last block gives at most n(j+1) · 2 log n/n² = 2(j+1)(log n)/n. So P\_n/log n ≤ 2j4^(−j) + 2(j+1)/n → 0. Exact values: P\_{N\_j}/log N\_j = 1, 2.12, 3.07 for j = 1, 2, 3, and P\_n/log n = 0.27, 0.13, 0.048 at n = N\_{j+1}^(1/2).

*Problem 8:* see F1. "For the numbers n of some infinite sequence" is the same as lim inf P\_n/log n < ∞.

#### (d) Credits (second part of the list)

Right as they stand: the text after Theorem 2 on who proved it and on version 1; "Both auditors found …"; the sentence on the form of the condition with 𝓕\_A (in my Section 5 the length is 2𝓕\_A(9C\_1κ²/K) + 54C\_1κ⁴d/K + C); the credits after Theorem 3; the sentence before Section 2; 2.1 (R depends only on the products ε\_aω\_a); 4.4; the changes in Section 5; in Section 6 the first item (with F4, no. 3) and "Property (S)". I checked the bibliographic data of the paper of Fan, Queffélec and Queffélec (2025, 181–217) and of Kahane and Katznelson (2007 and 2008) with Crossref.

To be changed: F2 ("In plain words"), F3 (the last paragraph of Section 6), F4.

#### (d) The sheet, sentence by sentence. VALID

*(1), first half.* Deduction: let η ≤ 1 (for η > 1 use η = 1), K′ = K(Λ, η/(4C\_2)) from Theorem 2, K ≥ 4C\_2K′, d = C\_2 log(n+1) ≤ 2C\_2 log n. Then K′d ≤ 2C\_2K′ log n ≤ |A|, |A| ≤ (log n)² ≤ d², and M = |A|/log n ≥ K ≥ 4000C\_2 ≥ 4C\_2² for C\_2 = 40. (For a general C\_2 write K ≥ 4C\_2 max(K′, C\_2).) d(A) ≤ d by (4.1). The rest is the Example. Right.

*(1), "with 10 in place of η this is true for all sets of integers".* This is 3.3 with K = e^10. n ≥ 8 is automatic, because K log n ≤ (log n)² gives log n ≥ K. Right.

*(1), optional.* The condition |A| ≤ (log n)² can be dropped. By Corollary 3 (b) of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` a set Λ ⊂ ℤ with (S) has at most C′(log n)² elements in [−n, n], n ≥ 2, with C′ = C′(Λ) ≥ 1. Let B = max(2C\_2, C′^(1/2)) and d = B log n. Then d(A) ≤ d and |A| ≤ d². Theorem 2 with η/(2B) in place of η, and K ≥ max(B², B·K(Λ, η/(2B))), gives |A|/d = M/B ≥ M^(1/2) and the length (η/(2B)) · B log n/(½ log M) = η log n/log M. The part on all sets of integers (3.3) needs no upper bound either; n ≥ 8 follows then from K log n ≤ |A| ≤ 2n. (This remark is mine, and nobody has checked it. The sheet is right without it.) (Added for the publication: the sheet is now without this condition; the deduction that is used is Remark 2 in Section 2 of `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`.)

*(2).* This is Theorem 3 for nonincreasing p\_n, and the credit is right.

*Status text.* Right: by Theorem 3 such a set is almost surely a Sidon set or almost surely without (S), so it is not a counterexample.

### 5. Optional: the second half of Problem 8 has a positive answer

*My own proof, written today. Nobody has checked it. It is not part of the verdict.* (Added for the publication: the first auditor of the note has checked it and found no gap; see the appendix of `AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-1.md`, Section 2. A more general version by the first auditor is in `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`, Section 1.)

Λ ⊂ {1, 2, …} infinite is Hartman-distributed if D\_n(t) = |Λ∩[1,n]|^(−1) Σ\_{m∈Λ, m≤n} e(mt) → 0 for every t ∉ ℤ, where e(u) = e^(2πiu).

**Statement.** *Let (p\_n) be nonincreasing, P\_n → ∞ and lim inf P\_n/log n < ∞. Then almost surely Λ is not Hartman-distributed.*

With Bourgain's theorem (quoted in Section 6 of the note): for nonincreasing p\_n with P\_n → ∞, Λ is almost surely Hartman-distributed if and only if P\_n/log n → ∞. (If P\_n is bounded, Λ is almost surely finite.)

*Proof.* *(i) Blocks.* Let C\_0 ≥ 1 and let G be an infinite set with P\_n ≤ C\_0 log n for n ∈ G. For n ∈ G with P\_n > 0 let n′ be the smallest number with P\_{n′} ≥ 2P\_n, and I(n) = {n+1, …, n′}. Then P\_n ≤ Σ\_{I(n)} p\_m ≤ P\_n + 1. For m > n we have p\_m ≤ p\_n ≤ P\_n/n ≤ C\_0(log n)/n. Choose n\_1 < n\_2 < … in G with n\_{j+1} > n\_j′, n\_j ≥ 2^(j+1), P\_{n\_j} ≥ 2^j and Σ\_{i\<j}(P\_{n\_i} + 1) ≤ log n\_j. Let V\_J = ∪\_{j≥J} I(n\_j) and U = Λ ∩ V\_1.

*(ii) U is almost surely a Sidon set.* This is the count of 4.4. Let r ≥ 4(C\_0 + 2) be an integer, colour the integers uniformly at random with r colours, independently of each other and of Λ, and let U\_c be the part of U with the colour c. Let E\_J be the event that U\_c ∩ V\_J is not quasi-independent. Consider a relation Σσ\_im\_i = 0 with m\_1 < … < m\_l in V\_J and σ\_i = ±1. Then l ≥ 3. We may assume σ\_l = 1; then m\_l is determined by the other elements and signs, and p\_{m\_l} ≤ p\_k with k = m\_{l−1}. For k ∈ I(n\_j) the sum of the p\_m with m ∈ V\_J, m < k is at most Q\_j = log n\_j + C\_0 log n\_j + 1 ≤ (C\_0 + 2) log n\_j. So

P(E\_J) ≤ Σ\_{j≥J} Σ\_{k∈I(n\_j)} (p\_k/r)² Σ\_{l≥3} 2^(l−1)(Q\_j/r)^(l−2)/(l−2)! ≤ (2/r²) Σ\_{j≥J} e^(2Q\_j/r) Σ\_{k∈I(n\_j)} p\_k² ≤ (2/r²) Σ\_{j≥J} n\_j^(1/2) · C\_0(log n\_j)/n\_j · (C\_0 log n\_j + 1),

and this tends to 0 for J → ∞. The events E\_J decrease. So almost surely each U\_c is the union of a finite set and a quasi-independent set, and U is a Sidon set (as at the end of 4.4).

*(iii) Sizes.* Let X\_j = |Λ ∩ I(n\_j)| and Y\_j = |Λ ∩ [1, n\_j]|. By Chebyshev's inequality, P\_{n\_j} ≥ 2^j and the Borel–Cantelli lemma, almost surely X\_j ≥ ½P\_{n\_j} and Y\_j ≤ 2P\_{n\_j} for all large j. So Y\_j ≤ 4X\_j.

*(iv) Conclusion.* Suppose that (ii) and (iii) hold and that Λ is Hartman-distributed. Let f\_j(t) = X\_j^(−1) Σ\_{m∈Λ∩I(n\_j)} e(mt). For t ∉ ℤ we have f\_j(t) = (1 + Y\_j/X\_j)D\_{n\_j′}(t) − (Y\_j/X\_j)D\_{n\_j}(t) → 0, and f\_j(0) = 1 for all j. So g\_j = f\_j − f\_{j+1} tends to 0 at every point, and |g\_j| ≤ 2. By dominated convergence ∫g\_j dμ → 0 for every measure μ, that is, g\_j → 0 weakly in the space C\_U of the continuous functions with spectrum in U. As U is a Sidon set, g ↦ ĝ is an isomorphism of C\_U onto ℓ¹(U). In ℓ¹ weakly convergent sequences converge in norm (Schur); so ‖ĝ\_j‖\_1 → 0. But ‖ĝ\_j‖\_1 = 2, because Λ ∩ I(n\_j) and Λ ∩ I(n\_{j+1}) are disjoint. This is a contradiction. ∎

For the second example after Theorem 3 this gives: almost surely Λ is not a Sidon set, does not have (S) and is not Hartman-distributed.

*Search.* I found no later text on Problem 8 (arXiv, OpenAlex, a web search, 31 December 2026). OpenAlex lists five works that cite the paper; I searched three of them for the relevant words and found nothing on this question. The published version of the paper (2025) is not openly available to me; its list of problems may be different.

### 6. Optional: Theorem 2 without the condition |A| ≤ d²

*My own proof, written today. Nobody has checked it. It is not part of the verdict.* (Added for the publication: the first auditor of the note has checked it and found no gap; see the appendix of `AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-1.md`, Section 3. The step from q(A) to d(A) is known; it is due to L. Rodríguez-Piazza. A shorter version by the first auditor is in `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`, Section 2.) It uses Theorem 2 of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, which I take as given: if Λ has (S), then |A| ≤ C(Λ)q(A)² for all finite A ⊂ Λ∖{0}, where q(A) is the largest number of elements of a quasi-independent subset of A.

**Statement.** *If Λ has (S), there is C\_6 = C\_6(Λ) ≥ 1 with |A| ≤ C\_6 d(A)² for all finite nonempty A ⊂ Λ∖{0}. So Theorem 2 is true, with another K(Λ, η), without the condition |A| ≤ d².*

*Proof of the first sentence.* Let N = |A|, C = C(Λ) ≥ 1 and s = ⌈(N/(2C))^(1/2)⌉. As long as at least N/2 elements of A are left, the rest contains a quasi-independent set with s elements. So there are disjoint quasi-independent sets B\_1, …, B\_t ⊂ A with s elements each, whose union A\_0 has M = ts > N/2 elements, and t ≤ N/s. Let ε = 1/576. For a quasi-independent set B with s elements ∫exp(εΣ\_B Re b) ≤ (cosh ε)^s ≤ e^(ε²s/2), because e^(εu) ≤ cosh ε + u sinh ε for |u| ≤ 1 and all products of different Re b have integral 0. So |{Σ\_B Re b ≥ εs}| ≤ e^(−ε²s/2). If Σ\_{A\_0} Re a ≥ εM, this happens for one of the B\_i. Let L = ε²s/4, and let N be so large (depending on C) that log t ≤ L and L ≥ 800. Then the measure of {Σ\_{A\_0} Re a ≥ εM} is at most te^(−2L) ≤ e^(−L). With τ = L/M ≤ 1/144 it follows that ∫exp(τΣ\_{A\_0} Re a) ≤ e^(εL) + 1 ≤ 2e^(εL), that is, 𝓕\_{A\_0}(τ) ≤ εL + log 2. Steps (iii) and (iv) of the proof of Proposition R in my report (Section 5 there) use only this and give d(A\_0) ≥ L/72. Hence d(A) = ⟦A⟧²/N ≥ ⟦A\_0⟧²/N ≥ ½d(A\_0) ≥ ε²s/576 ≥ (ε²/576)(N/(2C))^(1/2). For small N use d(A) ≥ 1. ∎

*Proof of the second sentence.* Let η′ = η/(2C\_6^(1/2)) and let K be the larger one of K(Λ, η) and K(Λ, η′)². Let d ≥ d(A), |A| ≥ Kd and |A| > d². Put d′ = |A|^(1/2). Then d(A) ≤ d < d′, |A| = d′², and K(Λ, η′)d′ ≤ |A|. By Theorem 2 every half of A contains a relation of length at most η′d′/log(|A|/d′) = 2η′|A|^(1/2)/log|A| ≤ 2η′C\_6^(1/2)d/log(|A|/d) = ηd/log(|A|/d). ∎

If this is right, the sentence in "In plain words" is true as it stands. As long as such a proof is not in the note, F2 should be corrected.

### 7. Tests

They are evidence only. The programs are in the folder `checks/short-relations-2/`; their outputs are not published.

- `check_v2_constants.py`: the inequalities of 3.1 (20000 random cases for each of three steps), the whole chain of 3.2 for 4000 random parameter sets (K from the four conditions, |A| between Kd and d²), 3.3 (20000 cases), 3.4, the Example for ℤ (20000 cases), the second example after Theorem 3 (exact for j ≤ 3). No violation. In 3.2 the right side of (1.1) was at most 0.09k.
- `check_lemma31.py`: Lemma 3.1 for columns of BCH codes in 𝔽\_2^n (n ≤ 21) and for Sidon sets of integers in the sense of Erdős and Turán (up to 498 elements): the identity for the blocks, the level sets, 𝓕\_A. No violation. For these small sets the bounds are far from sharp. For an interval, which has short balanced relations, the identity fails, as it should.
- `check_problem8.py`: the relation count of Section 5 (ii) against the exact expected number (dynamic programming, four blocks). No violation.
- `check_no_d2_condition.py`: the level sets of Section 6 for complete graphs on up to 18 independent letters, which are disjoint unions of perfect matchings. No violation.

### 8. Sources and limits

*Read for this report:* the note, version 2, completely; report 1, Sections 2 and 3 and the parts quoted here; arXiv:2303.06850v1, Definition 3.1, Sections 4.1, 5.3 and 6; `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, Theorem 2, Corollary 3 and Section 6; `AUDIT-TILDE-PROBLEM-A.md`, 5.1, `-B.md`, Section 7, `-C.md`, Section 5; `NOTE-BOUNDED-EXPONENT.md`, 2.5. Bibliographic data: Crossref, EuDML, the publisher's page.

*Not covered:* Fact 1 and the theorems of Rider, Pisier, Drury and Bourgain were taken as given. Theorem 1 and Theorem 3 and their proofs are unchanged (up to the sentence in 2.1 and the reference in 4.4); for them my first report holds. I made no search for Lemma 3.1 or Theorem 2 in the literature. Not openly available to me: the published version (2025) of the paper of Fan, Queffélec and Queffélec, and the two papers of Kahane and Katznelson in J. Anal. Math. 105 (2008).

## Appendix 2: check of the two texts in the second file and of the changes in the note

*By the second auditor, 31 December 2026. No human has checked it. Object: the check of the first auditor (appendix of `AUDIT-SHORT-RELATIONS-AND-RANDOM-SETS-1.md`), sha256 330c227ae48a4030d222852d935110d7e07cdaf1f43e57e126e56e2b11c97ce2, Section 2.5 (Theorem 4), Section 3.5, Section 4 (items 1 to 6). I derived every step again. Small programs (constants, exact counts of relations for p\_n that are not monotone, moment bounds) found no violation; this is evidence only.* (Added for the publication: the texts of 2.5 and 3.5 are now in Sections 1 and 2 of `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md`; the changes that are proposed in Sections 1 and 2 below are carried out there. The programs `check_constants.py` and `check_relations.py` are in the folder `checks/short-relations-2/`; their outputs are not published.)

### Result

| Item | Verdict |
|---|---|
| (1) Theorem 4 with its proof | **VALID WITH MINOR FIXES** (wording in (iii) and (iv)) |
| (2) Lemma, Corollary (a), (b) | **VALID** |
| (2) "What is known" | **VALID WITH MINOR FIXES** (one sentence) |
| (3) Items 1, 3, 5, and the sheet sentence in item 6 | **VALID** |
| (3) Items 2 and 4, and the deduction in item 6 | **VALID WITH MINOR FIXES** (wording; which statement is cited) |

There is no gap.

### 1. Theorem 4

- *(i)* Right in both cases (log n ≤ n^(1/2)). Only p\_n ≤ 1 is used, so p\_n = 1 is allowed.
- *(ii)* l = 1 would give m\_1 = 0, and l = 2 would give m\_1 = m\_2; so l ≥ 3. There are 2^(l−1) choices of signs. The sum over l is 2(e^(2Q\_j/r) − 1) ≤ 2n\_j^(β/2), and Σ\_{I(n\_j)} p\_k ≤ C log n\_j + 1. This is the printed bound; its terms are O(2^(−jβ/4)). Monotonicity is not needed, because every element of the block is larger than n\_j ∈ 𝒩. The length of the blocks does not matter.
- *(iii)* The mean of X\_j is at least P\_{n\_j} ≥ 2^j, and a variance is at most the mean. This gives 4·2^(−j) and 2^(−j).
- *(iv)* Z is countable, hence a Borel set, and |f\_j| ≤ 1. So the part of the integral outside Z tends to 0, and the part on Z is the absolutely convergent sum. Z = {0} is allowed. If b(ε) = b(ε′) were possible only for equivalent ε, ε′, then {±1}^ℕ would be a countable union of countable sets. So the contradiction is right.

*Fix.* For finitely many j, X\_j or Y\_j can be 0; then f\_j or D\_{n\_j} is not defined. The reason for Y\_j > 0 is missing. Replace the last sentence of (iii) by

> So almost surely $`X_j\ge\frac12P_{n_j}>0`$ and $`Y_j\le2P_{n_j}\le4X_j`$ for all large $`j`$, and then also $`Y_{j+1}\ge X_j>0`$, because $`I(n_j)\subset[1,n_{j+1}]`$.

and in (iv) replace "Let $`f_j=\dots`$" by "For all large $`j`$ (so that $`X_j,Y_j>0`$) let $`f_j=\dots`$".

### 2. Section 3.5

**Lemma.** For s ≤ 144000 it is trivial, since d(A) ≥ 1. At the start all of A is left, so t ≥ 1.

- *(a)* The integral of ∏\_S Re b is 2^(−|S|) times the number of signs with Σ±b = 0, that is, 0. This includes elements of order two (Re b = b, b ≠ 0). Convexity gives (τt)²s/2.
- *(b)* β²M = s/288 ≥ 500, and 𝓕 ≤ β²M/2304.
- *(c)* For a of order two, Re(ω\_a a(x)) = a(x) Re ω\_a, and all formulas stay true. 1/4608 + 1/2304 = 1/1536. β²M/12 ≥ β⁴M/32 + log 2. McDiarmid's inequality with M differences ≤ 2 and distance βM/12 gives exp(−β²M/288). The contradiction needs β²M > log 4/(1/288 − 1/1536) = 491.4; so 500 is enough, with little room.
- *(d)* ½·s/41472 = s/82944 ≥ s/144000.

**Corollary.** *(a)* "Quasi-independent" means the same in the quoted theorem and in the note. s ≥ 1, and C\_6 = 2·144000²C is right. *(b)* η′ ≤ 1, d(A) ≤ d < d′, |A| = d′², K(Λ,η′)d′ ≤ |A|. By (a) |A|^(1/2) ≤ C\_6^(1/2) d, and log|A| ≥ log(|A|/d) > 0, since d ≥ 1. So both assertions of Theorem 2 follow. (The quoted theorem on all groups and Theorem 2 are taken as given.)

**"What is known".** I read both cited places, and they are quoted correctly. But "part (a) says that a set with (S) is a 4/3-Rider set" is not exact: (a) is about sums with coefficients 1, the definition of a Rider set is about all polynomials, and the theorem of Rodríguez-Piazza is needed in between. Replace the text before the semicolon by

> *What is known.* Let $`\Lambda\subsetℤ\setminus\{0\}`$. By a theorem of L. Rodríguez-Piazza (quoted in Li, Queffélec and Rodríguez-Piazza, arXiv:0912.4214v1, Proposition 1.6 (a)) $`\Lambda`$ is a $`\frac43`$-Rider set if and only if there is $`\delta>0`$ with $`q(A)\ge\delta|A|^{1/2}`$ for all finite $`A\subset\Lambda`$. So, by Theorem 2 of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, every $`\Lambda\subsetℤ\setminus\{0\}`$ with (S) is a $`\frac43`$-Rider set. For sets of integers part (a) is the case of the polynomials $`\sum_{a\in A}a`$ (up to the constant), and the passage from $`q`$ to $`d`$ is due to Rodríguez-Piazza;

### 3. The proposed changes

(Added for the publication: they are carried out, with references to `NOTE-SHORT-RELATIONS-AND-RANDOM-SETS-2.md` in place of 3.5. The proof in item 3 and the deduction in item 6 are Remarks 1 and 2 in Section 2 of that file.)

**Item 1.** Right, if 3.5 is added.

**Item 2.** Right, but only for sets with (S). Text:

> *Remark.* The condition $`|A|\le d^2`$ can be dropped, with another number $`K(\Lambda,\eta)`$; see 3.5. There it is also shown that for a set $`\Lambda`$ with (S) every finite nonempty $`A\subset\Lambda\setminus\{0\}`$ satisfies $`|A|\le C_6d(A)^2`$ with a number $`C_6=C_6(\Lambda)`$.

**Item 3.** Right. Neither of the two proofs uses |A| ≤ d². I also derived the statement again from 3.1 and step (c) of 3.5. Let N = |A|, 1 ≤ l ≤ N, λ = log(N/(32el)) ≥ 40, β² = lλ/(8N), and let A have no balanced relation of length ≤ 2l. By 3.1, 𝓕\_A(β²/2) ≤ log 2 + (lλ/16)e^(−λ/6). If lλ ≥ 6400, step (c) gives d(A) ≥ β²N/144 = lλ/1152 (here β²N ≥ 800, and 800(1/288 − 1/1500) > log 8); otherwise use d(A) ≥ 1. So d(A) ≥ lλ/6400. Now let d ≥ d(A) and L = log(N/d) ≥ 80. For l = 1 there is never such a relation; so d ≥ L/12800. For l = ⌈12801d/L⌉ ≤ 25601d/L we have λ ≥ L/2 and lλ/6400 > d. So A contains a balanced relation of length at most 51202d/L. For a half of A put 2d in place of d. No upper bound for |A| is needed, not even if |A| is exponentially large in d, because d ≥ L/12800. Text:

> There is an absolute constant $`C`$ such that the conclusion of Theorem 2 holds with $`C`$ in place of $`\eta`$ for every finite set $`A\subset\Gamma\setminus\{0\}`$ with entropy dimension at most $`d`$ and $`|A|\ge Cd`$, with or without (S).

**Item 4.** The words can be deleted. But then the Example applies Theorem 2 to sets that may have more than d² elements, and the printed Theorem 2 does not allow this. So also replace "use Theorem 2 with $`\eta/(4C_2)`$" by "use the Corollary in 3.5 with $`\eta/(4C_2)`$", and write

> For suitable large $`n`$ the set $`A=\Lambda\cap[-n,n]`$ has at least $`Kd`$ and at least $`\eta^{-1}\log n`$ elements.

The rest of the computation does not change.

**Item 5.** Right. For clarity: "if $`K\ge K(\Lambda,\eta)`$ (the number from 3.5)".

**Item 6.** The sheet sentence is right for all n ≥ 2. Indeed n + 1 ≤ n² gives d ≤ 2C\_2 log n, so |A| ≥ K log n ≥ K(Λ, η/(4C\_2))d. M = |A|/log n ≥ 4C\_2² gives |A|/d ≥ M/(2C\_2) ≥ M^(1/2). So the length is at most (η/(4C\_2)) · 2C\_2 log n/(½ log M) = η log n/log M. For the last half sentence: 2n ≥ e^10 log n is false for 2 ≤ n ≤ 7, so n ≥ 8, and 3.3 applies; it needs no upper bound for |A|. Three additions to the deduction that was proposed together with the sentence for the problem sheet:

> Sentence (1) is part (b) of the Corollary in 3.5 (Theorem 2 without the condition |A| ≤ d²) for sets of integers.
>
> Here η ≤ 1; for η > 1 use the K of η = 1. K(Λ, ·) is the number from the Corollary in 3.5, not the one from Theorem 2.
>
> Through 3.5 this sentence depends on Theorem 2 of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`.

*Credit, if the texts are added to the note:* the first version of Theorem 4 (nonincreasing p\_n, one t) and the Corollary were found by the second auditor; the extension of Theorem 4 and the proof of the Lemma are due to the first auditor. The first lines of Section 3 and the last paragraph of Section 6 of the note must then say so, and the remark on "almost surely" at the end of 4.5 must also name Theorem 4. (Added for the publication: the texts are in a file of their own, and its first paragraph says this.)

*Not checked:* whether these statements are known (no search was asked for).
