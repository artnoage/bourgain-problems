"""Numerical test of Lemma 14.1(ii) and Corollary 14.2 (evidence only, not proof).

v1 = sin 2pi x + 0.5 sin 6pi x   (odd, type II), normalized by its maximum
v2 = sin 2pi x + 0.5 sin 4pi x   (odd, not type II), normalized by its maximum

A. Which lines y = eps*a*x + c with E = 0 make v(x)+s*v(y) vanish identically?  Expected: exactly G_s.
B. two-sided bound (14.1):  max_{[0,1]}|f_kappa| / d(kappa)  for random kappa, and for kappa close to resonance.
C. sublevel sets: |{t : |f| < delta*o_s}| for lines close to resonance (z = 1e-2 ... 1e-10): should not depend on z.
"""
import numpy as np
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(1)
tp = 2*np.pi


def make(kind):
    raw = (lambda x: np.sin(tp*x)+0.5*np.sin(3*tp*x)) if kind == 1 else (lambda x: np.sin(tp*x)+0.5*np.sin(2*tp*x))
    xs = np.linspace(0, 1, 200001)
    A = np.abs(raw(xs)).max()
    return lambda x: raw(x)/A


# group elements (eps, c, chi)
G = {1: [(1, 0.0, 1), (1, 0.5, -1), (-1, 0.0, -1), (-1, 0.5, 1)],
     2: [(1, 0.0, 1), (-1, 0.0, -1)]}


def dist(a):
    return np.abs(a-np.round(a))


t = np.linspace(0, 1, 4001)
for kind in (1, 2):
    v = make(kind)
    print(f"=== v{kind} ===")
    for (e, c, chi) in G[kind]:
        print("  symmetry check", (e, c, chi), "max|v(Tx)-chi v(x)| =", np.abs(v(e*t+c)-chi*v(t)).max())
    # A: scan slopes and offsets
    xs = np.linspace(0, 1, 801)[:-1]
    for s in (1, -1):
        zeros = []
        for eps in (1, -1):
            for c in np.arange(0, 1, 1/360):
                val = np.abs(v(xs)+s*v(eps*xs+c)).max()
                if val < 1e-9:
                    zeros.append((eps, round(c, 6)))
        expect = [(e, c) for (e, c, chi) in G[kind] if chi == -s]
        # other slopes: minimum over c of max|f| on a long line
        m = np.inf
        tl = np.linspace(0, 12, 4001)
        for a in (0.25, 1/3, 0.5, 2/3, 0.75, 0.9, 1.5, 2, 3, 4):
            for sg in (1, -1):
                for c in np.arange(0, 1, 1/40):
                    m = min(m, np.abs(v(tl)+s*v(sg*a*tl+c)).max())
        print(f"  s={s:+d}: exact resonances found {zeros}; expected from G_s: {expect}; "
              f"smallest max|f| for |slope| != 1: {m:.3f}")
    # B
    for s in (1, -1):
        Gs = [(e, c) for (e, c, chi) in G[kind] if chi == -s]
        lo, hi = np.inf, 0
        lo_r, hi_r = np.inf, 0
        for trial in range(20000):
            near = trial % 2 == 1
            x0 = rng.random()
            mu1 = rng.uniform(1/8, 8)*rng.choice([-1, 1])
            if near:
                e, c = Gs[rng.integers(len(Gs))]
                z = 10**rng.uniform(-9, -1)
                w = rng.uniform(-1, 1, 3)
                w /= np.abs(w).max()
                d0, nu, E = z*w
                mu2 = e*mu1+nu
                y0 = e*x0+c+d0
            else:
                mu2 = rng.uniform(-8, 8)
                y0 = rng.random()
                E = rng.uniform(-3, 3)
            f = v(x0+mu1*t)+s*v(y0+mu2*t)-E
            # d(kappa)
            best = np.inf
            for (e, c) in Gs:
                d0_ = y0-e*x0-c
                q = np.round(d0_)
                best = min(best, max(abs(d0_-q), abs(mu2-e*mu1)))
            dk = min(1, max(abs(E), best))
            r = np.abs(f).max()/dk
            if near:
                lo, hi = min(lo, r), max(hi, r)
            else:
                lo_r, hi_r = min(lo_r, r), max(hi_r, r)
        print(f"  s={s:+d}: max|f|/d(kappa): near resonance in [{lo:.3f},{hi:.3f}]; random kappa in [{lo_r:.3f},{hi_r:.3f}]")
    # C
    s = 1
    print("  C: measure of {|f| < delta*o_s}, line y = -x + d(t), E = Ehat*z, s=+1")
    tt = np.linspace(0, 1, 400001)
    for z in (1e-2, 1e-4, 1e-6, 1e-8):
        x = 0.137+1.3*tt
        d = z*(0.4+0.6*tt)
        y = -x+d
        E = 0.3*z
        f = v(x)+s*v(y)-E
        ob = np.full_like(tt, np.inf)
        for (e, c, chi) in G[kind]:
            if chi == -s:
                ob = np.minimum(ob, dist(y-e*x-c))
        ob = np.minimum(1, np.maximum(abs(E), ob))
        print("    z=%.0e  " % z, "  ".join(f"delta={de:g}: {np.mean(np.abs(f) < de*ob):.2e}" for de in (1, 1e-1, 1e-2, 1e-3)))
