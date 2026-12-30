"""Proposition 1(a), D=2 (and D=3), eps=1, at the border C_1 < 1/(32 D^2):
max over pairs with |x-y|_1=d of E|G(x,y;e)|^s, s=alpha/2, against K q^d with
K=2(2^alpha C_1)^{1/2}, q=2DK=4D(2^alpha C_1)^{1/2}.  Boxes and punctured boxes, many energies.
Numerical evidence only."""
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from laws import CANTOR3, GAUSS, CAUCHY, SQUARE, lattice

TR = 30.0   # truncation: for alpha=1, s=1/2 the variance of |G|^s is infinite; the cut-off tail of E|G(x,x)|^s is <= 2^alpha C_1/TR


def border(law, D):
    # smallest scale (times 1.003) with C_1 = C_rho/scale^alpha < 1/(32 D^2)
    C = {"Cantor": 1.0, "Gauss": 1 / np.sqrt(2 * np.pi), "Cauchy": 1 / np.pi, "U^2": 1.0}[law.name.split()[0]]
    return 1.003 * (32 * D * D * C) ** (1 / law.alpha), C


def job(a):
    li, D, shape, punct, e_rel, seed = a
    law = (CANTOR3, GAUSS, CAUCHY, SQUARE)[li]
    rng = np.random.default_rng(seed)
    sc, C = border(law, D)
    A, pts = lattice(shape)
    n = len(pts)
    keep = np.arange(n)
    if punct:
        c = [i for i in range(n) if tuple(pts[i]) == tuple(s // 2 for s in shape)][0]
        keep = np.array([i for i in range(n) if i != c])
    A = A[np.ix_(keep, keep)]
    pts = pts[keep]
    n = len(pts)
    dist = np.abs(pts[:, None] - pts[None]).sum(-1)
    s = law.alpha / 2
    tot = np.zeros((n, n))
    M, b = 30000, 500
    e = e_rel * sc
    for _ in range(M // b):
        V = sc * law.sample(rng, (b, n))
        H = np.repeat(A[None], b, 0)
        H[:, np.arange(n), np.arange(n)] += V - e
        G = np.linalg.inv(H)
        tot += np.minimum(np.abs(G) ** s, TR).sum(0)
    av = tot / M
    mx = [av[dist == d].max() for d in range(0, 7)]
    return a, mx


if __name__ == "__main__":
    jobs = []
    k = 0
    for li in range(4):
        for D, shape in ((2, (7, 7)), (3, (4, 4, 4))):
            for punct in (False, True):
                for er in (0.0, 1 / 3, 0.5, 1.0, -0.5, 100.0):
                    k += 1
                    jobs.append((li, D, shape, punct, er, k))
    res = {}
    with ProcessPoolExecutor(8) as ex:
        for a, mx in ex.map(job, jobs):
            key = (a[0], a[1], a[3])
            res[key] = np.maximum(res.get(key, 0), mx)
    for (li, D, punct), mx in res.items():
        law = (CANTOR3, GAUSS, CAUCHY, SQUARE)[li]
        sc, C = border(law, D)
        C1 = C / sc ** law.alpha
        K = 2 * np.sqrt(2 ** law.alpha * C1)
        q = 2 * D * K
        print(f"{law.name}, D={D}, {'punctured ' if punct else ''}box, scale {sc:.1f}, C_1={C1:.6f} (< {1/(32*D*D):.6f}), K={K:.3f}, q={q:.3f}")
        print("   d:      " + " ".join(f"{d:9d}" for d in range(7)))
        print("   max E:  " + " ".join(f"{v:9.2e}" for v in mx))
        print("   K q^d:  " + " ".join(f"{K*q**d:9.2e}" for d in range(7)))
