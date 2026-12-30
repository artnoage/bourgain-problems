"""Search for a violation of Proposition 2 for general symmetric matrices A in place of eps*Delta and for laws with atoms:
uniform distribution on n points (equidistant, or random points), all n^N configurations are enumerated.
Bound of the proof: (2+pi)/2 * N(N-1) * S(2 delta).  Evidence only."""
import numpy as np
from itertools import product
from concurrent.futures import ProcessPoolExecutor


def Sfun(pts, r):
    p = np.sort(pts)
    return max(np.searchsorted(p, a + r * (1 + 1e-12) + 1e-13, side="right") - i for i, a in enumerate(p)) / len(p)


def job(seed):
    rng = np.random.default_rng(seed)
    best = (0, None)
    for _ in range(60):
        N = int(rng.integers(2, 5))
        n = {2: 300, 3: 60, 4: 18}[N]
        kind = rng.integers(3)
        pts = np.arange(n) / n if kind == 0 else (np.sort(rng.random(n)) if kind == 1 else np.sort(rng.random(n)) ** 3)
        M = rng.normal(size=(N, N))
        A = (M + M.T) / 2
        t = rng.integers(6)
        if t == 0:
            A = np.zeros((N, N))
        elif t == 1:
            v = rng.normal(size=N); A = 10 ** rng.uniform(-3, 2) * np.outer(v, v)
        elif t == 2:
            A = 10 ** rng.uniform(-4, 1) * A
        elif t == 3:
            A = np.diag(rng.integers(-3, 4, size=N) / n) + 10 ** rng.uniform(-5, -1) * A
        elif t == 4:
            A = -10 ** rng.uniform(-3, 2) * np.ones((N, N))
        else:
            A = 10 ** rng.uniform(-3, 1) * (np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1))
        idx = np.indices((n,) * N).reshape(N, -1).T
        V = pts[idx]
        H = np.repeat(A[None], len(V), 0)
        H[:, np.arange(N), np.arange(N)] += V
        gap = np.diff(np.linalg.eigvalsh(H), axis=1).min(axis=1)
        for d in 10 ** rng.uniform(-4, -1, size=4):
            p = np.mean(gap <= d)
            b = (2 + np.pi) / 2 * N * (N - 1) * Sfun(pts, 2 * d)
            if p / b > best[0]:
                best = (p / b, (N, n, int(kind), int(t), float(d), float(p), float(b)))
    return best


if __name__ == "__main__":
    with ProcessPoolExecutor(8) as ex:
        r = sorted(ex.map(job, range(64)), key=lambda x: -x[0])
    print("64*60*4 cases; largest values of P(min gap<=delta)/[(2+pi)/2 N(N-1) S(2 delta)], with (N,n,points,type of A,delta,P,bound):")
    for x in r[:6]:
        print(x)
