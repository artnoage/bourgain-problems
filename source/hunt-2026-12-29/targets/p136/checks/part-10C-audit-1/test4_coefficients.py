"""Test 4: the coefficients 16 |rho_k| P'(mu_k)^2/|R(mu_k)| of a_k^2 in (60.8), also when a band closes.

Only an illustration in floating point arithmetic (mpmath, 30 digits); it proves nothing.
"""
import random
import mpmath as mp
from fg import Curve

mp.mp.dps = 30


def coefficients(beta, M):
    c = Curve(beta, M, 8)
    out = []
    for m in c.mus():
        rho = c.Qv(m) / c.dP(m)
        R = mp.fprod(m - b for b in c.b)
        assert rho < 0 and R < 0
        out.append(16 * abs(rho) * c.dP(m) ** 2 / abs(R))
    return out


print('one gap:', [mp.nstr(x, 8) for x in coefficients([-1, 1], 60)])
print('two gaps of length 2 at the distance d')
for d in ['1', '0.3', '0.1', '0.03', '0.01', '0.003', '0.001']:
    d = mp.mpf(d)
    k = coefficients([-2 - d / 2, -d / 2, d / 2, 2 + d / 2], 1500 if d < 0.02 else 400)
    print('  d =', mp.nstr(d, 4), [mp.nstr(x, 6) for x in k])
print('N gaps of length 1 at equal distances d')
for N in (3, 5, 7):
    for d in ('0.3', '0.05'):
        b, x = [], mp.mpf(0)
        for k in range(N):
            b += [x, x + 1]
            x += 1 + mp.mpf(d)
        print('  N =', N, 'd =', d, 'smallest coefficient', mp.nstr(min(coefficients(b, 400)), 6))
print('random gaps and bands (lengths 3 * 10^(-3 t) and 0.05 + 3 t, t uniform in (0,1))')
random.seed(7)
low = mp.inf
for trial in range(40):
    N = random.randint(2, 6)
    b, x = [], mp.mpf(0)
    for k in range(N):
        g = mp.mpf(10) ** (-3 * mp.mpf(random.random())) * 3
        b += [x, x + g]
        x += g + mp.mpf('0.05') + 3 * mp.mpf(random.random())
    low = min(low, min(coefficients(b, 260)))
print('  smallest coefficient in 40 examples:', mp.nstr(low, 8))
