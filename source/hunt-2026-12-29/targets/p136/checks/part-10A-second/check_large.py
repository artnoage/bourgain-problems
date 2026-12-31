"""Theorem 1 for large actions (continuation in I from small values). Not part of the proof.
Also checks H = sum (2 pi n)^3 I_n - 16 sum_n n int_{G_n} y^3 and sum r_k = (3/2) P."""
import sys
from mpmath import mp, mpf, pi, fsum, cos, sqrt
import check_fast as cf
mp.dps = 30
cf.M = 90
MB = 400
_c = {}
def cn(M):
    if M not in _c:
        _c[M] = [cos((2 * j - 1) * pi / (2 * M)) for j in range(1, M + 1)]
    return _c[M]
def nodes(a, b):
    c, d = (a + b) / 2, (b - a) / 2
    return [c + d * x for x in cn(cf.M)]
cf.nodes = nodes
def bandint(self, n, f):
    a, b = self.e[2 * n], self.e[2 * n + 1]
    c, d = (a + b) / 2, (b - a) / 2
    return pi / MB * fsum(f(l) / self.rest(l, (2 * n, 2 * n + 1)) for l in (c + d * x for x in cn(MB)))
cf.Curve.bandint = bandint

def run(idx, I, h, steps):
    I = [mpf(x) for x in I]; h = [mpf(x) for x in h]
    e = None
    for s in range(1, steps + 1):
        t = (mpf(s) / steps) ** 2
        c = cf.solve(idx, [t * x for x in I], start=e); e = c.e
    eps = mpf(10) ** (-5)
    vals = []
    for s in (-2, -1, 0, 1, 2):
        vals.append(cf.solve(idx, [I[j] + s * eps * h[j] for j in range(len(I))], start=c.e).H())
    num = (-vals[0] + 16 * vals[1] - 30 * vals[2] + 16 * vals[3] - vals[4]) / (12 * eps ** 2)
    Q, r, s2, A = cf.analytic_hessian(c, h)
    print("idx", idx, "I", [mp.nstr(x, 5) for x in I], "h", [mp.nstr(x, 5) for x in h])
    print("  edges", [mp.nstr(x, 8) for x in c.e])
    print("  finite differences", mp.nstr(num, 14), " formula", mp.nstr(Q, 14), " -6|h|^2", mp.nstr(-6 * fsum(x * x for x in h), 8))
    print("  sum r - 1.5 P", mp.nstr(fsum(r) - mpf(3) / 2 * c.P(), 5), " min r/(3 sigma^2)", mp.nstr(min(r[k] / (3 * s2[k]) for k in range(len(r))), 8))
    sys.stdout.flush()

k = int(sys.argv[1])
T = [([1], ["300"], [1], 12),
     ([1, 2], ["60", "20"], ["0.2", 1], 14),
     ([1, 2], ["100", "80"], ["-0.5", 1], 16),
     ([1, 2, 3, 4], ["5", "4", "3", "2"], [1, -1, 1, -1], 8),
     ([1, 2, 3], ["100", "80", "60"], [1, -1, 1], 20),
     ([1, 3], ["8", "3"], ["0.3", 1], 4),
     ([2, 3, 5], ["6", "9", "4"], [1, "-1.3", "0.4"], 4),
     ([1, 2, 3], ["10", "12", "9"], [1, 1, -1], 4)]
run(*T[k])
