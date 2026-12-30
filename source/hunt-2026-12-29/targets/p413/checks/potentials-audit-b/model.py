"""Small model for the crossing proposition (Prop. 26.8).

Normalized operator  H_t^U = lam^{-1} Delta + v(t+n1 w) + v(phi+t+n2 w) + U(n1-n2)
with the weight  B = beta on n1 = n2,  Ht = B (H_t^U - E) B.
v(x) = (sin 2 pi x - c3 sin 6 pi x)/norm, i.e. cos 2 pi x + c3 cos 6 pi x after the shift by 1/4;
this v is odd and v(x+1/2) = -v(x).
"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla

GOLD = (np.sqrt(5.0) - 1.0) / 2.0


class V:
    def __init__(self, c3=0.3, c5=0.0):
        self.c3, self.c5 = c3, c5
        x = np.linspace(0, 1, 200001)
        self.norm = 1.0
        self.norm = np.max(np.abs(self(x)))

    def __call__(self, x):
        p = 2 * np.pi
        return (np.sin(p * x) - self.c3 * np.sin(3 * p * x) + self.c5 * np.sin(5 * p * x)) / self.norm

    def d(self, x):
        p = 2 * np.pi
        return p * (np.cos(p * x) - 3 * self.c3 * np.cos(3 * p * x) + 5 * self.c5 * np.cos(5 * p * x)) / self.norm


def tstar(phi, p, w, branch=0):
    """solution of 2 t + phi + p w = 0 mod 1"""
    t = -(phi + p * w) / 2.0 + 0.5 * branch
    return t - np.floor(t)


class Crossing:
    def __init__(self, v, lam, w, eta, p, branch, f, E, L, beta2=None):
        """f: dict j -> value of f(j)/lam (already normalized)."""
        self.v, self.lam, self.w, self.eta, self.p, self.E, self.L = v, lam, w, eta, p, E, L
        self.phi = 0.5 + eta
        self.ts = tstar(self.phi, p, w, branch)
        # I = {n : |n-p/2| <= L}
        lo = int(np.ceil(p / 2.0 - L)); hi = int(np.floor(p / 2.0 + L))
        self.I = np.arange(lo, hi + 1)
        m = len(self.I)
        self.m = m
        n1, n2 = np.meshgrid(self.I, self.I, indexing='ij')
        self.n1, self.n2 = n1.ravel(), n2.ravel()
        U = np.zeros(m * m)
        for j, val in f.items():
            U[self.n1 - self.n2 == j] = val
        self.U = U
        f0 = f.get(0, 0.0)
        a = abs(eta)
        wE = min(1.0, max(abs(E - f0), a))
        self.wE = wE
        self.beta2 = 1.0 / wE if beta2 is None else beta2
        B = np.ones(m * m)
        B[self.n1 == self.n2] = np.sqrt(self.beta2)
        self.B = B
        e = np.ones(m - 1)
        A = sp.diags([e, e], [-1, 1])
        Id = sp.identity(m)
        D = (sp.kron(A, Id) + sp.kron(Id, A)) / lam
        Bd = sp.diags(B)
        self.K = (Bd @ D @ Bd).tocsc()
        self.K0 = D.tocsc()

    def pot(self, s):
        t = self.ts + s / 2.0
        v = self.v
        W = v(t + self.n1 * self.w) + v(self.phi + t + self.n2 * self.w) + self.U - self.E
        return self.B ** 2 * W

    def dpot(self, s):
        t = self.ts + s / 2.0
        v = self.v
        return self.B ** 2 * 0.5 * (v.d(t + self.n1 * self.w) + v.d(self.phi + t + self.n2 * self.w))

    def T(self, s):
        return self.K + sp.diags(self.pot(s))

    def near(self, s, k=8, want_vec=False):
        """k eigenvalues nearest to 0 with derivatives in s"""
        T = self.T(s).tocsc()
        try:
            mu, X = spla.eigsh(T, k=k, sigma=0.0, which='LM')
        except Exception:
            mu, X = spla.eigsh(T + 1e-13 * sp.identity(T.shape[0]), k=k, sigma=0.0, which='LM')
        dp = self.dpot(s)
        dmu = np.einsum('ij,i,ij->j', X, dp, X)
        o = np.argsort(np.abs(mu))
        if want_vec:
            return mu[o], dmu[o], X[:, o]
        return mu[o], dmu[o]


def measure_small(cr, s0, ngrid, deltas, k=8):
    """approximate measure of {|s|<=s0 : sigma_min < delta} by first order interpolation of the eigenvalues"""
    h = 2 * s0 / ngrid
    s = -s0 + h * (np.arange(ngrid) + 0.5)
    out = np.zeros(len(deltas))
    smin = np.zeros(ngrid)
    slopes = np.zeros(ngrid)
    for i, si in enumerate(s):
        mu, dmu = cr.near(si, k)
        smin[i] = abs(mu[0]); slopes[i] = dmu[0]
        # union over eigenvalues of {x in [-h/2,h/2] : |mu+dmu x| < delta}
        for d_i, dl in enumerate(deltas):
            iv = []
            for a, b in zip(mu, dmu):
                if abs(b) < 1e-300:
                    if abs(a) < dl: iv.append((-h / 2, h / 2))
                    continue
                x1, x2 = sorted(((-dl - a) / b, (dl - a) / b))
                x1, x2 = max(x1, -h / 2), min(x2, h / 2)
                if x2 > x1: iv.append((x1, x2))
            iv.sort(); tot = 0; cur = None
            for x1, x2 in iv:
                if cur is None: cur = [x1, x2]
                elif x1 <= cur[1]: cur[1] = max(cur[1], x2)
                else: tot += cur[1] - cur[0]; cur = [x1, x2]
            if cur is not None: tot += cur[1] - cur[0]
            out[d_i] += tot
    return s, smin, slopes, out
