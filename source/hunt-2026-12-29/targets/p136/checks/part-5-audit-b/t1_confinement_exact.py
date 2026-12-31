"""Exact test of Lemma 30.1 and of its version in 30.5 (rational numbers only).

Harmonics: ALL resonant monomials of degree 6 and 8 (sum n = sum m, sum n(x)n = sum m(x)m) with
indices in a finite box, common indices removed.  r is irrational in general, r^2 is rational.
We check: |J*|<=|J|, |J-J*|^2<=r^2, r0^2<=r^2<=A^(2#B_L) r0^2 (A^2=320), the alternative
kappa.J*=0 or |kappa.J*|>16r (for supp in B_L in Lemma 30.1; for ALL kappa in the version of 30.5),
the orthogonality of the increments, prod d_i^2 = Gram determinant >= 1.
"""
import itertools, random, sys
from fractions import Fraction as Fr
from collections import defaultdict

def harmonics(points, ks=(3, 4)):
    d = len(points[0]); R = set()
    for k in ks:
        g = defaultdict(list)
        for c in itertools.combinations_with_replacement(range(len(points)), k):
            s = tuple(sum(points[i][a] for i in c) for a in range(d))
            q = tuple(sum(points[i][a]*points[i][b] for i in c) for a in range(d) for b in range(a, d))
            g[(s, q)].append(c)
        for L in g.values():
            for a, b in itertools.combinations(L, 2):
                kap = defaultdict(int)
                for i in b: kap[i] += 1
                for i in a: kap[i] -= 1
                kap = tuple(sorted((i, v) for i, v in kap.items() if v))
                if kap:
                    R.add(kap); R.add(tuple((i, -v) for i, v in kap))
    return sorted(R)

def dot(k, J): return sum(v*J[i] for i, v in k)
def vdot(a, b): return sum(x*y for x, y in zip(a, b))

def construct(J, low, R, r02, restrict_start):
    n = len(J)
    lowset = set(low)
    cur = [J[i] if (i in lowset or not restrict_start) else Fr(0) for i in range(n)]
    r2 = r02; S = []; prod = Fr(1); steps = 0; incs = []
    while True:
        bad = None
        for k in R:
            if not restrict_start and any(i not in lowset for i, _ in k): continue
            t = dot(k, cur)
            if t != 0 and t*t <= 256*r2:
                bad = k; break
        if bad is None: break
        v = [Fr(0)]*n
        for i, c in bad:
            if i in lowset: v[i] = Fr(c)
        for s in S:
            c = vdot(v, s)/vdot(s, s)
            v = [a - c*b for a, b in zip(v, s)]
        d2 = vdot(v, v)
        assert 0 < d2 <= 64
        t = vdot(v, cur)
        assert t == dot(bad, cur)
        new = [a - t/d2*b for a, b in zip(cur, v)]
        inc = [a - b for a, b in zip(new, cur)]
        assert vdot(inc, inc) <= 256*r2/d2
        for w in incs: assert vdot(w, inc) == 0
        incs.append(inc)
        r2 = r2*(1 + 256/d2)
        assert r2 <= 320**(steps+1)*r02/(prod*d2)
        prod *= d2; S.append(v); cur = new; steps += 1
        assert prod >= 1 and prod.denominator == 1
        assert steps <= len(low)
    return cur, r2, steps

def test(points, low, ntests, seed, restrict):
    rnd = random.Random(seed)
    R = harmonics(points)
    n6 = sum(1 for k in R if sum(abs(v) for _, v in k) == 6)
    n8 = sum(1 for k in R if sum(abs(v) for _, v in k) == 8)
    assert n6 + n8 == len(R)
    lowset = set(low); hist = defaultdict(int)
    nl = sum(1 for k in R if all(i in lowset for i, _ in k))
    for _ in range(ntests):
        q = rnd.choice([10, 100, 1000, 10**6])
        J = [Fr(rnd.randint(0, q), q) for _ in points]
        if rnd.random() < .5:   # nearly resonant actions
            c = [rnd.randint(0, 3) for _ in range(4)]
            J = [Fr(abs(c[0] + c[1]*sum(p) + c[2]*sum(x*x for x in p)), 40) + Fr(rnd.randint(-1, 1), q*10) for p in points]
            J = [abs(x) for x in J]
        r02 = Fr(1, rnd.choice([10**4, 10**8, 10**12, 10**30]))
        if restrict:
            for i in range(len(points)):
                if i not in lowset: J[i] = Fr(rnd.randint(0, 3), 10**20)
            r02 = max(r02, sum(J[i]**2 for i in range(len(points)) if i not in lowset))
        Js, r2, st = construct(J, low, R, r02, restrict)
        hist[st] += 1
        assert vdot(Js, Js) <= vdot(J, J)
        D = [a-b for a, b in zip(J, Js)]
        assert vdot(D, D) <= r2 and r02 <= r2 <= Fr(320)**len(low)*r02
        for k in R:
            if restrict or all(i in lowset for i, _ in k):
                t = dot(k, Js)
                assert t == 0 or t*t > 256*r2
        if restrict:
            assert all(Js[i] == 0 for i in range(len(points)) if i not in lowset)
    print(f"d={len(points[0])} points {len(points)} low {len(low)} harmonics {len(R)} (six indices {n6}, eight {n8}; support in B_L {nl}) "
          f"tests {ntests} restrict={restrict}: all correct; number of steps: {dict(sorted(hist.items()))}")

if __name__ == "__main__":
    p1 = [(i,) for i in range(-6, 7)]
    test(p1, [i for i, p in enumerate(p1) if abs(p[0]) <= 4], 120, 1, False)
    test(p1, [i for i, p in enumerate(p1) if abs(p[0]) <= 4], 120, 2, True)
    p2 = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if a*a + b*b <= 5]
    low = [i for i, p in enumerate(p2) if p[0]**2 + p[1]**2 <= 2]
    test(p2, low, 60, 3, False)
    test(p2, low, 60, 4, True)
    print("ALL TESTS PASSED")
