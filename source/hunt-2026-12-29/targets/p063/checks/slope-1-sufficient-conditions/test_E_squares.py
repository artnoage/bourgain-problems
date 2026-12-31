"""Scope of Theorem 4(b) / 3(b): increments phi_l = (i^2 mod p)/(r p), i = floor(p{q y}) (1K, Lemma 2 and Corollary 4).
Law of the pair (i^2 mod p, i'^2 mod p), i uniform, i' = i-j with probability 1-t, i-j-1 with probability t, q w = (j+t)/p mod 1.
(1) maximal correlation, minimum over all j and t: compared with the lower bound 1 - 5/K^2 - 2 pi K/p, K = floor(p^{1/3}).
(2) overlap of A = {i: cos(2 pi i/p) > 0} (a union of level sets of phi_l) with its translate: 1/2 - |q w|_T + O(1/p)."""
import numpy as np


def maxcorr(P):
    a, b = P.sum(1), P.sum(0)
    assert np.allclose(a, b)
    d = np.sqrt(a)
    Q = P / np.outer(d, d) - np.outer(d, d)
    return np.linalg.svd(Q, compute_uv=False)[0]


for p in (7, 13, 31, 61, 101, 151):
    sq = {}
    lab = np.array([sq.setdefault(i * i % p, len(sq)) for i in range(p)])
    n = len(sq)
    Pj = []
    for j in range(p):
        P = np.zeros((n, n))
        for i in range(p):
            P[lab[i], lab[(i - j) % p]] += 1 / p
        Pj.append(P)
    m = 1.0
    for j in range(p):
        for t in (0, 0.25, 0.5, 0.75):
            m = min(m, maxcorr((1 - t) * Pj[j] + t * Pj[(j + 1) % p]))
    K = int(round(p ** (1 / 3)))
    err = 0
    i = np.arange(p)
    A = np.cos(2 * np.pi * i / p) > 0
    for j in range(p):
        for t in (0, 0.25, 0.5, 0.75):
            ov = ((1 - t) * (A & A[(i - j) % p]).sum() + t * (A & A[(i - j - 1) % p]).sum()) / p
            x = (j + t) / p
            err = max(err, abs(ov - (0.5 - min(x, 1 - x))))
    print('p = %3d: min over w of r_l(w) = %.4f (lower bound %.4f); overlap formula: max error %.4f, 1/p = %.4f' % (p, m, 1 - 5 / K ** 2 - 2 * np.pi * K / p, err, 1 / p))
