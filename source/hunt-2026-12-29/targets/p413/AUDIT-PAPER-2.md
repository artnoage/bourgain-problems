*Report of an AI agent (Grok Bot using Grok Build), 30/31 December 2026, that had no part in writing the paper `papers/p413-localization-all-energies-two-interacting-quasiperiodic-particles.tex` or the text on which it is based. It is about the version of the paper before the corrections (51 pages, sha256 of the .tex `ee62d7623e17fdd33a9c1548ce221ff03b613fd704ab337ea457fecfc3b36756`); line numbers refer to that version. The findings F1 to F5 are carried out in the published version; the corrected sentences of F2 have another wording there. The proof in Section 7.3 is included in the published version; the decomposition in its step 2, which is only sketched here, is proved there with the discriminant and the theorem of Bézout. The programs are in `checks/paper-audit-2/`. No human has checked the paper or this report. sha256 of the original report: `7b1d3cc4043c5f169fb17a0e70325462e2b163aca3e2391e5444554d31b0aa36`.*

# Second audit of the paper "Localization at all energies for two interacting quasi-periodic particles": Sections 5, 6 and 9, introduction and bibliography

**Object.** `p413-localization-all-energies-two-interacting-quasiperiodic-particles.tex`, 1744 lines, 51 pages, sha256 `ee62d7623e17fdd33a9c1548ce221ff03b613fd704ab337ea457fecfc3b36756` (checked). "l. n" is line n of this file. Sections, statements and formulas have the numbers printed in the PDF.

**Scope.** I read the whole paper. My part, line by line: Sections 5, 6 and 9, Subsections 0.1 to 0.6, the bibliography. Because my part rests on the other sections, I also re-derived 0.7 to 0.9 and Sections 1 to 4, 7 and 8. The public notes and the earlier audits were opened only after I had written down my own opinion.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.**

- Theorem 1 is proved. I found no gap and no error in any proof, also not in the two critical places (the crossing at E near 0, and the count of the slopes).
- There are five findings, all outside of the proofs. One sentence is false (F2: it is said twice that the type of the spectrum in a certain window is open; for f = 0 it is known). One constant has to be named (F1), one item is missing in a list (F3), two sentences can be made more precise (F4, F5).

### 1.1 My part

| Statement | Lines | Verdict | Constants depend on |
|---|---|---|---|
| 0.1, normalization, types, 0 ∈ Σ+Σ | 75–96 | VALID | |
| (0.1), (0.2), measure of Ω_φ | 97–112 | VALID | a = min(η, ε/300) |
| **Theorem 1** | 107 | **VALID** | λ₀(v,R,𝔪,η,ε); the null set also on φ, λ, f |
| 0.3 to 0.6 (literature, difficulty, exceptional phases, ideas) | 115–158 | VALID | |
| Proposition 5.1 | 879–885 | VALID WITH MINOR FIXES (F1) | c₃, c₄ are in fact absolute; λ₀ on all data |
| (5.0), (5.0a), good boxes as local inverses | 876–897 | VALID | |
| 5.1, boxes without interaction, initial scales | 899–903 | VALID | C₁ absolute |
| Lemma 5.2 | 906–925 | VALID | τ₄ absolute |
| Lemma 5.3, (5.1) | 928–940 | VALID | τ₄, C₁ absolute, c₄ ≤ τ₄c₃/4 |
| Order of the constants in 5.3 | 951 | VALID | see Section 3 |
| Lemma 5.4 (i), (ii) | 953–969 | VALID | C(v,η,ε); the exponents are absolute |
| Definition "generic", Lemma 5.5 | 971–987 | VALID | ϱ depends on N, λ only |
| Reduction to y_k+ξ, (5.2) | 988–991 | VALID | |
| Proposition 5.6 | 994–999 | VALID | |
| 6.1, (6.1), D(i), J(i) | 1006–1016 | VALID | |
| **Proposition 6.1**, (6.2)–(6.8) | 1037–1104 | **VALID** | C₂, C₆ on v; C₇, C₁₀ on c₉ |
| 6.3, (6.9), (6.10), Steps 5 to 7 | 1105–1166 | VALID | absolute, except in (6.9) |
| 6.4, (X1)–(X5) in Regime A, (6.11)–(6.13) | 1167–1213 | VALID | c′, c_v |
| 6.5, (6.14)–(6.16), pieces, comparison of spectra | 1215–1244 | VALID | C₉ on C₀, c₄, c₂ |
| Definition "nice", **Lemma 6.2** (a), (b) | 1248–1282 | **VALID** | |
| 6.6, (X2), (X4), (X3), (6.17), (6.18) | 1283–1338 | VALID | |
| 6.7, **Lemma 6.3**, (6.19), (X5) | 1340–1384 | **VALID** | C₁₀ ≥ 3C₉, C₉ ≥ 4/c₉ |
| Lemma 9.1 (a), (b) and the remark after it | 1618–1630 | VALID | every λ > 0 |
| Proposition 9.2 | 1632–1642 | VALID | λ₀(v,0,1,¼,ε) |
| 9.2, list of what is not settled | 1644–1652 | VALID WITH MINOR FIXES (F2, F3) | |
| 9.3, quoted results (as quotations) | 1654–1704 | VALID WITH MINOR FIXES (F2, F4, F5) | |
| Provenance | 1706–1718 | VALID | the gap for the audits of this paper is intended |
| Bibliography | 1720–1742 | VALID | |

### 1.2 The other sections (additional check; this is the part of the other auditor)

| Statement | Verdict |
|---|---|
| 0.7 to 0.9; Statement A with the transfer to shifted points and the completed step (4) of its proof; (S1)–(S5); table of constants | VALID |
| Lemmas 1.1, 1.2, 1.3, 1.4, 1.5, 1.6 (a)–(d), 1.7, 1.8, 1.9; (1.1), (1.2) | VALID |
| Lemma 2.1, Proposition 2.2 (a)–(c), Lemma 2.3, Remark 2.4 | VALID |
| Lemmas 3.1 to 3.5, (3.0)–(3.5), Proposition 3.6 | VALID |
| Lemma 4.1, (4.1), (4.2), Lemma 4.2, Proposition 4.3 (a)–(c), (4.2a), Lemma 4.4 | VALID |
| Proposition 7.1, Lemma 7.2, Lemma 7.3 (a), (b), Steps 1 to 5 of 7.2 | VALID |
| 8.1, Proposition 8.1, the spectral argument, Remark 8.2 (a), (b) | VALID |

There are no corollaries and no other numbered statements.

## 2. Findings

None of them affects a proof. "Text" is the corrected text.

**F1. l. 869 (also l. 880, Proposition 5.1). Minor.** "all estimates are uniform in f and in E, |E| ≤ Cλ". By 0.7 the letter C may change from line to line, but here it must be one number for all scales of the induction, and Sections 7 and 8 use the proposition for |E| ≤ (𝔪+5)λ. Every fixed C is possible, so nothing changes in the proof.
Text: "…, |E| ≤ Cλ, where from here to Section 8 the constant in the bound |E| ≤ Cλ is a fixed number C ≥ 𝔪+5 (see 0.7)."

**F2. l. 1648 (9.2(ii), last sentence) and l. 1699 (9.3, "The window", second sentence). Minor, but the sentences are false as they stand.** "The type of the spectrum in this window is open if f(0), or f(k), belongs to the non-interacting spectrum." Counterexample: f = 0. Then f(k) = 0 belongs to the non-interacting spectrum, and the spectrum is pure point: by the first part of the proof of Proposition 9.2, h(θ₁) has pure point spectrum for almost every (ω,θ₁) ∈ Ω₀×ℝ, and so has h(θ₁+φ), for fixed φ and also for φ = ½+kω+η′. A tensor basis of eigenfunctions diagonalizes H.
Text: "If f ≢ 0 and f(0), or f(k), belongs to …", with the remark on f = 0 in brackets; the same condition in l. 1699.

**F3. l. 1652 (9.2, after (iv)). Minor.** The list of what is not settled is not complete: bounds for moments are missing, although 0.1 (l. 95) says that they are not treated.
Text: "(v) Moments. Bounds for the moments of wave packets (dynamical localization) are not proved here; see 9.3 for what is claimed in [N1,N2,N3]."

**F4. l. 1697 (9.3, phase differences near ½+kω). Optional.** In the case (B′) not only λ₀ but also the set of frequencies is the one for R+|k| ([N3, Corollary 10] and its proof). In the case (A′) the set does not depend on R.
Text: "if λ₀ and, in the case (B′), the set of frequencies are taken for R+|k| in place of R, …"

**F5. l. 1656 (9.3). Optional.** "found the parts which they checked valid": the verdict of three of the eight audits (`AUDIT-B`, `AUDIT-D`, `AUDIT-POTENTIALS-A`) is "valid with minor fixes".
Text: "… valid, some of them with minor corrections."

**Improvements that are not needed.** (i) Statement A, the only quoted result on quasi-periodic operators or their frequencies, has a proof of half a page (7.3 below). It could replace the paragraph on step (4) of the proof in [BK] (l. 189) and would make the paper independent of [BK, Theorem 5.1]. (ii) Step 3 of Proposition 6.1 and (6.10) have shorter proofs, see 7.1.

## 3. The constants

I checked the table in 0.9 against every place where a constant is used. The order is:

1. Absolute: δ, b, β, b₁, c₁ = 1/100, 19/20, 9/10, 0.91, 1/4; C₀; τ₃ = 1/(100C₀), τ₂ = 1/(1000C₀), c₂ = 3τ₂; τ₁ ≤ 1/300 and τ₄ < 1/100, small against the absolute exponents in the counting bounds m^C N^{4/5}; C₁ ≥ 400 and ≥ 4/τ₄; c₃ = min(1/(2C₁), c₂/4, 10⁻³); c₄ = τ₄c₃/4; τ₀ = τ₁c₂c₄/10.
2. Depending on v: c_v, then c′, c_\*, c₉ = min(c₂,c_v)/10, C₇ = 4/c₉; C₉ > 4·10⁴C₀, 1/c₄, 1/c₂, 4/c₉; C₁₀ ≥ 3C₉ and large against the exponents in m_x^C; C₂, C₆.
3. a = min(η, ε/300). C_M ≥ 4/c₄, ν = 5.
4. λ₀, last.

No constant is used before it is chosen. The three places where a circle could hide are in order. (1) τ₄ is fixed by l^C N^{4/5} ≤ N^{0.81} with l ≤ N^{2τ₄}, where C is absolute; c₃ and c₄ come later. (2) C₁₀ appears in η(j), and (6.9) needs (log log N)⁴ ≫ C₁₀ log log N; this is a condition on λ₀ only, because C₇ = 4/c₉ does not contain C₁₀. (3) The scale m_x = [(log N)^{C₉}] depends on c₄ through (5.0a), but c₄ does not depend on C₉.

`checks/paper-audit-2/exponents.py` verifies 44 inequalities between the exponents of Sections 5 and 6 in exact rational arithmetic, all of them true. The number λ₀ is astronomically large: already 9/5 > (3/2)(1+N^{−1/10⁴}) for N ≥ (log λ)³ (l. 901) forces log λ₀ > 10^{2300}. The paper says in 9.2(iii) that the conditions are far from any realistic size; this is right and does no harm.

## 4. Section 5

**The parametrization.** On Q_N(p) the operator has the phases (y, y+φ−κω) with y = θ₁+p₁ω, κ = p₁−p₂, and the box Q_m(p) inside A_N^κ(y;E) belongs to (y+p₁ω, κ+p₁−p₂). Correct, and used consistently.

**The two versions of "good".** Good: norm ≤ e^{3N^b}, decay e^{−γ_N|q|}. Strongly good: e^{2N^b}, ¼e^{−γ_N|q|}. The set 𝒴 is defined with the N-approximants and the factor ½. The approximants change the inverse by at most e^{−N²/2}, and this is much smaller than e^{−γ_N|q|}, |q| ≤ N/2+2, because γ_N N ≤ CN^{4/3}. So (5.0) holds. The induction proves the strong version and uses the weak version for the local inverses and the degree of 𝒴 for (5.0a). (5.0a): the bad set lies in at most N^C intervals of length ≤ e^{−N^{c₄}}, and by (0.1) each of them contains at most one point y+jω with |j| ≤ e^{N^{c₄}/4}.

**5.1.** Without interaction and |κ| ≤ e^{N^{c₄}}, (0.2) gives ‖φ−κω−½+qω‖ ≥ a/(1+(|κ|+6N)²) ≥ e^{−N^{1/2}} for |q| ≤ 6N, since c₄ < 1/100. So Proposition 4.3(b) applies, and ς_N ≤ e^{−N^{c₃}} because c₃, c₄ < c₂/2. Initial scales: for each of the (2N+1)² sites the set where the entry is < λ^{4/5} has measure ≤ C(N²λ^{−1/5})^{c_v}. The sum is ≤ λ^{−c_v/6} ≤ e^{−N^{c₃}}, because N^{c₃} ≤ (log λ)^{1/2}. This is uniform in E and f, also for E close to f(j).

**Lemma 5.2.** Points of B_j with distances ≥ 3M_j give disjoint boxes, each with more than M_j^{1/50} separated points of B_{j−1}. So s_J ≤ N^{0.81}·∏M_j^{−1/50}, and ∑log M_j ≥ 46(1−3τ₄)log N − C gives the exponent (46/50)(1−3τ₄) ≥ 0.89 > 0.81. Hence B_J = ∅. In the decay step the at most k ≤ M^{1/50} clusters are removed from the range of radii. The loss is C(k+1)l + C(k+1)M^b ≤ CM^{0.9983}, and the gain (g′−g_j)r ≥ cM^{0.999} is larger. The number J of steps is bounded by an absolute constant. The final rate is ≥ γ_{M₀}(1−2M₀^{−1/1000}) ≥ γ_N. The source δ₀ is not in the small boxes, because r ≥ l+1, and W vanishes on them, because r ≤ 3M/5. Correct.

**Lemma 5.3.** The bad boxes of size l = M₀: with |κ+p₁−p₂| ≤ 2l+R at most l^C for each of the O(l) values of p₁−p₂, by (5.0a); the others at most l^C N^{4/5} by Proposition 4.3(a), outside of the tubes. The tube of type II is excluded by (0.2). The tube of type I meets the box only if (5.1) holds, and this excludes a set of y of measure ≤ CNe^{−l^{1/2}}. This is the point where decay is easier than the norm estimate: for the decay one may simply throw away the neighbourhoods of the crossing phases. For the norm estimate (a) this is not possible. There the small scale m_g has to satisfy m_g^{0.97} < m₁^{c₄}, because a good point must exist in every interval of radius ϱ = e^{−m_g^{0.97}}; so m_g < N^{2τ₁c₄}, and the neighbourhoods of the crossing phases have measure about e^{−m_g^{1/2}}, much larger than e^{−N^{c₃}}. Therefore Section 6 is necessary. The paper treats this correctly.

**Lemma 5.4.** (i) The set {|F| ≤ λ^{−c♮}} has measure ≤ λ^{−c♮c_v/2} and at most C components. The number of components is bounded because F/ε₁ runs through a compact family without a zero function (Lemma 1.6). By (0.1) each component contains at most one point. (ii) Segments in the set are short unless they lie in a strip that belongs to a symmetry. Correct for τ = 1 and for τ = −1, e = 0.

**Generic phases, Lemma 5.5.** Regime A: |𝔅| ≤ 2N^{0.81}, U ≤ N^{0.82}, and Lemma 1.4 with s = ½N^b gives 80ϱe^{−N^{0.13}/8}. Regime B: ϱ = e^{−m_g^{0.97}} is small against M₀^{−1} = ½e^{−7m_g^b}, and the point y₁ exists because e^{−m₁^{c₄}} ≪ ϱ, that is τ₁c₄ > τ₀. "|E| ≥ λδ_N" in the definition of generic is consistent with the tubes, which are empty for |E| ≥ λe^{−m_g^{1/2}}. Correct.

**Reduction.** A phase which is not generic lies within 2δ_N of a solution y_k of (5.2). For each of the 6N+1 values of k there are at most 7 solutions in [−1,2]. The sum 2e^{−N^{1/10}} + 7(6N+1)e^{−N^{1/200}} is ≤ e^{−N^{c₃}}, because c₃ ≤ 10⁻³. Correct.

## 5. Section 6

**Coordinates.** By (5.2) y_k+ξ+φ−κω ≡ c_I−(y_k−ξ)−kω. The conjugation with (−1)ⁿ and n ↦ k−n turns the second operator into −h(y_k−ξ) and the interaction into a strip around n₁+n₂ = k−κ. On J(i)×J(i) both F and W vanish, by the definition of D(i); {i : D ≤ D(i) < 2D} lies in six intervals of at most D+1 integers. Correct.

**Approximate eigenvalues.** ε_a(ξ) = E_a(y_k+ξ)−E_a(y_k−ξ) is odd, real on the real axis, and ε_a′ = b_a(1+O(r₀)). So it is injective on |ξ| ≤ 2r_c, its solution ξ_a of ε_a = E is unique and real, and (6.2), (6.3) hold. AΠ_a = (ε_a−E)Π_a+𝓔_a with rank 𝓔_a ≤ 1 and ‖𝓔_a‖ ≤ e^{−γD_a/11}: only boundary terms at the ends of J_a contribute. Correct.

**The operator R and the determinant.** AR = (1+X)Ã is an identity. The Π_a need not commute; ‖Π_aΠ_{a′}‖ small is used only at the one point ξ₁.
- *Upper bound and analyticity.* Outside of the holes |ε_a−E| ≥ ½g e^{−γD_a/40}, so the terms λ(ε_a−E)^{−1}𝓔_a Ã^{−1} have the trace norm ≤ N³(2λ/g)M₀e^{γD_a(1/40−1/11)}, which is tiny. Therefore log|D_\*| ≤ 1+|𝔅| log(λM₀+2) ≤ N^{0.82}. Ã^{−1} exists in |ξ| ≤ r_c by (X3), so D_\* is analytic outside of the holes.
- *The lower bound at one point.* It comes from (X4). In Regime B this is the induction hypothesis, Proposition 5.1(b), at the scale m₁ = N^{τ₁} for all boxes Q_{m₁}(p), together with Lemma 1.1. In Regime A it is a statement on single sites. It gives a set of real ξ ∈ [¼r_c, ½r_c] of measure ≥ r_c/8 with ‖A(ξ)^{−1}‖ ≤ M₁ (M₁ = 1 in Regime A, M₁ = e^{7m₁^b} in Regime B). The points with |ξ−ξ_a| < r_cN^{−4} for some a have measure ≤ 2r_c/N. So ξ₁ exists. Its distance r_cN^{−4} to all centres is much larger than the radii e^{−γD_a/40} ≤ e^{−γN^{1/10}/40} of the holes, because r_c ≥ e^{−N^{1/300}}. So the point is far from the holes, and log|D_\*(ξ₁)| ≥ −N^{0.82}.
- *Holes.* Number: at most one for each a, so at most 2N+1. Radius: δ_a = e^{−γD_a/40}, D_a ≥ N^{1/10}. Position: real, |ξ_a| ≥ t_E = |E|/(C₆λ), ξ_a ≈ E/b_a.

**Harmonic measure.** I re-derived (6.9), Step 5, Step 6, Step 7 and (6.10) with all constants, and once more by a different method (7.1). (6.9): j₀^{c₉} = 4^{−c₉}(log log N)⁴, so exp(−½c₉(j₀−C′)^{c₉}) beats every power of log N, and the second term is N^{1/190−1/25}. Step 5: P₀ ≥ (1/10)N^{−1/190} near ξ\*, P₀ ≤ L_aN^{−1/190} on B_a, P_z[B_a] ≤ 200/(γD_a), and ∑L_a/(γD_a) ≤ (log N)^{−8} by (X5) with (ξ^♯,E^♯) = (ξ\*,E). Step 6: ϱ₁ ≤ ½ϱ³r_c ≤ r_c/100; both cases t ≥ ½ϱt_E and t < ½ϱt_E are complete. Step 7: (6.10) holds, and |b_a| ≤ Cλe^{−j₀−j_a} for the holes in the annulus, so (X5) with (r_c,0) bounds ∑(1+j_a)/(γD_a). Altogether p_\* ≥ N^{−1/20}, against p_\* ≤ 4N^{−0.13}.

**Coinciding or extremely close zeros ξ_a.** Harmless. Each a has its own disc, the discs may overlap or coincide, and only sums over a are used. The number of a with ξ_a in a short interval is bounded by (X5), which counts all a, whether the zeros are different or not. No lower bound for |ξ_a−ξ_{a′}| is used anywhere, and none is true.

**E = 0.** Then ξ_a = 0 for all a, t_E = 0, ϱ₁ = 2t. All holes are discs around 0 inside {|ζ| < ½ϱ₁}, and the sums in Steps 5 and 7 are empty. The proof covers this case.

**Small slopes b_a.** |b_a| ≥ 2g by (n2) and (X2). Pairs with a smaller slope are not nice. In Regime B there are at most m_x^C of them (Lemma 6.2(b), Case 3), in Regime A at most a constant number; their sites are put into 𝔅 and are paid for by the determinant.

**Regime A (6.4).** (X1): the powers of λ^{c′} are 2/11 < 1/5 and 2/5 < 1/2. Nice sites, (X2), (6.12), (6.13) by Neumann series; |𝔅| ≤ N^{0.812} by Lemma 5.4; the exceptional pairs do not exist by (0.1), (0.2) and (6.11); (X5) by Lemma 1.6(d) for v′ and Lemma 1.8, both for |ê| ≤ 1 and |ê| > 1. All correct.

**(6.14) and the condition |K| ≥ 4l_\*.** It guarantees that a point p for which I_{l_\*}(p) is not contained in K is close to exactly one end of K. This end is quiet, so the interval of length 2l_\*+1 which begins there is good for T^l or T^r. The condition holds in all applications: pieces have at least G/8 points, J_a has at least D_a/5 points, components of K₀ without pieces have at least G/8 points. The perturbation 10g is smaller than λ^{−3l_\*}. Correct.

**Lemma 6.2.** (a) follows from the comparison of spectra (6.15) and Lemma 2.3 with the loss m_x^{0.93}. (b) Case 1 counts at most Cm_x⁴ eigenpairs. In Case 2 either all resonant pieces lie in I_{50m_x}(p₁), and then y_k+p₁ω ∈ 𝒢¹_{m_x} ∪ 𝒢²_{m_x} (at most m_x^C points p₁), or one of them contains a point p₂ with |p₂−p₁| ≥ 40m_x, and then the scale m_x is (−1)-resonant for the pair (y_k+p₁ω, y_k+p₂ω) at E = 0, outside of the tube 𝒯^{−1}. For (1,0,0) the tube is excluded by (0.1), for (−1,c_e,0) by (0.2) and Lemma 1.6(c). Proposition 4.3(a) gives m_x^C N^{4/5}. In Case 3 the slope of the local eigenvalue is ≤ 3g, so y_k+p₁ω ∈ 𝒢³_{m_x}(0) (at most m_x^C points p₁). Each point p₁ carries at most m_x² eigenvectors by (6.16). Correct; g = e^{−m_x^{0.92}} and b₁ = 0.91 fit.

**(X2), (X3), (X4) in Regime B.** (X2): e_a is e^{−γD_a/3}-close to an eigenvalue of h_{J_a}, the gap is ≥ 3g, the projection decays like e^{−γD_a/5}. (X3): Let ‖Ã₀u‖ = κ₀. The imaginary part shows that u is small on 𝔅 and in the layer. At |p₁−p₂| > 6m_x the good boxes give a contraction. Near the diagonal u is expanded in Ψ_ab. For b ≠ b(a) the factor e_a−e_b^\* is ≥ 5g; for b = b(a) it is almost 0, and λΠ(0) supplies λ. So κ₀ ≥ e^{−9m_x^b}. This uses g^{−1} = e^{m_x^{0.92}} with 0.92 < b. The passage to complex ξ, |ξ| ≤ r_c, and to |E| ≤ λδ_N is a perturbation of size e^{−½m_x^{0.96}}, and 0.96 > b. Section 3 enters Section 6 only through Lemma 3.1 (neat cutting), Lemma 4.4 and Proposition 4.3(a), at scales between L₀ and m_x and exactly as they are stated; their hypotheses hold at each place (ς_{m_x} ≤ N^{−10}, points outside of the tubes). Correct.

**Lemma 6.3 and (X5).** Part (1): an eigenfunction which is not m-localized puts y_k+i_aω into 𝒢¹_l for some l between m/20 and m_x. Part (2): for (log λ)³ ≤ j ≤ j₁ and m = [(j/2)^{1/b₁}] the slope of a local eigenvalue is close to λê, so y_k+i_aω ∈ 𝒢²_m ∪ 𝒢³_m(ê). Part (3): for small j the eigenfunction is concentrated on one site, and the slope is λv′ up to O(λ^{1/2}). The transfer from the slopes to (X5) needs |ε_a(ξ^♯)−2ξ^♯E_a′(y_k)| ≤ e^{−m_x^{0.96}}|ξ^♯|, which follows from Cauchy's estimate. j₁ ≤ 2m_x^{1/2} because C₉ ≥ 4/c₉. Correct; second derivation in 7.2.

**Size of the interaction, energies near f(j).** Nothing in Section 6 uses that the interaction is small compared with λ or that E keeps a distance from f(j). F enters only as follows.
1. FΠ_a = 0 and ‖FΨ_ab‖ ≤ e^{−N^{1/11}}: support and decay; |F| ≤ 𝔪λ is enough.
2. Strip sites in Regime A: Lemma 5.4(i) counts them for every value of (E−f(j))/λ.
3. Strip boxes in Regime B: 𝔅₁ is counted with (5.0a), which is uniform in f and E.
4. The crossing of the antidiagonal and the strip, D(p₁) < 3N^{1/10}, is put into 𝔅 completely. This costs O(m_xN^{1/10}) sites.

Energies near f(j) and near 0 at the same time are allowed, for instance f(j) = 0 or 0 < |f(j)| ≤ λδ_N. The reason that f(j) plays no role is that v(t)+v(t+φ−jω) is not almost constant on the strip; it could be so only for type II and φ−jω ≈ ½, which (0.2) excludes.

**Both symmetries (cosine).** The type I and type II tubes are treated side by side at each place: Lemma 5.3, Lemma 5.5 (type II by (0.2), type I by "generic"), (6.11), Lemma 6.2(b) Case 2, 𝔅₁. If v has both types, there is also the even symmetry (−1,c_e,0) ∈ Sym_{−1} with c_I−c_e = ½ (Lemma 1.6(c)); it is handled in (6.11) and in Case 2. (0.2) for large |κ|: in Section 5 it is used for |κ| ≤ e^{N^{c₄}} only. In Section 7, where |κ| can be as large as Ce^{(log N)^{C_M+1}}, the small boxes far away are treated with Lemma 4.2 and with additional exceptional sets, not with Proposition 5.1. This is right.

## 6. Section 9, introduction, literature, form

**9.1.** Lemma 9.1: the sites of the line have opposite signs at the two neighbours of each point outside, so Δψ = 0; the two potentials cancel; the interaction is f(k), or f(k−2n₂) = 0. Correct for all λ > 0. Proposition 9.2: a continuous spectral measure μ gives the continuous measure μ∗μ for u⊗u, which contradicts Theorem 1 for φ = 0; h(θ₂)𝒰 = −𝒰h(θ₁) in both cases; the kernel has infinite dimension; Baire's theorem gives an element without exponential decay. Correct. ("Almost every (ω,θ₁)" is right for all k at the same time, because the first step does not depend on k.)

**9.2.** Complete except for F3. (i) is precise: for θ₁ with 2θ₁+φ ∈ c_I+ℤ and f ≠ 0 nothing is proved.

**9.3 against the public notes.** (A), (B) = [N1, Theorems 1, 4]; (9.1) = [N1, Theorem 5(d), (24.1)]; [N1, Proposition 24.4] (I re-checked its proof); (A′) = [N2, Theorem 6]; (B′) = [N3, Theorem 9]; (9.2) = (25.1); [N2, Corollary 7, Proposition 8]; [N3, Corollary 10]; [P412, Theorems 1, 5, Remark 7]. Hypotheses, order of the quantifiers and numbers agree, apart from F4. The paper says clearly that nothing in 9.3 is proved there and that nothing depends on it. I checked these results as quotations, not their proofs (except Proposition 24.4).

**Statements on Bourgain–Kachkovskiy** (compared with the LaTeX source of arXiv:1811.09692v2, 24 December 2018).
- Definition 2.1 (low complexity, finitely many values), Theorem 2.2 (no symmetry, all energies), Theorem 2.3 (|Im z| ≤ 20, |E−U_j| ≥ λe^{−(log λ)^μ}, the exceptional set of ω depends on U, λ and the phases): quoted correctly.
- The sentence "In the case where excluded energies belong to the non-interacting spectrum, the question of localization/delocalization remains largely open." is verbatim the last sentence of their Section 1.
- Remark 2.4(5): the correction in 9.1 is right. For θ₁ = θ₂ = ¼ the potential on the diagonal is 2v(¼+nω) and does not vanish; θ₂ = θ₁+½ is meant. Remark 2.4(8), Section 2.4, Theorem 5.1, Remark 5.2: quoted correctly.
- The announcement of absolutely continuous spectrum near u, outside of the non-interacting spectrum, for v = 2cos and u ≫ λ: quoted correctly. The manuscript with Jitomirskaya is not publicly available; it appears in a list of publications only.
- Statement A is Theorem 5.1 with Remark 5.2. The completed argument for step (4) is correct.

**Chulaevsky** (J. Spectr. Theory 14 (2024), no. 3, 891–931, Theorem 2.1): two fermions, finite range, series of indicator functions of dyadic intervals, most coefficients. The description is correct.

**Is the claim of novelty too strong?** No. "We know of no published proof" and "it is new that all energies are treated" agree with my search: arXiv (math.SP, math-ph, math.DS, "quasi-periodic" and "localization", 2019 to 29 December 2026; "two interacting", "two-particle"), the works that cite [BK] in OpenAlex, Hexagon, zbMATH Open and web search. The closest results do not contain the problem: Jitomirskaya–Liu–Shi, arXiv:1908.03805 (ℤ^d, independent frequencies, no interaction); Cao–Shi–Zhang, arXiv:2603.07180 (ℤ^d, one phase, all analytic v); Chulaevsky, arXiv:2211.14535 and [Ch]. The second one could be mentioned, but this is not necessary. The paper also says honestly what is weaker than in [BK, Theorem 2.3] (fixed distance of φ from ½, finite range only), and that the first proof is [N1].

**Other statements in 0.1 to 0.6.** 0 ∈ Σ+Σ: correct, since Σ = −Σ. Measure: 2a·101+5a = 207a ≤ ε. "λ₀ must depend on η" (l. 131) is correctly stated as conditional on [P412]. "φ = ½ has to be excluded" is true because of f = 0 (Proposition 9.2). 0.6 agrees with what is proved in Sections 1 to 7; the exponents 0.82 and 1/20 agree. Nothing unproved is claimed in the abstract or in the introduction.

**Bibliography.** Volumes, numbers, pages, DOI and arXiv dates of all entries are correct (Crossref, arXiv).

**Form.** The author line is exactly "Curated by Paata Ivanisvili" (l. 60), also in the PDF metadata. There is no affiliation, address or e-mail. The abstract says that the proofs were generated using Grok Bot using Grok Build and have not been checked by a human. The folder that is named is public. No text runs out of the margins on the pages that I looked at.

## 7. Second derivations

The two steps that I find most critical are the harmonic measure estimate (7.1) and the count of the slopes (7.2). 7.3 is an addition: the only black box of the paper has a short proof.

### 7.1 Proposition 6.1, Steps 4 to 7, with explicit comparison functions

*Difference to the paper.* No Brownian motion and no chains of discs; one superharmonic function and three explicit comparison functions. (The second derivation in `AUDIT-INDEPENDENT-PROOF-B.md`, which I read afterwards, follows the path backwards and also uses chains.) Used: (X1), (X5), (6.2), (6.3), (6.6), (6.7), (6.9).

**Set-up.** Let S, S″, ξ\*, t, ℓ be as in the paper, |S″| ≥ β_N⁴t, S″ ⊂ [ξ\*−ℓ/2, ξ\*+ℓ/2], ℓ = β_N²t. Put Q = U₁+½N^b and w = (U₁−log|D_\*|)/Q. In Ω, w is superharmonic and ≥ 0; w ≥ 1 on S; and w(ξ₁) ≤ 4N^{−0.13} by (6.7). I show w(ξ₁) ≥ N^{−1/20}, a contradiction. In each step the minimum principle is applied to w−Φ with a function Φ that is harmonic outside of the holes and continuous up to the boundary.

**(A1) Near ξ\*.** Let t ≥ ½ϱt_E and d = ϱt. Let Ω′ = {|ζ−ξ\*| < 4d}, let V₀ be the average of its Green function G_{Ω′}(·,s) over s ∈ S″, and Λ = log(28d/|S″|) ≤ 4N^{1/190}. Then 0 ≤ V₀ ≤ Λ (average of log(5d/|z−s|) and rearrangement); V₀ = 0 on ∂Ω′; V₀ ≥ 1 for |z−ξ\*| ≤ d; V₀ ≤ 4L_a on B_a ∩ Ω′ with L_a = log(8d/max(|ξ_a−ξ\*|,ℓ)). Let G″ be the Green function of {|ζ−ξ\*| < 16d}; it is ≥ γD_a/50 on ∂B_a and ≤ 4 on Z_\*. Put

Φ₁ = V₀/Λ − ∑_a (4L_a/Λ)·(50/(γD_a))·G″(·,ξ_a), the sum over the a with B_a ∩ Ω′ ≠ ∅.

Φ₁ ≤ 0 on ∂Ω′ and on ∂B_a, and Φ₁ ≤ 1 on S″. So on Z_\*

w ≥ Φ₁ ≥ Λ^{−1}(1−800∑L_a/(γD_a)) ≥ ⅛N^{−1/190} =: m₁.

If t < ½ϱt_E, then {|ζ| < ½t_E} contains no hole, S″ ⊂ [0,ϱt_E], and the same argument in this disc, without the sum, gives w ≥ m₁ for |z| ≤ t_E/8.

**(A2) Up to K₂.** Let y₀ = e^{−γN^{1/10}/40}. The half disc O₊ = {Im ζ > y₀, |ζ−iy₀| < r_c−y₀} contains no point of a hole. Let h = d, z₂ = ξ\*+ih/2 in the first case and h = t_E/8, z₂ = ih/2 in the second. So w ≥ m₁ on the disc with centre z₂ and radius h/8. Up to the shift by iy₀, which is negligible, the Green function of O₊ is, with r = r_c−y₀,

G₊(z,z₂) = ½log(1+4 Im z Im z₂/|z−z₂|²) + ½log(1−4r² Im z Im z₂/|r²−zz₂|²).

It is ≤ log 9 on the circle |z−z₂| = h/8. For z ∈ K₂ in the upper half plane we have Im z ≥ ½ϱ₁, |z−z₂| ≤ 2.1ϱ₁ and ϱ₁ ≤ r_c/100, so G₊ ≥ h/(10ϱ₁). Hence w ≥ m₁G₊/log 9 ≥ m₁h/(25ϱ₁) on this half of K₂, and by reflection on the other half. Now h/ϱ₁ ≥ ½ϱ³ in the first case (ϱ₁ ≤ 2ϱ^{−2}t), and h/ϱ₁ = ϱ/8 in the second. So w ≥ m₂ := m₁ϱ³/50 ≥ N^{−1/100} on K₂.

**(A3) From K₂ to ξ₁.** Let x₁ = ϱ₁/r_c ≤ 1/100, T′ = log(1/x₁) and

V₂(ζ) = ⅔·[ ½(1−x₁⁴)·log(r_c/|ζ|)/T′ − Re( ϱ₁²ζ^{−2} − ϱ₁²r_c^{−4}ζ² ) ].

V₂ is harmonic, V₂ = 0 on |ζ| = r_c, and V₂ = ⅔(1−x₁⁴)(½−cos 2θ) at ζ = ϱ₁e^{iθ}. This is ≤ 1, and it is ≤ 0 where |sin θ| ≤ ½, that is, outside of K₂. Moreover V₂(ξ₁) ≥ 0.2/T′. Let G₂ be the Green function of {½ϱ₁ < |ζ| < 2r_c}; it is ≥ γD_a/50 on ∂B_a. Put Φ₂ = V₂−∑_a(50/(γD_a))G₂(·,ξ_a), the sum over the holes that meet {ϱ₁ < |ζ| < r_c}. On the boundary Φ₂ ≤ 0 outside of K₂ and Φ₂ ≤ 1 on K₂. So w(ξ₁) ≥ m₂Φ₂(ξ₁).

*(6.10) by symmetry.* Let |ξ_a| ≤ r_c/8. The function ζ ↦ G₂(ζ,ξ₁) is harmonic in ½ϱ₁ < |ζ| < r_c/8, 0 on the inner circle and ≤ log 16.2 < 2.8 on the outer one. So G₂(ξ₁,ξ_a) ≤ 2.8·log(2|ξ_a|/ϱ₁)/log(r_c/(4ϱ₁)) ≤ 4.1(1+j_a)/T′, even without the factor log N. If |ξ_a| > r_c/8, then j_a ≥ T′−log 8 and G₂(ξ₁,ξ_a) ≤ 5log N ≤ 7log N·(1+j_a)/T′. Therefore

w(ξ₁) ≥ (m₂/T′)(0.2−350·log N·∑_a(1+j_a)/(γD_a)) ≥ m₂/(10T′) ≥ N^{−1/20}. ∎

**(A4) The two sums.** L_a is at most the number of integers i ∈ [0,i_max] with |ξ_a−ξ\*| ≤ 8de^{−i}, and this implies |ε_a(ξ\*)−E| ≤ Cλξ\*e^{−j₀−i}. 1+j_a is at most twice the number of integers i ∈ [0,j_a], and |ε_a(r_c)| ≤ Cλr_ce^{−j₀−j_a} by (6.3). So (X5) at (ξ\*,E) and at (r_c,0), the sum over dyadic D, and (6.9) bound both sums by (log N)^{−8}. If E = 0, both sums are empty.

`checks/paper-audit-2/comparison_functions.py` tests the elementary inequalities of (A1)–(A3) at random points and on grids; all of them hold there. The narrowest are max G″ = 3.75 ≤ 4 on Z_\*, min G₊·ϱ₁/h = 0.121 ≥ 0.1 on K₂ and min T′V₂(ξ₁) = 0.2299 ≥ 0.2; max T′G₂(ξ₁,ξ_a)/(1+j_a) = 2.39 ≤ 4.1 for |ξ_a| ≤ r_c/8. (The proof does not use this test.)

**(6.7) once more.** At ξ = ξ₁ all matrices are finite, so 1/D_\* = det(R^{−1}A^{−1}Ã). From (6.4) A^{−1}Π_a = (ε_a−E)^{−1}(Π_a−A^{−1}𝓔_a). Hence A^{−1}Ã = R−O₁−iλA^{−1}1_𝔅 with O₁ = ∑λ(ε_a−E)^{−1}A^{−1}𝓔_a, and 1/D_\* = det(1−R^{−1}O₁−iλR^{−1}A^{−1}1_𝔅). With ‖R^{−1}‖ ≤ 2N⁴ and Lemma 1.2: log(1/|D_\*|) ≤ 1+|𝔅|log(CλN⁴M₁) ≤ N^{0.82}. (Audit B has a similar shortcut.)

### 7.2 Lemma 6.3 and (X5), with Poisson's formula

*Difference to the paper.* The sets 𝒢¹, 𝒢², 𝒢³ are the same. The localization is obtained in the contrapositive form with Poisson's formula, not from two approximate eigenvectors. Let a ∈ 𝒲, i = i_a, û = û_a, e = e_a, i ∈ A.

**(B1)** Let 20L₀ ≤ m ≤ m_x and suppose y_k+iω ∉ 𝒢¹_l for all l with [m/20] ≤ l ≤ m_x. *Then |û(i+q)| < e^{−|q|^{0.93}}|û(i)| for |q| ≥ m.* For |q| > m_x this is Lemma 6.2(a) with |û(i)| ≥ m_x^{−1/2}. Let m ≤ |q| ≤ m_x and l = [|q|/20]. Take J₁ ⊃ I_{2l}(i) and J₂ ⊃ I_{2l}(i+q), neatly cut at the scale l for (y_k,e), with good centres near the ends on both sides. They are disjoint. Next to all four ends |û| ≤ e^{−¾γw(l)}|û(i)|, because |û| is maximal at i. So 1_{J₁}û is an approximate eigenvector, and h_{J₁} has an eigenvalue within e^{−l^{b₁}} of e. Since y_k+iω ∉ 𝒢¹_l, h_{J₂} has none, that is ‖(h_{J₂}−e)^{−1}‖ ≤ e^{l^{b₁}}. Poisson's formula in J₂ gives |û(i+q)| ≤ 2e^{l^{b₁}−¾γw(l)}|û(i)| ≤ e^{−½γw(l)}|û(i)|, and w(l) = [l^{0.998}] is larger than |q|^{0.93}.

**(B2)** Let (log λ)³ ≤ j ≤ j₁ and m = [(j/2)^{1/b₁}], so 2m^{b₁} ≤ j. Suppose (B1) applies and y_k+iω ∉ 𝒢²_m ∪ 𝒢³_m(ê). Take J with I_{5m}(i) ⊂ J ⊂ I_{6m}(i), neatly cut. By (B1) û is e^{−2m^{b₁}}-close to the eigenvector of the only eigenvalue z of h_J within e^{−m^{b₁}} of e (here 0.93 > b₁ is used). So |∂_x z−E_a′(y_k)| ≤ Cλe^{−2m^{b₁}}. If |E_a′(y_k)−λê| ≤ λe^{−j}, then |∂_x z−λê| ≤ λe^{−m^{b₁}}, and y_k+iω ∈ 𝒢³_m(ê), a contradiction.

**(B3)** By Lemma 4.4 and (6.16) each excluded set costs at most m_x²·l^C(D^{1/2}+Dς_l) elements a. For l ≥ [m/20] ≥ j/100: ς_l ≤ exp(−¼j^{c₂}) ≤ exp(−2c₉j^{c₉}). This is the lemma for j ≥ (log λ)³.

**(B4)** For j ≤ (log λ)³ take m = 20L₀. Outside of a set of m_x^C D(N^{−1/20}+λ^{−c_v/3}) elements, (B1) holds and |λv(y_k+(i+q)ω)−e| ≥ 4λ^{1/2} for 0 < |q| ≤ m. So ∑_{n≠i}|û(n)|² ≤ λ^{−1/2}, only one a belongs to i, and E_a′(y_k) = λv′(y_k+iω)+O(λ^{1/2}). Lemma 1.6(d) for v′ and Lemma 1.8 give the count. ∎

### 7.3 Statement A ([BK, Theorem 5.1]) with a short proof

Let ω satisfy (0.1), ϑ = min_{1≤|k|≤2N}‖kω‖ ≤ 1/(2N), and let 𝒜 ⊂ [0,1]² be closed, semialgebraic of degree ≤ B, without a segment of length ≥ ϑ. Let σ ∈ ℝ² and let P be the set of the points p(k) = ({σ₁+k₁ω},{σ₂+k₂ω}) ∈ 𝒜 with |k_i| ≤ N; k ↦ p(k) is injective, because ω is irrational. *Then #P ≤ C_aB^C N^{3/4}.* (The shift σ costs nothing, since only differences of points are used. So the four translates in 0.8 are not needed. Small N are absorbed in C_a.)

1. Different points of P have a distance ≥ ϑ, and different first coordinates differ by at least ϑ. So no segment in 𝒜 contains two points of P.
2. By (S1), (S2), (S4) there are at most B^C numbers x such that, over each interval I between them, 𝒜 is a disjoint union of at most B^C sets 𝒜′ = {x ∈ I, Θ₋(x) ≤ y ≤ Θ₊(x)}, where each Θ_± is C² and affine, or strictly convex, or strictly concave, and either |Θ_±′| ≤ 1 on I or |Θ_±′| ≥ 1 on I. Over the exceptional x the set consists of at most B^C vertical segments with at most one point of P each.
3. If Θ₋ is convex or affine and Θ₊ concave or affine, then 𝒜′ is convex and contains at most one point of P. If Θ₋ is concave or affine and Θ₊ convex or affine, an affine function lies between them. Its graph is in 𝒜, so |I| ≤ ϑ. All points of P in 𝒜′ then have the same first coordinate, and there is at most one.
4. Let both be strictly convex (for strictly concave functions exchange the roles of Θ₋ and Θ₊). *A vector p₂−p₁ ≠ 0 with p₁, p₂ ∈ P∩𝒜′ determines (p₁,p₂).* Otherwise p₂−p₁ = p₄−p₃ for another pair. The parallelogram, or the arithmetic progression, contains two parallel segments with end points in P∩𝒜′ over intervals without common interior points. Both lie in the convex set {y ≥ Θ₋} and not in 𝒜. So each of them has a point above the graph of Θ₊, and Θ₊′ equals the common slope at an interior point of each of the two intervals. This contradicts the strict monotonicity of Θ₊′.
5. The vertical sections of 𝒜′ are shorter than ϑ. Let m = ⌈N^{1/2}⌉. Cut the x-interval, or the y-interval if |Θ₊′| ≥ 1, into pieces of length ≤ 1/m. This divides P∩𝒜′ into at most m+1 classes with n_i points. Two points p(k), p(k′) of one class differ by at most 2/m in both coordinates, so q = k−k′ satisfies ‖q₁ω‖, ‖q₂ω‖ ≤ 2/m, |q_i| ≤ 2N. By Lemma 1.8 there are at most C_aN such q, and q determines p(k)−p(k′). By step 4, ∑n_i(n_i−1) ≤ C_aN. With n = ∑n_i and Cauchy–Schwarz, n² ≤ (m+1)(C_aN+n), so n ≤ C_aN^{3/4}. The sum over the at most B^C sets 𝒜′ gives the claim. ∎

## 8. Numerical test of the crossing (evidence, not proof)

v(x) = cos 2πx, ω = (√5−1)/2, φ = 0.137, box [−N,N]² around a point of the resonant antidiagonal n₁+n₂ = 0, θ₁ = y₀+ξ with 2y₀+φ = ½, f = uδ₀. Programs and outputs are in `checks/paper-audit-2/`.

1. **Number of eigenvalues with |E| ≤ 0.002** (λ = 3, 4, 6; N = 20, 40, 60; u = 0, 1, λ/2, 5λ/2). For |ξ| ≤ 3·10⁻⁵ there are 2N+1 of them if u = 0 (for λ = 3 and N = 40, 60 four and six more, from pairs a ≠ b), and between 2N−3 and 2N+6 if u ≠ 0. For u = 0 the numbers agree with the list of all differences E_a(y₀+ξ)−E_b(y₀−ξ). For larger ξ the number follows #{a : |b_aξ| ≤ 0.002}. Example λ = 6, N = 60: at ξ = 10⁻⁴ there are 32–33, the prediction is 31; at 3·10⁻⁴ there are 10–11; at 10⁻³ there is 1. The interaction changes the numbers by at most 4. So about N eigenvalues become small together, and they are the ε_a, as Section 6 says.
2. **Inverse with absorption in the layer** (λ = 6, random real ξ, |ξ| ≤ 10⁻³, u = 0, 1, 3, 15).
   - N = 20, E = 0, 60 values of ξ: P(‖G‖ > 10⁴) = 0.25, P(> 10⁵) = 0.017, P(> 10⁶) = 0 for each of the four u. The union bound ∑_a 1/(T|b_a|r) gives 0.39, 0.039, 0.004. The smallest decay rate over distances ≥ N/2 has the medians 0.59, 0.59, 0.52, 0.33; for u = 15 it is negative for some ξ (N = 20 is short).
   - N = 40, 60, E = 0 and 10⁻³, 16 values of ξ: medians of ‖G‖ between 2·10³ and 5·10³, maximum 4.5·10⁵. Decay rates of six columns over distances ≥ N/2: medians 0.83–0.96 for u ≤ 3 and 0.59–0.68 for u = 15 (¼log λ = 0.448).
3. **E close to f(0), and both close to 0** (N = 20, λ = 6, 40 random ξ). Medians of ‖G‖:

| u | 0.001 | 0.01 | 0.1 | 1 | 3 | 3 |
|---|---|---|---|---|---|---|
| E | 0.001 | 0.01 | 0.1 | 1 | 3 | 3.01 |
| median | 1.4·10³ | 7·10² | 3.5·10² | 54 | 85 | 1.0·10² |
| maximum | 3·10⁵ | 9·10⁴ | 1.3·10⁴ | 4·10² | 3.5·10³ | 3.6·10³ |

For comparison, u = 0 and E = 0.001 give 1.4·10³ and 3·10⁵. E = f(0) causes no additional resonance.

4. **Determinant** (N = 14, λ = 6, |𝔅| = 105, u = 0, 3, 15, E = 0, random ξ): ‖Ã(ξ)^{−1}‖ ≤ 127 for complex |ξ| ≤ 10⁻²; log|D_\*| lies between −135 and −88 at all points; ‖A(ξ)^{−1}‖·min_a|ε_a(ξ)−E| ≤ 8.3 for real ξ. So ‖A^{−1}‖ is large only close to the points with ε_a = E, as Section 6 says.
5. **Slopes** (N = 4000, λ = 6): the largest fraction of the b_a in an interval of length 2e^{−j}λ is 0.167, 0.077, 0.049, 0.030, 0.017, 0.010, 0.0064, 0.0039, 0.0024 for j = 0,…,8, about Ce^{−j/2}. This agrees with (X5).
6. **Small λ** (N = 40). λ = 4: the median decay rate falls from 0.44 (u = 0) to 0.10–0.15 (u = 2) and 0.07–0.09 (u = 10). λ = 3: the medians lie between −0.15 and 0.12, so no decay is visible. This is no contradiction, since the theorem is for large λ. It only shows that λ₀ is not small.

## 9. Readability

The paper can be read by an expert who sees it for the first time. The reduction in 0.6, the tables in 0.9 and the statement of the hypotheses (X1)–(X5) before their use help much. The text is dense but complete: at every place where I had to supply a computation, it was a routine one. I found no superfluous passage. The only wrong passages are the two sentences in F2. A reader should know that Section 3 (normalized resultants) and 6.6 (the inverse for ξ = 0, with the four letters κ, κ₀, κ₁, ϰ for different things) are the slowest parts.

## 10. Limits of this audit

- The .tex was not compiled again.
- (S1) and (S2) are quoted from Basu's survey. I compared the statements, not the proofs.
- The results in 9.3 were checked as quotations (one proof was re-checked).
- The numerical tests are in floating point arithmetic and prove nothing.
- After this report was written I read the whole .tex once more against it. There was no new finding.
