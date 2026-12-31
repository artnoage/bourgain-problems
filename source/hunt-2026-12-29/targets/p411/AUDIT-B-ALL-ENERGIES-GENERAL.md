*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first form of `NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md`; the findings R1 and R2 are carried out there. In the report V1 is `RESULT.md`, V2 is `NOTE-GENERAL-POTENTIALS.md`, AE is `NOTE-ALL-ENERGIES.md`, and S is a supplement to V2 whose content is now part of `NOTE-GENERAL-POTENTIALS-2.md`. sha256 of the original report: b113b6acdaab5d89c74d2ca306999361885e1c324f78b1c5741e787de493d0a6.*

# Audit B: Sections 5–8 of "localization at all energies, general potentials of acceleration one"

Date: 30 December 2026.

**Object.** The first form of `NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md`, 148259 bytes, sha256 f40e9ed7b201ba67e98292dd901cf71678e736cb46391ab98872094167ddafdd (checked).
**My part.** Sections 5–8: statement (L)_M, counts, initial scales, crossing lemma, induction, elimination of the energy, localization, dynamical localization, i.e. the proofs of Theorem 1 and Corollary 2.
**Names.** V1, V2, S, AE as in the object. "(6.7)" etc. without a name refers to the object. The star in s_∗, t_∗, u_∗, y_∗ is the asterisk of the object.

**What I read.** Object: Sections 0, 1 and 5–8 seven times line by line, Sections 2–4 for the interface, Sections 9, 10 once. AE: completely, Sections 4–8 at least twice. V2: Sections 1–19 (Sections 5–9 with all proofs, the lemmas 6.1–6.4 four times). V1: Section 6 and the Appendix. The corrections file of AE. Bourgain–Kachkovskiy, arXiv:1811.09692v2, Theorem 5.1 and Remark 5.2 with proof (from arxiv.org). I did not look for other reports.

---

## 1. Verdict

**Sections 5–8 as a whole: VALID.**

I found no mathematical error, no gap, no constant that is used before it is chosen or that depends on something forbidden, and no unstated genericity or smallness assumption. There is one inaccurate explanatory remark inside my part (R1) and one inaccurate motivating sentence in Section 0, outside my part (R2). Neither is used in a proof.

The verdict is relative to the *statements* of Proposition 3.4 and Lemmas 4.2–4.4 (their proofs belong to the other referee) and to (Q5) = BK Theorem 5.1. The lemmas quoted from V2, Sections 5–9, and from AE (5.1, 5.2, 5.3, 7.1) I re-derived myself.

| Item | Verdict |
|---|---|
| Setting of Section 5, (5.1)–(5.5) | VALID |
| Lemma 5.1 (free sites) | VALID |
| Lemma 5.2 (initial scales) | VALID |
| Lemma 5.3 (strip sites at every phase) | VALID (wording R1) |
| Lemma 5.4 (free sites at a given phase) | VALID |
| Remark on the constants after Lemma 5.4 | VALID |
| Proposition 6.1 (crossing lemma), with 6.0–6.7 | VALID |
| AE Lemmas 5.1, 5.2, 5.3, 7.1 as quoted | VALID |
| (7.1), (7.2), Proposition 7.1 (induction) | VALID |
| Lemma 7.2 (closed sets, statement (0)) | VALID |
| Proposition 8.1 (elimination of the energy) | VALID |
| 8.2 (decay if d is not small), 8.3 (small d), 8.4 (uniform statement) | VALID |
| Theorem 1 (0) | VALID |
| Theorem 1 (a) | VALID |
| Theorem 1 (b) | VALID |
| Theorem 1 (c) | VALID |
| Theorem 1 (d), (1.6) and (1.7) | VALID |
| Corollary 2 (i), (ii) | VALID |
| **Sections 5–8 as a whole** | **VALID** |

---

## 2. Findings

**R1 (cosmetic). Section 5, proof of Lemma 5.3, last bracket.**
Text: "[Υ depends only on C_int, since γ₃ < 1.]" This is not literally true: Υ = 4+⌈20(1+γ₃)C_int⌉ depends also on i through γ₃ = 1/i. What is needed, and true, is a bound by C_int.
Corrected text: "[Υ ≤ 5+40C_int, since γ₃ < 1.]"
Consequence: none. The number of sites is ≤ C·M^{C_int+7}, so C_s = C_int+8 works for M ≥ C in any case, and C_s depends only on C_int, as (7.1) and the last lines of 8.6 need.

**R2 (cosmetic, outside my part). Section 0, "Result".**
Text: "all products of one-particle eigenfunctions with centres on this line have energies in (E₀−δ,E₀+δ)". Two different eigenfunctions of the same one-particle operator can have the same centre (point of maximal modulus). Then the product of two non-corresponding ones has its centre on the line too, but its energy is E₀+e_a−e_b with e_a ≠ e_b, and this need not be close to E₀.
Corrected text: "all products of *corresponding* eigenfunctions (those that are translates, resp. reflections, of each other up to a small change of the phase) have energies in …".
Consequence: none; the sentence is motivation only.

The correction A1 to AE (Weyl's bound for the branches only for real ω, ω′) is already contained in the audited text (8.1, Step 1).

---

## 3. Line-by-line record

### 3.1 Section 5

**Setting.** (R): ‖2z−c_r+jω‖ = ‖φ̂−c_r+(j−p₀)ω‖ ≥ c₀(2+|j|)^{−1.01} ≥ (c₀/3)(1+|j|)^{−1.01} because 2^{1.01} < 3. So m₁ is a function of v, ω, c₀ by the condition (R) in 4.1.
**(5.1).** (Υ−3)M/C_int ≥ 20(1+γ₃)M+M/C_int, and C_int·e^{−M/C_int} ≤ 1 for M ≥ C. On Q_M(n), n free, |𝗎| > (Υ−2)M.
**(5.2).** For the minimizer g for W′: ‖g‖ ≤ e^{γ_MM+M^b}𝒥′^{1/2}, so the change is ≤ e^{−20(1+γ₃)M+γ_MM+M^b}𝒥′^{1/2} ≤ 2e^{−10(1+γ₃)M}𝒥′^{1/2}.
**(5.3).** (½+½e^{M^b−γ₃M})²+¼ ≤ 9/16+1/4 < 1. Nothing about the free operator is used.
**(5.4).** Signs checked for both τ.

**Lemma 5.1.** (F)_M at the base point (n₁ω,φ̂+n₂ω), e = (1,τ), 𝔬 = exp(−M^{ϱ₀}), the smallest admissible value. A relation with t occurs only for τ = −1; it holds on a set of measure ≤ 2(4M+1)𝔬 ≤ 10M𝔬 ≤ exp(−M^{σ₀}), since ϱ₀ = 2σ₀. The relations without t are x+y−c_r in (R) and x−y in (N+); their left sides are ≥ c₀(1+exp(M^{σ₀})+2M)^{−1.01} > exp(−M^{2σ₀}). In (N−) there is no relation without t. This is why (N−) needs no condition on φ̂ in Section 5.

**Lemma 5.2.** Immediate from Lemma 5.1 and (5.3), 2exp(−M^{σ₀}) ≤ exp(−M^σ).

**Lemma 5.3.** With δ′ = 𝗎(n): n₂ = τ(n₁−δ′), and 𝒥 depends on n only through δ′, w and t+n₁ω. *Patterns:* for fixed W the radius R′ = min(R″,R) is fixed; the map (m₁,m₂) → (m₁,τm₂) preserves Q_M(0) and carries the truncation in 𝗎 into the truncation U_{R′}; so (1.4) gives ≤ (2M+2R+1)^{C_int}, and the two levels α, β have ≤ (4M+3)² positions relative to 𝗐(n)+[−2M,2M]. *Arcs:* J^{pol} > a is one inequality for a real trigonometric polynomial of degree ≤ CM⁴. 𝒢 is contained in the bad set of (L)_M, hence each arc is shorter than exp(−M^σ). Two sites with the same (δ′,w) have 𝗐(n)−𝗐(n′) = 2(n₁−n₁′) ≠ 0, so 0 < |n₁−n₁′| ≤ exp(M^σ/4), and DC(c) excludes that they lie in one arc. The statement holds for *every* t and d; this is used later at the fixed t = t_∗.

**Lemma 5.4.** (ii) (5.6) becomes weaker if 𝔬 decreases, so 𝔬 = 2exp(−M^{ϱ₀}) may be taken. 𝒜 is closed, semialgebraic, of degree ≤ CM⁵ (for each |j| ≤ 2M only boundedly many integers l matter). A segment in 𝒜 of parameter length t₀ lies in {𝒥_{M,γ₃} > ¼e^{−2γ₃M}} by (5.3), and (|d| ≥ 𝔬/2 or outside 𝔉_M(𝔬/2)); (F)\_M with 𝔬/2 ≥ exp(−M^{ϱ₀}) gives t₀ ≤ exp(−M^{σ₀}). So segments are shorter than min_{1≤|k|≤2L}‖kω‖ for L ≤ exp(M^{σ₀}/4), the hypothesis of (Q5). The range |j−𝗐(x)| ≤ 2L+2M in (5.6) is exactly what is needed: |𝗐(n)−𝗐(x)| ≤ 2L, |j| ≤ 2M. The relation without t is ≥ c₀(1+|𝗎(x)|+2L+2M)^{−1.01} ≥ 𝔬. CM^{C′}L^{0.78} ≤ ½L^{0.8} for L ≥ M^{1/ε_a} with ε_a = 0.02/(C′+1), M ≥ 2C; C′ is absolute because the number of polynomials and the degrees are powers of M with absolute exponents. (i) is the same without the second family.

**Remark on the constants.** Correct. I checked each proof: only v, C_int, i, the constant c of DC(c), the starting point of (F)_M and c₀ enter.

### 3.2 Section 6

**6.0.** (6.1): see 3.4. log 𝖰 ≤ C(log N)^{1/κ} ≤ m₀^{1/2}/C, the constants depending on m₁ (allowed).

**6.1.** t_∗ = ½(φ̂−pω+l), z−p′ω−t_∗ = ½(i₀−l) ∈ Z. y_∗ = φ̂−t_∗ = t_∗+pω−l. So ψ_a(n) = ψ_a^z(n−p′) and φ_a(n) = ψ_a(n+p) are eigenfunctions of h(t_∗), h(y_∗) with the *same* eigenvalue e_a, for every v. No symmetry of v is used. The four possible z do not depend on p, so all constants are uniform in p and t_∗. (6.2), (6.3): Lemma 4.3 with 2k in place of k, C₂₃ ≥ 100.
(6.4): for ⟨a⟩ > k, R = |x₁−p′−n_a| ≥ ⟨a⟩/2−1 ≥ 100𝗅(⟨a⟩) by (4.3), then (4.2) and a dyadic sum with Lemma 4.3 (b). For u supported in the box: ‖(1−P)u‖² ≤ (k+2)e^{−γk/10}‖u‖² ≤ e^{−2γk/25}‖u‖².
W_k ∈ 𝒲 (truncations of truncations are in 𝒲), and W_k = W on the box |n₁−p/2|, |n₂+p/2| ≤ ΥN, because 2ΥN ≤ k/4.

**6.2.** P(H₀−d)(1−P) = 0, the rest of the off-diagonal part is bounded; correct.

**6.3.** (n₁−p′−n_a)+(n₂+p′+p₀−n_a)−(n₁+n₂) = p₀−2n_a gives the triangle inequality in the text. With each exponential split into halves: ‖W_kΦ_a‖ ≤ C𝖰²e^{−2c₄⟨a⟩}. Sum over ≤ 9k labels: (6.5) for C₁₁ large.
(6.6): Lemma 5.3 at t = t_∗, d = 0, j = p; all sites of supp W_k satisfy |𝗐−p| ≤ k/4 ≤ exp(m₀^σ/4). H(0)u = A_cu+P_fW_ku+(1−P)W_ku; [V2, (6.1)] gives |u(n)| ≤ 5e^{−m₀^b}‖u‖ at fairly good strip sites (needs γ_{m₀}m₀ ≥ m₀^b, true for N ≥ C(i)); u is orthogonal to all flat modes of 𝖥_c, so ‖H₀u‖ ≥ 𝖰^{−1}‖u‖. Hence u = 0. The number of labels with ⟨a⟩ ≤ K₀ is ≤ 8(K₀+100𝗅(2k)) ≤ 9K₀.

**6.4.** *(6.7), the flat block.* ⟨Φ_a,(𝖵¹⊗1)Φ_{a′}⟩ = ⟨ψ_a,𝖵¹ψ_{a′}⟩⟨φ_a,φ_{a′}⟩ = 0 and ⟨Φ_a,(1⊗𝖵²)Φ_{a′}⟩ = ⟨ψ_a,ψ_{a′}⟩⟨φ_a,𝖵²φ_{a′}⟩ = 0 for a ≠ a′: only orthonormality is used. The diagonal entry is Σ_n(v(t_∗+nω+s/2)−v(t_∗+nω−s/2))ψ_a(n)², odd in s, = sg_a+O(|s|³) with the constant sup|v‴|/24 on a smaller strip.
*(6.8).* ‖D₃‖ ≤ C|s|³, ‖P_fW_kP_f‖ ≤ q, ‖X(B−d)^{−1}X^⊤‖ ≤ (q+C|s|)²·2/η₀. Correct, with C₁₃ independent of k, 𝗋, K₀.
*(a).* |sg_a−d| ≥ ¾|s|g_min, ‖ℛ‖ ≤ ¼|s|g_min. Correct.
*(b).* s_∗ ≤ ρ(η₀/C₁₄)^{1/2} ≤ ρ/64, |d|/s_∗ ≤ (C₁₄/η₀)^{1/2}ρ ≤ g_min/4, q ≤ s_∗² since s_∗² ≥ η₀e^{−K}/C₁₄. (6.12): 4·(13/4)·C₁₃/C₁₄ = 1/4. So ς𝖬′ ≥ ¾|d|/s². For non-real s the shorter arc has length ≤ (π/2)·2|y|, contribution ≤ (π/8)|d||y|/|s|² < ½|d||y|/|s|². Correct. (Second proof in Section 7 below.)

**6.5.** Bad set in s: ≤ 2Ck²exp(−M̃^σ) ≤ 2Ck²exp(−m₀²) < ρ/1000, the interval [ρ/32,ρ/16] is longer. The first block is s₁diag(g_a)−d+O(ρ³), modulus ≥ ρg_min/32−ρ²−Cρ³; the second-order correction from the other modes is O(ρ²𝖰) ≪ ρg_min. The contradiction needs M̃ ≫ m₀, true as M̃ ≥ m₀^{2/σ}. Here all flat modes ⟨a⟩ ≤ k are used, not only the far ones; (6.7) holds for all of them, as the text says.

**6.6.** F = det 𝖲₁, 𝖲₁^{−1} = P₁T^{−1}P₁; (6.13)–(6.15) correct; s₁ ≥ ρ/32 is in the region where (a) applies in both cases. (6.16): 0 ≤ n_T−n_T̂ ≤ 𝗋; n_T̂ is monotone on each side of 0; the zeros of f in J are at least |n_T(β)−n_T(α)| many by the analytic eigenvalue branches (Rellich); defect 𝗋 on each side, 2𝗋 in total. If J touches ±s_∗, the slightly larger J′ leaves [−s_∗,s_∗], but there are no zeros of g there and n_T̂ is constant. Correct.

**6.7.** *|d| ≥ e^{−K}:* for |s| ≤ min(s_∗,|d|/(4g_max)): ‖ℛ‖ ≤ (C₁₃/η₀)·2s_∗² = |d|/26. For the middle range the ordered eigenvalues of ς𝖬 increase at the rate ≥ C₁₄/(2η₀) ≥ 1 (Weyl's monotonicity), so the exceptional set is ≤ 2·9k·2e^{−K} = 36ke^{−K}. *|d| < e^{−K}:* (a) with s₀ = s_m/2 needs e^{−K} ≤ e^{−K/4}g_min/8, true; log(ρ/s_m) ≤ K. The transition at |d| ≈ e^{−K} is covered by both cases. *Exponents:* K²Ξ ≤ CN^{6σ}(N^{0.01}+N^{3σ})² ≤ N^{0.025}. Exceptional measure ≤ e^{−K/5} = exp(−N^{3σ}/5) ≤ exp(−N^{2σ}). 𝗋 = 0 is trivial. Correct.

### 3.3 The quoted function lemmas and the two-window lemma

**AE Lemma 5.1** (Cartan): Jensen in D(z₁,7/8): ≤ 13Ξ zeros in D(z₁,3/4); Harnack ratio (3/4+1/4)/(3/4−1/4) = 2; Hölder for |P|^{−1/(2m)}. Works for complex z₁.
**AE Lemma 5.2** (quotients with bounded defect): Hall's condition: a component J of the union contains ≥ i₊−i₋+1+n′ zeros of g, hence ≥ i₊−i₋+2 zeros of f. Residues positive with sum ≤ 2u_∗; Boole's identity; 192^{−n′} ≥ e^{−6n′}; 30(Ξ+6n′)+2n′ ≤ 200(Ξ+n′). Degenerate cases by Fatou. Hypotheses satisfied with u_∗ = s_∗, 𝗇 = 2𝗋 ≥ 2.
**AE Lemma 5.3** (annulus): three circles, chain of ≤ 52 discs, Lemma 5.1 on intervals r·[15/16,17/16], ratio 17/16. Hypotheses satisfied with u_m = s_m.
**AE Lemma 7.1:** γ_M−β′ ≥ ¼γ₃M^{−ϖ} for M ∈ {m₀,M₁}; loss M₁/l₀ ≤ CN^{0.03−c₃}, c₃−0.03 > ϖ; γ′−γ_N ≥ cN^{−0.03ϖ}; then [V2, Lemma 6.4]. The lemmas 6.3, 6.4 of V1 and V2 are the same.

### 3.4 Section 7

**(7.1), (7.2), (6.1).** Checked by hand and in exact rational arithmetic for i ∈ {10³, 1001, 5·10³, 10⁶}, C_int ∈ {3, 10, 60, 10³}, ε_a ∈ {1/4, 1/50, 10^{−4}}: ε₂/ε_a ≤ 3/40 < c₃; ε₂C_s ≤ 3/50 < (4/5)c₃; 2ε₂/σ ≤ 6σ/50 < c₃/25; ε₂ϱ₀ = 3ε > ε; 0.03σ₀ = 3σ; 2ε ≤ 3σ.

**Order of the constants.** i → γ₃, ϱ₀, σ₀, σ, Υ → C_s (from C_int), ε_a (absolute) → ε, ε₂ → c₀ or m₁ → all bounds "M ≥ C", "N ≥ C" → M₂ → size of U. No circle. None of the constants depends on U, W, d, t, p, x₀ or on the scale.

**Proposition 7.1.** Initial scales M₂ ≤ M ≤ M₂^{2/ε}; for N > M₂^{2/ε}: m₀ ≥ N^ε > M₂², M̃ < N. So (L) is known at the three scales used, for *all* W ∈ 𝒲 (including the W_k of Section 6, which depends on N and p).
*Step 1.* |j−𝗐(y)| ≤ 2L+2M₀ ⇒ |j−j₀| ≤ 2N+2M₀ ≤ 5N. (7.3): M₀^{C_s}+½L^{4/5} ≤ L^{4/5}. (7.4): 2(2N+1)²exp(−M₀²) < e^{−4γ₃M₀}. Complement of 𝒯: 2(10N+1) ≤ 22N arcs; centres for the same j differ by ½, for different j by ≥ ½‖(j−j′)ω‖. [V2, Lemma 6.2] on intervals shorter than 1: its proof uses only |I| ≤ 2 and |I∩[s₀−r/8,s₀+r/8]| ≥ r/8, which holds if |I| ≥ r/8. Correct. 0.04+0.8+0.04 < 0.9. ≤ 9N³ squares. c₃/25 > 2σ.
*Step 2.* p := j with ‖2t−φ̂+jω‖ < 𝔬, s := the signed distance, |s| < ρ². (D2): |n₁−p/2| ≤ (Υ+9)N/2 ≤ ΥN since Υ ≥ 9; N^{0.03} ≤ l₀^{0.9}. (D1′): items 1–4 cover Q_N(x₀). Item 2: phases z+q₁ω+s/2, z+q₂ω−s/2 with q₁ = n₁−p′, q₂ = n₂+p′+p₀, q₁−q₂ = n₁−n₂−p; |d| < ρ² ≤ ½𝖰^{−1}; |s|/2 ≤ e^{−5γ₃m₀}; so Lemma 4.4 applies. Item 3: Lemma 5.1 at the scale M₁, measure ≤ CNm₀exp(−N^{3σ}). Item 4: ≤ Cm₀M₁. Total ≤ N^{0.01}+CN^{0.04} ≤ N^{4/5}. Sum over ≤ 22N pairs (p,t_∗). Correct.

**Lemma 7.2.** 𝒥 is continuous in (ω,φ,t), so the bad sets are open and the measure of their sections is lower semicontinuous; 𝔉_M(𝔬) is closed as a set of (ω,x,y); so all conditions are closed. {𝗆 ≤ 𝗊} is a finite union of closed sets, and equality uses the monotonicity in 𝗊. (0): i = i(ω), Proposition 3.4, Proposition 7.1; 𝗊 ≥ max(i, 1/c, log(1/c₀), M_∗, M₂, 2γ₃M₂^{2/ε}) suffices, which depends on φ only through c₀ in (R), (N+). In (N−) all four z = ½(𝖼−φ−p₀ω+i₀) lie in ∪𝒯(m₁) for a.e. φ. The reduction of (R), τ = +1 to τ = −1 (𝖼 → c_r−𝖼) does not change φ₀. Correct.

### 3.5 Section 8

**8.0.** Uniformity over 𝒦_𝗊^{(i)}: Section 8 uses only (F)_M, (L)_M for M ≥ 𝗊, DC(1/𝗊), c₀ = e^{−𝗊}, Lemmas 5.1, 5.3, 5.4 (i) and the tools of V2. It never uses Section 4, Section 6, ω ∈ 𝔄_♯(v) or m₁. So all constants are uniform.
**(8.1), (8.2).** σC₄ = σ²/(4ε₂) ≥ 50/12 > 4. M̃ ≤ C(log 𝖶)^{1/2}. K₁σϱ₀/4 = 5/σ. Correct.

**Proposition 8.1.** *Step 1:* for one pair (N′,y) the discriminant has ≤ 4N³(2N+1)⁴ zeros in C∖{0} (sites satisfy |n_i| ≤ 2N); CN³ pairs; |𝒵_N| ≤ CN^{10}/𝖶. The product of the different irreducible factors has a discriminant ≢ 0. *Step 2:* the frozen operator has the frequency ω₀ ∈ Ω, and in Case A its phase difference is exactly φ̂, because |𝖾₂−τ𝖾₁| ≤ ΥM/𝖶 is moved into the error CM/𝖶. (W1), (W2) are needed only for the frozen operator at the fixed energy d₀, |d₀| ≥ 5δ′/8 ≥ 𝔬; so no resonance has to be excluded in Lemma 5.4 (i) and (F)_{M̃}. In Case A the vector (𝖾₁,τ𝖾₁) has entries in [1/5,5]; after division of I and rescaling it is admissible in (F). Holomorphy: |Im(n_is/𝖶)| ≤ 5h₁ < 6h₁. *Step 3:* |e(ω)−e(ω₀)| ≤ CN/𝖶 < δ′/8; CN⁵𝖶²·𝖶^{−1}exp(−(log 𝖶)³) per interval, 𝖶 intervals. Correct, for (I) and for (II).

**8.2.** ≤ N^{4/5} bad sites, > N^{1−ε₂}/50 disjoint annuli; four steps stay within 3M₄+4 ≤ 5M₄; −1.5γ₃+0.25γ₃ < −γ₃; |e| ≥ 3δ′\_N/4; the point y may be anywhere in Q_N(0), because 𝐁_N contains all boxes Q_{N′}(y). Exponent γ₃/8 > γ₃/10. Correct.
**8.3.** Goodness at d = 0 for all sites of Q_{4N}(0) if t ∉ T_N, then perturbation |d| ≤ δ′\_N ≤ ¼exp(−γ_{M′}M′−M′^b), as 2/σ < 5/σ. Correct.
**8.4.** Both sets in F_{𝗊,i} are Borel (projection of a σ-compact set along a compact e-range; relatively open set). For every fixed φ the first part has null ω-sections (for each t), the second has null t-sections (for each ω); Fubini for both. 𝖶_{j+1} ≤ 4𝖶_j for large j. N₀ depends on (ω,φ,t), p, not on d, ψ, y; this uniformity is needed in 8.6. Correct.
**8.5.** (∗): correct ([V2, 9.2] re-derived). (a): case (I), null sets indexed by the countable set of (𝗊,i,l); rate γ₃/20 = 1/(20i) ≥ 1/(20𝗆). (b): 8.3 with d = 0 for fixed (ω,φ), a.e. t; no exceptional set of ω. (c): (∗∗), then Fubini at fixed φ and in (ω,φ,t). Correct.
**8.6.** #𝖩_N ≤ 2(𝖶_N+1)² by the trace; (8.6) is uniform in f, so the supremum may stand inside the sum. (1.6): N^{ε₂} ≥ exp(ε₂(½log|m|)^{1/K₁}). (1.7): case (I), N ≥ (|m|/2)^{1/100}, c₁₈ = ε₂/200; ε₂ = 3min{σ²/50,ε_a/40,1/(50C_s)} is non-increasing in i, so c₁₈ can be taken as a function of C_int and 𝗆. Correct.
**8.7.** (i): the closed sets {𝗆 ≤ 𝗊} increase to a set of full measure in [0,1]². (ii): A_{𝗊,c} is Borel, |A_{𝗊,c}| → 1 because (0) is uniform on {𝖽 ≥ c}; {ω : 𝖽(ω,φ) < c} has measure ≤ C′c uniformly for ‖φ−φ₀‖ ≥ η ≥ c. So ε_η does not depend on φ. Correct.

---

## 4. Interface

For each statement: where it is used, and whether its hypotheses hold there.

- **(F)_M, Prop. 3.4.** Used in Lemmas 5.1, 5.4 and in Prop. 8.1 (W2). Hypotheses: exp(−M^{ϱ₀}) ≤ 𝔬 ≤ 1; ¼ ≤ max|e_i| ≤ 4 (after rescaling in 8.1); |d| ≤ D_max. Satisfied.
- **(3.8), i ≥ i(ω).** Used only through (F)_M; in Section 8 i ≥ 10³ is enough.
- **4.1, the sets 𝒯(m₁).** Used in the setting of Section 5, in 6.1, in item 2 of 7.2 and in Lemma 7.2. Needed: z ∈ 𝒯(m₁) for four fixed z. Satisfied.
- **Lemma 4.2 (b), (4.2), (4.3).** Used in (6.4) with m = 𝗅(⟨a⟩), only at distances ≥ 100m. Satisfied.
- **Lemma 4.3 (a), (c), (d).** Used in (6.2), (6.3) with 2k in place of k. Satisfied.
- **Lemma 4.3 (b).** Used for the numbers of labels, with n = 0 and ℓ = k, K₀ or dyadic values; for the dyadic values with the constant 𝗅(·) of the scale 2^{j+1}k. Satisfied.
- **Lemma 4.4.** Used in item 2 of 7.2 with x = z, M = m₀, k = 10ΥN. Hypotheses: 𝗅(k) ≤ m₀^{1/2}, |q_i|+m₀ ≤ k, |q₁−q₂| > m₀, |d| ≤ ½𝖰^{−1}, |s|/2 ≤ e^{−5γ₃m₀}. Satisfied.
- **[V2, (5.1)–(5.4), Lemmas 5.2, 6.1–6.4, (6.1), 9.2].** Used everywhere, for Δ₁−Δ₂+V by conjugation with (−1)^{n₂}, which changes neither 𝒥 nor |ψ|. Correct.
- **(Q5) = BK Theorem 5.1, Remark 5.2.** Used in Lemma 5.4. Hypotheses: 𝒜 closed and semialgebraic, segments in 𝒜 shorter than min{‖jω‖ : 1 ≤ |j| ≤ 2L}, DC with exponent 1.01 (δ₀ = 0.01). Satisfied. The quotation agrees with arXiv v2 (dependence (1+c^{−10}), exponent 3/4+3δ₀). The argument for step (4) of their proof in the Appendix of V1 is complete.

Everything is used exactly as stated. I also read the proofs of 4.2–4.4 and noticed no error there, but they are not part of my verdict.

---

## 5. Item (a): where AE uses v = 2λcos2πx in its Sections 4, 6–8, and what replaces it

I made this list by going through AE, Sections 4 and 6–8, line by line. It is longer than 1.7 of the object, which names only the four essential places. Every replacement is proved.

1. AE condition (Φ), resonance only at θ₁±θ₂ ≡ ½+jω → the cases (R), (N+), (N−) and the sets 𝔉_M(𝔬) of 3.4.
2. H_t^W with both signs + → 𝖪_t^W by the unitary map V in 1.4; strips and antidiagonals → 𝗎, 𝗐. (1.8) re-derived, both signs of τ.
3. AE (2.6), AE Lemma 4.1 (both relations with explicit ½) → (5.4), Lemma 5.1.
4. AE Lemma 4.3 (J is a quotient of trigonometric polynomials of degree 2(2M+1)²) → partial sums (5.5), degree CM⁴.
5. AE Lemma 4.4 (Taylor polynomials of cos, sin) → method of [V2, Lemma 7.1].
6. AE 6.1: explicit eigenfunctions ψ_a at *every* non-resonant phase, κ_a, AE (6.2) → Section 4, φ_a = ψ_a(·+p).
7. AE (6.3), reflection h(φ+t_∗+s/2)𝖱 = −𝖱h(t_∗−s/2) (uses cos(½−x) = −cos x) → translation y_∗ ≡ t_∗+pω in 6.1. The sign is now in 𝖪.
8. AE (3.5), (6.8), addition theorem, D = (sin(πs)/π)·diag(g_a) exactly → (6.7), D = s·diag(g_a)+O(|s|³), diagonal by orthogonality. The cubic term is absorbed in ℛ because |s|³ ≤ |s|²/η₀.
9. Variable u = sin(πs)/π in AE 6.4–6.7 → s itself.
10. AE (6.4), spacing from the label formula and the lower bound for ℰ′ → (6.3), Lemma 4.3 (c).
11. AE Lemma 3.3, slopes ≥ k₊^{−C} → Lemma 4.3 (d), slopes ≥ 1/𝖰 with log 𝖰 ≤ C(log N)^{1/κ}. The weaker bound is enough, because only 𝖰 ≤ exp(m₀^{1/2}) is used.
12. Centres a−p/2, one mode per site, 2k+1 and 2K₀+1 modes → ⟨a⟩ = |n_a|, 9k and 9K₀ modes by Lemma 4.3 (b).
13. AE (6.5), completeness and tails with explicit constants → (6.4).
14. AE 6.5, first block exactly u₁diag(g_a)−E → first block +O(ρ³).
15. |g_a| ≤ 4πλ, bound |E|/(16πλ) → g_max = 1+sup|v′|, |d|/(4g_max).
16. AE Lemma 2.2 in item 2 of (D1′) → Lemma 4.4.
17. AE condition M ≥ C𝔡^{C′}, explicit bound for M₂ → dependence on c₀ or m₁ only; the explicit bound for 𝗆 is given up, as Theorem 1 says.
18. AE 8.1: box entries are Laurent polynomials of degree N in e^{2πiω} (4N(2N+1)⁴ zeros) → truncated ṽ, ≤ CN⁷ zeros; |v−ṽ| ≤ Ce^{−cN²} enters 8.2.
19. AE 8.1: entire potentials, s ∈ D(s₀,1) → strip |Im z| < 6h₁, s ∈ D(s₀,h₁).
20. Direction (1,1) → (1,τ).
21. Exponent 1/5 in 𝔬 and δ′, K₁ = 100/σ² → ϱ₀, K₁ = 20/(σ²ϱ₀).
22. E_max = 4λ+5 → D_max = 2sup|v|+5; ‖𝖪‖ < D_max−½.
23. One parameter set 𝒦_𝗊 (γ₃ from λ) → sets 𝒦_𝗊^{(i)}, 10³ ≤ i ≤ 𝗊, because γ₃, ϱ₀, σ₀ now depend on ω.
24. γ₃ = (log λ)/200 → γ₃ = 1/i. AE Lemma 7.1 uses only 0 < γ₃ ≤ 1.

No further use of the cosine was found; in particular AE Lemmas 5.1–5.3 and 7.1 do not contain the potential.

---

## 6. Items (b)–(e), short answers

(b) *Tail of U:* it enters only through (5.1) and (6.5). *Patterns:* see Lemma 5.3 in 3.1; the count is uniform over 𝒲. *Initial scale:* M₂ depends on ω through DC(c), M_∗(ω,i), i(ω) and Section 4, on θ₂−θ₁ only through c₀ (R, N+) or m₁ (N−).
(c) *Flat block:* 3.2. *Nonlinear part:* O(|s|³), diagonal. *Defect:* 𝗋 on each side, 2𝗋 in total. *Reference point:* the same s₁ serves both cases for d. *Number of resonant modes:* the number ≤ 9k of flat modes enters only as a factor k in (6.5) and in the measure 36ke^{−K}, never in an exponent; the exponents contain only 𝗋 ≤ m₀^{C_s}+9K₀. *Two sheets:* modes with g_a > 0 and g_a < 0 have their zeros on different sides of s = 0 (precise count in Section 7 below); the two solutions t_∗ and t_∗+½ for the same p are treated separately. *(N−):* only z ∈ 𝒯(m₁) is needed; nothing in Section 6 uses a symmetry.
(d) 3.4. The final scale is ∞: (L)_N holds for all N ≥ M₂, and the scales m₀, M₀, M̃ are powers of N with fixed exponents.
(e) *Away from E₀:* case (I), 𝖶 = N^{100}. *Near E₀:* case (II), δ′_N smaller than every power of N, matched with 8.3 by 2/σ < 5/σ. *Measure, Fubini, measurability, (1.6), (1.7), Corollary 2:* 3.5.

---

## 7. Own second derivation of the most critical step

The most critical step is 6.4 (b), 6.6, 6.7 for |d| ≥ e^{−K}: a bound for det T/det T̂ whose exponent contains 𝗋 but not the number n_f = dim 𝖥_f of far flat modes. Here is a derivation that avoids the estimate for non-real s and Hall's theorem. Let d > 0; for d < 0 replace 𝖲̂, G, d, ℛ by their negatives. I use only: 𝖲̂(s) = sG−d+ℛ(s) with ℛ = D₃+P_fW_kP_f−X(B−d)^{−1}X^⊤; g_min ≤ |g_a|; ‖(B−d)^{−1}‖ ≤ 2/η₀ for |s| ≤ 3ρ/2; ‖X‖ ≤ q+C|s|; ‖X′‖, ‖B′‖ ≤ C; ‖D₃‖ ≤ C|s|³, ‖D₃′‖ ≤ C|s|²; q = e^{−100K}; ρ, q ≪ every fixed power of η₀, g_min.

**Step 1 (monotonicity by differentiation).** For |s| ≤ ρ (≤ η₀) we get ‖ℛ‖ ≤ C(q+|s|²)/η₀ and ‖ℛ′‖ ≤ C(q+|s|)/η₀. Hence with a constant C_∗
 ‖(ℛ/s)′‖ ≤ ‖ℛ′‖/|s|+‖ℛ‖/|s|² ≤ C_∗(q+|s|²)/(η₀|s|²), ‖ℛ‖ ≤ C_∗(q+|s|²)/η₀.
Let s_∗² = η₀d/(8C_∗). Since d ≥ e^{−K}, q ≤ s_∗². So for real 0 < |s| ≤ s_∗ the matrix 𝖬 = 𝖲̂/s satisfies 𝖬′ ≥ d/s²−d/(4s²) > 0. As d ≤ ρ², s_∗ ≤ ρ/64 and d/s_∗ ≤ g_min/4; also ‖ℛ(s)‖ ≤ |s|g_min/4 for s_∗ ≤ |s| ≤ ρ.

**Step 2 (all zeros are real, by counting).** For s_∗ ≤ |s| ≤ ρ and 0 ≤ θ ≤ 1 the matrix sG−d+θℛ(s) is invertible, because |sg_a−d| ≥ ¾|s|g_min. So det 𝖲̂ has as many zeros in D(0,s_∗) as det(sG−d), namely n_f, and none in s_∗ ≤ |s| ≤ ρ. On the real line: for s ↓ 0, 𝖬(s) → −∞, since ‖ℛ(0)‖ ≤ d/4; at s = ±s_∗ the matrix 𝖬 differs from G by at most g_min/2, so it has the signature (n₊,n₋) of G; for s ↑ 0, 𝖬(s) → +∞. As 𝖬 is strictly increasing on (0,s_∗] and on [−s_∗,0), exactly n₊ eigenvalue branches cross 0 in (0,s_∗) and exactly n₋ in (−s_∗,0), each with positive speed. Since n₊+n₋ = n_f, these are all zeros, with multiplicity. So all zeros of g = det T̂ in D(0,ρ) are real and lie in (−s_∗,s_∗)∖{0}; those with g_a > 0 are on the right, those with g_a < 0 on the left (this is the exact form of the "two sheets"). The number of negative eigenvalues of 𝖲̂ = s𝖬 increases from n₊ to n_f on (−s_∗,0) and decreases from n_f to n₋ on (0,s_∗).

**Step 3 (defect).** If g(s) ≠ 0, Haynsworth's formula for T with respect to 𝖥̂⊕𝖥₁ gives n_T(s) = n_T̂(s)+n₋(𝖲₁(s)) with an 𝗋×𝗋 matrix 𝖲₁, so 0 ≤ n_T−n_T̂ ≤ 𝗋. On one side of 0 n_T̂ is monotone, so between two points x < y with fg ≠ 0: #zeros of f ≥ |n_T(y)−n_T(x)| ≥ |n_T̂(y)−n_T̂(x)|−𝗋 = #zeros of g−𝗋. For intervals that contain 0 the defect is ≤ 𝗇 := 2𝗋.

**Step 4 (Lemma A).** *Let 0 < u_∗ ≤ ρ/64, K, Ξ ≥ 1, 𝗇 ≥ 1. Let f, g ≢ 0 be holomorphic in D(0,ρ), all zeros of g in D(0,ρ) in [−u_∗,u_∗], and #{zeros of f in J} ≥ #{zeros of g in J}−𝗇 for every compact interval J ⊂ [−u_∗,u_∗]. Let F = f/g, |F| ≤ e^Ξ for |u| = ρ/2, |F(u₁)| ≥ e^{−Ξ} for some u₁ with ρ/32 ≤ |u₁| ≤ ρ/16. Then |F(u)| ≥ exp(−30K(Ξ+6𝗇)−2K𝗇) for u ∈ [−ρ/16,ρ/16] outside a set of measure ≤ (1+𝗇/16)ρe^{−K}.*

Proof. Let ζ_i be the zeros of f in [−u_∗,u_∗] and π_i the zeros of g, with multiplicity, and D(x) = #{ζ_i ≤ x}−#{π_i ≤ x}. By assumption D(y)−D(x) ≥ −𝗇 for x < y. Let I(x) = max_{y≤x}D(y). I is a nondecreasing integer-valued step function, and E = I−D takes values in {0,…,𝗇}. So E = Σ_{j=1}^𝗇1_{A_j} with A_j = {E ≥ j}, and A_j is a finite union of disjoint maximal intervals [a,b), and possibly one interval [a,∞); all end points are in [−u_∗,u_∗]. Let x_i be the jump points of I with multiplicity. Comparing the jumps of D = I−Σ_j1_{A_j},

 ∏(u−ζ_i)/∏(u−π_i) = ∏(u−x_i)·∏_jR_j(u)^{−1}·∏_{unbounded}(u−a)^{−1}, R_j(u) = ∏_{[a,b)⊂A_j}(u−a)/(u−b).

Zeros and poles of R_j interlace, a₁ < b₁ < a₂ < b₂ < …. So R_j = 1+Σc_b/(u−b) and 1/R_j = 1−Σc′\_a/(u−a) with c_b, c′\_a > 0 and Σc_b = Σc′\_a = Σ(b−a) ≤ 2u_∗ (coefficient of 1/u at ∞).
Put G = F·∏_jR_j·∏_{unbounded}((u−a)/ρ). By the product formula G is holomorphic in D(0,ρ). For |u| = ρ/2: |R_j| ≤ 1+2u_∗/(ρ/2−u_∗) ≤ 2, so |G| ≤ 2^𝗇e^Ξ there and in D(0,ρ/2). At u₁: |1/R_j| ≤ 1+2u_∗/(ρ/64) ≤ 3 and |u₁−a|/ρ ≥ 1/64, so |G(u₁)| ≥ e^{−Ξ}192^{−𝗇} ≥ e^{−Ξ−6𝗇}. The Cartan-type lemma [AE, 5.1], applied to z ↦ G(ρz/2), gives |G| ≥ exp(−30K(Ξ+6𝗇)) on [−ρ/16,ρ/16] outside a set of measure ≤ ρe^{−K}. By Boole's identity |Σc_b/(u−b)| ≤ e^K, hence |R_j| ≤ 1+e^K ≤ e^{2K}, outside a set of measure ≤ 4u_∗e^{−K} ≤ ρe^{−K}/16 for each j. As |u−a| ≤ ρ, |F| ≥ |G|∏_j|R_j|^{−1}, which is the claim. ∎

**Step 5 (conclusion).** With Ξ = C(𝗋+1)(M̃+K) from 6.5 and (6.14), Lemma A gives |det 𝖲₁(s)| ≥ exp(−CKΞ) for |s| ≤ ρ/16 outside a set of measure ≤ (1+𝗋/8)ρe^{−K}. The bound for T̂(s)^{−1} at real s follows from Step 1 as in 6.7. This confirms 6.7 with slightly better constants. The number n_f appears nowhere in Steps 3 and 4.

*Remark (why the step cannot be shortened).* Cartan's lemma for f = det T alone gives an exponent proportional to dim 𝖥 ~ k², or to n_f ~ N after removing the non-flat modes, which is larger than N^{0.9} and useless for (D2). The quotient is really needed.

---

## 8. Item (f): attempts to break Theorem 1

1. **Exact resonance.** τ = +1, θ₂−θ₁+𝖼 = pω mod 1: ψ = 1[n₁−n₂ = p] is a bounded solution at E₀+u(p) for every θ₁. Here 𝖽_{φ₀} = 0, so 𝗆 = ∞ is allowed. The same for (R), τ = −1. No contradiction to (0).
2. **Phases close to a resonance.** Let ‖x−y+pω‖ = |s| be small, τ = +1. For a potential U that lives on the one diagonal n₁−n₂ = p, first-order perturbation theory on this line gives the one-dimensional operator s·diag(g_a)+u(p)·M, M_ab = Σ_nψ_a(n)²ψ_b(n)², M·1 = 1 (other diagonals add similar terms with shifted squares). So localization can be expected only if |u(p)| is not too large compared with |s|. Under the hypotheses this is so: |s| ≥ c₀(1+|p|)^{−1.01} and |u(p)| ≤ min(e^{−𝗆},C_int e^{−|p|/C_int}). Numerically (Section 9, t7) some states are spread over the whole box for u/s ≥ 3·10³ at λ = 4 and for u/s ≥ 10² at λ = 1.3; at smaller ratios all states are localized or much shorter than the box. So a bound for U that is uniform in θ₂−θ₁ seems impossible, and the theorem does not claim one. This is the most instructive attempt: it shows that the dependence of 𝗆 on φ is not an artefact.
3. **U on one diagonal**, U = η1[n₁ = n₂]: satisfies (1.3), (1.4) for |η| ≤ 1. Covered by item 2. For τ = −1, W lives on n₁+n₂ = 0 and meets each line n₁−n₂ = p in one point; this is the situation of Section 6 with q as small as one likes.
4. **U periodic along the diagonal**, U = η(−1)^{n₁}1[n₁ = n₂]: (1.4) holds. The effective operator is s·diag(g_a) plus a small quasi-periodic hopping. Localized in the tests. A U that is adapted to one given ω₀ (so that it compensates the slopes) would need |U| ≳ |s|, which is excluded by the size condition; also the exceptional ω-set may depend on U.
5. **Energies E₀+u(p).** For τ = +1 the energy of the line is shifted by u(p), but the modes on the line are not degenerate, because |s| is bounded below. For τ = −1, W decays along the flat line, so only finitely many flat modes are moved. In the proof these energies are d = u(p); for |d| < ρ² they belong to Section 6 with d ≠ 0, for |d| ≥ ρ² to Step 1 of Section 7. No energy is left out: 6.7 covers |d| ≥ e^{−K} and |d| < e^{−K}.
6. **(a) with E ≠ E₀ at an exact crossing.** τ = −1, θ₁+θ₂−𝖼 ∈ Z: for *every* ω the crossing p = 0 is exact and E₀ is an eigenvalue of infinite multiplicity for U = 0. (a) claims localization only for E ≠ E₀, and pure point spectrum including E₀; consistent, since ν_𝖪({0}) > 0 is allowed in (∗). (b)–(d) are claimed for a.e. t only.
7. **φ = 0 for equal particles** (Remark (3)): harmless, ‖½+jω‖ ≥ ½‖2jω‖.
8. **Quantifiers.** In (N−) and fixed φ it may happen that 𝗆(ω,φ) = ∞ for all ω; then (a)–(d) are empty for this φ. The theorem says so.

I found no contradiction to Theorem 1 or Corollary 2.

---

## 9. Numerics (illustration, not proof)

v(x) = 2λcos2πx+2μsin4πx (not reflection symmetric for μ ≠ 0), ω golden mean. Scripts in `checks/audit-b-all-energies-general`.

- t1: (1.8) on a box, τ = ±1: deviation ≤ 2·10^{−14}.
- t2: crossing block, λ = 4, μ = 0.9, 19 labels (dimension 361), several z, W, d = ±10^{−6}: off-diagonal part of the flat block 0; |D_aa−sg_a|/|s|³ bounded (≈ 170–180); all zeros of det T̂ in D(0,s_∗) are real, their number (6) equals n_f and the argument-principle count; inertia of T̂ monotone on each side of 0; 0 ≤ n_T−n_T̂ ≤ 𝗋 always, differences up to 12 with 𝗋 = 11–14 occur, so the defect is really of the order 𝗋.
- t3: AE Lemma 5.2: Hall's choice, positivity and sum of the residues, Boole's identity, random cases, 60 digits: ok.
- t4: product formula and positivity in Lemma A above: 4000 random configurations in exact rational arithmetic: ok.
- t5: τ = +1, s = 0.05, 0.005, 0.0005, U on one diagonal or periodic along it, η up to 100s: all modes on the line localized; for s = 0 the extended vector appears.
- t6: τ = −1, exact crossing: modes with E ≠ E₀ localized; ≈ 45 numerically degenerate modes at E₀ in a box of side 53. For 60 random s with |s| < 10^{−3} and d = 0, 10^{−5}, −10^{−7} the smallest distance of d to the spectrum of the box is 3·10^{−7}, the median ≈ 6·10^{−4}; so near the crossing the box is invertible for most s, as Proposition 6.1 says.
- t7: effective line operator, 1201 labels: λ = 4: all states localized for η/s ≤ 300 (largest spread 3.1 sites), largest spread 54 at 10³, some states spread over the whole box (largest spread ≥ 380) for η/s ≥ 3·10³; λ = 1.3: largest spread 6.4 at η/s = 1, 48 at 10, the whole box for η/s ≥ 10². The median spread stays small in all cases.
- t8: all relations between exponents in exact rational arithmetic: ok.

---

## 10. Limits of this audit

Not audited: the proofs in Sections 2–4 (read; other referee), Section 9 and S, Part II of V2 (read, used only through Sections 2–4), the literature statements in Section 10. (Q5) is used as a quoted theorem; I read its proof in arXiv v2 and the completion of one step in V1 and saw no problem, but I did not re-derive every constant in it. Constants were checked for their dependence and order, not for their size.
