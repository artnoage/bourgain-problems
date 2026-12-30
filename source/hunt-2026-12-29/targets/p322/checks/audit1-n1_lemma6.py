"""UNCONDITIONAL-v1.md, Section 4: adversarial tests of Lemma 6 and Corollary 7 (independent code).
Lemma 6:  sin(th(a)-th(b)) sin(th(a')-th(b')) <= (b-a)(b'-a')/((a-a')(b'-b))   if th(a')-th(b') < pi.
Stronger statement inside its proof (cross-ratio form, equality for one pole):
          sin(C-B) sin D <= Q sin B sin(D-C),  B = th(b)-th(b'), C = th(a)-th(b'), D = th(a')-th(b').
Doubles for the search, 60 digits (mpmath) for the worst cases."""
import numpy as np
import mpmath as mp

PI = np.pi
rng = np.random.default_rng(20261230)


def theta_all(v, E):
    """v: (j, m) potentials, E: (r, m) energies -> theta_j (r, m), last site only; start angle 0"""
    t = np.zeros(E.shape)
    for x in v:
        k = np.floor((t + PI / 2) / PI)
        t0 = t - k * PI
        t = np.arctan2(np.maximum(np.cos(t0), 0.0), (E - x) * np.cos(t0) - np.sin(t0)) + k * PI
    return t


def theta_mp(v, E):
    t = mp.mpf(0)
    for x in v:
        k = mp.floor((t + mp.pi / 2) / mp.pi)
        t0 = t - k * mp.pi
        t = mp.atan2(mp.cos(t0), (E - x) * mp.cos(t0) - mp.sin(t0)) + k * mp.pi
    return t


def quotients(v, a1, a, b, b1):
    th = theta_all(v, np.array([a1, a, b, b1]))
    D, C, B = th[0] - th[3], th[1] - th[3], th[2] - th[3]
    Q = (b - a) * (b1 - a1) / ((a - a1) * (b1 - b))
    ok = D < PI
    q1 = np.sin(C - B) * np.sin(D) / Q
    q2 = np.sin(C - B) * np.sin(D) / (Q * np.sin(B) * np.sin(D - C))
    return ok, D, q1, q2


# ---------- random search -----------------------------------------------------------------------------------------
m = 200000
tot, worst1, worst2, susp = 0, 0, 0, []
for rep in range(40):
    j = int(rng.integers(1, 60))
    lam = rng.choice([0.05, 0.1, 0.25, 0.5, 1.0, 3.0])
    kind = rep % 4
    v = lam * rng.choice([-1, 1], (j, m)) if kind < 2 else (rng.uniform(-lam, lam, (j, m)) if kind == 2 else np.full((j, m), lam))
    m0 = rng.uniform(-3 - lam, 3 + lam, m) if rep % 2 else (2 + lam) + rng.normal(size=m) * 10.0 ** rng.uniform(-4, 0, m)
    L = 10.0 ** rng.uniform(-9, 1, m)
    cut = np.sort(rng.random((2, m)), axis=0) if rep % 3 else np.sort(rng.beta(.2, .2, (2, m)), axis=0)
    a1, b1 = m0 - L / 2, m0 + L / 2
    a, b = a1 + L * cut[0], a1 + L * cut[1]
    good = (a > a1) & (b > a) & (b1 > b)
    ok, D, q1, q2 = quotients(v, a1, a, b, b1)
    ok &= good & (D > 1e-6)
    tot += ok.sum()
    q1, q2 = np.where(ok, q1, 0), np.where(ok & np.isfinite(q2), q2, 0)
    worst1 = max(worst1, q1.max())
    i = np.argsort(-q2)[:3]
    for ii in i:
        susp.append((q2[ii], v[:, ii].copy(), a1[ii], a[ii], b[ii], b1[ii]))
print(f'Lemma 6: {tot} admissible random cases; largest LHS/RHS = {worst1:.6f} (must be <= 1)')
susp.sort(key=lambda s: -s[0])
mp.mp.dps = 60
w = 0
for s in susp[:60]:
    th = [theta_mp([mp.mpf(float(x)) for x in s[1]], mp.mpf(float(e))) for e in s[2:]]
    D, C, B = th[0] - th[3], th[1] - th[3], th[2] - th[3]
    a1, a, b, b1 = [mp.mpf(float(e)) for e in s[2:]]
    Q = (b - a) * (b1 - a1) / ((a - a1) * (b1 - b))
    q = mp.sin(C - B) * mp.sin(D) / (Q * mp.sin(B) * mp.sin(D - C))
    w = max(w, q)
print(f'cross-ratio form: the 60 largest double-precision quotients (up to {susp[0][0]:.6f}) recomputed with 60 digits: largest {mp.nstr(w, 15)} (must be <= 1)')

# ---------- hill climbing: is the constant 1 attained, is it exceeded? ---------------------------------------------
best = 0
for start in range(300):
    j = int(rng.integers(1, 30))
    v = 0.25 * rng.choice([-1.0, 1.0], j)
    x = np.array([rng.uniform(-2.3, 2.3), *(10.0 ** rng.uniform(-4, 0, 3))])   # a', gaps
    def val(x):
        e = np.cumsum(x)
        th = theta_all(v[:, None], e[:, None])[:, 0]
        D, C, B = th[0] - th[3], th[1] - th[3], th[2] - th[3]
        if D >= PI or D < 1e-5:
            return -1
        return np.sin(C - B) * np.sin(D) * (e[1] - e[0]) * (e[3] - e[2]) / ((e[2] - e[1]) * (e[3] - e[0]))
    f = val(x)
    st = 0.3
    for it in range(400):
        y = x.copy()
        y[0] += st * rng.normal() * x[1:].sum()
        y[1:] *= np.exp(st * rng.normal(size=3))
        g = val(y)
        if g > f:
            x, f = y, g
        else:
            st = max(st * .985, 1e-3)
    best = max(best, f)
print(f'hill climbing, 300 starts: largest LHS/RHS = {best:.9f} (must be <= 1)')

# ---------- Corollary 7 with the smallest admissible C_1 = 80 and other values, gap(I) = 1/4 exactly --------------
for C1 in (80, 200, 1000):
    mn, cases, big = 9, 0, 0
    for rep in range(12):
        mm = 20000
        j = int(rng.integers(1, 70))
        lam = rng.choice([0.05, 0.1, 0.25])
        v = lam * rng.choice([-1, 1], (j, mm)) if rep % 3 else np.full((j, mm), lam)
        c = rng.uniform(-3, 3, mm) if rep % 2 else (2 + lam) + rng.normal(size=mm) * 10.0 ** rng.uniform(-3, 0, mm)
        gap = lambda half: (lambda t: t[0] - t[1])(theta_all(v, np.array([c - half, c + half])))
        lo, hi = np.full(mm, 1e-12), np.full(mm, 50.0)
        ok = (gap(hi) >= .25) & (gap(lo) < .25)
        for _ in range(60):
            mid = np.sqrt(lo * hi)
            g = gap(mid) >= .25
            hi, lo = np.where(g, mid, hi), np.where(g, lo, mid)
        ok &= hi > 1e-9
        G = gap(hi * (1 + 2 * C1))
        cases += ok.sum()
        big += (G[ok] >= PI).sum()
        mn = min(mn, (G[ok] - (PI - 20 / C1)).min())
    print(f'Corollary 7, C1={C1}: {cases} cases (gap for I = 1/4), of which gap(I\') >= pi: {big}; smallest gap(I\')-(pi-20/C1) = {mn:.5f} (must be >= 0)')
