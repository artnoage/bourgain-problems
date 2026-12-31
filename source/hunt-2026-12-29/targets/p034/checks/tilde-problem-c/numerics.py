"""Sanity checks for the audit of NOTE-TILDE-PROBLEM (not proofs)."""
import itertools
import math
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull, HalfspaceIntersection

rng = np.random.default_rng(20261231)


def polytope_volume(normals, rhs):
    """Volume of {x : normals x <= rhs}; 0 if empty or flat."""
    d = normals.shape[1]
    norms = np.linalg.norm(normals, axis=1)
    res = linprog(np.r_[np.zeros(d), -1.0], A_ub=np.c_[normals, norms], b_ub=rhs,
                  bounds=[(None, None)] * d + [(None, None)], method="highs")
    if res.status != 0 or res.x[-1] <= 1e-9:
        return 0.0
    hs = HalfspaceIntersection(np.c_[normals, -rhs], res.x[:d])
    return ConvexHull(hs.intersections).volume


def check_35(q, A, trials=400):
    """(3.5): vol K(g_0..g_3) <= vol K_0 for mean-zero g_j on Z_q, n = len(A), and the average over translates."""
    H = np.arange(q)
    chi = np.array([[np.exp(2j * np.pi * a * h / q) for a in A] for h in H])
    rows = []
    for j in range(4):
        w = (1j ** j) * chi
        rows.append(np.c_[w.real, -w.imag])
    normals = np.vstack(rows)
    s = 1.0
    v0 = polytope_volume(normals, np.full(4 * q, s))
    worst = 0.0
    for t in range(trials):
        scale = rng.choice([0.05, 0.3, 0.8, 1.5])
        g = rng.normal(size=(4, q)) * scale
        g -= g.mean(axis=1, keepdims=True)
        v = polytope_volume(normals, s + g.reshape(-1))
        worst = max(worst, v / v0)
    return v0, worst


print("A. (3.5): largest vol K(g)/vol K_0 found (must be <= 1)")
for q, A in [(3, [1, 2]), (4, [1, 2]), (5, [1, 2]), (5, [1, 4]), (6, [1, 3])]:
    v0, w = check_35(q, A)
    print(f"   Z_{q}, A={A}: vol K_0={v0:.4f}, max ratio={w:.6f}")

print("B. probability that a random (m-1)-subspace of F_p^M contains a given v (exact count vs formula)")


def gauss(n, k, p):
    num = den = 1
    for i in range(k):
        num *= p ** (n - i) - 1
        den *= p ** (i + 1) - 1
    return Fraction(num, den)


ok = True
for p in (2, 3, 5, 7):
    for m in range(2, 8):
        for M in (m, m + 1):
            exact = gauss(M - 1, m - 2, p) / gauss(M, m - 1, p)
            formula = Fraction(p ** (m - 1) - 1, p ** M - 1)
            ratio = Fraction(p ** (m + 1) - 1, p ** (m - 1) - 1)
            ok &= exact == formula and ratio <= p * p + p + 1
print("   all equal, and (p^{m+1}-1)/(p^{m-1}-1) <= p^2+p+1:", ok)

print("C. mean of m(omega z), |z|=1, against sin(pi/p)/(pi/p) and 2/pi")
th = (np.arange(200000) + 0.5) / 200000 * 2 * np.pi
for p in (2, 3, 5, 7):
    vals = np.max([np.cos(th + 2 * np.pi * k / p) for k in range(p)], axis=0).mean()
    print(f"   p={p}: {vals:.8f}  {math.sin(math.pi / p) / (math.pi / p):.8f}  2/pi={2 / math.pi:.8f}")

print("D. K_b^E = (R_b - i R_ib)/2 on U_p^3, tau=0.37, random b: integrals against characters")
for p in (2, 3, 5):
    tau = 0.37
    b = np.exp(2j * np.pi * rng.random(3))
    pts = list(itertools.product(range(p), repeat=3))
    z = np.exp(2j * np.pi / p * np.array(pts))

    def R(bb):
        return np.prod(1 + 2 * tau * np.real(bb[None, :] * z.conj()), axis=1)

    K = 0.5 * (R(b) - 1j * R(1j * b))
    err1 = err2 = big = 0.0
    for n in itertools.product(range(p), repeat=3):
        if n == (0, 0, 0):
            continue
        val = np.mean(np.prod(z ** np.array(n), axis=1) * K)
        supp = [i for i in range(3) if n[i]]
        if len(supp) == 1 and n[supp[0]] == 1:
            err1 = max(err1, abs(val - tau * b[supp[0]]))
        elif p > 2 and len(supp) == 1 and n[supp[0]] == p - 1:
            err2 = max(err2, abs(val))
        else:
            big = max(big, abs(val))
    print(f"   p={p}: |int g K - tau b_g|<={err1:.1e}, |int (-g) K|<={err2:.1e}, "
          f"others<={big:.4f} (2 tau^2={2 * tau ** 2:.4f}), ||K||_1={np.mean(abs(K)):.4f}, min R={min(R(b).min(), R(1j * b).min()):.4f}")


def fwht(a):
    a = np.array(a, dtype=float)
    h = 1
    n = a.shape[-1]
    while h < n:
        a = a.reshape(a.shape[:-1] + (-1, 2 * h)) if False else a
        for i in range(0, n, 2 * h):
            x = a[i:i + h].copy()
            y = a[i + h:i + 2 * h].copy()
            a[i:i + h] = x + y
            a[i + h:i + 2 * h] = x - y
        h *= 2
    return a


print("E. finite form of (T) over F_2: random A, |A|=n in F_2^8, S=A and S=A u (A+psi): "
      "max of int p dsigma, p = +-sum/||.||, |sigma^|<=delta on S (LP, best of 6 sign choices)")
m = 8
N = 2 ** m
par = np.array([[bin(a & b).count("1") & 1 for b in range(N)] for a in range(N)])
W = 1 - 2 * par
for delta in (0.05, 0.2):
    for n in (8, 16, 32, 64, 128, 255):
        if n == 8:
            A = np.array([1 << i for i in range(8)])
        else:
            A = rng.choice(np.arange(1, N), size=n, replace=False)
        psi = int(rng.integers(1, N))
        out = []
        for S in (A, np.setdiff1d(np.union1d(A, A ^ psi), [0])):
            best = 0.0
            for _ in range(6):
                eps = rng.choice([-1, 1], size=n)
                P = eps @ W[A]
                nor = np.abs(P).max()
                Aub = np.r_[W[S], -W[S]]
                res = linprog(-P / nor, A_ub=Aub, b_ub=np.full(2 * len(S), delta), A_eq=np.ones((1, N)), b_eq=[1.0],
                              bounds=[(0, None)] * N, method="highs")
                best = max(best, -res.fun)
            out.append(best)
        print(f"   delta={delta}: n/m={n / m:6.2f}  S=A: {out[0]:.4f}   S=A u (A+psi): {out[1]:.4f}")

print("F. Gibbs measure exp(beta p)/Z, p=sum eps_g g, random A in F_2^14, beta=0.7 sqrt(m/n)")
m = 14
N = 2 ** m
for D in (1, 2, 4, 8, 16, 32, 64):
    n = D * m
    A = np.array([1 << i for i in range(m)]) if D == 1 else rng.choice(np.arange(1, N), size=n, replace=False)
    c = np.zeros(N)
    c[A] = rng.choice([-1, 1], size=n)
    P = fwht(c)
    beta = 0.7 * math.sqrt(m / n)
    w = np.exp(beta * P)
    w /= w.sum()
    s = fwht(w)
    off = np.setdiff1d(np.arange(1, N), A)
    print(f"   D={D:3d}: int p dsigma/||p||={(w @ P) / np.abs(P).max():.3f}  max|s^| on A={np.abs(s[A]).max():.3f}  "
          f"max|s^| off A={np.abs(s[off]).max():.3f}  rms off A={np.sqrt(np.mean(s[off] ** 2)):.4f}")

print("G. E+F, n=8 (Sylvester matrix): p = n^{-3/2} sum H_ij x_i y_j; y_j = sgn((Hx)_j) kept with prob (1+eta)/2, eta=1/2")
n = 8
Had = np.array([[1]])
while Had.shape[0] < n:
    Had = np.block([[Had, Had], [Had, -Had]])
X = np.array(list(itertools.product((1, -1), repeat=n)))
L = X @ Had
sg = np.sign(L)
sg[sg == 0] = 0
eta = 0.5
best = 0.0
for T in range(1, 2 ** n):
    idx = [j for j in range(n) if T >> j & 1]
    f = np.prod(sg[:, idx], axis=1) * eta ** len(idx)
    co = np.abs(fwht(f)) / 2 ** n
    best = max(best, co.max())
val = eta * np.mean(np.abs(L).sum(axis=1)) / n ** 1.5
print(f"   int p dnu={val:.4f}; largest nontrivial coefficient of nu={best:.4f} (goes to 0 like n^(-1/2))")
