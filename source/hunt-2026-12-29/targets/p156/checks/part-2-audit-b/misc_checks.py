"""Cheap tests of formulas used in Sections 4, 10, 11 (numerical evidence only).

1. Lemma 14: recursion for U_r, exact identity xi^(r) = U_r W^{-(2r-1)} and deg U_r <= (2r-1) D.
2. Lemma 5: random polynomials, covering of the small set (checked through the Cartan bound at grid points).
3. Lemma 15: random determinants, ratio |det| / (prod A_i * rho^e) stays bounded when rho -> 0.
4. Section 10.2: Weyl inequality |sum|^2 <= sum_{|h|<L} min(L, 1/(2||a tau h w||)).
5. Section 11.1, item 2: v_r vanishes on the circle, is positive outside / negative inside, 0 on y = +-ix for r = 0.
6. Section 11.1, item 3: v = u(ax+by) along the skew-shift.
"""
import random, cmath, math
import sympy as sp
import numpy as np

random.seed(1)
np.random.seed(1)

# ---------------------------------------------------------------- 1
s, w = sp.symbols('s w')
def rand_poly(D):
    return sum(random.randint(-5, 5) * s**i * w**j for i in range(D + 1) for j in range(D + 1 - i))
ok = True
for D in (2, 3):
    for _ in range(3):
        P0 = sp.expand(rand_poly(D) + 7 * w)
        if sp.degree(P0, w) < 1:
            continue
        W = sp.diff(P0, w)
        U = -sp.diff(P0, s)
        # total derivative along the branch: d/ds = d_s - (P_s/P_w) d_w ; compare with the closed recursion
        def total(F):
            return sp.diff(F, s) - sp.diff(P0, s) / W * sp.diff(F, w)
        xi_r = U / W
        for r in range(1, 5):
            assert sp.simplify(sp.together(xi_r - U / W**(2 * r - 1))) == 0
            deg = sp.Poly(sp.expand(U), s, w).total_degree() if sp.expand(U) != 0 else 0
            if deg > (2 * r - 1) * D:
                ok = False
            if r < 4:
                xi_r = sp.together(total(xi_r))
                U = sp.expand(W * (W * sp.diff(U, s) - sp.diff(P0, s) * sp.diff(U, w))
                              - (2 * r - 1) * U * (W * sp.diff(W, s) - sp.diff(P0, s) * sp.diff(W, w)))
print('1. Lemma 14 recursion and degrees:', ok)

# ---------------------------------------------------------------- 2
ok = True
for _ in range(200):
    n = random.randint(1, 12)
    K = 10 ** random.uniform(2, 6)
    rho = 1.0
    zs = [rho * random.random() ** 2 * cmath.exp(2j * math.pi * random.random()) * 10 ** random.uniform(-6, 0) for _ in range(n)]
    f = lambda z: np.prod([z - a for a in zs])
    # normalise: |f| <= e^a on the disc and |f(w1)| >= e^-a with w1 = 0
    sup = max(abs(f(rho * cmath.exp(2j * math.pi * k / 400))) for k in range(400)) * 1.05
    f0 = abs(f(0))
    c = 1 / math.sqrt(sup * f0)
    a = math.log(sup * c) + 1e-9
    if a <= 0:
        continue
    t = 2 * a + random.uniform(0.1, 10) * a
    nb = 4 * a / math.log(K)
    rad = rho * math.exp(-(t - 2 * a) * math.log(K) / (4 * a))
    # every small value inside |w| <= rho/K must be within `rad` of one zero in |w| < rho/sqrt(K)
    near = [z for z in zs if abs(z) < rho / math.sqrt(K)]
    if len(near) > nb + 1e-9:
        ok = False
    for _ in range(300):
        z = rho / K * math.sqrt(random.random()) * cmath.exp(2j * math.pi * random.random())
        if zs and random.random() < .7:
            z0 = random.choice(zs)
            z = z0 + rad * 10 ** random.uniform(-2, 1) * cmath.exp(2j * math.pi * random.random())
        if abs(z) <= rho / K and abs(c * f(z)) <= math.exp(-t):
            if not near or min(abs(z - q) for q in near) > rad * (1 + 1e-9):
                ok = False
print('2. Lemma 5 on random polynomials:', ok)

# ---------------------------------------------------------------- 3
def e_g(g, n0):
    tot, cnt, h = 0, 0, 0
    while cnt < n0:
        m = 1 if g == 1 else h + 1
        k = min(m, n0 - cnt)
        tot += k * h; cnt += k; h += 1
    return tot
import mpmath as mp
mp.mp.dps = 60
worst = {}
for g in (1, 2):
    for n0 in (3, 5, 6):
        coef = [[random.uniform(-3, 3) for _ in range(4)] for _ in range(n0)]
        funs = [lambda p, c=c: mp.sin(c[0] * p[0] + c[1] * (p[1] if g == 2 else 0)) + mp.cos(c[2] * p[0] - c[3] * (p[1] if g == 2 else 0)) for c in coef]
        rat = []
        for k in (1, 2, 3, 4):
            rho = mp.mpf(10) ** (-k)
            pts = [[rho * random.random() / 2 for _ in range(2)] for _ in range(n0)]
            d = abs(mp.det(mp.matrix([[f(p) for p in pts] for f in funs])))
            rat.append(d / rho ** e_g(g, n0))
        worst[(g, n0)] = float(max(rat))
print('3. Lemma 15, max |det|/rho^e over rho = 1e-1..1e-4:', {k: '%.2e' % v for k, v in worst.items()})

# ---------------------------------------------------------------- 4
def dist(t):
    return abs(t - round(t))
ok = True
for tau in (1, 2, -3):
    for a, b in ((1, 0), (2, -1), (-3, 5)):
        w1, w2 = math.sqrt(2) - 1, (math.sqrt(5) - 1) / 2
        for L in (50, 300, 1000):
            x, y = random.random(), random.random()
            j = np.arange(L)
            ph = a * (x + tau * j * y + j * w1 + tau * j * (j - 1) / 2 * w2) + b * (y + j * w2)
            S = abs(np.exp(2j * np.pi * ph).sum()) ** 2
            B = L + 2 * sum(min(L, 1 / (2 * dist(a * tau * h * w2))) for h in range(1, L))
            if S > B * (1 + 1e-9):
                ok = False
print('4. Weyl inequality:', ok)

# ---------------------------------------------------------------- 5
def vr(x, y, r, M=7):
    p = mp.mpf(1)
    for m in range(-M, M + 1):
        for n in range(-M, M + 1):
            p *= 1 - mp.exp(r * r - (x - m) ** 2 - (y - n) ** 2)
    return p
r = mp.mpf('0.3')
on = max(abs(vr(r * mp.cos(t), r * mp.sin(t), r)) for t in (0.1, 1.0, 2.5))
print('5. v_r on the circle: %.1e, inside %.3e, outside %.3e' % (on, vr(mp.mpf('0.1'), 0, r), vr(mp.mpf('0.5'), mp.mpf('0.1'), r)))
print('   v_0(x, ix) at x = 0.2: %.1e ; periodicity defect %.1e' % (abs(vr(mp.mpf('0.2'), mp.mpc(0, '0.2'), 0)),
      abs(vr(mp.mpf('0.23'), mp.mpf('0.41'), r) - vr(mp.mpf('1.23'), mp.mpf('0.41'), r))))
h = mp.mpf('1e-6')
H = [[(vr(h, 0, 0) - 2 * vr(0, 0, 0) + vr(-h, 0, 0)) / h**2, 0], [0, (vr(0, h, 0) - 2 * vr(0, 0, 0) + vr(0, -h, 0)) / h**2]]
print('   Hessian of v_0 at 0: diag(%.4f, %.4f)' % (H[0][0], H[1][1]))

# ---------------------------------------------------------------- 6
X0, Y0, om, aa, bb, kk = sp.symbols('X0 Y0 omega a b k')
xk = X0 + kk * Y0 + kk * (kk - 1) / 2 * om
yk = Y0 + kk * om
XX = aa * X0 + bb * Y0; YY = aa * Y0 + bb * om
print('6. formula of 11.1, item 3:', sp.expand(aa * xk + bb * yk - (XX + kk * YY + kk * (kk - 1) / 2 * aa * om)) == 0)
