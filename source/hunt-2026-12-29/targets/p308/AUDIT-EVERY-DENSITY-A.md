*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-EVERY-DENSITY.md`; its corrections F1 and F2 are made in the published version. The programs are in `checks/every-density-audit-a`. sha256 of the original report: 2e16be7f1c3923d64aa0528b7bd500b53b399a96e7cbad25240d612a11c6abc9.*

# Audit A of `RESULT-EVERY-DENSITY.md` (P308): Sections 0-5, Section 7, and the interface

Auditor: an AI agent, 30 December 2026. No human has checked this audit.
Object: `RESULT.md`, 90794 bytes, sha256 `9471571a3903dbf95d2185b8fdc64d729eceb03641e1a17510d15b46f7c2f804` (checked at the start and before the last pass). The notation is that of the object.

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.**

I found no mathematical error and no gap in Sections 0-5 and 7, and the interface to Sections 6, 8, 9, 10 is correct. One sentence in the proof of Lemma 7.1 needs a more precise wording (F1), and one definition in 2.2 needs half a sentence more (F2). This changes no statement, no constant and no exponent. The other remarks are cosmetic.

What this verdict does not cover: Theorem 1 also needs Sections 6, 8, 9 (audit B) and, for small `W`, the quoted theorem of Goldsheid and Margulis; Theorem 2 is Section 10. I re-derived those sections for the interface only, and found no error there.

How I worked: four complete passes by hand, with every formula derived again; my own code for all identities (I did not use the authors' scripts); systematic searches for counterexamples; second proofs of three steps. I read the audits of the earlier note, a plan of the authors and their scripts and outputs only after my opinion on every section was fixed.

| Item | Verdict | Constants depend on |
|---|---|---|
| Theorem 1 (as a deduction from Theorems 9.1 and 10.1, which are in part B) | VALID | `c(ρ,E)` |
| Theorem 2 (as a deduction: it is Theorem 10.1, part B) | VALID | no constant |
| Section 0, order of the constants | VALID | not circular, see 3.0 |
| 1.1, (1.1)-(1.5) | VALID | no constant |
| 1.2, unitarity, (1.6) | VALID | no constant |
| Lemma 1.1 | VALID | no constant |
| 1.4, (1.7), (1.8) | VALID | `H_0/N` only |
| 2.1, (G1)-(G5) | VALID | absolute (`K = 20`) |
| 2.2, (2.1)-(2.4) | VALID WITH MINOR FIXES (F2) | no constant; no bound for `Θ` |
| Lemma 2.1 | VALID | `C = 5+C_1` |
| Lemma 2.2 | VALID | absolute |
| Lemma 2.3 | VALID | no constant |
| Lemma 3.1 | VALID | `C_1` |
| Lemma 3.2 | VALID | `C_1` |
| Lemma 3.3 | VALID | `C`, `L_0`: only `C_1` |
| 3.5 (final shape), Lemma 3.4 | VALID | `L_0(C_1)` |
| 4.2, (4.1) | VALID | no constant |
| Lemma 4.1 | VALID | `ν, C_2, C_3` |
| 4.4, (4.4)-(4.8) | VALID | `ν, C_2, C_3, C_1` |
| Lemma 5.1 | VALID | absolute |
| Lemma 5.2 | VALID | absolute |
| 5.3, (5.1) | VALID | no constant |
| Proposition 5.3 | VALID | `A_0, C_p`: `ν, C_2, C_3` (and the absolute `C_1, K`); `L_0` also on `ω` |
| Lemma 7.1 | VALID WITH MINOR FIXES (F1) | `c_4`: only `(C_j)`, so `q` too |
| Lemma 7.2 and (7.4) | VALID | `q, a` depend on `F'', E` |
| Lemma 7.3 | VALID | no constant |
| Proposition 7.4 | VALID | `ν, C_3, c_E`: only `F'', E` (not `L`); `C_2 = 6`; `L_0`: also `\|𝖴\|, c_4` |
| 7.5, (C1), (C2) | VALID | `L, p, H_μ` depend on `ρ, E` only |
| Interface | VALID | - |

## 2. Findings

**F1 (7.1, proof of (P3), the sentence before (7.2)). Minor; needed for literal correctness.**
Text: "Fix `u_0 in [-1,1]`, let `h` be a normalized eigenvector for `λ(u_0)`".
Problem: (7.2) uses `λ'(u_0) = <h, ∂_uA⁰ h>`. If `λ(u_0)` is a multiple eigenvalue and the branches through it have different slopes, this holds only for the vector of the analytic basis that belongs to the branch `λ`, not for every normalized eigenvector.
Example (`a13_inertia_P3.py`, a small cell as an illustration): `L = 5`, `K = 2`, `C = (1, 1.3, -1)`, `ν = 0` has a double eigenvalue `1.5567` at `u = -0.5417`; the two slopes are `-7.86` and `+3.11`, and `<h,∂_uA⁰h> = -2.37` for the normalized sum of the two branch vectors.
Corrected text: "Fix `u_0 in [-1,1]`, let `h = h(u_0)` be the vector of this analytic orthonormal basis that belongs to the branch `λ`".
Nothing else changes, because the lower bound `𝔈 >= c_5L^{-3}` is proved for every normalized real `h`. Section 6.3 below gives a second proof of (P3) in which the problem does not occur.

**F2 (2.2, formula (2.1)). Minor, almost cosmetic.** `g = -1/(X+i)` defines `X` only if `G(0,0) ≠ 0`, that is, if `𝒟` without the row and column of the root is invertible. This is true for almost all potentials on `V*` (leading coefficient `det T`), and it is satisfied where it is used (4.4, 8.6). Add to 2.2: "For almost all potentials on `V*`, `𝒟` without the row and the column `0` is invertible too, so `G(0,0) ≠ 0`."

**F3 (5.4, Step 3, case (ii)). Cosmetic.** `v_x` does not enter `𝒩_v` and `z_v`. So for `y = x` the subdivision and condition (α) are superfluous. They do no harm.

**F4 (dependence of constants). Remark.** `A_0, C_p` in Proposition 5.3 depend also on the absolute numbers `C_1 = 5` and `K = 20`. `L_0` depends also on `ω`, through `|F∩I_x| >= w_x`; Section 4.1 says this.

**F5 (short places that deserve one more line). Cosmetic.**
- (G4): for a corner with `c_j = -sign(x_j)` the move increases `c·x` by 1. This is allowed, because then `c·x <= L-2` and `k_c <= L`.
- 3.5: a corner with `k_c = K+1` has already been cut, so by Lemma 3.3 it is not closed. Hence all `V_i` are among the 16 shapes.
- 3.4: `f_{c_i}(V_i) = f_{c_i}(V_j)` for `i >= j`, because `k_{c_i} = K` until `c_i` is cut. So `R` is a union of fronts of `V_j`.
- 5.4, Step 3: a point `v in 𝓖\𝓑_1` with coordinates in `F` is itself the witness `v*` for (β).

**F6 (notation). Cosmetic.** `Y`, `S`, `V`, `K`, `G_1`, `T`, `h`, `Φ` have two or more meanings each. The context always decides.

## 3. Line-by-line record

### 3.0 Section 0
- Theorem 1: for `dist(E,supp ρ) < 4` it is Theorem 9.1. Otherwise take `c = log(1/ζ)`, as `W^{-150} <= 1`; `ζ < 1` because `|v-E| > 4` for almost all `v in supp ρ`.
- Order of the constants: `ρ,E` → `c_0,F` → `h,Φ,F'',ω,c_Φ` → `q,a,C_j` → `ν` (Proposition 7.4 fixes `ν` without `L`) → `C_1=5, C_2=6, C_3=κ_2/κ_1, c_E=|a-E|/2` → `K=20, D_1=2C_2+30, κ=1/40, A_0,C_p,A_1,L_0` → `L` → design, `𝒫`, `p`, `H_μ` → `η_1,l,K_0,W_0` → `N`. Each item uses earlier items only.

### 3.1 Section 1
- (1.1): with `x = D^{-1}h`, `Im<h,x> = -Im<x,Dx> = <x,(-Im D)x> >= <x,Γx>`. (1.3): direct. (1.4): block inversion, `det D = det D_(s)·(v-ζ)`, `v-ζ = <w,Dw>`. (1.5): `1/|v-ζ| >= Im(D^{-1})_ss >= Y`.
- 1.2: `G-G* = 2iG*YY^TG` gives `S*S = 1`. (1.6): a kernel vector vanishes at all ports, and the remaining determinant has the leading monomial `Πv_x`.
- Lemma 1.1: `b = (X-i)/(X+i)`; `1+σ(t+i)G(e,e) = -(t-i)(1-zb)/(2i)`; `w = z/(1-zb) = (X+i)(t+i)/(2i(t-X))`; `S(t)_jk = S_jk+wS_jaS_ak`. Expansion of `|S_jk+wS_jaS_ak|^2` with `Σ_{k≠a}conj(S_jk)S_ak = -b conj(S_ja)`, `Σp_jh_j = 0`, `m|w|^2 = 1+2Re(bw)` gives exactly `Q_{S(t)}-Q_S = -(M_a-V_a)-2Re(wR)`, `|R| <= V_a <= M_a`. The integral of `w` against `κ` exists since `w` is bounded for `Im X > 0`.
- Role of the two invertibility assumptions: `𝒟` invertible gives `S`; `𝒟` without `x(a)` invertible gives `G(e,e) ≠ 0`, so `X` is finite. `Im X > 0` gives `|b| < 1`, so `S(t)` exists for all real `t`. `Im X = 0` gives `|b| = 1`, `S_ja = 0` for `j ≠ a`, and only `t = X` is excluded. All cases are covered.
- (1.8): the two cases give `10H_0/(2πN)` and `5H_0/(2πN)`; both are `<= 2H_0/N`. At `X = i` the formula holds in the limit.

### 3.2 Section 2
- (G1)-(G5): by coordinates; and by brute force for all 16 shapes with `L = 100, 101`, including `dep <= 12` and the three counting bounds.
- 2.2: `T_1` is invertible; `||𝒦_1|| <= 1` and `||(1-iΘ)^{-1}|| <= 1` use only `Im Θ >= 0`; (2.3) from `T_1^{-1}-T^{-1} = iT^{-1}M^TMT_1^{-1}`; (2.4) by elimination of `Λ\V`.
- Lemma 2.1: (a) `t = h_j^Tu = -r^Tu_Z+ir^TΘu_Z`, and `Θu_Z = ((A+v-E)u)_Z` because the root is not in `Z`. (b) `r = 𝒦_1z_Z-(1-iΘ)^{-1}((A+v-E)z)_Z`. The norm of `Θ` does not enter.
- Lemma 2.2: `(D^{-1})_RR = 𝒦(1+iη𝒦)^{-1}`; so `||𝒦|| > 1/(2η)`, `Im<x,𝒦x> >= η|𝒦x|^2 > 1/(4η)`, and the trace of `Im 𝒦 >= 0` gives one diagonal entry `>= S/(4n)`. By (1.5) `v_y` is in an interval of length `8n/S`.
- Lemma 2.3: (1.4) for `D_V-Θ`; the leading coefficient of the determinant without `x` is `c_0-E-iσ ≠ 0`.

### 3.3 Section 3
- Lemma 3.1: all rows that are used (`a_i`, `n(z)`, `a'_i`) belong to points of `V°*`, so they contain no entry of `Θ`; apart from the sites of `Z` that are to be estimated, they contain only points of `Y`. Lost dimensions: 2 (`𝖷` on the front), 3 (first sites of the other fronts), 1 (row of `𝖷`). So `dim 𝒲 >= k-6`. The factor `√L` comes from `|Z| <= 8L`.
- Lemma 3.2: uses only the symmetry of `Θ`.
- Lemma 3.3: `V'` has `k_c = K+1`, so `dim 𝒲' >= K-5`. Conditions `w_0 = w_K = 0` (2) and `ψ = 0` at the first site of each front in `R` (at most 4) give `K-11`; `w -> p(w)` is injective. `Z ⊂ R∪Z'`. For `z in R` the equation at `z` gives `(Θŷ)_z = (v_z-E)ψ_z+Σ_{b in V, b~z}ψ_b` with `b in Z'`; for `z in Z\R` one gets `(Θ'y')_z+Σ_{b in R, b~z}ψ_b`. So `|ŷ|+|Θŷ| <= C|w|` without any bound for `Θ, Θ'`. Dimensions: `(K-6)+(K-11) = 23 > 20`; so `|p|^2 <= CL^{-1/2}|p|^2` for some `p ≠ 0`. The argument needs `K >= 18`.
- 3.5 and Lemma 3.4: at most four cuts at different corners; `{V = V'}` depends only on the exterior and on `v` on `Q\V'`; semialgebraic, so Borel.

### 3.4 Section 4
- (4.1): at `x ~ 0` the left side is `1-(1+s)+s = 0`; at the root it is `(1+s)` times the equation of `ψ`.
- Admissible `v`: `|v_x-E| <= 4+Cs_0+w_x <= 5`.
- Lemma 4.1: `A°_v(φ_v-ψ^s) = B^Tψ^s_Z-(v-v⁰(s))ψ^s = h`, `|h| <= C√Lε`. Calibration: `E+p^T(A°_v)^{-1}p-c°_s = -p^T(φ_v-ψ^s) = φ_v^Th`; the two parts are `<= CL^{C_2+3/2}ε^2` and `<= CL^{C_2+3-D_1}ε^2`. The exponent `-2ν dep(x)` in `w_x` is exactly what the second part needs.
- 4.4: `det N_v` has the leading coefficient `det A°_v` in `(v_z)_{z in Z}`; `D_V-Θ` is invertible because `Im p^TN_v^{-1}p >= 0`. (4.4)-(4.7) by block elimination. (4.8): `G_vΘ = G_v(A+v-E)-1` removes `Θ`; `p^Tz = b_v^Tz_Z`.

### 3.5 Section 5
- Lemma 5.1: the entry `(j,y)` of `Γ𝒩-𝒩Γ` is 1; the right side is smaller than `5·5·5·5·ϑ_1 = 1`.
- Lemma 5.2: `(1+hG_xx)f^Tz_v = a'+b'h` is affine in `h`. Case 1: the bad set is an interval of length `<= δ|J_x|`. Case 2: `|a'+b'h| >= (7/16)ϑ'n'/S`, more than needed. `(8/9)(1/4) = 2/9 >= 1/5`. The induction is correct: the event for `x_{i-1}` is taken at a reference value of `v_{x_{i-1}}`, so it is independent of `v_{x_{i-1}}`.
- (5.1): `w|_{V*} = ŵ^x-w_0G^{(x)}_vp`, the root equation, and `p = εf`, `σ = ε^2`.
- Proposition 5.3:
  - Step 1: `P(𝓖^c) <= CL^{D_1+2}e^{-2A}`. On `𝓖`, `||𝒢_v|| <= S_3 = L^{C_4}e^{2A}`.
  - Step 2: "open" is applied to the actual `v` and to the same `𝖷`. If `v` and `v+hδ_{x_l}` are both in `𝓑(y,x_l)`, then `|h| <= CL^{C_2+1}ϑ̂`. So the bad set in the variable `v_{x_l}` has a small diameter. There are at most `CL` pairs; `P(𝓑_1) <= CL^{C_2+D_1+2}e^{-4A}`.
  - Step 3: intervals with relative density `< τ_2` have together a probability `<= 2τ_2` per site. `S_3w_2 = L^{C_4}e^{-6A}`, `S_3^2w_2 = L^{2C_4}e^{-4A}` and `ϑ̂ = e^{-4A}` are compatible with (5.4).
  - Step 4: the path stays in `V°*` by (G4); its rows contain no entry of `Θ`; at most `18d_1` pairs; no point near the root because `d_1 < L/4`.
  - Step 5: `C_3^{-1}e^{νd_1} >= C_3^{-1}e^{3A}` beats `L^Ce^{2A}`.
  - Step 6: conditional failure `(m+1)e^{-2A}`, with `m+1 <= CA`.
  - Step 7: `|X| <= L^CS_3`; for (ii) the bracket in (5.1) is `<= σL^CS_3`, so `σ` cancels.
  - Sum of the exceptional probabilities: `e^{-A}/8+e^{-A}/8+e^{-A}/4+e^{-A}/8 < e^{-A}`. All conditions on `A` have the form `A >= C log L` or `A <= cL`, so one `A_0` is enough.

### 3.6 Section 7
- (P1): `f_j+f_{j+1} = (s_j+(-1)^{q-1}s_{j+q})/2 = s_j`, only for odd `q`. (P2): at most `q·3^4` functions.
- (P3): (7.1) with `h = 0` outside `V°*`; `∂_u(ψ̂_xψ̂_y) = |ψ̂_xψ̂_y|`; `𝔈 >= c_5L^{-3}`, `c_5 = (κ_1/κ_2)^2/10`; `λ' <= -c_5L^{-3}+q|λ|`. In the zone `|λ| <= c_5L^{-3}/(2q)` every branch decreases, so it crosses the zone once, in an interval of length `<= 4δL^3/c_5`. `c_4 = min(c_5/20, c_5/(2q))`.
- Lemma 7.2: `θ' = 1/(4sin θ)`, `G_q' = 1-𝗍cot θ-(q/2)(1+𝗍^2) <= -q/4` for `q >= 4(1+M)`; at most `(q+1)/2` monotone pieces on `𝖪`; so `|{G_q in B}| <= 4|B|`. The limit relation by Fejer sums and Riemann-Lebesgue, then `L^1` approximation on both sides. The limit is positive for `f = 1_𝖣`.
- (7.4): `C_{-1} = C_{q-1}`; `b_0 = E-4cos(qθ/2-θ)/cos(qθ/2) = a-4sin θ tan(qθ/2)`. The root has `j(0) = 1`, so its value is `a ≠ E`.
- Lemma 7.3: scaling; `|𝖡_t∩[-R_0,R_0]| -> 0` is the density-point property at the scale `t^m`; at most `2m` intervals for fixed `ν'`; the set where both partial derivatives of `P` are small has a small measure because `P` is not constant.
- Proposition 7.4: `t`, `ν`, `𝖴` are fixed with finitely many functions (P2), so without `L`. For given `L` only `u_L` is chosen; the 16 exceptional sets have together the measure `<= 16L^{-1}/c_4 < |𝖴|`.
- 7.5: inner regularity gives `F`; (C1) from the bounded density of `𝒫` and `ρ >= c_0` on `F`; (C2) is Theorem 6.3 with (6.5).

## 4. The points of special care

**(a) The exterior is arbitrary.** The exterior enters only through `Θ`, `r` and the invertibility of `T`.
- Size of `Θ`: no bound is used. I followed every place where `Θ` could enter: it is replaced by local terms in Lemma 2.1 and (4.8), it is controlled only by `Im Θ >= 0` in (2.3) and Lemma 2.2, and the rows used in 3.2, 5.4 Step 2 and Step 4 do not contain it.
- `r` is a common scale; all estimates are homogeneous in it. The source `j` enters only through `r`.
- `W`, `N`, the position of the cell and the other cells do not enter. Other ports and potentials, of any size, are part of `Λ\Q`.
- Exceptional potentials (`T` or `N_v` not invertible) form null sets.

**(b) Section 3.**
- The definition is a property of `Θ` alone ("there are `v`, `𝖷`"). This is what makes the choice of the shape independent of the potentials that are averaged later. The root potential, `s`, the `j_x` and the `v_x`, `x in V'`, do not enter in `{V = V'}`.
- Several closed corners are cut one after the other. Lemma 3.3 covers the case that other corners are cut between the two tests.
- Neighbouring corners: fronts of different corners have a distance `>= 2L-42 >= L`, so fronts never meet for `L >= 100`. A cut turns two side sites into ends of the new front (G5); this is taken into account.
- Small `L`: excluded by `L >= 100` and `L_0(C_1)`. This is necessary, see 5.3.
- Measurability: correct (Tarski-Seidenberg; `Θ_i` is a rational function of the potentials).

**(c) Proposition 5.3.** See 3.5. Potentials in `F` only: the density of `F` is used at the scale `w_x` by (F1), and at the scale `e^{-8A}` only on average (Step 3, (α)). There is no Remez or Cartan step. All functions of one variable are affine, so their small sets are intervals; this is why no lower density of `F` at small scales is needed. Uniformity in the exterior: see (a).

**(d) Section 7.** Density points are used only at the scale of (F1) and in Lemma 7.3. A design exists for every real `E` with `dist(E,supp ρ) < 4`. `E = 0`, `ν = 0` and flat bands are harmless, because at `λ = 0` the slope is `-𝔈 < 0` for every `E`; the condition `a ≠ E` concerns the root only. Odd `q` is used in (P1). There is no compactness argument in this section. There are two limits, `q -> ∞` in Lemma 7.2 and `t -> 0` in Lemma 7.3; one `q` and one `t` are fixed before `L` is chosen. `L`, `w_x`, `σ`, `s_0` are chosen after `ν, C_2, C_3, c_E`.

**(e) Lemma 1.1.** By hand: 3.1. Numerically (60 digits, 12 random graphs): unitarity, `X = (E'-c)/σ`, `S(t) = S+wS_jaS_ak`, the exact formula for `Q_{S(t)}-Q_S`, and (1.8) against quadrature hold up to `10^{-57}`.

## 5. Attempts to break it (evidence only)

**5.1 A closed corner (`a8_closed_demo.py`, `L = 24`, `K = 20`).** Let `Θ` have size `τ` on the span of the `δ_{x_i}+δ_{x_{i+1}}` and on the two side sites next to the front, and let the wave arrive on the alternating vector. For the uncut cell `Q` the median of `|t|/|r|` goes to 0 like `1/τ` (`3.8·10^{-6}` at `τ = 10^2`, `3.8·10^{-10}` at `τ = 10^6`), for broad random potentials on the front. So Proposition 5.3(i) is false for `Q`, and Section 3 is needed. After the cut, `|t|/|r'|` has the median `4.8·10^{-5}` for all `τ >= 10^3`.

**5.2 A resonant front (`a12_resonant_front.py`, `a14_resonant_open_closed.py`; `L = 24`, `K = 20`).** Let `Θ = diag(v⁰-E)` on the front and `Θ = 10^8` at the second side site on each side of it; the wave arrives at the two side sites next to the front. This is the mirror image of 5.1: the cut cell `V'` is closed (`max|G(Y',f')|` is about half of `|v-v⁰|` on the front, down to `5·10^{-7}`), and `Q` is open (`max|G(Y,f)| >= 0.9` for all potentials that I tried), as Lemma 3.3 says. For `Q`, `|t|/|r|` is proportional to the width of the law of the front potentials: the quotient is `7.0·10^{-7}` for all widths from `1.7·10^{-4}` down to `1.7·10^{-8}`. So a factor of the size of `w_x` is really lost at the boundary. The bound `e^{-C_pA^2}` with `A >= A_0log L` allows this; a bound `|t| >= L^{-C}|r|` with a `C` that does not depend on `D_1` would be false.

**5.3 Both corners closed (`a4`, `a4x`).** Gradient search over `Θ`, `v`, `v''`, with and without a deleted front site: `V = Q` with the potentials `v`, `V' = Q\f_c` with the potentials `v''`. "Closed" means that the maximum is `<= 1/L`. The table gives the two maxima at the end of the search.

| `L`, `K` | deleted sites | `max\|G_v(Y,f)\|` | `max\|G_{v''}(Y',f')\|` |
|---|---|---|---|
| 10, 1 | none | 8.8e-4 | 6.5e-4 |
| 10, 2 | none / in `f'` / in both | 6e-4 / 3.8e-3 / 4e-5 | 2.1e-2 / 2.6e-3 / 8e-4 |
| 10, 3 | none / in `f'` / in both | 1.6e-3 / 7.2e-3 / 1.3e-3 | 3.4e-2 / 3.4e-2 / 3.4e-2 |
| 10, 5 | none / in `f'` / in both | 2.9e-3 / 5.8e-3 / 6.6e-3 | 3.7e-2 / 4.0e-2 / 3.9e-2 |
| 14, 10 | none | 7e-3 | 3.7e-2 |
| 24, 20 | none / in `f` / in both | 5e-3 / 4.8e-3 / 2.7e-3 | 4.0e-2 / 4.3e-2 / 4.4e-2 |

For `K = 1`, and for `K = 2` with a deleted site in `f'`, both maxima fall below `4·10^{-3}`. So the search has power, and the lemma is probably false for very small `K`; the dimension count needs `K >= 18`. For `K >= 3` the second maximum stops near `0.034-0.044`, so with `ϑ = 1/L` both corners can be closed only for `L` below about 30 (as far as this search shows). This agrees with Lemma 3.3 (`L >= 100`). For `L = 10`, a deleted site only in `f` gave the same picture.

**5.4 The cell inequality (`a7_attack.py`).** Gradient ascent for `θ = E|μ||t|^2/E|t|^2` over all exteriors of the full shape; design with `E = 0`, `q = 3`, `a = 1.3`; `F` has gaps on all scales at every value of the design. The small numbers `b_v` and `(E+p^T(A°_v)^{-1}p-c°_s)/σ` are computed from (4.3) and `φ_v^Th`, so nothing cancels, also at `σ = 10^{-40}`. Values on fresh samples (in parentheses before the attack; the ascent is stochastic, so a value can also fall):

| case | random start | start near 0 | closed corners |
|---|---|---|---|
| `L=8, K=4, ν=0.8` | 0.55 (0.16) | 0.57 (0.32) | 0.50 (0.50) |
| `L=12, K=5, ν=0.8` | 0.53 (0.18) | 0.53 (0.38) | 0.52 (0.52) |
| `L=20, K=5, ν=0.8` | 0.26 (0.15) | 0.26 (0.24) | 0.20 (0.20) |
| `L=22, K=20, ν=0.8` | 0.14 (0.14) | 0.15 (0.22) | 0.42 (0.23) |
| `L=26, K=5, ν=0.8` | 0.17 (0.11) | 0.18 (0.06) | 0.18 (0.18) |
| `L=32, K=5, ν=0.8` | 0.14 (0.04) | 0.07 (0.01) | 0.06 (0.06) |
| `L=36, K=5, ν=1` | 0.036 (0.0007) | - | 0.0008 (0.0008) |
| `L=46, K=5, ν=1` | < 0.0001 (< 0.0001) | - | < 0.0001 (< 0.0001) |

For fixed `K` and `ν`, `θ` decreases with `L`. Small `L` is bad because an adversary can raise `|X|` to a power of `L`, and `σ|X|` must be small against `s_0`. This is the role of `L_0`; it is not a counterexample.

**5.5 Flat bands, `E = 0`, `ν = 0` (`a5`, `a13`).** The number of negative eigenvalues of `A⁰_{ν,u}` was monotone in `u` in all cases, also for a flat band exactly at `E`. Positive slopes exist (see F1), also for a few eigenvalues with `|λ| <= 0.02`. This does not contradict (P3): its zone is `|λ| <= c_5L^{-3}/(2q)`, and there every slope is negative.

**5.6 Sets with gaps on all scales (`a6`, `a10`).** For fat Cantor sets `|{a in 𝖣 : G_q(a) in 𝖣}|` tends to the limit in the proof of Lemma 7.2 (0.00905 against 0.00906 at `q = 10001`). For a Cantor set of measure 2.05 in `(-3.4,3.4)` and `E = 0, 0.4, 3.9`, designs exist with `q = 3, 3, 5`; the share of `(ν,u) in [0,t]×[-t,t]` with a value outside the set falls from about `0.98` at `t = 0.1` to `0.001-0.006` at `t = 10^{-6}`, as Lemma 7.3 says.

**5.7 Identities (`a2`, `a3`, `a11`).** (2.1), (2.3)-(2.5), (4.1), (4.3), (4.4), (4.6), (4.7), (5.1) and the formulas after (4.7) hold up to `10^{-64}` (256-bit ball arithmetic, non-planar random exteriors, several ports). The elimination in Lemma 3.3, Steps 1 and 2, holds up to `10^{-13}` for 1 to 4 cuts.

I found no counterexample to any statement in its stated range.

## 6. Second derivations

### 6.1 Lemma 3.3 (the step I find most critical)
For a shape `V` let `𝒮(V)` be the space of the functions `g` on `(Λ\V)∪Z` with `(𝒟g)_b = 0` for all `b in Λ\V`, and let `F^V_g(z) = Σ_{b in Λ\V, b~z}g_b`, `z in Z`, be the flux of `g` into `V`.
1. *Green's formula.* `Σ_{z in Z}(g_zF^V_ψ(z)-ψ_zF^V_g(z)) = 0` for `g, ψ in 𝒮(V)`: write out `0 = Σ_{b in Λ\V}(ψ_b(𝒟g)_b-g_b(𝒟ψ)_b)`; as `𝒟` is symmetric, only the bonds between `Λ\V` and `Z` remain.
2. *`c` closed for `V`* (Lemma 3.1): for `w` in a space `𝒲` of dimension `>= K-6` there is `g in 𝒮(V)` with `|g_Z| <= δ|w|` and `|F^V_g-q_w| <= δ|w|`, `δ = CL^{-1/2}`. Insert `g` in Green's formula. For every `ψ in 𝒮(V)` the `K` sums `s_i(ψ) = ψ(x_i)+ψ(x_{i+1})` satisfy

       |Σ_i w_i s_i(ψ)| <= δ|w|(|ψ_Z|+|F^V_ψ|)     (w in 𝒲).                         (*)

   So up to `δ` the sums `s(ψ)` lie in a space of dimension `<= 6`.
3. *`c` closed for `V'`*: the outer neighbours of `a_i` are exactly `x_i, x_{i+1}`, so `s_i(ψ)` is the flux of `ψ` into `V'` at `a_i`. By Lemma 3.1 for `V'` there is, for `w'` in a space of dimension `>= K-5`, a `ψ in 𝒮(V')` with `|ψ_{Z'}| <= δ|w'|` and the flux `q'_{w'}+O(δ|w'|)`. With `w'_0 = w'_K = 0`: `s_i(ψ) = p_i+O(δ|w'|)`, `p_i = w'_i+w'_{i+1}`. So the same `K` numbers can be prescribed in a space of dimension `>= K-7`.
4. The restriction of `ψ` to `(Λ\V)∪Z` is in `𝒮(V)`, since `Z ⊂ R∪Z'`. For `δ = 0`, steps 2 and 3 contradict each other if `K-7 > 6`.
5. For `δ > 0` ask in addition that `ψ` vanishes at the first site of each removed front (at most 4 conditions). Then `|ψ_R| <= C|w'|`; the equations at the points of `R` give `F^V_ψ` on `Z∩R`, and `F^V_ψ(z) = F^{V'}_ψ(z)-Σ_{b in R, b~z}ψ_b` on `Z\R`; so `|ψ_Z|+|F^V_ψ| <= C|w'| <= C|p|`. Now `p` fills a space of dimension `>= K-11`. As `(K-6)+(K-11) > K` for `K >= 18`, one can take `w = conj(p) ≠ 0` in (*): `|p|^2 <= Cδ|p|^2`, false for large `L`. QED

This proof uses only that `𝒟` is symmetric and that `|v-E| <= C_1` on `R`. It explains the lemma: the front is coupled to the cell only through the sums `s_i`. "Closed for `V`" says that the exterior freezes them; "closed for `V'`" says that the exterior can prescribe them.

### 6.2 Proposition 5.3, Step 2
Fix all variables except `v_x`, `x = x_l`. By the rank-one formula `P(h) := (1+h𝒢_v(x,x))z_{v+hδ_x}(y) = z_v(y)+hβ` is affine, with `β = z_v(y)𝒢_v(x,x)-z_v(x)𝒢_v(y,x)`. If `v in 𝓑(y,x)`, then `|β| >= (c''L^{-C_2-1}-ϑ̂S_3)n_v >= (c''/2)L^{-C_2-1}n_v`. If also `v+hδ_x in 𝓑(y,x)`, then `|P(h)| <= ϑ̂(1+2|h|S_3)n_v`. Hence `|h||β| <= ϑ̂(2+2|h|S_3)n_v`, so `|h| <= CL^{C_2+1}ϑ̂`. The bad set has this diameter, for every exterior.

### 6.3 (P3) without Rellich's theorem
Let `N_l(u)` be the number of eigenvalues `< l` of `A⁰_{ν,u}`, let `δ <= c_5L^{-3}/(2q)` and `τ = 4δL^3/c_5`; so `τ <= 2/q < 1`. Fix `u_0 in [-1,1-τ]` and real numbers `g_x`, put `h(u) = ψ̂(u)g`, `l(u) = δ-2δ(u-u_0)/τ`. By (7.1) and the product rule

    d/du <h,(A⁰_{ν,u}-l(u))h> = -𝔈(h)-2l<h,fh>+(2δ/τ)|h|^2 <= (-c_5L^{-3}+q|l|+2δ/τ)|h|^2 <= 0      (u_0 <= u <= u_0+τ).

So the quadratic form in `g` decreases, and `N_δ(u_0) <= N_{-δ}(u_0+τ)` by Sylvester's law of inertia. Integrate over `[-1,1-τ]`: `∫(N_δ-N_{-δ})du <= τ|V°*|`. Hence the set in (P3) has a measure `<= τ(|V°*|+1) <= 5L^2τ = 20L^5δ/c_5`. This is (P3) with the same `c_4`. No eigenvectors are used, so F1 does not arise.

## 7. Interface to the other sections

- Section 6 uses Lemma 1.1, (1.8) with `|h| <= π`, Lemma 2.1(a), (2.4), (2.5), Lemma 2.2, Lemma 3.4, (4.1)-(4.8), Proposition 5.3(i) with `A = A_0log L` and (ii) with `A = A_1(log L)^2 <= L^{1/4}`. Each is used as it is proved: for fixed `(j,s)` and fixed potentials on `𝖭`, for each source, and for every potential on `Q\V`. The event `𝓑_x` does not depend on `v_x`, as (6.7) needs.
- The choice `A_1 = 2C_pA_0^2+1` makes `L^Ce^{-A}` smaller than (6.6), and `e^{C_pA^2}ε^κ = exp(C(log L)^4-κνL)` is small. So 5.3 is strong enough for 6.6.
- Section 6 needs from Section 7 a design for `F''` with constants that do not depend on `L`. Proposition 7.4 gives exactly this. (F1) for `F''` follows from (6.2).
- Section 8 uses Lemma 1.1, (1.6), (2.1) in the form `|S_jo|^2 = 4|t_j|^2`, (C1) and (C2). (C2) is needed for each source with weights that do not depend on the tile; 8.6 has them through `φ^o`. The exterior in 8.6 satisfies 2.2: the tile is in `[1,N-1]×Z_W`, `W >= 2L+9`, all other ports are outside `o+Q`, and `𝒟|_{Λ\(o+Q)}` is almost surely invertible.
- My part uses from the other part: (6.2) with (F1) in Section 7; (6.4), (6.5) and Theorem 6.3 in 7.5; Theorems 9.1 and 10.1 in Section 0.

## 8. Limits of this audit

- I did not read the earlier note `RESULT.md`, a preliminary version of the text and the text of the OpenAI manuscript (I saw lists of their headings only). In my sections the object proves every step that it takes from them, so the validity does not depend on them. I did not verify the attributions.
- I did not open the paper from which the theorem of Goldsheid and Margulis is quoted (9.6). This belongs to audit B.
- Sections 6, 8, 9, 10 were checked for the interface only.
- The numerical work in Section 5 is floating point at small `L`, except `a1`, `a2` and `a11`. It is evidence, not proof.
- I compared the numbers quoted in Section 13 of the object with the authors' output files: they agree. I did not run the authors' scripts.

## 9. Files (same folder)

`NOTES.md` (working notes); `geom.py`, `pool.py` (shapes, cell law); `a1_section1.py`; `a2_section2_4.py`; `a3_corner_algebra.py`; `a4_corner_attack.py`, `a4x_corner_attack.py`; `a5_section7.py`; `a6_lemma72.py`; `a7_attack.py`; `a8_closed_demo.py`; `a9_twoshape.py` (not a sharp test, see NOTES); `a10_design_cantor.py`; `a11_green_check.py`; `a12_resonant_front.py`, `a14_resonant_open_closed.py`; `a13_inertia_P3.py`; `results/` (outputs).
