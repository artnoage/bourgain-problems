"""Exact arithmetic with cosets x+G in Z^n (G given by a row Hermite basis).
Used by check_lemma1.py. Integers only."""
from itertools import product


def hnf_u(rows, n):
    """Row Hermite form H of the matrix `rows` with a unimodular U, U*rows = H.
    Returns (H, U, pivots); zero rows of H are at the end."""
    A = [list(r) for r in rows]
    m = len(A)
    U = [[int(i == j) for j in range(m)] for i in range(m)]
    piv = []
    r = 0
    for c in range(n):
        while True:
            nz = [i for i in range(r, m) if A[i][c] != 0]
            if not nz:
                break
            i0 = min(nz, key=lambda i: abs(A[i][c]))
            A[r], A[i0] = A[i0], A[r]
            U[r], U[i0] = U[i0], U[r]
            if A[r][c] < 0:
                A[r] = [-v for v in A[r]]
                U[r] = [-v for v in U[r]]
            done = True
            for i in range(r + 1, m):
                q = A[i][c] // A[r][c]
                if q:
                    A[i] = [a - q * b for a, b in zip(A[i], A[r])]
                    U[i] = [a - q * b for a, b in zip(U[i], U[r])]
                if A[i][c]:
                    done = False
            if done:
                for i in range(r):
                    q = A[i][c] // A[r][c]
                    if q:
                        A[i] = [a - q * b for a, b in zip(A[i], A[r])]
                        U[i] = [a - q * b for a, b in zip(U[i], U[r])]
                piv.append(c)
                r += 1
                break
        if r == m:
            break
    return A, U, piv


def basis(rows, n):
    H, _, piv = hnf_u(rows, n) if rows else ([], [], [])
    return tuple(tuple(r) for r in H[:len(piv)])


def pivots(G):
    out = []
    for r in G:
        out.append(next(i for i, v in enumerate(r) if v))
    return out


def reduce(x, G):
    x = list(x)
    for r, p in zip(G, pivots(G)):
        q = x[p] // r[p]
        if q:
            x = [a - q * b for a, b in zip(x, r)]
    return tuple(x)


class Coset:
    __slots__ = ("x", "G", "n")

    def __init__(self, x, rows):
        self.n = len(x)
        self.G = basis([r for r in rows if any(r)], self.n)
        self.x = reduce(x, self.G)

    @property
    def rank(self):
        return len(self.G)

    def __contains__(self, y):
        return reduce(y, self.G) == self.x

    def __eq__(self, o):
        return self.x == o.x and self.G == o.G

    def __hash__(self):
        return hash((self.x, self.G))

    def __repr__(self):
        return f"{self.x}+{self.G}"


def solve(rows, y, n):
    """integer row vector c with c*rows = y, or None; and a basis of the kernel."""
    H, U, piv = hnf_u(rows, n)
    y = list(y)
    c = [0] * len(rows)
    for i, p in enumerate(piv):
        if y[p] % H[i][p]:
            return None, None
        q = y[p] // H[i][p]
        c = [a + q * b for a, b in zip(c, U[i])]
        y = [a - q * b for a, b in zip(y, H[i])]
    if any(y):
        return None, None
    return c, U[len(piv):]


def meet(A, B):
    """intersection of two cosets: Coset or None"""
    n = A.n
    ra, rb = len(A.G), len(B.G)
    rows = [list(r) for r in A.G] + [list(r) for r in B.G]
    d = [b - a for a, b in zip(A.x, B.x)]
    if not rows:
        return Coset(A.x, []) if not any(d) else None
    c, ker = solve(rows, d, n)
    if c is None:
        return None
    x = list(A.x)
    for q, r in zip(c[:ra], A.G):
        x = [a + q * b for a, b in zip(x, r)]
    G = []
    for k in ker:
        v = [0] * n
        for q, r in zip(k[:ra], A.G):
            v = [a + q * b for a, b in zip(v, r)]
        G.append(v)
    return Coset(x, G)


def classes(G, H, n):
    """representatives in G of G/H, H of finite index in G (both Hermite bases)."""
    # coordinates of H in the basis G
    if not G:
        return [tuple([0] * n)]
    M = []
    for h in H:
        c, _ = solve([list(r) for r in G], h, n)
        M.append(c)
    K = basis(M, len(G))
    diag = [K[i][i] for i in range(len(G))]
    out = []
    for t in product(*[range(d) for d in diag]):
        v = [0] * n
        for q, r in zip(t, G):
            v = [a + q * b for a, b in zip(v, r)]
        out.append(tuple(v))
    return out


def split25(C, others):
    """(2.5): C minus the union of `others` as a disjoint union of pieces
    (D, [D_i]) with rank D = rank C and D_i in D of smaller rank."""
    ms = [m for m in (meet(C, o) for o in others) if m is not None]
    big = [m for m in ms if m.rank == C.rank]
    small = [m for m in ms if m.rank < C.rank]
    Gp = Coset([0] * C.n, C.G)
    for m in big:
        Gp = meet(Gp, Coset([0] * C.n, m.G))
    assert Gp.rank == C.rank
    out = []
    for v in classes(C.G, Gp.G, C.n):
        D = Coset([a + b for a, b in zip(C.x, v)], Gp.G)
        if any(D.x in m for m in big):
            continue
        ds = [m for m in (meet(D, o) for o in small) if m is not None]
        out.append((D, list(dict.fromkeys(ds))))
    return out
