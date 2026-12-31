# P344, reader B: report on arXiv:2612.48329v1

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026: one of six reports on the paper Z. Wan, K. Yang, "Lossless subcritical decoupling for positively curved hypersurfaces", arXiv:2612.48329v1. No human has checked it. The programs named in it are in the folder `programs/B`. References to internal files are removed; the mathematical text is unchanged. sha256 of the original report: d78c5771449d5aa416e5aa23684b20fde87b82c4f741b7174dc5089e338e3b46.*

**Audit (reader B): Wan–Yang, arXiv:2612.48329v1, Sections 3.1 and 3.2.1 to 3.2.3**

Object: `arXiv-2612.48329v1.tex` (sha256 f43c781a...2822c, checked), read completely; line numbers "l." refer to this file.
The numbers of statements and formulas are those of the PDF. My part is l. 1252 to l. 1722: the extremizing sequence, (23), (24),
Lemma 3.1, Lemma 3.2, (25), Lemma 3.3 (selection of paths, (27), the case of a gap, the deduction from Proposition 3.4).
I made two complete passes. In both passes I recomputed every display by hand. Programs: folder `programs/B`.

## 1. Verdict

| Statement | Verdict |
|---|---|
| K(M) finite, choice of the sequence, (23) | CORRECT |
| (24) and "no part of fixed mass is covered by o(M) hyperplanes" | CORRECT |
| Lemma 3.1 (covers from the epsilon-net theorem) | CORRECT |
| Lemma 3.2 (an atom at zero is everything), for every depth j(M) | CORRECT |
| Choice of j_0, (25) | CORRECT |
| 3.2.1: selection of E, the measure nu, uniform convergence, (27), new waves on the same positions | CORRECT |
| 3.2.2: the bound for Omega, (28), the contradiction in the case of a gap | CORRECT |
| 3.2.3: deduction of Lemma 3.3 from Proposition 3.4 | CORRECT |
| **Lemma 3.3** | **CORRECT**, if Proposition 3.4 holds with constants C, C_J and an exponent C' that do not depend on j_*, H, M (C' also not on J) |

I found no gap and no error in my part. No repair is needed. The remarks in section 2 are about presentation only.
Proposition 3.4 is not in my part. Because the deduction needs its uniformity, I also recomputed its proof (l. 1724 to l. 2086) once.
I have no objection to it, and the uniformity is there (section 3, step 31). This does not replace the report of the reader of that part.

## 2. Findings (all cosmetic)

1. (l. 1402, 1542, 1676) The letter C' has three meanings: a fixed integer in (25), the width of the strip in the definition of Omega,
   the exponent in Proposition 3.4. The three uses do not meet, so there is no conflict.
2. (l. 1386) "using (24) for their norm": the norm of the omitted terms is bounded by the definition of K(M), as in the proof of (24):
   it is at most (K(M) mu^q)^(1/(2a)). (24) itself is a lower bound. The conclusion is right.
3. (l. 1335) "bounded VC dimension": the reason, in one line. A label is a point (n,b) of R^(d+1), and the set of labels that cover v is
   {|n.grad phi(c_v) - b| <= C_1 s_v}, the intersection of two half-spaces. This holds for cubes v of all widths at the same time.
4. (l. 1446) "uniformly S_R(0)=o(1)": one takes a sequence delta_M -> 0 with Pr{S(j_0) > delta_M} -> 0. This exists by (25).
5. (l. 1526) The sentence for z = 0 says "r small enough". Smallness is not needed; r must only be smaller than the right end of the gap.

## 3. Table of steps

Tools of Section 2 that my part uses. I derived each of them again.

| No. | Step | Result |
|---|---|---|
| 0a | (8); local orthogonality (9) for H with H(x+y,t) <= C(1+s abs(y))^C H(x,t), also for sums over ancestors of one width | OK |
| 0b | (10): Hoelder with exponents 1/a, (a-q)/a, (q-1)/a. Its consequence for tube averages needs P_i(W_i^(q-a)) <= C W_i^(q-a), true for L > d+1+(a-q)B | OK |
| 0c | (11): V_i = (T_i^(A-a) W_i^(a-q))^(1/(A-q)) is a geometric mean of two weights with (4); T_i > 0 because the kernels are positive | OK |
| 0d | (12), (13): the three exponents are positive exactly because A < a/(2-a); all powers of U, V, T, W agree (exact check in `exponents.py`) | OK |
| 0e | (14): elementary inequality for the exponent 2a >= 2 and Hoelder with a, a/(a-1) | OK |
| 0f | Lemma 2.1: L^u by the triangle inequality, L^2 by Cauchy–Schwarz, interpolation; a·t/2 = (a-u)/(2-u) | OK |
| 0g | 2.2.3, one hyperplane of velocities: the partial minimum keeps lambda, Lambda (Schur complement); thickness O(s^2) after the shear; boundedly many projected centers per cube; weights on slices keep (4); induction hypothesis in dimension d-1 at (a,q) and (A,q). Allowed since A < 1+2/d < 1+2/(d-1) and A < 2 | OK |

Section 3.1

| No. | Step (TeX line) | Result |
|---|---|---|
| 1 | "Covers" uses the distance C_1 r at the width r of the cube itself (l. 1254). One may enlarge C_0, C_1 at the start, because a larger constant makes the claim stronger | OK |
| 2 | K(M) <= C M^(2a-q) (l. 1262): W >= W_Pi, one hyperplane at a time, Hoelder with q/(2a) <= 1/2. So K(M) is finite and alpha <= 2a-q | OK |
| 3 | (23), record argument. N realizes the lim sup; M maximizes K(M)M^(-alpha/2) on [1,N]. The value at M is at least N^(alpha/2-o(1)), so M -> infinity; then N^(alpha/2-o(1)) <= M^(alpha/2+o(1)), so log M/log N -> 1 and K(M)=M^(alpha+o(1)). Line 2 is maximality. Line 3 is uniform in m because K(m) <= C_delta m^(alpha+delta) for all m and m <= CM | OK |
| 4 | (24): triangle inequality in L^(2a)(W^(q-a)), W >= W_E. The terminal caps keep the original C_0, C_1, B, C. If m = o(M), then K(m)/K(M) <= (m/M)^(alpha/2) -> 0, so fixed mass is impossible | OK |
| 5 | Common ancestor (l. 1301): possible for a finite set with a suitable dyadic system above the terminal grid. Rescaling keeps (2), (3), (4), the covers and all masses (common factor) | OK |
| 6 | S has values in [0,1], is nondecreasing and S(k)=1 | OK |
| 7 | Lemma 3.1: if a label lies below v, its hyperplane covers v: C_1 s_* + Lambda sqrt(d)(s_v-s_*)/2 <= C_1 s_v, since C_1 >= 1+Lambda sqrt(d). So each v with M(v) >= m has a range with at least m > eps M(u) labels, eps = m/(2M(u)) < 1; the strict inequality in the definition of a net is satisfied | OK |
| 8 | Lemma 3.2, family U: C M^eta log(2M) hyperplanes at depth j. Bounds for U_Pi: masses of the groups <= K(M)^(1/q) m_v by the ORIGINAL K(M); enlarged parameters occur only in the estimate for one hyperplane | OK |
| 9 | Family V: each v has at most M^(1-eta_0) labels, constant <= M^(-alpha eta_0/2) K(M). (9), (10), Hoelder: M^(-alpha eta_0/(2a)) K(M). Then (13): M^(-alpha eta_0 theta/(2a)) K(M) | OK |
| 10 | Sum over Pi in L^a: factor M^(a eta)(log 2M)^a; o(K(M)) if a eta < alpha eta_0 theta/(2a). (14) and the omitted mass give 1 <= (rho^q+(1-rho)^q)^(1/(2a)); q > 1 gives rho = 1. No constant depends on j, so j may depend on M | OK |
| 11 | j_0 >= 1, because at depth 0 one ball contains everything. The largest terminal mass tends to 0 (m = 1 in (24)), a ball of radius C s_* has O(1) centers, so k - j_0 -> infinity | OK |
| 12 | (25): a ball of mass > 1/2 at depth j_0-1 meets O(1) cubes at depth j_0+C'. Those with <= M^(1-eta_0) labels are covered by O(M^(1-eta_0)) = o(M) hyperplanes, so they have mass o(1). Every weak limit has an atom >= 1/2 at 0; Lemma 3.2 | OK |

Section 3.2.1

| No. | Step | Result |
|---|---|---|
| 13 | R exists, R <= k-j_0, R -> infinity by (25) and monotonicity. If (26) fails, a subsequence has a limit without atom at 0 (Lemma 3.2), so Pr{S_R(4/5) >= a_0} > 7/8. Minimality of R: Pr{S_R(9/10) <= 1/2} >= 1/2. Together at least 3/8-o(1) | OK |
| 14 | At most (n+1)^(9n+1) = M^(o(1)) classes; mu(E) >= M^(-o(1)); nu has mass <= 1/2 and nu([0,4/5]) >= a_0 | OK |
| 15 | S(j_0+floor(xR)+j) = nu([0,x])+o(1), uniformly on E, for continuity points x and bounded j. Also right if R grows more slowly than n | OK |
| 16 | (27), lower bound: (24) with q = a gives at least K(M)(mu(E)/2-O(M^(-100)))^(2a). At the starting depth the groups are caps with the same C_0 and the covers use the same C_1, so (23) applies with M^(v+o(1)) hyperplanes. Upper bound: M(w) = M^(1-v+o(1)) labels | OK |
| 17 | New waves: label counts and covers use only the retained positions and the old labels, uniformly on E. They remain true for every choice of waves, also if some waves vanish. The masses are those of the new waves; no later step uses the old masses | OK |

Section 3.2.2 (a gap in the support)

| No. | Step | Result |
|---|---|---|
| 18 | z is the last point of the support before the free interval. For z > 0, (x,x+r/2) is a neighbourhood of z, so h > 0; x+r/2 and x+r are in the gap. For z = 0, nu({0}) > 0 and x = 0, v = 0. In both cases v+h <= 1/2 and x+r < 9/10 | OK |
| 19 | s-cubes: M^(h+o(1)) hyperplanes; inside a cube of width C sqrt(s): M^(o(1)) (bounded shift of the depth, step 15). K-bar_s = M^(alpha(1-v-h)+o(1)), so K-bar_s/K_* = M^(-alpha h+o(1)) | OK |
| 20 | Omega <= C(M^(-alpha h/a+o(1))+M^(-100)); 1-sqrt(1-x) >= x/2 and Young | OK |
| 21 | (28), low part: only pairs of neighbours, sum of norms f_i squared = 1. High part: s_*^2 <= C s abs(xi), so all velocities of a frequency (xi,tau) lie in the strip of width C's around {v.xi=tau}; mass <= Omega. Lemma 2.1 with u = (1+a)/2 gives c = (a-1)/(a(3-a)) | OK |
| 22 | chi_B F_Q satisfies (3) at width r_1 ~ C sqrt(s) with the ORIGINAL C_0: sqrt(d) r_1/2 + C_0 s_* + O(s) <= C_0 r_1 and C_0 s_*^2 + O(s) <= C_0 r_1^2, for C large. Hyperplanes for the s-cubes also cover Q. So the cost K(M^(h+o(1))) <= M^(alpha h+o(1)) is allowed | OK |
| 23 | beta = (a-1)/(A-1): 2a = 2A beta+2(1-beta) and beta(A-a) = (a-1)(1-beta). Orthogonality is used only on spatial balls of radius 1/s at fixed time. T_j is comparable on balls of radius 1/s in space-time because velocities are bounded | OK |
| 24 | Sum over groups: Hoelder with beta/a, 1-beta, beta(a-1)/a (sum 1). Sum over balls: the kernel w_(1/s) has bounded sums | OK |
| 25 | sum_j m_j^(1-a) int I_j <= C K-bar_s, by (11) for one hyperplane | OK |
| 26 | K_* <= M^(alpha h+o(1)) K-bar_s^beta (1+Omega^(ac) K-bar_s)^(1-beta). M^(alpha h)K-bar_s = K_* M^(o(1)). With alpha <= a and 1-v-h >= 1/2 >= h: 1 <= M^(-alpha h c(1-beta)+o(1)), a contradiction. h is fixed before M -> infinity | OK |

Section 3.2.3 (an interval in the support)

| No. | Step | Result |
|---|---|---|
| 27 | k_J = (3·2^J+1)D. 2 beta_* > 1 is equivalent to a < 1+2/d | OK |
| 28 | Order of choices: E and nu first, then the interval and c, then J (from alpha, beta_\*, nu, C'), then r, then x, then M -> infinity with j_\* = floor(rR). J does not depend on M, so C_J is a constant. k_J is above the terminal depth since x+c < 9/10 | OK |
| 29 | Fubini: the mean of nu_y(4dr) over y in [x_\*,x_\*+c/2] is at most 4/(3·2^J+1). So nu_x(4dr) <= 3·2^(-J) for more than half of all x (Markov: exceptional part < 4/9). nu_x(c) >= nu((x_\*+c/2,x_\*+c)) and nu_x(r/2) > 0 | OK |
| 30 | Depths differ from rR/2, 4drR, cR by O(1), so step 15 applies. First term -> 0; exponent of the second term <= 3C'2^(-J)-6C'2^(-J) < 0. Contradiction | OK |
| 31 | (outside my part) Uniformity in Proposition 3.4. Narrow part: a constant from one hyperplane at width 2^(-floor(j_\*/2)). Selection of caps: only powers of H, chosen once, so C' does not depend on J. The separation s = 2^(-j_\*) enters through det B, which cancels with the outer Jacobian, and through norm(B^(-1)) <= 2^D, which is absorbed by k_0 = 4D and k_(i+1) = 2k_i-D. The bandwidth along the axis of a wave has no factor 2^D | OK, read once |

**Original parameters (point a).** K(m) is used for: terminal caps (steps 4, 8, 9), groups at the starting depth (step 16) and the
localised pieces chi_B F_Q (step 22). In each case C_0, C_1 are the original ones; in 16 and 22 there are no weights (q = a).
Enlarged constants occur only in the estimate for one hyperplane, which holds for all fixed parameters.
**Weights (point b).** Only W >= sum of W_i and q-a <= 0 are used; q > 1 is used once, in step 10.

## 4. Cited theorems on which my part depends

1. **D. Haussler, E. Welzl**, epsilon-nets and simplex range queries, Discrete Comput. Geom. 2 (1987), 127–151. Read in the open scan
   linked in the bibliography of the paper (page of E. Welzl at ETH), 31 December 2026. Definition (p. 134): R_(A,eps) is the set of all
   ranges r "such that |A ∩ r|/|A| > ε. A subset N of A is an ε-net of A (for R) if N contains a point in each r ∈ R_(A,ε)."
   Theorem 3.8 (p. 137): "For any finite d ≥ 1 and 0 < ε < 1, f(d, ε) exists and ⌊d/2⌋(1/ε) − 1 ≤ f(d, ε) ≤ ⌈(8d/ε) log(8d/ε)⌉", where
   f(d,ε) is the largest size, over all range spaces of dimension d and all finite sets A, of a smallest ε-net.
   Hypotheses: A = the finite set of labels below u; counting measure is the uniform measure; 0 < eps <= 1/2; the dimension is finite and
   depends on d only (p. 132: half-spaces in E^d have dimension d+1, and Boolean combinations of at most k ranges keep finite dimension;
   also directly: two half-spaces in R^(d+1) cut at most O(n^(2(d+2))) subsets out of n points). All satisfied.
2. **Portmanteau theorem** (P. Billingsley, 2nd ed. 1999; the paper gives no number; the book is not openly available, I did not read it).
   The part that is used, with proof: nu_M -> nu weakly on the compact interval [0,9/10]. For a closed set F take continuous functions f_k that
   decrease to 1_F. Then lim sup nu_M(F) <= lim nu_M(f_k) = nu(f_k) -> nu(F). If y_M -> x and nu({x}) = 0, then nu_M([0,y_M]) lies between
   nu_M([0,x-t]) and nu_M([0,x+t]) for large M; compare with continuous functions and let t -> 0.
3. **Mihlin's multiplier theorem** (through Lemma 2.1; the paper cites Grafakos, Classical Fourier Analysis, Theorem 6.2.7; the book is not
   openly available, I did not read it). I used the statement in L. Grafakos, L. Slavíková, arXiv:1706.06507v1 (20 June 2017), introduction: if
   |∂^α σ(ξ)| ≤ C_α |ξ|^(-|α|) for ξ ≠ 0 and all |α| ≤ [n/2]+1, then the multiplier is bounded on L^p for all 1 < p < ∞.
   Hypothesis: in the coordinates (h, (tau - grad phi(c).h)/s) the symbol is one fixed function, homogeneous of degree 0 and smooth away from the
   origin (it vanishes near h = 0). Multiplier norms do not change under invertible linear maps, so the bound is uniform in s and c.
4. **Induction hypothesis**: Proposition 1.3 in dimension d-1 for the pairs (a,q) and (A,q). The range is satisfied (step 0g).

## 5. Tests (they are checks, not proofs)

- `exponents.py`: all identities of exponents, exact (symbolic); the ranges of theta, beta, c and 2 beta_* > 1 for 1197 rational pairs (a,A), d = 2,...,8. No failure.
- `choice_x.py`: the choices of z, x, r, h and of J, r, x for 3977 random measures nu (atoms, densities, Cantor type, atom at 0), exact rational arithmetic. No failure.
- `cover_31.py`: Lemma 3.1 in 12 models (parallel planes, random planes, planes through one point, two directions; d = 2, 3). The greedy cover needs
  at most 1.44 (M/m) log(2M/m) hyperplanes; every cube is covered by at least M(v) labels.
- `two_level.py`: examples in the supercritical range a > 1+2/d, where a power growth is real. (i) Full lattice: K ~ M^(d(a-1)-2) (order computed by hand); Proposition 3.4 gives no
  contradiction there. (ii) Two lattices with a gap of scales between them (order also by hand): the final inequality of 3.2.2 holds in
  all 59400 parameter choices in which the width sqrt(s) lies in the gap (12375 further choices were skipped because it does not), with room of at least M^0.2. So the two arguments do not contradict true examples.
- Simple cases. All velocities near one hyperplane: M = 1, excluded because M -> infinity; K(1) is finite. One cap with a fixed part of the mass: excluded by (24)
  with m = 1. Half of the mass in one narrow cluster with almost all labels, half in cubes with few labels: this is exactly what Lemma 3.2 excludes.
  Very unequal masses: j_0 is defined by mass, and step 11 covers this. Full lattice: S is linear in the depth, this is the interval case.

**Critical exponent.** At a = 1+2/d one has 2 beta_* = 1. Then alpha(2 beta_*)^J does not grow, the choice of J in l. 1687 is impossible, and the
proof stops exactly there. Lemma 3.2 and the case of a gap use only the estimate for one hyperplane (a < 1+2/(d-1), a < 2) and alpha > 0. They do not
contradict the known lower bound at the critical exponent: for the full lattice the constant grows like a power of log M, not like a power of M.

## 6. What I did not check

- Sections 2.2.1 (dimension one), 2.3 (Lemmas 2.2 to 2.5), 3.3, 3.4, 4 and 5: I read them, but I did not verify them. My part does not use them, except
  through the induction hypothesis in dimension d-1.
- Propositions 3.4, 3.5, 3.6: recomputed once only; I did not look up Guth's endpoint multilinear Kakeya theorem, on which 3.4 depends.
- The books of Billingsley and Grafakos (not openly available; see section 4 for what I used instead).
