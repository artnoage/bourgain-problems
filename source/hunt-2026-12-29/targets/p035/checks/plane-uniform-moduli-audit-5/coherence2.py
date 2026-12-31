"""Test of the combinatorial skeleton of Sections 3-6 of NOTE-PLANE-UNIFORM-MODULI (levels, random squares, goodness, comparison).

Random finite sets of strand points p=(x,T,D,class) in the plane with positions, lengths and D's spread over > 100 decades.
Laws are replaced by random constants c_P = +-l(P) (unit: eta), f_J = 0.  All arithmetic with integers (unit 2^-B).
Checked:
 (1) Lemma 3.1(c),(d); (4.1);
 (2) Prop 5.2 in the form |V(p)-V(p')| <= C R for all good pairs, by cases, C as in the proof;
 (3) Lemma 6.1: one value v for all good p with (6.3) (random x0, rho), under (N1),(N2);
 (4) as a control ("does the test see anything?"): the same maximum ratio when goodness (G2) is NOT required, and when the
     condition R<=eps2 min(T,T') is dropped.
"""
import sys, random, hashlib
from math import isqrt
import gmpy2
from gmpy2 import mpz

B = 1400                       # unit 2^-B
ONE = mpz(1) << B
# constants (all relations of 1.3 that do not involve eps', theta0 are satisfied)
TH = 50                        # theta = 1/TH
K2 = 100
CD = 100*K2                    # c_D = 1/CD
K3 = 100*TH
K4 = 10*TH
K6 = 100*K3*TH
EPS2 = 20*K2*K6*10             # eps2 = 1/EPS2
K0 = 100
K7 = 1000
K8 = 100*K7
EPS = max(100*K0*K7, 50)       # eps = 1/EPS
CS = 2*K2*EPS                  # c_sigma = 1/CS
assert EPS*EPS2 >= 600*K3*TH

def ilog2(v):
    return v.bit_length()-1

class Config:
    def __init__(self, seed, M, same_class, base_prob):
        rng = random.Random(seed)
        self.rng = rng
        self.seed = seed
        self.pts = []          # (x,y,T,D,cl)
        umax = rng.choice([20, 40, 80, 150])
        def logu(lo, hi):      # 10^-u as integer
            u = rng.uniform(lo, hi)
            e = int(u*3.3219280948873626)
            frac = 2**(u*3.3219280948873626-e)
            return mpz(int((1 << 60)/frac)) << (B-60-e)
        for i in range(M):
            if i == 0:
                X, Y = mpz(0), mpz(0)
            else:
                px, py, *_ = self.pts[rng.randrange(len(self.pts))]
                r = logu(0, umax)
                a, b = rng.uniform(-1, 1), rng.uniform(-1, 1)
                X = px + (r*int(a*2**50) >> 50)
                Y = py + (r*int(b*2**50) >> 50)
            T = logu(0, umax*0.9)
            q = rng.random()
            if q < 0.5:
                D = mpz(0)
            else:
                D = T >> (1+int(rng.expovariate(1/40.0)))
            cl = 0 if same_class else rng.randrange(4)
            self.pts.append((X, Y, T, D, cl))
        self.M = M
        self.base_prob = base_prob
        self.flag = [rng.random() < base_prob for _ in range(M)]
        self.build_levels()
        self.umax = umax
        for _ in range(rng.choice([0, 4, 8, 12])):
            self.refine()

    def refine(self):
        """add a point near an existing one at a distance which is critical for one of the case distinctions"""
        rng = self.rng
        i = rng.randrange(self.M)
        p = self.pts[i]
        k = self.level[i]
        x, y = p[0], p[1]
        lP = self.sigma(k, x, y)
        cand = [lP//K4, lP//(K4*TH), lP, lP//TH, self.s(k, x, y), p[2]//EPS2, p[3]]
        if k >= 2:
            de = self.delta(k, x, y)
            cand += [de//K3, de, de//3, de//20, de*20, de//(20*TH)]
            lq = self.sigma(k-1, x, y)
            cand += [lq//K6, lq//(K6*TH), lq, lq//TH, lq//(2*K3*TH)]
        R = rng.choice(cand)
        R = (R*int(2**(rng.uniform(-3, 3))*2**30)) >> 30
        if R < (1 << 40):
            return
        a, b = rng.uniform(-1, 1), rng.uniform(-1, 1)
        X = x+(R*int(a*2**50) >> 50); Y = y+(R*int(b*2**50) >> 50)
        T = (p[2]*int(2**(rng.uniform(-2, 2))*2**30)) >> 30
        if rng.random() < 0.25:
            T = (T*int(2**(rng.uniform(-400, 0))*2**60)) >> 60 if rng.random() < 0.5 else T//EPS
        if T < (1 << 60):
            return
        D = mpz(0) if rng.random() < 0.5 else min(T >> 1, (R*int(rng.random()*2**30)) >> 30)
        cl = p[4] if rng.random() < 0.7 else rng.randrange(4)
        self.pts.append((X, Y, T, D, cl))
        self.flag.append(rng.random() < max(self.base_prob, 0.6))
        self.M += 1
        self.build_levels()

    def dist(self, x, y, p):
        dx = x-p[0]; dy = y-p[1]
        return gmpy2.isqrt(dx*dx+dy*dy)

    def d(self, k, x, y):      # None = infinity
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
        self.Bk = {}
        self.Fk = {}
        self.Rem = {1: list(range(self.M))}
        self.level = {}
        k = 1
        while self.Rem[k]:
            F = []
            for i in self.Rem[k]:
                p = self.pts[i]
                if p[2]*EPS >= self.s(k, p[0], p[1]):
                    F.append(i)
            self.Fk[k] = F
            for i in F:
                self.level[i] = k
            self.Bk[k] = [i for i in F if self.flag[i]]
            Fs = set(F)
            self.Rem[k+1] = [i for i in self.Rem[k] if i not in Fs]
            k += 1
        self.K = k-1

    def Dk(self, k, x, y):
        m = {}
        for i in self.Fk[k]:
            p = self.pts[i]
            v = max(self.dist(x, y, p), p[3])
            c = p[4]
            if c not in m or v < m[c]:
                m[c] = v
        if len(m) < 2:
            return None
        return sorted(m.values())[1]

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

    # random squares
    def new_grids(self, gseed):
        r = random.Random((self.seed << 20) ^ gseed)
        self.gseed = gseed
        self.shiftP = {k: (mpz(r.getrandbits(B+12)), mpz(r.getrandbits(B+12))) for k in range(1, self.K+1)}
        self.shiftQ = {k: (mpz(r.getrandbits(B+12)), mpz(r.getrandbits(B+12))) for k in range(2, self.K+1)}
        self.cache = {}
        if gseed % 4:
            for _ in range(r.choice([1, 2, 3, 6])):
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
                sh = self.shiftP if fam == 'P' else self.shiftQ
                a, b = sh[j]
                u = (L*int(2**r.uniform(-1.5, 2)*2**40)) // (TH << 40)
                if r.random() < 0.3:
                    u = u >> r.randrange(0, 60)
                if r.random() < 0.5:
                    u = L-u
                if r.random() < 0.5:
                    a += u-((x+a) % L)
                else:
                    b += u-((y+b) % L)
                sh[j] = (a % (mpz(1) << (B+12)), b % (mpz(1) << (B+12)))
                self.cache = {}

    def square(self, fam, k, x, y):
        """maximal dyadic square with l <= sigma (tested at the centre with a safety margin 1e-3)"""
        if fam == 'P':
            a, b = self.shiftP[k]
            f = lambda u, v: self.sigma(k, u, v)
            lip = CD
        else:
            a, b = self.shiftQ[k]
            f = lambda u, v: self.delta(k, u, v)//20
        v0 = f(x, y)
        if v0 < 1024:
            return None
        j = ilog2(v0)+2
        while True:
            ix, iy = (x+a) >> j, (y+b) >> j
            key = (fam, k, j, ix, iy)
            if key in self.cache:
                ok = self.cache[key]
            else:
                half = mpz(1) << (j-1)
                cx, cy = (ix << j)-a+half, (iy << j)-b+half
                val = f(cx, cy)
                if fam == 'P':
                    ok = (mpz(1) << j)*1001 <= val*1000
                else:
                    # Lipschitz constant 1/20: true infimum over the square lies within l*sqrt(2)/40 of the value at the centre;
                    # sample the corners and edge midpoints as well
                    ok = True
                    L = mpz(1) << j
                    for sx in (0, 1, 2):
                        for sy in (0, 1, 2):
                            if f((ix << j)-a+sx*half, (iy << j)-b+sy*half) < L:
                                ok = False
                self.cache[key] = ok
            if ok:
                return (j, ix, iy)
            j -= 1
            if j < 5:
                return None

    def centre(self, fam, k, sq):
        a, b = (self.shiftP if fam == 'P' else self.shiftQ)[k]
        j, ix, iy = sq
        half = mpz(1) << (j-1)
        return (ix << j)-a+half, (iy << j)-b+half

    def dist_boundary(self, fam, k, sq, x, y):
        a, b = (self.shiftP if fam == 'P' else self.shiftQ)[k]
        j, ix, iy = sq
        ux = (x+a)-(ix << j); uy = (y+b)-(iy << j)
        L = mpz(1) << j
        return min(ux, L-ux, uy, L-uy)

    def const(self, k, sq):
        j, ix, iy = sq
        h = hashlib.blake2b(f"{self.seed},{self.gseed},{k},{j},{ix},{iy}".encode(), digest_size=2).digest()
        return (mpz(1) << j)*(1 if h[0] & 1 else -1)

    def Vfun(self, k, x, y):
        v = mpz(0)
        while True:
            sq = self.square('P', k, x, y)
            if sq is None:
                return None
            v += self.const(k, sq)
            if k == 1:
                return v
            q = self.square('Q', k, x, y)
            if q is None:
                return None
            x, y = self.centre('Q', k, q)
            k -= 1

    def good(self, i):
        k = self.level[i]
        p = self.pts[i]
        x, y = p[0], p[1]
        for fam, j in (('P', k), ('P', k-1), ('Q', k), ('Q', k-1)):
            if j < 1 or (fam == 'Q' and j < 2):
                continue
            sq = self.square(fam, j, x, y)
            if sq is None:
                return None
            if self.dist_boundary(fam, j, sq, x, y)*TH <= (mpz(1) << sq[0]):
                return False
        return True


def flt(num, den):
    return float(gmpy2.mpfr(num)/gmpy2.mpfr(den)) if den else 0.0


def main(seed0, nconf, M):
    stats = {}
    ctrl = {'layer': 0.0, 'longR': 0.0}
    n61 = [0, 0.0]
    viol = 0
    npairs = 0
    ngood = nall = 0
    for c in range(nconf):
        seed = seed0*1000003+c
        rng = random.Random(seed ^ 0x5bd1)
        cf = Config(seed, M, same_class=(rng.random() < 0.5), base_prob=rng.choice([1.0, 0.7, 0.4]))
        for g in range(8):
            cf.new_grids(g)
            V = {}; good = {}
            for k in cf.Bk:
                for i in cf.Bk[k]:
                    nall += 1
                    gd = cf.good(i)
                    if gd is None:
                        continue
                    p = cf.pts[i]
                    v = cf.Vfun(k, p[0], p[1])
                    if v is None:
                        continue
                    V[i] = v; good[i] = gd
                    ngood += bool(gd)
            ids = list(V)
            for a in range(len(ids)):
                for b in range(a):
                    i, j = ids[a], ids[b]
                    if cf.level[i] < cf.level[j]:
                        i, j = j, i
                    p, q = cf.pts[i], cf.pts[j]
                    k, kk = cf.level[i], cf.level[j]
                    R = max(cf.dist(p[0], p[1], q), p[3], q[3])
                    if R < 1024:
                        continue
                    ratio = flt(abs(V[i]-V[j]), R)
                    if R*EPS2 <= min(p[2], q[2]):
                        if kk not in (k-1, k):
                            viol += 1; print("LEVEL VIOLATION", seed, i, j, k, kk)
                        if good[i] and good[j]:
                            npairs += 1
                            x, y = p[0], p[1]
                            # case
                            if kk == k and (k == 1 or cf.delta(k, x, y) >= K3*R):
                                l = mpz(1) << cf.square('P', k, x, y)[0]
                                case, bound = ('I.1', 0) if l >= K4*R else ('I.2', 5*K4)
                            elif kk == k:
                                l = mpz(1) << cf.square('P', k-1, x, y)[0]
                                case, bound = ('II.1', 2) if l >= K6*R else ('II.2', 2+8*K6)
                            else:
                                l = mpz(1) << cf.square('P', k-1, x, y)[0]
                                case, bound = ('III.1', 1) if l >= K6*R else ('III.2', 1+8*K6)
                            s = stats.setdefault(case, [0, 0.0, bound])
                            s[0] += 1; s[1] = max(s[1], ratio)
                            if ratio > bound*(1+1e-9):
                                viol += 1; print("RATIO VIOLATION", seed, g, case, ratio, bound)
                        else:
                            ctrl['layer'] = max(ctrl['layer'], ratio)
                    else:
                        ctrl['longR'] = max(ctrl['longR'], ratio)
            # Lemma 6.1
            for t in range(60):
                i = rng.choice(range(cf.M))
                p = cf.pts[i]
                e = int(rng.uniform(1, 150)*3.32)
                rho = (mpz(rng.getrandbits(30)) | (1 << 29)) << (B-30-e) if B-30-e > 0 else mpz(1)
                x0 = p[0]+(rho*int(rng.uniform(-1, 1)*2**40) >> 40)
                y0 = p[1]+(rho*int(rng.uniform(-1, 1)*2**40) >> 40)
                Cset = [q for k in cf.Bk for q in cf.Bk[k]
                        if cf.dist(x0, y0, cf.pts[q]) <= rho and cf.pts[q][3] <= rho and cf.pts[q][2]*8*K0 >= rho]
                if not Cset:
                    continue
                k = max(cf.level[q] for q in Cset)
                if any(cf.level[q] < k-1 for q in Cset):
                    viol += 1; print("6.1 LEVEL VIOLATION", seed)
                ok = True
                if k == 1 or cf.delta(k, x0, y0) > K7*rho:
                    if any(cf.level[q] != k for q in Cset):
                        viol += 1; print("6.1 (alpha) VIOLATION", seed)
                    if k >= 2:
                        sq = cf.square('Q', k, x0, y0)
                        ok = ok and cf.dist_boundary('Q', k, sq, x0, y0) >= 3*rho
                    if ok and cf.sigma(k, x0, y0) >= K8*rho:
                        sq = cf.square('P', k, x0, y0)
                        ok = ok and cf.dist_boundary('P', k, sq, x0, y0) >= 3*rho
                    typ = 'a'
                else:
                    if k >= 3:
                        sq = cf.square('Q', k-1, x0, y0)
                        ok = ok and cf.dist_boundary('Q', k-1, sq, x0, y0) >= 3*K7*rho
                    if ok and cf.sigma(k-1, x0, y0) >= K8*rho:
                        sq = cf.square('P', k-1, x0, y0)
                        ok = ok and cf.dist_boundary('P', k-1, sq, x0, y0) >= 10*K7*rho
                    typ = 'b'
                if not ok:
                    continue
                vals = [V[q] for q in Cset if good.get(q)]
                if len(vals) >= 2:
                    n61[0] += 1
                    r = flt(max(vals)-min(vals), rho)
                    n61[1] = max(n61[1], r)
                    stats.setdefault('6.1'+typ, [0, 0.0, 6*K8])
                    stats['6.1'+typ][0] += 1
                    stats['6.1'+typ][1] = max(stats['6.1'+typ][1], r)
                    if r > 6*K8:
                        viol += 1; print("6.1 VALUE VIOLATION", seed, r)
    print(f"seed0={seed0} configs={nconf} M={M} pairs={npairs} good={ngood}/{nall} viol={viol}")
    for c in sorted(stats):
        print("   case", c, "count", stats[c][0], "max |dV|/R =", f"{stats[c][1]:.4g}", " allowed", stats[c][2])
    print("   control: max ratio, some point in a layer: %.3g ; R > eps2 min T: %.3g" % (ctrl['layer'], ctrl['longR']))
    return viol

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
