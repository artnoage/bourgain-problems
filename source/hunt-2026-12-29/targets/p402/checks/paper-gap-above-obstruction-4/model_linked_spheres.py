"""Exact model of a bad window: words from the stabilisers of linked round p-spheres (floating point, ranks by SVD).
B_i = R o + F_i, F_1, F_2 (, F_3) orthogonal to each other. We compute the span of v(g) over many words g with the
same tuple y^0..y^{r0}, and its type (a, e) with respect to the sphere of the letters at that time."""
import numpy as np, itertools
rng = np.random.default_rng(7)
def setup(p, spheres, d):
    n = d+2; G = np.diag([1.]+[-1.]*(d+1))
    Fs = [list(range(1+j*(p+1), 1+(j+1)*(p+1))) for j in range(spheres)]
    return n, G, Fs
def rand_so(n, idx, size=1.5):                     # random element of SO(1,p+1) acting on span(o, e_i : i in idx)
    A = np.eye(n)
    for _ in range(3):
        k = len(idx); Q, _r = np.linalg.qr(rng.normal(size=(k, k)))
        if np.linalg.det(Q) < 0: Q[:, 0] *= -1
        R = np.eye(n); R[np.ix_(idx, idx)] = Q
        t = rng.normal()*size; bo = np.eye(n); i = idx[0]
        bo[0, 0] = bo[i, i] = np.cosh(t); bo[0, i] = bo[i, 0] = np.sinh(t); A = A @ R @ bo
    return A
def point(n, idx):
    x = rng.normal(size=len(idx)); x /= np.linalg.norm(x); w = np.zeros(n); w[0] = 1; w[idx] = x; return w
iu = {}
def wedge(a, b):
    n = len(a); i, j = iu.setdefault(n, np.triu_indices(n, 1)); return a[i]*b[j]-a[j]*b[i]
def orthbasis(vs, tol=1e-7):
    M = np.array([x/np.linalg.norm(x) for x in vs]); U, s, Vt = np.linalg.svd(M, full_matrices=False); r = int((s > tol*s[0]).sum())
    return Vt[:r]
def kappa_matrix(n, G):
    i, j = np.triu_indices(n, 1); g = np.diag(G); return np.diag(g[i]*g[j])
def vtype(n, V, idx):                              # type of V with respect to B = span(o, e_i)
    i, j = np.triu_indices(n, 1); inB = np.isin(np.arange(n), [0]+list(idx))
    both, one, none = inB[i] & inB[j], inB[i] ^ inB[j], ~inB[i] & ~inB[j]
    rk = lambda M: int((np.linalg.svd(M, compute_uv=False) > 1e-6).sum()) if M.size else 0
    a, e, m = rk(V[:, both]), rk(V[:, one]), rk(V[:, none]); b = len(idx)+1
    assert a+e+m == V.shape[0], (a, e, m, V.shape)      # V is the direct sum of its three parts
    return a/(b*(b-1)/2), e/b, m
def left(n, ys, words):
    out = []
    for g in words:
        gi = np.linalg.inv(g); zs = [gi @ y for y in ys]
        out += [wedge(zs[0], z) for z in zs[1:]]
    return orthbasis(out)
def right(n, xs, words):
    out = []
    for g in words:
        zs = [g @ x for x in xs]; out += [wedge(zs[0], z) for z in zs[1:]]
    return orthbasis(out)
for p, d in ((2, 5), (2, 7), (3, 10)):
    n, G, F = setup(p, 2, d); K = kappa_matrix(n, G); W = 80
    ys, xs = [point(n, F[0]) for _ in range(p+2)], [point(n, F[1]) for _ in range(p+2)]
    A = [rand_so(n, F[0]) for _ in range(W)]; Bw = [rand_so(n, F[1]) for _ in range(W)]
    V1, V2 = left(n, ys[:p+1], A), left(n, ys[:p+1], [a @ b for a, b in zip(A, Bw)])
    N2, N1 = right(n, xs[:p+1], Bw), right(n, xs[:p+1], [a @ b for a, b in zip(A, Bw)])
    print("p=%d d=%d" % (p, d))
    print("  before the change: type of V", vtype(n, V1, F[0]), " type of N", vtype(n, N1, F[0]), " V perp N:", np.abs(V1 @ K @ N1.T).max() < 1e-6)
    print("  after the change : type of V", vtype(n, V2, F[1]), " type of N", vtype(n, N2, F[1]), " V perp N:", np.abs(V2 @ K @ N2.T).max() < 1e-6)
    V3 = left(n, ys[:p+1], Bw); V4 = left(n, ys[:p+2], Bw)
    print("  change at time u, p+1 fixed points y: type of V", vtype(n, V3, F[1]), "; p+2 fixed points y:", vtype(n, V4, F[1]))
p, d = 2, 8
n, G, F = setup(p, 3, d); K = kappa_matrix(n, G); W = 80
ys, xs = [point(n, F[0]) for _ in range(p+1)], [point(n, F[2]) for _ in range(p+1)]
A, Bw, C = ([rand_so(n, F[i]) for _ in range(W)] for i in range(3))
V = left(n, ys, [a @ b for a, b in zip(A, Bw)]); N = right(n, xs, [b @ c for b, c in zip(Bw, C)])
print("three linked spheres, d = 3p+2 = 8, letters of the second sphere: type of V", vtype(n, V, F[1]), " type of N", vtype(n, N, F[1]), " V perp N:", np.abs(V @ K @ N.T).max() < 1e-6)
