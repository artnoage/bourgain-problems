*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version (version 1) of `NOTE.md`, Sections 20 to 23, and Section 24 for general v. The findings F1 to F5 are corrected in the published version, and the proof in the remark after F5 is used there (Subsection 24.6). The programs are in `checks/main-audit-d`. sha256 of the original report: cb3d8863c6b37c36a5e192660018a64005376901611840e89d1f7bc789f4d54f.*

# Audit D of P413: Sections 20 to 23, and Section 24 for general v

Object: the audited version of `NOTE.md`, 233531 bytes, sha256 994fec4a2f691c904d214a9250b4eecd564c2c97534d78d4af759dc4b124f707 (checked on my copy). Date: 30 December 2026.

The text was written by an AI system, and only AI agents who read drafts for its author had checked it before. This audit was made by an AI system too. I formed my opinion without the reports of these agents and without those of the other auditors. I opened them only when this report was complete. Added afterwards: F4, F5, the remark after F5, the information for 12.4 in its present form, the complete derivation of (Q5), test N8, and one more reading of Sections 5 to 11 and 13 to 24, which gave nothing new.

I use the notation of the text. "Line n" means line n of the audited version; the published version has other line numbers.

## 1. Result

**The part as a whole: VALID WITH MINOR FIXES.**

I found no gap and no mathematical error in Sections 20 to 24 for general v. Theorem 3, Theorem 4 and Theorem 5 (for general v) follow from Sections 13 to 19, from the proofs of Part I to which the text refers, and from the quoted theorem (Q5). The constants are chosen in the stated order, and nothing is circular.

The fixes concern the text and not the proofs. One of them matters. Section 22.6 says that no statement like (P)\_M and no division by z^d was found in the literature. For energy *differences* this is wrong: both are in a paper of L. H. Eliasson from 1997. The sentence must be corrected (F1 below, with a corrected text). F4 is a second missing credit in the same section: Section 3 of the paper of Bourgain and Kachkovskiy (BK) contains a forerunner of Lemma 14.1(ii). F2, F3 and F5 are small changes of wording.

## 2. Verdicts

| Item | Verdict | Remark |
|---|---|---|
| Lemma 20.1 (free sites, large deviations) | VALID | proved for all sites with \|n₁−n₂\| ≤ exp(M^{1/6}), not only for free ones; 23.7 uses this |
| Lemma 20.2 (initial scales) | VALID | |
| Lemma 20.3 (strip sites, count at every t) | VALID | |
| Lemma 20.4 (free sites, count at every t) | VALID | |
| Lemma 20.5 (smaller discs in Lemma 6.2) | VALID | |
| 21.1 (phases of exact resonance, (21.1) to (21.4)) | VALID | |
| Proposition 21.1 (crossing lemma, odd v) | VALID | |
| Proposition 22.1 ((F)\_M and (L)\_M at all scales) | VALID | |
| Proposition 22.2 (elimination of \|E\| ≥ δ′) | VALID | |
| 22.3 (decay for E ≠ 0; the energy 0) | VALID | |
| Theorem 3 (proof in 22.4) | VALID | |
| 22.5 (delicate steps) | VALID WITH MINOR FIXES | F5, one arrow in item 7 |
| 22.6 (what is known, what is new) | VALID WITH MINOR FIXES | F1, F2, F4 |
| 23.1 (reduction of Theorem 4 to odd v) | VALID | |
| 23.2 ((23.4), (23.5): Sections 15, 16 for ω ∈ 𝖨_M) | VALID | |
| Proposition 23.1 (moving frequency) | VALID | |
| Lemma 23.2 (far sites) | VALID | |
| Proposition 23.3 (near sites, (Γ)\_M) | VALID | |
| Lemma 23.5 (measure of the excluded ω) | VALID | |
| Lemma 23.6 (one particle at the phases x₀+κ₀ω) | VALID | |
| Proposition 23.7 (crossing lemma without slopes of near flat modes) | VALID | |
| Theorem 4 (proof in 23.8) | VALID | |
| 23.9 (remarks) | VALID WITH MINOR FIXES | F3, one clause in item 5 |
| Lemmas 24.1, 24.2, 24.3 for general v | VALID | |
| 24.4 for general v | VALID | |
| Theorem 5 (d), (e) for general v | VALID | |
| **Sections 20 to 23, and 24 for general v, as a whole** | **VALID WITH MINOR FIXES** | |

My part contains no corollary. The verdicts take as given: the statements of Sections 13 to 19 (subject of `AUDIT-C.md`), the statements of Sections 6 and 8 (subject of `AUDIT-A.md`), and (Q5).

## 3. Findings

**F1. Section 22.6 (line 1379), credit. Seriousness: no influence on any proof. But the sentence is wrong and it is part of the novelty claim, so it must be corrected.**

The text says: "I have not found in the literature a statement like (P)\_M, a lower bound for sums and differences of the energies of two phases that is proportional to the distance to the exact resonance; nor the division by z^d in 17.4 by which it is proved."

For differences of energies and translations of the phase (ς = −1, T = id, E = 0) both exist.

1. L. H. Eliasson, *Discrete one-dimensional quasi-periodic Schrödinger operators with pure point spectrum*, Acta Math. 179 (1997), 153–196, doi 10.1007/BF02392742 (open at Project Euclid).
   - Theorem (p. 153): pure point spectrum for a.e. phase, for Diophantine ω and small ε. By p. 154 it applies to every nonconstant real analytic function.
   - His transversality condition for the potential E(·) (p. 153) is max_ν|∂\_θ^ν(E(θ+x)−E(θ))| ≥ ξ‖x‖ for all θ, x. This is a lower bound proportional to the distance to the exact resonance, as in Lemma 14.1 for ς = −1, T = id, E = 0.
   - Conditions (C2), (C6) (p. 165, 166): u_Ω(x,θ) is the resultant of the characteristic polynomials of D(θ+x)\_Ω and D(θ)\_Ω, that is, the product of all energy differences of two clusters. (C6) bounds its θ-derivatives from below by β∏\_{k,l∈Ω}‖x+(k−l)ω‖.
   - The verification of (C6) (p. 182, 183) divides u_Ω(y,θ) by the product of the distances and uses that u_Ω(y,θ) is O(|y|^{#Ω}). This is the division by z^d of 17.4.
2. H. Cao, Y. Shi, Z. Zhang, arXiv:2603.07180v2 (13 April 2026). They prove Anderson localization on ℤ^d for a.e. phase, for every nonconstant real analytic v, every Diophantine ω and small ε, by multiscale analysis (Theorem 1.3, Corollary 1.5). Hypothesis 4 (p. 29) and Proposition 2.39 with (2.114) (p. 39) bound the θ-derivatives of the resultant of two clusters at θ and θ+ϕ from below by δ_n‖ϕ‖^ι. The proof (p. 41, 42) divides by the power of ‖ϕ‖.

In these two papers I did not find: sums of energies (ς = +1); reflections T; an energy E and a detuning that vary along the line; the value at z = 0, which gives gaps and slopes at the same time; exceptional sets in the frequency. These are the points that P413 needs. So the claim of novelty survives in a smaller form.

*Corrected text (replace the quoted sentence by):*

> For differences of the energies at two phases θ, θ+x (ς = −1, T = id, E = 0) a lower bound proportional to the distance of the phases, and its proof by dividing the resultant of two clusters of eigenvalues by the product of the distances, are due to L. H. Eliasson (Acta Math. 179 (1997), 153–196, conditions (C2), (C6) in Section 4 and the verification of (C6), p. 182–183), who proved pure point spectrum for a.e. phase for every nonconstant analytic v at large disorder. The same tool is used in the multiscale analysis of Cao, Shi and Zhang (arXiv:2603.07180v2, Hypothesis 4, Proposition 2.39), who prove Anderson localization on ℤ^d for every nonconstant analytic v and every Diophantine frequency. I have not found in the literature the corresponding statement for sums and for reflections, with an energy and a detuning that vary along the line, which is what is needed here.

The text mentions Eliasson only in (Q2) (reducibility). It nowhere says that localization for one particle with a general analytic v at large disorder was known. The corrected text says this. One sentence in 13.2 or at the beginning of Section 17 should point to it.

**F2. Section 22.6 (line 1379), wording. Trivial.** The text says that BK, Theorem 2.3, "assumes in addition that v is analytic in a strip of width 20". BK assume "a bounded analytic extension into |Im z| ≤ 20". *Corrected text:* "assumes in addition that v has a bounded analytic extension to |Im z| ≤ 20". (BK remark after their theorem that this condition "is technical and can possibly be removed with some extra work". Their Theorem 2.2 has no such condition.)

**F3. Section 23.9 item 5 (line 1553), clarity. Trivial.** The list begins "c₀; M₁, λ₁; M₂, λ₂; …". By 23.2 the numbers M₁, λ₁ are needed for c₀ and for c₀/2. *Corrected text:* "c₀; M₁, λ₁ (for c₀ and for c₀/2; take the larger numbers); M₂, λ₂; …".

**F4. Section 22.6 together with Lemma 14.1 (lines 875, 1379), credit. No influence on any proof.** *(Found by the auditor of Sections 13 to 19, see `AUDIT-C.md`. I had missed it. I checked it in the source of BK, arXiv:1811.09692v2, and it is right.)* The text does not say that BK, Section 3, contains a forerunner of Lemma 14.1(ii):
- BK, Lemma 3.1: a level set of v(θ₁)+v(θ₂) contains a line segment only if E = 0 and v is symmetric, and the segments are those of the two symmetries. The proof is the same as in 14.1(ii) (equal smallest periods, then equal mean values).
- BK, Lemma 3.4 and Corollary 3.5: for symmetric v, two-sided bounds for the maximal derivative of θ ↦ v(θ)+v(aθ+b) by the distance of (a,b) to the resonant lines.
- BK, Theorem 3.9: a sublevel estimate for 0 < |E| ≤ 3, with an exponent that tends to 0 as E → 0.

*Corrected text (add to 22.6):*

> Lemma 14.1(ii) has a forerunner in BK, Section 3. That v(x)+v(y) is constant on a segment only on the lines y = Tx, T ∈ G₊₁, and only with the value 0, is BK, Lemma 3.1. For symmetric v two-sided bounds for the maximal derivative along a line, in terms of the distance to these lines, are BK, Lemma 3.4 and Corollary 3.5, and BK, Theorem 3.9, is a sublevel estimate for 0 < |E| ≤ 3 whose exponent tends to 0 as E → 0. In Lemma 14.1(ii) E is a part of the distance 𝔬_ς, and the constants do not depend on E.

**F5. Section 22.5 item 7 (line 1377), first arrow. Trivial.** *(Found by the auditor of Sections 13 to 19, checked by me.)* The text says "Lemma 14.1, Corollary 14.2 → Section 15". Section 15 uses only Lemma 14.1(i). Parts (ii), (iii) and Corollary 14.2 are used for the initial scales in 17.2, and part (ii) also in Lemma 20.2. *Corrected text:* "Lemma 14.1(i) → Section 15, (A)\_M for M ≥ M₁ (induction over scales) → Lemmas 16.1, 16.2. These and, for the initial scales, Lemma 14.1(ii), (iii) and Corollary 14.2 → Section 17, …; Lemma 14.1(ii), (13.3) → Lemma 20.2 (initial scales of (L)\_M)." There is no circle.

**Remark (optional). Section 24.1 (line 1573) and 12.3 item 3 (line 783), the sentence quoted from the unrefereed text P412, Theorem 2(b).** The sentence is true. The following proof works for every v of type II, every φ ≡ ½+kω, u = f(k), every λ > 0 and every ω, and it can replace the reference. (The auditor of Sections 9 to 12 found the same argument, see Section 6 of `AUDIT-B.md`.)

> Let D = {n₁−n₂ = k} and χ(n) = (−1)^{n₂} on D, χ = 0 off D. Then Hχ = uχ, as in Remark (2) of 1.2. Since H is bounded on ℓ¹(ℤ²), e^{−iTH}δ_n is in ℓ¹ and Σ_lχ(l)⟨δ_l,e^{−iTH}δ_n⟩ = e^{−iTu}χ(n) for all T. Let n ∈ D, and suppose that sup_TΣ_l(1+|l|)^q|⟨δ_l,e^{−iTH}δ_n⟩|² < ∞ for some q > 1. By the Cauchy–Schwarz inequality, and because Σ_{l∈D}(1+|l|)^{−q} < ∞, there is L such that the terms with |l| > L contribute at most ½ to the sum, for all T. Multiply the rest by e^{iTu} and take the mean over T ∈ [0,𝒯], 𝒯 → ∞: |Σ_{|l|≤L}χ(l)⟨δ_l,P_uδ_n⟩| ≥ ½, where P_u is the projection onto ker(H−u). So u is an eigenvalue of H.
>
> Now fix f(j) for j ≠ k. Let H⁰ = H−u1_D; it does not depend on u. If Hψ = uψ, ψ ∈ ℓ², ψ ≠ 0, then H⁰ψ = u1_{D^c}ψ. Here 1_{D^c}ψ ≠ 0, since a solution supported on D has constant modulus on D. Because H⁰ is symmetric, the vectors 1_{D^c}ψ that belong to different u are orthogonal. Let Π_u(θ₁) be the projection onto the closed span of these vectors for given u and θ₁. (It is the range projection of 1_{D^c}P_u, so it is a measurable function of θ₁.) Then Σ_u∫₀¹⟨δ_m,Π_u(θ₁)δ_m⟩dθ₁ ≤ 1 for every m ∈ ℤ². So for all u outside a countable set Π_u(θ₁) = 0 for a.e. θ₁, that is, u is not an eigenvalue for a.e. θ₁, and for these θ₁ all moments of order q > 1 of e^{−iTH}δ_n, n ∈ D, are unbounded in time. ∎

*Information for 12.4* (the author writes that he could not read it): V. Chulaevsky, J. Spectr. Theory 14 (2024), 891–931, doi 10.4171/jst/491, is open at ems.press. According to its introduction (p. 893) the hull functions of the potential "are not even continuous". A later paper of the same author, J. Spectr. Theory 16 (2026), 1109–1142, doi 10.4171/jst/600, solves an inverse spectral problem for interacting fermions with limit-periodic potentials, with remarks on a special class of quasi-periodic ones: there the potential is constructed and not given. So neither paper treats a given analytic v. (I read the introductions and the passages on quasi-periodic potentials.)

## 4. What was done

- I read the whole text. I derived Sections 20 to 24 line by line. Every "as before, with these changes" was written out against Sections 5.1, 6, 7, 8, 9, 10, 11. I repeated this several times, each time from the text and not from my notes.
- I also derived Sections 13 to 19, because 23.3 to 23.5 repeat the proof of Section 17 with ω as the parameter and cannot be checked without it. I found no error there. This is not a verdict on these sections; they are the subject of `AUDIT-C.md`.
- I checked that the statements of the other parts are used exactly as they are stated: Lemma 14.1 (ii), (iii); (A)\_M and Lemma 15.3; Lemmas 16.1, 16.2; Proposition 17.1; Lemma 18.1; Proposition 18.2 (offsets e^{−M^{1/5}} ≤ 𝔬 ≤ 1, directions ⅛ ≤ max|e_i| ≤ 8); Proposition 19.3; Lemmas 6.1, 6.2, 6.3, 8.1, 8.2; (Q5).
- (Q5) is BK, Theorem 5.1. I derived its proof completely, with the argument of the Appendix of the text in place of the step that is short in BK. It is correct in the form in which (Q5) is used.
- For the crossing lemma I give a second derivation of my own (Section 6).
- I ran numerical tests (Section 7). They are not proofs, and no verdict rests on them.

*General points.* No constant is used before it is chosen. No constant depends on λ, f, φ, θ or on the scale. The sets 𝒢_λ and Ω_φ may depend on λ, and the text says so. I found no unstated genericity or smallness assumption. The only sentence that says more than what is true is the one in F1.

*Attempts to break the statements.*
- φ ≡ ½ and φ ≡ ½+kω with v of type II: bounded solutions without decay at E = f(0) and E = f(k). The first case is excluded by (23.1), the second by (13.3).
- 2θ₁+φ ≡ 0 with v odd and f = 0 on the even integers: a bounded solution at E = 0 without decay, for every ω. It is excluded by "E ≠ 0" in (a) and by "a.e. θ₁" in (b).
- f = 0 (separable operator): at exact resonance the energy 0 has infinite multiplicity. This agrees with (a) and (b).
- A critical point of v at the phase of exact resonance: there the slopes are not controlled. Theorem 3 excludes such φ, Theorem 4 treats them by 23.7.

None of these contradicts a statement of the text.

## 5. Record of the check, in eight groups of questions

### (a) Section 20

*Phases.* (20.2) is correct: θ₂−(θ₁+½)−jω = φ−½−(n₁−n₂+j)ω and θ₂+θ₁−jω = 2t+φ+(n₁+n₂−j)ω. The maps with χ(T) = −1 are x+½ (type II) and −x (v odd), and no others.

*Lemma 20.1.* The offset is 𝔬 = e^{−M^{1/5}}. For type II the resonance would need ‖φ−½−lω‖ ≤ 𝔬 with |l| ≤ exp(M^{1/6})+3M/4. By (13.3) this distance is ≥ c₀(1+exp(M^{1/6})+M)^{−1.01} > 𝔬. For odd v there are at most 1.5M+1 values of j, and the set of t has measure ≤ 4M𝔬.

*Lemma 20.2.* The offset uses E−W(y), and |E−W(y)| ≤ E_max+m ≤ 2E_max, as Lemma 14.1(ii) requires. In the windows of strip sites |y₁−y₂| ≤ 5M. So (13.3) gives 𝔬₁ ≥ c₀(1+5M)^{−τ} for type II. For odd v 𝔬₁ also contains ‖2t+φ+(y₁+y₂)ω‖, which is ≥ δ for most t. If v has neither symmetry, 𝔬₁ = 1.

*Lemma 20.3.* After replacing v by a trigonometric polynomial of degree ≤ M², J^{pol} is a quotient of trigonometric polynomials of degree ≤ CM⁴ with positive denominator. So the bad set is a union of ≤ CM⁴ arcs, and its measure is ≤ e^{−M^σ}. By the Diophantine condition each arc is visited at most once. The count is (6M+1)(4M+3)²·CM⁴ ≤ M⁸, for every t.

*Lemma 20.4.* The potential is replaced by an algebraic polynomial of degree ≤ M² on [0,2]. The bad set 𝒜 is closed and semialgebraic, and the sum of the degrees is ≤ CM⁴+CM. By Proposition 18.2 with 𝔬/2 every segment in 𝒜 has length ≤ √2e^{−M^{σ₀}}. This is < c₀(2L)^{−τ} ≤ min_{1≤|k|≤2L}‖kω‖ because L ≤ exp(M^{σ₀}/4). So (Q5) applies with δ₀ = 0.01, for the four translates j ∈ {0,1}². It gives CM^{C′}L^{0.78} ≤ ½L^{4/5} for L ≥ M^{1/ε_a}. The number ε_a is absolute because C′ is absolute. The resonance conditions in 𝒜 hold for all n ∈ Q_L(x): for type II by (13.3), for odd v by (20.4), which contains exactly the needed range |j−x₁−x₂| ≤ 2L+M.

*Lemma 20.5.* In Lemma 6.2 the disc is used only for the Cauchy estimate that defines C_A and for r ≤ ρ₁/2. The change is correct.

### (b) Section 21, compared with Section 9 step by step

*Which antidiagonals are in exact resonance.* 2t_\*+φ+pω ≡ 0 and x_\* = t_\*+⌊p/2⌋ω give 2x_\* ≡ −φ (p even) or 2x_\* ≡ −φ−ω (p odd). So x_\* is one of the four phases −φ/2, −(φ+ω)/2, and these plus ½. There are no others, and they do not depend on N.

| Step in Section 9 | Change for odd v | Check |
|---|---|---|
| 9.1, basis | eigenfunctions of Proposition 19.3 at x_\*, decay rate 1 instead of 5, factors 𝓁_i instead of powers of k; centres may coincide | at most 5k centres with \|a_i−p/2\| ≤ k and 5K₀ with \|a_i−p/2\| ≤ K₀; powers of 𝓁_k are ≤ exp(m₀^{1/2}) and negligible against η₀, ρ, e^{±K} |
| (9.3), reflection | (21.2) | recomputed; uses only v(−x) = −v(x) and 2t_\*+φ+pω ≡ 0 |
| (9.4), gaps | \|e_{ij}\| ≥ (𝓁_i𝓁_j)^{−1}, i ≠ j | from (19.1), that is from (t1) and (t2) |
| (9.5) | e^{−k/5} and e^{−k/12} | the sum over the centres converges because log 𝓁(r) grows more slowly than every power of r |
| (9.6) | K₀ = ⌈60K⌉ | ‖W_kΦ_i‖ ≤ Ck𝓁_k²e^{−2\|a_i−p/2\|} ≤ e^{−110K}, so q = e^{−100K} is right |
| (9.7) | 𝗋 ≤ m₀⁸+5K₀ | same proof with Lemma 20.3, (21.4), (21.3) |
| (9.8) | D(s) = s·diag(g_i)+diag(d_i(s)), d_i = O(\|s\|³); the variable is u = s | D(s) is diagonal on all flat modes; d_i goes into ℛ, and the bound ‖ℛ‖ ≤ (C₁₃/η₀)(q+\|s\|²) keeps its form |
| 9.4 (a), (b) | g_min ≥ 𝓁_k^{−1} | (9.11), (9.12), (9.13) recomputed; they need only \|E\| ≤ u₀g_min/4, q much smaller than η₀\|E\|, and ρ/η₀ much smaller than g_min |
| 9.5 | reference point s₁ ∈ [ρ/25,ρ/20] ⊂ [ρ/32,ρ/16] | uses \|g_i\| ≥ 𝓁_k^{−1} also for the near flat modes; true here by (t3), and removed in 23.7 |
| 9.6 | none | (8.1) with 𝗇 = 2𝗋: defect 𝗋 on each side of 0, no zero at 0 |
| 9.7 | \|E\|/(4C_v) instead of \|E\|/(8π); ≤ 5k eigenvalues | K²Ξ ≤ CN^{6σ+0.02} ≤ N^{0.025} |

*Slopes near the crossing.* The monotonicity (9.12) itself needs no slope. The zero-free region (9.11) needs a lower bound for the slopes of the far flat modes (|a_i−p/2| > K₀). In 21.2 the slopes of the near flat modes enter only in 9.5.

*Monotonicity after division by the detuning.* 𝖬(s) = 𝖲̂(s)/s has the derivative E/s²+(ℛ(s)/s)′, and the second term is ≤ |E|/(4s²) in norm for |s| ≤ u_\*. So sgn(E)𝖬 increases on each side of 0. The sign of a slope plays no role.

*Lemma 8.2* is used for |E| < e^{−K} with u_m = e^{−K/4}. Its hypothesis is a bound |F| ≤ e^Ξ in the annulus u_m/2 < |u| < ρ, and this is (9.16). I derived the lemma again; it is correct. The interval |s| < u_m that is given up has length 2e^{−K/4}, which is allowed.

### (c) Section 22

*Proposition 22.1.* The numbers fit: 48ε ≤ 0.6c₃ < 0.8c₃; 6ε/ε_a ≤ 0.3c₃; 12ε/σ ≤ 1.2·10^{−6} ≤ c₃/25; 0.03σ₀ = 1.2·10^{−4} ≥ 3σ = 3·10^{−5}. In Step 2 there are ≤ 22N pairs (p,t_\*). The items 1 to 4 of (D1) cover all sites of Q_N(x₀). In item 2 the two sites n₁−p′ and p−n₂−p′ have the distance |n₁+n₂−p| > m₀ and modulus ≤ 10N ≤ exp(m₀^{σ₃}), so (t2) at x_\* applies. Then |e+e′−E| ≥ exp(−2m₀^ζ)−ρ² ≥ exp(−2m₀^β), which is the hypothesis of Lemma 18.1.

*Proposition 22.2.* The truncated function v^{[N]} has degree ≤ 𝖽 = ⌈(log N)^{3C₄}⌉. The discriminant has ≤ 2𝖽N(2N+1)⁴ ≤ N⁶ zeros, so |𝒵_N| ≤ N^{−92}. The potentials stay bounded, because |Im(n_is/𝖶)| ≤ 5ρ₁ < ρ₀. The definition of 𝐁_N(θ) uses the eigenvalues of the truncated matrix but the good sites of the original operator, and this is what 22.3 needs.

*22.3.* The truncation error is ≤ e^{−M²}, which is much smaller than e^{−γ_MM−M^b}. So the eigenvalue Ẽ′ can replace E′.

*22.4.* c₀(ε₀) is chosen first, so that ω ∉ DC(c₀) and the failure of (13.3) cost ≤ ε₀/4 each. Then M₃ is chosen after M₂ such that the failure of (20.1) costs ≤ ε₀/4. For fixed ω each of the two pairs of maps with slope −½ covers a period once, so each pair contributes 2|[0,1]∖Typ_ω(M₃)|, as the text says. 𝒢_λ is a Borel set by Lemma 19.2(ii). It does not depend on f, because Typ_ω depends only on v, λ, ω. The null sets in (a) and (b) depend on f, and the theorem allows this ("for all f", then "a.e. ω" and "a.e. θ₁").

*22.5.* All items are correct. The exponents in item 4 satisfy the stated inequalities.

### (d) Section 23

*23.1.* If v is not odd, only DC(c₀) and (for type II) (13.3) are needed. For j = 0 (13.3) follows from (23.1) and c₀ ≤ ε₁. For j ≠ 0 the excluded ω have measure ≤ 2c₀(1+|j|)^{−τ}. The reduction is complete.

*23.2, windows.* For ω ∈ 𝖨_M only (23.4) is needed, that is, differences of sites ≤ 40M. (A)\_{M′} is used only for M′ ≤ 20M. The windows shrink with M but always contain the same ω₀ ∈ DC(c₀), and 𝖨_M ⊂ 𝖨_{M̃}. So all statements of the scale M̃ are available on 𝖨_M.

*Proposition 23.1.* For t ∈ D(t_k,10r₀) the total displacement is ≤ 90r₀+3r₀+120M^{−2}r₀ < 100r₀ = e^{−9m}, so (23.5) applies. The lines at the sites a, |a| ≤ 3M, have slopes μ₁+aκ with |aκ| ≤ 6M^{−2}, and M^{−1/2}+6M^{−2} ≤ M̃^{−1/2}. So the hypothesis on the slopes passes from M to M̃. The reflection functions 2x(t)+k′ω(t)−c have slopes ≥ 2/9 in modulus. In 17.6 the functions d_{T,j,q} stay affine. I went through all steps of 17.2 to 17.6 with ω(t).

*Lemma 23.2.* For 1 ≤ |k| ≤ 3B an interval of length 1/B contains a set of measure ≤ (|k|/B+2)·2δ/|k| ≤ 6δ on which ‖α+kω‖ < δ. The case k = 0 occurs only for the reflection, and there (23.3) gives the distance ≥ ε₁. So for every pair of sites the condition of exact resonance is a nontrivial condition on ω, except in the case excluded by (23.1).

*Proposition 23.3.* Initial scales: the faster of the two phases has slope exactly ±1 after rescaling, and B′ ≥ ½ because b ≠ b′. (23.6) follows from Lemma 14.1(ii) and (23.3). Induction step: the good points come from (Γ)\_{M̃} for sites with modulus ≤ 2M̃³ and from Lemma 23.2 at the scale M̃ for 2M̃³ < B ≤ 3M³. This needs 3M³ ≤ exp(M̃^{σ₃}), which is true for M ≥ M₆ with a huge M₆; that is allowed. The loss exponent is 2σ₀+12η+ζ/2 = 0.22 < ζ = 0.4. The numbers of cases, e^{20m} and e^{30m}, are beaten by e^{−K} with K = M^{2σ₀}.

*Lemmas 23.5, 23.6.* At most 2M³ windows cover [0,1]∩DC(c₀). In each window at most 4B intervals of length 1/B are needed for sites of modulus B. The sum over the ≤ Cexp(2M^{σ₃}) pairs of sites is harmless because σ₃ < σ₀. In Lemma 23.6 (t3°) replaces (t3) for |a_i| ≥ C₂₀, because the scale 64M_a used in Proposition 19.3 satisfies |a| ≥ (64M_a)³ for large |a|.

***Is the measure of the excluded ω small for every φ, uniformly in φ?*** Yes. The bound is |[0,1]∖Ω_φ| ≤ ε₀/4+4Σ_{M≥M₃}e^{−M^{σ₃}}+ε₀/4 (the last term only for type II). M₃, C₁₉, C₂₀, M₄, λ₀ depend on v, R, m, ε₁, ε₀ only. φ enters the estimates of 23.2 to 23.6 only through x₀, and they hold for all real x₀ with (23.3).

*Proposition 23.7.* The slopes of the near flat modes are used nowhere outside 9.5. I checked this for (9.7), (9.9), (9.11), (9.12), 9.6 and 9.7. The new proof of 9.5 is correct. Lemma 20.1 may be applied to all sites of 𝐐, also to those near the diagonal, because it is proved for every n with |n₁−n₂| ≤ exp(M̃^{1/6}) and the operator is the free one. (23.9) follows because 𝐯 is tiny on supp W_k. The estimates ‖𝐯_0‖ ≤ C𝓁_k²ρ and ‖𝐯_f‖ ≤ C𝓁_k³ρ are correct. They use that 𝖵(s₁) is diagonal on the flat modes and that δ₂ is much smaller than ρ²; this holds because M̃ is much larger than m₀.

*23.9 item 4.* (α), (β), (γ) are true as stated.

***φ = ½ and type II: does the proof fail for exactly the right reason?*** Yes. (23.1) is used in two places: in (13.3) for j = 0 (Section 20, sites near the diagonal), and in (23.3) (Lemma 23.2(iii), Proposition 23.3). For φ ≡ ½ both numbers, ‖φ−½‖ and ‖2x₀−½‖, are 0. In the first place the amplitude on the diagonal vanishes. In the second place h(x_\*) commutes with the reflection n ↦ −2κ₀−n of ℤ; its eigenfunctions are even or odd, the slopes are 0, distant modes come in pairs with the same energy, and (t2) is false for every ω. In both places the resonance does not depend on ω, so no choice of ω helps. And the statement itself is false there: ψ(n) = (−1)^{n₂} on the diagonal solves Hψ = f(0)ψ for all ω and θ₁.

### (e) Energies near the excluded values f(k), k ≠ 0

If f(k) ≠ 0, these energies need no separate argument for general v. They are treated together with all energies |E| ≥ 𝔬, where 𝔬 = ρ² = e^{−2m₀} at the scale N, at the following places.

1. *Lemma 20.2.* On the line n₁−n₂ = k the function of t is v(t+y₁ω)+v(φ+t+y₂ω)−(E−f(k)/λ), and E−f(k)/λ may be 0. The lower bound does not come from the energy. It comes from the distance of the two phases to exact resonance: ≥ c₀(1+5M)^{−τ} by (13.3) for type II, and ≥ δ for most t for odd v.
2. *Lemma 20.3.* At every t at most M⁸ strip sites with |n₁+n₂−j| ≤ exp(M^σ/4) are bad, whatever E is. The sites on the lines n₁−n₂ = k, |k| ≤ R, are strip sites.
3. *Lemma 20.4.* On the windows of free sites the interaction is 0, so f(k) plays no role there. Only |E| ≥ 𝔬 is used, and no condition on t is needed.
4. *Proposition 22.1, Step 1*, with 𝒯 = ℝ/ℤ.
5. *Propositions 22.2 and 22.3* with δ′ = 1/i ≤ |f(k)|/(2λ).

If f(k) = 0, or if E is close to 0, Step 2 of Proposition 22.1 (the crossing lemma) is used. It makes no assumption on f(k)/λ−E. All bounds are uniform in f, so λ₀ does not hide a lower bound for |f(k)|.

I checked Theorem 4(a) for these energies along this chain. It is correct. For type II the condition (13.3) with j = k, |k| ≤ R, is what is really needed: for φ = ½+kω the function (−1)^{n₂} on the line n₁−n₂ = k is a bounded solution with E = f(k).

### (f) Section 24 for general v

The changes are: Lemmas 20.1, 20.3, 20.4, Proposition 22.1 and (for odd v) 23.7 replace their models in Part I; v is replaced by v^{[N]} with 𝖽 = ⌈(log 𝖶_N)^{3C₄}⌉ in the matrices whose eigenvalues are used; M_♯⁶ becomes M_♯⁸; the truncation error e^{−M²} is added in Lemma 24.2. I checked:
- 𝖽 is still at most a power of log N, so |𝒵_N| ≤ ½N^{−2}.
- 𝔬 = δ′\_N/2 = 2exp(−M₀^{1/5}) is exactly the smallest offset allowed in Lemma 20.4, and |E₀| ≥ 5δ′\_N/8 ≥ 𝔬.
- (24.3): 6εC₄ = σ/4 and M₀ ≥ (log N)^{25/σ}.
- In Lemma 24.3, M′ ≤ 2(log N)^{2/σ} is small against (log N)^{5/σ}, so δ′\_N is small enough for (5.1).
- In 24.4 the alternative is applied with all i ≥ N, and the annuli overlap because 𝖶_{i+1} ≤ 4𝖶_i.
- (24.5), (24.6), and the exponent in (e): 6ε/100 > ε/20.

All correct. The energies near f(k), k ≠ 0, with f(k) ≠ 0 are covered by |E| ≥ δ′\_N.

### (g) Order of the constants

c₀(ε₁,ε₀) → M₁, λ₁ (for c₀ and for c₀/2) → M₂, λ₂ → M₅, λ₅ → M₆, λ₆ (these also depend on ε₁) → M₃ → C₁₉, C₂₀ → M₄ → λ₀ = max{λ₂,λ₆,exp(2M₄^{1/ε})}. The numbers ε, σ, c₃, ε_a are absolute. C₁₉ and C₂₀ depend on M₃. M₄ is chosen after them, because Proposition 23.7 holds for N ≥ C with C depending on M₃ and ε₁. λ₀ is chosen last, and no earlier constant depends on λ: the exceptional sets depend on λ, but the bounds for their measures are the same for all λ ≥ max{λ₂,λ₆}. **Nothing is circular.**

### (h) Novelty and credit

- *BK, Theorem 2.2.* For asymmetric v it gives localization at all energies, for every (θ₁,θ₂) and every interaction of low complexity, for ω in a set whose complement has measure < ε. There is no assumption on the strip. So the sentence "If v is not symmetric, Theorems 3 and 4 contain nothing new for the problem of BK" is right and fair.
- *BK, Theorem 2.3.* It excludes the energies within λexp(−(log λ)^μ) of the values of U. The quotation from their introduction and the correction of the phases θ₁ = θ₂ = 1/4 in their Remark 2.4(5), made in 1.2, are right.
- *Goldstein–Schlag* (math-ph/0501005v2, math/0511392v3), *Goldstein–Schlag–Voda* (1610.00380v1): the credit in 22.6 agrees with the abstracts.
- *Liu* (2007.00578v1, Theorems 3.20, 3.21; 2212.02411v1, Theorem 4.6): the hypothesis that v is nonconstant on every line segment is quoted correctly. It excludes symmetric separable potentials.
- *Jitomirskaya–Liu–Shi* (1908.03805v1): the quotation is in the paper.
- *Missing:* Eliasson 1997 and Cao–Shi–Zhang 2026, see F1; BK, Section 3, see F4.
- *Search.* I searched arXiv (last search 30 December 2026, submissions up to 29 December) and looked at the 17 papers that cite BK according to OpenCitations. I found no paper that proves localization, or its absence, at the energies excluded by BK, Theorem 2.3. So the main claim of novelty (symmetric v, energies near 0 and near the values of f) stands as far as I can see. Semantic Scholar and OpenAlex refused my requests (rate limit). Frahm–Shepelyansky, arXiv:1509.02788v2, which BK quote, report delocalized pairs in numerical work at moderate λ; this does not contradict theorems for λ ≥ λ₀.

Optional further credit for one particle (abstracts read, the third in part): Klein, math-ph/0312073v1 (Gevrey potentials with a transversality condition, most ω); Forman–VandenBoom, 2107.05461v1, and Cao–Shi–Zhang, 2303.01071v2 (C²-cosine-like potentials, two crossing branches of eigenvalues).

## 6. Second derivation of the most critical step

The most critical step is the crossing lemma (9.3 to 9.7, 21.2): the lower bound for F = det T/det T̂ with a loss that does not depend on the number of far flat modes. The following derivation uses neither analytic branches of eigenvalues nor Hall's theorem.

*Setting.* 𝖲̂(s) = sG−E+ℛ(s) for |s| ≤ 3ρ/2, G = diag(g_i), |g_i| ≥ g_min, ℛ holomorphic, ℛ(s̄) = ℛ(s)\*, ‖ℛ(s)‖ ≤ A(q+|s|²), A = C₁₃/η₀, e^{−K} ≤ |E| ≤ ρ². Let s_\* = (|E|/(44A))^{1/2}.

**A. Inverse detuning.** Put w = 1/s and 𝖭(w) = w𝖲̂(1/w) = G−Ew+L(w), L(w) = wℛ(1/w). Then L′(w) = ℛ(s)−sℛ′(s). Cauchy's estimate on the circle |z−s| = |s|/2 gives ‖L′(w)‖ ≤ A(3q+(11/2)|s|²) ≤ |E|/4 for 0 < |s| ≤ s_\*, if 3Aq ≤ |E|/8. This holds because q = e^{−100K}.
- For real w, sgn(E)𝖭 decreases with speed ≥ ¾|E|.
- For non-real w and a unit vector f, Im⟨f,𝖭(w)f⟩ differs from −E·Im w by at most ½·(|E|/4)·π|Im w|. (Join w̄ to w by an arc of the circle |·| = |w|.) So it is not 0.
- At s = 0, ‖ℛ(0)‖ ≤ Aq ≤ |E|/24.

So for |s| ≤ s_\* the matrix 𝖲̂(s) can be singular only at real points s ≠ 0. For s_\* ≤ |s| ≤ ρ we have |E| = 44As_\*² ≤ (44A|E|)^{1/2}|s| ≤ g_min|s|/4, and therefore ‖𝖲̂(s)^{−1}‖ ≤ 2/(|s|g_min).

**B. Interlacing by inertia.** Let N_f(J), N_g(J) be the numbers of zeros of f = det T and g = det T̂ in J, and n₋ the number of negative eigenvalues. Because the derivative of 𝖭 is definite, the order of a zero of g equals dim ker T̂, and n₋(T̂) changes by exactly this number, in the same direction for all zeros on one side of 0. So N_g(J) = |Δ_Jn₋(T̂)| if J does not contain 0. For f only an inequality is needed: the order of a zero is ≥ dim ker T, so N_f(J) ≥ |Δ_Jn₋(T)|. Cauchy interlacing gives 0 ≤ n₋(T)−n₋(T̂) ≤ 𝗋. Hence N_f(J) ≥ N_g(J)−𝗋 on each side of 0, and N_f(J) ≥ N_g(J)−n with n = 2𝗋 for every compact interval J ⊂ [−s_\*,s_\*].

**C. One Herglotz function.** Let N_f(x), N_g(x) count the zeros in [−s_\*,x], D = N_f−N_g, and D\* = max(0, running maximum of D). By B, 0 ≤ D\*−D ≤ n. D\* jumps only at zeros of f, by at most their multiplicity. Remove from the zeros of f in [−s_\*,s_\*] those at which D\* jumps (as many as the size of the jump). The counting function of the rest is N_g+D−D\* ∈ [N_g−n,N_g]. Add j ≤ n points at s_\*, so that the numbers of zeros and poles agree. Let ζ_i be the resulting points and π_i the zeros of g. Then

  Φ₁(u) = ∏(u−ζ_i)/∏(u−π_i) = exp(∫κ(x)dx/(x−u)), 0 ≤ κ ≤ n, supp κ ⊂ [−s_\*,s_\*].

In the upper half-plane 0 ≤ Im log Φ₁ ≤ nπ. So Ψ = Φ₁^{1/n} and −1/Ψ map it to its closure, and −1/Ψ+1 = ∫dμ(x)/(x−u) with a positive measure of mass n^{−1}∫κ ≤ 2s_\*. The weak type bound |{|∫dμ/(x−u)| > Λ}| ≤ 4‖μ‖/Λ with Λ = e^K gives |Φ₁| ≥ (1+e^K)^{−n} on ℝ outside a set of measure 8s_\*e^{−K}. For |u| ≥ 2s_\*, |log|Φ₁(u)|| ≤ 2n. The number of poles does not occur.

**D. The holomorphic remainder.** F₁(u) = ((u−s_\*)/ρ)^jF(u)/Φ₁(u) is holomorphic in D(0,ρ). We have |F₁| ≤ e^{Ξ+2n} on |u| = ρ/2 and |F₁(u₁)| ≥ e^{−Ξ−7n} at the reference point. Lemma 6.1 gives |F(u)| ≥ exp(−30K(Ξ+7n)−2Kn) on [−ρ/16,ρ/16] outside a set of measure (ρ+8s_\*)e^{−K}. This proves Lemma 8.1 again, with slightly different constants.

**E. Energies |E| < e^{−K}.** Here F is controlled only in an annulus. The maximum 𝔐(r) of log|F| on |u| = r is convex in log r, which gives 𝔐(r) ≥ −Ξlog(ρ/u_m) down to r = u_m. A chain of discs from u₁ to the radius u_m would multiply the loss by a constant in each dyadic step, that is, by a power of ρ/u_m. This would be too much. So the three circles theorem is really needed, and Lemma 8.2 uses it correctly.

**F. Reference point without slopes (23.7).** Choose s₁ ∈ [ρ/25,ρ/20] such that all sites of supp W_k are M̃-good for H^{W_k} and all sites of 𝐐 are M̃-good for the free operator. Suppose that a normalized vector 𝐯 satisfies ‖T(s₁)𝐯‖ < e^{−3M̃}. By the first property 𝐯 is tiny on supp W_k, so it is an approximate null vector of the free operator, and by the second property it is tiny on 𝐐. On the other hand, up to O(𝓁_k³ρ) it is a combination of near flat modes, because the far flat modes have slopes ≥ 𝓁_k^{−1} and the other modes have energies ≥ 𝓁_k^{−2}. The near flat modes live in 𝐐. This is a contradiction. No slope of a near flat mode is used.

With A to F the end of the proof is as in 9.7.

## 7. Numerical tests (not proofs)

The scripts and their outputs are in `checks/main-audit-d`. All computations are in double precision, so numbers below 10^{−13} are rounding errors.

| Test | What was tested | Result |
|---|---|---|
| N1 | (21.2) and the form of D(s) for four odd v, both branches t_\*, t_\*+½ | reflection and spec h(φ+t_\*) = −spec h(t_\*) up to 6·10^{−14}; \|D_ii(s)−sg_i\|/s³ between 10 and 122. For sin and φ = ½ the smallest slope is 4·10^{−16}, as it must be |
| N2 | monotonicity (9.12) and interlacing (9.17) in 16 toy crossings (boxes 19², 20², λ = 40 to 60, E = ±10^{−4}, ±10^{−6}) | derivative ≥ 1.51 times the required bound; 0 ≤ n₋(T)−n₋(T̂) ≤ 𝗋 always. If q is of the size of \|E\|, monotonicity fails: the hypothesis is really used |
| N3 | gaps of distant modes and slopes at the phases of exact resonance, 400 random ω, λ = 30, M = 50, 100, 200 | the median of the smallest gap is between 6·10^{−7} and 3·10^{−4}, also if v has a critical point at t_\* (then the smallest slopes are only about λ^{−2}) and for odd v that is not of type II at φ = ½. For sin and φ = ½ the median gap and slope are 0 up to rounding |
| N4 | step C of Section 6, 400 random configurations | largest measure 0.479 of the bound; largest \|log\|Φ₁\|\|/n = 1.06 (bound 2) |
| N5 | eigenvectors near E = 0, f(0), f(1) in a box 61², λ = 30 | localized for odd v (φ = 0.37) and for sin (φ = 0.30), rms spread ≤ 1.0. For sin and φ = ½ extended along the diagonal near f(0) (rms spread up to 32), localized near 0 and f(1) |
| N6 | v = c(sin2πx+0.35cos6πx) (type II, not odd), φ = ½+kω+δ, k = 0, 1, 2 | for δ = 0 extended states near f(k) (rms spread 24 to 30); for δ ≥ 0.01 rms spread ≤ 1.01. So near f(k) the distance of φ to ½+kω decides, as the proof says |
| N7 | smallest gaps against the Diophantine constant of ω, 800 random ω | the very small gaps come from ω with a small Diophantine constant: for M = 200, φ = 0.37 the 1% quantile is 4·10^{−15} for all ω and 3.5·10^{−8} for ω with constant ≥ 0.03. For sin and φ = ½ the largest value over all ω of the smallest gap is 5·10^{−7} (M = 50) and 0 up to rounding (M = 100, 200) |
| N8 *(added later)* | eigenvectors near E = 0 on the resonant antidiagonal if a near flat mode has slope exactly 0 at x_\*: odd v = c(sin2πx+a sin4πx), a = 0.4, 0.8, φ = −2x_\* with x_\* at a zero slope of the mode at the site 2, 1, −3; box 61², λ = 30, θ₁ = x_\*+s/2, s from 3·10^{−2} to 3·10^{−5}, with W = 0 and with W ≠ 0 | all eigenvectors with \|E\| < 0.03 localized (rms spread ≤ 0.81), also the 42 to 45 modes on the resonant antidiagonal for s ≤ 3·10^{−3}. For W = 0 the smallest \|E\| there is 11 to 12 times s³. So a vanishing slope makes the eigenvalue very flat, but the eigenvectors stay localized, as 23.7 says |

## 8. Literature read for this audit

- BK, arXiv:1811.09692v2 (source): Sections 1, 2, Theorems 2.2, 2.3 with the remarks; Section 3 (statements, and the proofs of 3.1 and 3.4); Theorem 5.1 with its complete proof, Remark 5.2.
- Eliasson, Acta Math. 179 (1997), 153–196 (Project Euclid): Sections 1, 3, 4, Lemma 7 with the verification of (C2) and (C6), the final statement.
- Cao–Shi–Zhang, arXiv:2603.07180v2 (13 April 2026; v1 of 7 March 2026): Section 1, Proposition 2.18, Hypothesis 4, Proposition 2.39 with its proof. arXiv:2303.01071v2: in part.
- Liu, arXiv:2007.00578v1 and arXiv:2212.02411v1: the theorems named in (h). Jitomirskaya–Liu–Shi, arXiv:1908.03805v1: the quoted passage.
- Chulaevsky, J. Spectr. Theory 14 (2024), 891–931, and 16 (2026), 1109–1142: introductions and the passages on quasi-periodic potentials.
- Abstracts only: Goldstein–Schlag math-ph/0501005v2, math/0511392v3; Goldstein–Schlag–Voda 1610.00380v1; Klein math-ph/0312073v1; Forman–VandenBoom 2107.05461v1; Frahm–Shepelyansky 1509.02788v2; recent one-particle papers Ge–Jitomirskaya 2612.25132v1 (15 December 2026), Fan–Li–Zhou 2612.44182v1 (28 December 2026), Jitomirskaya–Levi–Stoiber 2610.17139v1 (12 October 2026); two-particle papers in physics, among them 2611.13553v1 and 2603.25045v3 (numerical, no proofs).

## 9. Limits of this audit

- Sections 1 to 19 were derived only as far as my part needs them; the verdicts on them are in `AUDIT-A.md`, `AUDIT-B.md` and `AUDIT-C.md`.
- Of the BK paper I checked in full only the proof of Theorem 5.1, which is (Q5); P413 uses no other result of that paper without proof. The proof of Theorem 5.1 uses the theorem of Yomdin and Gromov on the triangulation of semialgebraic sets and standard facts about such sets (numbers of components, coverings). I take these as known.
- The search of the literature covers arXiv, OpenCitations and Crossref only.

[Section 10 of the original report is left out here: it compares the report with internal reports of other AI agents, and it says that F4 and F5 were found by the auditor of Sections 13 to 19 and that because of them only the verdict on 22.5 was changed.]
