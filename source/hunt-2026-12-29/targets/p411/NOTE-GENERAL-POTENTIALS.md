*Version 1. The later text `NOTE-GENERAL-POTENTIALS-2.md` replaces it: it also contains dynamical localization and a larger class of interactions. Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents audited complementary parts of this text in a hostile way: `AUDIT-A-GENERAL-POTENTIALS.md` (Sections 1 to 13: valid) and `AUDIT-B-GENERAL-POTENTIALS.md` (Sections 14 to 19: valid with minor fixes, which concern credit and wording). Their corrections are made in the text. Part (c) of Theorem 3 was added; it was proved by the second auditor, and a third agent checked that proof line by line. The text is not refereed, and no human has checked it. The line numbers in the audits refer to the text without this heading (two lines less). sha256 of the audited version: e6d0ea3472984c2437537ac4bf0633d175822740f92745cf08b9dfeef4c6f9fd.*

# P411 for general analytic potentials: localization of two weakly interacting quasi-periodic particles when the acceleration is one

This file continues `RESULT.md`, called [V1] below. [V1] treats v = 2λcos2πx. Here v is a general real analytic potential. Sections 5–9 have the same numbers and the same structure as in [V1]; they are written out again, because the hypotheses are different.

**Summary.** Let H = Δ+v₁(n₁ω+θ₁)+v₂(n₂ω+θ₂)+U(n) on ℓ²(Z²). The potentials v₁, v₂ are fixed real analytic functions in the regime of positive Lyapunov exponents, and sup|U| ≤ ε₀(ω), where ε₀(ω) > 0 does not depend on U and θ. U is any function with polynomially many local patterns, for instance U = u(n₁−n₂) with u of finite support. The results are, for every θ and a.e. ω:
- *Theorem 1.* v_i = 2λ_icos2πx+εf_i(x), λ_i > 1, f_i analytic, |ε| small depending also on ω: localization in {|E| > δ} if λ₁ = λ₂, and at all energies if λ₁ ≠ λ₂.
- *Theorem 2, Theorem 3.* All analytic v₁, v₂ for which L > 0 and the acceleration of Avila is 1 on the spectrum: localization outside any neighbourhood of a finite set 𝔼(ω) of resonant energies. If all gaps are shorter than an admissible radius (this is so in Corollaries 4, 5), 𝔼(ω) contains at most the energy ∫v₁+∫v₂, and it is empty unless the central second moments of v₁, v₂ are equal and the central third moments are opposite.
- *Corollaries 4, 5.* The assumptions hold for all frequencies in DC_♯ if v_i is close to 2λ_icos2πx (λ_i > 1; close means |v_i−2λ_icos2πz| ≤ η₁ on a strip |Im z| < h₁, where h₁ > 1 and η₁ > 0 depend on λ₁, λ₂ only and not on ω), and if v_i = λ_iv₀^{(i)} with λ_i large and v₀^{(i)} such that v₀^{(i)}−E′ has at most two zeros per period for every E′. If v_i = λ_iv₀ with λ₁ ≠ λ₂ large, *all* energies are localized. For v₁ = v₂ = 2λ(cos2πx+εcos4πx) with 0 < |ε| small *all* energies are localized.

The class in Theorem 2 is open. The case of acceleration ≥ 2 is not treated (Section 19).

**Structure.** Part I (Sections 4–10) is the two-particle part. It proves Theorem R: a large deviation estimate (LD) for the operator without interaction implies localization with small interaction. Theorem 1 follows from Theorem R and from the estimate for U = 0 in [V1]. Part II (Sections 11–18) proves (LD) for the class of Theorem 2. Its steps are: the structure of L(e,y) near the spectrum (11); a lemma that bounds the number and the height of the phases at which a block of transfer matrices is small (12); the phases of bad windows are Re ϑ_±(e)+const up to exp(−M^c), where ϑ_± are explicit functions of L and 𝒩 (13); boxes of one particle (14); exponentially small gaps (15); a quantitative form of the statement that ϑ̃_±(E−x) is not an affine function of ϑ_±(x) on a set of positive measure of energies x, unless E ∈ 𝔼(ω) (16); the proof of (LD) (17).

## 1. Model and notation

‖x‖_𝕋 is the distance of x ∈ R to Z; ‖·‖ is the norm of ℓ²; |n| = max(|n₁|,|n₂|) on Z²; Q_M(x) = {y ∈ Z² : |y−x| ≤ M}; δ_x is the unit vector at x; D(z,r) is the open disc in C; for a set 𝒪 ⊂ C put 𝒪⁺ = {z ∈ 𝒪 : Im z > 0}. |A| is Lebesgue measure (outer measure if A is not known to be measurable); a null set is a set of outer measure 0. log is the natural logarithm.

**One particle.** Let v: R → R be real analytic and 1-periodic. For ω, x ∈ R let h_v(x) act on ℓ²(Z) by (h_v(x)φ)(n) = φ(n+1)+φ(n−1)+v(x+nω)φ(n).

**Two particles.** Let v₁,v₂ be real analytic and 1-periodic, and fix h₀ ∈ (0,1] such that both have bounded holomorphic extensions to |Im z| < h₀. Let 𝒜(h₀) be the set of all real functions W on R² that are 1-periodic in each variable and have a bounded holomorphic extension to {|Im z₁| < h₀, |Im z₂| < h₀}; ‖W‖_{h₀} is the supremum of the modulus of the extension. For θ = (θ₁,θ₂) ∈ R², bounded U: Z² → R and W ∈ 𝒜(h₀) let

  H_{ω,θ,U,W} = h_{v₁}(θ₁)⊗1+1⊗h_{v₂}(θ₂)+U(n)+W(θ₁+n₁ω,θ₂+n₂ω) on ℓ²(Z²).

The model of the question is v₁ = v₂ = v, W = 0. The term W costs nothing in the proof; it contains small changes of v₁ and v₂. H_{ω,θ,U,W} is 1-periodic in ω, θ₁, θ₂.

**Interactions.** U ∈ 𝒰(C_int) means: for every M ≥ 1 there are at most (2M+1)^{C_int} different functions among the restrictions of U(n+·), n ∈ Z², to Q_M(0). (J. Bourgain, I. Kachkovskiy [BK], Definition 2.1.) Every u(n₁−n₂) with u of finite support, every U of finite support and every periodic U is in 𝒰(C_int) for some C_int that depends on U.

**Frequencies.** DC(c) = {ω : ‖kω‖\_𝕋 ≥ c|k|^{−1.01} for all k ≠ 0}, DC_\* = ∪_{c>0}DC(c); DC_♯ is the set of ω such that ‖kω‖\_𝕋 ≥ c/(|k|(1+log|k|)^a) for all k ≠ 0, with some c > 0 and a > 1. DC_♯ ⊂ DC_\*, and both sets have full measure.

**Energies.** E_max = sup|v₁|+sup|v₂|+5. So ‖H_{ω,θ,U,W}‖ < E_max if sup|U|+‖W‖_{h₀} < 1.

**Localization in a Borel set 𝓘 ⊂ R** means for an operator H on ℓ²(Z²):
(a) the range of the spectral projection χ_𝓘(H) is spanned by eigenvectors of H;
(b) there is c > 0 such that every ψ ≢ 0 with Hψ = Eψ, E ∈ 𝓘, sup_n|ψ(n)|(1+|n|)^{−2} < ∞ satisfies |ψ(n)| ≤ C_ψe^{−c|n|}.

**Lyapunov exponent.** Let h_* > 0 be such that v has a bounded holomorphic extension to |Im z| < h_* (h_* ≥ h₀, and h_* may be large). For e ∈ C and |Im z| < h_* let A_e(z) = [[e−v(z),−1],[1,0]] and M_n(z,e) = A_e(z+(n−1)ω)⋯A_e(z). For ω irrational put

  L_n(e,y) = n^{−1}∫₀¹log‖M_n(x+iy,e)‖dx, L(e,y) = lim_n L_n(e,y) = inf_n L_n(e,y), L(e) = L(e,0).

Σ = Σ_ω(v) is the spectrum of h_v(x) (it does not depend on x), 𝒩 the integrated density of states, ν = d𝒩.

**Definition (acceleration one).** 𝔄(v) is the set of all irrational ω such that for every E ∈ Σ_ω(v)

  L(E) > 0 and lim_{y↓0}(L(E,y)−L(E))/(2πy) = 1.

The limit is the acceleration of Avila; it is always an integer, and if L(E) > 0 and E ∈ Σ, it is at least 1 (Section 11). So 𝔄(v) is the case of the smallest possible acceleration in the supercritical regime. For v = 2λcos2πx, λ > 1, one has 𝔄(v) = R∖Q. In the terminology of L. Ge, S. Jitomirskaya, J. You ([GJY], arXiv:2308.09321v1, Definitions 1.1, 1.2), ω ∈ 𝔄(v) means that h_v is a supercritical operator of *type I*.

## 2. Results

**Theorem 1 (small analytic perturbations of the almost Mathieu potential).** Let v_i = 2λ_icos2πx, λ₁,λ₂ > 1, h₀ ∈ (0,1], C_int ≥ 1, δ ∈ (0,1]. There is a function ε₀: DC_\* → (0,1), depending on λ₁,λ₂,h₀,C_int,δ, such that for all θ ∈ R², U ∈ 𝒰(C_int), W ∈ 𝒜(h₀) and for a.e. ω ∈ DC_\* with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω), the operator H_{ω,θ,U,W} is localized in {E : |E| > δ} if λ₁ = λ₂, and in R if λ₁ ≠ λ₂. For given U, W and a.e. such ω this holds also for a.e. θ.

With W(x₁,x₂) = ε(f₁(x₁)+f₂(x₂)) this is the case v_i = 2λ_icos2πx+εf_i, f_i analytic, |ε| small depending on λ_i, f_i, ω, δ.

**Theorem 2 (acceleration one).** Let v₁,v₂ be real analytic and 1-periodic, h₀ as in Section 1, C_int ≥ 1. For every ω ∈ 𝔄(v₁)∩𝔄(v₂)∩DC_♯ there are a finite set 𝔼(ω) ⊂ R, defined in Section 16 by the one-particle Lyapunov exponents only, and numbers ε₀(ω,δ) ∈ (0,1), δ > 0, with the following property. Let θ ∈ R², U ∈ 𝒰(C_int), W ∈ 𝒜(h₀), δ > 0. Then for a.e. ω ∈ 𝔄(v₁)∩𝔄(v₂)∩DC_♯ with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω,δ) the operator H_{ω,θ,U,W} is localized in {E : dist(E,𝔼(ω)) > δ}. For given U, W and a.e. such ω this holds also for a.e. θ.

If 𝔼(ω) = ∅, then all energies are covered. (The exceptional null set of ω depends on θ, U, W and δ.)

**Theorem 3 (the exceptional energies).** Let ω ∈ 𝔄(v₁)∩𝔄(v₂)∩DC_♯, 𝔼(ω) as in Theorem 2, and let r₀ > 0 be an admissible radius for v₁ and for v₂ (Definition in 11.2; all sufficiently small numbers are admissible).
(a) If E ∈ 𝔼(ω), then E = x+x̃, where x is a point of Σ_ω(v₁) with no spectrum of h_{v₁} in (x−r₀,x), and x̃ is a point of Σ_ω(v₂) with no spectrum of h_{v₂} in (x̃,x̃+r₀); and also E = x′+x̃′ with x′ ∈ Σ_ω(v₁) at the left end and x̃′ ∈ Σ_ω(v₂) at the right end of a spectrum-free interval of length r₀.
(b) If r₀ is larger than all bounded gaps of Σ_ω(v₁) and Σ_ω(v₂), then 𝔼(ω) ⊂ {∫v₁+∫v₂}, and 𝔼(ω) = ∅ unless ∫v̂₁² = ∫v̂₂² and ∫v̂₁³ = −∫v̂₂³, where v̂_i = v_i−∫v_i and all integrals are over [0,1]. (c) *(Added after the audits. Proof: `AUDIT-B-GENERAL-POTENTIALS.md`, Section 8, S1; for large couplings also `AUDIT-A-GENERAL-POTENTIALS.md`, Section 9, S2.)* Suppose that v₁ attains its maximum or its minimum at only one point of R/Z. If v₂(x) = c₀−v₁(±x+c) for all x, with constants c₀, c and one choice of the sign, then c₀ ∈ 𝔼(ω) for every ω ∈ 𝔄(v₁)∩DC_♯, and every theorem that contains part (b) of localization for all θ has to exclude the energy c₀, whatever its method is. Otherwise there is a finite set 𝖥 ⊂ [0,1), depending only on v₁ and v₂, such that 𝔼(ω) = ∅ for every ω ∈ 𝔄(v₁)∩𝔄(v₂)∩DC_♯ outside 𝖥+Z for which there is a radius as in (b). The assumption on v₁ holds in Corollaries 4 and 5. So there, for a.e. ω, all energies are localized for small U unless v₂ is, up to a constant, a translate or a reflected translate of −v₁.

**Corollary 4.** Let λ₁,λ₂ > 1. There are h₁ > 0 and η₁ > 0, depending only on λ₁,λ₂, such that for all v_i = 2λ_icos2πx+f_i, f_i real analytic, 1-periodic, |f_i| ≤ η₁ on |Im z| < h₁: 𝔄(v_i) = R∖Q, and for every ω ∈ DC_♯ there is an admissible radius as in Theorem 3(b). So Theorem 2 gives localization in {|E−∫v₁−∫v₂| > δ}, and at all energies if the two conditions on the moments do not both hold.

*Example.* v₁ = v₂ = 2λ(cos2πx+εcos4πx), λ > 1, 0 < |ε| ≤ ε₂(λ): ∫v̂³ = 6λ³ε ≠ 0. So here, in contrast to the almost Mathieu case, there is no exceptional energy: for a.e. ω and sup|U| ≤ ε₀(ω) all energies are localized.

**Corollary 5.** Let v₀ be real analytic and 1-periodic such that for every real number E′ the function v₀−E′ has at most two zeros in [0,1), counted with multiplicity. There is λ₀(v₀) such that 𝔄(λv₀) = R∖Q for λ ≥ λ₀(v₀). For v_i = λ_iv₀^{(i)}, λ_i ≥ λ₀(v₀^{(i)}), and every ω ∈ DC_♯ Theorem 2 and Theorem 3(b) apply. So Theorem 2 gives localization in {|E−∫v₁−∫v₂| > δ}, and at all energies if the two conditions on the moments do not both hold; for instance, if v_i = λ_iv₀ with λ₁ ≠ λ₂, or with λ₁ = λ₂ and ∫(v₀−∫v₀)³ ≠ 0.

**Proposition 6.** For fixed irrational ω and h > 0 the set of all v with ω ∈ 𝔄(v) is open in the space of real analytic 1-periodic functions with bounded holomorphic extension to |Im z| < h (sup norm). (This is contained in [GJY], Corollary 4.1, together with the continuity of L.)

As in [V1], Corollary 2, one gets: if 𝔄(v₁) = 𝔄(v₂) = R∖Q, then for every η > 0, δ > 0 there is ε_η > 0 such that for all U ∈ 𝒰(C_int), W ∈ 𝒜(h₀) with sup|U|+‖W‖_{h₀} ≤ ε_η the conclusion of Theorem 2 holds for a.e. θ and all ω ∈ [0,1] outside a set 𝖷 such that [0,1]∖𝖷 has outer measure ≥ 1−η. (The function ε₀(·,δ) does not depend on U, W; choose ε_η such that {ω ∈ [0,1] : ε₀(ω,δ) ≥ ε_η} has outer measure ≥ 1−η.)

Theorems 1 and 2 follow from a reduction theorem, which contains the two-particle part of the proof. It says that a large deviation estimate for the operator *without* interaction implies localization *with* small interaction.

**Hypothesis (LD).** Let ω ∈ DC_\*, let 𝓔 ⊂ [−E_max,E_max] be compact, γ > 0, σ₀ ∈ (0,1), M_\* ≥ 1. (LD) holds for (ω,𝓔) with the constants (γ,σ₀,M_\*) if for all integers M ≥ M_\*, all E ∈ 𝓔, θ ∈ R² and e ∈ R² with ¼ ≤ max(|e₁|,|e₂|) ≤ 4 the following is true: for all t ∈ [0,1] outside a set of measure ≤ e^{−M^{σ₀}} there is a real function g on Z² with

  supp g ⊂ Q_M(0), ‖(H_{ω,θ+te,0,0}−E)g−δ₀‖ ≤ e^{−γM}, ‖g‖ ≤ ¼e^{M^{0.95}}.

**Theorem R (reduction).** Let v₁,v₂,h₀,C_int be as above, let Ω₀ ⊂ DC_\* be any set, and for every ω ∈ Ω₀ let 𝓔(ω) ⊂ [−E_max,E_max] be a compact set such that (LD) holds for (ω,𝓔(ω)) with some constants, which may depend on ω. Then there is a function ε₀: Ω₀ → (0,1) such that for all θ ∈ R², U ∈ 𝒰(C_int), W ∈ 𝒜(h₀) and for a.e. ω ∈ Ω₀ with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω) the operator H_{ω,θ,U,W} is localized in the interior of 𝓔(ω). For given U, W and a.e. such ω this holds also for a.e. θ.

No regularity of ω ↦ 𝓔(ω) and no measurability of Ω₀ is assumed.

## 3. Results that are quoted

I read each of these in the version named here.

- **(Q5)** J. Bourgain, I. Kachkovskiy [BK], *Anderson localization for two interacting quasiperiodic particles*, arXiv:1811.09692v2 (24 Dec 2018), Theorem 5.1 and Remark 5.2. Let ‖kω‖\_𝕋 ≥ c|k|^{−1−δ₀} for 1 ≤ |k| ≤ L, and let 𝒜 ⊂ [0,1]² be closed and semialgebraic such that every segment contained in 𝒜 is shorter than min_{1≤|k|≤2L}‖kω‖_𝕋. Then #{(k₁,k₂) ∈ Z² : |k_i| ≤ L, ({k₁ω},{k₂ω}) ∈ 𝒜} ≤ (deg 𝒜)^{C′}C(1+c^{−10})L^{3/4+3δ₀} with absolute constants C, C′. The degree is (number of polynomials)·(maximal degree) in a description of 𝒜 by polynomial inequalities ([V1] uses the sum of the degrees; this changes only C′). ([V1], Appendix, comments on one step of their proof.)
- **(Q6)** A. Avila, *Global theory of one-frequency Schrödinger operators I*, arXiv:0905.3902v1 (25 May 2009), Section 1.3. Let ω be irrational. The Lyapunov exponent is a continuous function of the analytic cocycle (quoted there from Bourgain–Jitomirskaya and Jitomirskaya–Koslover–Schulteis). y ↦ L(e,y) is convex and, by Theorem 5 there, piecewise affine with slopes in 2πZ. A real number e is outside Σ if and only if the cocycle A_e is uniformly hyperbolic (UH). (For non-real e it is UH too, because (h_v(x)−e)^{−1} exists and its matrix decays exponentially, uniformly in x.) UH is an open condition, and on UH the Lyapunov exponent is a pluriharmonic function of the cocycle. Theorem 6: if L(e,y) > 0, then L(e,·) is affine near y if and only if the cocycle A_e(·+iy) is UH. For real e the function L(e,·) is even (Remark 3).
- **(Q7)** M. Goldstein, W. Schlag, *Fine properties of the integrated density of states and a quantitative separation property of the Dirichlet eigenvalues*, arXiv:math-ph/0501005v2 (27 Sep 2005), formulas (3.2), (3.8), (4.1), (4.4), Proposition 4.3, Corollary 4.4. Let ω ∈ DC_♯, and let 𝖪 ⊂ C×(−h_\*,h_\*) be compact with L(e,y) > 0 on 𝖪. There are C₀ ≥ 1, A₀ ≥ 1 such that with K_n = C₀(log(n+2))^{A₀} for all n ≥ 1 and (e,y) ∈ 𝖪:

  (F1) log‖M_n(x+iy,e)‖ ≤ nL(e,y)+K_n for all x ∈ R, and L(e,y) ≤ L_n(e,y) ≤ L(e,y)+K_n/n;
  (F2) |{x ∈ [0,1] : log‖M_n(x+iy,e)‖ < nL(e,y)−H}| ≤ C₀e^{−H/C₀} for all H ≥ K_n.

  [Their estimates are written for L_n in place of L. (4.4) says L_n = 2L_{2ℓ}−L_ℓ+O(ℓ/n) with ℓ ≍ (log n)^A; comparing n and n′ ∈ [n,n²] with the same ℓ and summing over n, n², n⁴, … one gets |L_n−L| ≤ C(log n)^A/n. Complex energies are allowed in their Corollary 4.4, and they remark after (4.1) that the proofs do not use that v is real; for y ≠ 0 we apply the estimates to the potential v(·+iy), which has a bounded holomorphic extension to a strip around R. The constants depend on v, ω, bounds for e and a lower bound for L; so they can be chosen uniformly on 𝖪.]
- **(Q8)** R. Han, S. Zhang, *Large deviation estimates and Hölder regularity of the Lyapunov exponents for quasi-periodic Schrödinger cocycles*, arXiv:1803.02035v2 (16 Jul 2020), Theorem 1.5 (for ω ∈ DC_♯ due to Goldstein–Schlag, Ann. of Math. 154 (2001), which I have not seen): if ω ∈ DC_♯, E₀ ∈ R and L(E₀) > 0, then L is Hölder continuous in a real neighbourhood of E₀. On p. 2 they recall the Thouless formula L(E) = ∫log|E−s|dν(s).

(Q5) is used in Part I, (Q6)–(Q8) in Part II.

# Part I. From one particle to two

In Part I, C, c denote positive constants that depend only on v₁, v₂, h₀, C_int, and on the numbers γ₃, σ₀ introduced in Section 5; if they depend also on ω or on 𝗊, this is said.

## 4. Proof of Theorem R: first reductions

(i) H_{ω,θ,U,W} is 1-periodic in ω. So we may treat the parts Ω₀∩[k,k+1], k ∈ Z, separately, and after a translation Ω₀ ⊂ [0,1].

(ii) If (LD) holds with the constants (γ,σ₀,M_\*), then it holds with (γ′,σ₀′,M_\*′) if γ′ ≤ γ, σ₀′ ≤ σ₀, M_\*′ ≥ M_\*. So Ω₀ = ∪_{i≥2}Ω₀^{(i)}, where Ω₀^{(i)} is the set of all ω ∈ Ω₀ for which (LD) holds for (ω,𝓔(ω)) with γ = 2/i, σ₀ = 1/i and some M_\* = M_\*(ω). Suppose that Theorem R holds for every Ω₀^{(i)} with a function ε₀^{(i)}. Put ε₀(ω) = ε₀^{(i)}(ω) for the smallest i with ω ∈ Ω₀^{(i)}. For given θ, U, W the exceptional ω lie in the union of the exceptional null sets for the Ω₀^{(i)}. So Theorem R holds for Ω₀.

**From now on Ω₀ ⊂ [0,1], and (LD) holds for all ω ∈ Ω₀ with constants (2γ₃,σ₀,M_*(ω)), where γ₃ ∈ (0,1) and σ₀ ∈ (0,1) are fixed.**

## 5. Good sites

**5.1 Definitions.** (As in [V1].) Let b = 0.95, ϖ = 1/960, γ_M = ½γ₃(1+M^{−ϖ}) ∈ (γ₃/2,γ₃]. Let H = Δ+V be a real operator on ℓ²(Z²) (Δ = sum over the four neighbours, V a bounded potential), E ∈ R, x ∈ Z². Put

  𝒥_{M,γ}(x;H,E) = min{‖(H−E)g−δ_x‖²+e^{−2γM−2M^b}‖g‖² : g real, supp g ⊂ Q_M(x)}.

For (H,E) the site x is called
- *M-good* if 𝒥_{M,γ_M}(x;H,E) ≤ e^{−2γ_MM}; *fairly M-good* if 𝒥_{M,γ_M}(x;H,E) ≤ 2e^{−2γ_MM};
- *weakly M-good* if there is a real g with supp g ⊂ Q_M(x), ‖(H−E)g−δ_x‖ ≤ 2e^{−γ_MM}, ‖g‖ ≤ 2e^{M^b}.

Only V on Q_M(x) matters. The following facts are immediate.

(5.1) M-good ⇒ fairly M-good. If x is fairly M-good for (H,E) and sup_{Q_M(x)}|V−V′|+|E−E′| ≤ ¼e^{−γ_MM−M^b}, then x is weakly M-good for (Δ+V′,E′). [The minimizer g has ‖(H−E)g−δ_x‖ ≤ √2e^{−γ_MM}, ‖g‖ ≤ √2e^{M^b}.]

(5.2) If x is weakly M-good for (H,E) and (H−E)ψ = 0 at all points of Q_M(x), then |ψ(x)| ≤ 2(2M+3)e^{−γ_MM}max_{Q_{M+1}(x)}|ψ|. [ψ(x) = ⟨δ_x−(H−E)g,ψ⟩+⟨g,(H−E)ψ⟩, the last term is 0, and δ_x−(H−E)g is supported in Q_{M+1}(x).]

(5.3) 𝒥_{M,γ}(n;H_{ω,θ,U,W},E) = 𝒥_{M,γ}(0;H_{ω,θ+nω,U(n+·),W},E), where θ+nω = (θ₁+n₁ω,θ₂+n₂ω).

(5.4) Let T be the restriction of H−E to functions supported in Q_M(x) and κ₀² = e^{−2γM−2M^b}. Then 𝒥_{M,γ}(x;H,E) = det[[1,δ_x^⊤T],[T^⊤δ_x,T^⊤T+κ₀²]]/det(T^⊤T+κ₀²) (Schur complement). Numerator and denominator are polynomials of degree ≤ 2(2M+1)² in the numbers V(y)−E, y ∈ Q_M(x); the denominator is positive.

**5.2 The hypothesis (LD) in terms of 𝒥.** Let ω ∈ Ω₀. For M ≥ max(M_*(ω),C), E ∈ 𝓔(ω), θ ∈ R², ¼ ≤ max|e_i| ≤ 4:

  |{t ∈ [0,1] : 𝒥_{M,γ₃}(0;H_{ω,θ+te,0,0},E) > ¼e^{−2γ₃M}}| ≤ e^{−M^{σ₀}}.  (5.5)

[For the function g in (LD), 𝒥_{M,γ₃} ≤ e^{−4γ₃M}+e^{−2γ₃M−2M^b}·e^{2M^b}/16 ≤ ¼e^{−2γ₃M}.]

**Lemma 5.2 (small U and W at one scale).** Let M ≥ C, sup|U|+sup|W| ≤ e^{−2γ₃M} and 𝒥_{M,γ₃}(0;H_{ω,θ,0,0},E) ≤ ¼e^{−2γ₃M}. Then 0 is M-good for (H_{ω,θ,U,W},E).
Proof. For the minimizer g: ‖(H_{ω,θ,0,0}−E)g−δ₀‖ ≤ ½e^{−γ₃M}, ‖g‖ ≤ ½e^{M^b}. So ‖(H_{ω,θ,U,W}−E)g−δ₀‖ ≤ ½e^{−γ₃M}+½e^{−2γ₃M+M^b} ≤ ¾e^{−γ₃M}, and 𝒥_{M,γ_M}(0;H_{ω,θ,U,W},E) ≤ (9/16)e^{−2γ₃M}+¼e^{−2γ_MM} ≤ e^{−2γ_MM}. ∎

## 6. Three tools

**Lemma 6.1 (Cartan type).** Let f be holomorphic in D(0,1), |f| ≤ e^Ξ there, Ξ ≥ 1, and |f(z₁)| ≥ e^{−Ξ} for some z₁ ∈ [−1/8,1/8]. Then |{s ∈ [−1/8,1/8] : |f(s)| < e^{−30KΞ}}| ≤ 2e^{−K} for all K ≥ 1.

**Proof.** Let ζ₁,…,ζ_m be the zeros in D(z₁,3/4). Jensen's formula in discs D(z₁,r), r ↑ 7/8, gives m·log(7/6) ≤ 2Ξ, so m ≤ 13Ξ. Let B(z) = ∏_jr₀(z−ζ_j)/(r₀²−(z−z₁)conj(ζ_j−z₁)), r₀ = 3/4. Then f/B has no zeros in D(z₁,r₀), |f/B| ≤ e^Ξ, |(f/B)(z₁)| ≥ e^{−Ξ}. Harnack's inequality for Ξ−log|f/B| ≥ 0 (value ≤ 2Ξ at z₁, ratio (r₀+¼)/(r₀−¼) = 2) gives log|f/B| ≥ −3Ξ on [−1/8,1/8]. There |r₀²−(s−z₁)conj(ζ_j−z₁)| ≤ r₀(r₀+¼) = r₀, so |B(s)| ≥ |P(s)|, P(s) = ∏_j(s−ζ_j). By Hölder ∫_{−1/8}^{1/8}|P|^{−1/(2m)}ds ≤ sup_ζ∫_{−1/8}^{1/8}|s−ζ|^{−1/2}ds ≤ 2, so |P| ≥ e^{−2mK} outside a set of measure ≤ 2e^{−K}. Outside this set |f| ≥ e^{−3Ξ−26KΞ}. ∎

**Lemma 6.2 (Wegner type).** Let I be an interval, 1 ≤ |I| ≤ 2, H(s) = Δ+V(·,s) a real operator on ℓ²(Z²) and 𝖤(s) real for s ∈ I, S = Q_L(y), and 0 < ρ₀ ≤ 1. Suppose that for all s₀ ∈ I, n ∈ S the function V(n,·)−𝖤(·) extends holomorphically to D(s₀,ρ₀) with modulus ≤ C_V. Let M̃ ≥ M₀ ≥ C₇log(2L+3) and 𝔪 ≥ 1 be such that
- (W1) for every s ∈ I at most 𝔪 sites of S are not weakly M₀-good for (H(s),𝖤(s));
- (W2) every interval I′ ⊂ I with |I′| ≥ e^{−4γ₃M₀} contains a point s₁ such that all sites of S are weakly M̃-good for (H(s₁),𝖤(s₁)).

Then for every K ≥ 1 there is a set of s ∈ I of measure ≤ 40e^{−K} outside which

  ‖(H(s)−𝖤(s))u‖ ≥ exp(−C₇K𝔪M̃)‖u‖ for all u supported in S.

C₇ depends only on C_V, ρ₀ and γ₃.

**Proof.** If n is weakly M-good for (H,E) and u is supported in S, then u(n) = ⟨g,(H−E)u⟩−⟨(H−E)g−δ_n,u⟩, so

  |u(n)| ≤ 2e^{M^b}‖(H−E)u‖+2e^{−γ_MM}‖u‖.  (6.1)

Let T(s) be the restriction of H(s)−𝖤(s) to functions supported in S and A(s) = T(s)^⊤T(s), so ⟨u,A(s)u⟩ = ‖(H(s)−𝖤(s))u‖² for real s and u. A(·) is holomorphic in D(s₀,ρ₀), ‖A‖ ≤ C, ‖A(s)−A(s₀)‖ ≤ C_A|s−s₀| for |s−s₀| ≤ ρ₀/2, where C_A ≥ 1/ρ₀. In this proof C may depend on C_V, ρ₀, γ₃.

Fix s₀ ∈ I, let η = e^{−γ₃M₀}, r = η²/(4C_A), let 𝖧₀ be the spectral subspace of A(s₀) for [0,η²], 𝖧₁ its orthogonal complement, d = dim 𝖧₀. For u ∈ 𝖧₀ sum the squares of (6.1) with M = M₀ over the weakly M₀-good sites: the restriction of u to these sites has norm ≤ (2L+1)(2e^{M₀^b−γ₃M₀}+2e^{−γ₃M₀/2})‖u‖ ≤ ½‖u‖. So a function in 𝖧₀ that vanishes on the other sites is 0, and d ≤ 𝔪 by (W1).

Write A(s) in blocks A_{ij}(s) with respect to 𝖧₀⊕𝖧₁. As A_{11}(s₀) ≥ η², A_{01}(s₀) = 0, we have for |s−s₀| < r: ‖A_{11}(s)^{−1}‖ ≤ 2η^{−2}, ‖A_{01}(s)‖,‖A_{10}(s)‖ ≤ η²/4. The Schur complement 𝖲(s) = A_{00}−A_{01}A_{11}^{−1}A_{10} is a holomorphic d×d matrix with ‖𝖲(s)‖ ≤ C, so f = det 𝖲 satisfies |f| ≤ C^𝔪 on D(s₀,r). The interval I∩[s₀−r/8,s₀+r/8] has length ≥ r/8 ≥ e^{−4γ₃M₀}, so it contains a point s₁ as in (W2). Summing the squares of (6.1) with M = M̃ over S we get ‖u‖ ≤ 4(2L+1)e^{M̃^b}‖(H(s₁)−𝖤(s₁))u‖ ≤ e^{M̃}‖(H(s₁)−𝖤(s₁))u‖, i.e. ‖A(s₁)^{−1}‖ ≤ e^{2M̃}. As 𝖲^{−1} is a block of A^{−1}, |f(s₁)| ≥ e^{−2M̃𝔪}.

Lemma 6.1 for z ↦ f(s₀+rz) with Ξ = C𝔪M̃ gives |f(s)| ≥ e^{−CK𝔪M̃} on [s₀−r/8,s₀+r/8] outside a set of measure ≤ 2re^{−K}. For such real s ∈ I: ‖𝖲^{−1}‖ ≤ ‖𝖲‖^{d−1}/|f| ≤ e^{CK𝔪M̃}, and by the block formula for the inverse ‖A(s)^{−1}‖ ≤ 4‖𝖲(s)^{−1}‖+4η^{−2} ≤ e^{CK𝔪M̃}. So ‖(H(s)−𝖤(s))u‖² = ⟨u,A(s)u⟩ ≥ e^{−CK𝔪M̃}‖u‖². At most 4|I|/r+1 such intervals cover I; the exceptional sets have total measure ≤ (4|I|/r+1)2re^{−K} ≤ 40e^{−K}. (If d = 0 nothing has to be excluded.) ∎

**Lemma 6.3 (decay).** Let c₃ = (20/21)^{48} (= 0.0961…), l_j = ⌈N^{c₃(21/20)^j}⌉ for 0 ≤ j ≤ 48, so l₄₈ = N. Let 0 < ε₁ < c₃/2, M₀ = ⌈N^{ε₁}⌉, H = Δ+V, |V−E| ≤ C_V, N ≥ C(C_V,ε₁,γ₃), and suppose
- (D1) at most N^{4/5} sites of Q_N(x₀) are not weakly M₀-good for (H,E);
- (D2) for every square S = Q_L(y) ⊂ Q_N(x₀) with l₀ ≤ L ≤ N: ‖(H−E)u‖ ≥ e^{−L^{0.9}}‖u‖ for all u supported in S.

Then every real f on Q_{N+1}(x₀) with (H−E)f = 0 on Q_N(x₀) satisfies |f(x₀)| ≤ e^{−γ′N}max_{Q_{N+1}(x₀)}|f|, where γ′ = γ_{M₀}(1−C(C_V,ε₁,γ₃)N^{−ϖ₁}), ϖ₁ = min(ε₁/2,ϖ), ϖ = 1/960.

**Proof.** For rates β₀ ≥ β₁ ≥ … ≥ β₄₈ ≥ γ₃/4 defined below, a point y with Q_{l_j}(y) ⊂ Q_N(x₀) is called *j-regular* if |f(y)| ≤ e^{−β_jl_j}max_{Q_{l_j+1}(y)}|f| for all real f with (H−E)f = 0 on Q_{l_j}(y). Let 𝔟_j be the largest number of non-j-regular points y, Q_{l_j}(y) ⊂ Q_N(x₀), with mutual distances > 10l_j.

*j = 0.* If all sites of Q_{l₀}(y) are weakly M₀-good, iterate (5.2) k = ⌊(l₀+1)/(M₀+1)⌋ times: |f(y)| ≤ (2(2M₀+3)e^{−γ_{M₀}M₀})^k·max_{Q_{l₀+1}(y)}|f|. So y is 0-regular with β₀ = γ_{M₀}(1−CN^{−ε₁/2}) (note M₀/l₀ ≤ 2N^{−ε₁}). Hence 𝔟₀ ≤ N^{4/5} by (D1).

*Step from j to j+1.* Let Q_{l_{j+1}}(y) ⊂ Q_N(x₀) and let z₁,…,z_p be a maximal set of points with mutual distances > 10l_j among the non-j-regular points z with Q_{l_j}(z) ⊂ Q_{l_{j+1}}(y).

*Claim: if p ≤ N^{−ϖ}l_{j+1}/l_j, then y is (j+1)-regular with β_{j+1} = β_j(1−l_j^{−1}−l_jl_{j+1}^{−1}−37N^{−ϖ}).*

(o) Start with the squares Q_{10l_j}(z_i). As long as two squares of the collection have distance ≤ 10l_j, replace them by one square that contains both; its radius can be taken ≤ the sum of the two radii +5l_j+1. We end with squares S_i = Q_{r_i}(ζ_i), at most p in number, with mutual distances > 10l_j, r_i ≥ 10l_j, Σr_i ≤ 16pl_j. By maximality they contain all non-j-regular z with Q_{l_j}(z) ⊂ Q_{l_{j+1}}(y). Put S_i⁺ = Q_{r_i+4l_j}(ζ_i). Let f be a solution on Q_{l_{j+1}}(y) and m(r) = max_{Q_r(y)}|f|.

(i) *If S_i⁺ ⊂ Q_{l_{j+1}}(y), then max_{S_i}|f| ≤ ½max_{S_i⁺}|f|.* Let L = r_i+2l_j and u = f·1_{Q_L(ζ_i)}. Then (H−E)u is supported on the ≤ CL points n with |n−ζ_i| ∈ {L,L+1}, and there it is at most 2max|f(n′)| over the n′ with |n′−ζ_i| ∈ {L,L+1}. By (D2) max_{S_i}|f| ≤ ‖u‖ ≤ CL^{1/2}e^{L^{0.9}}max_{n′}|f(n′)|. These n′ are in no S_{i′}, and Q_{l_j+1}(n′) ⊂ S_i⁺; so they are j-regular and |f(n′)| ≤ e^{−β_jl_j}max_{S_i⁺}|f|. Since L ≤ l_{j+1} ≤ 2l_j^{21/20}, L^{0.9} ≤ 2l_j^{0.945}, and CL^{1/2}e^{L^{0.9}−β_jl_j} ≤ ½ for N large.

(ii) Call r ∈ {0,…,l_{j+1}−l_j} *good* if for every i either S_i∩Q_r(y) = ∅ or S_i⁺ ⊂ Q_r(y). *For good r, m(r) ≤ e^{−β_jl_j}m(r+l_j+1).* Let m(r) > 0 be attained at z ∈ Q_r(y). If z ∈ S_i, then S_i⁺ ⊂ Q_r(y) and (i) gives m(r) ≤ ½m(r), which is impossible. So z is in no S_i, hence j-regular.

(iii) If r is not good because of S_i, then |ζ_i−y|−r_i ≤ r < |ζ_i−y|+r_i+4l_j. So at most Σ(2r_i+4l_j) ≤ 36pl_j ≤ 37pl_j values r are not good.

(iv) Let r₁ be the smallest good r, r_{i+1} the smallest good r ≥ r_i+l_j+1, up to the last such value r_k ≤ l_{j+1}−l_j. The intervals [r_i,r_i+l_j] and the values that are not good cover {0,…,l_{j+1}−l_j}; so k(l_j+1) ≥ l_{j+1}−l_j−37pl_j. By (ii) |f(y)| = m(0) ≤ e^{−kβ_jl_j}m(l_{j+1}+1), and kl_j ≥ l_{j+1}(1−l_j^{−1}−l_jl_{j+1}^{−1}−37N^{−ϖ}). This proves the claim.

*End.* Let y₁,…,y_P be non-(j+1)-regular points with mutual distances > 10l_{j+1}. By the claim each Q_{l_{j+1}}(y_i) contains more than N^{−ϖ}l_{j+1}/l_j non-j-regular points with mutual distances > 10l_j, and points in different squares have distance > 8l_{j+1} ≥ 10l_j. So 𝔟_{j+1} ≤ 𝔟_jN^ϖl_j/l_{j+1}, and

  𝔟₄₈ ≤ N^{4/5+48ϖ}l₀/N ≤ 2N^{0.8+0.05+0.0962−1} < 1.

So x₀ is 48-regular. Since l_j/l_{j+1} ≤ 2N^{−c₃/20} ≤ 2N^{−ϖ} and l_j^{−1} ≤ N^{−c₃}, β₄₈ ≥ β₀(1−CN^{−ϖ}) ≥ γ_{M₀}(1−CN^{−ϖ₁}). ∎

**Lemma 6.4 (from decay to goodness).** Under the assumptions of Lemma 6.3 (with N ≥ C(C_V,ε₁,γ₃)) the site x₀ is N-good for (H,E).

**Proof.** Let g minimize ‖(H−E)g−δ_{x₀}‖ over real g with support in Q_N(x₀), and f = δ_{x₀}−(H−E)g. Then f is supported in Q_{N+1}(x₀) and orthogonal to (H−E)g′ for all g′ supported in Q_N(x₀); so (H−E)f = 0 on Q_N(x₀), and ‖f‖² = ⟨f,δ_{x₀}⟩ = f(x₀). By Lemma 6.3 ‖f‖² ≤ e^{−γ′N}‖f‖, so ‖f‖ ≤ e^{−γ′N}. By (D2) with S = Q_N(x₀), ‖g‖ ≤ e^{N^{0.9}}‖(H−E)g‖ ≤ 2e^{N^{0.9}}. Hence 𝒥_{N,γ_N}(x₀;H,E) ≤ e^{−2γ′N}+4e^{−2γ_NN−2N^b+2N^{0.9}} ≤ e^{−2γ_NN}, because γ_{M₀}−γ_N = ½γ₃(M₀^{−ϖ}−N^{−ϖ}) ≥ cN^{−ε₁ϖ} and ε₁ϖ < ϖ₁, so (γ′−γ_N)N ≥ cN^{1/2} for N large. ∎

## 7. Induction on scales with interaction

Let ω ∈ Ω₀, U ∈ 𝒰(C_int), W ∈ 𝒜(h₀), sup|U|+‖W‖_{h₀} ≤ 1, σ = min(c₃/30,σ₀). For M ≥ 1 consider the two statements

**(7.1)\_M** For all E ∈ 𝓔(ω), θ ∈ R², n ∈ Z² and e ∈ R² with ¼ ≤ max(|e₁|,|e₂|) ≤ 4:
  |{t ∈ [0,1] : n is not M-good for (H_{ω,θ+te,U,W},E)}| ≤ e^{−M^σ}.

**(7.2)\_M** For all E ∈ 𝓔(ω), θ ∈ R², x ∈ Z² and all integers L with M^{1/ε_a} ≤ L ≤ exp(M^σ/4):
  #{n ∈ Q_L(x) : n is not fairly M-good for (H_{ω,θ,U,W},E)} ≤ L^{4/5}.

**Lemma 7.1 (count at every phase).** There is ε_a ∈ (0,1/4], depending only on C_int, such that for M ≥ C(ω): (7.1)_M ⇒ (7.2)_M.

**Proof.** For P: Q_M(0) → [−1,1] let J_P(θ) = 𝒥_{M,γ_M}(0;H_{ω,θ,P,W},E). By (5.3) the site n is not fairly M-good for (H_{ω,θ,U,W},E) iff J_P(θ+nω) > 2e^{−2γ_MM} for P = U(n+·)|_{Q_M(0)}. At most (2M+1)^{C_int} functions P occur; fix one.

*Polynomials.* The potential at the site n ∈ Q_M(0) is v₁(θ₁+n₁ω)+v₂(θ₂+n₂ω)+W(θ₁+n₁ω,θ₂+n₂ω)+P(n). Replace v₁, v₂, W by their Fourier partial sums with frequencies |k_i| ≤ M². The Fourier coefficients of a function in 𝒜(h₀) are O(e^{−πh₀(|k₁|+|k₂|)}), so the error is ≤ Ce^{−cM²}. In e^{2πik(θ_i+n_iω)} = e^{2πikn_iω}e^{2πikθ_i}, |k| ≤ M², replace e^{2πikθ_i} by its Taylor polynomial at 0 of degree d = 50M²; for θ_i ∈ [0,1] the error is ≤ (2πM²)^{d+1}/(d+1)! ≤ (2πeM²/(d+1))^{d+1} ≤ 2^{−d}. As the sums of the moduli of the Fourier coefficients are ≤ C, the potential is changed by ≤ Ce^{−cM²} on [0,1]², and it becomes a polynomial in θ of degree ≤ 100M². (Its real part has the same properties; so we may take it real.) Let J_P^{pol} be the corresponding function. Since 𝒥 ≤ 1 (take g = 0), the minimizers satisfy ‖g‖ ≤ e^{γ_MM+M^b}; therefore |J_P^{pol}−J_P| ≤ e^{−cM²/2} ≤ ¼e^{−2γ_MM} on [0,1]² for M large. By (5.4) the closed set 𝒜_P = {θ ∈ [0,1]² : J_P^{pol}(θ) ≥ (3/2)e^{−2γ_MM}} is described by one polynomial inequality of degree ≤ CM⁴ and θ ∈ [0,1]², and

  {θ ∈ [0,1]² : J_P > 2e^{−2γ_MM}} ⊂ 𝒜_P ⊂ {J_P > e^{−2γ_MM}}.

*Segments.* Let 𝒜_P contain a segment of length ℓ > 0. It can be written {θ+te : 0 ≤ t ≤ t₀} with max|e_i| = 1, ℓ/√2 ≤ t₀ ≤ 1. By (7.1)\_M (for a site n with pattern P and the phase θ−nω) t₀ ≤ e^{−M^σ}. So ℓ ≤ √2e^{−M^σ} < c(ω)(2L)^{−1.01} ≤ min_{1≤|k|≤2L}‖kω‖_𝕋, as L ≤ exp(M^σ/4).

*Count.* For n = x+k, |k| ≤ L, we have {θ_i+n_iω} = {k_iω}+{θ_i+x_iω}−j_i with j_i ∈ {0,1}. Apply (Q5) with δ₀ = 0.01 to the four sets (𝒜_P−({θ₁+x₁ω},{θ₂+x₂ω})+j)∩[0,1]², j ∈ {0,1}². The number of n ∈ Q_L(x) with pattern P and ({θ₁+n₁ω},{θ₂+n₂ω}) ∈ 𝒜_P is ≤ C(ω)M^{C′′}L^{0.78}, where C′′ is absolute. Summing over P we get ≤ C(ω)(2M+1)^{C_int}M^{C′′}L^{0.78} ≤ L^{4/5} if L ≥ M^{1/ε_a} with ε_a small enough (depending only on C_int) and M ≥ C(ω). ∎

Now put ε₁ = min(c₃ε_a/2, σ²/12). It depends only on C_int and σ₀.

**Proposition 7.2.** For every ω ∈ Ω₀ there is an integer M₂(ω), independent of U and W, such that: if sup|U|+‖W‖_{h₀} ≤ exp(−2γ₃(M₂(ω)^{1/ε₁}+1)), then (7.1)_M and (7.2)_M hold for all M ≥ M₂(ω).

**Proof.** By Lemma 7.1 it is enough to prove (7.1)\_M. Let M₂ = M₂(ω) ≥ M_\*(ω) be so large that all conditions "M large", "N large" below, which may depend on ω, hold for M, N ≥ M₂.

*Small scales M₂ ≤ M ≤ M₂^{1/ε₁}+1.* By (5.3) the site n at the phase θ+te corresponds to the site 0 at the phase (θ+nω)+te with the interaction U(n+·). By (5.5), 𝒥_{M,γ₃}(0;H_{ω,θ+nω+te,0,0},E) ≤ ¼e^{−2γ₃M} for t ∈ [0,1] outside a set of measure ≤ e^{−M^{σ₀}} ≤ e^{−M^σ}. As sup|U|+sup|W| ≤ e^{−2γ₃M}, Lemma 5.2 shows that n is M-good for these t.

*Induction.* Let N > M₂^{1/ε₁} be an integer and let (7.1)_M hold for M₂ ≤ M < N. Put

  M₀ = ⌈N^{ε₁}⌉ ≥ M₂, M̃ = ⌈M₀^{2/σ}⌉, l₀ = ⌈N^{c₃}⌉.

By the choice of ε₁, for N large: M₀^{1/ε_a} ≤ l₀, M₀ ≤ M̃ ≤ N^{c₃/25}, N ≤ exp(M₀^σ/4).  (7.3)

[ε₁/ε_a ≤ c₃/2; 2ε₁/σ ≤ σ/6 ≤ c₃/180.] Fix E, θ, e and a site x₀ (the n of (7.1)\_N). Let H(s) = H_{ω,θ+se,U,W}, 𝖤(s) = E, s ∈ I = [0,1], and ρ₀ = h₀/8. Let S = Q_L(y) ⊂ Q_N(x₀), l₀ ≤ L ≤ N. We check the assumptions of Lemma 6.2. For s ∈ D(s₀,ρ₀) we have |Im(se_i)| ≤ 4ρ₀ < h₀, so the potential is holomorphic in s and bounded by C on D(s₀,ρ₀). (W1) holds with 𝔪 = L^{4/5} by (7.2)\_{M₀} and (5.1) with V′ = V. (W2): by (7.1)_{M̃} the set of s ∈ I for which some site n ∈ Q_N(x₀) is not M̃-good for (H(s),E) has measure ≤ (2N+1)²e^{−M̃^σ} ≤ (2N+1)²e^{−M₀²} < e^{−4γ₃M₀}. So Lemma 6.2 with K = L^{1/25} gives: outside a set of measure ≤ 40e^{−L^{1/25}}

  ‖(H(s)−E)u‖ ≥ exp(−C₇L^{1/25}L^{4/5}M̃)‖u‖ ≥ e^{−L^{0.9}}‖u‖ for all u supported in S,

because M̃ ≤ N^{c₃/25} ≤ L^{1/25} and 0.04+0.8+0.04 < 0.9. There are ≤ 9N³ squares S. So outside a set of s of measure ≤ 360N³e^{−N^{c₃/25}} ≤ e^{−N^σ} condition (D2) of Lemma 6.3 holds. Condition (D1) holds for every s by (7.2)_{M₀} with L = N and (5.1). By Lemma 6.4 the site x₀ is N-good for (H(s),E) for these s. This is (7.1)_N. ∎

**Definition of 𝗆(ω) and ε₀(ω).** For ω ∈ Ω₀ let 𝗆(ω) be the smallest integer 𝗊 ≥ 1 with the property: ω ∈ DC(1/𝗊), and for all U ∈ 𝒰(C_int), W ∈ 𝒜(h₀) with sup|U|+‖W‖_{h₀} ≤ e^{−𝗊} and all M ≥ 𝗊 the statements (7.1)_M and (7.2)_M hold. By Proposition 7.2, 𝗆(ω) < ∞. If 𝗊 has the property, so has every larger integer. Put ε₀(ω) = e^{−𝗆(ω)}.

## 8. Elimination of the energy

Fix an integer 𝗊 ≥ 1 and U ∈ 𝒰(C_int), W ∈ 𝒜(h₀) with sup|U|+‖W‖_{h₀} ≤ e^{−𝗊}. Let Ω_𝗊 = {ω ∈ Ω₀ : 𝗆(ω) ≤ 𝗊} ⊂ [0,1]. In this section and the next one "N large" and the constants C, c may depend on 𝗊, but not on ω ∈ Ω_𝗊 and not on θ ∈ [0,1]². For an integer N put

  𝖶 = N^{100}, C₄ = σ/(4ε₁), M = ⌈(log 𝖶)^{C₄}⌉, M₀ = ⌈M^{ε₁}⌉, M̃ = ⌈M₀^{2/σ}⌉.

By the choice of ε₁, σC₄ ≥ 3, so M^σ ≥ (log 𝖶)³. Further M̃ ≤ C(log 𝖶)^{1/2} ≤ M; hence for N large

  𝖶^{−1/2} ≤ ¼exp(−γ_{M′}M′−M′^b) for M′ ∈ {M₀,M̃}.  (8.1)

**Truncated boxes.** Let ṽ_i, W̃ be the Fourier partial sums of v_i, W with frequencies |k_i| ≤ N². They are real, and |v_i−ṽ_i|+|W−W̃| ≤ Ce^{−cN²} on R, R². For N′ ∈ [N/2,N] let H̃^{(N′)}\_{ω,θ} be the restriction (Dirichlet) of the operator with ṽ_i, W̃ in place of v_i, W, and with the given U, to ℓ²(Q_{N′}(0)). Let E_j^{N′}(ω,θ), 1 ≤ j ≤ (2N′+1)², be its eigenvalues in nondecreasing order, with multiplicity. They are continuous functions of (ω,θ), and |E_j^{N′}| ≤ C.

**Sets.** For N′ ∈ [N/2,N], 1 ≤ j ≤ (2N′+1)², x ∈ Z² with 𝖶/4 ≤ |x| ≤ 4𝖶, and I_l = [l/𝖶,(l+1)/𝖶), 0 ≤ l < 𝖶, let

  𝐁[N′,j,x] = {(ω,θ) ∈ [0,1)×[0,1]² : x is not M-good for (H_{ω,θ,U,W},E_j^{N′}(ω,θ))},
  𝐁^♭[N′,j,x] = {(ω,θ) ∈ 𝐁[N′,j,x] : |{ω′ ∈ I_l : (ω′,θ) ∈ 𝐁[N′,j,x]}| ≤ 𝖶^{−1}e^{−(log 𝖶)³} for the interval I_l ∋ ω},
  𝒵_N = {(ω₀,θ) ∈ [0,1)×[0,1]² : for some N′ ∈ [N/2,N] the number of different eigenvalues of H̃^{(N′)}_{ω,θ} is not constant for ω ∈ C, |ω−ω₀| ≤ 8/𝖶},

and F_N = 𝒵_N∪∪_{N′,j,x}𝐁^♭[N′,j,x]. For a set F ⊂ [0,1)×[0,1]² let F(θ) = {ω : (ω,θ) ∈ F}. The sets F_N depend on U and W, but not on 𝗊; 𝗊 enters only in part (ii) of Proposition 8.1, through Ω_𝗊 and the lower bound for N. So the sets F^{(𝗊)} in 9.3 are all the same set.

**Proposition 8.1.** Let N be large.
(i) F_N is a Borel set, and |F_N(θ)| ≤ N^{−2} for every θ ∈ [0,1]².
(ii) Let ω₀ ∈ Ω_𝗊, (ω₀,θ) ∉ F_N, and E_j^{N′}(ω₀,θ) ∈ 𝓔(ω₀) for some N′ ∈ [N/2,N] and some j. Then every x with 𝖶/4 ≤ |x| ≤ 4𝖶 is M-good for (H_{ω₀,θ,U,W},E_j^{N′}(ω₀,θ)).

**Proof of (i).** The sets 𝐁[N′,j,x] are relatively open, because 𝒥 is a continuous function by (5.4). So 𝐁^♭[N′,j,x] is Borel, and all its sections have measure ≤ 𝖶·𝖶^{−1}e^{−(log 𝖶)³}. There are ≤ CN·N²·𝖶² triples (N′,j,x), so the union of the 𝐁^♭[N′,j,x] has sections of measure ≤ e^{−(log 𝖶)²}.

*𝒵_N has small sections.* Fix θ and N′. The entries of H̃^{(N′)}\_{ω,θ} are Laurent polynomials in z = e^{2πiω} with exponents in [−2N³,2N³]. So the polynomial det(E−H̃^{(N′)}_{ω,θ}) in E has coefficients in C[z,z^{−1}]. Let P be the product of its different monic irreducible factors in C[z,z^{−1}][E], d₀ ≤ (2N+1)² its degree in E, and disc(z) the discriminant of P with respect to E; it is a Laurent polynomial in z and ≢ 0, because different monic irreducible factors are coprime and separable over C(z). The number of different eigenvalues is d₀ if disc(z) ≠ 0 and < d₀ if disc(z) = 0. All eigenvalues have modulus ≤ C_N|z|^{2N³} for |z| ≥ 1 and ≤ C_N|z|^{−2N³} for |z| ≤ 1. So |disc(z)| ≤ C_N max(|z|,|z|^{−1})^{2N³(2N+1)⁴}, and disc has at most 4N³(2N+1)⁴ ≤ CN⁷ zeros in C∖{0}. If ω₀ ∈ 𝒵_N(θ) because of N′, then D(ω₀,9/𝖶) contains a point ω with disc(e^{2πiω}) = 0. So 𝒵_N(θ) lies in a union of ≤ CN⁸ intervals of length ≤ 18/𝖶, and |𝒵_N(θ)| ≤ CN^{−92}.

*𝒵_N is Borel.* The number n(ω,θ) of different eigenvalues is a lower semicontinuous function of (ω,θ), ω ∈ C. The number is not constant on the disc |ω−ω₀| ≤ 8/𝖶 iff for some k there are ω, ω′ in the disc with n(ω,θ) ≥ k+1 and n(ω′,θ) ≤ k. The sets of (ω₀,θ) for which such ω, resp. ω′, exists are projections of σ-compact sets, hence σ-compact. ∎

**Proof of (ii).** By the definition of 𝒵_N the eigenvalues of H̃^{(N′)}_{ω,θ} for ω ∈ D(ω₀,8/𝖶) are d₀ holomorphic functions of ω with pairwise different values at each ω and constant multiplicities. They are bounded by C (|Im n_iω| ≤ 8N/𝖶), and real for real ω; so for real ω their order does not change, and E_j^{N′}(ω,θ) = 𝖤̂(ω) for real ω ∈ D(ω₀,8/𝖶)∩[0,1), where 𝖤̂ is one of them. By Weyl's inequality |𝖤̂(ω)−𝖤̂(ω′)| ≤ CN|ω−ω′| for real ω,ω′. We claim: for N large

  |{s ∈ [−1,1] : x is not M-good for (H_{ω₀+s/𝖶,θ,U,W},𝖤̂(ω₀+s/𝖶))}| ≤ e^{−M^σ} ≤ e^{−(log 𝖶)³}.  (8.2)

*(8.2) implies (ii).* Every ω ∈ I_l, where I_l ∋ ω₀, is ω₀+s/𝖶 with |s| ≤ 1. So |{ω′ ∈ I_l : (ω′,θ) ∈ 𝐁[N′,j,x]}| ≤ 𝖶^{−1}e^{−(log 𝖶)³}. As (ω₀,θ) ∉ 𝐁^♭[N′,j,x], it follows that (ω₀,θ) ∉ 𝐁[N′,j,x], which is (ii).

*Proof of (8.2).* Put H(s) = H_{ω₀+s/𝖶,θ,U,W}, 𝖤(s) = 𝖤̂(ω₀+s/𝖶), and e = x/𝖶, so ¼ ≤ max|e_i| ≤ 4. For n ∈ Q_{2M}(x) the phases are

  θ_i+n_i(ω₀+s/𝖶) = (θ_i+se_i)+n_iω₀+(n_i−x_i)s/𝖶.

So on Q_{2M}(x) the potential of H(s) differs from that of the frozen operator H^{fr}(s) = H_{ω₀,θ+se,U,W} by at most CM/𝖶, and |𝖤(s)−𝖤(0)| ≤ CN/𝖶. The sum is ≤ 𝖶^{−1/2}. By (5.1) and (8.1), and since M̃ ≤ M: *if n ∈ Q_M(x) is fairly M′-good for (H^{fr}(s),𝖤(0)), M′ ∈ {M₀,M̃}, then n is weakly M′-good for (H(s),𝖤(s)).*

Since ω₀ ∈ Ω_𝗊 and 𝖤(0) = E_j^{N′}(ω₀,θ) ∈ 𝓔(ω₀), the statements (7.1)\_{M₀}, (7.2)\_{M₀}, (7.1)_{M̃} hold for ω₀ and the energy 𝖤(0) if N is large (M₀ ≥ 𝗊). They concern exactly the operators H^{fr}(s), at every phase and on lines with direction e. We repeat the induction step of Proposition 7.2 with M in place of N, x in place of x₀, I = [−1,1], and with (H(s),𝖤(s)). The relations (7.3) hold with M in place of N. Let l₀ = ⌈M^{c₃}⌉, S = Q_L(y) ⊂ Q_M(x), l₀ ≤ L ≤ M.
- Holomorphy: for s ∈ D(s₀,ρ₀), s₀ ∈ I, n ∈ Q_{2M}(x) we have |Im(n_is/𝖶)| ≤ 5ρ₀ < h₀ and |s| ≤ 2 < 8, so V(n,·) and 𝖤(·) are holomorphic and bounded by C.
- (W1) with 𝔪 = L^{4/5}, and (D1): by (7.2)_{M₀} for H^{fr}(s) and the statement in italics.
- (W2): by (7.1)_{M̃} on the lines θ+te and θ−e+te, 0 ≤ t ≤ 1, the set of s ∈ I for which some n ∈ Q_M(x) is not M̃-good for (H^{fr}(s),𝖤(0)) has measure ≤ 2(2M+1)²e^{−M̃^σ} < e^{−4γ₃M₀}.

So, as in the proof of Proposition 7.2, (D2) holds for (H(s),𝖤(s)) on Q_M(x) for s outside a set of measure ≤ CM³e^{−M^{c₃/25}} ≤ e^{−M^σ}, and then x is M-good for (H(s),𝖤(s)) by Lemma 6.4. This is (8.2). ∎

Let F = limsup_NF_N, the set of all (ω,θ) that belong to infinitely many F_N. F is a Borel set. By (i) and Borel–Cantelli |F(θ)| = 0 for **every** θ ∈ [0,1]². By Fubini, for a.e. ω we have (ω,θ) ∉ F for a.e. θ.

## 9. Localization

**9.1 Decay.** *Let ω ∈ Ω_𝗊, θ ∈ [0,1]², (ω,θ) ∉ F, H = H_{ω,θ,U,W}, let E be in the interior of 𝓔(ω), ψ ≢ 0, Hψ = Eψ, |ψ(n)| ≤ C_ψ(1+|n|)². Then |ψ(x)| ≤ C′_ψe^{−γ₃|x|/20}.*

Proof. Let N be large (depending also on ψ, ω, θ, E), M₄ = ⌈N^{ε₁}⌉. By (7.2)_{M₄} with L = N, at most N^{4/5} sites of Q_N(0) are not fairly M₄-good for (H,E). There are more than N^{1−ε₁}/50 > N^{4/5} disjoint annuli {n : ||n|−N′| ≤ 5M₄} with N/2+5M₄ ≤ N′ ≤ N−5M₄; so one of them consists of fairly M₄-good sites. For |n| ∈ {N′,N′+1} we can apply (5.2) four times without leaving this annulus:

  |ψ(n)| ≤ (2(2M₄+3)e^{−γ_{M₄}M₄})⁴C_ψ(2+2N)² ≤ e^{−1.5γ₃M₄}.

Let u = ψ·1_{Q_{N′}(0)}, and let H^{(N′)} be the Dirichlet restriction of H to Q_{N′}(0). Then ‖(H^{(N′)}−E)u‖ ≤ CN^{1/2}e^{−1.5γ₃M₄} and ‖u‖ ≥ c_ψ > 0. So H^{(N′)} has an eigenvalue at distance ≤ ½e^{−γ₃M₄} from E. As ‖H^{(N′)}−H̃^{(N′)}_{ω,θ}‖ ≤ Ce^{−cN²}, there is j with |E_j^{N′}(ω,θ)−E| ≤ e^{−γ₃M₄}. E is an interior point of 𝓔(ω), so E_j^{N′}(ω,θ) ∈ 𝓔(ω) for N large. As (ω,θ) ∉ F_N, by Proposition 8.1 (ii) all x with 𝖶/4 ≤ |x| ≤ 4𝖶 are M-good for (H,E_j^{N′}(ω,θ)). Since M ≤ C(log N)^{C₄}, we have e^{−γ₃M₄} ≤ ¼e^{−γ_MM−M^b}, and by (5.1) these x are weakly M-good for (H,E). For 𝖶/2 ≤ |x| ≤ 2𝖶 apply (5.2) k = ⌊𝖶/(4(M+1))⌋ times:

  |ψ(x)| ≤ (2(2M+3)e^{−γ_MM})^kC_ψ(1+4𝖶)² ≤ e^{−γ₃𝖶/10} ≤ e^{−γ₃|x|/20}.

As 𝖶 = N^{100} and N runs through all large integers, the annuli 𝖶/2 ≤ |x| ≤ 2𝖶 cover all large |x|. ∎

**9.2 Generalized eigenfunctions (Berezanskii, Schnol).** Let H be a bounded self-adjoint operator on ℓ²(Z²) with real finite-range matrix, a_n = (1+|n|)^{−3/2}, so Σa_n² < ∞. For Borel sets B put 𝖬_{nm}(B) = a_na_m⟨δ_n,χ_B(H)δ_m⟩ and ν_H(B) = Σ_n𝖬_{nn}(B). Then ν_H is a finite measure, ν_H(B) = 0 iff χ_B(H) = 0, and |𝖬_{nm}(B)| ≤ ν_H(B). So d𝖬_{nm} = ρ_{nm}dν_H with |ρ_{nm}| ≤ 1, Σ_nρ_{nn} = 1 ν_H-a.e. From Hχ_B(H) = ∫_BE dχ_E(H) we get, for ν_H-a.e. E and all m, that ψ(n) = ρ_{nm}(E)/a_n satisfies Hψ = Eψ; |ψ(n)| ≤ (1+|n|)^{3/2}, and ψ ≢ 0 for some m. So for ν_H-a.e. E there is a solution ψ ≢ 0 of Hψ = Eψ with |ψ(n)| ≤ (1+|n|)².

**9.3 End of the proof of Theorem R.** Let U, W be given, and let F^{(𝗊)} be the set F of Section 8, for every 𝗊 with sup|U|+‖W‖\_{h₀} ≤ e^{−𝗊}. Let ω ∈ Ω₀ with sup|U|+‖W‖_{h₀} ≤ ε₀(ω) = e^{−𝗆(ω)}, and 𝗊 = 𝗆(ω). Then ω ∈ Ω_𝗊. If (ω,θ) ∉ F^{(𝗊)}, then 9.1 gives (b) for 𝓘 = int 𝓔(ω). By 9.2, for ν_H-a.e. E ∈ 𝓘 there is a ψ as in 9.1; it is in ℓ², so E is an eigenvalue. As H has at most countably many eigenvalues, ν_H restricted to 𝓘 is carried by a countable set of eigenvalues, i.e. χ_𝓘(H) is the sum of the corresponding eigenprojections. This is (a).

For fixed θ the set ∪_𝗊F^{(𝗊)}(θ) is a null set (we may take θ ∈ [0,1]²). This is the first statement of Theorem R. By Fubini, for a.e. ω and all 𝗊 we have (ω,θ) ∉ F^{(𝗊)} for a.e. θ. This is the second statement. ∎

## 10. Proof of Theorem 1

Let Ω₀ = DC_* and v_i = 2λ_icos2πx, so E_max = 2λ₁+2λ₂+5 as in [V1]. Let 𝓔(ω) = {E : δ/2 ≤ |E| ≤ E_max} if λ₁ = λ₂ and 𝓔(ω) = [−E_max,E_max] if λ₁ ≠ λ₂. The proof of Proposition 5.1 of [V1] shows (LD) for (ω,𝓔(ω)). Indeed, let b = 0.95, σ₀ = b/72, and let γ₃^{[V1]} = (log min(λ₁,λ₂))/200 be the number γ₃ of [V1]. In that proof replace T_bad by the set of all t ∈ [0,1] for which there is no g as in (LD) with γ = 5γ₃^{[V1]}. The proof starts with the assumption |T_bad| > e^{−M^{σ₀}}. It constructs, for each t in a certain set T′ ⊂ T_bad for which its *Claim* is false, a real g with supp g ⊂ Q_M(0), ‖g‖ ≤ e^{M^b/2} ≤ ¼e^{M^b} and ‖(H_{ω,θ+te,0,0}−E)g−δ₀‖ ≤ e^{−5γ₃^{[V1]}M}; this contradicts t ∈ T_bad. So the Claim holds, and the rest of the proof does not use the definition of T_bad. (T_bad is relatively open in [0,1], because the set of t with an admissible g is closed by compactness; so it is measurable. The proof in [V1] uses the results (Q1)–(Q4) quoted there; so Theorem 1 depends on these results too.)

Theorem R gives a function ε₀: DC_* → (0,1) and localization in the interior of 𝓔(ω), which contains {E : |E| > δ/2, |E| < E_max}, resp. (−E_max,E_max). For |E| ≥ E_max there is no spectrum and no ψ as in (b), because ‖H‖ < E_max and a polynomially bounded solution ψ ≢ 0 of Hψ = Eψ implies E ∈ spec(H). ∎

# Part II. One-particle analysis when the acceleration is one

In Part II the letters C, c denote positive constants that depend on the potentials v, v₁, v₂, on h_*, on ω, and on the radii chosen in 11.2. They never depend on energies, phases or on the scales m, M, N. "m large" means m ≥ C.

## 11. The Lyapunov exponent near the spectrum

In Sections 11–15 v is real analytic and 1-periodic with a bounded holomorphic extension to |Im z| < h_*, and ω ∈ 𝔄(v)∩DC_♯ is fixed.

**11.1 Elementary facts.** Since conj A_e(z) = A_ē(z̄),

  L(ē,−y) = L(e,y).  (11.1)

The Thouless formula L(e) = ∫log|e−s|dν(s) holds for all e ∈ C. [For real e see (Q8). So the potential on the right is continuous on R ⊃ supp ν, hence continuous on C by the continuity principle for potentials. In the upper half-plane both sides are harmonic (A_e is UH there), and their difference is continuous up to R, vanishes on R and tends to 0 at infinity.]

**Lemma 11.1.** (a) For e ∈ C∖Σ the function L(e,·) is constant near y = 0. (b) L(e,y) ≥ L(e) > 0 for all e ∈ C, |y| < h_*.

Proof. (a) For e ∈ C∖Σ the cocycle A_e is UH, so L(e) > 0 and L(e,·) is affine near 0 with a slope s(e) ∈ 2πZ. If L(e₀,·) has slope s(e₀) on (−η,η), then for e near e₀ the slope at 0 is between (L(e,0)−L(e,−η/2))/(η/2) and (L(e,η/2)−L(e,0))/(η/2), and both are close to s(e₀). So s is locally constant, hence constant on the connected set C∖Σ. For real e it is 0, because L(e,·) is even. (b) L(e) > 0 on Σ by assumption and on C∖Σ by UH. The convex function L(e,·) has its minimum at y = 0, for e ∉ Σ by (a) and for e ∈ Σ because it is even. ∎

If E ∈ Σ and L(E) > 0, then A_E is not UH, so by (Q6) L(E,·) is not affine near 0; being even and convex with slopes in 2πZ, it has a slope ≥ 2π to the right of 0. This is the remark after the definition of 𝔄(v).

**11.2 Admissible radii.** A number r > 0 is called *admissible* (for v and ω) if there are 0 < y_a < y_b < h_* such that for all e ∈ C with dist(e,Σ) ≤ r the function L(e,·) has slope 2π on [y_a,y_b].

**Lemma 11.2.** There are admissible radii. If r is admissible, then all smaller radii and some larger radius are admissible.

Proof. If convex functions converge pointwise on an interval to an affine function of slope 2π, then their one-sided derivatives converge to 2π, uniformly on compact subintervals of the interior; if they are piecewise affine with slopes in 2πZ, they have slope 2π on such a subinterval from some point on. (∗)

Let e₀ ∈ Σ. There is y(e₀) ∈ (0,h_*) with L(e₀,y) = L(e₀)+2πy on [0,y(e₀)]. By (∗) and the continuity of L, for all e near e₀ the slope of L(e,·) is 2π on [y(e₀)/3,2y(e₀)/3]. If also e ∈ Σ, its slope to the right of 0 is 2π, so by convexity it is 2π on [0,2y(e₀)/3]. As Σ is compact, there is ȳ > 0 such that for every e ∈ Σ the slope is 2π on [0,ȳ]. Now (∗) on [0,ȳ] and compactness give r > 0 such that for dist(e,Σ) ≤ r the slope is 2π on [ȳ/3,2ȳ/3]. In the same way, if r is admissible with y_a, y_b, then for all y_a < y_a′ < y_b′ < y_b there is an admissible r′ > r with the numbers y_a′, y_b′. ∎

**Choice of radii.** We fix an admissible radius r₀ and admissible radii r₀ < r₀⁺ < r₀⁺⁺, and we let y_a < y_b belong to r₀⁺⁺. Put 𝒪 = {e ∈ C : dist(e,Σ) < r₀⁺}. Each component 𝒪₁ of 𝒪 is a union of discs with radius r₀⁺ and centres on R. So it is symmetric to R, its sections with vertical lines are intervals, and it is simply connected; 𝒪₁⁺ is connected. There are finitely many components.

**11.3 Break points.** For dist(e,Σ) ≤ r₀⁺⁺ put ℓ(e) = L(e,y)−2πy, where y ∈ [y_a,y_b]; it does not depend on y. ℓ is continuous, and harmonic in the open neighbourhood {dist(e,Σ) < r₀⁺⁺} of the closure of 𝒪, because for y_a < y < y_b the cocycle A_e(·+iy) is UH by Theorem 6 in (Q6). By (11.1) L(e,y) = ℓ(ē)−2πy for −y_b ≤ y ≤ −y_a. Let l(e) = L(e)−ℓ(e).

**Lemma 11.3.** For dist(e,Σ) ≤ r₀⁺⁺ and |y| ≤ y_b

  L(e,y) = max{ℓ(ē)−2πy, L(e), ℓ(e)+2πy}.  (11.2)

Moreover l ≥ 0, and l(e) = 0 if and only if e ∈ Σ.

Proof. By convexity the slopes of L(e,·) on [−y_a,y_a] are in {−2π,0,2π}. If e ∉ Σ, the slope 0 occurs near y = 0 by Lemma 11.1; this gives (11.2) and l(e) > 0. If e ∈ Σ, then L(e,y) = L(e)+2π|y| for |y| ≤ y_b, because the slope right of 0 and the slope at y_a are both 2π. So ℓ(e) = L(e), and (11.2) holds. ∎

So on [−y_b,y_b] the function L(e,·) is affine except at the two *break points*

  y₊(e) = l(e)/2π ∈ [0,y_a], y₋(e) = −l(ē)/2π ∈ [−y_a,0].  (11.3)

At each of them the slope increases by 2π (by 4π at 0 if e ∈ Σ, where they coincide).

**11.4 The functions w and ϑ_±.** For Im z > 0 let w(z) = ∫log(z−s)dν(s), 0 < arg < π.

**Lemma 11.4.** There is α ∈ (0,1/2] such that |𝒩(E)−𝒩(E′)| ≤ C|E−E′|^α on R. The function w extends to {Im z ≥ 0} as a locally α-Hölder function, with

  w(x) = L(x)+iπ(1−𝒩(x)) on R.  (11.4)

L(e,y) is α-Hölder in e on {dist(e,Σ) ≤ r₀⁺}, uniformly in |y| ≤ y_b, and |L(e,y)−L(e,y′)| ≤ 2π|y−y′|.

Proof. Let E₀ ∈ Σ. By (Q8) there are an open interval I ∋ E₀ and τ ∈ (0,1/2] with |L(E)−L(E′)| ≤ C|E−E′|^τ on I. By the Thouless formula L(z)−log|z+i| is harmonic in the upper half-plane, continuous on its closure and tends to 0 at infinity; so it is the Poisson integral of its boundary values. The same is true for log|z+i|, which is o(|z|). So for x in a compact subinterval of I and 0 < y ≤ 1

  L(x+iy)−L(x) = (y/π)∫(L(s)−L(x))((s−x)²+y²)^{−1}ds ≤ Cy^τ.

On the other hand L(x+iy)−L(x) = ½∫log(1+y²/(x−s)²)dν(s) ≥ ½(log 2)ν([x−y,x+y]). Since Σ is compact and carries ν, the first claim follows; α is the smallest of finitely many exponents τ. Let a = |z−z′| ≤ 1/2, Im z, Im z′ > 0. The part |s−z| > 2a of ∫(log(z−s)−log(z′−s))dν(s) is at most ∫_{|s−z|>2a}2a|s−z|^{−1}dν(s) ≤ Ca^α (dyadic decomposition). For |s−z| ≤ 2a use |arg| ≤ π and |log(|z−s|/4a)|+|log(|z′−s|/4a)|; this part is also ≤ Ca^α. So w is locally α-Hölder. (11.4) is the Thouless formula. The rest follows from L = Re w, L(ē) = L(e), (11.2) and the smoothness of ℓ. ∎

*Phases.* On each component 𝒪₁ of 𝒪 choose a holomorphic function 𝓦 with Re 𝓦 = ℓ, let 𝓦^♯(e) = conj 𝓦(ē), ℓ̂ = (𝓦+𝓦^♯)/2, a = (𝓦−𝓦^♯)/(4πi). The functions ℓ̂ and a are holomorphic in 𝒪₁ (and continuous on the closure), real on R, and ℓ̂ = ℓ on 𝒪₁∩R. Further 𝓦 = ℓ̂+2πia, 𝓦^♯ = ℓ̂−2πia. For ς ∈ {+1,−1} and z in the closure of 𝒪₁⁺ let

  ϑ_ς(z) = ς(i/2π)(w(z)−ℓ̂(z))+a(z).  (11.5)

ϑ_ς is holomorphic in 𝒪₁⁺ and α-Hölder up to the boundary. Since ϑ₊ = (i/2π)(w−𝓦) and ϑ₋ = −(i/2π)(w−𝓦^♯), and Re w = L, we get from (11.3), (11.4)

  Im ϑ_ς(z) = y_ς(z) for z ∈ 𝒪₁⁺; ϑ_ς(x) = ς(𝒩(x)−1)/2+a(x)+iς l(x)/2π for x ∈ 𝒪₁∩R.  (11.6)

In particular Im ϑ₊ > 0 and Im ϑ₋ < 0 on 𝒪₁⁺. (For v = 2λcos2πx, λ > 1, one has ℓ = log λ, a is constant and ϑ_±(x) = ±(𝒩(x)−1)/2+const on Σ, which is the label formula (3.9) of [V1].) *Relation to the literature (from the audits).* On the spectrum the functions Re ϑ_±(E) = ±(𝒩(E)−1)/2+a(E) are, up to constants, the rotation pair of L. Ge, S. Jitomirskaya, arXiv:2407.08866 (v3 of 29 Nov 2026: Definition 1.2, Theorem 1.11, Theorem 7.1, (7.14), Corollary 7.1; the relation ρ₂−ρ₁ = 𝒩+const is already in v1 of 11 Jul 2024, Theorem 7.1(2)). D. Fan, X. Li, Q. Zhou, arXiv:2612.44182v1 (28 Dec 2026), Theorem 1.7, describe with it, for α ∈ DC₁ and every E whose resonance exponent is smaller than L(E), all phases for which E is an eigenvalue. The link between the zeros or the Riesz mass of log‖M_n‖ and the acceleration is in R. Han, W. Schlag, arXiv:2212.05988v2, Theorems 1.2, 4.1, 5.1, and in X. Wang, Z. Wang, J. You, Q. Zhou, arXiv:2304.02486v1, Corollary 1.2. New here is the form at finite scale: Lemma 13.5 for all real e near e₀, also in gaps, with error exp(−m^{c_A/2}), without duality and without a non-resonance condition.

**Lemma 11.5.** y₊(e)−y₋(e) ≥ c₂Im e for e ∈ 𝒪⁺, with a constant c₂ > 0.

Proof. D(e) = l(e)+l(ē) is harmonic in {dist(e,Σ) < r₀⁺⁺, Im e > 0}, continuous up to the boundary, and positive off Σ. Let ϱ = (r₀⁺⁺−r₀⁺)/2 and e = x+iy ∈ 𝒪⁺. Then dist(x,Σ) < r₀⁺. If y ≤ ϱ/2, the half-disc {|z−x| < ϱ, Im z > 0} is in the domain of D, and D(x+iy) ≥ c(y/ϱ)D(x+iϱ/2) by the Poisson formula for a half-disc; here D(x+iϱ/2) ≥ c by compactness. If y > ϱ/2, use compactness directly. ∎

**11.5 Losses.** We apply (Q7) with 𝖪 = {(e,y) : dist(e,Σ) ≤ r₀⁺, |y| ≤ y_b}. By Lemma 11.1 (b) L(e,y) ≥ γ on 𝖪 with a constant γ ∈ (0,1]. The constants C₀, A₀ and K_n = C₀(log(n+2))^{A₀} are those of (Q7); we may assume C₀ ≥ 4, A₀ ≥ 1. Let

  c_A = 1/(2A₀).

For an interval B = [a,b] ⊂ Z (all intervals in Z are finite) let |B| = b−a+1, M_B(z,e) = A_e(z+bω)⋯A_e(z+aω) = M_{|B|}(z+aω,e), and

  loss_B(z,e) = |B|L(e,Im z)−log‖M_B(z,e)‖.

By (F1) loss_B ≥ −K_{|B|}. If B is the disjoint union of consecutive intervals B₁,…,B_k, then

  loss_B(z,e) ≥ Σ_iloss_{B_i}(z,e).  (11.7)

## 12. The mass lemma

**Lemma 12.1.** There is a constant C₉ ≥ 12 with the following property. Let q ∈ {1,2,3}, dist(e,Σ) ≤ r₀⁺, let B ⊂ Z be an interval, m′ = |B| ≥ C₉, let N ≥ C₉m′ be an integer, H ≥ 1, M₁ ≥ C₉(H+K_N), C₉K_N/N ≤ η ≤ (y_b−y_a)/4, |y*| ≤ y_a, and let z₁,…,z_q ∈ C (repetitions are allowed) with |Im z_i−y*| ≤ η/2 and |z_i−z_{i′}| ≤ m′^{−2}. Suppose:

  (12.1) for all t ∈ [e^{−M₁},e^{−M₁/C₉}], z ∈ C and ζ ∈ D(z,t): if n = #{i : z_i ∈ D(z,t)} ≥ 1, then loss_B(ζ,e) ≥ n log(1/t)−H.

Then the total increase of the slope of L(e,·) at its break points in (y\*−2η,y\*+2η) is at least 2πq.

*Consequences.* By (11.3): q = 3 is impossible. If q = 2, both y₊(e) and y₋(e) are in (y\*−2η,y\*+2η). If q = 1, at least one of them is in this interval.

**Proof.** Let 2πJ be the total increase of the slope in (y\*−2η,y\*+2η) ⊂ [−y_b,y_b], J ∈ Z, and suppose J ≤ q−1. Write K = K_N, L(y) = L(e,y), u(z) = log‖M_N(z,e)‖. The function u is subharmonic in |Im z| < h_\* and 1-periodic; let μ = Δu/2π ≥ 0. We compute in C/Z. Let θ′ = 1/(72C₀), C₂ = ⌈4C₀+2⌉, θ₁ = (θ′/3)^{C₂+1}. C₉ is chosen large depending on C₀, θ₁ and on the Diophantine constants of ω, and we need 1/C₉ ≤ θ₁.

*(1) Upper bound for the mass.* 𝖴(y) = ∫₀¹u(x+iy)dx = NL_N(e,y) is convex, NL(y) ≤ 𝖴(y) ≤ NL(y)+K by (F1), and 2πμ({y₁ < Im z < y₂}) = 𝖴′(y₂−0)−𝖴′(y₁+0). Comparing with difference quotients on [y\*+η,y\*+2η] and [y\*−2η,y\*−η],

  μ({|Im z−y*| < η}) ≤ NJ+K/(πη).  (12.2)

*(2) Points.* Let 𝖩 = {j ∈ Z : j+B ⊂ [0,N−1]}, |𝖩| = N−m′+1, and for p = (i,j) ∈ 𝖨 = {1,…,q}×𝖩 let ẑ_p = z_i−jω mod 1. For t ∈ [e^{−M₁},e^{−θ₁M₁}] and a disc D = D(z,t) let n(D) = #{p ∈ 𝖨 : ẑ_p ∈ D}. *If n(D) ≥ 1, then*

  u(ζ) ≤ NL(Im ζ)−n(D)log(1/t)+n(D)(H+K)+K for ζ ∈ D.  (12.3)

Let j₁,…,j_r be the different second coordinates of the p with ẑ_p ∈ D. The intervals j_a+B are disjoint: otherwise 0 < |j_a−j_{a′}| < m′ for some a,a′, so ‖(j_a−j_{a′})ω‖\_𝕋 ≥ cm′^{−1.01}, but this distance is ≤ 2t+m′^{−2} ≤ 3m′^{−2}. The points z_i with ẑ_{(i,j_a)} ∈ D lie in D+j_aω+k with an integer k, which does not depend on i, because |z_i−z_{i′}| ≤ m′^{−2} and t is small. By (12.1) for this disc and the periodicity of v we have loss_{j_a+B}(ζ,e) = loss_B(ζ+j_aω+k,e) ≥ n_a log(1/t)−H, where n_a is the number of these i. The rest of [0,N−1] consists of ≤ r+1 intervals with loss ≥ −K each. As Σn_a = n(D) ≥ r, (12.3) follows from (11.7).

*(3) Local mass.* Let p ∈ 𝖨, T ∈ [θ₁M₁,M₁], t = e^{−T}, n = n(D(ẑ_p,t)), ρ = e^{−θ′T}. We show

  (11/12)n ≤ μ(D(ẑ_p,2ρ)) and n ≤ C₂.  (12.4)

If C₉ is large, then θ′T ≥ 8log N+C and T ≥ 24(H+7K+C) for the constants C that occur below. By (F2) on the line Im z = Im ẑ_p with H₁ = C₀(log(1/ρ)+log(16C₀))+K there is a point z′ on this line with |z′−ẑ_p| ≤ ρ/8 and u(z′) ≥ NL\*−H₁, L\* := L(Im ẑ_p). The disc D(z′,ρ^{1/2}) lies in {|Im z| ≤ y_b}, because |Im z′| ≤ y_a+η/2, η ≤ (y_b−y_a)/4 and ρ^{1/2} ≤ N^{−4} ≤ η. In it the function NL(Im ·) differs from NL\* by ≤ 1, so there u ≤ NL\*+K+1.

Let 𝗁 be the least harmonic majorant of u in D′ = D(z′,ρ) and G_{D′} the Green function, so u(ζ) = 𝗁(ζ)−∫_{D′}G_{D′}(ζ,ζ′)dμ(ζ′). Then 𝗁 ≤ NL\*+K+1 and 𝗁(z′) ≥ u(z′) ≥ NL\*−H₁. By Harnack NL\*+K+1−𝗁 ≤ 3(K+1+H₁) on D(z′,ρ/2). On the circle |ζ−ẑ_p| = t/2, which is in D(z′,ρ/2), the mean of G_{D′}(·,ζ′) ≤ log(2ρ/|·−ζ′|) is ≤ log(4ρ/t) ≤ T. So the mean of u over this circle is ≥ NL\*−2(K+1)−3H₁−Tμ(D′). By (12.3) it is ≤ NL\*+1−nT+n(H+K)+K. Hence

  Tμ(D′) ≥ nT−n(H+K)−3K−3−3H₁ ≥ nT−n(H+7K+C)−3C₀θ′T ≥ nT(1−1/24−1/24).

As D′ ⊂ D(ẑ_p,2ρ), this is the first part of (12.4). By Jensen's formula in D(z′,ρ^{1/2}): ½log(1/ρ)·μ(D′) ≤ (K+1)+H₁, so μ(D′) ≤ 2C₀+1 (as log(1/ρ) = θ′T is large compared with K), and n ≤ (12/11)(2C₀+1) ≤ C₂.

*(4) Selection.* Let T_k = M₁(θ′/3)^k, t_k = e^{−T_k}, 0 ≤ k ≤ C₂+1; so T_k ∈ [θ₁M₁,M₁] and t_{k+1} = t_k^{θ′/3}. For p ∈ 𝖨 the integers n(D(ẑ_p,t_k)) are nondecreasing in k and lie in [1,C₂]; so there is a smallest k = k(p) ≤ C₂ with n(D(ẑ_p,t_k)) = n(D(ẑ_p,t_{k+1})). Choose p₁ with k(p₁) maximal, remove from 𝖨 all p with ẑ_p ∈ D(ẑ_{p₁},t_{k(p₁)+1}); choose p₂ with maximal k(p₂) among the remaining ones, and so on until nothing is left. Write k_a = k(p_a), D_a = D(ẑ_{p_a},2t_{k_a}^{θ′}).
– The discs D_a are disjoint: for a < a′ we have |ẑ_{p_a}−ẑ_{p_{a′}}| ≥ t_{k_a+1} = t_{k_a}^{θ′/3} > 4t_{k_a}^{θ′} and t_{k_{a′}} ≤ t_{k_a}.
– In step a exactly n(D(ẑ_{p_a},t_{k_a})) elements are removed. They are the p with ẑ_p ∈ D(ẑ_{p_a},t_{k_a}), by the choice of k_a. None of them was removed in an earlier step a₁: otherwise |ẑ_p−ẑ_{p_{a₁}}| < t_{k_{a₁}} and |ẑ_p−ẑ_{p_a}| < t_{k_a} ≤ t_{k_{a₁}}, so |ẑ_{p_a}−ẑ_{p_{a₁}}| < 2t_{k_{a₁}} < t_{k_{a₁}+1}, and p_a would have been removed in step a₁.
So by (12.4) μ(∪D_a) ≥ (11/12)|𝖨| ≥ (11/12)q(N−m′). All D_a lie in {|Im z−y*| < η}, since 2t^{θ′} ≤ 2N^{−8} < η/2. With (12.2)

  (11/12)q(1−1/C₉) ≤ (q−1)+K/(πηN) ≤ q−1+1/(πC₉).

For q ≤ 3 and C₉ ≥ 12 this is false (for q = 3 the left side is > 2.5). ∎

## 13. Bad windows

Let m be a large integer, W_n = [n−m,n+m] ⊂ Z. For real θ and real e with dist(e,Σ) ≤ r₀⁺ the window W_n is *bad* at (θ,e) if loss_{W_n}(θ,e) ≥ m^{1/2}; otherwise it is *good*. Since loss_{n+B}(θ,e) = loss_B(θ+nω,e), W_n is bad at (θ,e) if and only if W₀ is bad at (θ+nω,e).

**Lemma 13.1 (no three bad intervals).** There is C₁₀ such that for M′ ≥ C, real θ, real e with dist(e,Σ) ≤ r₀⁺ and pairwise disjoint intervals B₁,B₂,B₃ ⊂ [−M′,M′] at least one of the numbers loss_{B_i}(θ,e) is smaller than H₀ = C₁₀(log M′)^{A₀}.

Proof. Suppose that all three are ≥ H₀. Let B = [−M′,M′], m′ = 2M′+1, K = K_{m′}. By (F1), ‖M_{B_i}(ζ,e)‖ ≤ e^{|B_i|L(e)+2π+K} for |ζ−θ| ≤ 1/m′. By Cauchy's estimate and ‖M_{B_i}(θ,e)‖ ≤ e^{|B_i|L(e)−H₀} we get for |ζ−θ| ≤ 2t ≤ 1/(2m′)

  ‖M_{B_i}(ζ,e)‖ ≤ e^{|B_i|L(e)}(e^{−H₀}+4m′te^{2π+K}).

As L(e,Im ζ) ≥ L(e), this gives loss_{B_i}(ζ,e) ≥ log(1/t)−2K for e^{−H₀} ≤ t ≤ 1/(4m′) (M′ large). The rest of B consists of at most 4 intervals; so by (11.7) loss_B(ζ,e) ≥ 3log(1/t)−10K. Hence (12.1) holds with q = 3, z₁ = z₂ = z₃ = θ, H = 10K, M₁ = H₀. Let N = ⌈C₉⌉m′, η = C₉K_N/N, y* = 0. If C₁₀ is large, then M₁ ≥ C₉(H+K_N) and e^{−M₁/C₉} ≤ 1/(4m′), and all conditions of Lemma 12.1 are satisfied. But q = 3 is impossible. ∎

**Lemma 13.2 (decay).** Let W_n be good at (θ,e), let φ be a real function on [n−m−1,n+m+1] and f = (h_v(θ)−e)φ on W_n. Then, if m ≥ C,

  |φ(n)| ≤ 𝗀·max{|φ(j)| : |j−n| ∈ {m,m+1}}+e^{2m^{1/2}}max_{W_n}|f|, 𝗀 = e^{−γm+2m^{1/2}}.  (13.1)

Proof. Let n = 0. For an interval Λ let P_Λ be the determinant of e−h restricted to Λ (P_∅ = 1). The entries of M_{[a,b]}(θ,e) are P_{[a,b]}, −P_{[a+1,b]}, P_{[a,b−1]}, −P_{[a+1,b−1]}. As W₀ is good, there is Λ = [a,b] with a ∈ {−m,−m+1}, b ∈ {m−1,m} and |P_Λ| ≥ ½e^{(2m+1)L(e)−m^{1/2}}. For the Green function G of h−e on Λ we have |G(0,k)| = |P_{[a,−1]}P_{[k+1,b]}|/|P_Λ| for k ≥ 0, and similarly for k ≤ 0. By (F1), |P_{[a,−1]}| ≤ e^{mL(e)+K_{m}}, |P_{[k+1,b]}| ≤ e^{(m−k)L(e)+K_m} for k < b. So |G(0,a)|, |G(0,b)| ≤ 2e^{−mL(e)+K_m+m^{1/2}} and Σ_k|G(0,k)| ≤ (2m+1)2e^{2K_m+m^{1/2}}. Now (13.1) follows from φ(0) = Σ_{k∈Λ}G(0,k)f(k)−G(0,a)φ(a−1)−G(0,b)φ(b+1). ∎

**Lemma 13.3 (approximate inverse).** Let M ≥ C, m = ⌈M^{1/2}⌉, M₅ = ⌊M/2⌋, x and e real, dist(e,Σ) ≤ r₀⁺. If all windows W_n, |n| ≤ M₅, are good at (x,e), then there is a real function g on Z with supp g ⊂ [−M₅,M₅], ‖(h_v(x)−e)g−δ₀‖ ≤ e^{−γM/4} and ‖g‖ ≤ e^{4m^{1/2}}.

Proof. Let g minimize ‖(h−e)g−δ₀‖ among the real g with supp g ⊂ [−M₅,M₅], and f = δ₀−(h−e)g. Then f is orthogonal to (h−e)g′ for all such g′; so (h−e)f = 0 on [−M₅,M₅] and ‖f‖² = ⟨f,δ₀⟩ = f(0). Apply (13.1) to f, starting at 0, ⌊M₅/(m+1)⌋ times: f(0) ≤ 𝗀^{⌊M₅/(m+1)⌋}‖f‖ ≤ e^{−γM/4}‖f‖. So ‖f‖ ≤ e^{−γM/4}. Now (h−e)g = δ₀−f on Z. Apply (13.1) to g at a point where |g| is maximal: ‖g‖_∞ ≤ 𝗀‖g‖_∞+2e^{2m^{1/2}}, so ‖g‖_∞ ≤ 3e^{2m^{1/2}} and ‖g‖ ≤ (2M₅+1)^{1/2}‖g‖_∞ ≤ e^{4m^{1/2}}. ∎

**13.4 Cluster functions.** Fix κ ∈ (0,c_A/4] (so κ ≤ 1/8) and put

  M₃ = m^κ, r′ = e^{−3M₃}, N_m = ⌈exp(m^{c_A})⌉, η_m = C₉K_{N_m}/N_m.

In this subsection "m large" may depend on κ. Since c_A = 1/(2A₀), K_{N_m} ≤ Cm^{1/2} and η_m ≤ e^{−m^{c_A}/2}. Hence Lemma 12.1 can be applied with M₁ = γm, N = N_m, every η ∈ [η_m,(y_b−y_a)/4], every block of length m′ ∈ [m,m⁵] and every H ∈ [1,50M₃].

Let (θ₀,e₀) be real, dist(e₀,Σ) ≤ r₀, and let W₀ be bad at (θ₀,e₀). Write L₀ = L(e₀).

*Blocks.* By Lemma 13.1 with M′ = 7m, applied to W₀, [2m,4m], [5m,7m], one of the intervals [2m,4m], [5m,7m] has loss < M₃ at (θ₀,e₀); call it R. In the same way let L′ ∈ {[−4m,−2m],[−7m,−5m]} have loss < M₃. Put Λ = [min L′,max R], so W₀ ⊂ Λ ⊂ [−7m,7m]. Let ŵ, û be real unit vectors with |M_R(θ₀,e₀)^⊤ŵ| = ‖M_R(θ₀,e₀)‖, |M_{L′}(θ₀,e₀)û| = ‖M_{L′}(θ₀,e₀)‖. The *cluster function* is

  F(z,e) = ŵ^⊤M_Λ(z,e)û.

It is holomorphic for |Im z| < h_*, e ∈ C, and real for real (z,e).

**Lemma 13.4.** For m large, with a constant C₁₃ ≥ 4 and r″ = e^{−C₁₃M₃}, there are r₁ ∈ [r′/8,r′/4] and n₀ ∈ {1,2}, depending on (θ₀,e₀), such that:
(a) for every e ∈ D(e₀,r″) the function F(·,e) has exactly n₀ zeros in D(θ₀,r₁), counted with multiplicity;
(b) let e ∈ D(e₀,r″), let z₁,…,z_q, q ≤ 3, be zeros of F(·,e) in D(θ₀,r′/2) (a zero may be repeated according to its multiplicity; if F(·,e) ≡ 0, arbitrary points of the disc with arbitrary repetitions are allowed), e^{−γm} ≤ t ≤ r′/16, ζ ∈ D(z,t) and n = #{i : z_i ∈ D(z,t)} ≥ 1. Then loss_Λ(ζ,e) ≥ n log(1/t)−20M₃;
(c) if θ, e are real, |θ−θ₀| ≤ r₁/2, |e−e₀| < r″ and W₀ is bad at (θ,e), then F(·,e) has a zero ζ ∈ D(θ₀,r₁) with |θ−ζ| ≤ e^{−m^{1/2}/3}.

Proof. Let K = K_{15m}; it is small compared with M₃. L(e,y) is α-Hölder in e and Lipschitz in y, so |L(e,Im z)−L₀| ≤ 1/(15m) if |z−θ₀|, |e−e₀| ≤ m^{−2/α}. By (F1)

  ‖M_B(z,e)‖ ≤ e^{|B|L₀+K+1} for intervals B ⊂ [−7m,7m] and |z−θ₀|, |e−e₀| ≤ m^{−2/α}.  (13.2)

*Step 1.* Let 𝒟′ = {|z−θ₀| < r′, |e−e₀| < r′}. We show

  |F| ≤ ‖M_Λ‖ ≤ e^{6M₃}(|F|+e^{(|Λ|−4m)L₀}) on 𝒟′.  (13.3)

Let a^⊤ = ŵ^⊤M_R, b^⊤ = ŵ′^⊤M_R, c = M_{L′}û, d = M_{L′}û′ with real unit vectors ŵ′ ⊥ ŵ, û′ ⊥ û. At (θ₀,e₀) we have |a| = ‖M_R‖ ≥ e^{|R|L₀−M₃}. By (13.2) and Cauchy's estimate a changes on 𝒟′ by at most Cr′m^{2/α}e^{|R|L₀+K} ≤ ½e^{|R|L₀−M₃}. So |a| ≥ ½e^{|R|L₀−M₃} on 𝒟′, and similarly |c| ≥ ½e^{|L′|L₀−M₃}. As |det(a,b)| = 1, we can write b = κ₂a+b′ with b′ ⊥ a in C², |b′| = 1/|a|, |κ₂| ≤ |b|/|a| ≤ e^{2M₃}. In the same way d = κ₁c+d′, |d′| = 1/|c|, |κ₁| ≤ e^{2M₃}. Let M_Λ = M_RXM_{L′}; by (13.2) ‖X‖ ≤ e^{(|Λ|−|R|−|L′|)L₀+K+1}. The entries of M_Λ with respect to the bases (ŵ,ŵ′), (û,û′) are

  F, b^⊤Xc = κ₂F+b′^⊤Xc, a^⊤Xd = κ₁F+a^⊤Xd′, b^⊤Xd = κ₁κ₂F+κ₂a^⊤Xd′+κ₁b′^⊤Xc+b′^⊤Xd′,

and |b′^⊤Xc|, |a^⊤Xd′|, |b′^⊤Xd′| ≤ e^{2M₃+(|Λ|−4m−2)L₀}, because |R| = |L′| = 2m+1. This gives (13.3).

*Step 2: proof of (b).* On D(θ₀,r′) divide F(·,e) by the Blaschke factors of the n zeros z_i that lie in D(z,t). At ζ each factor has modulus ≤ 4t/r′. So by the maximum principle and (13.2) (trivially if F(·,e) ≡ 0) |F(ζ,e)| ≤ (4t/r′)^ne^{|Λ|L₀+K+1} ≤ e^{|Λ|L₀−n log(1/t)+10M₃}. As n log(1/t) ≤ 3γm ≤ 4mL₀, (13.3) gives log‖M_Λ(ζ,e)‖ ≤ |Λ|L₀−n log(1/t)+17M₃. Finally |Λ|L(e,Im ζ) ≥ |Λ|L₀−1.
(So far e ∈ D(e₀,r′) is enough.)

*Step 3: at most two zeros.* Let e ∈ D(e₀,r′). F(·,e) has at most two zeros in D(θ₀,r′/2), counted with multiplicity (in particular F(·,e) ≢ 0): otherwise, by (b), Lemma 12.1 could be applied with q = 3, B = Λ, H = 20M₃, y* = 0, η = max(r′,η_m).

*Step 4: proof of (a).* By (F2) with y = 0 and H = CM₃ there is a real θ₁, |θ₁−θ₀| ≤ r′/16, with log‖M_Λ(θ₁,e₀)‖ ≥ |Λ|L₀−CM₃. By (13.3) |F(θ₁,e₀)| ≥ e^{|Λ|L₀−CM₃}. Choose r₁ ∈ [r′/8,r′/4] such that the at most two zeros of F(·,e₀) in D(θ₀,r′/2) have distance ≥ r′/40 from the circle |z−θ₀| = r₁. Dividing F(·,e₀) by the Blaschke factors of these zeros for the disc D(θ₀,r′/2) and using Harnack's inequality for log of the zero-free quotient (upper bound (13.2), lower bound at θ₁) we get

  |F(z,e₀)| ≥ 2e^{|Λ|L₀−C′M₃} for |z−θ₀| = r₁.

By Cauchy's estimate in e, |F(z,e)−F(z,e₀)| ≤ 2(|e−e₀|/r′)e^{|Λ|L₀+K+1} for |e−e₀| ≤ r′/2. If C₁₃ is large, this is ≤ e^{|Λ|L₀−C′M₃} for |e−e₀| < r″. So

  |F(z,e)| ≥ e^{|Λ|L₀−C′M₃} for |z−θ₀| = r₁, |e−e₀| < r″,  (13.4)

and by Rouché's theorem the number n₀ ≤ 2 of zeros in D(θ₀,r₁) does not depend on e ∈ D(e₀,r″). n₀ ≥ 1 follows from (c) for (θ,e) = (θ₀,e₀).

*Step 5: proof of (c).* Λ∖W₀ consists of two intervals, so loss_Λ(θ,e) ≥ m^{1/2}−2K and |F(θ,e)| ≤ ‖M_Λ(θ,e)‖ ≤ e^{|Λ|L₀+1−m^{1/2}+2K}. Let 𝖻 be the product of the Blaschke factors of the zeros of F(·,e) in D(θ₀,r₁) for this disc. By (13.4) and the minimum principle |F(·,e)/𝖻| ≥ e^{|Λ|L₀−C′M₃} in the disc. So |𝖻(θ)| ≤ e^{−m^{1/2}+CM₃}. Each factor is ≥ |θ−ζ_i|/(2r₁) ≥ |θ−ζ_i| in modulus. So n₀ ≥ 1, and min_i|θ−ζ_i| ≤ e^{−m^{1/2}/3}. ∎

**13.5 The phases of bad windows.** Let ε_m = exp(−m^{c_A/2}), C₁₅ = 8/c₂.

**Lemma 13.5.** For m large (depending also on κ) the following is true with a constant C₁₆ and r_\* = e^{−C₁₆M₃}. Let (θ₀,e₀) and n₀ be as in 13.4, 𝒪₁ the component of 𝒪 that contains e₀, ϑ_ς the functions (11.5) of this component. There are n₀ pairs (ς,c), ς ∈ {+1,−1}, c ∈ R (with different ς if n₀ = 2), such that for all real θ, e with |θ−θ₀| ≤ r_\*, |e−e₀| ≤ r_\* for which W₀ is bad at (θ,e), one of these pairs satisfies

  |θ−Re ϑ_ς(e)−c| ≤ ε_m and l(e) ≤ 2πε_m.  (13.5)

Proof. *Heights.* Let e ∈ D(e₀,r″), and let ζ be a zero of F(·,e) in D(θ₀,r₁). By Lemma 13.4 (b) and Lemma 12.1 with q = 1, B = Λ, y* = Im ζ, η = η_m, one of the break points y_ς(e) satisfies |Im ζ−y_ς(e)| < 2η_m. If n₀ = 2, and both zeros are at distance < 2η_m from the same break point y_ς(e), then we apply Lemma 12.1 with q = 2, y* = y_ς(e), η = 4η_m and find y₊(e)−y₋(e) < 8η_m.

*Upper half-plane.* Let 𝒰 = {e : |e−e₀| < r″, Im e > C₁₅η_m}. This convex set is in 𝒪₁⁺, and by Lemma 11.5 y₊−y₋ > 8η_m on 𝒰. So for e ∈ 𝒰 every zero has exactly one type ς (|Im ζ−y_ς(e)| < 2η_m), and if n₀ = 2, the two zeros have different types. So the zeros are simple; they are n₀ holomorphic functions ζ_ς(e) on 𝒰, and their types do not change. By (11.6), h_ς = ζ_ς−ϑ_ς is holomorphic on 𝒰 with |Im h_ς| ≤ 2η_m. If Im e ≥ 2C₁₅η_m and D(e,½Im e) ⊂ D(e₀,r″), then |h_ς′(e)| ≤ 8η_m/Im e. We integrate this along a vertical and a horizontal segment from e to e* = e₀+ir″/4 and get, with the real number c_ς = Re h_ς(e*),

  |ζ_ς(e)−ϑ_ς(e)−c_ς| ≤ Cη_m log(1/η_m) ≤ η_m^{1/2} for |e−e₀| < r″/2, Im e ≥ 2C₁₅η_m.

*Real energies.* For e ∈ D(e₀,r″) let P(z,e) = ∏(z−ζ_i), the product over the n₀ zeros of F(·,e) in D(θ₀,r₁). Its coefficients as a polynomial in z−θ₀ are holomorphic functions of e with modulus ≤ 1. Let P̂(z,e) = ∏_ς(z−ϑ_ς(e)−c_ς), where ς runs through the n₀ types. Let e be real, |e−e₀| ≤ r″/4, e′ = e+2iC₁₅η_m. For |z−θ₀| ≤ 1

  |P(z,e)−P(z,e′)| ≤ Cη_m/r″, |P(z,e′)−P̂(z,e′)| ≤ Cη_m^{1/2}, |P̂(z,e′)−P̂(z,e)| ≤ Cη_m^α

by Cauchy's estimate, by the previous step and because ϑ_ς is α-Hölder up to R. As κ < c_A and α ≤ 1/2, the sum is ≤ Cη_m^α. If W₀ is bad at (θ,e) and |θ−θ₀| ≤ r₁/2, Lemma 13.4 (c) gives a zero ζ of P(·,e) with |θ−ζ| ≤ e^{−m^{1/2}/3}. So |P̂(ζ,e)| ≤ Cη_m^α, and |ζ−ϑ_ς(e)−c_ς| ≤ Cη_m^{α/2} for one of the types. Hence |θ−ϑ_ς(e)−c_ς| ≤ η_m^{α/3} ≤ ε_m. The real part of this and |Im ϑ_ς(e)| = l(e)/2π give (13.5). ∎

**Lemma 13.6 (two bad windows).** Let m = ⌈M^{1/2}⌉, M ≥ C(κ). Let n₁,n₂ ∈ [−M,M] ∩ Z, |n₁−n₂| > M/16, x₀, e₀ real, dist(e₀,Σ) ≤ r₀, and let W_{n₁}, W_{n₂} both be bad at (x₀,e₀). There is 𝖼 ∈ R such that |𝒩(e)−𝖼| ≤ 2ε_m for every real e with |e−e₀| ≤ r_* for which there is a real x, |x−x₀| ≤ r_*, such that W_{n₁}, W_{n₂} are both bad at (x,e).

Proof. Let F_i, Λ_i, r₁^{(i)}, n₀^{(i)} be the objects of 13.4 for the centre (x₀+n_iω,e₀), i = 1,2, and B = [−2M,2M]. The intervals n_i+Λ_i are disjoint subsets of B. For e ∈ D(e₀,r″) consider the points z−n_iω, z a zero of F_i(·,e) in D(x₀+n_iω,r₁^{(i)}), i = 1,2. If a disc D(z,t), e^{−γm} ≤ t ≤ r′/16, contains n^{(1)}+n^{(2)} = n ≥ 1 of these points (at most three points are chosen), then by (11.7) and Lemma 13.4 (b), for ζ ∈ D(z,t),

  loss_B(ζ,e) ≥ loss_{Λ₁}(ζ+n₁ω,e)+loss_{Λ₂}(ζ+n₂ω,e)−3K_{4M+1} ≥ n log(1/t)−50M₃.

[If n^{(i)} = 0, use loss_{Λ_i} ≥ −K_{15m}.] So Lemma 12.1 can be applied with the block B. With q = 3, y* = 0, η = max(r′,η_m) it shows n₀^{(1)}+n₀^{(2)} ≤ 2, so n₀^{(1)} = n₀^{(2)} = 1. If Im e > C₁₅η_m, the two zeros have different types: otherwise Lemma 12.1 with q = 2, y* = y_ς(e), η = 4η_m gives y₊(e)−y₋(e) < 8η_m, against Lemma 11.5. So the pairs of Lemma 13.5 for the two centres are (ς,c₁) and (−ς,c₂). For (x,e) as in the lemma, (13.5) and (11.6) give

  |(n₁−n₂)ω−(c₁−c₂)−ς(𝒩(e)−1)| = |(n₁−n₂)ω−(c₁−c₂)−Re ϑ_ς(e)+Re ϑ_{−ς}(e)| ≤ 2ε_m. ∎

## 14. Eigenvectors in boxes

Let κ ∈ (0,c_A/4] be as in 13.4, M a large integer, m = ⌈M^{1/2}⌉, and ε_m, r_* as in 13.5. Let c₇ = log(1+r₀/4), c₆ = min(γ/200,c₇/8). h^{[−M,M]}(x) is the Dirichlet restriction of h_v(x) to ℓ²([−M,M]).

**Lemma 14.1 (trace inequality).** Let T ⊂ [0,1), S ⊂ R, δ′ > 0. Suppose that for every x ∈ T there are e ∈ S and a unit vector ψ supported in [−M,M] with ‖(h_v(x)−e)ψ‖ ≤ δ′/2. Let S_{δ′} be the open δ′-neighbourhood of S. Then |T| ≤ (4/3)(2M+1)ν(S_{δ′}).

Proof. By the spectral theorem ⟨ψ,χ_{S_{δ′}}(h_v(x))ψ⟩ ≥ 1−1/4 for x ∈ T. So 𝗍(x) = Σ_{|n|≤M}⟨δ_n,χ_{S_{δ′}}(h_v(x))δ_n⟩ ≥ 3/4 on T. 𝗍 is a Borel function with ∫₀¹𝗍(x)dx = (2M+1)ν(S_{δ′}). ∎

**Lemma 14.2 (Combes–Thomas).** If e is real, dist(e,Σ) > r₀, then |⟨δ_n,(h_v(x)−e)^{−1}δ_k⟩| ≤ (2/r₀)e^{−c₇|n−k|}.

Proof. Conjugation of h_v(x) with e^{±c₇n} changes it by an operator of norm ≤ 2(e^{c₇}−1) = r₀/2. ∎

By an *eigenpair* (e,ψ) of a box we mean e ∈ R and a real ψ with ‖ψ‖ = 1, h^{[−M,M]}(x)ψ = eψ; ψ is extended by 0 to Z. We call it *relevant* if |ψ(0)| ≥ e^{−c₆M}. Let Exc be the set of all x ∈ [0,1) for which there are a relevant eigenpair (e,ψ) of h^{[−M,M]}(x) and integers |n₁| ≤ M/2, |n₂| ≤ M−m, |n₁−n₂| > M/16 such that W_{n₁} and W_{n₂} are both bad at (x,e).

**Lemma 14.3.** Let M ≥ C(κ).
(i) If (e,ψ) is a relevant eigenpair of h^{[−M,M]}(x), then dist(e,Σ) ≤ r₀, and some window W_n with |n| ≤ M/2 is bad at (x,e).
(ii) If moreover x ∉ Exc+Z, then |ψ(n)| ≤ e^{−γM/10} for 11M/16 ≤ |n| ≤ 13M/16.
(iii) |Exc| ≤ ε_m^{1/2}.

Proof. (i) We have (h_v(x)−e)ψ = ψ(M)δ_{M+1}+ψ(−M)δ_{−M−1}. If dist(e,Σ) > r₀, Lemma 14.2 gives |ψ(0)| ≤ (4/r₀)e^{−c₇M} < e^{−c₆M}. If all W_n with |n| ≤ M/2 are good, we iterate (13.1) with f = 0, starting at 0, ⌊M/(2(m+1))⌋ times and get |ψ(0)| ≤ e^{−γM/4} < e^{−c₆M}.

(ii) Let W_{n₁}, |n₁| ≤ M/2, be bad at (x,e). As x ∉ Exc+Z, all windows W_{n′} with |n′| ≤ M−m, |n′−n₁| > M/16 are good at (x,e). For 11M/16 ≤ |n| ≤ 13M/16 we have |n−n₁| ≥ 3M/16. So starting at n we can iterate (13.1) ⌊M/(9(m+1))⌋ times: |ψ(n)| ≤ e^{−γM/10}.

(iii) Let x ∈ Exc with e, ψ, n₁, n₂ as in the definition, and s₁ = ⌊M/40⌋. By Lemma 13.1 with M′ = M every window W_n ⊂ [−M,M] with |n−n₁| > 2m and |n−n₂| > 2m is good at (x,e). If a point n has |n| ≤ M/10 and distance ≥ s₁ from n₁ and from n₂, then we can iterate (13.1) ⌊(s₁−2m)/(m+1)⌋ times and get |ψ(n)| ≤ e^{−γM/45}. As |ψ(0)| ≥ e^{−c₆M} ≥ e^{−γM/200}, 0 has distance < s₁ from n_i for one i ∈ {1,2}. Let ψ_i = ψ·1_{[n_i−s₁,n_i+s₁]}. The points n_i±s₁, n_i±(s₁+1) have modulus ≤ M/10 and distance ≥ s₁ from n₁ and n₂, because |n₁−n₂| > M/16. So ‖(h_v(x)−e)ψ_i‖ ≤ 4e^{−γM/45}, while ‖ψ_i‖ ≥ |ψ(0)| ≥ e^{−γM/200}. Hence ψ_i/‖ψ_i‖ is a unit vector ψ′ supported in [−M,M] with ‖(h_v(x)−e)ψ′‖ ≤ δ′/2, δ′ = e^{−γM/100}.

For fixed n₁, n₂ let 𝔅 be the set of (x,e), x ∈ [0,1), e ∈ R, dist(e,Σ) ≤ r₀, at which W_{n₁} and W_{n₂} are both bad. A maximal subset of 𝔅 with mutual distances > r_\* (maximum norm) has ≤ Cr_\*^{−2} elements (x₀,e₀), and the squares {|x−x₀| ≤ r_\*, |e−e₀| ≤ r_\*} cover 𝔅. For one such square let S be the set of all e that occur in 𝔅 in this square. By Lemma 13.6, 𝒩(S) lies in an interval of length 4ε_m; as 𝒩 is α-Hölder, 𝒩(S_{δ′}) lies in an interval of length 4ε_m+Cδ′^α ≤ 5ε_m. So ν(S_{δ′}) ≤ 5ε_m. By (i) and Lemma 14.1 the set of the x ∈ Exc that belong to (n₁,n₂) and to this square has measure ≤ 7(2M+1)ε_m. Summing over the squares and over n₁, n₂: |Exc| ≤ CM³r_\*^{−2}ε_m ≤ ε_m^{1/2}, because κ < c_A/2. ∎

## 15. The lengths of the gaps

**Lemma 15.1.** Let F be holomorphic in |Im z| < h_\*, |F| ≤ e^Ξ there, and |F(x\*)| ≥ e^{−Ξ} for a real x\*. Then F has at most C(h_\*)Ξ zeros in [x\*−1/2,x\*+1/2], counted with multiplicity.

Proof. Let x₁,…,x_n be such zeros. The functions b_j(z) = tanh(π(z−x_j)/(4h_\*)) are holomorphic in the strip, |b_j| < 1 there, |b_j| → 1 at the boundary and at infinity. By the maximum principle |F| ≤ e^Ξ∏|b_j|. At x\* this gives e^{−Ξ} ≤ e^Ξtanh(π/(8h_\*))^n. ∎

**Lemma 15.2.** Let ω ∈ DC_♯ and L > 0 on Σ. On every bounded component G of R∖Σ we have 𝒩 ≡ kω mod 1 for exactly one integer k; k ≠ 0, and |G| ≤ Ce^{−c|k|}.

(The label is the gap labelling theorem of Johnson and Moser. The acceleration is not used here.)

Proof. Let g = |G| and let e be the centre of G, so dist(e,Σ) = g/2. Steps (1), (2) hold for every bounded gap and give the label. The estimate of |G| has to be proved for small g only, because R∖Σ has only finitely many components of length ≥ g₀; so from step (3) on we assume g ≤ g₀ with a small constant g₀ > 0. (F1), (F2) are used with 𝖪 = [min Σ,max Σ]×{0}. There L > 0, on Σ by assumption and off Σ because A_e is UH; so L ≥ γ on [min Σ,max Σ] with a constant γ > 0. The constants are chosen in the order γ, C₀, A₀, then C₁₇ in step (5), then g₀. Write ê(β) = (cos β,sin β)^⊤.

*(1) The unstable direction.* For real x let u(x) ∈ R² be a unit vector such that the solution φ of h_v(x)φ = eφ with (φ(0),φ(−1))^⊤ = u(x) is square summable at −∞. As e ∉ Σ, the line Ru(x) exists and is unique; it is spanned by (𝖦_x(0,k),𝖦_x(−1,k))^⊤, 𝖦_x = (h_v(x)−e)^{−1}, for k = 1 or k = 2, so it is real analytic and 1-periodic in x. Hence u(x) = ê(α(x)) with a real analytic function α, α(x+1) = α(x)+πd, d ∈ Z.

*(2) d is the label.* Let f_x: R → R be the continuous increasing function with A_e(x)ê(β) ∈ R_{>0}ê(f_x(β)) and f_x(π/2) = π (note A_e(x)(0,1)^⊤ = (−1,0)^⊤). Then f_x(β+π) = f_x(β)+π, and f_x maps (−π/2,π/2] onto (0,π]. For the solution with φ(0) = 0, φ(1) = 1 the angles β_n = f_{x+nω}(β_{n−1}), β₀ = 0, of (φ(n+1),φ(n)) therefore satisfy: |β_n/π−(number of sign changes in φ(1),…,φ(n+1))| ≤ 2. By Sturm's oscillation theorem this number is, up to an error ≤ 1, the number of eigenvalues > e of the Dirichlet restriction of h_v(x) to [1,n]. So β_n/(πn) → 1−𝒩(e). By the invariance A_e(x)u(x) ∈ Ru(x+ω) we have f_x(α(x)) = α(x+ω)+πj₀ with a constant j₀ ∈ Z. So the orbit that starts at α(x) grows like πn(dω+j₀). Two orbits of the increasing maps f_x, which commute with the translation by π, stay at a bounded distance. Hence 1−𝒩(e) = dω+j₀, and k = −d. As 0 < 𝒩(e) < 1, d ≠ 0; k is unique because ω is irrational.

*(3) Growth.* For the solution φ in (1) let S_n = Σ_{j≤n}φ(j)². The function φ·1_{(−∞,n]} is mapped by h_v(x)−e to −φ(n+1)δ_n+φ(n)δ_{n+1}. So φ(n)²+φ(n+1)² ≥ (g²/4)S_n, and S_{n+1} ≥ (1+g²/4)S_{n−1}. As S₀ ≥ 1, we get for n ≥ 0

  |M_n(x,e)u(x)|² ≥ (g²/5)e^{g²n/10}, in particular |M_n(x,e)u(x)| ≥ g/3.  (15.1)

*(4) |α′| ≤ Cg^{−4}.* We have ∂_βf_x(β) = |A_e(x)ê(β)|^{−2}, because det A_e = 1, and |∂_xf_x| ≤ C. Differentiate f_x(α(x)) = α(x+ω)+πj₀ and iterate: for every n ≥ 1

  |α′(x)| ≤ CΣ_{0≤j<n}|M_j(x−jω,e)u(x−jω)|^{−2}+|M_n(x−nω,e)u(x−nω)|^{−2}max|α′|.

Let n → ∞ and use (15.1): |α′| ≤ CΣ_jg^{−2}e^{−g²j/10} ≤ Cg^{−4}.

*(5) Comparison with the singular direction.* Let n = ⌈C₁₇log(1/g)⌉ and 𝖬(z) = M_n(z−nω,e); it is 1-periodic in z. Let 𝔅 = {x ∈ R : ‖𝖬(x)‖²_{HS} < e^{nγ}}. For x ∉ 𝔅 let s = ‖𝖬(x)‖ ≥ ½e^{nγ/2}, and let ê(β(x)) be a unit vector in the direction of the longer axis of the ellipse 𝖬(x){|u| ≤ 1}. As u(x) is parallel to 𝖬(x)u(x−nω), a vector of length ≥ g/3 whose component orthogonal to ê(β(x)) is ≤ 1/s, we get |β(x)−α(x)| ≤ g mod π, if C₁₇ is large.

By (F2) with H = nγ/2, |𝔅∩[0,1]| ≤ C₀e^{−nγ/(2C₀)} ≤ g⁸ if C₁₇ is large. By (4), α(𝔅∩[0,1]) has measure ≤ ∫_{𝔅∩[0,1]}|α′|dx ≤ Cg⁸g^{−4} < π/2. As 𝔅 is 1-periodic and α(x+1) = α(x)+πd, we can choose φ₀ such that α(x) ∉ φ₀+π/4+(π/2)Z for x ∈ 𝔅.

*(6) Counting.* On [0,1] the function α passes from α(0) to α(0)+πd. So there are points 0 ≤ x₁ < x₂ < … < x_{2|d|} ≤ 1 with α(x_i) = φ₀+π/4+q_iπ/2, where q₁,q₂,… are consecutive integers (in increasing or in decreasing order). These points are not in 𝔅. Let

  F(z) = ê(φ₀+π/2)^⊤𝖬(z)𝖬(z)^⊤ê(φ₀).

For x ∉ 𝔅 we have 𝖬𝖬^⊤ = s²ê(β)ê(β)^⊤+s^{−2}ê(β+π/2)ê(β+π/2)^⊤, so F(x) = ½(s²−s^{−2})sin 2(β(x)−φ₀). At x_i this has the sign (−1)^{q_i}, and |F(x_i)| ≥ ½(s²−s^{−2})cos 2g ≥ 1. So F has at least 2|d|−1 ≥ |d| zeros in a period. As |F| ≤ e^{Cn} in the strip, Lemma 15.1 gives |d| ≤ Cn ≤ C′log(1/g). ∎

**15.3 Notation and a count.** The function 𝒩 is strictly increasing across every point of Σ; so each k ≠ 0 labels at most one bounded gap, which we call G_k; its *order* is |k|. The two unbounded components of R∖Σ are called gaps of order 0. We fix γ₁ ∈ (0,1] such that for all bounded gaps

  |G_k|^α ≤ Ce^{−γ₁|k|}, |G_k| ≤ Ce^{−2γ₁|k|}.  (15.2)

Let k₀ ≥ 1. The values of 𝒩 on two different gaps of order ≤ k₀ differ by at least ck₀^{−1.01}, (15.3)
because for labels k ≠ k′ the difference is ≡ (k−k′)ω or ≡ kω mod 1, and for the two unbounded gaps it is 1. Finally ([V1], (3.10)), for κ ≥ 1 and every interval J ⊂ [0,1], with {·} the fractional part,

  #{k ∈ Z : κ < |k| ≤ 2κ, {kω} ∈ J} ≤ C(κ|J|+κ^{1/101}).  (15.4)

[Let q ≤ κ < q⁺ be consecutive denominators of convergents of ω. From cq^{−1.01} ≤ ‖qω‖_𝕋 < 1/q⁺ we get q ≥ (cκ)^{1/1.01}. For q consecutive integers k the points kω lie within 1/q of q different points of a translate of q^{−1}Z mod 1; so at most q|J|+3 of them lie in J. The set κ < |k| ≤ 2κ is covered by 2κ/q+4 blocks of q consecutive integers, and (2κ/q+4)(q|J|+3) ≤ 6κ|J|+6κ/q+12, κ/q ≤ Cκ^{1/101}.]

## 16. Resonant energies and flatness

Let ω ∈ 𝔄(v₁)∩𝔄(v₂)∩DC_♯. We choose r₀ < r₀⁺ < r₀⁺⁺ admissible for both potentials; the constants α, γ₁, … are taken the same for both. dist(·,∅) = ∞. Let (v,ṽ) be (v₁,v₂) or (v₂,v₁). Quantities that belong to ṽ carry a tilde.

**16.1 The exceptional set.** Let 𝒪₁, 𝒪̃₁ be components of 𝒪, 𝒪̃, E ∈ R and 𝒢 = 𝒪₁∩(E−𝒪̃₁). 𝒪₁∩R and 𝒪̃₁∩R are open intervals, every vertical section of 𝒪₁, 𝒪̃₁ is an interval that is symmetric to R; so 𝒢 has the same properties if it is not empty, and 𝒢 and 𝒢⁺ are connected. If z ∈ 𝒢⁺, then E−z̄ ∈ 𝒪̃₁⁺.

**Definition.** 𝔼(ω) is the set of all E ∈ R for which there are components 𝒪₁, 𝒪̃₁, signs ς, ς̃ ∈ {+1,−1}, μ, β ∈ R and x₀ ∈ 𝒢∩R with dist(x₀,Σ) ≤ r₀/8, dist(E−x₀,Σ̃) ≤ r₀/8 such that

  conj(ϑ̃_ς̃(E−z̄)) = μϑ_ς(z)+β for all z ∈ 𝒢⁺.  (16.1)

**Lemma 16.1.** (a) If (16.1) holds, then μ ≠ 0, and l̃(E−x) = |μ|l(x) for x ∈ 𝒢∩R. In particular Σ and E−Σ̃ coincide in 𝒢∩R. (b) 𝔼(ω) does not change if the two particles are exchanged. (c) Theorem 3(a) is true. In particular 𝔼(ω) is finite. (d) 𝔼(ω) does not depend on the choice of the functions 𝓦, 𝓦̃ in (11.5) and of the admissible radii r₀ < r₀⁺.

Proof. (a) By (11.6) the imaginary parts of the two sides of (16.1) are −ỹ_ς̃(E−z̄), which is ≠ 0 with the sign −ς̃, and μy_ς(z), where y_ς(z) has the sign ς. So μ ≠ 0, and μς has the sign −ς̃. On R, (11.6) gives −ς̃l̃(E−x) = μςl(x). Both l and l̃ vanish exactly on the spectra.
(b) Put z = E−z̄′ in (16.1) and take complex conjugates: conj(ϑ_ς(E−z̄′)) = μ^{−1}ϑ̃_ς̃(z′)−β/μ for z′ ∈ 𝒪̃₁⁺∩(E−𝒪₁).
(c) Let E ∈ 𝔼(ω), J = 𝒢∩R = (j₋,j₊). The point x₁ ∈ Σ that is nearest to x₀ satisfies |x₁−x₀| ≤ r₀/8 and dist(E−x₁,Σ̃) ≤ r₀/4, so x₁ ∈ J, and Σ∩J ≠ ∅. The left end of 𝒪₁∩R is min(Σ∩𝒪₁)−r₀⁺, the left end of E−(𝒪̃₁∩R) is E−max(Σ̃∩𝒪̃₁)−r₀⁺, and j₋ is the larger one of the two. If x ∈ Σ∩J, then x ≥ min(Σ∩𝒪₁), and by (a) E−x ∈ Σ̃∩𝒪̃₁, so x ≥ E−max(Σ̃∩𝒪̃₁). Hence x ≥ j₋+r₀⁺. In the same way x ≤ j₊−r₀⁺. So Σ∩J is compact. Let x be its smallest point and x̃ = E−x ∈ Σ̃. The interval (x−r₀⁺,x) lies in J and contains no point of Σ = E−Σ̃ (in J). So (x−r₀,x)∩Σ = ∅ and (x̃,x̃+r₀)∩Σ̃ = ∅. The largest point x′ of Σ∩J and x̃′ = E−x′ have the properties at the other ends. This is Theorem 3(a). The points x ∈ Σ with (x−r₀,x)∩Σ = ∅ have mutual distances ≥ r₀; so there are only finitely many, and the same holds for x̃.
(d) 𝓦 is unique up to an imaginary constant on each component. Another choice changes ϑ₊ and ϑ₋ by the same real constant, which can be absorbed in β. Now let (r₀,r₀⁺) and (s₀,s₀⁺) be two pairs of radii that are admissible for both potentials. Comparing both with a third pair, we may assume s₀ ≤ r₀ and s₀⁺ ≤ r₀⁺. Where both are defined, the two functions ℓ are equal, because L(e,·) is convex and has the slope 2π on both intervals [y_a,y_b]. So on a component 𝒪₁^s of {dist(e,Σ) < s₀⁺}, contained in the component 𝒪₁ of 𝒪, the functions ϑ_ς defined by the two pairs differ by a real constant that does not depend on ς. If (16.1) holds with (r₀,r₀⁺), then the proof of (c) gives a point x₁ ∈ Σ∩J with E−x₁ ∈ Σ̃, and (16.1) for the components of the smaller sets that contain x₁ and E−x₁ follows by restriction; x₁ satisfies the conditions on x₀. Conversely, let (16.1) hold with (s₀,s₀⁺). The components 𝒪₁^s, 𝒪̃₁^s are contained in components 𝒪₁, 𝒪̃₁ for (r₀,r₀⁺), 𝒢⁺ is connected and both sides of (16.1) are holomorphic functions of z there. So (16.1) holds on the larger set 𝒢⁺ with the same μ and some β, and the conditions on x₀ are weaker. ∎

**16.2 Flatness.**

**Proposition 16.2.** Let δ > 0, B₀ = 1+35/(2α). There is a constant C_F, depending on δ, with the following property. Let |E| ≤ E_max, dist(E,𝔼(ω)) ≥ δ, μ ∈ [−1,1], β ∈ R, ς,ς̃ ∈ {+1,−1}, let 𝒪₁, 𝒪̃₁ be components, 0 < p ≤ 1/2, 0 < ε ≤ 1/2, and

  X = {x ∈ Σ∩𝒪₁ : E−x ∈ 𝒪̃₁, l̃(E−x) ≤ ε, |Re ϑ̃_ς̃(E−x)−β−μRe ϑ_ς(x)| ≤ ε}.

If ν(X) ≥ p, then log(1/ε) ≤ C_F(log(1/p))^{B₀}.

(The proof follows [V1], Proposition 4.1. There α = 1/2 and B₀ = 36.)

**Proof.** In this proof C, c may depend on δ. Put A = log(1/ε), 𝓛 = log(1/p)+log A. We may assume that A ≥ C, so 𝓛 ≥ 1. With a large constant C₂, which is fixed in Step 6, let

  k₁ = ⌈C₂𝓛²⌉, R = (C₂³𝓛⁵)^{−1/(2α)}, n = ⌈A/(2γ₁)⌉.

C and c do not depend on C₂ unless this is said. We show

  A ≤ C(C₂)𝓛^{B₀}.  (16.2)

This implies the claim: if log A ≤ log(1/p), then 𝓛 ≤ 2log(1/p); otherwise A ≤ C(2log A)^{B₀}, so A ≤ C, and log(1/p) ≥ log 2. We may assume A ≥ C₃𝓛² with C₃ large depending on C₂, because otherwise (16.2) holds. In particular n ≥ 4k₁.

*Step 1 (localization).* As l̃ is continuous and vanishes only on Σ̃, l̃(E−x) ≤ ε implies dist(E−x,Σ̃) ≤ r₀/16 if A ≥ C. Cover Σ∩𝒪₁ by C/R intervals of length R/8. For one of them, [x₀−R/16,x₀+R/16], the set X₀ = X∩[x₀−R/16,x₀+R/16] has ν(X₀) ≥ cRp. X₀ is compact: for a limit point x we have dist(E−x,Σ̃) ≤ r₀/16, so E−x ∈ 𝒪̃, and a limit point of the component 𝒪̃₁ that lies in 𝒪̃ lies in 𝒪̃₁. As X₀ ≠ ∅ and R is small, dist(x₀,Σ) ≤ r₀/8 and dist(E−x₀,Σ̃) ≤ r₀/8. So D(x₀,r₀/2) ⊂ 𝒢. Let I₀ = (x₀−2R,x₀+2R) ⊂ 𝒢.

There are two families of gaps: the gaps G_k of Σ, and the sets E−G̃_k, where G̃_k are the gaps of Σ̃. *At most one gap of order ≤ 4k₁ of each family meets I₀.* Indeed 𝒩 and x ↦ 𝒩̃(E−x) vary by at most CR^α on I₀, whereas by (15.3) the values on two different gaps of order ≤ 4k₁ differ by ≥ ck₁^{−1.01}; and R^α = C₂^{−3/2}𝓛^{−5/2} is much smaller than k₁^{−1.01} ≥ c(C₂𝓛²)^{−1.01} if C₂ is large. Let 𝔫′ be the value of 𝒩 on this gap G′ of the first family, and 𝔫″ the value of 𝒩̃ on G̃″, where E−G̃″ is this gap of the second family. If there is no such gap put 𝔫′ = 1/2, resp. 𝔫″ = 1/2 (and G′ = ∅, resp. G̃″ = ∅).

*Step 2 (a holomorphic function that is small on X₀).* For z ∈ 𝒢⁺ (and on 𝒢∩R by continuity) let

  𝗏(z) = w(z)−ℓ̂(z)−iπ(1−𝔫′), 𝗏₂(z) = conj(w̃(E−z̄))−ℓ̂̃(E−z)+iπ(1−𝔫″).

Both are holomorphic, bounded by C and α-Hölder up to R, and by (11.4) on R

  𝗏(x) = l(x)+iπ(𝔫′−𝒩(x)), 𝗏₂(x) = l̃(E−x)+iπ(𝒩̃(E−x)−𝔫″).  (16.3)

As a and ã are real on R, the definition (11.5) gives with μ̂ = ςς̃μ

  G(z) := 2πiς̃(conj(ϑ̃_ς̃(E−z̄))−μϑ_ς(z)−β) = 𝗏₂(z)+μ̂𝗏(z)+c′(z),  (16.4)
  c′(z) = i[π(𝔫″−1)−μ̂π(𝔫′−1)+2πς̃(ã(E−z)−μa(z)−β)].

c′ is holomorphic in 𝒢 and purely imaginary on 𝒢∩R. As X ≠ ∅, |β| ≤ C, so |c′| ≤ C. For x ∈ X we have l(x) = 0, Im conj(ϑ̃_ς̃(E−x)) = −ς̃l̃(E−x)/2π, Im ϑ_ς(x) = 0; hence |G(x)| ≤ 2π·2ε ≤ 13e^{−A}.

*Step 3 (reflection).* For Im z < 0, z ∈ 𝒢, put 𝗏(z) = −conj(𝗏(z̄)), 𝗏₂(z) = −conj(𝗏₂(z̄)). On Σ the function 𝗏 is purely imaginary, so 𝗏 is continuous across Σ. On G′ it is real, so 𝗏 changes sign there and 𝗏² is continuous across G′. On another gap G_k the boundary values are ±l+iπ(𝔫′−𝒩), so 𝗏² has the jump (value from above minus value from below) 4πi(𝔫′−𝒩(x))l(x). In the same way 𝗏₂² is continuous across R except on the sets E−G̃_k with G̃_k ≠ G̃″, where the jump is 4πi(𝒩̃(E−x)−𝔫″)l̃(E−x). Let

  Π = ∏_{ς₁,ς₂=±1}(ς₁𝗏₂+ς₂μ̂𝗏+c′) = c′⁴−2c′²(𝗏₂²+μ²𝗏²)+(𝗏₂²−μ²𝗏²)².

So Π is a polynomial in 𝗏² and 𝗏₂² with holomorphic coefficients. Its boundary value from above satisfies |Π(x+i0)| ≤ C|G(x)| ≤ Ce^{−A} for x ∈ X₀.

*Step 4 (removal of the short gaps).* Let G_k be a gap with |k| > n that meets I₀. It is very short, so it lies in 𝒢. Let j_k be the jump of 𝗏² on G_k, extended by 0. As l is α-Hölder and vanishes at the ends of the gap, j_k is α-Hölder on R with a uniform constant and |j_k| ≤ C|G_k|^α. Hence g_k(z) = (2πi)^{−1}∫j_k(s)(s−z)^{−1}ds, z ∉ R, is continuous up to R from both sides, has the jump j_k, and |g_k| ≤ C|G_k|^α. [Bound: let h′ = |G_k|, x = Re z. If dist(x,G_k) ≥ h′ it is clear. Otherwise write ∫_{|s−x|≤3h′}(j_k(s)−j_k(x))(s−z)^{−1}ds+j_k(x)∫_{|s−x|≤3h′}(s−z)^{−1}ds; the last integral has modulus ≤ π.] By (15.2) Σ|g_k| ≤ Ce^{−γ₁n} ≤ Ce^{−A/2}. Let V be 𝗏² minus the sum of these g_k, and let V₂ be 𝗏₂² minus the analogous sum for the gaps E−G̃_k, |k| > n, that meet I₀. Put

  Π_n = c′⁴−2c′²(V₂+μ²V)+(V₂−μ²V)².

The gaps G′, G̃″ have order ≤ 4k₁ ≤ n. In D(x₀,R)∖R the functions V, V₂ are holomorphic, and their boundary values from above and from below agree at all points of I₀ that are in no gap of order in (4k₁,n] of the two families; the sums converge uniformly. So V, V₂, Π_n extend holomorphically to D(x₀,R) minus the closures of the finitely many gaps of order in (4k₁,n] that meet I₀. Moreover, with a constant B:

  |Π|, |Π_n| ≤ B and |Π−Π_n| ≤ Ce^{−A/2} on D(x₀,R)∖R; |Π_n(x)| ≤ Be^{−A/2} at the points x ∈ X₀ that are in none of these closures.  (16.5)

*Step 5 (barrier).* Let s number the gaps of order k_s ∈ (4k₁,n] of both families that meet I₀, y_s the midpoint of the gap, and η_s = e^{−γ₁k_s}. By (15.2) and since k₁ is large, the closure of the gap lies in the open disc D(y_s,η_s), and η_s ≤ R/100. Let

  Ω = D(x₀,R)∖(X₀∪∪_s closure of D(y_s,η_s)).

Then u = log(|Π_n|/B) ≤ 0 is subharmonic in Ω. Let ν₀ = ν|_{X₀}/ν(X₀), P(z) = ∫log|z−t|^{−1}dν₀(t). As ν₀(I) ≤ C|I|^α/ν(X₀) for intervals I, P is continuous on C and P ≤ Λ := α^{−1}log(1/ν(X₀))+C. Put

  p_s(z) = log(8R/|z−y_s|)/log(8R/η_s), Φ = P−log(16/(15R))−ΛΣ_sp_s.

Φ is harmonic in Ω. In D(x₀,R) all p_s > 0, because |z−y_s| ≤ 4R. On the boundary of Ω:
- if |z−x₀| = R, then |z−t| ≥ 15R/16 on X₀, so Φ ≤ 0;
- if z lies in the closure of some D(y_s,η_s), then p_s(z) ≥ 1 and Φ ≤ P−Λ ≤ 0;
- at the other points of X₀, Φ ≤ Λ, and limsup u ≤ −A/2 by (16.5).

So limsup(u+(A/(2Λ))Φ) ≤ 0 at every boundary point, and by the maximum principle

  log(|Π_n|/B) ≤ −(A/(2Λ))Φ in Ω.  (16.6)

*Step 6 (Π is small above X₀).* Let D₁ = D(x₀+iR/8,R/64). For z ∈ D₁, t ∈ X₀ we have |z−t| ≤ 13R/64, so P−log(16/(15R)) ≥ log(64·15/(13·16)) > 1.5. Next |z−y_s| ≥ 7R/64, and log(8R/η_s) ≥ γ₁k_s/2 because log(1/R) = (3log C₂+5log 𝓛)/(2α) ≤ γ₁k₁ for C₂ large; so p_s(z) ≤ 10/(γ₁k_s). The labels of the gaps that meet I₀ satisfy {kω} ∈ 𝒩(I₀), resp. {kω} ∈ 𝒩̃(E−I₀), intervals of length ≤ CR^α. By (15.4) on the dyadic blocks from 4k₁ to n,

  Σ_s1/k_s ≤ C(R^αlog n+k₁^{−100/101}).

Here log n ≤ C𝓛, Λ ≤ α^{−1}log(1/(cRp))+C ≤ C(1+log C₂)𝓛. Hence ΛΣ_sp_s ≤ C(1+log C₂)𝓛(C₂^{−3/2}𝓛^{−3/2}+C₂^{−100/101}𝓛^{−200/101}) ≤ 1/2 on D₁ if C₂ is large enough. Now C₂ is fixed, and constants may depend on it. Thus Φ ≥ 1 on D₁, D₁ ⊂ Ω, and by (16.6), (16.5)

  |Π| ≤ Be^{−A/(2Λ)}+Ce^{−A/2} ≤ Ce^{−cA/𝓛} on D₁.

*Step 7 (one factor is small high above the axis).* At each point of D₁ one of the four factors of Π is ≤ Ce^{−cA/(4𝓛)}. So for one choice of signs Q = ς₁𝗏₂+ς₂μ̂𝗏+c′ satisfies |Q| ≤ Ce^{−cA/𝓛} on a subset of D₁ of area ≥ |D₁|/4. Q is holomorphic in 𝒢⁺ ⊃ D(x₀,r₀/2)⁺, and |Q| ≤ B₁ there. In D(x₀,r₀/2)⁺ the function 𝒱 = log(B₁/|Q|) ≥ 0 is superharmonic (or Q ≡ 0, which Step 8 excludes). For z ∈ D₁ the disc D(z,R/32) contains D₁ and lies in the upper half-plane, so 𝒱(z) ≥ (1/4)·(mean of 𝒱 over D₁) ≥ cA/𝓛; here A/𝓛 ≥ C₃𝓛 is large.

Let D^{(j)} = D(x₀+i2^jR/8,2^jR/64), so D^{(0)} = D₁, and let J be such that Y = 2^JR/8 ∈ [r₀/16,r₀/8). If z ∈ D^{(j+1)}, j < J, then the disc of centre z and radius 11·2^jR/64 contains D^{(j)} and lies in the upper half-plane (Im z ≥ 14·2^jR/64) and in D(x₀,2Y) ⊂ D(x₀,r₀/2); hence inf_{D^{(j+1)}}𝒱 ≥ 121^{−1}inf_{D^{(j)}}𝒱. As 121^{−J} ≥ cR⁷ (log₂121 < 7), we get

  |Q| ≤ B₁exp(−cR⁷A/𝓛) on D(x₀+iY,Y/8), Y ∈ [r₀/16,r₀/8).  (16.7)

*Step 8 (Q is not small there).* Consider the set 𝒦 of all parameters (E,μ,β,𝔫′,𝔫″,ς,ς̃,ς₁,ς₂,𝒪₁,𝒪̃₁,x₀,Y) with |E| ≤ E_max, dist(E,𝔼(ω)) ≥ δ, |μ| ≤ 1, |β| ≤ C, 𝔫′,𝔫″ ∈ [0,1], Y ∈ [r₀/16,r₀/8], x₀ ∈ 𝒪₁∩R, E−x₀ ∈ 𝒪̃₁, dist(x₀,Σ) ≤ r₀/8, dist(E−x₀,Σ̃) ≤ r₀/8. It is compact (as in Step 1, limit points of 𝒪₁ at distance ≤ r₀/8 from Σ lie in 𝒪₁), and sup{|Q(z)| : |z−x₀−iY| ≤ Y/16} is a continuous function on it. Suppose that it is 0 for some parameters. Then Q ≡ 0 on 𝒢⁺, because 𝒢⁺ is connected. As in (16.4), for all signs κ, κ̃ and real β* we have

  2πiκ̃(conj(ϑ̃_κ̃(E−z̄))−μϑ_κ(z)−β*) = 𝗏₂+κκ̃μ𝗏+i[2πκ̃(ã(E−z)−μa(z))+const],

where the constant is real and takes every real value if β* varies. For κ̃ = ς₁ς̃, κ = ς₂ς we have κκ̃μ = ς₁ς₂μ̂, and the right side is equal to ς₁Q ≡ 0 for a suitable β*. This is (16.1), so E ∈ 𝔼(ω), a contradiction. So the function is positive on 𝒦, and by compactness it is ≥ c > 0. With (16.7), c ≤ B₁exp(−cR⁷A/𝓛), so A ≤ C𝓛R^{−7} = C𝓛(C₂³𝓛⁵)^{7/(2α)}, which is (16.2). ∎

## 17. The large deviation estimate, and the proof of Theorem 2

**Proposition 17.1.** Let ω ∈ 𝔄(v₁)∩𝔄(v₂)∩DC_♯, δ > 0, and 𝓔(ω) = {E : |E| ≤ E_max, dist(E,𝔼(ω)) ≥ δ/2}. Then (LD) holds for (ω,𝓔(ω)) with the constants γ_{LD} = c₆/2, σ₀ = c_A/(8B₀) and some M_*.

(α, γ, c_A, c₆, … are the constants of Sections 11–16; we take the smaller one if they are different for v₁ and v₂.)

**Proof.** Let κ = c_A/(4B₀), so κ ≤ c_A/4. Let M be large, m = ⌈M^{1/2}⌉, M₅ = ⌊M/2⌋, E ∈ 𝓔(ω), θ, e ∈ R² with ¼ ≤ max|e_i| ≤ 4. By Lemma 16.1 (b) the assumptions are symmetric in the two particles; so let |e₁| ≥ |e₂|. Put μ = e₂/e₁ ∈ [−1,1], x_i = θ_i+te_i, and H₀ = H_{ω,θ+te,0,0} = h₁(x₁)⊗1+1⊗h₂(x₂), h_i = h_{v_i}. Σ_i, ν_i, l_i, ϑ^{(i)}_ς, Exc_i, … belong to the particle i. For given t let (E_j,ψ_j), 1 ≤ j ≤ 2M+1, be an orthonormal basis of eigenpairs of the box h₁^{[−M,M]}(x₁), and 𝖩′ the set of j for which (E_j,ψ_j) is relevant, |ψ_j(0)| ≥ e^{−c₆M}.

*Step 1 (good t).* Suppose that x₁ ∉ Exc₁+Z, and that for every j ∈ 𝖩′ either dist(E−E_j,Σ₂) > r₀, or all windows W_n, |n| ≤ M₅, of particle 2 are good at (x₂,E−E_j). We construct a function g as in (LD).

For j ∈ 𝖩′ there is a real g_j on Z with

  supp g_j ⊂ [−M₅,M₅], ‖(h₂(x₂)−(E−E_j))g_j−δ₀‖ ≤ e^{−2c₆M}, ‖g_j‖ ≤ e^{5m^{1/2}}.

[In the second case this is Lemma 13.3. In the first case let g_j be the restriction of (h₂(x₂)−(E−E_j))^{−1}δ₀ to [−M₅,M₅] and use Lemma 14.2: the error is ≤ (8/r₀)e^{−c₇M₅}.] Let χ₁ be the indicator function of {|n| ≤ 3M/4} and

  g = Σ_{j∈𝖩′}ψ_j(0)(χ₁ψ_j)⊗g_j.

Then supp g ⊂ Q_M(0) and ‖g‖ ≤ (2M+1)^{1/2}e^{5m^{1/2}} ≤ ¼e^{M^{0.95}}. By Lemma 14.3 (ii), ‖(h₁(x₁)−E_j)χ₁ψ_j‖ ≤ 4e^{−γM/10}. So up to an error ≤ (2M+1)(4e^{−γM/10+5m^{1/2}}+e^{−2c₆M}) the function (H₀−E)g is equal to Σ_{j∈𝖩′}ψ_j(0)χ₁ψ_j⊗δ₀. As Σ_jψ_j(0)ψ_j = δ₀ on [−M,M], this sum differs from δ₀⊗δ₀ by at most (Σ_{j∉𝖩′}|ψ_j(0)|²)^{1/2} ≤ (2M+1)^{1/2}e^{−c₆M}. Hence ‖(H₀−E)g−δ₀‖ ≤ e^{−c₆M/2}.

*Step 2 (exceptional phases of particle 1).* The interval {θ₁+te₁ : 0 ≤ t ≤ 1} has length |e₁| ∈ [1/4,4], so |{t ∈ [0,1] : x₁ ∈ Exc₁+Z}| ≤ 5|Exc₁| ≤ 5ε_m^{1/2} = 5exp(−½m^{c_A/2}) ≤ ½e^{−M^{σ₀}} by Lemma 14.3 (iii), since σ₀ < c_A/4.

*Step 3 (double resonances).* Let T′ be the set of all t ∈ [0,1] with x₁ ∉ Exc₁+Z that do not satisfy the assumption of Step 1. We have to show |T′| ≤ ½e^{−M^{σ₀}}. Suppose that this is false.

For t ∈ T′ there are j ∈ 𝖩′ and n₂, |n₂| ≤ M₅, such that dist(E−E_j,Σ₂) ≤ r₀ and the window W_{n₂} of particle 2 is bad at (x₂,E−E_j). By Lemma 14.3 (i), dist(E_j,Σ₁) ≤ r₀, and there is n₁, |n₁| ≤ M/2, such that W_{n₁} of particle 1 is bad at (x₁,E_j). Put e(t) = E_j for this j. So for integers k₁, k₂ with x_i+n_iω−k_i ∈ [0,1):

  W₀ of particle 1 is bad at (x₁+n₁ω−k₁,e(t)), W₀ of particle 2 is bad at (x₂+n₂ω−k₂,E−e(t)).

As in the proof of Lemma 14.3, for i = 1,2 the set of all (θ′,e′), θ′ ∈ [0,1), e′ ∈ R, dist(e′,Σ_i) ≤ r₀, at which W₀ of particle i is bad is covered by ≤ Cr_\*^{−2} squares of radius r_\* whose centres are in this set. To each centre there belong a component of 𝒪_i and at most two pairs (ς,c) from Lemma 13.5. For given n_i at most 6 integers k_i occur. So T′ is the union of ≤ CM²r_\*^{−4} classes on which n₁, n₂, k₁, k₂, the two squares and the two pairs, (ς,c₁) for particle 1 and (ς̃,c₂) for particle 2, are fixed. Let T″ be a class with |T″| ≥ cM^{−2}r_\*⁴e^{−M^{σ₀}}, and 𝒪₁, 𝒪̃₁ the two components. By (13.5), for t ∈ T″,

  |x₁+n₁ω−k₁−c₁−Re ϑ^{(1)}_ς(e(t))| ≤ ε_m, |x₂+n₂ω−k₂−c₂−Re ϑ^{(2)}_ς̃(E−e(t))| ≤ ε_m, l₂(E−e(t)) ≤ 2πε_m.

As x₂−μx₁ = θ₂−μθ₁ does not depend on t, there is a real number β, constant on T″, with

  |Re ϑ^{(2)}_ς̃(E−e(t))−β−μRe ϑ^{(1)}_ς(e(t))| ≤ 2ε_m for t ∈ T″.  (17.1)

*Step 4 (many energies).* Let S = {e(t) : t ∈ T″}, δ′ = e^{−γM/20}. For t ∈ T″ the unit vector χ₁ψ_j/‖χ₁ψ_j‖ (with the j of e(t)) satisfies ‖(h₁(x₁)−e(t))·‖ ≤ 4e^{−γM/10}e^{c₆M} ≤ δ′/2, because ‖χ₁ψ_j‖ ≥ |ψ_j(0)|. The set T = {x₁ mod 1 : t ∈ T″} has measure ≥ |e₁||T″|/5 ≥ |T″|/20. So by Lemma 14.1

  ν₁(S_{δ′}) ≥ 3|T|/(4(2M+1)) ≥ p := c′M^{−3}r_*⁴e^{−M^{σ₀}}.

Let x ∈ S_{δ′}∩Σ₁, |x−e(t)| < δ′, t ∈ T″. As dist(e(t),Σ₁) ≤ r₀ and dist(E−e(t),Σ₂) ≤ r₀, we have x ∈ 𝒪₁ and E−x ∈ 𝒪̃₁. The functions l₂, Re ϑ^{(i)}_ς are α-Hölder, and Cδ′^α ≤ ε_m. So x belongs to the set X of Proposition 16.2 for (v,ṽ) = (v₁,v₂) and ε = 8ε_m. Hence ν₁(X) ≥ p, and Proposition 16.2 (with δ/2) gives

  log(1/(8ε_m)) ≤ C_F(log(1/p))^{B₀}.

Now log(1/(8ε_m)) ≥ ½m^{c_A/2} ≥ ½M^{c_A/4}, while log(1/p) ≤ C+3log M+4C₁₆m^κ+M^{σ₀} ≤ CM^{σ₀}, because m^κ ≤ 2M^{κ/2} = 2M^{σ₀}. As σ₀B₀ = c_A/8, this is false for M large. ∎

**Proof of Theorem 2.** Let Ω₀ = 𝔄(v₁)∩𝔄(v₂)∩DC_♯ ⊂ DC_*. By Proposition 17.1 the hypothesis of Theorem R holds with 𝓔(ω) = {E : |E| ≤ E_max, dist(E,𝔼(ω)) ≥ δ/2}. Its interior contains all E with |E| < E_max and dist(E,𝔼(ω)) > δ. For |E| ≥ E_max see the end of Section 10. ∎

## 18. Proof of Theorem 3(b), of the corollaries and of Proposition 6

**18.1 Theorem 3(b).** Let r₀ be admissible for v₁ and v₂ and larger than all bounded gaps of Σ₁ = Σ_ω(v₁) and Σ₂ = Σ_ω(v₂). By Lemma 16.1 (d) we can use this r₀ in the definition of 𝔼(ω). Then 𝒪, 𝒪̃ are connected. Let E ∈ 𝔼(ω), (v,ṽ) = (v₁,v₂), and take (16.1), J = 𝒢∩R. A point x ∈ Σ with (x−r₀,x)∩Σ = ∅ is min Σ, a point x with (x,x+r₀)∩Σ = ∅ is max Σ. So by the proof of Lemma 16.1 (c), J contains (min Σ−r₀⁺,max Σ+r₀⁺), and Σ = E−Σ̃. By (11.6) the real part of (16.1) is

  ς̃(𝒩̃(E−x)−1)/2+ã(E−x) = μς(𝒩(x)−1)/2+μa(x)+β, x ∈ J.  (18.1)

For x < min Σ we have 𝒩(x) = 0 and 𝒩̃(E−x) = 1. So the real analytic function ã(E−x)−μa(x) is constant on the part of J left of Σ, hence on J. Therefore ς̃(𝒩̃(E−x)−1)−μς(𝒩(x)−1) is constant on J. It is μς left of Σ and −ς̃ right of Σ. So μς = −ς̃, and 𝒩̃(E−x) = 1−𝒩(x) on J. This means that ν̃ is the image of ν under s ↦ E−s.

Let v̂ = v−∫v and ĥ = h_v−∫v. As ∫P(s)dν(s) = ∫₀¹⟨δ₀,P(h_v(x))δ₀⟩dx for polynomials P,

  ∫s dν = ∫v, ∫(s−∫v)²dν = 2+∫v̂², ∫(s−∫v)³dν = ∫v̂³.

[⟨δ₀,ĥ(x)³δ₀⟩ = v̂(x)³+Σ_±(2v̂(x)+v̂(x±ω)), and ∫v̂ = 0.] Comparing the measures ν and ν̃ we get E = ∫v₁+∫v₂, ∫v̂₁² = ∫v̂₂², ∫v̂₁³ = −∫v̂₂³. ∎

**18.2 A criterion.** Let ω be irrational, v real analytic, r > 0, 0 < y_a < y_b < h_*. Suppose that for all e ∈ C with dist(e,Σ) ≤ r the function L(e,·) has slope 2π on [y_a,y_b], and L(E,y_a) > 2πy_a for all E ∈ Σ. Then ω ∈ 𝔄(v), and r is an admissible radius.
Proof. Let E ∈ Σ. By convexity the slope of L(E,·) on [0,y_a] is ≤ 2π, so L(E) ≥ L(E,y_a)−2πy_a > 0. As E ∈ Σ, the slope to the right of 0 is ≥ 2π (see the end of 11.1; that argument uses only (Q6) and holds for every irrational ω). So it is 2π. ∎

**18.3 Corollary 4.** (That small analytic perturbations of the supercritical almost Mathieu potential have L > 0 and acceleration one on the spectrum is due to Avila: arXiv:0905.3902v1, "Example Theorem" in the introduction, and the lemma in its proof at the end of Appendix A. His theorem fixes the frequency first. New here are the uniformity in ω and the radius that is larger than all gaps.) Let λ_min, λ_max be the smaller and the larger one of λ₁, λ₂; let R₀ = 6λ_max+11, y_a > 0 with λ_mine^{2πy_a} = 2(λ_max+R₀+4), h₁ > y_a+1 with e^{−2πh₁} ≤ (log λ_min)/8, and 0 < η₁ ≤ min(1/4,(log λ_min)/8). Let v = 2λcos2πx+f, λ ∈ {λ₁,λ₂}, |f| ≤ η₁ on |Im z| < h₁, and e ∈ C, |e| ≤ R₀. For y_a ≤ y < h₁ the number T = e−v(x+iy) satisfies

  |T| ≥ λe^{2πy}−λ−R₀−1 ≥ ½λe^{2πy}+3.

So A_e(x+iy) maps the cone {(a,b) : |b| ≤ |a|} into {|b| ≤ ½|a|} and increases |a| there by a factor ≥ |T|−1 ≥ 2. Hence A_e(·+iy) is UH, L(e,·) is affine on [y_a,h₁), and L(e,y) = ∫₀¹log|T(x)−τ(x)|dx, where τ = b/a on the invariant direction; from τ(x) = (T(x−ω)−τ(x−ω))^{−1} and |τ| ≤ 1 we get |τ| ≤ (min_x|T(x)|−1)^{−1}. Now ∫₀¹log|e−2λcos2π(x+iy)|dx = log λ+2πy for y_a ≤ y < h₁: the integrand is log(λe^{2πy})+log|1+s(e^{2πix})|, where s(ζ) = λ^{−1}e^{−2πy}ζ(λe^{−2πy}ζ−e) is a polynomial in ζ with s(0) = 0 and |s| < 1 for |ζ| ≤ 1. The changes caused by f and τ are ≤ 2(η₁+|τ|)/|T| ≤ η₁+e^{−2πy}, because |T| ≥ ½λe^{2πy} and |T| ≥ λ_max+R₀+7 ≥ 25. So

  |L(e,y)−log λ−2πy| ≤ η₁+e^{−2πy} for |e| ≤ R₀, y_a ≤ y < h₁.  (18.2)

The slope of L(e,·) on [y_a,h₁) is a multiple of 2π. By (18.2) at the ends of an interval of length 1 it is 2π. Thus L(e,y)−2πy does not depend on y ∈ [y_a,h₁), and with y → h₁ (18.2) gives L(e,y)−2πy ≥ (3/4)log λ. As |e| ≤ 2λ+2+η₁ on Σ, the criterion 18.2 applies with every r ≤ 4λ_max+8. So 𝔄(v) = R∖Q. The number r₀ = 4λ_max+7 is an admissible radius that is larger than the diameter 4+4λ+2η₁ of an interval that contains Σ. So Theorem 3(b) applies to v₁, v₂ for every ω ∈ DC_♯. ∎

*Example.* For v̂ = 2λ(cos2πx+εcos4πx): ∫v̂³ = 8λ³·3ε∫cos²2πx cos4πx dx = 6λ³ε. As ∫v̂₁³ = −∫v̂₂³ is false for v₁ = v₂ = v̂ and ε ≠ 0, 𝔼(ω) = ∅ for every ω ∈ DC_♯ if |ε| is so small that Corollary 4 applies.

**18.4 Corollary 5.** Let v₀ be as in the corollary and 𝖱 = [min v₀,max v₀]. v₀ is not constant. For E′ ∈ 𝖱 the function v₀−E′ has exactly two zeros in a period, counted with multiplicity: it has a zero of even order or changes its sign, and the number of sign changes in a period is even.

(i) *There is h₂ ∈ (0,h_\*) such that v₀(z) ≠ E′ for E′ ∈ 𝖱, 0 < |Im z| ≤ h₂.* Otherwise there are E_j′ ∈ 𝖱 and z_j with v₀(z_j) = E_j′, 0 ≠ Im z_j → 0, and we may assume z_j → x₀ ∈ R, E_j′ → E₀′ = v₀(x₀). Since z̄_j is a zero of v₀−E_j′ too, x₀ is a zero of v₀−E₀′ of order ≥ 2, hence of order 2, and there is no other zero in the period. So the real zeros of v₀−E_j′, two in a period, converge to x₀ mod 1 as well. Then v₀−E_j′ has at least four zeros near x₀ (mod 1), against Hurwitz's theorem.

(ii) Let G(E′,y) = ∫₀¹log|v₀(x+iy)−E′|dx. By Jensen's formula in the strip (argument principle) G(E′,·) is even, and at a height y without zeros its slope is π times the number of zeros in |Im z| < y (mod 1). By (i) and Hurwitz's theorem there are c₁ > 0, c′ > 0 such that for all real E′ with dist(E′,𝖱) ≤ c₁ and h₂/2 ≤ |Im z| ≤ h₂ we have |v₀(z)−E′| ≥ c′, and the slope of G(E′,·) on [h₂/2,h₂] is 2π.

(iii) Let λ be large, v = λv₀, E = λE′ ∈ Σ_ω(v), so dist(E′,𝖱) ≤ 2/λ. For complex e with |e−E| ≤ 5 and h₂/2 ≤ y ≤ h₂ we have |e−v(x+iy)| ≥ c′λ−5 ≥ 3. As in 18.3, A_e(·+iy) is UH, L(e,·) is affine on [h₂/2,h₂], and L(e,y) = log λ+G(E′,y)+O(1/λ), uniformly in ω. So the slope of L(e,·) there is 2π if λ is large, and L(E,h₂/2)−πh₂ ≥ log λ−C > 0. By 18.2 (with r = 5), ω ∈ 𝔄(v) for every irrational ω, and 5 is an admissible radius for v.

(iv) *All bounded gaps of Σ_ω(λv₀) are shorter than 4.* Let e be the centre of a bounded gap (a,b), so (b−a)/2 = dist(e,Σ). If e = λv₀(x) for a real x, then ‖(h_v(x)−e)δ₀‖ = √2, so dist(e,Σ) ≤ √2. If e > λmax v₀, then b ∈ Σ ⊂ [λmin v₀−2,λmax v₀+2] gives b−e < 2, and similarly e−a < 2 if e < λmin v₀.

So Theorem 3(b) with r₀ = 5 applies to v_i = λ_iv₀^{(i)} for every ω ∈ DC_♯. If v_i = λ_iv₀ with the same v₀ and λ₁ ≠ λ₂, then ∫v̂₁² ≠ ∫v̂₂², because v₀ is not constant; if λ₁ = λ₂ and ∫v̂₀³ ≠ 0, then ∫v̂₁³ ≠ −∫v̂₂³. ∎

**18.5 Proposition 6.** Suppose ω ∈ 𝔄(v), v_j → v uniformly on |Im z| < h, and ω ∉ 𝔄(v_j) for all j. Then there are E_j ∈ Σ_ω(v_j) for which L_{v_j}(E_j) = 0 or the acceleration is not 1. We may assume E_j → E; then E ∈ Σ_ω(v), because the spectra converge in the Hausdorff distance. By (Q6) L_{v_j}(E_j,y) → L_v(E,y) for all |y| < h. So L_{v_j}(E_j) > 0 for large j, and by (∗) in 11.2 the slope of L_{v_j}(E_j,·) is 2π on some interval in (0,h), if j is large. By convexity the acceleration at E_j is ≤ 1, and it is ≥ 1 because E_j ∈ Σ_ω(v_j) and L_{v_j}(E_j) > 0. This is a contradiction. ∎

## 19. Comments

**19.1 Resonant energies exist.** *If v₁ = v₂ = v and v(x+1/2) = −v(x), then 0 ∈ 𝔼(ω).* Indeed A_{−e}(z) = −𝖣A_e(z+1/2)𝖣^{−1} with 𝖣 = diag(1,−1), so L(−e,y) = L(e,y), Σ = −Σ, ν is symmetric about 0, and conj(w(−z̄)) = w(z)−iπ for Im z > 0. If 𝒪₁ is a component of 𝒪, take 𝒪̃₁ = −𝒪₁. Then ℓ̂̃(−z) = ℓ̂(z), and ã(−z)−a(z) is a real constant. So for E = 0 the relation (16.1) holds with ς̃ = −ς, μ = 1. (For v = 2λcos2πx this is the energy E = 0 that is excluded in [V1] and in Theorem 1.) So in the class of all v ∈ 𝔄 the set 𝔼(ω) cannot be removed from this method; for given v the relation (16.1) is exceptional. (See Theorem 3(c) for the complete answer: the exceptional case is v₂(x) = c₀−v₁(±x+c), and there the exclusion of c₀ is necessary.)

**19.2 What is not proved here.** (a) Localization near the energies in 𝔼(ω). (b) Potentials for which the acceleration is ≥ 2 on a part of the spectrum. The two-particle part (Part I), the mass lemma (Section 12), the cluster functions (13.4) and the gap estimate (Section 15) do not need acceleration one, or need only obvious changes: if the acceleration is ≤ J, a cluster function has at most 2J zeros, and the imaginary part of each zero is close to a break point of L(e,·). What is missing is a substitute for (11.6), i.e. a description of the phases of bad windows on the spectrum by functions with a rigid relation to 𝒩. If several break points lie in (0,h_*), the corresponding functions ϑ can have branch points in the upper half-plane. For ν-almost every energy E of acceleration k there are exactly 2k phases θ_j mod Zω+Z at which E is a generalized eigenvalue, and ‖θ_i−θ_j−nω‖_𝕋 ≥ c_E(1+|n|)^{−b_E} for i ≠ j (L. Ge, S. Jitomirskaya, *Supercritical Anderson localization for Diophantine frequencies*, arXiv:2612.25132v1, 15 Dec 2026, Theorem 1.2). The present method would need a quantitative form: such a separation at scale M for all E outside a set of ν-measure ≤ exp(−M^c). (c) The size of ε₀(ω) is not estimated (the constant C_F of Proposition 16.2 comes from a compactness argument and is not effective), and nothing is said about fixed ω ∈ 𝔄; the results hold for a.e. ω.

**19.3 What is due to others.** The global theory of the Lyapunov exponent is due to A. Avila (Q6). The class of type I operators and its stability are due to L. Ge, S. Jitomirskaya, J. You, *Kotani theory, Puig's argument, and stability of the Ten Martini Problem*, arXiv:2308.09321v1 (18 Aug 2023) [GJY], Definitions 1.1, 1.2, Corollary 4.1; they give the supercritical generalized Harper model and a model of Ganeshan, Pixley and Das Sarma as further examples (Examples 1.2, 1.3), so Theorem 2 applies to these potentials too, where L > 0 on the spectrum. The large deviation estimates and the sharp upper bounds of Section 3 are due to M. Goldstein and W. Schlag; counting zeros of transfer matrices with Jensen's formula is also their method. The scheme of the two-particle part goes back to J. Bourgain, M. Goldstein and W. Schlag, and for interacting particles to J. Bourgain and I. Kachkovskiy; see [V1], where the changes that make a small interaction of infinite range possible are explained. R. Han and W. Schlag, arXiv:2212.05988v2 (4 Jan 2023), express the acceleration by the number of zeros of Dirichlet determinants in an annulus, also at break points away from the real axis (Theorem 4.1, Remark 4.2), and by the Riesz mass of n^{−1}log‖M_n‖ (Theorem 5.1), and prove one-particle localization at acceleration one for even potentials (Theorem 1.6). L. Ge and S. Jitomirskaya, arXiv:2407.08866v3 (29 Nov 2026), prove for supercritical type I energies a correspondence between the rotation numbers of the dual centre and 𝒩 (Theorem 1.5) and 1/2-Hölder continuity of 𝒩 (Theorem 1.3). Simultaneously with this text, D. Fan, X. Li and Q. Zhou, arXiv:2612.44182v1 (28 Dec 2026), proved for Diophantine frequencies near such energies that −log|G_k|/|k| → L(E) (Theorem 1.4), which is sharper than Lemma 15.2 when the acceleration is one, and a quantization of the phases by 𝒩 (Theorem 1.7), which is the infinite-volume form of (11.6) and (13.5). As far as I know, the following is new: Theorem R; the mass lemma 12.1 for several blocks at a common height, with the finite-volume phase formula up to exp(−M^c) (Lemmas 13.5, 13.6); the flatness statement (Proposition 16.2) outside the almost Mathieu case; and the results of Section 2.
