*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-ALL-ENERGIES.md`; the findings 1 to 6 are carried out there. The programs are in `checks/audit-b-all-energies`. sha256 of the original report: 935eb551fbaf08212950653a00a30b9feaec870604001b1f3a543bc4194e49fd.*

# Audit B of `NOTE-ALL-ENERGIES.md`: Sections 6, 7, 8, 10 and their interface with Sections 1–5

Date: 30 December 2026.
Object: the first version of `NOTE-ALL-ENERGIES.md`, sha256 3f7ef748…509f47 (checked), with [V1] = `RESULT.md`, sha256 9e9cdf0e…eeaf (checked).

## 0. Result in short

**Verdict on my part as a whole: VALID WITH MINOR FIXES.**

- I went through Sections 6, 7, 8 and 10 line by line in six passes, together with the statements of Sections 1–5 and the parts of V1 that are used. I found no mathematical error in the proof of Theorem 1 and Corollary 2.
- One clause in the proof of Proposition 8.1, Step 1, is false as printed. The author reported it (11:49 UTC); **I had missed it in my first three passes**. I checked every use: only the correct version, for real ω, is used. The proof does not change.
- All other findings concern wording in the title, the Summary and Section 10: quantifiers, novelty, and a comparison with P413 that is out of date.
- For the critical step (Section 6) I give second derivations of three ingredients (Section 4 below). They use neither Hall's theorem nor Boole's identity for the quotients Q_j, nor (6.12) for the counting of zeros.
- The verdict is conditional on Sections 2–4 (audit A) and on the one-particle theorems that V1 quotes.

## 1. Verdicts

| Item | Verdict |
|---|---|
| 6.1 modes, reflection (6.3), gaps (6.4), projection (6.5), the choice of W_k | VALID |
| 6.2 reduction | VALID |
| 6.3 core, claim (6.7) | VALID |
| 6.4 comparison matrix, (6.8)–(6.13) | VALID |
| 6.5 reference point | VALID |
| 6.6 quotient, zeros, (6.14)–(6.17) | VALID |
| 6.7 end of the proof | VALID |
| **Proposition 6.1 (crossing lemma)** | **VALID** |
| Lemmas 5.1, 5.2, 5.3 (audit A's part, checked because Section 6 rests on them) | VALID |
| **Lemma 7.1** | **VALID** |
| **Proposition 7.2** | **VALID** |
| **Lemma 7.3** (= Theorem 1 (0)) | **VALID** |
| **Proposition 8.1** | **VALID WITH MINOR FIXES** (Finding 1) |
| Statement 8.2 | VALID |
| Statement 8.3 | VALID |
| Statement 8.4 | VALID |
| **Theorem 1 (a), (b), (c)** (8.5) | **VALID** |
| **Theorem 1 (d)**, (1.4) and (1.5) (8.6) | **VALID** |
| **Corollary 2** (8.7) | **VALID** |
| Section 10, title and Summary | VALID WITH MINOR FIXES (Findings 2–5) |
| **Sections 6, 7, 8, 10 as a whole** | **VALID WITH MINOR FIXES** |

No item is a GAP or INVALID.

## 2. Findings

### Finding 1 (8.1, Step 1). One false clause, not used. Reported by the author, not found by me.

*Printed:* the eigenvalues in D(ω₀,8/𝖶) are holomorphic functions E(ω), "bounded by C, real for real ω, with |E(ω)−E(ω′)| ≤ CN|ω−ω′| there".

*What is wrong.* For non-real ω this is false in general. The matrix [[z,a],[a,−z]] has the branches ±(z²+a²)^{1/2}, holomorphic in |z| < a, and its derivative has norm 1. At z = iy the derivative of a branch has modulus y/(a²−y²)^{1/2}, which is unbounded for y → a. This happens when exceptional points lie just outside the disc, and 𝒵_N(θ) does not exclude that.

*What is true.* The number of different eigenvalues is constant in the disc, so the real branches do not cross for real ω and their order does not change. Weyl's inequality then gives the bound, since |n_i| ≤ 2N in the box.

*All uses* (text search, then reading):
1. Step 2, |𝖤(s)−E₀| ≤ CN/𝖶. Here s ∈ I = [−1,1], so ω = ω₀+s/𝖶 is real. The bound enters the comparison with the frozen pair, which serves (W1), (W2), (D1); all three are statements about real s.
2. Step 3, |E(ω₀)−E(ω)| ≤ CN/𝖶 < δ′/8, for ω₀, ω in the real interval I_l.
3. The item "Holomorphy" of Step 2 is the only place with non-real ω. It needs only "holomorphic and bounded by C", which holds because |Im n_iω| ≤ 16N/𝖶. The constant C_A in [V1, Lemma 6.2] comes from Cauchy's estimate, not from Weyl's inequality.

So the author's statement about Steps 2 and 3 is correct. [V1, Section 8, Step 1] is correct as printed; "there" refers to real ω in that sentence.

*Extra remark.* A weaker bound is true for complex ω ∈ D(ω₀,8/𝖶): |E(ω)−E(ω₀)| ≤ CN³/𝖶. Indeed H_ω is a perturbation of norm ≤ CN/𝖶 of the self-adjoint matrix H_{ω₀}, and along the segment from ω₀ to ω the branch stays in one component of the union of ≤ (2N+1)² discs of radius CN/𝖶. This would also be enough in both places.

*Seriousness:* wording only. *Corrected text:* "…, bounded by C, real for real ω, and |E(ω)−E(ω′)| ≤ CN|ω−ω′| for real ω, ω′ in this disc (Weyl's inequality; the order of the real branches does not change)."

### Finding 2 (title, Summary, Section 10, first paragraph). Quantifiers.

1. *Title:* "localization at all energies for almost every phase". For a fixed U ≠ 0 this is proved only for phases with 𝗆(ω,θ₂−θ₁) ≤ log(1/sup|U|). These are most phases, not almost all. Theorem 1, Corollary 2 and Remark (0) say this correctly.
 *Corrected text:* "… localization at all energies for most phases …", or "… for almost every phase, under a smallness condition that depends on the phase difference …".
2. *Section 10:* "For all (ω,θ₁,θ₂) outside a set whose measure tends to 0 as sup|U| → 0 …". λ and C_int have to be fixed; the set depends on U; only the bound of its measure is uniform in U. For fixed φ the bound depends also on ‖φ−½‖_𝕋.
 *Corrected text:* "Let λ and C_int be fixed. There is a function μ(s) → 0 (s → 0) such that for every U ∈ 𝒱(C_int) with sup|U| ≤ s there is localization at all energies and dynamical localization for all (ω,θ₁,θ₂) ∈ [0,1]³ outside a set of measure ≤ μ(s). This set depends on U. For each fixed φ ∉ ½+Z the same is true for (ω,θ₁) ∈ [0,1]², with a function μ that depends also on ‖φ−½‖_𝕋."
3. *Section 10:* "if the interaction is weak enough (depending on λ and on the measure of the excluded set)". Add C_int, and ‖φ−½‖_𝕋 for fixed φ.

*Seriousness:* minor; the theorems themselves are stated correctly.

### Finding 3 (Section 10, first paragraph, last part). What is settled of the open cases of P412.

P412 lists as open "two particles in the same potential" for every interaction strength; its paragraph "Equal phases" speaks also about strong interaction. The audited sentence says that Theorem 1 "settle[s] them". The condition on sup|U| follows only at the end of the sentence, so it can be misread.

*Corrected text:* "For weak interactions, λ > 1 and U ∈ 𝒱(C_int), Theorem 1 (c), (d) settle them …. Equal phases with an interaction that is not weak are not treated here (for λ ≥ λ₀ see P413)."

For the same reason I would add to the list "Not settled": "Interactions that are not weak, for fixed λ > 1." Numerical work reports delocalized pairs there (Section 7 below).

*Seriousness:* minor.

### Finding 4 (Section 10, "What is new and what is due to others"). Missing references.

I found no earlier or simultaneous proof of Theorem 1 or Corollary 2 (Section 7 below). But the paragraph should name the nearest results:

- V. Chulaevsky, arXiv:1402.6869v1 (27 February 2014), Theorems 5.1 and 5.2: localization and dynamical localization for N interacting fermions on Z^d in deterministic, for instance quasi-periodic, potentials. The potentials are specially built and depend on additional parameters, and the disorder is strong (g ≥ g₀). The abstract calls it "the first rigorous result on Anderson localization for interacting systems of quantum particles subject to a deterministic (e.g., almost periodic) disordered external potential". V1 mentions the journal version (J. Spectr. Theory 14 (2024), 891–931) as unread; the audited text does not mention the work at all.
- M. Gaume, arXiv:0904.4829v2 (28 May 2009; I read the abstract only): Wegner-type bounds for two particles in quasi-periodic potentials with an auxiliary parameter.
- For Lemma 3.3 (lower bound of the slope): perturbative finite-volume relatives exist. Cao–Shi–Zhang, arXiv:2303.01071v2 (10 September 2023), Proposition 3.5 and Lemma 3.28, bound the derivative of a finite-volume eigenvalue from below for cosine-like potentials at large coupling. Forman–VandenBoom, arXiv:2107.05461v1 (12 July 2021), abstract: the Rellich functions of Dirichlet restrictions "inherit the cosine-like structure of v". These results are perturbative. Lemma 3.3 holds for every λ > 1, in infinite volume and at every nonresonant phase.

*Corrected text (to be added):* "Localization of interacting particles in quasi-periodic potentials was first proved by Chulaevsky (arXiv:1402.6869v1, Theorems 5.1, 5.2) for specially built potentials with additional parameters at strong disorder. Lower bounds for derivatives of finite-volume eigenvalues of cosine-like potentials at large coupling are known (Cao–Shi–Zhang, arXiv:2303.01071v2, Prop. 3.5, Lemma 3.28; see also Forman–VandenBoom, arXiv:2107.05461v1); Lemma 3.3 is a non-perturbative statement in infinite volume. Literature check: arXiv, zbMATH Open, Crossref, OpenCitations, 30 December 2026."

*Seriousness:* minor (attribution).

### Finding 5 (Section 10, last paragraph). The comparison with P413 is out of date.

The author compared with the version of 30 December, 09:06 UTC (sha256 94bda65d…). That version is not in the folder. The version in the folder of P413 at the time of this audit (12:14 UTC, sha256 0f93f072…) contains more: general real analytic v and every phase difference, with ‖φ−½‖_𝕋 ≥ ε₁ only if v(x+½) = −v(x) (Theorem 4), and dynamical localization (Theorem 5). "P413 treats strong coupling: λ ≥ λ₀ and U = f(n₁−n₂) of finite range with |f| ≤ mλ" is still right. "Neither theorem contains the other one" is still true: here λ > 1 is arbitrary, U is weak and may have infinite range; there λ is large and U may be as large as the potential.

*Corrected text:* give the new date and hash, and add "P413 treats also general analytic potentials (Theorem 4) and proves dynamical localization (Theorem 5), with a proof whose scheme is taken from 8.1–8.6 of the present text." In item 4 of "Not settled" one should then add "(for large λ see P413, Theorem 4)". I read only the statements of P413, not its proofs. *Seriousness:* minor.

### Finding 6 (optional remarks, nothing is wrong)

1. 7.1: "γ_MM−β′(M+1) ≥ cM^{1−ϖ}−C" does not follow from the inequality printed just before it if M = m₀, because M₁^{−ϖ}m₀ = N^{ε−0.03ϖ} is not large. It follows from γ_M−β′ = ½γ₃(M^{−ϖ}−½M₁^{−ϖ}) ≥ ¼γ₃M^{−ϖ} for M ≤ M₁. One could print this.
2. 7.2, Step 1: [V1, Lemma 6.2] is stated for 1 ≤ |I| ≤ 2 and used for |I| ≥ cN^{−1.01}. The text gives the reason, and it is correct (Section 5 below).
3. (6.12) is not needed for (5.1), only for the bound of T̂(u)^{−1} in 6.7 (derivation B below).

## 3. Section 6, line by line (special care (a))

**6.0.** (6.1) follows from (7.1). In exponents of N: C₉ε ≤ 1/200; M̃ has 12ε/σ ≤ 0.12σ; M̃^σ ≥ M₀² ≥ m₀²; 3σ ≥ 2ε. The last three conditions hold for N ≥ C𝔡^{2/ε}. Powers of k and 1/c₀ are ≤ e^{Cm₀^{1/2}}, because log N ≤ m₀^{1/2} and 𝔡 ≤ m₀^{1/2}. I also checked all exponent inequalities of Sections 6–8 with exact rational numbers for many (C₉,ε_a).

**6.1.**
- y_{p−a} ≡ ½−x_a, and 2x_a−mω ≡ −(φ−½+(p−2a+m)ω). So (Φ) gives x_a ∈ DC_ω(κ_a), κ_a = c₀(1+|p−2a|)^{−τ}. DC_ω(κ) is invariant under x → ½−x, and ℰ(½−x) = −ℰ(x) by (3.3) and evenness.
- (6.3): φ+t_*+s/2+nω ≡ ½−(t_*−s/2+(p−n)ω) and (−1)^{n±1} = −(−1)^n. True for complex s.
- (6.4): x_a−x_{p−c} = (a+c−p)ω and x_a+x_{p−c} ≡ ½−φ+(a−c)ω. One of ‖x∓y‖_𝕋 equals |‖x‖_𝕋−‖y‖_𝕋|, so the minimum is a lower bound, and (3.1) squares it. **This is where the phase difference enters: the diagonals are not resonant.**
- Slopes: g_a = ℰ′(x_a) after a shift of the index, and Lemma 3.3 applies with κ_a ≥ c₀(1+2k)^{−τ}. So the slopes are only polynomially small in k/c₀.
- (6.5): (a,c) ∉ 𝓘 means that one index is far away; completeness (Lemma 3.2) in the other variable gives the bound. The factor (k+2) counts ≤ (k+1)² sites.
- W_k ∈ 𝒲 (a truncation of W), and W_k = W where |n_i−p/2| ≤ ΥN, because 2ΥN ≤ k/4 = 2.5ΥN.

**6.2 (return from the mode space to the box).** Correct. A function supported in the box lies in 𝖥 up to e^{−γ₂k/12}, and Λ^{−1} ≥ e^{−γ₂k/20} is much larger. So a bound of T(s)^{−1} gives a lower bound of ‖(H−E)v‖ for all v supported in the box. This is all that (D2) of [V1, Lemma 6.3] asks for; no Green's function of the box is needed.

**6.3.**
- (6.6): |n₁−a|+|n₂−(p−a)|+|n₁−n₂| ≥ 2|a−p/2|. Here the decay (1.1) of U enters.
- (6.7): Lemma 4.3 is used at scale m₀ with E = 0, t = t_*, j = p, and the operator with W_k; the window k/4 ≤ exp(m₀^σ/4) is allowed. For u ∈ 𝖥₁ that satisfies the linear conditions the text gets ‖H₀u‖ ≤ (η₀+Cke^{−m₀^b})‖u‖, while (6.4) gives ‖H₀u‖ ≥ ck₊^{−2.02}‖u‖. So u = 0, and 𝗋 is bounded by the number of conditions, ≤ m₀^{C₉}+2K₀+1. Q_{m₀}(n) stays in {|m_i−p/2| ≤ k/2}, so (6.5) applies there.

**6.4. The exact identity (6.8).** Off-diagonal terms vanish because *both* factors of Φ_a, Φ_{a′} are orthogonal. The diagonal term is ⟨ψ_a,(h(t_*+s/2)−h(t_*−s/2))ψ_a⟩ = (sin πs/π)g_a by (3.5) with t = s/2. This is exact, for every flat mode and every complex s. A two-line second derivation is in 4.0.
- X = P_f(W_k+𝖵)P₂ contains no H₀, because H₀P_f = 0.
- (6.9): ‖ℛ‖ ≤ q+(2/η₀)(q+C|u|)² ≤ (C₁₃/η₀)(q+|u|²), and ℛ(ū) = ℛ(u)*.
- (6.11): |ug_a−E| ≥ ¾|u|g_min and ‖ℛ‖ ≤ ¼|u|g_min; the Neumann series gives (4/3)(3/2) = 2.
- (6.12), (6.13): Cauchy's estimate on |z−u| = |u|/2 gives 13C₁₃|E|/(C₁₄|u|²) = |E|/(4|u|²) for C₁₄ = 52C₁₃. So ς𝖬′ ≥ ¾|E|/u², more than claimed.
- Non-real u: the arc from ū to u has length ≤ π|y|, so ℛ contributes at most (π/8)|E||y|/|u|² < ½|E||y|/|u|². So 𝖬(u) is invertible.
- u = 0: 𝖲̂(0) = −E+ℛ(0) with ‖ℛ(0)‖ ≤ |E|/2.

So for |E| ≥ e^{−K} all zeros of det T̂ in D(0,ρ) are real. Uniformity: only |E| ≥ e^{−K} and |E| ≤ ρ² are used, and nothing depends on θ, on the sign of E, or on c₀ except through k₊.

**6.5.** (L)\_{M̃} gives s₁ ∈ [ρ/25,ρ/20], since Ck²e^{−M̃^σ} < ρ/1000. The upper bound for ‖P(H₀+𝖵(s₁)−E)v‖ is e^{−c_\*M̃} up to powers of k, the lower bound is ρ/k₊^C. The contradiction needs M̃ ≫ m₀, which holds since M̃ ≥ M₀^{2/σ}. W is not assumed small here.

**6.6.** (6.14)–(6.16) are correct. (6.17) is Cauchy's interlacing theorem for a compression to codimension 𝗋. The number n_T̂ changes at a zero of g by dim ker 𝖬, always in the same direction on (0,u_\*] and always in the same direction on [−u_\*,0). An interval on one side of 0 loses at most 𝗋 zeros, so (5.1) holds with 𝗇 = 2𝗋. **The number of flat modes (up to 2k+1) does not enter this defect.** In 6.7 it enters only the exceptional measure, as a factor 4(2k+1) in front of e^{−K}.

**6.7.** The three ranges of |u| for T̂^{−1} (u_\* ≤ |u| ≤ ρ; |u| ≤ min(u_\*,|E|/(16πλ)); the rest of |u| ≤ u_\*) cover |u| ≤ ρ. In the second one ‖ℛ‖ ≤ |E|/26, better than the |E|/4 that is needed. The final exponent is 6σ+0.02 = 0.0206 < 0.025. The exceptional measure is ≤ 2e^{−K/5} ≤ e^{−N^{2σ}} in the variable s; |u(s)| ≤ |s|, 1 ≤ ds/du ≤ 2.

**Lemmas 5.1–5.3.** Correct. Constants recomputed: 1+2/31 ≤ 2, 3·64 = 192, log 192 = 5.26 ≤ 6, 30·6+2 = 182 ≤ 200. In 5.3 the chain of discs stays in r/2 < |u| < 3r/2, and q ≤ 52 because 16π = 50.3.

## 4. Second derivations for the critical step

### 4.0 The identity (6.8) as a commutator

Identify f = Σf_{ac}ψ_a⊗𝖱ψ_{c} with the operator X = Σf_{ac}|ψ_a⟩⟨ψ_c| on ℓ²(Z). By (6.3) H^0_{t_\*+s/2} becomes X ↦ h(t_\*+s/2)X−Xh(t_\*−s/2), and the flat modes are, up to sign, the rank one projections Π_a = |ψ_a⟩⟨ψ_a|. So the matrix element is tr(Π_a[h(t_\*+s/2)Π_{a′}−Π_{a′}h(t_\*−s/2)]). This is 0 for a ≠ a′, because each of the two terms contains Π_aΠ_{a′} = 0 (cyclicity of the trace), and ⟨ψ_a,(h(t_\*+s/2)−h(t_\*−s/2))ψ_a⟩ for a = a′. ∎

### 4.1 (A) Lemma 5.2 by an index function, without Hall's theorem and without the Q_j

Assumptions and notation of Lemma 5.2. *Claim:* |F(u)| ≥ exp(−30KΞ−211K𝗇) on [−ρ/16,ρ/16] outside a set of measure ≤ (𝗇+1)ρe^{−K}.

*Step 1.* For real v let S_g(v) = #{i : π_i ≤ v}, let S_f(v) be the number of zeros of f in [−u_\*,v] (0 for v < −u_\*), v ≤ u_\*, and d = S_f−S_g. By (5.1) d(v′)−d(v) ≥ −𝗇 for v < v′. Let D(v) = sup_{v″≤v}d(v″). It is nondecreasing and ≥ 0, and d ≤ D ≤ d+𝗇. Its jump at x is ≤ max(0,d(x)−d(x−)) ≤ the multiplicity of x as a zero of f. So we can remove these jumps from the zeros of f. Let ζ_1,…,ζ_Q be the remaining zeros in [−u_\*,u_\*]; their counting function is S_f−D. Then

  S := S_g−(S_f−D) = D−d takes only the values 0,1,…,𝗇, and S(u_*) = P−Q ∈ [0,𝗇].

*Step 2.* Put G(u) = ρ^{−(P−Q)}∏_i(u−π_i)/∏_j(u−ζ_j). Then Φ = FG is holomorphic in D(0,ρ). Integration by parts in ∫log|u−v|dS(v) gives

  log|G(u)| = (P−Q)log(|u−u_\*|/ρ)−∫_{−u_\*}^{u_\*}S(v)Re(1/(v−u))dv (principal value for real u).

On |u| = ρ/2 the modulus is ≤ 𝗇(log(64/31)+2/31) ≤ 𝗇, and at u₁ it is ≤ 𝗇(log 64+2) ≤ 7𝗇. So |Φ| ≤ e^{Ξ+𝗇} in D(0,ρ/2) and |Φ(u₁)| ≥ e^{−Ξ−7𝗇}. By Lemma 5.1 |Φ| ≥ e^{−30K(Ξ+7𝗇)} on [−ρ/16,ρ/16] outside a set of measure ≤ ρe^{−K}.

*Step 3 (Stein–Weiss identity).* For a finite union E of bounded intervals (a_i,b_i) and Λ > 0

  |{u ∈ R : |p.v.∫_E dv/(v−u)| > Λ}| = 2|E|/sinh Λ.

Proof. exp(∫_E dv/(v−u)) = |R(u)| with R = ∏(u−b_i)/(u−a_i) = 1−Σc_i/(u−a_i), c_i > 0, Σc_i = |E|. R increases between its poles. So {R > e^Λ} is a union of intervals (r_i,a_i), where the r_i are all the roots of R = e^Λ, and Vieta gives the measure |E|/(e^Λ−1). In the same way |{R < −e^Λ}| = |E|/(e^Λ+1). The sum is |E|/sinh Λ, and 1/R gives the same. ∎

*Step 4.* For real |u| ≤ ρ/16 the first term of log|G| is ≤ 0, and the second is −Σ_{j=1}^{𝗇}p.v.∫_{E_j}dv/(v−u) with E_j = {v ∈ [−u_\*,u_\*] : S(v) ≥ j}. By Step 3 with Λ = K it is ≤ 𝗇K outside a set of measure ≤ 4𝗇u_\*/sinh K ≤ 𝗇ρe^{−K}. So |F| = |Φ|/|G| ≥ exp(−30K(Ξ+7𝗇)−𝗇K). ∎

The loss depends on Ξ and 𝗇 only. The number P of zeros of g does not appear.

### 4.2 (B) Reality of the zeros of det T̂, and (5.1), without (6.12)

Let |E| ≥ e^{−K}, ς = sgn E, 𝗐 = dim 𝖥_f.

*Number of zeros in the disc.* The proof of (6.11) works for uG−E+τℛ(u), 0 ≤ τ ≤ 1, on |u| = u_\*. So det 𝖲̂ has as many zeros in D(0,u_\*) as ∏(ug_a−E). These are 𝗐, since |E/g_a| ≤ u_\*/4.

*Number of real zeros.* Consider ς𝖬(u) = ςG−|E|/u+ςℛ(u)/u. Since ‖ℛ(0)‖ ≤ |E|/4, all its eigenvalues tend to −∞ for u → 0⁺. At u = u_\* the same homotopy shows that n₊(ςG) of them are positive. So det 𝖬 has at least n₊(ςG) zeros in (0,u_\*). In the same way all eigenvalues tend to +∞ for u → 0⁻, and n₋(ςG) are negative at −u_\*; so there are at least n₋(ςG) zeros in (−u_\*,0). The sum is 𝗐. **So all zeros in the disc are real, and there is equality everywhere.**

*Counting.* For 0 < v < u_* with det 𝖬(v) ≠ 0 there are at least n₊(ς𝖬(v)) zeros in (0,v] and at least n₊(ςG)−n₊(ς𝖬(v)) in (v,u_*); so there is equality again. Hence the number of zeros of g in (v,v′] is n₊(ς𝖬(v′))−n₊(ς𝖬(v)) = |n_T̂(v′)−n_T̂(v)|, by Haynsworth's formula. With (6.17) this gives (5.1) with 𝗇 = 2𝗋. ∎

### 4.3 (C) The rate in the last range of 6.7, by Taylor expansion

Write ℛ(u)/u = ℛ(0)/u+ℛ′(0)+H(u), so H(0) = 0. On |z| = ρ, (6.9) and q ≤ ρ² give ‖H‖ ≤ 6C₁₃ρ/η₀. By Cauchy ‖H′‖ ≤ 12C₁₃/η₀ for |u| ≤ ρ/2. For 0 < u′ < u ≤ u_* (and in the same way for negative u)

  ς𝖬(u)−ς𝖬(u′) ≥ \[(|E|−‖ℛ(0)‖)/(uu′)−12C₁₃/η₀](u−u′) ≥ \[¾·52−12\](C₁₃/η₀)(u−u′) = (27C₁₃/η₀)(u−u′),

because uu′ ≤ u_*² = η₀|E|/(52C₁₃). This is at least the rate C₁₄/(2η₀) = 26C₁₃/η₀ of the text. ∎

(A), (B), (C) together with (6.8), (6.9), (6.11), 6.3 and 6.5 give a proof of Proposition 6.1 that differs from the printed one at each step where the number of flat modes could have entered.

## 5. Section 7 (special care (b))

**Order of the constants.** λ, C_int → Υ, C₉ → ε → C₁₁, C₁₃, C₁₄, C₁₅ → the constant in N ≥ C𝔡^{2/ε} → C₁₆ → M₂ (from C₁₁ on they depend also on ω). C₉ depends on C_int only (Υ enters only as a factor), ε_a is absolute; so ε, C₁₇ = 4/ε² and c₁₈ = ε/20 depend on C_int only, as claimed. There is no circle.

**(7.2)** holds, in exponents: 6ε/ε_a ≤ 0.3c₃; 6εC₉ ≤ 0.03 < 0.8c₃; 12ε/σ < c₃/25; M₀^{1/5} ≫ m₀; 0.03·0.01 = 3σ.

**Lemma 7.1.**
- Only the case j = 0 of [V1, Lemma 6.3] changes. Each step of length M(y_i)+1 gains e^{−β′(M(y_i)+1)}, and the steps stay in Q_{l₀}(y). The loss M₁/l₀ = N^{0.03−c₃} is ≤ N^{−ϖ}.
- A square Q_{l₀}(y) with y not 0-regular contains a site that is bad for both scales, and these squares are disjoint; so 𝔟₀ ≤ N^{4/5}. I reread the steps j → j+1 in V1: they use only (D2), 𝔟₀ and β_j ≥ γ₃/4.
- γ′−γ_N ≥ cN^{−0.03ϖ}, because ½M₁^{−ϖ} ≫ N^{−ϖ}. So the rate stays above γ_N at every scale: **there is no accumulated loss**, since γ_M is prescribed in advance and tends to ½γ₃.

**Proposition 7.2.**
- *Which scales have a crossing.* For |E| ≥ ρ² none. For |E| < ρ² a crossing occurs only for t in ≤ 22N arcs of length ρ². For such t exactly one antidiagonal with |p−j₀| ≤ 5N is resonant: two of them would give ‖(p−p′)ω‖_𝕋 < 2ρ², but ‖jω‖_𝕋 ≥ cN^{−1.01} for 0 < |j| ≤ 10N. No diagonal is resonant, by (Φ). The text does not need the uniqueness separately; it is contained in (6.4), which is used in item 2 of (D1′).
- *Step 1.* Q_L(y) ⊂ Q_N(x₀) gives |j−j₀| ≤ 2(N−L)+2L+M₀ ≤ 5N, so Lemma 4.4 (ii) applies. The gaps between the arcs are ≥ cN^{−1.01}. [V1, Lemma 6.2] uses the length of I only through |I| ≥ r/8, r = e^{−2γ₃M₀}/(4C_A), and |I| ≤ 2 in the covering; both hold. The exponent is 0.04+0.80+0.04 = 0.88 < 0.9.
- *Step 2, (D2).* |n_i−p/2| ≤ (Υ+9)N/2 ≤ ΥN, since Υ ≥ 9. Proposition 6.1 applies because |s| < ρ² ≤ ρ/20 and |E| < ρ²; and N^{0.03} ≤ l₀^{0.9} = N^{0.086…}.
- *Step 2, (D1′).* The four cases are exhaustive. Case 2 is Lemma 2.2 at the phase t_\*, moved to t by |t−t_\*| ≤ ρ² ≤ ½e^{−5γ₃m₀}; it needs κ ≥ cc₀N^{−1.01} ≥ e^{−6γ₃m₀} and |n₁+a+n₂+c−p| ≥ 1, both true. In Case 3 Lemma 4.1 at scale M₁ has exceptional measure e^{−N^{3σ}}, which beats e^{−N^{2σ}}. Cases 1 and 4 have ≤ m₀^{C₉}+Cm₀M₁ ≤ N^{4/5} sites.
- *Bookkeeping.* Step 1 excludes ≤ CN⁴e^{−N^{c₃/25}} ≤ ½e^{−N^σ}, as c₃/25 > 2σ. Step 2 excludes ≤ 22N·exp(−½N^{2σ}) ≤ ½e^{−N^σ}. The sum is the bound in (L)_N, **with the same σ and without a new constant**.
- *Role of (1.1).* It makes W negligible at free sites, (4.0), at every scale, and it gives (6.6). Without it the arguments for case 2 of (D1′) and for (6.6) are not available.
- *Start.* Lemma 4.2 covers M₂ ≤ M ≤ M₂^{2/ε}, and N > M₂^{2/ε} gives m₀ ≥ M₂². So all smaller scales that are used are covered.

**Lemma 7.3.** For fixed U, n, E, M the exceptional set is open in (ω,φ,t), so the measure of its t-section is lower semicontinuous, and 𝒦_𝗊 is an intersection of closed sets (also over all U and E). 𝔉_M(𝔬) is closed in (ω,θ), so the same works for (F)\_M. (2): 𝗊 ≥ max(M₂,2γ₃M₂^{2/ε}) with M₂ = C₁₆𝔡^{2/ε} gives the power 4/ε². The converse (𝗆 < ∞ ⇒ c₀ > 0, ω ∈ DC_\*) and (3) are correct.

## 6. Section 8 (special care (c))

**Uniform constants.** For (ω,φ) ∈ 𝒦_𝗊 the lemmas of Section 4 need only DC(1/𝗊), (F)_M for M ≥ 𝗊, and 𝔡 ≤ 1+𝗊. So "N large" is uniform in ω ∈ Ω, θ, E. Proposition 2.1 and Lemma 3.3, whose constants depend on ω in an uncontrolled way, are not used in Section 8.

**Proposition 8.1.**
- (8.1), (8.2): M̃ ≈ (log 𝖶)^{1/2}, M₀ ≥ (log 𝖶)^{σ/4} ≥ (log N)^{25/σ}, σC₄ ≥ 100/24 > 4.
- Step 1: the discriminant has ≤ 4N(2N+1)⁴ zeros because |n_i| ≤ 2N; with ≤ CN³ pairs (N′,y) this gives CN⁸/𝖶. See Finding 1.
- Step 2, Case A: the frozen operator has the same phase difference φ, so it is H_t^U at t = θ₁+se₁ with |e₁| ∈ [1/5,5]. Case B: U is ≤ 1/𝖶 on the window and is dropped. (W1): Lemma 4.3 and Lemma 4.4 (i) with 𝔬 = 2e^{−M₀^{1/5}} ≤ δ′/2 ≤ |E₀|. (W2): (L)\_{M̃} on ≤ 12 periods for strip sites; (F)_{M̃} with 𝔬 = δ′/2 for the others. The conditions on 𝔬 hold in both cases (I) and (II).
- Step 3: E(ω₀) stays in |E| ≥ 5δ′/8. The sum CN³·N²·𝖶²·𝖶^{−1}e^{−(log 𝖶)³} is what is claimed.

**8.2.** At most N^{4/5} bad sites against > N^{1−6ε}/50 disjoint annuli. Four applications of [V1, (5.2)] move by ≤ 4(M₄+1)+1 ≤ 5M₄. The distance to the eigenvalue E′ is ≤ CN^{1/2}e^{−1.25γ₃M₄} ≤ δ′_N/4. In the last step the exponent γ₃𝖶/8, up to lower order terms, beats γ₃𝖶/10.

**8.3.** Energies |E| ≤ δ′_N need **no elimination of the energy**: they are compared with the single energy E = 0, since δ′_N ≤ 4exp(−(log N)^{5/σ}) is far below e^{−γM′−M′^b}, M′ ≈ (log N)^{2/σ}. So for small energies t is the random parameter with ω and φ fixed; for |E| ≥ δ′_N it is ω with θ fixed.

**8.4.** For N ≥ N₀ and each i ≥ N: if the first alternative fails at N, then |ψ(y)| > exp(−γ₃i^{6ε}/4), so |E| > δ′\_i by 8.3, and 8.2 gives the decay on 𝖶_i/2 ≤ |x| ≤ 2𝖶_i. These annuli overlap because 𝖶_{i+1} ≤ 4𝖶_i. N₀ depends on (ω,t,p), not on ψ or E. F_𝗊 is a Borel set: the projections are along the compact E-range of σ-compact sets. For every φ its section is a null set by Fubini, since the first part is null in ω for each t, the second in t for each ω.

**8.5.**
- (a) uses only the sets 𝐁_N(θ), which are controlled for each θ separately: hence "every θ, a.e. ω", for E ≠ 0. (c) uses also T_N, which is controlled for each ω separately: hence "a.e. (ω,t)". The different quantifiers are therefore right, and so is the exclusion of E = 0 in (a) (Remark (3)).
- (b) holds for every (ω,φ) with 𝗆 < ∞ and a.e. t: 8.3 with E = 0 gives ψ(y) = 0 for each y.
- The null sets depend on U; the text says so (Remark (5)). In (c) the union over all 𝗊 with sup|U| ≤ e^{−𝗊} is countable.
- (∗): correct. If all solutions with E ≠ 0 decay, ν is carried by the eigenvalues and possibly {0}.

**8.6.** (8.5) follows from Σ_j|ψ_j(x)|² = 1. In (8.6) every j with ψ_j(n) ≠ 0 lies in some 𝖩_i, and Σ_{i≥N}2(𝖶_{i+1}+1)²exp(−γ₃i^{6ε}/4) converges because log 𝖶_{i+1} is only a power of log i.
- (1.4): |m| ≤ 2𝖶_N gives N^{6ε} ≥ exp(6ε(½log|m|)^{1/K₁}), which beats every power of log|m|. So the sum over m ∈ Z² converges for every q.
- (1.5): N ≥ (|m|/2)^{1/100} gives exp(−c|m|^{6ε/100}), and c₁₈ = ε/20 < 6ε/100. For general δ take 1/i₀ ≤ δ.
- Neither (1.4) nor (1.5) claims decay in |m−n| uniformly in n. So the exchange symmetry (eigenfunctions with two centres for φ = 0) is no contradiction.

**8.7.** A_{𝗊,c} is the complement of a projection of a σ-compact set, increases with 𝗊 and exhausts DC_*∩[0,1] by (0). The choice c, then 𝗊, then ε_η = e^{−𝗊} is in the right order: ε_η does not depend on U or φ. The exceptional sets are η/2 (𝖽 < c), η/2 (ω ∉ A_{𝗊,c}) and the null section of F_𝗊. (i): ‖½+jω‖_𝕋 ≥ ½‖2jω‖_𝕋. (ii): η+2η.

## 7. Section 10, scope, novelty, literature (special care (d))

I went through all sentences of Section 0 and Section 10. Those that say more than is proved, or can be read that way, are in Findings 2 and 3. The list "Where the hypotheses are used" is right. The paragraph "Interactions without decay" is marked as heuristic. The list "Not settled" is honest; I would add the two remarks in Findings 3 and 5.

**Quotes.** The quotation from the introduction of BK (arXiv:1811.09692v2), "a similar question in the quasiperiodic case remains largely open", and the one from Remark 2.4(5) are exact; the phases printed in that remark do contain a sign error. The use of BK, Theorem 5.1 and Remark 5.2 (δ₀ = 0.01, exponent 0.78) is correct. P412, "What stays open", lists the cases as stated (see Finding 3).

**Search** (30 December 2026): arXiv, zbMATH Open, Crossref, Hexagon; citations of BK through OpenCitations (17 entries). Terms: two interacting particles, quasi-periodic, almost Mathieu, Aubry–André, Harper, multi-particle localization, dynamical localization. **I found no earlier and no simultaneous theorem that contains Theorem 1 or Corollary 2.** The nearest results are in Finding 4. OpenAlex (budget used up) and Semantic Scholar (HTTP 429) could not be used.

**Numerical work of physicists is consistent with the theorem.** Frahm and Shepelyansky, arXiv:1509.02788v2 (29 October 2015), fix λ = 2.5 in their normalization, i.e. 1.25 here. The smallest interaction for which I found delocalized pairs reported there is U = 1.75 (Section 9, at the frequency 0.697); in Table 4 it is 2.25, in Table 1 it is 4.4. Flach, Ivanchenko and Khomeriki, arXiv:1112.3847v1 (abstract), speak of a "nonperturbative finite value" of the interaction. In neither I found a claim of delocalization for arbitrarily weak interaction.

## 8. Attempts to break the theorem (special care (e))

None succeeded. The arguments here are partly heuristic.

1. **φ close to ½ or to ½+kω.** The bounded solution on the diagonal d = k has the energy u(k). If ‖φ−½−kω‖_𝕋 = κ is small, the potentials on the diagonal cancel up to a quasi-periodic term of size κ, and U creates an effective hopping between the flat modes there. Delocalization along it is plausible only if sup|U| ≫ κ. The theorem asks sup|U| ≤ exp(−C(1+log(1/c₀))^{C₁₇}), far below κ. No contradiction. Numerically I saw long states for φ = ½+10^{−4} and U = 0.02 on two diagonals, which the smallness condition excludes.
2. **Both kinds of lines nearly resonant at once.** For |E| < ρ² and t within ρ² of t_* the diagonals up to distance CN still have gaps ≥ cc₀²N^{−2.02} by (Φ). A double resonance would need c₀ ≤ e^{−cm₀}, against 𝔡 ≤ m₀^{1/2}.
3. **s_p = ‖θ₁+θ₂+pω−½‖_𝕋 much smaller than sup|U|** (this happens for infinitely many p). U then dominates the energies of the flat modes near the crossing. But by (1.1) it couples only about C·log(1/s_p) of them; the others keep the energies s_pg_a up to small errors, and |g_a| is bounded below by Lemma 3.3. This is what the core of dimension 𝗋 describes. Without decay of U the argument fails, and the text claims nothing there.
4. **Small slopes g_a at gap edges.** x_a close to ½Zω means ‖2x_a−mω‖_𝕋 small, that is φ close to ½+jω. (Φ) excludes it quantitatively, Lemma 3.3 gives g_min ≥ k₊^{−C}, and the losses e^{Cm₀^{1/2}} are negligible.
5. **U on two diagonals, u(±1) = u₀.** At t = t_* and even p the function of Remark (3) is an exact bounded solution at E = 0 of the full operator. This happens only for the countably many t_*, which "a.e. t" in (b) leaves out.
6. **U with alternating sign, or |U| of size 1.** No step of Section 6 uses a sign or smallness of W. Finite models with sup|W| = 1 behave as proved.
7. **φ = 0 with exchange symmetry.** Eigenfunctions have two centres; see 8.6 above.
8. **U = 0.** The theorem then reduces to sums of one-particle eigenvalues; (b) reduces to: 0 is not such a sum for a.e. t. True.
9. **Against P412 and Theorem 3.** At φ = ½+kω dynamical localization fails for suitable arbitrarily weak U. There c₀ = 0 and 𝗆 = ∞, so Theorem 1 claims nothing.

## 9. Numerical checks (illustration only, not part of any proof)

Own programs, in `checks/audit-b-all-energies`. The model is a finite box symmetric about p/2, for which (6.3) and (6.8) hold exactly.

- (6.3), (6.8): error ≤ 4·10^{−14}, also for complex s.
- (6.12): the smallest eigenvalue of ς𝖬′(u)u²/|E| is 0.86 to 0.99 (needed: ½), for small contact and alternating interactions; 0.992 to 0.999 for five interactions of size 1 at λ = 4.
- Reality of zeros: the winding number of det T̂ on |u| = u_* equals the number of real zeros found by bisection in all 18 runs.
- 0 ≤ n_T−n_T̂ ≤ 𝗋 in all runs, with 𝗋 = 13 to 16.
- Loss: for k = 6, 10, 14, 18 (2–4 up to 26–28 far flat modes) all printed quantiles of log|det T/det T̂| over 200 common points agree to two decimals. So the loss does not see the number of flat modes.
- Derivation (A): 200 random configurations with multiplicities; S ∈ [0,𝗇] always, formula for log|G| correct to 10^{−13}; Stein–Weiss identity correct to 5·10^{−15}.
- Full operator, λ = 2, box 81×81, 70 eigenvalues nearest to 0, s = 10^{−1}, 10^{−3}, 10^{−6}, six interactions: for φ = 0, 0.31, 0.47 and ½+3ω+10^{−3} every inner eigenvector has participation number ≤ 16. For φ = ½+10^{−4} it reaches 31 and the state extends along the diagonal (outside the theorem). For φ = ½ it is 81, the solution of Remark (2).

One program (test4) was too slow and was replaced by test5.

## 10. Interface: statements of Sections 1–5 and V1 used in my part

Each is used as stated, with its hypotheses satisfied at the place of use.

| Statement | Used in | Hypotheses checked |
|---|---|---|
| (3.1), (3.3), (3.5), Lemma 3.2 | 6.1, 6.4 | x_a ∈ DC_ω(κ_a); (3.5) for complex t |
| Lemma 3.3 | 6.1 | κ_a ≥ c₀(1+2k)^{−τ} |
| Lemma 2.2 | 7.2, case 2 | κ ≥ e^{−6γ₃m₀}; \|e_{ac}−E\| ≥ e^{−m₀^b/2}; offset \|s\| < ρ² ≤ e^{−5γ₃m₀} |
| (F)_M | 7.3, 8.1 | e^{−M̃^{1/5}} ≤ 𝔬 = δ′/2 ≤ 1; direction rescaled in Case A |
| (4.0) | 6.1, 7.2, 8.1, 8.2 | windows Q_M(n) of free sites |
| Lemma 4.1 | 7.2, 8.3 | \|n₁−n₂\| ≤ exp(M^{1/6}), M ≥ C𝔡⁶ |
| Lemma 4.2 | 7.2, start | M ≤ M₂^{2/ε} |
| Lemma 4.3 | 6.3, 7.2, 8.1, 8.2 | window ≤ exp(M^σ/4) at scales m₀, M₀, M₄; every phase is allowed |
| Lemma 4.4 (i) | 8.1, 8.2 | \|E\| ≥ 𝔬; M^{1/ε_a} ≤ L |
| Lemma 4.4 (ii) | 7.2, Step 1 | (4.2) from t ∈ 𝒯, \|j−j₀\| ≤ 5N |
| Lemmas 5.1–5.3 | 6.7 | u_*, u_m ≤ ρ/64; 𝗇 = 2𝗋 ≥ 1 |
| [V1, (5.1)–(5.3), Lemma 5.2, (6.1)] | throughout | potentials compared on the right windows |
| [V1, Lemma 6.2] | 7.2, 8.1 | short intervals: see Section 5 |
| [V1, Lemmas 6.3, 6.4] | 7.1, 7.2, 8.1 | ε₁ = 6ε < c₃/2 |
| [V1, 9.2] | 8.5 | exponent p = 2 |

## 11. What was not checked

1. Sections 2, 3 and 9 as such, and the proofs in Section 4 beyond what the interface needs. They belong to audit A.
2. The quoted one-particle theorems (Avila–Jitomirskaya, Leguil–You–Zhao–Zhou, Ge–You–Zhou) and the proof of BK, Theorem 5.1.
3. RESULT-GENERAL-V.md, which Remark (0) mentions; it is not in the audited folder.
4. The version of P413 that the author compared with; it is not available.
5. The journal version of Chulaevsky's paper (I read parts of arXiv v1: abstract, introduction, assumptions, Theorems 5.1 and 5.2) and Gaume's paper beyond the abstract.
6. The statements in Section 10 about who found what first in P411 and P413.

I did not look at any report of the author's helpers or at the author's list of corrections before this text was finished.

## 12. Addendum, written after the text above was finished

The text above was frozen at 12:36 UTC on 30 December 2026 (sha256 3b262bf4…3dc4). Only after that did I read the author's list of corrections and the internal reports on Sections 5–8 and 10. I have not read anything of audit A. **No verdict changes.**

1. The author's present file is identical with the audited one. The list of corrections has one item, and it is Finding 1.
2. The internal reports on earlier drafts found no gap in Sections 6–8. I compared their lists of problems with the audited text: their points for these sections are repaired there.
3. The internal reports on the text for general potentials go through the same arguments and also found no gap. One of their remarks applies here too. It is not from me:
   *6.6 (optional).* The formula |F(u₁)| = |det 𝖲₁(u₁)| uses that T̂(u₁) is invertible. For |E| ≥ e^{−K} this is not said. It is true by (a) of 6.4, because u₁ ≥ ρ/32 > ρ/64 ≥ u_\*.
   *Text to add:* "T̂(u₁) is invertible by (6.10), (6.11), because u₁ ≥ ρ/32 is larger than u_\* and u_m."
4. I did not find Findings 2–5 in these reports. (Three of them criticized other quantifiers in the same passages; those were changed.)
5. P413 was changed again at 12:34 UTC (sha256 994fec4a…f707). Theorems 4 and 5 and the reference to 8.1–8.6 are as described in Finding 5; only date and hash have to be replaced.
6. The author has a later text, `RESULT-ALL-ENERGIES-GENERAL-V.md` (11:44 UTC, not part of this audit; I read only its summary and its main theorem). It claims the result for more general potentials at fixed coupling. If the audited text is revised, item 4 of "Not settled" should mention it.
7. I then read Sections 1 and 3–8 of the audited text once more from beginning to end. Nothing new was found.
