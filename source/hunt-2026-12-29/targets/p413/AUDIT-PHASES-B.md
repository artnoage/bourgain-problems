*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version (version 1) of `NOTE-EVERY-PHASE-DIFFERENCE.md`, 25.6 to 25.9. No correction was necessary. The four optional remarks of Section 3 are carried out in the published version. The programs are in `checks/phases-audit-b`. sha256 of the original report: e4aa7e1e74f165ba26de92b30ab1da51cbda39c37a72e0601d5a504045891701.*

# Audit B of "P413, extension: every phase difference for the cosine": 25.6 to 25.9

Written on 30 December 2026 by an AI agent with no share in the writing of the text. I did not look at reports on earlier drafts.

**Result.** I went through 25.6 to 25.9 line by line several times with the main text open. I found no gap, no error and no misprint. All statements of my part are VALID, given 25.2 to 25.5 (subject of `AUDIT-PHASES-A.md`) and the quoted sections of the main text. The most critical step is the reference point 25.6 (6). I give an independent second derivation of both halves of it (Section 7), and it confirms the text. The numerical attack on the crossing proposition did not break it.

## 1. Object and scope

- Object: the audited version of `NOTE-EVERY-PHASE-DIFFERENCE.md`, 61217 bytes, sha256 34b7dbd186aee497143d73f4f64e0e22271742df21d8bf6d6998179b89db8818. It is called the extension here.
- Main text: version 2 of `NOTE.md`, sha256 cad68ed314835acc1656ea5f0bc5cf19adef1188db5b3938bca9f2b8c66f63e9.
- P412: `papers/p412-two-interacting-quasiperiodic-particles.tex`, sha256 f096f3b3d04f669c9fdb5df59f5358e515be80912dc9be3953a57ad88f9bcb8e.
- Read completely: the extension, and Sections 1 to 3, 5 to 11 and 24 of the main text.
- 25.2 to 25.5 are taken as given. I still went through all their proofs, and I re-derived Lemma 25.5 in full, because everything in 25.6 (7), (8) rests on it. I have no objection to any of them, but I give no verdict on them.

## 2. Verdicts

| Statement | Verdict |
|---|---|
| Proposition 25.4 for N > (4log λ)^{2/ε} (25.6) | VALID |
| – (25.18) to (25.21), reduction (4), (25.22), (25.23) | VALID |
| – claim ‖T_i(s₁)v‖ ≥ e^{−10M̃}‖v‖, (6a) to (6c) | VALID |
| – reference point with a real ζ, (6) | VALID |
| – (T1) to (T5) and the claim 𝗋 ≤ m₀⁶+4K₀+2+#𝒞, (7) | VALID |
| – end of the proof, (8) | VALID |
| Proposition 25.6, all scales (25.7) | VALID |
| 25.8 (1), elimination of the energy: \|𝐁_N(θ)∩Ω′\| ≤ N^{−2} | VALID |
| 25.8 (2), decay for E ∈ 𝔄₁, E ≠ 0 | VALID |
| 25.8 (3), the energy 0 | VALID |
| Theorem 6 (a), (b), (c) | VALID |
| Theorem 6 (d), dynamical localization | VALID |
| 25.9, delicate steps and open points | VALID (agrees with the proofs, nothing is overstated) |
| Corollary 7, as a deduction from Theorem 6 | VALID |
| Proposition 8, last statement only, as a deduction from Theorem 6(a) | VALID |
| **The part 25.6 to 25.9 as a whole** | **VALID** |

The first statement of Proposition 8 (absolutely continuous spectrum) is not in my part and is not judged here.

## 3. Findings

There is no finding that requires a change, and no repair was necessary. Four optional remarks:

- **R1 (25.6 (6), real ζ).** The Cartan type estimate can be replaced by a short piece of linear algebra with a better bound (Section 7, B). The argument in the text is correct as it stands.
- **R2 (25.9 (5)).** The absence of a coupling between core modes and far flat modes, (25.23), is needed for the argument as it is arranged in (6b), so the sentence is correct. It is not an intrinsic obstruction: derivation A in Section 7 does not use (25.23).
- **R3 (25.7, Step 2, item 4).** One could name the sites: "There are at most Cm₀M₁ other sites, those with |n₁+n₂−p| ≤ m₀ and 3m₀ < |n₁−n₂| ≤ 3M₁."
- **R4 (25.6, end of (6)).** One could add: "From now on ζ is fixed; it depends on N, E, β, p, t_\*, but not on s." This is implicit in the text, and it is harmless, because (4) holds for every real ζ with |ζ| ≤ 2.

## 4. Check of 25.6

**Range.** N > (4log λ)^{2/ε} gives m₀^{1/2} > 4log λ, so λ⁴ ≤ exp(m₀^{1/2}). Since b > ½ and log N ≤ m₀^{1/2}, powers of k and λ² are negligible against e^{m₀^b}, ρ^{±1}, e^{±K}, e^{±M̃}. The thresholds "N ≥ C" contain neither λ nor α.

### 4.1 Steps (1) to (5)

- **(1).** Lemma 25.2 is used with r = e^{−300K}, J = [r/2,r]. (25.18) is (25.9) with ϱ^{−2} = c₅^{−2}e^{600K}.
  - (25.19) uses Lemma 25.3 with L₀ = K₀. Its hypotheses hold: C₁₇log k ≤ K₀ ≤ k/10, and c₅e^{−300K} ≥ e^{−K₀/1000}. The errors are Ce^{−K₀/300} ≤ Ce^{−3333K} and Ck³s₀; the second dominates.
  - (25.20): for |n−a| ≥ 150K we have 600K ≤ 4|n−a|, so (25.18) suffices. For |n−a| < 150K the function χ_a gives the bound, and the error e^{−3333K} is smaller than e^{−7.5K}.
- **(2).** The complement of 𝓘 is {|a−p/2| > k} ∪ {|c−p/2| > k} ∪ {a = c, b₀ < |a−p/2| ≤ k}.
  - The first two sums are ≤ e^{−k}, because |y₁−a| ≥ ½|a−p/2| and K ≤ k^{1/2}.
  - For the third, |y₁−a|+|y₂−a| ≥ 2(|a−p/2|−|ξ(y)|) ≥ 2(b₀−|ξ(y)|). This gives (25.21) with room in the power of k.
  - ‖(1−P)v‖ ≤ e^{−N/3}‖v‖ follows, because |ξ| ≤ 10N on the support of v and b₀ = 20N.
- **(3), (4).** Allowed are the w supported in the 10N-box. There |ξ| ≤ 10N < b₀−𝖫, so U_ζBw = UBw and the corners are never seen by v = Bw. The bound (2Λ)^{−1} needs e^{−N/3} ≪ Λ^{−1}, which holds for Λ ≤ e^{N/6}. The passage from H−E to H̃ is (25.7), in the right direction. ζ must be real here only because s ↦ T_ζ(s) is used later with real values; (4) itself does not restrict ζ further.
- **(5).** For a ≠ a′ both factors of Φ_a, Φ_{a′} are orthogonal, so there are no off-diagonal terms at all. The diagonal term is computed with (25.8) and (3.11). Replacing ψ_a^{[±s₀]} by χ_a(0) costs Ck³e^{−300K} ≤ q/10. (25.23) needs b ∉ {a,p−a}, which is true for |b−p/2| ≤ K₀ < |a−p/2|.

### 4.2 The reference point (6)

**Choice of s₁.** Two exceptional sets are avoided in J = [ρ/25,ρ/20]: measure ≤ CNM̃e^{−M̃^σ} (from (L̃)\_{M̃}) and ≤ |J|/10 (from Lemma 25.2). Both are small against |J| = ρ/100, because M̃^σ ≥ m₀².

**(6a).**
- T_i(s₁)−iP1_𝒞P is self-adjoint, so ‖1_𝒞v‖² = Im⟨v,T_i(s₁)v⟩ ≤ δ₁. The identity for (H¹+U−E)v is right for |ξ(y)| ≤ b₀+𝖫.
- The term with 1−P: if n is a strip site at scale M̃ with |ξ(n)| ≤ b₀−𝖫/2−M̃, then |ξ| ≤ b₀−10M̃ on Q_{M̃}(n), and (25.21) gives ≤ Ck^{18}e^{−M̃}. The window may meet 𝒞; there the term −i1_𝒞v is ≤ e^{−5M̃}.
- Sites near |ξ| = b₀: all remaining sites of 𝒢 satisfy |ξ| > b₀−11M̃ and |n₁−n₂| ≤ 3M̃. As 𝖫 = 20M̃, they lie in 𝒞, where v is already small.
- (25.6) holds for complex v, because g in the definition of good sites is real. So ‖1_𝒢v‖ ≤ δ₂ and (25.24) hold.

**(6b), why O(ρ²).** The far flat modes satisfy an equation with the divisor |u(s₁)g_a+r_a−E| ≥ k^{−21}ρ. An error O(ρ) on the right side would give only O(k^{21}), which is useless.
- By (25.22), (25.23) far flat modes couple, through H¹−H₀ (norm ≤ Cρ), only to modes with a+c ≠ p, a ≠ c, and to diagonal modes with K₀ < |a−p/2| ≤ b₀.
- The first are ≤ Ck^{2.6}ρ by the gap (25.11). The second are ≤ 2δ₂, because Ψ_{aa} is localized in 𝒢 up to k^{20}e^{−3M̃/20} ≤ δ₂.
- So the right side is ≤ Ck^{2.6}ρ², and the far flat part of v is ≤ k^{24}ρ.
- Sizes: δ₂ = e^{−M̃/50} with M̃ ≥ m₀^{2/σ}, so δ₂ is smaller than every fixed power of ρ = e^{−m₀}. Also k^jρ → 0, because m₀ ≥ (log N)², and e^{−300K} is negligible, because K ≥ m₀².

**(6c), completeness of the list.** Every pair (a,c) with |a−p/2|, |c−p/2| ≤ 3K₀ is in exactly one of these cases:

| Pair | Bullet | Bound for ⟨Ψ¹_{ac},v⟩ |
|---|---|---|
| a+c ≠ p, a ≠ c | first | Ck^{2.6}δ₂ |
| a+c = p, \|a−p/2\| ≥ M̃/2 | second | Ck^{21}ρ^{−1}δ₂ ≤ e^{−M̃/60} |
| a+c = p, \|a−p/2\| < M̃/2, or a = c | third | 2δ₂ |

- In the second bullet Lemma 25.3 is used with L₀ = M̃. This is allowed: M̃/2 ≤ |a−p/2| ≤ 3K₀ ≤ 2k, and c₅ρ/20 ≥ e^{−M̃/1000}.
- In the third bullet, off 𝒢 the distance |n₁−a|+|n₂−c| is ≥ 2M̃, which beats the constant ρ^{−4} = e^{4m₀} from (25.25).
- (25.26) is correct: ‖(1−P)Ψ¹_{ac}‖ ≤ e^{−N}, because one index would have to move by at least b₀−3K₀ ≥ 10N.
- ‖(1−P¹)v°‖ ≤ e^{−K}, because an index would have to move by 2K₀ = 2·10⁶K, against the constant e^{600K}ρ^{−2}.
- Hence 1 ≤ e^{−M̃/70}+e^{−K}+2k^{25}ρ, a contradiction.

**From ζ = i to a real ζ.**
- π has degree ≤ #𝒞 and π(i) = 1. For |ζ| ≤ 16, |π(ζ)| ≤ (1+17e^{10M̃})^{#𝒞} ≤ e^{Ξ′}.
- Lemma 6.1 is applied to z ↦ π(16z) with |z₁| = 1/16 ≤ 1/8. For real z in [−1/8,1/8] the exceptional measure is 2e^{−3} = 0.0996 < 1/4, so a real ζ ∈ [−2,2] with |π(ζ)| ≥ e^{−90Ξ′} exists.
- The bound for the inverse, ‖A^{−1}‖ ≤ ‖A‖^{n−1}/|det A|, and the resolvent formula for T_ζ(s₁)^{−1} are correct. This gives e^{CM̃·#𝒞} ≤ e^{CM̃³}.

### 4.3 Steps (7) and (8)

- **(T1), (T2).** On supp U_ζ, |n₁−n₂| ≤ 𝖫, so |n₁−a|+|n₂−(p−a)| ≥ 2|a−p/2|−𝖫 ≥ K₀, and ‖U_ζP_f‖ ≤ k^{20}e^{−K₀/20} ≤ q/10. H₀ is diagonal in the basis Ψ_{ac}; so P_fT(s)P_c contains only H⁰_{t_\*+s/2}−H₀ and U_ζ.
- **(T3), linear conditions.** At most m₀⁶ sites that are not fairly m₀-good (Lemma 25.1(c) with t = t_\*, j = p, and 2(b₀+𝖫) ≤ 100N ≤ exp(m₀^σ/4)), #𝒞 corner sites, and 2(2K₀+1) core modes.
  - As u = 0 on 𝒞, U_ζu = Uu on the windows; so (25.6), which is a statement about U and not about U_ζ, applies.
  - The strip sites at scale m₀ with |ξ| > b₀−𝖫/2−m₀ lie in 𝒞. So u is small on all of 𝒢₀.
- **(T3), (H₀−E)u small.** H₀u ∈ 𝖥_c, hence (H₀−E)u = P_cT(0)u−P_cU_ζu+O(q‖u‖), with norm ≤ Cδ₃‖u‖.
  - The modes with a+c ≠ p, a ≠ c are controlled by the gap k^{−2.6}.
  - The diagonal modes with K₀ < |a−p/2| ≤ b₀ have no gap. They are controlled by their localization in 𝒢₀, since k^{20}e^{−3m₀/20} ≤ δ₃. This is the right treatment, and there is no circularity.
- **(T4), (T5).** (T4) is (6). For (T5): ρ/η₀ = e^{−m₀+2m₀^b} ≪ k^{−20}, |E| ≤ ρ², and e^{−K/8} is small against η₀ρk^{−40}, because K ≥ m₀².
- **(8).** The exponent is ≤ CK²(m₀⁶+4K₀+3+CM̃²)(M̃³+K) ≤ CK³(m₀⁶+K). In powers of N: K³m₀⁶ ≤ CN^{0.0109} and K⁴ = N^{0.0012}. Both are far below N^{0.03}. The measure e^{−K/6} is ≤ e^{−N^{2σ}}, and ρ² ≤ ρ/20.

## 5. Check of 25.7

- **Scales needed.** (L̃)\_{m₀}: item 1 of (D1), and (T3). (L̃)\_{M₀}: (W1). (L̃)\_{M̃}: (W2), and the reference point. All these scales lie in [M₂,N) for N > M₂^{2/ε}. Lemma 25.1(b) starts the induction on M₂ ≤ M ≤ M₂^{2/ε}.
- **M₂ does not depend on α.** The bounds β²max(𝖺,|f₀−E|) ≤ C and β² ≤ 4λ² contain no α, so no condition "M ≥ C" or "N ≥ C" contains α. α enters only through λ₂ (25.5, small N) and through (8exp(2M₂^{1/ε}))^{2/α}; both are part of λ₀. The two ranges of N in 25.5 and 25.6 cover all N.
- **Step 1.** For free sites n₁−n₂+j ≠ 0, so (Φ′) suffices. Lemmas 6.2, 6.3 use of the hopping only that it is a symmetric nearest neighbour matrix with elements in [0,1], independent of s. The potential Ṽ is bounded by C for |Im t| ≤ 1, uniformly in λ and α.
- **Step 2, item 2.** y ≡ ½−x_{p−n₂}(−s′) follows from 2t_\*+φ+pω ≡ ½. The exponents fit together:
  - κ ≥ c₅r(1+13N)^{−τ} ≥ e^{−0.3m₀} = e^{−6γ₃m₀}, since r = e^{−0.275m₀};
  - |s−s′| ≤ 2r ≤ e^{−0.25m₀} = e^{−5γ₃m₀}, the distance of phases allowed in Lemma 5.1;
  - for |a|, |c| ≤ m₀/4, n₁+a+n₂+c ≠ p and n₁+a ≠ n₂+c, so (25.11) applies with k = 200N.
- **Sites that are not covered by items 1 to 3** have |n₁+n₂−p| ≤ m₀ and 3m₀ < |n₁−n₂| ≤ 3M₁. There are ≤ Cm₀M₁ ≤ N^{4/5} of them, as (D1) allows.
- **Diagonal sites far from the crossing** are strip sites at scale m₀, so item 1 covers them: for every t at most m₀⁶ of all strip sites in question are not fairly m₀-good. No separate argument is needed; this is the point where the weight B is used.
- **(D2).** For n ∈ Q_N(x₀), |n_i−p/2| ≤ 6N ≤ 10N. The condition N^{0.03} ≤ l₀^{0.9} holds, since 0.03 < 0.9c₃ = 0.0865.

## 6. Check of 25.8

- **Edge of the window.** An energy at distance ≤ ¾λ^{−2+α} from 𝔄₁ (and ≤ E_max in modulus) is in 𝔈 for α/2: either 𝖺 ≥ 4λ^{−2+α}, or |E−f₀| ≥ ¼λ^{−2+α} ≥ λ^{−2+α/2}, which needs λ^{α/2} ≥ 4. The loss from α to α/2 is used consistently, and λ₀ is taken for α/2.
- **(1) Weights that depend on the energy.** β(E) may jump along a branch, but constancy along a branch is not used.
  - (25.27) is proved for each fixed β admissible for E₀, on the whole s-interval. There are at most 5 such β.
  - For ω = ω₀+s/𝖶 the actual β(E) is one of them, because |E−E₀| ≤ CN/𝖶 ≤ ¼𝗐(E). This costs the factor 5.
  - In Case B, B_β = 1 and U = 0 on Q_{M+M̃+1}(x), because M−2M̃−2 ≥ R.
  - The bound C_V ≤ Cλ² makes "N large" depend on λ, not on ω. This is allowed, since λ is fixed here.
- **(2).** ψ = Bw with 1 ≤ β ≤ 2λ. The eigenvalue E′ of the box lies in 𝔄₁⁺ for N large, so the definition of 𝐁_N(θ) covers it. (5.1) is used with the factor 4λ², which is absorbed for N large.
- **(3).** The weight is β(0), fixed; it is defined because 0 ∈ 𝔄₁ ⊂ 𝔈. The argument of 11.3 then applies for every ω ∈ Ω′ and a.e. t.
- **(4).** For every θ₁ the null set in ω is a countable union over δ′ = 1/i. The energy 0 may or may not be an eigenvalue; the spectral measure restricted to 𝔄₁ is carried by a countable set in either case.
  - Measurability: Ω′ is closed; {β(E) = β} is the intersection of an open and a closed set, 𝔄₁⁺ is closed, and 𝒥 is continuous. So the sets are σ-compact before projection, and Fubini applies.
- **(5).**
  - If 0 ∉ 𝔄₁: 𝔄₁ is closed, so it contains no E with |E| ≤ δ′\_N for N large, and nothing has to be excluded.
  - If 0 ∈ 𝔄₁: T′\_N is defined with β(0), and 4λ²δ′\_N ≤ ¼exp(−γ_{M′}M′−M′^b) holds for N large, because 5/σ > 2/σ in (24.3).
  - Functions F with F = 0 outside 𝔄: F(H) = F(H)χ_𝔄(H), so only eigenfunctions with E in 𝔄 enter. In (24.5) Σ_j|ψ_j(x)|² ≤ 1 is sufficient. The rest of 24.5 is unchanged.
- **Corollary 7.** The translation n₂′ = n₂+k maps the operator to (1.1) with f_k, range ≤ R+|k|, and phases (θ₁,θ₁+½+η). The last statement of Proposition 8 is Theorem 6(a) in this form with η = 0, because W is the complement of 𝔄.

## 7. Second derivation of the most critical step, 25.6 (6)

### A. The claim for ζ = i without P¹, v° and (25.23)

Suppose v ∈ 𝖥, ‖v‖ = 1, ‖T_i(s₁)v‖ < e^{−10M̃}. (6a) gives ‖1_𝒢v‖ ≤ δ₂ and ‖y‖ ≤ Cδ₂ for y := P(H¹−E)v. As H₀𝖥 ⊂ 𝖥, z := (1−P)(H¹−E)v = (1−P)(H¹−H₀)v, so ‖z‖ ≤ Cρ. Expand v in the *complete* eigenbasis Ψ¹_{ac} = Ψ^{[s₁]}\_{ac}, (a,c) ∈ ℤ², of H¹. With v¹_{ac} = ⟨Ψ¹_{ac},v⟩, Σ|v¹_{ac}|² = 1 and

  (e_{ac}(s₁)−E)v¹_{ac} = ⟨Ψ¹_{ac},y⟩+⟨(1−P)Ψ¹_{ac},z⟩.  (∗)

- (o) |a−p/2| > 2k or |c−p/2| > 2k: by (25.18), (25.25) the ℓ²-norm of these v¹_{ac} is ≤ e^{−k/2}.
- (i) a ≠ c, a+c ≠ p, inside the 2k-box: the gap (25.11) and (∗) give ≤ Ck^{2.6}ρ.
- (ii) a = c, |a−p/2| ≤ b₀: Ψ¹_{aa} is localized in 𝒢, so |v¹_{aa}| ≤ 2δ₂.
- (iii) a = c, b₀ < |a−p/2| ≤ 2k: Ψ_{aa} ⊥ 𝖥, so |v¹_{aa}| ≤ ‖Ψ¹_{aa}∓Ψ_{aa}‖ ≤ Ck³ρ, by Lemma 25.3 (L₀ = K₀) at s₁ and (25.19). The energies of these modes play no role.
- (iv) a+c = p, |a−p/2| < M̃/2: localized in 𝒢, so ≤ 2δ₂.
- (v) a+c = p, M̃/2 ≤ |a−p/2| ≤ 2k: |e_{a,p−a}(s₁)−E| ≥ ½k^{−21}ρ by Lemma 25.3 (L₀ = M̃). Let Φ¹_a = Ψ¹_{a,p−a}.
  - K₀/2 ≤ |a−p/2| ≤ k: Φ_a ∈ 𝖥, so ‖(1−P)Φ¹_a‖ ≤ ‖Φ¹_a∓Φ_a‖ ≤ Ck³ρ. By (∗) |v¹| ≤ Ck^{21}ρ^{−1}(δ₂+k³ρ·ρ) ≤ Ck^{24}ρ.
  - M̃/2 ≤ |a−p/2| < K₀/2: ‖(1−P)Φ¹_a‖ ≤ e^{−N}, so |v¹| ≤ e^{−M̃/60}.
  - k < |a−p/2| ≤ 2k: Φ_a ⊥ 𝖥, so |v¹| ≤ Ck³ρ.

Together 1 = (Σ|v¹_{ac}|²)^{1/2} ≤ Ck^{24.5}ρ+Ckδ₂+e^{−M̃/70} < 1, a contradiction. This proves the claim. ∎

It also explains the order of the error in another way: the source z has size ρ, and the part of a far flat mode outside 𝖥 has again size k³ρ. Their product is O(k³ρ²), and the divisor is k^{−21}ρ.

### B. From ζ = i to a real ζ by linear algebra

Let J = 1_𝒞P: 𝖥 → ℓ²(𝒞). Then T_ζ = A+ζJ*J with A self-adjoint (s₁ real). Let Y = JT_i^{−1}J\*. From T_i−T_i\* = 2iJ\*J we get

  Y−Y\* = −2iYY\* = −2iY\*Y.

So Y is normal, and each eigenvalue y ≠ 0 satisfies Im(1/y) = 1, that is y_j = 1/(x_j+i) with x_j real, for at most #𝒞 indices j. Therefore

  1+(ζ−i)y_j = (x_j+ζ)/(x_j+i).

The set of ζ ∈ [−2,2] with |ζ+x_j| < 1/#𝒞 for some j has measure ≤ 2 < 4. For any other ζ, ‖(1+(ζ−i)Y)^{−1}‖ ≤ 1+√5·#𝒞, and the resolvent formula of the text gives

  ‖T_ζ(s₁)^{−1}‖ ≤ C#𝒞·‖T_i(s₁)^{−1}‖² ≤ e^{21M̃}.

This is better than e^{CM̃³}, and the rest of the proof is unchanged. ∎

## 8. Numerical attack

These are small models, in float64 except for C11 to C13. They are evidence, not proof. σ_min is the smallest singular value of H^U_{t_\*+s/2}−E on functions supported in |n_i−p/2| ≤ L (one antidiagonal, operator divided by λ). ω = (√5−1)/2.

| Test | Setting | Outcome |
|---|---|---|
| C1 `num_direct` | φ = ½, .501, .53; five interactions; E = 0, .007; λ = 10; \|s\| ≤ 1e-2; L = 6, 9, 12 | medians of σ_min between 4e-4 and 1e-2, no exponential decrease in L |
| C2 `num_attack` | 2400 random parameter sets, λ = 6, 10, 20, \|φ−½\| ≤ 5e-2 | mean fraction of s with σ_min < 1e-3, …, 1e-7: .20, .023, .0024, .0003, .0000 |
| C3 `num_worst` | the worst sets of C2 (small \|f(0)\|, small η, E ≈ 0), L = 4 to 12 | σ_min settles as L grows; worst case about 1e-5 at \|s\| ≤ 1e-2 |
| C4 `num_modes`, `num_modes3` | mode model of 25.6, k = 16, b₀ = 9 | symmetry (25.8) to 1e-14; error in (25.22) proportional to s₀ (φ = .501: from 1e-5 to 1e-9; φ = ½: until s₀ reaches the tunnelling size of the small model, about 1e-7); coupling (25.23) exactly 0; σ_min(T_ζ(1e-3)) the same for ζ = i, 0, ±1, .37, 2 |
| C5 `num_window` | contrast: φ = ½, E = 0, f = uδ₀, λ = 10, p = 0 | u = 0 (E inside the window): 1.6e-5, 8e-7, 5e-8, 8e-10, 6e-12 for L = 4, …, 12. uλ = 1: 3.4e-3 to 5.5e-3 |
| C6 `num_modes2` | far diagonal modes kept or dropped, φ = ½ | f = 3δ₀, s₁ = 1e-3. Kept: σ_min(T_ζ) ≈ 1e-15. Dropped: 1e-3 (p = 0), 2.5e-4 (p = 1) for ζ = i and 0. Their removal from 𝖥 is essential |
| C6, choice of ζ (`num_modes4`) | f = 3δ₀, p = 1, 161 real values ζ ∈ [−2,2] | at ζ = ±.9 a mode with weight .58 on 𝒞 lowers σ_min to 3e-5; this happens for 2 percent of the ζ. So ζ has to be chosen, and most real ζ are allowed |
| C6, continued | number of eigenvalues of P_cT(0)P_c of modulus ≤ 1e-3; derivation B | 6 to 8, the same for k = 16, 22, 28; Y normal to 3e-17, Im(1/y) = 1 to 2e-6 or better |
| C7 `num_diag` | E near f(0), λ = 20 | median decay rate along the diagonal ≥ 1.6 for \|E−f₀\|λ² ≥ 20. It drops to about 0 on one side of f₀ when \|E−f₀\|λ² is of order 1, as (25.1) suggests |
| C8 `num_order` | φ = ½, E = 0, s from 1e-2 to 1e-6 | local power of \|s\| between about .7 and 2 where the box resolves s; it does not grow with L |
| C9 `num_fraction` | 200 random s, L = 6 to 15 | fraction with σ_min < 1e-3, 1e-4, 1e-5 at most .34, .08, .01 |
| C10 `num_derivA` | inputs of derivation A | ‖Ψ¹−Ψ‖ = O(s₁) for regular s₀, s₁ that are large compared with the tunnelling λ^{−K₀} between a and p−a, but .77 if s₁ = η exactly: regularity of s₁ is really needed |
| C11 `num_highprec` | 220 bits, λ = 10, s = .7e-2 to .7e-10, L = 8, 12, 16 | σ_min ~ \|s\| or ~ Cs² as long as the box resolves s; log σ_min/log\|s\| ≤ 1.61 |
| C12 `num_hpfraction` | 220 bits, λ = 10, 96 random s with \|s\| log-uniform in [1e-10,1e-2], E = 0, 1e-6, −1e-9, four interactions, η = 0 or 3e-6, p = 0, 1, L = 8, 12, 16. Counted: \|s\| ≥ 10^{−0.6L} | κ := log σ_min/log max(\|s\|,\|E\|) has medians 0.94 to 1.46 in the 90 series; its maximum is 1.56, 1.64, 1.77 for L = 8, 12, 16 |
| C13 `num_hpfraction2` | the two worst cases of C12 (f = 3δ₀, η = 0 and 3e-6), 64 random s with \|s\| in [1e-14,1e-2], E = 0, 1e-11, p = 0, 1, L = 12, 16, 20, 24 | medians of κ .99 to 1.55; maximum 1.61, 1.67, 1.73, 1.76 for L = 12, 16, 20, 24. The increase is that of a quadratic law, see below |

- The tests do see a failure where the text excludes the energy (C5 with u = 0, C6 with the far diagonal modes kept, C7 inside the window), and none where the proposition claims a bound.
- In C9 with f = 14δ₀−2δ₁+5δ₋₁ and p = 1 the fraction with σ_min < 1e-3 grows with L (from about .1 at L = 9 to about .33 at L = 15), because further flat modes enter. This is a slow growth, which the proposition allows.
- For |s| below roughly λ^{−0.6L} the box is too small to resolve s, and σ_min stops decreasing with |s|. This is a finite-size effect.
- *Why κ approaches 2* (`num_zero`). Let η = 0, E = 0, f = uδ₀.
  - At s = 0 the operator h = h(t_\*) is symmetric about p/2. With ψ(n₁,n₂) = (−1)^{n₂}A(n₁,n₂), as in the proof of Proposition 8, H acts as A ↦ [h,A]+(u/λ)diag(A). The eigenvectors of h satisfy u_j(n)² = u_j(p−n)². So in a symmetric box with n₀ sites in each direction the matrices A = Σα_j|u_j⟩⟨u_j| with zero diagonal form a space of dimension ≥ ⌊n₀/2⌋. They are exact zero modes of the box operator, one for each pair {a,p−a}; for the pairs near p/2 the boundary terms in ℤ² are exponentially small in the size of the box. So an exceptional set of s is really needed in Proposition 25.4.
  - For small s second order perturbation theory gives such a mode the energy ≈ s²g_a²(u/λ)/δ_a², where δ_a is the splitting of the two levels of h at a and p−a. For λ = 10, u = 3 this predicts 260s² (p = 1) and 4.3·10⁴s² (p = 0); the computed values are 252s² and 3.8·10⁴s².
  - So κ = 2−2.4/log₁₀(1/|s|) for p = 1, which gives the maxima 1.73 and 1.76 of C13. A power loss of this kind is far inside what the proposition allows.

## 9. General points and quotations

- **Order of the constants.** R, m, c₀; then the one-particle constants; then the C's of 25.2 to 25.6; then M₂; then λ₀, which depends on α. For given N, E, β, p the order is s₀, 𝖥, s₁, ζ, and then the exceptional set of s. Nothing is used before it is chosen.
- **Forbidden dependences.** I looked for a dependence of M₂ or of a constant C on α, λ, φ, ω, f, E, and for a dependence of ζ on s. There is none.
- **Strength of the sentences.** No statement is stronger than its proof. Exponents, null sets ("every θ₁ and a.e. ω" in (a) and (24.2); "every ω and a.e. θ₁" in (b); "a.e. (ω,θ₁)" in (c) and (24.1)) and the exclusion of E = 0 in (a) agree with what is shown.
- **Unstated assumptions.** None found. The only arithmetic assumption is ω ∈ Ω′(φ,c₀), and it is used only for indices j ≠ 0.
- **Use of 25.2 to 25.5.** Lemmas 25.1, 25.2, 25.3, 25.5 and (25.5) to (25.11) are used with their hypotheses satisfied at every place.
- **Main text.** 5.1, Lemma 5.1, Proposition 5.2, Lemmas 6.1 to 6.3, 7.1, 7.3, 7.4, Sections 9 to 11 and 24 are quoted correctly, and their hypotheses hold where they are used.
- **P412.** It is not used in 25.6 to 25.9. The references in 25.1 (Theorems 1(a), 2(b), 5, 11, 15, Lemmas 12 to 14 and 16 to 18, Remark 7, (3.2)) agree with the paper in numbering and content.

## 10. Limits of this audit

- 25.2 to 25.5 are taken as given. I read their proofs and found nothing wrong, but they are the subject of `AUDIT-PHASES-A.md`.
- Sections 1 to 8 of the main text rest on the earlier audits. I read Sections 9 to 11 and 24 as far as they are used here and found nothing wrong there, but I do not give a verdict on them.
- I did not re-check the theorems quoted from the literature in Section 2 of the main text.
- The numerics cover boxes up to L = 24 (30 in C7) and λ ≤ 20. The proof concerns enormous scales and an enormous λ₀; the numerics cannot confirm it.

## 11. Programs

The scripts `num_*.py` and their outputs `out_*.txt` are in `checks/phases-audit-b`.
