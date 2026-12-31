"""Search for counterexamples to the rigidity behind Lemma 5.6:
find finite sets Y, X in R^4 and planes n(y), t(x) in Gr(2,4) with R_{x-y} n(y) = t(x) for ALL pairs (y,x).
Lemma 1.2 / 5.6 predict: either Y u X lies on one circle, or on one 2-sphere S with n=TS or n=(TS)^perp
(or sub-configurations which are too small to decide).
We minimise the energy from random starts and classify the zeros."""
import numpy as np
from scipy.optimize import least_squares

rng = np.random.default_rng(11)
iu = np.triu_indices(4)
wt = np.where(iu[0] == iu[1], 1.0, np.sqrt(2.0))


def projs(A):
    """A: (m,4,2) -> projections (m,4,4)"""
    Q = np.linalg.qr(A)[0]
    return Q @ np.swapaxes(Q, 1, 2)


def unpack(p, my, mx):
    k = 0
    Y = p[k:k + 4 * my].reshape(my, 4); k += 4 * my
    X = p[k:k + 4 * mx].reshape(mx, 4); k += 4 * mx
    A = p[k:k + 8 * my].reshape(my, 4, 2); k += 8 * my
    B = p[k:k + 8 * mx].reshape(mx, 4, 2)
    return Y, X, A, B


def resid(p, my, mx, Y0=None, reg=0.0):
    Y, X, A, B = unpack(p, my, mx)
    PN, PT = projs(A), projs(B)
    Z = X[None] - Y[:, None]
    q = (Z ** 2).sum(-1)
    R = np.eye(4) - 2 * Z[..., :, None] * Z[..., None, :] / q[..., None, None]
    M = R @ PN[:, None] @ R - PT[None]
    r = (M[..., iu[0], iu[1]] * wt).ravel()
    # keep points in a bounded, separated region (soft walls that vanish inside)
    pts = np.concatenate([Y, X])
    wall = np.maximum(np.abs(pts) - 2.0, 0).ravel()
    D = np.sqrt(((pts[:, None] - pts[None]) ** 2).sum(-1) + 10 * np.eye(len(pts)))
    sep = np.maximum(0.35 - D[np.triu_indices(len(pts), 1)], 0)
    return np.concatenate([r, wall, sep])


def vlift(P):
    return np.concatenate([P, (P ** 2).sum(-1, keepdims=True), np.ones((len(P), 1))], axis=1)


def classify(p, my, mx):
    Y, X, A, B = unpack(p, my, mx)
    pts = np.concatenate([Y, X])
    s = np.linalg.svd(vlift(pts), compute_uv=False)
    rank = int((s > 1e-5 * s[0]).sum())
    typ = "?"
    if rank == 4:
        # sphere: compare n(y) with the tangent plane at y0
        U = np.linalg.svd(vlift(pts))[2][:4]  # basis of the 4-space
        out = []
        PN = projs(A)
        for y, P in zip(Y, PN):
            # tangent directions h: D_y h in span(U) mod v(y)
            Dy = np.concatenate([np.eye(4), 2 * y[None], np.zeros((1, 4))], axis=0)
            Pi = np.eye(6) - U.T @ U
            vy = np.append(y, [y @ y, 1])
            # solve Pi (D_y h) = 0
            u, sv, vt = np.linalg.svd(Pi @ Dy)
            T = vt[2:].T
            PT = T @ T.T
            out.append((np.linalg.norm(PT - P, 2), np.linalg.norm(np.eye(4) - PT - P, 2)))
        out = np.array(out).max(0)
        typ = "n=TS" if out[0] < 1e-4 else ("n=TS^perp" if out[1] < 1e-4 else f"neither {out}")
    return rank, typ


def start(my, mx, kind):
    Y, X = rng.uniform(-1.2, 1.2, (my, 4)), rng.uniform(-1.2, 1.2, (mx, 4))
    A, B = rng.normal(size=(my, 4, 2)), rng.normal(size=(mx, 4, 2))
    if kind == "nearsphere":
        Y[:, 2:] *= 0.3
        X[:, 2:] *= 0.3
    if kind == "linked":
        Y[:, 2:] *= 0.05
        th = rng.uniform(0, 2 * np.pi, mx)
        X = np.stack([0 * th, 0 * th, np.cos(th), np.sin(th)], 1) + 0.05 * rng.normal(size=(mx, 4))
    return np.concatenate([Y.ravel(), X.ravel(), A.ravel(), B.ravel()])


def job(a):
    my, mx, kind, seed = a
    global rng
    rng = np.random.default_rng(seed)
    sol = least_squares(resid, start(my, mx, kind), args=(my, mx), method="trf", max_nfev=250, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    e = np.abs(sol.fun).max()
    if e < 1e-7:
        return classify(sol.x, my, mx), e
    return "no zero", e


if __name__ == "__main__":
    from collections import Counter
    from multiprocessing import Pool
    with Pool(8) as pool:
        for my, mx in ((3, 5), (4, 4), (4, 6), (5, 7)):
            for kind in ("random", "nearsphere", "linked"):
                out = pool.map(job, [(my, mx, kind, 1000 * my + 100 * mx + s) for s in range(48)], chunksize=1)
                res = Counter(o[0] for o in out)
                emin = [o[1] for o in out if o[0] == "no zero"]
                print(f"|Y|={my} |X|={mx} start={kind:10s}:", dict(res), " smallest max-residual among runs without a zero:", f"{min(emin):.1e}" if emin else "-", flush=True)
