*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). The two audits `AUDIT-1.md` (Sections 1 to 5) and `AUDIT-2.md` (Sections 5.1 and 6 to 9, the appendix, and the quoted result (Q5)) are about this text; the sha256 of the original file is 9e9cdf0ed423cca54ed65cf491a31edeadee7c93c20a589bbb9ac5d82544eeaf. The paper `papers/p411-two-weakly-interacting-quasiperiodic-particles.pdf` contains this proof with more details; extensions to general analytic potentials are in `NOTE-GENERAL-POTENTIALS-2.md`, `NOTE-ANY-ACCELERATION.md` and `NOTE-ONE-EXCEPTIONAL-ENERGY.md`, localization at all energies for equal couplings and almost every pair of phases (item 2 under "Not settled" in Section 11) is proved in `NOTE-ALL-ENERGIES.md`, and the model with two different frequencies is treated in `NOTE-TWO-FREQUENCIES.md`. Only this heading and the list of corrections were added; the text from Section 0 on is unchanged. The proof is unrefereed and has not been checked by a human.*

**Corrections after the audits.** Both audits find the theorem and its proof correct as stated. The following remarks improve the wording. None of them changes a statement or a constant of the proof, except that item 2 makes one sentence of Section 11 correct.

1. *Section 0 and the first paragraph of Section 11.* The number ε₀ depends on λ₁, λ₂, ω, δ and also on C_int, that is, on the range of the interaction. Theorem 1 states this correctly. The null set of ω in Theorem 1 depends on θ and U. One null set works for all admissible δ at once: for every 𝗊 use the smallest δ ∈ (0,1] with sup|U| ≤ exp(−𝗊𝔡(δ)^{C₆}); for U = 0 use δ = 1, 1/2, 1/3, …
2. *Corollary 2, Section 8, Section 9.4 and Section 11: "outer measure" can be replaced by "measure".* The set Ω_𝗊 = {ω ∈ DC_*∩[0,1] : 𝗆(ω) ≤ 𝗊} is compact. The property in the definition of 𝗆 passes from 𝗊 to 𝗊+1, so Ω_𝗊 is the set of all ω ∈ [0,1] that have this property for 𝗊. DC(1/𝗊) is closed. For fixed M, U, δ, E, θ, n, e the function (t,ω) ↦ 𝒥_{M,γ_M}(n;H_{ω,θ+te,U},E) is continuous by (5.4). Hence by Fatou's lemma the measure in (7.1)_M and the number in (7.2)_M are lower semicontinuous functions of ω, so each of these inequalities holds on a closed set of ω, and the family of parameters does not depend on ω. With this remark the sentence "for all ω outside a set whose measure tends to 0" in Section 11 is proved.
3. *Couplings.* If negative couplings are used, the condition λ₁ = λ₂ has to be read as |λ₁| = |λ₂|.
4. *Remark (2) of Section 1.* Write "cf. BK, Remark 2.4(5)", because the phases are misprinted there. If λ₁ = λ₂, condition (1.1) implies sup|U| ≤ δ/e. So the energy u of this example always lies in the excluded set |E| < δ.
5. *Section 1.* H_{ω,θ,U}, DC_* and 𝗆(ω) are 1-periodic in ω, because n₁ and n₂ are integers. So it is enough to consider ω ∈ [0,1].
6. *(Q4)* is used only for κ ≤ 1/2. *(Q5):* BK define the degree as the number of polynomials times the maximal degree. With their definition only the absolute exponent C′ changes. `AUDIT-2.md`, Section 5, contains a proof of the count in Lemma 7.1 that does not use (Q5).
7. *Section 4.* Step 2: choose the covering intervals with centres in [−2−2λ,2+2λ]; R ≤ 1. Step 7: all discs stay in the half-disc |z−x₀| < 4, Im z > 0.
8. *Section 8.* Step 2 uses only (7.2)\_{M₀} and (7.1)_{M̃}. In Section 9.4 take the intervals I_l half-open.
9. *Section 11, item 1,* is too optimistic for a general analytic v: there the label formula (3.9) also changes, because several pairs of phases can belong to one energy. *Item 2:* whole diagonals of bad sites occur as well, not only antidiagonals.
10. *Credit.* Lemma 6.3 is a least-squares version of BK, Proposition 4.2 (which goes back to Bourgain, Goldstein and Schlag), and Lemma 6.2 is a version of BK, Proposition 10.1 (Bourgain's Cartan lemma for matrices). The paper of Chulaevsky named in Section 12 has been read since: it treats strong disorder, and there is no overlap.

---

# P411: localization for two weakly interacting quasi-periodic particles at fixed coupling

## 0. Verdict and summary

**Verdict: PARTIAL-CLAIM** (complete theorem for the first model, the almost Mathieu potential at every supercritical coupling; general analytic v stays open).

For v(x) = 2cos 2πx and every fixed λ > 1 a sufficiently small interaction U does not destroy Anderson localization of two particles: at all energies |E| ≥ δ if both particles have the same coupling, and at all energies if the couplings λ₁ ≠ λ₂ are different. Here U is any finite-range interaction u(n₁−n₂), or more generally any low-complexity potential in the sense of Bourgain–Kachkovskiy (BK), sup|U| ≤ ε₀, and ε₀ > 0 depends on λ₁, λ₂, ω, δ. The statement holds for every (θ₁,θ₂) and a.e. Diophantine ω with ε₀(ω) ≥ sup|U|; hence also for a.e. such ω and a.e. (θ₁,θ₂). No largeness of λ is used.

The new ingredient is Proposition 4.1: the curve {(x,y) ∈ Σ₁×Σ₂ : x+y = E}, written in the coordinates given by the two integrated densities of states, is not exponentially close to a straight segment on a set of not too small measure. It replaces the only place where BK need λ large in an essential way. The rest is a multi-scale analysis of BK type, rewritten (least-squares form of "good" sites, short proofs of the Cartan-type and Wegner-type lemmas) so that it works with an arbitrarily small Lyapunov exponent.

## 1. Model and theorem

**Notation.** ‖x‖_𝕋 is the distance of x ∈ R to Z; ‖·‖ is the norm of ℓ²; |n| = max(|n₁|,|n₂|) on Z²; Q_M(x) = {y ∈ Z² : |y−x| ≤ M}; δ_x is the unit vector at the site x; D(z,r) is the open disc in C; |A| is Lebesgue measure (outer measure if A is not known to be measurable).

**Operators.** For λ > 0 let h_λ(x) act on ℓ²(Z) by (h_λ(x)φ)(n) = φ(n+1)+φ(n−1)+2λcos2π(x+nω)φ(n). For λ₁,λ₂ > 1, θ = (θ₁,θ₂) ∈ R² and bounded U: Z² → R let

  H = H_{ω,θ,U} = h_{λ₁}(θ₁)⊗1 + 1⊗h_{λ₂}(θ₂) + U on ℓ²(Z²),

that is (Hψ)(n) = Σ_{|m₁−n₁|+|m₂−n₂|=1} ψ(m) + [2λ₁cos2π(θ₁+n₁ω) + 2λ₂cos2π(θ₂+n₂ω) + U(n)]ψ(n). The model of the question with v = 2cos2π(·) is λ₁ = λ₂ = λ. Negative couplings are included (replace θ_i by θ_i+1/2).

**Interactions.** U ∈ 𝒰(C_int) means: for every M ≥ 1 there are at most (2M+1)^{C_int} different functions among the restrictions of U(n+·), n ∈ Z², to Q_M(0) (BK, Definition 2.1). This contains all U(n) = u(n₁−n₂) with u of finite support, all U of finite support, all periodic U.

**Frequencies.** DC(c) = {ω : ‖kω‖\_𝕋 ≥ c|k|^{−1.01} for all k ≠ 0}, DC_\* = ∪_{c>0} DC(c); DC_\* has full measure.

**Energies.** E_max = 2λ₁+2λ₂+5, so ‖H‖ ≤ E_max if sup|U| ≤ 1. For 0 < δ ≤ 1:
- if λ₁ = λ₂: 𝓔_δ = {E : δ ≤ |E| ≤ E_max} and 𝔡(δ) = 1+log(1/δ);
- if λ₁ ≠ λ₂: 𝓔_δ = [−E_max,E_max] and 𝔡(δ) = 1.

**Theorem 1.** Let λ₁,λ₂ > 1 and C_int ≥ 1. There are a constant C₆ depending only on C_int and a function 𝗆: DC_* → {1,2,3,…} depending only on λ₁,λ₂,C_int with the following property. Let θ ∈ R², U ∈ 𝒰(C_int), δ ∈ (0,1]. Then for Lebesgue-a.e. ω ∈ DC_* satisfying

  sup|U| ≤ exp(−𝗆(ω)·𝔡(δ)^{C₆})  (1.1)

we have:
(a) the spectrum of H_{ω,θ,U} in 𝓔_δ is pure point (the range of the spectral projection χ_{𝓔_δ}(H) is spanned by eigenvectors);
(b) every ψ ≢ 0 with Hψ = Eψ, E ∈ 𝓔_δ, sup_n|ψ(n)|(1+|n|)^{−2} < ∞, satisfies |ψ(n)| ≤ C_ψe^{−c|n|} with c = c(λ₁,λ₂) > 0. In particular all eigenfunctions with eigenvalue in 𝓔_δ decay exponentially.

So, with ε₀(ω,δ) := exp(−𝗆(ω)𝔡(δ)^{C₆}):
- **λ₁ = λ₂:** Anderson localization at all energies |E| ≥ δ if sup|U| ≤ ε₀(ω,δ). The excluded set is a neighbourhood of the single energy 0, and it may shrink with U: δ = exp(1−(log(1/sup|U|)/𝗆(ω))^{1/C₆}) → 0 as sup|U| → 0.
- **λ₁ ≠ λ₂:** Anderson localization at all energies if sup|U| ≤ ε₀(ω) = e^{−𝗆(ω)}.

**Corollary 2 (a.e. phase).** Let λ₁,λ₂,C_int,C₆,𝗆 be as in Theorem 1, U ∈ 𝒰(C_int), δ ∈ (0,1]. For a.e. ω ∈ DC_* with (1.1), the conclusions (a), (b) hold for a.e. θ ∈ [0,1]². Consequently, for every η > 0 there is ε_η = ε_η(λ₁,λ₂,C_int,δ) > 0 such that for every U ∈ 𝒰(C_int) with sup|U| ≤ ε_η there is a set of ω ∈ [0,1] of outer measure ≥ 1−η for each of which (a), (b) hold for a.e. θ.

**Remarks.** (1) The null set of ω in Theorem 1 depends on θ and U. (2) For λ₁ = λ₂ something has to be excluded near E = 0 in a statement about every θ: if θ₂ = θ₁+1/2 and U(n) = u for n₁ = n₂, U(n) = 0 otherwise, then ψ(n) = (−1)^{n₁} for n₁ = n₂, ψ(n) = 0 otherwise, solves Hψ = uψ (BK, Remark 2.4(5) for u = 0). (3) ε₀(ω) is not claimed to depend on ω only through its Diophantine constant.

**Constants.** C, c, C₁, … are positive constants that depend only on λ₁,λ₂,ω, and from Section 7 on also on C_int. They never depend on δ, E, θ, U or on scales. "M large" means M ≥ C. log is the natural logarithm.

## 2. Results that are quoted

I read each of these in the arXiv version named here. For h_λ and irrational ω let 𝒩 = 𝒩_λ be the integrated density of states, 𝒩(E) = ∫₀¹⟨δ₀,χ_{(−∞,E]}(h_λ(x))δ₀⟩dx, and L the Lyapunov exponent.

- **(Q1)** A. Avila, S. Jitomirskaya, *The Ten Martini Problem*, arXiv:math/0503363v1 (17 Mar 2005), Section 2.2. For ω irrational: 𝒩 is continuous and nondecreasing; the spectrum Σ = Σ_λ of h_λ(x) does not depend on x, Σ = {E : 𝒩 is not constant in a neighbourhood of E} ⊂ [−2−2λ,2+2λ]; Thouless formula L(E) = ∫log|E−s|d𝒩(s) (their (2.13)); Theorem 2.1 (from Bourgain–Jitomirskaya, Corollary 2): L(E) = max{0,log λ} for E ∈ Σ.
- **(Q2)** A. Avila, S. Jitomirskaya, *Almost localization and almost reducibility*, arXiv:0805.1761v1 (12 May 2008), Theorem 1.2: for ω Diophantine and λ ≠ −1,0,1, 𝒩 is 1/2-Hölder continuous.
- **(Q3)** M. Leguil, J. You, Z. Zhao, Q. Zhou, *Asymptotics of spectral gaps of quasi-periodic Schrödinger operators*, arXiv:1712.04700v1 (13 Dec 2017). Section 1 (gap labelling, Johnson–Moser): on each bounded gap (bounded component of R∖Σ) 𝒩 ≡ kω mod 1 for a unique k. Theorem 1.1: if ω is Diophantine, λ > 1, 0 < ξ < 1, the gap G_k with label k ≠ 0 has length |G_k| ≤ C(λ,ω,ξ)λ^{−ξ|k|}.
- **(Q4)** L. Ge, J. You, Q. Zhou, *Exponential dynamical localization: criterion and applications*, arXiv:1901.04258v2 (14 Jun 2019), Definition 1.1 and Proposition 6.2. Let ω be Diophantine with exponent τ, λ > 1, ε > 0, h₁ = (2π)^{−1}log λ−ε, γ = 2π(h₁−ε/96). There is C₅ = C₅(λ,ω,ε) (τ is fixed) such that: if ρ(E) = x and ‖2x−mω‖_𝕋 ≥ κ(1+|m|)^{−τ} for all m ∈ Z, where ρ is the rotation number, with values in [0,1/2], of the dual (subcritical) almost Mathieu cocycle at energy E, then λE is an eigenvalue of h_λ(x) with a normalized eigenfunction φ such that for some |ℓ| ≤ C₅|log κ|⁴

  |φ(n)| ≤ C₅|log κ|^{4τ}κ^{−ε/(10h₁)}(e^{−γ|n|}+min{1,C₅|ℓ|^τe^{−γ|ℓ|}/κ}e^{−γ|n+ℓ|}) for all n.

  In the proof of their Theorem 7.1: ρ is nonincreasing, and for every such x ∈ [0,1/2] there is exactly one E = E(x) with ρ(E) = x.
- **(Q5)** J. Bourgain, I. Kachkovskiy (BK), *Anderson localization for two interacting quasiperiodic particles*, arXiv:1811.09692v2 (24 Dec 2018), Theorem 5.1 and Remark 5.2. Let ‖kω‖\_𝕋 ≥ c|k|^{−1−δ₀} for 1 ≤ |k| ≤ L, and let 𝒜 ⊂ [0,1]² be closed and semialgebraic such that every segment contained in 𝒜 is shorter than min_{1≤|k|≤2L}‖kω‖_𝕋. Then

  #{(k₁,k₂) ∈ Z² : |k_i| ≤ L, ({k₁ω},{k₂ω}) ∈ 𝒜} ≤ (deg 𝒜)^{C′}C(1+c^{−10})L^{3/4+3δ₀},

  with absolute constants C, C′. Here deg 𝒜 is the sum of the degrees of the polynomials in a description of 𝒜 by polynomial inequalities. (The appendix comments on one step of their proof.)

Everything else is proved below.

## 3. One particle

Fix ω ∈ DC_* and λ ∈ {λ₁,λ₂}; h = h_λ, and 𝒩,Σ,L belong to it. Put τ = 1.01, λ_min = min(λ₁,λ₂), γ₁ = ¼log λ_min, γ₂ = ½log λ_min, γ₃ = γ₂/100.

**3.1 Density of states and gaps.** By (Q2) |𝒩(E)−𝒩(E′)| ≤ C|E−E′|^{1/2} on R; in particular d𝒩 has no atoms. The function 𝒩 is strictly increasing across every point of Σ, so each k ≠ 0 labels at most one bounded gap G_k; on it 𝒩 = {kω} (fractional part), and by (Q3) with ξ = 1/2

  |G_k| ≤ Ce^{−2γ₁|k|}.  (3.1)

The two unbounded components of R∖Σ, on which 𝒩 = 0 and 𝒩 = 1, are called gaps of order 0; G_k has order |k|. Two different gaps of order ≤ k₀ (k₀ ≥ 1) have values of 𝒩 that differ by at least c k₀^{−τ}. (3.2)
[For labels k ≠ k′ the difference is ≡ (k−k′)ω or ≡ kω mod 1; for the two unbounded components it is 1.]
With the unitary (Wφ)(n) = (−1)^nφ(n) one has Wh(x)W = −h(x+1/2); so d𝒩 is symmetric about 0, and

  ∫d𝒩 = 1, ∫s d𝒩(s) = 0, ∫s²d𝒩(s) = ∫₀¹⟨δ₀,h(x)²δ₀⟩dx = 2+2λ².  (3.3)

**3.2 The function w.** For Im z > 0 let w(z) = ∫log(z−s)d𝒩(s), 0 < arg < π. Then w is holomorphic, w′(z) = ∫d𝒩(s)/(z−s), and w extends to {Im z ≥ 0} as a locally 1/2-Hölder function. Indeed let a = |z−z′| ≤ 1/2. The part |s−z| > 2a of ∫(log(z−s)−log(z′−s))d𝒩(s) is at most ∫_{|s−z|>2a}2a|s−z|^{−1}d𝒩(s) ≤ Ca^{1/2} (dyadic decomposition and 3.1). For |s−z| ≤ 2a use |arg| ≤ π and |log(|z−s|/4a)|+|log(|z′−s|/4a)|; since 𝒩 is 1/2-Hölder this part is also ≤ Ca^{1/2}. For real x, by the Thouless formula,

  w(x) = L(x)+iπ(1−𝒩(x)).  (3.4)

Put l(x) = L(x)−log λ. By (Q1) l = 0 on Σ. As l is 1/2-Hölder and vanishes at the ends of each gap,

  |l| ≤ C|G_k|^{1/2} on G_k (k ≠ 0), |l(x)| ≤ C dist(x,Σ)^{1/2} if dist(x,Σ) ≤ 1.  (3.5)

**3.3 Eigenfunctions.** For 0 < κ ≤ 1/2 let DC_ω(κ) = {x ∈ R : ‖2x−mω‖_𝕋 ≥ κ(1+|m|)^{−τ} for all m ∈ Z}. This set is invariant under x → x+1 and x → −x, and

  x ∈ DC_ω(κ) ⇒ x+aω ∈ DC_ω(κ(1+2|a|)^{−τ}); |[0,1]∖DC_ω(κ)| ≤ Cκ.  (3.6)

[‖2x+2aω−mω‖_𝕋 ≥ κ(1+|m−2a|)^{−τ} and 1+|m−2a| ≤ (1+|m|)(1+2|a|); the measure is ≤ Σ_m2κ(1+|m|)^{−τ}.]

Let x ∈ DC_ω(κ), and let x̄ = ‖x‖_𝕋 ∈ [0,1/2], x ≡ ±x̄. Apply (Q4) at x̄ with ε = (log λ)/100 and put ℰ(x) = λE(x̄). Then γ ≥ γ₂ and ε/(10h₁) ≤ 1/10, and since e^{−γ|ℓ|}e^{−γ|n+ℓ|} ≤ e^{−γ|n|} and |ℓ| ≤ C|log κ|⁴, we get a normalized eigenfunction of h(x̄) with eigenvalue ℰ(x). It can be taken real (eigenvalues of h(x̄) are simple). As h(−x̄) is the reflection of h(x̄), this gives for all x ∈ DC_ω(κ) a real normalized Ψ_x ∈ ℓ²(Z) with

  h(x)Ψ_x = ℰ(x)Ψ_x, ℰ(x) ∈ Σ, |Ψ_x(n)| ≤ C₁κ^{−2}e^{−γ₂|n|} (n ∈ Z).  (3.7)

ℰ is even and 1-periodic, and strictly decreasing on its domain in [0,1/2]: if x < x′ there, then ρ(E(x)) < ρ(E(x′)), so E(x) > E(x′).

Let 𝒟 = ∪_{κ>0}DC_ω(κ); it is invariant under x → x+ω and has full measure. For x ∈ 𝒟, a ∈ Z put ψ_a^x(n) = Ψ_{x+aω}(n−a). Then h(x)ψ_a^x = ℰ(x+aω)ψ_a^x. For a ≠ b we have ℰ(x+aω) ≠ ℰ(x+bω), since otherwise x+aω ≡ ±(x+bω) mod 1, i.e. (a−b)ω ≡ 0 or 2x ≡ −(a+b)ω, which is excluded. So {ψ_a^x}\_a is orthonormal. By Bessel Σ_a|ψ_a^x(p)|² ≤ 1 for each p ∈ Z, while ∫₀¹Σ_a|ψ_a^x(p)|²dx = Σ_a∫₀¹|Ψ_{x+aω}(p−a)|²dx = ∫₀¹Σ_a|Ψ_x(p−a)|²dx = 1. Hence there is a set 𝒟′ ⊂ 𝒟 of full measure with

  {ψ_a^x}_{a∈Z} is an orthonormal basis of ℓ²(Z) for x ∈ 𝒟′.  (3.8)

[Measurability: |Ψ_x(n)|² = lim_{T→∞}T^{−1}∫₀^T⟨δ_n,e^{−it(h(x)−ℰ(x))}δ_n⟩dt, and ℰ is monotone on 𝒟∩[0,1/2].]

**3.4 Labels.** 𝒩(e) = ∫₀¹Σ_a|ψ_a^x(0)|²1[ℰ(x+aω) ≤ e]dx = Σ_a∫₀¹|Ψ_x(−a)|²1[ℰ(x) ≤ e]dx = |{x ∈ [0,1) : ℰ(x) ≤ e}|. Since ℰ is even, periodic and strictly decreasing on 𝒟∩[0,1/2],

  𝒩(ℰ(x)) = 1−2‖x‖_𝕋 for all x ∈ 𝒟.  (3.9)

**3.5 A count.** For κ ≥ 1 and every interval J ⊂ [0,1]: #{k ∈ Z : κ < |k| ≤ 2κ, {kω} ∈ J} ≤ C(κ|J|+κ^{1/101}). (3.10)
Proof. Let q ≤ κ < q⁺ be consecutive denominators of convergents of ω. From c q^{−τ} ≤ ‖qω‖_𝕋 < 1/q⁺ we get q ≥ (cκ)^{1/τ}. If p/q is the convergent, then |ω−p/q| < q^{−2}; so for q consecutive integers k the points kω lie within 1/q of q different points of a translate of q^{−1}Z mod 1, and at most q|J|+3 of them lie in J. The set κ < |k| ≤ 2κ is covered by 2κ/q+4 blocks of q consecutive integers; (2κ/q+4)(q|J|+3) ≤ 6κ|J|+6κ/q+12, and κ/q ≤ Cκ^{1−1/τ} = Cκ^{1/101}. ∎

## 4. The energy curve is not flat in the coordinates (𝒩₁,𝒩₂)

Let (𝒩,Σ,λ) and (𝒩̃,Σ̃,λ̃) belong to the two particles, in either order. (Quantities of the second one carry a tilde.) Put 𝔢(E) = min(1,|E|) if λ₁ = λ₂ and 𝔢(E) = 1 if λ₁ ≠ λ₂.

**Proposition 4.1.** Let |E| ≤ E_max, 𝔢(E) > 0, μ ∈ [−1,1], β ∈ R, 0 < p ≤ 1/2, 0 < ε ≤ 1/2, and

  X = {x ∈ Σ : dist(E−x,Σ̃) ≤ ε, |𝒩̃(E−x)−β−μ𝒩(x)| ≤ ε}.

If d𝒩(X) ≥ p, then log(1/ε) ≤ C(1+log(1/𝔢(E)))²(log(1/p))^{36}.

**Proof.** Put A = log(1/ε) (we may assume A ≥ e), 𝓛 = log(1/p)+log A ≥ 1, and with a large constant C₂

  k₁ = ⌈C₂𝓛²⌉, R = C₂^{−3}𝓛^{−5}, n = ⌈A/(2γ₁)⌉.

C₂ is fixed in Step 6; constants C, c do not depend on C₂ unless this is said. We show

  A ≤ C(C₂)(1+log(1/𝔢(E)))𝓛^{36}.  (4.1)

This implies the claim: if log A ≤ log(1/p), then 𝓛 ≤ 2log(1/p); otherwise A ≤ C(1+log(1/𝔢))(2log A)^{36} ≤ C(1+log(1/𝔢))A^{1/2}, so A ≤ C(1+log(1/𝔢))², and log(1/p) ≥ log 2. We may assume A ≥ C₃𝓛² with C₃ large depending on C₂, because otherwise (4.1) holds. In particular n ≥ 4k₁.

*Step 1 (a holomorphic function that is small on X).* X ≠ ∅ gives |β| ≤ 3. Let w, l be as in 3.2, w̃, l̃ the same for the other particle, and for Im z > 0

  w₂(z) = conj(w̃(E−z̄)); on R: w₂(x) = L̃(E−x)−iπ(1−𝒩̃(E−x)).

w₂ is holomorphic and locally 1/2-Hölder up to R. Let G = w₂+μw−[log λ̃+μlog λ−iπ(1−β)+iπμ]. By (3.4), on R:

  Re G(x) = l̃(E−x)+μl(x), Im G(x) = π(𝒩̃(E−x)−β−μ𝒩(x)).

So |G| ≤ Cε^{1/2} on X, by (3.5) and l = 0 on Σ.

*Step 2 (localization).* Let ν = d𝒩. Cover [−2−2λ,2+2λ] by C/R intervals of length R/8. For one of them, [x₀−R/16,x₀+R/16], the compact set X₀ = X∩[x₀−R/16,x₀+R/16] has ν(X₀) ≥ cRp. Let I₀ = (x₀−2R,x₀+2R).

There are two families of gaps: the gaps G_k of Σ, and the sets E−G̃_k, where G̃_k are the gaps of Σ̃. *At most one gap of order ≤ 4k₁ of each family meets I₀.* Indeed 𝒩 (and x ↦ 𝒩̃(E−x)) varies by at most CR^{1/2} on I₀, whereas by (3.2) the values on two different gaps of order ≤ 4k₁ differ by ≥ ck₁^{−τ}; and R^{1/2} = C₂^{−3/2}𝓛^{−5/2} is much smaller than k₁^{−1.01} ≥ c(C₂𝓛²)^{−1.01} if C₂ is large. Let 𝔫′ be the value of 𝒩 on this gap G′ of the first family, and 𝔫″ the value of 𝒩̃ on G̃″, where E−G̃″ is this gap of the second family. If there is no such gap put 𝔫′ = 1/2, resp. 𝔫″ = 1/2 (and G′ = ∅, resp. G̃″ = ∅).

*Step 3 (reflection).* On {Im z ≥ 0} let

  v = w−log λ−iπ(1−𝔫′), v₂ = w₂−log λ̃+iπ(1−𝔫″),

so on R: v(x) = l(x)+iπ(𝔫′−𝒩(x)), v₂(x) = l̃(E−x)+iπ(𝒩̃(E−x)−𝔫″). For Im z < 0 put v(z) = −conj(v(z̄)), v₂(z) = −conj(v₂(z̄)). On Σ the function v is purely imaginary, so v is continuous across Σ. On G′ it is real, so v changes sign there and v² is continuous across G′. On another gap G_k the boundary values are ±l+iπ(𝔫′−𝒩), so v² has the jump (value from above minus value from below) 4πi(𝔫′−𝒩(x))l(x). In the same way v₂² is continuous across R except on the sets E−G̃_k with G̃_k ≠ G̃″, where the jump is 4πi(𝒩̃(E−x)−𝔫″)l̃(E−x).

A computation gives G = v₂+μv+c′ with c′ = iπ(𝔫″−β−μ𝔫′), |c′| ≤ 5π. Let

  Π = ∏_{ς,ς′=±1}(ςv₂+ς′μv+c′) = c′⁴−2c′²(v₂²+μ²v²)+(v₂²−μ²v²)².

So Π is a polynomial in v² and v₂². Its boundary value from above satisfies |Π(x+i0)| ≤ C|G(x)| ≤ Ce^{−A/2} for x ∈ X.

*Step 4 (removal of the short gaps).* For a gap G_k with |k| > n let j_k be the jump of v² on G_k, extended by 0. By (3.5) j_k is 1/2-Hölder on R with a uniform constant and |j_k| ≤ C|G_k|^{1/2}. Hence g_k(z) = (2πi)^{−1}∫j_k(s)(s−z)^{−1}ds, z ∉ R, is continuous up to R from both sides, has the jump j_k, and |g_k| ≤ C|G_k|^{1/2}. [Bound: let h′ = |G_k|, x = Re z. If dist(x,G_k) ≥ h′ it is clear. Otherwise write ∫_{|s−x|≤3h′}(j_k(s)−j_k(x))(s−z)^{−1}ds+j_k(x)∫_{|s−x|≤3h′}(s−z)^{−1}ds; the last integral has modulus ≤ π.] By (3.1) Σ_{|k|>n}|g_k| ≤ Ce^{−γ₁n} ≤ Ce^{−A/2}. Let V = v²−Σ_{|k|>n}g_k, and let V₂ be v₂² minus the analogous sum for the gaps E−G̃_k, |k| > n. Put

  Π_n = c′⁴−2c′²(V₂+μ²V)+(V₂−μ²V)².

The gaps G′, G̃″ have order ≤ 4k₁ ≤ n. In D(x₀,R)∖R the functions V, V₂ are holomorphic, and their boundary values from above and from below agree at all points of I₀ that are in no gap of order in (4k₁,n] of the two families; the sums converge uniformly. So V, V₂, Π_n extend holomorphically to D(x₀,R) minus the closures of the finitely many gaps of order in (4k₁,n] that meet I₀. Moreover, with a constant B:

  |Π|, |Π_n| ≤ B and |Π−Π_n| ≤ Ce^{−A/2} on D(x₀,R)∖R; |Π_n(x)| ≤ Be^{−A/2} at the points x ∈ X₀ that are in none of these closures.  (4.2)

*Step 5 (barrier).* Let s number the gaps of order k_s ∈ (4k₁,n] of both families that meet I₀, y_s the midpoint of the gap, and η_s = e^{−γ₁k_s}. By (3.1) and since k₁ is large, the closure of the gap lies in the open disc D(y_s,η_s), and η_s ≤ R/100. Let

  Ω = D(x₀,R)∖(X₀∪∪_s closure of D(y_s,η_s)).

Then u = log(|Π_n|/B) ≤ 0 is subharmonic in Ω. Let ν₀ = ν|_{X₀}/ν(X₀), P(z) = ∫log|z−t|^{−1}dν₀(t). As ν₀(I) ≤ C|I|^{1/2}/ν(X₀) for intervals I, P is continuous on C and P ≤ Λ := 2log(1/ν(X₀))+C. Put

  p_s(z) = log(8R/|z−y_s|)/log(8R/η_s), Φ = P−log(16/(15R))−ΛΣ_sp_s.

Φ is harmonic in Ω. In D(x₀,R) all p_s > 0, because |z−y_s| ≤ 4R. On the boundary of Ω:
- if |z−x₀| = R, then |z−t| ≥ 15R/16 on X₀, so Φ ≤ 0;
- if z lies in the closure of some D(y_s,η_s), then p_s(z) ≥ 1 and Φ ≤ P−Λ ≤ 0;
- at the other points of X₀, Φ ≤ Λ, and limsup u ≤ −A/2 by (4.2).

So limsup(u+(A/(2Λ))Φ) ≤ 0 at every boundary point, and by the maximum principle

  log(|Π_n|/B) ≤ −(A/(2Λ))Φ in Ω.  (4.3)

*Step 6 (Π is small above X₀).* Let D₁ = D(x₀+iR/8,R/64). For z ∈ D₁, t ∈ X₀ we have |z−t| ≤ 13R/64, so P−log(16/(15R)) ≥ log(64·15/(13·16)) > 1.5. Next |z−y_s| ≥ 7R/64, and log(8R/η_s) ≥ γ₁k_s/2 because log(1/R) = 3log C₂+5log𝓛 ≤ γ₁k₁ for C₂ large; so p_s(z) ≤ 10/(γ₁k_s). The labels of the gaps that meet I₀ satisfy {kω} ∈ 𝒩(I₀), resp. {kω} ∈ 𝒩̃(E−I₀), intervals of length ≤ CR^{1/2}. By (3.10) on the dyadic blocks from 4k₁ to n,

  Σ_s1/k_s ≤ C(R^{1/2}log n+k₁^{−100/101}).

Here log n ≤ C𝓛, Λ ≤ 2log(1/(cRp))+C ≤ C(1+log C₂)𝓛. Hence ΛΣ_sp_s ≤ C(1+log C₂)𝓛(C₂^{−3/2}𝓛^{−3/2}+C₂^{−100/101}𝓛^{−200/101}) ≤ 1/2 on D₁ if C₂ is large enough. Now C₂ is fixed, and constants may depend on it. Thus Φ ≥ 1 on D₁, D₁ ⊂ Ω, and by (4.3), (4.2)

  |Π| ≤ Be^{−A/(2Λ)}+Ce^{−A/2} ≤ Ce^{−cA/𝓛} on D₁.

*Step 7 (one factor is small high above the axis).* At each point of D₁ one of the four factors of Π is ≤ Ce^{−cA/(4𝓛)}. So for one choice of signs Q = ςv₂+ς′μv+c′ satisfies |Q| ≤ Ce^{−cA/𝓛} on a subset of D₁ of area ≥ |D₁|/4. Q is holomorphic in the whole upper half-plane, and |Q| ≤ B₁ for |z−x₀| < 4, Im z > 0. There 𝒱 = log(B₁/|Q|) ≥ 0 is superharmonic (or Q ≡ 0, which Step 8 excludes). For z ∈ D₁ the disc D(z,R/32) contains D₁ and lies in the upper half-plane, so 𝒱(z) ≥ (1/4)·(mean of 𝒱 over D₁) ≥ cA/𝓛; here A/𝓛 ≥ C₃𝓛 is large.

Let D^{(j)} = D(x₀+i2^jR/8,2^jR/64), so D^{(0)} = D₁, and let J be such that Y = 2^JR/8 ∈ [1,2). If z ∈ D^{(j+1)}, then the disc of centre z and radius 11·2^jR/64 contains D^{(j)} and lies in the upper half-plane (Im z ≥ 14·2^jR/64); hence inf_{D^{(j+1)}}𝒱 ≥ 121^{−1}inf_{D^{(j)}}𝒱. As 121^{−J} ≥ cR⁷ (log₂121 < 7), we get

  |Q| ≤ B₁exp(−cR⁷A/𝓛) on D(x₀+iY,Y/8), Y ∈ [1,2).  (4.4)

*Step 8 (Q is not small there).* Let m(z) = ∫d𝒩(s)/(z−s), m̃ the same for 𝒩̃. Since d𝒩̃ is symmetric, w₂′(z) = ∫d𝒩̃(s)/(z−E+s) = m̃(z−E). So Q′(z) = ςm̃(z−E)+ς′μm(z), and it is enough to show

  sup{|Q′(z)| : |z−x₀−iY| < 1/16} ≥ c𝔢(E),  (4.5)

because then sup{|Q(z)| : |z−x₀−iY| < 1/8} ≥ c𝔢(E)/16 by Cauchy's estimate, and (4.4) gives R⁷A/𝓛 ≤ C(1+log(1/𝔢(E))), which is (4.1).

By (3.3), near ∞: m(z) = z^{−1}+(2+2λ²)z^{−3}+O(|z|^{−5}) and m̃(z−E) = z^{−1}+Ez^{−2}+(E²+2+2λ̃²)z^{−3}+O(|z|^{−4}).

If λ₁ ≠ λ₂: suppose Q′ = 0 on an open subset of the upper half-plane. Then Q′ ≡ 0 there and near ∞, so ς+ς′μ = 0, then E = 0, then 2+2λ̃² = 2+2λ², a contradiction. So the supremum in (4.5) is positive for all values of (E,μ,ς,ς′,x₀,Y) in the compact set |E| ≤ E_max, |μ| ≤ 1, |x₀| ≤ 2+2λ, 1 ≤ Y ≤ 2; it is a continuous function of these parameters, so it is ≥ c.

If λ₁ = λ₂: m̃ = m, and with μ′ = ςς′μ and m_E(z) = (m(z−E)−m(z))/E (m₀ = −m′) we have ςQ′ = (1+μ′)m+E·m_E. For real (α₁,α₂) ≠ 0 the function α₁m+α₂m_E is not ≡ 0, because its expansion at ∞ starts with α₁z^{−1}+α₂z^{−2}. It is continuous in (α₁,α₂,E,z). By compactness sup{|α₁m+α₂m_E| : |z−x₀−iY| < 1/16} ≥ c·max(|α₁|,|α₂|) for |E| ≤ E_max, |x₀| ≤ 2+2λ, 1 ≤ Y ≤ 2. So the supremum in (4.5) is ≥ c|E|. ∎

## 5. Good sites; large deviations without interaction

**5.1 Definitions.** Let b = 0.95, ϖ = 1/960, γ_M = ½γ₃(1+M^{−ϖ}) ∈ (γ₃/2,γ₃]. Let H = Δ+V be a real operator on ℓ²(Z²) (Δ = sum over the four neighbours, V a bounded potential), E ∈ R, x ∈ Z². Put

  𝒥_{M,γ}(x;H,E) = min{‖(H−E)g−δ_x‖²+e^{−2γM−2M^b}‖g‖² : g real, supp g ⊂ Q_M(x)}.

For (H,E) the site x is called
- *M-good* if 𝒥_{M,γ_M}(x;H,E) ≤ e^{−2γ_MM}; *fairly M-good* if 𝒥_{M,γ_M}(x;H,E) ≤ 2e^{−2γ_MM};
- *weakly M-good* if there is a real g with supp g ⊂ Q_M(x), ‖(H−E)g−δ_x‖ ≤ 2e^{−γ_MM}, ‖g‖ ≤ 2e^{M^b}.

Only V on Q_M(x) matters. The following facts are immediate.

(5.1) M-good ⇒ fairly M-good. If x is fairly M-good for (H,E) and sup_{Q_M(x)}|V−V′|+|E−E′| ≤ ¼e^{−γ_MM−M^b}, then x is weakly M-good for (Δ+V′,E′). [The minimizer g has ‖(H−E)g−δ_x‖ ≤ √2e^{−γ_MM}, ‖g‖ ≤ √2e^{M^b}.]

(5.2) If x is weakly M-good for (H,E) and (H−E)ψ = 0 at all points of Q_M(x), then |ψ(x)| ≤ 2(2M+3)e^{−γ_MM}max_{Q_{M+1}(x)}|ψ|. [ψ(x) = ⟨δ_x−(H−E)g,ψ⟩+⟨g,(H−E)ψ⟩, the last term is 0, and δ_x−(H−E)g is supported in Q_{M+1}(x).]

(5.3) 𝒥_{M,γ}(n;H_{ω,θ,U},E) = 𝒥_{M,γ}(0;H_{ω,θ+nω,U(n+·)},E), where θ+nω = (θ₁+n₁ω,θ₂+n₂ω).

(5.4) Let T be the restriction of H−E to functions supported in Q_M(x) and κ₀² = e^{−2γM−2M^b}. Then 𝒥_{M,γ}(x;H,E) = det[[1,δ_x^⊤T],[T^⊤δ_x,T^⊤T+κ₀²]]/det(T^⊤T+κ₀²) (Schur complement). Numerator and denominator are polynomials of degree ≤ 2(2M+1)² in the numbers V(y)−E, y ∈ Q_M(x); the denominator is positive.

**Proposition 5.1.** Let σ₀ = b/72. There is a constant M_* such that for all δ ∈ (0,1], M ≥ M_*𝔡(δ)⁵, E ∈ 𝓔_{δ/2}, θ ∈ R² and e ∈ R² with ¼ ≤ max(|e₁|,|e₂|) ≤ 4:

  |{t ∈ [0,1] : 𝒥_{M,γ₃}(0;H_{ω,θ+te,0},E) > ¼e^{−2γ₃M}}| ≤ e^{−M^{σ₀}}.

**Proof.** Suppose that this set T_bad has measure > p₀ = e^{−M^{σ₀}}. The statement is symmetric in the two particles, so let |e₁| ≥ |e₂|, hence ¼ ≤ |e₁| ≤ 4. Let κ = e^{−6γ₃M}, and let ℰ_i, Ψ^{(i)}, 𝒟_i′ be the objects of 3.3 for λ_i. By (3.6) the set T′ of all t ∈ T_bad with x := θ₁+te₁ ∈ DC_ω(κ)∩𝒟₁′ has measure ≥ p₀/2. For t ∈ T′ choose y′ = y′(t) ∈ DC_ω(κ)∩𝒟₂′ with |y′−(θ₂+te₂)| ≤ Cκ (possible by (3.6)). Let ψ_a, ℰ_a = ℰ₁(x+aω) be the eigenfunctions and eigenvalues (3.8) of h_{λ₁}(x), and φ_c, ℰ′\_c = ℰ₂(y′+cω) those of h_{λ₂}(y′). By (3.6), (3.7)

  |ψ_a(n)|+|φ_a(n)| ≤ Cκ^{−2}(1+|a|)^{2τ}e^{−γ₂|n−a|}.  (5.5)

*Claim: for every t ∈ T′ there are |a|,|c| ≤ M/4 with |ℰ_a+ℰ′\_c−E| < e^{−M^b/2}.* Suppose not. Let χ = 1_{[−M,M]} on Z, H′ = h_{λ₁}(x)⊗1+1⊗h_{λ₂}(y′), and

  g = Σ_{|a|,|c|≤M/4}ψ_a(0)φ_c(0)(ℰ_a+ℰ′_c−E)^{−1}(χψ_a)⊗(χφ_c), supp g ⊂ Q_M(0).

By orthonormality ‖g‖ ≤ e^{M^b/2}. Since γ₂ = 100γ₃ and κ^{−2} = e^{12γ₃M}, (5.5) shows that (1−χ)ψ_a and [h_{λ₁},χ]ψ_a have norm ≤ e^{−60γ₃M} for |a| ≤ M/4 (they live at distance ≥ 3M/4 from a; 75−12 > 60), and similarly for φ_c. Hence (H′−E)g = Σ_{|a|,|c|≤M/4}ψ_a(0)φ_c(0)ψ_a⊗φ_c+O(M²e^{M^b/2−60γ₃M}). As {ψ_a⊗φ_c} is an orthonormal basis, the sum differs from δ₀ by a vector of squared norm ≤ Σ_{|a|>M/4}(|ψ_a(0)|²+|φ_a(0)|²) ≤ e^{−25γ₃M} (exponent 2γ₂M/4 = 50γ₃M against κ^{−4} = e^{24γ₃M}). Finally ‖(H_{ω,θ+te,0}−H′)g‖ ≤ Cκ‖g‖ ≤ Ce^{−6γ₃M+M^b/2}. Altogether ‖(H_{ω,θ+te,0}−E)g−δ₀‖ ≤ e^{−5γ₃M} and 𝒥_{M,γ₃}(0;H_{ω,θ+te,0},E) ≤ e^{−10γ₃M}+e^{−2γ₃M−M^b} ≤ ¼e^{−2γ₃M} for M large. This contradicts t ∈ T_bad and proves the claim.

There are ≤ M² pairs (a,c). Also ‖x+aω‖_𝕋 = ς₁(θ₁+te₁+aω−m₁) and ‖θ₂+te₂+cω‖_𝕋 = ς₂(θ₂+te₂+cω−m₂) with signs ς_i and integers m_i, which take ≤ C values for t ∈ [0,1] and fixed a,c. So there is T″ ⊂ T′ of outer measure ≥ cp₀M^{−2} on which a,c,ς₁,ς₂,m₁,m₂ do not depend on t. For t ∈ T″ let s = ℰ₁(x+aω) ∈ Σ₁, r = ℰ₂(y′+cω) ∈ Σ₂. By (3.9)

  𝒩₁(s) = 1−2ς₁(θ₁+aω−m₁)−2ς₁e₁t, 𝒩₂(r) = 1−2ς₂(θ₂+cω−m₂)−2ς₂e₂t+O(κ).

Eliminating t we get 𝒩₂(r) = β+μ𝒩₁(s)+O(κ) with μ = ς₁ς₂e₂/e₁ ∈ [−1,1] and β independent of t. Moreover |r−(E−s)| < e^{−M^b/2}; hence dist(E−s,Σ₂) ≤ e^{−M^b/2} and |𝒩₂(E−s)−𝒩₂(r)| ≤ Ce^{−M^b/4}. So s belongs to the set X = X(E,μ,β,ε) of Proposition 4.1 (with 𝒩 = 𝒩₁, 𝒩̃ = 𝒩₂) for ε = e^{−M^b/5}. By the formula for 𝒩₁(s) the compact set 𝒩₁(X) contains the image of T″ under an affine map with factor 2|e₁| ≥ ½. The image of d𝒩₁ under 𝒩₁ is Lebesgue measure on [0,1], and 𝒩₁^{−1}(𝒩₁(X))∖X lies in the union of the closures of the gaps, a d𝒩₁-null set. So d𝒩₁(X) = |𝒩₁(X)| ≥ p := cp₀M^{−2}, and log(1/p) ≤ 2M^{σ₀}. Since log(1/𝔢(E)) ≤ log(2/δ) if λ₁ = λ₂, Proposition 4.1 gives

  M^b/5 ≤ C𝔡(δ)²(2M^{σ₀})^{36} ≤ C𝔡(δ)²M^{b/2}.

So M ≤ C𝔡(δ)^{4/b}, and 4/b < 5: a contradiction if M_* is large. ∎

**Lemma 5.2 (small U at one scale).** Let M ≥ C, sup|U| ≤ e^{−2γ₃M} and 𝒥_{M,γ₃}(0;H_{ω,θ,0},E) ≤ ¼e^{−2γ₃M}. Then 0 is M-good for (H_{ω,θ,U},E).
Proof. For the minimizer g: ‖(H_{ω,θ,0}−E)g−δ₀‖ ≤ ½e^{−γ₃M}, ‖g‖ ≤ ½e^{M^b}. So ‖(H_{ω,θ,U}−E)g−δ₀‖ ≤ ½e^{−γ₃M}+½e^{−2γ₃M+M^b} ≤ ¾e^{−γ₃M}, and 𝒥_{M,γ_M}(0;H_{ω,θ,U},E) ≤ (9/16)e^{−2γ₃M}+¼e^{−2γ_MM} ≤ e^{−2γ_MM}. ∎

## 6. Three tools

**Lemma 6.1 (Cartan type).** Let f be holomorphic in D(0,1), |f| ≤ e^Ξ there, Ξ ≥ 1, and |f(z₁)| ≥ e^{−Ξ} for some z₁ ∈ [−1/8,1/8]. Then |{s ∈ [−1/8,1/8] : |f(s)| < e^{−30KΞ}}| ≤ 2e^{−K} for all K ≥ 1.

**Proof.** Let ζ₁,…,ζ_m be the zeros in D(z₁,3/4). Jensen's formula in discs D(z₁,r), r ↑ 7/8, gives m·log(7/6) ≤ 2Ξ, so m ≤ 13Ξ. Let B(z) = ∏_jr₀(z−ζ_j)/(r₀²−(z−z₁)conj(ζ_j−z₁)), r₀ = 3/4. Then f/B has no zeros in D(z₁,r₀), |f/B| ≤ e^Ξ, |(f/B)(z₁)| ≥ e^{−Ξ}. Harnack's inequality for Ξ−log|f/B| ≥ 0 (value ≤ 2Ξ at z₁, ratio (r₀+¼)/(r₀−¼) = 2) gives log|f/B| ≥ −3Ξ on [−1/8,1/8]. There |r₀²−(s−z₁)conj(ζ_j−z₁)| ≤ r₀(r₀+¼) = r₀, so |B(s)| ≥ |P(s)|, P(s) = ∏_j(s−ζ_j). By Hölder ∫_{−1/8}^{1/8}|P|^{−1/(2m)}ds ≤ sup_ζ∫_{−1/8}^{1/8}|s−ζ|^{−1/2}ds ≤ 2, so |P| ≥ e^{−2mK} outside a set of measure ≤ 2e^{−K}. Outside this set |f| ≥ e^{−3Ξ−26KΞ}. ∎

**Lemma 6.2 (Wegner type).** Let I be an interval, 1 ≤ |I| ≤ 2, H(s) = Δ+V(·,s) and 𝖤(s) real for s ∈ I, and S = Q_L(y). Suppose that for all s₀ ∈ I, n ∈ S the function V(n,·)−𝖤(·) extends holomorphically to D(s₀,1) with modulus ≤ C_V. Let M̃ ≥ M₀ ≥ C₇log(2L+3) and 𝔪 ≥ 1 be such that
- (W1) for every s ∈ I at most 𝔪 sites of S are not weakly M₀-good for (H(s),𝖤(s));
- (W2) every interval I′ ⊂ I with |I′| ≥ e^{−4γ₃M₀} contains a point s₁ such that all sites of S are weakly M̃-good for (H(s₁),𝖤(s₁)).

Then for every K ≥ 1 there is a set of s ∈ I of measure ≤ 40e^{−K} outside which

  ‖(H(s)−𝖤(s))u‖ ≥ exp(−C₇K𝔪M̃)‖u‖ for all u supported in S.

C₇ depends only on C_V and γ₃.

**Proof.** If n is weakly M-good for (H,E) and u is supported in S, then u(n) = ⟨g,(H−E)u⟩−⟨(H−E)g−δ_n,u⟩, so

  |u(n)| ≤ 2e^{M^b}‖(H−E)u‖+2e^{−γ_MM}‖u‖.  (6.1)

Let T(s) be the restriction of H(s)−𝖤(s) to functions supported in S and A(s) = T(s)^⊤T(s), so ⟨u,A(s)u⟩ = ‖(H(s)−𝖤(s))u‖² for real s and u. A(·) is holomorphic in D(s₀,1), ‖A‖ ≤ C, ‖A(s)−A(s₀)‖ ≤ C_A|s−s₀| for |s−s₀| ≤ 1/2, where C_A ≥ 1.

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

(iii) If r is not good because of S_i, then |ζ_i−y|−r_i ≤ r < |ζ_i−y|+r_i+4l_j. So at most Σ(2r_i+4l_j) ≤ 37pl_j values r are not good.

(iv) Let r₁ be the smallest good r, r_{i+1} the smallest good r ≥ r_i+l_j+1, up to the last such value r_k ≤ l_{j+1}−l_j. The intervals [r_i,r_i+l_j] and the values that are not good cover {0,…,l_{j+1}−l_j}; so k(l_j+1) ≥ l_{j+1}−l_j−37pl_j. By (ii) |f(y)| = m(0) ≤ e^{−kβ_jl_j}m(l_{j+1}+1), and kl_j ≥ l_{j+1}(1−l_j^{−1}−l_jl_{j+1}^{−1}−37N^{−ϖ}). This proves the claim.

*End.* Let y₁,…,y_P be non-(j+1)-regular points with mutual distances > 10l_{j+1}. By the claim each Q_{l_{j+1}}(y_i) contains more than N^{−ϖ}l_{j+1}/l_j non-j-regular points with mutual distances > 10l_j, and points in different squares have distance > 8l_{j+1} ≥ 10l_j. So 𝔟_{j+1} ≤ 𝔟_jN^ϖl_j/l_{j+1}, and

  𝔟₄₈ ≤ N^{4/5+48ϖ}l₀/N ≤ 2N^{0.8+0.05+0.0962−1} < 1.

So x₀ is 48-regular. Since l_j/l_{j+1} ≤ 2N^{−c₃/20} ≤ 2N^{−ϖ} and l_j^{−1} ≤ N^{−c₃}, β₄₈ ≥ β₀(1−CN^{−ϖ}) ≥ γ_{M₀}(1−CN^{−ϖ₁}). ∎

**Lemma 6.4 (from decay to goodness).** Under the assumptions of Lemma 6.3 (with N ≥ C(C_V,ε₁,γ₃)) the site x₀ is N-good for (H,E).

**Proof.** Let g minimize ‖(H−E)g−δ_{x₀}‖ over real g with support in Q_N(x₀), and f = δ_{x₀}−(H−E)g. Then f is supported in Q_{N+1}(x₀) and orthogonal to (H−E)g′ for all g′ supported in Q_N(x₀); so (H−E)f = 0 on Q_N(x₀), and ‖f‖² = ⟨f,δ_{x₀}⟩ = f(x₀). By Lemma 6.3 ‖f‖² ≤ e^{−γ′N}‖f‖, so ‖f‖ ≤ e^{−γ′N}. By (D2) with S = Q_N(x₀), ‖g‖ ≤ e^{N^{0.9}}‖(H−E)g‖ ≤ 2e^{N^{0.9}}. Hence 𝒥_{N,γ_N}(x₀;H,E) ≤ e^{−2γ′N}+4e^{−2γ_NN−2N^b+2N^{0.9}} ≤ e^{−2γ_NN}, because γ_{M₀}−γ_N = ½γ₃(M₀^{−ϖ}−N^{−ϖ}) ≥ cN^{−ε₁ϖ} and ε₁ϖ < ϖ₁, so (γ′−γ_N)N ≥ cN^{1/2} for N large. ∎

## 7. Induction on scales with interaction

Fix C_int, ω ∈ DC_*, δ ∈ (0,1], U ∈ 𝒰(C_int) with sup|U| ≤ 1. Put σ = c₃/30 (< σ₀). For M ≥ 1 consider the two statements

**(7.1)\_M** For all E ∈ 𝓔_{δ/2}, θ ∈ R², n ∈ Z² and e ∈ R² with ¼ ≤ max(|e₁|,|e₂|) ≤ 4:
  |{t ∈ [0,1] : n is not M-good for (H_{ω,θ+te,U},E)}| ≤ e^{−M^σ}.

**(7.2)\_M** For all E ∈ 𝓔_{δ/2}, θ ∈ R², x ∈ Z² and M^{1/ε_a} ≤ L ≤ exp(M^σ/4):
  #{n ∈ Q_L(x) : n is not fairly M-good for (H_{ω,θ,U},E)} ≤ L^{4/5}.

**Lemma 7.1 (count at every phase).** There is ε_a ∈ (0,1/4], depending only on C_int, such that for M ≥ C: (7.1)_M ⇒ (7.2)_M.

**Proof.** For W: Q_M(0) → [−1,1] let J_W(θ) = 𝒥_{M,γ_M}(0;H_{ω,θ,W},E). By (5.3) the site n is not fairly M-good for (H_{ω,θ,U},E) iff J_W(θ+nω) > 2e^{−2γ_MM} for W = U(n+·)|_{Q_M(0)}. At most (2M+1)^{C_int} functions W occur; fix one.

In the potential 2λ₁cos2π(θ₁+n₁ω)+2λ₂cos2π(θ₂+n₂ω) expand by the addition theorem and replace cos2πθ_i, sin2πθ_i by their Taylor polynomials at 0 of degree M². For θ ∈ [0,1]² this changes the potential by ≤ Ce^{−M²}. Let J_W^{pol} be the corresponding function. Since 𝒥 ≤ 1 (g = 0), the minimizers satisfy ‖g‖ ≤ e^{γ_MM+M^b}; therefore |J_W^{pol}−J_W| ≤ e^{−M²/2} on [0,1]² for M large. By (5.4) the closed set 𝒜_W = {θ ∈ [0,1]² : J_W^{pol}(θ) ≥ (3/2)e^{−2γ_MM}} is described by one polynomial inequality of degree ≤ CM⁴ (and θ ∈ [0,1]²), and

  {θ ∈ [0,1]² : J_W > 2e^{−2γ_MM}} ⊂ 𝒜_W ⊂ {J_W > e^{−2γ_MM}}.

Let 𝒜_W contain a segment of length ℓ > 0. It can be written {θ+te : 0 ≤ t ≤ t₀} with max|e_i| = 1, ℓ/√2 ≤ t₀ ≤ 1. By (7.1)\_M (for a site n with pattern W and the phase θ−nω) t₀ ≤ e^{−M^σ}. So ℓ ≤ √2e^{−M^σ} < c(2L)^{−1.01} ≤ min_{1≤|k|≤2L}‖kω‖_𝕋, as L ≤ exp(M^σ/4).

For n = x+k, |k| ≤ L, we have {θ_i+n_iω} = {k_iω}+{θ_i+x_iω}−j_i with j_i ∈ {0,1}. Apply (Q5) with δ₀ = 0.01 to the four sets (𝒜_W−({θ₁+x₁ω},{θ₂+x₂ω})+j)∩[0,1]², j ∈ {0,1}². The number of n ∈ Q_L(x) with pattern W and θ+nω ∈ 𝒜_W+Z² is ≤ CM^{C}L^{0.78}, where the exponent C is absolute. Summing over W we get ≤ C(2M+1)^{C_int}M^{C}L^{0.78} ≤ L^{4/5} if L ≥ M^{1/ε_a} with ε_a small enough (depending only on C_int) and M ≥ C. ∎

Now put

  ε₁ = min(c₃ε_a/2, σ²/12), C₆ = 5/ε₁;

they depend only on C_int.

**Proposition 7.2.** There is a constant C₈ (depending on λ₁,λ₂,ω,C_int) such that with M₂ = C₈𝔡(δ)⁵: if sup|U| ≤ exp(−2γ₃(M₂^{1/ε₁}+1)), then (7.1)_M and (7.2)_M hold for all M ≥ M₂.

**Proof.** By Lemma 7.1 it is enough to prove (7.1)_M. All conditions "M large", "N large" below do not depend on δ; C₈ is chosen so large that they hold for M ≥ C₈.

*Small scales M₂ ≤ M ≤ M₂^{1/ε₁}+1.* By (5.3) the site n at the phase θ+te corresponds to the site 0 at the phase (θ+nω)+te with the interaction U(n+·). By Proposition 5.1 we have 𝒥_{M,γ₃}(0;H_{ω,θ+nω+te,0},E) ≤ ¼e^{−2γ₃M} for t ∈ [0,1] outside a set of measure ≤ e^{−M^{σ₀}} ≤ e^{−M^σ}; as sup|U| ≤ e^{−2γ₃M}, Lemma 5.2 shows that n is M-good for these t.

*Induction.* Let N > M₂^{1/ε₁} be an integer and let (7.1)_M hold for M₂ ≤ M < N. Put

  M₀ = ⌈N^{ε₁}⌉ ≥ M₂, M̃ = ⌈M₀^{2/σ}⌉, l₀ = ⌈N^{c₃}⌉.

By the choice of ε₁, for N large: M₀^{1/ε_a} ≤ l₀, M₀ ≤ M̃ ≤ N^{c₃/25}, N ≤ exp(M₀^σ/4).  (7.3)

Fix E, θ, e and a site x₀ (the n of (7.1)\_N). Let H(s) = H_{ω,θ+se,U}, 𝖤(s) = E, s ∈ I = [0,1]. Let S = Q_L(y) ⊂ Q_N(x₀), l₀ ≤ L ≤ N. We check the assumptions of Lemma 6.2. The potential is holomorphic in s and bounded by C on D(s₀,1). (W1) holds with 𝔪 = L^{4/5} by (7.2)\_{M₀}. (W2): by (7.1)_{M̃} the set of s ∈ I for which some site n ∈ Q_N(x₀) is not M̃-good for (H(s),E) has measure ≤ (2N+1)²e^{−M̃^σ} ≤ (2N+1)²e^{−M₀²} < e^{−4γ₃M₀}. So Lemma 6.2 with K = L^{1/25} gives: outside a set of measure ≤ 40e^{−L^{1/25}}

  ‖(H(s)−E)u‖ ≥ exp(−C₇L^{1/25}L^{4/5}M̃)‖u‖ ≥ e^{−L^{0.9}}‖u‖ for all u supported in S,

because M̃ ≤ N^{c₃/25} ≤ L^{1/25} and 0.04+0.8+0.04 < 0.9. There are ≤ 9N³ squares S. So outside a set of s of measure ≤ 360N³e^{−N^{c₃/25}} ≤ e^{−N^{σ}} condition (D2) of Lemma 6.3 holds. Condition (D1) holds for every s by (7.2)_{M₀} with L = N. By Lemma 6.4 the site x₀ is N-good for (H(s),E) for these s. This is (7.1)_N. ∎

**Definition of 𝗆(ω).** For ω ∈ DC_* let 𝗆(ω) be the smallest integer 𝗊 ≥ 1 such that ω ∈ DC(1/𝗊) and such that for all δ ∈ (0,1], all U ∈ 𝒰(C_int) with sup|U| ≤ exp(−𝗊𝔡(δ)^{C₆}) and all M ≥ 𝗊𝔡(δ)⁵ the statements (7.1)_M and (7.2)_M hold. By Proposition 7.2, 𝗆(ω) < ∞ (take 𝗊 ≥ C₈ and 𝗊 ≥ 2γ₃(C₈^{1/ε₁}+1)). The function 𝗆 depends on λ₁,λ₂,C_int only.

## 8. Elimination of the energy

Fix an integer 𝗊 ≥ 1, δ ∈ (0,1], U ∈ 𝒰(C_int) with sup|U| ≤ exp(−𝗊𝔡(δ)^{C₆}), and θ ∈ R². Let Ω_𝗊 = {ω ∈ DC_*∩[0,1] : 𝗆(ω) ≤ 𝗊}. In this section and the next one "N large" and the constants C may depend on 𝗊, δ, λ₁, λ₂, C_int, but not on ω ∈ Ω_𝗊. For an integer N put

  𝖶 = N^{100}, C₄ = σ/(4ε₁), M = ⌈(log 𝖶)^{C₄}⌉, M₀ = ⌈M^{ε₁}⌉, M̃ = ⌈M₀^{2/σ}⌉.

By the choice of ε₁, σC₄ ≥ 3, so M^σ ≥ (log 𝖶)³. Further M̃ ≤ C(log 𝖶)^{1/2}; hence for N large

  𝖶^{−1/2} ≤ ¼exp(−γ_{M′}M′−M′^b) for M′ ∈ {M₀,M̃}.  (8.1)

Let H^{(N′)}\_ω be the restriction (Dirichlet) of H_{ω,θ,U} to ℓ²(Q_{N′}(0)), and

  𝐁_N = {ω ∈ [0,1] : there are an integer N′ ∈ [N/2,N], an eigenvalue E ∈ 𝓔_{3δ/4} of H^{(N′)}\_ω, and x ∈ Z² with 𝖶/4 ≤ |x| ≤ 4𝖶, such that x is not M-good for (H_{ω,θ,U},E)}.

**Proposition 8.1.** |𝐁_N∩Ω_𝗊| ≤ N^{−2} for N large (outer measure).

**Proof.** *Step 1 (branches of eigenvalues).* Let 𝒵_N be the set of all ω₀ ∈ [0,1] such that for some N′ ∈ [N/2,N] the number of different eigenvalues of the matrix H^{(N′)}_ω is not constant for ω ∈ C, |ω−ω₀| ≤ 8/𝖶. We show |𝒵_N| ≤ CN^{−94}. The polynomial det(E−H^{(N′)}_ω) in E has coefficients that are Laurent polynomials in z = e^{2πiω}. Let P be the product of its different monic irreducible factors in C[z,z^{−1}][E], of degree d₀ ≤ (2N+1)² in E, and disc(z) ≢ 0 the discriminant of P with respect to E, a Laurent polynomial in z. The number of different eigenvalues is d₀ if disc(z) ≠ 0 and < d₀ if disc(z) = 0. All eigenvalues are ≤ C|z|^{N′} in modulus for |z| ≥ 1 and ≤ C|z|^{−N′} for |z| ≤ 1; so |disc(z)| ≤ C_N|z|^{±N(2N+1)⁴}, and disc has at most 2N(2N+1)⁴ zeros in C∖{0}. So 𝒵_N lies in a union of ≤ CN⁶ intervals of length ≤ 16/𝖶.

For ω₀ ∉ 𝒵_N the eigenvalues of H^{(N′)}_ω in D(ω₀,8/𝖶) are d₀ holomorphic functions E(ω) with pairwise different values at each ω and constant multiplicities. They are bounded by C (since |Im n_iω| ≤ 8N/𝖶), real for real ω, and there |E(ω)−E(ω′)| ≤ CN|ω−ω′| by Weyl's inequality, because the order of the branches does not change.

*Step 2 (one site and one branch).* Let ω₀ ∈ Ω_𝗊∖𝒵_N, let E(·) be one of these branches for some N′ ∈ [N/2,N], with E(ω₀) ∈ 𝓔_{5δ/8}, and let 𝖶/4 ≤ |x| ≤ 4𝖶. We claim: for N large

  |{s ∈ [−1,1] : x is not M-good for (H_{ω₀+s/𝖶,θ,U},E(ω₀+s/𝖶))}| ≤ e^{−M^σ} ≤ e^{−(log 𝖶)³}.  (8.2)

Put H(s) = H_{ω₀+s/𝖶,θ,U}, 𝖤(s) = E(ω₀+s/𝖶), and e = x/𝖶, so ¼ ≤ max|e_i| ≤ 4. For n ∈ Q_{2M}(x) the phases are

  θ_i+n_i(ω₀+s/𝖶) = (θ_i+se_i)+n_iω₀+(n_i−x_i)s/𝖶.

So on Q_{2M}(x) the potential of H(s) differs from that of the frozen operator H^{fr}(s) = H_{ω₀,θ+se,U} by at most CM/𝖶, and |𝖤(s)−E(ω₀)| ≤ CN/𝖶. The sum is ≤ 𝖶^{−1/2}. By (5.1) and (8.1): *if n ∈ Q_M(x) is fairly M′-good for (H^{fr}(s),E(ω₀)), M′ ∈ {M₀,M̃}, then n is weakly M′-good for (H(s),𝖤(s)).*

Since ω₀ ∈ Ω_𝗊 and E(ω₀) ∈ 𝓔_{δ/2}, the statements (7.1)\_{M₀}, (7.2)\_{M₀}, (7.1)_{M̃} hold for ω₀ if N is large. They concern exactly the operators H^{fr}(s), at every phase and on lines with direction e. We repeat the induction step of Proposition 7.2 with M in place of N, x in place of x₀, I = [−1,1], and with (H(s),𝖤(s)); let l₀ = ⌈M^{c₃}⌉, S = Q_L(y) ⊂ Q_M(x), l₀ ≤ L ≤ M.
- Holomorphy: for s ∈ D(s₀,1), s₀ ∈ I, n ∈ Q_{2M}(x) we have |Im(n_is/𝖶)| ≤ 5 and |s| ≤ 2 < 8, so V(n,·) and 𝖤(·) are holomorphic and bounded by C.
- (W1) with 𝔪 = L^{4/5}, and (D1): by (7.2)_{M₀} for H^{fr}(s) and the statement in italics.
- (W2): by (7.1)_{M̃} on the lines θ+te and θ−e+te, 0 ≤ t ≤ 1, the set of s ∈ I for which some n ∈ Q_M(x) is not M̃-good for (H^{fr}(s),E(ω₀)) has measure ≤ 2(2M+1)²e^{−M̃^σ} < e^{−4γ₃M₀}.

So, as in the proof of Proposition 7.2, (D2) holds for (H(s),𝖤(s)) on Q_M(x) for s outside a set of measure ≤ CM³e^{−M^{c₃/25}} ≤ e^{−M^σ}, and then x is M-good for (H(s),𝖤(s)) by Lemma 6.4. This is (8.2).

*Step 3 (summation).* For 0 ≤ l < 𝖶 let I_l = [l/𝖶,(l+1)/𝖶]. Suppose I_l contains a point ω₀ ∈ Ω_𝗊∖𝒵_N. Every ω ∈ I_l is ω₀+s/𝖶 with |s| ≤ 1. If ω ∈ 𝐁_N with (N′,E,x), then E = E(ω) for one of the branches, and |E(ω₀)−E| ≤ CN/𝖶 < δ/8, so E(ω₀) ∈ 𝓔_{5δ/8} (if λ₁ = λ₂; otherwise there is nothing to check), and ω belongs to the image of the set in (8.2). Summing over N′, the branches and x,

  |𝐁_N∩I_l| ≤ CN·N²·𝖶²·𝖶^{−1}e^{−(log 𝖶)³} ≤ 𝖶^{−1}e^{−(log 𝖶)²}.  (8.3)

Summing over l, |𝐁_N∩Ω_𝗊| ≤ |𝒵_N|+e^{−(log 𝖶)²} ≤ N^{−2}. ∎

By Borel–Cantelli the set 𝖭_𝗊(θ,U,δ) of those ω ∈ Ω_𝗊 that belong to infinitely many of the sets 𝐁_N is a null set.

## 9. Localization

**9.1 Decay.** *Let ω ∈ Ω_𝗊∖𝖭_𝗊(θ,U,δ), H = H_{ω,θ,U}, E ∈ 𝓔_δ, ψ ≢ 0, Hψ = Eψ, |ψ(n)| ≤ C_ψ(1+|n|)². Then |ψ(x)| ≤ C′_ψe^{−γ₃|x|/20}.*

Proof. Let N be large (depending also on ψ and ω), M₄ = ⌈N^{ε₁}⌉. By (7.2)_{M₄} with L = N, at most N^{4/5} sites of Q_N(0) are not fairly M₄-good for (H,E). There are more than N^{1−ε₁}/50 > N^{4/5} disjoint annuli {n : ||n|−N′| ≤ 5M₄} with N/2+5M₄ ≤ N′ ≤ N−5M₄; so one of them consists of fairly M₄-good sites. For |n| ∈ {N′,N′+1} we can apply (5.2) four times without leaving this annulus:

  |ψ(n)| ≤ (2(2M₄+3)e^{−γ_{M₄}M₄})⁴C_ψ(2+2N)² ≤ e^{−1.5γ₃M₄}.

Let u = ψ·1_{Q_{N′}(0)}. Then ‖(H^{(N′)}\_ω−E)u‖ ≤ CN^{1/2}e^{−1.5γ₃M₄} and ‖u‖ ≥ c_ψ > 0. So H^{(N′)}\_ω has an eigenvalue E′ with |E′−E| ≤ e^{−γ₃M₄}, and E′ ∈ 𝓔_{3δ/4}. As ω ∉ 𝐁_N for N large, all x with 𝖶/4 ≤ |x| ≤ 4𝖶 are M-good for (H,E′). Since M ≤ C(log N)^{C₄}, we have e^{−γ₃M₄} ≤ ¼e^{−γ_MM−M^b}, and by (5.1) these x are weakly M-good for (H,E). For 𝖶/2 ≤ |x| ≤ 2𝖶 apply (5.2) k = ⌊𝖶/(4(M+1))⌋ times:

  |ψ(x)| ≤ (2(2M+3)e^{−γ_MM})^kC_ψ(1+4𝖶)² ≤ e^{−γ₃𝖶/10} ≤ e^{−γ₃|x|/20}.

As 𝖶 = N^{100} and N runs through all large integers, the annuli 𝖶/2 ≤ |x| ≤ 2𝖶 cover all large |x|. ∎

**9.2 Generalized eigenfunctions (Berezanskii, Schnol).** For completeness: let H be a bounded self-adjoint operator on ℓ²(Z²) with real finite-range matrix, a_n = (1+|n|)^{−3/2}, so Σa_n² < ∞. For Borel sets B put 𝖬_{nm}(B) = a_na_m⟨δ_n,χ_B(H)δ_m⟩ and ν(B) = Σ_n𝖬_{nn}(B). Then ν is a finite measure, ν(B) = 0 iff χ_B(H) = 0, and |𝖬_{nm}(B)| ≤ ν(B). So d𝖬_{nm} = ρ_{nm}dν with |ρ_{nm}| ≤ 1, Σ_nρ_{nn} = 1 ν-a.e. From Hχ_B(H) = ∫_BE dχ_E(H) we get, for ν-a.e. E and all m, that ψ(n) = ρ_{nm}(E)/a_n satisfies Hψ = Eψ; |ψ(n)| ≤ (1+|n|)^{3/2}, and ψ ≢ 0 for some m. So for ν-a.e. E there is a solution ψ ≢ 0 of Hψ = Eψ with |ψ(n)| ≤ (1+|n|)².

**9.3 Proof of Theorem 1.** Let θ, U, δ be given. Let 𝖭 be the union of the null sets 𝖭_𝗊(θ,U,δ) over all 𝗊 with sup|U| ≤ exp(−𝗊𝔡(δ)^{C₆}), and let ω ∈ DC_*∩[0,1] satisfy (1.1), ω ∉ 𝖭. Then ω ∈ Ω_𝗊∖𝖭_𝗊 for 𝗊 = 𝗆(ω), and 9.1 gives (b). By 9.2 for ν-a.e. E ∈ 𝓔_δ there is a ψ as in 9.1; it is in ℓ², so E is an eigenvalue. As H has at most countably many eigenvalues, ν restricted to 𝓔_δ is carried by a countable set of eigenvalues, i.e. χ_{𝓔_δ}(H) is the sum of the corresponding eigenprojections. This is (a). ∎

**9.4 Proof of Corollary 2.** Fix 𝗊, U, δ as in Section 8 and let θ vary in [0,1]². We regard 𝐁_N and 𝒵_N as subsets of [0,1]×[0,1]² ∋ (ω,θ), with sections 𝐁_N(θ), 𝒵_N(θ). They are Borel sets: 𝐁_N is a finite union of projections along the compact E-range of sets {det(E−H^{(N′)}\_{ω,θ}) = 0, E ∈ 𝓔_{3δ/4}, 𝒥_{M,γ_M}(x;H_{ω,θ,U},E) > e^{−2γ_MM}}, which are σ-compact as 𝒥 is continuous; for 𝒵_N use that the number of different eigenvalues is a lower semicontinuous function of (ω,θ), ω ∈ C, so that the projections of its sub- and superlevel sets are again σ-compact. Let

  𝐁_N^♭ = {(ω,θ) ∈ 𝐁_N : |𝐁_N(θ)∩I_l| ≤ 𝖶^{−1}e^{−(log 𝖶)²} for the interval I_l ∋ ω}.

All sections satisfy |𝐁_N^♭(θ)| ≤ e^{−(log 𝖶)²} and |𝒵_N(θ)| ≤ CN^{−94}. So the Borel set F = limsup_N(𝐁_N^♭∪𝒵_N) has null sections F(θ) for every θ. By Fubini there is a null set 𝖭 ⊂ [0,1] such that for ω ∉ 𝖭 we have (ω,θ) ∉ F for a.e. θ. Let ω ∈ Ω_𝗊∖𝖭 and let θ be such a phase. For N large (ω,θ) ∉ 𝒵_N, so (8.3) holds with ω₀ = ω; as (ω,θ) ∉ 𝐁_N^♭, it follows that (ω,θ) ∉ 𝐁_N. So 9.1–9.3 apply, which gives (a), (b). Taking the union of the null sets over 𝗊 proves the first statement. Finally Ω_𝗊 increases to DC_*∩[0,1] as 𝗊 → ∞, so the outer measure of Ω_𝗊 tends to 1. Choose 𝗊 with |Ω_𝗊| ≥ 1−η and ε_η = exp(−𝗊𝔡(δ)^{C₆}). ∎

## 10. Where BK use a large coupling, and what replaces it

| BK (arXiv:1811.09692v2) | use of λ ≥ λ₀ | here |
|---|---|---|
| Theorems 3.9, 3.10 (initial scale, all lines; for symmetric v only \|E−U_j\| ≥ λe^{−(log λ)^μ}) | level sets of v(θ₁)+v(θ₂) on lines; H ≈ λV | Propositions 4.1, 5.1 for H₀ at every scale and every λ_i > 1; then Lemma 5.2 for small U |
| Corollary 6.5 (start of the induction, all scales up to a power of the initial one) | λ₀ large | small scales M₂ ≤ M ≤ M₂^{1/ε₁} by stability, ε₀ = exp(−C M₂^{1/ε₁}) |
| Propositions 6.1, 6.4 and 10.1 (normalization of Green's functions by λ^{−1}, matrix Cartan estimate) | rate γ > 10 | least-squares goodness 5.1, Lemmas 6.1–6.4; any rate γ₃ > 0 |
| Sections 7–8 (segments in semialgebraic sets, elimination of double resonances) | rate γ large against the freezing error | one more induction step in the variable ω = ω₀+s/𝖶; only the scales M₀, M̃ ≤ C(log 𝖶)^{1/2} are frozen |

The count of bad sites (BK Theorem 5.1) is used unchanged.

## 11. What this does and does not settle

**Settled by Theorem 1 and Corollary 2** (if the proof is accepted): for the almost Mathieu potential the decoupling statement quoted on the sheet holds in the whole single-particle localization regime λ > 1, for every finite-range (more generally low-complexity) interaction with sup|U| ≤ ε₀(λ,ω,δ), at all energies |E| ≥ δ, for a.e. (even every, with an ω-null set depending on the phase) (θ₁,θ₂) and for all ω outside a set whose measure tends to 0 as sup|U| → 0. For two different supercritical couplings there is no excluded energy.

**Not settled:**
1. *General analytic v.* Proposition 4.1 uses that L is constant (= log λ) on the spectrum; this is special to the almost Mathieu operator. The other sections use of the one-particle operators only: Hölder continuity of 𝒩, exponential decay of the gap lengths, the eigenfunctions (3.7) with a bound that is polynomial in 1/κ, and the label formula (3.9). So for another v the missing point is an analogue of Proposition 4.1.
2. *λ₁ = λ₂ near E = 0.* For a.e. phase localization is expected there too. The obstacle in this proof: if E ≈ 0 and θ₁+θ₂-dependent resonances 2θ₁+(θ₂−θ₁) ≈ 1/2+jω occur, whole antidiagonals consist of bad sites, and the count L^{4/5} fails.
3. *Every Diophantine ω for a.e. θ.* The elimination needs a.e. ω, and ε₀(ω) is not given explicitly in terms of the Diophantine constant.
4. One null set of ω for all U simultaneously; two different frequencies; more than two particles; a good dependence of ε₀ on λ as λ → 1.

## 12. What is new and what is due to others

*Due to others:* the model, the question, the class of interactions, the scheme "large deviations on all lines + semialgebraic count + elimination of the energy" and the count itself (BK, which builds on Bourgain–Goldstein–Schlag); one-particle facts (Q1)–(Q4) (Bourgain–Jitomirskaya, Avila–Jitomirskaya, Leguil–You–Zhao–Zhou, Ge–You–Zhou); the generalized eigenfunction expansion (Berezanskii, Schnol).

*New, as far as I know:* Theorem 1 and Corollary 2; Proposition 4.1 with its proof (reflection principle, truncation of short gaps, a barrier, and a comparison with the behaviour at infinity); Proposition 5.1; the elimination of energies by an additional induction step along ω, which works for every positive decay rate; the least-squares formulation with Lemmas 6.2–6.4 (the ideas behind these lemmas are standard).

*Literature check (arXiv, zbMATH, Crossref; 29–30 December 2026):* I found no later theorem on localization for two interacting quasi-periodic particles at fixed coupling and small U. The sheet P411 names V. Chulaevsky, J. Spectr. Theory 14 (2024), 891–931, for specially built discontinuous potentials at strong disorder; I have not read that paper.

## Appendix. A remark on the proof of BK Theorem 5.1

In step (4) of that proof 𝒜 = {(θ₁,θ₂) : θ₁ ∈ I, Θ₋(θ₁) ≤ θ₂ ≤ Θ₊(θ₁)} with Θ₋ ≤ Θ₊ convex, and it is claimed that 𝒜 contains no four different lattice points p₁,…,p₄ ∈ {({k₁ω},{k₂ω}) : |k_i| ≤ L} with p₂−p₁ = p₄−p₃. Here is a complete argument. The four points are the vertices of a (possibly degenerate) parallelogram. Its sides join different lattice points, so they have length ≥ min_{1≤|k|≤2L}‖kω‖_𝕋, and by assumption no side lies in 𝒜. All sides lie in the convex set {θ₂ ≥ Θ₋}. The vertical sections of 𝒜 are segments, so no side is vertical. Let a be the leftmost and d the rightmost vertex; they are opposite. The other two vertices have the same midpoint as a, d; let b be one that is not below the line ad. The sides ab and bd are not contained in 𝒜, so each contains a point of the convex set 𝒪 = {θ₂ > Θ₊(θ₁)}, say q₁ ∈ ab, q₂ ∈ bd. The segment q₁q₂ lies in 𝒪, it crosses the vertical line through b, and it passes not above b. Since 𝒪 contains with a point all points above it, b ∈ 𝒪, a contradiction to b ∈ 𝒜. ∎
