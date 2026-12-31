"""Test 5: signature of D^2 H_S on the directions of the N open gaps (remark at the end of F1).

S1 = sum_k R(mu_k)/(Q(mu_k) P'(mu_k)) = sum_k 16/coefficient_k            (coefficients of Test 4)
S2 = 1 + sum_j |R(nu_j)|/(chi'(nu_j) P(nu_j)^2),  nu_j = zeros of Q - s P inside of the gaps, s = chi(last branch point)
The remark says S1 = S2 > 1, and that the matrix of D^2 H_S on R^N has the signature (1, N-1).

Only an illustration in floating point arithmetic (mpmath, 30 digits); it proves nothing.
"""
import random
import mpmath as mp
from fg import Curve

mp.mp.dps = 30


def test(beta, M):
    c = Curve(beta, M, 40)
    R = lambda x: mp.fprod(x - b for b in c.b)
    s1 = mp.fsum(R(m) / (c.Qv(m) * c.dP(m)) for m in c.mus())
    last = c.b[-1]
    s = c.Qv(last) / c.Pv(last)
    f = lambda x: c.Qv(x) - s * c.Pv(x)
    s2 = mp.mpf(1)
    for a, b in zip(c.lo, c.hi):
        xs = [a + (b - a) * mp.mpf(j) / 400 for j in range(400)]
        z = [mp.findroot(f, (x, y), solver='anderson', tol=mp.mpf(10) ** -40) for x, y in zip(xs, xs[1:]) if f(x) * f(y) < 0]
        assert len(z) == 1 and a < z[0] < b
        z = z[0]
        s2 += abs(R(z)) / (mp.diff(lambda x: c.Qv(x) / c.Pv(x), z) * c.Pv(z) ** 2)
    N = c.N
    e = lambda *ix: [mp.mpf(1) if i in ix else mp.mpf(0) for i in range(N)]
    H = mp.matrix(N, N)
    for i in range(N):
        H[i, i] = c.hess(e(i))
    for i in range(N):
        for j in range(i):
            H[i, j] = H[j, i] = (c.hess(e(i, j)) - H[i, i] - H[j, j]) / 2
    ev = sorted(mp.eigsy(H, eigvals_only=True))
    pos = sum(1 for x in ev if x > 0)
    return s1, s2, pos, ev


print('one gap       ', [mp.nstr(x, 10) for x in test([-1, 1], 60)[:2]])
random.seed(11)
worst, bad, low = mp.mpf(0), 0, mp.inf
for trial in range(30):
    N = random.randint(2, 6)
    b, x = [], mp.mpf(0)
    for k in range(N):
        g = 3 * mp.mpf(10) ** (-2 * mp.mpf(random.random()))
        b += [x, x + g]
        x += g + mp.mpf('0.1') + 3 * mp.mpf(random.random())
    s1, s2, pos, ev = test(b, 200)
    worst = max(worst, abs(s1 - s2))
    low = min(low, s1)
    bad += pos != 1
print('30 random examples with 2 to 6 gaps: max |S1 - S2| =', mp.nstr(worst, 3), ' min S1 =', mp.nstr(low, 8),
      ' examples without exactly one positive eigenvalue:', bad)
