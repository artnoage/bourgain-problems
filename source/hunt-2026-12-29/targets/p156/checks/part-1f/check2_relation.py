"""Exact zero X of det(H_{L'}(.,y)-lam e) near x_* for blocks L'=[k-nl,k+nr], in the variables X=x_k, Y=y_k, versus
 (A) the relation (F.11) of fourth order  lam^2(v(X)-e) = R_iota(xi,nu,mu;Y) + O(lam^-4),
 (B) the relation before (F.18):  Psi_0(tau xh^M_* + t0) - xh Psi_1 - nuh Psi_2 - muh Psi_3 = O(A)  (columns: error/A must stay bounded).
The zero is computed from d_0 - r - l = 0 with continued fractions r, l of the two half blocks."""
from common import *
from mpmath import findroot, polyroots
import random
random.seed(5); mp.dps = 60
def site(v, om, X, Y, j): return v(X + j * Y + mpf(j * (j - 1)) / 2 * om)
def exactF(v, om, e, lam, Y, nl, nr):
    def F(X):
        r = mpf(0)
        for j in range(nr, 0, -1): r = 1 / (lam * (site(v, om, X, Y, j) - e) - r)
        l = mpf(0)
        for j in range(nl, 0, -1): l = 1 / (lam * (site(v, om, X, Y, -j) - e) - l)
        return lam * (lam * (v(X) - e) - r - l)
    return F
def psis(v, xs, om, es, c, f, g, f2, g2, kap, Y):
    u, ui = c * g(Y) - 1, c * f(Y) - 1; a, b = (f2(Y) if kap[0] else mpf(1)), (g2(Y) if kap[1] else mpf(1))
    return f(Y) * g(Y) * a * b, -2 * diff(f, Y) * u * a * b, (u + ui) * a * b, kap[0] * u * b + kap[1] * ui * a
if __name__ != "__main__": cases = []
else: cases = [('V1', 'mu'), ('V2', 'mu'), ('V3', 'mu'), ('V4', 'mu'), ('V4', 'invlam')]
for nm, scale in cases:
    v, xs, om, es, Mp, c, f, g, f2, g2 = setup(nm); a = diff(v, xs, Mp) / mp.factorial(Mp)
    for nl, nr, kap in [(4, 5, (1, 1)), (1, 5, (1, 0)), (4, 1, (0, 1))]:
        worst = {}
        for trial in range(12):
            loc = {}
            while True:
                Y = mpf(random.random()); t0 = mpf(random.uniform(-2, 2))
                if min(abs(site(v, om, xs, Y, j) - es) for j in list(range(-nl, 0)) + list(range(1, nr + 1))) > 0.02: break
            for lam in [mpf(10) ** 2, mpf(10) ** 3, mpf(10) ** 4]:
                mu = lam ** -2; A = mu if scale == 'mu' else 1 / lam
                nu = -(t0 * A + c) * mu; e = es + nu; Psi = psis(v, xs, om, es, c, f, g, f2, g2, kap, Y)
                tau = lam ** 2 * a * A ** (Mp - 1); nuh, muh = nu / A, mu / A
                co = [Psi[0] * tau] + [mpf(0)] * (Mp - 1) + [Psi[0] * t0 - nuh * Psi[2] - muh * Psi[3]]; co[-2] -= Psi[1]
                F = exactF(v, om, e, lam, Y, nl, nr)
                for w in sorted(polyroots(co, maxsteps=400, extraprec=400), key=abs)[:1]:   # the smallest root, |w|<=2, for every lam
                    if abs(w) > 2: continue
                    try: X = findroot(F, (xs + A * w, xs + A * w * (1 + mpf(10) ** -4) + A * mpf(10) ** -5), tol=mpf(10) ** -80, maxsteps=40)
                    except Exception: continue
                    xh = (X - xs) / A
                    if abs(xh - w) > 0.5: continue
                    eA = abs(lam ** 2 * (v(X) - e) - R(v, om, X, e, mu, Y, kap)) * lam ** 4
                    eB = abs(Psi[0] * (tau * xh ** Mp + t0) - xh * Psi[1] - nuh * Psi[2] - muh * Psi[3]) / A
                    loc[int(log10(lam) + mpf(1) / 2)] = (eA, eB)
            if len(loc) == 3:   # only trials in which the root was found for all three lam
                for k in loc: o = worst.get(k, (0, 0, 0)); worst[k] = (max(o[0], loc[k][0]), max(o[1], loc[k][1]), o[2] + 1)
        print(nm, "M_*=%d" % Mp, 'A=%s' % scale, 'iota', kap, ' | '.join('lam=1e%d: (A)*lam^4 %s, (B)/A %s, roots %d' % (k, nstr(w[0], 6), nstr(w[1], 6), w[2]) for k, w in sorted(worst.items())))
