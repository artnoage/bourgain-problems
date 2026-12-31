# Test of Proposition 7.5 on a 2x2 model with the exact structure of Lemma 7.2:
#   M = a + J_0 b_0 + J_1 b_1,  b_0 = kappa (phi phi^T + (delta/3) psi psi^T),  b_1 = kappa (phi psi^T + psi phi^T)
# (this is (7.8) for beta(Y) = kappa (phi + Y psi)(phi + Y psi)^T).
# I(delta) = (1/pi) int_{-r}^{r} N^* N dsigma is computed for delta = +- e^4 in high precision; the coefficients of
# e^12 log e and e^16 log e are extracted by solving a linear system and compared with -6 (1/pi) S[N,N].
import sys
from flint import acb, arb, acb_mat, arb_mat, ctx
from multiprocessing import Pool
PREC = 420
ctx.prec = PREC
I = acb(0, 1)
def const():
    g = {}
    g['pi'] = arb.pi(); g['s3'] = arb(3).sqrt(); g['xc'] = 2/(3*g['s3'])
    return g
G = const()
pi = G['pi']
omega = [acb(1), acb(arb(2)/3).exp_pi_i(), acb(-arb(2)/3).exp_pi_i()]

def Kf(m, m1, above=False):
    """K(m), m1 = 1-m; above: m > 1 real, limit from above"""
    if above: k1 = -I*acb((-m1).real.sqrt())
    else: k1 = acb(m1).sqrt()
    return acb(pi)/(2*acb(1).agm(k1))
def Ef(m, m1, above=False):
    if not above: return acb(m).elliptic_e()
    k2 = 1/acb(m).real; k = k2.sqrt(); kp2 = (-m1).real*k2
    K = acb(pi)/(2*acb(1).agm(acb(kp2.sqrt()))); Kp = acb(pi)/(2*acb(1).agm(acb(k)))
    E = acb(k2).elliptic_e(); Ep = acb(kp2).elliptic_e()
    return (E - I*Ep - kp2*K + I*k2*Kp)/k

def J01(kind, eta, sgn):
    """J_0, J_1 at (x, delta), x real, boundary values from above; symmetry J_0(-x) = -i conj J_0(x), J_1(-x) = i conj J_1(x)"""
    J0, J1 = J01p(kind, eta)
    if sgn < 0: return -I*J0.conjugate(), I*J1.conjugate()
    return J0, J1
def J01p(kind, eta):
    """kind '+in' : delta=+1, x = xc*(1-eta), 0<eta<1 ; '+out': delta=+1, x = xc*(1+eta) ; '-': delta=-1, x = eta > 0"""
    s3 = G['s3']
    if kind == '+in':
        th = 2*(eta/2).sqrt().asin()/3
        r3 = 2/s3*th.cos(); r1 = 2/s3*(th + 2*pi/3).cos(); r2 = 2/s3*(th + 4*pi/3).cos()
        d21 = 4/s3*(pi/3).sin()*th.sin()
        ra, rb, rc = r1, r3, r2
        dca = d21; dba = r3 - r1; dcb = r2 - r3
        m = dba/dca; m1 = dcb/dca
        K = Kf(m, m1, True); E = Ef(m, m1, True)
    else:
        if kind == '+out':
            t = 2*(eta/2).sqrt().asinh()/3
            r = [2/s3*(I*t + 2*pi*j/3).cos() for j in (0, 1, 2)]
        else:
            t = (eta/G['xc']).asinh()/3
            r = [2/s3*(acb(t) + I*2*pi*j/3).sinh() for j in (0, 1, 2)]
        up, lo = (r[1], r[2]) if float(r[1].imag) > 0 else (r[2], r[1])
        ra, rb, rc = acb(r[0].real), up, lo
        dcb = acb(0, -4/s3*(pi/3).sin()*t.sinh()) if kind == '+out' else rc - rb
        dca = rc - ra; dba = rb - ra
        m = dba/dca; m1 = dcb/dca
        K = Kf(m, m1); E = Ef(m, m1)
    fac = 4/acb(-dca).sqrt()
    J0 = fac*K; J1 = fac*(rc*K - dca*E)
    if float((J0*acb(arb(1)/4).exp_pi_i()).real) < 0: J0, J1 = -J0, -J1
    return J0, J1

# model
kap = acb(0, arb('0.3')); q = arb('0.7')
A = acb_mat([[acb('0.9', '0.2'), acb('0.3', '-0.1')], [acb('-0.2', '0.15'), acb('0.8', '0.35')]])
def Nmat(J0, J1, delta):
    a = A[0, 0] + kap*J0; b = A[0, 1] + kap*q*J1; c = A[1, 0] + kap*q*J1; d = A[1, 1] + kap*(delta/3)*q*q*J0
    D = 1/(a*d - b*c)
    return [[d*D, -b*D], [-c*D, a*D]]
def NN(J0, J1, delta):
    n = Nmat(J0, J1, delta)
    f = lambda i, j: n[0][i].conjugate()*n[0][j] + n[1][i].conjugate()*n[1][j]
    x = f(0, 1)
    return [f(0, 0).real, f(1, 1).real, x.real, x.imag]

GLN = 110
def gl_nodes(n):
    out = []
    for k in range(n):
        x, w = arb.legendre_p_root(n, k, weight=True)
        out.append((x, w))
    return out
def ts_nodes(h, tmax):
    """tanh-sinh on (0,1): returns (u, 1-u, w) with u small accurate"""
    out = []
    n = int(tmax/h)
    H = arb(1)/int(1/h)
    for k in range(-n, n+1):
        t = H*k
        s = pi/2*t.sinh()
        # x = tanh s ; u = (1+x)/2 = 1/(1+exp(-2s))
        u = 1/(1 + (-2*s).exp()); v = 1/(1 + (2*s).exp())
        w = H*pi/2*t.cosh()/(s.cosh()**2)/2
        out.append((u, v, w))
    return out
GL = None; TS = None
def integral(args):
    global GL, TS
    ctx.prec = PREC
    if GL is None:
        GL = gl_nodes(GLN); TS = ts_nodes(1/float(TSH), 5.6)
    e, sign, r = arb(args[0]), args[1], arb(args[2])
    delta = sign*e**4; e6 = e**6; tot = [arb(0)]*4
    def add(val, w):
        for i in range(4): tot[i] = tot[i] + val[i]*w
    X = r/e6
    xc = G['xc']
    def ev(kind, eta, sgn):
        J0, J1 = J01(kind, eta, sgn)
        return NN(J0/e, J1*e, delta)
    if sign > 0:
        for sgn in (1, -1):
            for u, v, w in TS:                       # inner: x = sgn*xc*(1-u), u in (0,1)
                add(ev('+in', u, sgn), w*xc)
            for u, v, w in TS:                       # outer first interval: x = xc*(1+u)
                add(ev('+out', u, sgn), w*xc)
            lo = 2*xc
            fac = 2
            while True:
                hi = lo*fac
                last = float(hi) >= float(X)
                if last: hi = X
                lu, hu = lo.log(), hi.log()
                for x, w in GL:
                    y = ((hu - lu)/2*x + (hu + lu)/2).exp()
                    add(ev('+out', y/xc - 1, sgn), w*(hu - lu)/2*y)
                if last: break
                lo = hi
    else:
        for sgn in (1, -1):
            for k in range(4):                       # [0,1]
                for x, w in GL:
                    y = (k + (1 + x)/2)/4
                    add(ev('-', y, sgn), w/8)
            lo = arb(1)
            while True:
                hi = lo*arb('1.6')
                last = float(hi) >= float(X)
                if last: hi = X
                lu, hu = lo.log(), hi.log()
                for x, w in GL:
                    y = ((hu - lu)/2*x + (hu + lu)/2).exp()
                    add(ev('-', y, sgn), w*(hu - lu)/2*y)
                if last: break
                lo = hi
    return [(t*e6/pi).mid().str(125, radius=False) for t in tot]
TSH = 130

def prediction():
    """coefficients of delta^kappa in (1/pi) S[N,N], kappa=2,3,4, from the expansion of N in (xi,tau)"""
    ctx.prec = PREC
    # J_j(1,tau), Taylor coefficients in tau: binom(-1/2,k) * int Y^(j+k) (1-Y^3+i0)^(-1/2-k) dY
    from mpmath import mp
    KM = 5; MM = 4*KM - 5
    # numerically by the elliptic formula for small complex tau
    n = 64; rad = arb('0.05'); val = []
    for i in range(n):
        tau = rad*acb(arb(2*i)/n).exp_pi_i()
        # zeros of 1 + tau Y - Y^3 near the cube roots of unity
        z = []
        for w in omega:
            y = w
            for _ in range(12): y = y - (1 + tau*y - y**3)/(tau - 3*y*y); y = acb(y.real.mid(), y.imag.mid())
            z.append(y)
        ra, rb, rc = z
        dca = rc - ra; dba = rb - ra; m = dba/dca; m1 = (rc - rb)/dca
        K = Kf(m, m1); E = Ef(m, m1); fac = 4/acb(-dca).sqrt()
        J0 = fac*K; J1 = fac*(rc*K - dca*E)
        if float((J0*acb(arb(1)/4).exp_pi_i()).real) < 0: J0, J1 = -J0, -J1
        val.append((J0, J1))
    def tay(ix): return [sum((val[i][ix]*acb(-arb(2*i*k)/n).exp_pi_i() for i in range(n)), acb(0))/n/rad**k for k in range(KM+1)]
    j0, j1 = tay(0), tay(1)
    # xi M = J0 b0 + xi a + xi^2 J1 b1; b0 = kappa(phi phi^T + tau xi^4/3 psi psi^T)
    MM = 4*KM
    zero = lambda: acb_mat(2, 2)
    L = {}
    def put(m, k, M):
        if m <= MM and k <= KM: L[m, k] = L.get((m, k), zero()) + M
    e11 = acb_mat([[1, 0], [0, 0]]); e22 = acb_mat([[0, 0], [0, 1]]); off = acb_mat([[0, 1], [1, 0]])
    for k in range(KM+1):
        put(0, k, e11*(kap*j0[k])); put(4, k+1, e22*(kap*q*q*j0[k]/3)); put(2, k, off*(kap*q*j1[k]))
    put(1, 0, A)
    # N = xi (xi M)^(-1): entries via adjugate / determinant as Laurent series.  det(xi M) = xi * (unit)
    def smul(p, qq):
        r = {}
        for (a1, b1), u in p.items():
            for (a2, b2), v in qq.items():
                if a1 + a2 <= MM and b1 + b2 <= KM: r[a1+a2, b1+b2] = r.get((a1+a2, b1+b2), acb(0)) + u*v
        return r
    ent = lambda i, j: {k: M[i, j] for k, M in L.items()}
    m11, m12, m21, m22 = ent(0, 0), ent(0, 1), ent(1, 0), ent(1, 1)
    d1, d2 = smul(m11, m22), smul(m12, m21)
    det = {k: d1.get(k, acb(0)) - d2.get(k, acb(0)) for k in set(d1) | set(d2)}
    assert all(abs(complex(det.get((0, k), 0))) < 1e-60 for k in range(KM+1))
    det1 = {(a1-1, b1): v for (a1, b1), v in det.items() if a1 >= 1}
    d0 = det1[0, 0]; h = {k: -v/d0 for k, v in det1.items() if k != (0, 0)}
    inv = {(0, 0): acb(1)}; p = {(0, 0): acb(1)}
    for _ in range(MM + KM + 1):
        p = smul(p, h)
        if not p: break
        for k, v in p.items(): inv[k] = inv.get(k, acb(0)) + v
    inv = {k: v/d0 for k, v in inv.items()}
    nn = [[smul(m22, inv), {k: -v for k, v in smul(m12, inv).items()}], [{k: -v for k, v in smul(m21, inv).items()}, smul(m11, inv)]]
    # N = sum nu_{m,k} xi^m tau^k = sum delta^k sigma^{(m-4k)/6}
    res = {}
    for kap_ in range(1, 5):
        S = [[acb(0), acb(0)], [acb(0), acb(0)]]
        for i in range(2):
            for j in range(2):
                for l in range(2):
                    for (m2, k2), v in nn[l][j].items():
                        k1 = kap_ - k2; m1 = 4*kap_ - 6 - m2
                        if k1 < 0 or m1 < 0: continue
                        u = nn[l][i].get((m1, k1))
                        if u is None: continue
                        nexp = m2 - 4*k2
                        S[i][j] = S[i][j] + (1 - acb(arb(nexp)/3).exp_pi_i())*u.conjugate()*v
        res[kap_] = [[S[i][j]/pi for j in range(2)] for i in range(2)]
    return res

if __name__ == '__main__':
    import time
    t0 = time.time()
    pr = prediction()
    print('Y coefficients (delta^1..delta^4) from (7.12):')
    for k, v in pr.items(): print(k, [[(float(x.real.mid()), float(x.imag.mid())) for x in row] for row in v])
    r = '0.001'
    powers = [0, 4] + list(range(6, 44)); logs = [12, 16, 20, 24, 28, 32, 36, 40]
    nunk = len(powers) + len(logs)
    ej = [arb('0.012')*(arb(5)**(arb(j)/(nunk-1))) for j in range(nunk)]
    ejs = [x.mid().str(110, radius=False) for x in ej]
    for sign in (1, -1):
        with Pool(8) as p: vals = p.map(integral, [(s, sign, r) for s in ejs], chunksize=1)
        ctx.prec = 4*PREC
        Mx = arb_mat([[arb(s)**k for k in powers] + [arb(s)**k*arb(s).log() for k in logs] for s in ejs])
        Vx = arb_mat([[arb(v) for v in row] for row in vals])
        sol = Mx.solve(Vx)
        ctx.prec = PREC
        i12, i16 = len(powers), len(powers)+1
        for idx, kk in ((i12, 3), (i16, 4)):
            c = [sol[idx, c].mid() for c in range(4)]
            Yk = pr[kk]; sg = sign**kk
            pred = [-6*sg*Yk[0][0].real, -6*sg*Yk[1][1].real, -6*sg*Yk[0][1].real, -6*sg*Yk[0][1].imag]
            print('sign %+d coefficient of e^%d log e' % (sign, 4*kk))
            print('   integral  :', [x.str(18, radius=False) for x in c])
            print('   prediction:', [x.mid().str(18, radius=False) for x in pred])
        print('time', time.time() - t0); sys.stdout.flush()
