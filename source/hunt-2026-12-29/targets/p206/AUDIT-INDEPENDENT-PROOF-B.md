*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. Part B: Sections 6 to 10. It read the first version of `INDEPENDENT-PROOF.md` (sha256 ae7fe27520b5fc598d9d209b3f7ba416e38b9693cecaa6d25a696c15d2c279e3); its findings are carried out in the public version. The original of this report has the sha256 5b5af819901b1226bd77b1470c0020facbe6a41127b76472cb5efb030383b7a3; internal file names were removed.*

# Audit B: Sections 6 to 10 of the second proof

30 December 2026. Object: version 1 of the text, 99549 bytes, sha256 ae7fe27520b5fc598d9d209b3f7ba416e38b9693cecaa6d25a696c15d2c279e3. The text was written by an AI system, and nobody outside the author's own team has checked it. This report is also the work of an AI system. Sections 1 to 5 are taken as given (they are the subject of audit A). I read them too and saw no error, but that is not a verdict on them.

Notation is that of the text. I write B_∗, C_∗, δ_∗, γ_∗ for the starred constants, and a tilde above a letter where the text has one after it.

## 1. Result

**My part as a whole: VALID.** Given Sections 1 to 5, Theorem 1 and Corollary 9.1 are proved. I found no gap, no circular choice of constants, and no number B that depends on anything except Λ. No statement and no proof step in Sections 6 to 9 has to be changed.

| Statement | Verdict |
|---|---|
| Proposition 6.1 (one step), with the claims inside its proof: 6.4 (good directions), 6.5 (partition), 6.6 (labels) | VALID |
| 7.1 (law M_η, data 𝔇_0, centre profile 𝒢_0, formula (7.2)) | VALID |
| Proposition 7.1 (start) | VALID |
| Lemma 8.1 | VALID |
| Proposition 8.2 (one epoch) | VALID |
| Theorem 1 (Section 9), given Sections 1 to 5 | VALID |
| Corollary 9.1 | VALID |
| Section 10 (remarks, no theorem) | VALID WITH MINOR FIXES (R1, R2: credit and documentation) |
| **Part as a whole** | **VALID** |

The points I attacked hardest, and where the answers are:

- Does some B depend on δ, m, dim X or N? (Section 4)
- Does the factor 4^m destroy the union bound? (3 (b))
- Is the choice of L', 𝐌, Γ, f^+ circular? (3 (f), R5)
- Is the target Γ, which is built with the new and larger Λ', too big for Proposition 6.1? (3 (a))
- Is the sign really −1 on all N'-slow frequencies after merging? (6.2)
- Does the topological identity (∗) contradict the claimed error bounds? (3 (h))

## 2. Findings

None of them touches the proof.

**R1 (10.2, credit; minor, should be fixed).** The text says: "The idea to correct the modulus by small waves with fast oscillation is that of convex integration." For this very problem the idea is already in [BK]. They always correct |f| upwards, by rapidly oscillating pieces orthogonal to f, and use Pythagoras' theorem (arXiv v1: p. 3; Lemma 4 with (21), p. 8; Lemma 5, pp. 8–11; Lemma 7, pp. 12–15). Eriksson [E, Sections 4.1 and 4.2, formula (8), p. 4] uses tangent waves in a new fast variable, with a second harmonic that removes the oscillation of the energy, and moves squared modulus between the points of a cyclic grid. Suggested text: "The mechanism of correcting the modulus upwards by rapidly oscillating pieces orthogonal to f is in [BK, 1.1 and Lemmas 4, 5, 7]; tangent waves in a new variable with a second harmonic, and a transport of squared modulus on a cyclic grid, are in [E, Section 4]. It is also the idea of convex integration."

**R2 (10.3 (3), documentation; minor).** The numbers cannot be reproduced from the text, because three things are not stated: the cutoff Ξ, the law of the phases, and that `gap.py` divides E_σ by its maximum on each line. With `gap.py 5 4 0.05 M 40` (Ξ = 40, density (1+½cos 3ψ)/(2π)) I get 0.00148, correlation 0.99963 and next eigenvalue 0.0363, as in the text. For Ξ = 6, 8, 10, 20 the next eigenvalue is only 0.020 to 0.023.

**R3 (Conventions, order of the constants; cosmetic).** C_9 of (8.7) is missing in the list. It depends only on the bounds of k and k', so there is no problem. Suggested: "…, C_7 (7.1), C_9 ((8.7)), δ_1 (Proposition 8.2), δ_0 (Section 9)."

**R4 (6.1; cosmetic).** Three assumptions of Proposition 6.1 are never used in its proof: a_b ≥ δ^{1/20} in (H2), Γ ≥ 0 in (H4), and L_P ≤ L_f in (H5). They hold in all applications. Delete them or mark them as not used.

**R5 (8(c) and 8(e); cosmetic).** This is the one place in Section 8 where a circle seems to appear: L' is fixed in (c), 𝐌 depends on L', Γ depends on 𝐌, and f^+, which must have the Lipschitz constant L', depends on Γ. There is no circle, but the text does not say why. Suggested sentence in (e): "L' could be fixed before 𝐌 and Γ, because by (8.10) the Lipschitz constant of Γ in x is at most (B'/A)L_b ≤ δ^{−1}L_b for every choice of 𝐌."

**R6 (8(f); cosmetic).** S is redefined at frequencies where the coefficient vanishes. Add: "𝒟 and the spectrum of a function in V are symmetric, so S stays symmetric."

**R7 (10.1; optional).** One could add how irregular f must be: "For f ∈ V(T) the function A_f(s) = Σ|f̂(n)|²e(ns) is real. But wind(f) = lim_{s→0} Im A_f(s)/(2πs) if f: T → S¹ is continuous and lies in W^{1/3,3} (Kahane, Brezis; see [TZ, (1.4)]) or has bounded variation. So the f of Theorem 1 is in neither class; in particular it is not in C^{0,α} for any α > 1/3." (The second case is elementary: for a continuous lift θ of bounded variation, ∫ sin(θ(t+s)−θ(t))dt over one period is 2πs·wind(f)+o(s).)

## 3. The special questions

### (a) Hypotheses of Proposition 6.1

Proposition 6.1 is applied twice, both times in Section 8. Section 7 does not use it.

| | Used in the proof for | Inner steps 8(a), δ = δ_{l−1} | Last step 8(e), δ = δ_b |
|---|---|---|---|
| (H1) | size of \|f\|−1; formula for δ^{−1}g_1 in 6.3 | (8.2) for l−1, which is (E2) if l = 1 | (8.2) for b |
| (H2) | structure (2.2) for all of Section 5; ε_b ≤ δ⁴ in ϖ and in \|Q\| ≤ 4δ⁴; φ odd in 1.1 (c); 4^m in (6.3) and (3) | (E1), (E3), (8.3); φ_l from Lemma 2.1 | the same blocks; φ' has precision δ⁴ for all primes ≤ Λ', which include the old primes |
| (H3) | ϖ ≤ 2/B_∗, Σa_l small | Σa_l ≤ 2γ^{1/20}; exponents 0.4−0.15 = 0.25 (i = 0) and 0.4−3·1.01/20 = 0.2485 (i ≥ 1) | extra strength A ≤ 1/(4B_∗(Λ)); for i = b, a_{∗,b} = A ≥ δ_b^{1/20} |
| (H4), (H5) | (6.3), g_3(p)−g_3(p_F), (3) | L_f = δ^{−1}L_{l−1} ≥ B(4L_{l−1}+L_P), since L_P ≤ e^{λ_0⁵} = L_0 | L_f = δ^{−1}L_b ≥ (B'/A)L_b, since B'/A ≤ δ^{−0.0501} |
| (H6) | absorbing B, D̂^C, log N; number of faces | (8.5): all ≤ Cλ_{l−1}⁶ | dimension ≤ Cλ⁴, log L_f ≤ 2λ^{1.1} |

*Size of Γ.* sup Γ enters at exactly two places: in 6.2 (|g_1| ≤ Bδ needs δ^{0.01}Γ ≤ B) and in 6.3 (δ^{0.01}Γ ≤ δ^{0.0099} is a part of η_1). Elsewhere only the Lipschitz constant of Γ is used. In 8(a), sup Γ ≤ B. In 8(e), sup Γ ≤ B' = Cλ^{3C} ≤ e^{0.0001λ} = δ^{−0.0001} once λ exceeds an absolute constant. A bound by a *fixed* power of log(1/δ) would not be enough there, because C is absolute but unspecified; the text says this correctly.

### (b) Error terms against δ^{1.01}

| Source | Size |
|---|---|
| slow correction: b_0², (1−\|f\|)b_0, Q | Bδ² |
| static problem solved only up to Bh | Bhδ = Bδ^{1.6} |
| random labels (6.4) | δ^{1.02}+Bδ^{1.6} ≤ δ^{1.019} |
| first order term, at most 2Σ\|res(A_ι)\| ≤ 8hδ^{0.47} | 8δ^{1.07} |
| \|A_ι^#\|² replaced by \|A_ι\|² | 9hΣ\|A_ι\|² ≤ δ^{1.5} |
| (f_3−u) times (Z+Z_2) | Bδ^{1.47} |
| Z times Z_2, and \|Z_2\|² | 2δ^{1.40}, δ^{1.86} |
| p against the face centre p_F | δ⁵ |
| **sum** | O(δ^{1.018}), so \|e^+\| ≤ Cδ^{0.008} ≤ δ^{0.005} |

- *Positivity.* Ω_O = w+Ω' with |Ω'| ≤ 2B_5θ_0w ≤ w, θ_0 = 12η_1, η_1 = B/B_∗+δ^{0.009}. The order B, B_5, B_∗, δ_∗ has no circle, because B_5 does not contain B_∗.
- *Union bound.* It runs only over the centres of the faces. The factor 4^m enters through the number of faces, whose logarithm is at most D̂ log(2n_w) ≤ 5(log 1/δ)^{200} ≤ δ^{−0.001}. The failure probabilities 2exp(−δ^{−0.009}) and 2^{−δ^{−0.051}} are much smaller than exp(−δ^{−0.001}).
- *Overlap.* For every p and every k ∈ {0,…,D̂} at most one face with |I(F)| = k is active, so at most D̂+1 functions overlap. Different k use different carriers, so faces produce no cross terms in the energy. N divides n_x and n_w, so H permutes the faces freely and χ̃_{F+d}(p+d) = χ̃_F(p).
- *Good directions.* c_1^{1/2} = 2^{−10}Λ^{−4} gives 16Λc_1^{1/2} = 2^{−6}Λ^{−3} and 16K²Λc_1^{1/2} ≤ 2^{−6}/K; F_1 contributes at most 8πKΛc_1. The sum is < 1/(4K), and (S3) adds at most 1/(4K).
- *New Lipschitz constant.* At most δ^{−C} operations, each with a factor ≤ δ^{−C}, starting from NL_f, and an extra factor 4^m in y'. C_6 is absolute.

### (c) f^+ ∈ V' exactly

There is no approximation in this statement. The pieces are:

- f_1 = fe^{iaφ}−Q, by 1.1 (c), since φ is odd under y' → y'+e_1/2.
- ib_0, by 1.1 (b), since b_0 is real, continuous and H-invariant. It has only slow frequencies, where S = −1, and conj(ib_0) = −ib_0.
- The waves with direction V_λ or V'_λ, by 1.1 (e). These directions have the exact order K, and α(0) = −1 for all types, because 1+q ≤ (K+1)/2 < K.

The ϑ'-frequencies 0, ±k_ι, ±r (r ∈ R) are all different by Lemma 1.1, so the spectra are disjoint. A_ι is continuous because χ̃_F vanishes on the boundary of U_F. D_r is continuous by Lemma 1.3, because (1.4) holds wherever R_r ≠ 0.

### (d) First and second order

*First order.* On a line, A_ι is one scalar times the mode vector. So conj(u)A_ι^# = −conj(conj(u)A_ι)+conj(res(A_ι)), and conj(u)Z is purely imaginary up to Σ|res(A_ι)| ≤ 4hΣ|A_ι|. The wave is tangent to the circle, and |f|² has no first order term except the resonance error.

*Second order, on every orbit.* Corollary 5.4 is a statement in the sup norm on O, so 𝓔[Ω_O] = δ^{−1}g_3+O(Bh) holds at every point of O, not only in the mean. The only obstruction is the functional avg_O(· sin 2Ψ) (see 6.3), and b_0 removes it.

*Second order, at every point.* At the face centres it follows from (6.4). At all other p it follows from Σ_Fχ̃_F(p)² = 1, because the energies and g_3 change by at most δ⁵ on U_F. The part that oscillates in ϑ' is cancelled by Z_2.

### (e) Section 7

- *Numbers, by hand and by computer.* For |η| ≤ 1/20: min M_η ≥ (1−½−1/20)/(2π) = 0.07162 ≥ 1/14 = 0.07143, and max M_η ≤ 0.24670 ≤ 1/4. ∫sin ψ sin 2ψ dM_η = −1/8+η/4 ≤ −0.1125 ≤ −1/9 (this needs only η ≤ 1/18). The Lipschitz constant of M_η is about 0.25 ≤ 196. max k = 0.7665, and k ≥ 0.3989 on [0,3/4]. All five indices are anchors and co-anchors.
- *Centre profile.* 𝒢_0 depends only on phases modulo π, where the law is uniform. So it does not depend on η and l, and η can be fixed after the smoothed profile (no circle). It is even because ω → −ω exchanges (q,ς) and (q,−ς).
- *Sign relation.* F_0 has the pattern (−1)^{ν_1} at (0,ν), S(n) at n ≠ 0, and no slow frequency.
- *Random signs.* Failure probability 4exp(−1/(32δ_0)) against a net of exp(C log²(1/δ_0)) points.
- *Degree 1.* w̃∘l turns once, and |F_0−W_0| < ½ ≤ |W_0|.

### (f) Section 8: order of the choices

Each item depends only on earlier ones.

1. Absolute constants C_2, C_5, C_∗, C_6, the constants in B and B', C_9; then δ_1.
2. Start data with γ ≤ δ_1; A; γ_∗.
3. All inner functions f_1, f_2, … They do not depend on A, γ_∗ or b.
4. D_U for U_0 and U_1. It depends on P, φ, A only.
5. b by (8.7), hence δ = δ_b, λ, γ' = δ^{1.01}.
6. The primes K'_r, N', Λ' = λ³.
7. L' = δ^{−C_6−1}NL_b, D_x, Q; then 𝐌.
8. θ, P', 𝔇'; then 𝒢', Γ, m', φ'.
9. f^+ by Proposition 6.1 with the *old* data and the old B_∗(Λ).
10. Q', D_w, F'', F'.

- *New Λ against δ.* Λ' = (log 1/δ)³ by definition, so every B' is ≤ δ^{−0.0001}. The bounds (E4) do not get worse from epoch to epoch: Λ' = λ³, m' ≤ Cλ⁴, log N' ≤ λ^{2.6}, log Lip F' ≤ Cλ⁴, all against λ⁵. So one absolute δ_1 serves all epochs.
- *A second possible circle (Section 9).* γ_∗ is chosen before Λ_{J+1} is known, but it must ensure γ_{J+1}^{1/50} ≤ 1/(4B_∗(Λ_{J+1})). The text does this correctly: it imposes the condition for all γ ≤ γ_∗ with (log 1/γ)⁵ in place of Λ_{J+1}, and (E4) gives Λ_{J+1} ≤ (log 1/γ_{J+1})⁵.
- *Lemma 8.1* is correct: at least KI/2 ≥ 4 indices j, with I = ∫h. The random choice of 𝐌 fails with probability ≤ 4(2D_U+1)^{1+m}λ^{−0.4} < 1.
- *Merging.* n → n·𝐌 is injective on max|n_i| ≤ D_x, and |n·𝐌| < N'. So N'-slow means n = 0 and ν ∈ N'Z^{m'}, and there the sign is −1 after Q' is subtracted (second derivation in 6.2).
- *New data.* (D1): the density is A^{−1}k(·/A), and 1/A ≤ λ/C_9. (D2): at least four points in U_0 and in U_1, distance ≤ A/4+A/100+1/Λ' < 3A/4, density ≥ 1/(3A). (D3): ½(1/50−1/4+A/10+4A) ≤ −0.1144 ≤ −1/9. (D4): L_{P'} ≤ (C/A)L_b·2Q^d.

### (g) Section 9

- |θ_{J+1}−θ_J| ≤ A_{J+1}/4+A_J ≤ 2^{−J−10} for J ≥ 1, with sum 2^{−10}. So g is unimodular, |g−e^{iθ_1}| < 1 and wind(g) = deg θ_1 = 1.
- g_J(t) = F_J(t,𝐐t) lies in V(T), because (n,ν) → n+ν·𝐐 is injective for Q = 4D+2. g_J → g uniformly, because γ_J and A_J tend to 0.
- Lemma 0.2 needs only L² convergence and no compatibility of the patterns.
- n = 0 is included. F_J ∈ V' even gives S(0) = −1, so ∫g is purely imaginary.
- (8.1) stays true: 1/100+Σ_J 8A_{J+1} ≤ 1/100+2^{−8} < 1/50.
- Corollary 9.1: wind f_1 = n_0+l = p, wind g_1 = n_0−l = q, and ĝ_1(n_0+ln) = S(n)f̂_1(n_0+ln).

### (h) Consistency

For Lipschitz F ∈ V(T×T^m) without zeros, |F̂(−n)| = |F̂(n)| gives ∫∫|F|²∂_t arg F = 0, that is

  (∗) ∫∫(1−|F|²)∂_t arg F dt dy = 2π·deg_t F.

- *Smooth examples.* If |F| = 1, then deg_t F = 0, as it must be. The f of Theorem 1 is only a limit, and by R7 it cannot have bounded variation.
- *Where the construction leaves these classes.* Only in the limit. By (∗), the total variation of arg g_J is at least 2π/sup|1−|g_J|²|, which tends to infinity. This fits the growth of the Lipschitz constants in Proposition 6.1 (3), and the text nowhere claims a uniform bound.
- *Finitely many steps.* Every step leaves the defect δ^{1.01}(Γ+e^+). By (∗) no f_l and no F_J is unimodular, and the text does not claim it. Dividing by |f^+| would destroy the sign relation.
- *A sharper test (heuristic).* Suppose the amplitudes vary only on the scale h/L_f, the largest scale on which |κ| ≤ 2h can persist, and L_f is of the smallest size 1/δ that (∗) allows for f. Then (∗) for f^+ forces sup|1−|f^+|²| ≥ c·hδ^{1/2}. This is exactly the order of the first order error in the proof. A better error bound in this regime would contradict (∗); the claimed one does not.
- *Periodic signs* are impossible by [E, Theorem 1]. The construction does not claim them; new and larger primes enter in every epoch.

I found no place where the argument would prove a false statement.

### (i) Credit

The following are quoted correctly: the question ([BK], p. 2); the start with a fast rotation and random signs ([BK], p. 18); the theorems of Tao and Zou and of Eriksson; Eriksson's sentence that the question with signs at every frequency remains open. The data of [BK] (J. Eur. Math. Soc. 9 (2007), 637–658) agree with Crossref. One credit is missing: R1. The list of what "seems to be new" is stated with a suitable reservation. As instructed, I did not look for the other proof.

## 4. Do the numbers B depend on Λ only?

Yes, in my part. This is essential: during an epoch ϖ does not tend to 0 (the block l = 0 always contributes about γ^{0.25}), so a B that grows with 1/δ, m or dim X would break the proof.

- *Section 6.* The B's come from: the sup and Lipschitz constant of 𝒢 in ψ (3.5); the errors in (S1) to (S3), which use n ≤ 2K points and see the blocks only through the sum in ϖ; Lemma 5.2, where Σ_r|T_{K_r}|p_r = 1 and at most K ≤ Λ laws are exchanged; B_5; c_1^{−1}; the sizes and Lipschitz constants of modes and energies on |ξ_j| ≤ 3Ξ, |C_q| ≥ ½.
- The numbers D̂, n_1, I, log N and h^{−1} are written separately, and they are absorbed by (H6) or by powers of δ. The number b of blocks and the size N^{M+1} of an orbit never enter.
- *Section 8.* B' is the same with Λ'. The sum over r ≤ R' has the weights 1/(R'(K'_r+1)) and gives no factor R'.

## 5. Use of Sections 1 to 5

All hypotheses are satisfied at every use.

| Used statement | Where | Hypothesis checked |
|---|---|---|
| 1.1 (a), (e), Lemma 1.1 | 6.9 | disjoint carriers; A_ι, D_r continuous; α(0) = −1 |
| 1.1 (b), (c), (d) | 6.2, 8(f) | b_0 real and slow; φ, φ' odd; Fejér coefficients real and even |
| Lemma 1.2 (1), (5) | 6.7 | A_ι is a scalar multiple of the mode vector on the whole line; \|κ\| ≤ 2h |
| Lemma 1.3 | 6.8 | (1.4) with c_1 wherever R_r ≠ 0, from "good with 2c_1" at p_F and (6.3) |
| Lemma 2.1 | 7, 8(a), 8(e) | m ≥ C_2𝒦 log(𝒦/ε) for 𝒦 = 5, Λ, Λ' |
| Remark 2.2 | 6.2, 8(f) | N, N', NN' each have a prime factor in the range of the gadget; a ≤ 1 |
| (2.1) for (C3), one coordinate | 7, 8(b), 9 | Lipschitz function of τ, prime ≤ 𝒦 |
| (3.5), Lemma 3.1 (ii), (iii) | 6.3, 8(a), 8(e), 8(g) | (D1) to (D4); regularity with respect to Λ' from (8.11) |
| Lemma 3.3 | 6.2 | Σa_l ≤ 1/B_∗ ≤ 1/(2Λ) |
| (S2), (S3), Lemma 5.2, (5.3) | 6.2 to 6.6 | structure (2.2), ϖ ≤ 1; test functions with Lipschitz constant ≤ B |
| Corollary 5.4 | 6.3 | ϖ ≤ 2/B_∗ ≤ 1/B_5; \|e\| ≤ θ_0; only the finitely many orbits meeting 𝒳 are needed |
| (0.2) to (0.5), Lemma 0.2 | 6.6, 7, 8(b), 9 | independence; s = δ^{0.02} ≤ 1; R_0 ≥ 6EX; λ large; L² convergence |

## 6. Second derivations of the critical steps

### 6.1 The modulus of f^+ (the step I find most critical)

Fix p, let u = e^{iΨ(p)}, B_ι = conj(u)A_ι and ρ_ι = res(A_ι) = B_ι+u·SA_ι. Then conj(u)A_ι^# = conj(u·SA_ι) = −conj(B_ι)+conj(ρ_ι), so

  conj(u)Z = iω+r_1, ω = 2Σ_ι Im(B_ιe(k_ιϑ')) real, |r_1| ≤ Σ|ρ_ι| ≤ 4hδ^{0.47}.

Hence |u+Z|² = 1+ω²+2Re r_1+O(|r_1|(|ω|+|r_1|)), and nothing is linear in ω. Expanding,

  ω² = 2Σ_ι|A_ι|²+Σ_{r∈R}2Re(W_re(rϑ')), W_{2k_ι} = −B_ι², W_{k_ι−k_ι'} = 2B_ι conj(B_ι'), W_{k_ι+k_ι'} = −2B_ιB_ι',

and R_r of (1.3) equals W_r+O(h|A_ι||A_ι'|). The oscillating part is as large as the energy itself, about δ, so it must be cancelled by a normal correction inside V'.

*Harmonics.* For a frequency r the ansatz De(rϑ')+conj(SD)e(−rϑ') leads to conj(u)D+uSD = −R_r on each line of direction V'. With S = −1+2P, where P is the projection onto h_j = e(j/K), and s_j = sin ω_j, the matrix is −2i diag(s_j)+(2/K)(u_jh_j)(conj h_l). The rank one formula gives, because u_j/s_j = ξ_j+i,

  det = [product of all −2is_j]·(1+(i/K)Σ_j u_j/s_j) = (−2i)^K·(i/K)·Θ·[product of the s_j with j ≠ 0].

So the correction exists and is unique exactly when Θ ≠ 0 and sin ω_j ≠ 0 for all j ≠ 0, and (1.4) is the quantitative form of this. Waves use the rare resonant directions (probability about h). Corrections use the typical non-resonant ones, which is why good directions are abundant.

*Energy.* 2Σ_ι|A_ι(p)|² = Σ_Fχ̃_F(p)²·δ·(mean of n_1 independent variables with expectation 𝓔\[Ω_O](p_F), each at most B/h), up to δ⁵. The variance of the mean is ≤ B/(n_1h) ≤ Bδ^{0.05}. The accuracy needed is δ^{0.02}, because the gain per step is δ^{0.01}. Since 2·0.02 < 0.05, the failure probability beats the number of faces. With (6.1) and (6.2),

  1−|f^+|² = δ^{1.01}Γ+g_3−δ𝓔[Ω_O]+O(δ^{1.018}) = δ^{1.01}Γ+O(δ^{1.018}).

### 6.2 Merging: F' ∈ V'(T×T^{m'};N')

*Criterion.* Let avg_N F be the mean of F over the translations by H(N,M). A trigonometric polynomial F ∈ V(X) is in V'(X;N) if and only if Re(avg_N F) = 0. Indeed avg_N F is the slow part of F, and conj(avg_N F) = −avg_N F means S = −1 at every slow frequency of the symmetric spectrum; outside the spectrum S can be redefined.

F' ∈ V holds because f^+−Q' is f^+ without the frequencies in the symmetric set 𝒟, because Fejér kernels have real even coefficients, and because n → n·𝐌 is injective.

Since |n·𝐌| < N', the mean over t → t+i/N' keeps only n = 0. So the mean of F' over H(N',m') is the N'-mean in w of a Fejér mean of J−Q', where by (4) of Proposition 6.1

  J(w) = ∫∫f^+ dx dϑ' = c_0e^{iAφ'(w)}−ic_0·avg_N sin(Aφ')(w)+iβ(w), β real.

With c_0 = iγ_0, γ_0 real, this gives Re J = −γ_0 sin(Aφ')+γ_0·avg_N sin(Aφ'). As N and N' are coprime, its N'-mean is −γ_0(avg_{N'} sin(Aφ')−avg_{NN'} sin(Aφ')). And Q' = ic_0(avg_{N'} sin(Aφ')−avg_{NN'} sin(Aφ')) is exactly this real, N'-periodic function. So the mean of F' over H(N',m') has real part 0, and F' ∈ V'(T×T^{m'};N') without any error. This also shows that Q' cannot be omitted, and that |Q'| ≤ 4δ⁴|γ_0|.

### 6.3 Why sin 2Ψ is an obstruction, and why ib_0 removes it

If G ∈ V(X), then Ĝ(−n) = S(n)conj(Ĝ(n)), so ∫G² = ΣS(n)|Ĝ(n)|² is real. The same holds for (d,ϑ') → Z(p+d,ϑ') on H×T. If Z = iuω with ω real, it follows that avg_O(sin 2Ψ·∫ω²dϑ') = 0. So exactly resonant waves can never repair a defect g with avg_O(g sin 2Ψ) ≠ 0. The slow correction ib_0 is allowed because S = −1 on slow frequencies. It changes g by −2b_0 sin Ψ, and by (D3) sin Ψ is not orthogonal to sin 2Ψ. This explains both the class V' and the condition (D3).

## 7. Numerical tests (floating point, no proof)

| Test | Result |
|---|---|
| A. 6.5 to 6.9 implemented literally on T×T, N = K = 5 | Σχ_F = 1; A^# = 0 where A = 0; first order term ≤ 8hΣ\|A\|; after its subtraction the error is c·energy^{3/2} (for example c = 23.7 and 23.9 when the energy drops by a factor 100) |
| B. V' on finite tori; merging with N = 5, N' = 7·97 | sign relations exact to 10^{−15}; on the N'-slow frequencies the sign −1 fails by 3.6·10^{−3} before Q' is subtracted and holds to 2·10^{−18} afterwards |
| C. Section 7 | the numbers in 3 (e); period, evenness and independence of η of 𝒢_0 confirmed by Monte Carlo |
| D. One epoch on the logarithmic scale, C_2 = C_6 = C_∗ = C_9 = 10³, λ_0 = 10⁹, worst start data allowed by (E4) | log(4D_xQ^d) = λ^{2.00} < log N' = λ^{2.50}; m' and log Lip F' = λ^{4.00} < λ⁵. For this λ_0 the bound B_∗(Λ) ≤ γ^{−0.0001} just fails, so δ_1 must be chosen after C_∗, as in the text |
| E. Determinant in 6.1; identity (∗) for random F ∈ V(T) | errors 6·10^{−16} and 3·10^{−14} |
| F. Formula for F_0 on a grid | sign relation to 7·10^{−16}, winding number 1 |
| G. Weights on one orbit of H(5,3) by linear programming (needed \|Ω'\|/w per unit of perturbation) | after the slow correction 41 (h = 0.1) and 53 (h = 0.05); in the direction sin 2Ψ 82 and 285, growing as h → 0 |
| H. One complete step on one orbit of H(5,3): b_0, weights, 1372 or 2873 waves, harmonics | first order term 1.0 to 1.3 times hδ^{1/2}. The rest divided by δ, for a perturbation of size 0.015, at δ = 10^{−9} and at all 625 points: 0.008 (h = 0.05), 0.014 (h = 0.1). Without Z_2 it is above 4 for every δ; with Ω = w it is 0.025 and 0.027 |
| Author's programs, run again | wave_test.py: sign relation 10^{−15}, constants 14 to 24. modes.py, model_anchor.py: kernel R·sin 2ψ up to 2·10^{−12}. gap.py: see R2 |

Tests G and H use independent phases in place of a gadget. The programs and outputs are in `checks/independent-proof-audit-b`.

## 8. Limits of this audit

- Sections 1 to 5 are used as given; the verdicts are conditional on them.
- Absolute constants (C_2, C_∗, C_6, δ_∗, δ_1, δ_0) were checked for existence and order, not computed.
- I did not look for the reports of the author's own readers or for the other proof.

## 9. Sources read

- [BK] J. Bourgain, G. Kozma, *One cannot hear the winding number*, arXiv:math/0612192v1 (7 December 2006): pp. 2, 3 and 8–18 as far as needed for the comparison. Journal data from Crossref (DOI 10.4171/jems/91); journal version not read.
- [TZ] H. Tao, W. Zou, *Sharp regularity thresholds for determining the winding number from Fourier moduli*, arXiv:2612.23661v1 (15 December 2026): abstract and introduction with (1.4), Theorems 1.1 and 1.2. Not refereed.
- [E] L. Eriksson, *Sparse phase exceptions and the winding number*, AIRR record ARR-2026-661T1SYYZ48Q8VYP, version 1 (14 December 2026): complete. Not refereed.
