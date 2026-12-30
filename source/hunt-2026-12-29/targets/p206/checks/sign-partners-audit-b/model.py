"""Small but faithful model of Steps B and C (5.6, 5.7) of NOTE-SIGN-PARTNERS.md (version 1).  Written from the text, not from the author's scripts.

Given "state":  m' = 0, m'' = m2 in {1,2},  x(t,a), y(t,a) smooth with avg_K(xy) = 0 pointwise (S6), alpha = 1,
frozen set F = {|t-t0| <= .01, a'' in a small cube around a0}  (a set that depends on a'', so that the
number n_U of sheets kappa in U can be smaller than |K|).

All objects (reference points, dyadic vectors, walls with a true prime q, cells, sheets, numbering, q0, h0, carriers,
gadgets) are built by the recipe of the text.  Constants: M0 = 32, M = 64 (as small as the text allows for r0 = 1/16), sigma = 2.
"""
import numpy as np, math, random
from fractions import Fraction as Fr
from gad import Gadget, smoothstep, wht

def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def next_prime_1mod4(n):
    n = int(n)
    while not (n % 4 == 1 and is_prime(n)): n += 1
    return n

def leg_table(q):
    S = -np.ones(q, dtype=np.int8)
    r = np.arange(1, (q + 1) // 2, dtype=np.int64)
    S[(r * r) % q] = 1; S[0] = 0
    return S

dist = lambda z: abs((np.asarray(z) + 0.5) % 1.0 - 0.5)          # distance to the nearest integer
sgnd = lambda z: (np.asarray(z) + 0.5) % 1.0 - 0.5

def rho(b):
    """Lemma 3.1, b (...,2)"""
    c = np.cos(2 * np.pi * b); s = np.sin(2 * np.pi * b)
    P = s[..., 0] * s[..., 1]
    return (c[..., 0] + c[..., 1] + P) / np.sqrt(c[..., 0] ** 2 + c[..., 1] ** 2 + P ** 2)

def cut(s, r1, r2):
    """1 for |s| <= r1, 0 for |s| >= r2, smooth"""
    return smoothstep((r2 - abs(s)) / (r2 - r1))

class State:
    """x, y with (S6).  Variables t, a'' (m2 components)."""
    def __init__(self, m2):
        self.m2 = m2; self.t0 = 0.0; self.a0 = 0.25; self.r0 = 1 / 16; self.alpha = 1.0
    def inF(self, t, a, r=0.0):
        """(t,a) in F^[r]"""
        return (dist(t - self.t0) <= .01 + r) & (dist(a - self.a0) <= .01 + r).all(-1)
    def xy(self, t, a):
        t = np.asarray(t, float); a = np.asarray(a, float)
        a1 = a[..., 0]
        # region 1: t near 0: x = g5 * (1 - cutoff(a near a0)), y = 0
        g5 = cut(sgnd(t - self.t0), .06, .11)
        far = 1 - np.prod(cut(sgnd(a - self.a0), .01 + 4 * self.r0 * 1.0001, .01 + 4 * self.r0 + .2), axis=-1)
        # (the cube of half-width .01+4 r0 = .26 around a0 does not meet its translate by 1/2 up to the cutoff)
        x = .93 * g5 * far; y = np.zeros_like(x)
        # region 2: t near .35 and .65 (outside F^[4 r0]): generic isotropic vectors (all four of x_e,x_o,y_e,y_o non-zero)
        for c, sg in ((.35, 1.0), (.65, -1.0)):
            w = cut(sgnd(t - c), .02, .05)
            g1 = w; g2 = .55 + .2 * np.cos(2 * np.pi * t); g3 = .45 - .1 * sg * np.sin(2 * np.pi * t); g4 = w * .9
            xx = g1 * g2 - g1 * g3 * np.cos(2 * np.pi * a1)
            yy = .5 * g3 * g4 * np.sin(4 * np.pi * a1) + g2 * g4 * np.sin(2 * np.pi * a1)
            if self.m2 == 2:                       # factor that is K-invariant in a_2
                yy = yy * (1 + .3 * np.cos(4 * np.pi * a[..., 1]))
            if sg > 0: x = x + xx; y = y + yy
            else:      x = x - yy; y = y + xx      # roles exchanged: gives pairs of type 2
        return x, y

class Walls:
    """c_W, c'_W of Lemma 4.1 for zeta_W(w,p) = 1 - prod(1 - zeta_0(xi_i)), xi_0 = Mw, xi_i = M p_i + w"""
    def __init__(self, M, D, q=None):
        self.M, self.D = M, D
        self.q = q or next_prime_1mod4((16 * (M + D)) ** 2)
        self.eps = 1 / (4.4 * self.q)
        self.leg = leg_table(self.q)
        self.cache = {}
    def zeta0(self, z): return smoothstep((2 * self.eps - dist(z)) / self.eps)
    def oneminus(self, w, p):
        """1 - zeta_W; w (...), p (...,D)"""
        v = 1 - self.zeta0(self.M * w)
        return v * np.prod(1 - self.zeta0(self.M * p + np.asarray(w)[..., None]), axis=-1)
    def kap(self, j):
        j = np.asarray(j) % self.q
        return np.where(j == 0, 1 / self.q, (1 + self.leg[j] * math.sqrt(self.q)) / self.q)
    def fibre(self, w, p):
        """points j of the q-fibre {w + j/q} in supp zeta_W with their zeta values"""
        q, M = self.q, self.M
        centres = np.concatenate([np.arange(M) / M, (-M * p) % 1.0])
        j = np.round(q * ((centres - w) % 1.0)).astype(np.int64) % q
        j = np.unique(j)
        z = 1 - self.oneminus(w + j / q, np.broadcast_to(p, (len(j), self.D)))
        keep = z > 0
        assert keep.sum() <= M + self.D <= math.sqrt(q) / 16 + 1e-9
        return j[keep], z[keep]
    def solve(self, w, p):
        j, z = self.fibre(w, p); q = self.q
        if len(j) == 0: return j, z, np.zeros(0), np.zeros(0)
        A = self.kap(j[None, :] - j[:, None]); np.fill_diagonal(A, 0)
        b = np.linalg.solve(np.eye(len(j)) + z[:, None] * A / (1 + 1 / q), z / (1 + 1 / q))
        bp = np.linalg.solve(np.eye(len(j)) - z[:, None] * A / (1 - 1 / q), z / (1 - 1 / q))
        return j, z, b, bp
    def intb(self, p, G=256):
        """int b dw for fixed p, trapezoidal rule in y in [0,1/q)"""
        key = tuple(np.round(p, 14))
        if key not in self.cache:
            self.cache[key] = sum(self.solve(g / (G * self.q), p)[2].sum() for g in range(G)) / (G * self.q)
        return self.cache[key]
    def c(self, w, p):
        """(c_W, c'_W) at one point"""
        j, z, b, bp = self.solve(w, p)
        nz = j != 0
        kp = self.kap(j[nz]); Tb = (kp * b[nz]).sum(); Tbp = (kp * bp[nz]).sum()
        om = float(self.oneminus(np.float64(w), p))
        return om * (1 - Tb) / (1 - 2 * self.intb(p)), om * (1 + Tbp)
    def c_fibre(self, w, p):
        """c_W, c'_W, 1-zeta_W on the whole q-fibre w + j/q"""
        q = self.q; j, z, b, bp = self.solve(w, p)
        k0 = self.kap(np.arange(q)); k0[0] = 0
        Tb = np.zeros(q); Tbp = np.zeros(q)
        for jj, b1, b2 in zip(j, b, bp):       # T b(i) = sum_{i'} kappa(i'-i) b(i')
            kk = np.roll(k0[::-1], 1)              # kk[i] = k0[-i]
            r = np.roll(kk, jj)                    # r[i] = k0[jj-i]
            Tb += b1 * r; Tbp += b2 * r
        om = np.ones(q); om[j] = 1 - z
        return om * (1 - Tb) / (1 - 2 * self.intb(p)), om * (1 + Tbp), om

class Labels:
    """4.2 with toy constants q1 = 257 (sqrt(257)/16 > 1), n1, M1"""
    def __init__(self, q1=257, n1=2, M1=3):
        self.q1, self.n1, self.M1 = q1, n1, M1
        self.leg = leg_table(q1)
        self.k = (1 + self.leg * math.sqrt(q1)) / q1
        G = 4096
        y = np.arange(G) / (G * q1)
        self.mean_b = (self.zeta1(y) + self.zeta1(y - 1 / q1)).mean() / q1 / (1 + 1 / q1)
    def zeta1(self, z): return smoothstep((.49 / self.q1 - dist(z)) / ((.49 - .25) / self.q1))
    def c1(self, z):
        """c_1, c_1', 1-zeta_1 at z (array)"""
        z = np.asarray(z, float); q = self.q1
        j = np.round(-sgnd(z) * q).astype(int)            # the only fibre point z + j/q that can lie in supp zeta_1
        zz = self.zeta1(z + j / q)
        b = zz / (1 + 1 / q); bp = zz / (1 - 1 / q)
        T = np.where(j % q == 0, 0.0, self.k[j % q])
        om = 1 - self.zeta1(z)
        return om * (1 - T * b) / (1 - 2 * self.mean_b), om * (1 + T * bp), om
    def cS(self, u, t):
        z = np.asarray(u) - np.array([self.M1 ** nu * t for nu in range(1, self.n1 + 1)])
        a, b, c = self.c1(z)
        return a.prod(), b.prod(), c.prod()

def lemma43_float(x, y, sigma):
    """dyadic isotropic approximation with denominator 2^sigma, exact Fractions; brute force improvement of the proof's recipe:
    all pairs near (x,y) for |K| = 2, recipe for |K| = 4"""
    K = len(x); s = 2 ** sigma
    cand = lambda v: [Fr(0)] if v == 0 else [Fr(k, s) for k in range(-s, s + 1) if abs(k / s - v) <= 1.01 / s or k == round(v * s)]
    best = None
    import itertools
    cx = [cand(v) for v in x]; cy = [cand(v) for v in y]
    for xo in itertools.product(*cx):
        for yo in itertools.product(*cy):
            if sum(a * b for a, b in zip(xo, yo)) == 0:
                e = max(max(abs(float(a) - v) for a, v in zip(xo, x)), max(abs(float(a) - v) for a, v in zip(yo, y)))
                if best is None or e < best[0]: best = (e, xo, yo)
    if best is None:
        return lemma43_float_wide(x, y, sigma)
    return best

def lemma43_float_wide(x, y, sigma):
    import itertools
    s = 2 ** sigma; best = None
    cand = lambda v: [Fr(0)] if v == 0 else sorted((Fr(k, s) for k in range(-s, s + 1)), key=lambda f: abs(float(f) - v))[:5]
    for xo in itertools.product(*[cand(v) for v in x]):
        for yo in itertools.product(*[cand(v) for v in y]):
            if sum(a * b for a, b in zip(xo, yo)) == 0:
                e = max(max(abs(float(a) - v) for a, v in zip(xo, x)), max(abs(float(a) - v) for a, v in zip(yo, y)))
                if best is None or e < best[0]: best = (e, xo, yo)
    return best

class StepB:
    def __init__(self, m2=1, sigma=2, M0=32, M=64, seed=0):
        self.st = State(m2); self.m2 = m2; self.sigma = sigma; self.M0, self.M = M0, M
        assert M0 >= 2 / self.st.r0 and M0 >= 32 and M >= 2 * M0
        self.m = m2; self.D = 1 + self.m + 2 * sigma
        self.W = Walls(M, self.D); self.Lab = Labels()
        self.eps = self.W.eps
        self.seed = seed; self.cells = {}
        self.nK = 2 ** m2; self.nS = 2 ** sigma
        self.n_hat = m2 + 2 * sigma                          # K^ = (Z/2)^n_hat, bits: kappa, kappa_Q, kappa_H
        self.shifts = 0.5 * ((np.arange(2 ** self.n_hat)[:, None] >> np.arange(self.n_hat)) & 1)
    # ---- geometry
    def p_of(self, t, A):
        """A = (a'', a^Q, a^H) (n_hat components)"""
        return np.concatenate([np.asarray(t)[..., None], (2 * A) % 1.0], axis=-1) % 1.0
    def omega(self, w, p):
        xi = np.concatenate([(self.M * np.asarray(w))[..., None], self.M * p + np.asarray(w)[..., None]], axis=-1)
        return dist(xi).min(-1)
    def cell_and_sheet(self, t, A, w):
        """cell label (i0; n_1..n_D) and the number of the sheet as an integer (bits).  The numbering: in the cell w is lifted to
        [i0/M,(i0+1)/M) and p_i to p~_i = (n_i - w + s_i)/M, 0<s_i<1; the sheet 'kappa' is {A_i = p~_{i+1}/2 + kappa_i}."""
        M = self.M; w = w % 1.0; p = self.p_of(t, A)
        i0 = math.floor(M * w)
        z = M * p + w; n = np.floor(z).astype(int)
        pt = p - (n >= M)                                     # p~ = p or p - 1
        n = n % M
        k = np.round(2 * ((A - pt[1:] / 2) % 1.0)).astype(int) % 2
        assert np.allclose(dist(A - pt[1:] / 2 - k / 2), 0, atol=1e-9)
        return (i0,) + tuple(int(v) for v in n), int((k << np.arange(self.n_hat)).sum())
    def cell_data(self, key):
        """x°, y° on K, U-membership, q0(kappa,.), h0(kappa,.), pairing: chosen once for each cell (deterministic function of the key)"""
        if key in self.cells: return self.cells[key]
        rnd = random.Random(repr((self.seed, key)))
        M = self.M; i0, n = key[0], np.array(key[1:])
        w = (i0 + .5) / M; pt = (n - w + .5) / M              # the centre of the cell (lifted)
        # reference point beta in the grid N = (1/M0 Z)^{1+m}, distance <= 1/M0 from the centre
        beta = np.round(pt[:1 + self.m] * self.M0) / self.M0
        kap = 0.5 * ((np.arange(self.nK)[:, None] >> np.arange(self.m2)) & 1)
        bk = beta[None, 1:] / 2 + kap                          # beta_kappa, the points over beta (t = beta[0])
        bt = np.full(self.nK, beta[0])
        xb, yb = self.st.xy(bt, bk)
        xb = np.where(abs(xb) < 1e-14, 0, xb); yb = np.where(abs(yb) < 1e-14, 0, yb)
        assert abs((xb * yb).sum()) < 1e-12
        err, xo, yo = lemma43_float(list(xb), list(yb), self.sigma)
        assert sum(a * b for a, b in zip(xo, yo)) == 0
        # sheets that meet F^[2 r0]: test on the (t,a)-projection of the sheet (a box moved by w): conservative exact test by sampling
        S = 9
        U = np.zeros(self.nK, bool)
        # projection: t in arcs, a = p~/2 + kappa; w runs over the cell as well
        ws = (i0 + (np.arange(3) + .5) / 3) / M
        g = (np.arange(S)) / (S - 1)
        grids = np.meshgrid(*([g] * (1 + self.m)), indexing='ij'); gg = np.stack([a.ravel() for a in grids], -1)
        for k in range(self.nK):
            hit = False
            for w1 in ws:
                P = (n[:1 + self.m] - w1 + gg) / M
                hit |= self.st.inF(P[:, 0], P[:, 1:] / 2 + kap[k], 2 * self.st.r0).any()
            U[k] = not hit
            if hit: assert xo[k] == 0 and yo[k] == 0
        def spread(v):
            c = int(abs(v) * self.nS); s = [int(np.sign(float(v)))] * c + [0] * (self.nS - c); rnd.shuffle(s); return s
        q0 = np.array([spread(v) for v in xo]); h0 = np.array([spread(v) for v in yo])
        d = dict(xo=np.array([float(v) for v in xo]), yo=np.array([float(v) for v in yo]), U=U, q0=q0, h0=h0, err=err)
        # pairing (5.7(1))
        nK, nS = self.nK, self.nS
        idx = np.arange(nK * nS * nS)
        kk = idx % nK; kq = (idx // nK) % nS; kh = idx // (nK * nS)
        Q = q0[kk, kq]; H = h0[kk, kh]
        plus = [int(i) for i in idx if Q[i] * H[i] == 1]; minus = [int(i) for i in idx if Q[i] * H[i] == -1]
        assert len(plus) == len(minus)
        rnd.shuffle(minus)
        gad = {}
        for a, b in zip(plus, minus):
            typ = 1 if Q[a] == Q[b] else 2
            assert (typ == 1 and H[a] == -H[b]) or (typ == 2 and Q[a] == -Q[b] and H[a] == H[b])
            gad[a] = (typ, a ^ b); gad[b] = (typ, a ^ b)
        for i in idx:
            if int(i) not in gad and (Q[i] != 0 or H[i] != 0): gad[int(i)] = ('Q' if Q[i] != 0 else 'H', 0)
        d.update(Q=Q, H=H, gad=gad, npairs=len(plus))
        self.cells[key] = d
        return d
    # ---- the functions on the K^-orbit of a point of Omega
    def orbit(self, t, A, w, delta1):
        """all quantities of 5.6(3),(4) at the points (t, A + shift, w), shift in K^ (sheet numbers returned)"""
        N = 2 ** self.n_hat; lam = math.sqrt(delta1); al = self.st.alpha
        key, z0 = self.cell_and_sheet(t, A, w)
        d = self.cell_data(key)
        z = np.arange(N) ^ z0                                 # sheet number of A + shift_i is z0 + i
        AA = (A + self.shifts) % 1.0
        # check that the numbering is compatible with translations
        for i in (1, N // 2, N - 1):
            k2, zz = self.cell_and_sheet(t, AA[i], w); assert k2 == key and zz == z[i]
        nK = self.nK
        kk = z % nK
        x, y = self.st.xy(np.full(N, t), AA[:, :self.m2])
        xo, yo = d['xo'][kk], d['yo'][kk]
        U = d['U'][kk]; nU = d['U'].sum()
        assert (x[~U] == 0).all() and (y[~U] == 0).all() and (xo[~U] == 0).all() and (yo[~U] == 0).all()
        q0 = d['Q'][z].astype(float); h0 = d['H'][z].astype(float)
        qs = q0 - xo; hs = h0 - yo; ex = x - xo; ey = y - yo; r = x * y - xo * yo
        An = [-lam * qs, ex / lam]; Bn = [ey / lam, -lam * hs]
        for tau in range(1, nK):
            sh = np.arange(N) ^ tau                           # index of the point translated by tau (tau in K: low bits)
            one = (U & U[sh]).astype(float)
            An.append(lam * al * one)
            Bn.append(-one * (r - r[sh]) / (lam * al * max(nU, 1)))
        return dict(key=key, z=z, x=x, y=y, xo=xo, yo=yo, q0=q0, h0=h0, qs=qs, hs=hs, ex=ex, ey=ey, r=r, U=U,
                    A=np.array(An), B=np.array(Bn), d=d, AA=AA)
