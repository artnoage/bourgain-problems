"""Step B3 of the supplement: exact zeros of det(H_{Lambda'} - lambda e) near an exceptional line versus the second order formula
      L'^m = f(Y),  f = (nu' + mu' (chi_+/h_1 + chi_-/h_{-1})) / g .
High precision (mpmath).  Several potentials (m = 1, 2, 3; a_l = 1, 2), both maps, all chi, nu of all signs/sizes; x is allowed to be complex."""
from mpmath import mp, mpf, mpc, cos, sin, pi, sqrt, matrix, det, findroot, fabs, exp, log
import itertools, random
mp.dps = 60
random.seed(5)
gold = (sqrt(5) - 1) / 2


class Case:
    """v given as a dict of functions; line a x + b y = c with multiplicity m at level es"""
    def __init__(self, name, v, a, b, c, m, es):
        self.name, self.v, self.a, self.b, self.c, self.m, self.es = name, v, a, b, c, m, es


def mk():
    out = []
    out.append(Case('cos x + cos y, x+y=1/2', lambda x, y: cos(2*pi*x) + cos(2*pi*y), 1, 1, mpf(1)/2, 1, mpf(0)))
    out.append(Case('cos x + cos y, x-y=1/2', lambda x, y: cos(2*pi*x) + cos(2*pi*y), 1, -1, mpf(1)/2, 1, mpf(0)))
    # m = 2, level 1/3 : v = 1/3 + (1-cos 2pi(x+y)) (2 + cos 2 pi x)
    out.append(Case('m=2, x+y=0', lambda x, y: mpf(1)/3 + (1 - cos(2*pi*(x+y))) * (2 + cos(2*pi*x)), 1, 1, mpf(0), 2, mpf(1)/3))
    # m = 2 with a sign change of g
    out.append(Case('m=2, g changes sign', lambda x, y: (1 - cos(2*pi*(x+2*y))) * (mpf(1)/4 + cos(2*pi*x)), 1, 2, mpf(0), 2, mpf(0)))
    # m = 1, a = 2 : v = sin 2pi(2x+y) (2+cos 2 pi x + sin 2 pi y)
    out.append(Case('a=2, m=1', lambda x, y: sin(2*pi*(2*x+y)) * (2 + cos(2*pi*x) + sin(2*pi*y)), 2, 1, mpf(0), 1, mpf(0)))
    # m = 3
    out.append(Case('m=3', lambda x, y: sin(pi*(x+y))**2 * sin(2*pi*(x+y)) * (2 + cos(2*pi*x)), 1, 1, mpf(0), 3, mpf(0)))
    return out


def Tj(x, y, j, tau, o1, o2):
    return x + tau*j*y + j*o1 + mpf(tau*j*(j-1))/2*o2, y + j*o2


def gl(cs, Y):
    """g_l(Y) = lim (v - e*) / L^m on the line, by Richardson-free high precision: use complex circle mean of v/L^m"""
    r = mpf(10)**(-6); n = 24; s = mpc(0)
    X = (cs.c - cs.b*Y) / cs.a
    for t in range(n):
        L = r * exp(2j*pi*t/n)
        s += (cs.v(X + L/cs.a, Y) - cs.es) / L**cs.m
    return (s/n).real


def test(cs, tau, o1, o2, Lam, k, lam, nu, Y):
    """Lam = (l0,l1) block, resonant site k. (X,Y) = T^k(x,y).  Solve det = 0 for L (complex)."""
    lo, hi = Lam
    e = cs.es + nu
    chip, chim = int(k+1 <= hi), int(k-1 >= lo)
    P = ((cs.c - cs.b*Y)/cs.a, Y)
    h = {}
    for j in (1, -1):
        XX, YY = Tj(P[0], P[1], j, tau, o1, o2)
        h[j] = cs.v(XX, YY) - cs.es
    g = gl(cs, Y)
    rho0 = max(fabs(nu), lam**(-2)); nup = nu/rho0; mup = lam**(-2)/rho0
    f = (nup + mup*(chip/h[1] + chim/h[-1])) / g

    def D(L):
        X = P[0] + L/cs.a
        n = hi - lo + 1
        # determinant of the tridiagonal matrix (three term recursion)
        d0, d1 = mpc(1), None
        prev, cur = mpc(0), mpc(1)
        for i in range(lo, hi+1):
            XX, YY = Tj(X, Y, i-k, tau, o1, o2)
            a_i = lam*(cs.v(XX, YY) - e)
            prev, cur = cur, a_i*cur - prev
            scale = max(1, fabs(a_i))
        return cur
    # Schur form: lam (v(Z)-e) - sum G(k+-1,k+-1)
    def S(L):
        X = P[0] + L/cs.a
        val = cs.v(X, Y) - e
        # continued fractions right and left
        r = mpc(0)
        for i in range(hi, k, -1):
            XX, YY = Tj(X, Y, i-k, tau, o1, o2)
            r = 1/(lam*(cs.v(XX, YY)-e) - r)
        l = mpc(0)
        for i in range(lo, k):
            XX, YY = Tj(X, Y, i-k, tau, o1, o2)
            l = 1/(lam*(cs.v(XX, YY)-e) - l)
        return val - (r + l)/lam
    res = []
    for q in range(cs.m):
        guess = rho0**(mpf(1)/cs.m) * mpc(f)**(mpf(1)/cs.m) * exp(2j*pi*q/cs.m)
        try:
            L = findroot(S, (guess, guess*(1+mpf(10)**(-8))), solver='secant', tol=mpf(10)**(-90), maxsteps=100, verify=False)
        except Exception as ex:
            res.append(None); continue
        Lp = L / rho0**(mpf(1)/cs.m)
        res.append((fabs(Lp**cs.m - f), Lp, fabs(D(L))))
    return f, res, h, g


if __name__ == '__main__':
    maps = [('skew', 1, mpf(0), gold), ('rot', 0, gold, sqrt(2)-1), ('tau=-2', -2, mpf('0.3'), sqrt(3)-1)]
    for cs in mk():
        print('=====', cs.name, ' check v=e* on line:', mp.nstr(max(fabs(cs.v((cs.c-cs.b*Y)/cs.a, Y)-cs.es) for Y in [mpf(i)/7 for i in range(7)]), 3))
        for (mname, tau, o1, o2) in maps:
            for k, nm in ((2, '(1,1)'), (0, '(1,0)'), (4, '(0,1)')):
                worst = {}
                for lam in (mpf(10)**4, mpf(10)**6, mpf(10)**8):
                    w = 0
                    for tnu in ('0', '+1', '-1', '+7', '-7', 'big+', 'big-'):
                        nu = {'0': mpf(0), '+1': lam**-2, '-1': -lam**-2, '+7': 7*lam**-2, '-7': -7*lam**-2,
                              'big+': lam**mpf('-1.2'), 'big-': -lam**mpf('-1.2')}[tnu]
                        for Y in (mpf('0.1234'), mpf('0.377'), mpf('0.871')):
                            f, res, h, g = test(cs, tau, o1, o2, (0, 4), k, lam, nu, Y)
                            for r in res:
                                if r is None:
                                    w = max(w, mpf(10)); continue
                                w = max(w, r[0])
                    worst[lam] = w
                print('  %-7s chi=%s  max |L\'^m - f|: ' % (mname, nm), '  '.join('lam=1e%d: %s' % (int(round(float(log(l, 10)))), mp.nstr(w, 3)) for l, w in worst.items()))
