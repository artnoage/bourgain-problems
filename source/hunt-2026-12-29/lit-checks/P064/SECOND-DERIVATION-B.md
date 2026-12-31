# P064: second derivation of Proposition 4.1 (both families), by a different route (reader B)

*Written by an AI agent (Grok Bot using Grok Build), 31 December 2026, as a part of [report B](reader-B.md). No human has checked it. sha256 of the original: 93e7f6281cde7a603cadbfe9d129d5134534954e627f9e09312f83106759255d.*

Purpose: an independent check of the central estimate (4.2) of hexagon:2612.12324v1. The route below does not use
Sections 4.5 and 4.6 of the paper (no second removal, no parameters D, S, u, nu, kappa, theta). It uses only

- (4.4) of the paper (Schur test plus Lemma 4.2), which I checked separately,
- the elementary inequality (4.5) (almost orthogonality of exponentials over an interval),
- the second and first counts in (4.6).

The result is stronger than needed: exponent 1/30 instead of 10^{-8}, and intervals of length about R^{2.14} instead of
R^{3.001}. (The exponent is of no importance; it only shows that the paper's tiny exponents are not at the edge.)

## Statement

Notation of Section 4: R >= 2 real, S = S_R, Gamma the weights of family (i) or (ii),
U_lambda v(x) = sum over xi in lambda+S of v_xi Gamma(xi-lambda) e(xi x), U_* v = sup over lambda in Q/Z of |U_lambda v|,
||F||\_{2,J}^2 = mean over J of |F|^2. "A << B" means A <= C_eps R^eps B for every eps > 0, where C_eps depends only on
eps, d and the exceptional set of primes.

**Theorem B.** If J is an interval of at least 4 R^{2+2/15} integers, then ||U_* v||\_{2,J} << R^{-1/30} ||v||\_2.

Since H_R >= 4 R^{2+2/15} for R >= 5, this contains Proposition 4.1 (for R < 5 use the triangle inequality).

For x in Q/Z write x = sum_p x_p with x_p of p-power order, q(x) for the order, v_p(x) for the exponent of p in q(x).
Gamma(eta) = prod_p gamma_p(eta_p) with gamma_p(0) = 1, and |gamma_p(zeta)| <= c_p p^{-r/2} if zeta has order p^r;
c_p <= C_d outside a fixed finite set of primes, so prod_{p|n} c_p << 1 for n <= R^{O(1)}. In family (ii), gamma_p(a/p^r)
depends only on r and on a mod p if p is odd, and only on r and on a mod 2^{min(r,3)} if p = 2 (Gauss sums, Section 4.3).

## Step 1. Translates that carry little mass

**Lemma 1.** Let 0 < b <= 1, |J| >= R^{2+b}, ||v|| <= 1, and let L be a set of lambda with
sum_{xi in lambda+S} |v_xi|^2 <= R^{-b} for every lambda in L. Then || sup_{lambda in L} |U_lambda v| ||\_{2,J} << R^{-b/4}.

Proof. Expand |U_lambda v(x)|^2 as a sum over pairs (xi,xi') in (lambda+S)^2, with coefficient of modulus
<< R^{-1} |v_xi v_xi'| and frequency xi - xi'. Put Q0 = R^{1+b/2} <= 4R^2.
(a) Pairs with q(xi-xi') <= Q0: by |v v'| <= (|v|^2+|v'|^2)/2 and the first count of (4.6) their total is, for every x,
<< R^{-1} Q0 R^{-b} = R^{-b/2}.
(b) For V = 2^i Q0 < 4R^2 let W_{lambda,V} be the sum over the pairs with V < q(xi-xi') <= 2V. Distinct differences of
order at most 2V are at distance at least 1/(4V^2), and by the second count of (4.6) one difference delta comes from
<< R^2/q(delta) pairs of (lambda+S)^2. So an arc of length 1/|J| contains the differences of at most
N_V << (R^2/V)(1+V^2/|J|) pairs. By (4.5) and Cauchy-Schwarz in each arc,
||W_{lambda,V}||\_{2,J}^2 << R^{-2} N_V sum_{pairs} |v_xi|^2 |v_xi'|^2.
Sum over all lambda in Q/Z: a fixed pair (xi,xi') with q(xi-xi') > V lies in (lambda+S)^2 for << R^2/V values of lambda,
again by the second count. Hence
sum_lambda ||W_{lambda,V}||\_{2,J}^2 << R^{-2} (R^2/V)^2 (1+V^2/|J|) = R^2/V^2 + R^2/|J| <= 2 R^{-b}.
So || sup_lambda |W_{lambda,V}| ||\_{L^1(J)} << R^{-b/2}. There are << 1 values of V.
(a) and (b) give || sup_L |U_lambda v|^2 ||\_{L^1(J)} << R^{-b/2}. QED

## Step 2. Selection

Let ||v|| = 1. As long as some translate lambda_i + S carries squared mass > R^{-b} of the part of v that is still present,
take that part away; call it v^(i). The v^(i) have disjoint supports, so there are k < R^b of them, and the rest w
satisfies the hypothesis of Lemma 1 for all lambda. Shifting v^(i) by lambda_i multiplies U by a unimodular factor and
relabels lambda. If kappa_R denotes the supremum of ||U_* z||\_{2,J} over ||z|| <= 1 with supp z in S, then
||U_* v||\_{2,J} << R^{-b/4} + kappa_R sum_i ||v^(i)|| <= R^{-b/4} + kappa_R R^{b/2}   (Cauchy-Schwarz in i).

## Step 3. Input on one translate

**Lemma 2.** If |J| >= 4R^2 then kappa_R << R^{-1/10}.

With b = 2/15 Steps 1-3 give the exponents -1/30 and 1/15 - 1/10 = -1/30. This proves Theorem B.

Proof of Lemma 2. Let supp z be in S and ||z|| <= 1. Only lambda in S - S matter, so q(lambda) <= 4R^2 (and in family (i)
q(lambda) is squarefree with allowed primes).

*3.1 Structure of a pair.* Let xi, xi-lambda in S and alpha = v_p(xi), beta = v_p(lambda), rho = v_p(xi-lambda). If alpha
differs from beta then rho = max(alpha,beta); if alpha = beta then rho <= alpha. Put

  A = prod_{alpha>beta} p^alpha,  A0 = prod_{alpha>beta} p^beta,  B0 = prod_{alpha<beta} p^alpha,
  B1 = prod_{alpha<beta} p^beta,  E = prod_{alpha=beta} p^alpha,  h = prod_{alpha=beta} p^rho  (so h | E).

Then q(xi) = A B0 E, q(lambda) = A0 B1 E, q(xi-lambda) = A B1 h (coprime factors in each product). With
xi_E = sum_{p|E} xi_p the difference xi_E - lambda_E has order exactly h, so mu := h xi_E = h lambda_E.
In family (ii) add a class k at the prime 2: if 2 | A0, k = (min(alpha-beta,3), numerator of lambda_2 mod 4); if 2 | B0,
k = numerator of xi_2 mod 4; there are at most 9 classes. Call s = (A0,B0,E,h,mu,k) the structure of the pair.
In family (i) always A0 = B0 = 1 and there is no k.
For given xi there are << 1 possible structures: A0,B0,E,h divide q(xi) and mu = h xi_E. For given lambda there are also
<< 1: A0,B0,E,h divide q(lambda) and mu = h lambda_E.

*3.2 Separation.* Fix s. Let X_s be the set of xi in S such that B0 and E are coprime unitary divisors of q(xi),
A := q(xi)/(B0 E) is divisible by p^{v_p(A0)+1} for every p | A0, h xi_E = mu, and the part of k that concerns xi holds.
Let lambda admit the structure s and B1 = q(lambda)/(A0 E). Then the xi in S with xi-lambda in S and structure s are
exactly the xi in X_s with
  (A,B1) = 1,   R <= A B1 h < 2R,   v_p(xi_p-lambda_p) = v_p(h) for all p | E,
and for them Gamma(xi-lambda) = M(lambda) L(xi) g(xi), where
- M(lambda) = prod_{p|B1} gamma_p(xi_p-lambda_p) depends only on lambda and s, and |M| << B1^{-1/2}. Reason: for odd p in
  family (ii) the numerator of xi_p-lambda_p over p^beta is congruent mod p to that of -lambda_p because alpha < beta;
  for p = 2 the numerator mod 8 is determined by lambda_2, beta-alpha and the numerator of xi_2 mod 4; in family (i)
  xi_p = 0.
- L(xi) = prod_{p|A} gamma_p(xi_p-lambda_p) depends only on xi and s, for the same reasons with the roles exchanged, and
  |L| << A^{-1/2}.
- g(xi) = prod_{p|E} gamma_p(xi_p-lambda_p) depends on xi_E and lambda_E.
Write the condition (A,B1) = 1 as sum of mu(t) over t | rad(B1), t | A (<< 1 terms), and the size condition as A in I with
the interval I = [R/(B1 h), 2R/(B1 h)). Hence sup_lambda |U_lambda z(x)| << sup_s Y_s(x), where Y_s(x) is the supremum of

  B1^{-1/2} | sum_{xi in X_s, t | A, A in I} z_xi L(xi) g_nu(xi) e(xi x) |

over positive integers t, intervals I, elements nu (in place of lambda_E) with q(nu) | E and h nu = mu, and B1 > B0 E/(2h);
here g_nu(xi) = prod_{p|E} gamma_p(xi_p-nu_p) 1[v_p(xi_p-nu_p) = v_p(h)]. The lower bound for B1 follows from
A B1 h >= R and A B0 E < 2R. Let Z_s be the restriction of z to X_s. By 3.1, sum_s ||Z_s||^2 << 1, so it is enough to show
||Y_s||\_{2,J} << R^{-1/10} ||Z_s||. Put A* = R/(B0 E); on X_s we have A* <= A < 2A*, so A* > 1/2.

*3.3 First bound (good for small h).* There are h admissible nu (a coset of G_h). For fixed nu and t split I into at most
two dyadic blocks of integers at each of << 1 levels, and dominate the supremum over the blocks of one level by the square
sum. Elements of S are separated by 1/(4R^2) >= 1/|J|, so (4.5) bounds each block by its coefficient energy. Then take the
square sum over t (each xi occurs for at most tau(A) values of t) and over nu, using
sum_nu |g_nu(xi)|^2 <= prod_{p|E} sum_{zeta of order p^{v_p(h)}} |gamma_p(zeta)|^2 <= prod c_p^2 << 1. Result:
||Y_s||\_{2,J}^2 << (2h/(B0 E)) (A*)^{-1} ||Z_s||^2 = (2h/R) ||Z_s||^2.

*3.4 Second bound (good for large h).* Fix nu_0 with h nu_0 = mu and write xi_E = nu_0 + j/h, nu = nu_0 + l/h with
j,l in Z/hZ. Then g_nu(xi) = h^{-1/2} m_l(j) with a multiplier m_l of the kind allowed in (4.4): in family (i)
m_l(j) = prod_{p|h} W_p((h/p)^{-1}(j-l)) (W_p(0) = 0 encodes that the order is exactly h); in family (ii) an odd p with
p^rho || h contributes the indicator of p not dividing j-l (rho even) or a unimodular constant times chi_p(j-l) (rho odd),
and 2 contributes a function of j-l of modulus <= sqrt 2 and period dividing (8,h); primes p | E not dividing h contribute 1.
Group the xi in X_s by r = (xi_A, xi_{B0}); L, t | A and A in I depend only on r (and s), so the supremum over t and I is
at most the sum over r of |L(r)| times sup_l | sum_j Z_{r,j} m_l(j) e(jx/h) | h^{-1/2}. By (4.4) and periodicity
(h <= |J|) the L^2(J)-norm of the last supremum is << h^{1/4} ||Z_{r,.}||. The number of r is at most
B0 sum_{A < 2A*} A <= 4 B0 (A*)^2. Cauchy-Schwarz over r gives
||Y_s||\_{2,J} << (h/(B0 E))^{1/2} (A*)^{-1/2} (B0 (A*)^2)^{1/2} h^{-1/4} ||Z_s||
             = h^{1/4} R^{1/2} B0^{-1/2} E^{-1} ||Z_s|| <= R^{1/2} h^{-3/4} ||Z_s||   (E >= h).

*3.5 End.* min(P,Q) <= P^{3/5} Q^{2/5} with P = (h/R)^{1/2}, Q = R^{1/2} h^{-3/4} gives
h^{3/10-3/10} R^{-3/10+1/5} = R^{-1/10}. QED

## Remarks

1. Lemma 2 treats all lambda at once. The paper instead first restricts to orders q(lambda) between R^{1-tau_0} and
   R^{1+tau_0} and removes heavy intersections a second time. Both are correct; the factorisation Gamma = M L g is the same
   idea as in the case h < R^theta of Section 4.6, the second bound is the idea of the case h >= R^theta.
2. The identity of 3.2 was tested with random z, lambda (program `programs/B/t10_second.py`; squares R = 12, 16, 18, 24 with the
   prime 2, cubics R = 15, 21, 30): agreement to 1e-15; the bound B1 h/(B0 E) > 1/2 was never violated.
3. For squares and prime denominators only, the same argument is very short. Let the input be supported on S.
   - The translate lambda = l/p (l not 0) only sees the frequencies a/p with the same p. By (4.4) for the modulus p
     (Kloosterman/Weil) and a square sum over p these lambda cost C R^{-1/4}.
   - A translate lambda of order p p' with two different primes sees at most two frequencies and costs C R^{-1/2}.
   - The translate lambda = 0 sees all of S and costs C R^{-1/2} by separation, see (4.8).
   So kappa_R <= C R^{-1/4} in this case.
4. The multipliers m_l used in 3.4 are of the form allowed in (4.4): in family (i) c_p = (h/p)^{-1} and a_p = -(h/p)^{-1} l.
