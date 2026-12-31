#!/usr/bin/env python3
"""Checks for SECOND-DERIVATION-A.md, part 1 (squares, box norm estimate without PET).

(i)   |sum w|^8 <= (M+H)^7 sum_h mu(h) sum_n Delta_{h1,h2,h3} w(n) for w supported on [M], mu = Fejer weight (H-|h|)_+/H^2.
(ii)  the identity
        sum_x sum_h mu(h) sum_n Delta_h w_x(n) = sum_h mu(h) sum_{n in I_h} sum_x prod_omega C^{|omega|+1} U(x+2n(omega.h)+(omega.h)^2)
      for w_x(n) = 1_[M](n) e(theta_x n^2) conj U(x+n^2) and ARBITRARY theta_x.
(iii) the linear lemma: |E_{n in I} sum_x f_0(x) prod_j f_j(x+alpha_j n)|^{2^l} is bounded through the box norm of f_0 along alpha_j [+-H].
"""
import itertools
import numpy as np

rng = np.random.default_rng(12)
W = list(itertools.product((0, 1), repeat=3))


def mu(H):
    return {h: (H - abs(h)) / H**2 for h in range(-H + 1, H)}


def cube_sum(w, h):
    """sum_n prod C^{|omega|} w(n+omega.h), w: array on 0..len-1, zero outside"""
    M = len(w)
    pad = 3 * max(1, max(abs(a) for a in h))
    v = np.zeros(M + 2 * pad, complex)
    v[pad:pad + M] = w
    out = np.ones(M, complex)
    for om in W:
        s = sum(a * b for a, b in zip(om, h))
        seg = v[pad + s:pad + s + M]
        out = out * (np.conj(seg) if sum(om) % 2 else seg)
    return out.sum()


# (i)
worst = 0
for _ in range(60):
    M, H = int(rng.integers(5, 14)), int(rng.integers(2, 5))
    kind = rng.integers(0, 3)
    n = np.arange(1, M + 1)
    w = [np.exp(2j * np.pi * rng.random(M)), np.exp(2j * np.pi * (rng.random() * n**2 + rng.random() * n)), rng.random(M)][kind]
    m = mu(H)
    rhs = sum(m[a] * m[b] * m[c] * cube_sum(w, (a, b, c)) for a in m for b in m for c in m)
    assert abs(rhs.imag) < 1e-8 and rhs.real > -1e-8
    worst = max(worst, abs(w.sum()) ** 8 / ((M + H) ** 7 * rhs.real))
print(f"(i)   largest ratio |sum w|^8 / ((M+H)^7 * weighted cube sum) in 60 trials: {worst:.4f} (must be <= 1)")

# (ii)
for trial in range(3):
    M, H, L = 7, 3, 60
    U = np.zeros(400, complex)
    off = 150
    U[off:off + L] = np.exp(2j * np.pi * rng.random(L)) * rng.random(L)
    Uf = lambda y: U[y + off] if 0 <= y + off < len(U) else 0
    m = mu(H)
    xs = range(-M * M - 1, L + 1)
    th = {x: rng.random() for x in xs}
    lhs = 0
    n = np.arange(1, M + 1)
    for x in xs:
        w = np.array([np.exp(2j * np.pi * th[x] * k * k) * np.conj(Uf(x + int(k) ** 2)) for k in n])
        for a in m:
            for b in m:
                for c in m:
                    lhs += m[a] * m[b] * m[c] * cube_sum(w, (a, b, c))
    rhs = 0
    for a in m:
        for b in m:
            for c in m:
                h = (a, b, c)
                sl = [sum(p * q for p, q in zip(om, h)) for om in W]
                Ih = [k for k in range(1, M + 1) if all(1 <= k + s <= M for s in sl)]
                for k in Ih:
                    for x in range(-150, 200):
                        p = 1
                        for om, s in zip(W, sl):
                            v = Uf(x + 2 * k * s + s * s)
                            if v == 0:
                                p = 0
                                break
                            p *= v if (sum(om) + 1) % 2 == 0 else np.conj(v)
                        rhs += m[a] * m[b] * m[c] * p
    print(f"(ii)  trial {trial}: lhs {lhs:.10f}  rhs {rhs:.10f}  difference {abs(lhs-rhs):.1e}")

# (iii) linear lemma with explicit constants, l=2,3
#   T = |sum_x sum_{n in I} f_0(x) prod_j f_j(x+al_j n)|,  all f_j 1-bounded with support of size <= R, |I| = Mp, H <= Mp:
#   T^(2^l) <= (2 R Mp)^(2^l-1) (Mp B + l H R),  B = sum_k prod mu(k_i) sum_x Delta_{-al_1 k_1}..Delta_{-al_l k_l} f_0(x) >= 0
worst, largest_corr, n_main = 0, 0, 0
for trial in range(120):
    l = int(rng.integers(2, 4))
    al = [int(v) for v in rng.choice([a for a in range(-4, 5) if a], size=l, replace=bool(trial % 2))]
    Mp, H = 30, int(rng.integers(2, 6))
    R = 4 * Mp
    Z = 3 * 4 * (Mp + 3 * H) + 3 * R
    o = Z // 2
    kind = trial % 4
    x = np.arange(R)
    f = []
    if kind == 0:                      # structured: linear phases that cancel, sum of slopes*frequencies = 0
        fr = list(rng.random(l - 1))
        fr.append(-sum(a * b for a, b in zip(al, fr)) / al[-1])
        phases = [rng.random()] + fr
        gs = [np.exp(2j * np.pi * p * x) for p in phases]
        gs[0] = np.exp(-2j * np.pi * sum(fr) * x)
    elif kind == 1:
        gs = [np.ones(R, complex) for _ in range(l + 1)]
    elif kind == 2:
        gs = [rng.choice([-1, 1], R).astype(complex) for _ in range(l + 1)]
    else:
        gs = [np.exp(2j * np.pi * (rng.random() * x**2 + rng.random() * x)) for _ in range(l + 1)]
    for g in gs:
        v = np.zeros(Z, complex)
        v[o:o + R] = g
        f.append(v)
    S = np.zeros(Z, complex)
    start = int(rng.integers(-15, 1))
    for n in range(start, start + Mp):
        p = np.ones(Z, complex)
        for a, g in zip(al, f[1:]):
            p = p * np.roll(g, -a * n)
        S += p
    T = abs((f[0] * S).sum())
    m = mu(H)
    B = 0
    for ks in itertools.product(m, repeat=l):
        g = f[0]
        for k, a in zip(ks, al):
            g = g * np.conj(np.roll(g, a * k))      # Delta_{-a k} g(x) = g(x) conj g(x - a k)
        B += np.prod([m[k] for k in ks]) * g.sum()
    assert abs(B.imag) < 1e-7 and B.real > -1e-7
    rhs = (2 * R * Mp) ** (2**l - 1) * (Mp * B.real + l * H * R)
    worst = max(worst, T ** (2**l) / rhs)
    largest_corr = max(largest_corr, T / (R * Mp))
print(f"(iii) linear lemma (120 trials, equal slopes allowed): largest T^(2^l)/bound = {worst:.4f} (must be <= 1); "
      f"largest correlation T/(R M') = {largest_corr:.3f}")

# (iv) |I_k| >= |I| - sum |k_i| for I_k = I cap (I-k_1) cap (I_1-k_2) ...
ok = True
for _ in range(2000):
    M = int(rng.integers(5, 40))
    I = set(range(M))
    ks = [int(v) for v in rng.integers(-4, 5, 7)]
    J = I
    for k in ks:
        J = J & {n - k for n in J}
    ok &= len(J) >= M - sum(abs(k) for k in ks)
print("(iv)  interval lengths:", ok)

# (v) descent for squares (Part 1), exact rationals: ||q beta_i|| small (i>=1) with beta_i = sum_l C(l,i) b_l x^(l-i) + theta 1_{i=1}
#     implies ||q b_i|| small with the constant of the induction
from fractions import Fraction as Fr
from math import comb, factorial
import random
random.seed(5)
def nrm(z):
    z = z - (z.numerator // z.denominator)
    return min(z, 1 - z)
bad, tested = 0, 0
for _ in range(400):
    k = random.randint(1, 4)
    N = 10**4
    L = N * N
    C4 = 2
    q = random.randint(1, 12)
    xx = random.randint(-C4 * L, C4 * L)
    # choose beta_i with q beta_i = integer + O(L^-i) and solve back for b_i exactly
    beta = {i: Fr(random.randint(-10**9, 10**9), q) + Fr(random.randint(-1000, 1000), 1000 * q * L**i) for i in range(1, k + 1)}
    theta = Fr(random.randint(0, 10**12), 10**12)
    b = {}
    for i in range(k, 0, -1):
        b[i] = beta[i] - sum(comb(l, i) * b[l] * xx**(l - i) for l in range(i + 1, k + 1)) - (theta if i == 1 else 0)
    K2 = max(nrm(q * beta[i]) * L**i for i in beta)
    c = {}
    for i in range(k, 0, -1):
        c[i] = K2 + sum(comb(l, i) * C4**(l - i) * c[l] for l in range(i + 1, k + 1))
        tested += 1
        val = nrm(q * (b[i] + (theta if i == 1 else 0)))
        bad += val > c[i] / L**i
        # expansion of B(x+n^2)+theta n^2 really has these coefficients
    n = random.randint(-50, 50)
    B0 = lambda t: sum(b[i] * t**i for i in b)
    lhs = B0(Fr(xx + n * n)) + theta * n * n - B0(Fr(xx))
    bad += lhs != sum(beta[i] * n**(2 * i) for i in beta)
print(f"(v)   descent for squares: {tested} coefficients tested exactly, violations: {bad}")
