#!/usr/bin/env python3
"""Second check for the closed corners (evidence only).

(a) a really closed corner: the alternating vector on the front is decoupled from everything; Lemma 3.1 with X = {} and X = {x};
(b) after the cut: max |G^X(y,x)| over Y+ x (f+ \\ X), for X = {} and all one-site deletions on the new front;
(c) dimension count of Lemma 3.3: Theta_0 = infinity on a random subspace of the q_w (dimension d0) and on further random directions.
    For the cut shape we compute the number of principal angles between graph(Theta_1) and {0} x span(q+_w) that are nearly 0.
"""
import numpy as np
from check_closed_corner import CORNERS, K, corner_max, geometry, lattice, nb

rng = np.random.default_rng(7)


def deleted(G, i):
    """inverse of N with row and column i deleted, embedded with zeros"""
    H = G - np.outer(G[:, i], G[i, :]) / G[i, i]
    H[i, :] = 0
    H[:, i] = 0
    return H


def main():
    L = 24
    k = {c: K for c in CORNERS}
    g0 = geometry(L, k)
    k1 = dict(k)
    k1[(1, 1)] = K + 1
    g1 = geometry(L, k1)
    c = (1, 1)
    f = g0["fr"][c]
    fp = g1["fr"][c]
    Vs = [x for x in g0["V"] if x != (0, 0)]
    A, ix = lattice(Vs)
    Z = g0["Z"]
    iz = {z: i for i, z in enumerate(Z)}
    jz = [ix[z] for z in Z]
    E = 0.3
    ends = [(L, L - K - 1), (L - K - 1, L)]
    free = np.array([0.0 if (z in f or z in ends) else 1.0 for z in Z])
    for eta in (1e-3, 1e-6):
        U = []
        for i in range(K):
            q = np.zeros(len(Z))
            q[iz[f[i]]] = q[iz[f[i + 1]]] = 1
            U.append(q)
        for z in ends:
            q = np.zeros(len(Z))
            q[iz[z]] = 1
            U.append(q)
        Qm, _ = np.linalg.qr(np.array(U).T)
        B = rng.normal(size=(len(Z), 6)) * 0.3 * free[:, None]
        R = rng.normal(size=(len(Z), 3)) * 0.2 * free[:, None]
        Theta = -(Qm @ Qm.T) / eta + R @ R.T + 0.1j * (B @ B.T)
        v = rng.uniform(-1.5, 1.5, size=len(Vs))
        N = A + np.diag(v - E) + 0j
        N[np.ix_(jz, jz)] -= Theta
        G = np.linalg.inv(N)
        print(f"eta={eta:.0e}: X empty: max|G(y,x)| on Y x f_c = {corner_max(G, ix, g0['Y'], f):.2e}")
        dl = max(corner_max(deleted(G, ix[x]), ix, g0["Y"], [z for z in f if z != x]) for x in f)
        print(f"           X = one site of f_c: largest value over the site = {dl:.2e}")
        worst0, worst1 = np.inf, np.inf
        for trial in range(5):
            v2 = rng.uniform(-1.5, 1.5, size=len(Vs))
            G2 = np.linalg.inv(N + np.diag(v2 - v))
            worst0 = min(worst0, corner_max(G2, ix, g1["Y"], fp))
            for x in fp:
                worst1 = min(worst1, corner_max(deleted(G2, ix[x]), ix, g1["Y"], [z for z in fp if z != x]))
        print(f"           after the cut (5 random v): min of max|G| = {worst0:.3f} (X empty), {worst1:.3f} (X = one site of f+)")

    # (c) dimension count, only the exterior matters: Theta_0 on Z_0, cut f with random potentials, Theta_1 on Z_1
    Z1 = g1["Z"]
    A0, i0 = lattice(Z)          # not used for bonds inside Z of the exterior problem
    for d0, extra in ((K - 6, 0), (K - 6, 7), (K, 1), (K - 6, 12)):
        W = rng.normal(size=(K, d0))
        q = np.zeros((len(Z), K))
        for i in range(K):
            q[iz[f[i]], i] = q[iz[f[i + 1]], i] = 1
        inf_dirs = np.hstack([q @ W, rng.normal(size=(len(Z), extra))])
        Qm, _ = np.linalg.qr(inf_dirs)
        S = rng.normal(size=(len(Z), len(Z)))
        eta = 1e-9
        Theta0 = -(Qm @ Qm.T) / eta + 0.05 * (S + S.T)
        # exterior of V_1: matrix on f: v_f - E - Theta0_ff (no bonds inside the front); couplings of f to V_1: lattice bonds; Theta0 couples f to Z_0 \ f
        jf = [iz[x] for x in f]
        rest = [i for i in range(len(Z)) if i not in jf]
        Dff = np.diag(rng.uniform(-1.5, 1.5, size=K + 1) - E) - Theta0[np.ix_(jf, jf)]
        # coupling matrix from f to Z_1
        i1 = {z: i for i, z in enumerate(Z1)}
        Cp = np.zeros((len(Z1), K + 1))
        for j, x in enumerate(f):
            for y in nb(x):
                if y in i1:
                    Cp[i1[y], j] = 1
            for r in rest:
                Cp[i1[Z[r]], j] -= Theta0[r, iz[x]]
        Th1 = Cp @ np.linalg.solve(Dff, Cp.T)
        idx = [i1[Z[r]] for r in rest]
        Th1[np.ix_(idx, idx)] += Theta0[np.ix_(rest, rest)]
        # graph of Theta_1, orthonormal basis; subspace {0} x span(q+)
        n1 = len(Z1)
        w, O = np.linalg.eigh((Th1 + Th1.T) / 2)
        gr = np.vstack([O / np.sqrt(1 + w ** 2), O * (w / np.sqrt(1 + w ** 2))])
        qp = np.zeros((2 * n1, K + 1))
        for i in range(K + 1):
            qp[n1 + i1[fp[i]], i] = qp[n1 + i1[fp[i + 1]], i] = 1
        Qp, _ = np.linalg.qr(qp)
        s = np.linalg.svd(gr.T @ Qp, compute_uv=False)
        print(f"d0={d0}, extra infinite directions={extra}: dimension of the nearly closed part at level K+1 (cos>1-1e-6): {(s > 1 - 1e-6).sum()}"
              f"  (needed for closed: >= {K - 5});  largest cosines: {np.round(s[:4], 4)}")


if __name__ == "__main__":
    main()
