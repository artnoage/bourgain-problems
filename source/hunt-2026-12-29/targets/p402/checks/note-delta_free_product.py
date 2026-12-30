"""Test of 9.3: exponent of W_u, continuity, exponent of a free product with one more small reflection,
completion to a prescribed exponent, and an independent check by the Poincare series (matrices in O(3,1))."""
import numpy as np
from refl import ps, W, check


def delta(cen, rad, eps=2e-4):
    return ps(cen, rad, eps)[0]


print("A. delta(W_u), u in (0, pi/3); two mesh sizes")
for k in [0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 0.9, 0.95]:
    u = k * np.pi / 3
    c, r = W(u)
    print("  u/(pi/3)=%.2f  %.8f  %.8f" % (k, delta(c, r, 1e-2), delta(c, r, 1e-3)))


def lorentz_reflection(c, r):
    """reflection of R^{3,1} (form x1^2+x2^2+x3^2-x4^2) in the plane bounded by the circle |z-c|=r"""
    n = np.array([c.real, c.imag, (abs(c) ** 2 - r ** 2 - 1) / 2, (abs(c) ** 2 - r ** 2 + 1) / 2]) / r
    J = np.diag([1, 1, 1, -1.0])
    assert abs(n @ J @ n - 1) < 1e-9
    return np.eye(4) - 2 * np.outer(n, n @ J)


def poincare(cen, rad, depth):
    """a_n(s)=sum_{|w|=n} e^{-s d(o, w o)}; returns the exponent for which a_{n+1}=a_n at the last level"""
    G = [lorentz_reflection(c, r) for c, r in zip(cen, rad)]
    o = np.array([0, 0, 0, 1.0])
    vec = [(None, o)]
    lev = {i: np.array([G[i] @ o]) for i in range(len(G))}     # words written as i w', orbit points
    d = []
    for n in range(depth):
        ch = np.concatenate([lev[i][:, 3] for i in lev])
        d.append(np.arccosh(ch))
        lev = {i: np.concatenate([lev[j] for j in lev if j != i]) @ G[i].T for i in lev}
    a, b = d[-2], d[-1]
    lo, hi = 0.0, 2.0
    for _ in range(80):
        s = (lo + hi) / 2
        if np.exp(-s * b).sum() > np.exp(-s * a).sum(): lo = s
        else: hi = s
    return (lo + hi) / 2


print("B. McMullen's algorithm against the ratio test for the Poincare series")
c, r = W(0.6 * np.pi / 3)
print("  W_u, u=0.6 pi/3:      ", delta(c, r, 1e-3), poincare(c, r, 14))
c4, r4 = np.append(c, 0.9 + 2.2j), np.append(r, 0.35)
print("  with a fourth ball:   ", delta(c4, r4, 1e-3), poincare(c4, r4, 12), " min. gap", round(check(c4, r4), 3))

print("C. free product with the inversion in B(0.9+2.2i, t), t -> 0")
s0 = delta(c, r, 1e-3)
for t in [0.35, 0.1, 3e-2, 1e-2, 3e-3, 1e-3, 1e-4]:
    s = delta(np.append(c, 0.9 + 2.2j), np.append(r, t), min(1e-3, t / 20))
    print("  t=%.4f  delta=%.8f  delta-delta(W_u)=%.3e  (/t^{2 delta}: %.3f)" % (t, s, s - s0, (s - s0) / t ** (2 * s0)))

print("D. completion: prescribed delta=0.7 (Lemma 16)")
lo, hi = 0.0, 1.0
for _ in range(40):
    m = (lo + hi) / 2
    if delta(*W(m * np.pi / 3), 1e-2) < 0.69: lo = m
    else: hi = m
c, r = W(lo * np.pi / 3)
s0 = delta(c, r, 1e-3)
lo, hi = 1e-6, 0.5
for _ in range(40):
    t = (lo + hi) / 2
    if delta(np.append(c, 0.9 + 2.2j), np.append(r, t), min(2e-3, t / 10)) < 0.7: lo = t
    else: hi = t
print("  delta(W_u)=%.6f, t=%.6f, delta=%.8f" % (s0, t, delta(np.append(c, 0.9 + 2.2j), np.append(r, t), min(1e-3, t / 20))))
