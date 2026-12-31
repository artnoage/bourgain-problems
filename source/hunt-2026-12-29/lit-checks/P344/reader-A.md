# P344, reader A: report on arXiv:2612.48329v1

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026: one of six reports on the paper Z. Wan, K. Yang, "Lossless subcritical decoupling for positively curved hypersurfaces", arXiv:2612.48329v1. No human has checked it. The programs named in it are in the folder `programs/A`. References to internal files are removed; the mathematical text is unchanged. sha256 of the original report: bd7a8c6026e8cbf412014172ddc29cd5fe9f8efd551ff4af6392fff70aa4b0ad.*

**AUDIT, reader A: Section 2 of Wan-Yang, arXiv:2612.48329v1 (30 December 2026)**

31 December 2026. I read the TeX file (sha256 f43c781a...2822c, checked). Lines 433-1241 (Section 2) were read and derived again four times, lines 95-432 and 1243-2711 twice, in order to see how Section 2 is used. Equation numbers are those of the PDF; "l." means a line of the TeX file.

**Answer. Section 2 is correct.** I derived every estimate again. I found no gap and no error, and no repair is needed for the proof. There are four editorial remarks (part 2). All constants depend only on d, a, q, A, lambda, Lambda, C_0, B, C, B_0, C_1; kappa_0 appears openly in (22). Section 2 alone does not prove the theorem: the last step d_0 = d of the induction needs Propositions 1.4 and 4.1, which other readers check.

## 1. Verdict for each statement

| Statement | Lines | Verdict |
|---|---|---|
| 2.1.1 Theorem 1.1 from Theorem 1.2 | 441-470 | CORRECT |
| 2.1.2 rescaling, convention on constants, (8) | 472-509 | CORRECT |
| 2.1.3 smoothing, P_i, T_i, ball averages, (9) | 511-568 | CORRECT |
| 2.1.4 (10), (11), (12), (13), (14) | 570-630 | CORRECT |
| 2.1.5 Lemma 2.1, cone multipliers | 632-664 | CORRECT |
| 2.2.1 (15), (16), Proposition 1.3 for d = 1 | 668-769 | CORRECT |
| 2.2.2 plan of the two inductions | 771-784 | CORRECT, no circle |
| 2.2.3 one velocity hyperplane | 786-848 | CORRECT |
| 2.3.1 Lemma 2.2, (17), (18) | 852-973 | CORRECT |
| 2.3.1 Lemma 2.3 | 977-999 | CORRECT |
| 2.3.2 Lemma 2.4, (19), (20) | 1001-1082 | CORRECT |
| 2.3.3 reduction to (21); (22) | 1084-1157 | CORRECT |
| 2.3.4 Lemma 2.5 | 1159-1237 | CORRECT |

## 2. Findings (all editorial, none changes the proof)

**F1 (l. 859-862, 986-998).** Lemma 2.2 assumes (5) near (d_0-1)-planes "for each fixed multiple". Lemma 2.3 applies Lemma 2.2 at width h to the sums F_H and speaks of "a fixed enlargement" of (3). So the hypothesis is used for other fixed C_0 as well. It is available, because the induction proves (5) for all fixed parameters. (With C_0 >= sqrt d and exact ancestors no enlargement of C_0 is needed at all.) Better wording: "for each fixed choice of the parameters".

**F2 (l. 728-729).** The interpolation with change of measure is used with p_0 = p_1 = q_0 = q_1 = 2. The text of [SW, Theorem (2.11)] that I could read is a damaged scan; it seems to assume p_0 != p_1 and q_0 != q_1, and a remark there says that this can be removed. The case needed here is Bergh-Loefstroem, Theorem 5.4.1. Nothing depends on the citation, because here is a direct proof. Let th = 2-q in (0,1). For V > 0 we have V^th = th(1-th) int_0^oo x^{th-1} min(1, V/x) dx. Fix x and split g = g_1 + g_2, where g_1 lives on {V <= x} and g_2 on {V > x}. By (15) for g_1 and by bounded overlap (Plancherel) for g_2,
sum int min(1, V_ij/x)|Q_ij g|^2 <= 2 sum int (V_ij/x)|Q_ij g_1|^2 + 2 sum int |Q_ij g_2|^2 <= C int min(1, V/x)|g|^2.
Multiply by x^{th-1} and integrate in x. This is the inequality of l. 731-733.

**F3 (l. 1128-1131).** l = (s s_\*)^{1/2} is usually not a dyadic multiple of s_\*, so the cubes of side l are not exact ancestors and the remark "with the same C_0" of 2.1.2 does not apply literally. A fixed enlargement is enough: at width l only tube averages are formed, while K and Lemma 2.2 are applied to the terminal caps.

**F4 (l. 1131-1133).** "Any of the averages allowed in (20)" means: T_U = sum P_j|F_j|^2 with probability kernels P_j such that sum P_j W_j <= C W (l. 1080-1082). It would help to say so. Both uses satisfy this: Lemma 2.5 (l. 1204-1212) and Section 4 (l. 2646-2670).

## 3. Table of steps

**2.1 Localization**

- S1 (441-448) Move the centres to grid points: |c-c'| <= sqrt d s/2, so C_0 grows by sqrt d/2; the velocity changes by <= C s and the tube metric by <= C s^2|u|. N_0 families cost N_0^{2a-1}, since W >= W_k. OK
- S2 (450-470) |R| <= C r^2 sup|D^2R| and |grad R| <= C r sup|D^2R| on |xi| <= 2r give D^2(chi(./r)R) = o(1), so the Hessian bounds hold on all of R^d. Boxes lie in (3) by Taylor's formula; the projected centres have bounded multiplicity because the projection is bi-Lipschitz on a patch. OK
- S3 (472-487) With xi = c+s xi', tau = phi(c)+s grad phi(c).xi'+s^2 tau' one gets tau-phi(xi) = s^2(tau'-phi_{c,s}(xi')). The metric s_i|y+u grad phi(c_i)|+s_i^2|u| becomes the metric for width s_i/s and velocity (grad phi(c_i)-grad phi(c))/s. The Jacobian has power 1 on both sides of (5). OK
- S4 (489-500) C_0 s_i + sqrt d(s-s_i)/2 <= C_0 s if C_0 >= sqrt d/2. The weight constant changes once, C -> C(1+C')^B, because the terminal cap is compared directly with the ancestor and not step by step. The exponent B stays. OK
- S5 (8) tau = int_0^1 grad phi(xi_2+x h).h dx + O(s_*^2), and |grad phi - grad phi(c)| <= C r on the segment. OK
- S6 (512-520) Smoothing keeps C, B; weights are comparable for small radii, converge a.e., reciprocals grow polynomially and f_i is Schwartz. OK
- S7 (522-530) P_iW_i <= C W_i needs L-B > d+1, which is assumed. T_i satisfies (4) with constants (1, L), since 1+|z| <= (1+|z+w|)(1+|w|) in the tube metric. OK
- S8 (531-533) In the coordinates of the cap the support has size C_0 s_i by (C_0+Lambda C_0^2/2)s_i^2, so |f_i|^2 <= C T_i. OK
- S9 (542-558) The majorant kernel has spatial Fourier support |h| <= s, so only pairs |c_i-c_j| <= C s survive (boundedly many per cap). The same holds for the low-pass projection. Needs L' > d+L. OK
- S10 (9) H is comparable on balls of radius 1/s; Fubini moves the kernel to H; needs L' > d+C. OK
- S11 (10) Hoelder with 1/a+(q-1)/a+(a-q)/a = 1. The consequence needs P_i(W_i^{q-a}) <= C W_i^{q-a}, true for L > d+1+(a-q)B, and gives K sum m_i <= K. It uses W >= sum W_i. OK
- S12 (11) V_i = (T_i^{A-a}W_i^{a-q})^{1/(A-q)} satisfies (4) with exponent ((A-a)L+(a-q)B)/(A-q). Hoelder: (sum V_i)^{A-q} <= T^{A-a}W^{a-q}. And |f_i|^{2A}/V_i^{A-q} <= C|f_i|^{2a}/W_i^{a-q} by S8. (5) at (A,q) is needed for these new fixed parameters; it is used only where it is known for all fixed parameters. OK
- S13 (12), (13) 1/2 - vartheta/a > 0 iff A < a/(2-a), and a/(2-a) > a since a > 1. The three numbers add up to 1. Powers: |U|^a, |V|^a, T_U^0, W^{-(a-q)}. OK
- S14 (14) ||U+V|^{2a}-|U|^{2a}-|V|^{2a}| <= C|UV|(|U|^{2a-2}+|V|^{2a-2}) and Hoelder. W may be the full weight, as W >= W_U, W_V. OK
- S15 Lemma 2.1: norm O(1) on L^u, norm O(eta^{1/2}) on L^2 by Cauchy-Schwarz at each frequency; 1/a = (1-t)/u+t/2 gives a t/2 = (a-u)/(2-u). OK
- S16 (658-664) In the coordinates (h,(tau-v.h)/s_i) the symbol is one fixed function, homogeneous of degree 0; near the axis h = 0 it is zero. A linear change of variables does not change multiplier norms. OK

**2.2.1 The case d = 1**

- S17 (675-694) tau-phi(c_i)-phi(c_j)-phi'(y_0)(xi-2y_0) = O(rs)+O(s^2). With Phi(y,r) = phi(y-r)+phi(y+r): |tau-Phi(xi/2,r)| <= C s(s+r) and d_r Phi >= 2 lambda r, so lambda|r^2-r'^2| <= C s(s+r+r') and |r-r'| <= C s. Hence y_0 and r, and so i and j, are fixed up to O(1) choices. OK
- S18 (15) Fix k with c_i <= c_k <= c_j; then |c_k-y_0| <= r and |phi'(c_k)-phi'(y_0)| <= Lambda r. The box of cap k moves the parallelogram by O(rs)+O(s^2), so the localized pieces keep bounded overlap. V_k^{-1}*|chi_k|^2 is comparable to V_k^{-1}. The kernels of Q_ij decay in s|y+phi'(y_0)u|+s(s+r)|u|, which dominates the metric of cap k. This gives the adjoint bound in L^2(V_k^{-1}); duality gives sum_{i<=k<=j} int V_k|Q_ij g|^2 <= C int V_k|g|^2; the sum over k gives V_ij on the left. OK
- S19 (727-734) Interpolation with exponent 2-q in (0,1); see F2. OK
- S20 (16) F^2 = sum_{i<=j} c_ij f_i f_j with c_ij in {1,2}; Cauchy-Schwarz with V_ij^{2-q}; V^{2-q} <= T^{2-a}W^{a-q}; duality. OK
- S21 (748-758) For u, v in the i-th and j-th intervals |u-v| <= V_ij, so |u-v|^{q-2} >= V_ij^{q-2}. HLS with N = 1, exponent 2-q, p = 2/q. int g^{2/q} = sum (T_i^2/V_i^{2-q})^{1/q} = sum (T_i^a/W_i^{a-q})^{1/q}. OK
- S22 (759-769) Minkowski in L^q, Jensen, then (9) and (10) with m_i = mu_i/sum mu. Interpolation: 4(a-1)+2(2-a) = 2a; the powers of T cancel. Result: Proposition 1.3 for d = 1 and all 1 < q <= a < 2. OK

**2.2.2, 2.2.3**

- S23 Order of the proof: dimensions below d => Lemma 2.5 for d_0 = 0,...,d-1 (Lemma 2.2 at d_0 uses only d_0-1) => Lemma 2.2 for d_0 = d => Propositions 1.4, 4.1 => Proposition 1.3 in dimension d. Each statement is proved for all fixed parameters before the next one starts. No circle. OK
- S24 (791-810) psi(xi') = min_r(phi-beta r) has a C^1 minimizer with |grad r| <= Lambda/lambda, grad psi = grad' phi(xi',r(xi')), and D^2 psi is a Schur complement, so lambda <= D^2 psi <= Lambda. OK
- S25 (812-825) |d_d phi(xi)-beta| <= C s gives |xi_d-r(xi')| <= C s/lambda; 0 <= phi-beta xi_d-psi <= (Lambda/2)|xi_d-r|^2. On the slice (x', y-beta t, t) the frequency is (xi', tau-beta xi_d), so the thickness is C s^2. Boundedly many centres project into one cube. OK
- S26 (826-835) The increment (z',u) on the slice is (z',-beta u,u) in space-time. The velocities differ from (grad psi(c_i'),beta) by O(s), so the metric changes by O(s^2|u|). OK
- S27 (837-848) Proposition 1.3 in dimension d-1 at (a,q) and (A,q): both are below min{2,1+2/(d-1)}. Minkowski in L^q(dy), unit Jacobian. Then (11). OK

**2.3.1 Lemma 2.2**

- S28 (877-882) If D <= 4B_0 s_\*, then l <= D/(10C) gives O(1) caps. Otherwise |c-c'| >= D-2Cl-2B_0 s_\* >= 0.3 D. OK
- S29 (884-893) c'-c is parallel to L, so Delta.(c'-c) = pi Delta.(c'-c) and |pi Delta| ~ D. v = pi Delta/|pi Delta| is parallel to L, although Delta itself need not be. OK
- S30 (895-909) After the shear and the modulations: first family tau = O(l^2); second family tau' = Delta.xi'+O(l^2) = j s_\*|pi Delta|+O(D s_\*)+O(l^2), because |xi'-pi xi'| <= (B_0+C_0)s_\*. OK
- S31 (911-916) Two enlarged rectangles meet only if |i+j-i'-j'| <= C and D s_\*|j-j'| <= C b. So each meets O(b/(D s_\*)) others, b = D s_\*+l^2. OK
- S32 (917-940) The compact Fourier support of eta removes the other pairs. In the two variables F_i and G_j have bandwidths O(s_\*), O(b) up to modulation, so the pointwise bounds by P*|F_i|^2 hold; the double sum factors. OK
- S33 (942-957) All velocities are O(D), so the metric is <= C(s_\*|y|+b|u|), using b >= D s_\* >= s_\*^2. The average of |fg|^a is <= (average of |fg|^2)^{a/2} since a <= 2. Cauchy-Schwarz, Jensen for P and slow variation give (18). OK
- S34 (958-973) For a centre xi in strip i its projection p on L satisfies v.(p-c) = v.(xi-c), since v is parallel to L. So the strip lies within (B_0+1)s_\* of a (d_0-1)-plane, and the induction hypothesis has a fixed constant. (10) with the strip masses bounds both factors by a constant; the number of strips does not matter. OK
- S35 (871-873, 971) A translation of f together with W_f, and another one of g with W_g, change no support, no weight constant and no mass; the pointwise steps S30-S33 use only these data. OK
- S36 Lemma 2.3 (q = a, no weights): new masses ||F_H||\_{2a}^2 <= K_1^{1/a}m_H, total <= K_1^{1/a}; (17) is homogeneous of degree a/2 in each mass; l^2/(Dh) = O(1). If D < 10(C+sqrt d)l, then l/h = O(1) and the triangle inequality suffices. OK

**2.3.2, 2.3.3**

- S37 Lemma 2.4: gamma = (q-1)/(r-1) is in (0,1) as q < 2 <= r, and r gamma+1-gamma = q. First Hoelder: (r gamma+(1-gamma)+(a-q))/a = 1; second: gamma+r(1-gamma)/r = 1. OK
- S38 (1014-1028, 20) E_1|G_1|^2 = T_U and E_i w_i = sum P_jW_j <= C W. E_i int Z_i^2 = sum_j m_j^{1-q} int |F_j|^{2a}/W_j^{a-q} <= K sum m_j. Here only the translation invariance of the integral is used; K is applied to the untranslated F_j. int E_1Z_1 E_2Z_2 is an average of the integrals in (17), hence <= D_0. Result D_0^{q-1}K^{2-q}. OK
- S39 (1085-1097) K = K(N) is finite; if one terminal mass stayed >= c, then (1-o(1))K^{1/2a} <= 1+K^{1/2a}(1-c)^{q/2a}, impossible for large K. So the largest mass tends to 0 and s/s_\* -> infinity. OK
- S40 (1099-1120) Discarded mass <= 20 d^{3/2} kappa_0. U lies in a cube of diameter s/10, so its mass is < 1/2 by the choice of s, and it is >= c_d. V has mass >= 1/4. m_1^q+m_2^q <= 1-delta(d,q) with delta independent of kappa_0. First fix kappa_0 small, then let K -> infinity: (21) gives a contradiction. OK
- S41 (22) D >= kappa_0 s >= 10 C l for every opposite pair, and l^2/(D s_\*) = s/D <= 1/kappa_0, so D_0 <= C kappa_0^{-a/2}; there is no upper bound on D in Lemma 2.2, so the diameter of V does not matter. With t = 2(a-1)/a: T_U^{a-1}T_V = (T_UT_V)^{at/2}T_V^{a(1-t)}. Exponents: kappa_0^{-(a-1)(q-1)} and K^{1-t(q-1)}. Then the ball form of (9) at width l with H = T_U^{a-1}/W^{a-q}; W is comparable on these balls because 1/l <= 1/s_\*. OK

**2.3.4 Lemma 2.5**

- S42 (1177-1191) |phi(xi',xi'')-phi(xi',0)| <= C s s_\*, because |grad phi| <= C s near U and |xi''| <= C s_\*. So the thickness is <= C l^2. OK
- S43 (1193-1212) v_H = (grad' phi(w,0),0). |tau-phi(w,0)-v_H.(xi-(w,0))| <= C l^2, so |F_H|^2 <= C T_H. |grad phi(c_i)-v_H| <= C s and s_\* s = l^2, so W_H satisfies (4) at width l with velocity v_H, and P_HW_H <= C W_H. So (22) applies with these averages. OK
- S44 (1214-1232) On slices x'' = const the last components of v_H vanish; caps and weights have the form (3), (4) in dimension d_0, the centres w are distinct grid points, and A < min{2,1+2/d} <= min{2,1+2/d_0}. Proposition 1.3 in dimension d_0 and Minkowski in L^q(dx'') give <= C(sum_H K^{1/q}m_H)^q <= C K. OK
- S45 (1233-1236) (13): a/(2A)+1/2-vartheta/a+vartheta(1-2(a-1)(q-1)/a) = 1-2 vartheta(a-1)(q-1)/a < 1. So the mixed integral is o(K). OK
- S46 (1181-1183) Rotation and subtraction of the tangent plane do not change the integrals. K and Lemma 2.2 are applied to subfamilies in the original coordinates with the original grid. OK

## 4. Each application of a best constant

| Place | Applied to | Parameters |
|---|---|---|
| (11) | (5) at (A,q) with weights V_i | new, but fixed; only where (5) is known for all fixed parameters |
| 2.2.3 | slices, dimension d-1 | enlarged, fixed; lower dimension |
| Lemma 2.2, strips | terminal caps, distance (B_0+1)s_* to a (d_0-1)-plane | original caps and weights; plane constant fixed |
| Lemma 2.3 | F_H at width h; K_1 is a hypothesis | fixed |
| 2.3.3 | subfamilies of at most N terminal caps: rest after removing one cap, U, V, discarded part | original |
| (20), (22) | the groups F_j, not translated; T_V via (10) | original |
| Lemma 2.5 | F_H and V: original; dimension d_0 at (A,q): width l | enlarged only in the lower dimension |

The orders L (tube averages) and L' (ball averages) depend only on d, a, q, B. The strict inequality q > 1 is used in (14), in gamma > 0 (Lemma 2.4) and in 2-q < 1 (HLS). The inequality a < 2 is used in S22, S33, S37, S41 and for A < 2.

**Later uses.** I checked the hypotheses of the statements of Section 2 at these places: 3.1.1 (2.2.3); Lemma 3.2 ((9)-(11), (13), (14)); gap case ((8)-(11), Lemma 2.1, 2.2.3); Propositions 3.5, 3.6 (2.2.3, (11), Lemma 2.4 with r = d+1, q = a); 3.3 (Lemma 2.3 with D >= kappa_0 s; (17) with l^2 <= 2 s s_*; (20), (11), (14)); 3.4 ((10), (11), (13), (14), 2.2.3 for ancestors of caps of different widths); Section 4 ((8), (10), (11), (13), (22), Lemma 2.1). They hold at each place. In Section 4, l <= C^{-1/2} kappa_0 s and sum P_H W_H <= C W, as (22) needs, and Y is allowed in (13) because any positive function is.

## 5. Simple cases and the critical exponent

- One or two caps: (5) and (17) are trivial. Very unequal masses: (10) is exact for one dominant mass; S39 excludes this case for extremizers.
- Lattice sums with constant weights: for a < 1+2/d both sides of (5) have the size (number of caps)^q, so there is no contradiction. For two separated lattice families of mass one the left side of (17) is at most about 1 by Cauchy-Schwarz, and the right side is at least 1.
- Two bushes through one point, all (l/s_\*)^d caps in each: the common focus has size l^{-d-1}/D, and the left side of (17) is about (l/s_\*)^{da-d-1} s_\*/D. For D = l^2/s_\* this is bounded iff a <= 1+3/d; for D ~ l it is (l/s_\*)^{da-d-2}, below the allowed (l/s_\*)^{a/2}. Both agree with (17) in the whole range a < min{2,1+2/(d-1)} where its hypothesis can hold.
- Caps on a line or in a plane: for d >= 3 the proofs of Lemma 2.5 and of 2.2.3 work also at a = 1+2/d, if A is taken below 1+2/d_0 or 1+2/(d-1) instead of 1+2/d in (12). This is no contradiction, since such families have the larger critical exponents 1+2/d_0 and 1+2/(d-1). (For d = 2 one has 1+2/d = 2, and for d = 1 the paper claims (5) only for a < 2.)
- All caps in one strip of width r much larger than s_\*: Section 2 claims nothing for such a family. Going from width r to width s_\* by rescaling would cost a constant factor at each step. Section 2 never does this: each proof uses at most one intermediate width, and the induction on d_0 has at most d steps. So no loss in the number of scales can be hidden here.
- **a = 1+2/d.** The proof fails, as it must. In (12) there is no admissible A. This is not an accident of the method: for the lattice sum U of N_U caps T_U is about N_U, and for A > 1+2/d the integral in the first factor of (13) exceeds its allowed size by the factor N_U^{A-1-2/d}. The missing exponent is needed only for d_0 = d (Section 4). In Section 3 the inequality 2 min{1,1/(d(a-1))} > 1 fails at the same a. Nothing in Section 2 claims the endpoint for d_0 = d.

## 6. Cited theorems used in Section 2

1. Hardy-Littlewood-Sobolev, [FL, (1.1)]: Frank-Lieb, arXiv:1010.5821v3 (3 May 2012), p. 1: |int int f(x)g(y)|x-y|^{-lambda}| <= C ||f||_p||g||_p on R^N, 0 < lambda < N, p = 2N/(2N-lambda). Here N = 1, lambda = 2-q in (0,1), p = 2/q. Fits. Read at the source.
2. Stein-Weiss, Trans. AMS 87 (1958), Theorem (2.11), read only in a damaged scan text; Bergh-Loefstroem, Theorem 5.4.1 (p_0 = p_1 = p), text with damaged formulas. Used with p = 2, weights 1 and V on R^2 and 1 and V_ij on pairs times R^2. Fits; not needed because of the proof in F2.
3. Mihlin-Hoermander, Grafakos, Classical Fourier Analysis, 3rd ed., Theorem 6.2.7 (p. 446): bounded m with (int_{R<|xi|<2R}|D^alpha m|^2)^{1/2} <= A R^{n/2-|alpha|} for |alpha| <= [n/2]+1 is an L^p multiplier for 1 < p < oo. A symbol that is homogeneous of degree 0 and smooth off the origin satisfies this. Read in a text copy of the book.
4. [BD15, Proposition 5.5] (arXiv:1403.5335v3, read) and [DZ, Lemma 3.3] (not read) are only comparisons for 2.2.3; Cordoba and Fefferman are only credited. The proofs in the paper are complete without them.

## 7. Tests (folder `programs/A`; no proofs)

- `check_exponents.py`: 24 exponent identities of Section 2 and one for the two-bush example of part 5, exact symbolic algebra: all correct; sign conditions of (12) in 2457 rational cases: no failure.
- `check_arrays.py`: random arrays with very different sizes. Largest ratio 1.000 for (10) and for the Hoelder step of (11), 0.54 for Lemma 2.4. The HLS step stays below the sharp constant for q = 1.1, 1.3, 1.6, 1.9 and up to 3000 caps. (A first version gave "inf" by rounding in differences of partial sums; this was an error of my program and is corrected.)
- `check_overlap.py`, `check_overlap2.py`: non-quadratic phases. d = 1: at most 16 enlarged parallelograms at a sampled point for s = 1/16,...,1/1024. Lemma 2.2 for d = 3, d_0 = 1, 2, 3: overlap at most 21.8 b/(D s_\*), with b/(D s_\*) from 1.2 to 251 and no growth.
- `check_projection.py`: 2.2.3 for a non-quadratic phase, d = 3: thickness <= 3.1 s^2 for s from 0.1 to 0.0001; the eigenvalues of D^2 psi stay between lambda and Lambda.
- `check_bilinear_l4.py`: (17) at a = q = 2 on integer lattices (exact equations, search over complex coefficients by alternating maximization, so only lower bounds for the supremum): largest value found 1.84 (1+l^2/(D s_\*)).
- `check_d1.py`: sampled integrals for d = 1, N = 8, 16, 32 caps, bushes, random packets, sparse and unequal families, constant, decaying and growing weights: LHS/RHS of (5) is at most 1.39 in the 28 examples, and in each example it is smaller at N = 32 than at N = 8.

## 8. What I did not check

- Section 3, as a part of its own. I read it twice and checked only the places where Section 2 enters. I saw no error there, but this is not a verdict on Section 3. The estimates of Section 4 I did derive again, with Proposition 1.4 and Matousek's partition theorem taken as given; I found no gap.
- The sources of the theorems of Guth, Haussler-Welzl, Matousek and Rubio de Francia (they are not used in Section 2), and Section 5 (Strichartz estimates).
- The original pages of Stein-Weiss (the publisher's site refused the download); see F2.
- Who proved what first, and the comparison with the question of Bourgain and Demeter (reader D).
