*Report of an independent AI agent (Grok Bot using Grok Build) on the version of the paper with the hash given below. The remarks L1 to L8 are carried out in the present version of `papers/p403-bourgain-spencer-finite-range.tex`. No human has checked the report.*

# AUDIT of the paper `p403-bourgain-spencer-finite-range`

Referee: one AI agent, 30 December 2026.
Object: `p403-bourgain-spencer-finite-range.tex`, 1617 lines, sha256 `fbd879a9c0c6704465462bc548ba775a3821df4ead7ac4df8eb56b1d5d0cdb11`; the PDF (35 pages) has sha256 `1069b0dabe3bb0bb5f952f2f7b281f6bfed7f78f43e249e0982a35f5be325c61`.
"Line n" is a line of the .tex file. Lemma and equation numbers are the printed ones.

## 1. Verdict

| Statement | Verdict |
|---|---|
| Theorem 1 (expansion on Z^d with one logarithm) | VALID |
| Theorem 2 (homogenized equations on Z^d) | VALID |
| Theorem 3 (the logarithm is necessary) | VALID |
| Theorem 4 (kernel bound on all of Z^d, power 4d+11 of the logarithm) | VALID |
| Theorem 5 (R^d: expansion with one logarithm, homogenized equations, odd correctors) | VALID |
| The paper as a whole | VALID WITH MINOR FIXES |

I found no gap and no wrong estimate. The fixes are eight remarks on credit, wording and literature (Section 2). None of them touches a proof or a statement of a theorem.

## 2. Findings

All are minor. The order is by importance.

**L1. Credit to Hu for the odd correctors (lines 169, 171, 190-203, 1000, 1017). Should be fixed.**
Theorem 5 contains the symmetry B_α^T = (-1)^{|α|} B_α and the statement ∇v_m = 0 for odd m. For Gaussian media the second statement is part of [Hu26a, Theorem 1.1] ("Moreover, ∇v_{2j} = 0 for 1 ≤ j ≤ d", in the numbering v_1, ..., v_{2d}), and the symmetry is used there in the proof (Section 5, after Proposition 5.2). The argument is the same. The paper lists carefully what it takes from Hu (Section 1.4) but does not mention this.
Proposed sentence at the end of the first paragraph of Section 1.4: "For Gaussian media the symmetry B_α^T = (-1)^{|α|} B_α on R^d and the vanishing of ∇v_m for odd m are also contained in [Hu26a, Theorem 1.1 and Section 5]; the proof is the same."

**L2. Lower bound of Bhagwati and Lemm (line 182). Should be made precise.**
The paper says "For small δ they also prove the lower bound c_d v² δ⁴ |x|^{-3d} for the kernel". [BL, Proposition A.1] states it for 0 < δ < c_d v² and |x| ≥ R_d only.
Proposed text: "For 0 < δ < c_d v² and |x| ≥ R_d they also prove the lower bound c_d v² δ⁴ |x|^{-3d} for the norm of the kernel, where v = Var(σ(0)) [BL, Proposition A.1]."

**L3. Two meanings of "refereed" (lines 66, 186, 1577, 1579 and the bibliography). Wording.**
In "Provenance" AI agents "refereed" the proofs; two lines later the paper is "unrefereed". The manuscripts of Hu, Jin, Bhagwati-Lemm and Conlon-Dabkowski are called "not refereed". For Jin's manuscript the problem page of the repository where it was submitted (problem 453, "last checked 2026-12-23") shows the status "solved" on the basis of an "independent AI proof audit", so in the first sense it is refereed too.
Proposal: write "not peer reviewed" for the five manuscripts and for the paper itself, and "checked line by line" for the work of the AI agents.

**L4. Date of [GO15] (line 1601). Trivial.**
"arXiv:1510.08290v3, 2015": version 3 is of 4 May 2016 (version 1 is of 2015).

**L5. Provenance (line 1577). To be updated.**
The last sentence "These two changes were checked only by the AI agent that wrote the paper" is no longer true after this audit. Proposed: "These two changes were checked by the AI agent that wrote the paper and by a sixth AI agent, which checked the whole paper line by line; it found no gap, and its remarks on credit, wording and literature are taken into account here." Also "generated using Grok Bot using Grok Build" (lines 66, 1577) should be one clear phrase.

**L6. Abstract, statement of the conjecture (line 66). Optional.**
"says that ... the symbol B(p) has an expansion of order 2d at p = 0" can be read as an error O(|p|^{2d}), which is false in general by Theorem 3. The conjecture quoted at lines 86-91 has the error O(|p|^{2d-η}) for every η > 0. Proposed: "... has an expansion at p = 0 with an error O(|p|^{2d-η}) for every η > 0".

**L7. Two references that could be added (lines 182, 193). Optional.**
M. Keller and M. Lemm, *Asymptotic expansion of the annealed Green's function and its derivatives*, arXiv:2107.11583v1 (24 July 2021), Math. Res. Lett. 32 (2025), no. 1, 269-291: large-distance expansion of the averaged Green function at small contrast for d ≥ 3. It is cited by Bhagwati-Lemm, by Hu and in NOTE-1-FIRST-PROOF.md. (I read only the abstract; the journal data are from Crossref.) Also, the estimate of Josien and Otto (line 193) is mentioned without a reference; Hu cites J. Funct. Anal. 283 (2022), 109594, arXiv:2005.08811v1 (not read by me).

**L8. The average of u (lines 66, 78-81). Cosmetic.**
u is unique only up to a constant, so E u needs a normalization, or is meant through E∇u. One half-sentence is enough: "here ∇E u stands for E∇u". Also, C_0 denotes three different things (the convolution kernel in lines 177 and 186, the constant of locality from line 350 on, a constant in Lemma 3.5); harmless.

## 3. What I did

1. Six complete passes over Sections 2-9 and five over Section 10 and the introduction. The first three passes of Sections 2-9 and the first two of Section 10 were made before I opened any note or report. Every displayed formula and every "indeed / hence / similarly" was re-derived.
2. Own second derivations of the three key steps (Section 7 below).
3. Numerical tests of all exact identities on a torus with a dependent random field, also at complex contrast, and some Monte Carlo illustrations (Section 11).
4. Comparison of all statements about the literature with the open versions of the cited papers (Section 10).
5. After that, comparison with NOTE-2-SECOND-PROOF.md, NOTE-1-FIRST-PROOF.md and AUDIT-1, 2, 3 (Section 12).

## 4. Item 2(a): Theorem 5 on R^d with one logarithm

**Is every operator that is measured in Hilbert-Schmidt (HS) norm locally HS, with the right power of the scale?** Yes. This is the complete list for Sections 2-8 (Sections 9 and 10 are on Z^d, where blocks are matrices).

| Where | Operator | Why HS on a unit cell | Bound |
|---|---|---|---|
| Lemma 2.4(ii), (iii) | S_r R S_r', L/4 ≤ r, r' ≤ L | two factors S_r 1_□ of HS norm C L^{-d/2} by (2.6); R bounded with weights | C L^{-d} e^{-c\|x-y\|/L} |
| Lemma 3.2 | Z_L, Z_{L,V} | r = r' = L/2 | C_2 L^{-d} |
| Lemmas 3.4, 5.1 | Ψ = A* S_r, 𝔸* S_r, r ~ L' | multiplier with Gaussian symbol, (2.8) | C L'^{-d} |
| Section 4.1 | G^y = W_L S_{L/2} Ψ 1_□, ζ^y = S_{L/2} G^y | bounded times HS | (4.4) |
| (4.2), (4.3) | Θ(x,y) = (G^x)* Γ G^y, tr[(G^y)* Π G^y] | product of two HS operators; positive trace class operator | (4.3) |
| Prop. 4.2 | tr(1_□ Ψ* S_{L/2} K_j S_{L/2} Ψ 1_□) | second formula of (2.2), positive multiplier with integrable trace | C δ L''^{-d} |
| Lemma 5.2 | Y_j = S_{L_j/2}(N_j - E N_j)S_{L_j/2} | Lemma 2.4(ii) at the scale L_{j+1}; r = L_{j+1}/4 is the admitted borderline | C L_j^{-d} |
| Prop. 6.3 | S W S = S_{√3L/2} Z_L S_{√3L/2}; Ũ = U_L S_{√3L/2} | composition; (2.2), \|U_L\| ≤ 1/λ | L^{-3d/2}; Σ_y\|Ũ(y,z)\|² ≤ C L^{-d} |
| Lemma 7.1 | H̃_i = S_{L/2}^{-2} H_i | \|H̃_i\| ≤ ν_i e^{-(3/2)L²\|ξ\|²}, (2.2) | Σ_u\|H̃_i(u,z)\|² ≤ C ν_i² L^{-d} |
| Prop. 7.3, links | Π_• = S_{√(3/2)L}T_{√3L}, Π̂_•, S_{L/2}D'S_{L/2} | (2.8); Lemma 2.4 at the scale 2L with r = L/2 = (2L)/4 | order 0 |
| Prop. 7.3, conclusion | E[N^♮], Σ^♮, Σ̂^♮ and S_{L/2}²A^{-1}𝒟_L (♮: smoothed by S_{L/2} on both sides) | sums and products of the kernels above; Lemma 7.1 | L^{-2d}, L^{-2d}, L^{-2d}, L^{-3d} |

T_L, D_L, M_L, W_L, C_L and C̃_L are in general not locally HS on R^d. I checked that they occur only in operator norms (Lemma 2.4(i), (iv), Lemma 6.2, Prop. 6.3) or after smoothing by S_{L/2} on both sides. Of Γ_j, N_j and E_L, too, only operator norms or smoothed blocks are used.

**Smallest scale.** All scales are ≥ 1 and the smoothing radius is never smaller than 1/4 of the scale; at the bottom one has Y_{-1} = Z_1 = S_{1/2}W_1S_{1/2}. Scales below 1 never enter. The heat kernel at small times enters only in T_L, i.e. in Lemma 2.3. There the commutator with the weight gains a factor |x-y|, Lemma 2.2(c) gives C t^{-1/2} on R^d, and ∫_0^{2L²} t^{-1/2} dt = 2√2 L converges at 0. The condition κ/L ≤ 1/(2τ) holds because τ ≤ √2 L and κ ≤ 1/4. The limit δ → 0 is right: the weights are bounded, so the conjugated operators converge strongly, and the norm is lower semicontinuous. On Z^d the case t < 1 is covered by τ = 1.

**Trace arguments.** (2.2) is right: Σ_m |ψ̂_m(p)|² = ‖e^{ip·}‖² = 1 on a cell of measure 1; the second formula is the first one for R^{1/2}. In Prop. 4.2 the exchange of E, trace and the p-integral concerns non-negative quantities (Tonelli). In (4.2), Lemma 5.2(b) and Lemma 7.1 only the Cauchy-Schwarz inequality for HS operators is used. In Lemma 7.1 the sum over u, u', w, w' converges absolutely, because u and w' run over finite sets and H̃_1(u,·), H̃_2(·,w') are square summable; so expectation and sum may be exchanged.

**Measurability.** Ω is a closed subset of L¹_loc, hence Polish. If b_i → b in Ω, then 1_V b_i → 1_V b strongly (subsequences and dominated convergence), and products and uniform limits keep this. So the blocks are measurable maps into a separable Hilbert space, and F_V-measurable if only 1_V b occurs. The transfer of (S) and (F) from a jointly measurable field to its law on Ω is right (Fubini; joint moments of bounded variables determine the joint law).

**Symbols.** Lemma 2.4(iv), (v): see Section 6. Together they give all derivative bounds on R^d. The symbols of M_L, C̃_L, T_L, A and Π are smooth, also at p = 0, so the use of p = 0 in Prop. 4.2 and Section 8 is right. The functions n(p), U_L, H_L are not continuous at p = 0 and are used only as bounded multipliers.

**Does something use that Z^d is discrete?** Not in Sections 2-8. The only separate arguments are Lemma 2.2, Lemma 2.4(v), the passage from polynomials in p to polynomials in ξ (line 992, not needed on R^d) and the trivial region |p| > γ_0, where |B| ≤ 1 and the polynomial is ≤ C|p|^{2d}. Discreteness is used only in Section 10 (S_i^{-1} is bounded, point values), which is about Z^d.

**The class f ∈ H^{2d}.** Enough: |Ĝ_m| ≤ C|ξ|^m |f̂_1| with m ≤ 2d-1, so all G_m are in L²; the remainder needs exactly ‖(1-Δ)^d f‖. For |ξ| ≥ 1 one has |r_m| ≤ C|ξ|^{2d-m}, because |B| ≤ 1 and the polynomial has degree < 2d-m.

So Theorem 5 holds with one logarithm as stated.

## 5. Item 2(b): Theorem 4 in its new form

**Lemma 10.2.** Right. F(t) = e^{tφ}Be^{-tφ} is entire, since φ is bounded; ‖F(t)‖ ≤ C_0 for |t| ≤ 1, since Re(t)φ is admissible and e^{i Im(t)φ} is unitary; F(t)-B vanishes at t = 0 and is bounded by 2C_0; the Schwarz lemma gives 2C_0|t|. With t ≤ (4C_0C_0')^{-1} the Neumann series gives the bound 2C_0'. The constant c_3 = λ²c_1/36 follows with C_0 = 9/λ and C_0' = 1/λ.

**Lemma 10.3.** Right. In (b) one needs 2c_3 ≤ 1 and L_j ≥ 2L_i. In (c) I used S_r = S_{r/√2}² and τ = max(1, r/√2) ∈ [L/(2√2), L].

**Proposition 10.4.** Recomputed step by step.
- (10.4): (4.1) with θ = 1/2 and f_m ≤ C L^{-d/4} give L^{-9d/8}; the weight needs 4c_3 ≤ c_2/4, true since 4c_3 = λ²c_1/9.
- (10.5): 17d/16 - 9d/8 = -d/16, so P(X_l > 1) ≤ C_m L_l^{2d - dm/16} for all m.
- (10.6): -17d/8 + 2d = -d/8 for the squares, hence L_l^{-d/16}.
- (10.7): -9d/8 + d = -d/8; Ξ_l is deterministic, so the bound also holds for random g.
- (10.8), (10.9): exact; the bracket at line 1292 is -T_iΞ_i. Also tested numerically.
- Step 3: S_{l+1} = S_l S_{√3L_l}, S_{√3L_l} = S_l S_{√2L_l}, √2L_l ∈ [L_{l+1}/2, L_{l+1}]; for l > i, S_i^{-1}S_l = S_r with r² ≥ (3/4)L_l². (10.10) follows, all ν_i are finite, and the absorption for i ≥ i_0 ≥ i_* is right.
- P(i_0 > i) ≤ C_m L_i^{-m}, so all moments of r_* are finite. The exceptional event depends neither on g nor on k. The case k < i_0 and Step 4 (from S_k to S_{L_k/2}) are right.

**Lemma 10.5.** Right: Π_i = S_{L_i/2} n_i S_i with n_i = S_{√3L_i/2}T_{√3L_i}; Lemma 2.4(ii) applies to n_i because √(3/8) > √3/4; the sum over i is (10.2).

**Lemma 10.6.** Right. The symbol of H' satisfies |∂^α H'(p)| ≤ C_α|p|^{-|α|}e^{-c'L²|p|²}. The low frequencies |p| ≤ 2/|x| (and 2/|x| ≤ 2 < π) give |x|^{-d}; d+1 integrations by parts on the rest give |x|^{-d-1}·|x|.

**Proposition 10.7, Lemma 10.8, Lemma 10.9.** Right. (a): Efron-Stein with 2m-th moments. (b): L^{-d}·L^{-2d}·L^d = L^{-2d} and the square of the ℓ¹ norm of ϖ_L. (c): L^{-d}, L^{-3d/2}, L^{-3d/2}, L^{-2d} for v, QZ_Lv, v', Z_Lv', and the ℓ² norm L^{-2d+d/2}. Lemma 10.8: exact, tested numerically. Lemma 10.9: log^{2d}·log² = log^{2d+2}.

**Choice of one scale L for each x.** L is the largest dyadic number with 40ℓ ≤ |x|, ℓ = A_1 L log(2L). A_1 is chosen after c_1, c_4 and the constant c of (10.17), and none of these depends on A_1, so there is no circularity. L ≥ L_* holds for large |x|; bounded |x| is trivial.
- Localization: ‖1_{|y|>ℓ}χ_0‖ ≤ C ℓ^{-d}log^{2d+2} ≤ C L^{-d}log^{d+2}; the cost is L^{-3d}log^{d+4}.
- Chain: ℓ + 5√d L + 16ℓ + 2ℓ ≤ 24ℓ < 40ℓ. The components lie in balls of radius ≤ 13ℓ and ≤ 14ℓ, so 15ℓ is enough.
- Partitions: I listed all partitions of {1,...,4} and {1,...,5} without singletons and with 1 and n in different blocks. The survivors are exactly 13|24, 13|245, 14|235, 25|134 and 35|124; the cancellations for 12|34, 12|345 and 123|45 are right, and so are the reasons for the vanishing of the subtracted products.
- Error of the replacement of W_{V_i} by W_L: L^{-20d}(Cℓ)^{10d} ≤ C L^{-4d}.
- Sums: |I| = 2 gives log⁵, |I| = 3 gives ℓ^d log⁶ = L^d log^{d+6}. Totals: L^{-3d}log^{10} for n = 4 and L^{-4d}·L^d·log^{d+11} for n = 5.
- |x|/log|x| ≤ C L gives the power 3d + d + 11 = 4d + 11. Then Σ|x|^{2d-η}|A(x)| < ∞, hence B ∈ C^{2d-1,1-η}.

The remark that -3d is optimal in this class (line 162) is right: otherwise B would be C^{2d}, and its Taylor polynomial in ξ would contradict (1.8).

## 6. Item 2(c): Lemma 2.4(iv), (v), Lemma 3.5, Section 9

**Lemma 2.4(iv).** Right on Z^d and R^d. The factor e^{i v̄·x} stands in the conjugate-linear entry, so m_v is holomorphic in v. On Q_k × Q_l the weights are at most e^{2√d L|v| + L|v||k-l|}, and |v| ≤ c_0/(2L) leaves e^{-c_0|k-l|/2}, which is summable. So ‖M_v‖ ≤ C'. A bounded, weakly holomorphic family is norm holomorphic, and Cauchy's estimates give ‖M^{(α)}‖ ≤ C'(C''L)^{|α|}α!. For real v, M_v is the multiplier with symbol M(·+v), so the M^{(α)} are multipliers and are the distributional derivatives of the symbol; bounded derivatives of all orders give smoothness. For L-local multipliers one needs dist(Q_k,Q_l) ≥ L(|k-l|/√d - 1), which is right.

**Lemma 2.4(v).** Right. |M(x,0)|² = ∫|k(w)|² Π_j(1-|w_j-x_j|)\_+ dw is the autocorrelation of the cell, and Σ_{e∈{0,1}^d} Π_j(1-|s_j-e_j|) = 1 on the cell. So the L² norm of k on a cell is controlled by 2^d neighbouring blocks, and Cauchy-Schwarz in each cell gives the weighted L¹ bound.

**Lemma 3.5.** Right, with the explicit constant C_0.
- Increments: ‖Y_{z,k}‖ ≤ 2φα_z and ≤ 4C_0α_z 2^{-(k-1)d/θ}. With min(s,t) ≤ s^{1-θ}t^θ this is C φ^{1-θ}α_z 2^{-kd}, where C contains (4C_0)^θ. For k = 0 one uses φ ≤ 1.
- Diameter of the cell: the points of B(z,R_k) have distance ≤ R_k + √d from z. Cubes with indices in one class mod k_0 have distance ≥ (k_0-1)R_k. So the balls have distance ≥ (k_0-3)R_k - 2√d ≥ ρ + 1, because k_0 = ⌈ρ+2√d⌉+4 and R_k ≥ 1.
- Each cube has at most (2R_k)^d points; the factor (2^kL)^{d/2}2^{-kd} is summable in k.
- (3.6) for Hilbert-valued variables: symmetrization, Khinchine for each coordinate, triangle inequality in L^{m/2}. Right for all m ≥ 2.
- Only (F) for finitely many sets is used.

**Section 9.** I checked the whole section, in particular the order of the choices.
- Lemma 9.1. The exact identities use only products and adjoints, so they hold with R^♯(𝔷) = R(𝔷̄)* instead of adjoints; b^♯ = b. I tested all of them numerically at 𝔷 = 0.7e^{1.1i}. The bounds hold: ‖T_Lb‖ ≤ 1/4 with weights, resolvent 4/3, D_L 2|𝔷|, W_L 4|𝔷|, |A-1| ≤ σ, |Γ| ≤ 2S_L², |1-S'²μ_+| ≥ 3/5, ‖A_𝔷‖ ≤ 1/7.
- Order of the constants: first m = 2, θ = 1/8, which fixes δ_0 and 𝔷_0 = min(δ_0, 1/8), depending on d only. Then f_2(L) ≤ C L^{-5d/16} from ℓ_0 = 1. Then f_m ≤ f_2^{2/m} gives a starting scale for every m, η with the same 𝔷_0. No circularity, and no constant depends on the law of β.
- Analyticity of B_α(𝔷): convergence in norm uniformly in β; symbols continuous in p; difference quotients uniform in 𝔷; T_L(0) = 0. Right. One exceptional null set of p serves all 𝔷.
- (9.1) comes first and gives the absolute convergence of the sums in Lemma 9.2(a). For k ≤ 3 every term with x ≠ y vanishes; for k = 4 only (u_1,u_2) = (y,x) survives, with Ξ = v². Checked by hand and by exact enumeration of 2⁹ configurations.
- Lemma 9.2(b): the ratio of the moments of e·ϑ is (2d+1)/(3d), so κ_d < 0 for all d ≥ 2, since 2(2d+1) > 3d. Sums are compared with integrals with bounded errors, uniformly in e.
- Proof of Theorem 3: R^{(0)} = ... = R^{(3)} = 0 by uniqueness. R^{(4)} + v²(Ĝ-τ) is a polynomial in p and ξ(p) which is O(|p|^{2d}log), hence O(|p|^{2d}). The orders k ≥ 5 give C''𝔷⁵|p|^{2d}(1+log(1/|p|)). C', C'' depend only on d, and δ_0 = min(𝔷_0/2, ϰv²/(2C'')) depends only on d and v. Right.
- (1.9): the terms with m ≥ 1 are O(|p|^{2d}) because of |Ĝ_m| ≤ C|p|^m|f̂_1|; n(p) = ie + O(|p|); the rescaling and the positivity of the integral over 1 ≤ |p| ≤ 2 are right.

## 7. Item 2(d): own second derivations of the three key steps

### 7.1 Change of scale (Lemma 3.3)

Let Π = T_{L'} - T_L ≥ 0 and F(X) = X(1-ΠX)^{-1} = (1-XΠ)^{-1}X. Since 1 - T_{L'}b = (1-ΠD)(1-T_Lb), we get D' = b(1-T_Lb)^{-1}(1-ΠD)^{-1} = F(D). So the change of scale is a Möbius map, independent of b. For such maps

F(D) - F(M) = (1-MΠ)^{-1} W (1-ΠD)^{-1},  (1-ΠD)^{-1} = (1-ΠM)^{-1} + (1-ΠD)^{-1} Π W (1-ΠM)^{-1}

(multiply out; W = D-M). With A = (1-MΠ)^{-1}, A* = (1-ΠM)^{-1}, F(M) = AM and (1-ΠD)^{-1}Π = Π + ΠD'Π = Γ this is

D' = AM + AWA* + AWΓWA*,

the Taylor formula of second order for F at M with an exact remainder. The expectation of the linear term is 0, which gives (3.5). From D' = D + DΠD' = D + DΠD + DΠD'ΠD and D' ≥ 0 the monotonicity D' ≥ D + DΠD follows. The bound for A follows from the rank-one structure ΠMΠ = σμΠ and σμ ≤ S_L²μ ≤ q.

### 7.2 The recursion, started by monotonicity (Section 4)

I replace the martingale decomposition of Lemma 3.5 by one truncation.

*Truncation.* Let κ ≥ 1, R = κL, φ = f_m(L). Put Z^R(z,z') = Z_{L,B(z,R)}(z,z') - E Z_{L,B(z,R)}(z,z') for |z-z'| ≤ R and 0 otherwise. By Lemma 3.2 |Z_L - Z^R|(z,z') ≤ C L^{-d}e^{-cκ}e^{-c|z-z'|/L}, so ‖Z^R(z,z')‖_m ≤ C L^{-d}(φ+e^{-cκ}). The Z^R(z,·) are centred, and exactly independent for points z with mutual distances ≥ k := ⌈2R+2√d+ρ⌉+1.

*Sums.* If X_z is centred and F_{B(z,R)}-measurable, split Z^d into the k^d classes mod k. In each class (3.6) applies. Cauchy-Schwarz over the classes gives ‖ΣX_z‖_m ≤ C_m R^{d/2}(Σ‖X_z‖_m²)^{1/2}.

*One step, L' ≥ 2L.* Let ζ_z = Σ_{z'}Z^R(z,z')Ψ(z',y). Then ‖ζ_z‖\_m ≤ Cκ^P(φ+e^{-cκ})L'^{-d}⟨z-y⟩\_{L'}^{-n} and |ζ_z| ≤ C L'^{-d}⟨z-y⟩\_{L'}^{-n}. The linear term Σ_zΨ*(x,z)ζ_z is ≤ Cκ^P(φ+e^{-cκ})(L/L')^{d/2}L'^{-d}, and replacing Z^R by Z_L costs C e^{-cκ}L'^{-d}. For the quadratic term, |Θ| ≤ (2λ)^{-1}(Y^x+Y^y) with Y = Σ|ζ_z|² up to C L'^{-d}e^{-cκ}; here E Y ≤ Cκ^P(φ+e^{-cκ})²L'^{-d}, and ‖Y-EY‖\_m ≤ C R^{d/2}(Σ(2‖ζ_z‖\_∞‖ζ_z‖\_m)²)^{1/2} ≤ Cκ^P(φ+e^{-cκ})(L/L')^{d/2}L'^{-d}. With κ = C log(2/φ) (φ ≤ 1), so that e^{-cκ} ≤ φ²,

f_m(L') ≤ C_m log^P(2/φ) [ (L/L')^{d/2} φ + φ² ],  φ = f_m(L).

This is Prop. 4.1 with logarithms instead of φ^{-θ}. With L' = φ^{-2/d}L one gets f_m(L') ≤ φ^{2-ε} for small φ. So ψ = log(1/φ) grows by the factor 2-ε per step, while log L grows by (2/d)ψ; summing the geometric series, φ_k ≤ (ℓ_k/ℓ_0)^{-(d/2)(1-ε)}. This is Prop. 4.3.

*Start.* At p = 0 all Π vanish (T_L(0) = 0). So (3.3) gives tr M_{ℓ_{j+1}}(0) - tr M_{ℓ_j}(0) ≥ tr K_j(0), K_j = E[W_{ℓ_j}Π_jW_{ℓ_j}], with 0 ≤ tr M ≤ dq/λ. Among J consecutive scales ℓ_j = Λ^j one has tr K_j(0) ≤ C/J. The symbol K_j has the Lipschitz constant CΛℓ_j. One goes on to L'' = Λ²ℓ_j. Then Ψ lives on |p| ≤ 1/L'', where K_j ≤ C(1/J+1/Λ); the rest S_{Λℓ_j}² of Π averages ζ over the scale Λℓ_j and costs Λ^{-d} by independence. So E|Θ| ≤ C(1/J+1/Λ)L''^{-d}, and the linear term is ≤ CΛ^{-d}L''^{-d} in L². In this argument the extra factor Λ is needed: at L' = Λℓ_j the Lipschitz bound would only give O(1). The L^m bound follows by interpolation with the deterministic bound. The scale depends on the law, but it is ≤ Λ^{J+1}.

### 7.3 Comparison of scales (Section 7)

*(i) A discrete identity.* The exact C_L satisfies C' - C = C'ΠC (from A = C_L(1-T_LA)). Inserting C̃ = C - E one gets

D_L^{cmp} = (1+C'Π)E_L - E_{L'}(1-ΠC) - E_{L'}ΠE_L  (D_L^{cmp} is the 𝒟 of line 869).

This shows again that the difference is O(L^{-2d}) for |p| ≤ 1/(2L), but it gives no derivatives.

*(ii) The infinitesimal version.* Let s = log L and let a dot be ∂_s. Then Ṫ = κK with κ = 4L²|ξ|²e^{-2L²|ξ|²}, Ḋ = DṪD, Ṁ = MṪM + E[WṪW], Ẇ = MṪW + WṪM + (WṪW)°. Write H = ηK, η = S²/(1-S²μ), and ν = n*E[WṪW]n. From 1/η = S^{-2} - μ and μ̇ = κμ² + ν one gets η̇ = -κ(1+2μη) + η²ν, that is,

Ṫ + ṪMH + HMṪ + Ḣ = η²νK.

Differentiate C̃ = M + E[WHW] + E[WHWHW]. All terms with two and three factors W carry the bracket Ṫ + ṪMH + HMṪ + Ḣ in one link, and the terms with M outside add up to C̃ṪC̃ - ΣṪΣ, Σ = C̃ - M. So

∂_sC̃ - C̃ṪC̃ = -ΣṪΣ + E[W(η²νK)W] + E[W(η²νK)WHW] + E[WHW(η²νK)W] + E[(WṪW)°HWHW] + E[WH(WṪW)°HW] + E[WHWH(WṪW)°] =: 𝒬_L,

and for Ã = (1+C̃T)^{-1}C̃: ∂_sÃ = (1+C̃T)^{-1}𝒬_L(1+TC̃)^{-1}. Every term of 𝒬_L contains at least four fluctuation factors (ν contains two). I tested this identity numerically (error ≤ 3·10^{-13}, size of 𝒬 about 10^{-2}).

*Estimate.* S_{L/2}^{-2}Ṫ = 4L²ξξ*e^{-(3/2)L²|ξ|²} has order 0, so (WṪW)^♮ has order 2 and |η²ν| ≤ C L^{-d}S_L². By Lemma 7.1 all blocks of S_{L/2}𝒬_LS_{L/2} are ≤ C_nL^{-3d}⟨x-y⟩_L^{-n}, hence |∂^α𝒬_L(p)| ≤ C_αL^{-2d+|α|} for |p| ≤ 1/L. (Prop. 5.4 is stated for dyadic L; the proof with L_j = 2^jL_0, L_0 ∈ [1,2), gives it for all L ≥ 1.) Now integrate dL/L from 1 to γ_0/|p|. The Taylor coefficients of degree l < 2d converge with the error L^{l-2d}; the Taylor remainder of order 2d contributes |p|^{2d} for each unit of log L. This is one logarithm.

I found (ii) independently. It is the same as Section 5 of AUDIT-3, which I opened only afterwards.

## 8. Item 3: independence, constants, exceptional cases

**Independence in Theorems 1, 2, 5.** It is used at exactly three places: Lemma 3.5 (line 499), Lemma 6.2 (lines 773-787), Lemma 7.1 (lines 855-861), always for finitely many sets with mutual distances > ρ. The distances are right: (k_0-3)R_k - 2√d; ℓ/4 with ℓ > 4ρ; (13/16)ℓ - 2√d, (5/16)ℓ - 2√d and (3/8)ℓ - 2√d with ℓ > 16(ρ+√d). No spectral gap, no resampling, no concentration inequality for product spaces occurs in Sections 2-8. Section 9 uses i.i.d. values only in Lemma 9.2(a). Efron-Stein (Lemma 10.1) is used only in Section 10.

**Constants and their order.** C_1(d) → c_1 = min(1/4, λ/(2C_1)) → c_2, C_2 → C_\*(m,θ) → δ_0(m,θ) → δ in Prop. 4.2 → ℓ_0 ≤ C(m,η) → θ = 1/16, η = 1/64, θ' = 1/(32d) in Section 5 → constants C_{m,n} of the orders → γ_0 → the constants of Theorems 1, 2, 5. All depend only on d, λ, ρ (and m, n, η, θ). The scale ℓ_0 depends on the law but is bounded by such a constant. The constants of the orders depend on m, n; only finitely many of them are used for given α. No circularity. Section 9: see Section 6. Section 10: c_3 → C_3 → i_\* → r_\*(z); L_\*; then A_1.

**Exceptional cases.**
- d = 2: (5.2) needs (d-θ)(1-θ)³ > d/2; for d = 2 this is 1.596 > 1. The convolution of ⟨x⟩^{-d} with itself (Prop. 10.7(c)), the kernel of K, κ_2 = -π/2 and Lemma 9.2 are right for d = 2.
- p = 0: only smooth symbols are evaluated there; the final estimates are for almost all p.
- Small times: Section 4.
- Large ε: the theorems are for 0 < ε ≤ 1. Near ε = 1, log(2+1/ε) ≥ log 3 and the estimate is uniform. |ξ| ≥ 1 is handled by |B| ≤ 1.
- L = 1, ρ = 0, x = y, and |p| close to the boundary of the torus: checked, no problem.

## 9. Item 4: uniqueness, symmetry, odd correctors, hierarchy

- Uniqueness (line 998): right. ξ(p)^α = (ip)^α + O(|p|^{|α|+1}); the leading homogeneous part is o(|p|^k) on a set of full measure, so it vanishes. Only an error o(|p|^{2d-1}) is needed, so the B_α are determined by B, i.e. by the law.
- B_α is real because B(-p) is the complex conjugate of B(p). B_0 is symmetric with λ ≤ B_0 ≤ 1 as a limit along a set of full measure.
- On R^d B(p) is Hermitian and ip is imaginary, so B_α^T = (-1)^{|α|}B_α. On Z^d the relation is different, because the conjugate of ξ_j is -ξ_j/(1+ξ_j); the paper claims the symmetry only for R^d. Right.
- Odd correctors on R^d: for odd m the terms with even |α| ≥ 2 contain G_{m-|α|} = 0, and for odd |α| KB_αK = 0. Right.
- The scalar symbol m(p) is real and even; the terms of odd order vanish; the error O(|p|^{2d+2}log) is right.
- (1.6) is the hierarchy (2.2)-(2.3) of Duerinckx, Gloria and Lemm. Dictionary: ∇* = -∇·; v_m is their ũ^{m+1}; Σ_{|α|=k-1} B_α∇^α stands for their Ā^k∇^{k-1}; their right side is ∇·f, so f has the opposite sign in both equations. All signs agree. On R^d the B_α with odd |α| are antisymmetric and drop out, in agreement with the symmetrized tensors used there. The proof of (1.7) is Step 1 of their Proposition 2.1, as the paper says. The remark that the single equation of higher order is ill-posed is their Remark 2.2.

## 10. Item 5: abstract, introduction, literature, credit

**Abstract and introduction against the theorems.** No sentence is stronger than the theorem behind it, apart from the ambiguity L6. In particular:
- "bounded, non-constant β": Theorem 3 has values in [0,1]; the general case follows by 1-δβ = (1+δM)(1-δ'β') with β' = (β+M)/(2M), and dividing by 1+δM.
- "for no λ < 1 can the logarithm be removed": right, since 1-δ ≤ a ≤ 1 with arbitrarily small δ.
- "The conjecture holds for all symmetric fields on R^d with finite range of dependence": right; stationarity under all translations of R^d and measurability are stated, and the checkerboard is excluded correctly.
- The remark on Holroyd-Liggett colourings (line 103) is right: an injective function of such a colouring cannot be a finite-range function of i.i.d. variables, because on a line it would be a block factor.

**Literature.** I compared every statement with the open versions; all are correct at the cited places, up to L2 and L4.

| Source | Version | Checked |
|---|---|---|
| Bourgain | arXiv:1705.06174v1, 17 May 2017 | theorem; must be read modulo a Taylor polynomial |
| Duerinckx-Gloria-Lemm | 1903.05247v1, 12 Mar 2019 | Conj. 1.3 (word for word), Prop. 2.1 with footnote, (2.2)-(2.3), Rem. 2.2 |
| Kim-Lemm | 1804.10260v1, 26 Apr 2018 | Thms 1.1, 1.3, Rem. 1.2(ii) |
| Duerinckx-Lemm-Pagano | 2406.09909v1, 14 Jun 2024 | Sec. 2.2, 2.3 (quotation), footnote 2, Rem. 3.3, Thms 3.1, 3.2, Cor. 3.6 |
| Bhagwati-Lemm | 2612.20372v1, 13 Dec 2026 | Thm 1.1, Cor. 1.2, Prop. A.1 (L2) |
| Hu (finite range) | hexagon:2612.05308v1, printed date 20 Dec 2026 | Thm 1.1, Lemmas 2.2, 2.3, 3.1, 3.2, Prop. 4.5, Lemma 5.1, Sec. 4, 5 |
| Hu (algebraic decay) | hexagon:2612.05313v1, printed date 20 Dec 2026 | Thm 1.1 |
| Jin | GitHub, MColbrook/AIM, pull request 204, 27 Nov 2026 | Thm 1, Sec. 4.1 |
| Gu | 1601.07958v3, 3 Oct 2016 | Thms 1.4, 1.6 |
| Duerinckx | 2102.06319v2, 1 May 2023 | abstract (quotation), Thm 2, Sec. 2.1 |
| Conlon-Spencer | 1101.4914v1, 25 Jan 2011 | Thm 1.1 |
| Conlon-Dabkowski | 2610.01656v1, 1 Oct 2026 | Thm 1.1, Lemma 4.3, Sec. 5 |
| Armstrong-Smart | 1406.0996v3, 27 Jan 2015 | Sec. 3.3, proof of Thm 3.1 |
| Armstrong-Kuusi-Mourrat | 1602.00512v3, 30 Oct 2016 | Thm 2, Sec. 8 |
| Gloria-Otto | 1510.08290v3, 4 May 2016 | abstract, Thm 1 (L4) |
| Holroyd-Liggett | 1403.2448v4, 4 Jun 2015 | Cor. 5, Prop. 2 |

The journal data in the bibliography agree with Crossref.

**Novelty (line 188).** Searches on arXiv and Hexagon on 30 December 2026 showed no earlier or newer result of order 2d at general contrast for i.i.d. coefficients on Z^d or for non-Gaussian media on R^d. The sentence can stay.

**Credit to Hu.** Fair, and complete after L1. The paper names the scheme, the splitting of K, the exact formula, the bounds and the locality of D_L, the locality of the terms with two and three factors, the bound L^{-2d} and the passage to the expansion, each with the right number in [Hu26a]. The list of new points (lines 195-198) is accurate.
**Credit to Jin.** Fair: priority by about three weeks, the same class of media, the error O(ε^{2d-η}), a different method, and the bound with exponent -3d+η for coarse-grained operators are all mentioned.

## 11. Item 6: numerical tests (evidence, not proof)

Scripts are in the output folder.

- `test_identities.py`: torus Z_3², stationary field with dependent entries, L = 0.4, L' = 0.8, three seeds. Lemma 3.1, (3.3)-(3.5), Lemma 6.1, Lemma 7.2(a)-(d) with (7.1), the identity of 7.3(i) above, (8.2), (8.4), Lemma 10.8, (10.8), (10.9), (10.14): errors about 10^{-15}, with |W| about 1.
- `test_complex.py`: the same identities at 𝔷 = 0.7e^{1.1i} with ♯ instead of adjoints: errors about 10^{-15}.
- `test_flow.py`: the infinitesimal identity of 7.3(ii): errors ≤ 3·10^{-13}.
- `test_fourth.py`: exact enumeration of 2⁹ configurations: A^{(1)}, A^{(2)}, A^{(3)} are constant; the kernel of A^{(4)} is v²K(x)K(-x)K(x), error 1.7·10^{-17}.
- `test_log.py` (d = 2): (9.1) holds with bounded error·|x|³; the coefficient of |p|⁴log(1/|p|) in e^T(Ĝ-τ)e is about -2.63·10^{-4}, predicted -1/(384π²) = -2.64·10^{-4}.
- `test_scaling.py` (Monte Carlo, d = 2, i.i.d. edge conductances in {λ,1}): standard deviation of Z_L(x,x) times L³ (Prop. 5.4 predicts a bounded quantity), L = 1, ..., 5.7: 0.320, 0.286, 0.225, 0.210, 0.206, 0.203 for λ = 0.05; 0.85, 0.76, 0.60, 0.59, 0.60 (up to L = 4) for λ = 0.01.
- `test_remainder.py` (same model, 64², λ = 0.05): standard deviation of S_{L/2}N°S_{L/2}(x,x) times L⁴ (order 2 predicts a bounded quantity): 0.032, 0.029, 0.023, 0.023, 0.025, 0.025; E|𝒴g|²·L⁴ for plane waves with |p| ≤ 1/L (Prop. 6.3): between 0.004 and 0.016, without growth.

## 12. Record of the other statements

Everything below was re-derived and is right.

- Lemma 2.1: positivity by b^{1/2}(1-b^{1/2}KQb^{1/2})^{-1}b^{1/2}; the lower bound λ; E[a∇u] = B E[∇u].
- Lemma 2.2, (2.6)-(2.8): complex shift with cosh s - 1 ≤ s²; |∂_ih| ≤ 2h^{1/2}; L ≥ 1 is used for |β| ≥ 2.
- Lemma 2.3, (2.10): (1-λ)(1+λ/2) ≤ 1-λ/2.
- Lemma 3.1: D(q) has the symbol q(1-K) + q(1-q+qS²)^{-1}K. (3.2) and Lemma 3.2.
- Lemma 3.3: 1+q/λ² ≤ λ^{-2}. Lemma 3.4: 1-σμ ≥ λ, σμ = tr(ΠM).
- Section 4.1: S_L² = S_{L/2}S²_{√3L/2}S_{L/2}. Prop. 4.1: (1-θ/2)² ≥ 1-θ; both sums give L^{d/2}L'^{-3d/2}.
- Prop. 4.2: linear term δ^d; r'² ≥ (15/16)L'²; second part (L/L')^d; ℓ_* does not depend on m.
- Prop. 4.3: φ_{k+1} ≤ φ_k^{2-2θ}; Σ(2-2θ)^{-i} = 1/(1-2θ); (1-2θ)(1-θ) ≥ 1-3θ.
- (5.1), Lemma 5.1: Σ|A_i-1| ≤ λ^{-2}. Lemma 5.2(b): exponent -d+1/16 with θ' = 1/(32d), η = 1/64.
- Lemma 5.3, Prop. 5.4: both lines of (5.3), including the localization of the sums.
- Lemma 6.1, Lemma 6.2, Prop. 6.3: ‖𝒴g‖ ≤ C L^{-d/2}·L^{-d/2}‖h‖; d/θ = 2d for θ = 1/2 agrees with n = 2d.
- Lemma 7.1 (size and decay), Lemma 7.2, Prop. 7.3: Π_• = S_{√(3/2)L}T_{√3L}; S'⁴ ≤ S_L²S_{L/2}²; E_* has seven terms, each of total order ≥ 4; all blocks L^{-3d}.
- Section 8: (8.1)-(8.5), Prop. 8.1, Remark 8.2 (also the sign), proofs of Theorems 1, 2, 5.
- All cross-references point to the right statements; there are no undefined labels or citations and no overfull lines in the PDF.

## 13. Comparison with the notes and the earlier reports

- The paper is NOTE-2-SECOND-PROOF.md with these changes: unit cells and HS blocks, so that Z^d and R^d are treated together; Lemma 2.4(iv) by a holomorphic family of operators; Lemma 2.4(v); Lemma 3.5 for Hilbert-valued variables with C_0; Theorem 4 of the paper (Theorem 2 of NOTE-1-FIRST-PROOF.md) rewritten with the fluctuation bounds of Sections 4-5, Lemma 10.2 and symbol estimates in Lemma 10.6. I found no loss and no new error in the transfer. The kernel bound on R^d of NOTE-1-FIRST-PROOF.md (Theorem 4(ii)) is not claimed in the paper, and the paper says so (line 206).
- All corrections requested in AUDIT-1, 2, 3 that concern the paper have been made.
- The section "Provenance" agrees with these documents as far as it can be compared with them (but see L3, L5).

## 14. Limits of this audit

- One AI agent; no human has checked this report.
- The proofs in the cited papers were not refereed. The result of Josien and Otto, on which Hu's argument rests, was not opened; the paper only mentions it and does not use it.
- For published papers I compared the arXiv versions named in the bibliography, not the journal texts.
- Statements about the platform and about how the proofs were generated cannot be checked by me.
- Numerical tests are evidence only.
