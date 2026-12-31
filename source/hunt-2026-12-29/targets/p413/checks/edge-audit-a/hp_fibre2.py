import sys
import hp_fibre as h
from hp_fibre import *
# smaller amplitude: wide bands
def v2(x):
    return A("0.31") * cos2pi(x) + A("0.09") * sin2pi(3 * x + A("0.07")) + A("0.04") * cos2pi(5 * x + A("0.2"))
h.v = v2
lam = arb(150); eta = A("0.4") / lam ** 2
F, s_lam = h.setup(lam, eta)
t = A("0.2137")
for (p, q) in ((2, 3), (3, 5)):
    omp = arb(p) / q
    xs = [t + i * omp for i in range(q)]
    for (W, J) in ((2, 1), (3, 2), (4, 3), (5, 4), (6, 5)):
        res = []
        for s in (A("0.35"), A("0.9"), A("1.3"), A("1.9"), A("2.3")):
            u, w, X, P = h.cocycle(F, s_lam, lam, s, xs, omp, J, W)
            D = P[0, 0] + P[1, 1]
            det = P[0, 0] * P[1, 1] - P[0, 1] * P[1, 0]
            if abs(float(D)) < 2:
                zeta = ((D / 2).acos() / (2 * PI)).mid()
                dd, S = h.schur_det(F, lam, s, t, omp, q, zeta, W)
                dd2, _ = h.schur_det(F, lam, s, t, omp, q, zeta + A("0.1"), W)
                res.append("s=%s zeta=%.6f |det X^(q)-1|=%.1e  |det S_zeta|=%.1e (at zeta+0.1: %.1e)" % (
                    s.str(3, radius=False), float(zeta), abs(float(det - 1)), float(abs(dd).mid()), float(abs(dd2).mid())))
            else:
                res.append("s=%s D=%.4f outside O" % (s.str(3, radius=False), float(D)))
        print("omega'=%d/%d W=%d J=%d" % (p, q, W, J)); [print("   ", r) for r in res]
        sys.stdout.flush()
