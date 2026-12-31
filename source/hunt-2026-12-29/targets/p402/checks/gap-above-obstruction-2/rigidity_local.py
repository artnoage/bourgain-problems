"""Linearised version of Proposition 4.3 at an invariant subspace.
Let g_1..g_{p+2} have their fixed points in the round p-sphere of B, dim B=p+2, and act
trivially on B^perp, or by a rotation that preserves E and C.  Let
   U0 = a Lambda^2 B + B^E + C      (a B-invariant subspace, Lemma 1.1).
A nearby subspace is the graph of eps*Z, Z: U0 -> U0^perp.  To first order the defects
are  D_k(Z)=P' A_k Z - Z A_k  and the iota-terms  I_X(Z)=P' ad(X) Z - Z ad(X).
We compute max |I(Z)|/|D(Z)| (generalised eigenvalue problem): it is finite iff
ker D is contained in ker I, i.e. iff the loss in Prop. 4.3 is linear near U0.
Then we test the statement for true subspaces at distance eps (1e-2 ... 1e-6).
Floating point, no proof.  Written by an AI agent; no human has checked it.
"""
import numpy as np
import itertools
from rigidity import gram, v_, setup, wedge_vec, ext2, ad_matrix, lox, orth, ratio_and_grad

rng = np.random.default_rng(11)


def one(d, p, a, e, c, nu, rot):
    G = gram(d); pairs, _ = setup(d)
    n = p + 2
    # p-sphere: |x|=0.8 in R^{p+1}; B=span v(x)
    while True:
        W = rng.normal(size=(2 * n, p + 1)); W /= np.linalg.norm(W, axis=1, keepdims=True)
        P = np.zeros((2 * n, d)); P[:, :p + 1] = 0.8 * W
        mind = min(np.linalg.norm(x - y) for x, y in itertools.combinations(list(P), 2))
        if mind >= nu: break
    Pk, Qk = P[:n], P[n:]
    Bq, _ = np.linalg.qr(np.array([v_(x) for x in P[:n + 1]]).T); Bq = Bq[:, :n]
    # B^perp for the form G
    u, s, vt = np.linalg.svd((G @ Bq).T); Bp = vt[n:].T          # (d-p) columns, basis of B^perp
    mix = orth(d - p)
    Bp = Bp @ mix
    As, Xs = [], []
    for k in range(n):
        t = max(nu, rng.uniform(0.1, 0.5))
        # build g in SO(B) directly: g v(P)=t^-1 v(P), g v(Q)=t v(Q), rotation of N cap B, identity on B^perp
        vP, vQ = v_(Pk[k]), v_(Qk[k])
        M = np.array([vP, vQ]).T
        # N cap B = vectors of B orthogonal to vP,vQ
        co = np.linalg.svd((M.T @ G @ Bq))[2][2:].T
        NB = Bq @ co                                             # p columns
        gr = -NB.T @ G @ NB
        Lc = np.linalg.cholesky(np.linalg.inv(gr)); NB = NB @ Lc  # orthonormal for -G
        if p >= 2:
            RB = orth(p) if rot else np.eye(p)
        else:
            RB = np.eye(p)
        T = np.concatenate([M, NB, Bp], axis=1)
        Dg = np.zeros((d + 2, d + 2)); Dg[0, 0] = 1 / t; Dg[1, 1] = t; Dg[2:2 + p, 2:2 + p] = RB
        Dg[2 + p:, 2 + p:] = np.eye(d - p)
        g = T @ Dg @ np.linalg.inv(T)
        assert np.allclose(g.T @ G @ g, G, atol=1e-6)
        As.append(ext2(g, pairs))
    Bq2, _ = np.linalg.qr(np.array([v_(x) for x in Pk]).T)
    for i, j in itertools.combinations(range(n), 2):
        Xs.append(ad_matrix(Bq2[:, i], Bq2[:, j], G, pairs))
    cols = []
    if a:
        cols += [wedge_vec(Bq[:, i], Bq[:, j], pairs) for i, j in itertools.combinations(range(n), 2)]
    cols += [wedge_vec(Bq[:, i], Bp[:, j], pairs) for i in range(n) for j in range(e)]
    two = [wedge_vec(Bp[:, i], Bp[:, j], pairs) for i, j in itertools.combinations(range(d - p), 2)]
    if c:
        mixc = orth(len(two))
        cols += list((np.array(two).T @ mixc)[:, :c].T)
    U0, _ = np.linalg.qr(np.array(cols).T)
    k = U0.shape[1]; n2 = len(pairs)
    if k == n2: return None
    Up = np.linalg.svd(U0.T)[2][k:].T
    def lin(M):
        A11 = U0.T @ M @ U0; A22 = Up.T @ M @ Up
        assert np.linalg.norm(Up.T @ M @ U0) < 1e-7 * (1 + np.linalg.norm(M))
        # Z (n2-k) x k -> A22 Z - Z A11, as a matrix on vec(Z)
        return np.kron(np.eye(k), A22) - np.kron(A11.T, np.eye(n2 - k))
    DD = sum(l.T @ l for l in map(lin, As)); II = sum(l.T @ l for l in map(lin, Xs))
    w, V = np.linalg.eigh(DD)
    ker = w < 1e-10 * w[-1]
    leak = np.sqrt(max(0, np.max(np.linalg.eigvalsh(V[:, ker].T @ II @ V[:, ker])))) if ker.any() else 0.0
    Vn = V[:, ~ker] / np.sqrt(w[~ker])
    # remove the kernel component optimally: II restricted to complement (II kills ker if leak=0)
    lam = np.max(np.linalg.eigvalsh(Vn.T @ II @ Vn))
    # true subspaces at distance eps
    rat = []
    for eps in (1e-2, 1e-4, 1e-6):
        best = 0
        for _ in range(20):
            Z = rng.normal(size=(n2 - k, k)); Z /= np.linalg.norm(Z, 2)
            U, _ = np.linalg.qr(U0 + eps * Up @ Z)
            A, Bv, _, _ = ratio_and_grad(U, As, Xs)
            best = max(best, np.sqrt(A / Bv))
        rat.append(best)
    return ker.sum(), leak, np.sqrt(lam), rat, mind


if __name__ == "__main__":
    worst = 0
    for (d, p) in ((5, 2), (7, 2), (8, 3)):
        q = d - p
        types = [(a, e, c) for a in (0, 1) for e in range(q + 1) for c in (0, 1, q * (q - 1) // 2)
                 if a + e + c > 0]
        if d > 5: types = types[::3]
        for rot in (False, True):
            out = []
            for (a, e, c) in types:
                r = one(d, p, a, e, c, 0.15, rot)
                if r is None: continue
                kerdim, leak, lam, rat, mind = r
                out.append((lam, leak, max(rat), (a, e, c), kerdim))
                assert leak < 1e-5, (d, p, a, e, c, leak)
            m = max(out)
            worst = max(worst, m[0])
            print(f"d={d} p={p} rotation in B: {rot}: {len(out)} types, kernel of D always inside kernel of I "
                  f"(largest leak {max(o[1] for o in out):.1e}); largest linear constant {m[0]:.3g} at (a,e,c)={m[3]}; "
                  f"largest ratio of true subspaces {max(o[2] for o in out):.3g}")
    print("largest linear constant:", round(worst, 3))
