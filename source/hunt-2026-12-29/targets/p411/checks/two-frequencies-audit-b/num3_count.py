"""Prop. 10.4 as used in Lemma 7.1: points (k1 w1, k2 w2) near sloped lines and curves, equal against independent frequencies."""
import numpy as np
g = (np.sqrt(5) - 1) / 2; w_ind = (g, np.sqrt(2) - 1); w_near = (g, (g + 1e-3 * np.sqrt(3)) % 1); w_eq = (g, g)
def maxcount(w, L, eta, curves):
    k = np.arange(-L, L + 1); X = np.sort((k * w[0]) % 1); Y = np.sort((k * w[1]) % 1); best = 0
    for f in curves:
        lo = f(X) - eta; hi = f(X) + eta
        best = max(best, int(np.sum(np.searchsorted(Y, hi) - np.searchsorted(Y, lo))))
    return best
rng = np.random.default_rng(3)
for L in (100, 300, 1000, 3000, 10000):
    eta = max(1.0 * L ** -6., 1e-13)          # much thicker than L^-12 : gives MORE points; hypothesis tested below: no horizontal segment longer than .01/L
    out = []
    for name, w in (("independent", w_ind), ("near", w_near), ("equal", w_eq)):
        curves = []
        k = np.arange(-min(L, 60), min(L, 60) + 1)
        pts = np.array([((a * w[0]) % 1, (b * w[1]) % 1) for a in k[::3] for b in k[::3]])
        # lines through two points of the set (the worst lines), slopes a/b, and parabolas through three points
        for _ in range(4000):
            i, j, l = rng.integers(0, len(pts), 3); p, q, r = pts[i], pts[j], pts[l]
            if min(abs(p[0] - q[0]), abs(q[0] - r[0]), abs(p[0] - r[0])) < 1e-9: continue
            s = (q[1] - p[1]) / (q[0] - p[0])
            if abs(s) > 1e-9 and 2 * eta / abs(s) <= .01 / L: curves.append(lambda x, p=p, s=s: p[1] + s * (x - p[0]))
            c = np.polyfit([p[0], q[0], r[0]], [p[1], q[1], r[1]], 2)
            if abs(c[0]) > 0 and 2 * np.sqrt(2 * eta / abs(c[0])) <= .01 / L: curves.append(lambda x, c=c: np.polyval(c, x))
        for a, b in ((1, 1), (1, -1), (1, 2), (2, 1), (1, 3)):
            for t in (0, .5, 1.): curves.append(lambda x, a=a, b=b, t=t: a / b * x + (t if a * b < 0 else 0))
        out.append(f"{name}: {maxcount(w, L, eta, curves)}")
    print("L =", L, " L^0.7 =", round(L ** .7), " L =", L, " | largest count found:", "; ".join(out))
