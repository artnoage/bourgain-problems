"""Random test (evidence, not proof) of
 (a) the second proof of r_k >= 3 sigma_k^2: for real c all zeros of eta - c chi are real, one in each open gap;
 (b) every inequality used in Section 6, with the smallest constant C allowed by (G1), (G2) for the open gaps.
Edges: lambda_0 = 0, gaps near s n^2 (s close to 1, so that C stays small); no period condition is needed for (a), (b)."""
import numpy as np
from numpy.polynomial import polynomial as Po
rng = np.random.default_rng(2026)
Mq = 300
co = np.cos((2 * np.arange(1, Mq + 1) - 1) * np.pi / (2 * Mq))
worst = {}
def rec(name, ratio):
    worst[name] = max(worst.get(name, 0.0), float(ratio))
trials = used = 0
Cs = []
while used < 3000 and trials < 60000:
    trials += 1
    N = int(rng.integers(1, 6))
    A = np.sort(rng.choice(np.arange(1, 9), size=N, replace=False)).astype(float)
    cen = A ** 2 * (1 + rng.uniform(-0.12, 0.12, N))
    g = A * rng.uniform(0.0, 0.9, N) ** 2 + 1e-3 * rng.random(N)
    a, b = cen - g / 2, cen + g / 2
    if a[0] <= 0.02 or np.any(a[1:] <= b[:-1] + 1e-2):
        continue
    # geometry constant
    C = 1.0
    C = max(C, np.max(b / A ** 2), np.max(A ** 2 / a), np.max(g / A))
    for n in range(N):
        s = 0.0
        for k in range(N):
            if k != n:
                d = max(a[n] - b[k], a[k] - b[n])
                C = max(C, abs(A[n] ** 2 - A[k] ** 2) / d)
                s += g[k] / abs(A[n] ** 2 - A[k] ** 2)
        C = max(C, s)
    if C > 6:
        continue
    used += 1
    Cs.append(C)
    K = np.exp(C ** 2 / 2)
    L = [cen[n] + g[n] / 2 * co for n in range(N)]
    def rest(l, n):
        s = np.abs(l)
        for j in range(N):
            if j != n:
                s = s * np.abs((l - a[j]) * (l - b[j]))
        return np.sqrt(s)
    # chi in the basis prod_{j != k}(l - cen_j)
    base = [np.prod([L_ - cen[j] for j in range(N)], axis=0) for L_ in L]
    part = lambda l, k: np.prod([l - cen[j] for j in range(N) if j != k], axis=0) if N > 1 else np.ones_like(l)
    Pm = np.array([[np.mean(part(L[n], k) / rest(L[n], n)) for k in range(N)] for n in range(N)])
    q = np.array([-np.mean(base[n] / rest(L[n], n)) for n in range(N)])
    al = np.linalg.solve(Pm, q)
    chi = lambda l: np.prod([l - cen[j] for j in range(N)], axis=0) + sum(al[k] * part(l, k) for k in range(N))
    mu = np.zeros(N)
    for n in range(N):
        x, y = a[n], b[n]
        fx = chi(np.array([x]))[0]
        for _ in range(80):
            m_ = (x + y) / 2
            fm = chi(np.array([m_]))[0]
            if fm * fx > 0: x = m_
            else: y = m_
        mu[n] = (x + y) / 2
    pr = lambda l, n: np.prod([np.abs(l - mu[j]) for j in range(N) if j != n], axis=0) if N > 1 else np.ones_like(l)
    W = [pr(L[n], n) / (2 * rest(L[n], n)) for n in range(N)]          # w_n / omega_n
    m = np.array([np.pi * W[n].mean() for n in range(N)])
    sig2 = np.array([np.pi * ((L[n] - mu[n]) ** 2 * W[n]).mean() / m[n] for n in range(N)])
    M = np.zeros((N, N))
    for n in range(N):
        for k in range(N):
            if k != n:
                M[n, k] = np.pi * ((L[n] - mu[n]) ** 2 * W[n] / ((L[n] - mu[k]) * (mu[n] - mu[k]))).mean() / m[n]
    wmu = np.array([pr(np.array([mu[n]]), n)[0] / (2 * rest(np.array([mu[n]]), n)[0]) / np.sqrt((mu[n] - a[n]) * (b[n] - mu[n])) for n in range(N)])
    r = np.linalg.solve(np.eye(N) - M, 3 * sig2)
    # (b)
    for n in range(N):
        rec("(6.1) upper", np.max(W[n]) / (K * np.sqrt(C) / (2 * A[n])))
        rec("(6.1) lower", 1 / (2 * K * np.sqrt(C) * A[n]) / np.min(W[n]))
        rec("m_n", m[n] / (np.pi * K * np.sqrt(C) / (2 * A[n])))
        rec("w_n(mu_n)", 1 / (K * np.sqrt(C) * A[n] * g[n]) / wmu[n])
        rec("sigma_n^2", g[n] ** 2 / (8 * K ** 2 * C) / sig2[n])
        rec("3 sigma^2 <= r", 3 * sig2[n] / r[n])
        for k in range(N):
            if k != n:
                rec("M_nk", M[n, k] / (C ** 4 * A[n] ** 2 / (A[n] ** 2 - A[k] ** 2) ** 2))
    x = rng.normal(size=N) * rng.choice([1.0, 5.0, 0.05], size=N)
    s = np.sqrt(r) * wmu * np.abs(x)
    h = 4 / np.pi * m * (x - M @ x)
    rec("|x_k| <= 2K^2 C k s_k", np.max(np.abs(x) / (2 * K ** 2 * C * A * s)))
    rec("|h| <= 8K^3 C^5.5 |s|", np.linalg.norm(h) / (8 * K ** 3 * C ** 5.5 * np.linalg.norm(s)))
    # (a) zeros of eta - c chi
    chip = np.array([1.0])
    for mm in mu: chip = Po.polymul(chip, [-mm, 1.0])
    eta = Po.polymul([0.0, 3.0], chip)
    for k in range(N):
        pk = np.array([1.0])
        for j in range(N):
            if j != k: pk = Po.polymul(pk, [-mu[j], 1.0])
        eta = Po.polysub(eta, r[k] * pk)
    for c in rng.normal(size=4) * 3 * A[-1] ** 2:
        z = Po.polyroots(Po.polysub(eta, c * chip))
        rec("max |Im zero| / scale", np.max(np.abs(z.imag)) / A[-1] ** 2)
        for n in range(N):
            assert np.any((z.real > a[n]) & (z.real < b[n])), (A, a, b, c, z)
print("configurations:", used, " C between", round(min(Cs), 3), "and", round(max(Cs), 3), " median", round(float(np.median(Cs)), 3))
print("largest value of (left side)/(right side); must be <= 1:")
for k, v in worst.items(): print("   %-26s %.6g" % (k, v))
