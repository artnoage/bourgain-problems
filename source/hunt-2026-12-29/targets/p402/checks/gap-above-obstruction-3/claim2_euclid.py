"""Statement (E2) of the audit (the core of Claim 2 (I)) in EUCLIDEAN orthonormal bases, with the constraint n(B), n(B1) >= nu.

Unknown: Lorentzian B, B1; B2 = span(e_0,...,e_{p+1}), n(B2) = 1; E2 = span(e_{p+2},...,e_{2p+2}) in B2^perp.
  F(nu) = min  sum kappa^2 on L2B x L2B1  +  sum kappa^2 on L2B x (B2^E2)  +  sum kappa^2 on L2B1 x (B2^E2)
(E2) says: F(nu) > 0 for d <= 3p+1, with a loss that is at most a power of nu.  Control: d = 3p+2, where F = 0
(three linked spheres).  Second part: exact example which shows that n(B1) >= nu is needed in Lemma 1.5(g), third statement.
Floating point, numerical gradient: a test and no proof (the example in the second part is exact)."""
import sys
from itertools import combinations
import numpy as np
from scipy.optimize import minimize
import lemma14_opt as L
from claim2_opt import k22, k2BE
from lemma15g_check import n_and_basis

rng = np.random.default_rng(5)


def value(x, d, p):
    n = (d + 2) * (d + 1) // 2
    F, I = L.form(d), np.eye(d + 2)
    B2, E2 = I[:, :p + 2], I[:, p + 2:2 * p + 3]
    nB, B = n_and_basis(L.lorentz(x[:n], d)[:, :p + 2], F)
    nB1, B1 = n_and_basis(L.lorentz(x[n:], d)[:, :p + 2], F)
    v = np.sum(k22(B.T @ F @ B1) ** 2)
    for X in (B, B1):
        v += np.sum(k2BE(X.T @ F @ B2, X.T @ F @ E2) ** 2)
    return v, nB, nB1


def target(x, d, p, nu):
    v, a, b = value(x, d, p)
    return v + 10 * sum(max(0.0, np.log(nu / max(t, 1e-300))) ** 2 for t in (a, b))


def example(p):
    """d = 3p+1, integers: P, P1', P2' mutually orthogonal in e_0^perp (dimensions p+1, p+1, p), f in P, m = e_0 + f null,
    B = Re_0+P, B1 = Rm+P1' (so n(B1) = 0), E1 = Rm+P2' in B1^perp."""
    d = 3 * p + 1
    e = lambda i: [int(i == j) for j in range(d + 2)]
    bf = lambda x, y: x[0] * y[0] - sum(a * b for a, b in zip(x[1:], y[1:]))
    P, P1, P2 = range(1, p + 2), range(p + 2, 2 * p + 3), range(2 * p + 3, 3 * p + 3)
    m = [a + b for a, b in zip(e(0), e(1))]
    B, B1, E1 = [e(0)] + [e(i) for i in P], [m] + [e(i) for i in P1], [m] + [e(i) for i in P2]
    assert len(B) == len(B1) == p + 2 and len(E1) == p + 1
    kap = max(abs(bf(a, c) * bf(b, g) - bf(b, c) * bf(a, g)) for a, b in combinations(B, 2) for c in B1 for g in E1)
    return dict(d=d, B1_perp_E1=max(abs(bf(x, y)) for x in B1 for y in E1), max_kappa=kap,
                max_B_E1=max(abs(bf(x, y)) for x in B for y in E1))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'example':
        for p in (2, 3, 4):
            print(f'example p={p}:', example(p))
        sys.exit()
    p, d, starts = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    n, prev, line = (d + 2) * (d + 1) // 2, [], f'p={p} d={d} (3p+1={3*p+1})  F(nu): '
    for nu in (0.5, 0.1, 0.01, 0.001):
        best = None
        for x0 in prev[-1:] + [rng.normal(size=2 * n) * rng.choice([0.1, 0.3, 0.6]) for _ in range(starts)]:
            r = minimize(target, x0, args=(d, p, nu), method='L-BFGS-B', options=dict(maxiter=400))
            if best is None or r.fun < best.fun:
                best = r
        prev.append(best.x)
        v, a, b = value(best.x, d, p)
        line += f' nu={nu:g}: {v:.2e} (n={a:.1e},{b:.1e});'
        print(line, flush=True)
