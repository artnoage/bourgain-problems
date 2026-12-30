"""Test of Theorem 1 on a reflection group with three balls centred on the real line and one ball off the line.
delta = exponent of the group, s = exponent of the subgroup whose limit set lies on the line.
(A) mu(r-neighbourhood of the line) against r^{delta-s};
(B) A(T) = mean of |mu^(t e_2)| over t in [0,T], against T^{-(delta-s)};
(C) sup of |mu^| over T<=|xi|<2T in the normal and in other directions."""
import numpy as np
from refl import ps, check

rng = np.random.default_rng(1)


def ft(x, m, t, chunk=2000):
    out = np.empty(len(t), complex)
    for i in range(0, len(t), chunk):
        out[i:i + chunk] = np.exp(1j * np.outer(t[i:i + chunk], x)) @ m
    return out


def run(cen, rad, label, eps=1e-6):
    print("==", label, " min gap %.3f" % check(cen, rad))
    s = ps(cen[:3], rad[:3], 1e-5)[0]
    d, C, R, m = ps(cen, rad, eps)
    print("   s=%.6f  delta=%.6f  delta-s=%.6f  cells %d" % (s, d, d - s, len(C)))
    y = np.abs(C.imag)
    print("(A)  r, mu(|y|<=r), ratio to r^(delta-s)")
    for k in range(2, 17, 2):
        r = 2.0 ** -k
        v = m[y <= r].sum()
        print("     2^-%-2d  %.5f  %.4f" % (k, v, v / r ** (d - s)))
    print("(B,C)  T, A(T), A(T)T^(delta-s), sup normal, sup tangential, sup diagonal")
    T = 2.0 ** np.arange(3, 18)
    acc, tot = 0.0, 0.0
    t0 = rng.random(400) * T[0]
    acc = np.abs(ft(C.imag, m, t0)).mean() * T[0]
    for T1 in T:
        t = T1 * (1 + rng.random(1500))
        n = np.abs(ft(C.imag, m, t))
        h = np.abs(ft(C.real, m, t))
        q = np.abs(ft((C.real + C.imag) / np.sqrt(2), m, t))
        acc += n.mean() * T1
        A = acc / (2 * T1)
        print("     2^%-2d  %.5f  %.4f   %.4f  %.4f  %.4f" % (np.log2(2 * T1), A, A * (2 * T1) ** (d - s), n.max(), h.max(), q.max()))


run(np.array([-2.2, 0, 2.2, 0.9 + 2.2j]), np.array([1, 1, 1, 0.35]), "off-line ball radius 0.35")
run(np.array([-2.2, 0, 2.2, 0.9 + 2.2j]), np.array([1, 1, 1, 0.02]), "off-line ball radius 0.02")
