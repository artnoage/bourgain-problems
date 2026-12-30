"""Lemma 24 with the sparsest net that (9.1) allows for m = 2: the perfect Lee code with the density 1/13,
placed only in B_{2l}. The proof uses only the equations in B_{2l}. So we test the smaller system
(A + v - E)u = 0 on B_{2l}, u = 0 on O, for u on B_{2l+1}. Is every solution zero on B_l?
Evidence only. The lemma is stated for l >= l_0 with a large absolute l_0, so small l may fail."""
import numpy as np
from itertools import product

rng = np.random.default_rng(24)


def run(l):
    R = 2 * l
    idx = {p: i for i, p in enumerate(product(range(-R - 1, R + 2), repeat=2))}
    O = [p for p in product(range(-R, R + 1), repeat=2) if (p[0] + 5 * p[1]) % 13 == 0]
    S = set(O)
    ball = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if abs(a) + abs(b) <= 2]
    inner = [p for p in product(range(-R + 2, R - 1), repeat=2)]
    assert all(any((p[0] + a, p[1] + b) in S for a, b in ball) for p in inner)
    n = len(idx)
    k = (2 * R + 1) ** 2 + len(O)
    M = np.zeros((k, n))
    r = 0
    for p in product(range(-R, R + 1), repeat=2):
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            M[r, idx[(p[0] + d[0], p[1] + d[1])]] = 1
        M[r, idx[p]] = rng.uniform(-3, 3)
        r += 1
    for p in O:
        M[r, idx[p]] = 1
        r += 1
    _, s, Vt = np.linalg.svd(M, full_matrices=True)
    rank = int((s > 1e-11 * s[0]).sum())
    ker = Vt[rank:]
    B = [idx[p] for p in product(range(-l, l + 1), repeat=2)]
    size = np.linalg.norm(ker[:, B], 2) if len(ker) else 0.0
    big = np.sort(s)[: max(1, n - rank + 2)]
    print(f"l={l:2d}: unknowns {n}, equations {k}, kernel dimension {n - rank}, norm of the kernel functions on B_l {size:.1e}", flush=True)


if __name__ == "__main__":
    for l in (4, 6, 8, 10, 12, 14, 16):
        run(l)
