"""
Independent implementation (auditor B) of the objects of Sections 1, 2, 5, 6, 7 of NOTE-LIPSCHITZ-INTERVAL-CANTOR.md.
Time is measured in units of h=R^{-N'}; atoms are j=0..A-1, A=R^{N'}, atom j=[j,j+1].
Nodes are contiguous ranges of strands.
"""
import numpy as np
from math import ceil

class Model:
    def __init__(self, m, R, N, Np, split='comb'):
        assert Np > N
        self.m, self.R, self.N, self.Np = m, R, N, Np
        self.A = R**Np              # number of atoms in [0,1]
        self.h = float(R)**(-Np)
        self.nc = m**N
        self.nodes = []             # dict: lo, hi, rk, ch(list of 2 or []), par
        self._build(split)
        self.nn = len(self.nodes)
        self.lo = np.array([b['lo'] for b in self.nodes])
        self.hi = np.array([b['hi'] for b in self.nodes])
        self.rk = np.array([b['rk'] for b in self.nodes])
        self.r = np.array([float(R)**(-b['rk']) for b in self.nodes])
        self.size = self.hi - self.lo
        self.strand_node = {}
        for i, b in enumerate(self.nodes):
            if b['hi'] - b['lo'] == 1:
                self.strand_node[b['lo']] = i
        self.inner = [i for i, b in enumerate(self.nodes) if b['ch']]
        self.root = 0
        # distance matrix
        D = np.zeros((self.nc, self.nc))
        for i in self.inner:
            b = self.nodes[i]
            b1, b2 = self.nodes[b['ch'][0]], self.nodes[b['ch'][1]]
            D[b1['lo']:b1['hi'], b2['lo']:b2['hi']] = self.r[i]
            D[b2['lo']:b2['hi'], b1['lo']:b1['hi']] = self.r[i]
        self.dist = D

    def _build(self, split):
        m, N = self.m, self.N
        def add(lo, hi, rk, par):
            self.nodes.append(dict(lo=lo, hi=hi, rk=rk, ch=[], par=par))
            return len(self.nodes) - 1
        def cell(lo, hi, rk, par):
            # a cell of rank rk (rk-1 prescribed digits)
            i = add(lo, hi, rk, par)
            if rk <= N:
                w = (hi - lo)//m
                splitn(i, [(lo + q*w, lo + (q+1)*w) for q in range(m)], rk)
            return i
        def splitn(i, subs, rk):
            # node i is the union of the subcells subs (rank rk+1), len(subs)>=2
            if split == 'comb':
                k = 1
            else:
                k = len(subs)//2
            for part in (subs[:k], subs[k:]):
                if len(part) == 1:
                    j = cell(part[0][0], part[0][1], rk+1, i)
                else:
                    j = add(part[0][0], part[-1][1], rk, i)
                    self.nodes[i]['ch'].append(j)
                    splitn(j, part, rk)
                    continue
                self.nodes[i]['ch'].append(j)
        cell(0, self.nc, 1, None)

    # sums of an array X[..., c] over nodes
    def nodesum(self, X):
        cs = np.concatenate([np.zeros(X.shape[:-1] + (1,)), np.cumsum(X, axis=-1)], axis=-1)
        return cs[..., self.hi] - cs[..., self.lo]

    def dnorm(self, f):
        """norm in X of f[t,c], t=0..A"""
        s = np.abs(np.diff(f, axis=0)).max()/self.h
        q = 0.
        for i in self.inner:
            b1, b2 = self.nodes[self.nodes[i]['ch'][0]], self.nodes[self.nodes[i]['ch'][1]]
            F1, F2 = f[:, b1['lo']:b1['hi']], f[:, b2['lo']:b2['hi']]
            d = np.maximum(F1.max(1) - F2.min(1), F2.max(1) - F1.min(1))
            q = max(q, d.max()/self.r[i])
        return max(s, q)

    def Df(self, f, i):
        """D_f(t,beta) for all t (array of length A+1)"""
        b1, b2 = self.nodes[self.nodes[i]['ch'][0]], self.nodes[self.nodes[i]['ch'][1]]
        F1, F2 = f[:, b1['lo']:b1['hi']], f[:, b2['lo']:b2['hi']]
        return np.maximum(F1.max(1) - F2.min(1), F2.max(1) - F1.min(1))/self.r[i]


class Flow:
    """T[s,j,c], prob p[s]; everything of 6.1, 6.2 that does not depend on tau"""
    def __init__(self, M, T, p, f, nstar):
        self.M, self.T, self.p, self.f, self.nstar = M, T, p, f, nstar
        S, A, nc = T.shape
        assert abs(T.sum(2)).max() < 1e-9*max(1, abs(T).max())
        self.eps = 1.0/(nstar + 2)
        self.Tn = M.nodesum(T)                       # S,A,nn
        self.cum = np.concatenate([np.zeros((S, 1, M.nn)), np.cumsum(self.Tn, axis=1)], axis=1)*M.h
        self.th = self.eps*M.size/M.nc               # theta_j(b) for atoms in [0,1]
        self.rhoj = np.einsum('s,sjb->jb', p, np.abs(self.Tn)) + self.th    # A,nn
        self.pmin = p.min()
        # H density: hvar[t,beta] for t=0..A   (t in hZ, interior points)
        ext = np.concatenate([np.zeros((S, 1, M.nn)), self.Tn, np.zeros((S, 1, M.nn))], axis=1)
        dT = np.abs(np.diff(ext, axis=1))            # S, A+1, nn   (t=0..A)
        EdT = np.einsum('s,stb->tb', p, dT)
        thj = np.zeros((A+1, M.nn)); thj[0] = self.th; thj[A] = self.th
        self.hvar = np.zeros((A+1, M.nn))
        self.hvarT = np.zeros((A+1, M.nn))
        for i in M.inner:
            a, b = M.nodes[i]['ch']
            self.hvar[:, i] = EdT[:, a] + EdT[:, b] + thj[:, a] + thj[:, b]
            self.hvarT[:, i] = EdT[:, a] + EdT[:, b]
        self.cumH = np.concatenate([np.zeros((1, M.nn)), np.cumsum(self.hvar, axis=0)], axis=0)
        self.B0 = float(np.einsum('s,sjc->', p, np.abs(T))*M.h + sum(M.r[i]*self.hvarT[:, i].sum() for i in M.inner))
        self.B = 3 + self.B0
        # potentials
        self.w1 = np.full((A+1, M.nn), np.nan)
        jt = np.minimum(np.arange(A+1), A-1)
        for i in M.inner:
            a, b = M.nodes[i]['ch']
            self.w1[:, i] = self.rhoj[jt, a]/(self.rhoj[jt, a] + self.rhoj[jt, b])
        self.P = np.zeros((A+1, M.nn))
        for i in range(M.nn-1, -1, -1):
            if not M.nodes[i]['ch']:
                self.P[:, i] = f[:, M.lo[i]]
            else:
                a, b = M.nodes[i]['ch']
                assert a > i and b > i
                self.P[:, i] = self.w1[:, i]*self.P[:, a] + (1-self.w1[:, i])*self.P[:, b]
        self.u = np.full((A+1, M.nn), np.nan)
        for i in M.inner:
            a, b = M.nodes[i]['ch']
            self.u[:, i] = self.P[:, a] - self.P[:, b]
        # omega_t(c | b): store omega from root of each node lazily
        self._om = {}

    def omega(self, b):
        """omega_t({c}|b), array (A+1, size b)"""
        M = self.M
        if b in self._om:
            return self._om[b]
        if not M.nodes[b]['ch']:
            o = np.ones((M.A+1, 1))
        else:
            x, y = M.nodes[b]['ch']
            w = self.w1[:, b][:, None]
            o = np.concatenate([w*self.omega(x), (1-w)*self.omega(y)], axis=1)
        self._om[b] = o
        return o

    def cl(self, t):
        return min(max(t, 0), self.M.A)

    def Ns(self, lo, hi, b):
        lo, hi = self.cl(lo), self.cl(hi)
        return self.cum[:, hi, b] - self.cum[:, lo, b]

    def rho(self, lo, hi, b):
        l, u = self.cl(lo), self.cl(hi)
        return float(self.p @ np.abs(self.cum[:, u, b] - self.cum[:, l, b]) + (u-l)*self.M.h*self.th[b])

    def H(self, lo, hi, beta):
        """sum over t in hZ, lo<t<hi of hvar"""
        a = max(lo+1, 0); b = min(hi-1, self.M.A)
        if b < a: return 0.
        return float(self.cumH[b+1, beta] - self.cumH[a, beta])

    def x(self, lo, hi, b):
        return (self.P[self.cl(hi), b] - self.P[self.cl(lo), b])/((hi-lo)*self.M.h)

    def xp(self, lo, hi, b):
        f = self.f; M = self.M
        o = self.omega(b)[self.cl(lo)]
        return float(o @ (f[self.cl(hi), M.lo[b]:M.hi[b]] - f[self.cl(lo), M.lo[b]:M.hi[b]]))/((hi-lo)*M.h)


class Forest:
    """windows of the grids tau+G_n with parameter lam: Lambda=R^lam"""
    def __init__(self, M, lam, tau, nstar):
        self.M, self.lam, self.tau, self.nstar = M, lam, tau, nstar
        assert nstar >= lam >= 1
        self.L = M.R**lam
        self.windows = []       # list of (n,a,b)
        self.par = {}
        self.ch = {}
        self.isnode = {}
        R, A = M.R, M.A
        Ln = R**(M.Np + nstar)
        self.roots = []
        a0 = (0 - tau)//Ln - 1
        for a in range(a0, a0+4):
            W = (-nstar, a, 0)
            if self.meets(W): self.roots.append(W)
        stack = list(self.roots)
        for W in self.roots: self.par[W] = None
        while stack:
            W = stack.pop()
            self.windows.append(W)
            n, a, b = W
            c = []
            if self.is_final(W):
                self.ch[W] = c; continue
            if M.nodes[b]['ch'] and n == M.rk[b] - lam:     # window at a node
                self.isnode[W] = True
                for e in (0, 1):
                    be = M.nodes[b]['ch'][e]
                    if M.rk[be] == M.rk[b]:
                        c.append((n, a, be))
                    else:
                        for q in range(R):
                            X = (n+1, a*R+q, be)
                            if self.meets(X): c.append(X)
            else:
                self.isnode[W] = False
                for q in range(R):
                    X = (n+1, a*R+q, b)
                    if self.meets(X): c.append(X)
            self.ch[W] = c
            for X in c:
                self.par[X] = W
                stack.append(X)

    def iv(self, W):
        n, a, b = W
        L = self.M.R**(self.M.Np - n)
        return self.tau + a*L, self.tau + (a+1)*L

    def meets(self, W):
        lo, hi = self.iv(W)
        return lo < self.M.A and hi > 0

    def is_final(self, W):
        n, a, b = W
        return n == self.M.Np and not self.M.nodes[b]['ch']

    def at_node(self, W):
        return self.isnode.get(W, False)

    def halves(self, W):
        n, a, b = W
        return [(n, a, be) for be in self.M.nodes[b]['ch']]

    def is_window(self, Y):
        return Y in self.ch

    def parts(self, Y):
        """parts of an element of W^+"""
        if self.is_window(Y):
            if self.is_final(Y): return []
            if self.at_node(Y): return self.halves(Y)
            return self.ch[Y]
        # a half which is not a window: time splitting
        n, a, b = Y
        out = []
        for q in range(self.M.R):
            X = (n+1, a*self.M.R+q, b)
            if self.meets(X): out.append(X)
        return out

    def wplus(self):
        s = set(self.windows)
        for W in self.windows:
            if self.at_node(W):
                for Y in self.halves(W): s.add(Y)
        return s
