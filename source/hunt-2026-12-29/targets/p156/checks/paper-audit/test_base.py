"""Test of (8.6)-(8.8): lambda^2 (v(X)-v(zeta)) = R_chi(zeta,Y) + small, by exact root finding (mpmath, 60 digits)."""
from mpmath import mp, mpf, mpc, cos, sin, pi, matrix, det, findroot, sqrt, acos
mp.dps = 80
om = (sqrt(5)-1)/2
def v(x): return cos(2*pi*x)+mpf(3)/10*sin(4*pi*x)
def xk(x, y, k): return x+k*y+mpf(k*(k-1))/2*om
def D(x, y, lam, mu, Lam):
    # determinant of the Jacobi matrix by recursion
    p0, p1 = mpf(1), lam*(v(xk(x, y, Lam[0]))-mu)
    for k in Lam[1:]:
        p0, p1 = p1, lam*(v(xk(x, y, k))-mu)*p1-p0
    return p1
def fp(z, Y): return v(z+Y)-v(z)
def fm(z, Y): return v(z+om-Y)-v(z)

def run(mu, zeta0, Lam, k, y, lam):
    # zero zeta of v-mu near zeta0
    zeta = findroot(lambda t: v(t)-mu, zeta0)
    Y = y+k*om
    chi = (1 if k+1 in Lam else 0, 1 if k-1 in Lam else 0)
    R = (chi[0]/fp(zeta, Y) if chi[0] else 0)+(chi[1]/fm(zeta, Y) if chi[1] else 0)
    # start of root search: solve v(X)-mu = R/lam^2
    X0 = findroot(lambda t: v(t)-mu-R/lam**2, zeta+R/lam**2/mpf(6))
    x0 = X0-k*y-mpf(k*(k-1))/2*om
    x = findroot(lambda t: D(t, y, lam, mu, Lam), (x0, x0+mpf(10)**(-20)), solver='secant', tol=mpf(10)**(-60), maxsteps=200, verify=False)
    X = xk(x, y, k)
    return lam**2*(v(X)-v(zeta)), R, chi, zeta
Lam = list(range(0, 7))
print("regular energy, mu=0.3")
for k in (0, 3, 6):
    for lam in (mpf(10)**3, mpf(10)**5, mpf(10)**7):
        a, R, chi, z = run(mpf('0.3'), mpf('0.21'), Lam, k, mpf('0.137'), lam)
        print("k=%d chi=%s lam=1e%d  lam^2(v(X)-v(zeta))=%s  R=%s  diff*lam^2=%s" % (k, chi, int(mp.log10(lam)+mpf('0.5')), mp.nstr(a, 12), mp.nstr(R, 12), mp.nstr((a-R)*lam**2, 6)))
# critical energy: v'(x_c)=0
xc = findroot(lambda t: mp.diff(v, t), mpf('0.08')); mc = v(xc)
print("critical point", mp.nstr(xc, 10), "critical value", mp.nstr(mc, 10))
for lam in (mpf(10)**3, mpf(10)**5, mpf(10)**7):
    for s in (0, 1, -1):
        mu = mc+s*lam**(-2)
        Y = mpf('0.137')+3*om
        # solve for x near x_c directly
        R = 1/(v(xc+Y)-mu)+1/(v(xc+om-Y)-mu)
        c2 = mp.diff(v, xc, 2)/2
        d = sqrt(mpc((mu-mc+R/lam**2)/c2))
        x0 = xc+d-3*mpf('0.137')-3*om
        x = findroot(lambda t: D(t, mpf('0.137'), lam, mu, Lam), (x0, x0*(1+mpf(10)**(-25))), solver='secant', tol=mpf(10)**(-60), maxsteps=300, verify=False)
        X = xk(x, mpf('0.137'), 3)
        print("lam=1e%d, mu=mu_c%+d/lam^2: X-x_c=%s, lam^2(v(X)-mu)=%s, R at x_c=%s" % (int(mp.log10(lam)+mpf('0.5')), s, mp.nstr(X-xc, 6), mp.nstr(lam**2*(v(X)-mu), 10), mp.nstr(R, 10)))
