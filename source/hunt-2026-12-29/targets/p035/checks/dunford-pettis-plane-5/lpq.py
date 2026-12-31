"""Worst-case test of the deterministic content of Proposition 5.2 and Lemma 6.1 of NOTE-DUNFORD-PETTIS-PLANE.

A configuration is a finite set of strand points p=(x,T,D,e) with positions, lengths and D's spread over > 100 decades, random
subsets B_j of the levels F_j, random grids with law squares P_j and base squares Q_j, attached squares, o(Q) (first suitable
point in a random enumeration), and the recursion (4.6).  All geometry is done with integers (unit 2^-B).

f_J and W^ are NOT chosen.  For a pair of points which satisfy the geometric part (G2) of goodness, the program computes by linear
programming the maximum of |U(p)-U(p')| over ALL real values of
     f_J at the positions x(.), x^(.) of p, p', o(Q_j(x)), o(Q_j'(x')),   W^ at these points,   V(Q) for the squares of lower levels
which satisfy the statements used in the text, and nothing else:
  (S2) for all pairs of active points in the same law square;  (G3) with (2.4);  (G5);  (G6);  (G7);  Lemma 2.3 for the witnesses.
So the value of the LP is the exact worst constant that the hypotheses allow, and an incomplete case distinction would give
"unbounded" or a value above the bound of the case.  Lemma 6.1 is tested in the same way: max |V(p)-V(p')| over all pairs of good
points with (6.3), with (N1), (N2) checked geometrically and (N3) as constraints (for Case (beta) with the unknown number v').
"""
import os, sys, random
import numpy as np
import gmpy2
from gmpy2 import mpz
from scipy.optimize import linprog

B = 1400
TH = int(os.environ.get('TH', '50'))                                   # theta = 1/TH
K2 = 100
CD = 100*K2                               # c_D = 1/CD
K3 = 100*TH
K4 = 10*TH
K6 = 100*K3*TH
G0 = int(os.environ.get('G0', '10000'))                                # 1/(theta_0 eps')
IEPS2 = 3000*K6*CD*G0                     # 1/eps_2, table in 1.4
K0 = int(os.environ.get('K0', '100'))
K7 = int(os.environ.get('K7', '1000'))
K8 = 100*K7
IEPS = max(50, K3, 100*K0*K7, 600*K3*TH//IEPS2+1)     # 1/eps
CS = 2*K2*IEPS                            # 1/c_sigma
K9 = 4000*K4*IEPS*CD*G0
KAPPA = min(1.0/(1000*K9), 1.0/(20000.0*CD*G0*K6))
ETA = min(1.0/(100*K6), 1.0/(100*K8))
BETA5 = 1.0/(100*G0)
SCEN = float(os.environ.get('SCEN', '0.5'))        # share of the configurations made of nested clusters

def ilog2(v):
    return v.bit_length()-1

def flt(num, den):
    return float(gmpy2.mpfr(num)/gmpy2.mpfr(den))

class Config:
    def __init__(self, seed, M, angles, base_prob, nref):
        rng = random.Random(seed)
        self.rng, self.seed, self.angles = rng, seed, angles
        self.pts = []
        umax = rng.choice([20, 40, 80, 150])
        self.umax = umax
        if rng.random() < SCEN:
            self.scenario(M)
            M = 0
        for i in range(M):
            if i == 0:
                X, Y = mpz(0), mpz(0)
            else:
                px, py = self.pts[rng.randrange(len(self.pts))][:2]
                r = self.logu(0, umax)
                X, Y = self.shift(px, py, r)
            T = self.logu(0, umax*0.9)
            D = mpz(0) if rng.random() < 0.5 else T >> (1+int(rng.expovariate(1/40.0)))
            self.pts.append((X, Y, T, D, rng.choice(angles)))
        self.M = M = len(self.pts)
        self.base_prob = base_prob
        self.flag = [rng.random() < max(base_prob, 0.8*(SCEN > 0)) for _ in range(M)]
        self.build_levels()
        for _ in range(nref):
            self.refine()
        self.rank = list(range(self.M)); rng.shuffle(self.rank)      # the fixed enumeration for o(Q)

    def scenario(self, M):
        """nested clusters around one place: level k = a cluster of radius r_k of points with T ~ T_k, chosen such that the critical ratios
        delta_k/R between 1/3 and 10 K_3, R/(eps_2 T), sigma/(K R) occur often"""
        rng = self.rng
        pw = lambda a, b: int(2**rng.uniform(a, b)*2**40)
        if rng.random() < 0.4:                       # ring of points of the older level at distances (1..2)d, younger points within d/3
            d = self.logu(30, 60)
            T2 = d*IEPS2*pw(0, 3) >> 40
            T1 = T2*IEPS*IEPS2
            far = 0
            if rng.random() < 0.5:                   # one more (oldest) level above: then the ring has level 2
                T0 = T1*IEPS*pw(2, 5) >> 40
                X, Y = self.shift(mpz(0), mpz(0), T1*IEPS2)
                self.pts.append((X, Y, max(T0, T1*IEPS2*IEPS), mpz(0), self.angles[0])); far = 1
            for a in range(rng.randrange(3, 8)):
                rr = d*pw(0, 1) >> 40
                sx, sy = rng.choice([(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)])
                X, Y = self.shift(rr*sx*(5 if sx*sy else 7)//7, rr*sy*(5 if sx*sy else 7)//7, rr//5)
                self.pts.append((X, Y, T1*pw(-1, 1) >> 40, mpz(0) if rng.random() < 0.6 else rr*pw(-4, 0) >> 40, self.angles[0]))
            sc = pw(-6, -1.5)
            for a in range(rng.randrange(3, 7)):
                rr = d*sc >> 40
                X, Y = self.shift(mpz(0), mpz(0), rr)
                self.pts.append((X, Y, T2*pw(-1, 1) >> 40, mpz(0) if rng.random() < 0.6 else rr*pw(-4, 0) >> 40, rng.choice(self.angles)))
            return
        r = self.logu(0, 3)
        T = (r*pw(0, 8) >> 40)*IEPS*rng.choice([1, IEPS2, IEPS2*IEPS])
        if T.bit_length() > B+3: T = mpz(1) << (B+3); r = T//IEPS2
        rprev = None
        base = rng.choice(self.angles)
        while len(self.pts) < M:
            for _ in range(rng.choice([2, 3, 4, 6])):
                rr = r*pw(-1.5, 0.7) >> 40
                X, Y = self.shift(mpz(0), mpz(0), rr)
                TT = T*pw(-1, 1) >> 40
                D = mpz(0) if rng.random() < 0.5 else min(TT >> 1, rr*pw(-6, 0.5) >> 40)
                self.pts.append((X, Y, TT, D, base if rng.random() < 0.85 else rng.choice(self.angles)))
            low = T if rprev is None else min(T, rprev)
            Tn = (low*pw(-7, -1) >> 40)//IEPS
            cap = (Tn*pw(-6, 0) >> 40)//IEPS2
            u = rng.random()
            if u < 0.75 and r//(2*K3) <= cap: rn = min(cap, r*(pw(-1.0*ilog2(mpz(2*K3)), -1) if rng.random() < 0.4 else pw(-5, -0.5)) >> 40)
            else: rn = cap if rng.random() < 0.7 else cap//rng.choice([K3, K6, K7, IEPS])
            if Tn < (1 << 200) or rn < (1 << 100): break
            rprev, r, T = r, rn, Tn

    def logu(self, lo, hi):
        u = self.rng.uniform(lo, hi)*3.3219280948873626
        e = int(u)
        return mpz(int((1 << 60)/2**(u-e))) << (B-60-e)

    def shift(self, x, y, r):
        a, b = self.rng.uniform(-1, 1), self.rng.uniform(-1, 1)
        return x+(r*int(a*2**50) >> 50), y+(r*int(b*2**50) >> 50)

    def refine(self):
        """a new point near an old one, at a distance (or with a D) which is critical for one of the case distinctions"""
        rng = self.rng
        i = rng.randrange(self.M)
        p = self.pts[i]
        k = self.level[i]
        x, y = p[0], p[1]
        if k >= 2 and rng.random() < 0.45:         # cluster: more points of the older level at comparable distances
            old = [b for b in self.Bk[k-1]]
            if old:
                b = min(old, key=lambda t: max(self.dist(x, y, self.pts[t]), self.pts[t][3]))
                r = max(self.dist(x, y, self.pts[b]), self.pts[b][3])
                for _ in range(rng.choice([1, 2, 4])):
                    rr = (r*int(2**rng.uniform(-2, 1.5)*2**30)) >> 30
                    if rr < (1 << 40): return
                    X, Y = self.shift(x, y, rr)
                    T = (self.pts[b][2]*int(2**(rng.uniform(-1, 1))*2**30)) >> 30
                    D = mpz(0) if rng.random() < 0.5 else min(T >> 1, (rr*int(rng.uniform(0, 1.5)*2**30)) >> 30)
                    an = self.pts[b][4] if rng.random() < 0.8 else rng.choice(self.angles)
                    self.pts.append((X, Y, T, D, an)); self.flag.append(True); self.M += 1
                self.build_levels()
                return
        sg = self.sigma(k, x, y)
        cand = [sg//K4, sg//(K4*TH), sg, sg//TH, self.s(k, x, y), p[2]//IEPS2, p[3], sg//K8, sg//(K8*3)]
        if k >= 2:
            de = self.delta(k, x, y)
            cand += [de//K3, de//K3, de, de//2, de//3, de//4, de//20, de*20, de//(20*TH), de//K7, de//(3*K7)]
            sl = self.sigma(k-1, x, y)
            cand += [sl//K6, sl//K6, sl//(K6*TH), sl, sl//TH, sl//(2*K3*TH), sl//K8]
        R = rng.choice(cand)
        R = (R*int(2**(rng.uniform(-3, 3))*2**30)) >> 30
        if R < (1 << 40):
            return
        X, Y = self.shift(x, y, R)
        T = (p[2]*int(2**(rng.uniform(-2, 2))*2**30)) >> 30
        u = rng.random()
        if u < 0.25:                                # much shorter: next level
            T = T//IEPS if rng.random() < 0.5 else (T*int(2**(rng.uniform(-400, 0))*2**460)) >> 460
        elif u < 0.35:                              # much longer
            T = T*IEPS if rng.random() < 0.5 else T*IEPS*IEPS2
        if T < (1 << 60) or T.bit_length() > B+4:
            return
        D = mpz(0) if rng.random() < 0.4 else min(T >> 1, (R*int(rng.random()*2**30)) >> 30)
        an = p[4] if rng.random() < 0.6 else rng.choice(self.angles)
        self.pts.append((X, Y, T, D, an))
        self.flag.append(rng.random() < max(self.base_prob, 0.7))
        self.M += 1
        self.build_levels()

    # ---------- Section 3
    def dist(self, x, y, p):
        dx = x-p[0]; dy = y-p[1]
        return gmpy2.isqrt(dx*dx+dy*dy)

    def d(self, k, x, y):
        best = None
        for j in range(1, k):
            for i in self.Bk[j]:
                p = self.pts[i]
                v = max(self.dist(x, y, p), p[3])
                if best is None or v < best:
                    best = v
        return best

    def Tstar(self, k, x, y):
        best = mpz(0)
        for i in self.Rem[k]:
            p = self.pts[i]
            v = p[2]-self.dist(x, y, p)
            if v > best:
                best = v
        return best

    def s(self, k, x, y):
        t = self.Tstar(k, x, y)
        dd = self.d(k, x, y)
        return t if dd is None or t < dd else dd

    def build_levels(self):
        self.Bk, self.Fk, self.Rem, self.level = {}, {}, {1: list(range(self.M))}, {}
        k = 1
        while self.Rem[k]:
            F = [i for i in self.Rem[k] if self.pts[i][2]*IEPS >= self.s(k, self.pts[i][0], self.pts[i][1])]
            self.Fk[k] = F
            for i in F:
                self.level[i] = k
            self.Bk[k] = [i for i in F if self.flag[i]]
            Fs = set(F)
            self.Rem[k+1] = [i for i in self.Rem[k] if i not in Fs]
            k += 1
        self.K = k-1

    def trans(self, i, j):
        return abs(self.pts[i][4]-self.pts[j][4]) >= 10          # unit theta_0/10

    def Dk(self, k, x, y, pairs=False):
        F = self.Fk[k]
        v = sorted((max(self.dist(x, y, self.pts[i]), self.pts[i][3]), i) for i in F)
        best = None
        for b in range(1, len(v)):
            if best is not None and v[b][0] >= best:
                break
            for a in range(b):
                if self.trans(v[a][1], v[b][1]):
                    best = v[b][0]; break
        if not pairs or best is None:
            return best
        out = [(v[a][1], v[b][1]) for b in range(len(v)) for a in range(b) if v[b][0] <= 2*best and self.trans(v[a][1], v[b][1])]
        return best, out

    def sigma(self, k, x, y):
        a = self.s(k, x, y)//CS
        dd = self.Dk(k, x, y)
        if dd is not None:
            a = min(a, dd//CD)
        return a

    def delta(self, k, x, y):
        a = self.s(k-1, x, y)
        dd = self.d(k, x, y)
        return a if dd is None else min(a, dd)

    # ---------- Section 4: random squares
    def new_grids(self, gseed):
        r = random.Random((self.seed << 20) ^ gseed)
        self.gseed = gseed
        W = B+12
        self.sh = {('P', k): (mpz(r.getrandbits(W)), mpz(r.getrandbits(W))) for k in range(1, self.K+1)}
        self.sh.update({('Q', k): (mpz(r.getrandbits(W)), mpz(r.getrandbits(W))) for k in range(2, self.K+1)})
        self.cache, self.sqc, self.oc = {}, {}, {}
        if gseed % 4:
            for _ in range(r.choice([1, 2, 3, 6])):         # push boundaries to critical distances
                i = r.randrange(self.M)
                k = self.level[i]
                fam = r.choice('PQ'); j = k-r.randrange(2)
                if j < 1 or (fam == 'Q' and j < 2):
                    continue
                x, y = self.pts[i][0], self.pts[i][1]
                sq = self.square(fam, j, x, y)
                if sq is None:
                    continue
                L = mpz(1) << sq[0]
                a, b = self.sh[fam, j]
                u = (L*int(2**r.uniform(-0.1, 2)*2**40)) // (TH << 40)
                if r.random() < 0.15:
                    u = u >> r.randrange(0, 60)
                if r.random() < 0.5:
                    u = L-u
                if r.random() < 0.5:
                    a += u-((x+a) % L)
                else:
                    b += u-((y+b) % L)
                self.sh[fam, j] = (a % (mpz(1) << W), b % (mpz(1) << W))
                self.cache, self.sqc, self.oc = {}, {}, {}

    def square(self, fam, k, x, y):
        key0 = (fam, k, x, y)
        if key0 in self.sqc:
            return self.sqc[key0]
        r = self._square(fam, k, x, y)
        self.sqc[key0] = r
        return r

    def _square(self, fam, k, x, y):
        a, b = self.sh[fam, k]
        f = (lambda u, v: self.sigma(k, u, v)) if fam == 'P' else (lambda u, v: self.delta(k, u, v)//20)
        v0 = f(x, y)
        if v0 < 1024:
            return None
        j = ilog2(v0)+2
        while True:
            ix, iy = (x+a) >> j, (y+b) >> j
            key = (fam, k, j, ix, iy)
            ok = self.cache.get(key)
            if ok is None:
                half = mpz(1) << (j-1)
                L = mpz(1) << j
                X0, Y0 = (ix << j)-a, (iy << j)-b
                if fam == 'P':
                    ok = L*10001 <= f(X0+half, Y0+half)*10000
                else:
                    ok = all(f(X0+sx*half, Y0+sy*half) >= L for sx in (1, 0, 2) for sy in (1, 0, 2))
                self.cache[key] = ok
            if ok:
                if not (mpz(1) << j) <= v0 <= 3*(mpz(1) << j)+4:
                    raise AssertionError("(4.1)")
                return (j, ix, iy)
            j -= 1
            if j < 5:
                return None

    def corner(self, fam, k, sq):
        a, b = self.sh[fam, k]
        j, ix, iy = sq
        return (ix << j)-a, (iy << j)-b, mpz(1) << j

    def centre(self, k, sq):
        X0, Y0, L = self.corner('Q', k, sq)
        return X0+(L >> 1), Y0+(L >> 1)

    def bdist(self, fam, k, sq, x, y):
        X0, Y0, L = self.corner(fam, k, sq)
        return min(x-X0, X0+L-x, y-Y0, Y0+L-y)

    def dist_to_square(self, fam, k, sq, x, y):
        X0, Y0, L = self.corner(fam, k, sq)
        dx = max(X0-x, x-X0-L, mpz(0)); dy = max(Y0-y, y-Y0-L, mpz(0))
        return gmpy2.isqrt(dx*dx+dy*dy)

    def oQ(self, k, sq):
        """o(Q) for Q in Q_k, or None if Q is not attached"""
        key = (k, sq)
        if key in self.oc:
            return self.oc[key]
        X, Y = self.centre(k, sq)
        dd, ss = self.d(k, X, Y), self.s(k-1, X, Y)
        if dd is None or 2*dd >= ss:
            o = None
        else:
            suit = [(self.rank[i], i, j) for j in range(1, k) for i in self.Bk[j]
                    if 2*max(self.dist(X, Y, self.pts[i]), self.pts[i][3]) <= 3*dd]
            assert suit and all(t[2] == k-1 for t in suit), "(4.5)"
            o = min(suit)[1]
        self.oc[key] = o
        return o

    def geom_good(self, i):
        """(G2); None if a square does not exist (numerically too small)"""
        k = self.level[i]
        x, y = self.pts[i][:2]
        for fam, j in (('P', k), ('P', k-1), ('Q', k), ('Q', k-1)):
            if j < 1 or (fam == 'Q' and j < 2):
                continue
            sq = self.square(fam, j, x, y)
            if sq is None:
                return None
            if self.bdist(fam, j, sq, x, y)*TH <= (mpz(1) << sq[0]):
                return False
        return True

# ---------------------------------------------------------------- linear programs
class LP:
    """variables by name; constraints |sum c_i z_i| <= b ; maximize an objective"""
    def __init__(self):
        self.ix, self.rows, self.b = {}, [], []
    def v(self, name):
        return self.ix.setdefault(name, len(self.ix))
    def add(self, terms, bound):
        if bound > 1e7:                         # dropping a constraint only makes the maximum larger
            for n, _ in terms: self.v(n)
            return
        self.rows.append([(self.v(n), c) for n, c in terms]); self.b.append(bound)
    def maximum(self, terms):
        obj = [(self.v(n), c) for n, c in terms]
        n = len(self.ix)
        A = np.zeros((len(self.rows), n))
        for r, row in enumerate(self.rows):
            for i, c in row: A[r, i] += c
        c = np.zeros(n)
        for i, a in obj: c[i] -= a
        if not np.any(c): return 0.0
        b = np.array(self.b)
        res = linprog(c, A_ub=np.vstack([A, -A]), b_ub=np.concatenate([b, b]), bounds=(None, None), method='highs')
        if res.status == 3: return float('inf')
        if res.status != 0:
            res = linprog(c, A_ub=np.vstack([A, -A]), b_ub=np.concatenate([b, b]), bounds=(None, None), method='highs-ds')
            if res.status == 3: return float('inf')
            if res.status != 0: return float('nan')
        return -res.fun

DROP = set(os.environ.get('DROP', '').split(',')) - {''}      # control runs: remove one hypothesis; then violations MUST occur

def Vterms(cf, i, top):
    """V(p_i) as a linear form.  top = the larger one of the two levels in the comparison.  The numbers V(Q), Q in Q_{top-1}, are
    independent unknowns Z(Q) (0 for top-1 = 1: no squares Q_1).  Level top: W^(i) + V(Q_top(x)), V(Q)=W^(o)+Z(Q_{top-1}(x(o))) if Q is
    attached, 0 if not; level top-1: W^(i)+Z(Q_{top-1}(x)).  Second value: list of the points which occur."""
    k = cf.level[i]
    x, y = cf.pts[i][:2]
    t = [(('W', i), 1.0)]
    occ = [i]
    if k == top and k >= 2:
        o = cf.oQ(k, cf.square('Q', k, x, y))
        if o is not None:
            t.append((('W', o), 1.0)); occ.append(o)
            if k >= 3:
                t.append((('Z', k-1, cf.square('Q', k-1, cf.pts[o][0], cf.pts[o][1])), 1.0))
    elif k == top-1 and k >= 2:
        t.append((('Z', k, cf.square('Q', k, x, y)), 1.0))
    return t, occ

def active_square(cf, i):
    k = cf.level[i]
    sq = cf.square('P', k, cf.pts[i][0], cf.pts[i][1])
    act = cf.pts[i][3] <= (mpz(1) << sq[0])
    return (k, sq), act

def base_constraints(cf, lp, S, U, Ah, checks=True):
    """(S2), (G5), (G7) for the points of S (all kept) in the unit U"""
    info = {}
    for i in S:
        sqk, act = active_square(cf, i)
        info[i] = (sqk, act)
        D = flt(cf.pts[i][3], U)
        if act:
            lp.add([(('W', i), 1.0)], ETA*flt(mpz(1) << sqk[1][0], U))                 # (G5)
            lp.add([(('fh', i), 1.0), (('f', i), -1.0)], 2*D)                          # (G7)
        else:
            lp.add([(('W', i), 1.0)], 0.0)
            lp.add([(('fh', i), 1.0), (('f', i), -1.0)], 0.0)
    S = list(S)
    for a in range(len(S)):
        for b in range(a):
            i, j = S[a], S[b]
            if info[i][1] and info[j][1] and info[i][0] == info[j][0]:
                if checks and cf.trans(i, j):
                    raise AssertionError("two active points of one square with an angle >= theta_0")
                Di, Dj = flt(cf.pts[i][3], U), flt(cf.pts[j][3], U)
                r = max(flt(cf.dist(cf.pts[i][0], cf.pts[i][1], cf.pts[j]), U)+BETA5*(Di+Dj), Di, Dj)
                lp.add([(('fh', i), 1.0), (('W', i), 1.0), (('fh', j), -1.0), (('W', j), -1.0)], Ah*r)   # (S2)
    return info

def PF_constraints(cf, lp, S, x, y, rad, U, hat=False):
    """(2.4) in the disc B((x,y),rad) for the positions of the points of S which lie in it"""
    S = [i for i in S if cf.dist(x, y, cf.pts[i]) <= rad]
    nm = 'fh' if hat else 'f'
    for a in range(len(S)):
        for b in range(a):
            i, j = S[a], S[b]
            r = flt(cf.dist(cf.pts[i][0], cf.pts[i][1], cf.pts[j]), U)
            if hat: r += BETA5*flt(cf.pts[i][3]+cf.pts[j][3], U)
            lp.add([((nm, i), 1.0), ((nm, j), -1.0)], r+KAPPA*flt(rad, U))

def good_constraints(cf, lp, i, S, U, rng):
    """(G3), (G6) for the good point i"""
    k = cf.level[i]
    x, y = cf.pts[i][:2]
    PF_constraints(cf, lp, S, x, y, cf.s(k, x, y), U)
    if k >= 2:
        de = cf.delta(k, x, y)
        PF_constraints(cf, lp, S, x, y, 4*de, U)
        P = cf.square('P', k-1, x, y)
        if 4*de <= (mpz(1) << P[0]) and 'G6' not in DROP:                                # (G6)
            Oset = set()
            for l in S:                                                                   # o(Q') for the Q' in Q_k which contain points of S
                q = cf.square('Q', k, cf.pts[l][0], cf.pts[l][1])
                if q is None: continue
                o = cf.oQ(k, q)
                if o is None or 2*cf.dist_to_square('Q', k, q, x, y) > de: continue
                po = cf.pts[o]
                if not (cf.dist(x, y, po) <= 3*de+2 and po[3] <= 3*de+2):
                    raise AssertionError("(5.1)")
                if cf.square('P', k-1, po[0], po[1]) == P: Oset.add(o)
            Oset = list(Oset)
            for a in range(len(Oset)):
                for b in range(a):
                    lp.add([(('W', Oset[a]), 1.0), (('W', Oset[b]), -1.0)], ETA*flt(de, U))

def lemma23(cf, lp, i, l, U, rng):
    """Lemma 2.3 for the points i,l and the witnesses of i (levels k, k-1)"""
    k = cf.level[i]
    x, y = cf.pts[i][:2]
    for j in (k, k-1):
        if j < 1: continue
        w = cf.Dk(j, x, y, pairs=True)
        if w is None: continue
        _, pairs = w
        a, b = pairs[(i*7919+j*104729+cf.seed) % len(pairs)]                              # a fixed (random) choice of the witnesses
        Q = [cf.pts[t] for t in (a, b, i, l)]
        Rp = max([cf.dist(u[0], u[1], v) for u in Q for v in Q]+[u[3] for u in Q])
        if min(u[2] for u in Q) >= 100*Rp*G0:
            lp.add([(('f', i), 1.0), (('f', l), -1.0)], 4*flt(cf.dist(x, y, cf.pts[l]), U)+6*KAPPA*100*G0*flt(Rp, U))

def compare(cf, i, l, Ah, rng):
    """Proposition 5.2 for the good points i,l; R = the smallest admissible number.  Returns (case, LP value / R)"""
    if cf.level[i] < cf.level[l]: i, l = l, i
    p, q = cf.pts[i], cf.pts[l]
    j, jj = cf.level[i], cf.level[l]
    x, y = p[:2]
    R = max(cf.dist(x, y, q), p[3], q[3])
    assert jj in (j-1, j), "Lemma 3.1(d)"
    t1, o1 = Vterms(cf, i, j); t2, o2 = Vterms(cf, l, j)
    S = set(o1) | set(o2)
    lp = LP()
    base_constraints(cf, lp, S, R, Ah)
    for a in (i, l):
        good_constraints(cf, lp, a, S, R, rng)
    lemma23(cf, lp, i, l, R, rng); lemma23(cf, lp, l, i, R, rng)
    val = lp.maximum([(('f', i), 1.0)]+t1+[(('f', l), -1.0)]+[(n, -c) for n, c in t2])
    # the case of the text, with its bound, and the geometric claims of the text
    lP = lambda k, u: mpz(1) << cf.square('P', k, u[0], u[1])[0]
    if jj == j and (j == 1 or cf.delta(j, x, y) >= K3*R):
        if j >= 2: assert cf.square('Q', j, x, y) == cf.square('Q', j, q[0], q[1]), "I: Q_j"
        if lP(j, p) >= K4*R:
            assert cf.square('P', j, x, y) == cf.square('P', j, q[0], q[1]), "I.1: P_j"
            case, bd = 'I.1', 2*Ah+4
        else:
            case, bd = ('I.2(i)' if cf.s(j, x, y) <= K9*R else 'I.2(ii)'), 5.2
    else:
        dj, djj = cf.delta(j, x, y), (cf.delta(j, q[0], q[1]) if jj == j else None)
        assert len(o1) == 2 and (jj < j or len(o2) == 2), "Preparation: attached"
        o = cf.pts[o1[1]]; oo = cf.pts[o2[1]] if jj == j else q
        assert 10*cf.dist(x, y, o) <= 17*dj and 10*o[3] <= 16*dj, "(5.3)"
        if j >= 3:
            Z = cf.square('Q', j-1, x, y)
            assert Z == cf.square('Q', j-1, o[0], o[1]) == cf.square('Q', j-1, oo[0], oo[1]), "(5.4)"
        if lP(j-1, p) >= K6*R:
            P = cf.square('P', j-1, x, y)
            assert all(P == cf.square('P', j-1, u[0], u[1]) for u in (q, o, oo)) and max(o[3], oo[3]) <= (mpz(1) << P[0]), "II: P"
            if jj == j-1: case, bd = 'II(a) j-1', 12*Ah+30
            elif dj <= 3*R and djj <= 3*R: case, bd = ('II(a) j o=o1' if o1[1] == o2[1] else 'II(a) j o!=o1'), 12*Ah+30
            else: case, bd = ('II(b) o=o1' if o1[1] == o2[1] else 'II(b) o!=o1'), 3.0
        else:
            case, bd = 'III '+('j-1' if jj < j else 'j'), 5.4
    return case, val, bd

def lemma61(cf, x0, y0, rho, good, Ah, rng):
    """Lemma 6.1 at (x0,rho).  Returns None or (case, max over pairs of LP value/rho, number of good points)"""
    CC = [q for k in cf.Bk for q in cf.Bk[k] if cf.dist(x0, y0, cf.pts[q]) < 2*rho and cf.pts[q][3] <= rho and cf.pts[q][2]*8*K0 >= rho]
    if not CC: return None
    j = max(cf.level[q] for q in CC)
    assert all(cf.level[q] >= j-1 for q in CC), "6.1: levels"
    for i in range(1, j):
        assert cf.s(i, x0, y0)*10*K0 >= rho*IEPS, "(6.4)"
    pts = [q for q in CC if good.get(q) and cf.dist(x0, y0, cf.pts[q]) <= rho]
    alpha = j == 1 or cf.delta(j, x0, y0) > K7*rho
    m = j if alpha else j-1
    if alpha: assert all(cf.level[q] == j for q in CC), "6.1 (alpha)"
    if m >= 2:
        sq = cf.square('Q', m, x0, y0)
        if cf.bdist('Q', m, sq, x0, y0) < (3 if alpha else 10*K7)*rho: return None           # (N1)
    big = cf.sigma(m, x0, y0) >= K8*rho
    P0 = None
    if big:
        P0 = cf.square('P', m, x0, y0)
        if cf.bdist('P', m, P0, x0, y0) < (3 if alpha else 10*K7)*rho: return None            # (N2)
    case = ('alpha ' if alpha else 'beta ')+('sigma>=K8' if big else 'sigma<K8')
    if len(pts) < 2: return (case, 0.0, len(pts), '')
    best, sub = 0.0, ''
    prs = [(a, b) for a in range(len(pts)) for b in range(a)]
    if len(prs) > 12: prs = rng.sample(prs, 12)
    for a, b in prs:
        i, l = pts[a], pts[b]
        t1, o1 = Vterms(cf, i, j); t2, o2 = Vterms(cf, l, j)
        S = set(o1) | set(o2)
        lp = LP()
        base_constraints(cf, lp, S, rho, Ah)
        for u in (i, l): good_constraints(cf, lp, u, S, rho, rng)
        if alpha:
            PF_constraints(cf, lp, S, x0, y0, 4*rho, rho)                                       # (N3) of case (alpha)
            PF_constraints(cf, lp, [u for u in S if cf.dist(x0, y0, cf.pts[u])+cf.pts[u][3]//100 <= 4*rho], x0, y0, 4*rho, rho, hat=True)
        elif big and 'N3' not in DROP:                                                          # (S5) with theta_3 rho_1 = rho
            r1 = 10*K7*rho
            for u in S:
                if cf.level[u] != j-1: continue
                (kk, sq), act = active_square(cf, u)
                if not act or sq != P0: continue
                if cf.dist(x0, y0, cf.pts[u])*(1+0) > r1 or cf.pts[u][3] > r1: continue
                lp.add([(('W', u), 1.0), (('v',), -1.0)], Ah*max(flt(cf.pts[u][3], rho), 1.0)+ETA*10*K7)
            for u, oo in ((i, o1), (l, o2)):
                if cf.level[u] == j and len(oo) == 2:
                    Q = cf.square('Q', j, cf.pts[u][0], cf.pts[u][1])
                    o = oo[1]
                    if (mpz(1) << Q[0]) >= rho:                                                  # o in E
                        lp.add([(('W', o), 1.0), (('v',), -1.0)], ETA*10*K7)
        val = lp.maximum(t1+[(n, -c) for n, c in t2])
        if val > best:
            best = val
            sub = f"levels {cf.level[i]-j},{cf.level[l]-j}"
    return (case, best, len(pts), sub)

def main(seed0, nconf, M, Ah):
    stats, st6, aerr, berr = {}, {}, {}, {}
    viol = 0
    angs = [[0], [0, 4, 8], [0, 4, 8, 12], [0, 6, 12, 300], [0, 300]]
    npts = ngood = 0
    for c in range(nconf):
        seed = seed0*1000003+c
        rng = random.Random(seed ^ 0x5bd1)
        cf = Config(seed, rng.randrange(4, M+1), rng.choice(angs), rng.choice([1.0, 0.8, 0.5]), rng.choice([4, 8, 16, 24]))
        for g in range(6):
            cf.new_grids(g)
            good = {}
            for k in cf.Bk:
                for i in cf.Bk[k]:
                    npts += 1
                    gd = cf.geom_good(i) or 'G2' in DROP
                    good[i] = gd
                    ngood += bool(gd)
            ids = [i for i in good if good[i]]
            todo = []
            for a in range(len(ids)):
                for b in range(a):
                    p, q = cf.pts[ids[a]], cf.pts[ids[b]]
                    R = max(cf.dist(p[0], p[1], q), p[3], q[3])
                    if R >= (1 << 40) and (R*IEPS2 <= min(p[2], q[2]) or ('R' in DROP and R <= min(p[2], q[2]))):
                        todo.append((ids[a], ids[b]))
            if len(todo) > 40: todo = rng.sample(todo, 40)
            for i, l in todo:
                try:
                    case, val, bd = compare(cf, i, l, Ah, rng)
                except AssertionError as e:
                    viol += 1; aerr[str(e)] = aerr.get(str(e), 0)+1; continue
                s = stats.setdefault(case, [0, 0.0, bd])
                s[0] += 1; s[1] = max(s[1], val)
                if not val <= bd*(1+1e-6):
                    viol += 1; berr[case] = berr.get(case, 0)+1
            for t in range(25):
                i = rng.randrange(cf.M)
                p = cf.pts[i]
                k = cf.level[i]
                u = rng.random()
                if u < 0.35:
                    rho = cf.logu(1, 150)
                else:
                    base = [cf.s(k, p[0], p[1])//IEPS, p[3], p[2], cf.sigma(k, p[0], p[1])//K8]
                    if k >= 2: base += [cf.delta(k, p[0], p[1])//K7, cf.delta(k, p[0], p[1]), cf.delta(k, p[0], p[1])//40,
                                        cf.sigma(k-1, p[0], p[1])//K8]
                    rho = (rng.choice(base)*int(2**rng.uniform(-4, 4)*2**20)) >> 20
                if rho < (1 << 40): continue
                x0, y0 = cf.shift(p[0], p[1], rho)
                try:
                    r = lemma61(cf, x0, y0, rho, good, Ah, rng)
                except AssertionError as e:
                    viol += 1; aerr["6.1: "+str(e)] = aerr.get("6.1: "+str(e), 0)+1; continue
                if r is None: continue
                case, val, n, sub = r
                if n >= 2:
                    key = case+(' '+sub if sub else '')
                    s = st6.setdefault(key, [0, 0.0])
                    s[0] += 1; s[1] = max(s[1], val)
                    if not val <= 2*(90*Ah+3)*(1+1e-6):
                        viol += 1; berr["6.1 "+case] = berr.get("6.1 "+case, 0)+1
    print(f"seed0={seed0} configs={nconf} M<={M} Ah={Ah} good={ngood}/{npts} violations={viol}")
    for c in sorted(stats):
        print(f"   Prop 5.2 case {c:14s} pairs {stats[c][0]:6d}  worst LP value/R = {stats[c][1]:10.4f}   bound of the text {stats[c][2]:.4f}")
    for c in sorted(st6):
        print(f"   Lemma 6.1 {c:34s} {st6[c][0]:6d}  worst LP value/rho = {st6[c][1]:10.4f}   allowed 2A_3 = {2*(90*Ah+3)}")
    if DROP: print("   CONTROL RUN without", sorted(DROP))
    if aerr: print("   failed geometric claims:", aerr)
    if berr: print("   violated bounds:", berr)
    sys.stdout.flush()
    return viol

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]))
