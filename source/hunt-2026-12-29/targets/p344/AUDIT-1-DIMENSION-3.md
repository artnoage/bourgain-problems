*Written by an independent AI agent (Grok Bot using Grok Build) about the text in `NOTE-DIMENSION-3.md` of this folder (the published file has an additional heading with the corrections, so its line numbers are shifted). This report covers Sections 1 to 5. See `AUDIT-2-DIMENSION-3.md` and `AUDIT-3-DIMENSION-3.md` for the rest. The programs are in `checks-dimension-3/audit-1`. No human has checked the proof or this report.*

# Audit A: loss-free l² decoupling for the paraboloid in R³, 2 ≤ p < 4 (Sections 1 to 5)

**Object.** `NOTE-DIMENSION-3.md`, version 1, 1018 lines, sha256 `bb865e99fca3f41c3dac240e60213e0bdebab9686028d96d11cbd3a90fa2d890` (checked at the
start and at the end). "Line n" means line n of this file. **Date** 30 December 2026. BD = Bourgain and Demeter, arXiv:1403.5335v3.
Notation as in the object: q = p/2 ∈ (1,2), 1/q + 1/q' = 1, ν = α^{−c_ν}, ν_1 = ν^{1/16}, L = ν^{−10}, F∗G is convolution.

## 1. Verdict

**VALID** for Sections 1 to 5: the statement and its relation to inequality (3) of BD, the reduction to Theorem 2.5, the tools of Section 3,
Lemma 4.1 (light waves) and Proposition 5.1 (two waves with labels in small cubes).

* I re-derived every displayed formula and every estimate of these sections line by line, several times from the beginning. I found no error and
  no gap.
* Proposition 2.4 and Theorem 9.1 were to be taken for granted. If they hold, Theorem 1 follows as stated, with a constant that depends only on
  p, L and A_0. In my part no constant depends on ρ, Λ, K, the number of caps, the number of scales, the functions or α, and K enters only
  linearly.
* The remarks in Section 2 concern wording, notation and one credit. None changes a statement, a constant or a step.
* I could not break the theorem or a lemma (Section 6).
* I know no earlier or simultaneous proof (Section 10).
* I also read Sections 6 to 11 and both appendices several times for the interfaces. They fit together and I noticed no error, but this was not
  a line-by-line audit of those parts.

## 2. Findings

There is no mathematical finding. All remarks below are presentational and optional.

| # | Place | Remark | Suggested text |
|---|---|---|---|
| 1 | Definition 2.3; used in Lemma 4.1 (line 303), Proposition 5.1 (line 381), Proposition 7.2 (line 515) | "Wave of index i of the special system" is never defined, and it is applied to partial sums, normalised partial sums and enriched waves (Section 9.2). This is correct, because the proofs use only the data listed on the right. | After Definition 2.3: "A *wave of index i of the special system* is any wave with the same Θ, s, B, C_i, T and labels, whose components have functions g^ω, w^ω, ζ^ω from those of F_i. Partial sums of F_i, their multiples, and their enrichments in Sections 3.5 and 4.1 are of this kind." |
| 2 | Proof of Lemma 4.2(a), line 340 | Lightness is assumed for the label mass of F, the tree uses the label mass 𝔪 of U. | "... and F is light; as 𝔪 ≤ C𝔪_F, this gives the bound with β'." |
| 3 | Proof of Lemma 4.4, line 362 f. | The first inequality in Σ_A L_A∗a_A ≤ CΣ_h W_R∗\|U_h\|² uses that a window occurs in boundedly many pairs (end of Step 2). | Add "(each window occurs in at most C pairs)". |
| 4 | Lines 364–365 | \|k_A\|²/a_A is 0/0 where a_A = 0. | "with \|k_A\|²/a_A := 0 where a_A = 0; there d_A = 0." |
| 5 | Line 47 | K(ρ) is a supremum over Θ, so (#Θ)^q should be a maximum. | "K(ρ) ≤ (max_Θ #Θ)^q < ∞." |
| 6 | Sections 2 to 5 | Some letters have two meanings: λ (tolerance in (W2); level in Proposition 5.1), ω (component; layer), k (index of G; kernel in step (7) of Lemma 5.3), ρ (size of the caps; ρ_l in Lemma 3.2; ρ_ν in Lemma 4.2), 𝓡 ({s,2s,...} in Lemma 4.1; {2s,4s,...} in Lemma 5.3). | Rename the level, the layer and the kernel. |
| 7 | Line 245 | μ is said to depend on p; by line 134 and Lemma 6.1 it is an absolute constant. In both readings it is fixed before κ and σ, so there is no circle. | "Let μ ∈ (0,1) be a small absolute constant (chosen in Section 6)" |
| 8 | Section 11, line 719 | The author of arXiv:2612.14426v1 is Jiahan Du, not "X. Du". (The instructions for this audit have the same slip, and "Y. Lai and X. Xu" for Xudong Lai and Shixiang Xu.) | "J. Du" |

An optional simplification: the layers in Section 4 can be replaced by one induction over the tree (Section 7.1 below). This also removes the
loss log²(2/β').

## 3. The five points that needed most care

**(a) Lemma 2.1 and the meaning of K(ρ).** Correct, and the final constant is independent of ρ.

* For |u| ≤ 1_A the functions a_cP_cu_c have m ≤ CΣa_c² = C and E ≤ Cν(A). So (2.1) at p_0 gives the restricted strong type (p_0,p_0) with
  respect to a_c²dx, and bounded overlap gives the strong type (2,2). Interpolation gives the strong type (p,p), 2 < p < p_0, uniformly in the
  weights a_c and in ρ. With u_c = f_c/a_c the right side is Σa_c^{2−p}‖f_c‖_p^p = A^p. The splitting of Θ costs a factor that depends on
  Λ(p_0,2L,2A_0) only.
* The bound K(ρ) ≤ (max #Θ)^q does depend on ρ, but it is used only as K < ∞, to absorb ½K in line 130.
* Values in a Hilbert space cost nothing. Conversely, a scalar decoupling inequality with constant D gives (2.1) for Hilbert space valued
  functions with K ≤ C_pD^p: use Khinchine's and Minkowski's inequalities, then ‖f_c‖_p^p ≤ ‖f_c‖_∞^{p−2}‖f_c‖_2² and Hölder's inequality. So
  K(ρ) is bounded in ρ for all p < 4 and all L, A_0 if and only if the scalar constants are.

**(b) The norms ‖·‖_\* and Lemma 2.2.** Correct.

* The multiplier A(Bz+γ^ω) is a superposition of the translations x ↦ x−By, which are the same for all ω, with unimodular factors e(−γ^ω·y).
  So the constant ‖A^∨‖_1 does not depend on ω.
* A function of w/(εs²) is a convolution in v, and 1+|v−v'| ≤ (1+|v|)(1+|v'|) gives the weight (1+|v|)⁴.
* In (c), after the Fourier expansion of the symbols, only translations by O(|k|/b) with rapidly decreasing coefficients remain, uniformly in ω
  and a.
* In (2.3) the components are multiplied by characters, which |·| does not see. For the same reason components with different phases do no harm.

**(c) Section 3.** Correct.

* Lemma 3.1: all four parts re-derived, with the cutoffs; (iii) has the factor k² and no more.
* Lemma 3.2: only the disjointness of the balls and the lacunary times are used. ρ_l ≤ ρ_m/2 gives τ_l ≤ τ_m/4, hence
  p_{τ_m−τ_l} ≤ (4/3)^{3/2}p_{τ_m}, and the total constant is 1+(4/3)^{3/2} = 2.54 ≤ 3. The number of balls and of times does not enter.
* Lemma 3.3 has no logarithm. The dyadic intervals of length 2^{1−k} contribute (2^{q−k(q−1)}Km_1^{q−1}E_1)^{1/p}, and this is a geometric series
  because q > 1.
* Enriched functions: Σ_n4^n8^{−2n} = 16/15 ≤ 2 in Cases 1 and 2; Case 3 follows by linearity, with one common w_0. In Lemma 3.4 I get the factors
  −2C_iμ and −4πC_iw_0, as stated.
* Lemma 3.5: the distance of two cubes with a non-vanishing pair is at most R/4+R/4+R/100 < R, so the 27 neighbours suffice.
* Lemma 3.6(b) uses (W3), the packing bound and Schur's test; the number of caps does not enter.

**(d) Lemma 4.1.** Correct.

* *Near and far pairs, exceptional sets.* This version needs neither. By g−g' = B(z−z') and Lemma 2.6(c), a pair of windows that contributes at
  the scale R satisfies |g−g'| ≤ 2R and D·(g−g') ≥ ½c_BR for all D ∈ 𝓓_0; all other pairs vanish identically. The scales are organised by one
  tree for each colour, and by layers.
* *Where lightness is used.* At exactly one place, in Lemma 4.2(a): a slab of width CR is covered by C(1+R/r_+) slabs of width r, where r is the
  largest power of 2 with r ≤ min(R,r_+). As R runs through s, 2s, 4s, ..., all scales up to r_+ are needed. For R > r_+ only the scale r_+ is
  used, and the loss (1+R/r_+)^{q−1} is paid by e^{−c_2(R/r_+)²}.
* *Why there is no logarithm of the number of scales.* In a fixed layer each label lies in A_− for at most one A, and the numbers x_A of those A of
  the layer for which it lies in A_+ add up to at most log 2+½. So the sums over all scales are bounded by the total energy.
* *Power.* The proof gives β'^{q−1}log²(2/β') ≤ Cβ'^{(q−1)/2}. The lemma itself contains no α. In Lemma 5.3(7) it is used with β' ≤ α^{−c'},
  c' ≥ 28c_ν/(q−1), so it is worth ν^{14} against a loss of ν^{−13}.

**(e) Proposition 5.1.** Correct.

* *Flow and functional.* In the coordinates y the approximate invariances (5.2) hold with μ_1 ≤ Cα^{10c_ν−1} ≤ Cα^{−1/2}. In the direction i they
  bound (∂_{y_i} log a)², in the direction k they bound (∂_{y_k} log b)² by a small multiple of the good terms, so the quadratic form Q is bounded
  below there. In the direction j nothing does this, and the price is the error term Θ min((∂_j log a)²,(∂_j log b)²). The term is needed: for
  a = b depending on y_j only, (5.2) holds with H = H' = 0, and (∂_t−Δ_y)Ψ = −(ψ²)''(a)(∂_ja)² < 0, because ψ² is strictly convex.
* *Integration in time.* The low part, the atypical points and the generic part are bounded by quantities which do not see the number of scales;
  the generic parts at different R use the disjoint time intervals [t_R/4,t_R] of one convergent integral. The light parts are summed over R by
  Lemma 4.1.
* *Role of t ≥ r_+^{−2}.* It is used only in step (7). There τ = tR² ≥ (R/r_+)² gives the factor e^{−c(R/r_+)²}, which Lemma 4.1 needs for
  R > r_+.
* *K.* It enters through (5.1) and Lemma 4.1, always linearly. The set 𝒩 is bounded by α^{−p−qc_ν}, 𝒵 by α^{−p−7c_ν/64}, 𝒳' by
  α^{−p−3c_ν/64}(log α)^{3/2}, each times C(K+1)E. All are at most Cα^{−p−c_ν/64}(K+1)E.

## 4. Line-by-line record

| Place | What I obtained |
|---|---|
| Section 1, BD (3) | \|ρj/2\| ≤ ½ iff \|j\| ≤ N'; the N'+1 intervals with j ≡ N' mod 2 tile the union, and their centres are ρ-separated. \|ξ−c\| ≤ ρ/√2 < ρ and 2ρ² < 3ρ² leave room for φ(εx). The affine map has determinant 1 and preserves η−\|ξ\|². So L = 1, A_0 = 3; the limit is Fatou on the left and dominated convergence on the right. The hypothesis "f̂ supported in the union of the θ" is the right reading of BD: at the outer edge their θ need not cover the δ-neighbourhood. |
| (2.1), (2.2), (2.3) | K ≤ (max #Θ)^q from ‖F‖_∞^{p−2}‖F‖_2². (2.2) uses only B = B^T. (2.3) with G^ω(x) = e(ζ^ω·x)F^ω(T^Tx); both sides scale by \|det T\|^{−1}. |
| Lemma 2.6 | (a) ‖M'^{−1}‖ ≤ b_\*^{−2}, \|x\| ≤ b_\*^{−3}\|(x_j)\_{j≠i}\|. (b) \|v_0\| ≤ b_\*^{−2}, so \|e_i·v_0\|/\|v_0\| ≥ b_\*³, and \|t\|(b_\*³−4κ) ≤ \|w−w'\|+2\|y\|; the constant does not depend on C_i. (c) \|𝓛_1^Te_j\| ≥ b_\*², D·BD' ≥ σ²(b_\*⁴−3κ_1b_\*^{−2}). |
| Deduction of Theorem 1 | M^♯ ≤ K < ∞ by Hölder, K ≤ C+¼K+¼K. The case Λρ > 1 is trivial. |
| (H1)–(H4), (3.1) | (H2): constants e^{−4}8^{−3/2} and e·2^{3m} ≤ 3·2^{3m}. (H3): Jensen. (3.1): factor 2^{−(H−3)k}. |
| Lemma 3.1 | (i) q(q−1)∬S^{q−2}\|∇S\|² ≤ ∫S_0^q. (ii) −Hess of X^γZ^δ as stated; δ = q−γ may exceed 1 and this is covered by C_γ. (iii) ∫\|y\|²p_t = 6t. (iv) Hessian determinant 2β(1−β)v²X^{−2β−2}, β = 2−q. |
| (4.1), (4.2) | β ~ \|v\|^{−10}, \|β'\| ≤ 5β, ∫(1+\|v\|)⁸β < ∞. The constants use only C_i ≤ 1. |
| Lemma 4.1, Steps 1–3 | (4.4) from Lemma 2.6(b). (4.6): error 10.4δR ≤ 0.104c_BR. Each of the three conditions fails for at most one of the five grids, so at least two grids are good in each coordinate. (4.7): error 2√3L_1R ≤ 0.11c_BR. |
| Lemma 4.2 | (a) 𝔪(A) = Q_A𝔪̃(A); the modified ratios of the children that meet the slab add up to ≤ ρ_ν+(1−ρ_ν) = 1, and to ≤ 2 in the last O(1) generations. (b) As described under (d). |
| Lemma 4.3 | n_A·(z−z_0)/(C_iR²) = 2((g_A−g_0)/R)·ζ−ζ^TBζ+(w−w_0)/R². C_i cancels, so the constant is uniform in C_i. |
| Lemma 4.4, Step 6 | All A with K̂_A(ζ) ≠ 0 meet one slab, with b = −D_i/(2C_i). ∫_0^∞v^{q−2}(vY+a)^{−1}dv = c_qY^{1−q}a^{q−2}. Pair cost (x_A𝔢(A_+))^{1/q'}𝔢(A_−)^{1/q}. |
| (5.1)–(5.3), Lemma 5.2 | z²ψ''/ψ = e²−e+ze' with e' ≤ 0. A^{−(q_1−q)} = α^{−(2−q)}. (∂_t−Δ)(h/a) = 2∇log a·∇(h/a). The remaining errors are exactly those in 𝖤. |
| Lemma 5.3 (0)–(4) | (1) ν^{q/2−1/4} ≤ ν^{1/4}. (2) S^qt\|∇log a\|² ≤ Cν^q log(1/ν)2^{−εm}S(4^mt)^q, then Lemma 3.1(iii) with 2m. (3) (5.7) needs N_0−10 > 3. (4) 2κ'+4κ ≤ 0.1292κ_1 < κ_1/7 and √2κ_1/7 < κ_1/4. |
| Lemma 5.3 (5)–(7) | (5) α^{−(2−q)}ν^{−23}(log α)^C = α^{−0.77(2−q)}(log α)^C. (6) ν^{−3}L^{−q+1/10} = ν^{10q−4} ≤ ν⁶. (7) ν^{−3}L^{2−q}β'^{(q−1)/2} ≤ ν^{−13}ν^{14}. |
| Section 5.3 | Stage 1: τ = 8ϱ² ∈ (2t,8t] ⊂ [r_+^{−2},t_*]; Ψ ≥ cν_1²α^{p−4c_5}. Stage 2: L⁸α^{c_ν} = α^{81c_ν}, 81c_ν < 0.81; 4Δ_y−2Δ_x is elliptic uniformly in L; the Jacobian of y ↦ x cancels. |

## 5. Hidden logarithms and the order of the constants

Sums over scales, and what pays for them:

| Place | Sum | Bounded by |
|---|---|---|
| Lemma 3.1, Lemma 5.3 (1), (2), (6) | time | the monotone quantity ∫S^q, at most CKE |
| Lemma 3.3 | dyadic intervals of the chain | a geometric series, q > 1 |
| Lemma 4.1, Lemma 5.3 (7) | R ∈ {s,2s,...} | the total energy along the tree (Lemma 4.2(b)) |
| Proposition 5.1 | the times t = t(x) | disjoint balls and the hitting lemma |
| Sections 8, 9 (read only) | blocks of scales | the mass; at most Cα^{ε_I} or Cα^{ε_B}log α blocks, paid by a power of α |
| Section 10 (read only) | dyadic levels α | α^{−c_1} |

The order of choice is b_\*(p); the absolute constant μ; κ(p,b_\*,μ); σ(p,κ); then δ, L_0, L_1 (from c_B(b_\*,σ)) and ε, λ ≤ δ; then α_0; and Λ at the
end. The exponent H of the kernels is fixed by the exponents of Section 8.1 alone. I compared this with every place in Sections 2 to 5 where a
constant is required to be small. There is no circle, and the conditions on κ do not involve σ.

## 6. Attempts to break the theorem or a lemma

None succeeded. The numbers are observations, not proofs.

* **Full lattice, constant coefficients.** Let R_p be the mean of |F|^p divided by ‖a‖\_2^p for the N×N lattice. The major arcs give
  N^{2p−4}Σ_{r≤N}r^{3−p}, which is about N^p/(4−p) for p < 4 and has a logarithm only at p = 4. Computed values for N = 4, 16, 64, 256:
  p = 3.5: 2.267, 2.846, 3.144, 3.293; p = 3.8: 2.830, 4.052, 4.984, 5.690; p = 4: 3.313, 5.308, 7.299, 9.291. For p < 4 the increments shrink by
  a factor of about 2^{−(4−p)} per doubling of N; at p = 4 they stay near 1.
* **Other coefficients.** A nonlinear power iteration was started from constant, random sign, Gaussian, bump, line, diagonal line, parabola, three
  bushes, Cantor set, cluster with satellites, and 1/|n| coefficients (N = 4, 8, 16). The largest values at N = 16 are 2.948 (p = 3.5) and 4.272
  (p = 3.8), both reached from the constant start.
* **By hand.** One bush needs N^{2p−4} ≤ N^p, which is p ≤ 4. Caps on a line reduce to the parabola in R², which has no loss for p ≤ 4. Random signs
  are harmless by Minkowski's inequality. Components with different phases cannot help: by 3(a) a counterexample with values in a Hilbert space
  would give a scalar one.
* **Lemma 4.1** with explicit special systems (Monte Carlo, all dyadic r_+): lattices, thin lattices, lines and parabola-like curves in the light
  direction, random signs, six bushes, Cantor sets, and clusters with satellites. The quotient of the left side and β'^{(q−1)/2} stayed below 0.4
  in every case, and it levels off when the number of scales or caps grows. For q = 1.9 its largest values are: one cluster with satellites at 2,
  4, 8, 12, 16 scales: 0.28, 0.33, 0.38, 0.39, 0.36; lattices with 8², 16², 32², 64² caps: 0.14, 0.20, 0.21, 0.20; lines with 128, 512, 2048, 4096
  caps: 0.22, 0.20, 0.24, 0.20 (for 2048 caps five of six runs gave at most 0.21). For m light clusters with satellites at up to 10 scales the left
  side is about linear in β' = 1/m. An earlier version of this test seemed to show growth. The fault was in the test: its kernels violated the
  hypothesis Σ_R ≥ W_R∗u.
* **Many scales active at one place.** One heavy cluster with satellites at n different scales, each of mass and energy 1/n, contributes 1/n per
  scale. The total is O(1), so Lemma 4.2(b) is sharp but has no logarithm.
* **Proposition 5.1.** Lattices do not test it: the level set of one lattice alone has relative size about α^{−4}, which is already below
  α^{−p−c_b} (heuristic count). The model case in 7.4 is the better test. It also shows where the method stops without lightness: then a and b may
  both depend on x_j only, and the argument gives no gain. I did not decide whether the proposition is false in that case.

## 7. Second derivations

### 7.1 Lemma 4.1 without layers (I consider this the most critical step)

Fix a colour and keep Steps 1 to 4. Put 𝔪̃(A) = 𝔪(A)/Q_A. For fixed R, D, b let A run over the parents at scale R that carry a group and meet the slab
{|D·g−b| ≤ C_*R}. The path argument with (4.7) gives Σ𝔪̃(A) ≤ C, and lightness gives Σ𝔪(A) ≤ C(1+R/r_+)β'. By the Cauchy-Schwarz inequality

  Σ𝔪(A)Q_A^{−1/2} ≤ C((1+R/r_+)β')^{1/2}.

So Y_A = 𝔪(A)Q_A^{−1/2}((1+R/r_+)β')^{−1/2} is an admissible weight in the proof of Lemma 4.4, for the part T_R of the whole colour:

  ∫Σ_R^{q−2}|T_R|² ≤ C((1+R/r_+)β')^{η}Σ_AQ_A^{η}𝔪(A)^{1−q}∫a_A^{q−2}|d_A|², η = (q−1)/2.

Step 6 gives 𝔪(A)^{1−q}∫a_A^{q−2}|d_A|² ≤ CKc_A with c_A = x_A𝔢(A_+)+𝔢(A_−). Put c_A = 0 if A carries no group. It remains to show, for every parent A,

  V(A) := Σ_{A'⊆A}(Q_{A'}/Q_A)^ηc_{A'} ≤ (2/η)𝔢(A).

This follows by induction from the finest scale upwards. If A carries no group, V(A) is the sum of V over the children. If A carries a group, then

  V(A) = c_A+(1−x_A)^ηV(A_+)+x_A^ηV(A_−)+Σ_{other children}V,

so one needs only x_A ≤ (2/η)(1−(1−x_A)^η) and 1 ≤ (2/η)(1−x_A^η). Both hold for 0 < η ≤ 1 and 0 ≤ x_A ≤ ½, because (1−x)^η ≤ 1−ηx and
2^{−η} ≤ 1−η/2. Summation over R with the factor e^{−c_2(R/r_+)²} gives the bound Cβ'^{(q−1)/2}KE(F), which is the lemma. With the exponents 1−θ, θ in
place of ½, ½ one gets C_θβ'^{(1−θ)(q−1)} for every θ > 0.

### 7.2 Lemma 4.4 by interpolation

The map (d_A) ↦ ΣK_A∗d_A is bounded from L²(ΣY_A^{−1}dx) to L²(dx) by orthogonality, and from L²(Σa_A^{−1}dx) to L²(Σ_R^{−1}dx) by the Cauchy-Schwarz
inequality and Lemma 4.3. The Stein-Weiss theorem (change of measure, exponent 2−q) gives Lemma 4.4.

### 7.3 Lemma 3.2 by Brownian motion

Let X_r have the generator Δ and start from Lebesgue measure. Then Ψ(t_\*−r,X_r)−∫\_0^r𝖤(t_\*−r',X_{r'})dr' is a supermartingale. Stop it when
(t_\*−r,X_r) first enters one of the sets {τ_l}×B_l. This gives ψ_0·P(hit) ≤ ∫Ψ(t_\*)+∬𝖤, where P is an infinite measure but P(hit) < ∞. The expected
number of hits is Σ|B_l|. After a first hit at time τ_m the expected number of further hits is at most (4/3)^{3/2}, since the B_l are disjoint and
τ_l ≤ τ_m/4. So Σ|B_l| ≤ (1+(4/3)^{3/2})P(hit), the same constant as in the object.

### 7.4 Proposition 5.1 in a model case, without the functional Ψ

*Model.* The approximate invariances are exact: ∂_iu = 0 and ∂_ku' = 0. There is one fixed time t ∈ [r_+^{−2},s^{−2}/16], the level is λ = α², integrals
are means over a large box, and Lemma 4.1 is assumed for them. So a = P_tu = a(x_j,x_k) and b = P_tu' = b(x_i,x_j). As in the proposition,
β' ≤ α^{−c'}.

1. Let ū(x_j) be the mean of u over x_k, and ā(t') = P_{t'}ū. Let A = α², q_1 = (q+2)/2 and G(z) = z^{q_1}(A+z)^{−(q_1−q)}. Then
   G ≤ α^{−(2−q)}z^{q_1} and G'' ≤ C min(z^{q−2}, α^{−(2−q)}z^{q_1−2}). With t_1 = s^{−2}, where ā(t_1) ≤ C,
   ∫G(ā(t)) ≤ Cα^{−(2−q)}E+∫_t^{t_1}∫G''(ā)|∂_jā|²dx dt'.
2. Split ∂_jā as in step (4) of Lemma 5.3. There is no generic part, because all non-zero frequencies of ū are multiples of e_j. The low part
   (frequencies up to 2s) is bounded as in step (5), with L = 1 and the second bound for G''. The points that are atypical for ū contribute at most
   CνKE, as in step (2), because ∫ū^q ≤ ∫u^q ≤ CKE. At the other points the weight ā(t')^{q−2} is compared with (W_R∗ū)^{q−2} at a cost of ν^{−1}, as
   in (5.6). By Jensen's inequality in x_k, ∫(W_R∗ū)^{q−2}|M_R∗ū|² ≤ ∫(W_R∗u)^{q−2}|M_R∗u|². Lemma 4.1 with Σ_R = W_R∗u, and t' ≥ r_+^{−2}, bound this
   part by Cν^{−1}β'^{(q−1)/2}KE ≤ CνKE. Hence ∫G(ā(t)) ≤ Cν(K+1)E.
3. G(ν_1λ) ≥ cν_1²α^p, so |{ā(t) ≥ ν_1λ}| ≤ Cν_1^{−2}να^{−p}(K+1)E.
4. Where ā(t,x_j) < ν_1λ, Chebyshev's inequality in x_k shows that a ≥ λ on a proportion of at most ν_1 of the x_k, while b does not depend on x_k.
   So this part of {a ≥ λ, b ≥ λ} has measure at most ν_1|{b ≥ λ}| ≤ Cν_1α^{−p}KE.

The total is Cν_1α^{−p}(K+1)E: a power gain, linear in K. The argument shows what each hypothesis is for: lightness in the direction e_j and
t ≥ r_+^{−2} in step 2, small label cubes for the invariances, k ≠ i in step 4. In the real situation the invariances hold only up to the relative
error Cα^{−1}. The mean over x_k can then be taken only over a length L√t, L a small power of α, which is what the stretched flow Δ_y does; and t
depends on x, which is what the hitting lemma is for.

## 8. Numerical and symbolic checks

Scripts and outputs are in `checks-dimension-3/audit-1`. They support the audit; no step of it rests on them.

| Script | Result |
|---|---|
| `check_identities.py` | (2.2), Lemma 4.3, the tiling and the affine map of Section 1: errors at rounding level. (4.2): relative error 8·10^{−9}. Lemma 2.6(a), (c): bounds satisfied. |
| `check_lemma52.py` | The quadratic form of Lemma 5.2 on the constraint (5.2), with the error term, is positive for 20000 random jets each at q = 1.1, 1.5, 1.9. Without the error term its smallest eigenvalue is −0.375. The formula for (∂_t−Δ)Ψ agrees with finite differences to 5·10^{−4}. |
| `check_trees.py` | Lemma 4.2(b) and the induction of 7.1 on random, spine-like and uniform trees: all bounds satisfied. |
| `check_exponents.py` | Exact rational arithmetic for p = 2+k/200, k = 1,...,399: all exponent inequalities of Sections 5, 8.1, 9 and 10 hold with positive margin. |
| `check_hitting.py` | Largest Σ\|B_l\|/Q found: 1.41 in dimension 1 and 1.29 in dimension 2; the proof gives 2.16 and 2.33. |
| `break_lattice.py`, `break_lemma41.py`, `break_lemma41_gain.py`, `break_lemma41_scales.py` | See Section 6. |

## 9. Interfaces with the other sections (read, not audited)

* **Section 9.2 → Proposition 5.1.** The label cubes have side r_0 ≤ α^{−1}; r_+ ≤ r_0; the time 4^{k_1}t is ≥ t ≥ r_+^{−2} and is the same for F' and
  G'; λ = α^{2−2c_5}; after normalisation β' = 2β/m_w ≤ 2α^{−c'−1} ≤ α^{−c'}. All hypotheses hold.
* **(8.4) → lightness.** The slabs are removed from the finest scale upwards, so what remains after the scale r is light at all scales up to r, with
  slabs of the directions |D−e_j| ≤ κ_1 and of widths in 2^ℤ∩[s/8,r]. This is the definition in line 160.
* **Section 9.3.** Lemma 3.5 is used with cubes of side r_+ and labels at distance ≤ r_−/8 from them; Case 3 of Section 3.5 is used with one common
  w_0. Both are covered.
* **(S1) and (S2).** Sections 3 to 5 use only (S1), through Lemma 2.6(b), (c). (S2) enters in the second sentence of Lemma 2.6(a), which is needed
  in Section 8.2 (line 575), and in the proof of Proposition 7.2 (line 541).
* **Appendix B → Definition 2.3.** The families 1 and 3 get C = 1 and the two minors ≥ b_*; the family 2 gets C_2 = R, which may be tiny. Sections 3
  to 5 use only C_2 ≤ 1.
* **Section 10** needs c_1 ≤ pc_0/3; true since c_1 = c_0/3.

## 10. Earlier or simultaneous work

I found no earlier or simultaneous proof of decoupling without loss in R³ for the range 2 ≤ p < 4, or for any p > 2 outside this project (its own
earlier result is p < 3+ε_0). I searched arXiv and Hexagon through their public interfaces, both repeated on 30 December 2026, GitHub through its
repository search, and Zenodo only by web search, because its site does not allow automated search. All 2026 items below are preprints without peer
review.

* BD, after inequality (3): a constant for p below the critical exponent "is indeed known when n=2 and p≤4, but seems to be in general an extremely
  difficult question".
* J. Du, arXiv:2612.14426v1 (9 December): constant loss for the parabola in R², 2 ≤ p < 6. J. Du, arXiv:2612.33886v1 (21 December): loss
  (log N)^{1/6} at p = 6. Neither treats R³, and his public decoupling drafts on GitHub (16 November 2026) treat only the parabola.
* X. Lai and S. Xu, arXiv:2612.26385v1 (16 December), Theorem 1.1: order (1+log N)^{1/4} for the paraboloid in R³ at p = 4. No statement for p < 4
  with a constant.
* I. Oliveira and J. Ramos, arXiv:2612.38022v1 (22 December): the same upper bound at p = 4. Their first conjecture includes a constant for all
  2 ≤ p < p_c(d). So the statement of Theorem 1 was still a published conjecture on that day.
* K. Yang, arXiv:2612.31158v1 (18 December), Z. Wang, Hexagon 2612.09439v2, and L. Wei, arXiv:2612.43362v1 (27 December): exponential sums on tori,
  not decoupling.
* P. Cherevan, arXiv:2510.20834v1 (14 October 2025), also Zenodo, doi 10.5281/zenodo.17258980. I read Theorem 8.1: an L⁶ estimate on a small
  space-time cylinder in R×R³ for caps of radius λ^{−2/3}. It is a different statement.

## 11. What this audit does not cover

* Proposition 2.4 (Appendix B) and Theorem 9.1 (Sections 6 to 9, Appendix A) were taken for granted in the verdict. My readings of them are no
  substitute for the two other audits.
* This is the work of one reader (an AI system). Nothing was formally verified, and all computer checks except the exponents are floating point
  experiments.
* The behaviour of the constant as p → 4 or p → 2 was not examined.
* I read the project's own comments (`LITERATURE_CHECK.md`, `AUDIT_OF_NOTE.md`) only after I had formed my opinion. I did not read the other two
  audits of this object.
