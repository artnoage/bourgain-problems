# Attempt to break Theorem 22 / Prop. 60.3: random curves with 1..7 gaps (positions not quantized; the formulas are the same).
# Largest eigenvalue of D2H_S^* = 16 sum_k rho_k p_i(mu_k)p_j(mu_k)/|R(mu_k)|, sign of rho_k, inequality (60.6), edge formula of the second derivation.
from nlslib import *
import random, numpy as np
random.seed(20261231)
f = lambda x, n=6: mp.nstr(mp.mpf(str(x)), n)
worst = None; bad = 0; maxdiff = mpfr(0); minratio = None; n_curves = 0
for trial in range(140):
    N = 1 + trial % 7; x = mpfr(0); e = []
    for j in range(N):
        g = mpfr(10)**mpfr(repr(random.uniform(-1.3, 0.9))); d = mpfr(10)**mpfr(repr(random.uniform(-0.7, 0.8)))
        e += [x, x + g]; x += g + d
    s = (e[0] + e[-1]) / 2; e = [a - s for a in e]
    c = Curve(e, 260); mus = c.crit(); dP = polyder(c.P); dR = polyder(c.R)
    ps = [c.p_of([mpfr(1 if i == j else 0) for i in range(N)]) for j in range(N)]
    rho = [polyval(c.Q, m) / polyval(dP, m) for m in mus]; aR = [abs(polyval(c.R, m)) for m in mus]
    H = [[16 * sum(rho[k] * polyval(ps[i], mus[k]) * polyval(ps[j], mus[k]) / aR[k] for k in range(N)) for j in range(N)] for i in range(N)]
    He = [[16 * sum(polyval(c.Q, x) * polyval(ps[i], x) * polyval(ps[j], x) / (polyval(c.P, x) * polyval(dR, x)) for x in c.e) - 4 for j in range(N)] for i in range(N)]
    maxdiff = max(maxdiff, max(abs(H[i][j] - He[i][j]) for i in range(N) for j in range(N)))
    ev = np.linalg.eigvalsh(np.array([[float(v) for v in r] for r in H]))
    n_curves += 1; bad += (ev[-1] >= 0) + sum(r >= 0 for r in rho)
    for k in range(N):                                   # (60.6)
        sg = sm = mpfr(0)
        for x, wt in c.gn[k]:
            q = mpfr(1)
            for j in range(N):
                if j != k: q *= abs(x - mus[j])
            sg += wt * q; sm += wt * q * (x - mus[k])**2
        r = -rho[k] * sg / sm; minratio = r if minratio is None else min(minratio, r)
    if worst is None or ev[-1] > worst[0]: worst = (ev[-1], N, [f(x, 4) for x in e])
print('curves', n_curves, ' violations of the sign', bad)
print('largest eigenvalue of D2H_S^* found', worst)
print('max |edge formula - (60.5)| (entries)', f(maxdiff), '   min of -rho_k sigma_k(G_k) / int (lambda-mu_k)^2 dsigma_k =', f(minratio, 12), ' (>= 1 is claimed)')
