"""Independent implementation (referee B): reflection groups in disjoint caps of S^d, any d, Lorentz matrices in O(d+1,1).
Cells are indexed by words; McMullen's transition operator is built by prefix matching (no geometric search).
Floating point, illustration only."""
import numpy as np
from scipy.sparse import csr_matrix

def ball_vec(a, r):
    a = np.asarray(a, float); d = len(a); q = a @ a - r * r
    return np.concatenate([a, [(q - 1) / 2, (q + 1) / 2]]) / r      # unit space-like vector, form (+,...,+,-)

def J(n):
    D = np.eye(n); D[-1, -1] = -1; return D

def refl(n):
    m = len(n); return np.eye(m) - 2 * np.outer(n, n @ J(m))

def cap(n):
    """centre (unit vector) and angular radius of the cap of n"""
    c = n[..., :-1] / np.linalg.norm(n[..., :-1], axis=-1, keepdims=True)
    return c, np.arctan2(1.0, n[..., -1])          # n=(c,cos th)/sin th  -> cot th = n_0

def disjoint(vecs):
    # caps disjoint iff Lorentz product < -1
    m = len(vecs[0]); G = np.array(vecs) @ J(m) @ np.array(vecs).T
    np.fill_diagonal(G, -9)
    return G.max() < -1, G.max()

def cells(vecs, eps, nmax=400000):
    N = len(vecs); m = len(vecs[0]); R = [refl(v) for v in vecs]
    out = {}
    stack = [((i,), R[i], vecs[i]) for i in range(N)]
    # word (i1..ik): cell = R_{i1}..R_{i(k-1)} cap(i_k); keep prefix matrix up to ik
    while stack:
        w, M, v = stack.pop()
        th = np.arctan2(1.0, v[-1])
        if th < eps:
            out[w] = v
            if len(out) > nmax: raise RuntimeError
            continue
        for j in range(N):
            if j != w[-1]:
                stack.append((w + (j,), M @ R[j], M @ vecs[j]))
    return out, R

def pressure_data(vecs, eps):
    out, R = cells(vecs, eps)
    words = list(out); idx = {w: k for k, w in enumerate(words)}
    V = np.array([out[w] for w in words]); C, th = cap(V)
    m = V.shape[1]
    rows, cols, der = [], [], []
    X = np.concatenate([C, np.ones((len(C), 1))], 1)
    for i in range(len(vecs)):
        Y = X @ R[i].T
        for k, w in enumerate(words):
            if w[0] == i: continue
            z = (i,) + w
            for l in range(1, len(z) + 1):
                if z[:l] in idx: rows.append(idx[z[:l]]); break
            else: raise RuntimeError
            cols.append(k); der.append(1 / Y[k, -1])
    return words, C, th, np.array(rows), np.array(cols), np.array(der)

def ps(vecs, eps):
    ok, g = disjoint(vecs); assert ok, g
    words, C, th, rows, cols, der = pressure_data(vecs, eps)
    N = len(words); m = np.full(N, 1.0 / N)
    def lam(s, m):
        P = csr_matrix((der ** s, (rows, cols)), shape=(N, N)); l = 0
        for _ in range(4000):
            v = P @ m; l2 = v.sum(); v /= l2
            if abs(l2 - l) < 1e-13 and np.abs(v - m).sum() < 1e-11: return l2, v
            l, m = l2, v
        return l, m
    lo, hi = 1e-3, float(len(C[0]) - 1)
    for _ in range(50):
        mid = (lo + hi) / 2; l, m = lam(mid, m)
        if l > 1: lo = mid
        else: hi = mid
    s = (lo + hi) / 2
    return s, C, th, lam(s, m)[1], words
