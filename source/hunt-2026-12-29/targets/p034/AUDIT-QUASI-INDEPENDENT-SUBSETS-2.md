*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md`: Sections 3 to 6 and 8 and the appendix, that is, Lemma 3.1, Proposition 4.1, Lemmas 5.1 and 5.2, Theorem E′ and the deduction of Theorem 1. Its verdict on this part is VALID in every point: no error and no gap. The three optional remarks on wording in Section 2 are carried out in the published version. Section 4 contains a second derivation of Lemma 3.1. sha256 of the original report: 17d124afb4a2c96b70309687ad1a05041379977aae5f50fa5231b39c0a4ec760.*

# Audit 2 of 2: "Sets with A(Λ)=B\_0(Λ) whose quasi-independent subsets have proportional rank"

Written by an AI agent; no human has checked this report.

**Object.** `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md`, 72251 bytes, sha256 `d0f40c65ee85bde74dda5f1b23ee36ee838b32c503244f2d72af520b111bbf8a`, and the sheet text, 2556 bytes, sha256 `40c21dbf0f015a863f2f57d93f426e7105feb771b11a2e4b929ca822abe37310`. Both hashes agree.

**My part.** Sections 3, 4, 5, 6, 8 and the Appendix line by line; Section 0 and Lemmas 2.1, 2.2 as far as they are used there. I read the whole text once. I have not looked at reports on earlier checks of the text or at the report of auditor 1.

**Result.** I found no error and no gap. Every statement of my part is proved as it is stated, with the constants as stated. Theorem 1 follows from Facts 1, 2, 3, Theorem 2, Lemma 7.1 and the numbered statements of [LS] that are quoted. There are three optional remarks on wording (Section 2); none of them is needed for correctness.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Section 0 as far as used; quotation and use of Facts 1, 2, 3 | VALID |
| Lemma 2.1 (as used in Section 4) | VALID |
| Lemma 2.2 (as used in Section 8) | VALID |
| Formulas (3.1), (3.2) | VALID |
| Lemma 3.1 | VALID |
| Proposition 4.1 | VALID |
| Lemma 5.1 (Section 5, Appendix) | VALID |
| Lemma 5.2 (Section 5, Appendix) | VALID |
| Theorem E′ (Section 6), including (6.2) for every ε | VALID |
| Section 8: the claim, and the deduction of Theorem 1 | VALID |
| Theorem 1, given Theorem 2 and Lemma 7.1 (part of auditor 1) | VALID |
| **My part as a whole** | **VALID** |

## 2. Findings

None is an error. All three are optional.

1. **Section 6, parenthesis after (6.2); wording.** "The first statement uses only the quasi-independence of X modulo Γ\_1, the bound for the overlaps and Lemma 4.1 of [LS]" leaves out facts that are also used and that were established just before: H″\_x ⊂ Γ\_1 (so that the functions ψ(S\_x) have their spectrum in Γ\_1), the sets H″\_x − v\_x are m-free, and d ≥ d\_0. The second statement also needs that these sets are m-free. Suggested text: "The first statement uses only the inclusions H″\_x ⊂ Γ\_1, the quasi-independence of X modulo Γ\_1, and Lemma 4.1 of [LS] for the m-free sets H″\_x − v\_x (d ≥ d\_0, small overlaps), in which the numbers ε\_xh are arbitrary; the second one uses Lemma 2.2(b) of [LS] for the same sets, again for arbitrary ε\_xh."
2. **Section 3, end of a round; wording.** At "as long as this is possible" one may add "(this ends, since W/Y\_j is finite)".
3. **Lemma 5.2; wording.** The text says rightly that it is important how D enters. One may add to the statement: "c does not depend on V, W′, A′, K′, D."

**General points.** No constant is used before it is chosen, and none depends on something it must not depend on. I found no sentence in my part that is stronger than what is proved, and no unstated genericity or smallness assumption. The quoted theorems are quoted with their hypotheses, and these are satisfied where they are used.

## 3. Line by line

### Section 0, Lemmas 2.1 and 2.2

- Facts 1, 2, 3 agree with [LS] Lemma 0.1, [NT] Theorem R (constant 4α^{-4}) and [D] Proposition 2.4 (same normalisation: 3κ²/K\_Z, κ²e^{-L\_δ}d\_Z, variance κ²/K\_Z of real and imaginary part, repetitions allowed). They are used within their hypotheses.
- Lemma 2.1(b): E|F\_k|^{1/2} ≤ (E|F\_k|)^{1/2} ≤ |F|^{1/2}e^{-4^k/4}. The sum over k ≥ 0 is 1.558 + 1.472 + 0.147 + … < 3.2.
- Lemma 2.2: extensions of characters of Γ\_{i-1} to Γ\_i exist exactly as described. The mean of the maximum is (q/π)sin(π/q) ≥ 2/π, and ω\_i is independent of x\_{i-1}.

### (a) Section 3

- (3.1): for W = Z^r ⊕ T one has |W/NW| = N^r|T/NT|, and |T/NT| = |T[N]| since T is finite. Rank and N-torsion do not increase for subgroups. This gives (3.2).
- One round. |B\_j| ≥ |A\_0|/2, so (i) gives h\_N(B\_j) ≥ D/2. We have p\_iW^{(i-1)} = W\_i + p\_iT\_{i-1} ⊂ V\_i ⊂ W^{(i-1)}, and W^{(i-1)} is finitely generated, so W^{(i-1)}/V\_i is a finite F\_{p\_i}-space.
- The maximality of V⁺ gives (3.5). The comparison with Y = V\_i gives log|V⁺/V\_i| ≤ |B\_j|/(MK) ≤ D/M.
- B\_j ∩ Y = A\_0 ∩ Y for Y ⊂ W^{(i-1)}, so (3.5) is condition (b) for V = V⁺, W′ = W^{(i-1)}. If at least |A\_0|/(2JΩ) elements were lost, (a), (b), (c) would hold. So under the assumption the loss is strictly smaller in every step, and the nonstrict bound in (3.4) follows. |A\_0|/(2JΩ) = ηMKD is right.
- W\_i + T\_i = V⁺ holds. y\_k ∈ W gives Ny\_k ∈ NW, so the index of NW + T\_{i-1} in NW + T\_i is at most N^l, and l log N ≤ D log\_2N/M. The cases l = 0 and V⁺ = W^{(i-1)} cause no problem.
- End of a round: log|Y\_j/NW| ≤ D/4 and log|W/Y\_j| ≥ D/2 − D/4 > 0. The sequence E\_j has at least D/(4 log N) terms.
- The final sequence is progressive: the elements before g\_i ∈ E\_j lie in Y\_j + ⟨g\_1,…,g\_{i-1}⟩, because E\_{j′} ⊂ B\_{j′} ⊂ Y\_j for j′ > j. It has at least JD/(4 log N) terms, against the strict bound in (ii).
- h\_N(B) = 0 for a nonempty B is excluded by (i), since K is finite. In Section 8 it is excluded by h\_N(B) ≥ 1/C\_1.
- If ⟨B⟩ has finite index in a torsion-free ⟨A\_0⟩, then h\_N(B) = h\_N(A\_0), and (i) says nothing about such subgroups. The proof does not need this: (b) comes from the maximality of V⁺, and (i) is used only for h\_N(B\_j) ≥ D/2.

### (b) Section 4

- W′ may be any subgroup, also infinite. 𝒱 is Lipschitz, and M ↦ ν*\_M is continuous (compactness and uniqueness of the maximum). The inner integral is a finite sum over Ẑ and is continuous in ζ, so ν\_(M) is a well-defined probability measure.
- Coefficients: for χ ∈ V∖{0} the inner factor is (ν*)^(0) = 1 and ∫χ̄(ζ)dζ = 0; for χ ∉ V the modulus is at most δ.
- The extension to G through G/{x : x|\_{W′} = 1} ≅ Ŵ′ has the coefficient 0 outside W′. This gives (4.2).
- (4.3): D ≥ 0 is used in the right direction, ∫H dν* = 𝒱 + D ≥ 𝒱.
- Different a ∈ A′ with the same image give a family with repetitions; Fact 3 allows it. M^ζ has the distribution of M because |a(ζ)| = 1.
- Constants: κ²d\_Z/4 ≤ N\_δ(A′)·5κ(Qd\_Z)^{1/2} gives κ/20.

### (c) Section 5 and the Appendix

- Lemma 5.1. (A.1) holds because the coefficients of ∏(1 + Re b̄) are nonnegative. The conditional probability is at most 2t/(1+t) ≤ 2t. This gives domination by the product measure with probability 2t ≤ 1. The integration uses tanh τ ≤ τ ≤ 1/2 and 2τ = 2s/K′.
- Lemma 5.2, letters: the linear independence of L modulo V + ⟨B⟩ uses pW′ ⊂ V, as stated. (A.2) is the independence of the two events.
- (A.3): almost surely the times are different, and then at most one b absorbs a. For a ∉ R\_u the exchange property in W′/R\_u is used correctly. An element b that can absorb a is not in S\_u, so R\_u = R\_u^b. The element a itself is counted in D\_a(u), hence D\_a − 1. HK′ ≥ 2 gives D\_a − 1 ≥ HK′/2.
- (A.4): [s,2s] ⊂ [0,K′] since 2s < 1 ≤ K′; the mean over [s,2s] is at most 4|A′|/(HK′).
- (iii) u log p ≤ 1/4 and 4 log p/H = ρ/4. (iv) Markov with k ≥ 8sH/ρ. (v) Probability at least 1/(ek), ρ\_1 = ρ/(8ek), c\_1 = ρ\_1/(2s). All are right.
- The constant c = min(1/2, ρ\_1η/H, c\_1/(p−1)) depends only on p, η, ρ, s. D enters only through (c), in m ≥ ρ\_1|A′|/(HK′) ≥ ρ\_1ηD/H.
- Small |A′| or an empty C\_u: the argument is on expectations, and the right side ρ\_1|A′| is positive, so the chosen realisation has X\_1 ≠ ∅. For |A′| = 1 condition (d) forces K′ ≤ s/ρ, and cK′ < 1; this is consistent.
- The proofs are those of Lemmas 3 and 4 of [SR] with D for log|W|; there, too, log|W| is used only through (c).

### (d) Section 6 against [LS], 5.1 to 5.4

- 5.1 (free subsets, K\_0(m,d\_1), |Φ|), 5.2 (partners, Lemma 4.3) and "Overlaps" in 5.3 do not use the norming number and do not contain ε. The constants θ\_1, M, d, d\_1, K are chosen in the same order. The expected number of bad pairs is at most M|X|d\_1²e^{-θd} ≤ |X|/16.
- **(6.2) holds for every ε, and so does the bound of the coefficients by δ.** I derived both again. In the expansion N^t = Σ\_e 4^{-|e|}(Σe\_x x)∏(t\_xψ(S\_x))^{(e\_x)} the term e contributes to χ only if χ − Σe\_x x ∈ Γ\_1. For χ = 0 only e = 0 remains. For χ ≠ 0 each term is at most 2^{-|e|}δ by Lemma 4.1 of [LS], which is stated and proved for arbitrary ε, and Σ2^{-|e|} ≤ 1 by quasi-independence modulo Γ\_1. The average over t leaves (√d/4)Σ\_x∫min(|S\_x|,|S\_x|²) ≥ √d|X′|/16 by Lemma 2.2(b) of [LS]; its proof bounds ∫|S\_x|⁴ by a number of quadruples, so it does not depend on ε. (5.2) and the second half of (5.3) of [LS] are used there only for ‖p^t‖.
- (6.1) is used only for F′ = {x + h}. |F′| = d|X′|, since the x are different modulo Γ\_1. The elements x need not belong to Λ; only x + h ∈ Λ∖Φ is used.
- For fixed t the numbers t\_xε\_xh are again independent and uniform, so the mean of ‖p^t‖ over ε is [[F′]]. Fact 1 is applied for each pair (t,ε). (1/20)(16/15)^{1/2} = 0.0516 < 1/16.
- K depends only on Λ and L.

### (e) Section 8

- There is no circle: J, η, κ, c\_\* depend on N, C\_1; δ, Φ on Λ and c\_\*; then ε\_1, ρ\_\*, c, L = C\_1/c; then K\_\*(Λ,L); then K\_0.
- (8.2) holds for all nonempty F ⊂ A\_0 by (H) and h\_N(F) ≤ h\_N(A\_0).
- Progressive sequences: k ≤ (π²/4)C\_1D < (10/4)C\_1D < JD/(4 log N), because J > 10C\_1 log N and D > 0.
- (8.3), (8.4) are right; d\_Z ≤ D uses NW′ ⊂ V and (3.2).
- Few relations: N\_δ(A′) ≥ 2c\_\* > c\_\* contradicts (8.1). The negation of (4.1) is stated correctly, with s′/K′ = 3κ²/K\_Z and s′ ≤ 3κ²/η = s\_\*/2.
- K′ > 4 > 2s\_\*, since s\_\* = 1/(8 log N) < 0.19. K′ ≥ s\_\*²/ε\_1 gives s′²/(2K′) ≤ ε\_1/8, which is less than the ε\_1/2 that is needed. Then E|C\_{s\_\*}| ≥ ρ\_\*K′d\_Z ≥ ρ\_\*|A′|, by monotonicity in u.
- Lemma 5.2 is applied with D = h\_N(A\_0); its hypothesis (c) is the second half of (8.3). s\_\* ≤ 1/(8 log p) since p ≤ N.
- X = {a\_j}: Σn\_ja\_j ∈ V′ implies p | n\_j, and n\_j ∈ {−1,0,1} gives n\_j = 0, also for p = 2. So X has m elements and is quasi-independent modulo V′.
- cK′ > cMK\_0 ≥ K\_\*(Λ,L). F′ ⊂ A′ ⊂ A\_0 and [[F′]]² > Lm|F′| ≥ (C\_1/c)(cD)|F′| = C\_1D|F′| contradicts (8.2).

### (f) Simple sets; nothing absurd

- {e\_i} in Z^∞: (R), (S) and the Sidon property hold.
- {3^k e\_1}: a Sidon set, so (S) holds, but (R) fails; the theorem says nothing.
- {e\_i + e\_j}: (R) holds, and the set is not a Sidon set. So the theorem says that (S) fails. This agrees with [LS] Lemma 4.3 (large sumsets).
- {e\_i + f\_j : (i,j) an edge}, for finite bipartite graphs of girth > 4 with disjoint letters and all degrees at least k\_n → ∞ in the n-th graph: a quasi-independent set is a forest, so |Q| = rank⟨Q⟩ and (R) holds; the set is not a Sidon set, so the theorem says that (S) fails. This agrees with Theorem E of [LS] (for graphs with equally many vertices on both sides), although the graphs contain no 4-cycle.
- {n e\_i : n ≤ n\_i}, n\_i → ∞: (R) fails, because {1,2,4,…,2^k}e\_i is quasi-independent of rank 1. (S) fails, too, because the set contains A\_1 + A\_1 with A\_1 = {1,…,k}e\_i.
- Λ ⊂ ∪(e\_i + W\_n) in Z^∞ ⊕ (Z/2)^∞: (R) holds with N = 2 by the proof of Corollary 3(b) (ℓ = 1); the result agrees with Corollary E3 of [LS] where both apply.
- A quasi-independent Q with ⟨Q⟩ finite of order prime to N has h\_N(Q) = 0. So (R) excludes elements of such orders, and there is no contradiction for them.

## 4. Second derivation of Lemma 3.1

This proof does not argue by contradiction and does not use the groups T\_i. The hypotheses and constants are those of the lemma. For a subgroup U ⊂ Γ let ℓ(U) be the largest number of terms of a progressive sequence in A\_0 ∩ U (0 if this set is empty).

**Step 1.** For 0 ≤ j ≤ J let λ\_j be the minimum of ℓ(U) over all subgroups U with |A\_0 ∩ U| ≥ (1 − j/2J)|A\_0|. The λ\_j do not increase, λ\_J ≥ 0, and λ\_0 ≤ ℓ(Γ) < JD/(4 log N) by (ii). So λ\_j − λ\_{j+1} < D/(4 log N) for some j < J. Let U attain λ\_j, B = A\_0 ∩ U, W = ⟨B⟩. Then |B| > |A\_0|/2 and h\_N(B) ≥ |B|/K > D/2.

**Step 2.** *If NW ⊂ Y ⊂ W and log|Y/NW| ≤ D/4, then |B∖Y| > |A\_0|/(2J).* We have log|W/Y| > D/4. Continue a progressive sequence with ℓ(Y) terms in A\_0 ∩ Y by elements g\_i ∈ B with g\_i ∉ Y + ⟨g\_1,…,g\_{i−1}⟩, as long as possible. Since Ng\_i ∈ Y and B generates W, there are more than D/(4 log N) of them. The whole sequence is progressive and lies in A\_0 ∩ U. So ℓ(Y) < λ\_j − D/(4 log N) < λ\_{j+1}, and therefore |A\_0 ∩ Y| < (1 − (j+1)/2J)|A\_0| ≤ |B| − |A\_0|/(2J). Finally A\_0 ∩ Y = B ∩ Y.

**Step 3.** Let U\_0 = W. Among the finitely many subgroups between p\_iU\_{i−1} and U\_{i−1} let U\_i be one for which |B ∩ U\_i| − MK log|U\_i/p\_iU\_{i−1}| is maximal. Then:

- (α) |B ∩ (Y∖U\_i)| ≤ MK log|Y/U\_i| for U\_i ⊂ Y ⊂ U\_{i−1};
- (β) log|U\_i/p\_iU\_{i−1}| ≤ |B|/(MK) ≤ D/M (compare with p\_iU\_{i−1});
- (γ) with q\_i = p\_1⋯p\_i: q\_iW ⊂ U\_i and log|U\_i/q\_iW| ≤ iD/M. This follows by induction, because multiplication by p\_i maps U\_{i−1}/q\_{i−1}W onto p\_iU\_{i−1}/q\_iW.

So NW ⊂ U\_Ω and log|U\_Ω/NW| ≤ ΩD/M ≤ D/4. By Step 2 the set B∖U\_Ω, which is the disjoint union of the sets B ∩ (U\_{i−1}∖U\_i), 1 ≤ i ≤ Ω, has more than |A\_0|/(2J) elements. So one of these sets has more than |A\_0|/(2JΩ) elements, and p = p\_i, V = U\_i, W′ = U\_{i−1} satisfy (a), (b), (c). ∎

**Second derivation of (A.3).** Let the elements b ≠ a arrive at the times K′τ\_b, and let T be the first time u with a ∈ R\_u. Before T the D\_a(u) − 1 elements b ≠ a of (R\_u + ⟨a⟩)∖R\_u have not arrived. By the exchange property a is absorbed exactly when one of them arrives, and each of them arrives at the rate 1/(K′−u) ≥ 1/K′. Hence 1 ≥ P(T ≤ K′) = E∫\_0^{min(T,K′)}(D\_a(u) − 1)/(K′ − u)du ≥ (1/K′)E∫\_0^{K′}(D\_a(u) − 1)^+du. ∎

## 5. Programs

They are in the folder `checks/quasi-independent-subsets-2/`; their outputs are not published. Numerical evidence is not a proof. Groups are treated by exact integer lattice arithmetic; logarithms are compared in floating point with the tolerance 10^{-9}. No assertion failed in any run.

| Program | What is asserted | Size |
|---|---|---|
| `test_lemma31.py` | Lemma 3.1 for random sets in Z^r and Z^m/R, N ∈ {2,3,4,6,8}; every formula of the proof; for the layer found (a), (b) for all Y, (c) | 12000 sets; 11328 layers with (i), (ii); for smaller J 44010 layers and 1302 cases without a layer, where the progressive sequence has the length that is claimed |
| `test_lemma31b.py` | the same for concentrated sets; M also multiplied by factors < 1, only to make V⁺ ≠ V\_i frequent | 1000 sets; 9223 layers; V⁺ ≠ V\_i 7649 times; 3557 cases without a layer |
| `test_second_derivation.py` | all steps of Section 4 above | 6000 sets, 46535 layers |
| `test_sec5.py` | families with repetitions, at most 9 elements, in F\_2^n (n ≤ 5), F\_3^n (n ≤ 3), and F\_5^n (n ≤ 2) for Lemma 5.1 only; all subsets enumerated; (A.1), the domination, Lemma 5.1; (A.2), (A.3) in the sharp form ∫E(D\_a−1)^+ ≤ K′ (exact), (A.4), (iii) to (v), V′ and the cosets of Lemma 5.2 | 27000 checks of Lemma 5.1, 3655 families for Lemma 5.2 |
| `test_layered.py` | the identity behind (6.2) and ∫min(\|S\|,\|S\|²) ≥ 1/4 for random ε | small cases |
| `test_prop41.py` | ν\_(M) for W′ = Z², V = 2Z²: coefficients, (4.3) | 9 cases |
| `test_lemma22.py` | Lemma 2.2 for six progressive sequences (Monte Carlo) | 6 cases |

In examples of this size HK′ is larger than |A′|. So L\_H is empty at the threshold of Lemma 5.2, and I tested (A.4) with smaller thresholds as well.

## 6. What else was checked, and what was not

- Beyond my part I read the proofs of the quoted facts: [LS] Lemmas 0.1, 2.1, 2.2, 3.1, Theorem 3.2, Lemmas 4.1, 4.2, 4.3 and Section 5; [NT] Theorem R; [D] Section 2. I found no error in them.
- In Sections 1, 2, 7, 9, 10, 11 and in the sheet text I found no error on one reading. They are the part of auditor 1, and I give no verdict on them.
- I did not check the literature, the history, or the statements about [TF] and about texts outside this collection.
