"""End-to-end test of Case B (B3+B4): on the exact resonance curve y -> x(y) of a short block near an exceptional line compute
      sigma_d(lambda) = min over polynomials Q, deg Q <= d, max coefficient (centred at z_0) = 1, of max over y in I of |Q(y,x(y))|
(up to constants: smallest singular value of the matrix of centred monomials).  The proof says: Q can not be smaller than
c * rho_0^{d/m} * (non-degeneracy of f); so sigma_d * rho_0^{-d/m} should be bounded below, uniformly in lambda and nu.
Also: the same number for the model curve L'^m = f(Y) (lambda = infinity)."""
from mpmath import mp, mpf, mpc, cos, sin, pi, sqrt, matrix, exp, fabs, log, svd_r, svd_c, findroot
import sys
mp.dps = 80
gold = (sqrt(5)-1)/2


def Tj(x, y, j, tau, o1, o2):
    return x + tau*j*y + j*o1 + mpf(tau*j*(j-1))/2*o2, y + j*o2


def curve(v, a, b, c, m, es, tau, o1, o2, lo, hi, k, lam, nu, Y, g, branch=0):
    e = es + nu
    P = ((c - b*Y)/a, Y)
    h = {}
    for j in (1, -1):
        XX, YY = Tj(P[0], P[1], j, tau, o1, o2)
        h[j] = v(XX, YY) - es
    chip, chim = int(k+1 <= hi), int(k-1 >= lo)
    rho0 = max(fabs(nu), lam**(-2)); nup = nu/rho0; mup = lam**(-2)/rho0
    f = (nup + mup*(chip/h[1] + chim/h[-1]))/g(Y)

    def S(L):
        X = P[0] + L/a
        r = mpc(0)
        for i in range(hi, k, -1):
            XX, YY = Tj(X, Y, i-k, tau, o1, o2)
            r = 1/(lam*(v(XX, YY)-e) - r)
        l = mpc(0)
        for i in range(lo, k):
            XX, YY = Tj(X, Y, i-k, tau, o1, o2)
            l = 1/(lam*(v(XX, YY)-e) - l)
        return v(X, Y) - e - (r+l)/lam
    guess = rho0**(mpf(1)/m)*mpc(f)**(mpf(1)/m)*exp(2j*pi*branch/m)
    if fabs(guess) < lam**(-3):
        guess = mpc(lam**(-4))
    L = findroot(S, (guess, guess*(1+mpf(10)**(-10))), solver='secant', tol=mpf(10)**(-140), maxsteps=200, verify=False)
    return L, f, rho0


def smin(rows):
    A = matrix(len(rows), len(rows[0]))
    for i, r in enumerate(rows):
        for j, t in enumerate(r):
            A[i, j] = t
    s = svd_c(A, compute_uv=False)
    return min(fabs(s[i]) for i in range(len(s))) / sqrt(len(rows))


def run(name, v, g, a, b, c, m, es, tau, o1, o2, lo, hi, k, Y0, eta, dmax=3):
    print('---', name, 'k =', k)
    for d in range(1, dmax+1):
        mon = [(i, j) for i in range(d+1) for j in range(d+1-i)]
        npt = 3*len(mon)
        for nutype in ('0', '1', '-1', 'big', '-big'):
            out = []
            for lam in (mpf(10)**5, mpf(10)**7, mpf(10)**9):
                nu = {'0': mpf(0), '1': lam**-2, '-1': -lam**-2, 'big': lam**mpf('-1'), '-big': -lam**mpf('-1')}[nutype]
                rows, rowsm = [], []
                # centre: real point at distance < lambda^{-3c0} of the curve: take the point of the line itself
                X0 = (c - b*Y0)/a
                for t in range(npt):
                    y = Y0 + eta*cos(pi*(t+mpf(1)/2)/npt)
                    L, f, rho0 = curve(v, a, b, c, m, es, tau, o1, o2, lo, hi, k, lam, nu, y, g)
                    X = (c - b*y)/a + L/a
                    rows.append([(y-Y0)**i*(X-X0)**j for i, j in mon])
                    rowsm.append([(y-Y0)**i*(L/rho0**(mpf(1)/m))**j for i, j in mon])
                s = smin(rows); sm = smin(rowsm)
                out.append((mp.nstr(s/rho0**(mpf(d)/m), 3), mp.nstr(sm, 3)))
            print('   d=%d nu:%-4s  sigma*rho0^(-d/m) [rescaled curve]: ' % (d, nutype), '  '.join('%s [%s]' % o for o in out))


if __name__ == '__main__':
    v1 = lambda x, y: cos(2*pi*x) + cos(2*pi*y)
    # a=1: line x+y=1/2: g = -2 pi sin 2 pi x = -2 pi sin(2 pi y) on l+ ; on l-: x = 1/2 + y: g = 2 pi sin 2 pi y
    run('cos+cos, skew, x+y=1/2', v1, lambda Y: -2*pi*sin(2*pi*Y), 1, 1, mpf(1)/2, 1, mpf(0), 1, mpf(0), gold, 0, 4, 2, mpf('0.2'), mpf('0.05'))
    run('cos+cos, rot,  x-y=1/2, end of block', v1, lambda Y: 2*pi*sin(2*pi*Y), 1, -1, mpf(1)/2, 1, mpf(0), 0, gold, sqrt(2)-1, 0, 4, 0, mpf('0.2'), mpf('0.05'))
    v2 = lambda x, y: (1 - cos(2*pi*(x+y)))*(2 + cos(2*pi*x))
    run('m=2: (1-cos(x+y))(2+cos x), rot', v2, lambda Y: 2*pi**2*(2 + cos(2*pi*Y)), 1, 1, mpf(0), 2, mpf(0), 0, gold, sqrt(2)-1, 0, 4, 2, mpf('0.2'), mpf('0.05'), 2)
