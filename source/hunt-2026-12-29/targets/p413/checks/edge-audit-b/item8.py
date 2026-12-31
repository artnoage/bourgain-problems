"""Reproduction of 28.11, item 8 (own code): strip |n1-n2| <= 2, 0 <= n1 < 300, lam = 1000."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, scipy.linalg as la
def largest(lam, u, w, th1, L=300, J=2):
    idx = {}
    pts = []
    for n1 in range(L):
        for j in range(-J, J + 1):
            idx[(n1, n1 - j)] = len(pts); pts.append((n1, n1 - j))
    N = len(pts)
    V = np.array([lam * (np.cos(2*np.pi*(th1 + n1*w)) + np.cos(2*np.pi*(th1 + 0.5 + n2*w))) + (u*lam if n1 == n2 else 0.0) for n1, n2 in pts])
    rows, cols = [], []
    for (n1, n2), i in idx.items():
        for q in ((n1 + 1, n2), (n1, n2 + 1)):
            if q in idx:
                rows += [i, idx[q]]; cols += [idx[q], i]
    H = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, N)).toarray() + np.diag(V)
    ev = la.eigvalsh(H)
    E0 = u * lam
    near = ev[np.abs(ev - E0) <= (u - 2) * lam / 2]
    rw = 2 * u / (lam * np.sin(np.pi * w)**2)
    return len(near), np.max(np.abs(near - E0)) / rw, np.min(near - E0) / rw, np.max(near - E0) / rw
def mu_plus(u, w, th1, L=300):
    b = u
    x = th1 + w * np.arange(-1, L + 1)
    v = lambda y: np.cos(2*np.pi*y)
    dm = -b + v(x) - v(x + w); dp = -b + v(x + w) - v(x)
    p = dp * dm / (-2 * b)
    a = 1 / np.sqrt(np.abs(p))
    K = np.diag(2 * a * a) - np.diag(a[1:] * a[:-1], 1) - np.diag(a[1:] * a[:-1], -1)
    return la.eigvalsh(K)[-1] * np.sin(np.pi * w)**2 / (2 * abs(b))
w = 0.47421
for r in (7.339, 8.039):
    u = np.sqrt(r) * np.sin(np.pi * w)
    n, m, lo, hi = largest(1000.0, u, w, 0.1234)
    print(f"u^2/sin^2 = {r}: u = {u:.6f}, {n} eigenvalues in the window, max |E-f(0)|/r_w = {m:.4f}, range [{lo:.4f},{hi:.4f}],  |mu(s_+)| (K_x, 300 sites) = {mu_plus(u, w, 0.1234):.4f}, (K_x, 3000 sites) = {mu_plus(u, w, 0.1234, 3000):.4f}")
