# All "m_0 large" inequalities of Section 4, as conditions L(n) <= R(n) between base-2 logarithms.
# Computed with 60 digits, because m_n = 4^n m_0 becomes so large that double precision is not sufficient.
from mpmath import mp, mpf, log, exp
mp.dps = 60
s = mpf(1) / 1000
def lg(x): return log(x) / log(mpf(2))
LE = lg(exp(mpf(1)))
def q(a, b): return mpf(a) / b

def conds(m0, cp, n):
    m = mpf(4) ** n * m0
    D = 4 / (15 * s * cp); lD = lg(D); ld = -mpf(n + 13)
    G = s * D * (lD - ld)
    eps = 1 - m / 100; eps1 = 1 - 4 * m / 100
    K = m / 20
    lK2 = K + lg(1 + 2 * mpf(2) ** (-K)) if K < 1000 else K + mpf(10) ** (-50)
    out = {}
    out['(4.4)'] = -m / 30 - lg(1 - exp(-s))
    out['(4.11) first'] = lg(q(9, 8)) + lK2 - 2 - K
    out['(4.11) second'] = 2 - q(395, 100) * m + lg(mpf(12)) + q(39, 10) * m
    out['4.6(a)'] = lg(q(9, 8) * 2) + lK2 - 4 * m + q(78, 10) * m - lg(3 - q(12, 11)) - q(39, 10) * m
    out['4.6(c)'] = 1 - q(39, 10) * m - lg(2 - q(4, 10)) + q(195, 100) * m
    out['4.6 start, a'] = s * lg(mpf(3)) + q(39, 10000) * m + eps - 2 + q(61, 10000) * m
    out['4.6 start, b'] = 2 - q(61, 10000) * m + 3 - lg(s) - 2 * ld
    out['norm of e_i'] = 1 + lg(128 / s) - 3 * ld + s * lg(mpf(3)) + q(39, 10000) * m + lg(mpf(3)) + eps + q(6, 1000) * m
    out['(4.16)'] = (1 + eps) / s + 9 * m
    out['Gamma_n'] = G - q(5, 10000) * m
    out['J_{n+1}'] = 4 * cp * m - q(4, 1000) * m
    out['Theta, a<=2'] = 1 + q(45, 10000) * m - q(5, 1000) * m
    out['Theta, a>=3'] = lg(mpf(54)) + (q(12, 1000) - q(2, 10)) * m + q(18, 100) * m
    A = -q(1, 10) * m + 2 + q(5, 1000) * m; B = q(1, 10) * m + 1 - q(18, 100) * m
    big, small = max(A, B), min(A, B)
    out['(4.17) first'] = big + lg(1 + mpf(2) ** max(small - big, mpf(-150))) + 1 + eps + q(7, 100) * m
    out['(4.17) second'] = -q(7, 100) * m - eps1 + 2
    out['Y_200'] = lg(mpf(3)) + q(105, 1000) * m - q(12, 10) * m + eps - eps1 + 2
    ex = K + lg(s) + ld
    out['S_2 <= 2^-m'] = mpf('-inf') if ex > 400 and mpf(2) ** 400 > 10 * m else -(mpf(2) ** ex) * LE + 1 + eps + m
    thr = eps1 - 2 - lg(mpf(3)) - q(105, 1000) * m
    out['S_2 against Markov'] = -m - (thr - 1)
    out['Markov'] = 6 - q(95, 100) * m - (thr - 1) + q(7, 10) * m
    out['4.9, F'] = G + 2 - q(61, 10000) * m + q(55, 10000) * m
    out['4.9, u'] = 2 - ld - q(2, 10000) * m
    out['4.9, factor'] = 1 - lg(s) - ld - q(3, 10000) * m
    out['(4.18)'] = lg(mpf(400)) - q(3, 10000) * m
    out['4.9, T'] = 1 + G + eps + q(94, 10000) * m
    out['4.9, X_T'] = (4 - q(94, 10000) * m) / s + 9 * m
    if n == 0:   # conditions on sums over the levels
        ms = [mpf(4) ** i * m0 for i in LEVELS]
        two = mpf(2)
        out['(4.10) kept, value'] = lg(sum(two ** (-9 * x) for x in ms)) + lg(mpf(10))
        out['(4.10) kept, deriv.'] = lg(sum(two ** (-5 * x) for x in ms)) + 4
        out['measure of G'] = lg(sum(two ** (-q(7, 10) * x) for x in ms)) + m / 2
        out['(4.19), product'] = lg(sum(two ** (1 - q(5, 1000) * x + i + 13) / s for i, x in enumerate(ms))) - lg(log(two))
        out['(4.19)'] = 1 + lg(sum(two ** (-q(5, 1000) * x) for x in ms)) + q(4, 1000) * m
        out['Theorem 2(b)'] = s / 2 * LE - q(4, 1000) * m + m / 300
        out['Theorem 2(c)'] = 1 - m
    return out

LEVELS = range(12)
def failing(m0, cp):
    return [(n, k) for n in LEVELS for k, v in conds(m0, cp, n).items() if v > mpf(10) ** (-30)]

def threshold(test, hi=10 ** 13):
    """smallest m such that the test holds at m, by bisection; the test is also checked on a grid above it"""
    if test(1): return 1
    assert test(hi)
    lo = 1; top = hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if test(mid): hi = mid
        else: lo = mid
    x = hi
    while x < top:
        assert test(x), x
        x = x * 3 // 2 + 1
    return hi

for cp in (q(1, 1000), q(5, 10000), q(1, 10000)):
    print("c' =", float(cp))
    tot = threshold(lambda M: not failing(M, cp))
    names = conds(10 ** 9, cp, 0).keys()
    print("   all", len(names), "inequalities hold from m_0 =", tot, "on; the last one to fail:", failing(tot - 1, cp))
    for k in names:
        print("   %-22s from m_0 = %d" % (k, threshold(lambda M: all(conds(M, cp, n).get(k, -1) <= mpf(10) ** (-30) for n in LEVELS))))
