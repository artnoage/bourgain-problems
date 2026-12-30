#!/usr/bin/env python3
"""Checks for the second derivations in AUDIT-COTYPE-STRIPS.md (Lemmas 3, 4, 5 by a layer-cake formula)."""
import numpy as np, random
from fractions import Fraction as Fr
from lemmas_sec2 import make
from scipy.integrate import quad
# 1. fl(rho) = rho + int fl''(s) sigma_s(rho) ds
for lam in (2., 3.):
    MK = make(lam); fl, flpp = MK['fl'], MK['flpp']; e1, e2 = float(np.exp(lam)), float(np.exp(2*lam)); C0 = float(MK['C0'])
    err = 0
    for rho in np.concatenate([np.linspace(-3*e2, 3*e2, 61), np.random.default_rng(0).uniform(-e2, e2, 40)]):
        sig = lambda s: max(rho-s, 0.)-max(-rho-s, 0.)
        pts = [abs(rho)] if e1 < abs(rho) < e2 else None
        v = quad(lambda s: float(flpp(np.array([s]))[0])*sig(s), e1, e2, points=pts, limit=400)[0]
        err = max(err, abs(float(fl(np.array([rho]))[0])-rho-v)/max(1, abs(rho)))
    s = np.linspace(e1, e2, 200001); r = np.linspace(-1.2*e2, 1.2*e2, 400001); f = fl(r); d = 1e-4
    G = lambda x, S: S*fl(x/S)**2
    der = (G(r, 1+d)-G(r, 1-d))/(2*d)
    print('lambda %g: max rel. error of the layer-cake formula %.1e; max |fl\'\'| lam s / C0 = %.4f; max |d/ds [s fl(N/s)^2]| / e^{4 lam} = %.4f (<= 2)' % (lam, err, np.abs(flpp(s)*s*lam).max()/C0, np.abs(der).max()/np.exp(4*lam)))
# 2. pointwise inequality for d_s(b), exact rational arithmetic; also the jump inequality for Lemma 4
random.seed(1); worst = 0; n1 = 0
pos = lambda x: x if x > 0 else Fr(0)
sig = lambda N, nu, s: pos(N-s*nu)-pos(-N-s*nu)
E = lambda N, nu, s: pos(abs(N)-s*nu)
for it in range(200000):
    m = random.randint(1, 5); s = Fr(random.randint(1, 40), random.randint(1, 6))
    nu = [Fr(random.randint(1, 30), random.choice([1, 7, 300])) for _ in range(m)]; N = [Fr(random.randint(-60, 60), random.choice([1, 3, 10])) for _ in range(m)]
    S = sum(nu); Nb = sum(N); nb = S*Fr(random.randint(1, 20), 20); beta = S-nb
    d = sig(Nb, nb, s)-sum(sig(a, b, s) for a, b in zip(N, nu))
    rhs = sum(E(a, b, s) for a, b in zip(N, nu))-E(Nb, nb, s)+2*s*beta*(1 if abs(Nb) > s*nb else 0)
    assert abs(d) <= rhs, (N, nu, nb, s)
    # Lemma 4: one jump (N-,nu-) -> (N+,nu+)
    a, b, x, y = N[0], nu[0], N[-1], nu[-1]; ns = max(b, y)
    lhs = abs(sig(x, y, s)-sig(a, b, s))
    r2 = s*(ns-y)*(1 if abs(x) > s*y else 0)+s*(ns-b)*(1 if abs(a) > s*b else 0)+abs(x-a)*(1 if max(abs(x), abs(a)) > s*ns else 0)
    assert lhs <= r2
    n1 += 1
print('pointwise inequalities for d_s(b) and for one jump: %d random rational cases, no failure' % n1)
# 3. Lemma 5, algebra: Sum nu' |fl(rho')-fl(hat)|^2 = [Sum nu' fl(rho')^2 - S fl(hat)^2] - 2 fl(hat) [Sum F' - F(N_b,S_b)]
rng = np.random.default_rng(2); MK = make(2.); fl = MK['fl']; err = 0
for it in range(20000):
    m = rng.integers(1, 6); nu = rng.exponential(size=m); N = nu*rng.standard_normal(m)*np.exp(rng.uniform(0, 5)); S = nu.sum(); h = N.sum()/S
    l = (nu*(fl(N/nu)-fl(np.array([h])))**2).sum(); a = (nu*fl(N/nu)**2).sum()-S*fl(np.array([h]))[0]**2-2*fl(np.array([h]))[0]*((nu*fl(N/nu)).sum()-S*fl(np.array([h]))[0])
    err = max(err, abs(l-a)/max(1, abs(l)))
print('algebra for Lemma 5: max rel. error %.1e' % err)
