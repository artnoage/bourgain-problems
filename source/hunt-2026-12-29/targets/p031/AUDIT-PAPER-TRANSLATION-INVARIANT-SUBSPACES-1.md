*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper or the texts from which it is composed; the same agent had audited Sections 2 to 6 of the second text before (`AUDIT-INTEGER-VALUED-TRANSFORMS-1.md`), but not the third text, which contains the results of the paper. No human has checked the paper or this report. The object is the paper `papers/p031-translation-invariant-complemented-subspaces.tex` in the version before the corrections (27 pages, sha256 of the .tex `c541aa0a282e177a07d62acb67e69e9906d39699b63cbb3a43938cb65f18a36c`); line numbers refer to that version. The part of this auditor: the abstract, 1.1, Sections 2, 3, 4 and 6, and in Section 10 the paragraphs on the P_λ problem, on idempotents and on cancellation, with the bibliography; the rest as a reader. The verdict is VALID WITH MINOR FIXES; no error and no gap was found. Findings 1 to 9 are carried out, finding 2 with another sentence on the fourth text. In the preprint of the survey of S. V. Kislyakov (finding 6) Theorem 2 is in Section 2, not in Section 1, and the paper cites it there. Finding 10 (another arrangement of the proof of Proposition 3.2) is optional and not used, and the wording in finding 11 is kept. The published version says "third text" where the audited version and this report say "first text", and "second text" in place of "earlier text". Section 5 contains second derivations of Lemma 2.2, of the case of large indices in Proposition 3.2, and of Lemmas 6.3 and 6.4. The programs are in `checks/paper-translation-invariant-1/`. sha256 of the original report: `b4ed513ee41a3289afaaad0d4031851f3401a4925fa71e67373c2efe50559c23`.*

# Audit 1 of "Translation invariant complemented subspaces of C(G) and complemented spaces of monomials in the ball algebra"

*Report of an AI agent, 31 December 2026. No human has checked it.*

**Object.** `p031-translation-invariant-complemented-subspaces.tex`, 858 lines, sha256 `c541aa0a282e177a07d62acb67e69e9906d39699b63cbb3a43938cb65f18a36c`, and the PDF, 27 pages, sha256 `ee2976636396616b9514404ef9d0e4bd316cbf4f0481b016ee74c31fa7bbb574`. Line numbers are those of the .tex.

**My part.** Abstract, 1.1, Sections 2, 3, 4 and 6 line by line; in Section 10 the paragraphs on the P\_λ problem, on idempotents and on cancellation, with the bibliography. I read the rest as a reader, but also line by line.

**Disclosure.** I had no part in writing the paper. Before, I audited Sections 2 to 6 of the earlier text on integer-valued transforms. The proof of Theorem 6.1 is an adaptation of a part of it, so I knew this method before. I opened the public note on Theorem 1.1 and its audits only after I had formed my opinion on all sections.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.** The mathematics is valid. I found no error and no gap, neither in my part nor in the rest. No constant is used before it is chosen. The fixes are editorial: a paragraph that is still open, two sentences on provenance that are not exact, and missing credits. None of them touches a theorem.

| Statement | Verdict | On what the constants depend |
|---|---|---|
| Theorem 1.1 | VALID, given [GS, Theorem 1.2] | λ(M) only on M. With s ≤ L(M) = exp exp(CM⁴) it is 4^s·max\_{l\<s} λ\_l for complex C(G), a function of s for real C(G), and M·λ(M) for L¹(G) |
| Theorem 1.2 | VALID (reader) | s, z, λ only on M, not effective; C in the converse is absolute, s, z ≥ 1 |
| Corollary 1.3 | VALID (reader) | the λ of Theorem 1.2 |
| Remark 1.4 | VALID (reader) | |
| Lemma 2.1 | VALID | (a) (1+‖p₁‖)(1+‖p₂‖); (b) cr and crλ; (c) 1/𝔮 |
| Lemma 2.2 | VALID | δ(λ) = 1/(6λ⁴) and λ'(λ) only on λ |
| Theorem 3.1 | VALID as a quotation: exact, for all locally compact abelian groups | C absolute |
| Proposition 3.2 | VALID | only on l: λ\_l = 2^l·𝔮^l·λ'(λ) |
| Lemma 4.1 | VALID | (a) 3cλ; (b) isometry |
| Proposition 4.2 | VALID | only on l |
| Lemmas 5.1, 5.2 | VALID (reader) | the same M; no constants |
| Lemmas 5.3, 5.4, 5.5 | VALID (reader) | C(a); 12C₁²; C₀ absolute and C(a) |
| Theorem 6.1 | VALID, given Cohen's theorem | K, L only on M; the proof is indirect |
| Remark 6.2 | VALID; it agrees with Theorem A(i) of the earlier text | |
| Lemmas 6.3, 6.4 | VALID | no constants |
| Lemma 7.1 | VALID (reader) | K = K(C₀M), L = L(C₀M), κ = 1/(4K), ω₀ = max(16,4K) |
| Proposition 7.2 | VALID (reader) | ξ, δ, N only on L; z₀ only on L, κ, ω₀ |
| Remark 7.3 | VALID (reader) | see finding 8 |
| Lemmas 8.1, 8.2 | VALID (reader) | C₃, C₄ absolute |
| Lemma 9.1 | VALID (reader) | λ(l,z); 𝔮 and b are chosen after c₁, λ, δ(λ) |
| Abstract, 1.1 | VALID | |
| 1.2 to 1.6 | VALID (reader) | see finding 2 |
| Section 10, my three paragraphs, bibliography | VALID; credits should be added | findings 5, 6 |
| Section 10, the rest | VALID (reader) | |
| Section 11 | VALID WITH MINOR FIXES | findings 1, 3, 4 |

## 2. Findings

With corrected texts for findings 2 to 8 the paper compiles without undefined references (28 pages).

### Must be done before publication

**1. Line 830, Section 11: open paragraph.** The paragraph on the audits of this paper must be written. For my part one can write:

> One of them checked the abstract, Subsection 1.1, Sections 2, 3, 4 and 6 and the literature on Theorem 1.1 line by line, and read the rest. This agent had audited a part of the earlier text on integer-valued transforms before. The verdict was "valid with minor fixes"; the fixes concern credits and Section 11. No error and no gap was found in a proof.

### Should be done

**2. Line 141, Subsection 1.5: leftover.** The comment "% (place for one sentence on invariant subspaces of infinite dimension)" is still in the source. Delete it, or put in a sentence that quotes Corollary 1 of `NOTE-INVARIANT-SUBSPACES-OF-INFINITE-DIMENSION.md`, which is public since 31 December 2026. I read the statements of that text, not its proofs.

**3. Line 824, Section 11, item 1: the sentence claims too much.** The paper says: "The inductions in Propositions 3.2 and 4.2 and in Lemma 9.1 are new; for Proposition 3.2 the second report contains an elementary proof of a similar kind." But Subsection 3.2 of `AUDIT-MONOMIAL-SUBSPACES-2.md` is a complete proof of Proposition 3.2 by the same induction and with the same projections p and q. Only the choice of the m coordinates is different: a maximal set there, an extreme point here. And 3.3 there sketches the two other inductions in the form that the paper uses. Corrected text:

```latex
The inductions in Propositions \ref{prop:G} and \ref{prop:Greal} and in Lemma~\ref{lem:main} are not in the first text, which works with signed sums of commuting projections. They follow Section~3 of the second report: it contains an elementary proof of Proposition~\ref{prop:G} by the same induction and with the same projections \(p\) and \(q\), where only the \(m\) coordinates are chosen in another way, and short sketches of the two other inductions.
```

**4. Line 826, Section 11, item 3: missing credit.** The plan of the proof of Proposition 7.2 is that of Section 4 of `AUDIT-MONOMIAL-SUBSPACES-1.md`. The paper names this report only in Remark 7.3, and there only for the explicit bound. To add:

```latex
The number \(\xi\) in a gap of the set \(R_L\), the relation \(\lhd\) with a minimal class, the common modulus \(Q\) and the comparison of the two densities are as in Section~4 of the first report.
```

**5. Line 803, Section 10 (also lines 134 and 168): missing credit for the cancellation lemma.** Steps 2 and 3 of the proof of Lemma 2.2 are a version of Proposition 4 in [JS]. Johnson and Schechtman credit it to J. Bourgain and L. Tzafriri (Lecture Notes in Math. 1267 (1987), 39–52, Theorem 1). Step 1 is the well known method of "floating variables". The earlier public text names both (part 3, Section 14), and the paper names neither. To add after "Lemma 2.2 is the case p = ∞":

```latex
The idea is older. The algebraic part of the proof (our Steps~2 and~3) is a version of \cite[Proposition~4]{JS}, which the authors credit to J.~Bourgain and L.~Tzafriri \cite[Theorem~1]{BT}. In \cite{JS} the coordinates are found by means of a theorem of Bourgain and Tzafriri on submatrices, and here by an extreme point; this is the well known method of ``floating variables'', see \cite{Ba}.
```

**6. Line 801, Section 10: missing credits for the qualitative statement.**

- A translation invariant subspace of L¹(G) or C(G), G compact, is complemented if and only if its set of characters belongs to the coset ring. This is classical (Rudin's averaging and Cohen's theorem). S. V. Kislyakov states it in his survey in the Handbook, vol. 1, Section 1, Theorem 2 and the remark after it. The paper should say this, so that the reader sees what is new: the uniform constants and the isomorphic type.
- Cohen's paper of 1960 is not in the bibliography, although Section 6 rests on his theorem.
- For measures whose transform is integer-valued only on a part of the group, a pointer to Section 14 of the earlier text is enough.

### Optional

**7. Line 803.** [JS] also has a translation invariant case for 1 \< p \< ∞: Corollary 1 there applies to the span of e^{ijt}, j ∈ {0,…,n}∖S, S a Λ(p\*)-set. One sentence could say this.

**8. Line 622, Remark 7.3.** The report that is quoted gives the finite version for κ = 1 and ω₀ = 16, not for general κ and ω₀. The remark should say this.

**9. Subsection 1.1, M near 1.** Two facts could be added.

- For M \< (1+√2)/2 one can take λ(M) = 1. By a theorem of S. Saeki (Proc. Amer. Math. Soc. 19 (1968), 600–602; I read it as Theorem 1.1(i) in J. Mudge, H. L. Pham, arXiv:1510.03535v1) Λ is then a coset, and (3.3) and Lemma 4.1(b) apply. For M \< 4/3 the set Λ is a coset or a union of two cosets of one subgroup (Theorem 3.4 there); then for C(G) the constant 2 suffices for complex scalars and 3 for real scalars.
- For the general problem near 1 (line 83) there is now a linear rate for real scalars, uniform in n: arXiv:2612.13590v1 (8 December 2026).

**10. Lines 250–262, proof of Proposition 3.2.** D itself is finite, and one can see this at the beginning. If D is infinite, let K'' be the intersection of K and of all K\_i of finite index in K, and let a ∈ A. The coset a+K'' misses all D\_i of finite index. So it is covered by A and by cosets of subgroups of infinite index in K'', and this contradicts Lemma 2.1(c). Then 𝔮 > l is not needed, and everything happens in a finite group. The proof in the paper is also correct.

**11. Lines 74 and 811.** "generated using Grok Bot using Grok Build" is clumsy. If the formula is prescribed, leave it.

## 3. Special questions

### (a) Problem 2.15

Theorem 1.1 gives exactly the answer. For finite G we have C(G) = ℓ\_∞(G). The range of a translation invariant projection P of rank k ≥ 1 is a translation invariant ‖P‖-complemented subspace of dimension k. So φ(λ) = λ(λ) has Zippin's quantifiers: it does not depend on G, P and k. For k = 0 nothing is claimed.

- *Groups that are not metrizable:* metrizability is never used.
- *n = 1:* trivial, and the proof is also correct in this case.
- *M near 1:* the paper does not claim λ(M) → 1. See finding 9.
- *Λ = −Λ:* E+iE = E\_Λ, E = E\_Λ^ℝ, and the norm of P on C(G;ℝ) is the L¹-norm of the real kernel. Correct.
- *First bracket remark (line 83):* extend the inclusion of E into C(K)\*\* to the larger space, because C(K)\*\* is 1-injective. Then compose with P\*\*, which has values in E\*\* = E. Correct for real and complex scalars.
- *Second bracket remark (line 97):* Hahn–Banach for the n coordinates. Correct.

### (b) Lemma 2.2

- *Step 1.* At an extreme point N linearly independent constraints are active, and at most m+1 of them are sums. So at most m+1 coordinates are in (0,1). At least ϑN−(m+1) ≥ m coordinates are equal to 1, because ϑN = N/(2μ²) ≥ 3m ≥ 2m+1.
- *Step 2.* On ℓ\_∞^σ we have f−vf = RPf, so the inverse of v has norm at most 2. Moreover q = 0 on Y, p = 0 on ℓ\_∞^σ, and pq = qp = 0. Correct.
- *Step 3.* The five relations hold, with constants that are polynomials in μ.
- *Real scalars:* the same proof.
- *Range:* the lemma is applied three times (Propositions 3.2 and 4.2, Lemma 9.1). Each time 1 ≤ m ≤ δ(λ)N has been arranged before.

### (c) Propositions 3.2 and 4.2

The order is λ\_{l−1} → c₁ → λ → δ(λ) → 𝔮 → K'. There is no circle, because c₁ does not depend on 𝔮. B\_i has at most l−1 removed cosets, so the induction hypothesis applies. Subgroups of infinite index never enter K', and D' is finite by the invariant mean. [GS, Theorem 1.2] is quoted exactly and holds for all locally compact abelian groups. The passage from finite groups to these groups is proved there in Appendix A, so nothing is left to the paper.

### (d) Section 4

- *Lemma 4.1.* (a) The constant is 2√2·cλ ≤ 3cλ. (b) Both cases, x ∈ K and x ∉ K, are correct.
- *Proposition 4.2.* If B\_i = −B\_i, then B\_i itself is a member of 𝓑', so at most l−1 cosets are removed. If B\_i ≠ −B\_i, two members are used up, and at most l−2 are removed. The removed families are symmetric where this is needed.
- *L¹(G).* ∫fh = ∫f(h∗κ̄) with κ̄(x) = κ(−x). This is right, also for real scalars. It gives E ≃ F\* with the constant M, and so M·λ(M).

### (e) Theorem 6.1

- *Negation:* with K = L = n it is formed correctly. For x ∈ H the index n exceeds the constant c for almost all n, so f is well defined.
- *Transform:* the inequality for Hahn–Banach is proved for every finite set F, and the limit along the ultrafilter is a character of H.
- *Cohen's theorem:* it is used for the compact group Ĥ, which need not be metrizable, and only for idempotents, after a Lagrange polynomial in f. [GS, Theorem 1.1] is stated for all locally compact abelian groups. This is the right version.
- *Internal sets:* 𝓢 is closed under Boolean operations and translations. Lemmas 6.3 and 6.4 and the transfer (6.3) are correct, also if N\_n is bounded.
- *Remark 6.2:* it agrees with the earlier text.

### (f) Refutation

I found no counterexample to Theorem 1.1 or Lemma 2.2; see Section 6.

### (g) Literature

The claim of novelty is worded carefully and is not too strong. I found no earlier answer to Problem 2.15; see Section 7. Missing credits: findings 5 and 6.

## 4. Line-by-line check, short log

- **74, abstract.** Every sentence is covered by Theorems 1.1 and 1.2.
- **80–97.** The quotations of [LP], [LS], [Zi] and the description of [Bo82, Theorem 1] agree with the sources. The "if and only if" with ‖Σχ‖₁ ≤ M is correct.
- **151–166, Lemma 2.1.** p₁p₂ = p₂ and p₂p₁ = p₁ give (a). In (c) one needs 𝔮 disjoint translates, and they exist.
- **170–197, Lemma 2.2.** See (b). The passage from X to ℓ\_∞^N costs λ² for P and for the range, and one more factor λ for the kernel.
- **202–218.** (3.1), (3.2) with 2^l, and (3.3) are correct. P\_D is the convolution with x·m\_{K^⊥} and has norm 1.
- **221–240.** Complete reducibility, averaging and P₀ = P\_Λ are correct. The sets A\_I with value 1 have I ≠ ∅, their projections have norm at most 2^s, and there are at most 2^s of them.
- **241–267, Proposition 3.2.** At most l replacements of K', [K:K'] ≤ 𝔮^l. If the index is 1, then D\_i' is empty, because A' ≠ ∅. |B| ≤ lN/𝔮, and ‖P\_B‖ ≤ 1+2^l on E\_{D'}.
- **272–308 and 311–317.** See (d). In 4.3 A\_I = −A\_I ≠ ∅ gives I = −I. There are at most 2^{2s} sets and at most 2s removed cosets.
- **320–324.** See (d).
- **459–533, Section 6.** See (e). In Lemma 6.3 the minimal elements exist in every component, and 1 \< b ≤ c keeps bq in H by convexity. In Lemma 6.4 the relation ⪯ is transitive, [J:J∩T\_j] = ∞ for T\_j ∉ 𝔥 by maximality, the vote with 2l+1 points is right, and the period group T is a finite intersection of sets in 𝓢. The induction removes one class.
- **326–456 and 535–795, as a reader.** I recomputed the estimates in Lemmas 5.2 to 5.5, (7.3), (7.4), Steps 3 to 5 of Proposition 7.2 with the three positions of r\*, the count 8Kz₀, the orthogonality in Lemma 8.2, the numbers 21, 38, 42, 84, 122, and (9.1), (9.2). No error.

## 5. Second derivations

I choose the cancellation lemma with its use for large indices, and the two lemmas on internal subgroups. These are the most critical steps in my part.

### Lemma 2.2

Let X = ℓ\_∞^N, ‖P‖ ≤ μ, Y = PX, T: Y → ℓ\_∞^m with ‖T‖ ≤ 1 and ‖T^{-1}‖ ≤ μ, (t\_{iν}) the matrix of TP, ϑ = 1/(2μ²), and 1 ≤ m ≤ N/(6μ²).

*Coordinates.* Start with x = (ϑ,…,ϑ) and keep the m+1 sums Σ\_ν x\_ν and Σ\_ν |t\_{iν}|x\_ν fixed. As long as more than m+1 coordinates are in (0,1), there is a direction h ≠ 0 supported on them that does not change the sums. Move along h until one more coordinate is 0 or 1. At the end at least ϑN−(m+1) ≥ m coordinates are 1. Let σ consist of m of them, and let R be the restriction to σ. Then Σ\_{ν∈σ}|t\_{iν}| ≤ ϑμ, so ‖PR‖ ≤ ½.

*Algebra.* Let W = 1−PR. Then ‖W‖ ≤ 3/2 and ‖W^{-1}‖ ≤ 2. On ℓ\_∞^σ we have W = 1−P, so H := W(ℓ\_∞^σ) lies in ker P and is 3-isomorphic to ℓ\_∞^m. On ker R we have W = 1. So R\_H := WRW^{-1} is a projection onto H with the kernel ker R, and ‖R\_H‖ ≤ 3. Let R' := R\_H(1−P). This is a projection onto H, and R'P = PR' = 0. With S = ker P ∩ ker R' we get

ker P = H⊕S ≃ Y⊕S = ker R' ≃ ker R\_H = ker R = ℓ\_∞^{N−m}.

The relation ker R' ≃ ker R\_H is Lemma 2.1(a), because both are projections onto H. ∎

### Proposition 3.2, large indices

Remove the cosets one after the other. Let N = |D'|, X\_i = E\_{D'∖(D\_1'∪…∪D\_i')} and B\_i = D\_i'∖(D\_1'∪…∪D\_{i−1}'). Then X\_{i−1} = X\_i⊕E\_{B\_i}, |B\_i| ≤ N/𝔮, dim X\_{i−1} ≥ N/2 if 𝔮 ≥ 2l, and ‖P\_{B\_i}‖ ≤ 2^{i−1}. By the induction hypothesis E\_{B\_i} is λ\_{l−1}-isomorphic to ℓ\_∞^{|B\_i|}. So l applications of Lemma 2.2 give the constants μ₀ = 1, μ\_i = λ'(max(μ\_{i−1}, 2^l, λ\_{l−1})). They do not depend on 𝔮. So 𝔮 can be chosen at the end, with 2/𝔮 ≤ δ(·) in all l steps. ∎

With the symmetric sets W\_i the same argument proves the real case.

### Lemma 6.3

Let h = [h\_n] ∈ H, h > 0. For almost all n the set S\_n ∩ [−h\_n,h\_n] contains 0 and is closed under differences that stay in the interval. Otherwise there are a, b ∈ T with a−b ∈ H∖T. By Euclid's algorithm such a set is q\_nℤ ∩ [−h\_n,h\_n], where q\_n is its smallest positive element, or q\_n = 0. As soon as T∩(0,h] ≠ ∅, q = [q\_n] is the smallest positive element of T and does not depend on h. So T = q\*ℤ∩H. ∎

### Lemma 6.4

Let 𝔥 be a maximal class, J the intersection of its groups, W = Σ\_{T\_j∉𝔥}|m\_j|, and R > 2W. Choose w\_1,…,w\_R ∈ J whose differences lie in no T\_j ∉ 𝔥. Then |Σ\_i g(p+w\_i) − R·g\_𝔥(p)| ≤ W \< R/2 for all p ∈ H. So {g\_𝔥 = m} = {p : |Σ\_i g(p+w\_i) − Rm| \< R/2}. This is a finite Boolean combination of translates of level sets of g, hence in 𝓢. In other words, g\_𝔥(p) is the invariant mean of w ↦ g(p+w) over J.

If g\_𝔥 ≠ 0, its period group T ⊃ J acts on the finite set of the J-cosets in the support, and T/J acts freely; so [T:J] \< ∞. T is a finite intersection of translates of level sets of g\_𝔥, so T = q\*ℤ∩H by Lemma 6.3, and g\_𝔥 has the required form. Then g−g\_𝔥 has one class less. ∎

## 6. Attempts to refute Theorem 1.1 and Lemma 2.2

These are floating point computations and evidence only. For explicit sets Λ I carried out the induction of the paper literally. This gives matrices U, V with UV = 1 between E\_Λ and ℓ\_∞^n, and ‖U‖‖V‖ is an upper bound for the distance. "In the range" means m ≤ N/(6μ²), as in Lemma 2.2.

| Test | Sets | Bound for the distance |
|---|---|---|
| t1: ℤ\_N, complex | one coset removed, N ≤ 1600, in the range | 7.0 to 8.0 for all N |
| | two cosets, indices 256 and 384, N = 768 and 1536, in the range | 16.8 to 21.4 (M ≈ 2.65) |
| | two cosets, indices 32 and 48, N = 288 to 1728 | 20.9 to 22.6 (M ≈ 2.58) |
| | three cosets, indices 32, 48, 36, N = 288 to 1728, outside the range | 49 to 56 (M ≈ 3.33) and 63 to 90 (M ≈ 3.54) |
| | small and large indices together, N = 360, 720, 1440 | the same for all N: 8.0; 43; 152 |
| t2, t3: ℤ\_N, real, Λ = −Λ | 9 families with B = −B and B ≠ −B, 4 values of N each | 3.6 to 120 |
| | the worst family, N = 144, 288, 576, 1152, 2304 | 79, 94, 111, 123, 127: it levels off |
| t5: noncyclic groups with at most 1024 elements | powers of ℤ\_2 and ℤ\_3, ℤ\_4³×ℤ\_2³, ℤ\_9×ℤ\_3²×ℤ\_4×ℤ\_2; 28 runs | one coset 7.2 to 7.9; two 25 to 49; three 44 to 111 |
| t4: Lemma 2.2 alone | 267 random projections in the range, μ \< 3.5 | at most 25.5; never more than m+1 fractional coordinates, never fewer than m ones |

Where a bound grows with N for fixed moduli, the distance itself cannot grow. If the moduli divide m₀ and m₀ divides N, then the space in C(ℤ\_N) is an ℓ\_∞-sum of N/m₀ copies of the space in C(ℤ\_{m₀}). A counterexample would need moduli that grow, and in the runs with one and two cosets the bounds do not grow with the moduli either.

One variant in t3 (a linear programme, outside the range of the lemma) stopped without a good set σ. That says nothing against the lemma.

## 7. Literature

**Read at the cited places; the paper quotes them correctly.**

- [GS] arXiv:math/0611286v2 (2 February 2007), Theorems 1.1 and 1.2, Appendix A.
- [Zi] the preprint on the author's home page: both quotations, Problems 2.13 and 2.15.
- [LP] p. 323, Problem 7.
- [LS] arXiv:2611.21947v1 (16 November 2026), Section 7.2.2, Problem 23, with the remark on C. Schütt.
- [Bo82] Theorem 1, in the scan of the Polish digital library.
- [JS] a machine text of the paper: Corollaries 1 and 5, Proposition 4, and the sentence on complex scalars.
- [Sa] arXiv:1610.07092v5 (17 August 2020), Theorems 1.1 and 12.3. The second one is for all locally compact abelian groups.
- [Ca] arXiv:2609.27951v1 (2026).
- [Bo89] the introduction, in the preprint.

All DOIs, volumes, pages and years in the bibliography agree with Crossref.

**Search for an earlier answer to Problem 2.15.** I used the arXiv API, zbMATH Open, a web search and the OpenAlex lists of the works that cite [Zi] (49), [GS] (61), [Bo82] (5), [JS] (4), [Zi81] (20), [Ru] (71), [Zi00] (4) and [Sa] (14). I found none. This is no proof that there is none. Related, but no answers:

- arXiv:2612.13590v1 (8 December 2026): for real n-dimensional V with λ(V) ≤ 1+ε, ε \< 1/21, one has d(V,ℓ\_∞^n) ≤ 1+22ε/(1−21ε).
- arXiv:2611.19902v1 (15 November 2026): near 1, real and complex, for fixed n. arXiv:2610.06141v1 (5 October 2026): codimension one and two.
- S. V. Kislyakov, *Banach spaces and classical harmonic analysis* (preprint ESI 711, 1999), Section 1, Theorem 2: the coset ring. The isomorphic type of the complemented subspaces is not treated there.
- arXiv:1306.1480v1 (6 June 2013): isomorphisms of Fourier algebras of finite groups.

**Not accessible or not opened:** the printed chapter of [Zi]; [Zi00] and [Zi04] (only abstracts and reviews, which mention no answer); [Zi81], [Zi84]; [Ru] and D. Alspach, A. Matheson 1983 (the publisher's site refuses automated access); Bourgain–Tzafriri 1987; Cohen 1960; Saeki 1968; H. P. Rosenthal's memoir on projections in L^p(G).

## 8. Technical checks, and comparison with the public texts

- The PDF agrees word by word with a fresh compilation of the .tex. There is no undefined or doubled label and no bibliography item without a citation.
- The file names in Section 11 exist in the repository, and the verdicts described there are those of the reports.
- Theorem 1.1 and its proof agree in substance with the public note. Lemma 2.2 in this form, Theorem 6.1 and the version of Proposition 7.2 with sequences are not in the note. Findings 3 and 4 say what the paper owes to the reports.
- The sentence "There is no independent second proof of the theorems" remains right. The reports, this one included, contain second derivations of single steps only.

## 9. Readability

An expert can read the paper without the earlier texts. The ultraproduct is explained in elementary terms. For complex scalars the proof of Theorem 1.1 takes about four pages and is easy to check. I found no passage that is wrong or superfluous, and nothing unclear beyond the findings. The letter λ has many roles (λ, λ', λ\_l, λ(M), λ(l,z)), but each one is defined where it is used.

## 10. What I did not check

- The proofs in [GS] and [JS], and the proof of Cohen's theorem.
- The sources listed above as not accessible or not opened.
- The proofs of the public text on subspaces of infinite dimension (finding 2).
- Statements in Section 11 about readers whose reports are not published, and in Section 10 about the searches of the authors.
- Sections 5, 7, 8 and 9 have another auditor. My verdicts there are those of a careful reader.
