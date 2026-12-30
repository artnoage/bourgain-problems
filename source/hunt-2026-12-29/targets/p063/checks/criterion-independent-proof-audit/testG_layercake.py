"""
Test G: scalar inequality behind my second derivation of Lemma 4.
a, b >= 0 non-increasing on (0,inf), INT t a(t)^2 dt = INT r b(r)^2 dr = 1/2, theta, C1 > 0, K >= 1:
   I := INT INT min(theta a(t) b(r), 2 C1 a(t)^2, 2 C1 b(r)^2) dt dr  <=  theta log K + 2 C1 / K.
Step functions: on cells of a geometric grid a and b are constant, so the double integral is a finite exact sum.
"""
import numpy as np

rng = np.random.default_rng(11)
worst = 0.0
for trial in range(4000):
    n = rng.integers(2, 60)
    L = rng.uniform(0.5, 12)
    t = np.exp(np.sort(rng.uniform(-L, L, n)))
    r = np.exp(np.sort(rng.uniform(-L, L, n)))
    dt, dr = np.diff(np.concatenate([[0], t])), np.diff(np.concatenate([[0], r]))

    def make(x, dx):
        kind = rng.integers(3)
        if kind == 0:
            v = 1 / x * np.exp(rng.normal(0, .1, len(x)))      # near-extremal 1/t profile
        elif kind == 1:
            v = rng.exponential(size=len(x)) / x
        else:
            v = rng.exponential(size=len(x))
        v = np.maximum.accumulate(v[::-1])[::-1]               # non-increasing
        lo = x - dx
        return v / np.sqrt(np.sum(v * v * (x * x - lo * lo) / 2) * 2)

    a, b = make(t, dt), make(r, dr)
    C1 = 1.0
    theta = np.exp(rng.uniform(-9, np.log(2.0)))
    M = np.minimum(theta * np.outer(a, b), 2 * C1 * np.minimum.outer(a * a, b * b))
    I = dt @ M @ dr
    Ks = np.geomspace(1, 1e6, 600)
    bound = np.min(theta * np.log(Ks) + 2 * C1 / Ks)
    assert I <= bound * (1 + 1e-9), (I, bound)
    worst = max(worst, I / bound)
print("no violation; largest ratio I / bound =", worst)
