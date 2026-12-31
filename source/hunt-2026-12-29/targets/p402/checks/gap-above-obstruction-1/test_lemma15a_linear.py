"""Lemma 1.5(a), linearised (numerical evidence only).  At a B-invariant V consider
   phi in Hom(V, g/V)  ->  (X |-> [X,phi(.)]-phi([X,.])) in Hom(L2B, Hom(V,g/V)).
Kernel = Hom_{so(B)}(V,g/V) = tangent space of the set of invariant subspaces of the type of V.
We print dim(kernel), the predicted dimension, and the smallest non-zero singular value as a function of n(B)~2 rho^2."""
import numpy as np
from test_second_derivation_15b import G, wedge, admat, basis, orth

nr = np.random.default_rng(3)


def setup(d, p, rho, a, e, c):
    n = d + 2
    pr = basis(d)
    vec = lambda W: np.array([W[i, j] for (i, j) in pr])
    H = np.linalg.qr(nr.normal(size=(d, d)))[0]
    Bs = [np.concatenate([np.zeros(d), [rho ** 2, 1.0]])] + [np.concatenate([H[k], [0, 0]]) for k in range(p + 1)]
    # B^perp: (0,rho^2,-1) and the remaining directions
    Bp = [np.concatenate([np.zeros(d), [rho ** 2, -1.0]])] + [np.concatenate([H[k], [0, 0]]) for k in range(p + 1, d)]
    g = G(d)
    assert max(abs(x @ g @ y) for x in Bs for y in Bp) < 1e-12
    Bs, Bp = orth(np.array(Bs).T), orth(np.array(Bp).T)
    L2 = [vec(wedge(Bs[:, i], Bs[:, j])) for i in range(p + 2) for j in range(i + 1, p + 2)]
    E = Bp @ nr.normal(size=(Bp.shape[1], e)) if e else np.zeros((n, 0))
    BE = [vec(wedge(Bs[:, i], E[:, j])) for i in range(p + 2) for j in range(e)]
    L2p = np.array([vec(wedge(Bp[:, i], Bp[:, j])) for i in range(Bp.shape[1]) for j in range(i + 1, Bp.shape[1])]).T
    C = [L2p @ nr.normal(size=L2p.shape[1]) for _ in range(c)]
    V = orth(np.array((L2 if a else []) + BE + C).T)
    ads = []
    for i in range(p + 2):
        for j in range(i + 1, p + 2):
            X = wedge(Bs[:, i], Bs[:, j])
            ads.append(admat(X, d) / np.linalg.norm(vec(X)))
    lor = max(np.linalg.eigvalsh(Bs.T @ g @ Bs))
    pred = e * (Bp.shape[1] - e) + c * (L2p.shape[1] - c)
    return V, ads, lor, pred


for d, p in ((5, 2), (6, 2), (7, 2)):
    for (a, e, c) in ((0, 1, 1), (1, 1, 0), (0, p + 1, 0), (1, 0, 2), (0, 2, 2)):
        if e > d - p:
            continue
        row = []
        for rho in (1, .3, .1, .03, .01):
            V, ads, lor, pred = setup(d, p, rho, a, e, c)
            D, k = V.shape
            W = np.linalg.svd(np.eye(D) - V @ V.T)[0][:, :D - k]     # complement
            rows = []
            for A in ads:
                AV, AW = V.T @ A @ V, W.T @ A @ W
                assert np.linalg.norm(W.T @ A @ V) < 1e-8 * max(1, np.linalg.norm(A))
                rows.append(np.kron(np.eye(k), AW) - np.kron(AV.T, np.eye(D - k)))
            s = np.linalg.svd(np.vstack(rows), compute_uv=False)
            ker = int((s < 1e-9).sum())
            row.append((lor, ker, s[s >= 1e-9].min()))
        print("d=%d p=%d type (a,e,c)=(%d,%d,%d): kernel %s, predicted %d;  (n(B), smallest singular value): %s" % (
            d, p, a, e, c, sorted({r[1] for r in row}), pred, ["(%.0e, %.1e)" % (r[0], r[2]) for r in row]), flush=True)
