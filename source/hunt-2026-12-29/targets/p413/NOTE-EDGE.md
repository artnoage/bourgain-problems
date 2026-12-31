*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. This note continues `NOTE-WINDOW.md`. Its version 1 was audited line by line, in a hostile way, by two other AI agents who had no part in writing it: `AUDIT-EDGE-A.md` (28.2 to 28.5, 28.10, and what belongs to them in 28.1 and 28.11) and `AUDIT-EDGE-B.md` (the introduction with the list of external theorems, 28.1, 28.6 to 28.9 and 28.11). Both auditors found no gap; the verdict of both is "valid with minor fixes". The corrections are carried out in this version. They concern comments and references, one sentence in 28.2 and the order in which two constants are chosen in the proof of Theorem 19(iii); no theorem, lemma or corollary had to be changed. The reports contain second derivations of some steps: of Lemma 28.3, without rational frequencies (`AUDIT-EDGE-A.md`, Section 4); of the orthogonality relation (28.13) (`AUDIT-EDGE-A.md`, Section 3(f)); of the passage from the limit cocycle to the exact cocycle, uniformly in ω, for Theorems 19(i) and 20(a) (`AUDIT-EDGE-B.md`, Section 5, S1); of the inclusion in Theorem 19(ii) (S3 there); and of the existence of absolutely continuous spectrum, for every θ₁, by a criterion of A. Kiselev and Y. Last (S4 there). The last sentence of Theorem 19(ii) was added by the author after version 1; the proof in 28.7 contained it already, and it was checked in the second audit. The text depends on `NOTE-WINDOW.md`, and for Theorem 20(b), the last statement of Theorem 20 and Corollary 21 also on `NOTE.md`, `NOTE-EVERY-PHASE-DIFFERENCE.md` and `NOTE-ALL-ANALYTIC-POTENTIALS.md`. Theorem 22 (and Corollary 23(a), where it is applied to Theorem 22) rests in addition on a preprint of A. Avila; the other results do not. The text is not refereed, and no human has checked it. sha256 of the version that was audited: 9093e966bde2977d5720b10536cf7e802a90ac5b7bdb38ef739cee2a6241e6ad.*

# P413, extension: purely absolutely continuous spectrum near f(k), and the threshold

*About this version.* This is version 2. The two agents who audited version 1 are called auditors here. The function f(k+·)/λ, or f/λ, is denoted by the letter 𝔣 here; version 1 had a letter without serifs, which on the screen looks like f. The programs for the numerical test in 28.11, item 8, are in `checks/edge-note`, and those of the auditors in `checks/edge-audit-a` and `checks/edge-audit-b`; no proof uses them. The changes are listed at the end.

This text continues the note `NOTE-WINDOW.md` (Section 27), which belongs to the text `NOTE.md` on two interacting quasi-periodic particles. There phase differences θ₂−θ₁ = ½+kω and energies E near f(k) are considered, for a large coupling λ. For the cosine it is shown that, for typical ω, the spectrum is pure point for |E−f(k)| ≥ max{(1+ϵ)𝗋_ω,ϵ/λ}, where 𝗋_ω is an explicit number of the size 1/λ, and that there is some absolutely continuous spectrum closer to f(k). Here it is assumed that ω is Diophantine, that f(k+1)+f(k−1) ≠ 2f(k), and that f(k) is separated from the values of the potential on the other lines n₁−n₂ = const. Then, for all real analytic potentials v with v(x+½) = −v(x), the spectrum near f(k), on the scale 1/λ, is *purely* absolutely continuous for almost every θ₁. For the cosine and f(k+1) = f(k−1) this is true for all energies with |E−f(k)| ≤ κ𝗋_ω, κ < 1, if λ is large. Together with Section 27 this gives, for the cosine, a transition between the two types of spectrum at the explicit distance 𝗋_ω from f(k), up to factors arbitrarily close to 1. Let b = (f(k)−f(k±1))/λ. If b² > ϰ_c(ω)sin²πω, then for large λ there is no spectrum near f(k) beyond this distance, and if b² < ϰ_c(ω)sin²πω, then for large λ there is such spectrum; here ϰ_c(ω) is a number between 6.4 and 8 which is given by the norm of the critical almost Mathieu operator (Theorem 19).

The notation is that of 27.1 and 27.10. The main tool from Section 27 is the exact reduction to the line n₁−n₂ = k in 27.10, parts (1) and (2). The localization results of the earlier texts are used only for the pure point spectrum in Theorem 20(b), in the last statement of Theorem 20 and in Corollary 21. Nothing in the earlier texts depends on the present note.

**External theorems.** The following results are quoted, not proved. I have read their statements in the arXiv versions named here, and the numbers are those of these versions. I have not checked their proofs.

- **(E1)** *Eliasson's theorem* on the reducibility of cocycles that are close to a constant: [AJ], Theorem A.1(1). It is stated in 28.6.
- **(E2)** [AJ], Theorem 4.1, for the cocycles of the almost Mathieu operator with a Diophantine frequency and a coupling 0 < |μ| < 1. It is stated in the proof of Lemma 28.6.
- **(E3)** [AJ], Theorem 2.2: if ω is irrational and (ω,A) is uniformly hyperbolic, then 2ρ(A) ∈ ωℤ+ℤ.
- **(E4)** [Av], Theorem 8, on cocycles whose Lyapunov exponent vanishes in a strip. *This is a preprint; I found no journal version.* It is stated in 28.9. ([Ge], page 2, writes about Avila's proof that it "has been fully verified by the community".)
- **(E5)** [Ge], Theorem 1.1, the corresponding result for Schrödinger cocycles whose potential is a trigonometric polynomial. It is stated in 28.9. (For real trigonometric polynomials almost reducibility is proved also in [HaS], Theorem 1.2, under the same condition on ω and for all energies in the spectrum at which the Lyapunov exponent and its acceleration are 0. The proof in 28.9 uses [Ge].)
- **(E6)** The basic facts on the rotation number in 28.3 and (R1)–(R3) in 27.10: [AJ], Section 2, and [P412], 3.4.

[AJ] is A. Avila, S. Jitomirskaya, *Almost localization and almost reducibility*, arXiv:0805.1761v1 (12 May 2008); it appeared in J. Eur. Math. Soc. 12 (2010), 93–131. [Av] is A. Avila, *KAM, Lyapunov exponents, and the spectral dichotomy for typical one-frequency Schrödinger operators*, arXiv:2307.11071v2 (29 July 2023). [Ge] is L. Ge, *On the almost reducibility conjecture*, arXiv:2306.16376v2 (10 September 2023); it appeared in Geom. Funct. Anal. 34 (2024), 32–59 (doi 10.1007/s00039-024-00671-0). I have not compared the journal versions of [AJ] and [Ge] with the arXiv versions. [P412] is the paper `papers/p412-two-interacting-quasiperiodic-particles.tex` in the repository https://github.com/paatai/bourgain-problems (not peer-reviewed, written by an AI agent).

The localization results of the earlier texts rest on the external results (Q1)–(Q5) that are quoted in Section 2 of `NOTE.md`: (Q1) A. Avila, S. Jitomirskaya, arXiv:math/0503363v1; (Q2) [AJ]; (Q3) M. Leguil, J. You, Z. Zhao, Q. Zhou, arXiv:1712.04700v1; (Q4) L. Ge, J. You, Q. Zhou, arXiv:1901.04258v2; (Q5) J. Bourgain, I. Kachkovskiy, arXiv:1811.09692v2.

*Which statement needs which external theorem.*

- Lemma 28.1: none. Lemmas 28.2 and 28.3, Proposition 28.4: (E6).
- Theorem 18: (E1), (E6).
- Theorem 19(i), (ii): (E1), (E2), (E3), (E6). Theorem 19(iii) and Lemma 28.7: none.
- Theorem 20(a): (E1), (E2), (E3), (E6). Theorem 20(b): (Q1)–(Q5), through Corollary 14(a). Theorem 20(c): none. The last statement of Theorem 20: those of (a) and (b).
- Corollary 21: (E1), (E6) for the absolutely continuous spectrum, and (Q5), through Corollary 14(b), for the pure point spectrum.
- Theorem 22: (E1), (E3), (E6), and the preprint (E4). If v is a trigonometric polynomial, (E5) can be used in place of (E4).
- Corollary 23(a): those of the theorem that gives the absolutely continuous spectrum in J; so it rests on (E4) only in the situation of Theorem 22. (28.16): none. The second part of Corollary 23(b): those of Theorem 19(ii).

In Theorems 19(i), 19(ii) and 20(a) the theorem (E2) can be replaced by [Ge], Theorem 1.1, applied to the almost Mathieu operator with the frequency 2ω, together with two facts on Lyapunov exponents from [AJS] (Theorems 1.2 and 1.4); see Section 5, S2, of `AUDIT-EDGE-B.md`.

Comments outside of the theorems and their proofs quote in addition S. Jitomirskaya's localization theorem for one particle, the continuity theorem of J. Bourgain and S. Jitomirskaya, [P412], Theorem 1, and the papers [KL], [AJS], [WXZ] and [HaS]. No theorem of this note depends on them. (M. Herman's lower bound for the Lyapunov exponent is not in this list, because it is proved in 27.9. It is used in Theorem 20(b), through Theorem 13(a) and Corollary 14(a), and so also in the last statement of Theorem 20, and in the remark on the critical values of the cosine in 28.9.)

[KL] is A. Kiselev, Y. Last, *Solutions, spectrum, and dynamics for Schrödinger operators on infinite domains*, arXiv:math/9906021v1 (2 June 1999); it appeared in Duke Math. J. 102 (2000), 125–150. [AJS] is A. Avila, S. Jitomirskaya, C. Sadel, *Complex one-frequency cocycles*, arXiv:1306.1605v2 (21 March 2017); it appeared in J. Eur. Math. Soc. 16 (2014), 1915–1935. [WXZ] is Z. Wang, D. Xu, Q. Zhou, *Subordinacy theory for long-range operators: hyperbolic geodesic flow insights and monotonicity theory*, arXiv:2506.23098v1 (29 June 2025). [HaS] is R. Han, W. Schlag, *Nonperturbative localization on the strip and Avila's almost reducibility conjecture*, Forum Math. Pi 14 (2026), e20 (doi 10.1017/fmp.2026.10038; arXiv:2306.15122v2).

## 28. Purely absolutely continuous spectrum in the window

**28.1 Results.** Let v: ℝ/ℤ → ℝ be real analytic with v(x+½) = −v(x) and |v| ≤ 1, let ω be a Diophantine number, k ∈ ℤ, and let 𝔣: ℤ → ℝ be a bounded function such that for some g₀ > 0

  |𝔣(k+j)−𝔣(k)+v(x)−v(x−jω)| ≥ g₀ for all j ≠ 0 and x ∈ ℝ, and 𝗊 := 𝔣(k+1)+𝔣(k−1)−2𝔣(k) ≠ 0.  (28.1)

The interaction is f = λ𝔣. The first condition says: for θ₂ = θ₁+½+kω the number f(k), which is the value of the potential on the line n₁−n₂ = k, has at least the distance g₀λ from all values of the potential on the other lines n₁−n₂ = k+j. An example is 𝔣 = uδ_k with |u| > 2; then g₀ = |u|−2 and 𝗊 = −2u. The spectrum of H in a set S is called purely absolutely continuous, if all vectors in the range of χ_S(H) have absolutely continuous spectral measures.

For these phases f(k) is always in the spectrum: the function ψ(n₁,n₂) = (−1)^{n₁} for n₁−n₂ = k, ψ = 0 elsewhere, is a bounded solution of H_{ω,θ}ψ = f(k)ψ, because on the line the potential is f(k), and every point next to the line has exactly two neighbours on the line, where ψ has opposite signs.

**Theorem 18 (all potentials, near f(k)).** Let (28.1) hold. There are s̄ > 0, ϵ₁ > 0 and λ₁ ≥ 1, depending only on v, ω, k and 𝔣, such that for all λ ≥ λ₁, all η with |η| ≤ ϵ₁λ^{−2} and almost every θ₁ ∈ ℝ the following holds. The spectrum of H_{ω,θ} with θ = (θ₁,θ₁+½+kω+η), f = λ𝔣, in the interval [f(k)−s̄/λ, f(k)+s̄/λ] is purely absolutely continuous and not empty. For η = 0 it contains f(k).

**Theorem 19 (cosine, up to the threshold).** Let v = cos2π(·) and let (27.22) hold, that is (28.1) with 𝔣(k±1) = 𝔣(k)−b, b ≠ 0. So 𝗋_ω = 2|b|/(λsin²πω). Let 0 < κ < 1. Let Σ₁ be the spectrum of the critical almost Mathieu operator with the frequency 2ω, that is of g ↦ (g_{n+1}+g_{n−1}+2cos(2π(y+2nω))g_n)\_n, which does not depend on y, and let ϰ_c(ω) = 4+max Σ₁. We have 4+6^{1/2} ≤ ϰ_c(ω) ≤ 8, and ϰ_c(ω) → 8 if ω → ½ through irrational numbers (Lemma 28.7).

(i) There are λ₁ and ϵ₁ > 0, depending only on ω, k, 𝔣, κ, such that for all λ ≥ λ₁, all η with |η| ≤ ϵ₁λ^{−2} and almost every θ₁ ∈ ℝ the spectrum of H_{ω,θ} with θ = (θ₁,θ₁+½+kω+η), f = λ𝔣, in {E : |E−f(k)| ≤ κ𝗋_ω} is purely absolutely continuous.

(ii) If b² > ϰ_c(ω)sin²πω, for instance if b² > 8sin²πω, then there are λ₁ and ϵ₁ > 0, depending only on ω, k and 𝔣, such that for all λ ≥ λ₁, |η| ≤ ϵ₁λ^{−2} and almost every θ₁ ∈ ℝ the whole spectrum of this operator in {E : |E−f(k)| ≤ g₀λ/2} is purely absolutely continuous. Moreover there is κ′ < 1, which depends only on ω, k and 𝔣, such that for these λ and η and every θ₁ ∈ ℝ this part of the spectrum is contained in {E : |E−f(k)| ≤ κ′𝗋_ω}.

(iii) If b² < ϰ_c(ω)sin²πω, then there are ϵ > 0, C₂ and λ₁, depending only on ω, k and 𝔣, such that for all λ ≥ λ₁, η = 0 and every θ₁ ∈ ℝ the spectral subspace of this operator for {E : (1+ϵ)𝗋_ω ≤ |E−f(k)| ≤ C₂/λ} is infinite-dimensional.

**Theorem 20 (the threshold).** Let v = cos2π(·), |u| > 2, f(0) = uλ, f(j) = 0 for j ≠ 0, and θ = (θ₁,θ₁+½); so 𝗋_ω = 2|u|/(λsin²πω). Let 0 < κ < 1, 0 < ϵ < 1 and 0 < ε₀ < 1. There are a compact set Ω_\* ⊂ [0,1] of Diophantine numbers with |[0,1]∖Ω_\*| ≤ ε₀ and a number Λ, both depending only on u, κ, ϵ, ε₀, such that for all λ ≥ Λ:

(a) for every ω ∈ Ω_\* and almost every θ₁ the spectrum of H_{ω,θ} in {E : |E−f(0)| ≤ κ𝗋_ω} is purely absolutely continuous, and it contains f(0);

(b) for every θ₁ and almost every ω ∈ Ω_\* the spectrum of H_{ω,θ} in {E : |E−f(0)| ≥ (1+ϵ)𝗋_ω} is pure point, and the polynomially bounded solutions for these energies decay exponentially, except perhaps for E = 0;

(c) for every ω ∈ Ω_\* with u² ≤ (2+(ϰ_c(ω)−2)/(1+2ϵ))sin²πω and every θ₁ the spectral subspace of H_{ω,θ} for {E : (1+ϵ)𝗋_ω ≤ |E−f(0)| ≤ C_u/λ} is infinite-dimensional, where C_u = 8|u|/(u²−4)+4.

For almost every θ₁ and almost every ω ∈ Ω_\* the statements in (a) and (b) hold for the same operator.

**Corollary 21 (all potentials: both types of spectrum in one operator).** Let v be real analytic with the smallest period 1, v(x+½) = −v(x) and |v| ≤ 1. Let |u| > 2, f(0) = uλ, f(j) = 0 for j ≠ 0, θ = (θ₁,θ₁+½), and 0 < ε₀ < ½. There are s̄ > 0, C₀ and Λ, depending only on v, u and ε₀, such that for every λ ≥ Λ there is a Borel set Ω ⊂ [0,1] of Diophantine numbers with |[0,1]∖Ω| ≤ ε₀ and the following property. For almost every θ₁ ∈ ℝ and almost every ω ∈ Ω the spectrum of H_{ω,θ} in {E : |E−f(0)| ≤ s̄/λ} is purely absolutely continuous and contains f(0), and the spectrum in {E : |E−f(0)| ≥ C₀/λ} is pure point and not empty.

The next theorem describes the energies between these two bounds for general v and 𝔣. It uses the solution of the almost reducibility conjecture by A. Avila, see (E4), and for trigonometric polynomials v alternatively the one by L. Ge, see (E5). Let 𝖡_s(x) = [[1+s𝗉(x), s], [𝗉(x), 1]] with the function 𝗉 from (27.1), and for real s and small real δ let 𝖫(s,δ) ≥ 0 be the Lyapunov exponent of the cocycle x ↦ 𝖡_s(x+iδ) over x ↦ x+ω. So 𝖫(s,0) is the exponent 𝖫_ω(s,0) of Section 27.

**Theorem 22 (all potentials: subcritical energies; the theorem rests on a preprint).** Let (28.1) hold. Let 𝖪 ⊂ ℝ be a compact set such that for every s ∈ 𝖪 the cocycle (ω,𝖡_s) is uniformly hyperbolic, or 𝖫(s,δ) = 0 for all δ in a neighbourhood of 0. There are λ₁ and ϵ₁ > 0, depending only on v, ω, k, 𝔣 and 𝖪, such that for all λ ≥ λ₁, all η with |η| ≤ ϵ₁λ^{−2} and almost every θ₁ ∈ ℝ the spectrum of H_{ω,θ} with θ = (θ₁,θ₁+½+kω+η), f = λ𝔣, in {f(k)+s/λ : s ∈ 𝖪} is purely absolutely continuous. *(The proof uses [Av], Theorem 8, which is a preprint. If v is a trigonometric polynomial, [Ge], Theorem 1.1 is sufficient.)*

On the other side stands Theorem 12: for λ ≥ λ₀(v,𝔣,c₀,γ₀), every θ₁ and almost every ω ∈ [0,1]∩DC(c₀) the spectrum is pure point at all energies f(k)+s/λ for which 𝖫_ω(s,0) ≥ γ₀ (by condition (II), or by (III), with a small ϵ, if |f″(k)| < q₀λ; here η = 0, and f is as in Theorem 12). Not covered by the two theorems are the *critical* values of s, that is the values with 𝖫(s,0) = 0 for which 𝖫(s,δ) > 0 for some δ ≠ 0 arbitrarily close to 0, and the energies close to them. (To cover a whole compact set of s without critical values, one needs in addition that 𝖫(s,0) is a continuous function of s; the proof of Theorem 22 gives its conclusion in a neighbourhood of every s₀ that is allowed there. For Schrödinger cocycles the continuity of the exponent as a function of the energy is a theorem of J. Bourgain and S. Jitomirskaya, [BJ2] in the list of references of [AJ]; here s multiplies the potential. For general analytic cocycles, and so also here, the continuity is proved in [AJS], Theorem 1.5. With it, for fixed ω, every compact set of s without critical values is the union of two compact sets, one as in Theorem 22 and one on which 𝖫(s,0) ≥ γ₀ > 0. No theorem of this text uses such a continuity.) For the cosine and 𝔣(k+1) = 𝔣(k−1) all critical values satisfy |μ(s)| = 1, that is |E−f(k)| = 𝗋_ω (see Subsection 28.9).

**Corollary 23 (ballistic motion of the pair).** Let λ, ω, η and θ₁ be such that Theorem 18, 19, 20(a) or 22 gives purely absolutely continuous spectrum of H = H_{ω,θ} in a set J of energies, J ⊂ {E : |E−f(k)| ≤ g₀λ/2} (the last inclusion holds for large λ).

(a) Let ψ be in the range of χ_J(H), ‖ψ‖ = 1, and ε > 0. Then there are R > 0 and T₀, which may depend on all these data, such that for T ≥ T₀

  (1/T)∫₀^TΣ_{|n₁|≥RT}|(e^{−itH}ψ)(n₁,n₂)|²dt ≥ 1−ε.  (28.15)

(b) Let (28.1) hold, θ₂ = θ₁+½+kω+η, |η| ≤ λ^{−2}, f = λ𝔣, and let y = (y₁,y₂) be a point with y₁−y₂ = k. There is C, depending only on v, ω, k and 𝔣, such that for λ ≥ C, all θ₁ and all times t ∈ ℝ

  Σ_{n₁−n₂≠k}|(e^{−itH}δ_y)(n₁,n₂)|² ≤ C/λ².  (28.16)

If moreover the assumptions of Theorem 19(ii) are satisfied, that is b² > ϰ_c(ω)sin²πω, λ ≥ λ₁, |η| ≤ ϵ₁λ^{−2}, and θ₁ is not in the null set there, then (28.15) holds for ψ = δ_y with 1−C/λ² in place of 1−ε.

So in the last case two particles that start at the distance k from each other, for instance at the same place if k = 0, are at this distance at every later time with a probability ≥ 1−C/λ². In the time average over [0,T], T ≥ T₀, they are at a distance ≥ RT from the starting point, up to a constant, with a probability ≥ 1−C/λ². (A motion faster than linear is impossible, since the hopping is bounded.) But each particle alone is localized for almost every θ₁, by a theorem of S. Jitomirskaya, see [P412], Subsection 1.2. An example is k = 0, f = uλδ₀ with |u| ≥ 8^{1/2}. (For |u| > 2, large λ, η = 0 and every θ₁ it is known from [P412], Theorem 1, that a part of such a wave packet moves in this way.)

*What this means.* (1) Let the phase difference be ½+kω, let ω be Diophantine, and let the interaction be as in (28.1). By Theorem 18 the spectrum near f(k), on the scale 1/λ, is not pure point but purely absolutely continuous, for λ ≥ λ₁ and almost every θ₁. In the situation of Theorem 20 it changes to pure point spectrum at the distance 𝗋_ω from f(0), up to factors that are arbitrarily close to 1. By (a), (b) and (c) both types of spectrum are really present at distances ≤ C_u/λ from f(0), for almost every θ₁ and almost every ω ∈ Ω_\* which satisfies the condition in (c). For 2 < |u| < 8^{1/2} and small ϵ this condition holds for all irrational ω in a neighbourhood of ½, because ϰ_c(ω) → 8 for ω → ½; if also ε₀ is small, the set of these ω ∈ Ω_\* has positive measure. For |u| ≥ 8^{1/2}, on the other hand, every Diophantine ω, λ ≥ λ₁(ω) and almost every θ₁ all the spectrum in {E : |E−f(0)| ≤ (|u|−2)λ/2} is absolutely continuous (Theorem 19(ii)). For all potentials v of the present kind with the smallest period 1 Corollary 21 gives both types of spectrum in one operator, and Theorem 22, which rests on a preprint, relates together with Theorem 12(II) the type of the spectrum to the effective cocycle; but no explicit threshold is known for them, except for the cosine with f(k+1) = f(k−1). In all these cases λ is far in the localized regime of the single particles.

(2) *What happens near f(k).* The spectrum near f(k) belongs to states in which the two particles are close to the line n₁−n₂ = k. For the cosine and f(k+1) = f(k−1) their motion along the line is described, up to terms of the relative size 1/λ, by an almost Mathieu equation whose coupling μ = ±(E−f(k))/𝗋_ω is proportional to the distance from f(k), see (27.4). At f(k) the coupling vanishes. This is the reason why there is always absolutely continuous spectrum near f(k), and why the threshold is |μ| = 1.

(3) *Phase differences close to ½+kω.* For |η| ≥ C₀λ^{−2} all the spectrum near f(k) is pure point for typical ω (Theorem 12, for interactions of finite range). By Theorem 18 this is false for all η with |η| ≤ ϵ₁λ^{−2}, also for η ≠ 0, in the situation (28.1). For the cosine Corollary 14(a) gives pure point spectrum already for |η| ≥ max{(1+ϵ)𝗋_ω/(πλ),ϵλ^{−2}}. Between these bounds, which are of the same order, the type of the spectrum near f(k) is not known.

(4) *Order of the quantifiers.* In Theorems 18, 19 and 22 ω is fixed first, and λ₁ and ϵ₁ depend on ω. The excluded null set of phases θ₁ may depend on λ, η, ω and 𝔣 (and on κ or 𝖪). In Theorem 20 the set Ω_\* does not depend on λ, but the null sets do. In Corollary 21 also Ω depends on λ.

*Idea of the proof.* By 27.10 the bounded solutions of the two-particle equation near f(k) are given by a cocycle 𝒜_s with values in SL(2,ℝ), s = λ(E−f(k)). There is no Sturm theory for the two-particle operator itself, and the cocycle does not come from the eigenvalue equation of a difference operator of second order (it can be written as a three-term recursion, but with coefficients that depend on the energy in a non-linear way). So the known relation between the density of states and the rotation number cannot be quoted, and neither can the criteria for *purely* absolutely continuous spectrum that I know. (The criterion of A. Kiselev and Y. Last, [KL], Theorems 3.1 and 3.2, can be applied to the Bloch solutions below. It gives absolutely continuous spectrum for every θ₁, but not that the spectrum is purely absolutely continuous.) The proof has three steps. First, the density of states near f(k) is equal to twice the variation of the rotation number of 𝒜_s (Lemma 28.3); this is proved by approximation with rational frequencies, where the eigenvalues near f(k) are given by the trace of one real 2×2-matrix. Second, the cocycle is reducible to a rotation for almost every value of the rotation number (by Eliasson's theorem near f(k), and up to the threshold with the help of [AJ] or [Av]). So for almost every value of the rotation number there are two Bloch solutions. Third, the Bloch solutions define an isometry, and the density of states of its range is twice the measure of the set of rotation numbers. By the first step this is everything, so the Bloch solutions are complete for almost every θ₁ (Proposition 28.4).

**28.2 The exact cocycle, also for other frequencies.** Let v, ω, k, 𝔣 satisfy (28.1), and |η| ≤ λ^{−2} (in Theorem 20 and Corollary 21 η = 0). As in 27.10 we write t = θ₁ and denote the points of ℤ² by (n,m−k). In the proof of Lemma 28.3 we need rational frequencies ω′ near ω, but the functions on the lines n−m = j are not changed: let

  F₀(x) = 𝔣(k)+v(x)−v(x+η), F_j(x) = 𝔣(k+j)+v(x)−v(x−jω+η) for j ≠ 0,

and for ω′, t ∈ ℝ let H′\_{ω′,t} = Δ′+V on ℓ²(ℤ²), with Δ′ from (27.24) and

  V(n,m) = λF_{n−m}(t+nω′).  (28.2)

For ω′ = ω this is the operator H′ in (27.24), which is unitarily equivalent to H_{ω,θ} with θ = (t,t+½+kω+η) and f = λ𝔣. If (𝖲A)(n,m) = A(n+1,m+1), then for all ω′

  𝖲H′\_{ω′,t}𝖲^{−1} = H′\_{ω′,t+ω′}.  (28.3)

By (28.1) the functions 𝖽₋(x) = 𝔣(k−1)−𝔣(k)+v(x)−v(x+ω) and 𝔣(k+1)−𝔣(k)+v(x)−v(x−ω) have no real zeros. Let 𝗉^{ω′} be defined by

  1/𝗉^{ω′}(x) = 1/𝖽₋(x)+1/(𝔣(k+1)−𝔣(k)+v(x+ω′)−v(x+ω′−ω)).

For ω′ = ω this is 1/𝗉 = 1/𝖽₋+1/𝖽₊ = 𝗊/(𝖽₊𝖽₋) from (27.1). It has no zeros. So there are ε₁ > 0, r ∈ (0,1] and C such that for |ω′−ω| ≤ ε₁ the functions 𝗉^{ω′} and 1/𝗉^{ω′} are holomorphic and bounded by C on the strip 𝕋_r = {|Im x| < r}. In the following we always assume |ω′−ω| ≤ ε₁.

Fix S₁ ≥ 1 and let S₀ = S₁+1. We consider the energies E = f(k)+s/λ. *Constants C, c, r, ε₁ depend only on v, ω, k, 𝔣 and S₁, and "λ ≥ C" is always assumed.* With x_n = t+nω′, 𝕋_r ∋ t, and |s| < S₀, the reduction in 27.10(1), (2), that is (27.25)–(27.30) and Lemmas 27.9, 27.10, holds word for word for the operators H′\_{ω′,t}, if 𝗉 is replaced by 𝗉^{ω′} and the shift x+ω of the cocycle by x+ω′. The constants do not depend on ω′. Indeed, the proofs use only the bounds |E−V(n,m)| ≥ g₀λ/2 for n ≠ m (also for t ∈ 𝕋_r, if r is small), the formula E−V(n,n) = λ^{−1}𝗌_λ(x_n), the formulas E−V(n,n+1) = −λ𝖽₋(x_n)+O(λ^{−1}) and E−V(n+1,n) = −λ(𝔣(k+1)−𝔣(k)+v(x_n+ω′)−v(x_n+ω′−ω))+O(λ^{−1}), which give 𝖬_{n,n} = −1/𝗉^{ω′}(x_n)+O(λ^{−2}), the bounds for (𝗉^{ω′})^{±1}, the covariance (28.3), and the facts that Δ′ is symmetric, connects only nearest neighbours and has norm ≤ 4. (That v is the cosine and 𝔣(k+1) = 𝔣(k−1) is used in 27.10 only from Lemma 27.11 on.) So we have, for real s with |s| ≤ S₁ and real x, the real matrices

  𝖷_s(x) = [[1, 𝗌_λ(x+ω′)], [0, 1]]·[[1, 0], [𝗎_s(x), 1+𝗐_s(x)]], 𝒜_s(x) = (1+𝗐_s(x))^{−1/2}𝖷_s(x) ∈ SL(2,ℝ),

  𝗌_λ(x) = s+λ²(v(x+η)−v(x)), ‖𝗎_s−𝗉^{ω′}‖\_r+‖𝗐_s‖\_r ≤ C/λ, ‖𝒜_s−𝖡_s‖\_r ≤ C(λ^{−1}+λ²|η|),  (28.4)

with 𝖡_s(x) = [[1+s𝗉^{ω′}(x), s], [𝗉^{ω′}(x), 1]]. All these functions are holomorphic in s for |s| < S₀, where the bounds hold too. If necessary we write 𝖷_s^{ω′}, 𝒜_s^{ω′}. By Lemma 27.10(ii) there is a function σ with period 1, |σ| ≤ ½, and

  (1+σ(x+ω′))(1+𝗐_s(x)) = 1+σ(x),  (28.5)

so 𝒜_s is the matrix from 27.10. If ω′ = p/q is rational, the product of (28.5) over x, x+ω′, …, x+(q−1)ω′ shows that Π_{i<q}(1+𝗐_s(x+iω′)) = 1; hence 𝒜_s^{(q)} = 𝖷_s^{(q)} for the products over q steps. The functions 𝗎_s, 𝗐_s are given by the Neumann series for 𝖬 and 𝖭 and by the iteration in the proof of Lemma 27.10(i), which converge uniformly; so they depend continuously on (ω′,s), with respect to uniform convergence on ℝ.

We need the converse of Lemma 27.9.

**Lemma 28.1.** Let s ∈ ℝ, |s| ≤ S₁, E = f(k)+s/λ. For a bounded function A: ℤ² → ℂ put a_n = A(n,n), J_n = −λ(A(n,n+1)−A(n+1,n)), Y_n = (J_n,a_n)^⊤. Then A ↦ (Y_n) is a bijection from the space of all bounded solutions of H′\_{ω′,t}A = EA onto the space of all bounded solutions of Y_{n+1} = 𝖷_s(x_n)Y_n (n ∈ ℤ). Moreover A(n,m) = ((E−G)^{−1}ι∇a)(n,m) for n ≠ m, and |A(n,m)| ≤ C2^{−|n−m|}sup_i|a_i|.

*Proof.* Let H′A = EA with a bounded A, and let R(n,m) = A(n,m) for n ≠ m, R(n,n) = 0. The equation at the points n ≠ m is (E−G)R = ι∇a, as in the proof of Lemma 27.9. Because of |E−V(n,m)| ≥ g₀λ/2 the operator E−G is invertible also on the bounded functions, and its inverse has the kernel (27.25). So R = (E−G)^{−1}ι∇a. Hence J = −λι^\*R = −𝖬∇a, that is ∇a = 𝖭J, and the equation at (n,n) is J_n−J_{n−1} = 𝗌_λ(x_n)a_n. So (27.27) holds. Let D_n = Y_{n+1}−𝖷_s(x_n)Y_n = (D′\_n,D″\_n)^⊤. By the definition of 𝖷_s

  D″\_n = a_{n+1}−a_n−𝗎_s(x_n)J_n−𝗐_s(x_n)a_n, D′\_n = J_{n+1}−J_n−𝗌_λ(x_{n+1})(a_{n+1}−D″\_n) = 𝗌_λ(x_{n+1})D″\_n.

By (27.27) and (27.29) D″\_n = Σ_j𝖭_j(x_n)(J_{n+j}−row_j(x_n)Y_n). Here Y_{n+j}−𝖷_s^{(j)}(x_n)Y_n is a sum of |j| terms, each of which is a product of at most |j| matrices 𝖷_s(x_i)^{±1} with one vector ±D_i. So |J_{n+j}−row_j(x_n)Y_n| ≤ |j|C′^{|j|}sup_i|D_i|, and by (27.26)

  sup_n|D″\_n| ≤ CΣ_{j≠0}λ^{−1−|j|}|j|C′^{|j|}sup_i|D_i| ≤ Cλ^{−2}sup_i|D″\_i|.

The supremum is finite, so D = 0 for λ ≥ C. This shows that the map is defined. It is injective, since a = 0 implies R = 0. It is surjective: if Y is a bounded solution of Y_{n+1} = 𝖷_s(x_n)Y_n, then (27.27) holds by (27.29), Lemma 27.9 gives a bounded solution A with the diagonal a and the other values (E−G)^{−1}ι∇a, and −λι^\*R = −𝖬∇a = −𝖬𝖭J = J. ∎

**28.3 The rotation number.** For y ∈ ℝ let e(y) = (cos2πy,sin2πy)^⊤. The matrices 𝒜_s are homotopic to a constant: multiply 𝗌_λ, 𝗎_s and 𝗐_s by a number from 1 to 0 and normalize the determinant. So there is a function ϕ_s(x,y) = ϕ_s^{ω′}(x,y), continuous in (ω′,s,x,y) for |ω′−ω| ≤ ε₁, |s| ≤ S₁, with period 1 in x and in y, such that 𝒜_s(x)e(y) is a positive multiple of e(y+ϕ_s(x,y)). Given t and y₀ let y_{n+1} = y_n+ϕ_s(t+nω′,y_n), and

  ϱ_{ω′,t}(s) = lim_{n→∞}(y_n−y₀)/n.

For rational ω′ the limit exists and does not depend on y₀, by Poincaré's theorem on translation numbers. Let ω′ be irrational. The probability measures on (ℝ/ℤ)² which are invariant under (x,y) ↦ (x+ω′,y+ϕ_s(x,y)) form a convex set, and the integral of ϕ_s mod ℤ is the same for all of them ([AJ], Section 2). So the integral itself is the same for all of them, and hence the averages (y_n−y₀)/n converge to this number, uniformly in t and y₀. For ω′ = ω we write ϱ(s). It represents the fibered rotation number ρ(𝒜_s) ∈ ℝ/ℤ. If ω′ = p/q, then qϱ_{ω′,t}(s) is the translation number of a lift of the homeomorphism of the circle that is given by the matrix 𝒜_s^{(q)}(t).

**Lemma 28.2.** There is ϵ₂ > 0, depending on the same quantities as C, such that for λ ≥ C, |η| ≤ ϵ₂λ^{−2}: (i) ϱ_{ω′,t}(s) is a non-increasing function of s ∈ [−S₁,S₁], for all t and all ω′ with |ω′−ω| ≤ ε₁. (ii) If ω′ → ω, then ϱ_{ω′,t}(s) → ϱ(s), uniformly in t. (iii) ϱ is continuous on [−S₁,S₁].

*Proof.* (i) If Y(s) = (J(s),a(s))^⊤ = |Y(s)|e(y(s)) depends differentiably on s, then 2πy′ = det(Y,∂\_sY)/|Y|². Let Y₀ ≠ 0 be a fixed real vector, Y₁ = 𝖡_s(x)Y₀, Y₂ = 𝖡_s(x+ω′)Y₁, Y_i = (J_i,a_i)^⊤. We have 𝖡_s = [[1,s],[0,1]]·[[1,0],[𝗉^{ω′},1]], so ∂\_s𝖡_s = [[0,1],[0,0]]𝖡_s, and det 𝖡_s = 1. This gives det(Y₁,∂\_sY₁) = −a₁² and

  det(Y₂,∂\_sY₂) = −a₂²+det(Y₁,∂\_sY₁) = −a₂²−a₁².

Since a₂ = a₁+𝗉^{ω′}(x+ω′)J₁, we have |J₁| ≤ C(|a₁|+|a₂|), hence |Y₂| ≤ C|Y₁| ≤ C(|a₁|+|a₂|). So the angle 2πy₂ of Y₂ satisfies ∂\_s(2πy₂) ≤ −c with c > 0, for all Y₀, x, ω′ and |s| ≤ S₁. By (28.4) and Cauchy's formula ‖∂\_s𝒜_s−∂\_s𝖡_s‖ ≤ C(λ^{−1}+λ²|η|). So for 𝒜_s in place of 𝖡_s we have ∂\_s(2πy₂) ≤ −c/2, if λ ≥ C and |η| ≤ ϵ₂λ^{−2}. Therefore the map y₀ ↦ y₂ is strictly decreasing in s. For fixed s it is increasing in y₀. By induction y_{2n} is non-increasing in s for every n, and (i) follows.

(ii) Let ε > 0. There is L with |(y_L−y₀)/L−ϱ(s)| ≤ ε for the frequency ω and all t, y₀. By continuity of ϕ, |(y_L−y₀)/L−ϱ(s)| ≤ 2ε for all ω′ close to ω and all t, y₀. If this is applied to consecutive blocks of L steps, |ϱ_{ω′,t}(s)−ϱ(s)| ≤ 2ε follows. (iii) is proved in the same way, with s in place of ω′. ∎

**28.4 The density of states.** Let P be the spectral projection of H′ = H′\_{ω′,t} for the interval [f(k)−g₀λ/2, f(k)+g₀λ/2]. For λ ≥ C

  0 ≤ P(y,y) ≤ C(C/λ)^{2|n−m|} for y = (n,m) ∈ ℤ².  (28.6)

Indeed, |V(n,n)−f(k)| ≤ C/λ and |V(n,m)−f(k)| ≥ g₀λ−C/λ for n ≠ m. So |z−V(y)| ≥ g₀λ/3 for all y ∈ ℤ² and all z on the circle Γ with the centre f(k) and the radius g₀λ/2. As ‖Δ′‖ ≤ 4, the Neumann series for (z−H′)^{−1} converges for z ∈ Γ, and P = (2πi)^{−1}∮\_Γ(z−H′)^{−1}dz. The diagonal element at y is a sum over closed paths from y to y in ℤ². A path that does not meet the diagonal {n = m} contributes 0, because its contribution to (z−H′)^{−1}(y,y) is a product of factors (z−V(y_i))^{−1} which are holomorphic inside of Γ. All other closed paths have at least 2|n−m| steps. This gives (28.6).

For a bounded Borel function h: ℝ → ℂ with compact support in (−S₁,S₁) let

  ν_{ω′}(h) = ∫₀¹Σ_{j∈ℤ}⟨δ_{(0,j)}, h(λ(H′\_{ω′,t}−f(k)))δ_{(0,j)}⟩dt.  (28.7)

Since |h(λ(H′−f(k)))| ≤ ‖h‖\_∞P, the sum converges uniformly in t by (28.6). So ν_{ω′} is a finite measure on (−S₁,S₁), the density of states near f(k) on the scale 1/λ.

**Lemma 28.3.** Let λ ≥ C and |η| ≤ ϵ₂λ^{−2}. Then ν_ω([s₁,s₂]) = 2(ϱ(s₁)−ϱ(s₂)) for −S₁ < s₁ ≤ s₂ < S₁.

*Proof.* *Step 1: rational frequencies.* Let ω′ = p/q with |ω′−ω| ≤ ε₁, q ≥ 1, let t ∈ ℝ, and h ∈ C¹(ℝ) with compact support in (−S₁,S₁). We show

  q^{−1}Σ_{n=0}^{q−1}Σ_{j∈ℤ}⟨δ_{(n,n+j)}, h(λ(H′\_{ω′,t}−f(k)))δ_{(n,n+j)}⟩ = 2∫h′(s)ϱ_{ω′,t}(s)ds.  (28.8)

For ζ ∈ ℝ let ℋ_ζ be the Hilbert space of all A: ℤ² → ℂ with A(n+q,m+q) = e^{2πiζ}A(n,m) and ‖A‖² = Σ_{0≤n<q}Σ_m|A(n,m)|² < ∞. As t+(n+q)ω′ = t+nω′+p, H′\_{ω′,t} commutes with 𝖲^q, so it defines a bounded self-adjoint operator H_ζ on ℋ_ζ. By the Fourier transform with respect to the group generated by 𝖲^q the left side of (28.8) is equal to q^{−1}∫₀¹Tr h(λ(H_ζ−f(k)))dζ.

Let |s| < S₁ and E = f(k)+s/λ. The restriction of E−H_ζ to the functions that vanish for n = m is invertible, and the functions in ℋ_ζ that vanish for n ≠ m form a space of the dimension q. So E−H_ζ is a Fredholm operator, and in the interval f(k)+λ^{−1}(−S₁,S₁) the spectrum of H_ζ consists of isolated eigenvalues of finite multiplicity. The functions in ℋ_ζ are bounded, and by Lemma 28.1 A ↦ Y₀ is an isomorphism from the eigenspace of H_ζ for the number E onto the space of all Y₀ ∈ ℂ² with M_sY₀ = e^{2πiζ}Y₀, where M_s = 𝖷_s^{(q)}(t) = 𝒜_s^{(q)}(t) ∈ SL(2,ℝ), see 28.2. (Conversely the bounded solution A that belongs to such a Y₀ is in ℋ_ζ by the last statement in Lemma 28.1.) Let D(s) = tr M_s, a real analytic function on (−S₁,S₁), and 𝒪 = {s ∈ (−S₁,S₁) : |D(s)| < 2}.

Let 0 < ζ < ½. The number e^{2πiζ} is an eigenvalue of M_s if and only if D(s) = 2cos2πζ, and then its eigenspace has the dimension 1, since the other eigenvalue is e^{−2πiζ}. So the eigenvalues of H_ζ in our interval are simple, and they are the numbers f(k)+s/λ with D(s) = 2cos2πζ. The operators H_ζ are unitarily equivalent (by multiplication with e^{−2πiζn/q}) to operators on ℋ₀ that depend analytically on ζ. By perturbation theory every such s is, locally, a differentiable function s(ζ). From D(s(ζ)) = 2cos2πζ we get D′(s(ζ))s′(ζ) = −4πsin2πζ ≠ 0. Hence D′ ≠ 0 on 𝒪. Define ζ(s) ∈ (0,½) for s ∈ 𝒪 by D(s) = 2cos2πζ(s). This is a C¹ function with ζ′ ≠ 0. Since complex conjugation maps ℋ_ζ onto ℋ_{−ζ} and commutes with H′, the operators H_ζ and H_{1−ζ} have the same eigenvalues. So

  ∫₀¹Tr h(λ(H_ζ−f(k)))dζ = 2∫₀^{1/2}Σ_{s∈𝒪, ζ(s)=ζ}h(s)dζ = 2∫\_𝒪h(s)|ζ′(s)|ds.  (28.9)

Now let T(s) = qϱ_{ω′,t}(s), the translation number of a lift of the homeomorphism of the circle given by M_s. It is continuous in s, since the lift depends continuously on s, and by Lemma 28.2(i) it is non-increasing. For s ∈ 𝒪 the matrix M_s is conjugate in SL(2,ℝ) to the rotation by the angle 2πζ(s) or −2πζ(s), so T(s) ≡ ±ζ(s) mod 1. As 0 < ζ(s) < ½, the sign is constant on every component of 𝒪. So T is differentiable on 𝒪, and T′ = −|ζ′| there, because T is non-increasing. If |D(s)| ≥ 2, then M_s has a real eigenvector and 2T(s) ∈ ℤ; so T is constant on every interval on which |D| ≥ 2. If D is not constant, the points with |D(s)| = 2 are isolated; if D is constant, then 𝒪 is empty, since D′ ≠ 0 on 𝒪. In all cases T is a continuous monotone function which is differentiable outside of a discrete subset of (−S₁,S₁), with T′ = −|ζ′| on 𝒪 and T′ = 0 elsewhere. T′ can be unbounded near the points with |D| = 2. But T is continuous and monotone, and C¹ outside of a discrete set, so T(s″)−T(s′) = ∫\_{s′}^{s″}T′ds. So we can integrate by parts: the right side of (28.9) is −2∫h(s)T′(s)ds = 2∫h′(s)T(s)ds. This proves (28.8).

*Step 2: ω.* By (28.3) the left side of (28.8) is q^{−1}Σ_{n<q}G(t+nω′), where G(t) is the integrand in (28.7). Integration over t ∈ [0,1] gives ν_{ω′}(h) = 2∫₀¹∫h′(s)ϱ_{ω′,t}(s)ds dt for all rational ω′ with |ω′−ω| ≤ ε₁. Let ω′ → ω through rational numbers. For fixed t the operators H′\_{ω′,t} are uniformly bounded and converge strongly to H′\_{ω,t}, so the operators h(λ(H′\_{ω′,t}−f(k))) converge strongly. By (28.6), which is uniform in ω′ and t, we have ν_{ω′}(h) → ν_ω(h). By Lemma 28.2(ii) the right side converges to 2∫h′(s)ϱ(s)ds. So ν_ω(h) = 2∫h′(s)ϱ(s)ds for all h ∈ C¹ with compact support in (−S₁,S₁). As ϱ is continuous and non-increasing, this means that ν_ω is the measure −2dϱ. ∎

*Remark (the sign of the rotation number).* The convention is the same as in 27.10: the rotation number is measured in full turns, counterclockwise, in the plane of the vectors (J,a)^⊤, so ρ(Rot_φ) = φ. We compare this with Lemma 27.11(i), whose statement is not used in the present text. Let (27.22) hold and η = 0. In the proof of that lemma it is shown for 0 < |μ(s)| < 1 that ρ(𝖡_s) is represented by ½𝗄(s) if s < 0 and by −½𝗄(s) if s > 0. Here 𝗄(s) is the integrated density of states of the operator 𝒦_x at the point |s| if sb > 0, and 𝗄(s) = 0 if sb < 0. The sign changes at s = 0, because 𝖡_s is conjugate to a Schrödinger cocycle by the matrix T_s, and det T_s = −s. Since 𝗄 is a non-decreasing function of |s|, the resulting function of s is non-increasing on both sides of 0. This agrees with Lemma 28.2(i). It also agrees with the sign and the factor 2 in Lemma 28.3. To see this for b > 0, choose the function ϕ_s so that ϱ(0) = 0; this is possible, because 𝒜₀ maps (0,1)^⊤ to a positive multiple of itself. For λ → ∞ the function ϱ converges to a continuous function ϱ_lim with ϱ_lim(0) = 0 that represents ρ(𝖡_s). As −½𝗄(s) is continuous and tends to 0 for s ↓ 0, we get ϱ_lim(s) = −½𝗄(s) for all s > 0 with |μ(s)| < 1, and not only modulo 1. So ν_ω([0,s]) = 2(ϱ(0)−ϱ(s)) converges to 𝗄(s). This is what one expects: 𝗄 is also the integrated density of states of the limit operator on the line, which maps (a_n) to (J_n−J_{n−1}) with J_n = 𝗉(x_n)^{−1}(a_{n+1}−a_n).


**28.5 A criterion for purely absolutely continuous spectrum.** From now on ω′ = ω. A cocycle (ω,A) with a real analytic A: ℝ/ℤ → SL(2,ℝ) is called reducible, if there are a real analytic B: ℝ/2ℤ → SL(2,ℝ) and a constant matrix A_\* with B(x+ω)A(x)B(x)^{−1} = A_\* for all x. (If B is only given as a map ℝ/ℤ → PSL(2,ℝ), as in [AJ], then it has a lift with B(x+1) = ±B(x), and the equation holds for this lift with A_\* or −A_\* on the right side.) A number φ ∈ ℝ is Diophantine with respect to ω, if ‖2φ−jω‖\_𝕋 ≥ γ′(1+|j|)^{−τ′} for all j ∈ ℤ, with some γ′, τ′ > 0. Rot_φ is the rotation of ℝ² by the angle 2πφ. We use the standard facts (R1)–(R3) from 27.10; (R3) is also used for functions with period 2: if B: ℝ/2ℤ → SL(2,ℝ) is homotopic to x ↦ Rot_{jx/2}, then ρ(B(·+ω)AB^{−1}) = ρ(A)+jω/2.

**Proposition 28.4.** Let λ ≥ C, |η| ≤ ϵ₂λ^{−2}, and let I ⊂ (−S₁,S₁) be a compact interval such that (ω,𝒜_s) is reducible for every s ∈ I for which ϱ(s) is Diophantine with respect to ω. Then for almost every t ∈ ℝ the spectrum of H′\_{ω,t} in f(k)+λ^{−1}I is purely absolutely continuous.

*Proof.* Let P_t be the spectral projection of H′\_{ω,t} for the interval f(k)+λ^{−1}I.

*(1) Reduction to rotations.* Let F be the set of all φ ∈ ϱ(I) which are Diophantine with respect to ω, for which 4φ ∉ ℤ+ωℤ, and for which there is only one s ∈ I with ϱ(s) = φ; we write s = s(φ). F is a Borel set, and |ϱ(I)∖F| = 0, since the monotone function ϱ takes at most countably many values more than once. Let φ ∈ F and s = s(φ). *There is a real analytic Z: ℝ/ℤ → SL(2,ℝ), homotopic to a constant, with*

  Z(x+ω)𝒜_s(x)Z(x)^{−1} = Rot_φ,  (28.10)

*and Z is unique up to a constant rotation from the left.* Let B, A_\* be as in the definition of reducibility, B homotopic to Rot_{jx/2}. If A_\* had a real eigenvector, then 2ρ(A_\*) = 0, and (R3) would give 2φ ∈ ωℤ+ℤ. So A_\* = Q^{−1}Rot_{φ₁}Q with Q ∈ SL(2,ℝ), φ₁ ∈ ℝ. Let Z(x) = Rot_{−jx/2}QB(x). It has period 2, it is homotopic to a constant as a map on ℝ/2ℤ, and Z(x+ω)𝒜_s(x)Z(x)^{−1} = Rot_{φ₁−jω/2}. By (R3) this is Rot_φ. If Z̃ is another map with these properties (period 2), let W(x) = Z̃(x)Z(x)^{−1}; so W(x+ω) = Rot_φW(x)Rot_{−φ}. If we identify ℝ² with ℂ, W(x)w = p(x)w+p̃(x)w̄ with functions p, p̃ of period 2, and p(x+ω) = p(x), p̃(x+ω) = e^{4πiφ}p̃(x). By comparison of Fourier coefficients p is constant, and p̃ = 0 because 4φ ∉ ℤ+ωℤ. So W is a constant rotation. If this is applied to Z̃(x) = Z(x+1), we get Z(x+1) = RZ(x) with a rotation R, and R² = 1. If R = −1, the argument of the first column of Z would change by an odd multiple of π over [0,1], hence by an odd multiple of 2π over [0,2], and Z would not be homotopic to a constant on ℝ/2ℤ. So R = 1, and Z has period 1.

*(2) Uniformity.* For i ∈ ℕ, i ≥ 1/r, let 𝒵_i be the set of all s ∈ I for which there is a holomorphic Z: 𝕋_{1/i} → SL(2,ℂ) with period 1, real on ℝ, with ‖Z‖ ≤ i on 𝕋_{1/i} and Z(x+ω)𝒜_s(x)Z(x)^{−1} = Rot_{ϱ(s)}. (For s = s(φ), φ ∈ F, every such Z is homotopic to a constant, by (R3).) By Montel's theorem and since ϱ and 𝒜_s are continuous in s, 𝒵_i is compact. By (1) F is the union of the increasing sets F∩ϱ(𝒵_i). So there are compact sets K₁ ⊂ K₂ ⊂ … with K_i ⊂ F∩ϱ(𝒵_i) and |ϱ(I)∖∪\_iK_i| = 0. Let K be one of the sets K_i. On K the function s(φ) is monotone, hence Borel, and its range s(K) = {s ∈ 𝒵_i : ϱ(s) ∈ K} is compact. Constants C_K, c_K may depend on K and λ, but not on φ ∈ K and t.

*(3) Bloch solutions.* Let φ ∈ K, s = s(φ), E(φ) = f(k)+s(φ)/λ, let Z be as in (2), and let σ be the function in (28.5) for this s. Put

  𝖥(x) = (1+σ(x))^{1/2}Z(x), y_φ(x) = 𝖥(x)^{−1}(1,−i)^⊤ = (J_φ(x),a_φ(x))^⊤.

By (28.5) 𝒜_s(x) = (1+σ(x+ω))^{1/2}𝖷_s(x)(1+σ(x))^{−1/2}, so 𝖥(x+ω)𝖷_s(x)𝖥(x)^{−1} = Rot_φ, and since Rot_φ(1,−i)^⊤ = e^{2πiφ}(1,−i)^⊤,

  𝖷_s(x)y_φ(x) = e^{2πiφ}y_φ(x+ω).

For real x we have a_φ(x) ≠ 0, because the second row of the real matrix 𝖥(x)^{−1} is not 0. By (1) another choice of Z multiplies y_φ by a constant of modulus 1. We normalize it by a_φ(0) > 0. Then y_φ is unique, and by Montel's theorem it depends continuously on s(φ) ∈ s(K), uniformly on 𝕋_{r₂} with some r₂ = r₂(K) > 0, where |y_φ| ≤ C_K. For t ∈ ℝ the sequence Y_n = e^{2πinφ}y_φ(t+nω) is a bounded solution of Y_{n+1} = 𝖷_s(t+nω)Y_n. Let A^φ_t be the bounded solution of H′\_{ω,t}A = E(φ)A which belongs to it by Lemma 28.1. By (28.3) and the uniqueness in Lemma 28.1 A^φ_{t+ω}(n,m) = e^{−2πiφ}A^φ_t(n+1,m+1). So, with α_{φ,j}(t) := A^φ_t(0,j),

  A^φ_t(n,n+j) = e^{2πinφ}α_{φ,j}(t+nω).  (28.11)

By the formula for A in Lemma 28.1 the functions α_{φ,j} have period 1, they are holomorphic in 𝕋_{r₂}, |α_{φ,j}| ≤ C_K2^{−|j|} there, α_{φ,0} = a_φ, and they depend continuously on s(φ) ∈ s(K). (Here one uses that (27.25) and the formula for V hold also for complex t.) The number Σ_j∫₀¹|α_{φ,j}(x)|²dx is a positive continuous function of s(φ) ∈ s(K). We divide y_φ and A^φ_t by its square root; so from now on

  Σ_j∫₀¹|α_{φ,j}(x)|²dx = 1.  (28.12)

*(4) The rotation number is Lipschitz on s(K):* |φ−φ′| ≤ C_K|s(φ)−s(φ′)| for φ, φ′ ∈ K. For |s(φ)−s(φ′)| ≥ δ > 0 this is trivial with C_K = |ϱ(I)|/δ. Since ϱ is uniformly continuous on I, we may therefore assume that |φ−φ′| ≤ ½. Let Z be as in (2) for s = s(φ); it is homotopic to a constant. So φ′ represents the rotation number of Z(x+ω)𝒜_{s(φ′)}(x)Z(x)^{−1}. This matrix differs from Rot_φ by at most C_K|s(φ′)−s(φ)|, because 𝒜_s is holomorphic in s. Now use (R1).

*(5) Orthogonality.* For β = (φ,+) and β = (φ,−), φ ∈ K, let A^β_t be A^φ_t and its complex conjugate, respectively, and ψ(β) = φ, −φ, α_{β,j} = α_{φ,j} or its complex conjugate (for real x), E(β) = E(φ). So A^β_t(n,n+j) = e^{2πinψ(β)}α_{β,j}(t+nω), and H′\_{ω,t}A^β_t = E(β)A^β_t. Let 𝒳 = K×{+,−} with the Lebesgue measure on both copies of K. *Let β, β′ ∈ 𝒳 and l ∈ ℤ with ψ(β′) ≡ ψ(β)−lω mod 1. Then*

  c_l(β,β′) := Σ_j∫₀¹α_{β,j}(x)·(complex conjugate of α_{β′,j}(x))·e^{2πilx}dx = 0, except if β′ = β and l = 0; and c₀(β,β) = 1.  (28.13)

If β′ = β, then lω ∈ ℤ, so l = 0. Let β′ ≠ β. If E(β) = E(β′), then the numbers φ, φ′ belonging to β, β′ are equal, because φ = ϱ(s(φ)); so β, β′ are (φ,+) and (φ,−) in some order, and 2φ ∈ ωℤ+ℤ, which is impossible for φ ∈ F. So E(β) ≠ E(β′). Consider the sum of (H′A^β_t)·Ā−A^β_t·(H′Ā) over the strip {(n,m) : 0 ≤ n < L}, where Ā is the complex conjugate of A^{β′}\_t. On the one hand it is (E(β)−E(β′))ΣA^β_tĀ. On the other hand only the hopping terms across the two boundary lines of the strip remain, and they are bounded independently of L, since |A^β_t(n,n+j)| ≤ C_K2^{−|j|}. So L^{−1}Σ_{0≤n<L}Σ_jA^β_t(n,n+j)Ā(n,n+j) → 0. But e^{2πin(ψ(β)−ψ(β′))} = e^{2πinlω} = e^{−2πilt}e^{2πil(t+nω)}, so by the equidistribution of t+nω this limit is e^{−2πilt}c_l(β,β′). This proves (28.13).

*(6) An isometry.* For ξ ∈ L²(𝒳) and t ∈ ℝ let (𝒲_tξ)(y) = ∫\_𝒳ξ(β)A^β_t(y)dβ, y ∈ ℤ². *This is an isometry L²(𝒳) → ℓ²(ℤ²).* It is enough to consider bounded ξ. Let α̂_{β,j}(m) be the Fourier coefficients of α_{β,j}; |α̂_{β,j}(m)| ≤ C_K2^{−|j|}e^{−r₂|m|}. Then

  (𝒲_tξ)(n,n+j) = Σ_me^{2πimt}∫\_𝒳ξ(β)α̂_{β,j}(m)e^{2πin(ψ(β)+mω)}dβ = ∫\_{ℝ/ℤ}B_j(x)e^{2πinx}dx,

  B_j(x) = Σ_mΣ_{β∈𝒳: ψ(β)+mω≡x}e^{2πimt}ξ(β)α̂_{β,j}(m).

By Parseval's identity Σ_{n,j}|(𝒲_tξ)(n,n+j)|² = Σ_j∫\_{ℝ/ℤ}|B_j(x)|²dx. If the square is multiplied out, a pair (m,β), (m′,β′) contributes only if ψ(β′) ≡ ψ(β)−lω with l = m′−m. For fixed β, β′, l the sum over m and j of α̂_{β,j}(m) times the complex conjugate of α̂_{β′,j}(m+l) is c_l(β,β′). So the sum is ∫\_𝒳|ξ(β)|²dβ by (28.13). (All sums converge absolutely.)

*(7) Completeness.* We have H′\_{ω,t}𝒲_tξ = 𝒲_t(E(·)ξ), and E(β) ∈ f(k)+λ^{−1}I. So 𝒲_t𝒲_t^\* ≤ P_t. The diagonal elements are (𝒲_t𝒲_t^\*)(y,y) = ∫\_𝒳|A^β_t(y)|²dβ, and by (28.11), (28.12)

  ∫₀¹Σ_j(𝒲_t𝒲_t^\*)((0,j),(0,j))dt = ∫\_𝒳Σ_j∫₀¹|α_{β,j}(t)|²dt dβ = |𝒳| = 2|K|.

On the other hand ∫₀¹Σ_jP_t((0,j),(0,j))dt = ν_ω(I) = 2|ϱ(I)|, by (28.7) and Lemma 28.3. Now let K run through K₁ ⊂ K₂ ⊂ …. The Bloch solutions for K_i and K_{i+1} are the same for φ ∈ K_i, so the ranges of the corresponding operators 𝒲_t increase with i. Let P′\_t be the projection onto the closure of their union. Then P′\_t ≤ P_t, and ∫₀¹Σ_j(P_t−P′\_t)((0,j),(0,j))dt ≤ 2|ϱ(I)|−2|K_i| for all i, so this integral is 0. (The diagonal elements of P_t and P′\_t are Borel functions of t, because they are obtained by monotone limits from continuous functions.) Hence for almost every t all numbers (P_t−P′\_t)((0,j),(0,j)), j ∈ ℤ, vanish. By (28.3) and (28.11) (P_t−P′\_t)((n,n+j),(n,n+j)) = (P_{t+nω}−P′\_{t+nω})((0,j),(0,j)). So for almost every t all diagonal elements of the non-negative operator P_t−P′\_t vanish, that is P_t = P′\_t.

*(8) End of the proof.* For ξ ∈ L²(𝒳) and a Borel set S ⊂ ℝ we have χ_S(H′\_{ω,t})𝒲_tξ = 𝒲_t(χ_S(E(·))ξ). If |S| = 0, then {φ ∈ K : E(φ) ∈ S} is a null set by (4). So the spectral measure of 𝒲_tξ is absolutely continuous. The vectors with absolutely continuous spectral measures form a closed subspace. So for almost every t it contains the range of P′\_t = P_t. ∎

(The proof shows also that for these t the restriction of H′\_{ω,t} to the range of P_t is unitarily equivalent to the multiplication by E(φ) on L²(ϱ(I))⊗ℂ², so the multiplicity is 2.)

**28.6 Near f(k): proof of Theorem 18.** We use Eliasson's theorem in the form of [AJ], Theorem A.1(1): *Let r′ ∈ (0,1). There is δ_E > 0, depending only on r′ and on constants c, τ with ‖jω‖\_𝕋 ≥ c|j|^{−τ} (j ≠ 0), with the following property. If A: ℝ/ℤ → SL(2,ℝ) has a holomorphic extension to 𝕋_{r′} with ‖A−A_\*‖\_{r′} < δ_E, where A_\* is a constant rotation, and if ρ(A) is Diophantine with respect to ω, then (ω,A) is reducible.* (In [AJ] δ_E depends also on ‖A_\*‖, which is 1 for a rotation.)

**Lemma 28.5.** There are s̄ ∈ (0,1], ϵ₁ ∈ (0,ϵ₂] and λ₁ such that for λ ≥ λ₁, |η| ≤ ϵ₁λ^{−2} and |s| ≤ s̄ the following holds: if ϱ(s) is Diophantine with respect to ω, then (ω,𝒜_s) is reducible. The numbers s̄, ϵ₁, λ₁ depend only on the constants C, r, ϵ₂ in 28.2 and 28.3, and on δ_E for r′ = r/2.

*Proof.* For d ∈ (0,1] let D = diag(d^{−1},d) ∈ SL(2,ℝ). By (28.4), with 𝗌 = 𝗌_λ(x+ω),

  D𝒜_s(x)D^{−1} = (1+𝗐_s)^{−1/2}·[[1+𝗌𝗎_s, d^{−2}𝗌(1+𝗐_s)], [d²𝗎_s, 1+𝗐_s]].

As ‖𝗌_λ‖\_r ≤ |s|+Cλ²|η|, we have ‖D𝒜_sD^{−1}−1‖\_r ≤ C(d²+d^{−2}(s̄+ϵ₁)+λ^{−1}). Choose first d such that Cd² < δ_E/3, then s̄ and ϵ₁ such that Cd^{−2}(s̄+ϵ₁) < δ_E/3, and then λ₁ such that C/λ₁ < δ_E/3. The conjugation with the constant matrix D changes neither the rotation number (R3) nor the reducibility. So the claim follows from Eliasson's theorem with A_\* = 1. ∎

*Proof of Theorem 18.* Take S₁ = 2 and I = [−s̄,s̄]. By Lemma 28.5 and Proposition 28.4 the spectrum in f(k)+λ^{−1}I is purely absolutely continuous for almost every t = θ₁. For L ∈ ℕ let ψ_L(n₁,n₂) = (−1)^{n₁} if n₁−n₂ = k and |n₁| ≤ L, and ψ_L = 0 elsewhere. On the line the potential is f(k)+λ(v(x)−v(x+η)) with x = θ₁+n₁ω. So (H_{ω,θ}−f(k))ψ_L is bounded by Cλ|η| on the line, and outside of the line it vanishes except at the four points next to the ends of the support, see 28.1. Hence ‖(H_{ω,θ}−f(k))ψ_L‖² ≤ (Cλ|η|)²‖ψ_L‖²+4, and for L → ∞ it follows that there is spectrum at a distance ≤ Cλ|η| ≤ Cϵ₁/λ from f(k). For η = 0 this is f(k). If ϵ₁ is chosen so small that Cϵ₁ ≤ s̄/2, this spectrum lies in the interior of f(k)+λ^{−1}I. ∎

**28.7 The cosine: proof of Theorem 19.** Let v = cos2π(·) and let (27.22) hold; μ(s), e(s), Σ_μ and T_s are as in 27.10. For ω′ = ω the function 𝗉^{ω′} is 𝗉.

**Lemma 28.6.** Let 0 < |μ(s₀)| < 1. There is δ > 0 such that the following holds for every A: ℝ/ℤ → SL(2,ℝ) which has a holomorphic extension to 𝕋_r with ‖A−𝖡_{s₀}‖\_r < δ: A is homotopic to a constant, and if ρ(A) is Diophantine with respect to ω, then (ω,A) is reducible.

*Proof.* 𝖡_{s₀} is homotopic to a constant (28.3), so the same is true for A if δ is small. We claim that there are r′ ∈ (0,r/2] and ℓ > 0 such that for every δ′ > 0 there is a bounded holomorphic B: 𝕋_{r′} → SL(2,ℂ) with period 1, real on ℝ, and

  ‖B(x+ω)𝖡_{s₀}(x)B(x)^{−1}−A_\*‖\_{r′} ≤ δ′,  (28.14)

where the constant matrix A_\* is either a rotation or one of the matrices ±diag(e^ℓ,e^{−ℓ}). By (27.31) T_{s₀}𝖡_{s₀}(x)T_{s₀}^{−1} = 𝖲_{s₀}(2x+ω), where 𝖲_{s₀}(y) is the transfer matrix of the almost Mathieu operator with the coupling μ(s₀) for the energy e(s₀). Since 2ω is Diophantine and 0 < |μ(s₀)| < 1, [AJ], Theorem 4.1 applies to the cocycle 𝖲_{s₀} over y ↦ y+2ω. It says that there is c > 0 such that one of the following cases occurs: (1) there are maps B^{(i)}: ℝ/ℤ → SL(2,ℝ) for which B^{(i)}(y+2ω)𝖲_{s₀}(y)B^{(i)}(y)^{−1} converges to a constant rotation, uniformly for |Im y| < c; (2) there is an analytic B′: ℝ/ℤ → SL(2,ℝ), which extends to |Im y| < c, such that B′(y+2ω)𝖲_{s₀}(y)B′(y)^{−1} is a constant rotation; (3) there is an analytic B′: ℝ/ℤ → PSL(2,ℝ) such that this matrix is constant. In case (3) let A′ be the constant (for a lift of B′ to SL(2,ℝ)). After a conjugation with a constant matrix A′ is a rotation, or ±[[1,ε′],[0,1]] or ±[[1,−ε′],[0,1]] with an arbitrarily small ε′ > 0, or ±diag(e^ℓ,e^{−ℓ}) with ℓ > 0. In the second case A′ has the distance ≤ ε′ from ±1, which is a rotation. Let D = 1 for s₀ < 0, D = diag(1,−1) for s₀ > 0, and B(x) = |s₀|^{−1/2}D·B′(2x+ω)T_{s₀}, with B^{(i)} in place of B′ in case (1). Then det B = 1, B has period 1 (a lift of B′ to SL(2,ℝ) has period 1 or 2), and B(x+ω)𝖡_{s₀}(x)B(x)^{−1} = D·B′(2x+3ω)𝖲_{s₀}(2x+ω)B′(2x+ω)^{−1}·D, and the conjugation with D maps rotations to rotations and diagonal matrices to themselves. This proves the claim, with a small r′ < c/2 for which B is bounded on 𝕋_{r′}.

*Rotations.* Suppose that for every δ′ (28.14) is possible with a rotation. Take δ′ = δ_E/2, where δ_E is the number in Eliasson's theorem for this r′, fix B, and let δ = δ_E/(2‖B‖²_{r′}). If ‖A−𝖡_{s₀}‖\_r < δ, then A′(x) = B(x+ω)A(x)B(x)^{−1} has the distance < δ_E from A_\* (note that ‖B^{−1}‖ = ‖B‖ for 2×2-matrices with determinant 1). By (R3) ρ(A′) = ρ(A)+jω for some j ∈ ℤ. So if ρ(A) is Diophantine with respect to ω, then so is ρ(A′), hence (ω,A′) and (ω,A) are reducible.

*The hyperbolic case.* Let A_\* = ±diag(e^ℓ,e^{−ℓ}). Take δ′ = min{ℓ,1}/8 and δ = δ′/‖B‖²_{r′}. If ‖A−𝖡_{s₀}‖\_r < δ, then A′ as above satisfies ‖A′(x)−A_\*‖ < min{ℓ,1}/4 =: ε″ for real x. For real vectors (w₁,w₂) with |w₂| ≤ |w₁| the image (w₁′,w₂′) under A′(x) satisfies |w₁′| ≥ (e^ℓ−2ε″)|w₁| and |w₂′| ≤ (e^{−ℓ}+2ε″)|w₁|. Here e^ℓ−2ε″ ≥ 1+ℓ/2 and e^{−ℓ}+2ε″ < e^ℓ−2ε″, because 4ε″ ≤ ℓ < e^ℓ−e^{−ℓ}. So the cone |w₂| ≤ |w₁| is mapped into a smaller one, and the vectors in it are expanded by a factor ≥ 1+ℓ/2. Hence (ω,A′) and (ω,A) are uniformly hyperbolic, and 2ρ(A) ∈ ωℤ+ℤ by [AJ], Theorem 2.2. So ρ(A) is not Diophantine with respect to ω, and there is nothing to prove. ∎

*Proof of Theorem 19(i).* Let S_κ = κλ𝗋_ω = 2|b|κ/sin²πω; this number does not depend on λ, and |μ(s)| ≤ κ if and only if |s| ≤ S_κ. Take S₁ = S_κ+1, and let s̄ be the number in Lemma 28.5 for this S₁. The set {s : s̄ ≤ |s| ≤ S_κ} is compact, and 𝖡_s depends continuously on s with respect to ‖·‖\_r. So Lemma 28.6 and a finite covering give δ_\* > 0 such that the conclusion of the lemma holds for all s₀ in this set with δ = δ_\*. By (28.4) ‖𝒜_s−𝖡_s‖\_r ≤ C(λ^{−1}+λ²|η|) < δ_\*, if λ ≥ λ₁ and |η| ≤ ϵ₁λ^{−2} with a suitable λ₁ and a small ϵ₁. So (ω,𝒜_s) is reducible for all |s| ≤ S_κ for which ϱ(s) is Diophantine with respect to ω, and Proposition 28.4 with I = [−S_κ,S_κ] gives (i).

*The largest energy on the scale 1/λ.* For (ii) and (iii) we need the operator 𝒦_x = |𝗉|^{−1/2}(2−𝐀)|𝗉|^{−1/2} on ℓ²(ℤ) from the proof of Lemma 27.11(i); here (𝐀g)\_n = g_{n+1}+g_{n−1}, and |𝗉| stands for the multiplication with |𝗉(x+nω)|. Its spectrum does not depend on x. Let |s₊| be the largest number in it, where s₊ has the sign of b. Since 0 ≤ 2−𝐀 ≤ 4 and |𝗉| ≥ (b²−4sin²πω)/(2|b|) (see 27.10),

  0 < |s₊| ≤ 8|b|/(b²−4sin²πω).

**Lemma 28.7.** (i) e(s₊) ∈ Σ_{μ(s₊)}. (ii) |μ(s₊)| ≥ 1 if and only if b² ≤ ϰ_c(ω)sin²πω. (iii) If m ≥ 1 and b² ≤ (2+(ϰ_c(ω)−2)/m)sin²πω, then |μ(s₊)| ≥ m. (iv) 4+6^{1/2} ≤ ϰ_c(ω) ≤ 8, and ϰ_c(ω) → 8 if ω → ½ through irrational numbers.

*Proof.* Let ϰ = b²/sin²πω. By (27.23) μ(s) = s·sin²(πω)/(2b) and e(s) = 2−(ϰ−2)μ(s). Let sb > 0. By (27.32)

  H_{μ(s),2x+ω}−e(s) = |𝗉|^{1/2}(|s|−𝒦_x)|𝗉|^{1/2}.

So e(s) ∈ Σ_{μ(s)} if and only if |s| is in the spectrum of 𝒦_x. This proves (i). The left side is bounded from below by a positive constant if and only if e(s) < min Σ_{μ(s)}, and the right side if and only if |s| > |s₊|. Multiplication by (−1)^n shows that −H_{m,y} is unitarily equivalent to H_{m,y+½}, so min Σ_m = −max Σ_m. For m > 0 take the number s with μ(s) = m; it has the sign of b. We get: |μ(s₊)| ≥ m if and only if |s₊| ≥ |s|, if and only if 2−(ϰ−2)m ≥ −max Σ_m, that is (ϰ−2)m ≤ 2+max Σ_m. For m = 1 this is (ii). The number max Σ_m is the supremum of ⟨g,H_{m,y}g⟩ over all y and all normalized g. So it is a convex function of m ∈ ℝ, and it is even, because H_{−m,y} = H_{m,y+½}. Hence it is non-decreasing for m ≥ 0. If m ≥ 1 and (ϰ−2)m ≤ ϰ_c(ω)−2 = 2+max Σ₁, then (ϰ−2)m ≤ 2+max Σ_m, and (iii) follows. (iv) The upper bound is clear. For g = cosα·δ₀+2^{−1/2}sinα·(δ₁+δ_{−1})

  ⟨g,H_{1,0}g⟩ = 2cos²α+2cos(4πω)sin²α+2^{3/2}sinα·cosα ≥ 2cos2α+2^{1/2}sin2α,

and the maximum of the right side is 6^{1/2}. For g = L^{−1/2}·1_{[1,L]} we have ⟨g,H_{1,0}g⟩ ≥ 2−2/L+2min_{1≤n≤L}cos(4πnω), which for fixed L tends to 4−2/L for ω → ½. ∎

*Proof of Theorem 19(ii).* Let |η| ≤ λ^{−2}. *The spectrum of H′ = H′\_{ω,t} in [f(k)−g₀λ/2,f(k)+g₀λ/2] is contained in {f(k)+s/λ : |μ(s)| ≤ |μ(s₊)|+C(λ^{−1}+λ²|η|)}.* Let E be a real number in this interval. Then |E−V(n,m)| ≥ g₀λ/3 for n ≠ m, so ‖(E−G)^{−1}‖ ≤ 6/(g₀λ) on the functions on {n ≠ m}, if λ ≥ C. By the Schur complement formula E is in the spectrum of H′ if and only if the operator on ℓ²(ℤ) that maps a to the values at (n,n) of (E−H′)A, where A(n,n) = a_n and A = (E−G)^{−1}ι∇a for n ≠ m, is not invertible. By the computation in the proof of Lemma 27.9 this operator is

  E−V(n,n)−∇^\*ι^\*(E−G)^{−1}ι∇, (∇^\*h)\_n = h_{n−1}−h_n,

where V(n,n) stands for the multiplication by this function of n. It is self-adjoint. As ‖∇‖ ≤ 2, ‖ι‖ ≤ 2 and |V(n,n)−f(k)| ≤ C/λ, we have |E−f(k)| ≤ C/λ for E in the spectrum. So E = f(k)+s/λ with |s| ≤ C, where C depends only on ω and 𝔣, and s is in the spectrum of ∇^\*𝖬∇+λ²(v(x_n)−v(x_n+η)). By 27.10(1), used with a sufficiently large S₀, 𝖬 differs from the multiplication by −1/𝗉(x_n) by an operator of norm ≤ C/λ. As −1/𝗉 has the sign of b everywhere, |s| ≤ ‖∇^\*|𝗉|^{−1}∇‖+C(λ^{−1}+λ²|η|). With X = |𝗉|^{−1/2}∇ we have ∇^\*|𝗉|^{−1}∇ = X^\*X, and X X^\* = |𝗉|^{−1/2}∇∇^\*|𝗉|^{−1/2} = 𝒦_t, because ∇∇^\* = 2−𝐀. So ‖∇^\*|𝗉|^{−1}∇‖ = ‖𝒦_t‖ = |s₊|. Since |μ(s)| = |s|sin²(πω)/(2|b|), this proves the claim. If b² > ϰ_c(ω)sin²πω, then |μ(s₊)| < 1 by Lemma 28.7(ii). Let κ′ = ½(1+|μ(s₊)|). For large λ and small λ²|η| the spectrum in {E : |E−f(k)| ≤ g₀λ/2} is contained in {E : |E−f(k)| ≤ κ′𝗋_ω}, for every θ₁. So (ii) follows from (i) with κ = κ′. ∎

*Proof of Theorem 19(iii).* Let η = 0 and b² < ϰ_c(ω)sin²πω. By continuity there is ϵ ∈ (0,1) with b² ≤ (2+(ϰ_c(ω)−2)/(1+2ϵ))sin²πω. By Lemma 28.7(iii) |μ(s₊)| ≥ 1+2ϵ. So |s₊|/λ = |μ(s₊)|𝗋_ω ≥ (1+ϵ)𝗋_ω+ϵ𝗋_ω. Moreover λ𝗋_ω = 2|b|/sin²πω > 4, because |b| > 2|sinπω|. With C₂ = 8|b|/(b²−4sin²πω)+4 we get

  𝖨 := {E : |E−f(k)−s₊/λ| < 4ϵ/λ} ⊂ {E : (1+ϵ)𝗋_ω ≤ |E−f(k)| ≤ C₂/λ}.

We use the vectors from the part "Spectrum beyond the threshold" in the proof of Theorem 17. The construction there uses only (27.22), η = 0 and e(s₊) ∈ Σ_{μ(s₊)}. For every ε > 0 it gives infinitely many functions A⁰ ∈ ℓ²(ℤ²): a function a with finite support on the diagonal, and R = (E−G)^{−1}ι∇a, which decays exponentially, outside of it, for E = f(k)+s₊/λ; they belong to normalized approximate eigenfunctions g of H_{μ(s₊),y}, y = 2θ₁+ω, for the number e(s₊), with disjoint finite supports. They satisfy ‖(H′−E)A⁰‖ ≤ C′λ^{−1}(ε+λ^{−1}) and ‖A⁰‖ ≥ c′ if ε ≤ c′, and A⁰/‖A⁰‖ tends weakly to 0. The constants C′, c′ > 0 depend only on the bounds for |𝗉|^{±1} and |s₊|^{±1} (here |s₊| ≥ λ𝗋_ω > 4), and on the constants in (27.25), (27.26). Choose first ε ≤ min{c′, ϵc′/C′} and then λ₁ ≥ C′/(ϵc′). Then C′(ε+λ^{−1}) ≤ 2ϵc′, and so ‖(H′−E)A⁰‖ ≤ 2ϵλ^{−1}‖A⁰‖, for λ ≥ λ₁. If P is the spectral projection of H′ for the interval 𝖨, then 4ϵλ^{−1}‖(1−P)A⁰‖ ≤ ‖(H′−E)A⁰‖, so ‖PA⁰‖ ≥ ½‖A⁰‖. As A⁰/‖A⁰‖ → 0 weakly, P does not have finite rank. ∎

(Let η = 0. For large λ the operator b𝖬 is positive, because −1/𝗉 has the sign of b. So the spectrum in {E : |E−f(k)| ≤ g₀λ/2} lies on one side of f(k): above f(k) if b > 0, that is if f(k) > f(k±1), and below f(k) if b < 0. In the situation of Theorem 18 it is, in the same way, above f(k) if 𝗉 < 0, and below f(k) if 𝗉 > 0.)

**28.8 Both sides of the threshold: proof of Theorem 20.** Let v = cos2π(·), 𝔣 = uδ₀ with |u| > 2, k = 0, η = 0, f = λ𝔣; so b = u.

*(1) Uniformity in ω.* For j ≠ 0 and all real x, y the number 𝔣(j)−𝔣(0)+v(x)−v(y) has the sign of −u, and its modulus is between |u|−2 and |u|+2. So (27.22) holds for all ω with g₀ = |u|−2, and the constants C, c, r in 28.2–28.4 and the bound "λ ≥ C" in Proposition 28.4 can be chosen independently of ω ∈ [0,1]; they depend on u and S₁. Let DC(c₀) = {ω : ‖jω‖\_𝕋 ≥ c₀|j|^{−1.01} for all j ≠ 0} as in the earlier sections. Choose c₀ ∈ (0,1/10] with |[0,1]∖DC(c₀)| ≤ ε₀/2, and let 𝖣 = [0,1]∩DC(c₀), a compact set. For ω ∈ 𝖣 we have sin²πω ≥ 4‖ω‖\_𝕋² ≥ 4c₀². Let

  S_κ(ω) = 2|u|κ/sin²πω = κλ𝗋_ω, so 2|u|κ ≤ S_κ(ω) ≤ |u|/(2c₀²),

and S₁ = |u|/(2c₀²)+8|u|/(u²−4)+5. The number δ_E in Eliasson's theorem in 28.6 is the same for all ω ∈ 𝖣; we write δ_E(r′), where r′ is the width of the strip. So the number s̄ in Lemma 28.5 can be chosen independently of ω ∈ 𝖣, and we may assume s̄ < 2|u|κ. Let 𝖩(ω) = {s ∈ ℝ : s̄ ≤ |s| ≤ S_κ(ω)}. For ω ∈ 𝖣 and s ∈ 𝖩(ω) we have 0 < |μ(s)| ≤ κ < 1.

*(2) The set Ω_\*.* For integers i > 1/r let 𝒞_i be the set of all pairs (ω,s), ω ∈ 𝖣, s ∈ 𝖩(ω), with the following property. There are an integer i₁ with 1/r < i₁ ≤ i, a holomorphic B: 𝕋_{1/i₁} → SL(2,ℂ) with period 1, real on ℝ, ‖B‖\_{1/i₁} ≤ i, and a constant matrix A_\*, such that either

  (α) A_\* is a rotation, and ‖B(x+ω)𝖡_s(x)B(x)^{−1}−A_\*‖\_{1/i₁} ≤ ½δ_E(1/i₁), or

  (β) A_\* = ±diag(e^ℓ,e^{−ℓ}) with 1/i ≤ ℓ ≤ i, and ‖B(x+ω)𝖡_s(x)B(x)^{−1}−A_\*‖\_{1/i₁} ≤ min{ℓ,1}/8.

Here 𝖡_s = 𝖡_s^ω depends also on ω. Obviously 𝒞_i ⊂ 𝒞_{i+1}. *𝒞_i is compact.* Let (ω_l,s_l) ∈ 𝒞_i converge to (ω,s). Then ω ∈ 𝖣 and s ∈ 𝖩(ω), since S_κ is continuous. For a subsequence i₁ is constant, we have always the same of the two cases with the same sign, the matrices A_\* converge to a matrix of the same kind, and by Montel's theorem the functions B converge locally uniformly on 𝕋_{1/i₁} to a holomorphic function with the required properties. As 𝖡_s^ω(x) is continuous in (ω,s,x), the inequality in (α) or (β) holds for the limit at every point x ∈ 𝕋_{1/i₁}.

Let 𝒢_i be the set of all ω ∈ 𝖣 with (ω,s) ∈ 𝒞_i for all s ∈ 𝖩(ω). *𝒢_i is compact.* Let ω_l ∈ 𝒢_i converge to ω and s ∈ 𝖩(ω). As S_κ is continuous and S_κ > s̄, there are s_l ∈ 𝖩(ω_l) with s_l → s. So (ω,s) ∈ 𝒞_i. *Every ω ∈ 𝖣 belongs to some 𝒢_i.* Let s₀ ∈ 𝖩(ω). By the claim at the beginning of the proof of Lemma 28.6 there are r′ and ℓ for ω, s₀ such that (28.14) can be satisfied for every δ′ > 0. Let i₁ > 1/r be an integer with 1/i₁ ≤ r′, and δ′ = min{δ_E(1/i₁)/4, ℓ/16, 1/16}. If B and A_\* are as in (28.14) for this δ′, then by continuity the inequality in (α) or (β) holds, with the same i₁, B, A_\*, for all s ∈ 𝖩(ω) in a neighbourhood of s₀. So these pairs (ω,s) are in 𝒞_i, if i is large. As 𝖩(ω) is compact, finitely many of these neighbourhoods cover it, and so ω ∈ 𝒢_i for large i.

So the compact sets 𝒢_i increase to 𝖣. We fix i with |𝖣∖𝒢_i| ≤ ε₀/2 and put Ω_\* = 𝒢_i. Then |[0,1]∖Ω_\*| ≤ ε₀. The set Ω_\* depends only on u, κ, ε₀ (and on the choices made here), but not on λ. (One can even take Ω_\* = 𝖣 = [0,1]∩DC(c₀), which depends only on ε₀; this is shown in Section 5, S1, of `AUDIT-EDGE-B.md`.)

*(3) Proof of (a).* Let ω ∈ Ω_\*. Let |s| ≤ S_κ(ω), and let ϱ(s) be Diophantine with respect to ω. We show that (ω,𝒜_s) is reducible, if λ ≥ Λ with a number Λ that does not depend on ω and s. For |s| ≤ s̄ this is Lemma 28.5. Let s ∈ 𝖩(ω), and let i₁, B, A_\* be as in the definition of 𝒞_i. By (28.4) A′(x) = B(x+ω)𝒜_s(x)B(x)^{−1} satisfies

  ‖A′−A_\*‖\_{1/i₁} ≤ ½δ_E(1/i₁)+i²C/λ in case (α), ‖A′−A_\*‖\_{1/i₁} ≤ min{ℓ,1}/8+i²C/λ in case (β).

Since i is fixed and there are only finitely many i₁, and ℓ ≥ 1/i, for λ ≥ Λ these numbers are smaller than δ_E(1/i₁) and min{ℓ,1}/4, respectively. In case (α) (ω,A′) and (ω,𝒜_s) are reducible by Eliasson's theorem; in case (β) they are uniformly hyperbolic, and ϱ(s) is not Diophantine with respect to ω. Both was shown in the proof of Lemma 28.6. So Proposition 28.4 with I = [−S_κ(ω),S_κ(ω)] gives the first statement in (a), and f(0) is in the spectrum for every θ₁ by 28.6.

*(4) Proof of (b).* This is Corollary 14(a) with R = 0, m = |u|, δ₀ = 1, η = 0 and the present c₀, ϵ: here |f″(0)|/(λ²sin²πω) = 2|u|/(λsin²πω) = 𝗋_ω and (1+ϵ)𝗋_ω ≥ 4/λ > ϵ/λ. Let Λ be not smaller than the number λ₀ there.

*(5) Proof of (c).* Let ω ∈ 𝖣 with u² ≤ (2+(ϰ_c(ω)−2)/(1+2ϵ))sin²πω, and θ₁ ∈ ℝ. This is the situation in the proof of Theorem 19(iii), with b = u and with the ϵ that is given here. The constants C′, c′ in that proof can be chosen independently of ω ∈ 𝖣: |𝗉| lies between (u²−4)/(2|u|) and |u|/2, we have 4 < |s₊| ≤ 8|u|/(u²−4) < S₁, and by (1) the constants in (27.25) and (27.26) do not depend on ω. So λ₁ in that proof does not depend on ω, and we may take Λ ≥ λ₁. Since C₂ ≤ C_u for b = u, this proves (c).

*(6) (a) and (b) for the same operator.* Let λ ≥ Λ, 𝖩_ω = [f(0)−κ𝗋_ω,f(0)+κ𝗋_ω], and for y ∈ ℤ² let m_y = m_y^{θ₁,ω} be the spectral measure of H_{ω,θ} and δ_y. The spectrum in 𝖩_ω is purely absolutely continuous if and only if all the measures m_y are absolutely continuous on 𝖩_ω, and this is the case if and only if lim_{ε→0}sup_Om_y(𝖩_ω∩O) = 0 for all y, where O runs through the countably many finite unions of open intervals with rational endpoints and |O| < ε. For a continuous function h of (ω,E) with compact support the number ∫h(ω,E)dm_y(E) is a continuous function of (θ₁,ω). So m_y(𝖩_ω∩O) is a Borel function of (θ₁,ω) (take monotone limits of continuous functions), and the set 𝒩 of all (θ₁,ω) ∈ ℝ×Ω_\* for which (a) is false is a Borel set. By (a) {θ₁ : (θ₁,ω) ∈ 𝒩} is a null set for every ω ∈ Ω_\*. By Fubini's theorem {ω : (θ₁,ω) ∈ 𝒩} is a null set for almost every θ₁. Together with (b) this proves the last statement. ∎

*(7) Proof of Corollary 21.* Let v be as in the corollary, 𝔣 = uδ₀, k = 0, η = 0. As |v(x)−v(y)| ≤ 2 < |u|, (28.1) holds for all ω with g₀ = |u|−2 and 𝗊 = −2u, and as in (1) the constants C, c, r in 28.2–28.4 do not depend on ω. Let S₁ = 2, let c₀ be as in (1), and 𝖣 = [0,1]∩DC(c₀). Then s̄ in Lemma 28.5 and λ₁ in Theorem 18 can be chosen independently of ω ∈ 𝖣. Let Ω be the intersection of 𝖣 with the set of frequencies in Corollary 14(b) for R = 0, m = |u|, δ₀ = 1, η = 0 and ε₀/2 in place of ε₀. So |[0,1]∖Ω| ≤ ε₀. The first statement holds for every ω ∈ Ω and almost every θ₁ by Theorem 18; the second one holds for every θ₁ and almost every ω ∈ Ω by Corollary 14(b). As in (6) both hold for the same operator, for almost every θ₁ and almost every ω ∈ Ω. The spectrum in {E : |E−f(0)| ≥ C₀/λ} is not empty, because the projection P in (28.6) is not the identity, and g₀λ/2 ≥ C₀/λ for large λ. ∎

**28.9 Other potentials: proof of Theorem 22.** Let v, ω, k, 𝔣 be as in (28.1), and let 𝖪 be as in the theorem. Choose first S₁ ≥ 1 with 𝖪 ⊂ (−S₁,S₁), and let r, C, ϵ₂ be the numbers in 28.2 and 28.3 for this S₁. *For every s₀ ∈ 𝖪 there is δ₁ > 0 for which the conclusion of Lemma 28.6 holds:* every A: ℝ/ℤ → SL(2,ℝ) which has a holomorphic extension to 𝕋_r with ‖A−𝖡_{s₀}‖\_r < δ₁ is homotopic to a constant, and if ρ(A) is Diophantine with respect to ω, then (ω,A) is reducible.

*Proof.* The first statement is clear. If (ω,𝖡_{s₀}) is uniformly hyperbolic, then (ω,A) is uniformly hyperbolic for all A that are sufficiently close to 𝖡_{s₀}, uniformly on ℝ. Then 2ρ(A) ∈ ωℤ+ℤ by [AJ], Theorem 2.2, and ρ(A) is not Diophantine with respect to ω. Now let 0 < r₀ ≤ r and 𝖫(s₀,δ) = 0 for |δ| < r₀. The following is a part of [Av], Theorem 8: *Let A⁰: ℝ/ℤ → SL(2,ℝ) have a bounded holomorphic extension to 𝕋_{r₀}, and let the Lyapunov exponent of x ↦ A⁰(x+iδ) over x ↦ x+ω be 0 for all |δ| < r₀. Let 0 < r′ < r₀. Then for every δ′ > 0 there are B: ℝ/ℤ → SL(2,ℝ) with a bounded holomorphic extension to 𝕋_{r′} and a constant rotation A_\* with ‖B(x+ω)A⁰(x)B(x)^{−1}−A_\*‖\_{r′} ≤ δ′.* (The assumption there on ω is that q_i^{−1}log q_{i+1} → 0 for the denominators q_i of the continued fraction of ω; it is satisfied for Diophantine ω.) So (28.14) holds for 𝖡_{s₀} for every δ′, always with a rotation, and the claim follows as in the part "Rotations" of the proof of Lemma 28.6. ∎

*End of the proof of Theorem 22.* As 𝖡_s depends continuously on s with respect to ‖·‖\_r, every s₀ ∈ 𝖪 is an interior point of a compact interval I ⊂ (−S₁,S₁) with the following property: there is δ″ > 0 such that the last statement holds for all s ∈ I in place of s₀ and all A with ‖A−𝖡_s‖\_r < δ″. Finitely many such intervals cover 𝖪. By (28.4) ‖𝒜_s−𝖡_s‖\_r ≤ C(λ^{−1}+λ²|η|) is smaller than all the numbers δ″ if λ ≥ λ₁ and |η| ≤ ϵ₁λ^{−2}, with a large λ₁ and a small ϵ₁ ≤ ϵ₂. So Proposition 28.4 can be applied to each of these intervals, and the theorem follows. ∎

*Trigonometric polynomials: another source.* If v is a trigonometric polynomial, [Av] can be replaced by [Ge], Theorem 1.1. For |s₀| ≤ s̄ the claim at the beginning of this subsection follows from the proof of Lemma 28.5. Let s₀ ∈ 𝖪, |s₀| ≥ s̄, and 𝖫(s₀,δ) = 0 for |δ| < r₀. With T_s = [[1,0],[1,−s]] the matrix T_{s₀}𝖡_{s₀}(x)T_{s₀}^{−1} = [[2+s₀𝗉(x),−1],[1,0]] is the transfer matrix of the Schrödinger operator with the potential −s₀𝗉 for the energy 2, and 𝗉 = 𝖽₊𝖽₋/𝗊 is a trigonometric polynomial. Let 0 < r′ < r₀. In this situation [Ge], Theorem 1.1 says: *there is a constant matrix R ∈ SL(2,ℝ) such that for every δ′ > 0 there is an analytic B′: ℝ/ℤ → PSL(2,ℝ) with a holomorphic extension to 𝕋_{r′} for which B′(x+ω)·T_{s₀}𝖡_{s₀}(x)T_{s₀}^{−1}·B′(x)^{−1} has the distance ≤ δ′ from R on 𝕋_{r′}.* (The assumption on ω there is limsup_{|j|→∞}|j|^{−1}log(1/‖jω‖\_𝕋) = 0; it is satisfied for Diophantine ω.) R is not hyperbolic, because otherwise (ω,𝖡_{s₀}) would be uniformly hyperbolic, and its exponent would be positive. So, as in case (3) in the proof of Lemma 28.6, (28.14) holds with a rotation for every δ′: choose first a constant matrix Q ∈ SL(2,ℝ) for which QRQ^{−1} has the distance ≤ δ′/2 from a rotation, and then B′ with δ′/(2‖Q‖²) in place of δ′. Here B is a lift to SL(2,ℝ) with B(x+1) = ±B(x). This changes nothing in the part "Rotations" of that proof: A′ has the period 1, and by (R3) ρ(A′) = ρ(A)+jω/2, which is Diophantine with respect to ω if ρ(A) is.

*The cosine.* Let v = cos2π(·) and 𝔣(k+1) = 𝔣(k−1). For 0 < |μ(s)| < 1 (28.14) holds on a fixed strip 𝕋_{r′} for every δ′ > 0. If A_\* can always be chosen as a rotation, then 𝖫(s,δ) = 0 for all |δ| < r′, because the exponent does not change under the conjugation with B, and for a cocycle at the distance δ′ from a rotation it is at most log(1+δ′). Otherwise (ω,𝖡_s) is uniformly hyperbolic. For s = 0 we have 𝖡₀(x) = [[1,0],[𝗉(x),1]], so the products grow only linearly and 𝖫(0,δ) = 0. For |μ(s)| > 1 we have 𝖫(s,0) ≥ log|μ(s)| > 0 by (27.31) and Herman's bound, see 27.9. So all critical values satisfy |μ(s)| = 1, and Theorem 19(i) is a special case of Theorem 22; but its proof in 28.7 depends neither on [Av] nor on [Ge].

**28.10 Motion: proof of Corollary 23.** We use the operator H′ = H′\_{ω,t}, t = θ₁, in the coordinates (n,m) of 28.2; so n = n₁, and the line n₁−n₂ = k is the diagonal n = m. The unitary transformation between H and H′ only multiplies by signs.

*(a)* Let ψ be a normalized vector in the range of χ_J(H′), let g be the density of its spectral measure, and ε > 0. For M > 0 let ψ′ = χ_{S′}(H′)ψ with S′ = {E : g(E) ≤ M}. Then ‖ψ−ψ′‖² = ∫\_{{g>M}}g(E)dE ≤ ε/4, if M is large. Let y ∈ ℤ². As J is contained in {E : |E−f(k)| ≤ g₀λ/2}, we have ψ′ = Pψ′ with the projection P of 28.4, and

  |⟨δ_y,χ_S(H′)ψ′⟩|² ≤ ‖χ_S(H′)Pδ_y‖²·‖χ_S(H′)ψ′‖² for every Borel set S ⊂ ℝ.

The complex measure S ↦ ⟨δ_y,χ_S(H′)ψ′⟩ is absolutely continuous. So its density h_y satisfies |h_y|² ≤ M·g_y almost everywhere, where g_y is the density of the absolutely continuous part of the spectral measure of Pδ_y. By Plancherel's identity

  ∫\_ℝ|(e^{−itH′}ψ′)(y)|²dt = 2π∫\_ℝ|h_y(E)|²dE ≤ 2πM·P(y,y).

By (28.6) Σ_mP((n,m),(n,m)) ≤ C for every n. Let R > 0. Summation over all y = (n,m) with |n| < RT gives

  (1/T)∫₀^TΣ_{|n|<RT}Σ_m|(e^{−itH′}ψ′)(n,m)|²dt ≤ 2πMC(2RT+1)/T.

This is ≤ ε/4, if R is small and T ≥ T₀. For ψ in place of ψ′ the left side is at most 2·ε/4+2‖ψ−ψ′‖² ≤ ε. This proves (28.15).

*(b)* Let P₀ be the projection onto the functions which vanish outside of the diagonal. This is the spectral projection of V for the interval {E : |E−f(k)| ≤ g₀λ/2}, and with the circle Γ of 28.4

  P−P₀ = (2πi)^{−1}∮\_Γ((z−H′)^{−1}−(z−V)^{−1})dz = (2πi)^{−1}∮\_Γ(z−H′)^{−1}Δ′(z−V)^{−1}dz.

The two resolvents are bounded by C/λ on Γ, and the length of Γ is πg₀λ. So ‖P−P₀‖ ≤ C/λ, hence ‖(1−P₀)P‖ ≤ C/λ and ‖(1−P)P₀‖ ≤ C/λ. As P commutes with e^{−itH′},

  ‖(1−P₀)e^{−itH′}P₀‖ ≤ ‖(1−P₀)P‖+‖(1−P)P₀‖ ≤ C/λ for all t ∈ ℝ.

This is (28.16). Now let b² > ϰ_c(ω)sin²πω and λ ≥ λ₁, and let θ₁ be such that the spectrum of H′ in {E : |E−f(k)| ≤ g₀λ/2} is purely absolutely continuous. Let y be a point on the diagonal, ψ = Pδ_y/‖Pδ_y‖ and ε = λ^{−2}. By (a) and ‖(1−P)δ_y‖² ≤ C/λ² the time average of Σ_{|n|<RT}Σ_m|(e^{−itH′}δ_y)(n,m)|² is at most 2λ^{−2}+2C/λ² for T ≥ T₀. ∎

**28.11 Delicate steps, dependencies, open points.**

1. *Order of the constants.* In Theorem 18 one fixes S₁ = 2, then C and r in 28.2, δ_E for the strip of the width r/2, then s̄ and ϵ₁, and at last λ₁. It is essential that s̄ does not depend on λ, that is, that 𝒜_s is close to a constant matrix (in the coordinates given by D) on an interval of s whose length does not tend to 0 for λ → ∞. In Theorem 19 the order is S_κ, S₁, C and r, s̄, δ_\*, and then λ₁ and ϵ₁. In Theorem 22 it is S₁, C and r, the intervals I with the numbers δ″, and then λ₁ and ϵ₁. In Theorem 20 it is c₀, S₁, C and r, s̄, then the compact sets 𝒞_i and the number i, and at last Λ. In Proposition 28.4 the numbers λ and η are fixed, and the constants C_K may depend on everything except t and φ.

2. *The density of states.* For fixed s the cocycle 𝒜_s can be written as a symmetric three-term recursion for (a_n), but the coefficients depend on s in a non-linear way. So it is not the eigenvalue equation of a difference operator, and the known relation between the density of states and the rotation number cannot be quoted. Here the eigenvalues are counted, for rational frequencies, by the trace of one real 2×2-matrix. (A second derivation of Lemma 28.3, in Section 4 of `AUDIT-EDGE-A.md`, uses no rational frequencies; there Sturm's theory is applied to the three-term recursion.) This uses only that the eigenvalues of the operators H_ζ for 0 < ζ < ½ are simple and depend differentiably on ζ, and that the rotation number is monotone. For ω′ ≠ ω the operators H′\_{ω′,t} do not describe two particles with the frequency ω′ (the functions F_j are those for ω), but this is not needed. The important point is Lemma 28.1: every bounded solution of the two-particle equation for these energies belongs to the cocycle.

3. *Monotonicity.* The derivative ∂\_s𝒜_s contains terms of the size 1/λ (and λ²|η|) without a definite sign. The angle of 𝖡_s(x)Y₀ is not strictly monotone in s, because its derivative vanishes if a₁ = 0. After two steps the derivative has a strictly negative upper bound, and so the small terms do no harm.

4. *Almost every θ₁.* The Bloch solutions and the isometry 𝒲_t exist for every t. Only the completeness is obtained by an integration over t. It is not shown directly that the energies with a rotation number that is not Diophantine have the spectral measure 0; this is a consequence of the completeness.

5. *Dependencies.* The external theorems are listed before Section 28, together with the statements that need them. From Section 27 all theorems use 27.10, parts (1) and (2), that is (27.24)–(27.30) and Lemmas 27.9 and 27.10. The statements on absolutely continuous spectrum use also the facts (R1)–(R3). Theorem 18 uses nothing else from there. Theorem 19 uses in addition (27.23), (27.31), (27.32) and, for (iii), the approximate eigenfunctions in the proof of Theorem 17. Theorem 20 uses in addition Corollary 14(a), for (b). Corollary 21 uses Theorem 18 and Corollary 14(b). Theorem 22 uses no further result of Section 27. Corollary 23 uses the Neumann series in 28.4 and (28.6), and besides this only the theorem that gives the absolutely continuous spectrum; for the second part of (b) this is Theorem 19(ii). So no statement of this note depends on (E4) or (E5), except Theorem 22 and Corollary 23(a) in the situation of Theorem 22. Only Theorem 20(b), the last statement of Theorem 20 and the second part of Corollary 21 depend on the localization results of the earlier texts.

6. *What is known.* For the almost Mathieu operator with a Diophantine frequency and 0 < |μ| < 1 the spectral measures are absolutely continuous for every phase ([AJ], Theorem 1.3); for a small coupling this follows from the work of L. H. Eliasson, as is explained there. The idea of step (7) in the proof of Proposition 28.4, that a family of solutions given by reducibility is complete for almost every phase, because the averages of the diagonal elements of two projections are equal, is due to S. Jitomirskaya and I. Kachkovskiy, who used it for the dual operators and pure point spectrum (*L²-reducibility and localization for quasiperiodic operators*, arXiv:1505.07149v1, 26 May 2015, Theorems 3.1 and 4.1). New is here the relation between the density of states of the two-particle operator and the rotation number of the exact cocycle. That the operator has some absolutely continuous spectrum near f(k) is known for the cosine from Theorem 16, and for the interaction f = uδ₀ with |u| > 4+2λ and all v of the present kind from [P412], Theorem 1 and Section 3; there it is also proved that a part of a wave packet moves ballistically. A result of this type was announced earlier by J. Bourgain, S. Jitomirskaya and I. Kachkovskiy; the references are in [P412], Subsection 1.4. In the situation of Proposition 28.4 the criterion of A. Kiselev and Y. Last ([KL], Theorems 3.1 and 3.2) can be applied to the Bloch solutions. If |ϱ(I)| > 0, it gives absolutely continuous spectrum for every θ₁, but not that the spectrum is purely absolutely continuous (Section 5, S4, of `AUDIT-EDGE-B.md`). For one-particle quasi-periodic operators with hopping of finite range, Z. Wang, D. Xu and Q. Zhou [WXZ] prove a criterion of subordinacy type (Theorem 1.1). With it they obtain purely absolutely continuous spectrum for almost every phase if the potential is small (Theorem 1.6), and for every phase for finite-range perturbations of the almost Mathieu operator whose coupling constant (λ in their notation) satisfies 0 < |λ| < 1 (Corollary 1.9). For hopping of infinite range they obtain absolutely continuous spectrum, but not that it is pure (Theorem 1.11). The effective equation on the line n₁−n₂ = k has hopping of infinite range and depends on the energy, so these results do not contain the theorems of this note. I do not know a result on purely absolutely continuous spectrum for two interacting quasi-periodic particles with large λ. My search was limited.

7. *What is not settled.*

   (i) *The energies with κ𝗋_ω < |E−f(k)| < (1+ϵ)𝗋_ω,* in particular the critical value |E−f(k)| = 𝗋_ω. For fixed κ and ϵ nothing is said about them, except that Theorem 19(i) and Corollary 14(a) hold for all κ < 1 and ϵ > 0 with λ₁ and λ₀ that depend on κ and ϵ, and that for b² > ϰ_c(ω)sin²πω they do not belong to the spectrum, if κ is sufficiently close to 1, λ is large and λ²|η| is small (Theorem 19(ii)). The case b² = ϰ_c(ω)sin²πω is not treated in Theorem 19(ii), (iii).

   (ii) *Every θ₁.* In Theorems 18, 19, 20(a) and 22 and in Corollaries 21 and 23 a null set of phases θ₁ is excluded, which may depend on λ, η, ω and 𝔣.

   (iii) *Critical values for other potentials, and for 𝔣(k+1) ≠ 𝔣(k−1).* Theorem 22 and Theorem 12 do not cover the energies f(k)+s/λ for which s is close to a critical value. For general v and 𝔣 it is not shown here how many critical values there are, and whether there is only one transition on each side of f(k). An explicit threshold is known only for the cosine and 𝔣(k+1) = 𝔣(k−1).

   (iv) *f(k) not separated from the other lines,* for instance v = cos2π(·) and f = uλδ_k with |u| ≤ 2, or a fixed f and λ → ∞. Then the sites outside of the line cannot be eliminated by a convergent expansion, and it is not known whether there is any absolutely continuous spectrum.

   (v) *Phase differences.* For ϵ₁λ^{−2} < |η| < C₀λ^{−2} (for the cosine with the explicit upper bound in Corollary 14(a)) the energies near f(k) are not treated here. In Theorem 20 and Corollary 21 only η = 0 is considered.

   (vi) *Motion.* The numbers R and T₀ in Corollary 23 may depend on θ₁ and on the starting point, and nothing is proved about the distribution of the velocity. In the situation of Theorem 20 with 2 < |u| < 8^{1/2} and small ϵ, for almost every θ₁ and almost every ω ∈ Ω_\* near ½, there are points of the line such that a wave packet which starts there has a localized part and a part that moves away; the sizes of these parts are not computed.

   (vii) The numbers λ₁, Λ, s̄ are not computed. In Theorems 18, 19 and 22 λ₁ depends on ω. In Theorem 20 this is avoided by the choice of the set Ω_\*, for the special interaction f = uλδ₀.

8. *A numerical test (not part of any proof).* The eigenvalues of the restriction of H_{ω,θ} to the strip |n₁−n₂| ≤ 2, 0 ≤ n₁ < 300 were computed in double precision, for v = cos2π(·), f = uλδ₀, λ = 1000, θ = (θ₁,θ₁+½), θ₁ = 0.1234 and ω = 0.47421; here ϰ_c(ω) ≈ 7.689. The largest value of |E−f(0)|/𝗋_ω for the eigenvalues with |E−f(0)| ≤ (u−2)λ/2 was 1.1003 for u²/sin²πω = 7.339 and 0.9166 for u²/sin²πω = 8.039. The values of |μ(s₊)|, computed from the operator 𝒦_x, are the same to four digits. This agrees with Theorem 19(ii) and (iii). (Program: `checks/edge-note/box2d_small.py`. In the same folder `kc.py` compares Lemma 28.7 with a numerical computation, and `sign_check.py` the sign of the rotation number, see the end of 28.4.)

---

## Changes against version 1

No theorem, corollary or lemma is changed, except for the addition in item 2, and no step of a proof, except for the choice of two constants in item 8.

*Found by the author after version 1.*

1. End of the list of external theorems: version 1 said that no theorem of this note depends on Herman's lower bound for the Lyapunov exponent. This was false: Theorem 20(b) uses it through Corollary 14(a). The bound is proved in 27.9, so the list of the external theorems does not change.
2. Theorem 19(ii): the last sentence is added (for every θ₁ this part of the spectrum lies in {E : |E−f(k)| ≤ κ′𝗋_ω}, κ′ < 1). It was proved in 28.7 in version 1; in the proof only the letter κ became κ′, and the words "for every θ₁" were added.

*From the two audits.*

3. 28.1, *Idea of the proof*, and 28.11, item 2: version 1 said that the cocycle does not come from a difference equation of the second order, so that eigenvalues cannot be counted by the sign changes of solutions, and that the known criteria for absolutely continuous spectrum cannot be quoted. The first statement was false, and the second one was too strong. For fixed s the cocycle can be written as a three-term recursion, and the criterion of A. Kiselev and Y. Last can be applied to the Bloch solutions. No proof used these remarks.
4. 28.2, "Indeed, the proofs use only …": the list was not complete. The formulas for V on the lines n−m = ±1, the condition on the strip and two properties of Δ′ are added.
5. 28.1, *Idea of the proof*: "where only finite matrices occur" is replaced, because the operators H_ζ act on spaces of infinite dimension.
6. 28.1, comment after Corollary 23: the reference to [P412], Theorem 1 is restricted to η = 0; for η ≠ 0 that theorem needs a bound for |η| which is not explicit.
7. Two clarifications: a sentence on the integration by parts at the end of Step 1 in the proof of Lemma 28.3; and in the proof of Proposition 28.4 the remark that Z is homotopic to a constant is moved from (4) to (2), because (3) needs it too.
8. 28.7, proof of Theorem 19(iii): the order in which ε and λ₁ are chosen. In version 1 ε ≤ c′ was arbitrary; then a suitable λ₁ need not exist.
9. 28.1, *What this means*, (1): "except for the cosine" is now "except for the cosine with f(k+1) = f(k−1)", as in 28.11, item 7(iii).
10. 28.1, paragraph after Theorem 22: the conditions in the reference to Theorem 12 are complete now, and the continuity theorem of A. Avila, S. Jitomirskaya and C. Sadel is named.
11. 28.8, end of (2): the remark that one can take Ω_\* = [0,1]∩DC(c₀) in Theorem 20.
12. 28.11, item 7(i): the reference is now to Theorem 19(ii) itself, because of the sentence that was added there.
13. List of external theorems, and 28.11, item 6: the papers [KL], [AJS] and [WXZ] are named, with what follows from them and what does not; (E2) can be replaced by [Ge], Theorem 1.1; Herman's bound is used also in the last statement of Theorem 20.

*Other changes.*

14. Head: state of the text, file names of the audits.
15. (E5): the reference to the theorem of R. Han and W. Schlag. Its statement was read in the journal version when this version was prepared.
16. 28.11, item 8: the file names of the programs.
17. The letter 𝔣 (see "About this version"). The points in 28.11, item 7, are separate paragraphs, and a stray number at the beginning of (i) is removed.
