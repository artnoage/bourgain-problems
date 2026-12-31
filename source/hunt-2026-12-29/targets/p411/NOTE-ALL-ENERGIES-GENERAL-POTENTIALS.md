*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Three other AI agents audited this text in a hostile way, each one a part of it: `AUDIT-A-ALL-ENERGIES-GENERAL.md` (Sections 1 to 4, valid), `AUDIT-B-ALL-ENERGIES-GENERAL.md` (Sections 5 to 8, valid) and `AUDIT-C-ALL-ENERGIES-GENERAL.md` (Sections 9, 10 and Lemma 4.3, valid with minor fixes, which concern the summary, wording and credit). Their corrections are made in the text. The text is not refereed, and no human has checked it. sha256 of the audited version: f40e9ed7b201ba67e98292dd901cf71678e736cb46391ab98872094167ddafdd.*

# Two weakly interacting quasi-periodic particles in general analytic potentials of acceleration one: localization at all energies, including the resonant energy

## 0. Summary

**Result.** Let H = h_{v₁}(θ₁)⊗1+1⊗h_{v₂}(θ₂)+U on ℓ²(Z²), where h_v is the one-particle operator with a fixed real analytic potential v in the region of positive Lyapunov exponent and acceleration one (Avila), and U is a weak interaction that decays exponentially in |n₁−n₂| and has low complexity along the diagonal, for instance U(n) = u(n₁−n₂) with |u(d)| ≤ Ce^{−c|d|}. `NOTE-GENERAL-POTENTIALS.md` (called V2) proves localization outside any neighbourhood of a finite set of energies. In the classes of potentials considered there this set is empty for a.e. ω, unless the two potentials are linked by a symmetry,

  v₂(x) = E₀−v₁(τx+𝖼) for all x, with τ = 1 or τ = −1,

and then it consists of the energy E₀. In this case the two particles can compensate each other: without interaction there are, for every δ > 0 and whatever the phases are, infinitely many lines n₂ = τn₁+p with the following property: for every eigenfunction ψ of the first particle the product of ψ(n₁) with the translated (for τ = −1: reflected) function (−1)^{n₂}ψ(τ(n₂−p)) is an approximate eigenfunction with energy E₀, up to an error ≤ δ. The present text treats this case, *including the energy E₀*, under two conditions on (v,ω): some admissible radius is larger than all bounded gaps of the spectrum (A1), and v is reflection symmetric or the phase offset a of 1.2 is not constant (A2). Both hold for the potentials in Corollary 3. For every such U, and for a.e. frequency and a.e. pair of phases for which U is weak enough, the spectrum is pure point, all generalized eigenfunctions decay exponentially, at all energies, and H is dynamically localized (Theorem 1). How weak U has to be depends on ω, on θ₂−θ₁ and on the class of U (the number C_int in 1.3); there is a uniform bound if a set of phases and frequencies of small measure is left out (Corollary 2). If v₁ is reflection symmetric or τ = 1, the condition on the phase difference θ₂−θ₁ is an explicit Diophantine condition. Some restriction is necessary: the resonant values θ₂−θ₁ ∈ φ₀+ωZ+Z have to be excluded (Remark (1) in 1.3).

Together with V2 this gives (Corollary 4): if each of v₁, v₂ is one of the potentials in Corollary 3, for instance v₁ = v₂ = λv₀ with v₀ such that v₀−E′ has at most two zeros in a period, counted with multiplicity, for every E′, and λ ≥ λ₂(v₀), or v₁ = v₂ = 2λcos2πx+f with λ > 1 and a small trigonometric polynomial f, then **no energy has to be excluded**: for every such U there is localization at all energies for a.e. ω and a.e. (θ₁,θ₂) for which U is weak enough.

**Method.** The proof follows `NOTE-ALL-ENERGIES.md` (called AE), where v = 2λcos2πx. The explicit eigenfunctions and the label formula of the almost Mathieu operator are not available here. They are replaced by a study of the one-particle operator at typical phases that is based on Part II of V2 (Sections 2–4). The main new point is a lower bound for the slopes g_a = Σ_nv′(x+nω)ψ_a(n)² (Lemma 4.3 (d)); formally they are the derivatives of the eigenvalues e_a in the phase, but differentiability is neither proved nor used.

**Status.** The proof is complete. It uses V2 (Part I, Sections 11–16 and the proof of Prop. 17.1; for Section 9 also the rest of Sections 17, 18), the later version V2′ of V2 (only for Corollary 4), and some lemmas of AE that do not depend on the potential; the list is in 1.6. No numerical computation is used.

## 1. Model, theorem, and what is taken from the earlier texts

**V1** is `RESULT.md`, **V2** is `NOTE-GENERAL-POTENTIALS.md` (version 1 of the text on general potentials), **V2′** is its version 2, `NOTE-GENERAL-POTENTIALS-2.md`, and **AE** is `NOTE-ALL-ENERGIES.md`; all of them are in this folder. Their statements are cited by their numbers there, for example [V2, Lemma 6.2].

**1.1 Notation.** For a number z (real or complex) ‖z‖ is the distance of z to Z; for vectors and operators ‖·‖ is the norm. |n| = max(|n₁|,|n₂|) on Z²; Q_M(x) = {y ∈ Z² : |y−x| ≤ M}; |A| is Lebesgue measure; log is the natural logarithm; D(z,r) is the open disc. For a real analytic 1-periodic function v let h_v(x) act on ℓ²(Z) by

  (h_v(x)ψ)(n) = ψ(n+1)+ψ(n−1)+v(x+nω)ψ(n).

Σ = Σ_ω(v) is its spectrum, 𝒩 its integrated density of states, ν = d𝒩. DC(c) = {ω : ‖kω‖ ≥ c|k|^{−1.01} for all k ≠ 0}, DC_* = ∪_{c>0}DC(c), and DC_♯ is the set of all ω such that ‖kω‖ ≥ c/(|k|(1+log|k|)^a) for all k ≠ 0, with some c > 0, a > 1; DC_♯ ⊂ DC_* has full measure.

**1.2 One particle: the class 𝔄_♯(v).** Let 𝔄(v) be as in [V2, Section 1]: the set of all irrational ω such that for every E ∈ Σ_ω(v) the Lyapunov exponent L(E) is positive and the acceleration of Avila at E is 1. Let h_* > 0 be a number such that v has a bounded holomorphic extension to |Im z| < h_*. For ω ∈ 𝔄(v)∩DC_♯ we use the objects of [V2, Section 11]: L(e,y), admissible radii, the open set 𝒪 = {e ∈ C : dist(e,Σ) < r₀⁺}, the function ℓ(e) = L(e,y)−2πy (y ∈ [y_a,y_b]), and on each component of 𝒪 the holomorphic function a (which is real on R; it is determined up to an additive real constant). We say that v is *reflection symmetric* if v(c_r−x) = v(x) for all x and some c_r ∈ R. Let 𝔄_♯(v) be the set of all ω ∈ 𝔄(v)∩DC_♯ with

- (A1) some admissible radius is larger than all bounded gaps of Σ_ω(v);
- (A2) v is reflection symmetric, or the function a is not constant.

In (A2) the radii are chosen as in Section 2, so that 𝒪 is connected. (A2) does not depend on this choice: two choices give the same ℓ on the smaller set, and a is holomorphic on the connected set 𝒪. *Remarks.* (i) The bounded gaps of Σ_ω(v) are shorter than 4. [As in [V2, 18.4 (iv)]: let e be the centre of a bounded gap (α,β), so (β−α)/2 = dist(e,Σ). If e = v(x) for a real x, then ‖(h_v(x)−e)δ₀‖ = √2, so dist(e,Σ) ≤ √2. If e > max v, then β ≤ max v+2 < e+2, and similarly for e < min v.] So (A1) holds if the number 4 or a larger one is admissible.
(ii) a is constant if and only if ℓ(ē) = ℓ(e) on 𝒪, i.e. L(e,−y) = L(e,y) for all e ∈ 𝒪, y ∈ [y_a,y_b]. If v is reflection symmetric, then a is constant. [For L_ω(e,y) does not change if v(x) is replaced by v(x+s) or by v(−x) and y by −y.]
(iii) If 𝔄(v) ≠ ∅, then the minimal period of v is 1. [If v = V(q·) with an integer q ≥ 2 and V 1-periodic, then L_ω(v;e,y) = L_{qω}(V;e,qy), so all accelerations are divisible by q.] So c_r is unique mod 1.
(iv) Section 9 contains classes of potentials with 𝔄_♯(v) = DC_♯, see Corollary 3. I do not know whether there are v and ω ∈ 𝔄(v)∩DC_♯ for which a is constant although v is not reflection symmetric. Numerical computations of an auditor indicate that such v exist (λ = 2, ω ≈ 0.0327, v near 4cos2πx+0.029cos6πx; `AUDIT-C-ALL-ENERGIES-GENERAL.md`, Section 7). So (A2) seems to be a real condition.

**1.3 Two particles.** Let v be real analytic and 1-periodic, E₀, 𝖼 ∈ R, τ ∈ {+1,−1}, and

  v₁(x) = v(x), v₂(x) = E₀−v(τx+𝖼) for all x ∈ R.  (1.1)

For ω ∈ R, θ = (θ₁,θ₂) ∈ R² and bounded U: Z² → R let

  H = H_{ω,θ,U} = h_{v₁}(θ₁)⊗1+1⊗h_{v₂}(θ₂)+U on ℓ²(Z²).  (1.2)

These are exactly the pairs of potentials for which [V2] has to exclude an energy, at least for the classes in Corollary 3 and for a.e. ω: for the pairs (1.1) the energy E₀ belongs to the exceptional set 𝔼(ω) of [V2] for every ω ∈ 𝔄(v)∩DC_♯, and for the other pairs from these classes 𝔼(ω) = ∅ for a.e. ω (9.6 (1) and Proposition 9.1). The case of two particles in the same potential v̂ belongs to (1.1) if v̂(x+½) = E₀−v̂(x) (τ = 1, 𝖼 = ½) or v̂(𝖼−x) = E₀−v̂(x) (τ = −1).

**Interactions.** For U: Z² → R and R ∈ {0,1,2,…}∪{∞} let U_R(n) = U(n) if |n₁−n₂| ≤ R and U_R(n) = 0 if |n₁−n₂| > R. Let C_int ≥ 3 be an integer. As in [AE, 1.1] we write U ∈ 𝒱(C_int) if

  |U(n)| ≤ C_int·e^{−|n₁−n₂|/C_int} for all n ∈ Z²;  (1.3)
  for all integers M ≥ 1, R ≥ 0 there are at most (2M+2R+1)^{C_int} different functions among the restrictions of U_R(n+·), n ∈ Z², to Q_M(0).  (1.4)

Examples ([AE, 1.1]): U(n) = u(n₁−n₂) with |u(d)| ≤ C′e^{−|d|/C′}; and all interactions of finite range, |U| ≤ 1, in the class of Bourgain and Kachkovskiy [BK, Definition 2.1]. With U also ηU, |η| ≤ 1, is in 𝒱(C_int).

*The condition on θ₂−θ₁.* For φ, φ₀ ∈ R and ω ∈ R put

  𝖽_{φ₀}(ω,φ) = inf_{j∈Z}(1+|j|)^{1.01}‖φ−φ₀+jω‖.  (1.5)

For given φ₀ and a.e. (ω,φ) this is > 0; for fixed φ ∉ φ₀+Z it is > 0 for a.e. ω. We distinguish three cases.

(R) v is reflection symmetric. Then φ₀ := −𝖼 if τ = +1, and φ₀ := 𝖼−c_r if τ = −1.
(N+) v is not reflection symmetric and τ = +1. Then φ₀ := −𝖼.
(N−) v is not reflection symmetric and τ = −1. In this case φ₀ is not defined.

A function ψ on Z² is called *polynomially bounded* if sup_n|ψ(n)|(1+|n|)^{−p} < ∞ for some p.

**Theorem 1.** Let v, E₀, 𝖼, τ, v₁, v₂ be as in (1.1), C_int ≥ 3. There is a function 𝗆: [0,1]×R → {10³,10³+1,…}∪{∞}, depending on v, 𝖼, τ, C_int only, 1-periodic in the second variable and with closed sets {𝗆 ≤ 𝗊}, such that the following holds.

(0) Let ω ∈ 𝔄_♯(v)∩[0,1]. In the cases (R) and (N+) we have 𝗆(ω,φ) < ∞ for every φ ∈ R with 𝖽_{φ₀}(ω,φ) > 0, and for every c > 0 the function 𝗆(ω,·) is bounded on {φ : 𝖽_{φ₀}(ω,φ) ≥ c}. In the case (N−) we have 𝗆(ω,φ) < ∞ for a.e. φ ∈ R.

Let U ∈ 𝒱(C_int).

(a) For every θ ∈ R² and a.e. ω ∈ [0,1] with 𝗆(ω,θ₂−θ₁) < ∞ and sup|U| ≤ exp(−𝗆(ω,θ₂−θ₁)) the spectrum of H = H_{ω,θ,U} is pure point, and every polynomially bounded ψ ≢ 0 with Hψ = Eψ, E ≠ E₀, satisfies |ψ(n)| ≤ C_ψe^{−c|n|}, c = 1/(20𝗆(ω,θ₂−θ₁)).

(b) For all (ω,φ) with 𝗆(ω,φ) < ∞ and sup|U| ≤ exp(−𝗆(ω,φ)), and for a.e. t ∈ R, the equation H_{ω,θ,U}ψ = E₀ψ, θ = (t,φ+t), has no polynomially bounded solution ψ ≢ 0.

(c) Let φ ∈ R. For a.e. (ω,t) ∈ [0,1]×R with 𝗆(ω,φ) < ∞ and sup|U| ≤ exp(−𝗆(ω,φ)) the spectrum of H = H_{ω,θ,U}, θ = (t,φ+t), is pure point, and every polynomially bounded solution ψ ≢ 0 of Hψ = Eψ, for every E ∈ R, decays exponentially, with the rate c of (a). The same is true for a.e. (ω,θ) ∈ [0,1]×R² with 𝗆(ω,θ₂−θ₁) < ∞ and sup|U| ≤ exp(−𝗆(ω,θ₂−θ₁)).

(d) (Dynamical localization.) For a.e. (ω,t) and for a.e. (ω,θ) as in (c), for all n ∈ Z² and q ≥ 1

  Σ_{m∈Z²}exp((log(1+|m|))^q)·sup_f|⟨δ_m,f(H_{ω,θ,U})δ_n⟩| < ∞,  (1.6)

where the supremum is over all Borel functions f: R → C with |f| ≤ 1. In particular sup_{s∈R}Σ_m(1+|m|)^q|⟨δ_m,e^{−isH}δ_n⟩|² < ∞ for all q > 0. Away from the energy E₀ there is more: for every θ ∈ R², for a.e. ω as in (a), for all δ > 0 and n ∈ Z²

  Σ_{m∈Z²}exp(|m|^{c₁₈})·sup_f|⟨δ_m,(f·1_{|E−E₀|≥δ})(H_{ω,θ,U})δ_n⟩| < ∞,  (1.7)

where c₁₈ > 0 depends only on C_int and on 𝗆(ω,θ₂−θ₁).

**Corollary 2.** Let v, E₀, 𝖼, τ, C_int be as in Theorem 1, and suppose that a.e. ω ∈ [0,1] belongs to 𝔄_♯(v). For every η ∈ (0,½] there is ε_η > 0, depending only on η, v, 𝖼, τ, C_int, such that for all U ∈ 𝒱(C_int) with sup|U| ≤ ε_η the following holds.
(i) For all (ω,θ) ∈ [0,1]³ outside a set of measure ≤ η the operator H_{ω,θ,U} has pure point spectrum, all its polynomially bounded generalized eigenfunctions, at all energies, decay exponentially, and (1.6) holds for all n and q.
(ii) In the cases (R) and (N+), for every φ ∈ R with ‖φ−φ₀‖ ≥ η the same is true for H_{ω,(t,φ+t),U} and all (ω,t) ∈ [0,1]² outside a set of measure ≤ η.

**Corollary 3 (potentials).** The equality 𝔄_♯(v) = DC_♯ holds for the following potentials; so for them Theorem 1 and Corollary 2 apply with every E₀, 𝖼, τ.
(i) v = λv₀, where v₀ is real analytic and 1-periodic, for every E′ ∈ R the function v₀−E′ has at most two zeros in [0,1), counted with multiplicity, and λ ≥ λ₂(v₀).
(ii) v = 2λcos2πx+f with λ > 1, where f is a real trigonometric polynomial of degree ≤ K and |f| ≤ κ on R, with a number κ = κ(λ,K) > 0.
(iii) v = 2λcos2πx+f with λ > 1, where f is real analytic and 1-periodic, |f| ≤ η₁ on |Im z| < h₁ with the numbers h₁, η₁ > 0 of [V2, Corollary 4] (they depend only on λ), and v is reflection symmetric.

**Corollary 4 (all pairs).** Let each of v₁ and v₂ be one of the potentials in Corollary 3, and C_int ≥ 3. There is a function ε₀ > 0 on a subset of full measure of [0,1]×R, depending only on v₁, v₂, C_int, such that for every U ∈ 𝒱(C_int), for a.e. ω ∈ [0,1] and for a.e. θ ∈ R² with sup|U| ≤ ε₀(ω,θ₂−θ₁) the operator H_{ω,θ,U} has pure point spectrum, all its polynomially bounded generalized eigenfunctions, at **all** energies, decay exponentially, and (1.6) holds. (So for these potentials no energy has to be excluded.) In particular this holds for two particles in the same potential v₁ = v₂.

**Remarks.** (1) *A condition on the phases is necessary at E₀.* By 1.4 below H−E₀ is unitarily equivalent to 𝖪 = h(ϑ₁)⊗1−1⊗h(ϑ₂)+W with ϑ = (θ₁,τθ₂+𝖼), W(n) = U(n₁,τn₂), h = h_v. Let U(n) = u(n₁−n₂).
– Let τ = +1 and ϑ₁−ϑ₂+pω ∈ Z for some p ∈ Z, i.e. θ₂−θ₁+𝖼−pω ∈ Z. Then ψ = 1[n₁−n₂ = p] solves 𝖪ψ = u(p)ψ. [On the line the two potentials cancel, W = u(p), and all neighbours are off the line. At a point next to the line the two neighbours on the line have opposite signs.] So for these phase differences and every θ₁ there is a bounded solution without decay, for arbitrarily small U. In (0) they are excluded, since 𝖽_{φ₀}(ω,φ) = 0.
– Let v be reflection symmetric, τ = −1, and ϑ₁+ϑ₂−c_r+pω ∈ Z. Then ψ = 1[n₁+n₂ = p] solves 𝖪ψ = u(p)ψ. This is the same example in other coordinates, see 1.4.
– Let τ = −1, U = 0 and ϑ₁−ϑ₂+pω ∈ Z, i.e. for θ = (t,φ+t): 2t+φ−𝖼+pω ∈ Z. Then ψ = 1[n₁−n₂ = p] solves 𝖪ψ = 0. For given ω, φ these t form a countable set. So "a.e. t" in (b) cannot be dropped in the cases (R) and (N−), and neither can "E ≠ E₀" in (a) (take p = 0: if θ₁+θ₂−𝖼 ∈ Z, then the solution exists for every ω).
In the case (N−) I do not know whether some φ have to be excluded.

(2) For v = 2λcos2πx, v₁ = v₂ = v we have E₀ = 0, c_r = 0, τ = −1, 𝖼 = ½ (or τ = +1, 𝖼 = ½), φ₀ = ½ mod 1. In this case Theorem 1 is contained in [AE, Theorem 1], which has weaker hypotheses (DC_* in place of DC_♯), an explicit bound for 𝗆 and a rate of decay that depends only on λ.

(3) For two particles in the same potential v̂ with v̂(x+½) = E₀−v̂(x) and equal phases, θ₂ = θ₁: here τ = +1, 𝖼 = ½, and the condition in (0) is satisfied for all ω ∈ DC_*, because ‖½+jω‖ ≥ ½‖2jω‖ for all j. So 𝗆(ω,0) < ∞ for all ω ∈ 𝔄_♯(v̂)∩[0,1], and Theorem 1 (c), (d) can be applied with φ = 0. If v̂(𝖼−x) = E₀−v̂(x), τ = −1, and v̂ is not reflection symmetric (for instance v̂ = λ(sin2πx+εsin4πx), 𝖼 = 0, ε ≠ 0), then the theorem gives the claim for a.e. φ, but not for φ = 0.

(4) As in V1, V2 and AE, the null sets depend on U.

(5) Interactions without decay in |n₁−n₂| (periodic U, for instance) are covered by [V2] away from E₀. Near E₀ they are not treated.

**1.4 The transformation.** Let τ, 𝖼, E₀ be as in (1.1), h = h_v, and (Vψ)(n₁,n₂) = (−1)^{n₂}ψ(n₁,τn₂). V is unitary, V² = 1, and |(Vψ)(n)| = |ψ(n₁,τn₂)|. A direct computation gives

  V(H_{ω,θ,U}−E₀)V^{−1} = h(ϑ₁)⊗1−1⊗h(ϑ₂)+W, ϑ = (θ₁,τθ₂+𝖼), W(n₁,n₂) = U(n₁,τn₂).  (1.8)

[Conjugation with (−1)^{n₂} changes the sign of the hopping term in the direction n₂; the hopping term is invariant under n₂ → −n₂; and v₂(θ₂+τn₂ω) = E₀−v(τθ₂+n₂ω+𝖼).] For θ = (t,φ+t) we get ϑ₁ = t, ϑ₂ = φ̂+τt with φ̂ = τφ+𝖼.

*The case (R).* If v(c_r−x) = v(x), then v(x+𝖼) = v(−x+c_r−𝖼). So the pair (1.1) with (τ,𝖼) = (+1,𝖼) is the same as the pair with (−1,c_r−𝖼), and φ₀ is the same for both. *Therefore we may and do assume τ = −1 in the case (R).* Then φ̂ = 𝖼−φ and

  ‖φ̂−c_r+jω‖ = ‖φ−φ₀−jω‖ in the case (R), ‖φ̂+jω‖ = ‖φ−φ₀+jω‖ in the case (N+).  (1.9)

So the condition 𝖽_{φ₀}(ω,φ) > 0 is the condition on φ̂ in Section 5.

**1.5 Constants.** C, c, C₁, … are positive constants. In Sections 2–4 they depend on v and ω only (in 3.4 and in Lemma 4.4 also on i); in Sections 5–7 also on C_int, on the integer i ≥ i(ω) of Section 5 (i(ω) is the number in Proposition 3.4), and on c₀ or m₁, see there. In Section 8 the dependence on ω and φ matters; there it is discussed. We put

  D_max = 2sup|v|+5, b = 0.95, ϖ = 1/960, γ_M = ½γ₃(1+M^{−ϖ}), c₃ = (20/21)^{48} = 0.0961…,

where γ₃ = 1/i is fixed in (3.8). The letter κ is a sign in Section 2, the exponent (3.1) in Sections 3–8, and a bound for f in Corollary 3 (ii) and in 9.3.

**1.6 What is used from the earlier texts.** From V2:
- all of Sections 11–15 (one particle: Lyapunov exponent near Σ, break points, windows, phases of bad windows, boxes, exponentially small gaps), parts of Section 16 (flatness) and the proof of [V2, Prop. 17.1]; the changes are written out in Sections 2 and 3;
- 5.1–5.2: for a real operator H on ℓ²(Z²) that is the sum of a potential and of a hopping term, 𝒥_{M,γ}(x;H,E) = min{‖(H−E)g−δ_x‖²+e^{−2γM−2M^b}‖g‖² : g real, supp g ⊂ Q_M(x)}; x is M-good if 𝒥_{M,γ_M} ≤ e^{−2γ_MM}, fairly M-good if 𝒥_{M,γ_M} ≤ 2e^{−2γ_MM}, weakly M-good if there is a real g, supp g ⊂ Q_M(x), with ‖(H−E)g−δ_x‖ ≤ 2e^{−γ_MM}, ‖g‖ ≤ 2e^{M^b}; the rules [V2, (5.1)–(5.4), Lemma 5.2];
- [V2, (6.1)]: if n is weakly M-good for (H,E), then |u(n)| ≤ 2e^{M^b}‖1_{Q_M(n)}(H−E)u‖+2e^{−γ_MM}‖u‖ for all u ∈ ℓ²(Z²) (the proof there gives this form, since supp g ⊂ Q_M(n)); [V2, Lemmas 6.1–6.4] (Cartan, Wegner, decay, goodness at the next scale), the proof of [V2, Lemma 7.1], the proof of [V2, Prop. 8.1], and [V2, 9.2] (generalized eigenfunctions);
- (Q5) of V2: Bourgain–Kachkovskiy, arXiv:1811.09692v2, Theorem 5.1 and Remark 5.2;
- only in Section 9: [V2, Theorems 2, 3, 18.1, 18.3, 18.4], and [V2′, Theorem 2] (interactions of infinite range and dynamical localization, for pairs without the symmetry (1.1)). Theorem 1 and Corollary 2 do not use this.

*Remark.* In V2 these rules are stated for the operators Δ+V, where Δ is the sum over the four neighbours. The operators 𝖪 have the hopping term Δ₁−Δ₂. Conjugation with (−1)^{n₂} transforms 𝖪 into Δ+V with the same potential, and it changes neither 𝒥 nor the properties good, fairly good, weakly good, nor |ψ|. So all statements of [V2, Sections 5–9] can be used for 𝖪.

From AE: Lemmas 5.1, 5.2, 5.3 (on holomorphic functions, they do not refer to operators), Lemma 7.1 (decay with two window sizes), and the plan of the proof (Sections 6–8 there), which is followed here with other one-particle input.

**1.7 Plan.** In [AE] the case v = 2λcos2πx is treated. The proof there uses the special potential at four places: (i) the large deviation estimate for the operator without interaction near the energy 0; (ii) explicit eigenfunctions of h at every non-resonant phase, taken from the literature on the almost Mathieu operator; (iii) a lower bound for the slopes of the eigenvalues as functions of the phase; (iv) the identity cos x+cos y = 2cos½(x+y)cos½(x−y), which makes the flat block exactly linear in the variable sin(πs)/π. Here these are replaced by:
- Section 2: a flatness estimate for the curves ϑ_±, [V2, Prop. 16.2], with an additional parameter 𝔬, the distance to the resonance; Section 3: the constants c_ς in the phases of bad windows for different windows are linked by translations, and in the symmetric case also by the reflection; this gives the large deviation estimate for H₀ off the resonances (Proposition 3.4);
- Section 4: localization of h(x) for all x in explicit sets 𝒯(m₁) with quantitative centres, a lower bound e^{−Cm} for the distances of the eigenvalues, and the lower bound |g_a| ≥ e^{−m} for the slopes g_a = Σ_nv′(x+nω)ψ_a(n)². The last one is the main new point: a small slope would, by first-order perturbation theory, produce two bad windows with too large losses at two neighbouring points, which is excluded by the two zeros of the cluster function;
- Section 6: the flat block is diagonal for every v, by the orthogonality of the eigenfunctions (6.7), and its nonlinear part is O(|s|³), which is small enough.
Sections 5, 7 and 8 are parallel to [AE, Sections 4, 7, 8].

## 2. Flatness with an offset

In Sections 2–4 v is as in 1.2, h(x) = h_v(x), and ω ∈ 𝔄_♯(v) is fixed. We use the notation and the results of [V2, Sections 11–15] for this v and ω, with an admissible radius r₀ that is larger than all bounded gaps of Σ (condition (A1)) and with admissible radii r₀ < r₀⁺ < r₀⁺⁺. Then 𝒪 = {e ∈ C : dist(e,Σ) < r₀⁺} is connected. So there are one function a and one pair of functions ϑ_ς, ς ∈ {+1,−1}; they are holomorphic (a in 𝒪, ϑ_ς in 𝒪⁺) and α-Hölder up to 𝒪∩R, a is real on R, and by [V2, (11.6)]

  ϑ_ς(x) = ς(𝒩(x)−1)/2+a(x)+iς l(x)/2π for x ∈ 𝒪∩R, ϑ₊+ϑ₋ = 2a on 𝒪⁺.  (2.1)

Here l ≥ 0 is the function of [V2, Lemma 11.3]: l is α-Hölder on 𝒪∩R and l(x) = 0 ⇔ x ∈ Σ. 𝒪∩R is an open interval that contains [min Σ,max Σ]. The letters C, c denote positive constants that depend on v and ω only.

For d ∈ R, μ ∈ [−1,1], β ∈ R and signs ς, ς̃ we define the *offset*

  off(d,μ,β;ς,ς̃) = max(|d|,|μ−1|,|β|) if ς̃ = ς,
  off(d,μ,β;ς,ς̃) = max(|d|,|μ+1|,|β−2a₀|) if ς̃ = −ς and a is constant, a ≡ a₀,  (2.2)
  off(d,μ,β;ς,ς̃) = 1 if ς̃ = −ς and a is not constant.

It measures how far the relation ϑ_ς̃(z−d) = μϑ_ς(z)+β is from an identity. (The identities are ϑ_ς = ϑ_ς and, if a ≡ a₀, ϑ_{−ς} = −ϑ_ς+2a₀.) Let D_max = 2sup|v|+5 and B₁ = 2+35/(2α).

**Proposition 2.1.** There is a constant C_F with the following property. Let |d| ≤ D_max, μ ∈ [−1,1], β ∈ R, ς, ς̃ ∈ {+1,−1}, 0 < p ≤ 1/2, 0 < ε ≤ 1/2,

  X = {x ∈ Σ : x−d ∈ 𝒪, l(x−d) ≤ ε, |Re ϑ_ς̃(x−d)−β−μRe ϑ_ς(x)| ≤ ε},

and 𝔬 = min{1,off(d,μ,β;ς,ς̃)} > 0. If ν(X) ≥ p, then log(1/ε) ≤ C_F(1+log(1/𝔬))²(log(1/p))^{B₁}.

This is [V2, Prop. 16.2] for the pair v, −v near the exceptional energy 0, with a control of the constant in terms of the offset. We first prove the lower bound that replaces the compactness argument at the end of that proof.

**Lemma 2.2.** Let C_β ≥ 1. There is c₈ ∈ (0,1), depending on C_β, such that the following holds. Let κ, κ̃ be signs, |d| ≤ D_max, μ ∈ [−1,1], |β*| ≤ C_β, let x₀ be real with dist(x₀,Σ) ≤ r₀/8, dist(x₀−d,Σ) ≤ r₀/8, and Y ∈ [r₀/16,r₀/8]. Then Ψ(z) = ϑ_κ̃(z−d)−μϑ_κ(z)−β* satisfies

  sup{|Ψ(z)| : |z−x₀−iY| ≤ Y/16} ≥ c₈·min{1,off*(d,μ,β*;κ,κ̃)},

where off* is defined by (2.2) with the value ∞ instead of 1 in the last line.

Proof. The parameters (d,μ,β*,x₀,Y) run through a compact set, and the supremum s is a continuous function of them.

*(1) If s = 0, then off\* = 0.* Let 𝒢 = 𝒪∩(𝒪+d). Vertical sections of 𝒪 are intervals symmetric to R and 𝒪∩R is an interval; so 𝒢 has the same properties, and 𝒢⁺ is connected. It contains the disc in question. So s = 0 implies ϑ_κ̃(z−d) = μϑ_κ(z)+β\* on 𝒢⁺ and, by continuity, on 𝒢∩R = (j₋,j₊). The imaginary parts give κ̃l(x−d) = μκl(x) on (j₋,j₊). If μ = 0, then ϑ_κ̃ is constant on 𝒢⁺−d, hence on 𝒪⁺, and l = 0 on 𝒪∩R by (2.1); this is false to the left of Σ. So μ ≠ 0, and Σ and Σ+d coincide in (j₋,j₊). A point x₁ ∈ Σ with |x₁−x₀| ≤ r₀/8 has dist(x₁−d,Σ) ≤ r₀/4, so x₁ ∈ (j₋,j₊). The number j₋ is the larger one of min Σ−r₀⁺ and min Σ+d−r₀⁺, and every x ∈ Σ∩(j₋,j₊) is in Σ+d, so x ≥ j₋+r₀⁺; similarly x ≤ j₊−r₀⁺. So the smallest point x of the compact set Σ∩(j₋,j₊) satisfies (x−r₀,x)∩Σ = ∅. As r₀ is larger than all bounded gaps, x = min Σ, and as x ∈ Σ+d is also the smallest point of Σ+d in (j₋,j₊), the same argument for Σ+d gives x = min Σ+d. Hence d = 0 and 𝒢 = 𝒪. Now the real parts give

  κ̃(𝒩(x)−1)/2+a(x) = μκ(𝒩(x)−1)/2+μa(x)+β* on 𝒪∩R.

To the left of Σ we have 𝒩 = 0; so (1−μ)a is constant there and hence everywhere. Therefore (κ̃−μκ)𝒩 is constant on 𝒪∩R, and μ = κκ̃. If κ̃ = κ, then μ = 1, β* = 0. If κ̃ = −κ, then μ = −1, 2a = β*, so a is constant and β* = 2a₀. In both cases off* = 0.

*(2) Linear independence.* If c₁ϑ_κ′+c₂ϑ_κ+c₃ ≡ 0 on a nonempty open subset of 𝒪⁺ with real c_i, then c₁ = c₂ = c₃ = 0. Otherwise the identity holds on 𝒪⁺ and (c₁,c₂) ≠ 0, so ϑ_κ is the restriction of an entire function (a constant, or a solution of a linear differential equation with constant coefficients). Then Re ϑ_κ is real analytic on 𝒪∩R, and so is 𝒩 by (2.1). But 𝒩 = 0 to the left of Σ and 𝒩 = 1 to the right of Σ, a contradiction.

*(3) Near the zeros.* By (1) and compactness s ≥ c(r) > 0 if off* ≥ r, for every r > 0. Let off* < r with a small r. Then κ̃ = κ, or κ̃ = −κ and a ≡ a₀. In the first case put δ₁ = 1−μ, δ₂ = β*, in the second case δ₁ = 1+μ, δ₂ = 2a₀−β*, using ϑ_{−κ} = −ϑ_κ+2a₀. Then

  Ψ(z) = [ϑ_κ(z−d)−ϑ_κ(z)]+δ₁ϑ_κ(z)−δ₂, resp. Ψ(z) = −[ϑ_κ(z−d)−ϑ_κ(z)]−δ₁ϑ_κ(z)+δ₂.

[Second case: ϑ_{−κ}(z−d)−μϑ_κ(z)−β\* = −ϑ_κ(z−d)+2a₀+(1−δ₁)ϑ_κ(z)−2a₀+δ₂.] On the discs in question |ϑ_κ(z−d)−ϑ_κ(z)+dϑ_κ′(z)| ≤ Cd². By (2) and compactness (in (d,δ₁,δ₂) with maximum norm 1, x₀ and Y) the supremum of |−dϑ_κ′+δ₁ϑ_κ−δ₂| over the disc is ≥ c·max(|d|,|δ₁|,|δ₂|) = c·off\*. So s ≥ c·off\*−C(off\*)² ≥ (c/2)off\* if r is small. ∎

**Proof of Proposition 2.1.** We follow the proof of [V2, Prop. 16.2] and write out what is different. Let A = log(1/ε), 𝓛 = log(1/p)+log A. The claim is trivial if A ≤ C; so let A ≥ C and 𝓛 ≥ 1. With a large constant C₂ let

  k₁ = ⌈C₂𝓛²⌉, R = (C₂³𝓛⁵)^{−1/(2α)}, n = ⌈A/(2γ₁)⌉.

We show

  A ≤ C(1+log(1/𝔬))𝓛^{B₁}.  (2.3)

This implies the claim: if log A ≤ log(1/p), then 𝓛 ≤ 2log(1/p). If log A > log(1/p), then A ≤ C(1+log(1/𝔬))(2log A)^{B₁} ≤ C′(1+log(1/𝔬))A^{1/2}, so A ≤ C(1+log(1/𝔬))², and log(1/p) ≥ log 2. We may assume that A ≥ C₃𝓛² with C₃ large depending on C₂, because otherwise (2.3) holds.

*Step 0 (the wrong slope).* Let μ̂ = ςς̃μ ∈ [−1,1]. By (2.1)

  Re ϑ_ς̃(x−d)−μRe ϑ_ς(x) = (ς̃/2)[𝒩(x−d)−μ̂𝒩(x)]+[a(x−d)−μa(x)]+const.  (2.4)

Let μ̂ ≤ −1/2. For x < x′ the first bracket increases from x to x′ at least by ½(𝒩(x′)−𝒩(x)). So for x < x′ in X

  ¼(𝒩(x′)−𝒩(x)) ≤ 2ε+|[a(x′−d)−μa(x′)]−[a(x−d)−μa(x)]|.  (2.5)

(α) Let ς̃ = ς and a ≡ a₀. Then 𝒩(X) lies in an interval of length ≤ 8ε. Since 𝒩 is continuous, the image of ν under 𝒩 is Lebesgue measure on [0,1]; so p ≤ ν(X) ≤ 8ε and A ≤ log(8/p). This gives the claim.
(β) Let ς̃ = −ς, so μ = −μ̂ ≥ 1/2, and put ϱ = max(|d|,|1−μ|). For x ∈ X the points x, x−d are in a fixed compact subset of 𝒪 if A ≥ C (l is continuous and vanishes only on Σ). So |a(x−d)−μa(x)| ≤ |a(x−d)−a(x)|+|1−μ||a(x)| ≤ Cϱ, if ϱ is small, and by (2.5) 𝒩(X) lies in an interval of length ≤ 8ε+Cϱ. There is a constant c₁ > 0 such that ϱ ≤ c₁p implies p ≤ 8ε+p/2, hence A ≤ log(16/p). So in case (β) we may assume

  ϱ = max(|d|,|1−μ|) > c₁p.  (2.6)

*Step 1 (localization, two families of gaps).* As in [V2, Step 1] there is a real x₀ such that X₀ = X∩[x₀−R/16,x₀+R/16] is compact, ν(X₀) ≥ cRp, dist(x₀,Σ) ≤ r₀/8, dist(x₀−d,Σ) ≤ r₀/8 and D(x₀,r₀/2) ⊂ 𝒢 = 𝒪∩(𝒪+d). Let I₀ = (x₀−2R,x₀+2R). There are two families of gaps, the gaps G_k of Σ and the gaps G_k+d of Σ+d. As in [V2] at most one gap of order ≤ 4k₁ of each family meets I₀, because 𝒩 varies by at most CR^α on intervals of length 6R, and this is smaller than the difference of the values of 𝒩 on two different gaps of order ≤ 4k₁ ([V2, (15.3)]) if C₂ is large. Let G′ be this gap of the first family, 𝔫′ the value of 𝒩 on it, G′′+d this gap of the second family, 𝔫″ the value of 𝒩 on G′′ (𝔫′ = 1/2, resp. 𝔫″ = 1/2, if there is no such gap). *If |d| ≤ R we choose them in a correlated way*: let G′ be the gap of order ≤ 4k₁ that meets the longer interval I₀⁺ = (x₀−3R,x₀+3R); there is at most one. Put G′′ = G′, 𝔫″ = 𝔫′. If G_k+d, |k| ≤ 4k₁, meets I₀, then G_k meets I₀−d ⊂ I₀⁺, so G_k = G′ = G′′. So in all cases G′ and G′′+d are the only members of order ≤ 4k₁ of the two families that can meet I₀; this is all that is used below. We have

  𝔫″ = 𝔫′ if |d| ≤ R.  (2.7)

*Step 2 (a holomorphic function that is small on X₀).* For z ∈ 𝒢⁺, and on 𝒢∩R by continuity, let 𝗏(z) = w(z)−ℓ̂(z)−iπ(1−𝔫′) and 𝗏₂(z) = w(z−d)−ℓ̂(z−d)−iπ(1−𝔫″). By [V2, (11.4)] on R

  𝗏(x) = l(x)+iπ(𝔫′−𝒩(x)), 𝗏₂(x) = l(x−d)+iπ(𝔫″−𝒩(x−d)).

From ϑ_κ = κ(i/2π)(w−ℓ̂)+a we get for all signs κ, κ̃ and all real β*

  −2πiκ̃(ϑ_κ̃(z−d)−μϑ_κ(z)−β*) = 𝗏₂−κκ̃μ𝗏+i[π(1−𝔫″)−κκ̃μπ(1−𝔫′)−2πκ̃(a(z−d)−μa(z)−β*)].  (2.8)

For (κ,κ̃,β*) = (ς,ς̃,β) we call this function G = 𝗏₂−μ̂𝗏+c′(z). The function c′ is holomorphic in 𝒢 and purely imaginary on 𝒢∩R. As X ≠ ∅, |β| ≤ C, so |c′| ≤ C. For x ∈ X we have l(x) = 0 and l(x−d) ≤ ε, so |G(x)| ≤ 13e^{−A}.

*Steps 3–7.* Let Π = ∏_{ς₁,ς₂=±1}(ς₁𝗏₂+ς₂μ̂𝗏+c′). Steps 3–7 of [V2, Prop. 16.2] apply without change (the second family of gaps is G_k+d; the labels of its members that meet I₀ satisfy {kω} ∈ 𝒩(I₀−d), an interval of length ≤ CR^α). The result is, as in [V2, (16.7)]: for one choice of the signs ς₁, ς₂ the function Q = ς₁𝗏₂+ς₂μ̂𝗏+c′ satisfies

  |Q| ≤ C exp(−cR⁷A/𝓛) on D(x₀+iY,Y/8) for some Y ∈ [r₀/16,r₀/8).  (2.9)

*Step 8 (lower bound).* Put κ̃ = ς₁ς̃, κ = −ς₂ς. Then κκ̃μ = −ς₁ς₂μ̂, and a comparison with (2.8) shows that ς₁Q is the function (2.8) with

  β* = β+(κ̃/2)[(ς₁−1)(1−𝔫″)−ς₁(1+ς₂)μ̂(1−𝔫′)], |β*| ≤ C.  (2.10)

[The coefficient of a(z−d)−μa(z) in ς₁c′ is −2πiς₁ς̃ = −2πiκ̃. For the constants: 2πκ̃β* = 2πκ̃β+ς₁[π(1−𝔫″)−μ̂π(1−𝔫′)]−π(1−𝔫″)−ς₁ς₂μ̂π(1−𝔫′).] By Lemma 2.2, |Q| ≥ 2πc₈min{1,off*(d,μ,β*;κ,κ̃)} somewhere in the disc of (2.9). We show in all cases

  min{1,off*(d,μ,β*;κ,κ̃)} ≥ c·min{𝔬,R,p}.  (2.11)

- (ς₁,ς₂) = (1,−1). Then κ̃ = ς̃, κ = ς, β* = β, and off* ≥ 𝔬.
- (ς₁,ς₂) = (−1,1). Then κ̃ = −ς̃, κ = −ς. If |d| > R, then off\* ≥ |d| > R. If |d| ≤ R, then by (2.7) β\*−β = ς̃(1−μ̂)(1−𝔫′), so |β\*−β| ≤ |1−μ̂| = |μ−ςς̃|. If ς̃ = ς, or if ς̃ = −ς and a ≡ a₀, then off\* contains the term |μ−ςς̃|, and |β−β_z| ≤ |β\*−β_z|+|μ−ςς̃| with β_z = 0, resp. β_z = 2a₀; so off\* ≥ ½off(d,μ,β;ς,ς̃) ≥ ½𝔬. If ς̃ = −ς and a is not constant, off\* = ∞.
- ς₁ = ς₂. Then κκ̃ = −ςς̃, and off* ≥ max(|d|,|μ+ςς̃|) = max(|d|,|1+μ̂|). If μ̂ > −1/2, this is ≥ 1/2. Let μ̂ ≤ −1/2. If ς̃ = ς, then κ̃ = −κ, and we are in case (α), which has been settled, or a is not constant and off* = ∞. If ς̃ = −ς, then |1+μ̂| = |1−μ|, and off* ≥ ϱ > c₁p by (2.6).

By (2.9) and (2.11), R⁷A/𝓛 ≤ C(1+log(1/𝔬)+log(1/R)+log(1/p)) ≤ C(1+log(1/𝔬))𝓛, because log(1/R) ≤ C𝓛. As R^{−7} = (C₂³𝓛⁵)^{7/(2α)} = C𝓛^{35/(2α)}, this is (2.3). ∎

## 3. The constants in the phases of bad windows, and large deviations without interaction

**3.1 Recollection.** Let c_A, C₉, C₁₃, C₁₅ = 8/c₂, C₁₆, K_n, y_±, loss_B, … be as in [V2, Sections 11–13]. We fix once and for all

  ϱ₁ = c_A/(8(B₁+2)), κ = 2ϱ₁;  (3.1)

so κ < c_A/100 (here α ≤ 1/2 is used, see [V2, Lemma 11.4]), and the results of [V2, Sections 13, 14] can be used with this κ. For a window size m ≥ C put, as there, M₃ = m^κ, r′ = e^{−3M₃}, r″ = e^{−C₁₃M₃}, r_* = r_*(m) = e^{−C₁₆M₃}, ε_m = exp(−m^{c_A/2}), N_m = ⌈exp(m^{c_A})⌉, η_m = C₉K_{N_m}/N_m ≤ exp(−m^{c_A}/2). We may assume C₁₆ ≥ C₁₃+1. The *windows* 𝖡_n = [n−m,n+m] are the W_n of [V2]; 𝖡_n is bad at (θ,e), θ, e real, dist(e,Σ) ≤ r₀⁺, if loss_{𝖡_n}(θ,e) ≥ m^{1/2}, and good otherwise. 𝖡_n is bad at (θ,e) iff 𝖡₀ is bad at (θ+nω,e).

A *centre* is a pair (θ₀,e₀) of real numbers with dist(e₀,Σ) ≤ r₀ such that 𝖡₀ is bad at (θ₀,e₀). To a centre belong ([V2, 13.4, 13.5]) a block Λ with [−m,m] ⊂ Λ ⊂ [−7m,7m], a cluster function F(z,e), a radius r₁ ∈ [r′/8,r′/4], a number n₀ ∈ {1,2}, n₀ different *types* ς ∈ {+1,−1}, and a real number c_ς for each of them. F(·,e) has exactly n₀ zeros in D(θ₀,r₁) for e ∈ D(e₀,r″); let P(z,e) be the product of the factors z−ζ over these zeros ζ. It is a polynomial in z of degree n₀ whose coefficients are holomorphic functions of e ∈ D(e₀,r″), and |P(z,e)| ≤ 4 for |z−θ₀| ≤ 1. The proof of [V2, Lemma 13.5] gives

- (3.2) if |e−e₀| < r″/2 and Im e ≥ 2C₁₅η_m, then F(·,e) has for each of the n₀ types ς exactly one zero ζ_ς(e) in D(θ₀,r₁) with |Im ζ_ς(e)−y_ς(e)| < 2η_m, and |ζ_ς(e)−ϑ_ς(e)−c_ς| ≤ η_m^{1/2}; these are all zeros in D(θ₀,r₁);
- (3.3) if e is real, |e−e₀| ≤ r″/4, |z−θ₀| ≤ 1, then |P(z,e)−∏_ς(z−ϑ_ς(e)−c_ς)| ≤ Cη_m^α;
- (3.4) if θ, e are real, |θ−θ₀| ≤ r_\*, |e−e₀| ≤ r_\*, and 𝖡₀ is bad at (θ,e), then |θ−Re ϑ_ς(e)−c_ς| ≤ ε_m for one of the types ς, and l(e) ≤ 2πε_m.

We also need a sharp form of [V2, Lemma 13.4 (c)] and of [V2, Lemma 13.2]:

- (3.5) if θ, e are real, |θ−θ₀| ≤ r₁/2, |e−e₀| < r″, then |P(θ,e)| ≤ exp(−loss_{𝖡₀}(θ,e)+CM₃);
- (3.6) let φ be a real function on [n−m−1,n+m+1], f = (h(θ)−e)φ on 𝖡_n, θ, e real, dist(e,Σ) ≤ r₀⁺, H = loss_{𝖡_n}(θ,e). Then |φ(n)| ≤ e^H(4e^{−γm+K_m}max{|φ(j)| : |j−n| ∈ {m,m+1}}+(4m+2)e^{2K_m}max_{𝖡_n}|f|).

[(3.5): this is Step 5 of the proof of [V2, Lemma 13.4] with loss_{𝖡₀}(θ,e) instead of m^{1/2}. The loss of Λ is ≥ loss_{𝖡₀}(θ,e)−2K_{15m}, so |F(θ,e)| ≤ exp(|Λ|L(e₀)+1−loss_{𝖡₀}(θ,e)+2K_{15m}); by (13.4) there and the minimum principle the product of the Blaschke factors of the n₀ zeros for the disc D(θ₀,r₁) is ≤ exp(−loss_{𝖡₀}(θ,e)+CM₃) at θ; each factor has modulus ≥ |θ−ζ|/(2r₁) ≥ |θ−ζ|. (3.6): this is the proof of [V2, Lemma 13.2] with |P_Λ| ≥ ½e^{(2m+1)L(e)−H}.]

For complex z let ‖z‖ = min_{k∈Z}|z−k|.

**3.2 The mass lemma with two blocks.**

**Lemma 3.1.** After an enlargement of the constant C₉ the following is true. Let dist(e,Σ) ≤ r₀⁺, let Λ₁, Λ₂ ⊂ Z be intervals with |Λ_i| ≤ m′, m′ ≥ C₉, N ≥ C₉m′ an integer, H ≥ 1, M₁ ≥ C₉(H+K_N), C₉K_N/N ≤ η ≤ (y_b−y_a)/4, |y\*| ≤ y_a, z₁, z₂ ∈ C, |Im z_i−y\*| ≤ η/2. Suppose
(i) loss_{Λ_i}(ζ,e) ≥ log(1/t)−H for i = 1,2, all t ∈ [e^{−M₁},e^{−M₁/C₉}] and |ζ−z_i| < 2t;
(ii) ‖z₁−z₂−jω‖ ≥ 2e^{−M₁/C₉} for all j ∈ Z with (Λ₁+j)∩Λ₂ ≠ ∅.
Then y₊(e) and y₋(e) both lie in (y\*−2η,y\*+2η).

Proof. This is the proof of [V2, Lemma 12.1] with q = 2; only part (2) of that proof has to be changed. Let 𝖨 be the set of all p = (i,j), i ∈ {1,2}, j+Λ_i ⊂ [0,N−1]; so |𝖨| ≥ 2(N−m′). For p ∈ 𝖨 let ẑ_p = z_i−jω mod 1. Let D = D(z,t), t ∈ [e^{−M₁},e^{−θ₁M₁}], contain the points ẑ_p of n(D) ≥ 1 elements p ∈ 𝖨; recall 1/C₉ ≤ θ₁. *The n(D) intervals j+Λ_i that belong to them are pairwise disjoint.* Let (i,j) ≠ (i′,j′) be two of them. If i = i′, then 0 < |j−j′| < N and ‖(j−j′)ω‖ < 2t ≤ 2e^{−θ₁C₉K_N}, which is smaller than cN^{−1.01} if C₉ is large; this is impossible. If i = 1, i′ = 2, then ‖z₁−z₂−(j−j′)ω‖ < 2t ≤ 2e^{−M₁/C₉}, so by (ii) (Λ₁+j−j′)∩Λ₂ = ∅, i.e. (j+Λ₁)∩(j′+Λ₂) = ∅. Now loss_{j+Λ_i}(ζ,e) = loss_{Λ_i}(ζ+jω+k,e) ≥ log(1/t)−H for ζ ∈ D and a suitable k ∈ Z by (i), and the rest of [0,N−1] consists of at most n(D)+1 intervals with loss ≥ −K_N each. By [V2, (11.7)] this gives (12.3) of [V2]. Parts (1), (3), (4) of the proof are unchanged. The conclusion is that the total increase of the slope of L(e,·) in (y\*−2η,y\*+2η) is at least 4π, and by [V2, (11.3)] this means that both break points are in this interval. ∎

**3.3 Identification of the constants.** If v(c_r−x) = v(x) for all x, then L(e,−y) = L(e,y) for all e ∈ C and |y| < h_*, and

  loss_{−Λ}(c_r−z,e) = loss_Λ(z,e), a ≡ a₀ is constant, y₋(e) = −y₊(e).  (3.7)

[Let 𝖲 = [[0,1],[1,0]]. We have A_e(z)^{−1} = 𝖲A_e(z)𝖲 and A_e(c_r−z−jω) = A_e(z+jω). So M_{−Λ}(c_r−z,e) is the product of the factors of M_Λ(z,e) in the reversed order, which is 𝖲M_Λ(z,e)^{−1}𝖲, and a matrix of determinant 1 and its inverse have the same norm. This gives the first statement and L(e,−y) = L(e,y). With [V2, (11.1)] ℓ(ē) = ℓ(e), so 𝓦−𝓦^♯ is a constant and a is constant; and y₋(e) = −l(ē)/2π = −l(e)/2π.]

**Lemma 3.2.** Let m be large, let (θ₀,e₀), (θ₀′,e₀′) be two centres with |e₀−e₀′| ≤ 3r_\*, with types ς and constants c_ς, resp. types ς and constants c′\_ς.
(a) If both centres have the type ς, then ‖c_ς−c′\_ς−jω‖ ≤ ε_m for some integer j, |j| ≤ 14m. More precisely, for e₁ = e₀+2iC₁₅η_m the zeros ζ, ζ′ of type ς of the two cluster functions F(·,e₁), F′(·,e₁) satisfy ‖ζ−ζ′−jω‖ ≤ 2e^{−γm/C₉}.
(b) Let v(c_r−x) = v(x). If the first centre has the type ς and the second one the type −ς, then ‖c_ς+c′_{−ς}+2a₀−c_r−jω‖ ≤ ε_m for some integer j, |j| ≤ 14m.

Proof. We have |e₁−e₀|, |e₁−e₀′| ≤ 3r_*+2C₁₅η_m < r″/2, because C₁₆ > C₁₃. So (3.2) holds at e₁ for both centres.

(a) Let Λ, Λ′ be the two blocks. Suppose ‖ζ−ζ′−jω‖ > 2e^{−γm/C₉} for all |j| ≤ 14m. If (Λ+j)∩Λ′ ≠ ∅, then |j| ≤ 14m. We apply Lemma 3.1 with e = e₁, z₁ = ζ, Λ₁ = Λ, z₂ = ζ′, Λ₂ = Λ′, m′ = 15m, N = N_m, M₁ = γm, H = 20M₃, y* = y_ς(e₁), η = 4η_m. The assumption (i) is [V2, Lemma 13.4 (b)] for one zero, applied to the disc of radius t around the midpoint of the two points, (ii) holds by our supposition, |Im ζ−y*|, |Im ζ′−y*| < 2η_m = η/2 by (3.2), and the inequalities between the parameters hold for m large, see [V2, 13.4]. So y₊(e₁) and y₋(e₁) are both at distance < 8η_m from y_ς(e₁), and y₊(e₁)−y₋(e₁) < 8η_m. But by [V2, Lemma 11.5] y₊(e₁)−y₋(e₁) ≥ c₂·2C₁₅η_m = 16η_m, a contradiction. So ‖ζ−ζ′−jω‖ ≤ 2e^{−γm/C₉} for some |j| ≤ 14m, and by (3.2) ‖c_ς−c′_ς−jω‖ ≤ 2e^{−γm/C₉}+2η_m^{1/2} ≤ ε_m.

(b) Let ζ be the zero of type ς of F(·,e₁) and ζ′ the zero of type −ς of F′(·,e₁). By (3.7) the point c_r−ζ and the block −Λ have the property (i) of Lemma 3.1 (with e = e₁) because ζ and Λ have it, and |Im(c_r−ζ)−y_{−ς}(e₁)| = |−Im ζ+y_ς(e₁)| < 2η_m. As in (a), with z₁ = c_r−ζ, Λ₁ = −Λ, z₂ = ζ′, Λ₂ = Λ′, y* = y_{−ς}(e₁), we get ‖c_r−ζ−ζ′−jω‖ ≤ 2e^{−γm/C₉} for some |j| ≤ 14m. By (3.2) and ϑ_ς+ϑ_{−ς} = 2a₀ we have |ζ+ζ′−2a₀−c_ς−c′_{−ς}| ≤ 2η_m^{1/2}. So the claim holds with −j. ∎

**Lemma 3.3 (two bad windows on one orbit).** Let m be large, x, e real, dist(e,Σ) ≤ r₀, and let n₁, n₂ be integers with 14m < |n₁−n₂| ≤ exp(m^κ) such that 𝖡_{n₁} and 𝖡_{n₂} are bad at (x,e). Then the centres (x+n₁ω,e), (x+n₂ω,e) have n₀ = 1, and their types are different; let (ς,c₁), (−ς,c₂) be the types and constants. Moreover:
(a) |(n₁−n₂)ω−(c₁−c₂)−ς(𝒩(e′)−1)| ≤ 2ε_m for all real x′, e′ with |x′−x| ≤ r_\*, |e′−e| ≤ r_\* for which 𝖡_{n₁} and 𝖡_{n₂} are both bad at (x′,e′);
(b) if v(c_r−x) = v(x), then ‖2x−c_r+jω‖ ≤ 3ε_m for some integer j with |j−n₁−n₂| ≤ 14m.

Proof. Suppose that the two centres have a common type ς. By Lemma 3.2 (a) with e₀ = e₀′ = e there are ζ ∈ D(x+n₁ω,r′/4), ζ′ ∈ D(x+n₂ω,r′/4) and |j| ≤ 14m with ‖ζ−ζ′−jω‖ ≤ 2e^{−γm/C₉}. So ‖(n₁−n₂−j)ω‖ ≤ r′ = e^{−3m^κ}. But 0 < |n₁−n₂−j| ≤ 2exp(m^κ), so ‖(n₁−n₂−j)ω‖ ≥ c·exp(−1.01m^κ), a contradiction. Hence the sets of types are disjoint, and n₀ = 1 for both.
(a) By (3.4) |x′+n₁ω−Re ϑ_ς(e′)−c₁| ≤ ε_m and |x′+n₂ω−Re ϑ_{−ς}(e′)−c₂| ≤ ε_m. Subtract and use Re ϑ_ς−Re ϑ_{−ς} = ς(𝒩−1), see (2.1).
(b) Add the two relations for (x′,e′) = (x,e): |2x+(n₁+n₂)ω−2a₀−c₁−c₂| ≤ 2ε_m. By Lemma 3.2 (b) ‖c₁+c₂+2a₀−c_r−j′ω‖ ≤ ε_m with |j′| ≤ 14m. ∎

**3.4 Large deviations.** For x, y ∈ R let

  K_{x,y} = h(x)⊗1−1⊗h(y) on ℓ²(Z²).

All notions and facts of [V2, Sections 5, 6] (the function 𝒥_{M,γ}, good sites, …) are used also for real operators of the form K = Δ₁−Δ₂+V, where Δ_i is the sum over the two neighbours in the direction i. Conjugation with (−1)^{n₂} transforms K into Δ+V, and it does not change supports, norms and the vectors ±δ_n. For M ≥ 1, 𝔬 > 0 let

  𝔉_M(𝔬) = {(x,y) ∈ R² : ‖x−y+jω‖ ≤ 𝔬 for some integer j, |j| ≤ 2M}, if v is not reflection symmetric,
  𝔉_M(𝔬) = {(x,y) ∈ R² : ‖x−y+jω‖ ≤ 𝔬 or ‖x+y−c_r+jω‖ ≤ 𝔬 for some integer j, |j| ≤ 2M}, if v(c_r−x) = v(x).

Let i ≥ 10³ be an integer and

  γ₃ = ϱ₀ = 1/i, σ₀ = 1/(2i).  (3.8)

**(F)_M** For all d, 𝔬 with |d| ≤ D_max, exp(−M^{ϱ₀}) ≤ 𝔬 ≤ 1, all (x,y) ∈ R² and e ∈ R² with ¼ ≤ max(|e₁|,|e₂|) ≤ 4: the set of all s ∈ [0,1] with

  𝒥_{M,γ₃}(0;K_{x+se₁,y+se₂},d) > ¼e^{−2γ₃M} and (|d| ≥ 𝔬 or (x+se₁,y+se₂) ∉ 𝔉_M(𝔬))

has measure ≤ exp(−M^{σ₀}).

**Proposition 3.4.** There is an integer i(ω) such that for every i ≥ i(ω) the statement (F)\_M holds for all M ≥ M_\*(ω,i).

Proof. Let c₆ = min(γ/200,c₇/8) be the constant of [V2, Section 14] and i(ω) = ⌈max(10³,4/c₆,1/ϱ₁)⌉. We follow the proof of [V2, Prop. 17.1] with −h(y) as second operator. The statement does not change if the two particles are exchanged: with (𝖿g)(n₁,n₂) = g(n₂,n₁) we have K_{y,x} = −𝖿K_{x,y}𝖿, so 𝒥_{M,γ₃}(0;K_{x,y},d) = 𝒥_{M,γ₃}(0;K_{y,x},−d), and 𝔉_M(𝔬) is symmetric. So let |e₁| ≥ |e₂|, μ = e₂/e₁ ∈ [−1,1], x₁ = x+se₁, x₂ = y+se₂. Let m = ⌈M^{1/2}⌉, M₅ = ⌊M/2⌋; let (E_j,ψ_j) be the eigenpairs of the box h^{[−M,M]}(x₁), 𝖩′ the set of j for which (E_j,ψ_j) is relevant, and Exc the exceptional set of [V2, Section 14].

*Step 1.* Suppose x₁ ∉ Exc+Z and, for every j ∈ 𝖩′, dist(E_j−d,Σ) > r₀ or all windows 𝖡_n, |n| ≤ M₅, are good at (x₂,E_j−d). As in [V2, 17.1, Step 1] there are real g_j with supp g_j ⊂ [−M₅,M₅], ‖(h(x₂)−(E_j−d))g_j−δ₀‖ ≤ e^{−2c₆M}, ‖g_j‖ ≤ e^{5m^{1/2}}. Since (K_{x₁,x₂}−d)(ψ⊗g_j) = (h(x₁)−E_j)ψ⊗g_j−ψ⊗(h(x₂)−(E_j−d))g_j, the function g = −Σ_{j∈𝖩′}ψ_j(0)(χ₁ψ_j)⊗g_j satisfies, by the computation there, supp g ⊂ Q_M(0), ‖(K_{x₁,x₂}−d)g−δ₀‖ ≤ e^{−c₆M/2} ≤ e^{−2γ₃M} and ‖g‖ ≤ ¼e^{M^b}. So 𝒥_{M,γ₃}(0;K_{x₁,x₂},d) ≤ e^{−4γ₃M}+e^{−2γ₃M}/16 ≤ ¼e^{−2γ₃M}.

*Step 2.* The set of s with x₁ ∈ Exc+Z has measure ≤ 5ε_m^{1/2} ≤ ½exp(−M^{σ₀}), since σ₀ < c_A/4.

*Step 3.* Let T′ be the set of all s ∈ [0,1] with x₁ ∉ Exc+Z and (|d| ≥ 𝔬 or (x₁,x₂) ∉ 𝔉_M(𝔬)) that do not satisfy the assumption of Step 1. Suppose that |T′| > ½exp(−M^{σ₀}). As in [V2, 17.1, Step 3] there are a set T″ ⊂ T′ with |T″| ≥ cM^{−2}r_\*⁴exp(−M^{σ₀}), integers |n₁| ≤ M/2, |n₂| ≤ M/2, k₁, k₂, two centres (θ₀,e₀), (θ₀′,e₀′), a type ς of the first and a type ς̃ of the second one with their constants c₁, c₂, all independent of s ∈ T″, and for each s ∈ T″ an eigenvalue e(s) = E_j, j ∈ 𝖩′, with |e(s)−e₀| ≤ r_\*, |e(s)−d−e₀′| ≤ r_\*, dist(e(s),Σ) ≤ r₀, dist(e(s)−d,Σ) ≤ r₀, l(e(s)−d) ≤ 2πε_m and

  |x₁+n₁ω−k₁−c₁−Re ϑ_ς(e(s))| ≤ ε_m, |x₂+n₂ω−k₂−c₂−Re ϑ_ς̃(e(s)−d)| ≤ ε_m.  (3.9)

As x₂−μx₁ = y−μx does not depend on s, we get with β = (x₂+n₂ω−k₂−c₂)−μ(x₁+n₁ω−k₁−c₁), which is constant on T″,

  |Re ϑ_ς̃(e(s)−d)−β−μRe ϑ_ς(e(s))| ≤ 2ε_m for s ∈ T″.  (3.10)

*Claim:* off(d,μ,β;ς,ς̃) ≥ c·min{𝔬,r_\*}. If |d| ≥ min{𝔬,r_\*} or if the offset is defined by the last line of (2.2), this is clear. So let |d| < min{𝔬,r_\*}. Then (x₁,x₂) ∉ 𝔉_M(𝔬) for s ∈ T″, and |e₀−e₀′| ≤ 3r_\*. Let s ∈ T″.
Let ς̃ = ς. By Lemma 3.2 (a) ‖c₂−c₁−jω‖ ≤ ε_m for some |j| ≤ 14m. By (3.9) |x₁+n₁ω−k₁−c₁| ≤ C. So

  𝔬 < ‖x₂−x₁+(n₂−n₁−j)ω‖ ≤ ‖(x₂+n₂ω−c₂)−(x₁+n₁ω−c₁)‖+ε_m ≤ |β|+C|1−μ|+ε_m,

where we used |n₂−n₁−j| ≤ M+14m ≤ 2M. Since ε_m ≤ 𝔬/2, off ≥ c𝔬.
Let ς̃ = −ς and a ≡ a₀. By condition (A2) v is reflection symmetric. By Lemma 3.2 (b) ‖c₁+c₂+2a₀−c_r−jω‖ ≤ ε_m for some |j| ≤ 14m, and

  𝔬 < ‖x₁+x₂−c_r+(n₁+n₂−j)ω‖ ≤ ‖(x₂+n₂ω−c₂)+(x₁+n₁ω−c₁)−2a₀‖+ε_m ≤ |β−2a₀|+C|1+μ|+ε_m.

This proves the claim.

*Step 4.* As in [V2, 17.1, Step 4] the trace inequality gives, for S = {e(s) : s ∈ T″}, δ′ = e^{−γM/20} and the δ′-neighbourhood S_{δ′} of S, ν(S_{δ′}) ≥ p := c′M^{−3}r_*⁴exp(−M^{σ₀}). By (3.10), the Hölder continuity of l, ϑ_± and Cδ′^α ≤ ε_m every x ∈ S_{δ′}∩Σ belongs to the set X of Proposition 2.1 with ε = 8ε_m. So by Proposition 2.1 and the claim

  log(1/(8ε_m)) ≤ C(1+log(1/𝔬)+log(1/r_*))²(log(1/p))^{B₁}.

The left side is ≥ ½m^{c_A/2} ≥ ½M^{c_A/4}. We have log(1/𝔬) ≤ M^{ϱ₀} ≤ M^{ϱ₁}, log(1/r_*) = C₁₆m^κ ≤ CM^{ϱ₁}, log(1/p) ≤ C(log M+m^κ+M^{σ₀}) ≤ CM^{ϱ₁}. So the right side is ≤ CM^{(2+B₁)ϱ₁} = CM^{c_A/8}, a contradiction for M large. ∎

## 4. One particle at typical phases

In this section m is a window size, m ≥ C; the objects 𝖡_n, ε_m, r_\*, … of 3.1 belong to m, and we write 𝖡_n^{(m)} if the size has to be indicated. Recall κ = 2ϱ₁ < c_A/100; so for m ≥ C the numbers ε_m^{1/2} and η_m^α are smaller than exp(−m^{3κ}), and r_\*^{−2} = exp(2C₁₆m^κ).

**4.1 Exceptional energies and typical phases.** The set of all (θ,e) with θ ∈ [0,1], e real, dist(e,Σ) ≤ r₀, at which 𝖡₀ is bad, is compact. We fix a finite subset 𝔑_m of it with at most Cr_\*^{−2} elements such that every point of the set has distance ≤ r_\* (maximum norm) from a point of 𝔑_m. The elements of 𝔑_m are centres in the sense of 3.1. For 𝔠 ∈ 𝔑_m let P_𝔠(z,e) be the polynomial P of 3.1, and, if n₀ = 2, let disc_𝔠(e) be the discriminant of the quadratic polynomial P_𝔠(·,e).

Let 𝒮_m be the set of all e ∈ Σ with one of the following properties:
(i) there are a real x and an integer n, 14m < |n| ≤ exp(m^κ), such that 𝖡₀ and 𝖡_n are both bad at (x,e);
(ii) there is 𝔠 = (θ₀,e₀) ∈ 𝔑_m with n₀ = 2, |e−e₀| ≤ r_* and |disc_𝔠(e)| ≤ exp(−2m^{2κ}).

**Lemma 4.1.** For m ≥ C the set 𝒮_m is compact, and ν(𝒮_m) ≤ exp(−½m^{2κ}).

Proof. In (i) we can restrict x to [0,1]; the conditions are closed, so 𝒮_m is compact. For fixed n in (i) cover the set of all (x,e), x ∈ [0,1], e ∈ Σ, at which 𝖡₀ and 𝖡_n are both bad by at most Cr_\*^{−2} squares {|x−x₀| ≤ r_\*, |e−e₀| ≤ r_\*} with centres in this set. By Lemma 3.3 (a) (with n₁ = 0, n₂ = n) the values 𝒩(e) for the points (x,e) of the set in one such square lie in an interval of length 4ε_m. As the image of ν under 𝒩 is Lebesgue measure on [0,1], the set of the e that belong to n has ν-measure ≤ Cr_\*^{−2}ε_m. The sum over n is ≤ C exp(m^κ+2C₁₆m^κ)ε_m ≤ ε_m^{1/2}.

Let 𝔠 = (θ₀,e₀) be as in (ii), e ∈ Σ, |e−e₀| ≤ r_*. Since l(e) = 0, the polynomial ∏_ς(z−ϑ_ς(e)−c_ς) in (3.3) has the discriminant (ϑ₊(e)+c₊−ϑ₋(e)−c₋)² = (𝒩(e)−1+c₊−c₋)², by (2.1). By (3.3) the coefficients of the two monic polynomials differ by ≤ Cη_m^α, so |disc_𝔠(e)−(𝒩(e)−1+c₊−c₋)²| ≤ Cη_m^α ≤ exp(−2m^{2κ}). Hence (ii) implies |𝒩(e)−1+c₊−c₋| ≤ 2exp(−m^{2κ}). So these e form a set of ν-measure ≤ 4exp(−m^{2κ}), and the sum over 𝔠 ∈ 𝔑_m is ≤ C exp(2C₁₆m^κ−m^{2κ}). Together ν(𝒮_m) ≤ exp(−½m^{2κ}). ∎

Let μ_n^x be the spectral measure of h(x) for the vector δ_n. For an integer m₁ let 𝒯(m₁) be the set of all real x with the following property.

(N) If v is not reflection symmetric: μ_n^x(𝒮_m) ≤ exp(−m^{2κ}/8) for all m ≥ m₁ and all |n| ≤ exp(m^κ).
(R) If v(c_r−x) = v(x) for all x: ‖2x−c_r+jω‖ ≥ exp(−m^{2κ}) for all m ≥ m₁ and all |j| ≤ 3exp(m^κ).

𝒯(m₁) is 1-periodic and increases with m₁.

*In the case (N) almost every x belongs to ∪𝒯(m₁).* For fixed n and m we have ∫₀¹μ_n^x(𝒮_m)dx = ν(𝒮_m) ≤ exp(−½m^{2κ}); so the measure of [0,1]∖𝒯(m₁) is at most Σ_{m≥m₁}3exp(m^κ)exp(−(3/8)m^{2κ}), and this tends to 0 for m₁ → ∞.
*In the case (R)* let ‖2x−c_r+jω‖ ≥ c₀(1+|j|)^{−1.01} for all j ∈ Z, with some c₀ > 0. Then x ∈ 𝒯(m₁) for all sufficiently large m₁.

**4.2 Eigenfunctions.** (In Lemma 4.2 and its proof n₀ is a point of Z; in 3.1 and in Step 4 of the proof of Lemma 4.3 (d) the letter n₀ denotes the number of zeros of the cluster function.) We use [V2, Lemma 13.2]: if 𝖡_n^{(m)} is good at (x,e) and f = (h(x)−e)φ on 𝖡_n^{(m)}, then

  |φ(n)| ≤ 𝗀·max{|φ(j)| : |j−n| ∈ {m,m+1}}+e^{2m^{1/2}}max_{𝖡_n}|f|, 𝗀 = e^{−γm+2m^{1/2}}.  (4.1)

**Lemma 4.2.** There is a constant C₂₁ such that for m₁ ≥ C₂₁ and x ∈ 𝒯(m₁) the following is true.
(a) h(x) has pure point spectrum.
(b) Let e be an eigenvalue of h(x), ψ a real eigenfunction, ‖ψ‖ = 1, and n₀ a point at which |ψ| is maximal. Let m ≥ m₁ and exp(m^κ) ≥ 2|n₀|. Then e ∉ 𝒮_m in the case (N); 𝖡_{n₀}^{(m)} is bad at (x,e), and 𝖡_n^{(m)} is good at (x,e) for 14m < |n−n₀| ≤ exp(m^κ);

  |ψ(n)| ≤ e^{−γ|n−n₀|/2} for |n−n₀| ≥ 100m; |ψ(n₀)|² ≥ 1/(400m).  (4.2)

Proof. *(0)* Let m ≥ m₁, e ∈ Σ, and e ∉ 𝒮_m in the case (N). Let 14m < |n₁−n₂| ≤ exp(m^κ) and |n₁+n₂| ≤ 2exp(m^κ). Then 𝖡_{n₁} and 𝖡_{n₂} are not both bad at (x,e). In the case (N) this is the definition of 𝒮_m, applied to the phase x+n₁ω. In the case (R) two bad windows would give ‖2x−c_r+jω‖ ≤ 3ε_m < exp(−m^{2κ}) with |j| ≤ 2exp(m^κ)+14m ≤ 3exp(m^κ) by Lemma 3.3 (b).

*(a)* Spectrally almost every e lies in Σ and has a real solution ψ ≠ 0 of h(x)ψ = eψ with |ψ(n)| ≤ C_ψ(1+|n|). In the case (N) Σ_mμ_n^x(𝒮_m) < ∞ for every n, so spectrally almost every e belongs to only finitely many of the sets 𝒮_m. Let e have these properties, and let m be large, depending on e and ψ. If all windows 𝖡_n, |n| ≤ m², were good at (x,e), then (4.1) with f = 0, iterated ⌊(m²−1)/(m+1)⌋ times, would give |ψ(0)|, |ψ(1)| ≤ 𝗀^{m−2}C_ψ(m²+2); the right side tends to 0 for m → ∞, but (ψ(0),ψ(1)) ≠ 0. So for m large there is n₁, |n₁| ≤ m², such that 𝖡_{n₁} is bad at (x,e). By (0) all 𝖡_n with |n−n₁| > 14m, |n| ≤ (3/4)exp(m^κ) are good at (x,e). Let m³ ≤ |n| ≤ ½exp(m^κ). Starting at n we can iterate (4.1) with f = 0 ⌊|n|/(2(m+1))⌋ times: the points that occur have distance ≤ |n|/2 from n, hence modulus ≤ (3/4)exp(m^κ) and distance ≥ |n|/2−m² > 14m from n₁. So |ψ(n)| ≤ 𝗀^{⌊|n|/(2(m+1))⌋}C_ψ(1+2|n|) ≤ e^{−γ|n|/3} for m large. The intervals [m³,½exp(m^κ)] cover all large integers. So ψ ∈ ℓ²(Z), and e is an eigenvalue. Hence spectrally almost every e is an eigenvalue. This is (a).

*(b)* The eigenvalues of h(x) are simple, so μ_n^x({e}) = |ψ(n)|². Let 𝔐 be the set of all m ≥ m₁ with exp(m^κ) ≥ 2|n₀|; if m ∈ 𝔐, then m+1 ∈ 𝔐. For m ∈ 𝔐 the window 𝖡_{n₀}^{(m)} is bad at (x,e): otherwise (4.1) with f = 0 would give |ψ(n₀)| ≤ 𝗀|ψ(n₀)|. Let m ∈ 𝔐 be such that, in the case (N), e ∉ 𝒮_{m″} for all m″ ≥ m. By (0) with n₁ = n₀, for every m″ ≥ m the windows 𝖡_n^{(m″)} with 14m″ < |n−n₀| ≤ exp(m″^κ) are good at (x,e) (note |n₀+n| ≤ 2|n₀|+|n−n₀| ≤ 2exp(m″^κ)). Let |n−n₀| = R ≥ 100m. There is m″ ≥ m with 100m″ ≤ R ≤ ½exp(m″^κ): take m″ = m or the smallest m″ with R ≤ ½exp(m″^κ). Starting at n we iterate (4.1) with f = 0 and window size m″ ⌊(R−14m″−1)/(m″+1)⌋ ≥ (5/6)R/(m″+1) times; the points at which it is applied have distance > 14m″ and ≤ 2R from n₀. This gives |ψ(n)| ≤ exp(−(5/6)R(γm″−2m″^{1/2})/(m″+1)) ≤ e^{−γR/2}. So 1 = ‖ψ‖² ≤ (200m+1)|ψ(n₀)|²+2Σ_{R≥100m}e^{−γR}, and |ψ(n₀)|² ≥ 1/(400m). This proves (b) in the case (R), and in the case (N) for all m ∈ 𝔐 such that e is in no 𝒮_{m″}, m″ ≥ m.

Consider the case (N). As Σ_mμ_n^x(𝒮_m) < ∞ and μ_n^x({e}) > 0 for some n, e belongs to only finitely many 𝒮_m. Suppose that e ∈ 𝒮_m for some m ∈ 𝔐, and let m be the largest one. By what we have shown for m+1, |ψ(n₀)|² ≥ 1/(400(m+1)). But |ψ(n₀)|² = μ_{n₀}^x({e}) ≤ μ_{n₀}^x(𝒮_m) ≤ exp(−m^{2κ}/8), because |n₀| ≤ exp(m^κ) and m ≥ m₁. For m ≥ C₂₁ this is a contradiction. ∎

**4.3 Labels, spacing and slopes.** Let m₁ ≥ C₂₁, x ∈ 𝒯(m₁). Let (e_a,ψ_a), a ∈ 𝖠, be the eigenpairs of h(x), where the ψ_a are real and form an orthonormal basis of ℓ²(Z), and let n_a be a point at which |ψ_a| is maximal. For real k ≥ 1 let

  𝗅(k) = max(m₁,⌈(log(4000k))^{1/κ}⌉).

So exp(m^κ) ≥ 4000k for all m ≥ 𝗅(k), and Lemma 4.2 (b) can be applied with every m ≥ 𝗅(k) if |n_a| ≤ k. Since log(4000(k+R)) ≤ log(4000k)+log(1+R),

  𝗅(k+R) ≤ C(𝗅(k)+(log(1+R))^{1/κ}) for k ≥ 1, R ≥ 0.  (4.3)

**Lemma 4.3.** There are constants C₂₂, C₂₃ such that for m₁ ≥ C₂₂, x ∈ 𝒯(m₁), k ≥ 1 and m = 𝗅(k):
(a) |ψ_a(n)| ≤ e^{100m}e^{−γ|n−n_a|/2} for all n, if |n_a| ≤ k;
(b) #{a : |n_a−n| ≤ ℓ} ≤ 8(ℓ+100m), if ℓ ≥ 1 and |n|+ℓ ≤ k;
(c) |e_a−e_b| ≥ e^{−C₂₃m}, if a ≠ b, |n_a| ≤ k, |n_b| ≤ k;
(d) |g_a| ≥ e^{−m}, if |n_a| ≤ k, where g_a = Σ_nv′(x+nω)ψ_a(n)².

Proof. (a) This follows from (4.2) and |ψ_a| ≤ 1, γ ≤ 1.

(b) By (4.2) Σ_{|j−n_a|≤100m}ψ_a(j)² ≥ ½, so Σ_{|j−n|≤ℓ+100m}ψ_a(j)² ≥ ½ for each a in question. As Σ_aψ_a(j)² = 1 for every j, their number is ≤ 2(2ℓ+200m+1).

(c) Let δ₀ = |e_a−e_b| < e^{−C₂₃m}.
*Case |n_a−n_b| > 14m.* We have |n_a−n_b| ≤ 2k ≤ exp(m^κ), so by Lemma 4.2 (b) for ψ_a the window 𝖡_{n_b} is good at (x,e_a). Apply (4.1) at n_b to φ = ψ_b with the energy e_a, f = (e_b−e_a)ψ_b: |ψ_b(n_b)| ≤ (𝗀+e^{2m^{1/2}}δ₀)|ψ_b(n_b)|. If C₂₃ ≥ 3 this is false.
*Case |n_a−n_b| ≤ 14m.* Let 𝖶(n) = ψ_a(n+1)ψ_b(n)−ψ_a(n)ψ_b(n+1). Then 𝖶(n)−𝖶(n−1) = (e_a−e_b)ψ_a(n)ψ_b(n) and 𝖶(n) → 0 for n → −∞, so |𝖶(n)| ≤ δ₀ for all n. The vector X_a = (ψ_a(n_a+1),ψ_a(n_a)) has |X_a| ≥ (400m)^{−1/2}. Write (ψ_b(n_a+1),ψ_b(n_a)) = cX_a+w with w ⊥ X_a; so |w| = |𝖶(n_a)|/|X_a| ≤ 20m^{1/2}δ₀ and |c| ≤ 40m^{1/2}. The function d = ψ_b−cψ_a has the initial vector w at n_a, and (h(x)−e_b)d = −c(e_a−e_b)ψ_a. The transfer matrices are bounded by e^{C} per step; so |d(n)| ≤ e^{C′m}δ₀ for |n−n_a| ≤ 300m. By (4.2) Σ_{|n−n_a|>300m}(ψ_a(n)²+ψ_b(n)²) ≤ e^{−m₁^{1/2}} =: η. The orthogonality of ψ_a and ψ_b gives |c|(1−η) ≤ e^{C″m}δ₀+η, and then 1−η ≤ Σ_{|n−n_a|≤300m}ψ_b(n)² ≤ 2c²+2e^{2C″m}δ₀². If C₂₃ > C″+1 this is false for m ≥ m₁ ≥ C₂₂.

(d) Fix a with |n_a| ≤ k, and write ψ = ψ_a, e = e_a, g = g_a; v′ stands also for the multiplication by v′(x+nω). C₂₄, …, C₂₇ denote constants that depend only on v and ω.

*Step 1 (first-order perturbation theory).* For b ≠ a let R_b = |n_b−n_a| and 𝗅_b = 𝗅(k+R_b). Since |n_a|, |n_b| ≤ k+R_b, (a) and (c) give

  |⟨ψ_b,v′ψ⟩| ≤ C(1+R_b)e^{200𝗅_b−γR_b/2}, |e−e_b| ≥ e^{−C₂₃𝗅_b}.

By (b) and (4.3) #{b : R_b ≤ R} ≤ 8(R+100𝗅(k+R)) ≤ C(R+m) for R ≥ 1, m = 𝗅(k). Since 𝗅_b ≤ C(m+(log(1+R_b))^{1/κ}), and every power of log(1+R) is small compared with R for R large, the function

  χ = Σ_{b≠a}⟨ψ_b,v′ψ⟩(e−e_b)^{−1}ψ_b satisfies ‖χ‖ ≤ e^{C₂₄m} and (h(x)−e)χ = −(v′−g)ψ.

*Step 2 (a quasi-mode).* Let δ = e^{−C₂₅m} with a constant C₂₅ ≥ 2C₂₄+4 (fixed in Step 4), x′ = x+δ, e′ = e+δg, φ = ψ+δχ. As h(x′)−h(x)−δv′ is a multiplication operator of norm ≤ Cδ², we get

  (h(x′)−e′)φ = δ(v′−g)ψ+δ(h(x)−e)χ+O(δ²(1+‖χ‖)) = O(δ²e^{C₂₄m}).

*Step 3 (two large losses).* Let m₂ = C₂₆m with an integer C₂₆ such that γC₂₆ ≥ 2C₂₅+2, let H and H′ be the losses of the window 𝖡_{n_a}^{(m₂)} at (x,e) and at (x′,e′). We have |φ(n_a)| ≥ (400m)^{−1/2}−δe^{C₂₄m} ≥ (1600m)^{−1/2}, |φ| ≤ 2, and K_{m₂} ≤ m^{1/2}. So (3.6), applied to ψ at (x,e) and to φ at (x′,e′), gives

  e^{−H} ≤ Cm^{1/2}e^{−γm₂+m^{1/2}} ≤ δ², e^{−H′} ≤ Cm^{1/2}(e^{−γm₂+m^{1/2}}+me^{2m^{1/2}}δ²e^{C₂₄m}) ≤ δ²e^{(C₂₄+1)m}.

*Step 4 (the cluster polynomial).* All objects of 3.1 now belong to the window size m₂. Since H ≥ 2C₂₅m ≥ m₂^{1/2}, the window 𝖡₀ is bad at (θ,e), where θ ∈ [0,1), θ ≡ x+n_aω mod 1. So there is 𝔠 = (θ₀,e₀) ∈ 𝔑_{m₂} with |θ−θ₀| ≤ r_\*, |e−e₀| ≤ r_\*. Let P = P_𝔠. As δ(1+|g|) ≤ r_\*(m₂), (3.5) can be used at (θ,e) and at (θ+δ,e+δg). It gives

  |P(θ,e)| ≤ e^{−H+Cm^κ} ≤ δ²e^m, |P(θ+δ,e+δg)| ≤ e^{−H′+Cm^κ} ≤ δ²e^{(C₂₄+2)m}.

Since |P| ≤ 4 for |z−θ₀| ≤ 1, |e−e₀| < r″ = e^{−C₁₃m₂^κ}, Cauchy's estimates bound the first and second derivatives of P at the points in question by e^{C₂₇m^κ}. So by Taylor's formula

  |P_z(θ,e)+gP_e(θ,e)| ≤ δ^{−1}(δ²e^{(C₂₄+2)m}+δ²e^m+Cδ²e^{C₂₇m^κ}) ≤ δe^{(C₂₄+3)m} ≤ e^{−2m}, |P_e(θ,e)| ≤ e^{C₂₇m^κ},  (4.4)

if C₂₅ ≥ C₂₄+5. We show

  |P_z(θ,e)| ≥ ½exp(−m₂^{2κ}).  (4.5)

If n₀ = 1, then P_z = 1. Let n₀ = 2. In the case (N) we have P_z² = disc_𝔠+4P. By Lemma 4.2 (b), e ∈ Σ∖𝒮_{m₂}, so |disc_𝔠(e)| > exp(−2m₂^{2κ}), while |4P(θ,e)| ≤ 4δ²e^m is much smaller. This gives (4.5). In the case (R) we apply Lemma 3.2 (b) with both centres equal to 𝔠 (both types occur): ‖c₊+c₋+2a₀−c_r−jω‖ ≤ ε_{m₂} for some |j| ≤ 14m₂. By (3.3), Cauchy's estimate and ϑ₊+ϑ₋ = 2a₀ we have |P_z(θ,e)−(2θ−2a₀−c₊−c₋)| ≤ Cη_{m₂}^α. So

  |P_z(θ,e)| ≥ ‖2x+(2n_a−j)ω−c_r‖−2ε_{m₂} ≥ ½exp(−m₂^{2κ}),

since x ∈ 𝒯(m₁), m₂ ≥ m₁ and |2n_a−j| ≤ 2k+14m₂ ≤ 3exp(m₂^κ).

From (4.4) and (4.5), |g| ≥ (½exp(−m₂^{2κ})−e^{−2m})e^{−C₂₇m^κ} ≥ e^{−m} for m ≥ m₁ ≥ C₂₂, because 2κ < 1. ∎

**4.4 Goodness from modes.** Let γ₃ = 1/i, i ≥ i(ω), be as in (3.8) and Proposition 3.4; so γ₃ ≤ c₆/4 ≤ γ/800.

**Lemma 4.4.** There is a constant C, depending only on v, ω and i, with the following property. Let m₁ ≥ C₂₂, x ∈ 𝒯(m₁), k ≥ 1, M ≥ C, 𝗅(k) ≤ M^{1/2}. Let q₁, q₂ be integers with |q_i|+M ≤ k, |q₁−q₂| > M, let d be real, |d| ≤ ½e^{−C₂₃𝗅(k)}, and let θ₁, θ₂ be real with ‖θ_i−x−q_iω‖ ≤ e^{−5γ₃M}. Then 𝒥_{M,γ₃}(0;K_{θ₁,θ₂},d) ≤ ¼e^{−2γ₃M}.

Proof. Let 𝖠_i = {a ∈ 𝖠 : |n_a−q_i| ≤ M/4}. If a ∈ 𝖠₁, b ∈ 𝖠₂, then a ≠ b, because |n_a−n_b| ≥ |q₁−q₂|−M/2 > 0; so |e_a−e_b−d| ≥ ½e^{−C₂₃𝗅(k)} by Lemma 4.3 (c). Let χ = 1_{[−M,M]}, ψ_a^{(i)}(n) = ψ_a(n+q_i); this is an eigenfunction of h(x+q_iω). Put

  g = Σ_{a∈𝖠₁,b∈𝖠₂}ψ_a(q₁)ψ_b(q₂)(e_a−e_b−d)^{−1}(χψ_a^{(1)})⊗(χψ_b^{(2)}).

So supp g ⊂ Q_M(0), and by orthonormality ‖g‖ ≤ 2e^{C₂₃M^{1/2}}. By (4.2) (with m = 𝗅(k) ≤ M^{1/2}) the norms of (1−χ)ψ_a^{(i)} and [h,χ]ψ_a^{(i)}, a ∈ 𝖠_i, are ≤ Ce^{−γM/3}, and by Lemma 4.3 (b) 𝖠₁ and 𝖠₂ have at most CM elements. For a ∉ 𝖠_i put R = |n_a−q_i| > M/4. Then |n_a| ≤ k+R, and by (4.3) 100𝗅(k+R) ≤ C(M^{1/2}+(log(1+R))^{1/κ}) ≤ R for M ≥ C. So |ψ_a(q_i)| ≤ e^{−γR/2} by (4.2), and with Lemma 4.3 (b) for the numbers of the a with 2^sM/4 < R ≤ 2^{s+1}M/4, s = 0,1,…, Σ_{a∉𝖠_i}ψ_a(q_i)² ≤ CMe^{−γM/4}. As the ψ_a are complete, for K = K_{x+q₁ω,x+q₂ω}

  ‖(K−d)g−δ₀‖ ≤ (Σ_{a∉𝖠₁}ψ_a(q₁)²+Σ_{b∉𝖠₂}ψ_b(q₂)²)^{1/2}+CM²e^{C₂₃M^{1/2}−γM/3} ≤ e^{−γM/9}.

Replacing K by K_{θ₁,θ₂} changes the left side by at most Ce^{−5γ₃M}‖g‖ ≤ e^{−4γ₃M}. So 𝒥_{M,γ₃}(0;K_{θ₁,θ₂},d) ≤ (e^{−γM/9}+e^{−4γ₃M})²+e^{−2γ₃M−2M^b}·4e^{2C₂₃M^{1/2}} ≤ ¼e^{−2γ₃M}. ∎

## 5. Two particles: statement, counts, initial scales

**Setting of Sections 5–7.** Fix v and ω ∈ 𝔄_♯(v), an integer i ≥ i(ω) with the numbers γ₃ = ϱ₀ = 1/i, σ₀ = 1/(2i) of (3.8), an integer C_int ≥ 3, τ ∈ {+1,−1} and φ̂ ∈ R. We consider three cases:

(R) v(c_r−x) = v(x) for all x, τ = −1, and ‖φ̂−c_r+jω‖ ≥ c₀(1+|j|)^{−1.01} for all j ∈ Z;
(N+) v is not reflection symmetric, τ = +1, and ‖φ̂+jω‖ ≥ c₀(1+|j|)^{−1.01} for all j ∈ Z;
(N−) v is not reflection symmetric, τ = −1, and the four numbers z = ½(φ̂−p₀ω+i₀), p₀, i₀ ∈ {0,1}, belong to 𝒯(m₁).

Here c₀ ∈ (0,½], resp. m₁ ≥ C₂₂ (Lemma 4.3) is a fixed number. In the case (R) the four numbers z of (N−) also belong to 𝒯(m₁) for some m₁ ≥ C₂₂, because ‖2z−c_r+jω‖ = ‖φ̂−c_r+(j−p₀)ω‖. In the case (R) ‖2z−c_r+jω‖ ≥ (c₀/3)(1+|j|)^{−1.01}, so m₁ can be chosen as a function of v, ω and c₀, see 4.1. So in both cases with τ = −1 we have an m₁ with z ∈ 𝒯(m₁), and we fix it. In Sections 5–7 the constants C, c may depend on v, ω, i, C_int, and on φ̂ only through c₀ in the cases (R), (N+), and only through m₁ in the case (N−). They never depend on the interaction, on d, t or on the scales.

For n ∈ Z² put

  𝗎(n) = n₁−τn₂, 𝗐(n) = n₁+τn₂.

Let U ∈ 𝒱(C_int), sup|U| ≤ 1, and W(n₁,n₂) = U(n₁,τn₂). By (1.3) |W(n)| ≤ C_int e^{−|𝗎(n)|/C_int}. For α, β ∈ Z∪{±∞} and R ∈ {0,1,…}∪{∞} let W_R^{[α,β]}(n) = W(n) if α ≤ 𝗐(n) ≤ β and |𝗎(n)| ≤ R, and W_R^{[α,β]}(n) = 0 otherwise. Let 𝒲 be the set of all these functions; it contains W and 0 and is closed under these truncations. In the following W denotes any element of 𝒲. For t ∈ R put

  𝖪_t^W = K_{t,φ̂+τt}+W = h(t)⊗1−1⊗h(φ̂+τt)+W on ℓ²(Z²).

It is 1-periodic in t. Let Υ = 4+⌈20(1+γ₃)C_int⌉ and σ = σ₀/100; so σ ≤ 5·10^{−6}, because σ₀ = 1/(2i) and i ≥ 10³.

At scale M a site n is called a *strip site* if |𝗎(n)| ≤ ΥM and a *free site* if |𝗎(n)| > ΥM. For M ≥ C and all W ∈ 𝒲

  |W(m)| ≤ e^{−20(1+γ₃)M} if |𝗎(m)| ≥ (Υ−3)M,  (5.1)

in particular on Q_M(n) for every free site n. The number 𝒥_{M,γ}(n;H,E) depends only on the potential of H in Q_M(n). As in [AE, (4.1)] we have for M ≥ C, all real d and all real functions W, W′ on Z² with |W−W′| ≤ e^{−20(1+γ₃)M} on Q_M(n), if K is one of the operators K_{x,y},

  𝒥_{M,γ_M}(n;K+W,d) ≤ (1+2e^{−10(1+γ₃)M})²𝒥_{M,γ_M}(n;K+W′,d).  (5.2)

By covariance 𝒥_{M,γ}(n;K_{x,y}+W,d) = 𝒥_{M,γ}(0;K_{x+n₁ω,y+n₂ω}+W(n+·),d). We also use [V2, Lemma 5.2] for the operators K_{x,y} (its proof uses nothing about the free operator): if M ≥ C, 𝒥_{M,γ₃}(n;K_{x,y},d) ≤ ¼e^{−2γ₃M} and |W| ≤ e^{−2γ₃M} on Q_M(n), then n is M-good for (K_{x,y}+W,d).  (5.3)

For integers M ≥ 1 consider the statement

**(L)_M** For all W ∈ 𝒲, |d| ≤ D_max and all strip sites n at scale M: |{t ∈ [0,1] : n is not M-good for (𝖪_t^W,d)}| ≤ e^{−M^σ}.

*Where can the free operator be resonant?* The site n has at the parameter t the phases (x,y) = (t+n₁ω,φ̂+τt+n₂ω), and

  x−y = (1−τ)t−φ̂+(n₁−n₂)ω, x+y = (1+τ)t+φ̂+(n₁+n₂)ω.  (5.4)

If τ = −1, then x−y+jω = 2t−φ̂+(𝗐(n)+j)ω, x+y+jω = φ̂+(𝗎(n)+j)ω. If τ = +1, then x−y+jω = −φ̂+(𝗎(n)+j)ω. So by the conditions in (R) and (N+) those relations in the definition of 𝔉_M(𝔬) that do not contain t are never satisfied if |𝗎(n)| is not too large.

**Lemma 5.1 (free sites).** Let M ≥ C, |d| ≤ D_max, |𝗎(n)| ≤ exp(M^{σ₀}). Then 𝒥_{M,γ₃}(n;𝖪_t^0,d) ≤ ¼e^{−2γ₃M} for all t ∈ [0,1] outside a set of measure ≤ 2e^{−M^{σ₀}}. Consequently, if n is also a free site, then for every W ∈ 𝒲 the site n is M-good for (𝖪_t^W,d) for these t.

Proof. Apply (F)_M with e = (1,τ) and 𝔬 = exp(−M^{ϱ₀}). It remains to estimate the set of t with (t+n₁ω,φ̂+τt+n₂ω) ∈ 𝔉_M(𝔬). The relations ‖2t−φ̂+(𝗐(n)+j)ω‖ ≤ 𝔬, |j| ≤ 2M (for τ = −1) hold on a set of measure ≤ 2(4M+1)𝔬. The relations without t are impossible: by (R), resp. (N+), the left sides are ≥ c₀(1+exp(M^{σ₀})+2M)^{−1.01} > exp(−M^{ϱ₀}), because ϱ₀ = 2σ₀ and M ≥ C. As 10M·exp(−M^{ϱ₀}) ≤ exp(−M^{σ₀}), the first claim follows. The second one follows from (5.1) and (5.3). ∎

**Lemma 5.2 (initial scales).** If M ≥ C and sup|U| ≤ e^{−2γ₃M}, then (L)_M holds.

Proof. For a strip site |𝗎(n)| ≤ ΥM ≤ exp(M^{σ₀}). By Lemma 5.1 and (5.3) n is M-good for (𝖪_t^W,d) outside a set of measure ≤ 2e^{−M^{σ₀}} ≤ e^{−M^σ}. ∎

**Trigonometric polynomials.** For M ≥ 1 let v^{(M)} be the Fourier partial sum of v with the frequencies |k| ≤ M²; it is real, and |v−v^{(M)}| ≤ Ce^{−cM²}. Since 𝒥 ≤ 1, minimizers satisfy ‖g‖ ≤ e^{γ_MM+M^b}, and if v is replaced by v^{(M)}, then 𝒥_{M,γ_M}(0;·,d) changes by ≤ e^{−cM²/2} ≤ ¼e^{−2γ_MM} for M ≥ C.  (5.5)

**Lemma 5.3 (strip sites at every phase).** There is C_s ≥ 1, depending only on C_int, such that for M ≥ C the statement (L)_M implies: for all W ∈ 𝒲, |d| ≤ D_max, t ∈ R, j ∈ Z, at most M^{C_s} strip sites n at scale M with |𝗐(n)−j| ≤ exp(M^σ/4) are not fairly M-good for (𝖪_t^W,d).

Proof. Let n be a strip site and δ′ = 𝗎(n), so |δ′| ≤ ΥM and n₂ = τ(n₁−δ′). The phases of n are x = t+n₁ω and y = φ̂+τt+n₂ω = φ̂+τ(t+n₁ω)−τδ′ω. So 𝒥_{M,γ_M}(n;𝖪_t^W,d) = J_{δ′,w}(t+n₁ω) with

  J_{δ′,w}(t′) = 𝒥_{M,γ_M}(0;K_{t′,φ̂+τt′−τδ′ω}+w,d), w = W(n+·)|_{Q_M(0)}.

*The number of functions w.* We have W = (W^{(0)})\_{R″}^{[α,β]} with W^{(0)}(m₁,m₂) = U(m₁,τm₂) and some α, β, R″. On Q_M(n) we have |𝗎(m)| ≤ R := (Υ+2)M. So w is determined by the restriction of (W^{(0)})\_{R′}(n+·) to Q_M(0), R′ = min(R″,R), and by the position of the two levels α, β relative to 𝗐(n)+[−2M,2M]. The reflection (m₁,m₂) → (m₁,τm₂) maps Q_M(0) onto itself, and it maps the truncation of W^{(0)} at |𝗎| ≤ R′ to U_{R′}; so W^{(0)} satisfies (1.4), too. Hence at most (2M+2R+1)^{C_int}(4M+3)² functions w occur.

*Arcs.* Fix δ′ and w. By (5.5) and [V2, (5.4)] there is a function J^{pol}, a quotient of two real trigonometric polynomials in t′ of degree ≤ CM⁴ with positive denominator, such that |J_{δ′,w}−J^{pol}| ≤ ¼e^{−2γ_MM}. So {J_{δ′,w} > 2e^{−2γ_MM}} is contained in 𝒢 = {t′ ∈ R/Z : J^{pol}(t′) > (3/2)e^{−2γ_MM}}, which is a union of at most CM⁴ open arcs, and 𝒢 ⊂ {J_{δ′,w} > e^{−2γ_MM}}. By (L)_M, applied to a site with these δ′ and w, |𝒢| ≤ e^{−M^σ}. Let n ≠ n′ be two sites as in the lemma with the same δ′ and w, both not fairly M-good for (𝖪_t^W,d). Then t+n₁ω and t+n₁′ω are in 𝒢 mod 1. If they lie in the same arc, then ‖(n₁−n₁′)ω‖ ≤ e^{−M^σ}. But 𝗐(n) = 2n₁−δ′; so 0 < |n₁−n₁′| ≤ exp(M^σ/4), and ‖(n₁−n₁′)ω‖ ≥ c exp(−1.01M^σ/4), a contradiction. So the number of the sites in question is at most (2ΥM+1)(2M+2R+1)^{C_int}(4M+3)²CM⁴ ≤ M^{C_s} for M ≥ C. [Υ ≤ 5+40C_int, since γ₃ < 1.] ∎

**Lemma 5.4 (free sites at a given phase).** There is an absolute constant ε_a ∈ (0,1/4] with the following property. Let M ≥ C, |d| ≤ D_max, 2exp(−M^{ϱ₀}) ≤ 𝔬 ≤ 1, x ∈ Z², M^{1/ε_a} ≤ L ≤ exp(M^{σ₀}/4).
(i) If |d| ≥ 𝔬, then for every (θ₁,θ₂) ∈ R² at most ½L^{4/5} sites n ∈ Q_L(x) satisfy 𝒥_{M,γ_M}(n;K_{θ₁,θ₂},d) > (7/4)e^{−2γ_MM}. Let W be a real function on Z². By (5.2) these sites include all n ∈ Q_L(x) with |W| ≤ e^{−20(1+γ₃)M} on Q_M(n) that are not fairly M-good for (K_{θ₁,θ₂}+W,d).
(ii) Let |𝗎(x)| ≤ exp(M^{σ₀}/4), and let t ∈ R be such that

  |d| ≥ 𝔬, or τ = +1, or ‖2t−φ̂+jω‖ ≥ 𝔬 for all integers j with |j−𝗐(x)| ≤ 2L+2M.  (5.6)

Then for every W ∈ 𝒲 at most ½L^{4/5} free sites n ∈ Q_L(x) (free at scale M) are not fairly M-good for (𝖪_t^W,d).

Proof. (ii) If (5.6) holds for some 𝔬, then also for every smaller number in place of 𝔬, and the conclusion does not contain 𝔬. So let 𝔬 = 2exp(−M^{ϱ₀}). Let J(θ) = 𝒥_{M,γ_M}(0;K_{θ₁,θ₂},d). As in the proof of [V2, Lemma 7.1] (Fourier partial sums with frequencies ≤ M², then Taylor polynomials of degree 50M² of the exponentials) there is a function J^{pol} with |J^{pol}−J| ≤ ¼e^{−2γ_MM} on [0,1]² such that J^{pol}(θ) ≥ a is a polynomial inequality of degree ≤ CM⁴. Let 𝒜 be the closed set of all θ ∈ [0,1]² with

  J^{pol}(θ) ≥ (3/2)e^{−2γ_MM}, and, if |d| < 𝔬: ‖θ₁−θ₂+jω‖ ≥ 𝔬, and in the case (R) also ‖θ₁+θ₂−c_r+jω‖ ≥ 𝔬, for all |j| ≤ 2M.

The conditions of the second type are ≤ CM inequalities (θ₁−θ₂+jω−l)² ≥ 𝔬², (θ₁+θ₂−c_r+jω−l)² ≥ 𝔬² with integers l. So 𝒜 is semialgebraic of degree ≤ CM⁵. Let 𝒜 contain the segment {θ+t′e : 0 ≤ t′ ≤ t₀}, max|e_i| = 1, t₀ ≤ 1. At its points J > e^{−2γ_MM}, hence 𝒥_{M,γ₃}(0;K_{θ₁,θ₂},d) > ¼e^{−2γ₃M} by (5.3), and |d| ≥ 𝔬 or the point is not in 𝔉_M(𝔬/2). So t₀ ≤ exp(−M^{σ₀}) by (F)\_M with 𝔬/2 ≥ exp(−M^{ϱ₀}), and every segment in 𝒜 has length ≤ √2exp(−M^{σ₀}) < min_{1≤|k|≤2L}‖kω‖.

Let n ∈ Q_L(x) be free and not fairly M-good for (𝖪_t^W,d), and θ(n) = (t+n₁ω,φ̂+τt+n₂ω). By (5.1) and (5.2) with W′ = 0, J(θ(n)) > (7/4)e^{−2γ_MM}. Let |d| < 𝔬 and |j| ≤ 2M. By (5.4), if τ = −1, then ‖θ₁(n)−θ₂(n)+jω‖ = ‖2t−φ̂+(𝗐(n)+j)ω‖ ≥ 𝔬 by (5.6), and in the case (R) ‖θ₁(n)+θ₂(n)−c_r+jω‖ = ‖φ̂−c_r+(𝗎(n)+j)ω‖ ≥ c₀(1+|𝗎(x)|+2L+2M)^{−1.01} ≥ 𝔬; if τ = +1, then ‖θ₁(n)−θ₂(n)+jω‖ = ‖φ̂−(𝗎(n)+j)ω‖ ≥ 𝔬 in the same way. So θ(n) ∈ 𝒜+Z². As in the proof of [V2, Lemma 7.1], (Q5) with δ₀ = 0.01, applied to four translates of 𝒜, shows that the number of these n is ≤ CM^{C′}L^{0.78} with an absolute constant C′. This is ≤ ½L^{4/5} if L ≥ M^{1/ε_a}, ε_a is small and M ≥ C.

(i) is proved in the same way, with 𝒜 = {θ ∈ [0,1]² : J^{pol}(θ) ≥ (3/2)e^{−2γ_MM}}; as |d| ≥ 𝔬, no other condition is needed. ∎

*Remark on the constants.* The constants C in Lemmas 5.1–5.4 depend only on v, C_int, i, on a number c > 0 with ω ∈ DC(c), on a number from which on (F)_M holds, and in the cases (R), (N+) on c₀. In the case (N−) they do not depend on m₁ or φ̂. The proofs use nothing else about ω, i and φ̂. So Lemmas 5.1–5.4 hold for every i ≥ 10³, for every ω ∈ DC(c) for which (F)_M holds from some M on, and for every φ̂ that satisfies, in the cases (R) and (N+), the condition with c₀; the conditions ω ∈ 𝔄_♯(v), i ≥ i(ω) and z ∈ 𝒯(m₁) are not needed. In this form they are used in Section 8.

## 6. The crossing lemma

This section is needed only for τ = −1, that is in the cases (R) and (N−). It treats the place where a resonant line {n₁−n₂ = p} crosses the region |n₁+n₂| ≲ N, where W is not small. The setting is that of Section 5 with τ = −1; so 𝗎(n) = n₁+n₂, 𝗐(n) = n₁−n₂ and 𝖪_t^W = h(t)⊗1−1⊗h(φ̂−t)+W. The structure of the proof is that of [AE, Section 6]; the explicit eigenfunctions and the addition theorem of the cosine are replaced by the results of Section 4.

**6.0 Scales.** Let ε, ε₂ > 0 be the numbers fixed in (7.1). For large N put

  m₀ = ⌈N^ε⌉, M₀ = ⌈N^{ε₂}⌉, M̃ = ⌈M₀^{2/σ}⌉, K = N^{3σ}, k = 10ΥN, ρ = e^{−Γm₀}, Γ = 10(1+γ₃), η₀ = e^{−2m₀^b}, 𝖰 = exp(C₂₃𝗅(2k)).

Here 𝗅(·) and C₂₃ are as in 4.3 and Lemma 4.3; we may assume C₂₃ ≥ 100, because Lemma 4.3 (c) remains true if C₂₃ is replaced by a larger number. So log 𝖰 ≤ C(log N)^{1/κ} for N ≥ C. We use only the following consequences of (7.1), valid for N ≥ C:

  m₀^{C_s} ≤ N^{0.01}, M̃ ≤ N^{0.01}, M̃^σ ≥ m₀², K ≥ m₀², m₀ ≥ (log N)^{4/κ}, k ≤ exp(m₀^σ/4).  (6.1)

So powers of k and of 𝖰 are ≤ exp(m₀^{1/2}); they are negligible against e^{±m₀^b}, η₀, ρ, e^{±K}.

**Proposition 6.1.** Let N ≥ C, and let (L)\_{m₀} and (L)\_{M̃} hold. Let W ∈ 𝒲, |d| ≤ ρ², p ∈ Z, and let t_\* ∈ R satisfy 2t_\*−φ̂+pω ∈ Z. Then for all real s with |s| ≤ ρ/20 outside a set of measure ≤ exp(−N^{2σ}) we have

  ‖(𝖪^W_{t_*+s/2}−d)u‖ ≥ exp(−N^{0.03})‖u‖

for all u ∈ ℓ²(Z²) that are supported in {n : |n₁−p/2| ≤ ΥN, |n₂+p/2| ≤ ΥN}.

**6.1 Modes at the crossing.** Let p = 2p′+p₀, p₀ ∈ {0,1}. By assumption t_\* = ½(φ̂−pω+l) with an integer l, so t_\* ≡ z−p′ω mod 1 with z = ½(φ̂−p₀ω+i₀), i₀ ∈ {0,1}, i₀ ≡ l mod 2. By the setting z ∈ 𝒯(m₁). Let (e_a,ψ_a^z), a ∈ 𝖠, be the eigenpairs of h(z) as in 4.3, n_a the maximum point of |ψ_a^z| chosen in 4.3, and ⟨a⟩ = |n_a|. Let y_\* = φ̂−t_\*, so y_\* ≡ t_\*+pω mod 1. The functions

  ψ_a(n) = ψ_a^z(n−p′), φ_a(n) = ψ_a(n+p) = ψ_a^z(n+p′+p₀)

are orthonormal bases of ℓ²(Z), and h(t_\*)ψ_a = e_aψ_a, h(y_\*)φ_a = e_aφ_a. By Lemma 4.3 with 2k in place of k we have for ⟨a⟩, ⟨b⟩ ≤ 2k

  |ψ_a(n)| ≤ 𝖰e^{−γ|n−p′−n_a|/2}, |φ_a(n)| ≤ 𝖰e^{−γ|n+p′+p₀−n_a|/2};  (6.2)
  |e_a−e_b| ≥ 1/𝖰 if a ≠ b; |g_a| ≥ 1/𝖰, g_a = Σ_nv′(t_*+nω)ψ_a(n)² = Σ_nv′(z+nω)ψ_a^z(n)².  (6.3)

*Two particles.* The functions Ψ_{ab} = ψ_a⊗φ_b, a, b ∈ 𝖠, form an orthonormal basis of ℓ²(Z²). They are eigenfunctions of H₀ := 𝖪⁰_{t_*} with the eigenvalues e_a−e_b. We call Φ_a := Ψ_{aa} the *flat modes*; H₀Φ_a = 0.

*The mode space.* Let 𝓘 = {(a,b) : ⟨a⟩ ≤ k, ⟨b⟩ ≤ k}, 𝖥 = span{Ψ_{ab} : (a,b) ∈ 𝓘}, and P the orthogonal projection onto 𝖥. By Lemma 4.3 (b) there are at most 9k labels a with ⟨a⟩ ≤ k. For f ∈ ℓ²(Z²)

  |((1−P)f)(x)| ≤ e^{−γk/10}‖f‖ if x = (x₁,x₂) ∈ Z², |x₁−p/2| ≤ k/2, |x₂+p/2| ≤ k/2.  (6.4)

[The left side is ≤ ‖f‖(Σ_{(a,b)∉𝓘}|Ψ_{ab}(x)|²)^{1/2}, and by Σ_aψ_a(x₁)² = Σ_bφ_b(x₂)² = 1 this sum is ≤ Σ_{⟨a⟩>k}ψ_a(x₁)²+Σ_{⟨b⟩>k}φ_b(x₂)². Let ⟨a⟩ > k. Then R := |x₁−p′−n_a| ≥ ⟨a⟩−k/2−1 ≥ ⟨a⟩/2−1, and by (4.3) 100𝗅(⟨a⟩) ≤ R; so (4.2) gives ψ_a(x₁)² ≤ e^{−γR} ≤ e^{γ}e^{−γ⟨a⟩/2}. With Lemma 4.3 (b) for the numbers of the a with 2^jk < ⟨a⟩ ≤ 2^{j+1}k the first sum is ≤ Cke^{−γk/2}. The second sum is treated in the same way, with |x₂+p′+p₀−n_b| ≥ ⟨b⟩−k/2−1.] If u is supported in {|x₁−p/2| ≤ k/2, |x₂+p/2| ≤ k/2}, then ‖(1−P)u‖² = ⟨u,(1−P)u⟩ ≤ (k+2)e^{−γk/10}‖u‖², so ‖(1−P)u‖ ≤ e^{−γk/25}‖u‖.

*The interaction.* Let W_k(n) = W(n) if |n₁−n₂−p| ≤ k/4 and |n₁+n₂| ≤ k/4, and W_k(n) = 0 otherwise; so W_k ∈ 𝒲. For n ∈ supp W_k we have |n₁−p/2| ≤ k/4, |n₂+p/2| ≤ k/4. If |n₁−p/2| ≤ ΥN and |n₂+p/2| ≤ ΥN, then |n₁−n₂−p| ≤ 2ΥN ≤ k/4, |n₁+n₂| ≤ k/4 and W_k(n) = W(n). By (5.1) |W_k(n)| ≤ e^{−20(1+γ₃)M} at all free sites n at scale M, for M ∈ {m₀,M̃}; and supp W_k contains at most Ck² sites.

For complex s, |s| < h_\*, let H(s) = 𝖪^{W_k}\_{t_\*+s/2} = H₀+W_k+𝖵(s). As φ̂−(t_\*+s/2) = y_\*−s/2,

  𝖵(s) = 𝖵¹(s)⊗1−1⊗𝖵²(s), 𝖵¹(s) = h(t_\*+s/2)−h(t_\*), 𝖵²(s) = h(y_\*−s/2)−h(y_\*).

These are multiplication operators, and ‖𝖵(s)‖ ≤ C|s| for |s| ≤ h_*/2. Let T(s) be the matrix of P(H(s)−d)P in the basis Ψ_{ab} of 𝖥. It is a holomorphic function of s, complex symmetric, and real for real s.

**6.2 Reduction.** *If s is real, |s| ≤ h_\*/2 and ‖T(s)^{−1}‖ ≤ Λ ≤ e^{γk/50}, then ‖(𝖪^W_{t_\*+s/2}−d)u‖ ≥ (2Λ)^{−1}‖u‖ for all u as in the proposition.* Indeed 𝖪^W_{t_\*+s/2}u = H(s)u, and ‖(H(s)−d)u‖ ≥ ‖P(H(s)−d)u‖ ≥ ‖T(s)Pu‖−C‖(1−P)u‖ ≥ (Λ^{−1}(1−e^{−γk/25})−Ce^{−γk/25})‖u‖. So we have to bound T(s)^{−1}.

**6.3 The far flat modes and the core.** Let K₀ = ⌈C₁₁K⌉ with a large constant C₁₁, 𝖥_f = span{Φ_a : K₀ < ⟨a⟩ ≤ k}, 𝖥_c = 𝖥⊖𝖥_f, and P_f, P_c the projections. For all n ∈ Z²

  |n₁−p′−n_a|+|n₂+p′+p₀−n_a|+|n₁+n₂| ≥ |2n_a−p₀| ≥ 2⟨a⟩−1.

So (6.2) and |W_k(n)| ≤ C_int e^{−|n₁+n₂|/C_int} give ‖W_kΦ_a‖ ≤ C𝖰²e^{−2c₄⟨a⟩} for ⟨a⟩ ≤ k with c₄ = min(γ/4,1/(2C_int)). [Write each of the two exponentials as the product of two halves.] Hence, if C₁₁ is large,

  ‖W_kP_f‖ = ‖P_fW_k‖ ≤ q := e^{−100K}.  (6.5)

Let A_c = P_cH(0)P_c = P_c(H₀+W_k)P_c on 𝖥_c, let 𝖥₁ be the spectral subspace of A_c for [−η₀,η₀], 𝗋 = dim 𝖥₁ and 𝖥₂ = 𝖥_c⊖𝖥₁, with the projections P₁, P₂.

*Claim:* 𝗋 ≤ m₀^{C_s}+9K₀.  (6.6)

Proof. By Lemma 5.3 for (L)\_{m₀}, with W_k, d = 0, t = t_\*, j = p, at most m₀^{C_s} strip sites (at scale m₀) of supp W_k are not fairly m₀-good for (H(0),0). By Lemma 4.3 (b) at most 8(K₀+100𝗅(2k)) ≤ 9K₀ labels a have ⟨a⟩ ≤ K₀. Let u ∈ 𝖥₁ vanish at the exceptional sites and be orthogonal to Φ_a for ⟨a⟩ ≤ K₀. These are at most m₀^{C_s}+9K₀ linear conditions, so it is enough to show u = 0. Since H₀u ∈ 𝖥_c,

  H(0)u = A_cu+P_fW_ku+(1−P)W_ku, ‖A_cu‖ ≤ η₀‖u‖, ‖P_fW_ku‖ ≤ q‖u‖,

and the last term is ≤ e^{−γk/10}‖u‖ at all x with |x₁−p/2| ≤ k/2, |x₂+p/2| ≤ k/2, by (6.4) and |W_k| ≤ 1. Let the strip site n ∈ supp W_k be fairly m₀-good for (H(0),0). By [V2, (6.1)], applied to u ∈ ℓ²(Z²) with (H−E)u restricted to Q_M(n),

  |u(n)| ≤ 2e^{m₀^b}‖1_{Q_{m₀}(n)}H(0)u‖+2e^{−γ_{m₀}m₀}‖u‖ ≤ 5e^{−m₀^b}‖u‖.

At the free sites |W_k| ≤ e^{−20m₀}. So ‖W_ku‖ ≤ Cke^{−m₀^b}‖u‖ and ‖H₀u‖ = ‖A_cu−P_cW_ku‖ ≤ (η₀+Cke^{−m₀^b})‖u‖. But u is a combination of functions Ψ_{ab}, (a,b) ∈ 𝓘, a ≠ b, so ‖H₀u‖ ≥ 𝖰^{−1}‖u‖ by (6.3). For N large this gives u = 0. ∎

**6.4 The comparison matrix T̂.** Let 𝖥̂ = 𝖥_f⊕𝖥₂; this is 𝖥 without the 𝗋-dimensional space 𝖥₁. Let T̂(s) be the compression of T(s) to 𝖥̂. With respect to 𝖥_f⊕𝖥₂ (real orthonormal bases)

  T̂(s) = [[D(s)−d+P_fW_kP_f, X(s)], [X(s)^⊤, B(s)−d]], D = P_f𝖵(s)P_f, X = P_f(W_k+𝖵(s))P₂, B = P₂H(s)P₂,

because H₀ vanishes on 𝖥_f. We have ‖X(s)‖ ≤ q+C|s|, ‖B(s)−B(0)‖ ≤ C|s| and |B(0)| ≥ η₀, for B(0) is the part of A_c in 𝖥₂.

*The block D(s) is diagonal:*

  D(s) = s·diag(g_a)+D₃(s), D₃ is diagonal and ‖D₃(s)‖ ≤ C|s|³ for |s| ≤ h_*/2.  (6.7)

Indeed, for a ≠ a′ both factors of Φ_a = ψ_a⊗φ_a and Φ_{a′} are orthogonal to each other, so ⟨Φ_a,𝖵(s)Φ_{a′}⟩ = 0. As y_\* ≡ t_\*+pω and φ_a(n) = ψ_a(n+p), we have ⟨φ_a,𝖵²(s)φ_a⟩ = ⟨ψ_a,(h(t_\*−s/2)−h(t_\*))ψ_a⟩. Hence

  ⟨Φ_a,𝖵(s)Φ_a⟩ = ⟨ψ_a,(h(t_\*+s/2)−h(t_\*−s/2))ψ_a⟩ = Σ_n(v(t_\*+nω+s/2)−v(t_\*+nω−s/2))ψ_a(n)²,

and v(x+s/2)−v(x−s/2) = sv′(x)+O(|s|³) uniformly in x ∈ R. The same is true for the block of all flat modes Φ_a, ⟨a⟩ ≤ k.

For |s| ≤ 3ρ/2 we have ‖(B(s)−d)^{−1}‖ ≤ 2/η₀, because ρ/η₀ is small. The Schur complement of B−d in T̂ is

  𝖲̂(s) = D−d+P_fW_kP_f−X(B−d)^{−1}X^⊤ = sG−d+ℛ(s), G = diag(g_a), ‖ℛ(s)‖ ≤ (C₁₃/η₀)(q+|s|²), |s| ≤ 3ρ/2.  (6.8)

(In this section C₁₃ is the constant in (6.8).) ℛ is holomorphic and ℛ(s̄) = ℛ(s)*. Further det T̂ = det(B−d)·det 𝖲̂, and by the block formula for the inverse

  ‖T̂(s)^{−1}‖ ≤ Cη₀^{−2}(1+‖𝖲̂(s)^{−1}‖).  (6.9)

Let g_min = min{|g_a| : ⟨a⟩ ≤ k} ≥ 1/𝖰 and g_max = 1+sup|v′| ≥ |g_a|.

*(a) A zero-free region.* Let 0 < s₀ ≤ ρ with |d| ≤ s₀g_min/4 and (C₁₃/η₀)q ≤ s₀g_min/8. Then

  ‖𝖲̂(s)^{−1}‖ ≤ 2/(|s|g_min) for all complex s with s₀ ≤ |s| ≤ ρ.  (6.10)

[|sg_a−d| ≥ ¾|s|g_min, and ‖ℛ(s)‖ ≤ |s|g_min/8+(C₁₃/η₀)ρ|s| ≤ |s|g_min/4, because (C₁₃/η₀)ρ ≤ g_min/8 for N ≥ C.]

*(b) Monotonicity.* Let |d| ≥ e^{−K}, ς = sgn d, and s_\* = (η₀|d|/C₁₄)^{1/2}, C₁₄ = 52C₁₃. As |d| ≤ ρ², we have s_\* ≤ ρ/64 and |d|/s_\* = (C₁₄|d|/η₀)^{1/2} ≤ g_min/4; and q = e^{−100K} is small compared with η₀s_\*g_min and with η₀|d|. So (a) applies with s₀ = s_\*. *For real s with 0 < |s| ≤ s_\* the real symmetric matrix 𝖬(s) := s^{−1}𝖲̂(s) satisfies*

  ς𝖬′(s) ≥ |d|/(2s²),  (6.11)

*and 𝖲̂(s) is invertible for s = 0 and for all non-real s with |s| ≤ s_\*.*

Proof. 𝖬(s) = G−d/s+ℛ(s)/s. For complex s with 0 < |s| ≤ s_* Cauchy's estimate on the circle |ζ−s| = |s|/2 gives

  ‖(ℛ(s)/s)′‖ ≤ (4/|s|²)(C₁₃/η₀)(q+(9/4)|s|²) ≤ (4C₁₃/(η₀|s|²))·(13/4)·(η₀|d|/C₁₄) = |d|/(4|s|²).  (6.12)

For real s this gives (6.11). Let s = x+iy, y ≠ 0. For a unit vector f, Im⟨f,𝖬(s)f⟩ = ⟨f,(2i)^{−1}(𝖬(s)−𝖬(s̄))f⟩. The term −d/s contributes dy/|s|². The points s̄ and s are joined by an arc of the circle |ζ| = |s| of length ≤ π|y|; so by (6.12) the term ℛ(s)/s contributes at most ½π|y||d|/(4|s|²) < ½|d||y|/|s|². Hence Im⟨f,𝖬(s)f⟩ ≠ 0 and 𝖬(s) is invertible. Finally 𝖲̂(0) = −d+ℛ(0) with ‖ℛ(0)‖ ≤ C₁₃q/η₀ ≤ |d|/2. ∎

So for |d| ≥ e^{−K} all zeros of det T̂ in D(0,ρ) are real and lie in (−s_\*,s_\*)∖{0}.

**6.5 A reference point.** *There is s₁ ∈ [ρ/32,ρ/16] with ‖T(s₁)^{−1}‖ ≤ e^{3M̃}.*

Proof. By (L)_{M̃} all strip sites (at scale M̃) in supp W_k are M̃-good for (𝖪_t^{W_k},d) for t outside a set of measure ≤ Ck²exp(−M̃^σ) ≤ Ck²exp(−m₀²) < ρ/1000. So there is s₁ ∈ [ρ/32,ρ/16] such that they are M̃-good for (H(s₁),d). Let u ∈ 𝖥, ‖u‖ = 1, and suppose δ₁ := ‖T(s₁)u‖ < e^{−3M̃}. As (H₀−d)u ∈ 𝖥, we have (H(s₁)−d)u = T(s₁)u+(1−P)(W_k+𝖵(s₁))u, and by (6.4) the last term is ≤ Ce^{−γk/10} at the points x with |x₁−p/2| ≤ k/2, |x₂+p/2| ≤ k/2. So [V2, (6.1)] with M = M̃ gives for the strip sites n ∈ supp W_k

  |u(n)| ≤ 2e^{M̃^b}(δ₁+CM̃e^{−γk/10})+2e^{−γ_{M̃}M̃} ≤ e^{−c_\*M̃}, c_\* = γ₃/3,

and |W_k| ≤ e^{−20M̃} at the free sites. Hence ‖P(H₀+𝖵(s₁)−d)u‖ = ‖T(s₁)u−PW_ku‖ ≤ Cke^{−c_*M̃}. On the other hand write P(H₀+𝖵(s₁)−d)P in blocks with respect to the span of all flat modes Φ_a, ⟨a⟩ ≤ k, and the span of the other Ψ_{ab}, (a,b) ∈ 𝓘. The first diagonal block is, by (6.7), diagonal with entries s₁g_a−d+O(ρ³), and |s₁g_a−d+O(ρ³)| ≥ ρg_min/32−ρ²−Cρ³ ≥ ρg_min/40. The second one is diag(e_a−e_b)−d+O(ρ), with inverse bounded by 2𝖰, by (6.3). The off-diagonal blocks are O(ρ). So the Schur complement of the second block differs from the first block by O(ρ²𝖰), and P(H₀+𝖵(s₁)−d)P has an inverse on 𝖥 of norm ≤ 𝖰^C/ρ. We get 1 = ‖u‖ ≤ (𝖰^C/ρ)Cke^{−c_*M̃} < 1, since M̃ ≥ m₀^{2/σ}; a contradiction. ∎

**6.6 The quotient.** Let 𝗋 ≥ 1 (if 𝗋 = 0, then T = T̂ and 6.7 is simpler). Let f = det T(s), g = det T̂(s), F = f/g; all matrices are holomorphic for |s| < 2ρ. Neither f nor g vanishes identically, since T(s₁) is invertible by 6.5, and T̂(s) is invertible for |s| = ρ/2 by (6.9), (6.10), where (a) of 6.4 is applied with s₀ = s_* or with s₀ = s_m/2 as below. By the Schur complement formula F = det 𝖲₁, where

  𝖲₁(s) = P₁TP₁−P₁TP̂·T̂(s)^{−1}·P̂TP₁ is an 𝗋×𝗋 matrix, ‖𝖲₁‖ ≤ C(1+‖T̂^{−1}‖),  (6.13)

P̂ is the projection onto 𝖥̂, and 𝖲₁^{−1} = P₁T^{−1}P₁. In the case |d| < e^{−K} let s_m = e^{−K/4}. As K ≥ m₀², s_m ≤ ρ/64, and (a) of 6.4 applies with s₀ = s_m/2. So by (6.9), (6.10)

  ‖T̂(s)^{−1}‖ ≤ e^{CK} if |s| = ρ/2 and |d| ≥ e^{−K}, or if s_m/2 ≤ |s| ≤ ρ and |d| < e^{−K}.  (6.14)

For these s we have |F(s)| ≤ e^{C𝗋K}. At the point s₁ of 6.5 the matrix T̂(s₁) is invertible by (a) in 6.4, because s₁ ≥ ρ/32 is larger than s_*, resp. s_m. So |F(s₁)| = |det 𝖲₁(s₁)| ≥ ‖𝖲₁(s₁)^{−1}‖^{−𝗋} ≥ e^{−3M̃𝗋}. So with Ξ = C₁₅(𝗋+1)(M̃+K) (C₁₅ is a constant of this section)

  |F| ≤ e^Ξ for the s in (6.14), |F(s₁)| ≥ e^{−Ξ}, s₁ ∈ [ρ/32,ρ/16].  (6.15)

*Zeros of f and g for |d| ≥ e^{−K}.* We show that for every compact interval J ⊂ [−s_\*,s_\*] (one point is allowed)

  #{zeros of f in J} ≥ #{zeros of g in J}−2𝗋,  (6.16)

where zeros are counted with multiplicity. For real s, |s| < ρ, let n_T(s), n_T̂(s) be the numbers of negative eigenvalues of T(s), T̂(s). As T̂ is a compression of T to a subspace of codimension 𝗋,

  n_T̂(s) ≤ n_T(s) ≤ n_T̂(s)+𝗋 (Cauchy's interlacing theorem).  (6.17)

n_T̂ is constant on intervals without zeros of g. By Haynsworth's formula n_T̂(s) is the number of negative eigenvalues of B(s)−d, which is constant on (−ρ,ρ), plus that of 𝖲̂(s) = s𝖬(s). By (6.11) the eigenvalues of ς𝖬(s) (real analytic branches) have positive derivatives on (0,s_\*] and on [−s_\*,0). So the order of a zero of g at s₀ ≠ 0 is dim ker 𝖬(s₀), and when s increases through s₀, n_T̂ changes by this number; the sign of the change is the same for all s₀ ∈ (0,s_\*), and the same for all s₀ ∈ (−s_\*,0). Let J be a compact interval in (0,s_\*] and let J′ = [α,β] ⊂ (0,ρ) be a slightly larger interval that contains no other zeros of f and g, f, g ≠ 0 at α, β. Then the number of zeros of g in J is |n_T̂(β)−n_T̂(α)|. The number of zeros of f in J is ≥ |n_T(β)−n_T(α)|, because f is the product of the real analytic eigenvalue branches of T(s). By (6.17), and since 0 ≤ n_T−n_T̂ ≤ 𝗋 at both points, #{zeros of f in J} ≥ #{zeros of g in J}−𝗋. The same holds for J ⊂ [−s_\*,0). As g ≠ 0 in a neighbourhood of 0, a compact interval J ⊂ [−s_\*,s_\*] that contains 0 is split into two such intervals and a rest without zeros of g; so (6.16) holds.

**6.7 End of the proof of Proposition 6.1.** We use two lemmas of [AE, Section 5], which are statements on holomorphic functions only: [AE, Lemma 5.2] (a Cartan estimate for a quotient F = f/g on the interval [−ρ/16,ρ/16] when all zeros of g in D(0,ρ) are real, lie in [−u_\*,u_\*], u_\* ≤ ρ/64, and satisfy (6.16) with 𝗇 = 2𝗋; |F| ≤ e^Ξ on |u| = ρ/2 and |F(u₁)| ≥ e^{−Ξ} for some u₁ with ρ/32 ≤ |u₁| ≤ ρ/16; then |F(u)| ≥ exp(−200K(Ξ+𝗇+1)) for real |u| ≤ ρ/16 outside a set of measure ≤ (𝗇+2)ρe^{−K}), and [AE, Lemma 5.3] (a Cartan estimate in an annulus {u_m/2 < |u| < ρ}).

*Case |d| ≥ e^{−K}.* By (6.15), (6.16) and 6.4 (b), [AE, Lemma 5.2] applies with u_\* = s_\*: |F(s)| ≥ e^{−CKΞ} for s ∈ [−ρ/16,ρ/16] outside a set of measure ≤ (2𝗋+2)ρe^{−K}. We also need T̂(s)^{−1} for real s. If s_\* ≤ |s| ≤ ρ, then ‖𝖲̂(s)^{−1}‖ ≤ 2/(s_\*g_min) ≤ e^{2K}. If |s| ≤ |d|/(4g_max) and |s| ≤ s_\*, then |sg_a| ≤ |d|/4, ‖ℛ(s)‖ ≤ |d|/4 and ‖𝖲̂(s)^{−1}‖ ≤ 2/|d| ≤ 2e^K. Let |d|/(4g_max) ≤ |s| ≤ s_\*. By (6.11) each of the at most 9k ordered eigenvalues of ς𝖬(s) increases on (0,s_\*] and on [−s_\*,0) at least at the rate |d|/(2s_\*²) = C₁₄/(2η₀) ≥ 1. So outside a set of measure ≤ 40ke^{−K} all of them are ≥ e^{−K} in modulus, and then ‖𝖲̂(s)^{−1}‖ ≤ |s|^{−1}e^K ≤ Ce^{2K}. By (6.9) ‖T̂(s)^{−1}‖ ≤ e^{3K} for real |s| ≤ ρ outside a set of measure ≤ Cke^{−K}.

*Case |d| < e^{−K}.* By (6.15) [AE, Lemma 5.3] applies with u_m = s_m = e^{−K/4}, log(ρ/s_m) ≤ K: |F(s)| ≥ e^{−C₀K²Ξ} for s_m ≤ |s| ≤ ρ/16 outside a set of measure ≤ C₀ρe^{−K}, and ‖T̂(s)^{−1}‖ ≤ e^{CK} there by (6.14). The set |s| < s_m has measure 2e^{−K/4}.

In both cases: for real s, |s| ≤ ρ/16, outside a set of measure ≤ e^{−K/5} we have |det 𝖲₁(s)| ≥ e^{−CK²Ξ} and ‖T̂(s)^{−1}‖ ≤ e^{CK}. Hence ‖𝖲₁(s)^{−1}‖ ≤ ‖𝖲₁(s)‖^{𝗋−1}/|det 𝖲₁(s)| ≤ e^{CK²Ξ}, and by the block formula ‖T(s)^{−1}‖ ≤ C(1+‖T̂(s)^{−1}‖)²(1+‖𝖲₁(s)^{−1}‖) ≤ e^{CK²Ξ}. By (6.6) and (6.1)

  K²Ξ ≤ CK²(m₀^{C_s}+K)(M̃+K) ≤ CN^{6σ+0.01+0.01} ≤ N^{0.025}, since σ ≤ 5·10^{−6}.

So ‖T(s)^{−1}‖ ≤ ½exp(N^{0.03}) for real |s| ≤ ρ/20 outside a set of measure ≤ e^{−K/5} ≤ exp(−N^{2σ}). With 6.2 the proposition is proved. ∎

## 7. The induction

Let c₃ = (20/21)^{48} = 0.0961…, l₀ = ⌈N^{c₃}⌉ as in [V2, Lemma 6.3], let ε_a, C_s be the constants of Lemmas 5.4, 5.3, and put

  ε = ϱ₀·min{σ²/50, ε_a/40, 1/(50C_s)}, ε₂ = 3ε/ϱ₀, M₁ = ⌈N^{0.03}⌉.  (7.1)

So ε and ε₂ depend only on i and C_int. With m₀ = ⌈N^ε⌉, M₀ = ⌈N^{ε₂}⌉, M̃ = ⌈M₀^{2/σ}⌉ we have for N ≥ C: (6.1), and

  M₀^{1/ε_a} ≤ l₀, M₀^{C_s} ≤ ½l₀^{4/5}, M̃ ≤ N^{c₃/25}, 10N ≤ exp(M₀^σ/4), 2exp(−M₀^{ϱ₀}) ≤ ρ² = e^{−2Γm₀}, M₁^{σ₀} ≥ N^{3σ}.  (7.2)

[ε₂/ε_a ≤ 3/40 < c₃; ε₂C_s ≤ 3/50 < (4/5)c₃; 2ε₂/σ ≤ 6σ/50 < 0.003; M₀^{ϱ₀} ≥ N^{3ε}; 0.03σ₀ ≥ 3σ; and for (6.1): εC_s < 0.01, M̃^σ ≥ M₀² ≥ m₀², 2ε ≤ 3σ.]

**7.1 A decay lemma with two window sizes.** We use [AE, Lemma 7.1]. It is a statement on real operators H = Δ+V, |V−E| ≤ C_V, with the numbers l₀, m₀, M₁, γ_M, b, and its proof uses only [V1, Lemmas 6.3, 6.4], which are the same as [V2, Lemmas 6.3, 6.4]: *let N ≥ C(C_V,ε,γ₃) and suppose*

- (D1′) *at most N^{4/5} sites of Q_N(x₀) are weakly M-good for (H,E) neither for M = m₀ nor for M = M₁;*
- (D2) *for every square S = Q_L(y) ⊂ Q_N(x₀) with l₀ ≤ L ≤ N: ‖(H−E)u‖ ≥ exp(−L^{0.9})‖u‖ for all u supported in S.*

*Then x₀ is N-good for (H,E).* (There γ₃ = (log λ)/200, but only 0 < γ₃ ≤ 1 is used.) As before, it can be applied to the operators 𝖪_t^W, because (−1)^{n₂} conjugates Δ₁−Δ₂+V into Δ+V. The same remark applies to all lemmas of [V2, Section 6].

**7.2 The result.**

**Proposition 7.1.** In each of the cases (R), (N+), (N−) there is a constant M₂ with the following property; it depends on v, ω, i, C_int, and on φ̂ only through c₀ in the cases (R), (N+), and only through m₁ in the case (N−). If sup|U| ≤ exp(−2γ₃M₂^{2/ε}), then (L)_M holds for all integers M ≥ M₂.

**Proof.** Choose M₂ so large that all conditions "M ≥ C", "N ≥ C" in Sections 5–7 hold for M, N ≥ M₂. Let sup|U| ≤ exp(−2γ₃M₂^{2/ε}). Then (L)\_M holds for M₂ ≤ M ≤ M₂^{2/ε} by Lemma 5.2. Let N > M₂^{2/ε} be an integer such that (L)\_M holds for all M with M₂ ≤ M < N. Then M₂ ≤ m₀ ≤ M₀ ≤ M̃ < N and (L)\_{m₀}, (L)\_{M₀}, (L)_{M̃} hold. We show (L)_N.

Fix W ∈ 𝒲, |d| ≤ D_max and a strip site x₀ at scale N, i.e. |𝗎(x₀)| ≤ ΥN. Let j₀ = 𝗐(x₀) and 𝔬 = ρ² = e^{−2Γm₀}. If |d| ≥ 𝔬 or τ = +1 let 𝒯 = R/Z. If |d| < 𝔬 and τ = −1 let

  𝒯 = {t ∈ R/Z : ‖2t−φ̂+jω‖ ≥ 𝔬 for all integers j with |j−j₀| ≤ 5N}.

*Step 1 (t ∈ 𝒯).* Let S = Q_L(y) ⊂ Q_N(x₀), l₀ ≤ L ≤ N. For t ∈ 𝒯 the hypotheses of Lemma 5.4 (ii) hold with M = M₀ and x = y: |𝗎(y)| ≤ (Υ+2)N ≤ exp(M₀^{σ₀}/4), 𝔬 ≥ 2exp(−M₀^{ϱ₀}), and |j−𝗐(y)| ≤ 2L+2M₀ implies |j−j₀| ≤ 2(N−L)+2L+2M₀ ≤ 5N. By Lemmas 5.3 and 5.4 (note |𝗐(n)−𝗐(y)| ≤ 2L ≤ exp(M₀^σ/4) for n ∈ S)

  at most M₀^{C_s}+½L^{4/5} ≤ L^{4/5} sites of S are not fairly M₀-good for (𝖪_t^W,d), for every t ∈ 𝒯.  (7.3)

By (L)_{M̃} for the strip sites and Lemma 5.1 for the free sites (at scale M̃) the set of t ∈ R/Z for which some site of Q_N(x₀) is not M̃-good for (𝖪_t^W,d) has measure ≤ 2(2N+1)²exp(−M̃^σ) ≤ 2(2N+1)²exp(−M₀²) < e^{−4γ₃M₀}.  (7.4)

𝒯 is the circle or the complement of at most 22N arcs of length 𝔬, whose centres t satisfy 2t ≡ φ̂−jω and have mutual distances ≥ ½min(½,min_{1≤|j|≤10N}‖jω‖) ≥ cN^{−1.01}. So 𝒯 is an interval of length 1 (circle cut at a point) or a union of ≤ 22N intervals of length ≥ cN^{−1.01}. We apply [V2, Lemma 6.2] with 𝖤(s) = d on each of these intervals I. There |I| ≥ 1 is supposed; the proof uses only |I| ≤ 2 and that |I| is not smaller than the number r = e^{−2γ₃M₀}/(4C_A) in it, so that I∩[s₀−r/8,s₀+r/8] has length ≥ r/8 for s₀ ∈ I. The potential of 𝖪_t^W is a holomorphic function of t in a strip. (W1) with 𝔪 = L^{4/5} is (7.3), and (W2) is (7.4). The condition M₀ ≥ C₇log(2L+3) there holds. With L^{1/25} in place of the K there we get: for t ∈ 𝒯 outside a set of measure ≤ CN·exp(−L^{1/25}),

  ‖(𝖪_t^W−d)u‖ ≥ exp(−C₇L^{1/25}L^{4/5}M̃)‖u‖ ≥ exp(−L^{0.9})‖u‖ for all u supported in S.

There are ≤ 9N³ squares S. So for t ∈ 𝒯 outside a set of measure ≤ CN⁴exp(−N^{c₃/25}) condition (D2) of [V2, Lemma 6.3] holds, (D1) holds by (7.3) with L = N, and by [V2, Lemma 6.4] (with ε₂ in place of ε₁) x₀ is N-good for (𝖪_t^W,d). As c₃/25 > 2σ, the exceptional set has measure ≤ ½exp(−N^σ). If |d| ≥ 𝔬 or τ = +1 this proves (L)_N.

*Step 2 (t ∉ 𝒯).* Let |d| < 𝔬 = ρ², τ = −1 and t ∉ 𝒯. Then there are p ∈ Z with |p−j₀| ≤ 5N, t_\* with 2t_\*−φ̂+pω ∈ Z and a real s, |s| < ρ², with t ≡ t_\*+s/2 mod 1. For given N, j₀ there are ≤ 22N pairs (p,t_\*) with t_\* ∈ [0,1). Fix one of them. We show that x₀ is N-good for (𝖪_t^W,d) for all these s outside a set of measure ≤ exp(−½N^{2σ}); then the total measure of the exceptional t ∉ 𝒯 is ≤ 22N·exp(−½N^{2σ}) ≤ ½exp(−N^σ), and (L)_N is proved.

*(D2).* For n ∈ Q_N(x₀) we have |n₁−n₂−p| ≤ 7N, |n₁+n₂| ≤ (Υ+2)N, hence |n₁−p/2| ≤ (Υ+9)N/2 ≤ ΥN and |n₂+p/2| ≤ ΥN. (Υ ≥ 9.) So Proposition 6.1 applies to all u supported in Q_N(x₀). Outside a set of s of measure ≤ exp(−N^{2σ}) we get ‖(𝖪_t^W−d)u‖ ≥ exp(−N^{0.03})‖u‖ for these u. This implies (D2), because N^{0.03} ≤ l₀^{0.9}.

*(D1′).* We go through the sites n ∈ Q_N(x₀).
1. Strip sites at scale m₀, |𝗎(n)| ≤ Υm₀: by (L)_{m₀} and Lemma 5.3 at most m₀^{C_s} of them are not fairly m₀-good for (𝖪_t^W,d).
2. |𝗎(n)| > Υm₀ and |n₁−n₂−p| > m₀. In the notation of 6.1 the phases of the site n at t are congruent to z+(n₁−p′)ω+s/2 and φ̂−t_*+n₂ω−s/2 ≡ z+(n₂+p′+p₀)ω−s/2. So with q₁ = n₁−p′, q₂ = n₂+p′+p₀ we have |q₁−q₂| = |n₁−n₂−p| > m₀. Moreover |q₁| ≤ |n₁−p/2|+1, |q₂| ≤ |n₂+p/2|+1, so |q_i|+m₀ ≤ k = 10ΥN. By (6.1), 𝗅(k) ≤ m₀^{1/2}; |d| < ρ² ≤ ½𝖰^{−1} and |s| ≤ ρ² ≤ e^{−5γ₃m₀}. So Lemma 4.4 with x = z and M = m₀ gives 𝒥_{m₀,γ₃}(n;𝖪_t^0,d) ≤ ¼e^{−2γ₃m₀}. As n is free at scale m₀, it is m₀-good for (𝖪_t^W,d) by (5.1) and (5.3).
3. |n₁−n₂−p| ≤ m₀ and |𝗎(n)| > ΥM₁. These are free sites at scale M₁, and there are ≤ CNm₀ of them. By Lemma 5.1 they are all M₁-good for (𝖪_t^W,d) for t outside a set of measure ≤ CNm₀exp(−M₁^{σ₀}) ≤ ¼exp(−N^{2σ}), see (7.2); in s the measure is twice as large.
4. |n₁−n₂−p| ≤ m₀ and |𝗎(n)| ≤ ΥM₁: there are at most Cm₀M₁ such sites.

So for s outside a set of measure ≤ Cexp(−N^{2σ}) at most m₀^{C_s}+Cm₀M₁ ≤ N^{4/5} sites of Q_N(x₀) are weakly good neither at scale m₀ nor at scale M₁. This is (D1′), and 7.1 shows that x₀ is N-good for (𝖪_t^W,d). ∎

**7.3 The sets 𝒦_𝗊^{(i)} and the function 𝗆.** Let v, τ, 𝖼, E₀ and C_int be fixed, φ̂ = τφ+𝖼, where τ = −1 if v is reflection symmetric (see 1.4). For integers 𝗊 ≥ i ≥ 10³ let 𝒦_𝗊^{(i)} be the set of all (ω,φ) ∈ [0,1]×R such that, with the numbers γ₃, ϱ₀, σ₀, σ, Υ belonging to i,
- ω ∈ DC(1/𝗊);
- ‖φ̂−c_r+jω‖ ≥ e^{−𝗊}(1+|j|)^{−1.01} for all j ∈ Z, if v(c_r−x) = v(x); and ‖φ̂+jω‖ ≥ e^{−𝗊}(1+|j|)^{−1.01} for all j ∈ Z, if v is not reflection symmetric and τ = +1;
- (F)_M of 3.4 holds for all integers M ≥ 𝗊;
- (L)_M holds for all integers M ≥ 𝗊 and for the classes 𝒲 of all U ∈ 𝒱(C_int) with sup|U| ≤ e^{−𝗊}.

Let 𝗆(ω,φ) ∈ {10³,10³+1,…}∪{∞} be the smallest 𝗊 for which there is an i ≤ 𝗊 with (ω,φ) ∈ 𝒦_𝗊^{(i)} (∞ if there is none).

**Lemma 7.2.** (1) 𝒦_𝗊^{(i)} is closed, 1-periodic in φ, and 𝒦_𝗊^{(i)} ⊂ 𝒦_{𝗊+1}^{(i)}. So {𝗆 ≤ 𝗊} = ∪_{10³≤i≤𝗊}𝒦_𝗊^{(i)} is closed. (2) Statement (0) of Theorem 1 is true.

Proof. (1) Periodicity and monotonicity are clear. DC(1/𝗊) and the conditions of the second kind are closed. For given M, W (built from a given U), n, d the set {(ω,φ,t) : 𝒥_{M,γ_M}(n;𝖪_t^W,d) > e^{−2γ_MM}} is open, because 𝒥 is continuous ([V2, (5.4)]). So the measure of its t-section is a lower semicontinuous function of (ω,φ), and the condition that it is ≤ e^{−M^σ} is closed. (L)_M is an intersection of such conditions. The same holds for (F)_M: fix M, d, 𝔬, x, y, e. The set of all (ω,x′,y′) with (x′,y′) ∈ 𝔉_M(𝔬) is closed. So the set of all (ω,s) ∈ [0,1]² for which s belongs to the set in (F)_M is relatively open, and the measure of its s-section is lower semicontinuous in ω.

(2) Let ω ∈ 𝔄_♯(v)∩[0,1]. In the cases (R), (N+) let 𝖽_{φ₀}(ω,φ) > 0; by (1.9) the condition of Section 5 holds with c₀ = min(½,𝖽_{φ₀}(ω,φ)). In the case (N−) the four numbers z = ½(𝖼−φ−p₀ω+i₀) belong to ∪_{m₁}𝒯(m₁) for a.e. φ, by 4.1; as the sets 𝒯(m₁) increase, there is then an m₁ ≥ C₂₂ for all four of them. Take i = i(ω). By Proposition 3.4, (F)\_M holds for M ≥ M_\*(ω,i), and by Proposition 7.1, (L)_M holds for all M ≥ M₂ and all U ∈ 𝒱(C_int) with sup|U| ≤ exp(−2γ₃M₂^{2/ε}). Hence (ω,φ) ∈ 𝒦_𝗊^{(i)} for all sufficiently large 𝗊. In the cases (R), (N+) how large 𝗊 has to be depends on φ only through c₀, and it can be chosen as a non-increasing function of c₀. This gives the uniform statement in (0). ∎

## 8. Localization

**8.0 Setting.** Let v, τ, 𝖼, E₀, C_int be as in Theorem 1 and 7.3; in particular τ = −1 if v is reflection symmetric. In this section fix integers 𝗊 ≥ i ≥ 10³ and U ∈ 𝒱(C_int) with sup|U| ≤ e^{−𝗊}, and let W(n₁,n₂) = U(n₁,τn₂). The numbers γ₃, ϱ₀, σ₀, σ, ε, ε₂, Υ belong to i. For ω ∈ R and ϑ = (ϑ₁,ϑ₂) ∈ R² let

  𝖪_{ω,ϑ} = K_{ϑ₁,ϑ₂}+W, i.e. (𝖪_{ω,ϑ}ψ)(n) = ψ(n₁+1,n₂)+ψ(n₁−1,n₂)−ψ(n₁,n₂+1)−ψ(n₁,n₂−1)+[v(ϑ₁+n₁ω)−v(ϑ₂+n₂ω)+W(n)]ψ(n).

By 1.4, with the unitary operator (Vψ)(n) = (−1)^{n₂}ψ(n₁,τn₂),

  V(H_{ω,θ,U}−E₀)V^{−1} = 𝖪_{ω,ϑ}, ϑ = (θ₁,τθ₂+𝖼), and 𝖪_{ω,ϑ} = 𝖪_t^W for t = ϑ₁, φ̂ = ϑ₂−τϑ₁ = τ(θ₂−θ₁)+𝖼.  (8.0)

We have |(Vψ)(n)| = |ψ(n₁,τn₂)|. So Hψ = Eψ is equivalent to 𝖪_{ω,ϑ}(Vψ) = d(Vψ), d = E−E₀, and polynomial bounds, exponential decay and the statements (a)–(d) of Theorem 1 can be proved for 𝖪_{ω,ϑ} instead of H, with d in place of E−E₀.

If (ω,φ) ∈ 𝒦_𝗊^{(i)}, then (L)\_M and (F)\_M hold for all M ≥ 𝗊, ω ∈ DC(1/𝗊), and in the cases (R), (N+) the condition on φ̂ holds with c₀ = e^{−𝗊}. So by the remark at the end of Section 5 all lemmas of Section 5 hold with constants that are the same for all (ω,φ) ∈ 𝒦_𝗊^{(i)}. The constants C and the condition "N large" may depend on 𝗊, i, v, C_int, on a number δ ∈ (0,1], and in 8.2–8.4 on an integer p ≥ 2 (the exponent in the polynomial bound for ψ), but not on (ω,φ) ∈ 𝒦_𝗊^{(i)}, on ϑ, on energies or on solutions ψ. The sets 𝐁_N(ϑ), T_N and F_{𝗊,i} below do not depend on p.

This section is [AE, Section 8] with the following changes: the exponent 1/5 is replaced by ϱ₀, the boxes are defined with truncated Fourier series as in [V2, Section 8], and the direction (1,1) is replaced by (1,τ). As the bookkeeping is delicate, we write it out.

**8.1 Elimination of the energies that are not too small.** For an integer N let

  C₄ = σ/(4ε₂), M = ⌈(log 𝖶)^{C₄}⌉, M₀ = ⌈M^{ε₂}⌉, M̃ = ⌈M₀^{2/σ}⌉, l₀ = ⌈M^{c₃}⌉,

where the numbers 𝖶 = 𝖶_N and δ′ = δ′_N are chosen in one of two ways:

  (I) 𝖶_N = N^{100}, δ′_N = δ;
  (II) 𝖶_N = ⌈exp((log N)^{K₁})⌉ with K₁ = 20/(σ²ϱ₀), δ′_N = 4exp(−M₀^{ϱ₀}).

M₀, M̃, l₀ are the numbers of Section 7 with M in place of N; so (7.2) holds with M in place of N, for N large. As ε₂ ≤ 3σ²/50, we have σC₄ > 4 and M^σ ≥ (log 𝖶)³; and M₀ ≤ M̃ ≤ C(log 𝖶)^{1/2}, hence for N large

  𝖶^{−1/2} ≤ ¼exp(−γ_{M′}M′−M′^b) for M′ ∈ {M₀,M̃}, and 𝖶^{−1/2} ≤ 4exp(−M₀^{ϱ₀}) ≤ δ′_N ≤ 1.  (8.1)

In case (II) M₀^{ϱ₀} ≥ (log 𝖶)^{σϱ₀/4} ≥ (log N)^{5/σ}, so

  δ′_N ≤ 4exp(−(log N)^{5/σ}).  (8.2)

Fix ϑ ∈ R², put Ω = {ω ∈ [0,1] : (ω,φ) ∈ 𝒦_𝗊^{(i)}} for the φ with τφ+𝖼 = ϑ₂−τϑ₁. Let ṽ be the Fourier partial sum of v with the frequencies |j| ≤ N²; it is real, and |v−ṽ| ≤ Ce^{−cN²} on R. For y ∈ Z² let 𝖪̃^{(N′,y)}\_ω be the restriction (Dirichlet) of the operator with ṽ in place of v, and with the given W, to ℓ²(Q_{N′}(y)). Let 𝐁_N(ϑ) be the set of all ω ∈ [0,1] for which there are y ∈ Q_N(0), an integer N′ ∈ [N/2,N], an eigenvalue e of 𝖪̃^{(N′,y)}\_ω with |e| ≥ 3δ′\_N/4, and x ∈ Z² with 𝖶/4 ≤ |x| ≤ 4𝖶, such that x is not M-good for (𝖪_{ω,ϑ},e). Note that ‖𝖪_{ω,ϑ}‖ ≤ 4+2sup|v|+sup|U| < D_max−½ and, for N large, all eigenvalues e of the boxes satisfy |e| < D_max−½.

**Proposition 8.1.** |𝐁_N(ϑ)∩Ω| ≤ N^{−2} for N large (for both choices).

**Proof.** *Step 1 (branches).* As in the proof of [V2, Prop. 8.1 (i), (ii)] there is a set 𝒵_N(ϑ) ⊂ [0,1], |𝒵_N(ϑ)| ≤ CN^{10}/𝖶 ≤ CN^{−90}, such that for ω₀ ∈ [0,1]∖𝒵_N(ϑ), y ∈ Q_N(0) and N′ ∈ [N/2,N] the eigenvalues of 𝖪̃^{(N′,y)}_ω in D(ω₀,8/𝖶) are holomorphic functions e(ω) (at most (2N+1)² of them), bounded by C, real for real ω, with |e(ω)−e(ω′)| ≤ CN|ω−ω′| for real ω, ω′ in this disc. [The entries of the box are Laurent polynomials in e^{2πiω} with exponents in [−2N³,2N³], because its sites satisfy |n_i| ≤ 2N. So the discriminant of the product of the different irreducible factors of the characteristic polynomial has at most CN⁷ zeros in C∖{0} for one pair (N′,y), and there are ≤ CN³ pairs.]

*Step 2 (one site and one branch).* Let ω₀ ∈ Ω∖𝒵_N(ϑ), let e(·) be one of these branches, |e(ω₀)| ≥ 5δ′/8 with δ′ = δ′_N, and let 𝖶/4 ≤ |x| ≤ 4𝖶. We claim: for N large

  |{s ∈ [−1,1] : x is not M-good for (H(s),𝖤(s))}| ≤ e^{−M^σ} ≤ exp(−(log 𝖶)³), where H(s) = 𝖪_{ω₀+s/𝖶,ϑ}, 𝖤(s) = e(ω₀+s/𝖶).  (8.3)

Put 𝖾 = x/𝖶, so ¼ ≤ max|𝖾_i| ≤ 4, and d₀ = e(ω₀). For n ∈ Q_{2M}(x) the phases of H(s) are

  ϑ_i+n_i(ω₀+s/𝖶) = (ϑ_i+s𝖾_i)+n_iω₀+(n_i−x_i)s/𝖶.

*Case A: |𝗎(x)| ≤ ΥM.* Then |𝖾₂−τ𝖾₁| ≤ ΥM/𝖶, so 1/5 ≤ |𝖾₁| ≤ 5. Let H^{fr}(s) be the operator 𝖪_{ω₀,(ϑ₁+s𝖾₁,ϑ₂+τs𝖾₁)}. This is the operator 𝖪_t^W of Section 5 for (ω₀,φ), with t = ϑ₁+s𝖾₁.
*Case B: |𝗎(x)| > ΥM.* Let H^{fr}(s) = K_{ϑ₁+s𝖾₁,ϑ₂+s𝖾₂} with the frequency ω₀ and without interaction. For n ∈ Q_{M+M̃}(x) we have |𝗎(n)| > ΥM−2(M+M̃) ≥ (Υ−3)M, so |W(n)| ≤ e^{−20M} ≤ 1/𝖶 by (5.1).

In both cases the potentials of H(s) and H^{fr}(s) differ on Q_{M+M̃}(x) by at most CM/𝖶, and |𝖤(s)−d₀| ≤ CN/𝖶; the sum is ≤ 𝖶^{−1/2}. By [V2, (5.1)] and (8.1): *if n ∈ Q_M(x) is fairly M′-good for (H^{fr}(s),d₀), M′ ∈ {M₀,M̃}, then n is weakly M′-good for (H(s),𝖤(s)).*

We verify the assumptions of [V2, Lemma 6.2] for the pair (H(s),𝖤(s)), I = [−1,1], with M₀, M̃, and for S = Q_L(z) ⊂ Q_M(x), l₀ ≤ L ≤ M.
- Holomorphy: let h₁ > 0 be such that v is bounded and holomorphic for |Im z| < 6h₁, h₁ ≤ 1. For s ∈ D(s₀,h₁), s₀ ∈ I, n ∈ Q_{2M}(x) we have |Im(n_is/𝖶)| ≤ 5h₁ and |s| ≤ 2 < 8, so the potential and 𝖤(·) are holomorphic and bounded by C.
- (W1) with 𝔪 = L^{4/5}: for every s ∈ I at most L^{4/5} sites of S are not fairly M₀-good for (H^{fr}(s),d₀). In Case A, at most M₀^{C_s} ≤ ½L^{4/5} strip sites (at scale M₀) of S are not fairly M₀-good by Lemma 5.3 with j = 𝗐(z). For the free sites in Case A the interaction is ≤ e^{−20(1+γ₃)M₀} on the windows Q_{M₀}(n) by (5.1), and in Case B it is 0; by Lemma 5.4 (i) with 𝔬 = 2exp(−M₀^{ϱ₀}) ≤ δ′/2 ≤ |d₀| at most ½L^{4/5} of them are not fairly M₀-good.
- (W2): the set of all s ∈ I for which some n ∈ Q_M(x) is not M̃-good for (H^{fr}(s),d₀) has measure ≤ CM²exp(−M̃^σ) ≤ CM²exp(−M₀²) < e^{−4γ₃M₀}. For the strip sites (at scale M̃) in Case A this is (L)\_{M̃}; the map s ↦ ϑ₁+s𝖾₁ has derivative of modulus ≥ 1/5 and covers R/Z at most 12 times. For the free sites in Case A and all sites in Case B we use (F)\_{M̃} on the lines s ↦ (ϑ₁+s𝖾₁,ϑ₂+τs𝖾₁)+(n₁ω₀,n₂ω₀) and s ↦ ϑ+s𝖾+(n₁ω₀,n₂ω₀), with 𝔬 = δ′/2 ≥ exp(−M̃^{ϱ₀}), |d₀| ≥ 𝔬, and (5.3), where in Case A the interaction on Q_{M̃}(n) is estimated by (5.1). (In Case A the vector (𝖾₁,τ𝖾₁) has entries of modulus between 1/5 and 5; we divide the interval I into parts and rescale s, so that (F)_{M̃} applies.)

So by [V2, Lemma 6.2] with L^{1/25} in place of the K there, applied to the ≤ 9M³ squares S: for s ∈ I outside a set of measure ≤ CM³exp(−M^{c₃/25}) ≤ e^{−M^σ} condition (D2) of [V2, Lemma 6.3] holds for (H(s),𝖤(s)) on Q_M(x). (D1) holds for all s ∈ I by (W1) with L = M. By [V2, Lemma 6.4] (with M in place of N and ε₁ = ε₂) x is M-good for (H(s),𝖤(s)) for these s. This is (8.3).

*Step 3 (summation).* For 0 ≤ l < 𝖶 let I_l = [l/𝖶,(l+1)/𝖶]. If I_l contains a point ω₀ ∈ Ω∖𝒵_N(ϑ), then every ω ∈ I_l∩𝐁_N(ϑ) lies, for some N′, y, some branch e(·) and some x, in the image of the set in (8.3) under s ↦ ω₀+s/𝖶; note that |e(ω₀)−e(ω)| ≤ CN/𝖶 < δ′/8 by (8.1). So

  |𝐁_N(ϑ)∩I_l| ≤ CN³·N²·𝖶²·𝖶^{−1}exp(−(log 𝖶)³) ≤ 𝖶^{−1}exp(−(log 𝖶)²),

and |𝐁_N(ϑ)∩Ω| ≤ |𝒵_N(ϑ)|+exp(−(log 𝖶)²) ≤ N^{−2}. ∎

**8.2 Decay if d is not too small.** *Let N be large, ω ∈ Ω∖𝐁_N(ϑ), 𝖪 = 𝖪_{ω,ϑ}. Let 𝖪ψ = dψ, |d| ≥ δ′_N, |ψ(n)| ≤ (1+|n|)^p for all n, and |ψ(y)| ≥ exp(−γ₃N^{ε₂}/4) for some y with |y| ≤ N. Then |ψ(x)| ≤ e^{−γ₃|x|/20} for 𝖶_N/2 ≤ |x| ≤ 2𝖶_N.*

Proof. We have |d| ≤ ‖𝖪‖ < D_max, since a polynomially bounded solution ψ ≢ 0 exists only for d in the spectrum of 𝖪. Let M₄ = ⌈N^{ε₂}⌉. By Lemma 5.3 (j = 𝗐(y)) for the strip sites at scale M₄, and by (5.1) and Lemma 5.4 (i) for the free sites (x = y, L = N, 𝔬 = 2exp(−M₄^{ϱ₀}) ≤ δ′_N, as M₀ ≤ C(log 𝖶)^{1/2} ≤ M₄) at most M₄^{C_s}+½N^{4/5} ≤ N^{4/5} sites of Q_N(y) are not fairly M₄-good for (𝖪,d); here 𝖪 = 𝖪_t^W with t = ϑ₁. There are more than N^{1−ε₂}/50 > N^{4/5} disjoint annuli {n : ||n−y|−N′| ≤ 5M₄} with N/2+5M₄ ≤ N′ ≤ N−5M₄; so one of them consists of fairly M₄-good sites. For |n−y| ∈ {N′,N′+1} we can apply [V2, (5.2)] four times without leaving this annulus:

  |ψ(n)| ≤ (2(2M₄+3)e^{−γ_{M₄}M₄})⁴(2+2N)^p ≤ e^{−1.5γ₃M₄}.

Let u = ψ·1_{Q_{N′}(y)}. Then ‖(𝖪̃^{(N′,y)}_ω−d)u‖ ≤ CN^{1/2}e^{−1.5γ₃M₄}+Ce^{−cN²}‖u‖ and ‖u‖ ≥ |ψ(y)| ≥ e^{−γ₃M₄/4}. So 𝖪̃^{(N′,y)}_ω has an eigenvalue e with |e−d| ≤ e^{−γ₃M₄} ≤ δ′_N/4, and |e| ≥ 3δ′_N/4. As ω ∉ 𝐁_N(ϑ), all x with 𝖶/4 ≤ |x| ≤ 4𝖶 are M-good for (𝖪,e). In both cases M is at most a power of log N, so e^{−γ₃M₄} ≤ ¼e^{−γ_MM−M^b}, and by [V2, (5.1)] these x are weakly M-good for (𝖪,d). For 𝖶/2 ≤ |x| ≤ 2𝖶 apply [V2, (5.2)] ⌊𝖶/(4(M+1))⌋ times:

  |ψ(x)| ≤ (2(2M+3)e^{−γ_MM})^{⌊𝖶/(4(M+1))⌋}(1+4𝖶)^p ≤ e^{−γ₃𝖶/10} ≤ e^{−γ₃|x|/20}. ∎

**8.3 Small d.** For an integer N let M′ = ⌈(log N)^{2/σ}⌉, and let T_N = T_N(ω,φ) be the set of all t ∈ [0,1] for which some x ∈ Q_{4N}(0) is not M′-good for (𝖪_t^W,0). *Let (ω,φ) ∈ 𝒦_𝗊^{(i)} and N large. Then |T_N| ≤ CN²exp(−(log N)²). If t ∈ [0,1]∖T_N, 𝖪_t^Wψ = dψ, |ψ(n)| ≤ (1+|n|)^p for all n, and |d| ≤ δ′_N with the number δ′_N of case (II), then |ψ(y)| ≤ e^{−γ₃N/10} for all y ∈ Q_N(0).*

Proof. For |x| ≤ 4N we have |𝗎(x)| ≤ 8N ≤ exp(M′^{σ₀}); so (L)\_{M′} for the strip sites and Lemma 5.1 for the free sites give |T_N| ≤ (8N+1)²·2exp(−M′^σ). By (8.2) δ′\_N ≤ ¼exp(−γ_{M′}M′−M′^b), because 2/σ < 5/σ. So for t ∉ T_N all x ∈ Q_{4N}(0) are weakly M′-good for (𝖪_t^W,d) by [V2, (5.1)]. For y ∈ Q_N(0) apply [V2, (5.2)] ⌊N/(M′+1)⌋ times, starting at y: |ψ(y)| ≤ (2(2M′+3)e^{−γ_{M′}M′})^{⌊N/(M′+1)⌋}(2+2N)^p ≤ e^{−γ₃N/10}. [γ_{M′} ≥ γ₃/2.] ∎

**8.4 A uniform statement for a.e. phase.** *Let φ ∈ R. For a.e. (ω,t) ∈ [0,1]² with (ω,φ) ∈ 𝒦_𝗊^{(i)} there is for every p ≥ 2 a number N₀ such that the following holds for all integers N ≥ N₀, with 𝖶_N of case (II). Let 𝖪 = 𝖪_{ω,ϑ}, ϑ = (t,φ̂+τt), φ̂ = τφ+𝖼, d ∈ R, 𝖪ψ = dψ, |ψ(n)| ≤ (1+|n|)^p for all n, and |y| ≤ N. Then*

  |ψ(y)| ≤ exp(−γ₃N^{ε₂}/4), or |ψ(x)| ≤ e^{−γ₃|x|/20} for all x with |x| ≥ 𝖶_N/2.  (8.4)

Proof. We use case (II) of 8.1. Let F_{𝗊,i} be the set of all (ω,φ,t) ∈ [0,1]×R×[0,1] with (ω,φ) ∈ 𝒦_𝗊^{(i)} for which, with ϑ = (t,φ̂+τt), ω ∈ 𝐁_N(ϑ) for infinitely many N, or t ∈ T_N(ω,φ) for infinitely many N. It is a Borel set: 𝒦_𝗊^{(i)} is closed, {(ω,φ,t) : ω ∈ 𝐁_N(ϑ)} is a finite union of projections along the compact e-range of sets {det(e−𝖪̃^{(N′,y)}\_ω) = 0, |e| ≥ 3δ′\_N/4, 𝒥_{M,γ_M}(x;𝖪_{ω,ϑ},e) > e^{−2γ_MM}}, which are σ-compact because 𝒥 is continuous, and {(ω,φ,t) : t ∈ T_N(ω,φ)} is relatively open. Fix φ. For fixed t the set of all ω ∈ [0,1] with (ω,φ) ∈ 𝒦_𝗊^{(i)} that belong to infinitely many 𝐁_N((t,φ̂+τt)) is a null set by Proposition 8.1 and the Borel–Cantelli lemma. For fixed ω with (ω,φ) ∈ 𝒦_𝗊^{(i)} the set of all t ∈ [0,1] that belong to infinitely many T_N(ω,φ) is a null set by 8.3. So by Fubini's theorem {(ω,t) : (ω,φ,t) ∈ F_{𝗊,i}} is a null set for every φ.

Let (ω,φ) ∈ 𝒦_𝗊^{(i)}, (ω,φ,t) ∉ F_{𝗊,i}, and let N₀ be so large that ω ∉ 𝐁_j(ϑ), t ∉ T_j(ω,φ), 𝖶_{j+1} ≤ 4𝖶_j, exp(−γ₃j^{ε₂}/4) > e^{−γ₃j/10} for all j ≥ N₀, and that 8.2, 8.3 apply for these j. Let N ≥ N₀, |y| ≤ N, |ψ(y)| > exp(−γ₃N^{ε₂}/4), and let j ≥ N. Then |ψ(y)| > exp(−γ₃j^{ε₂}/4) > e^{−γ₃j/10}, so |d| > δ′_j by 8.3, and 8.2 gives |ψ(x)| ≤ e^{−γ₃|x|/20} for 𝖶_j/2 ≤ |x| ≤ 2𝖶_j. The union of these annuli over j ≥ N is {|x| ≥ 𝖶_N/2}. ∎

**8.5 Proof of Theorem 1 (a), (b), (c).** Let 𝗆 be the function of 7.3; (0) is Lemma 7.2 (2). Let U be as in the theorem. We prove the statements for 𝖪_{ω,ϑ}, see 8.0. By [V2, 9.2] there is a finite measure ν_𝖪 with ν_𝖪(B) = 0 ⇔ χ_B(𝖪) = 0, such that for ν_𝖪-a.e. d there is ψ ≢ 0 with 𝖪ψ = dψ and |ψ(n)| ≤ (1+|n|)². So if every polynomially bounded solution with d ≠ 0 decays exponentially, then ν_𝖪-a.e. d ≠ 0 is an eigenvalue; there are at most countably many eigenvalues, so ν_𝖪 is carried by a countable set (which may contain 0), and the spectrum is pure point.  (∗)

(a) Let θ ∈ R², ϑ = (θ₁,τθ₂+𝖼), φ = θ₂−θ₁. We use case (I) of 8.1. For all integers 𝗊 ≥ i ≥ 10³ with sup|U| ≤ e^{−𝗊} and δ = 1/l, l = 1,2,…, let 𝖭_{𝗊,i,l} be the set of ω with (ω,φ) ∈ 𝒦_𝗊^{(i)} that belong to infinitely many 𝐁_N(ϑ). These are null sets by Proposition 8.1 and the Borel–Cantelli lemma. Let 𝗆(ω,φ) < ∞, sup|U| ≤ exp(−𝗆(ω,φ)), and let ω be in none of the sets 𝖭_{𝗊,i,l}. Let 𝗊 = 𝗆(ω,φ), and i ≤ 𝗊 with (ω,φ) ∈ 𝒦_𝗊^{(i)}. Let ψ ≢ 0 be a polynomially bounded solution of 𝖪ψ = dψ, d ≠ 0; we may assume |ψ(n)| ≤ (1+|n|)^p for some p ≥ 2. Let 1/l ≤ |d|, ψ(y) ≠ 0. For all large N we have |ψ(y)| ≥ exp(−γ₃N^{ε₂}/4), and 8.2 with δ = 1/l shows |ψ(x)| ≤ e^{−γ₃|x|/20} for N^{100}/2 ≤ |x| ≤ 2N^{100}, hence for all large |x|. Here γ₃/20 = 1/(20i) ≥ 1/(20𝗆(ω,φ)). With (∗) this is (a).

(b) Let 𝗊 = 𝗆(ω,φ), (ω,φ) ∈ 𝒦_𝗊^{(i)}. By 8.3 a.e. t ∈ [0,1], and by periodicity a.e. t ∈ R (mod 1), belongs to only finitely many T_N. For such t let 𝖪_t^Wψ = 0, |ψ(n)| ≤ C_ψ(1+|n|)^p. Then 8.3 with d = 0, applied to ψ/C_ψ, gives |ψ(y)| ≤ C_ψe^{−γ₃N/10} for each fixed y and all large N. So ψ = 0.

(c) *Let 𝗊 ≥ i ≥ 10³, sup|U| ≤ e^{−𝗊}, (ω,φ) ∈ 𝒦_𝗊^{(i)}, t ∈ [0,1] and (ω,φ,t) ∉ F_{𝗊,i}. Then the spectrum of 𝖪_{ω,ϑ}, ϑ = (t,φ̂+τt), is pure point, and all polynomially bounded solutions ψ ≢ 0 satisfy |ψ(x)| ≤ e^{−γ₃|x|/20}·C_ψ.* (∗∗) For then we have (8.4). If ψ ≢ 0 is a polynomially bounded solution, normalized as in (a), and ψ(y) ≠ 0, then the first alternative in (8.4) is false for N large, so |ψ(x)| ≤ e^{−γ₃|x|/20} for all large |x|. The spectrum is pure point by (∗).

If 𝗆(ω,φ) < ∞ and sup|U| ≤ exp(−𝗆(ω,φ)), we take 𝗊 = 𝗆(ω,φ) and an i as above. The set of all (ω,φ,t) that belong to F_{𝗊,i} for some 𝗊 ≥ i with sup|U| ≤ e^{−𝗊} is a Borel set, and by 8.4 its section at φ is a null set for every φ. So for every fixed φ (∗∗) applies for a.e. (ω,t) in question, and also for a.e. (ω,φ,t) in question. With periodicity in t and the change of variables θ = (t,φ+t) this is (c). ∎

**8.6 Proof of Theorem 1 (d) (dynamical localization).** Let (ω,φ,t) be as in (∗∗) in 8.5, so (8.4) holds for N ≥ N₀ (with p = 2) and 𝖪 = 𝖪_{ω,ϑ} has pure point spectrum. Let (ψ_j) be an orthonormal basis of ℓ²(Z²) that consists of eigenvectors of 𝖪, 𝖪ψ_j = d_jψ_j. As |ψ_j(n)| ≤ 1, (8.4) applies to all ψ_j. Fix n ∈ Z². For N ≥ max(N₀,|n|) put 𝖩_N = {j : |ψ_j(n)| > exp(−γ₃N^{ε₂}/4)}. For j ∈ 𝖩_N we have |ψ_j(x)| ≤ e^{−γ₃|x|/20} for |x| ≥ 𝖶_N/2, so for N large Σ_{|x|<𝖶_N/2}|ψ_j(x)|² ≥ ½. As Σ_j|ψ_j(x)|² = 1 for every x, summation over j ∈ 𝖩_N gives

  #𝖩_N ≤ 2(𝖶_N+1)².  (8.5)

Let m ∈ Z² with |m| large, and let N be the largest integer with 𝖶_N/2 ≤ |m|; so |m| < 𝖶_{N+1}/2 ≤ 2𝖶_N. Let f be a Borel function with |f| ≤ 1. The sets 𝖩_l increase with l, and every label j with ψ_j(n) ≠ 0 belongs to 𝖩_l for l large. So by (8.4) for j ∈ 𝖩_N, by the definition of 𝖩_l for the other j, and by (8.5)

  |⟨δ_m,f(𝖪)δ_n⟩| ≤ Σ_j|ψ_j(m)ψ_j(n)| ≤ Σ_{j∈𝖩_N}|ψ_j(m)|+Σ_{l≥N}Σ_{j∈𝖩_{l+1}∖𝖩_l}|ψ_j(n)|
   ≤ 2(𝖶_N+1)²e^{−γ₃|m|/20}+Σ_{l≥N}2(𝖶_{l+1}+1)²exp(−γ₃l^{ε₂}/4) ≤ exp(−γ₃N^{ε₂}/8),  (8.6)

because log 𝖶_{l+1} is at most a power of log l. In case (II) |m| ≤ 2𝖶_N gives log N ≥ (½log|m|)^{1/K₁} for |m| large. So N^{ε₂} ≥ exp(ε₂(½log|m|)^{1/K₁}), which is larger than every power of log|m|. This proves (1.6).

The second statement of (d) is proved in the same way with case (I). Let θ and ω be as in the proof of (a), and δ = 1/l₁, l₁ ∈ N. As ω ∉ 𝖭_{𝗊,i,l₁}, 8.2 gives (8.4) with 𝖶_N = N^{100} for all N ≥ N₀ and all eigenvectors ψ_j with |d_j| ≥ δ. If only the j with |d_j| ≥ δ are admitted in the definition of 𝖩_N and in the sums, then (8.5) and (8.6) hold, and now N ≥ (|m|/2)^{1/100}. So |⟨δ_m,(f·1_{|d|≥δ})(𝖪)δ_n⟩| ≤ exp(−(γ₃/8)(|m|/2)^{ε₂/100}) for |m| large, and (1.7) follows with c₁₈ = ε₂/200. By (7.1), and since C_s depends only on C_int, ε₂ is a non-increasing function of i, and i ≤ 𝗆(ω,φ). So (1.7) also holds if ε₂ is replaced by its value for i = 𝗆(ω,φ), and then c₁₈ depends only on C_int and on 𝗆(ω,φ). ∎

**8.7 Proof of Corollary 2.** (i) The set {𝗆 ≤ 𝗊} is closed, and by (0) and the assumption on 𝔄_♯(v), 𝗆(ω,φ) < ∞ for a.e. (ω,φ) ∈ [0,1]². So there is 𝗊 such that 𝗆 ≤ 𝗊 on [0,1]² outside a set of measure ≤ η. Put ε_η = e^{−𝗊}, and let sup|U| ≤ ε_η. If 𝗆(ω,φ) ≤ 𝗊, then (ω,φ) ∈ 𝒦_𝗊^{(i)} for some i ≤ 𝗊, and (∗∗) in 8.5 and the proof in 8.6 give the claim for all t with (ω,φ,t) ∉ F_{𝗊,i}. By 8.4 and Fubini the set of all other (ω,φ,t) ∈ [0,1]³ has measure ≤ η. The map (ω,θ₁,θ₂) ↦ (ω,θ₂−θ₁ mod 1,θ₁) preserves the measure on [0,1]³.

(ii) Let 𝖽(ω,φ) = inf_{j∈Z}(1+|j|)^{1.01}‖φ−φ₀+jω‖. For c ∈ (0,½] and 𝗊 let A_{𝗊,c} be the set of all ω ∈ [0,1] such that 𝗆(ω,φ′) ≤ 𝗊 for all φ′ ∈ R with 𝖽(ω,φ′) ≥ c. By periodicity it is enough to consider φ′ ∈ [0,1]; so [0,1]∖A_{𝗊,c} is the projection of the set of all (ω,φ′) ∈ [0,1]² with 𝗆(ω,φ′) > 𝗊, 𝖽(ω,φ′) ≥ c. This set is σ-compact, so A_{𝗊,c} is a Borel set. It increases with 𝗊, and by (0) every ω ∈ 𝔄_♯(v)∩[0,1] belongs to A_{𝗊,c} for 𝗊 large. Hence |A_{𝗊,c}| → 1 for 𝗊 → ∞. For φ with ‖φ−φ₀‖ ≥ η and c ≤ η the set of all ω ∈ [0,1] with 𝖽(ω,φ) < c is contained in the union over j ≠ 0 of the sets {‖φ−φ₀+jω‖ < c(1+|j|)^{−1.01}} and has measure ≤ C′c. Choose c ≤ η with C′c ≤ η/2, then 𝗊 with |[0,1]∖A_{𝗊,c}| ≤ η/2, and put ε_η = e^{−𝗊}. Let sup|U| ≤ ε_η, ω ∈ A_{𝗊,c}, 𝖽(ω,φ) ≥ c. Then (ω,φ) ∈ 𝒦_𝗊^{(i)} for some i ≤ 𝗊. By 8.4 {(ω,t) : (ω,φ,t) ∈ F_{𝗊,i}} is a null set, so (∗∗) and 8.6 give the claim for a.e. (ω,t) with such ω. The remaining ω form a set of measure ≤ η. In Corollary 2 we take for ε_η the smaller one of the two numbers chosen in (i) and (ii). ∎

## 9. Examples: the proofs of Corollaries 3 and 4

**9.1 How to see that a is not constant.** Let ω ∈ 𝔄(v)∩DC_♯ satisfy (A1), and let 𝒪, ℓ, 𝓦, a be as in 1.2 and [V2, 11.3, 11.4]; so Re 𝓦 = ℓ and a = (𝓦−𝓦^♯)/(4πi) on the connected set 𝒪. For real x ∈ 𝒪 we have (𝓦^♯)′(x) = conj 𝓦′(x), hence

  a′(x) = (1/2π)Im 𝓦′(x) = −(1/2π)(∂ℓ/∂e₂)(x), where e = e₁+ie₂.  (9.1)

So a is constant if and only if ∂ℓ/∂e₂ = 0 on 𝒪∩R. In the examples below r₀ ≥ 5. Then every point e of the range of v belongs to 𝒪: if v(x) = e, then ‖(h_v(x)−e)δ₀‖ = √2, so dist(e,Σ) ≤ √2. Neither L nor a changes if v(x) is replaced by v(x+s).

**9.2 Corollary 3 (i).** Let v₀ be as in the corollary, 𝖱 = [min v₀,max v₀]. By [V2, 18.4], for λ ≥ λ₀(v₀) we have 𝔄(λv₀) = R∖Q, the radius 5 is admissible for every irrational ω, and all bounded gaps are shorter than 4. So (A1) holds for all ω ∈ DC_♯. If v₀ is reflection symmetric, we are done. Suppose that it is not.

*The limit λ → ∞.* Let h₂, c₁, c′ be as in [V2, 18.4 (i), (ii)], and c₂ = min(c₁,c′/2). Then |v₀(z)−E′| ≥ c′/2 for all complex E′ with dist(E′,𝖱) ≤ c₂ and all z with h₂/2 ≤ |Im z| ≤ h₂. For these E′ let G(E′,y) = ∫₀¹log|v₀(x+iy)−E′|dx, h₂/2 ≤ y ≤ h₂. Its slope in y is a multiple of 2π and continuous in E′; so it is 2π, as for real E′, and G₀(E′) = G(E′,y)−2πy does not depend on y. As in [V2, 18.4 (iii)], if λ is large, the cocycle A_e(·+iy) with e = λE′ and v = λv₀ is uniformly hyperbolic for these E′ and y, and L(λE′,y) = log λ+G(E′,y)+O(1/λ), uniformly in E′, y and ω. So L(λE′,·) has slope 2π on [h₂/2,h₂], and

  ℓ_λ(E′) := L(λE′,y)−2πy = log λ+G₀(E′)+O(1/λ) for dist(E′,𝖱) ≤ c₂.

ℓ_λ and G₀ are harmonic functions of E′ for dist(E′,𝖱) < c₂. Therefore also their first derivatives at the points of 𝖱 differ by O(1/λ), uniformly in ω.

*The derivative of G₀.* Let s be an interior point of 𝖱 that is not a critical value of v₀. The equation v₀(x) = s has two solutions x_±(s) in a period, v₀′(x₊) > 0 > v₀′(x₋). For small δ > 0 let z_±(s±iδ) be the zeros of v₀−(s±iδ) near x_±(s), so z₊(s+iδ) = x₊+iδ/v₀′(x₊)+O(δ²) and z₋(s−iδ) = x₋−iδ/v₀′(x₋)+O(δ²) are in the upper half-plane. By [V2, 18.4 (i)] and Hurwitz's theorem v₀−(s+iδ) has no other zero with 0 ≤ Im z ≤ h₂ (mod 1), and similarly for v₀−(s−iδ) and z₋. The winding number of x ↦ v₀(x)−(s±iδ), x ∈ [0,1], is 0. So the slope of G(s+iδ,·) is 0 on [0,Im z₊(s+iδ)] and 2π on [Im z₊(s+iδ),h₂], and G₀(s+iδ) = G(s+iδ,0)−2πIm z₊(s+iδ), G₀(s−iδ) = G(s−iδ,0)−2πIm z₋(s−iδ). Since G(s+iδ,0) = G(s−iδ,0),

  G₀(s+iδ)−G₀(s−iδ) = −2πδ(1/v₀′(x₊(s))+1/v₀′(x₋(s)))+O(δ²) = −2πδ(x₊+x₋)′(s)+O(δ²).

So ∂G₀/∂e₂ = −π(x₊+x₋)′ at s. If this were 0 for all these s, then x₊+x₋ would be equal to a constant c_r on an interval, so v₀(c_r−x) = v₀(x) on an interval and hence everywhere, against our assumption. So there is a point s₁ in 𝖱 with (∂G₀/∂e₂)(s₁) ≠ 0. For λ ≥ λ₂(v₀) and all irrational ω also (∂ℓ_λ/∂e₂)(s₁) ≠ 0. The point λs₁ is in the range of v = λv₀, hence in 𝒪, and ℓ(e) = ℓ_λ(e/λ) near it. By (9.1) a is not constant. So (A2) holds, and 𝔄_♯(v) = DC_♯. ∎

**9.3 Corollary 3 (ii), (iii).** Let λ > 1, and let R₀ = 6λ+11, y_a, h₁, η₁ be the numbers of [V2, 18.3] for λ₁ = λ₂ = λ. By [V2, 18.3], if |f| ≤ η₁ on |Im z| < h₁, then 𝔄(v) = R∖Q for v = 2λcos2πx+f, and r₀ = 4λ+7 is an admissible radius for every irrational ω; all bounded gaps of Σ are shorter than 4 (1.2, Remark (i)). So (A1) holds for all ω ∈ DC_♯. This proves (iii).

Let f be a real trigonometric polynomial of degree ≤ K, |f| ≤ κ on R. Then |f| ≤ C(K,λ)κ for |Im z| < h₁, and (A1) holds if κ is small. In the following C and c depend on λ and K only. After a translation of x we may assume that the first Fourier coefficient λ+f̂(1) of v is positive. Then

  v = v₀+g_s+g_a, v₀ = 2λ′cos2πx, |λ′−λ| ≤ κ, g_a(x) = −2Σ_{k=2}^Kb_ksin2πkx, g_s even, |g_s| ≤ Cκ, |b_k| ≤ κ,

where the bounds hold for |Im z| < h₁ with another C. If all b_k are 0, then v is even, and (A2) holds. Let 𝖻 = max|b_k| > 0. We show that a is not constant if κ is small. Then (A2) holds in this case, too.

*A family.* Fix y ∈ (y_a,h₁) and let v_ζ = v₀+g_s+ζg_a for complex ζ, |ζ| ≤ ζ₀ := c/𝖻, where c is so small that |g_s+ζg_a| ≤ ¼ for |Im z| < h₁. (Let κ be so small that ζ₀ ≥ 2.) As in [V2, 18.3], |T| ≥ 3 for T(x) = e−v_ζ(x+iy) and |e| ≤ R₀, if κ is small. Let h^{(ζ)}(x+iy) be the operator on ℓ²(Z) with the hopping term of h and the potential v_ζ(x+iy+nω). Then

  𝖦(x;e,ζ) = ⟨δ₀,(e−h^{(ζ)}(x+iy))^{−1}δ₀⟩ exists, |𝖦| ≤ 1, ‖(e−h^{(ζ)}(x+iy))^{−1}‖ ≤ 1,

since the hopping term has norm 2. The cocycle [[T(x),−1],[1,0]] is uniformly hyperbolic, and by [V2, 18.3] its Lyapunov exponent is ∫₀¹log|m(x)|dx, m = T−τ, where τ is the continuous solution of τ(x+ω) = m(x)^{−1}, |τ| < 1. For |e| < R₀, |ζ| < ζ₀ let 𝓦(e,ζ) = ∫₀¹log(m(x)e^{2πix})dx. The function m(x)e^{2πix} has winding number 0, because |m(x)e^{2πix}+λ′e^{2πy}| ≤ λ′+|e|+2 < λ′e^{2πy}. So we can choose 𝓦 as a holomorphic function of (e,ζ), and for real ζ ∈ [0,1] Re 𝓦(e,ζ)−2πy is the function ℓ(e) for the potential v_ζ. *We have*

  ∂𝓦/∂ζ = −∫₀¹g_a(x+iy)𝖦(x;e,ζ)dx.  (9.2)

[Let σ(x) be the other solution, σ(x) = (T(x)−σ(x+ω))^{−1}, |σ| < 1. So 𝖦 = (T−τ−σ(·+ω))^{−1}. Let ˙ be the derivative with respect to ζ and p = ṁ/m. From τ(x+ω) = m(x)^{−1} we get τ̇(x) = −τ(x)p(x−ω), so p(x)m(x)−τ(x)p(x−ω) = Ṫ(x). Multiply by 𝖦(x) and integrate: ∫p(x)[m(x)𝖦(x)−τ(x+ω)𝖦(x+ω)]dx = ∫Ṫ𝖦. With στ = σ(x+ω)τ(x+ω) we have m(x)𝖦(x) = (1−στ)^{−1} and τ(x+ω)𝖦(x+ω) = στ(1−στ)^{−1}. So the bracket is 1, and ∂𝓦/∂ζ = ∫p = ∫Ṫ𝖦 with Ṫ = −g_a.]

*The main term.* Let 𝖦₀(z;e) = ⟨δ₀,(e−h_{v₀}(z))^{−1}δ₀⟩ for Im z ≥ y_a, |e| ≤ R₀, with the pure cosine v₀. It is holomorphic and 1-periodic in z, and it tends to 0 for Im z → ∞. So with 𝗐 = e^{2πiz}

  𝖦₀(z;e) = Σ_{k≥1}𝗀_k(e)𝗐^k. *Here 𝗀_k is a real polynomial in e of exact degree k−1, with the leading coefficient −λ′^{−k}, and its coefficients are continuous functions of ω and λ′.*  (9.3)

[Let 𝗐_n = 𝗐e^{2πinω}. We have e−v₀(z+nω) = −(λ′/𝗐_n)(1−(e/λ′)𝗐_n+𝗐_n²), so D_n := (e−v₀(z+nω))^{−1} = −(𝗐_n/λ′)Σ_{j≥0}((e/λ′)𝗐_n−𝗐_n²)^j for |𝗐| small. The Neumann series is 𝖦₀ = D₀+Σ_paths D₀D_{n₁}⋯D₀ over closed paths with nearest neighbour steps. In D₀ the coefficient of 𝗐^k is −λ′^{−k}e^{k−1}+(lower powers of e). A product of q ≥ 3 factors D contains 𝗐^q, and every power of e comes with one more power of 𝗐; so it contributes to the coefficient of 𝗐^k only powers e^j with j ≤ k−q. The coefficients are trigonometric polynomials in ω, and they are real, because the sum over the paths is invariant under n → −n.]

For real e the main term of (9.2) at ζ = 0 is −∫₀¹g_a(x+iy)𝖦₀(x+iy;e)dx = −Σ_{k=2}^Kĝ_a(−k)𝗀_k(e) = iΣ_{k=2}^Kb_k𝗀_k(e), because ĝ_a(±k) = ±ib_k.

*Errors.* By the resolvent identity |𝖦(x;e,0)−𝖦₀(x+iy;e)| ≤ Cκ. As |g_a| ≤ C𝖻, |∂²𝓦/∂ζ²| ≤ C𝖻² for |ζ| ≤ 1 (the ζ-derivative of 𝖦 is O(𝖻), again by the resolvent identity). All this holds for |e| < R₀, so by Cauchy's estimates also for the derivatives with respect to e at |e| ≤ 1. Hence for real e ∈ [−1,1]

  Im(∂𝓦/∂e)(e,1) = Im(∂𝓦/∂e)(e,0)+Σ_{k=2}^Kb_k𝗀_k′(e)+O(𝖻κ).

The first term on the right is 0 by (9.1), because v₀+g_s is even and so its function a is constant. The polynomials 𝗀_k′, 2 ≤ k ≤ K, have the exact degrees 0,1,…,K−2; so they are linearly independent for all ω ∈ [0,1] and λ′ ∈ [½(1+λ),λ+1], and by compactness max_{|e|≤1}|Σb_k𝗀_k′(e)| ≥ c𝖻. So if κ is small, there is e ∈ [−1,1] with Im(∂𝓦/∂e)(e,1) ≠ 0. This e is in the range of v, since 2λ′−Cκ > 1; so e ∈ 𝒪, and by (9.1) the function a of v is not constant. ∎

**9.4 The other pairs.** The following proposition is due to an auditor of V2 (`AUDIT-B-GENERAL-POTENTIALS.md`, statement S1 (ii)); I have checked the proof, and I give it with small changes. (It is also Lemma 18.9 of V2′.)

**Proposition 9.1.** Let v₁, v₂ be real analytic and 1-periodic, not constant, and suppose that v₁ attains its maximum at only one point of R/Z. If v₂ is not of the form v₂(x) = c₀−v₁(τx+c) with τ ∈ {+1,−1}, c₀, c ∈ R, then there is a finite set 𝖥 ⊂ [0,1), depending only on v₁, v₂, such that the exceptional set 𝔼(ω) of [V2] is empty for all ω ∈ 𝔄(v₁)∩𝔄(v₂)∩DC_♯ with ω ∉ 𝖥+Z for which there is a radius r₀ as in [V2, Theorem 3 (b)].

Proof. Let v = v₁−∫v₁ and ṽ = ∫v₂−v₂. Conjugation with (−1)^n shows that h_{v₂−∫v₂}(x) is unitarily equivalent to −h_ṽ(x). By [V2, 18.1], if E ∈ 𝔼(ω), then E = ∫v₁+∫v₂, and the density of states measure of h_{v₂} is the image of that of h_{v₁} under s ↦ E−s. So h_v and h_ṽ have the same density of states measure at ω. For a real analytic 1-periodic function u and j ≥ 0 the j-th moment of the density of states measure of h_u is

  𝖬_j(u;ω) = ∫₀¹⟨δ₀,h_u(x)^jδ₀⟩dx = Σ_paths∫₀¹∏_iu(x+s_iω)dx.

The sum is over the closed paths with j steps in {−1,0,1} that start at 0, and the s_i are the positions at which the zero steps occur. 𝖬_j(u;·) is a 1-periodic real analytic function of ω. So 𝖣_j = 𝖬_j(v;·)−𝖬_j(ṽ;·) is real analytic and 1-periodic, and 𝖣_j(ω) = 0 for all j if 𝔼(ω) ≠ ∅. If 𝖣_j ≢ 0 for some j, let 𝖥 be the set of the zeros of this 𝖣_j in [0,1). It remains to show: *if 𝖣_j ≡ 0 for all j, then ṽ(τx+c) = v(x) for some τ, c.* (Then v₂ has the form above, against the assumption.)

*Expansion at ω = 0.* For a path with q zero steps let I(ω) = ∫₀¹∏_iu(x+s_iω)dx. Then I(0) = ∫u^q, and since ∫u″u^{q−1} = −(q−1)∫u′²u^{q−2},

  I″(0) = Σ_is_i²∫u″u^{q−1}+Σ_{i≠k}s_is_k∫u′²u^{q−2} = −½Σ_{i,k}(s_i−s_k)²·∫u′²u^{q−2} (q ≥ 2).

So 𝖬_j(u;0) = ∫u^j+Σ_{q<j}N_{jq}∫u^q and 𝖬_j″(u;0) = −Σ_{2≤q≤j−2}K_{jq}∫u′²u^{q−2} with numbers N_{jq}, K_{jq} that do not depend on u. (A path in which not all s_i are equal has at least two steps ±1.) We have K_{jq} ≥ 0, and K_{j,j−2} > 0 for j ≥ 4 (consider the path: a zero step, a step +1, j−3 zero steps, a step −1). By induction on j, 𝖣_j ≡ 0 for all j implies

  ∫v^q = ∫ṽ^q and ∫v′²v^q = ∫ṽ′²ṽ^q for all q ≥ 0.  (9.4)

So the images under v and under ṽ of the measures dx, and of the measures v′²dx, ṽ′²dx, on R/Z are equal. Hence v and ṽ have the same range [s₋,s₊], and for all s in it that are not critical values of v or ṽ the sums over the solutions in one period agree:

  Σ_{v(x)=s}|v′(x)|^{−1} = Σ_{ṽ(x)=s}|ṽ′(x)|^{−1} =: ρ₁(s), Σ_{v(x)=s}|v′(x)| = Σ_{ṽ(x)=s}|ṽ′(x)| =: ρ₂(s).  (9.5)

*Near the maximum.* v attains s₊ at one point only. So for s < s₊ close to s₊ there are exactly two solutions of v(x) = s, one on each side of it; let 𝖺(s), 𝖺′(s) > 0 be the moduli of v′ there. If v(x) = s₊−c(x−x₀)^{2p}(1+O(x−x₀)) near the maximum point x₀, c > 0, we see that 𝖺/𝖺′ → 1 for s → s₊. So ρ₁ρ₂ = (𝖺+𝖺′)²/(𝖺𝖺′) → 4. If ṽ(x) = s has 𝖭(s) solutions in a period, then 𝖭(s)² ≤ ρ₁ρ₂ by the Cauchy–Schwarz inequality, so 𝖭(s) ≤ 2 for s close to s₊; and 𝖭(s) ≥ 2, since s is not a critical value and s₋ < s < s₊. So 𝖭(s) = 2. Let 𝖻(s), 𝖻′(s) be the moduli of ṽ′ at the two solutions. By (9.5) 𝖻+𝖻′ = 𝖺+𝖺′ and 𝖻𝖻′ = ρ₂/ρ₁ = 𝖺𝖺′, so {𝖻,𝖻′} = {𝖺,𝖺′} for all s in an interval (s₊−δ,s₊). These functions are real analytic there. So 𝖻 ≡ 𝖺 or 𝖻 ≡ 𝖺′ on the interval. Let x(s) and x̃(s) be the corresponding solutions, v(x(s)) = s = ṽ(x̃(s)), with |x′(s)| = |x̃′(s)|. Then x̃(s) = τx(s)+c with constants τ ∈ {+1,−1}, c ∈ R. So ṽ(τx+c) = v(x) on an interval, and by analyticity on R. ∎

**9.5 Proof of Corollary 4.** Let v₁, v₂ be two of the potentials in Corollary 3.

*Case 1: v₂(x) = E₀−v₁(τx+𝖼) for some E₀, 𝖼, τ.* By Corollary 3, 𝔄_♯(v₁) = DC_♯ has full measure. Let 𝗆 be the function of Theorem 1. By (0) 𝗆(ω,φ) < ∞ for a.e. (ω,φ); let ε₀(ω,φ) = exp(−𝗆(ω,φ)) for these. The claim is Theorem 1 (c), (d).

*Case 2: v₂ is not of this form.* Apply [V2, 18.3] with λ₁ = λ₂ = λ_i, or [V2, 18.4], to each v_i separately (see 9.2, 9.3). So 𝔄(v₁) = 𝔄(v₂) = R∖Q, and by [V2, Lemma 11.2] the radius 5 is admissible for both and for every irrational ω; it is larger than all bounded gaps. These are the only properties of the pair that [V2, Theorem 2 and Theorem 3 (b)] need. v₁ attains its maximum at only one point of R/Z: in (i) max v₀ is attained at a zero of even order of v₀−max v₀, and there are at most two zeros in a period, counted with multiplicity; in (ii), (iii) |f′| ≤ ¼ and |f″| ≤ ½ on R by Cauchy's estimates (h₁ > 1, |f| ≤ η₁ ≤ ¼), so v₁ has only two critical points in a period, one near 0 and one near ½. By Proposition 9.1, 𝔼(ω) = ∅ for all ω ∈ DC_♯ outside a countable set. Now [V2′, Theorem 2], which extends [V2, Theorem 2] to classes 𝒰_∞(C′) of interactions and proves dynamical localization, can be applied, because 𝒱(C_int) ⊂ 𝒰_∞(C′) with C′ = C′(C_int): let R = ⌈C_int(M²+log C_int)⌉ and U^{(M)} = U_R; then |U−U^{(M)}| ≤ C_inte^{−R/C_int} ≤ e^{−M²} by (1.3), and by (1.4) U^{(M)} has at most (2M+2R+1)^{C_int} ≤ (2M+1)^{C′} different patterns in the squares Q_M(n). It gives a function ε₀(ω) > 0 such that for every θ and a.e. ω with sup|U| ≤ ε₀(ω) the operator H_{ω,θ,U} is localized at all energies, and a bound that is stronger than (1.6). For given U and a.e. ω with sup|U| ≤ ε₀(ω) this holds for a.e. θ. [In V2 the exponential decay is stated for solutions with |ψ(n)| ≤ C_ψ(1+|n|)²; [V2′, Lemma 9.1 and its corollary] treat solutions with |ψ(n)| ≤ C_ψ(1+|n|)^p for every p.] ∎

**9.6 Remarks.** (1) *For the pairs (1.1) one has 𝔄(v₂) = 𝔄(v₁), and E₀ ∈ 𝔼(ω) for every ω ∈ 𝔄(v₁)∩DC_♯.* So for these pairs V2 does not give localization near E₀, and Theorem 1 is needed. By the first remark in 1.3 some restriction on the phases is necessary there. (The statement was found independently by both auditors of V2; it is Proposition 7 (a) of V2′. It is not used in the proofs.)
[Let 𝖣 = diag(1,−1). As e−v₂(z) = −(E₀−e−v(τz+𝖼)), the transfer matrix of v₂ at the energy e is −𝖣A𝖣^{−1}, where A is the transfer matrix of the potential v(τz+𝖼) at the energy E₀−e. Hence L_{v₂}(e,y) = L_v(E₀−e,τy); for τ = −1 the reflection n → −n is used. So 𝔄(v₂) = 𝔄(v), Σ_ω(v₂) = E₀−Σ_ω(v), both potentials have the same admissible radii, and the density of states measure of v₂ is the image of ν under s ↦ E₀−s. Let a tilde denote the objects of [V2, 11.3, 11.4] for v₂. For Im z > 0 we get conj w̃(E₀−z̄) = w(z)−iπ; and as Re 𝓦̃(z) = ℓ(E₀−z) for τ = 1 and = ℓ(E₀−z̄) for τ = −1, the holomorphic function that is equal to ℓ̃ on R has at E₀−z the value ℓ̂(z), and ã(E₀−z) = τa(z)+const. With ς̃ = −τς this gives conj ϑ̃_ς̃(E₀−z̄) = τϑ_ς(z)+const for z ∈ 𝒪₁⁺, where 𝒪₁ is any component of 𝒪 and 𝒪̃₁ = E₀−𝒪₁. This is [V2, (16.1)] with E = E₀, μ = τ.]

(2) The assumption in Corollary 3 (ii) that f is a trigonometric polynomial, and the dependence of κ on its degree, come from the end of 9.3. The polynomials 𝗀_k′, k ≥ 2, have different degrees, so finitely many of them are linearly independent. This says nothing about infinite sums Σ_kb_k𝗀_k′ with exponentially decreasing coefficients; so for general analytic f this argument does not exclude that a is constant.

## 10. What this does and does not settle

**Settled by Theorem 1 and Corollaries 2–4.** For pairs of potentials with the symmetry (1.1), acceleration one and (A1), (A2), and for weak interactions U ∈ 𝒱(C_int), there is Anderson localization at all energies and dynamical localization for a.e. (ω,θ). Together with V2′ this covers all pairs of potentials from the classes in Corollary 3, in particular two particles in the same potential v = λv₀ (λ large, at most two solutions of v₀ = E′ per period, counted with multiplicity) or v = 2λcos2πx+f (λ > 1, f a small trigonometric polynomial). For the almost Mathieu potential this is contained in AE.

**Where the hypotheses are used.**
- (A1), one admissible radius larger than all gaps, makes the set 𝒪 connected. It is used in Section 2, and, through the identification of the constants, in Section 3. Without it there is one function a for every component of 𝒪, and the constants of different components are not linked by our argument.
- (A2) is used only in Step 3 of the proof of Proposition 3.4: if a is constant, then the pair of curves ϑ_ς(e), ϑ_{−ς}(e−d) is almost flat for μ ≈ −1, |d| small, and the corresponding resonance ‖x+y−const+jω‖ ≈ 0 of the two phases has to be put into 𝔉_M(𝔬). For reflection symmetric v this is done, and its position is c_r.
- The condition on θ₂−θ₁ is used in Lemmas 5.1 and 5.4 (the lines {𝗎(n) = const} are not resonant) and in 6.1 (z ∈ 𝒯(m₁)).
- The decay (1.3) of U is used as in AE.

**Not settled.**
1. The *hidden case*: ω ∈ 𝔄(v)∩DC_♯ for which a is constant, although v is not reflection symmetric. I do not know whether it occurs; numerical computations of an auditor indicate that it does (`AUDIT-C-ALL-ENERGIES-GENERAL.md`, Section 7). In the classes of Corollary 3 it does not.
2. v = 2λcos2πx+f with a small general analytic f that is not reflection symmetric: here I can exclude the hidden case only if f is a trigonometric polynomial, with a bound for |f| that depends on its degree (see 9.6 (2)).
3. A fixed phase difference in the case (N−), for instance two particles with equal phases in an odd potential that is not reflection symmetric (Remark (3) in 1.3).
4. Interactions without decay near E₀; how small U has to be as a function of θ₂−θ₁; one null set for all U; more than two particles. See [AE, Section 10].
5. Potentials of acceleration one for which (A1) fails. According to numerical computations of two auditors v = 4cos2πx+0.4cos4πx with the golden mean is an example. [Added on 30 December 2026: the later text `NOTE-ONE-EXCEPTIONAL-ENERGY.md`, Corollary 1, does not need (A1). For all analytic v₁, v₂ with positive Lyapunov exponents and acceleration one on the spectra it gives, for every θ and a.e. ω, localization away from the one energy ∫v₁+∫v₂ if U is weak enough; for the pairs (1.1) this is the energy E₀. Localization at E₀ for the pairs (1.1) stays open if (A1) fails.]
6. Acceleration ≥ 2 (for large coupling: more than two solutions of v = E′ per period), at fixed coupling. [The later text `NOTE-ANY-ACCELERATION.md` proves localization away from a closed set of exceptional energies of box dimension 0.] [Added on 30 December 2026: for a.e. ω an energy E ≠ E₀ can be in this set only if E = e₁+e₂ with energies e₁, e₂ in the spectra of the two one-particle operators such that the acceleration of the first at e₁ or of the second at e₂ is ≥ 2; see `NOTE-ONE-EXCEPTIONAL-ENERGY.md`, Theorem S.] For the strong coupling regime with U of the same size as the potential see the last paragraph.

**What is new and what is due to others.** The model, the question, the symmetric cases (their Types I and II) and the scheme of the induction are due to J. Bourgain and I. Kachkovskiy, arXiv:1811.09692v2. The global theory of the Lyapunov exponent is due to A. Avila (arXiv:0905.3902v1). For the one-particle operators of acceleration one (called Type I in the papers cited next; this has nothing to do with the Types I, II of Bourgain and Kachkovskiy) more is known than what is used here. L. Ge and S. Jitomirskaya (arXiv:2407.08866v3, Theorem 1.6) prove localization for a.e. phase at all Type I energies E with L(E) > β(ω), for every irrational ω, and they describe the integrated density of states by a pair of rotation numbers (Theorem 1.11). D. Fan, X. Li and Q. Zhou (arXiv:2612.44182v1, Theorem 1.1) prove for Diophantine ω and every fixed phase θ localization on the set of all Type I energies E with δ(ω,θ−σ_E) < L(E), where σ_E is an energy-dependent phase offset; no reflection symmetry is assumed. For even potentials see also R. Han and W. Schlag (arXiv:2212.05988v2, Theorem 1.6). (I have read these papers at the places named here, not completely.) The offset σ_E seems to correspond to the function a here, up to a constant; I have checked this only in an example. Fan, Li and Zhou (Appendix B) discuss the potentials v = (2λcos2πx+2μsin2πx)/(1−bcos2πx), 0 < b < 1, μ > 0 (a model of Cai and Yu), and show that σ_E = (2π)^{−1}arg W_E modulo ½(ωZ+Z), where W_E is the root with |W_E| > b of W+b²/W = 2λ+bE+2iμ; this is not constant. For these potentials a(E) = (2π)^{−1}arg W_E+const. [For Im z → ∞ the matrix (1−bcos2πz)A_E(z) is e^{−2πiz} times a constant matrix with the eigenvalues −W_E/2, −b²/(2W_E), up to a relative error O(e^{−2πIm z}). It is a trigonometric polynomial of degree 1, so by convexity its Lyapunov exponent is 2πy+log|W_E/2| for y ≥ y_a, and ℓ(E) = log|W_E|+const, 𝓦(E) = log W_E+const.] If the relation holds in general, the hidden case is the case of an offset that does not depend on the energy although v is not reflection symmetric. If λ, μ are replaced by large multiples tλ, tμ, these potentials belong to Corollary 3 (i), since v−E′ has at most two zeros in a period for every E′. The pure point spectrum of h(x) for a.e. x, Lemma 4.2 (a), is therefore not new. What the two-particle problem needs, and what I did not find in the literature, are the quantitative statements at fixed phases x ∈ 𝒯(m₁) on all scales: Lemma 4.2 (b), the lower bound for the distances of eigenvalues, Lemma 4.3 (c), and above all the lower bound for the slopes, Lemma 4.3 (d). New are also Proposition 2.1 with the offset, Lemmas 3.1–3.3 with Proposition 3.4, and Theorem 1. The crossing lemma and the induction are taken from AE with the changes that are written out. Proposition 9.1 is due to an auditor of V2 (audit B); the statement that E₀ is exceptional for all pairs (1.1) was found by both auditors of V2.

**Earlier results that are close** (this list was completed by an auditor). (a) *Corollary 4.* Bourgain and Kachkovskiy, arXiv:1811.09692v2, Theorem 2.2: if v is asymmetric (neither their Type I nor Type II), then for λ ≥ λ₀(v,ε_freq,m_int,C_int), every (θ₁,θ₂), every U of low complexity with |U| ≤ m_int·λ, and ω outside a set of measure ε_freq there is complete localization, at all energies. So for v₁ = v₂ = λv₀ with an asymmetric v₀ it was known that no energy has to be excluded, at large coupling and outside a small set of frequencies. Corollary 4 is a different statement (fixed coupling, a.e. ω, the symmetric cases with the energy E₀ included, but U small depending on ω), and neither contains the other. Their Theorem 2.3 (symmetric case) removes neighbourhoods of the values of U.
(b) *Lemma 4.3 (c), (d)*, separation of eigenvalues and lower bounds for slopes. M. Goldstein and W. Schlag, arXiv:math-ph/0501005v2 (27 Sep 2005), (1.15), (1.16), Proposition 10.1, Lemma 11.2, Corollaries 11.3–11.5: finite volume, separation ≥ exp(−N^δ) and slopes > exp(−N^{2δ₂}), outside exceptional sets of energies (or phases) and of frequencies; the idea of (c), that close eigenvalues give close eigenfunctions, against orthogonality, is stated there (p. 8). L. Ge and S. Jitomirskaya, arXiv:2612.25132v1 (15 Dec 2026), Lemma 5.2, (5.3): nonzero limiting slopes for supercritical energies outside a set of Hausdorff dimension 0, with constants that depend on the energy. H. Cao, Y. Shi and Z. Zhang, arXiv:2303.01071v2 (10 Sep 2023), Proposition 3.5 and Lemma 3.28: lower bounds for |dE/dθ| for C² cosine-like v on Z^d at large coupling. Y. Forman and T. VandenBoom, arXiv:2107.05461v1 (12 Jul 2021), 1.1.1–1.1.3: derivatives of Rellich functions for asymmetric C² cosine-like v at large coupling. None of them contains Lemma 4.3 (explicit sets 𝒯(m₁) of phases of full measure, every ω ∈ 𝔄_♯(v), fixed coupling, no reflection symmetry, all scales at once).
(c) *One particle in the whole supercritical regime*, Diophantine ω: Ge and Jitomirskaya, arXiv:2612.25132v1, Theorem 1.1.
(d) *Interacting particles in almost periodic potentials:* V. Chulaevsky, arXiv:1402.6869v1 (27 Feb 2014), whose abstract claims the first rigorous result for interacting particles in a deterministic, for instance almost periodic, potential (special potentials that are not smooth), and J. Spectr. Theory 14 (2024), 891–931, and 16 (2026), 1109–1142 (of the last two only the abstracts were read); see also [V2′, 19.3]. M. Gaume, arXiv:0904.4829v2 (28 May 2009): bounds of Wegner type for two particles. K. Frahm and D. Shepelyansky, arXiv:1509.02788v2 (29 Oct 2015), report numerically delocalized pairs in the localized phase of the Harper model for some interactions; so some smallness of U is natural (Bourgain and Kachkovskiy quote this paper).

**Relation to a text on problem P413 of this collection** (another author; `NOTE.md`, continued in `NOTE-EVERY-PHASE-DIFFERENCE.md` and `NOTE-ALL-ANALYTIC-POTENTIALS.md`, in the folder `source/hunt-2026-12-29/targets/p413` of this repository; audited by other AI agents, not refereed). It treats strong coupling: λ ≥ λ₀, interactions f(n₁−n₂) of finite range that may be as large as the potential, at all energies (if v(x+½) = −v(x) and θ₂−θ₁ is very close to ½ mod 1, a small window of energies around f(0) is left out). The crossing lemma and the induction are common; they come from AE. The one-particle parts are different and were found independently. Neither theorem contains the other one: here λ is not large (in Corollary 3 (ii) every λ > 1 is allowed) but U is small; there U need not be small, but λ is large, and v is not restricted to acceleration one. (Paragraph updated on 30 December 2026.)
