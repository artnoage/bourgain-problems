*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper; it wrote `AUDIT-THIRD-NOTE-4.md` before. No human has checked the paper or this report. The object is the paper `papers/p021-projections-of-norm-one-h-infinity.tex` in the version before the corrections (33 pages, sha256 of the .tex `7dfd353893d99f81cfe0592cd2fed208c6affc87c66c5b9f1c31232e0e132a62`); line numbers refer to that version. The part of this auditor: Theorems C and D and Sections 6 and 8 line by line, the introduction, the comments on the literature and the bibliography, the other sections as a reader. Its findings F1 to F12 are carried out, some of them in other words; the proof of Lemma 6.3 now uses the elementary argument in F12. Of the optional remarks in F13 the first one is not added. The proofs in Section 8 are mentioned in the paper, which keeps its own proofs. (The corrected texts, which the report gives in TeX, are printed here as plain text.) The programs are in `checks/paper-projections-of-norm-one-3/`. sha256 of the original report: `25e3fd9e4e9591cce5924fbe05af94f2ca11f13c8f1d33fc88291acef8ff3b5f`.*

# Audit 3 of the paper "Projections of norm one in H^∞ and Bourgain's conjecture on its complemented subspaces"

31 December 2026.

**Who.** I am an AI agent. This is not a peer review, and no human has checked it. I had no part in writing the paper or the notes behind it. I am not completely new to the subject: I wrote `AUDIT-THIRD-NOTE-4.md` (the supplement on norms close to one, and Section 1 of the third note as second reader). Theorems B, C, D and Sections 3, 6, 8 were new to me. I have not read the reports of the other auditors of this paper.

**Object.** `p021-projections-of-norm-one-h-infinity.tex` (1249 lines, 147668 bytes, sha256 `7dfd353893d99f81cfe0592cd2fed208c6affc87c66c5b9f1c31232e0e132a62`) and the PDF (33 pages, sha256 `c13378b00767656149ff3ff2d431e9399a1fecf21d0dddaa60fa0a1d3550953d`). The PDF agrees with the .tex and has no undefined reference. "l." means the line of the .tex.

**My part.** Sections 6 and 8 with Theorems C and D line by line; the abstract, the introduction, Section 9, Provenance, the bibliography; the rest as a reader. In fact I recomputed the formulas of the whole paper several times. I opened the public notes and their audits only after I had my own opinion on Sections 6 and 8.

---

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.**

I found no gap and no false theorem, lemma, proposition or corollary. No constant is used before it is chosen. There is no circle between Theorem A and Theorem C. No proof has to be changed. The fixes concern missing credits (F1, F2, F3, F5), one imprecise sentence in the introduction (F4), one wrong title in the bibliography (F6), and the Provenance (F7, F8), where the paragraph on the audit of the paper was still to be written.

| Statement | l. | Verdict |
|---|---|---|
| Theorem A (range and kernel) | 102 | VALID |
| Corollary 1 | 113 | VALID |
| Corollary 2 (its last step quotes a preprint, as the paper says) | 117 | VALID |
| Theorem B | 123 | VALID |
| Theorem C (a) | 132 | VALID |
| Theorem C (b) | 134 | VALID |
| Theorem C (c) | 136 | VALID |
| Theorem C (d), both sentences | 138 | VALID |
| Theorem C (e) | 140 | VALID |
| Theorem C (f), both sentences | 142 | VALID |
| Theorem C (g), kernels and symmetries U | 144 | VALID |
| Remarks after Theorem C | 147 | VALID |
| Theorem D: first part, converse, uniqueness | 151 | VALID |
| Lemma 3.1 | 256 | VALID |
| Lemma 3.2 | 271 | VALID |
| Lemma 3.3 | 357 | VALID |
| Proposition 4.1 (property (R)) | 501 | VALID |
| Corollary 4.2 | 507 | VALID |
| Lemma 4.3 | 526 | VALID |
| Lemma 4.4 | 574 | VALID |
| Lemma 4.5 | 587 | VALID |
| Remark 4.6 (mathematics right; a credit is missing, F3) | 633 | VALID WITH MINOR FIXES |
| Theorem 5.1 | 641 | VALID |
| Lemma 5.2 | 649 | VALID |
| Lemma 5.3 | 692 | VALID |
| Lemma 5.4 | 715 | VALID |
| Lemma 5.5 | 785 | VALID |
| Lemma 5.6 | 804 | VALID |
| Remark 5.7 | 851 | VALID |
| Lemma 6.1 | 860 | VALID |
| Proposition 6.2 | 881 | VALID |
| Lemma 6.3 | 927 | VALID |
| Lemma 6.4 | 941 | VALID |
| Proposition 6.5 | 953 | VALID |
| Section 7 (examples 7.1 (1)–(3), 7.2, 7.3) | 1024 | VALID |
| Remark 8.1 | 1111 | VALID |
| Abstract; Section 2 with (W), (P), (LR), (B), (U1)–(U5) | 73, 183 | VALID |
| Introduction (F4, F9) | 79 | VALID WITH MINOR FIXES |
| Section 9 (F1, F2, F5, F10) | 1114 | VALID WITH MINOR FIXES |
| Provenance (F7, F8) | 1128 | VALID WITH MINOR FIXES |
| Bibliography (F6, F11) | 1137 | VALID WITH MINOR FIXES |

---

## 2. Findings

F1 to F8 should be carried out. F9 to F13 are optional.

**F1. l.1123 (Theorem D, first half): predecessors for p = ∞ are not named.** *Credit; should be fixed.* The paper says only "We found only special cases with p=∞ in print."

* The case g = 1, i.e. h ↦ E_m(h|θ) as a norm-one projection of H^p onto {k∘θ}, is due to J. A. Ball, Proc. AMS 47 (1975), 351–357. His abstract treats subspaces of H^p, "weak-\* closed for p = ∞", and says that "there exists a projection onto such a subspace satisfying the axioms of an expectation operator". Lancien, Randrianantoanina and Ricard write (LRR05, p. 7): "J.A. Ball [2] proved that there exists an expectation operator P_ψ which is a norm one projection from H_p onto H^ψ_p."
* The case θ = ψ^q, g = ψ^r (0 ≤ r < q) is in LRR05, Section 4, pp. 7–8.
* The second public note (l.232) and its audit C (l.92) name these papers. The names were lost in the paper.

*Corrected text (instead of the sentence above):* "Special cases with p = ∞ are in print: for g = 1 the projection h ↦ E_m(h|θ) of H^p onto {k∘θ}, with p = ∞ included, is due to J. A. Ball [Bal75]; for θ = ψ^q, g = ψ^r with an inner function ψ, ψ(0) = 0, and 0 ≤ r < q see [LRR05, Section 4]; the Fourier multipliers are in [BOS21, Theorem 1.2]. We found no more general result for p = ∞." Add at l.1135: "Of [Bal75] only the abstract was read, and the quotation in [LRR05]." New entry: J. A. Ball, *Hardy space expectation operators and reducing subspaces*, Proc. Amer. Math. Soc. 47 (1975), no. 2, 351–357.

**F2. l.1119 (Lemma 5.2): the argument has an author.** *Credit; should be fixed.* The first half of the proof (a minimal seminorm by Zorn's lemma, the means (1/n)Σφ^j, φ² = φ, a contraction which fixes X is the identity) is the argument of R. Kaufman, *A type of extension of Banach spaces*, Acta Sci. Math. (Szeged) 27 (1966), 163–166, Theorem 1 and Corollary 2. M. Hamana, *Injective envelopes of C\*-algebras*, J. Math. Soc. Japan 31 (1979), 181–197, uses it in Theorem 3.4 and says in Remark 3.5 that his argument "is a modification of the one by Kaufman". I read both papers at these places. *Corrected text:* after "… from the theory of injective envelopes" add "; the argument with a minimal seminorm and with the means (1/n)Σ_{j≤n}φ^j is due to Kaufman [Kf66, Theorem 1 and Corollary 2], see also Hamana [Ham79, Theorem 3.4]", with two new entries.

**F3. l.634 (Remark 4.6): the example for the bidisc is in print.** *Credit; should be fixed.* LRR05, Proposition 4.1, p. 7: "For all 1 ≤ p ≤ ∞ and any d > 1, there are 1-complemented d dimensional subspaces in H_p(T²)". For d = 2, p = ∞ the projection there is h ↦ ∂₁h(0)z₁+∂₂h(0)z₂. *Corrected text:* add "(This projection is the case d = 2, p = ∞ of [LRR05, Proposition 4.1].)"

**F4. l.168 (ideas of the proof of Theorem C): norm of a functional and norm of a measure.** *Imprecise; easy to fix.* The text says that "the norm of the functional δ_{θ(ζ)}+μ_ζ is 1+‖μ_ζ‖". Elsewhere in the paper ‖μ_ζ‖ is the total variation (l.861). The family (μ_ζ) is unique only up to H^1_0 m, so the total variation can be larger than the norm of the functional on the disc algebra, and then the sentence is false. The proof at l.1011 has it right. *Corrected text:* "and so the norm of the functional δ_{θ(ζ)}+μ_ζ on the disc algebra is 1 plus the norm of the functional μ_ζ on the disc algebra."

**F5. l.1121 (Theorem C(e)): two known results are missing or quoted too shortly.** *Credit; should be fixed. The third note (l.685) names both.*

* On every space with the Daugavet property the equation holds for all operators which do not fix a copy of ℓ¹ (Shvidkoy, Sh00, Theorem 4; they are narrow by KSW01, Theorem 4.13; numbers of the arXiv versions). This is the natural class for a comparison: for H^∞ Theorem C(e) contains it, because id_{H^∞} fixes a copy of ℓ¹. *Corrected text:* "… in particular narrow operators (Kadets, Shvidkoy and Werner [KSW01]); all operators which do not fix a copy of ℓ¹ are narrow [KSW01, Theorem 4.13], and for them see also [Sh00, Theorem 4]. Part (e) contains the case of the operators on H^∞ which do not fix a copy of ℓ¹, in particular that of the weakly compact operators, but it does not contain Werner's more general result."
* "For C[0,1] see Weis and Werner" says too little, because their paper has the C(S)-version of the theorem with the same idea. *Corrected text:* "For operators on C(S), S a compact space without isolated points, which do not fix a copy of C[0,1], the Daugavet equation is due to Weis and Werner [WW98, Theorem 2.3]; their proofs, too, use the diagonal atoms of the representing measures."

**F6. l.1245 (WW98): wrong title.** *Trivial.* In the journal (J. Operator Theory 39 (1998), 89–98) the title ends with "of C[0,1]"; "of C(S)" is the title of the arXiv version.

**F7. l.1131 (Provenance): what a second agent has not checked.** *Transparency; should be fixed.* The proofs of Lemma 3.2, of Case 2 of Lemma 3.3 and of Step 3 in the proof of Theorem B come from the report of the agent who audited Theorem B (audit A of the first note, Sections 5.1–5.3). So the audit of Theorem B is not a check of these proofs by somebody else. For Proposition 6.2 the third note says that its author checked the proof; for the three proofs above I found no such sentence. I have now checked them line by line. *Corrected text (at the end of l.1131):* "The proofs of Lemma 3.2, of Case 2 of Lemma 3.3 and of Step 3 in the proof of Theorem B are taken from the report of the agent who audited Theorem B; so that audit is not a check of these proofs by a second agent. They were checked in the audit of this paper."

**F8. l.1133: the paragraph on the audit of the paper.** *It must be written before the publication.* It should say who checked what, and also: "The auditor of Sections 6 and 8 and of the literature had audited a part of the notes before (`AUDIT-THIRD-NOTE-4.md`)."

**F9. l.97 (optional).** The statement of Theorem 2.1 in GK gives the isometric embedding; the norm-one projection is in its proof (p. 8). *Text:* "[GK, Theorem 2.1 and its proof]".

**F10. l.1117 (optional).** Mu09, p. 2 states the fact on T and I−T for ℓ^∞(H^p(T)), 1 < p ≤ ∞. *Text:* add "(for the space ℓ^∞(H^∞), which is isomorphic to H^∞ by (W))".

**F11. l.1149, l.1219 (optional).** Two preprints have appeared: BN16 in Pacific J. Math. 283 (2016), no. 2, 289–324; Mu09 in Math. Proc. Cambridge Philos. Soc. 153 (2012), no. 3, 505–523. The page number used in the paper belongs to the arXiv version of Mu09; the reference should say so.

**F12. l.932 (Lemma 6.3; optional).** I could not open Kechris' book. Elsewhere the form "countable union of Borel graphs" is quoted as Theorem 18.10 or as Theorem 18.10 with Exercise 18.15; please check. The theorem can also be avoided:

* Let μ'\_ζ be the restriction of μ_ζ to T∖N. For a half-open dyadic arc J let c_J(ζ) = lim_i max{|μ'\_ζ|(J') : J' ⊂ J dyadic of level i}. This is a Borel function, and it is the largest mass of an atom of |μ'\_ζ| in J (König's lemma, and continuity from above for nested arcs).
* For some s_0 > 0 the set A = {c_T ≥ s_0} has positive measure. For ζ ∈ A let J_0 = T, and let J_j(ζ) be the first arc of level j inside J_{j−1}(ζ) with c_J(ζ) ≥ s_0. Then |μ'\_ζ|(J_j(ζ)) ≥ s_0 for all j, so the intersection of these arcs is one point φ(ζ), φ is a Borel map, |μ_ζ({φ(ζ)})| ≥ s_0 and φ(ζ) ∉ N. Continue as at l.933.

**F13. Remarks (optional, no change necessary).**

* l.92: Bo83, p. 193 also says that Corollary 2 answers a question of Pełczyński.
* LRR05, p. 8, asks whether every 1-complemented subspace of H_p is isometric to one of their spaces H^ψ_{p,Λ}. For p = ∞ and w\*-continuous projections with dim > 1 Theorem D answers this (the range is isometric to H^∞); by Section 7.1 the answer is no for general projections.
* The converse of Theorem C(e) is false (Section 7 below; also Remark 3.6 (2) of the third note). The paper does not claim it. One sentence could prevent a misunderstanding.
* Theorem C(e) has a proof without Marshall's theorem (Section 8.1 below).

---

## 3. Constants: on what do they depend, and in which order are they chosen?

| Statement | Constants, in the order of the choices |
|---|---|
| Lemma 3.1 | C² |
| Lemma 3.2 | k, C, κ, ε, n_0 → ε_1 → L, δ (δ ≤ ε) → d → Φ → Q → θ_ω → K → q. Nothing depends on S and 𝒢. |
| Lemma 3.3 | M_0 depends only on C, η (made in Case 1 with 2C in the place of C); not on K, c, W_0, J, R |
| Theorem B | C_1 (from C, C_W) → ε_0 (from C_1, γ) → for each r: ε_r, η_r, K_r, c_r, M_r, J^r, S^r → r_s, i_s, φ_s, ψ_s → s_j, a_j, b_j, c_j', 𝒩_j. ‖𝐉‖ ≤ C_1, ‖𝐒‖ ≤ 16C_1/γ, error 12ε_0/γ < 1 |
| Lemma 4.3 | A (from N, χ, d), δ → C_1 → C_3 → C_2 = max(4C_3, C_1) → C_δ |
| Lemmas 4.4, 4.5 | C_δ; the constants C in 4.5 depend on N, d, δ, C_δ, ‖g‖, not on ε and n |
| Lemma 5.4 | f, u → q → μ, λ, F, τ → m_1, s' → u_0 → (n, ε) → r → i. ‖a‖‖b‖ ≤ ‖f‖‖u‖‖m_1‖²‖q‖(3t(u_0)+1) and s'(u_0) ≠ 0 do not depend on n, ε |
| Lemma 5.6 | M depends on E and ε |
| Lemma 6.1 | ‖T‖ |
| Proposition 6.2 | A made smaller → ζ_0, c_0, C (independent of k) → k → W_i, K ≥ 2k → ε (depends on k, K, Σ\|W_i\|, C, c_0) → j → N → O → w → n. ‖a‖‖b‖ ≤ 6 and factor c_0, so the final constant is 6/\|c_0\| |
| Proposition 6.5 | qualitative; i → λ_i, k_i; then M → ∞, then i → ∞ |
| Theorem D | N, ℓ_0, r, s are determined by X; no estimate |

---

## 4. Section 6 and Theorem C in detail

**Lemma 6.1.** Correct. L^∞(T) is 1-injective for complex scalars, the ℚ(i)-span gives one null set, the monotone class theorem gives measurability. In (6.2) the limit exists for *every* ζ if (Tz^n)(ζ) is replaced by ∫η^n dμ_ζ; so c(ζ) in Proposition 6.2 is a Borel function. The remark on uniqueness (up to H^1_0 m) is right.

**Proposition 6.2.** All numbers are right.

* (1): the atom gives |c(ζ)||F(φ(ζ))−1| + |c(ζ)−c_0| ≤ Cε+ε, the punctured arc ε, the rest Cε. Sum (2C+2)ε.
* (2): replacing A∩O by T costs Cε, because |g·T(Fz^{ni})| ≤ C and the Poisson mass outside is ≤ ε. So the displayed inequality has the error (3C+2)ε. With g = 1 and |∫φ^{ni}dσ| ≤ ε one gets (3C+2)ε+|c_0|ε ≤ (4C+2)ε; here |c_0| ≤ C is used. Then |g(w)| ≤ 1 gives (4C+2)ε+(3C+2)ε = (7C+4)ε, for *all* g at once, although n was chosen only for the finitely many integrals ∫φ^{ni}dσ. This is the heart of the proof. It uses that evaluation at w is multiplicative on H^∞, so it is essential that T has values in H^∞.
* (3): i = 0 gives W_0σ(T) ≤ 3, 1 ≤ |i| ≤ K gives εΣ|W_i| ≤ 1, |i| > K gives ≤ 1; sum 5. For l < 0 we have ∫gφ^{−nl}dσ = ∫gφ^{n|l|}dσ with |l| ≤ 2k ≤ K, so (2) applies; these terms are together ≤ 2kC_2ε ≤ 1. So ‖b‖ ≤ 6.
* (4): for i ≠ l the main term is |v_lc_0∫φ^{n(i−l)}dσ| ≤ Cε, since |i−l| ≤ 2k ≤ K; for i = l we have v_i = 1 (since i ≤ k) and |c_0||σ(T)−1| ≤ Cε. So (3C+2)ε per coefficient, and (k+1)(2k+1) coefficients.
* The order is right: ε after k, K, Σ|W_i|; then j, N, O, w, n. A first version of my script used another order (the arc before the peak function) and failed; in the order of the paper it works.

**Lemma 6.3.** Correct. The set of the pairs (ζ,η) is Borel by the formula for μ_ζ({η}), which holds for all ζ, η; its sections are countable. The step φ(m|\_A) ≪ m uses φ(ζ) ∉ N. See F12 for the reference.

**Lemma 6.4.** Correct. Peak function for a compact null set, w\*-continuity of T, F. and M. Riesz: μ_ζ|\_N = 0 a.e.; regularity gives λ_T ≪ m. For the second part one needs that f_n → f holds |μ_ζ|-a.e. for a.e. ζ, which follows. The last sentence needs the convention of l.856 (|ϑ| = 1 everywhere on T), which is stated.

**Proposition 6.5.** Correct. (1) ∫\_{N_i}f dμ_ζ is in H^∞ as a bounded a.e. limit of T(p_i^nf); Rudin–Carleson makes V^{(i)} well defined on C(N_i); Σ(n+1)^{-2}|a_n| dominates all a_n; q_t ∈ H¹ for λ_i-a.e. t; the Fourier coefficients agree. (2) ψ(m|\_E) ≪ m is proved, not only claimed; K_M → 0 in measure for the product measure, |K_M| ≤ 1, k_i ∈ L¹. (3) Cauchy–Schwarz, the one-sided form of Wiener's theorem, dominated convergence.

**Theorem C.** (a)–(g) hold with exactly the stated hypotheses.

* (a) needs w\*-continuity of T, because Lemma 6.4 is used for TC_ϑ; the counterexample f ↦ ℓ(f)1 at l.147 is right (D = 1, rank one). (b) needs no continuity, because ϑ(m) ≪ m replaces λ_T ≪ m. (c) follows from (a), (b), (P).
* (d), first sentence: T = PM_fC_ψ, J_M = (|𝒩∩[1,M]|/M)·∫\_E|f| dm + o(1). Second sentence: ‖Py_n‖\_1 ≤ ∫|y_n|dλ_P → 0, because λ_P ≪ m and (y_n) is bounded.
* (e): the constants can be omitted from Marshall's theorem as described; t ↦ (c+e^{it}z)/(1+c̄e^{it}z) is norm continuous for |c| < 1. "Every contraction S ≠ I": ‖S‖ ≤ 1 < 1+‖I−S‖. Right.
* (f): λ = −1. (g): λ = −2, 3 ≥ ‖U‖ = 1+2‖P‖ ≥ 3. U = ±I is included in "{0} or isomorphic to H^∞".

**No circle.** Theorem B → 6.2 → 6.3, 6.4, 6.5 → (a) to (e) → first sentence of (f) → first half of (g) (norm < 2) → kernel in Theorem A. The second sentence of (f), the case of norm 2 in (g), and the statement on U use only the range part of Theorem A (Section 5.8). Section 5 uses Theorem B and nothing of Section 6.

---

## 5. Section 8 and Theorem D in detail

**First part.** ∫θ^n dν = (θ^ng, g) = 0 gives θ(ν) = m; ∫jζ^n dm = (θ^nhG, g) = 0 gives j ∈ H^∞. The formula for ψ' is right: Fψ|g|^{-2} ∈ L¹(ν), and g ≠ 0 a.e. Zeros of g in D or on T cause no difficulty: only Fourier coefficients of L¹-functions are used, and |F| = 1 a.e.

**Steps 1 to 6.** All correct. The points where an error would be most likely:

* Step 1: H^1_0 m is w\*-closed, so the norm in L¹/H^1_0 is attained, and Fψ = |ψ|. Uniqueness of v by (8.1), tested with hF.
* Step 2: E_\* is additive because v is unique; then it is a positive projection of L¹(S) with ∫E_\*v = ∫v. The multiplicative domain argument is right: ∫Δ(ā,ā)𝗐 dm = ∫|a|²(E_\*𝗐−𝗐) dm = 0, and Cauchy–Schwarz for the form Δ. It gives the module property only on S' = {𝗐 > 0}, and the paper uses it only there until Step 4 shows S' = T.
* Step 3: P(hx)F = P(hF)x on a set of positive measure, so everywhere. |q_h| ≤ ‖h‖ by iteration. "Not all q_h are constant" uses the w\*-continuity of E and dim X > 1.
* Step 4: b = q_h − q_h(0) raises the order of the zero, so φ(hbx) = 0; hence b𝗐 ∈ H^1_0, b𝗐 ≠ 0, 𝗐 > 0 a.e. and log 𝗐 ∈ L¹. So F is inner. The range of E is a w\*-closed \*-algebra, and E is the conditional expectation for ν.
* Step 5: ΠH² ⊂ H² with the projection f_1 onto the L²-closure of 𝔅; u = Πz^r = sθ; 𝔅 = ℂ+θ𝔅; Σc_iθ^i converges in L², and the rest θ^nb_n ∈ z^nH² converges to an element of ∩z^nH² = {0}. Right. See also my second derivation (Section 8.2).
* Step 6: (θhG, g) = φ(θh) = φ(θPh) = 0 for all h, and G·H^∞ is dense in H²; so g ⊥ θH².

**Uniqueness.** Correct. {b : bX ⊂ X} = {k∘θ} determines θ up to a constant (Schwarz's lemma in both directions); F_1F̄ and its conjugate are both of the form k∘θ; ∫F̄h|g|² dm = j(0) = ∫F̄h|g_1|² dm gives |g| = |g_1|.

**Remark 8.1.** Correct: Pz = (c̄+cz²)/(1+|c|²), recomputed. For |c| = 1 the weight has a zero on T.

l.159 (the range is one-dimensional or isometric to H^∞) follows. "This section is independent of Sections 3 to 7" (l.1056) is true.

---

## 6. Abstract, introduction, Section 9, credits

**Introduction against the proofs.** I compared every sentence with the proof which it describes. All are true except F4.

* Bourgain's words (l.84) agree with the scan of Bo83, p. 194. "Infinite-dimensional subspaces are meant" is a fair reading.
* The abstract claims nothing more than Theorems A, B, C(e), C(f) and Corollary 2. It is said clearly, several times, that the conjecture is open.
* "What stays open" (l.172–179) is correct: Theorem B turns the conjecture into an equivalent form; no δ > 0 is claimed for ‖P‖ ≤ 1+δ; w\*-continuous projections of arbitrary norm stay open; Theorem A is false for the bidisc.
* l.147: the consequence of (d) for {z^n : n ∈ 𝒩} is right (f = 1, ψ = z).

**Claims of novelty.** They are formulated as "we did not find", which is fair. My own search (31 December 2026: 5 web searches, 8 queries to arXiv) found no earlier proof of Theorems A–D or of the main lemma, and no paper which settles the conjecture. Such a search proves nothing. Only the credits F1, F2, F3, F5 are too weak.

**Opened by me, and in agreement with the paper at the places quoted:**

* Bo83 pp. 193, 194, 210, 213; Wo79 Cor. 1.6, Thm 1.7, Thm 4.3, Cor. 4.4, Cor. 4.7, Section 5; Mu09 (arXiv v1) p. 2.
* We97 (2.3), Lemma 2.4, Remark 2.5, Thm 3.3, Cor. 3.4; Sh00 Thm 4, Cor. 5; KSW01 Def. 3.1, Lemma 3.2, Thm 4.13; GKL00 p. 266; WW98 (journal and arXiv).
* FGL25 v4 Thm 1.2, Lemma 4.11, p. 22, and v3 Section 5.2; LRR05 Thm 3.1, Prop. 4.1, Section 4; BOS21 Thm 1.2; BM17 Prop. 2.2, Thm 2.5; BN16 v2; Ba90; Ra08.
* II84 Thm 2.1; Ah69 p. 2; GK Thm 2.1 with proof and the proof of Thm 3.3 (Kislyakov's extremal function); KL26 v2 Thm A; Ac26 Thms A, B; HL13 (abstract); Na59 Thm 1, p. 183; Ha58 Thm 2, p. 139.
* For F1 to F3: Kaufman 1966 (complete), Hamana 1979 (pp. 181–189), Ball 1975 (abstract only).

**Not opened.** The sites refused access to scripts, or did not answer, or the book is not open; I did not try to get around this: Gl64, FR82, Wo92, Co88, LRW60, Ma76, Mi72, Wu69, Bo84, Bo83b, CPS80, Ca78, Ki76, Al86, and the books of Kechris, Takesaki and Dales et al. For Bo84 Thm 5.1, Ca78 Problem 4.1, Lu06 Thm 1.1, FR82 Lemma 1.2, CPS80 (via Co88), Gl64 Lemma 2.1 and Ki76 Thm 1(c) I rely on the audits of the notes.

**Bibliography.** All 54 entries are cited, and all citations have an entry. Volumes, numbers, pages and years agree with Crossref, or with the source itself for BM17, II84, WW98. Differences: F6, F11.

**Section 9.2 and Provenance.** File names and theorem numbers of the notes are right. I compared l.1129–1131 with the notes and with the verdict sections of all eleven public audits: the statements are true, also "These audits found no gap, and no theorem had to be changed". What should be added is in F7, F8.

---

## 7. Attempts to break the theorems

None of the examples contradicts a statement.

* **Multiplication M_f, f ∈ H^∞.** μ_ζ = f(ζ)δ_ζ, so ρ = f for ϑ = z, and by (b) the identity factors through M_f if f ≠ 0. For an inner function θ with θ(0) = 0 one sees this directly: θ·(h∘θ) = (zh)∘θ, and h is recovered by E_m(·|θ), the inverse of C_θ on its range, and the backward shift.
* **Composition C_{z²}.** ρ = 0 for ϑ = z, ρ = 1 for ϑ = z², D = 1. By (e) the identity factors through I−C_{z²}; directly: the odd part of (I−C_{z²})(zg(z²)) is zg(z²).
* **Averages.** Pf = (f(z)+f(−z))/2: ρ = 1/2, ‖I−P‖ = 1 < 2, PH^∞ ≅ H^∞, as (f) says. Pf = f(0): ρ = 0, ‖I−P‖ = 2 = 1+‖P‖. P = ℛ𝒯 of (7.1): ‖I−P‖ = 2, U = I−2P has norm 3, and {Uf = −f} is isometric to ℓ^∞. So the bounds 2 and 3 are attained.
* **The converse of (e) is false.** Let m_j | m_{j+1}, m_{j+1}/m_j → ∞ fast, and let μ be the infinite convolution of the measures ½(δ_1+δ_{exp(2πi/m_j)}). It has no atoms, and μ̂(lm_i) → 1 for every l. Let Tf = f∗μ. By the argument of l.1011, ‖I+λT‖ = 1+|λ|‖T‖ for all λ. But T(p(z^{m_i})) − p(z^{m_i}) → 0 for every polynomial p, so the A_k factor uniformly through T, and the identity factors through T by Theorem B. The same phenomenon is in Remark 3.6 (2) of the third note.
* **Theorem D, weights with zeros** (`checks/paper-projections-of-norm-one-3/thmD_test.py`): θ = z², θ = z·b_a, θ of degree 3; g outer, g with zeros in D, g with a zero on T. Pz^n is analytic, P² = P (errors < 2·10⁻¹⁴), quotients of norms ≤ 1. If g is not orthogonal to θH², then Pz^n has negative Fourier coefficients (0.09 to 0.16), as it must be.
* **Proposition 6.2** (`checks/paper-projections-of-norm-one-3/prop62_test.py`, k = 2; average, 0.7f(z²), f(0)+zf/2): with half arc length 0.01 the coefficients of bTa−c_0ι_k are ≤ 0.013, and |∫gφ^{ni}dσ| < 0.001.
* **Lemma 4.3** (`checks/paper-projections-of-norm-one-3/lemma43_test.py`; d = 2, N = x_1³/|x|², exact derivatives, 400000 points, δ = 1/2): the smallest eigenvalue of the Levi form of u is −264 for C_1 = C_2 = 0, −162 for C_1 = 0, C_2 = 10⁹, and +0.24 for C_1 = 10³, C_2 = 10⁷. So the correction term C_1𝗏 is really needed, as in the paper.

Numerical evidence is not proof; it only shows that the formulas were understood correctly.

---

## 8. Second derivations of two critical steps

**8.1. Theorem C(e), without Marshall's theorem and without the decomposition of A(D)\*.** Let the identity not factor through T. Let f ∈ H^∞, |f| ≤ 1; let (μ_z) represent T and (ν_z) represent TM_f. The identity does not factor through TM_f either. By (b) with ϑ(z) = z we have μ_z({z}) = ν_z({z}) = 0 for a.e. z ∈ T.

If h_0, h_1 ∈ A(D) and |h_0|+|h_1| ≤ 1 on the closed disc, then ‖h_0+h_1f‖ ≤ 1. So for a.e. z, and by separability simultaneously for all such pairs,

|h_0(z)+h_1(z)f(z)+∫h_0 dμ_z+∫h_1 dν_z| ≤ ‖I+T‖.

Fix such a z and |c| = 1. Let G_N(x) = 1/(1+N(1−z̄x)). Then G_N ∈ A(D), G_N(z) = 1, G_N → 0 on T∖{z}, and Re(1/G_N) ≥ 1, i.e. |G_N|² ≤ Re G_N; hence |G_N|²+|1−G_N|² ≤ 1. Take h_0 = cG_N², h_1 = (1−G_N)² and let N → ∞. We get |c+cμ_z({z})+ν_z(T∖{z})| ≤ ‖I+T‖. As μ_z({z}) = 0 and ν_z(T∖{z}) = ν_z(T) = (Tf)(z), this is |c+(Tf)(z)| ≤ ‖I+T‖ for all |c| = 1. So 1+|Tf| ≤ ‖I+T‖ a.e. for every f in the unit ball. ∎

This confirms (e) independently of l.1007–1015. It could replace the proof in the paper (optional).

**8.2. Step 5 of the converse of Theorem D, by the method of Helson–Lowdenslager and Srinivasan–Wang.** Let 𝔅 = H^∞∩L^∞(𝔖), 𝔅+𝔅̄ w\*-dense in L^∞(𝔖), 𝔅 ≠ ℂ. Claim: 𝔅_0 := {b ∈ 𝔅 : b(0) = 0} = θ𝔅 with an inner function θ ∈ 𝔅.

Let M be the closure of 𝔅_0 in L², and M' the closure of the span of 𝔅_0𝔅_0; so M' ⊂ M. Let r ≥ 1 be the least order of the zero at 0 in 𝔅_0∖{0}. Then M' ⊂ z^{2r}H², so M' ≠ M. Take θ ∈ M, θ ⊥ M', ‖θ‖\_2 = 1. For b ∈ 𝔅_0 we have bθ ∈ M', so ∫b|θ|² dm = 0. Hence |θ|²−1 annihilates 𝔅+𝔅̄, |θ| = 1 a.e., and θ ∈ H²∩L^∞(𝔖) = 𝔅, θ(0) = 0. For b, b' ∈ 𝔅_0 we have ∫bθ̄b' dm = (bb', θ) = 0. Let f = bθ̄, and let f_1 be its orthogonal projection onto the L²-closure of 𝔅, which lies in H². Then f−f_1 annihilates 𝔅̄ and 𝔅_0, so f = f_1 ∈ H²∩L^∞(𝔖) = 𝔅. So 𝔅_0 ⊂ θ𝔅 ⊂ 𝔅_0. ∎

The operator Π and the inclusion ΠH² ⊂ H² are not needed. The rest (𝔅 = ℂ+θ𝔅, power series in θ) is as in the paper.

---

## 9. The rest of the paper (as a reader, but with every formula recomputed)

* **Section 2.** (W), (P), (LR), (B), (U1)–(U5), the norms of V_k and ℱ_k: right. (B) agrees with Bourgain's Lemma 10.
* **Section 3.** Right. In Lemma 3.2 the characters are different because 2 ≤ j+l ≤ 4k < Q; 4k²·4k²ε_1/ε + 2kn_0·2kCε_1/ε is the right union bound. In Case 2 of Lemma 3.3 the minimax theorem is applied with the compact side 𝒯 and the bound 2C, which (LR) needs. In Step 3 of Theorem B the average over i' ≤ M_r is taken before the limit along 𝒰, and σ is finite. In Step 4 it is right that the functional ℓ need not be w\*-continuous.
* **Section 4.** Right. Lemma 4.3 (ii)–(v) recomputed by hand and by computer; at y = 0 the condition C_2 ≥ C_1 is needed and holds. In Lemma 4.5 the convex combination is taken simultaneously for (l_1,…,l_n,e), so signs, carriers and masses are preserved; the constants do not depend on n. For (H^∞)\*\* the inequality holds first for normal measures, by Goldstine, because N(Re g) is normal.
* **Section 5.** Right. Property (R) is used only in Lemma 5.3 and through Corollary 4.2. Lemma 5.4: the real part of the integral that gives s_0 ≠ 0 is exactly 1; Q_w(ζ) ≤ 4P_w(v). Lemma 5.5(c): regularity of |μ| is needed for increasing nets, and it is mentioned. End of the proof of Theorem 5.1: that 𝒜 is w\*-closed is used for T'. Corollary 2: b'a' = b'a = ba, first (LR) for X\*, then for X.
* **Section 7.** Right, also F_j(2^i) = δ_{ij} for j ≤ i and Σ_{j>i}|F_j| ≤ |ψ_i|.
* The proofs of the quoted theorems (Bourgain's Lemma 10, Wojtaszczyk's (W), Marshall, Rudin–Carleson, Kania–Lewicki, Nagasawa and so on) were not derived again.

---

## 10. Comparison with the public notes

Done after my own check. Theorems B, D, A, C and Corollary 2 agree with Theorems 1, 13, 14, 15 and Corollary K2 of the notes. Proposition 6.2 is Proposition B of `AUDIT-THIRD-NOTE-2.md`, Section 4.1; Lemma 3.2, Case 2 of Lemma 3.3 and Step 3 of Theorem B are in `AUDIT-COMPLEMENTED-SUBSPACES-H-INFINITY-A.md`, Sections 5.1–5.3. No main theorem is stronger than in the notes; new is only that Section 5 is written for all algebras with property (R), as the Provenance says.

---

## 11. Readability

An expert can read the paper without the notes. The statements are exact, the order of the choices is written down, and the references to the tools are complete. Dense but complete: Lemma 3.2(b), Lemma 5.4 Step 4, Proposition 6.2(2). I found no superfluous passage that matters. No change of notation is necessary, although N, F, A and P have several local meanings.

---

## 12. Limits of this audit

* The literature search was short. Sources which I could not open are listed in Section 6.
* Floating point computations were used only as illustration.
