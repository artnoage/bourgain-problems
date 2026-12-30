# Checks of Lemma 5, (2.2), Lemma 7 decomposition, Lemma 8a (exact / high precision)
import random
from fractions import Fraction
import mpmath as mp
import numpy as np
mp.mp.dps = 40
random.seed(1)


def polys(V, b):
    """coefficient lists (ascending) of psi_E(0..b+1), exact"""
    P = [[Fraction(0)], [Fraction(1)]]
    for n in range(1, b + 1):
        a = P[n]
        r = [Fraction(0)] * (len(a) + 1)
        for i, c in enumerate(a):
            r[i + 1] += c
            r[i] -= V[n] * c
        for i, c in enumerate(P[n - 1]):
            r[i] -= c
        P.append(r)
    return P


def ev(c, x):
    s = mp.mpf(0)
    for t in reversed(c):
        s = s * x + mp.mpf(t.numerator) / t.denominator
    return s


# 1. identity  int psi(a)^2/R(b)^2 dE = pi   (via residues: exact contour, and via quadrature)
print("Lemma 5 identity, quadrature / pi:")
for trial in range(3):
    b = random.choice([3, 5, 7])
    V = [None] + [Fraction(random.randint(-30, 30), 10) for _ in range(b)]
    P = polys(V, b)
    for a in range(1, b + 1):
        f = lambda th: (ev(P[a], mp.tan(th)) ** 2 / (ev(P[b], mp.tan(th)) ** 2 + ev(P[b + 1], mp.tan(th)) ** 2)) / mp.cos(th) ** 2
        # break the interval at arctan of the eigenvalues
        H = np.diag([float(v) for v in V[1:]]) + np.diag(np.ones(b - 1), 1) + np.diag(np.ones(b - 1), -1)
        ei = np.linalg.eigvalsh(H)
        pts = [-mp.pi / 2] + [mp.atan(e) for e in ei] + [mp.pi / 2]
        I = mp.quad(f, pts, maxdegree=10)
        print("b=%d a=%d  %s" % (b, a, mp.nstr(I / mp.pi, 20)))

# 2. a = 0
V = [None] + [Fraction(random.randint(-30, 30), 10) for _ in range(4)]


# 3. (2.2): measure of {R(b) <= delta R(a)} for the Moebius potential, fine grid, all pairs up to 40
def mobius(n):
    mu = [1] * (n + 1)
    pr = [True] * (n + 1)
    for p in range(2, n + 1):
        if pr[p]:
            for j in range(p, n + 1, p):
                if j > p:
                    pr[j] = False
                mu[j] *= -1
            for j in range(p * p, n + 1, p * p):
                mu[j] = 0
    mu[0] = 0
    return mu


mu = mobius(5000)
grid = np.linspace(-6, 6, 2400001)
dE = grid[1] - grid[0]
for lam in (1.0, 3.0):
    B = 40
    psi0 = np.zeros_like(grid)
    psi1 = np.ones_like(grid)
    R = [np.sqrt(psi0 ** 2 + psi1 ** 2)]
    for n in range(1, B + 1):
        psi0, psi1 = psi1, (grid - lam * mu[n]) * psi1 - psi0
        R.append(np.sqrt(psi0 ** 2 + psi1 ** 2))
    worst = {}
    for d in (0.9, 0.5, 0.25, 0.1, 0.03):
        w = (0, None)
        for bb in range(1, B + 1):
            for aa in range(0, bb):
                m = dE * np.count_nonzero(R[bb] <= d * R[aa])
                if m / (2 * np.pi * d * d) > w[0]:
                    w = (m / (2 * np.pi * d * d), (aa, bb))
        worst[d] = w
    print("lambda", lam, "max over pairs of measure/(2 pi delta^2):", worst)

# 4. Lemma 8a random tests, in particular with adversarial choice (vector close to the contracted direction)
rng = np.random.default_rng(0)
worst = 1e9
cnt = 0
for trial in range(200000):
    m = rng.integers(1, 7)
    S = []
    for i in range(m):
        th = rng.uniform(0, 2 * np.pi)
        v = rng.uniform(-3, 3)
        S.append(np.array([[1, -v], [0, 1.0]]) @ np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]))
    P = np.eye(2)
    for s in S:
        P = s @ P
    U, sv, Vt = np.linalg.svd(P)
    kap = max(np.linalg.norm(s, 2) for s in S)
    w = Vt[1] + rng.normal() * 10 ** rng.uniform(-3, 0) * Vt[0]
    w = w / np.linalg.norm(w)
    x = w.copy()
    norms = [1.0]
    for s in S:
        x = s @ x
        norms.append(np.linalg.norm(x))
    delta = min(1.0, min(norms))
    s = sv[0]
    if s >= 2 / delta:
        cnt += 1
        worst = min(worst, norms[-1] / (s * delta ** 2 / (2 * (1 + m * kap))))
print("Lemma 8a: min ratio lhs/rhs over", cnt, "admissible samples:", worst, "(must be >= 1)")
