#!/usr/bin/env python3
"""NOT a proof.  Mechanism in V_1 (dimension m+2, i.e. infinitely strong locks): L = |x'|^2/2 + w sum_j (1-cos A_j)(1-cos B_j),
own matrices.  Newton for the discrete action from the polygon (15.25) to a critical point with all pivots positive definite.
Question: does the orbit follow the polygon (so that the direction of x' and J_38 drift), and how does it depend on w?"""
import sys, io, contextlib, time
import numpy as np
from fractions import Fraction as Fr
with contextlib.redirect_stdout(io.StringIO()):
    import my_check_C as C
    from my_check_lemma151 import active, modes_E, v_vec
    from my_check_156 import theta

def setup(m):
    E = modes_E(m); pos = {n: i for i, n in enumerate(E)}; nE = len(E)
    per, named, tent, bad = active(m)
    def vec(k):
        v = np.zeros(nE)
        for n, x in k.items(): v[pos[n]] = float(x)
        return v
    gens = [vec(v_vec(m, 1, [0] * (m + 1)))]
    for j in range(m + 1):
        y = [0] * (m + 1); y[j] = 1
        gens.append(vec(v_vec(m, 0, y)))
    B, _ = np.linalg.qr(np.array(gens).T)
    A = np.array([vec(tent[('A', j)]) for j in range(m + 1)]) @ B
    Bm = np.array([vec(tent[('B', j)]) for j in range(m + 1)]) @ B
    P = np.array([vec(tent[('P', j)]) for j in range(m + 1)]) @ B
    Mm = np.array([vec(tent[('M', j)]) for j in range(m + 1)]) @ B
    s1 = max(np.abs(P - A - Bm).max(), 0); s2 = min(np.abs(Mm - A + Bm).max(), np.abs(Mm + A - Bm).max())
    assert s1 < 1e-9 and s2 < 1e-9, (s1, s2)
    NN = 2 ** (m - 1)
    vs = [vec(v_vec(m, 1, theta(Fr(i, 2 ** m), m)[:m + 1])) @ B for i in range(NN + 1)]
    e38 = np.zeros(nE); e38[pos[38]] = 1
    return A, Bm, np.array(vs), e38 @ B

def run(m, w, q, h, verbose=True):
    A, Bm, vs, e38 = setup(m)
    d = A.shape[1]; NN = len(vs) - 1
    g = [np.zeros(d)]
    for i in range(NN + 1): g.append(g[-1] + 2 * np.pi * 2 ** m * q * vs[i])
    g = np.array(g); lens = np.linalg.norm(np.diff(g, axis=0), axis=1); L = lens.sum(); T = L / 0.5
    M = int(np.ceil(T / h)); h = T / M
    cum = np.concatenate([[0], np.cumsum(lens)]); s = np.linspace(0, L, M + 1)
    idx = np.clip(np.searchsorted(cum, s, side='right') - 1, 0, NN)
    X = g[idx] + ((s - cum[idx]) / lens[idx])[:, None] * (g[idx + 1] - g[idx])
    vhat = vs / np.linalg.norm(vs, axis=1)[:, None]
    dv = np.linalg.norm(np.diff(vhat, axis=0), axis=1)
    def V(X):
        a = X @ A.T; b = X @ Bm.T
        return a, b, ((1 - np.cos(a)) * (1 - np.cos(b))).sum(1) * w
    def act(X):
        # action relative to the straight reference |x'|^2/2 of the polygon, computed with differences to keep digits
        D = np.diff(X, axis=0)
        return (D ** 2).sum() / (2 * h) + h * V(X[1:-1])[2].sum()
    def grad(X):
        a, b, _ = V(X[1:-1])
        G = (2 * X[1:-1] - X[:-2] - X[2:]) / h + h * w * ((np.sin(a) * (1 - np.cos(b))) @ A + ((1 - np.cos(a)) * np.sin(b)) @ Bm)
        return a, b, G
    S = act(X); S0 = S; a, b, G = grad(X); nb = M - 1; eye = np.eye(d)
    for it in range(80):
        Haa = np.cos(a) * (1 - np.cos(b)); Hbb = (1 - np.cos(a)) * np.cos(b); Hab = np.sin(a) * np.sin(b)
        Hs = h * w * (np.einsum('nj,ja,jb->nab', Haa, A, A) + np.einsum('nj,ja,jb->nab', Hbb, Bm, Bm)
                      + np.einsum('nj,ja,jb->nab', Hab, A, Bm) + np.einsum('nj,ja,jb->nab', Hab, Bm, A))
        Hs += 2 / h * eye
        Sinv = np.empty((nb, d, d)); r = np.empty((nb, d)); pos = True; prev = None
        minpiv = 1e9
        for n in range(nb):
            D = Hs[n]; rhs = -G[n]
            if n: D = D - prev / h ** 2; rhs = rhs + prev @ r[n - 1] / h
            ew, ev = np.linalg.eigh(D)
            minpiv = min(minpiv, ew[0] * h)
            if ew[0] <= 0: pos = False; ew = np.maximum(np.abs(ew), 1e-2 / h)
            prev = (ev / ew) @ ev.T; Sinv[n] = prev; r[n] = rhs
        dx = np.empty((nb, d)); dx[-1] = Sinv[-1] @ r[-1]
        for n in range(nb - 2, -1, -1): dx[n] = Sinv[n] @ (r[n] + dx[n + 1] / h)
        big = max(np.abs(dx @ A.T).max(), np.abs(dx @ Bm.T).max()); t = min(1., 1. / big)
        while True:
            Xn = X.copy(); Xn[1:-1] += t * dx; Sn = act(Xn)
            if Sn <= S + 1e-9 * max(1, abs(S)) or t < 1e-6: break
            t /= 2
        X = Xn; S = Sn; a, b, G = grad(X); gn = np.sqrt((G ** 2).sum())
        if gn < 1e-9: break
    Pm = np.diff(X, axis=0) / h
    H = ((Pm[1:] + Pm[:-1]) ** 2).sum(1) / 8 - V(X[1:-1])[2]
    cornerdist = [np.linalg.norm(X - g[i], axis=1).min() for i in range(1, NN + 1)]
    mid = []
    for i in range(NN + 1):
        n = min(int((cum[i] + lens[i] / 2) / L * M), M - 1); p = Pm[n]
        mid.append((np.linalg.norm(p / np.linalg.norm(p) - vhat[i]), p @ e38, 0.5 * vhat[i] @ e38))
    err = max(x[0] for x in mid)
    print(f"m={m} dim={d} edges={NN+1} w={w:.2e} q={q} max|dv|={dv.max():.3f} w/max|dv|^2={w/dv.max()**2:.3g} T={T:.0f} steps={M} it={it+1} |grad|={gn:.1e} "
          f"posdef={pos} minpivot*h={minpiv:.3f} energy=[{H.min():.6f},{H.max():.6f}] action gain={S-S0:.4f}\n"
          f"     max distance from corners={max(cornerdist):.3f} (w^-1/2={w**-0.5:.1f}, edge length ~{lens.min():.0f}); max direction error in the middle of edges={err:.1e}; "
          f"p_38: first edge {mid[0][1]:.6f} (exp {mid[0][2]:.6f}), last edge {mid[-1][1]:.6f} (exp {mid[-1][2]:.6f})", flush=True)

if __name__ == '__main__':
    for m, w, q, h in ((1, 4., 1, .1), (1, 1., 1, .15), (1, .25, 1, .3), (1, .05, 2, .5), (2, 1., 1, .15), (2, .2, 1, .3), (2, .05, 2, .5), (2, .01, 2, 1.),
                       (3, .5, 1, .25), (3, .1, 1, .5), (3, .02, 2, 1.), (4, .2, 1, .4), (4, .05, 1, .7), (4, .01, 2, 1.5),
                       (5, .1, 1, .6), (5, .02, 1, 1.), (6, .05, 1, .8)):
        run(m, w, q, h)
