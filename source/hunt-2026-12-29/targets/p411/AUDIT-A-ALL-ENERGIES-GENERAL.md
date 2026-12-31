*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first form of `NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md`; Finding 1 and the remarks R1 to R5 and R7 are carried out there. In the report V1 is `RESULT.md`, V2 is `NOTE-GENERAL-POTENTIALS.md`, AE is `NOTE-ALL-ENERGIES.md`, and S is a supplement to V2 whose content is now part of `NOTE-GENERAL-POTENTIALS-2.md`. sha256 of the original report: 5375e4ed1074ecce92eeb727e37438328bd6b2374df2a494764734b1d3a1f3f4.*

# Audit A: Sections 1 to 4 of "localization at all energies, general potentials of acceleration one"

**Object.** The first form of `NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md`, sha256 f40e9ed7b201ba67e98292dd901cf71678e736cb46391ab98872094167ddafdd (checked).
**My part.** Sections 1 to 4; V2, Sections 11 to 17, on which they rest; the interface with Sections 5 to 8.
**Date.** 30 December 2026.
**How I worked.** I re-derived everything by hand, line by line, in several separate passes over Sections 1 to 4 and over V2, Sections 11 to 17. I wrote my own second proof of Lemma 4.3 (d), read the quoted sources at the quoted places, and ran ten numerical tests (evidence only). I did not look for earlier reports or for the reports of the other auditors.

## 0. Result

**Sections 1 to 4 as a whole: VALID.**

I found no error, no gap, no circular choice of constants and no unstated genericity or smallness assumption. The new point, Lemma 4.3 (d) (lower bound e^{−m} for the slopes), is correct. Section 4 below contains a second proof. It does not use the quasi-mode, the spacing (c), completeness, a change of the phase, or differentiability of eigenvalues.

One finding lies outside Sections 1 to 4. In the Summary (Section 0 of the text) the sentence that describes the compensation of the two particles is false as it stands: not all products of eigenfunctions with centres on the lines in question have energies near E₀. The sentence is only motivation and is used nowhere. See Finding 1 in Section 7, with a corrected text. The remarks R1 to R7 there are editorial; none is needed for correctness.

## 1. Verdicts

| Item | Verdict | Comment |
|---|---|---|
| Summary, sentence on products of eigenfunctions (outside my part) | VALID WITH MINOR FIXES | "all products" is not true; not used anywhere; corrected text in Finding 1, Section 7 |
| 1.1, 1.2: class 𝔄_♯(v), (A1), (A2), the function a, remarks (i)–(iv) | VALID | 𝒪 is connected; (A2) does not depend on the radii (remark R2) |
| 1.3: (1.1)–(1.5), cases (R), (N+), (N−), the introductory claims, Remarks (1)–(5) | VALID | all counterexamples recomputed |
| Theorem 1, Corollaries 2, 3, 4, as statements | VALID | well posed, all hypotheses stated; their proofs (Sections 5–9) belong to the other referees |
| 1.4: the unitary map, (1.8), reduction of (R) to τ = −1, (1.9) | VALID | |
| 1.5, 1.6: constants, list of quotations | VALID | quotations compared with V2, AE, S |
| Lemma 2.2 | VALID | |
| Proposition 2.1 | VALID | both cases of (A2), all sign cases |
| 3.1: (3.1)–(3.6) | VALID | follows from the proofs of V2, 13.2, 13.4, 13.5 |
| Lemma 3.1 | VALID | |
| 3.3: (3.7) | VALID | |
| Lemma 3.2 (a), (b) | VALID | |
| Lemma 3.3 (a), (b) | VALID | |
| Proposition 3.4 | VALID | |
| Lemma 4.1 | VALID | |
| 4.1: the sets 𝒯(m₁), full measure in the limit | VALID | |
| Lemma 4.2 (a), (b) | VALID | |
| Lemma 4.3 (a), (b), (c) | VALID | |
| Lemma 4.3 (d) | VALID | second proof in Section 4 |
| Lemma 4.4 | VALID | |
| V2, Part II, as used: Lemmas 11.1–11.5, 12.1, 13.1–13.6, 14.1–14.3, 15.1, 15.2, 16.1, Prop. 16.2, Prop. 17.1 | VALID | |
| Interface with Sections 5–8 | VALID | Section 5 below |
| **The part as a whole** | **VALID** | |

## 2. Answers to the special questions

**(a) Sections 1.2 to 1.4.**
- *Is 𝒪 connected?* Yes. r₀ is larger than all bounded gaps and r₀⁺ > r₀, so {x real : dist(x,Σ) < r₀⁺} is an interval. The vertical sections of 𝒪 are intervals symmetric to R. So 𝒪 and 𝒪⁺ are connected. Larger radii r₀⁺, r₀⁺⁺ exist by V2, Lemma 11.2.
- *The function a.* 𝓦 is unique up to an imaginary constant ic, and this changes a = (𝓦−𝓦^♯)/(4πi) by the real number c/2π. Im a(e) = −(ℓ(e)−ℓ(ē))/4π, so a is real on R, and a is constant if and only if ℓ(ē) = ℓ(e).
- *Remarks (i)–(iv).* (i) The half length of a gap is ≤ √2 if its centre is in the range of v, and < 2 otherwise. (iii) If v has the period 1/q, all slopes of L(e,·) are in 2πqZ. All four remarks are correct.
- *(1.5) and the cases.* 𝖽_{φ₀} > 0 holds for a.e. (ω,φ), and for fixed φ ∉ φ₀+Z for a.e. ω (Borel–Cantelli). In case (R) both descriptions (τ = +1 and τ = −1) give the same φ₀.
- *𝗆.* {𝗆 ≤ 𝗊} is the finite union over 10³ ≤ i ≤ 𝗊 of the sets 𝒦_𝗊^{(i)}, which increase in 𝗊. Each is closed: the "bad" sets are open because 𝒥 is continuous, so their measures are lower semicontinuous, and one takes intersections. The set 𝔉_M(𝔬) enters with the right sign (it is closed, its complement is open). 𝗆 does not depend on E₀.
- *1.4.* V² = 1, (1.8), φ̂ = τφ+𝖼 and (1.9) are correct.

**(b) Section 2.** The offset enters only through Lemma 2.2, and the constants there come from compactness and from the linear independence of ϑ′, ϑ, 1.
- *Uniformity near E₀.* This is the region d → 0. It is covered: the lower bound in Lemma 2.2 is c·off* with a quadratic error, not a compactness constant.
- *Edges of gaps.* Only the Hölder continuity of 𝒩, l and ϑ_± up to R is used, and the labels of the gaps through (2.7). No derivative is used on the axis.
- *Critical points.* Derivatives of ϑ_± occur only on discs at height ≥ (15/256)r₀ above the axis, and there only through a supremum over the disc. So zeros of ϑ′ do no harm.
- *Case (A2), a not constant.* Then no relation between ϑ_ς and ϑ_{−ς} exists, and the offset 1 is right. *Case a constant:* then v is reflection symmetric by (A2), and the offset measures the distance to ϑ_{−ς} = −ϑ_ς+2a₀.

**(c) Section 3.**
- *Are the constants linked?* Yes, for any two centres with |e₀−e₀′| ≤ 3r_\*. For the same type, c_ς−c′\_ς ∈ jω+Z with |j| ≤ 14m, up to ε_m. In the symmetric case c_ς+c′_{−ς}+2a₀−c_r ∈ jω+Z, up to ε_m. The proof is a mass count at one common complex energy e₁; there y₊−y₋ ≥ 16η_m, while two unrelated zeros of the same type would force y₊−y₋ < 8η_m.
- *For which phases does Prop. 3.4 hold?* On every line (x+se₁,y+se₂) with ¼ ≤ max|e_i| ≤ 4 the estimate holds for all s ∈ [0,1] for which |d| ≥ 𝔬 or the phase is outside 𝔉_M(𝔬), except for a set of measure ≤ exp(−M^{σ₀}). Here exp(−M^{ϱ₀}) ≤ 𝔬 ≤ 1 and |d| ≤ D_max. There is no condition on (x,y).
- *With which constants?* M_* depends on v, ω and i only. The exponents close because (2+B₁)ϱ₁ = c_A/8 < c_A/4.

**(d) Section 4.**
- *Differentiability of the eigenvalues in the phase* is neither proved nor used. g_a is defined as the expectation Σ_nv′(x+nω)ψ_a(n)². Section 6 uses only matrix elements of v(·+s/2)−v(·−s/2) in the fixed basis ψ_a, see (6.7).
- *Are the sets 𝒯(m₁) of full measure in the limit?* Yes. In case (R) every x with ‖2x−c_r+jω‖ ≥ c₀(1+|j|)^{−1.01} for all j lies in 𝒯(m₁), where m₁ depends only on c₀ (for fixed v, ω). In case (N) |[0,1]∖𝒯(m₁)| ≤ Σ_{m≥m₁}3exp(m^κ−(3/8)m^{2κ}) → 0.
- *Explicit enough for the elimination?* Yes. In case (R) the condition on φ̂ gives z ∈ 𝒯(m₁(c₀)) for the four points z of Section 5. In case (N−) only "a.e. φ for fixed ω" is needed and claimed, and φ ↦ z is affine. In case (N+) the sets are not used. Section 8 uses only (L)_M and (F)_M, not 𝒯(m₁).

**(e) Numerical tests:** see Section 8. All statements of Sections 2 to 4 that I could test were confirmed in three examples that satisfy (A1) numerically; one of them is reflection symmetric (A′), two are not (B, C). The only sentence of the text that failed a test is the one in the Summary (Finding 1, test 10).

## 3. Record of the line-by-line check

**1.3, Remark (1).** On the line n₁−n₂ = p the potentials cancel if ϑ₁−ϑ₂+pω ∈ Z; the two neighbours on the line of a point beside it enter with opposite signs. The same holds for n₁+n₂ = p if v(c_r−x) = v(x). Remark (3): 2‖½+jω‖ ≥ ‖2jω‖. The example λ(sin 2πx+ε sin 4πx) has no reflection symmetry, because the first harmonic forces c_r = ½ and the second one contradicts this.

**Lemma 2.2.**
- (1) If s = 0, comparison of imaginary parts gives Σ = Σ+d inside 𝒢∩R. The left end j₋ of 𝒢∩R is max(min Σ, min Σ+d)−r₀⁺, so the smallest common point has a free interval of length r₀ to its left. Since r₀ is larger than all bounded gaps, it is min Σ and also min Σ+d; so d = 0. The real parts then give μ = κκ̃ and β* = 0, resp. a ≡ a₀ and β* = 2a₀.
- (2) An identity c₁ϑ′+c₂ϑ+c₃ ≡ 0 would make 𝒩 real analytic on the interval 𝒪∩R; but 𝒩 = 0 to the left and 𝒩 = 1 to the right of Σ.
- (3) The quadratic error is dominated by the linear lower bound.

**Proposition 2.1.** Checked: (2.3) implies the claim; (2.4), (2.5); case (α); case (β) and (2.6); at most one gap of order ≤ 4k₁ of each family meets I₀, and the correlated choice for |d| ≤ R gives (2.7); (2.8) and |G| ≤ 13e^{−A} on X. The product Π is even in all signs, so Steps 3–7 of V2, Prop. 16.2 apply without change. I recomputed (2.10) and all sign cases of (2.11). The exponent is B₁ = 2+35/(2α).

*Attempts to break it.* In special cases the statement can be checked by elementary means:
- d = 0, ς̃ = ς, a constant: 𝒩(X) lies in an interval of length ≤ 4ε/|1−μ|, so p ≤ Cε/𝔬.
- a constant, ς̃ = ς, μ = 1, β = 0, d ≠ 0: cover Σ by C/|d| intervals of length |d|; in each of them ν(X∩I) ≤ 2ε. So p ≤ Cε/|d|.
- d = 0, ς̃ = −ς, μ = −1, a not constant: X = {|2a−β| ≤ ε}, so p ≤ Cε^c.

All agree with the proposition, and the first two show that a dependence on log(1/𝔬) is unavoidable.

**(3.2)–(3.6).** Re-derived from V2, 13.2, 13.4, 13.5. In (3.5) the loss of 𝖡₀ passes to the block Λ by V2, (11.7), then one divides by the Blaschke factors with V2, (13.4). (3.6) is the proof of V2, 13.2 with a general loss H.

**Lemma 3.1.** The new part is the disjointness of the intervals j+Λ_i that belong to one small disc. For equal i it follows from the Diophantine condition, for different i from (ii). The count is |𝖨| ≥ 2(N−m′). Parts (1), (3), (4) of the proof of V2, 12.1 do not use that the points belong to one block.

**Lemma 3.2.** Both centres are used at the same energy e₁ = e₀+2iC₁₅η_m, which is allowed because C₁₆ ≥ C₁₃+1. In (b) the point c_r−ζ and the block −Λ inherit hypothesis (i) from (3.7), and Im(c_r−ζ) is close to −y_ς = y_{−ς}.

**Lemma 3.3.** A common type would give ‖(n₁−n₂−j)ω‖ ≤ e^{−3m^κ} with 0 < |n₁−n₂−j| ≤ 2exp(m^κ), against ω ∈ DC_*. So n₀ = 1 for both centres and the types are different. (a) and (b) follow by subtraction and addition.

**Proposition 3.4.** Checked:
- the exchange symmetry K_{y,x} = −𝖿K_{x,y}𝖿 and the sign of g in Step 1;
- the measure 5ε_m^{1/2} in Step 2;
- the pigeonhole count cM^{−2}r_*⁴ in Step 3;
- the claim off ≥ c·min{𝔬,r_*} in all cases; the shifts are ≤ M+14m ≤ 2M, as in the definition of 𝔉_M;
- the choice ε = 8ε_m in Step 4 and the final exponents.

If a is constant and ς̃ = −ς, (A2) supplies the reflection symmetry that Lemma 3.2 (b) needs.

**Lemma 4.1.** (i) Lemma 3.3 (a) on squares of side r_*; the image of ν under 𝒩 is Lebesgue measure. (ii) The discriminant of the comparison polynomial is (𝒩(e)−1+c₊−c₋)² on Σ. The sums are ≤ ½exp(−½m^{2κ}) each for m large.

**𝒯(m₁).** Measurable, because x ↦ μ_n^x(𝒮_m) is upper semicontinuous (𝒮_m is compact). The measure bound is Markov's inequality with ∫₀¹μ_n^x dx = ν.

**Lemma 4.2.** Checked: step (0) in both cases; the polynomially bounded solution in (a) and the ranges [m³,½exp(m^κ)]; the choice of m″ and the number of iterations ≥ (5/6)R/(m″+1) in (b); the exclusion of the last m with e ∈ 𝒮_m in case (N) by |ψ(n₀)|² ≤ μ_{n₀}^x(𝒮_m).

**Lemma 4.3 (a)–(c).** (c): if the centres are more than 14m apart, the window at n_b is good at the energy e_a, and (4.1) at the maximum of ψ_b is impossible. If they are closer, the Wronskian is ≤ δ₀, so ψ_b is close to a multiple of ψ_a, against orthogonality.

**Lemma 4.3 (d), proof in the text.** Correct.
- *Step 1:* ‖χ‖ ≤ e^{C₂₄m} uses (a), (b), (c) with k+R_b in place of k, and (4.3).
- *Step 2:* the terms of order δ cancel exactly.
- *Steps 3, 4:* the points (θ,e) and (θ+δ,e+δg) are both within r₁/2 and r″ of the centre, since δ(1+|g|) ≤ r_*(m₂).
- *Order of the constants:* C₂₄, then C₂₅ ≥ max(2C₂₄+4, C₂₄+5), then C₂₆ ≥ (2C₂₅+2)/γ, then C₂₇ (it depends on C₂₆), then C₂₂. This is not circular, since C₂₇ enters only through e^{C₂₇m^κ}.
- *(4.5):* in case (N) from P_z² = disc+4P and e ∉ 𝒮_{m₂}; in case (R) from Lemma 3.2 (b) with both centres equal, where both types occur because n₀ = 2.

**Lemma 4.4.** 𝖠₁∩𝖠₂ = ∅ because |q₁−q₂| > M. The cut-off g is the image of an orthogonal sum under a projection, so ‖g‖ ≤ 2e^{C₂₃M^{1/2}}. The commutators sit at distance ≥ 3M/4 from the centres. The tail over a ∉ 𝖠_i uses (4.3). The rates satisfy γ/9 ≥ 88γ₃.

**V2, Sections 11–17.** Re-derived in full, including the constants of the mass lemma 12.1. One point is worth recording: Step 4 of V2, 13.4 needs a set of measure less than e^{−3m^κ} at the loss Cm^κ. This needs the large deviation estimate in the sharp form C₀e^{−H/C₀} for all H ≥ K_n, and that is what (F2), i.e. Goldstein–Schlag (3.2), gives for ω ∈ DC_♯. No step of V2 assumes that r₀ is small.

## 4. Second proof of Lemma 4.3 (d)

**Setting.** m₁, x, k, m = 𝗅(k), |n_a| ≤ k as in the lemma. Write e = e_a, θ ≡ x+n_aω mod 1, ψ̃(n) = ψ_a(n+n_a), g = g_a = Σ_nv′(θ+nω)ψ̃(n)², L = L(e) ≥ γ. Put m₂ = C₂₆m with an integer C₂₆ ≥ 13. The constants C, C′ depend on v and ω only; C′ does not depend on C₂₆ and may increase from line to line. "m large" may depend on C₂₆; this is allowed, since C₂₆ is fixed first and C₂₂ afterwards.

Lemma 4.2 (b) for the sizes m and m₂ gives: |ψ̃(0)|² ≥ 1/(400m); the windows 𝖡_n^{(m)}, 14m < |n| ≤ exp(m^κ), are good at (θ,e); |ψ̃(n)| ≤ e^{−γ|n|/2} for |n| ≥ 100m; and 𝖡₀^{(m₂)} is bad at (θ,e).

**1. Exact formulas.** Since 𝖡₀^{(m₂)} is bad, there is 𝔠 = (θ₀,e₀) ∈ 𝔑_{m₂} with |θ−θ₀|, |e−e₀| ≤ r_*(m₂). Let Λ = [−l₁,l₂] be its block, l₁, l₂ ∈ {4m₂,7m₂}, and F(z,e) = ŵ^⊤M_Λ(z,e)û. Let φ⁻, φ⁺ be the solutions of (h(z)−e)φ = 0 with

  (φ⁻(−l₁),φ⁻(−l₁−1)) = û, (φ⁺(l₂),φ⁺(l₂+1)) = (ŵ₁,−ŵ₂).

Then M_{[−l₁,n]}û = (φ⁻(n+1),φ⁻(n))^⊤ and ŵ^⊤M_{[n+1,l₂]} = (φ⁺(n),−φ⁺(n+1)); the second one by downward induction from (p,q)A_e(z+nω) = ((e−v)p+q,−p). As ∂_eA_e = E₁₁ and ∂_zA_e = −v′E₁₁,

  F = φ⁺(n)φ⁻(n+1)−φ⁺(n+1)φ⁻(n) for every n ∈ [−l₁−1,l₂],
  F_e = Σ_{n∈Λ}φ⁺(n)φ⁻(n), F_z = −Σ_{n∈Λ}v′(z+nω)φ⁺(n)φ⁻(n).  (D1)

**2. Decay with the exact rate.** The proof of V2, 13.2 gives for a good window of size m and a solution φ

  |φ(n)| ≤ 4e^{−mL+K_m+m^{1/2}}max{|φ(j)| : |j−n| ∈ {m,m+1}}.

Let 14m < |n| ≤ 8m₂+1. Iterate this ⌊(|n|−14m−1)/(m+1)⌋ times, starting at n. All windows used have centres of modulus > 14m and ≤ 2|n| ≤ exp(m^κ), so they are good. The loss compared with e^{−L|n|} is at most 15Lm+o(m). Hence

  |ψ̃(n)| ≤ e^{−L|n|+C′m} for |n| ≤ 8m₂+1.  (D2)

Let ξ be the solution of (h(θ)−e)ξ = 0 with (ξ(1),ξ(0)) = (−ψ̃(0),ψ̃(1))/|X|², X = (ψ̃(1),ψ̃(0)). Its Wronskian with ψ̃ is 1, and |(ξ(1),ξ(0))| = 1/|X| ≤ 20m^{1/2}. By V2, (F1), |ξ(n)| ≤ e^{L|n|+C′m} for |n| ≤ 8m₂+1.

**3. F and F_z+gF_e are small at (θ,e).** Write φ⁻ = α₁ψ̃+β₁ξ, φ⁺ = α₂ψ̃+β₂ξ. The Wronskians at the ends of Λ give

  |β₁| ≤ e^{−l₁L+C′m}, |α₁| ≤ e^{l₁L+C′m}, |β₂| ≤ e^{−l₂L+C′m}, |α₂| ≤ e^{l₂L+C′m}.

So |F| = |α₁β₂−α₂β₁| ≤ 2e^{|l₁−l₂|L+2C′m}. By (D1)

  F_z+gF_e = −Σ_{n∈Λ}(v′(θ+nω)−g)\[α₁α₂ψ̃²+(α₁β₂+α₂β₁)ψ̃ξ+β₁β₂ξ²](n).

- *First term.* By the definition of g and ‖ψ̃‖ = 1 we have Σ_{n∈Z}(v′(θ+nω)−g)ψ̃(n)² = 0. So the sum over Λ equals minus the sum over n ∉ Λ, where |n| > 4m₂. By (D2) for |n| ≤ 8m₂ and by |ψ̃(n)| ≤ e^{−γ|n|/2} for |n| > 8m₂ it is ≤ Cm₂e^{−8γm₂+2C′m}. The term is ≤ e^{(l₁+l₂)L−8γm₂+5C′m}.
- *Second and third term.* Since |ψ̃ξ| ≤ e^{2C′m} and Σ_Λξ² ≤ |Λ|e^{2max(l₁,l₂)L+2C′m}, both are ≤ e^{|l₁−l₂|L+5C′m}.

Here |l₁−l₂| = l₁+l₂−2min(l₁,l₂) ≤ l₁+l₂−8m₂. With L₀ = L(e₀) and |Λ||L−L₀| ≤ 1 we get, if C₂₆ is large compared with C′/γ,

  |F(θ,e)|, |F_z(θ,e)+gF_e(θ,e)| ≤ e^{|Λ|L₀−4γm₂}.  (D3)

**4. Passing to the polynomial P.** Let F = P·Q̂ in D(θ₀,r₁)×D(e₀,r″). Q̂ is holomorphic there (Cauchy integral of F/P over |z−θ₀| = r₁) and has no zeros. Let M₃ = m₂^κ.
- *Lower bound.* On the circle |F| ≥ e^{|Λ|L₀−CM₃} by V2, (13.4), and |P| ≤ 1. By the minimum principle |Q̂| ≥ e^{|Λ|L₀−CM₃}.
- *Upper bound.* By V2, (13.2), (13.4) and Cauchy's estimate the zeros of P have distance ≥ e^{−CM₃} from the circle. So |P| ≥ e^{−2CM₃} there, and |Q̂| ≤ e^{|Λ|L₀+CM₃} by the maximum principle. By Cauchy the same holds for Q̂_z, Q̂_e at (θ,e), with a larger C.

From F = PQ̂ and F_z+gF_e = (P_z+gP_e)Q̂+P(Q̂_z+gQ̂_e) and (D3), for 4γC₂₆ ≥ 3 and m large,

  |P(θ,e)|, |P_z(θ,e)+gP_e(θ,e)| ≤ e^{−4γm₂+CM₃} ≤ e^{−2m}, |P_e(θ,e)| ≤ 2/r″ ≤ e^{Cm₂^κ}.  (D4)

This is (4.4).

**5. Conclusion.** P_z is bounded below as in the text:
- *n₀ = 1:* P_z = 1.
- *n₀ = 2, case (N):* P_z² = disc_𝔠(e)+4P(θ,e), and |disc_𝔠(e)| > exp(−2m₂^{2κ}) since e ∉ 𝒮_{m₂}.
- *n₀ = 2, case (R):* P_z(θ,e) = 2θ−2a₀−c₊−c₋+O(η^α) by (3.3), and 2a₀+c₊+c₋ ∈ c_r+jω+Z up to ε_{m₂} by Lemma 3.2 (b). So |P_z| ≥ ‖2x−c_r+(2n_a−j)ω‖−2ε_{m₂} ≥ ½exp(−m₂^{2κ}), because x ∈ 𝒯(m₁).

Hence |g| ≥ (½exp(−m₂^{2κ})−e^{−2m})e^{−Cm₂^κ} ≥ e^{−m} for m ≥ m₁ large, because 2κ < 1. ∎

*Meaning.* Up to exponentially small errors g = −F_z/F_e = −P_z/P_e. This is the Feynman–Hellmann formula for the curve F(θ,e) = 0, but no curve of eigenvalues is needed.

## 5. Interface with Sections 5 to 8

| Used in | What is used | Check |
|---|---|---|
| Section 5, setting | z = ½(φ̂−p₀ω+i₀) ∈ 𝒯(m₁) | (R): ‖2z−c_r+jω‖ ≥ (c₀/3)(1+\|j\|)^{−1.01}, so m₁ = m₁(c₀). (N−): a.e. φ |
| Lemmas 5.1, 5.4; 8.1 | (F)_M | directions (1,τ) and rescaled lines have max\|e_i\| in [¼,4]; 𝔬 ≥ exp(−M^{ϱ₀}); the shifts \|j\| ≤ 2M are the ones excluded in (5.6) and by (R), (N+) |
| (6.2)–(6.4), (6.6), 6.5 | Lemma 4.3 (a)–(d) with 2k, (4.2), (4.3) | C₂₃ ≥ 100 is allowed; 𝖰 = exp(C₂₃𝗅(2k)) dominates e^{100𝗅(2k)} and e^{𝗅(2k)} |
| (6.7) | orthogonality of the ψ_a, g_a as an expectation | no derivative of an eigenvalue |
| 7.2, (D1′), item 2 | Lemma 4.4 with x = z, M = m₀ | \|q₁−q₂\| > m₀, \|q_i\|+m₀ ≤ k, 𝗅(k) ≤ m₀^{1/2}, \|d\| < ρ² ≤ ½𝖰^{−1}, \|s\|/2 ≤ e^{−5γ₃m₀}: all satisfied |
| 7.3, Lemma 7.2 | Prop. 3.4, 𝒯(m₁), closedness of (F)_M | correct; the union over i ≤ 𝗊 avoids any question of measurability of i(ω) |
| Section 8 | (F)_M, (L)_M only | 𝒯(m₁) and i(ω) are not needed, as the remark after Lemma 5.4 says |

Theorem 1 (0) claims exactly what this delivers: boundedness of 𝗆(ω,·) for 𝖽_{φ₀} ≥ c in the cases (R), (N+), and only finiteness for a.e. φ in case (N−).

## 6. Sources read at the quoted places

- M. Goldstein, W. Schlag, arXiv:math-ph/0501005v2: (3.2), (3.8), (4.1), (4.4), Prop. 4.3, Cor. 4.4. (F1), (F2) of V2 are quoted correctly, also for complex energies and for y ≠ 0.
- A. Avila, arXiv:0905.3902v1: Theorems 5 and 6.
- R. Han, S. Zhang, arXiv:1803.02035v2: Theorem 1.5.
- V2 (5.1–5.2, 6.1–6.4, 11–17), AE (1.1, (4.1), 4.1–4.3, 5.1, 5.2) with the corrections, S (Theorem S1, Corollary S2): the quotations in 1.6 and in Sections 2–4 are exact, and their hypotheses hold where they are used.

## 7. Finding and remarks

**Finding 1. A false sentence in the Summary.**
- *Place.* Section 0, "Result": "without interaction there are, for every δ > 0, lines n₂ = τn₁+p such that all products of one-particle eigenfunctions with centres on this line have energies in (E₀−δ,E₀+δ), whatever the phases are."
- *What is wrong.* "All" is false for small δ. After the transformation 1.4 the energies are E₀+e_a−e_b, where e_a, e_b are eigenvalues of h(ϑ₁), h(ϑ₂), and the centres are n and n+p. When the phase passes a crossing of two wells, the maximum point of an eigenfunction jumps from one well to the other. So there are pairs with the centres n, n+p for which e_a and e_b lie on different sides of a gap, however close the phases at the two centres are. Test 10 shows this in three examples, with a gap of length about 1.9 and phase differences down to 10⁻⁸.
- *Another definition of the centres does not help.* Let the eigenvalues of h(ϑ_i), i = 1, 2, be numbered by their centres, e_n^{(i)}, n ∈ Z, in any way such that for some bounded gap G of Σ the set {n : e_n^{(i)} > G} has the density 1−𝒩(G). Suppose that for every δ > 0 there is p with |e_n^{(1)}−e_{n+p}^{(2)}| < δ for all n. If two different p occur for values δ < |G|, then {n : e_n^{(2)} > G} is periodic and its density is rational; but 1−𝒩(G) is irrational. If only one p occurs, then h(ϑ₁) and h(ϑ₂) have the same eigenvalues, and this is false for a.e. pair of phases.
- *How serious.* No statement and no proof uses the sentence. It should be corrected, because a reader may take it literally.
- *Corrected text.* "without interaction there are, for every δ > 0 and all phases, lines n₂ = τn₁+p on which the potential v₁(θ₁+n₁ω)+v₂(θ₂+n₂ω) differs from E₀ by less than δ; so for typical phases there are infinitely many products of one-particle eigenfunctions with centres near such a line and with energies close to E₀." [An eigenfunction ψ_a of h(ϑ₁), shifted by p, is an approximate eigenfunction of h(ϑ₂) with an error ≤ Cδ. So its spectral measure for h(ϑ₂) has a mass ≥ 1−Cδ within δ^{1/2} of e_a, and h(ϑ₂) has an eigenfunction near the same place with an energy in this interval.] In the examples of test 10 most of the products with centres exactly on such a line also have energies close to E₀.

**Editorial remarks (not needed for correctness).**

- **R1** (Summary, 1.7). "Derivatives of the eigenvalues with respect to the phase" is informal. Suggested text: "a lower bound for the slopes g_a = Σ_nv′(x+nω)ψ_a(n)² (formally the derivatives of the eigenvalues e_a in the phase; differentiability is neither proved nor used)".
- **R2** (1.2). One could add: "(A2) does not depend on the radii: two choices give the same ℓ on the smaller set, and a is holomorphic on the connected set 𝒪."
- **R3** (3.1). κ < c_A/100 uses α ≤ 1/2 (V2, Lemma 11.4); this could be said.
- **R4** (Lemma 4.2). n₀ denotes the maximum point of |ψ|, but in 3.1 and in 4.3 (d), Step 4 it is the number of zeros. Another letter would be better.
- **R5** (4.3 (d), Step 4). One could add that δ(1+|g|) ≤ r_*(m₂), so that (3.5) applies at (θ+δ,e+δg).
- **R6**. (A1) is a real restriction. For v = 4cos2πx+0.4cos4πx it fails numerically (test 5). It is stated as a hypothesis, and in Sections 2–4 it is used only for the connectedness of 𝒪 and in Lemma 2.2 (1).
- **R7** (Summary, "Status"). V2, Section 17 is named there only for Section 9, but the proof of V2, Prop. 17.1 is also used in 3.4, as 1.6 says correctly. Suggested text: "V2 (Part I, Sections 11–16 and the proof of Prop. 17.1; for Section 9 also the rest of Sections 17, 18)".

## 8. Numerical tests (evidence only, not part of any proof)

ω = (√5−1)/2. Potentials: A = 4cos2πx+0.4cos4πx, A′ = 4cos2πx+0.2cos4πx (both reflection symmetric), B = 4cos2πx+0.4sin4πx, C = 4cos2πx+0.4cos(4πx+1) (both without reflection symmetry). The code is in `checks/audit-a-all-energies-general`.

1. *Lyapunov exponent*, at five energies near Σ for each of A and B. L > 0 (A: 0.42 to 0.88, B: 0.68 to 0.74), and L(e,·) has slope 2π on (0,0.3).
2. *Zeros at complex energies* ((3.2), Lemma 3.2), at four complex energies for each potential. The zeros in z of the box determinant form two families at the heights y_±(e). Within a family they differ by multiples of ω mod 1 (median defect 4e-12 to 6e-10). ζ₊+ζ₋−2a(e) is constant mod Z+ωZ up to 4e-15 (B, C); without the term 2a(e) the defect is 7e-4 to 3e-3. In A, A′ ζ₊+ζ₋−c_r ∈ Z+ωZ up to 4e-15.
3. *Labels of eigenvalues* ((2.1), (3.4), Lemma 3.2 (a)), two phases x for each potential. For all (600 or 601) eigenpairs with |n_a| ≤ 300 there are a sign ς and an integer j, |j| ≤ 45, with x+n_aω−ς(𝒩(e_a)−1)/2−a(e_a)−c_ς ∈ Z+jω up to a defect ≤ 7e-7 (A, A′, C), ≤ 2e-6 (B). The constants c_± were taken from one complex energy; the search range was |j| ≤ 60. For the other sign the median defect is about 2e-3, which is the level of chance; without a(e) it is 1.0e-3 to 1.4e-3 (B, C). For |n_a| ≤ 1000 the smallest spacing is 1.4e-7 to 2.2e-6 and the smallest slope 1.9e-4 to 8.8e-3.
4. *Slopes* (60 digits). Finite differences of box eigenvalues agree with g_a up to 2e-24, and −F_z/F_e and −P_z/P_e agree with g_a up to 1e-16, also for the four smallest slopes of each example. Small slopes occur when ζ₊ and ζ₋ are close.
5. *(A1), Lemmas 2.2 and 4.4.* For A′, B, C the slope is 2π on [0.24,0.27] for dist(e,Σ) ≤ 2.05 (grid of step 0.15), and the largest gaps are 1.89 to 1.93, so (A1) holds. For A (A1) fails: at e = −5.6, −5.8, −5.84 the slope jumps from 0 to 4π, although these points are closer to Σ than the length 1.931 of the largest gap. The smallest singular value in Lemma 2.2 (3) is 7e-4 to 1.3e-3. The error ‖(K−d)g−δ₀‖ in Lemma 4.4 falls from about 2e-2 (M = 20) to 1.4e-7 or less (M = 120).
6. *Near-resonant phases* (A′, x = (c_r−17ω+δ)/2). The minimum of |g_a| over |n_a| ≤ 60 is 184δ for δ = 1e-9 to 1e-3. For δ = 0 the operator is reflection symmetric about n = 17/2, so all slopes are exactly 0 (numerically min|g_a| = 1e-14; nearly equal eigenvalues mix in floating-point arithmetic). So a condition on 2x−c_r+jω as in 𝒯(m₁) is necessary, and (4.5) has the right form.
7. *Discriminant on Σ* ((3.3), Lemma 4.1 (ii)). ζ₁−ζ₂ = ±(𝒩(e_a)−1+c₊−c₋) mod Z+ωZ up to 1.3e-6 (error of the count of eigenvalues), and ζ₁+ζ₂ = 2a(e_a)+c₊+c₋ mod Z+ωZ up to 4.3e-13.
8. *Free two-particle operator* (Prop. 3.4), d = 0, 160 values of s, M ≤ 60. Off resonance the median residual decays to about 1e-8 and the share of bad s goes to 0. On x−y = 3ω with e = (1,1) the residual stays at about 0.06 for all s once M ≥ 40. On x+y = c_r+3ω with e = (1,−1) this happens only for the symmetric potential A′, not for B and C (which have no c_r; I took c_r = 0 there). So 𝔉_M(𝔬) has the right form.
9. *Estimate (D3) above* (110 digits, six eigenpairs, four blocks each). Relative to e^{|Λ|L}, |F| is e^{−2min(l₁,l₂)L} up to a factor e^{±2.1}; |F_z+gF_e| is larger than e^{−2min(l₁,l₂)L} by a factor between e^{3} and e^{9}; |F_e| is between e² and e^{10}.
10. *Products of eigenfunctions* (Finding 1). Pairs of eigenfunctions of h(x) and h(x+η) with the same maximum point, |n_a| ≤ 2800, for v = 4cos2πx and for B, two phases x each. The share of pairs with |e_a−e_b| > 0.1 is about one half for η = 10⁻², 0.8 percent for 10⁻³, and 0.1 to 0.4 percent for 10⁻⁴. So for small η most pairs have nearly equal energies. But the largest |e_a−e_b| is 1.92 to 1.98 for each of the three η. For v = 4cos2πx, A′ and B there is a phase x\* such that for η = 10⁻², 10⁻⁴, 10⁻⁶, 10⁻⁸ eigenfunctions of h(x\*−η/2) and h(x\*+η/2) with maximum point 0 have energies that differ by 1.90 to 1.94. The corrected text of Finding 1 is confirmed: for every eigenfunction of h(x) with |n_a| ≤ 1000 there is one of h(x+η), η = 10⁻³, 10⁻⁴, 10⁻⁵, whose centre has distance ≤ 9 from n_a and whose energy differs from e_a by at most 19η (v = 4cos2πx and B, one phase x each).

## 9. Limits of this audit

- I read Sections 5 to 9 for the interface only; their proofs belong to the other referees.
- I did not re-derive AE, Lemmas 5.3 and 7.1, which are used only in Sections 6 and 7.
- I did not read V1. I used it only through V2 and AE.
- The paper of Goldstein and Schlag in Ann. of Math. 154 (2001), which V2 names as the origin of (Q8), was not consulted. V2 cites Han–Zhang for the statement.
