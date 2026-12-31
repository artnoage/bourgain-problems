# Part G: the upper bound ||u(t)||_{H^s} <= C (1+|t|)^{s-1} (X. Chen, hexagon:2612.00529v2, Theorem 1.3)

Auditor G, 29 December 2026 (started 16:11 UTC). AI audit; no human has checked it.

Object: Theorem 1.3 of Xi Chen, "Smooth solutions with unbounded Sobolev norms for the defocusing cubic nonlinear
Schroedinger equation on the square torus", hexagon:2612.00529v2 (13 December 2026, 183 pages). Its proof is Appendix B
(PDF pp. 174-180, TeX lines 15330-15837) and uses Proposition 2.1 (PDF pp. 11-12, TeX lines 847-972) and Section 2.1
(TeX lines 730-781). All line numbers "l. ..." below are lines of `NLS_Smooth_Cascades_v2.tex` (16,199 lines, sha256 38c4c21d...).
Lines of the new paper `NLS-Escape-Xi-Chen.tex` (hexagon:2612.07792v1) are marked "new l. ...".
Formulas are written in plain text (H_*, ||u||_{H^s}); read this file as raw text, a Markdown viewer drops some of the signs.

## 0. Verdict

**CHECKED, NO GAP.** I read every line of Section 2.1, of Proposition 2.1 and of Appendix B three times, redid every estimate by hand,
and checked the identities and exponents in exact arithmetic. All steps are correct as written. A few steps are short;
Section 4 writes them out. No correction of the text is needed.

What is proved: for every C^infinity solution of i u_t + Delta u = |u|^2 u on T^2 = (R/2 pi Z)^2 and every real s > 1,
||u(t)||\_{H^s} <= C (1+|t|)^{s-1} for all real t; and ||u(t)||\_{H^s} = o(t^{s-1}) as t -> +infinity if the orbit {u(t): t >= 0} has
compact closure in H^1.

Three points that a reader of the kickoff text could miss:
1. The proof quotes **no** Strichartz estimate and no multilinear estimate. There is no citation at all in l. 730-972 (up to the
   end of Proposition 2.1) and in l. 15330-15837. The L^4 estimate with logarithmic loss (Herr-Kwak) is only mentioned in the
   survey of the literature (l. 392-396). The proof uses an elementary L^4 estimate with the loss N^{1/4}, proved in four
   lines, on time windows of a fixed length around each time t. Nothing is used globally in time.
2. The exponent itself was known before, up to epsilon, in refereed papers (Section 6). New are the removal of t^epsilon and
   the o(t^{s-1}) statement.
3. The theorem is not an input of the proof of Theorem 1 of the new paper (new l. 213-217 and 7657-7685): the new paper gets the
   upper bound for its own solution directly.

## 1. What was read, and the status of the source

- hexagon:2612.00529: v1 of 5 December 2026, v2 of 13 December 2026 (latest version on 29 December 2026, 16:11 UTC). Author:
  Xi Chen. Preprint, not refereed. `authorshipMode` "mixed", `humanUnderstanding` "some": "Some parts of this contribution, but
  not all, have been checked and understood by a human." Provenance: "The author acknowledges the use of ChatGPT 6.2 Astra and
  Codex for exploring proof strategies, carrying out symbolic checks, and drafting and revising the manuscript." No formal
  proof, no withdrawal. PDF sha256 5f7af7f8..., source zip sha256 8344c9f1... The same version is on Zenodo, doi 10.5281/zenodo.25312182
  (17 December 2026, "This version corresponds to https://hexagonmath.org/2612.00529v2").
- arXiv:2612.24938v2 (16 December 2026, 9 pages, "Research announcement"): Xi Chen, "A note on the sharp growth of Sobolev norms
  for the defocusing cubic NLS on the square torus". Theorem 2 there is the bound of Theorem 1.3 (without the o-statement). It
  has no proofs ("Full proofs of Theorem 1 and Theorem 2 are in [3]", [3] = hexagon:2612.00529v2). Its Section 5 describes the
  same proof as Appendix B, and the description agrees with what I checked. "The author used Codex to draft and revise
  this note."
- I found no human check of Theorem 1.3 and no other paper that proves or disputes it. Two related records do not check it either:
  a machine review of arXiv:2612.24938 on pith.science (16 December 2026, "not reviewed by a person") read only the 9-page announcement and
  asks whether the full paper proves Theorem 2; A. Henriksson, Zenodo 10.5281/zenodo.24971939 (8 December 2026, unrefereed draft), builds on
  the construction of Chen's paper and does not mention the upper bound.

Statement, verbatim (l. 202-209, PDF p. 3):

> **Theorem 1.3** (Upper bound). For every smooth solution of (1.1) and every s>1, ||u(t)||\_{H^s} <= C(1+|t|)^{s-1}. (1.7)
> If the positive orbit has compact closure in H^1, then ||u(t)||\_{H^s} = o(t^{s-1}) as t -> +infinity.

Added at the start of Appendix B (l. 15333-15335): "For s>=2 the constant in (1.7) will depend only on s and upper bounds for the
initial H^1, H^s norms." This is also proved.

## 2. Notation

\<k> = (1+|k|^2)^{1/2} for k in Z^2. ||u||\_{H^s}^2 = sum \<k>^{2s} |u_k|^2. ||u||\_A = sum |u_k|, ||u||\_{A^1} = sum (1+|k|)|u_k|. Measure on
T^2: normalized. E_s = ||u||\_{H^s}^2. H = H_0 + P, H_0 = sum |k|^2|u_k|^2, P = (1/2) int |u|^4. A quadruple is k1-k2+k3-k4 = 0; R_1 >= R_2 >= R_3 >= R_4
are its four brackets in decreasing order, sigma_i = +1 for a factor u, -1 for a factor conj(u). beta = 1/(2(s-1)).
H_\* >= 1 is a bound for ||u(t)||\_{H^1} for all t. For a quadruple, 2m = sum sigma_i |k_i|^2 (always an even integer).

## 3. List of the statements

Every item was checked and is OK. After each item: TeX lines; what it uses.

1. Section 2.1: ||u^2 ubar||\_{H^p} <= C ||u||\_A^2 ||u||\_{H^p} (2.2); mass and energy; ||u||\_A <= C sqrt(log 2K) ||u||\_{H^1} + C K^{-1} ||u||\_{H^2};
   smooth data give global smooth solutions. (l. 730-781; uses nothing.) OK.
2. Proposition 2.1, algebra: modified energy E_s+F_s, multiplier i(Delta_s - L_s Delta_1), bound C R_1^{2s-2} R_3^2, average over the orderings
   of tied brackets. (l. 865-909; uses 1.) OK.
3. (2.6): |F_s| + |{F_s,P}| <= C (M_0^2+M_0^4) ||u||\_{H^{s-1}}^2, M_0 a bound for ||u||\_A. (l. 910-923; uses 2.) OK.
4. (2.7) and Proposition 2.1: subexponential bound for orbits compact in A; C(1+t)^{s-1} for orbits bounded in A^1; o(t^{s-1}) for orbits
   compact in A^1; uniform in families. (l. 925-972; uses 1-3.) OK.
5. Lemma B.1 (B.1): four-linear lattice sum at fixed m, R_4 in [K,2K), weight R_3/R_1: bounded by C (1+|m|)^{1/16} K^{7/8} times four l^2 norms.
   (l. 15361-15571; uses nothing.) OK.
6. (B.4): the quartic sum with weight R_1^{2s-2} R_3^2 at fixed m; two factors in H^{s-1/2}, two in H^1, constant C_s (1+|m|)^{1/16}.
   (l. 15573-15598; uses 5.) OK.
7. Short-time bound: ||u||\_{L^4_tau L^infinity([t-delta,t+delta] x T^2)} <= 2 C H_\*, delta = delta(H_\*) independent of t. (l. 15622-15667; uses 1.) OK.
8. (B.5): || |u|^2 u ||\_{H^r} <= C_r ||u||\_infinity^2 ||u||\_{H^r}, r > 0. (l. 15669-15694; uses nothing.) OK.
9. (B.6): ||u(t+tau)||\_{H^r} is comparable to ||u(t)||\_{H^r} for |tau| <= delta. (l. 15696-15704; uses 7, 8.) OK.
10. (B.7): sum_j \<j>^gamma ||v_j||\_{H^r} <= C ||u(t)||\_{H^r}, 0 <= gamma < 1/2, for the Fourier series in time of
    eta(tau) e^{-i tau Delta} u(t+tau). (l. 15706-15730; uses 7-9.) OK.
11. Averaged energy: |(G_av^beta)'| <= C(s,H_\*), hence (1.7) for s >= 2. (l. 15732-15794; uses 2, 3, 6-10.) OK.
12. o(t^{s-1}) for orbits compact in H^1, s >= 2. (l. 15796-15835; uses 6-11.) OK.
13. Reduction of 1 < s < 2 to s = 2. (l. 15609-15613, 15835-15836; uses 11, 12.) OK.
14. Theorem 1.3. (l. 202-209; uses 11-13.) OK.

## 4. The proof, step by step, with the computations

### 4.1 Section 2.1 (l. 730-781)

1. (2.2): <k1-k2+k3>^p <= C_p (\<k1>^p+\<k2>^p+\<k3>^p), then l^2 * l^1 * l^1 in l^2. OK.
2. H^2 in A because sum \<k>^{-4} < infinity in dimension two. Contraction in H^2 on an interval depending on the H^2 norm. OK.
3. Conservation of mass and energy for smooth solutions: standard computation, OK. ||f||\_4^2 = ||f^2||\_2 <= ||f^||\_{l^{4/3}}^2 (Young, 3/4+3/4 = 1+1/2)
   and ||f^||\_{l^{4/3}} <= ||f||\_{H^1} ||\<k>^{-1}||\_{l^4} (Hoelder, 3/4 = 1/2+1/4). So H_\* depends only on ||u(0)||\_{H^1}. OK.
4. Splitting at |k| = K: sum_{|k|<K} \<k>^{-2} <= C log 2K and sum_{|k|>=K} \<k>^{-4} <= C K^{-2}. OK.
5. With K = 2+ceil(||u||\_{H^2}): v = ||u||\_{H^2} satisfies v(t) <= v(0) + C int (1+v) log(2+v). The integral of 1/((1+v) log(2+v)) diverges,
   so v is finite on compact intervals, in both time directions. Higher norms: Gronwall with (2.2). OK.

### 4.2 Proposition 2.1 (l. 847-972)

6. Equation as a Hamiltonian system: i u_k' = dH/d(conj u_k); with the bracket of l. 898-902, F' = {F,H}. Signs checked. OK.
7. L_s = (sigma_1R_1^{2s}+sigma_2R_2^{2s})/(sigma_1R_1^2+sigma_2R_2^2). Equal signs: weighted average of R_1^{2s-2}, R_2^{2s-2}, so 0 <= L_s <= R_1^{2s-2}.
   Opposite signs: difference quotient of x^s at R_1^2, R_2^2, so L_s = s xi^{s-1} with xi between them, 0 <= L_s <= s R_1^{2s-2}. The denominator vanishes only
   for sigma_1 = -sigma_2, R_1 = R_2; then the value s R_1^{2s-2} is used. OK.
8. Delta_s - L_s Delta_1 = sum_{i=3,4} sigma_i (R_i^{2s} - L_s R_i^2) (the first two terms cancel by the definition of L_s, also at a zero denominator: there
   sigma_1R_1^{2s}+sigma_2R_2^{2s} = 0 = sigma_1R_1^2+sigma_2R_2^2). Hence |Delta_s - L_s Delta_1| <= 2(R_3^{2s}+s R_1^{2s-2}R_3^2) <= 2(1+s) R_1^{2s-2} R_3^2.
   Valid for every s >= 1. OK.
9. **Average over the orderings.** If brackets are tied, the signs that belong to R_1, R_2 depend on the chosen order, and L_s can depend on it.
   Example: (5,0),(3,4),(-4,3),(-2,-1) has three tied brackets R^2 = 26 and two different values of L_2; the average is 130/3. The numbers Delta_s, Delta_1,
   R_1, R_3 do not depend on the order. The bound of step 8 holds for each order, so it holds for the average. The averaged L_s is symmetric under k1<->k3
   and k2<->k4, and it does not change when all four signs change (L_s depends only on sigma_1 sigma_2). So F_s, obtained by multiplying the
   coefficients of P by L_s, is real and well defined. OK.
10. Time derivative. {E_s,H_0} = 0. {E_s,P} has the multiplier i Delta_s on P. {F_s,H_0} has the multiplier -i L_s sum sigma_i|k_i|^2 = -i L_s Delta_1, because
   sum sigma_i = 0. So d/dt(E_s+F_s) = [quartic form with multiplier i(Delta_s - L_s Delta_1) on P] + {F_s,P}. There is no further term. I verified this identity
   exactly (Gaussian rational numbers, full NLS vector field on finite mode sets, with double and triple ties; Section 10). OK.
11. (2.6). In a product of degree d with momentum zero, R_1 <= (d-1) R_2, since \<k> is subadditive. For F_s: R_1^{2s-2} <= 3^{s-1}(R_1R_2)^{s-1}; the two largest
   factors by Cauchy-Schwarz with s-1 derivatives each, the two others in A. For {F_s,P}: one index k is contracted. It is a signed sum of three outer
   frequencies of the same monomial, so \<k> <= 3R_1 with R_1 the largest outer bracket. The coefficient is <= C R_1^{2s-2} <= C' (R_1R_2)^{s-1}; four factors in A. OK.
12. (2.7). gamma = 0 or 1. R_3 < K: R_3^2 <= K^2, two largest factors in H^{s-1}. R_3 >= K: R_3^2 <= R_1^{2-gamma} R_3^gamma; the third factor gives epsilon_K, the
   remaining power R_1^{2s-gamma} <= C (R_1R_2)^{s-gamma/2} goes to the first two. OK.
13. Interpolation with H^1 (s >= 2): ||u||\_{H^{s-1}}^2 <= C E_s^{1-2 beta}, ||u||\_{H^{s-1/2}}^2 <= C E_s^{1-beta}. [H^{s-a} between H^1 and H^s has weight
   theta = (s-a-1)/(s-1) = 1 - a/(s-1) = 1 - 2a beta.] For s = 2 the first exponent is 0. OK. G = E_s+F_s+const >= 1, comparable to 1+E_s.
14. gamma = 0: |d/dt log G| <= C(eps_K + (1+K^2)G^{-2 beta}); compactness in A gives eps_K -> 0; first K, then the threshold for G. Subexponential bound. OK.
   gamma = 1: |d/dt G^beta| <= C(eps_K + (1+K^2)G^{-beta}). Bounded eps_K gives G^beta <= C(1+t), that is ||u||\_{H^s} <= C(1+t)^{s-1} because 1/(2 beta) = s-1.
   Compactness in A^1 gives G^beta(t) <= max{G^beta(0),B} + delta t. OK. All constants depend on the family only through the common bounds. OK.

### 4.3 Lemma B.1 (l. 15361-15571)

Setting: alpha+beta = c+d, (alpha-d).(beta-d) = m, R(d) = R_4 in [K,2K). Then |c|^2+|d|^2-|alpha|^2-|beta|^2 = 2m, |alpha-beta|^2 = |c-d|^2-4m. (Checked symbolically.)

15. **d fixed** (l. 15383-15425). a = alpha-d, b = beta-d, a+b = c-d, a.b = m. Terms with a = 0 (or b = 0): <= A_0 ||B|| ||C||. Other terms: Cauchy-Schwarz in a+b; the square is
   <= ||C||^2 times the sum over a+b = a'+b', a.b = a'.b' = m. With z = b-b' = a'-a: a.z = m - a.b' and b'.z = m - a.b' (B.2). Checked: a.z = a.b - a.b', b'.z = a'.b' - a.b'.
   (i) a, b' independent and a', b independent: (a,b') determines z, so the whole tuple; the same for (a',b). Cauchy-Schwarz between A_aB_{b'} and A_{a'}B_b gives ||A||^2||B||^2.
   (ii) a = b': then a'+b' = a+b gives a' = b, the sum is (sum_a A_aB_a)^2.
   (iii) a parallel to b', a != b': (a-b').z = 0 and a, b' are nonzero multiples of a-b', so a.z = 0 and m = a.b' != 0, b' = m a/|a|^2. The map a -> m a/|a|^2 is an involution, so injective.
   The sum is <= ||A|| ||B|| sum_a A_aB_{b'} <= ||A||^2||B||^2. The same for (a',b).
   Total for the trilinear sum: at most (2+1+1) ||A|| ||B|| ||C|| = 4 ||A|| ||B|| ||C||, for all d and m. OK.
16. **Easy cases** (l. 15427-15433). sum_{K<=R(d)<2K} D_d <= C K ||D||. This gives (B.1) if |m| >= K^2 (then K^{1/8} <= |m|^{1/16}), if R_3/R_1 <= K^{-1/8}, and for K below any absolute constant. OK.
17. **R_1 <= K^8** (l. 15435-15463). For fixed c, d: |alpha-beta|^2 = |c-d|^2-4m = O(K^{16}), and alpha+beta is fixed. The number of (alpha,beta) is at most r_2(n), n = O(K^{16}), and r_2(n) <= 4 prod(e+1)
   = O(n^{1/64}), so O(K^{1/4}). The same for (c,d) with (alpha,beta) fixed. Cauchy-Schwarz gives C K^{1/4}. The divisor bound is proved in the text by factoring in Z[i]; correct. OK.
18. **Far range** (l. 15465-15570): |m| < K^2, R_1 > K^8, R_3 > K^{-1/8}R_1. Put N = |c-d|; N^2 = |a|^2+|b|^2+2m. Since R(d) < 2K << K^{-1/8}R_1, all of |a|,|b| (and |a'|,|b'| in a second copy with the
   same c, d) lie between c_0 K^{-1/8}N and 2N, and N >= c_0 K^8. Cauchy-Schwarz against C_cD_d; the square is sum over c, d, (alpha,beta), (alpha',beta'). OK.
   - alpha = beta': then alpha' = beta. For fixed alpha, beta: |d-(alpha+beta)/2|^2 = |alpha-beta|^2/4+m, a circle, at most 2 points on each of the 4K+1 rows. Cost C K (sum A_alpha B_alpha)^2. OK.
   - alpha != beta': fix alpha, beta'. (alpha-beta').z = 0, so z = l q, l in Z, with q primitive and orthogonal to alpha-beta'; q does not depend on d. In the rotated coordinates a = (x,y), b' = (x-L,y),
     a' = (x,y+l|q|), b = (x-L,y+l|q|): m = x(x-L)+y(y+l|q|).
     |y| >= c N K^{-1/4}: if |y| is below half the lower bound for |a|,|b'|, then |x(x-L)| >= c N^2K^{-1/4} >> |m|, so |y| |y+l|q|| >= c N^2K^{-1/4}, and |y+l|q|| <= 2N. OK.
     So l = F(d) = (m-(alpha-d).(beta'-d))/((alpha-d).q). F depends only on alpha, beta', m. Use N of one admissible tuple: on the real square [-2K,2K]^2 the denominator is >= c|q|N K^{-1/4} (it changes by O(K|q|),
     and K^{5/4} << N), the numerator is O(N^2), its first derivative O(N), its second derivative -2. Hence
     |d^2F/dd_1^2| <= C (K^{1/4}+K^{1/2}+K^{3/4})/(|q|N) = O(K^{-29/4}). (Quotient rule checked symbolically.)
     On a row d_2 = const: three integer points (d_1,F(d_1)) span a triangle with twice the area an integer <= 64 K^3 sup|F''| < 1, so they are collinear. Then numerator - L_1 * denominator (L_1 affine) is a
     quadratic polynomial with three zeros, so it is zero and F is affine on the row. If q_1 = 0 the denominator is constant on the row and the numerator has the leading term -d_1^2: impossible.
     If q_1 != 0 the numerator vanishes where the denominator vanishes. That point d* lies on the line through alpha and beta', d* = alpha+s(beta'-alpha), and -s(1-s)|beta'-alpha|^2 = m: at most
     two values of s. This line is not horizontal (q_1 != 0), so each d* belongs to one row: at most two exceptional rows. Count of d: at most 2(4K+1)+2(4K+1) = O(K). OK.
     Each d gives l, z, beta = beta'+z, alpha' = alpha+z, c. The pair (alpha',beta) has alpha'-beta = alpha-beta' != 0, and exchanging the copies gives the same count. Cauchy-Schwarz: O(K)||A||^2||B||^2. OK.
   The square root gives K^{1/2} <= K^{7/8}. OK.

   Exceptional rows do occur (exact example with 2K points on one row, Section 10), so the separate treatment is needed, and it is right.

### 4.4 Inequality (B.4) (l. 15573-15598)

19. R_1 <= 3R_2, so R_1^{2s-2}R_3^2 <= 3^{s-1/2} R_1^{s-1/2}R_2^{s-1/2}R_3 (R_3/R_1). The smallest frequency gets the weight R_4 >= K. Lemma B.1 on the band [K,2K) gives K^{7/8-1} = K^{-1/8}; the sum over
   dyadic K >= 1 converges. The ranks of the four inputs give the sum over S_4; ties only increase the upper bound. The smallest frequency can have sign + or -; then the dot product is m or -m. Only |m| enters. OK.
   Because all terms are nonnegative, one may restrict the sum further (used in step 28). OK.

### 4.5 Proof of Theorem 1.3 for s >= 2 (l. 15608-15794)

20. **Elementary L^4 estimate** (l. 15622-15639): ||e^{i tau Delta}f_N||\_{L^4([-pi,pi] x T^2)} <= C N^{1/4}||f_N||\_2 for f_N in the band N <= \<k> < 2N. The square has space-time Fourier coefficients
   sum f_N^(k)f_N^(k') over k+k' = n, |k|^2+|k'|^2 = h. The k lie on the circle |k-n/2|^2 = h/2-|n|^2/4 inside a box of size O(N): at most 2 on each of O(N) rows. Cauchy-Schwarz and Parseval
   (the free flow has period 2 pi in tau). OK.
21. ||g||\_infinity^2 <= C N ||g||\_4^2 for g in the band (g^2 has O(N^2) modes). OK. So ||e^{i tau Delta}f||\_{L^4_tau L^infinity} <= C sum_N N^{3/4}||f_N||\_2 = C sum_N N^{-1/4}(N||f_N||\_2) <= C'||f||\_{H^1}. The text says
   "sum_N N^{-1/2} is a dyadic sum"; this is the Cauchy-Schwarz sum (sum N^{-1/2})^{1/2}(sum N^2||f_N||^2)^{1/2}. OK.
22. **Window of fixed length** (l. 15651-15667). Z = ||u(t+.)||\_{L^4([-delta,delta];L^infinity)}, delta <= 1. Duhamel from t, Minkowski, step 21 on a shifted window inside [-pi,pi], || |u|^2u ||\_{H^1} <= C||u||\_infinity^2 H_\*,
   int ||u||\_infinity^2 <= (2 delta)^{1/2}Z^2. So Z <= C H_\* + C H_\* delta^{1/2} Z^2 for every smaller radius as well. If 4C^2H_\*^2 delta^{1/2} < 1, Z cannot reach 2C H_\*. Z is continuous in the radius and tends to 0.
   delta depends only on H_\*, not on t. OK. **This is the only place where a space-time estimate is used, and it is local in time.**
23. (B.5): telescoping of |S_Nu|^2S_Nu, three terms with one band factor, output frequency <= 6N, factors S_Nu bounded in L^infinity by C||u||\_infinity, Schur test for (L/N)^r 1_{L <= CN}, r > 0. OK.
24. (B.6): Gronwall with int_{-delta}^{delta} ||u||\_infinity^2 <= C delta^{1/2}Z^2 <= C(H_\*), in both directions. OK.
25. (B.7): v(tau) = eta(tau)e^{-i tau Delta}u(t+tau), supp eta in (-delta,delta) in (-pi,pi), so v is a smooth 2 pi-periodic function. d_tau v = eta' e^{-i tau Delta}u - i eta e^{-i tau Delta}|u|^2u. In L^2_tau H^r:
   <= C(1+Z^2)||u(t)||\_{H^r} by (B.5), (B.6). Parseval: sum \<j>^2||v_j||\_{H^r}^2 <= C||u(t)||\_{H^r}^2. Cauchy-Schwarz with sum \<j>^{2 gamma-2} < infinity, i.e. gamma < 1/2. OK.
26. **Lower order terms** (l. 15734-15757). ||u||\_A <= C sqrt(log(2+E_s)) (step 4 with K = 2+ceil(E_s), s >= 2). (2.6) gives |F_s|+|{F_s,P}| <= C(1+E_s)^{1-2 beta}log^2(2+E_s). So G = E_s+F_s+C_0 is comparable to 1+E_s and
   \>= 1. G_av(t) = int zeta(tau)G(t+tau)dtau, zeta >= 0, int zeta = 1, supp zeta in (-delta/2,delta/2), is comparable to 1+E_s(t) by (B.6). The sextic term contributes o(G_av^{1-beta}). OK.
27. **Quartic term** (l. 15759-15794). On supp zeta, eta = 1 and u(t+tau)\_k = e^{-i tau|k|^2} sum_j v_j(k)e^{ij tau}. The phase of a quadruple is exp(i(sum sigma_i j_i - 2m)tau). Integration against zeta gives a factor
   <= C <2m-j_\*>^{-3}, j_\* = sum sigma_i j_i. Absolute values are taken after this integration. For fixed j_1..j_4 apply (B.4) for each m and sum:
   sum_m (1+|m|)^{1/16}<2m-j_\*>^{-3} <= C<j_\*>^{1/16} <= C' prod <j_i>^{1/16}. The four sums over j_i are independent; (B.7) with gamma = 1/16, r = s-1/2 and r = 1 gives
   |quartic term| <= C||u(t)||\_{H^{s-1/2}}^2||u(t)||\_{H^1}^2 <= C G_av^{1-beta} (step 13). Hence |(G_av^beta)'| <= C(s,H_\*), G_av^beta(t) <= G_av^beta(0)+C|t| in both time directions, and
   ||u(t)||\_{H^s} <= C(1+|t|)^{1/(2 beta)} = C(1+|t|)^{s-1}. The constant depends on s, H_\* and ||u(0)||\_{H^s}. OK.

### 4.6 Orbits that are compact in H^1 (l. 15796-15836)

28. For t >= delta all times t+tau, |tau| < delta, are >= 0. Claim: sum_j \<j>^{1/16}||P_{>=L}v_j||\_{H^1} -> 0 as L -> infinity, uniformly in t >= delta. Large |j|: by (B.7) with gamma = 1/4 the part |j| > J is <= C J^{-3/16}. Each |j| <= J:
   ||P_{>=L}v_j||\_{H^1} <= C sup_{t'>=0}||P_{>=L}u(t')||\_{H^1} -> 0 by compactness. First J, then L. OK.
   Quartic terms with R_3 >= L: insert P_{>=L} on the factor of rank three, which carries an H^1 norm in (B.4). This gives o_L(1)G_av^{1-beta}. OK.
   Quartic terms with R_3 < L: R_3^2 <= L^2, two largest factors in H^{s-1}, two in A: <= C_L G_av^{1-2 beta}log(2+G_av) = o(G_av^{1-beta}) for fixed L. OK.
   Given eps: choose L, then B, so that |(G_av^beta)'| <= eps for t >= delta and G_av^beta >= B. So G_av^beta(t) <= max{G_av^beta(delta),B}+eps t. OK.

### 4.7 The case 1 < s < 2 (l. 15609-15613 and 15835-15836)

29. s = (2-s)*1+(s-1)*2, so ||u||\_{H^s} <= ||u||\_{H^1}^{2-s}||u||\_{H^2}^{s-1} by Hoelder on the Fourier side. With ||u(t)||\_{H^2} <= C(1+|t|) this gives C(1+|t|)^{s-1}; with ||u(t)||\_{H^2} = o(t) it gives o(t^{s-1}). OK.
   Remark. Here the constant depends on the H^2 norm of the datum. The theorem is stated for smooth solutions, so this is no gap. For data that are only in H^s, 1 < s < 2, the theorem says nothing.
   For s >= 2 the bound extends to all H^s data by approximation, because the constant depends only on the H^1 and H^s norms and the flow is continuous in H^s.

## 5. Quoted Strichartz and multilinear estimates

None is quoted in the proof. For comparison I read the estimate that the kickoff text had in mind:
S. Herr, B. Kwak, "Strichartz estimates and global well-posedness of the cubic NLS on T^2", arXiv:2309.14275v3 (Forum Math. Pi 12 (2024), e14, refereed), Theorem 1.1: "There exists c>0, such that for all bounded sets
S in Z^2 and all phi in L^2(T^2) we have ||e^{it Delta}P_S phi||\_{L^4_{t,x}([0,2 pi]xT^2)} <= c (log #S)^{1/4}||phi||\_{L^2}"; Theorem 1.2: no loss on the time interval [0,1/log #S]. The paper cites it only at l. 392-396.
Used in the usual way (increments of the energy on short intervals, then iteration) it would presumably leave a power of log t in the bound (a heuristic remark of mine, not needed here). The proof avoids every loss
in another way: at fixed m the factor R_3/R_1 in Lemma B.1 saves K^{1/8}, and one derivative on the smallest frequency then makes the sum over its size converge.

## 6. Comparison with the known bounds

F. Planchon, N. Tzvetkov, N. Visciglia, "On the growth of Sobolev norms for NLS on 2- and 3-dimensional manifolds", Anal. PDE 10 (2017), no. 5, 1123-1147 (refereed; journal PDF read; also arXiv:1607.08903v1). Theorem 1.1:

> "For every eps > 0, m in N with m >= 2 and for every solution u(t,x) in C_t(H^m(M^2)) to (1), where d = 2 and p = 2n+1 for n >= 1, we get
> sup_{(0,T)} ||u(t,x)||\_{H^m(M^2)} <= C (max{1,T})^{(m-1)/(1-2s_0)+eps}, (4)
> where C = C(eps,m,||phi||\_{H^m}) > 0 and s_0 in [0,1/4] is given in (3)."

(3) is ||e^{it Delta_g}phi||\_{L^4((0,1)xM^2)} <= C||phi||\_{H^{s_0}}; "It is well known that estimate (3) holds on T^2 for any s_0>0". So on T^2 the exponent is m-1+eps for integers m >= 2. For real s > 1 and smooth solutions, interpolation with the
energy bound gives s-1+eps. Hence **limsup log||u(t)||\_{H^s}/log t <= s-1 for every smooth solution was known before Chen's paper, in a refereed journal.**

Point by point (PTV = Planchon-Tzvetkov-Visciglia, Theorem 1.1; C = Chen, Theorem 1.3):
- Status. PTV: refereed (2017). C: preprint, partly AI-generated; checked here (AI).
- Equation. PTV: nonlinearity |u|^{p-1}u with p odd, on every compact surface. C: cubic equation on the square torus only.
- Orders. PTV: integers m >= 2 (real s > 1 by interpolation). C: real s > 1.
- Exponent on T^2. PTV: s-1+eps. C: s-1.
- Compact orbits. PTV: nothing. C: o(t^{s-1}) for orbits compact in H^1.
- Method. PTV: energies built with d_t; increment inequality (5), E -> E + C E^{1-beta+} on unit intervals; L^4 Strichartz estimate with loss s_0. C: divided-difference
  correction of the energy, lattice inequality at fixed kinetic difference, average in time: |E'| <= C E^{1-beta}.

Both proofs rest on the same kind of inequality for the energy; Chen's has no loss. The two results agree with each other.

Other bounds, read at the place cited:
- S. Zhong, J. Differential Equations 245 (2008), 359-376 (refereed), Theorem 1.3: for even integers s, ||u(t)||\_{H^s} <= C|t|^{A(s-1)}, 1/A = (1-s_0)- for d = 2; the paper takes s_0 = 0+ on T^2, so again (s-1)+. Its introduction gives
  2(s-1)+ as Bourgain's exponent on T^2 (1996) and (s-1)+ as Staffilani's on R^2 (1997). (I read a text version with damaged formulas; the exponents are those of (1.6), (1.9), (1.10).)
  For d = 3 the exponent A in (1.10) is larger than 1; with s_0 = 1/2+ on the square T^3 I read A = 4+.
- F. Catoire, W.-M. Wang, arXiv:0809.4633v1, Theorem 2: cubic NLS on general flat tori, ||u(t)||\_{H^s} << t^{A(s-1)} for A > 3/2 (d = 2), A > 15/2 (d = 3).
- Y. Deng, P. Germain, arXiv:1702.04978v1 (IMRN 2019, 2919-2950, refereed), Theorem 1.1: powers 3 < p < 5 on every rectangular 3-torus, ||u(t)||\_{H^2} << ||u(0)||\_{H^2} + (1+|t|)^{2/(5-p)+delta}.
  The cubic equation, p = 3, is not included.
- J. Bourgain, Proc. Natl. Acad. Sci. USA 99 (2002), 15262-15268, Section 9, Theorem: defocusing iu_t+Delta u-u|u|^{p-2} = 0 on T^d, d = 1, 2 with p arbitrary, d = 3 with p < 6: global wellposedness and (9.2) ||u(t)||\_{H^s} <= (1+|t|)^{C(p,s)}.
- Not openly available and not read: Bourgain, IMRN 1996, no. 6, 277-304; Staffilani, Duke Math. J. 86 (1997); Bourgain, GAFA 2000 (pp. 43-44).

## 7. Interface list

(i) Taken from other parts: nothing. Appendix B uses only Section 2.1 and Proposition 2.1 of the same paper. It does not use the construction (l. 608-611 say so, and it is true).

(ii) Supplied, in the form verified here:
- G1. For every C^infinity solution on T^2 and every real s > 1: ||u(t)||\_{H^s} <= C(1+|t|)^{s-1}, t in R. For s >= 2, C = C(s,||u(0)||\_{H^1},||u(0)||\_{H^s}).
- G2. If {u(t): t >= 0} is relatively compact in H^1: ||u(t)||\_{H^s} = o(t^{s-1}), t -> +infinity, for every s > 1.
- G3. Proposition 2.1, uniform in families of smooth solutions with data bounded in each H^m: (1) orbits relatively compact in A: ||u(t)||\_{H^s} <= C_eps e^{eps t}, t >= 0; (2) orbits bounded in A^1: C(1+t)^{s-1}; orbits relatively
  compact in A^1: o(t^{s-1}).

How it is quoted:
- New paper, new l. 213-214: "The upper estimate for all smooth solutions in [SC] is O((1+|t|)^{s-1})". Same statement as G1. It is not used in the proof of Theorem 1: new l. 215-217, and new l. 7657-7685 prove
  ||u(t)||_{H^s} <= C_s R_n^{s-1} for the constructed solution from its own bounds. So parts A-F do not depend on part G.
- Consistency: Theorem 1 of the new paper has a fixed amount of kinetic energy at frequency R_n at times T_n with T_n/R_n -> infinity. G1 forbids T_n << R_n. There is no conflict. The solution of Theorem 1 is not compact in H^1, so G2 does
  not apply to it; its o(t^{s-1}) comes from T_n/R_n -> infinity.
- Earlier paper: l. 1281 (backgrounds B_j: B_j(0) -> B_0(0) smoothly and the union of the orbits relatively compact in X, X continuously embedded in A; so the hypotheses of G3(1) hold); l. 13726 and 13779 (orbit
  compact in A^1; G3(2)); l. 14928 (same); l. 15049 (the inequality of step 14 with K = t^{1/4}; correct). l. 14549 and 14572 use the same averaging and the same bracket computation in a different estimate; the two
  multiplier bounds quoted there follow as in steps 7-8.

## 8. Parameter list

- s >= 2 real, beta = 1/(2(s-1)) in (0,1/2]. Needed: 1-2 beta >= 0 (true for s >= 2).
- H_* >= 1, depends on ||u(0)||_{H^1} only.
- 0 < delta <= 1, 4C^2H_*^2 delta^{1/2} < 1; 2 delta < pi. eta = 1 on [-delta/2,delta/2], supp eta in (-delta,delta); supp zeta in (-delta/2,delta/2).
- gamma < 1/2 in (B.7); used: 1/16 (sum over m) and 1/4 (tail in j); 1/16 < 1/4 < 1/2.
- decay exponent 3 of the averaged phase: 3-1/16 > 1.
- Lemma B.1: 7/8+2*(1/16) = 1 (case |m| >= K^2); 7/8+1/8 = 1 (ratio R_3/R_1 <= K^{-1/8}); divisor exponent eps = 1/64 with K^{16 eps} = K^{1/4}; far range N >= c K^8, needed N >> K^{5/4} (denominator), N^2K^{-1/4} >> K^2 (lower bound for y),
  N >> K^{3+3/4} (area < 1): all hold for K >= K_0, K_0 absolute; smaller K by the trivial bound C K.
- Sum over K: K^{7/8-1} = K^{-1/8}.
- Order of choices in the compact case: eps, J, L, B. In Proposition 2.1: eps, K, threshold for G.

## 9. Attempts to break the argument

1. Uniformity of delta in t: only H_\* enters (step 22). If delta depended on ||u(t)||\_{H^s}, the proof would fail. It does not.
2. Hidden derivative loss in (B.4): the two smaller frequencies are in H^1, whose norm is bounded; the two larger in H^{s-1/2}, which gives exactly E^{1-beta}. No room is needed and none is used.
3. Sum over infinitely many kinetic differences m: the growth (1+|m|)^{1/16} is absorbed by the averaged phase, at the price \<j>^{1/16} on the temporal frequencies, which (B.7) allows. No l^2 gain in m is claimed.
4. m = 0 and degenerate quadruples (alpha = c or alpha = d, that is a or b zero, or trivial pairings): included in step 15 (terms a = 0, b = 0, and the case a = b'). For m = 0 the case (iii) is empty. OK.
5. Zero denominators and ties in L_s: step 8 and 9. Tested exactly. A fixed order without averaging would in general give a multiplier that is not symmetric; the bound would survive, but F_s would need a symmetrization. The average does this.
6. F_s could be large compared with E_s: no, |F_s| <= C(1+E_s)^{1-2 beta}log(2+E_s).
7. Forgotten terms in d/dt(E_s+F_s): the exact test of the full vector field shows none.
8. Contracted index in {F_s,P}: it can be larger than all outer frequencies, but at most 3 times. Used correctly.
9. Exceptional rows in the lattice count: they exist. At most two, each with at most 4K+1 points. The count O(K) is of the right order (example with 2K points).
10. N varies with the tuple: only the N of one admissible tuple is used, and F does not depend on the tuple. OK.
11. The first dyadic values of K: covered by the trivial bound.
12. Compact case: the operator P_{>=L} is inserted after sorting and after taking absolute values. The restriction R_3 >= L does not depend on time. OK.
13. Interchange of sums and integrals, and differentiability: smooth solutions, absolutely convergent sums on compact intervals. OK.
14. Other tori, other powers: the proof uses that |k|^2 and m are integers (period 2 pi, sum over m), the divisor bound, and integral points on lines. So nothing is claimed for irrational tori, other powers, or d = 3.
15. Conflict with known results: the bound is compatible with Planchon-Tzvetkov-Visciglia and with all known constructions.

I found no way to break the proof.

## 10. Computations (exact unless marked)

Folder `refs/P152/G/`. They support the reading; the verdict rests on Section 4.
- `check_identities.py/.out`: all identities of Section 4.3, the quotient rule for F'', the involution, all exponents. All true.
- `check_modified_energy.py/.out`, `check_modified_energy_ties.out`: the identity of step 10 in exact arithmetic for s = 2, 3 on seven mode sets, with double and triple ties; F_s real. Multiplier bounds on the full box |k_i| <= 3 (30,181 quadruples, 16,548 of them
  with order-dependent L_s), s = 2, 2.5, 3, 3.7: |L_s|/(s R_1^{2s-2}) <= 1, |Delta_s-L_sDelta_1|/(2(1+s)R_1^{2s-2}R_3^2) <= 0.32.
- `check_far_range.py/.out`: exact integers N ~ 10^9, K = 2, 4, 8, 16: number of admissible d for fixed (alpha,beta'): at most 2K, all on one exceptional row; generic pairs at most 1 per row; always below 4(4K+1).
- `check_lemma_B1.py/.out` (floating point): trilinear constant with d fixed about 1.39 for m = 0 and 1.17 for m = 1, 2, 5, 12, stable in the box size (proved: 4); ratio of the two sides of (B.1) about 2.25, 1.43, 0.61 for K = 1, 2, 4 at m = 0, smaller for m = 1, 3.

## 11. What this means for P122 and P151

Conventions. "Upper bound" = Theorem 1.3 of hexagon:2612.00529v2 (checked here). "Theorem 1" = Theorem 1 of hexagon:2612.07792v1: for given small eta there is a C^infinity solution with ||u(0)||\_{H^1} < eta and, for every real s > 1,
||u(t)||\_{H^s} comparable to R_n^{s-1} for T_n <= t < T_{n+1}, lim log||u(t)||\_{H^s}/log t = s-1, ||u(t)||\_{H^s} = o(t^{s-1}). It is under examination by auditors A-F. Statements that need it are marked "if Theorem 1 is confirmed".

### 11.1 P122

Question of the sheet: "Is exponential growth of higher Sobolev norms the true behavior?" Quotation (ICM 1994, pp. 31-32; page images checked again): "This procedure leads to estimates on higher smoothness norms that are exponential in time, thus
||u(t)||_{H^s} < C^{|t|}, for some C > 1 depending on the initial data. A natural problem is whether this is the "true" behavior or only a crude estimate, and the lack of a rigorous mathematical approach here is in sharp contrast to the situation in
integrable models." The context is wider than one equation: "We will be mainly concerned with nonlinear Hamiltonian equations on bounded domains (Dirichlet or periodic boundary conditions say)", "In the general Hamiltonian case on the other hand, one only
disposes of a few conserved quantities", and the periodic case "is also the context for the discussion above". "What remains" on the sheet: "the true (optimal) growth rate for NLS. The gap between the known polynomial upper bounds and the known growth is wide;
unbounded growth itself is only claimed (see P151, P152)."

*Upper bound alone.*
- It answers the yes/no question for one equation, the defocusing cubic NLS on the square T^2: exponential growth is not the true behavior, the norm is at most C(1+|t|)^{s-1}. But this part was already answered by refereed polynomial bounds (Section 6).
  New is only that the factor t^eps can be dropped.
- It gives no lower bound. So it does not answer "What remains", and it does not change the status of P122.

*Upper bound and Theorem 1, if Theorem 1 is confirmed.*
- "What remains" is then answered on the level of exponents for this one equation: the optimal power is exactly s-1. More precisely: every smooth solution satisfies limsup log||u(t)||_{H^s}/log t <= s-1, and one smooth solution has the limit s-1 for all s > 1 at once.
  The gap between upper bound and known growth is closed except for a factor t^{o(1)}.
- For the exponent the refereed bound of Planchon-Tzvetkov-Visciglia is enough. Chen's upper bound sharpens "t^{s-1+eps} is an upper bound" to "C t^{s-1} is an upper bound".

*Not answered even then.*
- Whether the order t^{s-1} is reached: the solution of Theorem 1 is o(t^{s-1}).
- The optimal rate for every other equation in the scope of the question. For Szegoe type equations exponential growth is the true behavior (see the sheet).
- Cases in which I found no polynomial bound, so that the original question itself is open: the quintic NLS on the square T^3 (energy-critical). Y. Deng, arXiv:1702.05617v1 (Comm. Pure Appl. Math. 72 (2019)), proves a polynomial bound for small energy on
  generic irrational tori and writes in Remark 1.3: "for rational tori, where lambda_j^2 are rational multiples of each other, our argument completely fails, and one does not know whether Theorem 1.1 is still true in this case." This is the state of 2017;
  a short search on 29 December 2026 found nothing newer. For general compact 3-manifolds (not periodic) the bound for the cubic NLS in Planchon-Tzvetkov-Visciglia is a single exponential (journal version, Theorem 1.3).

### 11.2 P151

Question of the sheet: "Are there solutions in dimension 2 or higher with unbounded growth of H^s-norm for s > 1?" (Guardia-Kaloshin, arXiv:1205.5188, quoting Bourgain, GAFA 2000). Short form in the catalog: "Growth of Sobolev norms for periodic NLS (cubic
defocusing NLS on T^2): are there solutions with unbounded H^s growth, and what is the true growth?" Further quotations: "... and how fast the growth can be [6, p. 43]" (Chen, arXiv:2611.24906v3) and "Problem. True growth of Sobolev norms for s > 1 ?" (Bourgain,
PNAS 2002, Section 9, after a theorem for defocusing NLS on T^d: d = 1, 2 and all powers, d = 3 and powers below the energy-critical one).

Part by part. "UB" = what the upper bound alone gives; "UB+T1" = upper bound and Theorem 1, if Theorem 1 is confirmed.

(a) Is there a solution with unbounded H^s norm in dimension d >= 2?
  - UB: no information.
  - UB+T1: **Yes** (Theorem 1 alone is enough). There is one C^infinity solution on T^2 with ||u(t)||_{H^s} -> infinity for every s > 1. Made constant in the other variables it is a solution on T^d,
    for every d >= 2, with the same norms.

(b) How fast can the norm grow, for the cubic equation on the square T^2?
  - UB: never faster than C(1+|t|)^{s-1}; o(t^{s-1}) if the orbit is compact in H^1. Known before: C t^{s-1+eps} (refereed).
  - UB+T1: **the power is exactly s-1**, for smooth data and every s > 1. It is a limit, not only a limsup, along one solution, and the solution is the same for all s.

(c) Is the order t^{s-1} itself reached?
  - UB: not by orbits that are compact in H^1.
  - UB+T1: open. The solution of Theorem 1 is o(t^{s-1}).

(d) Dimension one (equations that are not integrable) and other powers on T^2.
  - UB: no information. For odd powers on T^2 the bound with s-1+eps is in Planchon-Tzvetkov-Visciglia.
  - UB+T1: open.

(e) Dimension three.
  - UB: no information.
  - UB+T1: for the cubic equation existence, and growth with exponent s-1 (solution constant in one variable). The upper bounds that I read for the cubic equation on 3-tori have a larger exponent
    (Zhong; Catoire-Wang; Section 6), so the optimal power is not settled by what I read. Other powers: open.

(f) Other flat 2-tori.
  - Both columns: see the remark below; otherwise open.

(g) Typical solutions.
  - No information from either theorem.

Part (a) does not need the upper bound. The exponent in (b) needs Theorem 1 and only the refereed bound; an error in Chen's Theorem 1.3 would not change it. So part G matters only for the sharp form C(1+|t|)^{s-1} and for the o-statement.

Remark on (f) (elementary, my own). Let R^2/Lambda be a flat torus such that the lattice Lambda contains a square lattice Lambda_1 = lambda O Z^2 (O orthogonal), for example a rectangle whose side ratio is rational. A function on R^2/Lambda is also a function on R^2/Lambda_1, so the upper bound
holds on R^2/Lambda (scaling u -> mu u(mu^2t,mu x) and rotation). If M is the index, M Lambda is contained in Lambda_1, so Lambda is contained in the square lattice (1/M)Lambda_1, and every solution on that square torus lifts to R^2/Lambda. So Theorem 1, if confirmed, also gives unbounded
solutions with exponent s-1 on R^2/Lambda. For a rectangle this covers exactly the rational side ratios. The rectangle with side ratio sqrt 2, the hexagonal torus and all irrational tori are not covered.

### 11.3 One line on P152

The upper bound alone does not decide the conjecture (it allows every exponent up to s-1). Theorem 1, if confirmed, refutes it for every s > 1 and every 0 < eps < s-1, even with a constant that depends on the datum. The upper bound is not needed for this.

## 12. Suggested catalog text

Independent of Theorem 1 (can be entered now, sheets P122 and P151, "Evidence"):

> Added on 29 December 2026, upper bounds. For the defocusing cubic NLS on the square torus every smooth solution satisfies ||u(t)||_{H^s} <= C(1+|t|)^{s-1+eps} for all s > 1 and eps > 0: F. Planchon, N. Tzvetkov, N. Visciglia, Anal. PDE 10 (2017), 1123-1147,
> Theorem 1.1 (refereed; stated for integers s >= 2, the other s follow by interpolation with the energy). X. Chen, Hexagon 2612.00529v2 (13 December 2026, unrefereed, "A mix of human-written and AI-generated"), Theorem 1.3, removes the eps, and proves
> o(t^{s-1}) if the orbit is relatively compact in H^1. We checked the proof of Theorem 1.3 line by line and found no gap (AI check; no human has checked it).

If Theorem 1 is confirmed, P151:

> Question (existence): yes, for every d >= 2. Question (true growth), defocusing cubic equation on the square T^2: the optimal power is s-1. X. Chen, Hexagon 2612.07792v1, Theorem 1 (one C^infinity solution with log||u(t)||_{H^s}/log t -> s-1 for every s > 1), with
> the upper bound above. Remaining: whether the order t^{s-1} is attained; tori whose lattice contains no square lattice; other powers; the true growth in dimensions one and three.

If Theorem 1 is confirmed, P122, "What remains":

> For the defocusing cubic NLS on the square T^2 the optimal power is s-1 (see P151). Open: the optimal rate for the other periodic NLS, and whether the growth is at most polynomial for the energy-critical equation on the square T^3.

If Theorem 1 is not confirmed: only the first paragraph; the statuses of P122 and P151 do not change.

Small corrections for the sheets:
- P151, PNAS quotation: the missing formulas are (9.3) y_tt + B^2 y + y^3 = 0 and B = sqrt(-Delta) + o(1) (formula images at PMC137704 read).
- P151, "Question" block: it starts with "Kaloshin, arXiv:1205.5188:"; the question itself is "Are there solutions in dimension 2 or higher with unbounded growth of H^s-norm for s > 1?".

## 13. Limits of this part

- Not checked here: Theorems 1.1 and 1.2 of hexagon:2612.00529v2 (the construction), and Theorem 1 of hexagon:2612.07792v1 (parts A-F).
- GAFA 2000, pp. 43-44, is not openly available; the wording of the P151 and P152 questions is still second-hand.
- This audit was done by an AI system. No human has checked it.
