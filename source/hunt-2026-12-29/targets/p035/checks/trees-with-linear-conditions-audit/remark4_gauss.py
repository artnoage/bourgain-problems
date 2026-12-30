# Remark 4, Gaussian variables: one root, m children, W = J(l_2^n), J a = (<a,u_j>)_j with a symmetric system of unit vectors u_j.
# y_i = the functional x -> i-th coordinate of a (a = J^{-1} of the increments).  Both sides of (H).
import numpy as np, warnings, itertools
warnings.filterwarnings('ignore')
from trees import *

def dirs(n, m):
    if n == 2:
        t = np.arange(m) * 2 * np.pi / m
        return np.column_stack([np.cos(t), np.sin(t)])
    # n = 3: symmetric system from a Fibonacci half sphere
    k = m // 2
    i = np.arange(k) + .5
    z = i / k
    ph = np.pi * (1 + 5 ** .5) * i
    U = np.column_stack([np.sqrt(1 - z * z) * np.cos(ph), np.sqrt(1 - z * z) * np.sin(ph), z])
    return np.vstack([U, -U])

def rhs_gauss3(B, y, K=26):
    z, w = np.polynomial.legendre.leggauss(K); z = (z + 1) / 2; w = w / 2
    ph = (np.arange(2 * K) + .5) * np.pi / K
    s = 0
    for zz, ww in zip(z, w):
        r = np.sqrt(1 - zz * zz)
        s += ww * np.mean([qnorm(B, y @ np.array([r * np.cos(p), r * np.sin(p), zz]))[0] for p in ph])
    return np.sqrt(8 / np.pi) * s

print('%2s %5s %10s %10s %10s %12s %14s %10s' % ('n', 'm', 'lhs', 'Gauss', 'ratio', 'n/E|g|', 'frak d', 'sqrt(d)'))
for n, ms in [(2, [8, 16, 64]), (3, [32, 128, 400])]:
    for m in ms:
        U = dirs(n, m); T = Tree([list(range(1, m + 1))] + [[] for _ in range(m)], [0]); W = {0: U}
        B = basis(T, W)
        # functional a_i: a = (U^T U)^{-1} U^T (x(children)-x(root))
        P = np.linalg.pinv(U)             # n x m
        Y = np.zeros((T.N, n)); Y[1:, :] = P.T; Y[0, :] = -P.sum(axis=1)
        L, _ = lhs(B, Y)
        G = rhs_gauss2(B, Y, 200) if n == 2 else rhs_gauss3(B, Y, 12)
        Eg = np.sqrt(np.pi / 2) if n == 2 else np.sqrt(8 / np.pi)
        d = min(1 + np.log(m), 1 + n)
        print('%2d %5d %10.5f %10.5f %10.5f %12.5f %14.4f %10.4f' % (n, m, L, G, L / G, n / Eg, d, np.sqrt(d)), flush=True)
