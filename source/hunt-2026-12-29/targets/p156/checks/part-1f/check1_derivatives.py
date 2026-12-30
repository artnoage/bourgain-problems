"""(1) f,g: 1/f+1/g=c_*. (2) psi_1=-2f'/f^2, psi_2=1/f^2+1/g^2, psi_3=iota_+/(f^2 f_2)+iota_-/(g^2 g_2) are the derivatives of R at the base point.
(3) Psi_i=Psi_0 psi_i are analytic: closed formulas with u=g/f=c_* g-1. (4) linear independence of Psi_0..Psi_3: singular values of the matrix of their values at 400 points of [0,1], columns normalised to length 1."""
from common import *
import numpy as np, random
random.seed(1); K = [(1, 1), (1, 0), (0, 1)]
for nm in POT:
    v, xs, om, es, Mp, c, f, g, f2, g2 = setup(nm); err = [0] * 6; h = mpf(10) ** -15
    err[0] = max(abs(1 / f(Y) + 1 / g(Y) - c) for Y in [mpf(random.random()) for _ in range(40)])
    for kap in K:
        for _ in range(25):
            Y = mpf(random.random())
            if min(abs(t(Y)) for t in (f, g, f2, g2)) < 1e-3: continue
            fp = diff(f, Y); psi = (-2 * fp / f(Y) ** 2, 1 / f(Y) ** 2 + 1 / g(Y) ** 2, kap[0] / (f(Y) ** 2 * f2(Y)) + kap[1] / (g(Y) ** 2 * g2(Y)))
            num = ((R(v, om, xs + h, es, 0, Y, kap) - R(v, om, xs - h, es, 0, Y, kap)) / (2 * h), (R(v, om, xs, es + h, 0, Y, kap) - R(v, om, xs, es - h, 0, Y, kap)) / (2 * h), (R(v, om, xs, es, h, Y, kap) - R(v, om, xs, es, -h, Y, kap)) / (2 * h))
            for i in range(3): err[1 + i] = max(err[1 + i], abs(psi[i] - num[i]) / (1 + abs(psi[i])))
            u, ui = c * g(Y) - 1, c * f(Y) - 1; a, b = (f2(Y) if kap[0] else 1), (g2(Y) if kap[1] else 1); W0 = f(Y) * g(Y) * a * b
            Psi = (-2 * fp * u * a * b, (u + ui) * a * b, kap[0] * u * b + kap[1] * ui * a); err[4] = max(err[4], abs(u * ui - 1), abs(u - g(Y) / f(Y)))
            for i in range(3): err[5] = max(err[5], abs(Psi[i] - W0 * psi[i]) / (1 + abs(Psi[i])))
        ys = np.arange(400) / 400; cols = []
        for y in ys:
            Y = mpf(float(y)); u, ui = c * g(Y) - 1, c * f(Y) - 1; a, b = (f2(Y) if kap[0] else mpf(1)), (g2(Y) if kap[1] else mpf(1))
            cols.append([float(t) for t in (f(Y) * g(Y) * a * b, -2 * diff(f, Y) * u * a * b, (u + ui) * a * b, kap[0] * u * b + kap[1] * ui * a)])
        A = np.array(cols); A /= np.linalg.norm(A, axis=0); s = np.linalg.svd(A, compute_uv=False); print('  %s iota=%s: singular values of (Psi_0..Psi_3), normalised: %s' % (nm, kap, np.array2string(s, precision=4)))
    print('%s: v^(j)(x_*), j=0..3: %s' % (nm, [nstr(diff(v, xs, j) if j else v(xs), 4) for j in range(4)]), '\n   errors: 1/f+1/g-c %s | psi1 %s psi2 %s psi3 %s | u=g/f %s | Psi_i=Psi_0 psi_i %s' % tuple(nstr(e, 3) for e in err))
