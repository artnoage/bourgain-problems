import sys
import numpy as np
import scipy.linalg as sl

OMEGA = (np.sqrt(5) - 1) / 2


def build(L, lam, u, th1, phi):
    s = np.arange(-L, L + 1)
    n = len(s)
    v1 = lam * np.cos(2 * np.pi * (th1 + s * OMEGA))
    v2 = lam * np.cos(2 * np.pi * (th1 + phi + s * OMEGA))
    T = np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    H = np.kron(np.diag(v1) + T, np.eye(n)) + np.kron(np.eye(n), np.diag(v2) + T)
    d = np.arange(n) * n + np.arange(n)
    H[d, d] += u
    return s, H


if __name__ == "__main__":
    L, lam, u, th1, phi = 24, 6.0, 12.0, 0.4092, 0.1234
    if len(sys.argv) > 1:
        L, lam, u, th1, phi = int(sys.argv[1]), *map(float, sys.argv[2:6])
    s, H = build(L, lam, u, th1, phi)
    n = len(s)
    w, V = sl.eigh(H, driver="evd")
    P = V ** 2
    ipr = 1 / (P ** 2).sum(axis=0)
    n1 = np.repeat(s, n)
    n2 = np.tile(s, n)
    o = np.argsort(-ipr)[:12]
    d = (th1 * 2 + phi + np.arange(-2 * L, 2 * L + 1) * OMEGA - 0.5) % 1.0
    d = np.minimum(d, 1 - d)
    k = np.argsort(d)[:3]
    print("nearest anti-diagonals n1+n2=N with |v(x)+v(y)| small:", [(int(i - 2 * L), float(d[i])) for i in k])
    for i in o:
        b = np.argsort(-P[:, i])[:14]
        print(f"E={w[i]:.6f} 1/IPR={ipr[i]:.1f} biggest sites:", [(int(n1[j]), int(n2[j]), round(float(V[j, i]), 2)) for j in b])
    i = o[0]
    N = n1 + n2
    print("weight by n1+n2 of the first:", {int(t): round(float(P[N == t, i].sum()), 3) for t in np.unique(N) if P[N == t, i].sum() > 0.01})
