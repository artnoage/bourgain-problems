#!/usr/bin/env python3
"""Independent check of the exponents in Lemma 8.1 by brute force over the positions and the sizes of the letters.

All quantities are exponents divided by x = m_n (so x = 1, x^- = 1/(1+mu)); additive constants and log r are dropped.
A letter j has  om = q log2<j> / x in [0, 3x']  and  al = -log2(a_j)/x >= nu x^-  (weak at n-1), nu = 0.99 or 0.98999.
Nothing from the text of the proof (Phi, beta, lambda) is used; only the definitions of the units and of close modes:
  close at time y (y = x' or 1)  <=>  al <= (1.2+g) y + om ;  close modes have om <= 2e-7 y  ((5.3)).
  unit exponent U(y): close (1.2+2g) y + om ;  far min(1.2 y + om, 2.4 y).
A k-letter gains  (1/2)[min(U(1),al) - min(U(x'),al)]  (absolute size max(unit, a_j)^{1/2}).
Loss: U_h(1) - max_A U(x')  for the mode h of minimal unit, only if h is in supp k.
"""
import numpy as np
from fractions import Fraction as F

mu = 1e-3; g = 1e-4
xm = 1 / (1 + mu)

def tables(xp, nu, nom=1501, nal=2001):
    om = np.unique(np.concatenate([np.linspace(0, 3 * xp, nom), [0, 1e-7 * xp, 2e-7 * xp, 1.2 * xp],
                                   np.clip([1.2, 2.4 - nu * xm, 1.2 - 0.0], 0, 3 * xp)]))
    al = np.unique(np.concatenate([np.linspace(nu * xm, 3.0, nal), [(1.2 + g) * xp, (1.2 + g), 1.2, 2.4, 2.4 * xp, nu * xm]]))
    al = al[al >= nu * xm - 1e-15]
    O, Al = np.meshgrid(om, al, indexing="ij")
    def unit(y):
        close = Al <= (1.2 + g) * y + O
        # close modes exist only for om <= 2e-7 y, by (5.3); other combinations are impossible
        bad = close & (O > 2e-7 * y + 1e-15)
        U = np.where(close, (1.2 + 2 * g) * y + O, np.minimum(1.2 * y + O, 2.4 * y))
        return U, close, bad
    U1, c1, b1 = unit(xp)
    U2, c2, b2 = unit(1.0)
    ok = ~(b1 | b2) & ~(c1 & ~c2)
    gain = 0.5 * (np.minimum(U2, Al) - np.minimum(U1, Al))
    return om, O, Al, U1, U2, gain, ok

def best(xp, nu):
    om, O, Al, U1, U2, gain, ok = tables(xp, nu)
    G = np.where(ok, gain, np.inf)
    gmin = G.min()                               # smallest gain of a letter without restriction
    e1 = -2.385 * xp - 6 * gmin                  # cases (1), (2): nothing lost, six letters
    # case (3), |k_h| >= 2 : two letters of the mode h
    loss = np.where(ok, U2 - U1, -np.inf)
    e2a = (-2.385 * xp + loss - 2 * gain - 4 * gmin)[ok].max()
    # case (3), |k_h| = 1 : letter h, and a letter h' with om' >= om_h ; U_{n'}(A) >= max of both units
    gom = G.min(axis=1)                          # best gain for a given position
    tail = np.minimum.accumulate(gom[::-1])[::-1]
    pair = (loss - gain).max(axis=1, where=ok, initial=-np.inf) - tail
    e2b = -2.385 * xp + pair.max() - 4 * gmin
    return e1, max(e2a, e2b)

for nu in (0.99, 0.98999):
    grid = np.concatenate([np.linspace(0.001, xm, 401), np.linspace(0.8, 0.85, 201), [nu * xm / 1.2]])
    r = [(best(float(xp), nu), float(xp)) for xp in grid]
    m1 = max(r, key=lambda t: t[0][0]); m2 = max(r, key=lambda t: t[0][1])
    print(f"nu={nu}: max E1 = {m1[0][0]:.6f} at x'={m1[1]:.4f};  max E2 = {m2[0][1]:.6f} at x'={m2[1]:.4f}"
          f"   -> quasi-norm exponents {m1[0][0]/10:.6f}, {m2[0][1]/10:.6f}  (needed: <= -0.1753)")
