r"""Check of the deduction "Lemma 1 for Gamma = Z^d follows from Kashin-Konyagin-Temlyakov, arXiv:2104.01229v3, Proposition 3.1".

Q = A - A, N = |Q|.  V = |A|^-1 conj(P_A) P_{2A-A}: V^ = 1 on Q, supp V^ = 2A-2A, so
sigma_M^-(D_Q)_1 <= ||V||_1 <= (|2A-A|/|A|)^(1/2) <= D^(3/2)   for M >= max(N, |2A-2A \ Q|),  and |2A-2A| <= D^4 |A|.
Checked here with exact integers for random A in Z: the coefficients of V, its support, the two cardinalities; ||V||_1 numerically
on a grid of 8 deg(V)+1 points (upper bound by Cauchy-Schwarz is exact).
"""
import random
from collections import Counter
from fractions import Fraction

import numpy as np

random.seed(11)


def add(A, B, s=1):
    return {a + s * b for a in A for b in B}


def main():
    n, worst = 0, 0.0
    for _ in range(400):
        kind = random.randrange(3)
        if kind == 0:
            A = set(range(random.randint(2, 12)))
        elif kind == 1:
            A = {i + 40 * j for i in range(random.randint(2, 4)) for j in range(random.randint(1, 3))}
        else:
            A = set(random.sample(range(25), random.randint(2, 6)))
        if len(A) < 2:
            continue
        S = add(A, add(A, A, -1))
        Q, R = add(A, A, -1), add(add(A, A), add(A, A), -1)
        D = Fraction(len(add(A, A)), len(A))
        c = Counter(s - a for a in A for s in S)
        assert all(c[h] == len(A) for h in Q)
        assert set(c) == R and all(0 < v <= len(A) for v in c.values())
        assert len(R) <= D ** 4 * len(A) and len(S) <= D ** 3 * len(A) and len(Q) <= D ** 2 * len(A)
        deg = max(R)
        m = 8 * deg + 1
        g = np.arange(m) / m
        V = sum(v * np.exp(2j * np.pi * h * g) for h, v in c.items())
        l1 = np.abs(V).mean() / len(A)
        bound = (len(S) / len(A)) ** 0.5
        assert l1 <= bound * (1 + 1e-9)
        worst = max(worst, l1 / bound)
        n += 1
    print(f"{n} sets A in Z: V^ = 1 on A-A, supp V^ = 2A-2A, |2A-2A| <= D^4|A|, ||V||_1 <= (|2A-A|/|A|)^(1/2); largest ratio {worst:.3f}")


if __name__ == "__main__":
    main()
