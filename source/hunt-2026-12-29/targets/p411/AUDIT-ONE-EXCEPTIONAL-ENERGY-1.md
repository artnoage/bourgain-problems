*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026 (UTC), that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-ONE-EXCEPTIONAL-ENERGY.md`: Sections 1 to 4, and Section 9 as second reader. It found no gap and no mathematical error in the text. F1 concerns a text that the author had proposed for the sheet of the problem; it was not published. In consequence (ii) of this text a necessary condition, min v₀ ≤ s, was missing; the published sheet has it. F2 to F8 are carried out in the published version; in F8 the height is now called y_c. The numbers of lines refer to the audited version; in the published text they are larger by 2. The programs are in `checks/one-exceptional-energy-1`. sha256 of the original report: 513795665c26eacc1d82494358146beee88482596d4c096d2ff3ca3fd55cdfa5.*

# Audit of `NOTE-ONE-EXCEPTIONAL-ENERGY.md`, Sections 1 to 4, and Section 9 as second reader (auditor 1 of 3)

Auditor 1 (an AI agent), 31 December 2026. My part: Sections 1 to 4; as second reader Section 9.

**Object.** `NOTE-ONE-EXCEPTIONAL-ENERGY.md` in the audited version, 594 lines, sha256 00bdeee548b344324e79b3c3cdbd4bd4a5c9dde3ac018a343136397b052ac330 ("the text"); the text that the author proposed for the sheet of the problem ("Theorem 8"), sha256 795ad1d3b5c246e43c665638ef5328eaef397669d2675d686987304ce1ad57af ("the sheet").

**Background.** [H] = `NOTE-ANY-ACCELERATION.md` (sha256 514ba4bd…), [GP2] = `NOTE-GENERAL-POTENTIALS-2.md` (bd00343b…), both without the additions of 31 December 2026, and the sheet of the problem before the addition of Theorem 8 (b4ecf653…), called "the main sheet" below. Line numbers refer to these files. The letters are those of the text.

I did not look for reports of the other auditors or for checks that were made for the author.

## 1. Result

**I found no gap and no mathematical error in Sections 1 to 4 and in Section 9.** My part is VALID WITH MINOR FIXES. The fixes concern the wording; only one of them adds an argument, and it is one trivial sentence in the proof of (ω1).

**The sheet contains one wrong statement.** In consequence (ii) the condition s ≥ min v₀ of Corollary 3 is missing. Without it the statement is false, for instance for v₀ = cos2πx (finding F1). The repair is one inequality.

| Item | Verdict |
|---|---|
| Theorem S; Theorem 2.1 (given Sections 5 to 8) | VALID |
| Corollary 1 | VALID (\*) |
| Corollary 2 | VALID (\*) |
| Corollary 3 | VALID (\*) |
| 1.1, 1.2: quotations of [H], [BK], [GP2] | VALID |
| 2.1: the reduction h₂ = E−h_{v₂}, the order of the particles, Theorem S from Theorem 2.1 | VALID |
| 2.2: the condition on ω, (ω1) | VALID WITH MINOR FIXES (F2) |
| (H1) to (H11), as quotations of [H] | VALID |
| Lemma 2.2 | VALID |
| Lemma 2.3 | VALID |
| Formula (2.4) | VALID |
| (B1) to (B6), (3.1), the point e_∞ | VALID |
| Lemma 3.1 and (H3′) | VALID |
| Lemma 4.1 | VALID |
| Lemma 4.2 | VALID |
| Lemma 4.3 | VALID |
| Lemma 4.4 | VALID |
| Lemma 4.5 | VALID |
| Section 9: Thouless formula, Lemma 9.1, end of the proof of Theorem 2.1 | VALID |
| **My part as a whole** | **VALID WITH MINOR FIXES** |
| Sheet (not my part) | one error in (ii), see F1; the rest agrees with the text |

(\*) The proofs of the corollaries are in Section 10, which belongs to auditor 3. I read them line by line and recomputed them, and found nothing wrong.

I also read Sections 5 to 8, 10 and 11 line by line, several times, and found nothing wrong. I give no verdict on them.

## 2. Findings

**F1. Sheet, line 3, consequence (ii). Wrong as it stands; easy to repair.**

The sheet says: "let $`s<\max v_0`$ be such that $`v_0-t`$ has at most two zeros in a period (with multiplicity) for every $`t\in[s,\max v_0]`$. Then for $`\lambda\ge\lambda_1(v_0,s)`$ and almost every $`\omega`$ there is localization, for small interactions, at all energies $`E\ge\lambda(\max v_0+s)+3`$". Corollary 3 of the text has the condition s₊ ∈ [min v₀,max v₀), and its proof uses it in the last step (10.4, line 585: "This contradicts s₊ ≥ min v₀").

*Counterexample without this condition.* Let v₀(x) = cos2πx and s = −2. The hypothesis of the sheet is satisfied, because v₀−t has at most two zeros in a period for every real t. For λ ≥ max(λ₁,3) the sheet would give localization at all E ≥ λ(1−2)+3 = 3−λ, so also at E = 0. In the theorems of the sheet to which this refers (Theorems 3 and 7) localization is claimed for every pair of phases. But 0 ∈ 𝔼(ω) by [H], Proposition 11.5; and for θ₂ = θ₁+½, U = 0 the function ψ(n) = (−1)^{n₁} for n₁ = n₂, ψ(n) = 0 otherwise, is a bounded solution of Hψ = 0 that does not decay. If h(θ₁) is localized, 0 is then even an eigenvalue of infinite multiplicity, and some of the eigenfunctions do not decay exponentially. The main sheet says itself (lines 96, 110) that every theorem on all phases has to exclude this energy.

*Corrected text:* "let $`\min v_0\le s<\max v_0`$ be such that $`v_0-t`$ has at most two zeros in a period (with multiplicity) for every $`t\in[s,\max v_0]`$." For the lower end one can say: "The same is true for $`E\le\lambda(\min v_0+s)-3`$, if the minimum of $`v_0`$ is nondegenerate and attained only once in a period, $`\min v_0<s\le\max v_0`$, and $`v_0-t`$ has at most two zeros in a period for every $`t\in[\min v_0,s]`$."

The rest of the sheet agrees with Theorem S and Corollaries 1 to 3.

**F2. 2.2, proof of (ω1), line 85. Minor: a trivial step is missing.**

The Borel–Cantelli lemma gives |P(ω)| > H^{−8} for all but finitely many P. For the finitely many others one needs P(ω) ≠ 0; otherwise there is no c_ω > 0.

*Corrected text, instead of "so (ω1) follows from the Borel–Cantelli lemma":* "so by the Borel–Cantelli lemma for a.e. ω the inequality |P(ω)| > H^{−8} (H the height of P) holds for all but finitely many P ≠ 0. For these finitely many P we have P(ω) ≠ 0, because a.e. ω is not algebraic. This gives (ω1)."

**F3. Lemma 4.4, Step 3, line 246. Cosmetic.** The letter 𝖳 denotes the shift, but in the same section 𝖳(k₀) and 𝖳′ are sets of energies. Use another letter for the shift.

**F4. Lemma 4.4, Step 1, line 234. Cosmetic.** "… is a(x,𝖾_l(x)) at all accumulation points of 𝖷_l": 𝖾_l is given only on 𝖷_l. *Corrected text:* "… at all points of 𝖷_l that are accumulation points of 𝖷_l; these are all points of 𝖷_l except for countably many."

**F5. Lemma 2.3, line 132. Cosmetic.** Say in which order the constants are chosen: "Let first C₂₂′ be large, depending on γ, and then C₂₂, depending on C₂₂′."

**F6. Section 9, line 531. Cosmetic.** "the functions ℓ̃_i′ in F_A are bounded" → "the function ℓ̃′ in F_A is bounded". (After Proposition 7.3 there is only one function ℓ̃.)

**F7. 11.2, line 592, and 1.3, line 57. Cosmetic.**  
(a) The hypothesis of Ge–Jitomirskaya, Theorem 1.2, that ω is Diophantine, appears only in the title that is quoted. Write: "prove for one particle and Diophantine frequencies that every energy …".  
(b) 11.2 describes the first part of Lemma 4.4 (a) as "exactly two phases for almost every energy of the set considered", but the lemma says "none or exactly two" (𝖳(k₀) also contains energies in gaps). This is all that is needed. For energies of the spectrum the stronger sentence, which is also used in 1.3 ("a typical energy e of the one-particle spectrum is an eigenvalue of h_i(x) for exactly two values of x"), is true; but Section 4 alone does not prove it. It follows with Lemma 9.1, see 4.4 below. Write "(no or exactly two phases for almost every energy of the set considered)", or add the remark of 4.4.

**F8. 3.2, 3.3 and Section 6. Cosmetic.** y₁ is a height in 3.2, 3.3 and a phase (y₁ = y_\*+μt₁, line 345) from Section 6 on. There is no confusion, but another letter for the height would be better.

*Suggestion for the main sheet (optional; nothing there is wrong).* Its line 137 lists among the open points "the exceptional energies of Theorem 3 for potentials that Theorem 5 does not cover". By Theorem 8, for a.e. ω only the energy E₀ is left there. Line 81 ("up to finitely many energies, if the acceleration of Avila is 1") can be sharpened in the same way.

## 3. What was checked, point by point

### (a) Section 2.1

- With D = diag(1,−1) one has A^{h₂}\_e(z) = −D·A^{v₂}\_{E−e}(z)·D, so M^{h₂}\_Λ(z,e) = (−1)^{|Λ|}D·M^{v₂}\_Λ(z,E−e)·D. So the norms, the norms of rows and columns, and |P_Λ| are the same. Hence the loss and both edge losses of h₂ at (z,e) are those of h_{v₂} at (z,E−e).
- L₂(e,y) = L_{v₂}(E−e,y), with the same y. So the accelerations agree. ν₂ is the image of the density of states measure of h_{v₂} under e ↦ E−e.
- Local values: 𝒱²_A(x) of the text is E minus the set of [H]. So "h₁(x) and h₂(y) have a common local value" is the same as the relation of [H], Section 4. The restriction to 𝖤° in [H] plays no role, because local values e satisfy |e|, |E−e| ≤ R₀−2.
- For e ∈ 𝖤₁ we have |E−e| ≤ 2E_max+4 < R₀−1. All energies at which facts of [H] are used are close to e_∞, and |e_∞| ≤ E_max.
- The set 𝖡𝖶_A(k) of h₂ is the same as that of h_{v₂}, because it is a union over all e. So (H9) needs no new null set of frequencies for every E.
- Exchange of the particles: S₁, S₂ → E−S₂, E−S₁. Hypothesis and assertion of Theorem 2.1 do not change, and 𝖦(v₁,v₂) = 𝖦(v₂,v₁). By [H], Lemma 11.1, one of the two orders has relations for arbitrarily large A.
- Theorem S from Theorem 2.1: the first moments are ∫v₁ and E−∫v₂. The case S₁∩S₂ = ∅ does not occur for E ∈ 𝔼(ω), because of (3.2). All accelerations on the spectra are ≥ 1 for ω ∈ 𝖦₀, so "not one" means "≥ 2".

### (b) Section 2.2

- Two things are asked of ω: ω ∈ 𝖦 ([H], Section 7: ω ∈ DC_♯, L_i > 0 on Σ_i, and (G2)), and (ω1). Both depend only on v₁, v₂, and not on E, θ, U. Almost every ω ∈ 𝖦₀ is in 𝖦 ([H], Lemma 7.1).
- (ω1): the sublevel estimate C(ε/H)^{1/2} is right for degree ≤ 2; there are ≤ CH² polynomials of height H; ΣH²·H^{−9/2} converges; ω → ω+1 changes the height at most by the factor 4. For the finitely many remaining P see F2.
- For every fixed ω ∈ 𝖦\* the proof runs for every E ∈ 𝔼(ω), with constants that depend on E and on the choice of e_∞, and along a subsequence of A that depends on E. No further set of frequencies is removed in Sections 2 to 9. **So "for a.e. ω, for all E ∈ 𝔼(ω)" is correct.**
- (2.3) holds because DC_♯ ⊂ DC_\*.

### (c) (H1) to (H11), compared with [H]

| Text | [H] | Remark |
|---|---|---|
| (H1) | (3.2), (3.3), (3.3′) | same |
| (H2) | (3.5′), (3.4) with n² in place of n, (3.5) | the two conditions of (3.5′) follow from d ≤ exp(−s−C₂₀𝗅_n) |
| (H3) | Lemmas 3.2, 3.3 | same; Lemma 3.2 is stated for several phases |
| (H4) | Lemma 3.4 (ii), (iv) | same |
| (H5) | Lemma 3.5 | same |
| (H6), (H7) | Lemma 3.6, (3.7) | same |
| (H8) (a), (b), (c) | Lemma 3.8 (i), (iii), (ii) with (iv) | same constants C₁₁, C₁₂ |
| (H9) | Proposition 7.3 | needs ω ∈ 𝖦 |
| (H10) | Lemma 8.2 | same; the constant was recomputed (log(5/4) > 1/5) |
| (H11) | Lemma 8.3 (i) and the inequality displayed in its proof | same; re-derived with Jensen's formula and Harnack's inequality |

All of them are used only where their hypotheses hold, also after the reflection. In my part a *proof* of [H], and not only a statement, is used in three places: (H3′) (proof of Lemma 3.2), (B4) for complex t (proof of Proposition 8.4 (d)), (H11) (proof of Lemma 8.3). All three uses are right.

### (d) (B1) to (B6)

- (B1) = [H], Proposition 8.4 (a). (B2) = 8.4 (b), which is stated for complex |t| ≤ 2ρ_♭. (B3) = 8.4 (c).
- (B4) = 8.4 (d). In [H] it is proved with Lemma 8.2 in D(0,2ρ_♭). This gives the bound for complex |t| ≤ ρ_♭, as the text says.
- (B5). The measure is [H], Lemma 9.1. The admissible boxes exist by (3.3′) with N = N′ = N⁰+1. The functions e(t), b(t), their domain |t−t₀| ≤ r₁ and the decay are Lemma 8.5 (i). The bound |e(t)−b(t)| ≤ exp(−A^{0.45})+4e^{−γN⁰/8} ≤ exp(−A^{0.44}) follows from 8.4 (e) and from 8.5 (ii) with N″ = N⁰. Here exp(−κ^{0.8}) < r₁^{1/2}, because s² ≤ κ^{1/15}. 𝖳_♭ is closed: "good" is given by finitely many inequalities ≤ for continuous functions, and "very good" is an intersection of translates.
- (B6) is the paragraph "Good points" in [H], 8.3, with Lemma 3.8 (iii).
- (3.1): (H10) with p = 1 gives the factor 1/(5log4e), about 1/12. Cauchy's estimate then costs the factor 4/r₁ = 4exp(s²), which is harmless.
- e_∞: dist(E_♭(0),S₁) ≤ 2e^{−3γκ}, the same for S₂, and S₁, S₂ are compact.

### (e) Lemma 3.1 and (H3′)

- (a) and (b) are right, also for complex e. L > 0 is needed at the heights ±y₁ (there it follows from the slope 2π) and on S near e_∞ (there it is part of ω ∈ 𝖦₀). Quantisation, "regular if and only if uniformly hyperbolic", openness and pluriharmonicity are quoted correctly from [A], Section 1.3.
- *Acceleration one at the one energy e_∞ is enough.* The slope of L(e,·) near the heights ±y₁ is locally constant in e. By convexity all slopes below y₁ are ≤ 2π. On the spectrum the slope to the right of 0 is ≥ 2π. So it is exactly 2π on [0,y₁] for every e ∈ S near e_∞. A second derivation is in 4.1.
- (H3′): in the proof of [H], Lemma 3.2, the inequality (3.1) of [H] is used only at the energy e and for |y| ≤ y_b. With J = 1, y₁ in place of y_b and three intervals (q = 3, N = 24(2M+1)) the left side is ≥ (N−2M)(3−1/20) ≥ 2.82N, and the right side is ≤ 2N+K/y₁. For large M this is a contradiction. So there are at most 2 bad intervals, all phases together.

### (f) Section 4

- **Lemma 4.1.** 𝖷, 𝖸 are compact. If x ∈ 𝖷 and |x′−x| ≤ e^{−A}, then x′+nω ∈ 𝖡𝖶_{A′}(k′−n) with A′ = A/(4C₁₂), |n| ≤ C₇A, |k′−k| ≤ C₁₁A. So the e^{−A}-neighbourhood of 𝖷 has measure ≤ CA²exp(−A′^{1/4}); 𝖷 is covered by ≤ CA²exp(A−A′^{1/4}) intervals of length 2e^{−A}; and for x in one of them e is Ce^{−A}-close to one of ≤ CA fixed numbers. Hence |𝖸| ≤ CA³exp(−A′^{1/4}). As B₀/4 ≥ 5.5, the sum over all k and all N = 2^j ≥ k₀ is ≤ exp(−(log k₀)²). The conditions on A′ in (H9) hold.
- **Lemma 4.2.** (a) With N′ = 2^j ≤ N < 2N′ one has N′ ≥ k₀ and [N,8N] ⊂ [N′,16N′]. (b) A maximum of |ψ(n)|e^{−β|n|} exists and is allowed in (H6). Then (a) and (H5) give the decay, first from this point and then from any maximum of |ψ|.
- **Lemma 4.3.** The claim on the distances: if it is false for k, then e ∈ 𝒱_{A″}(x_{s′}−kω) with A″ = C₃₁s_{|k|}/3, so an interval around −k has loss ≥ A″/2 at (x_{s′},e); but its loss is ≤ C₁₂s_{|k|} by Lemma 4.2 (a). So C₃₁ > 6C₁₂ is sufficient. C₃₁ does not depend on k₀; only k₁ does. Then the distances are ≥ exp(−C₃₁(log C₁′M)^{B₀}), much larger than 3e^{−T/C₁′} with T = M/(2C₇), and (H3′) with three phases gives the contradiction.
- **Lemma 4.4.** The reduction to a compact set 𝖳′ is right for (a), (b) (outer measure) and (c). *Step 1:* 𝖯′ is compact, and ψ_{x,e} is continuous on it up to the sign (uniform decay, simple eigenvalue); 𝖯 is relatively open in 𝖯′; (4.2) follows from (2.4); there are countably many Lipschitz graphs, and the area formula gives (4.3). *Step 2:* by Berezanskii's theorem and Lemma 4.2 (b) the spectral measures on 𝖲 are pure point with simple eigenvalues; the mass transport is the translation x → x+mω of R/Z, and the sums converge absolutely. *Step 3:* τ(QQ′) = τ(Q′Q) by the substitution x → x+jω, and the moments of the signed measure vanish. *Step 4:* (4.3) for the positive and the negative part gives Σsgn a(x,e) = 0 for a.e. e; with Lemma 4.3 this is (a). (b) and (c) follow as written.
- **Lemma 4.5.** I recomputed all errors of the step from N to N². The residual is e^{−γN/8}, so e₀ ∈ 𝒱\*\_{γN/20}(x+nω), because 1/10 < 1/8. The windows ±[⌈|m|/2⌉,2|m|], 8N^{1/2} ≤ |m| ≤ 2N⁺, are contained in n±[N′,8N′] with N′ ≥ 2k₀, because |n| ≤ |m|/8 and N^{1/2} ≥ k₀. Lemma 2.3 is used with D = 8N^{1/2} and a box of size N², which is allowed. The gap exp(−8C₂₂N^{1/2}) is much larger than e^{−γN/20}. |λ′| ≥ |a|/2 ≥ ¼e^{−γN₀/200}, so |x⁺−x| ≤ 8e^{−γN(1/8−1/200)} ≤ e^{−γN/10}. The eigenvectors move by ≤ e^{−γN/25}, so |a⁺−a| ≤ e^{−γN/26}. The sums give the exponents 1/11 and 1/30, and |a| ≥ ½|a₀| remains true. The hypothesis on the decay is reproduced, because (N⁺)^{1/2} = N ≥ 8N^{1/2}.
- **Lemma 2.2 and Lemma 2.3** were re-derived. In 2.2 (c) one of the 2J+1 annuli between the radii R_j = 2·100^jC₁₁⌈A/(2C₁₂)⌉ contains no point of 𝒞. In 2.3 ‖χ‖ ≥ ½, so ε ≥ (3/8)e^{−C₂₂D/2}.

Second derivations and attempts to break the statements are in Sections 4 and 5.

### Section 9 (second reader)

- *Thouless formula.* The counting measures converge weakly by [H], Lemma 3.7 (i). The lower bound for |P_Λ| off the real axis is [H], Lemma 3.4 (i); the upper bound is (3.3). For h₂ the determinants are the same up to the sign.
- *Lemma 9.1.* Right. Egorov's theorem is applied to the convergence in the cones |Re ζ| ≤ Im ζ. The horizontal segment from e+iτ to e+u+iτ, |u| = τ, lies in the cone with the vertex e. The two vertical integrals differ by o(τ), because G is continuous on S″. Only g = 0 on S_i and the continuity of g up to the real axis are used.
- *End of the proof.* On 𝖲_A we have Re F_A(e+i0) = ℓ̃′−|μ_A|ℓ̃′−(1−|μ_A|)ℓ̃′ = 0 and |Im F_A(e+i0)| = π|𝖽₂−|μ_A|𝖽₁| ≤ 4exp(−A^{0.3}). ν_i has on 𝖲_A the density 𝖽_i by Lemma 4.4 (c), whose hypothesis (all velocities ≠ 0) is part of Lemma 8.3. |𝗆_i|^{1/2} ≤ 2^{1/2}Re(i𝗆_i)^{1/2}, and the right side is positive and harmonic; so the integral bound does not depend on A and ε. Jensen's inequality on ∂D₊∖𝖲′ is applied correctly. The harmonic measure of 𝖲′ is ≥ c(z₀)d⁵, and d⁵A^{0.3} → ∞, because log(1/d) = O((log A)^{1/20}). |μ_A| → 1 by Proposition 7.2. So 𝗆₁ = 𝗆₂ on D₊, and ν₁ = ν₂.

### The order of the constants

v₁, v₂, ω → γ, J, y_b, A₀, C₁, C₇, C₁₁, C₁₂; then E; then e_∞ → y₁, ϱ₀, C₁′; then C₂₀ to C₂₂, C₃₀, C₃₁, and later C₄₀ to C₄₇. In Section 4 k₀ is free (k₀ ≥ C); later it is chosen as ⌈A^{1/20}⌉. k₁ in the proof of Lemma 4.3 depends on k₀; this is harmless, because the lemma is a statement without size. No constant is used before it is chosen, and none depends on something it must not depend on.

### Quotations of named sources

- [A], Theorems 5, 6 and Remark 3: right (for irrational ω and SL(2,C)-cocycles the acceleration is an integer).
- [BK], Theorems 2.2, 2.3 (with the hypothesis |Im z| ≤ 20), Section 2.2, Remark 2.4: right, and the comparison in 1.2 is fair.
- Ge–Jitomirskaya, Theorem 1.2: right, see F7 (a).
- Ge–Jitomirskaya–You, Definitions 1.1, 1.2, Example 1.2: right. In the printed formula there the factor a is missing in the numerator; as their condition depends on a, this is a misprint there and not an error of the text.
- [GP2], Theorems 2, 3, Corollaries 4, 5, and the statement used from the proof of Lemma 18.9 (I also checked its proof): right.
- [H], Theorem H, Corollary 1, Lemma 11.1, Propositions 11.4, 11.5: right.

## 4. Second derivations

**4.1 Lemma 3.1, by comparison of slopes.** Used: L is continuous, L(e,·) is convex with right slopes in 2πZ, and (A2), (A3), (A4). Let y₁ be as in the text: L(e_∞,y) = L(e_∞)+2π|y| for |y| ≤ 2y₁. By continuity there is ϱ₀ with |L(e,y)−L(e_∞,y)| ≤ πy₁/4 for |e−e_∞| < 2ϱ₀, |y| ≤ 2y₁.

(1) For 0 ≤ y < y₁ the right slope of L(e,·) at y is ≤ (L(e,2y₁)−L(e,y₁))/y₁ ≤ 2π+π/2 < 4π, hence ≤ 2π. The side y < 0 is the same. This is (a).

(2) The mean slope on [0,y₁/2] is ≥ (πy₁−πy₁/2)/(y₁/2) = π; so all right slopes at y ≥ y₁/2 are ≥ 2π. On [y₁/2,3y₁/2) they are ≤ (L(e,2y₁)−L(e,3y₁/2))/(y₁/2) ≤ 3π < 4π. So L(e,·) has the slope 2π on [y₁/2,3y₁/2], and L(e,y₁) ≥ (7/4)πy₁ > 0. By (A2) the cocycle at the height y₁ is uniformly hyperbolic for every e with |e−e_∞| < 2ϱ₀, and by (A3) L(·,y₁) is harmonic in D(e_∞,2ϱ₀). The same holds for −y₁.

(3) For e ∈ S the right slope at 0 is ≥ 2π by (A2), (A4) and evenness; with (1) this gives L(e,±y₁) = L(e)+2πy₁. For all e with |e−e_∞| < 2ϱ₀ we have L(e) ≥ L(e,±y₁)−2πy₁ by (1). This is (b), with Re ℓ̃ = ½(L(·,y₁)+L(·,−y₁))−2πy₁.

**4.2 Lemma 4.4: the second integral in (4.4) vanishes.** Let λ₁(x) < … < λ_n(x) be the eigenvalues of h_{[1,n]}(x). They are simple for all real x, so each λ_k is real analytic and 1-periodic. So for every continuous F we have ∫₀¹F(λ_k(x))λ_k′(x)dx = 0. By the Feynman–Hellmann formula Σ_kF(λ_k)λ_k′ = tr(F(h_{[1,n]}(x))w′). For a polynomial F the diagonal elements of F(h_{[1,n]}(x)) and of F(h(x)) agree at all sites with a distance > deg F from the ends. Divide by n and let n → ∞: ∫₀¹w′(x)⟨δ₀,F(h(x))δ₀⟩dx = 0, first for polynomials, and then for all bounded Borel functions F.  
In words: every eigenvalue curve of a box is periodic in the phase, so it crosses almost every level as often upwards as downwards. This is the reason for the two opposite signs in (a).

**4.3 Lemma 4.3, by a count of the Riesz mass in one box.** Let e ∈ 𝖳(k₀) have three phases x₁, x₂, x₃ ∈ 𝒳(e), let N = 2n+1 and u(ζ) = log‖M_{[−n,n]}(ζ,e)‖. For |m| ≤ n−n^{1/2} the box, seen from the phase x_s−mω, contains the centre of the eigenfunction and n^{1/2} sites on both sides of it. So u(x_s−mω) ≤ NL(e)−T with T = n^{1/2}/(2C₇), by Lemma 2.2 (b). As in [H], proof of Lemma 3.2, steps (a), (c), (d), every disc of radius e^{−cT} around x_s−mω, with a small constant c, has Riesz mass ≥ 1−1/100. By the claim in the proof of Lemma 4.3 and by (2.3) these discs are disjoint modulo 1. So the mass near the real axis is ≥ 3(2n−2n^{1/2})(1−1/100). By Lemma 3.1 (a) it is ≤ 2(2n+1)+C(log n)^{A₀}/y₁. For large n this is a contradiction.

**4.4 A remark that is not in the text: in Lemma 4.4 (a) the case 𝒳_i(e) = ∅ has measure 0 on S_i∩𝖳_i(k₀).** Suppose that there is a Borel set Z ⊂ S_i∩𝖳_i(k₀) of positive measure, |e−e_∞| < ϱ₀ on Z, with 𝒳_i(e) = ∅ for all e ∈ Z. By Lemma 4.4 (c) ν_i(Z) = 0; so Im 𝗆_i(e+i0) = 0 for a.e. e ∈ Z. By Lemma 9.1 (with ℓ̃_i; its proof uses only Lemma 3.1 (b)) Re 𝗆_i(e+i0) = ℓ̃_i′(e) for a.e. e ∈ Z. So the holomorphic function 𝗆_i−ℓ̃_i′ has the non-tangential boundary value 0 on a set of positive measure, and by Privalov's uniqueness theorem it vanishes in the half disc. As ℓ̃_i′ is real on the real axis, ν_i = 0 near e_∞. This contradicts e_∞ ∈ S_i = supp ν_i.  
As |J₀∖𝖳_i(k₀)| → 0 for k₀ → ∞, and 𝒳_i(e) does not depend on k₀, almost every e ∈ S_i near e_∞ belongs to exactly two phases modulo ωZ+Z, and their velocities have opposite signs. This justifies the sentence in 1.3 (see F7). The proof of Theorem 2.1 does not need it.

## 5. Attempts to break the statements; numerics

**Simple examples.**
- v₂ = c−v₁(±x+b): here E₀ = ∫v₁+∫v₂ = c, in agreement with [H], Proposition 11.5.
- Two almost Mathieu potentials with different couplings: the two densities of states have different second moments, so Theorem S gives 𝔼(ω) = ∅, in agreement with [GP2], Theorem 1.
- v(x) = V(2x), where V has acceleration one for the frequency 2ω: v has acceleration two, so it is excluded, as it must be. For acceleration two Lemma 4.4 (a) with "two" is false (four phases, see below). Section 4 uses acceleration one only through (H3′).
- Lemma 4.5 with a₀ = 0: the argument does not work, and one cannot expect the statement. At the end of a branch of an eigenvalue curve of a box the exact branch may miss e₀. The hypothesis |a₀| ≥ e^{−γN₀/200} is therefore natural, and it is satisfied where the lemma is used.

**Numerics.** ω is the golden mean, double precision. Scripts and logs are in `checks/one-exceptional-energy-1`. *Numerical evidence is not proof.*

*N1. Phases* (`phases.py`, `run_phases.py`; box [−40,40], all sign changes in x of the determinant, 12 energies for each potential). Potentials: 4cos2πx; 5cos2πx+0.75sin4πx; 6cos2πx+0.8cos4πx+0.9sin4πx+0.3sin6πx (the last two are not even). For every energy there are exactly 2 classes of phases modulo ωZ+Z, and the velocities have opposite signs. For the first potential they are a and −a (this follows from x → −x). For the other two the moduli are different, for example −24.03 and +18.07. Each class was seen at all 45 sites |m| ≤ 22, with deviations < 3·10^{−12}. For 6cos4πx+0.5cos(2πx+1) (acceleration two or one, depending on the energy, see N6) there are 4 classes (two up, two down) at 9 energies and 2 classes at 3 energies.

*N2. One branch up and one branch down* (`density.py`, `density2.py`). If this is so for a.e. energy of the spectrum Σ, then E[a⁺] = E[a⁻] = |Σ| by (4.3) (mean over uniform x, sum over the eigenfunctions centred at 0).

| potential | E[a⁺] | E[a⁻] | measure of the spectrum |
|---|---|---|---|
| 4cos2πx | 3.9995 | 3.9995 | 4 (exact) |
| 6cos2πx | 7.9995 | 7.9995 | 8 (exact) |
| 5cos2πx+0.75sin4πx | 6.542 | 6.542 | 6.535 (periodic approximants, from below) |
| 6cos2πx+0.8cos4πx+0.9sin4πx+0.3sin6πx | 8.659 | 8.659 | 8.650 (periodic approximants, from below) |
| 6cos4πx+0.5cos(2πx+1), acceleration two | 16.09 | 16.09 | 9.87, smaller, as it should be |

*N3. The density formula, directly* (`dos_direct.py`, `dos_direct2.py`, `ids.c`). The difference quotient (𝒩(e+d)−𝒩(e−d))/(2d) of the integrated density of states 𝒩 comes from Sturm counts in boxes of 10⁷ sites; 30 energies, 5 potentials. Examples with d = 0.001:

| potential | e | velocities | sum of 1/abs(a) | difference quotient |
|---|---|---|---|---|
| 4cos2πx | −4.06232 | ±7.5769 | 0.26396 | 0.26398 |
| 4cos2πx | 0.04415 | ±16.6203 | 0.12033 | 0.12032 |
| 6cos2πx | −6.14210 | ±4.7360 | 0.42230 | 0.42234 |
| 5cos2πx+0.75sin4πx | −2.81994 | −8.2686, +7.3261 | 0.25744 | 0.25741 |
| 5cos2πx+0.75sin4πx | 0.06522 | +17.4778, −27.7755 | 0.09322 | 0.09324 |
| 6cos2πx+0.8cos4πx+0.9sin4πx+0.3sin6πx | 0.57713 | +12.4403, −16.1264 | 0.14239 | 0.14234 |
| 6cos2πx+0.8cos4πx+0.9sin4πx+0.3sin6πx | 5.37260 | −40.1403, +30.6783 | 0.05751 | 0.05749 |
| 6cos4πx+0.5cos(2πx+1) | 5.71310 | −28.15, −10.80, +12.83, +19.93 | 0.25623 | 0.25629 |

At 28 of the 30 energies the difference is ≤ 3·10^{−4} for d = 0.0003. The other two are close to gap edges and need smaller d and boxes of 10⁸ sites. For 6cos2πx, e = 1.31831: sum 1.63110, quotients 1.6368, 1.6316, 1.6313 for d = 10^{−4}, 3·10^{−5}, 10^{−5}. For 5cos2πx+0.75sin4πx, e = −4.81308: sum 0.49463, quotients 0.4957, 0.4947, 0.4950.

*N4. Lemma 3.1 (b) and Lemma 9.1* (`lemma91.py`, `mfun.c`; 18 energies of the spectrum, acceleration one, y₁ = 0.03). (L(e,2y₁)−L(e,y₁))/(2πy₁) = 1.000000 at all of them. For ε → 0, L(e+iε) approaches L(e,y₁)−2πy₁, Re 𝗆(e+iε) approaches the derivative of L(e,y₁)−2πy₁, and −Im 𝗆(e+iε)/π approaches the sum of 1/abs(a); more slowly near gap edges. Example (third potential, e = 5.3726):

| quantity | expected | ε = 10^{−3} | ε = 10^{−4} |
|---|---|---|---|
| L(e+iε) | 1.346531 | 1.346711 | 1.346548 |
| Re 𝗆(e+iε) | 0.04711 | 0.04705 | 0.04672 |
| −Im 𝗆(e+iε)/π | 0.05751 | 0.05751 | 0.05771 |

*N5. Bad intervals* (`badint.py`). In [−50,50] I saw at most 1 disjoint interval with loss ≥ T for acceleration one, and up to 2 for acceleration two. The bounds are 2 and 4.

*N6. Acceleration and number of classes* (`accel2.py`; 6cos4πx+0.5cos(2πx+1), 6 energies). At the five energies with 4 classes the slope of L(e,·)/(2π) near 0 is 2.0000. At the one with 2 classes (e = 0.634446) it is 1.0000 for y ≤ 0.002 and 2.0000 for y ≥ 0.004. This agrees with Lemma 4.3 and with Ge–Jitomirskaya. It also shows the difficulty described in 11.3 (a): the acceleration need not be constant on the spectrum.

## 6. Sources read

[A] arXiv:0905.3902v1 (25 May 2009), Section 1.3. [BK] arXiv:1811.09692v2 (24 December 2018), Theorems 2.2, 2.3, Section 2.2, Remark 2.4. L. Ge, S. Jitomirskaya, arXiv:2612.25132v1 (15 December 2026), Theorem 1.2. L. Ge, S. Jitomirskaya, J. You, arXiv:2308.09321v1 (18 August 2023), Definitions 1.1, 1.2, Example 1.2. [H] and [GP2] in the versions given above. No search of the literature was made.

## 7. What I did not check

- The proofs in [H] and [GP2] were taken as given, except for those of [H], Lemmas 3.2, 8.2, 8.3, 8.5, and of [GP2], Lemma 18.9, which I followed again.
- Theorem 2.1 rests on Sections 5 to 8. I read them and found nothing wrong, but the verdict on them belongs to auditors 2 and 3.
- Standard theorems (Berezanskii, area formula, Lusin–Souslin, Egorov, Fatou, Privalov, Rouché, Hurwitz) were used as known.
- I am an AI agent; no human has checked this report.
