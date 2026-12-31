"""Numerical test of Proposition 4.3 (iii) / Lemma 1.5(b): approximate invariance of a
subspace U of so(1,d+1) under p+2 loxodromic maps g_k implies approximate invariance
under Lambda^2 B', B'=span v(P_k).  For random g_k (fixed points in general position,
or all on one round p-sphere, or on two spheres) we MAXIMISE
        ratio(U) = iota(B',U) / max_k defect(Ad(g_k),U)
over all subspaces U of a given dimension by gradient ascent on the Grassmannian from
many random starts, and look whether the ratio stays bounded while the defect tends to
0 (linear loss, as in the second derivation of the audit).
Floating point, no proof.  Written by an AI agent; no human has checked it.
"""
import numpy as np
import itertools
import sys

rng = np.random.default_rng(5)


def gram(d):
    G = -2 * np.eye(d + 2); G[d:, d:] = [[0, 1], [1, 0]]
    return G


def v_(x): return np.concatenate([x, [x @ x, 1.0]])


def setup(d):
    pairs = list(itertools.combinations(range(d + 2), 2))
    idx = {pr: k for k, pr in enumerate(pairs)}
    return pairs, idx


def wedge_vec(a, b, pairs):
    return np.array([a[i] * b[j] - a[j] * b[i] for i, j in pairs])


def ext2(M, pairs):
    n = len(pairs)
    I = np.array([p[0] for p in pairs]); K = np.array([p[1] for p in pairs])
    return M[np.ix_(I, I)] * M[np.ix_(K, K)] - M[np.ix_(I, K)] * M[np.ix_(K, I)]


def ad_matrix(a, b, G, pairs):
    """matrix of ad(a^b) on Lambda^2: derivation extending X=(a b^T-b a^T)G"""
    X = (np.outer(a, b) - np.outer(b, a)) @ G
    n = len(pairs); A = np.zeros((n, n)); N = X.shape[0]
    E = np.eye(N)
    for c, (i, j) in enumerate(pairs):
        A[:, c] = wedge_vec(X @ E[i], E[j], pairs) + wedge_vec(E[i], X @ E[j], pairs)
    return A


def lox(P, Q, t, O, d):
    """lift of the loxodromic map with fixed points P (attracting), Q, multiplier t"""
    def J(v): return v / (v @ v)
    def transl(a):
        T = np.eye(d + 2); T[:d, d + 1] = a; T[d, :d] = 2 * a; T[d, d + 1] = a @ a; return T
    Jm = np.eye(d + 2); Jm[d:, d:] = [[0, 1], [1, 0]]     # lift of J
    S = np.zeros((d + 2, d + 2)); S[:d, :d] = O; S[d, d] = t; S[d + 1, d + 1] = 1 / t
    # A^{-1}(x)=J(x-Q)-J(P-Q)
    Ainv = transl(-J(P - Q)) @ Jm @ transl(-Q)
    return np.linalg.inv(Ainv) @ S @ Ainv


def orth(d):
    M, _ = np.linalg.qr(rng.normal(size=(d, d))); return M


def ratio_and_grad(U, As, Xs):
    """U orthonormal n x k.  f=sum|P' X U|^2 / sum |P' A U|^2 (Frobenius), Euclidean gradient"""
    def part(Ms):
        val = 0.0; gr = np.zeros_like(U)
        for M in Ms:
            MU = M @ U; C = U.T @ MU; R = MU - U @ C          # R=(1-UU^T)MU
            val += np.sum(R * R)
            # |MU|^2-|U^T M U|^2
            gr += 2 * (M.T @ MU) - 2 * (MU @ C.T + M.T @ (U @ C))
        return val, gr
    a, ga = part(Xs); b, gb = part(As)
    return a, b, ga, gb


def ascend(U, As, Xs, steps=1500):
    best = 0; step = 1e-2
    a, b, ga, gb = ratio_and_grad(U, As, Xs)
    f = np.log(a) - np.log(b)
    for it in range(steps):
        g = ga / a - gb / b
        g -= U @ (U.T @ g)
        ng = np.linalg.norm(g)
        if ng < 1e-9: break
        ok = False
        for _ in range(30):
            V, _ = np.linalg.qr(U + step * g / max(ng, 1e-300) * min(1.0, ng))
            a1, b1, ga1, gb1 = ratio_and_grad(V, As, Xs)
            f1 = np.log(a1) - np.log(b1)
            if f1 > f + 1e-14:
                ok = True; break
            step *= 0.5
        if not ok: break
        U, f, a, b, ga, gb = V, f1, a1, b1, ga1, gb1
        step = min(step * 1.7, 1.0)
        if b < 1e-22: break
    return np.sqrt(np.exp(f)), np.sqrt(b), np.sqrt(a)


def config(kind, d, p):
    """fixed points P_k,Q_k: 'general' or 'sphere' (all on one round p-sphere)"""
    n = p + 2
    if kind == 'general':
        P = rng.normal(size=(2 * n, d)); P *= (rng.uniform(0.4, 1, size=(2 * n, 1)) / np.linalg.norm(P, axis=1, keepdims=True))
    else:
        W = rng.normal(size=(2 * n, p + 1)); W /= np.linalg.norm(W, axis=1, keepdims=True)
        P = np.zeros((2 * n, d)); P[:, :p + 1] = 0.8 * W
    return P[:n], P[n:]


def run(d, p, kind, dims, starts):
    G = gram(d); pairs, _ = setup(d)
    P, Q = config(kind, d, p)
    As, Xs = [], []
    for k in range(p + 2):
        t = rng.uniform(0.1, 0.5)
        A = ext2(lox(P[k], Q[k], t, orth(d), d), pairs)
        As.append(A)
    # orthonormal basis of B'
    Bq, _ = np.linalg.qr(np.array([v_(x) for x in P]).T)
    for i, j in itertools.combinations(range(p + 2), 2):
        Xs.append(ad_matrix(Bq[:, i], Bq[:, j], G, pairs))
    wedgeP = abs(np.linalg.det(np.linalg.qr(np.array([v_(x) for x in P]).T)[1]))
    mind = min(np.linalg.norm(x - y) for x, y in itertools.combinations(list(P) + list(Q), 2))
    worst = (0, 0, 0, 0)
    small = 0
    for k in dims:
        for _ in range(starts):
            U, _ = np.linalg.qr(rng.normal(size=(len(pairs), k)))
            r, dfc, io = ascend(U, As, Xs)
            if dfc < 1e-6: small += 1
            if r > worst[0]: worst = (r, dfc, io, k)
    print(f"d={d} p={p} {kind:8s} min.dist={mind:.3f} |wedge|={wedgeP:.3f}: max ratio={worst[0]:.4g} "
          f"(defect {worst[1]:.2e}, iota {worst[2]:.2e}, dim U={worst[3]}); runs with defect<1e-6: {small}")
    sys.stdout.flush()


if __name__ == "__main__":
    for rep in range(3):
        for kind in ('general', 'sphere'):
            run(5, 2, kind, range(1, 21), 3)
    for kind in ('general', 'sphere'):
        run(7, 2, kind, range(1, 36, 3), 2)
        run(8, 3, kind, range(1, 45, 4), 2)
