#!/usr/bin/env python3
"""Model test for items (a), (e): the L^2 step of Proposition 7.1 on sets with very many scales and very many coincidences.

n = 3, d = 2, U = identity, exact frequencies z = (xi, |xi|^2), xi in A x A with A lacunary or a Cantor type set
(every pair of axis-parallel sides gives coincidences xi-xi' = xi''-xi''' with equal |.|^2-differences).  Exact integers.
For EVERY dyadic R at once:  h_Q = off-diagonal part of |F_Q|^2, restricted to |zeta| <= R (all smaller scales together).
  O(zeta) = sum of m_Q over the squares Q that really have the frequency zeta
  (i)  O(zeta) <= mass of the strip {|2 xi.delta - delta_0| <= 2 sqrt2 R |delta|} (one slab of half-width sqrt2 R),
  (ii) || sum_Q h_Q ||_2^2 <= max_zeta O(zeta) * sum_Q m_Q^{-1} ||h_Q||_2^2.
"""
from collections import defaultdict
from fractions import Fraction
import random


def test(A, B, wt, name):
    pts = [(x, y) for x in A for y in B]
    a = {p: wt(i, p) for i, p in enumerate(pts)}
    tot = sum(v * v for v in a.values())
    top = max(max(abs(p[0]), abs(p[1])) for p in pts).bit_length()
    worst2, worst1, maxO, nR = Fraction(0), Fraction(0), Fraction(0), 0
    fine2, fine1, nfine, sup_overlap = Fraction(0), Fraction(0), 0, 0
    for e in range(1, top + 1):
        cells = defaultdict(list)
        for p in pts:
            cells[(p[0] >> e, p[1] >> e)].append(p)
        coef = defaultdict(lambda: defaultdict(int))
        mQ = {}
        for Q, ps in cells.items():
            mQ[Q] = sum(a[p] ** 2 for p in ps)
            if len(ps) < 2:
                continue
            n2 = {p: p[0] ** 2 + p[1] ** 2 for p in ps}
            for p in ps:
                for q in ps:
                    if p != q:
                        dx, dy = p[0] - q[0], p[1] - q[1]
                        coef[(dx, dy, n2[p] - n2[q])][Q] += a[p] * a[q]
        if not coef:
            continue
        nR += 1
        lhs, rhs, Omax = 0, Fraction(0), 0
        fine = 4 * max(mQ.values()) <= tot      # no cell has more than a quarter of the mass
        nfine += fine
        for z, cs in coef.items():
            lhs += sum(cs.values()) ** 2
            for Q, c in cs.items():
                rhs += Fraction(c * c, mQ[Q])
            O = sum(mQ[Q] for Q in cs)
            Omax = max(Omax, O)
        # (i) for the frequencies with a large overlap
        big = [z for z, cs in coef.items() if 2 * sum(mQ[Q] for Q in cs) >= Omax][:400]
        R2 = 1 << (2 * e)
        for (dx, dy, d0) in big:
            D2 = dx * dx + dy * dy
            strip = sum(a[p] ** 2 for p in pts if (2 * (p[0] * dx + p[1] * dy) - d0) ** 2 <= 8 * R2 * D2)
            O = sum(mQ[Q] for Q in coef[(dx, dy, d0)])
            assert O <= strip
            worst1 = max(worst1, Fraction(O, strip))
            if fine:
                fine1 = max(fine1, Fraction(O, strip))
                sup_overlap = max(sup_overlap, len(coef[(dx, dy, d0)]))
        assert lhs <= Omax * rhs
        worst2 = max(worst2, Fraction(lhs) / (Omax * rhs))
        if fine:
            fine2 = max(fine2, Fraction(lhs) / (Omax * rhs))
        maxO = max(maxO, Fraction(Omax, tot))
    print(f"{name:26s} caps={len(pts):4d} dyadic R tested={nR:4d}  max O(zeta)/slab mass={float(worst1):.3f}  "
          f"max ||sum h_Q||^2/(max O * sum m_Q^-1||h_Q||^2)={float(worst2):.3f}  max O/total={float(maxO):.3f}\n{'':26s}   only R with all m_Q <= total/4: {nfine:3d} scales, max O/slab={float(fine1):.3f}, "
          f"max L2 ratio={float(fine2):.3f}, max number of cells with a common frequency={sup_overlap}", flush=True)


def lac(M, g):
    return [g ** k for k in range(M)]


def cantor(depth, g):
    s = [0]
    for k in range(depth):
        s = [x + e * g ** k for x in s for e in (0, 1)]
    return s


rnd = random.Random(3)
for M, g in ((8, 8), (12, 8), (16, 8), (16, 64)):
    test(lac(M, g), lac(M, g), lambda i, p: 1, f"lacunary x lacunary M={M} g={g}")
test(lac(16, 8), lac(16, 8), lambda i, p: rnd.choice((1, 1, 1, 2, 5)), "lacunary, random weights")
for dep, g in ((3, 16), (4, 16), (4, 256)):
    test(cantor(dep, g), cantor(dep, g), lambda i, p: 1, f"Cantor x Cantor {dep} g={g}")
test(cantor(4, 64), lac(16, 16), lambda i, p: 1, "Cantor x lacunary")
