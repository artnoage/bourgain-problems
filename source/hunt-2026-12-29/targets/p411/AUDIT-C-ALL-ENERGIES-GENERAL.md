*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first form of `NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md`; the findings F2 to F5 are taken into account there, and F1 is settled in `NOTE-GENERAL-POTENTIALS-2.md`, 9.4. In the report V1 is `RESULT.md`, V2 is `NOTE-GENERAL-POTENTIALS.md` and AE is `NOTE-ALL-ENERGIES.md`. sha256 of the original report: 031ccbe96cec5675b69af2b8dc3ec6fa08a1d3fdd31cd62ac1c2b02fd20f5f4c.*

# Audit C: Sections 9 and 10, a supplement on dynamical localization, and Lemma 4.3

**Object:** the first form of `NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md`, sha256 f40e9ed7b201ba67e98292dd901cf71678e736cb46391ab98872094167ddafdd (called "the text").
**My part:** Section 9 (Corollaries 3 and 4, Proposition 9.1), Section 10, Section 0, the remarks in 1.2 and 1.3, the complete supplement S to V2 (sha256 6ba220d0…caf6; its content is now part of `NOTE-GENERAL-POTENTIALS-2.md`), and as a second reading Section 4.3 (Lemma 4.3) with everything in Sections 3 and 4 that it uses, down to [V2, 11.1–11.5, 12.1, 13.1, 13.2, 13.4, 13.5, 18.1–18.4].
**Date:** 30 December 2026. Scripts: `checks/audit-c-all-energies-general`.
**How I worked:** Every step of my part was derived by hand, and the verdicts were fixed, before I opened any other report. After the first version of this report (14:07 UTC) I derived the whole part once more from the texts: Sections 0, 1.2–1.4, 3.1–3.3, 4.1–4.3, 9, 10, S, and what they use from [V2, 11–13, 16.1, 18.1–18.4]. No verdict changed. The second pass and the comparison with the other reports led to F2 (b), (c), (d) and to the sign (−1)^{n₂} in the corrected text of F2 (a). The scripts were run a second time, and the quoted numbers were reproduced; in Section 7 the third and the fourth zero are now given more exactly, and a sentence about a branch at ω = 0.044 is replaced by what the computation really shows. All numerics below are illustration or evidence, not proof.

---

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.** I found no mathematical error and no gap. The fixes concern wording (F1, F2, F3) and credits (F4). The most important one is F2 (b): the Summary does not say that Theorem 1 needs the conditions (A1) and (A2). F5 is new information on the open question in Remark (iv) of 1.2; it is not an error of the text.

| Item | Verdict |
|---|---|
| (3.2)–(3.7), Lemmas 3.1, 3.2, 3.3, with [V2] 12.1, 13.1, 13.2, 13.4, 13.5 as used | VALID |
| Lemma 4.1, the sets 𝒯(m₁), Lemma 4.2 | VALID |
| Lemma 4.3 (a), (b), (c), (d) | VALID |
| 9.1, formula (9.1) | VALID |
| Corollary 3 (i) | VALID |
| Corollary 3 (ii) | VALID |
| Corollary 3 (iii) | VALID |
| Proposition 9.1 | VALID |
| Corollary 4 (given Theorem 1, which is not my part) | VALID WITH MINOR FIXES (F3) |
| Remarks 9.6 (1), (2) | VALID |
| S, Theorem S1 with (S.1) | VALID WITH MINOR FIXES (F1) |
| S, Lemma S3 (uniform dichotomy) | VALID |
| S, Corollary S2 | VALID |
| S, examples (i)–(iv), remark after S2, S5 (1)–(3) | VALID |
| Remarks in 1.2, 1.3, and 1.4 | VALID (F5 is additional information) |
| Section 0 | VALID WITH MINOR FIXES (F2) |
| Section 10 | VALID WITH MINOR FIXES (F4, and one more item for "Not settled", see F2 (b)) |

---

## 2. Findings

### F1. S, S4, first paragraph: "(S.1) with c implies (S.1) with every smaller exponent"
*Seriousness: cosmetic.* This is clear for the convergence of the sum in (S.1). It is not clear for the sharper bound C_*exp(2|n|^{100c}) of Theorem S1, because the right side also becomes smaller when c becomes smaller. The proof itself gives what is needed: it works for every c ∈ (0,ε₁/200].
*Corrected text:* "The proof below gives (S.1), with the bound C_*exp(2|n|^{100c}), for every c ∈ (0,ε₁/200]. Since i ≤ i_max := ⌈max(2,2/γ,1/σ₀)⌉ and ε₁ = ε₁(i) does not increase with i, we can take c = ε₁(i_max)/200, which is a function of C_int, γ, σ₀."
(The author had already accepted this point from another audit.)

### F2. Section 0 (Summary): four inaccurate sentences
*Seriousness: wording; Section 0 is used in no proof. But it is the part that will be quoted most, and (b) is the one place where the text claims more than it proves.*

**(a) "All products of one-particle eigenfunctions with centres on this line have energies in (E₀−δ,E₀+δ)."** Literally false for small δ. At one-particle resonances the eigenvalue as a function of the centre jumps across a gap, and the two factors can sit on different sides of the gap.
Test (almost Mathieu, λ = 2, ϑ₁ = 0.1234, ϑ₂ = 0.777, line n₁−n₂ = p in the coordinates of 1.4): for p = 14, ‖ϑ₁−ϑ₂+pω‖ = 1.12·10⁻³, the median of |energy| over 11586 products is 9.3·10⁻³, but the maximum is 1.925 (the largest gap), and 0.90 % of the products have |energy| > 0.2. For p = 247 (distance 7.95·10⁻⁴, 11353 products) the maximum is again 1.925, and the proportion is 0.63 %.
*Corrected text:* "without interaction there are, for every δ > 0 and all phases, lines n₂ = τn₁+p such that for every eigenfunction ψ of h_{v₁}(θ₁) the function (−1)^{n₂}ψ(n₁)ψ(τ(n₂−p)), which is concentrated near a point of this line, satisfies the eigenvalue equation with the energy E₀ up to an error ≤ δ."
[The relative error is ≤ sup|v′|·‖θ₁−τθ₂−𝖼−τpω‖; this follows from (1.8) and was also checked numerically for τ = ±1. The sign (−1)^{n₂} is needed.] AE 1.5 has a formulation similar to the one in the text.

**(b) The conditions (A1), (A2) are not mentioned.** The paragraph "Result" speaks of "a fixed real analytic potential v in the region of positive Lyapunov exponent and acceleration one", says "The present text treats this case, including the energy E₀", and then states the result without a further condition. Theorem 1 needs ω ∈ 𝔄_♯(v), that is, also (A1) and (A2), and both seem to be real conditions:
- (A1) fails, according to numerical computations, for v = 4cos2πx+0.4cos4πx and the golden mean, although this potential has positive Lyapunov exponent and acceleration one. The example is from audit A (its test 5); I repeated it with my own program. On the spectrum (13 energies) L ≥ 0.42 and the slope is 2π on [0,0.21]. The largest gap has the length 1.931. For e = −5.6 and e = −5.8, at the distances 1.69 and 1.89 from Σ, the slope of L(e,·) jumps from 0 to 4π at y = 0.2494 and at y = 0.2535. So no radius ≥ 1.9 is admissible.
- (A2) is not proved for the class of [V2, Corollary 4] with a general small analytic f (the text says so in 9.6 (2)), and by F5 it probably fails for some v.

Theorem 1, Corollaries 2–4 and Section 10 state the conditions correctly.
*Corrected text:* "The present text treats this case, *including the energy E₀*, under two conditions on (v,ω): some admissible radius is larger than all bounded gaps of the spectrum (A1), and v is reflection symmetric or the phase offset a of 1.2 is not constant (A2). Both hold for the potentials in Corollary 3." In Section 10 the list "Not settled" should get one more item: "Potentials of acceleration one for which (A1) fails."

**(c) "How weak U has to be depends on ω and on θ₂−θ₁."** It depends also on the class of U, that is on C_int (rate of decay and complexity of U): 𝗆 in Theorem 1 and ε_η in Corollary 2 depend on C_int. (The same omission in the summary of V2 is noted in `AUDIT-C-GENERAL-POTENTIALS.md`, R1; this led me to it.)
*Corrected text:* "How weak U has to be depends on ω, on θ₂−θ₁ and on the class of U (the number C_int in 1.3)".

**(d) "Status".** V2, Section 17 is named there only for Section 9. But the proof of Proposition 3.4 uses the proof of [V2, Prop. 17.1], as 1.6 says correctly.
*Corrected text:* "It uses V2 (Part I, Sections 11–16 and the proof of Prop. 17.1; for Section 9 also Sections 17, 18), …".

### F3. 9.5, Case 2, first sentence: "The potentials in Corollary 3 satisfy the hypotheses of [V2, Corollary 4] or [V2, Corollary 5]"
*Seriousness: wording; the conclusion is correct.* For a pair this is not literally true if λ₁ ≠ λ₂ in the classes (ii), (iii), because h₁, η₁ in [V2, Corollary 4] depend on both couplings, and not for mixed pairs (one potential from (i), one from (ii)/(iii)), which no corollary of V2 treats. What is needed are only properties of each single potential.
*Corrected text:* "Apply [V2, 18.3] with λ₁ = λ₂ = λ_i, or [V2, 18.4], to each v_i separately (see 9.2, 9.3). So 𝔄(v_i) = R∖Q, and by [V2, Lemma 11.2] the radius 5 is admissible for v_i and every irrational ω; it is larger than all bounded gaps. These are the only properties of the pair that [V2, Theorem 2 and Theorem 3 (b)] need."

### F4. Section 10, credits: some earlier work is missing
*Seriousness: credits only.* What is quoted in Section 10 is quoted correctly (Section 8 below). I suggest to add:

(a) *The closest known theorem to Corollary 4.* Bourgain–Kachkovskiy (BK), arXiv:1811.09692v2 (24 Dec 2018; published in Geom. Funct. Anal. 29 (2019) 3–43, doi:10.1007/s00039-019-00478-4; I read the arXiv version), Theorem 2.2: if v is asymmetric (neither their Type I nor Type II), then for λ ≥ λ₀(v,ε_freq,m_int,C_int), every (θ₁,θ₂), every U of low complexity with |U| ≤ m_int·λ, and all ω outside a set of measure < ε_freq (which depends on U, λ, θ₁, θ₂) there is complete localization, *at all energies*. So for v₁ = v₂ = λv₀, v₀ asymmetric, "no energy has to be excluded" is known at large coupling and outside a small set of frequencies. Corollary 4 is a different statement (fixed coupling, a.e. ω, symmetric cases with E₀ included, but U small depending on ω), and neither contains the other. The reader should be told this. Their Theorem 2.3 (symmetric case) removes neighbourhoods of the values of U.

(b) *Forerunners of Lemma 4.3 (c), (d)* (separation of eigenvalues, lower bounds for slopes):
- Goldstein–Schlag, arXiv:math-ph/0501005v2 (27 Sep 2005), (1.15), (1.16), Proposition 10.1, Lemma 11.2, Corollaries 11.3–11.5: finite volume N, separation > exp(−N^δ) and slopes > exp(−N^{2δ₂}), outside exceptional sets of energies (or phases) and of frequencies. The idea of (c), "close eigenvalues give close eigenfunctions, against orthogonality", is stated there (p. 8).
- Ge–Jitomirskaya, arXiv:2612.25132v1 (15 Dec 2026), Lemma 5.2, (5.3): nonzero limiting slopes for supercritical energies outside a set of Hausdorff dimension 0, constants depending on E.
- Cao–Shi–Zhang, arXiv:2303.01071v2 (10 Sep 2023), Proposition 3.5 and Lemma 3.28: lower bounds for |dE/dθ|, C² cosine-like v on Z^d, large coupling.
- Forman–VandenBoom, arXiv:2107.05461v1 (12 Jul 2021), 1.1.1–1.1.3 and the parameter ν on p. 12: derivatives of Rellich functions for asymmetric C² cosine-like v, large coupling.

None of them contains Lemma 4.3 (explicit full-measure sets 𝒯(m₁) of phases, every ω ∈ 𝔄_♯(v), fixed coupling, no reflection symmetry, all scales at once).

(c) *One-particle localization in the whole supercritical regime* for Diophantine ω: Ge–Jitomirskaya, arXiv:2612.25132v1, Theorem 1.1.

(d) *Interacting particles in almost periodic potentials:* V. Chulaevsky, arXiv:1402.6869v1 (27 Feb 2014), whose abstract claims "the first rigorous result on Anderson localization for interacting systems of quantum particles subject to a deterministic (e.g., almost periodic) disordered external potential" (special non-smooth potentials); further papers of the same author, *Uniform decay of unimodal states and non-local Minami estimates for a class of Fermionic Anderson models with deterministic potentials*, J. Spectr. Theory 14 (2024) 891–931 (discontinuous sampling functions, some of them quasi-periodic), and *Inverse spectral problem for Hamiltonians of interacting fermionic systems in almost-periodic media*, J. Spectr. Theory 16 (2026) 1109–1142 (I read only the two abstracts); M. Gaume, arXiv:0904.4829v2 (28 May 2009), Wegner-type bounds for two particles.

(e) Optional, on the smallness of U: K. Frahm, D. Shepelyansky, arXiv:1509.02788v2 (29 Oct 2015; abstract read), report numerically delocalized pairs in the localized phase of the Harper model for some interactions; BK quote this paper on p. 1.

Similar credits are already added in AE; the text should have them too.

### F5. Remark (iv) in 1.2, Section 10 "Not settled" 1 and 2, 9.6 (2): the hidden case very probably occurs
*Seriousness: none; additional information.* The text says "I do not know whether there are v and ω ∈ 𝔄(v)∩DC_♯ for which a is constant although v is not reflection symmetric". My numerical computations (Section 7) give an explicit candidate: λ = 2, ω = 0.03266057073 ≈ [0;30,1,1,1,…], v(x) = 4cos2πx+2d·cos6πx+(small odd part). It satisfies the equation "a is constant" up to about 10⁻¹³ on the real axis, and up to 10⁻¹⁸ at most test points in an independent check with extended precision. Numerically it has positive Lyapunov exponent and acceleration one on the spectrum, and it satisfies (A1). It is not reflection symmetric. So, if the candidate is confirmed,
- (A2) is a real condition, also if (A1) holds, and the text is right not to claim that it is automatic;
- in Corollary 3 (ii) the dependence of κ on the degree K is probably not only an artefact of the proof: numerically the first even potential 2λcos2πx+2d·cos6πx at which non-symmetric solutions branch off has d_\*(ω) = 0.0067, 0.0026, 0.0014 for ω = 0.03, 0.02, 0.015, so d_\*(ω) → 0 for ω → 0. A bound κ that does not depend on K and holds for all ω ∈ DC_♯ then seems impossible. For one fixed ω (for instance the golden mean) I found no sign of a hidden potential near the cosine.

There is no contradiction to Corollary 3: (i) needs large λ, (ii) allows κ to depend on K.
*Suggested addition to Remark (iv):* "Numerical computations of a referee indicate that such v exist (λ = 2, ω ≈ 0.0327, v near 4cos2πx+0.029cos6πx). So (A2) seems to be a real condition."
*A remark for later work, not proved:* in both tests that I made (Sections 6 and 7, potentials that are not reflection symmetric) the constants c_ς of (3.4) are the same for all eigenvalues, modulo ωZ+Z. If this is true in general, the additional resonance in the hidden case sits at ‖x+y−c_\*+jω‖ ≈ 0 with a constant c_\* ≡ 2a₀+c₊+c₋, and (A2) could perhaps be dropped with c_\* in the place of c_r.

---

## 3. Answers to the special questions

**(a) Corollary 3.** Yes: (A1) and (A2) are proved for *every* ω ∈ DC_♯, in each of the three classes.
- *(i), (A1).* [V2, 18.4 (iii)] gives slope 2π on [h₂/2,h₂] for all e with dist(e,Σ) ≤ 5, uniformly in ω, for λ ≥ λ₀(v₀); so 5 is admissible, and all bounded gaps are shorter than 4 ([V2, 18.4 (iv)]).
- *(i), (A2).* λ₂(v₀) is chosen after s₁, and s₁ depends only on v₀; the error O(1/λ) is uniform in ω. So λ₂ does not depend on ω.
- *"At most two zeros, counted with multiplicity"* is used correctly. It implies: v₀ is not constant; for E′ ∈ 𝖱 there are exactly two zeros; critical points are nondegenerate, there are exactly two of them per period, and no critical value lies inside 𝖱. At the end points of 𝖱 (critical values) the real double zero is the point where complex zeros could come close to the real axis; this is excluded in [V2, 18.4 (i)] by Hurwitz's theorem (a third and a fourth zero near x₀ would contradict multiplicity 2). For complex E′ near 𝖱 the slope of G(E′,·) at heights in [h₂/2,h₂] is a multiple of 2π, continuous in E′, and 2π for real E′; so it is 2π. For E′ = s±iδ exactly one of the two zeros moves into the upper half-plane, and the winding number on the real axis is 0, because Im(v₀−(s±iδ)) is a nonzero constant there. This gives ∂G₀/∂e₂ = −π(x₊+x₋)′.
- *(ii)* K and λ are fixed first, then κ. The bound max_{|e|≤1}|Σb_k𝗀_k′| ≥ c𝖻 is uniform in ω ∈ [0,1] and λ′ by compactness, because the 𝗀_k′ have exact degree k−2 for all these parameters. So κ = κ(λ,K) does not depend on ω. The case K ≤ 1 is trivial (v is even after a translation).
- *(iii)* is immediate from [V2, 18.3] and the definition of (A2).
- *Quotations:* [V2, Theorem 2, Theorem 3, 18.1, 18.3, 18.4] are quoted correctly and with the right hypotheses, up to F3. I re-derived 18.1–18.4.

**(b) Proposition 9.1.** Yes. The set 𝖥 is the zero set in [0,1) of one function 𝖣_j, where j can be taken as the smallest index with 𝖣_j ≢ 0. It is finite and depends on v₁, v₂ only, not on θ, U, C_int, E, δ or ε₀. In Corollary 4 the full exceptional set of ω is 𝖥+Z, the complement of DC_♯, and the null set from S, which depends on U and θ, as the text says.

**(c) Corollary 4.** Proved for all pairs, including mixed ones and v₁ = v₂. Cases 1 and 2 are complementary. Case 1 needs only 𝔄_♯(v₁) = DC_♯. Case 2 needs that v₁ attains its maximum at one point only; this is true in (i) (a maximum is a zero of order 2 of v₀−max v₀) and in (ii), (iii) (|f′| ≤ ¼, |f″| ≤ ½, so there are only two critical points). The classes fit: with R = ⌈C_int(M²+log C_int)⌉ one has |U−U_R| ≤ e^{−M²} and at most (2M+2R+1)^{C_int} ≤ (2M+1)^{C′} patterns, so 𝒱(C_int) ⊂ 𝒰_∞(C′) with C′ = C′(C_int). (S.1) with K = R implies (1.6), since (log(1+|m|))^q ≤ |m|^c for large |m|. The bracket on the growth exponent p is correct.

**(d) The supplement.** All steps are correct, see 4.4 below. The null set of ω in Theorem S1 depends on θ, U, W, but not on n and K, because F = limsup F_N is defined without them, and the class index i runs through a countable set. 100c = ε₁/2 < 1. Corollary S2 holds for *every* θ, because the ω-section of F is a null set for every θ.

**(e) Remarks.** The explicit solutions in Remark (1) of 1.3 are correct in all three cases; I checked them by hand and by computation (residual ≤ 10⁻¹³ for p = 0, 1, −3, 5, reflection symmetric and not). (1.8) and (1.9) are correct. Remark (iv) in 1.2: see F5. I did not find such an example in the literature; none of the papers on type I operators that I read says whether the phase offset can be constant for a non-even potential.

**(f) Literature.** I did not find Theorem 1 or Corollary 4 in the literature. The closest result is BK, Theorems 2.2 and 2.3 (large coupling, a set of frequencies of positive measure removed). The credit is fair apart from the omissions in F4. See Section 8.

---

## 4. Record of the line-by-line check

**4.1 Section 3 and [V2, 12, 13].**
- Lemma 3.1: the intervals j+Λ_i that belong to one disc are disjoint: for i = i′ by the Diophantine condition, for i ≠ i′ by (ii). Parts (1), (3), (4) of the proof of [V2, 12.1] do not use that only one block occurs. The factor q = 2 gives the total slope increase 4π, so both break points lie in the interval.
- (3.5), (3.6): the two sharpened forms follow from the proofs in V2 as indicated; the losses of the parts of Λ outside 𝖡₀ are ≥ −K.
- (3.7): 𝖲A𝖲 = A^{−1}, reversal of the order of the factors; correct also for the reflected block −Λ.
- Lemma 3.2: with e₁ = e₀+2iC₁₅η_m one has y₊−y₋ ≥ c₂·2C₁₅η_m = 16η_m, and Lemma 3.1 would give < 8η_m. The hypotheses of Lemma 3.1 hold (H = 20M₃, M₁ = γm, η = 4η_m). Part (b) is correct also if both centres are equal; this is used in Lemma 4.3 (d).
- Lemma 3.3: ‖(n₁−n₂−j)ω‖ ≥ c·exp(−1.01m^κ) against e^{−3m^κ}; the integers k in the congruences are constant on the small squares.

**4.2 Sections 4.1–4.3.**
- Lemma 4.1: compactness; ν(𝒮_m) by covering with ≤ Cr_*^{−2} squares; the discriminant is (𝒩−1+c₊−c₋)²+O(η_m^α). Markov's inequality gives |[0,1]∖𝒯(m₁)| → 0.
- Lemma 4.2: (0) is the definition of 𝒮_m, or Lemma 3.3 (b) with |j| ≤ 3exp(m^κ). (a): the iteration counts are right, and the intervals [m³,½exp(m^κ)] cover all large integers. (b): the argument with the largest m with e ∈ 𝒮_m is correct: for m+1 the estimate (4.2) is already proved, and |ψ(n₀)|² ≤ μ_{n₀}^x(𝒮_m) is a contradiction.
- Lemma 4.3 (a), (b): direct from (4.2). (c): Wronskian identity 𝖶(n)−𝖶(n−1) = (e_a−e_b)ψ_aψ_b, |𝖶| ≤ δ₀, propagation over 300m sites, orthogonality; correct.
- (d), Step 1: completeness of (ψ_b) (Lemma 4.2 (a)) gives (h(x)−e)χ = −(v′−g)ψ; the sum over b converges because 𝗅(k+R) grows more slowly than every power of R. Step 2: correct. Step 3: |φ(n_a)| ≥ (1600m)^{−1/2}, |φ| ≤ 2. Step 4: the point (θ,e) lies in the compact set covered by 𝔑_{m₂}, and δ(1+|g|) ≤ r_*(m₂), so (3.5) applies also at the shifted point; P_z² = disc+4P; e ∉ 𝒮_{m₂} by Lemma 4.2 (b) for m₂ ≥ m₁; in the case (R) Lemma 3.2 (b) with both centres equal, and |2n_a−j| ≤ 3exp(m₂^κ). The order of the constants is C₂₃ → C₂₄ → C₂₅ ≥ max(2C₂₄+4,C₂₄+5) → C₂₆ → C₂₇ → C₂₂; no constant is used before it is chosen.

**4.3 Section 9.**
- (9.1): sign and factor correct; a is holomorphic on the connected set 𝒪, so a′ = 0 on 𝒪∩R means that a is constant.
- 9.2: see 3 (a). G₀(s+iδ)−G₀(s−iδ) = −2πδ(x₊+x₋)′+O(δ²), and the difference quotient with 2δ gives −π(x₊+x₋)′. If x₊+x₋ = c_r on an interval, then v₀(c_r−x) = v₀(x) by analyticity.
- 9.3: decomposition v = v₀+g_s+g_a with ĝ_a(±k) = ±ib_k; |T| ≥ 3 and ‖(e−h^{(ζ)})^{−1}‖ ≤ 1; winding number 0. (9.2): the bracket m𝖦−τ(·+ω)𝖦(·+ω) is (1−στ)^{−1}−στ(1−στ)^{−1} = 1. (9.3): D_n contains one factor 𝗐, products of q ≥ 3 factors contribute at most e^{k−q}, so the leading term of 𝗀_k is −λ′^{−k}e^{k−1}; the coefficients are real by the symmetry n → −n of the paths. The errors are O(𝖻κ) also after differentiation in e by Cauchy's estimate.
- Prop. 9.1: I″(0) = −½Σ_{i,k}(s_i−s_k)²∫u′²u^{q−2}; paths with q = j−1 zero steps do not close; K_{j,j−2} > 0 for j ≥ 4. The triangular induction gives (9.4), hence (9.5). Near the maximum 𝖭(s) = 2 by Cauchy–Schwarz and ρ₁ρ₂ → 4; {𝖻,𝖻′} = {𝖺,𝖺′}; analytic continuation gives ṽ(τx+c) = v(x). The case of a degenerate maximum (order 2p) is covered.
- 9.5: see 3 (c). 9.6 (1): conj w̃(E₀−z̄) = w(z)−iπ, ã(E₀−z) = τa(z)+const, and ς̃ = −τς give [V2, (16.1)] with E = E₀, μ = τ; correct for τ = ±1. 9.6 (2) is correct.

**4.4 The supplement S.**
- Examples: (i)–(iv) and the statement that (1+|d|)^{−p} is in no class 𝒰_∞ are correct.
- S2: the chain 2 → 15/8 → 13/8 ≥ 3/2 and 3/2 → 5/4 → 9/8 > 1 works. 𝒰(C_int) is used in [V2, 4–9] only where S says. The sets F_N are defined by explicit conditions, so their measurability does not need that of Ω_𝗊.
- S3: the annuli are disjoint, and more than i^{4/5} of them exist; (5.2) is applied four times inside the annulus (4(M₄+1) ≤ 5M₄); the approximate eigenvalue is within δ_K of E, so it is in 𝓔(ω), and [V2, 8.1 (ii)] applies with i in place of N; (i+1)^{100} ≤ 4i^{100} closes the gaps between the scales. N₀ does not depend on E, ψ, y.
- S4: #𝖩_N ≤ 2(N^{100}+1)²; the double sum is ≤ exp(−γ₃N^{ε₁}/8); N₁^{100c} ≤ N₀^{100c}+(2|n|)^{100c} because 100c < 1; the polynomial factor is absorbed. See F1.
- Corollary S2: K′ = K∩[−E_max+c₀,E_max−c₀] is a compact subset of the interior of 𝓔(ω); the statements on moments and on initial states follow. The remark after S2 is consistent with (7.2)_M.
- S5 (3): the null set depends on δ, in agreement with the order of the quantifiers.

**4.5 Sections 0, 1.2–1.4, 10.** All remarks were re-derived, among them: gaps < 4; (iii) of 1.2; ‖½+jω‖ ≥ ½‖2jω‖; v̂ = λ(sin2πx+εsin4πx) is odd and not reflection symmetric; the computation for the Cai–Yu potentials (eigenvalues −W_E/2 and −b²/(2W_E); v₀−E′ = 0 is a trigonometric equation of degree 1, so there are at most two zeros). The paragraph "Where the hypotheses are used" is accurate. Exceptions: F2, F4.

---

## 5. Second derivation of the most critical step, Lemma 4.3 (d)

I regard Lemma 4.3 (d) as the most critical step. The following proof keeps the energy fixed. It needs no Taylor expansion in e and no bound for P_e.

Let m = 𝗅(k), ψ = ψ_a, e = e_a, g = g_a, |n_a| ≤ k, and let χ be as in Step 1 of the text: ‖χ‖ ≤ e^{C₂₄m}, (h(x)−e)χ = −(v′−g)ψ. Let t = e^{−C₂₅m} with C₂₅ ≥ C₂₄+4, and φ = ψ+tχ. Since h(x+t)−h(x) = tv′+O(t²) as a multiplication operator,

  (h(x+t)−e)φ = t[(h(x)−e)χ+v′ψ]+O(t²(1+‖χ‖)) = t·gψ+O(t²e^{C₂₄m}).

Let m₂ = C₂₆m, γC₂₆ ≥ 2C₂₅+2, and let H₀, H_t be the losses of 𝖡_{n_a}^{(m₂)} at (x,e) and at (x+t,e). We have |φ(n_a)| ≥ (1600m)^{−1/2} and |φ| ≤ 2, and K_{m₂} = C₀(log(m₂+2))^{A₀} is small compared with m^{1/2}. So (3.6) gives for m ≥ C₂₂

  e^{−H₀} ≤ e^{m^{1/2}}e^{−γm₂}, e^{−H_t} ≤ e^{m^{1/2}}(e^{−γm₂}+t|g|+t²e^{C₂₄m}).

So 𝖡₀ is bad at (θ,e), θ ≡ x+n_aω; let P be the polynomial of a centre 𝔠 ∈ 𝔑_{m₂} at distance ≤ r_*. By (3.5), at (θ,e) and at (θ+t,e), |P(θ,e)| ≤ e^{−H₀+Cm^κ} and |P(θ+t,e)| ≤ e^{−H_t+Cm^κ}; for (3.5) the window need not be bad at (θ+t,e). P(·,e) is monic of degree n₀ ∈ {1,2}, so P(θ+t,e)−P(θ,e) = tP_z(θ,e)+(n₀−1)t². Hence

  |P_z(θ,e)| ≤ t^{−1}(|P(θ+t,e)|+|P(θ,e)|)+t ≤ e^{2m^{1/2}}|g|+e^{−2m}.

With (4.5), |P_z(θ,e)| ≥ ½exp(−m₂^{2κ}), and 2κ < ½ this gives |g| ≥ e^{−3m^{1/2}} ≥ e^{−m} for m ≥ C₂₂. ∎

(4.5) itself is where the choice of the phase enters: in the case (N) through e ∉ 𝒮_{m₂} (the discriminant), in the case (R) through ‖2x−c_r+jω‖ ≥ exp(−m₂^{2κ}). Both were checked separately.

---

## 6. Attempts to break the statements (numerics, not proof)

- *Label relation (3.4) with the offset a.* v = 5(cos2πx+0.1sin4πx), golden mean, box of 5001 sites, 4601 eigenpairs with |n_a| ≤ 2300, a(e) computed from 𝓦 at two heights. For **all** pairs x+n_aω ≡ s(𝒩(e_a)−1)/2+a(e_a)+c_s+jω (mod 1), with s = sign g_a, |j| ≤ 4 and one constant c_s for each type; the error is ≤ 1.2·10⁻⁶, the accuracy of the computed 𝒩. Without a(e) the relation fails by up to 0.062. This confirms (3.4), Lemma 3.2 (a) and the role of a for a potential that is not reflection symmetric.
- *Slopes.* In the same example min|g_a| over |n_a| ≤ k is 0.062 (k = 100), 0.021 (k = 1000), 0.0013 (k = 2300); no conflict with (d).
- *(9.1), 9.2.* v₀ = cos2πx+0.1sin4πx, s = 0: λ∂ℓ/∂e₂ = −0.209275, −0.208392, −0.208336, −0.208334 for λ = 5, 20, 100, 400; −π(x₊+x₋)′ = −0.208333. For even v the derivative is 0 up to 10⁻¹⁴.
- *(9.2), (9.3).* 𝗀_k real, exact degree k−1, leading coefficient −λ′^{−k} (60 digits, k ≤ 9). The first-order formula for Im ∂𝓦/∂e holds with an error O(κ²) at heights where L(e,·) has the slope 2π (λ = 1.5, y = 0.12 and 0.18, κ = 0.03, 0.01, 0.003, 0.001: error/κ² converges, for instance 1.065, 0.971, 0.937, 0.927). At y = 0.3 and κ ≥ 0.03 the harmonics of f dominate; the hypothesis is violated there, and the formula fails, as it must.
- *Prop. 9.1.* The formulas for 𝖬_j(0) and 𝖬_j″(0) were confirmed for j ≤ 8 (K_{j,j−2} = 4, 20, 60, 140, 280 for j = 4,…,8).
- *Cai–Yu potentials* (λ = 6, μ = 2.5, b = 0.3): ℓ(E)−log|W_E| and a(E)−(2π)^{−1}arg W_E are constant up to 10⁻¹⁵ on the range of v.
- *Explicit solutions* of Remark (1) in 1.3: residual ≤ 10⁻¹³. *Section 0:* see F2 (a), (b).

---

## 7. The hidden case: numerical evidence for F5 (not proof)

*Why one should expect it.* For v̌(x) = v(−x) one has a_{v̌} = −a_v+const. So for v = g+β, g even and β odd, the map β ↦ a_{g+β} is odd. Its linear part at g = 2λcos2πx is b ↦ Σb_k𝗀_k, which is triangular with nonzero diagonal by (9.3). If its determinant changes sign along a family of even potentials g_d, there is a kernel at some d_*, and a branch of solutions of "a_v is constant" with β ≠ 0 should bifurcate there (Crandall–Rabinowitz; the Fredholm property is heuristic here).

*What I found* for g_d = 4cos2πx+2d·cos6πx (λ = 2):
- At ω = 0.03 there are sign changes, and the smallest singular value tends to 0, for d_* ≈ 0.00669, 0.00963, 0.01436, 0.0224. First zero for ω = 0.02: 0.0026403; for ω = 0.015: 0.0014142 (the same digits for different strips h and numbers K of harmonics). The second zero can be followed in ω: 0.0116, 0.0139, 0.0165, about 0.0232 at ω = 0.032, 0.034, 0.036, 0.040; at ω = 0.044 a zero is seen at about 0.0323 (smallest singular value 4·10⁻⁷). For the golden mean the smallest singular value at the cosine stays away from 0 (λσ_min = 0.26).
- Newton's method finds non-symmetric solutions, with d(s)−d_* proportional to s² for small s: at ω = 0.03266057073 (≈ [0;30,1,1,1,…], badly approximable up to the rounding) d_* = 0.0122986 and (d(s)−d_*)/s² = 0.897, 0.894, 0.885, 0.968 for s = 0.005, 0.01, 0.02, 0.05. The last of these solutions is

  v(x) = 4cos2πx+2d·cos6πx+2Σ_{k odd}b_k·sin2πkx, d = 0.0147184915,
  b₁ = −1.05015498·10⁻⁵, b₃ = −3.82493797·10⁻⁵, b₅ = 4.29084639·10⁻⁵, b₇ = −1.13567947·10⁻⁵, b₉ = 1.27432597·10⁻⁶, b₁₁ = −6.597·10⁻⁸, b₁₃ = 6.09·10⁻¹⁰, b₁₅ = 1.24·10⁻¹⁰, …

  (the program t22_irr.py computes all digits).
- *Independent check* with plain transfer matrices in extended precision, six complex energies, y = 0.18 and 0.21: |L(e,y)−L(e,−y)| ≤ 2·10⁻¹⁵, mostly ≈ 10⁻¹⁸, for this v, but 10⁻⁶ to 2·10⁻⁴ if b₅ is replaced by 0.
- *On the real axis* (601 energies in [−6.03,6.03], which contains the spectrum): slope of L(E,·) exactly 2π on [0.18,0.20], ℓ(E) ≥ log2−0.0037 > 0. So by [V2, 18.2] the potential is supercritical with acceleration one. The oscillation max a−min a on this interval is 6.7·10⁻⁶, 4.8·10⁻¹⁰, 6.6·10⁻¹³, 1.2·10⁻¹³ if the odd part is cut off at k = 15, 25, 35, 45, but 1.7·10⁻⁴ if b₅ is replaced by 0.
- *(A1) holds numerically:* the spectrum lies in [−5.74,5.74], its largest gap has the length 0.561, and L(e,·) has the slope 2π on [0.18,0.20] at all 6766 test points e with dist(e,[−5.74,5.74]) ≤ 0.6.
- *Not reflection symmetric:* the fifth harmonic is purely odd (b₅ ≠ 0, no cos10πx term), while the first one is almost purely even (b₁/2 ≈ −5·10⁻⁶); a reflection v(c_r−x) = v(x) would need phases φ₅ ≡ 5φ₁ mod π.
- For this v the label relation of Section 6 holds with a ≡ 0 and c₊ ≡ c₋ ≡ 0 up to 6·10⁻⁷ (4403 eigenpairs, median error 2·10⁻⁷). Errors between 10⁻⁵ and 10⁻³ occur only for the 6 % of the pairs that lie in extremely narrow bands (distance to the next eigenvalue < 2·10⁻¹⁰, |g_a| < 4·10⁻⁷), where double precision does not resolve 𝒩(e_a).

I have no proof of existence. A computer-assisted proof (Newton–Kantorovich in a space of analytic functions) looks possible.

---

## 8. Literature

*Read at the places named, and the quotations in Section 10 of the text are correct:* Bourgain–Kachkovskiy, arXiv:1811.09692v2 (24 Dec 2018), Definition 2.1, Theorems 2.2, 2.3, Remark 2.4, Theorem 5.1, Remark 5.2. Avila, arXiv:0905.3902v1 (25 May 2009), Section 1.3. Ge–Jitomirskaya, arXiv:2407.08866v3 (29 Nov 2026), Theorems 1.6, 1.11. Fan–Li–Zhou, arXiv:2612.44182v1 (28 Dec 2026), Theorem 1.1, Appendix B. Han–Schlag, arXiv:2212.05988v2 (4 Jan 2023), Theorem 1.6. Goldstein–Schlag, arXiv:math-ph/0501005v2 (27 Sep 2005), the places used in [V2, (Q7)]. Avila–Jitomirskaya, arXiv:0805.1761v1 (12 May 2008), Theorem 1.2 (used only in V1; quoted correctly there). The further papers in F4 were read at the places named in F4.

*Not read:* Ge–You–Zhao, "The Arithmetic Version of the Frequency Transition Conjecture", Peking Math. J. 5 (2022) 349–364: not openly available, not found on arXiv; I saw bibliographic data only. Klein–Nguyen, arXiv:1212.5638v1 and arXiv:1311.4220v2: listings only (random potentials). The preprint of Bourgain, Jitomirskaya and Kachkovskiy that BK announce as [11] was not found.

*Search* (30 Dec 2026: about 15 queries on arXiv, the search repeated later that day; the 26 papers citing BK in an index; Hexagon): for two interacting quasi-periodic particles in analytic potentials I found no rigorous localization theorem other than BK. The other hits are physics papers (numerics) or concern random or special non-smooth potentials, or fermionic chains. As far as I can see Theorem 1 and Corollary 4 are new.

---

## 9. Other reports (opened after my verdicts were fixed)

- The author's list of corrections to V2 contains F1.
- Audit B (Sections 5–8 of the text) contains F2 (a) as its R2.
- Audit A (Sections 1–4 of the text) gives VALID for all items of my second reading. It contains F2 (a) as its Finding 1 and F2 (d) as its R7, and the example for (A1) in F2 (b) is its test 5. It has another second proof of Lemma 4.3 (d), by exact formulas for the box determinant and its derivatives. I read this proof and found it correct. So there are now three proofs of (d).
- `AUDIT-C-GENERAL-POTENTIALS.md` (version 2 of V2): its R1 led me to F2 (c), and its R2 overlaps with F4 (d).

No verdict in these reports contradicts mine. The text cites version 1 of V2, and I checked version 1.

## 10. What I did not check

- Section 2, Proposition 3.4, Lemma 4.4 and Sections 5–8 of the text (read, not re-derived; not my part); hence Theorem 1 and Corollary 2 as such, which enter Corollary 4, Case 1.
- [V2, Part I] and [V2, 14–17] were read; I compared their statements and hypotheses with their use in Section 9 and in S, but did not re-derive all of them.
- P413 and the comparison with it in the last paragraph of Section 10.
- Existence of hidden potentials (Section 7) and failure of (A1) in the example of F2 (b) are numerical evidence, not proved.
