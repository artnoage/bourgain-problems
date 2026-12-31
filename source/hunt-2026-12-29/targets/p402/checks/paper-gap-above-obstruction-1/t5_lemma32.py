#!/usr/bin/env python3
"""Attack on Lemma 3.2: points x in the unit ball with dist(v(x), S_1) <= eps, S_1 a subspace of V of dimension 1..d+1.

Claims of the proof:
 case n_1 <  eps^(1/2): all these x lie in a ball of radius C eps^(1/4)          -> reported: diameter / eps^(1/4)
 case n_1 >= eps^(1/2): there is y with v(y) in S_1 and |x-y| <= C eps^(1/4)      -> reported: |x-y| / eps^(1/4)
 (y is constructed as in the proof: w = projection of v(x) to S_1, tau = the small root, y = point of w + tau e).
The subspaces are chosen near all possible degenerations: S_1 = span(v(c) + kap*o, D_c k_1, ..., D_c k_{j}) with
kap = +- eps^theta, theta in [0, 2.5], plus a perturbation of size eps^theta'; also subspaces that contain o (planes),
and random ones.  If the exponent 1/4 were wrong, the maximal ratios would grow like a negative power of eps.
"""
import numpy as np

rng = np.random.default_rng(5)


def form(d):
    G = np.zeros((d + 2, d + 2))
    G[:d, :d] = -2 * np.eye(d)
    G[d, d + 1] = G[d + 1, d] = 1
    return G


def v(x):
    return np.concatenate([x, [x @ x, 1.0]])


def vs(X):
    return np.concatenate([X, (X * X).sum(1, keepdims=True), np.ones((len(X), 1))], axis=1)


def Dx(x, k):
    return np.concatenate([k, [2 * x @ k, 0.0]])


res = {}
for d in (2, 3, 5):
    G = form(d)
    for le in (2, 4, 6, 8, 10):
        eps = 10.0 ** (-le)
        r1 = r2 = 0.0
        n1cnt = n2cnt = 0
        for trial in range(1500):
            j = rng.integers(0, d + 1)          # dim S_1 = j + 1 in 1..d+1
            c = rng.normal(size=d)
            c *= rng.random() / np.linalg.norm(c)
            kind = rng.integers(0, 4)
            Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
            o = np.zeros(d + 2)
            o[d] = 1
            if kind <= 1:
                kap = rng.choice([-1, 1]) * eps ** (2.5 * rng.random())
                rows = [v(c) + kap * o] + [Dx(c, Q[:, i]) for i in range(j)]
            elif kind == 2 and j >= 1:           # contains o: affine subspaces
                rows = [v(c), o] + [Dx(c, Q[:, i]) for i in range(j - 1)]
            else:
                rows = [rng.normal(size=d + 2) for _ in range(j + 1)]
            A = np.array(rows)
            A = A / np.linalg.norm(A, axis=1)[:, None]
            A = A + rng.normal(size=A.shape) * eps ** (0.3 + 1.5 * rng.random()) * (kind == 1)
            B = np.linalg.qr(A.T)[0]             # orthonormal basis of S_1 (columns)
            lam, U = np.linalg.eigh(B.T @ G @ B)
            n1 = max(lam[-1], 0.0)
            e = B @ U[:, -1]
            # candidates x at all scales around c, and near points of the sphere
            scales = 10.0 ** (-rng.random(4000) * (le + 1) * 0.75)
            W = rng.normal(size=(4000, d))
            W /= np.linalg.norm(W, axis=1)[:, None]
            X = c + scales[:, None] * W
            # half of the candidates: directions inside the span of the k_i, radius near sqrt(kap)
            if j >= 1:
                W2 = rng.normal(size=(4000, j)) @ Q[:, :j].T
                W2 /= np.linalg.norm(W2, axis=1)[:, None]
                X2 = c + scales[:, None] * W2 + 10.0 ** (-rng.random(4000) * le)[:, None] * W * rng.integers(0, 2, 4000)[:, None]
                X = np.concatenate([X, X2])
                if kind <= 1 and kap > 0:
                    X3 = c + np.sqrt(kap) * W2 + 10.0 ** (-rng.random(4000) * le)[:, None] * W
                    X = np.concatenate([X, X3])
            X = X[np.linalg.norm(X, axis=1) <= 1]
            VX = vs(X)
            P = VX @ B @ B.T
            dist = np.linalg.norm(VX - P, axis=1)
            ok = dist <= eps
            if not ok.any():
                continue
            X, P = X[ok], P[ok]
            if n1 < np.sqrt(eps):
                n1cnt += 1
                r1 = max(r1, np.linalg.norm(X - X[0], axis=1).max() / eps ** 0.25)
            else:
                n2cnt += 1
                b = P @ G @ e
                q = np.einsum('ij,jk,ik->i', P, G, P)
                disc = b * b - n1 * q
                assert (disc >= -1e-12).all()
                disc = np.maximum(disc, 0)
                # small root of n1 t^2 + 2 b t + q
                sg = np.where(b >= 0, 1.0, -1.0)
                t = -q / (b + sg * np.sqrt(disc) + (b == 0) * (disc == 0) * 1e-300)
                Y = P + t[:, None] * e
                last = Y[:, d + 1]
                good = np.abs(last) > 0.5
                assert good.mean() > 0.999 or eps > 1e-3, (good.mean(), eps)
                y = Y[good][:, :d] / last[good][:, None]
                r2 = max(r2, np.linalg.norm(X[good] - y, axis=1).max() / eps ** 0.25)
        print(f"d={d} eps=1e-{le}: case n1<sqrt(eps): {n1cnt:5d} subspaces, max diameter/eps^(1/4) = {r1:8.4f};   "
              f"case n1>=sqrt(eps): {n2cnt:5d} subspaces, max |x-y|/eps^(1/4) = {r2:8.4f}", flush=True)
