"""Attempt to break Theorem M(b) numerically: for given crossing strands, given vector valued 1-Lipschitz f and random xi, compute
   E(A) = min  int_W int_0^1 |d/dt T_w|^2 dt dmu   over all T with  (f_xi + T)(t,Y_w(t)) A-Lipschitz in y on every slice (time grid).
The constraints are imposed only at the grid times, so this is a lower bound for the true minimum (up to the quadrature of d/dt).
Theorem M(b) says  E_xi E(A) <= C exp(-c A^2) mu(W), uniformly in the number of strands / scales.
usage: qp_theoremM.py depth ratio m nsamp seed kind
"""
import sys
import numpy as np
import scipy.sparse as sp
import clarabel

depth = int(sys.argv[1]); ratio = float(sys.argv[2]); m = int(sys.argv[3]); ns = int(sys.argv[4]); seed = int(sys.argv[5])
kind = sys.argv[6]
rng = np.random.default_rng(seed)
t = np.linspace(0, 1, m + 1)
r = ratio ** (-np.arange(1, depth + 1))


def strands():
    if kind == "tree":        # clusters inside clusters, crossing at all scales
        M = 2 ** depth
        Y = np.zeros((m + 1, M))
        lev = np.array([[(w >> (depth - 1 - j)) & 1 for j in range(depth)] for w in range(M)])
        wt = 0.9 / depth
        for j in range(depth):
            om = wt / r[j]
            for pre in range(2 ** j):
                ph = rng.uniform(0, 2 * np.pi)
                idx = [w for w in range(M) if (w >> (depth - j)) == pre]
                for w in idx:
                    Y[:, w] += (2 * lev[w, j] - 1) * r[j] * np.sin(om * t + ph)
        mu = np.exp(rng.uniform(-4, 0, M)); mu /= mu.sum()
        return Y, mu
    if kind == "cantor":      # static self-similar set
        M = 2 ** depth
        lev = np.array([[(w >> (depth - 1 - j)) & 1 for j in range(depth)] for w in range(M)])
        Y = np.tile((lev * r[None, :]).sum(1)[None, :], (m + 1, 1))
        return Y, np.full(M, 1.0 / M)
    if kind == "fan":         # all strands cross at one point (1/2,0); geometric speeds
        sp_ = np.concatenate([-ratio ** (-np.arange(depth)), [0.0], ratio ** (-np.arange(depth))])
        Y = (t[:, None] - 0.5) * sp_[None, :]
        return Y, np.full(len(sp_), 1.0 / len(sp_))
    if kind == "rand":        # independent smooth random paths, many crossings
        M = 2 ** depth
        Y = np.zeros((m + 1, M))
        for w in range(M):
            for j in range(3):
                om = rng.uniform(2, 20)
                Y[:, w] += 0.33 / om * np.sin(om * t + rng.uniform(0, 7))
            Y[:, w] += rng.uniform(0, 0.3)
        return Y, np.full(M, 1.0 / M)


Y, mu = strands()
M = Y.shape[1]
K = max(3, int(np.ceil(np.log(1 / r[-1]) / np.log(2))) + 1)
kj = 2 * np.pi * 2.0 ** np.arange(K)
vj = rng.uniform(-1, 1, K)
# f_j = K^{-1/2} k_j^{-1} (cos, sin)(k_j (y - v_j t)):  |d_y f| = 1, |d_t f| <= 1


def fxi(xi, tt, yy):
    ph = kj[None, None, :] * (yy[..., None] - vj[None, None, :] * tt[..., None])
    return ((np.cos(ph) * xi[None, None, :K] + np.sin(ph) * xi[None, None, K:]) / kj[None, None, :]).sum(-1) / np.sqrt(K)


dt = 1.0 / m
nv = (m + 1) * M
ii = lambda k, w: k * M + w
# objective
rows, cols, vals = [], [], []
e = np.arange(m * M)
D = sp.csr_matrix((np.concatenate([-np.ones(m * M), np.ones(m * M)]), (np.concatenate([e, e]), np.concatenate([e, e + M]))), shape=(m * M, nv))
Wm = sp.diags(np.tile(mu, m) / dt)
P = (2 * (D.T @ Wm @ D)).tocsc() + 1e-10 * sp.eye(nv, format="csc")
# constraints between neighbours
order = np.argsort(Y, axis=1, kind="stable")
kk = np.repeat(np.arange(m + 1), M - 1)
a = order[:, :-1].ravel(); b = order[:, 1:].ravel()
gap = (np.take_along_axis(Y, order, 1)[:, 1:] - np.take_along_axis(Y, order, 1)[:, :-1]).ravel()
nr = len(kk)
R = sp.csr_matrix((np.concatenate([-np.ones(nr), np.ones(nr)]), (np.concatenate([np.arange(nr)] * 2), np.concatenate([kk * M + a, kk * M + b]))), shape=(nr, nv))
Acon = sp.vstack([R, -R]).tocsc()
tt = np.tile(t[:, None], (1, M))
As = [1.0, 1.5, 2.0, 2.5, 3.0]
res = np.zeros((ns, len(As)))
bad = np.zeros((ns, len(As)))
st = clarabel.DefaultSettings(); st.verbose = False
for q in range(ns):
    xi = rng.normal(size=2 * K)
    f = fxi(xi, tt, Y).ravel()
    df = R @ f
    for i, A in enumerate(As):
        viol = np.abs(df) > A * gap
        bad[q, i] = viol.mean()
        if not viol.any():
            continue
        bb = np.concatenate([A * gap - df, A * gap + df])
        sol = clarabel.DefaultSolver(sp.triu(P).tocsc(), np.zeros(nv), Acon, bb, [clarabel.NonnegativeConeT(2 * nr)], st).solve()
        x = np.array(sol.x)
        res[q, i] = float((np.tile(mu, m) / dt * (D @ x) ** 2).sum())
        if "Solved" not in str(sol.status):
            print("status", sol.status, q, A)
print(f"kind={kind} depth={depth} ratio={ratio} m={m} M={M} K={K} samples={ns}")
print("  A              ", As)
print("  E min energy   ", np.array2string(res.mean(0), precision=5), " (mu=1)")
print("  stderr         ", np.array2string(res.std(0) / np.sqrt(ns), precision=5))
print("  P(slope>A) nbrs", np.array2string(bad.mean(0), precision=5))
