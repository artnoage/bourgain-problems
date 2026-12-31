#!/usr/bin/env python3
"""Check by an auditor of the CONTRADICTIONS in Section 6 in the limit w->0 (all relations exact).

Along a fixed orbit all transports are orthogonal, so lines and planes along the orbit are just lines and planes of R^4.
N=span(e1,e2).  Lines run over the 40 lines spanned by vectors with entries -1,0,1; planes over all planes spanned by two
of these lines.  For every leaf we list the relations that the text derives for the failing paths, and look for an assignment
that satisfies all of them and is not excluded by the spreading rule

  (S) (Lemma 4.2) at a 0-free time a line of the next (previous) gap is not a function of the left (right) data.  It is such a
      function if it lies in a known plane P and is orthogonal to a known line f with P_P f != 0  (dim P=2).

Exact integer arithmetic."""
import itertools

V = [v for v in itertools.product((-1, 0, 1), repeat=4) if any(v) and next(x for x in v if x) > 0]
assert len(V) == 40
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
N = ((1, 0, 0, 0), (0, 1, 0, 0))
Np = ((0, 0, 1, 0), (0, 0, 0, 1))


def rank(rows):
    from fractions import Fraction
    m = [list(map(Fraction, r)) for r in rows]
    rk = 0
    for c in range(4):
        p = next((i for i in range(rk, len(m)) if m[i][c]), None)
        if p is None:
            continue
        m[rk], m[p] = m[p], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][c]:
                f = m[i][c] / m[rk][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk


inside = lambda l, P: rank(P + (l,)) == 2                  # l in P
orth = lambda l, P: all(dot(l, p) == 0 for p in P)         # l perp P
planes = {}
for a, b in itertools.combinations(V, 2):
    key = tuple(l for l in V if inside(l, (a, b)))
    planes.setdefault(key, (a, b))
planes = list(planes.values())


def determined(l, P, f):
    """l in P, l perp f, P_P f != 0: l is a function of (P,f)"""
    return inside(l, P) and dot(l, f) == 0 and not orth(f, P)


def leaf(name, gen):
    tot = surv = 0
    ex = None
    for relations_hold, excluded, data in gen:
        if relations_hold:
            tot += 1
            if not excluded:
                surv += 1
                ex = data
    print("%-74s assignments with all relations: %6d, not excluded: %d %s" % (name, tot, surv, ex if surv else ""))
    return surv


bad = 0
# t_g in V, t_c=t_{g_c} in V
bad += leaf("(A) a wrong: Pi_v1=Pi_om in {N,N'}, t_g in Pi_om, but not t_g in Pi_v1",
            ((inside(g, P) and not inside(g, P), False, (g, P)) for g in V for P in (N, Np)))
bad += leaf("(A) a true: t_g in Pi_v1 and (Lemma 5.10) t_g not in Pi_v1",
            ((inside(g, P) and not inside(g, P), False, (g, P)) for g in V for P in planes))
bad += leaf("(B0): t_g perp t_g", ((dot(g, g) == 0, False, g) for g in V))
bad += leaf("(B1) b wrong: t_g perp t_c and not t_g perp t_c", ((dot(g, c) == 0 and dot(g, c) != 0, False, 0) for g in V for c in V))
bad += leaf("(B2): b true, t_c in N, claim t_g in N' wrong; t_c determined from the left",
            ((dot(g, c) == 0 and inside(c, N) and not inside(g, Np), determined(c, N, g), (g, c)) for g in V for c in V))
bad += leaf("(B3): t_g in N', t_c in N, Pi_i=Pi_om in {N,N'}, t_g in Pi_om; c wrong",
            ((inside(g, Np) and inside(c, N) and inside(g, P) and not (inside(g, P) and orth(c, P)), False, (g, c, P))
             for g in V for c in V for P in (N, Np)))
bad += leaf("(B2-): t_a=t_{om_c-1} in N', t_a perp t_g, claim t_g in N wrong; t_a determined from the right",
            ((dot(g, a) == 0 and inside(a, Np) and not inside(g, N), determined(a, Np, g), (g, a)) for g in V for a in V))
bad += leaf("Case 2 (u0,v0): type constant, but consecutive planes different", ((P != P, False, P) for P in (N, Np)))
bad += leaf("Case 2 (u1,v1): Pi_u1=N', Pi_v1=N, Pi_u1=Pi_v1", ((P == Np and P == N, False, P) for P in planes))
bad += leaf("Case 3.1: t_j perp t_c (6.3); t_j in N (B2-); t_c in N (5.11a); t_c determined from the left",
            ((dot(j, c) == 0 and inside(j, N) and inside(c, N), determined(c, N, j), (j, c)) for j in V for c in V))
bad += leaf("Case 3.2.1(x1): Pi_i perp t_c; Pi_i=N' (5.9); t_c in N' (B2)",
            ((orth(c, P) and P == Np and inside(c, Np), False, (c, P)) for c in V for P in (N, Np)))
bad += leaf("Case 3.2.1(x2): t_a perp t_c (6.4); t_c in N' (B2); t_a in N' (5.11b); t_a determined from the right",
            ((dot(a, c) == 0 and inside(c, Np) and inside(a, Np), determined(a, Np, c), (a, c)) for a in V for c in V))
bad += leaf("Case 3.2.2(x1): Pi_i perp t_c, t_c in Pi_ic=Pi_i", ((orth(c, P) and inside(c, P), False, (c, P)) for c in V for P in planes))
bad += leaf("Case 3.2.2(x2): t_a perp t_c; t_a,t_c in Pi; t_c determined from the left",
            ((dot(a, c) == 0 and inside(a, P) and inside(c, P), determined(c, P, a), (a, c, P)) for a in V for c in V for P in planes))
print("(6.4): t_a in Pi_i1, Pi_i1 perp t_c  =>  t_a perp t_c:",
      all(dot(a, c) == 0 for P in planes for a in V if inside(a, P) for c in V if orth(c, P)))
print("leaves with a surviving assignment:", bad)
# control: leave out one relation at a time in the two most delicate leaves
print("controls (one relation left out, so that assignments must survive):")
leaf("  3.1 without t_j in N", ((dot(j, c) == 0 and inside(c, N), determined(c, N, j), (j, c)) for j in V for c in V))
leaf("  3.1 without t_c in N", ((dot(j, c) == 0 and inside(j, N), determined(c, N, j), (j, c)) for j in V for c in V))
leaf("  3.2.1(x2) without t_c in N' ", ((dot(a, c) == 0 and inside(a, Np), determined(a, Np, c), (a, c)) for a in V for c in V))
leaf("  3.2.2(x2) without t_a in Pi", ((dot(a, c) == 0 and inside(c, P), determined(c, P, a), (a, c, P)) for a in V for c in V for P in (N, Np)))
