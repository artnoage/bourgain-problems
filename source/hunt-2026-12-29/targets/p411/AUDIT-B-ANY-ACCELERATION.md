*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. Sections 1 to 9 of the report are about version 1 of `NOTE-ANY-ACCELERATION.md`, Section 10 is about version 2. The five findings on version 1 are repaired in version 2, and the three optional points of Section 10.5 are carried out in the published version. Items 1 to 47 and N1 to N3 are the entries of the author's list of the changes from version 1 to version 2; this list and version 1 are not published. The programs are in `checks/any-acceleration-audit-b`. Some older files are missing: `test_lemma51b.py`, which `mc_check.py` needs, `test_bw2_fn.py`, which `test_rel.py` needs (its functions are also in `test_bw2.py`), and the program for the test in random discs in Section 6. `scales4.py` uses more values of γ and J than Section 4 (d) names. sha256 of the original report: cfb4dd943997c14b2bd7b9b751d22d529f4cc45aeb58e02152f226c574f7a178.*

# Audit B of `NOTE-ANY-ACCELERATION.md`: Sections 5, 6, 7

30 December 2026.
Object: version 1 of `NOTE-ANY-ACCELERATION.md`, 127915 bytes, sha256 f4592a5b57fdaae7f7a0e8bfaf598c5046b3af07673861247486fd23d5dafd9f (hash checked).
**My verdict refers to version 1.** (Version 2 did not exist when I finished; see Section 9.)
**Added later on 30 December: version 2 is checked in Section 10. The verdict there refers to version 2: Sections 5–7 are VALID, no finding is open.** Sections 1–9 are unchanged and refer to version 1.
Sections 1–4 were used as stated. I have not looked for, and not seen, any report of other AI agents on this text.

## 1. Verdict

| Statement | Verdict |
|---|---|
| Section 5, setting; Lemma 5.1 (i) | **VALID** |
| Lemma 5.1 (ii) | **VALID** |
| 6.1 window systems, (6.2) | **VALID** |
| 6.2 frames, (6.3), positivity and superharmonicity of 𝗉 and 𝔩 | **VALID WITH MINOR FIXES** (finding 1) |
| Lemma 6.2 (i), (ii), (iii) | **VALID WITH MINOR FIXES** (finding 2: a factor 2 in one line of the proof) |
| Lemma 6.3 | **VALID** |
| Lemma 6.4 | **VALID WITH MINOR FIXES** (finding 3: range of κ in the statement) |
| Proposition 6.1 | **VALID** |
| Proposition 6.5 | **VALID WITH MINOR FIXES** (finding 4: choice of e_s, and K for the long window) |
| Remark 2 = (6.4); Remark 1 | **VALID** |
| Lemma 7.1 | **VALID** |
| Lemma 7.2 | **VALID WITH MINOR FIXES** (finding 5: disjoint intervals) |
| Proposition 7.3 | **VALID** |
| **Sections 5–7 as a whole** | **VALID WITH MINOR FIXES** |

There is no gap. All five findings are slips of one line each; no statement, no exponent and no later use changes. I re-derived every step; for the transfer lemma I also give a second derivation (Section 5 below), which gives the same constants.

## 2. Findings

**1. Section 6.2, "We may change ρ by a factor in [1,1.01] so that ∂D contains no critical value of π."** D′ = D(t₀,2ρ), 𝒮, η and ρ_κ are defined with ρ before the change, and Proposition 6.1 claims |I| = ℓ(A) exactly. *Cosmetic.* Corrected text: "The map π has only finitely many critical values in the closed disc of radius 1.5ρ about t₀; so there is ρ̃ ∈ [ρ,1.01ρ] such that ∂D(t₀,ρ̃) contains none of them. We keep D′ = D(t₀,2ρ), put D = D(t₀,ρ̃), and apply Section 5 with ρ̃ in place of ρ. The interval [t₀−ρ/2,t₀+ρ/2] is contained in [t₀−ρ̃/2,t₀+ρ̃/2], and all estimates below have room for the factor 1.01." (In the proof of Lemma 6.2 (ii) one then needs 2.02·n_κ^{3/2} ≤ n_κ², which is true as n_κ ≥ 99; the exceptional measure 24ερ̃/c₀ is still ≤ |I|(log A)^{−3}.)

**2. Proof of Lemma 6.2 (i), displayed bound.** For end windows Lemma 3.5 (ii) is used, and its constant is 4, not 2. So the term with max|f| is too small by a factor 2 in the text. *Cosmetic.* Corrected text: "|φ(n)| ≤ 4e^{2c₀min(8d,s₀)+2K}(e^{−γd/4}max|φ|+|W|max|f|). As 16c₀d = 0.08γd and 2K+2 ≤ 0.04γd, the first term is ≤ e^{−γd/8}max|φ|; and 4e^{2K}|W| ≤ e^κ." (This bound contains both cases of Lemma 3.5; the first exponent is −0.25+0.08+0.04 = −0.13 < −1/8.) The statement of the lemma is unchanged.

**3. Lemma 6.4, hypothesis "κ = κ_A".** In Step 2 of Proposition 6.1 the lemma is used with the accuracy A₂ = A^{0.72} but with κ = κ_A ≠ κ_{A₂}. The text says in brackets that the estimates remain true, and this is right. *Cosmetic.* Corrected text: "Let A be large, let κ be an integer with κ_A ≤ κ ≤ (log A)^{A₀+6}, M = …". The proof uses only c₈A ≥ 32κ, κ ≥ C₁₀(K+log M) and |W| ≥ κ; and κ_{A₂} ≤ κ_A ≤ (log A₂)^{A₀+6} for large A.

**4. Proof of Proposition 6.5.** (a) e_s is not defined there. It must be chosen so that also the bad window belongs to it. Insert: "Here e_s is the smallest e ∈ 𝒱_A(s) for which W_k^A has loss ≥ A at (s,e); the set of these (s,e) is closed, so e_s is a Borel function of s." (In Step 2: with 𝒱_{A₂}(s+n₁ω) and W_{k′}^{A₂}.) (b) |W_k^A| = 2C₁₁A+1 is larger than 2M+1 for the M of Lemma 6.4, so K = K_{2M+1} does not cover the window W in the bounds ‖M_W(s,𝖾(q_s))‖ ≤ …e^{|W|L(e_s)+4K−A} and a₁ ≥ 8(|W|η+K+1). Insert: "In this proof M = ⌈2C₁₁A⌉+2, K = K_{2M+1}." (Still [a⁰,b⁰] ⊂ [−M,M], and K ≤ C(log A)^{A₀}.) *Cosmetic.*

**5. Proof of Lemma 7.2, "there is a union S of at most Cm^{12} intervals …".** Lemma 3.7 (iii) is stated for *disjoint* intervals. *Cosmetic.* Insert: "Intervals that meet are united; ν(S) is at most the sum of the ν-measures of the original intervals."

*Outside my part, for the author:* Lemma 3.4 (ii), (iii) use (i) at the energy e+iη_M, which can lie slightly outside 𝖤° if |e| = R₀−1. State (i) for e ∈ 𝖤, |Im e| ≤ 1 (its proof needs only this). It plays no role later, since all energies used are ≤ R₀−2 in modulus.

## 3. What was verified, statement by statement

### Section 5
*Preparations.* For each real t there are finitely many points over t, so for each t only finitely many c₀′ are bad, and Fubini gives a c₀′ that is good for a.e. t; Sard gives regularity. Boundary of 𝒪: if q ∈ ∂𝒪, π(q) ∈ D and 𝗉(q) < c₀′, then q would lie in a component that meets 𝒪, so in 𝒪; hence π(q) ∈ ∂D or 𝗉(q) = c₀′. All boundary points lie on a smooth arc outside 𝒪, so they are regular. The closure of 𝒪 is compact in 𝒰 because 𝒪 is contained in finitely many confined components. So the maximum principle is always applied on a region whose whole boundary is controlled.
*(5.1)* the largest pseudo-hyperbolic distance of two points of [t₀−ρ/2,t₀+ρ/2] is 1/(1+1/4) = 4/5; log(5/4) = 0.2231.
*(5.2)* checked at ramified points: m preimages, each with −(1/m)log|t−π(ζ)|, times the multiplicity m of ζ. *(5.3)* boundary limits: 𝗉 = c₀′ on 𝖪, ω_·(𝖪) → 0 on ∂𝒪∖𝖪. *(5.4), (5.5)*: also right if q, q₀ are in different components, and for q₀ outside the closure of 𝒪; for a.e. s no point over s is on ∂𝒪.
*Φ ≤ Λ_p*: by rearrangement log(2ρ)+1−log(|𝖳|/2) = log(4e/p). Continuity of Φ: domination by log(2ρ/|π(q)−s|), uniformly integrable. *(5.6)*: lower limits at ∂𝒪 (𝔩 ≥ 0, Φ = 0) and at 𝖸 (𝔩 lower semicontinuous, ≥ a; Φ continuous, ≤ Λ_p).
*(i)* 0.223−(1/(10Λ_p))Λ_p > 0.12. *(ii)* ∫_{|t₁−t₀|≤ρ/2}log(2ρ/|z−t₁|)dt₁ ≤ ρ(1+log 4) = 2.386ρ, 2.4/0.1 = 24; 0.12/n_κ ≥ 1/(10n_κ). For ε ≥ c₀ the claim is empty.

### Section 6
*(6.2).* For 2^{i+1}κ ≤ d < 2^{i+2}κ the window [c+2^iκ,c+2^{i+3}κ] has length ≤ 3.5d+1, and n has the distances ≥ d/2 and > d from its ends. Otherwise c′−c < 8d, k ≤ d/2+1, distances ≥ d/2−1 and ≥ 0.875d−1. End windows in the same way.
*Frames.* For q ∈ 𝒰: |e−e_\*| < r_\*, |Im t| < 2ρ ≤ 2y_b, |Im μt| < 2ρ; so (3.3) and the definition of η give 𝗉_W ≥ 0 (‖·‖₂ ≤ 2^{1/2}‖·‖ costs ½log 2 < 1) and 𝔩 ≥ 0. The functions log‖M_W‖₂ and log|row|, log|column| are logarithms of norms of zero-free holomorphic vectors on 𝒮, hence smooth and subharmonic; −log|P²| is superharmonic or ≡ ∞.
*Lemma 6.2.* (ii) e′ is within n_κ^{1/2}(C_vρ+2e^{−2γκ}) of the spectrum of *one* self-adjoint matrix of size ≤ n_κ with real phase x₀+t₀; a connected set of such e′ has diameter ≤ 2n_κ^{3/2}(…) ≤ ρ_κ < r_\*/4; so |𝖾−e_\*| ≤ ¾r_\* on the component, and its closure (over the closed disc) is compact in 𝒰. (iii) Bessel's inequality on Λ^κ.
*Lemma 6.3.* 2|Λ₂|η+K ≤ a₁/4; Lemma 3.4 (ii) with a = a₁/2 ≥ 𝗅²; exponent (0.2+0.01−0.5)a₁/𝗅² ≤ −a₁/(4𝗅²) ≤ −25κ. n₁, n₂, e do not depend on A′. The error of the restricted eigenvector sits on at most 8(J+1) sites, since points at distance exactly 16κ from 𝒞 are already covered by 6.2 (i).
*Lemma 6.4.* e_s is lower semicontinuous (minimum of compact sections); |e_s| ≤ sup|v₁|+3 and |E−e_s| ≤ sup|v₂|+3, so |e_\*|, |E−e_\*| ≤ E_max ≤ R₀−3, as a frame requires; the choice of 𝒞_i(s), a_i⁰, b_i⁰, j_l, j_r is Borel with A^C values; the energy cell costs the factor r_\*; Lusin twice; q_s is continuous in 𝒮, because 𝒮 is unbranched over R and its points over s are the simple eigenvalues. 𝗉_W(q_s) ≤ (2η|W|+2K+𝗅+5)/min(|W|,s₀); sum over C log A windows. 𝔩(q_s) ≥ A−log 2−C𝗅.
*Proposition 6.1, Step 1.* η ≤ 3K_n/n ≤ A^{−1.9}; κ_A/K_n → ∞, so ρ_κ ≤ r_\*^{3/2}; Λ_p ≤ 2A^{1/4}+C(log A)^{A₀}; ε ≤ C(log A)^{−4}; 24ε/c₀ ≤ (log A)^{−3}; a₁ = A/(40n_κΛ_p) ≥ A^{0.75}/(120n_κ) ≥ A^{0.74}; s₀ = A^{0.71} ≤ a₁/(10c₀𝗅²); a₁/(4𝗅²) ≥ A^{0.72}; |Λ₂|η ≤ CA^{−0.9}.
*Step 2.* η ≤ (log A)^{−4A₀−20}; |Λ₂|η/a₁ ≤ C(log A)^{−2A₀−15}; s₀·10c₀𝗅²/a₁ ≤ C(log A)^{−2}; ηA₂/s₀ = (log A)^{−13}; (𝗅+K)/κ ≤ C(log A)^{−5}; log(4e/p) ≤ C(log A)^{A₀}, since |I₁| = e^{−12K_n}; |I₁| ≤ ℓ(A), so 𝖳′ ⊂ [t₀−ρ/2,t₀+ρ/2]; a₁/(4𝗅²) ≥ A^{0.72}(log A)^{−4A₀−7} ≥ A^{0.7}; c₈A₂ ≥ 16κ+C₇A″+3. #𝖥_i ≤ n_κ ≤ (log A)^{A₀+6}, 𝖥_i ⊂ [−A²,A²]. The intervals for E−e_t have length ≤ 2n_κ(C_v|μ||I|/2+e^{−γκ}).
*Proposition 6.5.* 𝔩 ≥ 0 and superharmonic, because (3.3) is uniform in the real part of the phase; so k may be arbitrarily large. 𝔩 ≥ a₁ ≥ 8(|W|η+K+1) gives loss ≥ a₁/2. Lemma 3.8 (iii) is used in the contrapositive form: ½A^{0.74} > C₁₂A^{0.72}, and ½A₂(log A)^{−2A₀−6} > C₁₂A^{0.7}. Both conclusions hold for the same e = 𝖾(q₁). |n₁|, |k′−k| ≤ CA ≤ A².
*(6.4).* ½ℓ(A)(log A)^{−2A₀−12} ≥ e^{−A′^{1/4}} for A′ ≥ (log A)^5, because (log A)^{5/4} is larger than any power of loglog A.

### Section 7
*Lemma 7.1.* |g′| ≥ |k|δ−2C_v′N_j = 1 (Feynman–Hellmann); area formula; R_c is a resultant, a trigonometric polynomial in ω with period 1 of degree ≤ CN_j²m(N_j+|k|) ≤ C_jm⁷|k|, and for a fixed ω a non-zero polynomial in c; CN_j⁴ = C_jm⁸ index choices; total C_jm^{15}|k|e^{−m}, after Chebyshev C_jm^{15}|k|e^{−3m/4}, summable for m ≥ 100log|k|. The null set is a countable union over j and v, and depends only on v₁, v₂. Since C₇, C₁₁ (and so j) depend on ω, it is right to require (G2) for every j.
*Lemma 7.2.* m ≥ 100log|k| from A ≥ (log|k|)^{1.2}; Lemma 3.4 (ii) at the phase x+kω, e^{−A/𝗅²} ≤ e^{−2m}; the two eigenvalues differ by ≤ 4e^{−m}; r, r′ ≤ N_j. Critical values: Q_± have degree ≤ C(r′)²m ≤ Cm⁵ and are non-zero for all but finitely many δ′ since P_e ≠ 0 at simple eigenvalues; at most (2r′+1)(Cm⁵+1) ≤ Cm^{12} intervals; length ≤ C|k|^{−0.95} ≤ |k|^{−1/2}. Lemma 3.7 (ii): 6K_{2M+1} ≤ ½log|k| for M = exp(c(log|k|)^{1/A₀}), c small. Lemma 3.7 (iii): CA·m^{12}·C𝗅_M/M.
*Proposition 7.3.* The hypothesis of 6.5 holds, as e^{−A^{1/4}} ≥ e^{−2A^{1/4}}; W_{k′}^{A′} at the phase t is W_{k′−n₁}^{A′} at the phase t+n₁ω; ≤ CA⁴ pairs; |k|/2 ≤ |k′−n₁| ≤ 2|k|; A′ = A^{0.7} ≥ (log|k|)^{1.4} ≥ (log 2|k|)^{1.2}; A^{24}exp(−c′(log|k|)^{1/A₀}) ≤ exp(−½c′(log|k|)^{1/A₀}) for c ≤ c′/50; and ℓ(A) with loglog A ≤ loglog|k| is larger than both terms.

*General points.* No genericity assumption is used. The only smallness assumptions are "A large", (6.3) and r_* ≥ e^{−A/2}, all stated, and they are satisfied in both steps. I found no sentence in Sections 5–7 that claims more than is proved.

*Quotations.* Sections 5–7 contain no quotation from the companion texts (called [GP2] and [TF] in version 2) and no direct use of (Q6), (Q7) (checked by a text search). The standard facts used (Sard, Lusin, barrier criterion, minimum principle, Vitali, area formula, Borel–Cantelli) are used under their hypotheses.

## 4. Results of the check for five groups of questions, (a) to (e)

**(a) Section 5.** *Branch points:* 𝗉 and 𝔩 are functions on the normalization 𝒮, on which t and e are holomorphic; −log|holomorphic| is superharmonic there also at branch points; (5.2) is right with ramification. *Change of windows:* there is none. All windows are fixed in a frame, and 𝗉 is a finite sum over fixed windows; what depends on s is chosen by pigeonhole before the frame is fixed. *Boundary:* see Section 3 above; the only boundary parts are over ∂D (Green functions vanish) and {𝗉 = c₀′} (harmonic measure ≤ 𝗉/c₀). *All cases:* several components, 𝔩 ≡ ∞ on a component, two q_s in different components, q₀ outside 𝒪, ε ≥ c₀ are all covered.

**(b) Section 6.** *ℓ(A):* comes only from (3.5) with B = 4A₀+20, so C₉ is fixed by γ, J, A₀, C₀′. *Loss exp(−A^{0.7}):* the first step gives A^{3/4−o(1)}, the second loses a power of log A only. *Exceptional t:* 24ερ/c₀ with ε ≤ C(log A)^{−4}. *Killing:* a path that starts at q_s reaches {𝗉 = c₀′} before ∂D with probability ≤ ε/c₀; outside this event the windows give localization near 𝒞. Resonances between sites near 𝒞 are not killed but are sheets of the curve. *Number of sheets:* ≤ 2n_κ by 6.2 (iii), only over real t, which is all that is used. *Constants:* the order γ, J, A₀, C₀′ → C₁ → C₇, C₁₁, C₁₂ → c₀, c₈ → C₁₀ → B, C_B → C₉ → threshold for A is consistent; nothing is used before it is chosen, and nothing depends on E, x₀, y₀, μ, k. *Small μ:* μ enters only through |Im μt| ≤ |Im t| and |μ||t₁−t₀|; for μ = 0 all steps remain true (then P² depends on e only). *Non-connected regions:* harmless, see (a).

**(c) Section 7.** Correct, see above. *Range:* a lower limit for A above log|k| is needed: if k is a denominator of a convergent of ω, then |e_0(x+kω)−e_0(x)| ≤ C/|k| for a local eigenvalue e_0, so for A ≤ ½log|k| the set 𝖡𝖶_A(k) is not small. The text assumes A ≥ (log|k|)², and uses it (transversality needs m ≥ 100log|k|). *Fubini and sums:* for fixed x in ω, then in x, then Chebyshev in ω, then the sum over m ≥ 100log|k| and k; correct.

**(d) Inequalities.** I listed all inequalities of the two steps, of 6.3, 6.5 and (6.4), and checked the exponents by hand (Section 3) and with a small program in logarithmic variables (A₀ = 2, 3, 5, 10; γ = 1, 0.1; J = 1, 2). All hold for large A. The thresholds are enormous (log A between 10⁶ and 10¹⁹ for A₀ ≤ 5 with moderate constants), but the text claims only "A ≥ C".

**(e)** See Section 6 below.

## 5. Second derivation of the most critical step (the transfer lemma)

I consider Lemma 5.1 the critical step: everything in Section 6 and Step 5 of Proposition 8.4 rests on it.

**Part (i), by the minimum over the sheets (different from the text; no Green function on 𝒮).** Let 𝒪′ be the confined component. Define w on π^{−1}(D) by w = min(a, 𝔩+(a/c₀)𝗉) on 𝒪′ and w = a elsewhere. At a point of ∂𝒪′ over D we have 𝗉 = 2c₀ (confinement and continuity), so near it 𝗉 > c₀ and w ≡ a. Hence w is superharmonic on π^{−1}(D), 0 ≤ w ≤ a. Let W(t) = min{w(q) : π(q) = t}. W is lower semicontinuous (π is proper) and superharmonic on D outside the finitely many critical values, where we replace it by its lower limit; then it is superharmonic on D. For s ∈ 𝖳, not critical, the only point of 𝒪′ over s, if there is one, is q_s, and 𝔩(q_s) ≥ a; so W(s) = a. With Φ_D(t) = |𝖳|^{−1}∫_𝖳G_D(t,s)ds ≤ Λ_p the minimum principle in D∖𝖳 (finitely many exceptional points do not matter, W is bounded) gives W ≥ (a/Λ_p)Φ_D. So w(q₁) ≥ W(t₁) ≥ 0.22a/Λ_p. As 0.22/Λ_p < 1, this means 𝔩(q₁)+(a/c₀)𝗉(q₁) ≥ 0.22a/Λ_p, and 𝗉(q₁) ≤ c₀/(10Λ_p) gives 𝔩(q₁) ≥ 0.12a/Λ_p. ∎ (The same constant as in the text.)

**Part (ii), by Brownian motion.** Let X be the lift to π^{−1}(D) of planar Brownian motion, started at q_s with s uniformly distributed in 𝖳 (critical values are polar), τ_D the exit time from D, σ the first time with 𝗉(X) ≥ c₀. Up to σ∧τ_D the path stays in a compact part of 𝒰 by confinement. (1) 𝗉(X) stopped at σ∧τ_D is a non-negative supermartingale, so P(σ < τ_D) ≤ ε/c₀. (2) For real t₁ the expected occupation density at t₁ of the projected path before σ∧τ_D is, by the strong Markov property at σ, equal to |𝖳|^{−1}∫_𝖳G_D(s,t₁)ds−R(t₁), R(t₁) = E[G_D(π(X_σ),t₁);σ < τ_D], and ∫R(t₁)dt₁ ≤ 2.386ρε/c₀ over |t₁−t₀| ≤ ρ/2. (3) By symmetry of the Green function of the killed process this density is Σ_{q₁ over t₁}Φ(q₁), Φ(q₁) the potential at q₁ of the uniform measure on 𝖸 = {q_s}. (4) Let T be the hitting time of 𝖸. Then Φ(q₁) = E_{q₁}[Φ(X_T);T < σ∧τ_D] ≤ Λ_pP_{q₁}(T < σ∧τ_D), and 𝔩(q₁) ≥ E_{q₁}[𝔩(X_T);T < σ∧τ_D] ≥ aP_{q₁}(T < σ∧τ_D). So 𝔩(q₁) ≥ (a/Λ_p)Φ(q₁), and outside a set of measure 24ερ/c₀ one of the at most n_κ points over t₁ has Φ(q₁) ≥ 0.12/n_κ. ∎ This is the argument of the text in other words, and it confirms (5.2)–(5.6) and the constants independently.

**Plausibility of the exponents in 6.1.** If particle 1 has one holomorphic local eigenvalue e(t) without resonances in D, then log|P²_{Λ₂}(y₀+μt,E−e(t))| is subharmonic in D, and the elementary two-constants theorem gives the gain ≥ cA/Λ_p, that is A^{3/4} in Step 1 and A₂/(log A)^C in Step 2, in agreement with the general case with n_κ = 1.

## 6. Attempts to break Propositions 6.1 and 7.3

Reasoned examples:
1. *v₂ = −v₁, x₀ = y₀, μ = 1, E = 0* (also v₁ = v₂ = 2λcos2πx, y₀ = x₀+½). h₂ is unitarily equivalent to −h₁; the relation holds for all t; for Λ₁ = Λ₂ even 𝔩 ≡ ∞. 6.1 is true and trivial.
2. *The same with E = ε ≠ 0.* For A < log(1/|ε|) the relation holds for all t. For larger A two local eigenvalues of h₁(x₀+t) must differ by ε up to 2e^{−A}. This happens only near isolated t; the measure is of the order e^{−A}, and of the order e^{−A/2} if ε is just the minimal gap of an avoided crossing (heuristic count, in agreement with the numerics below). So the hypothesis |𝖳_A| ≥ e^{−2A^{1/4}} is not satisfied, and the sharp transition in A is compatible with 6.1.
3. *μ = 0.* The bound of the density of states alone excludes relations only if A₀ < 4 (it gives exp(−cA^{1/A₀})). For A₀ ≥ 4 there is no contradiction with 6.1: then 6.1 gives relations of accuracy A^{0.7} on a set of measure ≥ ℓ(A)/2, which is impossible by Lemma 3.7 (ii), (iii); so the hypothesis of 6.1 cannot hold for large A (this is Lemma 8.1).
4. *A resonance inside the relation.* If particle 1 has two resonant sites 0, k with |k| ≤ M at the times s ∈ 𝖳, then k ∈ 𝒞₁, both branches are sheets with small 𝗉, and the relation continues on one of them; if the resonance occurs only at other t, it is killed. Both are handled correctly.
5. *Acceleration two, v(2x).* e_k(x)−e_0(x) ≈ ±½‖2kω‖e_0′(x) if 2kω is close to an integer. As ‖2kω‖ ≥ c/(|k|(log|k|)^a), for A ≥ (log|k|)² the set 𝖡𝖶_A(k) contains from this source only small neighbourhoods of critical points of e_0. For A ~ log|k| the statement would fail; it is not claimed.
6. *Constant or nearly constant local eigenvalues.* If |e_0′| ≤ δ on an interval of length l, then Lemma 3.7 (iii) gives a ν-measure ≥ cl/A of an interval of length δl, so l ≤ exp(−c(log 1/δ)^{1/A₀})·CA. Exactly constant local eigenvalues are impossible. This is what Lemma 7.2 uses, and Proposition 6.5 improves it.
7. *Almost ½-periodic potentials* 2λcos4πx+σcos2πx: double resonances for most x as long as e^{−A} > σ. So the constants C in 7.3 cannot be uniform in v; the text claims no uniformity.

Numerics (illustration only, not used in any conclusion):
- Curve e² = t²+0.09 over the unit disc (two branch points inside), 𝗉 = log(4/N) with N the distance in C² from a point near the curve, killing at N = r. Harmonic measure of 𝖹 from a point over t = −0.3, computed with series on the uniformized curve: 0.28928 (r = 0.2), 0.56613 (r = 0.35); an independent walk-on-spheres computation gives 0.28907±0.00026, 0.56632±0.00029; the bounds of (5.3) are 0.687, 0.845. Both sides of (5.5) agree to 10⁻⁶ or better at five points s for r = 0.2, 0.3, 0.35, and max Φ ≤ Λ_p (for example 3.59 ≤ 4.69, 5.16 ≤ 6.30).
- On the same curve, functions W of the type used in the second derivation of (i) satisfy the super-mean value inequality in more than 6000 random discs, also around the branch points.
- Fraction of x with a local value at 0 within ϵ of a local value near k (golden mean, λ = e, |k| ≤ 377; cos2πx, cos4πx, cos2πx+0.7cos4πx, almost ½-periodic, and a potential with a degenerate critical point): decreases linearly in ϵ as soon as ϵ is below the trivial level given by ‖kω‖ or ‖2kω‖. For instance cos4πx, k = 72, ‖2kω‖ = 0.0031: 1.0, 0.50, 0.051, 0.0051 for ϵ = 10⁻¹,…,10⁻⁴.
- Two particles, v₁ = v₂ = 2λcos2πx: on the line y = x+½ the relation holds for all t if E = 0; for E = 10⁻³ (10⁻⁶) it holds for all t at A ≤ 6 (12) and for no sampled t at A ≥ 9 (15); on generic lines the measure decays like e^{−A}, at the top of the spectrum like e^{−A/2}.

None of these examples contradicts 6.1 or 7.3.

## 7. Use of my part in the later sections

I compared each later use with what is proved: Lemma 8.1 (φ_t supported in the fixed set 𝖥₁; the same e_t in the fixed intervals), Proposition 8.4 Step 1 (7.3 for s_N = (𝗓+log N)^{A₀+9}: both limits for s_N hold, since |k| ≥ k_A), Steps 2 and 4 ((6.1) with A′ = 8κ/C₇), Step 5 (frame with 𝒞₁ = 𝒞₂ = {0}, κ/2, s₀ = A^{1/2}(log A)^{−10B_♭}; (6.3), confinement by 6.2 (ii), the one-point hypothesis of 5.1 (i), 𝗉(q₁) ≤ (log A)^{−2} ≤ c₀/(10Λ_p)), Lemma 11.1 ((6.4) and the descent a → (log a)⁵), Theorem H (Lemma 7.1). In all cases the statement that is used is the statement that is proved.

## 8. Limits of this audit

Sections 1–4 were used as stated; I re-derived quickly only the parts of Section 3 on which my part depends ((3.3′), (3.4), (3.5), (3.5′), Lemmas 3.2–3.6, 3.7 (ii), (iii), 3.8), assuming (F1)–(F3), and found nothing wrong except the remark at the end of Section 2 above. The quoted results (Q6), (Q7) and Theorem R were not checked. Sections 8–12 were read only for the use of Sections 5–7.

## 9. Version

At the end of my work version 2 did not exist. The verdict refers to version 1.

## 10. Version 2

Added on 30 December 2026, after Sections 1–9 were finished.
Object: version 2 of `NOTE-ANY-ACCELERATION.md`, 142784 bytes, sha256 4a0798bf7d84ff531b6b18cf86fdc63584e6f2b5c86ea54a3183be76e54be8c8, and the author's list of changes, sha256 d2a836b892984086a55cc274fb8ffd21208fa173fec1598d6e4dcbd634d5a892 (both hashes computed by me). "Item" means an item of this list. The list also names findings of AI agents that read version 1 for the author; I have not read their reports.

**Verdict: Sections 5, 6 and 7 of version 2 are VALID.** This verdict refers to version 2 with the hash above; the verdict in Section 1 refers to version 1. Every statement in the table of Section 1 is VALID in version 2, and no finding is open. As before, Sections 1–4 of the text were used as stated.

In short:

1. The five findings and the remark on Lemma 3.4 are carried out correctly (10.2).
2. The other changes in my part are right (10.3).
3. Nothing else in Sections 5–7 has changed (10.1), and the ranges of κ and K agree with Sections 8 and 9 (10.4).

### 10.1 What has changed

I compared the two texts by program, first without the list. Section 5 is identical, character by character. In Section 6 exactly five paragraphs are different (items 20; 21; 22; 23; 24 and 25), in Section 7 exactly two (items 26; 27). Item 27 is also in my part.

Then I replayed the list. Each of the 47 old passages occurs exactly once in version 1. If they are replaced by the new ones, and N1, N2, N3 are applied (19, 6 and 4 places), the result is version 2, character by character. So the list is complete. N1–N3 do not touch Sections 5–7: the symbols concerned do not occur there.

### 10.2 My findings on version 1

- **Finding 1 (choice of ρ), item 20: correct.** Only D changes; D′, η, ρ_κ and the interval I are kept. The factor 1.01 enters at three places, and there is room at each of them. Λ_p grows by at most log 1.01. Lemma 6.2 (ii) needs 2.02n_κ^{3/2} ≤ n_κ², which is true as n_κ ≥ 99. The exceptional measure is ≤ 24.24ερ/c₀ ≤ ρ(log A)^{−3}, because ε ≤ (log A)^{−3.5}. The change is also harmless for the frames in Step 5 of 8.4.
- **Finding 2 (constant in the proof of 6.2 (i)), item 21: correct.** The new bound contains both parts of Lemma 3.5. First term: 8e^{2K} ≤ e^{2K+3} and 2K+3 ≤ 0.04γd, as d ≥ 16κ ≥ 16C₁₀(K+log M); so the exponent is ≤ (0.08+0.04−0.25)γd = −0.13γd. Second term: 4e^{2K}|W| ≤ e^κ.
- **Finding 3 (range of κ in Lemma 6.4), items 22 and 23: correct**, see 10.3. The new range is larger than the one I had proposed.
- **Finding 4 (a) (choice of e_s), item 25: correct**, see 10.3.
- **Finding 4 (b) (K for the long window), item 24: correct**, see 10.3. I had proposed a larger M; the repair with K_{|W|} is equally good.
- **Finding 5 (disjoint intervals), item 26: correct.** 𝒩 is continuous and non-decreasing, so ν(S) is at most the sum over the original intervals. The sentence stands before Lemma 3.7 (iii) is used, as it should.
- **Remark on Lemma 3.4 (i), item 16: correct.** The proof of (i) uses only Lemma 3.3, (3.3) and L ≤ C, which hold for all e ∈ 𝖤. Part (i) is used only at e+iη_M with |e| ≤ R₀−1 and η_M ≤ 1, and this point is in 𝖤.

### 10.3 The other changes in my part

**Items 22 and 23: every integer κ with C₁₀(K+log M) ≤ κ ≤ c₉A, where c₉ = c₈/40.** I went through every place in 6.1, 6.2 and in the proof of Lemma 6.4 where κ enters.

- *Upper bound.* It is needed only for the window systems. The distance of 𝒞_i from a_i⁰, b_i⁰ and from the ends of Λ_i is ≥ C₇A/(2J+2)−3 ≥ c₈A ≥ 40κ ≥ 32κ+2.
- *Lower bound.* It is part of the definition of a frame, and it is used in Lemma 6.2 (i) and (iii).
- *Lengths.* All windows have |W| ≥ κ; the middle windows have |W| ≥ 28κ, the end windows |W| ≥ 30κ.
- *Estimate of 𝗉(q_s).* For every such κ one has (2η|W|+2K+𝗅+5)/min(|W|,s₀) ≤ 2η+CηA/s₀+(2K+𝗅+5)(1/κ+1/s₀), and there are ≤ C log A windows.
- *No dependence on κ:* the number A^C of possible data, the losses ≤ 𝗅+3, and 𝔩(q_s) ≥ A/2.
- *The condition ρ ≤ y_b of a frame* is not among the hypotheses of the lemma. It follows from (6.3) for large A, since n_κ²ρ < 1/4 and κ → ∞. No change is needed.

So the lemma is true in the whole range. As an illustration I tested 6.1 and (6.2) in exact integers for 8750 random configurations (κ ≤ 7, at most five centres, distances from 32κ on, all j_l, j_r); there was no violation.

**Item 24: K_{|W|} in place of K.** It now stands at all places where the length of W matters. The telescoping sum gives a difference ≤ |W|e^{−A}e^{|W|L(e_s)+1+2K_{|W|}} ≤ e^{|W|L(e_s)+4K_{|W|}−A}. Hence 𝔩(q_s) ≥ A−3K_{|W|}−1 ≥ A/2. If 𝔩(q₁) ≥ a₁, the loss of W is ≥ a₁−2|W|η−K_{|W|}−1 ≥ a₁/2. The condition a₁ ≥ 8(|W|η+K_{|W|}+1) holds in both steps, because K_{|W|} ≤ C(log A)^{A₀}. For the box and the windows of the base state K = K_{2M+1} and 𝗅 = 𝗅_M remain right.

**Item 25: choice of e_s.** The set of all (s,e) with e ∈ 𝒱_A(s) for which W_k^A has loss ≥ A is closed, because {(s,e) : e ∈ 𝒱_A(s)} is closed and the loss is continuous. Its sections are compact, so the smallest element is a lower semicontinuous function of s, hence Borel. The s with a non-empty section are exactly those in the hypothesis of Proposition 6.5. In Step 2, by the conclusion of Step 1, the s with a non-empty section contain for one pair (n₁,k′) a set of measure ≥ A^{−3}|I₁|, as the text says.

**Item 27: the polynomials ṽ_m.** Right. The Fourier coefficients of v decay exponentially, so for large C_v′ the partial sums are real and satisfy both bounds for all m ≥ 1. Then 𝖦 depends only on v₁, v₂.

**Item 19 (in 4.1, but it concerns η in (6.3)).** Right. η has to bound the variation of L₁ and of L₂; with the same K_n for both particles and ϖ the maximum of the two functions, (3.4) and (3.5) hold. (Items 19 and 27 are two small points that I had not listed for version 1.)

### 10.4 κ and K at the places where my part is used

| Place | Accuracy | κ in the frame | K | C₁₀(K+log M) ≤ κ ≤ c₉·accuracy |
|---|---|---|---|---|
| 6.1 and 6.5, Step 1 | A | κ_A = ⌈(log A)^{A₀+5}⌉ | K_{2M+1} ≤ C(log A)^{A₀} | holds |
| 6.1 and 6.5, Step 2 | A₂ = A^{0.72} | κ_A | the same bound | holds |
| 8.4, Step 5 | A^{1/2} | ⌈κ/2⌉ with κ = ⌈(log A)^{B_♭}⌉ | K_{8N⁰} ≤ C(log A)^{A₀} | holds |

**8.4, Step 5.** There the boxes are given, and only the proof of Lemma 6.4 is used. So I checked the conditions of the frame, with ⌈κ/2⌉ in place of κ, one by one:

- s₀ = A^{1/2}(log A)^{−10B_♭} ≥ ⌈κ/2⌉, and the distance of 0 from the ends is ≥ N⁰ ≥ 32⌈κ/2⌉.
- The boxes lie in [−M,M] with M ≤ 4N⁰−1, so K_{2M+1} ≤ K_{8N⁰}, the K of the text.
- (6.3) holds, since ρ_κ ≤ Cκ²(g²+e^{−γκ}) < g/16 = r_*/4.
- Lemma 6.2 (i) gives decay for |n| ≥ 16⌈κ/2⌉, and 16⌈κ/2⌉ ≤ 8κ+8 < 15κ ≤ q_i, as the comparison with Λ¹_♭ requires.
- 𝗉(q₁) ≤ (log A)^{−2} ≤ c₀/(10Λ_p), since Λ_p ≤ 3k_A² ≤ (log A)^{1/10}.

**Section 9.** K = ⌈r^{−10}⌉ and 𝖪 are new numbers, and 9.1 says so. No lemma of Sections 5–7 is applied directly in Sections 9 and 10. So there is no conflict of notation.

**Item 28 (C₁₃ = A₀²+2).** Right. ℓ(A) ≥ e^{−𝗓}, because A₀²+2 > A₀. The proof of Lemma 8.1 gives |μ| ≥ exp(−C(loglog A)^{A₀²}), which is ≥ e^{−𝗓}. Proposition 7.3 can be applied with s_N = (𝗓+log N)^{A₀+9}: the lower limit (log|k|)² ≤ s_N is clear, and log s_N ≤ C(log 𝗓+loglog N) ≤ c(log|k|)^{1/A₀}, because log|k| ≥ log N ≥ δ₁loglog A and log 𝗓 = C₁₃logloglog A.

**Items 30 and 31 (admissible boxes, 20κ ≤ N,N′ ≤ 4N⁰).** Right. Such a box contains Λ¹_♭ = [−q₁,q₂], as q_i ≤ 17κ, and the proof of Lemma 8.5 (i) needs this. All admissible boxes used later (8.4 (e) and its proof, 9.3, 9.4) contain [−N⁰,N⁰], and N⁰ ≥ 20κ+1 for large A. The boxes [−N,N′] with N,N′ ∈ {𝖪−1,𝖪} in Lemma 9.3 (ii) need not be admissible, because the first part of Lemma 8.5 (ii) is used for them, with N″ = 𝖪−1.

**A new use of my part.** Proposition 11.4 is new. It uses (6.4) with A′ = A^{0.7}, the upper end of the allowed range. The measure ≥ ℓ(A)(log A)^{−2A₀−14} is the one in (6.4), and for large A it is larger than the exceptional measure (2C₇A′+1)²e^{−M^{σ₀}}, M = ⌊A′⌋. This is right. Lemma 11.1 and the proof of Theorem H use (6.4) and Lemma 7.1 as before. I read the proofs of Lemma 11.1 and of the new Propositions 11.4 and 11.5 completely; they are right.

### 10.5 Optional wording (no effect on the verdict)

1. Proof of Proposition 6.1, Step 2: the bracket "(with A₂; the bound κ ≥ C₁₀(K+log M) and the estimate of 𝗉(q_s) remain true)" can now read "(with A₂ in place of A; κ_A is in the range allowed there)".
2. Proof of Proposition 6.5, bracket on Step 2 (item 25): add "and A by A₂", because the loss in question is then ≥ A₂.
3. Proof of Lemma 8.1 (outside my part): S is again a union of intervals that may meet, and Lemma 3.7 (iii) is for disjoint intervals. The sentence of item 26 can be added there too; S′ is then one of the original intervals.

### 10.6 Outside my part, and limits

I also re-derived the other mathematical changes in Sections 2 and 3: items 13 and 18, and the new proof of (F1) and (F2) (item 10), with the facts (S) and (P) as they are quoted there. They are right. The statements (F1) and (F2) are the same as in version 1. (F3), which is now omitted, was used only in the proof of Lemma 3.7 (i); my part uses only (ii) and (iii), whose proofs do not need (i).

Not checked: the quotations (S), (P), (Q6) and Theorem R against their sources, and Sections 8–12 beyond the places named in 10.4.

The script for 10.3 is `check_v2_windows.py` in `checks/any-acceleration-audit-b`. The script for 10.1 compares files that are not published.
