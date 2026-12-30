*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version (version 1) of `NOTE.md`, Sections 1 to 8. No finding needs a correction. The optional remarks 1, 3 and 4 of Section 3 are carried out in the published version; remark 2 asks for no change. The programs are in `checks/main-audit-a`. sha256 of the original report: 2860283f730530f704a23e1e556c62c60013defd45f3bcb6402e000b768f6cf2.*

# Audit A of P413: Sections 1 to 8 (and the items of Section 12 that concern them)

Object: the audited version of `NOTE.md`, 233531 bytes, sha256 994fec4a2f691c904d214a9250b4eecd564c2c97534d78d4af759dc4b124f707 (checked). Date of the report: 30 December 2026.

## 1. Result

**The part as a whole: VALID.** I found no gap, no error, and nothing in Sections 1 to 8 that has to be changed. The optional remarks in Section 3 below do not affect any proof.

How I worked: I read the whole text once, then went through Sections 1 to 8 line by line several times, re-deriving every estimate. I read the quoted theorems, with their hypotheses and the parts of the proofs that fix the constants, in the arXiv sources of the versions named in the text. I read again every place in Sections 9 to 24 where a statement of my part is used. I give my own second derivations of the two steps I find most critical (Section 5 below). I tried to break the statements numerically (Section 6). I opened the reports of the AI agents who had read earlier drafts of the text only after this report was written; the one thing I added afterwards is remark 4 in Section 3, and Section 9 describes the comparison.

## 2. Verdicts

| Statement | Verdict |
|---|---|
| 1.2, Corollary 2 (from Theorem 1) | VALID |
| 1.2, Remarks (1)–(5) | VALID; in (2) and (5) the sentences on m > 2 depend on the text P412, which is not refereed, and (2) says so |
| 1.3, 1.4 (normalization, constants) | VALID |
| (Q1), (Q2), (Q3), (Q4), (Q5) as quoted, and uniformity in λ and e | VALID |
| 3.1; (3.1)–(3.3); the function w, (3.4), (3.5) | VALID |
| 3.2, (3.6)–(3.10) | VALID |
| Lemma 3.1 | VALID |
| Lemma 3.2 | VALID |
| Lemma 3.3 | VALID |
| 3.4, (3.14) | VALID |
| Proposition 4.1 | VALID |
| 5.1, (5.1)–(5.4); (5.5) | VALID |
| Lemma 5.1 | VALID |
| Proposition 5.2 | VALID |
| Lemma 6.1 | VALID |
| Lemma 6.2 | VALID |
| Lemma 6.3 | VALID |
| Lemma 7.1 | VALID |
| Lemma 7.2 | VALID |
| Lemma 7.3 | VALID |
| Lemma 7.4 (i), (ii) | VALID |
| Lemma 8.1 | VALID |
| Lemma 8.2 | VALID |
| 12.1, 12.2, 12.4 (attribution of Lemmas 6.2, 6.3), 12.5, as far as they concern Sections 1–8 | VALID |
| Use of these statements in Sections 9–12 and in Part II | consistent with what is stated |

Theorem 1 itself is proved in Sections 9 to 11, which are not my part. For Sections 1 to 8 the verdict does not depend on them.

## 3. Findings

No finding needs a correction. Four remarks, all optional:

1. *Place: (Q4), case ℓ = 0.* The estimate ‖2ρ−ℓω−deg B̃·ω‖ ≥ κ/(2^τ|ℓ|^τ) in the bracket is void for ℓ = 0. This is harmless: the bound for u contains min{1, 𝖢_ℓ}, so 𝖢₀ = 1 is always allowed, and the text says this. One could add "for ℓ ≠ 0" in the bracket.
2. *Place: (Q5), degree.* The text uses the sum of the degrees, BK use (number of inequalities)×(maximal degree). The two are bounded by powers of each other, so only C′ changes. The text says this.
3. *Place: Lemma 6.3 and Lemma 7.3, "N ≥ C", "M ≥ C".* These constants are enormous, because N^{ϖ} with ϖ = 1/960 and M^{σ} with σ = 10^{−4} have to be large. This is legitimate: the initial scale M₂ is chosen after them, and λ₀ after M₂. A reader should not expect a realistic λ₀; the text says that λ₀ is not computed.
4. *Place: (Q4), the constant C in front of 𝖡⁴ (added after the comparison in Section 9).* The text replaces the printed 8 of Ge–You–Zhou, Proposition 4.1, by C and says only that the value is not used. In fact the printed proof does not quite give 8, so C is needed. Seriousness: none for P413, because (Q4) as quoted is true.
   - The estimate e^{π|ℓ₀|h̃} ≤ ‖B̃‖², ℓ₀ = deg B̃, is deduced there from Rouché's theorem with a remainder that is only bounded by ‖B̃‖\_{C⁰}. One needs a remainder below ‖B̃‖^{−1}, the smallest possible length of a column.
   - In Case 1 of that proof the second term has the coefficient 1, which is ≤ 10·min{1,C_{|ℓ|}}.
   - Possible addition to the bracket in (Q4): "The degree estimate used in the proof of Proposition 4.1 holds in the form e^{π|ℓ₀|h̃} ≤ √2‖B̃‖²: let (b₁,b₂) be the first column of B̃ and z = b₁+ib₂. The function s ↦ ∫₀¹log|z(ϑ+is)|dϑ is convex on (−h̃,h̃), has slope ±πℓ₀ at s = 0, is ≥ −log‖B̃‖ at s = 0 and ≤ log(√2‖B̃‖) everywhere."

## 4. Points that were checked with special attention

**(a) Section 2.** All five quotations agree with the sources.
- (Q1): math/0503363v1, Theorem 2.1. Here μ = 2/λ < 1, so L_v = 0 on Σ_v.
- (Q2): 0805.1761v1, Sections 2.2, 2.3 and Theorem A.1(2). From ω ∈ DC(c₀) we get |ω−p/q| ≥ c₀q^{−2.01}, so τ′ = 2.01; ‖A_e‖ ≤ 4 for |e| ≤ 3.
- (Q3): 1712.04700v1, Corollary 6.1(1), with r₀ = 1, r = 0.8; 2π·0.8 = 5.0265 > 5.
- (Q4): 1901.04258v2, Propositions 4.1 and 5.1. The factor 8^τ that is missing in the printed bound of ‖B̃‖ is found in the proof, as the text says; for the constant C see remark 4 in Section 3. ε_\* does not depend on κ, which is essential for 3.2.
- (Q5): 1811.09692v2, Theorem 5.1 and Remark 5.2. For δ₀ = 0.01 the exponent is 0.78. The argument in the Appendix that completes step (4) of the proof of that theorem is correct.
- Uniformity in e: the closeness conditions are open and {A_e : |e| ≤ 3} is compact. In (Q4) the explicit ε_\* depends on A_e only through an upper bound for ‖A_e‖. Uniformity in λ: v_λ → 0 uniformly on |Im ϑ| ≤ 1, and no hypothesis contains λ in another way. The smallness of v_λ is used only in these quotations; the largeness of λ is used once more, in Lemma 7.2.

**(b) Section 3.**
- 3.1: from ‖A_k‖ ≤ C₀k one gets L ≤ Cη^{1/2}log(1/η) ≤ Cη^{2/5}. The constants depend only on c₀.
- 3.2: C𝖡⁴ costs κ^{−1/2} up to logarithms and 𝖢_ℓ costs κ^{−1} up to logarithms, so κ^{−2} is enough. The construction works for *every* x ∈ DC_ω(κ): 1−2‖x‖ is not in ωℤ+ℤ, so there is exactly one e with ρ_v(e) = ‖x‖, and e lies in Σ_v. (3.8) and (3.9) follow as stated; the exponent 5/2 is the inverse of 2/5.
- Lemma 3.1: ‖2x−kω‖ ≤ 4r for every k that contributes, separation D = cr^{−1/τ}, and the exponents of r add up to 1.
- Lemma 3.2: (i) is Bessel's inequality together with invariance under shifts; measurability is justified. (ii) needs simplicity of the eigenvalues, (3.8) to identify the limit energy, and the bound (3.10), uniform along the sequence, for dominated convergence. All three are available.
- Lemma 3.3: in (a), |‖x+bω‖−‖x‖| ≥ min(‖bω‖, ‖2x+bω‖) is right. In (c) the change of the reciprocal is O(td_b^{−5}). In (d) the two terms of order t cancel because h′(x) is symmetric and all functions are real. x±t lie in the same half period, so (3.9) gives |ℰ(x+t)−ℰ(x−t)| ≥ c(2t)^{5/2}. The choice r = c″κ^{2C′} closes the argument.
- 3.4: correct; 1−1/1.01 = 1/101.

**(c) Proposition 4.1.** Every step was re-derived.
- Step 2: the gap condition (4.2) holds for |E| > r₀ and for |E| ≤ r₀; unbounded gaps are included.
- Step 3: the jumps of v² and v₂², the identity G = v₂+μv+c′ and the formula for Π are correct.
- Step 5: the barrier has the right sign at all three kinds of boundary points.
- Step 6: 𝖢 is fixed here, C₃(𝖢) afterwards; no constant is used before it is chosen.
- Step 7: the factors ¼ and 121^{−1} and the inclusions of the discs are right; log₂121 = 6.92 < 7.
- Step 8: the compactness is over symmetric probability measures on [−2,2]. m_ν ~ 1/z and m_{ν,E} ~ 1/z² are linearly independent on every open set, uniformly by compactness. For ς = ς′ the formula for ςQ is correct and isolates the exceptional case: it vanishes only for E = 0, μ = −1, β = 1. In the case ςς′ = −1 the coefficient 1−μ is ≥ ½, because μ < ½ there.
- Exponent: r₀^{−7}𝓛 ≤ C𝓛^{43}, and one more 𝓛 from log(1/r₀) gives 44.

**(d) Section 5.** Lemma 5.1: the errors are e^{−60γ₃M+M^b/2} (cut-off), e^{−12γ₃M} (completeness) and 2πe^{−5γ₃M+M^b/2} (change of phase); all are below the e^{−4γ₃M} that is needed. Proposition 5.2: |2e₁| ≥ ¼, d𝒩(X) = |𝒩(X)|, and the outer measure is used correctly, because the choice of y need not be measurable. The offset 𝔬/2 follows from θ+te ∉ 𝔉_M(𝔬). Exponents: 2·(1/5)+44·0.01 = 0.84 < 0.95.

**(e) Section 6.** Lemma 6.1: q ≤ 12.97Ξ, Harnack factor 2, total 29KΞ ≤ 30KΞ. Lemma 6.2: d ≤ 𝔪, the Schur complement is holomorphic (transposes, not adjoints, are used), and the measure is ≤ (8|I|+2r)e^{−K} ≤ 40e^{−K}. Lemma 6.3, stopping rule for j = 0: the walk stops if |y_i−y| = l₀+1 or |y_i−y|+M(y_i) > l₀, so M(y_i) and (6.2) are used only where they are defined; if it never stops, f(y) = 0. The step from j to j+1 (merging, Σr_i ≤ 16pl_j, at most 37pl_j values of r that are not good) and the final count 𝔟₄₈ ≤ 2N^{0.8+0.05+0.0962−1} < 1 are correct. So is the end, where f = δ−(H−E)g is orthogonal to the range.

**(f) Section 7.**
- Lemma 7.1: the resonances with the minus sign are excluded by (Φ), since M^{1/6} < M^{1/5}; those with the plus sign cost measure 2(M+1)𝔬.
- Lemma 7.2: on the strip the amplitude in (7.1) is ≥ 4c₀(1+5M)^{−τ}. W only shifts the level, and the measure bound for {|a·cos(2πt+α)−b| < δ} holds for every real b; so |f| up to mλ is allowed.
- Lemma 7.3: at most (4M+3)² truncated functions w for each d, at most 4(2M+1)² arcs, each arc is visited at most once; total 1536M⁵ to leading order, ≤ M⁶.
- Lemma 7.4: degree ≤ CM⁴. A segment in 𝒜 has length ≤ √2e^{−M^{σ₀}} by Proposition 5.2 with offset 𝔬/2, which is less than c₀(2L)^{−τ}. The four translates of 𝒜 take care of the fractional parts.
- Bad sites on the diagonal: every site is a strip site or a free site. Strip sites are counted by Lemma 7.3, free sites by Lemma 7.4. For |E| < 𝔬 the free sites near a resonant antidiagonal are not counted; (7.2) states this restriction, and Section 9 treats them.

**(g) Section 8.** Lemma 8.1: Hall's condition holds with one zero to spare. Multiplicities and common zeros are covered: the zeros are chosen as multisets, the non-strict case follows by Fatou's lemma, and F₁ is holomorphic. The loss depends on 𝗇, not on the number of zeros of g. Lemma 8.2: both uses of convexity and the chain of at most 52 steps are correct. Own derivation: 5.2 below. Random matrices: Section 6 below.

## 5. Two independent derivations

### 5.1 Proposition 4.1, Steps 5 and 6 (the most critical step)

This replaces the barrier Φ (potential theory) by Cauchy's formula and Lagrange interpolation. The situation is that after Step 4: D₀ = D(x₀,r₀); s numbers the members of order k_s ∈ (4k₁,n] that meet I₀; y_s is the midpoint, η_s = e^{−2.5k_s}, and the closure of the member lies in D(y_s,η_s). Π_n is holomorphic in D₀ outside these closures, |Π_n| ≤ B there, |Π_n| ≤ Be^{−2A/5} at the points of X₀ outside the closures, and ν(X₀) ≥ cr₀p.

1. Let N_s = ⌈A/k_s⌉ and W(z) = Π_n(z)∏\_s((z−y_s)/4r₀)^{N_s}. In D₀ we have |z−y_s| ≤ 4r₀, so |W| ≤ B. If |z−y_s| = η_s, then |W| ≤ B(η_s/4r₀)^{N_s} ≤ Be^{−2.25k_sN_s} ≤ Be^{−2.25A}, because log(1/r₀) ≤ k₁ ≤ k_s/4.
2. Let Z be the union of the closed discs of centre y_s and radius η_s. As Σ_sη_s is tiny against r₀, there is r ∈ (7r₀/8,r₀) such that the circle |ζ−x₀| = r does not meet Z. Let W₁(z) = (2πi)^{−1}∮\_{|ζ−x₀|=r}W(ζ)(ζ−z)^{−1}dζ, holomorphic in D(x₀,r). For z ∈ D(x₀,r) outside ∪\_sD(y_s,2η_s), Cauchy's formula in D(x₀,r)∖Z gives |W−W₁| ≤ #{s}·Be^{−2.25A} ≤ e^{−2A}. So |W₁| ≤ 2B on a circle |z−x₀| = r′, 3r₀/4 < r′ < 7r₀/8, that misses the discs D(y_s,2η_s), and by the maximum principle |W₁| ≤ 2B in D(x₀,3r₀/4).
3. X₁ = X₀∖∪\_sD(y_s,2η_s) is compact. By (3.1) the removed part has ν-measure ≤ CΣ_se^{−k_s} ≤ Ce^{−4k₁} ≤ ½ν(X₀), so q₁ := ν(X₁) ≥ cr₀p. On X₁ we have |W₁| ≤ 2Be^{−2A/5}.
4. Let t₀ < … < t_N be the points of X₁ where ν(X₁∩(−∞,t]) reaches (i+½)q₁/(N+1). By (3.1) |t_i−t_j| ≥ (|i−j|q₁/(C(N+1)))^{5/2}, and since ∏\_{j≠i}|i−j| = i!(N−i)! ≥ (N/2e)^N, this gives ∏\_{j≠i}|t_i−t_j| ≥ (q₁/C′)^{5N/2}. Let p_N interpolate W₁ at these points. For z ∈ D₁ we have |z−t_i| ≤ 13r₀/64, while |ζ−t_i| ≥ 44r₀/64 on |ζ−x₀| = 48r₀/64; so |W₁−p_N| ≤ 3B·0.3^{N+1} and |p_N| ≤ 2B(N+1)e^{−2A/5}(C″/q₁)^{5N/2} on D₁. Let N be the largest integer with (C″/q₁)^{5N/2} ≤ e^{A/5}. As log(C″/q₁) ≤ C(1+log 𝖢)𝓛, we get N ≥ c_\*A/((1+log 𝖢)𝓛) with c_\* independent of 𝖢, and N ≤ 0.08A. Hence |W| ≤ CBe^{−N} on D₁.
5. On D₁ |z−y_s| ≥ 7r₀/64, so |Π_n| ≤ |W|(256/7)^{ΣN_s}, log(256/7) < 3.6. By (3.14), ΣN_s ≤ 2AΣ_s1/k_s ≤ C𝖢^{−100/101}A/𝓛. For 𝖢 large this gives 3.6·ΣN_s ≤ N/2, so |Π_n| ≤ CBe^{−N/2} ≤ CBe^{−cA/𝓛} on D₁.

This is the conclusion of Step 6. ∎

### 5.2 Lemma 8.1 without Hall's theorem

1. For x ∈ [−u_\*,u_\*] let D(x) = #{zeros of f in [−u_\*,x]} − #{zeros of g in [−u_\*,x]}, D = 0 to the left of −u_\*, and D(x) = D(u_\*) for x > u_\*. (8.1) gives D(y)−D(x) ≥ −𝗇 for x ≤ y.
2. Let D̃(x) = min_{y≥x}D(y) on [−u_\*,∞). It is nondecreasing and D̃ ≤ D ≤ D̃+𝗇. At a point x₀ > −u_\* where D̃ jumps, D̃(x₀−) = D(x₀−); so the jump is at most the multiplicity of x₀ as a zero of f. The same is true for the value D̃(−u_\*) if it is positive. So the jumps of D̃ form a sub-multiset of the zeros of f. Let 𝒵₁ be the other zeros of f in [−u_\*,u_\*], and q = max(0,−D̃(−u_\*)) ≤ 𝗇.
3. The function a = D−D̃ (extended by 0) takes values in {0,…,𝗇} and lives on [−u_\*,u_\*]. Its derivative is Σ_{ζ∈𝒵₁}δ_ζ+qδ_{−u_\*}−Σ_iδ_{π_i}. So R(u) := (u+u_\*)^q∏\_{𝒵₁}(u−ζ)/∏\_i(u−π_i) = exp∫a(x)(u−x)^{−1}dx, up to a sign for real u in the support.
4. Write a = Σ_{k≤𝗇}1_{E_k}, E_k = {a ≥ k}. By the identity of Stein and Weiss (for finite unions of intervals it follows from Vieta's formulas, like Boole's identity), |{u : |∫\_{E_k}(u−x)^{−1}dx| > K}| = 2|E_k|/sinh K ≤ 10u_\*e^{−K}. So |R| ≥ e^{−𝗇K} outside a set of measure ≤ 10𝗇u_\*e^{−K}.
5. H₁ = F·R^{−1}·((u+u_\*)/ρ)^q is holomorphic in D(0,ρ). On |u| = ρ/2 it is ≤ e^{Ξ+𝗇/15}. At u₁ it is ≥ e^{−Ξ−2𝗇}64^{−𝗇} ≥ e^{−Ξ−6.16𝗇}.
6. By Lemma 6.1, |F| ≥ |H₁||R| ≥ exp(−30K(Ξ+6.16𝗇)−K𝗇) ≥ exp(−200K(Ξ+𝗇)) on [−ρ/16,ρ/16] outside a set of measure ≤ (ρ+10𝗇u_\*)e^{−K} ≤ (𝗇+1)ρe^{−K}.

This is the statement of Lemma 8.1. The number of zeros of g does not occur. ∎

## 6. Numerical tests (evidence only, not part of any proof)

The programs are in `checks/main-audit-a`.

- *Proposition 4.1* (λ = 6, 20, 100; golden and silver mean; 40000 eigenvalues). The largest d𝒩-measure of X over all (μ,β) decreases with ε roughly like ε^{0.35…0.5} for every tested E ≠ 0, without a plateau. Example (λ = 20, golden mean, E = 0.3): 0.302, 0.196, 0.133 for ε = 10^{−2}, 3·10^{−3}, 10^{−3}. For E = 0 and max(|1+μ|,|1−β|) ≥ 0.02 it is 1.0, 0.25, 0.10 at the same ε. The Hölder quotient with exponent 0.4 is about 0.41 for all three λ, that is uniform in λ.
- *Identities of Section 4* (random E, μ, β, 𝔫′, 𝔫″, z): correct to 10^{−14}; boundary values of G to 10^{−11}; l = 0 on the spectrum and l > 0 in the gaps. For 20000 random symmetric measures the suprema in Step 8 stay above 0.009 and 0.55.
- *Section 3* (λ = 8, 20, 100): 𝒩(ℰ(x)) = 1−2‖x‖ up to 5·10^{−5}. With 60 digits, λ = 400 and κ down to 10^{−22}: |Ψ_x(n)|e^{5|n|}κ² ≤ 0.012, and |ℰ′(x)| was never smaller than about κ^{0.94}.
- *Lemma 5.1* (70 digits, λ = 400, M = 80, energy at the smallest allowed distance from the resonance): log‖(H−E)g−δ₀‖ between −41 and −38, needed ≤ −16; log‖g‖ = 32.12, allowed 32.13. The rate γ₂ = 5 needs λ ≥ 2e⁵ ≈ 297. Outside this range, at λ = 8, the same test (with fewer modes) gave about −16, so there the bound is not always met; this is no contradiction.
- *Lemma 6.1* (3000 random or adversarial products): the constant needed was at most 1.9 (text: 30).
- *Lemma 8.1* (random and adversarial zero sets with clusters, multiplicities and common zeros, 12 to 1500 modes; random real symmetric matrix families with 8 to 10000 modes, rank 1 to 4): the constant needed was at most 0.37 (text: 200), and it did not grow with the number of modes.

## 7. Use of these statements in the other sections

I compared each use with the statement. Sections 9 to 11 use (3.7)–(3.9), Lemmas 3.2, 3.3, 5.1, 6.1–6.3, 7.1–7.4, 8.1, 8.2, (5.1), (5.2) and (6.1) with their hypotheses satisfied. In 9.6 and 9.7 𝗇 = 2𝗋 is the defect, u_\* ≤ ρ/64 and u₁ ∈ [ρ/32,ρ/16]. In Section 10 M₁^{σ₀} ≥ N^{3σ} and the scales satisfy the size conditions of Lemmas 7.1, 7.3, 7.4. In Section 24 the offset is the smallest one allowed in Lemma 7.4 (i). In Part II, Lemma 6.1, Lemma 6.2 (also on ℤ, with other rates), (5.1), (5.2), (5.4), Lemma 6.3 and Lemmas 8.1, 8.2 are used as stated or with the changes listed there; I checked that these changes are harmless in the proofs of my part. Part II uses nothing from Sections 3, 4, 5.2, 5.3, as the reading guide says.

12.1 (uniformity in λ; order of the constants σ, c₃, ε_a, ε, then M₂, then λ₀; where the symmetry of d𝒩 is used; the exponents), 12.2 and 12.5 agree with the proofs; nothing is circular. The attribution in 12.4 is correct: Lemma 6.3 is a version of BK, Proposition 4.2, and Lemma 6.2 of BK, Proposition 10.1 (compared with the source).

## 8. What I did not check

- The proofs of the quoted theorems (Q1)–(Q5), except the passages needed to confirm constants and uniformity, and the step completed in the Appendix.
- The correctness of Sections 9 to 24 beyond the use of my statements.
- The results of the texts on P411 and P412 of this collection that are mentioned in 1.2 and 12.4. No proof in Sections 1 to 8 uses them.
- The literature search in 12.4.

## 9. Comparison with the reports on earlier drafts (after the report was written)

Seven other AI agents had read drafts of the text before the audit; their reports are not published. I read the three reports that concern Part I, and searched the other four for remarks on my sections. They also found no gap in Sections 1 to 8. The slips they list there and in Section 12 refer to earlier drafts, and all of them are repaired in the audited version. Examples: the stopping rule for |y_i−y| = l₀+1 in Lemma 6.3, "has length ≤" in Lemma 7.4, λ₁(c₀) in 12.1 item 2, (Q1) in 12.1 item 1.

One point was new to me: one of these reports notes that the degree estimate in the source of (Q4) is not completely justified. I checked this in the source and verified the replacement argument; it is remark 4 in Section 3. The observation about Case 1 there is mine. No verdict changed.
