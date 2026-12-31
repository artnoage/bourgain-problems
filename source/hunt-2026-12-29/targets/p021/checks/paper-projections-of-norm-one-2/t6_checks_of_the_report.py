"""T6: two independent checks of statements in AUDIT-PAPER-PROJECTIONS-OF-NORM-ONE-2.md (floating point with 60 digits; evidence, not proof).

(A) L(v + 28|y|; a) >= |y| R^4 |alpha|^2/|z|^6 + |a'|^2/(4|y|)  at random points z, a in C^d, d = 2..5.
    The Levi form is computed from the definition (a quarter of the Laplacian on complex lines) by central differences,
    so this does not use the matrices v_11, v_12, v_22, v_33.
(B) half-strip x > 0, 0 < y < 1, F_1 = (z/(z+1))^3 exp(iz^2), F_2 = (z/(z+1))^3 exp(-i(z-i)^2):
    |F_1| + |F_2| <= 1 on the three sides, on a grid.
"""
import random
from mpmath import mp, mpf, mpc, sqrt, exp

mp.dps = 60
random.seed(20261231)


def v_plus(z, c):
    x = [t.real for t in z]
    y = [t.imag for t in z]
    xx = sum(t*t for t in x)
    yy = sum(t*t for t in y)
    xy = sum(s*t for s, t in zip(x, y))
    ay = sqrt(yy)
    return -(xx*yy - xy*xy)/(ay*(xx+yy)) + c*ay


def levi(z, a, c, h=mpf(10)**(-15)):
    f = lambda lam: v_plus([p + lam*q for p, q in zip(z, a)], c)
    return (f(mpc(h, 0)) + f(mpc(-h, 0)) + f(mpc(0, h)) + f(mpc(0, -h)) - 4*f(mpc(0, 0)))/(4*h*h)


def gauss(scale=1):
    return mpf(random.gauss(0, 1))*scale


worst, worst25 = None, None
for trial in range(4000):
    d = random.choice([2, 3, 4, 5])
    sy = mpf(10)**random.uniform(-2, 2)                  # |y| small or large in comparison with |x|
    z = [mpc(gauss(), gauss(sy)) for _ in range(d)]
    sa = mpf(10)**random.uniform(-3, 3)                  # alpha small or large in comparison with a'
    y = [t.imag for t in z]
    ay = sqrt(sum(t*t for t in y))
    n = [t/ay for t in y]
    a = [mpc(gauss(), gauss()) for _ in range(d)]
    al = sum(p*q for p, q in zip(a, n))
    ap = [p - al*q for p, q in zip(a, n)]
    al = al*sa
    a = [p + al*q for p, q in zip(ap, n)]
    x = [t.real for t in z]
    t0 = sum(p*q for p, q in zip(x, n))
    R2 = sum((p - t0*q)**2 for p, q in zip(x, n))
    r2 = sum(abs(p)**2 for p in z)
    app = sum(abs(p)**2 for p in ap)
    rhs = ay*R2**2*abs(al)**2/r2**3 + app/(4*ay)
    ratio = levi(z, a, 28)/rhs
    if worst is None or ratio < worst:
        worst = ratio
print('(A) 4000 random points: min of L(v + 28|y|; a) / right side = %s  (the claim is >= 1)' % mp.nstr(worst, 8))

F1 = lambda z: (z/(z+1))**3*exp(1j*z*z)
F2 = lambda z: (z/(z+1))**3*exp(-1j*(z-1j)**2)
mp.dps = 20
m = [mpf(0)]*3
for k in range(1, 20001):
    x = mpf(k)/400                                      # 0 < x <= 50
    m[0] = max(m[0], abs(F1(mpc(x, 0))) + abs(F2(mpc(x, 0))))
    m[1] = max(m[1], abs(F1(mpc(x, 1))) + abs(F2(mpc(x, 1))))
    yy = mpf(k)/20000
    m[2] = max(m[2], abs(F1(mpc(0, yy))) + abs(F2(mpc(0, yy))))
print('(B) max of |F_1| + |F_2| on the grid: lower side %s, upper side %s, left side %s' % tuple(mp.nstr(t, 8) for t in m))
