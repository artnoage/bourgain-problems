"""Chang's inequality for translates, Lemma 7 (d), in larger groups, for kernels from Lemma 7 and for other sets U.

A greedy quasi-independent subset of the large spectrum of every tested translate is compared with 8 delta^-2 log(2/|U|).
(greedy = lower bound for q; a violation of (d) would be visible if greedy > bound.)
"""
import math
import numpy as np

rng = np.random.default_rng(11)


def greedy_qi_cyclic(N, cand, cap=16):
    """greedy quasi-independent subset of cand in Z_N using a boolean table of {-1,0,1}-sums"""
    D = np.zeros(N, bool)
    D[0] = True
    B = []
    for b in cand:
        b = int(b) % N
        if not D[b] and not D[(-b) % N]:
            D = D | np.roll(D, b) | np.roll(D, -b)
            B.append(b)
            if len(B) >= cap:
                break
    return B


def test_cyclic(N, U, deltas, name):
    f = U.astype(float)
    mU = f.mean()
    kap = np.fft.fft(f / f.sum())        # hat kappa(j) = sum exp(-2 pi i j x / N) kappa(x)
    res = []
    for de in deltas:
        S = np.flatnonzero(np.abs(kap) > de)
        S0 = S[S != 0]
        assert len(S0) <= de ** -2 / mU
        bound = 8 * de ** -2 * math.log(2 / mU)
        best = 0
        for psi in [0] + list(rng.choice(N, 12)):
            T = (psi - S) % N
            T = T[T != 0]
            for order in (np.sort(T), rng.permutation(T), T[np.argsort(-np.abs(kap[(psi - T) % N]))]):
                best = max(best, len(greedy_qi_cyclic(N, order)))
        assert best <= bound, (N, name, de, best, bound)
        res.append(f"d={de}: |S|={len(S0)} q>={best} <= {bound:.1f}")
    print(f"Z_{N} {name}: |U|={mU:.4g}; " + "; ".join(res))


def rho_kernel(N, A):
    x = np.arange(N)
    r2 = np.zeros(N)
    for a in A:
        r2 += 2 - 2 * np.cos(2 * np.pi * a * x / N)
    r2 /= len(A)
    return r2 < 1 / 16


if __name__ == "__main__":
    for N in (4096, 10007, 30030):
        for A in ([1, 2, 3], [1, 3, 9, 27], [1, 2, 4, 8, 16, 32], list(range(1, 11)), [1, 10, 100, 1000],
                  list(range(1, 200)), [int(v) for v in rng.choice(np.arange(1, N), 5, replace=False)]):
            U = rho_kernel(N, A)
            test_cyclic(N, U, (0.2, 0.5, 0.8), f"Lemma 7, A={A if len(A) < 8 else str(A[:3]) + '...'}")
        for al in (0.5, 0.1, 0.01):
            test_cyclic(N, rng.random(N) < al, (0.2, 0.5, 0.8), f"random set {al}")
        # large real part of a random polynomial on a lacunary set: many quasi-independent large coefficients
        lac = [3 ** j for j in range(int(math.log(N) / math.log(3)))]
        x = np.arange(N)
        P = sum(np.cos(2 * np.pi * b * x / N + 2 * np.pi * rng.random()) for b in lac)
        for t in (0.0, 1.0, 2.0, 3.0):
            U = P > t
            if U.any():
                test_cyclic(N, U, (0.05, 0.2, 0.5), f"level set of lacunary polynomial t={t} (|B|={len(lac)})")
