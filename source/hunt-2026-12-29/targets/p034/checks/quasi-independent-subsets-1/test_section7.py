"""Key inequality of Lemma 7.1, the identity behind (H) => (R), and the kernel of Corollary 3(b)."""
import random
from itertools import product, combinations
from math import log, pi, sqrt
import numpy as np
from common import *
from test_small import order_mod_N, subgroup

rng = np.random.default_rng(11)
random.seed(11)


def lemma71():
    worst = 9
    for trial in range(60):
        mods, N = random.choice([((2,) * 4, 2), ((3,) * 3, 3), ((4, 2, 2), 4), ((4, 2, 2), 2), ((6, 6), 6), ((12, 2), 2), ((12, 2), 12)])
        els = [x for x in product(*[range(m) for m in mods]) if any(x)]
        A = random.sample(els, random.randint(3, 8))
        K = 0
        for k in range(1, len(A) + 1):
            for B in combinations(A, k):
                h = log(order_mod_N(mods, list(B), N))
                K = max(K, k / h) if h > 0 else 1e9
        if K > 1e8:
            continue            # the hypothesis of the lemma fails (h_N(B) = 0)
        K = max(1, K)
        alpha = 2 / (pi * K * log(N))
        pts = np.array(list(product(*[range(m) for m in mods])))
        ch = np.array([np.exp(2j * pi * sum(g[j] * pts[:, j] / mods[j] for j in range(len(mods)))) for g in A])
        for power in (0, 1, 4):
            c = rng.random(len(A)) ** power
            v = [np.abs((np.exp(2j * pi * rng.random(len(A))) * c) @ ch).max() for _ in range(300)]
            worst = min(worst, np.mean(v) / c.sum() / alpha)
    print(f"Lemma 7.1: smallest value of (mean norm)/(alpha * sum |c_g|) = {worst:.3f} (must be >= 1)")


def identity():
    """E_omega int Re(sum omega_a a) prod(1+Re(omega_a a)) dx = |Q|/2 and int prod(1+Re(omega_a a)) dx = 1, by expansion."""
    for mods, Q in [((0,), [1, 2]), ((0,), [3, 5, 6, 7]), ((4,), [1, 2]), ((2, 2, 2), [(1, 0, 0), (0, 1, 0), (0, 0, 1)]), ((6, 2), [(1, 0), (2, 0), (0, 1)]), ((12,), [1, 2, 4])]:
        Q = [(q,) if isinstance(q, int) else q for q in Q]
        assert is_qi(mods, Q)
        k = len(Q); tot = 0.0; one = 0
        for n in product((-1, 0, 1), repeat=k):
            S = zero(mods)
            for ni, q in zip(n, Q):
                if ni: S = add(mods, S, q, ni)
            if S == zero(mods): one += 2.0 ** -sum(map(abs, n)) if not any(n) else 99
            # Re(omega_a a) = (omega_a a + conj)/2 : term omega^{n +- e_a} (S +- a); mean over omega and x is 1 iff n = -+ e_a and S +- a = 0
            for i, a in enumerate(Q):
                for sg in (1, -1):
                    m = list(n); m[i] += sg
                    if not any(m) and add(mods, S, a, sg) == zero(mods):
                        tot += 0.5 * 2.0 ** -sum(map(abs, n))
        print(f"   mods {mods}, Q = {Q}: mean of the integral = {tot} = |Q|/2: {abs(tot-k/2)<1e-12}; integral of the density = {one}")


if __name__ == "__main__":
    lemma71(); identity()
