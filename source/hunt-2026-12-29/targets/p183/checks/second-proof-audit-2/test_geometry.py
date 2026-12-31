"""High precision attempts to break the deterministic inequalities of Sections 1, 8, 10.
Not a proof; a search for counterexamples / wrong constants."""
import random, math
from mpmath import mp, mpf, matrix, cos, sin, sqrt, log, exp, pi, atan2, floor, cot

mp.dps = 60
random.seed(1)


def rot(a):
    return matrix([[cos(a), -sin(a)], [sin(a), cos(a)]])


def KAK(a, logn, b):
    """rot(a) diag(e^{logn}, e^{-logn}) rot(b)"""
    return rot(a) * matrix([[exp(logn), 0], [0, exp(-logn)]]) * rot(b)


def vec(t):
    return matrix([cos(t), sin(t)])


def norm(v):
    return sqrt(v[0] ** 2 + v[1] ** 2)


def act(g, t):
    v = g * vec(t)
    return atan2(v[1], v[0]) % pi


def dist(a, b):
    r = (a - b) % pi
    return min(r, pi - r)


def opnorm(g):
    hs = sum(g[i, j] ** 2 for i in range(2) for j in range(2))
    dt = g[0, 0] * g[1, 1] - g[0, 1] * g[1, 0]
    return sqrt((hs + sqrt(hs ** 2 - 4 * dt ** 2)) / 2)


def x_of(g):
    """direction contracted by g (minimal |g x|)"""
    a = g.T * g
    # eigenvector for smallest eigenvalue of symmetric 2x2: angle
    phi = atan2(2 * a[0, 1], a[0, 0] - a[1, 1]) / 2  # largest
    return (phi + pi / 2) % pi


def Y_of(g):
    return act(g, x_of(g) + pi / 2)


def inv(g):
    return matrix([[g[1, 1], -g[0, 1]], [-g[1, 0], g[0, 0]]])


# ---------- Section 1 -------------
print("Section 1: (1.1), (1.2), x_g = Y(g^-1), Lemma 1.2")
worst = 0
for _ in range(200):
    g = KAK(random.uniform(0, 3.14), mpf(random.uniform(0.01, 20)), random.uniform(0, 3.14))
    x, y = mpf(random.uniform(0, 3.14)), mpf(random.uniform(0, 3.14))
    gp = lambda t: 1 / norm(g * vec(t)) ** 2
    e1 = abs(gp(x) * gp(y) * sin(x - y) ** 2 - sin(act(g, x) - act(g, y)) ** 2)
    n = opnorm(g)
    e2 = abs(norm(g * vec(x)) ** 2 - (n ** 2 * sin(x - x_of(g)) ** 2 + n ** -2 * cos(x - x_of(g)) ** 2)) / n ** 2
    e3 = dist(x_of(g), Y_of(inv(g)))
    ok = abs(sin(act(g, x) - Y_of(g))) <= 1 / (n ** 2 * abs(sin(x - x_of(g)))) * (1 + mpf(10) ** -30)
    worst = max(worst, e1, e2, e3)
    assert ok
print("  max error", mp.nstr(worst, 5))

J = matrix([[0, 1], [1, 0]])
for _ in range(50):
    E, lam = mpf(random.uniform(-2.2, 2.2)), mpf(random.uniform(0.001, 0.5))
    Ap = matrix([[E - lam, -1], [1, 0]])
    Am = matrix([[E + lam, -1], [1, 0]])
    U = Am * inv(Ap)
    L = inv(Am) * Ap
    assert abs(U[0, 1] - 2 * lam) + abs(U[1, 0]) + abs(L[1, 0] - 2 * lam) + abs(L[0, 1]) < mpf(10) ** -40
    d = inv(Ap) - J * Ap * J
    assert sum(abs(d[i, j]) for i in range(2) for j in range(2)) < mpf(10) ** -40
print("  (1.5) and A^-1 = JAJ ok")

# ---------- Section 1: q_w -------------
worst = 0
for _ in range(200):
    al, be, ga = [mpf(random.gauss(0, 1)) for _ in range(3)]
    w = matrix([[al, be], [ga, -al]])
    hs = sqrt(2 * al ** 2 + be ** 2 + ga ** 2)
    q = lambda z: z[0] * (w * z)[1] - z[1] * (w * z)[0]
    th = mpf(random.uniform(0, 3.14))
    rhs = (ga - be) / 2 + (ga + be) / 2 * cos(2 * th) - al * sin(2 * th)
    worst = max(worst, abs(q(vec(th)) - rhs))
    a0 = (ga - be) / 2
    a1 = sqrt(((ga + be) / 2) ** 2 + al ** 2)
    worst = max(worst, abs(a0 ** 2 + a1 ** 2 - hs ** 2 / 2))
    g = KAK(random.uniform(0, 3.14), mpf(random.uniform(0.01, 3)), random.uniform(0, 3.14))
    gw = inv(g) * w * g
    qg = lambda z: z[0] * (gw * z)[1] - z[1] * (gw * z)[0]
    worst = max(worst, abs(q(g * vec(th)) - qg(vec(th))))
print("  (1.3), q_w(g z) = q_{g^-1 w g}(z): max error", mp.nstr(worst, 5))

# ---------- Section 8: (8.2) -------------
print("Section 8: (8.2) under (g1),(g2),(g3) at the borderline")
mp.dps = 60


def section8(D, uG, uB, ang2, ang3, ypert):
    """work with logs: |Theta y|^2 = |G0 (B y)^|^2 |B y|^2. Angles are measured from the contracted directions.
    a = y - x_B ; B y - Y(B) = small angle eps with tan eps = e^{-uB} cot a ; ang2 = Y(B) - x_G0"""
    a = ang3 + ypert
    By2 = exp(uB) * sin(a) ** 2 + exp(-uB) * cos(a) ** 2
    # direction of By relative to Y(B): B maps x_B+pi/2 -> Y(B) with norm e^{uB/2}, x_B -> orth. with e^{-uB/2}
    eps = mp.atan(exp(-uB) * cot(a))
    b = ang2 + eps
    GB2 = exp(uG) * sin(b) ** 2 + exp(-uG) * cos(b) ** 2
    return By2 * GB2


bad = 0
extremes = [mpf(10) ** 9, 0, 0]
for D in [100, 150, 400]:
    D = mpf(D)
    s = 22020 * D
    b = 1000 * D
    for trial in range(400):
        N = mpf(random.uniform(30000, 60000)) * D
        uG = N - s - 5 * D + mpf(random.choice([-0.5, 0.5, random.uniform(-0.5, 0.5)])) * D
        uB = 22 * b + mpf(random.choice([-D / 10, 44, random.uniform(-float(D) / 10, 44)]))
        ang2 = random.choice([-1, 1]) * (exp(-D / 10) if random.random() < .6 else mpf(random.uniform(0.1, 1.5)))
        ang3 = random.choice([-1, 1]) * (exp(-D / 10) if random.random() < .6 else mpf(random.uniform(0.1, 1.5)))
        yp = mpf(random.uniform(-1, 1)) * 10 * exp(-20 * D)
        f = lambda yy: section8(D, uG, uB, ang2, ang3, yy)
        T = f(yp)  # = 1/Theta'(y')
        v = (N - log(T)) / D  # log(e^N Theta')/D
        # the derivative bound in (8.2) needs more digits: see test_82_derivative.py
        extremes[0] = min(extremes[0], v)
        extremes[1] = max(extremes[1], v)
        if not (24 <= v <= 27):
            bad += 1
print("  violations:", bad, " min/max of log(e^N Theta')/D:", mp.nstr(extremes[0], 8), mp.nstr(extremes[1], 8))

# ---------- Section 10: (10.5), (10.6) -------------
print("Section 10: (10.5), (10.6) with arcs; L = |S((2I)^c)| plays the role of 1/Lambda_0")
r5 = r6 = 0
for _ in range(4000):
    rho = mpf(10) ** (-random.uniform(1.6, 12))  # rho_I, 2I = B(0, 2 rho_I)
    g = KAK(mpf(random.uniform(0, 3.1416)), mpf(random.uniform(0, 14)), mpf(random.uniform(0, 3.1416)))
    if random.random() < .7:
        # make S expand 2I: contracted direction of S near 0
        g = KAK(mpf(random.uniform(0, 3.1416)), log(1 / rho) / 2 + mpf(random.uniform(-3, 3)),
                -(mpf(random.uniform(-3, 3)) * rho) + mpf(random.choice([0, 1])) * pi / 2)
    S = g
    c = act(S, 2 * rho)
    d = act(S, -2 * rho)
    # arc S((2I)^c): from S(2rho) going up to S(-2rho)
    L = (d - c) % pi
    if L == 0:
        continue
    lam0inv = min(L, pi)
    Sp = lambda t: 1 / norm(S * vec(t)) ** 2
    mid = c + L / 2
    pts = [mpf(random.uniform(-1, 1)) * rho for _ in range(6)] + [rho, -rho]
    vals = [Sp(t) for t in pts]
    # (10.5): L <= 5/(S'(x) rho)
    r5 = max(r5, max(v * rho * L / 5 for v in vals))
    # (10.6): ratio <= 220/L^2 (Lambda_0 >= 1/L; for L > 1 use 1)
    Lam = max(1 / L, mpf(1))
    r6 = max(r6, max(vals) / min(vals) / (220 * Lam ** 2))
print("  sup of lhs/rhs in (10.5):", mp.nstr(r5, 6), "  in (10.6):", mp.nstr(r6, 6), " (both must be <= 1)")
