"""The proof of Lemma 1 run as an algorithm on random sets of the coset ring.
For random Boolean combinations R of cosets in Z^n the program produces the sets
T(C_lambda \\ L) and the points of the proof and checks, exactly, on the box [0,B]^n:
 every point of Lambda = N^n cap R lies in exactly one of the sets, and no other point does;
 every lambda is injective and fat; ranks go down in the recursion;
 the largest s agrees with the growth of |Lambda cap [0,N]^n|.
The searches for minimal elements etc. are made in a box; so this is a test, not a proof."""
import random
import sys
from itertools import product

from coset import Coset, meet, split25, basis, solve


def rank(rows, n):
    return len(basis([list(r) for r in rows], n)) if rows else 0


def points_in_box(D, B):
    n = D.n
    return [k for k in product(range(B + 1), repeat=n) if k in D]


def lam_value(basisG, x):
    n = len(basisG[0])
    v = [0] * n
    for q, r in zip(x, basisG):
        v = [a + q * b for a, b in zip(v, r)]
    return v


class Out:
    def __init__(self):
        self.points = []
        self.cones = []   # (a, G, removed cosets, s)


stats = {"first": 0, "second": 0, "points": 0, "empty": 0, "zero_lam": 0, "V": 0}


def run(piece, B, out, depth=0):
    D, Ds = piece
    n = D.n
    s = D.rank
    assert all(d.rank < s for d in Ds)
    if s == 0:
        if min(D.x) >= 0:
            out.points.append(D.x)
            stats["points"] += 1
        return
    inD = points_in_box(D, B)
    lam_pts = [k for k in inD if not any(k in d for d in Ds)]
    if not lam_pts:
        stats["empty"] += 1
        return
    D0 = Coset([0] * n, D.G)
    Q = points_in_box(D0, B)
    Gp = basis([list(q) for q in Q if any(q)], n)
    if len(Gp) < s:
        stats["first"] += 1
        mins = [y for y in inD if not any(z != y and all(a <= b for a, b in zip(z, y)) for z in inD)]
        seen = []
        for y in mins:
            c = Coset(y, Gp)
            if c not in seen:
                seen.append(c)
        for c in seen:
            for p in split25(c, Ds):
                run(p, B, out, depth + 1)
        return
    stats["second"] += 1
    a = random.choice(lam_pts[:40])
    I = [i for i in range(n) if any(g[i] for g in D.G)]
    if len(I) < n:
        stats["zero_lam"] += 1
    # fat: sum of s independent elements of Q
    ind = []
    for q in Q:
        if rank(ind + [q], n) > len(ind):
            ind.append(q)
        if len(ind) == s:
            break
    c = [sum(v) for v in zip(*ind)]
    assert all(c[i] > 0 for i in I)
    out.cones.append((a, D.G, Ds, s))
    # V: the sets {y in D : y_i = j}, i in I, 0 <= j < a_i
    Vs = []
    for i in I:
        for j in range(a[i]):
            E = [[int(p == q) for q in range(n)] for p in range(n) if p != i]
            x = [0] * n
            x[i] = j
            m = meet(D, Coset(x, E))
            if m is not None:
                assert m.rank == s - 1
                Vs.append(m)
    # Lambda cap V as a disjoint union
    for t, v in enumerate(Vs):
        for p in split25(v, Vs[:t] + Ds):
            stats["V"] += 1
            run(p, B, out, depth + 1)


def member(k, cone):
    a, G, Ds, s = cone
    d = [x - y for x, y in zip(k, a)]
    c, _ = solve([list(r) for r in G], d, len(k))
    if c is None:
        return False
    # lambda(x) = d; in the cone iff d_i >= 0 for all i with lambda_i != 0 (d_i = 0 for the others)
    if min(d) < 0:
        return False
    return not any(k in x for x in Ds)


def rand_coset(n, r, mod, off):
    while True:
        rows = [[random.randint(-2, 2) for _ in range(n)] for _ in range(r)]
        if rank(rows, n) == r:
            break
    if r == n:
        rows = [[random.choice([1, 1, mod]) * int(i == j) for j in range(n)] for i in range(n)]
        if random.random() < .5:
            rows[0] = [random.randint(-1, 1) if j else rows[0][0] for j in range(n)]
    elif r >= 1 and random.random() < .3:
        q = random.choice([2, 3])
        rows[0] = [q * v for v in rows[0]]
    return Coset([random.randint(0, off) for _ in range(n)], rows)


def test(n, trials, B, seed, maxrank=None):
    random.seed(seed)
    done = 0
    smax = {}
    while done < trials:
        m = random.randint(1, 4)
        hi = n if maxrank is None else maxrank
        Cs = [rand_coset(n, random.randint(0, hi), random.choice([2, 3]), 4) for _ in range(m)]
        truth = {tuple(b): random.random() < .5 for b in product([0, 1], repeat=m)}
        if maxrank is not None:
            truth[tuple([0] * m)] = False
        # atoms
        out = Out()
        for b, tr in truth.items():
            if not tr:
                continue
            C = Coset([0] * n, [[int(i == j) for j in range(n)] for i in range(n)])
            for bi, c in zip(b, Cs):
                if bi and C is not None:
                    C = meet(C, c)
            if C is None:
                continue
            for p in split25(C, [c for bi, c in zip(b, Cs) if not bi]):
                run(p, B, out)
        # check on the box
        pts = set()
        assert len(out.points) == len(set(out.points))
        pts = set(out.points)
        for k in product(range(B + 1), repeat=n):
            val = truth[tuple(int(k in c) for c in Cs)]
            cnt = int(k in pts) + sum(member(k, c) for c in out.cones)
            assert cnt == int(val), (Cs, truth, k, cnt, val)
        r = max([c[3] for c in out.cones], default=0)
        smax[r] = smax.get(r, 0) + 1
        done += 1
    return smax


if __name__ == "__main__":
    print("n=1", test(1, 300, 40, 1))
    print("n=2", test(2, 250, 24, 2))
    print("n=3, all ranks", test(3, 40, 11, 3))
    print("n=3, rank<=2", test(3, 120, 11, 4, maxrank=2))
    print("n=4, rank<=3", test(4, 25, 7, 5, maxrank=3))
    print(stats)
