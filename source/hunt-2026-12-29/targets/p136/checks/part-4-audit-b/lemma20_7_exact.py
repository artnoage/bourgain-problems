# Exact test (rational arithmetic) of Lemma 20.7 (start J^(0)=J) and of the version of Lemma 2.1
# used in 20.7 (start J^(0)=J restricted to B_L, all harmonics), d=2, resonances with S=0.
import itertools, random, sys
from fractions import Fraction as Fr
from collections import defaultdict

R = int(sys.argv[1]) if len(sys.argv) > 1 else 3      # box / N
random.seed(5)
pts = [(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1) if a * a + b * b <= R * R]
ix = {p: i for i, p in enumerate(pts)}
cls = defaultdict(list)
for t in itertools.combinations_with_replacement(range(len(pts)), 3):
    P = [pts[i] for i in t]
    key = (sum(p[0] for p in P), sum(p[1] for p in P), sum(p[0] ** 2 for p in P),
           sum(p[0] * p[1] for p in P), sum(p[1] ** 2 for p in P))
    cls[key].append(t)
R6 = []
for L in cls.values():
    for A, B in itertools.combinations(L, 2):
        if set(A) & set(B):
            continue
        k = [0] * len(pts)
        for i in A: k[i] -= 1
        for i in B: k[i] += 1
        R6.append(tuple(k))
print("modes", len(pts), "harmonics (up to sign)", len(R6))


def dot(a, b): return sum(x * y for x, y in zip(a, b))


def construct(J, BL, r02, allharm):
    """returns J*, r^2, number of steps; r02 = r_0^2"""
    inBL = [p in BL for p in pts]
    H = []
    for k in R6:
        if allharm:
            kk = tuple(x if inBL[i] else 0 for i, x in enumerate(k))
            if any(kk): H.append(kk)
        else:
            if all(inBL[i] or x == 0 for i, x in enumerate(k)): H.append(k)
    Js = [x if (inBL[i] or not allharm) else Fr(0) for i, x in enumerate(J)]
    r2 = r02
    S = []        # orthogonal basis of S_i
    steps = 0
    while True:
        bad = None
        for k in H:
            c = dot(k, Js)
            if c != 0 and c * c <= 144 * r2:
                bad = k; break
        if bad is None:
            return Js, r2, steps, len(H)
        kk = [Fr(x) for x in bad]
        for e in S:
            c = dot(kk, e) / dot(e, e)
            kk = [x - c * y for x, y in zip(kk, e)]
        d2 = dot(kk, kk)
        assert d2 > 0 and d2 <= 36
        c = dot(kk, Js) / d2
        assert dot(kk, Js) == dot(bad, Js)
        Js = [x - c * y for x, y in zip(Js, kk)]
        r2 = r2 * (1 + Fr(144) / d2)
        S.append(kk)
        steps += 1


maxsteps = 0
for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 60):
    kind = trial % 4
    if kind == 0:
        J = [Fr(random.randint(0, 1000), 1000) for _ in pts]
    elif kind == 1:
        J = [Fr(1, 2 ** (abs(p[0]) + abs(p[1]))) for p in pts]
    elif kind == 2:      # nearly constant : many near resonances
        J = [Fr(1) + Fr(random.randint(-50, 50), 10 ** 5) for _ in pts]
    else:                # affine-quadratic + noise: k.J almost 0 for all k
        J = [Fr(5 + p[0] + 2 * p[1] + p[0] ** 2 + p[0] * p[1], 10) + Fr(random.randint(-9, 9), 10 ** 6) for p in pts]
    L2 = random.choice([1, 2, 4, 5])
    BL = {p for p in pts if p[0] ** 2 + p[1] ** 2 <= L2}
    r0 = Fr(1, 10 ** random.randint(2, 7))
    for allharm in (False, True):
        r02 = r0 ** 2
        if allharm:
            tail2 = sum((x * x for i, x in enumerate(J) if pts[i] not in BL), Fr(0))
            r02 = max(r02, tail2)
        Js, r2, steps, nH = construct(J, BL, r02, allharm)
        maxsteps = max(maxsteps, steps)
        diff2 = sum((x - y) ** 2 for x, y in zip(J, Js))
        assert diff2 <= r2, (diff2, r2)
        assert dot(Js, Js) <= dot(J, J)
        assert r2 >= r02
        assert r2 <= Fr(180) ** steps * r02
        assert steps <= len(BL)
        # the alternative
        for k in (R6 if allharm else [k for k in R6 if all(x == 0 or pts[i] in BL for i, x in enumerate(k))]):
            c = dot(k, Js)
            assert c == 0 or c * c > 144 * r2
print("all assertions hold; largest number of steps", maxsteps)
