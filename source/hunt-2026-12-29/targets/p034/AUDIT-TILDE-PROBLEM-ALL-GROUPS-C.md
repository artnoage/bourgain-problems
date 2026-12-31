*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` (the note) and of `NOTE-TILDE-PROBLEM-LIMIT-OF-METHOD.md` (the supplement): Sections 6 to 9 of the note. Its verdict on this part is VALID: no error and no gap. The findings in Part 9 are optional and are carried out in the published version: 1 as Remark 5 in Section 7, 2 to 5 and 7 as proposed, 6 as a pointer. Part 4 contains a second derivation of Section 7 of the note, which does not use Theorem 2, and Part 6 a second, complete proof of Proposition 9. The name of the author of the thesis in Part 12 is corrected here. sha256 of the original report: 235cd8a7eae079e081253baccebf04a039fc1eaa225ea11b63f1283c8de76dae.*

# Audit C of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`: Sections 6 to 9

Object: the audited version of the note (72334 bytes, sha256 34b2d7b7…9a39), with the supplement on the limit of the method (50fac73b…984d) and a proposal for the text on the problem sheet. All hashes and sizes were checked.

My part is Sections 6, 7, 8, 9, line by line. Sections 2 to 5 were taken as given. I read them once and re-derived their steps without finding an error, but the verdicts below do not cover them. I did not look at reports of other agents. "Section" always means a section of the note, "Part" a part of this report.

## Part 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 2 (Section 6) | VALID |
| Corollary 3 (a), (b), (c) | VALID |
| Theorem 1 (Section 7: Step 1 with (7.2), Step 2, Step 3) | VALID |
| Remarks 1 to 4 after Theorem 1 | VALID |
| Lemma 10 | VALID |
| Proposition 9 (Pisier) | VALID |
| Theorem R (Rider) | VALID |
| **Sections 6 to 9 as a whole** | **VALID** |

I found no error and no gap. The findings in Part 9 are optional improvements.

Two independent checks support this:

- Step 2 of Section 7 has a second derivation which does not use Theorem 2 (Part 4).
- Proposition 9 has a second complete proof which uses neither Lemma 10 nor Theorem R (Part 6).

So Theorem 1 needs only Lemma 1, Lemma 7, Proposition 8, inequality (7.2) and either proof of Proposition 9.

## Part 2. Section 6: Theorem 2 and Corollary 3

**Theorem 2.**

- Lemma 1 with R = Γ: Ψ is nonempty, so (Γ+Ψ)∖{0} = Γ∖{0}, and Ψ plays no role. F = A₁ ⊂ A ⊂ Λ∖Φ is admissible.
- ν = σ∗κ is a probability measure. On S\_δ we have |σ̂| ≤ δ. Off S\_δ ∪ {0} we have |κ̂| ≤ δ. So (5.1) holds with S = S\_δ.
- Hypotheses of Proposition 8: 0 ∉ A₁, 0 ∉ S\_δ, and |κ̂(−γ)| = κ̂(γ) ≥ ½ on A₁, because κ̂ is even. S\_δ = ∅ is allowed.
- |S\_δ| ≤ δ⁻²/|U| ≤ δ⁻²e^{Cm}. By Lemma 7 (d) with ψ = 0 and evenness, q(S\_δ) ≤ 8δ⁻²(1+Cm). A suitable k ≤ C′\_δ m exists because m ≥ 1.
- |A| ≤ (16/15)·2k·log(e(1+4|S\_δ|)) ≤ C″\_δ m². This is correct.
- General A: |A| ≤ |Φ| + C″\_δ q(A∖Φ)² ≤ (|Φ|+C″\_δ) q(A)², since q is monotone and q(A) ≥ 1 for 0 ∉ A ≠ ∅.

**Corollary 3.**

- (a) The 2^{|B|} subset sums are distinct, also when Γ has elements of order 2. So q ≤ log₂|W|.
- (b) Sums with |Q| = s ≥ 1 lie in {sa+jd : s ≤ j ≤ sL}, so 2^m ≤ 1+m²L. This does not use the order of d.
- Translations: q is not translation invariant (q{−1,0,1,2} = 2, and 3 after translation by 100). The proof does not need invariance, because P is arbitrary and the sums are counted for B ⊂ P itself.
- The element 0 is removed first and adds at most 1 in (a), (b). In (c) it replaces |A| by |A|−1.
- (c) Proposition 9 is applied with D = 1 to a quasi-independent set. This is legitimate and not circular (Part 3). Σ|c\_b| ≤ max|φ\_i(c)| ≤ 2C₁Σ|c\_b| is correct, so each coefficient of φ\_i is at most 2C₁ in modulus. Hoeffding gives 4exp(−(m²/2)/(2m·4C₁²)) = 4exp(−m/(16C₁²)). The conclusion follows.
- The definition of d(A) is the one in Bourgain's preprint (Definition 1 there), after scaling Θ.

## Part 3. Section 7: Theorem 1

**Step 1.**

- M ≥ 8δ⁻²(C+1) gives 8δ⁻²log(2/|U|) ≤ 8δ⁻²(1+Cm) ≤ Mm.
- S = ((−Λ∪{0})+Ψ) ∩ S\_δ is finite and does not contain 0. A character of ((−Λ∪{0})+Ψ)∖{0} is either in S\_δ, hence in S, or |κ̂| ≤ δ there. So (5.1) follows from Lemma 1 with R = −Λ∪{0}.
- q(S) ≤ q(S\_δ) ≤ Mm.
- Λ′\_ψ is finite, since ψ−λ ∈ S\_δ∪{0} (λ = ψ is possible and harmless). Lemma 7 (d) is stated for κ̂(ψ−b), which is the sign needed here. So q(Λ′\_ψ) ≤ Mm and |Λ′\_ψ| ≤ f(Mm). Here it matters that f is defined with the whole Λ′ and not with A.
- Every χ ∈ S is ψ−λ with λ ∈ Λ∪{0}. If λ ∈ Λ′ then λ ∈ Λ′\_ψ; otherwise λ ∈ Φ∪{0}. So |S| ≤ |Ψ|(f(Mm)+|Φ|+1) is correct.
- An integer k with max(m, C\_δ(1+Mm)) ≤ k ≤ C′m exists. Using k ≤ C′m in front of the logarithm and k ≥ m inside it is correct. This gives (7.2) with D₃ = D₃(δ,|Φ|,|Ψ|).

**Step 2.** f is finite by (7.1). If (7.3) failed for all i, then f(m\_i) ≥ M^{3i}f(m₀), against f(m\_i) ≤ D₂M^{2i}m₀². At a scale with (7.3), z = f(m)/m > D and z ≤ D₃log(2+M³z), a contradiction. D depends only on D₃ and M. D₂ enters only in the contradiction and not in D.

**Step 3.** Adding a point γ₀ changes the Sidon constant from C″ to at most 1+2C″. This also covers 0 ∈ Λ.

**Order of the constants.** Λ → (δ,Φ,Ψ) by Lemma 1 with the absolute number `c_*` → C\_δ, M → C′ → D₃ → D → Sidon constant. No constant is used before it is chosen.

**No circularity.** Theorem 2 uses only (S) and Sections 2 to 5. Proposition 9 and Theorem R use nothing from Sections 2 to 7.

**Remarks 1 to 4.** All correct.

- Remark 3: the positive part of Re μ is hμ with h bounded, and the measures with μ̂ ∈ c₀(Γ) are stable under multiplication by h ∈ L¹(|μ|). So the restriction to positive measures is equivalent to (S), as claimed.
- Remark 4: D depends only on δ, since Φ = ∅ and |Ψ| = 1.

## Part 4. Second derivation of Section 7, in my own words

*Idea.* The volume argument bounds |A| by a multiple of q·log(2+|S|/q), where S is the set of characters on which the test measures must be small. Under (T) only characters from finitely many translates of −Λ∪{0} are needed, and only those in the large spectrum of κ. These come from Λ itself, at a scale which is larger by the constant factor M. So |S| is bounded by the growth function f of Λ, and it enters only through a logarithm. A quantity which is bounded by the logarithm of itself at a comparable scale is bounded.

*A model case without the kernel.* Let Λ = E be finite, Φ = ∅, Ψ = {0}, as in Remark 4. Apply Proposition 8 with κ = the unit mass at 0, A₁ = E and S = −E. Then |E| ≤ 2k·log(e(1+4|E|/k)) with k ≈ C\_δ(1+q(E)). So |E|/k is at most an absolute constant, and |E| ≤ C(δ)q(E). The kernel of Lemma 7 is needed only to pass from E to its subsets A. This passage costs the change of scale from m to Mm.

*Proof from (7.2), without Theorem 2 and without contradiction.*

1. **Trivial bound: f(m) ≤ 3^m.** Let A ⊂ Λ′ be finite and B ⊂ A quasi-independent with q(A) elements. For γ ∈ A∖B the set B∪{γ} is not quasi-independent, so γ = Σn\_b b with n ∈ {−1,0,1}^B. Hence |A| ≤ 3^{q(A)}.
2. Put F(m) = f(m)/m and ℓ(y) = D₃log(2+My). Then (7.2) says F(m) ≤ ℓ(F(Mm)), and ℓ is increasing.
3. Choose Y ≥ 1 with ℓ(y) ≤ y/(2M) for all y ≥ Y. Then ℓ(y) ≤ max(Y, y/(2M)) for all y ≥ 0. By induction F(m) ≤ max(Y, (2M)^{−j}F(M^j m)) for all j ≥ 1.
4. By (7.2) and 1., F(M^j m) ≤ D₃log(2+3^{M^{j+1}m}) ≤ D₃·log3·(M^{j+1}m+1). So (2M)^{−j}F(M^j m) → 0 as j → ∞.
5. Hence f(m) ≤ Ym for all m, with Y depending only on D₃ and M. ∎

In other words, iterating (7.2) improves 3^m to m², then to m·log m, to m·log log m, and in the limit to m.

## Part 5. Section 8: Lemma 10 and Proposition 9

**Lemma 10.**

- F is Lipschitz in ω, so it is measurable. EW = 1.
- E[Re p·∏(1+Re(ω\_g g(x)))] = ½Σc\_g ≥ N/4.
- EW² ≤ 1/|V|: the factors 1+½Re g(x−y) are ≥ ½ > 0, so the integral over V×V may be enlarged to G×V. The integral over G is 1 by quasi-independence. The control B = {1,2,3,6} ⊂ Z₈, which is not quasi-independent, gives 1.203 > 1, so the hypothesis is really used.
- McDiarmid with ranges 2c\_g ≤ 2 gives e^{−s²/(2N)}. The tail is at most 32e^{−N/1024}·e^{N/1024} = 32, and N/4−N/16−32 ≥ N/8 exactly for N ≥ 512.

**Proposition 9.**

- (8.2) and (8.3) are correct. The levels are found in finitely many steps, and 2^{−l₀} ≤ 2𝓔 holds because the sup norm dominates each coefficient. C₅ = 2048+10(1+r).
- r is fixed by Σr^{−t}(7+t) = 7/(r−1)+r/(r−1)² ≤ 1/512, which does not involve C₅. For r = 5000 the sum is 0.0016004 < 0.0019531.
- V\_j: 2π/700 < 1/100 and log(700·2^t) ≤ 7+t. So |V\_j| ≥ e^{−n\_j/512}, and Lemma 10 applies with N = n\_j ≥ 512.
- Chain: V′\_j does not depend on ω. x\_{j−1} is a function of ω^{(1)},…,ω^{(j−1)} with finitely many values, so it is independent of ω^{(j)}. The rotation (ω\_g g(z)) preserves the distribution. The later steps move p\_j by at most b\_j n\_j/100, because v\_t ∈ V\_t. The total is 1/8−2/100 = 0.105 ≥ 1/10.
- Averaging inside the norm over the remaining ω\_g is correct. Theorem R with ϱ = 1/(C₅D) gives the constant 4(C₅D)⁴.
- Torsion, elements of order 2 and nonmetrizable G cause no difficulty.
- Quoted: McDiarmid's inequality, the Cauchy–Schwarz inequality, Theorem R. No theorem on Gaussian processes or random Fourier series is quoted, so no hypothesis of such a theorem can be missing.

## Part 6. Second proof of Proposition 9 (also for Γ = Z)

This is the route (3) ⇒ (4) ⇒ (1) of Bourgain (1985), written out by me. It works for every discrete abelian Γ. For Γ = Z it is elementary (counting integer points, a random choice, Riesz products). It gives a Sidon constant ≤ C·D².

**Step A.** *Let Q₁,…,Q\_s be pairwise disjoint quasi-independent sets, n\_j = |Q\_j|, n₁ ≥ 300, n\_{j+1} ≥ R·n\_j with R = 1000. There are Q′\_j ⊂ Q\_j with |Q′\_j| ≥ n\_j/10 and quasi-independent union.*

Fix j and put n = n\_j. A *j-relation* consists of 0 ≠ ε ∈ {−1,0,1}^{Q\_j} and z^k ∈ Z^{Q\_k} (k ≠ j) with |z^k|₁ ≤ (n\_j/n\_k)|ε| and Σε\_g g + Σ\_kΣz^k\_g g = 0.

1. If for every j no j-relation has its ε supported in Q′\_j, then ∪Q′\_j is quasi-independent. For a nontrivial relation (ε^1,…,ε^s) take j with n\_j|ε^j| maximal. Then |ε^k| ≤ (n\_j/n\_k)|ε^j|, so this is a j-relation.
2. The sum of two j-relations with disjoint supports of ε is a j-relation.
3. The number of families (z^k) with |z^k|₁ ≤ n²/n\_k for all k is at most e^{2nσ}, σ = Σ\_{t≥1}R^{−t}log(4eR^{2t}). Indeed #{z ∈ Z^N : |z|₁ ≤ d} ≤ (4eb/a)^a with a = min(N,d) ≥ 1, b = max(N,d), and x·log(4e/x²) is increasing on (0,1]. For R = 1000, 2σ = 0.0325 < (log 2)/20.
4. For fixed χ and u, #{ε : |ε| = u, Σε\_g g = χ} ≤ 2^u, because ∏\_{Q\_j}(1+Re g) ≥ 0 has integral 1 and its coefficient at χ is Σ2^{−|ε|}, summed over all ε with Σε\_g g = χ.
5. Choose J ⊂ Q\_j at random, each element with probability ¼. The expected number of j-relations in J with |ε| ≥ n/10 is at most e^{2nσ}Σ\_{u≥n/10}2^u4^{−u} ≤ 2·2^{−n/20} < ¼. By Chebyshev |J| ≥ n/5 with probability ≥ 1−75/n ≥ ¾. Fix a J with both properties.
6. Remove from J the support of a j-relation with maximal |ε| (< n/10). By 2. no j-relation is left, and at least n/10 elements remain. ∎

**Step B.** Let c ∈ ℂ^A with all c\_g ≠ 0. Use the levels of the note for |c\_g|, with 300 and 1000 in place of 512 and r. As in (8.2) and (8.3), Σ\_A|c\_g| ≤ D(600·2^{−l₀}+1001·Σb\_j n\_j). The union Q from Step A for Q\_j = B\_{l\_j} has Σ\_Q|c\_g| ≥ (1/20)Σb\_j n\_j, and the single element with the largest |c\_g| has |c\_g| > ½·2^{−l₀}. So one of these two quasi-independent sets satisfies Σ\_Q|c\_g| ≥ κΣ\_A|c\_g| with κ = 1/(21220·D).

**Step C.** For b ∈ 𝕋^Q let R\_b = ∏\_{g∈Q}(1+θRe(b\_g g)) and K\_b = ½(R\_b+iR\_{ib}), so ‖K\_b‖₁ ≤ 1. For γ ∈ A, ∫γK\_b collects the terms with Σε\_g g = −γ. Since γ ≠ 0, ε = 0 does not occur. ε = −e\_γ gives ½θ·conj(b\_γ). ε = +e\_g with g = −γ gives 0. The terms with |ε| ≥ 2 give at most θ² in total, by item 4 of Step A. Choose b with conj(b\_g)c\_g = |c\_g| on Q, and θ = κ/4. Then ‖Σ\_A c\_g g‖ ≥ (½θκ−θ²)Σ\_A|c\_g| = (κ²/16)Σ\_A|c\_g|. ∎

For a quasi-independent set κ = 1, so its Sidon constant is at most 16.

*Third check of (8.4), with quoted theorems.* For quasi-independent B with n elements the set {ρ\_B(x,0) ≤ 1} has measure ≤ e^{−n/8}. So the entropy integral of the metric (Σ|c\_g|²|g(x)−g(y)|²)^{1/2} is at least a constant times Σb\_j n\_j. The theorems of Fernique and of Marcus and Pisier then give (8.4) up to the constant. Pisier's original argument also rests on the metric entropy condition of Dudley and Fernique.

## Part 7. Section 9: Theorem R

- L₀: |ϱΣc\_g| ≤ ϱΣ|c\_g| ≤ |||Σc\_g F\_g||| after ω → ω̄. So the functional is well defined, and it extends by Hahn–Banach.
- Averaging over τ\_t needs uniform continuity on the compact group Ω×G, and no metrizability. |||·||| is invariant and F\_g∘τ\_t = F\_g.
- (9.2): τ\_t multiplies ω̄^m χ by (χ−Σm\_g g)(t), so φ\_χ(m) = 0 unless χ = Σm\_g g. The ℓ² bound is correct.
- K\_b: k\_b(e\_g) = θb\_g (1−i·i = 2) and k\_b(−e\_g) = 0 (1−i·i^{−1} = 0). |k\_b(m)| ≤ θ^{|m|} ≤ θ² for |m| ≥ 2.
- λ\_b: the inner integral is L(F) with |||F||| ≤ ‖h‖\_∞‖K\_b‖₁, so |λ\_b(h)| ≤ ‖h‖\_∞.
- g ≠ 0 excludes m = 0. This is where 0 ∉ A is used. The cases −g ∈ A and 2g = 0 are covered by k\_b(−e) = 0.
- θ = ϱ²/2 ≤ ½ gives ϱ⁴/2−ϱ⁴/4 = ϱ⁴/4. Correct.

The proof is complete and holds for every discrete abelian Γ.

## Part 8. Comparison with the literature, and tests

**Pisier's theorem.** The same statement, for 0 ∉ Λ and any discrete abelian Γ, is in Bourgain 1985 (Section 2, (1) ⇔ (3)) and in Pisier, arXiv:1607.01053v3 (Theorems 6.5 and 9.4 together; the proof of one implication of Theorem 6.5 is omitted there). Pisier's own proof, given in full in Yang's thesis (Section 2.3), uses theorems of Dudley and Fernique, interpolation and Rider's theorem. The note replaces the first three by Lemma 10 and the chain of points. The description of [B2] in Sections 8 and 11 of the note is accurate.

**Rider's theorem.** Pisier, arXiv:1607.01053v3, Theorem 9.3 (random signs). Yang, Theorem 2.2.19, has exactly the hypothesis (9.1), with ω uniform on 𝕋^Γ, and the bound K·C³. Bourgain's preprint, Corollary 6, has the fourth power, as in the note. The bibliographic data (Duke 42 (1975), 759–764) are confirmed by Crossref.

**Where does (T) fail concretely?**

- *Finite unions of k quasi-independent sets.* q(A) ≥ |A|/k, so Proposition 9 with D = k gives the Sidon property, and (T) holds. This agrees with Drury's theorem.
- *Long progressions.* Let Λ have (S), and let P = {a+jd : 1 ≤ j ≤ L} ⊂ Λ∖Φ with d of infinite order. Here is a direct proof that L is bounded; it uses Lemma 1 but nothing from Sections 3 to 7.
  - H\_s = {ia+jd : 0 ≤ i < s, 0 ≤ j < sL} has at most s²L elements, so |H\_{s+1}| ≤ 1.5|H\_s| for some s ≤ 14. The kernel κ = |H\_s|⁻¹|Σ\_{H\_s}χ|² has κ̂ ≥ ½ on P, and its spectrum has at most 784L elements.
  - Let σ be the mean of unit masses at N ≈ C·δ⁻²·log(2L) random points y\_i. With large probability |σ̂| ≤ δ on this spectrum without 0, so ν = σ∗κ has |ν̂| ≤ δ off 0.
  - Let z\_i = d(y\_i). Let J ≥ 0 be the square of a Fejér kernel on 𝕋, of degree < L/2, with J(1) = 1. Put p(x) = a(x)Σ\_i u\_i d(x)^r J(d(x)z̄\_i) with r ≈ L/2 and unimodular u\_i such that the i-th term is 1 at y\_i. Then p ∈ C\_P. If L ≥ C·N², then with positive probability ‖p‖ ≤ 2 and |∫p dν| ≥ ¼.
  - This contradicts Lemma 1 for `c_*` ≈ 0.032. So L ≤ C·N², which gives L ≤ L₀(δ). Hence a set with arbitrarily long progressions of this kind has neither (S) nor (T).
- *Sumsets.* Let Λ = {e\_i+f\_j} in ⊕Z₂. Take disjoint N\_n×N\_n blocks with Hadamard matrices h and N\_n → ∞. By Grothendieck's inequality there are probability measures ν\_n with ∫x\_i y\_j dν\_n = h\_ij/(K\_G√N\_n) and ∫x\_i = ∫y\_j = 0. Then μ = ⊗ν\_n has μ̂ → 0 on Λ. The polynomials p\_n = N\_n^{−3/2}Σh\_ij(e\_i+f\_j) have ‖p\_n‖ ≤ 1, disjoint spectra and ∫p\_n dμ = 1/K\_G. For μ̂ = f̂ on Λ with f ∈ L¹ these integrals would tend to 0. So (T) fails. Theorem 2 alone does not see this (|A| = N², q(A) = 2N−1). For (S) it is Proposition 14 in Bourgain's preprint.
- *Known facts.* Blei 1974 (sets of class 𝒫; sets in the coset ring) and Bourgain's Propositions 14 to 16 agree with Theorems 1 and 2. I found no published example of a non-Sidon set with (T) or (S). The search was short and limited to open sources.

**Numerical tests.** Apart from t1 these are floating point computations. They illustrate and do not prove. The programs are in the folder `checks/tilde-problem-all-groups-c/`.

| Test | Result |
|---|---|
| t1 | \|A\| ≤ 3^{q(A)} for 420 sets, and the counts in Corollary 3 (a), (b), exact: all pass |
| t2 | Lemma 7 and the counting of S in Step 1 of Section 7, with Ψ ≠ {0}: 30 cases on 5 groups, all pass |
| t3 | identities of Lemma 10, coefficients of K\_b, Theorem R on small groups: all pass |
| t4 | progressions, L = 2¹⁵ to 2²²: max\|ν̂\| off 0 falls from 0.49 to 0.16, while \|∫p dν\|/‖p‖ stays ≥ 0.858 |
| t5 | inequality (5.6) on Z\_m with \|A₁\| = 1, 2: largest ratio 0.986; translates of K₀ give 1; with 0 ∈ S it fails (1.46 and 2.14) |
| t6 | constants of Sections 6 to 9 and of Part 6, 40 digits: all pass |
| t7 | Remark 4 for \|E\| = tn in F₂ⁿ, n = 8, 10 (linear programming): smallest δ found for which the hypothesis fails is 0.032 for independent sets and 0.005 for t = 25 |

## Part 9. Findings (all optional; none affects correctness)

1. **Section 7, (7.1). Simplification: Theorem 1 does not need Theorem 2.** Step 1 does not use (7.1), so (7.1) can be moved behind it and derived from (7.2). Suggested text: "Let A ⊂ Λ′ be finite and nonempty, and let B ⊂ A be quasi-independent with q(A) elements. Every γ ∈ A has the form Σn\_b b with n ∈ {−1,0,1}^B; so |A| ≤ 3^{q(A)}, and f(m) ≤ 3^m. Hence (7.2) gives f(m) ≤ D₃m·log(2+3^{Mm}) ≤ D₃m·(Mm+1)·log 3 ≤ D₂m² with D₂ = 2D₃M·log 3." Step 2 can then stay as it is. Items 2 to 5 of Part 4 are an alternative to Step 2.
2. **Section 7, Remark 2. Wording, if (7.1) stays as it is.** "to exclude that f takes the value ∞" suggests that finiteness of f needs Theorem 2, but f(m) ≤ 3^m is trivial. Suggested text: "Theorem 2 is used only in (7.1), to exclude that f(m\_i) grows like M^{3i}; that f is finite is clear, since f(m) ≤ 3^m."
3. **Section 1, paragraph after Theorem 2.** Proposition 9 gives the Sidon property of Λ∖{0}. For 0 ∈ Λ add: "(the element 0 can be added by the argument at the end of Section 7)".
4. **Section 7, Remark 4.** Write "finite and nonempty" for E.
5. **Section 8, proof of Lemma 10.** Add: "F is a Lipschitz function of ω".
6. **Section 6, Corollary 3 (c).** One can take C₁ = 16 directly from Riesz products (Part 6, Step C, with κ = 1), without Proposition 9.
7. **Section 11.** An open source for Pisier's original proof, and for Rider's theorem in the form of Theorem R, is Yang's thesis (Section 2.3 and Theorem 2.2.19).

## Part 10. If the claim were wrong, where would the error be?

- *In the use of (T) with finitely many translates (Lemma 1, R = −Λ∪{0}).* Section 7 uses it with exactly the right sign and set.
- *In the counting of S.* This is the new idea of Section 7. It needs Lemma 7 (d) for ψ ≠ 0 and f for the whole Λ′. Both are in place, and test t2 agrees with the count.
- *In a loss of a logarithm.* If Corollary 6 had an extra factor log m in the exponent, (7.2) would not give a linear bound, and Proposition 9 could not be applied. So the theorem rests on the entropy estimate of Section 3. This is not my part. I re-derived it once and found no error.
- *In (5.6).* It needs 0 ∉ S, which holds in both applications.
- *In Pisier's theorem.* Two separate complete proofs exclude this.

## Part 11. Limits of this audit

- The verdicts assume Sections 2 to 5.
- Not read, because not openly available to me: Pisier 1981, Rider 1975, the books of Marcus and Pisier and of Graham and Hare, and Chapter 12 of Graham and McGehee.
- I checked the supplement and the proposed text for the problem sheet as well. The steps of the supplement are correct, and that text claims no more than Theorems 1 and 2 and Corollary 3 (b).

## Part 12. Sources read

- J. Bourgain, *Sidon sets and Riesz products*, Ann. Inst. Fourier 35 (1985), no. 1, 137–148: Sections 1 to 3.
- G. Pisier, arXiv:1607.01053v3 (14 December 2016): Theorems 6.5, 9.3, 9.4 with the surrounding text.
- J. Bourgain, preprint IHES/M/85/11 (February 1985), as text in a search index, with garbled formulas: Section 1, Section 2 up to Proposition 7, Section 6.
- X. Yang, *Sidon and Kronecker-like sets in compact abelian groups*, thesis, University of Waterloo, 2019, hdl.handle.net/10012/14746, as text in a search index: Proposition 1.3.7, Theorem 1.3.10, Theorem 2.2.19, Section 2.3.
- R. C. Blei, Trans. Amer. Math. Soc. 193 (1974), 55–65, as text in a search index: abstract and excerpts of the introduction.
- C. C. Graham and O. C. McGehee, *Essays in commutative harmonic analysis*, Chapter 13, as text in a search index: the paragraph on the tilde problem. The quotation in Section 10 of the note agrees with it.
