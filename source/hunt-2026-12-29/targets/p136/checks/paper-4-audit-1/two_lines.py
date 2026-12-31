"""Two degrees of freedom: the smallest model of the mechanism of Section 2 (not an instance of Prop. 2.1: only two lines, no tent map).
H = |P|^2/2 - V,  V = w (1-cos y)(1-cos(n y - d)),  X=(d,y).   V=0 on the lines y=0 and n y = d (mod 2 pi).
Lines: v_0=(1,0), v_1=(1,1/n);   g_0=0, g_1=2 pi n v_0, g_2=g_1+2 pi n v_1.
The minimal curve from g_0 to g_2 is computed as critical point of int(|X'|^2/2+V) with the time T adjusted such that H=1/2.
Question: does it pass near g_1 (xi_1 -> 0) if 1/n (angle, plays the role of 2^-m) is small against sqrt(w), and is it the global minimum?"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys

def V(X, w, n):
    A, B = X[:, 1], n * X[:, 1] - X[:, 0]
    return w * (1 - np.cos(A)) * (1 - np.cos(B))
def dV(X, w, n):
    A, B = X[:, 1], n * X[:, 1] - X[:, 0]
    a, b = w * np.sin(A) * (1 - np.cos(B)), w * (1 - np.cos(A)) * np.sin(B)
    return np.stack([-b, a + n * b], 1)
def ddV(X, w, n):
    A, B = X[:, 1], n * X[:, 1] - X[:, 0]
    aa, bb, ab = w * np.cos(A) * (1 - np.cos(B)), w * (1 - np.cos(A)) * np.cos(B), w * np.sin(A) * np.sin(B)
    # A=y, B=n y-d : dA=(0,1), dB=(-1,n)
    H = np.empty((len(X), 2, 2))
    H[:, 0, 0] = bb; H[:, 0, 1] = H[:, 1, 0] = -n * bb - ab; H[:, 1, 1] = aa + 2 * n * ab + n * n * bb
    return H

def action(X, T, w, n):
    N = len(X) - 1; h = T / N
    D = np.diff(X, axis=0)
    return 0.5 * np.sum(D * D) / h + h * (np.sum(V(X[1:-1], w, n)))
def newton(X, T, w, n, tol=1e-9, itmax=400):
    N = len(X) - 1; h = T / N; M = N - 1
    main = np.repeat(2 / h, 2 * M); off = np.repeat(-1 / h, 2 * M - 2)
    L = sp.diags([off, main, off], [-2, 0, 2], format="csc")
    mu = 0.0; S = action(X, T, w, n)
    for it in range(itmax):
        g = (2 * X[1:-1] - X[:-2] - X[2:]) / h + h * dV(X[1:-1], w, n)
        gn = np.max(np.abs(g)) / h
        if gn < tol: return X, S, gn, it
        H = ddV(X[1:-1], w, n) * h
        i = np.arange(M)
        rows = np.concatenate([2 * i, 2 * i, 2 * i + 1, 2 * i + 1]); cols = np.concatenate([2 * i, 2 * i + 1, 2 * i, 2 * i + 1])
        vals = np.concatenate([H[:, 0, 0], H[:, 0, 1], H[:, 1, 0], H[:, 1, 1]])
        HH = L + sp.csc_matrix((vals, (rows, cols)), shape=(2 * M, 2 * M))
        while True:
            lu = sla.splu(HH + mu * h * sp.identity(2 * M, format="csc"))
            step = lu.solve(-g.ravel()).reshape(M, 2)
            m = np.max(np.abs(step))
            if m > 0.5: step *= 0.5 / m
            Y = X.copy(); Y[1:-1] += step
            S2 = action(Y, T, w, n)
            if S2 <= S + 1e-13 * abs(S) and np.sum(step * g) < 0:
                X, S = Y, S2; mu = mu / 4 if mu > 1e-9 else 0; break
            mu = max(2 * mu, 1e-6)
            if mu > 1e6: return X, S, gn, it
    return X, S, gn, it
def energy(X, T, w, n):
    h = T / (len(X) - 1); vel = np.diff(X, axis=0) / h; mid = 0.5 * (X[1:] + X[:-1])
    return 0.5 * np.sum(vel ** 2, 1) - V(mid, w, n)
def solve(X, w, n, T):
    """secant in T for H=1/2; returns Jacobi length S + T/2"""
    f = lambda T, X: (lambda r: (np.mean(energy(r[0], T, w, n)) - 0.5, r))(newton(X, T, w, n))
    e0, r0 = f(T, X); T1 = T * (1 + e0); e1, r1 = f(T1, r0[0])
    for _ in range(20):
        if abs(e1) < 1e-12 or e1 == e0: break
        T2 = T1 - e1 * (T1 - T) / (e1 - e0); T, e0 = T1, e1; T1 = T2; e1, r1 = f(T1, r1[0])
    return r1[0], T1, r1[1] + T1 / 2, r1[2], np.ptp(energy(r1[0], T1, w, n))

def run(w, n, step=0.15):
    L0, L1 = 2 * np.pi * n, 2 * np.pi * n * np.hypot(1, 1 / n)
    N = int((L0 + L1) / step); s = np.linspace(0, L0 + L1, N + 1)
    g1, g2 = np.array([2 * np.pi * n, 0.]), np.array([4 * np.pi * n, 2 * np.pi])
    net = np.where((s <= L0)[:, None], np.outer(s, [1, 0]), g1 + np.outer(s - L0, np.array([1, 1 / n]) / np.hypot(1, 1 / n)))
    X, T, J, gn, dE = solve(net, w, n, L0 + L1)
    k = np.argmax(X[:, 0] >= 2 * np.pi * n); t = (2 * np.pi * n - X[k - 1, 0]) / (X[k, 0] - X[k - 1, 0])
    xi = X[k - 1, 1] * (1 - t) + X[k, 1] * t
    P = np.diff(X, axis=0) / (T / N); P0, P1 = np.array([1., 0]), np.array([1, 1 / n]) / np.hypot(1, 1 / n)
    dev = max(np.max(np.linalg.norm(P[:k - 1] - P0, axis=1)), np.max(np.linalg.norm(P[k:] - P1, axis=1)))
    # other candidates: straight segment 0 -> g_2 and the two parallel lines (stay on y=0, then on y=2 pi)
    J_net_exact = L0 + L1
    st = np.outer(np.linspace(0, 1, N + 1), g2)
    J_str = np.sum(np.sqrt(1 + 2 * V(0.5 * (st[1:] + st[:-1]), w, n)) * np.linalg.norm(np.diff(st, axis=0), axis=1))
    Xs, Ts, Js, gs, dEs = solve(st, w, n, np.linalg.norm(g2))
    ks = np.argmax(Xs[:, 0] >= 2 * np.pi * n)
    print(f"w={w:g} n={n:4d} 1/(n sqrt w)={1/(n*np.sqrt(w)):.4f}: xi_1={xi:.4f}  max|P-P_i|={dev:.4f} (angle {1/n:.4f})  gain J_net-J={J_net_exact-J:.2e}  "
          f"straight segment J-J_net={J_str-J_net_exact:.2e}; critical point found from it: J-J_min={Js-J:.1e}, y at z(g_1)={Xs[ks,1]:.3f}; res {gn:.0e} {gs:.0e}; dE {dE:.0e}")
    sys.stdout.flush()
    return xi, dev
if __name__ == "__main__":
    for w in (0.04, 0.01):
        for n in (5, 10, 20, 40, 80, 160, 320):
            if n / 1 <= 320: run(w, n)
