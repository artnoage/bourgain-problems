"""Brute-force test of Lemma 10.6 (audit 3), exact arithmetic (integers/fractions).
All integer data (m_a1,m_b1,m_c1,mu1; m_a2,m_b2,m_c2,mu2) in a box with nu = mu_1 + s(m_1)/2 = mu_2 + s(m_2)/2 and (10.15).
For each: G = G_0 + m m^T/2 must have rank 6 and signature (1,5).  If a vector with all eight products positive exists (linear conditions
(10.14) only; this is weaker than what the paper has), then the vector e of the paper (cases 1-3) is built and tested:
(e,s) >= 0 on Sigma_empty, e in T_-, e^2 < 0 (computed with the full Gram matrix, not with the formula of the paper)."""
import itertools
import sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

A3inv = [[Fr(3, 4), Fr(1, 2), Fr(1, 4)], [Fr(1, 2), Fr(1), Fr(1, 2)], [Fr(1, 4), Fr(1, 2), Fr(3, 4)]]
NAMES = ['a1', 'b1', 'c1', 'h1', 'a2', 'b2', 'c2', 'h2']


def G0():
    G = [[Fr(0)] * 8 for _ in range(8)]
    for o in (0, 4):
        for i in range(3):
            G[o + i][o + i] = Fr(-2)
        for i, k in ((0, 1), (1, 2)):
            G[o + i][o + k] = G[o + k][o + i] = Fr(1)
        G[o + 3][o + 1] = G[o + 1][o + 3] = Fr(1)
        G[o + 3][o + 3] = Fr(-1, 2)
    G[3][7] = G[7][3] = Fr(1, 2)
    return G


G_0 = G0()


def solve(M, b):
    """a solution of M x = b over Q or None"""
    n = len(M); A = [list(map(Fr, M[i])) + [Fr(b[i])] for i in range(n)]
    piv = []; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, n) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        q = A[r][c]; A[r] = [v / q for v in A[r]]
        for i in range(n):
            if i != r and A[i][c] != 0:
                q = A[i][c]; A[i] = [u - q * v for u, v in zip(A[i], A[r])]
        piv.append(c); r += 1
    if any(A[i][-1] != 0 for i in range(r, n)):
        return None
    x = [Fr(0)] * len(M[0])
    for i, c in enumerate(piv):
        x[c] = A[i][-1]
    return x


def s(v):
    return v[0] + 2 * v[1] + v[2]


def paper_e(m1, mu1, m2, mu2, nu):
    """the products (y1, z1, y2, z2) of the vector e of the paper"""
    if mu1 == 0 and mu2 == 0:
        k = [m1[0], m1[2], m2[0], m2[2]]
        if all(v > 0 for v in k) or all(v < 0 for v in k):
            sg = 1 if k[0] > 0 else -1
            n = nu * sg
            assert n >= 1 and n.denominator == 1 and all(abs(v) == 1 for v in k), (k, n)
            return (0, n - 1, 0), Fr(1), (2 * n, 0, 0), Fr(0), 'case 1b'
        # nonnegative solution of sum k_i v_i = 0
        v = [Fr(0)] * 4
        if 0 in k:
            v[k.index(0)] = Fr(1)
        else:
            i = next(i for i in range(4) if k[i] > 0); j = next(j for j in range(4) if k[j] < 0)
            v[i] = Fr(-k[j]); v[j] = Fr(k[i])
        t = 2 * sum(v) + 1
        return (v[0], (t - v[0] - v[1]) / 2, v[1]), Fr(0), (v[2], (t - v[2] - v[3]) / 2, v[3]), Fr(0), 'case 1a'
    if mu1 != 0 and mu2 != 0:
        assert nu != 0
        for j in (1, 2):
            if (nu - (mu1, mu2)[j - 1]) ** 2 / (2 * nu * nu) - 1 < 0:
                t = 2 * (nu - (mu1, mu2)[j - 1]) / (2 * nu)
                y1 = (0, 1, 0) if j == 1 else (0, 0, 0); y2 = (0, 1, 0) if j == 2 else (0, 0, 0)
                return y1, (t - s(y1)) / 2, y2, (t - s(y2)) / 2, 'case 2'
        raise AssertionError('case 2: no e')
    if mu1 == 0:
        a = paper_e(m2, mu2, m1, mu1, nu)
        return a[2], a[3], a[0], a[1], a[4]
    mu = mu1
    k = [nu - mu + m1[0], 2 * (nu - mu), nu - mu + m1[2], m2[0] - nu, m2[2] - nu]
    assert not all(v > 0 for v in k) and not all(v < 0 for v in k), 'case 3: kappa definite'
    v = [Fr(0)] * 5
    if 0 in k:
        v[k.index(0)] = Fr(1)
    else:
        i = next(i for i in range(5) if k[i] > 0); j = next(j for j in range(5) if k[j] < 0)
        v[i] = Fr(-k[j]); v[j] = Fr(k[i])
    lab = 'case 3a'
    if m2[1] == 0 and v[0] == v[1] == v[2] == 0 and v[3] == v[4]:
        lab = 'case 3b'
        v = [Fr(0)] * 5
        if k[3] == 0 and k[4] == 0:
            v[3] = Fr(1)
        elif nu == mu:
            v[1] = Fr(1)
        else:
            v[1] = Fr(1); i = 3 if k[3] * k[1] < 0 else 4
            v[i] = -Fr(k[1]) / k[i]
            assert v[i] > 0
    y1 = (v[0], v[1], v[2]); y2 = (v[3], Fr(0), v[4]); t = v[3] + v[4]
    return y1, (t - s(y1)) / 2, y2, Fr(0), lab


def main(R, RM):
    trip = {}
    for m in itertools.product(range(-R, R + 1), repeat=3):
        for mu in range(-RM, RM + 1):
            trip.setdefault(mu + Fr(s(m), 2), []).append((m, mu))
    cnt = {}; nopos = 0; tot = 0
    for nu, L in trip.items():
        for (m1, mu1), (m2, mu2) in itertools.product(L, L):
            if (nu - mu1) ** 2 + (nu - mu2) ** 2 + Fr(m1[0] ** 2 + m1[2] ** 2 + m2[0] ** 2 + m2[2] ** 2, 2) != 2 + 2 * nu * nu:
                continue
            tot += 1
            mm = [*m1, mu1, *m2, mu2]
            G = [[G_0[i][k] + Fr(mm[i] * mm[k], 2) for k in range(8)] for i in range(8)]
            ev = np.linalg.eigvalsh(np.array([[float(v) for v in r] for r in G]))
            assert (ev > 1e-9).sum() == 1 and (ev < -1e-9).sum() == 5, ev
            # positive vector: y = G x with y >= 1 (homogeneous)
            Gf = np.array([[float(v) for v in r] for r in G])
            lp = linprog(np.zeros(8), A_ub=-Gf, b_ub=-np.ones(8), bounds=[(None, None)] * 8, method='highs')
            if lp.status != 0:
                nopos += 1
                continue
            idx = [0, 1, 2, 4, 5, 6] + ([3] if mu1 == 0 else []) + ([7] if mu2 == 0 else [])
            if np.linalg.matrix_rank(Gf[idx], tol=1e-9) < 6:      # L_empty != T_-: Lemma 10.6 is not needed
                cnt['L != T_-'] = cnt.get('L != T_-', 0) + 1
                continue
            y1, z1, y2, z2, lab = paper_e(m1, mu1, m2, mu2, nu)
            y = [*y1, z1, *y2, z2]
            x = solve(G, y)
            assert x is not None, 'e not in T_-'
            e2 = sum(a * b for a, b in zip(x, y))
            assert e2 < 0, ('e^2', e2, mm)
            assert all(y[i] >= 0 for i in (0, 1, 2, 4, 5, 6)) and (mu1 != 0 or z1 >= 0) and (mu2 != 0 or z2 >= 0), mm
            cnt[lab] = cnt.get(lab, 0) + 1
    print('box |m| <= %d, |mu| <= %d: %d data with (10.13),(10.15); no positive vector: %d; e of the paper correct:' % (R, RM, tot, nopos), cnt)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
