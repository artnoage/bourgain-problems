#!/usr/bin/env python3
"""Brute force tests of the structural inequalities of Sections 4 and 5:
(4.2) all three lines; (4.10); (5.10) both inequalities (with the definition of V_1, V_2 of Section 3.3);
the combinatorial factor in (5.9) for one, two and three derivatives."""
import itertools, random, math
from fractions import Fraction as F
from collections import Counter
random.seed(1)
br = lambda n: max(1, abs(n))

# ------------------------------------------------------------------ (4.2)
def d(i, j): return 1 if i == j else max(br(i), br(j))
def omega(A, e, iota, u, um, up):
    i, j = iota
    if e == frozenset(): return min([u[a] for a in A]) if A else up
    if e == frozenset([1]): return F(1, br(i))
    if e == frozenset([2]): return F(1, br(j))
    return F(1)/(um*d(i, j))
def omegaflat(e, iota, um):
    i, j = iota
    if e == frozenset(): return um
    if e == frozenset([1]): return F(1, br(i))
    if e == frozenset([2]): return F(1, br(j))
    return F(1)/(um*d(i, j))
E = [frozenset(), frozenset([1]), frozenset([2]), frozenset([1, 2])]
cnt = 0
for trial in range(400):
    L = list(range(4))
    um = F(1, random.randint(50, 100)); up = F(1, random.randint(1, 5))
    u = {a: um+(up-um)*F(random.randint(0, 10), 10) for a in L}
    iota = (random.randint(-6, 6), random.randint(-6, 6))
    subsets = [frozenset(c) for r in range(5) for c in itertools.combinations(L, r)]
    for A in subsets:
        for B in subsets:
            for e in E:
                for f in E:
                    if e & f: continue
                    lhs = omega(A, e, iota, u, um, up)*omega(B, f, iota, u, um, up)
                    rhs = omega(A | B, e | f, iota, u, um, up)
                    for h in A & B:
                        assert lhs <= u[h]*rhs, ("4.2a", A, B, e, f, h)
                    assert lhs <= up*rhs, ("4.2b", A, B, e, f)
                    assert omegaflat(e, iota, um)*omegaflat(f, iota, um) <= um*omegaflat(e | f, iota, um)
                    # monotonicity in A
                    assert omega(A | B, e, iota, u, um, up) <= omega(A, e, iota, u, um, up)
                    cnt += 1
print("(4.2): ", cnt, "cases ok")

# ------------------------------------------------------------------ (5.10), V_1, V_2
def V(lam, l):
    """lam: Counter of letters (n,+1/-1). returns set of possible values of V_l (ties in the order of simple pairs)"""
    modes = set(n for (n, _) in lam)
    sp = [n for n in modes if lam[(n, 1)] == 1 and lam[(n, -1)] == 1]
    if not sp: return {F(1)}
    vals = set()
    for perm in set(itertools.permutations(sp)):
        if any(br(perm[t]) < br(perm[t+1]) for t in range(len(perm)-1)): continue
        rem = set(perm[:l])
        v = max([1]+[br(n) for (n, sg) in lam if n not in rem])
        vals.add(max(F(1), F(br(perm[0]), v)))
    return vals
cnt = 0
R = range(-5, 6)
letters = [(n, sg) for n in R for sg in (1, -1)]
for size in range(0, 4):
    for lamp in itertools.combinations_with_replacement(letters, size):
        prod = 1
        for (n, _) in lamp: prod *= br(n)
        for i in R:
            lam = Counter(lamp); lam[(i, 1)] += 1; lam[(i, -1)] += 1
            for v2 in V(lam, 2):
                assert F(br(i))/v2 <= prod, ("5.10a", lamp, i)
            if size <= 2:
                for j in R:
                    if j == i: continue
                    lam2 = Counter(lam); lam2[(j, 1)] += 1; lam2[(j, -1)] += 1
                    for v2 in V(lam2, 2):
                        assert F(d(i, j))/v2 <= prod, ("5.10b", lamp, i, j)
            cnt += 1
print("(5.10):", cnt, "cases ok")

# ------------------------------------------------------------------ (5.9): derivatives of  I_i^t  and the numbers of orderings
def orderings(c):
    r = sum(c.values()); x = math.factorial(r)
    for v in c.values(): x //= math.factorial(v)
    return x
cnt = 0
for trial in range(20000):
    modes = [1, 2, 3, 4]
    c = Counter()
    for m_ in modes:
        t = random.randint(0, 3)
        if t: c[(m_, 1)] = t; c[(m_, -1)] = t
    # an arbitrary index part on other modes
    for m_ in (7, 8):
        t = random.randint(0, 2)
        if t: c[(m_, random.choice((1, -1)))] += t
    r = sum(c.values())
    # first derivative with respect to I_i,  i with t>=1
    act = [m_ for m_ in modes if c[(m_, 1)] >= 1]
    if not act: continue
    i = random.choice(act); t = c[(i, 1)]
    c1 = Counter(c); c1[(i, 1)] -= 1; c1[(i, -1)] -= 1; c1 = +c1
    assert orderings(c)*t <= r**2*orderings(c1)
    assert F(orderings(c), orderings(c1)) == F(r*(r-1), t*t)
    act2 = [m_ for m_ in modes if c1[(m_, 1)] >= 1]
    if act2:
        j = random.choice(act2)
        fac = t*(c[(j, 1)] if j != i else t-1)
        c2 = Counter(c1); c2[(j, 1)] -= 1; c2[(j, -1)] -= 1; c2 = +c2
        assert orderings(c)*fac <= r**4*orderings(c2)
        act3 = [m_ for m_ in modes if c2[(m_, 1)] >= 1]
        if act3:
            h = random.choice(act3); fac3 = fac*c2[(h, 1)]
            c3 = Counter(c2); c3[(h, 1)] -= 1; c3[(h, -1)] -= 1; c3 = +c3
            assert orderings(c)*fac3 <= r**6*orderings(c3)
    cnt += 1
print("(5.9):", cnt, "cases ok")

# ------------------------------------------------------------------ (4.10)
# R_j given by a random nonincreasing 'moderate' function; C_L, C_R computed as the best constants for given C_R
def test410(trials=3000):
    n = 0
    N = 6
    for trial in range(trials):
        modes = list(range(-N, N+1))
        close = set(random.sample(modes, random.randint(0, 4)))
        CR = random.choice([1, 2, 3])
        Rr = {j: (1.0 if j in close else random.random()**random.choice([1, 3, 8])) for j in modes}
        # smallest C_L such that (4.9) holds for all r = 2..12
        CL = 1.0
        for j in modes:
            for jp in modes:
                for r in range(2, 13):
                    if br(jp) >= br(j)/r:
                        CL = max(CL, Rr[jp]/(r**CR*Rr[j]))
        for _ in range(60):
            # random monomial with momentum zero: letters: far: z, zbar ; close: e^{+-i theta}, y
            deg = random.randint(1, 7)
            lets = [(random.choice(modes), random.choice(("+", "-", "y"))) for _ in range(deg)]
            lets = [(j, (t if (t != "y" or j in close) else "+")) for (j, t) in lets]
            chg = sum({"+": 1, "-": -1, "y": 0}[t] for (_, t) in lets)
            mom = sum({"+": 1, "-": -1, "y": 0}[t]*j for (j, t) in lets)
            # close the monomial with letters of charge -chg and momentum -mom if possible
            for _ in range(200):
                if chg == 0 and mom == 0: break
                if chg > 0: j = random.choice(modes); lets.append((j, "-")); chg -= 1; mom -= j
                elif chg < 0: j = random.choice(modes); lets.append((j, "+")); chg += 1; mom += j
                else:
                    j = random.choice(modes); jj = j-mom if False else j+mom
                    if jj in modes: lets.append((j, "+")); lets.append((jj, "-")); mom += j-jj
            if chg or mom: continue
            # cancellation e^{i theta} e^{-i theta} for close modes: |m| counts |k_j|
            c = Counter(lets)
            for j in close:
                k = min(c[(j, "+")], c[(j, "-")]); c[(j, "+")] -= k; c[(j, "-")] -= k
            c = +c
            r = sum(c.values())
            if r == 0: continue
            rho = 1.0
            for (j, t), mult in c.items():
                if j not in close: rho *= Rr[j]**(mult/2)
            for (j, t) in c:
                if r >= 2 or True:
                    assert rho <= CL*r**CR*Rr[j]*(1+1e-12), (c, j)
            n += 1
    return n
print("(4.10):", test410(), "monomials ok")
