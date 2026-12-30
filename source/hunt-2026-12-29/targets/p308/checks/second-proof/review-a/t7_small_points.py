# (1) zeta at a port: with the diagonal entry V_x-E-i sigma_x of 1.1 and "v = the potential", (1.2) gives zeta_lit = E+i sigma+p^T G0 p,
#     while Lemma 2.1 uses zeta = E+p^T G0 p (q = xi-zeta).  (2) Z_w >= (1-omega_1)(1-2w/(pi h)-omega(h)) for random weights b.
# (3) reduction V -> 2E-V in Section 4: diag(V_C)-Z0[V] = -U(diag(2E-V_C)-Z0[2E-V])U.
import numpy as np
rng = np.random.default_rng(11)
m1 = m2 = 0
for t in range(300):
    n = 9; A = np.triu(rng.integers(0, 2, (n, n)), 1); A = (A + A.T).astype(float); E = rng.normal()
    V = rng.normal(size=n) * 2; s = np.r_[rng.uniform(.1, 1), rng.uniform(0, 1, n - 1) * rng.integers(0, 2, n - 1)]
    L = A + np.diag(V - E - 1j * s); G = np.linalg.inv(L); G0 = np.linalg.inv(L[1:, 1:]); p = A[1:, 0]
    z0 = E + p @ G0 @ p; q = 1 / G[0, 0]
    m1 = max(m1, abs(q - (V[0] - 1j * s[0] - z0)) / (1 + abs(q))); m2 = max(m2, abs(q - (V[0] - (z0 + 1j * s[0]))) / (1 + abs(q)))
print("(1) q = xi - zeta with zeta=E+p.G0p: err %.1e ; literal (1.2): q = c - (zeta+i sigma): err %.1e" % (m1, m2))
worst = 9
for t in range(3000):
    h = 1.; w = h * 10 ** rng.uniform(-4, np.log10(1 / 16)); g = np.unique(np.r_[0, 10 ** np.linspace(-7, 0, 400)]) * h
    dens = lambda k: np.where(rng.random(k) < rng.uniform(0, .3), rng.random(k), 1.)
    bl, br = dens(400), dens(400); w1 = rng.uniform(.01, .25); b2 = 1 - w1 * rng.random(); bl *= b2; br *= b2
    lens = np.diff(g); cum = np.cumsum((np.abs(1 - bl / b2) + np.abs(1 - br / b2)) * lens)
    om = max((cum / (2 * g[1:])).max(), 0); at = np.diff(np.arctan(g / w)) / np.pi; Z = ((bl + br) * at).sum()
    worst = min(worst, Z - (1 - w1) * (1 - 2 * w / (np.pi * h) - om))
print("(2) min of Z_w(only |v|<=h) - (1-omega_1)(1-2w/(pi h)-omega(h)) = %.2e (>=0 up to the grid)" % worst)
R = 3; n = 7; S = [(a, b) for a in range(-n, n + 1) for b in range(-n, n + 1)]; ix = {p: i for i, p in enumerate(S)}
A = np.zeros((len(S),) * 2)
for (a, b) in S:
    for q_ in ((a + 1, b), (a, b + 1)):
        if q_ in ix: A[ix[(a, b)], ix[q_]] = A[ix[q_], ix[(a, b)]] = 1
C = [i for i, p in enumerate(S) if max(map(abs, p)) <= R and not abs(p[0]) == abs(p[1]) == R]; O = [i for i in range(len(S)) if i not in set(C)]
U = np.array([(-1.) ** (a + b) for a, b in S]); err = 0
for t in range(20):
    E = rng.normal(); V = E - rng.uniform(.3, 3.9, len(S))
    def M(V): return np.diag(V[C]) - (E * np.eye(len(C)) - A[np.ix_(C, C)] + A[np.ix_(C, O)] @ np.linalg.solve(A[np.ix_(O, O)] + np.diag(V[O] - E), A[np.ix_(O, C)]))
    a_, b_ = M(V), -np.outer(U[C], U[C]) * M(2 * E - V); err = max(err, np.abs(a_ - b_).max() / np.abs(a_).max())
print("(3) relative error of the sign-flip identity = %.1e" % err)
