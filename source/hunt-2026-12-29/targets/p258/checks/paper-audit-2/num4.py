"""Proposition 4.2 numerically: measure of {E in I : R_E(x+K^m) < G R_E(x)} for one barrier (evidence only)."""
import numpy as np
from sympy import mobius

rng = np.random.default_rng(7)


def run(K, m, left, npts, lam=1.0):
    x = len(left)
    V = np.zeros(x + K**m + 2)
    V[1:x + 1] = left
    for i in range(1, m + 1):
        V[x + K**i] = lam * rng.choice([-1.0, 1.0])
    E = np.linspace(-1.8, 1.8, npts); dE = E[1] - E[0]
    p0 = np.zeros_like(E); p1 = np.ones_like(E); s = np.zeros_like(E); sx = np.zeros_like(E)
    for n in range(1, x + K**m + 1):
        p0, p1 = p1, (E - V[n]) * p1 - p0
        if n % 8 == 0 or n == x or n == x + K**m:
            r = np.hypot(p0, p1); p0 /= r; p1 /= r; s += np.log(r)
        if n == x:
            sx = s.copy()
    g = s - sx
    return dE * np.count_nonzero(g < 0), dE * np.count_nonzero(g < 0.05 * m), g.mean() / m


mu = [float(mobius(n)) for n in range(1, 61)]
lefts = {"mu(1..60)": mu, "random": list(rng.choice([-2.0, 0.0, 2.0], size=60))}
for lam in (1.0, 2.0):
    for name, left in lefts.items():
        for K, ms in ((12, (1, 2, 3, 4)),):
            for m in ms:
                loss, small, mean = run(K, m, left, 250_001 if m < 4 else 400_001, lam)
                print(f"lam={lam} left={name:10s} K={K} m={m}: |gain<1|={loss:.3f} |log gain<0.05m|={small:.3f} (of 3.6), mean log gain per place={mean:.3f}")
