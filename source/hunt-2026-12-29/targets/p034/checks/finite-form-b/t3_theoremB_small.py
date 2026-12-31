"""Numerical look at Theorem B / Lemma 4.4 in small cases (full group, dim V + m <= 20).

For given independent sets C_j' in V of size D and signs eps we compute
   delta_eff = max_{chi != 0} |hat nu(chi)|,  split by |J| = 1 and |J| >= 2,
   int p dnu = kappa_D * m (checked),  ||p||_inf (exact maximum),  ratio = int p dnu / ||p||_inf
and compare the ratio with (1/5)(1+2 dim V/m)^{-1/2}.
Structures of the C_j':
   'random'     independent random D-sets in V
   'same'       all C_j' equal, random signs        (grid)
   'hadamard'   all C_j' equal, Hadamard signs      (grid, Lemma 4.2; only m = D = power of 2)
   'same+'      all C_j' equal, all signs +1
   'translates' C_j' = z_j + C (as far as independent)
"""
import math, random
import numpy as np

rng = np.random.default_rng(7)


def rank(vs):
    basis = {}
    r = 0
    for v in vs:
        v = int(v)
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                r += 1
                break
    return r


def fwht(a):
    n = len(a)
    h = 1
    a = a.copy()
    while h < n:
        a = a.reshape(-1, 2 * h)
        x = a[:, :h] + a[:, h:]
        y = a[:, :h] - a[:, h:]
        a = np.concatenate([x, y], axis=1).reshape(-1)
        h *= 2
    return a


def par(a):
    a = a.copy()
    for s in (16, 8, 4, 2, 1):
        a ^= a >> s
    return a & 1


def indep_set(k, D):
    while True:
        c = rng.choice(2 ** k - 1, size=D, replace=False) + 1
        if rank(c) == D:
            return [int(x) for x in c]


def hadamard(r):
    H = np.array([[1]])
    while H.shape[0] < r:
        H = np.block([[H, H], [H, -H]])
    return H


def run(kind, k, m, D):
    N = k + m
    if kind == "random":
        Cs = [indep_set(k, D) for _ in range(m)]
    elif kind == "translates":
        C = indep_set(k, D)
        Cs = []
        while len(Cs) < m:
            z = int(rng.integers(2 ** k))
            c = [x ^ z for x in C]
            if rank(c) == D:
                Cs.append(c)
    else:
        C = indep_set(k, D)
        Cs = [C] * m
    if kind == "hadamard":
        eps = hadamard(D)[:m]
    elif kind == "same+":
        eps = np.ones((m, D), dtype=int)
    else:
        eps = rng.choice([-1, 1], size=(m, D))
    kap = 0.5 * (1 + 1 / D) ** (-D / 2)
    ptsV = np.arange(2 ** k, dtype=np.int64)
    phi = []
    lin = []
    for j in range(m):
        z = np.ones(2 ** k, dtype=complex)
        s = np.zeros(2 ** k)
        for c, e in zip(Cs[j], eps[j]):
            ch = 1 - 2 * par(ptsV & c)
            z *= 1 + 1j * D ** -0.5 * e * ch
            s += e * ch
        phi.append(kap * z.imag)
        lin.append(D ** -0.5 * s)
    # ||p||_inf = max over V-point of sum_j |lin_j| (signs x_j free)
    pmax = np.abs(np.array(lin)).sum(axis=0).max()
    # coefficients: for each J subset, transform of prod phi_j on V.  Use full density on V x {+-1}^m.
    dens = np.ones((1, 2 ** k))
    for j in range(m):
        dens = np.concatenate([dens * (1 + phi[j]), dens * (1 - phi[j])], axis=0)
    # rows index = x-point (bit j <-> x_j)
    F = fwht(dens.reshape(-1)) / 2 ** N
    F = F.reshape(2 ** m, 2 ** k)
    sz = np.array([bin(i).count("1") for i in range(2 ** m)])
    assert abs(F[0, 0] - 1) < 1e-9
    d1 = np.abs(F[sz == 1]).max()
    d2 = np.abs(F[sz >= 2]).max() if m > 1 else 0
    d22 = np.abs(F[sz == 2]).max() if m > 1 else 0
    ipd = 0
    for j in range(m):
        # row index of x_j: rows were concatenated so that last j has the highest bit
        for c, e in zip(Cs[j], eps[j]):
            ipd += D ** -0.5 * e * F[1 << j, c]
    assert abs(ipd - kap * m) < 1e-9, (ipd, kap * m)
    bound = 0.2 * (1 + 2 * k / m) ** -0.5
    print(f"{kind:10s} dimV={k:2d} m={m:2d} D={D:2d}: max|J|=1 {d1:.4f} (<= {0.5*D**-0.5:.4f})  max|J|=2 {d22:.4f}  max|J|>=2 {d2:.4f}   "
          f"int p={ipd:.4f}  |p|={pmax:.4f}  ratio={ipd/pmax:.4f}  thmB={bound:.4f}")


for kind, k, m, D in [("random", 8, 4, 4), ("random", 8, 8, 8), ("random", 10, 10, 8), ("random", 10, 10, 10), ("random", 12, 6, 12), ("random", 14, 5, 14),
                      ("random", 16, 3, 16), ("random", 17, 3, 17), ("random", 18, 2, 18),
                      ("same", 8, 8, 8), ("same", 16, 3, 16), ("hadamard", 8, 8, 8), ("hadamard", 16, 3, 16), ("same+", 8, 8, 8), ("same+", 16, 3, 16),
                      ("translates", 8, 8, 8), ("translates", 16, 3, 16), ("translates", 17, 3, 16)]:
    for rep in range(2):
        run(kind, k, m, D)
