# P344, reader F: report on arXiv:2612.48329v1

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026: one of six reports on the paper Z. Wan, K. Yang, "Lossless subcritical decoupling for positively curved hypersurfaces", arXiv:2612.48329v1. No human has checked it. The programs named in it are in the folder `programs/F`. References to internal files are removed; the mathematical text is unchanged. sha256 of the original report: 87c1095317d7f2de7ff7bba6e7fd531e0e2f44ed47d66ff3c068b55d981451e2.*

**P344: audit of arXiv:2612.48329v1 (Z. Wan, K. Yang), reader F**

31 December 2026. I read the TeX file (sha256 f43c781a..., checked), lines 60-2866, in three complete passes, first Section 4 and Section 2.3, then the rest. "l." means a line of this file. Notation of the paper: d = n-1, p = 2a, estimate (5) with 1 < q <= a < min(2, 1+2/d), width s_* of the smallest caps. I have written a text on the same problem with a smaller range, which this paper would overtake; I did not read the reports of the other readers.

## 1. Verdict

**Paper as a whole: CONFIRMED-SOLVED for all n >= 3 and all 2 < p < 2(n+1)/(n-1).** Theorem 1.1 answers the question of the sheet as it is stated, for every compact C^2 hypersurface with positive definite second fundamental form. I re-derived every estimate between (5) and Theorem 1.1. I found no error and no gap. The remarks in Section 2 are small and touch no statement. For n = 2 the paper itself proves only p <= 4 and quotes Du for p < 6; that is not part of this verdict.

| Statement | Lines | Verdict |
|---|---|---|
| Theorem 1.1, Theorem 1.2 | 110-118, 177-183; proofs 449-470, 2706-2711 | CORRECT |
| Prop. 1.3 (d = 1; induction step) | 226-231; 668-769; 2411-2418 | CORRECT |
| Prop. 1.4 (equal widths; unequal widths) | 265-274; 2089-2225; 2227-2388 | CORRECT |
| (8)-(14), Lemma 2.1, reduction 2.2.3 | 501-664, 786-848 | CORRECT |
| Lemmas 2.2, 2.3, 2.4, (20)-(22), Lemma 2.5 | 850-1241 | CORRECT |
| (23)-(25), Lemmas 3.1, 3.2, 3.3 | 1252-1722 | CORRECT |
| Props. 3.4, 3.5, 3.6, (34) | 1642-2087 | CORRECT |
| Prop. 4.1, (37), (38), (39) | 2390-2704 | CORRECT |
| Corollary 1.5 (periodic Strichartz) | 331-343, 2714-2787 | CORRECT |
| Corollary 1.6 (waveguides) | 399-410, 2794-2866 | CORRECT; it rests on Theorem 3.3 of Yang, arXiv:2612.31158v1, whose proof I also checked |

**Which step does what my own methods could not do, and is it right?** My route (stopping times, pruning, heat flow for r transversal waves) stops near p = 2(n-1)/(n-2). For n-1 transversal waves the flow is too weak beyond this exponent, even if all waves are focused at one point. One has to use curvature there, and one may not lose a factor at each scale. The paper does this in four moves, and all four are right.

1. *One scale only* (2.3.3). A near-extremizer of (5) is split at one mass scale s into two separated parts U, V whose masses are bounded below. Since q > 1, it is enough that the mixed integral of |UV|^a is o(K). No sum over scales appears.
2. *Curvature enters through Lemma 2.2.* Two groups of diameter l at distance D interact without loss if l^2 <= C D s_\*. This is used at the middle width l = (s s_\*)^(1/2). Lemma 2.4 passes from pairs of groups to tube averages. The result (22) has the gain K^(-c). It needs neither n-1 nor n transversal waves.
3. *The higher moment* (exponent A > a on U only) costs M^eps, where M is the number of hyperplanes that cover the velocities, and not the number of scales (Prop. 1.4). The iteration of Bourgain and Demeter starts once, from one transverse tuple. The price is H^C, and C does not depend on the number of steps (Prop. 3.4, 3.6).
4. *M is made a small power of K* (Section 4). Matousek's partition gives M ~ sigma^(-d) hyperplanes, sigma a power of 1/K. Each cap is grouped at a width comparable to the distance of its velocity to these hyperplanes. Then at every high frequency only groups of total mass <= sigma contribute, which gives (38). The choice of sigma in l. 2684 leaves the factor K^(-delta), delta = (q-1)(A-a)/(2A) > 0.

## 2. Findings (all small)

1. **l. 2433-2434, cosmetic.** "since delta < 1/2" also uses K >= 1. This is true, because one cap gives the ratio 1 in (5).
2. **l. 2466-2476, cosmetic.** In Matousek's theorem a simplex may be unbounded, and one class may lie in the whole space. The argument stays valid. It uses only that the set is convex and that its boundary lies in at most d+1 facet hyperplanes. The whole space is crossed by every hyperplane.
3. **l. 1968-1969 and 2038, cosmetic.** In arXiv:0811.2251v2 the theorem of Guth that is needed is called Theorem 2 (the paper cites "Theorem 1.3"; I could not open the journal version). Repeated cylinders can be moved a little to make them different, and general weights follow as the paper says.
4. **l. 110-118 and 148-158, match with the question.** Theorem 1.1 is stated for Schwartz functions. For f_theta in L^p multiply by psi(eta z), where psi(0) = 1 and the Fourier transform of psi has compact support, enlarge C_0, and let eta tend to 0. Bourgain and Demeter use overlapping regions and sharp Fourier restrictions. One can cut each f_theta by half-space multipliers in xi (bounded on L^p by the Hilbert transform) so that the pieces sum to f, or one can use the smooth partition of the paper. Both ways are complete.
5. **l. 1301, trivial.** A common dyadic ancestor of all terminal cubes exists if the coarser grids are chosen suitably. This is possible for a finite set.
6. **No explicit constant.** The proofs are by contradiction (extremizing sequences, weak limits). So the paper gives no bound for C(p,S,C_0) as p tends to the critical exponent. The question does not ask for one.

## 3. Table of steps

All steps are **OK**. The table says what I verified. K is always the best constant in (5) for the class named in the text.

| No. | Lines | Step and check |
|---|---|---|
| 1 | 441-470 | Theorem 1.1 from 1.2: P + chi(./r)R keeps (2) since D^2(chi R) = o(1). Boxes lie in (3) with s = delta^(1/2). Boundedly many centres per grid cube, finitely many patches. |
| 2 | 472-509 | Rescaling keeps (2), (3), (4) and the covering condition. A sum below a larger cube satisfies (3) with the same C_0 if C_0 >= sqrt(d). (8) is Taylor's formula. |
| 3 | 511-568 | P_iW_i <= C W_i for L > d+1+B. \|f_i\|^2 <= C T_i. (9): only pairs of centres at distance O(s) survive the average over spatial balls of radius 1/s. |
| 4 | 570-630 | (10): Hölder with 1/a, (q-1)/a, (a-q)/a. (11): weights (T_i^(A-a) W_i^(a-q))^(1/(A-q)). (13): powers of T_U cancel, the exponents sum to 1, positivity needs A < a/(2-a). (14): fixed deficit since q > 1. |
| 5 | 636-664 | Lemma 2.1: norm 1 on L^u, eta^(1/2) on L^2, interpolation gives eta^((a-u)/(2-u)) for the a-th power. The conical symbols are homogeneous of degree 0 and smooth off the origin. |
| 6 | 668-769 | d = 1. Overlap: \|r^2-r'^2\| <= C s(s+r+r') gives \|r-r'\| <= C s. (15) by duality for fixed k; the window with velocity phi'(c_k) enlarges the parallelogram by a bounded factor since \|phi'(c_k)-phi'(y_0)\| <= C r. Interpolation of weights with exponent 2-q in (0,1). Hardy-Littlewood-Sobolev with 2/q. Fourth and second moments with powers a-1 and 2-a. |
| 7 | 786-848 | One velocity hyperplane. psi = min over the last variable has the same Hessian bounds (Schur complement). \|xi_d - r(xi')\| <= C s gives thickness s^2. Slices x_d = y - beta t, weights satisfy (4) there, Minkowski in L^q(dy). Uses Prop. 1.3 in dimension d-1 only. |
| 8 | 876-908 | Lemma 2.2, geometry. c'-c is parallel to L, so \|pi Delta\| ~ D by convexity. In the sheared, modulated coordinates tau+tau' = j s_* \|pi Delta\| + O(b), b = D s_* + l^2: the first family has tau = O(l^2), the second tau' = Delta.xi' + O(l^2), and xi' is within O(s_*) of L. |
| 9 | 910-956 | Overlap O(b/(D s_\*)) by i+j and j. Local L^2 estimate with the kernel P. The weights vary slowly on the dual rectangle because all sheared velocities are O(D) and b >= D s_\*. Jensen needs a <= 2. |
| 10 | 958-973 | Strips lie within (B_0+1)s_* of a (d_0-1)-plane, because v is parallel to L. Induction on d_0 and (10). No constant depends on D, l, s_*. Translations are harmless: only supports, (4) and masses are used. |
| 11 | 977-999 | Lemma 2.3: Lemma 2.2 at width h, where l^2/(Dh) = O(1); the new masses sum to K_1^(1/a), so the bound is C K_1. |
| 12 | 1003-1082 | Lemma 2.4: r gamma + 1 - gamma = q. (20): the measures m_j P_j(y)dy have mass <= 1, E_i of the integral of Z_i^2 is <= K, and the average of (17) is <= D_0. Result D_0^(q-1) K^(2-q). |
| 13 | 1084-1120 | Splitting: the largest mass tends to 0 since W >= W_i and W >= W-W_i. U lies in a cube of diameter s/10, so its mass is < 1/2 by the choice of s; both masses are >= c_d. Discarded mass <= C kappa_0. |
| 14 | 1122-1157 | (22): l^2/(D s_*) <= 1/kappa_0, so D_0 <= C kappa_0^(-a/2). Interpolation with weight 2(a-1)/a < 1 gives kappa_0^(-(a-1)(q-1)) K^(1-2(a-1)(q-1)/a). Only spatial translations are used, so the diameter of V plays no role. |
| 15 | 1163-1237 | Lemma 2.5: \|tau-phi(xi',0)\| <= C s s_* = C l^2. Velocities v_H without components orthogonal to L, \|grad phi(c_i)-v_H\| <= C s, hence W_H satisfies (4) with v_H. Prop. 1.3 in dimension d_0 < d at (A,q) on slices x''. Final power K^(1-2 theta (a-1)(q-1)/a), theta as in (12). |
| 16 | 1259-1299 | (23): K(M) <= C M^(2a-q). The maximum of K(M)M^(-alpha/2) on [1,N] is at M with log M/log N -> 1. The bound K(m) <= m^alpha M^(o(1)) is uniform in m. (24) is the triangle inequality. |
| 17 | 1318-1340 | Lemma 3.1: the ranges are {hyperplanes: dist(p,.) <= r}, intersections of two half-spaces in the parameters. Labels below v cover v if C_1 >= Lambda sqrt(d)/2. Net with eps = m/(2M(u)). |
| 18 | 1346-1394 | Lemma 3.2: gain M^(-alpha eta_0 theta/(2a)) against M^(a eta) hyperplanes. The limit gives 1 <= (rho^q+(1-rho)^q)^(1/(2a)), so rho = 1. |
| 19 | 1396-1410 | (25): at depth j_0-1 a ball has mass > 1/2; it meets O(1) cubes; those with <= M^(1-eta_0) labels have mass o(1) by (24). Then Lemma 3.2. |
| 20 | 1440-1482 | Retained probability 3/8-o(1) >= 1/4. Number of classes (n+1)^(9n+1) = M^(o(1)) for n ~ (log M)^(1/2). S is asymptotically constant on E at continuity points of nu. |
| 21 | 1484-1514 | (27) with q = a: K(m) is applied at the starting width to waves which satisfy (3) with the original C_0. New waves are allowed: covers and label counts depend only on positions and old labels. |
| 22 | 1521-1582 | Gap case: Omega <= C M^(-alpha h/a+o(1)) + M^(-100). (28): the part \|xi\| <= C s_* is O(1); on the rest s_*^2 <= C s\|xi\|, so Lemma 2.1 applies with mass <= Omega. |
| 23 | 1584-1640 | Localization to balls of radius 1/s, width r_1 ~ C s^(1/2), again the original C_0. beta(A-a) = (a-1)(1-beta). Final inequality contradicts h > 0 since alpha <= a and 1-v-h >= 1/2 >= h. |
| 24 | 1684-1722 | Prop. 3.4 implies Lemma 3.3: k_J = (3 2^J+1)D. The set of bad x has proportion < 4/9. The second exponent is <= -3C' 2^(-J)+o(1) because (2 beta_*)^J is large. J is fixed before M tends to infinity. |
| 25 | 1742-1772 | Prop. 3.5: whole cubes of width r, s <= r^2 <= 2s, absorb the O(s) thickening. The hyperplane may depend on the ball: for each ball the right side is enlarged to all Q before the sum over the balls (Minkowski in l^a). |
| 26 | 1789-1824 | (32): H^(2a-1) from the triangle inequality, (11) in each group, Hölder. The discard threshold L_0 is a fixed power of 2H. All T_theta are slowly varying on the balls since k_0 >= j_*. |
| 27 | 1826-1871 | Omitted cubes have distance >= (C_1-Lambda sqrt(d)/2) r >= s from Pi. (33): Pi is fixed before the sum over balls. The cap is fixed by averaging with probabilities m_theta. The powers of H depend only on d, a, A. |
| 28 | 1873-1897 | (31): lower bound for the integral of T^a, then (19) with r = d+1, q = a, gamma = (a-1)/d, then one choice of translations. |
| 29 | 1902-1953 | Narrow case gives max K_Q. \|det B\| is a product of d distances >= s, so the inverse of B has norm <= 2^D. X_2(k_0,2^(k_0)) >= c H^(-C) by Bernstein. X_(2a) <= max K_omega/K_* <= 1. |
| 30 | 1955-2048 | (34): v_omega is within O(2^(-3D)) of an axis. The bandwidth along v_omega is O(1/rho) without a factor 2^D. Tube weights sum to (rho/r)^d (sum A^(2/u))^(u/2). Guth's inequality gives (r/rho)^(d+1), which cancels. Then Hölder from 1/d to 2a/((d+1)u). |
| 31 | 2050-2087 | k_(i+1) = 2k_i-D, because the uncertainty in the old variables is 2^(D-2k_i). 1/u = beta_\*/2+(1-beta_\*)/(2a). C_J = C^(1+beta_\*+...). H enters only through the first tuple. |
| 32 | 2091-2148 | Two scales. q = a: Lemma 3.3 and the choice of R. q < a: on balls of radius s/s_* the weights are constant; the known unweighted estimate goes down to width l with cost M^(o(1)); sum with (10); contradiction to (24) if (2a-q) eta < alpha eta_0/2. |
| 33 | 2150-2196 | D_0/K(M) <= M^(-alpha eta_0/4) by Lemma 2.3 (q = a) or Lemma 2.2 (q < a). (35): exponents beta/2, beta/2, 1-beta. With (20): gain (D_0/K)^((q-1)(1-beta)). |
| 34 | 2198-2225 | Groups in s-cubes have mass <= 1/2 by the choice of j_0. Order of choices: tolerance, kappa_0, eta_0, eta. Loss M^(2a eta) < gain. Final contradiction for small tau. |
| 35 | 2243-2308 | (36) by duality with g supported in E. Groups 1+s_i dist(x,E) ~ 2^j; for j >= 1 at most two dyadic widths at each x; periodization and Parseval; weak (1,1). Group weights are <= C 2^(Cj) u. |
| 36 | 2310-2358 | Median width: masses <= 1/2 on both sides. The integral in u gives (W_U+W_V)^(q-a). Mixed term J_k^(1-theta/a). For M = 1: 1 <= 2^(1-q)+o(1), impossible. |
| 37 | 2361-2388 | General M: ancestors with few labels cost M^(-alpha eta/2+o(1)); the others are covered by M^(eta+o(1)) hyperplanes; a^2 eta < alpha theta. |
| 38 | 2420-2447 | Trivial ranges: Cauchy-Schwarz; for s/s_* <= C kappa_0^(-2) Prop. 1.4 with one hyperplane per cap and eps = a delta/(2d). |
| 39 | 2449-2479 | (37): crossed simplices contain O(R^(-1/d)) N_0 <= sigma N_0/2 points. In a simplex that is not crossed, the segment to the projection on H leaves the simplex, so dist(x,Gamma) <= dist(x,H). Perturbation l/4 and rational masses are harmless. |
| 40 | 2481-2516 | Three translates: r_max/3 is r/3 or 2r/3 modulo r, so one grid has margin >= r/3. Parity and C_* > 2 Lambda sqrt(d) make cubes of one colour disjoint. Margin after support: r/3 - C_0 s_* >= r/8. |
| 41 | 2518-2553 | Prop. 1.4 (unequal widths) at (A,q) with C_1 = 2C_*+Lambda sqrt(d), kappa = 1/8, fixed weight constants. New masses <= C K^(1/q) m_D. Result C_eps M^eps K. |
| 42 | 2555-2616 | (38): the sum of pi_D is <= 1 (Hölder). Thickening error (s+r_D)s_* <= 2 r_D l <= C r_D\|h\|. Contributing terminal velocities are in the set of (37) since C_* > 1+2C_3+2 Lambda sqrt(d), and C_3 does not depend on C_*. So the pi_D sum to <= sigma^((q-1)/(a-1)), and Lemma 2.1 gives sigma^((q-1)/(3-a)). |
| 43 | 2617-2643 | Sum over the rectangles and removal of the projection Pi use only the variation of W_D at width s_*, so r_D/l may be large. |
| 44 | 2645-2666 | (39): the low part of \|U_D\|^2 is bounded by the l-averages; P_D P_H <= C P_H because the metric of H is bounded by that of D. |
| 45 | 2668-2704 | Balance: both terms are K X^(-2(a-1)(q-1)/a), X = kappa_0^(a/2) K; M^(a eps/(2A)) <= C X^delta; total K X^(-2 delta + delta). |
| 46 | 2714-2787 | Corollary 1.5: \|A_(Lr)\| <= ceil(2L)^d \|A_r\| by residue classes. The reflected supports lie in caps of width 1; the cutoff eta(x/R) cancels. Each group has O(min(N, M_G)) terms. Lower bound: all phases are <= pi/4 for t <= 1/16. |
| 47 | 2794-2866 | Corollary 1.6: induction on j with tau = 1/d. j = 0: M_(\|J\|G) <= C\|J\|^(-d_2/2) M_G gives the power d_1/(pd) of \|J\|. Short intervals: \|I meets J\|^((d_1-j+1)/d) <= \|J\|^((d_1-j)/d) \|I\|^(1/d). Unit intervals: Hölder with (d-j)/d, (j-1)/d, 1/d, then duality. |

**Logic.** Prop. 1.3 below dimension d gives Lemma 2.5 (dimension d, planes L of dimension < d). This gives Lemma 2.2 with d_0 = d, then Prop. 1.4 in dimension d (first q = a, then q < a, then unequal widths), then Prop. 4.1, then Prop. 1.3 in dimension d. Prop. 1.4 uses Prop. 1.3 only in lower dimensions (steps 7, 15). There is no circle.

## 4. Cited theorems

| Theorem | Where read | Hypotheses and use |
|---|---|---|
| Guth, endpoint multilinear Kakeya | arXiv:0811.2251v2 (2 Jul 2009), Theorem 2 | Unit cylinders in R^n, all determinants of directions >= theta > 0; exponent 1/(n-1), constant C(n) theta^(-1/(n-1)). Used with n = d+1, theta >= 1/2, scaled to radius r. Fulfilled (step 30). |
| Haussler, Welzl | Discrete Comput. Geom. 2 (1987) 127-151, Theorem 3.8 (p. 137) | Range space of finite dimension, finite set, 0 < eps < 1: net of size O((d/eps) log(d/eps)). Fulfilled (step 17). |
| Matousek, partition theorem | Discrete Comput. Geom. 8 (1992) 315-334, Theorem 3.1 | n points in E^d, d >= 2, integer 2 <= s < n, r = n/s: classes of size in [s,2s), crossing number O(r^(1-1/d)); "crosses" = meets but does not contain. Used with s = N_0/R >= 2. Fulfilled. |
| Hardy-Littlewood-Sobolev | Frank, Lieb, arXiv:1010.5821v3, (1.1) | 0 < lambda < N, p = 2N/(2N-lambda). Used with N = 1, lambda = 2-q, p = 2/q. Needs q > 1. Fulfilled. |
| Bourgain, Demeter | arXiv:1403.5335v3, Section 1 | Wording of the question and of f_theta. The paper does not use their theorem in its proof. |
| Stein, Weiss 1958 | not openly available to me (ams.org answers 403) | Needed only for p = 2 and one operator on two weighted L^2 spaces. This is the three-lines theorem for w^z. |
| Rubio de Francia 1983 | not reachable (server error) | The paper recalls the argument; I re-derived it (step 35). |
| Yang, lifting theorem (only for Corollary 1.6) | arXiv:2612.31158v1 (18 Dec 2026), Theorem 3.3 (p. 12), proof in Section 4 (pp. 16-21) | 2 < p <= 4, tau = (p-2)/4, interval hypothesis. I checked its whole proof and found it right (`DERIVATIONS.md`, part N). Fulfilled with p = 2+4/d, d >= 2. |
| Mihlin-Hörmander | standard | Homogeneous symbols, smooth off 0. |

## 5. Tests (plausibility only, no part of the proof)

`programs/F/exponents.py` checks the exponent identities exactly with a computer algebra system: (10)-(13), Lemma 2.1, (19), (20), (22), Lemma 2.5, gap case, (32), (35), 1/u, k_J, 2 beta_* = 1 exactly at a = 1+2/d, 3.4, Section 4, d = 1. All are right. `programs/F/numeric.py` and `programs/F/bilinear.py` use floating point.

- T2: the discrete inequality in l. 748-758, n = 64, a = 1.7: ratios 3.9, 2.5, 1.3, 1.0 for q = 1.02, 1.2, 1.5, 1.7; the bounds of (1.1) in Frank-Lieb are 99, 9.0, 3.0, 1.8.
- T3: margin r/3 with three grids: no violation in 20,000 cases. T4: nested cubes of one colour: none of 158,616 pairs for C_* = 3 (> 2 Lambda sqrt(d) = 2.83); 993 pairs for C_* = 0.4. So the condition on C_* is really needed and works.
- T5: (19) on random data: the ratio is at most 0.88.
- T6: Lemma 2.2 for two lattice blocks of n^d caps at distance N, d = 1, 2, 3, n <= 64, 10n <= N <= 64 n^2: the left side divided by (1+n^2/N)^(a/2) stays below 2.

## 6. Questions that all readers looked at

- **(a) Uniformity.** K, K(m), K_w, K_s, J_k(M) are always applied to the terminal caps with their original parameters. K(m) is used at an intermediate width only in (27) and in l. 1589-1597, for q = a (no weights) and with the original C_0, C_1. Enlarged parameters occur only in 2.2.3, in lower dimensions, in Lemma 2.2, and in Prop. 1.4 after it is known for all parameters. No constant depends on the number of caps or scales, s_*, the diameter, kappa_0 or sigma, except where it is written.
- **(b) Weights.** All variants satisfy (4) (steps 4, 7, 15, 41). q > 1 is really used: Hardy-Littlewood-Sobolev, the deficit in (14), gamma > 0 in (19).
- **(c), (d)** See steps 8-10, 12, 14. In (22) one needs only that T_U is comparable on spatial balls of radius 1/l; it holds in both uses (l. 1194-1212 and 2651).
- **(e), (f), (g)** See steps 16-31. The vector of label counts is the same for all paths in E, and the exponent C' does not depend on J, j_* or s.
- **(h), (i), (j)** See steps 32-37 and 38-45. In Section 4 sigma is chosen after all constants, eps depends only on d, a, q, A, and the bound for s/s_* is fixed before the partition.
- **(k) The critical exponent.** The proof fails at a = 1+2/d, as it must. First, 2 beta_* = 1 there, so Prop. 3.4 gives no contradiction. Second, Section 4 needs Prop. 1.4 at some A > a. For A > 1+2/d Prop. 1.4 is false: a full block of N^d lattice caps is covered by M = N hyperplanes and has K >= c M^(d(A-1-2/d)). With a = 1+2/d this loss is sigma^(-d^2 a(A-a)/(2A)), and it is larger than the gain sigma^((q-1)(A-a)/(2A(3-a))). Convexity is used in 2.2.3 (Schur complement), in Lemma 2.2 (\|pi Delta\| ~ D) and for d = 1, so the false hyperbolic case is not "proved". One cap: ratio 1. All caps near a line or a plane: Lemma 2.5 with d_0 < d. Very unequal masses: the largest mass tends to 0 for a near-extremizer (step 13), and Lemma 2.1 and (38) count mass, not caps.

## 7. What I did not check

- The statements in the introduction about other papers (Du, Guth-Maldague-Wang, Wei, Lai-Xu, Herr-Kwak and others). The proof does not use them.
- The original papers of Stein-Weiss and Rubio de Francia, and the journal version of Guth (see Section 4).
- The claim for n = 2, 4 < p < 6 (Du).

## 8. Source status

arXiv:2612.48329, only version v1, 30 December 2026, 36 pages, not refereed. The authors say (l. 2880-2888) that they used ChatGPT for ideas, proof strategies, preparation of the text and preliminary checks, and that they take full responsibility. The text is a complete proof with standard cited theorems; there is no formal proof. The written derivations of the critical steps are in `DERIVATIONS.md` (parts A-M for P344, part N for Corollary 1.6).
