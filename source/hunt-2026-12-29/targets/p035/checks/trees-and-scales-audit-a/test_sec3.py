"""Random tests of the inequalities (3.4)-(3.8), (3.10), (3.16), (3.17) of the note.
Numerical evidence only; every inequality is proved by hand in the report.
"""
import numpy as np

rng = np.random.default_rng(1)
EPS = 1.0 / 72


def sqrtm_psd(M):
    w, U = np.linalg.eigh((M + M.T) / 2)
    return (U * np.sqrt(np.clip(w, 0, None))) @ U.T


def rand_density(P, lo=-3.0, hi=3.0, A=None, tau=None):
    """random density with lo<=b<=hi, |b|<=tau on A, extreme-ish; by alternating projection / bisection"""
    n = len(P)
    l = np.full(n, lo)
    u = np.full(n, hi)
    if A is not None:
        l[A] = -tau
        u[A] = tau
    v = rng.normal(size=n) * rng.choice([0.3, 1, 5, 50])
    # find shift t with E clip(v+t,l,u)=1
    a, b = -1e4, 1e4
    for _ in range(200):
        t = (a + b) / 2
        if (P * np.clip(v + t, l, u)).sum() > 1:
            b = t
        else:
            a = t
    c = np.clip(v + (a + b) / 2, l, u)
    return c


def cov(x, P):
    xt = x - P @ x
    return (xt * P[:, None]).T @ xt


def Theta(a, p, x, P):
    w = p - (P * a) @ x
    return -np.trace(sqrtm_psd(cov(x, P) - EPS * np.outer(w, w)))


worst = dict(psd=1e9, tri=1e9, up=1e9, e316=1e9, e317=1e9)
for trial in range(20000):
    h = int(rng.integers(1, 5))
    n = int(rng.integers(3, 12))
    P = rng.dirichlet(np.full(n, rng.choice([0.3, 1, 10])))
    P = np.maximum(P, 1e-4)
    P /= P.sum()
    aniso = np.diag(10.0 ** (-rng.uniform(0, 4, size=h)))
    Q, _ = np.linalg.qr(rng.normal(size=(h, h)))

    def rx():
        return rng.standard_t(2, size=(n, h)) @ aniso @ Q

    r = int(rng.integers(1, 4))
    xs = [rx() for _ in range(r + 1)]
    x = sum(xs)
    a = rand_density(P)
    b = rand_density(P)
    C = cov(x, P)
    w = (P * (b - a)) @ x
    # (3.5)
    M = C - EPS * np.outer(w, w) - 0.5 * C
    worst['psd'] = min(worst['psd'], np.linalg.eigvalsh(M).min() / (np.trace(C) + 1e-300))
    # (3.7)
    lhs = Theta(a, (P * b) @ x, x, P)
    rhs = sum(Theta(a, (P * b) @ xx, xx, P) for xx in xs)
    worst['tri'] = min(worst['tri'], (lhs - rhs) / (abs(rhs) + 1e-300))
    # (3.8)
    Ex = P @ np.linalg.norm(x, axis=1)
    worst['up'] = min(worst['up'], (np.sqrt(h / P.min()) * Ex + lhs) / Ex)
    # (3.16): U(p1)-U(p) <= -eps/2 sum s_l u_l^2 with residual u, i.e. tr S - tr D >= ...
    s, E = np.linalg.eigh(C)
    s = np.sqrt(np.clip(s, 0, None))
    good = s > 1e-9 * s.max()
    c = b - a
    xt = x - P @ x
    z = (xt @ E[:, good]) / s[good]
    u = (P * c) @ z
    val = np.sum(s) + lhs - EPS / 2 * np.sum(s[good] * u ** 2)
    worst['e316'] = min(worst['e316'], val / np.sum(s))
    # (3.17): Theta_a(p1)-Theta_a(p) <= |p1-p| for p,p1 in Pi(x), a in D
    b2 = rand_density(P)
    p, p1 = (P * b) @ x, (P * b2) @ x
    dist = np.linalg.norm(p1 - p)
    # In double precision the quotient is meaningless if p1 and p almost coincide (this happens
    # when b and b2 are the same extreme density); test_317.py has these cases with 50 digits.
    if dist > 1e-6 * np.trace(C) ** 0.5:
        d = dist - (Theta(a, p1, x, P) - Theta(a, p, x, P))
        worst['e317'] = min(worst['e317'], d / dist)
print({k: float(v) for k, v in worst.items()})
print("all of these minima should be >= -1e-6 or so (rounding)")
