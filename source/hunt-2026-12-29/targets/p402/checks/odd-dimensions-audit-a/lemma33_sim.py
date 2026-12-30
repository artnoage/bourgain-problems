# Lemma 3.3 end to end in M_2(R): given G_t = tI + r E_t (E_t bounded, otherwise arbitrary), build the approximation of t t1 I
# of the proof (parts (a),(b),(c)) with an LP for the convex combination, and measure error / r^2.
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(5)
t0 = 1 / 26
def test(kind, r):
    q = 5; grid = t0 * np.arange(0, q * q + 1) / (q * q)
    cache = {}
    A = rng.normal(size=(2, 2)); A /= np.linalg.norm(A, 2)
    def E(t):
        key = round(t * 1e12)
        if key not in cache:
            N = rng.uniform(-1, 1, (2, 2)); N /= max(1, np.linalg.norm(N, 2))
            if kind == "random": cache[key] = N
            if kind == "linear": cache[key] = A * (t / t0)
            if kind == "linear+noise": cache[key] = A * (t / t0) + 1e-3 * N
            if kind == "tlogt": cache[key] = A * (t * np.log(max(t, 1e-30)) / t0 / 5)       # Leibniz-exact, not additive
        return cache[key]
    G = lambda t: t * np.eye(2) + r * E(t)
    D, H = [], []
    pts = list(grid)
    for i in range(len(pts)):
        for j in range(i, len(pts) - i):
            if pts[i] + pts[j] <= t0 + 1e-15:
                D.append(E(pts[i]) + E(pts[j]) - E(pts[i] + pts[j])); H.append(G(pts[i]) + G(pts[j]) - G(pts[i] + pts[j]))
    for i in range(len(pts)):
        for j in range(i, len(pts)):
            a, b = pts[i], pts[j]
            D.append(a * E(b) + b * E(a) - E(a * b)); H.append(G(a) @ G(b) - G(a * b))
    Dm = np.array(D).reshape(len(D), 4).T
    worst = 0; gauge = 0; terms = 0
    # t,t1 on the grid with t,t1 <= t0^2 (grid step is t0/25 = 1.04*t0^2, so add the points u*t0^2 through products)
    for u in (0.3, 0.7, 1.0):
        for u1 in (0.5, 1.0):
            t, t1 = u * t0 ** 2, u1 * t0 ** 2
            # add the D-matrices that involve t, t1 (halvings/doublings and Leibniz with t0)
            extraD, extraH = [], []
            for x in (t, t1):
                y = x
                while 2 * y <= t0:
                    extraD.append(2 * E(y) - E(2 * y)); extraH.append(2 * G(y) - G(2 * y)); y *= 2
                extraD.append(E(y) + E(t0 - y) - E(t0)); extraH.append(G(y) + G(t0 - y) - G(t0))
                yy = t0 - y
                for _ in range(40):
                    if yy <= t0 / 2: extraD.append(2 * E(yy) - E(2 * yy)); extraH.append(2 * G(yy) - G(2 * yy)); yy *= 2
                    else: extraD.append(E(yy) + E(t0 - yy) - E(t0)); extraH.append(G(yy) + G(t0 - yy) - G(t0)); yy = t0 - yy
            M = np.concatenate([Dm, np.array(extraD).reshape(-1, 4).T], 1); HH = H + extraH
            target = (t1 * E(t) + t * E(t1)).reshape(4)
            n = M.shape[1]
            res = linprog(np.ones(2 * n), A_eq=np.concatenate([M, -M], 1), b_eq=target, method="highs-ds")
            c = res.x[:n] - res.x[n:]; tot = np.abs(c).sum(); gauge = max(gauge, tot / t0)      # must be <= 1
            idx = np.nonzero(np.abs(c) > 1e-15)[0]; terms = max(terms, len(idx))
            corr = sum(np.sign(c[i]) * G(abs(c[i])) @ HH[i] for i in idx) if len(idx) else 0
            err = np.linalg.norm(G(t1) @ G(t) - corr - t1 * t * np.eye(2), 2)
            worst = max(worst, err / r ** 2)
    return worst, gauge, terms
for kind in ("random", "linear", "linear+noise", "tlogt"):
    for r in (1e-2, 1e-4, 1e-6):
        w, g, k = test(kind, r)
        print(f"{kind:13s} r={r:g}: max error/r^2 = {w:.3f};  gauge of t1E_t+tE_t1 in units t0*K: {g:.3f} (proof: <=1);  terms {k} (<=D+1=5)")
