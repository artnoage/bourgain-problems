"""Numerical test of Lemma 2 + (10.2) as they are used in Lemma 3 (double precision; not a proof).

chi in C^2: chi = 1 on [-1,1], 0 outside [-2,2], in between a quintic smoothstep; c = 1/max|chi''|.
phi(x) = c chi((x-u)/omega(u)). Kernels K1 = sum phi(j)/G(j,u) e^{ijt}, K2 = sum phi(j) G(j,v) e^{ijt}.
Printed: the largest L^1 norms found over many k, u, v. Lemma 3 needs that they are bounded by an absolute constant.
Also: the largest value of |mu^(j) - 1| in the window for the measure of Lemma 3(a) is 0 by construction (phi = c on J_1(u)).
"""
import math
import numpy as np


def chi(y):
    s = np.clip(2 - np.abs(y), 0, 1)
    return s ** 3 * (10 - 15 * s + 6 * s ** 2)


yy = np.linspace(0, 1, 200001)
c = 1 / np.max(np.abs(60 * yy - 180 * yy ** 2 + 120 * yy ** 3))


def logG(x, u, k):
    r = np.zeros_like(x)
    m = x > 0
    r[m] += x[m] / 2 * np.log(u / x[m])
    m = x < k
    r[m] += (k - x[m]) / 2 * np.log((k - u) / (k - x[m]))
    return r


rng = np.random.default_rng(3)
om = lambda x, k: 2 * np.sqrt(x * (k - x) / k)
best1 = best2 = best2E = 0.0
for k in (300, 1000, 5000, 30000, 200000):
    us = [k / 2, k / 2 + 0.37]
    lo = k * math.sin(0.5 * math.asin(16 / math.sqrt(k))) ** 2          # omega(lo) = 16
    us += [lo * 1.0001, lo * 1.3, lo * 2, k - lo * 1.0001]
    us += list(np.exp(rng.uniform(math.log(lo * 1.001), math.log(k / 2), 6)))
    for u in us:
        w = float(om(u, k))
        if w < 16:
            continue
        j = np.arange(math.ceil(u - 2 * w), math.floor(u + 2 * w) + 1, dtype=float)
        assert j.min() >= 0 and j.max() <= k
        ph = c * chi((j - u) / w)
        n = 1 << int(math.ceil(math.log2(16 * len(j))))
        l1 = np.abs(np.fft.fft(ph * np.exp(-logG(j, u, k)), n)).mean()
        best1 = max(best1, l1)
        for v in [u, u + w, u - w, u + 3 * w, u - 3 * w, u + 6 * w, max(u - 6 * w, 0.01), k * 0.999, 0.5]:
            if not 0 < v < k:
                continue
            l2 = np.abs(np.fft.fft(ph * np.exp(logG(j, v, k)), n)).mean()
            tau = lambda x: math.sqrt(k) * math.asin(math.sqrt(x / k))
            E = math.exp(-(tau(u) - tau(v)) ** 2 / 4)
            best2 = max(best2, l2)
            if E > 1e-250:
                best2E = max(best2E, l2 / E)
print(f"c = {c:.4f};  max ||K1||_1 = {best1:.4f};  max ||K2||_1 = {best2:.4f};  max ||K2||_1 / E = {best2E:.4f}")
print(f"so the constant C in ||mu|| <= C M is at most about ||K1|| ||K2|| / c^2 = {best1 * best2 / c ** 2:.2f} for this chi (sampled)")
