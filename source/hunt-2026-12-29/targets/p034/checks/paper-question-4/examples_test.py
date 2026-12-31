"""Simple examples against Theorem 1 / Corollary 1.1 / Theorem 7 (auditor 4).
For finite F in (Z/2)^n we look for LOWER bounds of N_delta(F) by alternating maximisation:
 fix nu -> best p (LP over real p in C_F, |p|<=1), fix p -> best nu (LP over densities, |nu^|<=delta).
If Sid(F_m) -> infinity along a family, Corollary 1.1 says that N_delta(F_m) cannot go to 0 uniformly in m.
Floating point, an illustration, not a proof."""
import itertools, numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(7)

def walsh(n):
    N = 1 << n
    return np.array([[1-2*(bin(a & x).count("1") & 1) for x in range(N)] for a in range(N)], dtype=float)

def best_nu(h, W, delta):
    N = W.shape[0]
    A = np.concatenate([W[1:], -W[1:]])/N
    r = linprog(-h/N, A_ub=A, b_ub=np.full(2*(N-1), delta), A_eq=np.ones((1, N))/N, b_eq=[1], bounds=(0, None), method="highs")
    return -r.fun, r.x

def best_p(nu, F, W):
    N = W.shape[0]
    c = -(W[F]@nu)/N
    A = np.concatenate([W[F].T, -W[F].T])
    r = linprog(c, A_ub=A, b_ub=np.ones(2*N), bounds=(None, None), method="highs")
    return -r.fun, r.x@W[F]

def Nlow(F, W, delta, starts=4, steps=6):
    best = 0
    for s in range(starts):
        a = rng.choice([-1., 1.], size=len(F)) if s else np.ones(len(F))
        h = a@W[F]; h /= abs(h).max()
        val = 0
        for _ in range(steps):
            v, nu = best_nu(h, W, delta)
            v2, h = best_p(nu, F, W)
            if v2 < val+1e-4: break
            val = v2
        best = max(best, val)
    return best

def sidlow(F, W, tries=300):
    best = 1
    for _ in range(tries):
        a = rng.choice([-1., 1.], size=len(F))
        best = max(best, len(F)/abs(a@W[F]).max())
    return best

print("family                    n   |F|   Sid>=   N_delta>= for delta = .30  .15  .07")
for n in (4, 6, 8):
    W = walsh(n); e = [1 << i for i in range(n)]
    h = n//2
    fams = {
        "unit vectors (Sidon)": e,
        "words of length 2": [a ^ b for a, b in itertools.combinations(e, 2)],
        "sums A1+A2": [a ^ b for a in e[:h] for b in e[h:]],
        "subgroup minus 0": [x for x in range(1, 1 << h)],
        "coset g+V": [(1 << (n-1)) ^ x for x in range(1 << h)],
        "all nonzero": list(range(1, 1 << n)) if n <= 6 else list(range(1, 1 << 6)),
    }
    for name, F in fams.items():
        vals = [Nlow(F, W, d, starts=2 if n == 8 else 4, steps=4 if n == 8 else 6) for d in (.30, .15, .07)]
        print("%-24s %3d  %4d  %6.2f     %.3f %.3f %.3f" % (name, n, len(F), sidlow(F, W), *vals), flush=True)
