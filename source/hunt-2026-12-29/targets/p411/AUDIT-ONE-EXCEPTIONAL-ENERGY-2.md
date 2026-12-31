*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026 (UTC), that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-ONE-EXCEPTIONAL-ENERGY.md`: Sections 5 to 7. It found no gap and no error. The six findings are editorial. F1 to F4 and F6 are carried out in the published version (in F4 the new letter is 𝗌(t)); F5 needs no change, and the two simplifications that the report calls possible are not carried out. Section 6 of the report gives second derivations of Steps 3 and 5 of Proposition 6.2 and of Proposition 7.2. The numbers of lines refer to the audited version; in the published text they are larger by 2. The programs are in `checks/one-exceptional-energy-2`. sha256 of the original report: bd8b45aa45895351711566ca6e583bea8f271aa0223dd8f7f03ee7055b82e7d0.*

# Audit of `NOTE-ONE-EXCEPTIONAL-ENERGY.md`, Sections 5, 6 and 7 (auditor 2 of 3)

**Object.** `NOTE-ONE-EXCEPTIONAL-ENERGY.md` in the audited version of 31 December 2026, 120171 bytes, sha256 00bdeee548b344324e79b3c3cdbd4bd4a5c9dde3ac018a343136397b052ac330. Background: [H] = `NOTE-ANY-ACCELERATION.md` (sha256 514ba4bd…6145), [GP2] = `NOTE-GENERAL-POTENTIALS-2.md` (sha256 bd00343b…c5dc), both without the additions of 31 December 2026.

**Date.** 31 December 2026.

**How I worked.** I read the whole text. I read Sections 5, 6, 7 line by line three times and wrote out every inequality again. I compared the quotes of [H] that are used there with [H], and I re-derived Sections 2–4, because 5–7 rest on them. In Sections 8–11 I checked all places where results of my part are used. I did not read any report of another auditor or any check that was made for the author. The numerical tests in Section 7 are evidence only; no verdict depends on them.

Notation as in the text; 𝔏 = log A; "l." = line of the file.

---

## 1. Verdict

| Statement | Line | Verdict |
|---|---|---|
| Lemma 5.1 (choice of e₀) | 267 | VALID |
| (5.1), (5.1′) | 279, 294 | VALID |
| Lemma 5.2 (two classes), (a)–(e) | 283 | VALID |
| Lemma 5.3 (local functions), (a)–(d) | 304 | VALID |
| Lemma 5.4 (local completeness) | 317 | VALID |
| Lemma 5.5 (resonant sites) | 323 | VALID |
| Subsection 5.4 (boxes with prepared ends) | 329 | VALID |
| Lemma 5.6 (decay) | 335 | VALID |
| Lemma 6.1 (crossings exist) | 349 | VALID |
| Proposition 6.2, Steps 1–6 | 355 | VALID |
| Lemma 7.1 | 422 | VALID |
| Proposition 7.2 (rigidity) | 432 | VALID |
| Proposition 7.3 (ℓ̃₁ = ℓ̃₂) | 447 | VALID |
| **Sections 5, 6, 7 as a whole** | | **VALID** |

I found no gap and no error. Nothing in the mathematics has to be corrected. There are six editorial remarks (Section 3), all optional. The steps that I consider most critical are Steps 3 and 5 of Proposition 6.2 and Proposition 7.2; Section 6 of this report gives a second derivation of each of them.

---

## 2. Answers to five groups of questions, (a) to (e)

### (a) Section 5

**Is the set that remains in Lemma 5.1 of positive measure? Yes.** Let I = [−ρ_♭/16,ρ_♭/16] and l = |E_♭(I)|.
- Lower bound of l: by (B3) and [H], Lemma 3.7 (iii), an interval S of length l+4ϵ, ϵ = 2e^{−3γκ}, has ν₁(S) ≥ ρ_♭/(560κ). If |S| ≤ e^{−6K_{2M+1}} with M = ⌈ρ_♭^{−2}⌉, then [H], Lemma 3.7 (ii) gives ν₁(S) ≤ C𝗅_M/M ≤ ρ_♭^{3/2}, which is smaller. So l ≥ e^{−6K_{2M+1}}−4ϵ, and K_{2M+1} ≤ Ck_A^{2A₀} ≤ C𝔏^{2δ₁A₀} = C𝔏^{1/50}. Hence l ≥ exp(−𝔏^{1/45}).
- Removed: at most l/4 + 2exp(−(log k₀)²) + 2σ + C exp(−𝔏^{A₀+15}) + 2σ|I|. Here (log k₀)² ≥ 𝔏²/400 and σ = exp(−𝔏^{1/40}) ≪ exp(−𝔏^{1/45}). So less than l/2 is removed.
- The set of Lemma 4.4 (b) is controlled only in outer measure. This is enough, because outer measure is subadditive.
- The image of I∖𝖳_♭ is removed as a set of energies. So every t₀ ∈ I with E_♭(t₀) = e₀ lies in 𝖳_♭ and has |E_♭′(t₀)| ≥ 2σ.

**Lemmas 5.2–5.6** are correct with the scales as stated; the computations are in Section 4. The order of all constants is in Section 5. No constant is used before it is chosen.

### (b) Section 6

- **Size of the gap, upper and lower bound.** Both are correct with error O(T₂) in the exponent, and |n₁| > κ^{1.6} ≫ T₂, so the formula says something. *The coupling cannot vanish or be much smaller by accident.* The reason is one-dimensional: χ = φ₂−a′φ₁ vanishes at a maximum n_\* of |φ₁| and solves (h_Λ−λ₁)χ = εφ₂. Transfer matrices have norm ≤ exp(L|m|+K) for *every* phase, so ‖χ‖ ≤ ε exp(L|n|+CT₂)+⅛. Orthogonality of φ₁, φ₂ gives ‖χ‖ ≥ ½. So ε ≥ exp(−L|n|−CT₂) always.
- **Is the function in the parity argument holomorphic in the domain that is used? Yes.** λ⁰ is holomorphic on |t−t₁| ≤ r₃³ (one eigenvalue in |e−e₁| < ½r₃², Bauer–Fike), and s₁, p₁, D₁ on |t−t₁| ≤ 2r₂. The circle |t−ζ| = ½|Im ζ| lies in |t−t₁| ≤ 2e^{−γκ} ≪ r₃³.
- **Is the zero really simple? Yes.** D₁ has exactly two zeros in |t−t₁| ≤ 2r₂ (Rouché with u₁²). D₁ is real on the real axis and positive there, because Jacobi matrices have simple spectrum. So the zeros are ζ ≠ ζ̄, each simple.
- **Why does an approximate relation carry the argument?** The relation has the error e^{−cM₂} with M₂ = A^{0.4} on a whole complex disc (by the two constants lemma (H10)). On the circle, |D₁| ≥ ¾σ²|Im ζ|² ≥ e^{−C|n₁|} with |n₁| ≤ A^{1/100}. The error is much smaller than |D₁| on the circle, and this is exactly what Rouché's theorem needs. The separation |n₁| ≪ M₂ is used in an essential way.
- **The exceptional set** of Step 2 has measure up to exp(−𝔏^{A₀+15}), which is much larger than the gap. Continuity alone would therefore not suffice; (H10) is needed, and it is used correctly.
- **Does particle 2 have a crossing at a distance that is not too large? Yes.** Step 3 gives n₂ ∈ Λ², Lemma 5.2 (c) gives |n₂| > κ^{1.6}, and Step 6 gives |n₂| ≤ C|n₁|. The equality ℓ̃₁(e₁)|n₁| = ℓ̃₂(e₁)|n₂|+O(T₂) follows from the two minima, which differ by ≤ 2exp(−A^{0.38}), while the first one is ≥ exp(−A^{0.02}).

### (c) Section 7

- (7.4) is a relation between real numbers (not modulo 1), valid for all crossings with |n(ξ)| ≤ A^{1/100} at the same time, with one slope μ. It is correct.
- The polynomial P has height ≤ d^{−13} and |P(ω)| ≤ 4r₃. (ω1) would give |P(ω)| ≥ c_ωd^{104} = exp(−C𝔏^{1/20}) if P ≠ 0, and r₃ = exp(−𝔏^{A₀+10}) is much smaller. So P = 0. The factor ϱ is an integer because gcd(q₁,p₁) = 1; ϱ ≠ 0 because |μ| ≥ cσ; |ϱ| ≤ 1 because |μ| ≤ 1.
- **L₁ = L₂: where and how precisely?** For each A one gets |ℓ̃₁(e₂)−ℓ̃₂(e₂)| ≤ A^{−1/200} at all energies e₂ of crossings with n(ξ₂) ∈ [½A^{1/100},A^{1/100}]. By Lemma 6.1 (b) there is such an energy in every subinterval of length d⁶ of |e−e₀| ≤ d₂/2; the proof uses one e₂ for each A.
- **Passage to the holomorphic functions.** ℓ̃₁, ℓ̃₂ are fixed functions (they depend on e_∞, not on A). If f = ℓ̃₁−ℓ̃₂ had a zero of finite order m at e_∞ (or f(e_∞) ≠ 0, m = 0), then |f(e₂)| ≥ c·10^{−m}exp(−m𝔏^{1/45}) ≫ A^{−1/200}. So f ≡ 0. Correct.

### (d) Hidden circle, uniformity, slope close to ±1

- **No hidden circle.** The order is: v₁, v₂, ω (outside a null set that does not depend on E), then E, then the sequence (2.2) and its subsequence, then e_∞, then ϱ₀, y₁, C₁′, then all constants C₄₀, …, C₅₀, then "A large". No constant depends on A, t₀, e₀ or on the crossing (table in Section 5). The estimates of Proposition 6.2 and Lemma 7.1 are uniform in the crossing.
- **Quantities that depend on A:** e_♭, x_\*, y_\*, μ, t₀, e₀, X_α, the crossings and the sign ϱ. The text never treats one of them as fixed.
- **Slope close to but not equal to ±1.** The text proves |μ−ϱ| ≤ r₃^{1/2}, not μ = ϱ, and it does not claim more. This is also all that is used later: (7.3) contains the integer ϱ, Section 8 works with μ itself through (7.1), and Section 9 uses only |μ_A| → 1. A slope with a distance > r₃^{1/2} from {1,−1} is excluded.

### (e) Attempts to break the statements

I did not succeed. The examples, and the steps that fail for acceleration 2, are in Section 8.

---

## 3. Findings (editorial only)

**F1. Section 6, first paragraph (l. 347).** The text says "By Lemma 5.3 (d) |y₁−X_b²(e₁)| ≤ exp(−κ^{0.85})", but Lemma 5.3 (d) has O(exp(−κ^{0.85})). *Harmless:* the proof of (d) gives ≤ exp(−κ^{0.88}). *Correction:* write "≤ exp(−κ^{0.85})" for large A in Lemma 5.3 (d).

**F2. Proof of Lemma 5.3 (d), last line (l. 313).** The point y_\*+μt is only known to have a distance ≤ ½d^{3/2} from X_b². It can lie outside the range |x−X_b²| ≤ ⅛d^{3/2} of the inverse function in (c). So "(c) gives the assertion" means the *first* statement of (c) with the mean value theorem, not the statement on the inverse function. *Harmless.* *Correction:* add to Lemma 5.3 (c): "In particular |E_α(x)−E_α(x′)| ≥ ¾σ|x−x′| for real x, x′ with |x−X_α|, |x′−X_α| ≤ d^{3/2}." The proof of Lemma 7.1 (l. 430) uses this inequality explicitly and quotes (c) for it.

**F3. End of the proof of Proposition 7.2 (l. 445).** The bound 2r₃+r₃^{1/2} for the modulus uses |ξ₂−ξ| ≤ 1. *True:* ξ and ξ₂ are values of X_j¹−X_b¹ on |e−e₀| ≤ d₂/2, so |ξ₂−ξ| ≤ ½d^{3/2} by Lemma 5.3 (c). *Correction:* add this half sentence.

**F4. Step 6 of Proposition 6.2 (l. 415).** The mass μ₁(t) = Σ_{m≤n/2}φ₁(m)² has the same name as the slope μ₁ = 1 of particle 1 (l. 263). *Correction:* another letter, for example m₁(t).

**F5. Numbering.** In Section 6 the constants are c₅, c₆, c₈, c₉; c₇ does not occur. No consequence.

**F6. Subsection 11.3 (a), outside my part.** The comment on acceleration ≥ 2 names the larger number of classes and the missing constancy of the acceleration near e_∞. A third difficulty is not mentioned: two classes can have velocities of the *same* sign, and then |a_α−a_β| ≥ 2σ and the monotonicity of X_α−X_β, on which Section 6 rests, are lost. *Optional addition:* "Moreover two classes can have velocities of the same sign; then their crossings need not be transversal."

Two simplifications that are possible but not needed:
- *Lemma 5.2 (c), Step 2.* The opposite signs are not needed for the contradiction. ψ̃ = ±ψ_b says that ψ_b is a translate of ψ_j, so X_b+n_bω and X_j are the same element of 𝒳_i(e₀). The argument of the text is also correct. The signs are essential only for |a_b−a_j| ≥ 2σ and for the monotonicity of X_j−X_b.
- *Proposition 7.3.* The lower bound for |e₀−e_∞| in Lemma 5.1 (iii) can be avoided; see 6.4 below.

---

## 4. What was re-derived

### Section 5

**(5.1).** (B1) and (H2) with interval length ≤ κ²: Cρ_♭ ≤ exp(−k_A^{1/2}−C₂₀𝗅_{κ²}), since ρ_♭ = exp(−2k_A²) and 𝗅_{κ²} ≤ C(log 𝔏)^{A₀} ≤ k_A. The decay statement for ψ follows from (H5) in ±[⌈|n|/2⌉,2|n|].

**(5.1′).** (B6) and (H2): 3exp(−κ^{0.8}) ≤ exp(−C₁₂s−C₂₀𝗅_{4N⁰}), since κ^{0.8} ≥ s^{24} and s ≫ 𝔏^{A₀}.

**Lemma 5.2.**
- (a) |f(t₀)−e₀| ≤ exp(−κ^{0.88}) and |f′| ≥ 2σ−σ/8 on |t−t₀| ≤ r₁/4 give a solution t^{(i)} with |t^{(i)}−t₀| ≤ exp(−κ^{0.86}) ≤ r₁/4, since κ^{0.86} ≫ s². Feynman–Hellmann: f′(t^{(i)}) = μ_ia₀ with |μ_i| ≤ 1, so |a₀| ≥ 1.8σ. The hypotheses of Lemma 4.5 hold: N⁰ ≥ k₀², 2κ ≤ (N⁰)^{1/2}, and e₀ is an exact eigenvalue of the box at the phase x₀. |μ| ≥ cσ follows from |μa_b²| ≥ σ and |a_b²| ≤ C.
- (b) 𝒳_i(e₀) is not empty by (a), so it has exactly two elements by Lemma 5.1 (i).
- (c) For (C₇+17)k_A ≤ |k| ≤ κ^{1.6} the interval around k has loss ≥ k_A/2 and lies in ±[16k_A,½κ²]; this contradicts (5.1), because ς ≪ ρ_♭ (1/30 > 2δ₁). For smaller |k|: (B2) gives |E_♭^i(t̃)−e₀|, |E_♭^i(t_b)−e₀| ≤ 2e^{−4γκ}; |(E_♭^i)′| ≥ σ on |t−t₀| ≤ ς^{1/2}, because ς^{1/2}/ρ_♭ ≪ σ (1/30 > 1/40); so |δ| ≤ e^{−3γκ}. Then (5.1′) can be used, ‖ψ̃∓ψ_b‖ ≤ e^{−2γκ}, and (2.4) with e = e′ gives 0 = ±δa_b+O(|δ|e^{−2γκ}+δ²), so δ = 0.
- (d) T = C₄₀s/3: the error C_ve^{−C₄₀s} is ≤ e^{−2T}; a loss ≥ T/2 > C₁₂s+2 contradicts (5.1′) if C₄₀ > 6C₁₂ and A is large.
- (e) (H3′) with T = 2C₁′C₄₀s and M = ⌈A^{1/10}⌉ is applicable: 3e^{−T/C₁′} = 3e^{−2C₄₀s} ≤ e^{−C₄₀s} and C₁′M ≤ 3N⁰. Each phase already has one bad interval, so there is no other one. For |n| > M/2 Lemma 4.2 (b) is used; M/2−32k_A ≥ 4k₀.

**Lemma 5.3.**
- (a) (H3′) with T₁ and M = ⌈κ^{3/2}⌉: ς ≥ 3e^{−T₁/C₁′} (1/20 > 1/30) and C₁′M ≤ κ^{1.6}. The bad interval of each phase is in [−(2C₇+2)T₁,(2C₇+2)T₁], and C₄₁ ≥ 2C₇+3. q_± by (H1). (H2) is valid for complex (x,e).
- (b) Decay from the edge loss of the whole end window. Lemma 2.3 with D = 2C₄₁T₁ (allowed, since T₁ ≫ log κ) gives a gap ≥ exp(−2C₂₂C₄₁T₁) > 32d_\*. For complex x Bauer–Fike: the matrix moves by ≤ C_vd = d_\*/8, and h_{Λ_α}(X_α) is self-adjoint. So exactly one eigenvalue in |e−e₀| < 8d_\*, all others at a distance ≥ 15d_\*.
- (c) |E_α″| ≤ 16C_v/d on |x−X_α| ≤ d/2, so |E_α′−a_α| ≤ Cd^{1/2}+e^{−3γκ} ≤ σ/4 on |x−X_α| ≤ d^{3/2} (d^{1/2} ≪ σ², since 1/20 > 1/40). Rouché: the image of |x−X_α| ≤ r contains the disc of radius ½σr; for r = ⅛d^{3/2} this radius is ≥ 2d².
- (d) Λ_♭^i (half lengths 15κ–17κ) is contained in Λ_b^i (20κ), so the eigenvector restricted to Λ_♭^i has a relative error ≤ 2e^{−5γκ}; then (B2), (B4) and the first statement of (c).

**Lemma 5.4.** If the assertion is false, then the three phases z, x_b, x_j satisfy the distance condition of (H3′) with M = ⌊2C₇T⌋ and T/2: for the pairs with z because 1/(3C₁′) < 1/(2C₁′) and C₁′M ≤ C₄₄T; for the pair x_b, x_j because ς/2 ≥ 3e^{−T/(2C₁′)} (T ≥ 𝔏^{1/10}, 1/10 > 1/30) and C₁′M ≤ κ^{1.6} (T ≤ γκ). Each phase has a bad interval in [−2C₇T,2C₇T]. Three bad intervals contradict (H3′).

**Lemma 5.5.** (a) (2.3) and Lemma 5.2 (c). (b) Lemma 2.2 (c) with M = 2A needs 𝗅_{2A}⁴ ≤ T₂, that is 𝗅_{2A} ≤ T₃; true. The site n = m+k satisfies |n| ≤ A+(C₂₁+C₄₄)T₂ ≤ 2A.

**Subsection 5.4.** The largest denominator q ≤ A^{0.1} is ≥ A^{0.09} by (2.3), and 2/q ≤ d². The edge losses are those of Lemma 5.3 (a) at the phase x+m₊ω−p, whose distance from X_α is ≤ 2d^{3/2} ≤ e^{−2T₁}−d₂ (C₄₂ > 2).

**Lemma 5.6.** Resonant sites near m₊ and −m₋ are excluded by Lemma 5.2 (c) (other class) and by (2.3) (same class). So all resonant sites within C₄₅T₂ of Λ are in 𝒦. For windows that contain an end of Λ, (H8) (c) is used with an overlap ≥ 9κ and 9γκ ≥ 6T₂+3. If 𝒦 = ∅, both one-sided estimates together give |φ| < max|φ| everywhere, a contradiction.

### Section 6

**Lemma 6.1.** (a) from Lemma 5.2 (c). (b) (X_j¹)′ and −(X_b¹)′ have the same sign and modulus ≥ 1/C, so the image of 𝖩 has length ≥ cd⁶ ≥ 3/q with q ∈ [d^{−6.9},d^{−7}].

**Proposition 6.2.**
- *Step 1.* (1a): b-resonance gives ‖nω‖ ≤ r₄+2r₂+(2/σ)A^{−1/2} ≤ A^{−0.49}, and (2.3) gives ‖nω‖ ≥ cA^{−0.4545} for 0 < |n| ≤ A^{0.45}; the same for n−n₁, |n−n₁| ≤ 2A^{0.45}. (1b): every unit eigenvector for |e−e₁| < A^{−1/2} is within e^{−7γκ} of span(φ_b,φ_j); so there are exactly two. The other eigenvalues of the small boxes are ≥ 7d_\* away from e. For complex t the resolvent on |z−e₁| = ½A^{−1/2} has norm ≤ 4A^{1/2}. (1c): R_w(h−w) = 1−Π is correct (partial fractions and Cauchy's formula). (1d): 1.5σ|t−t₁| ≤ |u₁| ≤ C|t−t₁|; Lemma 2.3 with D = 2|n₁| gives D₁ ≥ e^{−4C₂₂|n₁|} for real t; two zeros in |t−t₁| < e^{−γκ}; σ² ≤ |H| ≤ C by the maximum principle for H and 1/H; (6.3) follows.
- *Step 2.* (B5) is used at *every* t ∈ 𝖳_♭ with |t−t₁| ≤ 2r₂, with t in the role of t₀. The points are in [−ρ_♭/8,ρ_♭/8], since |t₀| ≤ ρ_♭/16 and |t₁−t₀| ≤ ¼d^{3/2}. Restriction to Λ¹, Λ² costs 4e^{−γM₂/8}, and exp(−A^{0.44}) ≪ e^{−c₅M₂}. So c₅ = γ/9 is possible.
- *Step 3.* Without a j-resonant site in Λ² only the site 0 can be resonant in Λ², and Lemma 5.6 with 𝒦 = {0} gives one eigenvalue λ⁰ in |e−e₁| < ½r₃² for |t−t₁| ≤ r₃³. The errors r₄, exp(−κ^{0.85}), r₃³, (2/σ)r₃² are all ≪ r₃. (2λ⁰−s₁)²−D₁ = 4(λ⁰−λ₁)(λ⁰−λ₂) is an identity. On |t−ζ| = ½|Im ζ| we have |t−ζ̄| ≥ (3/2)|Im ζ|, so |D₁| ≥ ¾σ²|Im ζ|². Rouché: an even number equals 1; contradiction. |n₂|, |n₂−m₊|, |n₂+m₋| > κ^{1.6} by Lemma 5.2 (c), so n₂+Λ_j² ⊂ Λ².
- *Step 4.* For particle 2 all estimates of (1a)–(1c) hold with the additional error r₃ ≪ r₂. |u₂(t)−u₂(t₁)| ≥ |μ|·1.5σ|t−t₁| ≥ cσ²|t−t₁|. The text correctly does not claim (1d) for particle 2.
- *Step 5.* U²−V²D₁ = 4(P²−s₁PV+p₁V²) = 4∏\_{i,k}(λ_i^{(1)}−λ_k^{(2)}), four times the resultant of the two quadratic polynomials; so (6.5) is natural and correct. On each circle |t−ζ| = ρ′ the function V²D₁ has an odd number of zeros and U² an even number; so |V| ≤ e^{−c₈M₂/4} at some point. The use of (H11) is correct: ≤ Ch zeros, a circle with a distance ≥ cρ″/h from all of them exists in [½ρ″,ρ″], log h ≤ 𝔏 ≤ |n₁|. So h ≥ c₉M₂/|n₁| ≥ c₉A^{0.39} and |V| ≤ exp(−A^{0.385}). Then |D₁^{1/2}−D₂^{1/2}| ≤ exp(−½A^{0.383}), and (c) follows.
- *Step 6.* L_i(λ_k) = ℓ̃_i(e₁)+O(A^{−1}): λ_k is within e^{−γκ} of S_i, where L_i = ℓ̃_i, and L_i, ℓ̃_i are continuous enough by (H2). Lower bound: see (b) above. Upper bound: u_i changes sign in |t−t₁| ≤ r₂/16, so φ₁ moves from one site to the other, and at some t it has half of its mass on each side; there ε/3 ≤ |𝗐(⌊n/2⌋)| ≤ exp(−Ln+CT₂). If |n₂| were of order A^{0.4}, its gap would be ≪ exp(−A^{0.38}), and (c) would contradict the lower bound exp(−A^{0.02}) for particle 1; so the quotient of the minima is in [½,2].

### Section 7

**Lemma 7.1.** g is defined on |t−t₁| ≤ d/2 (arguments within d of X_j¹, X_j²) and |g| ≤ d_\*. For r₂/32 ≤ |t−t₁| ≤ r₂/16 the separation |u_i| ≥ cσ²r₂ is much larger than exp(−A^{0.38}) and exp(−κ^{0.88}); so the numbering (7.2) is forced. (H10) with R = d/2 and p = r₂/(8d) costs a factor C𝔏, and κ^{0.01} = 𝔏^{0.6A₀+10} pays for it. The last step uses the first statement of Lemma 5.3 (c) (see F2).

**Proposition 7.2.** Crossings at ξ+g_k exist because |e₁−e₀| ≤ d₂/4 and |g_k| ≤ d⁴. q₁ < d^{−4}, |g₁| ≥ d⁵, q₂ < d^{−5}, det = ±1. |q_k′|, |p_k′| ≤ Cd^{−7}. P(ω) = (g₁′−μg₁)g₂−(g₂′−μg₂)g₁. Unique factorization in Q[X] gives one ϱ for both k. The general case follows from (7.4) and (2.3): a non-zero element of Γ with |n| ≤ CA^{1/100} has modulus ≥ cA^{−0.0102} ≫ r₃^{1/2}.

**Proposition 7.3.** By (7.3) the numbers |n(ξ₂′)| and n(ξ₂) differ by at most Cd^{−7}, and (C₅₀T₂+Cd^{−7})/(½A^{1/100}) ≤ A^{−1/200}.

---

## 5. Constants and scales

### 5.1 Order and dependence

All constants depend only on v₁, v₂, ω, E and e_∞. None depends on A, t₀, e₀ or on a crossing. Each line uses only constants of earlier lines.

| Constant | Chosen in | Depends on / condition |
|---|---|---|
| γ, J, A₀, C₁, C₇, C₁₁, C₁₂ | [H] | v₁, v₂, ω |
| C₂₀, C₂₁, C₂₂, C₃₀ | (H2), 2.2 (c), 2.3, (H6) | constants of [H], sup of the potentials |
| ϱ₀, y₁ | Lemma 3.1 | e_∞ |
| C₁′ | (H3′) | y₁, constants of [H] |
| C₄₀ | 5.2 (d) | > 6C₁₂ |
| C₄₃ | 5.2 (e) | C₁′, C₄₀, C₇, γ |
| C₄₁ | 5.3 (a), (b) | ≥ 2C₇+3 and ≥ C/γ |
| C₄₂ → d_\*, d, d₂ | 5.3 (b) | > 2 and > 2C₂₂C₄₁ |
| C₄₄, c₄₄ → r₄ | 5.4 | 2C₁′C₇, 1/(3C₁′) |
| C₄₅ | 5.5 (b) | C₂₁+C₄₄ |
| C₄₆ | 5.6 | C₄₅, sup L_i |
| C₄₇ | 6.2, Step 1 | C₂₂ |
| c₅ | 6.2, Step 2 | γ |
| c₆, c₈ | 6.2, Steps 3, 5 | c₅ |
| c₉ | 6.2, Step 5 | c₈, C₄₇, constant of (H11) |
| C₅₀ | 6.2, Step 6 | C₄₆, sup L_i |

### 5.2 Scales (functions of A only)

- Lengths: k_A = 𝔏^{1/(100A₀)} ≪ T₁ = 𝔏^{1/20} ≪ 𝔏 ≪ T₃ = 𝔏^{A₀+20} ≪ s = 𝔏^{2A₀+30} ≪ κ = 𝔏^{60A₀+1000} ≪ κ^{1.6} ≪ d^{−7} = exp(C𝔏^{1/20}) ≪ A^{1/100} ≪ M₂ = A^{0.4} ≪ N⁰ ~ A^{1/2}; also T₂ ≤ 𝔏^{4A₀+21} ≪ κ^{1/2}.
- Small numbers: ρ_♭ ≫ exp(−𝔏^{1/45}) ≫ σ = exp(−𝔏^{1/40}) ≫ ς = exp(−𝔏^{1/30}) ≫ d ≫ d₂ = d² ≫ r₂ = 1/A ≫ r₃ = exp(−𝔏^{A₀+10}) ≫ |complement of 𝖳_♭| ≫ r₄ = e^{−c₄₄T₃} ≫ e^{−s} ≫ e^{−γκ} ≫ e^{−C|n₁|} (for |n₁| ≥ κ^{1.6}) ≫ e^{−cM₂}.

I checked the 40 comparisons between powers of 𝔏 that Sections 5–7 use with exact fractions, for A₀ = 2, 2.05, 2.1, …, 102, and for 1000 and 10000 (`scales.py`). All are true.

---

## 6. Second derivations

### 6.1 Parity step, Step 3 of Proposition 6.2, without complex zeros

Suppose that particle 2 has no j-resonant site in Λ². Then λ⁰(t) exists as in the text. By (H10), used for the holomorphic function (λ⁰−λ₁)(λ⁰−λ₂),

  |λ⁰(t)−λ₁(t)|·|λ⁰(t)−λ₂(t)| ≤ e^{−c₆M₂} for **all** real t in I′ = [t₁−½r₃³,t₁+½r₃³].

By Lemma 2.3, λ₂−λ₁ ≥ e^{−2C₂₂|n₁|} > 2e^{−c₆M₂/2} on I′. So for every t ∈ I′ exactly one k = k(t) satisfies |λ⁰−λ_k| ≤ e^{−c₆M₂/2}. The sets {k(t) = 1} and {k(t) = 2} are closed, disjoint and cover the interval I′. Hence k is constant.

Now look at the ends t_± = t₁±½r₃³. There λ⁰ = E_b²(y_\*+μt)+O(e^{−5γκ}) = E_b¹(x_\*+t)+O(exp(−κ^{0.88})) by the proof of Lemma 5.3 (d). By (1c), λ₁ and λ₂ are the smaller and the larger one of E_b¹(x_\*+t), E_j¹(x_\*+t+ξ), up to e^{−2γκ}. The difference u₁ of these two numbers has modulus ≥ ¾σr₃³, much larger than all errors, and *different signs* at t₊ and t₋. So λ⁰ is near the lower eigenvalue at one end and near the upper one at the other end. This contradicts the constancy of k. ∎

Apart from (H10) and (1c) this proof uses only real t and the lower bound of the gap. It shows the content of the parity argument: a single eigenvalue of particle 2 follows E_b, but the eigenvalues of particle 1 do not cross, and the gap of particle 1 is much larger than the error of the relation.

### 6.2 Comparison step, Step 5, by monodromy and capacity

Let F(t) = ∏\_{i,k}(λ_i^{(1)}−λ_k^{(2)}), the resultant, holomorphic on |t−t₁| ≤ 2r₂. By Step 2 and (H10), |F| ≤ η⁴ on |t−t₁| ≤ r₂ with η = e^{−c₈M₂/4}.

*One point on each circle.* Let ½ρ″ ≤ ρ′ ≤ ρ″ and t(θ) = ζ+ρ′e^{iθ}. Because D₁ has exactly one simple zero inside, the eigenvalue of particle 1, followed continuously as z(θ), satisfies z(θ+2π) = the other eigenvalue. So z is a continuous function on R/4πZ. Let Σ be the closed set of all θ ∈ R/4πZ for which z(θ) has a distance ≤ η from at least one of the two eigenvalues of particle 2 at t(θ). From |F| ≤ η⁴ we get Σ∪(Σ+2π) = R/4πZ. The circle R/4πZ is connected, so Σ∩(Σ+2π) ≠ ∅. Hence at some t(θ) *both* eigenvalues of particle 1 are within η of eigenvalues of particle 2. They have a distance |D₁|^{1/2} ≥ e^{−C|n₁|} > 2η from each other, so these are two different eigenvalues of particle 2, and |V| ≤ 2η at this point.

*From points to a disc.* Let 𝖹 be the compact set of all t with ½ρ″ ≤ |t−ζ| ≤ ρ″ and |V(t)| ≤ 2η. The map t ↦ |t−ζ| is a contraction of 𝖹 onto [½ρ″,ρ″], so cap(𝖹) ≥ ρ″/8. Let ν be the equilibrium measure of 𝖹 and p its Green potential in D(t₁,r₂). Then p ≤ log(16r₂/ρ″) everywhere (Frostman), p = 0 on the boundary, and p ≥ ½ on |t−t₁| ≤ r₂/2, because 𝖹 is very close to t₁. With |V| ≤ C the maximum principle gives for |t−t₁| ≤ r₂/2

  log|V(t)| ≤ log C − log(1/(2η))/(2log(16r₂/ρ″)) ≤ log C − c M₂/|n₁|.

This is the bound of the text, obtained without (H11) and without counting zeros of U² and V²D₁. ∎

### 6.3 Rigidity (Proposition 7.2) by endomorphisms of Γ

Fix a crossing ξ⁰ at an energy with |e−e₀| ≤ d₂/4 and |n(ξ⁰)| ≤ d^{−7}. For g ∈ Γ with |g| ≤ d⁴ and |n(g)| ≤ d^{−5} there is a crossing ξ⁰+g; put φ(g) = (ξ⁰+g)′−(ξ⁰)′ ∈ Γ. By (7.4), |φ(g)−μg| ≤ 2r₃; by Proposition 6.2 (a), |n(φ(g))| ≤ Cd^{−7}.

Take g₁, g₂ from two consecutive convergents as in the text. Their determinant is ±1, so (g₁,g₂) is a **Z-basis of Γ** = Zω+Z. Let Φ: Γ → Γ be the homomorphism with Φ(g_k) = φ(g_k). The numbers ω and 1 are integer combinations of g₁, g₂ with coefficients of modulus ≤ Cd^{−5}. So

  |Φ(ω)−μω|, |Φ(1)−μ| ≤ Cd^{−5}r₃.

Write Φ(ω) = aω+b and Φ(1) = cω+e with integers a, b, c, e of modulus ≤ Cd^{−12}. Then

  |Φ(ω)−ωΦ(1)| = |−cω²+(a−e)ω+b| ≤ Cd^{−5}r₃ ≪ c_ω(Cd^{−12})^{−8}.

By (ω1) this polynomial is 0: c = 0, b = 0, a = e. So Φ is the multiplication by the *integer* ϱ := e, and |ϱ−μ| ≤ Cd^{−5}r₃ ≤ r₃^{1/2}. As cσ ≤ |μ| ≤ 1, ϱ = ±1. In particular φ(g_k) = ϱg_k, and the general statement (7.3) follows from (7.4) and (2.3) as in the text. ∎

*Meaning.* A relation gives an approximate endomorphism of the group Γ. If ω is not quadratic, the endomorphisms of Γ that are multiplications by real numbers are the multiplications by integers; (ω1) is the quantitative form of "ω is not quadratic". For ω = (√5−1)/2 the multiplication by ω maps Γ into itself (ω² = 1−ω), and it sends nω−p to −(n+p)ω+n. So a hypothetical relation with μ = ω, |n₂| ≈ (1+ω)|n₁| and L₂ = ωL₁ is compatible with Proposition 6.2 and with (7.4). Only (ω1) excludes it, so this condition is really needed for the method.

### 6.4 Proposition 7.3 without the lower bound in Lemma 5.1 (iii)

Let 𝖩 ⊂ [e₀−d₂/2,e₀+d₂/2] be an interval of length d₂/8 with a distance ≥ d₂/8 from e_∞; such an interval always exists. By Lemma 6.1 (b) there is a crossing (e₂,ξ₂) with e₂ ∈ 𝖩 and n(ξ₂) ∈ [½A^{1/100},A^{1/100}]. As in the text |ℓ̃₁(e₂)−ℓ̃₂(e₂)| ≤ A^{−1/200}. If the difference had order m at e_∞, it would be ≥ c(d₂/8)^m = exp(−C_m𝔏^{1/20}) ≫ A^{−1/200}. Same conclusion. ∎

---

## 7. Numerical tests (evidence, not proof)

Scripts and outputs are in `checks/one-exceptional-energy-2`. N1 and N2 use 1100–1400 bits.

**N1. Almost Mathieu operator, v = 2λcos 2πx, λ = 2 and 3, ω = (√5−1)/2 and 2^{1/3}−1** (`gap_amo`). By symmetry X_j = −X_b, and a double resonance at the distance n₁ is 2x+n₁ω ∈ Z; the gap is the splitting of the even and the odd state. 112 cases, n₁ = 10, …, 300. L = log λ. In all cases −log(gap)−L|n₁| is between 0.27 and 9.03.

| λ | ω | n₁ | L·n₁ | −log(gap) | quotient |
|---|---|---|---|---|---|
| 2 | golden | 30 | 20.79 | 23.77 | 1.143 |
| 2 | golden | 100 | 69.31 | 73.06 | 1.054 |
| 2 | golden | 300 | 207.94 | 213.80 | 1.028 |
| 2 | 2^{1/3}−1 | 300 | 207.94 | 215.00 | 1.034 |
| 3 | golden | 30 | 32.96 | 35.20 | 1.068 |
| 3 | golden | 100 | 109.86 | 113.04 | 1.029 |
| 3 | golden | 300 | 329.58 | 334.88 | 1.016 |

So the gap has the size e^{−L|n₁|} from above and from below.

**N2. No symmetry, energy-dependent L: v = 2λcos 2πx+2βsin 4πx** (`crossing_general`), (λ,β) = (2,0.15), (3,0.3); n₁ = 12, −17, 23, −31, 40, 60, −85, 120; 24 crossings found by solving E_b(x) = E_j(x+n₁ω).
- The two slopes have opposite signs in all 24 cases; the numerical acceleration at e₁ is 1.000.
- −log(gap)−L(e₁)|n₁| is between 0.50 and 5.76, although L(e₁) varies between 0.691 and 0.727 (first pair) and between 1.088 and 1.149 (second pair). So the rate is L(e₁), as in Step 6.
- The complex zero ζ of D₁ was computed: Im ζ = gap/|a_b−a_j| to 8 digits; the winding number of D₁ on |t−ζ| = ½Im ζ is 1.000000; min|D₁| on this circle is 0.750·gap². This agrees with "simple zero" and with the bound ¾σ²|Im ζ|² of Step 3.

**N3. (ω1)** (`rigidity_test`). For the golden mean X²+X−1 gives 0. For 2^{1/3}−1, π−3 and e−2 the minimum of |P(ω)| over degree ≤ 2 and height ≤ 160 is 1.2·10⁻⁵, 4.3·10⁻⁶, 3.1·10⁻⁶, far above H^{−8}.

**N4. Number of classes** (`two_classes`, `accel_check`; double precision). v = 6cos 2πx+0.6sin 4πx: one class with positive and one with negative velocity at 400 of 400 test energies, slope of L(e,·)/(2π) near 0 equal to 1.00. v = 12(cos 2πx+cos 4πx), −12 < e < −1: 2+2 classes at 364 and 1+1 at 36 of 400 test energies, slope 2.00 at four test energies; the same potential has slope 1.00 at four test energies between 1 and 23. (In a second sample the energies with 1+1 classes were all between −11.4 and −8.0, and nothing changed with a finer grid and a larger box.)

---

## 8. Attempts to break the statements

| Example | Result |
|---|---|
| v₂ = v₁ = 2λcos 2πx, E = 0 | h₂(y) = h₁(y+½): a perfect relation with μ = 1, n₂ = n₁, and by the symmetry of the cosine also one with μ = −1, n₂ = −n₁. L₁ = L₂. Consistent; E = E₀. |
| v₂(x) = E−v₁(−x) | h₂(y) is unitarily equivalent to h₁(−y): μ = −1, n₂ = −n₁+const. So both values of ϱ occur. Consistent. |
| Almost Mathieu with λ₁ ≠ λ₂ | ℓ̃_i = log λ_i are constant. Proposition 6.2 (b) would force \|n₂\|/\|n₁\| → log λ₁/log λ₂ ≠ 1, and (7.3) forces the limit 1. Excluded by Proposition 7.3. |
| Hypothetical relation with L₂ = 2L₁, n₂ = n₁/2, μ = ½ | Compatible with Step 6 for even n₁. Excluded by Proposition 7.2: ξ⁰+g is a crossing for both elements g of a Z-basis of Γ, so odd n₁ occur too, and ϱ must be an integer. |
| Hypothetical relation with μ = ω for the golden mean | Not excluded by the method, but excluded by the assumption (ω1); see 6.3. |
| v₂(x) = E−v₁(2x) | h₂(y) has the orbit v₁(2y+2nω), so it is an operator with frequency 2ω. L₂(e,·) has slopes in 2·2πZ, so the acceleration on the spectrum is ≥ 2 and the assumption fails. |
| v₁ with period ½ | Classes come in parallel pairs X, X+½; acceleration ≥ 2; assumption fails. |

**Where does the argument fail for acceleration 2?**
1. *Lemma 3.1.* One is the smallest possible acceleration on the spectrum, so it is locally constant there. An energy of acceleration 2 can have energies of acceleration 1 nearby; then L is no longer the restriction of one holomorphic function ℓ̃ to the spectrum near e_∞, and Step 6 and Proposition 7.3 lose their basis.
2. *(H3′).* It allows up to 4 bad intervals, so up to 4 classes, two with each sign (seen numerically in N4). Lemma 5.3 (a) then needs lower bounds for the distances of *all* pairs of classes. The proof of Lemma 5.2 (c) gives them only for pairs that contain b, because the information (B1)–(B6) of the base is known only near b.
3. *Section 6.* For two classes with velocities of the same sign, a_b−a_α can be very small or 0. Then u₁ need not have a simple zero, X_α−X_b need not be monotone, crossings need not exist (Lemma 6.1 (b)), and D₁ need not have two simple zeros.
4. *Section 7.* The partner of a crossing b–α can be a crossing b–α′ with another class α′ for different ξ, so ξ ↦ ξ′ need not come from one homomorphism of Γ.

Subsection 11.3 (a) of the text names point 1 and the existence of more than two classes. It does not mention point 3 (see F6).

---

## 9. Quotations; what is outside my part; what I did not check

**Quotations used in Sections 5–7.** (H1)–(H11), [H], Lemma 3.7 (ii), (iii), and (B1)–(B6) were compared with [H] (Lemmas 3.2–3.8, 8.2, 8.3, 8.5, 9.1, Propositions 7.3 and 8.4). They are quoted correctly, and their hypotheses hold where they are used. In particular:
- *Reflection of particle 2.* h₂(y) at the energy e is E−h_{v₂}(y) up to conjugation with (−1)^n; losses, moduli of eigenvectors and local values are the same. The velocities are computed with w₂ = E−v₂ throughout.
- *Use of a proof instead of a statement.* (H3′) uses the proof of [H], Lemma 3.2, with 1 and y₁ in the places of J and y_b. This is correct, because the proof uses the slope bound only at the energy e and in |y| ≤ y₁. (B4) for complex t is what the proof in [H] gives.

**Outside my part.** Sections 2–4: re-derived, no error found (this is the part of `AUDIT-ONE-EXCEPTIONAL-ENERGY-1.md`). Sections 8–11: Lemma 7.1, (7.2), (7.3), Proposition 6.2 (c), the proof of Lemma 5.3 (d) and Lemmas 5.5, 5.6 are used there exactly as they are proved; (T1)–(T3) agree with [H], Lemmas 6.2 (i), (ii) and 5.1 (i). I found nothing wrong there, but my check of Sections 8–11 is less detailed than that of my own part.

**Not checked.** The novelty and credit statements; the cited papers themselves ([A], [BK], Ge–Jitomirskaya, Ge–Jitomirskaya–You); the proofs in [H] and [GP2] (taken as given); the text for the sheet of the problem.
