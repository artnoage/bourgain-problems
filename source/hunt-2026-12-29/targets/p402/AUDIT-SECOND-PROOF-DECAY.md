*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SECOND-PROOF-DECAY.md` with its supplement `SECOND-PROOF-DECAY-CLAIM-B.md`, the whole text. F1 to F3 had been carried out before, F4 to F6 are carried out in `SECOND-PROOF-DECAY-CLAIM-B.md` (with the words "the main file" in place of RESULT.md) and F7 at the end of Section 6.2 of `SECOND-PROOF-DECAY.md`. The programs are in `checks/second-proof-decay-audit`. sha256 of the original report: 871bce5f3b40ca2252d9a3b7b9c8359fcad4f4b0f2b82c4f41c02bc80933fa3e.*

# Audit of the second proof for P402, Fourier decay

Auditor: AI agent, 31 December 2026. I did not take part in writing the text and did not
read other reports on it.

Object (hashes checked):

- `SECOND-PROOF-DECAY.md`, 73132 bytes, sha256 d0b80177ddf53daadfc566a8cff0518bda059cceb411eb91e838787216b5c89f (the "audited version")
- `SECOND-PROOF-DECAY-CLAIM-B.md`, 8991 bytes, sha256 1ae023b97ff9b2212ee205484596f5ce36aeb20cf11829e39c78df3ee8dd5bc3
  (the "supplement")

The public copy of the main file (sha256 26d3e52d4d4ada3136c19849bea0a18e60fb9f171af42bb8e59173dfb0d6812c, commit 59af46bd)
differs from the audited version only in the line under the title and in one file name. The public copy of the supplement is identical. So this
report applies to the public copies too.

## 1. Verdict

| Part | Verdict |
|---|---|
| Claim A (Theorem 1: no uniform rate for each δ ≤ 1) | VALID |
| Claim B (Theorem 2: uniform rate for δ > 1), proof in Section 2 | VALID |
| Claim B, other proof in the supplement | VALID |
| Theorem 3 (upper bound δ−1 for δ slightly above 1) | VALID |
| Theorem 4 (complement), given the quoted Theorem Q | VALID |
| The text as a whole | VALID WITH MINOR FIXES |

The fixes are editorial (Section 8). No formula, constant or step of a proof has to change. I found no gap and no hidden
assumption.

## 2. Verdict for each statement

I re-derived every line. The last column has remarks where they are useful.

| Statement | Verdict | Remarks |
|---|---|---|
| (1.1)-(1.5) | VALID | Also checked exactly on 300 random matrices over Q(i). |
| 1.2, normalisation (1.6) | VALID | A smooth positive density goes into g and changes only c₁. |
| Lemma 1.1 | VALID | Torsion is harmless: an element fixing ∞ has finite order, so h = 1, which τ₀ excludes. |
| Lemma 1.2 | VALID | Not circular: ε₀ comes from Lemma 1.1, then ε₁ from the upper bound. |
| Lemma 1.3 | VALID | Key point for Claim B. γₓ⁻¹(o) is within C of (wₓ,τ). So at most C points x of X have their pole in a given ball of radius τ, by discreteness and because X is τ-separated. The poles are Cτ-close to Λ, which gives (r/τ)^δ at larger scales. |
| Lemmas 1.4, 1.5 | VALID | ρₓ vanishes on the boundary of {abs(z−wₓ) ≥ ε₀}, so the extension by 0 is Lipschitz. |
| Lemma 2.1 | VALID | |
| Lemma 2.2 | VALID | Second derivation in 4.1. C² regularity of φ is enough. |
| (2.2) and Theorem 2 | VALID | Both exponents equal −δ(δ−1)/((1+δ)(4−δ)), checked symbolically. The factor δ/((1+δ)(4−δ)) exceeds 1/6 for δ > 1, so (δ−1)/6 is allowed. |
| (3.1), (3.2), Proposition 3.1 | VALID | Uses only the lower bound of Lemma 1.2 for Γ and the upper bound for Γ₀. |
| Lemma 4.1 | VALID | |
| Lemma 4.2 (continuity) | VALID | Both conditions are open in t for a fixed word length m. |
| Lemma 4.3 (shrinking) | VALID | L(𝒟ₜ) ≤ L(𝒟), and each word with a shrunk letter has s = O(t²). |
| Lemma 4.4 (exponent > 1) | VALID | M even is needed for the involution and is assumed. |
| Lemma 4.5 (Fuchsian family) | VALID | Second derivation in 4.2. Matrices, trace 2−4ϱ⁻⁴, vertex cycle and Laplacian checked exactly. |
| Lemma 4.6 (Zariski density) | VALID | |
| Theorem 1, Theorem 3, the display for κ\*(δ) | VALID | |
| Remarks δ−1 ≤ θ(Γ) for δ > 1, and θ(Γ) ≤ 1 | VALID | |
| Lemma 6.1 | VALID | |
| Theorem 4(a) | VALID | Uniform over circles of radius ≥ ϱ₁; small circles are blown up by γₓ. |
| Lemma 6.2 | VALID | |
| Lemma 6.3 (chains) | VALID | Does not use (6.1); see finding F5. |
| (6.4) and Lemma 6.4 | VALID | P has real degree 8, checked exactly. |
| Theorem 4(b) | VALID | Given Theorem Q, whose hypotheses hold where it is used (3.5). |
| Theorem 4(c) | VALID | |
| Supplement: Lemma S2, Proposition S1 | VALID | |
| Supplement: Statement | VALID WITH MINOR FIXES | C depends also on the normalisation of μ; finding F4. |

## 3. Delicate points

**3.1 What "rate of decay" means.** κ is a decay exponent if the bound C·T^(−κ) holds for all C² phases with gradient bounded below
on supp g, where C may depend on Γ, μ, U and c₁, but not on φ and g. The paper uses the same definition. The two claims use it in
the right direction:

- The negative result holds in the weakest sense. It needs only the single linear phase Im z and allows any constant for the
  given group.
- The positive result covers all C² phases. Only the exponent is uniform in Γ, and the text says so.

**3.2 Why no Diophantine or non-concentration property enters Theorem 2.** The proof has three inputs:

1. μ is δ-regular (Lemma 1.2).
2. The poles wₓ are at most δ-dimensional at all scales ≥ τ (Lemma 1.3).
3. The derivative of a Moebius map is c⁻²(z−w)⁻². So the gradients of two phases agree near at most two points of the plane,
   within Cs/σ for precision s, where σ is the distance of the poles.

The L² norm is taken over the plane with Lebesgue measure, so the position of Λ relative to circles does not matter. The passage
back to μ costs η^(−(2−δ)/2), and with this method that is affordable exactly for δ > 1. For δ ≤ 1 the final exponent is not positive,
which agrees with Claim A. The bound is also consistent with groups whose limit set contains round circles: there the exponent is at most δ−1.

**3.3 Section 3.** From decay with exponent κ \< 1 in the direction Im z one gets μ{abs(Im z) ≤ r} ≤ C·r^κ. A Fuchsian subgroup with
exponent δ₀ gives the lower bound c·r^(δ−δ₀) for all r in (0,1], for one fixed group. So κ ≤ δ−δ₀. The case κ ≥ 1 is covered by
min(κ,1).

**3.4 The groups in Section 5.** The order of choice is right: ℋ and δ₁ first; then δ and η; then η′; then ϱ, which fixes δ₀; then t.

- f(t) is continuous on (0,1], its upper limit at 0 is at most δ₀ \< δ, and f(1) ≥ δ(ℋ) > δ. So the exponent δ is attained
  exactly, also δ = 1, because δ₁ > 1.
- The subgroup F\_ϱ does not change with t.
- The discs of ℱ(ϱ) have distance more than √2−1 > 1/3 from 0, so they do not meet those of ℋ.
- Λ contains infinitely many points of S¹ and a point inside B(0,1/3), so it lies in no circle.
- ζ₀ lies outside all discs, so after the map ℓ all discs are bounded and ∞ is not in Λ.

**3.5 Section 6 of the text.** Theorem Q is quoted correctly (see Section 6 of this report). Its hypotheses hold in 6.6:

- The measures live on a fixed annulus and have bounded mass.
- If (a,a′) is not bad, the strip condition holds for all s in [N^(−1/2), N^(−ε/8)], and this contains the required range because
  C₀ ≥ C₉.
- ε and k depend only on κ₀, hence only on θ.

The bad pairs are counted correctly: κ₂−3κ₀ = κ₂/2, and the sum over the scales is geometric. Lemma 6.4 uses only (6.1), through
Lemma 6.2 with n = 8.

**3.6 Constants.** No constant is used before it is chosen. The exponent in Theorem 2 depends only on δ, the one in Theorem 4(b) only on
θ. (In Theorem 4(c) the exponent depends on Γ, as it must.) All thresholds (small τ, large T or N) depend on Γ, μ, U, c₁ and, in
Section 6, on θ.

**3.7 Unpublished results and results of this collection.** None is used. Theorems 1 to 3 use only classical facts. Theorem 4(b) uses one published theorem
(Theorem Q). Four arXiv preprints are cited for credit only.

## 4. Own second derivations

**4.1 Lemma 2.2, in another coordinate.** Write w = wₓ, w′ = wₓ′, σ = abs(w−w′) ≥ τ, and take ζ = (z−w′)/(z−w) as a new variable.

- On E, abs(dζ/dz) is comparable to σ, and ζ stays in the ball B(1,Cσ). After the substitution the amplitude B satisfies
  abs(B) ≤ Cτ^(2δ)σ⁻² and abs(∇B) ≤ Cτ^(2δ)σ⁻³.
- G(z)(z−w′)²/α = ζ²−ω²+O(τ). Let d(ζ) be the distance from ζ to {ω,−ω}. For d ≥ C₀τ the new phase Ψ satisfies: abs(∇Ψ) is
  comparable to (τ/σ)d, and abs(D²Ψ) ≤ C(τ/σ)(1+d/σ).
- The set d \< C₀τ contributes at most Cτ^(2δ)σ⁻²·τ².
- Outside it, integrate by parts once. The integrand is at most Cτ^(2δ)/(Tτσ)·(d⁻²+σ⁻¹d⁻¹). Its integral over B(1,Cσ) with
  d ≥ C₀τ is at most Cτ^(2δ)(1+log(σ/τ))/(Tτσ). The boundary term is at most Cτ^(2δ)/(Tτσ).

This is the bound of Lemma 2.2, including the logarithm.

**4.2 Lemma 4.5, by the bottom of the spectrum.** The quotient of the disc by F\_ϱ is a one-holed torus. Its boundary geodesic has length
ℓ with 2cosh(ℓ/2) = 4ϱ⁻⁴−2, so ℓ → 0 as ϱ → 1. Its convex core has area 2π. Take the function that is 1 on the core and
max(0, 1−distance) in the funnel. It gives λ₀ ≤ ℓ·sinh(1)/(2π) → 0. By Elstrodt, Patterson and Sullivan, λ₀ = δ(1−δ) if δ ≥ 1/2 and
λ₀ = 1/4 if δ ≤ 1/2. So δ(F\_ϱ) → 1. This agrees with the text, which argues by a limit of conformal densities.

**4.3 θ(Γ) equals the exponent α on the sheet.** The sheet and the paper admit only circles of radius bounded below; Theorem 4 admits all
circles. Let α be an exponent for circles of radius ≥ R₁, for every R₁. A line through a point of Λ gives α ≤ δ. Then Step 2 of 6.2,
with α in place of κ, extends the bound to small circles. So the two exponents are equal. The text does not say this; see F7.

## 5. Numerical checks (evidence, not proof)

| Test | Result |
|---|---|
| Lemma 2.2, model integral with the stationary point inside the support, λ = Tτ from 30 to 1000, σ from 0.01 to 1 | abs(I)·λσ ≤ 41, no growth |
| (2.2) for a real Schottky group (16 discs, δ ≈ 1.23; the runs used 1.25), τ from 0.1 to 0.0125, T = τ^(−1−δ) and 4τ^(−1−δ), a linear and a quadratic phase | ‖F‖²/(τ^δ+1/(Tτ)) between 13 and 30. At τ = 0.0125, ‖F‖² is 80 to 120 times smaller than without cancellation |
| Lemma 1.3, poles of the same group | count/(r/τ)^δ ≤ 33 |
| Lemma S2, same group, at s = τ | count/(τ^(−3δ)s^δ log(2/s)) = 1635, 3501, 2861, 3725 for τ = 0.1, 0.05, 0.025, 0.0125 |
| Theorem 2, same group, attempt to violate it: three linear phases, two circles, one quadratic phase, T from 16 to 2048 | the envelopes decay with exponents 0.38 to 0.62; Theorem 2 guarantees 0.046 |
| Lemma 4.5 | δ(F\_ϱ) ≈ 0.199, 0.458, 0.806, 0.946 for ϱ = 0.1, 0.5, 0.9, 0.99 |
| Claim A, three groups as in Section 5 with δ−δ₀ = 0.216, 0.057, 0.017 | exponent of μ{abs(Im z) ≤ r}: 0.214, 0.057, 0.017. Mean exponent of the Fourier envelope for T up to 8192: 0.196, 0.051, 0.014 |

## 6. Quoted results, compared with the sources

| Quoted | Source read | Result |
|---|---|---|
| Theorem Q | Li-Naud-Pan, arXiv:1902.01103v1, Proposition 3.1 | Correct, all hypotheses present |
| The same as Proposition 4.9 of J. Li | arXiv:1811.06852v2 | Correct |
| Similar statement, Theorem 2.1 | He-de Saxcé, arXiv:2204.11453v2 | Correct |
| Remark 1.2(1), κ₈, Lemma 4.2 | Li-Naud-Pan, v1 | Correct |
| Theorem 1.9 | Baker-Khalil-Sahlsten, arXiv:2407.16699v3 | Correct; the exponent depends on both constants (Remark 1.10(2)) |
| Decay for all Zariski dense groups | Khalil, arXiv:2404.09424v2, Theorem 1.1 | Correct |
| Exponent for δ > 1/2 on the line | Lequen-Sahlsten, arXiv:2607.18010v1, Theorem 1 | Correct |
| Theorem 2.17 | Fraser, arXiv:2606.13170v1 | Correct |
| Corollaries 4 and 26 | Sullivan, Publ. Math. IHES 50 (1979), Numdam | Correct |

## 7. Comparison with the sheet and the first paper

| Statement on the sheet, item (3) | Second proof? |
|---|---|
| For δ > 1 the exponent has a positive lower bound in terms of δ | Yes, in full (Theorem 2 and supplement), with the explicit value (δ−1)/6 |
| For each δ in (0,1] there are Zariski dense Schottky groups of dimension exactly δ with arbitrarily small exponent | Yes, in full (Theorem 1) |
| The best exponent is comparable to α, with constants that depend only on a lower bound for δ | Only a weaker form |

In the paper these are Corollary 2, Theorem 4(a) for d = 2, and Theorem 2. For the third row the paper has
c(δ₀)·α(Γ) ≤ κ(Γ) ≤ min(α(Γ), δ/2). The second proof gives min(κ,1) ≤ α and κ ≥ some positive function of α alone. It proves no
lower bound that is linear in α, and it does not treat the bound δ/2. What does follow is the consequence that the paper draws: a family of groups has a common
decay exponent exactly if α is bounded below on it.

**Is the sheet's sentence about the second proof right?** In the audited version of the sheet, "found independent proofs of (1), (2) and (3)" says too much
for the third row. The public sheet now adds "the one of (3) gives its last sentence and a weaker form of the comparison with α". This is
correct. The new line under the title of the public main file is correct too, and the sentence in the README that the rate "has a positive
lower bound in terms of δ exactly for δ > 1" has a full second proof.

**Independence.** For Claim B the methods differ: the paper uses multiplicative convolutions (sum-product), and the second proof uses
Kaufman's method and an energy estimate. For Claim A the idea is the same (a Fuchsian subgroup with exponent just below δ, and
continuity), but the constructions and lemmas are different. I cannot check the statement that the author saw only the two claims.

## 8. Findings and corrections

All are editorial. Each old text occurs exactly once in the file named.

**F1. Main file, audited version, line under the title: scope too wide.** Already corrected in the public copy.

```text
OLD: It is an independent second proof of the theorems on Fourier decay of `papers/p402-uniform-fractal-uncertainty-kleinian-groups.pdf`, with better exponents.
NEW: It is an independent second proof of Theorem 4(a) for d = 2 and of Corollary 2 of `papers/p402-uniform-fractal-uncertainty-kleinian-groups.pdf`, with explicit exponents for dimension greater than 1; Theorem 4 below is a weaker form of Theorem 2 there.
```

**F2. Main file, audited version, Remark 3 at the end of Section 2: wrong file name.** Already corrected in the public copy.

```text
OLD: it is in the separate file SECOND_PROOF_CLAIM_B.md and is not needed here.
NEW: it is in the separate file `SECOND-PROOF-DECAY-CLAIM-B.md` and is not needed here.
```

**F3. Sheet, audited version: the sentence discussed in Section 7.** Already corrected in the public sheet.

**F4. Supplement, Statement: C depends also on the normalisation of μ.** Open.

```text
OLD: depending on $`\Gamma,U,c_1`$ only.
NEW: depending on $`\Gamma,\mu,U,c_1`$ only.
```

**F5. Supplement, opening paragraph: Lemma 6.3 stands in a part of Section 6 where (6.1) is assumed.** The proof of the lemma does not use
(6.1), and for δ > 1 it holds anyway. A reader should be told. Open.

```text
OLD: it is proved in RESULT.md, 6.4, and does not use anything else.
NEW: it is proved in RESULT.md, 6.4, for every $`\Gamma`$ as in Section 0 there: the proof uses only Section 1 and (6.2), (6.3), not the assumption (6.1) made in 6.3-6.7.
```

**F6. Supplement, "Idea": missing credit.** O. Khalil (arXiv:2404.09424v2, Section 1.1) describes this strategy in ℝ^d and says that it suffices
in many situations if the dimension exceeds d/2. Open.

```text
OLD: $`\delta+\delta>2`$ implies decay.
NEW: $`\delta+\delta>2`$ implies decay. (O. Khalil, arXiv:2404.09424v2, Section 1.1, describes this strategy in $`ℝ^d`$ for measures of dimension greater than $`d/2`$.)
```

**F7. Main file, end of 6.2: optional link to the sheet.** See 4.3.

```text
OLD: *Step 3.* The remaining circles have radius $`>\tau_0/2`$ and are covered by Step 1 with $`\varrho_1=\tau_0/2`$. □
NEW: *Step 3.* The remaining circles have radius $`>\tau_0/2`$ and are covered by Step 1 with $`\varrho_1=\tau_0/2`$. □

(Step 2 uses only the bound for lines and for circles of radius $`\ge\varrho_2`$, and κ ≤ δ. So θ(Γ) does not change if in its definition only lines and circles of radius at least $`R_1`$ are admitted, for every $`R_1>0`$ and with C depending on $`R_1`$. This is the exponent α(Γ) of the paper named under the title.)
```

## 9. Not checked

- The proof of Theorem Q (taken as given). It matters only for Theorem 4(b).
- Standard facts used without proof: existence of Patterson-Sullivan measures, ping-pong and convex cocompactness of Schottky groups,
  Poincaré's polygon theorem, removable singularities of superharmonic functions, the real forms of sl₂(ℂ).
- Whether the results are new, how the text came about, and how GitHub displays it.
