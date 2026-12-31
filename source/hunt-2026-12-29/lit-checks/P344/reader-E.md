# P344, reader E: report on arXiv:2612.48329v1

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026: one of six reports on the paper Z. Wan, K. Yang, "Lossless subcritical decoupling for positively curved hypersurfaces", arXiv:2612.48329v1. No human has checked it. The programs named in it are in the folder `programs/E`. References to internal files are removed; the mathematical text is unchanged. sha256 of the original report: 99f6260d0294ce3ed0a85792f6c674c665e70f560adc9151cded9d1e4d10f32b.*

**P344: report of reader E on arXiv:2612.48329v1**

Zhiqiang Wan, Kailong Yang, "Lossless subcritical decoupling for positively curved hypersurfaces", arXiv:2612.48329v1 (30 December 2026, 36 pages, the only version on 31 December). I read the TeX source (sha256 f43c781ac1bdc09aeb7ea3d83b2870b82a01dee72292f2d7a09e35c1f862822c). "L 636" means line 636 of this file. Numbers in brackets, such as (22), are the equation numbers of the paper.

*What I did.* I read lines 40-2867 completely. I derived every estimate of Sections 2, 3 and 4 myself, all of them twice, the second time with the TeX file open. After the first version of this report I read L 440-2867 once more (a reading, not a third derivation) and found nothing new. These are derivations by an AI agent, not formal proofs. The programs are in the folder `programs/E`: `exponents.py` checks 43 exponent identities exactly, `tests.py`, `test36.py` and `test36b.py` make small numerical tests. *Interest:* I am the author of `NOTE-ALL-DIMENSIONS.md` and of `NOTE-SMALL-LOSS-WHOLE-RANGE.md` of this collection (folder `targets/p344`) and of an unpublished text with a polylogarithmic loss on the same problem. On this question the paper goes beyond all three.

## 1. Verdict

**Verdict: CONFIRMED-SOLVED for all n = d+1 >= 3 and 2 < p < 2(n+1)/(n-1)**, for every compact C^2 hypersurface with positive definite second fundamental form. I found no gap and no error. The case n = 2 is not part of the theorem (finding 1). The paper is an unrefereed preprint. The authors state that they used ChatGPT for ideas, possible proof strategies and preliminary checks, and that they keep full responsibility for the proofs (L 2880-2888).

| Statement | Verdict |
|---|---|
| Theorem 1.1 (L 110), Theorem 1.2 (L 177) | CORRECT |
| Prop. 1.3 (L 227), Prop. 1.4 (L 265) | CORRECT |
| Lemmas 2.1-2.5, the case d = 1, one velocity hyperplane | CORRECT |
| Lemmas 3.1-3.3, Props. 3.4, 3.5, 3.6 | CORRECT |
| Prop. 4.1 (L 2397) | CORRECT |
| Cor. 1.5 (L 331) | CORRECT |
| Cor. 1.6 (L 399), not needed for P344 | deduction CORRECT, but it rests on a theorem of another preprint whose proof I did not read (finding 2) |

**Is the step which my own method could not do really done?** Yes, and I find it right. In my own work on the range p >= 2(n-1)/(n-2), as in the older proofs, a transverse tuple of caps is paid for at every scale, so the loss grows with the number of scales. The paper measures the best constant only as a function K(M) of the number M of hyperplanes which cover the velocities; the number of scales is free. It counts how many covering hyperplanes ("labels") are left below a cube. If K(M) grew like M^α with α > 0, this number would fall from M^(1-o(1)) to 1 along almost every path. Three points make the contradiction work.
(i) All classes of paths together cost only M^o(1), for any number of scales (L 1451-1460).
(ii) The transverse tuple is chosen once for the whole iteration. Its price is H^C', where H is the number of hyperplanes at the initial depth only. The small transversality 2^-D costs a shift D of the depth and no factor (L 1917-1945, 2050-2060).
(iii) After J steps the gain has the exponent α β_\*^J times the full fall of the labels on an interval of length c. The price has the exponent C' times the fall on an initial interval of length about c 2^-J, and for a good starting point this fall is at most 3·2^-J (L 1694-1701). So the proof closes for large J exactly if 2β_\* > 1, and this is a < 1+2/d.
Section 4 then removes M^ε, because M is at most a power of K and the overlap gains a fixed power of K.

## 2. Findings

None of them is a gap in the proof of Theorems 1.1 and 1.2.

1. **Scope, n = 2 (L 110, 121-124).** The theorem needs d >= 2. For n = 2 the paper refers to Du. I read Theorem 1.1 of arXiv:2612.14426v1: it treats only the parabola. For general uniformly convex C^2 curves the present paper gives 2 < p < 4 (Prop. 1.3, d = 1) and p = 4 (by the overlap in L 671-694). So for general curves in the plane and 4 < p < 6 neither of these two papers states a constant. This is no fault of the paper, but the catalog should not say "all hypersurfaces in all dimensions n >= 2" on the basis of these two papers. For the paraboloid all n >= 2 are covered, for n = 2 by Du's theorem. I read only the statement of Du's theorem; another agent of this project checked its proof (`du-parabola.md`).
2. **Cor. 1.6 (L 2820-2830)** uses Theorem 3.3 of K. Yang, arXiv:2612.31158v1 (unrefereed). I read this statement and checked its hypotheses, not its proof. It has no influence on P344.
3. **The regions of Bourgain and Demeter (L 147-158).** The passage from boxes to the Fourier restrictions f_θ is right if the Fourier support of f lies in the union of the regions θ. For the literal regions of Bourgain and Demeter one must take cutoffs that do not vanish at the outer faces of this union. This is harmless.
4. **Facts used without a word.** (a) L 2433: K >= 1 is needed; one cap gives it. (b) L 1638: α <= a follows from K(M) ≲ M^(2a-q) (L 1269) with q = a. (c) L 1402: j_0 >= 1, because at depth 0 a ball of radius √d contains all centers. (d) L 1512-1515: the counts M(Q) of the original tree may be larger than the number of labels of the retained caps; only upper bounds are used, so this is harmless.
5. **Stein-Weiss (L 728).** Theorem (2.11) is stated for p_0 ≠ p_1 and q_0 ≠ q_1, but here all exponents are 2. The text after that theorem says that the restriction is not needed for linear operators, and the three lines lemma gives the case directly.
6. **Matoušek (L 2460-2478).** In the proof of his theorem a "simplex" can be the whole space or an unbounded cell. The argument of the paper still works: every hyperplane crosses the whole space, so this class is counted among the crossed ones, and a segment that leaves an open convex cell meets a facet.
7. **Guth (L 1969).** The paper cites Theorem 1.3 of the journal version, which I could not open. In arXiv:0811.2251v2 the statement is Theorem 2.

**Objections which I examined and rejected** (other readers may meet them):
- *The exponent C' could depend on j_\* or J.* No. Every loss in Prop. 3.6 is a power of 2H with an exponent depending on a, A, d only. Slow variation on balls of radius 2^(j_\*) has fixed constants because k_0 >= j_\*.
- *The tuple could change from ball to ball.* No. In L 1855-1868 the good caps at each ball have total mass at least a power of 1/H, so one cap is good on balls with this share of the energy.
- *K could be used with enlarged parameters.* No, see the list after the table.
- *C_3 could depend on C_\* (L 2591-2601).* No. C_3 comes from d, Λ, C_0, C_2 and the window; C_\* is chosen after it.
- *Removing Π could cost a power of r_D/ℓ (L 2623-2633).* No. W_D is a sum of terminal weights, which vary slowly at the scale 1/ℓ.
- *Prop. 1.4 at the exponent A could be circular.* No. It needs Prop. 1.3 only in dimensions below d, for exponents below 1+2/d.

## 3. Steps

| No. | Lines | Step and the reason I checked | Result |
|---|---|---|---|
| 1 | 449-470 | Theorem 1.1 from 1.2. With φ = P+χ(·/r)R one has D²(χR) = O(sup abs D²R), which tends to 0; finitely many patches; O(1) centers per cube. | OK |
| 2 | 472-509 | Rescaling keeps C_0, C_1, B, C. An ancestor keeps C_0 (C_0 >= √d); its weight gets one fixed enlargement, which does not grow with the number of levels. (8): integrate ∇φ along the segment. | OK |
| 3 | 511-568 | Tube averages, (9). Majorant with compact Fourier support: only centers at distance O(s) interact. | OK |
| 4 | 570-631 | (10): Hölder with (q-1)/a, 1/a, (a-q)/a. (11): weights V_i, exponents (A-a)/(A-q), (a-q)/(A-q). (13): the powers a/2A, 1/2-ϑ/a, ϑ are positive because A < a/(2-a). (14): elementary inequality for the exponent 2a >= 2, then Hölder. | OK |
| 5 | 636-664 | Lemma 2.1: interpolation between L^u and L² gives η^((a-u)/(2-u)), which is η^((a-1)/(3-a)) for u = (1+a)/2. The cone multipliers are linear images of one multiplier that is homogeneous of degree 0. | OK |
| 6 | 668-769 | d = 1. Overlap: ∂_rΦ >= 2λr gives abs(r-r') ≲ s. (15): fix k between i and j, use the window for V_k^-1, then duality and the sum over k. Interpolation with power 2-q. HLS in dimension one with exponent 2/q. Last step with the powers a-1 and 2-a. | OK, all 1<q<=a<2 |
| 7 | 786-848 | One velocity hyperplane. The partial minimum ψ has the same Hessian bounds (Schur complement). The thickness stays s², since the error is quadratic in ξ_d-r(ξ'). O(1) projected centers per cube. Minkowski in L^q over the slices. | OK |
| 8 | 858-973 | Lemma 2.2. v is parallel to L and abs(πΔ) ~ D by convexity. The supports of F_iG_j lie in rectangles O(s_\*) x O(b), b = Ds_\*+ℓ², with overlap b/(Ds_\*). Only the (d_0-1)-plane estimate with constant B_0+1 is used. Independent translations are allowed because the bound splits into two factors. | OK |
| 9 | 977-999 | Lemma 2.3: Lemma 2.2 at width h with q = a, masses ‖F_H‖² <= K_1^(1/a) m_H. | OK |
| 10 | 1001-1082 | Lemma 2.4: Hölder exponents γr/a, (1-γ)/a, (a-q)/a have the sum 1. (20): r = 2, γ = q-1; the constant K is used for each translate, whose integral is the same. | OK |
| 11 | 1084-1157 | The largest mass tends to 0, s/s_* to infinity, both families keep mass bounded below. (22): ℓ²/(Ds_*) <= 1/κ_0, interpolation weight 2(a-1)/a. | OK |
| 12 | 1159-1237 | Lemma 2.5. Width ℓ absorbs the error s s_*; the slices use dimension d_0 < d at (A,q) with velocity v_H. Gain K^(-2ϑ(a-1)(q-1)/a). | OK |
| 13 | 1254-1300 | (23): maximize K(M)/M^(α/2) over M <= N; then log M/log N tends to 1. (24): triangle inequality. | OK |
| 14 | 1302-1340 | Labels and Lemma 3.1: the labels below v cover v since C_1 >= 1+Λ√d; the ranges are slabs, so the VC dimension is bounded; ε = m/(2M(u)). | OK |
| 15 | 1342-1394 | Lemma 3.2. For each of O(M^η log M) hyperplanes the mixed term is ≲ M^(-αη_0ϑ/(2a)) K(M); the sum costs M^(aη). In the limit 1 <= (ρ^q+(1-ρ)^q)^(1/(2a)), so ρ = 1. It holds for every choice j = j(M). | OK |
| 16 | 1396-1411 | (25): a ball with more than half the mass at depth j_0-1 meets O(1) cubes at depth j_0+C'; those with few labels have mass o(1) by (24). | OK |
| 17 | 1413-1515 | Paths: probability >= 1/4; (n+1)^(9n+1) = M^o(1) classes; S = ν([0,x])+o(1) at continuity points. (27): lower bound from (24), upper bound from K at the starting depth (q = a, no weights). New waves on the same positions keep all covers. | OK |
| 18 | 1521-1640 | Gap case. Ω ≲ M^(-αh/a+o(1)). (28): low frequencies O(1), high frequencies by Lemma 2.1 with exponent c = (a-1)/(a(3-a)). Localization to balls of radius 1/s at width C√s keeps the original C_0. The final factor M^(-αhc(1-β)+o(1)) contradicts 1. | OK |
| 19 | 1684-1723 | Interval case. J is fixed first (C' does not depend on J), then r = c/((3·2^J+1)d); Fubini and Markov give ν_x(4dr) <= 3·2^-J on a set of positive measure. The exponents are -αν_x(r/2) and at most -3C'2^-J. All depths stay below the terminal depth. | OK |
| 20 | 1725-1766 | Prop. 3.5: at width r with r² ~ s the time error O(s) is allowed; Minkowski in ℓ^a over the balls, so Π may depend on B. | OK |
| 21 | 1774-1897 | Prop. 3.6. (32): (11) at A for each group. (33): Π is fixed before the sum over the balls. Sampling with probabilities m_θ succeeds with probability >= (σ/2)^(a/(a-1)) L_0^(-1/(a-1)). d+1 choices. Lemma 2.4 with r = d+1, γ = (a-1)/d. | OK |
| 22 | 1903-1953 | abs(det) >= s^d, inverse norm <= 2^D. The start X_2(k_0,2^k_0) ≳ H^-C has no loss in D because the norm of the matrix is O(1). X_2a <= max K_ω/K_* <= 1; the determinant cancels. | OK |
| 23 | 1955-2048 | (34): v_ω = e_i+O(2^-3D); the frequency along v_ω is O(1/ρ) without a factor 2^D. The tube weights have the sum ≲ (ρ/r)^d (ΣA^(2/u))^(u/2); the factor (ρ/r)^(d+1) cancels in Guth's inequality, so there is no loss in ρ/r. | OK |
| 24 | 2050-2087 | k_(i+1) = 2k_i-D is the frequency uncertainty after the change of variables. Each step costs a fixed C and the power β_*; so C_J depends on J only. | OK |
| 25 | 2091-2149 | Two scales. For q < a: weights are comparable to constants on balls of radius s/s_*, the unweighted estimate costs M^o(1), then M^((2a-q)η-αη_0/2+o(1)) contradicts (24). | OK |
| 26 | 2151-2197 | q = a: ℓ²/(sh) ~ 2^(-3R/5), Lemma 2.3. q < a: D_0 ≲ κ_0^(-a/2). (35) and (20) give (D_0/K)^((q-1)(1-β)). | OK |
| 27 | 2199-2226 | Order: tolerance and κ_0, then η_0, then η with 8aη < αη_0(q-1)(1-β). Both masses are <= 3/4. | OK |
| 28 | 2243-2309 | (36): groups by 1+s_i dist(x,E) ~ 2^j. For j >= 1 only O(1) dyadic widths occur at each x, so no loss in the number of widths. The square function argument is written out; weak L² bound, (2a)' < 2. | OK |
| 29 | 2311-2347 | Integration in u gives (W_U+W_V)^(q-a) and the power (q-a)(1-1/a); it converges at 0 and at infinity. Mixed term J_k^(1-ϑ/a). | OK |
| 30 | 2349-2388 | M = 1 first, then J(M) ≲ M^(2a-q), then record values. Ancestors with few labels cost M^(-αη/2+o(1))J(M); the others are covered by O(M^η log M) hyperplanes; a²η < αϑ. | OK |
| 31 | 2411-2447 | Prop. 1.3 from 4.1 with fixed κ_0. The case s/s_* ≲ κ_0^-2: Prop. 1.4 with M = O(κ_0^-2d), δ < 1/2, K >= 1. | OK |
| 32 | 2449-2479 | (37): crossed classes have mass <= σ/2, the rational approximation costs σ/2; moving the points costs ℓ/2; M ≲ σ^-d. | OK |
| 33 | 2481-2516 | Widths and colours. The shifts are 0, 1/3, 2/3 modulo every dyadic subscale, so one of them has distance >= r/3. Cubes of one colour with widths r >= 4r' are disjoint because C_* > 2Λ√d. Margin 1/3-C_0s_*/r >= 1/8. | OK |
| 34 | 2518-2553 | Prop. 1.4 at (A,q), weights (Y_D^(A-a)W_D^(a-q))^(1/(A-q)), parameters independent of σ: the higher moment is <= C_ε M^ε K. | OK |
| 35 | 2555-2644 | (38). On the support abs(h) ≳ ℓ, and (s+r_D)s_* <= 2r_Dℓ. If R_D ≠ 0 at (h,τ), then dist(v,Γ) > ℓ+dist(v,H) for all velocities v of D; (37) gives mass <= σ, Hölder gives Σπ_D <= σ^((q-1)/(a-1)), Lemma 2.1 gives σ^((q-1)/(3-a)). | OK |
| 36 | 2645-2666 | (39): the decay order of P_D is larger than the order of P_H plus d+1. | OK |
| 37 | 2668-2704 | With X = κ_0^(a/2)K > 2: σ = X^(-2(3-a)) < 1/4, the loss is M^(aε/(2A)) ≲ X^δ, the gain is X^(-2δ). ε is fixed before. | OK |
| 38 | whole | Logic: Prop. 1.3 below d gives Lemma 2.5 and Prop. 1.4 in dimension d, and these give Prop. 1.3 in dimension d. Start d = 1. For d = 2 one has A < 2 = 1+2/d. No circle. | OK |
| 39 | 2706-2711 | Theorem 1.2: q = a = p/2, the weights disappear. | OK |
| 40 | 2716-2787 | Cor. 1.5: residue classes, localization with η(x/R)ψ(t), Minkowski in y; lower bound by the set A_r (phases <= π/4). | OK |
| 41 | 2789-2867 | Cor. 1.6: exponents 1/2-1/p = 1/(d+2), d_1/(pd), q = pd/d_1; hypothesis of Yang's Theorem 3.3 with (p-2)/4 = 1/d. | OK if that theorem is right |

**Where eleven special points are treated** which all readers were asked to look at. (a) Uniformity of the constants: next paragraph. (b) Weights: steps 3, 4, 7, 12, 29, 34. In every inequality the total weight may be replaced by a larger one, because its exponent is <= 0; q > 1 is used in the deficit of (14), in Lemma 3.2, in D_0^(q-1) and in δ. (c) Lemma 2.2: step 8. (d) Lemma 2.4, (20), (22): steps 10, 11. (e) Section 3.1: steps 13-16. (f) Paths and the two cases of Lemma 3.3: steps 17-19. (g) Prop. 3.4: steps 22-24. (h) Section 3.3: steps 25-27. (i) Section 3.4: steps 28-30. (j) Section 4: steps 32-38. (k) Simple cases: Section 5 of this report.

**Parameters in every use of a best constant (point (a)).** With the *original* parameters on the terminal caps: K in (20)-(22), Lemma 2.5, Prop. 4.1; K(m) inside ancestors in Lemma 3.2 and Section 3.3; K_w, K_ω, K_Q and the constant of the s-cubes in Section 3.2; J_k(M) in Section 3.4. In (27) and in the gap case K(m) is applied to ancestors, but only for q = a, without weights, and there C_0 >= 1+√d and C_1 >= 1+Λ√d keep both constants. *Enlarged* parameters occur only in estimates which are already proved for all parameters: one hyperplane (lower dimension), the unweighted estimate in Section 3.3 for q < a, the equal-width estimate in Section 3.4, and Prop. 1.4 at (A,q) in Section 4.

## 4. Cited theorems

| Theorem | Where I read it | Hypotheses |
|---|---|---|
| Guth, endpoint multilinear Kakeya | arXiv:0811.2251v2, Theorem 2: infinite unit cylinders in R^n, all determinants >= θ, constant C(n)θ^(-1/(n-1)) | n = d+1, scaling by r, directions e_i+O(2^-3D), so θ >= 1/2; weights by repetition and limits. OK |
| Haussler-Welzl, ε-nets | Discrete Comput. Geom. 2 (1987), p. 137, Theorem 3.8 | finite set of labels, ranges cut out by slabs, bounded dimension. OK |
| Matoušek, partition theorem | Discrete Comput. Geom. 8 (1992), pp. 319-320, Theorem 3.1: d >= 2, 2 <= s < n, classes s <= size < 2s, crossing number O(r^(1-1/d)) | s = N_0/R >= 2, d >= 2. OK (finding 6) |
| Stein-Weiss | Trans. AMS 87 (1958), pp. 164-165, Theorem (2.11) | linear operator, exponents 2. OK (finding 5) |
| Hardy-Littlewood-Sobolev | Frank-Lieb, arXiv:1010.5821v3, (1.1) | N = 1, λ = 2-q in (0,1), exponent 2/q. OK |
| Rubio de Francia | not read; the paper writes the argument out (L 2283-2301) | none needed |
| Mihlin-Hörmander (Grafakos, Theorem 6.2.7), Portmanteau theorem | not read, standard | OK |
| Bourgain-Demeter | arXiv:1403.5335v3, Section 1 | only the question; the proof uses some of their arguments, which are written out in the paper, but no theorem of theirs as an input |
| Du | arXiv:2612.14426v1, Theorem 1.1 | parabola only (finding 1) |
| K. Yang | arXiv:2612.31158v1, Theorem 3.3, statement only | used in Cor. 1.6 only |

## 5. Tests

- **Critical exponent.** At a = 1+2/d the constant must grow (lattice sums). The proof fails there at two places: 2β_* = 1, so no J makes the gain in step 19 larger than the price; and there is no A > a below 1+2/d, so (12) is empty and Prop. 1.4 at (A,q) would be false. For a > 1+2/d the same two places fail. So the proof does not prove too much.
- **Lattice sums** (`tests.py`, floating point): at p = 2+4/d the normalized integral grows by nearly equal amounts when N doubles (d = 2: 0.995 to 1.000; d = 3: 0.84 to 0.86). For p = 3.5 (d = 2) and p = 3.2 (d = 3) the increments decrease like 2^(-0.5) and 2^(-0.2), as expected.
- **One cap:** equality with constant 1, so K >= 1. **Two caps:** triangle inequality. **All velocities near one hyperplane:** M = 1. **All centers near a proper plane, for instance a line:** Lemma 2.5; for the paraboloid this is the same as M = 1. In both cases the bound O(1) comes from the lower dimension, where the range is larger: 1+2/d < 1+2/(d-1). There is no contradiction with the necessary growth.
- **Bush of s^-d tubes, constant weights:** (5) gives N^(a+q) ≲ N^q s^(-d-2), which holds exactly for a <= 1+2/d, for every q. With constant weights (5) follows from the case q = a.
- **Very unequal masses:** a near extremal family has largest mass tending to 0 (step 11), so one heavy cap cannot disturb the argument.
- **Lemma 2.4** on random data: ratio at most 0.995 for r = 2, 3, 4. **Three grids:** exact minimum 1/3. **HLS step of d = 1:** ratio at most 3.3.
- **(36), dimension one, many different widths** (floating point, evidence only). Random data (`tests.py`): ratio at most 4.1. Hill climbing at three fixed pairs (a,q) with another kernel (`test36.py`): at most 1.5. Hill climbing with free a in [1.1,1.9] and q in [1.02,a] (`test36b.py`): the largest ratios for the widths 1, 2, ..., 2^(n-1), n = 1 to 8, are 1.4, 2.6, 4.1, 5.4, 6.2, 6.5, 6.6, 6.6. This growth does not come from the number of widths, because one single cap of width 2^(n-1) gives almost the same numbers: 1.4, 2.4, 3.9, 5.2, 6.1, 6.6, 6.6, 6.5. A narrow wave can sit at the edge of the ball, where the kernel of the test is 64 times smaller than at the centre. So the test shows no loss in the number of widths.

## 6. What I did not check

- The proofs of the cited theorems, and the journal version of Guth's paper.
- The proof of Yang's Theorem 3.3, so Cor. 1.6 is not fully checked. The proof of Du's theorem for n = 2.
- The historical remarks and the comparison with other papers in Section 1, except the scope of Du's theorem and the question of Bourgain and Demeter.
- I made no formal (computer) proof, and I did not see the reports of the other readers.
