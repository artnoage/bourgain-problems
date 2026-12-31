"""Key identity of the second derivation of Lemma 28.3, tested for a periodic omega'=p/q (then both sides are finite sums).
 T1(s) = (1/(q lam)) int_0^1 { Tr (E-H_zeta)^{-1} - Tr (E-G_zeta)^{-1} } d zeta        (E=f(k)+s/lam)
 T2(s) = (1/q) d/ds log Lambda(s),  Lambda = eigenvalue of X_s^{(q)} of modulus > 1
Claim: T1 - T2 is holomorphic near the real axis and REAL on it, although Im T1 -> -pi*density, Im T2 -> 2 pi rho'."""
import numpy as np
from math import pi
from exact_cocycle import *
from test_count import make, v1, f1, v3, f3, golden

def fibre_blocks(mod, t, p, q, W, z):
    H = H_zeta(mod, t, p, q, z, W)
    L = H.shape[0]
    d = np.array([(i % (2 * W + 1)) - W for i in range(L)])
    return H, np.where(d != 0)[0]

def T1(mod, t, p, q, s, W=3, nz=400):
    lam = mod.lam
    E = lam * mod.f(0) + s / lam
    tot = 0
    for z in (np.arange(nz) + 0.5) / nz:
        H, off = fibre_blocks(mod, t, p, q, W, z)
        ev = np.linalg.eigvalsh(H)
        eg = np.linalg.eigvalsh(H[np.ix_(off, off)])
        tot += np.sum(1 / (E - ev)) - np.sum(1 / (E - eg))
    return tot / nz / (q * lam)

def logLam(mod, t, p, q, s, W=3, J=2):
    omp = p / q
    xs = [t + i * omp for i in range(q)]
    s = complex(s)
    Nj = N_rows(mod, s, xs, omp, J, W=W, pad=2)
    u, w, X, it = fixed_point(mod, s, xs, omp, Nj)
    P = np.eye(2, dtype=complex)
    for i in range(q):
        P = X[i] @ P
    ev = np.linalg.eigvals(P)
    return ev[np.argmax(np.abs(ev))], P

def T2(mod, t, p, q, s, h=1e-4):
    a, _ = logLam(mod, t, p, q, s + h)
    b, _ = logLam(mod, t, p, q, s - h)
    return np.log(a / b) / (2 * h) / q

for name, mod, p, q, t, s0s in (("general v, eta=.4/lam^2", make(v1, f1, golden, 80., 0.4), 2, 3, 0.2137, (1.25, 1.3, 1.35)),
                                ("general v, eta=0", make(v1, f1, golden, 80., 0.0), 5, 8, 0.4, (0.9, 1.0, 1.6)),
                                ("cos u=2.5", make(v3, f3, golden, 80., 0.0), 5, 8, 0.11, (0.55, 1.0))):
    for s0 in s0s:
        row = []
        for eps in (0.08, 0.04, 0.02):
            a, b = T1(mod, t, p, q, s0 + 1j * eps, nz=1500 if eps < 0.03 else 600), T2(mod, t, p, q, s0 + 1j * eps)
            row.append("eps=%.2f: T1=%.5f%+.5fi T2=%.5f%+.5fi Im(T1-T2)/eps=%.4f" % (eps, a.real, a.imag, b.real, b.imag, (a - b).imag / eps))
        print(name, "q=%d s0=%.2f" % (q, s0)); [print("    ", r) for r in row]
