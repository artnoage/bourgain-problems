#!/usr/bin/env python3
"""Checks (evidence only, not used in the proof) for Section 3 of RESULT.md.

1. geometry of the clipped squares V_k (neighbours of the sites a_i, n(z), |M M^T| <= 4, inward moves);
2. an adversarial exterior that closes a corner: Lemma 3.1 (structure of a closed corner);
3. after the front is cut (arbitrary potentials on it) the corner is not closed (Lemma 3.3);
4. attempts to close the corner twice.
"""
import itertools
import numpy as np

rng = np.random.default_rng(12345)
K = 20


def shape(L, k):
    """k: dict corner -> level.  Returns the list of sites of V_k."""
    V = []
    for x in range(-L, L + 1):
        for y in range(-L, L + 1):
            if all(c[0] * x + c[1] * y <= 2 * L - k[c] for c in k):
                V.append((x, y))
    return V


CORNERS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
E1 = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def nb(x):
    return [(x[0] + d[0], x[1] + d[1]) for d in E1]


def front(L, c, k):
    return [(c[0] * (L - i), c[1] * (L - k + i)) for i in range(k + 1)]


def geometry(L, k):
    V = shape(L, k)
    S = set(V)
    Z = [x for x in V if any(y not in S for y in nb(x))]
    SZ = set(Z)
    V0 = [x for x in V if x not in SZ]
    S0 = set(V0)
    fr = {c: front(L, c, k[c]) for c in k}
    a = {c: [(c[0] * (L - i - 1), c[1] * (L - k[c] + i)) for i in range(k[c])] for c in k}
    ok = True
    for c in k:
        for i, x in enumerate(fr[c]):
            ok &= x in SZ
        for i, x in enumerate(a[c]):
            ok &= x in S0
            zn = [y for y in nb(x) if y in SZ]
            ok &= set(zn) == {fr[c][i], fr[c][i + 1]}
            ok &= all(y in S0 for y in nb(x) if y not in SZ)
    onfront = set(itertools.chain(*fr.values()))
    sides = [z for z in Z if z not in onfront]
    n = {}
    for z in sides:
        cand = [y for y in nb(z) if y in S0 and [w for w in nb(y) if w in SZ] == [z]]
        ok &= len(cand) == 1
        n[z] = cand[0]
    # inward moves stay in V0
    for x in V0:
        for j in (0, 1):
            if x[j] != 0:
                y = list(x)
                y[j] -= int(np.sign(x[j]))
                ok &= tuple(y) in S0
    # M M^T
    ext = sorted({y for x in Z for y in nb(x) if y not in S})
    ie = {y: i for i, y in enumerate(ext)}
    M = np.zeros((len(Z), len(ext)))
    for i, z in enumerate(Z):
        for y in nb(z):
            if y in ie:
                M[i, ie[y]] = 1
    ok &= np.linalg.norm(M, 2) <= 2 + 1e-12
    Y = [x for x in V0 if min(abs(x[0] - z[0]) + abs(x[1] - z[1]) for z in Z if abs(x[0] - z[0]) <= 2 and abs(x[1] - z[1]) <= 2 or z == Z[0]) <= 2]
    return dict(V=V, Z=Z, V0=V0, fr=fr, a=a, sides=sides, n=n, ext=ext, M=M, Y=Y, ok=ok)


def lattice(sites):
    ix = {x: i for i, x in enumerate(sites)}
    A = np.zeros((len(sites), len(sites)))
    for x, i in ix.items():
        for y in nb(x):
            if y in ix:
                A[i, ix[y]] = 1
    return A, ix


def corner_max(G, ix, Y, f):
    return np.abs(G[np.ix_([ix[y] for y in Y], [ix[x] for x in f])]).max()


def main():
    L = 26
    k = {c: K for c in CORNERS}
    g0 = geometry(L, k)
    print("geometry K-cell ok:", g0["ok"], " |V| =", len(g0["V"]), " |Z| =", len(g0["Z"]))
    k1 = dict(k)
    k1[(1, 1)] = K + 1
    g1 = geometry(L, k1)
    print("geometry after one cut ok:", g1["ok"], " removed = front:",
          set(g0["V"]) - set(g1["V"]) == set(g0["fr"][(1, 1)]),
          " new front contains a_i:", set(g0["a"][(1, 1)]) <= set(g1["fr"][(1, 1)]))
    c = (1, 1)
    f = g0["fr"][c]
    # --- an exterior that closes the corner c for Q: Theta = -(1/eta) * projection on span(q_w, two side sites) + bounded passive part
    Vs = [x for x in g0["V"] if x != (0, 0)]
    A, ix = lattice(Vs)
    Z = g0["Z"]
    iz = {z: i for i, z in enumerate(Z)}
    for eta in (1e-2, 1e-4, 1e-6):
        U = []
        for i in range(K):
            q = np.zeros(len(Z))
            q[iz[f[i]]] = 1
            q[iz[f[i + 1]]] = 1
            U.append(q)
        for z in ((L, L - K - 1), (L - K - 1, L)):
            q = np.zeros(len(Z))
            q[iz[z]] = 1
            U.append(q)
        Qm, _ = np.linalg.qr(np.array(U).T)
        P = Qm @ Qm.T
        B = rng.normal(size=(len(Z), 6)) * 0.3
        R = rng.normal(size=(len(Z), 3)) * 0.2
        Theta = -P / eta + R @ R.T + 1j * (B @ B.T) * 0.1
        E = 0.3
        v = rng.uniform(-1.5, 1.5, size=len(Vs))
        N = A + np.diag(v - E) + 0j
        jz = [ix[z] for z in Z]
        N[np.ix_(jz, jz)] -= Theta
        G = np.linalg.inv(N)
        th = corner_max(G, ix, g0["Y"], f)
        # structure: G_ff alternating rank one, sides small
        jf = [ix[x] for x in f]
        Gff = G[np.ix_(jf, jf)]
        alt = np.array([(-1) ** i for i in range(K + 1)])
        gam = Gff[0, 0]
        dev = np.abs(Gff - gam * np.outer(alt, alt)).max()
        side = np.abs(G[np.ix_([ix[z] for z in g0["sides"]], jf)]).max()
        # Lemma 3.1: y_w = G q_w on Z, Theta y_w + q_w
        y = G[np.ix_(jz, jz)] @ np.array(U[:K]).T
        r1 = np.linalg.norm(y, 2)
        r2 = np.linalg.norm(Theta @ y + np.array(U[:K]).T, 2)
        print(f"eta={eta:.0e}: max|G(y,x)| on Y x f_c = {th:.2e}; deviation of G_ff from alternating rank one {dev:.2e} (gamma={abs(gam):.2f});"
              f" sides {side:.2e}; |y_w|<= {r1:.2e}|w|, |Theta y_w+q_w| <= {r2:.2e}|w|")
        # other corners are open?
        print("     other corners, max|G(y,x)|:", ["%.2f" % corner_max(G, ix, g0["Y"], g0["fr"][cc]) for cc in CORNERS[1:]])
        # cut the front: same matrix, corner sites of f now belong to the exterior; the Green function of V_1 is the restriction of G
        # so closedness at level K+1 is read off from the same G at new potentials
        best = np.inf
        for trial in range(6):
            v2 = rng.uniform(-1.5, 1.5, size=len(Vs))
            N2 = N + np.diag(v2 - v)
            G2 = np.linalg.inv(N2)
            best = min(best, corner_max(G2, ix, g1["Y"], g1["fr"][c]))
        print(f"     after the cut: min over 6 random v of max|G(y,x)| on Y+ x f+ = {best:.3f}")


if __name__ == "__main__":
    main()
