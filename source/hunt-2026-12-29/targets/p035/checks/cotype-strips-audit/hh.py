#!/usr/bin/env python3
"""Tools: finite model G_tau x C, C ultrametric (nested partitions), both sides of (H) by LP / SOCP."""
import numpy as np, scipy.sparse as sp
import cvxpy as cp
from scipy.optimize import linprog

class Model:
    def __init__(self, parts, r, L0, Nt):
        self.k1 = len(parts)-1; self.parts = [np.array(p) for p in parts]; self.m = len(parts[0])
        self.r = np.array([np.nan]+list(r)+[0.]); self.L0 = L0; self.Nt = Nt; self.tau = L0/Nt
        self.ncell = [p.max()+1 for p in self.parts]
        m = self.m
        self.edges = [(c, cc, min(k for k in range(self.k1+1) if self.parts[k][c] != self.parts[k][cc])) for c in range(m) for cc in range(c+1, m)]
        self.nv = (Nt+1)*m
        # incidence: rows = edges (vertical first, then horizontal), columns = vertices, entry = increment operator
        I, J, V, L = [], [], [], []
        e = 0
        for t in range(Nt):
            for c in range(m):
                I += [e, e]; J += [(t+1)*m+c, t*m+c]; V += [1, -1]; L.append(self.tau); e += 1
        self.nvert = e
        for t in range(Nt+1):
            for (c, cc, k0) in self.edges:
                I += [e, e]; J += [t*m+cc, t*m+c]; V += [1, -1]; L.append(self.r[k0]); e += 1
        self.ne = e; self.D = sp.csr_matrix((V, (I, J)), shape=(e, self.nv)); self.len = np.array(L)
        # cost of a unit of flow: vertical phi*tau -> we store flows (phi) with cost tau resp. j with cost len; D^T flow = y

    def norm(self, y, want_flow=False, reg=False):
        """free norm of y (signed measure on the vertices, total mass 0): min sum len|flow|, D^T flow = y"""
        A = sp.hstack([self.D.T, -self.D.T]).tocsc()
        res = linprog(np.concatenate([self.len, self.len]), A_eq=A[1:], b_eq=y[1:], bounds=(0, None), method='highs')
        assert res.status == 0, res.message
        if not want_flow: return res.fun
        x = res.x; fl = x[:self.ne]-x[self.ne:]
        return res.fun, fl

    def Pi(self, Y, solver='CLARABEL'):
        """Y: nv x n; sup sum <f_i,y_i>, f 1-Lipschitz into l_2^n.  Returns value, f, v (vector current)"""
        n = Y.shape[1]
        f = cp.Variable((self.nv, n))
        G = self.D @ f
        con = [cp.norm(G, 2, axis=1) <= self.len, f[0] == 0]
        pr = cp.Problem(cp.Maximize(cp.sum(cp.multiply(Y, f))), con)
        pr.solve(solver=solver)
        F = f.value
        # dual: min sum len |v_e|, D^T v = Y
        return pr.value, F

    def Pi_dual(self, Y, solver='CLARABEL'):
        n = Y.shape[1]
        v = cp.Variable((self.ne, n))
        pr = cp.Problem(cp.Minimize(self.len @ cp.norm(v, 2, axis=1)), [self.D.T @ v == Y])
        pr.solve(solver=solver)
        return pr.value, v.value

def binary(k1):
    m = 2**k1
    return [[c >> (k1-k) for c in range(m)] for k in range(k1+1)]

def E_abs_gauss(n):
    from math import gamma, sqrt
    return sqrt(2)*gamma((n+1)/2)/gamma(n/2)

def M_quad(model, Y, nq=48, rng=None):
    """E||sum xi_i y_i||, by angular quadrature (n=2: equally spaced, n=3: Fibonacci half sphere, else Monte Carlo)"""
    n = Y.shape[1]
    if n == 2:
        th = (np.arange(nq)+.5)*np.pi/nq; dirs = np.stack([np.cos(th), np.sin(th)], 1)
    elif n == 3:
        i = np.arange(nq)+.5; zc = 1-i/nq; ph = np.pi*(1+5**.5)*i; rr = np.sqrt(1-zc**2); dirs = np.stack([rr*np.cos(ph), rr*np.sin(ph), zc], 1)
    else:
        g = rng.normal(size=(nq, n)); dirs = g/np.linalg.norm(g, axis=1)[:, None]
    vals = np.array([model.norm(Y @ d) for d in dirs])
    return E_abs_gauss(n)*vals.mean(), dirs, vals
