"""Exact check (rational arithmetic) of the criterion used in AUDIT.md, Section 8:

C a p-sphere, S a (p+1)-sphere in S^{2p+2}, A, B their spans in R^{2p+3,1}.
Condition (*): for null y in B (points of S):  T_y span(C,y)  is orthogonal to T_y S,
that is <a,b> = 0 for a in A with <a,y>=0 and b in B with <b,y>=0.

Claim: (*) for points y that span B  <=>  the orthogonal projection M: A -> B has rank one
with a timelike image (orthogonally linked spheres).

Tested: the linked position satisfies (*), three other positions violate it, and for random
rational positions (*) never holds.  This is a test, the proof is in the report.
"""
import random
import sys
from fractions import Fraction as Q

import sympy as sp

random.seed(5)


def form(n):
    return sp.diag(*([1] * (n - 1) + [-1]))


def null_points(basis, G, count):
    """Rational null vectors in the span of `basis` (columns), first column timelike-containing."""
    g = basis.T * G * basis
    k = g.shape[0]
    pts = []
    base = None
    for _ in range(4000):
        v = sp.Matrix([sp.Rational(random.randint(-6, 6)) for _ in range(k)])
        if v != sp.zeros(k, 1) and (v.T * g * v)[0] == 0:
            base = v
            break
    if base is None:
        return []
    while len(pts) < count:
        w = sp.Matrix([sp.Rational(random.randint(-9, 9)) for _ in range(k)])
        ww = (w.T * g * w)[0]
        bw = (base.T * g * w)[0]
        if ww == 0 or bw == 0:
            continue
        y = base - 2 * bw / ww * w
        assert (y.T * g * y)[0] == 0
        pts.append(basis * y)
    return pts


def star_holds(A, B, G, pts):
    for y in pts:
        ka = (y.T * G * A).nullspace()
        kb = (y.T * G * B).nullspace()
        for a in ka:
            for b in kb:
                if ((A * a).T * G * (B * b))[0] != 0:
                    return False
    return True


def rank_projection(A, B, G):
    return (B.T * G * A).rank()


def unit(n, i):
    return sp.Matrix([1 if j == i else 0 for j in range(n)])


ok = True
for p in (1, 2, 3):
    n = 2 * p + 4
    G = form(n)
    t = unit(n, n - 1)
    E = [unit(n, i) for i in range(n - 1)]
    linked_A = sp.Matrix.hstack(t, *E[: p + 1])
    linked_B = sp.Matrix.hstack(t, *E[p + 1: 2 * p + 3])
    two_pts_B = sp.Matrix.hstack(t, E[0], *E[p + 1: 2 * p + 2])
    circle_B = sp.Matrix.hstack(t, E[0], E[1], *E[p + 1: 2 * p + 1])
    s = sp.Rational(3, 5)
    c = sp.Rational(4, 5)
    tilted = [c * E[p + 1] + s * E[0]] + E[p + 2: 2 * p + 3]
    tilted_B = sp.Matrix.hstack(t, *tilted)
    cases = {
        "orthogonally linked": (linked_A, linked_B, True),
        "orthogonal in two points": (linked_A, two_pts_B, False),
        "common circle": (linked_A, circle_B, False),
        "linked, not orthogonally": (linked_A, tilted_B, False),
    }
    for name, (A, B, expected) in cases.items():
        assert A.rank() == p + 2 and B.rank() == p + 3
        pts = null_points(B, G, p + 6)
        assert sp.Matrix.hstack(*pts).rank() == p + 3
        res = star_holds(A, B, G, pts)
        rk = rank_projection(A, B, G)
        ok &= res == expected and (rk == 1) == expected
        print(f"p={p} {name}: (*) {res}, rank of the projection {rk}")
    trials = violated = 0
    while trials < 5:
        A = sp.Matrix.hstack(t, *[E[i] * 5 + sp.Matrix([random.randint(-1, 1) for _ in range(n)]) for i in range(p + 1)])
        B = sp.Matrix.hstack(t, *[E[i] * 5 + sp.Matrix([random.randint(-1, 1) for _ in range(n)]) for i in range(p + 1, 2 * p + 3)])
        if A.rank() < p + 2 or B.rank() < p + 3:
            continue
        pts = null_points(B, G, p + 6)
        if len(pts) == 0 or sp.Matrix.hstack(*pts).rank() < p + 3:
            continue
        trials += 1
        rk = rank_projection(A, B, G)
        res = star_holds(A, B, G, pts)
        violated += (not res)
        ok &= (rk == 1) == res
    print(f"p={p} random positions near the linked one: (*) violated in {violated} of {trials}")
print("ALL AS CLAIMED:", ok)
sys.exit(0 if ok else 1)
