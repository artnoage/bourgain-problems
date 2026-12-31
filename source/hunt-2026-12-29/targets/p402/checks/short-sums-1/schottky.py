"""A Schottky group in the sense of [BD, 2.1] with r=2, its exponent delta (transfer operator, Gauss-Legendre collocation),
the conformal measure m on Lambda with m(gamma E)=int_E |gamma'|^delta dm, and mu = c (1+x^2)^{-delta} m (Patterson-Sullivan, centre i),
cells I_a, partitions Z(tau)."""
import numpy as np

class Schottky:
    def __init__(self, centers, radii, bar, n=24):
        self.c = np.array(centers, float); self.r = np.array(radii, float); self.bar = bar
        self.A = len(centers); self.n = n
        x, w = np.polynomial.legendre.leggauss(n)
        self.gx = x; self.gw = w
        self.nodes = [self.c[a]+self.r[a]*x for a in range(self.A)]
        self.delta = self._delta()
        self.wt = self._measure()                         # weights at the nodes: int_{I_a} f dm = sum wt[a] f(nodes[a])
        # normalise mu
        Z = sum((self.wt[a]*(1+self.nodes[a]**2)**(-self.delta)).sum() for a in range(self.A))
        self.norm = 1/Z
        self.muw = [self.norm*self.wt[a]*(1+self.nodes[a]**2)**(-self.delta) for a in range(self.A)]

    # gamma_a(z) = c_a - r_a r_abar/(z-c_abar) maps the exterior of D_abar onto D_a
    def mat(self, a):
        b = self.bar[a]; c, c2, rr = self.c[a], self.c[b], self.r[a]*self.r[b]
        return np.array([[c, -c*c2-rr], [1.0, -c2]])/np.sqrt(rr)

    def _interp(self, a, y):
        """barycentric Lagrange interpolation matrix from nodes of I_a to the points y in I_a"""
        x = self.nodes[a]; t = (y-self.c[a])/self.r[a]; g = self.gx
        lam = (-1)**np.arange(self.n)*np.sqrt((1-g**2)*self.gw)
        D = t[:, None]-g[None, :]
        D[np.abs(D) < 1e-15] = 1e-15
        W = lam/D
        return W/W.sum(1)[:, None]

    def L(self, s):
        n, A = self.n, self.A
        M = np.zeros((n*A, n*A))
        for b in range(A):
            x = self.nodes[b]
            for a in range(A):
                if a == self.bar[b]: continue
                g = self.mat(a); den = g[1, 0]*x+g[1, 1]
                y = (g[0, 0]*x+g[0, 1])/den
                M[b*n:(b+1)*n, a*n:(a+1)*n] += (np.abs(den)**(-2*s))[:, None]*self._interp(a, y)
        return M

    def rad(self, s):
        return max(np.linalg.eigvals(self.L(s)).real)

    def _delta(self):
        lo, hi = 1e-6, 0.999999
        for _ in range(60):
            mid = (lo+hi)/2
            if self.rad(mid) > 1: lo = mid
            else: hi = mid
        return (lo+hi)/2

    def _measure(self):
        M = self.L(self.delta).T
        w, V = np.linalg.eig(M); i = np.argmin(abs(w-1)); v = V[:, i].real
        v = v/v.sum()
        return [v[a*self.n:(a+1)*self.n] for a in range(self.A)]

    def Z(self, tau, first=None):
        """partition Z(tau): list of (word, matrix of gamma_{a'}, last letter)"""
        out = []; stack = []
        for a in range(self.A):
            if first is None or a in first: stack.append(((a,), np.eye(2)))
        while stack:
            word, g = stack.pop()
            a = word[-1]
            lo, hi = self.c[a]-self.r[a], self.c[a]+self.r[a]
            y0, y1 = [(g[0, 0]*x+g[0, 1])/(g[1, 0]*x+g[1, 1]) for x in (lo, hi)]
            if abs(y1-y0) <= tau:
                out.append((word, g, a, min(y0, y1), max(y0, y1)))
            else:
                g2 = g@self.mat(a)
                for b in range(self.A):
                    if b != self.bar[a]: stack.append((word+(b,), g2))
        return out

    def mu_cell(self, cell):
        word, g, a = cell[:3]
        x = self.nodes[a]; den = g[1, 0]*x+g[1, 1]; y = (g[0, 0]*x+g[0, 1])/den
        # d mu = norm (1+y^2)^{-delta} dm(y), dm(y)=|den|^{-2 delta} dm(x)
        w = self.norm*self.wt[a]*np.abs(den)**(-2*self.delta)*(1+y**2)**(-self.delta)
        return y, w

G1 = Schottky([-3.0, -1.0, 1.0, 3.0], [0.9, 0.9, 0.9, 0.9], [2, 3, 0, 1])
G2 = Schottky([-3.0, -1.0, 1.0, 3.0], [0.45, 0.45, 0.45, 0.45], [2, 3, 0, 1])
if __name__ == '__main__':
    for G in (G1, G2):
        print('delta =', G.delta, ' spectral radius:', G.rad(G.delta))
        for tau in (0.3, 0.03, 0.003, 0.0003):
            Z = G.Z(tau); m = [G.mu_cell(c)[1].sum() for c in Z]; L = [c[4]-c[3] for c in Z]
            r = np.array(m)/np.array(L)**G.delta
            print(' tau=%g  #Z=%d  sum mu=%.12f  #Z tau^delta=%.3f  min,max mu/|I|^delta = %.3f %.3f  min |I|/tau=%.3f' % (tau, len(Z), sum(m), len(Z)*tau**G.delta, r.min(), r.max(), min(L)/tau))
