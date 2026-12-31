"""Direct test of the normalisations of Section 2 from the potential itself (evidence, not proof).
One gap at the index n: u(x) = l0 + a + b - 2 nu(x), nu'^2 = -4 (nu-l0)(nu-a)(nu-b), a <= nu <= b.
The edges l0, a, b come from the constraints of own_theorem1.py (period 1/n, mean 0).
From u alone (trapezoidal rule; fourth order Magnus integrator): int u, int u^2, H = int (u_x^2/2 + u^3),
the discriminant Delta of -y'' + u y = l y.  Compared with the coefficients of kappa: P = (1/2) int u^2 = 4 c_2/3,
H = 16 c_3/5, P = 2 pi n I_n with I_n = (2/pi) int y, and kappa = l^(1/2) - (P/4) l^(-3/2) - (H/16) l^(-5/2) + O(l^(-7/2))."""
from mpmath import mp, mpf, pi, sqrt, ellipfun, ellipk, matrix, acos, diff, fsum
import own_theorem1 as o

mp.dps = 30
n, g = 2, mpf(17)
e = o.solve_edges([n], [g])
C, I, H, P, c = o.data(e, [n])
l0, a, b = e
m, k = (b - a) / (b - l0), sqrt(b - l0)
sn = ellipfun('sn')
nu = lambda x: b - (b - a) * sn(k * x, m=m) ** 2
u = lambda x: l0 + a + b - 2 * nu(x)
print("n * (period of u)            :", mp.nstr(2 * ellipk(m) / k * n, 20))
K = 160
xs = [mpf(j) / K for j in range(K)]
us, ux = [u(x) for x in xs], [diff(u, x) for x in xs]
print("residual of the ODE for nu   :", mp.nstr(max(abs(diff(nu, x) ** 2 + 4 * (nu(x) - l0) * (nu(x) - a) * (nu(x) - b)) for x in xs[:20]), 5))
print("int u                        :", mp.nstr(fsum(us) / K, 5))
print("(1/2) int u^2, 4c_2/3, 2 pi n I_n :", mp.nstr(fsum(v * v for v in us) / K / 2, 20), mp.nstr(P, 20), mp.nstr(2 * pi * n * I[0], 20))
print("int(u_x^2/2+u^3), 16c_3/5    :", mp.nstr(fsum(v * v / 2 + w ** 3 for v, w in zip(ux, us)) / K, 20), mp.nstr(H, 20))

mp.dps = 20


def discriminant(l, S=1200):
    h, A, one = mpf(1) / S, mp.eye(2), mp.eye(2)
    s3 = sqrt(mpf(3)) / 6
    for j in range(S):
        q1 = u((j + mpf(1) / 2 - s3) * h) - l
        q2 = u((j + mpf(1) / 2 + s3) * h) - l
        s, d = (q1 + q2) / 2, sqrt(mpf(3)) / 12 * h * h * (q1 - q2)
        w = sqrt(-(d * d + h * h * s))
        A = (mp.cos(w) * one + mp.sin(w) / w * matrix([[d, h], [h * s, -d]])) * A
    return mp.re(A[0, 0] + A[1, 1])


for l in (l0, a, b):
    print("Delta at an edge             :", mp.nstr(discriminant(l), 12))
for l in (mpf(150), mpf(260)):
    ex = sqrt(l) - P / 4 * l ** mpf('-1.5') - H / 16 * l ** mpf('-2.5')
    base, j = acos(discriminant(l) / 2), int(mp.nint(ex / (2 * pi)))
    kap = min((2 * pi * j + s * base for s in (1, -1)), key=lambda z: abs(z - ex))
    print("l =", mp.nstr(l, 5), " l^(7/2) (kappa - expansion up to l^(-5/2)) =", mp.nstr((kap - ex) * l ** mpf('3.5'), 6),
          "  size of the term with H:", mp.nstr(H / 16 * l ** mpf('-2.5') * l ** mpf('3.5'), 6))
