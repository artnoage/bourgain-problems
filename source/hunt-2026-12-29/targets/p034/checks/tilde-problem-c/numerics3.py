# Sanity check (no proof) for the example "thin parts of E+F" in Section 5 of AUDIT-TILDE-PROBLEM-C.md.
# x_1..x_n, y_1..y_n independent signs, N(j) subsets of {1..n} with |N(j)| = D (odd), |N(j) cap N(j')| <= 1.
# p = sum_j sum_{i in N(j)} e_ij x_i y_j ; nu: x uniform, y_j independent given x with mean eta*sgn(l_j(x)),
# l_j = sum_{i in N(j)} e_ij x_i.  Coefficient of nu at x_A y_B: eta^{|B|} E[ x_A prod_{j in B} sgn l_j(x) ].
import itertools
import math
import numpy as np

rng = np.random.default_rng(20261231)


def wht(a):
    a = a.astype(np.float64).copy()
    h, n = 1, a.size
    while h < n:
        a = a.reshape(-1, 2, h)
        a = np.concatenate([a[:, 0] + a[:, 1], a[:, 0] - a[:, 1]], axis=1).reshape(-1)
        h *= 2
    return a / n


def cyclic(n, S):
    N = [sorted((s + j) % n for s in S) for j in range(n)]
    for j, k in itertools.combinations(range(n), 2):
        assert len(set(N[j]) & set(N[k])) <= 1
    return N


def cube(n):
    idx = np.arange(1 << n)
    return [1 - 2 * ((idx >> i) & 1).astype(np.int8) for i in range(n)]


def forms(X, N, e):
    return [sum(int(e[j][a]) * X[i].astype(np.int16) for a, i in enumerate(N[j])) for j in range(len(N))]


def run(name, n, S, eta, trials, bmax):
    N, D, X = cyclic(n, S), len(S), cube(n)
    best = None
    for _ in range(trials):
        e = rng.choice([-1, 1], size=(n, D))
        L = forms(X, N, e)
        sup = int(np.sum([np.abs(l) for l in L], axis=0).max())
        if best is None or sup < best[0]:
            best = (sup, e, L)
    sup, e, L = best
    integral = eta * sum(float(np.abs(l).mean()) for l in L)
    print(f"{name}: n={n}, D={D}, eta={eta}, |A|={n*D}, sup|sum|={sup} (2 n sqrt D = {2*n*math.sqrt(D):.1f}), "
          f"int p dnu/||p||={integral/sup:.4f}")
    sg = [np.sign(l).astype(np.int8) for l in L]
    for b in range(1, bmax + 1):
        top = 0.0
        for B in itertools.combinations(range(n), b):
            f = np.ones(1 << n, dtype=np.int8)
            for j in B:
                f = f * sg[j]
            top = max(top, float(np.abs(wht(f)).max()))
        print(f"   |B|={b}: largest |coefficient| of nu = eta^b * {top:.4f} = {eta**b*top:.4f}")
    if bmax < n:
        print(f"   |B|>{bmax}: at most eta^{bmax+1} = {eta**(bmax+1):.4f}")


run("Fano plane", 7, [0, 1, 3], 0.5, 400, 7)
run("Projective plane of order 4", 21, [0, 1, 4, 14, 16], 0.5, 6, 2)
print("largest coefficient of the sign of a sum of D signs (|B|=1), times sqrt(D):")
for D in (3, 5, 7, 9, 15, 31, 63, 101):
    c = math.comb(D - 1, (D - 1) // 2) / 2 ** (D - 1)
    print(f"   D={D}: {c:.4f}  {c*math.sqrt(D):.4f}")
