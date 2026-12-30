"""Lemma 4.4 (integrated form) and Lemma 4.3(b) on random polygonal curves in the true geometry of the note (B=2, m=4), including curves
which leave the ball |Q|<r_1, run to other zeros of single locks and come back.  Also the second alternative of Lemma 4.4 (f > -4).
Evidence only.  All ratios must be >= 1 (4.4), and (excess)/(delta^2) bounded (4.3(b))."""
import numpy as np, time, sys
from scipy.integrate import quad
from scipy.optimize import brentq
from true_geometry import Model, R

rng = np.random.default_rng(11)
B, m, mu, eps0, lock = 2, 4, 1e-3, 1e-7, (float(sys.argv[1]) if len(sys.argv) > 1 else 1e-4)
nan = [0, 0]
M = Model(B, m, mu, eps0, lock)
d = M.nv + 3
r1 = np.pi / (16 * (B + 1))
lam_min = np.linalg.eigvalsh(M.k @ M.k.T)[0]
cst = np.sqrt(lock * 4.0 ** (-8 * (B + 1)) * 4 / np.pi ** 2 * lam_min)


def vpi(q, f):
    c = mu * (1 + eps0 * f) * np.sin(q) ** 2
    return 0.0 if c == 0 else brentq(lambda u: 10 * u * u - c * (1 - u * u) * (1 - 9 * u * u) ** 3, 0, 1 / 6)


def SS(q0, q1, f):
    return quad(lambda q: vpi(q, f), q0, q1, limit=200, epsabs=1e-13)[0]


def C(Q):
    return 0.5 * cst * min(np.linalg.norm(Q), r1) ** 2


GX, GW = np.polynomial.legendre.leggauss(3)
t0 = time.time()
worst = np.inf
nc = 0
ncmax = int(sys.argv[2]) if len(sys.argv) > 2 else 60
while time.time() - t0 < 240 and nc < ncmax:
    nc += 1
    nseg = rng.integers(1, 4)
    pts = []
    for i in range(nseg + 1):
        Q = rng.normal(size=M.nv); Q *= rng.choice([rng.uniform(0, r1), rng.uniform(0, 4)]) / np.linalg.norm(Q)
        X = rng.normal(size=2) * rng.uniform(0, 1) * 5
        pts.append(np.concatenate([Q, X, [rng.uniform(-3, 3)]]))
    th = rng.uniform(0, 2 * np.pi)
    e = np.array([np.cos(th), np.sin(th)])
    Ltot = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        for s0 in np.linspace(0, 1, 5)[:-1]:
            for gx, gw in zip(GX, GW):
                t = s0 + (gx + 1) / 8
                Ltot += gw / 8 * M.L(a + t * (b - a), b - a)[0]
    exc = Ltot - R * e @ (pts[-1][M.nv:M.nv + 2] - pts[0][M.nv:M.nv + 2])
    rhs = abs(SS(pts[0][-1], pts[-1][-1], -4.0)) + abs(C(pts[-1][:M.nv]) - C(pts[0][:M.nv]))
    if not np.isfinite(exc):
        nan[0] += 1
        continue
    worst = min(worst, exc / rhs)
print(f"Lemma 4.4, f=-4: {nc} random polygonal curves, min excess/(right side) = {worst:.3f} (must be >= 1)")

# the sharp situation: curves which almost follow the subsolution: X' = R e, q' = 20 vpi, Q=0, near a point with 2 psi = 0 or pi
Yc = M.Y @ M.C
Ty = Yc[:, M.nv:]
for name, ph in (("2psi=pi (cheapest place)", np.pi / 2), ("2psi=0 (most expensive place)", 0.0)):
    X0 = np.linalg.solve(Ty, np.array([ph, ph]))
    res = []
    for th in np.linspace(0, 2 * np.pi, 7)[:-1]:
        e = np.array([np.cos(th), np.sin(th)])
        A = M.parts(np.concatenate([np.zeros(M.nv), R * e]), 0.0, np.concatenate([np.zeros(M.nv), X0, [1.0]]))[2]
        fcos = (A * np.cos(2 * ph)).sum()
        f = max(-4.0, fcos - 1e-3)
        # integrate the excess density along q from pi/2 to pi-0.05 with frozen X (time of the crossing << 1/kappa is not true for m=4, so X is frozen)
        val = 0.0
        g, w = np.polynomial.legendre.leggauss(12)
        qa, qb = np.pi / 2, np.pi - 0.05
        for gi, wi in zip(g, w):
            q = 0.5 * (qa + qb) + 0.5 * (qb - qa) * gi
            vp = vpi(q, fcos)
            mPp = (((1 - (vp + 1e-6) ** 2) * (1 - 9 * (vp + 1e-6) ** 2) ** 3) - ((1 - (vp - 1e-6) ** 2) * (1 - 9 * (vp - 1e-6) ** 2) ** 3)) / 2e-6
            qd = 20 * vp - mu * mPp * (1 + eps0 * fcos) * np.sin(q) ** 2
            v = np.concatenate([np.zeros(M.nv), R * e, [qd]])
            Lx = M.L(np.concatenate([np.zeros(M.nv), X0, [q]]), v)[0]
            val += wi * 0.5 * (qb - qa) * (Lx - R * R) / qd
        res.append((val - SS(qa, qb, f)) / (eps0 * np.sqrt(mu)))
    print(f"{name}: (excess - S_f difference)/(eps0 sqrt mu) for 6 directions:", " ".join(f"{r:.2e}" for r in res), "(must be >= 0, and ~ 1e-3*0.3)")

# Lemma 4.3(b)
mx = 0.0
for n in range(40):
    dl = 10 ** rng.uniform(-2, 0.3)
    s = rng.uniform(0, 1)
    Q = rng.normal(size=M.nv); Q *= dl * s / np.linalg.norm(Q)
    q = dl * (1 - s) * rng.choice([-1, 1])
    X = rng.normal(size=2)
    th = rng.uniform(0, 2 * np.pi); e = np.array([np.cos(th), np.sin(th)])
    a = np.concatenate([Q, X, [q]]); b = np.concatenate([0 * Q, X + e, [0.0]])
    for (p0, p1) in ((a, b), (np.concatenate([0 * Q, X - e, [0.0]]), a)):
        ex = sum(gw / 2 * M.L(p0 + (gx + 1) / 2 * (p1 - p0), p1 - p0)[0] for gx, gw in zip(GX, GW)) - R
        if not np.isfinite(ex):
            nan[1] += 1
            continue
        mx = max(mx, ex / dl ** 2)
print(f"Lemma 4.3(b): max excess/delta^2 = {mx:.4f} (bounded by an absolute constant; R/2+... = {R/2:.4f}+O(mu))")
print(f"lock={lock}: samples without a value of L (iteration failed): {nan[0]} of {nc} curves in 4.4, {nan[1]} of 80 paths in 4.3(b)")
