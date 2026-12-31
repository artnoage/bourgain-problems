*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is version 1 of the text that is published here as `NOTE-WINDOW.md`; the findings are corrected in the published version. The letter for f/λ is written 𝔣 here, as in the published version. sha256 of the original report: a858418f965d351db5e0b98cb8ce09939b25416ceb06c5d8bbffa0f9cca62bec.*

# Audit of `NOTE-WINDOW.md` (Section 27): Theorem 12 and Subsections 27.2 to 27.8

**Object.** `NOTE-WINDOW.md`, version 1, 90932 bytes, sha256 `1ee32452dbd6d0b00930540d752e8f4e88d26247c8ae731cc8e8be45d8baafa4` (checked). Line numbers refer to this version.

**Method.** I read the part four times, line by line. In the second and third reading the background proofs that the text uses in a changed form were open next to it: 5.1, 6.1–6.3, Step 1 of 10.1, 11.1–11.4, 14.1, 18.2, 20.2–20.5, 22.1–22.3, 25.2, 25.8, 26.2, 26.8. I took the numbered statements of the background texts as given. I did not look for reports of other readers.

## 1. Result

**This part as a whole: VALID WITH MINOR FIXES.** I found no gap and no error in a mathematical step. The fixes are one wrong cross-reference in a remark (F1) and one informal sentence of the introduction (F2). They do not touch a statement or a proof, so each single statement has the verdict VALID.

| Part of the text | Verdict |
|---|---|
| Theorem 12, with the definitions before it in 27.1 | VALID |
| 27.2: reduction to k = 0, weights, (27.5)–(27.7) | VALID |
| Lemma 27.1, each of (i), (ii), (iii), (iv) | VALID |
| Proposition 27.2 | VALID |
| Lemma 27.3, choice of C₀, (27.8) | VALID |
| Limit operator, (27.9) | VALID |
| Lemma 27.4, choice of q₀, (27.10) | VALID |
| Lemma 27.5, (27.12) | VALID |
| Lemma 27.6, (27.13), (27.14) | VALID |
| Lemma 27.7, (27.16)–(27.19) | VALID |
| Lemma 27.8, choice of λ₀, (27.20) | VALID |
| 27.8 step (1), (27.21) | VALID |
| 27.8 steps (2) and (3) | VALID |

There are no corollaries in my part.

## 2. Findings

**F1. Wrong cross-reference (must be corrected; no mathematical effect).** Line 241, remark after Lemma 27.6: "are due to Bourgain and Goldstein, see 27.10". Subsection 27.10 does not mention them. The source is given in 27.11, item 7. *Corrected text:* "are due to Bourgain and Goldstein, see 27.11, item 7".

**F2. One informal sentence says more than is proved (small).** Line 13: "there is localization where the Lyapunov exponent of this cocycle is positive, if λ is large". Theorem 12 proves this where 𝖫_ω ≥ γ₀, for λ ≥ λ₀(γ₀). For a given λ nothing is proved where 0 < 𝖫_ω < γ₀; item 8(i) of 27.11 says so correctly. Numerical evidence indicates that this restriction is not only technical: in a finite strip (|n₁−n₂| ≤ 4, length 600, cosine, golden mean, f = 2.5λδ₀) there are spread eigenfunctions at energies where 𝖫_ω is clearly positive. The largest such value is 0.41 for λ = 10, 0.15 for λ = 40 and 0.04 for λ = 160. *Corrected text:* "there is localization where the Lyapunov exponent of this cocycle is at least γ₀ > 0, if λ ≥ λ₀(γ₀)".

**F3. Letters with two meanings (optional, readability only).** S is the parameter of the two kinds (27.2) and also the square Q_L(y) (lines 149 and 341). s is λ²(E−𝔣₀) in 27.5–27.7 and the frequency variable in 27.8(1). ε (absolute constant) and ϵ (parameter of Theorem 12) look almost alike. M₅ and M₆ also occur in Section 23. I found no place where this leads to a wrong statement. One more sentence in the header, where other letters are already listed, would be enough.

## 3. Order and dependence of the constants

The order is: v, R, m, c₀, δ₀; then C_V of kind (I); then M₄^I; then S_I and C₀; then, for given ϵ, M₆, M₄^III, q₀ and λ^III; then C₁, which depends on C₀ and q₀; then, for given γ₀, γ_\* and G₀ = C₁+1, M₅, M₄^II and λ₀. No constant is used before it is chosen, and none depends on λ, f, η, ω, k or E. Only in 27.8 some constants depend on λ (C_V, C₇, C(λ) and "N large"); this is allowed there, because λ is fixed and N → ∞. I found no unstated smallness or genericity assumption.

## 4. Record of the check, in ten groups of questions, (a) to (j)

**(a) 27.2.**
- *Reduction.* f(k) ≠ 0 gives |k| ≤ R. With n₂′ = n₂+k the phase difference becomes φ = ½+η, which does not depend on ω, and f(k+·) vanishes outside [−2R,2R]. The set Ω′(½+η,c₀) is the same before and after the reduction.
- *Only j ≠ 0 in (Φ′).* This is enough: (Φ′) is used only for sites with n₁ ≠ n₂ (Lemmas 27.3, 27.4, 27.8). On the line n₁ = n₂ the weight takes over, by (26.2) or by the chain operator. For the free sites Lemma 27.1(iii) needs no condition on φ.
- *(27.5)* follows from v(½+x) = −v(x) and holds for every η.
- *β ≤ λ in kind (I) is guaranteed.* β^{−2} ≥ ¼𝖰(E) ≥ ¼Sλ^{−2} gives β/λ ≤ 2S^{−1/2} ≤ 1, because S ≥ 4 is part of the definition. The other hopping terms satisfy 1/λ ≤ S^{−1/2}, because 𝖰(E) ≤ 1. This gives (27.6).
- *C_V in kind (I) is independent of S.* On the line |Ṽ_t| ≤ β²(|η| sup|v′|+|E−𝔣₀|) ≤ Cβ²𝖰(E) ≤ 4C. Only the upper bound β²𝖰(E) ≤ 4 enters.

**(b) Lemma 27.1.**
- *(i)* √2+√2/4 = 1.77 ≤ 2 and (5/16)²+1/16 = 41/256 ≤ 1.
- *(ii), Lemma 6.3.* Its proof uses only (5.2) for weakly good sites, never their bound for ‖g‖. The gain is γ\*\_M−β′ ≥ ¼γ\_\*M^{−ϖ}, and all rates stay ≥ γ_\*/4. The count of the non-regular points (exponents 4/5, 48ϖ, c₃) does not contain γ_\* or G₀. At the end γ′−γ\*\_N ≥ cγ\_\*N^{−0.03ϖ}, and the last term is 4e^{−2γ\*_N N−2G₀N+2N^{0.9}}, which is negligible.
- *(ii), Lemma 6.2.* With η = e^{−(G₀+1)M₀} the first term of (6.1) is 2e^{−M₀}. The two changed conditions are what is needed: |I| ≥ η² ≥ r and r/8 = η²/(32C_A) ≥ e^{−4(G₀+1)M₀}. From ‖A(s₁)^{−1}‖ ≤ e^{4G₀M̃} one gets |f(s₁)| ≥ e^{−4G₀M̃𝔪}. The measure is still ≤ 40e^{−K}.
- *(iii)* With 𝔬 = δ₀/8 the alternative |E| ≥ 𝔬 in (F)_M holds for all t, so no phases are excluded. The polynomial replacement changes 𝒥\* by ≤ e^{−M^{3/2}}. The degree stays ≤ CM⁴, since G₀ enters only through a real constant. So the exponents in (Q5) and ε_a are unchanged.
- *(iv)* There are ≤ CM⁴ arcs, and each is visited at most once, because |n₁−n₁′| ≤ exp(M^σ/4) and ω ∈ DC(c₀). So the count is ≤ (6M+1)CM⁴ ≤ M⁸. Replacing v by v_M on the line needs β²|η| ≤ C_V, and this is contained in (27.7).

**(c) Proposition 27.2.**
- *Why a finite range is enough.* The step to N uses (L\*) only at the scales M₀ and M̃. For N > M₄^{2/ε} we have M₀ ≥ N^{6ε} ≥ M₄^{12} and M̃ < N, so both lie in [M₄,N).
- *(W1), (W2).* M₀⁸ ≤ ½L^{4/5} because 48ε < 4c₃/5, and (2N+1)²e^{−M₀²} < e^{−4(G₀+1)M₀}. The exponents 0.04+0.8+0.04 < 0.9, the 9N³ squares and c₃/25 > σ are right.
- *No crossing, also for odd v.* In the main text phases are excluded only if |E| < 𝔬. Here |E| ≥ δ₀/4 > 𝔬 = δ₀/8 at every scale. The arithmetic condition (20.1) for odd v is not used anywhere in this part.

**(d) Lemma 27.3 and C₀.** (26.2) needs only β²𝖰(E) ≥ ¼ and |η| ≤ ½, no lower bound for 𝖰(E). S ≥ 64e^{4√M} gives ‖Δ_β‖ ≤ e^{−2√M}, and S_I covers all M ≤ (M₄^I)^{2/ε}. There is no circularity, because M₄^I is fixed by the S-independent C_V before S_I is chosen.

**(e) Limit operator and Lemma 27.4.**
- *(27.9).* At d_n the error is O(λ²η²) = O(η′²λ^{−2}). At p_n and q_n it is O(|η|+|E−𝔣₀|) = O(λ^{−2}). The omitted hopping terms are 1/λ, and they dominate.
- *Measure estimates.* Lemma 14.1(iii), after division by max(|s|,|η′|) ≥ ϵ, allows s = 0 or η′ = 0. For 𝖽_± Lemma 14.1(ii) applies, since ‖ω‖ is bounded below on DC(c₀).
- *Elimination.* The formulas are right (also checked by computer algebra). Only denominators with |j| ≤ 2 occur, ‖g‖ ≤ Cδ^{−3}, and the residual is ≤ C|𝗊|δ^{−4}.
- *q₀* is chosen after M₄^III, which does not depend on it.

**(f) Lemma 27.5 and (27.12)** are correct. I verified them by hand and by computer algebra, together with det 𝖠 = 1, (27.2) and (27.4).

**(g) Lemma 27.6.**
- *(27.13)* The blocks have length q with cP^{1/(2τ)} ≤ q ≤ P^{1/2}, so the exponent is 1−1/(2τ) = 0.505 < 0.6.
- *Convexity.* 𝖫_N(y) is subharmonic in x+iy and does not depend on x, so it is convex. Hence 𝖫_N(y) ≤ 𝖫_N+C₁|y|/ρ₀.
- *Steps (3), (4).* The errors are P/N ≈ N^{−1/2} and P^{−0.4}/r₁ ≈ N^{−0.1}.
- *Step (5).* The disc |z| < 1 corresponds to |x−x₀| < r₁, where step (3) holds, and |z₁| ≤ 1/8 as Lemma 6.1 requires. The total measure is ≤ (4/r₁+1)·2r₁e^{−K} ≤ 10e^{−K}.
- *Uniformity.* All constants depend only on C₁, c₀, ρ₀. So they are uniform in ω ∈ DC(c₀), s, η′ and f.

**(h) Lemmas 27.7 and 27.8.**
- 𝖫_N ≥ 𝖫_ω ≥ γ₀ by subadditivity. If (27.16) failed for all i, then Λ(2^{i₀}K₀) < (½+⅕)γ₀2^{i₀}K₀, a contradiction. Also cM ≤ K ≤ M/40.
- (27.17) is used at ≤ 4M+1 starting points. The upper bounds hold for all x; only the lower bound for 𝖠_{2K} excludes phases.
- (27.18) and (27.19) are right. The residual sits only at the indices n₀−K and n₀+K+1. The supports lie in Q_{K+1}(y) and Q_{K+2}(y) for y = d, p, q. |X_n| ≤ Ce^{3C₁K} gives the bound e^{4C₁K}.
- In Lemma 27.8 the number of steps is bounded by a constant, Ki ≥ 0.95M and 0.95/6 > 1/8. Further ‖g_i‖ ≤ Ce^{C₁M/10} ≤ ¼e^{G₀M}. The perturbation with λ(M^\*) is right.

**(i) 27.8.**
- *(27.21) is a statement on all of I_l.* Every ω ∈ I_l is ω₀+s/𝖶 with |s| ≤ 1. (L\*)\_{M₀} and (L\*)\_{M̃} are used only for the frequency ω₀ and the pair (E₀,β), as measure statements in t = θ₁+se₁. Nothing about 𝖫_ω or (Φ′) is used for ω ≠ ω₀. So the dependence of 𝔄_ω on ω is harmless.
- *Lemma 20.5 applies.* The potential of H̃(s) and the branch 𝖤_i are holomorphic for |s−s₀| < ρ₀/10. The potentials differ by ≤ Cλ²(M+N)/𝖶 ≤ 𝖶^{−1/2}, and this is small enough because M̃ ≤ C(log𝖶)^{1/2}. (W1) and (W2) hold as in 11.1. M^σ ≥ (log𝖶)³, because σC₄ ≥ 100/24 > 4.
- *Summation.* The outer measure is ≤ N^{−92}+C(λ)N³𝖶²e^{−(log𝖶)³} ≤ N^{−2}. Countable subadditivity is all that Borel–Cantelli needs.
- *Step (2).* w = B_β^{−1}ψ solves H̃w = 0 and |w| ≤ |ψ| ≤ λ|w|. Four uses of (5.2) give e^{−2γ_\*M_♯} up to polynomial factors, which is ≤ e^{−1.5γ_\*M_♯}. The eigenvalue E′ of the polynomial model is close enough, because M = ⌈(log𝖶)^{C₄}⌉ is much smaller than M_♯ = ⌈N^{6ε}⌉. The final rate γ_\*𝖶/8−o(𝖶) is ≥ γ_\*|x|/20, and the annuli cover all large |x|.
- *Step (3).* 𝖫_ω is an infimum of continuous functions, so it is upper semicontinuous and 𝔄^II_ω is closed. By 11.4, ν-almost every E has a polynomially bounded solution. In the three sets these E are eigenvalues, so ν is carried there by a countable set.

**(j) Theorem 12 does not prove too much.** I found no contradiction for any choice of the parameters.
- For η = 0 the function ψ(n,n) = (−1)^n, ψ = 0 elsewhere, is a bounded solution with E = f(k) that does not decay. This energy is excluded from 𝔚_ω: (I) and (III) need |E−f(k)| ≥ const/λ, and 𝖫_ω(0,0) = 0 because 𝖠 = [[1,𝗉],[0,1]].
- [P412], Theorem 1, for f = uδ₀ with u > 4+2λ: there is absolutely continuous spectrum in (u,u+ζ), if ‖θ₂−θ₁−½‖ ≤ c·min(1,ζ), c = c(λ,ω,u). Theorem 12 allows this at the energies u+s/λ with small s > 0. (I) needs |s| ≥ C₀. (III) needs |𝗊| ≤ q₀ ≤ 1, but |𝗊| = 2u/λ > 4. For (II): (27.4) is an almost Mathieu equation with small coupling and an energy slightly below 2, and where this energy is in the spectrum, 𝖫_ω(s,0) = 0. The number c is not explicit and depends on λ, so there is no conflict with |η| ≥ C₀λ^{−2} in (I).
- Theorem 16 gives absolutely continuous spectrum only near values s where the effective equation has 0 < |μ| < 1 and an energy in its spectrum, so 𝖫_ω(s,0) = 0. By upper semicontinuity 𝖫_ω < γ₀ for nearby s. This is consistent because λ₀ depends on γ₀ (see F2).
- In (III) (cosine) the coupling is large for |s| ≥ ϵ: λ𝗋_ω = |𝗊|/sin²(πω) ≤ q₀/(4c₀²), and the q₀ of Lemma 27.4 is exponentially small in M₄^III, which itself is large in terms of ϵ and c₀. So |s| ≥ ϵ is far above the threshold λ𝗋_ω.

## 5. Second derivation of Lemma 27.7

I regard Lemma 27.7 as the most critical step, because it turns 𝖫_ω ≥ γ₀ into approximate inverses on the chain. The following proof uses (27.16) and (27.17), but no angle and no singular vectors.

Let y have the index n₀ and let Z = Z_{n₀}, |Z| ≤ C, be as in the text. Let 𝖯 = 𝖠_K(x_{n₀+1}) and 𝖱 = 𝖠_K(x_{n₀−K+1}), so 𝖯𝖱 = 𝖠_{2K}(x_{n₀−K+1}).

1. Choose the entry of 𝖯𝖱 with the largest modulus; it is ≥ ½‖𝖯𝖱‖. So there are vectors e, f of the standard basis with |det(f,𝖯𝖱e)| ≥ ½‖𝖯𝖱‖.
2. Put ϱ = 𝖯^{−1}f and ℓ = 𝖱e. Then |ϱ| ≤ ‖𝖯‖ and |ℓ| ≤ ‖𝖱‖. Since det 𝖯 = 1, det(ϱ,ℓ) = det(f,𝖯𝖱e).
3. Solve Z = c_Rϱ−c_Lℓ by Cramer's rule: c_R = det(Z,ℓ)/det(ϱ,ℓ) and c_L = −det(ϱ,Z)/det(ϱ,ℓ). Hence |c_R| ≤ 2|Z|‖𝖱‖/‖𝖯𝖱‖ and |c_L| ≤ 2|Z|‖𝖯‖/‖𝖯𝖱‖. By (27.16) and (27.17) both are ≤ Ce^{−γ₀K/6}.
4. Let X_{n₀−K+1} = c_Le and X_{n+1} = 𝖠(x_n)X_n for n₀−K+1 ≤ n < n₀. Let X_{n₀+1} = c_Rϱ and X_{n+1} = 𝖠(x_n)X_n for n₀+1 ≤ n ≤ n₀+K. Then 𝖠(x_{n₀})X_{n₀}+Z = c_Lℓ+Z = X_{n₀+1}, so (27.12) holds at n₀. At the right end X_{n₀+K+1} = c_Rf.
5. So |X_{n₀−K+1}| = |c_L| and |X_{n₀+K+1}| = |c_R|, which is (27.19). Going inwards from the two ends gives |X_n| ≤ e^{C₁K}max(|c_L|,|c_R|) ≤ Ce^{C₁K} for all n, which is better than the bound in the text.
6. Cut off as in the text and use Lemma 27.5. This gives u_y with all properties claimed in Lemma 27.7. ∎

The background is an exact identity. Cut the chain at each end by one of the two conditions "a = 0" or "J = 0"; this gives four finite pieces. The determinant of each piece is, up to sign, a power of 𝗊 (one factor for each pair p_n, q_n) times one entry of 𝖠_N. Step 1 chooses the cut with the largest determinant. I checked this identity in exact arithmetic; it also confirms Lemma 27.5 independently.

## 6. Numerical checks (evidence, not proof)

The scripts and their output are in `checks/window-audit-a/` and `checks/window-audit-a/logs/`. Unless something else is said, v is the cosine and ω the golden mean.

| Check | Result |
|---|---|
| Lemma 27.5, (27.2), (27.4), (27.12), formulas in Lemma 27.4 (computer algebra) | all identities true |
| Lyapunov exponent of (27.1), f = uλδ₀ | u = 0.5: 0.693 at s = −2λ𝗋_ω (log 2 = 0.693), 1.386 at −4λ𝗋_ω (log 4 = 1.386). u = 2.5: below 2·10^{−4} at s = 0.2λ𝗋_ω and 0.5λ𝗋_ω |
| λ‖H̃_t−H̃^∞_t‖ in (27.9) | 3.93 for λ = 100, 500, 2500 |
| Lemma 27.6, N = 50, 200, 800, 2·10⁵ phases | the deviations of log‖𝖠_N‖ from N𝖫_N are at most 20, also for N = 800, where N^{0.9} = 410; 𝖫_N(y) is convex |
| Lemma 27.7 with 500 digits, K ≤ 80 | residual only at the two claimed indices; end values ≤ 0.50 times the bound (27.19), ≤ 0.70 times it for the version in Section 5; residual ≈ e^{−𝖫K} |
| (L\*)_M on full squares, M = 8 and 14, λ = 30, 60, 200 | kind (II): median rate per step 0.45 to 1.11, close to 𝖫 (0.43 to 1.03); kind (I): median 2.5 to 3.4. All rates seen are ≥ 0.19, γ_\* ≤ 0.05 |
| Strip \|n₁−n₂\| ≤ 5, length 1200, 𝔣 = (1.2,2.5,1.2), λ = 200 | decay per index 0.697 (𝖫 = 0.694) at 2λ𝗋_ω and 1.095 (1.094) at 3λ𝗋_ω; spread at 0.2λ𝗋_ω |
| Condition (III): 𝗊 = 0, λ = 60 | all eigenfunctions found with 0.028 ≤ s ≤ 1.08 are localized (participation number ≤ 3) |

*Finite box 70 × 70, λ = 10, f = uλδ₀, η = 0, θ₁ = 0.1234, eigenfunctions with at least half of their mass on |n₁−n₂| ≤ 1.* The table gives the median standard deviation of the position along the diagonal. A uniform distribution would give 20.2.

| u | s/(λ𝗋_ω) | median | maximum | 𝖫 (median) |
|---|---|---|---|---|
| 0.5 | −6 to −2 | 0.86 | 0.95 | 1.04 |
| 0.5 | −2 to −1.1 | 1.73 | 2.96 | 0.47 |
| 0.5 | −0.9 to −0.5 | 10.98 | 17.73 | 0.001 |
| 1.0 | −6 to −2 | 0.66 | 1.42 | 1.16 |
| 1.0 | −2 to −1.1 | 1.77 | 7.04 | 0.29 |
| 1.0 | −0.5 to −0.1 | 13.28 | 18.90 | 0.001 |
| 1.0 | 0.9 to 1.1 | 6.36 | 10.79 | 0.18 |
| 1.0 | 1.1 to 2 | 1.84 | 3.42 | 0.24 |
| 1.0 | 2 to 6 | 0.53 | 0.74 | 1.51 |
| 2.5 | 0.1 to 0.5 | 20.04 | 20.63 | 0.000 |
| 2.5 | 0.5 to 0.9 | 19.16 | 21.23 | 0.22 |

So the eigenfunctions with |s| above λ𝗋_ω are localized, and those below λ𝗋_ω with 𝖫 ≈ 0 are spread, as the theory says. The last row is the effect described in F2: at λ = 10 the true bands are shifted by O(λ^{−2}) against those of the effective equation.

**Attempts to break the statements.** I tried 𝗊 = 0; s = 0 or η′ = 0; |s| just above and below λ𝗋_ω; both signs of s; a potential v with a third harmonic; and f(k) inside the range of the other lines (u = 0.5 and 1). No statement failed. The only surprise was the one described in F2.

## 7. What I did not check

- 27.9 to 27.11 and the other statements of 27.1 (Theorems 13, 16, 17, Corollaries 14, 15). I read them only for comparison in (j) and for cross-references.
- The numbered statements of `NOTE.md` and of Sections 25 and 26. My verdicts depend on them.
- The quoted literature against the original papers.
- Explicit values of the constants.
