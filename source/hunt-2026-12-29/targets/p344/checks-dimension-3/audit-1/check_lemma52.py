"""Lemma 5.2 (and the same mechanism in Lemma 6.1, B.3): check of the differential inequality.

For caloric a,b,h_m,h'_m one has (d_t - Lap) Psi = - sum_m Hess Phi (d_m ., d_m .), Psi = Phi(a,b,h,h').
Write gradients in the logarithmic form  X = grad a / a, Y = grad b / b, V_m = grad(h_m/a), V'_m = grad(h'_m/b).
The left side divided by Theta is then a quadratic form in (X,Y,V,V'), computed here exactly from the formulas
   (d_t-Lap)Theta/Theta = sum_m [ -a^2 psi''(a)/psi(a) X_m^2 - 2 e e' X_m Y_m - b^2 psi''(b)/psi(b) Y_m^2 ]
   (d_t-Lap) v = 2 X.grad v
and, independently, by finite differences with an actual family of caloric functions (sums of Gaussians).
Then: on the linear constraint (5.2) the form + C1 X_j^2 + C2 mu1^2 s^2 (resp. with Y_j^2) must be >= 0.
"""
import numpy as np
rng = np.random.default_rng(5)


def psi_data(z, q, A=1.0):
    q1 = (q + 2) / 2
    e = q1 / 2 - (q1 - q) / 2 * z / (A + z)
    zep = -(q1 - q) / 2 * z * A / (A + z) ** 2     # z e'(z)
    psi2 = e * e - e + zep                          # z^2 psi''/psi
    return e, psi2


def form(q, eta, za, zb, v, vp, mu1, C1, C2, which):
    """quadratic form in variables: X(3),Y(3),V(4,3),V'(4,3), s ; returns matrix restricted to the constraint"""
    n = 3 + 3 + 12 + 12 + 1
    e, p2a = psi_data(za, q); ep, p2b = psi_data(zb, q)
    N = 1 - eta * (v @ v) - eta * (vp @ vp)
    M = np.zeros((n, n))
    iX = lambda m: m
    iY = lambda m: 3 + m
    iV = lambda k, m: 6 + 3 * k + m
    iW = lambda k, m: 18 + 3 * k + m
    iS = 30

    def add(i, j, c):
        M[i, j] += c / 2; M[j, i] += c / 2
    for m in range(3):
        # N (d_t-Lap)Theta/Theta
        add(iX(m), iX(m), -N * p2a); add(iY(m), iY(m), -N * p2b); add(iX(m), iY(m), -2 * N * e * ep)
        # Theta (d_t-Lap) N : N = 1 - eta sum v^2 - ..., (d_t-Lap) v^2 = 4 v X.grad v - 2 |grad v|^2
        for k in range(4):
            add(iV(k, m), iV(k, m), 2 * eta); add(iX(m), iV(k, m), -4 * eta * v[k])
            add(iW(k, m), iW(k, m), 2 * eta); add(iY(m), iW(k, m), -4 * eta * vp[k])
            # -2 grad Theta . grad N / Theta = -2 (eX+e'Y).( -2 eta sum v grad v - ...)
            for (idx, val) in ((iV(k, m), v[k]), (iW(k, m), vp[k])):
                add(iX(m), idx, 4 * eta * val * e); add(iY(m), idx, 4 * eta * val * ep)
    # error terms: directions i=0, j=1, k=2
    if which == 'X':
        add(iX(1), iX(1), C1)
    else:
        add(iY(1), iY(1), C1)
    add(iS, iS, C2 * mu1 ** 2)
    # constraints: X_i = mu1( sum_{m=1..3} (d_m v_m + v_m X_m) + s v_0 ), Y_k = mu1( sum (d_m v'_m + v'_m Y_m) + s v'_0 )
    K = np.zeros((2, n))
    K[0, iX(0)] = -1; K[1, iY(2)] = -1
    for m in range(3):
        K[0, iV(m + 1, m)] += mu1; K[0, iX(m)] += mu1 * v[m + 1]
        K[1, iW(m + 1, m)] += mu1; K[1, iY(m)] += mu1 * vp[m + 1]
    K[0, iS] += mu1 * v[0]; K[1, iS] += mu1 * vp[0]
    # basis of the kernel
    u, sv, vt = np.linalg.svd(K)
    Z = vt[2:].T
    return Z.T @ M @ Z


for q in (1.1, 1.5, 1.9):
    # parameters: eta small dep. on q, mu1 small compared with eta, C1 large
    g = 2 - q
    eta = 0.002 * g * g; mu1 = eta * 0.05 ; C1 = 200 / g; C2 = 400 / g
    worst = 1e9
    for _ in range(20000):
        za, zb = 10 ** rng.uniform(-6, 6, 2)
        v = rng.uniform(-1, 1, 4); vp = rng.uniform(-1, 1, 4)
        if rng.random() < .5:
            v = np.sign(v); vp = np.sign(vp)
        for which in 'XY':
            ev = np.linalg.eigvalsh(form(q, eta, za, zb, v, vp, mu1, C1, C2, which))[0]
            worst = min(worst, ev)
    print(f"q={q}: eta={eta:.1e} mu1={mu1:.1e} C1={C1:.0f}: min eigenvalue of [LHS + C1 X_j^2 (or Y_j^2) + C2 mu1^2 s^2] = {worst:.3e}")

# ---- control: without the error term (C1=0) the form must become negative (the error term is needed)
q = 1.5; g = .5; eta = 0.002 * g * g; mu1 = eta * .05
mn = min(np.linalg.eigvalsh(form(q, eta, 1e4, 1e4, np.zeros(4), np.zeros(4), mu1, 0, 1, 'X'))[0] for _ in range(1))
print("control, C1=0, a=b large: min eigenvalue", mn, "(negative as expected: q/2+q/2>1)")


# ---- independent finite difference check of the formula for (d_t-Lap)Psi with real caloric functions
def gauss(t, x, c, s0):
    s = s0 + t
    return (4 * np.pi * s) ** (-1.5) * np.exp(-np.sum((x - c) ** 2) / (4 * s))


def test_fd():
    cs = rng.normal(size=(6, 3)); w = rng.uniform(.2, 1, 6); s0 = rng.uniform(.5, 1.5, 6)
    sg = rng.uniform(-1, 1, size=(8, 6))
    qq = 1.5; q1 = (qq + 2) / 2; A = 0.05; eta = .01
    a = lambda t, x: sum(w[k] * gauss(t, x, cs[k], s0[k]) for k in range(3))
    b = lambda t, x: sum(w[k] * gauss(t, x, cs[k], s0[k]) for k in range(3, 6))
    h = lambda m, t, x: sum(sg[m, k] * w[k] * gauss(t, x, cs[k], s0[k]) for k in range(3))
    hp = lambda m, t, x: sum(sg[4 + m, k] * w[k] * gauss(t, x, cs[k], s0[k]) for k in range(3, 6))
    psi = lambda z: z ** (q1 / 2) * (A + z) ** (-(q1 - qq) / 2)

    def Psi(t, x):
        aa, bb = a(t, x), b(t, x)
        return psi(aa) * psi(bb) * (1 - eta * sum((h(m, t, x) / aa) ** 2 + (hp(m, t, x) / bb) ** 2 for m in range(4)))
    t, x = .7, rng.normal(size=3)
    d = 2e-3
    I = np.eye(3)
    dt = (Psi(t + d * d, x) - Psi(t - d * d, x)) / (2 * d * d)
    lap = sum(Psi(t, x + d * I[k]) + Psi(t, x - d * I[k]) - 2 * Psi(t, x) for k in range(3)) / d ** 2
    lhs = dt - lap
    grad = lambda f: np.array([(f(t, x + d * I[k]) - f(t, x - d * I[k])) / (2 * d) for k in range(3)])
    aa, bb = a(t, x), b(t, x)
    X, Y = grad(a) / aa, grad(b) / bb
    v = np.array([h(m, t, x) / aa for m in range(4)]); vp = np.array([hp(m, t, x) / bb for m in range(4)])
    gv = np.array([grad(lambda tt, xx, m=m: h(m, tt, xx) / a(tt, xx)) for m in range(4)])
    gvp = np.array([grad(lambda tt, xx, m=m: hp(m, tt, xx) / b(tt, xx)) for m in range(4)])
    e, p2a = psi_data(aa, qq, A); ep, p2b = psi_data(bb, qq, A)
    N = 1 - eta * (v @ v + vp @ vp)
    Th = psi(aa) * psi(bb)
    rhs = N * (-p2a * X @ X - 2 * e * ep * X @ Y - p2b * Y @ Y)
    rhs += eta * (2 * np.sum(gv ** 2) - 4 * np.sum(v[:, None] * gv * X) + 2 * np.sum(gvp ** 2) - 4 * np.sum(vp[:, None] * gvp * Y))
    gN = -2 * eta * (v @ gv + vp @ gvp)
    rhs += -2 * (e * X + ep * Y) @ gN
    return lhs, rhs * Th


err = max(abs(l - r) / (abs(l) + abs(r)) for l, r in (test_fd() for _ in range(200)))
print("finite difference check of the formula for (d_t-Lap)Psi, max rel. error:", err)
