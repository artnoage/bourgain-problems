# P064, reader A: report on hexagon:2612.12324v1, Sections 2 and 3

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026: one of three reports on the preprint hexagon:2612.12324v1 of Z. Wang; the summary is in [P064.md](../P064.md). No human has checked it. The programs named in it are in the folder [programs/A](programs/A). References to internal files are removed or replaced by the text of the notes of this reader; the mathematical text is unchanged. sha256 of the original report: 83bdd869fa199e0f1c463ee78a350719007c7d753e960dabdcc3358d230b09dc.*

Paper: Ziming Wang, "Wiener-Wintner averages with modulation at polynomial sampling times", hexagon:2612.12324v1 (30 December 2026, 29 pages, AI-assisted, unrefereed).
Checked by reader A on 31 December 2026. "l. n" is line n of the TeX file `hexagon-2612.12324v1.tex` (sha256 cc6377b58d6c3439fbccaa2ef14e82ef4d0ce2b6bb040ba2856da26a49884110). L = N^d, P in Z[t] has degree d >= 2 and leading coefficient a_d, (log N)^(-B) <= delta <= 1/2, K = exp(C(1+log(2/delta))^C), dimension m <= C(1+log(2/delta))^C.

## 1. Verdict

| Statement | Place | Verdict |
|---|---|---|
| Lemma 2.2 (one nilsequence for L/K rows) | l. 260-459 | CORRECT |
| Proposition 2.1 (many theta_x in one arc of length K/L) | l. 243-252, 755-759 | CORRECT |
| Lemma 3.2 (from A(x+P(n)) back to A) | l. 507-531 | CORRECT |
| Proposition 3.1 (common cover of the frequencies) | l. 485-498, 535-753 | CORRECT |

I found no gap and no error in the two sections. The verdicts rest on four imported results: Kravitz-Kuca-Leng (KKL), Proposition 4.9 and Theorem 1.10 (this one in the corrected form of F1); Leng-Sah-Sawhney (LSS), Theorem 1.2; Leng, Theorem 4. Their hypotheses are satisfied in every use. LSS and Leng are arXiv papers without a journal reference on arXiv, and LSS itself uses Leng's results. So Leng's Theorem 4 is the point on which Sections 2 and 3 depend most.

Short answers to six special questions:

- (a) U, the prefix M_0 and the group order do not depend on the row. Hoelder uses only |J| <= CL. The slopes m_omega are the numbers 1, ..., 2^k, each once. All differences Q_i - Q_i', also with Q_0 = 0, have degree d and a leading coefficient of size at most 2^(kd) |a_d|.
- (b) The quotations are right. The lower coefficients of the Q_i (up to N^(d-j)) enter neither V nor the range of H. The remark on the misprint in KKL, Theorem 1.10, is right.
- (c) The removal of the progressions is right, with a loss of delta^(-O(1)).
- (d) The norm of LSS and the range of its parameters fit. For delta >= (log N)^(-B) one has log K = (log log N)^(O(1)), so K = N^(o(1)), and also K^(C m^C) = N^(o(1)).
- (e) The cover is common to all x and I. The factorization is made on the line of t = x+P(n), before x, I and theta are chosen. The unbounded numerators do no harm. There are at most s <= k rounds, each with at most K cases.
- (f) I proved the main steps for P(n) = n^2 in another way and treated a Heisenberg example completely ([SECOND-DERIVATION-A.md](SECOND-DERIVATION-A.md); summary in Section 5).

## 2. Findings

None of them changes a statement of Sections 2 and 3.

**F1. Misprint in KKL, Theorem 1.10; the paper handles it correctly** (l. 399-403). In arXiv:2407.08636v3 the conclusion of Theorem 1.10 has E_j = sum over u in {0,1}^d, but the coefficients gamma_(ju) are defined for u in {0,1}^r. For d < r the printed formula has no meaning. The proof (display (56) and all displays after it), the model case Proposition 5.1 and the application in Section 9 use {0,1}^r. Seriousness: none for the paper.

**F2. Page number** (l. 376 and 400, "p. 79"). This refers to the journal version (82 pages), which I could not see. In arXiv v3 (62 pages) display (56) is on p. 58 and Section 9 begins on p. 59; the content agrees with what the paper says. Repair: cite the arXiv version too.

**F3. Small slips in the proofs behind KKL, Proposition 4.9** (used at l. 364-383). (i) In Lemmas 4.3 and 4.4 the "popularity principle" gives the lower bound delta^3/32, not the printed delta^2/16, and the other values of x are not discussed. (ii) These lemmas assume functions that live on [N]^D, but after the first differencing they live on translates that depend on h. (iii) Proposition 4.9 is printed without the words "supported on [N]^D". (iv) The bound mu_H(h) <= 1/(4H+1) in its proof lacks a factor 2 per variable.
Repair with full proof (letters as in KKL): let F_x(z) be the product of the functions other than f_0. Cauchy-Schwarz over the support of f_0 (at most N^D points) gives sum_x |E_z F_x(z)|^2 >= delta^2 N^D. The van der Corput inequality for each x (KKL, Lemma 3.3 (ii)), summed over x, gives sum_h mu_H(h) sum_x K^(-1) sum_(z, z+h in [K]) F_x(z) conj F_x(z+h) >= (K/(K+2H)) delta^2 N^D >= delta^2 N^D/2. Dropping the condition z+h in [K] costs at most (2H/K) N^D <= delta^2 N^D/8 if H <= delta^2 K/16, because for each z at most N^D values of x give a non-zero product. So the printed bound delta^2 N^D/16 holds. Only the *size* of the supports is used, so (ii) is harmless; the functions in the paper have support in [L'], so (iii) is harmless; (iv) costs a constant. The remark of the paper at l. 380-383 is exactly this argument for the end-points. Seriousness: none.

**F4. Lemma 3.2 needs integer coefficients** (l. 507-531). Its proof uses that x+P(n+b) has integer coefficients. Sections 2 and 3 do not repeat the assumption P in Z[t]; it is fixed at l. 144. Theorem 1.1 allows integer-valued P in Q[t]; Section 6 reduces this to Z[t] by P_r(m) = P(D(m-1)+r) (l. 2090-2098). So the use is right. The lemma also needs integers x and b; the paper has this. For real x the conclusion would be false: for A(t) = t^2 + theta t, P(n) = n^2 and theta = -2x the sequence A(x+n^2) is n^4 plus a constant, but theta is arbitrary.

**F5. Convention for log** (l. 440-442). In LSS "log" means max(log, e^e). The paper writes 1+log(1/beta). For beta < 1/2 the two differ at most by a constant factor, which goes into C. Harmless.

**F6. The factorization is not just a quotation of Leng, Lemma A.1, and rightly so** (l. 621-663). The printed proof of Lemma A.1 chooses the vectors u_i, v_i by Cramer's rule but does not say why they can be taken in Lie(G_i) when the characters become dependent on G_i. The paper closes this: integer left null vectors have size at most K and pair with n_i to an integer smaller than K/L < 1, hence to 0. I checked this argument by hand and in exact arithmetic with falling rank. It also supplies the missing detail in Lemma A.1 (for N above the usual bound; for smaller N one can round the coordinates of the Taylor coefficients).

**F7. The quotient step can be cited** (l. 706-736). LSS, Lemma 3.10 (v3, p. 14) states what is needed for H/H_(s): an adapted Mal'cev basis of height M^(O(d^(O(1)))) for the quotient by a rational normal subgroup, and the Lipschitz bound for an invariant function if the subgroup is central. The paper's own argument is right but short; this citation would make it easier to check.

**F8. More than needed** (l. 304-306, 416-417). For the cyclic group the order 2M_0-1 is already enough (S5). For Q the conditions Q >= 2^t L' (LSS, Definition 1.1) and Q > 2tVH^d + L' are enough. Harmless.

**Objections that I tried and that fail.** (1) "The bound must depend on the largest coefficient of the Q_i." No: see S12. (2) "theta_x is chosen from an uncountable set." The rows are finitely many integers x, and after S6 no theta_x is left; Proposition 3.1 speaks about all theta at once. (3) "The numerators of gamma are unbounded, so the period or the metric estimate may fail." No: T13 and T14. (4) "After conjugation the coefficients of g_1 are unbounded." Proposition 3.1 has no hypothesis on the size of the coefficients of g. (5) "The intervals I have length N/K only." The factor K^(dk) is absorbed in Lemma 3.2. (6) "The number of cases grows like K^(m^2) in each round." This is again of the form K, and the number of rounds is at most k. (7) "The dimension of G x R grows from round to round." The extra line serves only for one application of Leng's theorem; the induction continues with H/H_(s), of dimension at most m. (8) "C_3 is chosen after the exponents in (2.3) and (2.4), so the choice is circular." The exponents in KKL do not depend on H, so C_3 depends only on d.

## 3. Table of steps

Section 2:

| No. | Lines | Step and what I checked | Result |
|---|---|---|---|
| S1 | 273-281 | U(y) = N^(-1) sum_n psi(n/N) a(y-P(n)) e(theta_(y-P(n)) P(n)) is bounded by a constant, support O(L); the pairing equals sum U f by y = x+P(n). | OK |
| S2 | 281-283 | sum abs(U)^2 >= delta^2 L by Cauchy-Schwarz, since the norm of f is at most L^(1/2). | OK |
| S3 | 283-290 | Expanding one factor gives rows x in J with the same function U in each row; abs(a) <= 1_J. | OK |
| S4 | 291-297 | psi(n/N) = -int psi'(u) 1_(n <= uN) du. The number u is chosen after the sum over x, so one M_0 <= C_1 N serves all rows. | OK |
| S5 | 299-312 | A cube in Z/Lambda with all corners in [M_0] is an integer cube in [M_0]: n and n+h_j in [M_0] give abs(h_j) < M_0, and by induction on the number of ones in omega each corner differs from its representative in [M_0] by at most 2M_0-2 < Lambda. Exact test. | OK |
| S6 | 312 | k = d+1: the alternating sum of P over the cube is 0, so all theta_x disappear. | OK |
| S7 | 312-322 | Hoelder in x: sum_J abs(E w_x)^(2^k) >= c delta^(2^(k+1)) L. The terms for fixed x are powers of U^k norms, so they are >= 0. Only abs(J) <= CL is used. | OK |
| S8 | 324-331 | (n,h) <-> (n,b) is a bijection of the integer points; O(N^k) values of b; for fixed b the conditions 1 <= m_omega n + omega.b <= M_0 give an interval. One b carries c delta^C LN; the trivial bound C L M_1 gives M_1 >= c delta^C N. | OK |
| S9 | 328-337 | m_omega = 1 + sum 2^(j-1) omega_j runs once through 1..2^k. The leading coefficient of Q_i - Q_i' is a_d(m^d - m'^d), not 0 because m, m' > 0 (this is needed for even d); also for Q_0 = 0. | OK |
| S10 | 339-350 | Common translation; all functions live on [L'] and are bounded by 1; correlation >= c delta^C L'. | OK |
| S11 | 352-383 | KKL, Prop. 4.9, with D = 1, T = 1, number of polynomials 2^k, K -> M_1, N -> L', H = M = floor(c delta^(C_3) N) <= M_1. Its constants do not depend on coefficients. The end-point error O(HL'/M_1) is right (F3). | OK |
| S12 | 384-390 | In Prop. 4.9 each non-zero coefficient of h^u in C_j is (abs(u)+1)! times the *leading* coefficient of Q_1 - Q_w, which has degree abs(u)+1. Here every difference has degree d, so abs(u) = d-1. Hence V = 2 d! abs(a_d) 2^(kd). Exact test with random lower coefficients up to 10^12. | OK |
| S13 | 392-409 | KKL, Thm. 1.10, with degree d-1 in r variables; r >= d-1 because C_j is not 0, multilinear and homogeneous of degree d-1. H exceeds each fixed power of 1/delta for large N; V H^(d-1) H <= L' for small c. One non-zero coefficient is kept by Lemma 3.5 (v). This is (2.4). | OK |
| S14 | 410-412 | More copies of [+-H^d] by Lemma 3.5 (iii): abs([L']-[+-H^d]) <= L'+2H^d <= 3L'. | OK |
| S15 | 415-424 | Q > 4tVH^d+2L' excludes wrap-around. The density of b(r-r') has Fourier coefficients abs(E_r e(b r xi/Q))^2 >= 0 with sum Q/(2H^d+1) = O(delta^(-C)), since b[+-H^d] is injective mod Q. Exact test. | OK |
| S16 | 424-434 | e(xi h/Q) = e(xi(x+h)/Q) e(-xi x/Q): origin and one axial vertex. Gowers-Cauchy-Schwarz; U^t is invariant under characters for t >= 2. | OK |
| S17 | 435-443 | LSS, Def. 1.1, with order Q >= 2^t L'. The interval norm is the cyclic norm divided by a number <= 1, so it is not smaller. Thm. 1.2 with s = t-1; t takes boundedly many values. | OK |
| S18 | 443-458 | Undo translation and conjugation; expand U again. The row averages are bounded by CK and there are O(L) rows, so at least L/K active rows have average >= 1/K. Prefix per row; abs(I_x) >= N/K because sup abs(N(t)) <= K. | OK |
| S19 | 755-759 | At most K' arcs cover theta_x for L/K rows; one arc contains L/(KK') of them. | OK |

Section 3:

| No. | Lines | Step and what I checked | Result |
|---|---|---|---|
| T1 | 465-505 | The conventions agree with Leng, Section 2, and LSS, Definitions 3.1-3.5. | OK |
| T2 | 507-531 | Lemma 3.2: with Q(n) = x+P(n+b) one has abs([n^j]Q^i) <= C N^(di-j). (dk)! turns binomials into powers; the top coefficient is (dk)! a'\_k a_d^k; subtract an integer multiple of Q^k; go down. D = (dk)! abs(a_d)^(k(k+1)/2) works at all stages and does not depend on x, b, I. Exact test. | OK |
| T3 | 535-553 | g(0) = 1 once on the line of t; Fourier series on the central torus with a fixed list of at most K frequencies xi. | OK |
| T4 | 554-567 | Step 1: N(t) = c e(B(t)). Leng's theorem on R/Z: the common kernel must be trivial, so some l != 0, abs(l) <= K. Lemma 3.2 gives norm of D l([t]B+theta) <= K/L. The centres depend on B only. | OK |
| T5 | 569-584 | Filtration G_(ceil(j/d)) x (R for j <= d): ceil(a)+ceil(b) >= ceil(a+b); level 0 = level 1; degree kd. binom(x+P(n),i) is an integer combination of binom(n,j), j <= di. The last lower central group is G_(s) x {0}. Exact test. | OK |
| T6 | 586-599 | Hypotheses of Leng, Thm. 4: see Section 4. The short alternative abs(I) <= K^(C m^C) = N^(o(1)) contradicts abs(I) >= N/K. | OK |
| T7 | 599-609 | (3.2) from Lemma 3.2 for A = eta_j(g(t)) + l_j theta t. If l_j != 0: D abs(l_j) arcs with centres (a - D[t](eta_j o g))/(D l_j). At most (2K+1)^(m+1) characters. x and I do not enter. | OK |
| T8 | 611-619 | All l_j = 0: the common kernel in G x R is H x R. The s-fold commutators of H generate H_(s), and xi is a homomorphism on G_(s), so xi(H_(s)) = 0. H contains [G,G], so it is normal; it is connected as a kernel of real characters. | OK |
| T9 | 625-639 | log g(t) = sum binom(t,i) z_i with z_i in Lie(G_i), and conversely (weights in the BCH formula; removal of Taylor factors). | OK |
| T10 | 641-662 | A_i z_i = n_i + r_i; null vectors give integers below K/L < 1, so n_i and r_i lie in the image of A_i; a minor gives b_i with denominator <= K and abs(e_i) <= K L^(-i). Exact test with falling rank. | OK |
| T11 | 664-669 | eta_j(g_1(t)) = 0; the Taylor coefficients of g_1 lie in H cap G_i (evaluate at 1, 2, ...). Fixed by the tuple and g only. | OK |
| T12 | 669-673 | For abs(t) <= C_5 L: coordinates of epsilon at most K, one step moves it by at most K/L. | OK |
| T13 | 673-682 | The coordinates of gamma(t)^(-1) gamma(t+u) are polynomials in t, u with a common denominator q <= K, and each monomial contains u. So q is a period, for any size of the numerators (compare Leng, Lemma B.14). Exact test, q up to 4356. | OK |
| T14 | 684-704 | d is right invariant, so abs(F(epsilon(t)z Gamma) - F(epsilon_j z Gamma)) <= K d(epsilon(t), epsilon_j) for *every* z. F_(j,a) is well defined on H/Gamma_H and invariant under H_(s), since H_(s) lies in the central group G_(s) and xi kills it. | OK |
| T15 | 706-723 | Heights K^(m^(O(1))) for H, H cap G_i, H_(s) and the quotient; the projection is linear in exponential coordinates; Leng, Lemmas B.10-B.12 (or F7). | OK |
| T16 | 725-736 | Lipschitz bounds by lifting small increments; large increments by the supremum. | OK |
| T17 | 738-752 | The preimage of a piece is a union of O_d(1) intervals. The residue condition is a sum of q characters e(vP(n)/q), so theta moves to theta+v/q. The lists of xi, tuples, pieces, residues and shifts are fixed before x, I, theta. At most s rounds. | OK |

## 4. Cited theorems: hypotheses and where I read them

I read the TeX sources from arXiv and took the numbers from the PDF files.

1. **KKL** = N. Kravitz, B. Kuca, J. Leng, "Quantitative concatenation for polynomial box norms", arXiv:2407.08636v3 (21 January 2026, 62 pages, "To appear in Advances in Mathematics").
 - *Proposition 4.9* (p. 33): H, M <= T delta^(-T) K; essentially distinct polynomials in Z^D[z] of degree <= d, no bound on the coefficients; r, s = O_(d,l)(1), C = O_(d,l,D,T)(1); conclusion as in S12. Satisfied: S9-S11.
 - *Theorem 1.10* (p. 7): d <= r; C^(-1) delta^(-C) <= H <= M; H^d M V <= N; multilinear c_j of degree <= d with coefficients <= V; f bounded by 1 on [N]^D. t = O_(r,s)(1), C = O_(r,s,D)(1), no dependence on V. Satisfied: S13.
 - *Lemma 3.5* (p. 17): (iii) if abs(supp(B-E)) <= C abs(B), one may add the direction set E, delta -> delta^2/C; (v) one may drop summands of a direction set. *Definition 4.5* and consequence (iv) (p. 28): leading coefficients of the differences. All used as stated.
2. **LSS** = J. Leng, A. Sah, M. Sawhney, arXiv:2402.17994v3 (10 August 2024, 100 pages). *Definition 1.1*: order >= 2^s N for the U^s norm, division by the norm of 1_[N]. *Theorem 1.2*: delta in (0,1/2), f bounded by 1 on [N], norm U^(s+1)[N] >= delta; conclusion: nilmanifold of degree s, dimension <= (log 1/delta)^(O_s(1)), complexity, Lipschitz norm and inverse correlation <= exp((log 1/delta)^(O_s(1))). (The printed theorem does not say what g is; from the text it is a polynomial sequence for the degree filtration.) Satisfied: S17. Also read: Definitions 3.1-3.5 (the Lipschitz norm includes the supremum), Lemma 3.10.
3. **Leng**, "Efficient equidistribution of nilsequences", arXiv:2312.10772v5 (12 August 2024, 57 pages). *Theorem 4* (p. 5): delta in (0,1/10); filtration of degree k; G of step s; F M-Lipschitz with a non-zero G_(s)-frequency xi, abs(xi) <= M/delta; complexity M, dimension d; abs(E F(g(n)Gamma)) >= delta. Conclusion: N <= (M/delta)^(O(d^(O(1)))), or 0 < r <= dim(G/[G,G]) horizontal characters of this size with C^infinity[N] norms of this size such that xi kills all s-fold commutators of their common kernel. Satisfied in T4 (s = 1, circle, degree kd) and T6 (G x R, degree kd, dimension m+1, xi != 0 on G_(s) x {0}, F(z)e(v) is CK-Lipschitz). No hypothesis on g(0) or on the size of g. Also read: Lemmas 2.1, A.1, A.6 and Appendix B.
4. For my second derivation: B. Green, T. Tao, "The quantitative behaviour of polynomial orbits on nilmanifolds", arXiv:0709.3562v6 (14 August 2015; Ann. of Math. 175 (2012)), Theorem 2.9 and Proposition 4.3. The erratum arXiv:1311.6170 concerns the multiparameter Theorem 8.6, which I do not use; it says that Theorem 2.9 is not affected.

## 5. Tests and second derivation

Programs and outputs are in `programs/A`. "Exact" means integer or rational arithmetic. Numerical results are evidence, not proof.

- `test_section2.py`, `test_cube_order.py` (exact): no wrap-around of cubes, and 2M_0-1 is the smallest order that is always enough; alternating sums of P vanish (d = 1, 2, 3); slopes 1..2^k for k <= 7; the van der Corput operation of KKL on families with random lower coefficients up to 10^12 (d = 2, 3, 4): 63,155 leading coefficients, all as in consequence (iv) of Definition 4.5; a control family with equal leading coefficients shows lower coefficients, as it should; density at 0 and Fourier sum in S15; the bound box/Q <= (Q/(2H+1))^t times the 2^t-th power of the U^t norm.
- `test_section3.py` (exact): the constant D of Lemma 3.2 (d = 2, 3 with k <= 3, d = 4 with k <= 2), also with errors; Taylor coefficients of g(x+P(n)) in G_(ceil(j/d)) for unipotent 4x4 matrices; the factorization g = epsilon g_1 gamma with numerators near 10^9 and falling rank, and 40 random tuples: all identities and periods exact.
- `heisenberg_squares.py` (phases in exact 64-bit fixed-point arithmetic modulo 1, sums in floating point, N = 512, 1024, 2048): the number of 1/L-arcs with a large average, in the union over 10 values of x and 3 intervals, does not grow with N (up to small fluctuations) in any of the 8 examples (threshold 0.4: 22/21/18 for the sequence of item 4 below, 77/81/80 with an additional smooth factor epsilon; 0 even at threshold 0.25 for the two generic Heisenberg sequences).
- `test_real_x.py` (exact): the example for real x in F4. `heisenberg_exact.py`, `test_second_derivation.py`: the formulas of the second derivation.

**Second derivation for P(n) = n^2** ([SECOND-DERIVATION-A.md](SECOND-DERIVATION-A.md), full proofs):

1. *The bound (2.4) without PET.* Three van der Corput steps with weights leave, for fixed h in Z^3, the shifts 2n(omega.h) + (omega.h)^2. They are linear in n, and theta_x is gone. A linear lemma with explicit constants gives a large average over h in [+-H]^3 of box norms in the directions 2(omega.h)[+-H]. KKL, Theorem 1.10, with (d, r, s) = (1, 3, 7) and V = 2, then gives (2.4) with all b_i = 2. No Q_i, no slopes and no lower coefficients occur.
2. *Main step of Proposition 3.1 for step 1.* If abs(E_I e(B(x+n^2)+theta n^2)) >= 1/K, then the distance of q([t]B+theta) to the integers is at most C K^C/L for some q <= C K^C. So at most C K^C arcs suffice, with centres -[t]B + a/q, for all x and I. The bounds are polynomial in K.
3. *Every step, fixed dimension m.* Induction on the dimension with the Green-Tao theorem in place of Leng's theorem. The factor e(v) makes the integral of F(z)e(v) zero, so a non-zero character (eta, l) exists; l != 0 gives arcs, l = 0 gives a splitting along ker eta. This proves Proposition 3.1 for squares with constants that depend on m in an uncontrolled way, and it confirms the structure of the argument. For growing m one needs Leng's theorem, as in the paper.
4. *Heisenberg example (step 2).* For g(t) = (alpha t, alpha t, alpha^2 t^2/2 + lambda t) and a theta function F, N(t) = sum_j c_j e((lambda+(j+1/2)alpha)t) with abs(c_j) = 2^(-1/4) exp(-pi(j+1/2)^2/2). So large averages occur only for theta near -lambda-(j+1/2)alpha+a/q, with centres independent of x and I. At N = 4096, for 5 values of x and 3 intervals, the averages at the predicted centres with j = 0, -1 agree with the prediction within 6 per cent.

## 6. What I did not check

- I did not prove the imported theorems again. For KKL I read the proofs in Sections 3, 4 and 6-9 and found only slips that do not matter here: F1, F3, and three more. In the proof of Lemma 4.4 one display has alpha_j - alpha_1 for alpha_j - alpha_l; Lemma 6.1 has the exponent 2^(2s+1) in the statement and 2^(2s+2) in the proof; Lemma 7.8 needs eta H >= 1, which holds in its application. For LSS, Theorem 1.2, and Leng, Theorem 4, I read the statements, the definitions and the auxiliary lemmas used here, but not the main proofs.
- I did not see the journal version of KKL (Adv. Math. 489 (2026), 110820), so I cannot confirm "p. 79".
- Sections 4 and 5 are not my part. In Section 6 I read only the use of Proposition 2.1 (l. 1876-1881: delta = (log N)^(-A), B = A, a supported on S; this is allowed) and the reduction to Z[t].
- The numerical experiments with nilsequences cover only squares, step at most 2 and N <= 4096. The growth of the bounds with m was checked by hand, not by computer.
