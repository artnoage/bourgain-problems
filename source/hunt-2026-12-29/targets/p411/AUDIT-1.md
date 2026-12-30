*Written by an independent AI agent (Grok Bot using Grok Build) about the text in `RESULT.md` of this folder (sha256 of the original file below; the published file has an additional heading with the corrections). A second agent examined Sections 6 to 9, see `AUDIT-2.md`. The programs are in `checks/audit-1`. No human has checked the proof or this report.*

# P411: referee report on Sections 1–5 of RESULT.md

Object: RESULT.md, version 1, sha256 9e9cdf0ed423cca54ed65cf491a31edeadee7c93c20a589bbb9ac5d82544eeaf. Date: 30 December 2026. The notation is that of the object.

## 1. Verdict

**VALID**, for the statements of my part: Theorem 1 and Corollary 2 as far as they rest on Sections 1–5, the facts (3.1)–(3.10), Proposition 4.1, Proposition 5.1, Lemma 5.2 and (5.1)–(5.4).

- I recomputed every display of Sections 1–5 at least twice, and those of Sections 4 and 5 four times. I found no error, no gap and no circular choice of constants.
- The quoted results (Q1)–(Q5) agree with the versions named in the text. They hold for every ω ∈ DC_* and every λ > 1, with constants that do not depend on the energy or the phase.
- Section 2 lists nine remarks. None changes a statement or a constant of Sections 1–5. F1 closes a measurability point that one sentence of Section 11 needs; the repair is complete.
- Sections 6–9 belong to the other referee. I went through all their proofs twice to check the interfaces and found no error there. This is not a second verdict on them.

## 2. Findings

| | Place | What | Weight |
|---|---|---|---|
| F1 | Sections 7–9, Cor. 2, Section 11 | outer measure of Ω_𝗊; one sentence of Section 11 is not covered; complete repair below | small |
| F2 | Section 0, and the short form of the theorem in my instructions | ε₀ also depends on C_int; the null set of ω depends on θ and U | presentation |
| F3 | Section 4, Steps 2 and 8 | choose the covering intervals with centres x₀ ∈ [−2−2λ, 2+2λ]; Step 8 uses \|x₀\| ≤ 2+2λ | cosmetic |
| F4 | Section 4, Step 5 | two boundary cases use log(16/(15R)) ≥ 0; true because R = C₂^{−3}𝓛^{−5} ≤ 1; say so | cosmetic |
| F5 | Section 4, Step 7 | the discs must stay in {\|z−x₀\| < 4, Im z > 0}; they do, the largest reach is Y(1+1/8+11/16) = 1.8125·Y < 3.63 | cosmetic |
| F6 | Section 2 | (Q4): add κ ≤ 1/2. (Q5): BK define the degree as (number of polynomials)·(maximal degree), not as the sum of the degrees; only the exponent C′ can change | cosmetic |
| F7 | Section 1, Remark (2) | the phases in BK, Remark 2.4(5) are misprinted, so write "cf." | citation |
| F8 | Section 11, item 1 | too optimistic for general analytic v | wording |
| F9 | Section 1, "negative couplings are included" | then "λ₁ = λ₂" has to be read as \|λ₁\| = \|λ₂\| | wording |

**F1, repair.** The text knows only that the outer measure of Ω_𝗊 = {ω ∈ DC_*∩[0,1] : 𝗆(ω) ≤ 𝗊} tends to 1. The sentence of Section 11 "for all ω outside a set whose measure tends to 0" does not follow from this, since outer measure is not continuous along decreasing sequences. But *Ω_𝗊 is compact*:

- Fix M, δ, U, E, θ, n, e. By (5.4), 𝒥_{M,γ_M}(n;H_{ω,θ+te,U},E) is continuous in (t,ω). By Fatou, ω ↦ |{t ∈ [0,1] : 𝒥 > e^{−2γ_M M}}| is lower semicontinuous. So the set of ω for which the inequality of (7.1)_M fails for these parameters is open.
- In the same way the set of ω for which (7.2)_M fails for fixed E, θ, x, L, M, δ, U is open (a finite number of strict inequalities between continuous functions).
- A union of open sets over any family of parameters is open, and the family does not depend on ω. DC(1/𝗊) is closed. The property that defines 𝗆(ω) passes from 𝗊 to 𝗊+1. Hence {𝗆 ≤ 𝗊} is closed. ∎

So "outer measure" may be replaced by "measure" for Ω_𝗊, |[0,1]∖Ω_𝗊| → 0, and the sentence of Section 11 is correct. Corollary 2 is correct as it stands.

**F2.** Theorem 1 itself is stated correctly: first θ, U, δ, then almost every ω with (1.1). The short form "for every θ and a.e. ω there is ε₀ such that sup|U| ≤ ε₀ implies localization" must not be read as one null set for all U.

- U may not depend on ω: U(n) = u·sgn cos(2πn₁ω) is not covered. BK have the same order of quantifiers; their sets are Ω(U,λ,θ₁,θ₂) in Theorems 2.2 and 2.3.
- The dependence on θ cannot be removed, even for U = 0. For every irrational ω there is a dense G_δ set of θ₁ for which h_λ(θ₁) has no eigenvalue (S. Jitomirskaya, B. Simon, Commun. Math. Phys. 165 (1994) 201–205, Theorem 1J, read). Then H has no eigenvalue for any θ₂, because the spectral measures of product vectors are convolutions with a continuous measure. There is no contradiction to Theorem 1: for a fixed θ₁ the strong resonances ‖2θ₁−mω‖ ≤ e^{−c|m|} for infinitely many m occur only for a null set of ω.
- The dependence on δ can be removed: for each 𝗊 use the smallest δ ∈ (0,1] with sup|U| ≤ exp(−𝗊𝔡(δ)^{C₆}); for U = 0 use δ = 1/j.

**F7.** BK print θ₁ = θ₂ = 1/4 together with ψ = (−1)^{n₁}δ_{n₁n₂} for v(θ+1/2) = −v(θ). The potential on the diagonal is then 2v(1/4+nω) ≠ 0. With θ₁ = −θ₂ = 1/4 it is correct, and this is the case θ₂ ≡ θ₁+1/2 of the object.

**F8.** The label formula (3.9) says that an energy belongs to two phases ±x modulo Zω+Z. For general analytic v almost every supercritical energy belongs to 2k phases, where k is the acceleration (abstract of L. Ge, S. Jitomirskaya, arXiv:2612.25132v1, 15 December 2026). So for k > 1 not only Proposition 4.1 has to be replaced.

**F9.** For λ₂ = −λ₁, θ₁ = θ₂ and U = u·1_{n₁=n₂} the function (−1)^{n₁}1_{n₁=n₂} solves Hψ = uψ. So "all energies if λ₁ ≠ λ₂" is false for signed couplings with |λ₁| = |λ₂|. Theorem 1 assumes λ₁, λ₂ > 1 and is correct.

*Not a defect:* the constants are not effective. Step 8 uses compactness, and its constant tends to 0 as λ₂ → λ₁. M_* must satisfy M^{σ₀} ≥ C log M with σ₀ = 0.0132, so it is finite but astronomically large. The object claims nothing explicit.

## 3. Quoted results against the sources

| | Source as opened | Result of the comparison |
|---|---|---|
| (Q1) | arXiv:math/0503363v1, Section 2.2, (2.13), Theorem 2.1 | coupling 2λcos 2π; all irrational ω; 𝒩 = 1−2ρ; L = max{0,log\|λ\|} on Σ. Agrees |
| (Q2) | arXiv:0805.1761v1, Theorem 1.2 | ω Diophantine with some exponent; λ ≠ −1,0,1. Agrees |
| (Q3) | arXiv:1712.04700v1, Section 1 and Theorem 1.1 | ω Diophantine, λ > 1, 0 < ξ < 1, C = C(λ,ω,ξ). The label can come out as −k; only \|k\| is used. Agrees |
| (Q4) | arXiv:1901.04258v2, Definition 1.1, Proposition 6.2, proof of Theorem 7.1 | same condition ‖2x−mω‖ ≥ κ(1+\|m\|)^{−τ}, ρ ∈ [0,1/2], eigenvalue λE, C₅ = C₅(λ,ω,ε) independent of x and κ. Agrees |
| (Q5) | arXiv:1811.09692v2, Theorem 5.1, Remark 5.2 | agrees up to F6; the convexity argument of the appendix is correct |

These versions are the latest ones on arXiv. Where a Diophantine condition occurs ((Q2)–(Q5)), it means ‖kω‖ ≥ γ|k|^{−τ} (or an equivalent bound) for some γ > 0 and some admissible τ, and τ = 1.01 is admissible. In (Q4) the same τ is used for ω and for x, as in the object.

For (Q4) I followed the derivation in the source: reduction to a perturbation of a constant cocycle, uniform in the energy because Σ is compact (Lemma 5.2 there); the last resonance ℓ with |ℓ| ≤ C|log κ|⁴ (Proposition 5.1); duality (Proposition 4.1, where ±ℓ occurs, which is harmless). I did not re-prove the KAM step and the almost reducibility theorem that the source quotes. The argument of the object is robust here: any bound κ^{−K} in (3.7) would do after decreasing γ₃.

## 4. Line-by-line check

### 4.1 Section 3

- **(3.1), (3.2).** λ^{−|k|/2} ≤ e^{−2γ₁|k|}. Two labels of order ≤ k₀ give values that differ by at least ‖(k−k′)ω‖ ≥ c(2k₀)^{−τ}. The unbounded components (values 0 and 1) are included.
- **(3.3).** Odd moments vanish; ∫s²d𝒩 = 2+4λ²·½ = 2+2λ².
- **w up to the axis.** The part |s−z| > 2a gives Σ_j 2a(2^j a)^{−1}C(2^j a)^{1/2} ≤ Ca^{1/2}. The near part has the same bound. (3.4) is the Thouless formula; arg(x−s) = π for s > x gives the imaginary part π(1−𝒩(x)).
- **(3.5).** l = 0 on Σ by (Q1). On a gap, l is ½-Hölder and vanishes at both ends.
- **(3.7).** With ε = (log λ)/100: h₁ = 0.1492·log λ, γ = 0.9365·log λ ≥ γ₂, ε/(10h₁) = 0.0067. The second peak is absorbed by e^{−γ|ℓ|−γ|n+ℓ|} ≤ e^{−γ|n|}. The result is C|log κ|^{8τ}κ^{−1.007} ≤ Cκ^{−2}. The passage to all x ∈ DC_ω(κ) uses x ≡ ±‖x‖ and the reflection n → −n; |Ψ_x| is 1-periodic in x because eigenvalues are simple.
- **ℰ is strictly decreasing** on 𝒟∩[0,1/2], because ρ is nonincreasing and ρ(E(x)) = x.
- **(3.8).** ℰ(x+aω) = ℰ(x+bω) forces (a−b)ω ≡ 0 or 2x ≡ −(a+b)ω, both excluded in 𝒟. Bessel gives Σ_a|ψ_a^x(p)|² ≤ 1, and the integral over x is 1. So equality holds for a.e. x and all p. The measurability remark is correct.
- **(3.9).** 𝒩(e) = |{x ∈ [0,1) : ℰ(x) ≤ e}| follows from (3.8). It does not use the relation between ρ and 𝒩, so it is an independent check of the normalization.
- **(3.10).** The blocks of length q ≤ κ < q⁺ are treated correctly; 1−1/1.01 = 1/101.

### 4.2 Proposition 4.1

**Order of the constants.** One-particle constants → C₂ (Step 6) → C₃(C₂) → C(C₂). 𝓛 contains log A, but (4.1) has the form A ≤ C𝔡𝓛^{36} with 𝔡 = 1+log(1/𝔢(E)), and log A is absorbed. The four conditions on C₂ are:

1. R^{1/2} ≪ k₁^{−1.01}; the quotient is ≤ C·C₂^{−0.49}𝓛^{−0.48};
2. |G_k| < 2e^{−γ₁k} for k > 4k₁;
3. e^{−4γ₁k₁} ≤ R/100 and 3log C₂+5log 𝓛 ≤ γ₁k₁;
4. C(1+log C₂)(C₂^{−3/2}𝓛^{−1/2}+C₂^{−100/101}𝓛^{−99/101}) ≤ 1/2.

All hold for C₂ ≥ C(λ₁,λ₂,ω).

- **Step 1.** On R: Im G = −π(1−𝒩̃)+μπ(1−𝒩)+π(1−β)−πμ = π(𝒩̃−β−μ𝒩) and Re G = l̃+μl. X ≠ ∅ gives |β| ≤ 2.5.
- **Step 2.** By condition 1, 𝒩 cannot take on I₀ two values that differ by ck₁^{−τ}. So at most one gap of order ≤ 4k₁ of each family meets I₀, the unbounded ones included.
- **Step 3.** With a = π(𝔫′−𝒩) the boundary values of v from above and below are (ia, ia) on Σ, (l, −l) on G′, (l+ia, −l+ia) on other gaps. So v² has the jump 4ial there and none on Σ∪G′. The same holds for v₂. G−v₂−μv = iπ(𝔫″−β−μ𝔫′) = c′, |c′| ≤ 4.5π. The identity for Π is correct, and it contains only v² and v₂².
- **Step 4.** The Plemelj sign and |g_k| ≤ C|G_k|^{1/2} are correct. V has equal continuous boundary values at all points of I₀ outside the gaps of order in (4k₁,n], so Morera applies. A point x ∈ X₀ may lie in a set E−G̃_k, since only dist(E−x,Σ̃) ≤ ε is assumed. If the order is > n the jump has been removed; if it is in (4k₁,n] the point is in a removed disc; if it is ≤ 4k₁ then v₂² is continuous there. So (4.2) covers all cases.
- **Step 5.** P ≤ 2log(C/ν(X₀))+2. The three boundary cases are complete, also where the disc boundaries meet X₀ or |z−x₀| = R. The maximum principle needs only limsup ≤ 0 at every boundary point and Φ bounded above. No regularity and no connectedness of Ω is needed.
- **Step 6.** |z−t| ≤ (4+8+1)R/64 = 13R/64 and log(60/13) = 1.529 > 1.5. p_s ≤ 8.6/(γ₁k_s). The gaps that meet I₀ have {kω} in an interval of length ≤ CR^{1/2}, and (3.10) on dyadic blocks gives the sum. Condition 4 gives Φ ≥ 1.
- **Step 7.** For z ∈ D₁ the disc D(z,R/32) contains D₁, factor 1/4. In the chain the radius is 11r, r = 2^jR/64, and Im z ≥ 14r. log₂121 = 6.92 < 7. All discs stay in the half-disc (F5).
- **Step 8.** w₂′(z) = ∫d𝒩̃(s)/(z−E+s) = m̃(z−E) uses the symmetry of d𝒩̃. Is Q′ ever identically 0?
  - λ₁ ≠ λ₂: the coefficients of z^{−1}, z^{−2}, z^{−3} give ς+ς′μ = 0, then E = 0, then λ̃ = λ, a contradiction. This includes μ = ±1 and E = 0.
  - λ₁ = λ₂: ςQ′ = (1+μ′)m+E·m_E, and m, m_E are linearly independent for every |E| ≤ E_max. So the supremum is ≥ c·max(|1+μ′|,|E|) ≥ c|E|. For E = 0, μ′ = −1 it is 0; this is the case that 𝔢(E) excludes.
  - If E is outside Σ₁+Σ₂ the set X is empty for small ε, and the lower bound holds anyway.
- **End.** R^{−7}𝓛 = C₂^{21}𝓛^{36}. The passage from (4.1) to the proposition is correct.

### 4.3 Section 5

- **(5.1)–(5.4).** 1.25·√2 = 1.77 ≤ 2; the determinant formula and the degree 2(2M+1)² are correct.
- **Proposition 5.1, claim.** Distance ≥ 3M/4 gives 75γ₃M, κ^{−2} costs 12γ₃M, and 63 > 60. In the basis sum 50−24 = 26 > 25. The errors e^{−12.5γ₃M}, M²e^{M^b/2−60γ₃M} and e^{−6γ₃M+M^b/2} are all below e^{−5γ₃M}. Both families are orthonormal bases because x ∈ 𝒟₁′ and y′ ∈ 𝒟₂′. Replacing θ₂+te₂ by y′ changes only the potential of the second particle, by ≤ Cκ.
- **Pigeonhole.** At most M² pairs (a,c) and ≤ C values of ς₁,ς₂,m₁,m₂. T″ need not be measurable; outer measure is used correctly.
- **Passage to the energy.** μ = ς₁ς₂e₂/e₁ ∈ [−1,1] because |e₁| ≥ |e₂|. d𝒩₁(X) = |𝒩₁(X)| holds because gap closures are d𝒩₁-null. |𝒩₁(X)| ≥ ½|T″| ≥ cp₀M^{−2}.
- **Exponents.** 36σ₀ = b/2. This gives M^{b/2} ≤ C𝔡(δ)², that is M ≤ C𝔡(δ)^{4/b} with 4/b = 4.21 < 5. The constant M_* is uniform in E, θ, e, δ.
- **Lemma 5.2.** ½+¼ = ¾ and 9/16+1/4 = 13/16 < 1.

## 5. Interfaces with Sections 6–9

- Section 7 uses from my part only Proposition 5.1 (all lines, all M ≥ M_*𝔡(δ)⁵), Lemma 5.2 and (5.1)–(5.4). The directions used later have max|e_i| = 1 (Lemma 7.1) or lie in [¼,4] (Section 8), as Proposition 5.1 allows.
- The constants of Sections 3–5 depend on ω. No uniformity in ω is needed later, since 𝗆(ω) is defined by (7.1), (7.2) and ω ∈ DC(1/𝗊). On Ω_𝗊 everything depends on 𝗊, δ, λ₁, λ₂, C_int only.
- The energy windows 𝓔_δ ⊂ 𝓔_{3δ/4} ⊂ 𝓔_{5δ/8} ⊂ 𝓔_{δ/2} are used in the right order. M₂ = C₈𝔡(δ)⁵ and C₆ = 5/ε₁ fit to (1.1).

## 6. Second derivation of the critical step (Proposition 4.1)

**(A) The qualitative statement by a different proof.** *For p > 0, η > 0 there is ε > 0 such that d𝒩(X) < p for all admissible E, μ, β with 𝔢(E) ≥ η.*

Suppose not. Then there are ε_j → 0 and (E_j,μ_j,β_j) → (E,μ,β) with d𝒩(X_j) ≥ p. X_∞ = limsup X_j has d𝒩(X_∞) ≥ p. By continuity x ∈ Σ, E−x ∈ Σ̃ and 𝒩̃(E−x) = β+μ𝒩(x) on X_∞. So the function G of Step 1, for the limit parameters, vanishes on X_∞. For λ ≠ 1 the measure d𝒩 is absolutely continuous (A. Avila, D. Damanik, arXiv:0711.4291v1, 27 November 2007, Main Theorem), hence |X_∞| > 0. A function that is holomorphic in the upper half-plane, continuous up to R, and 0 on a set of positive length is identically 0 (Privalov). So G ≡ 0 and G′ = m̃(z−E)+μm(z) ≡ 0, which contradicts Step 8. ∎

This uses no reflection, no gap estimate and no barrier. It confirms the statement, without a rate.

**(B) Why a good rate needs more.** In the upper half-plane alone the two-constants theorem gives at best log(1/ε) ≤ C·(a power of 1/p). Proposition 5.1 has p = e^{−M^{σ₀}} and needs a power of log(1/p). The object gets this because after the reflection X₀ lies inside the domain, where capacity counts and not length.

**(C) Steps 5 and 6 with harmonic measure.** Let D = D(x₀,R), z ∈ D₁. The function (P−log(16/(15R)))/Λ is harmonic in D∖X₀, ≤ 0 on ∂D and ≤ 1 on X₀. So a Brownian path from z meets X₀ before ∂D with probability ≥ 1.5/Λ. It meets the disc D(y_s,η_s) before ∂D with probability ≤ p_s(z). So with probability ≥ 1.5/Λ−Σ_sp_s(z) ≥ 1/Λ it leaves Ω through a point of X₀ outside the closed discs. There log(|Π_n|/B) ≤ −A/2, and everywhere it is ≤ 0. Hence |Π_n(z)| ≤ Be^{−A/(2Λ)}, exactly the bound that (4.3) gives.

**(D) Model case without the product Π.** Suppose that no gap of order ≤ 4k₁ meets I₀. Put G(z) = −conj(G(z̄)) for Im z < 0. On Σ∩(E−Σ̃) G is purely imaginary, so it is continuous there. On a gap the jump is 2Re G = 2(l̃(E−x)+μl(x)), which is ≤ C|G_k|^{1/2}. So Steps 4–6 apply to G itself, and no choice of signs is needed in Step 7. This shows what Π is for: v and v₂ change sign across the long gaps G′ and E−G̃″, and Π is the product over the four branches ±v₂±μv+c′.

## 7. Attempts to break the theorem

All failed.

- **E near 0, λ₁ = λ₂, θ₂ = θ₁+½.** The flat solution (−1)^{n₁}δ_{n₁n₂} exists for U = u·1_{n₁=n₂} at E = u. Since |u| ≤ ε₀(ω,δ) ≤ δ/e, it lies in the excluded window. U ≡ u or U = u(−1)^{n₁} moves the flat energy by O(|u|) only.
- **E ≠ 0 small.** X can keep almost full measure until ε ~ |E|. This agrees with the factor (1+log(1/|E|))².
- **θ₂ = ±θ₁, θ = (0,0).** Only finite multiplicities (pairs (a,c), (c,a), reflections). The one-particle resonances of a fixed phase do no harm, because Section 5 averages over lines.
- **Phases without one-particle localization.** See F2: they exist for every ω, but for a fixed θ only for a null set of ω.
- **λ₁ ≠ λ₂, E = 0, μ = ±1.** Covered by the z^{−3} coefficient in Step 8.
- **E at an edge or in a gap of Σ₁+Σ₂.** In a gap X is empty; edges play no special role.
- **λ close to 1, large partial quotients.** Only the constants get worse.
- **U without decay off the diagonal.** Only sup|U| and the number of patterns are used. For U(n) = f(n₁) the theorem contains a one-particle statement (almost Mathieu plus a small low-complexity term); I see no conflict with known results.
- **Known negative result in the repository** (sheet of P411: for θ₂ = θ₁+½ and U = u·1_{n₁=n₂} wave packets that start on the diagonal have unbounded moments). No contradiction: the energy u is in the excluded window and the result is dynamical. It shows that the window cannot be dropped in a dynamical statement for every θ.

## 8. Numerical checks (NOT proof)

Frequencies: golden mean and numbers with partial quotients up to 12 (up to 60 in P5). Scripts and outputs are in the folder `checks/audit-1`.

| | Test | Outcome |
|---|---|---|
| P1 | (3.7), (3.9) for λ = 1.1, 1.2, 1.5, 2, 4, random and nearly resonant x, 80 digits | the eigenvector with the label of (3.9), a = 0, sits within 5 sites of 0, except at exact resonances of the rational approximant; sup_n\|Ψ_x(n)\|e^{γ₂\|n\|}κ² ≤ 0.021 |
| P2 | algebra of Steps 1, 3, 4 in a finite-gap model (8/13) | identities hold to 1e-13; V is holomorphic across the axis after the gaps are removed, v² is not |
| P3 | lower bound (4.5) | sup\|Q′\|/min(1,\|E\|) ≥ 0.005 for equal couplings 1.2, 1.5, 2; sup\|Q′\| ≥ 1e-4 for three different pairs, E = 0 included |
| P4 | Proposition 4.1 itself (frequency with denominator 144) | largest d𝒩(X) behaves roughly like ε^{1/2} away from E = 0; it is 1 for E = 0, λ₁ = λ₂ |
| P5 | (3.10) for κ up to 10⁴, and (3.5) | constants ≤ 3.9 and ≤ 1.1 |
| P6 | bad set of Proposition 5.1 for M = 6, 10, 14 | all of [0,1] for E = 0, λ₁ = λ₂, θ₂ = θ₁+½, e = (1,1); at most 3.3 %, 0.8 %, 0 % in the other cases |
| P7 | full diagonalization on 41×41 with U = 0 and four types of U; two of these types also on 29×29 and 57×57 (not for θ₂ = θ₁) | for \|E\| ≥ 0.2 and sup\|U\| = 0.05 the participation numbers show no systematic growth with the box; for equal couplings and θ₂ = θ₁+½ the largest ones (up to 82) have \|E\| < 0.2; for u = 0.3 on the diagonal large ones (up to 60) appear in 0.2 ≤ \|E\| < 1, the window that contains u |

## 9. What the theorem answers

The question of BK (introduction) asks whether a small finite-range interaction preserves localization whenever one particle is localized. If Sections 6–9 are also correct, the theorem answers it **in part**:

- *Answered:* v = 2cos 2π(·), every λ > 1 (the whole localized regime for Diophantine ω), all finite-range and low-complexity U, every θ (equal phases included), almost every ω with sup|U| ≤ ε₀(ω,δ,C_int), at energies |E| ≥ δ; at all energies if λ₁ ≠ λ₂.
- *Not answered:* general analytic v; energies near 0 for equal couplings; every Diophantine ω; an explicit ε₀; one null set for all U; more than two particles.

BK also exclude neighbourhoods of finitely many energies for symmetric v (Theorem 2.3), but they need λ large. The localization is spectral, not dynamical.

## 10. Literature

I found **no earlier or simultaneous result** for two interacting quasi-periodic particles at fixed supercritical coupling and small U. I searched arXiv, zbMATH and Crossref, and in addition Hexagon, Zenodo and the web. OpenAlex was not available (shared quota used up).

Related work; except for BK and where noted I read only abstracts:

- J. Bourgain, I. Kachkovskiy, arXiv:1811.09692v2 (24 December 2018), DOI 10.1007/s00039-019-00478-4: large λ.
- J. Bourgain, S. Jitomirskaya, I. Kachkovskiy, AMS abstract 1137-47-103 (received 29 January 2018; read in a search engine's copy): "tentative results", large disorder, energies away from 0 and from interaction values; droplet band for strong interaction.
- V. Mastropietro, arXiv:1509.03246v1 (main theorem read), arXiv:1604.08264v1 (Theorem 1.1 read), arXiv:2102.07822v1 (abstract; Z^d, strong disorder): ground-state correlations of the many-body system; in the two theorems that I read, hopping and interaction are both small compared with the potential.
- V. Chulaevsky, J. Spectr. Theory 14 (2024) 891–931, DOI 10.4171/jst/491 (introduction and Section 1 read): two or more fermions on Z at strong disorder, discontinuous sampling functions with infinitely many free parameters. No overlap. Also arXiv:1402.6869v1.
- One particle only: L. Ge, S. Jitomirskaya, arXiv:2612.25132v1; H. Cao, Y. Shi, Z. Zhang, arXiv:2603.07180v2 and Hexagon 2612.02384v1; Y. Shi, Hexagon 2612.05306v3; Y. Shi, L. Wen, P. Wang, Hexagon 2612.07105v2.

## 11. Limits of this report

- (Q1)–(Q3) and the KAM and almost reducibility input of (Q4) are taken from the literature.
- Numbers in Section 8 are floating-point computations in models or finite boxes.
- My verdict was fixed and written down at 05:00 UTC, before I read any comment by others. After that I read only the author's list of changes (CHANGES.md, 04:57 UTC). Its items for Sections 1–5 are correct. My second pass over Sections 6–9 came after I had read that list, the first one before.
- Origin of the findings: F1, F3, F4, F5, the condition κ ≤ 1/2 in F6 and the dependence on θ and U in F2 I had found before; they are in that list too. The definition of the degree in F6, the dependence on C_int in F2, F7 and F8 I took from that list and confirmed in the sources. F9 and the Jitomirskaya–Simon remark in F2 are not in it.
- I have not read the notes of the other referee or of the author's own readers.
- No step was stopped by the platform.
