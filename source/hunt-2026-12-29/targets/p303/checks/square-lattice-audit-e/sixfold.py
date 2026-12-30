"""M(z) of a real 4x4 coin near a symmetric A_3^- coin, continued to all six sheets around the two small critical values.
Nothing of the local theory (4.1) is used for M: the k_2-integral is a residue, the k_1-integral runs over a contour that follows the four branch points.
Coins: C(lambda,eps) = C_3 exp(i(p_1H_1+p_2H_2)), H_i fixed random Hermitian, (p_1,p_2) solved so that u=6 lambda^2, v=(-8+eps) lambda^3 (measured from the three critical levels).
sigma: theta = theta_0+lambda^4(sigma+3-eps), z = e^{i theta}."""
import random
import mpmath as mp
from flint import acb, arb, acb_mat, acb_poly, ctx
from subm import coin, line, herm, ip
mp.mp.dps = 60
ctx.prec = 210
PI = arb.pi()
I = acb(0, 1)
def A(x):
    x = mp.mpmathify(x)
    return acb(arb(mp.nstr(x.real, 58)), arb(mp.nstr(x.imag, 58)))
def m2f(C): return [[A(C[i, j]) for j in range(4)] for i in range(4)]
def f2m(x): return mp.mpc(mp.mpf(x.real.mid().str(50, radius=False)), mp.mpf(x.imag.mid().str(50, radius=False)))
def mid(x): return acb(x.real.mid(), x.imag.mid())
def fl(x): return complex(float(x.real.mid()), float(x.imag.mid()))
# ---------- coins ----------
def base(seed):
    """symmetric A_3^- coin C_3 with X^2-Y^4; returns C_3, phi, dk (dk/dY), psi, chi"""
    rnd = random.Random(seed)
    a = mp.mpf(rnd.uniform(0.35, 0.9)); v = [mp.mpf(rnd.uniform(0.6, 1.3)), mp.mpf(rnd.choice([-1, 1])*rnd.uniform(0.6, 1.3))]
    tau = mp.mpf(rnd.choice([-1, 1])*rnd.uniform(0.6, 1.3)); sg = rnd.choice([-1, 1]); T = mp.matrix(3, 3)
    T[0, 0] = sg*v[0]**2; T[1, 1] = sg*v[1]**2; T[0, 1] = mp.mpc(sg*v[0]*v[1], tau); T[1, 0] = mp.conj(T[0, 1]); T[2, 2] = -sg*mp.mpf(rnd.uniform(0.4, 1.5))
    C, phi, b = coin(a, T); n = [b*v[1], -a*v[0]]
    if line(C, phi, [n[1], -n[0]])[1] < 0: C = C.apply(mp.conj)
    c1, c2, c3, c4, P1, P2 = line(C, phi, n); s = (-c4)**(mp.mpf(1)/4)
    return C, phi, [n[0]/s, n[1]/s], P1/s, P2/s**2
def tcrit(eps):
    """critical points t of q(t)=-eps t+4t^3+t^4: near pair, third"""
    r = sorted(mp.polyroots([4, 12, 0, -eps], maxsteps=2000, extraprec=400), key=lambda t: abs(t)); n = r[:2]
    if abs(mp.im(n[0])) < mp.mpf(10)**-50: n = sorted((mp.re(t) for t in n))
    return [mp.mpmathify(n[0]), mp.mpmathify(n[1]), mp.re(r[2])]
def ratio3(eps):
    """real cube root of ((q1-q2)/(q3-(q1+q2)/2))^2, analytic in eps near 0"""
    t = tcrit(eps); q = [-eps*x+4*x**3+x**4 for x in t]; r = mp.re(((q[0]-q[1])/(q[2]-(q[0]+q[1])/2))**2); return mp.sign(r)*abs(r)**(mp.mpf(1)/3), q
def calib(w):
    """w=-(critical levels) -> (c,lambda,eps): w_i = c-lambda^4(q_i+3-eps)"""
    r = mp.re(((w[0]-w[1])/(w[2]-(w[0]+w[1])/2))**2); g = mp.sign(r)*abs(r)**(mp.mpf(1)/3)
    e0, e1 = g*mp.mpf('10'), g*mp.mpf('10.5'); f0, f1 = ratio3(e0)[0]-g, ratio3(e1)[0]-g
    for _ in range(60):
        if f1 == f0: break
        e2 = e1-f1*(e1-e0)/(f1-f0); e0, f0, e1, f1 = e1, f1, e2, ratio3(e2)[0]-g
        if abs(e1-e0) < abs(e1)*mp.mpf(10)**-42: break
    q = ratio3(e1)[1]; l4 = -mp.re((w[2]-(w[0]+w[1])/2)/(q[2]-(q[0]+q[1])/2)); lam = l4**(mp.mpf(1)/4)
    return mp.re(w[2])+l4*(q[2]+3-e1), lam, e1
class Family:
    def __init__(self, seed):
        self.C3, self.phi, self.dk, self.psi, self.chi = base(seed); random.seed(1000+seed); n2 = mp.norm(self.psi)**2
        self.H = [self.psi*self.psi.H/n2**2+mp.mpf('0.15')*herm(), (self.psi*self.phi.H+self.phi*self.psi.H)/(2*n2)+mp.mpf('0.15')*herm()]
        f = lambda H: ((2*ip(self.chi, H*self.phi)+ip(self.psi, H*self.psi)-mp.norm(self.psi)**2*ip(self.phi, H*self.phi)).real, 2*ip(self.psi, H*self.phi).real)
        self.J = mp.matrix([[f(self.H[0])[0], f(self.H[1])[0]], [f(self.H[0])[1], f(self.H[1])[1]]]); self.state = None
    def coin(self, p): return self.C3*mp.expm(mp.mpc(0, 1)*(p[0]*self.H[0]+p[1]*self.H[1]))
    def measure(self, p, lam, eps, off):
        """critical points as double roots of q(x,z)=x^2(B^2-4AA'); start values x=exp(i(Y dk_1+off))"""
        C = self.coin(p); Q = DiscPoly(C); t = tcrit(eps); cr = []
        for i in range(3):
            y = lam*(1+t[i]); cr.append(Q.crit(y*self.dk[0]+off[i], 0))
        assert abs(cr[0][0]-cr[1][0]) > mp.mpf(10)**-35, 'near pair not separated'
        c, l, e = calib([-x[1] for x in cr]); y = [l*(1+x) for x in tcrit(e)]
        d = lambda i, j: abs(cr[i][0]-y[j]*self.dk[0])
        if d(0, 1)+d(1, 0) < d(0, 0)+d(1, 1): cr[0], cr[1] = cr[1], cr[0]
        return c, l, e, cr, [cr[i][0]-y[i]*self.dk[0] for i in range(3)]
    def jac(self, p, l, e, off):
        f = lambda l, e: mp.matrix([6*l**2, (-8+e)*l**3]); h = mp.mpf(10)**-22; Jm = mp.matrix(2, 2)
        for m in (0, 1):
            pp = p.copy(); pp[m] += h; _, l1, e1, _, _ = self.measure(pp, l, e, off); dd = (f(l1, e1)-f(l, e))/h; Jm[0, m] = dd[0]; Jm[1, m] = dd[1]
        return Jm
    def newton(self, lam, eps, p, off, tol=mp.mpf(10)**-36):
        tgt = mp.matrix([6*lam**2, (-8+eps)*lam**3]); l, e = lam, eps
        f = lambda l, e: mp.matrix([6*l**2, (-8+e)*l**3])
        for it in range(40):
            c, l, e, cr, off = self.measure(p, l, e, off); r = tgt-f(l, e)
            if abs(r[0])/lam**2+abs(r[1])/lam**3 < tol: return p, c, cr, off
            Jm = self.jac(p, l, e, off)
            p = p+mp.lu_solve(Jm, r)
        raise RuntimeError('no convergence')
    def solve(self, lam, eps, start=None):
        """continuation: lambda from 0.004 at eps=1, then eps"""
        lam, eps = mp.mpf(lam), mp.mpf(eps); l = min(lam, mp.mpf('0.004')); e = mp.mpf(1); off = [mp.mpf(0)]*3; key = (mp.nstr(lam, 15))
        if not hasattr(self, 'cache'): self.cache = {}
        if key in self.cache: p, c, cr, off = self.cache[key]; l = lam
        else:
            p, c, cr, off = self.newton(l, e, self.J**-1*mp.matrix([6*l**2, (-8+e)*l**3]), off)
            fac = mp.mpf('1.3')
            while l < lam:
                ln = min(lam, l*fac); lin0 = self.J**-1*mp.matrix([6*l**2, (-8+e)*l**3]); corr = self.J*(p-lin0); f = ln/l
                p0 = self.J**-1*(mp.matrix([6*ln**2, (-8+e)*ln**3])+mp.matrix([corr[0]*f**3, corr[1]*f**4]))
                try: r = self.newton(ln, e, p0, [x*f**2 for x in off])
                except (AssertionError, ZeroDivisionError, RuntimeError, ValueError):
                    fac = mp.sqrt(fac); assert fac > 1.0005, 'continuation stuck at lambda=%s' % mp.nstr(l, 6); continue
                p, c, cr, off = r; l = ln
            self.cache[key] = (p, c, cr, off)
        fac = mp.mpf('0.5')
        while e != eps:
            en = max(eps, e*fac) if eps > 0 else e*fac if e > abs(eps) else eps
            p0 = p+mp.lu_solve(self.jac(p, l, e, off), mp.matrix([0, (en-e)*l**3])); sc = 1 if en < 0 else mp.sqrt(en/e); m0 = (off[0]+off[1])/2; d0 = (off[0]-off[1])/2
            try: r = self.newton(l, en, p0, [m0+d0*sc, m0-d0*sc, off[2]])
            except (AssertionError, ZeroDivisionError, RuntimeError, ValueError):
                fac = mp.sqrt(fac); assert fac < 0.999, 'eps continuation stuck'; continue
            p, c, cr, off = r; e = en
        self.last = cr
        return self.coin(p), -c, p
def minor(C, S):
    n = len(S)
    if n == 0: return mp.mpf(1)
    return mp.det(mp.matrix([[C[i, j] for j in S] for i in S])) if n > 1 else C[S[0], S[0]]
class DiscPoly:
    """q(x,z) = x^2(B^2-4AA'), p_C = A y + B + A'/y"""
    def __init__(self, C):
        m = lambda *S: minor(C, S)
        # polynomials in (x,z): dict (i,j)->coef, multiplied by x
        A_ = {(1, 1): -m(2), (2, 2): m(0, 2), (0, 2): m(1, 2), (1, 3): -m(0, 1, 2)}; Ap = {(1, 1): -m(3), (2, 2): m(0, 3), (0, 2): m(1, 3), (1, 3): -m(0, 1, 3)}
        B = {(1, 0): mp.mpf(1), (2, 1): -m(0), (0, 1): -m(1), (1, 2): m(0, 1)+m(2, 3), (2, 3): -m(0, 2, 3), (0, 3): -m(1, 2, 3), (1, 4): m(0, 1, 2, 3)}
        q = {}
        def add(P, Q, f):
            for a, ca in P.items():
                for b, cb in Q.items(): k = (a[0]+b[0], a[1]+b[1]); q[k] = q.get(k, 0)+f*ca*cb
        add(B, B, 1); add(A_, Ap, -4); self.q = q
    def ev(self, x, z):
        px = [mp.mpf(1)]; pz = [mp.mpf(1)]
        for _ in range(4): px.append(px[-1]*x)
        for _ in range(8): pz.append(pz[-1]*z)
        f = fx = fz = fxx = fxz = mp.mpf(0)
        for (i, j), c in self.q.items():
            f += c*px[i]*pz[j]
            if i: fx += i*c*px[i-1]*pz[j]
            if j: fz += j*c*px[i]*pz[j-1]
            if i > 1: fxx += i*(i-1)*c*px[i-2]*pz[j]
            if i and j: fxz += i*j*c*px[i-1]*pz[j-1]
        return f, fx, fz, fxx, fxz
    def crit(self, k, th):
        x = mp.expj(k); z = mp.expj(th)
        for it in range(60):
            f, fx, fz, fxx, fxz = self.ev(x, z); dz = -f/fz; z += dz
            if abs(dz) < mp.mpf(10)**-30: break
        for it in range(200):
            f, fx, fz, fxx, fxz = self.ev(x, z); det = fx*fxz-fz*fxx
            dx = -(f*fxz-fz*fx)/det; dz = -(fx*fx-fxx*f)/det; x += dx; z += dz
            if abs(dx)+abs(dz) < mp.mpf(10)**-56: break
        return -1j*mp.log(x), -1j*mp.log(z)
# ---------- the k_2-residue ----------
def pre(Cf, z):
    zC = [[z*Cf[i][j] for j in range(4)] for i in range(4)]
    return zC
def node(zC, x, want=True):
    """returns w^2 (times detP^2 normalisation) and a closure giving the 16 entries for a chosen w"""
    xi = 1/x
    p11, p12, p21, p22 = xi-zC[0][0], -zC[0][1], -zC[1][0], x-zC[1][1]
    dP = p11*p22-p12*p21; iD = 1/dP
    i11, i12, i21, i22 = p22*iD, -p12*iD, -p21*iD, p11*iD
    q = zC
    # U = P^-1 Q12, V = Q21 P^-1, Q = -zC blocks
    U11 = -(i11*q[0][2]+i12*q[1][2]); U12 = -(i11*q[0][3]+i12*q[1][3]); U21 = -(i21*q[0][2]+i22*q[1][2]); U22 = -(i21*q[0][3]+i22*q[1][3])
    V11 = -(q[2][0]*i11+q[2][1]*i21); V12 = -(q[2][0]*i12+q[2][1]*i22); V21 = -(q[3][0]*i11+q[3][1]*i21); V22 = -(q[3][0]*i12+q[3][1]*i22)
    R11 = q[2][2]-(q[2][0]*U11+q[2][1]*U21); R12 = q[2][3]-(q[2][0]*U12+q[2][1]*U22); R21 = q[3][2]-(q[3][0]*U11+q[3][1]*U21); R22 = q[3][3]-(q[3][0]*U12+q[3][1]*U22)
    t = 1+R11*R22-R12*R21; w2 = (t*t-4*R11*R22)*dP*dP
    if not want: return w2, None, t, R11, R22, dP
    def G(w):
        rt = iD*w; ir = 1/rt; h = (t-2*R11*R22)*ir
        f11 = (h-1)/(2*R11); f22 = (h-1)/(2*R22); f12 = R12*ir; f21 = R21*ir
        e11 = 1+f11*R11+f12*R21; e12 = f11*R12+f12*R22; e21 = f21*R11+f22*R21; e22 = 1+f21*R12+f22*R22
        a11 = f11*V11+f12*V21; a12 = f11*V12+f12*V22; a21 = f21*V11+f22*V21; a22 = f21*V12+f22*V22
        return [(i11+U11*a11+U12*a21)*xi, (i12+U11*a12+U12*a22)*x, -(U11*e11+U12*e21), -(U11*e12+U12*e22),
                (i21+U21*a11+U22*a21)*xi, (i22+U21*a12+U22*a22)*x, -(U21*e11+U22*e21), -(U21*e12+U22*e22),
                -a11*xi, -a12*x, e11, e12, -a21*xi, -a22*x, e21, e22]
    return w2, G, t, R11, R22, dP
def wphys(zC, x):
    """w with |y_1|<1, y_1=(t-rt)/(2R11), rt=w/dP  (|z|<1)"""
    w2, _, t, R11, R22, dP = node(zC, x, False); w = mid(w2).sqrt(); rt = w/dP
    y1 = (t-rt)/(2*R11); y2 = (t+rt)/(2*R11)
    return w if float(abs(y1).mid()) < float(abs(y2).mid()) else -w
_gl = {}
def GL(n):
    if n not in _gl:
        xs = []; 
        for k in range(n):
            x, wt = arb.legendre_p_root(n, k, weight=True); xs.append((x.mid(), wt.mid()))
        xs.sort(key=lambda t: float(t[0])); _gl[n] = xs
    return _gl[n]
NG = 26
class Sheet:
    """M on the six-fold cover for one coin"""
    def __init__(self, C, theta0, lam, eps):
        self.C = m2f(C); self.th0 = A(theta0); self.lam = A(lam); self.eps = A(eps); self.zref = (I*(self.th0+self.lam**4*3)).exp()
    def z(self, r, phi):
        sig = arb(r)*(I*phi).exp() if not isinstance(r, arb) else r*(I*phi).exp()
        return mid((I*(self.th0+self.lam**4*(sig+3-self.eps))).exp())
    def quartic_roots(self, zC):
        n = 8; vals = []; om = [(I*2*PI*j/n).exp() for j in range(n)]
        for j in range(n): vals.append(node(zC, om[j], False)[0]*om[j]**2)
        co = [mid(sum((vals[j]*om[(-j*m) % n] for j in range(n)), acb(0))/n) for m in range(5)]
        rt = acb_poly(co).roots()
        return [mid(-I*mid(x).log()) for x in rt]
    def contour(self, zC, phi):
        ks = self.quartic_roots(zC); fk = [fl(k) for k in ks]
        far = max(range(4), key=lambda j: abs(fk[j]-sum(fk[i] for i in range(4) if i != j)/3)); sm = [ks[j] for j in range(4) if j != far]
        c = mid((sm[0]+sm[1]+sm[2])/3); R = max(abs(fl(k-c)) for k in sm); D = abs(fl(ks[far]-c)); o = 1 if fl(ks[far]-c).real < 0 else -1
        al = (phi-mp.pi/2)/3; import cmath, math
        fa = float(al); ang = sorted(((cmath.phase(fl(k-c)*o)-fa)*180/math.pi) % 360 for k in sm)   # expected 30,150,270
        dev = max(abs(ang[0]-30), abs(ang[1]-150), abs(ang[2]-270))
        assert dev < 22, ('roots not where expected', ang, R, D)
        segs = []                                   # list of (function(xi in [-1,1]) -> k, dk)
        al = arb(mp.nstr(al, 55))
        def lin(p, q, n):
            for j in range(n):
                a0 = p+(q-p)*j/n; a1 = p+(q-p)*(j+1)/n; m = (a0+a1)/2; h = (a1-a0)/2
                segs.append((lambda x, m=m, h=h: (m+h*x, h)))
        def spiral(sgn, l1, l2, inward):
            """k=c+o*sgn*exp(l+i al (1-(l-l1)/(l2-l1)))"""
            L = l2-l1; sl = 1-I*al/L; n = max(2, int(abs(fl(sl*L))/0.6)+1); rng = range(n)
            out = []
            for j in rng:
                a0 = l1+L*j/n; a1 = l1+L*(j+1)/n; m = (a0+a1)/2; h = (a1-a0)/2
                if inward: h = -h
                out.append((lambda x, m=m, h=h: (lambda e: (c+e, e*sl*h))(o*sgn*(m+h*x+I*al*(1-(m+h*x-l1)/L)).exp())))
            if inward: out.reverse()
            segs.extend(out)
        x1 = 2*R; x2 = 0.5*D; assert x1 < 0.95*x2, ('R too large', R, D)
        l1 = arb(x1).log(); l2 = arb(x2).log(); rot = (I*al).exp()
        # left arm: from c-o pi to c-o 1.6 D (geometric), around the far root on the side Im(o k)>0, to c-o x2
        def geo(d0, d1):
            r = [d0]
            while r[-1] < d1: r.append(min(d1, r[-1]*1.45, r[-1]+0.22))
            return r
        pi = math.pi
        g = geo(1.6*D, pi)[::-1]
        for j in range(len(g)-1): lin(c-o*(PI if j == 0 else arb(g[j])), c-o*arb(g[j+1]), 1)
        lin(c-o*arb(1.6*D), c+o*acb(-D, 0.55*D), 4); lin(c+o*acb(-D, 0.55*D), c-o*arb(x2), 4)
        spiral(-1, l1, l2, True)
        lin(c-o*arb(x1)*rot, c+o*arb(x1)*rot, 9)
        spiral(1, l1, l2, False)
        g = geo(x2, pi)
        for j in range(len(g)-1): lin(c+o*arb(g[j]), c+o*(PI if j == len(g)-2 else arb(g[j+1])), 1)
        return c, o, segs, R, D, dev, ks
    def M(self, r, phi, info=False):
        z = self.z(r, arb(mp.nstr(phi, 55))); zC = pre(self.C, z); c, o, segs, R, D, dev, ks = self.contour(zC, mp.mpf(phi)); xr = [mid((I*k).exp()) for k in ks]
        xs = (I*(c-o*PI)).exp(); wr = wphys(pre(self.C, self.zref*(1-arb(10)**-12)), (I*(arb(fl(c).real)-o*PI)).exp())
        w2 = node(zC, xs, False)[0]; w = mid(w2).sqrt(); w = w if (fl(w/wr)).real > 0 else -w; w0 = w
        tot = [acb(0)]*16; gl = GL(NG); worst = 0; fp = [fl(xs-a) for a in xr]; xp = fl(xs); import cmath
        for sg in segs:
            for x, wt in gl:
                k, dk = sg(x); xx = mid((I*k).exp()); w2, G, *_ = node(zC, xx); wn = mid(w2).sqrt()
                fn = [fl(xx-a) for a in xr]; inc = [cmath.phase(b/a) for a, b in zip(fp, fn)]; assert max(map(abs, inc)) < 1.9, ('step too large', inc)
                ph = sum(inc)/2-cmath.phase(fl(xx)/xp); q = fl(wn/w)*cmath.exp(-1j*ph)
                if q.real < 0: wn = -wn; q = -q
                worst = max(worst, abs(q.imag)/abs(q)); w = wn; fp = fn; xp = fl(xx); g = G(w); f = mid(wt*dk)
                for i in range(16): tot[i] = mid(tot[i]+g[i]*f)
        qq = fl(w0/w); assert abs(qq-1) < 0.5, ('w does not close', qq)
        res = [mid(t*o/(2*PI)) for t in tot]
        return (res, dict(R=R, D=D, dev=dev, nodes=len(segs)*NG, worst=worst)) if info else res
def simple(Cf, z, n):
    """straight contour k_1 real, trapezoidal rule, |z|<1"""
    zC = pre(Cf, z); tot = [acb(0)]*16
    for j in range(n):
        x = (I*2*PI*(arb(j)+arb(0.5))/n).exp(); w = wphys(zC, x); g = node(zC, x)[1](w)
        for i in range(16): tot[i] = mid(tot[i]+g[i])
    return [t/n for t in tot]
