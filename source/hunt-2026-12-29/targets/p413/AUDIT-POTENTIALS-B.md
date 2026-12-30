*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version (version 1) of `NOTE-ALL-ANALYTIC-POTENTIALS.md`, 26.5 to 26.8 and 26.10. No correction was necessary. The optional wordings in R1, R2, R3 and R9 and the explanation in R5 are taken into the published version; R4 and R6 to R8 are explanations and are not carried out. The programs are in `checks/potentials-audit-b`. sha256 of the original report: afa736bcbcc961e96365c2c09e9e0c3def5974b502e7348770960bcac6187823.*

# Audit B of "P413, second extension: every phase difference for all analytic potentials": 26.5 to 26.8 and 26.10

Object: the audited version of `NOTE-ALL-ANALYTIC-POTENTIALS.md`, sha256 8b091e683060482e0ec01e2c00bc32abcabcccfa0612ac6b4a6909bd96f3229c (checked).
Compared with: version 3 of `NOTE.md` (8c5590d4…a6058b, checked), called the main text here, and version 1 of `NOTE-EVERY-PHASE-DIFFERENCE.md` (34b7dbd1…db8818, checked).
Report written on 30 December 2026 by an AI agent. No human has checked it.

## 0. Verdicts

| Statement | Place | Verdict |
|---|---|---|
| Lemma 25.5 with (26.14) in place of the first half of (T2) | 26.5 | **VALID** |
| Reflection (26.15), expansion (26.16), for every odd v | 26.5 | **VALID** |
| (26.17), (26.18) | 26.5 | **VALID** |
| Proposition 26.8 for N ≤ (4log λ)^{2/ε}+1 | 26.5 | **VALID** |
| (26.19), the list of the modes, (26.20) | 26.6 (1), (2) | **VALID** |
| Reduction, (26.21), no coupling between flat modes and core modes | 26.6 (3)–(5) | **VALID** |
| Reference point: s₁, claim for ζ = 𝗂, real ζ | 26.6 (6) | **VALID** |
| (T1)–(T5), claim 𝗋 ≤ m₀⁸+25K₀²+#𝒞 | 26.6 (7) | **VALID** |
| Proposition 26.8 for N > (4log λ)^{2/ε} | 26.6 (8) | **VALID** |
| Proposition 26.9 | 26.7 | **VALID** |
| Theorem 9 (a), (b), (c), (d) | 26.8 | **VALID** |
| 26.10 (delicate steps, dependencies, order of the constants) | 26.10 | **VALID** |
| Corollary 10 (not in my part, checked in passing) | 26.1 | **VALID** |
| **My part as a whole** | | **VALID** |

These verdicts take 26.2–26.4 as given (subject of `AUDIT-POTENTIALS-A.md`) and also the one-particle part of the main text (Sections 14–17, 23). I found no gap and no wrong statement. No correction is necessary. Section 9 lists nine remarks; they are explanations, not errors.

The step that I find most critical is the measure estimate of Lemma 25.5: the final bound may contain the number 𝗋 of exceptional dimensions, but not the number (of order N) of the flat modes. I give a second proof of its core, Lemma 8.1, by another method (Section 10). For the second critical step, the reference point in 26.6 (6), I give a variant that uses less information (Section 11).

## 1. How I worked

I made seven complete passes through my part, and one more reading of 26.1–26.8 while I wrote this report. Every formula was derived again, and every quoted statement was read at its source with its hypotheses. I read no report or draft check by anybody else. The numerical experiments (Section 12) are evidence and not proof.

Notation is that of the text. "N ≥ C" always allows C to depend on v, R, m, c₀, M₃, and on nothing else.

## 2. 26.5, small scales

**2.1 Lemma 25.5 in the form (26.14).** I went through 9.4, 9.6, 9.7 and the proof of Lemma 25.5 with u = s.

*Schur complement.* Let 𝖰 = P₂TP₂, X = P_fTP₂. We have |𝖰(0)| ≥ η_\*, and for |s| ≤ 3ρ_\*/2 ≤ ρ_T the change of 𝖰 is ≤ (3/2)C_Tρ_\* ≤ η_\*/2 if c₉ ≤ 1/(3C_T). So ‖𝖰(s)^{−1}‖ ≤ 2/η_\*. With ℛ = ℛ_f−X𝖰^{−1}X^⊤

  ‖ℛ(s)‖ ≤ q+C_T|s|²+(2/η_\*)(q+C_T|s|)² ≤ (C₁₃/η_\*)(q+|s|²), C₁₃ = 5C_T².

The new term C_T|s|² in (26.14) costs nothing, because η_\* < 1. ℛ(s̄) = ℛ(s)\*, because T is complex symmetric and real on ℝ.

*9.4(a).* Let |E| ≤ u₀g_\*/4 and u₀ ≤ |s| ≤ ρ_\*. Then |sg_a−E| ≥ ¾|s|g_\*, and ‖ℛ‖ ≤ |s|g_\*/8+(C₁₃ρ_\*/η_\*)|s| ≤ |s|g_\*/4, since ρ_\* ≤ c₉η_\*g_\*. Only |g_a| ≥ g_\* is used.

*9.4(b).* C₁₄ = 52C₁₃, u_\* = (η_\*|E|/C₁₄)^{1/2}. From |E| ≤ ρ_\*² and (T5): u_\* ≤ ρ_\*/64 and |E|/u_\* = (C₁₄|E|/η_\*)^{1/2} ≤ g_\*/4. Cauchy's estimate on |z−u| = |u|/2 gives ‖(ℛ/u)′‖ ≤ (4C₁₃/(η_\*|u|²))·(13/4)u_\*² = |E|/(4|u|²), so ς𝖬′ ≥ |E|/(2u²). For non-real u the term ℛ/u contributes at most ½π|y||E|/(4|u|²) < ½|E||y|/|u|² to the imaginary part, and −E/u contributes Ey/|u|². So there are no non-real zeros. ‖ℛ(0)‖ ≤ C₁₃q/η_\* ≤ |E|/2, so 𝖲̂(0) is invertible.

*9.6.* det T ≢ 0 by (T4), det T̂ ≢ 0 by (a). Interlacing gives 0 ≤ n_T−n_T̂ ≤ 𝗋. On (0,u_\*], and on [−u_\*,0), all crossings of T̂ have one direction, and the order of a zero of det T̂ is dim ker 𝖬. So the defect is ≤ 𝗋 on each side of 0, and 𝗇 = 2𝗋. The reference point is u₁ = s₁ ∈ [ρ_\*/25,ρ_\*/20] ⊂ [ρ_\*/32,ρ_\*/16]. For |E| < e^{−K} the condition is |E| ≤ (u_m/2)g_\*/4 with u_m = e^{−K/4}, so g_\* ≥ 8e^{−3K/4} is sufficient. (T5) gives more: e^{−K/8} ≤ c₉η_\*ρ_\*g_\*² implies g_\* ≥ e^{−K/16}.

*9.7.* For |u| ≤ |E|/(4C_T), |u| ≤ u_\*: |ug_a| ≤ |E|/4, ‖ℛ‖ ≤ |E|/4. In the remaining part of |u| ≤ u_\* the eigenvalues of ς𝖬 increase at least at the rate |E|/(2u_\*²) = C₁₄/(2η_\*) ≥ 1. The exceptional measure is ≤ (2𝗋+2)ρ_\*e^{−K}+4dim𝖥_f·e^{−K}, respectively ≤ C₀ρ_\*e^{−K}+2e^{−K/4}; both are ≤ ½e^{−K/6}.

So the special form u(s) = sin(πs)/π is used nowhere, and the claim of the text is right. c₉, C₉ depend only on C_T and ρ_T.

**2.2 (26.15), (26.16).** With −φ ≡ 2t_\*+pω and v odd: v(φ+t_\*+s/2+nω) = −v(t_\*−s/2+(p−n)ω), for complex s, |s| ≤ ρ₀. The factor (−1)^n changes the sign of the hopping. This is (26.15). v(x+s/2)−v(x−s/2) is odd in s, so its expansion has no quadratic term; this is (26.16) with a constant that depends only on v. No property of the cosine is used.

**2.3 Comparison of the scales.** M ≤ M₃+C(log N)^{1000}, 𝗁 = exp(−M^ζ/4). Powers of k are ≤ 𝗁^{−1/100}, because log k ≤ M^{σ₃} and σ₃ < ζ. Powers of 𝗁^{−1} are ≤ e^{K/100} and ≤ ρ^{−1/100}, because K and m₀ are powers of N. All this holds for N ≥ C, and α does not enter. In this range log N ≤ C+C·log log λ, so e^M ≤ λ^{α/100} for λ ≥ λ₃(M₃,α). This is the only place where α enters. The order of the constants is right.

**2.4 (26.17), (26.18).** (26.17) is (t4); its condition |n−p′| ≤ exp(M^{σ₃}) holds as |n−p′| ≤ k+½. For |n₁−n₂| > R, n₁+n₂ ≠ p the site p−n₂ belongs to I and is neither n₁ nor p−n₁, so |Ṽ_{t_\*}(n)| ≥ 𝗁−ρ². For a line n₂ = n₁+d, |d| ≤ R:
- F_d is bounded and holomorphic uniformly in λ, also for d = 0 (this is the purpose of the weight).
- |{|F_d| < 𝗁}| ≤ C𝗁^c follows from (26.2) for d = 0, and from Lemma 14.1(ii) with (Φ′) for d ≠ 0.
- The boundary points of {|F_d^{pol}| < ¾𝗁} are zeros of a trigonometric polynomial of degree 2𝖽. So there are at most 4𝖽 arcs. (If this polynomial vanishes identically, the set is empty. It is not the whole circle, because its measure is ≤ C𝗁^c < 1.)
- Each arc has length ≤ C𝗁^c < c₀(3k)^{−τ} and contains at most one point t_\*+n₁ω.

So #𝓡₁ ≤ (2R+1)4𝖽 ≤ CM^ζ ≤ K.

**2.5 (T1)–(T5)** with ρ_\* = 𝗁^{10}, η_\* = 𝗁², g_\* = 𝗁⁵.
- *Basis on I₊, I₋.* On I₊ (and on I₋) no two sites are reflections of each other, so (26.17) gives gaps ≥ 𝗁. After conjugation with λ^{0.6|n−a|} the hopping has norm ≤ 2λ^{−0.4}, which is small against 𝗁. The two blocks I₊×I₋ and I₋×I₊ have distance > 1; so ⟨Φ_a,T(s)Φ_{a′}⟩ = 0 for a, a′ in different blocks. The outer edges of the blocks are edges of S. So T(0)Φ_a+EΦ_a lives only at the inner edges, at distance ≥ K₀/4−1 from a or p−a, and it is ≤ Cλ^{−K₀/10}.
- *Slopes.* (v(t_\*+aω),δ_a) is an M-mode, because 2/λ ≤ exp(−M^{ζ′}). (t3°) needs |a−p′| ≥ M³, and |a−p′| ≥ K₀/2−1. So |v′(t_\*+aω)| ≥ 𝗁⁴ and |g_a| ≥ 𝗁⁵.
- *(T3).* ‖Ṽ_{t_\*}u‖ ≤ 3𝗁²‖u‖. Off n₁+n₂ = p this gives 6𝗁‖u‖. On n₁+n₂ = p the orthogonality to Φ_a gives Cλ^{−1/2}‖u‖ for each a. The number of conditions is ≤ K+K₀+1.
- *(T4).* All sites of S are controlled by (26.2) or by Lemma 14.1(ii) with (Φ′). The s-interval [−1,1] corresponds to one period of t.
- *(T5).* ρ_\*/(η_\*g_\*) = 𝗁³; η_\* = 𝗁²; |E| ≤ ρ² ≤ 𝗁^{20}; e^{−K/8} ≤ c₉𝗁^{22}; dim𝖥_f+𝗋 ≤ 2k+1+CK ≤ e^{K/10}.

The result is exp(CK²·K·K) = exp(CN^{12σ}) ≤ exp(N^{0.03}) outside a set of measure ≤ e^{−K/6} ≤ e^{−N^{2σ}}. The hypotheses (L̃)\_{m₀}, (L̃)\_{M̃} are not used in this range.

## 3. 26.6 (1), (2)

**(26.19).** From (26.15) at s = 0, h₂(0)𝖱χ_j = −𝖱h₁(0)χ_j = −E_j𝖱χ_j−κ_j𝖱χ_{j\*}. Together with (m3) this is (26.19), with the signs of the text. If κ_i ≠ 0, then r_i ≥ K₀/4 and |κ_i| ≤ e^{2M_♯−K₀/4} ≤ e^{−2000K} ≤ q².

**The list is complete.** Partners come from the same class, and both get centres at the distance r_C; so r_{i\*} = r_i exactly. Therefore a partner of i ∈ 𝓘_f is in 𝓘_f, also if r_i is close to K₀, and a partner of i ∈ 𝓘_n is in 𝓘_n. Let i, j ∈ 𝓘_n∪𝓘_f, not both in 𝓘_n. Then one of the two indices is in 𝓘_f. (m4) is stated for i ∈ 𝓘_f, but it can be used with the roles exchanged, because j ∈ {i,i\*} is equivalent to i ∈ {j,j\*}. So j = i (flat), or j = i\* (diagonal), or |E_i−E_j| ≥ 𝗀 (generic). There is no fifth case.

**(26.20).** The pairs outside 𝓘 are: i ∈ 𝓘_∞; j ∈ 𝓘_∞; (i,i\*) with b₀ < r_i ≤ k. The first two sums are ≤ e^{−k/2} by the last statement of (m1) and r(p−y₂) = r(y₂). For the third sum p−a_{i\*} = a_i, so each term is ≤ 16exp(8M_♯−½(|y₁−a_i|+|y₂−a_i|)), and |y₁−a_i|+|y₂−a_i| ≥ 2(b₀−|ξ(y)|). There are at most 5k terms, and (80k)^{1/2} ≤ e^{M_♯}. The consequence ‖(1−P)v‖ ≤ e^{−N/3}‖v‖ follows by summing over the ≤ (20N+1)² sites of the support.

## 4. 26.6 (3)–(6)

**(3), (4).** On supp w we have |ξ| ≤ 10N, while 𝒞 lies at |ξ| ≥ 20N−20M̃; so U_ζBw = UBw. The weight is ≥ 1, so (25.7) gives the reduction. Λ ≤ ½exp(N^{0.03}) is below e^{N/6}.

**(5).** ⟨Φ_i,H⁰_{t_\*+s/2}Ψ_{jl}⟩ = δ_{il}⟨χ_i,h₁(s)χ_j⟩−δ_{ij}⟨χ_i,h₁(−s)χ_l⟩, because 𝖱 is orthogonal and h₂(s)𝖱 = −𝖱h₁(−s). If i ∈ 𝓘_f and j, l ∈ 𝓘_n, both terms are 0, for every complex s with |s| ≤ ρ₀.

**Choice of s₁.** The bad set for the strip sites has measure ≤ CNM̃e^{−M̃^σ}, and M̃^σ ≥ M₀² ≥ m₀². The bad set for the free sites with r ≤ 3K₀ has measure ≤ CK₀²exp(−M̃^{σ₀}). Lemma 20.1 needs |n₁−n₂| ≤ exp(M̃^{1/6}); here 6K₀ is only a power of N. The length of [ρ/25,ρ/20] is ρ/100, so s₁ exists.

**(6a).** T_𝗂(s₁)−𝗂P1_𝒞P is self-adjoint, hence ‖1_𝒞v‖² = Im⟨v,T_𝗂(s₁)v⟩ ≤ δ₁. On Q_{M̃}(n), |ξ(n)| ≤ b₀−𝖫/2−M̃, the residual of H^U−E consists of three terms: ≤ δ₁, ≤ CM̃e^{5M_♯−5M̃} by (26.20), and ≤ ‖1_𝒞v‖. The sum is ≤ e^{−4M̃}. (25.6) gives |v(n)| ≤ e^{−M̃/45}; the factor 8λ² ≤ 8exp(m₀^{1/2}/2) is harmless. The other strip sites with |ξ| ≤ b₀+𝖫 are in 𝒞. So ‖1_𝒢v‖ ≤ δ₂, and ‖P(H¹−E)v‖ ≤ Cδ₂.

**(6b), orders.**

| Part of v | Size | Reason |
|---|---|---|
| generic | C𝗀^{−1}ρ | residual O(ρ) from H¹−H₀, energy gap 𝗀/2 |
| diagonal | 2δ₂ each, ≤ 5k of them | the function lives in 𝒢 up to e^{4M_♯−3M̃/4} |
| flat, i ∈ 𝓘_f | C𝗀^{−2}ρ | right side ≤ C𝗀^{−1}ρ², divided by 𝗀ρ/30 |

For the flat modes the sum contains only pairs j ≠ l with i ∈ {j,l}. These are generic or diagonal, because i ∈ 𝓘_f. So the core part of v, which has norm about 1, does not enter; otherwise the right side would be of order ρ, and the argument would fail. The slope bound (m5) is used only for i ∈ 𝓘_f. All powers of 𝗀^{−1} = e^M are ≤ exp(Cm₀^{1/2}), so 𝗀^{−2}ρ is small.

**(6c).** Every strip site of 𝐐 is in 𝒢. Every free site of 𝐐 is good for (H¹,E), and there |((1−P)(H¹−E)v)(y)| ≤ e^{−N} by (26.20), since |ξ(y)| ≤ b₀/2. So |v(n)| ≤ e^{−M̃/60} and ‖1_𝐐v‖ ≤ e^{−M̃/70}. By (m1) the core part has norm ≤ e^{−K₀} outside 𝐐. Together with (6b) this contradicts ‖v‖ = 1. No information on energies or slopes of core modes is used.

**From ζ = 𝗂 to real ζ.** π(ζ) = det(1+(ζ−𝗂)Y) has degree ≤ #𝒞, π(𝗂) = 1, |π| ≤ e^{Ξ′} for |ζ| ≤ 16, Ξ′ = 11M̃·#𝒞. Lemma 6.1 for z ↦ π(16z), z₁ = 𝗂/16, with 3 in place of K excludes a set of measure ≤ 2e^{−3} < ¼ in [−⅛,⅛]. So there is a real ζ ∈ [−2,2] with |π(ζ)| ≥ e^{−90Ξ′}, and the resolvent identity gives e^{CM̃³}. ζ is fixed before s varies. So T(s) is real for real s, as Lemma 25.5 requires.

## 5. 26.6 (7), (8)

**(T2).** On supp U_ζ and for i ∈ 𝓘_f: |n₁−a_i|+|n₂−(p−a_i)| ≥ 2r_i−𝖫 ≥ K₀, so ‖U_ζP_f‖ ≤ CkK₀e^{4M_♯−K₀/4} ≤ q/10, because K₀/4 ≥ 2500K. ‖P_fH₀P_c‖ ≤ Ckq². ‖ℛ_f(s)‖ ≤ q/10+C|s|³. So q = e^{−100K} is right.

**(T3).** The conditions are: ≤ m₀⁸ strip sites (Lemma 26.1(c) with t = t_\*, j = p; 2(b₀+𝖫) ≤ 100N ≤ exp(m₀^σ/4)); #𝒞; (#𝓘_n)² ≤ 25K₀² core modes. For u in the spectral subspace that satisfies them:
- (H⁰_{t_\*}+U_ζ−E)u has the parts P_cT(0)u (≤ η₀), P_fT(0)u (≤ q), and (1−P)(…), which is ≤ Ce^{5M_♯−5M̃} where |ξ| ≤ b₀−𝖫/2.
- (25.6) at the scale m₀ gives |u(n)| ≤ Cλ²e^{−m₀^b}‖u‖ at the strip sites that are not in 𝒞. The loss e^{m₀^b} is compensated by η₀ = e^{−2m₀^b}.
- So ‖1_{𝒢₀}u‖ ≤ δ₃‖u‖ and ‖P_c(H₀−E)u‖ ≤ Cδ₃‖u‖. The generic part of u is ≤ 2𝗀^{−1}(Cδ₃+2q²)‖u‖, the diagonal part ≤ Ckδ₃‖u‖. Flat modes are absent since u ∈ 𝖥_c, core modes by assumption. So ‖u‖ ≤ ½‖u‖, and u = 0.

**(T5).** ρ/η₀ = e^{−m₀+2m₀^b} ≤ c₉𝗀; |E| ≤ ρ²; K/8 ≥ m₀+2m₀^b+2M+C, because K ≥ m₀²; dim𝖥_f+𝗋 ≤ 5k+CK² ≤ e^{K/10}.

**(8), exponents.** 𝗋+1 ≤ CK², Ξ₁+K ≤ CK. So the bound is exp(CK⁵) = exp(CN^{15σ}), and 15σ = 1.5·10^{−4} < 0.03. For N > (4log λ)^{2/ε} we have m₀^{1/2} ≥ N^{ε/2} ≥ 4log λ, that is λ⁴ ≤ exp(m₀^{1/2}). K and k are powers of N. I checked all these comparisons of exponents with exact rational numbers (`checks/potentials-audit-b/e7_exponents.py`). The exceptional measure e^{−K/6} is much smaller than ρ², so the statement is not empty.

## 6. 26.7

**Start and constants.** Lemma 26.1(b) needs λ^{α/2} ≥ 8e^{2√M}. For M ≤ M₄^{2/ε} we have √M ≤ M₄^{1/ε}, and λ₀ ≥ (8exp(2M₄^{1/ε}))^{2/α} is sufficient. λ₀ ≥ 4^{1/α} gives 2λ^{−α/2} ≤ 1, which is needed for Section 6 with Δ_β. The order is M₃; then M₄(v,R,m,c₀,M₃), which contains the constant "N ≥ C" of Proposition 26.8; then λ₃(M₃,α) and λ₀. M₄ does not depend on α, φ, f, λ, for the reason given in 2.3. The bound C_V of the potential Ṽ does not depend on λ (26.2). For N > M₄^{2/ε} we have m₀ ≥ N^ε > M₄², so (L̃) is known at m₀, M₀, M̃ < N.

**Step 1.** For S = Q_L(y) ⊂ Q_N(x₀): |y₁−y₂| ≤ 5N, and |j−y₁−y₂| ≤ 2L+M₀ implies |j−j₀| ≤ 5N; so (20.4) holds for t ∈ 𝒯. If v is not odd or |E| ≥ 𝔬, (20.4) holds without a condition on t, and 𝒯 is the whole circle. Lemma 20.4(ii) is used for free sites only, and there (Φ′) is sufficient, since n₁−n₂+j ≠ 0 for |j| ≤ M₀. The strip sites are counted by Lemma 26.1(c), and (25.5) translates between H⁰ and H̃. M₀⁸ ≤ ½l₀^{4/5} holds since 48ε < 4c₃/5. The components of 𝒯 have length ≥ cN^{−1.01}, so (W1), (W2) of Lemma 20.5 can be used on each of them.

**Step 2.** For t ∉ 𝒯 there are ≤ 22N pairs (p,t_\*). r(n_i) ≤ ½(7N+5N) = 6N ≤ 10N, so Proposition 26.8 gives (D2), because N^{0.03} ≤ l₀^{0.9}. The four items cover Q_N(x₀):

| Sites | Item |
|---|---|
| \|n₁−n₂\| ≤ 3m₀ | 1 |
| \|n₁−n₂\| > 3m₀, \|n₁+n₂−p\| > m₀ | 2 |
| \|n₁−n₂\| > 3M₁, \|n₁+n₂−p\| ≤ m₀ | 3 |
| 3m₀ < \|n₁−n₂\| ≤ 3M₁, \|n₁+n₂−p\| ≤ m₀ | 4, at most Cm₀M₁ sites |

*Item 2, signs.* y ≡ −(t_\*+(p−n₂)ω) = T(t_\*+(p−n₂)ω) with T: z ↦ −z and χ(T) = −1. By (16.1), if (e′,u′) is a mode of y, then −e′ is the energy of a mode of t_\* at p−n₂. So e+e′ is a difference of energies of modes of t_\* at n₁ and at p−n₂. By (26.3) |r(n₁)−r(p−n₂)| = min(|n₁+n₂−p|,|n₁−n₂|) > m₀. Here p−n₂ has the distance |n₁+n₂−p| > m₀ from n₁ and the distance |n₁−n₂| > 3m₀ from the reflected point p−n₁; both are needed. As |n₁−p′|, |p−n₂−p′| ≤ 10N ≤ exp(m₀^{σ₃}) and m₀ ≥ M₃, (t2′) applies. exp(−2m₀^{0.4})−ρ² ≥ exp(−2m₀^{0.6}) is the hypothesis of Lemma 18.1, and 2ρ² ≤ e^{−m₀/4} controls the change of the phases. 𝒥_{m₀,γ₃} ≤ ¼e^{−2γ₃m₀} gives "m₀-good" by (5.1), and (25.5) applies because |n₁−n₂| > 3m₀.

*Item 3.* M₁^{σ₀} ≥ N^{0.00012}, which is larger than N^{2σ} = N^{0.00002}; |n₁−n₂| ≤ 5N ≤ exp(M₁^{1/6}).

m₀⁸+Cm₀M₁ ≤ N^{4/5}, and m₀, M₁ lie in [N^ε,2N^{0.03}]. So (D1) holds, and Lemma 6.3 gives (L̃)\_N. The sum over the pairs (p,t_\*) is ≤ ½e^{−N^σ}.

## 7. 26.8

**Ω_φ.** The three excluded sets have measure ≤ ε₀/4 each: the complement of DC(c₀); (Φ′), uniformly in φ, by summing 2c₀(1+|j|)^{−τ}; Lemma 26.5. All conditions concern only ω, φ and the one-particle operators h, so Ω_φ does not depend on f (and also not on α). It is a Borel set by Lemma 26.5.

**Window.** After division by λ the window is |E−f₀| < λ^{−2+α}. With α/2 in the definition of 𝔈 and λ^{α/2} ≥ 4, every E with dist(E,𝔄₁) ≤ ¾λ^{−2+α}, |E| ≤ E_max belongs to 𝔈. So the energies E₀ of the comparison operator and the eigenvalues near E still have admissible weights.

**Elimination.** The truncated potential v^{[N]} is used only for the branches of eigenvalues. Goodness is always meant for the operator with the true potential. β(E) is admissible for E₀ since |E−E₀| ≤ CN/𝖶 ≤ ¼𝗐(E). At most five numbers 2^{i/2} are admissible for E₀, so the sum over the weights costs a factor 5. The potentials differ by ≤ 4λ²C(M+N)/𝖶 ≤ 𝖶^{−1/2}. In Case A, H̃^{fr}(s) = H̃_t^{E₀,β} with t = θ₁+se₁, 1/5 ≤ |e₁| ≤ 5. In Case B, |n₁−n₂| > 3M−2(M+M̃) on the squares in question, so the weight is 1 and U = 0. |E₀| ≥ 5δ′/8 ≥ δ′/2; so Lemma 20.4(i) and (F)\_{M̃} need no condition on φ. C_V may depend on λ here, because N is large depending on λ. The estimate is made for a fixed θ₁, so Borel–Cantelli gives "every θ₁, a.e. ω".

**Energy 0.** 0 ∈ 𝔄₁ ⊂ 𝔈. For every ω ∈ Ω_φ one uses (L̃)\_M at E = 0, β = β(0), and Lemma 20.1, and sums over M. The result is for a.e. t, as the theorem says. w = B^{−1}ψ is polynomially bounded if ψ is.

**Measurability.** {E ∈ 𝔈 : β(E) = β} is the intersection of an open and a closed set, hence σ-compact on the compact E-range. The projections are σ-compact, and Fubini's theorem can be used.

**Dynamical localization.** 𝔄₁ is closed. If 0 ∉ 𝔄₁, there are no energies |E| ≤ δ′\_N in 𝔄₁ for N large. If 0 ∈ 𝔄₁, T′\_N(ω) is defined with β(0), and 4λ²δ′\_N ≤ ¼exp(−γ_{M′}M′−M′^b) by (24.3). In (24.5) Bessel's inequality Σ_j|ψ_j(x)|² ≤ 1 is sufficient. For F = 0 outside 𝔄₁ the expansion of F(H_ω)δ_n contains only the eigenfunctions with E_j ∈ 𝔄₁. So the supremum over all such F is covered, and the statement is not stronger than what is proved.

**Corollary 10.** The translation n₂′ = n₂+k changes the interaction to f(·+k), with range R+|k| and value f(k) at 0. Ω = Ω_{½+η} does not depend on f. Here ω-dependent phases ½+kω+η are allowed, because in the new coordinates the phase difference is the fixed number ½+η.

## 8. 26.10, the general points, and the quoted statements

**26.10.** The list of dependencies is complete and has no circle: all scales used for (L̃)\_N are smaller than N, and (F)\_M does not depend on the induction. The five delicate steps are described correctly.

**General points.**
- *Is a constant used before it is chosen?* No. The order is c₀(ε₀); the constants of Section 15; M₂, λ₂; M₅, λ₅; M₆, λ₆; M₃; M₄; λ₃, λ₀.
- *Does a constant depend on something forbidden?* No. M₄ does not depend on α, φ, f, λ. λ₀ does not depend on φ, f, ω. Ω_φ does not depend on f and α.
- *Is a sentence stronger than what is proved?* I found none. "Every θ₁ and a.e. ω" in (a), "every ω ∈ Ω_φ and a.e. θ₁" in (b), and the supremum over F in (d) are all proved in this form.
- *Is there a hidden genericity assumption?* No. One hypothesis is easy to overlook: by 13.1 the smallest period of v is 1. If it is 1/q, the exceptional phase difference is given by ‖qφ−½‖\_𝕋 and not by ‖φ−½‖\_𝕋. The main text says this in 13.1, and Theorem 9 refers to 13.1. So nothing is missing.

| Quoted statement | Used for | Hypotheses in this use | Quoted correctly |
|---|---|---|---|
| (5.1)–(5.4), Lemma 6.3 | 26.7, 26.8 | Δ_β has matrix elements in [0,1]; ε′ = ε | yes |
| Lemma 6.1 | real ζ | \|z₁\| = 1/16 ≤ 1/8, Ξ′ ≥ 1 | yes |
| 9.4, 9.6, 9.7, Lemmas 8.1, 8.2 | (26.14) | see 2.1 | yes |
| Section 10 | 26.7 | see 6 | yes |
| Lemma 14.1(ii) | (26.18), (T4) | \|E−U(n)\| ≤ 2E_max, slopes 1 | yes |
| (16.1), Lemma 18.1 | 26.7, item 2 | exponent β = 0.6 > ζ = 0.4 | yes |
| Proposition 18.2, Lemmas 20.1, 20.4, 20.5 | 26.6–26.8 | free sites; \|n₁−n₂\| ≤ exp(M^{1/6}) | yes |
| Section 11, 22.1–22.3 | 26.7, 26.8 | see 7 | yes |
| 24.1–24.5 | (d) | see 7 | yes |
| (25.3), (25.5)–(25.7), Lemma 25.5 | everywhere | valid for the weights of 26.2 | yes |
| 25.6 (3), (4), (6), 25.8 | 26.6, 26.8 | see 4 and 7 | yes |
| Lemmas 26.1, 26.5, 26.7, (26.2) | 26.5–26.8 | 2M_♯⁴ ≤ K₀ ≤ k/10; M₃ ≥ C | yes |

## 9. Remarks (no errors; nothing has to be changed)

I have no finding of the level "minor fix" or higher. The remarks say where a reader may stop. For R1, R2, R3 and R9 an optional wording is given.

| No. | Place | Remark |
|---|---|---|
| R1 | (26.14) | G is, as in (T2), diagonal in a real orthonormal basis with real entries. *Optional:* "with G as in (T2)". |
| R2 | 26.5, "(T5) is clear" | (T5) also contains η_\* ≤ c₉ and dim𝖥_f+𝗋 ≤ e^{K/10}. Both hold (see 2.5). *Optional:* add "η_\* = 𝗁², dim𝖥_f+𝗋 ≤ 3k+CK". |
| R3 | proof of (26.20) | The third sum runs only over those i that have a partner. *Optional:* write this under the sum. |
| R4 | (6a), (6c) | (25.6) is applied to complex v. This is allowed, since the inequality comes from a linear identity with real g. |
| R5 | (6), (7) | For φ = ½ and p even the central eigenfunction has slope exactly 0 (by symmetry). So a proof that needs slopes of all modes would fail. The text uses slopes only for i ∈ 𝓘_f. |
| R6 | Lemma 25.5 | For φ = ½ and even f the matrices T(s), T(−s) are unitarily equivalent (n ↦ (p,p)−n). So eigenvalues can touch 0 quadratically, and then the bad set {σ_min < δ} has a measure of order δ^{1/2}. This agrees with the two sides of 0 in 𝗇 = 2𝗋. |
| R7 | everywhere | Conditions like M̃^{0.05} ≥ 300 make "N ≥ C" astronomically large. This is harmless. |
| R8 | 26.5 | "Every fixed power of k is ≤ 𝗁^{−1/100}" is used for several fixed powers. The number of powers is finite and does not depend on α, so one C is sufficient. |
| R9 | 26.8 (2), (3) | 11.2 and 11.3 are written for \|ψ(n)\| ≤ C(1+\|n\|)²; Theorem 9 (like Theorems 1 and 4) says "polynomially bounded". The proofs are the same for every power. *Optional:* "(1+\|n\|)^A with any A". |

## 10. Second derivation A: the measure estimate without Hall's theorem and without interlacing quotients

**Why this step is critical.** det T(s) has about N zeros near s = 0. So Lemma 6.1 for det T alone can only give a bound that is worse than exp(−cN). This is useless for (D2), where exp(−L^{0.9}) is needed for all L ≥ l₀, l₀ ≈ N^{0.096}. Everything rests on Lemma 8.1: only the defect 𝗇 enters, not the number of zeros.

**Lemma 8.1′.** *Let ρ > 0, 0 < u_\* ≤ ρ/64, f, g holomorphic in D(0,ρ), f ≢ 0, g ≢ 0. Let all zeros of g lie in [−u_\*,u_\*], and #{zeros of f in J} ≥ #{zeros of g in J}−n for every compact interval J ⊂ [−u_\*,u_\*], with an integer n ≥ 1. Let F = f/g, Ξ ≥ 1, |F| ≤ e^Ξ on |u| = ρ/2, |F(u₁)| ≥ e^{−Ξ}, ρ/32 ≤ |u₁| ≤ ρ/16. Then for K ≥ 1*

  |{u ∈ [−ρ/16,ρ/16] : |F(u)| < exp(−250K(Ξ+n))}| ≤ 2ρe^{−K}.

*Step 1 (counting functions).* For real x ≤ u_\* let N_f(x), N_g(x) be the numbers of zeros of f, g in [−u_\*,x] (0 for x < −u_\*), and D = N_f−N_g. The hypothesis gives D(x)−D(y) ≥ −n for y < x ≤ u_\*. Let D₁(x) = max(0,max_{y≤x}D(y)), D₂ = D₁−D. Then 0 ≤ D₂ ≤ n, and D₁ is a nondecreasing integer valued step function. If D₁ jumps at x, then D₁(x) = D(x) and D₁(x−0) ≥ D(x−0). So the jump is at most the multiplicity of the zero x of f.

*Step 2 (a holomorphic function).* Let d = D₂(u_\*), and let Θ(u) = ∏\_x((u−x)/ρ)^{D₂(x)−D₂(x−0)}, the product over the jumps of D₂. The divisor of F on [−u_\*,u_\*] is dD, that of Θ is dD₂. So F₁ = FΘ has the divisor dD₁ ≥ 0 there, and F₁ is holomorphic in D(0,ρ). Partial summation gives

  log|Θ(u)| = d·log(|u−u_\*|/ρ)+Re∫\_{−u_\*}^{u_\*}D₂(x)/(u−x)dx.

For |u| > u_\* the integral is ≤ 2u_\*n/(|u|−u_\*) in modulus. So |Θ| ≤ e^{n/15} on |u| = ρ/2, and log|Θ(u₁)| ≥ −n(log 64+2) ≥ −7n. Lemma 6.1 for z ↦ F₁(ρz/2) with Ξ+7n gives |F₁(u)| ≥ exp(−30K(Ξ+7n)) on [−ρ/16,ρ/16] outside a set of measure ≤ ρe^{−K}.

*Step 3 (the bounded part).* For real u, not a jump of D₂, let H(u) = p.v.∫D₂(x)/(u−x)dx. If |u| ≤ ρ/16, then |Θ(u)| ≤ e^{H(u)}, so |F(u)| ≥ |F₁(u)|e^{−H(u)}. *Claim: |{H > 2Kn}| ≤ 8u_\*e^{−K}.* If D₂ = 0 almost everywhere there is nothing to prove. Otherwise let Φ(z) = exp(−n^{−1}∫D₂(x)/(x−z)dx), Im z > 0, and G = 1−Φ. As 0 ≤ D₂ ≤ n, the imaginary part of the integral divided by n is in (0,π). So Im Φ < 0, and G maps the upper half plane into itself. For y → ∞, yG(𝗂y) → 𝗂κ with κ = n^{−1}∫D₂ ≤ 2u_\*. On the real axis |Φ(u+𝗂0)| = e^{H(u)/n}.

For Λ > 0 let h(w) = 1−π^{−1}(arg(w−Λ)−arg(w+Λ)), Im w > 0. This is harmonic, 0 ≤ h ≤ 1, h ≥ ½ for |w| ≥ Λ (Thales), h has the boundary value 1 at real w with |w| > Λ, and h(w) = 2Im w/(πΛ)+O(|w|²) for w → 0. h∘G is bounded and harmonic, hence the Poisson integral of its boundary values, and these are ≥ ½ on A = {u : |G(u+𝗂0)| > Λ}. So h(G(𝗂y)) ≥ (1/2π)∫\_Ay/(u²+y²)du. Multiply by y and let y → ∞: 2κ/(πΛ) ≥ |A|/(2π), that is |A| ≤ 4κ/Λ ≤ 8u_\*/Λ. Take Λ = e^K. Outside A we have e^{H/n} = |Φ| ≤ 1+e^K ≤ e^{2K}. This is the claim.

Together |F(u)| ≥ exp(−30K(Ξ+7n)−2Kn) ≥ exp(−250K(Ξ+n)) outside a set of measure ≤ ρe^{−K}+8u_\*e^{−K} ≤ 2ρe^{−K}. ∎

The number of zeros of g does not occur, and the measure does not even contain the factor 𝗇+2. With this lemma in place of Lemma 8.1, 9.7 gives Lemma 25.5 in the form (26.14) with the same result.

**The defect, counted again.** Let 0 < α′ < β′ be close to the end points of J ⊂ (0,u_\*], with f, g ≠ 0 there, and ξ = n_T−n_T̂ ∈ {0,…,𝗋}. All crossings of T̂ have one direction, so N_g(J) = |n_T̂(β′)−n_T̂(α′)|, and N_f(J) ≥ |n_T(β′)−n_T(α′)| ≥ N_g(J)−|ξ(β′)−ξ(α′)| ≥ N_g(J)−𝗋. The same holds on the left of 0, and g ≠ 0 near 0. So the total defect is ≤ 2𝗋.

## 11. Second derivation B: the reference point with less information

This is a variant of 26.6 (6). It uses no property of the core modes except their decay, and slopes only for k/4 < r_i ≤ k.

*Choice of s₁.* Choose s₁ ∈ [ρ/25,ρ/20] such that (i) all strip sites at scale M̃ with |ξ(n)| ≤ b₀+𝖫 are M̃-good for (H̃^{E,β}\_{t_\*+s₁/2},0), (ii) all free sites at scale M̃ with r(n₁), r(n₂) ≤ k/3 are M̃-good for (H¹,E). The exceptional measure is ≤ CNM̃e^{−M̃^σ}+Ck²exp(−M̃^{σ₀}) < ρ/500. Let ‖v‖ = 1 and ‖T_𝗂(s₁)v‖ < e^{−10M̃}.

*(6a)* is unchanged: ‖1_𝒢v‖ ≤ δ₂, ‖P(H¹−E)v‖ ≤ Cδ₂.

*(6b′)* As in the text: the generic part is ≤ C𝗀^{−1}ρ, the diagonal modes are ≤ 2δ₂ each, and the flat modes with k/4 < r_i ≤ k have together norm ≤ C𝗀^{−2}ρ.

*(6c′)* Let n be a free site with r(n₁), r(n₂) ≤ k/3. For y ∈ Q_{M̃}(n) we have |y₁−y₂| > M̃ and r(y_i) ≤ k/2. In the third sum in the proof of (26.20) |y₁−a_i|+|y₂−a_i| ≥ |y₁−y₂| > M̃. So |((1−P)(H¹−E)v)(y)| ≤ e^{5M_♯−M̃/4} for all these y, also where |ξ(y)| ≥ b₀. As n is good, |v(n)| ≤ 2e^{M̃^b}(Cδ₂+CM̃e^{5M_♯−M̃/4})+2e^{−M̃/40} ≤ e^{−M̃/60}. Let A be the union of 𝒢 and these free sites. Then ‖1_Av‖ ≤ e^{−M̃/70}.

*(6d′)* Let v^{near} be the part of v in the span of the core modes and of the Φ_i with K₀ < r_i ≤ k/4. Outside A its norm is ≤ e^{−K}:
- If |n₁−n₂| > 3M̃ and r(n₁) > k/3 or r(n₂) > k/3, use the first bound in (m1); the distance in r is ≥ k/12.
- If |n₁−n₂| ≤ 3M̃ and |ξ(n)| > b₀+𝖫, then r(n₁) ≥ b₀, which is sufficient for the core modes. For the flat modes |n₁−a_i|+|n₂−(p−a_i)| ≥ 2r_i−3M̃ ≥ K₀.

Hence 1 = ‖v‖ ≤ ‖1_Av‖+2‖v−v^{near}‖+e^{−K} ≤ e^{−M̃/70}+C𝗀^{−2}ρ+e^{−K} < 1, a contradiction. So ‖T_𝗂(s₁)^{−1}‖ ≤ e^{10M̃}. The passage to real ζ is the same as in the text. ∎

## 12. Attempts to break the crossing proposition (evidence, not proof)

Floating point computations with v(x) = (sin2πx−c₃sin6πx)/norm, c₃ = 0.3 and 0.6 (odd, v(x+½) = −v(x), not a cosine; for c₃ = 0.6 with additional critical points), ω = (√5−1)/2, φ = ½+η with η = 0 or small, λ = 20 (also 10, 40), strip interactions, weights as in the text. Scripts and outputs are in `checks/potentials-audit-b`.

*What is compared.* Put δ = exp(−C₉K²(𝗋+1)(Ξ₁+K)) in Lemma 25.5. Then the lemma says that {σ_min(T(s)) < δ} has measure ≤ e^{−K/6}; for Ξ₁ ≤ K this is about exp(−c(log(1/δ)/(𝗋+1))^{1/3}). So the claim is weaker than any bound δ^c. A counterexample would be a set whose measure decreases more slowly than this, or gets worse with the number of the flat modes at fixed 𝗋.

| Test | Result |
|---|---|
| E1, 288 runs, \|s\| ≤ 0.02, L = 8, 14, 20: relative measure of {σ_min(T(s)) < δ} | maximum 1, 1, 1, 0.34, 0.040, 0.0044 for δ = 10^{−3}, 10^{−4}, 10^{−5}, 10^{−6}, 10^{−8}, 10^{−10}; smallest local exponent 0.43 |
| E1b, 96 random parameter sets, all energies with \|E−f₀\| ≥ 3λ^{−2} | maximum 1, 0.994, 0.56, 0.216 for δ = 10^{−3}, …, 10^{−6} |
| E1c, 288 runs, one crossing, L = 6, 12, 24, 40 | the number of nearly flat modes grows from 6–11 to 74–79. The measure grows at most by a factor 31, and by at most 3.3 after division by the number of flat modes (smallest δ). For E = 0 the smallest local exponent, 0.44, occurs already at L = 6. For E = 10^{−9}, −10^{−8} it goes down to 0.37, but only in the decade in which δ passes \|E\| |
| E1d, 108 runs, E at or near f₀, \|η\| = 0.01, 0.03 | exponents ≥ 0.47 |
| Excluded window, η = 0 | a flat band: 7 (L = 6) and 13 (L = 10) eigenvalues near f₀ change by ≤ 2.1·10^{−15} for \|s\| ≤ 10^{−4}. So for φ = ½ the large deviation estimate is false at E = f₀ (this follows also from the bounded solution in Remark (1) of 23.9), and some window has to be excluded in this method |
| E2: (m3), (26.15), (26.19), (26.21) | errors ≤ 4.2·10^{−14} |
| E3: identities of Section 10 | errors ≤ 1.9·10^{−12} |
| E4: structure of Lemma 25.5, 204 runs with ρ_\* ≤ η_\*·min\|g_a\| (this is weaker than the hypothesis of the lemma, which has a small factor c₉) | 0 violations of 0 ≤ n_T−n_T̂ ≤ 𝗋, 0 violations of the one-directional crossings. In 96 of these runs 𝗋 = 4–7 for every L = 6, 9, 12, 15, while the number of crossings of T̂ grows from 5–6 to 19–24 |
| E4b: 96 runs with ρ_\*/(η_\*·min\|g_a\|) up to 15 | 0 violations of 0 ≤ n_T−n_T̂ ≤ 𝗋, but 9 violations of the one-directional crossings; the smallest quotient with a violation is 0.39. So a hypothesis ρ_\* ≤ c₉η_\*g_\* with a small c₉ is really needed |
| E5: (26.17), (26.18), k up to 3200 | the counts are proportional to k𝗁; the potential differences are only polynomially small in k |

I could not break the statement. In these tests the measure behaves at worst about like δ^{1/2} (R6), which is much better than the claim, and I saw no exponent that decreases with the size of the box.

## 13. What I did not check

- The proofs of 26.2–26.4 (taken as given; I checked only how they are used, and I derived (26.2) again).
- 26.9 with Proposition 11, and [P412].
- The one-particle Sections 14–17 and 23 of the main text, except the statements that are quoted in my part and the proofs of Lemma 14.1 and Corollary 14.2, which I read.
- Statements about the literature.
