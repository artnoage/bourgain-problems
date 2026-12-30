"""Test of 4.3 'Near the critical values' on real A_2 coins: C(h)=C_0 exp(ihH), h=|h|e^{i theta}, theta in [-8pi,8pi] (theta<0 is the test for N').
N is evaluated at sigma=e^6 s, s=s_c+i eta, for both critical values s_c and eta -> 0, on the sheet of the rotated contour.  Nothing of (4.1) is used for M.
Also: sign '-' at the start (h<0), real s.   usage: crittest.py seed |h|"""
import sys, math, cmath, random
import mpmath as mp, numpy as np
from flint import acb, arb
import sixfold as S
from sixfold import fl, mid, node, pre, A, I, PI, GL
from subm import coin, line, herm, ip
def a2coin(seed):
    rnd = random.Random(seed); u = lambda a, b: mp.mpf(rnd.uniform(a, b)); sgn = lambda: rnd.choice([-1, 1])
    a = u(0.35, 0.9); v = [u(0.6, 1.3), sgn()*u(0.6, 1.3)]; tau = sgn()*u(0.6, 1.3); sg = sgn(); y = [u(0.4, 1)*sgn(), u(0.4, 1)*sgn()]
    if abs(v[0]*y[1]-v[1]*y[0]) < 0.5: y[1] = -y[1]
    T = mp.matrix(3, 3); T[0, 0] = sg*v[0]**2; T[1, 1] = sg*v[1]**2; T[0, 1] = mp.mpc(sg*v[0]*v[1], tau); T[1, 0] = mp.conj(T[0, 1]); T[2, 2] = u(-1.5, 1.5)
    for i in (0, 1): T[i, 2] = mp.mpc(u(-1, 1), y[i]); T[2, i] = mp.conj(T[i, 2])
    C, phi, b = coin(a, T); n = [b*v[1], -a*v[0]]; ct = line(C, phi, [n[1], -n[0]])[1]
    if ct < 0: C = C.apply(mp.conj); n = [-n[0], -n[1]]
    c1, c2, c3, c4, P1, P2 = line(C, phi, n); s = mp.sign(-c3)*abs(c3)**(mp.mpf(1)/3); psi = P1/s; dk = [n[0]/s, n[1]/s]
    random.seed(seed+77); H = herm(); H = H/(2*ip(psi, H*phi).real)
    return C, phi, dk, psi, H
class A2:
    def __init__(self, seed): self.C0, self.phi, self.dk, self.psi, self.H = a2coin(seed); self.o = 1 if self.dk[0] > 0 else -1
    def at(self, h): return self.C0*mp.expm(mp.mpc(0, 1)*h*self.H)
    def levels(self, C, e2, sg):
        """critical k_1 and levels theta near Y=+-e2/sqrt3 (sg=+1) or +-i e2/sqrt3 (sg=-1); returned in the order y_c=+,-"""
        Q = S.DiscPoly(C); r = []
        for q in (1, -1): yc = q*(1 if sg > 0 else mp.mpc(0, 1))/mp.sqrt(3); r.append(Q.crit(yc*e2*self.dk[0], 0))
        assert abs(r[0][0]-r[1][0]) > abs(e2)*mp.mpf('0.1'), 'critical points not separated'; return r
    def M(self, Cf, th, e2, theta, shape):
        """z=e^{i th}; near part of the contour: k=A+B y, y along `shape`; far part real, around the fourth branch point"""
        z = mid((I*A(th)).exp()); zC = pre(Cf, z); sh = S.Sheet.__new__(S.Sheet); ks = sh.quartic_roots(zC); fk = [fl(k) for k in ks]; o = self.o
        ks.sort(key=lambda k: abs(fl(k))); sm = ks[:3]; k4 = ks[3]; A0, B, pts = shape(sm, self)            # pts: list of (y0,y1) panels in ascending direction of y
        al = cmath.phase(fl(B)*o); tgt = theta/2; al += 2*math.pi*round((tgt-al)/(2*math.pi)); assert abs(al-tgt) < 0.5, ('rotation', al, tgt)
        lB = abs(fl(B)); alb = arb(0)+(B*o).log().imag+2*PI*round((al-cmath.phase(fl(B)*o))/(2*math.pi)); d4 = abs(fl(k4-A0)); r2 = min(0.4*d4, 0.5, 0.5*self.pole); r1 = 2*lB; assert r1 < 0.5*r2
        segs = []
        def lin(p, q, n):
            for j in range(n):
                a0 = p+(q-p)*j/n; a1 = p+(q-p)*(j+1)/n; m = (a0+a1)/2; h = (a1-a0)/2; segs.append((lambda x, m=m, h=h: (m+h*x, h)))
        def spiral(sgn, inward):
            l1 = arb(r1).log(); l2 = arb(r2).log(); L = l2-l1; sl = 1-I*alb/L; n = max(3, int(abs(fl(sl*L))/0.6)+1); out = []
            for j in range(n):
                a0 = l1+L*j/n; a1 = l1+L*(j+1)/n; m = (a0+a1)/2; h = (a1-a0)/2
                if inward: h = -h
                out.append((lambda x, m=m, h=h: (lambda e: (A0+e, e*sl*h))(sgn*(m+h*x+I*alb*(1-(m+h*x-l1)/L)).exp())))
            if inward: out.reverse()
            segs.extend(out)
        def arm(p, q, near):
            """straight real path, geometric panels away from the points in near"""
            pr, qr = fl(p).real, fl(q).real; t = [pr]
            while t[-1] < qr:
                d = min(abs(t[-1]-x) for x in near); t.append(min(qr, t[-1]+max(0.02, min(0.25, 0.35*d))))
            for j in range(len(t)-1): lin(p if j == 0 else p+arb(t[j]-pr), q if j == len(t)-2 else p+arb(t[j+1]-pr), 1)
        # far part: from A0+r2 to A0-r2+2pi, around k4 on the side `self.side`
        x0 = fl(A0).real; x4 = fl(k4).real
        while x4 < x0: x4 += 2*math.pi
        rd = 0.35*min(x4-x0, 2*math.pi-(x4-x0)); K4 = mid(k4+2*PI*round((x4-fl(k4).real)/(2*math.pi)))
        e0 = A0+arb(r2); e3 = A0-arb(r2)+2*PI; near = [x0, x0+2*math.pi, x4]
        far = []; segs_save = segs
        p1 = A0+arb(x4-rd-x0); p2 = A0+arb(x4+rd-x0); top = K4+I*arb(0.6*rd)*self.side
        ks_ = A0+arb((x4+rd+fl(e3).real)/2-x0)                                                              # start point: between k4 and the cluster
        lin_start = ks_
        arm(ks_, e3, near); spir = len(segs)
        # near part (shifted by 2 pi: subtract)
        sh2 = 2*PI
        def shifted(fun): return lambda x: (lambda r: (r[0]+sh2, r[1]))(fun(x))
        a = len(segs); spiral(-1, True)
        seq = pts if o > 0 else [(q, p) for p, q in reversed(pts)]
        for p, q in seq: lin(A0+B*p, A0+B*q, 1)
        spiral(1, False)
        for i in range(a, len(segs)): segs[i] = shifted(segs[i])
        a = len(segs); arm(e0, p1, near); lin(p1, top, 5); lin(top, p2, 5); arm(p2, ks_, near)
        for i in range(a, len(segs)): segs[i] = shifted(segs[i])
        xs = mid((I*ks_).exp()); wr = S.wphys(pre(self.C0f, (I*0).exp()*(1-arb(10)**-12)), mid((I*arb(fl(ks_).real)).exp()))
        w = mid(node(zC, xs, False)[0]).sqrt(); q = fl(w/wr); w = w if q.real > 0 else -w; w0 = w; assert abs(q.imag) < 0.5*abs(q)
        xr = [mid((I*k).exp()) for k in ks]; fp = [fl(xs-a) for a in xr]; xp = fl(xs); tot = [acb(0)]*16; gl = GL(S.NG); worst = 0
        for sg in segs:
            for x, wt in gl:
                k, dk = sg(x); xx = mid((I*k).exp()); w2, G, *_ = node(zC, xx); wn = mid(w2).sqrt(); fn = [fl(xx-a) for a in xr]
                inc = [cmath.phase(b/a) for a, b in zip(fp, fn)]; assert max(map(abs, inc)) < 1.9, ('step', inc); ph = sum(inc)/2-cmath.phase(fl(xx)/xp); q = fl(wn/w)*cmath.exp(-1j*ph)
                if q.real < 0: wn = -wn; q = -q
                worst = max(worst, abs(q.imag)/abs(q)); w = wn; fp = fn; xp = fl(xx); g = G(w); f = mid(wt*dk)
                for i in range(16): tot[i] = mid(tot[i]+g[i]*f)
        q = fl(w0/w); assert abs(q-1) < 0.5, ('w does not close', q)
        return [mid(t/(2*PI)) for t in tot], len(segs)*S.NG
    def setside(self):
        """side on which the real contour passes the fourth branch point (|z|<1)"""
        self.C0f = S.m2f(self.C0); sh = S.Sheet.__new__(S.Sheet); ks = sh.quartic_roots(pre(self.C0f, acb('0.999'))); ks.sort(key=lambda k: abs(fl(k))); f = fl(ks[3]).imag; self.side = -1 if f > 0 else 1; self.k4 = fl(ks[3])
        # poles of the residue form on the second sheet (y=0 or infinity): the rotating part of the contour must stay closer to m
        m = lambda *q: S.minor(self.C0, q); L = [(-m(0, 1, 2)-m(2), m(0, 2), m(1, 2)), (-m(0, 1, 3)-m(3), m(0, 3), m(1, 3))]
        self.pole = min(abs(-1j*cmath.log(r)) for a, b, c in L for r in np.roots([complex(b), complex(a), complex(c)]))
def shape_crit(yc, eta):
    """contour through the pinching pair near y_c, below the third root -2y_c"""
    def f(sm, obj):
        fk = [fl(k) for k in sm]; pr = min(((0, 1), (0, 2), (1, 2)), key=lambda p: abs(fl(sm[p[0]]-sm[p[1]]))); j = 3-sum(pr); m = mid((sm[pr[0]]+sm[pr[1]])/2)
        B = mid((m-sm[j])/(3*arb(yc))); A0 = mid(m-B*arb(yc)); se = math.sqrt(eta); r3 = -2*yc; L = []
        d = [0.25*se]
        while d[-1] < 0.35: d.append(min(0.35, d[-1]*1.6))
        g = [(-d[i+1], -d[i]) for i in range(len(d)-1)][::-1]+[(-d[0], d[0])]+[(d[i], d[i+1]) for i in range(len(d)-1)]
        near = [(acb(yc)+p, acb(yc)+q) for p, q in g]
        det = [(acb(r3-0.4), acb(r3-0.2, -0.2)), (acb(r3-0.2, -0.2), acb(r3, -0.4)), (acb(r3, -0.4), acb(r3+0.2, -0.2)), (acb(r3+0.2, -0.2), acb(r3+0.4))]
        def fill(a, b):
            n = max(1, int(abs(b-a)/0.15)+1); return [(acb(a+(b-a)*i/n), acb(a+(b-a)*(i+1)/n)) for i in range(n)]
        if yc > 0: L = fill(-2, r3-0.4)+det+fill(r3+0.4, yc-0.35)+near+fill(yc+0.35, 2)
        else: L = fill(-2, yc-0.35)+near+fill(yc+0.35, r3-0.4)+det+fill(r3+0.4, 2)
        return A0, B, L
    return f
def shape_line(e2, dk1, below):
    """sign '-': y along the real line, moved below the real root (below: its position)"""
    def f(sm, obj):
        c = mid((sm[0]+sm[1]+sm[2])/3); B = A(e2*dk1); r3 = below; L = []
        det = [(acb(r3-0.4), acb(r3-0.2, -0.2)), (acb(r3-0.2, -0.2), acb(r3, -0.4)), (acb(r3, -0.4), acb(r3+0.2, -0.2)), (acb(r3+0.2, -0.2), acb(r3+0.4))]
        def fill(a, b):
            n = max(1, int(abs(b-a)/0.15)+1); return [(acb(a+(b-a)*i/n), acb(a+(b-a)*(i+1)/n)) for i in range(n)]
        return c, B, fill(-2, r3-0.4)+det+fill(r3+0.4, 2)
    return f
def nN(m):
    m = mp.matrix([[S.f2m(m[4*i+j]) for j in range(4)] for i in range(4)]); n = m**-1; n = np.array([[complex(n[i, j]) for j in range(4)] for i in range(4)]); mm = np.array([[complex(m[i, j]) for j in range(4)] for i in range(4)])
    return np.linalg.norm(n, 2), np.linalg.norm(mm, 2), n
if __name__ == '__main__':
    seed = int(sys.argv[1]); h0 = mp.mpf(sys.argv[2]); X = A2(seed); X.setside(); etas = [1e-1, 1e-3, 1e-6, 1e-9]; print('seed', seed, '|h|', mp.nstr(h0, 3), 'fourth branch point', X.k4, 'nearest second-sheet pole at |k_1| = %.3f' % X.pole, 'o', X.o, 'dk1', mp.nstr(X.dk[0], 5), '|psi|', mp.nstr(mp.norm(X.psi), 4), flush=True)
    best = {}; first = {}
    for sg in (1, -1):
        for it in range(-16, 17):
            th = mp.pi*it/2; h = sg*h0*mp.expj(th); C = X.at(h); Cf = S.m2f(C); e2 = mp.sqrt(h0)*mp.expj(th/2); cr = X.levels(C, e2, sg)
            if sg > 0: e6 = (cr[1][1]-cr[0][1])*3*mp.sqrt(3)/4             # P=s+y-y^3: critical value s_c=y_c^3-y_c = -+2/(3 sqrt3) for y_c=+-1/sqrt3
            else: e6 = (cr[0][1]-cr[1][1])*3*mp.sqrt(3)/(4*mp.mpc(0, 1))   # P=s-y-y^3: s_c=y_c+y_c^3=2y_c/3=+-2i/(3 sqrt3)
            assert abs(e6/(e2**3)-1) < 0.3, ('e6', mp.nstr(e6/e2**3, 5))
            if sg > 0:
                for q in (0, 1):
                    for eta in etas:
                        m, nn = X.M(Cf, cr[q][1]+e6*mp.mpc(0, eta), e2, float(th), shape_crit((1 if q == 0 else -1)/math.sqrt(3), eta)); a, b, n = nN(m); key = (sg, q, eta)
                        best.setdefault(key, []).append((a, b))
                        if it % 4 == 0: first[(key, it)] = n
            else:
                mean = (cr[0][1]+cr[1][1])/2
                for s in (-3.0, -0.5, 0.0, 0.5, 3.0):
                    r = [x for x in np.roots([-1, 0, -1, s]) if abs(x.imag) < 1e-9][0].real
                    m, nn = X.M(Cf, mean+e6*mp.mpc(s, 1e-9), e2, float(th), shape_line(e2, X.dk[0], r)); a, b, n = nN(m); best.setdefault((sg, s), []).append((a, b))
                    if it % 4 == 0: first[((sg, s), it)] = n
    for k, v in best.items(): print('sign %+d  %-22s max over 33 angles: |N| %.4f (min %.4f)   |M| between %.3g and %.3g   |N(8pi)-N(0)| %.1e  |N(-8pi)-N(0)| %.1e  (after 2pi, 4pi, 6pi: %.1e %.1e %.1e)' % (k[0], ('critical value %d, eta=%g' % (k[1]+1, k[2])) if k[0] > 0 else 's=%g' % k[1], max(x[0] for x in v), min(x[0] for x in v), min(x[1] for x in v), max(x[1] for x in v), np.abs(first[(k, 16)]-first[(k, 0)]).max(), np.abs(first[(k, -16)]-first[(k, 0)]).max(), *[np.abs(first[(k, i)]-first[(k, 0)]).max() for i in (4, 8, 12)]), flush=True)
