"""Part E3 of primes_cube.txt: the period P_Q of Lambda_Q in arXiv:2601.10459v3 (TeX, l. 2282: "2^Q <= P_Q <= 3^Q").
The first calculation was not kept as a file. This program was written for the publication and prints the same lines."""
from math import lcm, log


def squarefree(q):
    return all(q % (p * p) for p in range(2, int(q ** 0.5) + 1))


print('E3 period P_Q = lcm of the squarefree q in (Q/2,Q] (paper: 2^Q <= P_Q <= 3^Q)')
for k in range(1, 12):
    Q = 2 ** k
    P = lcm(*[q for q in range(Q // 2 + 1, Q + 1) if squarefree(q)])
    A = lcm(*range(Q // 2 + 1, Q + 1))
    print('  Q=%d: log2(P_Q)/Q=%.3f, log3(P_Q)/Q=%.3f (all q: %.3f, %.3f); P_Q<=3^Q: %s'
          % (Q, log(P) / log(2) / Q, log(P) / log(3) / Q, log(A) / log(2) / Q, log(A) / log(3) / Q, P <= 3 ** Q))
