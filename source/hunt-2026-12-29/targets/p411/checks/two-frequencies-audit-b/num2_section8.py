"""Section 8: freezing identity and zero count of the discriminant for very small N (floating point / exact rational)."""
import numpy as np, sympy as sp, itertools
rng = np.random.default_rng(8)

# 1. freezing: potential of H(s) at frequency w0+(s/WW)e_i against frozen operator at phase theta+s tau e_i
lam1, lam2 = 1.7, 1.3
v1 = lambda x: 2 * lam1 * np.cos(2 * np.pi * x) + .3 * np.sin(4 * np.pi * x)
v2 = lambda x: 2 * lam2 * np.cos(2 * np.pi * x)
W = lambda x, y: .05 * np.cos(2 * np.pi * (x + 2 * y))
Lip = 2 * np.pi * (2 * lam1 + .6 + 2 * lam2 + .05 * 3)
mx = 0
for trial in range(2000):
    WW = 10 ** rng.uniform(2, 6); M = int(rng.integers(2, 12)); w = rng.random(2); th = rng.random(2)
    x = np.array([int(rng.integers(-int(4 * WW), int(4 * WW))), int(rng.integers(-int(4 * WW), int(4 * WW)))])
    if max(abs(x)) < WW / 4: continue
    i = 0 if abs(x[0]) >= abs(x[1]) else 1; tau = x[i] / WW; s = rng.uniform(-1, 1)
    n = x + rng.integers(-2 * M, 2 * M + 1, 2)
    wt = w.copy(); wt[i] += s / WW; tf = th.copy(); tf[i] += s * tau
    a = th + n * wt; b = tf + n * w
    d = abs(v1(a[0]) + v2(a[1]) + W(*a) - v1(b[0]) - v2(b[1]) - W(*b))
    mx = max(mx, d / (Lip * 2 * M / WW))
print("freezing: max |V(H(s))-V(H^fr(s))| / (Lip*2M/WW) =", round(mx, 4), "(must be <= 1)")

# 2. number of zeros of disc(z), N = 1 : exact computation; H on Q_1(0), 9 x 9, frequency w1 -> z, second phase numerical rational
z, E = sp.symbols('z E')
def zero_count(l1, l2, U, c2, th1sym):
    pts = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    H = sp.zeros(9, 9)
    for p, (a, b) in enumerate(pts):
        # v1 = 2 l1 cos(2 pi(th1+a w1)) with e^{2 pi i th1} = th1sym (rational point on the circle), z = e^{2 pi i w1}
        H[p, p] = l1 * (th1sym * z ** a + z ** (-a) / th1sym) + c2[b] * l2 + U.get((a, b), 0)
        for q, (c, d) in enumerate(pts):
            if abs(a - c) + abs(b - d) == 1: H[p, q] = 1
    P = sp.together(sp.expand((E * sp.eye(9) - H).det(method='berkowitz')))
    num, den = sp.fraction(P)
    poly = sp.Poly(sp.expand(num), E, z)
    fac = [f for f, m in sp.factor_list(poly.as_expr(), E, z)[1] if sp.degree(f, E) > 0]
    red = sp.prod(fac); d0 = sp.degree(red, E)
    disc = sp.factor_list(sp.discriminant(sp.expand(red), E), z)[1]
    nz = sum(sp.degree(f, z) for f, m in disc if f != z)
    lead = sp.LC(sp.Poly(red, E), E)
    return len(fac), d0, nz, sp.factor(lead)
R = sp.Rational
print("N=1 (bound of the text: 2N^3(2N+1)^4 = 162):")
print("  U = 0       : factors, d0, distinct nonzero zeros of disc:", zero_count(R(3, 2), R(5, 4), {}, {-1: R(1, 3), 0: R(-7, 5), 1: R(2, 7)}, sp.Integer(1)))
print("  U = 1/10 at (0,0):", zero_count(R(3, 2), R(5, 4), {(0, 0): R(1, 10)}, {-1: R(1, 3), 0: R(-7, 5), 1: R(2, 7)}, sp.Integer(1)))
print("  U on diagonal    :", zero_count(R(3, 2), R(5, 4), {(k, k): R(1, 10) for k in (-1, 0, 1)}, {-1: R(1, 3), 0: R(-7, 5), 1: R(2, 7)}, sp.Integer(1)))
