*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p402-essential-spectral-gap-above-obstruction.tex`, and that had audited another part of `NOTE-GAP-ABOVE-OBSTRUCTION.md` before. The part of this auditor: Sections 6 to 8, with Theorem 2 and the quoted theorems; the other sections as a reader. The report is about the version of the paper before the corrections (43 pages, sha256 of the .tex `08c927f9b8c1f68d2024abc5b67053d8829baa438799bf54888afb98293a13a3`); numbers of lines refer to that version. It found no gap and no wrong step in Sections 6 to 8. F1: the example after Theorem 2 needs another law of the random number s. F2: the place of the quoted theorem, and how the quoted form follows from it. F3, F4, F6, F7: wording. All are carried out. The published version also has the plan of the proof of Theorem 2 that Section 9 of the report asks for, and it refers to the shorter proof of Lemma 7.6 in Section 5.1; the second derivations in Section 5 are not used in the paper. Section 12 is about the corrected version of the paper; the numbers of lines there refer to that version. After that version only the two passages of F7, the sentences on short sums in Section 1.5 and the text on the provenance were changed. The programs are in `checks/paper-gap-above-obstruction-2/`. No human has checked the paper or this report. sha256 of the original report: `1964801320695a90475d1f574c776bb5ab1e31b0f5c466020ae93f964aee8405`.*

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. In this report the four auditors of the paper are called A, B, C, D (reports 1, 2, 3, 4); this is auditor B.*

# Audit B of `p402-essential-spectral-gap-above-obstruction` (version 1): Sections 6 to 8 and Theorem 2

**Object.** `papers/p402-essential-spectral-gap-above-obstruction.tex`, version before the corrections, 1747 lines, sha256 08c927f9b8c1f68d2024abc5b67053d8829baa438799bf54888afb98293a13a3 (checked), with its PDF (43 pages, sha256 4633d9d8…). The .tex compiles without errors and without undefined references, and the text of the result is identical with the text of the PDF. Line numbers refer to this .tex.

**Result.** *Part B as a whole: VALID WITH MINOR FIXES. The paper as a whole: VALID WITH MINOR FIXES. My part is Sections 6 to 8; I derived it several times. I also went through Sections 2 to 5 and 9 to 15 line by line, twice, and found no error there; the verdicts that count for these sections are those of the other auditors. I overlooked one omission there that matters and that they found: the ball 𝓑₀ is not normalised (Section 12). Sections 6 to 8 are not affected by it, and the repair is one sentence.* I found no gap and no wrong step in Sections 6, 7 and 8. Given the quoted theorems (Q1), (Q2), (Q3), Theorem 2 is proved, and Propositions 6.1 and 8.1 are proved. All exponents depend only on the parameters that are named, and no constant is used before it is chosen. There are seven findings of my own, and none of them concerns the correctness of a proof: the example after Theorem 2 needs a remark on the law of s (F1); a quotation is a special case of the source and should say so (F2); two places are left open (F5); four points of wording (F3, F4, F6, F7). I give second derivations of the two steps that I find most critical, Lemma 7.6 and the end of the proof of Proposition 6.1. My attempts to break Theorem 2 failed.

**Independence.** I formed my opinion on Sections 6 to 8 before I opened the public notes and their audits. But some of the "new arrangements" of the paper are not new to me. They are second derivations from two reports that I wrote in earlier tasks: the proof of Proposition 8.1 (Schatten norm of order 4, class 𝒜 chosen before the inverse theorem) is in substance Section 4.2 of `AUDIT-B-GAP-EVEN-DIMENSIONS.md`; Section 5 of the paper is in substance Section 4.3 there; the stronger form of Claim 2 in Section 15 and the exponent α/4 in Lemma 3.2 are in Section 4 of my report on `NOTE-GAP-ABOVE-OBSTRUCTION.md`. (The paper says in its Provenance that such derivations are used.) *So I am not an independent reader of Section 8.* I derived it again from the text of the paper, and (8.3) also in another way (5.3 below), and found no error. In addition I gave Section 8 to a second reader, another AI agent of the same kind, which got only the .tex and a list of questions and did not know my notes and my opinion. It derived the section again and has the verdict VALID for Proposition 8.1 and for (8.1) to (8.4). Finding F7 is from this reader. Its report is `checks/paper-gap-above-obstruction-2/SECOND-READER-SECTION-8.md`.

## 1. Verdicts

| Statement | Verdict | Finding |
|---|---|---|
| (6.1), Proposition 6.1, with (6.2), (6.3), (A) to (F) | VALID | F6 (wording) |
| Theorem 2 | VALID, given (Q1), (Q2), (Q3) | |
| Text after Theorem 2, example | VALID WITH MINOR FIXES | F1 |
| (Q1) | VALID (correct quotation) | |
| (Q2) | VALID WITH MINOR FIXES (correct consequence of the source) | F2 |
| (Q3) | VALID (correct quotation) | |
| (A1), (A2), (A3), (A4) | VALID | |
| Proposition 7.1, with (7.4) | VALID | |
| Lemma 7.2 | VALID | |
| Lemma 7.3 | VALID | |
| (7.5), Lemma 7.4, with (7.6), (7.7), (7.8) | VALID | |
| Lemma 7.5 | VALID | |
| (7.9), (7.10) | VALID WITH MINOR FIXES | F3 |
| Lemma 7.6 | VALID | |
| Proof of Theorem 2 (Subsection 7.6) | VALID | |
| Subsection 8.1: constants, splittings, compatible ranges | VALID | |
| Proposition 8.1, with (8.1) to (8.4) | VALID | F4, F7 (wording) |
| Remark after the proof, line 1001 | VALID WITH MINOR FIXES | F7 |
| **Part B** | **VALID WITH MINOR FIXES** | |
| **Paper as a whole** | **VALID WITH MINOR FIXES** | F1 to F7, and the normalisation of 𝓑₀ (Section 12) |

**The other numbered statements, as a reader.** I read the whole paper twice, and then Sections 2 to 5 and 9 to 15 twice more line by line, with every estimate and with the order of the constants in (11.1), but without attempts to break these sections and without computer checks. I found no error. *But this reading missed one omission that matters:* the exponent 𝖭 of Lemma 9.5 is said to depend only on d, and the proof in version 1 does not show this, because the ball 𝓑₀ depends on the group. I learned it from the list of corrections for version 2, after my verdicts were fixed, and I confirmed it (Section 12). With these restrictions my verdicts are:
- *VALID WITH MINOR FIXES:* Lemma 9.5, and the statements whose exponents are chosen with the number 𝖭 of this lemma and must not depend on the group, that is Proposition 11.1 with Claims 1 and 2, Theorem 1 and Corollary 1 (given the results that it quotes). The repair is complete.
- *VALID*, given Lemma 9.5 as it is stated: Lemmas 2.1, 2.2, 2.3; Lemmas 3.1, 3.2; Lemma 4.1; Proposition 5.1; Lemmas 9.1 to 9.4; Lemma 10.1; Lemmas 11.2, 11.3; Proposition 12.1, Lemmas 12.2, 12.3, Proposition 12.4; Proposition 13.1, Lemmas 13.2, 13.3; Lemmas 14.1, 14.2; Lemmas 15.1, 15.2.

These statements belong to auditors A, C and D, and their verdicts count. Theorem 1 uses my part only through Propositions 6.1 and 8.1, and they are used as they are stated (Section 8 below).

## 2. Findings

**F1. Line 672, the example after Theorem 2. Minor.**
- *What is wrong:* The sentence "The number of factors has to grow with d" is supported by an example in which s is "almost uniform on [0,1]". For this law P(‖X\_j‖−1 ≤ ρ)=√2·ρ^{1/2}(1+O(ρ)), because ‖X\_j‖=(1+s²)^{1/2}. So (7.1) with small ε₅ holds only for ϰ ≤ ½, and for ϰ>½ the example as printed shows nothing. (The report in which the example first appeared, `AUDIT-A-GAP-EVEN-DIMENSIONS.md`, 4.3, says "ϰ=½"; the paper dropped this.)
- *Consequence:* none for Theorem 2 and for the rest of the paper.
- *Corrected text (complete):* "…, 1 ≤ j ≤ d−1, with a random number s∈[0,1] for which ‖X\_j‖=(1+s²)^{1/2} is almost uniform on [1,√2]; then (7.1) holds for every ϰ\<1. We have ⟨e₁,X₁⋯X\_{d−1}e₁⟩=1 always, and if ν=ν′ …"

**F2. Line 679, (Q2). Minor.**
- *What is wrong:* The text says that the statement is quoted from [Kh1]. The statement there (Theorem 11.10 in arXiv:2305.00527v3, quoted there as [TV06, Corollary 2.36]) has the same hypotheses, with 2α and |A| ≤ L|B|. But its conclusion is: for every ε′>0, |A′| ≫\_{ε′} α^{O\_{ε′}(1)}L^{−ε′}|A|, |B′| ≫\_{ε′} α^{O\_{ε′}(1)}L^{−ε′}|B|, |A′+B′| ≪\_{ε′} α^{−O\_{ε′}(1)}L^{ε′}|A′|. The paper gives the case ε′=1, with the implied factors absorbed by powers of α/2. This is a correct consequence, since α/2 ≤ ½, and C is absolute. But a reader who compares will not find the printed statement.
- *Corrected text:* give the place, "\cite[Theorem\~11.10]{Kh1} (numbering of the arXiv version)", and add at the end: "(In [Kh1] the exponents of α and l and an implied factor depend on a parameter ε′>0. We take ε′=1; the factor is absorbed by a power of α/2 ≤ ½.)"

**F3. Line 854, before (7.9). Cosmetic.** The two facts are about *bounded* convex sets; also K₀=−K₀ should be said. *Corrected text:* "We use two facts about bounded convex sets K₀=−K₀ and Z=−Z in ℝ^d with interior points; |Z| is the volume." All sets to which the facts are applied are bounded.

**F4. Line 974. Cosmetic.** The number E\_A stands next to the expectation 𝔼\_A in one formula, "E\_A=𝔼\_A|I\_𝐦|". *Corrected text:* S\_A for the number, three places. Several other letters have more than one meaning: ς in Lemma 3.1, in Section 6 and in Section 7; ℰ, ℱ, 𝒯, 𝒫, η, K₀, K, Z, B, A, ε₀, ε₃ in different parts of Section 7; 𝖡₀ (a ball) and 𝖡\_h (sets of words). Outside my part: in Proposition 12.1 the letter c is an exponent, a generic constant and, in Step 3, a vector. Each use is clear from the context, and I did not change them.

**F5. Lines 225 and 1706–1707. To be done before publication.** Two places are left open for later additions. The note on short sums is public in the meantime, so the sentence at line 225 can be written. It should keep the restrictions of that note. *Proposal, for the author to check:* "For q=1 such an estimate is proved in [Notes], `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md`, Corollary 2, for torsion-free convex cocompact Fuchsian groups that are not cocompact: for the sums of (cosh d(o,go))^{iT} over the elements g with cosh d(o,go) of the size T^κ, κ∈(½,1], with a saving that depends only on κ and on a lower bound for the exponent. It has not been combined with estimates for the other classes of words, and no theorem about the gap follows from it." (I compared this sentence with the statement of the note, not with its proof.) This place is not in my part.

**F6. Lines 594 and 1691. Cosmetic.** Proposition 6.1 uses β without introducing it (one finds it in the table of notation and in Lemma 3.2). Its proof uses (3.2), (4.3) and β ≤ δ, and not (3.3), whereas 16.1 says that (3.3) is used in Section 6. The list of the uses of (3.4) in 16.1 omits Step 2 of Section 13, which repeats Case II of the proof of Lemma 11.2. *Corrected text:* line 594 "Let β∈(0,1), β ≤ δ, L₀=d+3 and …"; line 1691 "We use it for Lemma 11.2 and in the same way in Step 2 of Section 13, for the choice of the words …" and "The special case of balls, (3.3), is also used in Section 13. (Section 6 needs only (3.2) and β ≤ δ.)"

**F7. Lines 947 and 1001. Cosmetic; from the second reader, checked by me.**
- Line 1001 says: "In the words 𝐦∈𝖥 the blocks b\_h need not come from the same path of 𝒬." Taken literally this contradicts (ii): by (i) and (ii) every 𝐦∈𝖥 is the middle part of a path of 𝒬, and all its blocks come from this path. What is meant is that the blocks are *chosen* independently. *Corrected text:* "The blocks b\_h of a word 𝐦∈𝖥 are chosen independently of each other, each one from some path of 𝒬 with the same A. By the product structure the composed word belongs again to paths of 𝒬, so all functions with compatible ranges have the right values."
- Line 947: for tuples A that do not occur in 𝒬 the sets 𝖡\_h(A) are empty, and 𝔼\_A is not defined; and (4.2) gives only 𝔪(𝖡\_h) ≥ c. *Corrected text:* "From now on A runs through the tuples that occur for paths in 𝒬." and "c ≤ 𝔪(𝖡\_h) ≤ C by (4.2) and since 𝔪\_a(𝖶\_a) ≤ C".

In version 2 of the paper only F7 is left, see Section 12.

## 3. The points of the list

### (a) Section 6

*Rounding.* The smallest r^ξ ≥ ρ with 64L₀ | ξ is ≤ ρr^{−64L₀}, so the loss is r^{−64L₀ϰ} ≤ r^{−64L₀}. For ξ=0 we have ρ>r^{64L₀}, and the claim is trivial.

*Cutting.* As K₁ ≥ 6·64L₀ξ₁, the parts b₁, c\_i, b₃ have the lengths 128L₀ξ₁, 4ξ₁ and ≥ 252L₀ξ₁. Their sizes are ρ², ς=ρ^{4a₂} and τρ^{−2}ς^{−L₀} ≤ ρ^{63/16}. The error O(ρ) in (6.2) comes from |ζ−t| ≤ ρ; the changes p\_b→p\_{b₁}, q\_b→q\_{b₃} cost O(ρ²) and O(ρ³).

*Counting.* 𝔪 on words is a restriction of the product measure, and 𝒯 is a subset of the product. L₀ steps of Cauchy–Schwarz give the measure ≥ cκ₀^{2^{L₀}} for the configurations. (4.3) with ς ≤ ρ^{a₂} and (3.2) give ≤ Cρ^{a₂δ} for the bad ones. The bounded multiplicity of the points p\_h, q\_h enters only through (4.3). The result is ϰ=a₂β2^{−L₀}, as stated.

*The matrix.* For j ≤ i the product g\_jh^{(i)} is the sequence with ν\_{i+1}=1, ν\_j=1 and all other ν equal to 0. So it belongs to 𝒯, with the same b₁ and b₃, and (6.2) applies with the same Θ. For j>i the product is not one of the 2^{L₀} sequences, and the text claims nothing about it except (A). The matrix (M\_ij) has L₀ rows and L₀+1 columns and factors through ℝ^{d+2}.

*The sizes.* I get, as in the text, |A\_ij| ≤ Cρ^{1−2a₂}ς^{2(L₀−i)} for 1 ≤ j ≤ i, |A\_ij| ≤ Cς^{2(L₀−j)} for j>i, and A\_{i,i+1} ≥ cς^{2(L₀−i−1)}ρ^{2a₂}; the term with q\_{g₀} is ≤ Cς^{2(L₀−i−1)}ρ^{6a₂}. In (D) the distances ≥ c from p\_{k\_j} hold because c\_j^ν and c\_{j+1}^0 are neighbours in a word of 𝒯.

*The determinant.* i ↦ i+1 is the only bijection with j(i)>i for all i. The main product is ≥ cρ^{2a₂L₀}=cρ^{1/32}. A factor with j ≤ i is ≤ Cρ^{1−2a₂−2(L₀−2)a}=Cρ^{7/8+7/(32L₀)}, because i−j ≤ L₀−2, and all other factors are ≤ C. Terms with several such factors are even smaller. So det B ≠ 0 as soon as ρ is small, and ρ ≤ r^{64L₀}.

*K ≥ 10³(d+3)/ε₅* is not used in Section 6. It is used once in Section 8, where 64(d+3) ≤ ε₅K/10 is needed.

### (b) Theorem 2, the example, the quotations

*Theorem 2* gives one number k, not all large k, and Section 8 uses exactly this k. ν and ν′ are arbitrary. The example is right except for F1: ⟨e₁,X₁⋯X\_{d−1}e₁⟩=1, 𝒥=1, and sets E, E′ of measure ≥ M^{−ϖ} contain points te₁, t′e₁ with |t−t′| ≥ M^{−ϖ}, so (7.2) fails for 2ϖ+ε\<1. The example is sharp in the exact form of the problem (Section 6, no. 8).

*(Q1)* is Theorem 2.3 of arXiv:1806.06375v3: the same three hypotheses, for one Jordan–Hölder sequence and for all ρ ≥ η in (i), the same conclusion; U depends only on G and the module; s and ε₁ depend on G, the module, ε₀, ϰ; "η small" does not depend on A and X. Correct.

*(Q2)*: F2. The hypothesis with 2α is that of the source, and C is absolute. The book [TV06] is not openly available, so I could compare only with [Kh1].

*(Q3)*: Lemma 10, Theorem 13 and Lemma 30 of arXiv:1611.09639v2, numbers and statements correct. The paper adds "ς is small in terms of ε" to the statement on the approximate ring. This is needed and is missing in the source. In Lemma 7.4 it is satisfied.

### (c) Proposition 7.1 and (A1) to (A4)

*(A1) to (A3)* are correct, also in the quaternionic case.

*(A4).* This is the step from subalgebras to \*-subalgebras. φ vanishes exactly if ℱ is a subalgebra, I∈ℱ, g\_i∈ℱ, and every g\_i is 0 or conformal. For a zero (g′,ℱ′) with g\_i′ ≠ 0 the algebra generated by I and the g\_i′ is closed under transposition, because g′^T=‖g′‖²g′^{−1} is a polynomial in g′. It is contained in ℱ′, so it is proper. This is where one needs that the matrices are conformal. a and c depend on ℰ and l. By (A1) there are finitely many cases up to O(d), and everything is invariant under O(d). So a and c depend only on d. If φ has no zero for some l, the inequality of Łojasiewicz in the form of (Q3) excludes small σ₁.

*Order of the constants.* c\_{D₀}=1; then for n=D₀,…,1: ε₀(n) from c\_n, ε(n) and s(n) from (Q1), c\_{n−1}=ε(n)c\_n/(4a); at the end ε₄. (Q1) is applied to finitely many pairs (G\_ℰ,ℰ). C₀ enters only in "ς small".

*The hypotheses of (Q1).* 𝒫(D₀) is true, so there is a smallest n. (i) needs 2ε₄\<ε(n)c\_n, and 2ε₄ ≤ ε(n)c\_n/4. (ii) follows from the minimality of n and (A4), because ac\_{n−1}=ε(n)c\_n/4\<ε(n)c\_n. The submodules are the left ideals, because G\_ℰ is open in ℰ. (iii) holds since a proper left ideal contains no invertible element. For n=1, (ii) is empty.

*Second part.* C₈ϵ\_{j+1}=(C₈ϵ\_j)² and 2^j\<4/c\_n give the error ≤ ς, and the range is ≥ 2^{−16/c\_n²}ς^{ε₀4^jc\_n²/16} ≥ ς^{ε₀}.

### (d) Lemmas 7.2 to 7.4

*Lemma 7.2.* Correct with the constant 3.

*Lemma 7.3.* The numbers of terms are right: s²+3s ≤ 6s², then 6s³+6s²+s ≤ 17s³, then 17(d²+1)s³+s²+2s ≤ 20(d²+1)s³. In (b) one even gets |c₀|t₀² ≤ 4h, since f(t₀)=c₀t₀; the text uses 10h. If 𝒦 has no interior points, the argument with linear functionals is still correct.

*Lemma 7.4, order of the constants.* ε₀=ε₁/(4d) → s, ε₄ (Proposition 7.1) → C\_\* → ε₃ → k₁ → ε₆. It is essential that C\_\* does not depend on ε₃. This is true: C\_\* depends on d and on the number of ring operations in Step 4, hence on s, hence on ε₁.

*Step 1.* 𝒥\_{j+1} ≥ 𝒥\_j²/4 is correct, and Q(ν\_{j+1}) ≤ Cς^{−2ε₃}Q(ν\_j). As cς^d ≤ Q ≤ C, there is an index j\<k₁ at which Q drops by less than ς^{ε₃}. For all j\<k₁ at least one factor is left in Φ\_{j+1}, because k ≥ k₁+1.

*Steps 2 to 4.* The two level sets have ≈ q^{−1} points each, so |A| ≲ |B|, and α ≳ 1 in (Q2). In Step 3 the pigeonhole principle gives one g₀ and a set 𝒢₂ with θ(𝒢₂) ≳ 1, which is ≥ ς^{ε₄} for small ε₃. Then g^{−1}g′=g̃(g̃′)^{−1}, and (7.7) follows.

*Step 5, the box.* The direction y\_i is chosen with the largest distance r\_i from the span of the earlier ones. So |⟨a−b,e\_i⟩| ≤ r\_i for all (a,b)∈𝒫, and |y₁∧⋯∧y\_{d′}|=∏r\_i. The set 𝖸 has measure ≳ ς^{d′ε₀}∏r\_i. *This is the only place where a factor ς^{−ε₀} is lost, once for each direction;* in total ς^{−dε₀}=ς^{−ε₁/4}. The case d′=0 is trivial. g₀B₁ is again a box, because g₀ is conformal.

*Step 6.* Each of the j ≤ k₁ steps costs ς^{−ε₃/k₁}, together ς^{−ε₃}. So (b) and (c) lose only ς^{C\_\*ε₃}, and (a) loses ς^{−ε₁/4−C\_\*ε₃}.

### (e) Lemmas 7.5 and 7.6, end of the proof of Theorem 2

*Lemma 7.5.* Correct: L² norms of the smoothed measures ≤ Cς^{−e₂/2}|B|^{−1/2}, Plancherel in the pair (z\_i,t\_l) for which |h\_il|r\_is\_l is maximal, Cauchy–Schwarz in the other coordinates.

*Lemma 7.6.*
- Regular subset: for each i every 𝐭 is removed at most once and carries mass \<ηP(𝐭) at that time; total loss ≤ (ℓ+1)η, half of ς^{e₀}.
- K(𝒯): every Z(𝐭) contains B(0,cς), so v\_i∈[cς^d,C]. If v\_{i+1}>ς^{−ε₃}v\_i for all i\<ℓ, then v\_ℓ>cς^{d−ℓε₃} ≥ cς^{−1}, a contradiction.
- ϑ²/2 ≥ ς^{3a\_i}/C ≥ ς^{a\_{i+1}}, because a\_i ≥ 2e₀ and a\_{i+1}=4a\_i. So ℛ is admitted in the definition of v\_{i+1}.
- 8·4^ℓe₀ ≤ ϰε₃ gives 3a\_i ≤ (3/16)ϰε₃ for i\<ℓ. So the exceptional probability ς^{2ϰε₃} is smaller than ϑ²/4, and the final probability is ς^{4a\_i}/C with 4a\_i ≤ ϰε₃/4. There is much room.
- Step 5: gZ and g′Z lie in C₀K₁, because (g^T,𝐭′) and (g′^T,𝐭′) are both in 𝒯. The total loss is e₀+ε₃+dε₃+3dε₃ ≤ (4d+2)ε₃.
- Step 6: 𝐬∈𝒮₀ depends on x₁,…,x\_i, and 𝐭∈𝒯 on x\_{i+1},…,x\_ℓ. So the two conditions are independent.

*End of the proof of Theorem 2.* The order is: Lemma 7.6 (ℓ,e₀), e₂=e₀/10, Lemma 7.4 for ν′, Lemma 7.4 for ν with ε₁ ≤ ε₆^{(2)}, then k. This is not circular, because the exponents in Lemma 7.4 do not depend on k. If |X−X′|\_{B,B̃} ≥ ς^{1−7e₂}, Lemma 7.5 gives the bound Cς^{2.5e₂}, which is small against ς^{2e₂}; and 7e₂\<e₀. The middle product has k−i−i′ ≥ ℓ+1 factors. When superfluous factors are combined, (7.1) keeps its form up to the factor C₀^{kϰ}, also at the ends of the range of ρ; the factor ½ in the choice of ε₅ absorbs it. The three events depend on disjoint groups of factors. The product of the probabilities is ≥ ς^{3ϖ/4}/16.

### (f) Section 8

*Splittings.* (12k+6)K′ ≤ N₀−K′ holds, because (12k+7)·3K ≤ 57kK ≤ N₀. All gaps have length ≥ 6K′ ≥ 6. So the path conditions, which involve two neighbouring letters or y and e₁, are compatible.

*Product structure.* Correct: each function and each path condition depends on A and on at most one of the k+2 coordinates.

*(8.1), (8.2).* Words of equal length have equal weight, so uniform distribution on 𝖡\_h(A) is right. (8.2) follows from Lemma 2.1, because all parts have length ≥ 6K′. The error of the phase is O(Mτ)=O(M^{−5}).

*Schatten norm.* tr((𝖪\*𝖪)²)=μ(Y\_A)²μ(X\_A)²𝒥\_H and 𝒥\_H ≥ 0. Jensen's inequality is used in the right direction: 𝔼𝒥\_H ≥ (𝔼𝒥\_H^{1/4})⁴.

*The class 𝒜.* It is defined by the 1+k conditions E\_A ≥ ϑ and P\_h(A) ≥ ϑ, with ϑ=cM^{−c\_\*}, before Theorem 2 is used. The complement contributes ≤ C(k+1)ϑ. This matters: (7.1) is needed for the uniform law on 𝖡\_h(A), and P\_h(A) ≥ ϑ costs only M^{c\_\*} ≤ M^{ε₅/8}. With r^{−64(d+3)} ≤ M^{ε₅/10} the sum of the exponents is \<ε₅. The range ρ ≥ τ^{1/6}=M^{−1} of Proposition 6.1 is exactly what (7.1) needs, and 6K′ ≤ 18K ≤ 9N₀.

*Masses.* μ(D₁), μ(D₁′), 𝔪(𝖥) are ≥ M^{−2ϖ} ≥ ϱ^{6ϖ}, better than the stated ϱ^{10ϖ}. In (i) one uses |l′(y′)| ≥ cr^{−u} and the covering of D₁′ by balls of mass ≤ Cr^{(n−v)δ}. In (iii) the bound is C(M^{−3/4}+τ)+O(T^{−3}) ≤ ϱ^{1/2}.

*Dependence on the group.* k, ε₅, ε₆, c\_\*, K, N₀ depend only on d, β, ϖ. The constants C, c, C₀ and the threshold for T depend on Γ and N₀. Nothing depends on the prescribed functions.

### (g) See Section 6.

## 4. On what the constants depend

| Statement | Exponents and integers | Constants and thresholds |
|---|---|---|
| Proposition 6.1 | ϰ: d, β | C, "T large": Γ, N₀; not x, y, t, ρ |
| (A4) | a: d | c: d |
| Proposition 7.1 | s, ε₄: d, ϰ, ε₀ | ς₀: also C₀ |
| Lemma 7.2 | none | 3 |
| Lemma 7.3 | s′: d, s | C₈: d |
| Lemma 7.4 | k₁, ε₅, ε₆: d, ϰ, ε₁ | M₀: also C₀, k |
| Lemma 7.5 | none | C′: d and the bounds C of the data |
| (7.9), (7.10) | none | C(d) |
| Lemma 7.6 | ℓ, e₀, ε₅: d, ϰ, ε′ | M₀: also C₀ |
| Theorem 2 | k, ε₅, ε₆: d, ϰ, ϖ, ε | M₀: also C₀ |
| Section 8, Proposition 8.1 | k, ε₅, ε₆, c\_\*, K, N₀: d, β, ϖ | C, C₀, "T large": Γ, N₀; not the functions |

No constant is used before it is chosen. The only sentence in my part that says more than is shown is the one in F1.

## 5. Second derivations

### 5.1 Lemma 7.6 by difference operators

This proof needs (7.9), but neither (7.10) nor a regular subset nor maximal bodies. The numbers are those of the paper: ε₃=ε′/(4d+4), ℓ=⌈(d+1)/ε₃⌉; what is needed is 2^ℓe₀ ≤ ϰε₃ (so e₀ ≤ ε₃) and ε₅ ≤ ϰε₃.

*Choice.* Let x\_j⁰, x\_j¹ (1 ≤ j ≤ ℓ) be independent, x\_j⁰ and x\_j¹ with the law of X\_j. By ℓ steps of Cauchy–Schwarz, all 2^ℓ sequences (x₁^{ν₁},…,x\_ℓ^{ν\_ℓ}) satisfy (7.11) with probability ≥ ς^{2^ℓe₀} ≥ ς^{ϰε₃}. By (7.1) the probability that |‖x\_j⁰‖−‖x\_j¹‖| ≤ ρ₁:=ς^{3ε₃} for some j is ≤ ℓς^{3ϰε₃−ε₅} ≤ ℓς^{2ϰε₃}. So with probability ≥ ½ς^{ϰε₃} ≥ ς^{ε′} the first event occurs and the second one does not. We fix such values.

*Algebra.* Let W=x₁⁰⋯x\_ℓ⁰, Y\_j=x\_{j+1}⁰⋯x\_ℓ⁰ and h\_j=Y\_j^{−1}(x\_j⁰)^{−1}x\_j¹Y\_j∈CO(d). For S⊂{1,…,ℓ} the product with x\_j¹ for j∈S and x\_j⁰ for j∉S is W∏\_{j∈S}h\_j, where the indices increase from left to right. (One makes the changes one after the other, from left to right.) So |⟨ζ,W∏\_{j∈S}h\_ju⟩−𝖻(ζ,u)| ≤ ς^{1−e₀} for all S, ζ∈B, u∈B̃. We expand ∏\_{j∈S}(1−h\_j). For S ≠ ∅ the signs add up to 0, and 𝖻 cancels:

(\*) |⟨ζ,W∏\_{j∈S}(1−h\_j)u⟩| ≤ 2^ℓς^{1−e₀} for S ≠ ∅, ζ∈B, u∈B̃.

*Bodies.* Let 𝒦\_ℓ=B̃ and 𝒦\_{j−1}=conv(𝒦\_j ∪ (1−h\_j)𝒦\_j) for j=ℓ,…,1. These are symmetric convex bodies, B̃=𝒦\_ℓ⊂…⊂𝒦₀⊂B(0,C), with volumes in [cς^d,C]. As ℓε₃ ≥ d+1, there is j with |𝒦\_{j−1}| ≤ ς^{−ε₃}|𝒦\_j|. As |(1−h\_j)z| ≥ |1−‖h\_j‖||z| ≥ (ρ₁/C₀)|z|, the body (1−h\_j)𝒦\_j⊂𝒦\_{j−1} has volume ≥ (ρ₁/C₀)^d|𝒦\_j| ≥ cς^{3dε₃+ε₃}|𝒦\_{j−1}|. By (7.9)

B̃⊂𝒦\_{j−1}⊂Cς^{−(3d+1)ε₃}(1−h\_j)𝒦\_j.

*End.* By construction (1−h\_j)𝒦\_j is the convex hull of the sets ∏\_{m∈S}(1−h\_m)B̃ with min S=j. So (\*) gives |⟨ζ,Wz⟩| ≤ 2^ℓς^{1−e₀} for z∈(1−h\_j)𝒦\_j, and therefore |⟨ζ,Wu⟩| ≤ Cς^{1−e₀−(3d+1)ε₃} ≤ ς^{1−ε′} for ζ∈B, u∈B̃. W has the law of X₁⋯X\_ℓ. ∎

### 5.2 The end of the proof of Proposition 6.1 without a determinant

Suppose that there is a configuration as in Step 2, and let A\_ij (0 ≤ i\<L₀, 1 ≤ j ≤ L₀) be as in the text, with the bounds (C), (D), (E). The matrix (A\_ij) has rank ≤ d+2\<L₀, because its rows are multiples of the rows of (M\_ij−M\_i0), and the columns of this matrix are combinations of columns of (M\_ij). So there is x ≠ 0 with Σ\_jA\_ijx\_j=0 for all i. Let Ξ\_j=ς^{2(L₀−j)}|x\_j|, and let J be an index for which ρ^{−3a₂j}Ξ\_j is maximal. Then Ξ\_J>0 and Ξ\_j ≤ ρ^{3a₂(j−J)}Ξ\_J for all j. We look at the row i=J−1.
- The term with j=J is ≥ cρ^{2a₂}Ξ\_J, by (E).
- The terms with j>J are ≤ CΞ\_j ≤ Cρ^{3a₂}Ξ\_J, by (D).
- For j\<J we have 1 ≤ j ≤ i, and (C) gives ≤ Cρ^{1−2a₂}ς^{−2(J−j−1)}Ξ\_j ≤ Cρ^{1+6a₂−11a₂(J−j)}Ξ\_J. As J−j ≤ L₀−1 and 11a₂L₀=11/64, the exponent is ≥ 1+17a₂−11/64>53/64>2a₂.

So for small ρ the term with j=J is larger than the sum of the others, a contradiction. ∎

This uses the numbers of the text and confirms the exponents: every loss is a multiple of a₂=1/(64L₀), and the gain is ρ¹ from (6.2).

### 5.3 (8.3) by two applications of Cauchy–Schwarz

Up to O(M^{−5}), I\_𝐦=∬αβe^{iM⟨ξ(y′),H𝗎(x)⟩}dμdμ with |α| ≤ 1\_{Y\_A}, |β| ≤ 1\_{X\_A}. Cauchy–Schwarz in y′ gives |I\_𝐦|² ≤ μ(Y\_A)∬\_{X\_A²}|∫\_{Y\_A}e^{iM⟨ξ(y′),H(𝗎(x)−𝗎(x₁))⟩}dμ(y′)|dμ(x)dμ(x₁). Cauchy–Schwarz in (x,x₁) gives |I\_𝐦|⁴ ≤ μ(Y\_A)²μ(X\_A)²·μ(Y\_A)²μ(X\_A)²𝒥\_H. This is (8.3) without operators.

## 6. Attempts to break Theorem 2

None of them succeeded.

1. *Atoms.* If ν or ν′ has an atom of mass ≥ M^{−ϖ}, the conclusion is trivial.
2. *Scalar matrices X\_j=t\_jI.* If 𝒥 is not small, many pairs (ξ,u) are almost orthogonal, and Theorem 2 says that many almost-incidences of points and hyperplanes come from two large sets that are orthogonal to each other. In the exact form this is true: *if ν×ν′{⟨ξ,u⟩=0} ≥ α, there is a subspace L with ν(L) ≥ α/8 and ν′(L^⊥) ≥ cα^{2d+1}.* (Take L spanned by 2d independent points of law ν. For at least α/2 of the u the hyperplane u^⊥ has ν-mass ≥ α/2. If all 2d points lie in u^⊥, then, as long as ν(L)\<α/8, each new point increases dim L with conditional probability ≥ ¾, and this can happen at most d times.) The loss is a power that depends on d, as in the theorem.
3. *Matrices in a proper subalgebra.* Block matrices with ν and ν′ in different blocks: 𝒥=1, and E, E′ may be everything.
4. *A subalgebra plus noise.* X\_j=t\_j(I+M^{−a}A), A skew with A²=−I, ν and ν′ on two orthogonal lines: the phase is ≈ kM^{1−a}t₁⋯t\_k⟨ξ,Au⟩, and it oscillates, unless M^{−a} is so small that (7.2) holds. X\_j=x\_j+iM^{−1/2} in ℂ=ℝ², ν on ℝ, ν′ on iℝ: for k=1 the form is constant, of size M^{−1/2}, 𝒥=1, and (7.2) fails; for k ≥ 2 the form depends on the x\_j and oscillates. So k ≥ 2 is needed, in agreement with the theorem.
5. *Rotations in a subgroup.* For a finite group one fixes the values of the rotations by the pigeonhole principle and is back at no. 2. A rotation by π/2 that occurs with a fixed probability p\<1, ν=ν′ on one line, shows that "with probability ≥ M^{−ϖ}" cannot be replaced by "with probability close to 1".
6. *One random matrix, all other factors fixed; a single matrix.* Excluded by (7.1), which is required for every j. It is necessary: with only one random factor, that of the example, 𝒥=1 and (7.2) fails.
7. *Similarities.* 1+is in ℂ (d=2): constant real part for k=1, 1−s₁s₂ for k=2. 1+is, 1+js′, 1+ks″ in the quaternions (d=4): constant real part for two factors, 1−ss′s″ for three. The example of the paper has d−1 factors.
8. *How many factors can such an example have?* In the exact form at most d−1. Suppose that ⟨ζ,x₁⋯x\_ku⟩=b ≠ 0 for all values x\_j of X\_j, and that every ‖X\_j‖ has two different values. With h\_j as in 5.1, V\_k=ℝu and V\_{j−1}=V\_j+(1−h\_j)V\_j. If V\_{j−1}=V\_j for some j, then (1−h\_j)V\_j=V\_j∋u, because 1−h\_j is invertible, and the exact form of (\*) gives b=0. So the dimensions grow, k+1 ≤ d, and the example of the paper, with k=d−1, is optimal.
9. *Arithmetic structure.* X\_j∈1+n^{−1}{0,…,n}, ν and ν′ on N^{−1}ℤ∩[0,1] with N slightly larger than M^ϖ, M=2πN²n^{k₀}. For k ≤ k₀ there is no oscillation at all, 𝒥=1, and (7.2) fails. But (7.1) at ρ=1/M requires 1/n ≤ CM^{ε₅−ϰ}, hence k₀ ≤ 1/(ϰ−ε₅)+o(1). So k has to be at least about 1/ϰ, and the theorem allows this.
10. *Brute force* (floating point, `check3`): scalars for d=1,2 and similarities for d=2 with ℓ=3, M=10³. Whenever X₁X₂X₃ stays near one fixed form with noticeable probability, the form is itself small on the boxes with noticeable probability, as Lemma 7.6 says. This is not a proof of anything.

## 7. Comparison with the public notes and their audits

I read them only after Sections 1 to 6 of this report were clear to me. Theorem 2 and Lemmas 7.4, 7.5 are Theorem 2.1 and Lemmas 2.2, 2.3 of `NOTE-GAP-EVEN-DIMENSIONS.md`. Lemma 7.6 has the proof of `AUDIT-A-GAP-EVEN-DIMENSIONS.md`, 4.2. Proposition 7.1 is Proposition 3.1 of `NOTE-ODD-DIMENSIONS.md`. Proposition 6.1 is Proposition 3 of `NOTE-SPHERES-OF-HALF-DIMENSION.md` with the determinant from the audit A of that note. For Section 8 see "Independence" above. So these arrangements existed in the audits, but the text of the paper is new.

The old findings that concern my part are repaired in the paper: the constant C₀′(C₀,k) in the proof of Theorem 2; "up to a factor M^ε" after the theorem; the Borel subset 𝒢 in Proposition 7.1; "since 2^j\<4/c\_n"; the choice of ζ, ζ′ that makes the three events independent. The only one that was lost is "ϰ=½" in the example (F1). There is no contradiction between those reports and mine.

## 8. Interface with the other sections

- Section 11.2 chooses ϖ and the other numbers in (11.1) from d and β only, then k, ε₅, ε₆ (with ε=¼), then c\_\*, then K and N₀=10⁴kK. This satisfies N₀ ≥ 100kK, K ≥ 10³(d+3)/ε₅ and N₀ ≥ 1/β. No circle.
- "Range" in Section 4.3 refers to letters only. The point y belongs to the coordinate (y,l), and windows have u ≥ 1. So the compatibility of the k+2 sets is used correctly.
- The prescribed functions of Sections 13 to 15 have ranges of length ≤ 2L ≤ K/50, and the gaps between the k+2 sets have length ≥ 6K′. So each such range meets at most one of the sets, for every splitting.
- Later sections use the masses ϱ^{10ϖ} and the error ϱ^{1/2} exactly as Proposition 8.1 states them.
- Section 5 needs that 𝒬 is admissible; 8.1 shows this for compatible ranges.

## 9. Readability

An expert can read Sections 6 to 8. The proofs are complete, and I did not need the notes in order to follow them. Two remarks.
- Section 7 has no plan. A reader learns only on the last page how Proposition 7.1 and Lemmas 7.4 to 7.6 are put together. I suggest one paragraph after line 672.
- The proof of Lemma 7.6 is the densest passage. It is complete. The proof in 5.1 is shorter and may be used or mentioned; no change is required.

I found no superfluous passage in my part.

## 10. Checks and files

All programs are my own; they are in `checks/paper-gap-above-obstruction-2/`, with their outputs. Numerical evidence is not proof.
- `check1_exponents.py`: exact rational arithmetic; all exponents and numerical constants of Sections 6 (d ≤ 300), 7 and 8 and of Section 5 of this report. No failure.
- `check2_matrix.py`: 6000 digits, generic words, d=1,2,3: identity (A), rank ≤ d+2, sizes (B), (D), (E). All confirmed. The bound (C) is violated by factors >10^{390} for generic words. It has to be so: (C) uses that the sequences lie in 𝒯, and the proof shows that they cannot all do so.
- `check3_lemma76.py`: the identities in 5.1 (relative error ≤ 2.2·10^{−15}); brute force for no. 10 of Section 6.
- `check4_example.py`: the example after Theorem 2 for d=2,…,7, and F1.
- `LOG.md`: results.
- `SECOND-READER-SECTION-8.md`: report of the second reader on Section 8.

## 11. What I did not check

- The proofs of the quoted theorems. I compared the statements with the arXiv versions that the bibliography names; the published versions and the book [TV06] were not available to me in open sources.
- Sections 2 to 5 and 9 to 15 with the same care as my part: there were two passes line by line, without attempts to break them and without computer checks. They missed the point of Section 12. The statements of Sections 1 and 16 about other papers and about the other notes I did not compare with the sources, except what belongs to my part.
- For 2 ≤ d ≤ 4 Corollary 1 rests on other texts of the collection that are not refereed. The paper says so.
- I made no search of the literature.

## 12. Version 2 of the paper

I read version 2 (45 pages, with a list of the changes) after the verdicts of Section 1 on my part were fixed. It exists in two forms that differ only in the sentences on short sums in line 225 (sha256 of the .tex: d8caa9c1… and febe5d27…). Line numbers in this section refer to version 2.

*What I missed in version 1.* In line 343 of version 1, 𝓑₀ is the ball with the same centre and twice the radius of a ball that contains Λ and all p\_γ, q\_γ. So 𝓑₀ depends on Γ. In the items (d), (e), (f), (h) of Lemma 9.5 the compact sets Ξ contain points of 𝓑₀. Łojasiewicz's inequality then gives a number 𝖭 that could depend on 𝓑₀, hence on Γ, and 𝖭 enters the choice of the exponents, hence ε(d,α\_\*) in Theorem 1. So version 1 does not prove that ε is independent of the group. Auditors A, C and D found this, and I did not. *The repair in version 2 is complete:* a similarity of ℝ^d extends to an isometry of ℍ^{d+1} that fixes ∞. After a conjugation with it all p\_γ, q\_γ and Λ lie in {|x| ≤ ½}, and 𝓑₀ is the closed unit ball. The poles of R(s) and the numbers α\_j(Γ) do not change, and λ\_γ ≤ C remains true. I went through the proof of Lemma 9.5 in version 2 with this in mind: every Ξ consists of Grassmannians and of points of the unit ball, so there are finitely many triples (Ξ,f,g) for every d, and 𝖭 and C depend only on d. I call this a minor fix and not a gap, because the statement is true and one normalisation, which changes nothing else, is enough.

*Sections 6 to 8 are not affected.* The exponents in Proposition 6.1 and in Section 8 are explicit. Those in Section 7 come from (Q1) and from Łojasiewicz's inequality for the finitely many algebras of (A1), so they depend only on d and on the numbers that are named. The ball 𝓑₀ enters only through C₀, C and the thresholds for M and T.

*Changes in Sections 6 to 8.* I compared the two versions word by word. F1, F2, F3, F4, F6 and the plan of the proof of Theorem 2 are taken over. All changes in these sections are correct. The list of the uses of (3.3) and (3.4) in line 1695 is correct and complete; my text in F6 was incomplete, because (3.3) is also used in Step 0 of Proposition 12.1 and for (Z2). F5 is done in both forms.

*F7 is not in version 2*, because version 2 was made with an earlier state of this report. The two places are the lines 951 and 1005. The proof of Proposition 8.1 does not depend on it, but the sentence in line 1005, taken literally, contradicts (ii).

*Sentences outside my part.* I read the other new sentences once. Checked by hand and correct: the normalisation in line 343; that the three items of Lemma 9.4 follow from dim B^⊥=d−p ≤ 2p+1 (in each case two subspaces of dimension p+1 that are orthogonal to each other would lie in one definite space B^⊥ or B₁^⊥); that "linked" is topological linking only for d=2p+1; the geometric picture of the types (1,0) and (0,p) in Section 13 (at most two common points); the sentences on short sums in line 225, compared with the statements (not with the proofs) of the two notes. One word could be added there: Corollary 2 of `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md` is stated for *torsion-free* convex cocompact Fuchsian groups.

*The other reports.* After all this I looked up what the reports of auditors A, C and D say about Sections 6 to 8 and about 𝓑₀, and nothing else. As readers they found no error in Sections 6 to 8. Auditor A, who according to version 2 had no part in the derivations on which Section 8 is based, gives VALID for Propositions 6.1, 7.1, 8.1, Theorem 2 and Lemmas 7.2 to 7.6. There is no contradiction with this report. (Auditor D calls the example after Theorem 2 right. This is true for ϰ ≤ ½; F1 is about ϰ > ½.)
