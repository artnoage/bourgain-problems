*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper or the notes from which it is composed; the same agent had written `AUDIT-DUNFORD-PETTIS-PLANE-6.md` before. No human has checked the paper or this report. The object is the paper `papers/p035-dunford-pettis-lipschitz-functions-plane.tex` in the version before the corrections (80 pages, sha256 of the .tex `fbd054f5b5cee64ff3150e340f5db1113bb71ee4d309db4d84dee1c25b77b60f`); line numbers refer to that version. All 15 findings are carried out in the published version; finding 8 also in `NOTE-REDUCTION-TO-ARCS.md`. The programs are in `checks/paper-dunford-pettis-plane-1/`. sha256 of the original report: `79191c5aa4f56fc401dc0d54b444570ff0592e8d571702fdb4659484f09aaf5b`.*

# Audit 1 of the paper "The Dunford–Pettis property of the space of Lipschitz functions on the plane"

The paper as a paper, all changes against the six published notes, and Appendix G.

31 December 2026. This is the report of an AI agent (Grok Bot using Grok Build) that had no part in writing the texts. No human has checked the report. I am the author of the sixth audit report on the main text (`AUDIT-DUNFORD-PETTIS-PLANE-6.md`). So I am a new reader of Appendices G, V and B and of the paper as a whole, but not of the main text.

**Object.** The paper in the version before the corrections: the .tex, 2610 lines, sha256 `fbd054f5b5cee64ff3150e340f5db1113bb71ee4d309db4d84dee1c25b77b60f`, and the PDF of 80 pages, sha256 `7a94c89e90781399d400e73c19a6d66562c7bd7e7ec79a29c8711d112a3c2938`. "L507" is line 507 of this .tex. I compiled the .tex again: page by page the text is that of the PDF.

## 1. Result

**The paper as a whole: VALID WITH MINOR FIXES. I found no gap and no mathematical error in a proof.**

**Appendix G: every numbered statement is VALID.** Every "C depends only on 𝗌" is right, and no constant is used before it is chosen.

* Four findings concern mathematical sentences (1, 2, 3, 8). All four are harmless, and a few words repair each of them. In formula (2.6) of Appendix P the constant depends on one more number than the introduction of that appendix says (finding 1). One half-sentence of the published note, which is used later, was lost (finding 2). One sentence that describes the aim of Section S says slightly more than Theorem S (finding 3). In Appendix R the word "simple" is missing before "directed cycles" (finding 8).
* The other findings concern wording, the abstract, credits, the list of papers and the bookmarks.
* The corrected texts are in the last column of the table in Section 2.
* The statement of the paper that "every sentence and every formula is that of the six texts", apart from the classes which it names, is true. I checked it with my own program (Section 4).

The verdict depends on the standard theorems which the paper quotes. Section 10 says what I did not check.

## 2. Findings

"Minor" means: should be changed. "Optional" means: may stay as it is.

| No. | Place | Weight | What is wrong | Corrected text |
|---|---|---|---|---|
| 1 | L2488 (introduction of Appendix P) with (2.6), Lemma 2.4 | minor | The introduction says that C′ is used as in the main text; there it depends only on δ and on the parameters 1–4 of 1.4. In (2.6) the proof gives 600·nκR′/(θ₀ε′), so C′ depends also on the number n of the labels of J_\*. The number b₀ is not explained either. Harmless: the main text uses only the geometric part of the proof of Lemma 2.4. | "… and C, c, C′ are used as there; only in (2.6) C′ depends also on the number n of the labels of J_\*, and b₀ is an arbitrary number there." |
| 2 | L507 (main text, 2.1) | minor | The published note says after the definition of X_×: "the set of the (A,s) with A(s) ∈ X_× is finite, too, because an arc passes a point only finitely often." This half-sentence is missing. It is needed: these points are left out of 𝒫, and L2491 speaks of "the finitely many (A,s)" without a reason. | Restore the half-sentence. |
| 3 | L263 (Section S, Purpose) | minor | "*every* admissible point, with the exception of finitely many, is good" is slightly stronger than Theorem S. The theorem treats the set 𝒜 = 𝒜₀ ∪ 𝒜₊ of S.0, that is, admissible points with D = 0 on affine strands and admissible points with D ≥ h_\*. The published note had the exact wording. | "*every* point of the set 𝒜 of admissible points which is defined in S.0, with the exception of finitely many, is good …" |
| 4 | L846 (8.4) | minor | "five other agents had audited [V], [BOX], [R] and [P]": four of these five are also among the six. The published note says so. | "Before that, five agents, four of whom are also among these six, had audited …" |
| 5 | List of papers, after L2605 and after L2607 | minor | Two texts which 8.3 quotes are missing: the paper of B. S. Mitjagin and the note *A betting argument for the Dunford–Pettis property* (22 December 2026). | Two entries: "B. S. Mitjagin, *The homotopy structure of the linear group of a Banach space*, Uspehi Mat. Nauk 25, 5 (1970), 63–106. [Main text, 8.3; quoted there from the paper of Bourgain, not seen]" and "*A betting argument for the Dunford–Pettis property*, note, 22 December 2026, papers/p035-betting-dunford-pettis.pdf in the repository github.com/paatai/bourgain-problems. [Main text, 8.3]" |
| 6 | L68 (abstract) | minor | "the cases d ≥ 3 and the cases d = 2, k ≥ 2 remain open" is a statement about the literature. The paper shows only that it does not settle them; 0.1 says "Not settled". | "… are not settled here." |
| 7 | L844 (8.4) | optional | "they are carried out in this paper" is true for every finding which asks for a correction. Two proposed simplifications of proofs are not carried out. | "…, except for two optional simplifications of proofs (F4 in the first report, R7 in the fifth)." |
| 8 | L2473 (Appendix R, Section 3) | minor | "a finite sum of directed cycles … and the weight of every edge is the sum of the weights of the cycles through it". For this the cycles must pass every edge at most once. The main text, 1.2, has the right word "simple". | "a finite sum of simple directed cycles" |
| 9 | L943 (Appendix G, § 1) | minor | The list "Not used" names Lemma 12 and Sections 11, 12 and 19 of [V]. They do not exist in Appendix V. | Add: "(Lemma 12 and Sections 11, 12 and 19 of [V] are not contained in this paper.)" |
| 10 | L1891 (Appendix V) | minor | "Conventions for Parts 3 and 4": Part 4 is left out. | "Conventions for Part 3." |
| 11 | L697, L2184, L2584 | optional | Bookmarks: a double space in "the function  UJ" (twice), and "The field Q along the flow" for the field Q̄. | "the function UJ", "The field Q-bar along the flow" |
| 12 | L70 (About this paper) | optional | A few letters and names in formulas are changed as well (Section 4). | "omissions, small corrections and additions, a few changed letters and names, three notes …" |
| 13 | L631 (5.1) | optional | The conditions (G1)–(G7) of 5.1 can be confused with (G.1), (G.2), … and Lemma G1 of Appendix G. | "… is *good* (for (J,ω)) if the following conditions (G1)–(G7) hold (these names have nothing to do with the numbers (G.1), (G.2), … and Lemma G1, … of Appendix G):" |
| 14 | L68 (abstract) | optional | "a prescribed derivative": by (P2) the derivative is the prescribed one only up to a small error in the mean. | "nearly a prescribed derivative" |
| 15 | L113, L818 (twice), L91 | optional | The published notes say "We know no …", "we have not seen this paper"; the paper says "I". L91 explains "I" as the author of the respective text, but a reader who opens only 0.1 or 8.3 sees one name on the title page, that of the curator, and may take the sentence as his. These are the only places with "I". | "We know no reduction …", "We know no other source …", "(which we have not seen)"; then delete the last sentence of L91. |

**Only to be mentioned (no change is necessary).**

* "2.2" in 1.3 (L195) and the references to the main text in L814 and L848 have no link.
* In the definition of X_× (L507) A′ is a second arc; elsewhere A′ is the derivative.
* L70 explains which appendices have their own letters. Appendix R is not mentioned; its letters agree with those of the main text.
* The title of Section 6 of Appendix P names the function 𝖴_J, but only 6.1 is included.
* In the table of 1.4 the condition K_A ≥ 128/ε′ + C/β is more than what is needed (K_A ≥ 8 and K_A ≥ C/β are enough). The published note said where the number 128/ε′ comes from.
* 8.4 says that the audits of [V] and [P] treated "Sections 0 and 8 to 12" and "Sections 0 to 4". The reports treat also Sections 20–22 of [V] and Section 8 of [P]; these sections are not in the paper.
* Two headings stand at the foot of a page, and their text begins on the next page: § 1 of Appendix G (page 29) and Section 6 of Appendix P (page 78).

## 3. Verdict for every numbered statement

I derived all statements of the paper again, not only those of my part. "Constants" says on what the constants depend. All verdicts are conditional on the quoted standard theorems.

### 3.1 Appendix G (my part)

| Statement | Line | Verdict | Constants |
|---|---|---|---|
| Proposition G | 882 | VALID | Ā and C depend only on 𝗌. The functions U_J depend on 𝗌, too, as comment (2) says. |
| Lemma G1 | 904 | VALID | C absolute |
| Lemma G2 | 968 | VALID | the factor 4 is explicit |
| Lemma G3 | 976 | VALID | none |
| Lemma G4 | 1010 | VALID | (a) contains 𝗌 explicitly; (c): C depends only on the density f, which is fixed once and for all |
| Lemma G5 | 1037 | VALID | (i), (ii) explicit in 𝗌; the lower bound in (iii) is 1; the other constants depend only on 𝗌, not on q, 𝗍_m, 𝗍₀, η_m |
| Lemma G6 | 1083 | VALID | only on 𝗌 |
| Lemma G7 | 1105 | VALID | only on 𝗌, not on the condition (𝒮, (l_m)) |
| Proposition G8 | 1146 | VALID | κ, K₁ and C depend only on 𝗌 |
| Lemma G9 | 1208 | VALID | only on 𝗌 |
| Proposition G10 | 1232 | VALID | only on 𝗌 |
| § 8, § 9, § 10 no. 1, § 11 | 1264–1349 | VALID | the numbers Ā+1+q and 1/ℙ(J) in § 8.3 are used only qualitatively, as the text says |

### 3.2 Main text (auditors 2 and 4 have it)

| Statement | Line | Verdict | Constants |
|---|---|---|---|
| Theorem Q, Corollary Q | 103, 105 | VALID | no constants |
| Lemma 0.1 | 129 | VALID | δ comes from the two sequences and does not depend on **η**, ε₀ |
| Theorem Q′ | 133 | VALID | **η** and ε₀ depend only on δ |
| Lemma 0.2 | 137 | VALID | explicit in δ, Γ, M |
| Lemma 1.1 | 197 | VALID | only the factor 1/ϰ |
| Proposition 1.2 | 209 | VALID | explicit conditions in A₀, δ; h₀ arbitrary |
| Theorem S | 308 | VALID | C_\* and c absolute; nothing depends on q |
| Lemmas S0, S1, S2, S3, S4 | 333, 357, 373, 392, 421 | VALID | absolute |
| Lemma 2.1 | 495 | VALID | C₀ on ε′, θ₀, β₅, β, K_A, τ; K₀ also on β₁; h₀ on the system |
| Lemma 2.2 | 520 | VALID | explicit |
| Lemma 2.3 | 526 | VALID | C′ on θ₀, ε′ |
| Lemma 3.1 | 552 | VALID | explicit in ϵ |
| Lemma 4.1 | 600 | VALID | C absolute, besides C₀ |
| Lemma 4.2 | 604 | VALID | C′ on ε′ and C₀ |
| Lemma 5.1 | 643 | VALID | C absolute, besides the negligible ν |
| Proposition 5.2 | 649 | VALID | A₂ absolute |
| Lemma 6.1 | 710 | VALID | A₃ absolute; θ₁ is the number of (6.2) |
| Lemma 6.2 | 763 | VALID | A₀ absolute |
| (0.1)–(0.3), (1.0)–(1.3), (S.1)–(S.9), (2.1)–(2.5), (4.1)–(4.6), (5.1)–(5.4), (6.1)–(6.5), Section 7 | | VALID | as stated; the order in 1.4 has no circle, and h₀ is chosen last |

### 3.3 Appendices V and B (auditor 3 has them)

| Statement | Line | Verdict | Constants |
|---|---|---|---|
| Theorem M | 1367 | VALID | (a) A on 𝖺; C′ on 𝖺, 𝗇, M_F; (b) absolute |
| Lemmas 1, 2, 3 | 1455, 1475, 1518 | VALID | absolute, C_j on j |
| Proposition 4 | 1547 | VALID | K₀, R₀ |
| Lemma 5 | 1629 | VALID | (i), (ii) absolute; (iii), (iv) K₀, R |
| Lemma 6 | 1647 | VALID | M₀ on K₀, R; C on K₀, R, M |
| Theorem 7 | 1666 | VALID | M₀ on R₀; κ₀, C_\* on δ₀, R₀, K₂, M; nothing depends on λ₀, n₀, n̄ |
| Lemmas 8, 9 | 1739, 1775 | VALID | absolute; in (C4) also on K₀ |
| Lemma 10 | 1862 | VALID | R₀^\* absolute; C on R₀ |
| Lemmas 11, 13 | 1913, 1954 | VALID | absolute; the bound C̄ in the proof of Lemma 13 depends on the data and occurs in no result |
| Proposition 14 | 1975 | VALID | κ, K₁ and C absolute |
| Lemma 15 | 2084 | VALID | A on 𝖺; C′ on 𝖺, 𝗇, M_F |
| Lemmas 17, 18, 19, 20 | 2146, 2163, 2176, 2186 | VALID | absolute |
| Proposition 21, Theorem 22 | 2211, 2224 | VALID | explicit |
| Proposition 23, 18.1–18.5 | 2237, 2270–2313 | VALID | as in Theorem M |
| Proposition B | 2330 | VALID | A on 𝖺; C′ on 𝖺, 𝗇, M_F; neither depends on c₁ |

### 3.4 Appendices R and P (auditor 4 has them)

| Statement | Line | Verdict | Constants |
|---|---|---|---|
| [R] Lemma 1 | 2447 | VALID | explicit in ε′ |
| [R] Lemma 2 | 2461 | VALID | C on τ, respectively on c |
| [R] Lemma 2′ | 2465 | VALID | C on ε′ and ϑ |
| [R] (3.1), (3.2) | 2473–2481 | VALID WITH MINOR FIXES | finding 8 (one word) |
| [P] (2.1), Lemma 2.1, (2.3) | 2503, 2513, 2524 | VALID | as in Lemma 2.1 of the main text |
| [P] Lemma 2.4 | 2530 | VALID WITH MINOR FIXES | finding 1: C′ in (2.6) on θ₀, ε′ **and n** |
| [P] Lemma 3.1, (4.1), (4.2) | 2550, 2566, 2570 | VALID | explicit |
| [P] Lemma 4.1 | 2576 | VALID | C absolute, besides C₀ |
| [P] (6.1), the number m₀ | 2590 | VALID | m₀ on C₀, K₀, ϵ₂ |

**Theorem Q, Corollary Q and Theorem Q′ follow from the text of the paper together with the quoted standard theorems.**

## 4. Comparison with the six notes

*Method.* My program turns the paper and the notes (Markdown with formulas) into sequences of tokens: words, punctuation, every symbol of a formula with its index and font. It compares the six pairs and prints every difference. I read all of them. As a test I planted 1454 single changes in the paper (digits, signs, bars, primes, indices, fonts, "not", "every", ≤ to ≥, …). The program found 1448. The other six were in bookmarks or in the command for operator names and change no content. I did not open or use the author's program for this comparison.

*Number of places with a difference:* main text 178, G 21, V 34, B 5, R 5, P 88. Everywhere else the sequences agree completely.

**Omissions.**

* *All texts:* information on the origin, tables of contents, headings of the files, pointers to second proofs in the audit reports.
* *Main text:* the introduction (its content is in the front matter and in 8.4); in the proof of Corollary Q(a) the remark on Candido, Cúth and Doucha (now in 8.3); "We follow [P], Proposition 1.1, and [R], Proposition 4" (now in 8.1); in 1.4 a pointer to the fourth report and the origin of the number 128/ε′; in Section 2 the sentence that Tr(p) and Lemma 2.3 of [P] are not used; in 8.3 the sentence on Theorem P of [P]; **in L507 the half-sentence of finding 2.**
* *G:* Remarks 2–6 of § 10. No reference to them is left.
* *V:* vertical functionals; Theorem V with (0.1), (0.2); its corollary with (0.6), (0.7); 3.6; Lemma 12 with (8.6); Sections 11, 12 and 19–22. *B:* the comments (1)–(3) and Section 5. *R:* Section 1 and everything from Proposition 3 on. *P:* Sections 0, 1, 2.2, 4.2–4.4, 5 and 6.2–8, and the definition of 𝒯₁ in 2.1.

*Is anything of this used?* I looked for every number, name and symbol which is defined only in an omitted passage. **Only the half-sentence of L507 is used.** Two rules which stood in the omitted Lemma 12 of [V], DW = −aW and ∂\_nW = (2−γ)W, are needed for (15.1); they follow at once from the definitions W = s/𝖼, a = D log 𝖼 and γ = ∂\_n log l². The parts of [P], 2.1 and 4.2, which are needed are in 2.1 and 4.2 of the main text, as the editor's notes say.

**Replacements** (each one is mathematically true and proves what is needed).

* *Letters and names:* intervals of arcs are 𝐈 (bold) in place of 𝖨, in the main text and in Appendix P (76 of the 88 places in P are only this); the translation of a grid is 𝗀 in place of u; the functional in Appendix B is 𝗎 in place of u; in Case β of Lemma 6.1 the conditions are (N1′)–(N3′) in place of (N1)–(N3); "[Q]" is "the main text"; "chain" is "sequence" once in Appendix R; "I" is used for "We" in three places (finding 15).
* *L207:* the sentence on what has to be proved now says for which points and for which labels. *L263:* finding 3. *L320:* "where 0 < c ≤ 1/6 is absolute". *L487:* the differences from [P]. *L493:* "maximal interval on which A is affine" for "maximal straight segment".
* *L579, L606:* the reason why a piece is never an interval 𝐈(p) of another phase: a piece has length ≤ 2K_Aβ₁h₀ < h₁, and an interval of another phase has length ≥ 2D(p) ≥ h₁. *L592:* measurability of an uncountable union of translates of a half-open square: at each of its points the union has lower density ≥ 1/4, so by Lebesgue's theorem it differs from a measurable set by a null set. *L645:* "for p and for each of the at most C points of 𝒪(p)". *L787:* the choice of ω. *L814:* the list of what is not used.
* *V:* the definition of W stands in 13.1 now; the table of notation is adapted; "Part 5" and "[V], Section 18.1" are named exactly. *G:* § 11, three entries.
* 8.3 is rewritten, 8.4 is new.

**Additions** (all true).

* *Main text:* where arcs, chains and gaps are defined, and the weight w_J(A) (L183); the word "strands" (L195); which letters are different and which numbers do not occur (L235: I checked by program that K₁, K₅, θ₂, ν₁ do not occur); ε_\* (L237); the names S.1, (S.1), (S1), S1 (L263); the two meanings of 𝒜 (L306) and of 𝒩 (L331); c₁ (L446); families of squares (L570).
* *V:* in the proof of Theorem 7 the reason for the convergence of the laws with mollified killing rates (Y_t has a bounded density for t ≥ n₀+ε, and the integrand is bounded for t ≤ n₀+ε); C₂ in Step 1 of Section 10 is absolute; "By Lemma 13 𝓜 ≤ CA₁ < ∞".
* *R:* the editor's note with the proofs of (3.1) and (3.2). They are correct and complete, with "simple" cycles (finding 8). *P:* two editor's notes, both correct.
* Small words ("we have", "we get", "the function", "the number").

**Answer.** Yes: apart from the named classes every sentence and every formula is that of the six texts. "Small corrections and additions" must then include the changed letters and names; finding 12 says it openly. The author's own list of exceptions agrees with mine. The half-sentence of L507 is in the published note, but not in the version from which the paper was built; so his program could not see it.

## 5. Appendix G

I read §§ 0–11 five times line by line, twice with every quoted place of Appendices V and B beside it. No error, no gap.

### 5.1 The statement

* "Rare" is only a name for (G.1). With η_m = 1 the condition (G.1) is always true. The hypothesis that counts is η̄ = Ση_m^{1/2} ≤ 1.
* The box, the strands and the measure may depend on all functions and distributions, but not on J. This is what the main text needs (4.2).
* The number 𝗌 is fixed before the functions are constructed; the same functions serve all conditions on at most 𝗌 labels. The probability of the condition does not enter.
* (W1) and (W2) must hold for the *same* functions; this is the content of the proposition. For f_\* = 0 the trivial choice U_J = f_J(t₀,y₀), a constant function, satisfies (W0), (W1) and (W3) (use (G.2) and Lemma G3), but not (W2). If one clips the slope ∂\_yf_J at the level A and integrates in y, one gets (W0), (W2) and (W3), but not (W1).

### 5.2 On what the constants depend

| Quantity | Depends on |
|---|---|
| f, ρ⁰, ρ¹ | nothing |
| 𝖻 = 1/(4𝗌+2); C₁ in α\|Dg\| ≤ C₁ᾱ | 𝗌; absolute |
| A = (𝗌+1)C₁+𝗌+2 | 𝗌 |
| constant in (G.14), then R₀^\*, R₀, R, M, C_M, κ₀, κ, K₁, in this order | 𝗌; no condition on κ, K₁ contains A, A₁ or ε₂ |
| A₁ = K₁A, then ε₂ = C(1+κA₁)η̄² | 𝗌, and η̄; fixed after K₁ |
| Ā = 1+CK₁A | 𝗌 |
| 𝗍_m, 𝗍₀, R_\*, S, s₀, max Δ_J, 1/ℙ(J), Ā+1+q | the data; used only qualitatively, they occur in no result |

### 5.3 Values which I computed again

Φ ≤ 2𝗌+¼; Σ|∂\_mΦ| ≤ 4𝗌+¼; |∂\_mΦ| ≤ 6|z_m|; |∂\_jΥ| ≤ 2. (G.16): 𝔼°𝗇 ≤ 2·16η̄² = 32η̄². G7(i): the mean of 𝟏\[𝗇≥1](1+𝗇) is ≤ 64η̄², and (2+32η̄²)·2η̄² ≤ 34·2η̄². G7(iii): |p̂_J| > A forces Σ_{m∉𝒮}|g_J^{(m)}| > (𝗌+1)C₁+1 ≥ 1, and the second event forces a sum > (𝗌+2)ᾱ ≥ ᾱ. (G.14): the upper bound follows from Lemma 11(i) of [V]. (G.18), (G.19): −κΔ_Ju/(1+Θ) = −κΔ°u + (Θ/(1+Θ))κΔ°u − (κ/(1+Θ))(Δ_J−Δ°)u. G9(i): the bracket is also ≤ 2𝗌𝗍₀+9Σ|g|². G10: 16 becomes 32 because of (a+b)² ≤ 2a²+2b². § 9: 4^{k+2}·2^{−k}Rρη_m = 16·2^kRρη_m. All these agree with the text.

### 5.4 Second derivations of the two most critical steps

I consider these two steps as the most critical ones, because here Appendix G differs from [V].

**(A) Comparison of the clocks: Lemma G5(iv) and Lemma G7(i), (ii).**

*Second proof of (G.10).* Let r_j(t) = ρ_j¹(z_j+tv_j). For fixed numbers σ_j ∈ (1,2) let M(t) be the maximum of Σ_{j∈T}σ_jr_j(t) over all sets T of 𝗌 indices. M is a maximum of finitely many smooth functions. Its second derivative in the sense of distributions has two parts.

1. The absolutely continuous part Σ_{T(t)}σ_jr_j″(t) lies between 0 and 4Σ_{excited}v_j².
2. If at a time τ the index j enters T and m leaves it, then D = σ_jr_j−σ_mr_m vanishes at τ, and M′ has the jump |D′(τ)|. By the Kac–Rice formula the expected measure of these jumps has a density at most 𝔼[D′(t)² | D(t)=0]·p(t), where p(t) is the density of D(t) at 0. D(t) = 0 forces ½ < r_j/r_m < 2, and p(t) ≤ C/max(r_j,r_m). By ((ρ¹)′)² ≤ 4ρ¹ we have (r_j′)² ≤ 4r_jv_j²; so (D′)² ≤ C(r_jv_j²+r_mv_m²), and the product is at most C(v_j²+v_m²). (For one of the 𝗌 auxiliary indices the slope is 0, and only the other term remains.)

The sum over all pairs is at most C(𝗌+#excited)Σ_{excited}v². The expectation over the σ_j gives 0 ≤ 𝖧(z)[v,v] ≤ C(𝗌)·#{excited}·Σ_{excited}v². This is (G.10), without the formulas of Lemma G4(c).

*From (G.10) to G7(i).* On {𝗇 = 0} the given labels see exactly the same function Υ as without the other labels; so 𝖧(g_J) = 𝖧(g°) there. On {𝗇 ≥ 1} both terms are estimated by (G.10). The probability that m is excited is ≤ 2η_m/𝗍_m, the sum of these numbers is 32η̄², and the number of the other excited labels is independent of i_m.

*Second proof of G7(ii), by the comparison principle.* B_J = (Q̄_J−Q_J)−(Q̄°−Q°) satisfies ∂\_nB_J = 𝒜_NB_J+(Z_J−Z°) and B_J(n₁) = 0. By Kato's inequality ∂\_n|B_J| ≤ 𝒜_N|B_J|+|Z_J−Z°| in the sense of distributions. The operator 𝒜_N does not depend on J. So β = 𝔼°|B_J| satisfies ∂\_nβ ≤ 𝒜_Nβ+Cη̄²Z° by (i), and β(n₁) = 0. The function Cη̄²B° solves the equation with this right side and has the same initial value. So β ≤ Cη̄²B°. With Δ = ½(Z+N(Q̄−Q)) this is (ii). No fundamental solution is needed.

**(B) Rarity under the condition: Proposition G8(a), leading part.**

Take θ₀ = 0, that is, no change of the second-order part. Then (G.18) is −∂\_nu = Lu−κΔ°u+χ₁° with |χ₁°| ≤ X_J+2κA₁|Δ_J−Δ°| and u = 0 for s ≥ S. L is a generator without a term of order zero, and it does not depend on J. Kato's inequality and (G.17) give for v = 𝔼°|u|

−∂\_nv ≤ Lv−κΔ°v+ε₂(Z°+Δ°).

As Q̄° ≥ Q°, we have Z° ≤ 2Δ°. So the right side is at most Lv−κΔ°(v−3ε₂/κ), and the constant 3ε₂/κ is a supersolution of the backward equation with the end value 0. Hence v ≤ 3ε₂/κ ≤ Cη̄² at every place, not only in the mean over cells.

This shows three things. (1) The source has to be dominated by the clock itself; this is Lemma G7(ii), (iii). A source which is only small would give a loss from the number of the scales. (2) The killing rate has to be the deterministic Δ°. With Δ_J one would need a bound for 𝔼°[Δ_J|u|], and Δ_J has no bound independent of q. The price is the additional source, for which only |u| ≤ A₁ is used. (3) A₁ = K₁A enters only the source; the smallness conditions concern κ and K₁ alone.

For θ₀ > 0 the terms with χ change the operator in a way that depends on J. So one cannot take the expectation first, and the cells, (C1)–(C4) and the absorption of Section 10 of [V] are needed. I checked these steps line by line with Δ° in the place of Δ (they use only 0 ≤ Δ° ≤ C, smoothness, and Lemma 10 for Q°, Z°, Q̄°). I have no shorter second proof for them.

After I had written this I read the earlier reports on [G]. Section 3 of `AUDIT-DUNFORD-PETTIS-PLANE-1.md` contains similar arguments for G7(ii) and for the model equation in (B). The proof of (G.10) above is different from it.

### 5.5 Attempts to break the statements

By hand: q = 1; 𝒮 = ∅ and 𝒮 = all labels; x_{m,i} = 0 for a given label; all x_{m,i} equal for one m (then (G.1) forces ‖x_{m,i}‖ ≤ η_m); very different η_m; given labels with |z_m| near 𝗍_m, where the role of ρ⁰ passes to ρ¹ (for |z_m| ≤ 𝗍_m we have (ρ_m⁰)″ = 2, for |z_m| ≥ 𝗍_m we have (ρ_m¹)″ ≥ 1 and ∂\_mΥ ≥ 1); many excited labels at once. No statement fails.

By computer (evidence only, not proof):

* Φ, its gradient and its Hessian were computed exactly up to a one-dimensional quadrature, for 4000 random cases with 𝗌 ≤ 3, q ≤ 8. Φ/(2𝗌+1) ≤ 0.51; Σ|∂\_mΦ|/(4𝗌+1) ≤ 0.55; |∂\_mΦ|/|z_m| ≤ 3.04 (bound 6); on 𝒮 the Hessian lies between 2.0 and 14.5 (claimed lower bound 1); the smallest eigenvalue of the whole Hessian is −7.5·10⁻¹⁵; constants in G4(c) 4.44 and 5.56; constant in G5(iv) 12.0, and no excess at all for 𝗇 = 0.
* G7(i) was computed with all values of J, and the quotient 𝔼°|Z_J−Z°|/(η̄²Z°) was maximized by a random search. The largest value was 75; it does not grow with q or for η̄ → 0 (tested down to η̄ = 10⁻⁴).
* G6(i), (G.18), (G.21) and the register part of 𝒴_J were confirmed exactly by computer algebra.
* The complete law (G.13) at a fixed t was solved numerically, for all values of J (`lawsim.cpp`; implicit scheme on a grid that follows the scale). Example: 𝗌 = 1, λ₀ = 1, two labels. On K shells around a point (ratio 8) the slope of the function with the given label alternates between +1 and −1. The second label has the slope 1 on a rare random set of the shells (η₂ = 1/16, η̄² = 1/4). With the A of the text u = 0 in such small examples. So I took A = 1.25, which makes the test harder than the statement. The table shows 𝔼°|u| at the centre at the time n₀, divided by η̄²:

| Number K of the shells | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|
| no damping (κ = 0) | 0.053 | 0.106 | 0.214 | 0.428 | 0.864 |
| κ = 1, only the register Q of [V] | 0.032 | 0.056 | 0.086 | 0.111 | 0.121 |
| κ = 1, registers (G.12) | 0.018 | 0.025 | 0.028 | 0.029 | 0.029 |
| κ = 1/4, registers (G.12) | 0.040 | 0.071 | 0.111 | 0.147 | 0.162 |

Without damping the mean grows in proportion to the number of the scales; this indicates that the damping is really needed. With the registers of Appendix G the mean stays bounded, as Proposition G8(a) says. (The text demands |Θ| ≤ 1/8. In the table |Θ| is at most 0.10 for κ = 1/4, but up to 0.41 for κ = 1.)

I repeated the test of the registers (G.12) with eight densities λ₀, with η₁ = 1/1000, with all η_m = 1/64, with other random sets, with A = 1.05, and with a combination of the unfavourable changes (λ₀ alternating between 30 and 1 on the shells, η₁ = 1/1000, A = 1.05). In every case the growth with K stops: for κ = 1 the suprema of 𝔼°|u| and of 𝔼°|T′| over all places differ by at most 4 % between 32 and 64 shells; for κ = 1/4 they are at most 11 % larger for 128 shells than for 64 shells (without damping they double). For the unfavourable combination sup 𝔼°|u|/η̄² was 0.69, 1.33 and 2.60 for κ = 1, 1/2 and 1/4. So it is proportional to 1/κ, like the supersolution 3ε₂/κ in 5.4(B). There is no growth for η̄ → 0. A finer grid changes the numbers by at most 4 %.

## 6. Notation and links

* I read all 34 places of the main text which quote a numbered place of an appendix against the quoted place. **No formula of the main text quotes a formula of an appendix with a letter that has another meaning there.** [G] is quoted only through (W0)–(W3) and Lemma G1, and S.0 contains the complete dictionary: 𝗌 = 1, f_\* = 0, c₁ = 1, L = 10ℓ, μ → m, m → k, ℐ_m → ℐ_k ∪ {0}, η̄ = Ση_k^{1/2}. The letters of [R] agree with 1.2 and 1.3. For [P] the introduction of the appendix gives the dictionary (j → k, straight → flat, classes); it is right up to finding 1.
* The list in L70 of the letters with another meaning in G, V and B is right (counted by program). The sentences in L89 on what each part uses are right.
* 388 targets and 1271 links: every link goes to the statement, formula or section whose number it shows, and to the right part.
* Every appendix quotes the numbers of its own version. The two exceptions (numbers without a prefix in G and in B) are explained where the appendices begin, and they are used consistently.

## 7. Abstract, "About this paper", 8.2 to 8.4, list of papers

* *Abstract:* true, with findings 6 and 14. *About this paper:* true, with finding 12.
* *8.2:* complete; every named tool is used, and every named tool which is used is in the list.
* *8.3:* true. The sentence on the betting note is right: that note says itself that its proofs were generated by AI agents. Bourgain's p. 251 is quoted with "Π^d"; the paper explains it.
* *8.4:* true, with findings 4 and 7. The parts and the verdicts of the six and of the five audits agree with the published reports. Every audit of the main text contains a second derivation.
* *Bibliographic data*, compared with Crossref, zbMATH Open, arXiv and the files themselves: all right. In detail: Bourgain, Studia Math. 77, no. 3 (Crossref 246–253, zbMATH 0576.46040 gives 245–253); Mitjagin, Usp. Mat. Nauk 25, no. 5(155), 63–106 (Zbl 0232.47046); Candido–Cúth–Doucha, Proposition 1.8; Krylov, Theorems 2.1 and 2.4; Mantegazza–Martinazzi, Theorem 1.1; Menozzi–Pesce–Zhang, Theorem 1.2; Mason, Theorem 1, Corollary 2 and Proposition 6; Pham, Theorem 1.2(ii); Nazarov, p. 12.
* *The list of papers* is complete except for finding 5. Optional additions: Candido, Cúth, Doucha: J. Funct. Anal. 277 (2019), no. 8, 2697–2727, DOI 10.1016/j.jfa.2019.02.003; Mantegazza, Martinazzi: Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) 11 (2012), 857–874; the English translation of Mitjagin: Russ. Math. Surv. 25, no. 5, 59–103, DOI 10.1070/RM1970v025n05ABEH003814.
* A few classical theorems are named without a source (local reflexivity, Kantorovich–Rubinstein, McShane, the Harnack inequalities of Moser and of Krylov–Safonov). This is usual.

## 8. Form

* The abstract and 8.4 say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them.
* Abstract and introduction claim nothing that is not proved, except for findings 3, 6 and 14.
* In 8.4 there is a free place for the audits of the paper.
* The heads of the pages show the part and the section; no line is too long; all fonts are embedded; the 77 bookmarks work.

## 9. Checks of the other parts

* *Appendix V.* By computer algebra, exactly: (1.1), (1.2), (2.2)–(2.5), (2.9), (3.3)–(3.5), (3.7)–(3.9), (3.13), the commutator in (4.2), (8.1), (8.2), (8.4), (8.5), the equivalence of (9.2) and (9.3), (14.1), (14.2), the general formula before (14.3), (15.1), Lemma 17(i), (iii), Lemma 18 with its energy, Proposition 21 with (16.2), and the identities in Theorem 22; (10.4) numerically at random points with 40 digits. By hand: all inequalities, the order of the constants in Theorem 7 and Proposition 14, and the limit in 18.1–18.5. No error.
* *Appendices B, R and P* and *Sections 0–7 and S of the main text:* derived again by hand, with all numbers. Besides the findings nothing is to be corrected.

### Readability, superfluous passages

An expert can follow the paper alone. 0.3, Comment (1) in Appendix G and the plan of the proof in Appendix V say clearly what is done and why. The hardest place is § 6 of Appendix G: the reader has to go through Section 10 of Appendix V at the same time and to make the changes. The changes are listed completely (§ 6 and § 11), so nothing is missing.

Not needed for Theorem Q and Corollary Q: in Appendix V the Gaussian case, 10.1, Lemma 15 and 13.4; Proposition B and Section 4 of Appendix B; the statement of Lemma 2′ in Appendix R (only the grid in its proof is used); in Appendix P Lemma 4.1(ii) and the part of Lemma 2.4 on labels. The introductions of the appendices or § 1 of Appendix G say most of this. These passages may stay.

## 10. What I did not check

* **The paper of Bourgain (1984).** The open addresses of the publisher and of the Polish library answered with a test page for robots; I stopped there. The quotations from pages 245 and 251 and the first page 245 are confirmed only second-hand, by two of the earlier reports (1 and 4), whose authors read a scan. zbMATH Open confirms the pages 245–253.
* The proofs of the quoted standard theorems (local reflexivity, regularity theory of parabolic equations, Harnack inequalities, the kernel bounds of Menozzi, Pesce and Zhang, Calderón–Zygmund theory, local existence of Mantegazza and Martinazzi). I checked that the quoted statements say what is needed, as far as the sources are open.
* In 8.4: the number of the earlier readers of [V], [BOX] and [P], and the sentence on the agent who read an earlier version of the paper. The public files do not contain this information.

There is still no independent second proof of Theorem Q, and no human has checked the proof. This report does not change that.

## 11. Files

The numerical tests (Section 5.5) and the computer algebra (Section 9) are in `checks/paper-dunford-pettis-plane-1/`. The programs for the comparison with the notes and for the links, and the lists of the differences, are not published.
