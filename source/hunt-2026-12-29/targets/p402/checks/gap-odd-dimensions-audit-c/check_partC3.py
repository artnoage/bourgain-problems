"""Combined test of Section 6 with actual Moebius words m = a_0 b_1 a_1 ... b_k a_k:
(6.3), exact identity lam_m O_m = G'(p_{a_k}) lam_{a_k} O_{a_k}, (6.9) and the reduced phase (6.10)
for points y' near a p-sphere through p_{a_0} and points x near a p-sphere through q_{a_k}."""
import numpy as np
from numpy.linalg import norm, svd
from check_partC import Moeb, J, Rm, rand_O, vv, Dx, Fsp, dist, rng


def near_rotation(d, p, w):
    """orthogonal matrix that maps R^p x 0 to a plane at distance <= w (block diagonal times exp of off-diagonal)"""
    H = np.zeros((d, d)); H[:p, :p] = rand_O(p); H[p:, p:] = rand_O(d - p)
    B = rng.normal(size=(d - p, p)); B *= w / norm(B, 2)
    u, s, vt = svd(B)
    S = np.zeros((d - p, p)); C1 = np.eye(p); C2 = np.eye(d - p)
    for i in range(min(p, d - p)):
        S[i, i] = np.sin(s[i]); C1[i, i] = np.cos(s[i]); C2[i, i] = np.cos(s[i])
    E = np.block([[vt.T @ C1 @ vt, -(u @ S @ vt).T], [u @ S @ vt, u @ C2 @ u.T]])
    return E @ H


def sphere_point(x0, U, other, tmax):
    """a point of the p-sphere through x0 with tangent space U that also passes through `other`:
    J(x-x0) runs through the affine p-plane J(other-x0)+U"""
    t = rng.normal(size=U.shape[1]); t *= rng.uniform(0, tmax) / norm(t)
    return x0 + J(J(other - x0) + U @ t)


def one(d, p, k, lam, w1, s, cell):
    sep = .5

    def unit():
        v = rng.normal(size=d); return v / norm(v)
    a = [Moeb(unit(), unit(), lam * rng.uniform(.5, 2), rand_O(d)) for _ in range(k + 1)]
    V = [rand_O(d) for _ in range(k + 1)]
    b = [None]
    Xs, Xh = [], []
    for h in range(1, k + 1):
        while True:
            pb, qb = unit(), unit()
            if norm(pb - a[h - 1].q) > sep and norm(qb - a[h].p) > sep:
                break
        N = V[h - 1] @ near_rotation(d, p, w1) @ V[h].T
        Ob = Rm(pb - a[h - 1].q) @ a[h - 1].O.T @ N @ Rm(qb - a[h].p)
        lb = lam * rng.uniform(.5, 2)
        b.append(Moeb(pb, qb, lb, Ob))
        nx = lb / lam / norm(pb - a[h - 1].q) ** 2 / norm(qb - a[h].p) ** 2
        Xs.append(nx * a[h - 1].O @ Rm(pb - a[h - 1].q) @ Ob @ Rm(qb - a[h].p))
        u, sv, vt = svd(V[h - 1][:, :p].T @ N @ V[h][:, :p])
        Xh.append(nx * u @ vt)
    G = a[0]
    for h in range(1, k + 1):
        G = G * b[h]
        if h < k:
            G = G * a[h]
    m = G * a[k]
    sig = lam ** k * np.prod([x.lam for x in a])
    X = np.eye(d); XH = np.eye(p)
    for A, B in zip(Xs, Xh):
        X = X @ A; XH = XH @ B
    e63 = norm(m.lam * m.O - sig * X @ a[k].O, 2) / sig
    eex = norm(m.lam * m.O - G.der(a[k].p) @ (a[k].lam * a[k].O), 2) / m.lam
    # right side: U with d(V_k, O_{a_k} U) <= w1
    UU = a[k].O.T @ V[k] @ near_rotation(d, p, w1)[:, :p]
    while True:
        xh = unit()
        if norm(xh - a[k].q) > sep: break
    while True:
        yh = unit()
        if norm(yh - a[0].p) > sep: break
    # points of D_2: on the sphere plus perturbation s
    x0 = sphere_point(a[k].q, UU, xh, 1.) + s * unit()
    x = sphere_point(a[k].q, UU, xh, 1.) + s * unit()
    y0 = sphere_point(a[0].p, V[0][:, :p], yh, 1.) + s * unit()
    # y' in the same cell as y0
    z = J(y0 - a[0].p) + cell * V[0][:, :p] @ (lambda v: v / norm(v))(rng.normal(size=p)) \
        + cell * s * V[0][:, p:] @ (lambda v: v / norm(v))(rng.normal(size=d - p))
    y = a[0].p + J(z)
    E = lambda yy, xx: J(yy - m.p) @ (m.lam / sig * m.O) @ J(xx - m.q)
    # second difference by differences of vectors (no cancellation)
    D = (J(y - m.p) - J(y0 - m.p)) @ (m.lam / sig * m.O) @ (J(x - m.q) - J(x0 - m.q))
    s1 = V[0][:, :p].T @ (J(y - a[0].p) - J(y0 - a[0].p))
    s2v = a[k].O @ (J(x - a[k].q) - J(x0 - a[k].q))
    s2 = V[k][:, :p].T @ s2v
    e69 = norm(V[k][:, p:].T @ s2v)
    return e63 / lam, eex, e69 / w1, abs(D - s1 @ XH @ s2) / (cell * w1 ** 2), abs(s1 @ XH @ s2) / cell


if __name__ == '__main__':
    for d, p in ((5, 2), (7, 3), (9, 4)):
        for k in (1, 3):
            for w1 in (3e-2, 1e-2, 3e-3, 1e-3):
                res = np.array([one(d, p, k, 1e-11, w1, w1 / 3, .05) for _ in range(300)])
                mx = res.max(axis=0)
                print('d=%d p=%d k=%d w1=%.0e: (6.3) err/tau=%.1f, exact id. %.1e, (6.9) eta2/w1=%.2f, '
                      '(6.10) err/(cell w1^2): max %.1f median %.2f; typical main term/cell %.2f'
                      % (d, p, k, w1, mx[0], mx[1], mx[2], mx[3], np.median(res[:, 3]), np.median(res[:, 4])))
