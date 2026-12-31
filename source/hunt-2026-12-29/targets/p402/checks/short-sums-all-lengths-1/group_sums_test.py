"""Numerical illustration (floating point, no proof) of Theorem 3 and Theorem 1 for a real Schottky group in PSL(2,C) and in Isom(H^4)."""
import numpy as np
from schottky_test import generators

rng = np.random.default_rng(11)


def orbit(gens, z0, h0, hmin, hmax, d):
    """all (Z_g, eta_g) with hmin <= eta_g <= hmax, g reduced words; breadth first with arrays, words are extended on the left"""
    G = [(np.array(p), np.array(q), l, O) for p, q, l, O in gens]
    Z = np.array([z0])
    H = np.array([h0])
    last = np.array([-1])
    out = []
    while len(H):
        nZ, nH, nl = [], [], []
        for j, (p, q, l, O) in enumerate(G):
            m = last != (j ^ 1)
            v = Z[m] - q
            n = (v ** 2).sum(1) + H[m] ** 2
            nZ.append(p + l * (v / n[:, None]) @ O.T)
            nH.append(l * H[m] / n)
            nl.append(np.full(m.sum(), j))
        Z, H, last = np.concatenate(nZ), np.concatenate(nH), np.concatenate(nl)
        k = (H >= hmin) & (H <= hmax)
        out.append((Z[k], H[k]))
        k = H >= hmin / 30  # later letters on the left may change the height by a bounded factor only downwards on average
        Z, H, last = Z[k], H[k], last[k]
    return np.concatenate([a for a, _ in out]), np.concatenate([b for _, b in out])


def bump(x):  # smooth, support [1,2]
    y = np.zeros_like(x)
    m = (x > 1) & (x < 2)
    y[m] = np.exp(-1 / ((x[m] - 1) * (2 - x[m]))) * np.e ** 4
    return y


def run(name, gens, d, slist, Xlist):
    z0, h0 = np.full(d, 0.07), 0.8
    print(f"\n== {name}")
    s = min(slist)
    Z, H = orbit(gens, z0, h0, s, 2 * s, d)
    print(f"   Theorem 3, h=1 and h=0.1, s={s}: {len(H)} terms; |sum chi phi exp(iR(...))|/sum chi phi")
    Rs = [3, 10, 30, 100, 300, 1000]
    for h in (1.0, 0.1):
        c = Z[rng.integers(len(Z))]
        w = bump(H / s) * np.exp(-((Z - c) ** 2).sum(1) / h ** 2)
        for kind, ph in (("R t", (H / s) ** 2), ("R t^2", (H / s) ** 4), ("R v_1 t", (Z - c)[:, 0] / h * (H / s) ** 2),
                         ("R v_1", (Z - c)[:, 0] / h)):
            print(f"   h={h:4} P={kind:8s} R={Rs}:", np.round([abs((w * np.exp(1j * R * ph)).sum()) / w.sum() for R in Rs], 4),
                  f"  (N^-1/2 = {(w ** 2).sum() ** 0.5 / w.sum():.4f})")
    print("   Theorem 1: o' = (0.07,..;0.8), o = (0,..;1); max over 4000 random T in [T0,2T0], T0 = X^(1/kappa)")
    for X in Xlist:
        Z, H = orbit(gens, z0, h0, 1e-2 / X, 10 / X, d)
        D = ((Z ** 2).sum(1) + H ** 2 + 1) / (2 * H)
        w = bump(D / X)
        L = np.log(D[w > 0] / X)
        w = w[w > 0]
        res = []
        for kap in (1, 0.5, 0.333, 0.25):
            T = X ** (1 / kap) * (1 + rng.random(4000))
            v = np.concatenate([np.abs(np.exp(1j * np.outer(t, L)) @ w) for t in np.array_split(T, 40)]) / w.sum()
            res.append((round(v.max(), 4), round(float(np.sqrt((v ** 2).mean())), 4)))
        print(f"   X={X}: {len(w)} terms; (max, rms) for kappa=1,1/2,1/3,1/4:", *[f"({a:.4f},{b:.4f})" for a, b in res],
              f" N^-1/2 = {(w ** 2).sum() ** 0.5 / w.sum():.4f}")


if __name__ == "__main__":
    c = np.array([[1.0, 0.1], [-0.9, 0.35], [0.25, 1.05], [-0.3, -1.0], [0.05, 0.1], [0.95, -0.95]])
    run("Schottky group in PSL(2,C)", generators(2, c, 0.40), 2, [2e-7], [100, 1000, 8000])
    V = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], float)
    V = V[[0, 7, 1, 6, 2, 5, 3, 4]] * 0.6 + 0.06 * np.random.default_rng(402).normal(size=(8, 3))
    run("Schottky group in Isom(H^4)", generators(3, V, 0.50), 3, [2e-5], [30, 200, 1000])
