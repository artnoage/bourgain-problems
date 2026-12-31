"""Evidence only: smallest norm C = max_i sum_j ||nu_ij|| of a rotation-invariant projection onto
X = {f : f^(n_a) in span u_a, f^(n) = 0 for the other n >= 0}, J = {1..p}, spectrum n_a = 1,3,9,27,81 lacunary.
The circle is replaced by the L-th roots of unity, all Fourier coefficients are real, |.| by a 16-gon (so the LP value is
>= cos(pi/16) times and <= the true minimum of the discrete problem).
Theorem C says: C must grow if ONE row is large for all n_a (there are no progressions in the spectrum with n' < N, k >= 4).
A direct bound for lacunary spectra (test functions of Fournier + Minkowski): sum_a r_i(n_a)^2 <= e C^2 for every i.
"""
import numpy as np, sys, time
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix, vstack

def solve(U, freqs, L, H, K=16):
    M, p = U.shape                      # U[a,i] = i-th coordinate of u_a
    h = L // 2
    T = h + 1                           # t = 0..L/2
    nx = p * p * T
    ix = lambda i, j, t: (i * p + j) * T + t
    iy = lambda i, j, t: nx + (i * p + j) * T + t
    im = lambda i, j, t: 2 * nx + (i * p + j) * T + t
    iw = lambda a, j: 3 * nx + a * p + j
    ic = 3 * nx + M * p
    nv = ic + 1
    mult = np.array([1.] + [2.] * (h - 1) + [1.])
    rows, cols, vals, b = [], [], [], []
    r = 0
    tt = np.arange(T)
    where = {n: a for a, n in enumerate(freqs)}
    for n in range(0, H + 1):
        c = mult * np.cos(2 * np.pi * n * tt / L)
        s = mult * np.sin(2 * np.pi * n * tt / L)
        s[0] = s[-1] = 0
        for i in range(p):
            for j in range(p):
                rows += [r] * (2 * T); cols += [ix(i, j, t) for t in tt] + [iy(i, j, t) for t in tt]
                vals += list(c) + list(s)
                if n in where:
                    a = where[n]
                    rows.append(r); cols.append(iw(a, j)); vals.append(-U[a, i])
                b.append(0.); r += 1
    for a in range(M):
        for j in range(p):
            rows.append(r); cols.append(iw(a, j)); vals.append(U[a, j])
        b.append(1.); r += 1
    Aeq = csr_matrix((vals, (rows, cols)), shape=(r, nv))
    rows, cols, vals = [], [], []
    q = 0
    for k in range(K):
        ck, sk = np.cos(2 * np.pi * k / K), np.sin(2 * np.pi * k / K)
        m = np.arange(nx)
        rows += list(q + m) * 3
        cols += list(m) + list(nx + m) + list(2 * nx + m)
        vals += [ck] * nx + [sk] * nx + [-1.] * nx
        q += nx
    for i in range(p):
        for j in range(p):
            rows += [q] * T; cols += [im(i, j, t) for t in tt]; vals += list(mult)
        rows.append(q); cols.append(ic); vals.append(-1.)
        q += 1
    Aub = csr_matrix((vals, (rows, cols)), shape=(q, nv))
    cost = np.zeros(nv); cost[ic] = 1
    bounds = [(None, None)] * (2 * nx) + [(0, None)] * nx + [(None, None)] * (M * p) + [(0, None)]
    res = linprog(cost, A_ub=Aub, b_ub=np.zeros(q), A_eq=Aeq, b_eq=b, bounds=bounds, method='highs')
    if res.status != 0:
        return None, None
    w = res.x[3 * nx:3 * nx + M * p].reshape(M, p)
    R = np.abs(U) * np.abs(w).sum(1)[:, None]          # R[a,i] = r_i(n_a)
    return res.fun, R

rng = np.random.default_rng(7)
allf = [1, 3, 9, 27, 81]
print('p M  C(LP)   max_i (sum_a r_i(n_a)^2/e)^(1/2)   r_1(n_a)')
for p in (1, 2, 3):
    for M in (1, 2, 3, 4) if p > 1 else (1, 2, 3, 4, 5):
        fr = allf[:M]
        L = max(32, 4 * fr[-1] + 20); L += L % 2
        H = L // 2 - 4
        U = rng.uniform(-1, 1, size=(M, p)); U[:, 0] = 1
        t0 = time.time()
        C, R = solve(U, fr, L, H)
        if C is None:
            print(p, M, 'LP failed'); continue
        print(p, M, '%.4f' % C, '   %.4f   ' % np.sqrt((R ** 2).sum(0) / np.e).max(), np.round(R[:, 0], 3), '%.1fs' % (time.time() - t0), flush=True)
# diagonal case: one frequency per coordinate -> norm 1
U = np.eye(3); C, R = solve(U, [1, 3, 9], 64, 28)
print('diagonal (one frequency per coordinate): C = %.4f' % C)
