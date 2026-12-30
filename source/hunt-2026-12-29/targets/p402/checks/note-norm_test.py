"""Operator norms on L^2(mu) for groups with delta = 0.5 whose limit sets contain a Cantor set of dimension s on a line,
s -> delta.  Column 1: phase 2T log|x-y| (Theorem 6 asserts a decay exponent bounded below in terms of delta);
column 2: phase T<x,Ay> with A the rotation by 90 degrees (Theorem 4: exponent at most delta-s in the normalisation of L^2(mu))."""
import numpy as np
from refl import ps, check


def norm(K):
    v = np.ones(K.shape[1], complex) / np.sqrt(K.shape[1])
    l = 0
    for _ in range(300):
        w = K.conj().T @ (K @ v)
        l2 = np.linalg.norm(w)
        v = w / l2
        if abs(l2 - l) < 1e-8 * l2: break
        l = l2
    return np.sqrt(l2)


def solve(f, lo, hi, val, it=30):
    for _ in range(it):
        m = (lo + hi) / 2
        if f(m) < val: lo = m
        else: hi = m
    return (lo + hi) / 2


D = 0.5
line = np.array([-2.2, 0, 2.2])
for eta in [0.1, 0.03, 0.01, 0.003]:
    rho = solve(lambda r: ps(line, np.full(3, r), 1e-3)[0], 0.05, 1.09, D - eta)
    cen = np.append(line, 0.9 + 2.2j)
    t = solve(lambda t: ps(cen, np.append(np.full(3, rho), t), min(1e-3, t / 10))[0], 1e-5, 0.9, D)
    rad = np.append(np.full(3, rho), t)
    print("== s=%.4f  rho=%.5f  t=%.6f  gap %.3f" % (D - eta, rho, t, check(cen, rad)))
    for k in range(4, 13):
        T = 2.0 ** k
        d, C, R, m = ps(cen, rad, 0.2 / T)
        q = np.sqrt(m)
        X, Y = C[:, None], C[None, :]
        r = np.abs(X - Y)
        chi = np.clip((r - 0.2) / 0.2, 0, 1); chi = chi * chi * (3 - 2 * chi)
        with np.errstate(divide='ignore'):
            K1 = np.where(chi > 0, np.exp(2j * T * np.log(np.maximum(r, 1e-9))) * chi, 0) * q[:, None] * q[None, :]
        # <x,Ay> = x2*y1 - x1*y2
        K2 = np.exp(1j * T * (X.imag * Y.real - X.real * Y.imag)) * q[:, None] * q[None, :]
        n1, n2 = norm(K1), norm(K2)
        print("   T=2^%-2d N=%5d  hyperbolic %.4f (exp %.3f)   orthogonal phase %.4f (exp %.3f)"
              % (k, len(C), n1, -np.log(n1) / np.log(T), n2, -np.log(n2) / np.log(T)))

print("== crossing configuration: three balls centred on the real line near -2, three on 2+iR near 2; phase 2T log|x-y|")
for rho in [0.3, 0.45]:
    cen = np.array([-3, -2, -1, 2 + 1j, 2, 2 - 1j]); rad = np.full(6, rho)
    check(cen, rad)
    for k in range(4, 13):
        T = 2.0 ** k
        d, C, R, m = ps(cen, rad, 0.2 / T)
        q = np.sqrt(m)
        r = np.abs(C[:, None] - C[None, :])
        chi = np.clip((r - 0.2) / 0.2, 0, 1); chi = chi * chi * (3 - 2 * chi)
        K1 = np.where(chi > 0, np.exp(2j * T * np.log(np.maximum(r, 1e-9))) * chi, 0) * q[:, None] * q[None, :]
        n1 = norm(K1)
        print("   rho=%.2f delta=%.4f T=2^%-2d N=%5d  hyperbolic %.4f (exp %.3f)" % (rho, d, k, len(C), n1, -np.log(n1) / np.log(T)))
