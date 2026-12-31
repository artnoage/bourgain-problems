#!/usr/bin/env python3
"""Own test of the deterministic part of Sections 3 to 6 (levels, squares, V, Prop. 5.2, (6.5), Lemmas 6.1, 6.2).

All inequalities of the table in 1.4 that Sections 5 and 6 use hold for the numbers below (checked by check_parameters()).
Positions are integers times 2^-S (exact); values of V are computed with 1400 bits; distances are floats
(relative error 1e-16, only relative positions are used).
The corrected laws What are arbitrary functions with (S2) and (G5); (G6), (N3') etc. are treated as events and are
evaluated.  Values V(Q) of base squares which are not attached are random and huge.
"""
import math, random, sys, collections
import numpy as np
from mpmath import mp, mpf
mp.prec = 1400
S = 1000                      # positions are multiples of 2^-S

# ---------------- parameters
TH0 = 1/100; EPSP = 1/8; B5 = TH0*EPSP/100; K2 = 100.; CD = 1/(100*K2)
TH = 1/200; K3 = 100/TH; K4 = 10/TH; K6 = 100*K3/TH
EPS2 = 1e-19; K0 = 1000.; K7 = 1000.; K8 = 1e6; EPS = 1e-8
CS = EPS/(2*K2); K9 = 1e22; ETA = 2.4e-11; TH3 = 1/(10*K7)
AH = 2.0; A2 = 12*AH+31; A3 = 90*AH+3; A0 = A2+12*A3+2

def check_parameters():
    ok = [1/EPS2 >= 3000*K6/(CD*TH0*EPSP), 1/EPS2 >= 2000*K6, EPS <= 1/50, EPS <= 1/K3, EPS <= 1/(100*K0*K7),
          EPS*EPS2 <= TH/(600*K3), K9 >= 4000*K4/(EPS*CD*TH0*EPSP), ETA <= 1/(100*K6), ETA <= 1/(100*K8), K8 >= 100*K7]
    assert all(ok), ok

DIRS = [0.0, 0.004, 0.0085, 0.03, 1.1]          # directions (angles)
def ang(a, b):
    d = abs(a-b) % math.pi
    return min(d, math.pi-d)
TRANS = [(a, b) for a in range(len(DIRS)) for b in range(a+1, len(DIRS)) if ang(DIRS[a], DIRS[b]) >= TH0]

LB = 1e-150            # l_b, length of the last phase

class Config:
    def __init__(self, seed, nz=60, mode='mixed'):
        self.rng = random.Random(seed)
        self.mode = mode
        self.make_points(nz)
        self.levels()

    # ---- random strand points: clusters at all scales, phases with random T_i, D_i
    def phases(self, like=None):
        rng = self.rng; out = []
        if like is not None and rng.random() < .5:              # nearly the phases of a neighbour
            lA, ph = like
            f = [10**rng.choice([0, 0, rng.uniform(-1, 1), rng.uniform(-6, 6)]) for _ in ph]
            t0 = None
            for (t, d, e), g in zip(ph[:-1], f):
                t = t if t0 is None else min(t, t0)
                d = min(max(d*g, 2*LB*1.001), t/2)
                if t < 4*LB: break
                out.append((t, d, e)); t0 = d
            # gaps must be at most K0
            ok = all(out[i+1][0] >= out[i][1]/K0 for i in range(len(out)-1)) and (not out or out[-1][1] <= LB*K0)
            if ok and out and out[0][0] >= lA/K0: return lA, out+[(LB, 0.0, ph[-1][2])]
            out = []
        lA = 10**rng.uniform(-3, 0)
        t = lA/K0*10**rng.uniform(0, 3); e = rng.randrange(len(DIRS))
        while t >= 4*LB:
            u = rng.choice([rng.uniform(.31, 5), rng.uniform(18, 60), rng.uniform(.31, 150)])
            d = t*10**(-u)
            if d < LB*2*1.001: d = min(t/2, LB*10**rng.uniform(.302, 3))
            out.append((t, d, e))
            if rng.random() < .5: e = rng.randrange(len(DIRS))
            if d <= LB*K0: break
            t = d*10**(-rng.choice([0, rng.uniform(0, 3)]))
        return lA, out+[(LB, 0.0, e)]

    def make_points(self, nz):
        rng = self.rng
        pos = [(rng.getrandbits(S), rng.getrandbits(S))]; ph = [self.phases()]
        while len(pos) < nz:
            b = rng.randrange(len(pos)); B = pos[b]
            if rng.random() < .05:                               # twin: same position, same direction of the last phase
                lA, q = self.phases(ph[b]); q[-1] = (LB, 0.0, ph[b][1][-1][2])
                pos.append(B); ph.append((lA, q)); continue
            u = rng.choice([rng.uniform(0, 30), rng.uniform(0, 230), rng.uniform(100, 230)])
            sc = 10.0**(-u)
            ds = [d for t, d, e in ph[b][1] if d > 0]
            if ds and rng.random() < .6: sc = min(1., rng.choice(ds)*10**rng.uniform(-6, 6))
            a = rng.uniform(0, 2*math.pi)
            dx = int(mpf(sc*math.cos(a))*mpf(2)**S); dy = int(mpf(sc*math.sin(a))*mpf(2)**S)
            pos.append((B[0]+dx, B[1]+dy)); ph.append(self.phases(ph[b]))
        self.pos = pos
        n = len(pos)
        X = np.zeros((n, n, 2))
        for a in range(n):
            for b in range(n):
                X[a, b, 0] = float(mpf(pos[b][0]-pos[a][0])/mpf(2)**S)
                X[a, b, 1] = float(mpf(pos[b][1]-pos[a][1])/mpf(2)**S)
        self.X = X                       # X[a,b] = pos[b]-pos[a]
        self.zz = []; Z, T, D, E = [], [], [], []
        for z, (lA, q) in enumerate(ph):
            ids = []
            for t, d, e in q:
                ids.append(len(Z)); Z.append(z); T.append(t); D.append(d); E.append(e)
            self.zz.append((ids, lA))
        for a in range(n):               # twins (also indirect ones): same direction of the last phase
            for b in range(a):
                if pos[a] == pos[b]: E[self.zz[a][0][-1]] = E[self.zz[b][0][-1]]
        self.Z = np.array(Z); self.T = np.array(T); self.D = np.array(D); self.E = np.array(E)
        self.N = len(Z)

    # ---- the functions of Section 3, at the point pos[z]+off
    def dist(self, z, off, idx):
        v = self.X[z][self.Z[idx]] - np.asarray(off)
        return np.hypot(v[:, 0], v[:, 1])
    def d(self, j, z, off=(0., 0.)):
        idx = self.Bupto[j]
        if len(idx) == 0: return math.inf
        return float(np.min(np.maximum(self.dist(z, off, idx), self.D[idx])))
    def Ts(self, j, z, off=(0., 0.)):
        idx = self.Rem[j]
        if len(idx) == 0: return 0.0
        return max(0.0, float(np.max(self.T[idx]-self.dist(z, off, idx))))
    def s(self, j, z, off=(0., 0.)):
        return min(self.d(j, z, off), self.Ts(j, z, off))
    def Dtr(self, j, z, off=(0., 0.)):
        idx = self.F[j]
        m = np.maximum(self.dist(z, off, idx), self.D[idx]); e = self.E[idx]
        mm = [float(np.min(m[e == a])) if np.any(e == a) else math.inf for a in range(len(DIRS))]
        return min([max(mm[a], mm[b]) for a, b in TRANS])
    def sigma(self, j, z, off=(0., 0.)):
        return min(CS*self.s(j, z, off), CD*self.Dtr(j, z, off))
    def delta(self, j, z, off=(0., 0.)):
        return min(self.d(j, z, off), self.s(j-1, z, off))

    def levels(self):
        rng = self.rng
        self.Bupto = {1: np.array([], int)}; self.Rem = {1: np.arange(self.N)}; self.F = {}; self.B = {}
        self.lev = np.zeros(self.N, int); self.isB = np.zeros(self.N, bool)
        j = 1
        while len(self.Rem[j]):
            F = [p for p in self.Rem[j] if self.T[p] >= EPS*self.s(j, self.Z[p])]
            assert F, 'empty level'
            self.F[j] = np.array(F); self.lev[F] = j
            B = [p for p in F if rng.random() < .85]
            self.B[j] = np.array(B, int); self.isB[B] = True
            self.Rem[j+1] = np.array([p for p in self.Rem[j] if self.lev[p] == 0], int)
            self.Bupto[j+1] = np.concatenate([self.Bupto[j], self.B[j]])
            j += 1
        self.J = j-1

    # ---- random squares: maximal squares of the family {P: fun(y_P) >= l(P)(1+Lip/sqrt2)}
    def grids(self):
        self.G = {}
        R0 = S+4
        for j in range(1, self.J+1):
            for fam in 'PQ':
                self.G[fam, j] = (self.rng.getrandbits(R0), self.rng.getrandbits(R0))
        self.sq = {}
    def square(self, fam, j, z):
        """square of the family fam (P: law squares, Q: base squares) of level j which contains pos[z]"""
        key = (fam, j, z)
        if key in self.sq: return self.sq[key]
        if fam == 'P': fun = lambda off: self.sigma(j, z, off); lip = 1/(100*K2)
        else: fun = lambda off: self.delta(j, z, off)/20; lip = 1/20
        f0 = fun((0., 0.))
        g = self.G[fam, j]; x = self.pos[z]
        r = math.floor(math.log2(f0))
        assert r < 3
        while True:
            m = r+S
            assert m > 5, 'resolution'
            off = [0, 0]; ix = [0, 0]; din = []
            for c in (0, 1):
                y = x[c]-g[c]
                ix[c] = y >> m; rest = y & ((1 << m)-1)
                off[c] = float(mpf((1 << (m-1))-rest)/mpf(2)**S)
                din += [float(mpf(rest)/mpf(2)**S), float(mpf((1 << m)-rest)/mpf(2)**S)]
            l = 2.0**r
            if fun(tuple(off)) >= l*(1+lip*math.sqrt(2)/2): break
            r -= 1
        assert l <= f0*(1+1e-9) and f0 <= 3*l, (l, f0)              # (4.1)
        res = dict(id=(fam, j, r, ix[0], ix[1]), l=l, off=tuple(off), z=z, layer=min(din) <= TH*l, din=min(din))
        self.sq[key] = res
        return res

    # ---- corrected laws: arbitrary functions with (S2), (G5)
    def laws(self, sparse=.5, psteep=0.0, slope=1.0):
        rng = self.rng; self.psteep = psteep
        self.kept = np.ones(self.N, bool); self.act = np.zeros(self.N, bool)
        self.What = [mpf(0)]*self.N
        self.fdir = rng.uniform(0, 2*math.pi)
        self.xh = [(mpf(self.pos[self.Z[p]][0])/mpf(2)**S, mpf(self.pos[self.Z[p]][1])/mpf(2)**S) for p in range(self.N)]
        bysq = collections.defaultdict(list)
        for p in range(self.N):
            P = self.square('P', self.lev[p], self.Z[p])
            if self.D[p] <= P['l']: self.act[p] = True; bysq[P['id']].append(p)
        self.bysq = bysq
        for P, pts in bysq.items():
            l = 2.0**P[2]; steep = rng.random() < self.psteep
            wd = rng.uniform(0, 2*math.pi); wv = (mpf(math.cos(wd)), mpf(math.sin(wd))); per = mpf(ETA*l*rng.uniform(.5, 1))
            bumps = []
            for _ in range(rng.randrange(0, 5)):
                c = self.xh[rng.choice(pts)]
                a = rng.uniform(0, 2*math.pi); rad = ETA*l*10**(-rng.choice([0, rng.uniform(0, 5), rng.uniform(0, 100)]))
                sh = rad*rng.random()
                bumps.append((c[0]+mpf(sh*math.cos(a)), c[1]+mpf(sh*math.sin(a)), mpf(rad), rng.choice([-1, 1])))
            for p in pts:
                a = rng.uniform(-1, 1)*B5*self.D[p]
                self.xh[p] = (self.xh[p][0], self.xh[p][1]+mpf(a))        # hat x(p), |hat x-x| <= beta_5 D
                up = max([b[2]-mp.sqrt((self.xh[p][0]-b[0])**2+(self.xh[p][1]-b[1])**2) for b in bumps if b[3] > 0]+[mpf(0)])
                dn = max([b[2]-mp.sqrt((self.xh[p][0]-b[0])**2+(self.xh[p][1]-b[1])**2) for b in bumps if b[3] < 0]+[mpf(0)])
                h = (up-dn)/4
                if steep:                                        # zigzag function with slope 1/4 at all small scales
                    y = (self.xh[p][0]*wv[0]+self.xh[p][1]*wv[1])/per; y = y-mp.floor(y)
                    h = per*min(y, 1-y)/4
                u = 0 if rng.random() < sparse else rng.choice([-1, 1, rng.uniform(-1, 1)])
                self.What[p] = h + mpf(u*min(.25*self.D[p], ETA*l/2))
                self.kept[p] = rng.random() < .93
                if not self.kept[p]: self.What[p] = mpf(0)
                assert abs(self.What[p]) <= ETA*l
        # f_J: linear function with slope 1 (one label)
        c, s_ = mpf(math.cos(self.fdir)), mpf(math.sin(self.fdir)); nn = mp.sqrt(c*c+s_*s_); c /= nn; s_ /= nn
        c *= mpf(slope); s_ *= mpf(slope); self.f = lambda x: c*x[0]+s_*x[1]
        self.xx = [(mpf(self.pos[self.Z[p]][0])/mpf(2)**S, mpf(self.pos[self.Z[p]][1])/mpf(2)**S) for p in range(self.N)]

    def attached(self, Q):
        j = Q['id'][1]
        return 2*self.d(j, Q['z'], Q['off']) < self.s(j-1, Q['z'], Q['off'])
    def base(self, Q):
        if Q['id'] in self.oQ: return self.oQ[Q['id']]
        j = Q['id'][1]
        if not self.attached(Q): self.oQ[Q['id']] = None; return None
        dj = self.d(j, Q['z'], Q['off'])
        idx = self.Bupto[j]
        m = np.maximum(self.dist(Q['z'], Q['off'], idx), self.D[idx])
        cand = idx[m <= 1.5*dj]
        o = int(self.rng.choice(list(cand)))
        assert self.lev[o] == j-1                        # claim after (4.5)
        self.oQ[Q['id']] = o
        return o
    def value(self):
        self.oQ = {}; self.junk = {}
        self.V = [None]*self.N
        for p in np.argsort(self.lev, kind='stable'):
            j = self.lev[p]
            v = self.What[p]
            if j >= 2:
                Q = self.square('Q', j, self.Z[p]); o = self.base(Q)
                if o is None:
                    if Q['id'] not in self.junk: self.junk[Q['id']] = mpf(self.rng.uniform(-1e6, 1e6))
                    v += self.junk[Q['id']]
                else: v += self.V[o]
            self.V[p] = v

    # ---- good points (G2)-(G7); (G1),(G3) hold with kappa=0 because f_J is one linear function
    def good_points(self):
        self.good = np.zeros(self.N, bool); self.O = [set() for _ in range(self.N)]
        for p in range(self.N):
            j = self.lev[p]; z = self.Z[p]
            ok = self.isB[p] and self.kept[p]
            if not ok: continue
            ok &= not self.square('P', j, z)['layer']
            if j >= 2: ok &= not self.square('P', j-1, z)['layer'] and not self.square('Q', j, z)['layer']
            if j >= 3: ok &= not self.square('Q', j-1, z)['layer']
            if not ok: continue
            if j >= 2:
                de = self.delta(j, z)
                for q in self.F[j]:
                    zz = self.Z[q]
                    if math.hypot(*self.X[z, zz]) <= de/2:
                        o = self.base(self.square('Q', j, zz))
                        if o is not None: self.O[p].add(o)
                for o in self.O[p]:
                    assert math.hypot(*self.X[z, self.Z[o]]) <= 3*de and self.D[o] <= 3*de          # (5.1)
                if not all(self.kept[o] for o in self.O[p]): continue
                P = self.square('P', j-1, z)
                if 4*de <= P['l']:
                    inP = [o for o in self.O[p] if self.square('P', j-1, self.Z[o])['id'] == P['id']]
                    if inP:
                        w = [self.What[o] for o in inP]
                        if max(w)-min(w) > ETA*de: continue             # (G6) fails
            self.good[p] = True

    def U(self, p): return self.f(self.xx[p])+self.V[p]

    def test52(self, st):
        ids = [p for p in range(self.N) if self.good[p]]
        for a in range(len(ids)):
            for b in range(a):
                p, q = ids[a], ids[b]
                r = max(math.hypot(*self.X[self.Z[p], self.Z[q]]), self.D[p], self.D[q])
                if r > EPS2*min(self.T[p], self.T[q]): continue
                df = abs(self.U(p)-self.U(q))
                if r == 0:
                    assert df == 0 or df < mpf(10)**(-300), 'R=0'
                    st['R=0'][0] += 1; continue
                if self.lev[p] < self.lev[q]: p, q = q, p
                j, jj = self.lev[p], self.lev[q]; z = self.Z[p]
                assert jj in (j, j-1)
                if jj == j and (j == 1 or self.delta(j, z) >= K3*r):
                    c = 'I.1' if self.square('P', j, z)['l'] >= K4*r else 'I.2'
                elif self.square('P', j-1, z)['l'] >= K6*r:
                    c = 'II(a)' if jj == j-1 or max(self.delta(j, z), self.delta(j, self.Z[q])) <= 3*r else 'II(b)'
                else: c = 'III'
                ratio = float(df/mpf(r))
                st[c][0] += 1; st[c][1] = max(st[c][1], ratio)
                assert ratio <= A2, (c, ratio)

    # ---- Lemma 6.1: evaluate the event N(x0, rho) and the spread of V
    def lemma61(self, z, rho, st, need=False):
        cand = [p for p in range(self.N) if self.isB[p] and math.hypot(*self.X[z, self.Z[p]]) < 2*rho
                and self.D[p] <= rho and self.T[p] >= rho/(8*K0)]
        if not cand: return True
        j = max(self.lev[p] for p in cand)
        assert all(self.lev[p] >= j-1 for p in cand)
        for i in range(1, j): assert self.s(i, z) >= 10*K7*rho                 # (6.4)
        pts = [p for p in cand if self.good[p] and math.hypot(*self.X[z, self.Z[p]]) <= rho]
        if j == 1 or self.delta(j, z) > K7*rho:
            case = 'alpha'
            if j >= 2 and self.square('Q', j, z)['din'] < 3*rho: return False
            if self.sigma(j, z) >= K8*rho and self.square('P', j, z)['din'] < 3*rho: return False
        else:
            case = 'beta'
            if j >= 3 and self.square('Q', j-1, z)['din'] < 10*K7*rho: return False
            if self.sigma(j-1, z) >= K8*rho:
                P0 = self.square('P', j-1, z)
                if P0['din'] < 10*K7*rho: return False
                # event N of (S5) in P0 for x_*=x0, rho1=10K7 rho, theta_3=1/(10K7)
                r1 = 10*K7*rho; x0 = (mpf(self.pos[z][0])/mpf(2)**S, mpf(self.pos[z][1])/mpf(2)**S)
                A = [p for p in self.bysq[P0['id']] if self.kept[p] and self.D[p] <= r1
                     and mp.sqrt((self.xh[p][0]-x0[0])**2+(self.xh[p][1]-x0[1])**2) <= r1]
                Eset = set()
                for q in self.F[j]:
                    if math.hypot(*self.X[z, self.Z[q]]) <= rho:
                        Q = self.square('Q', j, self.Z[q]); o = self.base(Q)
                        if o is not None and Q['l'] >= rho and o in A: Eset.add(o)
                lo, hi = mpf('-inf'), mpf('inf')
                for p in A:
                    tol = mpf(ETA*r1) if p in Eset else mpf(AH*max(self.D[p], TH3*r1)+ETA*r1)
                    lo = max(lo, self.What[p]-tol); hi = min(hi, self.What[p]+tol)
                if lo > hi: return False
        if len(pts) >= 2:
            v = [self.V[p] for p in pts]
            sp = float((max(v)-min(v))/mpf(rho))
            st['6.1'+case][0] += 1; st['6.1'+case][1] = max(st['6.1'+case][1], sp)
            assert sp <= 2*A3, sp
        return True

    def exceptional(self, z):
        ids, lA = self.zz[z]
        E = [self.D[p] for p in ids[:-1]]
        r = math.floor(math.log2(4*lA))+1
        # powers rho of 2 such that some r in (rho/2,rho], r<=4|A|, has no i with D_i<=r<=eps2 T_i
        iv = sorted([(self.D[p], EPS2*self.T[p]) for p in ids if self.D[p] <= EPS2*self.T[p]])
        def covered(a, b):               # is (a,b] in the union of the [D_i, eps2 T_i]?
            x = a
            for lo, hi in iv:
                if lo <= x and hi > x: x = hi
                elif lo <= x: continue
                if x >= b: return True
            return x >= b
        while True:
            rho = 2.0**r
            if rho < EPS2*LB: break
            b = min(rho, 4*lA)
            if b > rho/2 and not covered(rho/2, b): E.append(rho)
            r -= 1
        return E

    def lemma62(self, st):
        nz = len(self.zz); G = []
        for z in range(nz):
            ids, lA = self.zz[z]
            if not all(self.good[p] for p in ids): continue
            E = self.exceptional(z)
            st['#E(zeta)'][0] += 1; st['#E(zeta)'][1] = max(st['#E(zeta)'][1], len(E))
            if all(self.lemma61(z, rho, st) for rho in E): G.append(z)
        for z in G:                                        # (6.5)
            ids, _ = self.zz[z]
            for p in ids[:-1]:
                q = float(abs(self.V[ids[-1]]-self.V[p])/mpf(self.D[p]))
                st['6.5'][0] += 1; st['6.5'][1] = max(st['6.5'][1], q); assert q <= 4*A3
        for a in range(len(G)):
            for b in range(a):
                y, z = G[a], G[b]
                r = math.hypot(*self.X[y, z])
                if r > 4*min(self.zz[y][1], self.zz[z][1]): continue
                df = abs(self.U(self.zz[y][0][-1])-self.U(self.zz[z][0][-1]))
                if r == 0: assert df < mpf(10)**(-300); st['6.2 r=0'][0] += 1; continue
                q = float(df/mpf(r))
                st['6.2'][0] += 1; st['6.2'][1] = max(st['6.2'][1], q)
                assert q <= A0, q

def main(n, nz, seed0):
    check_parameters()
    st = collections.defaultdict(lambda: [0, 0.0])
    for seed in range(seed0, seed0+n):
        C = Config(seed, nz)
        st['levels'][0] += 1; st['levels'][1] = max(st['levels'][1], C.J)
        for rep in range(3):
            C.grids(); C.laws(sparse=C.rng.choice([.3, .7, .95]), psteep=C.rng.choice([0., 0., .3, 1.]), slope=C.rng.choice([0., 0., 1.])); C.value(); C.good_points()
            st['good'][0] += int(C.good.sum()); st['points'][0] += C.N
            C.test52(st)
            C.lemma62(st)
            for _ in range(60):
                z = C.rng.randrange(len(C.zz)); C.lemma61(z, 10**C.rng.uniform(-215, 0), st)
    for k in sorted(st): print(f'{k:12s} number {st[k][0]:8d}   max {st[k][1]:.4g}')
    print('bounds: A2 =', A2, ' 2*A3 =', 2*A3, ' 4*A3 =', 4*A3, ' A0 =', A0)

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    nz = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    s0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    main(n, nz, s0)
