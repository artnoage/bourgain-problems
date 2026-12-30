"""Two rows of test_B4_more.py / test_B3.py that are not yet asymptotic for lambda <= 1e9 (1e8): larger lambda.
 (A) a_l=2, skew, d=2, nu=+-1/lambda: sigma_2*rho_0^(-2) must converge to a positive limit. The limit curve is f=+-1/g, which does not depend on T,
     so the limit must be the value of the model curve L' = +-1/g(Y), and the same as for the rotation.
 (B) m=3, skew, chi=(1,1),(1,0): error |L'^3 - f| of (S.11) must tend to 0.
Numerical evidence is not proof."""
from test_B4 import *
import test_B3 as B3
from mpmath import mp, mpf, mpc, cos, sin, pi, sqrt, fabs
mp.dps = 80

def sig(v, g, a, b, c, m, es, tau, o1, o2, lo, hi, k, Y0, eta, d, lam, nu):
    mon = [(i, j) for i in range(d+1) for j in range(d+1-i)]
    npt = 3*len(mon); rows = []; X0 = (c-b*Y0)/a
    for t in range(npt):
        y = Y0 + eta*cos(pi*(t+mpf(1)/2)/npt)
        L, f, rho0 = curve(v, a, b, c, m, es, tau, o1, o2, lo, hi, k, lam, nu, y, g)
        X = (c-b*y)/a + L/a
        rows.append([(y-Y0)**i*(X-X0)**j for i, j in mon])
    return smin(rows)/rho0**(mpf(d)/m)

v4 = lambda x, y: sin(2*pi*(2*x+y))*(2+cos(2*pi*x))
g4 = lambda Y: 2*pi*(2+cos(pi*Y))
Y0, eta, d = mpf('0.23'), mpf('0.05'), 2
print('(A) a_l=2, d=2, nu=+-1/lambda')
for nm, tau, o1, o2, k in (('skew', 1, mpf(0), gold, 2), ('rot ', 0, gold, sqrt(2)-1, 4)):
    for s in (1, -1):
        print('  %s nu=%+d/lambda:' % (nm, s), '  '.join('1e%d: %s' % (p, mp.nstr(sig(v4, g4, 2, 1, mpf(0), 1, mpf(0), tau, o1, o2, 0, 4, k, Y0, eta, d, mpf(10)**p, s/mpf(10)**p), 5)) for p in (5, 7, 9, 11, 13, 15)))
# size of h_{+-1} on the interval (explains the slow convergence)
for nm, tau, o1, o2 in (('skew', 1, mpf(0), gold), ('rot ', 0, gold, sqrt(2)-1)):
    for j in (1, -1):
        vals = []
        for t in range(201):
            y = Y0 - eta + 2*eta*t/200
            XX, YY = Tj(-y/2, y, j, tau, o1, o2)
            vals.append(fabs(v4(XX, YY)))
        print('  %s min |h_%+d| on the interval: %s' % (nm, j, mp.nstr(min(vals), 4)))


print("(B) m=3, skew: max over nu and over the three complex roots of |L'^3 - f|; fixed point iteration instead of the secant method, residual checked")
cs = [c for c in B3.mk() if c.name == 'm=3'][0]

def roots_fp(cs, tau, o1, o2, lo, hi, k, lam, nu, Y):
    """roots L of  v(Z)-e = (r_+ + r_-)/lam  near the line, by L <- branch of ((nu + (r_+(L)+r_-(L))/lam)/G(L))^(1/m)"""
    e = cs.es + nu; P0 = (cs.c - cs.b*Y)/cs.a
    chip, chim = int(k+1 <= hi), int(k-1 >= lo)
    h = {}
    for j in (1, -1):
        XX, YY = B3.Tj(P0, Y, j, tau, o1, o2); h[j] = cs.v(XX, YY) - cs.es
    g = B3.gl(cs, Y)
    rho0 = max(fabs(nu), lam**-2)
    f = (nu/rho0 + lam**-2/rho0*(chip/h[1] + chim/h[-1]))/g
    def rr(L):
        X = P0 + L/cs.a; r = mpc(0); l = mpc(0)
        for i in range(hi, k, -1):
            XX, YY = B3.Tj(X, Y, i-k, tau, o1, o2); r = 1/(lam*(cs.v(XX, YY)-e) - r)
        for i in range(lo, k):
            XX, YY = B3.Tj(X, Y, i-k, tau, o1, o2); l = 1/(lam*(cs.v(XX, YY)-e) - l)
        return (r+l)/lam
    out = []
    for q in range(cs.m):
        L = rho0**(mpf(1)/cs.m)*mpc(f)**(mpf(1)/cs.m)*mp.expjpi(mpf(2*q)/cs.m)
        ok = False
        for it in range(400):
            GL = (cs.v(P0 + L/cs.a, Y) - cs.es)/L**cs.m
            w = ((nu + rr(L))/GL)**(mpf(1)/cs.m)
            Ln = min((w*mp.expjpi(mpf(2*p)/cs.m) for p in range(cs.m)), key=lambda t: fabs(t-L))
            if fabs(Ln - L) < fabs(L)*mpf(10)**(-45):
                L = Ln; ok = True; break
            L = Ln
        res = fabs(cs.v(P0 + L/cs.a, Y) - e - rr(L))/rho0
        out.append((fabs((L/rho0**(mpf(1)/cs.m))**cs.m - f) if ok and res < mpf(10)**(-30) else None))
    return h, out

for Y in (mpf('0.1234'), mpf('0.377'), mpf('0.871')):
    for k, nm in ((2, '(1,1)'), (0, '(1,0)'), (4, '(0,1)')):
        line = []
        for p in (4, 6, 8, 10, 12, 14, 16):
            lam = mpf(10)**p; w = mpf(0); fail = 0
            for nu in (mpf(0), lam**-2, -lam**-2, 7*lam**-2, -7*lam**-2, lam**mpf('-1.2'), -lam**mpf('-1.2')):
                h, o = roots_fp(cs, 1, mpf(0), gold, 0, 4, k, lam, nu, Y)
                for r in o:
                    if r is None: fail += 1
                    else: w = max(w, r)
            line.append('1e%d: %s%s' % (p, mp.nstr(w, 3), '' if not fail else ' (%d not conv.)' % fail))
        print('  Y=%s h_1=%s h_-1=%s chi=%s ' % (mp.nstr(Y, 4), mp.nstr(h[1], 3), mp.nstr(h[-1], 3), nm), '  '.join(line))
