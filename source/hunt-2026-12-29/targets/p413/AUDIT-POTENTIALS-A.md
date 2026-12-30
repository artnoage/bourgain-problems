*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version (version 1) of `NOTE-ALL-ANALYTIC-POTENTIALS.md`, 26.1 to 26.4 and 26.9. The findings F1 to F3 are corrected in the published version, and the optional remarks O1 to O6 are taken up; O2 and O3 are there Remark (3) in 26.9. The programs are in `checks/potentials-audit-a`. sha256 of the original report: f812064cb42a5bd1621692e53ef45cc9db4d055f67aaacd58d3ba611397d26df.*

# Audit A of "P413, second extension: every phase difference for all analytic potentials": 26.1 to 26.4 and 26.9

*30 December 2026. Written by an AI agent that had no share in the writing of the text. No human has checked this report.*

**Object.** The audited version of `NOTE-ALL-ANALYTIC-POTENTIALS.md`, 70953 bytes, sha256 8b091e683060482e0ec01e2c00bc32abcabcccfa0612ac6b4a6909bd96f3229c. Companion texts: version 3 of `NOTE.md` (Sections 1–24, called the main text), version 1 of `NOTE-EVERY-PHASE-DIFFERENCE.md` (Section 25), and the paper on P412, `papers/p412-two-interacting-quasiperiodic-particles.tex`.

**How it was checked.** Every statement of the part was derived again line by line. Where the text says "as before" or "does not change", the proof in Sections 14–20, 23, 25.2 was read again with the changed hypotheses. Then came numerical tests and a second derivation of the most critical step. I did not look at any other report on this text.

---

## 1. Result

**The part as a whole: VALID WITH MINOR FIXES.** I found no gap and no mathematical error. Two sentences about the literature lack a hypothesis of the quoted theorem (F1, F2), and one sentence of the plan is inaccurate (F3). No statement and no proof has to be changed.

| Item | Verdict |
|---|---|
| Theorem 9 (statement; its proof in 26.5–26.8 is a subject of `AUDIT-POTENTIALS-B.md`) | VALID |
| Corollary 10 | VALID |
| Remarks (1)–(4) and plan in 26.1 | VALID WITH MINOR FIXES (F1, F3) |
| (26.1), (26.2) | VALID |
| Lemma 26.1 (a), (b), (c) | VALID |
| (26.3), (26.4), Lemma 26.2 | VALID |
| Proposition 26.3 | VALID |
| Definition 26.4 | VALID (well posed; the conditions kept are exactly those used later) |
| Lemma 26.5 | VALID |
| Lemma 26.6 | VALID |
| Lemma 26.7 (Claims 1–3, classes, (26.10)–(26.12), (m1)–(m5)) | VALID |
| Proposition 11, with (26.24) | VALID |
| Remarks (1), (2) in 26.9 | VALID WITH MINOR FIXES (F2) |

For Theorem 9 "VALID" means: the statement is well posed, fits Theorems 4 and 6, and is what 26.8 sets out to prove. Its truth depends also on 26.5–26.8.

---

## 2. Findings

**F1. 26.1, Remark (1), last sentence. Seriousness: minor (literature).**
The text: "In BK, Theorem 2.3, the energies |E−f(j)| < λexp(−(log λ)^μ), j ∈ ℤ, are excluded for these v, for every φ."
BK, Theorem 2.3 (arXiv:1811.09692v2), supposes in addition that v "admits a bounded analytic extension into |Im z| ≤ 20". For the other v in question BK state no result. The main text says this in 22.6; here the condition is missing. The excluded set itself and "for every φ" are quoted correctly (BK (2.4), every (θ₁,θ₂)).
*Corrected text:* "In BK, Theorem 2.3, where v is supposed to have a bounded analytic extension to |Im z| ≤ 20 (see 22.6), the energies |E−f(j)| < λexp(−(log λ)^μ), j ∈ ℤ, are excluded for these v, for every φ."

**F2. 26.9, Remark (2), sentence on random polymer models. Seriousness: minor (literature).**
The text: "In random polymer models the time averaged moments of order q grow at least like T^{q−1} for every configuration, although …".
Theorem 1 of Jitomirskaya, Schulz-Baldes and Stolz (arXiv:math-ph/0405024v1) is about polymer models that have a *critical energy* (their Definition 1: at this energy the two polymer transfer matrices commute, and each is elliptic or ±1). They call the existence of such an energy a non-generic property (their Remark 2), and the Bernoulli–Anderson model has none. The rest is quoted correctly: every configuration ω, M_{ω,q}(T) ≥ CT^{q−1}, start at the site 0, and almost surely pure point spectrum with exponentially localized eigenfunctions (Section 1 there, with references).
*Corrected text:* "In random polymer models with a critical energy the time averaged moments of order q grow at least like T^{q−1} for every configuration, although …".

**F3. 26.1, plan. Seriousness: cosmetic.**
The text: "In 26.4 we construct a basis of functions that live on one side of p/2 only. With it the crossing proposition is proved in 26.5 (small scales) and 26.6 (large scales)."
In 26.5 the basis of Lemma 26.7 is not used. There the one-sided functions χ_a come from perturbation theory on I₊ and I₋.
*Corrected text:* "With it the crossing proposition is proved for large scales in 26.6; for small scales (26.5) one-sided functions are obtained directly by perturbation theory."

---

## 3. Optional remarks (nothing is wrong here)

- **O1 (26.9, (1)).** The bound 2πη‖ϕ‖² is correct; the exact value of the integral is 2η‖ϕ‖² (Section 5.2 below).
- **O2 (26.9, (3)): the logarithm can be improved by the same proof.** Take 𝖭_i = ⌈2^{i/2}i^{−(1+ε)/2}⌉, ε > 0, and drop the weight i^{−2}. By (2) the integral of Σ_iΣ_{|a|≤𝖭_i}‖P_i(𝗏_a−𝗏₀)‖² over |u| ≤ L is ≤ CL²Σ_i2^{−i}𝖭_i² < ∞. So the inner sums are ≤ C_u for all i, and the same argument gives m_i² ≤ 4(1+C_u)/𝖭_i. Hence (26.24) holds with (log(2+1/η))^{(1+ε)/2} in place of (log(2+1/η))², and (26.23) with T^{1/2}(log T)^{−(1+ε)/2}. By Fatou's lemma no logarithm is needed along a suitable sequence T_j → ∞ that depends on u and x.
- **O3: the exponent ½ in (26.24) cannot be improved in this generality.** For λ = 0, k = 0, f = uδ₀, u ≠ 0, the band of pairs is E(K) = sgn(u)(u²+16cos²(K/2))^{1/2}, and u = E(π) is a band edge with E(K)−u ≈ 2(K−π)²/u. So μ([u−η,u+η]) is of the order η^{1/2}. The proof itself also gives nothing better than ½, because it balances η𝖭² ≈ 1 against m² ≈ 1/𝖭.
- **O4 (26.1, Remark (4)).** Proposition 11 is a statement for every (ω,θ₁) and a.e. u; part (d) is about a.e. (ω,θ₁) for given f. The step between them is Fubini's theorem: the sum in (3) of 26.9 is a Borel function of (ω,θ₁,u) for continuous v. So for a.e. value of f(k) the spreading holds for a.e. (ω,θ₁). [P412], quoted at the beginning of 26.9, gives this without a rate for all f(k) outside a countable set. One sentence could be added.
- **O5 (26.2).** Section 6 is used for Δ_β under the condition λ ≥ 4^{1/α} (25.2). It is not repeated in 26.2, but it is contained in the choice of λ₀ in 26.7.
- **O6 (26.4).** If p is even, the site p/2 belongs to the left side (J = 0 there). So the left and the right function of a class are not exact mirror images of each other, even for φ ≡ ½. Nothing in the proof needs that.

---

## 4. The check, statement by statement

### 4.1 Subsection 26.1

*Theorem 9.* (25.1), (24.1), (24.2) and Theorem 6 are quoted correctly. The order of the choices in 26.8 is c₀(ε₀), then M₃, then λ₀(α). So Ω_φ depends neither on f nor on α, as stated. The restrictions are necessary: for "0 ∈ 𝔄" in (b) take φ ≡ ½, f = 0 and ψ = (−1)^{n₁} on n₁ = n₂; for "E ≠ 0" in (a) take v odd, θ₂ = −θ₁, f = 0 and ψ = (−1)^{n₁} on n₁+n₂ = 0. Both functions are bounded solutions for E = 0 and every ω.

*Corollary 10.* With n₂′ = n₂+k: θ₂+n₂ω = θ₁+½+η+n₂′ω and f(n₁−n₂) = f_k(n₁−n₂′), f_k(j) = f(j+k), f_k = 0 for |j| > R+|k|, f_k(0) = f(k). The new phase difference ½+η does not depend on ω, so Theorem 9 applies. The translation changes only constants.

*Remarks* (I checked every sentence).
- (1): Theorem 4 covers all φ if v is not of type II, Theorem 9 covers type II. The remaining window is stated correctly. The bounded solution for φ ≡ ½ is Remark (1) in 23.9 (it is checked in one line). Last sentence: F1.
- (2): correct; in Theorem 6 the set of frequencies is given by DC(c₀) and (Φ′).
- (3): correct. A set Ω_φ for each φ says nothing about a φ that moves with ω.
- (4): correct by Proposition 11 (see O4). If (24.1) held for the energies near f(k), then with F(E) = g(E)e^{−𝗂tE} all moments would be bounded in t, against (26.23) for q > 1. The condition |k| ≤ R is needed, since otherwise f(k) = 0 is not free. The proof of Proposition 11 is indeed independent of 26.2–26.8.
- Plan: v(t_\*+(p−n)ω) = v(t_\*+nω+φ−½) for odd v of type II, so the two potentials differ by O(‖φ−½‖\_𝕋), as stated. One sentence: F3.

### 4.2 Subsection 26.2

*Other symmetries.* 13.1 fixes the smallest period 1. A translation x+c with v(x+c) = −v(x) has 2c ∈ ℤ, so c = ½. For v(x+1/6) = −v(x) the smallest period is at most 1/3; such a v₀ is excluded by 13.1 and must be rescaled first, and the condition on φ becomes a condition on ‖qφ−½‖\_𝕋 (13.1 says so). There is at most one reflection with χ = −1, and 13.1 moves its centre to 0. A type II v with a reflection of either sign has one with χ = −1 (compose with x+½), so it is odd after the normalization. Hence {χ = −1} = {x+½} for type II v that are not odd, and {x+½, −x} for odd ones. This is what (26.2) and Lemma 26.1 use.

*(26.1).* v(φ+t+n₁ω) = v(½+η+y) = −v(y+η). β²max(𝖺,|f₀−E|) ≤ C by the definition of 𝗐(E) = min{1,max(|E−f₀|,𝖺)} and β^{−2} ≥ ¼𝗐(E).

*(26.2).* |E−f₀| ≤ 2E_max, slopes 1 and 1, so Lemma 14.1(ii) applies. If |E−f₀| ≥ 𝖺, then 𝔬₁ ≥ 𝗐(E); otherwise 𝔬₁ ≥ min(𝖺,δ₁) ≥ δ₁𝖺 = δ₁𝗐(E). The second case uses 𝖺, δ₁ ≤ 1. With β²𝗐(E) ≥ ¼ this gives |Ṽ_t(n)| ≥ δ₁²/4 = δ. The constants of Lemma 14.1 do not depend on 𝖺, E, β, λ, so the estimate is uniform for 𝖺, |E−f₀| → 0. (26.2) is used again in 26.5 ((26.18) and (T4)), with the hypotheses under which it is proved.

*Places where (13.3) is used in Sections 18–20.*

| Place | Numbers | n₁ = n₂ or index 0 possible? |
|---|---|---|
| Section 18, (F)\_M; Section 19; 20.3; 20.4(i); 20.5 | no condition on φ | – |
| Lemma 20.1 | φ−½−(n₁−n₂+j)ω, \|j\| ≤ 3M/4 | no: free sites have \|n₁−n₂\| > 3M |
| Lemma 20.2 | φ−½−(y₁−y₂)ω, \|y₁−y₂\| ≤ 5M | yes, y₁ = y₂; replaced by (26.2) |
| Lemma 20.4(ii) | φ−½−(n₁−n₂+j)ω, \|j\| ≤ M | no: free sites |

(20.1) is not used in Section 20. So Lemma 26.1(a) is complete.

*Lemma 26.1(b).* λ^{α/2} ≥ 8e^{2√M} gives ‖Δ_β‖ ≤ δ_M². The k-th term of the Neumann series has norm ≤ δ_M^{k−1}, as in 25.1(b). *(c)* The partial sums keep v_M(x+½) = −v_M(x), so on the diagonal the error is β²|(v−v_M)(y)−(v−v_M)(y+η)| ≤ β²|η|sup|v′−v_M′| ≤ Ce^{−cM²}, uniformly in λ. This is the point where a direct estimate (β² may be of the size λ²) would fail; the text sees it. The count (6M+1)·CM⁴ ≤ M⁸ is right.

### 4.3 Subsection 26.3

*Reflection, (26.3), (26.4).* Correct for κ₀ = 0 and κ₀ = −½. b′−b̄ = b+b′+2κ₀, so b′ ∉ {b,b̄} means that both integers b′−b and b+b′+2κ₀ are nonzero.

*What was dropped, what is used later.*

| Condition | Dropped | Later use of what is kept |
|---|---|---|
| (t1) → (t1′) | sites with r̂(a) < 4M | only Claim 2 of 26.7: scale M′ = 4M_♯ at b⁺, r(b⁺) > K₀/2 ≥ M_♯⁴ ≥ 4M′ |
| (t2) → (t2′) | pairs with \|r̂(a)−r̂(a′)\| ≤ M | Lemma 26.6; Claim 1 (scale M_♯); 26.7, step 2, item 2 (scale m₀, where \|r(n₁)−r(p−n₂)\| > m₀ is shown) |
| (t3°) | nothing (as in 23.4) | (m5) (scale 64M_♯, \|a_i−p′\| ≥ M″³); slopes in 26.5 |
| (t4) | new | (26.17) in 26.5 |

So no dropped condition is used later. In particular (t1′) is used only for r̂(a) ≥ 4M.

*Lemma 26.2.* In 23.2(iii) the condition (23.3) is needed only if b+b′+2κ₀−j = 0 for some |j| ≤ 3M/4. For |r̂(b)−r̂(b′)| > M this cannot happen. The bound 6δ is uniform in the offset α, so everything is uniform in φ.

*Proposition 26.3.*
- Initial scales: the larger one of |b+κ₀|, |b′+κ₀| is ≥ ½ (the case b = κ₀ = 0 occurs only together with some b′ ≠ 0), so after rescaling the slopes are ±1 and in [−1,1], and Lemma 14.1(ii) applies. Both offsets have nonzero integer coefficients. A window with r̂(a) ≥ 4M contains no pair b, b̄, because |b−b̄| = 2r̂(b) ≥ 6M > 2M. For (Γ2′) one has |r̂(b)−r̂(b′)| > M/2.
- Good points: for moduli ≤ 2M̃³ from (Γ′)\_{M̃}, otherwise from Lemma 26.2 for M̃ and an interval J of length 1/B with 𝒯_k ⊂ J ⊂ 𝖨_{M̃}. The measures are those of 23.5.
- (Γ1′): Lemma 17.2 at X_a(ω_\*) needs (T1) at a+a₁, |a₁| ≤ 3M, where r̂(a+a₁) ≥ M ≥ 4M̃, and (T2) for |a₁−a₁′| > 3M̃/2. There r̂ is |a₁−a₁′| apart, because all these sites are on the same side of −κ₀.
- (Γ2′): |r̂(b)−r̂(b′)| > M−0.6M = 0.4M > M̃.
- The rest of the proof of (Γ1), (Γ2) uses only the values of the discriminant or resultant F at the good point, so it does not change.

*Lemma 26.5.* The covering by at most 2M³ intervals 𝖨_M and the sums are those of 23.5. For (t4) there are ≤ Ce^{2M^{σ₃}} pairs, each with a bad set of measure ≤ Ce^{−cM^ζ}. The set is Borel: (t1′) and (t4) are closed conditions, the others are complements of countable unions of projections of compact sets.

### 4.4 Subsection 26.4

*Setting.* κ₀ = p′−p/2, 2x_\* ≡ −φ−2(p/2−p′)ω; so x_\* is one of the four phases, r̂(n−p′) = r(n), and b̄ corresponds to p−n. Correct for p even and odd.

*Lemma 26.6.* The estimates are stated in r(n) only, so eigenfunctions with two peaks are allowed. (3/2)ϱ ≥ 3M ≥ (5/2)(9M/8+1) holds for M ≥ 14. The sites n₀ stay in the range of (t2′). The ranges of ϱ for M and M+1 overlap if exp(M^{σ₃}) ≥ 8(M+1); this is part of "M₃ ≥ C". For the count use Bessel's inequality and the fact that at most two n have the same r(n).

*Lemma 26.7.*
- **Claim 1.** The window radius ϱ is chosen so that the cut avoids the second peak: |2r(b_l)−ϱ| ≥ 3.2M excludes at most 6.4M+1 of 16M integers. At the four cut points |r(n)−r(b_l)| ≥ 3M. The maximum of |ψ_l|² is ≥ 1/(16M). So there is an M_♯-mode at b_l with the exact energy ℰ_l, and (t2′) gives the claim.
- **Claim 2.** At most 9M_♯ functions are involved; (26.9) is right, also for p even, when p/2 lies in neither window. The truncated two-dimensional space has error ≤ 3𝗀^{1/2} ≪ exp(−M′^ζ), against (t1′). Two two-dimensional subspaces of a three-dimensional space intersect.
- **Classes.** (26.10) and "equal or disjoint" are correct; the relation is used only where it is transitive.
- **Exact coincidence of eigenvalues** cannot occur (eigenvalues of h(t_\*) are simple), and the proof would not be disturbed by it.
- **Claim 3.** The cut of J is the bond (p′,p′+1) for p even and p odd. For l′ ∉ C with r(b_{l′}) ≤ 8k the gap 𝗀 and Bessel give e^{4M−r_C}; for the others the overlap is ≤ C(1+D)e^{2M_{(l′)}+2M−D}, D ≥ 5k−M_♯, and the sum is negligible against e^{−r_C}, because r_C ≤ 3k.
- **Rotation.** μ(1−μ) ≤ ϵ_C² for the eigenvalues of Ĵ. Two right functions in one class would contradict Claim 2. So a class with two elements has one right and one left function.
- **Centres, (26.12).** r_i = r_C for both partners. For n on the wrong side the geometric mean of the two bounds and r_C+|r(n)−r_C| ≥ (r(n)+r_C)/2 = |n−a|/2 give the rate ¼.
- **κ_i.** The three terms are correct; κ_i is real and symmetric; |κ_i| ≤ e^{2M_♯−r_C}.
- **φ ≡ ½ exactly.** The potential is exactly symmetric about p/2, the eigenfunctions are even or odd, χ_± = (ψ_e±ψ_o)/√2 (for p odd), κ = ±(ℰ_e−ℰ_o)/2, E_i = E_{i*}. This is consistent with all statements.
- **(m1)** includes the sum over 𝓘_∞: at most 40k classes with r_C > k, each with ≤ 2e^{4M−k}, and the functions with r(b_l) > 3k, together ≤ e^{−4k}. **(m2)**: r(b_l) ≤ r+M_♯, count ≤ 5r. **(m3)**: every function in a class has r_i ≥ K₀/2−M_♯ ≥ K₀/4. **(m4)**: the two intervals have lengths < 𝗀 and all distances of end points are ≥ 𝗀, so they are disjoint with distance ≥ 𝗀. **(m5)**: χ° is an M″-mode, since |κ_i| is far below e^{−M_♯}; |a_i−p′| ≥ K₀−1 ≥ M″³ allows (t3°).
- **Boundaries r = K₀ and r = k.** Partners have the same r_i, so they are never separated by 𝓘_n | 𝓘_f | 𝓘_∞. All functions with K₀/2 < r_i ≤ k, so all of 𝓘_f, come from classes. A class with r_C ≤ K₀ lies in 𝓘_n with both partners, which (m3) and (m4) allow.
- **Constants.** I wrote out every condition hidden in "M₃ ≥ C" and "k ≥ C". Each one is a lower bound for M₃ or k that depends only on the exponents σ₃, ζ, ζ′; none couples M₃ to λ, ω, φ or k.
- 26.6 uses (m1)–(m5) only in the form in which they are proved.

### 4.5 Subsection 26.9

- **(1)** Resolvent identity, 𝖰_u = (𝖡−u)^{−1}, sign of Im 𝖡, contour and limit 𝗂π‖ϕ‖² are correct.
- **(2)** The identity is correct for a > 0 and for a < 0. s_b has n₁−n₂ = k+1, so σ_a, τ_a ∈ 𝓗 and do not depend on u. ‖PK_uσ_a‖ ≤ η‖Pσ_a‖.
- **(3)** ∫ ≤ CL² follows from Σ_{|a|≤𝖭_i}|a| ≤ 2𝖭_i². Fewer than 𝖭_i values a are bad, more than 𝖭_i are good; 𝖭_im_i⁴/4 ≤ m_i² or m_i < 2ϑ_i. (26.24) follows for all η > 0.
- **"For a.e. u for all x at once"** is correct: 𝔇 is countable. The null set depends on ω, θ₁, λ, v, k and the f(j), j ≠ k, but not on x, q, g. The constants c, T₀ depend on x, q, g, u.
- **(4)** For g ≠ 1 the pairing gives g(u)e^{−𝗂tu}; g(u) = 1 is used here. The bound C(1+|t|) in ℓ¹ is Step 1 of [P412], Theorem 5, for d = 1.
- **(5)** The kernel bound, the dyadic sum Σ2^{−3l/2}, both Cauchy–Schwarz steps, and the choice of ℓ are correct. q > 1 is used only for Σ_{|a|>ℓ}|a|^{−q}.
- **Comparison with [P412].** Theorem 2(c): lower bound (p−1)/(8p)·(cT^{1/2})^{p−1} for |u| > 4+2λ and all ω, θ₁, without a logarithm. Proposition 11 has the same exponent, no condition on |u|, but only a.e. u and a logarithm. Lemma 4(ii), Theorem 5 and Remark 7 (all u outside a countable set, a.e. (ω,θ₁), no rate) and Remark 10 (moments unbounded although the spectrum is pure point) are quoted correctly.
- **Improvement by the same proof:** the logarithm yes (O2), the exponent no (O3).
- **Remark (1)** is correct: on 𝔇 the potential is W(n₁)−W(n₂+k)+u = u. **Remark (2)**: F2, otherwise correct.

---

## 5. Second derivations

### 5.1 The most critical step: at most two functions, and one on each side (Lemma 26.7, Claim 2 and step (5))

This is where resonant phase differences are really dealt with. The following argument uses Claim 1, (26.8), (26.9), (t1′) and Claim 3, but neither the intersection of subspaces nor the diagonalization of Ĵ.

*Step A: d ≤ 2.* Let K₀/2 < r(b_j) ≤ 3k, let 𝒱₀ be the span of all ψ_l with r(b_l) ≤ 8k, |ℰ_l−ℰ_j| < 2𝗀, and d = dim 𝒱₀ ≤ 9M_♯. Let A_± ≥ 0 be the operators in 𝒱₀ with ⟨u,A_±u⟩ = ‖1_{𝖶_±}u‖². By (26.9) A_++A_− ≥ 1−e^{−4M_♯}. If A_+ had two eigenvalues ≥ 𝗀, the truncation of the corresponding two-dimensional space to 𝖶_+ would contradict (t1′). So tr A_± ≤ 1+(d−1)𝗀, and

  d(1−e^{−4M_♯}) ≤ tr A_++tr A_− ≤ 2+2(d−1)𝗀.

As d ≤ 9M_♯, and M_♯𝗀 and M_♯e^{−4M_♯} are small, d < 3.

*Step B: C = {j}.* Let μ = ‖Jψ_j‖². Then μ(1−μ) = ‖Jψ_j−μψ_j‖² = ‖(1−P_C)Jψ_j‖² ≤ ϵ_C². So ψ_j is a right or a left function.

*Step C: C = {j,l}.* Now 𝖦_C = 𝒱₀ has dimension 2, and by Step A A_− and A_+ have an eigenvalue < 𝗀 each. So there are unit vectors u_+, u_− ∈ 𝖦_C with ‖(1−J)u_+‖² ≤ 𝗀+e^{−4M_♯} ≤ 2𝗀 and ‖Ju_−‖² ≤ 2𝗀. Put

  χ_+ = P_CJu_+/‖P_CJu_+‖, χ_− = P_C(1−J)u_−/‖P_C(1−J)u_−‖.

By Claim 3 both norms are ≥ (1−2𝗀)^{1/2}−ϵ_C ≥ ½. Since (1−J)J = 0, (1−J)P_CJu_+ = −(1−J)(1−P_C)Ju_+, hence ‖(1−J)χ_+‖ ≤ 2ϵ_C. Since (1−P_C)(1−J)u_− = −(1−P_C)Ju_−, in the same way ‖Jχ_−‖ ≤ 2ϵ_C. So |⟨χ_+,χ_−⟩| ≤ |⟨χ_+,Jχ_−⟩|+|⟨(1−J)χ_+,χ_−⟩| ≤ 4ϵ_C. If χ_− is replaced by the normalized χ_−−⟨χ_+,χ_−⟩χ_+, then ‖Jχ_−‖ ≤ (2ϵ_C+4ϵ_C)/(1−4ϵ_C) ≤ 7ϵ_C. This is an orthonormal basis of 𝖦_C with one function on each side.

*Step D: consequences.* (26.12), the bound for κ and (m1)–(m5) use only (26.11) and the smallness of ‖(1−J)χ‖ or ‖Jχ‖. With 7ϵ_C in place of √2ϵ_C the geometric mean is ≤ (7√2)^{1/2}e^{M+M_♯−|n−a|/4} ≤ 2e^{2M_♯−|n−a|/4}, and |κ| ≤ 21ϵ_C+√2e^{3M−r_C} ≤ e^{2M_♯−r_C}. So Lemma 26.7 follows with the same constants. ∎

### 5.2 The average over u (26.9, (1))

Write K₀ as a block operator for 𝓗 ⊕ ℓ²(𝔇), with a = ΠK₀Π, b = ΠK₀(1−Π), d = (1−Π)K₀(1−Π). For Im z > 0

  Π(K_u−z)^{−1}Π = (S(z)−u)^{−1}, S(z) = a−z−b(d−z)^{−1}b*, Im S(z) ≤ −Im z.

So u ↦ ⟨ϕ,(S(z)−u)^{−1}ϕ⟩ is holomorphic for Im u > −Im z and equals −‖ϕ‖²/u+O(|u|^{−2}). Hence ∫\_ℝIm⟨ϕ,(K_u−z)^{−1}ϕ⟩du = π‖ϕ‖² for *every* z with Im z > 0. Therefore the measure A ↦ ∫\_ℝ‖χ_A(K_u)ϕ‖²du has the same Poisson integrals as ‖ϕ‖² times Lebesgue measure, and is equal to it: ∫\_ℝ‖χ_{[−η,η]}(K_u)ϕ‖²du = 2η‖ϕ‖². ∎

---

## 6. Numerical tests (evidence, not proof)

The scripts and their output are in `checks/potentials-audit-a`. ω = (√5−1)/2 in T2–T4, T6, T7.

**T1, identity (2) and average (1).** Exact rational arithmetic, k ∈ {−2,0,1,3}, a = −7,…,7: the identity holds, σ_a and τ_a live off 𝔇. For four random finite examples the integral in (1) divided by 2η‖ϕ‖² is 1.0.

**T2, (26.23) and time averages.** v = cos2πx, λ = 3, k = 0, θ₁ = 0.1234, u = 0.7372, box |n_i| ≤ 130, q = 2 (Chebyshev expansion of e^{−𝗂tH}):

| T | 16 | 64 | 256 | 1024 | 2048 |
|---|---|---|---|---|---|
| time averaged 2nd moment M₂ | 5.47 | 14.8 | 31.1 | 102.7 | 167.4 |
| M₂/T^{1/2} | 1.37 | 1.85 | 1.95 | 3.21 | 3.70 |
| ‖Ā_T‖²T^{1/2} | 1.74 | 1.45 | 1.81 | 1.16 | 0.81 |

At T = 2048 the probability near the boundary is 1.4·10^{−4}, earlier it is negligible. Three more cases (box |n_i| ≤ 110; u = 2.9131; k = 1 with f(1) = −1.3717, f(0) = 2, f(−1) = 0.4; a type II v that is not odd, u = 1.618) behave in the same way up to T = 256. The pairing (4) is 1.000000 in all runs. For u = 0 there is no interaction, and the moments are bounded for a.e. θ₁ ([P412], Theorem 2(a)); so "a.e. u" cannot be replaced by "every u". In the computation M₂ stays near 3.9 and ‖Ā_T‖² tends to 0.401.

**T3, (26.24).** The same v, λ, θ₁, box |n_i| ≤ 30, η = 2^{−i}, i ≤ 12, seven random u ∈ [−8,8]. The quotient μ([u−η,u+η])/η^{1/2} is ≤ 1.41 for six of them and ≤ 4.11 for u = −0.0116, which is close to the exceptional value 0. The smallest η feel the box: there u is an eigenvalue with weight ≥ 1/61. For u = 0 the quotient grows like 0.401·η^{−1/2}.

**T4, Lemma 26.7.** v = (sin2πx+0.4sin6πx−0.25sin10πx)/1.65 (odd, type II), λ = 8, |n−p/2| ≤ 26, 130 digits, p = 0 and p = 5, φ−½ = 0 and 10^{−20}. Never more than two eigenvalues are within 10^{−5} of each other. In all 90 pairs the rotation gives one left and one right function, with centres a^−+a^+ = p. −log|κ|/r lies in [2.1,3.7], −log(norm on the wrong side)/r in [1.0,1.9]; the lemma needs 1 up to constants. For φ = ½ every ψ_l is half on each side. For φ−½ = 10^{−20} the ψ_l become one-sided where |κ| falls below 10^{−20}, while the rotated functions show no change there. With φ−½ = 10^{−3} (p = 7) no pairs are left at this threshold.

**T5, (26.2).** 𝖺 = 0.5,…,10^{−6}, δ = 10^{−1},…,10^{−4}, worst of 50 energies and all critical values of the difference: the measure is ≤ 0.6δ^{1/2}, for an odd and for a non-odd type II v.

**T6, pairing for g ≠ 1.** Bumps of width 0.5 and 0.1 around u, box |n_i| ≤ 36: Σ_nψ₀(n)A_t(n) = e^{−𝗂tu} up to 4·10^{−13} for t = 0, 1.7, 13, 200.

**T7, second derivation 5.1.** v and λ as in T4, |n−p/2| ≤ 22, p = 0 and 5, φ−½ = 0, 10^{−16}, 10^{−12}: ‖(1−J)χ_+‖/ϵ ≤ 1 and ‖Jχ_−‖/ϵ ≤ 1 (proved: 2), where ϵ is the actual value of sup‖(1−P_C)Ju‖.

---

## 7. Sources read, limits of this audit

- J. Bourgain, I. Kachkovskiy, *Anderson localization for two interacting quasiperiodic particles*, arXiv:1811.09692v2: Sections 1–3 (Theorems 2.2, 2.3, Remark 2.4).
- S. Jitomirskaya, H. Schulz-Baldes, G. Stolz, *Delocalization in random polymer models*, arXiv:math-ph/0405024v1, 7 May 2004: Sections 1 and 2 (Definition 1, Remarks 1–3, Theorem 1).
- The paper on P412: Theorems 1, 2, 5, 6, Lemmas 3, 4, Remarks 7–10.

Not checked: the proofs in 26.5–26.8 and 26.10 (subject of `AUDIT-POTENTIALS-B.md`), except that they use the statements of 26.2–26.4 in the form in which these are proved. Lemmas and propositions of Sections 1–24 and 25 were taken as proved where they are only quoted. The proofs that Section 26 modifies (17.2, 19.3, 20.1–20.4, 23.2–23.5, 25.1) were read again. Explicit values of the constants were not traced.
