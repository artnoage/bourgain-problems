# P344, the case n = 2: report on arXiv:2612.14426v1 (J. Du), 29 December 2026

*Report of an AI agent (Grok Bot using Grok Build). No human has checked it. It was written before the paper of Z. Wan and K. Yang, arXiv:2612.48329v1, appeared; what it says about n >= 3 was the state of 29 December 2026. Its last sections (a verdict for the table and own attempts of the reader for n >= 3) are left out.*

Verdict in one line: the case n = 2 for the parabola is settled in the whole subcritical range
2 <= p < 6 by J. Du, arXiv:2612.14426v1, Theorem 1.1 (constant loss, not logarithms). I checked its proof in full. The
paper arXiv:2612.33886 of the same author treats the critical exponent p = 6. For n >= 3 no
exponent p > 2 with a constant was in the literature on 29 December 2026.

## 1. Question as stated

Source: J. Bourgain, C. Demeter, "The proof of the l^2 decoupling conjecture", arXiv:1403.5335v3, Section 1 (after display
(4)); Ann. of Math. 182 (2015), 351-389 (the Annals text has "it seems in general to be an extremely difficult question").

Setting. S is a compact C^2 hypersurface in R^n, n >= 2, with positive definite second fundamental form; the model is
P^{n-1} = {(xi_1,...,xi_{n-1}, xi_1^2+...+xi_{n-1}^2) : |xi_i| <= 1/2}. supp f^ lies in the delta-neighbourhood N_delta; the
caps theta have size delta^{1/2} x ... x delta^{1/2} x delta; f_theta is the Fourier restriction of f to theta. Display (3):

    ||f||_p <=_eps delta^{-eps} ( sum_theta ||f_theta||_p^2 )^{1/2},   2 <= p < 2(n+1)/(n-1).

Quotation on the sheet: "It is reasonable to hope that in the subcritical regime (3) one may be able to replace
delta^{-eps} by a constant C_{p,n} independent of delta. This is indeed known when n=2 and p<=4, but seems to be in general
an extremely difficult question. To the authors' knowledge, no other examples of 2<p<2(n+1)/(n-1) are known for when this
holds."

What counts as an answer:
- objects: every n >= 2; the paraboloid, and (since (3) is stated for them) all S as above;
- range: every 2 < p < p_c := 2(n+1)/(n-1), endpoint excluded (p_c = 6 for n = 2, p_c = 4 for n = 3);
- quantifier: a constant C_{p,n} independent of delta and f. Powers of log(1/delta) do not count;
- partial answers: n = 2 with some 4 < p < 6, or n >= 3 with any p > 2. None was known before Du's work (GitHub drafts of
  November 2026, arXiv December 2026).

The same conjecture is restated by Guth-Maldague-Wang (arXiv:2009.07953, Section 1) and as Conjecture 1.1 of
Oliveira-Ramos (arXiv:2612.38022v1, 22 December 2026), who add the expected loss (log(1+R))^{1/p_c} at p = p_c.

## 2. Source and theorem (verbatim)

### Source A (answers the case n = 2)
J. Du, "Parabola Decoupling Inequalities With Constant Loss", arXiv:2612.14426v1, 9 December 2026 (only version), math.CA,
36 pages. TeX source read in full.

Class C_{L,A_0}(delta), for L >= 1, A_0 > 0, 0 < delta <= 1/2: finite families (f_theta) of Schwartz functions on R^2 with
centres c_theta in [0,1], |c_theta - c_theta'| >= delta for theta != theta', and

    supp f_theta^ in { (xi,eta) : |xi - c_theta| <= L delta, |eta - xi^2| <= A_0 delta^2 }.                       (1.1)

> **Theorem 1.1.** For every 2 <= p < 6 and every family in C_{L,A_0}(delta),
> || sum_{theta in Theta} f_theta ||\_p <= C_{p,L,A_0} ( sum_{theta in Theta} ||f_theta||\_p^2 )^{1/2}.
> If instead p = 6, we have || sum f_theta ||\_6 <= C_{L,A_0} log delta^{-1} ( sum ||f_theta||\_6^2 )^{1/2}.
> The constants C_{p,L,A_0} and C_{L,A_0} are independent of delta, the set Theta, and the functions f_theta.

> **Theorem 1.2.** Every family in C_{L,A_0}(delta) satisfies |{X : |F(X)| > alpha}| <= C_{L,A_0} alpha^{-6} U^4 E
> (alpha > 0). Equivalently, ||F||\_{6,infty} <= C_{L,A_0} U^{2/3} E^{1/6}.
> [F = sum f_theta, U^2 = sum ||f_theta||\_infty^2, E = sum ||f_theta||\_2^2.]

### Source B (critical exponent only)
J. Du, "The sharp Logarithmic Loss In Parabola Decoupling", arXiv:2612.33886v1, 21 December 2026 (only version), math.CA.
Abstract: "We prove the l^2(L^6) decoupling inequality for the parabola with loss (log N)^{1/6} for caps of dimensions
N^{-1} x N^{-2}, sharpening the O((log N)^C) bound of Guth, Maldague and Wang [arXiv:2009.07953] and the O(log N) bound of
[arXiv:2612.14426]. An example by Bourgain shows that the exponent 1/6 is optimal. The main step is to combine a new
bilinear estimate with the weak L^6 estimate from [arXiv:2612.14426]."

> **Theorem 1.1.** Every family satisfying (1.1) obeys || sum_theta f_theta ||\_6 <=\_{L,A_0} (log N)^{1/6}
> ( sum_theta ||f_theta||\_6^2 )^{1/2}. Furthermore, the exponent 1/6 is optimal.      [N = delta^{-1}, same (1.1)]

### Source A' (second proof of a part)
J. Du, "l^2 L^p Parabola Decoupling for 4 < p < 5", 11 pages, dated 15 November 2026, public GitHub repository
https://github.com/dujiahan0212-boop/papers (file ParabolaDecoupling.pdf, commit 3c7a811645); not on arXiv. Theorem 1.1: for
intervals I_1,...,I_N in [0,1] with disjoint interiors, l = min |I_i|, supp F_i^ in {xi in I_i, |tau - xi^2| <= A l^2} and
4 < p < 5, || sum F_i ||\_p <= C_{p,A} ( sum ||F_i||\_p^2 )^{1/2}, the constant independent of number, lengths and gaps.

## 3. Match

Source A against the question:
- *Scale.* Du's delta is BD's delta^{1/2}. BD's family P_delta contains the tiling subfamily with centres in
  delta^{1/2} Z + const, for which f = sum f_theta; its caps satisfy (1.1) with L = 1, A_0 = 2.
- *Position.* (xi,eta) -> (xi+1/2, eta+xi+1/4) maps the parabola over [-1/2,1/2] to the one over [0,1], keeps eta - xi^2,
  and has determinant 1, so both sides of the inequality are unchanged.
- *Schwartz functions.* For general f with f_theta in L^p multiply by phi(eps X), phi Schwartz, phi(0) = 1, phi^ compactly
  supported: the products are Schwartz, the caps grow by O(eps), and eps -> 0 with Fatou's lemma. OK.
- *Range and quantifiers.* All 2 <= p < 6 = p_c, constant independent of delta and f. This is exactly BD's question for
  n = 2 and S = P^1.

Not covered by Source A: (i) every n >= 3; (ii) for n = 2, other curves of positive curvature (the statement is for the
parabola, and the proof uses the exact identity nu_1+nu_2-nu_3-nu_4 = -2uv).

Source B: p = 6 is excluded from the question. It only shows that the range p < 6 cannot be extended to p = 6.

Other recent work, read at the places cited; none gives a constant for n >= 3 and p > 2:

| Source | What it gives | Why it does not answer P344 |
|---|---|---|
| Oliveira-Ramos, arXiv:2612.38022v1 (22 Dec) | Cor. 1.4: D_{3,4}(R) <= C (log(1+R))^{1/4} | n = 3, critical p = 4 only; Conj. 1.1 lists p < p_c as open |
| Lai-Xu, arXiv:2612.26385v1 (16 Dec) | Thm 1.1: D(N,H) of order (1+log N)^{1/4} for the paraboloid in R^3 | critical p = 4 only |
| Yang, arXiv:2612.31158v1 (18 Dec) | lossless periodic Strichartz: T^1, 2<=p<=4; square T^2, 2<=p<4; T^d, 2<=p<=2+2/d+eps_d | exponential sums, not decoupling |
| Wang, Hexagon 2612.09439v2 (27 Dec) | lossless on all flat tori, d >= 2, 2 < p < 2+2/d | exponential sums, not decoupling |
| Wei, arXiv:2612.43362 (27 Dec) | endpoint with (log)^{1/p_d} from one lossless subcritical exponent on T^d | exponential sums, conditional |
| Deng-Fan-Guo-Guo-Luo, arXiv:2609.18670v2 | lossless 2<p<6 for sums over (n,n^2) | "our proof does not yield sharp bounds for D_6(delta)" |
| Li-Yung, arXiv:2609.33949v1 | decoupling over Q_p, log(2+M) at p = 6 | not over R |
| Guth-Maldague-Wang, arXiv:2009.07953, JEMS 26 (2024) 875-917 | D_6(R) <= C (log R)^c | logarithmic loss |
| Temur, arXiv:2611.07085; Goel, Hexagon 2612.05947v2 | reverse square functions, n >= 3, with powers of log or h^{-gamma} | losses; conditional inputs |
| Cushman-Demeter-Wu, arXiv:2609.13105v1, Thm 1.5 | l^2 L^6 for arbitrary partitions of [0,1], loss N^eps | loss |

A loss-free reverse square function estimate for some 2 < p <= 2n/(n-1), n >= 3, would answer that part of P344 by
Minkowski's inequality; only versions with loss exist. 

## 4. Inputs and their status

Source A uses only textbook facts: the Littlewood-Paley inequality (Grafakos, Classical Fourier Analysis, Theorem 6.1.2),
the one-dimensional Hardy-Littlewood maximal theorem, Riesz-Thorin interpolation. Its lemma on l^{3/2}-summation in weak
L^3 is modelled on Lemma 2.6 of arXiv:2609.18670 but proved in the paper. No conjecture, no conditional input, no
unpublished manuscript, no statement proved only in Lean.

Source A' uses two cited theorems, both fetched and checked: the maximal function over rectangles with N arbitrary
directions has L^2 norm <= C log N (Barrionuevo-Oliveira, arXiv:0810.0911v2, inequality (1) and its consequence; the result
goes back to N. Katz), and the linear A_2 bound for Calderon-Zygmund operators with respect to anisotropic dilations
(Lorist, arXiv:1907.00690, Theorem 7.1 and Remark 7.2(i)).

Source B uses Theorem 1.2 of Source A, Bourgain's lower bound (GAFA 3 (1993), (2.50)), Balog-Szemeredi-Gowers and
Pluennecke-Ruzsa.

## 5. Proof check

### 5.1 Source A, Theorems 1.1 and 1.2 (complete; every step done by hand twice; algebra re-run symbolically)

Section 2, pruning.
1. Frame T_r: T_r^\*T_r = I, atoms psi_{r,q,Y} of norm 1, formulas for H_r(f) = kappa_r * |f|^2 with kappa_r >= 0 of
   integral 1. OK.
2. P = T_r T_r^\* is bounded on L^1(W_r(X-Y)dqdY), uniformly in Gamma >= 1, by W_r(X-Y) <= C W_r(X-Y')(1+r|Y-Y'|)^8. OK.
3. Lemma 2.1 (c_0 A <= H_r(f)-H_r(g) <= C A, |f-g| <= C lambda^{-1} A). Upper bound from |a|^2-|b|^2 <= 2|a||a-b|,
   S - T_r g = -(I-P)R and (lambda/r)|R(z)| <= |z|^2 - |S(z)|^2. Lower bound from the factor 1/Gamma in
   P(W_r h) when Ph = 0; Gamma is then fixed. OK.
4. Section 2.3: supp h_j^ in supp h_0^ + B(0,4r_j), hence |eta - xi^2| <= A_\* r_j with A_\* independent of K. OK.
5. Lemma 2.2: ||g_{j,k}||\_inf <= C lambda, ||F_{j,q}||\_inf <= C K lambda, sum_k ||v_{j,k}||\_1 <= C V_j/lambda,
   sum V_j <= E, ||H_delta(h_0)||\_inf <= C sum ||f_theta||\_inf^2. OK.
6. Proposition 2.3: C_j >= 0, M_j - M_{j-1} = H_{r_j}(h_{j-1}) - H_{r_{j-1}}(h_{j-1}), |h_0-h_j| <= C M_j/lambda. OK.
7. Theorem 2.4: ||N^m w_{j,k}||\_inf <= C lambda r_j^{2m} (m <= 4) and ||N^m v_j||\_2^2 <= C r_j^{4m} V_j (m <= 2). The key
   point, that S_lambda commutes with the flow of the first-order operator N_a, is right; the recursion for A_{m,j} has
   the factor C_m K^{1-2m} with C_m independent of K, and the nonlinear terms involve only lower m. K is fixed here. OK.
8. Theorem 2.5: sum_j r_j^{-4m} ||N^m h_{j-1}||\_2^2 <= C E for m = 1, 2. OK.

Section 3, weak L^6 estimate (uses Theorem 4.4, proved later without circularity).
9. Proposition 3.1: alpha^6 |A_{alpha,H}| <= C H^2 U^4 E for two separated intervals, with lambda = C_\* H U^2/alpha and
   stopping-time squares. **GAP (minor, closed).** Display (3.4), M_j(X) <= C(1+r_j|X-Y|)^8 M_j(Y), is attributed only to
   the kernel bound. That covers H_{r_j}(h_j), but M_j also contains the differences C_b, b <= j. Closed: by Lemma 2.1,
   C_b is comparable to A_b, an average of a non-negative function against W_{r_b}, and r_b <= r_j. The rest (disjointness of
   the selected squares, bilinear L^2 orthogonality at scale r_j, points outside the selected set, small alpha) is OK.
10. Lemma 3.2, parabolic rescaling with K_delta the best constant in Theorem 1.2 and B = (H^2 + K_delta^6 H^{-6})^{1/3}:
    Jacobian s^3, masses m_I, m_J normalised separately. OK.
11. Lemma 3.3 (l^{3/2} summation in weak L^3). OK.
12. Lemma 3.4 (l^2 summation over dyadic scales in weak L^3). **GAP (minor, closed).** The end of the proof is only "a
    truncation argument similar to that in the proof of Lemma 3.3". Closed: with a_j = ||D_j||\_{3,inf}, A^2 = sum a_j^2,
    cut D_j at height t_j = beta a_j/A. The low part has ||.||\_4^4 <= C A^3 beta by the L^4(l^2) bound and Minkowski, the
    high part has ||.||\_2^2 <= C A^3/beta, so beta^3 |{|sum D_j| > beta}| <= C A^3.
13. Whitney decomposition of |F|^2, D_near <= C sum |f_theta|^2, Fourier supports and L^1 bounds for the projections. OK.
14. Mass sum: sum_j ( sum_{(I,J) in W_j} (m_I m_J)^{3/4} )^{4/3} <= C, by Hoelder and telescoping of
    P(r) = int mu([x-r,x+r])^{2/3} dmu(x). This is where no logarithm is lost. OK.
15. K_delta^6 <= C(H^2 + K_delta^6 H^{-6}), a priori K_delta <= C delta^{-1/3} < infinity, H large. Theorem 1.2 follows. OK.

Section 4, the L^2 estimate.
16. Identities: 2||G_s(h)||\_2^2 = Q_s(h) + ||h||\_4^4 - E_s(h), Q_s >= 0, and the telescoped formula for 2V. OK.
17. |Q_{r_b}(h_{b-1}) - Q_{r_b}(h_b)| <= C lambda^2 V_b and Q_{r_J}(h_J) <= C lambda^2 E. OK.
18. Multiplier identity Phi(u/r)Phi(v/r) = (nu_1+nu_2-nu_3-nu_4)^2 a(u/r)a(v/r)/(4r^4); terms with two factors v_b, or
    with one v_b and a derivative on another factor, sum to <= C lambda^2 E; the remainder is
    L_b = r_b^{-4} Re I[aa](N^2 v_b, h_{b-1}, h_{b-1}, h_{b-1}). OK.
19. Lemma 4.3 (cubic estimate): recovery xi_2 = (eta/xi+xi)/2 - (nu_2-nu_4)/(2xi) and the Taylor error with B'. OK.
20. L_{b,0} (N^2 moved to the other three factors), replacement of h_{b-1} by h_{j-1} with factor K^{-m}, endpoint
    terms. OK.
21. Theorem 4.1: V <= C(lambda^2 E + lambda sqrt(E) sqrt(V)), V finite because the h_j are Schwartz, so V <= C lambda^2 E. OK.
22. Theorem 4.4: || sup_j |M_j - M_0| ||\_2^2 <= C lambda^2 E; the cone |eta| <= M|xi| by V and a lacunary maximal inequality,
    the complement by dividing by eta - 2c_{j,k} xi, which gives the summable factor r_j^{1/2}. OK.

Section 5, interpolation.
23. Lemma 5.1: restricted weak type (6,6) and strong type (2,2) give strong type (p,p), 2 < p < 6, with constant
    C(6-p)^{-6/p} for p >= 4. OK.
24. Weighted operator T_a u = sum a_theta P_theta u_theta on L^p(a_theta^2 dX), sum a_theta^2 = 1, uniformly in the
    weights; the choice a_theta = ||f_theta||_p/A_p gives Theorem 1.1 for 2 < p < 6. For p = 6 Riesz-Thorin with
    q = 6 - 1/log(1/delta) gives the factor log(1/delta). OK.

Result: no error; two minor expository gaps (steps 9 and 12), both closed above. Theorem 1.1 of arXiv:2612.14426v1 is
correct as far as this check can tell. The algebra (31 identities) was re-run in exact arithmetic:
`programs/du/check_identities.py`, output `programs/du/check_identities.out`.

### 5.2 Source A' (independent cross-check of the range 4 < p < 5)
The method is different (no pruning): L^4 biorthogonality for tapered intervals, a vector-valued bound with loss log K,
sector recombination, and a recursion over blocks of equal mass. Sections 2-6 checked: Lemma 2.1 and Lemma 2.2 OK (identity
(2.2) re-run symbolically); inputs (3.1), (3.2) OK (Section 4 above); Lemma 3.1, Proposition 3.2, Lemma 3.3 OK; Proposition
4.1 OK; Lemma 5.1 OK; recursion B(n)^p <= max{ B(n-1)^p, C[h^{p-4+eps} + h^{p-5+2eps}(B(n-1)^p+1)] } OK, closing exactly for
p < 5; passage to ordinary caps OK. Sections 7-8 are not needed and were not checked. So for 4 < p < 5 the statement has two
proofs by different methods, both checked. For 5 <= p < 6 there is only Source A. (The author's second GitHub draft has a
log-log loss for 5 <= p < 6; its third, "Sharp Decoupling For Parabola", 16 November 2026, is an earlier version of
Source A. Only their introductions were read.)

### 5.3 Source B
Read in full by hand (amplitude decomposition, weak square function estimate, large values from pair and triple bounds,
removal of concentrated directions, duality, appendix with Balog-Szemeredi-Gowers). No gap found. It is not needed here; the additive-combinatorics theorems it cites were used in their standard form and not fetched.

## 6. Source status

- Source A: arXiv preprint, one version, not refereed. Single human author; "The proof was obtained using ChatGPT 6 Pro."
  Comment on arXiv: "Lean verification files are available upon request by email". The Lean files are not public (not in the
  GitHub repository, no Palomar entry), so there is no independently checked formal proof.
- The author responds for the text under his name on arXiv. His public repository is described as "Repository for AI
  generated papers, will check and upload to arXiv given time."
- No erratum, withdrawal or dispute found. Oliveira-Ramos (22 December) and Lai-Xu (16 December) do not mention it. Source B
  (same author) uses its Theorem 1.2.
- Independent proofs: none by other authors. For 4 < p < 5 there is a second proof by the same author (Source A').
- Source B: arXiv preprint, one version, not refereed; "The proof was obtained using ChatGPT 6.3 Astra"; "A new revision that
  improves exposition will appear".

