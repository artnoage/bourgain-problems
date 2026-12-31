*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GENERAL-POTENTIALS.md`; the findings F1 to F4 and F7 are carried out there, and S1, S2 are added as Theorem 3(c). The programs are in `checks/audit-b-general`. sha256 of the original report: 455e6e9c00d06758dbe63c244063af6c2d76b64c2397e5ba44a85ffdae8d4aeb.*

# Audit B of RESULT-GENERAL-V.md: Sections 14 to 19

30 December 2026.

Text audited: the first version of `NOTE-GENERAL-POTENTIALS.md`, 116421 bytes, sha256 e6d0ea3472984c2437537ac4bf0633d175822740f92745cf08b9dfeef4c6f9fd. Older text [V1]: `RESULT-V1.md`, sha256 9e9cdf0ed423cca54ed65cf491a31edeadee7c93c20a589bbb9ac5d82544eeaf.

My part: Sections 14–19. I also read Sections 11–13 line by line, because Sections 14–17 use them, and I read Part I (Sections 4–10), but I did not audit Part I.

## 0. Result

**Part as a whole: VALID WITH MINOR FIXES.** The fixes concern only the comments in 19.2(b) and 19.3 and one phrase in the Summary. No mathematical statement and no step of a proof in Sections 14–18 has to be changed.

- I derived every step of Sections 14–18 and of 19.1 again by hand, in four separate passes. I found no error and no gap. Where the text refers to [V1] I opened [V1]; the arguments work under the new hypotheses.
- Theorem 2 is valid *given Theorem R* (Part I, other referee).
- The statements of Sections 11–13 are used in Sections 14–17 exactly as they are proved there.
- Two points go beyond the text and may be worth including. (1) Theorem 3(b) can be strengthened: in Corollaries 4 and 5, for a.e. ω, *all* energies are localized unless v₂(x) = c₀−v₁(±x+c) for constants c₀, c (Section 8, S1, with full proof). (2) In that remaining case the exclusion of the energy c₀ is necessary for a theorem about every θ, not only for this method (S2).
- 19.2 and 19.3 do not cite four closely related papers, two of them from the last two weeks (F1, F2).

## 1. Verdicts

Constants: "data" means v (or v₁, v₂), ω, the radii r₀ < r₀⁺ < r₀⁺⁺ with y_a, y_b, and the constants C₀, A₀, γ, α derived from them.

| Statement | Verdict | Constants depend on |
|---|---|---|
| Lemma 14.1 | VALID | none (constant 4/3) |
| Lemma 14.2 | VALID | r₀ only |
| Lemma 14.3 (i)–(iii) | VALID | data and κ; uniform in phase and energy |
| Lemma 15.1 | VALID | h_* |
| Lemma 15.2 | VALID | v, ω, h_*, γ, C₀, A₀; acceleration not used |
| (15.2), (15.3), (15.4) | VALID | the same, and α |
| Lemma 16.1 (a), (b), (c), (d) | VALID | no constants |
| Proposition 16.2 | VALID | δ, E_max, data of both potentials; ineffective (compactness); uniform in E, μ, β, p, ε |
| Proposition 17.1 | VALID | γ_LD = c₆/2 and σ₀ do not depend on δ; M_* depends on data and δ; uniform in E ∈ 𝓔(ω), θ, e |
| Theorem 2 | VALID | given Theorem R (Part I); ε₀(ω,δ) not effective |
| Theorem 3(a) (= 16.1(c)) | VALID | – |
| Theorem 3(b) (18.1) | VALID | – (can be strengthened, S1) |
| Criterion 18.2 | VALID | – |
| Corollary 4 and Example (18.3) | VALID | h₁, η₁ depend on λ₁, λ₂ only, not on ω |
| Corollary 5 (18.4) | VALID | λ₀ depends on v₀ only, not on ω |
| Proposition 6 (18.5) | VALID | – |
| 19.1 | VALID | (can be extended, S2) |
| 19.2(b) | VALID WITH MINOR FIXES | one speculation is outdated (F2) |
| 19.3 | VALID WITH MINOR FIXES | missing references (F1) |

I did not find an error in Sections 11–13 either; the verdict on them belongs to audit A.

## 2. Findings

**F1 (minor; 19.3, attribution and novelty).** The last sentence claims novelty for the mass lemma and its use for the phases of bad windows without naming the nearest literature. Proposed replacement for the last sentence:

> R. Han and W. Schlag, arXiv:2212.05988v2 (4 Jan 2023), express the acceleration by the number of zeros of Dirichlet determinants in an annulus, also at break points away from the real axis (Theorem 4.1, Remark 4.2), and by the Riesz mass of n^{−1}log‖M_n‖ (Theorem 5.1), and prove one-particle localization at acceleration one for even potentials (Theorem 1.6). L. Ge and S. Jitomirskaya, arXiv:2407.08866v3 (29 Nov 2026), prove for supercritical type I energies a correspondence between the rotation numbers of the dual centre and 𝒩 (Theorem 1.5) and 1/2-Hölder continuity of 𝒩 (Theorem 1.3). Simultaneously with this text, D. Fan, X. Li and Q. Zhou, arXiv:2612.44182v1 (28 Dec 2026), proved for Diophantine frequencies near such energies that −log|G_k|/|k| → L(E) (Theorem 1.4), which is sharper than Lemma 15.2 when the acceleration is one, and a quantization of the phases by 𝒩 (Theorem 1.7), which is the infinite-volume form of (11.6) and (13.5). As far as I know, the following is new: Theorem R; the mass lemma 12.1 for several blocks at a common height, with the finite-volume phase formula up to exp(−M^c) (Lemmas 13.5, 13.6); the flatness statement (Proposition 16.2) outside the almost Mathieu case; and the results of Section 2.

**F2 (minor; 19.2(b), last sentence).** The text says that for several break points two phases "could differ by a multiple of ω on a set of positive ν-measure". For Diophantine ω a simultaneous paper excludes this for the limit phases: L. Ge, S. Jitomirskaya, *Supercritical Anderson localization for Diophantine frequencies*, arXiv:2612.25132v1 (15 Dec 2026), Theorem 1.2. Outside a set of energies of Hausdorff dimension 0 and ν-measure 0, an energy E of acceleration k is a generalized eigenvalue exactly for the phases in 2k orbits θ_j+Zω, and ‖θ_i−θ_j−nω‖_𝕋 ≥ c_E(1+|n|)^{−b_E} for i ≠ j and all n ∈ Z. Proposed text:

> If several break points lie in (0,h_*), the corresponding functions ϑ can have branch points in the upper half-plane. For ν-almost every energy E of acceleration k there are exactly 2k phases θ_j mod Zω+Z at which E is a generalized eigenvalue, and ‖θ_i−θ_j−nω‖_𝕋 ≥ c_E(1+|n|)^{−b_E} for i ≠ j (L. Ge, S. Jitomirskaya, arXiv:2612.25132v1, Theorem 1.2). The present method would need a quantitative form: such a separation at scale M for all E outside a set of ν-measure ≤ exp(−M^c).

**F3 (minor; Summary, third bullet).** "v_i is close to 2λ_icos2πx (λ_i > 1, closeness independent of ω)" should say that closeness is measured on a wide strip. In Corollary 4 one needs |f_i| ≤ η₁ on |Im z| < h₁ with h₁ > y_a+1 > 1. A perturbation εf with f analytic only in a narrow strip is not covered by Corollary 4, only by Theorem 1 (with |ε| small depending on ω) and by Theorem 2 with the finite set of Theorem 3(a). The statement of Corollary 4 itself is correct.

**F4 (minor; 18.3, attribution).** That small analytic perturbations of the supercritical almost Mathieu potential have L > 0 and acceleration one on the spectrum is due to Avila: [A] = arXiv:0905.3902v1, "Example Theorem" in the introduction, and the lemma in its proof at the end of Appendix A. The theorem is stated for every irrational frequency; the proof fixes the frequency first. New in 18.3 are the proof that the closeness does not depend on ω and the admissible radius larger than all gaps. A reference should be added.

**F5 (optional; 19.1).** 19.1 covers only v(x+1/2) = −v(x). See S2 for the general statement and for the necessity of the exclusion.

**F6 (optional; Corollary 5).** According to the numerics, "counted with multiplicity" cannot be dropped. For v₀ = cos2πx−¼cos4πx (maximum of order 4, at most two *different* zeros of v₀−E′) and λ = 10, 5 % of the computed eigenvalues, near the top E ≈ 15.07, have acceleration 2.

**F7 (optional; 16.2).** One could say that C_F is not effective: Step 8 is a compactness argument. So M_* and ε₀(ω,δ) are not effective either. This agrees with 19.2(c).

### Answers to the questions in the instructions

- **(a) Section 14.** Double wells are handled by the set Exc: two distant bad windows force e into an energy set of ν-measure ≤ 5ε_m, and 14.1 turns this into a small set of phases. There are at most two centres (13.1). Everything is uniform in phase and energy.
- **(b) Section 15.** All bounded gaps are controlled, each by its Johnson–Moser label. Gaps of length ≥ g₀ are finitely many and are absorbed in the constant, so small labels need no other argument. DC_♯ suffices; it is used only through (F1) and (F2). The constants depend on ω, in practice strongly (6.4).
- **(c) Section 16.** 𝔼(ω) is well defined and finite; the signs in (16.1) are right, also for μ < 0; part (d) is right. The constant in 16.2 depends on δ, ω, v₁, v₂ and E_max, and is uniform for dist(E,𝔼(ω)) ≥ δ. Energies E for which E−x is in the spectrum for no x or few x are covered.
- **(d) Section 17.** (LD) is proved for all M ≥ M_*, all θ and all e with ¼ ≤ max|e_i| ≤ 4. One component of e may be small or 0 (μ = 0). The passage from phases to energies is 14.1 together with |T| ≥ |T″|/20.
- **(e) Section 18.** The moment conditions are right and can be sharpened (S1). In Corollary 4 one radius beats all gaps for every ω, because at height y_a the cocycle is uniformly hyperbolic with slope 2π for every |e| ≤ R₀, whatever ω is, and R₀ is larger than the spectrum plus its diameter. In Corollary 5 the slope is π times the number of zeros of v₀−E′ in a thin strip, which is two. The hypothesis forces v₀ to have exactly two critical points, the maximum and the minimum, both nondegenerate; 18.4(i) treats the double zeros there. The stronger form that was added last (different v₀^{(i)}, opposite third moments) is right.
- **(f) 19.1.** Yes, 0 is exceptional for v(x+1/2) = −v(x), and more is true (S2, S3).

## 3. Interface with Sections 11–13

| Used in | Statement used | Check |
|---|---|---|
| 14.1, 14.3 | Lemma 11.4 (Hölder continuity of 𝒩) | α is one exponent for all energies; used for intervals only |
| 14.3 | (13.1), Lemma 13.1 with M′ = M, Lemma 13.6 | in 13.1 the third bad window is excluded for all windows in [−M,M]; 13.6 is used only for \|n₁−n₂\| > M/16 and in one square of side r_*, as proved |
| 16.1, 16.2 | (11.4), (11.5), (11.6), l ≥ 0 with l = 0 exactly on Σ, Hölder continuity of w up to R | used as stated; 𝒪 is built with r₀⁺ < r₀⁺⁺, so all functions are bounded on the closure |
| 17.1, Step 1 | Lemma 13.3 for the box M₅ = ⌊M/2⌋ | real g; the lemma gives error ≤ e^{−γM/4} and norm ≤ e^{4m^{1/2}}, 17.1 uses the weaker e^{−2c₆M} (c₆ ≤ γ/200) and e^{5m^{1/2}} |
| 17.1, Step 3 | Lemma 13.5, (13.5) | centres are bad points; at most two pairs (ς,c) per centre; the pairs do not depend on (θ,e) in the square |
| Theorem R | (LD) for all M ≥ M_*, real E ∈ 𝓔(ω), all θ, all e with ¼ ≤ max\|e_i\| ≤ 4 | proved in exactly this form; in 8.1 it is used on lines with e = x/𝖶 and also with small or zero components |

Order of the choices: data → κ = c_A/(4B₀) → "M large"; in 16.2, C₂ → C₃; in 15.2, γ, C₀, A₀ → C₁₇ → g₀. The number δ enters only through C_F and M_*. The Borel set F in Section 8 does not depend on 𝓔(ω), so the Fubini step behind "a.e. θ" needs no regularity of ω ↦ 𝓔(ω).

Facts from Sections 11–13 that I derived again: (11.1)–(11.7); D(e) = l(e)+l(ē) ≥ c₂Im e; Hölder continuity of 𝒩 from the Poisson integral of L; Lemma 12.1 (needs the exponent e^{−H/C₀} in (F2) with C₀ independent of n; formulas (3.2) and (4.1) of [GS] give this; the arithmetic excludes q = 1, 2, 3 as claimed); 13.1 (q = 3); 13.4 (Rouché); 13.5 (types of the zeros, |h′| ≤ 8η_m/Im e, passage to R); 13.6 (n₀^{(1)} = n₀^{(2)} = 1 with opposite types).

## 4. The proofs, step by step

### Section 14

**14.1.** For x ∈ T, ⟨ψ,χψ⟩ ≥ 1−(δ′/2)²/δ′² = 3/4 by Chebyshev, and ⟨ψ,χψ⟩ is at most the trace over [−M,M]. The integral of ⟨δ_n,χ_S(h(x))δ_n⟩ over x is ν(S) for each n. The trace is a Borel function, so the bound holds for the outer measure of T. This matters in 17.1, where e(t) is chosen without measurability.

**14.2.** Conjugation with e^{±c₇n} costs ≤ 2(e^{c₇}−1) = r₀/2 < dist(e,Σ)/2.

**14.3(i).** If dist(e,Σ) > r₀, then |ψ(0)| ≤ (4/r₀)e^{−c₇M} < e^{−c₆M}, since c₆ ≤ c₇/8. If all W_n with |n| ≤ M/2 are good, the iteration gives e^{−γM/4} < e^{−c₆M}.

**14.3(ii).** From 11M/16 ≤ |n| ≤ 13M/16 one has |n−n₁| ≥ 3M/16. After ⌊M/(9(m+1))⌋ steps the distance to n₁ is still > M/16, and |n| ≤ 0.93M ≤ M−m.

**14.3(iii).** This is the double-well case.

- By 13.1 there is no third bad window away from n₁, n₂. So ψ is ≤ e^{−γM/45} at all points of [−M/10,M/10] at distance ≥ s₁ = ⌊M/40⌋ from both.
- 0 is within s₁ of one n_i, since |ψ(0)| ≥ e^{−γM/200}.
- The cut-off points have distance ≥ s₁ from both centres, because M/16−M/40−1 ≥ M/40.
- 1/45−1/200 > 1/100 gives the approximate eigenvector with error δ′/2.
- By 13.6 and the Hölder continuity, ν(S_{δ′}) ≤ 5ε_m, and (4/3)·5 ≤ 7.
- The sum over O(M²) pairs and O(r_*^{−2}) squares is absorbed because κ < c_A/2.

The number of centres (at most two) comes from 13.1. All constants are uniform in phase and energy.

### Section 15

**15.1.** tanh(π(z−x_j)/(4h_\*)) maps the strip onto the unit disc; at x\* it is ≤ tanh(π/(8h_\*)).

**15.2.**

- (1) At least one of the two vectors is not 0. Otherwise the equation at n = 0 gives 𝖦(1,1) = 𝖦(1,2) = 0, and the equation at n = 1 for the column k = 1 gives 𝖦(2,1) = 1, against 𝖦(2,1) = 𝖦(1,2).
- (2) f_x(π/2) = π for all x, so β_n counts sign changes up to a bounded error; hence 1−𝒩(e) = dω+j₀ and k = −d ≠ 0.
- (3) S_{n+1} ≥ (1+g²/4)S_{n−1}, which gives (15.1).
- (4) ∂_βf_x = |A_eê|^{−2}. The iterated derivative formula and (15.1) give |α′| ≤ Cg^{−4}.
- (5) n = ⌈C₁₇log(1/g)⌉. The bad set 𝔅 has measure ≤ g⁸ by (F2) with H = nγ/2; this needs the linear exponent. So α(𝔅) misses a translate of (π/2)Z.
- (6) F has the sign (−1)^{q_i} at 2|d| consecutive points, hence ≥ 2|d|−1 zeros; Lemma 15.1 gives |d| ≤ Cn.

Gaps of length ≥ g₀ are finitely many. They have finitely many labels and are absorbed in C, so small labels need no other argument.

**(15.2)–(15.4).** γ₁ = min(1,cα,c/2) works. (15.3) uses only ‖jω‖ ≥ c|j|^{−1.01} for |j| ≤ 2k₀. In (15.4), cq^{−1.01} ≤ 1/q⁺ < 1/κ gives κ/q ≤ Cκ^{1/101}, and a block of q integers has at most q|J|+3 points in J. DC_♯ enters only through (F1), (F2); for the counting DC_* is enough.

### Section 16

**Geometry.** 𝒢 and 𝒢⁺ are connected, because all vertical sections are symmetric intervals over an interval. z ∈ 𝒢⁺ implies E−z̄ ∈ 𝒪̃₁⁺.

**16.1(a).** The imaginary parts are −ỹ_ς̃(E−z̄) with sign −ς̃, and μy_ς(z) with sign μς. Hence μ ≠ 0, μς has the sign −ς̃, and l̃(E−x) = |μ|l(x).

**16.1(b).** The substitution z = E−z̄′ gives the relation with μ^{−1} and −β/μ, for either sign of μ.

**16.1(c).** j₋ is the larger of the two left ends. By (a), every x ∈ Σ∩J satisfies both x ≥ min(Σ∩𝒪₁) and x ≥ E−max(Σ̃∩𝒪̃₁), so x ≥ j₋+r₀⁺. This is Theorem 3(a). The admissible x are r₀-separated, so 𝔼(ω) is finite.

**16.1(d)** (added last).

- 𝓦 → 𝓦+iκ leaves ℓ̂ fixed and adds κ/2π to a. So ϑ₊ and ϑ₋ move by the same real constant, which β absorbs.
- For two pairs of radii the third pair is (min(r₀,s₀), min(r₀⁺,s₀⁺)); it is again an admissible pair.
- The two functions ℓ agree, because a convex function with slope 2π on two intervals has slope 2π between them.
- Large → small radii: restrict to the components that contain x₁ and E−x₁, with x₁ ∈ Σ∩J from (c); there both distances are 0.
- Small → large radii: the identity theorem on the connected set 𝒢⁺; the conditions on x₀ become weaker.

I tried to construct a failure of (d) with components that merge when the radius grows, and found none: the merged component contains the small one, and (16.1) propagates over all of 𝒢⁺.

**16.2.** 𝓛 = log(1/p)+log A, R^α = C₂^{−3/2}𝓛^{−5/2}, k₁ ≈ C₂𝓛².

- *Reduction.* A ≤ C𝓛^{B₀} gives the claim in both cases log A ≤ log(1/p) and log A > log(1/p).
- *Step 1.* 𝒩 and 𝒩̃(E−·) vary by ≤ CR^α on I₀, which is ≪ k₁^{−1.01} ≈ C₂^{−1.01}𝓛^{−2.02}. So each family has at most one gap of order ≤ 4k₁ in I₀; unbounded gaps are included as order 0.
- *Step 2.* (16.3) and (16.4) hold with μ̂ = ςς̃μ. On X: |G| ≤ 4πε ≤ 13e^{−A}.
- *Step 3.* Across a gap G_k ≠ G′ the jump of 𝗏² is (l+ib)²−(−l+ib)² = 4ibl with b = π(𝔫′−𝒩). It is 0 on Σ and on G′. Π is a polynomial in the squares, and one of its factors is G.
- *Step 4.* The jump functions vanish at the ends of the gaps, so their zero extensions are α-Hölder and |g_k| ≤ C|G_k|^α; the sum is ≤ Ce^{−A/2}. After subtraction the functions are continuous across R off the finitely many remaining gaps, hence holomorphic there.
- *Step 5.* On the circle: P ≤ log(16/(15R)). On the small discs: p_s ≥ 1 and P ≤ Λ. On the rest of X₀: u ≤ −A/2 and Φ ≤ Λ. So u+(A/2Λ)Φ ≤ 0 on the boundary. P is continuous because ν is Hölder; this is where positive capacity of X₀ enters.
- *Step 6.* |z−t| ≤ 13R/64 gives log(960/208) = 1.53 > 1.5. p_s ≤ 10/(γ₁k_s). With (15.4), ΛΣp_s ≤ C(1+log C₂)(C₂^{−3/2}𝓛^{−1/2}+C₂^{−100/101}𝓛^{−99/101}) ≤ 1/2 for C₂ large.
- *Step 7.* One factor is small on a quarter of D₁. The mean value property gives it on D₁. In the chain, with u = 2^jR/64: distances ≤ 11u, Im z ≥ 14u, reach 29u < 2Y. log₂121 = 6.92 < 7 gives R⁷.
- *Step 8.* ς₁Q is the left side of (16.1) with signs κ̃ = ς₁ς̃, κ = ς₂ς and a suitable real β*. The parameter set is compact, including dist(E,𝔼(ω)) ≥ δ, and sup|Q| over a disc of radius Y/16 is continuous on it.
- *Exponent.* A ≤ C𝓛·𝓛^{35/(2α)}, i.e. B₀ = 1+35/(2α), which is 36 for α = 1/2 as in [V1].

Energies E for which E−x lies in the second spectrum for no x or for few x are covered: then ν(X) ≥ p fails, or X₀ ≠ ∅ and the compactness argument applies.

### Section 17

- *Step 1.* (H₀−E)g = Σψ_j(0)[(h₁−E_j)χ₁ψ_j⊗g_j+χ₁ψ_j⊗(h₂−(E−E_j))g_j]. The three errors are bounded as stated; the irrelevant j cost (2M+1)^{1/2}e^{−c₆M}. In the case dist > r₀ the truncation error (8/r₀)e^{−c₇M₅} is ≤ e^{−2c₆M}, since c₆ ≤ c₇/8.
- *Step 2.* The substitution s = θ₁+te₁ gives ≤ (1+1/|e₁|)|Exc₁| ≤ 5|Exc₁|. This is where |e₁| ≥ ¼ is used. The labelling |e₁| ≥ |e₂| is allowed by 16.1(b).
- *Step 3.* n₁, n₂: O(M²); squares: O(r_*^{−4}); at most 6 values of each k_i and 2 pairs per centre. x₂−μx₁ does not depend on t, so β is constant on a class. If e₂ = 0, then μ = 0, and nothing changes.
- *Step 4.* ‖χ₁ψ_j‖ ≥ |ψ_j(0)| ≥ e^{−c₆M}, and 4e^{−γM/10+γM/200} ≤ ½e^{−γM/20}. |T| ≥ |T″|/20. Lemma 14.1 gives ν₁(S_{δ′}) ≥ p, and S_{δ′}∩Σ₁ ⊂ X with ε = 8ε_m, because 2π+1 < 8.
- *Contradiction.* ½M^{c_A/4} ≤ C_F(CM^{σ₀})^{B₀} = CM^{c_A/8} fails for large M.

**Theorem 2.** 𝓔(ω) is compact, and its interior contains {|E| < E_max, dist(E,𝔼(ω)) > δ}. DC_♯ ⊂ DC_*. Theorem R applies with Ω₀ = 𝔄(v₁)∩𝔄(v₂)∩DC_♯.

### Section 18

**18.1 (Theorem 3(b)).** r₀ larger than all bounded gaps makes 𝒪, 𝒪̃ connected, so J ⊃ (min Σ−r₀⁺, max Σ+r₀⁺) and Σ = E−Σ̃. The function ã(E−x)−μa(x) is real analytic on J and constant left of Σ, hence constant. Comparing the values left and right of Σ gives μς = −ς̃ and 𝒩̃(E−x) = 1−𝒩(x). The moment formulas are right: the diagonal of ĥ³ is v̂³+4v̂+v̂(·+ω)+v̂(·−ω).

**18.2.** Convexity gives L(E) ≥ L(E,y_a)−2πy_a > 0 and slope ≤ 2π; on Σ the slope is ≥ 2π.

**18.3 (Corollary 4).** I checked |T| ≥ ½λe^{2πy}+3 ≥ 25, the cone condition, ∫log|e−2λcos2π(x+iy)|dx = log λ+2πy for λe^{2πy} ≥ 2(λ_max+R₀+4), and the error bound in (18.2); its factor 2 also covers the difference between |T| and |T₀|. The slope is a multiple of 2π and differs from 2π by less than 2π. No quantity depends on ω. Radii: |e| ≤ 2λ+2+η₁+4λ_max+8 ≤ R₀, and 4λ_max+7 > 4+4λ+2η₁. That one radius can beat all gaps for every ω is no surprise: the strip is so wide that Σ and its whole convex hull are inside the region where |T| is large at height y_a. Example: ∫v̂³ = 6λ³ε is right.

**18.4 (Corollary 5).** (i) Four zeros near x₀ contradict a zero of order 2 (Hurwitz). (ii) The slope is π times the number of zeros in |Im z| < y, which is 2. (iii) |e−v| ≥ c′λ−5 for |e−E| ≤ 5, uniformly in ω. (iv) A gap with centre in the range of λv₀ has length ≤ 2√2; otherwise it has length < 4. So radius 5 is larger than all bounded gaps. The stronger form (different v₀^{(i)}, opposite third moments) follows from 18.1.

**18.5 (Proposition 6).** Correct. Continuity of L is needed at (E,v(·+iy)) for |y| < h only, where v_j → v uniformly on a strip.

**19.1.** Correct: A_{−e}(z) = −𝖣A_e(z+½)𝖣^{−1}, conj w(−z̄) = w(z)−iπ, and (16.1) holds with E = 0, ς̃ = −ς, μ = 1. So 0 really is exceptional for v(x+1/2) = −v(x).

## 5. Quoted results

Opened in the versions named in Section 3 of the text.

- (Q5) [BK] arXiv:1811.09692v2, Theorem 5.1 and Remark 5.2: rendered correctly. Used in Part I only.
- (Q6) [A] arXiv:0905.3902v1, Theorems 5 and 6, Remark 3: correct. The text needs Theorem 6 at heights y ≠ 0 and for complex e; Avila states it for general analytic SL(2,C) cocycles.
- (Q7) [GS] arXiv:math-ph/0501005v2: (3.2) has exceptional set ≤ C exp(−cδn), linear in the deviation; (3.8), (4.1) (also for x+iy: the proofs do not use that V is real), (4.4), Proposition 4.3, Corollary 4.4 (complex E). (F1) and (F2) follow as explained in the text.
- (Q8) Han–Zhang, arXiv:1803.02035v2, Theorem 1.5 and the Thouless formula on p. 2: correct.
- [GJY] arXiv:2308.09321v1, Definitions 1.1, 1.2, Examples 1.1–1.3, Corollary 4.1: correct.

## 6. Attempts to break the statements, and numerics

Numerical results are evidence only. Scripts and logs are in this folder under `checks/audit-b-general`.

**6.1 Phase formula (11.6).** The zeros of determinants on [−60,60] agree with ϑ_±(e)+const to 1e-15 for complex e. For 5948 real eigenpairs of boxes the centre n_c satisfies x+n_cω = ±(𝒩−1)/2+a(e)+kω mod 1 with |k| ≤ 8 in all cases, and k = 0 in 93.4 %. If a(e) is replaced by a constant, only 0.3 % fit, so the term a(e) is essential. For the potential in the appendix of Fan–Li–Zhou, a(E) and ℓ(E) agree with closed formulas to 1e-15.

**6.2 Flatness (Proposition 16.2).** Supremum of ν(X) over μ ∈ [−1,1], β and all signs; ω golden; E from −9 to 9 in steps of 0.1; base coupling λ = 1.7. "cos12" is cos2πx+0.1cos4πx; "gen" is a non-even potential with three harmonics.

| Pair | E | ε = 10⁻² | 10⁻³ | 10⁻⁴ |
|---|---|---|---|---|
| almost Mathieu ×2 | 0 | .997 | .997 | .997 |
| the same | worst other E | .62 | .24 | .05 |
| cos12 ×2 (∫v̂³ ≠ 0) | worst E | .40 | .19 | .09 |
| cos12, −cos12 | 0 | .998 | .998 | .998 |
| the same | worst other E | .52 | .18 | .06 |
| gen, −gen | 0 | .998 | .998 | .998 |
| the same | worst other E | .67 | .21 | .09 |
| gen ×2 | worst E | .46 | .20 | .09 |
| almost Mathieu, λ = 1.7 and 1.75 | 0 | .82 | .41 | .13 |
| almost Mathieu, λ = 1.7 and 2.2 | worst E | .68 | .29 | .08 |
| cos12, gen | worst E | .47 | .20 | .06 |
| gen, −gen(−x+0.2) | 0 | .998 | .998 | .998 |
| the same | worst of 7 other E | .67 | .20 | .06 |
| no symmetry, but ∫v̂³ = 0, ×2 | 0 | .53 | .17 | .07 |
| the same | worst E | .53 | .26 | .08 |

This is what Theorem 3(b) and S1 predict; in the exceptional cases the computed μ and signs are those of 19.1 and S1(i). The last potential is one that Theorem 3(b) does not decide and S1 does.

**6.3 Direct test of (LD).** Median over 60 values of t of min_g‖(H−E)g−δ₀‖, M = 5, 10, 15, 20, 26, U = 0. Almost Mathieu pair, E = 0, θ = (0,½), e = (1,±1): .76, .74, .74, .74, .74, so no decay (see S3). The same pair with θ = (0,.37): .07, .004, 2e-4, 2e-5, 1e-6. At E = .7: .04, .003, 2e-4, 1e-5, < 1e-6. For cos12 at E = 0: .06, .005, .001, 2e-4, 3e-5.

**6.4 The special cases named in the instructions.**

- λ₁ close to λ₂: the second moments differ, so 𝔼(ω) = ∅. The constants degenerate as λ₁ → λ₂ (see the row 1.7/1.75), as compactness allows.
- v₂ = v₁+const: only a shift of E.
- v₂ = −v₁: E = 0 is exceptional (S2, μ = 1, c = 0).
- Flat maximum v₀ = cos2πx−¼cos4πx: excluded from Corollary 5 by the multiplicity, and rightly (F6). At λ = 3, numerically, acceleration 2 does not occur, but L vanishes for about 8 % of the eigenvalues, near the top E ≈ 4.7; so ω ∉ 𝔄(v) there too.
- E at a gap edge: the proof makes no distinction. Test: the 49 sums x+x̃, where x is min Σ or the right end of one of the six longest gaps, and x̃ is max Σ or the left end of one of these gaps. These are the energies that Theorem 3(a) allows when the radius is a little shorter than these gaps. The largest ν(X) for ε = 10⁻², 10⁻³, 10⁻⁴ is .41, .21, .09 (cos12 ×2) and .47, .24, .11 (gen ×2), so there is no sign of an exceptional energy, in agreement with Theorem 3(b).
- Large partial quotient, ω = [0;1,2,1,60,1,1,…], almost Mathieu, λ = 1.7: for 4 ≤ |k| ≤ 28 the gap lengths stay between 8e-2 and 3e-3 and hardly decay along |k| mod 4; exponential decay is visible only for |k| > 30. So the constants in (15.2) depend strongly on ω, as stated. Flatness for this ω, largest ν(X) for the three ε: λ = 1.7 and 2.2: .57, .25, .12; gen ×2: .58, .23, .13; almost Mathieu ×2: .96, .93, .91 at E = 0 and .54, .24, .11 elsewhere.

## 7. Second derivations

**A. Phase formula (critical input for 17.1).** Let f_N be the Dirichlet determinant. By the argument principle with weight z between the heights 0 and y, the zeros ζ_j satisfy Σ_jζ_j′(e) = N(𝓦′−w′)/(2πi)+O(1). If the zeros in the bulk are ζ\*−jω up to small errors, as Section 13 shows, then ζ\*′ = (i/2π)(w′−𝓦′) = ϑ₊′. This reproduces (11.5) up to a constant by a count that uses neither the heights of the zeros nor the integration in the proof of Lemma 13.5.

**B. Number of centres, almost Mathieu.** f_N is a Laurent polynomial of degree N in e^{2πiz}, so it has exactly 2N zeros in a period. Three bad blocks at one height would need ≥ (11/12)·3N > 2N zeros. Two at one height y* ≠ 0 would need, by the evenness of f_N, about 4N > 2N. So there are at most two centres, and at complex energies their types are opposite. This is Lemma 13.1/13.6 in the model case.

**C. Flatness, qualitatively, with a different input.** Claim: for every p₀ > 0 there is ε₀ > 0, uniform in the parameters of 16.2, with ν(X) < p₀ for ε < ε₀. Otherwise take parameters with ε_i → 0 and ν(X_i) ≥ p₀ that converge. X = limsup X_i has ν(X) ≥ p₀, and G = 0 on X for the limit parameters. For non-critical type I energies ν is absolutely continuous (Ge–Jitomirskaya, arXiv:2407.08866v3, Theorem 1.2), so |X| > 0. G is bounded and holomorphic in 𝒢⁺ and vanishes on a boundary set of positive measure, so G ≡ 0 (F. and M. Riesz). This is (16.1), so E ∈ 𝔼(ω), a contradiction. The argument needs no reflection and no gap removal, and it confirms that (16.1) is the right exceptional relation. It gives no rate, and (LD) needs one. Even with a lower bound |X| ≥ p^C, harmonic measure from one side would give only A ≤ Cp^{−C}, which is too weak. So the two-sided barrier of 16.2, which uses the capacity of X₀ and costs only log(1/p), is essential.

## 8. Improvements (my own; optional; they should be checked by someone else)

### S1. A sharp form of Theorem 3(b)

**Statement.** Suppose that v₁ attains its maximum, or its minimum, at only one point of R/Z.

(i) If v₂(x) = c₀−v₁(τx+c) with τ ∈ {1,−1} and c₀, c ∈ R, then 𝔄(v₂) = 𝔄(v₁), and c₀ ∈ 𝔼(ω) for every ω ∈ 𝔄(v₁)∩DC_♯.

(ii) If v₂ is not of this form, there is a finite set 𝖥 ⊂ [0,1), depending only on v₁ and v₂, such that 𝔼(ω) = ∅ for every ω ∈ 𝔄(v₁)∩𝔄(v₂)∩DC_♯ outside 𝖥+Z for which there is a radius as in Theorem 3(b).

**Consequence.** Theorem 2 is a statement for a.e. ω, so the finite set 𝖥 does not matter. In Corollaries 4 and 5, Theorem 2 gives localization at all energies unless v₂ = c₀−v₁(±x+c), and in that case in {|E−c₀| > δ}. For v₁ = v₂ = v and v̂ = v−∫v the exceptional case is v̂(±x+c) = −v̂(x). These are exactly the symmetric potentials (Type I, Type II) of [BK], Section 2.2, whose theorem has the same dichotomy at large coupling for a positive-measure set of frequencies.

The assumption on v₁ holds in both corollaries. In Corollary 4, Cauchy's estimates (h₁ > 1, η₁ ≤ ¼) give |f′| ≤ ¼ and |f″| ≤ ½ on R, so v has exactly two critical points. In Corollary 5 the maximum is a zero of even order of v₀−max v₀, so there is only one in a period.

**Proof of (ii).** Let v = v̂₁ and ṽ = −v̂₂, where v̂_i = v_i−∫v_i. Conjugation with (−1)^n turns h_{v̂₂} into −h_ṽ. So 18.1 (ν₂ is the image of ν₁ under s ↦ E−s, and E = ∫v₁+∫v₂) says: *if E ∈ 𝔼(ω), then h_v and h_ṽ have the same density of states measure at ω.* For a real analytic u let

  M_j(u;ω) = ∫₀¹⟨δ₀,h_u(x)^jδ₀⟩dx = Σ_paths∫₀¹∏_iu(x+s_iω)dx.

The sum is over closed paths of j steps in {−1,0,1} starting at 0, and the s_i are the heights at which the zero steps occur. Each M_j(u;·) is real analytic and 1-periodic in ω. So D_j = M_j(v;·)−M_j(ṽ;·) is real analytic and 1-periodic, and it vanishes at every ω with 𝔼(ω) ≠ ∅ considered here. If some D_j ≢ 0, let 𝖥 be its zero set in [0,1); it is finite, and (ii) holds. It remains to show that D_j ≡ 0 for all j implies ṽ(τx+c) = v(x) for some τ, c.

*Expansion at ω = 0.* For a path with m zero steps let I(ω) = ∫∏_iu(x+s_iω)dx. Then I(0) = ∫u^m. Integration by parts, ∫u″u^{m−1} = −(m−1)∫u′²u^{m−2}, gives

  I″(0) = −[mΣs_i²−(Σs_i)²]∫u′²u^{m−2} = −½Σ_{i,k}(s_i−s_k)²·∫u′²u^{m−2}.

So M_j(u;0) = Σ_mN_{jm}∫u^m with N_{jj} = 1, and M_j″(u;0) = −Σ_{2≤m≤j−2}K_{jm}∫u′²u^{m−2} with K_{jm} ≥ 0 and K_{j,j−2} > 0. By induction on j, D_j ≡ 0 for all j gives

  ∫v^m = ∫ṽ^m and ∫v′²v^q = ∫ṽ′²ṽ^q for all m, q ≥ 0.

Hence v and ṽ have the same range, and off finitely many values s the sums over the preimages in a period agree:

  ρ(s) = Σ_{v(x)=s}1/|v′(x)|, σ(s) = Σ_{v(x)=s}|v′(x)|.

*Near the maximum.* Let v attain its maximum s₊ at one point only (otherwise replace v, ṽ by −v, −ṽ). For s < s₊ close to s₊ there are two preimages, with moduli of the derivative a, a′ and a/a′ → 1. So ρσ = (a+a′)²/(aa′) → 4. If ṽ has N(s) preimages, N(s) ≥ 2, then by Cauchy–Schwarz N(s)² ≤ ρσ → 4, so N(s) = 2. The two moduli ã, ã′ for ṽ have the same sum and the same sum of reciprocals as a, a′, so {ã,ã′} = {a,a′} for every s near s₊. All four are real analytic in s, so ã ≡ a or ã ≡ a′ on an interval. Then the corresponding inverse branches satisfy x̃(s) = τx(s)+c with a sign τ and a constant c, i.e. ṽ(τx+c) = v(x) on an interval of x, and by analyticity on R. This means v₂(x) = ∫v₁+∫v₂−v₁(τx+c′). ∎

**Proof of (i).** Let 𝖣 = diag(1,−1).

- For τ = 1, A^{(2)}\_e(z) = −𝖣A^{(1)}_{c₀−e}(z+c)𝖣^{−1}, so L₂(e,y) = L₁(c₀−e,y).
- For τ = −1 the reflection n → −n and M^⊤ = 𝖣M^{refl}𝖣 give L₂(e,y) = L₁(c₀−e,−y) = L₁(c₀−ē,y).

In both cases 𝔄(v₂) = 𝔄(v₁), Σ₂ = c₀−Σ₁, ν₂ is the reflected measure, and conj w₂(c₀−z̄) = w₁(z)−iπ for Im z > 0. Up to imaginary constants, 𝓦₂(c₀−z) is 𝓦₁(z) for τ = 1 and 𝓦₁^♯(z) for τ = −1. So ℓ̂₂(c₀−z) = ℓ̂₁(z) and a₂(c₀−z) = τa₁(z)+const. With ς̃ = −τς this gives conj ϑ^{(2)}_ς̃(c₀−z̄) = τϑ^{(1)}_ς(z)+const, which is (16.1) with E = c₀, μ = τ. ∎

I checked the numbers N_{jm}, K_{jm} against finite differences for j = 3,…,8 (`t12_paths.py`; agreement to all printed digits), and (i) with τ = −1 numerically for a potential without symmetry (`t15_reflect.py`, table in 6.2).

The assumption that an extremum is attained only once is used only to separate the branches near the top. It can probably be weakened (for small ω the density of states near the bottom of the spectrum splits into the levels of the separate wells), but I have not carried this out.

For a *given* ω one also gets further necessary conditions, for instance ∫v̂₁⁴+4∫v̂₁(x)v̂₁(x+ω)dx = ∫v̂₂⁴+4∫v̂₂(x)v̂₂(x+ω)dx.

### S2. Extension of 19.1, and necessity of the exclusion

S1(i) contains 19.1 (v₁ = v₂ = v, c₀ = 0, τ = 1, c = ½) and also the Type I case v(c−x) = −v(x), for instance v = sin2πx+0.1sin4πx, which 19.1 does not mention.

*In the case of S1(i) the energy c₀ cannot be included in Theorem 2 for every θ.* Let U = W = 0, let ω be arbitrary, θ₂ = τ(θ₁−c), and ψ(n) = (−1)^{n₁} if n₂ = τn₁, ψ(n) = 0 otherwise. On the line n₂ = τn₁ the potential is v₁(θ₁+n₁ω)+c₀−v₁(θ₁+n₁ω) = c₀. At a site next to the line the two neighbours on the line have opposite signs. So Hψ = c₀ψ, ψ is bounded and does not decay, and part (b) of the definition of localization is false at E = c₀. This also holds for U = u(n₁−n₂) if τ = 1, with energy c₀+u(0). For v₁ = v₂ the observation is due to [BK] (remarks after their two main theorems). The phases θ₁ = θ₂ = ¼ printed there fit the anti-diagonal version for the cosine; for Type II one needs θ₂ = θ₁+½.

Suggested sentence for 19.1: "So for these pairs the energy c₀ has to be excluded in a theorem for every θ. Whether it can be included for a.e. θ is not decided here."

### S3. (LD) itself is false at E = c₀

Take v(x+½) = −v(x), θ = (0,½), e = (1,1), E = 0. Then h₂ = −𝖣h₁𝖣 with (𝖣φ)(n) = (−1)^nφ(n). If ψ_j are the eigenfunctions of h₁(t), then ψ_j⊗𝖣ψ_j is an orthonormal family in ker H₀. A function g as in (LD) gives ‖Pδ₀‖ ≤ e^{−γM} for the projection P onto its span, i.e. Σ_jψ_j(0)⁴ ≤ e^{−2γM}. By Borel–Cantelli this would hold for a.e. t and all large M, so ψ_j(0) = 0 for all j. This contradicts Σ_jψ_j(0)² = 1, since h₁(t) has pure point spectrum for a.e. t (Ge–Jitomirskaya, arXiv:2407.08866v3, Theorem 1.1). This agrees with 6.3.

## 9. Literature

Searched: arXiv, Crossref, zbMATH Open, web. I found **no earlier or simultaneous result for two interacting quasi-periodic particles at fixed coupling with small interaction**. The only comparable theorem is [BK] (arXiv:1811.09692v2; GAFA 2019, DOI 10.1007/s00039-019-00478-4): large coupling, a set of frequencies of positive measure, and in the symmetric case without neighbourhoods of finitely many energies.

Related one-particle results, all of them read at the places cited:

- R. Han, W. Schlag, arXiv:2212.05988v2 (4 Jan 2023). Besides the theorems in F1: Theorem 1.3 gives β-Hölder continuity of 𝒩 for every β < 1/2 at acceleration one.
- L. Ge, S. Jitomirskaya, arXiv:2407.08866v3 (29 Nov 2026): Theorems 1.1, 1.2, 1.3, 1.5.
- L. Ge, S. Jitomirskaya, arXiv:2612.25132v1 (15 Dec 2026), simultaneous: one-particle localization on {L > 0} for every Diophantine frequency (Theorem 1.1), Theorem 1.2 (see F2), absolute continuity of 𝒩 on {L > 0} (Theorem 1.4).
- D. Fan, X. Li, Q. Zhou, arXiv:2612.44182v1 (28 Dec 2026), simultaneous: see F1.

None of these proves a statement of my part, and none contradicts one. With 1/2-Hölder continuity of 𝒩 one could take α = 1/2 and B₀ = 36 in Section 16.

## 10. What I did not check

- Part I (Sections 4–10) and Theorem 1: read, not audited. Theorem 2 depends on Theorem R.
- The proofs inside the quoted papers.
- That h₁(t) has pure point spectrum for a.e. t (used only in S3), and that ν is absolutely continuous (used only in 7.C), are quoted, not proved here.
- S1–S3 have been checked only by me.
