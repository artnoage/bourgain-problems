"""Tests for the second derivations in AUDIT.md (evidence, not proof).

B(a)  D_{j+1}(x) = O_j(x-1) + O_j(x) + V_x D_j(x)
B(b)  q(v) = sum k_i E_i^j ((E_i-v) phi_i(x) - phi_i(x-1))^2 has q(V_x) = D_j(x+1), q'(V_x) = -2 O_j(x)
B(c)  |{v : |q(v)| <= 3 delta/2, |q'(v)| >= delta/kappa2}| <= 6 kappa2 for polynomials q of degree <= 2
B(d)  constant potential of Remark 4.6(2): number of blocks of 2d sites without a caught site
KS    || Pi_delta U Pi_delta || <= 2 (2 delta/pi)^(1/2), tested on band-limited functions
"""
import numpy as np

rng = np.random.default_rng(20261230)


def eig(V):
    n = len(V)
    H = np.diag(V) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    E, P = np.linalg.eigh(H)
    return H, E, P.T


worst_a = worst_b = worst_bp = 0.0
for _ in range(300):
    n = int(rng.integers(4, 13))
    B = float(rng.uniform(1, 3))
    V = rng.uniform(-B, B, n)
    H, E, phi = eig(V)
    k = np.zeros(n)
    for _ in range(int(rng.integers(2, 7))):
        k[rng.integers(0, n)] += rng.choice([-1, 1])
    A = (phi.T * k) @ phi
    for j in range(0, 5):
        M = np.linalg.matrix_power(H, j) @ A
        M1 = H @ M
        D, D1 = np.diag(M), np.diag(M1)
        O = np.array([M[x, x + 1] for x in range(n - 1)] + [0.0])
        scale = 1 + np.abs(M).max() + np.abs(M1).max()
        for x in range(n):
            left = O[x - 1] if x > 0 else 0.0
            worst_a = max(worst_a, abs(D1[x] - (left + O[x] + V[x] * D[x])) / scale)
        for x in range(n - 1):
            prev = phi[:, x - 1] if x > 0 else np.zeros(n)
            w = k * E ** j
            q = lambda v: np.sum(w * ((E - v) * phi[:, x] - prev) ** 2)
            dq = np.sum(w * 2 * ((E - V[x]) * phi[:, x] - prev) * (-phi[:, x]))
            worst_b = max(worst_b, abs(q(V[x]) - D[x + 1]) / scale)
            worst_bp = max(worst_bp, abs(dq + 2 * O[x]) / scale)
print(f"B(a) worst relative error {worst_a:.1e}")
print(f"B(b) q(V_x)=D_j(x+1): {worst_b:.1e}   q'(V_x)=-2 O_j(x): {worst_bp:.1e}")


def measure(a, b, c, delta, k2):
    """Exact length of {|a v^2+b v+c| <= 1.5 delta and |2 a v+b| >= delta/k2} (roots as end points)."""
    pts = []
    for lev in (1.5 * delta, -1.5 * delta):
        r = np.roots([a, b, c - lev]) if a != 0 else (np.array([(lev - c) / b]) if b != 0 else np.array([]))
        pts += [z.real for z in np.atleast_1d(r) if abs(np.imag(z)) < 1e-14 * (1 + abs(z))]
    if a != 0:
        pts += [(delta / k2 - b) / (2 * a), (-delta / k2 - b) / (2 * a)]
    pts = sorted(pts)
    tot = 0.0
    for u, v in zip(pts, pts[1:]):
        m = 0.5 * (u + v)
        if abs(a * m * m + b * m + c) <= 1.5 * delta and abs(2 * a * m + b) >= delta / k2:
            tot += v - u
    return tot


worst = 0.0
for _ in range(200000):
    delta = 10 ** rng.uniform(-6, 0)
    k2 = 10 ** rng.uniform(-3, -0.3)
    a = rng.choice([0.0, 1.0]) * rng.normal() * 10 ** rng.uniform(-4, 4)
    b = rng.normal() * 10 ** rng.uniform(-4, 4)
    c = rng.normal() * 10 ** rng.uniform(-6, 2)
    worst = max(worst, measure(a, b, c, delta, k2) / k2)
# near-extremal family: q = a v^2 - s^2/(4a) ... so that both half-lines contribute
for _ in range(100000):
    delta = 1.0
    k2 = 10 ** rng.uniform(-3, -0.3)
    s = delta / k2
    a = 10 ** rng.uniform(-6, 6)
    c = -s * s / (4 * a) * rng.uniform(0.9, 1.5) + rng.uniform(-2, 2)
    worst = max(worst, measure(a, 0.0, c, delta, k2) / k2)
print(f"B(c) max of measure/kappa2: {worst:.4f}  (bound 6)")

for n in (29, 44, 59):
    N = n + 1
    v = 0.3
    x = np.arange(1, n + 1)
    idx = [N // 5, N - N // 5, 2 * N // 5, N - 2 * N // 5, N // 3, N - N // 3]
    kk = np.array([1, -1, -1, 1, -1, 1.0])
    E = np.array([v + 2 * np.cos(np.pi * i / N) for i in idx])
    ph = np.array([np.sqrt(2 / N) * np.sin(np.pi * i * x / N) for i in idx])
    d = 6
    O0 = np.array([np.sum(kk * ph[:, t] * ph[:, t + 1]) for t in range(n - 1)])
    # D_0 = 0 identically, so a site is caught at stage 0 exactly if O_0 is not 0
    caught = np.abs(O0) > 1e-12
    empty = sum(not caught[y:y + 2 * d].any() for y in range(0, n - 1 - 2 * d))
    print(f"B(d) n={n}: caught at stage 0: {caught.sum()} of {n - 1} sites; blocks of {2 * d} sites without one: {empty}")


def test_ks(delta, trials=200):
    """Quotient |<h,Uf>|/(|h||f|) for random band-limited f,h (sums of shifted Fejer-type kernels)."""
    xi = np.concatenate([-np.logspace(5, -5, 60001), np.logspace(-5, 5, 60001)])
    w = np.gradient(xi)
    best = 0.0
    for _ in range(trials):
        def f(z, cs, sh):
            out = np.zeros_like(z)
            for c, s in zip(cs, sh):
                out = out + c * np.sinc(delta * (z - s) / (2 * np.pi)) ** 2
            return out
        sh1, sh2 = rng.normal(0, 3 / delta, 3), rng.normal(0, 3 / delta, 3)
        if rng.random() < 0.5:
            sh1[0] = sh2[0] = 0.0
        c1, c2 = rng.normal(size=3), rng.normal(size=3)
        F, G = f(xi, c1, sh1), f(xi, c2, sh2)
        UF = np.abs(1 / xi) * f(1 / xi, c1, sh1)
        best = max(best, abs(np.sum(w * G * UF)) / np.sqrt(np.sum(w * F * F) * np.sum(w * G * G)))
    return best


for delta in (0.3, 0.1, 0.03, 0.01):
    print(f"KS delta={delta}: largest quotient found {test_ks(delta):.4f}, bound {2*np.sqrt(2*delta/np.pi):.4f}")
