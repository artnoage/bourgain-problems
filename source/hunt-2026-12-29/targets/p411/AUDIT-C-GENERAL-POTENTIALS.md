*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first form of `NOTE-GENERAL-POTENTIALS-2.md`; the findings R1 to R5 are carried out there. sha256 of the original report: 2bd61c0c9930b7e62bf8fc976a89de3b631d38a6b8c575be876d5150660c6a95.*

# Audit of the new and changed parts of version 2 of the text on general potentials

30 December 2026. Object: the first form of `NOTE-GENERAL-POTENTIALS-2.md`, sha256 2c675699cbb210a26db6aa7856e8e4183fe17627fe3b3bc1d7ab031958b45c59 (checked). Also read: version 1 (`NOTE-GENERAL-POTENTIALS.md`), a supplement to it, [V1] = `RESULT.md`. Notation is that of the object. The verdicts on all statements and proofs were fixed before I opened audits A and B of version 1. R1 was found later, in my own proof-reading; the lead for R2 is from audit A.

## 1. Result

**The part as a whole: VALID WITH MINOR FIXES.** Every theorem, proposition, lemma and corollary of my part is **VALID** as stated, with its proof. I found no gap, so no repair is needed. The fixes concern the text around the mathematics: one sentence of the Summary that says more than the theorems (R1), one missing citation (R2), and three optional points of wording (R3–R5). No statement and no step of a proof in Sections 1–18 has to be changed.

| Item | Verdict |
|---|---|
| Header and Summary | VALID WITH MINOR FIXES (R1, R4) |
| Section 1: class 𝒰_∞(C_int), examples (i)–(iv) | VALID |
| Section 1: localization (a), (b); (DL); (1.1) | VALID |
| Lemma 7.1 with (7.3), and its use in Prop. 7.2, 𝗆(ω), Section 8 | VALID |
| Lemma 9.1 and its corollary | VALID |
| 9.3 (localization, null set, exponent c(ω)) | VALID |
| 9.4 (dynamical localization) | VALID |
| Theorem R | VALID |
| Section 10 and Theorem 1 | VALID |
| Theorem 2 (changed statement) | VALID, relying on the unchanged Sections 11–17 |
| Theorem 3 | VALID |
| Symmetric pairs (2.1) | VALID |
| Proposition 7 (a), 18.6 and its remark | VALID |
| Proposition 7 (b), 18.7 and the example | VALID |
| Proposition 7 (c), 18.8, Lemma 18.9 | VALID |
| Corollary 4 with example | VALID |
| Corollary 5 with examples and remark | VALID |
| Section 19 | VALID WITH MINOR FIXES (citation, R2) |
| Section 20 | VALID (the list of changes is complete) |

## 2. Findings

None of them affects a statement or a proof in Sections 1–18.

**R1. Summary, first paragraph.** *Seriousness: minor; should be corrected, because the Summary is what most readers will quote.* The text says "sup|U| ≤ ε₀(ω), where ε₀(ω) > 0 does not depend on U and θ" and then gives as examples all pair interactions with |u(d)| ≤ Ce^{−|d|^c}. This reads as if one ε₀(ω) works for all C, c. The proof gives an ε₀ that depends on C_int, hence on C and c (through ε_a and ε₁ in Section 7), and also on δ. Theorems 1, 2 and R say this correctly. The sentence is already in version 1. Corrected text:

> ... and sup|U| ≤ ε₀(ω), where ε₀(ω) > 0 does not depend on θ, and depends on U only through the class of U (the exponent C_int in Section 1); it may depend on the distance δ to the excluded energies.

**R2. Section 19.3, literature.** *Seriousness: minor, a matter of fairness.* Earlier rigorous results on interacting particles in other quasi-periodic potentials are not mentioned. Audit A of version 1 lists them, and [V1] names one of the papers as not read. I read the parts cited here. The novelty claim stays correct, because it is about fixed analytic potentials and small interaction. Suggested addition:

> For other classes of quasi-periodic potentials there are earlier results on interacting particles. V. Chulaevsky, arXiv:1402.6869v1 (27 Feb 2014), Theorems 5.1, 5.2, and J. Spectr. Theory 14 (2024), 891–931, Theorem 2.1 and the text after it, proves uniform localization of the eigenfunctions, and from it uniform dynamical localization, for interacting fermions at strong disorder or small hopping, also for Diophantine rotations. The sampling function there is a lacunary series of step functions with independent random coefficients, so it is not continuous. The results hold for every phase and for most values of the coefficients. They do not concern a fixed analytic potential at fixed coupling.

**R3. Corollaries 4 and 5, last statement.** *Seriousness: wording only.* "Theorem 2 gives localization and (DL) at all energies" does not repeat "for a.e. ω" and does not say which ε₀ is meant. Suggested text:

> If (v₁,v₂) is not symmetric, then 𝔼(ω) = ∅ for all ω ∈ DC_♯ outside a finite set mod 1 (Proposition 7 (c)), which is a null set. So for all θ, U, W and for a.e. ω ∈ DC_♯ with sup|U|+‖W‖_{h₀} ≤ ε₀(ω,1), Theorem 2 gives localization and (DL) at all energies.

**R4. Summary, last paragraph.** *Seriousness: wording only; already in version 1.* "The class in Theorem 2 is open" should read "For fixed ω the class in Theorem 2 is open (Proposition 6)".

**R5. Section 1, definition of 𝒰_∞(C_int).** *Seriousness: none.* With U^{(M)} = U the class is that of [BK], Definition 2.1, up to the value of C_int: there the boxes are [0,N−1]², N ≥ 2, and the bound is N^{C_int}. Suggested text: "this is, up to the value of C_int, the class of J. Bourgain and I. Kachkovskiy".

An optional addition to 18.9 is the closed form of K_{jq} in Section 5.2 below.

## 3. The points of special care

### (a) Lemma 7.1

- *Replacing U(n+·) by P_n.* 𝒥 ≤ 1, so minimisers satisfy ‖g‖ ≤ e^{γ_M M+M^b} and have residual ≤ 1. Hence the two values of 𝒥 differ by at most 3e^{−M²+γ_M M+M^b} ≤ ⅛e^{−2γ_M M} for M ≥ C. This C does not depend on n, θ, ω, U, W or on the real number E. The error exp(−M²) is what is needed, since the exponents to beat are linear in M.
- *Polynomials.* The Taylor error is ≤ (2πe/50)^{d+1} ≤ 2^{−d}. The potential changes by ≤ Ce^{−cM²}, and 𝒥 by ≤ e^{−cM²/2}. By (5.4), J_P^{pol} ≥ (3/2)e^{−2γ_M M} is one polynomial inequality, because the denominator is positive for a real potential. Its degree is ≤ 2(2M+1)²·100M² ≤ CM⁴. So 𝒜_P is closed and semialgebraic of the claimed degree.
- *Margins.* 2−⅛ = 15/8; 15/8−¼ > 3/2; 3/2−¼ = 5/4; 5/4−⅛ = 9/8 > 1. So "not fairly good" implies θ+nω ∈ 𝒜_P, and this implies "not good".
- *Segments.* (7.1)_M is assumed for all sites and phases, so it can be used at a site n with P_n = P and at the phase θ−nω. This gives ℓ ≤ √2e^{−M^σ} < c(ω)(2L)^{−1.01} for L ≤ exp(M^σ/4).
- *Count.* Four translates and (Q5) with δ₀ = 0.01 give C(ω)M^{C″}L^{0.78} for each P. The at most (2M+1)^{C_int} patterns enter only in the last sum. It is enough that 0.02/ε_a ≥ C_int+C″+1 and M ≥ C(ω), so ε_a depends only on C_int.
- (Q5) agrees with [BK], Theorem 5.1 and Remark 5.2, including the hypotheses, and these hold here.

### (b) Lemma 9.1

- *Uniformity.* N₀ is fixed by (ω,θ) ∉ F_i for i ≥ N₀ and by conditions on 𝗊, ω, θ, U, W, δ_K, p. It does not depend on E, ψ, y. Complex ψ are allowed, since g in (5.2) is real.
- *Annulus.* (7.2)_{M₄} with L = i is applicable: M₄ ≥ 𝗊, M₄^{1/ε_a} ≤ i ≤ exp(M₄^σ/4). There are more than i^{1−ε₁}/50 > i^{4/5} disjoint annuli in Q_i(0). Four steps of (5.2) from |n| ∈ {N′,N′+1} start at points at distance ≤ 3M₄+4 ≤ 5M₄ from the middle of the annulus. They give e^{−2γ₃M₄} up to powers of i, hence e^{−1.5γ₃M₄}.
- *Box eigenvalue.* The residual is ≤ Ci^{1/2}e^{−1.5γ₃M₄}, and ‖u‖ ≥ e^{−γ₃M₄/4} because N ≤ i. So an eigenvalue of H^{(N′)} lies within ½e^{−γ₃M₄} of E. The truncation costs Ce^{−ci²}. Then E_j^{N′} ∈ 𝓔(ω) by the choice of δ_K.
- *Proposition 8.1 (ii)* applies with N = i. The scale M there is a power of log i, so (5.1) moves the energy from E_j^{N′} to E.
- *Decay.* k = ⌊i^{100}/(4(M+1))⌋ steps from i^{100}/2 ≤ |x| ≤ 2i^{100} stay in the region of M-good sites. The rate is γ₃/8−o(1) per unit of i^{100}, which is more than γ₃/10.
- *All |x| ≥ N^{100}/2.* The argument works for every i ≥ N, because the assumption on ψ(y) at N gives the lower bound for ‖u‖ at every i ≥ N. The intervals [i^{100}/2,2i^{100}] cover [N^{100}/2,∞), since (1+1/i)^{100} ≤ 4 for i ≥ 73.

### (c) 9.4

- *Count.* Lemma 9.1 with p = 0 has one N₀ for all ψ_j. It gives half of the mass in |x| < N^{100}/2, hence #𝖩_N ≤ 2(N^{100}+1)².
- *Tail.* For |m| ≥ N₁^{100}/2 the sum is ≤ exp(−γ₃N^{ε₁}/8) with N ≥ (|m|/2)^{1/100}. As ε₁/100 ≥ 2c, Σ_m exp(|m|^c)·(tail) converges, with a bound independent of n.
- *Small |m|.* The contribution is ≤ (N₁^{100}+1)²exp(N₁^{100c}), and N₁^{100c} ≤ N₀^{100c}+1.1|n|^{100c}. The power of |n| is absorbed by exp(0.9|n|^{100c}). So exp(2|n|^{100c}) is right for every c ∈ (0,ε₁/200].
- *Measurability.* Only the numbers f(E_j) with |f(E_j)| ≤ 1 enter. The supremum over Borel f is taken for each pair (m,n) separately and is bounded by Σ_j|ψ_j(m)ψ_j(n)|.
- *C_\*.* It depends on ω, θ, U, W, K, c. The definition allows this, and the Remark after 9.4 says it. No statement claims more.
- *Exponent.* ε₁ does not increase with i in 4 (ii), and i ≤ i₀(γ,σ₀). So c(ω) can be chosen as a function of C_int, γ, σ₀.
- (1.1) follows as written; the condition on φ fits the square root of exp(2|n|^{100c}).

### (d) Null sets

For given v₁, v₂ the set F_N is defined by U, W, C_int, γ₃, σ₀ only, not by 𝗊 and not by 𝓔(·). After the reductions of Section 4 the exceptional set for given θ, U, W lies in ∪_{i,k}(F^{(i)}(θ)+k), i ≥ 2, k ∈ Z, with γ₃ = σ₀ = 1/i. So it is independent of K in Theorem R and of δ in Theorem 2. The same holds for the statement about a.e. θ, by Fubini. K′ in Section 10 and in the proof of Theorem 2 is a compact subset of the interior of 𝓔(ω). There is no spectrum, and no polynomially bounded solution, for |E| > E_max−½.

### (e) Proposition 7

*Definition of 𝔼(ω).* I re-derived (11.5), (11.6), (16.1) and Lemma 16.1 (a)–(d), including independence of the radii and of 𝓦, and 18.1.

*(a)*
- HΨ = E₀Ψ holds: a neighbour of the line has exactly two neighbours on it, with opposite signs.
- A^{(2)}_{E₀−e}(sz+b) = −𝖣A^{(1)}_e(z)𝖣, and for s = −1 also A^⊤ = 𝖣A𝖣. This gives L₂(E₀−e,y) = L₁(e,sy).
- ν₂ is the reflection of ν₁, and conj w₂(E₀−z̄) = w₁(z)−iπ. Further ℓ̂₂(E₀−z) = ℓ̂₁(z), and a₂(E₀−z)−s·a₁(z) is a real constant.
- With ς̃ = −sς this is (16.1) for E = E₀, μ = s. The conditions on x₀ hold for every x₀ ∈ Σ₁∩𝒪₁. So E₀ ∈ 𝔼(ω) for every ω ∈ 𝔄(v₁)∩DC_♯.

*(b)*
- Equality of the second moments gives λ₂ = ρλ₁ with fixed ρ, so there is one coupling constant.
- 𝒩_i(λs) → x₊−x₋ because ‖h_v−v‖ ≤ 2. This is uniform in s and ω.
- L_i(λE′,y)−log λ → G_i(E′,y) uniformly on a complex neighbourhood of the range, uniformly in ω. So the harmonic functions and their derivatives converge. The residue theorem gives da_i/ds → ½(x₊+x₋)′, sign checked by hand and numerically.
- Hence Re ϑ_ς(λs)−const → x_ς(s)−ς/2, and (18.3) becomes x^{(2)}_ς̃(κ−s) = μx^{(1)}_ς(s)+b. That is v₀^{(2)}(μx+b) = κ−v₀^{(1)}(x), so the pair is symmetric, a contradiction.
- The remark on the ranges follows already from x ∈ J: |{v₀^{(i)} ≤ s}| is strictly increasing on the range, so the end points correspond.
- The example is right: ∫v₀³ = 0, two simple critical points, not symmetric.

*(c), Lemma 18.9*
- 𝖨″(0) and the sign are right. Since at least two steps are ±1 unless all s_i are equal, q ≤ j−2. K_{j,j−2} > 0 for j ≥ 4. Induction gives (18.4), and compact support gives (18.5) at non-critical s.
- Near the maximum ρ₁ρ₂ → 4 < 9, so 𝖭(s) = 2, and sum and product determine {𝖻,𝖻′}. Analyticity selects one branch, and |x̃′| = |x′| gives x̃ = τx+c.
- 𝖥 is the zero set in [0,1) of the first 𝖣_j ≢ 0. It is finite and depends only on v₁, v₂.
- The maximum is unique in both corollaries. In Corollary 4 this uses h₁ > 1.

### (f) Corollaries 4 and 5

- The finite set 𝖥+Z of (c) is a null set, so it causes no problem in statements for a.e. ω.
- For ω outside it, 𝔼(ω) = ∅ and 𝓘 = R for every δ, so δ = 1 is enough.
- v_i = λ_iv₀ with λ₁ ≠ λ₂: the second moments differ. v₁ = v₂ = 2λ(cos2πx+εcos4πx): ∫v̂³ = 6λ³ε ≠ 0. In both cases 𝔼(ω) = ∅ for every ω ∈ DC_♯ by Theorem 3(b), without Proposition 7.
- The constants in 18.3 and 18.4 are consistent, also with the new condition h₁ > 1.

### (g) Literature

See Section 7.

### General points

The order of constants is C_int → ε_a → σ → ε₁ → M₂(ω) → 𝗆(ω) → ε₀(ω). Then N₀ depends on ω, θ, U, W, K, p, and C_\* comes last. There is no circular choice. I found no hidden genericity or smallness assumption.

## 4. Comparison of version 1 and version 2

The diff has 48 hunks. Each belongs to an item of Section 20 or is a harmless consequence of one. No unlisted change has mathematical content.

- *Old class of interactions.* The number of patterns is used only in Lemma 7.1. Elsewhere U enters through sup|U| (Lemma 5.2, small scales in Prop. 7.2), through invariance of the class under translations, and through (7.1), (7.2) (Sections 8 and 9).
- *Old definition of localization.* It is used in 9.3, Section 10, the proof of Theorem 2, and 18.6. The corollary to Lemma 9.1 covers every power p. The closed sets 𝓘 are handled by K′ ⊂ int 𝓔(ω).
- *References.* All internal references exist, and the renumbering (7.3) → (7.4) is consistent. The header is right about the three remarks of the supplement that are not repeated.
- *Unchanged parts of Part II.* I re-derived 11.1–11.4, Lemmas 12.1, 13.1, 13.2 and 16.1, (16.3), (16.4), Prop. 17.1, 18.1, 18.3 and 18.4. The rest was read once, as required. No doubt arose.

## 5. Own second derivations

### 5.1 (DL)

I consider Lemma 9.1 with 9.4 the most critical step, so here is a proof with labels that do not depend on n.

For each j let N_j be the smallest N ≥ N₀ for which |ψ_j(y)| > exp(−γ₃N^{ε₁}/4) for some |y| ≤ N/2. It exists because ψ_j ≠ 0.

1. By Lemma 9.1, |ψ_j(x)| ≤ e^{−γ₃|x|/20} for |x| ≥ N_j^{100}/2.
2. So, for N₀ large, half of the mass of ψ_j lies in |x| < N_j^{100}/2, and #{j : N_j ≤ N} ≤ 2(N^{100}+1)².
3. By minimality, if N_j > N₀ and |n| ≤ (N_j−1)/2, then |ψ_j(n)| ≤ exp(−γ₃(N_j−1)^{ε₁}/4).

For |m| ≥ N^{100}/2 and N ≥ max(N₀,2|n|) split Σ_j|ψ_j(m)ψ_j(n)| into N_j ≤ N and N_j = i+1, i ≥ N. The first part is ≤ 2(N^{100}+1)²e^{−γ₃|m|/20} by 1 and 2. The second is ≤ Σ_{i≥N}2((i+1)^{100}+1)²exp(−γ₃i^{ε₁}/4) by 2 and 3. This is the bound in 9.4.

### 5.2 The second derivative of the moments

Let h = 2cos p+u(x) with [x,p] = iω. The Weyl expansion of tr f(h) to order ω² and integration by parts give

  d²/dω² ∫f dν at ω = 0 is −(1/12)∫₀¹(1/2π)∫₀^{2π}f⁗(2cos p+u(x))(2sin p)²u′(x)² dp dx.

With f(E) = E^j this is 𝖬_j″(u;0) = −ΣK_{jq}∫u′²u^{q−2}, where for 2 ≤ q ≤ j−2, q ≡ j mod 2,

  K_{jq} = (1/6)·j(j−1)(j−2)(j−3)·binom(j−4,q−2)·Cat((j−2−q)/2), Cat(k) = binom(2k,k)/(k+1),

and K_{jq} = 0 for the other q. In particular K_{j,j−2} = j(j−1)(j−2)(j−3)/6 > 0 for j ≥ 4. The formula agrees exactly with the count of paths for 2 ≤ j ≤ 18. This confirms (18.4) independently of the path argument.

### 5.3 Consistency of Proposition 7 (a) with Theorem 2

Suppose E₀ ∉ 𝔼(ω) for a set of ω ∈ 𝔄(v₁)∩DC_♯ of positive outer measure. As 𝔼(ω) is finite, dist(E₀,𝔼(ω)) ≥ 1/k on a subset of positive outer measure for some k. Theorem 2 with δ = 1/k, U = W = 0, θ₂ = sθ₁+b then says that Ψ decays, which is false. So E₀ ∈ 𝔼(ω) for a.e. ω, in agreement with 18.6.

## 6. Attempts to break the statements

None gave a contradiction.

- *Mirror phases.* Let θ = (0,0), v_i even, U = u(|n₁−n₂|), W = 0 and K = R. If the eigenvalues are simple, the eigenfunctions are even or odd, the correlator between n and −n is 1, and the sum in (DL) is ≥ exp(|n|^c). So growth in |n| on the right side of (DL) cannot be avoided, and exp(2|n|^{100c}) is consistent with it.
- *Exchange symmetry* (v₁ = v₂, θ₁ = θ₂, U symmetric): multiplicities do no harm in 9.4.
- *Moving the resonance.* U = u(n₁−sn₂) moves the bad energy to E₀+u(0). If U ∈ 𝒰_∞(C_int) and sup|U| ≤ ε₀(ω,δ), then (7.1)_M and (5.2) exclude the solution Ψ at every energy of 𝓔(ω). So dist(E₀+u(0),𝔼(ω)) < δ/2 automatically, and the resonance stays in the excluded neighbourhood.
- *Equal distribution functions.* v₁ = cos2πx and v₂ = −ṽ, where ṽ has the same distribution function as v₁ but another midpoint function. All conditions on ∫v^q hold, and the pair is not symmetric. Numerically 𝖣₄ ≢ 0, and 𝖣₄″(0) = 3.949 as predicted.
- *Lines n₂ = sn₁+k, limit-periodic U, s = −1 with U = u(n₁−n₂)*: consistent.

*Numerical tests (no proofs).*

| Test | Result |
|---|---|
| 𝖬_j and 𝖬_j″(0) from paths, rational arithmetic, j ≤ 8 | exact agreement |
| Section 5.2 with f(E) = e^{itE}, five values of t | relative error ≤ 3·10⁻⁸ |
| Prop. 7 (a), v₁ not even, s = ±1: L₂(E₀−e,y) = L₁(e,sy) | error 10⁻¹³ |
| Same example: density of states / (16.1) | 10⁻¹¹ / constant up to 10⁻⁵ to 8·10⁻⁴ (discretization) |
| Limits in 18.7 at λ = 2500: 𝒩 / a′ | 10⁻⁴ / 10⁻⁷, sign of a confirmed |
| Example in 18.7 | 𝖣₃ ≡ 0, 𝖣₅ ≢ 0 |
| Remark after Corollary 5, λ = 10 | acceleration 2 near the top of the spectrum |

## 7. Literature

*Statements in the object.* I compared the statements in the remark after (11.6), after Lemma 15.2, in 18.3, 19.1, 19.2 (b) and 19.3 with the papers in the versions named there:

- arXiv:2407.08866v3 and v1, 2612.44182v1, 2612.25132v1, Hexagon:2612.02384v1
- arXiv:2308.09321v1, 2212.05988v2, 2304.02486v1, 0905.3902v1, 1811.09692v2

They are correct. In particular ∫φ = a+const holds with the right sign. The order of quantifiers in the Example Theorem of Avila and the misprint in [BK], Remark 2.4 (5) are described correctly.

*Search up to 30 December 2026* (arXiv, citations of [BK], Hexagon, web):

- For two interacting particles in an analytic quasi-periodic potential I found only [BK] with rigorous localization results. [BK] also announce a paper with S. Jitomirskaya on v = 2cos and strong Hubbard interaction. It includes some absolutely continuous spectrum for special phase differences, which does not conflict with small U.
- For discontinuous sampling functions there are the papers of V. Chulaevsky named in R2; I read the theorems cited there. His J. Spectr. Theory 16 (2026), 1109–1142 (abstract and Section 1 read) treats an inverse problem at small kinetic energy.
- M. Gaume, arXiv:0904.4829v2, has Wegner bounds for a rough quasi-periodic two-particle model, not localization.
- Physics papers on two interacting particles in the Aubry–André model (abstracts read, for example arXiv:1509.02788 and 2611.13553v1) are numerical or heuristic and concern fixed interactions, not the limit of small U. There is no conflict.

*The novelty claim in 19.3 is fair.* I recommend adding R2.

## 8. Audits A and B of version 1

I read them after the verdicts on statements and proofs were fixed. Their findings and corrected texts are carried out in version 2; only the papers of V. Chulaevsky in the literature list of audit A were not taken over (R2). Proposition 7 (a), (b) come from audit A, and (c) from audit B, as the object says. I have no disagreement with them where our parts overlap.

## 9. What I did not check

- Proofs inside the quoted papers, except that of [BK], Theorem 5.1, which I read and could follow.
- A second complete audit of the unchanged Sections 11–17. What is not in the list at the end of Section 4 was only read once.
- The proof of [V1], Prop. 5.1, beyond the comparison that Section 10 needs.
- The size of explicit constants.

The programs are in `checks/audit-c-general`.
