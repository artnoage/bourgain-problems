*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026 (UTC), that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-ONE-EXCEPTIONAL-ENERGY.md`: Sections 8 to 11, a text for the sheet of the problem, and Section 6 as second reader. It found no gap. Findings 6 to 8 concern the wording of the note and are carried out in the published version. Findings 1 to 5 concern a text that the author had proposed for the sheet of the problem; it was not published. In consequence (ii) of this text a necessary condition, min v₀ ≤ s, was missing. The published sheet has a shorter text, which contains this condition and takes account of findings 2 to 5. The programs are in `checks/one-exceptional-energy-3`. sha256 of the original report: 75a8cdcdfbb0ed1cefa8e7c064b1818998575c7ef16f7492adb311a21a41f5e8.*

# Audit of `NOTE-ONE-EXCEPTIONAL-ENERGY.md`, Sections 8 to 11, and of a text for the sheet of the problem (auditor 3 of 3)

31 December 2026. Part: Sections 8, 9, 10, 11 line by line; the sheet text; Section 6 as second reader. The whole text was read twice.

**Objects (hashes checked).** `NOTE-ONE-EXCEPTIONAL-ENERGY.md` in the audited version, 120171 bytes, sha256 00bdeee548b344324e79b3c3cdbd4bd4a5c9dde3ac018a343136397b052ac330. The text that the author proposed for the sheet of the problem ("Theorem 8"), 2490 bytes, sha256 795ad1d3b5c246e43c665638ef5328eaef397669d2675d686987304ce1ad57af; below it is called "the sheet". The files used for [H] (`NOTE-ANY-ACCELERATION.md`), [GP2] (`NOTE-GENERAL-POTENTIALS-2.md`) and for the sheet before the addition of Theorem 8 are identical (sha256) with the public files before the additions of 31 December 2026. I did not see any check that was made for the author.

## 1. Result in a few lines

- **The proofs in my part are right. I found no gap.** Theorem S and Corollaries 1, 2, 3 follow as claimed (from Sections 1 to 5 and 7, which I only read, and from [H], [GP2]).
- **Known omission on the sheet:** in consequence (ii) the condition min v₀ ≤ s is missing; without it the statement is false. The author knows this and will correct it. The note has the condition.
- All other findings are minor: two sentences in Section 11, wording and completeness of the sheet, cosmetic points.

## 2. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 6.1 (second reader) | VALID |
| Proposition 6.2 (second reader) | VALID |
| Lemma 8.1 | VALID |
| Lemma 8.2 (transfer) | VALID |
| Lemma 8.3 (densities) | VALID |
| Lemma 9.1 | VALID |
| End of the proof of Theorem 2.1 (Section 9) | VALID |
| Lemma 10.1 | VALID |
| Theorem S, derived from Theorem 2.1, with the formula "in other words" | VALID |
| Corollary 1 (a), (b1), (b2), (b3) | VALID |
| Corollary 2 | VALID |
| Corollary 3 | VALID |
| Section 1.2 (comparison with [BK], [GP2]) and Section 11 | VALID WITH MINOR FIXES |
| Sheet, Theorem 8 | VALID WITH MINOR FIXES |
| Sheet, consequence (i) | VALID WITH MINOR FIXES |
| Sheet, consequence (ii) | VALID WITH MINOR FIXES (one of them is necessary: the known missing condition min v₀ ≤ s, finding 1; without it the statement is false) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

## 3. Findings

**Finding 1 (sheet, consequence (ii); known; a necessary correction).** The sheet says only "let s < max v₀"; the condition min v₀ ≤ s of Corollary 3 is missing. Without it the statement is false: for v₀ = cos2πx, s = −2 (or any s < −1) and large λ it would claim localization at E₀ = 0 for every pair of phases, against the example after Theorem 1 of the same sheet. I had found this independently before I was told that it is known. With the condition, (ii) is Corollary 3 and right. The note states the condition, and its proof uses it at two places in 10.4 ("because it has a zero", "This contradicts s₊ ≥ min v₀").  
*Remark.* I have not seen the corrected text of the sheet; findings 1 to 5 are about the text that was proposed.

**Finding 2 (sheet, quantifiers; minor).** "for almost every ω there is localization, for small interactions" can be read as one null set of ω for all θ and U, and it does not say for which phases. Proved is the statement in the sense of Theorem 7: every pair of phases, every U of the class, almost every ω with sup|U| ≤ ε₀(ω,1). Say this once for (i) and (ii).

**Finding 3 (sheet, last paragraph; minor).** "By analytic continuation the resonance forces the two densities of states to be mirror images of each other" is proved only if both accelerations are one at the energies in question. Add this condition.

**Finding 4 (sheet, notation; minor).** v̂_i(k) is not defined on the sheet: say "Fourier coefficients". In the comment for the text after Theorem 7: "for acceleration one it has at most one element" is true for almost every ω: add this.

**Finding 5 (sheet, list of necessary changes; minor, but the sheet would contradict itself).** (a) The list omits the introduction of "Our progress", which says "up to finitely many energies, if the acceleration of Avila is 1 on the spectrum (Theorem 3)"; now it is at most one energy. (b) "What stays open" names "the exceptional energies of Theorem 3"; for a.e. ω only E₀ is left. (c) The proposed addition "at energies where one of the accelerations is at least 2" is ambiguous (energies of one or of two particles?). (d) The label paragraph needs the status of Theorem 8, and the list of files its file. (e) Optional: after Theorem 7, "this can happen only at finitely many energies (Theorem 3)" stays true, but one can add "and for almost every ω at most at one (Theorem 8)".

*Corrected text of the sheet for findings 1 to 5:*

```latex
\emph{Theorem 8 (acceleration one leaves at most one exceptional energy).} Let \(v_1,v_2\), \(\mathfrak G\) and \(\mathbb E(\omega)\) be as in Theorem~7, and \(E_0=\int_0^1v_1+\int_0^1v_2\). For almost every \(\omega\in\mathfrak G\) the following holds: if \(E\in\mathbb E(\omega)\) and \(E\ne E_0\), then there is an energy \(e\) in the spectrum of the first one-particle operator, with \(E-e\) in the spectrum of the second, such that the acceleration of the first operator at \(e\) or that of the second at \(E-e\) is at least \(2\). In particular, for almost every \(\omega\in\mathfrak G\) for which both accelerations are \(1\) on the spectra, \(\mathbb E(\omega)\subset\{E_0\}\); and \(\mathbb E(\omega)=\emptyset\), if in addition \(v_1\) and \(E_0-v_2\) have different distributions under Lebesgue measure, or if the Fourier coefficients satisfy \(|\hat v_1(k)|\ne|\hat v_2(k)|\) for some \(k\ne0\).

Two consequences. Localization is meant here in the sense of Theorem~7: for every pair of phases, every \(U\) as there and almost every \(\omega\) with \(\sup|U|\le\varepsilon_0(\omega,1)\). (i) If \(v_1=v_2=2a\cos2\pi x/(1-b\cos2\pi x)\), \(0<|b|<\tfrac12\), \(|a|>(1-b^2)/(1-2|b|)\), then \(\mathbb E(\omega)=\emptyset\) for almost every \(\omega\), and there is localization at all energies. (ii) Let \(v_1=v_2=\lambda v_0\) with \(v_0\) real analytic and \(1\)-periodic, let the maximum of \(v_0\) be nondegenerate and attained only once in a period, and let \(\min v_0\le s<\max v_0\) be such that \(v_0-t\) has at most two zeros in a period (with multiplicity) for every \(t\in[s,\max v_0]\). Then for \(\lambda\ge\lambda_1(v_0,s)\) and almost every \(\omega\) no energy \(E\ge\lambda(\max v_0+s)+2\) belongs to \(\mathbb E(\omega)\); so there is localization at all energies \(E\ge\lambda(\max v_0+s)+3\), whatever the acceleration is at other energies. If the minimum of \(v_0\) is nondegenerate and attained only once, the same is true at the lower end, for \(E\le\lambda(\min v_0+s')-3\), if \(\min v_0<s'\le\max v_0\) and \(v_0-t\) has at most two zeros for every \(t\in[\min v_0,s']\).

The proof compares the two one-particle operators near an energy where they are in resonance. If both accelerations are one there, the resonance forces, by analytic continuation, the two densities of states to be mirror images of each other, and the first moment of the density of states gives \(E=E_0\).

% After Theorem 7: "It is open whether \(\mathbb E(\omega)\) is always finite; if both accelerations are \(1\) on the spectra, it has at most one element for almost every \(\omega\) (Theorem~8)."
% "Our progress", second paragraph: "... the answer is yes, up to at most one energy, \(\int v_1+\int v_2\), if the acceleration of Avila is \(1\) on the spectrum (Theorems~3 and~8), ..."
% "What stays open": "whether the exceptional set of Theorem~7 is always finite if one of the accelerations is at least \(2\) somewhere on the spectra, and localization in it; the exceptional energy \(E_0\) of Theorem~8 for potentials that Theorem~5 does not cover; ..."
% Label paragraph: status of Theorem 8. List of files: Theorem~8: NOTE-ONE-EXCEPTIONAL-ENERGY.md.
```

**Finding 6 (11.2, last sentence; fairness; minor).** "it gives also the signs of the velocities, which are essential here" suggests that this is not in the paper of Ge and Jitomirskaya. It is: arXiv:2612.25132v1, Section 1.3 ("angular velocities ν_j of the phases. There are k of each sign") and Lemma 5.2 (ν_j ≠ 0, "with k velocities of each sign"). *Corrected text:* "…, and it gives also the opposite signs of the two velocities, which are essential here (in their paper this is contained in Lemma 5.2: κ₀ velocities of each sign)."

**Finding 7 (11.3 (b); minor).** "Localization at the energy E₀ for the symmetric pairs. For acceleration one and interactions that decay in |n₁−n₂| see the notes …" sounds as if this were known for all symmetric pairs of acceleration one. The named notes need more: exponential decay of the interaction, a condition on the gaps, a reflection symmetry or a phase offset that is not constant, and they are for almost every pair of phases. *Corrected text:* "In special cases (acceleration one, additional conditions on the potentials, exponentially decaying interactions, almost every pair of phases) see …; in general this is open."

**Finding 8 (cosmetic).**
- 1.2, after Corollary 3: "a part of the spectrum whose length is of the order λ" can be read as Lebesgue measure. Better: "an interval at the upper end of the spectrum whose length is of the order λ".
- 1.1: say that C_int and h₀ are fixed before ε₀(ω,δ), which depends on them (as in [H]).
- 1.2, "Relation to [GP2]": "the slope of L(e,·) is one" means the slope 2π on an interval of heights.
- 6.2, Step 6: μ₁(t) (a mass) has the same symbol as μ₁ = 1 of Section 5.
- 8.2: the frame of [H], 6.2, asks also for ρ ≤ y_b; this is true for large A, but not mentioned.

## 4. Answers to seven groups of questions, (a) to (g)

**(a) 8.1, the classes j.** The results of [H] are used within their hypotheses. Window system: 𝒞 = {0}, one point, distance ≥ M₃ = ⌈A^{0.35}⌉ ≥ 32κ from the ends of Λ̂^i, j_l = j_r = 0. Frame: |e₁|, |E−e₁| ≤ R₀−3; ρ = d⁴ ≤ r_\* = d³ ≤ 1; ρ ≤ y_b; s₀ = M₃𝔏^{−4A₀−20} ≥ κ; κ ≥ C₁₀(K+log M); ρ_κ ≤ Cκ²(d⁴+e^{−2γκ}) < r_\*/4, because d = exp(−C𝔏^{1/20}) and κ is a power of 𝔏. The one-point version (Lemma 5.1 (i) of [H]) needs that a confined component has over each s ∈ 𝖳 at most the point q_s; this is (ii) in the proof of 8.2 (b) and is right. The reflection h₂ = E−h_{v₂} changes only signs of entries.  
Result: the classes j are related for all regular energies e with |e−e₁| ≤ 2d⁵, d⁵ = exp(−O(𝔏^{1/20})), 𝔏 = log A. The energies that are not strictly regular have measure ≤ r₄^{1/2} = exp(−c𝔏^{A₀+20}). The error is |Ê¹−Ê²| ≤ exp(−A^{0.34}).

**(b) 8.2, densities.** The velocities satisfy a_b¹ = μa_b²+O(exp(−A^{0.4})) and a_j¹ = μa_j²+O(exp(−A^{0.32})) with the *same* μ, |μ| ≥ cσ. If μ is close to −1, both velocities change the sign, so the pair of signs (+,−) becomes (−,+); only the moduli enter the density. Hence 1/|a²| = |μ|/|a¹| up to the error, and |𝖽₂−|μ|𝖽₁| ≤ exp(−A^{0.3}) on 𝖲_A ⊂ (e₁−d⁵,e₁+d⁵), |𝖲_A| ≥ d⁵. There are no further elements of 𝒳_i(e) by Lemma 4.3. All right.

**(c) Section 9.** The domain D₊ (upper half disc with radius ϱ₀ about e_∞) and the point z₀ are fixed before A → ∞. The bound of the H^{1/2} norm of F_A does not depend on A, since |μ_A| ≤ 1. The harmonic measure of 𝖲′ is ≥ ½c(z₀)d⁵, and d⁵A^{0.3} = exp(0.3𝔏−O(𝔏^{1/20})) → ∞. So the argument is quantitative enough although the sets shrink to e_∞. It is *not* assumed that the spectra have positive measure or that ν_i is absolutely continuous: that ν_i has the density 𝖽_i on 𝖲_A is proved (Lemma 4.4 (c)), positive measure of S₁∩S₂ near e_∞ is a consequence, and singular parts of ν_i elsewhere are allowed, because F_A is in H^{1/2} (no singular inner factor in the denominator).  
That ℓ̃ is real on the real axis and L_i ≥ Re ℓ̃ also at complex energies is proved correctly in Lemma 3.1 (b), although L_i(e,y₁) and L_i(e,−y₁) may be different for complex e.  
Remark: the relation (7.1) of the classes j, with the error exp(−κ^{0.8}), would not be sufficient here, because d⁵κ^{0.8} → 0. So the transfer lemma in Section 8 is really needed.

**(d) Section 10.** Lemma 10.1 is right, also the count of paths for k = 4: 6 paths without zero step, 8 paths give ∫w², 4 paths give ∫w(x)w(x±ω)dx, one path gives ∫w⁴. I re-derived also the statement of [GP2], Lemma 18.9, that is used for (b3); its proof uses only what is quoted. Null sets: the set 𝖥 of frequencies in 𝖦₁ with 𝔼(ω) ≠ ∅, outside the null set of Theorem S, is *countable* under (b1), (b2) or (b3); so no measurability question arises there. "For a.e. ω ∈ 𝖦₁" means "outside a null set" and does not need that 𝖦₁ is measurable. It is a Borel set anyway: the acceleration is upper semicontinuous in (ω,e) for irrational ω, so the set of the ω with an e ∈ Σ_i(ω) of acceleration ≥ 2 is relatively closed.  
Corollary 2: the threshold is right: |𝖼| ≥ 2|a|(1−2|b|)/(1−|b|)−2|b| > 2 if and only if |a|(1−2|b|) > 1−b². Numerics in Section 7.  
Corollary 3: the number of zeros, the acceleration and the numbers are right. E ≥ λ(max v₀+s₊)+2 and e, E−e ≤ λmax v₀+2 give e, E−e ≥ λs₊, so both are within 2 of λ[s₊,max v₀] (this is the +2). E ≥ λ(max v₀+s₊)+3 has distance ≥ 1 from 𝔼(ω), so δ = 1 is possible (this is the +3).

**(e) "In other words".** Equivalent to the first form. If E ∈ 𝔼(ω) is in none of the last two sets, then all accelerations in question are ≥ 1 (L_i > 0 on the spectra) and not ≥ 2, so they are one. If E₀ belongs to one of the last two sets, the inclusion is trivial for E₀, and nothing is claimed on the measures; the text says exactly this. The hypothesis is never empty: E ∈ 𝔼(ω) implies S₁∩S₂ ≠ ∅ by (3.2), so there is no exceptional energy outside Σ₁(ω)+Σ₂(ω).

**(f) Comparisons.** [BK], Theorems 2.2 and 2.3 (arXiv:1811.09692v2), are quoted correctly, with the dependence of the frequency set on U, λ, θ. The comparison is fair; it also says what [BK] have and the note does not have (interactions that are not small). The comparison with [GP2], Theorems 2 and 3, Corollaries 4 and 5, is correct. Too strong or not quite fair are only the two sentences of findings 6 and 7.

**(g) Sheet.** Theorem 8 is Theorem S (first part) and Corollary 1 (a), (b1), (b2). Findings 1 to 5. A reader of the public file can resolve everything: [A], [BK], [GP2], [H] are defined, the named notes are public, and the arXiv numbers, versions and dates are right. The list of items of [H] in 11.1 is complete (compared with all places where [H] is cited).

## 5. What was re-derived (short)

**Section 6.** 6.1: q ∈ [d^{−6.9},d^{−7}] exists by (2.3), 3/q < cd⁶. 6.2: (1a) only 0 and n₁ are resonant; (1b), (1c) two eigenvalues, D₁ = u₁²+O(e^{−3γκ}); (1d) D₁ has exactly two zeros ζ, ζ̄, not real, |Im ζ| ≥ e^{−C|n₁|}. Step 3: (2λ⁰−s₁)² has an even number of zeros near ζ and D₁ an odd number; the exceptional set exp(−𝔏^{A₀+15}) of (B5) is much smaller than r₃³ = exp(−3𝔏^{A₀+10}). Step 5: the same parity on many circles and (H11) give |V| ≤ exp(−A^{0.385}). Step 6: lower bound by the Wronskian with the exact exponent, upper bound at the point where φ₁ has half of its mass on each side. (b): the two minima have a quotient in [½,2], because exp(−A^{0.38}) is much smaller than exp(−A^{0.02}).

**Section 8.** 8.1: at (X_j(e),e) only 0 is resonant; stability of losses for a perturbation e^{−2T₂}; gluing with an overlap ≥ 9κ, 9γκ ≥ 6(T₂+2)+3; uniqueness of Ê by the argument with orthonormal vectors in (1b), not by Lemma 2.3. 8.2 (b): (i) all windows have loss ≤ 7T₂+14, and T₂/κ, T₂/s₀, η, ηM₃/s₀ are ≤ 𝔏^{−4}; (iii) 0 and n_i have a distance ≥ ¾M₃ from the ends of n_i+Λ̂^i; the numbers k are the same by (7.2); (iv) Λ_p ≤ C𝔏, so the loss of the determinant is ≥ cM₃/𝔏 and the eigenvalue distance ≤ exp(−c′M₃/(𝔏𝗅_A²)). 8.3: the complement of 𝖲_A has measure ≤ 2exp(−(log k₀)²)+r₄^{1/2}+C exp(−𝔏^{A₀+15}) < d⁵; Lemma 4.5 is used with N₀ = N⁰ and with N₀ = M₃+20κ, both admissible.

**Section 9.** Thouless formula from [H], Lemma 3.7 (i), 3.4 (i), (3.3): the energies z and E−z are in the range of these lemmas. Lemma 9.1: re-derived, and proved a second time in another way (Section 6). Re F_A = ℓ̃′−|μ|ℓ̃′−(1−|μ|)ℓ̃′ = 0 and |Im F_A| = π|𝖽₂−|μ|𝖽₁| a.e. on 𝖲_A. The bound |𝗆_i|^{1/2} ≤ 2^{1/2}Re(i𝗆_i)^{1/2} and the mean value property at z₀+iε; Jensen's inequality on 𝖡.

**Section 10.** 10.3: 𝖢 = [[−𝖼,b],[−b,0]], tr 𝖢 = −𝖼, det 𝖢 = b²; L_B(y)−2πy is convex with a finite limit, so it is non-increasing; this gives the slope ≤ 2π and the lower bound for L(e). Centre of the range 2ab/(1−b²), mean (2a/b)(1−s)/s, quotient (1+s)/s ≠ 1. 10.4: Hurwitz (four zeros near a zero of order two), slope of G equal to π times the number of zeros, cone |b| ≤ |a|, slope in 2πZ, convexity. "every s₊ > M₁ is possible": right.

**A simplification of 10.3 (optional).** Near the spectrum ℓ̃(e) is the logarithm in 10.3 with 𝖼 = be+2a. In Corollary 2 S₂ = E−S₁, so ℓ̃₁ = ℓ̃₂ near e_∞ means (be+2a)² = (b(E−e)+2a)² for all e near e_∞, that is E = −4a/b. This is not in Σ+Σ, since |4a/b| > 2(2+2|a|/(1−|b|)) for the parameters of Corollary 2. So 𝔼(ω) = ∅ follows already from Proposition 7.3, without moments. (Independent check of Corollary 2.)

## 6. Second derivation of "approximate equality near e_∞ implies ν₁ = ν₂"

*(1) Lemma 9.1 again, without Egorov's theorem.* Let g = L_i−Re ℓ̃ on the closed upper half of D(e_∞,2ϱ₀), G = 𝗆_i−ℓ̃′. By Lemma 3.1 (b) g ≥ 0, and g = 0 on S_i; ∂\_xg = Re G, ∂\_yg = −Im G. For a.e. e ∈ S_i the function G has a finite limit α+iβ at e in every cone |x| ≤ Cy. Integrating from e to e+iy and then to e+x+iy we get g(e+x+iy) = αx−βy+o(y), uniformly for |x| ≤ Cy. As g ≥ 0, C|α| ≤ −β for every C. So α = 0. ∎ (The text uses that a.e. point of S_i is an accumulation point of S_i; here the positivity of g is used instead.)

*(2) Two constants for a bounded function.* Let P_i = i𝗆_i, so Re P_i > 0 for Im z > 0, and θ_i = (P_i−1)/(P_i+1), |θ_i| < 1, P_i = (1+θ_i)/(1−θ_i). Put

 N_A = i(1−θ₁)(1−θ₂)F_A = (1+θ₂)(1−θ₁)−|μ_A|(1+θ₁)(1−θ₂)−i(1−|μ_A|)ℓ̃′(1−θ₁)(1−θ₂).

This is a bounded holomorphic function on D₊: |N_A| ≤ e^a := 8+4sup_{D₊}|ℓ̃′|. For a.e. e ∈ 𝖲_A |N_A(e+i0)| ≤ 4|F_A(e+i0)| ≤ 16exp(−A^{0.3}). For bounded holomorphic functions log|N_A(z₀)| ≤ ∫log|N_A|dω₀ with the boundary values. So

 log|N_A(z₀)| ≤ a+ω₀(𝖲_A)(3−A^{0.3}) ≤ a+3−c(z₀)d⁵A^{0.3} → −∞.

As 1−θ_i(z₀) = 2/(P_i(z₀)+1) ≠ 0 does not depend on A, F_A(z₀) → 0 for every z₀ ∈ D₊.

*(3)* |μ_A| → 1 (Proposition 7.2), so 𝗆₁ = 𝗆₂ on D₊, then in the upper half plane, and ν₁ = ν₂ by Stieltjes inversion. ∎  
Only |𝖲_A|A^{0.3} → ∞ is needed. No shift by iε, no Egorov, no Jensen inequality for |F|^{1/2}.

## 7. Attempts to break the statements; numerics (evidence only, not a part of any proof)

- *Threshold of Corollary 2* (golden mean, 25 energies of the spectrum each): for (a,b) = (1.9,.25), (4.3,.4), (−4.3,.4), (2,−.25), (30,.45) L(e) agrees with the lower bound of 10.3 up to 2.1·10^{−5}, all slopes on (0,y₀) are 2π, and min L = 0.401, 1.152, 1.152, 0.456, 3.084. Outside of the region, (1.3,.25) and (2.0,.6), I still find L > 0 (min 0.040, 0.187) and acceleration one. So the condition is sufficient and not necessary; the note does not claim more.
- *Moments* (exact rational arithmetic, 40 random trigonometric polynomials): the formula for M₄, M_k(−w;ω) = (−1)^kM_k(w;ω) and the invariance under reflections for k ≤ 6: no mismatch.
- *Corollary 3*: v₀ = cos2πx+½cos4πx+0.3sin4πx (maxima M₂ = 1.558, M₁ = −0.354), λ = 20: acceleration 1 at all sampled energies of the spectrum with e/λ > M₁, acceleration 2 at all sampled energies where v₀−e/λ has four zeros.
- *Density Σ1/|velocity| over exactly two phases* (tested in the integrated form that follows from (4.3): the mean of ½|velocity| over the eigenfunctions is the measure |Σ| of the spectrum): 2λcos2πx, λ = 2: 3.9997±0.003 (exact value 4); 5cos2πx+0.6sin4πx: 6.3591±0.0016 against 6.3584; potential of Corollary 2 with (2.5,0.3): 6.9924±0.0023 against 6.9898. The two velocities have opposite signs.
- *Lemma 9.1*: |Re 𝗆(e+iε)−ℓ̃′(e)| has the medians 0.0025 and 0.0027 at ε = 10^{−3} for two potentials (24 random energies of the spectrum each).
- *Section 6 (b)*: the gap with the label n has size exp(−L|n|+O(1)), O(1) between −4 and 2, for |n| ≤ 14.
- I found no counterexample to a statement of the note. In Corollary 3 the condition s₊ ≥ min v₀ cannot be omitted (example in finding 1).

## 8. Quoted sources (read at the places cited)

[A] arXiv:0905.3902v1, Theorems 5 and 6 and the text of Section 1.3 for (A1) to (A4); [BK] arXiv:1811.09692v2, Theorems 2.2, 2.3, Section 2.2, Definition 2.1; Ge, Jitomirskaya, You, arXiv:2308.09321v1, Example 1.2, Definitions 1.1, 1.2; Ge, Jitomirskaya, arXiv:2612.25132v1, Theorem 1.2, Section 1.3, Proposition 5.1, Lemma 5.2; [GP2], Theorems 2, 3, Corollaries 4, 5, 11.2, 16.1, Proposition 17.1, 18.4, Lemma 18.9; [H], Sections 3 to 6, 8, 11. All quotations are correct, and the hypotheses hold where the results are used, also after the reflection of the energy of particle 2.

## 9. Limits of this audit

Sections 1 to 5 and 7 were read twice and I saw no error there, but they are the parts of the other auditors. The proofs in [H] and [GP2] were taken as given, except for the places named above. The numerics are not proofs. No search of the literature was made.
