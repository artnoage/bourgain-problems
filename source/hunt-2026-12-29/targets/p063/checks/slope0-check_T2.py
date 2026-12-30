"""Sanity check of the formulas in test T2 (symmetric fat Cantor set). Not part of a proof."""
import numpy as np
from fractions import Fraction as Fr
# exact: offsets l_k = 2^-k(|E| + c1 r^k), recurrence (2S-11)(S-2)(9S-20) x = 0 for x_k = lam (2/11)^k + mu l_k
c, r, th = Fr(1, 10), Fr(9, 10), Fr(11, 2)
E = 1 - c / 2 * r / (1 - r)
L = [Fr(1)]
ell = [None]
for k in range(1, 40):
    g = c * Fr(1, 2**k) * r**k
    Lk = (L[-1] - g) / 2
    ell.append(L[-1] - Lk)
    L.append(Lk)
c1 = c / 2 * (2 - r) / (1 - r)
print("|E| =", float(E), " offsets formula exact:", all(ell[k] == Fr(1, 2**k) * (E + c1 * r**k) for k in range(1, 40)))
lam, mu = Fr(12345677, 3), Fr(-98765, 7)
x = {k: lam / th**k + mu * ell[k] for k in range(1, 40)}
def shift(a, b, x):  # (aS - b)x, (Sx)_k = x_{k-1}
    return {k: a * x[k - 1] - b * x[k] for k in x if k - 1 in x}
y = shift(2, 11, shift(1, 2, shift(9, 20, x)))
print("recurrence annihilates x:", all(v == 0 for v in y.values()))
print("(theta-2)(9 theta-20) =", (th - 2) * (9 * th - 20))
# product formula against direct integration over the stage-K intervals
K = 12
el = np.array([float(e) for e in ell[1:K + 1]])
b = float(1 / th) ** np.arange(1, K + 1)
eps = np.array([[(j >> (K - 1 - i)) & 1 for i in range(K)] for j in range(2**K)])
Y, P = eps @ el, eps @ b
w = float(L[K])
for la, m in ((3.3, -1.2), (44.0, -2.0), (242.0, 5.5)):
    direct = abs(np.sum(np.exp(2j * np.pi * (la * P + m * Y))) * (np.exp(2j * np.pi * m * w) - 1) / (2j * np.pi * m))
    prod = 2**K * w * np.prod(np.abs(np.cos(np.pi * (la * b + m * el)))) * abs(np.sinc(m * w))
    print(f"lam={la}, mu={m}: direct {direct:.6f}, product {prod:.6f}")
