"""
Item (f), a non-tensor family for n=4: frequencies theta on a SPHERE |theta|^2 = const in R^3.
Then |sum a e(x.theta + t|theta|^2)| does not depend on t, and Theorem 1 (n=4) would give
    || e_lambda ||_{L^p(T^3)} <= C ||a||_2 ,   2 <= p < 3,
for all eigenfunctions e_lambda = sum_{xi in Z^3, |xi|^2 = m} a_xi e(x.xi) of the torus T^3, uniformly in m.
Test: sup over all coefficient vectors, by the monotone ascent a <- T^*(|Ta|^{p-2}Ta), for growing m.
"""
import numpy as np, scipy.fft as sf, time
rng = np.random.default_rng(11)

def points(m):
    R = int(np.floor(np.sqrt(m) + 1e-9)); r = np.arange(-R, R + 1)
    X, Y, Z = np.meshgrid(r, r, r, indexing='ij')
    s = X ** 2 + Y ** 2 + Z ** 2 == m
    return np.stack([X[s], Y[s], Z[s]], -1)

def T(a, P, nx):
    A = np.zeros((nx,) * 3, complex)
    A[P[:, 0] % nx, P[:, 1] % nx, P[:, 2] % nx] = a
    return sf.ifftn(A, workers=2) * nx ** 3

def Tadj(G, P, nx):
    B = sf.fftn(G, workers=2) / nx ** 3
    return B[P[:, 0] % nx, P[:, 1] % nx, P[:, 2] % nx]

def ascend(a, P, nx, p, iters=80):
    a = a / np.linalg.norm(a); h = []
    for it in range(iters):
        F = T(a, P, nx); m = np.abs(F)
        h.append(np.mean(m ** p))
        b = Tadj(m ** (p - 2) * F, P, nx)
        a = b / np.linalg.norm(b)
        if it > 5 and h[-1] - h[-2] < 1e-6 * h[-1]: break
    return h[0], h[-1]

t0 = time.time()
print('columns: m, number of lattice points; for each p: flat start -> value,  best of 3 random starts')
for m in (5, 14, 29, 41, 101, 146, 194, 329, 461, 521, 689, 1001):
    P = points(m); nx = sf.next_fast_len(4 * int(np.sqrt(m) + 1))
    out = []
    for p in (2.9, 3.0, 10 / 3, 4.0):
        f0, f1 = ascend(np.ones(len(P), complex), P, nx, p)
        r1 = max(ascend(rng.normal(size=len(P)) + 1j * rng.normal(size=len(P)), P, nx, p)[1] for _ in range(3))
        out.append('p=%.2f %.3f->%.3f, %.3f' % (p, f0, f1, r1))
    print('m=%5d #=%4d nx=%3d : ' % (m, len(P), nx), ' | '.join(out), ' [%ds]' % (time.time() - t0), flush=True)
