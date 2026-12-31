"""Two families of examples for Theorem 3 (illustration in high precision, not proof).

(1) Not void: A = union of m independent cosets gamma_i + V, V = (Z/N)^k,
    gamma_i of order N modulo V.  Then
      F_A(s) = log( 1 - 1/v + (1/v) * M_N(s v / K)^m ),   v = N^k,
      M_N(u) = mean of exp(u cos(2 pi j / N)).
    Hypothesis (1.1) holds with equality for U = <A>:
      n x / (log x + n log N) is largest for n = m, x = v.
(2) Hypothesis (1.1) cannot be omitted: N = 2, V0 of dimension n, b_1..b_M
    independent modulo V0, M = 178 n, A = (V0 without 0) + {b_j}.  F_A is
    computed exactly:  on V0^perp (measure 1/v) the sum over V0 without 0 is
    v - 1, elsewhere it is -1; the b_j are independent signs.
"""
from mpmath import mp, mpf, log, exp, cos, cosh, pi

mp.dps = 60


def omega_count(N):
    c, p = 0, 2
    while N > 1:
        while N % p == 0:
            N //= p
            c += 1
        p += 1
    return c


def M_N(N, u):
    return sum(exp(u * cos(2 * pi * j / N)) for j in range(N)) / N


print("(1) hypotheses of Theorem 3 for unions of independent cosets")
print("   N  Omega   k          m            K        1/rho     s0/rho   (1.1)")
for N, k in ((2, 14), (3, 10), (4, 9), (6, 7), (8, 7), (9, 6), (12, 6)):
    Om = omega_count(N)
    s0 = 1 / (64 * Om * log(mpf(N)))
    v = mpf(N) ** k
    m = 10 ** 9
    ell = (k + m) * log(mpf(N))
    K = m * v / ell
    F = log(1 - 1 / v + (1 / v) * M_N(N, s0 * v / K) ** m)
    rho = F / ell
    # check of (1.1) on all pairs (n, x), x a power of a prime divisor chain,
    # n in a few values: n x <= K (log x + n log N)
    ok = True
    for n in (1, 2, 3, 10, 1000, 10 ** 6, m):
        x = mpf(1)
        while x <= v:
            if n * x > K * (log(x) + n * log(mpf(N))) * (1 + mpf(10) ** -40):
                ok = False
            x *= 2 if N % 2 == 0 else 3
        if n * v > K * (log(v) + n * log(mpf(N))) * (1 + mpf(10) ** -40):
            ok = False
    print("%4d %5d %4d %12d %12.2f %12.2f %10.2f   %s"
          % (N, Om, k, m, float(K), float(1 / rho), float(s0 / rho), ok),
          "K >= 1/rho:", K >= 1 / rho)

print()
print("(2) all hypotheses except (1.1), N = 2, M = 178 n")
print("    n     K            F_A(s0)/l     s0/2      1/rho      "
      "|A cap V0|/(K log|V0|)   largest m possible for c = 1e-6")
s0 = 1 / (64 * log(mpf(2)))
T = 178
for n in (20, 40, 80, 160, 320, 640):
    v = mpf(2) ** n
    M = T * n
    ell = (n + M) * log(mpf(2))
    A = v - 1 + M
    K = A / ell
    t = s0 / K
    F = M * log(cosh(t)) + log((1 / v) * exp(t * (v - 1)) + (1 - 1 / v) * exp(-t))
    rho = F / ell
    ratio = (v - 1) / (K * n * log(mpf(2)))
    c = mpf(10) ** -6
    if c * K / 2 > 1:
        mmax = log(v / (c * K / 2)) / log(mpf(2))
        need = log(c * K / 2)
        txt = "m <= %6.1f, but log|V| >= %7.1f" % (float(mmax), float(need))
    else:
        txt = "cK small, conclusion trivial"
    print("%5d  %.4e   %.5f     %.5f   %8.2f   %8.2f    %s"
          % (n, float(K), float(rho), float(s0 / 2), float(1 / rho),
             float(ratio), txt), " K >= 1/rho:", K >= 1 / rho)

# (3) The family of part (1) also reaches the range K > 1/c, where the conclusion of
#     Theorem 3 is not trivial. N = 2, V of order 2^k, m independent cosets.
print()
print("(3) N = 2, k = 60, m = 10^30: constants of (4.9)")
from mpmath import mp, mpf, log as mlog, cosh as mcosh, e as me, ceil as mceil
mp.dps = 80
_N, _k, _m = 2, 60, mpf(10) ** 30
_s0 = 1 / (64 * mlog(2))
_l = (_k + _m) * mlog(2)
_K = _m * mpf(2) ** _k / _l
_u = _s0 * mpf(2) ** _k / _K
# integral of exp(s0*phi) = 1 - 2^-k + 2^-k * cosh(u)^m ; the first two terms are >= 0
_F = _m * mlog(mcosh(_u)) - _k * mlog(2)
_rho = _F / _l
_Theta = 32 * mlog(2) / _rho
_r = mceil(8 * _Theta / _rho)
_c = _rho / (16 * me * _r * _N)
print("    1/rho = %s, 1/c = %s, K = %s, K > 1/c: %s" % (mp.nstr(1 / _rho, 6), mp.nstr(1 / _c, 4), mp.nstr(_K, 6), _K > 1 / _c))
