"""First moment for a box of length n and I=(E0, E0+L/n]: n*DeltaN + R(a)-R(b) (Lemma 6.1, n large) against the simulated means."""
import numpy as np
from common import *

q = (np.arange(4_000_000) + .5) / 4_000_000
sim = {(0.7, -0.3): {500: (0.8852, 1.2012), 2000: (0.8719, 1.2377), 8000: (0.8685, 1.2200), 32000: (0.8680, 1.2144)},
       (0.4, 0.5): {500: (0.8225, 1.1517), 2000: (0.8223, 1.1514), 8000: (0.8236, 1.1519)}}


def R(L):
    y = np.interp(q, L.h, L.x)               # Y ~ sigma, X = pi/2 - Y ~ nu
    return L.rho(PI / 2 - y).mean()


for (lam, E0), d in sim.items():
    for n, m in d.items():
        Ls = [Law(lam, E0 + x / n, M=2 ** 19) for x in (0, 5, 12)]
        Ns = [L.N()[0] for L in Ls]
        Rs = [R(L) for L in Ls]
        out = [(n * (Ns[i + 1] - Ns[i]), Rs[i] - Rs[i + 1]) for i in (0, 1)]
        print(f"lam={lam} E0={E0} n={n}: " + "; ".join(
            f"n dN={a:.4f} boundary={b:+.4f} sum={a+b:.4f} simulated={s:.4f}" for (a, b), s in zip(out, m)))
