"""Theorem V on simple examples (no proof): lambda = sum of point masses on m horizontal lines y_j of the torus,
phi piecewise constant in t on N cells.  For such data the suprema are finite dimensional and exact:
  Pi        = max sum_j lam_j sum_i <phi_ij, f_{i+1,j}-f_{i,j}>   s.t. |f_{i+1,j}-f_ij|<=1/N, |f_ij - f_ij'|<=d(y_j,y_j')
  || sum xi_i y_i || = the same scalar problem for <xi,phi>.
(linear interpolation in y between neighbouring lines extends with constant 1; |.| = Euclidean norm in R^nu)"""
import sys, time
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
import cvxpy as cp
from multiprocessing import Pool


def torus_d(a, b):
    d = abs(a - b) % 1.0
    return min(d, 1 - d)


class Lines:
    def __init__(self, ys, lam, N):
        ys = np.asarray(ys, float); o = np.argsort(ys); self.ys = ys[o]; self.lam = np.asarray(lam, float)[o]
        self.N = N; self.m = len(ys)
        m = self.m
        idx = lambda i, j: (i % N) * m + j
        rows = []; lens = []
        self.tedge = []
        for i in range(N):
            for j in range(m):
                rows.append((idx(i, j), idx(i + 1, j))); lens.append(1.0 / N)
        nt = len(rows)
        for i in range(N):
            for j in range(m):
                if m == 1: break
                j2 = (j + 1) % m
                if m == 2 and j == 1: break
                rows.append((idx(i, j), idx(i, j2))); lens.append(torus_d(self.ys[j], self.ys[j2]))
        self.E = len(rows); self.nt = nt
        r = np.arange(self.E); a = np.array([x[0] for x in rows]); b = np.array([x[1] for x in rows])
        self.B = sp.csr_matrix((np.concatenate([-np.ones(self.E), np.ones(self.E)]), (np.concatenate([r, r]), np.concatenate([a, b]))),
                               shape=(self.E, N * m))
        self.len = np.array(lens)
        self.A = sp.vstack([self.B, -self.B]).tocsr(); self.bub = np.concatenate([self.len, self.len])
        self.lamrep = np.tile(self.lam, N)

    def scalar(self, psi):
        """psi: (N,m) values of the density; returns norm and optimal increments (N,m)"""
        w = (psi.reshape(-1) * self.lamrep)
        cost = -(self.B[:self.nt].T @ w)
        res = linprog(cost, A_ub=self.A, b_ub=self.bub, bounds=[(None, None)] * (self.N * self.m), method='highs')
        f = res.x
        return -res.fun, (self.B[:self.nt] @ f).reshape(self.N, self.m)

    def vector(self, phi):
        """phi: (N,m,nu)"""
        nu = phi.shape[2]
        F = cp.Variable((self.N * self.m, nu))
        inc = self.B @ F
        W = phi.reshape(-1, nu) * self.lamrep[:, None]
        cons = [cp.norm(inc, 2, axis=1) <= self.len]
        pr = cp.Problem(cp.Maximize(cp.sum(cp.multiply(W, inc[:self.nt]))), cons)
        pr.solve(solver=cp.CLARABEL)
        return pr.value, (self.B[:self.nt] @ F.value).reshape(self.N, self.m, nu)


G = {}

def _one(k):
    L, phi, xi = G['L'], G['phi'], G['xi']
    v, inc = L.scalar(phi @ xi[k])
    return v, inc

def gauss_mean(L, phi, xi, pool_n=8, want_inc=False):
    G['L'] = L; G['phi'] = phi; G['xi'] = xi
    with Pool(pool_n) as p:
        r = p.map(_one, range(len(xi)), chunksize=4)
    v = np.array([x[0] for x in r])
    if want_inc:
        return v, np.array([x[1] for x in r])
    return v


def report(name, L, phi, M=400, seed=0):
    xi = np.random.default_rng(seed).standard_normal((M, phi.shape[2]))
    Pi, _ = L.vector(phi)
    v = gauss_mean(L, phi, xi)
    lt = L.lam.sum()
    print('%-62s Pi/lam = %.4f   E||.||/lam = %.4f +- %.4f   Pi/E||.|| = %.3f' % (name, Pi / lt, v.mean() / lt, v.std() / np.sqrt(M) / lt, Pi / v.mean()), flush=True)
    return Pi / v.mean()


def rademacher(N, nu, i0=0):
    t = (np.arange(N) + 0.5) / N
    return np.array([np.sign(np.sin(2 * np.pi * 2 ** (i0 + i) * t)) for i in range(nu)]).T / np.sqrt(nu)     # (N,nu)


if __name__ == '__main__':
    t0 = time.time()
    # nu = 1: Pi = ||y||, E||xi y|| = sqrt(2/pi)||y||
    N = 32; r1 = rademacher(N, 1)[:, None, :]
    report('nu=1, one line (exact: sqrt(pi/2)=1.2533)', Lines([0.3], [1.0], N), r1, M=2000)
    for nu in (2, 4, 6):
        N = 2 ** (nu + 1)
        r = rademacher(N, nu)
        report('point mass, nu=%d Rademacher functions' % nu, Lines([0.0], [1.0], N), r[:, None, :])
        for eps in (0.2, 0.02, 0.002):
            L = Lines([0.0, eps], [1.0, 1.0], N)
            report('two masses at distance %.3f, phi equal' % eps, L, np.stack([r, r], 1))
            report('two masses at distance %.3f, phi opposite' % eps, L, np.stack([r, -r], 1))
            L = Lines([0.0, eps], [1.0, 1e-3], N)
            report('two masses 1, 1e-3 at distance %.3f, phi opposite' % eps, L, np.stack([r, -r], 1))
    # many lines
    rng = np.random.default_rng(1)
    c = [0.0]
    for lev in range(1, 5):
        c = [x + e * 0.75 * 4.0 ** (-(lev - 1)) for x in c for e in (0, 1)]
    c = np.array(c) * 0.9 + 0.02
    N = 32
    for nu in (4, 8):
        ph = rng.standard_normal((N, 16, nu)); ph /= np.linalg.norm(ph, axis=2, keepdims=True)
        report('16 lines (Cantor), random phi, equal masses, nu=%d' % nu, Lines(c, np.ones(16), N), ph, M=200)
        report('16 lines (Cantor), random phi, masses 1..1e-6, nu=%d' % nu, Lines(c, 10.0 ** (-6 * rng.random(16)), N), ph, M=200)
        # one direction per line
        ph = np.zeros((N, 16, 16)); s = rademacher(N, 5)[:, 4] * np.sqrt(5)
        for j in range(16): ph[:, j, j] = s
    report('16 lines (Cantor), phi(t,y_j) = e_j r_5(t)', Lines(c, np.ones(16), N), ph, M=200)
    print('time %.1f' % (time.time() - t0))
