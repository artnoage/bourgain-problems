#!/usr/bin/env python3
"""Exact brute force tests of the structural inequalities of Sections 4 and 5 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md.
  A  d_iota <= <i1><i2>, (4.3), the inequality in the proof of Lemma 4.7(a), (4.12)-type inequality for i >= 2h
  B  (4.11) for monomials with (2.5) (unfolded index), random R_j, best constants C_L
  C  Lemma 5.4(a), (b) with the definitions of i_1, i_2, v_1, v_2, V_2 of Section 3.3 (all orders of ties)
  D  Lemma 3.11(a) for all quadruples with b <= 600, Lemma 5.4(c) second and third case
Everything in integers / fractions."""
import itertools, random, sys
from fractions import Fraction as F
from collections import Counter, defaultdict
random.seed(20261231)

# ---------------------------------------------------------------- A
def d(i, j):
    if isinstance(i, tuple): return F(1, j**8)
    if isinstance(j, tuple): return F(1, i**8)
    return F(1) if i == j else F(min(max(i, j), abs(i-j)**8))
def ang(i): return F(1) if isinstance(i, tuple) else F(i)
E = [frozenset(), frozenset([1]), frozenset([2]), frozenset([1, 2])]
def omega(A, e, io, u, um, up):
    i, j = io
    if e == E[0]: return min([u[a] for a in A]) if A else up
    if e == E[1]: return 1/ang(i)
    if e == E[2]: return 1/ang(j)
    return 1/(um*d(i, j))
def oflat(e, io, um): return um if e == E[0] else omega((), e, io, {}, um, None)
def osharp(e, io, z, H):
    i, j = io
    if e == E[0]: return z**3
    if e == E[1]: return z**2/F(i)
    if e == E[2]: return z**2/F(j)
    return (F(1) if (i in H or j in H) else z)/d(i, j)
quads = []
for b in range(2, 80):
    for a in range(1, b):
        for c in range(a+1, b):
            dd = a*a+b*b-c*c
            if dd < c*c: break
            r = int(dd**0.5+0.5)
            if r*r == dd and c <= r < b: quads.append((a, b, c, r))
for i in range(1, 400):
    for j in range(1, 400): assert d(i, j) <= i*j and d(i, j) == d(j, i) and (i < 2*j or i == 2 or d(i, j) == i)
for j in range(1, 400): assert d(quads[0], j) <= j
n = 0
for trial in range(250):
    L = list(range(3)); um = F(1, random.randint(2, 10**6)); up = um*random.randint(1, 1000); up = min(up, F(1))
    u = {a: um+(up-um)*F(random.randint(0, 10), 10) for a in L}
    t = random.random()
    if t < .6: io = (random.randint(1, 60), random.randint(1, 60))
    elif t < .8: io = (random.choice(quads), random.randint(1, 60))
    else: io = (random.randint(1, 60), random.choice(quads))
    subs = [frozenset(c) for r in range(4) for c in itertools.combinations(L, r)]
    z = um*F(random.randint(1, 10), 10); H = set(random.sample(range(1, 61), random.randint(0, 40)))
    for e in E:
        for f in E:
            if e & f: continue
            assert oflat(e, io, um)*oflat(f, io, um) <= um*oflat(e | f, io, um)
            if not any(isinstance(x, tuple) for x in io):
                assert osharp(e, io, z, H)*oflat(f, io, um) <= um*osharp(e | f, io, z, H), ("4.7", io, e, f)
            for A in subs:
                for B in subs:
                    lhs = omega(A, e, io, u, um, up)*omega(B, f, io, u, um, up); rhs = omega(A | B, e | f, io, u, um, up)
                    for h in A & B: assert lhs <= u[h]*rhs, ("4.3a", io, e, f, A, B)
                    assert lhs <= up*rhs
                    assert omega(A | B, e, io, u, um, up) <= omega(A, e, io, u, um, up)
                    n += 1
print("A  (4.2), (4.3), Lemma 4.7:", n, "cases ok")

# ---------------------------------------------------------------- B
def test411(N, sizes, trials):
    modes = [m for m in range(-N, N+1) if m]
    n = 0; tight = F(0)
    allmon = defaultdict(list)
    lets = [(m, s) for m in modes for s in (1, -1)]
    for size in sizes:
        for c in itertools.combinations_with_replacement(lets, size):
            if sum(s for _, s in c) == 0 and sum(m*s for m, s in c) == 0: allmon[size].append(c)
    mons = [c for size in sizes for c in allmon[size]]
    for trial in range(trials):
        close = set()
        for m in range(1, N+1):
            if random.random() < .3: close |= {m, -m}
        CR = random.choice([1, 2, 3])
        R = {}
        for m in range(1, N+1): R[m] = R[-m] = F(1) if m in close else F(1, random.choice([1, 2, 5, 50, 10**4, 10**9]))
        CL = F(1)
        for j in range(1, N+1):
            for jp in range(1, N+1):
                r = max(2, -(-j//jp))                      # smallest r >= 2 with jp >= j/r: worst case of (4.10)
                CL = max(CL, R[jp]/(r**CR*R[j]))
        for c in random.sample(mons, min(len(mons), 3000)):
            # letters: far z, zbar; close e^{+-i theta} (conjugate ones cancel) plus possibly y's
            cc = Counter(c)
            for m in close:
                k = min(cc[(m, 1)], cc[(m, -1)]); cc[(m, 1)] -= k; cc[(m, -1)] -= k
            cc = +cc
            ny = random.randint(0, 2) if close else 0
            r = sum(cc.values())+ny
            if r == 0: continue
            rho2 = F(1)
            for (m, _), mult in cc.items():
                if m not in close: rho2 *= R[m]**mult
            for (m, _) in cc:
                rhs = CL*F(max(r, 1))**CR*R[m]
                assert rho2 <= rhs*rhs, (c, m)
                tight = max(tight, rho2/(rhs*rhs))
            n += 1
    return n, tight
print("B  (4.11):", test411(3, (2, 4, 6), 150), "(monomials, largest ratio lhs^2/rhs^2)")

# ---------------------------------------------------------------- C
br = abs
def V(lam, l):
    """possible values of V_l (all orders of ties among the simple pairs)"""
    modes = set(m for (m, _) in lam)
    sp = sorted([m for m in modes if lam[(m, 1)] == 1 and lam[(m, -1)] == 1], key=lambda m: -abs(m))
    if not sp: return {F(1)}
    vals = set()
    top = abs(sp[0])
    first = [m for m in sp if abs(m) == top]
    for i1 in first:
        rest = [m for m in sp if m != i1]
        if l == 1 or not rest: rems = [{i1}]
        else:
            t2 = max(abs(m) for m in rest); rems = [{i1, m} for m in rest if abs(m) == t2]
        for rem in rems:
            v = max([1]+[abs(m) for (m, s) in lam if m not in rem])
            vals.add(max(F(1), F(abs(i1), v)))
    return vals
def pairs(j): return [((j, 1), (j, -1)), ((-j, 1), (-j, -1)), ((j, 1), (-j, -1)), ((-j, 1), (j, -1))]
def mom(ls): return sum(m*s for m, s in ls)
def testC(sizeprime, R, Imax, second):
    lets = [(m, s) for m in range(-R, R+1) if m for s in (1, -1)]
    na = nb = 0; ta = tb = F(0)
    for lp in itertools.combinations_with_replacement(lets, sizeprime):
        if sum(s for _, s in lp): continue
        p = mom(lp); mx = max([1]+[abs(m) for m, _ in lp])
        if not second:
            r = sizeprime+2
            if r < 4: continue
            cand = range(1, Imax+1) if p == 0 else ([abs(p)//2] if p % 2 == 0 else [])
            for i in cand:
                for t, pr in enumerate(pairs(i)):
                    if mom(pr)+p: continue
                    lam = Counter(lp); lam.update(pr)
                    for v2 in V(lam, 2):
                        q_ = F(i)/v2/(r*mx); assert q_ <= 1, ("5.4a", lp, pr); ta = max(ta, q_)
                    if t >= 2: assert 2*i <= r*mx
                    na += 1
        else:
            r = sizeprime+4
            js = range(1, Imax+1)
            for i in js:
                for j in range(1, i):
                    # possible momenta of the two pairs: 0, +-2i, +-2j, +-2i+-2j
                    if -p not in (0, 2*i, -2*i, 2*j, -2*j, 2*i+2*j, 2*i-2*j, -2*i+2*j, -2*i-2*j): continue
                    for pr in pairs(i):
                        for pr2 in pairs(j):
                            if mom(pr)+mom(pr2)+p: continue
                            lam = Counter(lp); lam.update(pr); lam.update(pr2)
                            for v2 in V(lam, 2):
                                q_ = d(i, j)/v2/F(r*mx)**8; assert q_ <= 1, ("5.4b", lp, pr, pr2); tb = max(tb, q_)
                            nb += 1
    return na, float(ta), nb, float(tb)
print("C  Lemma 5.4(a), r=4:", testC(2, 30, 90, False)[:2])
print("   Lemma 5.4(a), r=6:", testC(4, 7, 60, False)[:2])
print("   Lemma 5.4(b), r=4:", testC(0, 1, 60, True)[2:])
print("   Lemma 5.4(b), r=6:", testC(2, 14, 45, True)[2:])
print("   Lemma 5.4(b), r=8:", testC(4, 4, 24, True)[2:])
def randomC(trials):
    """larger random monomials, also r = 10, 12, with modes on very different scales"""
    n = 0
    for _ in range(trials):
        size = random.choice([2, 4, 6, 8]); sc = random.choice([3, 10, 100, 1000])
        lp = []
        for t in range(size//2):
            a, b = [random.choice((1, -1))*random.randint(1, sc) for _ in range(2)]
            if random.random() < .4: b = a
            lp += [(a, 1), (b, -1)]
        p = mom(lp); mx = max(abs(m) for m, _ in lp); r = size+4
        i, j = random.randint(1, 20*sc), random.randint(1, 20*sc)
        t = random.random()
        if p % 2 == 0 and p:
            if t < .3: i = abs(p)//2
            elif t < .6: j = abs(p)//2
            elif t < .9: i = j+random.choice((1, -1))*abs(p)//2
        if i == j or i < 1 or j < 1: continue
        for pr in pairs(i):
            for pr2 in pairs(j):
                if mom(pr)+mom(pr2)+p: continue
                lam = Counter(lp); lam.update(pr); lam.update(pr2)
                for v2 in V(lam, 2): assert d(i, j)/v2 <= F(r*mx)**8, (lp, pr, pr2)
                for v2 in V(lam, 2):                       # Lemma 5.4(a) for lambda' + pair_j (r letters), pair of mode i
                    m2 = max(mx, j); assert F(i)/v2 <= r*m2
                n += 1
    return n
print("   random, up to 12 letters:", randomC(200000), "cases ok")

# ---------------------------------------------------------------- D
nq = 0; worst1 = F(0); worst2 = F(10**9)
for b in range(2, 601):
    for c in range(1, b):
        # a^2 = c^2 + d^2 - b^2, c <= d < b
        for dd in range(max(c, int((b*b-c*c)**0.5)), b):
            a2 = c*c+dd*dd-b*b
            if a2 <= 0: continue
            a = int(a2**0.5+0.5)
            if a*a != a2 or a >= c: continue
            kz = F(1, a*a)+F(1, b*b)-F(1, c*c)-F(1, dd*dd)
            k4 = F(1, a**4)+F(1, b**4)-F(1, c**4)-F(1, dd**4)
            assert kz > 0 and 0 < k4 <= F(3, a*a)*kz and kz >= F(1, 2*a**4)
            assert kz == F((a*a+b*b)*(c*c-a*a)*(dd*dd-a*a), a*a*b*b*c*c*dd*dd)
            worst1 = max(worst1, k4*a*a/(3*kz)); worst2 = min(worst2, 2*kz*a**4)
            # Lemma 5.4(c), 2nd case: one mirrored pair, 2j <= r v, j in supp kappa; at most |kappa_j| <= 2 times C_0^r; 3rd case: v >= a
            assert 4 <= 8*a**4*kz
            nq += 1
print("D  Lemma 3.11(a):", nq, "quadruples with b <= 600; max sum kappa_j j^-4/(3 a^-2 kz) = %.4f, min 2 a^4 kz = %.4f" % (worst1, worst2))
