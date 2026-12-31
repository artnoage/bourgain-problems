"""'For large lambda_0 and all i': smallest lambda_0 for the inequalities that contain no power p_i, maximum over 0 <= i <= 20000,
and the smallest lambda_0 for the ones with a power p_i = l_i^C1, for some values of C1 (to see that the maximum over i is attained at a finite i)."""
from math import log, e
q = 1.01
def lam_min(gap, logf, imax=20000):
    """smallest lambda_0 with logf(i) <= gap*q^i*lambda_0 for all i, and the maximising i"""
    return max((logf(i) / (gap * q ** i), i) for i in range(imax))
print('(8.21)  32(i+2)^2 <= e^{0.008 l_i}          : lambda_0 >= %.1f, worst i = %d' % lam_min(0.008, lambda i: log(32 * (i + 2) ** 2)))
print('chi_i   64e(i+2)^2 <= e^{0.138 l_i}         : lambda_0 >= %.1f, worst i = %d' % lam_min(0.138, lambda i: log(64 * e * (i + 2) ** 2)))
def smallest(cond, lo=1.0, hi=1e7):
    while hi - lo > 1e-3 * lo:
        m = (lo * hi) ** 0.5
        if cond(m): hi = m
        else: lo = m
    return hi
from math import exp
S = lambda c, l, start=0: (exp(-c * l) if start == -1 else 0) + sum(exp(-c * l * q ** i) for i in range(4000))
print('sum e^{-0.08 l_i} <= 1/2                    : lambda_0 >= %.1f' % smallest(lambda l: S(0.08, l) <= 0.5))
print('eps_1 <= 1/10                               : lambda_0 >= %.1f' % smallest(lambda l: S(0.1, l, -1) <= 0.1))
print('eps_2 <= 1/8                                : lambda_0 >= %.1f' % smallest(lambda l: S(0.03, l) <= 0.125))
print('sigma_* lambda_0 >= 1                       : lambda_0 >= 100000')
def lam_pow(gap, C1, K):
    """smallest lambda_0 with K*C1*log(l_i) <= gap*l_i for all i: monotone in l_i for l_i >= e, so i=0 is the worst case"""
    return smallest(lambda l: all(K * C1 * log(l * q ** i) <= gap * l * q ** i for i in range(0, 3000, 50)), lo=3.0, hi=1e12)
for C1 in (10, 300, 1000):
    print('C1=%5d: (8.20) 4p_i<=e^{0.001 l}: %.3g ; Lemma 9.2 (p_i^4, gap 0.002): %.3g ; Lemma 10.2, large w (p_i^2, gap 0.0002): %.3g' % (C1, lam_pow(0.001, C1, 1), lam_pow(0.002, C1, 4), lam_pow(0.0002, C1, 2)))
print('exact: e^{-0.1}(1-1/8-1/100) = %.5f;  2^0.01-1 = %.7f;  8e/3 = %.4f' % (exp(-0.1) * (1 - 1 / 8 - 1 / 100), 2 ** 0.01 - 1, 8 * e / 3))
