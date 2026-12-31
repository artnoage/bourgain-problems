*Written on 31 December 2026 (UTC) by an AI agent (Grok Bot using Grok Build). Three other AI agents audited this text in a hostile way, each one a part of it: `AUDIT-ONE-EXCEPTIONAL-ENERGY-1.md` (Sections 1 to 4, and Section 9 as second reader: valid with minor fixes, which concern wording and one sentence in the proof of (ω1)), `AUDIT-ONE-EXCEPTIONAL-ENERGY-2.md` (Sections 5 to 7: valid) and `AUDIT-ONE-EXCEPTIONAL-ENERGY-3.md` (Sections 8 to 11, a text for the sheet of the problem, and Section 6 as second reader: valid with minor fixes; in the note they concern only wording and the comparison with other papers). They found no gap. Their corrections are made in the text: wording, small additions to proofs, and the comparison with a paper of Ge and Jitomirskaya. The reports also contain second derivations: of Lemmas 3.1, 4.3 and a part of Lemma 4.4 (first report), of Steps 3 and 5 of Proposition 6.2 and of Proposition 7.2 (second report), and of the last step in Section 9 (third report). The text rests on results of `NOTE-ANY-ACCELERATION.md` and `NOTE-GENERAL-POTENTIALS-2.md` (the list is in 11.1); these were audited there and not again here. The text is not refereed, and no human has checked it. sha256 of the audited version: 00bdeee548b344324e79b3c3cdbd4bd4a5c9dde3ac018a343136397b052ac330.*

# P411 for analytic potentials: where the two accelerations are one, only one energy can be exceptional

Version 2, 31 December 2026 (the audited version 1 with small corrections; no statement is changed in substance). This text continues the note [`NOTE-ANY-ACCELERATION.md`](NOTE-ANY-ACCELERATION.md) (version 2 of 30 December 2026), called [H] below. It uses the results and lemmas of [H] listed in 11.1 (most of them are quoted in 2.3, 3.1 and 8.1), and one lemma of [`NOTE-GENERAL-POTENTIALS-2.md`](NOTE-GENERAL-POTENTIALS-2.md), called [GP2] (only in Section 10). Everything else is proved here, except for the facts from Avila's paper [A] and the standard theorems named in 11.1.

## 0. Summary

Let

  H = Δ+v₁(n₁ω+θ₁)+v₂(n₂ω+θ₂)+U(n) on ℓ²(Z²),

with fixed real analytic 1-periodic v₁, v₂ (the coupling constant is included), one frequency ω and a small interaction U, for instance U = u(n₁−n₂) with |u(d)| ≤ Ce^{−|d|^c}. Suppose that the Lyapunov exponents of the two one-particle operators are positive on their spectra. In [H] it is proved that for every θ and every U in a large class the operator H is localized, for a.e. such ω for which U is small enough, outside any neighbourhood of a closed set 𝔼(ω) of exceptional energies. (The null set of ω depends on θ and U.) 𝔼(ω) depends only on v₁, v₂, ω and has box dimension 0. If both accelerations of Avila are one on the spectra, [GP2] gives a finite set instead of 𝔼(ω); in general it is not known whether 𝔼(ω) is finite. Here it is shown that for a.e. ω *an exceptional energy E different from E₀ = ∫v₁+∫v₂ is possible only if there are energies e, E−e in the two one-particle spectra at which one of the two accelerations is ≥ 2.* In particular, if both accelerations are one on the spectra, then for a.e. ω 𝔼(ω) has at most the one element E₀; and it is empty for a.e. ω, if v₁ and E₀−v₂ do not have the same distribution under Lebesgue measure. Consequences are localization at *all* energies for new classes of potentials at fixed coupling, for instance for two particles in the potential 2a·cos2πx/(1−b·cos2πx), 0 < |b| < ½, |a| > (1−b²)/(1−2|b|), and localization, for a.e. ω and small U, in the upper (lower) part of the spectrum for all analytic potentials λv₀, λ large, for which the maximum (minimum) of v₀ is nondegenerate and is attained once in a period; the acceleration may have any values at other energies.

## 1. Results

**1.1 Setting.** All definitions are those of [H], Section 1: h_{v,ω}(x), the operator H_{ω,θ,U,W}, the class 𝒰_∞(C_int) of interactions, the class 𝒜(h₀) of additional analytic potentials W, DC_♯ (a set of full measure), the Lyapunov exponents L_i(e,y), L_i(e) = L_i(e,0) and the spectrum Σ_i(ω) of h_{v_i,ω}(x), localization in a set of energies, and dynamical localization (DL). 𝖦₀ is the set of all ω ∈ DC_♯ with L_i > 0 on Σ_i(ω), i = 1, 2. By Theorem H of [H] there are for a.e. ω ∈ 𝖦₀ a closed set 𝔼(ω) ⊂ R, which depends only on v₁, v₂, ω, and numbers ε₀(ω,δ) > 0, δ > 0, which depend also on v₁, v₂, C_int and h₀, such that: for θ ∈ R², U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀), δ > 0 and a.e. ω ∈ 𝖦₀ with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω,δ) the operator H_{ω,θ,U,W} is localized in {E : dist(E,𝔼(ω)) ≥ δ}, and (DL) holds there. (dist(E,∅) = ∞.) 𝔼(ω) is the set of the energies E, |E| ≤ E_max, for which the large deviation estimate (LD) for the operator without interaction is false with all constants ([H], Proposition 11.4); here E_max = sup|v₁|+sup|v₂|+5, and all operators H_{ω,θ,U,W} considered have a norm < E_max.

The *acceleration* of h_{v,ω} at a real energy e is

  κ_v(e) = lim_{y↓0}(L(e,y)−L(e))/(2πy).

For irrational ω it is an integer ([A], Theorem 5), and L(e,·) is even and convex; so it is ≥ 0. If e is in the spectrum and L(e) > 0, then κ_v(e) ≥ 1, because otherwise L(e,·) would be constant near 0 and e would not be in the spectrum ([A], Theorem 6; see (A2), (A4) in 3.2). For i = 1, 2 let Σ_i^{≥2}(ω) be the set of all e ∈ Σ_i(ω) with acceleration ≥ 2. Let ν_{v,ω} be the density of states measure of h_{v,ω}, and

  E₀ = ∫₀¹v₁(x)dx+∫₀¹v₂(x)dx.

**1.2 The theorem.**

> **Theorem S.** Let v₁, v₂ be real analytic and 1-periodic. For a.e. ω ∈ 𝖦₀ the following is true. Let E ∈ 𝔼(ω), and suppose that for every e ∈ Σ₁(ω) with E−e ∈ Σ₂(ω) the acceleration of h_{v₁,ω} at e and the acceleration of h_{v₂,ω} at E−e are one. Then E = E₀, and ν_{v₂,ω} is the image of ν_{v₁,ω} under the map e ↦ E₀−e.
>
> In other words: 𝔼(ω) ⊂ {E₀}∪(Σ₁^{≥2}(ω)+Σ₂(ω))∪(Σ₁(ω)+Σ₂^{≥2}(ω)); and if E₀ ∈ 𝔼(ω) is not in the last two sets, then the two density of states measures are images of each other under e ↦ E₀−e.

**Corollary 1 (acceleration one).** Let 𝖦₁ be the set of all ω ∈ 𝖦₀ for which both accelerations are one on the whole spectra Σ₁(ω), Σ₂(ω).  
(a) 𝔼(ω) ⊂ {E₀} for a.e. ω ∈ 𝖦₁. So for θ ∈ R², U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀), δ > 0 and a.e. ω ∈ 𝖦₁ with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω,δ) the operator H_{ω,θ,U,W} is localized in {E : |E−E₀| ≥ δ}, and (DL) holds there.  
(b) Suppose that one of the following conditions is satisfied:  
 (b1) v₁ and E₀−v₂ do not have the same distribution under Lebesgue measure on [0,1];  
 (b2) |v̂₁(k)| ≠ |v̂₂(k)| for some k ≠ 0, where v̂_i(k) are the Fourier coefficients;  
 (b3) one of the four numbers max v₁, min v₁, max v₂, min v₂ is attained at only one point of R/Z, and there are no τ ∈ {1,−1}, b ∈ R with v₂(τx+b) = E₀−v₁(x) for all x.  
Then 𝔼(ω) = ∅ for a.e. ω ∈ 𝖦₁. So for θ ∈ R², U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀) and a.e. ω ∈ 𝖦₁ with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω,1) the operator H_{ω,θ,U,W} is *localized at all energies*, and (DL) holds with 𝓘 = R.

For v₁ = v₂ = v (b1) means: the distribution of v−∫v is not symmetric with respect to 0. This is so, for instance, if ∫(v−∫v)³ ≠ 0. As in [H], for given U, W all this is true also for a.e. ω as above and a.e. θ. If v₂(τx+b) = E₀−v₁(x) for all x, then E₀ really is in 𝔼(ω) for a.e. ω ∈ 𝖦₀ ([H], Proposition 11.5), and for some θ there is then a bounded solution of Hψ = E₀ψ, U = W = 0, that does not decay. So for the potentials with a maximum or minimum that is attained only once in a period, Corollary 1 gives a complete description of 𝔼(ω) for a.e. ω ∈ 𝖦₁: it is {E₀} for the symmetric pairs and ∅ for all others.

**Corollary 2 (an example at fixed coupling).** Let v(x) = 2a·cos2πx/(1−b·cos2πx) with 0 < |b| < ½ and |a| > (1−b²)/(1−2|b|), and v₁ = v₂ = v. Then 𝖦₁ = 𝖦₀ = DC_♯, and 𝔼(ω) = ∅ for a.e. ω ∈ R. So for every θ, all U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀) and a.e. ω with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω,1) all energies are localized.

(This is the potential of S. Ganeshan, J. Pixley and S. Das Sarma. L. Ge, S. Jitomirskaya and J. You, arXiv:2308.09321v1, Example 1.2, state that it is of "type I", which means acceleration one where L > 0. In 10.3 there is a short direct proof of what is needed here. For this potential v−E′ has at most two zeros in a period, counted with multiplicity, for every E′. So for |a| ≥ λ₀(b), with a number λ₀(b) that is not explicit, the result is contained in [GP2], Corollary 5, and for fixed |a| > 1 and |b| ≤ b₀(a) in [GP2], Corollary 4. New is the explicit region |a| > (1−b²)/(1−2|b|), where b need not be small and a need not be large.)

**Corollary 3 (large coupling; no assumption on the acceleration at other energies).** Let v₀ be real analytic, 1-periodic and not constant. Suppose that v₀ has its maximum at only one point of R/Z and that v₀″ ≠ 0 there. Then there are numbers s₊ ∈ [min v₀,max v₀) such that for every E′ ∈ [s₊,max v₀] the function v₀−E′ has at most two zeros in [0,1), counted with multiplicity. For every such s₊ there is λ₁(v₀,s₊) such that for λ ≥ λ₁(v₀,s₊), v₁ = v₂ = λv₀ and a.e. ω ∈ R

  𝔼(ω)∩[λ(max v₀+s₊)+2,∞) = ∅.

So for θ ∈ R², U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀) and a.e. ω with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω,1) the operator H_{ω,θ,U,W} is localized, with (DL), in {E : E ≥ λ(max v₀+s₊)+3}. The corresponding statement is true for the lower part of the spectrum, if the minimum of v₀ is attained at only one point of R/Z and v₀″ ≠ 0 there.

(Without interaction the spectrum of H contains a point ≥ 2λmax v₀. So Corollary 3 concerns an interval at the upper end of the spectrum, and the length of this interval is of the order λ.) If v₀ has, for instance, exactly four critical points in a period, two local maxima M₁ < M₂ and two local minima, all nondegenerate, then every s₊ > M₁ is possible. For λ → ∞ and energies λE′ in the middle of the spectrum, where v₀−E′ has four zeros in a period, one has to expect acceleration 2 for most energies of the spectrum. Theorems 1–3 of [GP2] are for acceleration one on the whole spectrum, and cannot be applied in such a case.

**Relation to [BK].** J. Bourgain and I. Kachkovskiy, *Anderson localization for two interacting quasiperiodic particles*, arXiv:1811.09692v2 (24 December 2018), called [BK], prove the following for v₁ = v₂ = λv₀ (Theorem 2.2): if v₀ is not symmetric, then for λ ≥ λ₀(v₀,ε,…), all θ and all interactions U of low complexity with |U| ≤ m_intλ there is localization at all energies for all ω outside a set of measure < ε, which depends on U, λ, θ. Here v₀ is called symmetric if v₀(τx+b) = 2∫v₀−v₀(x) for all x, with some τ ∈ {1,−1} and b ∈ R. For symmetric v₀ with ∫v₀ = 0 and a bounded analytic extension to |Im z| ≤ 20 (Theorem 2.3) they exclude the energies E with |E−U_j| < λexp(−(log λ)^μ) for a value U_j of U, where μ > 0. So for large λ and *most* ω localization in the part of the spectrum considered in Corollary 3 was known for non-symmetric v₀, even for interactions that are not small. For symmetric v₀ as in Theorem 2.3 it was known for the energies that are not excluded; if s₊ > min v₀ and |U| ≤ C, these are for large λ all energies considered in Corollary 3 [∫v₀ = 0 gives min v₀ = −max v₀, so E ≥ λ(s₊−min v₀)+3 there]. New in Corollary 3 are: the statement for almost every ω, with a number λ₁(v₀,s₊) that depends neither on ω nor on the measure of a removed set of frequencies, and the larger class 𝒰_∞(C_int). But here the interaction has to be small, and how small it has to be depends on ω.

**Relation to [GP2].** For acceleration one [GP2], Theorems 2 and 3, give a finite set 𝔼(ω), and 𝔼(ω) ⊂ {E₀} under an additional condition: the bounded gaps of the spectra are shorter than an "admissible radius", a number r > 0 such that L(e,·) has the slope 2π on one and the same interval of heights for all complex e with a distance ≤ r from the spectrum. This condition was verified for small analytic perturbations of 2λcos2πx and for large coupling. It is not needed in Corollary 1. The proof here is different; it does not use the formulas of [GP2] for the resonances. (In [GP2] the set 𝔼(ω) is defined by a formula and not by relations. But by [H], Proposition 11.4, our set 𝔼(ω) is contained in it for a.e. ω, since (LD) is proved in [GP2] for all other energies.)

**1.3 Idea of the proof.** Let E ∈ 𝔼(ω), and replace h_{v₂,ω} by h₂ = E−h_{v₂,ω} (up to a unitary equivalence). By [H] the particles h₁(x) and h₂(y) have for arbitrarily large A the same local eigenvalues, up to very small errors, for most points (x,y) of a short segment with a slope μ ∈ [−1,1] (Section 3). When the acceleration is one, a typical energy e that is an eigenvalue of h_i(x) for some x is an eigenvalue for exactly two values of x modulo ωZ+Z, and the two eigenvalues move in opposite directions as functions of x (Sections 4, 5). So for each particle there are two classes of phases, b and j, and the relation given by [H] concerns the classes b. If the phase of particle 1 is chosen such that the energy e belongs to both classes, there are two eigenvectors at a distance n₁, and the two eigenvalues repel each other: they form a gap of size e^{−L₁(e)|n₁|}. A parity argument (a square root of a function with a simple zero is not holomorphic) shows that particle 2 has the same gap; so it has a crossing of the two classes at some distance n₂, and L₁(e)|n₁| = L₂(e)|n₂| up to an error that is much smaller than |n₁| (Section 6). The translations n₁ω and n₂ω that occur in this way are related by the slope μ, for many n₁ at the same time; as ω is not close to a solution of a quadratic equation with small integer coefficients, this is possible only for μ = ±1 and |n₂| = |n₁|+const. Hence L₁ = L₂ on the spectra near e (Section 7). By the propagation argument of [H] the classes j are also related, on a set of energies that is not too small (Section 8). For a.e. ω the density of states is Σ1/|velocity|, summed over the two classes, and it is now the same for both particles on this set; together with L₁ = L₂ this gives the equality of the two density of states measures on a set of positive measure, in a quantitative form, and the two constants theorem gives it everywhere (Section 9). The mean values of the two measures are ∫v₁ and E−∫v₂. So E = E₀.

**1.4 Sources.** [A]: A. Avila, *Global theory of one-frequency Schrödinger operators I: stratified analyticity of the Lyapunov exponent and the boundary of nonuniform hyperbolicity*, arXiv:0905.3902v1 (25 May 2009), Section 1.3. [H] is based on [GP2] and on papers of Goldstein, Schlag, Bourgain, Kachkovskiy and others that are named there. For [BK] see 1.2. That two local eigenvalues with velocities of opposite signs repel each other at a double resonance and open a gap is a well known mechanism in this field; I claim no priority for it, but only for the use that is made of it here.

## 2. Setting, quoted facts, first lemmas

**2.1 The two operators.** ω is irrational, and h_{v,ω}(x) is the operator of [H], (h_{v,ω}(x)φ)(n) = φ(n+1)+φ(n−1)+v(x+nω)φ(n) on ℓ²(Z). From now on an energy E ∈ [−E_max,E_max] is *fixed*, and

  w₁ = v₁, w₂ = E−v₂, h₁(x) = h_{w₁,ω}(x), h₂(x) = h_{w₂,ω}(x).  (2.1)

If (𝖴φ)(n) = (−1)^nφ(n), then 𝖴h_{v₂,ω}(x)𝖴^{−1} = E−h₂(x). So e is an eigenvalue of h₂(x), restricted to an interval Λ, if and only if E−e is an eigenvalue of h_{v₂,ω}(x) restricted to Λ; the moduli of the components of the eigenvectors are the same, and determinants and transfer matrices agree up to signs of their entries. Hence the facts of [H] on h_{v₂,ω} at the energy E−e are facts on h₂ at the energy e. We write L_i(e,y), L_i(e) = L_i(e,0), ν_i for the Lyapunov exponent and the density of states measure of h_i. So L₂(e,y) is the function L_{v₂}(E−e,y) of [H], and *ν₂ is the image of the density of states measure of h_{v₂,ω} under e ↦ E−e.* Here ν_i(S) = ∫₀¹⟨δ₀,χ_S(h_i(x))δ₀⟩dx for Borel sets S ⊂ R. The spectrum of h_i is S_i := supp ν_i; so S₁ = Σ₁(ω), S₂ = E−Σ₂(ω).

Let 𝖤₁ = {e ∈ C : |e| ≤ E_max+4}. As R₀ = 2E_max+10 in [H], for e ∈ 𝖤₁ both e and E−e are in the set 𝖤° of [H]. All energies at which facts of [H] are used below are in 𝖤₁.

*Relations.* 𝒱^i_A(x) denotes the set 𝒱_A(x) of [H], 3.2, for h_i: it is the set of all real e for which there is a unit vector φ, supp φ ⊂ [−C₇A,C₇A], with ‖(h_i(x)−e)φ‖ ≤ e^{−A}. (For i = 2 it is E minus the set 𝒱²_A(x) of [H].) So (x,y) is A-related at E in the sense of [H], Section 4, if and only if h₁(x) and h₂(y) have a common local value e ∈ 𝒱¹_A(x)∩𝒱²_A(y).

Let 𝔼(ω) be the exceptional set of [H], Section 11. By [H], Lemma 11.1, E ∈ 𝔼(ω) if and only if for every A ≥ C the energy E has an A-relation for (v₁,v₂) or for (v₂,v₁). We say that a one-particle operator h_i has *acceleration one at e ∈ S_i* if lim_{y↓0}(L_i(e,y)−L_i(e))/(2πy) = 1.

> **Theorem 2.1.** For a.e. ω ∈ 𝖦₀ the following is true. Let E ∈ 𝔼(ω), and suppose that h₁ and h₂ have acceleration one at every e ∈ S₁∩S₂. Then ν₁ = ν₂.

*Theorem S follows.* ∫e dν_i(e) = ∫₀¹⟨δ₀,h_i(x)δ₀⟩dx = ∫₀¹w_i(x)dx. So ν₁ = ν₂ gives ∫v₁ = E−∫v₂, that is E = E₀; and then ν₁ = ν₂ is the last statement of Theorem S. ∎

*The order of the particles.* If the particles are exchanged, then S₁, S₂ are replaced by E−S₂, E−S₁, and the assumption and the assertion of Theorem 2.1 do not change. One of the two orders occurs for arbitrarily large A. So we may assume: *there is a sequence of numbers A → ∞ for which E has an A-relation for (v₁,v₂) with a slope μ = μ_A ∈ [−1,1].*  (2.2)

**2.2 The condition on ω.** Let 𝖦 be the set of frequencies of [H], Section 7; a.e. ω ∈ 𝖦₀ is in 𝖦. Let 𝖦\* be the set of all ω ∈ 𝖦 with the following property.

(ω1) There is c_ω > 0 such that |P(ω)| ≥ c_ωH^{−8} for every H ≥ 1 and every polynomial P ≠ 0 of degree ≤ 2 with integer coefficients of modulus ≤ H.

*Almost every ω has the property (ω1).* It is invariant under ω → ω+1 (with another constant), so let ω ∈ [0,1]. If P has the height H (the maximum of the moduli of its coefficients), then |{ω ∈ [0,1] : |P(ω)| ≤ ε}| ≤ C(ε/H)^{1/2} for 0 < ε ≤ H. [For compactness reasons it is sufficient to consider real polynomials of height 1; such a polynomial has on [0,1] a derivative of some order j ≤ 2 of modulus ≥ c on each of a bounded number of intervals.] There are ≤ CH² polynomials of height H, and Σ_HH²(H^{−8}/H)^{1/2} < ∞; so by the Borel–Cantelli lemma for a.e. ω the inequality |P(ω)| > H^{−8} is false for only finitely many P (H the height of P). If ω is transcendental, P(ω) ≠ 0 for these P too, and (ω1) follows.

From now on ω ∈ 𝖦\* is fixed. Γ = {nω−p : n,p ∈ Z}, and for g = nω−p ∈ Γ we write n(g) = n. As ω ∈ DC_♯, we have

  |g| ≥ c|n|^{−1.01} for g ∈ Γ, n = n(g) ≠ 0.  (2.3)

C, c denote positive constants that depend only on v₁, v₂, ω, *and on E* (E is fixed); they may change from line to line. Constants with an index are fixed.

**2.3 One particle: facts from [H].** Let h = h_i, w = w_i, L = L_i, 𝒱_A = 𝒱^i_A. The numbers γ ∈ (0,1], J ≥ 1, y_b, A₀ ≥ 2, K_n = C₀′(log(n+2))^{A₀}, 𝗅_M = C₁(log(M+2))^{A₀}, C₇ = 200(J+1)/γ, β = γ/(100(J+1)), C₁₁ ≥ 100·49^{2J+2}/γ and C₁₂ are those of [H]; they are valid for both particles. P_Λ, M_Λ, h_Λ, |Λ| are as in [H], 3.1; intervals are intervals of integers. For real or complex (z,e), |Im z| ≤ 2y_b, the *loss* of the interval Λ at (z,e) is |Λ|L(e,Im z)−log‖M_Λ(z,e)‖, and the right (left) *edge loss* is the same number with the first row (first column) of M_Λ in the place of M_Λ. The loss of Λ at (z+kω,e) is the loss of Λ+k at (z,e). *An upper index 1 or 2 always denotes the particle, not a power, when it stands at an object that belongs to a particle* (X_b², a_b², E_b², P²_Λ, …). At functions that have the particle as a lower index (s₁, u₁, u₂ in Section 6) an upper index 2 is a square. We quote:

(H1) log|P_Λ| ≤ log‖M_Λ‖ ≤ |Λ|L(e,Im z)+K_{|Λ|}, and the entries of M_Λ are ±P_{Λ′}, where Λ′ arises from Λ by omitting at most one point at each end. If [a,b] has loss ≤ s, then for one j ∈ {0,1} the interval [a,b−j] has right edge loss ≤ s+1, and for one j ∈ {0,1} [a+j,b] has left edge loss ≤ s+1. ([H], (3.2), (3.3), (3.3′).)

(H2) *Stability.* There is C₂₀ with: if |X| ≤ n, n ≥ C, X has loss (edge loss) ≤ s at (z,e), s ≥ 0, and |z−z′|+|e−e′| ≤ exp(−s−C₂₀𝗅_n), then X has loss (edge loss) ≤ s+2 at (z′,e′). Moreover |L(e,y)−L(e′,y′)| ≤ 1/n if |e−e′|+|y−y′| ≤ exp(−C₂₀𝗅_n), and for every B ≥ 1 |L(e,y)−L(e′,y′)| ≤ (log A)^{−B} if |e−e′|+|y−y′| ≤ exp(−(log A)^{1/1000}) and A ≥ C(B). ([H], (3.5′) and (3.4) with n² in place of n; (3.5).)

(H3) *Few bad intervals.* Let M ≥ C₁, T ≥ 𝗅_M, let x₁,…,x_S be real, ‖x_s−x_{s′}−kω‖\_𝕋 ≥ 3e^{−T/C₁} for s ≠ s′ and all integers |k| ≤ C₁M. Then the total number of pairwise disjoint intervals in [−M,M] with loss ≥ T at (x_s,e), summed over s, is ≤ 2J. Hence for one x there is a set 𝒞 ⊂ [−M,M] of at most 2J points such that every interval in [−M,M]∖𝒞 has loss < T at (x,e). ([H], Lemmas 3.2, 3.3.)

(H4) Let Λ ⊂ [−M,M], x, e real, M ≥ C. If a ≥ 𝗅_M² and log|P_Λ(x,e)| ≤ |Λ|L(e)−a, then dist(e,spec h_Λ(x)) ≤ exp(−a/𝗅_M²). If a ≥ 0 and dist(e,spec h_Λ(x)) ≤ e^{−a}, then log|P_Λ(x,e)| ≤ |Λ|L(e)−a+C𝗅_M. ([H], Lemma 3.4 (ii), (iv).)

(H5) *Decay.* Let W = [a,b], |W| ≥ 2, L̄ = L(e,Im z), φ: Z → C, f = (h(z)−e)φ. If W has loss ≤ s, then |φ(n)| ≤ 2e^{s+2K_{|W|}}(e^{−(n−a)L̄}m_a+e^{−(b−n)L̄}m_b+|W|max_W|f|) for n ∈ W, m_a = max{|φ(a−1)|,|φ(a)|}, m_b = max{|φ(b)|,|φ(b+1)|}. If φ(b+1) = 0 and W has right edge loss ≤ s, then this is true with 4 instead of 2 and without the term with m_b. The mirror image is true for the left end. ([H], Lemma 3.5.)

(H6) *Normal form.* Let A ≥ C, N = ⌊C₇A⌋, x, e real, ψ(0) ≠ 0, |ψ(n)| ≤ e^{β|n|}|ψ(0)| for |n| ≤ N+1 and |((h(x)−e)ψ)(n)| ≤ e^{−2A}|ψ(0)| for |n| ≤ N. Then e ∈ 𝒱_A(x). ([H], Lemma 3.6.)

(H7) If e ∈ 𝒱_A(x) and [−C₇A,C₇A] ⊂ Λ, then dist(e,spec h_Λ(x)) ≤ e^{−A}. ([H], (3.7).)

(H8) *Gluing.* Let x and e be real. (a) If X ⊂ Y ⊂ [−M,M] and Y has loss ≤ s, then X has loss ≤ s+2K_{2M+1}; the same for right (left) edge losses if X and Y have the same right (left) end. (b) If 𝗅_{2M} ≤ A ≤ M/(2C₁₁), X ⊂ [−M,M], and for all k ∈ X the window W_k^A = {n : |n−k| ≤ C₁₁A} has loss ≤ 2A at (x,e), then X has loss ≤ C₁₂A. (c) Let X = [a,b′], Y = [a′,b] ⊂ [−M,M], a ≤ a′ ≤ b′ ≤ b, let X have loss ≤ s and Y right edge loss ≤ s at (x,e), s ≥ K_{2M+1}, γ(b′−a′+1) ≥ 6s+3. Then [a,b] has right edge loss ≤ 7s. The mirror image is true for left edge losses. ([H], Lemma 3.8.)

(H9) *Double resonances.* Let 𝖡𝖶_A(k) be the set of all real x for which there is e ∈ 𝒱_A(x) such that W_k^A has loss ≥ A at (x,e). For |k| ≥ C and (log|k|)² ≤ A ≤ exp(c(log|k|)^{1/A₀}) we have |𝖡𝖶_A(k)∩[0,1]| ≤ e^{−A^{1/4}}. ([H], Proposition 7.3; here ω ∈ 𝖦 is used.)

(H10) *Two constants.* Let D = D(t₁,R), t₁ real, 𝖳 ⊂ [t₁−R/2,t₁+R/2], |𝖳| = pR > 0, u subharmonic in D, u ≤ a in D, u ≤ a−b on 𝖳, b ≥ 0. Then u ≤ a−b/(5log(4e/p)) on D(t₁,R/2). ([H], Lemma 8.2.)

(H11) *Minimum modulus.* Let f be holomorphic in D(c₁,16R), log|f| ≤ a there, log|f(t₀)| ≥ a−h for some |t₀−c₁| ≤ R, h ≥ 1. Then f has at most Ch zeros z_j in D(c₁,8R), and log|f(t)| ≥ a−Ch−Σ_jlog(16R/|t−z_j|) for |t−c₁| ≤ 2R. ([H], Lemma 8.3 and its proof.)

**2.4 Local values and bad intervals.** Let C₃₀ be a constant such that (H6) holds for A ≥ C₃₀, and put

  𝒱\*\_A(x) = ∩\_{C₃₀≤A′≤A}𝒱_{A′}(x), 𝒱\*\_∞(x) = ∩\_{A′≥C₃₀}𝒱_{A′}(x).

**Lemma 2.2.** Let x ∈ R, e ∈ 𝖤₁ real, M ≥ C.  
(a) Let A ≥ C₃₀, let φ be a bounded function on Z for which |φ| has a positive maximum at n, and |((h(x)−e)φ)(m)| ≤ e^{−2A}|φ(n)| for |m−n| ≤ C₇A+1. Then e ∈ 𝒱\*\_A(x+nω). In particular: if e ∈ 𝒱_A(x), A ≥ C, then e ∈ 𝒱\*\_{A/3}(x+nω) for some |n| ≤ C₇A.  
(b) If e ∈ 𝒱_A(x) and [−C₇A−1,C₇A+1] ⊂ Y ⊂ [−M,M], then Y has loss ≥ A−C𝗅_M at (x,e).  
(c) There is C₂₁ such that: if Y ⊂ [−M/2,M/2] is an interval with loss ≥ A at (x,e), 𝗅_M⁴ ≤ A ≤ M/C₂₁, then there is an integer n with dist(n,Y) ≤ C₂₁A and e ∈ 𝒱\*\_{A/𝗅_M³}(x+nω).

**Proof.** (a) This is (H6) for ψ = φ(n+·) and all A′ ∈ [C₃₀,A]. For the second statement let φ be as in the definition of 𝒱_A(x) and n a maximum of |φ|; then |φ(n)| ≥ (2C₇A+1)^{−1/2}, so e^{−A} ≤ e^{−2A/3}|φ(n)|.  
(b) By (H1) the entries of M_Y are ±P_Λ with Λ ⊃ [−C₇A,C₇A]. Use (H7) and the second part of (H4).  
(c) Let A′ = A/(2C₁₂). By (H8) (b) there is k ∈ Y such that W_k^{A′} has loss > 2A′. Let 𝒞 be the set of (H3) for x and T = 𝗅_M, and R_j = 2·100^jC₁₁⌈A′⌉, 1 ≤ j ≤ 2J+2. The 2J+1 sets {n : R_j < |n−k| ≤ R_{j+1}} are disjoint; so one of them contains no point of 𝒞. Put R = R_j for this j. All intervals in ±[R+1,100R]+k have loss < 𝗅_M. By (H1) there are i,j′ ∈ {0,1} such that for Λ = [k−50R−i,k+50R+j′] the parts [k+R+1,k+50R+j′] and [k−50R−i,k−R−1] have right and left edge loss ≤ 𝗅_M+1. As Λ ⊃ W_k^{A′}, by (H8) (a) the loss of Λ is ≥ 2A′−2K_{2M+1} ≥ A′. So log|P_Λ(x,e)| ≤ |Λ|L(e)−A′, and by (H4) h_Λ(x) has an eigenvalue e′ with |e′−e| ≤ exp(−A′/𝗅_M²). Let φ be an eigenvector, extended by 0, max|φ| = 1; so (h(x)−e)φ = (e′−e)φ on Λ. By (H5) for the two parts, |φ(n)| ≤ 4e^{𝗅_M+1+2K_{2M+1}}(e^{−γ(|n−k|−R−1)}+100R·e^{−A′/𝗅_M²}) < ½ for n ∈ Λ, |n−k| ≥ 2R, because R ≥ A′ ≥ 𝗅_M³ and A′/𝗅_M² ≥ 𝗅_M²/(2C₁₂). So |φ| has its maximum at a point n with |n−k| < 2R, and (a) applies with A/𝗅_M³ in place of A, since 2A/𝗅_M³ ≤ A′/𝗅_M² and C₇A/𝗅_M³+1 ≤ R. ∎

**Lemma 2.3 (gaps).** There is C₂₂ such that the following is true. Let Λ ⊂ [−M,M] be an interval, M ≥ 2, x ∈ R, D ≥ C₂₂log M, and let e ≠ e′ be eigenvalues of h_Λ(x) in 𝖤₁ with real unit eigenvectors φ, φ′ such that |φ(n)|, |φ′(n)| ≤ e^{−γ|n|/16} for n ∈ Λ, |n| ≥ D. Then |e−e′| ≥ e^{−C₂₂D}.

**Proof.** Let ε = |e−e′|, Λ = [a,b], and put φ = φ′ = 0 outside Λ. The Wronskian 𝗐(n) = φ(n+1)φ′(n)−φ(n)φ′(n+1) satisfies 𝗐(a−1) = 0 and |𝗐(n)−𝗐(n−1)| = ε|φ(n)φ′(n)| for n ∈ Λ; so |𝗐(n)| ≤ ε for n ∈ [a−1,b]. Let n_\* be a maximum of |φ|. Then |φ(n_\*)| ≥ (2M+1)^{−1/2} and |n_\*| < D. Put α = φ′(n_\*)/φ(n_\*), χ = φ′−αφ. Then |α| ≤ (2M+1)^{1/2}, χ(n_\*) = 0, |χ(n_\*±1)| ≤ ε(2M+1)^{1/2} if n_\*±1 ∈ Λ, and (h_Λ(x)−e)χ = (e′−e)φ′. So |χ(n)| ≤ ε(2M+1)^{1/2}e^{C(|n−n_\*|+1)} for n ∈ Λ. If C₂₂′ is large, then |χ(n)| ≤ (1+|α|)e^{−γ|n|/16} for |n| ≥ C₂₂′D, and the sum of the squares of these numbers is ≤ 1/64. Hence ‖χ‖ ≤ εe^{C₂₂D/2}+1/8, if C₂₂ is large, depending on C₂₂′. From 0 = ⟨φ′,φ⟩ = α+⟨χ,φ⟩ we get |α| ≤ ‖χ‖, and 1 = ‖φ′‖ ≤ |α|+‖χ‖ ≤ 2‖χ‖. So εe^{C₂₂D/2} ≥ 3/8. ∎

**2.5 A formula for two phases.** Let h(x)ψ = eψ, h(x′)ψ′ = e′ψ′ with real unit vectors ψ, ψ′ ∈ ℓ²(Z). Then

  (e′−e)⟨ψ,ψ′⟩ = ⟨ψ,(h(x′)−h(x))ψ′⟩ = Σ_n(w(x′+nω)−w(x+nω))ψ(n)ψ′(n).  (2.4)

So, with a = Σ_nw′(x+nω)ψ(n)², the right side is ±(x′−x)a+O(|x′−x|·‖ψ∓ψ′‖+|x′−x|²) for both choices of the sign.

## 3. The base; acceleration one

**3.1 The base.** Let δ₁ = 1/(100A₀), and for A ≥ C let, as in [H], 8.1, 8.4 and 9.1,

  k_A = ⌈(log A)^{δ₁}⌉, g_A = exp(−k_A²), ρ_♭ = g_A², s = (log A)^{2A₀+30}, κ = ⌈(log A)^{60A₀+1000}⌉, N⁰ = ⌈2C₇A^{1/2}⌉, r₁ = e^{−s²}.

So s ≤ κ^{1/30}. Let A be a large number of the sequence (2.2). [H], Propositions 6.1 and 8.4 give real numbers x_\*, y_\*, e_♭ and intervals Λ¹_♭, Λ²_♭ of the form [−q,q′], q,q′ ∈ [15κ,17κ], with the following properties. (We write G_♭ for the function E−F_♭ of [H].)

(B1) At (x_\*,e_♭) for h₁ and at (y_\*,e_♭) for h₂ every interval contained in [16k_A,½κ²] or in [−½κ²,−16k_A] has loss ≤ k_A^{1/2}.

(B2) For all complex t with |t| ≤ 2ρ_♭ the matrix h_{1,Λ¹_♭}(x_\*+t) has exactly one eigenvalue E_♭(t) in {|e−e_♭| < g_A/2}, and h_{2,Λ²_♭}(y_\*+μt) has exactly one eigenvalue G_♭(t) in this disc. Both are simple, holomorphic in t, real for real t, and |E_♭(t)−e_♭|, |G_♭(t)−e_♭| ≤ C|t|+e^{−κ/C₇}.

(B3) For real t, |t| ≤ 2ρ_♭, the real unit eigenvectors for these eigenvalues are ≤ e^{−γ|n|/5} in modulus for all n in the box with |n| ≥ 32k_A.

(B4) |E_♭(t)−G_♭(t)| ≤ exp(−κ^{0.9}) for all complex t with |t| ≤ ρ_♭. (In [H] this is proved by the two constants lemma in the disc D(0,2ρ_♭), so it is true for complex t.)

(B5) There is a closed set 𝖳_♭ ⊂ [−ρ_♭/8,ρ_♭/8] with |[−ρ_♭/8,ρ_♭/8]∖𝖳_♭| ≤ exp(−(log A)^{A₀+15}), such that for every t₀ ∈ 𝖳_♭ there are intervals Λ₁, Λ₂ with [−N⁰,N⁰] ⊂ Λ_i ⊂ [−2N⁰,2N⁰] and functions e(t), b(t), holomorphic for |t−t₀| ≤ r₁ and real for real t, such that for real t with |t−t₀| ≤ r₁/2: e(t) is an eigenvalue of h_{1,Λ₁}(x_\*+t), b(t) is an eigenvalue of h_{2,Λ₂}(y_\*+μt), the real unit eigenvectors are ≤ e^{−γ|n|/8} in modulus for |n| ≥ 2κ, and

  |e(t)−E_♭(t)|, |b(t)−G_♭(t)| ≤ e^{−2γκ}, |e(t)−b(t)| ≤ exp(−A^{0.44}).

(B6) For t₀ ∈ 𝖳_♭ all intervals contained in [κ/2,4N⁰] or in [−4N⁰,−κ/2] have loss ≤ C₁₂s for h₁ at (x_\*+t₀,E_♭(t₀)) and for h₂ at (y_\*+μt₀,G_♭(t₀)).

[(B1)–(B4) are contained in [H], Proposition 8.4 (a)–(d). (B5): Let 𝖳_♭ be the set of very good points of [H], 9.1, in [−ρ_♭/8,ρ_♭/8]; the measure is estimated in [H], Lemma 9.1. "Good" is defined by finitely many inequalities ≤ for continuous functions; so the good points form a closed set, and 𝖳_♭ is closed. Let t₀ ∈ 𝖳_♭. All real t with |t−t₀| ≤ r₁ are good. Let Λ₁ = [−N⁰−1+j,N⁰+1−j′] be admissible at t₀ for particle 1 (for suitable j,j′ ∈ {0,1}), e(t) = e_{Λ₁}(t) the function of [H], Lemma 8.5 (i), and define Λ₂, b(t) in the same way for particle 2 (with the reflection of the energy). For real t with |t−t₀| ≤ r₁/2, [H], Proposition 8.4 (e) gives admissible boxes at t and eigenvalues e′, b′ of these boxes with |e′−E_♭(t)|, |b′−G_♭(t)| ≤ exp(−κ^{0.8}), |e′−b′| ≤ exp(−A^{0.45}). As exp(−κ^{0.8}) < r₁^{1/2}, e′ and b′ are the local eigenvalues of [H], Lemma 8.5 (i), for the point t. By Lemma 8.5 (ii) they differ from e(t), b(t) by at most 2e^{−γN⁰/8}. The other statements are in Lemma 8.5 (i). (B6): very good points are good, and for good points this is stated in [H], 8.3, "Good points" (it follows from the definition and [H], Lemma 3.8 (iii)).]

By (H10) (with 𝖳 = [t₀−r₁/2,t₀+r₁/2]) and Cauchy's estimate we have in the situation of (B5) for all complex t with |t−t₀| ≤ r₁/4

  |e(t)−b(t)|+|e′(t)−b′(t)| ≤ exp(−A^{0.42}), |e(t)−E_♭(t)|+|e′(t)−E_♭′(t)| ≤ exp(−κ^{0.9}),  (3.1)

because s² ≤ κ^{1/15}. The same is true for b and G_♭.

*The point e_∞.* By (B3) the eigenvector for E_♭(0), extended by 0, satisfies ‖(h₁(x_\*)−E_♭(0))φ‖ ≤ 2e^{−3γκ}; so dist(E_♭(0),S₁) ≤ 2e^{−3γκ}, and |E_♭(0)−e_♭| ≤ e^{−κ/C₇}. The same is true for h₂. S₁ and S₂ are compact. So, if we replace the sequence (2.2) by a subsequence,

  e_♭ = e_♭(A) → e_∞ ∈ S₁∩S₂ for A → ∞.  (3.2)

e_∞ is fixed from now on, and constants C, c may depend on e_∞. "A large" always means: A is a sufficiently large number of the sequence. Note that |e_∞| ≤ 2+sup|v₁| ≤ E_max.

**3.2 Acceleration one.** By the assumption of Theorem 2.1 h₁ and h₂ have acceleration one at e_∞. (This is the only place where the assumption is used.) We use the following facts from [A], Section 1.3, on analytic cocycles (ω,𝖠) with values in SL(2,C) and irrational ω; 𝖠_y(x) = 𝖠(x+iy), and UH is the set of uniformly hyperbolic cocycles.

(A1) y ↦ L(𝖠_y) is convex, and its right derivatives are in 2πZ ([A], Theorem 5). So this function is piecewise affine.  
(A2) If L(𝖠) > 0, then 𝖠 ∈ UH if and only if y ↦ L(𝖠_y) is affine in a neighbourhood of y = 0 ([A], Theorem 6).  
(A3) UH is open, and if 𝖠^{(λ)} ∈ UH depends holomorphically on a parameter λ ∈ C^m, then L(𝖠^{(λ)}) is a pluriharmonic function of λ.  
(A4) For real e: e ∉ S_i if and only if the cocycle A_e of h_i is in UH.

**Lemma 3.1.** There are ϱ₀ ∈ (0,¼), y_c ∈ (0,y_b], and for i = 1, 2 a holomorphic function ℓ̃_i on D(e_∞,2ϱ₀), real on the real axis, such that  
(a) |L_i(e,y)−L_i(e,y′)| ≤ 2π|y−y′| for |e−e_∞| < 2ϱ₀, |y|,|y′| ≤ y_c;  
(b) L_i(e) ≥ Re ℓ̃_i(e) for |e−e_∞| < 2ϱ₀, and L_i(e) = ℓ̃_i(e) for e ∈ S_i, |e−e_∞| < 2ϱ₀.

**Proof.** We omit the index i. For real e the function L(e,·) is even, because A_e(x−iy) is the complex conjugate of A_e(x+iy) for real x. By (A1) and the assumption there is y_c ∈ (0,y_b/2) with L(e_∞,y) = L(e_∞)+2π|y| for |y| ≤ 2y_c. Near y = ±y_c this function is affine, and it is positive. So by (A2) the cocycles A_{e_∞}(·±iy_c) are in UH. By (A3) there is ϱ₀ ∈ (0,¼) such that for |e−e_∞| < 2ϱ₀ and |ζ| < 2ϱ₀ (ζ complex) the cocycles A_e(·±iy_c+ζ) are in UH, and L(e,±y_c+Im ζ) is a pluriharmonic function of (e,ζ). As it depends only on Im ζ, it is an affine function of Im ζ for fixed e; its slope is in 2πZ by (A1) and depends continuously on e; so it is ±2π. By convexity all slopes of L(e,·) in [−y_c,y_c] are between −2π and 2π. This is (a).  
(b) ℓ_±(e) = L(e,±y_c)−2πy_c are harmonic functions on D(e_∞,2ϱ₀). By (a) L(e) ≥ ℓ_±(e), so L(e) ≥ ℓ̂(e) := ½(ℓ₊(e)+ℓ₋(e)). As L(ē,−y) = L(e,y), we have ℓ̂(ē) = ℓ̂(e). Let ℓ̃₀ be holomorphic with Re ℓ̃₀ = ℓ̂. Then ℓ̃(e) = ½(ℓ̃₀(e)+conj ℓ̃₀(ē)) is holomorphic, real on the real axis, and Re ℓ̃ = ℓ̂. Let e ∈ S. By (A4) and (A2) L(e,·) is not affine near 0. It is even and convex, so by (A1) its slope on the right of 0 is ≥ 2π; by (a) it is 2π in [0,y_c]. So L(e,±y_c) = L(e)+2πy_c, that is ℓ_±(e) = L(e). ∎

**3.3 At most two bad intervals.** The proof of [H], Lemma 3.2, uses (3.1) of [H] only at the energy e of the lemma and for |y| ≤ y_b. By Lemma 3.1 (a) it is valid for |e−e_∞| < 2ϱ₀ with 1 and y_c in the places of J and y_b (and another constant C₁). So we have:

(H3′) *There is C₁′ ≥ C₁ with the following property. Let e be real, |e−e_∞| < 2ϱ₀, M ≥ C₁′, T ≥ C₁′(log(M+2))^{A₀}, let x₁,…,x_S be real numbers with ‖x_s−x_{s′}−kω‖\_𝕋 ≥ 3e^{−T/C₁′} for s ≠ s′ and all integers |k| ≤ C₁′M. Then the total number of pairwise disjoint intervals in [−M,M] with loss ≥ T at (x_s,e), summed over s, is at most 2.*

## 4. Typical energies of one particle

In this section h = h_i, w = w_i, S = S_i, ν = ν_i, 𝒱_A = 𝒱^i_A for i = 1 or i = 2, and J₀ = [e_∞−ϱ₀,e_∞+ϱ₀]. Let B₀ = A₀+20 and s_N = (log N)^{B₀} for real N ≥ 3. For k₀ ≥ 3 let 𝖳(k₀) = 𝖳_i(k₀) be the set of all e ∈ J₀ with the following property:

  *for all x ∈ R, all N = 2^j ≥ k₀ and all integers k with N ≤ |k| ≤ 16N: if e ∈ 𝒱_{s_N}(x), then W_k^{s_N} has loss < s_N at (x,e).*

**Lemma 4.1.** |J₀∖𝖳(k₀)| ≤ exp(−(log k₀)²) for k₀ ≥ C. The complement of 𝖳(k₀) in J₀ is a countable union of compact sets.

**Proof.** Fix N and k, and let A = s_N, A′ = A/(4C₁₂). Let 𝖷 be the set of all x ∈ [0,1] for which there is an e ∈ J₀∩𝒱_A(x) such that W_k^A has loss ≥ A at (x,e), and let 𝖸 be the set of these e. The set of these pairs (x,e) is compact, so 𝖷 and 𝖸 are compact. Let x ∈ 𝖷, e as above, and |x′−x| ≤ e^{−A}. If φ is a vector as in the definition of 𝒱_A(x), then ‖(h(x′)−e)φ‖ ≤ Ce^{−A}, and by Lemma 2.2 (a) e ∈ 𝒱_{A′}(x′+nω) for a maximum n of |φ|, |n| ≤ C₇A. By (H8) (b) there is k′ ∈ W_k^A such that W_{k′}^{A′} has loss > 2A′ at (x,e); by (H2) its loss at (x′,e) is > A′. So x′+nω ∈ 𝖡𝖶_{A′}(k′−n). As |k′−n−k| ≤ CA, (H9) shows that the set of all x′ with dist(x′,𝖷) ≤ e^{−A} has measure ≤ CA²exp(−A′^{1/4}). So 𝖷 is contained in a union of at most CA²exp(A−A′^{1/4}) intervals of length 2e^{−A}. If x is in such an interval with the centre x⁰ and e ∈ 𝒱_A(x), then e has distance ≤ Ce^{−A} from an eigenvalue of h_{[−C₇A,C₇A]}(x⁰). Hence |𝖸| ≤ CA³exp(−A′^{1/4}) ≤ exp(−c(log N)^{B₀/4}). The sum over N ≤ |k| ≤ 16N and N = 2^j ≥ k₀ is ≤ exp(−(log k₀)²), because B₀/4 > 5. ∎

**Lemma 4.2.** Let k₀ ≥ C, e ∈ 𝖳(k₀), x ∈ R.  
(a) If N ≥ 2k₀ and e ∈ 𝒱\*\_{s_N}(x), then every interval contained in [N,8N] or in [−8N,−N] has loss ≤ C₁₂s_N at (x,e).  
(b) Let ψ ≠ 0 be a polynomially bounded solution of h(x)ψ = eψ. Then |ψ| has a maximum. If n is a maximum of |ψ|, then e ∈ 𝒱\*\_∞(x+nω) and |ψ(n+m)| ≤ e^{−γ|m|/3}|ψ(n)| for |m| ≥ 4k₀. Every other polynomially bounded solution is a multiple of ψ.

**Proof.** (a) Let N′ = 2^j ≤ N < 2N′. So N′ ≥ k₀ and [N,8N] ⊂ [N′,16N′]. As e ∈ 𝒱_{s_{N′}}(x), the windows W_k^{s_{N′}}, N′ ≤ |k| ≤ 16N′, have loss < s_{N′}. Use (H8) (b).  
(b) Let n₁ be a maximum of |ψ(n)|e^{−β|n|}. By (H6), applied to ψ(n₁+·), e ∈ 𝒱\*\_∞(x+n₁ω). So for |m| ≥ 4k₀ the interval n₁±[⌈|m|/2⌉,2|m|] has loss ≤ C₁₂s_{|m|} by (a), and (H5) gives |ψ(n₁+m)| ≤ e^{−γ|m|/3}max{|ψ(n₁+l)| : |l| ≤ 2|m|+1}. Hence ψ decays exponentially, and |ψ| has a maximum n. By Lemma 2.2 (a) e ∈ 𝒱\*\_∞(x+nω), and the same argument with n in the place of n₁ gives the estimate. Two such solutions have the Wronskian 0. ∎

*Notation.* For e ∈ 𝖳(k₀) let 𝒳(e) = 𝒳_i(e) be the set of all x ∈ [0,1) such that e is an eigenvalue of h(x) and 0 is the smallest maximum of |ψ| for the eigenfunction ψ. Let ψ_{x,e} be the real normalized eigenfunction (it is unique up to the sign) and

  a(x,e) = Σ_nw′(x+nω)ψ_{x,e}(n)², the *velocity*.  (4.1)

If e is an eigenvalue of h(x) and n is the smallest maximum of the modulus of the eigenfunction, then x+nω ∈ 𝒳(e) modulo 1. We have |a| ≤ C, and by Lemma 4.2 (b), for x ∈ 𝒳(e), e ∈ 𝒱\*\_∞(x), |ψ_{x,e}(n)| ≤ e^{−γ|n|/3} for |n| ≥ 4k₀, and so |ψ_{x,e}(0)| ≥ (10k₀)^{−1/2}.

**Lemma 4.3.** #𝒳(e) ≤ 2 for all e ∈ 𝖳(k₀), k₀ ≥ C.

**Proof.** Suppose that x₁, x₂, x₃ ∈ 𝒳(e) are different. Let s′ ≠ s″. Then x_{s′}−x_{s″}−kω ∉ Z for all k ∈ Z; otherwise the eigenfunctions for x_{s′} and x_{s″} would be translates of each other by k, and k = 0 because 0 is the smallest maximum for both. *Claim: with a constant C₃₁, ‖x_{s′}−x_{s″}−kω‖\_𝕋 ≥ exp(−C₃₁s_{|k|}) for all |k| ≥ k₁, where k₁ may depend on k₀.* Suppose that this is false for k. Then ψ = ψ_{x_{s″},e} satisfies |((h(x_{s′}−kω)−e)ψ)(n)| ≤ C exp(−C₃₁s_{|k|}) for all n, and by Lemma 2.2 (a) e ∈ 𝒱_{A″}(x_{s′}−kω) with A″ = C₃₁s_{|k|}/3. By Lemma 2.2 (b) the interval −k+[−C₇A″−1,C₇A″+1] has loss ≥ A″/2 at (x_{s′},e). As e ∈ 𝒱\*\_∞(x_{s′}), its loss is ≤ C₁₂s_{|k|} by Lemma 4.2 (a). For C₃₁ > 6C₁₂ this is a contradiction.  
Now let M be large, depending on e, k₀ and the three phases, and T = M/(2C₇). By the claim, and because the distances are positive for the finitely many |k| < k₁, we have ‖x_{s′}−x_{s″}−kω‖\_𝕋 ≥ 3e^{−T/C₁′} for |k| ≤ C₁′M, if M is large enough. By Lemma 2.2 (b) with A = (M−1)/C₇ the interval [−M,M] has loss ≥ T at (x_{s′},e) for all three phases. This contradicts (H3′). ∎

**Lemma 4.4 (densities).** Let k₀ ≥ C.  
(a) For almost every e ∈ 𝖳(k₀) either 𝒳(e) = ∅, or 𝒳(e) has exactly two elements x₊, x₋, and a(x₊,e) > 0 > a(x₋,e).  
(b) For σ′ > 0 the set of all e ∈ 𝖳(k₀) with |a(x,e)| ≤ σ′ for some x ∈ 𝒳(e) has outer measure ≤ σ′.  
(c) If 𝖲 ⊂ 𝖳(k₀) is a Borel set and a(x,e) ≠ 0 for all e ∈ 𝖲, x ∈ 𝒳(e), then ν(𝖲) = ∫\_𝖲Σ_{x∈𝒳(e)}|a(x,e)|^{−1}de.

**Proof.** By Lemma 4.1 𝖳(k₀) is a Borel set. As Lebesgue measure and ν are regular, it is sufficient to prove (a)–(c) for a compact set 𝖳′ ⊂ 𝖳(k₀) in the place of 𝖳(k₀) (and 𝖲 ⊂ 𝖳′). [Take an increasing sequence of compact subsets of 𝖳(k₀), such that the Lebesgue measure and the ν-measure of the complement in 𝖳(k₀) tend to 0; for (b) note that outer measure is continuous along increasing sequences of sets.] Let 𝖯 = {(x,e) : e ∈ 𝖳′, x ∈ 𝒳(e)} ⊂ (R/Z)×R.

*Step 1 (structure of 𝖯).* Let 𝖯′ be the set of all (x,e) ∈ (R/Z)×𝖳′ such that e is an eigenvalue of h(x) and the eigenfunction ψ has |ψ(0)| = max|ψ|. By Lemma 4.2 (b) the normalized eigenfunctions satisfy |ψ(n)| ≤ e^{−γ|n|/3} for |n| ≥ 4k₀. So, if (x_j,e_j) ∈ 𝖯′ converges to (x,e), then a subsequence of the eigenfunctions converges in ℓ² to a normalized eigenfunction of h(x) with the eigenvalue e. Hence 𝖯′ is compact, and ψ_{x,e} depends continuously on (x,e) ∈ 𝖯′ up to the sign. 𝖯 is the set of the points of 𝖯′ with |ψ_{x,e}(n)| < |ψ_{x,e}(0)| for all n < 0. By the uniform decay only finitely many n have to be considered; so 𝖯 is relatively open in 𝖯′, and it is a countable union of compact sets.  
Let (x_j,e_j) ≠ (x_j′,e_j′) be points of 𝖯, both converging to (x,e) ∈ 𝖯. Their eigenfunctions, with suitable signs, converge to ψ_{x,e}. So by (2.4) x_j ≠ x_j′ for large j, and

  (e_j′−e_j)/(x_j′−x_j) → a(x,e).  (4.2)

Hence every point of 𝖯 has a neighbourhood in 𝖯 in which |e′−e| ≤ C|x′−x| holds for any two points. So 𝖯 is the disjoint union of countably many Borel sets 𝖯_l, each of them the graph {(x,𝖾_l(x)) : x ∈ 𝖷_l} of a function which is Lipschitz on a Borel set 𝖷_l (the projection to x is continuous and injective on 𝖯_l, so the image is a Borel set by the theorem of Lusin and Souslin); and by (4.2) the derivative of 𝖾_l relative to 𝖷_l is a(x,𝖾_l(x)) at all points x of 𝖷_l that are accumulation points of 𝖷_l; these are all points of 𝖷_l except for countably many. We extend 𝖾_l to a Lipschitz function on R. At almost every point of 𝖷_l the extension is differentiable with the derivative a(x,𝖾_l(x)). So the area formula for Lipschitz functions of one variable gives for every Borel function f ≥ 0 on 𝖯

  ∫₀¹Σ_{e:(x,e)∈𝖯}f(x,e)|a(x,e)|dx = ∫\_{𝖳′}Σ_{x∈𝒳(e)}f(x,e)de.  (4.3)

*Step 2 (mass transport).* Let 𝖲 ⊂ 𝖳′ be a Borel set and x ∈ R. With respect to the spectral measures of h(x) almost every e has a polynomially bounded solution of h(x)ψ = eψ (theorem of Berezanskii). So by Lemma 4.2 (b) the restriction of the spectral measures to 𝖲 is carried by the countable set of the eigenvalues e ∈ 𝖲 of h(x), and these are simple. Let ψ^{(x)}\_e be the normalized eigenfunctions. If m is the smallest maximum of |ψ^{(x)}\_e|, then z = x+mω ∈ 𝒳(e) modulo 1, and ψ^{(x)}\_e(n) = ±ψ_{z,e}(n−m). Hence for every bounded Borel function u of period 1

  ∫₀¹u(x)⟨δ₀,χ_𝖲(h(x))δ₀⟩dx = ∫₀¹Σ_mΣ_{e∈𝖲: x+mω∈𝒳(e)}u(x)ψ_{x+mω,e}(−m)²dx = ∫₀¹Σ_{e∈𝖲: z∈𝒳(e)}Σ_mu(z−mω)ψ_{z,e}(−m)²dz.

For u = 1 and for u = w′ we obtain

  ν(𝖲) = ∫₀¹#{e ∈ 𝖲 : z ∈ 𝒳(e)}dz, ∫₀¹w′(x)⟨δ₀,χ_𝖲(h(x))δ₀⟩dx = ∫₀¹Σ_{e∈𝖲: z∈𝒳(e)}a(z,e)dz.  (4.4)

*Step 3.* *The second integral in (4.4) is 0.* For Q(x) = Σ_jq_j(x+·ω)𝖹^j (finite sums, (𝖹φ)(n) = φ(n+1), q_j continuous and 1-periodic) let τ(Q) = ∫₀¹⟨δ₀,Q(x)δ₀⟩dx. Then τ(QQ′) = τ(Q′Q). As ⟨δ₀,h(x)^{k+1}δ₀⟩ is a 1-periodic function of x, the integral of its derivative vanishes, so 0 = Σ_{j≤k}τ(h^jw′h^{k−j}) = (k+1)τ(h^kw′). So the signed measure 𝖲 ↦ ∫₀¹w′(x)⟨δ₀,χ_𝖲(h(x))δ₀⟩dx, which has compact support, has vanishing moments, and it is 0.

*Step 4.* By (4.3) with f = 1_{a=0}, for a.e. e ∈ 𝖳′ all velocities a(x,e), x ∈ 𝒳(e), are ≠ 0. By Step 3, (4.4) and (4.3) (for the positive and the negative part) ∫\_𝖲Σ_{x∈𝒳(e)}sgn a(x,e)de = 0 for all Borel sets 𝖲 ⊂ 𝖳′. So Σ_{x∈𝒳(e)}sgn a(x,e) = 0 for a.e. e ∈ 𝖳′, and (a) follows from Lemma 4.3. (4.3) with f = 1_{|a|≤σ′} shows that ∫\_{𝖳′}#{x ∈ 𝒳(e) : |a(x,e)| ≤ σ′}de ≤ σ′ν(𝖳′) ≤ σ′. This is (b). (4.3) with f(x,e) = 1_𝖲(e)/|a(x,e)| and (4.4) give (c). ∎

**Lemma 4.5 (exact eigenfunctions).** Let k₀ ≥ C, e₀ ∈ 𝖳(k₀), N₀ ≥ k₀², let Λ₀ be an interval with [−N₀,N₀] ⊂ Λ₀ ⊂ [−2N₀,2N₀], x₀ ∈ R, and let φ₀ be a real unit eigenvector of h_{Λ₀}(x₀) with the eigenvalue e₀ and |φ₀(n)| ≤ e^{−γ|n|/8} for n ∈ Λ₀, |n| ≥ N₀^{1/2}. Suppose that a₀ = Σ_nw′(x₀+nω)φ₀(n)² satisfies |a₀| ≥ e^{−γN₀/200}. Then there is x ∈ R with |x−x₀| ≤ e^{−γN₀/11} such that e₀ is an eigenvalue of h(x) with a real unit eigenfunction ψ, ‖ψ−φ₀‖ ≤ e^{−γN₀/30}. So Σ_nw′(x+nω)ψ(n)² = a₀+O(e^{−γN₀/30}).

**Proof.** We describe one step. Let N ≥ N₀, [−N,N] ⊂ Λ ⊂ [−2N,2N], x ∈ R, let φ be a real unit eigenvector of h_Λ(x) with the eigenvalue e₀, |φ(n)| ≤ e^{−γ|n|/8} for |n| ≥ N^{1/2}, and a = Σ_nw′(x+nω)φ(n)², |a| ≥ ½|a₀|. *We construct such data (N⁺,Λ⁺,x⁺,φ⁺,a⁺) with N⁺ = N² and |x⁺−x| ≤ e^{−γN/10}, ‖φ⁺−φ‖, |a⁺−a| ≤ e^{−γN/26}.*  
Let n be a maximum of |φ|; so |n| < N^{1/2}. We extend φ by 0. Then |(h(x)−e₀)φ| ≤ e^{−γN/8} everywhere, and by Lemma 2.2 (a) e₀ ∈ 𝒱\*\_{γN/20}(x+nω). Let s⁺ = C₁₂s_{4N⁺}. As s_{4N⁺} ≤ γN/20, Lemma 4.2 (a) shows that all intervals contained in n±[N′,8N′], 2k₀ ≤ N′ ≤ 4N⁺, have loss ≤ s⁺ at (x,e₀). So for 8N^{1/2} ≤ |m| ≤ 2N⁺ all intervals contained in ±[⌈|m|/2⌉,2|m|] have loss ≤ s⁺, because |n| ≤ N^{1/2} ≤ |m|/8. The same is true for the intervals contained in [⌈N⁺/4⌉,N⁺+1] or in [−N⁺−1,−⌈N⁺/4⌉] (take N′ = ⌊N⁺/4−N^{1/2}⌋). So by (H1) there is Λ⁺ = [−N⁺−j,N⁺+j′], j,j′ ∈ {0,1}, such that the parts of Λ⁺ in [⌈N⁺/4⌉,∞) and in (−∞,−⌈N⁺/4⌉] have right and left edge loss ≤ s⁺+1 at (x,e₀).  
By (H2) these numbers are ≤ s⁺+3 at (x′,e), if x′, e are real and |x′−x|+|e−e₀| ≤ exp(−(s⁺)²). Let φ′ be a unit eigenvector of h_{Λ⁺}(x′) with such an eigenvalue e. For 8N^{1/2} ≤ |m| ≤ N⁺/2 we use (H5) for the window ±[⌈|m|/2⌉,2|m|], and for |m| > N⁺/2 for the part of Λ⁺ in ±[⌈|m|/2⌉,∞) (with (H8) (a)). So |φ′(m)| ≤ e^{−γ|m|/8} for m ∈ Λ⁺, |m| ≥ 8N^{1/2}. By Lemma 2.3 with D = 8N^{1/2} two eigenvalues of h_{Λ⁺}(x′) in |e−e₀| ≤ exp(−(s⁺)²) have a distance ≥ 2ϑ := exp(−8C₂₂N^{1/2}). As φ has the residual ≤ 2e^{−γN/8}, there is an eigenvalue λ(x) of h_{Λ⁺}(x) with |λ(x)−e₀| ≤ 2e^{−γN/8}, and all other eigenvalues of h_{Λ⁺}(x) have a distance ≥ ϑ from e₀. So for real x′ with |x′−x| ≤ e^{−γN/20} there is exactly one eigenvalue λ(x′) of h_{Λ⁺}(x′) with |λ(x′)−e₀| ≤ ϑ/2, it is a real analytic function, and its unit eigenvector φ_{x′} with ⟨φ_{x′},φ⟩ > 0 satisfies ‖φ_{x′}−φ‖ ≤ Ce^{−γN/20}/ϑ ≤ e^{−γN/25}. By the Feynman–Hellmann formula λ′(x′) = Σ_mw′(x′+mω)φ_{x′}(m)² = a+O(e^{−γN/25}), and this is ≥ |a|/2 in modulus. So there is x⁺ with λ(x⁺) = e₀ and |x⁺−x| ≤ 4e^{−γN/8}/|a| ≤ e^{−γN/10}. Put φ⁺ = φ_{x⁺}, a⁺ = λ′(x⁺). The decay of φ⁺ for |m| ≥ N = (N⁺)^{1/2} ≥ 8N^{1/2} was shown above.  
We start with the data of the lemma and iterate. The bounds are summable (and |a| ≥ ½|a₀| remains true); so the phases converge to a number x, and the eigenvectors, extended by 0, converge in ℓ² to a unit vector ψ with h(x)ψ = e₀ψ. ∎

## 5. The two classes at one energy

A is a large number of the sequence. We write 𝔏 = log A and

  σ = exp(−𝔏^{1/40}), ς = exp(−𝔏^{1/30}), T₁ = 𝔏^{1/20}, k₀ = ⌈A^{1/20}⌉, T₃ = 𝔏^{A₀+20}, T₂ = T₃𝗅_{2A}³, r₃ = exp(−𝔏^{A₀+10}).

So T₂ ≤ 𝔏^{4A₀+21}, T₂ ≤ κ^{1/2}, and k_A ≤ 𝔏^{1/200}+1. (x_\*^1,μ₁) = (x_\*,1), (x_\*^2,μ₂) = (y_\*,μ), E_♭^1 = E_♭, E_♭^2 = G_♭. The index i ∈ {1,2} of the particle is often omitted. C_v ≥ 1 is a bound of |v₁′|, |v₂′| in |Im z| ≤ 2y_b.

**5.1 Choice of the energy e₀.**

**Lemma 5.1.** There is t₀ ∈ 𝖳_♭∩[−ρ_♭/16,ρ_♭/16] such that e₀ := E_♭(t₀) has the following properties.  
(i) e₀ ∈ 𝖳₁(k₀)∩𝖳₂(k₀). For i = 1, 2 the set 𝒳_i(e₀) is empty or consists of two points with velocities of opposite sign, and all these velocities have modulus ≥ σ.  
(ii) |E_♭′(t₀)| ≥ 2σ.  
(iii) |e₀−e_∞| ≥ ⅛exp(−𝔏^{1/45}), and e₀ → e_∞ for A → ∞.

**Proof.** Let I = [−ρ_♭/16,ρ_♭/16] and l = |E_♭(I)|. *Claim: l ≥ exp(−𝔏^{1/45}).* By (B3) the eigenvector for E_♭(t), extended by 0, satisfies the equation for h₁(x_\*+t) up to an error with norm ≤ ϵ := 2e^{−3γκ}. So [H], Lemma 3.7 (iii), with F = Λ¹_♭ and the interval S with the same centre as E_♭(I) and the length l+4ϵ gives ρ_♭/8 ≤ 2·35κ·ν₁(S). Let M = ⌈ρ_♭^{−2}⌉. If l+4ϵ ≤ e^{−6K_{2M+1}}, then ν₁(S) ≤ C𝗅_M/M ≤ ρ_♭^{3/2} by [H], Lemma 3.7 (ii), and this is a contradiction, because κ is a power of 𝔏 and ρ_♭ ≤ exp(−𝔏^c). So l ≥ e^{−6K_{2M+1}}−4ϵ, and K_{2M+1} ≤ C(log(1/ρ_♭))^{A₀} ≤ C𝔏^{2δ₁A₀} = C𝔏^{1/50}. This proves the claim.  
We remove from E_♭(I) the following sets: the energies with |e−e_∞| < ⅛exp(−𝔏^{1/45}) (measure ≤ l/4); the complements of 𝖳₁(k₀), 𝖳₂(k₀) (Lemma 4.1: measure ≤ 2exp(−(log k₀)²)); the exceptional sets of Lemma 4.4 (a), and (b) with σ′ = σ (measure ≤ 2σ; note that E_♭(I) ⊂ [e_∞−ϱ₀,e_∞+ϱ₀] for large A); the image of I∖𝖳_♭ (measure ≤ C exp(−𝔏^{A₀+15}) by (B5), since |E_♭′| ≤ C on the real axis by the Feynman–Hellmann formula); the image of {t ∈ I : |E_♭′(t)| < 2σ} (measure ≤ 2σ|I|). The sum of these measures is < l. For an energy e₀ = E_♭(t₀) that remains (i)–(iii) hold; e₀ → e_∞, because |e₀−e_♭| ≤ Cρ_♭+e^{−κ/C₇}. ∎

t₀ and e₀ are fixed from now on (for each A).

*A consequence of (B1).* ρ_♭ ≤ exp(−2k_A²), and 𝗅_{κ²} ≤ C(loglog A)^{A₀} ≤ k_A. So by (B1) and (H2), for i = 1, 2,

  *at all real (x,e) with |x−x_\*^i|+|e−e_♭| ≤ Cρ_♭ all intervals contained in [16k_A,½κ²] or in [−½κ²,−16k_A] have loss ≤ k_A^{1/2}+2.*  (5.1)

By (H5): if h(x)ψ = eψ for such (x,e), then |ψ(n)| ≤ e^{−γ|n|/3}sup|ψ| for 32k_A ≤ |n| ≤ κ²/4.

**Lemma 5.2 (two classes).** There are constants C₄₀, C₄₃ such that the following holds for i ∈ {1,2}.  
(a) There is a real number X_b = X_b^i with |X_b−(x_\*^i+μ_it₀)| ≤ exp(−κ^{0.8}) such that e₀ is an eigenvalue of h_i(X_b), with a real unit eigenfunction ψ_b and the velocity a_b, |a_b| ≥ σ, and μ_ia_b = E_♭′(t₀)+O(exp(−κ^{0.8})). In particular |μ| ≥ cσ. All maxima of |ψ_b| are in [−32k_A,32k_A].  
(b) There is X_j = X_j^i ∈ [0,1) such that e₀ is an eigenvalue of h_i(X_j), with a real unit eigenfunction ψ_j and the velocity a_j; 0 is a maximum of |ψ_j|, |a_j| ≥ σ, and a_j has the sign opposite to a_b.  
(c) ‖X_j−X_b−kω‖\_𝕋 ≥ ς for all integers k with |k| ≤ κ^{1.6}.  
(d) ‖X_j−X_b−kω‖\_𝕋 ≥ e^{−C₄₀s} for all integers k with |k| ≤ 3N⁰.  
(e) |ψ_α(n)| ≤ e^{−γ|n|/4}max|ψ_α| for α = b, j and |n| ≥ C₄₃s.

**Proof.** (a) Let f = e(·) for i = 1 and f = b(·) for i = 2, the functions of (B5) for t₀. By (B4) and Cauchy's estimate |E_♭^i(t₀)−e₀|, |(E_♭^i)′(t₀)−E_♭′(t₀)| ≤ exp(−κ^{0.89}); and |(E_♭^i)″| ≤ C/ρ_♭ for |t| ≤ ρ_♭/2. With (3.1) we get |f(t₀)−e₀| ≤ exp(−κ^{0.88}) and |f′(t)−E_♭′(t₀)| ≤ exp(−κ^{0.88})+Cr₁/ρ_♭ ≤ σ/8 for |t−t₀| ≤ r₁/4. So f(t) = e₀ has a real solution t^{(i)} with |t^{(i)}−t₀| ≤ exp(−κ^{0.86}). By the Feynman–Hellmann formula f′(t^{(i)}) = μ_ia₀ with the velocity a₀ of the eigenvector of the box, so |a₀| ≥ 1.8σ. We apply Lemma 4.5 with N₀ = N⁰, x₀ = x_\*^i+μ_it^{(i)} (N⁰ ≥ k₀², and 2κ ≤ (N⁰)^{1/2}). It gives X_b and ψ_b, and ψ_b differs from the eigenvector of the box by ≤ e^{−γN⁰/30}. As |f′(t^{(i)})−(E_♭^i)′(t₀)| ≤ exp(−κ^{0.88})+C|t^{(i)}−t₀|/ρ_♭, all estimates follow; |μ| ≥ cσ because |a_b²| ≤ C. The eigenvector of the box is ≤ e^{−γ|n|/8} for |n| ≥ 2κ; so all maxima of |ψ_b| are in [−2κ,2κ], and then in [−32k_A,32k_A] by (5.1).  
(b) Let n_b be the smallest maximum of |ψ_b|. Then X_b+n_bω ∈ 𝒳_i(e₀) modulo 1, and by Lemma 5.1 (i) 𝒳_i(e₀) has exactly one other element X_j. (The velocity does not change if x, ψ are replaced by x+nω, ψ(·+n).)  
*A consequence of (B6).* By (a) |X_b−(x_\*^i+μ_it₀)|+|e₀−E_♭^i(t₀)| ≤ 2exp(−κ^{0.8}). So by (B6) and (H2), as s ≤ κ^{1/30},

  *for real x with |x−X_b| ≤ exp(−κ^{0.8}) all intervals contained in [κ/2,4N⁰] or in [−4N⁰,−κ/2] have loss ≤ C₁₂s+2 at (x,e₀).*  (5.1′)

(c) Suppose that |δ| < ς for δ = X_j−p−kω−X_b with integers p, k, |k| ≤ κ^{1.6}. The function ψ̃ = ψ_j(·−k) is an eigenfunction of h_i(X_b+δ) for the energy e₀, and |ψ̃| has a maximum at k. First let |k| ≥ (C₇+17)k_A. By Lemma 2.2 (a) e₀ ∈ 𝒱_{k_A}(X_b+δ+kω), and by Lemma 2.2 (b) the interval [k−C₇k_A−1,k+C₇k_A+1] has loss ≥ k_A/2 at (X_b+δ,e₀). This contradicts (5.1). So |k| < (C₇+17)k_A.  
*Step 1: |δ| ≤ e^{−3γκ}.* By (5.1) |ψ̃(n)| ≤ e^{−γ|n|/3}max|ψ̃| for 32k_A ≤ |n| ≤ κ²/4, and the same is true for ψ_b. The maximum k of |ψ̃| and the maxima of |ψ_b| are in Λ^i_♭, and the end points of Λ^i_♭ have a distance ≥ 15κ from 0. Let t̃ and t_b be defined by X_b+δ = x_\*^i+μ_it̃, X_b = x_\*^i+μ_it_b. As |μ_i| ≥ cσ, |t̃|, |t_b| ≤ ρ_♭/8 and |t̃−t₀|, |t_b−t₀| ≤ ς^{1/2}. The restriction of ψ̃ to Λ^i_♭ is an approximate eigenvector of h_{i,Λ^i_♭}(x_\*^i+μ_it̃) for the energy e₀; its error, divided by its norm, is ≤ e^{−4γκ}. So by (B2) |E^i_♭(t̃)−e₀| ≤ 2e^{−4γκ}. In the same way |E^i_♭(t_b)−e₀| ≤ 2e^{−4γκ}. On |t−t₀| ≤ ς^{1/2} we have |(E^i_♭)′(t)| ≥ 2σ−exp(−κ^{0.89})−Cς^{1/2}/ρ_♭ ≥ σ. So |t̃−t_b| ≤ 4e^{−4γκ}/σ and |δ| ≤ e^{−3γκ}.  
*Step 2: δ = 0.* Now (5.1′) can be used at (X_b+δ,e₀). By (H5) |ψ̃(n)| ≤ e^{−γ|n|/3}max|ψ̃| for κ ≤ |n| ≤ 2N⁰, and for |n| > 2N⁰ Lemma 4.2 (b), applied at the maximum k of |ψ̃|, |k| < (C₇+17)k_A, gives |ψ̃(n)| ≤ e^{−γ|n|/4}max|ψ̃|. So the norm of ψ̃ outside Λ^i_♭ is ≤ e^{−4γκ}, and the same argument with δ = 0 shows this for ψ_b. The eigenvalues of h_{i,Λ^i_♭}(x_\*^i+μ_it̃) different from E_♭^i(t̃) have a distance ≥ g_A/4 from e₀. So ψ̃ has a distance ≤ e^{−3γκ} from a unit eigenvector for E^i_♭(t̃), and ψ_b from one for E^i_♭(t_b). These two eigenvectors of h_{i,Λ^i_♭} differ, for a suitable choice of the sign, by at most C|δ|/g_A. Hence ‖ψ̃∓ψ_b‖ ≤ e^{−2γκ} for one choice of the sign. By (2.4) 0 = ±δa_b+O(|δ|e^{−2γκ}+δ²), and |a_b| ≥ σ. So δ = 0, and ψ̃ = ±ψ_b. Then a_j = a_b, which contradicts (b).  
(d) For |k| ≤ κ^{1.6} this follows from (c), because ς ≥ e^{−s}. Let κ^{1.6} < |k| ≤ 3N⁰, T = C₄₀s/3, and suppose that ‖X_j−X_b−kω‖\_𝕋 < e^{−C₄₀s}. The function ψ_j(·−k) has a maximum of its modulus at k, and it satisfies the equation of h_i(X_b) for the energy e₀ up to an error ≤ C_ve^{−C₄₀s}max|ψ_j|. By Lemma 2.2 (a) e₀ ∈ 𝒱_T(X_b+kω), and by Lemma 2.2 (b) the interval k+[−C₇T−1,C₇T+1] has loss ≥ T/2 at (X_b,e₀). It is contained in [κ/2,4N⁰] or in [−4N⁰,−κ/2]; so T/2 ≤ C₁₂s+2 by (5.1′). This is false if C₄₀ is large.  
(e) We apply (H3′) to X_b, X_j and e₀ with T = 2C₁′C₄₀s and M = ⌈A^{1/10}⌉; by (d) the assumption on the distances is satisfied. Let n_j = 0. As e₀ ∈ 𝒱\*\_∞(X_α+n_αω), Lemma 2.2 (b) shows that n_α+[−2C₇T−1,2C₇T+1] has loss ≥ T at (X_α,e₀) for α = b and for α = j, and |n_α| ≤ 32k_A ≤ s. So no interval contained in ±[(2C₇+2)T,M] has loss ≥ T at (X_α,e₀). By (H5) the assertion is true for C₄₃s ≤ |n| ≤ M/2, if C₄₃ is large. For |n| > M/2 it follows from Lemma 4.2 (b), applied at the maximum n_α, because M/2−32k_A ≥ 4k₀. ∎

**5.2 Local functions.**

**Lemma 5.3.** There are constants C₄₁, C₄₂ such that with d_\* = e^{−C₄₂T₁} and d = d_\*/(8C_v) the following holds for i = 1, 2 and α = b, j.  
(a) There are q_± ∈ {20κ,20κ+1} (depending on i, α) such that for all complex (x,e) with |x−X_α|+|e−e₀| ≤ e^{−2T₁}: every interval contained in ±[C₄₁T₁,κ^{3/2}] has loss ≤ T₁+2 at (x,e); the interval [⌈C₄₁T₁⌉,q₊] has right edge loss ≤ T₁+3 and [−q₋,−⌈C₄₁T₁⌉] has left edge loss ≤ T₁+3. Let Λ_α = [−q₋,q₊].  
(b) For complex x with |x−X_α| ≤ d the matrix h_{Λ_α}(x) has exactly one eigenvalue E_α(x) in {|e−e₀| < 8d_\*}. It is simple, |E_α(x)−e₀| ≤ d_\*/4, E_α is holomorphic and real for real x, and the eigenvectors satisfy |φ(n)| ≤ e^{−γ|n|/3}max|φ| for |n| ≥ 2C₄₁T₁.  
(c) |E_α′(x)−a_α| ≤ σ/4 for |x−X_α| ≤ d^{3/2}. In particular |E_α(x)−E_α(x′)| ≥ ¾σ|x−x′| for real x, x′ with |x−X_α|, |x′−X_α| ≤ d^{3/2}. E_α has a holomorphic inverse function X_α(e), defined for |e−e₀| ≤ d₂ := d², with values in |x−X_α| ≤ ⅛d^{3/2}; 1/C ≤ |X_α′(e)| ≤ 2/σ, and for real e the numbers X_b′(e) and X_j′(e) are real and have opposite signs.  
(d) For real e with |e−e₀| ≤ d₂: |X_b²(e)−y_\*−μ(X_b¹(e)−x_\*)| ≤ exp(−κ^{0.85}).

**Proof.** (a) Let n_j = 0. For both α we have e₀ ∈ 𝒱\*\_∞(X_α+n_αω), |n_α| ≤ 32k_A ≤ T₁. By Lemma 2.2 (b) with A = 2T₁ the interval n_α+[−2C₇T₁−1,2C₇T₁+1] has loss ≥ T₁ at (X_α,e₀). If C₄₁ ≥ 2C₇+3, it does not meet ±[C₄₁T₁,κ^{3/2}]. We apply (H3′) to the two phases X_b, X_j with e = e₀, T = T₁ and M = ⌈κ^{3/2}⌉; by Lemma 5.2 (c) the assumption on the distances is satisfied, since ς ≥ 3e^{−T₁/C₁′} and C₁′M ≤ κ^{1.6}. So no interval contained in ±[C₄₁T₁,κ^{3/2}] has loss ≥ T₁ at (X_b,e₀) or at (X_j,e₀). By (H1) q_± can be chosen such that the edge losses at (X_α,e₀) are ≤ T₁+1. Now use (H2).  
(b) If e is an eigenvalue of h_{Λ_α}(x), |x−X_α|+|e−e₀| ≤ e^{−2T₁}, then by (a) and (H5), applied to the two intervals [⌈C₄₁T₁⌉,q₊] and [−q₋,−⌈C₄₁T₁⌉], the eigenvectors have the decay as stated, provided C₄₁ is large. By (H5) |ψ_α(n)| ≤ e^{−γ|n|/3}max|ψ_α| for 2C₄₁T₁ ≤ |n| ≤ κ^{3/2}/2, and n_α ∈ Λ_α. So the restriction of ψ_α to Λ_α is an approximate eigenvector, and h_{Λ_α}(X_α) has an eigenvalue in |e−e₀| ≤ e^{−5γκ}. By Lemma 2.3 (with 2C₄₁T₁ in place of D) different eigenvalues of h_{Λ_α}(X_α) in |e−e₀| ≤ e^{−2T₁} have a distance ≥ exp(−2C₂₂C₄₁T₁). So, if C₄₂ is large, there is only one in |e−e₀| < 16d_\*. For |x−X_α| ≤ d we have ‖h_{Λ_α}(x)−h_{Λ_α}(X_α)‖ ≤ C_vd = d_\*/8, and h_{Λ_α}(X_α) is self-adjoint. So the eigenvalue near e₀ moves by ≤ d_\*/8, and the others stay at a distance ≥ 15d_\* from e₀. This gives (b) (with the Riesz projection).  
(c) By Lemma 5.2 (e) the norm of ψ_α outside Λ_α is ≤ e^{−4.5γκ}, and the other eigenvalues of h_{Λ_α}(X_α) have a distance ≥ 15d_\* from e₀. So the unit eigenvector for E_α(X_α) differs from ±ψ_α by ≤ e^{−4γκ}, and |E_α′(X_α)−a_α| ≤ e^{−3γκ} by the Feynman–Hellmann formula. By (b) and Cauchy's estimate |E_α″| ≤ C/d for |x−X_α| ≤ d/2. As d^{1/2} ≤ σ², the first statement follows. So |E_α(x)−E_α(x′)−a_α(x−x′)| ≤ (σ/4)|x−x′| in the disc |x−X_α| ≤ d^{3/2}; E_α is injective there, and for 0 < r ≤ d^{3/2} the image of the disc |x−X_α| ≤ r contains the disc with radius ½σr about E_α(X_α). We take r = ⅛d^{3/2}; then ½σr ≥ 2d². The other statements follow, since |a_α| ≤ C.  
(d) Let t = X_b¹(e)−x_\*. By Lemma 5.2 (a) and by (c) above |t−t₀| ≤ ¼d^{3/2}, and |y_\*+μt−X_b²| ≤ ½d^{3/2}. For real t with |t−t₀| ≤ 2d^{3/2} the eigenvectors of h_{i,Λ_b^i}(x_\*^i+μ_it) for the eigenvalue E_b^i, restricted to Λ^i_♭, are approximate eigenvectors with an error ≤ e^{−4γκ}. So by (B2) |E_b^i(x_\*^i+μ_it)−E_♭^i(t)| ≤ 2e^{−4γκ}. With (B4) E_b²(y_\*+μt) = E_b¹(x_\*+t)+O(exp(−κ^{0.89})) = e+O(exp(−κ^{0.89})), and E_b²(X_b²(e)) = e. The real points y_\*+μt and X_b²(e) have a distance ≤ d^{3/2} from X_b²; so the inequality in (c) gives |y_\*+μt−X_b²(e)| ≤ Cσ^{−1}exp(−κ^{0.89}) ≤ exp(−κ^{0.85}). ∎

**5.3 Local completeness, resonant sites.**

**Lemma 5.4.** There are C₄₄ ≥ 1, c₄₄ > 0 such that: if e is real, |e−e₀| ≤ d₂, z ∈ R, 𝔏^{1/10} ≤ T ≤ γκ and e ∈ 𝒱^i_T(z), then there are α ∈ {b,j} and an integer k, |k| ≤ C₄₄T, with ‖z+kω−X_α^i(e)‖\_𝕋 ≤ e^{−c₄₄T}.

**Proof.** Let x_α = X_α(e). The eigenvector of h_{Λ_α}(x_α) for the eigenvalue e, extended by 0, satisfies the equation up to an error ≤ e^{−6γκ}max|φ|, and all its maxima are in [−2C₄₁T₁,2C₄₁T₁]. By Lemma 2.2 (a), (b) an interval in [−2C₇T,2C₇T] has loss ≥ T/2 at (x_α,e), for α = b, j; by Lemma 2.2 (b) the same is true at (z,e). If the assertion is false with C₄₄ = 2C₁′C₇, c₄₄ = 1/(3C₁′), then (H3′) can be applied to the three phases z, x_b, x_j with M = ⌊2C₇T⌋ and T/2 in place of T (an interval of integers in [−2C₇T,2C₇T] is contained in [−M,M], and C₁′M ≤ C₄₄T); for the pair x_b, x_j note that |x_α−X_α| ≤ d^{3/2} ≤ ς/8, ς/2 ≥ 3e^{−T/(2C₁′)} and C₁′M ≤ κ^{1.6}. This is a contradiction. ∎

Let r₄ = e^{−c₄₄T₃}. For real x and e with |e−e₀| ≤ d₂ an integer n, |n| ≤ 2A, is called *α-resonant at (x,e)* (for the particle i) if ‖x+nω−X_α^i(e)‖\_𝕋 ≤ r₄, and *resonant* if it is b-resonant or j-resonant.

**Lemma 5.5.** (a) For each α there is at most one α-resonant site at (x,e) in [−2A,2A]. If n is b-resonant and n′ is j-resonant, then |n−n′| > κ^{1.6}.  
(b) There is C₄₅ such that: if an interval Y ⊂ [−A,A] has loss ≥ T₂ at (x,e), then there is a resonant site n at (x,e) with dist(n,Y) ≤ C₄₅T₂.

**Proof.** (a) If n ≠ n′ are α-resonant, then ‖(n−n′)ω‖ ≤ 2r₄, which contradicts (2.3). In the second case ‖X_j(e)−X_b(e)−(n′−n)ω‖ ≤ 2r₄, so ‖X_j−X_b−(n′−n)ω‖ ≤ 2r₄+2d^{3/2} < ς; use Lemma 5.2 (c).  
(b) By Lemma 2.2 (c) with M = 2A and T₂ in place of A there is m with dist(m,Y) ≤ C₂₁T₂ and e ∈ 𝒱\*\_{T₃}(x+mω). Use Lemma 5.4 with T = T₃. ∎

**5.4 Boxes with prepared ends.** Let i ∈ {1,2}, α ∈ {b,j}, A^{0.3} ≤ M ≤ A/8. By (2.3) every interval of integers with ≥ A^{0.2} elements contains an m with ‖mω‖ ≤ d². [Let q be the largest denominator of a convergent of ω with q ≤ A^{0.1}; then q ≥ A^{0.09} by (2.3), and among any q consecutive multiples of ω there is one with a distance ≤ 2/q from the integers.] A *box of type α and size M* (for the particle i) is an interval

  Λ = [−m₋−q₋,m₊+q₊], m_± ∈ [M,2M], ‖m_±ω‖ ≤ d²,

with the numbers q_± of Lemma 5.3 for i, α. For real x, e with |x−X_α| ≤ d^{3/2}, |e−e₀| ≤ d₂ the interval [m₊+⌈C₄₁T₁⌉,m₊+q₊] has right edge loss ≤ T₁+3 at (x,e), because this is the edge loss of [⌈C₄₁T₁⌉,q₊] at the phase x+m₊ω−p, and |x+m₊ω−p−X_α| ≤ 2d^{3/2} for some integer p. The same is true for the left end.

**Lemma 5.6 (decay).** There is C₄₆ with the following property. Let Λ be a box of type α and size M, let x, e be real, |x−X_α| ≤ d^{3/2}, |e−e₀| ≤ d₂, and suppose that neither m₊ nor −m₋ is resonant at (x,e). Let 𝒦 be the set of the resonant sites at (x,e) that are in Λ. Then every resonant site has a distance > κ^{1.6} from m₊ and from −m₋. If h_Λ(x)φ = eφ, φ ≠ 0, then 𝒦 ≠ ∅ and

  |φ(n)| ≤ exp(C₄₆T₂−L_i(e)dist(n,𝒦))max|φ| for n ∈ Λ.  (5.2)

**Proof.** Let n be α′-resonant and |n−m₊| ≤ κ^{1.6}. Then ‖X_α+(n−m₊)ω−X_{α′}‖ ≤ r₄+d²+2d^{3/2} < ς. By Lemma 5.2 (c) α′ = α, and by (2.3) n = m₊; this was excluded. The same holds for −m₋. So all resonant sites at a distance ≤ C₄₅T₂ from Λ are in 𝒦. Let max|φ| = 1. *First let 𝒦 ≠ ∅*, and let n ∈ Λ have a distance > C₄₅T₂ from 𝒦; let Y be the longest interval in Λ that contains n and has a distance > C₄₅T₂ from 𝒦. If Y contains no end point of Λ, its loss is < T₂ by Lemma 5.5 (b), and (5.2) follows from (H5). If Y = [a,m₊+q₊], then a ≤ m₊, the interval [a,m₊+10κ] has loss < T₂, and it has an overlap of at least 9κ points with [m₊+⌈C₄₁T₁⌉,m₊+q₊]. As 9γκ ≥ 6T₂+3, (H8) (c) shows that Y has right edge loss ≤ 7T₂, and (5.2) follows from (H5). The left end is treated in the same way. *Now let 𝒦 = ∅.* As before, [−m₋,m₊+q₊] has right edge loss ≤ 7T₂ and [−m₋−q₋,m₊] has left edge loss ≤ 7T₂. So by (H5) |φ(n)| < 1 for n ≥ −m₋+κ and for n ≤ m₊−κ, a contradiction. ∎

## 6. Crossings

A *crossing* is a pair (e₁,ξ), where e₁ is real, |e₁−e₀| ≤ d₂/2, ξ ∈ Γ and X_j¹(e₁)−X_b¹(e₁) = ξ. So at the energy e₁ the two classes of particle 1 meet at the distance n(ξ). As X_j¹−X_b¹ is strictly monotone (Lemma 5.3 (c)), e₁ is determined by ξ. For a crossing we put

  x₁ = X_b¹(e₁), t₁ = x₁−x_\*, y₁ = y_\*+μt₁.

By Lemma 5.3 (d) |y₁−X_b²(e₁)| ≤ exp(−κ^{0.85}). Moreover |x₁−X_b¹|, |y₁−X_b²| ≤ ½d^{3/2}.

**Lemma 6.1.** (a) |n(ξ)| > κ^{1.6} for every crossing. (b) Let 𝖩 ⊂ [e₀−d₂/2,e₀+d₂/2] be an interval of length ≥ d⁶ and 𝖭 an interval of integers with at least d^{−7} elements. Then there is a crossing (e₁,ξ) with e₁ ∈ 𝖩 and n(ξ) ∈ 𝖭.

**Proof.** (a) ‖X_j¹−X_b¹−n(ξ)ω‖ ≤ 2d^{3/2} < ς; use Lemma 5.2 (c). (b) The derivatives of X_j¹ and −X_b¹ are real, have the same sign and modulus ≥ c. So X_j¹−X_b¹ maps 𝖩 onto an interval of length ≥ cd⁶. Let q be the largest denominator of a convergent of ω with q ≤ d^{−7}; then q ≥ d^{−6.9} by (2.3), and among the numbers nω−p, n ∈ 𝖭, p ∈ Z, there is one in every interval of length 3/q. ∎

In this section M₂ = ⌈A^{0.4}⌉ and r₂ = A^{−1}, Λ¹ and Λ² are boxes of type b and size M₂ for the particles 1 and 2 (5.4). They are contained in [−A^{0.45},A^{0.45}].

**Proposition 6.2.** Let A be large, and let (e₁,ξ) be a crossing with n₁ := n(ξ), |n₁| ≤ A^{1/100}. Then there is ξ′ ∈ Γ with the following properties; n₂ := n(ξ′).  
(a) |y₁+ξ′−X_j²(e₁)| ≤ r₃, and κ^{1.6} < |n₂| ≤ C|n₁|.  
(b) |ℓ̃₁(e₁)|n₁|−ℓ̃₂(e₁)|n₂|| ≤ C₅₀T₂.  
(c) For real t with |t−t₁| ≤ r₂/16 each of the matrices h_{1,Λ¹}(x_\*+t), h_{2,Λ²}(y_\*+μt) has exactly two eigenvalues in {|e−e₁| < ½A^{−1/2}}. If these are λ^{(i)}\_1(t) < λ^{(i)}\_2(t), i = 1, 2, then |λ^{(1)}\_k(t)−λ^{(2)}\_k(t)| ≤ exp(−A^{0.38}) for k = 1, 2.

**Proof. Step 1 (particle 1).** For complex t with |t−t₁| ≤ 2r₂ let x = x_\*+t.

*(1a) Decay.* Let t and e be real, |t−t₁| ≤ 2r₂, |e−e₁| ≤ A^{−1/2}. *The resonant sites at (x,e) in [−A^{0.45},A^{0.45}] are contained in {0,n₁}.* [Let n be b-resonant. Then ‖nω‖ ≤ r₄+|x−x₁|+|X_b(e)−X_b(e₁)| ≤ A^{−0.49}, so n = 0 by (2.3). Let n be j-resonant. As X_j(e₁) = x₁+ξ, we get ‖(n−n₁)ω‖ ≤ A^{−0.49}, so n = n₁.] The numbers m₊, −m₋ of the box are not resonant, since |n₁| < M₂. So by Lemma 5.6 the eigenvectors of h_{1,Λ¹}(x) for the eigenvalue e satisfy

  |φ(n)| ≤ exp(C₄₆T₂−L₁(e)dist(n,{0,n₁}))max|φ| for n ∈ Λ¹.  (6.1)

*(1b) Two eigenvalues.* For complex |t−t₁| ≤ 2r₂ let φ_b be a unit eigenvector of h_{1,Λ_b}(x) for the eigenvalue E_b(x), and φ_j the translate by n₁ of a unit eigenvector of h_{1,Λ_j}(x+ξ) for the eigenvalue E_j(x+ξ). (Here Λ_α = Λ_α^1, E_α = E_α^1.) We have E_b(x₁) = E_j(x₁+ξ) = e₁, so E_b(x), E_j(x+ξ) = e₁+O(r₂). The supports Λ_b and n₁+Λ_j have a distance > κ, because |n₁| > κ^{1.6}, and they are contained in Λ¹. By Lemma 5.3 (b)

  ‖(h_{1,Λ¹}(x)−E_b(x))φ_b‖, ‖(h_{1,Λ¹}(x)−E_j(x+ξ))φ_j‖ ≤ e^{−6γκ}.  (6.2)

Let t be real. By (6.2) h_{1,Λ¹}(x) has at least two eigenvalues in |e−e₁| ≤ Cr₂ (φ_b, φ_j are orthonormal). Let e be an eigenvalue with |e−e₁| < A^{−1/2} and φ a unit eigenvector. By (6.1) |φ(n)| ≤ e^{−9γκ} if n has a distance ≥ 10κ from 0 and n₁. So the restriction of φ to Λ_b satisfies the equation for h_{1,Λ_b}(x) and e up to an error ≤ Ce^{−9γκ}; all eigenvalues of this matrix except E_b(x) have a distance ≥ d_\* from e by Lemma 5.3 (b); hence this restriction has a distance ≤ e^{−8γκ} from the line spanned by φ_b. [Note that |e−e₀| ≤ d₂/2+A^{−1/2} ≤ d_\*.] The same is true for n₁+Λ_j and φ_j. So φ has a distance ≤ e^{−7γκ} from the space spanned by φ_b, φ_j. Three orthonormal vectors cannot have this property. So for real t *there are exactly two eigenvalues in |e−e₁| < A^{−1/2}, and they satisfy |e−e₁| ≤ Cr₂.*  
For complex t we have ‖h_{1,Λ¹}(x_\*+t)−h_{1,Λ¹}(x_\*+Re t)‖ ≤ Cr₂. So for |t−t₁| ≤ 2r₂ and |z−e₁| = ½A^{−1/2} the norm of (z−h_{1,Λ¹}(x))^{−1} is ≤ 4A^{1/2}, there are exactly two eigenvalues λ₁, λ₂ (with multiplicity) in |e−e₁| < ½A^{−1/2}, they satisfy |λ_k−e₁| ≤ Cr₂, and the functions

  s₁(t) = λ₁+λ₂, p₁(t) = λ₁λ₂, D₁(t) = s₁²−4p₁ = (λ₁−λ₂)²

are holomorphic, and real for real t.

*(1c) Approximation.* Let u₁(t) = E_b(x_\*+t)−E_j(x_\*+t+ξ). *Then D₁(t) = u₁(t)²+O(e^{−3γκ}) for |t−t₁| ≤ 2r₂.* [Let h = h_{1,Λ¹}(x), let 𝒞 be the circle |z−e₁| = ½A^{−1/2}, Π = (2πi)^{−1}∮\_𝒞(z−h)^{−1}dz the spectral projection, and for w inside 𝒞, |w−e₁| ≤ Cr₂, let R_w = (2πi)^{−1}∮\_𝒞(z−w)^{−1}(h−z)^{−1}dz. Then R_w(h−w) = 1−Π and ‖R_w‖ ≤ CA^{1/2}. So by (6.2) ‖(1−Π)φ_b‖, ‖(1−Π)φ_j‖ ≤ e^{−5γκ}. As φ_b, φ_j have norm 1 and disjoint supports, Πφ_b and Πφ_j are a basis of the range of Π, orthonormal up to e^{−4γκ}, and by (6.2) the matrix of h in this basis is diag(E_b(x),E_j(x+ξ))+O(e^{−4γκ}). Take the trace and the determinant.]

*(1d) Zeros of D₁.* By Lemma 5.3 (c) |u₁(t)−(a_b−a_j)(t−t₁)| ≤ (σ/2)|t−t₁|, and |a_b−a_j| ≥ 2σ, because the signs are opposite. So 1.5σ|t−t₁| ≤ |u₁(t)| ≤ C|t−t₁|. For real t the two eigenvalues are different, so D₁(t) > 0; by (6.1) and T₂ ≤ κ^{1/2} the eigenvectors are ≤ e^{−γ|n|/16} for |n| ≥ 2|n₁|, so by Lemma 2.3 D₁(t) ≥ exp(−4C₂₂|n₁|) for real t. By Rouché's theorem D₁ has exactly two zeros in |t−t₁| ≤ 2r₂; they are in |t−t₁| < e^{−γκ}, and they are not real; so they are ζ, ζ̄ with Im ζ > 0. Hence D₁(t) = (t−ζ)(t−ζ̄)H(t) with a holomorphic function H without zeros. On |t−t₁| = 2r₂ we have σ² ≤ |H| ≤ C, so this is true for |t−t₁| ≤ 2r₂. At t = Re ζ we get |Im ζ|²|H| ≥ exp(−4C₂₂|n₁|). In total:

  |ζ−t₁| ≤ e^{−γκ}, |Im ζ| ≥ e^{−C₄₇|n₁|}, σ² ≤ |H| ≤ C.  (6.3)

**Step 2 (a common eigenvalue).** *For all real t with |t−t₁| ≤ 2r₂ outside a set of measure ≤ exp(−𝔏^{A₀+15}) there are an eigenvalue λ of h_{1,Λ¹}(x_\*+t) and an eigenvalue λ′ of h_{2,Λ²}(y_\*+μt) with*

  |λ−λ′| ≤ e^{−c₅M₂}, |λ−E_b¹(x_\*+t)|, |λ′−E_b²(y_\*+μt)| ≤ 4e^{−2γκ}.  (6.4)

[Let t ∈ 𝖳_♭. The boxes of (B5) contain Λ¹ and Λ², because N⁰ > A^{0.45}, and the eigenvectors there are ≤ e^{−γ|n|/8} for |n| ≥ 2κ. We restrict them to Λ¹ and Λ²; the error is ≤ 2e^{−γM₂/8}. So there are λ, λ′ with |λ−e(t)|, |λ′−b(t)| ≤ 4e^{−γM₂/8}. Use (B5); and |E_♭^i(t)−E_b^i(x_\*^i+μ_it)| ≤ 2e^{−4γκ} by the proof of Lemma 5.3 (d).] In particular |λ−e₁| ≤ Cr₂, so λ ∈ {λ₁(t),λ₂(t)}.

**Step 3 (particle 2 has a j-resonant site).** *Claim: there is n₂ ∈ Λ² with ‖y₁+n₂ω−X_j²(e₁)‖\_𝕋 ≤ r₃.* Suppose that this is false. Let t and e be real, |t−t₁| ≤ r₃³, |e−e₁| ≤ r₃², y = y_\*+μt. For particle 2: if n is b-resonant at (y,e), |n| ≤ 2A, then ‖nω‖ ≤ r₄+exp(−κ^{0.85})+r₃³+(2/σ)r₃² ≤ r₃, so n = 0. If n is j-resonant, then ‖y₁+nω−X_j²(e₁)‖ ≤ r₄+r₃³+(2/σ)r₃² < r₃, so n ∉ Λ². Hence m₊, −m₋ are not resonant, and by Lemma 5.6 with 𝒦 = {0} the eigenvectors of h_{2,Λ²}(y) for eigenvalues in |e−e₁| ≤ r₃² satisfy |φ(n)| ≤ exp(C₄₆T₂−γ|n|)max|φ|. As in (1b), there is at most one such eigenvalue, and there is one with a distance ≤ e^{−5γκ} from E_b²(y) = e₁+O(r₃³). So for complex t with |t−t₁| ≤ r₃³ there is exactly one eigenvalue λ⁰(t) in |e−e₁| < ½r₃², it is a holomorphic function, and |λ⁰(t)−e₁| ≤ Cr₃³. For the real t of Step 2 with |t−t₁| ≤ r₃³ we have λ′ = λ⁰(t) by (6.4), so

  |(2λ⁰−s₁)²−D₁| = 4|λ⁰−λ₁||λ⁰−λ₂| ≤ e^{−c₅M₂},

because λ ∈ {λ₁,λ₂} and |λ⁰−λ| ≤ e^{−c₅M₂}, and the other factor is ≤ Cr₂ ≤ ¼.

These t have in [t₁−½r₃³,t₁+½r₃³] a measure ≥ ½r₃³, since r₃³ = exp(−3𝔏^{A₀+10}). So by (H10) |(2λ⁰−s₁)²−D₁| ≤ e^{−c₆M₂} for |t−t₁| ≤ ½r₃³. On the circle |t−ζ| = ½|Im ζ| we have |D₁| ≥ ½|Im ζ|²σ² ≥ e^{−C|n₁|} > e^{−c₆M₂} by (6.3), and D₁ has exactly one zero inside. By Rouché's theorem the function (2λ⁰−s₁)² has exactly one zero inside (with multiplicity). But this number is even. This contradiction proves the claim.

Let ξ′ = n₂ω−p₂ ∈ Γ with |y₁+ξ′−X_j²(e₁)| ≤ r₃. *Then n₂, n₂−m₊ and n₂+m₋ have modulus > κ^{1.6}.* [For k = n₂, n₂−m₊, n₂+m₋ we have ‖X_b²+kω−X_j²‖ ≤ 2d^{3/2}+r₃+d² < ς; use Lemma 5.2 (c).] So n₂ ∈ [−m₋+κ^{1.6},m₊−κ^{1.6}].

**Step 4 (particle 2, two eigenvalues).** Let t and e be real, |t−t₁| ≤ 2r₂, |e−e₁| ≤ A^{−1/2}. As in (1a), the sites in [−A^{0.45},A^{0.45}] that are resonant at (y_\*+μt,e) for particle 2 are contained in {0,n₂}. So (1a), (1b), (1c) are true for particle 2 with n₂, ξ′, Λ², y_\*+μt in the places of n₁, ξ, Λ¹, x_\*+t: we have (6.1), there are exactly two eigenvalues in |e−e₁| < ½A^{−1/2} for complex |t−t₁| ≤ 2r₂, they satisfy |e−e₁| ≤ Cr₂, we have holomorphic functions s₂, p₂, D₂, and D₂ = u₂²+O(e^{−3γκ}), u₂(t) = E_b²(y_\*+μt)−E_j²(y_\*+μt+ξ′). [Instead of E_b(x₁) = E_j(x₁+ξ) = e₁ we have now E_b²(y₁), E_j²(y₁+ξ′) = e₁+O(r₃).] Moreover u₂ is real and strictly monotone for real t, |u₂(t₁)| ≤ Cr₃ and |u₂(t)−u₂(t₁)| ≥ cσ²|t−t₁|, because |μ| ≥ cσ and a_b², a_j² have opposite signs.

**Step 5 (comparison).** For |t−t₁| ≤ 2r₂ let V = s₁−s₂, P = p₁−p₂, U = 2P−s₁V. For the real t of Step 2 λ is a zero of z²−s₁z+p₁, and λ²−s₂λ+p₂ = O(e^{−c₅M₂}). So P = Vλ+O(e^{−c₅M₂}), U = V(2λ−s₁)+O(e^{−c₅M₂}), and U² = V²D₁+O(e^{−c₅M₂}). By (H10)

  |U²−V²D₁| ≤ e^{−c₈M₂} for |t−t₁| ≤ r₂.  (6.5)

Let ρ″ = ½e^{−C₄₇|n₁|} ≤ ½|Im ζ|. *On every circle |t−ζ| = ρ′, ½ρ″ ≤ ρ′ ≤ ρ″, there is a point with |V| ≤ e^{−c₈M₂/4}.* [On the circle |D₁| ≥ ½ρ″|Im ζ|σ² ≥ e^{−C|n₁|}. If |V| > e^{−c₈M₂/4} on the whole circle, then |V²D₁| > e^{−c₈M₂} there, because |n₁| ≤ A^{1/100}. So U² and V²D₁ have the same number of zeros inside. The first number is even; the second one is odd, because D₁ has exactly one zero inside.]  
Let R = r₂/16. |V| ≤ C, so let a = log C, and let sup_{|t−t₁|≤R}|V| = e^{a−h}. *Then h ≥ c₉M₂/|n₁|.* [If h ≥ M₂, in particular if V ≡ 0, there is nothing to prove. Let h < M₂, and first let h ≥ 1. By (H11) V has at most Ch zeros z_j in D(t₁,8R), and log|V(t)| ≥ a−Ch−Σ_jlog(16R/|t−z_j|) for |t−t₁| ≤ 2R. There is ρ′ ∈ [½ρ″,ρ″] such that the circle |t−ζ| = ρ′ has a distance ≥ c ρ″/h from all z_j. On this circle log|V| ≥ −Ch(1+log(1/ρ″)+log h) ≥ −C′h|n₁|, as log h ≤ 𝔏 ≤ |n₁|. So c₈M₂/4 ≤ C′h|n₁|. If h < 1, the same argument with 1 in the place of h gives c₈M₂/4 ≤ C′|n₁|, which is false for large A.] As |n₁| ≤ A^{1/100}, we obtain |V| ≤ exp(−A^{0.385}) for |t−t₁| ≤ r₂/16, and with (6.5) |U|, |P|, |D₁−D₂| ≤ exp(−A^{0.383}). For real t D₁ and D₂ are ≥ 0, so |D₁^{1/2}−D₂^{1/2}| ≤ |D₁−D₂|^{1/2}, and (c) follows from λ_{1,2} = ½(s∓D^{1/2}).

**Step 6 (size of the gaps).** *Claim: for i = 1, 2 the minimum of λ^{(i)}\_2(t)−λ^{(i)}\_1(t) over the real t with |t−t₁| ≤ r₂/16 is exp(−ℓ̃_i(e₁)|n_i|+O(T₂)).* We omit i and write n for n_i; let n > 0 (the case n < 0 is the mirror image), Λ = Λ^i, and let φ₁, φ₂ be real unit eigenvectors for λ₁(t) < λ₂(t), ε = λ₂−λ₁.  
*Lyapunov exponents.* The end points of Λ have a distance ≥ κ^{1.6} from 0 and n. So by (6.1) dist(λ_k,S_i) ≤ e^{−γκ}. By (H2) and Lemma 3.1 (b)

  L_i(λ_k(t)) = ℓ̃_i(e₁)+O(A^{−1}).  (6.6)

As |n| ≤ A^{0.45}, this error does not matter below. In particular ℓ̃_i(e₁) ≥ γ/2. Let L = ℓ̃_i(e₁).  
*Lower bound.* We repeat the proof of Lemma 2.3. Let 𝗐(m) = φ₁(m+1)φ₂(m)−φ₁(m)φ₂(m+1). Then 𝗐 = 0 to the left and to the right of Λ, and |𝗐(m)−𝗐(m−1)| = ε|φ₁(m)φ₂(m)| for m ∈ Λ; so |𝗐| ≤ ε. Let n_\* be a maximum of |φ₁|; |φ₁(n_\*)| ≥ |Λ|^{−1/2}, and dist(n_\*,{0,n}) ≤ CT₂ by (6.1). Let a′ = φ₂(n_\*)/φ₁(n_\*), χ = φ₂−a′φ₁. Then χ(n_\*) = 0, |χ(n_\*±1)| ≤ ε|Λ|^{1/2} and (h_Λ−λ₁)χ = εφ₂. So by (H1) and (6.6) |χ(m)| ≤ ε|Λ|²exp(L|m−n_\*|+CT₂) for m ∈ Λ (transfer matrices at the energy λ₁, starting at n_\*, in both directions). If C′ is large, then by (6.1) the sum of |χ(m)|² over all m with a distance ≥ C′T₂ from [0,n] is ≤ (1+|a′|)²/A ≤ 1/64, as |a′| ≤ |Λ|^{1/2}. So ‖χ‖ ≤ ε exp(Ln+CT₂)+1/8. As in Lemma 2.3 ‖χ‖ ≥ ½, so ε ≥ exp(−Ln−C″T₂).  
*Upper bound.* Let 𝗌(t) = Σ_{m≤n/2}φ₁(m)². By (1b) φ₁ and φ₂ have a distance ≤ e^{−7γκ} from the space spanned by φ_b, φ_j; by (6.2) and by the bounds for u_i, at t = t₁±r₂/16 each of them has a distance ≤ e^{−γκ} from ±φ_b or from ±φ_j, and at the two end points φ₁ is close to different vectors, because u_i has different signs there. So the continuous function 𝗌 takes the value ½ at some t. At this t |Σ_{m≤n/2}φ₁(m)φ₂(m)| ≥ ⅓, because φ₁ and φ₂ are, up to e^{−6γκ}, two orthonormal vectors in the plane of φ_b, φ_j. On the other hand ε|Σ_{m≤n/2}φ₁(m)φ₂(m)| = |𝗐(⌊n/2⌋)| ≤ exp(−Ln+CT₂) by (6.1) and (6.6). This proves the claim.  
By (c) the two minima differ by at most 2exp(−A^{0.38}), and the first one is ≥ exp(−C|n₁|−CT₂) ≥ exp(−A^{0.02}). So their quotient is between ½ and 2, and (b) follows. As ℓ̃_i(e₁) is between γ/2 and C and |n₁| > κ^{1.6} ≥ T₂, we get |n₂| ≤ C|n₁|. ∎

## 7. Rigidity; the Lyapunov exponents agree

For a crossing (e₁,ξ) with |n(ξ)| ≤ A^{1/100} let ξ′ be the element of Γ of Proposition 6.2. It is unique by Proposition 6.2 (a) and (2.3), and e₁ is determined by ξ; so ξ′ depends only on ξ.

**Lemma 7.1.** Let (e₁,ξ) be a crossing with |n(ξ)| ≤ A^{1/100}. Then for all real e with |e−e₀| ≤ d₂

  X_j²(e) = y_\*+ξ′+μ(X_j¹(e)−ξ−x_\*)+O(exp(−κ^{0.8})).  (7.1)

**Proof.** Let g(t) = E_j¹(x_\*+t+ξ)−E_j²(y_\*+μt+ξ′). As x₁+ξ = X_j¹(e₁) and |y₁+ξ′−X_j²(e₁)| ≤ r₃, g is holomorphic and |g| ≤ d_\* for |t−t₁| ≤ d/2. Let t be real, r₂/32 ≤ |t−t₁| ≤ r₂/16. By (6.2), its analogue for particle 2 (Step 4 in Section 6) and since |u_i(t)| ≥ cσ²r₂, the two eigenvalues λ^{(i)}\_1(t), λ^{(i)}\_2(t) are, up to an error ≤ e^{−2γκ}, the numbers E_b^1(x_\*+t), E_j^1(x_\*+t+ξ) for i = 1 and E_b²(y_\*+μt), E_j²(y_\*+μt+ξ′) for i = 2. The difference of the two numbers has for i = 1 and i = 2 a modulus ≥ cσ²r₂. By the proof of Lemma 5.3 (d) |E_b¹(x_\*+t)−E_b²(y_\*+μt)| ≤ exp(−κ^{0.88}). The errors exp(−κ^{0.88}) and exp(−A^{0.38}) (Proposition 6.2 (c)) are much smaller than cσ²r₂. So the eigenvalues near E_b¹(x_\*+t) and near E_b²(y_\*+μt) have the same number, and therefore also the other two numbers correspond to each other,

  *the eigenvalue near E_j¹(x_\*+t+ξ) and the eigenvalue near E_j²(y_\*+μt+ξ′) have the same number k*,  (7.2)

and |g(t)| ≤ exp(−κ^{0.87}) for these t. By (H10) with R = d/2 and log(4e/p) ≤ C𝔏 we get |g(t)| ≤ exp(−κ^{0.86}) for |t−t₁| ≤ d/4, because κ^{0.01} ≥ 𝔏^{10}. For real e with |e−e₀| ≤ d₂ let t = X_j¹(e)−ξ−x_\*; so |t−t₁| = |X_j¹(e)−X_j¹(e₁)| ≤ ¼d^{3/2}, E_j¹(x_\*+t+ξ) = e and E_j²(y_\*+μt+ξ′) = e+O(exp(−κ^{0.86})) = E_j²(X_j²(e))+O(exp(−κ^{0.86})). Both arguments have a distance ≤ d^{3/2} from X_j², and there |E_j²(y)−E_j²(y′)| ≥ ¾σ|y−y′| for real y, y′ by Lemma 5.3 (c). This gives the assertion. ∎

**Proposition 7.2 (rigidity).** Let A be large. There is ϱ ∈ {1,−1} with |μ−ϱ| ≤ r₃^{1/2}, and for all crossings (e₁,ξ), (e₂,ξ₂) with |n(ξ)|, |n(ξ₂)| ≤ A^{1/100}

  ξ₂′−ξ′ = ϱ(ξ₂−ξ).  (7.3)

**Proof.** Let (e₁,ξ), (e₂,ξ₂) be two such crossings and y₂ = y_\*+μ(X_b¹(e₂)−x_\*). By Proposition 6.2 (a) X_j²(e₂) = y₂+ξ₂′+O(r₃). By (7.1) for the first crossing and X_j¹(e₂) = X_b¹(e₂)+ξ₂ we have X_j²(e₂) = y₂+ξ′+μ(ξ₂−ξ)+O(exp(−κ^{0.8})). So

  |ξ₂′−ξ′−μ(ξ₂−ξ)| ≤ 2r₃.  (7.4)

By Lemma 6.1 (b) there is a crossing (e₁,ξ) with |e₁−e₀| ≤ d₂/4 and |n(ξ)| ≤ d^{−7}. Let g₁ = q₁ω−p₁, where p₁/q₁ is the first convergent of ω with |g₁| ≤ d⁴, and let g₂ = q₂ω−p₂ belong to the next convergent. Then q₁ < d^{−4} (the preceding convergent p₀/q₀ has |q₀ω−p₀| > d⁴, and q₁ < 1/|q₀ω−p₀|), so |g₁| ≥ d⁵ by (2.3), and q₂ < 1/|g₁| ≤ d^{−5}, |g₂| < |g₁|, q₁p₂−q₂p₁ = ±1. As X_j¹−X_b¹ is monotone with a derivative of modulus ≥ c, there are crossings (e_{(k)},ξ+g_k), k = 1, 2, with |e_{(k)}−e₁| ≤ Cd⁴. Their numbers n(ξ+g_k) have modulus ≤ 2d^{−7} ≤ A^{1/100}. Let g_k′ = (ξ+g_k)′−ξ′ = q_k′ω−p_k′ ∈ Γ. By Proposition 6.2 (a) |q_k′| ≤ Cd^{−7}, by (7.4) |g_k′−μg_k| ≤ 2r₃; so |p_k′| ≤ Cd^{−7}. Hence the polynomial

  P(X) = (q₁′X−p₁′)(q₂X−p₂)−(q₂′X−p₂′)(q₁X−p₁)

has integer coefficients of modulus ≤ d^{−13}, and |P(ω)| = |g₁′g₂−g₂′g₁| ≤ 4r₃. As r₃ = exp(−𝔏^{A₀+10}) is much smaller than d^{104} = exp(−C𝔏^{1/20}+O(1)), (ω1) gives P = 0. The polynomials q₁X−p₁, q₂X−p₂ are irreducible in Q[X] and not proportional; so q_k′X−p_k′ = ϱ(q_kX−p_k), k = 1, 2, with one rational number ϱ, and ϱ is an integer, because q₁ and p₁ are coprime. So g₁′ = ϱg₁, |ϱ−μ| ≤ 2r₃/|g₁| ≤ r₃^{1/2}. Since cσ ≤ |μ| ≤ 1, we have ϱ ∈ {1,−1}.  
Now let (e₁,ξ), (e₂,ξ₂) be arbitrary as in the proposition. By (7.4) the element ξ₂′−ξ′−ϱ(ξ₂−ξ) of Γ has a modulus ≤ 2r₃+r₃^{1/2} (note |ξ₂−ξ| ≤ ½d^{3/2} by Lemma 5.3 (c)), and its number n(·) has a modulus ≤ CA^{1/100} by Proposition 6.2 (a). By (2.3) it is 0. ∎

**Proposition 7.3.** ℓ̃₁ = ℓ̃₂ on D(e_∞,2ϱ₀).

**Proof.** Let A be large and let (e₁,ξ) be a crossing with |n(ξ)| ≤ d^{−7}. By Lemma 6.1 (b) there is a crossing (e₂,ξ₂) with ½A^{1/100} ≤ n(ξ₂) ≤ A^{1/100}. By (7.3) n(ξ₂′) = n(ξ′)+ϱ(n(ξ₂)−n(ξ)); so ||n(ξ₂′)|−n(ξ₂)| ≤ Cd^{−7}. Proposition 6.2 (b) for (e₂,ξ₂) gives |ℓ̃₁(e₂)−ℓ̃₂(e₂)|·n(ξ₂) ≤ C₅₀T₂+Cd^{−7}, hence |ℓ̃₁(e₂)−ℓ̃₂(e₂)| ≤ A^{−1/200}. By Lemma 5.1 (iii) |e₂−e_∞| ≥ |e₀−e_∞|−d₂ ≥ (1/10)exp(−𝔏^{1/45}), and e₂ → e_∞ for A → ∞. If the holomorphic function ℓ̃₁−ℓ̃₂ did not vanish identically, we would have |ℓ̃₁(e)−ℓ̃₂(e)| ≥ c|e−e_∞|^m near e_∞ with an integer m ≥ 0, so |ℓ̃₁(e₂)−ℓ̃₂(e₂)| ≥ c·10^{−m}exp(−m𝔏^{1/45}) > A^{−1/200} for large A. This is a contradiction. ∎

We write ℓ̃ = ℓ̃₁ = ℓ̃₂.

## 8. The second classes; densities

By (B5) the first classes of the two particles are related with a very small error at most energies. We show now that this is also true for the second classes. For energies near a crossing this is Proposition 6.2 (c); the transfer lemma of [H] extends it to an interval of energies of length A^{−o(1)}.

**8.1 Regular energies.** A is large. We fix a crossing (e₁,ξ) with |e₁−e₀| ≤ d₂/4 and |n₁| ≤ d^{−7}, n₁ = n(ξ), which exists by Lemma 6.1 (b); ξ′ and n₂ = n(ξ′) are as in Proposition 6.2, so |n₂| ≤ Cd^{−7}. Let

  x⁰ = x₁+ξ = X_j¹(e₁), y⁰ = y₁+ξ′, M₃ = ⌈A^{0.35}⌉, ρ = d⁴,

and let Λ̂^i be a box of type j and size M₃ for the particle i (5.4). A real energy e with |e−e₀| ≤ d₂ is called *regular* if ‖X_j^i(e)−X_b^i(e)−nω‖\_𝕋 > r₄ for i = 1, 2 and all |n| ≤ 2A, and *strictly regular* if this holds with 2r₄. As X_j^i−X_b^i is monotone with a derivative of modulus ≥ c, the set of the e that are not strictly regular has measure ≤ CAr₄ ≤ r₄^{1/2}. If e is strictly regular, then all real e′ with |e′−e| ≤ r₄² and |e′−e₀| ≤ d₂ are regular.

**Lemma 8.1.** Let e be regular and i ∈ {1,2}.  
(a) At all real (x,e′) with |x−X_j^i(e)|+|e′−e| ≤ e^{−2T₂}: every interval in [−A,A] that has a distance > C₄₅T₂ from 0 has loss ≤ T₂+2; if C₄₅T₂+1 ≤ a ≤ ½M₃, then the parts of Λ̂^i in [a,∞) and (−∞,−a] have right and left edge loss ≤ 7T₂+14. The eigenvectors of h_{i,Λ̂^i}(x) for eigenvalues e′ satisfy |φ(n)| ≤ exp(CT₂−γ|n|)max|φ|.  
(b) For complex x with |x−X_j^i(e)| ≤ e^{−3T₂} the matrix h_{i,Λ̂^i}(x) has exactly one eigenvalue Ê^i(x) in {|e′−e| < ¼e^{−2T₂}}. For real x it is the only eigenvalue of h_{i,Λ̂^i}(x) with a distance ≤ e^{−4γκ} from E_j^i(x); so it does not depend on the choice of e. Ê^i is holomorphic, and for real x we have |Ê^i(x)−E_j^i(x)| ≤ e^{−4γκ} and |(Ê^i)′(x)−(E_j^i)′(x)| ≤ e^{−γκ}.

**Proof.** (a) At (X_j^i(e),e) the only resonant site in [−2A,2A] is 0: n is j-resonant there only for n = 0 by (2.3), and no n is b-resonant, because e is regular. So by Lemma 5.5 (b) every interval in [−A,A] with a distance > C₄₅T₂ from 0 has loss < T₂ at (X_j^i(e),e), and by (H2) loss ≤ T₂+2 at (x,e′), since C₂₀𝗅_{2A} ≤ T₂. Let Λ̂^i = [−m₋−q₋,m₊+q₊]. The interval [m₊+⌈C₄₁T₁⌉,m₊+q₊] has right edge loss ≤ T₁+3 at (x,e′), see 5.4 (what is said there needs only |x−X_j^i|+|e′−e₀| ≤ ½e^{−2T₁}). The interval [a,m₊+10κ] has loss ≤ T₂+2 at (x,e′), and the two intervals have ≥ 9κ common points. So [a,m₊+q₊] has right edge loss ≤ 7(T₂+2) by (H8) (c). The left end is treated in the same way. The decay follows from (H5), with a = ⌈C₄₅T₂⌉+1.  
(b) Let x be real. By (a) and as in (1b) of Section 6 (with 0 instead of the two sites) there is at most one eigenvalue in |e′−e| ≤ ½e^{−2T₂}, and there is one with distance ≤ e^{−4γκ} from E_j^i(x). The rest is perturbation theory as in (1b). The unit eigenvectors for Ê^i(x) and E_j^i(x) have a distance ≤ e^{−2γκ}; so the statement on the derivatives follows from the Feynman–Hellmann formula. ∎

**Lemma 8.2 (transfer).** (a) |y⁰+μτ−X_j²(e)| ≤ exp(−κ^{0.7}) for all real e with |e−e₀| ≤ d₂ and τ = X_j¹(e)−x⁰.  
(b) Let e be regular, |e−e₁| ≤ 2d⁵, and τ = X_j¹(e)−x⁰. Then |Ê¹(x⁰+τ)−Ê²(y⁰+μτ)| ≤ exp(−A^{0.34}).

**Proof.** (a) is (7.1), because y⁰+μτ = y_\*+ξ′+μ(X_j¹(e)−ξ−x_\*). (b) We have |τ| ≤ (2/σ)·2d⁵ ≤ ρ/4. We call a real τ ∈ [−ρ/2,ρ/2] *regular* if e_τ := E_j¹(x⁰+τ) is regular; so X_j¹(e_τ) = x⁰+τ, and |e_τ−e₁| ≤ C|τ|.

*The frame.* We use [H], Section 6.2, with the phases x⁰+τ, y⁰+μτ (τ instead of t, t₀ = 0), ρ = d⁴, r_\* = d³, e_\* = e₁, the integer κ, s₀ = M₃𝔏^{−4A₀−20}, and for i = 1, 2 the window systems with 𝒞_i = {0}, [a_i⁰,b_i⁰] = Λ̂^i, j_l = j_r = 0. (In [H] particle 2 has the operator h_{v₂,ω} and the energy E−e; by 2.1 this is h₂ and the energy e.) The assumptions are satisfied for large A: |e₁|, |E−e₁| ≤ R₀−3, ρ ≤ r_\* ≤ 1, ρ ≤ y_b, s₀ ≥ κ ≥ C₁₀(K+log M), the end points of Λ̂^i have a distance ≥ M₃ ≥ 32κ from 0, n_κ ≤ Cκ, and ρ_κ ≤ Cκ²(d⁴+e^{−2γκ}) < d³/4. Let ϖ be the modulus of continuity of L₁ and L₂ from [H], (3.4); by (H2) η = ϖ(r_\*+2ρ) ≤ 𝔏^{−B} for every B ≥ 1, if A is large. Let 𝒮, π, 𝖾, 𝒰, 𝗉, 𝔩, c₀ = γ/200 be as in [H]. So the points of 𝒮 over a real τ are the eigenvalues of h_{1,Λ̂¹}(x⁰+τ), 𝒰 = {|𝖾−e₁| < d³}, 𝗉 is a sum of normalized losses of the windows of both particles, and

  𝔩(q) = |Λ̂²|(L₂(e₁)+η)+K_{|Λ̂²|}−log|P²_{Λ̂²}(y⁰+μτ,𝖾(q))|, τ = π(q).

More exactly, 𝗉 = Σ_W𝗉_W; for a window W of particle 1 𝗉_W(q) is [|W|(L₁(e₁)+η)+K_{|W|}+1−log‖M¹_W(x⁰+τ,𝖾(q))‖₂]/min(|W|,s₀), where ‖·‖₂ is the Hilbert–Schmidt norm, for the two end windows the Euclidean norm of the first row or column; for the windows of particle 2 it is the same with L₂, M²_W and y⁰+μτ. 𝗉 and 𝔩 are ≥ 0 and superharmonic on 𝒰. We quote from [H]:  
 (T1) (Lemma 6.2 (i)) If q ∈ 𝒰, 𝗉(q) < 2c₀, τ = π(q), and φ is an eigenvector of h_{1,Λ̂¹}(x⁰+τ) for 𝖾(q), then |φ(n)| ≤ e^{−γ|n|/8}max|φ| for |n| ≥ 16κ.  
 (T2) (Lemma 6.2 (ii)) A component of {q ∈ 𝒰 : |π(q)| < ρ, 𝗉(q) < 2c₀} that contains a point q′ with |𝖾(q′)−e₁| ≤ ½r_\* is *confined*, that is, relatively compact in 𝒰.  
 (T3) (Lemma 5.1 (i)) Let 𝖳 ⊂ [−ρ/2,ρ/2] be compact, |𝖳| = pρ > 0, Λ_p = log(4e/p), let s ↦ q_s ∈ 𝒰 be continuous on 𝖳 with π(q_s) = s and 𝔩(q_s) ≥ a > 0. Let 𝒪′ be a confined component as in (T2) which has over each s ∈ 𝖳 at most the point q_s. If q ∈ 𝒪′ is a point over a real τ ∈ [−ρ/2,ρ/2] and 𝗉(q) ≤ c₀/(10Λ_p), then 𝔩(q) ≥ a/(10Λ_p).  
(In [H] ρ is replaced in (T2), (T3) by a number in [ρ,1.01ρ], which does not matter here.)

For a regular τ let q_τ be the point over τ with 𝖾(q_τ) = Ê¹(x⁰+τ). As |e_τ−e₁| ≤ C|τ|, q_τ ∈ 𝒰 and |𝖾(q_τ)−e₁| ≤ ½d³. The set of the regular τ is open in [−ρ/2,ρ/2], and by Lemma 8.1 (b) Ê¹(x⁰+τ) is on it a simple eigenvalue which depends continuously on τ; so q_τ depends continuously on the regular τ.

*(i) 𝗉(q_τ) ≤ 𝔏^{−2} for regular τ.* All windows are in [−A,A] and have a distance ≥ κ from 0. The points (x⁰+τ,𝖾(q_τ)) and (y⁰+μτ,𝖾(q_τ)) satisfy the assumption of Lemma 8.1 (a) for e = e_τ and i = 1, 2; for i = 2 use part (a) of this lemma. The end windows are [⌈b⁰/16⌉,b⁰] with M₃ ≤ b⁰ ≤ 2M₃+20κ+1, and in the same way on the left; ⌈b⁰/16⌉ ≤ ½M₃, so Lemma 8.1 (a) applies to them. So all windows have loss (the end windows: edge loss) ≤ 7T₂+14, and each term of 𝗉 is ≤ (2η|W|+2K_{|W|}+7T₂+20)/min(|W|,s₀). There are ≤ C𝔏 windows, and κ ≤ |W| ≤ CM₃. So 𝗉(q_τ) ≤ C𝔏((𝗅_A+T₂)/κ+(𝗅_A+T₂)/s₀+η+ηM₃/s₀) ≤ 𝔏^{−2}.

*(ii) If q ∈ 𝒰 is a point over a regular τ and 𝗉(q) < 2c₀, then q = q_τ.* By (T1) the eigenvectors φ of h_{1,Λ̂¹}(x⁰+τ) for 𝖾(q) satisfy |φ(n)| ≤ e^{−γ|n|/8}max|φ| for |n| ≥ 16κ. So the restriction of φ to Λ_j¹ satisfies the equation for h_{1,Λ_j¹}(x⁰+τ) up to an error ≤ e^{−2γκ}max|φ|, and |𝖾(q)−e₀| ≤ d³+d² < d_\*. By Lemma 5.3 (b) |𝖾(q)−E_j¹(x⁰+τ)| ≤ 2e^{−2γκ}. This is smaller than ¼e^{−2T₂}. By Lemma 8.1 (b), with e = e_τ = E_j¹(x⁰+τ), h_{1,Λ̂¹}(x⁰+τ) has exactly one eigenvalue e′ with |e′−e_τ| < ¼e^{−2T₂}, and this is Ê¹(x⁰+τ). So 𝖾(q) = Ê¹(x⁰+τ).

*(iii) If τ is regular and r₂/32 ≤ |τ| ≤ r₂/16, then 𝔩(q_τ) ≥ γM₃/8.* Let t = t₁+τ. Let λ^{(1)}\_k(t) be the eigenvalue of h_{1,Λ¹}(x_\*+t) near E_j¹(x_\*+t+ξ) = e_τ, and λ^{(2)}\_k(t) the eigenvalue of h_{2,Λ²}(y_\*+μt) near E_j²(y_\*+μt+ξ′); by (7.2) k is the same. We have x_\*+t+ξ = x⁰+τ, y_\*+μt+ξ′ = y⁰+μτ. By (6.1) the eigenvectors for λ^{(i)}\_k(t) are ≤ exp(CT₂−½γM₃)max|φ| at a distance ≥ ½M₃ from {0,n_i}, |φ| has its maximum at a distance ≤ CT₂ from {0,n_i}, and |n_i| ≤ Cd^{−7} ≤ ¼M₃. So the restriction to n_i+Λ̂^i ⊂ Λ^i, translated by −n_i, shows that h_{1,Λ̂¹}(x⁰+τ) and h_{2,Λ̂²}(y⁰+μτ) have eigenvalues with a distance ≤ e^{−γM₃/3} from λ^{(1)}\_k(t), λ^{(2)}\_k(t). The first one is Ê¹(x⁰+τ) = 𝖾(q_τ) by Lemma 8.1 (b). With Proposition 6.2 (c) the distance of 𝖾(q_τ) from the spectrum of h_{2,Λ̂²}(y⁰+μτ) is ≤ e^{−γM₃/4}, because M₃ is much smaller than A^{0.38}. By (H4) log|P²_{Λ̂²}(y⁰+μτ,𝖾(q_τ))| ≤ |Λ̂²|L₂(𝖾(q_τ))−γM₃/4+C𝗅_A, and L₂(𝖾(q_τ)) ≤ L₂(e₁)+η.

*(iv) End of the proof.* Let 𝖳 be a compact set of regular τ with r₂/32 ≤ |τ| ≤ r₂/16 and |𝖳| ≥ r₂/20; this is possible, because the regular τ are an open set and the others have measure ≤ Cr₄^{1/2}/σ. Then |𝖳| = pρ and Λ_p = log(4e/p) ≤ C𝔏. Let τ be regular, |τ| ≤ ρ/2, and let 𝒪′ be the component of {q ∈ 𝒰 : |π(q)| < ρ, 𝗉(q) < 2c₀} that contains q_τ. By (T2) it is confined. By (ii) it contains over each s ∈ 𝖳 at most the point q_s. By (i) 𝗉(q_τ) ≤ c₀/(10Λ_p). So by (T3) and (iii) 𝔩(q_τ) ≥ γM₃/(80Λ_p) ≥ cM₃/𝔏. As |Λ̂²|η ≤ M₃𝔏^{−3},

  log|P²_{Λ̂²}(y⁰+μτ,𝖾(q_τ))| ≤ |Λ̂²|L₂(𝖾(q_τ))+2|Λ̂²|η+K_{|Λ̂²|}−cM₃/𝔏 ≤ |Λ̂²|L₂(𝖾(q_τ))−c′M₃/𝔏.

By (H4) h_{2,Λ̂²}(y⁰+μτ) has an eigenvalue with a distance ≤ exp(−c′M₃/(𝔏𝗅_A²)) ≤ exp(−A^{0.34}) from Ê¹(x⁰+τ). By Lemma 8.1 (b) for i = 2 it is Ê²(y⁰+μτ). ∎

**8.2 Densities.**

**Lemma 8.3.** For every large A there is a Borel set 𝖲_A ⊂ (e₁−d⁵,e₁+d⁵), |𝖲_A| ≥ d⁵, with the following property: every e ∈ 𝖲_A is in 𝖳₁(k₀)∩𝖳₂(k₀); for i = 1, 2 the set 𝒳_i(e) has exactly two elements, their velocities are ≠ 0, and the numbers 𝖽_i(e) = Σ_{x∈𝒳_i(e)}|a_i(x,e)|^{−1} satisfy |𝖽₂(e)−|μ|𝖽₁(e)| ≤ exp(−A^{0.3}).

**Proof.** Let 𝖲_A be the set of all e with |e−e₁| < d⁵ that are in 𝖳₁(k₀)∩𝖳₂(k₀), are strictly regular and satisfy X_b¹(e)−x_\* ∈ 𝖳_♭. As 𝖳_♭ is closed, 𝖲_A is a Borel set. The complement of 𝖲_A in the interval has measure ≤ 2exp(−(log k₀)²)+r₄^{1/2}+C exp(−𝔏^{A₀+15}) < d⁵. Let e ∈ 𝖲_A.

*First classes.* Let t₂ = X_b¹(e)−x_\* ∈ 𝖳_♭, and let f₁ = e(·), f₂ = b(·) be the functions of (B5) for t₂. We have |E_♭^i(t₂)−e| ≤ exp(−κ^{0.89}) for i = 1, 2, because |E_b¹(x_\*+t₂)−E_♭(t₂)| ≤ 2e^{−4γκ} by the proof of Lemma 5.3 (d), E_b¹(x_\*+t₂) = e, and because of (B4). So, as in the proof of Lemma 5.2 (a), f_i(t) = e has a solution t^{(i)} with |t^{(i)}−t₂| ≤ exp(−κ^{0.85}), |f_i′| ≥ σ near t₂, and Lemma 4.5 gives an exact eigenfunction of the particle i for the energy e, whose velocity a^i_b(e) satisfies μ_ia^i_b(e) = f_i′(t^{(i)})+O(e^{−γN⁰/30}). [Here |t₂−t₀| ≤ d^{3/2}, so |(E_♭^i)′(t₂)−E_♭′(t₀)| ≤ Cd^{3/2}/ρ_♭+exp(−κ^{0.88}) ≤ σ/8.] By (3.1) |f₁−f₂|+|f₁′−f₂′| ≤ exp(−A^{0.42}) for |t−t₂| ≤ r₁/4. So |t^{(1)}−t^{(2)}| ≤ exp(−A^{0.41}) and, as |f₁″| ≤ C/r₁²,

  a_b¹(e) = μa_b²(e)+O(exp(−A^{0.4})).

*Second classes.* Let τ = X_j¹(e)−x⁰. As e is strictly regular, all real τ′ with |τ′−τ| ≤ e^{−4T₂} are regular (note T₂ ≥ T₃𝗅_A and r₄ = e^{−c₄₄T₃}). By Lemma 8.1 (b) and Lemma 8.2 (a) the functions Ê¹(x⁰+τ′) and Ê²(y⁰+μτ′) are holomorphic for |τ′−τ| ≤ e^{−4T₂}, and by Lemma 8.2 (b) they differ by at most exp(−A^{0.34}) for real τ′. So by (H10) and Cauchy's estimate their difference and its derivative are ≤ exp(−A^{0.33}) for |τ′−τ| ≤ ¼e^{−4T₂}. Their derivatives with respect to τ′ have for real τ′ a modulus ≥ cσ² by Lemma 8.1 (b), and their values at τ are e+O(exp(−κ^{0.6})). Here exp(−κ^{0.5}) ≤ ¼e^{−4T₂}, because T₂ ≤ 𝔏^{4A₀+21}. So there are real τ^{(1)}, τ^{(2)} with |τ^{(i)}−τ| ≤ exp(−κ^{0.5}), Ê¹(x⁰+τ^{(1)}) = e = Ê²(y⁰+μτ^{(2)}) and |τ^{(1)}−τ^{(2)}| ≤ exp(−A^{0.325}). By Lemma 8.1 (a) the eigenvectors of h_{i,Λ̂^i} are ≤ e^{−γ|n|/8}, |n| ≥ M₃^{1/2}. So Lemma 4.5 with N₀ = M₃+20κ (then [−N₀,N₀] ⊂ Λ̂^i ⊂ [−2N₀,2N₀]) gives exact eigenfunctions for the energy e, whose velocities satisfy, by the Feynman–Hellmann formula,

  a_j¹(e) = μa_j²(e)+O(exp(−A^{0.32})).

*End.* By construction |a_α^i(e)| ≥ σ/2, a_b^i(e) has the sign of a_b^i and a_j^i(e) the sign of a_j^i; these are different. So the two exact eigenfunctions belong to different elements of 𝒳_i(e), and by Lemma 4.3 there are no others. Hence 𝖽_i(e) = |a_b^i(e)|^{−1}+|a_j^i(e)|^{−1}, and the assertion follows from the two relations and |μ| ≥ cσ. ∎

## 9. End of the proof of Theorem 2.1

For Im z > 0 let 𝗆_i(z) = ∫(z−e′)^{−1}dν_i(e′). So Im 𝗆_i < 0. For almost every real e the finite limit 𝗆_i(e+i0) exists (also non-tangentially), and −π^{−1}Im 𝗆_i(e+i0) is the density of the absolutely continuous part of ν_i at e. *Thouless formula:* L_i(z) = ∫log|z−e′|dν_i(e′) for 0 < Im z ≤ 1, |z−e_∞| < 1. [By [H], Lemma 3.7 (i), the normalized counting measures of the eigenvalues of h_{i,[1,n]}(0) converge weakly to ν_i (the distribution function of ν_i is the integrated density of states), so n^{−1}log|P_{[1,n]}(0,z)| converges to the right side; by [H], Lemma 3.4 (i) and (3.3), it converges to L_i(z).] So L_i is in {|z−e_∞| < 1, Im z > 0} the real part of a holomorphic function with the derivative 𝗆_i.

**Lemma 9.1.** For almost every e ∈ S_i with |e−e_∞| < ϱ₀ we have Re 𝗆_i(e+i0) = ℓ̃′(e).

**Proof.** Let g = L_i−Re ℓ̃ and G = 𝗆_i−ℓ̃′ in the half disc {|z−e_∞| < 2ϱ₀, Im z > 0}; so ∂\_xg = Re G, ∂\_yg = −Im G. By Lemma 3.1 (b) and the continuity of L_i, g is continuous on the closed upper half of the disc, g ≥ 0, and g = 0 on S_i. Let S′ = S_i∩(e_∞−ϱ₀,e_∞+ϱ₀). By Egorov's theorem for every δ > 0 there is a compact set S″ ⊂ S′ with |S′∖S″| ≤ δ, such that G(e+ζ) converges for ζ → 0, |Re ζ| ≤ Im ζ, uniformly in e ∈ S″ to a limit G(e). Then G is continuous on S″. Let e ∈ S″ be not isolated in S″, let e+u ∈ S″, u → 0 (u ≠ 0), and τ = |u|. As g(e) = g(e+u) = 0, integration in the vertical direction gives g(e+iτ) = −τIm G(e)+o(τ) and g(e+u+iτ) = −τIm G(e+u)+o(τ) = −τIm G(e)+o(τ). Integration in the horizontal direction gives g(e+u+iτ)−g(e+iτ) = uRe G(e)+o(τ), because the points e+r+iτ with |r| ≤ τ are in the cone with the vertex e. So Re G(e) = 0. Only countably many points of S″ are isolated, and δ is arbitrary. ∎

**Proof of Theorem 2.1.** Let A be a large number of the sequence, μ = μ_A, and for Im z > 0, |z−e_∞| < 2ϱ₀

  F_A(z) = 𝗆₂(z)−|μ_A|𝗆₁(z)−(1−|μ_A|)ℓ̃′(z).

Every e ∈ 𝖲_A is an eigenvalue of h_i(x) for x ∈ 𝒳_i(e); so 𝖲_A ⊂ S₁∩S₂. By Lemma 4.4 (c) ν_i has on 𝖲_A the density 𝖽_i. So by Lemmas 9.1 and 8.3 for a.e. e ∈ 𝖲_A

  Re F_A(e+i0) = 0, |F_A(e+i0)| = π|𝖽₂(e)−|μ_A|𝖽₁(e)| ≤ 4exp(−A^{0.3}).

Let D₊ = {|z−e_∞| < ϱ₀, Im z > 0}, let z₀ ∈ D₊ be fixed, and let ω₀ be the harmonic measure of D₊ at z₀. *There is C(z₀), independent of A, with ∫\_{∂D₊}|F_A(z+iε)|^{1/2}dω₀(z) ≤ C(z₀) for 0 < ε ≤ ϱ₀/2.* [Re(i𝗆_i) = −Im 𝗆_i > 0. So (i𝗆_i)^{1/2} (principal branch) has an argument in (−π/4,π/4), and |𝗆_i|^{1/2} ≤ 2^{1/2}Re(i𝗆_i)^{1/2}. The right side is a positive harmonic function, so the integral of |𝗆_i(z+iε)|^{1/2} is ≤ 2^{1/2}Re(i𝗆_i(z₀+iε))^{1/2}. And |a+b|^{1/2} ≤ |a|^{1/2}+|b|^{1/2}; the function ℓ̃′ in F_A is bounded for |z−e_∞| ≤ 3ϱ₀/2.] By Egorov's theorem there is a compact set 𝖲′ ⊂ 𝖲_A with |𝖲′| ≥ ½|𝖲_A| on which F_A(e+iε) converges uniformly for ε → 0. So for small ε |F_A(e+iε)| ≤ 5exp(−A^{0.3}) on 𝖲′. The function log|F_A(z+iε)| is subharmonic in a neighbourhood of the closure of D₊. So with Jensen's inequality on 𝖡 = ∂D₊∖𝖲′

  log|F_A(z₀+iε)| ≤ ω₀(𝖲′)(2−A^{0.3})+2ω₀(𝖡)log(C(z₀)/ω₀(𝖡)) ≤ C′(z₀)−ω₀(𝖲′)A^{0.3}.

For large A 𝖲′ is contained in |e−e_∞| ≤ ϱ₀/2, where ω₀ has a density ≥ c(z₀) > 0. So ω₀(𝖲′)A^{0.3} ≥ ½c(z₀)d⁵A^{0.3} → ∞, since d = exp(−O((log A)^{1/20})). With ε → 0 we get F_A(z₀) → 0 for A → ∞. On the other hand |μ_A| → 1 by Proposition 7.2; so F_A(z₀) → 𝗆₂(z₀)−𝗆₁(z₀). Hence 𝗆₁ = 𝗆₂ on D₊, and then on the whole upper half plane. By the Stieltjes inversion formula ν₁ = ν₂. ∎

## 10. Dependence on ω; proof of the results of Section 1

**10.1 Moments.** For a real analytic 1-periodic function w, ω ∈ R and k = 0,1,2,… let M_k(w;ω) = ∫₀¹⟨δ₀,h_{w,ω}(x)^kδ₀⟩dx. For irrational ω this is the k-th moment of the density of states measure ν_{w,ω}.

**Lemma 10.1.** Let w₁, w₂ be real analytic, 1-periodic and not constant.  
(a) M_k(w;·) is a real analytic function on R. If ν_{w₁,ω} = ν_{w₂,ω} for all ω in an uncountable set of irrational numbers, then M_k(w₁;ω) = M_k(w₂;ω) for all k ≥ 0 and all ω ∈ R.  
(b) If M_k(w₁;·) ≡ M_k(w₂;·) for all k, then w₁ and w₂ have the same distribution under Lebesgue measure on [0,1], and |ŵ₁(k)| = |ŵ₂(k)| for all k ∈ Z. If in addition one of the four numbers max w₁, min w₁, max w₂, min w₂ is attained at only one point of R/Z, then there are τ ∈ {1,−1}, c ∈ R with w₂(τx+c) = w₁(x) for all x.

**Proof.** (a) ⟨δ₀,h_{w,ω}(x)^kδ₀⟩ is a finite sum over the closed paths with k steps in {−1,0,1} that start at 0, and each path gives a product of factors w(x+sω), one for each zero step at the position s. So M_k(w;ω) is a finite sum of integrals ∫₀¹∏\_jw(x+s_jω)dx with integers s_j, |s_j| ≤ k; as w has a bounded holomorphic extension to a strip, these are real analytic functions of ω. An uncountable set has an accumulation point in R; so the function M_k(w₁;·)−M_k(w₂;·), which vanishes on it, is 0.  
(b) *Distribution.* For ω = 0 we have h_{w,0}(x) = Δ+w(x) with the constant w(x), so M_k(w;0) = ∫₀¹∫₀¹(2cos2πθ+w(x))^kdθdx. So the bounded random variables 2cos2πθ+w_i(x), (θ,x) uniform in [0,1]², have the same moments for i = 1, 2, hence the same distribution and the same characteristic function J₀(2t)∫₀¹e^{itw_i(x)}dx, where J₀(2t) = ∫₀¹e^{2it cos2πθ}dθ. This is a non-zero entire function of t, so it vanishes only on a discrete set of real t. By continuity ∫₀¹e^{itw₁}dx = ∫₀¹e^{itw₂}dx for all real t.  
*Fourier coefficients.* We take k = 4. A closed path with 4 steps has 0, 2 or 4 zero steps. So M₄(w;ω) = ∫w⁴+8∫w²+4∫w(x)w(x+ω)dx+6: among the 12 paths with two zero steps, a step +1 and a step −1 there are 4 in which the two zero steps occur at different positions, which are then 0 and ±1, and ∫w(x)w(x−ω)dx = ∫w(x)w(x+ω)dx. The first two integrals are equal for w₁ and w₂. So Σ_k|ŵ₁(k)|²e^{2πikω} = ∫w₁(x)w₁(x+ω)dx = ∫w₂(x)w₂(x+ω)dx = Σ_k|ŵ₂(k)|²e^{2πikω} for all ω ∈ R.  
*Symmetry.* This is proved in [GP2], Lemma 18.9 (the statement in italics at the end of the first part of the proof there): if v, ṽ are real analytic, 1-periodic and not constant, with mean value 0, v attains its maximum at only one point of R/Z, and M_k(v;·) ≡ M_k(ṽ;·) for all k, then ṽ(τx+c) = v(x) for all x with some τ ∈ {1,−1} and c ∈ R. Here k = 1 gives ∫w₁ = ∫w₂ =: m, and M_k(w_i−m;·) is a linear combination of the M_j(w_i;·), j ≤ k, with coefficients that depend only on m and k; so we may assume m = 0. We use the lemma for (v,ṽ) = (w₁,w₂) or (w₂,w₁) in the case of a maximum. In the case of a minimum we use it for (−w₁,−w₂) or (−w₂,−w₁); this is possible because h_{−w,ω}(x) is unitarily equivalent to −h_{w,ω}(x) by (𝖴φ)(n) = (−1)^nφ(n), so M_k(−w;ω) = (−1)^kM_k(w;ω). ∎

**10.2 Proof of Theorem S and Corollary 1.** Theorem S was derived from Theorem 2.1 in 2.1. The formula for 𝔼(ω) after "in other words" is the same statement, since for ω ∈ 𝖦₀ both accelerations are ≥ 1 on the spectra (see 1.1).

*Corollary 1.* (a) For ω ∈ 𝖦₁ the sets Σ_i^{≥2}(ω) are empty. So 𝔼(ω) ⊂ {E₀} for a.e. ω ∈ 𝖦₁, and the assertion on H_{ω,θ,U,W} is part (b) of Theorem H.  
(b) Let 𝖥 be the set of all ω ∈ 𝖦₁, outside the null set of Theorem S, with 𝔼(ω) ≠ ∅. For ω ∈ 𝖥 we have 𝔼(ω) = {E₀}, and by Theorem S ν_{v₂,ω} is the image of ν_{v₁,ω} under e ↦ E₀−e. With w₁ = v₁, w₂ = E₀−v₂ this means ν_{w₁,ω} = ν_{w₂,ω} (see 2.1). v₁ and v₂ are not constant, because L_i > 0 on Σ_i(ω). If 𝖥 is uncountable, then by Lemma 10.1 M_k(w₁;·) ≡ M_k(w₂;·) for all k; so w₁ and w₂ have the same distribution, |v̂₁(k)| = |v̂₂(k)| for all k ≠ 0, and, if one of the four extreme values is attained at only one point, E₀−v₂(τx+c) = v₁(x) for all x. So under each of the conditions (b1), (b2), (b3) the set 𝖥 is countable, and 𝔼(ω) = ∅ for a.e. ω ∈ 𝖦₁. The last statement is Theorem H (b) with δ = 1 and dist(E,∅) = ∞.  
For v₁ = v₂ = v we have E₀ = 2∫v, and v and E₀−v have the same distribution if and only if the distribution of v−∫v is symmetric; then ∫(v−∫v)³ = 0. ∎

**10.3 Proof of Corollary 2.** Let v be as in the corollary, y₀ > 0 with cosh2πy₀ = 1/|b|, and 𝖻(z) = 1−b·cos2πz, which has no zeros in |Im z| < y₀. Let ω be irrational, e ∈ C, and

  B(z) = 𝖻(z)A_e(z) = [[e𝖻(z)−2a·cos2πz,−𝖻(z)],[𝖻(z),0]].

This is a trigonometric polynomial with values in the 2×2 matrices. Let L_B(y) = lim_nn^{−1}∫₀¹log‖B(x+iy+(n−1)ω)⋯B(x+iy)‖dx for y ∈ R. As the logarithm of the norm of a product of holomorphic matrices is subharmonic and periodic, L_B is a convex function of y. For |y| < y₀ we have

  L_B(y) = L(e,y)+∫₀¹log|𝖻(x+iy)|dx = L(e,y)+log((1+(1−b²)^{1/2})/2),

because the integral is an affine and even, hence a constant function of y for |y| < y₀, and for y = 0 it is a well known integral. For y → +∞ we have B(x+iy) = ½e^{2πy−2πix}(𝖢+O(e^{−2πy})), uniformly in x, with

  𝖢 = [[−𝖼,b],[−b,0]], 𝖼 = be+2a.

Let e be real and |𝖼| > 2|b|. Then 𝖢 has two real eigenvalues with different moduli, and the larger modulus is ρ(𝖢) = ½(|𝖼|+(𝖼²−4b²)^{1/2}). So the cocycle 𝖢+O(e^{−2πy}) has for large y an invariant cone field, and L_B(y)−2πy → log(ρ(𝖢)/2) for y → ∞. The function L_B(y)−2πy is convex and has a finite limit for y → ∞; so it is non-increasing and ≥ its limit. Therefore *all slopes of L(e,·) in (0,y₀) are ≤ 2π, and*

  L(e) ≥ log(ρ(𝖢)/2)−log((1+(1−b²)^{1/2})/2) = log[(|𝖼|+(𝖼²−4b²)^{1/2})/(2+2(1−b²)^{1/2})].

If |𝖼| > 2, the right side is > 0. Now let e be in the spectrum. Then |e| ≤ 2+sup|v| = 2+2|a|/(1−|b|), and

  |𝖼| ≥ 2|a|−|b||e| ≥ 2|a|(1−2|b|)/(1−|b|)−2|b| > 2,

because |a| > (1−b²)/(1−2|b|). So L(e) > 0, the acceleration at e is ≤ 1, and it is ≥ 1 by 1.1. Hence 𝖦₁ = 𝖦₀ = DC_♯ for v₁ = v₂ = v. The function v is not constant and depends monotonically on cos2πx; so it has its maximum at only one point of R/Z. Its distribution is not symmetric: otherwise ∫v would be the centre of the range of v. With s = (1−b²)^{1/2} ∈ (0,1) the centre of the range is ½·2a(1/(1−b)−1/(1+b)) = 2ab/(1−b²) = (2a/b)(1−s)(1+s)/s², and ∫v = (2a/b)(∫₀¹(1−b·cos2πx)^{−1}dx−1) = (2a/b)(1−s)/s. The quotient is (1+s)/s ≠ 1. So (b1) is satisfied, and Corollary 1 (b) gives the assertion. ∎

**10.4 Proof of Corollary 3.** Let x₀ be the maximum point of v₀ in [0,1). As v₀″(x₀) < 0, there is s₊ < max v₀ such that for E′ ∈ [s₊,max v₀) all zeros of v₀−E′ in a period are in a neighbourhood of x₀ where v₀ is strictly concave; so there are two zeros, and for E′ = max v₀ there is one double zero. We can take s₊ ≥ min v₀. Now let s₊ ∈ [min v₀,max v₀) be any number as in the corollary, and 𝖱₊ = [s₊,max v₀]. For E′ ∈ 𝖱₊ the function v₀−E′ has exactly two zeros in a period, counted with multiplicity, because it has a zero, and either this is a zero of even order or there is a second change of sign.

*Claim: there is λ₁ such that for λ ≥ λ₁, all irrational ω and all e ∈ Σ_ω(λv₀) with dist(e/λ,𝖱₊) ≤ 2/λ we have L(e) > 0, and the acceleration of h_{λv₀,ω} at e is one.* This is proved in [GP2], 18.4 (i)–(iii), in the case s₊ = min v₀, and the proof is valid here. We repeat it. Let h_\* > 0 be such that v₀ has a bounded holomorphic extension to |Im z| < h_\*.  
(i) There is h₂ ∈ (0,h_\*) such that v₀(z) ≠ E′ for E′ ∈ 𝖱₊, 0 < |Im z| ≤ h₂. Otherwise there are E_j′ ∈ 𝖱₊ and z_j with v₀(z_j) = E_j′, 0 ≠ Im z_j → 0, z_j → x₁ ∈ R, E_j′ → E″ = v₀(x₁) ∈ 𝖱₊. As z̄_j is a zero of v₀−E_j′ too, x₁ is a zero of v₀−E″ of order ≥ 2, so of order 2, and there is no other zero of v₀−E″ in the period. So the real zeros of v₀−E_j′, two in a period, also converge to x₁ modulo 1. Then v₀−E_j′ has at least four zeros near x₁ modulo 1, against Hurwitz's theorem.  
(ii) Let G(E′,y) = ∫₀¹log|v₀(x+iy)−E′|dx. By the argument principle G(E′,·) is even, and at a height y without zeros its slope is π times the number of the zeros of v₀−E′ in |Im z| < y (modulo 1). So by (i) and Hurwitz's theorem there are c₁, c′ > 0 such that for all real E′ with dist(E′,𝖱₊) ≤ c₁ and ½h₂ ≤ |Im z| ≤ h₂ we have |v₀(z)−E′| ≥ c′, and the slope of G(E′,·) on [½h₂,h₂] is 2π.  
(iii) Let e = λE′ be as in the claim, λ large. For ½h₂ ≤ y ≤ h₂ we have |e−λv₀(x+iy)| ≥ c′λ ≥ 3. So the matrices A_e(x+iy) map the cone {|b| ≤ |a|} (for vectors (a,b)) into {|b| ≤ ½|a|} and increase |a| there by a factor between |e−λv₀(x+iy)|∓1. So the cocycle is uniformly hyperbolic, L(e,·) is affine on [½h₂,h₂] by (A1), (A2), and |L(e,y)−log λ−G(E′,y)| ≤ C/λ. As the slope is in 2πZ, it is 2π for large λ. By convexity the slopes of L(e,·) in (0,½h₂) are ≤ 2π, and L(e) ≥ L(e,½h₂)−πh₂ ≥ log λ−C > 0. As e is in the spectrum, the acceleration is ≥ 1; so it is one. This proves the claim.

Let λ ≥ λ₁, and let λ₁ be so large that also L > 0 on R for v = λv₀ and all irrational ω ([H], Corollary 1); so 𝖦₀ = DC_♯. Let ω ∈ DC_♯ be outside the null set of Theorem S, and let E ∈ 𝔼(ω), E ≥ λ(max v₀+s₊)+2. Let e and E−e be in Σ_ω(λv₀) ⊂ [λmin v₀−2,λmax v₀+2]. Then e ≥ E−λmax v₀−2 ≥ λs₊, and in the same way E−e ≥ λs₊. By the claim both accelerations are one. So by Theorem S E = E₀ = 2λ∫v₀, and ν_{λv₀,ω} is symmetric with respect to ½E₀, that is ν_{w₁,ω} = ν_{w₂,ω} for w₁ = λv₀, w₂ = E₀−λv₀. If this happens for uncountably many ω, then by Lemma 10.1 w₁ and w₂ have the same distribution; so max v₀+min v₀ = 2∫v₀ = E₀/λ ≥ max v₀+s₊+2/λ. This contradicts s₊ ≥ min v₀. So for all other ω, that is for a.e. ω ∈ R, 𝔼(ω)∩[λ(max v₀+s₊)+2,∞) = ∅. All E ≥ λ(max v₀+s₊)+3 have a distance ≥ 1 from 𝔼(ω), and Theorem H (b) with δ = 1 gives the localization. The statement on the lower part of the spectrum follows if v₀ is replaced by −v₀ (the operators H_{ω,θ,U,W} for −v₀ and −H_{ω,θ,−U,−W} for v₀ are unitarily equivalent by the multiplication with (−1)^{n₁+n₂}). ∎

## 11. Comments

**11.1 What is used.** From [H]: Theorem H and Corollary 1 there (only in Section 10); Lemmas 3.2–3.8, 6.2, 5.1 (i), 7.1, 8.2, 8.3, 8.5, 9.1, 11.1 and Propositions 6.1, 7.3, 8.4, 11.4, 11.5. The facts that are used in Sections 3–9 are written out in 2.1, 2.3, 3.1 and 8.1, except for [H], Lemma 3.7 (density of states; used in Lemma 5.1 and in Section 9), Lemma 3.4 (i) (used in Section 9), the proof of Lemma 3.2 (used in 3.3 for (H3′)) and the definitions of the window systems in [H], 6.1, and of the frame in [H], 6.2 (used in Section 8). From [GP2]: Lemma 18.9, in the proof of Lemma 10.1; in addition Theorem H depends on Theorem R of [GP2]. From [A]: the facts (A1)–(A4) in 3.2. Standard theorems: the theorem of Berezanskii on polynomially bounded generalized eigenfunctions (Lemma 4.4), the area formula for Lipschitz functions of one variable (Lemma 4.4), the theorem of Lusin and Souslin on injective images of Borel sets (Lemma 4.4), the theorems of Rouché and Hurwitz, Egorov's theorem, harmonic measure and the boundary behaviour of the Stieltjes transform of a measure (Section 9). No numerical computation is used.

**11.2 What is new.** (1) Theorem S and Corollary 1: for acceleration one the exceptional set has at most one element for a.e. ω, without any condition on the gaps of the spectra; [GP2] gives a finite set, and [H] a set of box dimension 0. (2) Corollary 2: localization at all energies for a potential at fixed coupling, in an explicit region of parameters that contains potentials which are neither close to 2λcos2πx nor in a regime of large coupling. (3) Corollary 3: for large coupling and any accelerations there are, for a.e. ω, no exceptional energies in the upper (lower) part of the spectrum, if the maximum (minimum) of v₀ is nondegenerate and is attained once in a period; for the comparison with [BK] see 1.2. (4) The method: comparison of the two particles at the crossings of the two classes of phases.  
L. Ge and S. Jitomirskaya, *Supercritical Anderson localization for Diophantine frequencies*, arXiv:2612.25132v1 (15 December 2026), Theorem 1.2, prove for one particle and Diophantine ω that every energy of the spectrum with L > 0 and acceleration κ₀, outside a set of Hausdorff dimension 0, is a generalized eigenvalue for exactly 2κ₀ phases modulo ωZ+Z. For acceleration one this contains the first part of Lemma 4.4 (a) here (no or exactly two phases for almost every energy of the set considered). The proof in Section 4 is independent of their paper; it is short, because only almost every energy of a set of large measure is considered, and it gives also the opposite signs of the two velocities, which are essential here. (In their paper this is contained in Lemma 5.2: there are κ₀ velocities of each sign.)

**11.3 What is not proved.** (a) Energies E ≠ E₀ in 𝔼(ω), when there is an e ∈ Σ₁(ω) with E−e ∈ Σ₂(ω) for which one of the accelerations is ≥ 2. Theorem S gives no information on them, and I do not know an example of such an exceptional energy. The place where acceleration one is used is Lemma 3.1: it gives (H3′), that is, only two classes of phases, and the equality L_i(e) = ℓ̃_i(e) on the spectrum near e_∞ with a holomorphic function ℓ̃_i. In fact the proof uses acceleration one only at one energy e_∞ = e_∞(E,ω) ∈ Σ₁(ω)∩(E−Σ₂(ω)), at which the relations accumulate. If the acceleration is ≥ 2 at e_∞, there are more classes, more than two of them can meet at the same energy, and two of them can have velocities of the same sign, so that their crossings need not be transversal; and near e_∞ the acceleration need not be constant on the spectrum. The last point seems to be the most serious one: if the energies at which the relations are found have a smaller acceleration than e_∞, then the function ℓ̃_i is holomorphic only on discs that shrink to e_∞ for A → ∞, and the last steps (Proposition 7.3 and Section 9), which compare holomorphic functions on a fixed disc, are not possible in this form. (b) Localization at the energy E₀ for the symmetric pairs. Special cases are proved in the notes [`NOTE-ALL-ENERGIES.md`](NOTE-ALL-ENERGIES.md) (v₁ = v₂ = 2λcos2πx) and [`NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md`](NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md) (acceleration one, with additional conditions on the gaps of the spectrum and on the symmetry of the potential), for interactions that decay exponentially in |n₁−n₂| and for almost every pair of phases. In general this is open. (c) As in [H], no lower bound for ε₀(ω,δ) is given, and the null sets of ω are not described.
