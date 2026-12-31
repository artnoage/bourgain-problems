"""Simulation for Lemma L3: maximal deviation over all shifts w = q/M (w real is an interpolation), all runs A of cells, all signs.
For w = q/M and J = union of cells j in A the deviation is (1/M) | sum_{j in A} (1(xi_j=s, xi_{j-q}=s') - c_q) |.
Maximum over all runs A = (max prefix sum) - (min prefix sum)."""
import numpy as np

rng = np.random.default_rng(11)
for M in (2 ** 12, 2 ** 13, 2 ** 14):
    worst = 0.0
    for rep in range(3 if M < 2 ** 14 else 1):
        xi = rng.integers(0, 2, M).astype(np.int8)
        for q in range(0, M):
            a = xi[q:]
            b = xi[:M - q]
            for s in (0, 1):
                for s1 in (0, 1):
                    c = 0.25 if q > 0 else (0.5 if s == s1 else 0.0)
                    x = ((a == s) & (b == s1)).astype(np.float64) - c
                    p = np.concatenate([[0.0], np.cumsum(x)])
                    worst = max(worst, (p.max() - p.min()) / M)
    print('M =', M, ' max deviation', round(worst, 5), ' bound of the proof 2M^{-1/4} =', round(2 * M ** -0.25, 5), ' (statement: 3M^{-1/4} =', round(3 * M ** -0.25, 5), ')  sqrt(log M / M) =', round(np.sqrt(np.log(M) / M), 5))
from math import log, sqrt
for e in (12, 13, 14, 16, 20):
    M = 2 ** e
    n = M * (M + 1) // 2      # number of runs A
    # sums: q'=1..M-1 with 4 sign pairs and 2 parities; q'=0: 2 values of sigma
    N = n * ((M - 1) * 4 * 2 + 2)
    print('M=2^%d: number of sums / (16 M^3) = %.4f ; log(2*16M^3) - 2 sqrt M = %.2f <= - sqrt M = %.2f : %s' % (e, N / (16 * M ** 3), log(32 * M ** 3) - 2 * sqrt(M), -sqrt(M), log(32 * M ** 3) - 2 * sqrt(M) <= -sqrt(M)))
