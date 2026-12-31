"""Theorem 2: the greedy polynomial g, its entropy, and [[A]]^2/(|A| q(A)).

For A in Z:        coefficients of R_j are kept as float64 arrays (nonnegative numbers, no cancellation).
For finite groups: the values of R_j on the dual group.
"""
import random, time
from itertools import product
from math import log, exp, pi, sqrt
import numpy as np
from common import *

rng = np.random.default_rng(20261231)
random.seed(20261231)
TH = 1 / 60


def greedy_Z(A, rule):
    A = sorted(A)
    M = max(abs(a) for a in A)
    c = np.array([1.0]); off = 0       # c[i] = coefficient of z^{i-off}
    seq = []
    while True:
        I = c[off]
        co = [(c[off + a] if 0 <= off + a < len(c) else 0.0) / I for a in A]
        bad = [i for i in range(len(A)) if co[i] < TH]
        if not bad:
            break
        i = min(bad, key=lambda t: co[t]) if rule == "min" else (random.choice(bad) if rule == "random" else max(bad, key=lambda t: co[t]))
        a = abs(A[i]); seq.append(A[i])
        d = np.zeros(len(c) + 2 * a)
        d[a:a + len(c)] += c; d[:len(c)] += c / 2; d[2 * a:] += c / 2
        c = d; off += a
        if len(seq) > 5000:
            raise RuntimeError
    I = c[off]
    # values of g on a fine grid
    n = 1 << int(np.ceil(np.log2(4 * len(c))))
    buf = np.zeros(n); buf[:len(c)] = c / I
    v = np.fft.fft(buf) * np.exp(2j * pi * np.arange(n) * off / n)
    g = v.real; g[g < 0] = 0
    D = np.where(g > 0, g * np.log(np.where(g > 0, g, 1)), 0).mean()
    return len(seq), min(co), g.max(), D, g.mean()


def greedy_finite(mods, A, rule):
    pts = np.array(list(product(*[range(m) for m in mods])))
    ph = [np.cos(sum(2 * pi * a[j] * pts[:, j] / mods[j] for j in range(len(mods)))) for a in A]
    R = np.ones(len(pts)); seq = []
    while True:
        I = R.mean()
        co = [float((p * R).mean() / I) for p in ph]
        bad = [i for i in range(len(A)) if co[i] < TH - 1e-13]
        if not bad:
            break
        i = min(bad, key=lambda t: co[t]) if rule == "min" else (random.choice(bad) if rule == "random" else max(bad, key=lambda t: co[t]))
        seq.append(A[i]); R = R * (1 + ph[i])
    g = R / R.mean()
    D = np.where(g > 0, g * np.log(np.where(g > 0, g, 1)), 0).mean()
    return len(seq), min(co), g.max(), D, g.mean()


def norm_mean_Z(A, trials=300):
    M = max(abs(a) for a in A); n = 1 << int(np.ceil(np.log2(16 * M + 16)))
    out = []
    idx = np.array([a % n for a in A])
    for _ in range(trials):
        w = np.exp(2j * pi * rng.random(len(A)))
        b = np.zeros(n, complex); np.add.at(b, idx, w)
        out.append(np.abs(np.fft.fft(b)).max())
    return np.mean(out), np.std(out) / sqrt(trials)


def norm_mean_finite(mods, A, trials=300):
    out = []
    for _ in range(trials):
        b = np.zeros(mods, complex)
        for a in A:
            b[a] += np.exp(2j * pi * rng.random())
        out.append(np.abs(np.fft.fftn(b)).max())
    return np.mean(out), np.std(out) / sqrt(trials)


def report(name, k, q, qtxt, gr, nm):
    j, mn, mx, D, mean = gr
    N, err = nm
    print(f"{name:34s} |A|={k:4d} q={qtxt:7s} steps j={j:4d} (300q={300*q}) min hat g={mn:.4f} log2|g|={log(mx,2):6.2f} D(g)={D:6.3f} "
          f"q<=2*3600*D: {q <= 7200*D + 1e-9}  [[A]]={N:7.2f}+-{err:.2f}  [[A]]^2/(|A|q)={N*N/(k*q):6.3f}")


if __name__ == "__main__":
    t0 = time.time()
    qi = lambda M: {1: 1, 2: 2, 3: 2, 4: 3, 5: 3, 6: 3, 7: 4, 10: 4, 12: 4, 13: 5, 20: 5, 24: 6, 30: 6, 44: 7, 60: 7, 84: 8, 100: 8, 161: 9, 200: 9}[M]
    for M in (1, 2, 3, 7, 13, 24, 44, 84, 161):
        A = list(range(1, M + 1))
        for rule in ("min", "max"):
            report(f"Z, 1..{M} ({rule})", M, qi(M), str(qi(M)), greedy_Z(A, rule), norm_mean_Z(A))
    # progression times dissociate set: {j * 1000^i-type} in Z
    for L, d in ((3, 3), (4, 2), (7, 2), (6, 3)):
        A = [j * (50 ** i) for i in range(d) for j in range(1, L + 1)]
        q, _ = q_family((0,), [(a,) for a in A], upper=None) if len(A) <= 14 else (None, None)
        if q is None:
            q = qi(L) * d      # the blocks are independent for this base
        report(f"Z, {{1..{L}}} x {{50^i, i<{d}}}", len(A), q, str(q), greedy_Z(A, "min"), norm_mean_Z(A))
    # sums of two letters (many relations, q of the order of the number of letters)
    for d in (4, 5):
        let = [7 ** i for i in range(d)]
        A = sorted({x + y for i, x in enumerate(let) for y in let[i + 1:]} | {x - y for i, x in enumerate(let) for y in let[:i]})
        q, _ = q_family((0,), [(a,) for a in A])
        report(f"Z, x+-y, {d} letters 7^i", len(A), q, str(q), greedy_Z(A, "min"), norm_mean_Z(A))
    nz = lambda mods: [x for x in product(*[range(M) for M in mods]) if any(x)]
    for name, mods, q in [("F_2^4", (2,) * 4, 4), ("F_2^8", (2,) * 8, 8), ("F_3^3", (3,) * 3, 3), ("F_3^5", (3,) * 5, 5), ("Z/4 x Z/6", (4, 6), 4), ("Z/60", (60,), None)]:
        A = nz(mods)
        if q is None:
            q = int(log(np.prod(mods), 2) + 1e-9)   # upper bound log2 |Gamma|; only used in the printed ratios
        report(name + " minus 0", len(A), q, str(q), greedy_finite(mods, A, "min"), norm_mean_finite(mods, A, 100))
    for trial in range(4):
        mods = (2,) * 9; A = random.sample(nz(mods), 25)
        r = np.linalg.matrix_rank  # not used
        # quasi-independent = linearly independent over F_2
        rows = [sum(b << i for i, b in enumerate(x)) for x in A]; basis = []
        for v in rows:
            for b in basis: v = min(v, v ^ b)
            if v: basis.append(v)
        report("F_2^9, random 25 elements", 25, len(basis), str(len(basis)), greedy_finite(mods, A, "random"), norm_mean_finite(mods, A, 100))
    print(f"{time.time()-t0:.1f}s")
