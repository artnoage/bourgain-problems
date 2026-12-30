"""Second proof of Case 2 (interval across the edge), numerical test of its two new ingredients.
 L4') for e in K_*, E possibly OUTSIDE K_*:  sup_x |h_E - h_e| <= C kappa_e(|E-e|) log(1/|E-e|),  kappa_e from nu_e ONLY.
 H)   h_E(x) = P( x_k - y_k -> pi ),  x_k, y_k = orbits of x and 0 at the energy E (Monte Carlo).
 D)   conclusion: P(max_{j<=n} Delta_j(I) >= 1/4) <= 2( n (N(b')-N(a')) + sup|h_a'-h_b'| ) for b' > E_* > a' (Monte Carlo)."""
import sys
import numpy as np
sys.path.insert(0, '..')
from chk_common import *

rng = np.random.default_rng(3)
x = np.linspace(0, PI, 40001)


def kap(h, t):
    return np.max(h(x + t) - h(x))


print("L4'  ratio sup|h_E-h_e| / (kappa_e(d) log 1/d), e = E_* - s d, E = e + d")
for lam in (0.1, 0.2):
    Es = 2 + lam
    for d in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
        out = []
        for s in (0.0, 0.1, 0.5, 0.9, 1.0):
            e = Es - s * d
            E = e + d
            he, hE = Hfun(lam, e, grid=1 << 17, iters=100000), Hfun(lam, E, grid=1 << 17, iters=100000)
            out.append(np.max(np.abs(he(x) - hE(x))) / (kap(he, d) * np.log(1 / d)))
        print(f'  lam={lam} d={d:.0e}: ' + ' '.join(f'{o:.3f}' for o in out), flush=True)


def step(t, E, v):
    k = np.floor((t + PI / 2) / PI)
    t0 = t - k * PI
    return np.arctan2(np.maximum(np.cos(t0), 0), (E - v) * np.cos(t0) - np.sin(t0)) + k * PI


print('H    h_E(x) against P(x_k-y_k -> pi), 10^6 samples, k = 400')
for lam, E in [(0.1, 2.1), (0.1, 2.11), (0.2, 2.25), (0.1, 1.0)]:
    hE = Hfun(lam, E, grid=1 << 17, iters=100000)
    for x0 in (0.5, 1.0, 1.3):
        R = 10 ** 6
        X, Y = np.full(R, x0), np.zeros(R)
        for k in range(400):
            v = lam * rng.choice([-1.0, 1.0], R)
            X, Y = step(X, E, v), step(Y, E, v)
        u = X - Y
        print(f'  lam={lam} E={E} x={x0}: h={float(hE(np.array([x0]))[0]):.4f}  P={np.mean(u > PI/2):.4f}  undecided {np.mean((np.sin(u) > 1e-3)):.1e}', flush=True)

print('D    interval across the edge')
for lam, a, d, n, R in [(0.1, 2.0999, 1e-5, 4000, 20000), (0.1, 2.099995, 1e-5, 4000, 20000), (0.2, 2.1999, 1e-5, 4000, 20000)]:
    b = a + d
    C1 = 80.0
    while True:
        a1, b1 = a - C1 * d, b + C1 * d
        ha = Hfun(lam, a1, grid=1 << 17, iters=100000)
        if kap(ha, 20 / C1) <= .5:
            break
        C1 *= 1.5
    hb = Hfun(lam, b1, grid=1 << 17, iters=100000)
    om = np.max(np.abs(ha(x) - hb(x)))
    t = np.zeros((4, R))
    E = np.array([a1, a, b, b1])[:, None]
    mx, bad = np.zeros(R), 0
    for j in range(n):
        v = lam * rng.choice([-1.0, 1.0], R)
        t = step(t, E, v)
        D = t[1] - t[2]
        bad += int(np.sum((D >= .25) & (ha(t[0]) - ha(t[3]) < .5 - 1e-6)))
        mx = np.maximum(mx, D)
    print(f"  lam={lam} I=[{a},{b:.6f}] I'=[{a1:.5f},{b1:.5f}] (E_*={2+lam}): P(max Delta>=1/4)={np.mean(mx>=.25):.4f} <= {2*(n*(hb.N-ha.N)+om):.4f}; inclusion violated {bad}", flush=True)
