#!/usr/bin/env python3
"""NOT a proof: an orbit of the full reduced system on H = V_1 + V_2 (all active harmonics of 15.4, own matrices), with constant
coefficients: H = |p|^2/2 - V(x), V = W sum_{per}(1-cos k.x) + w sum_j [(1-cosA)+(1-cosB)-(1-cosP)/2-(1-cosM)/2].
Critical point of the discrete action  sum |x_{n+1}-x_n|^2/(2h) + h V(x_n)  (= orbit of the Stoermer-Verlet map), with
x_0 = g_0 = 0 and x_M = g_{N+1}, started from the polygon (15.25); Newton with block tridiagonal elimination.  If all pivots are
positive definite, the critical point is a strict local minimum.  Output: does the orbit turn from v_0 to v_N, J_38 etc."""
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
    N = [vec({n: 1 for n in E if C.cls(n) == (t, j)}) for j in range(m + 1) for t in 'rw'] + [vec({n: 1 for n in E if C.cls(n)[0] == 's'})]
    N += [vec({n: n % 2 for n in E}), vec({n: n / 44. for n in E}), vec({n: (n / 44.) ** 2 for n in E})]
    Q, _ = np.linalg.qr(np.array(N).T)
    # orthonormal basis of H = complement of N
    U, s, _ = np.linalg.svd(np.eye(nE) - Q @ Q.T)
    B = U[:, :nE - len(N)]
    Kp = np.array([vec(k) for k in per.values()]) @ B
    Kt = np.array([[vec(tent[(X, j)]) for X in 'ABPM'] for j in range(m + 1)]) @ B
    NN = 2 ** (m - 1)
    vs = []
    for i in range(NN + 1):
        th = theta(Fr(i, 2 ** m), m)
        vs.append(vec(v_vec(m, 1, th[:m + 1])) @ B)
    e38 = np.zeros(nE); e38[pos[38]] = 1
    return E, B, Kp, Kt.reshape(-1, B.shape[1]), np.array(vs), e38 @ B

def main(m, w, W, h, q):
    E, B, Kp, Kt, vs, e38 = setup(m)
    d = B.shape[1]; NN = len(vs) - 1
    K = np.vstack([Kp, Kt])
    c = np.concatenate([W * np.ones(len(Kp)), np.tile([w, w, -w / 2, -w / 2], m + 1)])
    g = [np.zeros(d)]
    for i in range(NN + 1): g.append(g[-1] + 2 * np.pi * 2 ** m * q * vs[i])
    g = np.array(g)
    lens = np.linalg.norm(np.diff(g, axis=0), axis=1)
    T = lens.sum() / 0.5
    M = int(np.ceil(T / h)); h = T / M
    s = np.linspace(0, lens.sum(), M + 1); cum = np.concatenate([[0], np.cumsum(lens)])
    idx = np.clip(np.searchsorted(cum, s, side='right') - 1, 0, NN)
    frac = (s - cum[idx]) / lens[idx]
    X0 = g[idx] + frac[:, None] * (g[idx + 1] - g[idx])
    X = X0.copy()
    print(f"m={m} dim H={d} harmonics={len(K)} N={NN} total length={lens.sum():.0f} T={T:.0f} steps={M} h={h:.3f} w={w} W={W} q={q}", flush=True)
    def grad(X):
        ph = X[1:-1] @ K.T
        G = (2 * X[1:-1] - X[:-2] - X[2:]) / h + h * (np.sin(ph) * c) @ K
        return ph, G
    def action(X):
        dX = np.diff(X, axis=0)
        ph = X[1:-1] @ K.T
        return (dX ** 2).sum() / (2 * h) + h * ((1 - np.cos(ph)) @ c).sum()
    KK = K.T  # d x nk
    ph, G = grad(X); S = action(X)
    ref = (np.diff(X, axis=0) ** 2).sum() / (2 * h)
    for it in range(60):
        t0 = time.time()
        # forward elimination
        nb = M - 1
        Sinv = np.empty((nb, d, d)); r = np.empty((nb, d))
        posdef = True
        for n in range(nb):
            D = h * (KK * (c * np.cos(ph[n]))) @ K
            D[np.diag_indices(d)] += 2 / h
            rhs = -G[n]
            if n > 0:
                D -= Sinv[n - 1] / h ** 2
                rhs = rhs + Sinv[n - 1] @ r[n - 1] / h
            try:
                L = np.linalg.cholesky(D)
            except np.linalg.LinAlgError:
                posdef = False
                ew, ev = np.linalg.eigh(D)
                ew = np.maximum(np.abs(ew), 0.05)
                Sinv[n] = (ev / ew) @ ev.T
                r[n] = rhs
                continue
            Li = np.linalg.inv(L)
            Sinv[n] = Li.T @ Li
            r[n] = rhs
        dx = np.empty((nb, d))
        dx[-1] = Sinv[-1] @ r[-1]
        for n in range(nb - 2, -1, -1): dx[n] = Sinv[n] @ (r[n] + dx[n + 1] / h)
        # damped step
        t = min(1., 1.0 / np.abs(dx @ K.T).max())
        gn = np.sqrt((G ** 2).sum())
        while True:
            Xn = X.copy(); Xn[1:-1] += t * dx
            Sn = action(Xn)
            if Sn <= S + 1e-9: break
            if t < 1e-10: print('  no descent'); return
            t /= 2
        X = Xn; S = Sn; ph, G = grad(X)
        gn2 = np.sqrt((G ** 2).sum())
        print(f"  it {it:2d} step {t:.2f} |dx|max={np.abs(dx).max():.2e} action-ref={S-ref:.8f} |grad|={gn2:.2e} posdef={posdef} ({time.time()-t0:.0f}s)", flush=True)
        if gn2 < 1e-10: break
    P = np.diff(X, axis=0) / h
    en = 0.5 * ((P[1:] + P[:-1]) / 2) ** 2
    H = en.sum(1) - (1 - np.cos(ph)) @ c
    print("  energy (velocity Verlet): min %.6f max %.6f (1/8=0.125)" % (H.min(), H.max()))
    # corner displacement
    vhat = vs / np.linalg.norm(vs, axis=1)[:, None]
    for i in range(1, NN + 1):
        near = np.linalg.norm(X - g[i], axis=1)
        n = near.argmin()
        print(f"  corner {i}: min distance of the orbit to g_{i}: {near[n]:.4f}")
    # momentum in the middle of each edge
    ok = []
    for i in range(NN + 1):
        n = int(round((cum[i] + lens[i] / 2) / lens.sum() * M))
        p = P[n]; mu = np.linalg.norm(p)
        ok.append((mu, float(np.linalg.norm(p / mu - vhat[i])), float(p @ e38)))
    print("  middle of edge i: |p|, |p/|p| - v_i/|v_i||, p_38; expected p_38 = mu_i 2 theta_1:")
    for i, o in enumerate(ok):
        th = theta(Fr(i, 2 ** m), m)
        print(f"    i={i:2d} {o[0]:.6f} {o[1]:.2e} {o[2]:.6f}   {0.5*float(2*th[1])/np.linalg.norm(vs[i]):.6f}")
    # maximal deviation of p from mu_i v_i along edges
    dev = 0
    for i in range(NN + 1):
        a = int(np.ceil(cum[i] / lens.sum() * M)); b = int(cum[i + 1] / lens.sum() * M)
        dev = max(dev, np.abs(P[a:b] - 0.5 * vhat[i]).max())
    print("  max component of p - mu_i v_i along the orbit:", dev, " (jump of the direction at a corner: max |Delta vhat|/2 =", 0.5 * np.linalg.norm(np.diff(vhat, axis=0), axis=1).max(), ")")

if __name__ == '__main__':
    m = int(sys.argv[1]); w = float(sys.argv[2]); W = float(sys.argv[3]); h = float(sys.argv[4]); q = int(sys.argv[5])
    main(m, w, W, h, q)
