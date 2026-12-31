# P344, reader C: report on arXiv:2612.48329v1

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026: one of six reports on the paper Z. Wan, K. Yang, "Lossless subcritical decoupling for positively curved hypersurfaces", arXiv:2612.48329v1. No human has checked it. The programs named in it are in the folder `programs/C`. References to internal files are removed; the mathematical text is unchanged. sha256 of the original report: cc40dc2c41cc5cde973afd8979403dd8b132fb7b192f380e96223c25581d9a76.*

**AUDIT, reader C: arXiv:2612.48329v1 (30 Dec 2026), Sections 3.2.4, 3.2.5 and 3.3**

Paper: Zhiqiang Wan, Kailong Yang, "Lossless subcritical decoupling for positively curved hypersurfaces".
Files as given (TeX sha256 f43c781a..., PDF 08dcc054...). "Line n" means line n of the TeX file. Equation numbers are those of the PDF.
Date of this report: 31 December 2026. I went through the part twice. The second time I re-derived each line again with the TeX source open. I knew my first notes then, so the two passes are not independent of each other.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Proposition 3.5 (contribution near a hyperplane), lines 1742-1766 | CORRECT |
| Proposition 3.6 (selection of transverse caps), lines 1774-1896 | CORRECT |
| (34), ball inflation with Guth's theorem, lines 1955-2048 | CORRECT |
| Proposition 3.4 (inequality at two depths), lines 1659-1675, proof 1901-2087 | CORRECT |
| Deduction of Lemma 3.3 from Proposition 3.4, lines 1684-1722 | CORRECT |
| Section 3.3 for q = a, lines 2091-2225 | CORRECT |
| Section 3.3 for 1 < q < a, lines 2091-2225 | CORRECT |

Together: the equal-width assertion of Proposition 1.4 follows, if the statements used from Sections 2, 3.1 and 3.2.1-3.2.3 are correct. I re-derived those too, as far as my part uses them (list in Section 3.3 below), and found no error. I found no gap and no wrong step. The findings below are cosmetic.

This verdict does not cover Section 3.4 and Section 4, where different widths are combined and the factor M^eps is removed. The main theorem needs them. See Section 6.

## 2. Findings

None of these findings needs a change of the proof.

1. **Line 1969, number of the cited theorem.** The paper cites Guth's result as Theorem 1.3 of Acta Math. 205 (2010). In arXiv:0811.2251v2 (2 July 2009) the statement is Theorem 2. The journal version did not open for me, so I could not check the number 1.3. The content is what the paper needs. Cosmetic.
2. **Line 1972, condition 2^j <= r in (34).** The proof uses only r <= rho = 2^{2j}. The lower bound for r is not needed. It is true in all applications. Cosmetic.
3. **Lines 1782, 1867, 1874, 1879, 1942, factors H^{-C}.** For H = 1 this factor is 1, and the bounds hold only with an additional fixed constant. The sign "greater up to a constant" allows this, and the proof itself works with powers of 2H (lines 1823, 1848, 1850). Cosmetic.
4. **Lines 2128-2139, the symbols W_v and W_w.** They are not defined there. They must be the sums of the original weights over the retained terminal caps below v and below w. Then W >= sum of the W_w, and the later steps are right. Cosmetic.
5. **Lines 2122-2125, "the cost is M^{o(1)}".** This uses the case q = a of the equal-width assertion for a larger C_0, because the windows chi_B enlarge the supports. It is allowed: by lines 2093-2096 the case q = a is available for all fixed parameters. A reference at this place would help the reader. Cosmetic.
6. **Line 1831.** The proof gives the separation r = 2^{-floor(j_\*/2)}, which is larger than the stated s = 2^{-j_\*}. The weaker bound is enough. Remark only.

Objections that I tried and that failed:

- *"The exponent of H grows with the number of steps."* It does not. H enters in the discard (L_0), in the d+1 selections (sigma) and in the last use of (32). All this happens once, before the iteration. Afterwards only X_2(k_0, 2^{k_0}) >~ H^{-C} is used.
- *"The factor 2^D enters (34)."* It does not. The bandwidth of F_omega(B y) along v_omega is v_omega . B^T zeta = (B v_omega) . zeta, and B v_omega = (-grad phi(c_omega), 1). So the bandwidth is that of the original wave, O(2^{-2j} + s_\*^2) = O(1/rho). The factor 2^D appears only in the angle (2^{D-4D}) and in the uncertainty of the local L^2 step (2^{D-2k_i} = 2^{-k_{i+1}}).
- *"There is a loss in rho/r."* There is none. Each family gives (rho/r)^d, the d+1 families have the power 1/d, and this cancels (r/rho)^{d+1} exactly. Test D shows that the exponents are exactly right for tubes through one point.
- *"K_\* is used with enlarged parameters."* It is not. In all places the constants K_\*, K_Q, K_omega, K(M), K(m) are applied to sums of the original terminal waves. Enlarged parameters occur only for whole ancestor cubes, and there only estimates are used that are available for all parameters (dimension d-1, and case q = a when q < a).
- *"The hyperplane in (33) depends on the ball."* In (33) the hyperplane is fixed first, and then one sums over the balls. In (30) it may depend on the ball, and the proof allows it, because the right-hand side contains all Q.

## 3. Table of steps

### 3.1 Sections 3.2.4 and 3.2.5

| No. | Lines | Step | Result |
|---|---|---|---|
| C1 | 1726-1735 | s = 2^{-j_\*}, r = 2^{-floor(j_\*/2)}: r^2 = s or 2s, and r >= s. | OK |
| C2 | 1752-1757 | chi_B F_Q satisfies (3) at width r with a fixed larger C_0: the window adds O(s) = O(r^2) to the thickness, because the gradient of phi is bounded on the enlarged unit cube. | OK |
| C3 | 1757-1763 | One-hyperplane estimate of 2.2.3 at width r with q = a. The constant does not depend on the hyperplane or on B. Adding the remaining Q on the right is allowed. | OK |
| C4 | 1764-1766 | l^a norm in B, Minkowski, sum of \|chi_B\|^{2a} bounded: (30). | OK |
| C5 | 1768-1770 | On a broad ball the norm of F - F_Pi is at least half the norm of F, for every Pi. | OK |
| C6 | 1790-1796 | Integral of T^a <= sum m_theta^{1-a} int T_theta^a <= K_\*. Uses sum m_theta = 1, Jensen for the probability kernels, and K_\* for the subfamily below theta. | OK |
| C7 | 1797-1814 | (32). For one hyperplane (11) at exponents (A, a) with the weights T_theta gives int \|F_j\|^{2A}/T_j^{A-a} <~ K_* m_j^a. It needs Prop. 1.3 in dimension d-1 at (A, a), and A < min{2, 1+2/d} < 1+2/(d-1) holds. In \|F_j\|^{2a} = (...)^{a/A} (T_j^a)^{1-a/A} the powers of T_j cancel. At most H groups give H^{2a-1}. | OK |
| C8 | 1816-1824 | Discard. T_theta is comparable on B, since 2^{j_\*} <= 2^{k_0}. The discarded part is at most C H^{2a-1} L_0^{-(1-a/A)} K_\*, so a fixed power L_0 of 2H leaves K_\*/8. | OK |
| C9 | 1826-1836 | For theta in I_Pi: distance >= (C_1 - Lambda sqrt(d)/2) r >= r >= s. F - F_Pi = F_{I_Pi} is an identity of finite sums, no projection is used. | OK |
| C10 | 1837-1845 | (33): balls with T_{I_Pi} <= sigma T carry at most C H^{2a-1} K_* sigma^{a(1-a/A)}. | OK |
| C11 | 1847-1868 | Selection. Through at most d points there is a hyperplane. Caps with T_theta < sigma m_theta T/2 contribute at most sigma T/2. Hoelder gives mass of G(B) >= (sigma/2)^{a/(a-1)} L_0^{-1/(a-1)}. Averaging with weights E(B) gives one cap in I_Pi that works on a part H^{-C} of the mass. The number of caps and very unequal masses play no role. | OK |
| C12 | 1868-1871 | d+1 selections. The exponent depends only on d, a, A. No dependence on j_*, on the depth or on the number of caps. | OK |
| C13 | 1873-1880 | (32) for all caps on the retained union gives int T^a >~ H^{-C} K_\*. There T_{theta_i}/m_{theta_i} >~ H^{-C} T, so the integral of the product is >~ H^{-C} K_\*. | OK |
| C14 | 1882-1896 | (19) with r = d+1, gamma = (a-1)/d, no weights. E_i has mass one and int \|G_i\|^{2a} <= K_* for each translate. Solving for the product integral gives the power d/(a-1), and Fubini gives fixed translations: (31). | OK |
| C15 | 1903-1911 | The E-mass is at least int \|F\|^{2a} >= K_\*/2, so narrow or broad balls carry K_\*/4. Narrow case: K_\* <~ (sum_Q \|\|F_Q\|\|^2)^a <= max K_Q. | OK |
| C16 | 1911-1914 | Translations and division by sqrt(m) do not change supports. The bound with K_omega stays true, and each family has mass one. | OK |
| C17 | 1915-1922 | \|det B\| = product of the d successive distances >= s^d. Cofactors: \|\|B^{-1}\|\| <= C s^{-d} <= 2^D for D = d j_* + C_{d,Lambda}. | OK |
| C18 | 1939-1943 | Bandwidth in y is O(2^{-k_0}), because B^T is bounded. Bernstein and (31): X_2(k_0, 2^{k_0}) >~ H^{-C}. The determinant cancels. | OK |
| C19 | 1945-1953 | X_{2a}(j, r) <= max K_omega/K_* <= 1: Hoelder with d+1 factors, Minkowski in L^a, kernels of mass one, determinant cancels. | OK |
| C20 | 1955-1965 | u = max{2, 2ad/(d+1)} satisfies 1/u = beta_\*/2 + (1-beta_\*)/(2a) and 2a/((d+1)u) <= 1/d. 2 beta_\* > 1 holds exactly for a < 1+2/d. | OK |
| C21 | 1974-1979 | \|v_omega - e_i\| <= 2^D O(2^{-4D}). All determinants of unit directions are >= 1/2 for large j_*. | OK |
| C22 | 1979-1992 | Axial bandwidth O(1/rho), see Section 2. | OK |
| C23 | 1993-2016 | One-dimensional Bernstein, Jensen with u >= 1, convolution with w_r, average over the transverse r-disk. The density is at most C (rho/r)^d w_rho(z - y_0). The total weight is at most C (rho/r)^d A_omega, by w_rho * w_r <~ w_rho (L' > d+1). | OK |
| C24 | 2018-2028 | Hoelder for u >= 2 with the individual weights A_omega^{2/u-1}. The sum of all weights is C (rho/r)^d (sum A_omega^{2/u})^{u/2}. | OK |
| C25 | 2029-2040 | Guth's theorem in dimension n = d+1 with exponent 1/d, scaled by r. Different directions inside one family are allowed there. Weights: rational weights by repetition, then monotone limits. | OK |
| C26 | 2040-2048 | Hoelder on the ball lowers 1/d to 2a/((d+1)u), which gives the exponent a/(d+1). Integration in y_0 gives (34). The constant does not depend on j, r, rho, D, H. | OK |
| C27 | 2051-2059 | k_i = (3*2^i+1)D, r_{i+1} = 2^{2k_i} = 2^{k_{i+1}+D}, 2^{k_i} <= r_i <= 2^{2k_i}. | OK |
| C28 | 2059-2067 | Local L^2 step: frequencies differ by at most C 2^{D-2k_i} = C 2^{-k_{i+1}}, so each cube has boundedly many partners. | OK |
| C29 | 2069-2075 | X_2(k_i, r_i) <~ X_2(k_{i+1}, r_{i+1})^{beta_\*} X_{2a}(k_i, r_{i+1})^{1-beta_\*}. | OK |
| C30 | 2075-2087 | J steps: C_J = C^{1+beta_\*+...+beta_\*^{J-1}}. H appears only at the start. This is (29). | OK |
| C31 | 1684-1722 | Deduction of Lemma 3.3. J is chosen from alpha (2 beta_\*)^J nu(...) > 6C'. This is no circle, because C' does not depend on J. Fubini gives x with nu_x(4dr) <= 3\*2^{-J}. The depths differ by O(1) from continuity points. Both terms of (29) tend to zero. | OK |

### 3.2 Section 3.3

| No. | Lines | Step | Result |
|---|---|---|---|
| C32 | 2092-2097 | Choice of q. If q < a is chosen, the case q = a is true for all fixed parameters. | OK |
| C33 | 2098-2109 | q = a: S -> 0 at width l = s 2^{-floor(4R/5)} by (26). At h = s 2^{-R} each limit law has mass >= 1/2 on [1/2, 1]. So it is not the point mass at 0, and by Lemma 3.2 it has no atom at 0. | OK |
| C34 | 2111-2127 | q < a, inside one s-cube scaled to size one. The terminal weights are comparable on balls of radius s/s_\*. The windows give thickness s_\*/s, so the case q = a can be used down to width C sqrt(s_\*/s), at cost M^{o(1)}. l/s is this width up to a factor bounded above and below. | OK |
| C35 | 2129-2142 | (10) on each ball with masses m_v/m_w. The sum over the balls is controlled by the decay of the windows and (4). sum_v (m_v/m_w)^{1-q} m_v^q = m_w^q. Result M^{o(1)} K(M^{1-eta_0}) m_w^q, with original parameters. | OK |
| C36 | 2143-2148 | The s-cubes lie near O(M^eta log 2M) hyperplanes. The triangle inequality costs M^{(2a-q) eta}. With (23) the integral is o(K(M)), but by (24) a part of mass bounded below has integral >= c K(M). Contradiction. | OK |
| C37 | 2151-2156 | Order of choice: tolerance, kappa_0, subsequence, eta_0, eta, then M large. No choice depends on a later one. No atom at 0 is needed for eta_0, and S -> 0 at width l for eta. | OK |
| C38 | 2158-2168 | q = a: l^2/(kappa_0 s h) ~ 2^{-3R/5}/kappa_0 -> 0, so Lemma 2.3 gives D_0 <~ K(M^{1-eta_0}). q < a: l^2 <= 2 s s_*, so (17) gives D_0 <~ kappa_0^{-a/2}. D >= 10 C l holds for large M in both cases. D_0/K(M) <= M^{-alpha eta_0/4}. | OK |
| C39 | 2170-2190 | (35). With beta = (a-1)/(A-1) the powers of \|U\|, \|V\|, T_U, T_V, W are right and the Hoelder exponents beta/2, beta/2, 1-beta sum to one. (11) at (A, q) on each side gives K(M). Local orthogonality at width l gives the rest. The two hyperplanes may differ. | OK |
| C40 | 2190-2196 | (20) and (35): K^beta (D_0^{q-1} K^{2-q})^{1-beta} = K (D_0/K)^{(q-1)(1-beta)}. | OK |
| C41 | 2199-2209 | Random grid of side s: loss <= C kappa_0. A group lies in a ball of radius sqrt(d)(s+l)/2 <= sqrt(d) s, so its mass is <= 1/2 by the choice of j_0. Discarding < 1/8 gives masses in [1/4, 3/4] and [1/8, 3/4]. | OK |
| C42 | 2211-2225 | Pairs of hyperplanes cost M^{2a eta+o(1)}, and 8a eta < alpha eta_0 (q-1)(1-beta) is enough. m_1^q + m_2^q <= (3/4)^{q-1}. (14) and the triangle inequality give 1 <= (3/4)^{(q-1)/(2a)} + tau^{q/(2a)} + o(1), which is false for small tau. q > 1 is needed here and in C40. | OK |

### 3.3 Statements outside my part that it uses

I re-derived the following from the source and found no error: rescaling and the rule for constants (2.1.2); (8), (9), (10), (11); the exponent A in (12) with (13) and (14); Lemma 2.1; the case d = 1 with (15), (16); the one-hyperplane estimate (2.2.3); Lemmas 2.2, 2.3, 2.4; (20) and (22); Section 2.3.3 and Lemma 2.5; (23), (24); Lemmas 3.1 and 3.2; (25); the selection of paths and (27); the gap case of Lemma 3.3 with (28).

The points that matter for uniformity are these.

- Rescaling preserves (3), (4) and the covering condition exactly. A sum below a larger cube satisfies (3) with the same C_0.
- (11) uses the weights (T_i^{A-a} W_i^{a-q})^{1/(A-q)}. They satisfy (4) with changed but fixed constants.
- In (20) each group is translated together with its weight. One needs only P_j W_j <~ W_j and W >= sum W_j.
- In Lemma 3.1 the net is taken from the labels, so its size depends only on M(u)/m and d, not on the number of cubes.

These parts belong to other readers. My check of them is a second opinion and not a replacement.

### 3.4 Simple cases and the critical exponent

- *One cap.* K = 1 and nothing is to prove. In (29) the first term is at least a constant.
- *Two caps, or all caps near one hyperplane.* For d >= 2 there is a hyperplane Pi with F_Pi = F. So no ball with E(B) > 0 is broad, and the narrow case gives the bounded constant.
- *Very unequal masses.* Only the total mass of G(B) enters the selection (C11), and only sum m = 1 enters (10). Test 4 uses such masses.
- *Lattice sums, a < 1+2/d.* The usual count over major arcs gives the size N^{dp-d-2} sum_{n<=N} n^{1+d-dp/2} with p = 2a. This is comparable with N^{dp/2}, the right-hand side. So this example does not contradict the claim. The count is a heuristic, I did not write out a proof.
- *Lattice sums, a = 1+2/d.* The same count has an additional factor log N, so a bound without loss should be false there. This agrees with the sharp factor (log(2+N))^{1/4} for d = 2, p = 4 that the paper quotes from Herr and Kwak (PDF page 5; I did not read that source). In my part the proof stops at this exponent: 2 beta_* = 1, and in C31 no J can be chosen (test B). But the lattice does not contradict the statement that my part proves, because log N is smaller than M^eps. The decisive test at the end point therefore concerns the step from M^eps to a constant (Section 4). There the paper uses an exponent A with a < A < 1+2/d, which does not exist for a = 1+2/d. I saw this in one reading only.

## 4. Cited theorems

| Cited in the paper | Where I read it | Hypotheses and use |
|---|---|---|
| Guth, Acta Math. 205 (2010), Theorem 1.3 (line 1969) | arXiv:0811.2251v2, 2 July 2009, Theorem 2 | Unit cylinders T_{j,a}, 1 <= j <= n, 1 <= a <= A(j), with every determinant of directions (v_{1,a_1}, ..., v_{n,a_n}) of absolute value >= theta > 0. Conclusion: int prod_j (sum_a chi_{T_{j,a}})^{1/(n-1)} <= C(n) theta^{-1/(n-1)} prod_j A(j)^{1/(n-1)}. Used with n = d+1, theta = 1/2 after scaling by r. Directions may differ inside a family, and no loss in the length of the tubes occurs. All hypotheses hold (C21, C25). Journal number not checked. |
| (not cited) Carbery, Valdimarsson | arXiv:1205.6371v1, 29 May 2012, Theorem 1 | The same inequality with nonnegative weights and with the determinant inside the integral. It confirms the weighted form used in line 2034 independently. |
| Bourgain, Demeter, Prop. 6.3(b) (line 1964) | arXiv:1403.5335v3, 26 July 2015 | The exponent there is xi = 2/((p-2)(n-1)). For p = 2a, n = d+1 it is 1/(d(a-1)) = beta_*. The paper cites it as a comparison only, no statement is taken from it. |
| Bourgain, Demeter, study guide, Theorem 9.2 (line 1966) | arXiv:1604.06032v5, 14 November 2016 | Ball inflation with a loss delta^{-eps}. Comparison only. The paper proves its own version (34) without loss. |

I took these standard theorems as known and did not read them again: Haussler-Welzl (net theorem, in Lemma 3.1), Hardy-Littlewood-Sobolev, Stein-Weiss, Mihlin-Hoermander.

## 5. Tests

Programs: `tests_partC.py`, `tests_partC_2.py`. Outputs: `out_tests_partC.txt`, `out_tests_partC_2.txt`. The tests are no part of the proof.

- *Exact (rational arithmetic).* 20000 random tuples (d, a, q, A), 2 <= d <= 9: all exponent identities of C7, C14, C20, C26, C39, C40, C42 and of (13), (20), (22), the gap case and the case d = 1 hold. The relations of k_i and r_i hold (C27). 2 beta_* = 1 at a = 1+2/d.
- *Test 3, Lemma 2.4.* 3000 random discrete examples: largest quotient left/right 0.66, allowed is 1.
- *Test 4, selection step C11.* 20000 examples with very unequal masses: smallest quotient 1.20, allowed is at least 1.
- *Test 5, matrix B.* Random points with prescribed distances >= s in dimensions 2, 3, 4: \|det\|/s^d >= 1, and s^d \|\|B^{-1}\|\| stays bounded.
- *Test C.* The Hoelder steps (10) and C24: largest quotient 1.0000.
- *Test D, (34) in a tube model for d = 2, on a full grid, rho/r = 4, 8, 16, 32.* For tubes through one point the quotient is 1.00 at all four scales when u > 2 (a = 1.6 and 1.9). It decays like (rho/r)^{-0.4} for a = 1.3, as the exponents predict. So (34) is sharp and has no hidden factor in this model. Clustered and spread tubes give smaller values.
- *Limits.* In test 6 of the first program the column "random tubes" says nothing for large rho/r, because the sample points miss most intersections. Test D replaces it.

## 6. What I did not check

- Section 3.4 (caps of different widths), Section 4 (Proposition 4.1 and the proof of Proposition 1.3 from Proposition 1.4) and Section 5 (applications). I read Sections 3.4 and 4 once, without re-deriving them, and I give no verdict on them.
- The deduction of Theorems 1.1 and 1.2 from Proposition 1.3.
- The number of Guth's theorem in the journal and the number of the net theorem of Haussler and Welzl. Both journal pages did not open for a program.
- Questions of priority and the literature survey of the paper.
