"""Exact combinatorial check of G_0 of Lemma 9.6 by thimbles (independent of periods and of the authors' argument).
Lefschetz fibration over the w-sphere: base point near 0; critical values: 4 at 0 (delta_0), n' = (16-r)/2 inside the disc
(delta_0), r letters on the circle, n' outside and 4 at infinity (delta_infinity = -c delta_0 at N_1)."""
import itertools
import numpy as np
import sympy as sp

S = -1   # sign s of the Picard-Lefschetz formula; both signs are tested below


def ip(a, b):
    return a[0] * b[1] - a[1] * b[0]


def Tmat(k, s):
    # T(a) = a + s <k,a> k
    k0, k1 = k
    return np.array([[1 + s * k0 * (-k1), s * k0 * k0], [s * k1 * (-k1), 1 + s * k1 * k0]], dtype=object)


def prim(c, sign):
    """primitive vector with c u = sign u"""
    M = c - sign * np.eye(2, dtype=object)
    for row in M:
        if row[0] != 0 or row[1] != 0:
            v = np.array([-row[1], row[0]], dtype=object)
            g = np.gcd(int(v[0]), int(v[1]))
            v = np.array([v[0] // g, v[1] // g], dtype=object)
            assert all((c @ v) == sign * v)
            return v
    raise ValueError


def word(i, j, i2, j2):
    return 's' + 'se' * i + 'ee' + 'es' * j + 's' + '|' + 's' + 'se' * i2 + 'ee' + 'es' * j2 + 's'


def run(i, j, i2, j2, s):
    w = word(i, j, i2, j2)
    letters = w.replace('|', '')
    r = len(letters)
    n = 4 + (16 - r) // 2
    d0 = np.array([1, 0], dtype=object)
    c = np.array([[1, 0], [0, -1]], dtype=object)
    kap = []; prod = np.eye(2, dtype=object)
    cs = [c]
    for ch in letters:
        k = prim(c, -1 if ch == 's' else 1)
        kap.append(k)
        T = Tmat(k, s)
        c = T @ c
        assert all((c @ c == np.eye(2, dtype=object)).ravel())
        prod = T @ prod
        cs.append(c)
    # total monodromy
    T0 = Tmat(d0, s)
    P = np.linalg.matrix_power(T0, n)
    closes = (P @ prod @ P == np.eye(2, dtype=object)).all()
    return letters, r, n, kap, cs, closes


def lattice(i, j, i2, j2, s, verbose=False):
    letters, r, n, kap, cs, closes = run(i, j, i2, j2, s)
    d0 = np.array([1, 0], dtype=object)
    # cyclic order of the distinguished paths from the base point near 0:
    #   n copies of delta_0 (at 0 and inside), letters 1..r, n copies of delta_infinity (path through N_1, after letter r)
    cyc = [d0] * n + kap + [d0] * n
    m = len(cyc)
    A = sp.zeros(m, m)
    # Seifert type form: (D_i,D_i) = -1, (D_i,D_j)+(D_j,D_i) = eps <k_i,k_j> for i<j
    return letters, r, n, kap, cs, closes, cyc


def form(cyc, eps):
    m = len(cyc)
    B = sp.zeros(m, m)
    for a in range(m):
        B[a, a] = -2          # 2*(x.x) coefficient handled below: x.x = 1/2 x^T B x
        for b in range(a + 1, m):
            v = eps * ip(cyc[a], cyc[b])
            B[a, b] = v; B[b, a] = v
    return B                  # x.y = 1/2 x^T B y for x,y in the kernel of the boundary map


def sig(M):
    e = np.linalg.eigvalsh(np.array(M.tolist(), dtype=float))
    t = 1e-8 * max(1, abs(e).max())
    return (int((e > t).sum()), int((e < -t).sum()), int((abs(e) <= t).sum()))


if __name__ == '__main__':
    for s in (1, -1):
        for q in itertools.product(range(3), repeat=4):
            if 8 + 2 * sum(q) > 16:
                continue
            letters, r, n, kap, cs, closes, cyc = lattice(*q, s)
            print(s, q, letters, 'r', r, 'closes', closes) if (max(q) <= 1 or not closes) else None
