"""Lemma F5: min over |gamma|=1 of the L2-norm on [-1,2] of the resultant F^l_{gamma,pi}, for parameters pi tending to the degenerate sets.
n=1 (families 2 and, for M_*=2, 3): F is linear in gamma, so the minimum is a singular value. n=2 (family 1, M_*=2, d=1,2): numerical minimisation over gamma.
Expected: positive as long as the function rho_l of the lemma is positive, and power-like decay (exponents printed)."""
import numpy as np, mpmath as mp
from scipy.optimize import minimize
from common import setup
import common; common.mp.dps = 20
rng = np.random.default_rng(7); Yn, Wn = np.polynomial.legendre.leggauss(90); Y = (np.concatenate([Yn / 2 + k + .5 for k in (-1, 0, 1)])); wq = np.sqrt(np.concatenate([Wn / 2] * 3))
def Psi(name, kap):
    v, xs, om, es, Mp, c, f, g, f2, g2 = setup(name); out = []
    for y in Y[:90]:
        yy = mp.mpf(float(y)); F, G = f(yy), g(yy); u, ui = c * G - 1, c * F - 1; a, b = (f2(yy) if kap[0] else mp.mpf(1)), (g2(yy) if kap[1] else mp.mpf(1))
        out.append([float(t) for t in (F * G * a * b, -2 * mp.diff(f, yy) * u * a * b, (u + ui) * a * b, kap[0] * u * b + kap[1] * ui * a)])
    P = np.array(out).T; P = P / np.max(abs(P), axis=1)[:, None]; return np.tile(P, (1, 3))
def lin(e1, e0, d):   # rows: monomials Y^i xi^j, i+j<=d ; F = sum q_ij Y^i (-e0)^j e1^(d-j)
    A = np.array([Y ** i * (-e0) ** j * e1 ** (d - j) * wq for j in range(d + 1) for i in range(d + 1 - j)]); return np.linalg.svd(A, compute_uv=False)[-1]
def slope(eps, val): return np.polyfit(np.log(eps), np.log(val), 1)[0]
eps = np.array([1e-1, 3e-2, 1e-2, 3e-3])
for nm in ('V2', 'V3', 'V4'):
    P = Psi(nm, (1, 1))
    for d in (1, 2):
        w = rng.normal(size=3); w /= max(abs(w)); r = {}
        r['fam2 s->0'] = [lin(-e * P[1], w[0] * P[0] - w[1] * P[2] - w[2] * P[3], d) for e in eps]
        r['fam2 (t,nu,mu)->0'] = [lin(-P[1], e * (w[0] * P[0] - w[1] * P[2] - w[2] * P[3]), d) for e in eps]
        if nm != 'V4':
            r['fam3 tau->0'] = [lin(e * P[0], -P[1], d) for e in eps]; r['fam3 s->0'] = [lin(P[0], -e * P[1], d) for e in eps]
        print(nm, 'd=%d' % d, '; '.join('%s: min %.1e..%.1e exponent %.2f' % (k, x[0], x[-1], slope(eps, x)) for k, x in r.items()))
def res2(q0, q1, q2, e2, e1, e0, d):  # Res_{d,2}(Q,E), Q=q0+q1 xi+q2 xi^2, highest-first Sylvester, via closed formulas
    if d == 1: return e2 * q0 ** 2 - e1 * q0 * q1 + e0 * q1 ** 2
    return (q2 * e0 - q0 * e2) ** 2 - (q2 * e1 - q1 * e2) * (q1 * e0 - q0 * e1)
def minq(e2, e1, e0, d, starts=30):
    nq = 3 if d == 1 else 6; best = np.inf
    def F(x):
        q = x[:nq] + 1j * x[nq:]; q = q / np.max(abs(q))
        if d == 1: R = res2(q[0] + q[1] * Y, q[2], 0, e2, e1, e0, 1)
        else: R = res2(q[0] + q[1] * Y + q[2] * Y ** 2, q[3] + q[4] * Y, q[5], e2, e1, e0, 2)
        return np.log(np.linalg.norm(R * wq))
    for s in range(starts):
        x0 = rng.normal(size=2 * nq) * (1 if s % 2 else np.exp(rng.normal(size=2 * nq) * 2)); o = minimize(F, x0, method='BFGS', options={'maxiter': 400}); best = min(best, np.exp(o.fun))
    return best
for nm in ('V2', 'V3'):
    P = Psi(nm, (1, 1)); w = rng.normal(size=4); w /= max(abs(w)); E0 = lambda t: t * (w[0] * P[0] - w[1] * P[2] - w[2] * P[3])
    for d in (1, 2):
        for lab, fam in (('tau->0', lambda e: (e * P[0], -P[1], E0(1))), ('s->0', lambda e: (P[0], -e * P[1], E0(1))), ('(t,nu,mu)->0', lambda e: (P[0], -P[1], E0(e)))):
            x = [minq(*fam(e), d) for e in eps]; print(nm, 'd=%d fam1 %s: min over gamma %s exponent %.2f' % (d, lab, ' '.join('%.1e' % t for t in x), slope(eps, x)))
