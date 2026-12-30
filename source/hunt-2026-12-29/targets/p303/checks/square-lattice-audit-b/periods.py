"""Periods (independent of the author's periods.py).
Omega = dlog w ^ eta0, eta0 = w dX / sqrt(Delta(X;w)), Delta = disc_Y(q) a quartic in X.
(x_-, S_b) ~ int_arc |per_v| dtheta ;  (x_-, h_j) ~ 4 pi |Im I(N_j)| ; (x_-, R_i^(j)) ~ 4 pi |Im I(N_j) - Im I(p_i)|."""
from coinfix import *

def agm(a, b):
    for _ in range(60):
        a1 = (a + b) / 2; b1 = np.sqrt(a * b + 0j)
        if abs(a1 - b1) > abs(a1 + b1): b1 = -b1
        a, b = a1, b1
        if abs(a - b) < 1e-16 * abs(a): break
    return a

def lattice(co):
    """co: quartic coefficients (low to high). basis of periods of dX/sqrt(co)"""
    e = np.roots(co[::-1]); a = co[4]
    if abs(a) < 1e-14: raise ValueError
    out = []
    for (i, j, k, l) in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        u = np.sqrt((e[i] - e[k]) * (e[j] - e[l]) + 0j); v = np.sqrt((e[i] - e[l]) * (e[j] - e[k]) + 0j)
        if abs(u - v) > abs(u + v): v = -v
        out.append(2j * np.pi / (np.sqrt(a + 0j) * agm(u, v)))
    out.sort(key=abs)
    return out[0], out[1], e

class Per:
    def __init__(self, K):
        self.K = K; self.D = quartic(K.q)
    def lat(self, w):
        co = self.D @ (w ** np.arange(self.D.shape[1]))
        o1, o2, e = lattice(co)
        return w * o1, w * o2, e, co
    def realimag(self, w):
        """|w|=1 : primitive real and imaginary periods of eta0"""
        o1, o2, e, co = self.lat(w)
        re = im = None
        for m in range(-4, 5):
            for n in range(-4, 5):
                if np.gcd(m, n) != 1: continue
                t = m * o1 + n * o2
                if abs(t.imag) < 1e-7 * abs(t) and (re is None or abs(t) < re): re = abs(t)
                if abs(t.real) < 1e-7 * abs(t) and (im is None or abs(t) < im): im = abs(t)
        return re, im
    def W(self, w, n=64):
        """W(w) = int dk / p_C, |w|<1 (or near an N/G phase) : trapezoid on |X|=|z| identifies the lattice vector"""
        if abs(w) < 1e-9:
            return 1.0 + 0j
        o1, o2, e, co = self.lat(w)
        r = np.sqrt(abs(w))
        # geometric mean of inner/outer root moduli as contour radius
        ae = sorted(abs(e)); rad = np.sqrt(ae[1] * ae[2])
        while True:
            th = 2 * np.pi * (np.arange(n)) / n
            X = rad * np.exp(1j * th)
            val = np.polyval(co[::-1], X)
            # continuous square root along the circle
            s = np.sqrt(val)
            fl = np.ones(n)
            for i in range(1, n):
                if abs(s[i] - s[i - 1] * fl[i - 1]) > abs(s[i] + s[i - 1] * fl[i - 1]): fl[i] = -1
            s = s * fl
            if abs(s[0] - s[-1]) > abs(s[0] + s[-1]):
                n *= 2
                if n > 200000: raise ValueError('sqrt not single valued')
                continue
            t = np.mean(X / s)                 # (1/2 pi i) int dX/sqrt
            # lattice coordinates of 2 pi i * w * t
            v = 2j * np.pi * w * t
            M = np.array([[o1.real, o2.real], [o1.imag, o2.imag]])
            c = np.linalg.solve(M, [v.real, v.imag])
            if max(abs(c - np.round(c))) < 0.02:
                v = round(c[0]) * o1 + round(c[1]) * o2
                return v / (2j * np.pi * w)
            n *= 2
            if n > 400000: raise ValueError('no convergence %s' % c)
    def I(self, w, segs=6, ng=24):
        """int_0^w W dw along the ray ; sign fixed by W(0)=1 and continuity"""
        x, g = np.polynomial.legendre.leggauss(ng)
        # graded towards the end point
        ed = np.concatenate([[0], 1 - 0.5 ** np.arange(1, segs), [1]])
        tot = 0; last = 1.0
        for a, b in zip(ed[:-1], ed[1:]):
            for xi, gi in zip(x, g):
                t = a + (b - a) * (xi + 1) / 2
                v = self.W(t * w)
                if abs(v - last) > abs(v + last): v = -v
                last = v
                tot += v * gi * (b - a) / 2 * w
        return tot

def arcs(K):
    """positions: dict with N phases (arc, neighbours) in counterclockwise order"""
    L = K.word(); n = len(L)
    res = []
    for i in range(n):
        if L[i][1] == 'N':
            res.append(i)
    return L, res

def int_arc(P, a, b, which, ng=60, parts=1):
    """int over (a,b) of the primitive imaginary ('v') or real ('r') period"""
    x, g = np.polynomial.legendre.leggauss(ng)
    tot = 0
    ed = np.linspace(a, b, parts + 1)
    for u, v in zip(ed[:-1], ed[1:]):
        for xi, gi in zip(x, g):
            t = u + (v - u) * (xi + 1) / 2
            re, im = P.realimag(np.exp(1j * t))
            tot += (im if which == 'v' else re) * gi * (v - u) / 2
    return tot

if __name__ == '__main__':
    rng = np.random.default_rng(1)
    for t in range(6):
        K = Coin2(haar(rng)); P = Per(K)
        L, idx = arcs(K)
        print('r', len(L), 'W(0.001)', P.W(0.001), 'W(0.3+0.2j)', P.W(0.3 + 0.2j))
        # brute force check of W
        w = 0.3 + 0.2j; z = np.sqrt(w); n = 200; k = np.arange(n) * 2 * np.pi / n
        d1 = z * np.exp(1j * k)[:, None]; d2 = z * np.exp(-1j * k)[:, None]; d3 = z * np.exp(1j * k)[None, :]; d4 = z * np.exp(-1j * k)[None, :]
        d = [d1, d2, d3, d4]; p = 0
        for S, v in K.m.items():
            q = (-1) ** len(S) * v
            for i in S: q = q * d[i]
            p = p + q
        print('   brute', np.mean(1 / p))
        Imax = []
        for i in idx:
            a, b = L[i][2]; w1 = np.exp(1j * (a + b) / 2)
            I1 = P.I(w1); Imax.append(I1)
            print('   N phase', a, b, 'I', I1, 'arc integral', int_arc(P, a, b, 'v'))
        for X, Y, w in K.complex_crit():
            if abs(w) < 1: print('   p', w, abs(w), P.I(w))
