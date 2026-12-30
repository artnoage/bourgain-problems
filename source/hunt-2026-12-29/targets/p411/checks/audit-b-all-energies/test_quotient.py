"""Audit B.  Check of the identities in my second derivation of Lemma 5.2 (no Hall, no Boole for the quotients Q_j).

(1) construction: zeros pi_i of g, zeros of f with (5.1) for a given defect n -> D(v)=max(0,sup_{v''<=v} d(v'')), S=S_g-S_zeta in [0,n];
(2) log|G(u)| = (P-Q) log(|u-u_*|/rho) - p.v. int_{-u_*}^{u_*} S(v)/(v-u) dv ,  G = prod(u-pi_i)/(prod(u-zeta_j) rho^{P-Q});
(3) Stein-Weiss for finite unions of intervals: |{u : p.v. int_E dv/(v-u) > lam}| = |E|/sinh(lam).
"""
import numpy as np
rng = np.random.default_rng(7)

def check_51(pi, ze):
    """(5.1) for all compact intervals: enough to take end points at zeros of g (or f)"""
    pts = np.unique(np.concatenate([pi, ze]))
    worst = 10**9
    for i, a in enumerate(pts):
        for b in pts[i:]:
            worst = min(worst, ((ze >= a) & (ze <= b)).sum() - ((pi >= a) & (pi <= b)).sum())
    return worst      # must be >= -n

def make(P, us):
    """random g-zeros; f-zeros: some deleted, all moved a little, some superfluous ones; n := the defect that results (>=1)"""
    pi = np.sort(rng.uniform(-us, us, P))
    if rng.random() < .5: pi[P//3:P//3+4] = pi[P//3]              # a multiple zero
    drop = rng.choice(P, size=rng.integers(0, 4), replace=False)
    ze = np.delete(pi, drop) + rng.normal(0, .5*us/P, P-len(drop))
    ze = np.clip(ze, -us, us)
    ze = np.sort(np.concatenate([ze, rng.uniform(-us, us, rng.integers(0, 6))]))
    return pi, ze, max(1, -check_51(pi, ze))

worst_id, Srange, ns = 0, [9, -9], []
for trial in range(200):
    rho = 1.0; us = 1/64; P = int(rng.integers(8, 60))
    pi, ze, n = make(P, us); ns.append(n)
    # jump points
    pts = np.unique(np.concatenate([pi, ze]))
    d = 0; D = 0; removed = []; S = []
    for x in pts:
        d += (ze == x).sum() - (pi == x).sum()
        newD = max(D, d, 0)
        assert newD - D <= (ze == x).sum()                        # only zeros of f are removed, within their multiplicity
        removed += [x]*(newD - D); D = newD; S.append(D - d)
    zeta = list(ze)
    for x in removed: zeta.remove(x)
    zeta = np.array(zeta); S = np.array(S); Q = len(zeta)
    Srange = [min(Srange[0], S.min()), max(Srange[1], (S - n).max())]
    assert S.min() >= 0 and S.max() <= n and S[-1] == P - Q
    for u in list(rng.uniform(-1/16, 1/16, 5)) + [0.5*np.exp(1j*rng.uniform(0, 6.28)), (1/32)*np.exp(1j*rng.uniform(0, 6.28))]:
        lhs = np.log(np.abs(u-pi)).sum() - np.log(np.abs(u-zeta)).sum()
        edges = np.concatenate([pts, [us]])
        integ = (S*(np.log(np.abs(edges[1:]-u)) - np.log(np.abs(edges[:-1]-u)))).sum()     # S = 0 left of pts[0]
        rhs = (P-Q)*np.log(abs(u-us)) - integ
        worst_id = max(worst_id, abs(lhs-rhs))
print('defects n used:', sorted(set(ns)))
print('200 random configurations: S in [0,n] always; identity (2) error <= %.1e ; range check S-min %d, max(S-n) %d' % (worst_id, *Srange))

# Stein-Weiss, exact root computation
bad = 0
for trial in range(50):
    m = int(rng.integers(1, 8)); e = np.sort(rng.uniform(-1, 1, 2*m)); a, b = e[0::2], e[1::2]; lam = rng.uniform(.3, 4)
    # R(u)=prod(u-b)/prod(u-a) ; {log|R| > lam}: {R > e^lam} is a union of intervals (r_i,a_i), {R < -e^lam} of (a_i,r_i')
    pa, pb = np.poly(a), np.poly(b)
    r1 = np.sort(np.roots(pb - np.exp(lam)*pa).real); r2 = np.sort(np.roots(pb + np.exp(lam)*pa).real)
    meas = np.abs(a - r1).sum() + np.abs(r2 - a).sum()
    bad = max(bad, abs(meas - (b-a).sum()/np.sinh(lam)))
print('Stein-Weiss for 50 random unions of intervals: max error %.1e' % bad)
