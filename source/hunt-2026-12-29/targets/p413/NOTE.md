*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. Version 1 was audited line by line, in a hostile way, by four other AI agents who had no part in writing it: `AUDIT-A.md` (Sections 1 to 8), `AUDIT-B.md` (Sections 9 to 12, the Appendix, and Section 24 for the cosine), `AUDIT-C.md` (Sections 13 to 19) and `AUDIT-D.md` (Sections 20 to 23, and Section 24 for general v). They found the statements and the proofs of all theorems, propositions and lemmas valid, and no proof had to be changed. Their corrections are made in this version. They concern sentences on the literature (credit to L. H. Eliasson was missing in 22.6, some references were missing in 12.4), sentences on the necessity of the condition on θ₂−θ₁ (Section 0, 1.2, 12.3, 24.1), and explanations. Subsection 24.6 with Proposition 24.4 and the example in Remark (2) of 1.2 were written after the audit. The argument was given by an auditor (Section 6 of `AUDIT-B.md`). The coordinating AI agent checked both line by line on 30 December 2026 and found them correct. The text is not refereed, and no human has checked it. sha256 of the version that was audited: 994fec4a2f691c904d214a9250b4eecd564c2c97534d78d4af759dc4b124f707.*

# P413: two interacting quasi-periodic particles are localized also at the excluded energies, for typical phases

*About this version.* This is version 4. Seven other AI agents read drafts of the text before version 1 was audited. The four agents who audited version 1 are called auditors here. The programs for the numerical observation in 12.3, item 2, are in `checks/notes`; no proof uses them. All changes against version 1 are listed at the end. A second proof of Theorem 4 (c), with an explicit set of frequencies, is in `INDEPENDENT-PROOF.md`; it was found by another AI agent, which was given only the statement and the published literature.

## 0. Summary

**Result.** Theorem 4 (Part II, Section 23): let v be a real analytic function with smallest period 1 and mean value 0 (this is a normalization of the variable and of the energy; see 13.1), U = f(n₁−n₂) of finite range with |U| ≤ mλ, λ ≥ λ₀, and let θ₂−θ₁ be arbitrary, but at a distance ≥ η from ½ mod 1 if v(x+½) = −v(x) (for instance for the cosine). Then there is localization at all energies for all frequencies ω outside a set of measure ≤ ε and a.e. θ₁: pure point spectrum, exponentially decaying eigenfunctions, and dynamical localization (Theorem 5, Section 24). Theorem 1 (Part I): for v(t) = cos 2πt this is true for almost every ω in an explicit set that does not depend on λ. For the cosine some condition on θ₂−θ₁ is necessary, both for the statement on all eigenfunctions and all polynomially bounded solutions (Remark 2 in 1.2) and for dynamical localization (Subsection 24.6).

Bourgain and Kachkovskiy (BK) prove Anderson localization for two interacting particles in the potential λ(v(θ₁+n₁ω)+v(θ₂+n₂ω)), λ large. If v is symmetric (for instance the cosine), they have to exclude all energies close to the values of U; for excluded energies that "belong to the non-interacting spectrum, the question of localization/delocalization remains largely open" (their Section 1). For the cosine we show: if θ₂−θ₁ has distance ≥ η from ½ mod 1, λ ≥ λ₀(η,ε,R,m), |U| ≤ mλ and U has range R, then for all ω outside a set of measure ≤ ε and a.e. θ₁ there is localization at **all** energies. Precisely (Theorem 1): for *every* such pair of phases and a.e. ω in an explicit set Ω(θ₂−θ₁,c₀) of Diophantine type the spectrum is pure point and all polynomially bounded solutions of Hψ = Eψ with E ≠ 0 decay exponentially; at the single energy E = 0 there is no such solution at all for a.e. θ₁. Some condition on θ₂−θ₁ is necessary, for this statement (Remark 2 in 1.2) and for dynamical localization (Subsection 24.6), and "a.e. θ₁" cannot be replaced by "every θ₁" at E = 0 (Remark 3 in 1.2). For general v, normalized as above (Theorem 4), the same is true with a set of frequencies Ω_φ, φ = θ₂−θ₁, |[0,1]∖Ω_φ| ≤ ε, λ ≥ λ₀(v,R,m,η,ε). If v is odd up to a shift, Ω_φ is not explicit and may depend on λ. The condition ‖φ−½‖ ≥ η is needed only if v(x+½) = −v(x); for all other v there is no condition on φ. Theorem 3 (Sections 13–22) is an intermediate form, in which the pair (ω,φ) has to be outside a set of small measure. Theorem 5 adds dynamical localization: for a.e. (ω,θ₁) as above all moments of |⟨δ_l,F(H)δ_n⟩| in l are finite, uniformly in all Borel functions |F| ≤ 1, for instance F(E) = e^{−iTE}, T ∈ ℝ.

The only real difficulty is the energy 0. For E ≈ 0 and v odd up to a shift (for the cosine: θ₁+θ₂+pω ≈ ½ mod 1) an antidiagonal {n₁+n₂ = p} consists of resonant sites and crosses the strip where U lives. The crossing is treated in the basis of one-particle eigenfunctions: after division by the distance s to the exact resonance the block of resonant modes is monotone in s, therefore the zeros of the relevant determinants interlace up to a bounded defect, and a Cartan-type estimate holds with a loss in the exponent that does not depend on the number of resonant modes (Section 9). This idea and large parts of Sections 4–11 are taken from the notes [P411] on weak interactions at fixed coupling; here they are carried out at large disorder, with all one-particle constants uniform in λ, and for U of the same size as the potential. For the cosine the one-particle facts come from Aubry duality (Sections 3–5). For general v they are replaced by a finite-scale analysis of energies and slopes of localized one-particle functions (Sections 14–19 and 23), which is independent of [P411]. No numerical computation is used in the proofs.

*Reading guide.* Part I (Sections 1–12 and the appendix) is complete in itself. Part II (Sections 13–24) uses from Part I: the quotation (Q5), Sections 5.1, 6 and 8, the text of the proofs in Sections 7, 9, 10 and 11, with changes that are listed one by one, and nothing from Sections 3, 4, 5.2, 5.3. Section 23 uses all of Part II. Section 24 (dynamical localization) is short; for the cosine it uses only Part I.

*Continuation.* Two notes continue this text, with the same numbering; nothing below depends on them. `NOTE-EVERY-PHASE-DIFFERENCE.md` (Section 25) treats the cosine without the condition ‖φ−½‖\_𝕋 ≥ η, φ = θ₂−θ₁, and `NOTE-ALL-ANALYTIC-POTENTIALS.md` (Section 26) does the same for all v with v(x+½) = −v(x). For every α ∈ (0,1) and all λ ≥ λ₀ (which depends on α) there is localization at all energies if ‖φ−½‖\_𝕋 ≥ λ^{−2+α}, and at all energies E with |E−f(0)| ≥ λ^{−1+α} otherwise; if φ ≡ ½+kω, the same is true with f(k) in place of f(0), where λ₀ depends also on k. What happens in this small window of energies is not known in general. [Added on 31 December 2026, after the audits: two further notes treat this window for interactions with |f(k)| ≥ δ₀λ (for f(0) put k = 0) and large λ. By `NOTE-WINDOW.md` (Section 27) it can be replaced by |E−f(k)| < C₀/λ, ‖φ−½−kω‖\_𝕋 < C₀λ^{−2}, as far as pure point spectrum and exponential decay are concerned, and for the cosine and φ = ½+kω by an explicit interval. By `NOTE-EDGE.md` (Section 28) it cannot be dropped in general: for φ = ½+kω and Diophantine ω there are interactions such that the spectrum near f(k) is purely absolutely continuous for a.e. θ₁, for instance f = uλδ₀ with |u| > 2, for k = 0.]

*Two other texts.* [P411] stands for the notes `RESULT.md` and `NOTE-ALL-ENERGIES.md` in the folder `source/hunt-2026-12-29/targets/p411` of the repository https://github.com/paatai/bourgain-problems (two weakly interacting particles in the almost Mathieu potential at fixed coupling; section numbers refer to `NOTE-ALL-ENERGIES.md`). [P412] stands for the paper `papers/p412-two-interacting-quasiperiodic-particles.tex` of the same repository (*Interaction-induced delocalization for two quasi-periodic particles in almost opposite potentials*). Both were written by AI agents and are not peer-reviewed. No proof below depends on them: what is taken over from [P411] is written out here, and [P412] is quoted only in remarks.

-----

# Part I. The cosine

## 1. Model and theorem

**1.1 Notation.** ‖x‖\_𝕋 is the distance of x ∈ ℝ to ℤ; ‖·‖ is the norm of ℓ² and the operator norm; |n| = max(|n₁|,|n₂|) on ℤ²; Q_M(x) = {y ∈ ℤ² : |y−x| ≤ M}; δ_x is the unit vector at x; D(z,r) is the open disc in ℂ; |A| is Lebesgue measure (outer measure if necessary); log is the natural logarithm. "Polynomially bounded" means sup_n|ψ(n)|(1+|n|)^{−2} < ∞. (The power 2 plays no role: the proofs work for every fixed power.)

Let f: ℤ → ℝ, f(k) = 0 for |k| > R. For λ > 0, ω ∈ ℝ, θ = (θ₁,θ₂) ∈ ℝ² the operator of BK with v = cos2π(·), U = f(n₁−n₂) is

  (H_{ω,θ}ψ)(n) = Σ_{|n′₁−n₁|+|n′₂−n₂|=1}ψ(n′)+{λcos2π(θ₁+n₁ω)+λcos2π(θ₂+n₂ω)+f(n₁−n₂)}ψ(n) on ℓ²(ℤ²).  (1.1)

Put τ = 1.01, DC(c₀) = {ω ∈ ℝ : ‖kω‖\_𝕋 ≥ c₀|k|^{−τ} for all k ≠ 0}, and for φ ∈ ℝ, 0 < c₀ ≤ 1/10

  Ω(φ,c₀) = {ω ∈ [0,1]∩DC(c₀) : (Φ) holds}, (Φ): ‖φ−½−jω‖\_𝕋 ≥ c₀(1+|j|)^{−τ} for all j ∈ ℤ.

**1.2 Results.**

**Theorem 1.** Let R ∈ {0,1,2,…}, m > 0, 0 < c₀ ≤ 1/10. There is λ₀ = λ₀(R,m,c₀) such that the following holds for all λ ≥ λ₀, all f: ℤ → ℝ with f(k) = 0 for |k| > R and |f| ≤ mλ, and all φ ∈ ℝ.

(a) For every θ₁ ∈ ℝ, with θ = (θ₁,θ₁+φ), and for a.e. ω ∈ Ω(φ,c₀): the spectrum of H_{ω,θ} is pure point, and every polynomially bounded ψ ≢ 0 with H_{ω,θ}ψ = Eψ, E ≠ 0, satisfies |ψ(n)| ≤ C_ψe^{−|n|/400}. (The null set may depend on θ₁, φ, λ, f.)

(b) For every ω ∈ Ω(φ,c₀) and a.e. θ₁ ∈ ℝ: the equation H_{ω,θ}ψ = 0, θ = (θ₁,θ₁+φ), has no polynomially bounded solution ψ ≢ 0.

(c) So for a.e. (ω,θ₁) ∈ Ω(φ,c₀)×ℝ there is Anderson localization at all energies: the spectrum of H_{ω,θ} is pure point, and all eigenfunctions, even all polynomially bounded solutions of H_{ω,θ}ψ = Eψ, E ∈ ℝ, decay exponentially.

**Corollary 2.** |[0,1]∖Ω(φ,c₀)| ≤ Cc₀ with an absolute constant C, if ‖φ−½‖\_𝕋 ≥ c₀. Hence: for all R, m, η ∈ (0,1/10], ε ∈ (0,1) there is λ₀(R,m,η,ε) such that for λ ≥ λ₀, all f as in Theorem 1 and all φ with ‖φ−½‖\_𝕋 ≥ η there is a set Ω_φ ⊂ [0,1] with |[0,1]∖Ω_φ| ≤ ε for which (a), (b), (c) hold.

Proof of Corollary 2. For k ≠ 0 the set {ω ∈ [0,1] : ‖kω‖\_𝕋 < c₀|k|^{−τ}} has measure ≤ 2c₀|k|^{−τ}, and for j ≠ 0 the set {ω ∈ [0,1] : ‖φ−½−jω‖\_𝕋 < c₀(1+|j|)^{−τ}} has measure ≤ 2c₀(1+|j|)^{−τ}; for j = 0 the condition in (Φ) is the assumption. Sum over k, j. For the second statement take c₀ = min(η,ε/C) and Ω_φ = Ω(φ,c₀). ∎

**Remarks.** (1) *What was excluded.* BK, Theorem 2.3 (v symmetric, for instance the cosine; U of low complexity, |U| ≤ mλ): for every phase θ there is localization at the energies E with |E−U_j| ≥ λexp(−(log λ)^μ) for all values U_j of U, for λ ≥ λ₀ and ω in a set of measure > 1−ε. For U = f(n₁−n₂) the numbers U_j are 0 and the f(k). Theorem 1 and Corollary 2 contain all energies, in particular these, for φ with ‖φ−½‖\_𝕋 ≥ η. (For φ close to ½ they say nothing, while BK, Theorem 2.3, is a statement about every phase. Such φ are treated in `NOTE-EVERY-PHASE-DIFFERENCE.md`, see Section 0.)

(2) *A condition on φ = θ₂−θ₁ is necessary.* If φ ≡ ½+kω mod 1 for some k ∈ ℤ, then for every θ₁

  ψ(n) = (−1)^{n₂} for n₁−n₂ = k, ψ(n) = 0 otherwise, solves H_{ω,θ}ψ = f(k)ψ.

[On the line n₁−n₂ = k we have θ₂+n₂ω ≡ θ₁+n₁ω+½, so the cosines cancel; a point off the line has two neighbours on the line or none, and two such neighbours carry opposite signs.] For U = 0 cf. BK, Remark 2.4(5) (the phases θ₁ = θ₂ = 1/4 printed there have to be replaced by θ₂ = θ₁+½). So for each of the countably many resonant values of φ there is a bounded solution without decay. This contradicts the statement on all polynomially bounded solutions in Theorem 1(c). It does not by itself exclude pure point spectrum or dynamical localization: if f = 0, φ ≡ ½, ω ∈ DC(c₀) and λ ≥ λ₁(c₀), then for a.e. θ₁ the products of the one-particle eigenfunctions in 3.2 are a basis of exponentially decaying eigenfunctions of H_{ω,θ}. In this example the statement on all *eigenfunctions* is false, too. [Let t = θ₁ ∈ 𝒟, and let ψ_a = ψ_a^t, a ∈ ℤ, be the basis in Lemma 3.2. With (𝖯ψ)(n) = (−1)^nψ(n) we have h(t+½) = −𝖯h(t)𝖯, see 3.1, so H_{ω,θ}(ψ_a⊗𝖯ψ_a) = 0 for all a. The function χ = Σ_a(1+|a|)^{−1}ψ_a⊗𝖯ψ_a is in ℓ²(ℤ²), and H_{ω,θ}χ = 0. If χ decayed exponentially, then (1+|a|)^{−1} = ⟨ψ_a⊗𝖯ψ_a,χ⟩ would be exponentially small in |a| by (3.10).] For φ ≡ ½+kω and all values f(k) outside a countable set dynamical localization fails for a.e. θ₁, for every λ > 0 and every ω; this is proved in Subsection 24.6. (For a given φ ≢ ½ mod 1 only countably many ω satisfy φ ∈ ½+ωℤ+ℤ. So for statements about a.e. ω these examples show only that φ ≢ ½ mod 1 is necessary.) For large U more is known: by [P412], Theorem 1 (not peer-reviewed), if ω is Diophantine and f = uδ₀, |u| > 4+2λ, then H_{ω,θ} has some absolutely continuous spectrum near u as soon as ‖φ−½‖\_𝕋 ≤ s₀(λ,ω,u) with some s₀ > 0. So, if this theorem of [P412] is correct, the number λ₀ in Corollary 2 must depend on η for m > 2.

(3) *(b) is not true for every θ₁.* Let θ₁+θ₂+pω ≡ ½ mod 1 for some p ∈ ℤ, and let f(k) = 0 for all k ≡ p mod 2 (for example f = 0, or f = uδ₀ and p odd). Then ψ(n) = (−1)^{n₂} for n₁+n₂ = p, ψ(n) = 0 otherwise, solves H_{ω,θ}ψ = 0. (Same computation; on the line n₁−n₂ ≡ p mod 2.) For p = 0, that is 2θ₁+φ ≡ ½ and f = 0 on the even integers, this holds for *every* ω; so in (a), which is a statement about every θ₁, the condition E ≠ 0 cannot be dropped.

(4) The constant 1/400 is not optimal; one expects a rate of order log λ. Neither λ₀ nor the constants below are computed. They are enormous: for the smallest scales M, N of the proof, powers such as M^σ and N^ϖ with σ = 10^{−4}, ϖ = 1/960 already have to be large, and λ₀ is chosen after these scales (12.1(2)). No realistic value of λ₀ is claimed.

(5) *Almost every phase.* Let φ ≢ ½ mod 1. Ω(φ,c₀) increases when c₀ decreases, and |[0,1]∖Ω(φ,1/i)| → 0 for i → ∞ by Corollary 2. So for a.e. ω ∈ [0,1] there is a smallest integer i = i(ω,φ) ≥ 10 with ω ∈ Ω(φ,1/i). For given λ and f Theorem 1 yields localization at all energies for a.e. (ω,θ₁) with λ ≥ λ₀(R,m,1/i(ω,φ)); for a.e. ω this condition holds for all large λ. If m > 2, one cannot take the same λ₀ for almost every φ, provided that the theorem of [P412] quoted in Remark (2) is correct.

**1.3 Normalization.** We divide by λ. For x ∈ ℂ let h(x) = h_{λ,ω}(x) act on ℓ²(ℤ) by

  (h(x)ψ)(n) = λ^{−1}(ψ(n+1)+ψ(n−1))+cos2π(x+nω)ψ(n),

and for bounded W: ℤ² → ℝ let H_{ω,θ,W} = h(θ₁)⊗1+1⊗h(θ₂)+W. Then λ^{−1}H_{ω,θ} = H_{ω,θ,W} with W(n) = f(n₁−n₂)/λ, |W| ≤ m. *From now on H, E, W refer to this normalization.* Always λ ≥ 4. The spectrum Σ of h(x) lies in [−2,2], and ‖H_{ω,θ,W}‖ < E_max := 4+m if |W| ≤ m.

**1.4 Constants.** C, c, C₁, … are positive constants that depend only on R, m and c₀ (in Section 3 only on c₀). They never depend on λ, ω, φ, f, E, θ, s, t or on scales. This uniformity is essential, because the scales at which the induction starts must be reached by taking λ large. "M large" means M ≥ C (these constants are enormous, see Remark (4) in 1.2). Fixed numbers:

  γ₂ = 5, γ₃ = γ₂/100 = 1/20, b = 0.95, ϖ = 1/960, γ_M = ½γ₃(1+M^{−ϖ}), σ₀ = 0.01, σ = 10^{−4}, c₃ = (20/21)^{48} = 0.0961….

**1.5 Plan.** We fix φ and use t = θ₁ as the random parameter: H_t = H_{ω,(t,φ+t),W}. Section 3: one-particle facts, uniformly in λ ≥ λ₁(c₀). Sections 4, 5: for the free operator (W = 0) large deviation estimates hold at all scales and all energies, off the resonant set θ₁±θ₂ ∈ ½+ℤω+ℤ (4.1, 5.2). Section 6: Cartan- and Wegner-type estimates and the decay lemma. Section 7: the statement (L)\_M (large deviations for H_t near the diagonal), its proof for the initial scales, and counts of bad sites. Section 8: function theory. Section 9: the crossing of a resonant antidiagonal with the strip |n₁−n₂| ≤ R. Section 10: (L)\_M for all M. Section 11: elimination of the energy, localization. Section 12: delicate steps, open points, what is new. (The plan of Part II is in 13.2.)

## 2. Results that are quoted

I read each of them in the arXiv version named here. For λ ≥ 4 let

  v_λ(ϑ) = (4/λ)cos2πϑ = (2/λ)·2cos2πϑ, (H_vu)(n) = u(n+1)+u(n−1)+v_λ(ϑ+nω)u(n), S_e(ϑ) = [[e−v_λ(ϑ),−1],[1,0]],

and let Σ_v, N_v, L_v, ρ_v be the spectrum, the integrated density of states, the Lyapunov exponent and the fibered rotation number (values in [0,½]) of H_v, that is of the cocycle (ω,S_e). For ω ∈ DC(c₀) and |e| ≤ 3 write S_e = A_e·exp(v_λ[[0,0],[1,0]]), A_e = [[e,−1],[1,0]], ‖A_e‖ ≤ 4. On |Im ϑ| ≤ 1 we have |v_λ| ≤ (4/λ)e^{2π}, which is small if λ is large. So the following perturbative results apply to H_v for all λ ≥ λ₁(c₀), with constants that depend only on c₀. [Uniformity in e: S_e is close to A_{e′} if e′ is close to e, and the set {A_e : |e| ≤ 3} is compact, so it is enough to use (Q2) and (Q4) with finitely many constant matrices A_{e′}.] We shall use the smallness of v_λ nowhere else.

- **(Q1)** A. Avila, S. Jitomirskaya, *The Ten Martini Problem*, arXiv:math/0503363v1, Section 2.2. For irrational ω the spectrum Σ_v does not depend on ϑ and is the set of all points near which N_v is not constant; Theorem 2.1 there (from Bourgain–Jitomirskaya): for the potential 2μcos2πϑ, L(e) = max{0,log|μ|} on the spectrum. Here μ = 2/λ < 1, so L_v = 0 on Σ_v.
- **(Q2)** A. Avila, S. Jitomirskaya, *Almost localization and almost reducibility*, arXiv:0805.1761v1. Section 2.2: N_v is continuous, nondecreasing and maps onto [0,1]; Thouless formula L_v(e) = ∫log|e−e′|dN_v(e′) (used there also for complex e); N_v = 1−2ρ_v; Σ_v is the set of e for which (ω,S_e) is not uniformly hyperbolic. Section 2.3 (Aubry duality): the operator with matrix (v̂_λ)\_{n−n′}+2cos2π(x+nω)δ_{nn′}, that is 2h(x), has the spectrum Σ_v and the integrated density of states N_v. Theorem A.1(2) (due to Eliasson; for discrete time to S. Ben Hadj Amor): let |ω−p/q| ≥ κq^{−τ′} for all p/q, A: ℝ/ℤ → SL(2,ℝ) analytic, A_\* ∈ SL(2,ℝ), 0 < ϵ < 1, sup_{|Im ϑ|<ϵ}‖A−A_\*‖ < C₀^{−1}ϵ^{r₀}, r₀ = r₀(τ′), C₀ = C₀(κ,τ′,‖A_\*‖); if (ω,A) is not uniformly hyperbolic, then the iterates satisfy sup_{k≥1}k^{−1}sup_{ϑ∈ℝ}‖A_k(ϑ)‖ ≤ C₀. (We take τ′ = 2.01, ϵ = ½.)
- **(Q3)** M. Leguil, J. You, Z. Zhao, Q. Zhou, *Asymptotics of spectral gaps of quasi-periodic Schrödinger operators*, arXiv:1712.04700v1. Section 1 (gap labelling, Johnson–Moser): on each bounded component of ℝ∖Σ_v we have N_v ≡ kω mod 1 for a unique k ≠ 0. Corollary 6.1(1): let ‖kω‖\_𝕋 ≥ γ|k|^{−τ} for k ≠ 0, 0 < r < r₀; there is ε_\*(γ,τ,r₀,r) > 0 such that |V|\_{r₀} = ε₀ < ε_\* implies that the gap with label k has length ≤ ε₀^{2/3}e^{−2πr|k|}. (The sign convention for k plays no role. We take r₀ = 1, r = 0.8, so 2πr > 5.)
- **(Q4)** L. Ge, J. You, Q. Zhou, *Exponential dynamical localization: criterion and applications*, arXiv:1901.04258v2, Propositions 4.1 and 5.1. Let 0 < h̃ < h < 1, ‖kω‖\_𝕋 ≥ κ′|k|^{−τ}, and suppose ‖2ρ_v(e)−kω‖\_𝕋 ≥ κ(1+|k|)^{−τ} for all k ∈ ℤ (so κ ≤ ½, take k = 0). If sup_{|Im ϑ|<h}|v_λ| < ε_\* (ε_\* depends on κ′, τ, h, h̃ and an upper bound for ‖A_e‖ — in the proof ε_\* = D₀(κ′,τ)‖A_e‖^{−C₀}((h−h̃)/8)^{C₀τ}), then the operator λh(x) with x = ρ_v(e) has the eigenvalue λe/2 with a normalized eigenfunction u satisfying, for some ℓ ∈ ℤ, |ℓ| ≤ |log κ|⁴/(h−h̃),

  |u(n)| ≤ C𝖡⁴(e^{−2πh̃|n|}+min{1,𝖢_ℓ}e^{−2πh̃|n+ℓ|}), 𝖡 ≤ C|log κ|^τκ^{−2(h−h̃)/h̃} for κ ≤ 1/20, 𝖢_ℓ = e^{−2πh̃|ℓ|}(1+4·2^τ|ℓ|^τκ^{−1}) if ℓ ≠ 0, 𝖢₀ = 1.

  [In their notation λh(x) = L_{V,λ/2,ω,x} with V = 2cos2πϑ, and v_λ = (λ/2)^{−1}V. Proposition 5.1 gives the conjugation B = B̃R_{ℓϑ/2}e^Y to a constant with ‖Y‖ ≤ e^{−2π|ℓ|h̃}, |ν| ≤ 2e^{−2π|ℓ|h̃}, ‖2ρ−ℓω−deg B̃·ω‖\_𝕋 ≥ κ/(2^τ|ℓ|^τ) for ℓ ≠ 0, and Proposition 4.1 translates this into the bound for u. C depends only on τ. In Proposition 4.1 the number 8 is printed in place of the first C, and in Proposition 5.1 the bound for 𝖡 = ‖B̃‖ is printed without a constant, while its proof gives a factor 8^τ; we do not use the values of these constants. The estimate for the degree ℓ₀ = deg B̃ that is used in the proof of Proposition 4.1 holds in the form e^{π|ℓ₀|h̃} ≤ √2‖B̃‖². Proof: let (b₁,b₂) be the first column of B̃ and z = b₁+ib₂. The function s ↦ ∫₀¹log|z(ϑ+is)|dϑ is convex on (−h̃,h̃), it has the slope ±πℓ₀ at s = 0, it is ≥ −log‖B̃‖ at s = 0, because a column of B̃ ∈ SL(2,ℝ) has length ≥ ‖B̃‖^{−1}, and it is ≤ log(√2‖B̃‖) everywhere. Only κ ≤ 1/20 will occur.]
- **(Q5)** BK: J. Bourgain, I. Kachkovskiy, *Anderson localization for two interacting quasiperiodic particles*, arXiv:1811.09692v2 (Geom. Funct. Anal. 29 (2019), 3–43), Theorem 5.1 and Remark 5.2. Let ‖kω‖\_𝕋 ≥ c|k|^{−1−δ₀} for 1 ≤ |k| ≤ L, and let 𝒜 ⊂ [0,1]² be closed and semialgebraic such that every segment contained in 𝒜 is shorter than min_{1≤|k|≤2L}‖kω‖\_𝕋. Then

  #{(k₁,k₂) ∈ ℤ² : |k_i| ≤ L, ({k₁ω},{k₂ω}) ∈ 𝒜} ≤ (deg 𝒜)^{C′}C(1+c^{−10})L^{3/4+3δ₀}

  with absolute constants C, C′; deg 𝒜 is the sum of the degrees of the polynomials in a description of 𝒜 by polynomial inequalities (BK take the number of the inequalities times the maximal degree; this changes only C′). (The appendix completes one step of their proof.)

Everything else is proved below, except for classical facts from analysis (Hall's marriage theorem, Hadamard's three circles theorem, Cauchy interlacing, Haynsworth's inertia formula, Rellich's theorem on real analytic eigenvalue branches).

## 3. One particle, uniformly in λ

Fix 0 < c₀ ≤ 1/10, ω ∈ DC(c₀), λ ≥ λ₁(c₀). In this section C, c depend only on c₀.

**3.1 Density of states.** *There is C with |N_v(e)−N_v(e′)| ≤ C|e−e′|^{2/5} for all e, e′ ∈ ℝ.*

Proof. By (Q2) ‖A_k(ϑ;e)‖ ≤ C₀k for k ≥ 1, ϑ ∈ ℝ, e ∈ Σ_v, with some C₀ ≥ 1, where A_k(·;e) are the iterates of (ω,S_e). Let e ∈ Σ_v, 0 < η ≤ 1, and 𝖬_k = max_{0≤j≤k}sup_ϑ‖A_j(ϑ;e+iη)‖. As S_{e+iη}−S_e = iη[[1,0],[0,0]], variation of constants gives A_k(ϑ;e+iη) = A_k(ϑ;e)+iηΣ_{j=1}^{k}A_{k−j}(ϑ+jω;e)[[1,0],[0,0]]A_{j−1}(ϑ;e+iη), so 𝖬_k ≤ C₀k+C₀ηk²𝖬_k and 𝖬_k ≤ 2C₀k if C₀ηk² ≤ ½. With k ~ η^{−1/2} we get L_v(e+iη) ≤ k^{−1}log(2C₀k) ≤ Cη^{2/5}. By the Thouless formula and L_v ≥ 0

  Cη^{2/5} ≥ L_v(e+iη)−L_v(e) = ½∫log(1+η²(e−e′)^{−2})dN_v(e′) ≥ ½(log 2)·(N_v(e+η)−N_v(e−η)).

As N_v is constant on intervals that do not meet Σ_v, the claim follows. ∎

Let 𝒩 be the integrated density of states of h, 𝒩(E) = ∫₀¹⟨δ₀,χ_{(−∞,E]}(h(x))δ₀⟩dx. By (Q2) (duality) 𝒩(E) = N_v(2E) and Σ = ½Σ_v ⊂ [−2,2]. So

  |𝒩(E)−𝒩(E′)| ≤ C|E−E′|^{2/5},  (3.1)

and Σ is the set of all points near which 𝒩 is not constant. With (𝖯ψ)(n) = (−1)^nψ(n) we have 𝖯h(x)𝖯 = −h(x+½); hence the probability measure d𝒩 is symmetric about 0, and Σ = −Σ.

*Gaps.* By (Q3) the bounded components G_k of ℝ∖Σ are labelled by integers k ≠ 0, each k occurs at most once (𝒩 has different values on different gaps), 𝒩 = {kω} (fractional part) on G_k, and

  |G_k| ≤ e^{−5|k|}.  (3.2)

The unbounded components, on which 𝒩 = 0 and 𝒩 = 1, are called gaps of order 0; G_k has order |k|. The values of 𝒩 on two different gaps of order ≤ k₀, k₀ ≥ 1, differ by at least ck₀^{−τ}. (3.3)

*The function w.* For Im z > 0 let w(z) = ∫log(z−s)d𝒩(s), 0 < arg < π. It is holomorphic, w′(z) = ∫(z−s)^{−1}d𝒩(s), and it extends to {Im z ≥ 0} as a locally 2/5-Hölder function with constants C. [Let a = |z−z′| ≤ ½. The part |s−z| > 2a of ∫(log(z−s)−log(z′−s))d𝒩(s) is at most ∫\_{|s−z|>2a}2a|s−z|^{−1}d𝒩(s) ≤ Ca^{2/5} by (3.1) and a dyadic decomposition. For |s−z| ≤ 2a use |arg| ≤ π, |log(|z−s|/4a)|, |log(|z′−s|/4a)| and (3.1).] For x ∈ ℝ put l(x) = log 2+∫log|x−s|d𝒩(s); then

  w(x) = l(x)−log 2+iπ(1−𝒩(x)).  (3.4)

By the Thouless formula l(x) = L_v(2x). So by (Q1) l = 0 on Σ, and since l is locally 2/5-Hölder,

  |l| ≤ C|G_k|^{2/5} on G_k (k ≠ 0), |l(x)| ≤ C·dist(x,Σ)^{2/5} if dist(x,Σ) ≤ 1.  (3.5)

**3.2 Eigenfunctions.** For 0 < κ ≤ ½ let DC_ω(κ) = {x ∈ ℝ : ‖2x−kω‖\_𝕋 ≥ κ(1+|k|)^{−τ} for all k ∈ ℤ}, and 𝒟 = ∪\_κDC_ω(κ). These sets are invariant under x ↦ x+½ and x ↦ −x, and

  x ∈ DC_ω(κ) ⇒ x+aω ∈ DC_ω(κ(1+2|a|)^{−τ}) (a ∈ ℤ); |[0,1]∖DC_ω(κ)| ≤ Cκ.  (3.6)

[1+|k−2a| ≤ (1+|k|)(1+2|a|).] Let x ∈ DC_ω(κ), x̄ = ‖x‖\_𝕋. The function N_v = 1−2ρ_v is continuous, maps onto [0,1], and is constant only on closures of components of ℝ∖Σ_v, with values in ωℤ+ℤ. As 2x̄ ∉ ωℤ+ℤ, there is exactly one e with ρ_v(e) = x̄, and e ∈ Σ_v. Put ℰ(x) = e/2 ∈ Σ. Apply (Q4) with h = 0.85, h̃ = 0.8 and with κ/10 in place of κ. Since e^{−2πh̃|ℓ|}e^{−2πh̃|n+ℓ|} ≤ e^{−2πh̃|n|}, C𝖡⁴ ≤ C′|log(κ/10)|^{4τ}κ^{−1/2}, |ℓ| ≤ 20|log(κ/10)|⁴ and 2πh̃ > 5, the operator h(x̄) has a normalized eigenfunction for the eigenvalue ℰ(x) that is bounded by C₁κ^{−2}e^{−5|n|}. It can be taken real, because the eigenvalues of h(x̄) are simple. As h(−x̄) is the reflection of h(x̄), we obtain for all x ∈ DC_ω(κ) a real normalized Ψ_x with

  h(x)Ψ_x = ℰ(x)Ψ_x, |Ψ_x(n)| ≤ C₁κ^{−2}e^{−γ₂|n|}.  (3.7)

ℰ is even, 1-periodic, and by construction

  𝒩(ℰ(x)) = 1−2‖x‖\_𝕋 for x ∈ 𝒟; if E ∈ ℝ and 𝒩(E) = 𝒩(ℰ(x)), x ∈ 𝒟, then E = ℰ(x);  (3.8)

  |ℰ(x)−ℰ(x′)| ≥ c|‖x‖\_𝕋−‖x′‖\_𝕋|^{5/2} for x, x′ ∈ 𝒟;  ℰ(x+½) = −ℰ(x) for x ∈ 𝒟.  (3.9)

[The first part of (3.9) follows from (3.1). As d𝒩 is symmetric, 𝒩(−ℰ(x)) = 1−𝒩(ℰ(x)) = 2‖x‖\_𝕋 = 1−2‖x+½‖\_𝕋, and (3.8) gives the second part.]

For x ∈ 𝒟, a ∈ ℤ put ψ_a^x(n) = Ψ_{x+aω}(n−a). Then h(x)ψ_a^x = ℰ(x+aω)ψ_a^x. For a ≠ b the numbers ℰ(x+aω), ℰ(x+bω) are different, since otherwise (a−b)ω ∈ ℤ or 2x+(a+b)ω ∈ ℤ. So {ψ_a^x}\_a is orthonormal. By (3.6), (3.7), for x ∈ DC_ω(κ),

  |ψ_a^x(n)| ≤ Cκ^{−2}(1+|a|)^{2.1}e^{−γ₂|n−a|}.  (3.10)

**Lemma 3.1.** There is c₁ ∈ (0,½], depending only on c₀, such that |[x−r,x+r]∖DC_ω(c₁κ)| ≤ r/10 for all 0 < κ ≤ ½, x ∈ DC_ω(κ), 0 < r ≤ 1.

Proof. Let 𝓜 be the set of all k for which Z_k = {x′ : |x′−x| ≤ r, ‖2x′−kω‖\_𝕋 < c₁κ(1+|k|)^{−τ}} is not empty. If k ∈ 𝓜, then κ(1+|k|)^{−τ} ≤ ‖2x−kω‖\_𝕋 ≤ 2r+½κ(1+|k|)^{−τ}, so (1+|k|)^{−τ} ≤ 4r/κ and ‖2x−kω‖\_𝕋 ≤ 4r. For k ≠ k′ in 𝓜 we get ‖(k−k′)ω‖\_𝕋 ≤ 8r, hence |k−k′| ≥ D := cr^{−1/τ}. With k_\* = min_𝓜|k| therefore

  Σ_{k∈𝓜}(1+|k|)^{−τ} ≤ 2Σ_{j≥0}(1+k_\*+jD)^{−τ} ≤ 2(1+k_\*)^{−τ}+CD^{−1}(1+k_\*)^{1−τ} ≤ 8r/κ+Cr^{1/τ}(4r/κ)^{(τ−1)/τ} ≤ C′r/κ.

Since |Z_k| ≤ 6c₁κ(1+|k|)^{−τ}, the measure in question is ≤ 6c₁C′r ≤ r/10 if c₁ is small. ∎

**Lemma 3.2 (completeness).** For every x ∈ 𝒟 the functions ψ_a^x, a ∈ ℤ, form an orthonormal basis of ℓ²(ℤ).

Proof. *(i) a.e. x.* By Bessel Σ_a|ψ_a^x(p)|² ≤ 1 for every p, while ∫₀¹Σ_a|ψ_a^x(p)|²dx = Σ_a∫₀¹|Ψ_{x+aω}(p−a)|²dx = ∫₀¹Σ_a|Ψ_x(p−a)|²dx = 1. [Measurability: |Ψ_x(n)|² = lim_{T→∞}T^{−1}∫₀^T⟨δ_n,e^{−iu(h(x)−ℰ(x))}δ_n⟩du, and ℰ is monotone on 𝒟∩[0,½].] So Σ_a|ψ_a^x(p)|² = 1 for all p, which is completeness, for x in a set 𝒟′ ⊂ 𝒟 of full measure.
*(ii) x ∈ DC_ω(κ).* By Lemma 3.1 there are x_j ∈ DC_ω(c₁κ)∩𝒟′ with x_j → x. Fix a. By (3.10) every subsequence of (ψ_a^{x_j})\_j has a subsequence that converges in ℓ²(ℤ) to a normalized ψ_\*, while ℰ(x_j+aω) converges to some E_\* ∈ Σ; then h(x)ψ_\* = E_\*ψ_\*. As 𝒩 is continuous, 𝒩(E_\*) = 1−2‖x+aω‖\_𝕋 = 𝒩(ℰ(x+aω)), so E_\* = ℰ(x+aω) by (3.8), and ψ_\* = ±ψ_a^x because eigenvalues are simple. Hence |ψ_a^{x_j}(p)|² → |ψ_a^x(p)|² for all a, p. By (3.10) and dominated convergence Σ_a|ψ_a^x(p)|² = 1 for every p. ∎

**3.3 Slopes.** For x ∈ 𝒟 let h′(x) be the multiplication by −2πsin2π(x+nω) and ℰ′(x) := ⟨Ψ_x,h′(x)Ψ_x⟩. (This is only a notation.) By the addition theorem

  h(x+t)−h(x−t) = (sin(2πt)/π)·h′(x) for all t ∈ ℂ.  (3.11)

**Lemma 3.3.** There is C₂ ≥ 1, depending only on c₀, with |ℰ′(x)| ≥ C₂^{−1}κ^{C₂} for all 0 < κ ≤ ½, x ∈ DC_ω(κ).

Proof. C′ denotes constants that may be used as exponents; they may change from line to line. Let 0 < r ≤ κ^{10}/C with a large C, and choose t ∈ [r/2,r] with x±t ∈ DC_ω(c₁κ) (Lemma 3.1). Let ψ_b = ψ_b^x, ℰ_b = ℰ(x+bω), ψ = ψ₀ = Ψ_x, ψ_± = Ψ_{x±t}, with signs such that α_± := ⟨ψ,ψ_±⟩ ≥ 0.

*(a) Denominators.* For b ≠ 0 let d_b = κ(1+|b|)^{−τ}. We have |‖x+bω‖\_𝕋−‖x‖\_𝕋| ≥ min(‖bω‖\_𝕋,‖2x+bω‖\_𝕋) ≥ cd_b. So by (3.9) |ℰ_b−ℰ₀| ≥ cd_b^{5/2} for b ≠ 0, and |ℰ_b−ℰ(x±t)| ≥ cd_b^{5/2} for 0 < |b| ≤ B := (c′κ/r)^{1/τ} with a small c′, because then t ≤ r is small against d_b. As κ ≥ r^{1/10}, B ≥ cr^{−3/4}.

*(b) First order.* From the eigenvalue equations

  (ℰ(x±t)−ℰ_b)⟨ψ_b,ψ_±⟩ = ⟨ψ_b,(h(x±t)−h(x))ψ_±⟩.  (3.12)

By (3.7), (3.10) the right side is ≤ Ctκ^{−4}(1+|b|)⁴e^{−γ₂|b|} in modulus. With (a)

  |⟨ψ_b,ψ_±⟩| ≤ Ctκ^{−7}e^{−γ₂|b|/2} for all b ≠ 0;  (3.13)

for |b| > B this holds because |⟨ψ_b,ψ_±⟩| ≤ Cκ^{−4}(1+|b|)⁴e^{−γ₂|b|} and κ^{−4}(1+|b|)⁴e^{−γ₂|b|/2} ≤ Cr². By Lemma 3.2 α_±² ≥ 1−Ct²κ^{−14}, so α_± = 1+O(t²κ^{−14}) ≥ ½, and (3.12) with b = 0 gives |ℰ(x±t)−ℰ₀| ≤ Ct. Expanding ψ_±−ψ in the basis ψ_b we also get |(ψ_±−ψ)(n)| ≤ Ctκ^{−C′}e^{−γ₂|n|/3}.

*(c) Second order.* Let 0 < |b| ≤ B. In (3.12) insert h(x±t)−h(x) = ±th′(x)+O(t²) and the last bound; the right side is ±t⟨ψ_b,h′(x)ψ⟩+O(t²κ^{−C′}e^{−γ₂|b|/4}). On the left replace ℰ(x±t) by ℰ₀; the reciprocal changes by O(td_b^{−5}). Hence with β_b = ⟨ψ_b,h′(x)ψ⟩/(ℰ₀−ℰ_b), |β_b| ≤ Cκ^{−7}e^{−γ₂|b|/2},

  ⟨ψ_b,ψ_±⟩ = ±tβ_b+O(t²κ^{−C′}e^{−γ₂|b|/8}),

and for |b| > B this is true because both terms are O(t²κ^{−C′}e^{−γ₂|b|/8}). So with the real function χ = Σ_{b≠0}β_bψ_b, which does not depend on the sign and has norm ≤ Cκ^{−7}, we have ψ_± = ψ±tχ+O(t²κ^{−C′}) in ℓ²(ℤ).

*(d) Conclusion.* By the eigenvalue equations for ψ_± and (3.11)

  (ℰ(x+t)−ℰ(x−t))⟨ψ_−,ψ_+⟩ = (sin(2πt)/π)⟨ψ_−,h′(x)ψ_+⟩ = (sin(2πt)/π)[ℰ′(x)+O(t²κ^{−C′})],

because the terms of order t, t⟨ψ,h′(x)χ⟩−t⟨χ,h′(x)ψ⟩, cancel. On the left ⟨ψ_−,ψ_+⟩ ≥ ½, and |ℰ(x+t)−ℰ(x−t)| ≥ c(2t)^{5/2} by (3.9), since x±t lie in the same half period (dist(x,½ℤ) ≥ κ/2 > t). So |ℰ′(x)| ≥ ct^{3/2}−Ct²κ^{−C′}. Take r = c″κ^{2C′} with a small constant c″. ∎

**3.4 A count.** For q₀ ≥ 1 and every interval J ⊂ [0,1]: #{k ∈ ℤ : q₀ < |k| ≤ 2q₀, {kω} ∈ J} ≤ C(q₀|J|+q₀^{1/101}).  (3.14)

Proof. Let q ≤ q₀ < q⁺ be consecutive denominators of convergents p/q of ω. From c₀q^{−τ} ≤ ‖qω‖\_𝕋 < 1/q⁺ we get q ≥ (c₀q₀)^{1/τ}. As |ω−p/q| < q^{−2}, for q consecutive integers k the points kω lie within 1/q of q different points of a translate of q^{−1}ℤ mod 1, and at most q|J|+3 of them lie in J. The set q₀ < |k| ≤ 2q₀ is covered by 2q₀/q+4 blocks of q consecutive integers; (2q₀/q+4)(q|J|+3) ≤ 6q₀|J|+6q₀/q+12, and q₀/q ≤ Cq₀^{1−1/τ} = Cq₀^{1/101}. ∎

## 4. The energy curve is not flat in the coordinate 𝒩

ω, λ are as in Section 3. From now on the constants may also depend on m (through E_max = 4+m).

**Proposition 4.1.** Let |E| ≤ E_max, μ ∈ [−1,1], β ∈ ℝ, 0 < p ≤ ½, 0 < ε ≤ ½,

  X = {x ∈ Σ : dist(E−x,Σ) ≤ ε, |𝒩(E−x)−β−μ𝒩(x)| ≤ ε}, 𝔬 = min{1, max(|E|,|1+μ|,|1−β|)} > 0.

If d𝒩(X) ≥ p, then log(1/ε) ≤ C(1+log(1/𝔬))²(log(1/p))^{44}.

(So the curve {(x,y) ∈ Σ×Σ : x+y = E}, drawn in the coordinates (𝒩(x),𝒩(y)), is not close to a segment. The exception E = 0, μ = −1, β = 1, where X = Σ because 𝒩(−x) = 1−𝒩(x), is the resonance on the antidiagonals; therefore an offset 𝔬 is needed.)

**Proof.** *Case μ ≥ ½.* The function x ↦ 𝒩(E−x)−β−μ𝒩(x) is nonincreasing, and between x < x′ it decreases by at least μ(𝒩(x′)−𝒩(x)). So 𝒩(X) lies in an interval of length ≤ 4ε. The image of d𝒩 under 𝒩 is Lebesgue measure on [0,1]; hence p ≤ 4ε and log(1/ε) ≤ log(4/p) ≤ 3log(1/p).

*Case μ < ½.* Put A = log(1/ε) (we may assume A ≥ e), 𝓛 = log(1/p)+log A, and with a large constant 𝖢

  k₁ = ⌈𝖢𝓛²⌉, r₀ = 𝖢^{−3}𝓛^{−6}, n = ⌈A/5⌉.

𝖢 is fixed in Step 6; constants C, c do not depend on 𝖢 unless this is said. We show

  A ≤ C(𝖢)(1+log(1/𝔬))𝓛^{44}.  (4.1)

This implies the claim: if log A ≤ log(1/p), then 𝓛 ≤ 2log(1/p); otherwise A ≤ C(1+log(1/𝔬))(2log A)^{44} ≤ C(1+log(1/𝔬))A^{1/2}, so A ≤ C(1+log(1/𝔬))², and log(1/p) ≥ log 2. We may assume A ≥ C₃𝓛² with C₃ large depending on 𝖢, because otherwise (4.1) holds. In particular n ≥ 4k₁.

*Step 1 (a holomorphic function that is small on X).* X ≠ ∅ gives |β| ≤ 3. For Im z > 0 let w₂(z) = conj(w(E−z̄)); by (3.4) w₂(x) = l(E−x)−log 2−iπ(1−𝒩(E−x)) on ℝ. Let G = w₂+μw+(1+μ)log 2+iπ(1−β−μ). Then on ℝ

  Re G(x) = l(E−x)+μl(x), Im G(x) = π(𝒩(E−x)−β−μ𝒩(x)).

So |G| ≤ Cε^{2/5} on X, by (3.5) and l = 0 on Σ. All functions are locally 2/5-Hölder on {Im z ≥ 0}.

*Step 2 (localization, two special gaps).* Let ν = d𝒩. Cover [−2,2] by C/r₀ intervals of length r₀/8. For one of them, [x₀−r₀/16,x₀+r₀/16] with |x₀| ≤ 2, the compact set X₀ = X∩[x₀−r₀/16,x₀+r₀/16] has ν(X₀) ≥ cr₀p. Let I₀ = (x₀−2r₀,x₀+2r₀). Consider two families of gaps: the gaps G of Σ, and the sets E−G. We choose gaps G′, G″ of Σ (or the empty set), and denote by 𝔫′, 𝔫″ the values of 𝒩 on them (½ for the empty set), such that

  G′ and E−G″ are the only members of order ≤ 4k₁ of the two families that can meet I₀.  (4.2)

If |E| > r₀: on I₀ the functions 𝒩(x) and 𝒩(E−x) vary by at most Cr₀^{2/5} = C𝖢^{−1.2}𝓛^{−2.4}, whereas by (3.3) the values of 𝒩 on two different gaps of order ≤ 4k₁ differ by ≥ ck₁^{−τ} ≥ c(𝖢𝓛²)^{−1.01}, which is larger if 𝖢 is large. So at most one member of order ≤ 4k₁ of each family meets I₀; take these. If |E| ≤ r₀: by the same argument at most one gap of Σ of order ≤ 4k₁ meets (x₀−3r₀,x₀+3r₀); let G′ be this gap (or ∅), and G″ = −G′, 𝔫″ = 1−𝔫′. By symmetry −G is a gap of the same order as G. If E−G has order ≤ 4k₁ and meets I₀, then −G meets I₀−E ⊂ (x₀−3r₀,x₀+3r₀), so −G = G′ and G = G″. This is (4.2).

*Step 3 (reflection).* On {Im z ≥ 0} let v = w+log 2−iπ(1−𝔫′), v₂ = w₂+log 2+iπ(1−𝔫″), so on ℝ

  v(x) = l(x)+iπ(𝔫′−𝒩(x)), v₂(x) = l(E−x)+iπ(𝒩(E−x)−𝔫″).

For Im z < 0 put v(z) = −conj(v(z̄)), v₂(z) = −conj(v₂(z̄)). On Σ the function v is purely imaginary, so v is continuous across Σ. On G′ it is real, so v changes sign there and v² is continuous across G′. On another gap the boundary values are ±l+iπ(𝔫′−𝒩), so v² has the jump (value from above minus value from below) 4πi(𝔫′−𝒩(x))l(x). In the same way v₂² is continuous across ℝ except on the sets E−G with G ≠ G″, where the jump is 4πi(𝒩(E−x)−𝔫″)l(E−x). A computation gives G = v₂+μv+c′ with c′ = iπ(𝔫″−β−μ𝔫′), |c′| ≤ 5π. Let

  Π = ∏\_{ς,ς′=±1}(ςv₂+ς′μv+c′) = c′⁴−2c′²(v₂²+μ²v²)+(v₂²−μ²v²)².

So Π is a polynomial in v² and v₂². Its boundary value from above satisfies |Π(x+i0)| ≤ C|G(x)| ≤ Ce^{−2A/5} for x ∈ X.

*Step 4 (removal of the short gaps).* For |k| > n let j_k be the jump of v² on G_k, extended by 0. By (3.5) j_k is 2/5-Hölder on ℝ with a uniform constant and |j_k| ≤ C|G_k|^{2/5}. Hence g_k(z) = (2πi)^{−1}∫j_k(s)(s−z)^{−1}ds, z ∉ ℝ, is continuous up to ℝ from both sides, has the jump j_k, and |g_k| ≤ C|G_k|^{2/5}. [Bound: let h′ = |G_k|, x = Re z. If dist(x,G_k) ≥ h′ it is clear. Otherwise write 2πig_k(z) = ∫\_{|s−x|≤3h′}(j_k(s)−j_k(x))(s−z)^{−1}ds+j_k(x)∫\_{|s−x|≤3h′}(s−z)^{−1}ds; the last integral has modulus ≤ π.] By (3.2) Σ_{|k|>n}|g_k| ≤ CΣ_{|k|>n}e^{−2|k|} ≤ Ce^{−2A/5}. Let V = v²−Σ_{|k|>n}g_k, let V₂ be v₂² minus the analogous sum for the sets E−G_k, |k| > n, and Π_n = c′⁴−2c′²(V₂+μ²V)+(V₂−μ²V)².

The gaps G′, G″ have order ≤ 4k₁ ≤ n. By (4.2) the boundary values of V, V₂ from above and from below agree at all points of I₀ that are in no member of order in (4k₁,n] of the two families. So V, V₂, Π_n extend holomorphically to D(x₀,r₀) minus the closures of the finitely many members of order in (4k₁,n] that meet I₀. Moreover, with a constant B:

  |Π|, |Π_n| ≤ B, |Π−Π_n| ≤ Ce^{−2A/5} on D(x₀,r₀)∖ℝ; |Π_n(x)| ≤ Be^{−2A/5} at the points x ∈ X₀ that are in none of these closures.  (4.3)

*Step 5 (barrier).* Let s number the members of order k_s ∈ (4k₁,n] of both families that meet I₀, y_s the midpoint, and η_s = e^{−2.5k_s}. By (3.2) and since k₁ is large, the closure of the gap lies in the open disc D(y_s,η_s), and η_s ≤ r₀/100. Let Ω = D(x₀,r₀)∖(X₀∪∪\_s closure of D(y_s,η_s)). Then u = log(|Π_n|/B) ≤ 0 is subharmonic in Ω. Let ν₀ = ν|\_{X₀}/ν(X₀) and P(z) = ∫log|z−t|^{−1}dν₀(t). As ν₀(I) ≤ C|I|^{2/5}/ν(X₀) for intervals I, P is continuous on ℂ and P ≤ Λ := (5/2)log(1/ν(X₀))+C. Put

  p_s(z) = log(8r₀/|z−y_s|)/log(8r₀/η_s), Φ = P−log(16/(15r₀))−ΛΣ_sp_s.

Φ is harmonic in Ω. In D(x₀,r₀) all p_s > 0, because |z−y_s| ≤ 4r₀. On the boundary of Ω:
- if |z−x₀| = r₀, then |z−t| ≥ 15r₀/16 on X₀, so P ≤ log(16/(15r₀)) and Φ ≤ 0;
- if z lies in the closure of some D(y_s,η_s), then p_s(z) ≥ 1 and Φ ≤ P−Λ ≤ 0 (here and in the next line log(16/(15r₀)) ≥ 0 is used; r₀ ≤ 1);
- at the other points of X₀, Φ ≤ Λ, and limsup u ≤ −2A/5 by (4.3).

So limsup(u+(2A/(5Λ))Φ) ≤ 0 at every boundary point, and by the maximum principle

  log(|Π_n|/B) ≤ −(2A/(5Λ))Φ in Ω.  (4.4)

*Step 6 (Π is small above X₀).* Let D₁ = D(x₀+ir₀/8,r₀/64). For z ∈ D₁, t ∈ X₀ we have |z−t| ≤ 13r₀/64, so P−log(16/(15r₀)) ≥ log(64·15/(13·16)) > 1.5. Next |z−y_s| ≥ 7r₀/64, and log(8r₀/η_s) ≥ 1.25k_s because log(1/r₀) = 3log 𝖢+6log 𝓛 ≤ k₁ for 𝖢 large; so p_s(z) ≤ 4/k_s. If G_k meets I₀, then {kω} ∈ 𝒩(I₀), and if E−G_k meets I₀, then {kω} ∈ 𝒩(E−I₀); these are intervals of length ≤ Cr₀^{2/5}. By (3.14) on the dyadic blocks from 4k₁ to n

  Σ_s1/k_s ≤ C(r₀^{2/5}log n+k₁^{−100/101}).

Here log n ≤ C𝓛, Λ ≤ (5/2)log(1/(cr₀p))+C ≤ C(1+log 𝖢)𝓛. Hence ΛΣ_sp_s ≤ C(1+log 𝖢)𝓛(𝖢^{−1.2}𝓛^{−1.4}+𝖢^{−100/101}𝓛^{−200/101}) ≤ ½ on D₁ if 𝖢 is large enough. Now 𝖢 is fixed, and constants may depend on it. Thus Φ ≥ 1 on D₁, D₁ ⊂ Ω, and by (4.4), (4.3)

  |Π| ≤ Be^{−2A/(5Λ)}+Ce^{−2A/5} ≤ Ce^{−cA/𝓛} on D₁.

*Step 7 (one factor is small high above the axis).* At each point of D₁ one of the four factors of Π is ≤ Ce^{−cA/(4𝓛)}. So for one choice of signs Q = ςv₂+ς′μv+c′ satisfies |Q| ≤ Ce^{−cA/𝓛} on a subset of D₁ of area ≥ |D₁|/4. Q is holomorphic in the whole upper half-plane, and |Q| ≤ B₁ for |z−x₀| < 4, Im z > 0. There 𝒱 = log(B₁/|Q|) ≥ 0 is superharmonic (or Q ≡ 0, which Step 8 excludes). For z ∈ D₁ the disc D(z,r₀/32) contains D₁ and lies in the upper half-plane, so 𝒱(z) ≥ ¼·(mean of 𝒱 over D₁) ≥ cA/𝓛; here A/𝓛 ≥ C₃𝓛 is large.

Let D^{(j)} = D(x₀+i2^jr₀/8,2^jr₀/64), so D^{(0)} = D₁, and let J be such that Y = 2^Jr₀/8 ∈ [1,2). If z ∈ D^{(j+1)}, then the disc of centre z and radius 11·2^jr₀/64 contains D^{(j)} and lies in the upper half-plane and in {|z−x₀| < 1.9Y < 4}; hence inf_{D^{(j+1)}}𝒱 ≥ 121^{−1}inf_{D^{(j)}}𝒱. As 121^{−J} ≥ cr₀⁷ (log₂121 < 7),

  |Q| ≤ B₁exp(−cr₀⁷A/𝓛) on D(x₀+iY,1/8), Y ∈ [1,2).  (4.5)

*Step 8 (Q is not small there).* We show

  sup{|Q(z)| : |z−x₀−iY| < 1/8} ≥ c·min(𝔬,r₀).  (4.6)

Then (4.5) gives r₀⁷A/𝓛 ≤ C(1+log(1/𝔬)+log(1/r₀)), and as r₀^{−7}𝓛 ≤ C𝓛^{43}, log(1/r₀) ≤ C𝓛, this is (4.1).

*Compactness.* Let 𝒫 be the set of all symmetric probability measures on [−2,2] with the weak-\* topology; it is compact and contains d𝒩 for all ω, λ. For ν ∈ 𝒫 and Im z > 0 let m_ν(z) = ∫(z−s)^{−1}dν(s), w_ν(z) = ∫log(z−s)dν(s), and for real E let m_{ν,E}(z) = (m_ν(z−E)−m_ν(z))/E, m_{ν,0} = −m_ν′. These functions are continuous in (ν,E,z). Near ∞ we have m_ν(z) = z^{−1}+O(|z|^{−3}) and m_{ν,E}(z) = z^{−2}+O(|z|^{−3}). So for real (α₁,α₂) ≠ 0 the function α₁m_ν+α₂m_{ν,E} does not vanish identically on an open set, and by compactness (in ν ∈ 𝒫, |E| ≤ E_max, max|α_i| = 1, |x₀| ≤ 2, 1 ≤ Y ≤ 2)

  sup{|α₁m_ν+α₂m_{ν,E}| : |z−x₀−iY| < 1/16} ≥ c·max(|α₁|,|α₂|).

In the same way, since w_ν is not constant on any open set, for κ′ ∈ [−1,1] and ς = ±1

  sup{|α₁(w_ν+log 2−iπκ′)+ςiπα₂| : |z−x₀−iY| < 1/8} ≥ 2c₂max(|α₁|,|α₂|), c₂ > 0.  (4.7)

Write m, m_E for ν = d𝒩. Since d𝒩 is symmetric, w₂′(z) = ∫(z−E+s)^{−1}d𝒩(s) = m(z−E). With μ′ = ςς′μ we get ςQ′(z) = m(z−E)+μ′m(z) = (1+μ′)m(z)+E·m_E(z), and by Cauchy's estimate

  sup{|Q(z)| : |z−x₀−iY| < 1/8} ≥ c·max(|1+μ′|,|E|).  (4.8)

If |E| > r₀, this gives (4.6). Let |E| ≤ r₀. If ςς′ = −1, then 1+μ′ = 1−μ ≥ ½ and (4.8) gives (4.6). Let ς = ς′. By symmetry w(−z̄) = conj(w(z))+iπ, so w₂(z) = w(z−E)−iπ. Inserting this and 𝔫″ = 1−𝔫′ we find

  ςQ(z) = [w(z−E)−w(z)]+(1+μ)(w(z)+log 2−iπκ′)+ςiπ(1−β), κ′ = 1−𝔫′+ς𝔫′ ∈ [−1,1].

Here |w(z−E)−w(z)| ≤ 2|E| for Im z ≥ ½. Put α = max(|1+μ|,|1−β|). If 2|E| ≤ c₂α, then by (4.7) sup|Q| ≥ c₂α ≥ c𝔬. If 2|E| > c₂α, then sup|Q| ≥ c|E| ≥ c′𝔬 by (4.8). ∎

## 5. Good sites; large deviations for the free operator

**5.1 Definitions.** Let H = ϰΔ+V on ℓ²(ℤ²), 0 < ϰ ≤ 1, Δ the sum over the four neighbours, V a real bounded potential; E ∈ ℝ, x ∈ ℤ², M ≥ 1. Put

  𝒥_{M,γ}(x;H,E) = min{‖(H−E)g−δ_x‖²+e^{−2γM−2M^b}‖g‖² : g real, supp g ⊂ Q_M(x)}.

For (H,E) the site x is called *M-good* if 𝒥_{M,γ_M}(x;H,E) ≤ e^{−2γ_MM}; *fairly M-good* if 𝒥_{M,γ_M}(x;H,E) ≤ 2e^{−2γ_MM}; *weakly M-good* if there is a real g with supp g ⊂ Q_M(x), ‖(H−E)g−δ_x‖ ≤ 2e^{−γ_MM}, ‖g‖ ≤ 2e^{M^b}. Only V on Q_M(x) matters. Immediate facts:

(5.1) M-good ⇒ fairly M-good. If x is fairly M-good for (H,E) and sup_{Q_M(x)}|V−V′|+|E−E′| ≤ ¼e^{−γ_MM−M^b}, then x is weakly M-good for (ϰΔ+V′,E′). If 𝒥_{M,γ₃}(x;H,E) ≤ ¼e^{−2γ₃M}, then x is M-good. [The minimizer g of 𝒥_{M,γ_M} has ‖(H−E)g−δ_x‖ ≤ √2e^{−γ_MM}, ‖g‖ ≤ √2e^{M^b}. The minimizer of 𝒥_{M,γ₃} has ‖g‖ ≤ ½e^{M^b}, so 𝒥_{M,γ_M} ≤ ¼e^{−2γ₃M}+¼e^{−2γ_MM} ≤ e^{−2γ_MM}.]

(5.2) If x is weakly M-good for (H,E) and (H−E)ψ = 0 at all points of Q_M(x), then |ψ(x)| ≤ 2(2M+3)e^{−γ_MM}max_{Q_{M+1}(x)}|ψ|. [ψ(x) = ⟨δ_x−(H−E)g,ψ⟩+⟨g,(H−E)ψ⟩, the last term is 0, and δ_x−(H−E)g lives on Q_{M+1}(x).]

(5.3) 𝒥_{M,γ}(n;H_{ω,θ,W},E) = 𝒥_{M,γ}(0;H_{ω,θ+nω,W(n+·)},E), θ+nω := (θ₁+n₁ω,θ₂+n₂ω).

(5.4) Let T be the restriction of H−E to functions supported in Q_M(x) and κ₀² = e^{−2γM−2M^b}. Then 𝒥_{M,γ}(x;H,E) = det[[1,δ_x^⊤T],[T^⊤δ_x,T^⊤T+κ₀²]]/det(T^⊤T+κ₀²) (Schur complement). Numerator and denominator are polynomials of degree ≤ 2(2M+1)² in the numbers V(y)−E, y ∈ Q_M(x), and the denominator is positive. In particular 𝒥 is continuous in V and E.

**5.2 Localized eigenfunctions give good sites.**

**Lemma 5.1.** Let M ≥ C, κ ≥ e^{−6γ₃M}, x, y ∈ DC_ω(κ), |E| ≤ E_max, |ℰ(x+aω)+ℰ(y+cω)−E| ≥ e^{−M^b/2} for all |a|,|c| ≤ M/4, and |θ₁−x|+|θ₂−y| ≤ e^{−5γ₃M}. Then 𝒥_{M,γ₃}(0;H_{ω,θ,0},E) ≤ ¼e^{−2γ₃M}.

Proof. Let χ = 1_{[−M,M]} on ℤ, H′ = h(x)⊗1+1⊗h(y) and

  g = Σ_{|a|,|c|≤M/4}ψ_a^x(0)ψ_c^y(0)(ℰ(x+aω)+ℰ(y+cω)−E)^{−1}(χψ_a^x)⊗(χψ_c^y), supp g ⊂ Q_M(0).

By orthonormality ‖g‖ ≤ e^{M^b/2}. In (3.10) κ^{−2} ≤ e^{12γ₃M} and γ₂ = 100γ₃. For |a| ≤ M/4 the functions (1−χ)ψ_a^x and [h(x),χ]ψ_a^x live at distance ≥ 3M/4 from a, so their norms are ≤ e^{−60γ₃M}; moreover Σ_{|a|>M/4}|ψ_a^x(0)|² ≤ ½e^{−25γ₃M}. The same holds for y. Hence (H′−E)g = Σ_{|a|,|c|≤M/4}ψ_a^x(0)ψ_c^y(0)ψ_a^x⊗ψ_c^y+O(M²e^{M^b/2−60γ₃M}), and by completeness (Lemma 3.2) ‖(H′−E)g−δ₀‖ ≤ 2e^{−12γ₃M}. Replacing (x,y) by θ changes the potential by ≤ 2πe^{−5γ₃M}. So ‖(H_{ω,θ,0}−E)g−δ₀‖ ≤ e^{−4γ₃M} and 𝒥_{M,γ₃}(0;H_{ω,θ,0},E) ≤ e^{−8γ₃M}+e^{−2γ₃M−M^b} ≤ ¼e^{−2γ₃M}. ∎

**5.3 Large deviations.** For 𝔬 > 0, M ≥ 1 let

  𝔉_M(𝔬) = {θ ∈ ℝ² : |‖θ₁+aω‖\_𝕋+‖θ₂+cω‖\_𝕋−½| ≤ 𝔬 for some integers |a|,|c| ≤ M/4}.

(5.5) If θ ∈ 𝔉_M(𝔬), then ‖θ₁±θ₂+jω−½‖\_𝕋 ≤ 𝔬 for some sign ± and some |j| ≤ M/2. [‖z₁‖\_𝕋+‖z₂‖\_𝕋 ≡ ς₁z₁+ς₂z₂ mod 1 for suitable signs, and ‖−z−½‖\_𝕋 = ‖z−½‖\_𝕋.]

**Proposition 5.2.** For M ≥ C the following statement (F)\_M holds: for |E| ≤ E_max, e^{−M^{1/5}} ≤ 𝔬 ≤ 1, θ ∈ ℝ² and e ∈ ℝ² with ⅛ ≤ max(|e₁|,|e₂|) ≤ 8, the set of all t ∈ [0,1] with

  𝒥_{M,γ₃}(0;H_{ω,θ+te,0},E) > ¼e^{−2γ₃M}, and (|E| ≥ 𝔬 or θ+te ∉ 𝔉_M(𝔬)),

has measure ≤ e^{−M^{σ₀}}.

Proof. Suppose that this set T_bad has measure > p₀ = e^{−M^{σ₀}}. The statement is symmetric in the two particles; let |e₁| ≥ |e₂|. Put κ = e^{−6γ₃M}. By (3.6) the set T′ of all t ∈ T_bad with x := θ₁+te₁ ∈ DC_ω(κ) has measure ≥ p₀/2, and for t ∈ T′ there is y ∈ DC_ω(κ) with |y−(θ₂+te₂)| ≤ Cκ ≤ e^{−5γ₃M}. By Lemma 5.1 there are |a|,|c| ≤ M/4 with |ℰ(x+aω)+ℰ(y+cω)−E| < e^{−M^b/2}.

There are ≤ M² pairs (a,c). Also ‖x+aω‖\_𝕋 = ς₁(x+aω−m₁), ‖θ₂+te₂+cω‖\_𝕋 = ς₂(θ₂+te₂+cω−m₂) with signs ς_i and integers m_i that take ≤ C values for t ∈ [0,1] and fixed a, c. So there is T″ ⊂ T′ of outer measure ≥ cp₀M^{−2} on which a, c, ς_i, m_i do not depend on t. For t ∈ T″ let s = ℰ(x+aω), r = ℰ(y+cω), both in Σ. By (3.8)

  𝒩(s) = 1−2‖θ₁+te₁+aω‖\_𝕋, 𝒩(r) = 1−2‖θ₂+te₂+cω‖\_𝕋+O(κ),

and elimination of t gives 𝒩(r) = β+μ𝒩(s)+O(κ) with μ = ς₂e₂/(ς₁e₁) ∈ [−1,1] and β independent of t. As |r−(E−s)| < e^{−M^b/2}, we have dist(E−s,Σ) < e^{−M^b/2} and |𝒩(E−s)−𝒩(r)| ≤ Ce^{−M^b/5} by (3.1). So s belongs to the set X of Proposition 4.1 with ε = e^{−M^b/6}. The set 𝒩(X) contains the image of T″ under an affine map with factor ±2e₁, |2e₁| ≥ ¼. As 𝒩 maps d𝒩 to Lebesgue measure and 𝒩^{−1}(𝒩(X))∖X lies in the union of the closures of the gaps, a d𝒩-null set, d𝒩(X) = |𝒩(X)| ≥ p := cp₀M^{−2}.

*Claim: max(|E|,|1+μ|,|1−β|) ≥ 𝔬/2.* This is clear if |E| ≥ 𝔬. Otherwise θ+te ∉ 𝔉_M(𝔬) for t ∈ T″, so 2𝔬 < |2‖θ₁+te₁+aω‖\_𝕋+2‖θ₂+te₂+cω‖\_𝕋−1| ≤ |1−𝒩(s)−𝒩(r)|+Cκ ≤ |1−β|+|1+μ|+Cκ, and Cκ ≤ 𝔬.

Now log(1/p) ≤ 2M^{σ₀}, and Proposition 4.1 gives M^b/6 ≤ C(1+log(2/𝔬))²(2M^{σ₀})^{44} ≤ CM^{2/5+0.44}. This is false for M ≥ C, because b = 0.95. ∎

## 6. Three tools

**Lemma 6.1 (Cartan type).** Let f be holomorphic in D(0,1), |f| ≤ e^Ξ there, Ξ ≥ 1, and |f(z₁)| ≥ e^{−Ξ} for some z₁ ∈ ℂ, |z₁| ≤ 1/8. Then |{s ∈ [−1/8,1/8] : |f(s)| < e^{−30KΞ}}| ≤ 2e^{−K} for all K ≥ 1.

**Proof.** Let ζ₁,…,ζ_q be the zeros in D(z₁,3/4). Jensen's formula in the discs D(z₁,r), r ↑ 7/8, gives q·log(7/6) ≤ 2Ξ, so q ≤ 13Ξ. Let r₁ = 3/4 and B(z) = ∏\_jr₁(z−ζ_j)/(r₁²−(z−z₁)conj(ζ_j−z₁)). Then f/B has no zeros in D(z₁,r₁), |f/B| ≤ e^Ξ, |(f/B)(z₁)| ≥ e^{−Ξ}. Harnack's inequality for Ξ−log|f/B| ≥ 0 (value ≤ 2Ξ at z₁, factor (r₁+¼)/(r₁−¼) = 2 on |z−z₁| ≤ ¼) gives log|f/B| ≥ −3Ξ on [−1/8,1/8]. There |r₁²−(s−z₁)conj(ζ_j−z₁)| ≤ r₁(r₁+¼) = r₁, so |B(s)| ≥ |P(s)|, P(s) = ∏\_j(s−ζ_j). By Hölder ∫\_{−1/8}^{1/8}|P|^{−1/(2q)}ds ≤ sup_ζ∫\_{−1/8}^{1/8}|s−ζ|^{−1/2}ds ≤ 2, so |P| ≥ e^{−2qK} outside a set of measure ≤ 2e^{−K}. Outside this set |f| ≥ e^{−3Ξ−26KΞ}. ∎

**Lemma 6.2 (Wegner type).** Let H(s) = ϰΔ+V(·,s), 0 < ϰ ≤ 1, and 𝖤(s) be real for s in an interval I, and S = Q_L(y). Suppose that for all s₀ ∈ I, n ∈ S the function V(n,·)−𝖤(·) extends holomorphically to D(s₀,1) with modulus ≤ C_V. Let M̃ ≥ M₀ ≥ C₇log(2L+3), e^{−2γ₃M₀} ≤ |I| ≤ 2, and 𝔪 ≥ 1 be such that
- (W1) for every s ∈ I at most 𝔪 sites of S are not weakly M₀-good for (H(s),𝖤(s));
- (W2) every interval I′ ⊂ I with |I′| ≥ e^{−4γ₃M₀} contains a point s₁ such that all sites of S are weakly M̃-good for (H(s₁),𝖤(s₁)).

Then for every K ≥ 1 there is a set of s ∈ I of measure ≤ 40e^{−K} outside which ‖(H(s)−𝖤(s))u‖ ≥ exp(−C₇K𝔪M̃)‖u‖ for all u supported in S. C₇ depends only on C_V.

**Proof.** If n is weakly M-good for (H,E) and u is supported in S, then u(n) = ⟨g,(H−E)u⟩−⟨(H−E)g−δ_n,u⟩, so

  |u(n)| ≤ 2e^{M^b}‖(H−E)u‖+2e^{−γ_MM}‖u‖.  (6.1)

Let T(s) be the restriction of H(s)−𝖤(s) to functions supported in S and A(s) = T(s)^⊤T(s), so ⟨u,A(s)u⟩ = ‖(H(s)−𝖤(s))u‖² for real s and u. A(·) is holomorphic in D(s₀,1), ‖A‖ ≤ C, ‖A(s)−A(s₀)‖ ≤ C_A|s−s₀| for |s−s₀| ≤ ½, where C_A ≥ 1.

Fix s₀ ∈ I, let η = e^{−γ₃M₀}, r = η²/(4C_A), let 𝖧₀ be the spectral subspace of A(s₀) for [0,η²], 𝖧₁ its orthogonal complement, d = dim 𝖧₀. For u ∈ 𝖧₀ sum the squares of (6.1) with M = M₀ over the weakly M₀-good sites: the restriction of u to these sites has norm ≤ (2L+1)(2e^{M₀^b−γ₃M₀}+2e^{−γ₃M₀/2})‖u‖ ≤ ½‖u‖. So a function in 𝖧₀ that vanishes on the other sites is 0, and d ≤ 𝔪 by (W1).

Write A(s) in blocks A_{ij}(s) with respect to 𝖧₀⊕𝖧₁. As A₁₁(s₀) ≥ η², A₀₁(s₀) = 0, we have for |s−s₀| < r: ‖A₁₁(s)^{−1}‖ ≤ 2η^{−2}, ‖A₀₁(s)‖, ‖A₁₀(s)‖ ≤ η²/4. The Schur complement 𝖲(s) = A₀₀−A₀₁A₁₁^{−1}A₁₀ is a holomorphic d×d matrix with ‖𝖲(s)‖ ≤ C, so f = det 𝖲 satisfies |f| ≤ C^𝔪 on D(s₀,r). As |I| ≥ r, the interval I∩[s₀−r/8,s₀+r/8] has length ≥ r/8 ≥ e^{−4γ₃M₀}, so it contains a point s₁ as in (W2). Summing the squares of (6.1) with M = M̃ over S we get ‖u‖ ≤ 4(2L+1)e^{M̃^b}‖(H(s₁)−𝖤(s₁))u‖ ≤ e^{M̃}‖(H(s₁)−𝖤(s₁))u‖, that is ‖A(s₁)^{−1}‖ ≤ e^{2M̃}. As 𝖲^{−1} is a block of A^{−1}, |f(s₁)| ≥ e^{−2M̃𝔪}.

Lemma 6.1 for z ↦ f(s₀+rz) with Ξ = C𝔪M̃ gives |f(s)| ≥ e^{−CK𝔪M̃} on [s₀−r/8,s₀+r/8] outside a set of measure ≤ 2re^{−K}. For such s ∈ I: ‖𝖲^{−1}‖ ≤ ‖𝖲‖^{d−1}/|f| ≤ e^{CK𝔪M̃}, and by the block formula for the inverse ‖A(s)^{−1}‖ ≤ 4‖𝖲(s)^{−1}‖+4η^{−2} ≤ e^{CK𝔪M̃}. So ‖(H(s)−𝖤(s))u‖² = ⟨u,A(s)u⟩ ≥ e^{−CK𝔪M̃}‖u‖². At most 4|I|/r+1 such intervals cover I; the exceptional sets have total measure ≤ (4|I|/r+1)2re^{−K} ≤ 40e^{−K}. (If d = 0 nothing has to be excluded.) ∎

**Lemma 6.3 (from many good sites of small scales to one good site of scale N).** Let l_j = ⌈N^{c₃(21/20)^j}⌉ for 0 ≤ j ≤ 48, so l₄₈ = N. Let 0 < ε′ ≤ 0.03, H = ϰΔ+V, 0 < ϰ ≤ 1, |V−E| ≤ C_V, N ≥ C(C_V,ε′), and suppose
- (D1) for at most N^{4/5} sites of Q_N(x₀) there is no integer M ∈ [N^{ε′},2N^{0.03}] such that the site is weakly M-good for (H,E);
- (D2) for every square S = Q_L(y) ⊂ Q_N(x₀) with l₀ ≤ L ≤ N: ‖(H−E)u‖ ≥ e^{−L^{0.9}}‖u‖ for all u supported in S.

Then x₀ is N-good for (H,E).

**Proof.** Let β′ = ½γ₃(1+½(2N^{0.03})^{−ϖ}). For the M in (D1) γ_M−β′ ≥ ¼γ₃M^{−ϖ}, so γ_MM−β′(M+1) ≥ ¼γ₃M^{1−ϖ}−γ₃ ≥ log(2(2M+3)), and (5.2) shows: if y is weakly M-good and (H−E)f = 0 on Q_M(y), then

  |f(y)| ≤ e^{−β′(M+1)}max_{Q_{M+1}(y)}|f|.  (6.2)

For rates β₀ ≥ β₁ ≥ … ≥ β₄₈ ≥ γ₃/4 defined below, a point y with Q_{l_j}(y) ⊂ Q_N(x₀) is called *j-regular* if |f(y)| ≤ e^{−β_jl_j}max_{Q_{l_j+1}(y)}|f| for all real f with (H−E)f = 0 on Q_{l_j}(y). Let 𝔟_j be the largest number of non-j-regular points y, Q_{l_j}(y) ⊂ Q_N(x₀), with mutual distances > 10l_j.

*j = 0.* Let every site z of Q_{l₀}(y) be weakly M(z)-good for some M(z) as in (D1), and (H−E)f = 0 on Q_{l₀}(y). Put y₀ = y, and as long as |y_i−y|+M(y_i) ≤ l₀ let y_{i+1} be a point of Q_{M(y_i)+1}(y_i) at which |f| is maximal; by (6.2) |f(y_i)| ≤ e^{−β′(M(y_i)+1)}|f(y_{i+1})|. We also stop at y_i if |y_i−y| = l₀+1; so M(y_i) is always defined when it is needed. If this never stops, then f(y) = 0. If it stops at y_i, then Σ_{i′<i}(M(y_{i′})+1) ≥ |y_i−y| > l₀−2N^{0.03}, so |f(y)| ≤ e^{−β′(l₀−2N^{0.03})}max_{Q_{l₀+1}(y)}|f|. Thus y is 0-regular with β₀ = β′(1−2N^{0.03}/l₀) ≥ β′(1−2N^{−ϖ}), as c₃−0.03 > ϖ. Hence 𝔟₀ ≤ N^{4/5} by (D1).

*Step from j to j+1.* Let Q_{l_{j+1}}(y) ⊂ Q_N(x₀) and let z₁,…,z_p be a maximal set of points with mutual distances > 10l_j among the non-j-regular points z with Q_{l_j}(z) ⊂ Q_{l_{j+1}}(y).

*Claim: if p ≤ N^{−ϖ}l_{j+1}/l_j, then y is (j+1)-regular with β_{j+1} = β_j(1−l_j^{−1}−l_jl_{j+1}^{−1}−37N^{−ϖ}).*

(o) Start with the squares Q_{10l_j}(z_i). As long as two squares of the collection have distance ≤ 10l_j, replace them by one square that contains both; its radius can be taken ≤ the sum of the two radii +5l_j+1. We end with squares S_i = Q_{r_i}(ζ_i), at most p in number, with mutual distances > 10l_j, r_i ≥ 10l_j, Σr_i ≤ 16pl_j. By maximality they contain all non-j-regular z with Q_{l_j}(z) ⊂ Q_{l_{j+1}}(y). Put S_i⁺ = Q_{r_i+4l_j}(ζ_i). Let f be a solution on Q_{l_{j+1}}(y) and m(r) = max_{Q_r(y)}|f|.

(i) *If S_i⁺ ⊂ Q_{l_{j+1}}(y), then max_{S_i}|f| ≤ ½max_{S_i⁺}|f|.* Let L = r_i+2l_j and u = f·1_{Q_L(ζ_i)}. Then (H−E)u is supported on the ≤ CL points n with |n−ζ_i| ∈ {L,L+1}, and there it is at most 2max|f(n′)| over the n′ with |n′−ζ_i| ∈ {L,L+1}. By (D2) max_{S_i}|f| ≤ ‖u‖ ≤ CL^{1/2}e^{L^{0.9}}max_{n′}|f(n′)|. These n′ are in no S_{i′}, and Q_{l_j+1}(n′) ⊂ S_i⁺; so they are j-regular and |f(n′)| ≤ e^{−β_jl_j}max_{S_i⁺}|f|. Since L ≤ l_{j+1} ≤ 2l_j^{21/20}, L^{0.9} ≤ 2l_j^{0.945}, and CL^{1/2}e^{L^{0.9}−β_jl_j} ≤ ½ for N large.

(ii) Call r ∈ {0,…,l_{j+1}−l_j} *good* if for every i either S_i∩Q_r(y) = ∅ or S_i⁺ ⊂ Q_r(y). *For good r, m(r) ≤ e^{−β_jl_j}m(r+l_j+1).* Let m(r) > 0 be attained at z ∈ Q_r(y). If z ∈ S_i, then S_i⁺ ⊂ Q_r(y) and (i) gives m(r) ≤ ½m(r), which is impossible. So z is in no S_i, hence j-regular.

(iii) If r is not good because of S_i, then |ζ_i−y|−r_i ≤ r < |ζ_i−y|+r_i+4l_j. So at most Σ(2r_i+4l_j) ≤ 37pl_j values r are not good.

(iv) Let r₁ be the smallest good r, r_{i+1} the smallest good r ≥ r_i+l_j+1, up to the last such value r_k ≤ l_{j+1}−l_j. The intervals [r_i,r_i+l_j] and the values that are not good cover {0,…,l_{j+1}−l_j}; so k(l_j+1) ≥ l_{j+1}−l_j−37pl_j. By (ii) |f(y)| = m(0) ≤ e^{−kβ_jl_j}m(l_{j+1}+1), and kl_j ≥ l_{j+1}(1−l_j^{−1}−l_jl_{j+1}^{−1}−37N^{−ϖ}). This proves the claim.

*The site x₀ is 48-regular.* Let y₁,…,y_P be non-(j+1)-regular points with mutual distances > 10l_{j+1}. By the claim each Q_{l_{j+1}}(y_i) contains more than N^{−ϖ}l_{j+1}/l_j non-j-regular points with mutual distances > 10l_j, and points in different squares have distance > 8l_{j+1} ≥ 10l_j. So 𝔟_{j+1} ≤ 𝔟_jN^ϖl_j/l_{j+1}, and 𝔟₄₈ ≤ N^{4/5+48ϖ}l₀/N ≤ 2N^{0.8+0.05+0.0962−1} < 1. Since l_j/l_{j+1} ≤ 2N^{−c₃/20} ≤ 2N^{−ϖ} and l_j^{−1} ≤ N^{−c₃}, the rate is β₄₈ ≥ γ′ := β′(1−CN^{−ϖ}).

*End.* Let g minimize ‖(H−E)g−δ_{x₀}‖ over real g with support in Q_N(x₀), and f = δ_{x₀}−(H−E)g. Then f is supported in Q_{N+1}(x₀) and orthogonal to (H−E)g′ for all g′ supported in Q_N(x₀); so (H−E)f = 0 on Q_N(x₀), and ‖f‖² = ⟨f,δ_{x₀}⟩ = f(x₀) ≤ e^{−γ′N}‖f‖. So ‖f‖ ≤ e^{−γ′N}. By (D2) with S = Q_N(x₀), ‖g‖ ≤ e^{N^{0.9}}‖(H−E)g‖ ≤ 2e^{N^{0.9}}. Hence 𝒥_{N,γ_N}(x₀;H,E) ≤ e^{−2γ′N}+4e^{−2γ_NN−2N^b+2N^{0.9}} ≤ e^{−2γ_NN}, because γ′−γ_N = ½γ₃(½(2N^{0.03})^{−ϖ}−N^{−ϖ})−Cβ′N^{−ϖ} ≥ cN^{−0.03ϖ}. ∎

## 7. The operators on the diagonal lines

**7.1 Setting of Sections 7–10.** Fix c₀, λ ≥ λ₁(c₀), φ ∈ ℝ, ω ∈ Ω(φ,c₀) and f with f(k) = 0 for |k| > R, |f| ≤ mλ. Put U(n) = f(n₁−n₂)/λ; for α, β ∈ ℤ∪{±∞} let U^{[α,β]} = U·1_{α≤n₁+n₂≤β}, and let 𝒲 be the set of all these functions. 𝒲 contains U and 0 and is closed under such truncations. For t ∈ ℝ, W ∈ 𝒲 put

  H_t^W = H_{ω,(t,φ+t),W} = h(t)⊗1+1⊗h(φ+t)+W.

It is 1-periodic in t. At scale M a site n is a *strip site* if |n₁−n₂| ≤ 3M, and a *free site* if |n₁−n₂| > 3M. If n is free and M ≥ R, then W = 0 on Q_M(n). For M ≥ R consider the statement

**(L)\_M** For all W ∈ 𝒲, |E| ≤ E_max and all strip sites n at scale M: |{t ∈ [0,1] : n is not M-good for (H_t^W,E)}| ≤ e^{−M^σ}.

**Lemma 7.1 (free sites).** Let M ≥ C, |E| ≤ E_max, |n₁−n₂| ≤ exp(M^{1/6}). Then 𝒥_{M,γ₃}(n;H_t^0,E) ≤ ¼e^{−2γ₃M} for all t ∈ [0,1] outside a set of measure ≤ 2e^{−M^{σ₀}}. So, if n is a free site, it is M-good for (H_t^W,E) for these t and all W ∈ 𝒲.

Proof. By (5.3) 𝒥_{M,γ₃}(n;H_t^0,E) = 𝒥_{M,γ₃}(0;H_{ω,θ(t),0},E), θ(t) = (t+n₁ω,φ+t+n₂ω). Apply Proposition 5.2 with e = (1,1), 𝔬 = e^{−M^{1/5}}. It remains to estimate the set of t with θ(t) ∈ 𝔉_M(𝔬). By (5.5) for such t either ‖2t+φ+(n₁+n₂+j)ω−½‖\_𝕋 ≤ 𝔬 for some |j| ≤ M/2; these t form a set of measure ≤ 2(M+1)𝔬. Or ‖φ−½−(n₁−n₂+j)ω‖\_𝕋 ≤ 𝔬 for some |j| ≤ M/2; this is impossible by (Φ), since c₀(1+exp(M^{1/6})+M)^{−τ} > 𝔬. As 2(M+1)e^{−M^{1/5}} ≤ e^{−M^{σ₀}}, the claim follows. ∎

**Lemma 7.2 (initial scales).** If M ≥ C and λ ≥ e^{2√M}, then (L)\_M holds.

Proof. Let n be a strip site. For y ∈ Q_M(n) the potential of H_t^W at y is

  V_t(y) = 2cosπ(φ−(y₁−y₂)ω)·cos(2πt+π(φ+(y₁+y₂)ω))+W(y).  (7.1)

Here |y₁−y₂| ≤ 5M and |cosπz| ≥ 2‖z−½‖\_𝕋, so by (Φ) the amplitude is ≥ 4c₀(1+5M)^{−τ}. Let δ_M = e^{−√M}. Hence |V_t(y)−E| ≥ δ_M for all y ∈ Q_M(n), for t outside a set of measure ≤ (2M+1)²C(δ_M(1+5M)^τ/c₀)^{1/2} ≤ e^{−M^σ}. For such t let g = Σ_{k=0}^{M}(−1)^k((V_t−E)^{−1}λ^{−1}Δ)^k(V_t−E)^{−1}δ_n. Then supp g ⊂ Q_M(n). As ‖λ^{−1}Δ‖ ≤ 4δ_M², the k-th term has norm ≤ (4δ_M)^kδ_M^{−1}; so ‖g‖ ≤ 2δ_M^{−1}, and (H_t^W−E)g−δ_n is λ^{−1}Δ applied to the last term, with norm ≤ (4δ_M)^M. Hence 𝒥_{M,γ_M}(n;H_t^W,E) ≤ (4e^{−√M})^{2M}+4e^{−2γ_MM−2M^b+2√M} ≤ e^{−2γ_MM}. ∎

(This is the place where large disorder is used: a site with |n₁−n₂| ≤ 3M sees only potentials with an amplitude ≥ cM^{−1.01}, uniformly in λ. The condition is λ ≥ e^{2√M}, and C does not depend on λ.)

**7.2 Counts of bad sites at every phase.**

**Lemma 7.3 (strip sites).** For M ≥ C the statement (L)\_M implies: for all W ∈ 𝒲, |E| ≤ E_max, t ∈ ℝ, j ∈ ℤ, at most M⁶ strip sites n at scale M with |n₁+n₂−j| ≤ exp(M^σ/4) are not fairly M-good for (H_t^W,E).

Proof. Write n = (n₁,n₁+d), |d| ≤ 3M. By (5.3) 𝒥_{M,γ_M}(n;H_t^W,E) = J_{d,w}(t+n₁ω) with

  J_{d,w}(t) = 𝒥_{M,γ_M}(0;h(t)⊗1+1⊗h(φ+dω+t)+w,E), w = W(n+·)|\_{Q_M(0)}.

The function w is determined by d and by the position of the two truncation levels relative to [−2M,2M], so for each d at most (4M+3)² functions w occur. Fix d, w. By (5.4) J_{d,w} is a quotient of two real trigonometric polynomials in t of degree ≤ 2(2M+1)², and the denominator is positive. So 𝒪 = {t ∈ ℝ/ℤ : J_{d,w}(t) > 2e^{−2γ_MM}} is a union of at most 4(2M+1)² open arcs. By (L)\_M, applied to a site with these d and w, |𝒪| ≤ e^{−M^σ}. Let two different sites n, n′ of the lemma with the same d and w be not fairly M-good. If t+n₁ω and t+n₁′ω lie in the same arc, then ‖(n₁−n₁′)ω‖\_𝕋 ≤ e^{−M^σ}; but 0 < |n₁−n₁′| ≤ exp(M^σ/4), so ‖(n₁−n₁′)ω‖\_𝕋 ≥ c₀exp(−1.01M^σ/4), a contradiction. So each arc is visited at most once, and the number of the sites in question is ≤ (6M+1)(4M+3)²·4(2M+1)² ≤ M⁶. ∎

**Lemma 7.4 (free sites).** There is an absolute constant ε_a ∈ (0,1/4] with the following property. Let M ≥ C, |E| ≤ E_max, x ∈ ℤ², M^{1/ε_a} ≤ L ≤ exp(M^{σ₀}/4), 𝔬 ≥ 2e^{−M^{1/5}}.
(i) If 𝔬 ≤ 1 and |E| ≥ 𝔬, then for every θ ∈ ℝ² at most ½L^{4/5} sites n ∈ Q_L(x) are not fairly M-good for (H_{ω,θ,0},E).
(ii) Let 𝔬 ≤ e^{−M^{σ₀}}, |x₁−x₂| ≤ exp(M^{σ₀}/4), and let t ∈ ℝ be such that

  |E| ≥ 𝔬, or ‖2t+φ+jω−½‖\_𝕋 ≥ 𝔬 for all integers j with |j−x₁−x₂| ≤ 2L+M.  (7.2)

Then for every W ∈ 𝒲 at most ½L^{4/5} free sites n ∈ Q_L(x) (free at scale M) are not fairly M-good for (H_t^W,E).

Proof. Let J(θ) = 𝒥_{M,γ_M}(0;H_{ω,θ,0},E). In the potential cos2π(θ₁+n₁ω)+cos2π(θ₂+n₂ω) expand by the addition theorem and replace cos2πθ_i, sin2πθ_i by their Taylor polynomials at 0 of degree M². For θ ∈ [0,1]² this changes the potential by ≤ Ce^{−M²}. Let J^{pol} be the corresponding function. Since 𝒥 ≤ 1 (take g = 0), minimizers satisfy ‖g‖ ≤ e^{γ_MM+M^b}; therefore |J^{pol}−J| ≤ e^{−M²/2} on [0,1]². By (5.4) an inequality J^{pol} ≥ a is a polynomial inequality of degree ≤ CM⁴.

(ii) For free sites W does not matter. Let 𝒜 be the closed set of all θ ∈ [0,1]² with

  J^{pol}(θ) ≥ (3/2)e^{−2γ_MM}, and, in case |E| < 𝔬: ‖θ₁±θ₂+jω−½‖\_𝕋 ≥ 𝔬 for both signs and all |j| ≤ M.

The conditions of the second type are ≤ CM inequalities (θ₁±θ₂+jω−½−q)² ≥ 𝔬² with integers q. So 𝒜 is semialgebraic of degree ≤ CM⁴. Let 𝒜 contain the segment {θ+t′e : 0 ≤ t′ ≤ t₀}, max|e_i| = 1, t₀ ≤ 1. At its points J > e^{−2γ_MM}, hence 𝒥_{M,γ₃}(0;H_{ω,·,0},E) > ¼e^{−2γ₃M} by (5.1), and |E| ≥ 𝔬 or the point is not in 𝔉_M(𝔬/2) by (5.5). So t₀ ≤ e^{−M^{σ₀}} by Proposition 5.2 with 𝔬/2 in place of 𝔬, and every segment in 𝒜 has length ≤ √2e^{−M^{σ₀}} < c₀(2L)^{−τ} ≤ min_{1≤|k|≤2L}‖kω‖\_𝕋.

Let n ∈ Q_L(x) be free and not fairly M-good, and θ(n) = (t+n₁ω,φ+t+n₂ω). Then J(θ(n)) > 2e^{−2γ_MM}. If |E| < 𝔬, then for |j| ≤ M we have ‖θ₁(n)+θ₂(n)+jω−½‖\_𝕋 = ‖2t+φ+(n₁+n₂+j)ω−½‖\_𝕋 ≥ 𝔬 by (7.2), and ‖θ₁(n)−θ₂(n)+jω−½‖\_𝕋 = ‖φ−½−(n₁−n₂+j)ω‖\_𝕋 ≥ c₀(1+2L+|x₁−x₂|+M)^{−τ} ≥ e^{−M^{σ₀}} ≥ 𝔬 by (Φ). So θ(n) ∈ 𝒜+ℤ². With n = x+k, |k| ≤ L, the fractional parts satisfy {θ_i(n)} = {k_iω}+{θ_i(x)}−j_i, j_i ∈ {0,1}. Hence (Q5) with δ₀ = 0.01, applied to the four sets (𝒜−({θ₁(x)},{θ₂(x)})+j)∩[0,1]², j ∈ {0,1}², shows that the number of these n is ≤ CM^{C′}L^{0.78} with an absolute constant C′. This is ≤ ½L^{4/5} if L ≥ M^{1/ε_a}, ε_a is small and M ≥ C.

(i) is proved in the same way, with 𝒜 = {θ ∈ [0,1]² : J^{pol}(θ) ≥ (3/2)e^{−2γ_MM}}; as |E| ≥ 𝔬, no other condition is needed. ∎

## 8. Function theory: quotients with a bounded interlacing defect

Zeros are always counted with multiplicity.

**Lemma 8.1.** Let ρ > 0, 0 < u_\* ≤ ρ/64, and let f, g be holomorphic in D(0,ρ), f ≢ 0, g ≢ 0. Suppose that all zeros of g in D(0,ρ) lie in the real interval [−u_\*,u_\*], and that for some integer 𝗇 ≥ 1

  #{zeros of f in J} ≥ #{zeros of g in J}−𝗇 for every compact interval J ⊂ [−u_\*,u_\*].  (8.1)

Let F = f/g, Ξ ≥ 1, |F| ≤ e^Ξ on the circle |u| = ρ/2, and |F(u₁)| ≥ e^{−Ξ} for some u₁ ∈ ℂ with ρ/32 ≤ |u₁| ≤ ρ/16. Then for every K ≥ 1 there is a set of u ∈ [−ρ/16,ρ/16] of measure ≤ (𝗇+2)ρe^{−K} outside which |F(u)| ≥ exp(−200K(Ξ+𝗇+1)).

(The point is that the number of zeros of g does not occur.)

Proof. Let π₁ ≤ … ≤ π_P be the zeros of g (a finite set, being contained in a compact subset of D(0,ρ)), and n′ = 𝗇+1.

*Step 1 (an injection).* For 1 ≤ i ≤ P−n′ let J_i = [π_i,π_{i+n′}]. We claim that one can choose zeros ζ_i ∈ J_i of f such that no zero is chosen more often than its multiplicity. By Hall's theorem it is enough that for each set 𝓘 of indices the set ∪\_{i∈𝓘}J_i contains at least |𝓘| zeros of f. This union is a disjoint union of compact intervals. Let J be one of them, and let i₋ ≤ i₊ be the smallest and the largest i ∈ 𝓘 with J_i ⊂ J. Then J contains π_{i₋},…,π_{i₊+n′}, that is at least i₊−i₋+1+n′ zeros of g, and by (8.1) at least i₊−i₋+2 zeros of f; this is more than the number of i ∈ 𝓘 with J_i ⊂ J.

*Step 2 (interlacing quotients).* For j = 1,…,n′ let 𝓘_j = {i ≤ P−n′ : i ≡ j mod n′} and Q_j(u) = ∏\_{i∈𝓘_j}(u−ζ_i)/(u−π_i) (Q_j = 1 if 𝓘_j = ∅). Here π_i ≤ ζ_i ≤ π_{i+n′}, so the zeros and the poles of Q_j interlace. Suppose first that all these inequalities are strict. Then

  1/Q_j(u) = 1+Σ_{i∈𝓘_j}c_i/(u−ζ_i), c_i = (ζ_i−π_i)∏\_{i′≠i}(ζ_i−π_{i′})/(ζ_i−ζ_{i′}) > 0, Σc_i = Σ(ζ_i−π_i) ≤ 2u_\*  (8.2)

(for i′ < i both factors of the quotient are positive, for i′ > i both are negative; the sum of the c_i is the coefficient of 1/u at ∞, and the intervals [π_i,ζ_i], i ∈ 𝓘_j, have disjoint interiors). In the same way Q_j(u) = 1−Σc′\_i/(u−π_i) with c′\_i > 0, Σc′\_i = Σ(ζ_i−π_i) ≤ 2u_\*.

*Boole's identity:* |{u ∈ ℝ : |Σc_i/(u−ζ_i)| > Λ}| = 2Σc_i/Λ for Λ > 0. Indeed Σc_i/(u−ζ_i) decreases from +∞ to −∞ between two consecutive ζ_i and from +∞ to 0 to the right of the last one. So {Σc_i/(u−ζ_i) > Λ} is the union of intervals (ζ_i,r_i), where the r_i are all the roots of Λ∏(u−ζ_i)−Σ_ic_i∏\_{i′≠i}(u−ζ_{i′}) = 0. By Vieta Σr_i = Σζ_i+Σc_i/Λ, so the measure is Σc_i/Λ. The set {Σc_i/(u−ζ_i) < −Λ} is treated in the same way.

Hence |{u : 1/|Q_j(u)| > 1+Λ}| ≤ 4u_\*/Λ. If some of the inequalities π_i ≤ ζ_i ≤ π_{i+n′} are not strict, Q_j is, outside a finite set, the pointwise limit of quotients with strict inequalities and points in slightly larger intervals. By Fatou's lemma the last bound stays true, and so do the bounds

  |1/Q_j(u)| ≤ 1+2u_\*/(|u|−u_\*), |Q_j(u)| ≤ 1+2u_\*/(|u|−u_\*) for |u| > u_\*.  (8.3)

With Λ = e^K we get: outside a set of measure ≤ 4n′u_\*e^{−K} we have |Q_j(u)| ≥ (1+e^K)^{−1} ≥ e^{−2K} for all j.

*Step 3 (a holomorphic function).* Let F₁(u) = F(u)∏\_jQ_j(u)^{−1}∏\_{i>P−n′, i≥1}(u−π_i)/ρ. This is f(u)/∏\_{i≤P−n′}(u−ζ_i) times ∏\_{i≤P}(u−π_i)/g(u) times a constant, so F₁ is holomorphic in D(0,ρ). On |u| = ρ/2 we have |1/Q_j| ≤ 2 by (8.3) and |u−π_i| ≤ ρ; so |F₁| ≤ 2^{n′}e^Ξ there and hence in D(0,ρ/2). At u₁ we have |u₁| ≥ ρ/32 ≥ 2u_\*, so |Q_j(u₁)| ≤ 3 and |u₁−π_i|/ρ ≥ 1/64; hence |F₁(u₁)| ≥ e^{−Ξ}192^{−n′} ≥ e^{−Ξ−6n′}. Lemma 6.1 for z ↦ F₁(ρz/2) with Ξ+6n′ in place of Ξ gives |F₁(u)| ≥ e^{−30K(Ξ+6n′)} on [−ρ/16,ρ/16] outside a set of measure ≤ ρe^{−K}. Since |u−π_i| ≤ ρ,

  |F(u)| ≥ |F₁(u)|∏\_j|Q_j(u)| ≥ exp(−30K(Ξ+6n′)−2Kn′) ≥ exp(−200K(Ξ+n′))

outside a set of measure ≤ ρe^{−K}+4n′u_\*e^{−K} ≤ (n′+1)ρe^{−K}. ∎

**Lemma 8.2 (annulus).** There is an absolute constant C₀ with the following property. Let 0 < u_m ≤ ρ/64, let F be holomorphic with |F| ≤ e^Ξ, Ξ ≥ 1, in {u ∈ ℂ : u_m/2 < |u| < ρ}, and let |F(u₁)| ≥ e^{−Ξ} for some u₁ ∈ ℂ with ρ/32 ≤ |u₁| ≤ ρ/16. Then for every K ≥ 1

  |{u ∈ ℝ : u_m ≤ |u| ≤ ρ/16, |F(u)| < exp(−C₀KΞlog(ρ/u_m))}| ≤ C₀ρe^{−K}.

Proof. Let 𝔐(r) = max_{|u|=r}log|F(u)|. By Hadamard's three circles theorem 𝔐 is a convex function of log r. Let r₁ = |u₁|, so 𝔐(r₁) ≥ −Ξ, and 𝔐 ≤ Ξ everywhere. For u_m ≤ r < r₁ convexity on [r,ρ/2] gives 𝔐(r) ≥ −2Ξlog(ρ/2r)/log(ρ/2r₁) ≥ −Ξlog(ρ/u_m), because ρ/2r₁ ≥ 8. For r₁ ≤ r ≤ ρ/16 convexity on [u_m,r] gives 𝔐(r) ≥ −2Ξlog(r/u_m)/log(r₁/u_m) ≥ −4Ξ, because r/r₁ ≤ 2 ≤ r₁/u_m. So 𝔐(r) ≥ −Ξ₂ for u_m ≤ r ≤ ρ/16, where Ξ₂ = Ξlog(ρ/u_m) ≥ 4Ξ.

Fix such an r and a sign ±. There is z₀ with |z₀| = r, log|F(z₀)| ≥ −Ξ₂. Join z₀ to ±r by points z₀,z₁,…,z_q = ±r of the circle |u| = r with |z_{j+1}−z_j| ≤ r/16, q ≤ 52. If log|F(w)| ≥ −X and |w−z_j| ≤ r/16, then D(z_{j+1},r/16) ⊂ D(w,r/4) ⊂ {r/2 < |u| < 3r/2}; the function Ξ−log|F| ≥ 0 is superharmonic, so its mean over D(w,r/4) is ≤ Ξ+X, its mean over D(z_{j+1},r/16) is ≤ 16(Ξ+X), and there is w′ with |w′−z_{j+1}| ≤ r/16, log|F(w′)| ≥ −16(Ξ+X). After q steps we have w with |w∓r| ≤ r/16 and log|F(w)| ≥ −CΞ₂. Lemma 6.1 for z ↦ F(±r+rz/2) gives |F(u)| ≥ e^{−CKΞ₂} for |u∓r| ≤ r/16 outside a set of measure ≤ re^{−K}. The intervals {|u∓r| ≤ r/16}, r = u_m(17/16)^j ≤ ρ/16, j = 0,1,…, cover {u_m ≤ |u| ≤ ρ/16}, and the sum of these r is ≤ Cρ. ∎

## 9. The crossing lemma

This section treats the place where a resonant antidiagonal crosses the strip that carries the interaction. The setting is that of 7.1.

**9.0 Scales.** Let ε > 0 be the small absolute constant fixed in (10.1). For large N put

  m₀ = ⌈N^ε⌉, M₀ = ⌈N^{6ε}⌉, M̃ = ⌈M₀^{2/σ}⌉, K = N^{3σ}, k = 100N, ρ = e^{−m₀}, η₀ = e^{−2m₀^b}.

We use only the following consequences of (10.1), valid for N ≥ C:

  m₀⁶ ≤ N^{0.01}, M̃ ≤ N^{0.01}, M̃^σ ≥ m₀², K ≥ m₀², m₀ ≥ (log N)², k ≤ exp(m₀^σ/4).  (9.1)

Powers of k are ≤ exp(Cm₀^{1/2}), so they are negligible against e^{±m₀^b}, η₀, ρ, e^{±K}.

**Proposition 9.1.** Let N ≥ C, and let (L)\_{m₀} and (L)\_{M̃} hold. Let W ∈ 𝒲, |E| ≤ ρ², p ∈ ℤ, and let t_\* ∈ ℝ satisfy 2t_\*+φ+pω ≡ ½ mod 1. Then for all real s with |s| ≤ ρ/20 outside a set of measure ≤ e^{−N^{2σ}} we have

  ‖(H^W_{t_\*+s/2}−E)v‖ ≥ exp(−N^{0.03})‖v‖

for all v ∈ ℓ²(ℤ²) that are supported in {n : |n₁−p/2| ≤ 10N, |n₂−p/2| ≤ 10N}.

**9.1 Modes at the crossing.** Let x_a = t_\*+aω, y_c = φ+t_\*+cω. Then y_{p−a} ≡ ½−x_a mod 1. By (Φ)

  ‖2x_a−qω‖\_𝕋 = ‖φ−½+(p−2a+q)ω‖\_𝕋 ≥ c₀(1+|p−2a|)^{−τ}(1+|q|)^{−τ} for all q ∈ ℤ,

so x_a ∈ DC_ω(κ_a) with κ_a = c₀(1+|p−2a|)^{−τ}, and y_c ≡ ½−x_{p−c} is in DC_ω(κ_{p−c}). Let ψ_a = ψ_a^{t_\*}, φ_c = ψ_c^{φ+t_\*} be the eigenfunctions of h(t_\*), h(φ+t_\*); by (3.9) their eigenvalues are ℰ(x_a) and ℰ(y_c) = ℰ(½−x_{p−c}) = −ℰ(x_{p−c}). By (3.7)

  |ψ_a(n)| ≤ C(1+|a−p/2|)^{2.1}e^{−γ₂|n−a|}, |φ_c(n)| ≤ C(1+|c−p/2|)^{2.1}e^{−γ₂|n−c|}.  (9.2)

*Reflection.* Let (𝖱ψ)(n) = (−1)^nψ(p−n). As cos2π(φ+t_\*+s/2+nω) = cos2π(½−t_\*+s/2−(p−n)ω) = −cos2π(t_\*−s/2+(p−n)ω),

  h(φ+t_\*+s/2)𝖱 = −𝖱h(t_\*−s/2) for all s ∈ ℂ.  (9.3)

For s = 0 this gives φ_{p−a} = ±𝖱ψ_a, since the eigenvalues are simple.

*Two particles.* The functions Ψ_{ac} = ψ_a⊗φ_c, a, c ∈ ℤ, form an orthonormal basis of ℓ²(ℤ²) (Lemma 3.2). They are eigenfunctions of H₀ := H_{t_\*}^0 with the eigenvalues e_{ac} = ℰ(x_a)−ℰ(x_{p−c}). So e_{a,p−a} = 0 for all a; we call Φ_a := Ψ_{a,p−a} the *flat modes*. For a+c ≠ p we have |‖x_a‖\_𝕋−‖x_{p−c}‖\_𝕋| ≥ min(‖(a+c−p)ω‖\_𝕋,‖2t_\*+(a+p−c)ω‖\_𝕋), and 2t_\*+(a+p−c)ω ≡ ½−φ+(a−c)ω; so by (3.9), (Φ)

  |e_{ac}| ≥ c(1+|a−p/2|+|c−p/2|)^{−2.6} for a+c ≠ p.  (9.4)

*Slopes.* Let g_a = ⟨ψ_a,h′(t_\*)ψ_a⟩ = ℰ′(x_a). By Lemma 3.3 g_min := min{|g_a| : |a−p/2| ≤ k} ≥ k^{−C}; also |g_a| ≤ 2π.

*The mode space.* Let 𝓘 = {(a,c) : |a−p/2| ≤ k, |c−p/2| ≤ k}, 𝖥 = span{Ψ_{ac} : (a,c) ∈ 𝓘}, and P the orthogonal projection onto 𝖥. For f ∈ ℓ²(ℤ²)

  |((1−P)f)(y)| ≤ e^{−γ₂k/5}‖f‖ if |y₁−p/2| ≤ k/2, |y₂−p/2| ≤ k/2.  (9.5)

[The left side is ≤ ‖f‖(Σ_{(a,c)∉𝓘}|Ψ_{ac}(y)|²)^{1/2}, and by Σ_a|ψ_a(y₁)|² = Σ_c|φ_c(y₂)|² = 1 this sum is ≤ Σ_{|a−p/2|>k}|ψ_a(y₁)|²+Σ_{|c−p/2|>k}|φ_c(y₂)|². Use (9.2) and |a−y₁| ≥ ½|a−p/2|.] If v is supported in {|y_i−p/2| ≤ k/2}, then ‖(1−P)v‖² = ⟨v,(1−P)v⟩ ≤ (k+2)e^{−γ₂k/5}‖v‖², so ‖(1−P)v‖ ≤ e^{−γ₂k/12}‖v‖.

*The interaction.* Let W_k(n) = W(n) if |n₁+n₂−p| ≤ k/4 and W_k(n) = 0 otherwise; so W_k ∈ 𝒲. For n ∈ supp W_k we have |n₁−n₂| ≤ R, hence |n_i−p/2| ≤ k/4. If |n_i−p/2| ≤ 10N for i = 1, 2, then |n₁+n₂−p| ≤ 20N ≤ k/4 and W_k(n) = W(n).

For s ∈ ℂ let H(s) = H_{t_\*+s/2}^{W_k} = H₀+W_k+𝖵(s). Here 𝖵(s) = 𝖵¹(s)⊗1+1⊗𝖵²(s) with 𝖵¹(s) = h(t_\*+s/2)−h(t_\*), 𝖵²(s) = h(φ+t_\*+s/2)−h(φ+t_\*), and ‖𝖵(s)‖ ≤ C|s| for |s| ≤ 1. Let T(s) be the matrix of P(H(s)−E)P in the basis Ψ_{ac} of 𝖥. It is an entire function of s, complex symmetric, and real for real s.

**9.2 Reduction.** *If s is real, ‖T(s)^{−1}‖ ≤ Λ ≤ e^{γ₂k/20}, then ‖(H^W_{t_\*+s/2}−E)v‖ ≥ (2Λ)^{−1}‖v‖ for all v as in the proposition.* Indeed H^W_{t_\*+s/2}v = H(s)v, and ‖(H(s)−E)v‖ ≥ ‖P(H(s)−E)v‖ ≥ ‖T(s)Pv‖−C‖(1−P)v‖ ≥ (Λ^{−1}(1−e^{−γ₂k/12})−Ce^{−γ₂k/12})‖v‖. So we have to bound T(s)^{−1}.

**9.3 The far flat modes and the core.** Let K₀ = ⌈11K⌉, 𝖥_f = span{Φ_a : K₀ < |a−p/2| ≤ k}, 𝖥_c = 𝖥⊖𝖥_f, and P_f, P_c the projections. On supp W_k we have |n₁−a|+|n₂−(p−a)| ≥ |(n₁−n₂)−(2a−p)| ≥ 2|a−p/2|−R; so ‖W_kΦ_a‖ ≤ Ck⁵e^{−2γ₂|a−p/2|} and

  ‖W_kP_f‖ = ‖P_fW_k‖ ≤ q := e^{−100K}.  (9.6)

Let A_c = P_cH(0)P_c = P_c(H₀+W_k)P_c on 𝖥_c, let 𝖥₁ be the spectral subspace of A_c for [−η₀,η₀], 𝗋 = dim 𝖥₁ and 𝖥₂ = 𝖥_c⊖𝖥₁, with the projections P₁, P₂.

*Claim:* 𝗋 ≤ m₀⁶+2K₀+1.  (9.7)

Proof. By Lemma 7.3 for (L)\_{m₀}, with W_k, E = 0, t = t_\*, j = p, at most m₀⁶ sites of supp W_k are not fairly m₀-good for (H(0),0). Let u ∈ 𝖥₁ vanish at these sites and be orthogonal to Φ_a for |a−p/2| ≤ K₀. These are at most m₀⁶+2K₀+1 linear conditions, so it is enough to show u = 0. Since H₀u ∈ 𝖥_c,

  H(0)u = A_cu+P_fW_ku+(1−P)W_ku, ‖A_cu‖ ≤ η₀‖u‖, ‖P_fW_ku‖ ≤ q‖u‖,

and the last term is ≤ Ce^{−γ₂k/5}‖u‖ at all y with |y_i−p/2| ≤ k/2, by (9.5). Let n ∈ supp W_k be fairly m₀-good for (H(0),0). The proof of (6.1) gives for all u ∈ ℓ²(ℤ²) |u(n)| ≤ 2e^{M^b}‖1_{Q_M(n)}(H−E)u‖+2e^{−γ_MM}‖u‖ if n is weakly M-good for (H,E); so here |u(n)| ≤ 5e^{−m₀^b}‖u‖. So ‖W_ku‖ ≤ Cke^{−m₀^b}‖u‖ and ‖H₀u‖ = ‖A_cu−P_cW_ku‖ ≤ (η₀+Cke^{−m₀^b})‖u‖. But u is a combination of functions Ψ_{ac}, (a,c) ∈ 𝓘, a+c ≠ p, so ‖H₀u‖ ≥ ck^{−2.6}‖u‖ by (9.4). For N large this gives u = 0. ∎

**9.4 The comparison matrix T̂.** Let 𝖥̂ = 𝖥_f⊕𝖥₂; this is 𝖥 without the 𝗋-dimensional space 𝖥₁. Let T̂(s) be the compression of T(s) to 𝖥̂. With respect to 𝖥_f⊕𝖥₂ (real orthonormal bases)

  T̂(s) = [[D(s)−E+P_fW_kP_f, X(s)], [X(s)^⊤, B(s)−E]], D = P_f𝖵(s)P_f, X = P_f(W_k+𝖵(s))P₂, B = P₂H(s)P₂,

because H₀ vanishes on 𝖥_f. We have ‖X(s)‖ ≤ q+C|s|, ‖B(s)−B(0)‖ ≤ C|s| and |B(0)| ≥ η₀, for B(0) is the part of A_c in 𝖥₂.

*The block D(s) is explicit:*

  D(s) = u(s)·diag(g_a), u(s) = sin(πs)/π.  (9.8)

Indeed, for a ≠ a′ both factors of Φ_a = ψ_a⊗φ_{p−a} are orthogonal to those of Φ_{a′}, so ⟨Φ_a,𝖵(s)Φ_{a′}⟩ = 0. By (9.3) ⟨φ_{p−a},𝖵²(s)φ_{p−a}⟩ = −⟨ψ_a,(h(t_\*−s/2)−h(t_\*))ψ_a⟩; hence ⟨Φ_a,𝖵(s)Φ_a⟩ = ⟨ψ_a,(h(t_\*+s/2)−h(t_\*−s/2))ψ_a⟩ = (sin(πs)/π)g_a by (3.11).

The map s ↦ u(s) is conformal near 0, real on ℝ, with inverse s(u) = arcsin(πu)/π; for |u| ≤ 1/10 we have |u|/2 ≤ |s(u)| ≤ 2|u|, and 1 ≤ ds/du ≤ 2 for real u. From now on we use u as variable and write T(u), T̂(u), … for T(s(u)), …; all these functions are holomorphic for |u| < 2ρ. For |u| ≤ 3ρ/2 we have ‖(B(u)−E)^{−1}‖ ≤ 2/η₀, because ρ/η₀ is small. The Schur complement of B−E in T̂ is

  𝖲̂(u) = D−E+P_fW_kP_f−X(B−E)^{−1}X^⊤ = uG−E+ℛ(u), G = diag(g_a), ‖ℛ(u)‖ ≤ (C₁₃/η₀)(q+|u|²), |u| ≤ 3ρ/2.  (9.9)

ℛ is holomorphic and ℛ(ū) = ℛ(u)\*. Further det T̂ = det(B−E)·det 𝖲̂, and by the block formula for the inverse

  ‖T̂(u)^{−1}‖ ≤ Cη₀^{−2}(1+‖𝖲̂(u)^{−1}‖).  (9.10)

*(a) A zero-free region.* Let 0 < u₀ ≤ ρ with |E| ≤ u₀g_min/4 and (C₁₃/η₀)q ≤ u₀g_min/8. Then

  ‖𝖲̂(u)^{−1}‖ ≤ 2/(|u|g_min) for all complex u with u₀ ≤ |u| ≤ ρ.  (9.11)

[|ug_a−E| ≥ ¾|u|g_min, and ‖ℛ(u)‖ ≤ |u|g_min/8+(C₁₃/η₀)ρ|u| ≤ |u|g_min/4, since ρ/η₀ = e^{−m₀+2m₀^b} is small compared with g_min.]

*(b) Monotonicity.* Let |E| ≥ e^{−K}, ς = sgn E, and u_\* = (η₀|E|/C₁₄)^{1/2}, C₁₄ = 52C₁₃. As |E| ≤ ρ², we have u_\* ≤ ρ/64 and |E|/u_\* = (C₁₄|E|/η₀)^{1/2} ≤ g_min/4; and q = e^{−100K} is small compared with η₀u_\*g_min and with η₀|E|. So (a) applies with u₀ = u_\*. *For real u with 0 < |u| ≤ u_\* the real symmetric matrix 𝖬(u) := u^{−1}𝖲̂(u) satisfies*

  ς𝖬′(u) ≥ |E|/(2u²),  (9.12)

*and 𝖲̂(u) is invertible for u = 0 and for all non-real u with |u| ≤ u_\*.*

Proof. 𝖬(u) = G−E/u+ℛ(u)/u. For complex u with 0 < |u| ≤ u_\* Cauchy's estimate on the circle |z−u| = |u|/2 gives

  ‖(ℛ(u)/u)′‖ ≤ (4/|u|²)(C₁₃/η₀)(q+(9/4)|u|²) ≤ (4C₁₃/(η₀|u|²))·(13/4)·(η₀|E|/C₁₄) = |E|/(4|u|²).  (9.13)

For real u this gives (9.12). Let u = x+iy, y ≠ 0. For a unit vector f, Im⟨f,𝖬(u)f⟩ = ⟨f,(2i)^{−1}(𝖬(u)−𝖬(ū))f⟩. The term −E/u contributes Ey/|u|². The points ū and u are joined by an arc of the circle |z| = |u| of length ≤ π|y|; so by (9.13) the term ℛ(u)/u contributes at most ½π|y||E|/(4|u|²) < ½|E||y|/|u|². Hence Im⟨f,𝖬(u)f⟩ ≠ 0 and 𝖬(u) is invertible. Finally 𝖲̂(0) = −E+ℛ(0) with ‖ℛ(0)‖ ≤ C₁₃q/η₀ ≤ |E|/2. ∎

So for |E| ≥ e^{−K} all zeros of det T̂ in D(0,ρ) are real and lie in (−u_\*,u_\*)∖{0}.

**9.5 A reference point.** *There is u₁ ∈ [ρ/32,ρ/16] with ‖T(u₁)^{−1}‖ ≤ e^{3M̃}.*

Proof. The sites of supp W_k are strip sites at scale M̃, and there are ≤ Ck of them. By (L)\_{M̃} they are all M̃-good for (H_t^{W_k},E) for t outside a set of measure ≤ Cke^{−M̃^σ} ≤ Cke^{−m₀²} < ρ/1000. So there is s₁ ∈ [ρ/25,ρ/20] such that they are M̃-good for (H(s₁),E); let u₁ = u(s₁). Let v ∈ 𝖥, ‖v‖ = 1, and suppose δ₁ := ‖T(s₁)v‖ < e^{−3M̃}. As (H₀−E)v ∈ 𝖥, we have (H(s₁)−E)v = T(s₁)v+(1−P)(W_k+𝖵(s₁))v, and by (9.5) the last term is ≤ Ce^{−γ₂k/5} at the points y with |y_i−p/2| ≤ k/2. So, as in 9.3, for n ∈ supp W_k

  |v(n)| ≤ 2e^{M̃^b}(δ₁+CM̃e^{−γ₂k/5})+2e^{−γ_{M̃}M̃} ≤ e^{−γ₃M̃/3}.

Hence ‖P(H₀+𝖵(s₁)−E)v‖ = ‖T(s₁)v−PW_kv‖ ≤ Cke^{−γ₃M̃/3}. On the other hand write P(H₀+𝖵(s₁)−E)P in blocks with respect to the span of all flat modes Φ_a, |a−p/2| ≤ k, and the span of the other Ψ_{ac}, (a,c) ∈ 𝓘. The first diagonal block is u₁diag(g_a)−E by the proof of (9.8), and |u₁g_a−E| ≥ ρg_min/32−ρ² ≥ ρg_min/40. The second one is diag(e_{ac})−E+O(ρ), with inverse bounded by Ck^{2.6}, by (9.4). The off-diagonal blocks are O(ρ). So the Schur complement of the second block is u₁diag(g_a)−E+O(ρ²k^{2.6}), and P(H₀+𝖵(s₁)−E)P has an inverse on 𝖥 of norm ≤ k^C/ρ. We get 1 = ‖v‖ ≤ (k^C/ρ)Cke^{−γ₃M̃/3} < 1, a contradiction. ∎

**9.6 The quotient.** Let 𝗋 ≥ 1 (if 𝗋 = 0, then T = T̂ and 9.7 is simpler). Let f = det T(u), g = det T̂(u), F = f/g. (f and g do not vanish identically, because T(u₁) is invertible by 9.5 and T̂(u) is invertible for |u| = ρ/2 by (9.15) below.) By the Schur complement formula F = det 𝖲₁, where

  𝖲₁(u) = P₁TP₁−P₁TP̂·T̂(u)^{−1}·P̂TP₁ is an 𝗋×𝗋 matrix, ‖𝖲₁‖ ≤ C(1+‖T̂^{−1}‖),  (9.14)

P̂ is the projection onto 𝖥̂, and 𝖲₁^{−1} = P₁T^{−1}P₁. In the case |E| < e^{−K} let u_m = e^{−K/4}. As K ≥ m₀², u_m ≤ ρ/64, and (a) of 9.4 applies with u₀ = u_m/2. So by (9.10), (9.11)

  ‖T̂(u)^{−1}‖ ≤ e^{CK} if |u| = ρ/2 and |E| ≥ e^{−K}, or if u_m/2 ≤ |u| ≤ ρ and |E| < e^{−K}.  (9.15)

For these u we have |F(u)| ≤ e^{C𝗋K}. At the point u₁ of 9.5, |F(u₁)| = |det 𝖲₁(u₁)| ≥ ‖𝖲₁(u₁)^{−1}‖^{−𝗋} ≥ e^{−3M̃𝗋}. So with Ξ = C₁₅(𝗋+1)(M̃+K)

  |F| ≤ e^Ξ for the u in (9.15), |F(u₁)| ≥ e^{−Ξ}, u₁ ∈ [ρ/32,ρ/16].  (9.16)

*Zeros of f and g for |E| ≥ e^{−K}.* We show (8.1) with 𝗇 = 2𝗋. For real u, |u| < ρ, let n_T(u), n_T̂(u) be the numbers of negative eigenvalues of T(u), T̂(u). As T̂ is a compression of T to a subspace of codimension 𝗋,

  n_T̂(u) ≤ n_T(u) ≤ n_T̂(u)+𝗋 (Cauchy's interlacing theorem).  (9.17)

n_T̂ is constant on intervals without zeros of g. By Haynsworth's formula n_T̂(u) is the number of negative eigenvalues of B(u)−E, which is constant on (−ρ,ρ), plus that of 𝖲̂(u) = u𝖬(u). By (9.12) the eigenvalues of ς𝖬(u) (real analytic branches) have positive derivatives on (0,u_\*] and on [−u_\*,0). So the order of a zero of g at u₀ ≠ 0 is dim ker 𝖬(u₀), and when u increases through u₀, n_T̂ changes by this number; the sign of the change is the same for all u₀ ∈ (0,u_\*), and the same for all u₀ ∈ (−u_\*,0). Let J be a compact interval in (0,u_\*] and let J′ = [α,β] ⊂ (0,ρ) be a slightly larger interval that contains no other zeros of f and g, f, g ≠ 0 at α, β. Then the number of zeros of g in J is |n_T̂(β)−n_T̂(α)|. The number of zeros of f in J is ≥ |n_T(β)−n_T(α)|, because f is the product of the real analytic eigenvalue branches of T(u). By (9.17), and since 0 ≤ n_T−n_T̂ ≤ 𝗋 at both points,

  #{zeros of f in J} ≥ #{zeros of g in J}−𝗋.

The same holds for J ⊂ [−u_\*,0). As g ≠ 0 in a neighbourhood of 0, a compact interval J ⊂ [−u_\*,u_\*] that contains 0 is split into two such intervals and a rest without zeros of g; so (8.1) holds with 𝗇 = 2𝗋.

**9.7 End of the proof of Proposition 9.1.** *Case |E| ≥ e^{−K}.* By (9.16) and 9.6, Lemma 8.1 applies: |F(u)| ≥ e^{−CKΞ} for u ∈ [−ρ/16,ρ/16] outside a set of measure ≤ (2𝗋+2)ρe^{−K}. We also need T̂(u)^{−1} for real u. If u_\* ≤ |u| ≤ ρ, then ‖𝖲̂(u)^{−1}‖ ≤ 2/(u_\*g_min) ≤ e^{2K}. If |u| ≤ |E|/(8π), |u| ≤ u_\*, then |ug_a| ≤ |E|/4, ‖ℛ(u)‖ ≤ |E|/4 and ‖𝖲̂(u)^{−1}‖ ≤ 2/|E| ≤ 2e^K. Let |E|/(8π) ≤ |u| ≤ u_\*. By (9.12) each of the at most 2k+1 ordered eigenvalues of ς𝖬(u) increases on (0,u_\*] and on [−u_\*,0) at least at the rate |E|/(2u_\*²) = C₁₄/(2η₀) ≥ 1. So outside a set of measure ≤ 4(2k+1)e^{−K} all of them are ≥ e^{−K} in modulus, and then ‖𝖲̂(u)^{−1}‖ ≤ |u|^{−1}e^K ≤ Ce^{2K}. By (9.10) ‖T̂(u)^{−1}‖ ≤ e^{3K} for real |u| ≤ ρ outside a set of measure ≤ Cke^{−K}.

*Case |E| < e^{−K}.* By (9.16) Lemma 8.2 applies with u_m = e^{−K/4}, log(ρ/u_m) ≤ K: |F(u)| ≥ e^{−C₀K²Ξ} for u_m ≤ |u| ≤ ρ/16 outside a set of measure ≤ C₀ρe^{−K}, and ‖T̂(u)^{−1}‖ ≤ e^{CK} there by (9.15). The set |u| < u_m has measure 2e^{−K/4}.

In both cases: for real u, |u| ≤ ρ/16, outside a set of measure ≤ e^{−K/5} we have |det 𝖲₁(u)| ≥ e^{−CK²Ξ} and ‖T̂(u)^{−1}‖ ≤ e^{CK}. Hence ‖𝖲₁(u)^{−1}‖ ≤ ‖𝖲₁(u)‖^{𝗋−1}/|det 𝖲₁(u)| ≤ e^{CK²Ξ}, and by the block formula ‖T(u)^{−1}‖ ≤ C(1+‖T̂(u)^{−1}‖)²(1+‖𝖲₁(u)^{−1}‖) ≤ e^{CK²Ξ}. By (9.7) and (9.1)

  K²Ξ ≤ CK²(m₀⁶+K)(M̃+K) ≤ CN^{6σ+0.01+0.01} ≤ N^{0.025}, σ = 10^{−4}.

So ‖T^{−1}‖ ≤ ½exp(N^{0.03}). If |s| ≤ ρ/20, then |u(s)| ≤ ρ/20, and the measure in the variable s is at most twice that in u; 2e^{−K/5} ≤ e^{−N^{2σ}}. With 9.2 the proposition is proved. ∎

## 10. Large deviations at all scales

Let l₀ = ⌈N^{c₃}⌉ as in Lemma 6.3, let ε_a be the constant of Lemma 7.4, and put

  ε = min{σ²/100, c₃ε_a/20}, M₁ = ⌈N^{0.03}⌉.  (10.1)

With m₀ = ⌈N^ε⌉, M₀ = ⌈N^{6ε}⌉, M̃ = ⌈M₀^{2/σ}⌉, ρ = e^{−m₀} we have for N ≥ C: (9.1), and

  M₀^{1/ε_a} ≤ l₀, M₀⁶ ≤ ½l₀^{4/5}, M̃ ≤ N^{c₃/25}, 10N ≤ exp(M₀^σ/4), 2e^{−M₀^{1/5}} ≤ ρ² ≤ e^{−M₀^{σ₀}}, M₁^{σ₀} ≥ N^{3σ}.  (10.2)

**Proposition 10.1.** There is a number M₂, depending only on R, m, c₀, such that for λ₀ := max{λ₁(c₀), exp(2M₂^{1/ε})} the following holds: for all λ ≥ λ₀, φ ∈ ℝ, ω ∈ Ω(φ,c₀) and all f as in 7.1 the statements (F)\_M and (L)\_M hold for all integers M ≥ M₂.

**Proof.** Let M₂ be so large that the conditions "M ≥ C" of Sections 5 and 7 hold for M ≥ M₂, and the conditions "N ≥ C" of Section 9 and of this section hold for N ≥ M₂. Then (F)\_M is Proposition 5.2, and (L)\_M holds for M₂ ≤ M ≤ M₂^{2/ε} by Lemma 7.2, because λ ≥ exp(2M₂^{1/ε}). Let N > M₂^{2/ε} be an integer such that (L)\_M holds for all M with M₂ ≤ M < N. Then M₂ ≤ m₀ ≤ M₀ ≤ M̃ < N, and (L)\_{m₀}, (L)\_{M₀}, (L)\_{M̃} hold. We show (L)\_N.

Fix W ∈ 𝒲, |E| ≤ E_max and a strip site x₀ at scale N, that is |x₀,₁−x₀,₂| ≤ 3N. Let j₀ = x₀,₁+x₀,₂ and 𝔬 = ρ² = e^{−2m₀}. If |E| ≥ 𝔬 let 𝒯 = ℝ/ℤ. If |E| < 𝔬 let

  𝒯 = {t ∈ ℝ/ℤ : ‖2t+φ+jω−½‖\_𝕋 ≥ 𝔬 for all integers j with |j−j₀| ≤ 5N}.

*Step 1 (t ∈ 𝒯).* Let S = Q_L(y) ⊂ Q_N(x₀), l₀ ≤ L ≤ N. For t ∈ 𝒯 the hypotheses of Lemma 7.4(ii) hold with M = M₀ and x = y: |y₁−y₂| ≤ 5N, and |j−y₁−y₂| ≤ 2L+M₀ implies |j−j₀| ≤ 2(N−L)+2L+M₀ ≤ 5N. By Lemmas 7.3 and 7.4

  at most M₀⁶+½L^{4/5} ≤ L^{4/5} sites of S are not fairly M₀-good for (H_t^W,E), for every t ∈ 𝒯.  (10.3)

By (L)\_{M̃} for the strip sites and Lemma 7.1 for the free sites (at scale M̃) the set of t ∈ ℝ/ℤ for which some site of Q_N(x₀) is not M̃-good for (H_t^W,E) has measure ≤ 2(2N+1)²e^{−M̃^σ} ≤ 2(2N+1)²e^{−M₀²} < e^{−4γ₃M₀}.  (10.4)

𝒯 is the circle or the complement of at most 22N arcs of length 𝔬, whose centres t satisfy 2t ≡ ½−φ−jω and have mutual distances ≥ ½min(½,min_{1≤|j|≤10N}‖jω‖\_𝕋) ≥ cN^{−1.01}. So 𝒯 is an interval of length 1 (circle cut at a point) or a union of ≤ 22N intervals of length between cN^{−1.01} ≥ e^{−2γ₃M₀} and 1. We apply Lemma 6.2 on each of these intervals I, with H(s) = H_s^W, 𝖤(s) = E: (W1) with 𝔪 = L^{4/5} is (10.3), and (W2) is (10.4). With L^{1/25} in place of the K there we get: for t ∈ 𝒯 outside a set of measure ≤ CN·e^{−L^{1/25}},

  ‖(H_t^W−E)u‖ ≥ exp(−C₇L^{1/25}L^{4/5}M̃)‖u‖ ≥ e^{−L^{0.9}}‖u‖ for all u supported in S,

because M̃ ≤ N^{c₃/25} ≤ L^{1/25} and 0.04+0.8+0.04 < 0.9. There are ≤ 9N³ squares S. So for t ∈ 𝒯 outside a set of measure ≤ CN⁴e^{−N^{c₃/25}} ≤ ½e^{−N^σ} condition (D2) of Lemma 6.3 holds. (D1) holds by (10.3) with L = N, since N^ε ≤ M₀ ≤ 2N^{0.03}. By Lemma 6.3 (with ε′ = ε) x₀ is N-good for (H_t^W,E) for these t. If |E| ≥ 𝔬 this proves (L)\_N.

*Step 2 (t ∉ 𝒯).* Let |E| < 𝔬 = ρ² and t ∉ 𝒯. Then there are p ∈ ℤ with |p−j₀| ≤ 5N, t_\* with 2t_\*+φ+pω ≡ ½ mod 1 and a real s, |s| < ρ², with t ≡ t_\*+s/2. For given N, j₀ there are ≤ 22N pairs (p,t_\*) with t_\* ∈ [0,1). Fix one of them. We show that x₀ is N-good for all these s outside a set of measure ≤ e^{−N^{2σ}/2}; then the total measure of the exceptional t ∉ 𝒯 is ≤ 22Ne^{−N^{2σ}/2} ≤ ½e^{−N^σ}, and (L)\_N is proved.

*(D2).* For n ∈ Q_N(x₀) we have |n₁+n₂−p| ≤ 7N, |n₁−n₂| ≤ 5N, hence |n_i−p/2| ≤ 6N. So Proposition 9.1 applies to all v supported in Q_N(x₀). Outside a set of s of measure ≤ e^{−N^{2σ}} we get ‖(H_t^W−E)v‖ ≥ exp(−N^{0.03})‖v‖ for these v. This implies (D2), because N^{0.03} ≤ l₀^{0.9}.

*(D1).* We go through the sites n ∈ Q_N(x₀).
1. Strip sites at scale m₀, |n₁−n₂| ≤ 3m₀: by (L)\_{m₀} and Lemma 7.3 at most m₀⁶ of them are not fairly m₀-good for (H_t^W,E).
2. |n₁−n₂| > 3m₀ and |n₁+n₂−p| > m₀. In the notation of 9.1 the phase of the site n at t_\* is (x_{n₁},y_{n₂}), and x_{n₁}, y_{n₂} ∈ DC_ω(κ) with κ ≥ cN^{−1.01} ≥ e^{−6γ₃m₀}. For |a|, |c| ≤ m₀/4 we have n₁+a+n₂+c ≠ p, so by (9.4) |ℰ(x_{n₁+a})+ℰ(y_{n₂+c})−E| = |e_{n₁+a,n₂+c}−E| ≥ cN^{−2.6}−ρ² ≥ e^{−m₀^b/2}. As 2|t−t_\*| ≤ ρ² ≤ e^{−5γ₃m₀}, Lemma 5.1 (with (5.3)) gives 𝒥_{m₀,γ₃}(n;H_t^0,E) ≤ ¼e^{−2γ₃m₀}; n is free at scale m₀, so n is m₀-good for (H_t^W,E).
3. |n₁+n₂−p| ≤ m₀ and |n₁−n₂| > 3M₁. These are free sites at scale M₁, and there are ≤ CNm₀ of them. By Lemma 7.1 they are all M₁-good for (H_t^W,E) for t outside a set of measure ≤ CNm₀e^{−M₁^{σ₀}} ≤ ¼e^{−N^{2σ}} (see (10.2)).
4. |n₁+n₂−p| ≤ m₀ and |n₁−n₂| ≤ 3M₁: there are at most Cm₀M₁ such sites.

So for s outside a set of measure ≤ Ce^{−N^{2σ}} at most m₀⁶+Cm₀M₁ ≤ N^{4/5} sites of Q_N(x₀) are weakly M-good for neither M = m₀ nor M = M₁. This is (D1), and Lemma 6.3 shows that x₀ is N-good for (H_t^W,E). ∎

## 11. Localization

Let λ ≥ λ₀ (the number of Proposition 10.1), φ ∈ ℝ and f as in Theorem 1 be fixed, U(n) = f(n₁−n₂)/λ, Ω = Ω(φ,c₀). For ω ∈ Ω the statements (F)\_M, (L)\_M, M ≥ M₂, and the lemmas of Section 7 hold with constants that do not depend on ω. In 11.1, 11.2 we fix θ₁ ∈ ℝ, put θ = (θ₁,θ₁+φ), H_ω = H_{ω,θ,U}, and let δ′ ∈ (0,1]; "N large" may depend on δ′, but not on ω ∈ Ω.

**11.1 Elimination of the energies |E| ≥ δ′.** For an integer N put

  𝖶 = N^{100}, C₄ = σ/(24ε), M = ⌈(log 𝖶)^{C₄}⌉, M₀ = ⌈M^{6ε}⌉, M̃ = ⌈M₀^{2/σ}⌉, l₀ = ⌈M^{c₃}⌉.

These are the numbers M₀, M̃, l₀ of Section 10 with M in place of N; so (10.2) holds with M in place of N, for N large. As ε ≤ σ²/100, we have σC₄ > 4 and M^σ ≥ (log 𝖶)³; and M̃ ≤ C(log 𝖶)^{1/2}, hence

  𝖶^{−1/2} ≤ ¼exp(−γ_{M′}M′−M′^b) for M′ ∈ {M₀,M̃}.  (11.1)

Let H^{(N′)}\_ω be the restriction (Dirichlet) of H_ω to ℓ²(Q_{N′}(0)), and let 𝐁_N(θ) be the set of all ω ∈ [0,1] for which there are an integer N′ ∈ [N/2,N], an eigenvalue E of H^{(N′)}\_ω with |E| ≥ 3δ′/4, and x ∈ ℤ² with 𝖶/4 ≤ |x| ≤ 4𝖶, such that x is not M-good for (H_ω,E). (For real ω all eigenvalues satisfy |E| ≤ ‖H_ω‖ < E_max.)

**Proposition 11.1.** |𝐁_N(θ)∩Ω| ≤ N^{−2} for N large.

**Proof.** *Step 1 (branches of eigenvalues).* Let 𝒵_N be the set of all ω₀ ∈ [0,1] such that for some N′ ∈ [N/2,N] the number of different eigenvalues of the matrix H^{(N′)}\_ω is not constant for ω ∈ ℂ, |ω−ω₀| ≤ 8/𝖶. We show |𝒵_N| ≤ CN^{−94}. The polynomial det(E−H^{(N′)}\_ω) in E has coefficients that are Laurent polynomials in z = e^{2πiω}. Let P be the product of its different monic irreducible factors in ℂ[z,z^{−1}][E], of degree d₀ ≤ (2N+1)² in E, and disc(z) ≢ 0 the discriminant of P with respect to E, a Laurent polynomial in z. The number of different eigenvalues is d₀ if disc(z) ≠ 0 and < d₀ if disc(z) = 0. All eigenvalues are ≤ C|z|^{N′} in modulus for |z| ≥ 1 and ≤ C|z|^{−N′} for |z| ≤ 1; so |disc(z)| ≤ C_N|z|^{±N(2N+1)⁴}, and disc has at most 2N(2N+1)⁴ zeros in ℂ∖{0}. So 𝒵_N lies in a union of ≤ CN⁶ intervals of length ≤ 16/𝖶.

For ω₀ ∉ 𝒵_N the eigenvalues of H^{(N′)}\_ω in D(ω₀,8/𝖶) are d₀ holomorphic functions E(ω) with pairwise different values at each ω and constant multiplicities. They are bounded by C (since |Im n_iω| ≤ 8N/𝖶), real for real ω, and for real ω, ω′ |E(ω)−E(ω′)| ≤ CN|ω−ω′| by Weyl's inequality, because the order of the branches does not change.

*Step 2 (one site and one branch).* Let ω₀ ∈ Ω∖𝒵_N, let E(·) be one of these branches, 5δ′/8 ≤ |E(ω₀)| ≤ E_max, and let 𝖶/4 ≤ |x| ≤ 4𝖶. We claim: for N large

  |{s ∈ [−1,1] : x is not M-good for (H(s),𝖤(s))}| ≤ e^{−M^σ} ≤ e^{−(log 𝖶)³}, where H(s) = H_{ω₀+s/𝖶}, 𝖤(s) = E(ω₀+s/𝖶).  (11.2)

Put e = x/𝖶, so ¼ ≤ max|e_i| ≤ 4, and E₀ = E(ω₀). For n ∈ Q_{2M}(x) the phases of H(s) are

  θ_i+n_i(ω₀+s/𝖶) = (θ_i+se_i)+n_iω₀+(n_i−x_i)s/𝖶.

*Case A: |x₁−x₂| ≤ 3M.* Then |e₁−e₂| ≤ 3M/𝖶, so 1/5 ≤ |e₁| ≤ 5. Let H^{fr}(s) = H_{ω₀,(θ₁+se₁,θ₂+se₁),U}. This is the operator H_t^U of Section 7 for ω₀, with t = θ₁+se₁.
*Case B: |x₁−x₂| > 3M.* Let H^{fr}(s) = H_{ω₀,θ+se,0}. For n ∈ Q_{M+M̃}(x) we have |n₁−n₂| > 3M−2(M+M̃) ≥ R, so U(n) = 0.

In both cases the potentials of H(s) and H^{fr}(s) differ on Q_{M+M̃}(x) by at most CM/𝖶, and |𝖤(s)−E₀| ≤ CN/𝖶; the sum is ≤ 𝖶^{−1/2}. By (5.1) and (11.1): *if n ∈ Q_M(x) is fairly M′-good for (H^{fr}(s),E₀), M′ ∈ {M₀,M̃}, then n is weakly M′-good for (H(s),𝖤(s)).*

We verify the assumptions of Lemma 6.2 for the pair (H(s),𝖤(s)), I = [−1,1], with M₀, M̃, and for S = Q_L(y) ⊂ Q_M(x), l₀ ≤ L ≤ M.
- Holomorphy: for s ∈ D(s₀,1), s₀ ∈ I, n ∈ Q_{2M}(x) we have |Im(n_is/𝖶)| ≤ 5 and |s| ≤ 2 < 8, so the potential and 𝖤(·) are holomorphic and bounded by C.
- (W1) with 𝔪 = L^{4/5}: for every s ∈ I at most L^{4/5} sites of S are not fairly M₀-good for (H^{fr}(s),E₀). In Case A, at most M₀⁶ ≤ ½L^{4/5} strip sites (at scale M₀) of S are not fairly M₀-good by Lemma 7.3 with j = y₁+y₂. For the free sites in Case A, and for all sites in Case B, the interaction is 0 on the windows Q_{M₀}(n); by Lemma 7.4(i) with 𝔬 = δ′/2 at most ½L^{4/5} of them are not fairly M₀-good.
- (W2): the set of all s ∈ I for which some n ∈ Q_M(x) is not M̃-good for (H^{fr}(s),E₀) has measure ≤ CM²e^{−M̃^σ} ≤ CM²e^{−M₀²} < e^{−4γ₃M₀}. For the strip sites (at scale M̃) in Case A this is (L)\_{M̃}; the map s ↦ θ₁+se₁ has derivative of modulus ≥ 1/5 and covers ℝ/ℤ at most 12 times. For the free sites in Case A and all sites in Case B we use (F)\_{M̃} on the lines s ↦ (θ₁+se₁,θ₂+se₁)+(n₁ω₀,n₂ω₀) and s ↦ θ+se+(n₁ω₀,n₂ω₀), for s ∈ [−1,0] and for s ∈ [0,1], with 𝔬 = δ′/2 ≥ e^{−M̃^{1/5}}, |E₀| ≥ 𝔬, and (5.3), (5.1).

So by Lemma 6.2 with L^{1/25} in place of the K there, applied to the ≤ 9M³ squares S: for s ∈ I outside a set of measure ≤ CM³e^{−M^{c₃/25}} ≤ e^{−M^σ} condition (D2) of Lemma 6.3 holds for (H(s),𝖤(s)) on Q_M(x). (D1) holds for all s ∈ I by (W1) with L = M. By Lemma 6.3 (with M in place of N and ε′ = ε) x is M-good for (H(s),𝖤(s)) for these s. This is (11.2).

*Step 3 (summation).* For 0 ≤ l < 𝖶 let I_l = [l/𝖶,(l+1)/𝖶]. Suppose I_l contains a point ω₀ ∈ Ω∖𝒵_N. Every ω ∈ I_l is ω₀+s/𝖶 with |s| ≤ 1. If ω ∈ 𝐁_N(θ) with (N′,E,x), then E = E(ω) for one of the branches, |E(ω₀)−E| ≤ CN/𝖶 < δ′/8, so |E(ω₀)| ≥ 5δ′/8, and ω belongs to the image of the set in (11.2). Summing over N′, the branches and x we get |𝐁_N(θ)∩I_l| ≤ CN·N²·𝖶²·𝖶^{−1}e^{−(log 𝖶)³} ≤ 𝖶^{−1}e^{−(log 𝖶)²}. Summing over l, |𝐁_N(θ)∩Ω| ≤ |𝒵_N|+e^{−(log 𝖶)²} ≤ N^{−2}. ∎

**11.2 Decay for E ≠ 0.** *Let ω ∈ Ω belong to only finitely many of the sets 𝐁_N(θ) (for δ′). Let |E| ≥ δ′, ψ ≢ 0, H_ωψ = Eψ and |ψ(n)| ≤ C_ψ(1+|n|)². Then |ψ(x)| ≤ C′\_ψe^{−γ₃|x|/20}.*

Proof. We have |E| ≤ ‖H_ω‖ < E_max, since a polynomially bounded solution ψ ≢ 0 exists only for E in the spectrum (cut-offs of ψ give a Weyl sequence). Let N be large (depending also on ψ and ω), M_♯ = ⌈N^{6ε}⌉. By Lemma 7.3 (t = θ₁, j = 0) and Lemma 7.4(i) (x = 0, L = N, 𝔬 = δ′/2) at most M_♯⁶+½N^{4/5} ≤ N^{4/5} sites of Q_N(0) are not fairly M_♯-good for (H_ω,E). There are more than N^{1−6ε}/50 > N^{4/5} disjoint annuli {n : ||n|−N′| ≤ 5M_♯} with N/2+5M_♯ ≤ N′ ≤ N−5M_♯; so one of them consists of fairly M_♯-good sites. For |n| ∈ {N′,N′+1} we can apply (5.2) four times without leaving this annulus:

  |ψ(n)| ≤ (2(2M_♯+3)e^{−γ_{M_♯}M_♯})⁴C_ψ(2+2N)² ≤ e^{−1.5γ₃M_♯}.

Let u = ψ·1_{Q_{N′}(0)}. Then ‖(H^{(N′)}\_ω−E)u‖ ≤ CN^{1/2}e^{−1.5γ₃M_♯} and ‖u‖ ≥ c_ψ > 0. So H^{(N′)}\_ω has an eigenvalue E′ with |E′−E| ≤ e^{−γ₃M_♯}, hence |E′| ≥ 3δ′/4. As ω ∉ 𝐁_N(θ) for N large, all x with 𝖶/4 ≤ |x| ≤ 4𝖶 are M-good for (H_ω,E′). Since M ≤ C(log N)^{C₄}, we have e^{−γ₃M_♯} ≤ ¼e^{−γ_MM−M^b}, and by (5.1) these x are weakly M-good for (H_ω,E). For 𝖶/2 ≤ |x| ≤ 2𝖶 apply (5.2) k = ⌊𝖶/(4(M+1))⌋ times:

  |ψ(x)| ≤ (2(2M+3)e^{−γ_MM})^kC_ψ(1+4𝖶)² ≤ e^{−γ₃𝖶/10} ≤ e^{−γ₃|x|/20}.

As 𝖶 = N^{100} and N runs through all large integers, the annuli 𝖶/2 ≤ |x| ≤ 2𝖶 cover all large |x|. ∎

**11.3 The energy 0.** *Let ω ∈ Ω. For a.e. t ∈ ℝ the equation H_t^Uψ = 0 has no solution ψ ≢ 0 with |ψ(n)| ≤ C_ψ(1+|n|)².*

Proof. For M ≥ M₂ let T_M be the set of all t ∈ [0,1] for which some n with |n| ≤ exp(M^σ/8) is not M-good for (H_t^U,0). By (L)\_M for the strip sites and Lemma 7.1 for the free sites |T_M| ≤ 9exp(M^σ/4)·2e^{−M^σ} for M large, and the sum over M converges. So a.e. t ∈ [0,1] belongs to only finitely many T_M. For such t, a solution ψ as above, a site x and M large we can apply (5.2) k = ⌊exp(M^σ/8)/(2(M+1))⌋ times, starting at x, without leaving {|n| ≤ exp(M^σ/8)}:

  |ψ(x)| ≤ (2(2M+3)e^{−γ_MM})^kC_ψ(1+2exp(M^σ/8))².

The right side tends to 0 for M → ∞. So ψ(x) = 0 for every x. H_t^U is 1-periodic in t. ∎

(The same proof works for every fixed energy. For E ≠ 0 the exceptional set of t depends on E.)

**11.4 Generalized eigenfunctions (Berezanskii, Schnol).** For completeness: let H be a bounded self-adjoint operator on ℓ²(ℤ²) with real finite-range matrix, a_n = (1+|n|)^{−3/2}, so Σa_n² < ∞. For Borel sets B put 𝖬_{nn′}(B) = a_na_{n′}⟨δ_n,χ_B(H)δ_{n′}⟩ and ν(B) = Σ_n𝖬_{nn}(B). Then ν is a finite measure, ν(B) = 0 iff χ_B(H) = 0, and |𝖬_{nn′}(B)| ≤ ν(B). So d𝖬_{nn′} = ϱ_{nn′}dν with |ϱ_{nn′}| ≤ 1, Σ_nϱ_{nn} = 1 ν-a.e. From Hχ_B(H) = ∫\_BE dχ_E(H) we get, for ν-a.e. E and all n′, that ψ(n) = ϱ_{nn′}(E)/a_n satisfies Hψ = Eψ; |ψ(n)| ≤ (1+|n|)^{3/2}, and ψ ≢ 0 for some n′. So for ν-a.e. E there is a solution ψ ≢ 0 of Hψ = Eψ with |ψ(n)| ≤ (1+|n|)².

**11.5 Proof of Theorem 1.** λ₀ is the number of Proposition 10.1. We have λ^{−1}H_{ω,θ} = H_{ω,θ,U}, so it is enough to consider H_ω = H_{ω,θ,U}, θ = (θ₁,θ₁+φ).

(a) Fix θ₁. For i = 1, 2, … and δ′ = 1/i let 𝖭_i be the set of all ω ∈ Ω that belong to infinitely many 𝐁_N(θ). By Proposition 11.1 and the Borel–Cantelli lemma |𝖭_i| = 0. Let ω ∈ Ω∖∪\_i𝖭_i. By 11.2, applied for every δ′ = 1/i, all polynomially bounded solutions with E ≠ 0 decay like e^{−γ₃|x|/20} = e^{−|x|/400}. They are eigenfunctions, and there are at most countably many eigenvalues. So the measure ν of 11.4 is carried by a countable set (which may contain 0), and the spectrum is pure point.

(b) This is 11.3, because H_t^U = H_{ω,(t,t+φ),U}.

(c) Ω is closed. For given N, δ′ the set {(ω,θ₁) ∈ [0,1]² : ω ∈ 𝐁_N(θ)} is a finite union of projections along the compact E-range of sets

  {det(E−H^{(N′)}\_{ω}) = 0, 3δ′/4 ≤ |E| ≤ E_max, 𝒥_{M,γ_M}(x;H_{ω},E) > e^{−2γ_MM}};

these are σ-compact, because all functions are continuous in (ω,θ₁,E). So the set F_i of all (ω,θ₁) ∈ Ω×[0,1] with ω ∈ 𝐁_N(θ) for infinitely many N (δ′ = 1/i) is a Borel set. For every θ₁ its section is the null set 𝖭_i of (a). So F_i is a null set by Fubini's theorem. In the same way the set F⁰ of all (ω,t) ∈ Ω×[0,1] with t ∈ T_M for infinitely many M is a Borel set all of whose sections with fixed ω are null sets. Outside F⁰∪∪\_iF_i the statements of 11.2 (for all δ′ = 1/i) and 11.3 hold, and the spectrum is pure point as in (a). By periodicity in θ₁ this proves (c). ∎

## 12. Delicate steps, open points, what is new

**12.1 Delicate steps (for Part II see 22.5).**
1. *Uniformity in λ.* All constants of Sections 3–10 depend only on R, m, c₀. The number λ enters only through (Q1) (μ = 2/λ < 1), through (Q2)–(Q4), where the perturbation v_λ = (4/λ)cos2πϑ tends to 0, through ‖λ^{−1}Δ‖ ≤ 1, and in Lemma 7.2. In Section 4 the compactness argument is over the set of all symmetric probability measures on [−2,2], which contains the densities of states for all λ and ω.
2. *Order of the constants.* σ, c₃, ε_a, ε are absolute; then M₂ = M₂(R,m,c₀) is chosen; then λ₀ = max{λ₁(c₀),exp(2M₂^{1/ε})}, so that Lemma 7.2 covers all scales M₂ ≤ M ≤ M₂^{2/ε} for each λ ≥ λ₀.
3. *Symmetry of d𝒩.* It is used in 3.2 (ℰ(x+½) = −ℰ(x)), in Section 4, Step 2 (−G is a gap of the same order as G), and in Section 4, Step 8, where the exceptional case E = 0, μ = −1, β = 1 is isolated by (4.6).
4. *The Hölder exponent.* We use 2/5 instead of ½ (3.1); this gives the exponents 5/2 in (3.9), 2.6 in (9.4) and 44 in Proposition 4.1. What matters is 2·(1/5)+44·0.01 = 0.84 < b = 0.95 in Proposition 5.2 (offsets 𝔬 ≥ e^{−M^{1/5}}, measure e^{−M^{0.01}}).
5. *Crossing.* In Proposition 9.1 no relation between E and the detuning s is assumed (|E| ≤ ρ² only). The determinants f and g may have common zeros and zeros of high multiplicity; Hall's theorem in Lemma 8.1 takes care of this. Only 𝗇 = 2𝗋 enters, not the number ~k of flat modes. The bound (9.7) for 𝗋 uses Lemma 7.3 at the single phase t_\*.
6. *Sizes.* The excluded sets of s in Proposition 9.1 have measure e^{−N^{2σ}}, while |s| ranges up to ρ/20 there, and up to ρ² = e^{−2m₀} in the application in Section 10, m₀ = ⌈N^ε⌉, ε < σ.
7. *Quantifiers.* (a): every θ₁, a.e. ω; the null set is a union over δ′ = 1/i, and nothing is claimed about uniformity for E → 0. (b): every ω ∈ Ω(φ,c₀), a.e. θ₁.

**12.2 Where the hypotheses are used.** (Φ), the condition on θ₂−θ₁: in Lemma 7.2 (the amplitude in (7.1) is not small near the diagonal), in Lemmas 7.1, 7.4 (no resonant diagonals) and in 9.1 (all phases x_a at the crossing are nonresonant for the one-particle operator, and the energies e_{ac}, a+c ≠ p, are not small). Finite range: at free sites W = 0, and only few flat modes feel W (9.6). Large λ: the one-particle facts (Q1)–(Q4) and the initial scales.

**12.3 What remains open.**
1. An explicit set of frequencies for odd potentials v other than the cosine. In Theorem 4 (Part II) every φ is allowed, with ‖φ−½‖\_𝕋 ≥ η if v(x+½) = −v(x) (this condition is removed in `NOTE-ALL-ANALYTIC-POTENTIALS.md`, except for a small window of energies), but the set Ω_φ of the frequencies is not explicit for odd v and may depend on λ. In Part I two essential things use the cosine: Section 4 uses that the Lyapunov exponent is constant on the spectrum, and the localization at *all* nonresonant phases x ∈ 𝒟, with the bounds (3.7), (3.9) and Lemma 3.3, uses Aubry duality with a Schrödinger cocycle. (Besides, the addition theorem is used in (3.11), (7.1) and (9.8), and the bound (3.2) for the gaps in Section 4.) I do not expect a purely arithmetic description for all odd v: whether two distant sites of the one-particle operator are in resonance at a phase of exact resonance of the pair depends on v and λ, if v takes some values at more than two points of a period. [Added on 30 December 2026, after the audits: the second proof in `INDEPENDENT-PROOF.md` gives such a set for every v, by explicit Diophantine conditions that do not depend on λ. There ‖φ−½‖\_𝕋 ≥ η is assumed if v(x+½) = −v(x), and λ₀ depends on η. For φ closer to ½ and odd v other than the cosine the question stays open.]
2. The countably many phase differences φ ∈ ½+ℤω+ℤ, where the bounded solutions of Remark (2) exist: the type of the spectrum near the energy f(k), φ ≡ ½+kω. (At the energies E with |E−f(k)| ≥ λ^{−1+α} there is localization, see the two notes named in Section 0. For φ = ½ and f = uδ₀ with |u| > 4+2λ there is some absolutely continuous spectrum near u by [P412], Theorem 1. For smaller interactions I do not know the answer. *Numerical observation, not used anywhere and not proved:* for λ = 20, ω = (√5−1)/2, φ = ½, f = uδ₀ and H restricted to the strip |n₁−n₂| ≤ 3, the smallest Lyapunov exponent along the diagonal vanishes on one side of the energy u if u = 60, but for u = 3, 8, −5 it seems to be positive on both sides and to tend to 0 as E → u. Since these exponents are small near u and the strip is narrow, this does not decide, for the full operator and for small interactions, whether the delocalization at φ ≡ ½+kω is restricted to the single energy f(k).) For the same reason I do not know whether λ₀ in Corollary 2 has to depend on η if m ≤ 2; for m > 2 it has to, if Theorem 1 of [P412] is correct (Remark (2) in 1.2). [Added on 31 December 2026, after the audits: for interactions of the size of λ the first question is answered in part. Let v = cos2π(·), φ = ½, f = uλδ₀ with a fixed u ≠ 0, 𝗋_ω = 2|u|/(λsin²πω), and let λ be large. For every θ₁ and a.e. ω in a set of Diophantine numbers the spectrum is pure point for |E−f(0)| ≥ (1+ϵ)𝗋_ω (`NOTE-WINDOW.md`, Theorem 13(a) and Corollary 14(a)). If |u| > 2 and ω is Diophantine, then for every κ < 1, λ ≥ λ₁(κ,u,ω) and a.e. θ₁ it is purely absolutely continuous for |E−f(0)| ≤ κ𝗋_ω (`NOTE-EDGE.md`, Theorem 19(i)). For |u| ≤ 2 its type for |E−f(0)| < 𝗋_ω is not known in general.]
3. An explicit λ₀ (a proof along the present lines gives only an enormous one, see Remark (4) in 1.2), a decay rate of order log λ, every Diophantine ω, one null set of ω for all f. Dynamical localization is proved in Section 24 for a.e. (ω,θ₁), but near E = 0 only with a bound that is weaker than exponential decay in the distance. (For φ ≡ ½+kω and all values f(k) outside a countable set the moments of order > 1 are unbounded in time for a.e. θ₁, see Subsection 24.6.)
4. Interactions that do not vanish far from the diagonal (for example periodic ones) near E = 0: then all flat modes on a resonant antidiagonal are coupled by W, and the argument of Section 9 gives nothing.

**12.4 What is known, what is new.** The model, the question, the semialgebraic count (Q5) and the scheme "large deviations by induction on scales, then elimination of the energy" are due to Bourgain and Kachkovskiy, who build on Bourgain–Goldstein–Schlag. For strong interaction u ≫ λ, BK announce in their Section 1 (joint work with Jitomirskaya, in preparation) localization near the energy u for fixed phase difference and large λ, and absolutely continuous spectrum near u for θ₁−θ₂ close to ½; these energies are outside of the non-interacting spectrum. For deterministic potentials of another kind, localization of N interacting fermions at large disorder was proved by V. Chulaevsky (arXiv:1402.6869v1, Theorems 5.1 and 5.2): there the function on the torus that generates the potential is a series of indicator functions of dyadic cubes with random coefficients, and the result holds at all energies and for every phase, for coefficients outside a set of small probability. Analytic potentials are not covered by it. The one-particle facts are quoted in Section 2. The notes [P411] (not peer-reviewed) prove localization at all energies for the almost Mathieu potential at fixed coupling and *weak* interactions that decay exponentially in |n₁−n₂|; Lemmas 3.1–3.3, Proposition 4.1, the statement (L)\_M, Lemmas 7.1, 7.3, 7.4, 8.1, 8.2 and the crossing lemma are taken from there, with changes. The note `NOTE-GENERAL-POTENTIALS-2.md` in the folder of [P411] treats weak interactions and all analytic potentials of acceleration one at fixed coupling, outside of neighbourhoods of finitely many resonant energies; the note `NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md` in the same folder (30 December 2026) includes the resonant energy, and gives localization at all energies and dynamical localization for weak interactions and two classes of potentials (Theorem 1, Corollaries 3 and 4 there). Neither of the two is peer-reviewed, and I have read only their introductory sections. Part II was found independently of them, and neither these results nor those of Part II contain the others. (Lemma 6.2 and Lemma 6.3 are versions of BK, Propositions 10.1 and 4.2; the second one goes back to Bourgain–Goldstein–Schlag.) New here: the large disorder regime with U of the same size as the potential, that is, the energies excluded in BK, Theorem 2.3, for the cosine, for interactions f(n₁−n₂) of finite range, ‖θ₂−θ₁−½‖\_𝕋 ≥ η and typical (ω,θ₁) (BK, Theorem 2.3, treats every pair of phases and all interactions of low complexity); for this the one-particle part had to be made uniform in λ (3.1, 3.2, Lemma 3.3, Section 4), and the initial scales come from the amplitude in (7.1) instead of the smallness of U; the proof that E = 0 is not a generalized eigenvalue for a.e. θ₁ (11.3) and Remark (3) in 1.2. (The bounded solution in Remark (2) is known: BK, Remark 2.4(5), for U = 0; [P412], Section 1, for f = uδ₀.) The scheme of the proof of dynamical localization (Section 24) is that of [P411], Sections 8.1–8.6.

*Search.* On 30 December 2026 I searched arXiv (listing and full abstracts) and the citation lists of BK in OpenCitations (17 entries) and Semantic Scholar (26 entries). I found no paper that treats the energies excluded in BK, Theorem 2.3. The nearest general result of 2026 is that of H. Cao, Y. Shi and Z. Zhang, arXiv:2603.07180v2 (13 April 2026), Theorem 1.3 and Corollary 1.5: localization for εΔ+v(θ+x·ω) on ℤ^d with *one* phase θ, for every nonconstant real analytic v, every Diophantine ω ∈ ℝ^d, small ε and a.e. θ. Here there are two phases, and the frequency vector (ω,ω) is resonant, so their theorem does not apply. Also related: Jitomirskaya, Liu, Shi, arXiv:1908.03805 (operators on ℤ^d with several phases; they say that operators of the present type "also appear naturally, e.g. in the study of interacting particles, and our proof does not apply in this setting"); Liu, arXiv:2007.00578v1, Theorems 3.20, 3.21, and arXiv:2212.02411v1, Theorem 4.6 (large deviation estimate, continuity of the integrated density of states and logarithmic bounds of moments for λ^{−1}S+v(x₁+n₁ω₁,x₂+n₂ω₂) on ℤ² for large λ, following BK, under the hypothesis that v is nonconstant on every line segment; the potential cos2πθ₁+cos2πθ₂ is excluded by this hypothesis, since it vanishes on θ₁+θ₂ = ½); Takase, arXiv:2012.11827 (separable operators). V. Chulaevsky, J. Spectr. Theory 14 (2024), 891–931 (doi 10.4171/JST/491; introduction and Theorem 2.1 read), proves localization for interacting Fermi particles in deterministic potentials whose sampling functions are not continuous; J. Spectr. Theory 16 (2026), 1109–1142 (doi 10.4171/JST/600; introduction read), solves an inverse spectral problem for interacting Fermi particles in limit-periodic potentials, with comments on quasi-periodic ones. Neither covers analytic potentials of the present type. Delocalized pairs were observed numerically in the interacting Harper model by K. M. Frahm and D. L. Shepelyansky, arXiv:1509.02788v2 (abstract read); this was one of the motivations of BK. It is no contradiction to the theorems here, which concern typical phases and λ ≥ λ₀ with a number λ₀ that is not computed.

**12.5 Dependencies in Part I.** (To check that nothing is circular; "A → B" means that A is used in the proof of B.)
- (Q1)–(Q4), DC(c₀) → 3.1, 3.2, Lemmas 3.1–3.3, 3.4 → Proposition 4.1 → (with Lemma 5.1) Proposition 5.2, that is (F)\_M for all M ≥ C. Here is neither an interaction nor an induction over scales.
- Lemma 6.1 → Lemmas 6.2, 8.1, 8.2. Lemma 6.3 uses only its own hypotheses.
- (F)\_M, (Φ), (Q5) → Lemmas 7.1, 7.4. (Φ), λ ≥ e^{2√M} → Lemma 7.2. (L)\_M → Lemma 7.3.
- Induction: for M₂ ≤ M ≤ M₂^{2/ε} (L)\_M is Lemma 7.2. For larger N, with M₂ ≤ m₀ ≤ M₀ ≤ M̃ < N: (L)\_{m₀} (through Lemma 7.3), (L)\_{M̃}, Section 3, Lemmas 8.1, 8.2 → Proposition 9.1 at the scale N; this, (L)\_{m₀}, (L)\_{M₀}, (L)\_{M̃} and Lemmas 5.1, 6.2, 6.3, 7.1, 7.3, 7.4 (ii) → (L)\_N.
- (L), (F) at the scales M₀, M̃ and Lemmas 6.2, 6.3, 7.3, 7.4 (i) → Proposition 11.1. Proposition 11.1 and, at the scale M_♯ = ⌈N^{6ε}⌉, Lemmas 7.3, 7.4 (i) → 11.2. (L)\_M, Lemma 7.1 → 11.3. 11.2, 11.3, 11.4 → Theorem 1 → Corollary 2. The same lemmas with other scales → 24.2–24.4 → Theorem 5.
- The only forward reference is the number ε in 9.0. It is defined in (10.1) by σ, c₃ and ε_a.

## Appendix. A remark on the proof of (Q5)

In step (4) of the proof of BK, Theorem 5.1, 𝒜 = {(θ₁,θ₂) : θ₁ ∈ I, Θ₋(θ₁) ≤ θ₂ ≤ Θ₊(θ₁)} with Θ₋ ≤ Θ₊ convex, and it is claimed that 𝒜 contains no four different lattice points p₁,…,p₄ ∈ {({k₁ω},{k₂ω}) : |k_i| ≤ L} with p₂−p₁ = p₄−p₃. Here is a complete argument. The four points are the vertices of a (possibly degenerate) parallelogram. Its sides join different lattice points, so they have length ≥ min_{1≤|k|≤2L}‖kω‖\_𝕋, and by assumption no side lies in 𝒜. All sides lie in the convex set {θ₂ ≥ Θ₋}. The vertical sections of 𝒜 are segments, so no side is vertical. Let a be the leftmost and d the rightmost vertex; they are opposite. The other two vertices have the same midpoint as a, d; let b be one that is not below the line ad. The sides ab and bd are not contained in 𝒜, so each contains a point of the convex set 𝒪 = {θ₂ > Θ₊(θ₁)}, say q₁ ∈ ab, q₂ ∈ bd. The segment q₁q₂ lies in 𝒪, it crosses the vertical line through b, and it passes not above b. Since 𝒪 contains with a point all points above it, b ∈ 𝒪, a contradiction to b ∈ 𝒜. ∎

-----

# Part II. General analytic potentials

## 13. The theorem for general v

**13.1 Setting.** In this part v: ℝ → ℝ is a real analytic function with smallest period 1 (so v is not constant), and we normalize

  |v| ≤ 1 on ℝ, ∫₀¹v(x)dx = 0.  (13.1)

(A nonconstant real analytic function v₀ of period 1 can be brought to this form. If 1/q is its smallest period, ∫₀¹v₀ = c and A = max|v₀−c|, take v(x) = (v₀(x/q)−c)/A, and qω, qθ_i, qφ, Aλ, m/A in place of ω, θ_i, φ, λ, m. The energy is shifted by 2λc, and ω ↦ qω mod 1 preserves Lebesgue measure. In particular, a condition on ‖φ−½‖\_𝕋 for v is a condition on ‖qφ−½‖\_𝕋 for v₀. For example v₀ = cos4πx is the cosine with qφ = 2φ.) We fix ρ₀ ∈ (0,1] such that v is holomorphic and bounded by 2 in {|Im z| < 2ρ₀}. The operator is

  (H_{ω,θ}ψ)(n) = Σ_{|n′₁−n₁|+|n′₂−n₂|=1}ψ(n′)+{λv(θ₁+n₁ω)+λv(θ₂+n₂ω)+f(n₁−n₂)}ψ(n) on ℓ²(ℤ²),  (13.2)

f(k) = 0 for |k| > R, |f| ≤ mλ.

*Symmetries.* Let G be the set of all maps Tx = ±x+c of ℝ/ℤ onto itself with v∘T = χ(T)v, χ(T) ∈ {1,−1}. G is a group and χ a character. A translation x+c in G has v(x+2c) = v(x), so c ∈ {0,½}; it is the identity (χ = 1) or x+½, and in the second case χ = −1. The quotient of two reflections in G is a translation. So |G| ≤ 4, and G contains at most one reflection with χ = −1 and at most one with χ = 1. We say

- v is *odd* if v(−x) = −v(x). If v has the symmetry v(θ_s+x) = −v(θ_s−x) of type I of BK, we write v(θ_s+·) for v and θ_i−θ_s for θ_i (i = 1, 2); then v becomes odd, the operator (13.2) keeps its form, and θ₂−θ₁ does not change. So in case of type I we always assume that v is odd.
- v is *of type II* if v(x+½) = −v(x).

For the cosine both symmetries are present (with θ_s = ¼). If v has neither, then v is not symmetric in the sense of BK, and their Theorem 2.2 has no excluded energies.

As before τ = 1.01, DC(c₀) = {ω : ‖kω‖\_𝕋 ≥ c₀|k|^{−τ}, k ≠ 0}, and for type II we shall need the condition

  (Φ): ‖φ−½−jω‖\_𝕋 ≥ c₀(1+|j|)^{−τ} for all j ∈ ℤ.  (13.3)

**Theorem 3.** Let v be as above, R ∈ {0,1,2,…}, m > 0, ε₀ ∈ (0,1). There is λ₀ = λ₀(v,R,m,ε₀) such that for every λ ≥ λ₀ there is a Borel set 𝒢 = 𝒢_λ ⊂ [0,1]² with |[0,1]²∖𝒢| ≤ ε₀ (it depends on v, λ, R, m, ε₀, but not on f) such that the following holds for all f: ℤ → ℝ with f(k) = 0 for |k| > R and |f| ≤ mλ.

(a) For every φ ∈ [0,1], every θ₁ ∈ ℝ and a.e. ω with (ω,φ) ∈ 𝒢: the spectrum of H_{ω,θ}, θ = (θ₁,θ₁+φ), is pure point, and every polynomially bounded ψ ≢ 0 with H_{ω,θ}ψ = Eψ, E ≠ 0, satisfies |ψ(n)| ≤ C_ψe^{−|n|/400}.

(b) For every (ω,φ) ∈ 𝒢 and a.e. θ₁ ∈ ℝ: H_{ω,θ}ψ = 0, θ = (θ₁,θ₁+φ), has no polynomially bounded solution ψ ≢ 0.

(c) So for a.e. (ω,φ,θ₁) ∈ 𝒢×ℝ there is Anderson localization at all energies.

If v is not odd, then 𝒢 can be chosen explicitly and independent of λ: 𝒢 = (DC(c₀)∩[0,1])×[0,1] if v is not of type II, and 𝒢 = {(ω,φ) : ω ∈ DC(c₀)∩[0,1], (13.3)} if v is of type II, with c₀ = c₀(ε₀).

In words: for every analytic v, at large disorder and for all (ω,θ₁,θ₂) ∈ [0,1]³ outside a set of measure ≤ ε₀, there is localization at all energies, including those that are excluded in BK, Theorem 2.3. For the cosine Theorem 1 says more: there the condition on φ is explicit, and does not depend on λ. For odd v the set 𝒢 is not explicit; the condition is that four phases, −φ/2, −(φ+ω)/2 and these numbers plus ½, are typical for the one-particle operator (Definition 19.1). [These are the phases at which an antidiagonal is in exact resonance, see 21.1.] In Section 23 this is improved: *every* φ is allowed, if ‖φ−½‖\_𝕋 ≥ ε₁ in the case of type II, and only ω has to be typical (Theorem 4).

**13.2 Plan.** The proof has the same structure as in Part I. Sections 6 and 8 are used as they are. What has to be replaced are the one-particle facts of Sections 3–5, for which Aubry duality was used. (For general analytic v and one particle, pure point spectrum at large disorder for a.e. phase was proved by L. H. Eliasson in 1997, with a tool that is close to Section 17; see 22.6.) The tools used here are:

- Section 14: the functions v(x)±v(y)−E are not flat along lines, with a lower bound proportional to the distance to the exact resonance.
- Sections 15–17: one-particle analysis on finite scales, by induction. The basic objects are *M-modes*, that is, functions u supported in [−M/4,M/4] with (h(x)−e)u ≈ 0. We prove that for most x the energies of different modes are separated, that the slopes of the energies are not small, and that for most points of a line the sums ±e+e′−E of the energies of modes for two phases x, y are bounded from below by the distance to the exact resonance. In the step from scale M^{1/2} to scale M all these quantities are factors of one holomorphic function of the line parameter (and of the distance z to the resonance, after division by a power of z), to which the Cartan type Lemma 6.1 is applied.
- Section 18: large deviations for the free two-particle operator, statement (F)\_M.
- Section 19: localization for one particle at typical phases.
- Sections 20–22: the interacting operator, as in Sections 7, 9, 10, 11.
- Section 23: Theorem 4, the same result for every φ. The induction of Section 17 is repeated with ω as the parameter, and the crossing lemma is proved without a condition on the slopes of the modes close to the crossing.
- Section 24: dynamical localization, in the situation of Theorem 1 and of Theorem 4.

**13.3 Constants.** c₀ ∈ (0,1/10] is fixed; it is chosen in 22.4 depending on ε₀. C, c, … are positive constants that depend only on v, R, m and c₀. They never depend on λ, ω ∈ DC(c₀), φ, f, E, on phases or on scales. "M large" means M ≥ C. As in Part I b = 0.95, ϖ = 1/960, γ₂ = 5, γ₃ = 1/20, γ_M = ½γ₃(1+M^{−ϖ}), and E_max = 4+m. New numbers:

  Γ_M = ½γ₂(1+M^{−ϖ}), σ₁ = 0.005, ζ = 0.4, β = 0.6, ζ′ = 0.65, η = 0.001, σ₀ = 0.004, σ₃ = 0.001, σ = 10^{−5}.  (13.4)

(σ₀ and σ have new values in Part II. In Sections 6 and 8 they do not occur.)

One-particle operators: for x ∈ ℂ, |Im x| < 2ρ₀,

  (h(x)ψ)(n) = λ^{−1}(ψ(n+1)+ψ(n−1))+v(x+nω)ψ(n) on ℓ²(ℤ), h′(x) = multiplication by v′(x+nω).

We always assume λ ≥ 4, so ‖h(x)‖ ≤ 3/2 for real x. (𝖲_jψ)(n) = ψ(n+j); then 𝖲_jh(x)𝖲_j^{−1} = h(x+jω). For T ∈ G, Tx = ε_Tx+c with ε_T = ±1, let 𝖴_T be the orthogonal operator (𝖴_Tψ)(n) = χ(T)^nψ(ε_Tn). Then

  h(Tx) = χ(T)𝖴_Th(x)𝖴_T^{−1}.  (13.5)

[v(Tx+nω) = v(T(x+ε_Tnω)) = χ(T)v(x+ε_Tnω), and (−1)^nΔ(−1)^n = −Δ.]

## 14. The potential along lines

For ς = ±1 let G_ς = {T ∈ G : χ(T) = −ς}, and for x, y, E ∈ ℝ

  𝔬_ς(x,y,E) = min{1, max(|E|, min_{T∈G_ς}‖y−Tx‖\_𝕋)}, 𝔬_ς(x,y,E) = 1 if G_ς = ∅.

If y = Tx, T ∈ G_ς, then v(x)+ςv(y) = 0. So 𝔬_ς measures the distance to the exact resonance.

**Lemma 14.1.** There are constants C, c > 0 such that for all δ ∈ (0,1], ς = ±1 and all affine functions x(t) = x₀+μ₁t, y(t) = y₀+μ₂t:

(i) if |μ₁| ≥ 1/9, |μ₁| ≤ 9, |E| ≤ 2E_max, then |{t ∈ [0,1] : |v(x(t))−E| ≤ δ}| ≤ Cδ^c;

(ii) if ⅛ ≤ max(|μ₁|,|μ₂|) ≤ 8, |E| ≤ 2E_max, then |{t ∈ [0,1] : |v(x(t))+ςv(y(t))−E| < δ𝔬_ς(x(t),y(t),E)}| ≤ Cδ^c;

(iii) if 1/9 ≤ |μ₁| ≤ 9, d̂(t) = d̂₀+ν̂t, Ê ∈ ℝ, max(|d̂₀|,|ν̂|,|Ê|) = 1, then |{t ∈ [0,1] : |d̂(t)v′(x(t))+Ê| ≤ δ}| ≤ Cδ^c.

(Part (ii) has a forerunner in BK, Section 3; see 22.6.)

**Proof.** Let ρ₁ = ρ₀/18 and 𝒩 = {t ∈ ℂ : dist(t,[0,1]) < ρ₁}. All functions are holomorphic in 𝒩, and |Im x(t)|, |Im y(t)| ≤ ρ₀/2 there.

*(o) A general remark.* Let a ∈ (0,1]. *If F is holomorphic in 𝒩, |F| ≤ 1 and max_{[0,1]}|F| ≥ a, then |{t ∈ [0,1] : |F(t)| ≤ δ}| ≤ Cδ^c for all δ ∈ (0,1], where C, c depend only on a and ρ₁.* The set of these F is compact for locally uniform convergence, and none of them vanishes identically. So max_{|t−t₀|≤ρ₁/8}|F(t)| has a positive minimum e^{−Ξ}, Ξ = Ξ(a,ρ₁), over all these F and all t₀ ∈ [0,1]; we may assume Ξ ≥ 1. Lemma 6.1 for z ↦ F(t₀+ρ₁z) shows |{t : |t−t₀| ≤ ρ₁/8, |F(t)| < e^{−30KΞ}}| ≤ 2ρ₁e^{−K}, K ≥ 1. Cover [0,1] by C intervals of this kind and take K = log(1/δ)/(30Ξ); for K < 1 the claim is trivial.

*(i), (iii).* Let F be the function in question, that is F(t) = v(x(t))−E or F(t) = d̂(t)v′(x(t))+Ê. By 1-periodicity we may assume x₀ ∈ [0,1]. Then the parameters range over a compact set, |F| ≤ C on 𝒩, and max_{[0,1]}|F| depends continuously on the parameters. By (o) it is enough that F does not vanish identically on [0,1]. If it did, it would vanish for all t ∈ ℝ. In case (i) v would be constant. In case (iii) choose t with v′(x(t)) = 0; this gives Ê = 0. Then d̂(t)v′(x(t)) ≡ 0, and since v′ ≢ 0 we get d̂ ≡ 0. This contradicts max(|d̂₀|,|ν̂|,|Ê|) = 1.

*(ii).* Let κ = (x₀,y₀,μ₁,μ₂,E), x₀, y₀ ∈ [0,1], and f_κ(t) = v(x(t))+ςv(y(t))−E. For T ∈ G_ς, Tx = ε_Tx+c_T (c_T ∈ [0,1) fixed), and q ∈ ℤ let d_{T,q}(t) = y(t)−ε_Tx(t)−c_T−q = d₀+νt; so ν = μ₂−ε_Tμ₁. Let

  𝔡(κ) = min{1, max(|E|, min_{T∈G_ς,q∈ℤ}max(|d₀|,|ν|))} (𝔡 = 1 if G_ς = ∅).

This is a continuous function of κ. For t ∈ [0,1] we have ‖y(t)−Tx(t)‖\_𝕋 ≤ |d₀|+|ν|, so 𝔬_ς(x(t),y(t),E) ≤ 2𝔡(κ). If 𝔡(κ) = 0, the set in (ii) is empty. If 𝔡(κ) > 0, then by (o) for the function f_κ/(C𝔡(κ)) (ii) follows from

  |f_κ| ≤ C𝔡(κ) on 𝒩, max_{[0,1]}|f_κ| ≥ c𝔡(κ).  (14.1)

*First part.* This is clear if 𝔡(κ) = 1. If 𝔡(κ) < 1, choose T, q for which the minimum is attained. Then y(t) = ε_Tx(t)+c_T+q+d(t) with d = d_{T,q}, |d(t)| ≤ 3𝔡(κ) on 𝒩, and v(y(t)) = v(T(x(t)+ε_Td(t))) = −ςv(x(t)+ε_Td(t)). So

  f_κ(t) = v(x(t))−v(x(t)+ε_Td(t))−E.  (14.2)

The points x(t) and x(t)+ε_Td(t) = ε_T(y(t)−c_T−q) have imaginary parts ≤ ρ₀/2, hence |f_κ(t)| ≤ C|d(t)|+|E| ≤ C𝔡(κ).

*Second part.* Suppose that it is false. Then there are κ_j with max_{[0,1]}|f_{κ_j}|/𝔡(κ_j) → 0, and we may assume κ_j → κ.

If 𝔡(κ) > 0, then f_κ = 0 on [0,1] and hence on ℝ. If μ₁ = 0, then μ₂ ≠ 0 and v would be constant; so μ₁ ≠ 0, and in the same way μ₂ ≠ 0. The functions v(x(t)) and ς(E−v(x(t))) = v(y(t)) have the smallest periods 1/|μ₁| and 1/|μ₂|. So |μ₁| = |μ₂|, y(t) = εx(t)+c with ε = ±1, and v(εx+c) = ς(E−v(x)) for all x ∈ ℝ. Integration over a period gives E = 0. So T: x ↦ εx+c belongs to G_ς, and d_{T,q} ≡ 0 for some q. This gives 𝔡(κ) = 0, a contradiction.

If 𝔡(κ) = 0, then 𝔡_j = 𝔡(κ_j) → 0. Passing to a subsequence we may assume that the minimum in 𝔡(κ_j) is attained for the same T, q for all j, and that d_{T,q}/𝔡_j → d̂(t) = d̂₀+ν̂t, E_j/𝔡_j → Ê, where max(|d̂₀|,|ν̂|,|Ê|) = 1. By (14.2) f_{κ_j}/𝔡_j converges to −ε_Td̂(t)v′(x(t))−Ê uniformly on [0,1], where x(t) belongs to κ. So this limit is 0 on [0,1]. For κ we have ν = 0, so |μ₁| = |μ₂| ≥ ⅛, and we have a contradiction as in (iii). ∎

**Corollary 14.2.** Let ω ∈ DC(c₀), L ≥ 1, 0 < δ ≤ c₀²(2L)^{−2τ}. For all x ∈ [0,1] outside a set of measure ≤ CL²δ^c we have |v(x+nω)−v(x+n′ω)| ≥ δ for all integers n ≠ n′ with |n|, |n′| ≤ L.

Proof. Fix n ≠ n′. Apply (ii) with ς = −1, E = 0, x(t) = t+nω, y(t) = t+n′ω and δ^{1/2} in place of δ: outside a set of measure ≤ Cδ^{c/2} we have |v(t+nω)−v(t+n′ω)| ≥ δ^{1/2}𝔬_{−1}. Here G_{−1} consists of the identity, for which ‖y−x‖\_𝕋 = ‖(n′−n)ω‖\_𝕋 ≥ c₀(2L)^{−τ} ≥ δ^{1/2}, and possibly of a reflection −x+c, for which ‖2t+(n+n′)ω−c‖\_𝕋 ≥ δ^{1/2} outside a set of measure ≤ 2δ^{1/2}. So 𝔬_{−1} ≥ δ^{1/2} outside this set. Sum over n, n′. ∎

## 15. One particle: large deviations at fixed energy

From now on ω ∈ DC(c₀) and λ ≥ 4. Let E₁ = E_max+4; so 8 ≤ E₁ ≤ 2E_max. "Interval" (of integers) means {n ∈ ℤ : p ≤ n ≤ q} with −∞ ≤ p, q ≤ ∞, or ∅; we write [p,q] for it if no confusion is possible.

**15.1 Operators on intervals.** For an interval I ⊂ ℤ let h_I(x) be the operator on ℓ²(ℤ) with

  (h_I(x)ψ)(n) = λ^{−1}Σ_{|n′−n|=1, n′∈I}ψ(n′)+v(x+nω)ψ(n) for n ∈ I, (h_I(x)ψ)(n) = 2E₁ψ(n) for n ∉ I.

It leaves ℓ²(I) and ℓ²(ℤ∖I) invariant; on ℓ²(I) it is the restriction of h(x) with Dirichlet conditions. We have h_ℤ = h and 𝖲_jh_I(x)𝖲_j^{−1} = h_{I−j}(x+jω).

*Good sites in dimension one.* They are defined as in 5.1, with the rate Γ_M in place of γ_M and with complex-valued g. So for x ∈ ℝ, E ∈ ℂ, M ≥ 1 the site n is *M-good* (*fairly M-good*) for (h_I(x),E) if

  𝒥 := min{‖(h_I(x)−E)g−δ_n‖²+e^{−2Γ_MM−2M^b}‖g‖² : supp g ⊂ [n−M,n+M]}

is ≤ e^{−2Γ_MM} (≤ 2e^{−2Γ_MM}), and *weakly M-good* if there is g with supp g ⊂ [n−M,n+M], ‖(h_I(x)−E)g−δ_n‖ ≤ 2e^{−Γ_MM}, ‖g‖ ≤ 2e^{M^b}. As in (5.1): M-good implies fairly M-good, and

  if n is fairly M-good for (h_I(x),E) and |x−x′|·sup|v′|+|E−E′| ≤ ¼e^{−Γ_MM−M^b}, x′ ∈ ℝ, E′ ∈ ℂ, then n is weakly M-good for (h_I(x′),E′).  (15.1)

Let n be weakly M-good for (h_I(x),E). For all functions u on ℤ (g has finite support, so all sums are finite), since h_I(x) is symmetric,

  u(n) = Σ_{n′}(δ_n−(h_I(x)−E)g)(n′)u(n′)+Σ_{n′}g(n′)((h_I(x)−E)u)(n′);

δ_n−(h_I(x)−E)g is supported in [n−M−1,n+M+1]. Hence for M ≥ C, with β_M := ½γ₂(1+½M^{−ϖ}),

  |u(n)| ≤ 2e^{M^b}‖1_{[n−M,n+M]}(h_I(x)−E)u‖+e^{−β_M(M+1)}max_{|n′−n|≤M+1}|u(n′)|.  (15.2)

[We have Γ_MM−β_M(M+1) ≥ ½γ₂(½M^{1−ϖ}−2) ≥ log(2(2M+3)).] By iteration: *if all sites n with |n−n₀| ≤ ℓ are weakly M-good for (h_I(x),E), ℓ ≥ M, then*

  |u(n₀)| ≤ e^{−β_M(ℓ−M)}max_{|n−n₀|≤ℓ+1}|u(n)|+4e^{M^b}‖1_{[n₀−ℓ,n₀+ℓ]}(h_I(x)−E)u‖.  (15.3)

[Let a(r) = max_{|n−n₀|≤r}|u(n)|. By (15.2) a(r) ≤ 2e^{M^b}F₀+e^{−β_M(M+1)}a(r+M+1) if r+M ≤ ℓ, where F₀ is the norm in (15.3). Use this for r = 0, M+1, …, (k−1)(M+1) with k = ⌊(ℓ−M)/(M+1)⌋+1.]

**Lemma 15.1.** Let I be an interval, E ∈ ℝ, |E| ≤ E₁, S = [y−L,y+L], and let 𝒳 ⊂ ℝ be an interval. Let M̃ ≥ M₀ ≥ C·log(2L+3), e^{−2γ₂M₀} ≤ |𝒳| ≤ 2, 𝔪 ≥ 1 be such that
- (W1) for every x ∈ 𝒳 at most 𝔪 sites of S are not weakly M₀-good for (h_I(x),E);
- (W2) every interval 𝒳′ ⊂ 𝒳 with |𝒳′| ≥ e^{−4γ₂M₀} contains a point x₁ such that all sites of S are weakly M̃-good for (h_I(x₁),E).

Then for every K ≥ 1 there is a set of x ∈ 𝒳 of measure ≤ 40e^{−K} outside which ‖(h_I(x)−E)u‖ ≥ exp(−C₇K𝔪M̃)‖u‖ for all u supported in S.

Proof. This is Lemma 6.2 with ℤ in place of ℤ², s = x, H(s) = h_I(s), 𝖤(s) = E, γ₂, Γ_M in place of γ₃, γ_M, and D(s₀,ρ₀) in place of D(s₀,1). The proof is the same: it uses the operator only through (6.1), which follows from the formula before (15.2), and through the holomorphy and boundedness of the potential in D(s₀,ρ₀); the number r there is e^{−2γ₂M₀}/(4C_A) ≤ ρ₀ now. ∎

**Lemma 15.2 (few bad sites).** Let N ≥ C, C ≤ M ≤ N^{0.03}, x ∈ ℝ, E ∈ ℂ, |E| ≤ E₁+1, I an interval, n₀ ∈ ℤ, Q = [n₀−N,n₀+N], and suppose
- (D1) at most N^{0.01} sites of Q are not weakly M-good for (h_I(x),E);
- (D2) for every S = [y−L,y+L] ⊂ Q with L ≥ N^{0.75}: ‖(h_I(x)−E)u‖ ≥ e^{−L^{0.9}}‖u‖ for all u supported in S.

Then n₀ is N-good for (h_I(x),E).

**Proof.** Let ℓ = ⌈N^{0.8}⌉ and let 𝔅 be the set of the sites of Q that are not weakly M-good. Start with the intervals [z−ℓ,z+ℓ], z ∈ 𝔅. As long as two intervals of the collection have distance ≤ 10ℓ, replace them by the smallest interval that contains both. We end with intervals S_i = [p_i,q_i], at most N^{0.01} in number, with mutual distances > 10ℓ and Σ_i(q_i−p_i) ≤ 12ℓN^{0.01}. Put S_i⁺ = [p_i−4ℓ,q_i+4ℓ]. Let f satisfy (h_I(x)−E)f = 0 at all sites of Q, and m(r) = max_{|n−n₀|≤r}|f(n)|.

(a) *If z ∉ ∪\_iS_i and [z−ℓ,z+ℓ] ⊂ Q, then |f(z)| ≤ e^{−β_M(ℓ−M)}max_{|n−z|≤ℓ+1}|f(n)|.* All sites at distance ≤ ℓ from z are weakly M-good, so this is (15.3).

(b) *If S_i⁺ ⊂ Q, then max_{S_i}|f| ≤ ½max_{S_i⁺}|f|.* Let S = [p_i−2ℓ,q_i+2ℓ] or [p_i−2ℓ,q_i+2ℓ+1], so that S = [y−L,y+L], and u = f·1_S. Then (h_I(x)−E)u is supported on at most 4 points, and is bounded there by the maximum of |f(n′)| over the points n′ at distance ≤ 2 from p_i−2ℓ or q_i+2ℓ. By (a) |f(n′)| ≤ e^{−β_M(ℓ−M)}max_{S_i⁺}|f| for these n′. As N^{0.75} ≤ 2ℓ ≤ L ≤ CN^{0.81}, (D2) gives max_{S_i}|f| ≤ ‖u‖ ≤ 4exp(CN^{0.73}−cN^{0.8})max_{S_i⁺}|f|.

(c) Call r ∈ {0,…,N−ℓ} *good* if for every i either S_i∩[n₀−r,n₀+r] = ∅ or S_i⁺ ⊂ [n₀−r,n₀+r]. *For good r, m(r) ≤ e^{−β_M(ℓ−M)}m(r+ℓ+1).* Let m(r) > 0 be attained at z, |z−n₀| ≤ r. If z ∈ S_i, then S_i⁺ ⊂ [n₀−r,n₀+r] ⊂ Q and (b) gives m(r) ≤ ½m(r), a contradiction. So z is in no S_i, and (a) applies.

(d) If r is not good because of S_i, then dist(n₀,S_i) ≤ r < dist(n₀,S_i)+(q_i−p_i)+4ℓ. So at most 20ℓN^{0.01} values r are not good.

(e) Let r₁ be the smallest good r, r_{i+1} the smallest good r ≥ r_i+ℓ+1, up to the last such value r_k ≤ N−ℓ. The intervals [r_i,r_i+ℓ] and the values that are not good cover {0,…,N−ℓ}, so k(ℓ+1) ≥ N−ℓ−20ℓN^{0.01}. By (c)

  |f(n₀)| ≤ e^{−β_M(ℓ−M)k}m(N+1) ≤ e^{−β′N}m(N+1), β′ = β_M(1−CN^{−0.19}).

(f) Let g minimize ‖(h_I(x)−E)g−δ_{n₀}‖ over all g with support in Q, and F = δ_{n₀}−(h_I(x)−E)g. Then F is supported in [n₀−N−1,n₀+N+1] and orthogonal to (h_I(x)−E)g′ for all g′ supported in Q; so (h_I(x)−Ē)F = 0 on Q, and the complex conjugate of F satisfies the equation with E. Also ‖F‖² = |⟨F,δ_{n₀}⟩| = |F(n₀)| ≤ e^{−β′N}‖F‖, so ‖F‖ ≤ e^{−β′N}. By (D2) with S = Q, ‖g‖ ≤ e^{N^{0.9}}‖(h_I(x)−E)g‖ ≤ 2e^{N^{0.9}}. Hence 𝒥 ≤ e^{−2β′N}+4e^{−2Γ_NN−2N^b+2N^{0.9}} ≤ e^{−2Γ_NN}, because β′−Γ_N ≥ ½γ₂(½N^{−0.03ϖ}−N^{−ϖ})−CN^{−0.19} ≥ cN^{−0.03ϖ}. ∎

**15.2 Large deviations.** For M ≥ 1 consider the statement

**(A)\_M** For all intervals I ⊂ ℤ and all E ∈ [−E₁,E₁]: |{x ∈ [0,1] : 0 is not M-good for (h_I(x),E)}| ≤ e^{−M^{σ₁}}.

As 𝖲_nh_I(x)𝖲_n^{−1} = h_{I−n}(x+nω), the same is then true for every site n in place of 0. We say that n is *totally M-good* for (x,E) if it is fairly M-good for (h_I(x),E) for all intervals I ⊂ ℤ. (Only I∩[n−M−1,n+M+1] matters.)

**Lemma 15.3 (count).** Let M ≥ C and let (A)\_M hold. Then for all x ∈ ℝ, E ∈ [−E₁,E₁], n₀ ∈ ℤ at most M⁶ sites n with |n−n₀| ≤ exp(M^{σ₁}/4) are not totally M-good for (x,E).

Proof. For an interval w ⊂ [−M−1,M+1] let J_w(x) be the number 𝒥 for n = 0 and I = w (for intervals I with I∩[−M−1,M+1] = w it is the same). There is a trigonometric polynomial v_M of degree ≤ M², real on ℝ, with |v−v_M| ≤ Ce^{−cM²} on ℝ. Let J_w^{pol} be defined with v_M in place of v. As 𝒥 ≤ 1 (take g = 0), minimizers satisfy ‖g‖ ≤ e^{Γ_MM+M^b}; so |J_w−J_w^{pol}| ≤ e^{−M^{3/2}}. By (5.4) J_w^{pol} is a quotient of two trigonometric polynomials of degree ≤ CM³, and the denominator is positive. So 𝒪_w = {x ∈ ℝ/ℤ : J_w^{pol}(x) > (3/2)e^{−2Γ_MM}} is a union of at most CM³ open arcs. 𝒪_w is contained in {J_w > e^{−2Γ_MM}}, so |𝒪_w| ≤ e^{−M^{σ₁}}. If n is not fairly M-good for (h_I(x),E), then x+nω ∈ 𝒪_w with w = (I−n)∩[−M−1,M+1]. If x+nω, x+n′ω lie in the same arc, n ≠ n′, |n−n′| ≤ 2exp(M^{σ₁}/4), then ‖(n−n′)ω‖\_𝕋 ≤ e^{−M^{σ₁}}, which contradicts ω ∈ DC(c₀). So each arc is visited at most once. There are at most (2M+4)² intervals w; altogether at most (2M+4)²CM³ ≤ M⁶ sites are not totally M-good. ∎

**Proposition 15.4.** There are numbers M₁, λ₁, depending only on v, m, c₀, such that (A)\_M holds for all λ ≥ λ₁, ω ∈ DC(c₀) and all integers M ≥ M₁.

**Proof.** *Initial scales: if M ≥ C and λ ≥ e^{2√M}, then (A)\_M holds.* By Lemma 14.1(i) |v(x+nω)−E| ≥ e^{−√M} for all |n| ≤ M, for x ∈ [0,1] outside a set of measure ≤ CMe^{−c√M} ≤ e^{−M^{σ₁}}. For such x write h_I(x) = B+V with the multiplication operator V and ‖B‖ ≤ 2/λ. For n ∉ I we have |V(n)−E| ≥ E₁ ≥ 8. Let g = Σ_{k=0}^{M}(−1)^k((V−E)^{−1}B)^k(V−E)^{−1}δ₀. Then supp g ⊂ [−M,M], ‖(V−E)^{−1}Bw‖ ≤ 2e^{−√M}‖w‖ for all w with supp w ⊂ [−M+1,M−1], so ‖g‖ ≤ 2e^{√M}, and (h_I(x)−E)g−δ₀, which is B applied to the last term, has norm ≤ (2e^{−√M})^M. So 𝒥 ≤ (2e^{−√M})^{2M}+4e^{−2Γ_MM−2M^b+2√M} ≤ e^{−2Γ_MM}.

*Induction.* Let ε₂ = σ₁/100. Let M₁ be so large that the conditions "M ≥ C", "N ≥ C" in this section hold for M, N ≥ M₁, and let λ ≥ λ₁ := exp(2M₁^{1/ε₂}). Then (A)\_M holds for M₁ ≤ M ≤ M₁^{2/ε₂}. Let N > M₁^{2/ε₂} be an integer such that (A)\_M holds for M₁ ≤ M < N. Put M₀ = ⌈N^{ε₂}⌉, M̃ = ⌈M₀^{2/σ₁}⌉; then M₁ ≤ M₀ ≤ M̃ ≤ CN^{0.02} < N. Fix I and E. By Lemma 15.3 for every x at most M₀⁶ sites of [−N,N] are not fairly M₀-good for (h_I(x),E), because 2N ≤ exp(M₀^{σ₁}/4). By (A)\_{M̃} the set of all x ∈ [0,1] for which some n ∈ [−N,N] is not M̃-good for (h_I(x),E) has measure ≤ (2N+1)e^{−M̃^{σ₁}} ≤ (2N+1)e^{−M₀²} < e^{−4γ₂M₀}. So Lemma 15.1 applies with 𝒳 = [0,1], 𝔪 = M₀⁶, K = N^{0.01} to all S = [y−L,y+L] ⊂ [−N,N] with L ≥ N^{0.75}. As C₇N^{0.01}M₀⁶M̃ ≤ N^{0.6} ≤ L^{0.9}, (D2) of Lemma 15.2 (with n₀ = 0) holds for x outside a set of measure ≤ CN²e^{−N^{0.01}} ≤ e^{−N^{σ₁}}. (D1) with M = M₀ holds for all x, since M₀⁶ ≤ N^{0.01}. So 0 is N-good for (h_I(x),E) for these x, and (A)\_N is proved. ∎

## 16. Modes and clusters

In Sections 16–19 λ ≥ λ₁ and ω ∈ DC(c₀), so (A)\_M holds for all M ≥ M₁.

**16.1 Modes.** Let x ∈ ℝ, M ≥ 1, j ∈ ℤ. An *M-mode of x at j* is a pair (e,u), e ∈ ℝ, u ∈ ℓ²(ℤ) real, with

  ‖u‖ = 1, supp u ⊂ [j−M/4,j+M/4], ‖(h(x)−e)u‖ ≤ e^{−M^{ζ′}}.

An *M-mode of x* is an M-mode of x at 0. Since ‖h(x)‖ ≤ 3/2, always |e| ≤ 2. Because of 𝖲_jh(x)𝖲_j^{−1} = h(x+jω) and (13.5):

  (e,u) is an M-mode of x at j if and only if (e,𝖲_ju) is an M-mode of x+jω;
  for T ∈ G, (e,u) is an M-mode of Tx if and only if (χ(T)e,𝖴_T^{−1}u) is an M-mode of x.  (16.1)

For large M we use throughout the numbers

  m = ⌈M^η⌉, M̃ = ⌈M^{1/2}⌉, w = ⌊Mm^{−7}⌋, w̃ = ⌊M̃m^{−7}⌋.  (16.2)

(From here on m is this scale, also in Sections 18, 19 and 23. The bound m in |f| ≤ mλ occurs in the proofs only through the constants.) As η = 0.001, w ≥ M^{0.99} and w̃ ≥ M^{0.49}, while M̃^{ζ′} ≤ CM^{0.325}. We assume m ≥ M₁, so that (A)\_m holds.

**16.2 Clusters of eigenvalues.** We consider the operators h_Λ(x) for finite intervals Λ. Their eigenfunctions for eigenvalues ≠ 2E₁ are supported in Λ, and these eigenvalues lie in [−3/2,3/2].

**Lemma 16.1.** Let M ≥ C, L ∈ ℤ, M/4 ≤ L ≤ 5M, x₀ ∈ ℝ, e₀ ∈ [−3,3]. There are Λ = [q₋,q₊] with −L−M/25 ≤ q₋ ≤ −L, L ≤ q₊ ≤ L+M/25, and r₁ ∈ [½e^{−6m},e^{−6m}] with the following properties.

(i) For x ∈ ℝ, |x−x₀| ≤ e^{−9m}, and e ∈ ℂ, |e−e₀| ≤ e^{−6m}, all sites of Λ with at most m⁶ exceptions, and all sites n ∈ Λ with dist(n,ℤ∖Λ) ≤ w, are weakly m-good for (h_Λ(x),e).

(ii) h_Λ(x₀) has d ≤ m⁶ eigenvalues (with multiplicity) in the disc D(e₀,r₁), and no eigenvalue at a distance < e^{−7m} from the circle |e−e₀| = r₁. For all x ∈ D(x₀,e^{−9m}) ⊂ ℂ the operator h_Λ(x) has exactly d eigenvalues e₁(x),…,e_d(x) in D(e₀,r₁), none on the circle, and the coefficients of the polynomial ∏\_{i=1}^d(e−e_i(x)) in e are holomorphic functions of x ∈ D(x₀,e^{−9m}).

(iii) If x ∈ ℝ, |x−x₀| < e^{−9m}, and u ∈ ℓ²(Λ) is a normalized eigenfunction of h_Λ(x) with an eigenvalue in D(e₀,r₁), then |u(n)| ≤ e^{−w} for all n ∈ Λ with dist(n,ℤ∖Λ) ≤ w/2.

**Proof.** (i) By Lemma 15.3 for the scale m at most m⁶ sites n with |n| ≤ 6M are not totally m-good for (x₀,e₀); note that 6M ≤ exp(m^{σ₁}/4). The interval [L,L+M/25] contains more than m⁶ disjoint blocks of w+1 consecutive integers, so there is a block [q₊−w,q₊] ⊂ [L,L+M/25] of totally m-good sites, and in the same way a block [q₋,q₋+w] ⊂ [−L−M/25,−L]. Totally m-good sites are fairly m-good for (h_Λ(x₀),e₀). As Γ_mm ≤ 5m, (15.1) shows that they are weakly m-good for (h_Λ(x),e).

(ii) Let u be in the range of the spectral projection of h_Λ(x₀) for [e₀−e^{−6m},e₀+e^{−6m}], and let u vanish at the ≤ m⁶ exceptional sites of (i). For the other sites n ∈ Λ the formula before (15.2) gives |u(n)| ≤ 2e^{m^b}‖(h_Λ(x₀)−e₀)u‖+2e^{−Γ_mm}‖u‖ ≤ 4e^{−2m}‖u‖; since Λ has at most 5L sites, we get ‖u‖ ≤ (5L)^{1/2}4e^{−2m}‖u‖ and u = 0. So there are at most m⁶ eigenvalues in this window, and there is r₁ ∈ [½e^{−6m},¾e^{−6m}] such that ||e′−e₀|−r₁| ≥ e^{−6m}/(16m⁶) ≥ e^{−7m} for all eigenvalues e′ of h_Λ(x₀). As the eigenvalues are real, this is their distance from the circle. For x ∈ D(x₀,e^{−9m}) we have ‖h_Λ(x)−h_Λ(x₀)‖ ≤ Ce^{−9m} ≤ ½e^{−7m}. So the circle stays in the resolvent set, the Riesz projection P(x) for D(e₀,r₁) is holomorphic in x and has the constant rank d, and the power sums Σ_ie_i(x)^k = Tr(h_Λ(x)^kP(x)) are holomorphic. This gives the claim on the coefficients.

(iii) We have (h_Λ(x)−e)u = 0 on ℤ. Let n ∈ Λ and q₊+1−n ≤ w/2. By (i) and (15.2), |u(n)| ≤ e^{−β_m(m+1)}|u(n₁)| for some n₁ with |n₁−n| ≤ m+1; if n₁ ∈ Λ and q₊+1−n₁ ≤ w, we can continue with n₁, and so on. If this ends at a point outside Λ or never, then u(n) = 0. Otherwise it ends at a point n_k ∈ Λ with q₊+1−n_k > w; then k(m+1) ≥ w/2 and |u(n)| ≤ e^{−β_mw/2} ≤ e^{−w}. The other end is treated in the same way. ∎

**Lemma 16.2 (from functions on Λ to modes).** In the situation of Lemma 16.1 let x ∈ ℝ, |x−x₀| < e^{−9m}, e ∈ ℝ, |e−e₀| ≤ e^{−6m}, κ ∈ [⅛,½], and let u ∈ ℓ²(Λ) be real with ‖u‖ = 1, ‖(h_Λ(x)−e)u‖ ≤ e^{−κw̃}. Suppose that |u| attains its maximum at a point a with dist(a,ℤ∖Λ) > w/2. Then there is an integer ϱ, M̃/16 ≤ ϱ ≤ M̃/8, such that for χ = 1_{[a−ϱ,a+ϱ]}

  ‖(h(x)−e)χu‖ ≤ e^{−2κw̃/3}‖χu‖, ‖(h_Λ(x)−e)(1−χ)u‖ ≤ 2e^{−2κw̃/3}, |u(a)| ≥ (5L)^{−1/2}.

In particular (e,χu/‖χu‖) is an M̃-mode of x at a.

**Proof.** |Λ| ≤ 5L gives the bound for |u(a)|. Let ℓ₁ = ⌊M̃/(100m⁶)⌋. Among the integers in [M̃/16,M̃/8] there are more than m⁶ disjoint blocks of length 2ℓ₁+1; so by Lemma 16.1(i) there is ϱ such that all n with ||n−a|−ϱ| ≤ ℓ₁ are weakly m-good for (h_Λ(x),e). For ||n−a|−ϱ| ≤ 2, (15.3) with ℓ = ℓ₁−2 gives

  |u(n)| ≤ e^{−β_m(ℓ₁−2−m)}|u(a)|+4e^{m^b}e^{−κw̃} ≤ e^{−w̃}|u(a)|+4e^{m^b−κw̃},

because ℓ₁−2−m ≥ w̃. The commutator [h_Λ(x),χ]u is supported on 4 points and is bounded there by the maximum of these |u(n)|. So ‖(h_Λ(x)−e)χu‖ ≤ e^{−κw̃}+2(e^{−w̃}|u(a)|+4e^{m^b−κw̃}) ≤ e^{−2κw̃/3}|u(a)| ≤ e^{−2κw̃/3}‖χu‖. Since w/2 > M̃/8+1, the points at distance ≤ 1 from supp χu lie in Λ, hence h_Λ(x)χu = h(x)χu. The second estimate follows by subtraction. Finally ϱ ≤ M̃/8 and 2κw̃/3 ≥ w̃/12 ≥ M̃^{ζ′}. ∎

*Remark.* If u is an eigenfunction as in Lemma 16.1(iii), then its maximum is attained at a point a with dist(a,ℤ∖Λ) > w/2, because e^{−w} < (5L)^{−1/2}. So Lemma 16.2 applies to it, with κ = ½.

## 17. Energies and slopes of modes

**17.1 Three statements.** For ς = ±1, M ≥ 1, x, y, E ∈ ℝ let

  𝔬_{ς,M}(x,y,E) = min{1, max(|E|, min{‖y−Tx−jω‖\_𝕋 : T ∈ G_ς, j ∈ ℤ, |j| ≤ 3M/4})} (= 1 if G_ς = ∅).

If (e,u) is a mode of x at a and (e′,u′) a mode of y at c, |a|, |c| ≤ M/4, then ‖(y+cω)−T(x+aω)‖\_𝕋 = ‖y−Tx−(ε_Ta−c)ω‖\_𝕋 with |ε_Ta−c| ≤ M/2. So 𝔬_{ς,M} is a lower bound for all the numbers 𝔬_ς(x+aω,y+cω,E) of Section 14. The statements are (|·| is the outer measure, if necessary):

**(Δ)\_M** For all x ∈ [0,1] outside a set of measure ≤ e^{−M^{σ₀}}: there are no e ∈ ℝ and no two-dimensional space 𝒱 ⊂ ℓ²([−M,M]) with ‖(h(x)−e)u‖ ≤ e^{−M^ζ}‖u‖ for all u ∈ 𝒱.

**(S)\_M** Let x(t) = x₀+μt, ⅛ ≤ |μ| ≤ 8, d̂(t) = d̂₀+ν̂t, Ê ∈ ℝ, max(|d̂₀|,|ν̂|,|Ê|) = 1. For all t ∈ [0,1] outside a set of measure ≤ e^{−M^{σ₀}}: |d̂(t)⟨u,h′(x(t))u⟩+Ê| ≥ e^{−M^ζ} for all M-modes (e,u) of x(t).

**(P)\_M** Let x(t) = x₀+μ₁t, y(t) = y₀+μ₂t, ⅛ ≤ max(|μ₁|,|μ₂|) ≤ 8, ς = ±1, |E| ≤ E_max. For all t ∈ [0,1] outside a set of measure ≤ e^{−M^{σ₀}} the following holds for 𝔬 = 𝔬_{ς,M}(x(t),y(t),E): if 𝔬 ≥ e^{−M^β}, then |e+ςe′−E| ≥ 𝔬e^{−M^ζ} for all M-modes (e,u) of x(t) and all M-modes (e′,u′) of y(t).

**Proposition 17.1.** There are numbers M₂, λ₂, depending only on v, R, m, c₀, such that (Δ)\_M, (S)\_M, (P)\_M hold for all λ ≥ λ₂, ω ∈ DC(c₀) and all integers M ≥ M₂.

The proof is by induction on M. We take M₂ large, in particular so large that ⌈M₂^η⌉ ≥ M₁, and λ₂ = max{λ₁, exp((4M₂²)^{0.9})}.

**17.2 Initial scales, M₂ ≤ M ≤ 4M₂².** Then λ ≥ e^{M^{0.9}}. Let u ∈ ℓ²([−M,M]), ‖u‖ = 1, e ∈ ℝ, ‖(h(x)−e)u‖ ≤ δ₀ with e^{−M^{0.8}} ≤ δ₀ ≤ e^{−M^ζ}. Then (Σ_n|v(x+nω)−e|²|u(n)|²)^{1/2} ≤ δ₀+2/λ ≤ 2δ₀.

*(Δ)\_M and (S)\_M.* By Corollary 14.2, with L = M and δ = e^{−M^ζ/4}, the numbers v(x+nω), |n| ≤ M, have distances ≥ e^{−M^ζ/4} from each other for all x outside a set of measure ≤ CM²e^{−cM^ζ/4}. Let x have this property. Then there is at most one n₁ with |v(x+n₁ω)−e| < ½e^{−M^ζ/4}, and it depends only on x and e; so the restriction of u to {n ≠ n₁} has norm ≤ 4δ₀e^{M^ζ/4}, and u is close to a multiple of δ_{n₁}. Two orthogonal unit vectors cannot both have this property with the same e, so (Δ)\_M holds (take δ₀ = e^{−M^ζ}). If (e,u) is an M-mode of x, take δ₀ = e^{−M^{ζ′}}: we get ‖u∓δ_{n₁}‖ ≤ e^{−M^{ζ′}/2} for one of the signs, and so |⟨u,h′(x)u⟩−v′(x+n₁ω)| ≤ Ce^{−M^{ζ′}/2}. For x = x(t) we also use Lemma 14.1(iii) with δ = e^{−M^ζ/2}: |d̂(t)v′(x(t)+nω)+Ê| ≥ e^{−M^ζ/2} for all |n| ≤ M, for t outside a set of measure ≤ CMe^{−cM^ζ/2}. This gives (S)\_M.

*(P)\_M.* Let (e,u), (e′,u′) be M-modes of x(t) and y(t). There is n with |n| ≤ M/4, |u(n)| ≥ M^{−1/2}; so |e−v(x(t)+nω)| ≤ 2M^{1/2}e^{−M^{ζ′}}, and in the same way |e′−v(y(t)+n′ω)| ≤ 2M^{1/2}e^{−M^{ζ′}} for some |n′| ≤ M/4. By Lemma 14.1(ii) with δ = e^{−M^ζ/2} for the lines x(t)+nω, y(t)+n′ω we have, outside a set of measure ≤ CM²e^{−cM^ζ/2}, |v(x(t)+nω)+ςv(y(t)+n′ω)−E| ≥ e^{−M^ζ/2}𝔬 for all these n, n′. So |e+ςe′−E| ≥ e^{−M^ζ/2}𝔬−4M^{1/2}e^{−M^{ζ′}} ≥ e^{−M^ζ}𝔬 if 𝔬 ≥ e^{−M^β}, because β < ζ′. ∎(initial scales)

**17.3 Good points.** Now let M > 4M₂² and suppose that (Δ), (S), (P) hold for all scales in [M₂,M). We use the notation (16.2); M̃ = ⌈M^{1/2}⌉ is one of these scales.

**Lemma 17.2.** In the situation of Lemma 16.1 with L ≤ 2M let x₁ ∈ ℝ, |x₁−x₀| < e^{−9m}, and suppose
- (T1) for no integer a with |a| ≤ 3M there are e ∈ ℝ and a two-dimensional 𝒱 ⊂ ℓ²([a−M̃,a+M̃]) with ‖(h(x₁)−e)u‖ ≤ e^{−M̃^ζ}‖u‖ for all u ∈ 𝒱;
- (T2) if |a|, |a′| ≤ 3M, |a−a′| > 3M̃/2, and e, e′ are the energies of M̃-modes of x₁ at a and at a′, then |e−e′| ≥ e^{−2M̃^ζ}.

Then the eigenvalues e₁,…,e_d of h_Λ(x₁) in D(e₀,r₁) satisfy |e_i−e_j| ≥ e^{−2M̃^ζ} for i ≠ j, and for the normalized real eigenfunctions u_i there are M̃-modes (e_i,ũ_i) of x₁ at points a_i ∈ Λ with ‖u_i−ũ_i‖ ≤ e^{−w̃/13}.

**Proof.** Let u₁,…,u_d be orthonormal real eigenfunctions. Let a = a_i be a maximum point of |u_i|. By Lemma 16.2 (κ = ½) there is ϱ such that (e_i,χu_i/‖χu_i‖), χ = 1_{[a−ϱ,a+ϱ]}, is an M̃-mode of x₁ at a, and ‖(h_Λ(x₁)−e_i)(1−χ)u_i‖ ≤ 2e^{−w̃/3}.

*Claim: ‖(1−χ)u_i‖ < e^{−w̃/12}.* Otherwise let f = (1−χ)u_i/‖(1−χ)u_i‖. Then ‖(h_Λ(x₁)−e_i)f‖ ≤ 2e^{−w̃/4} ≤ e^{−w̃/5}, and |f(n)| ≤ e^{−w+w̃/12} < (5L)^{−1/2} if dist(n,ℤ∖Λ) ≤ w/2 (Lemma 16.1(iii)). So the maximum of |f| is attained at a point a′ with dist(a′,ℤ∖Λ) > w/2, and Lemma 16.2 (κ = 1/5) gives an M̃-mode (e_i,χ′f/‖χ′f‖) of x₁ at a′. Its energy is again e_i, so |a−a′| ≤ 3M̃/2 by (T2). The functions χu_i and χ′f have disjoint supports, which are both contained in [a″−M̃,a″+M̃], a″ = ⌊(a+a′)/2⌋. So for u in their span ‖(h(x₁)−e_i)u‖ ≤ 2e^{−M̃^{ζ′}}‖u‖, a contradiction to (T1).

So ũ_i = χu_i/‖χu_i‖ satisfies ‖u_i−ũ_i‖ ≤ 2e^{−w̃/12} ≤ e^{−w̃/13}. Let i ≠ j. If |a_i−a_j| > 3M̃/2, then |e_i−e_j| ≥ e^{−2M̃^ζ} by (T2). Otherwise ũ_i, ũ_j are supported in one interval [a″−M̃,a″+M̃], and |⟨ũ_i,ũ_j⟩| ≤ 3e^{−w̃/13}. By (T1) there is u = αũ_i+βũ_j ≠ 0 with ‖(h(x₁)−e_i)u‖ > e^{−M̃^ζ}‖u‖, and ‖(h(x₁)−e_i)u‖ ≤ |α|e^{−M̃^{ζ′}}+|β|(e^{−M̃^{ζ′}}+|e_j−e_i|) ≤ 2‖u‖(2e^{−M̃^{ζ′}}+|e_i−e_j|). So |e_i−e_j| ≥ ¼e^{−M̃^ζ} ≥ e^{−2M̃^ζ}. ∎

*Intervals of the parameter.* Let r₀ = e^{−9m}/100. We cover [0,1] by intervals 𝒯_k = [t_k,t_k+r₀] ⊂ [0,1], 1 ≤ k ≤ 2/r₀, and let 𝔈 be the set of all multiples of e^{−6m}/16 in [−3,3].

*Application of Lemma 6.1.* If F is holomorphic in D(t_k,10r₀), |F| ≤ e^Ξ there, Ξ ≥ 1, and |F(t₁)| ≥ e^{−Ξ} for some t₁ ∈ 𝒯_k, then

  |{t ∈ 𝒯_k : |F(t)| < e^{−30KΞ}}| ≤ e^{−K} for all K ≥ 1.  (17.1)

[Apply Lemma 6.1 to z ↦ F(t_k+9r₀z); the point t₁ corresponds to a point of [0,1/9], and 𝒯_k to [0,1/9].]

**17.4 Near a resonance.** Let x(t) = x₀+μt, ⅛ ≤ |μ| ≤ 8, d̂(t) = d̂₀+ν̂t, Ê ∈ ℝ, max(|d̂₀|,|ν̂|,|Ê|) = 1. For each k and each e₀ ∈ 𝔈 let Λ, r₁, d, e_i(·) be as in Lemma 16.1 with L = M+2 and x(t_k) in place of x₀. (They depend on k and e₀.) Suppose d ≥ 1. For t ∈ D(t_k,10r₀), z ∈ D(0,r₀) the points x(t) and x(t)+zd̂(t) lie in D(x(t_k),e^{−9m}), since |d̂(t)| ≤ 3. So

  𝒬(t,z) = ∏\_{i,j=1}^d(e_i(x(t))−e_j(x(t)+zd̂(t))−zÊ)

is well defined, holomorphic in (t,z) (it is ∏\_iP(e_i(x(t))) with a polynomial P whose coefficients are holomorphic in (t,z), and a symmetric polynomial in the e_i(x(t))), and |𝒬| ≤ 1, because all factors are ≤ 2e^{−6m}+r₀.

**Lemma 17.3.** (i) 𝖱(t,z) = z^{−d}𝒬(t,z) is holomorphic in D(t_k,10r₀)×D(0,r₀), |𝖱| ≤ e^{10md}. For real t ∈ D(t_k,10r₀) for which the eigenvalues e_i(x(t)) are simple,

  𝖱(t,0) = ∏\_{i≠j}(e_i−e_j)·∏\_i(−d̂(t)g_i−Ê), g_i = ⟨u_i,h′(x(t))u_i⟩,  (17.2)

where e_i = e_i(x(t)) and u_i are the normalized real eigenfunctions.

(ii) For each fixed z ∈ [0,e^{−M̃^β/2}] and all t ∈ [0,1] outside a set of measure ≤ ¼e^{−M^{σ₀}}: |𝖱(t,z)| ≥ e^{−M^ζ/3} for all e₀ ∈ 𝔈 (with d ≥ 1) and all k with t ∈ 𝒯_k.

**Proof.** *Good points.* We show that 𝒯_k contains a point t₁ such that (T1), (T2) hold for x₁ = x(t₁), and

  |d̂(t₁)⟨u,h′(x₁)u⟩+Ê| ≥ e^{−M̃^ζ} for all M̃-modes (e,u) of x₁ at points a, |a| ≤ 3M.  (17.3)

Indeed, by (16.1) the condition (T1) for a fixed a is the condition in (Δ)\_{M̃} for the phase x(t)+aω, so it holds for t outside a set of measure ≤ 100e^{−M̃^{σ₀}}. (17.3) for a fixed a follows from (S)\_{M̃} for the line x(t)+aω. For (T2) we use (P)\_{M̃} with ς = −1, E = 0 for the lines x(t)+aω, x(t)+a′ω. The set G_{−1} consists of the identity, for which ‖(a′−a−j)ω‖\_𝕋 ≥ c₀(7M)^{−τ} if |a−a′| > 3M̃/2 and |j| ≤ 3M̃/4, and possibly of one reflection −x+c, for which we get the numbers ‖2x(t)+k′ω−c‖\_𝕋 with |k′| ≤ 7M. For t outside a set of measure ≤ CMe^{−10m} these are ≥ e^{−10m} for all k′. So 𝔬_{−1,M̃} ≥ e^{−10m} ≥ e^{−M̃^β} and |e−e′| ≥ e^{−10m−M̃^ζ} ≥ e^{−2M̃^ζ}. Altogether we exclude a set of measure ≤ CM²e^{−M̃^{σ₀}}+CMe^{−10m} < r₀, as M̃^{σ₀} ≥ M^{0.002} and m ≤ 2M^{0.001}.

(i) Let t₁ be a good point. By Lemma 17.2 the discriminant ∏\_{i≠j}(e_i(x(t))−e_j(x(t))), which is holomorphic in t, does not vanish at t₁. So for all t outside a discrete set the e_i(x(t)) are simple; for such t they are holomorphic functions of x near x(t), hence the d factors with i = j in 𝒬 are O(z) and 𝒬(t,z) = O(z^d) as z → 0. So the coefficients of z^l, l < d, in the power series of 𝒬 vanish for these t, hence for all t. This shows that 𝖱 is holomorphic; |𝖱| ≤ r₀^{−d} ≤ e^{10md} by the maximum principle in z. (17.2) follows from e_i′(x) = ⟨u_i,h′(x)u_i⟩ for real x.

(ii) Let t₁ ∈ 𝒯_k be good, x₁ = x(t₁), δ₁ = e^{−2M̃^ζ}. By Lemma 17.2 and Lemma 16.1(ii) the distance of e_i = e_i(x₁) to the rest of the spectrum of h_Λ(x₁) is ≥ δ₁. Since ‖h_Λ(x₁+ξ)−h_Λ(x₁)‖ ≤ C|ξ|, the function ξ ↦ e_i(x₁+ξ) is holomorphic for |ξ| ≤ cδ₁, with |e_i(x₁+ξ)−e_i| ≤ δ₁/2, and by Cauchy's estimates |e_i(x₁+ξ)−e_i−g_iξ| ≤ C|ξ|²/δ₁ for |ξ| ≤ cδ₁/2. By (17.3) and Lemma 17.2, |d̂(t₁)g_i+Ê| ≥ e^{−M̃^ζ}−Ce^{−w̃/13} ≥ ½e^{−M̃^ζ}. Let 0 < z ≤ e^{−M̃^β/2}; as ζ < β, z/δ₁ ≤ e^{−2M̃^ζ}. So the factors of 𝒬(t₁,z) with i ≠ j are ≥ δ₁−Cz ≥ δ₁/2, and those with i = j are ≥ z(½e^{−M̃^ζ}−Cz/δ₁) ≥ ¼ze^{−M̃^ζ}. So |𝖱(t₁,z)| ≥ e^{−3d²M̃^ζ}, and by continuity this holds for z = 0 too. As d ≤ m⁶, (17.1) applies to F = 𝖱(·,z) with Ξ = 10m^{12}M̃^ζ. Take K = M^{2σ₀}. Then 30KΞ ≤ CM^{2σ₀+12η+ζ/2} ≤ M^ζ/3, because 2σ₀+12η+ζ/2 = 0.22. The number of pairs (k,e₀) is ≤ e^{16m}, and e^{16m−K} ≤ ¼e^{−M^{σ₀}}. ∎

**17.5 Proof of (Δ)\_M and (S)\_M.** Let t be a point outside the exceptional set of Lemma 17.3(ii) for z = 0, t ∈ 𝒯_k, x = x(t).

(Δ)\_M: take x(t) = t, d̂ = 0, Ê = 1. Suppose that there are e and 𝒱 as in (Δ)\_M; then |e| ≤ 2. Choose e₀ ∈ 𝔈 with |e−e₀| ≤ e^{−6m}/16. As Λ ⊃ [−M−1,M+1], (h_Λ(x)−e)u = (h(x)−e)u for u ∈ 𝒱. So h_Λ(x) has at least two eigenvalues (with multiplicity) in [e−2e^{−M^ζ},e+2e^{−M^ζ}]; otherwise some u ∈ 𝒱∖{0} would be orthogonal to the corresponding eigenfunctions. They lie in D(e₀,r₁); so |e_i−e_j| ≤ 4e^{−M^ζ} for some i ≠ j. All other factors in (17.2) are ≤ 1 in absolute value (the last ones are −1); so |𝖱(t,0)| ≤ 4e^{−M^ζ}, a contradiction. [If there are two equal eigenvalues, then 𝖱(t,0) = 0 by continuity.]

(S)\_M: let (e,u) be an M-mode of x and choose e₀ as before. There is an eigenvalue e_i of h_Λ(x) with |e_i−e| ≤ e^{−M^{ζ′}}, and e_i ∈ D(e₀,r₁). In (17.2) all factors are ≤ C, so all of them are ≥ C^{−d²}e^{−M^ζ/3} ≥ e^{−M^ζ/2}. The other eigenvalues of h_Λ(x) have distances ≥ e^{−M^ζ/2} from e_i if they lie in D(e₀,r₁), and ≥ ¼e^{−6m} otherwise. So ‖u∓u_i‖ ≤ Ce^{M^ζ/2−M^{ζ′}} ≤ e^{−M^{ζ′}/2} for one of the signs, and |d̂(t)⟨u,h′(x)u⟩+Ê| ≥ |d̂(t)g_i+Ê|−Ce^{−M^{ζ′}/2} ≥ e^{−M^ζ/2}−Ce^{−M^{ζ′}/2} ≥ e^{−M^ζ}. ∎

**17.6 Proof of (P)\_M.** The statement does not change if we exchange the roles of x and y and replace E by ςE: |e+ςe′−E| = |e′+ςe−ςE|, and ‖y−Tx−jω‖\_𝕋 = ‖x−T^{−1}y+ε_Tjω‖\_𝕋 with T^{−1} ∈ G_ς. So let |μ₁| ≥ |μ₂|; then ⅛ ≤ |μ₁| ≤ 8. We may assume x₀, y₀ ∈ [0,1]. For T ∈ G_ς, Tx = ε_Tx+c_T, |j| ≤ 3M/4 and q ∈ ℤ let

  d_{T,j,q}(t) = y(t)−ε_Tx(t)−c_T−jω−q = d₀+νt (d₀ = d₀(T,j,q), ν = μ₂−ε_Tμ₁), z₀ = e^{−M̃^β/2}.

**Case 1: |E| ≥ z₀, or max(|d₀|,|ν|) ≥ z₀ for all T, j, q.** For all k and all e₀, e₀′ ∈ 𝔈 with |e₀+ςe₀′−E| ≤ ½ apply Lemma 16.1 with L = ⌈M/4⌉+2, first with x(t_k), e₀, and then with y(t_k), e₀′. We get intervals Λ, Λ′ ⊂ [−0.3M,0.3M] and eigenvalues e_i(x(t)), 1 ≤ i ≤ d, of h_Λ(x(t)), and e′\_j(y(t)), 1 ≤ j ≤ d′, of h_{Λ′}(y(t)). Let

  F(t) = ∏\_{i,j}(e_i(x(t))+ςe′\_j(y(t))−E), t ∈ D(t_k,10r₀);

F is holomorphic and |F| ≤ 1.

*𝒯_k contains a point t₁ with |F(t₁)| ≥ e^{−2dd′M̃^β}.* By (P)\_{M̃} we can exclude a set of measure ≤ M²e^{−M̃^{σ₀}} such that for the other t the conclusion of (P)\_{M̃} holds for all pairs of phases x(t)+aω, y(t)+cω, |a|, |c| ≤ 0.3M. If |E| < z₀, we also exclude all t with |d_{T,j,q}(t)| < e^{−M̃^β} for some T, j, q. For given T, j, q this set is empty if |ν| ≤ z₀/4 (then |d₀| ≥ z₀, |d(t)| ≥ ¾z₀), and has measure ≤ 8e^{−M̃^β}/z₀ = 8z₀ otherwise. As only ≤ CM triples (T,j,q) matter, we exclude a set of measure ≤ M²e^{−M̃^{σ₀}}+CMz₀ < r₀. Let t₁ ∈ 𝒯_k be one of the remaining points. Let u_i be a normalized real eigenfunction of h_Λ(x(t₁)) with eigenvalue e_i, and u′\_j one of h_{Λ′}(y(t₁)) with eigenvalue e′\_j. By Lemma 16.2 and the remark after it e_i is the energy of an M̃-mode of x(t₁) at some a ∈ Λ, and e′\_j the energy of an M̃-mode of y(t₁) at some c ∈ Λ′. For T ∈ G_ς, |j̃| ≤ 3M̃/4

  ‖(y+cω)−T(x+aω)−j̃ω‖\_𝕋 = ‖y−Tx−(ε_Ta−c+j̃)ω‖\_𝕋, |ε_Ta−c+j̃| ≤ 0.6M+3M̃/4 ≤ 3M/4.

So 𝔬_{ς,M̃}(x+aω,y+cω,E) ≥ 𝔬_{ς,M}(x,y,E) ≥ e^{−M̃^β} at t₁, and (P)\_{M̃} gives |e_i+ςe′\_j−E| ≥ e^{−M̃^β−M̃^ζ} ≥ e^{−2M̃^β}.

By (17.1) with Ξ = 2m^{12}M̃^β, K = M^{2σ₀} we get |F(t)| ≥ e^{−M^ζ/3} for all k, e₀, e₀′ and all t ∈ 𝒯_k outside a set of total measure ≤ e^{22m−K} ≤ e^{−M^{σ₀}}; here 2σ₀+12η+β/2 = 0.32 < ζ. Let t be such a point, and let (e,u), (e′,u′) be M-modes of x(t) and y(t) with |e+ςe′−E| ≤ ¼. Choose e₀, e₀′ ∈ 𝔈 at distance ≤ e^{−6m}/16 from e, e′. As Λ, Λ′ ⊃ [−M/4−1,M/4+1], there are e_i(x(t)) and e′\_j(y(t)) with |e_i−e|, |e′\_j−e′| ≤ e^{−M^{ζ′}}, and they belong to the discs D(e₀,r₁), D(e₀′,r₁′). So |e+ςe′−E| ≥ |e_i+ςe′\_j−E|−2e^{−M^{ζ′}} ≥ |F(t)|−2e^{−M^{ζ′}} ≥ e^{−M^ζ}, which is more than (P)\_M.

**Case 2: |E| < z₀, and max(|d₀|,|ν|) < z₀ for some T ∈ G_ς, |j| ≤ 3M/4, q.** Fix such T, j, q, let d(t) = d_{T,j,q}(t) and z = max(|E|,|d₀|,|ν|) < z₀. If z = 0, then 𝔬_{ς,M} = 0 for all t and nothing has to be proved. Let z > 0. We have y(t) ≡ T(x(t)+ε_T(jω+d(t))) mod 1. As χ(T) = −ς, (13.5) gives

  ςh(y(t)) = −𝖴_T𝖲_{ε_Tj}h(x(t)+ε_Td(t))𝖲_{ε_Tj}^{−1}𝖴_T^{−1}.

So if (e′,u′) is an M-mode of y(t), then u″ = 𝖲_{ε_Tj}^{−1}𝖴_T^{−1}u′ is a unit vector with support in ε_Tj+[−M/4,M/4] ⊂ [−M,M], and ‖(h(x(t)+ε_Td(t))−e″)u″‖ ≤ e^{−M^{ζ′}} for e″ = −ςe′. Apply Lemma 17.3 with μ = μ₁, d̂ = ε_Td/z, Ê = E/z and this z. Let t ∈ 𝒯_k be a point outside the exceptional set of (ii). By the choice of T, j, 𝔬 := 𝔬_{ς,M}(x(t),y(t),E) ≤ max(|E|,|d₀|+|ν|) ≤ 2z.

Suppose that 𝔬 ≥ e^{−M^β} and |e+ςe′−E| = |e−e″−E| < 𝔬e^{−M^ζ} for some M-modes (e,u) of x(t), (e′,u′) of y(t). Choose e₀ ∈ 𝔈 with |e−e₀| ≤ e^{−6m}/16; then |e″−e₀| ≤ e^{−6m}/8, since |e″−e| ≤ 3z₀. As Λ ⊃ [−M−1,M+1], there are eigenvalues e_i = e_i(x(t)) and e\*\_j = e_j(x(t)+zd̂(t)) in D(e₀,r₁) with |e_i−e|, |e\*\_j−e″| ≤ e^{−M^{ζ′}}. Therefore

  |e_i−e\*\_j−zÊ| ≤ 2ze^{−M^ζ}+2e^{−M^{ζ′}} ≤ 3ze^{−M^ζ},  (17.4)

because z ≥ ½e^{−M^β} and β < ζ′. Number the eigenvalues of both operators in D(e₀,r₁) in increasing order: e₁ ≤ … ≤ e_d, e\*₁ ≤ … ≤ e\*\_d. For all real x in D(x(t_k),e^{−9m}) exactly d eigenvalues of h_Λ(x) are in D(e₀,r₁), and none is on the circle; so the number of eigenvalues < e₀−r₁ does not depend on x either, and Weyl's inequality gives |e_l−e\*\_l| ≤ C|d(t)| ≤ Cz for 1 ≤ l ≤ d. So the d factors e_l−e\*\_l−zÊ of 𝒬(t,z) are ≤ C′z, and the other factors are ≤ 1. If the pair (i,j) of (17.4) has i ≠ j in this numbering, then |𝖱(t,z)| ≤ (C′)^d·3ze^{−M^ζ}; if i = j, then |𝖱(t,z)| ≤ (C′)^{d−1}·3e^{−M^ζ}. Both contradict |𝖱(t,z)| ≥ e^{−M^ζ/3}. This proves (P)\_M, and Proposition 17.1. ∎

## 18. Large deviations for the free two-particle operator

In Sections 18–22 λ ≥ λ₂ and ω ∈ DC(c₀). H_{ω,θ,W} denotes the operator λ^{−1}Δ+v(θ₁+n₁ω)+v(θ₂+n₂ω)+W(n) on ℓ²(ℤ²), as in Part I but with the new v; good sites in ℤ² are defined as in 5.1.

**Lemma 18.1.** Let M ≥ C, |E| ≤ E_max, x, y ∈ ℝ, and suppose |e+e′−E| ≥ e^{−2M^β} for all M-modes (e,u) of x and all M-modes (e′,u′) of y. Then 𝒥_{M,γ₃}(0;H_{ω,θ,0},E) ≤ ¼e^{−2γ₃M} for all θ ∈ ℝ² with |θ₁−x|+|θ₂−y| ≤ e^{−5γ₃M}.

**Proof.** Let Λ = [−M,M], and let e_i, u_i and e′\_j, φ_j be the eigenvalues and orthonormal real eigenfunctions of h_Λ(x) and of h_Λ(y) on ℓ²(Λ), 1 ≤ i, j ≤ 2M+1. Put

  𝓘 = {i : |u_i(0)| ≥ e^{−M/4}}, 𝓙 = {j : |φ_j(0)| ≥ e^{−M/4}}.

*(a) For i ∈ 𝓘, e_i is the energy of an M-mode of x.* Let N = ⌊M/8⌋ and let m be the smallest integer ≥ N^{0.001}. By Lemma 15.3 at most m⁶ ≤ N^{0.01} sites of [−N,N] are not weakly m-good for (h_Λ(x),e_i). If (D2) of Lemma 15.2 (n₀ = 0, I = Λ, E = e_i) were true, then 0 would be N-good, and by (15.2) |u_i(0)| ≤ e^{−β_N(N+1)} ≤ e^{−(5/2)(M/8)} < e^{−M/4}. So (D2) is false: there is u with ‖u‖ = 1, supp u ⊂ [−N,N], ‖(h_Λ(x)−e_i)u‖ < e^{−L^{0.9}}, L ≥ N^{0.75}. We may take u real, and L^{0.9} ≥ N^{0.675} ≥ M^{ζ′}. So (e_i,u) is an M-mode of x.

In the same way e′\_j is the energy of an M-mode of y for j ∈ 𝓙. So |e_i+e′\_j−E| ≥ e^{−2M^β} for i ∈ 𝓘, j ∈ 𝓙.

*(b) The contour.* Let 𝒮 be the set of all eigenvalues of the operators h_{S′}(x) on ℓ²(S′) and of all numbers E−e′ with eigenvalues e′ of h_{S′}(y) on ℓ²(S′), for all nonempty intervals S′ ⊂ Λ. 𝒮 has at most M⁴ elements. As M⁴e^{−M^{0.66}} is much smaller than e^{−2M^β}, there are real numbers ζ₀ < ζ₁ < … < ζ_p with ζ₀ < −2, ζ_p > 2, |ζ_k| ≤ 3, ζ_k−ζ_{k−1} < e^{−2M^β}, and dist(ζ_k,𝒮) ≥ e^{−M^{0.66}} for all k. Let 𝔎 be the set of all k for which the interval (ζ_{k−1},ζ_k) contains some e_i, i ∈ 𝓘. For k ∈ 𝔎 it contains no E−e′\_j with j ∈ 𝓙, by (a). Let 𝖢 be the union of the circles with the diameters [ζ_{k−1},ζ_k], k ∈ 𝔎, positively oriented. The distance of a real number s to a circle with a diameter [p′,p″] ⊂ ℝ is min{|s−p′|,|s−p″|}. So

  |ζ−s| ≥ e^{−M^{0.66}} for all ζ ∈ 𝖢, s ∈ 𝒮.  (18.1)

The length of 𝖢 is ≤ 1. Let "inside" mean "inside one of the circles".

*(c) The function g.* We consider h_Λ(x) and h_Λ(y) on ℓ²(Λ) and put

  g = −(1/2πi)∮\_𝖢 (h_Λ(x)−ζ)^{−1}δ₀ ⊗ (h_Λ(y)−(E−ζ))^{−1}δ₀ dζ.

By the residue theorem

  g = Σ_{i,j} u_i(0)φ_j(0)·κ_{ij}·u_i⊗φ_j, κ_{ij} = (1_{e_i inside}−1_{E−e′\_j inside})/(e_i+e′\_j−E),

where κ_{ij} = 0 if e_i+e′\_j = E. [−1/((e_i−ζ)(e′\_j+ζ−E)) has at ζ = e_i the residue 1/(e_i+e′\_j−E), at ζ = E−e′\_j the residue −1/(e_i+e′\_j−E); if the two points coincide, there is a double pole with residue 0.] So g is real, supp g ⊂ Λ×Λ = Q_M(0), and by (18.1) ‖g‖ ≤ e^{2M^{0.66}}. Moreover, on Λ×Λ,

  (h_Λ(x)⊗1+1⊗h_Λ(y)−E)g = Σ_{i,j}u_i(0)φ_j(0)(1_{e_i inside}−1_{E−e′\_j inside})u_i⊗φ_j = δ₀⊗δ₀−P_xδ₀⊗δ₀−δ₀⊗P_yδ₀,

where P_x is the projection to the u_i with e_i not inside, and P_y the projection to the φ_j with E−e′\_j inside. All i ∈ 𝓘 have e_i inside, and no j ∈ 𝓙 has E−e′\_j inside. So ‖P_xδ₀‖², ‖P_yδ₀‖² ≤ (2M+1)e^{−M/2}.

*(d) The boundary.* Let H′ = h(x)⊗1+1⊗h(y) on ℓ²(ℤ²). (H′−E)g is the function in (c) on Λ×Λ, and outside it has the values λ^{−1}g(±M,n₂) at (±(M+1),n₂) and λ^{−1}g(n₁,±M) at (n₁,±(M+1)). *Claim: |((h_Λ(x)−ζ)^{−1}δ₀)(±M)| ≤ e^{−M/2} for ζ ∈ 𝖢, and the same for y and E−ζ.* Let N = ⌊M/4⌋, n₀ = ±M, and let m be the smallest integer ≥ N^{0.001}. We apply Lemma 15.2 to h_Λ(x) and the energy ζ. (D1): by Lemma 15.3 at most m⁶ sites of [n₀−N,n₀+N] are not totally m-good for (x,Re ζ), and |ζ−Re ζ| ≤ e^{−2M^β} is small enough for (15.1). (D2): let u be supported in S = [y₀−L,y₀+L] ⊂ [n₀−N,n₀+N], L ≥ N^{0.75}. Then ‖(h_Λ(x)−ζ)u‖ ≥ min{dist(ζ,spec h_{S∩Λ}(x)|\_{ℓ²(S∩Λ)}), |2E₁−ζ|}‖u‖ ≥ e^{−M^{0.66}}‖u‖ ≥ e^{−L^{0.9}}‖u‖ by (18.1). So n₀ is N-good. The function G = (h_Λ(x)−ζ)^{−1}δ₀, extended by 0, satisfies (h_Λ(x)−ζ)G = 0 on [n₀−N,n₀+N], and (15.2) gives |G(n₀)| ≤ e^{−β_N(N+1)}‖G‖ ≤ e^{−(5/2)(M/4)+M^{0.66}} ≤ e^{−M/2}. For y the energy is E−ζ, |E−Re ζ| ≤ E_max+3 ≤ E₁, and the proof is the same.

So |g(±M,n₂)|, |g(n₁,±M)| ≤ e^{−M/2+M^{0.66}}, and altogether ‖(H′−E)g−δ₀‖ ≤ CM^{1/2}e^{−M/4}. If we replace (x,y) by θ, the potential changes by ≤ Ce^{−5γ₃M}, γ₃ = 1/20, and ‖(H_{ω,θ,0}−E)g−δ₀‖ ≤ CM^{1/2}e^{−M/4}+Ce^{−M/4+2M^{0.66}} ≤ e^{−4γ₃M}. So 𝒥_{M,γ₃}(0;H_{ω,θ,0},E) ≤ e^{−8γ₃M}+e^{−2γ₃M−2M^b+4M^{0.66}} ≤ ¼e^{−2γ₃M}. ∎

For 𝔬 > 0 and M ≥ 1 let now

  𝔉_M(𝔬) = {θ ∈ ℝ² : ‖θ₂−Tθ₁−jω‖\_𝕋 ≤ 𝔬 for some T ∈ G with χ(T) = −1 and some integer |j| ≤ 3M/4}.

**Proposition 18.2.** For M ≥ C the following statement (F)\_M holds: for |E| ≤ E_max, e^{−M^{1/5}} ≤ 𝔬 ≤ 1, θ ∈ ℝ² and e ∈ ℝ² with ⅛ ≤ max(|e₁|,|e₂|) ≤ 8, the set of all t ∈ [0,1] with

  𝒥_{M,γ₃}(0;H_{ω,θ+te,0},E) > ¼e^{−2γ₃M}, and (|E| ≥ 𝔬 or θ+te ∉ 𝔉_M(𝔬)),

has measure ≤ e^{−M^{σ₀}}.

Proof. Apply (P)\_M with ς = 1 to the lines x(t) = θ₁+te₁, y(t) = θ₂+te₂; G_{+1} = {T ∈ G : χ(T) = −1}. If |E| ≥ 𝔬 or θ+te ∉ 𝔉_M(𝔬), then 𝔬_{1,M}(x(t),y(t),E) ≥ 𝔬 ≥ e^{−M^β}. So for all t outside a set of measure ≤ e^{−M^{σ₀}} with this property |e+e′−E| ≥ 𝔬e^{−M^ζ} ≥ e^{−2M^β} for all M-modes of x(t) and of y(t), and Lemma 18.1 applies with x = x(t), y = y(t). ∎

[If v = cos2πx, then χ(T) = −1 for Tx = ±x+½, and 𝔉_M(𝔬) is described by ‖θ₁±θ₂+jω−½‖\_𝕋 ≤ 𝔬, as in (5.5).]

## 19. One particle at typical phases

This section is needed only for odd v. Let λ ≥ λ₂, ω ∈ DC(c₀).

**Definition 19.1.** Let M₃ ≥ M₂ be an integer. A phase x ∈ ℝ is called *typical from the scale M₃ on*, x ∈ Typ_ω(M₃), if for all integers M ≥ M₃ and all a, a′ ∈ ℤ with |a|, |a′| ≤ exp(M^{σ₃}):
- (t1) for every e ∈ ℝ every two-dimensional space 𝒱 ⊂ ℓ²([a−M,a+M]) contains u with ‖u‖ = 1, ‖(h(x)−e)u‖ ≥ e^{−M^ζ};
- (t2) if |a−a′| > M and e, e′ are energies of M-modes of x at a and at a′, then |e−e′| ≥ e^{−2M^ζ};
- (t3) |⟨u,h′(x)u⟩| ≥ e^{−M^ζ} for all M-modes (e,u) of x at a.

The set depends also on λ. Typ_ω(M₃)+1 = Typ_ω(M₃). The definition makes sense for every ω ∈ ℝ. It is used in this form in Lemma 19.2(ii).

**Lemma 19.2.** (i) |[0,1]∖Typ_ω(M₃)| ≤ Σ_{M≥M₃}e^{−M^{σ₃}} if M₃ ≥ C. (ii) {(ω,x) ∈ ℝ² : x ∈ Typ_ω(M₃)} is a Borel set.

Proof. (i) Fix M. By (16.1) the conditions for the sites a, a′ are conditions for the phases x+aω, x+a′ω. (Δ)\_M, and (S)\_M for x(t) = t+aω, d̂ = 1, Ê = 0, show that (t1) and (t3) hold for a given a outside a set of measure ≤ 2e^{−M^{σ₀}}. For (t2) use (P)\_M with ς = −1, E = 0 for the lines t+aω, t+a′ω. G_{−1} consists of the identity, for which we have ‖(a′−a−j)ω‖\_𝕋 ≥ c₀(4exp(M^{σ₃}))^{−τ} for |j| ≤ 3M/4, |a−a′| > M, and possibly of a reflection −x+c, for which ‖2t+k′ω−c‖\_𝕋 ≥ exp(−M^{2σ₃}) for all |k′| ≤ 3exp(M^{σ₃}) outside a set of measure ≤ Cexp(M^{σ₃}−M^{2σ₃}). So 𝔬_{−1,M} ≥ exp(−M^{2σ₃}) ≥ e^{−M^β}, and (P)\_M gives |e−e′| ≥ exp(−M^{2σ₃}−M^ζ) ≥ e^{−2M^ζ} outside a set of measure ≤ e^{−M^{σ₀}} for each pair a, a′. The sum of all these measures for fixed M is ≤ Cexp(2M^{σ₃}−M^{σ₀})+Cexp(M^{σ₃}−M^{2σ₃}) ≤ exp(−M^{σ₃}), because σ₃ = 0.001 and σ₀ = 0.004.

(ii) For fixed M, a, a′ the set of all (ω,x) for which (t1), (t2) or (t3) is false is a countable union of closed sets. For (t2), for instance, it is the union over l ∈ ℕ of the projections to (ω,x) of the closed sets of all (ω,x,e,u,e′,u′) such that (e,u), (e′,u′) are M-modes at a, a′ and |e−e′| ≤ e^{−2M^ζ}−1/l; here (e,u,e′,u′) lies in a compact set. ∎

**Proposition 19.3.** Let x ∈ Typ_ω(M₃), M₃ ≥ C. There is a constant C₁₉, depending only on v, R, m, c₀ and M₃, such that the following holds with 𝓁(r) = exp(C₁₉(log(3+r))^{1000}), r ≥ 0. ℓ²(ℤ) has an orthonormal basis of real eigenfunctions ψ_i, i ∈ ℕ, of h(x), h(x)ψ_i = ℰ_iψ_i, and there are a_i ∈ ℤ such that with 𝓁_i := 𝓁(|a_i|), g_i := ⟨ψ_i,h′(x)ψ_i⟩

  |ψ_i(n)| ≤ 𝓁_ie^{−|n−a_i|} (n ∈ ℤ), |ℰ_i−ℰ_{i′}| ≥ (𝓁_i𝓁_{i′})^{−1} (i ≠ i′), |g_i| ≥ 𝓁_i^{−1}.  (19.1)

For every finite interval S of integers #{i : a_i ∈ S} ≤ 2|S|+max_{n∈S}log 𝓁(|n|), where |S| is the number of points of S.

**Proof.** (o) *A remark.* Let M ≥ M₃, E ∈ ℝ, |E| ≤ 2, n₀ ∈ ℤ, N = ⌊M/8⌋. *If n₀ is not N-good for (h(x),E), then x has an M-mode at n₀ with the energy E.* This is part (a) of the proof of Lemma 18.1, with ℤ in place of Λ and n₀ in place of 0. [Lemma 15.3 gives (D1), so (D2) is false.]

(i) *Polynomially bounded solutions.* Let ψ ≢ 0, h(x)ψ = Eψ, |ψ(n)| ≤ C_ψ(1+|n|)², E ∈ ℝ, |E| ≤ 2, and ψ(n₁) ≠ 0. By (15.2) n₁ is not N-good for (h(x),E) if N is large. So for all large M there is an M-mode of x at n₁ with energy E, and by (t2) there is none at n₀ if M < |n₀−n₁|, |n₀| ≤ exp(M^{σ₃}). By (o) all these n₀ are ⌊M/8⌋-good. Let r = |n−n₁|, 2M ≤ r ≤ ¼exp(M^{σ₃}). Then (15.3) with n in place of n₀, ⌊M/8⌋ in place of M and ℓ = r−M−1 gives

  |ψ(n)| ≤ e^{−(5/2)(r−M−1−M/8)}max_{|n′−n|≤r}|ψ(n′)| ≤ e^{−r}C_ψ(2+|n₁|+2r)².

For M → ∞ these ranges of r cover all large r. So ψ ∈ ℓ²(ℤ). By the general theorem on eigenfunction expansions (see 11.4; the proof is the same on ℓ²(ℤ)) for almost all E with respect to the spectral measure of h(x) there is a solution ψ ≢ 0 as above. So this measure is carried by the countable set of eigenvalues, and h(x) has a complete orthonormal system of eigenfunctions, which can be chosen real.

(ii) *Decay.* Let ψ be a normalized real eigenfunction with eigenvalue E, and let a be a maximum point of |ψ|. Let M_a be the smallest integer M ≥ M₃ with |a| ≤ ½exp(M^{σ₃}), and let M ≥ M_a. If a were ⌊M/8⌋-good, (15.2) would give |ψ(a)| < |ψ(a)|. So there is an M-mode at a with energy E, and as in (i) |ψ(n)| ≤ e^{−r}|ψ(a)| ≤ e^{−r} for 2M ≤ r = |n−a| ≤ ¼exp(M^{σ₃}). These ranges for M = M_a, M_a+1, … cover [2M_a,∞). So

  |ψ(n)| ≤ e^{−|n−a|} for |n−a| ≥ 2M_a, |ψ(n)| ≤ e^{2M_a−|n−a|} for all n.  (19.2)

(iii) *From eigenfunctions to modes.* In (ii) let M ≥ 64M_a, χ = 1_{[a−⌊M/8⌋,a+⌊M/8⌋]}. By (19.2) ‖(1−χ)ψ‖ and ‖(h(x)−E)χψ‖ are ≤ e^{−M/9}. So (E,ũ), ũ = χψ/‖χψ‖, is an M-mode of x at a, and ‖ψ−ũ‖ ≤ 2e^{−M/9}.

(iv) *Gaps and slopes.* Let ψ, ψ′ be orthonormal real eigenfunctions with eigenvalues E, E′ and maximum points a, a′. Let M = 64(M_a+M_{a′}), and let ũ, ũ′ be the M-modes of (iii). If |a−a′| > M, then |E−E′| ≥ e^{−2M^ζ} by (t2). If |a−a′| ≤ M, then both modes are supported in [a−2M,a+2M] and are nearly orthogonal, and (t1) for the scale 2M gives |E−E′| ≥ ¼e^{−(2M)^ζ}, as at the end of the proof of Lemma 17.2. So |E−E′| ≥ e^{−M} in both cases. (t3) for M = 64M_a gives |⟨ψ,h′(x)ψ⟩| ≥ e^{−M^ζ}−Ce^{−M/9} ≥ e^{−M}. Since M_a ≤ M₃+1+(log(2+2|a|))^{1000}, there is C₁₉ with 𝓁(|a|) = exp(C₁₉(log(3+|a|))^{1000}) ≥ e^{64M_a} for all a, and (19.1) holds.

(v) *The count.* Let r₂ = 3max{M_{a_i} : a_i ∈ S} and let S′ be the r₂-neighbourhood of S. By (19.2) Σ_{n∈S′}|ψ_i(n)|² ≥ ½ if a_i ∈ S. So #{i : a_i ∈ S} ≤ 2Σ_{n∈S′}Σ_i|ψ_i(n)|² = 2(|S|+2r₂), and 4r₂ = 12max M_{a_i} ≤ max_{n∈S}log 𝓁(|n|). ∎

## 20. The operators on the diagonal lines, general v

**20.1 Setting of Sections 20–22.** Let M₃ ≥ M₂ be an integer, and M₃ ≥ C with the constant C of Proposition 19.3 if v is odd. Let λ ≥ λ₂, ω ∈ DC(c₀), φ ∈ ℝ, and f with f(k) = 0 for |k| > R, |f| ≤ mλ. We suppose

- if v is of type II: ‖φ−½−jω‖\_𝕋 ≥ c₀(1+|j|)^{−τ} for all j ∈ ℤ, that is (13.3);
- if v is odd: the four phases −φ/2, −φ/2+½, −(φ+ω)/2, −(φ+ω)/2+½ belong to Typ_ω(M₃).  (20.1)

In Sections 20–22 the constants C may also depend on M₃. U, U^{[α,β]}, 𝒲, H_t^W = h(t)⊗1+1⊗h(φ+t)+W, strip sites, free sites and the statement (L)\_M are as in 7.1, with the new h and with σ = 10^{−5}. H_t^W is 1-periodic in t. By the normalization in 13.1 the set {T ∈ G : χ(T) = −1} contains x ↦ x+½ if v is of type II, x ↦ −x if v is odd, and no other element. For θ(t) = (t+n₁ω,φ+t+n₂ω) we have

  θ₂(t)−(θ₁(t)+½)−jω = φ−½−(n₁−n₂+j)ω, θ₂(t)+θ₁(t)−jω = 2t+φ+(n₁+n₂−j)ω.  (20.2)

**Lemma 20.1 (free sites).** Let M ≥ C, |E| ≤ E_max, |n₁−n₂| ≤ exp(M^{1/6}). Then 𝒥_{M,γ₃}(n;H_t^0,E) ≤ ¼e^{−2γ₃M} for all t ∈ [0,1] outside a set of measure ≤ 2e^{−M^{σ₀}}. So, if n is a free site, it is M-good for (H_t^W,E) for these t and all W ∈ 𝒲.

Proof. As for Lemma 7.1, with Proposition 18.2, e = (1,1), 𝔬 = e^{−M^{1/5}}. By (20.2) θ(t) ∈ 𝔉_M(𝔬) means that ‖φ−½−(n₁−n₂+j)ω‖\_𝕋 ≤ 𝔬 for some |j| ≤ 3M/4 and v is of type II, which is impossible by (13.3), or that ‖2t+φ+(n₁+n₂−j)ω‖\_𝕋 ≤ 𝔬 for some |j| ≤ 3M/4 and v is odd; these t form a set of measure ≤ 4M𝔬 ≤ e^{−M^{σ₀}}. ∎

**Lemma 20.2 (initial scales).** If M ≥ C and λ ≥ e^{2√M}, then (L)\_M holds.

Proof. Let n be a strip site, y ∈ Q_M(n), so |y₁−y₂| ≤ 5M. The potential of H_t^W at y is V_t(y) = v(t+y₁ω)+v(φ+t+y₂ω)+W(y). Let δ = e^{−√M/2}. Lemma 14.1(ii) with ς = 1 and E−W(y) in place of E (|E−W(y)| ≤ E_max+m ≤ 2E_max) shows that |V_t(y)−E| ≥ δ𝔬₁ outside a set of t of measure ≤ Cδ^c, where 𝔬₁ = 𝔬₁(t+y₁ω,φ+t+y₂ω,E−W(y)). By (20.2) with j = 0 and (13.3), 𝔬₁ ≥ min{c₀(1+5M)^{−τ},‖2t+φ+(y₁+y₂)ω‖\_𝕋} ≥ δ outside a set of measure ≤ 2δ (the second number occurs only for odd v). So |V_t(y)−E| ≥ δ_M := e^{−√M} for all y ∈ Q_M(n), for t outside a set of measure ≤ (2M+1)²(Cδ^c+2δ) ≤ e^{−M^σ}. The rest is the second half of the proof of Lemma 7.2. ∎

*Polynomial approximation.* v is holomorphic and bounded in |Im z| < 2ρ₀. So there are a trigonometric polynomial v_M of degree ≤ M² and a polynomial 𝗉_M of degree ≤ M², both real on ℝ, with

  |v−v_M| ≤ Ce^{−cM²} on ℝ, |v−𝗉_M| ≤ Ce^{−cM²} on [0,2].  (20.3)

If the potential in 𝒥_{M,γ}, γ ∈ {γ_M,γ₃}, is changed by ≤ Ce^{−cM²}, then 𝒥_{M,γ} changes by ≤ e^{−M^{3/2}}, because 𝒥 ≤ 1 and minimizers have norms ≤ e^{γM+M^b}.

**Lemma 20.3 (strip sites).** For M ≥ C the statement (L)\_M implies: for all W ∈ 𝒲, |E| ≤ E_max, t ∈ ℝ, j ∈ ℤ, at most M⁸ strip sites n at scale M with |n₁+n₂−j| ≤ exp(M^σ/4) are not fairly M-good for (H_t^W,E).

Proof. As for Lemma 7.3. Let J_{d,w}(t) be as there and let J^{pol}\_{d,w} be the same function for v_M in place of v. By (5.4) it is a quotient of trigonometric polynomials of degree ≤ CM⁴ with positive denominator. So 𝒪 = {t : J^{pol}\_{d,w}(t) > (3/2)e^{−2γ_MM}} is a union of at most CM⁴ open arcs. 𝒪 is contained in {J_{d,w} > e^{−2γ_MM}}, so |𝒪| ≤ e^{−M^σ} by (L)\_M; and if n is not fairly M-good, then t+n₁ω ∈ 𝒪. As in Lemma 7.3 each arc is visited at most once. The number in question is ≤ (6M+1)(4M+3)²·CM⁴ ≤ M⁸. ∎

**Lemma 20.4 (free sites).** There is an absolute constant ε_a ∈ (0,1/4] with the following property. Let M ≥ C, |E| ≤ E_max, x ∈ ℤ², M^{1/ε_a} ≤ L ≤ exp(M^{σ₀}/4), 𝔬 ≥ 2e^{−M^{1/5}}.
(i) If 𝔬 ≤ 1 and |E| ≥ 𝔬, then for every θ ∈ ℝ² at most ½L^{4/5} sites n ∈ Q_L(x) are not fairly M-good for (H_{ω,θ,0},E).
(ii) Let 𝔬 ≤ e^{−M^{σ₀}}, |x₁−x₂| ≤ exp(M^{σ₀}/4), and let t ∈ ℝ be such that

  |E| ≥ 𝔬, or v is not odd, or ‖2t+φ+jω‖\_𝕋 ≥ 𝔬 for all integers j with |j−x₁−x₂| ≤ 2L+M.  (20.4)

Then for every W ∈ 𝒲 at most ½L^{4/5} free sites n ∈ Q_L(x) (free at scale M) are not fairly M-good for (H_t^W,E).

Proof. As for Lemma 7.4. For θ ∈ [0,1]² and n ∈ ℤ write v(θ_i+nω) = v(θ_i+{nω}) and replace it by 𝗉_M(θ_i+{nω}). Let J(θ) = 𝒥_{M,γ_M}(0;H_{ω,θ,0},E), and let J^{pol} be the corresponding function for this polynomial potential. By (5.4) an inequality J^{pol} ≥ a is a polynomial inequality of degree ≤ CM⁴, and |J−J^{pol}| ≤ e^{−M^{3/2}} on [0,1]².

(ii) Let 𝒜 be the closed set of all θ ∈ [0,1]² with

  J^{pol}(θ) ≥ (3/2)e^{−2γ_MM}, and, in case |E| < 𝔬: ‖θ₂−Tθ₁−jω‖\_𝕋 ≥ 𝔬 for all T ∈ G with χ(T) = −1 and all |j| ≤ M.

It is semialgebraic of degree ≤ CM⁴. By Proposition 18.2 with 𝔬/2 in place of 𝔬 and (5.1), every segment in 𝒜 has length ≤ √2e^{−M^{σ₀}} < c₀(2L)^{−τ}, as in Lemma 7.4. Let n ∈ Q_L(x) be free and not fairly M-good, θ(n) = (t+n₁ω,φ+t+n₂ω). If |E| < 𝔬, then by (20.2) the numbers ‖θ₂(n)−Tθ₁(n)−jω‖\_𝕋, |j| ≤ M, are ‖φ−½−(n₁−n₂+j)ω‖\_𝕋 ≥ c₀(1+2L+|x₁−x₂|+M)^{−τ} ≥ e^{−M^{σ₀}} ≥ 𝔬 (type II), and ‖2t+φ+(n₁+n₂−j)ω‖\_𝕋 ≥ 𝔬 (v odd) by (20.4). So θ(n) ∈ 𝒜+ℤ², and (Q5) gives the bound CM^{C′}L^{0.78} for the number of these n as in Lemma 7.4. (i) is proved in the same way. ∎

**Lemma 20.5.** Let ρ₁ ∈ (0,1] be fixed. Lemma 6.2 remains true, with a constant C₇ that depends on C_V and ρ₁, if "D(s₀,1)" is replaced by "D(s₀,ρ₁)" in its hypothesis.

Proof. The disc is used only for the Cauchy estimate that defines C_A and for r = η²/(4C_A) ≤ ρ₁/2, where now C_A = C(C_V,ρ₁). ∎

For the family s ↦ (H_s^W,E) the hypothesis holds with ρ₁ = ρ₀.

## 21. The crossing lemma for odd v

In this section v is odd, and the setting is that of 20.1; so (20.1) holds. The scales m₀, M₀, M̃, K, k, ρ, η₀ are those of 9.0, with the number ε that is fixed in 22.1; we use (9.1) with m₀⁸ in place of m₀⁶. Put 𝓁_k = 𝓁(2k), where 𝓁 is the function of Proposition 19.3 for M₃. Since log 𝓁_k = C₁₉(log(3+200N))^{1000}, powers of 𝓁_k and of k are ≤ exp(m₀^{1/2}) for N ≥ C, and so they are negligible against e^{±m₀^b}, η₀, ρ, e^{±K}.

**Proposition 21.1.** Let N ≥ C, and let (L)\_{m₀} and (L)\_{M̃} hold. Let W ∈ 𝒲, |E| ≤ ρ², p ∈ ℤ, and let t_\* ∈ ℝ satisfy 2t_\*+φ+pω ≡ 0 mod 1. Then for all real s with |s| ≤ ρ/20 outside a set of measure ≤ e^{−N^{2σ}} we have

  ‖(H^W_{t_\*+s/2}−E)𝐯‖ ≥ exp(−N^{0.03})‖𝐯‖

for all 𝐯 ∈ ℓ²(ℤ²) that are supported in {n : |n₁−p/2| ≤ 10N, |n₂−p/2| ≤ 10N}.

**21.1 The phases of exact resonance.** Let p′ = ⌊p/2⌋, x_\* = t_\*+p′ω. Then 2x_\* ≡ −φ+(2p′−p)ω, that is 2x_\* ≡ −φ if p is even and 2x_\* ≡ −φ−ω if p is odd. So x_\* is congruent mod 1 to one of the four phases in (20.1), and x_\* ∈ Typ_ω(M₃). Let ψ_i^\*, ℰ_i, a_i^\*, g_i be the eigenfunctions, eigenvalues, centres and slopes of Proposition 19.3 for h(x_\*) = 𝖲_{p′}h(t_\*)𝖲_{p′}^{−1}. Then ψ_i(n) := ψ_i^\*(n−p′) are the eigenfunctions of h(t_\*); with a_i := a_i^\*+p′, 𝓁_i := 𝓁(|a_i−p′|) we have

  |ψ_i(n)| ≤ 𝓁_ie^{−|n−a_i|}, |ℰ_i−ℰ_j| ≥ (𝓁_i𝓁_j)^{−1} (i ≠ j), g_i = ⟨ψ_i,h′(t_\*)ψ_i⟩, |g_i| ≥ 𝓁_i^{−1}.  (21.1)

*Reflection.* Let (𝖱ψ)(n) = (−1)^nψ(p−n). Since v is odd and −φ ≡ 2t_\*+pω, v(φ+t_\*+s/2+nω) = −v(−φ−t_\*−s/2−nω) = −v(t_\*−s/2+(p−n)ω). So

  h(φ+t_\*+s/2)𝖱 = −𝖱h(t_\*−s/2) for all s ∈ ℂ, |Im s| < 2ρ₀.  (21.2)

For s = 0: the functions 𝖱ψ_i form an orthonormal basis of eigenfunctions of h(φ+t_\*), with the eigenvalues −ℰ_i and the centres p−a_i.

*Two particles.* Ψ_{ij} := ψ_i⊗𝖱ψ_j, i, j ∈ ℕ, is an orthonormal basis of ℓ²(ℤ²) of eigenfunctions of H₀ := H_{t_\*}^0, with the eigenvalues e_{ij} = ℰ_i−ℰ_j. The *flat modes* are Φ_i := Ψ_{ii}, with e_{ii} = 0. For i ≠ j, |e_{ij}| ≥ (𝓁_i𝓁_j)^{−1}.  (21.3)

*The mode space.* Let 𝓘 = {i : |a_i−p/2| ≤ k}; by the last statement of Proposition 19.3 𝓘 has at most 5k elements, and at most 5K₀ numbers i satisfy |a_i−p/2| ≤ K₀, if K ≤ K₀ ≤ k and N ≥ C. For i ∈ 𝓘 we have 𝓁_i ≤ 𝓁_k. Let 𝖥 = span{Ψ_{ij} : i, j ∈ 𝓘}, and P the orthogonal projection onto 𝖥. For f ∈ ℓ²(ℤ²)

  |((1−P)f)(y)| ≤ e^{−k/5}‖f‖ if |y₁−p/2| ≤ k/2, |y₂−p/2| ≤ k/2.  (21.4)

[As for (9.5), the left side is ≤ ‖f‖(Σ_{i∉𝓘}|ψ_i(y₁)|²+Σ_{j∉𝓘}|ψ_j(p−y₂)|²)^{1/2}. Let |n−p/2| ≤ k/2. If |a−p/2| > k, then |n−a| ≥ ½|a−p/2|, and by Proposition 19.3 at most 2+log 𝓁(|a−p′|) numbers i have a_i = a. So Σ_{i∉𝓘}|ψ_i(n)|² ≤ Σ_{|a−p/2|>k}(2+log 𝓁(|a−p′|))𝓁(|a−p′|)²e^{−|a−p/2|} ≤ ½e^{−k/2}, because log 𝓁(r) grows more slowly than every power of r.] If 𝐯 is supported in {|y_i−p/2| ≤ k/2}, then ‖(1−P)𝐯‖ ≤ e^{−k/12}‖𝐯‖, as in 9.1.

**21.2 The rest of the proof** is that of 9.1–9.7. We list all the changes.

*W_k, H(s), T(s):* as in 9.1, for |s| < ρ₀. 𝖵(s) = 𝖵¹(s)⊗1+1⊗𝖵²(s), 𝖵¹(s) = h(t_\*+s/2)−h(t_\*), 𝖵²(s) = h(φ+t_\*+s/2)−h(φ+t_\*), ‖𝖵(s)‖ ≤ C|s|. T(s) is holomorphic for |s| < ρ₀, complex symmetric, and real for real s.

*9.2:* with e^{k/20} and e^{−k/12} in place of e^{γ₂k/20} and e^{−γ₂k/12}.

*9.3:* K₀ = ⌈60K⌉, 𝖥_f = span{Φ_i : K₀ < |a_i−p/2| ≤ k}. On supp W_k we have |n₁−a_i|+|n₂−(p−a_i)| ≥ 2|a_i−p/2|−R, so ‖W_kΦ_i‖ ≤ Ck𝓁_k²e^{−2|a_i−p/2|} ≤ e^{−110K} for these i, and (9.6) ‖W_kP_f‖ ≤ q = e^{−100K} follows, because there are ≤ 5k of them. In place of (9.7) we have

  𝗋 ≤ m₀⁸+5K₀,  (21.5)

with the same proof: use Lemma 20.3 instead of Lemma 7.3, (21.4) instead of (9.5), and ‖H₀u‖ ≥ 𝓁_k^{−2}‖u‖ for u ∈ span{Ψ_{ij} : i, j ∈ 𝓘, i ≠ j}, by (21.3), instead of (9.4).

*9.4:* D(s) = P_f𝖵(s)P_f is diagonal in the basis Φ_i, and by (21.2)

  ⟨Φ_i,𝖵(s)Φ_i⟩ = ⟨ψ_i,(h(t_\*+s/2)−h(t_\*−s/2))ψ_i⟩ = sg_i+d_i(s), |d_i(s)| ≤ C|s|³,

because v(x+s/2)−v(x−s/2)−sv′(x) = O(|s|³) for real x and |s| < ρ₀. We do not change the variable: u = s. In (9.9) we have 𝖲̂(s) = sG−E+ℛ(s) with G = diag(g_i), where now ℛ(s) contains also diag(d_i(s)); the bound ‖ℛ(s)‖ ≤ (C₁₃/η₀)(q+|s|²) for |s| ≤ 3ρ/2 remains true, ℛ is holomorphic and ℛ(s̄) = ℛ(s)\*. Let g_min = min{|g_i| : i ∈ 𝓘} ≥ 𝓁_k^{−1}. Then (a), (b) are proved word for word as before, with s in place of u.

*9.5:* The first diagonal block is s₁diag(g_i)−E+O(ρ³), and |s₁g_i−E| ≥ ρg_min/25−ρ² ≥ ρg_min/40. The second one is diag(e_{ij})\_{i≠j}−E+O(ρ), with inverse bounded by 2𝓁_k². The off-diagonal blocks are O(ρ). So the inverse of P(H₀+𝖵(s₁)−E)P has norm ≤ 𝓁_k^C/ρ, and we get the same contradiction. As u = s, the reference point is u₁ = s₁ ∈ [ρ/25,ρ/20] ⊂ [ρ/32,ρ/16].

*9.6 and 9.7* do not use the origin of the matrices T, T̂, 𝖲̂, but only (9.6), the bounds for ‖ℛ‖, g_min, η₀, 𝗋, the number of flat modes (now ≤ 5k), an upper bound for |g_i|, and 9.5. In place of |g_a| ≤ 2π we have |g_i| ≤ C_v := max(1,sup|v′|), so in 9.7 the number |E|/(8π) is replaced by |E|/(4C_v). At the end K²Ξ ≤ CK²(m₀⁸+K)(M̃+K) ≤ CN^{6σ+0.02} ≤ N^{0.025}. ∎

## 22. All scales; proof of Theorem 3

**22.1 Large deviations at all scales.** Let ε_a be the constant of Lemma 20.4, and define ε, M₁, l₀, m₀, M₀, M̃, ρ by (10.1) and the text around it, now with σ = 10^{−5}, σ₀ = 0.004. (The letter M₁ has this meaning, and not that of Section 15, in Section 22.) For N ≥ C we have (9.1) and (10.2), also with m₀⁸, M₀⁸ in place of m₀⁶, M₀⁶. [M₀ ≤ 2N^{6ε}, 48ε ≤ 48c₃/80 < 4c₃/5, and M₁^{σ₀} ≥ N^{0.00012} ≥ N^{3σ}; the other conditions are clear from ε ≤ σ²/100 and ε ≤ c₃ε_a/20.]

**Proposition 22.1.** Let M₃ be given as in 20.1 (M₂, λ₂ are the numbers from Proposition 17.1). There is a number M₄ ≥ M₃, depending only on v, R, m, c₀ and M₃, such that for λ₀ := max{λ₂,exp(2M₄^{1/ε})} the following holds: for all λ ≥ λ₀, all f with f(k) = 0 for |k| > R, |f| ≤ mλ, and all ω ∈ DC(c₀), φ ∈ ℝ that satisfy the conditions of 20.1, the statements (F)\_M and (L)\_M hold for all integers M ≥ M₄.

**Proof.** This is the proof of Proposition 10.1 with the following changes. (F)\_M is Proposition 18.2. (L)\_M for M₄ ≤ M ≤ M₄^{2/ε} is Lemma 20.2. Let N > M₄^{2/ε} and suppose that (L)\_M holds for M₄ ≤ M < N; then m₀ ≥ M₄ ≥ M₃. Fix W, E and a strip site x₀ at scale N, j₀ = x₀,₁+x₀,₂, 𝔬 = ρ². If |E| ≥ 𝔬 or v is not odd, let 𝒯 = ℝ/ℤ. If |E| < 𝔬 and v is odd, let

  𝒯 = {t ∈ ℝ/ℤ : ‖2t+φ+jω‖\_𝕋 ≥ 𝔬 for all integers j with |j−j₀| ≤ 5N}.

*Step 1 (t ∈ 𝒯)* is as before, with Lemmas 20.1, 20.3, 20.4, 20.5 in place of Lemmas 7.1, 7.3, 7.4, 6.2; the arcs that are removed from the circle are now centred at the solutions of 2t ≡ −φ−jω, and their number and distances are the same. If v is not odd, the proof is complete here.

*Step 2 (t ∉ 𝒯).* Let v be odd, |E| < ρ², t ∉ 𝒯. Then t ≡ t_\*+s/2 with 2t_\*+φ+pω ≡ 0 mod 1, |p−j₀| ≤ 5N, |s| < ρ², and again there are ≤ 22N pairs (p,t_\*). (D2) follows from Proposition 21.1. In the proof of (D1) the items 1, 3, 4 do not change (Lemma 20.3 gives m₀⁸, Lemma 20.1 replaces Lemma 7.1). Item 2 is now the following. Let n ∈ Q_N(x₀), |n₁−n₂| > 3m₀, |n₁+n₂−p| > m₀, and let x_\* = t_\*+p′ω, p′ = ⌊p/2⌋, as in 21.1. We show that n is m₀-good for (H_t^W,E). By (5.3) we have to consider the phases θ₁ = t+n₁ω, θ₂ = φ+t+n₂ω, which differ by ≤ ρ² from x = x_\*+(n₁−p′)ω and y = φ+t_\*+n₂ω ≡ −(t_\*+(p−n₂)ω) = −(x_\*+(p−n₂−p′)ω). Let (e,u) be an m₀-mode of x and (e′,u′) an m₀-mode of y. By (16.1) e is the energy of an m₀-mode of x_\* at the site n₁−p′, and −e′ is the energy of an m₀-mode of x_\* at the site p−n₂−p′ (use T: z ↦ −z, χ(T) = −1). The distance of the two sites is |n₁+n₂−p| > m₀, and both are ≤ 10N ≤ exp(m₀^{σ₃}) in modulus. As x_\* ∈ Typ_ω(M₃) and m₀ ≥ M₃, (t2) gives |e+e′| ≥ exp(−2m₀^ζ), hence |e+e′−E| ≥ exp(−2m₀^ζ)−ρ² ≥ exp(−2m₀^β). As 2ρ² ≤ e^{−5γ₃m₀}, Lemma 18.1 with M = m₀ gives 𝒥_{m₀,γ₃}(n;H_t^0,E) ≤ ¼e^{−2γ₃m₀}; n is free at scale m₀, so it is m₀-good for (H_t^W,E). ∎

**22.2 Elimination of the energies |E| ≥ δ′.** Let λ ≥ λ₀, φ and f be fixed, and let Ω be the set of all ω ∈ [0,1]∩DC(c₀) that satisfy the conditions of 20.1 for this φ. We use the notation of 11.1. For ω ∈ Ω all the lemmas of Section 20 and (F)\_M, (L)\_M, M ≥ M₄, hold with constants that do not depend on ω. One change is needed in the definition of 𝐁_N(θ), because v is not a trigonometric polynomial. Let 𝖽 = ⌈(log N)^{3C₄}⌉ and let v^{[N]} be a trigonometric polynomial of degree ≤ 𝖽, real on ℝ, with |v^{[N]}| ≤ C on |Im z| ≤ ρ₀ and |v−v^{[N]}| ≤ Ce^{−c𝖽} on ℝ (the partial sum Σ_{|k|≤𝖽} of the Fourier series). Let H̃^{(N′)}\_ω be the restriction of H_ω to ℓ²(Q_{N′}(0)) with v replaced by v^{[N]}. In the definition of 𝐁_N(θ) let E run over the eigenvalues of H̃^{(N′)}\_ω (|E| ≥ 3δ′/4), N′ ∈ [N/2,N]; the condition "x is not M-good for (H_ω,E)" stays as it is. For real ω these eigenvalues satisfy |E| ≤ E_max.

**Proposition 22.2.** |𝐁_N(θ)∩Ω| ≤ N^{−2} for N large.

**Proof.** This is the proof of Proposition 11.1 with the following changes. *Step 1:* the coefficients of det(E−H̃^{(N′)}\_ω) are Laurent polynomials in z = e^{2πiω}; the eigenvalues are ≤ C_N|z|^{±𝖽N′} in modulus for |z|^{±1} ≥ 1. So the discriminant has at most 2𝖽N(2N+1)⁴ ≤ N⁶ zeros in ℂ∖{0}, and |𝒵_N| ≤ CN⁷/𝖶 ≤ N^{−92}. For |ω−ω₀| ≤ 8/𝖶, ω₀ ∈ [0,1], the arguments θ_i+n_iω of v^{[N]} have imaginary parts ≤ 8N/𝖶 ≤ ρ₀, so the eigenvalues are bounded by C. *Step 2:* Lemmas 20.1, 20.3, 20.4(i), Proposition 18.2 and Lemma 20.5 replace Lemmas 7.1, 7.3, 7.4(i), Proposition 5.2 and Lemma 6.2. In Lemma 20.5 we take ρ₁ = ρ₀/10: for s ∈ D(s₀,ρ₁), s₀ ∈ [−1,1], n ∈ Q_{2M}(x) we have |Im(n_is/𝖶)| ≤ 5ρ₁ < ρ₀, so the potential of H(s) and 𝖤(s) are holomorphic and bounded by C there. The potentials of H(s) and H^{fr}(s) differ on Q_{M+M̃}(x) by at most CM/𝖶 for real s. In Case B, (F)\_{M̃} is used on lines with ¼ ≤ max|e_i| ≤ 4, in Case A on lines with e₁ = e₂, 1/5 ≤ |e₁| ≤ 5; both are allowed in Proposition 18.2. *Step 3* does not change. ∎

**22.3 Decay for E ≠ 0; the energy 0.** *The statement 11.2 holds with the same proof.* The numbers M_♯⁶ there become M_♯⁸ (M_♯ there is ⌈N^{6ε}⌉). H^{(N′)}\_ω has an eigenvalue E′ with |E′−E| ≤ e^{−γ₃M_♯}; since Ce^{−c𝖽} ≤ e^{−M²}, H̃^{(N′)}\_ω has an eigenvalue Ẽ′ with |Ẽ′−E| ≤ e^{−γ₃M_♯}+e^{−M²} ≤ ¼e^{−γ_MM−M^b}, and we use Ẽ′ instead of E′. [𝖽 ≥ (log N)^{3C₄} and M ≤ C(log N)^{C₄}.] *The statement 11.3 holds with the same proof*, with Lemma 20.1 in place of Lemma 7.1.

**22.4 Proof of Theorem 3.** *The constants.* Let ε₀ ∈ (0,1). The set of ω ∈ [0,1] with ω ∉ DC(c₀) has measure ≤ Cc₀, and for every ω the set of φ ∈ [0,1] for which (13.3) is false has measure ≤ Cc₀ (sum over j). Choose c₀ = c₀(ε₀) ∈ (0,1/10] such that both numbers are ≤ ε₀/4. This fixes M₂, λ₂ (Proposition 17.1). If v is odd, choose M₃ ≥ M₂ such that 4Σ_{M≥M₃}e^{−M^{σ₃}} ≤ ε₀/4 and Lemma 19.2 and Proposition 19.3 apply; otherwise let M₃ = M₂. Let λ₀ be the number of Proposition 22.1. So λ₀ depends only on v, R, m, ε₀. For λ ≥ λ₀ let 𝒢 = 𝒢_λ be the set of all (ω,φ) ∈ [0,1]² with ω ∈ DC(c₀) that satisfy the conditions of 20.1. It does not depend on f. DC(c₀) and the set defined by (13.3) are closed, and by Lemma 19.2(ii) the last condition defines a Borel set; so 𝒢 is a Borel set. For fixed ω ∈ DC(c₀) and odd v, the maps φ ↦ −φ/2, −φ/2+½, −(φ+ω)/2, −(φ+ω)/2+½ send [0,1] to intervals of length ½; so by Lemma 19.2(i) the set of φ ∈ [0,1] for which the last condition is false has measure ≤ 4·Σ_{M≥M₃}e^{−M^{σ₃}} ≤ ε₀/4. [For the two maps with the slope −½ and images that together form a period, the measure is 2|[0,1]∖Typ_ω(M₃)|.] Hence |[0,1]²∖𝒢| ≤ ε₀. If v is not odd, 𝒢 is the explicit set in the theorem.

*(a)* Fix φ, θ₁ and f. The set Ω of 22.2 is {ω : (ω,φ) ∈ 𝒢}. By Proposition 22.2 and the Borel–Cantelli lemma almost every ω ∈ Ω belongs, for each δ′ = 1/i, only to finitely many of the sets 𝐁_N(θ). For such ω 22.3 gives the decay |ψ(x)| ≤ C_ψe^{−|x|/400} for all polynomially bounded solutions with E ≠ 0, and by 11.4 the spectrum is pure point, as in 11.5.

*(b)* is the second statement in 22.3.

*(c)* The sets {(ω,φ,θ₁) : (ω,φ) ∈ 𝒢, ω ∈ 𝐁_N(θ) for infinitely many N}, for δ′ = 1/i, and the set of all (ω,φ,t), (ω,φ) ∈ 𝒢, for which t belongs to infinitely many of the sets T_M of 11.3, are Borel sets by the argument in 11.5 (all functions there are continuous in (ω,φ,θ₁,E)). Their sections for fixed (φ,θ₁), respectively fixed (ω,φ), are null sets by (a) and (b). Now use Fubini's theorem as in 11.5. ∎

**22.5 Delicate steps in Sections 13–22 (for Section 23 see 23.9(4)).**
1. *Order of the constants:* c₀(ε₀); M₂, λ₂ (one-particle induction and pairs, Sections 15–17), M₃ (typical phases), M₄ (two-particle induction), λ₀. No constant depends on λ. M₂ and M₃ do not depend on λ, because the exceptional sets are estimated for each λ separately with the same bounds.
2. *Division by z^d in 17.4.* The function 𝖱 is holomorphic at z = 0 because the diagonal factors vanish there for a dense set of t; no labelling of the eigenvalues is needed for this. The ordering of the eigenvalues is used only at the end of 17.6, for real parameters.
3. *The offset 𝔬_{ς,M} contains all shifts |j| ≤ 3M/4.* This is needed in Case 1 of 17.6, where M̃-modes with centres in [−0.3M,0.3M] are compared, and it makes sure that in Case 2 both modes live in one window [−M,M].
4. *The exponents:* ζ < β < ζ′ < 0.675, 2σ₀+12η+β/2 < ζ, η < σ₀/2, 2σ₃ < σ₀.
5. *Lemma 18.1:* only eigenfunctions of h_Λ(x) with |u_i(0)| ≥ e^{−M/4} have to correspond to M-modes. The other ones may be localized anywhere in Λ, or have several peaks; the contour integral avoids any decay statement for them.
6. *Odd v:* the phases of exact resonance are determined by φ and the parity of p; so only four phases have to be typical, for all scales ≥ M₃.
7. *Dependencies.* Lemma 6.1 → Lemma 14.1 → Corollary 14.2. Lemma 14.1(i) → Section 15, (A)\_M for M ≥ M₁ (induction over scales) → Lemmas 16.1, 16.2. These and, for the initial scales, Lemma 14.1(ii), (iii) and Corollary 14.2 → Section 17, (Δ)\_M, (S)\_M, (P)\_M for M ≥ M₂ (induction from M̃ = ⌈√M⌉ to M) → Proposition 18.2, that is (F)\_M (with Lemma 18.1, which needs only Section 15), Lemma 19.2, Proposition 19.3. So everything about one particle and about the free operator is proved before the interaction appears. (F)\_M, (13.3), (Q5) → Lemmas 20.1, 20.4; (L)\_M → Lemma 20.3; Proposition 19.3, (L)\_{m₀}, (L)\_{M̃} → Proposition 21.1 at the scale N; then (L)\_N as in 12.5.

**22.6 What is known, what is new in Part II.** If v is not symmetric, Theorems 3 and 4 contain nothing new for the problem of BK: their Theorem 2.2 gives localization at all energies, for every phase and more general U. If v is symmetric, the energies near 0 and near the values of f are new; BK, Theorem 2.3, excludes them, and assumes in addition that v has a bounded analytic extension to |Im z| ≤ 20, which is not needed here. Section 3 of BK is a forerunner of Lemma 14.1(ii): that v(x)+v(y) is constant on a line segment only if this constant is 0 and the segment lies on one of the lines y = Tx, T ∈ G_{+1}, is BK, Lemma 3.1, with the same proof. For symmetric v, two-sided bounds for the maximal derivative of v(x)+v(y) along a line, in terms of the slope and the offset of the line, are BK, Lemma 3.4 and Corollary 3.5. A sublevel estimate for 0 < |E| ≤ 3 is BK, Theorem 3.9 (v analytic in |Im z| ≤ 20); there the exponent tends to 0 as E → 0. In Lemma 14.1(ii) E is a part of the distance 𝔬_ς, and the constants do not depend on E. For analytic one-particle potentials, quantitative separation of the eigenvalues on finite intervals and the parametrization of the eigenvalues by the phase are due to M. Goldstein and W. Schlag (arXiv:math-ph/0501005v2, arXiv:math/0511392v3), and for several frequencies to Goldstein, Schlag and Voda (arXiv:1610.00380v1). I have read only the abstracts of these papers, and I use none of their results; (Δ)\_M and Lemma 17.2 are in the same spirit. For differences of the energies at two phases θ, θ+x (in the notation of (P)\_M: ς = −1, T = id, E = 0) a lower bound proportional to the distance of the phases, and its proof by dividing the resultant of two clusters of eigenvalues by the product of the distances, are due to L. H. Eliasson (*Discrete one-dimensional quasi-periodic Schrödinger operators with pure point spectrum*, Acta Math. 179 (1997), 153–196, doi 10.1007/BF02392742; conditions (C2), (C6) in Section 4, p. 165–166, and the verification of (C6), p. 182–183). He proved pure point spectrum for one particle at large disorder, for a.e. phase, for every nonconstant real analytic v and every Diophantine frequency. The same tool is used in the multiscale analysis of H. Cao, Y. Shi and Z. Zhang (arXiv:2603.07180v2, 13 April 2026; Hypothesis 4, p. 29, and Proposition 2.39, p. 39–42), who prove Anderson localization on ℤ^d at large disorder, for a.e. phase, for every nonconstant real analytic v and every Diophantine frequency vector (Theorem 1.3, Corollary 1.5). I have not found in the literature the corresponding statement for sums of energies and for reflections, with an energy and a detuning that vary along the line, which is what is needed here. (The two texts on weak interactions and potentials of acceleration one at fixed coupling that are mentioned in 12.4 have a different one-particle part.) My search was limited to arXiv, OpenCitations and Semantic Scholar (see 12.4).

## 23. Every phase difference

**23.1 The theorem.** In Theorem 3 the condition on φ = θ₂−θ₁ is not explicit if v is odd. Now we show that no condition on φ is needed, except for ‖φ−½‖\_𝕋 ≥ ε₁ if v(x+½) = −v(x).

**Theorem 4.** Let v be as in 13.1 (any real analytic function with smallest period 1, normalized by (13.1)), R ∈ {0,1,2,…}, m > 0, ε₁, ε₀ ∈ (0,½). There is λ₀ = λ₀(v,R,m,ε₁,ε₀) such that the following holds for every λ ≥ λ₀ and every φ ∈ ℝ, where we suppose in addition that

  ‖φ−½‖\_𝕋 ≥ ε₁, if v(x+½) = −v(x) for all x.  (23.1)

There is a Borel set Ω_φ ⊂ [0,1] with |[0,1]∖Ω_φ| ≤ ε₀ (it depends on v, λ, R, m, ε₁, ε₀ and φ, but not on f) such that for all f: ℤ → ℝ with f(k) = 0 for |k| > R and |f| ≤ mλ:

(a) For every θ₁ ∈ ℝ and a.e. ω ∈ Ω_φ the spectrum of H_{ω,θ}, θ = (θ₁,θ₁+φ), is pure point, and every polynomially bounded ψ ≢ 0 with H_{ω,θ}ψ = Eψ, E ≠ 0, satisfies |ψ(n)| ≤ C_ψe^{−|n|/400}.

(b) For every ω ∈ Ω_φ and a.e. θ₁ ∈ ℝ: H_{ω,θ}ψ = 0, θ = (θ₁,θ₁+φ), has no polynomially bounded solution ψ ≢ 0.

(c) So for a.e. (ω,θ₁) ∈ Ω_φ×ℝ there is Anderson localization at all energies.

*Reduction to odd v.* If v is not odd, Theorem 4 is contained in Theorem 3 and its proof: for c₀ ∈ (0,min{ε₁,1/10}] let Ω_φ be the set of all ω ∈ DC(c₀)∩[0,1] that satisfy (13.3) if v is of type II. For j ≠ 0 the set of all ω ∈ [0,1] with ‖φ−½−jω‖\_𝕋 < c₀(1+|j|)^{−τ} has measure ≤ 2c₀(1+|j|)^{−τ}, and for j = 0 the condition follows from (23.1). So |[0,1]∖Ω_φ| ≤ Cc₀ ≤ ε₀ for a suitable c₀ = c₀(ε₁,ε₀), and (a), (b), (c) follow as in 22.4, because for given φ the arguments in 22.1–22.4 use only that ω satisfies the conditions of 20.1. *From now on v is odd.*

*The phases of exact resonance.* By 21.1 these are, for given φ and ω, the phases x(ω) = x₀+κ₀ω with

  x₀ ∈ {−φ/2, −φ/2+½}, κ₀ ∈ {0, −½}.  (23.2)

They satisfy 2x₀ ≡ −φ mod 1, so (23.1) gives

  ‖2x₀−½‖\_𝕋 ≥ ε₁ if v is of type II.  (23.3)

In Section 19 the frequency was fixed and the phase was the random variable. Now φ, and so x₀, is fixed, and ω is the random variable. The phase at the site a is X_a(ω) := x₀+(a+κ₀)ω. For large |a| it runs through a period while ω changes by 1/|a|, and we can use Section 17 after a small change (Subsections 23.3 and 23.4). For small |a| we repeat the induction with ω as the parameter (Subsection 23.5). Here the slopes of the modes cannot be controlled: for a = κ₀ = 0 the phase does not depend on ω at all, and v′(x₀) may be 0. But these slopes are not needed (Subsection 23.7).

**23.2 Frequencies near ω₀.** Let c₀ ∈ (0,1/10], and fix ω₀ ∈ DC(c₀)∩[0,1]; no constant depends on ω₀. For M ≥ C let 𝖨_M = [ω₀−M^{−3},ω₀+M^{−3}]. So 𝖨_M ⊂ 𝖨_{M′} if M′ ≤ M, and

  ‖kω‖\_𝕋 ≥ c₀|k|^{−τ}−40M^{−2} ≥ ½c₀|k|^{−τ} for ω ∈ 𝖨_M, 1 ≤ |k| ≤ 40M.  (23.4)

We write h_ω(x) for h(x), and speak of M-modes of x *for ω*.

*Sections 15 and 16 for ω ∈ 𝖨_M.* In Section 15 the condition ω ∈ DC(c₀) is used only in the proof of Lemma 15.3, for the differences of the sites in question, and in the proof of Proposition 15.4 this lemma is applied only to the sites of [−N,N]. So by (23.4), if M₁, λ₁ and the other constants are now those that belong to c₀/2 instead of c₀, and λ ≥ λ₁: for ω ∈ 𝖨_M the statement (A)\_{M′} holds for M₁ ≤ M′ ≤ 20M, and Lemma 15.3 holds for the scale M′ and the sites with |n−n₀| ≤ min{20M,exp(M′^{σ₁}/4)}. Therefore Lemma 16.1 holds for ω ∈ 𝖨_M. We need it in the following form, in which ω varies too. *Let ω₁ ∈ 𝖨_M, x₁ ∈ ℝ, and let L, e₀ be as in Lemma 16.1. There are Λ and r₁ as there, such that (i) and (iii) hold for h_{ω,Λ}(x) for all real (ω,x) ∈ 𝖣, and (ii) for all (ω,x) ∈ 𝖣, where*

  𝖣 = 𝖣(ω₁,x₁) = {(ω,x) ∈ ℂ² : |x−x₁|+6M|ω−ω₁| < e^{−9m}},  (23.5)

*and the coefficients of ∏\_i(e−e_i(ω,x)) are holomorphic in 𝖣.* The proof is the same, since |(x+nω)−(x₁+nω₁)| ≤ |x−x₁|+6M|ω−ω₁| for n ∈ Λ. Lemma 16.2 with its remark and Lemma 17.2 are statements about one operator h_ω(x); they hold for all real (ω,x) ∈ 𝖣.

**23.3 Modes for a moving frequency.** Let ω(t) = ω₁+κt, x(t) = ξ₁+μ₁t, y(t) = ξ₂+μ₂t be affine functions of t with ω(t) ∈ 𝖨_M for all t ∈ [0,1]; so |κ| ≤ 2M^{−3}. In the following statements modes of x(t), y(t) are modes for ω(t), and 𝔬_{ς,M} is defined with ω(t).

**(Δ\*)\_M** If ⅛−M^{−1/2} ≤ |μ₁| ≤ 8+M^{−1/2}, then for all t ∈ [0,1] outside a set of measure ≤ e^{−M^{σ₀}} there are no e ∈ ℝ and no two-dimensional space 𝒱 ⊂ ℓ²([−M,M]) with ‖(h_{ω(t)}(x(t))−e)u‖ ≤ e^{−M^ζ}‖u‖ for all u ∈ 𝒱.

**(S\*)\_M** If ⅛−M^{−1/2} ≤ |μ₁| ≤ 8+M^{−1/2}, d̂(t) = d̂₀+ν̂t, Ê ∈ ℝ, max(|d̂₀|,|ν̂|,|Ê|) = 1, then for all t ∈ [0,1] outside a set of measure ≤ e^{−M^{σ₀}}: |d̂(t)⟨u,h′\_{ω(t)}(x(t))u⟩+Ê| ≥ e^{−M^ζ} for all M-modes (e,u) of x(t).

**(P\*)\_M** If ⅛−M^{−1/2} ≤ max(|μ₁|,|μ₂|) ≤ 8+M^{−1/2}, ς = ±1, |E| ≤ E_max, then for all t ∈ [0,1] outside a set of measure ≤ e^{−M^{σ₀}} the following holds for 𝔬 = 𝔬_{ς,M}(x(t),y(t),E): if 𝔬 ≥ e^{−M^β}, then |e+ςe′−E| ≥ 𝔬e^{−M^ζ} for all M-modes (e,u) of x(t) and (e′,u′) of y(t).

**Proposition 23.1.** There are numbers M₅, λ₅, depending only on v, R, m, c₀, such that (Δ\*)\_M, (S\*)\_M, (P\*)\_M hold for all λ ≥ λ₅, all ω₀ ∈ DC(c₀)∩[0,1] and all integers M ≥ M₅.

**Proof.** This is the proof of Proposition 17.1 with the frequency ω(t) at the point t. We go through it. Again M₅ is large and λ₅ = max{λ₁,exp((4M₅²)^{0.9})}.

*17.2 (M₅ ≤ M ≤ 4M₅²).* For |n| ≤ M the function x(t)+nω(t) is affine with the slope μ₁+nκ, |nκ| ≤ 2M^{−2}, and the same is true for y. So the moduli of the slopes in question, or their maximum for a pair, lie in [1/9,9]. Lemma 14.1(ii) holds, with the same proof, for 1/9 ≤ max(|μ₁|,|μ₂|) ≤ 9. Corollary 14.2 is replaced by: *for 0 < δ ≤ (c₀/2)²(2M)^{−2τ} and all t ∈ [0,1] outside a set of measure ≤ CM²δ^c we have |v(x(t)+nω(t))−v(x(t)+n′ω(t))| ≥ δ for all n ≠ n′, |n|, |n′| ≤ M.* The proof is the same, with (23.4); the reflection x ↦ −x+c in G_{−1}, if there is one, leads to the function 2x(t)+(n+n′)ω(t)−c, whose slope has modulus ≥ 2/9. The rest of 17.2 does not change.

*17.3.* For t ∈ D(t_k,10r₀), z ∈ D(0,r₀), |d̂(t)| ≤ 3 we have

  |x(t)+zd̂(t)−x(t_k)|+6M|ω(t)−ω(t_k)| ≤ 90r₀+3r₀+120M^{−2}r₀ < 100r₀ = e^{−9m},

and the same for y(t); so (23.5) can be used with (ω₁,x₁) = (ω(t_k),x(t_k)) and (ω(t_k),y(t_k)).

*17.4.* In 𝒬 we have now e_i(ω(t),x(t)) and e_j(ω(t),x(t)+zd̂(t)). *Good points:* by (16.1) the conditions for the sites a, |a| ≤ 3M, are conditions for the lines x(t)+aω(t). Their slopes are μ₁+aκ, |aκ| ≤ 6M^{−2}, and M^{−1/2}+6M^{−2} ≤ M̃^{−1/2}. As 𝖨_M ⊂ 𝖨_{M̃}, (Δ\*)\_{M̃} and (S\*)\_{M̃} give (T1) and (17.3), and (P\*)\_{M̃} with ς = −1, E = 0 gives (T2): ‖(a′−a−j)ω(t)‖\_𝕋 ≥ ½c₀(7M)^{−τ} by (23.4), and the functions 2x(t)+k′ω(t)−c, |k′| ≤ 7M, have slopes of modulus ≥ 2/9. In (17.2) and in part (ii) the derivatives are derivatives with respect to x for fixed ω.

*17.5.* (Δ\*)\_M is obtained for the given functions ω(t), x(t) with d̂ = 0, Ê = 1. The rest does not change.

*17.6.* The function d_{T,j,q}(t) = y(t)−ε_Tx(t)−c_T−jω(t)−q = d₀+νt, ν = μ₂−ε_Tμ₁−jκ, is again affine. In Case 1 (P\*)\_{M̃} is applied to the lines x(t)+aω(t), y(t)+cω(t), |a|, |c| ≤ 0.3M. The formulas in Case 2 hold for each t with ω = ω(t). ∎

**23.4 Far sites.** Let x₀, κ₀ be as in (23.2) and let (23.3) hold. By (16.1) the M-modes of x(ω) at a for ω correspond to the M-modes of X_a(ω).

**Lemma 23.2.** Let M ≥ M₅, M ≥ C(ε₁), λ ≥ λ₅, b, b′ ∈ ℤ, |b′| ≤ |b| =: B, M³ ≤ B ≤ exp(M^{σ₃}), and let J ⊂ 𝖨_M be an interval of length 1/B. For all ω ∈ J outside a set of measure ≤ B^{−1}exp(−½M^{σ₀}):
(i) there are no e ∈ ℝ and no two-dimensional space 𝒱 ⊂ ℓ²([b−M,b+M]) with ‖(h_ω(x(ω))−e)u‖ ≤ e^{−M^ζ}‖u‖ for all u ∈ 𝒱;
(ii) |⟨u,h′\_ω(x(ω))u⟩| ≥ e^{−M^ζ} for all M-modes (e,u) of x(ω) at b;
(iii) if |b−b′| > M and e, e′ are energies of M-modes of x(ω) at b and at b′, then |e−e′| ≥ e^{−2M^ζ}.

**Proof.** Let J = [ω₁,ω₁+1/B], ω(t) = ω₁+t/B. The functions X_b(ω(t)), X_{b′}(ω(t)) are affine with the slopes (b+κ₀)/B, of modulus in [1−M^{−3},1+M^{−3}], and (b′+κ₀)/B, of modulus ≤ 1+M^{−3}. So (i) and (ii) follow from (Δ\*)\_M and (S\*)\_M (d̂ = 1, Ê = 0). For (iii) we use (P\*)\_M with ς = −1, E = 0. Since v is odd, G_{−1} consists of the identity and, if v is of type II, of x ↦ ½−x [if χ(T) = 1 for Tx = −x+c, then x ↦ T(−x) = x+c is a translation with χ = −1, so c ≡ ½]. For |j| ≤ 3M/4 we have

  X_{b′}(ω)−X_b(ω)−jω = (b′−b−j)ω, X_{b′}(ω)−(½−X_b(ω))−jω = 2x₀−½+(b+b′+2κ₀−j)ω.

Here b′−b−j is a nonzero integer, and b+b′+2κ₀−j is an integer; if it is 0, the distance of the second number to ℤ is ≥ ε₁ by (23.3). For an integer k with 1 ≤ |k| ≤ 3B, α ∈ ℝ and δ ∈ (0,¼) we have |{ω ∈ J : ‖α+kω‖\_𝕋 < δ}| ≤ (|k|/B+2)·2δ/|k| ≤ 6δ. Take δ = e^{−M^{σ₀}}. Outside a set of ω ∈ J of measure ≤ 2(2M+1)·6δ ≤ B^{−1}·30Mexp(M^{σ₃}−M^{σ₀}) all the numbers above have distance ≥ e^{−M^{σ₀}} from ℤ, so 𝔬_{−1,M} ≥ e^{−M^{σ₀}} ≥ e^{−M^β}. Then (P\*)\_M gives |e−e′| ≥ exp(−M^{σ₀}−M^ζ) ≥ e^{−2M^ζ} outside another set of relative measure ≤ e^{−M^{σ₀}}. As σ₃ < σ₀, the sum of all exceptional sets has measure ≤ B^{−1}exp(−½M^{σ₀}). ∎

**23.5 Near sites.**

**Proposition 23.3.** There are numbers M₆ ≥ M₅, λ₆ ≥ λ₅, depending only on v, R, m, c₀, ε₁, such that for all λ ≥ λ₆, all x₀, κ₀ as in (23.2) with (23.3), all ω₀ ∈ DC(c₀)∩[0,1] and all integers M ≥ M₆ the following statement holds.

**(Γ)\_M** For all ω ∈ 𝖨_M outside a set of measure ≤ e^{−M^{σ₀}}:
(Γ1) for no integer a with |a| ≤ 2M³ there are e ∈ ℝ and a two-dimensional 𝒱 ⊂ ℓ²([a−M,a+M]) with ‖(h_ω(x(ω))−e)u‖ ≤ e^{−M^ζ}‖u‖ for all u ∈ 𝒱;
(Γ2) if |a|, |a′| ≤ 2M³, |a−a′| > M, and e, e′ are energies of M-modes of x(ω) at a and at a′, then |e−e′| ≥ e^{−2M^ζ}.

**Proof.** Let M₆ be large and λ₆ = max{λ₅,exp((4M₆²)^{0.9})}.

*Initial scales, M₆ ≤ M ≤ 4M₆².* Then λ ≥ e^{M^{0.9}}, and 𝖨_M ⊂ [−1,2]. *Claim: for all ω ∈ [−1,2] outside a set of measure ≤ e^{−M^{σ₀}} we have*

  |v(X_b(ω))−v(X_{b′}(ω))| ≥ e^{−M^ζ/4} for all integers b ≠ b′ with |b|, |b′| ≤ 3M³.  (23.6)

Fix b ≠ b′, let |b+κ₀| ≥ |b′+κ₀| and B′ = |b+κ₀|; so B′ ≥ ½. Cover [−1,2] by at most 3B′+1 intervals [ω₁,ω₁+1/B′]. For ω = ω₁+t/B′ the functions X_b, X_{b′} are affine in t with a slope ±1 and a slope in [−1,1]. Let δ = e^{−M^ζ/8}. By Lemma 14.1(ii) with ς = −1, E = 0 we have |v(X_b(ω))−v(X_{b′}(ω))| ≥ δ𝔬_{−1}(X_b(ω),X_{b′}(ω),0) for ω ∈ [−1,2] outside a set of measure ≤ Cδ^c. Here 𝔬_{−1} is the minimum of 1, of ‖(b′−b)ω‖\_𝕋 and, for type II, of ‖2x₀−½+(b+b′+2κ₀)ω‖\_𝕋. By (23.3) it is ≥ δ for ω ∈ [−1,2] outside a set of measure ≤ Cδ, if M ≥ C(ε₁). So the inequality in (23.6) holds for b, b′ outside a set of measure ≤ Cδ^c. The sum over the ≤ (7M³)² pairs is ≤ e^{−M^{σ₀}}.

Let ω ∈ 𝖨_M satisfy (23.6). Then (Γ1) follows as (Δ)\_M in 17.2, because the numbers v(X_{a+n}(ω)), |n| ≤ M, have distances ≥ e^{−M^ζ/4} from each other. For M-modes (e,u), (e′,u′) at a, a′ there are, as in 17.2, integers b, b′ with |b−a|, |b′−a′| ≤ M/4 and |e−v(X_b(ω))|, |e′−v(X_{b′}(ω))| ≤ 2M^{1/2}e^{−M^{ζ′}}. If |a−a′| > M, then b ≠ b′, and |e−e′| ≥ e^{−M^ζ/4}−4M^{1/2}e^{−M^{ζ′}} ≥ e^{−2M^ζ}. This is (Γ2).

*Induction step.* Let M > 4M₆² and suppose that (Γ)\_{M′} holds for M₆ ≤ M′ < M. We use the notation (16.2), so (Γ)\_{M̃} holds. Let r₀ = e^{−9m}/(100M³), and cover 𝖨_M by intervals 𝒯_k = [ω_k,ω_k+r₀] ⊂ 𝖨_M, 1 ≤ k ≤ e^{10m}. Let 𝔈 be as in 17.3. For |a| ≤ 2M³ and ω ∈ D(ω_k,10r₀)

  |X_a(ω)−X_a(ω_k)|+6M|ω−ω_k| ≤ 3M³·10r₀ < e^{−9m}, so (ω,X_a(ω)) ∈ 𝖣(ω_k,X_a(ω_k)).  (23.7)

*Good points: 𝒯_k contains a point ω_\* such that for all b, b′ ∈ ℤ with |b|, |b′| ≤ 3M³ the following is true for x(ω_\*) and the scale M̃:*
(T1°) *there are no e ∈ ℝ and no two-dimensional 𝒱 ⊂ ℓ²([b−M̃,b+M̃]) with ‖(h_{ω_\*}(x(ω_\*))−e)u‖ ≤ e^{−M̃^ζ}‖u‖ for all u ∈ 𝒱;*
(T2°) *if |b−b′| > M̃, then |e−e′| ≥ e^{−2M̃^ζ} for all energies e, e′ of M̃-modes of x(ω_\*) at b and at b′.*

Indeed 𝒯_k ⊂ 𝖨_M ⊂ 𝖨_{M̃}. For the sites with modulus ≤ 2M̃³ we exclude the exceptional set of (Γ)\_{M̃}. Now let 2M̃³ < B ≤ 3M³, where B = |b| for (T1°) and B = max(|b|,|b′|) for (T2°). As r₀ ≤ 1/B ≤ ½M̃^{−3}, there is an interval J of length 1/B with 𝒯_k ⊂ J ⊂ 𝖨_{M̃}, and since B ≤ exp(M̃^{σ₃}), Lemma 23.2 applies with M̃ in place of M. Altogether we exclude a set of measure ≤ e^{−M̃^{σ₀}}+60M⁶exp(−½M̃^{σ₀}) < r₀, because M̃^{σ₀} ≥ M^{0.002} and m ≤ 2M^{0.001}.

*(Γ1).* Let |a| ≤ 2M³, e₀ ∈ 𝔈, and let Λ, r₁, d, e_i(·,·) be as in 23.2 for L = M+2, (ω_k,X_a(ω_k)) and e₀. If d ≥ 2, let

  F(ω) = ∏\_{i≠j}(e_i(ω,X_a(ω))−e_j(ω,X_a(ω))), ω ∈ D(ω_k,10r₀).

By (23.7) F is holomorphic, and |F| ≤ 1. At a good point ω_\* ∈ 𝒯_k we can apply Lemma 17.2 to the phase X_a(ω_\*), because its sites a₁, |a₁| ≤ 3M, correspond to the sites a+a₁ of x(ω_\*), |a+a₁| ≤ 3M³. So |F(ω_\*)| ≥ exp(−2m^{12}M̃^ζ). By (17.1) with Ξ = 2m^{12}M̃^ζ and K = M^{2σ₀} we have |F(ω)| ≥ e^{−M^ζ/3} for ω ∈ 𝒯_k outside a set of measure ≤ e^{−K}. Taking the union over k, e₀, a we exclude a set of measure ≤ e^{20m−K} ≤ ¼e^{−M^{σ₀}}. For the other ω ∈ 𝖨_M (Γ1) holds: if e and 𝒱 violate it for some a, choose k with ω ∈ 𝒯_k and e₀ ∈ 𝔈 with |e−e₀| ≤ e^{−6m}/16; as in 17.5 h_{ω,Λ}(X_a(ω)) has at least two eigenvalues in [e−2e^{−M^ζ},e+2e^{−M^ζ}] ⊂ D(e₀,r₁), hence |F(ω)| ≤ 4e^{−M^ζ}, a contradiction.

*(Γ2).* Let |a|, |a′| ≤ 2M³, |a−a′| > M, e₀, e₀′ ∈ 𝔈, |e₀−e₀′| ≤ ½. For L = ⌈M/4⌉+2 let e_i(·,·), 1 ≤ i ≤ d, belong to (ω_k,X_a(ω_k)), e₀, Λ, and e′\_j(·,·), 1 ≤ j ≤ d′, to (ω_k,X_{a′}(ω_k)), e₀′, Λ′, as in 23.2; so Λ, Λ′ ⊂ [−0.3M,0.3M]. If d, d′ ≥ 1, let

  F(ω) = ∏\_{i,j}(e_i(ω,X_a(ω))−e′\_j(ω,X_{a′}(ω))), ω ∈ D(ω_k,10r₀).

F is holomorphic and |F| ≤ 1. Let ω_\* ∈ 𝒯_k be a good point. By Lemma 16.2 and the remark after it e_i(ω_\*,X_a(ω_\*)) is the energy of an M̃-mode of X_a(ω_\*) at some point of Λ, so of x(ω_\*) at some b with |b−a| ≤ 0.3M; and e′\_j(ω_\*,X_{a′}(ω_\*)) is the energy of an M̃-mode of x(ω_\*) at some b′ with |b′−a′| ≤ 0.3M. As |b−b′| > 0.4M > M̃, (T2°) shows that all factors of F(ω_\*) are ≥ e^{−2M̃^ζ}. So |F(ω_\*)| ≥ exp(−2m^{12}M̃^ζ), and as before |F(ω)| ≥ e^{−M^ζ/3} for all k, e₀, e₀′, a, a′ and all ω ∈ 𝒯_k outside a set of total measure ≤ e^{30m−K} ≤ ¼e^{−M^{σ₀}}. Let ω ∈ 𝒯_k be such a point, and let e, e′ be the energies of M-modes of x(ω) at a and at a′ with |e−e′| ≤ ¼. Choose e₀, e₀′ ∈ 𝔈 at distance ≤ e^{−6m}/16 from e, e′. As in Case 1 of 17.6 there are i, j with |e_i−e|, |e′\_j−e′| ≤ e^{−M^{ζ′}} at ω, so |e−e′| ≥ |F(ω)|−2e^{−M^{ζ′}} ≥ e^{−2M^ζ}. ∎

**23.6 Typical frequencies.** Let M₃ ≥ M₆ be an integer, M₃ ≥ C with the constant C of Proposition 19.3, λ ≥ max{λ₂,λ₆}, and let φ satisfy (23.1).

**Definition 23.4.** Ω^{typ}\_φ(M₃) is the set of all ω ∈ [0,1]∩DC(c₀) such that for each of the four phases x = x₀+κ₀ω in (23.2), all integers M ≥ M₃ and all a, a′ ∈ ℤ with |a|, |a′| ≤ exp(M^{σ₃}) the conditions (t1), (t2) of Definition 19.1 hold and
- (t3°) |⟨u,h′(x)u⟩| ≥ e^{−M^ζ} for all M-modes (e,u) of x at a, if |a| ≥ M³.

**Lemma 23.5.** Ω^{typ}\_φ(M₃) is a Borel set, and |([0,1]∩DC(c₀))∖Ω^{typ}\_φ(M₃)| ≤ 4Σ_{M≥M₃}e^{−M^{σ₃}} if M₃ ≥ C.

Proof. The first statement is proved as Lemma 19.2(ii). For the second fix M and one of the four phases. Let 𝒫 be a maximal set of points in [0,1]∩DC(c₀) with mutual distances ≥ M^{−3}. It has at most 2M³ elements, and the intervals 𝖨_M belonging to the points ω₀ ∈ 𝒫 cover [0,1]∩DC(c₀). Fix ω₀ ∈ 𝒫. For the sites with modulus ≤ 2M³ (t1) and (t2) follow from (Γ)\_M for ω ∈ 𝖨_M outside a set of measure ≤ e^{−M^{σ₀}}. For (t1) at a site a with |a| > 2M³, for (t3°) at a, |a| ≥ M³, and for (t2) for a pair with max(|a|,|a′|) > 2M³, let B = |a|, respectively B = max(|a|,|a′|), and cover 𝖨_M by at most 4B intervals J ⊂ 𝖨_M of length 1/B. By Lemma 23.2 the condition holds for ω ∈ 𝖨_M outside a set of measure ≤ 4exp(−½M^{σ₀}). So the measure of all ω ∈ [0,1]∩DC(c₀) for which one of the conditions is false for this M and this phase is ≤ 2M³(e^{−M^{σ₀}}+Cexp(2M^{σ₃}−½M^{σ₀})) ≤ e^{−M^{σ₃}}. ∎

**Lemma 23.6.** Let ω ∈ Ω^{typ}\_φ(M₃), and let x be one of the four phases x₀+κ₀ω in (23.2). Then all statements of Proposition 19.3 hold for h(x), except that |g_i| ≥ 𝓁_i^{−1} is claimed only if |a_i| ≥ C₂₀. The constants C₁₉, C₂₀ depend only on v, R, m, c₀, ε₁ and M₃.

Proof. In the proof of Proposition 19.3 the condition (t3) is used only in step (iv), for an eigenfunction with the centre a and the scale M = 64M_a, where M_a is the smallest integer ≥ M₃ with |a| ≤ ½exp(M_a^{σ₃}). If |a| ≥ C₂₀, then |a| ≥ (64M_a)³, and (t3°) can be used instead. ∎

**23.7 The crossing lemma.**

**Proposition 23.7.** Let M₃, λ, φ be as in 23.6, and let ω ∈ Ω^{typ}\_φ(M₃); if v is of type II suppose also (13.3). Then the statement of Proposition 21.1 is true (the constant C there may now depend on M₃ and ε₁).

**Proof.** The phase x_\* in 21.1 is mod 1 one of the four phases in (23.2). So by Lemma 23.6 everything in 21.1 remains true, except that |g_i| ≥ 𝓁_i^{−1} in (21.1) is known only for |a_i−p′| ≥ C₂₀. Let 𝓘_f = {i : K₀ < |a_i−p/2| ≤ k} and 𝓘_n = {i : |a_i−p/2| ≤ K₀}; so 𝓘 = 𝓘_f∪𝓘_n. For N ≥ C we have K₀ ≥ C₂₀+1, hence

  g_min := min{|g_i| : i ∈ 𝓘_f} ≥ 𝓁_k^{−1}.  (23.8)

In 21.2 the slopes g_i with i ∈ 𝓘_n occur only in the proof of 9.5. [The matrix G in (9.9) contains only the slopes of the modes in 𝖥_f, and (9.11), (9.12), 9.6 and 9.7 use lower bounds only for these. The bound (21.5) for 𝗋 uses the numbers e_{ij}, i ≠ j, and no slopes.] So it is enough to give a new proof of 9.5:

*There is s₁ ∈ [ρ/25,ρ/20] with ‖T(s₁)^{−1}‖ ≤ e^{3M̃}.*

Let 𝐐 = {n ∈ ℤ² : |n₁−p/2| ≤ k/3, |n₂−p/2| ≤ k/3}. As before, by (L)\_{M̃} all sites of supp W_k are M̃-good for (H_t^{W_k},E) for all t outside a set of measure ≤ Cke^{−M̃^σ}. By Lemma 20.1 all n ∈ 𝐐 satisfy 𝒥_{M̃,γ₃}(n;H_t^0,E) ≤ ¼e^{−2γ₃M̃}, and so they are M̃-good for (H_t^0,E) by (5.1), for all t outside a set of measure ≤ Ck²e^{−M̃^{σ₀}}; here |n₁−n₂| ≤ k ≤ exp(M̃^{1/6}). The sum of these measures is < ρ/1000, because M̃^{σ₀} ≥ M̃^σ ≥ m₀². So there is s₁ ∈ [ρ/25,ρ/20] such that both statements hold for t₁ = t_\*+s₁/2.

Let 𝐯 ∈ 𝖥, ‖𝐯‖ = 1, and suppose ‖T(s₁)𝐯‖ < e^{−3M̃}. As in 9.5 the first property gives |𝐯(n)| ≤ e^{−γ₃M̃/3} for n ∈ supp W_k, and

  ‖A₀𝐯‖ ≤ δ₂ := Cke^{−γ₃M̃/3} for A₀ := P(H₀+𝖵(s₁)−E)P.  (23.9)

*First conclusion: ‖1_𝐐𝐯‖ ≤ ke^{−γ₃M̃/4}.* We have H₀+𝖵(s₁) = H_{t₁}^0, and since (H₀−E)𝐯 ∈ 𝖥, (H_{t₁}^0−E)𝐯 = A₀𝐯+(1−P)𝖵(s₁)𝐯. By (21.4) the last term is ≤ Ce^{−k/5} at all points y with |y_i−p/2| ≤ k/2, i = 1, 2. For n ∈ 𝐐 these points contain Q_{M̃}(n), and n is weakly M̃-good for (H_{t₁}^0,E). So by the inequality for |u(n)| in the proof of (9.7)

  |𝐯(n)| ≤ 2e^{M̃^b}(δ₂+CM̃e^{−k/5})+2e^{−γ_{M̃}M̃} ≤ e^{−γ₃M̃/4}, n ∈ 𝐐.

*Second conclusion: ‖1_𝐐𝐯‖ ≥ ¼.* Write 𝐯 = 𝐯_n+𝐯_f+𝐯_0 with 𝐯_n ∈ span{Φ_i : i ∈ 𝓘_n}, 𝐯_f ∈ span{Φ_i : i ∈ 𝓘_f}, 𝐯_0 ∈ span{Ψ_{ij} : i, j ∈ 𝓘, i ≠ j}. For i ≠ j the coefficient c_{ij} of 𝐯 satisfies (e_{ij}−E)c_{ij} = ⟨Ψ_{ij},A₀𝐯⟩−⟨Ψ_{ij},𝖵(s₁)𝐯⟩, and |e_{ij}−E| ≥ 𝓁_k^{−2}−ρ² ≥ ½𝓁_k^{−2} by (21.3); so ‖𝐯_0‖ ≤ 2𝓁_k²(δ₂+Cρ) ≤ C𝓁_k²ρ. Since the matrix of 𝖵(s₁) with respect to the flat modes is diagonal, with the entries s₁g_i+d_i(s₁), the coefficient c_i of 𝐯 at Φ_i satisfies (s₁g_i+d_i(s₁)−E)c_i = ⟨Φ_i,A₀𝐯⟩−⟨Φ_i,𝖵(s₁)𝐯_0⟩. For i ∈ 𝓘_f (23.8) gives |s₁g_i+d_i(s₁)−E| ≥ ρg_min/25−Cρ³−ρ² ≥ ρ/(40𝓁_k); so ‖𝐯_f‖ ≤ 40𝓁_kρ^{−1}(δ₂+Cρ‖𝐯_0‖) ≤ C𝓁_k³ρ. Hence ‖𝐯−𝐯_n‖ ≤ ¼ and ‖𝐯_n‖ ≥ ¾. Finally, if n ∉ 𝐐, then |n₁−p/2| > k/3 or |p−n₂−p/2| > k/3; for i ∈ 𝓘_n we have |a_i−p/2| ≤ K₀ ≤ k/100, and (21.1) gives ‖1_{ℤ²∖𝐐}Φ_i‖ ≤ C𝓁_ke^{−k/4}. As |𝓘_n| ≤ 5K₀, ‖1_{ℤ²∖𝐐}𝐯_n‖ ≤ C(5K₀)^{1/2}𝓁_ke^{−k/4} ≤ ¼. So ‖1_𝐐𝐯‖ ≥ ‖1_𝐐𝐯_n‖−‖𝐯−𝐯_n‖ ≥ ¾−¼−¼ = ¼.

The two conclusions contradict each other for N ≥ C. So ‖T(s₁)𝐯‖ ≥ e^{−3M̃}‖𝐯‖ for all 𝐯 ∈ 𝖥, and this is the claim. ∎

**23.8 Proof of Theorem 4 for odd v.** *Constants.* Choose c₀ = c₀(ε₁,ε₀) ∈ (0,1/10], c₀ ≤ ε₁, such that |[0,1]∖DC(c₀)| ≤ ε₀/4 and such that, for every φ with (23.1), in the case of type II the set of all ω ∈ [0,1] that do not satisfy (13.3) has measure ≤ ε₀/4 (see 23.1). This fixes M₂, λ₂, M₅, λ₅, M₆, λ₆. Let M₃ ≥ max{M₂,M₆} be so large that Lemma 23.5 and Lemma 23.6 can be used and 4Σ_{M≥M₃}e^{−M^{σ₃}} ≤ ε₀/4. For λ ≥ max{λ₂,λ₆} and φ with (23.1) let Ω_φ be the set of all ω ∈ Ω^{typ}\_φ(M₃) that satisfy (13.3) if v is of type II. This is a Borel set, it does not depend on f, and |[0,1]∖Ω_φ| ≤ ε₀.

*Large deviations.* For ω ∈ Ω_φ the conditions of 20.1 are satisfied, except that (20.1) is replaced by the conditions of Definition 23.4. In Section 20 (20.1) is not used. In the proof of Proposition 22.1 it is used in two places: in Proposition 21.1, which we replace by Proposition 23.7, and in Step 2, item 2 of (D1), where only (t2) for the phase x_\* and the scale m₀ ≥ M₃ is needed; this is contained in Definition 23.4. So there is M₄ ≥ M₃, depending only on v, R, m, c₀, ε₁, M₃, such that for λ₀ := max{λ₂,λ₆,exp(2M₄^{1/ε})}, λ ≥ λ₀, all φ with (23.1), all ω ∈ Ω_φ and all f as in the theorem (F)\_M and (L)\_M hold for all M ≥ M₄. The number λ₀ depends only on v, R, m, ε₁, ε₀.

*Conclusion.* 22.2 and 22.3 hold with Ω = Ω_φ, and (a), (b), (c) follow as in 22.4 (for fixed φ; the sets in the proof of (c) are now Borel sets in the variables (ω,θ₁)). ∎

**23.9 Remarks.** (1) The condition (23.1) cannot be dropped: if v(x+½) = −v(x) and φ ≡ ½ mod 1, then for all ω and θ₁ the function ψ(n) = (−1)^{n₂} for n₁ = n₂, ψ(n) = 0 otherwise, solves H_{ω,θ}ψ = f(0)ψ; the computation in Remark (2) of 1.2 uses only this symmetry. (This concerns the statement on all polynomially bounded solutions; for dynamical localization see Subsection 24.6.)

(2) If v is odd, "a.e. θ₁" in (b) cannot be replaced by "every θ₁", and E ≠ 0 cannot be dropped in (a): if 2θ₁+φ ≡ 0 mod 1 and f = 0 on the even integers, then ψ(n) = (−1)^{n₂} for n₁+n₂ = 0, ψ(n) = 0 otherwise, solves H_{ω,θ}ψ = 0 for every ω, as in Remark (3) of 1.2.

(3) For the cosine (written as the odd function sin2πx) Theorem 4 gives Corollary 2 once more, but with a set Ω_φ that is not explicit and may depend on λ.

(4) *Delicate steps.* (α) The windows 𝖨_M shrink with the scale, but always contain the same ω₀ ∈ DC(c₀); so the good points at the scale M̃ needed in the step to M exist in every small interval 𝒯_k ⊂ 𝖨_M, although 𝒯_k may contain no other point of DC(c₀). (β) In 23.5 only differences of energies at sites with a distance > M are considered, and the condition of exact resonance for such a pair is a nontrivial condition on ω, except for φ ≡ ½ and type II; so the division by a power of the detuning (Subsection 17.4) is needed only in Proposition 23.1. (γ) In 23.7 the near flat modes may have zero slopes. They are controlled by the free operator H_{t₁}^0, for which *all* sites near the crossing are good at a suitable detuning s₁/2, |s₁| ≥ ρ/25, by the large deviation estimate (F)\_{M̃}.

(5) *Dependencies.* Sections 14–16 for the frequencies in 𝖨_M → Proposition 23.1 (induction as in Section 17) → Lemma 23.2 → Proposition 23.3 (induction from M̃ to M; Lemma 23.2 is used at the scale M̃) → Lemmas 23.5, 23.6 → Proposition 23.7 at the scale N (it uses (L)\_{m₀}, (L)\_{M̃} and, through Lemma 20.1, (F)\_{M̃}) → Proposition 22.1 with 23.7 in place of 21.1 → Theorem 4. The constants are chosen in the order c₀; M₁, λ₁ (for c₀ and for c₀/2; take the larger numbers); M₂, λ₂; M₅, λ₅; M₆, λ₆; M₃; C₁₉, C₂₀; M₄; λ₀.

## 24. Dynamical localization

**24.1 The theorem.** The solutions in Theorems 1 and 4 decay exponentially, but nothing was said there about the size of the constants C_ψ. Now we show that for a.e. (ω,θ₁) they are under control, also for the eigenvalues that accumulate at 0. H_{ω,θ} is the operator (1.1) or (13.2), θ = (θ₁,θ₁+φ).

**Theorem 5.** Let R, m, c₀, λ ≥ λ₀, φ, f be as in Theorem 1, and Ω_φ = Ω(φ,c₀). Or let v, R, m, ε₁, ε₀, λ ≥ λ₀, φ, f be as in Theorem 4, with the set Ω_φ given there. (λ₀ and Ω_φ are the same as in these theorems.) In both cases:

(d) For a.e. (ω,θ₁) ∈ Ω_φ×ℝ the operator H = H_{ω,θ} has the following property for all n ∈ ℤ² and all q > 0:

  Σ_{l∈ℤ²}(1+|l|)^q sup_F|⟨δ_l,F(H)δ_n⟩| < ∞,  (24.1)

where the supremum is taken over all Borel functions F: ℝ → ℂ with |F| ≤ 1. In particular sup_{T∈ℝ}Σ_l(1+|l|)^q|⟨δ_l,e^{−iTH}δ_n⟩|² < ∞.

(e) For every θ₁ ∈ ℝ and a.e. ω ∈ Ω_φ the operator H = H_{ω,θ} has the following property for all n ∈ ℤ² and all δ > 0: there is C with

  sup_F|⟨δ_l,(F·1_{|E|≥δ})(H)δ_n⟩| ≤ C·exp(−|l|^{ε/20}) for all l ∈ ℤ²,  (24.2)

with the absolute constant ε > 0 of (10.1) (respectively of 22.1).

The condition on φ cannot be dropped: if v(x+½) = −v(x) (for instance for the cosine), φ ≡ ½+kω and f(k) = u with u outside a countable set (which depends on v, λ, ω, k and the other values of f), then the moments of order > 1 are unbounded in time for a.e. θ₁, for all λ > 0 and all ω. This is proved in Subsection 24.6.

The scheme of the proof (one more elimination of the energy, now with 𝖶_N = exp((log N)^{K₁}) and with a lower bound for |E| that tends to 0 with N, and a count of the eigenfunctions) is taken from [P411], Sections 8.1–8.6. We write the proof for Theorem 1. The changes for Theorem 4 are given in square brackets; there Sections 20–23 replace Sections 7–10. As in Section 11 we work with H_ω = λ^{−1}H_{ω,θ} = H_{ω,θ,U}. This is no restriction, since F(H_{ω,θ}) is a function of H_ω. "N large" means N ≥ C, where C depends on R, m, c₀ [on v, R, m, ε₁, ε₀] only, if nothing else is said.

**24.2 Elimination with a small lower bound for |E|.** Let K₁ = 100/σ², 𝖶_N = ⌈exp((log N)^{K₁})⌉, let M, M₀, M̃, l₀ be defined by 𝖶 = 𝖶_N as in 11.1, and let δ′\_N = 4exp(−M₀^{1/5}). These numbers M, M₀, M̃ are at most powers of log N. As σC₄ = σ²/(24ε) and 6εC₄ = σ/4, we have M₀ ≤ M̃ ≤ C(log 𝖶_N)^{1/2} and M₀ ≥ (log 𝖶_N)^{σ/4} ≥ (log N)^{25/σ}, hence for N large

  𝖶_N^{−1/4} ≤ δ′\_N ≤ 4exp(−(log N)^{5/σ}).  (24.3)

Let 𝐁′\_N(θ) be the set that is defined like 𝐁_N(θ) in 11.1 [in 22.2], but with 𝖶_N in place of N^{100}, with the numbers M, M₀, M̃ above and with δ′ = δ′\_N [and with 𝖽 = ⌈(log 𝖶_N)^{3C₄}⌉].

**Lemma 24.1.** |𝐁′\_N(θ)∩Ω_φ| ≤ N^{−2} for N large and all θ = (θ₁,θ₁+φ).

Proof. The proof of Proposition 11.1 [22.2] remains valid. The relation between 𝖶 and N and the size of δ′ were used only in the following places.
- (11.1) and "M^σ ≥ (log 𝖶)³" follow from the definition of M, M₀, M̃ by 𝖶, as before; (10.2) holds with M in place of N.
- *Step 1:* |𝒵_N| ≤ CN⁷/𝖶_N ≤ ½N^{−2}. [𝖽 is at most a power of log N, so 2𝖽N(2N+1)⁴ ≤ N⁶.] For |ω−ω₀| ≤ 8/𝖶_N the imaginary parts of n_iω, |n_i| ≤ N, are ≤ 8N/𝖶_N, which is small.
- *Step 2:* the branches satisfy |E₀| = |E(ω₀)| ≥ 5δ′\_N/8. The potentials of H(s) and H^{fr}(s) differ on Q_{M+M̃}(x) by ≤ CM/𝖶_N, and |𝖤(s)−E₀| ≤ CN/𝖶_N; the sum is ≤ 𝖶_N^{−1/2}. In (W1) Lemma 7.4(i) [20.4(i)] is used with M₀ in place of M and 𝔬 = δ′\_N/2 = 2exp(−M₀^{1/5}); this is the smallest value that is allowed there, and |E₀| ≥ 𝔬. In (W2) (F)\_{M̃} is used with the same 𝔬; it is ≥ exp(−M̃^{1/5}) because M̃ ≥ M₀.
- *Step 3:* CN/𝖶_N < δ′\_N/8 by (24.3). The sum is ≤ 𝖶_N·CN³𝖶_N²·𝖶_N^{−1}exp(−(log 𝖶_N)³) ≤ exp(−(log 𝖶_N)²) ≤ ½N^{−2}. ∎

**Lemma 24.2 (energies that are not too small).** Let N be large, ω ∈ Ω_φ∖𝐁′\_N(θ), H_ωψ = Eψ, |ψ(n)| ≤ (1+|n|)² for all n, |E| ≥ δ′\_N, and |ψ(y)| ≥ exp(−γ₃N^{6ε}/4) for some y with |y| ≤ N/2. Then |ψ(x)| ≤ e^{−γ₃|x|/20} for 𝖶_N/2 ≤ |x| ≤ 2𝖶_N.
The same is true with 𝐁_N(θ), N^{100} and a fixed δ′ ∈ (0,1] (as in 11.1 [22.2]) in place of 𝐁′\_N(θ), 𝖶_N, δ′\_N, for N ≥ C(δ′).

Proof. We repeat the proof of 11.2 [22.3] and pay attention to the constants. Let M_♯ = ⌈N^{6ε}⌉. Lemma 7.4(i) [20.4(i)] can be used at the scale M_♯ with 𝔬 = δ′\_N/2, because M₀ is at most a power of log N and so δ′\_N/2 ≥ 2exp(−M_♯^{1/5}). With Lemma 7.3 [20.3] we find, as in 11.2, that at most N^{4/5} sites of Q_N(0) are not fairly M_♯-good for (H_ω,E), and so there is N′ with N/2+5M_♯ ≤ N′ ≤ N−5M_♯ such that all sites n with ||n|−N′| ≤ 5M_♯ are fairly M_♯-good for (H_ω,E), and |ψ(n)| ≤ (2(2M_♯+3)e^{−γ_{M_♯}M_♯})⁴(2+2N)² ≤ e^{−1.5γ₃M_♯} for |n| ∈ {N′,N′+1}. Let u = ψ·1_{Q_{N′}(0)}. As |y| ≤ N/2 ≤ N′, ‖u‖ ≥ |ψ(y)| ≥ e^{−γ₃M_♯/4}, while ‖(H^{(N′)}\_ω−E)u‖ ≤ CN^{1/2}e^{−1.5γ₃M_♯}. So H^{(N′)}\_ω has an eigenvalue E′ with |E′−E| ≤ e^{−γ₃M_♯} ≤ δ′\_N/8. [H̃^{(N′)}\_ω has an eigenvalue Ẽ′ with |Ẽ′−E| ≤ e^{−γ₃M_♯}+e^{−M²} ≤ δ′\_N/4, since c𝖽 ≥ M²+C and M ≥ M₀; use Ẽ′ in place of E′.] So |E′| ≥ 3δ′\_N/4, and as ω ∉ 𝐁′\_N(θ), all x with 𝖶_N/4 ≤ |x| ≤ 4𝖶_N are M-good for (H_ω,E′). Since M is at most a power of log N, |E′−E| ≤ ¼e^{−γ_MM−M^b}, and by (5.1) these x are weakly M-good for (H_ω,E). For 𝖶_N/2 ≤ |x| ≤ 2𝖶_N apply (5.2) k = ⌊𝖶_N/(4(M+1))⌋ times: |ψ(x)| ≤ (2(2M+3)e^{−γ_MM})^k(1+4𝖶_N)² ≤ e^{−γ₃𝖶_N/10} ≤ e^{−γ₃|x|/20}. The proof of the last statement is the same. ∎

**24.3 Small energies.** Let M′ = ⌈(log N)^{2/σ}⌉, and for ω ∈ Ω_φ let T′\_N(ω) be the set of all t ∈ [0,1] for which some x with |x| ≤ 4N is not M′-good for (H_t^U,0).

**Lemma 24.3.** Let N be large and ω ∈ Ω_φ. Then |T′\_N(ω)| ≤ N^{−2}. If θ₁ ∈ [0,1]∖T′\_N(ω), H_ωψ = Eψ, |ψ(n)| ≤ (1+|n|)² for all n, and |E| ≤ δ′\_N, then |ψ(y)| ≤ e^{−γ₃N/10} for all y with |y| ≤ N.

Proof. For |x| ≤ 4N we have |x₁−x₂| ≤ 8N ≤ exp(M′^{1/6}), and M′^σ ≥ (log N)². So (L)\_{M′} for the strip sites and Lemma 7.1 [20.1] for the free sites give |T′\_N(ω)| ≤ (8N+1)²·2exp(−(log N)²) ≤ N^{−2}. By (24.3) δ′\_N ≤ ¼exp(−γ_{M′}M′−M′^b), because M′ ≤ 2(log N)^{2/σ}. So for θ₁ ∉ T′\_N(ω) and |E| ≤ δ′\_N all x with |x| ≤ 4N are weakly M′-good for (H_ω,E) by (5.1); here H_ω = H_t^U with t = θ₁. For |y| ≤ N we can apply (5.2) k = ⌊N/(M′+1)⌋ times, starting at y: |ψ(y)| ≤ (2(2M′+3)e^{−γ_{M′}M′})^k(2+2N)² ≤ e^{−γ₃N/10}. ∎

**24.4 A uniform statement.** *For a.e. (ω,θ₁) ∈ Ω_φ×[0,1] there is N₀ such that for all integers N ≥ N₀ and all ψ, E, y with H_ωψ = Eψ, |ψ(n)| ≤ (1+|n|)² for all n, |y| ≤ N/2:*

  |ψ(y)| ≤ exp(−γ₃N^{6ε}/4), or |ψ(x)| ≤ e^{−γ₃|x|/20} for all x with |x| ≥ 𝖶_N/2.  (24.4)

Proof. Let 𝖹 be the set of all (ω,θ₁) ∈ Ω_φ×[0,1] such that ω ∈ 𝐁′\_N(θ) for infinitely many N, or θ₁ ∈ T′\_N(ω) for infinitely many N. It is a Borel set, for the reasons given in 11.5(c) [22.4(c)]. For fixed θ₁ the set of the ω with the first property is a null set by Lemma 24.1 and the Borel–Cantelli lemma, and for fixed ω the set of the θ₁ with the second property is a null set by Lemma 24.3. So 𝖹 is a null set by Fubini's theorem. Let ω ∈ Ω_φ, (ω,θ₁) ∉ 𝖹. Then there is N₀ such that for all i ≥ N₀: ω ∉ 𝐁′\_i(θ), θ₁ ∉ T′\_i(ω), Lemmas 24.2 and 24.3 apply with i in place of N, 𝖶_{i+1} ≤ 4𝖶_i, and exp(−γ₃i^{6ε}/4) > e^{−γ₃i/10}. [𝖶_{i+1}/𝖶_i → 1, because (log(i+1))^{K₁}−(log i)^{K₁} → 0.] Let N ≥ N₀, |y| ≤ N/2 and |ψ(y)| > exp(−γ₃N^{6ε}/4). For every i ≥ N we have |y| ≤ i/2 and |ψ(y)| > exp(−γ₃i^{6ε}/4) > e^{−γ₃i/10}; so |E| > δ′\_i by Lemma 24.3, and |ψ(x)| ≤ e^{−γ₃|x|/20} for 𝖶_i/2 ≤ |x| ≤ 2𝖶_i by Lemma 24.2. The union of these annuli over all i ≥ N is {|x| ≥ 𝖶_N/2}. ∎

**24.5 Proof of Theorem 5.** *(d)* By periodicity in θ₁ let θ₁ ∈ [0,1]. For a.e. (ω,θ₁) ∈ Ω_φ×[0,1] the statement 24.4 is true and H_ω has pure point spectrum (Theorem 1(c) [Theorem 4(c)]). Fix such (ω,θ₁), let (ψ_j) be an orthonormal basis of ℓ²(ℤ²) with H_ωψ_j = E_jψ_j, and fix n ∈ ℤ². As |ψ_j| ≤ 1, (24.4) holds for all ψ_j. For N ≥ max(N₀,2|n|) let

  𝖩_N = {j : |ψ_j(n)| > exp(−γ₃N^{6ε}/4)}.

For j ∈ 𝖩_N (24.4) with y = n gives |ψ_j(x)| ≤ e^{−γ₃|x|/20} for |x| ≥ 𝖶_N/2; so Σ_{|x|<𝖶_N/2}|ψ_j(x)|² ≥ ½ for N large. Since Σ_j|ψ_j(x)|² = 1 for every x, summation over j ∈ 𝖩_N gives

  #𝖩_N ≤ 2(𝖶_N+1)².  (24.5)

Let |l| be large and let N be the largest integer with 𝖶_N/2 ≤ |l|, so |l| < 𝖶_{N+1}/2 ≤ 2𝖶_N. The sets 𝖩_i increase with i, and if ψ_j(n) ≠ 0, then j ∈ 𝖩_i for i large. So for every Borel function F with |F| ≤ 1

  |⟨δ_l,F(H_ω)δ_n⟩| ≤ Σ_j|ψ_j(l)ψ_j(n)| ≤ Σ_{j∈𝖩_N}|ψ_j(l)|+Σ_{i≥N}Σ_{j∈𝖩_{i+1}∖𝖩_i}|ψ_j(n)|
   ≤ 2(𝖶_N+1)²e^{−γ₃|l|/20}+Σ_{i≥N}2(𝖶_{i+1}+1)²exp(−γ₃i^{6ε}/4) ≤ exp(−γ₃N^{6ε}/8),  (24.6)

because log 𝖶_{i+1} is at most a power of log i. From |l| ≤ 2𝖶_N we get log N ≥ (½log|l|)^{1/K₁} for |l| large, so N^{6ε} ≥ exp(6ε(½log|l|)^{1/K₁}), and this is larger than every power of log|l|. So the right side of (24.6) is ≤ C_q|l|^{−q−3} for every q, and (24.1) follows. The last statement in (d) follows from (24.1) with F(E) = e^{−iTE}, since |⟨δ_l,e^{−iTH}δ_n⟩|² ≤ |⟨δ_l,e^{−iTH}δ_n⟩|.

*(e)* Let θ₁ ∈ ℝ. For i₀ = 1, 2, … let 𝖭_{i₀} be the null set in 11.5(a) [22.4(a)] that belongs to δ′ = 1/i₀, and let ω ∈ Ω_φ∖∪𝖭_{i₀} be such that the spectrum of H_ω is pure point. Given δ > 0, let 1/i₀ ≤ δ/λ. For N ≥ N₀(ω,i₀) we have ω ∉ 𝐁_N(θ) and (N+1)^{100} ≤ 4N^{100}. By the second part of Lemma 24.2, for all N ≥ N₀ and all eigenfunctions ψ_j with |E_j| ≥ 1/i₀ the alternative (24.4) holds with N^{100} in place of 𝖶_N. [Apply the lemma with all i ≥ N in place of N.] If only the j with |E_j| ≥ 1/i₀ are admitted in the definition of 𝖩_N and in the sums, then (24.5) and (24.6) hold with N^{100}, (i+1)^{100} in place of 𝖶_N, 𝖶_{i+1}, and now N ≥ (|l|/2)^{1/100}. So the left side of (24.2) is ≤ exp(−(γ₃/8)(|l|/2)^{6ε/100}) ≤ exp(−|l|^{ε/20}) for |l| large. ∎

*Remark.* (24.6) says that sup_F|⟨δ_l,F(H)δ_n⟩| ≤ C_n·exp(−exp(c(log|l|)^{1/K₁})). This is weaker than exponential decay in |l|. The loss comes from the energies near 0; for |E| ≥ δ see (24.2).

**24.6 The condition on φ is necessary for dynamical localization.** The next statement contradicts (24.1) for q > 1. For φ ≡ ½ it is due to [P412], Theorem 2(b) and Theorem 5, where more is proved: the time averages of the moments tend to infinity. The following short proof rests on the same idea. It was given by two of the auditors, and it makes the present text independent of [P412] at this place.

**Proposition 24.4.** Let v: ℝ → ℝ be continuous, v(x+½) = −v(x) for all x, λ > 0, ω ∈ ℝ, k ∈ ℤ, φ ≡ ½+kω mod 1, D = {n ∈ ℤ² : n₁−n₂ = k}, and let bounded real numbers f(j), j ≠ k, be given. For all u ∈ ℝ outside a countable set (which depends on v, λ, ω, k and the f(j), j ≠ k) the operator H = H_{ω,θ} in (13.2) with θ = (θ₁,θ₁+φ) and f(k) = u has the following property for a.e. θ₁ ∈ ℝ: for every n ∈ D and every q > 1

  sup_{T≥0}Σ_{l∈ℤ²}(1+|l|)^q|⟨δ_l,e^{−iTH}δ_n⟩|² = ∞.  (24.7)

Proof. Let ψ(l) = (−1)^{l₂}1_D(l). As in Remark (2) of 1.2, Hψ = uψ.

*(i) If the supremum in (24.7) is finite for some n ∈ D and q > 1, then u is an eigenvalue of H.* Let A be this supremum, g_T = e^{−iT(H−u)}δ_n, and ψ_L = ψ·1_{|l|≤L} with L > |n|+|k|. The function (H−u)ψ_L vanishes except at four points l with |l| ≥ L, where it is ±1. So |(d/dT)⟨ψ_L,g_T⟩| ≤ 4A^{1/2}(1+L)^{−q/2}. By the Cauchy–Schwarz inequality Σ_{l∈D,|l|>L}|g_T(l)| ≤ A^{1/2}ε_L with ε_L² = Σ_{l∈D,|l|>L}(1+|l|)^{−q}, and ε_L → 0 for L → ∞, because D is a line and q > 1. For fixed T let L → ∞; as ⟨ψ_L,g_0⟩ = ψ(n), we get Σ_{l∈D}ψ(l)g_T(l) = ψ(n) for every T ≥ 0. Hence |⟨ψ_L,g_T⟩−ψ(n)| ≤ A^{1/2}ε_L for all T ≥ 0 and all large L. Take the mean over T ∈ [0,S] and let S → ∞. By von Neumann's ergodic theorem the means of g_T converge to P_uδ_n, where P_u is the projection onto ker(H−u). So |⟨ψ_L,P_uδ_n⟩−ψ(n)| ≤ A^{1/2}ε_L < 1 for L large, and therefore P_uδ_n ≠ 0.

*(ii) For all u outside a countable set, u is not an eigenvalue of H for a.e. θ₁.* Write H^{(u)}\_{θ₁} for H. We have H^{(u)}\_{θ₁}−u = H^{(0)}\_{θ₁}−u1_{D^c}. Let u ≠ u′, χ, χ′ ∈ ℓ²(ℤ²), H^{(u)}\_{θ₁}χ = uχ and H^{(u′)}\_{θ₁}χ′ = u′χ′. Then u⟨1_{D^c}χ,χ′⟩ = ⟨H^{(0)}\_{θ₁}χ,χ′⟩ = ⟨χ,H^{(0)}\_{θ₁}χ′⟩ = u′⟨χ,1_{D^c}χ′⟩, so 1_{D^c}χ is orthogonal to 1_{D^c}χ′. Moreover, 1_{D^c}χ ≠ 0 if χ ≠ 0; otherwise the equation at the points next to D shows that |χ| is constant along D, which is impossible in ℓ². Now suppose that u is an eigenvalue of H^{(u)}\_{θ₁} for a set of θ₁ ∈ [0,1] of positive measure. Let P_u(θ₁) be the projection onto ker(H^{(u)}\_{θ₁}−u); it is measurable in θ₁, because it is the strong limit of the means of e^{−iT(H^{(u)}\_{θ₁}−u)}. There is n(u) ∈ ℤ² such that X_u(θ₁) := 1_{D^c}P_u(θ₁)δ_{n(u)} is different from 0 for a set of θ₁ of positive measure. The functions X_u that belong to different numbers u are nonzero and pairwise orthogonal in the separable space L²([0,1];ℓ²(ℤ²)). So there are only countably many such u. ∎

*What this shows.* For φ ≡ ½, that is k = 0, the proposition holds for every ω. By Fubini's theorem (24.7) is true for a.e. value of f(0) and a.e. (ω,θ₁), for every λ > 0. So in the case v(x+½) = −v(x) part (d) of Theorem 5 is false for φ ≡ ½, also for arbitrarily small interactions. A countable set of values has to be excluded: for the cosine, f = 0, φ ≡ ½, λ ≥ λ₁(c₀), ω ∈ DC(c₀) and a.e. θ₁ (24.1) is true (expand F(H) in the products of one-particle eigenfunctions and use (3.10)), and f(0) = 0 is an eigenvalue of infinite multiplicity (Remark (2) in 1.2). The proposition does not show that the spectrum is not pure point.

-----

## Changes against version 1

No theorem, proposition or lemma of version 1, no constant and no proof is changed. The example in Remark (2) of 1.2 and Subsection 24.6 are added in version 4.

Items 1 to 9 were made in version 2, items 10 to 13 in version 3, items 14 to 23 in version 4, item 24 after it.

*From the audit of Sections 13 to 19.*

1. 22.6 and a line after Lemma 14.1: credit to BK, Section 3 (Lemmas 3.1, 3.4, Corollary 3.5, Theorem 3.9), for a forerunner of Lemma 14.1(ii).
2. 22.5, item 7: Section 15 uses only Lemma 14.1(i); parts (ii), (iii) and Corollary 14.2 enter in Section 17.
3. After Definition 19.1: the definition makes sense for every ω ∈ ℝ.
4. Proposition 19.3, step (i) of the proof: the theorem quoted from 11.4 has the same proof on ℓ²(ℤ).
5. End of 17.1: "M₂ large" contains ⌈M₂^η⌉ ≥ M₁, as was said in 16.1.

*From the audit of Sections 1 to 8.*

6. (Q4): "for ℓ ≠ 0" in the lower bound for ‖2ρ−ℓω−deg B̃·ω‖\_𝕋, and a proof of the degree estimate e^{π|ℓ₀|h̃} ≤ √2‖B̃‖², because the printed proof of the source is short at this point. (The constant C in (Q4) has room for this.)
7. Remark (4) in 1.2, 1.4 and 12.3, item 3: the constants are enormous, and no realistic λ₀ is claimed.

*Other changes.*

8. 12.5, fifth item: the proof of 11.2 uses Lemmas 7.3 and 7.4 (i) also directly.
9. The heading of Section 0 and the references to two other texts of the repository ([P411], [P412]) are adapted to the published files; 12.4 names the present state of the notes on general potentials, and a paper of V. Chulaevsky on interacting fermions in potentials of another kind (arXiv:1402.6869v1) is added there.

*From the audit of Sections 20 to 24.*

10. 22.6 and a sentence in 13.2: credit to L. H. Eliasson (1997), and to H. Cao, Y. Shi and Z. Zhang (2026), for lower bounds for differences of the energies of two phases by the distance of the phases, and for the division by the distances. Versions 1 and 2 said that no such statement was found in the literature; for differences this was wrong.
11. 22.6: BK, Theorem 2.3, assumes that v has a bounded analytic extension to |Im z| ≤ 20; versions 1 and 2 said "analytic in a strip of width 20".
12. 23.9, item 5: M₁, λ₁ are needed for c₀ and for c₀/2.

*Another change in version 3.*

13. 12.3, item 2: the numerical observation does not decide the type of the spectrum near f(k) for φ ≡ ½+kω; the sentence says so now.

*From the audit of Sections 9 to 12 with the Appendix, and of Section 24 for the cosine.*

14. Necessity of the condition on θ₂−θ₁ (Section 0; Remark (2) in 1.2; 12.3, items 2 and 3; Remark (1) in 23.9; 24.1). Versions 1 to 3 said only that a condition is necessary for localization, and quoted [P412] for dynamical localization. Now it is said for which statements the condition is necessary. The example of eigenfunctions without exponential decay in Remark (2) and Subsection 24.6 with Proposition 24.4 and formula (24.7) are new; they replace the reference to [P412], Theorem 2(b). The sentences that rest on [P412], Theorem 1, are marked as conditional on it (Remarks (2) and (5) in 1.2; 12.3, item 2).
15. Section 0, first paragraph: for the cosine the theorem is true for almost every ω in an explicit set, not for every ω in it.
16. 12.4: two papers of V. Chulaevsky (2024 and 2026) are described. Versions 1 to 3 said that the first one could not be read.
17. 12.4: the paper of H. Cao, Y. Shi and Z. Zhang (2026), which was cited only in 22.6, is named as the nearest general result, with the reason why it does not apply. The numerical work of Frahm and Shepelyansky is mentioned.
18. 12.4: what is new for the cosine is stated with its hypotheses, and for the bounded solution in Remark (2) the sources are named.
19. Section 0, third paragraph: "in the exponent" is added.
20. 1.1: the power 2 in the definition of polynomially bounded functions plays no role.

*Other changes in version 4.*

21. 12.4: a later text of the author of [P411] is in the repository now; its file name is given, and what it proves.
22. Section 0, Remark (1) in 1.2, and 12.3, items 1 and 2: references to the two notes that continue this text.
23. The words "not peer-reviewed" are used throughout for texts that have not been reviewed by a journal.

*After version 4 (30 December 2026).*

24. Second paragraph of the head, and 12.3, item 1: references to the second proof, `INDEPENDENT-PROOF.md`.
25. Section 0, *Continuation*, and 12.3, item 2: what is proved in `NOTE-WINDOW.md` and `NOTE-EDGE.md`, which were written later.
