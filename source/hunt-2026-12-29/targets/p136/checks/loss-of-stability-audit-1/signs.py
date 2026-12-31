"""Own check of (3.7), (4.1), (4.2), (4.3), of the formula for X, of the extension to independent w,
and of the identity in (H3), all from the definition of F only.  40 digits, derivatives by central
differences with step 1e-12 (error about 1e-24 relative)."""
from mpmath import mp, mpf, mpc, exp, sqrt, pi, conj, im, re, rand, quad, fabs, log
mp.dps = 50

def rnd(a=-1, b=1): return a + (b - a) * rand()

def test(seed):
    mp.dps = 50
    import random; random.seed(seed)
    m = 4; G = list(range(5, 5 + m)); d = 3; D = 2 * d; M = 3
    s = mpf('0.7'); R = mpf('1.3'); r = R / 4
    lam1 = rnd(); a = {n: rnd(0.1, 1) for n in [1] + G}; lam = {n: rnd(3, 6) for n in G}
    P = mpf('0.37'); eps = mpf('0.21')
    c = [{n: mpc(rnd(), rnd()) * r for n in G} for _ in range(M)]; th = [rnd(-3, 3) for _ in range(M)]
    idx = [1] + G

    def Fext(z, w):
        # definition (3.7) with conj(z_n) -> w_n; |q|^D = q^d * qt^d
        tot = mpc(0)
        for i in range(M):
            q = sum(n**s * z[n] * conj(c[i][n]) for n in G) / r**2
            qt = sum(n**s * w[n] * c[i][n] for n in G) / r**2
            S = (exp(1j * th[i]) * z[1] - exp(-1j * th[i]) * w[1]) / 2j
            tot += q**d * qt**d * S
        return P * tot

    def Freal(z):
        tot = mpf(0)
        for i in range(M):
            q = sum(n**s * z[n] * conj(c[i][n]) for n in G) / r**2
            tot += abs(q)**D * im(exp(1j * th[i]) * z[1])
        return P * tot

    z = {n: mpc(rnd(), rnd()) for n in idx}
    w = {n: conj(z[n]) for n in idx}
    err = {}
    err['F ext = F real'] = abs(Fext(z, w) - Freal(z))
    h = mpf(10)**(-15)
    # X_n = -i dF/d conj(z_n), Wirtinger derivative from real partial derivatives of the REAL function
    X = {}
    for n in idx:
        def f(dx, dy):
            zz = dict(z); zz[n] = z[n] + mpc(dx, dy); return Freal(zz)
        dxF = (f(h, 0) - f(-h, 0)) / (2 * h); dyF = (f(0, h) - f(0, -h)) / (2 * h)
        X[n] = -1j * (dxF + 1j * dyF) / 2
    # the same from the extension
    for n in idx:
        wp = dict(w); wp[n] += h; wm = dict(w); wm[n] -= h
        Xw = -1j * (Fext(z, wp) - Fext(z, wm)) / (2 * h)
        err['X from ext %d' % n] = abs(Xw - X[n])
    # formulas of the text
    y = z[1]; u = {n: n**s * z[n] for n in G}
    q = [sum(u[n] * conj(c[i][n]) for n in G) / r**2 for i in range(M)]
    k0 = eps * P / 2 * sum(abs(q[i])**D * exp(-1j * th[i]) for i in range(M))
    err['k0'] = abs(k0 - eps * X[1])
    k = {}
    for n in G:
        k[n] = -1j * (eps * P * D * n**(2 * s) / (2 * r**2)) * sum(abs(q[i])**(D - 2) * q[i] * im(exp(1j * th[i]) * y) * c[i][n] for i in range(M))
        err['k_%d' % n] = abs(k[n] - eps * n**s * X[n])
    # (4.3): time derivatives of rho, alpha, J, phi along (1)
    dz = {n: -1j * ((lam1 if n == 1 else lam[n]) + a[n] * abs(z[n])**2) * z[n] + eps * X[n] for n in idx}
    rho = abs(y); alpha = -mp.arg(y)
    err['rho'] = abs(re(conj(y) * dz[1]) / rho - re(exp(1j * alpha) * k0))
    err['rho2'] = abs(re(exp(1j * alpha) * k0) - eps * P / 2 * sum(abs(q[i])**D * mp.cos(alpha - th[i]) for i in range(M)))
    err['alpha'] = abs(-im(dz[1] / y) - (lam1 + a[1] * rho**2 - im(k0 / y)))
    err['Im'] = abs(im(exp(1j * th[0]) * y) - rho * mp.sin(th[0] - alpha))
    sig2 = mpf('0.123')
    for n in G:
        du = n**s * dz[n]; J = abs(u[n])**2
        nu = lam[n] + a[n] * mpf(n)**(-2 * s) * sig2     # (3.5)
        err['J_%d' % n] = abs(2 * re(conj(u[n]) * du) - 2 * re(conj(u[n]) * k[n]))
        # phase of u_n is -(nu t + phi): phi' = -Im(u'/u) - nu
        err['phi_%d' % n] = abs(-im(du / u[n]) - nu - (a[n] * mpf(n)**(-2 * s) * (J - sig2) - im(k[n] / u[n])))
    # identity of (H3)
    xi = {n: rnd(-2, 2) for n in idx}
    def Rot(t): return {n: exp(-1j * t * xi[n]) * z[n] for n in idx}
    def Xf(zz):
        yy = zz[1]; uu = {n: n**s * zz[n] for n in G}
        qq = [sum(uu[n] * conj(c[i][n]) for n in G) / r**2 for i in range(M)]
        XX = {1: P / 2 * sum(abs(qq[i])**D * exp(-1j * th[i]) for i in range(M))}
        for n in G:
            XX[n] = -1j * P * d * n**s / r**2 * sum(abs(qq[i])**(D - 2) * qq[i] * im(exp(1j * th[i]) * yy) * c[i][n] for i in range(M))
        return XX
    def integrand(t):
        zz = Rot(t); XX = Xf(zz)
        return sum(xi[n] * 2 * re(conj(zz[n]) * XX[n]) for n in idx)
    mp.dps = 30
    val = quad(integrand, [mpf(j) / 8 for j in range(9)])
    err['(H3) identity'] = abs(Freal(Rot(1)) - Freal(z) + val)
    return err, [q, k0]

for seed in range(3):
    err, _ = test(seed)
    print("seed", seed, "largest error:", mp.nstr(max(err.values()), 3), " at ", max(err, key=lambda x: err[x]),
          "| (H3):", mp.nstr(err['(H3) identity'], 3))
