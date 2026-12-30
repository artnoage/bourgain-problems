"""Lemma 6.1 with the explicit constants 30 and 2: random and clustered zero sets.
f = c * prod (z - zeta_j) * exp(q(z)); Xi := smallest admissible constant (>=1)."""
import numpy as np

rng = np.random.default_rng(1)
circ = np.exp(2j * np.pi * np.arange(4000) / 4000)
worst = -np.inf
worst_sharp = -np.inf
for trial in range(3000):
    m = rng.integers(1, 30)
    kind = rng.integers(0, 4)
    if kind == 0:
        z = np.sqrt(rng.random(m)) * np.exp(2j * np.pi * rng.random(m))
    elif kind == 1:
        z = (rng.random(m) - 0.5) / 4 + 0j
    elif kind == 2:
        z = 0.125 * (rng.random() - 0.5) * 2 + 1e-3 * rng.standard_normal(m) + 0j
    else:
        z = np.repeat(0.25 * (rng.random(3) - 0.5), 10)[:m] + 0j
        m = len(z)
    q = rng.standard_normal(4) + 1j * rng.standard_normal(4)
    pw = lambda x: q[0] * x + q[1] * x ** 2 + q[2] * x ** 3 + q[3] * x ** 4
    lf = lambda x: np.sum(np.log(np.abs(x[:, None] - z[None, :]) + 1e-300), axis=1) + np.real(pw(x))
    top = lf(circ).max()
    # fine grid on [-1/8,1/8], refined near real zeros
    g = np.linspace(-0.125, 0.125, 20001)
    vals = lf(g + 0j)
    bot = vals.max()
    Xi = max(1.0, 0.5 * (top - bot))
    shift = -(top + bot) / 2
    vals = vals + shift
    # log of exceptional measure as function of K
    for K in (1.0, 1.5, 2.0, 3.0):
        meas = np.mean(vals < -30 * K * Xi) * 0.25
        if meas > 0:
            worst = max(worst, np.log(meas) - np.log(2 * np.exp(-K)))
        meas3 = np.mean(vals < -3 * K * Xi) * 0.25
        if meas3 > 0:
            worst_sharp = max(worst_sharp, np.log(meas3) - np.log(2 * np.exp(-K)))
print("max over trials of log(measure)-log(2e^-K) with constant 30:", worst, "(-inf: never a grid point)")
print("same with constant 3 instead of 30 (for information):", worst_sharp)
