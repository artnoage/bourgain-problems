*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `INDEPENDENT-PROOF.md`, one file of 765 lines (sha256 9fc46ea454f73803c96d90a45c3b8b88ac07bdb5c5fba5832df3bcbe0d94c8fa); "l. n" means line n of that file. The published version is divided into five files and has other line numbers. All nine slips are corrected in the published version (four of them by the author, in another way than proposed here: in s3 the N-approximants are defined with P_{2N} for every N; in s6 the bound is ϱ_1 ≤ ϱr_c ≤ r_c/100; in s7 the minimal length is 4l_\*; in s9 (X5) stays for all j ≥ 0, and the case of small j is added to the two proofs), and the suggested texts 1 to 4 for Section 9 are taken into it. The numerical experiments in Section 6 are only described here; their programs are not published. To the last sentence after item 3 in 3(f): phase differences close to 1/2 are treated in `NOTE-EVERY-PHASE-DIFFERENCE.md` and `NOTE-ALL-ANALYTIC-POTENTIALS.md`, with a λ_0 that does not depend on a lower bound for their distance from 1/2. sha256 of the original report: 082482a1edcf93ade4651d23a2a4bb7be2ae77caaa5ba81df4f3ce49d371a262.*

# Audit B of the second proof for P413: Sections 5, 6, 8 and 9

**Object.** The audited version of `INDEPENDENT-PROOF.md`, 167654 bytes, sha256 9fc46ea454f73803c96d90a45c3b8b88ac07bdb5c5fba5832df3bcbe0d94c8fa (checked). "l. 378" means line 378 of this file. My verdict refers to this version.

**Notation.** As in the text. [BK] is arXiv:1811.09692v2. s1 to s9 are my labels for the findings.

## 1. Verdict

**My part as a whole (Sections 5, 6, 8, and what Section 9 says): VALID WITH MINOR FIXES.**

I found no gap. If Sections 0 to 4 and 7 are right (the subject of `AUDIT-INDEPENDENT-PROOF-A.md`), then Theorem 1 follows, at all energies and for every f. I found nine slips. None of them changes an estimate or a statement that is used later. Two of them are more than wording: the bound printed in s6 is too weak for its use (the inequalities quoted in the same sentence give what is needed), and the formula in s7 is false for very short intervals (it is not applied to such intervals). Each correction is one line.

How I worked. I read the whole text first. Then I re-derived Sections 5, 6 and 8 line by line, several times, once from the definitions and without my notes. I give a second proof of Proposition 6.1, which I consider the most critical step (Section 5 of this report). I tested the mechanism of Section 6 numerically (Section 6 of this report).

| Statement | Verdict |
|---|---|
| Proposition 5.1 (large deviations on all scales) | VALID WITH MINOR FIXES (s3: the clause on the degree in (b)) |
| Lemma 5.2 (multi-scale decay) | VALID |
| Lemma 5.3 | VALID |
| 5.3: order of the choice of constants | VALID WITH MINOR FIXES (s5) |
| Lemma 5.4 (counting at level 0) | VALID |
| Lemma 5.5 (generic phases) | VALID WITH MINOR FIXES (s1) |
| Reduction of 5.1(a) to the crossing estimate | VALID WITH MINOR FIXES (s4) |
| Proposition 5.6 (crossing estimate) | VALID |
| 6.0 (coordinates and signs) | VALID |
| Proposition 6.1, including 6.2 (harmonic measure) | VALID WITH MINOR FIXES (s6) |
| 6.3: (X1) to (X5) in Regime A | VALID WITH MINOR FIXES (s9) |
| 6.4: (6.14) to (6.16) | VALID WITH MINOR FIXES (s7) |
| Lemma 6.2 | VALID |
| 6.5: (X2) to (X4) in Regime B | VALID |
| Lemma 6.3 | VALID WITH MINOR FIXES (s2) |
| 6.6: (X5) in Regime B | VALID WITH MINOR FIXES (s9) |
| 8.1: null set | VALID |
| Proposition 8.1 | VALID |
| Theorem 1 (deduction in Section 8) | VALID, given Sections 0 to 4 and 7 |
| Section 9 | VALID WITH MINOR FIXES (s5, suggestions in 3(f)) |
| Interface: use of Sections 1 to 4 and 7 in Sections 5, 6, 8 | VALID WITH MINOR FIXES (s3) |

s8 and a part of s5 concern Section 0, which belongs to the other audit. I list them because my part refers to these places.

## 2. Findings

**s1. l. 378, definition of "generic" (used in Lemma 5.5, Regime B).** Printed: "or |E| ≥ λδ_N". For |E| = λδ_N the tube 𝒯¹(E) at scale m_g is not empty; it is empty only for |E| > λ exp(−m_g^{1/2}) = λδ_N. So (5.1) with l = m_g can hold although y_0 is called generic. *Seriousness:* trivial, one value of |E|; nothing is lost, because Proposition 5.6 covers |E| ≤ λδ_N. *Corrected text:* "or |E| > λδ_N".

**s2. l. 608, proof of Lemma 6.3, part (3).** Printed: "therefore a is the only element of 𝒲 with i_a = i". The argument |û(i)|² > 1/2 excludes only other elements that are also m-localized. *Seriousness:* trivial; the elements that are not m-localized have been counted before. *Corrected text:* "therefore a is the only m-localized element of 𝒲 with i_a = i".

**s3. l. 103 and l. 330–333, approximants and range of κ.** For |κ| ≤ 2N+R the argument y+φ−κω+n_2ω of v has modulus up to 3N+R+3, but Lemma 1.7 controls P_N only on [−3N,3N]. For larger |κ| the phase has to be reduced modulo 1, and then the last clause of Proposition 5.1(b) (degree in the variables (y,ω,E)) has no clear meaning. In the same way the last sentence of l. 333 ("for all y, κ, the number of j ...") is proved only for |κ| ≤ exp(N^{c_4}), the range of Proposition 5.1. *Seriousness:* trivial; the clause on the degree is used only for |κ| ≤ 2N+R (7.2, step 1), and the sentence in l. 333 only for boxes with interaction, where |κ| ≤ 2N+R too. *Corrected text:* in the conventions after Proposition 5.1, and in 7.2 (l. 679) for the matrix 𝒜_N^κ(y;E), use the 2N-approximants; write in (b) "for |κ| ≤ 2N+R the same holds in the variables (y,ω,E) for the degree", and in l. 333 "for all y and all κ with |κ| ≤ e^{N^{c_4}}".

**s4. l. 389.** For one k the congruence (5.2) can have 7 solutions in [−1,2]. *Seriousness:* none, only "≤ CN" is used. *Corrected text:* "at most 7(6N+1) solutions".

**s5. References that lead nowhere, and the list of constants.** l. 30: "see the list in 0.5"; there is no 0.5, the list is in 5.3. l. 38: "reference in Section 10"; there is no Section 10, and no reference is needed, since 8.1 proves what is used. l. 10: "targets 1, 2, 3" are explained only in l. 751, and there without numbers. l. 366: C_9 must also satisfy C_9 ≥ 4/c_9 (required in l. 587), so it depends on c_v too; C_7 and C_10 are missing in the list. *Seriousness:* presentation only; there is no circle. *Corrected text for l. 366:* "then C_7 = 4/c_9; then C_9 > max(4·10⁴C_0, 4/c_9) is chosen so large, depending on C_0, c_2, c_4, c_v, that the inequalities at the beginning of 6.4 hold (l. 512); then C_10 is chosen large depending on C_9; finally λ_0 ...".

**s6. l. 468, Step 6 of 6.2.** Printed: "we have ϱ_1 ≤ r_c/8". The chain of discs from K_2 to Z_\* runs in {|ζ−z_1| < 4H} with H ~ ϱ_1, and this region must lie in {|ζ| < r_c}. The bound ϱ_1 ≤ r_c/8 does not give this. The inequalities quoted in the same sentence give more: ϱ_1 ≤ max(4δ_N, ϱ^{-1}δ_N) = ϱ^{-1}δ_N ≤ ϱ³r_c/8. *Seriousness:* one line. *Corrected text:* "we have ϱ_1 ≤ ϱ³r_c/8; in particular the regions {|ζ−z_1| < 4H} used below lie in {|ζ| < r_c}".

**s7. l. 514–516 (formula (6.14)) and l. 520.** (6.14) is stated for every interval K ⊂ [−4N,4N]. It is false for very short K with two quiet ends. Example: K = {n}, ζ = ζ' = λv(y_k+nω), u = δ_n; both ends can be quiet and no bad centre need be near n, but |u(n)| = ‖u‖\_∞. The proof uses the interval [α, α+2l_\*] at a quiet end α, so this interval has to lie in K. *Seriousness:* no consequence. In all applications (I', J_a, the pieces, the components between the pieces) the length is ≥ G/8, which is much larger than l_\*; the short intervals in Case 1 of Lemma 6.2(b) are used only to count eigenvalues, with (6.15) for K = I'. *Corrected text:* l. 514 "Let K ⊂ [−4N,4N] be an interval with at least 2l_\*+1 points"; l. 520 "or one of these intervals without some of the pieces, where all components that remain have at least 2l_\*+1 points".

**s8. l. 36.** "[BK, Section 4.2]" should be "[BK, Section 4.1]" (arXiv version 2; Section 4 has only one subsection, "Facts from real algebraic geometry").

**s9. l. 504 (6.3) and l. 587–591 (6.6), verification of (X5).** (X5) is stated for all real j ≥ 0 (l. 420), but both verifications treat only j ≥ 1 and the total number of elements, that is j = 0. Nothing is said for 0 < j < 1. *Seriousness:* none. The trivial count is enough, 6(D+1) ≤ Dη(j) in Regime A and 6(D+1)m_x² ≤ Dη(j) in Regime B, because η(j) ≥ e^{−c_9}(log N)^{C_10} for j ≤ 1; and the proof of Proposition 6.1 uses (X5) only for j ≥ j_0−C, which is large. *Corrected text:* write "j ≥ 1" instead of "j ≥ 0" in (X5).

## 3. Remarks on the parts of the proof

### (a) Section 5

*Induction.* At scale N first (a) is proved (Lemma 5.5 and Proposition 5.6, from smaller scales), then (b) (Lemma 5.3, from (a) on [N^{τ_4},N] and (b) at M_0). There is no circle.

*Scales between the regimes.* [L_0,N_1] initial scales, (N_1,N_2] Regime A, (N_2,∞) Regime B. No scale is left out. In Regime B all subscales m_1, m_g, m_x, l_\*, M_j are ≥ L_0.

*Constants.* The order is C_0, τ_2, c_2; τ_1, τ_4, C_1; c_3 = min(1/(2C_1), c_2/4, 10^{-3}); c_4 = τ_4c_3/4; τ_0 = τ_1c_2c_4/10; C_7, C_9; C_10; λ_0. τ_1, τ_4, C_1 depend only on exponents C in bounds m^C N^{4/5}, which do not depend on the τ's. This is consistent (see s5 for the printed list).

*Uniformity.* f enters only as a shift of the energy on the at most 2R+1 lines n_1−n_2 = const. All estimates there are uniform in the shifted energy (Lemma 1.6(d) with (0.2)). ω enters only through a in (0.1), (0.2). |κ| ≤ exp(N^{c_4}) is used only in 5.1, where (0.2) gives ≥ a/(1+(|κ|+6N)²) ≥ exp(−N^{1/2}).

*Type II strips.* Excluded by (0.2) at every place: 5.1; Lemma 5.3 and Lemma 5.5 B (distance ≥ cN^{-2}, compared with 4exp(−l^{1/2}), l a power of N); Lemma 5.4 (compared with 4λ^{-c♮/2}, N ≤ λ^{c_\*/10}); 6.3 and Lemma 6.2(b) through (6.11); 𝔅_1 in 6.5 (compared with exp(−m_x^{1/2}), which is much smaller than N^{-3}); Step 1 of 8.2 (|q| ≤ 3N^{30}, compared with exp(−M^{1/2}), M a high power of log N). The smaller boxes inside a box with interaction have parameters κ+p_1−p_2 of size ≤ 5N, so they are included.

*Could the crossing phases simply be thrown away in (a)?* Not in this scheme. It would need N·δ_N ≤ exp(−N^{c_3}), hence c_3 ≤ τ_0/2, but τ_0 < τ_1c_4 < c_3. So Section 6 is really needed.

### (b) Section 6

The coordinates, the signs, the analyticity in the disc with holes, the real poles, the operator X, the bound at one point, the three stages of the harmonic measure and (X1) to (X5) in both regimes are right. Details are in Section 4 of this report; a second proof of Proposition 6.1 is in Section 5.

*Are there always few branches with nearly the same slope?* Yes. For j ≤ (log λ)³ the slope is λv'(y_k+iω)+O(λ^{1/2}), up to few exceptional elements which are counted separately, and v' is a non-constant analytic function, so {|v'−ê| ≤ σ} is a bounded number of arcs of length ≤ Cσ^{c_v}, uniformly in ê. For larger j Lemma 4.4 for 𝒢³(ê) (absence of D-states) gives the bound, again uniformly in ê. For j > j_1 the term N^{-1/25} is enough. Analyticity of v is used here: for a potential with v' constant on an arc (X5) would fail.

*What if the interaction vanishes?* Nothing changes. F = 0 is allowed, and F ≠ 0 is never used.

*What if v is even about more than one point?* If v has smallest period 1 and is even about x_0, then it is also even about x_0+1/2, and about no other points; there is one number c_e = 2x_0 modulo 1 (Lemma 1.6(a)). The danger is that mirror sites i, i' (2y_k+(i+i')ω ≡ c_e) have equal potentials at the crossing phase. If v is of type I and even, then v is of type II and c_I−c_e = 1/2 (Lemma 1.6(c)), and (6.11) with (0.2) keeps y_k away from such phases. This is done at each place where it is needed (6.3; Lemma 6.2(b), Case 2).

*Exponents.* 0.91 < 0.92: 6g ≤ exp(−m_x^{b_1}), so clusters in windows of size g are resonances in the sense of Section 4. 0.92 < 0.93: loss in Lemma 2.3. 0.95 < 0.96: exp(−½m_x^{0.96}) ≤ ½exp(−9m_x^{0.95}), so (X3) survives |ξ| ≤ r_c. The factors m_x^C are absorbed by (log N)^{C_10}, and by (6.9) (log N)^{C_10} is harmless, because exp(−c(log log N)⁴) beats every power of log N.

### (c) Energies and phases near the crossing

Everything is covered.

* For given (N,κ,E) either |E| > λδ_N or all ‖2y+φ−κω−c_I+kω‖ ≥ 4δ_N (then Lemma 5.5), or |E| ≤ λδ_N and |y−y_k| ≤ 2δ_N for some k (then Section 6). With s1 this is exhaustive.
* |E| > λδ_N: at scale m_g the tube of type I is empty. At the scale M_0 > m_g of Lemma 5.3 it is empty as well. For |E| ≤ λδ_N Lemma 5.3 removes a set of phases of measure CN·exp(−M_0^{1/2}); this concerns only the decay statement (b), not (a). The boxes of size m_x are used in Section 6 only at E = 0, ξ = 0, and are then perturbed.
* Energies near f(k): these matter only on the 2R+1 lines of the strip. There the problem is one-dimensional, v(y)+v(y+c)−e with c = φ+dω, and (0.2) keeps c away from the only degenerate value 1/2. Lemma 5.4(i) and Proposition 5.1(b) are uniform in e.
* Two different crossings: 2(y_k−y_{k'}) ≡ (k'−k)ω, so |y_k−y_{k'}| ≥ cN^{-1.01} for k ≠ k', which is much larger than r_c; for k = k' the distance is a multiple of 1/2.
* The strip near the crossing: sites near the diagonal with D(i) < N^{1/10} (in Regime B, D(i) < 3N^{1/10}) are put into 𝔅; there are at most CN^{1/10} such i.
* If |k| > 2N, then I ∩ I\* is empty, 𝒲 is empty, R = 1, and the proof works without holes.

### (d) Numerics

See Section 6 of this report. For the cosine and for an odd potential, with R = 1 and f(0) = 0.7λ, f(1) = 0.3λ, f(−1) = −0.45λ, the smallest singular value near a crossing is min_a|b_aξ−E|, as the text says, except when an ordinary resonance outside the diagonal is closer.

### (e) Section 8

*Borel sets and Fubini.* The eigenvalues of the boxes are continuous in (ω,x), and "good" is defined by finitely many inequalities between continuous functions, so 𝔅_N is Borel. For fixed x (with 2x+φ−c_I ∉ ℤ for type I) the ω-section of 𝔅 is a null set by Proposition 7.1 and Borel–Cantelli. N_0 may depend on x; this does no harm.

*Generalized eigenfunctions.* The proof through the densities F_{nm} is complete. Fact 0.4(3) is not needed.

*Step 1.* At most N^{0.81·30} = N^{24.3} bad small boxes, but about N^{27}/8 disjoint annuli, so one annulus has none. The tubes are excluded by (0.2) (type II) and by (8.1) (type I). *Step 2.* The iteration stays in K/10 ≤ |k| ≤ 10K, and K(N+1)/K(N) → 1, so all large |k| are covered.

*All f.* Ω_φ does not depend on f. The null set may depend on f, and the theorem has the quantifiers in this order. That is right.

*The proof gives more than is stated.* The section argument works for every x. So the text proves: for **every** θ_1 (with 2θ_1+φ ∉ c_I+ℤ if v is of type I) and almost every ω ∈ Ω_φ. I recommend stating this, see (f).

### (f) Section 9

*Is a sentence stronger than what is proved?* No. One sentence is weaker than what is proved: point (i) of "Not settled" gives up "the null set of Section 8" and says that the theorem is about almost all θ_1. By (e) only the phases with 2θ_1+φ ∈ c_I+ℤ are left out for all ω.

*Credit.* Fair in substance. Two things are missing. First, for v without symmetries localization at all energies is already [BK, Theorem 2.2], for every pair of phases and all interactions of low complexity. The new part is the case of symmetric v. Second, the earlier work on two-dimensional quasi-periodic localization is mentioned only through [BK]; the main sources should be named, for instance the papers called [BGS] and [B4] in the bibliography of [BK].

*Does Theorem 1 answer the sentence quoted from [BK]?* The sentence is: "In the case where excluded energies belong to the non-interacting spectrum, the question of localization/delocalization remains largely open." Theorem 1 answers it on the side of localization, with these limits: interactions f(n_1−n_2) of finite range with |f| ≤ mλ, λ ≥ λ_0(v,R,m,η,ε), and typical phases. It says nothing about general interactions of low complexity, or about fixed λ and very strong interaction. In the latter regime [BK] announce some absolutely continuous spectrum for the cosine, for suitable phase differences near 1/2; this does not contradict Theorem 1, since λ_0 depends on m and η.

*Suggested text for Section 9.*

1. "For v without the symmetries of types I and II, localization at all energies is [BK, Theorem 2.2], for every pair of phases and for all interactions of low complexity. Theorem 1 is new for potentials with a symmetry. For these [BK, Theorem 2.3] excludes the energies with |E−U_j| < λ exp(−(log λ)^μ), where the U_j are the values of the interaction, and assumes that v is analytic in |Im z| ≤ 20."
2. "The proof gives: for every θ_1 ∈ ℝ, with 2θ_1+φ ∉ c_I+ℤ if v is of type I, and for almost every ω ∈ Ω_φ (the null set may depend on θ_1, φ, f, λ), the conclusion of Theorem 1 holds."
3. "The excluded phases cannot all be included. Let f = 0 and let h(θ_1) have infinitely many eigenvalues, with normalized eigenfunctions u_a. If v is of type II and φ = 1/2, then h(θ_1+1/2) = −Uh(θ_1)U^{-1} with (Uu)(n) = (−1)^n u(n), so all u_a⊗Uu_a belong to ker H. If v is of type I and 2θ_1+φ+kω ∈ c_I+ℤ, the same holds with (𝒱_ku)(n) = (−1)^n u(k−n) instead of U. So 0 is an eigenvalue of infinite multiplicity. An infinite-dimensional closed subspace of ℓ² always contains functions that do not decay exponentially. Hence the statement on the eigenfunctions in Theorem 1 is false at these phases, although the spectrum is pure point when both one-particle operators have pure point spectrum."

Proof of the last step in 3: if every element of the closed subspace V decayed exponentially, V would be the union of the closed sets V_j = {ψ ∈ V: |ψ(n)| ≤ j e^{−|n|/j} for all n}. By Baire's theorem one V_j would contain a ball of V. But V_j is compact, so dim V < ∞. This remark is my own; [BK, Remark 2.4(5)] contains a related example of a bounded solution at energy 0 that does not decay. So for f = 0 the value φ = 1/2 is not an open case, it is excluded for a reason. Open, as far as I can see, are a λ_0 that does not depend on η, and the excluded phases when f ≠ 0.

4. In the last sentence of "Settled", the sets whose measurability is needed are sets of triples (ω,θ_1,φ), not only of pairs (ω,φ). They are Borel, because all functions in 8.1 are continuous in φ too.

*Literature up to 30 December 2026.* I found no publication that contains Theorem 1 or a part of it for symmetric v. See Section 7 of this report.

## 4. Record of the check

I list the decisive computations, so that they can be compared.

### Section 5

*Local inverses (l. 327).* At most Cm non-zero terms, at distance between m/2−1 and m/2+1, inside the window [m/3, m/2+2] of the definition. Each is ≤ exp(−(3/2)γ(m/2−2)). OK.

*5.1.* 9/5 > (3/2)(1+N^{-1/10⁴}). Measure ς_N ≤ exp(−N^{c_3}), exp(−N^{c_4}) since c_3, c_4 < c_2/2. Initial scales: ε_1(1,c,e) ≥ cN^{-2}, exceptional measure ≤ CN²(N²λ^{-1/5})^{c_v} ≤ λ^{-c_v/6} ≤ exp(−N^{c_3}), as N^{c_3} ≤ (log λ)^{1/2}. The rate of the Neumann series is (4/5)log λ − log 8 = 3.2γ − log 8 ≥ γ_N.

*Lemma 5.2.* Points of B_j with distance ≥ 3M_j give disjoint boxes with distance ≥ M_j ≥ 3M_{j−1}, so s_{j−1} ≥ M_j^{1/50}s_j. Σlog M_j ≥ 46(1−3τ_4)log N − CJ, and 0.92(1−3τ_4) > 0.85 > 0.81. So 0 ∉ B_J. In the step (k+1)l ≤ 2M^{1/50+45/46} ≤ 2M^{0.9983} and (k+1)M^b ≤ 2M^{0.97}; the relative loss is CM^{-0.0017}, less than M^{-0.001}. The product of the J ≤ C losses is ≥ 1−2M_0^{-1/1000}, and γ_{M_0}(1−2M_0^{-1/1000}) ≥ γ_N because M_0 ≤ N^{2τ_4}. The absorbing layer of the box Q_M is not touched, since 0.6M+l/2+1 < 0.9M. OK.

*Lemma 5.3.* (i): the parameters κ+p_1−p_2 are ≤ 5N ≤ exp(M_j^{c_4}); measure ≤ exp(−N^{τ_4c_3/2}). (ii): boxes with interaction at most (4l+2R+1)l^C; the others at most l^CN^{4/5} outside the tubes; together ≤ N^{0.81}. The tube of type I is exactly (5.1), |p_1+p_2+p'| ≤ 2N+6l ≤ 3N. Total ≤ exp(−N^{τ_4c_3/2})+CN exp(−N^{τ_4/2}) ≤ exp(−N^{c_4}). OK.

*Lemma 5.4.* (i): the number of components is bounded because the functions divided by ε_1 lie in a compact family of non-zero analytic functions; the shifted functions F∓λ^{-c♮} belong to the same family and are not zero by (0.2). (ii): on a segment of slope |s| ≤ 1 either ε_τ ≥ λ^{-c♮/2} and the length is ≤ Cλ^{-c♮c_v/2}, or the segment lies in a removed strip. N ≤ λ^{c'c_v/1000} makes this shorter than min‖kω‖. The set is closed after the removal of open strips, as [BK, Theorem 5.1] requires. OK.

*Lemma 5.5.* A: |𝔅| ≤ 2N^{0.81}; the entries change by C λ^{1−2c'} for |y−y_0| ≤ 8ϱ; exceptional measure λ^{-8c'} < ϱ = λ^{-2c'}; U ≤ N^{0.82}; result 80ϱ exp(−N^{0.13}/8). B: M_0 = 2exp(7m_g^b), ϱ = exp(−m_g^{0.97}), CN²exp(−m_1^{c_4}) < ϱ since τ_1c_4 > τ_0, U ≤ N^{0.82} if τ_1 ≤ 1/200. OK with s1.

*Reduction.* 2exp(−N^{1/10})+CN exp(−N^{1/200}) ≤ exp(−N^{c_3}), as c_3 ≤ 10^{-3}. OK.

### Section 6

*6.0.* The potential of h(y_k+ξ+φ−κω) at n is λv(c_I−(y_k−ξ)−(k−n)ω) = −λv(y_k−ξ+(k−n)ω). The reflection n → k−n and the sign (−1)^n give −h(y_k−ξ). F becomes f(n_1+n_2−k+κ). On J(i)×J(i) we have F = 0 and W = 0. The number of intervals in {D ≤ D(i) < 2D} is in fact ≤ 4. I also checked (6.1) numerically (error 2·10^{-12}).

*6.1, Step 1.* ε_a' is even, so |ε_a'−b_a| ≤ Cg|ξ|²r_0^{-3} ≤ Cr_0|b_a|, since |ξ| ≤ 2r_c ≤ 2r_0² and |b_a| ≥ 2g. If ε_a = E has a non-real solution, its conjugate is a second one, against injectivity. So the poles are real. (6.3) OK.

*Step 2.* 𝓔_a = (𝒯−ε_a)Π_a has rank ≤ 1 because Π_a has rank 1; its size comes from P_a at the ends of J_a, which have distance ≥ D_a/5 > D_a/8 from i_a. (6.5) is an identity. Outside the discs |ε_a−E| ≥ ½g exp(−γD_a/40), and 1/40 < 1/11. (6.6): log Φ ≤ 1+N^{0.812}(N^{1/200}+...) ≤ N^{0.82}. All objects are analytic in |ξ| < r_c outside the discs.

*Step 3.* The excluded length for ξ_1 is ≤ 2r_cN^{-1} < r_c/8. The algebra of RR' and ÃR' is right; the coefficient of Π_a vanishes. (6.7) OK. See also Part I of my second proof.

*Step 4.* P ≤ 2N^{0.82}/(N^{0.82}+½N^{0.95}) ≤ 4N^{-0.13} ≤ N^{-1/10}. OK. If S has measure ≤ β_N, the proposition follows from β_N+|𝓗| ≤ exp(−N^{1/200}).

*6.2, Step 5.* P_0 ≥ 1/(2log(40ϱt/|S''|)) ≥ N^{-1/190}/10. G''(z,ξ_a) ≤ log(258.5/6) = 3.77 ≤ 4 on Z_\*. G'' ≥ log(14ϱt/δ_a) ≥ γD_a/50 on ∂B_a. L_a ≤ #{i: |ξ_a−ξ\*| ≤ 8ϱte^{-i}}, and each such i gives |ε_a(ξ\*)−E| ≤ Cλξ\*e^{-j_0-i}, so (X5) applies at (ξ\*,E). The sum over the holes is ≤ (log N)^{-8}. OK.

*Step 6.* OK with s6. In the case t < ½ϱt_E the disc |ζ| < ½t_E has no holes, by (6.3).

*Step 7.* (6.10) holds in all cases. If |ξ_a| ≤ r_c/8 and j_a ≤ T'/2, compare on 2|ξ_a| < |ζ| < 2r_c; otherwise (1+j_a)/T' ≥ c. |b_a| ≤ Cλe^{-j_0-j_a} follows from |ξ_a| ≥ 0.9ϱ_1 ≥ 0.9ϱ^{-1}t_E, and (X5) applies at (r_c,0). For E = 0 all ξ_a are 0 and Ω_2 has no holes. The result P ≥ cN^{-1/190-1/100} ≥ N^{-1/20} contradicts (6.8). OK.

*6.3 (Regime A).* The exponents of λ^{-c'}: 1/12 < 1/11 < 2/11 < 1/5 < 2/5 < 1/2, and 1/6 < 1/5. Nice sites: pairs by Lemma 5.4(ii) with τ = −1, e = 0; the excluded strips do not occur by (0.1) and (6.11). (6.12), (6.13) OK; g ≥ e^{3.6γ} gives the decay in (X2). (X3): λΠ is λ times the indicator function of {(a,a): a ∈ 𝒲} up to O(λ/g), by Schur's test; all diagonal entries ≥ ½λ^{1−c'/6}, off-diagonal norm ≤ Cλ^{c'/11}. (X4), (X5) OK. (For 0 < j < 1 see s9.)

*6.4 (Regime B).* (6.14) with s7. Pieces: at most l_\*^{C_0}+2 points, groups of diameter ≤ 2m_x^{0.9996}, pieces ≤ m_x/10, gaps ≥ G/2. The ends of the inner pieces can be chosen neatly cut, because ν·w ≤ m_x^{0.999} is much smaller than G/8. (6.15) by Lemma 1.9 with errors exp(−γG/10). (6.16): (6.14) gives 1 = ‖û‖² ≤ ‖û‖\_∞²·Cl_\*(l_\*^{C_0}+2) ≤ m_x‖û‖\_∞², so |û(i(û))| ≥ m_x^{-1}. OK.

*Lemma 6.2.* (a) OK. (b) Case 1: ≤ Cm_x⁴. Case 2: 𝒢², 𝒢¹, or a (−1)-resonance at E = 0 for two points with distance ≥ 40m_x; the tubes are excluded by (0.1), by (6.11) and (0.2). Case 3: 𝒢³(0), since |∂\_xz| ≤ 3g ≤ λexp(−m_x^{b_1}). Total m_x^CN^{4/5}. OK.

*6.5.* (X2): (6.17) from decay at distance ≥ D_a/5; |E_a−E_{a'}| ≥ 4g for all a ≠ a'; decay of P_a(x) by Lemma 2.3 with |V_1| ≤ g ≤ λ^{-3l_\*}. (X4): CN²exp(−m_1^{c_4}) ≤ r_c/8. |𝔅_1| and |𝔅_2| as claimed. (X3): in Case 1 |q_1−q_2| ≥ 5m_x, so one factor of φ_a(q_1)φ_a(q_2) is small. In Case 2 all eigenpairs that matter are nice. For b ≠ b(a), |e_a−e_b\*| ≥ 5g. For b = b(a), the projection Π(0) has the eigenvalue 1 on Ψ_ab up to O(ϰ), so |c_ab| ≤ 2(κ_1+Cλϰ)/λ. Hence κ_1 ≥ exp(−4m_x^b), and ‖Ã_0^{-1}‖ ≤ exp(9m_x^b). The passage to |ξ| ≤ r_c, |E| ≤ λδ_N costs exp(−½m_x^{0.96}). OK.

*6.6.* The reduction of (X5) to Lemma 6.3 is right: |ε_a(ξ♯)−2ξ♯E_a'| ≤ e^{−m_x^{0.96}}|ξ♯|. (1): (20l+20)^{0.93} is much smaller than γw(l), w(l) = [l^{0.998}], so a second bump of û at distance |q| gives two disjoint intervals with nearly equal eigenvalues, that is 𝒢¹_l. (2): m^{b_1} ≤ j/2, (5m)^{0.93} > m^{0.91}, so either 𝒢²_m or 𝒢³_m(ê); ς_l ≤ exp(−2c_9j^{c_9}) for l ≥ j/100. (3): OK with s2.

### Section 8

|E| ≤ (m+5)λ for a polynomially bounded solution: OK. (8.2): Cs·e^{−(3/2)γ(s/2)} ≤ e^{−γ(s/2+2)} for large s. Step 1: |E−E_j| ≤ exp(−N²). Step 2: the change of the inverse from E_j to E is ≤ 2exp(6s^b−N²), negligible against exp(−(3/2)γs), s ≤ N. e^{−γK/40} ≤ e^{−γ|k|/200} for |k| ≤ 5K. OK.

### Interface

Used in my part, each compared with its statement: Lemmas 1.1 to 1.4, 1.6(c), 1.6(d) (including the last sentence, with s' = 0, in 6.3), 1.7 (approximants, with the small change in s3), 1.8, 1.9; Proposition 2.2(b), (c); Lemma 2.3 with Remark 2.4; Lemma 3.1(a), (b); Lemma 4.1; Proposition 4.3(a) with τ = 1 and with τ = −1, E = 0; Proposition 4.3(b); Lemma 4.4; Proposition 7.1. Apart from the approximants (s3), each is used exactly as stated. The threshold b_1 = 0.91 in Section 4 is what Section 6 needs. In the other direction, 7.2 uses Proposition 5.1(b) only for |κ| ≤ 2N+R at scale N; the small boxes at distance K are handled by Lemma 4.2 directly. This is right, since |κ| ≤ exp(M^{c_4}) would fail there.

## 5. Second derivation of Proposition 6.1

Only (X1) to (X5), (6.2), (6.3), (6.5), (6.6) and (6.9) are used. Part I gives (6.7) by a shorter route. Part II replaces 6.2: it bounds a Green function from the set S to the point ξ_1, that is, it follows the Brownian path backwards in time. It does not need the interval of length ℓ, the bound of P_0 on the holes, or (6.10).

### Part I: the lower bound (6.7)

Put 𝓔' = Σ_a λ/(ε_a−E)·𝓔_a. Then AR = Ã+iλ1_𝔅+𝓔' = (1+X)Ã. Where AR is invertible, (1+X)^{-1} = Ã(AR)^{-1} = 1−(iλ1_𝔅+𝓔')(AR)^{-1}, so

1/D_\* = det(1−(iλ1_𝔅+𝓔')(AR)^{-1}).

At ξ = ξ_1 let c_a = λ/(ε_a−E) and R' = 1−Σ_a c_a/(1+c_a)·Π_a. Since c−c/(1+c)−c²/(1+c) = 0, RR' = 1−Σ_{a≠a'} c_ac_{a'}/(1+c_{a'})·Π_aΠ_{a'} = 1+O(e^{−γN^{1/10}/13}), since ‖Π_aΠ_{a'}‖\_1 ≤ e^{−γN^{1/10}/12} by (X2), as in Step 3. Here |c_a/(1+c_a)| = λ/|ε_a−E+λ| ≤ 2, and |c_a| ≤ 2λN⁴/(gr_c). So ‖R^{-1}‖ ≤ N⁴ and ‖(AR)^{-1}‖ ≤ N⁴M_1. The trace norm of 𝓔'(AR)^{-1} is ≤ 1/2. Lemma 1.2 gives log(1/|D_\*(ξ_1)|) ≤ 1+|𝔅|log(λN⁴M_1+2) ≤ N^{0.82}.

### Part II: harmonic measure

Suppose |S| > β_N = exp(−N^{1/190}). I show P_{ξ_1}[K;Ω] ≥ N^{-1/50} for a compact K ⊂ S. This contradicts (6.8). G_Ω is the Green function of Ω with the singularity log(1/|z−w|).

**(0) Choice of K.** There are at most 4N^{1/190} intervals ±[t,2t], t = 2^iβ_N/4 ≤ 2δ_N. So |S∩[t,2t]| ≥ β_N/N for one t and one sign, say +. Remove the points at distance < β_NN^{-5} from some ξ_a; they have measure ≤ 2β_NN^{-2}. Let K be compact in the rest, |K| ≥ β_N/(3N). K ⊂ Ω, since δ_a < β_NN^{-5}.

**(1) Reduction to the Green function.** Let p(z) be the mean of G_Ω(z,w) over w ∈ K. Since G_Ω(z,w) ≤ log(2r_c/|z−w|), p ≤ Λ := log(4er_c/|K|) ≤ 2N^{1/190}. p/Λ is bounded and harmonic in Ω∖K, ≤ 1 on K and 0 on ∂Ω. By the maximum principle (irregular points of K form a polar set and do not matter) and the symmetry of G_Ω

P_{ξ_1}[K;Ω] ≥ p(ξ_1)/Λ ≥ (2N^{1/190})^{-1} · min_{w∈K} G_Ω(w,ξ_1).

G_Ω(·,ξ_1) is superharmonic and ≥ 0. So G_Ω(w,ξ_1) ≥ P_w[Q;Ω]·inf_Q G_Ω(·,ξ_1) for every compact Q ⊂ Ω, and such steps can be put one after the other. Fix w ∈ K, t ≤ w ≤ 2t.

**(A) Away from w.** *Case t ≥ ½ϱt_E.* Let Δ = {|ζ−w| < ϱt} and Q_1 = {|ζ−w| = ϱt, |Im ζ| ≥ ½ϱt}. Without holes P_w[Q_1;Δ] = 2/3. Let B_a meet Δ and let g_2 be the Green function of {|ζ−w| < 2ϱt}. Then g_2(w,ξ_a) = L_a := log(2ϱt/|w−ξ_a|) and g_2(·,ξ_a) ≥ log(½ϱt/δ_a) ≥ γD_a/50 on ∂B_a. So P_w[B_a;Δ] ≤ 50L_a/(γD_a). L_a is at most the number of integers i ≥ 0 with |ξ_a−w| ≤ 2ϱte^{-i}, and i ≤ N^{1/190}+5log N. By (6.2) each such i gives |ε_a(w)−E| ≤ Cλwe^{-j_0-i}. By (X5) at (w,E), summation over i and dyadic D, and (6.9), Σ_aP_w[B_a;Δ] ≤ (log N)^{-8}. So P_w[Q_1;Ω] ≥ 1/3. *Case t < ½ϱt_E.* By (6.3) the disc |ζ| < ½t_E contains no hole, and w < ϱt_E. With Q_1 = {|ζ| = ½t_E, |Im ζ| ≥ ¼t_E} again P_w[Q_1;Ω] ≥ 1/3 (Poisson kernel).

**(B) Up to the circle |ζ| = ϱ_1.** Let ϱ_1 = max(2t,ϱ^{-1}t_E) and K_2 = {|ζ| = ϱ_1, |Im ζ| ≥ ½ϱ_1}. As in s6, ϱ_1 ≤ ϱ³r_c/8. In both cases |Im z| ≥ ¼ϱ³ϱ_1 for z ∈ Q_1, because ϱ_1 ≤ 2ϱ^{-2}t in the first case and ϱ_1 = ϱ^{-1}t_E in the second. From z the set K_2 is reached inside one half plane, at height ≥ ¼|Im z| (much larger than all δ_a) and inside |ζ| < 4ϱ_1 < r_c, by a chain of at most C log(1/ϱ) discs, each contained together with the disc of the fourfold radius in this region. So P_z[K_2;Ω] ≥ cϱ^C for z ∈ Q_1.

**(C) From K_2 to K_3 = {|ζ| = r_c/8, |Im ζ| ≥ ½|ζ|}.** Let T' = log(r_c/ϱ_1), so 3j_0+log 8 ≤ T' ≤ 2N^{1/190}. Let 𝔸 = {½ϱ_1 < |ζ| < r_c/8} and z ∈ K_2. Without holes P_z[K_3;𝔸] ≥ c_1/T': the circle |ζ| = r_c/16 is reached before ½ϱ_1 with probability log 2/log(r_c/8ϱ_1), then use scaling. Let B_a meet 𝔸, and j_a = log⁺(|ξ_a|/ϱ_1).

* For ζ ∈ B_a, P_ζ[K_3;𝔸] ≤ log⁺(2|ζ|/ϱ_1)/log(r_c/4ϱ_1) ≤ 2(1+j_a)/T'.
* The Green function of {|ζ| > ¼ϱ_1} at (z,ξ_a) is ≤ 2.7 for |z| = ϱ_1, |Im z| ≥ ½ϱ_1 and real ξ_a, |ξ_a| ≥ 0.49ϱ_1. On ∂B_a it is ≥ log(|ξ_a|/4δ_a) ≥ γD_a/50. So P_z[B_a;𝔸] ≤ 135/(γD_a).

Hence P_z[K_3;Ω] ≥ (1/T')(c_1−270Σ_a(1+j_a)/(γD_a)). By (6.3) and t_E ≤ ϱϱ_1, |b_a| ≤ 2|E|/|ξ_a| ≤ Cλe^{-j_0-j_a}, so |ε_a(r_c)| ≤ Cλr_ce^{-j_0-j_a}. By (X5) at (r_c,0) and (6.9) the sum is ≤ (log N)^{-8}. So P_z[K_3;Ω] ≥ c_1/(2T'). If E = 0, all ξ_a are 0 and 𝔸 has no holes.

**(D) From K_3 to ξ_1.** Let z ∈ K_3, say Im z > 0. G_Ω(z,ξ_1) = G_Ω(ξ_1,z), so start at ξ_1. The disc |ζ−ξ_1| < ϱr_c is left through {Im ζ ≥ ½ϱr_c} with probability 1/3 without holes. The holes cost Σ_a50L_a/(γD_a) with L_a = log(2ϱr_c/|ξ_1−ξ_a|) ≤ 4log N, because |ξ_1−ξ_a| ≥ r_cN^{-4}. By (X5) at (ξ_1,E) this is ≤ (log N)^{-8}, as in (A). So the probability is ≥ 1/4. A chain in the upper half plane, with cost cϱ^C, leads to {|ζ−z| ≤ r_c/64}. There G_Ω(ζ,z) ≥ log 2, because {|ζ−z| < r_c/32} ⊂ Ω. So G_Ω(z,ξ_1) ≥ cϱ^C.

**Result.** G_Ω(w,ξ_1) ≥ ⅓·cϱ^C·c_1/(2T')·cϱ^C for all w ∈ K, and P_{ξ_1}[K;Ω] ≥ cN^{-2/190}ϱ^C ≥ N^{-1/50}, since ϱ^C ≥ N^{-1/1000}. With (6.8) this is a contradiction. So |S| ≤ β_N, and Proposition 6.1 follows. ∎

*Why the holes cannot be treated more cheaply.* (i) Multiplying D_\* by Π_a(ξ−ξ_a) removes the poles, but this costs about N in the logarithm, more than N^{0.95}. (ii) A union bound over all holes at once fails: up to about N holes can sit at distance ~t_E from 0, and their total capacity is ~(log N)/γ. The paths have to go around them through the half planes, and (X5) is needed where a path starts or ends on the real axis and in the annulus between ϱ_1 and r_c. Both the text and the proof above do this.

## 6. Numerical tests (evidence, not proof)

Double precision, ω = golden mean, R = 1, f(0) = 0.7λ, f(1) = 0.3λ, f(−1) = −0.45λ, so f(k) lies in the spectrum without interaction. Potentials: cos 2πx and v(x) = (sin 2πx+0.6 sin 4πx)/1.6 (type I only).

1. **Smallest singular value near a crossing, full SVD, N = 14, λ = 30, 100, four crossings.** At ξ = E = 0 there are 8, 12, 14 and 20 singular values below 10^{-9}, for 19 to 24 sites with D(i) > 0. For the cosine, E = 0 and ξ = 10^{-10}, ..., 10^{-3}: σ_min(A(ξ)) = min_a|b_aξ−E| within 0.2 percent, where b_a = 2λv'(y_k+aω) is the slope without corrections. For the odd potential with λ = 30 the ratio is between 0.45 and 0.92 with these slopes.
2. **Larger boxes, sparse LU, N = 22 and 32, 30 series with 400 random ξ each** (|ξ| ≤ 10^{-3} or 10^{-6}, E/λ between 0 and 3·10^{-3}). Here b_a is twice the exact slope of the eigenvalue branch of h_I(y_k). The median of σ_min(A(ξ))/min_a|b_aξ−E| is 1.00 in 26 series. It is 3.05 in one series; the closest branch there has D(i) = 1.8 and feels the absorbing layer. It is 0.29, 0.31 and 0.50 in three series with E ≠ 0. There the singular vector sits on one site off the diagonal, that is, on an ordinary resonance which belongs to 𝔅.
3. **Algebra of 6.0 and 6.1.** (6.1): error ≤ 2·10^{-12}. (6.5): relative error ≤ 2·10^{-14}. ‖Ã^{-1}‖ between 0.08 and 1.1, also for complex ξ. log|D_\*| between −58 and −325 for |𝔅| between 21 and 61, compatible with (6.6), (6.7).
4. **Density of slopes, one-dimensional operator with 3001 sites.** The largest fraction (over ê) of eigenvalues with |slope−λê| ≤ λe^{-j} is .226, .121, .069, .040, .025, .016, .009, .006, .004 for j = 0, ..., 8 (cosine, λ = 20). Similar for the cosine with λ = 3 and 6 and for the odd potential with λ = 6 and 20. This supports (X5). For the odd potential with λ = 3 the fraction stays near .23 for j = 3, ..., 6. The reason is that about 23 % of the eigenvectors are extended there: the median of their participation number 1/Σ|u|⁴ doubles from 203 to 407 when the number of sites goes from 1501 to 3001, and their slopes average out to nearly 0. In the other five cases the participation number is at most 5. This is no contradiction, since the text needs large λ and proves localization of the eigenvectors it uses; but it shows that (X5) is a statement about the localized regime and not a general fact.
5. **Toy model for 6.2.** 2801 holes with radii e^{−γD_a} at E/b_a, for eight values of γ, so that the total capacity Σ1/(γD_a) runs from 0.7 to 87. The harmonic measure of the target, divided by its value without holes, falls from 0.22 to 0.005 and from 0.18 to 8·10^{-5} for two positions of the target, when the b_a are slopes of the cosine. This is roughly a power of the capacity (local exponents between −0.6 and −2.9), not an exponential. When the slopes accumulate at one value, against (X5), it falls from 0.06 to 7·10^{-7}.
6. **Random phases, energies near f(k).** y uniformly distributed in [0,1], κ = 2, φ = 0.137. The table gives the fraction of samples with σ_min(A) < s, for s = 10^{-2} / 10^{-3} / 10^{-4}.

| Run | E = 0 | E = f(0) = 0.7λ | E = f(1) = 0.3λ | E = 0.5123λ |
|---|---|---|---|---|
| cosine, λ = 30, N = 14, 6000 samples | .082 / .0053 / .0003 | .087 / .0078 / .0015 | .140 / .0140 / .0008 | .079 / .0103 / .0013 |
| cosine, λ = 100, N = 20, 3000 samples | .080 / .0067 / .0007 | .054 / .0060 / .0003 | .097 / .0113 / .0010 | .056 / .0050 / .0000 |
| odd potential, λ = 100, N = 20, 3000 samples | .255 / .0290 / .0040 | .085 / .0087 / .0007 | .092 / .0073 / .0007 | .077 / .0080 / .0007 |

The fractions are roughly proportional to s. The energies f(0) and f(1) behave like the unrelated energy 0.5123λ. There is no sign of a flat resonance.

## 7. Literature and [BK]

*[BK], read in the TeX source of arXiv:1811.09692v2 (24 December 2018).* Theorem 5.1 with Remark 5.2 is quoted correctly in 0.4(2): (0.1) as Diophantine condition, closed semialgebraic set, no segment longer than min_{1≤|k|≤2N}‖kω‖, exponent 3/4+3δ, constant depending on the Diophantine constant only. These hypotheses hold at each place in my part where the theorem is used (Lemma 5.4(ii); Proposition 4.3(a)). Theorem 2.2 is the asymmetric case, Theorem 2.3 the symmetric case. Section 9 describes the energy restriction of Theorem 2.3 correctly. A side remark: the example in [BK, Remark 2.4(5)] seems to be misprinted. For the cosine and θ_1 = θ_2 = 1/4 the solution lives on n_2 = −n_1; on the diagonal one needs θ_2 = θ_1+1/2. This does not concern the text.

*Search up to 30 December 2026* (arXiv listings and API for math.SP and math-ph, author searches, Hexagon, web). Nothing I found proves localization for two interacting quasi-periodic particles with symmetric v near the energies 0 and f(k). Closest: W. Liu, arXiv:2007.00578 (general inductive scheme, not this diagonal frequency); Cao, Shi, Zhang, arXiv:2603.07180v2 (ℤ^d with one phase); Ge, Jitomirskaya, arXiv:2612.25132 (one particle). A search cannot exclude that something was missed.

## 8. Limits

*Not checked.* Sections 0 to 4 and 7 are the subject of the other audit. I read them completely, but my verdict uses them only as statements. I did not check the proof of [BK, Theorem 5.1] completely, and I did not compare with the journal version of [BK]. I did not look for explicit values of λ_0 or of the exponents.
