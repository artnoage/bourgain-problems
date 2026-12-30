"""Monte Carlo test of Proposition 2 and of the deterministic inequality X>=2 in its proof.
Numerical evidence only."""
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from laws import CANTOR3, CANTOR8, GAUSS, CAUCHY, SQUARE, ATOM, lattice

LAWS = [CANTOR3, CANTOR8, GAUSS, CAUCHY, SQUARE, ATOM]


def job(args):
    li, shape, eps, seed, nsamp, deltas = args
    law = LAWS[li]
    rng = np.random.default_rng(seed)
    A, _ = lattice(shape)
    n = A.shape[0]
    hits = np.zeros(len(deltas))
    batch = max(1, min(nsamp, 4000000 // (n * n)))
    done = 0
    while done < nsamp:
        b = min(batch, nsamp - done)
        V = law.sample(rng, (b, n))
        H = eps * A[None] + np.zeros((b, 1, 1))
        H[:, np.arange(n), np.arange(n)] += V
        ev = np.linalg.eigvalsh(H)
        gap = np.diff(ev, axis=1).min(axis=1)
        for k, d in enumerate(deltas):
            hits[k] += np.count_nonzero(gap <= d)
        done += b
    return li, shape, eps, nsamp, hits


def main():
    shapes = [((2,), 400000), ((8,), 200000), ((32,), 40000), ((3, 3), 200000), ((6, 6), 30000), ((3, 3, 3), 40000)]
    epss = [0.0, 0.1, 1.0, 10.0]
    # choose delta so that 3 N^2 S(2 delta) is about 1, 0.1, 0.01
    jobs = []
    for li, law in enumerate(LAWS):
        for shape, ns in shapes:
            n = int(np.prod(shape))
            deltas = []
            for target in (1.0, 0.1, 0.01):
                lo, hi = 1e-13, 10.0
                for _ in range(200):
                    mid = np.sqrt(lo * hi)
                    if 3 * n * n * law.S(2 * mid) < target:
                        lo = mid
                    else:
                        hi = mid
                deltas.append(hi)
            deltas = [d for d in deltas]
            for eps in epss:
                for part in range(4):
                    jobs.append((li, shape, eps, hash((li, shape, eps, part)) % 2**32, ns // 4, tuple(deltas)))
    res = {}
    with ProcessPoolExecutor(8) as ex:
        for (li, shape, eps, ns, hits), j in zip(ex.map(job, jobs), jobs):
            key = (li, shape, eps, j[5])
            a = res.setdefault(key, [0, np.zeros(len(hits))])
            a[0] += ns
            a[1] += hits
    worst = 0
    print("law | box | eps | delta | P(min gap<=delta) (MC) | (2+pi)/2 N(N-1)S(2 delta) | 3N^2 S(2 delta) | ratio to the last")
    for (li, shape, eps, deltas), (ns, hits) in res.items():
        law = LAWS[li]
        n = int(np.prod(shape))
        for d, h in zip(deltas, hits):
            p = h / ns
            se = np.sqrt(max(p * (1 - p), 1 / ns) / ns)
            b1 = (2 + np.pi) / 2 * n * (n - 1) * law.S(2 * d)
            b2 = 3 * n * n * law.S(2 * d)
            ratio = p / b2
            worst = max(worst, (p - 3 * se) / b2)
            print(f"{law.name} | {shape} | {eps} | {d:.3e} | {p:.5f} +- {se:.5f} | {b1:.4f} | {b2:.4f} | {ratio:.4f}")
    print("largest value of (p-3se)/bound:", worst)


if __name__ == "__main__":
    main()
