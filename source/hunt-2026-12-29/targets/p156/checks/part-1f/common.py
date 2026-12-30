"""Four potentials with omega in F_v (exceptional point x_*), used by all tests.
 V1: sin2pix+(4/5)sin4pix,           cos2pix_*=-5/8, x_* regular  (M_*=1), c_*=0
 V2: sin2pix (cos2pix-1/3)^2,        cos2pix_*= 1/3, x_* critical (M_*=2), c_*=0
 V3: u/(1+u/2), u=V2,                same x_*,       x_* critical (M_*=2), c_*=1
 V4: sin2pix (cos2pix-1/3)^3,        cos2pix_*= 1/3, x_* critical (M_*=3), c_*=0
omega=-2x_* in all cases (v odd up to a Moebius map: v(-x)=M(v(x)), s=2x_*+omega=0)."""
from mpmath import mp, mpf, mpc, sin, cos, pi, acos, diff, sqrt, log10, nstr, matrix
mp.dps = 50
S = lambda t: sin(2 * pi * t); C = lambda t: cos(2 * pi * t)
u2 = lambda x: S(x) * (C(x) - mpf(1) / 3) ** 2
POT = {'V1': (lambda x: S(x) + mpf(4) / 5 * S(2 * x), acos(mpf(-5) / 8) / (2 * pi), 1, mpf(0)),
       'V2': (u2, acos(mpf(1) / 3) / (2 * pi), 2, mpf(0)),
       'V3': (lambda x: u2(x) / (1 + u2(x) / 2), acos(mpf(1) / 3) / (2 * pi), 2, mpf(1)),
       'V4': (lambda x: S(x) * (C(x) - mpf(1) / 3) ** 3, acos(mpf(1) / 3) / (2 * pi), 3, mpf(0))}
def setup(name):
    v, xs, Mp, cst = POT[name]; om = -2 * xs; es = v(xs)
    f = lambda Y: v(xs + Y) - es; g = lambda Y: v(xs - Y + om) - es; f2 = lambda Y: v(xs + 2 * Y + om) - es; g2 = lambda Y: v(xs - 2 * Y + 3 * om) - es
    return v, xs, om, es, Mp, cst, f, g, f2, g2
def R(v, om, X, e, mu, Y, kap):
    p1, p2, q1, q2 = v(X + Y) - e, v(X + 2 * Y + om) - e, v(X - Y + om) - e, v(X - 2 * Y + 3 * om) - e
    return 1 / (p1 - kap[0] * mu / p2) + 1 / (q1 - kap[1] * mu / q2)
