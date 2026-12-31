# P064: second derivation for the squares, P(n) = n^2 (reader A)

*Written by an AI agent (Grok Bot using Grok Build), 31 December 2026, as a part of [report A](reader-A.md). No human has checked it. sha256 of the original: 8a8fcea0f3448cbe63ad1636d00ad8b8631498eea7a209775e3372b137453422.*

Purpose: to reach the main statements of Sections 2 and 3 of hexagon:2612.12324v1 on another road, for P(n) = n^2, L = N^2.
C, c denote constants that depend only on k (degree of the nilsequence) and on the fixed range constants C_1, C_4.
e(t) = exp(2 pi i t), ||.|| = distance to the nearest integer. Exact tests of the formulas: `programs/A/test_second_derivation.py`, `programs/A/heisenberg_exact.py`.

Contents. Part 1: the box norm bound (2.4) for squares without PET. Part 2: the main step of Proposition 3.1 for step 1, with polynomial bounds.
Part 3: Proposition 3.1 for every step in a fixed dimension, with the Green-Tao theorem in place of Leng's theorem. Part 4: an explicit Heisenberg example.

## Part 1. The bound (2.4) for squares without PET

**Setting.** U is bounded by 1 with support in an interval of L' integers, L' ~ N^2; J is a set of at most L' integers; theta_x is arbitrary for x in J; M <= C_1 N; and

    sum_(x in J) | sum_(n=1..M) e(theta_x n^2) conj U(x+n^2) |  >=  eps L' N.      (1)

This is the inequality of the paper after its line 297 (with eps ~ delta^2).

**Claim.** For H = floor(c eps^C N) one has the average of box norms

    E_(h in [+-H]^3) ||U||^(2^7)_(2(omega.h)[+-H], omega in {0,1}^3 \ 0)  >=  c eps^C L'.      (2)

The directions c_omega(h) = 2(omega_1 h_1 + omega_2 h_2 + omega_3 h_3) are multilinear of degree d' = 1 in r = 3 variables with coefficients at most V = 2.
So KKL, Theorem 1.10, with (d, r, s, D) = (1, 3, 7, 1) and M = H applies as soon as H >= C eps^(-C) and 2 H^2 <= L'. It gives, after keeping one non-zero direction in each
sum (KKL, Lemma 3.5 (v)), ||U||^(2^(7t))\_(2[+-H^2], ..., 2[+-H^2]) >= c eps^C L'. This is (2.4) with all b_i = 2.
No polynomial Q_i, no slope m_omega and no lower coefficient appears.

**Proof.** Put mu(k) = (H-|k|)\_+ / H^2 (the law of r - r' for r, r' uniform in [H]).

*Step A (van der Corput three times).* For w supported on [M] and H <= M,
|sum w|^2 <= (M+H) sum_k mu(k) sum_n w(n) conj w(n+k). Since sum mu = 1, Cauchy-Schwarz in k and the same inequality for the function n -> w(n) conj w(n+k), which is again supported on [M], give after two more rounds

    |sum w|^8 <= (M+H)^7 sum_(h in Z^3) mu(h_1)mu(h_2)mu(h_3) sum_n prod_omega C^|omega| w(n+omega.h).      (3)

*Step B (the free frequencies disappear).* Put w_x(n) = 1_\[M](n) e(theta_x n^2) conj U(x+n^2). Hoelder over x in J, |J| <= L', and (3) give
(eps L' N)^8 <= L'^7 (2 C_1 N)^7 sum_x sum_h mu(h) sum_n prod_omega C^|omega| w_x(n+omega.h).
The alternating sum of (n+omega.h)^2 over the 3-cube is zero, so theta_x disappears. For each x the double sum over h and n is >= 0: for fixed h_1, h_2 the sum over h_3 equals sum_n |E_(r in [H]) (Delta_(h_1) Delta_(h_2) w_x)(n+r)|^2.
Hence we may add all other integers x (take theta_x = 0 there). After the substitution x -> x - n^2,

    sum_h mu(h) T_h >= c eps^8 L' N,   T_h = sum_(n in I_h) sum_(x in Z) prod_omega C^(|omega|+1) U(x + 2n(omega.h) + (omega.h)^2),      (4)

where I_h = {n : n+omega.h in [M] for all omega} is an interval of length at most M. The identity behind (4) was tested with random U and random theta_x: agreement to 1e-13.
So for squares the family is *linear* in n after three differences, with the slopes 2(omega.h). This is why PET is not needed for d = 2.

*Step C (linear lemma, no condition on the slopes).* Let f_0, ..., f_l be bounded by 1 with supports of size at most L', let I be an interval of length at most M', let H' <= M', let alpha_1, ..., alpha_l be integers (equal ones allowed) and T = |sum_x sum_(n in I) f_0(x) prod_j f_j(x + alpha_j n)|. Then

    T^(2^l) <= (2 L' M')^(2^l - 1) ( M' B + l H' L' ),   B = sum_k prod_i mu'(k_i) sum_x Delta_(-alpha_1 k_1) ... Delta_(-alpha_l k_l) f_0(x) = ||f_0||^(2^l)_(alpha_1 [H'], ..., alpha_l [H']) >= 0,

where Delta_h u(x) = u(x) conj u(x+h). Proof: substitute x -> x - alpha_l n, use Cauchy-Schwarz over the support of f_l (at most L' points) and van der Corput in n. After the substitution back, the new f_0 is Delta_(-alpha_l k) f_0, the new f_j is Delta_((alpha_j - alpha_l) k) f_j for j < l, the slopes alpha_1, ..., alpha_(l-1) are unchanged, all functions are still bounded by 1 with supports of size at most L', and I is replaced by I cap (I - k). After l rounds only f_0 is left, with the factor |I_k|, and | |I_k| - |I| | <= sum |k_i| <= l H'. Since B >= 0 the factor |I| may be replaced by M'. (Tested in 120 random and structured cases; the largest ratio left side / right side was 0.05.)

*Step D.* Apply Step C to T_h with f_0 = conj U, l = 7, M' = C_1 N. By (4) and Hoelder in h, sum_h mu(h) T_h^(128) >= (c eps^8 L' N)^(128), so
sum_h mu(h) B_h + 7 H' L'/M' >= c eps^(1024) L'. For H' <= c' eps^(1024) N the second term is at most half of the right side. Since prod mu(h_i) <= H^(-3) <= 27 (2H+1)^(-3) on [+-H]^3 and B_h >= 0, claim (2) follows; [H'] with H' = 2H''+1 is a translate of [+-H''], and box norms do not change when a direction set is translated. QED

*What this confirms.* (i) One bounded function U common to all rows is enough, and only |J| <= L' is used. (ii) The free choice theta_x costs nothing. (iii) The scale H ~ eps^C N and the scale H^2 in (2.4) are right, and V is an absolute constant. What is still imported is the concatenation theorem of KKL (for linear forms only) and the inverse theorem.

## Part 2. The main step of Proposition 3.1 in step 1

**Claim.** Let B(t) = sum_(i<=k) b_i t^i be a real polynomial, K >= 2, and let N >= K_1 := C K^C. If

    | E_(n in I) e(B(x+n^2) + theta n^2) | >= 1/K      (5)

for some integer |x| <= C_4 L and some interval I in [-C_4 N, C_4 N] with |I| >= N/K, then ||q (b_1 + theta)|| <= K_1/L for some integer 1 <= q <= K_1.
So all these theta lie in at most K_1^2 arcs of length at most 2K_1/L with the centres -b_1 + a/q, and these centres do not depend on x and I.

**Proof.** Let p(n) = B(x+n^2) + theta n^2. Its coefficients vanish in odd degree, and for i >= 1

    [n^(2i)] p = beta_i = sum_(l>=i) binom(l,i) x^(l-i) b_l + 1_(i=1) theta.      (6)

Write I = b + [M] with M >= N/K. By Weyl's inequality in the form of Green-Tao, Annals 175 (2012), Proposition 4.3 (arXiv:0709.3562v6), used with threshold c/K and the test function v -> e(v) of mean zero, there is an integer 1 <= k_0 <= C K^C with ||k_0 p(b+.)||\_(C^infinity[M]) <= C K^C.
Put q = (2k)! k_0. The products (2k)! binom(n,j) have integer coefficients, so ||q [n^j] p(b+.)|| <= C K^C M^(-j) for j >= 1. Re-expanding from b to 0 uses the integer multipliers binom(j,i)(-b)^(j-i) of size at most C N^(j-i); hence ||q [n^i] p|| <= C K^C N^(-i) for i >= 1, because M >= N/K. For even degrees this is

    ||q beta_i|| <= K_2 L^(-i)    (1 <= i <= k).      (7)

Now go down from i = k to i = 1. In (6) the multipliers binom(l,i) x^(l-i) are *integers* of size at most C L^(l-i). So, if ||q b_l|| <= K_3 L^(-l) for all l > i, then

    ||q (b_i + 1_(i=1) theta)|| <= K_2 L^(-i) + sum_(l>i) C L^(l-i) K_3 L^(-l) <= K_3' L^(-i).

For i = 1 this is the claim. (In (6) with l >= 2 no theta occurs, so the induction is not circular.) QED

*Remarks.* (i) The proof uses that x is an integer. For real x the claim would be false: take B(t) = t^2 and theta = -2x; then B(x+n^2) + theta n^2 = n^4 + x^2, so the mean has modulus 1, and these theta would fill the circle (exact check: `programs/A/test_real_x.py`). The paper says "integer |x| <= C_4 L", so this is fine. (ii) The multiplier (2k)! is the D of Lemma 3.2 for a_d = 1. (iii) The bounds are powers of K. (iv) The descent was tested in exact rational arithmetic (1018 coefficients, no violation of the constants that the induction gives).

## Part 3. Every step, fixed dimension m, by induction on the dimension

**Claim.** Under the hypotheses of Proposition 3.1, for P(n) = n^2 and for N >= K^(C(m,k)), the frequencies lie in at most K^(C(m,k)) arcs of length at most K^(C(m,k))/L, the same for all x and I.

This is weaker than Proposition 3.1 only in the dependence on m. It uses Green-Tao, Theorem 2.9 (one-parameter quantitative Leibman theorem, constants depend on m and k) in place of Leng's theorem, and it goes down one *dimension* at a time.

**Proof.** m = 0 is Part 2 with B = 0. Let m >= 1. We may assume g(0) = 1 (Leng, Lemma 2.1, on the original line; it changes F and g only). Let (5') be the hypothesis (3.1) of the paper for theta, x, I = b+[M].
Consider G' = G x R, Gamma' = Gamma x Z, the filtration G'\_j = G_(ceil(j/2)) x R for j <= 2 and G_(ceil(j/2)) x {0} for j > 2, the polynomial sequence g'(n) = (g(x+(b+n)^2), theta (b+n)^2) and F'(z,v) = F(z) e(v).
The integral of F' is 0 because of the factor e(v). So (5') shows that (g'(n)Gamma')\_(n in [M]) is not c K^(-2)-equidistributed. Theorem 2.9 gives a non-zero horizontal character (eta, l) of size at most K^C such that (eta, l)(g'(n)) has C^infinity[M] norm at most K^C. This sequence is A(x+(b+n)^2) up to a constant, where

    A(t) = eta(g(t)) + l theta t,   deg A <= k.

The argument (6)-(7) with q = D = (2k)! gives || D [t^i] A || <= K' L^(-i) for 1 <= i <= k.

*Case l != 0.* The bound for i = 1 is ||D([t](eta o g) + l theta)|| <= K'/L. For each of the at most (2K^C+1)^(m+1) characters (eta,l) these are D|l| arcs with the centres (a - D [t](eta o g))/(D l), which depend on g only.

*Case l = 0.* Then eta != 0 and the bounds || D [t^i](eta o g) || <= K' L^(-i) speak about g only. For each such eta (a finite list of at most (2K^C+1)^m, fixed by g) we split g once and for all. Write log g(t) = sum_(i=1..k) binom(t,i) z_i with z_i in Lie(G_i). Let A_i be the row of the integers D d eta(X_l), X_l the basis vectors of Lie(G_i). After passing to binomial coefficients (integer multipliers i! S(l,i)) we have A_i z_i = n_i + r_i with an integer n_i and |r_i| <= K' L^(-i) < 1.
If A_i = 0 then n_i = -r_i, so both are 0, and we put b_i = e_i = 0. If some entry a = D d eta(X_l) is not 0, we put b_i = (n_i/a) X_l and e_i = (r_i/a) X_l. Then b_i has denominator at most K^C and |e_i| <= K' L^(-i).
Put gamma(t) = exp(sum binom(t,i) b_i), epsilon(t) = exp(sum binom(t,i) e_i), g_1 = epsilon^(-1) g gamma^(-1). All three are polynomial sequences for (G_i), eta(g_1(t)) = 0, so g_1 lies in H = ker eta, a connected normal rational subgroup of dimension m-1, and its Taylor coefficients lie in H cap G_i (evaluate at t = 1, 2, ...).
On |t| <= C L the sequence epsilon moves by at most K^C/L in one step, and gamma(t)Gamma has a period q <= K^C, whatever the size of the numerators n_i. We cut the t-line into at most K^C pieces, freeze epsilon on each piece to epsilon_j (error at most 1/(4K) by right invariance of the metric), split into residues a mod q with representatives gamma_a, and get for each (j,a) the nilsequence F(epsilon_j gamma_a . ) along gamma_a^(-1) g_1(t) gamma_a on H/(H cap Gamma), of dimension m-1 and with bounds K^(C(m,k)). The residue condition x+n^2 = a mod q is a sum of q characters e(v n^2/q), so theta becomes theta + v/q. The preimage of a piece under n -> x+n^2 consists of at most two intervals. The induction hypothesis for the dimension m-1 covers theta + v/q by arcs that depend on (eta, j, a) only; shift them back by v/q and take the union over the list of all (eta, j, a, v). QED

*What this confirms.* The structure of the proof in the paper is right: the lists of characters, pieces, residues and shifts are fixed by g before x, I and theta are chosen; the splitting must be made on the line of t = x+P(n), and not on the line of n; the numerators are harmless. *What it does not give:* dimensions m that grow like (log 1/delta)^C. This is exactly where the paper needs Leng's Theorem 4 (one step instead of one dimension at a time), and there the vertical frequency, the commutator conclusion and the central quotient H/H_(s) come in.

## Part 4. An explicit example of step 2 (Heisenberg group)

Group law (a,b,c)(a',b',c') = (a+a', b+b', c+c'+ab'), Gamma = Z^3, F(a,b,c) = e(c) sum_(m in Z) phi(b+m) e(ma), phi(u) = exp(-pi u^2). F is a smooth function on G/Gamma with vertical frequency 1. Let alpha, lambda be real and

    g(t) = (alpha t, alpha t, alpha^2 t^2/2 + lambda t),   N(t) = F(g(t)Gamma).

**Exact formula.** With u = alpha t, e(u^2/2) e(mu) = (-1)^m e((u+m)^2/2). So N(t) = e(lambda t) G(alpha t), G(u) = sum_m (-1)^m Phi(u+m), Phi(u) = exp(-pi(1-i)u^2), and G(u+1) = -G(u). The Fourier expansion of e(-u/2)G(u) gives

    N(t) = sum_(j in Z) c_j e((lambda + (j+1/2) alpha) t),   |c_j| = 2^(-1/4) exp(-pi (j+1/2)^2/2)      (|c_0| = |c_(-1)| = 0.568, |c_1| = |c_(-2)| = 0.0245).

(Checked at 200 random integers t up to 10^6 with exact phases: largest difference 3e-7.)

**Consequence, with proof.** E_(n in I) N(x+n^2) e(theta n^2) = sum_j c_j e((lambda+(j+1/2)alpha) x) E_(n in I) e((theta+lambda+(j+1/2)alpha) n^2). If the modulus is at least 1/K, then for some |j| <= C (log K)^(1/2) the mean of e((theta+lambda+(j+1/2)alpha) n^2) over I is at least 1/(CK), and Part 2 with B = 0 gives theta in -lambda-(j+1/2)alpha + a/q + [-K_1/L, K_1/L], q <= K_1. So Proposition 3.1 holds for this nilsequence, with polynomial bounds, and the centres do not depend on x or I although the coefficient of e(..x) does.

**Numbers.** N = 4096, 5 values of x (0, 1, 12345, -N^2+7, N^2/3) and 3 intervals. At theta = -lambda-(j+1/2)alpha+a/q the mean stays between 0.94 and 1.06 times the predicted value |c_j| |S(q,a)|/q for j = 0, -1 (for example 0.5615 to 0.5795 for q = 1, prediction 0.5678; 0.3191 to 0.3367 for a/q = 1/3, prediction 0.3278).

**Other sequences.** In `programs/A/heisenberg_squares.py` (N = 512, 1024, 2048) I counted the arcs of length 1/L that contain a theta with a large mean for some x (10 values) and some interval (3). The union over x and I does not grow with N:
threshold 0.4: 22/21/18 arcs for the example above; 77/81/80 for g = epsilon g_1 with a smooth factor epsilon; 38/5/0 (threshold 0.25) for g = g_1 gamma with a rational factor of period 30 and H = ker(2a-3b); 0/0/0 for a generic g with independent alpha, beta. This fits the picture of the proof: large means occur only when the horizontal part of g is close to a rational subgroup on which the commutator pairing with xi vanishes.
