*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `APPENDIX-UNIFORMITY.md`, together with the comparison of two versions of the main text. sha256 of the original report: 2810f1e097546785f17f0c8ca8271403ce4710a67b08dd38d91f463a3fbbb8f6.*

# Audit of Appendix A, "Uniformity in the energy"

30 December 2026. Written by an AI agent. No human has checked it.
Objects: the first version of `APPENDIX-UNIFORMITY.md` (called `SUPPLEMENT.md` below, sha256 c48cd02e...); the version of `RESULT-EVERY-DENSITY.md` before the last corrections (`FINAL.md`, 2d26ed11...); the audited first version of that text (`RESULT.md`, 9471571a...); the author's list of the changes between the two (`CORRECTIONS.md`). The checksums were compared.

## 1. Result

**I found no gap.** Theorem A.1 and Corollary A.2 follow from the main text and the quoted theorems. All findings are about wording; no formula, constant or argument has to be changed.

The verdicts are conditional on three things: the lemmas, propositions and theorems of `FINAL.md` (taken as proved); the theorem of Goldsheid and Margulis and the continuity of the exponents, as quoted from [MS]; Theorems 1 and 2 of [MS].

| Part | Verdict |
|---|---|
| A.1, reduction to finitely many intervals and to large `W` | VALID |
| A.2 Step 1, estimate (A.2) | VALID |
| A.2 Step 2, Claim (cell inequality for `F_δ`), list (i)-(vii) | VALID (finding 2 is wording) |
| A.2 Step 3, order of the choices | VALID |
| A.2 Step 4, `l` and `K_0` | VALID |
| A.2 Step 5, all other constants | VALID |
| A.3 Steps 1-4 | VALID |
| A.3, Remark (slabs) | VALID |
| A.4, large energies | VALID |
| Theorem A.1 (a), (b), (c) | VALID, each of them |
| Corollary A.2 | VALID |
| **Appendix as a whole** | **VALID WITH MINOR FIXES** (wording only) |

`FINAL.md` against the frozen text: nothing was changed outside the list in `CORRECTIONS.md`, and every change is correct (Section 6).

## 2. Findings

**Finding 1 (cosmetic). `SUPPLEMENT.md`, line 3.** "`p_0` is the weight in (6.4), which is called `p` there" is out of date. In `FINAL.md` the weight is already called `p_0` (E15-E22).
Corrected text: "`p_0` is the weight in (6.4)."

**Finding 2 (precision). `SUPPLEMENT.md`, line 49, item (ii).** The item names only 5.3 and Proposition 5.3. The inequality `|F∩I_x| >= w_x` is used once more, in 6.6(b): there the density of `v_x`, `x in Z`, is bounded by `1/w_x` twice (for `P_V(𝓑)` and for `E_V[|u_x|^2;𝓑_x]`). It is the same inequality, so the list is complete in content.
Corrected text: "(ii) 5.3, Proposition 5.3 and 6.6(b): ...".

**Finding 3 (precision of a reference). `SUPPLEMENT.md`, line 105.** The number 48 is right for Theorem 1.1 of [ASFH] with `Λ = {0}`: 12 bonds leave `Λ^+`, 4 bonds leave `Λ`. But the Corollary printed after that theorem (version v3) has the factor `2d(2d-1) = 12`. A reader who follows the reference will see 12. Nothing depends on this, because the appendix proves its criterion itself.
Corrected text, after "is the one which this theorem gives": "; the Corollary after it, as printed in v3, has the factor `2d(2d-1) = 12`, and we do not use it".

**Finding 4 (cosmetic, only if the appendix is attached). `FINAL.md`, line 624, Section 11, item 2.** It says "Local uniformity in `E` is not claimed". With the appendix this is misleading.
Corrected text: "The proof of Theorem 1 gives no uniformity in `E`: `F''`, `a`, `ν`, `L`, `K_0` depend on `E`. Appendix A shows that the constant can be chosen independent of `E`. (In Theorem 2 the bound `log(1/ζ)` is continuous in `E`.)" A pointer to the appendix after Theorem 2 in Section 0 would also help.

**Optional additions (not needed for the proof).**
(a) *Continuity of `γ_W`.* [MS] only mentions it and refers to Furstenberg-Kifer. It has a short proof from Proposition 1.2 of [MS] (large deviations with constants that are uniform for `E` in a compact interval `I`). Fix a Lagrangian subspace `U` of `R^{2W}`, let `π_U` be the orthogonal projection onto it, and put `f_N(E) := N^{-1}E log s_W(Φ_N(E)π_U*)`. We have `|log s_W(Φ_N(E)π_U*)| <= Σ_{x<N} sup_{E in I} log max(||T_x(E)||,||T_x(E)^{-1}||)`, which is integrable by (A). So `f_N` is continuous on `I` by dominated convergence, and the variables `N^{-1}log s_W(Φ_N(E)π_U*)` are uniformly integrable, also uniformly in `E in I` (they are dominated by averages of identically distributed integrable variables). By Proposition 1.2 they converge to `γ_W(E)` in probability, uniformly in `E in I`. So `f_N -> γ_W` uniformly on `I`, and `γ_W` is continuous.
(b) *One constant at distance `>= 4`.* The set `{E : dist(E,supp ρ) >= 4}` is closed. So (b), (c) and compactness give one `c > 0` with `γ_W(E) >= c` for all `W >= 3` and all `E` in a neighbourhood of this set.

## 3. Does the list (i)-(vii) contain every use of the density?

Yes. I read the main text completely and noted every place where `ρ`, `F`, `F''`, `h`, `Φ`, `ω`, `c_Φ` or the energy enters. Sections 1 and 2 and Lemmas 3.1-3.3, 4.1, 5.1, 5.2, 6.2 hold for arbitrary potentials that satisfy the stated bounds, and do not use the set `F`.

| Place in `FINAL.md` | What is used | Covered by |
|---|---|---|
| 3.5 | `v_x in [E-5,E+5]`, joint density of `v_{Q*}` | (i) |
| 4.2 | `\|v⁰_x-E\| < 4` | the design is unchanged (text before (i)) |
| 5.3; 5.4, Steps 1-3 | `\|F∩I_x\| >= w_x`; no property of `F` on smaller scales, because the bad subcells are removed by their probability | (ii) |
| 6.1 | any compact set of positive measure | Step 1 |
| 6.2 | theorems of Lebesgue and Egorov, only once, for `F` | not repeated; replaced by (A.3) |
| (6.3) | `h` is the Poisson integral of `h*`; `\|\|𝖿\|\|_∞ <= 2π` | (iii) |
| Lemma 6.1 | averages of `𝖿` at the radii `2a in [10s_0,2ε]` and `10s_0` | (iv) |
| 6.4, `𝒮(j)` and `N_s` | (F1) at the radius `Cs_0`; `Im h*(c°) >= πc_Φ`; Lemma 6.1 | (v) |
| 6.4, density of `𝒫`, (6.4) | `\|𝒮(j)\| >= s_0`, `\|F∩I_x\| >= w_x`, `ρ >= c_0` on `F` | Step 3 |
| (1.8), (6.5) | `\|h\| <= π`, `N_s >= c_N` | (v), (vi) |
| 6.6(b) | density of `v_x` at most `1/w_x`, `x in Z` | (ii), place not named (finding 2) |
| 6.6(c) | (6.3); Lemma 6.1 for `c°_s+iσ` and `ξ_s`; `N_s >= c_N`; `\|𝒮(j)\| >= s_0` | (iii)-(v) |
| 7 | `F''`, only to construct the design | the design is unchanged |
| 8 | (C1), (C2), `p_0`, `H_μ`, `σ`, `l`, `K_0`; joint densities (only for invertibility) | Steps 3-5; true for every `ρ_δ` |
| 9 | `D_0`, the moment, Proposition 8.4 | beginning of A.2 |

Why the same design works: (6.3) holds with any fixed number in place of `h*(c°)`. The appendix compares `h_δ` with the fixed number `h*(c°)`, not with a value of `h_δ*`. So `c°` need not be in `F_δ`.

## 4. The points of special care

**(a) A.1.** The logic is correct: (c) covers `|E| >= E_1`; `[-E_1,E_1]` is covered by finitely many of the intervals; for each of the finitely many widths `W < W_2`, positivity and continuity give a positive minimum. [MS] assumes (A)-(C) "throughout this paper", and (A) asks only for a moment of some order `η > 0`; take `η = min(β,1)`. So both quotations are used within their hypotheses. 9.6 does not use `dist(E,supp ρ) < 4`.

**(b) A.2.**
*Step 1.* `F_δ = F∩(F-δ)` is compact and `ρ_δ >= c_0` on it. `α(δ) -> 0`, since `α(δ) <= ||1_F-1_F(·+δ)||_1`. In the strip `0 <= Im g <= π/2` the derivative of `tanh(g/2)` is at most 1 in absolute value, and the strip is convex. The boundary value of `∫k(y)dy/(y-z)` has an `L^2`-norm of at most `2π||k||_2`. Together: `π·(1/2)·2π·α^{1/2} = π^2α^{1/2}`. So (A.2) is correct.
*Step 2.* The radii that occur are `w_x`, `Cs_0`, `10s_0` and `2a in [10s_0,2ε]`. All are in `[r_L,1]` for `L >= L_0`, since `r_L = L^{-D_1}e^{2ν}ε^2 <= 10s_0`. Smaller radii occur only in the maximal function `𝖬_0`; there only the `L^2`-norm of `𝖿_δ` on `[c°-10s_0,c°+10s_0]` is used, that is, the average at the radius `10s_0`. Measurability is clear: `F_δ` is compact and `N_s^δ` is continuous in `s`, so `𝒮_δ(j)` is a Borel set. `θ_L` is the expression of the main text with `2ω` in place of `ω`.
*Step 3.* I re-derived both lines of (A.3). The order is `θ_L` (for `2ω`), `L`, design, `r_L`, `δ_1`, `C(L)`, `p_0`, `l`, `K_0`, then `C_5` to `C_8`, `W_0`, `W_1`. No constant is used before it is chosen. The first line of (A.3) gives `|F_δ| >= r_L > 0` without `h_δ`, so `h_δ` is defined when the second line needs it. `ω(r_L) > 0` because of `ω(r) >= r`. One can take `p_0 = min(1/2, c_0^{|Q|}πc_Nσ/(2s_0C(L)))`.
*Step 4.* `l` depends only on `p_0`, `ℓ_T`, `η_1`. The bound for the density of `Ξ` is correct for used tiles, active unused tiles, inactive tiles and other sites, and the tails are uniform for `|δ| <= 1`. `kap(ξ)` does not contain `δ`. `{kap <= K}` is closed, as an intersection over `u` of closed sets. The exceptional set of Lemma 8.1 does not depend on the `s_o` and is a null set. A decreasing sequence of sets of finite measure with a null set as limit has measures tending to 0. The number of patterns is finite, also with the gap of length `< ℓ_T` on the circle.
*Step 5.* `C_5` to `C_8`, `W_0`, `W_1` depend only on `L, σ, p_0, H_μ, l, K_0, D_0`.

**(c) A.3.**
*Step 1.* At distance exactly 4 there is no problem: `B` is finite, and almost surely `max 4/|V_x-E_*| < 1`, so the series converges. A path with `k` steps contributes at most `4^{-k-1}ζ^R` in the mean, and `E#{k : R_k = m} = 2m`, also for `m = 1`. So the bound `κ_ℓ` is correct.
*Step 2.* Almost sure convergence and bounded moments of order 3/4 give convergence of the half moments. There are finitely many pairs `(B,u)`. First `ℓ`, then `δ_0`: correct.
*Step 3.* `u'` and `v` are in `B+\B`; the first factor contains only potentials in `B`, the third only potentials in `Λ'\B+`; so conditioning on all potentials except `V_{u'},V_v` is allowed (also if `u' = v`, by the first case of Lemma 9.2). The numbers of bonds are correct. On the circle `W >= 2ℓ+4` is already enough, so `2ℓ+5` is safe.
*Step 4.* Correct: `γ_W >= 2log 2/(ℓ+2)`. The Remark is correct for every `W >= 3`.

**(d) A.4.** The bound for `e(E)` holds for every bounded density, also with unbounded support. All neighbours of `x` in `Λ'` are in `B+`, so there are at most `4·12 = 48` terms, also for `W = 3` and `W = 4`. The result `γ_W(E) >= log(1/q(E))` is correct.

**(e) Corollary A.2.** Theorem 1 of [MS] says that almost surely the spectrum is pure point and that, with probability one, the decay bound holds *for all* eigenpairs `(E,ψ)`. So one event covers all eigenfunctions. (A)-(C) are checked in 9.6. The remark on the correlator is Theorem 2 of [MS] with `inf_I γ_W >= cW^{-150}`.

**General points.** No constant is used before it is chosen. No constant depends on `δ`, `W` or `N` where it must not. I found no sentence that claims more than is proved.

## 5. Is Theorem A.1(a) proved for all real `E`?

Yes.
- *Large `|E|`:* A.4 makes no assumption on the distance to the support, so unbounded support is covered.
- *`dist(E_*,supp ρ) < 4`:* the open interval `(E_*-4,E_*+4)` meets the support, so it has positive mass and `F` exists. Gaps in the support play no role.
- *`dist(E_*,supp ρ) >= 4`, with equality allowed:* A.3 uses only `ζ(E_*) < 1` and continuity at the single energy `E_*`. So it gives a full neighbourhood of `E_*`, also on the side where the distance is smaller than 4.

## 6. `FINAL.md` against the frozen text

- The two files differ in 25 places (line by line). Each of the ten old texts occurs exactly once in the frozen text and no longer in `FINAL.md`; each new text occurs exactly once in `FINAL.md`.
- After corrections 1-10 are applied to the frozen text, 18 differences remain. Each belongs to one of E1-E22. **Nothing else was changed.**
- Corrections 1-10 are correct. I re-derived the mathematical ones: 2 (the alternating vector does couple to the two side sites), 4 (invertibility of `D-iη1_R`), 7, 8, 9 (leading coefficients `det T·(c_0-E-iσ)` and `det T`), 10.
- The new self-contained remark in Section 12 (E8) is correct: the induction and `|F| >= 2/3`.
- No reference to a project file and no old weight `p` is left.
- The statements on earlier results (E14) and the data of [OAI] (E3: title, date, entry 261) agree with the sources.

## 7. Sources read, at the quoted places

- [MS] arXiv:2110.00097v2 (17 April 2022): assumptions (A)-(C), Section 1.1, Theorems 1 and 2, Proposition 1.2, the Corollary on simplicity. All quotations are exact.
- [ASFH] arXiv:math-ph/9910022v3 (6 April 2000): Theorem 1.1, the Corollary after it, the end of the proof of Theorem 4.1.
- J. Bourgain, arXiv:1305.0176v1 (1 May 2013), Corollary 6 and introduction. I. Binder, M. Goldstein, M. Voda, arXiv:1310.0514v2 (4 May 2014), Theorem 1.2 and the remark after it; arXiv:1408.0538v1 (3 August 2014), abstract.

## 8. Tests (evidence only, not proof)

| Test | Result |
|---|---|
| (A.2) for stages 0-7 of a fat Cantor set, shifts `10^{-4}` to 0.5 | left side at most 0.40 times the right side |
| the two estimates of Step 3, 20 cases | no violation |
| double resolvent identity of A.3, random subsets, `ℓ = 1,2,3`, `W = 2ℓ+5, 2ℓ+6, 2ℓ+9`; slabs, `W = 3,4,5`; one site, `W = 3,4,5,7` | relative error `< 10^{-11}`; the bounds for the numbers of bonds hold |
| `E#{k : R_k = m} = 2m`, `m = 1,...,8` | exact (rational arithmetic) |
| conditional half moments against `C_9`, random graphs | 2.56 against 5.66 |
| `ρ` uniform on `[4,5]`: Step 1 at `E_* = 0`; `γ_W` near `E_*` | bound holds; for `W = 18` `γ_W = 0.67` at `E = 0` and 0.47 at `E = 0.25`, and nearly the same for `W = 6` and 12 |
| bound of `e(E)` for the Cauchy density; `γ_W >= log(1/q)` for large `E` | hold |

The scripts and outputs are in `checks/every-density-appendix`.

## 9. Further checks, and what was not checked

- In passing I re-derived Sections 1-10 of `FINAL.md` and found no error. (G1)-(G5) were checked exactly by machine for all 16 shapes and `L = 100, 101, 103`. This does not replace the two other audits.
- Not checked: the proofs in [MS]; the papers of Furstenberg-Kifer and Duarte-Klein; the journal versions of the cited papers; the numerical values in Section 13 of `FINAL.md`; statements about the history of the project (E5-E7, E13).
- I did not read the reports of the other referees or the working files of the author.
