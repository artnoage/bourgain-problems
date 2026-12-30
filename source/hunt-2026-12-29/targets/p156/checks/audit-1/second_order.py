"""Bonus (Section 7, not my part): second order formula (7.6) lambda^2 (v(X)-v(zeta)) = R_chi(zeta,Y)+small,
for several potentials, one-sided and two-sided neighbours, regular and critical energies."""
import mpmath as mp
mp.mp.dps = 50
om = (mp.sqrt(5) - 1) / 2
two = 2 * mp.pi
pots = {
    'cos': (lambda x: mp.cos(two * x), mp.mpf('0.17')),
    'cos critical e=1': (lambda x: mp.cos(two * x), mp.mpf(0)),
    'cos(4 pi x)': (lambda x: mp.cos(2 * two * x), mp.mpf('0.07')),
    'sin+0.8sin2': (lambda x: mp.sin(two * x) + mp.mpf('0.8') * mp.sin(2 * two * x), mp.mpf('0.31')),
}


def det(x, y, k, lam, e, a, c, v):
    p0, p1 = mp.mpf(1), None
    for l in range(a, c + 1):
        # x is the phase at site k, Y=y_k
        j = l - k
        xl = x + j * y + mp.mpf(j * (j - 1)) / 2 * om
        d = lam * (v(xl) - e)
        p0, p1 = (p1, d * p1 - p0) if p1 is not None else (p0, d)
    return p1


for name, (v, zeta) in pots.items():
    e = v(zeta)
    for (a, k, c) in [(0, 4, 8), (0, 0, 8), (0, 8, 8)]:
        out = []
        for lam in (mp.mpf(100), mp.mpf(1000), mp.mpf(10000)):
            Y = mp.mpf('0.2345')
            fp = v(zeta + Y) - v(zeta)
            fm = v(zeta - Y + om) - v(zeta)
            R = (1 / fp if c > k else 0) + (1 / fm if a < k else 0)
            # start value from second order theory
            d1 = mp.diff(v, zeta)
            if abs(d1) > 1e-10:
                x0 = zeta + R / lam ** 2 / d1
            else:
                x0 = zeta + mp.sqrt(2 * R / mp.diff(v, zeta, 2)) / lam
            X = mp.findroot(lambda x: det(x, Y, k, lam, e, a, c, v) / lam ** (c - a + 1), (x0, x0 + mp.mpf(10) ** (-12)), tol=1e-60, maxsteps=200)
            out.append((mp.nstr(lam ** 2 * (v(X) - e), 10), mp.nstr(abs(lam ** 2 * (v(X) - e) - R), 3)))
        print("%-18s block[%d,%d], site %d: R=%s ; (value, error) for lambda=1e2,1e3,1e4: %s" % (name, a, c, k, mp.nstr(R, 10), out))
