"""Exact resonance curves near an exceptional point: is the curve close to an algebraic curve of degree <=2?
X = exact zero for the block [k-4,k+5], nu=mu (V1) resp. t_0=1 (V2,V3,V4), A=mu. Variable: w=xi/A (V2,V3,V4), resp.
w=(lam^2(v(X)-e)-c_*)/A, the left side of (F.13) (V1; Regime I). Output: the smallest singular value of the matrix
(y^i w^j)_{i+j<=2} at 60 points of an interval of length 0.04; y and w are normalised by constants that do not depend on lam.
A positive limit for lam -> infinity means: no polynomial of degree <=2 with coefficients of size 1 is small on the curve."""
from common import *
from check2_relation import exactF, psis
from mpmath import findroot, polyroots
import numpy as np
mp.dps = 50
from check2_relation import site
for nm, t0 in [('V1', 0), ('V2', mpf(1)), ('V3', mpf(1)), ('V4', mpf(1))]:
    v, xs, om, es, Mp, c, f, g, f2, g2 = setup(nm); a = diff(v, xs, Mp) / mp.factorial(Mp); out = []
    # centre of an interval of length 0.04 on which no neighbour k-4..k+5 is close to resonance
    val = np.array([min(abs(float(site(v, om, xs, mpf(i) / 1000, j) - es)) for j in list(range(-4, 0)) + list(range(1, 6))) for i in range(1000)])
    if Mp == 3:  # tau -> 0 here, so xi/A is close to -(...)/Psi_1: stay away from the zeros of f' as well
        fp = np.array([abs(float(diff(f, mpf(i) / 1000))) for i in range(1000)]); val = np.minimum(val, 0.02 * fp / fp.max())
    win = [min(val[(i + s) % 1000] for s in range(-20, 21)) for i in range(1000)]; Yc = mpf(int(np.argmax(win))) / 1000
    for lam in [mpf(10) ** 2, mpf(10) ** 3, mpf(10) ** 4]:
        mu = lam ** -2; A = mu; nu = mu if Mp == 1 else -(t0 * A + c) * mu; e = es + nu; h = mpf('0.02'); pts = [h * (2 * mpf(i) / 59 - 1) for i in range(60)]
        X = None; W = []
        for y in pts:
            Y = Yc + y; F = exactF(v, om, e, lam, Y, 4, 5)
            if X is None:
                if Mp == 1: g0 = xs + findroot(lambda z: v(xs + z) - es - nu - mu * c, mu)
                else:
                    P = psis(v, xs, om, es, c, f, g, f2, g2, (1, 1), Y); tau = lam ** 2 * a * A ** (Mp - 1)
                    co = [P[0] * tau] + [mpf(0)] * (Mp - 1) + [P[0] * t0 - nu / A * P[2] - mu / A * P[3]]; co[-2] -= P[1]
                    g0 = xs + A * min(polyroots(co, maxsteps=300, extraprec=300), key=abs)
            else: g0 = X
            X = findroot(F, (g0, g0 + A * mpf(10) ** -4), tol=mpf(10) ** -60, maxsteps=60)
            W.append(complex((lam ** 2 * (v(X) - e) - c) / A) if Mp == 1 else complex((X - xs) / A))
        W = np.array(W); yy = np.array([float(p / h) for p in pts])
        def sm(w, sc): M = np.array([yy ** i * (w / sc) ** j for i in range(3) for j in range(3 - i)]).T / np.sqrt(60); return np.linalg.svd(M, compute_uv=False)[-1]
        if not out: sc = np.max(abs(W))
        out.append('lam=%s: %.2e' % (nstr(lam, 3), sm(W, sc)))
    print(nm, "M_*=%d" % Mp, 'Y centre %s, min distance %.3f |' % (nstr(Yc, 3), max(win)), ' | '.join(out))
