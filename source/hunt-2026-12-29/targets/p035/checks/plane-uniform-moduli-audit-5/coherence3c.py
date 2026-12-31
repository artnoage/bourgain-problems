"""Toy model with a non-trivial f_J and non-trivial laws (one class, all strands parallel to the t-axis).

f_J(t,y)=F(y), F nondecreasing, F'=n on 'bad' intervals and F'=1 (one active label) or 0 elsewhere.
G = inf-convolution of F with Abar|.|  (G is Abar-Lipschitz, G<=F),  w=G-F,  law of the square P: W^P(t,y)=w(y)-w(y_P).
So (L1) holds with Abar, W^P(t_P,y_P)=0, W^P is constant along the strands ((L2)=0, Sl never occurs).
Goodness: (G2), (G3), (G5), (G6) are tested literally.  Then Prop 5.2 says |U(p)-U(p')| <= (A_*-1)R for all good pairs.
Bad intervals are put near strand points at critical distances.
"""
import sys, random
from fractions import Fraction
from bisect import bisect_right
import gmpy2
from gmpy2 import mpz
import coherence2 as c2
from coherence2 import B, TH, K2, CD, K3, K4, K6, EPS2, K0, K7, K8, EPS, CS, flt

NN = 1000                       # slope n on bad intervals
ABAR = 2
B0 = 3
KAP = 10**20                    # kappa' = 1/KAP : allowed measure of bad intervals in PF(x,rho) is rho/(KAP)
LAW = 'infconv'
CL = {'p': 0.0}
K9 = 3*K4*CS+1
ETA = 10**16                    # eta = 1/ETA

class Toy(c2.Config):
    def scenario(self, rng):
        """two long strands at distance R, short strands near them"""
        i = max(range(self.M), key=lambda a: self.pts[a][2]) if rng.random() < 0.5 else rng.randrange(self.M)
        p = self.pts[i]
        def frac(z, u):
            e = u*3.3219280948873626
            return (z*int(2**(60-(e-int(e))))) >> (60+int(e))
        R = frac(p[2], rng.uniform(25, 60))
        if R < (1 << 200):
            return
        base = [p]
        q = (p[0]+frac(R, rng.uniform(0, 1))*rng.choice([1, -1]), p[1]+R*rng.choice([1, -1]), (p[2]*rng.randrange(2, 9)) >> 2,
             mpz(0) if rng.random() < 0.5 else frac(R, rng.uniform(0, 3)), 0)
        self.pts.append(q); self.flag.append(True)
        base.append(q)
        for b in base:
            for _ in range(rng.randrange(1, 3)):
                r = frac(R, rng.uniform(1, 5) if rng.random() < 0.8 else rng.uniform(-6, 10))
                s1, s2 = rng.uniform(-1, 1), rng.uniform(-1, 1)
                T = R*EPS2*int(10**rng.uniform(0, 5))
                self.pts.append((b[0]+(r*int(s1*2**40) >> 40), b[1]+(r*int(s2*2**40) >> 40), T,
                                 mpz(0) if rng.random() < 0.6 else frac(R, rng.uniform(0, 3)), 0))
                self.flag.append(True)
        self.M = len(self.pts)
        self.build_levels()

    def close_pairs(self):
        out = []
        for a in range(self.M):
            for b in range(a):
                p, q = self.pts[a], self.pts[b]
                R = max(self.dist(p[0], p[1], q), p[3], q[3])
                if R > (1 << 90) and R*EPS2 <= min(p[2], q[2]) and abs(p[1]-q[1])*50 > R:
                    out.append((a, b))
        return out

    def make_F(self, rng, nbad):
        """disjoint bad intervals near strand points"""
        iv = []
        cp = self.close_pairs()
        for _ in range(nbad):
            if cp and rng.random() < 0.8:
                a, b = rng.choice(cp)
                lo, hi = sorted((self.pts[a][1], self.pts[b][1]))
                L = ((hi-lo)*int(2**rng.uniform(-14, 0)*2**40)) >> 40
                st = lo+((hi-lo-L)*int(rng.random()*2**40) >> 40)
                if L > 1024:
                    iv.append((st, st+L))
                continue
            i = rng.randrange(self.M)
            p = self.pts[i]; k = self.level[i]
            x, y = p[0], p[1]
            cand = [self.s(k, x, y), self.sigma(k, x, y), p[2], p[3]]
            if k >= 2:
                de = self.delta(k, x, y)
                cand += [de, de, de//20, de//K3, self.sigma(k-1, x, y)]
            j = rng.randrange(self.M)
            q = self.pts[j]
            cand += [abs(q[1]-y)]*4
            r = rng.choice(cand)
            r = (r*int(2**rng.uniform(-6, 6)*2**30)) >> 30
            if r < (1 << 80):
                continue
            L = (r*int(2**rng.uniform(-30, 1)*2**40)) >> 40
            a = y+(r if rng.random() < 0.5 else -r)
            if rng.random() < 0.5:
                a = min(q[1], y)+(abs(q[1]-y)*int(rng.random()*2**30) >> 30)
                L = (abs(q[1]-y)*int(2**rng.uniform(-30, 0)*2**40)) >> 40
            if L < 1024:
                continue
            iv.append((a, a+L))
        iv.sort()
        out = []
        for a, b in iv:
            if out and a <= out[-1][1]:
                out[-1] = (out[-1][0], max(out[-1][1], b))
            else:
                out.append((a, b))
        self.iv = out
        self.bp = [v for ab in out for v in ab]
        # prefix lengths
        self.pre = [mpz(0)]
        for a, b in out:
            self.pre.append(self.pre[-1]+(b-a))
        self.starts = [a for a, b in out]
        self.Fbp = [self.F(v) for v in self.bp]

    def badlen(self, y):
        """measure of the bad set in (-inf,y]"""
        i = bisect_right(self.starts, y)
        v = self.pre[i]
        if i > 0 and y < self.iv[i-1][1]:
            v -= self.iv[i-1][1]-y
        return v

    def F(self, y):            # slope 1 everywhere from one label that is active everywhere, slope NN on the bad set
        return y+(NN-1)*self.badlen(y)

    def G(self, y):
        best = self.F(y)
        for v, fv in zip(self.bp, self.Fbp):
            t = fv+ABAR*abs(y-v)
            if t < best:
                best = t
        return best

    def w(self, y):
        if LAW == 'clip':              # (F+w)' = min(F', Abar): w is constant off the bad intervals
            return -(NN-ABAR)*self.badlen(y)
        return self.G(y)-self.F(y)

    def PF(self, y, rho):
        return (self.badlen(y+rho)-self.badlen(y-rho))*KAP <= rho

    def law(self, k, sq, y):
        c = self.centre('P', k, sq)
        return self.w(y)-self.w(c[1])

    def Vfun(self, k, x, y):
        v = mpz(0)
        while True:
            sq = self.square('P', k, x, y)
            if sq is None:
                return None
            v += self.law(k, sq, y)
            if k == 1:
                return v
            q = self.square('Q', k, x, y)
            if q is None:
                return None
            x, y = self.centre('Q', k, q)
            k -= 1

    def good(self, i):
        g = super().good(i)
        if not g:
            return g
        k = self.level[i]
        x, y = self.pts[i][0], self.pts[i][1]
        if not self.PF(y, self.s(k, x, y)):
            return 'PF'
        sq = self.square('P', k, x, y)
        if abs(self.law(k, sq, y))*ETA > (mpz(1) << sq[0]):
            return 'G5'
        if k >= 2:
            de = self.delta(k, x, y)
            if not self.PF(y, de):
                return 'PF'
            c = self.centre('Q', k, self.square('Q', k, x, y))
            sq = self.square('P', k-1, c[0], c[1])
            if sq is None:
                return None
            if abs(self.law(k-1, sq, c[1]))*ETA > (mpz(1) << sq[0]):
                return 'G5'
            y1 = c[1]
            pts = [y1-40*de, y1+40*de]+[v for v in self.bp if abs(v-y1) <= 40*de]
            w1 = self.w(y1)
            for v in pts:
                if abs(self.w(v)-w1)*ETA > de:
                    return 'G6'
        return True


def main(seed0, nconf, M):
    stats = {}
    viol = npairs = 0
    why = {}
    ctrl = {}
    for c in range(nconf):
        seed = seed0*1000003+c
        rng = random.Random(seed ^ 0x77)
        cf = Toy(seed, M, same_class=True, base_prob=rng.choice([1.0, 0.7, 0.4]))
        cf.pts = [(a, b, c_, d_, 0) for a, b, c_, d_, e_ in cf.pts]
        cf.build_levels()
        CL['p'] = rng.choice([0.0, 0.3, 0.6])
        for _ in range(rng.choice([1, 2, 4])):
            cf.scenario(rng)
        if rng.random() < 0.8:        # nearly parallel strands of another class (angle < theta_0), so D_k is small and D_k^tr is not
            cf.pts = [(a, b, c_, d_, 1 if rng.random() < CL['p'] else 0) for a, b, c_, d_, e_ in cf.pts]
            for a, b in cf.close_pairs()[:4]:
                p, q = cf.pts[a], cf.pts[b]
                R = max(cf.dist(p[0], p[1], q), p[3], q[3])
                if rng.random() < 0.5:
                    f_ = int(2**rng.uniform(-4, 12)*2**30)
                    cf.pts.append((p[0]+((R*f_) >> 30), p[1], max(p[2], q[2]), mpz(0), 1)); cf.flag.append(True)
            cf.M = len(cf.pts)
            cf.build_levels()
        for f in range(3):
            cf.make_F(rng, rng.choice([1, 3, 8, 20]))
            for g in range(4):
                cf.new_grids(g)
                V = {}; good = {}
                for k in cf.Bk:
                    for i in cf.Bk[k]:
                        gd = cf.good(i)
                        why[gd] = why.get(gd, 0)+1
                        if gd is None:
                            continue
                        p = cf.pts[i]
                        v = cf.Vfun(k, p[0], p[1])
                        if v is None:
                            continue
                        V[i] = v+cf.F(p[1]); good[i] = gd
                # Lemma 6.1 with the literal conditions (N1)-(N3); v = v_1 or v_1 + W^{P_0}(x_0)
                for t in range(40):
                    i = rng.choice(range(cf.M)); p = cf.pts[i]; kk = cf.level[i]
                    j = rng.choice(range(cf.M)); q = cf.pts[j]
                    cand = [cf.dist(p[0], p[1], q)]*4+[p[3], p[2]*K0, p[2], cf.s(kk, p[0], p[1])//K7, cf.sigma(kk, p[0], p[1])//K8]
                    if kk >= 2:
                        cand += [cf.delta(kk, p[0], p[1])//K7, cf.delta(kk, p[0], p[1]), cf.sigma(kk-1, p[0], p[1])//K8]
                    rho = (rng.choice(cand)*int(2**rng.uniform(-2, 3)*2**30)) >> 30
                    if rho < (1 << 100):
                        continue
                    x0 = p[0]+(rho*int(rng.uniform(-.7, .7)*2**40) >> 40)
                    y0 = p[1]+(rho*int(rng.uniform(-.7, .7)*2**40) >> 40)
                    Cs = [q for k in cf.Bk for q in cf.Bk[k]
                          if cf.dist(x0, y0, cf.pts[q]) <= rho and cf.pts[q][3] <= rho and cf.pts[q][2]*8*K0 >= rho]
                    if not Cs:
                        continue
                    k = max(cf.level[q] for q in Cs)
                    alpha = k == 1 or cf.delta(k, x0, y0) > K7*rho
                    jj = k if alpha else k-1
                    m1, m2 = (3, 3) if alpha else (3*K7, 10*K7)
                    v = mpz(0)
                    if jj >= 2:
                        sq = cf.square('Q', jj, x0, y0)
                        if cf.dist_boundary('Q', jj, sq, x0, y0) < m1*rho:
                            continue
                        c_ = cf.centre('Q', jj, sq)
                        v = cf.Vfun(jj-1, c_[0], c_[1])
                        if v is None:
                            continue
                    if cf.sigma(jj, x0, y0) >= K8*rho:
                        sq = cf.square('P', jj, x0, y0)
                        if cf.dist_boundary('P', jj, sq, x0, y0) < m2*rho:
                            continue
                        w0 = cf.w(y0)
                        vals = [y0-20*K7*rho, y0+20*K7*rho]+[b_ for b_ in cf.bp if abs(b_-y0) <= 20*K7*rho]
                        if any(abs(cf.w(b_)-w0)*ETA > rho for b_ in vals):
                            why['N3 fails'] = why.get('N3 fails', 0)+1
                            continue
                        v = v+cf.law(jj, sq, y0)
                    for q in Cs:
                        if good.get(q) is True:
                            dv = flt(abs(V[q]-cf.F(cf.pts[q][1])-v)*ETA, rho)
                            s = stats.setdefault('6.1'+('a' if alpha else 'b')+('' if cf.level[q] == k else ' lower level'), [0, 0.0, 20*K7+3*K8, 0.0])
                            s[0] += 1; s[1] = max(s[1], dv)
                            if dv > s[2]:
                                viol += 1; print("6.1 VIOLATION", seed, f, g, dv)
                ids = list(V)
                for a in range(len(ids)):
                    for b in range(a):
                        i, j = ids[a], ids[b]
                        if cf.level[i] < cf.level[j]:
                            i, j = j, i
                        p, q = cf.pts[i], cf.pts[j]
                        k, kk = cf.level[i], cf.level[j]
                        R = max(cf.dist(p[0], p[1], q), p[3], q[3])
                        if R < (1 << 70) or R*EPS2 > min(p[2], q[2]):
                            continue
                        ratio = flt(abs(V[i]-V[j]), R)
                        fr = flt(abs(cf.F(p[1])-cf.F(q[1])), R)
                        if good[i] is True and good[j] is True:
                            npairs += 1
                            x, y = p[0], p[1]
                            if kk == k and (k == 1 or cf.delta(k, x, y) >= K3*R):
                                l = mpz(1) << cf.square('P', k, x, y)[0]
                                case, bound = ('I.1', 4*ABAR+2*B0+4) if l >= K4*R else (('I.2(i)', B0+1) if cf.s(k, x, y) <= K9*R else ('I.2(ii) boundary', NN+1))
                            elif kk == k:
                                l = mpz(1) << cf.square('P', k-1, x, y)[0]
                                case, bound = ('II.1', 48*ABAR+150) if l >= K6*R else ('II.2 boundary', NN+1)
                            else:
                                l = mpz(1) << cf.square('P', k-1, x, y)[0]
                                case, bound = ('III.1', 6*ABAR+30) if l >= K6*R else ('III.2 boundary', NN+1)
                            s = stats.setdefault(case, [0, 0.0, bound, 0.0])
                            s[0] += 1; s[1] = max(s[1], ratio); s[3] = max(s[3], fr)
                            if bound is None or ratio > bound*(1+1e-9):
                                viol += 1; print("VIOLATION", seed, f, g, case, ratio, bound)
                        else:
                            ctrl['ratio'] = max(ctrl.get('ratio', 0), ratio)
    print(f"seed0={seed0} configs={nconf} M={M} good pairs={npairs} viol={viol}  goodness: {why}")
    for c in sorted(stats):
        print("   case", c, "count", stats[c][0], ("max |V-v|/(eta rho) = %.4g" if c[0] == '6' else "max |dU|/R = %.4g") % stats[c][1], " allowed", stats[c][2], " max |dF|/R = %.4g" % stats[c][3])
    print("   control: max |dU|/R if one point is not good: %.4g" % ctrl.get('ratio', 0))

if __name__ == "__main__":
    if len(sys.argv) > 4:
        LAW = sys.argv[4]
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
