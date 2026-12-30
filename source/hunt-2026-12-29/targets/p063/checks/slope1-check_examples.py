"""Checks of the examples of the audit (illustration only, not used in any proof).

(3c) symmetric Cantor set, b_k = 2^{-k^2}: for every m there is lambda with
     prod_k |cos pi(lambda b_k + m d_k)| >= c, exact rational arithmetic for the phases.
(4)  Gauss sums in v1, Theorem B.
(5)  the bound for theta_k in the referee's example, small finite models.
"""
from fractions import Fraction as Fr
import math
import numpy as np

# ---------- (3c) ----------
K = 24
gap = [None] + [Fr(1, 4 ** k) for k in range(1, K + 1)]
L = [Fr(1)]
d = [None]
for k in range(1, K + 1):
    L.append((L[-1] - gap[k]) / 2)
    d.append(L[k] + gap[k])
b = [None] + [Fr(1, 2 ** (k * k)) for k in range(1, K + 1)]


def frac_dist(q):
    r = q - math.floor(q)
    return min(r, 1 - r)


def choose_lambda(m, k0):
    lam = Fr(0)
    for k in range(k0, 0, -1):
        phase = lam * b[k] + m * d[k]
        need = (-phase) - math.floor(-phase)
        lam += need / b[k]
    return lam


worst = 1.0
worst0 = 1.0
for j in range(2, 12):
    for m in (2 ** j, 2 ** j + 1, 3 ** j % 5000 + 7):
        k0 = m.bit_length() + 3
        lam = choose_lambda(Fr(m), k0)
        prod = 1.0
        prod0 = 1.0
        for k in range(1, K + 1):
            prod *= math.cos(math.pi * float(frac_dist(lam * b[k] + m * d[k])))
            prod0 *= math.cos(math.pi * float(frac_dist(m * d[k])))
        worst = min(worst, prod)
        worst0 = min(worst0, prod0)
print("(3c) smallest product over the tested m, with the chosen lambda:", round(worst, 4))
print("     smallest product with lambda = 0                          :", worst0)

# ---------- (4) ----------
for p in (17, 101, 257):
    v = (np.arange(p) ** 2) % p
    best = 0
    for n in range(0, 3 * p):
        cell = 1 / p if n == 0 else abs((1 - np.exp(-2j * np.pi * n / p)) / (2j * np.pi * n))
        best = max(best, cell * abs(np.sum(np.exp(2j * np.pi * (v - n * np.arange(p)) / p))))
    print("(4) p =", p, " max Fourier coefficient * sqrt(p) =", round(best * math.sqrt(p), 4))
    assert best <= p ** -0.5 + 1e-12

# ---------- (5) ----------
rng = np.random.default_rng(7)


def theta(k_levels, b_vals, h, iters=60, starts=4):
    """sup of |sum r_k(y) f(z+beta_{k-1}(y)) g(z) h(z-y)| h^{3/2}-normalised, by alternating maximisation.
    k_levels: list of n_1 | n_2 | ... | n_k, b_vals: b_1..b_{k-1}, h: grid step (1/h multiple of n_k)."""
    ny = round(1 / h)
    rs = []
    for n in k_levels:
        r = rng.choice([-1, 1], size=n)
        rs.append(np.repeat(r, ny // n))
    beta = np.zeros(ny, int)
    for r, bb in zip(rs[:-1], b_vals):
        beta += ((1 + r) // 2) * round(bb / h)
    rk = rs[-1].astype(float)
    ts = np.unique(beta)
    n = 4 * ny
    ker = [np.where(beta == t, rk, 0.0) for t in ts]
    kf = [np.fft.fft(np.r_[q, np.zeros(n - ny)]) for q in ker]

    def T_out(f, g):
        # x -> sum_t int rho_t(y) f(x+y+t) g(x+y) dy
        out = np.zeros(n, complex)
        for t, q in zip(ts, kf):
            G = np.roll(f, -t) * g
            out += np.fft.ifft(np.fft.fft(G) * np.conj(q)) * h
        return out

    def conv_h(hh):
        return [np.fft.ifft(np.fft.fft(hh) * q) * h for q in kf]

    best = 0
    for s in range(starts):
        z0 = rng.integers(ny, 2 * ny)
        width = [1, max(1, ny // k_levels[-1]), ny // 8, ny][s % 4]
        g = np.zeros(n, complex)
        g[z0: z0 + width] = 1
        f = np.zeros(n, complex)
        for t in ts:
            f[(z0 + t) % n: (z0 + t) % n + width] = 1
        f = f + 0.01 * rng.normal(size=n)
        g = g + 0.01 * rng.normal(size=n)
        nrm = lambda v: v / (np.linalg.norm(v) * math.sqrt(h))
        f, g = nrm(f), nrm(g)
        for _ in range(iters):
            o = T_out(f, g)
            hh = nrm(np.conj(o))
            H = conv_h(hh)
            acc = sum(np.roll(f, -t) * q for t, q in zip(ts, H))
            g = nrm(np.conj(acc))
            acc = sum(np.roll(g * q, t) for t, q in zip(ts, H))
            f = nrm(np.conj(acc))
        best = max(best, np.linalg.norm(T_out(f, g)) * math.sqrt(h))
    # the bound of the audit
    nk = k_levels[-1]
    cell = ny // nk
    small = [q[::cell] for q in ker]
    eta = 0
    for q1 in small:
        for q2 in small:
            cc = np.correlate(q2, q1, "full") / nk
            cc[nk - 1] = 0
            eta = max(eta, np.abs(cc).max())
    Emax = max((beta == t).mean() for t in ts)
    bound = math.sqrt(len(ts) ** 2 * eta + 3 * Emax)
    return best, math.sqrt(Emax), bound


for lv, bv, h in (([4], [], 1 / 256), ([4, 64], [1 / 4], 1 / 512), ([4, 64, 1024], [1 / 4, 1 / 64], 1 / 2048)):
    s, lowb, up = theta(lv, bv, h)
    print("(5) k =", len(lv), " found sup", round(s, 4), "  sqrt(max|E_t|) =", round(lowb, 4), "  bound =", round(up, 4))
    assert s <= up + 1e-6
