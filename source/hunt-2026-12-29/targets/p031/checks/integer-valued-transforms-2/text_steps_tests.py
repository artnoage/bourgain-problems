"""
Exact tests of the inequalities that Steps 4, 5, 6 of the proof of Lemma G(b) STATE, with the auxiliary indices o, o' chosen as in the text,
for model sequences with random exponents (all types and subcases), and the same for the mirrored sequences through the reversal rule.
Checked in every case: hypothesis N0 > 2|F_0|E+2 and the types with this N0; each stated lower bound of S_kl, S_inf; then (7.4).
"""
import random
from fractions import Fraction as Fr
from itertools import combinations
from second_derivation_tests import det, to_int, comb, seqs
count = {}
def run(X, e, extra, case, qq, q2, q1):
    """e: coefficients on F_0 (dict), extra: auxiliary indices; q1 = q', q2 = q'' """
    D = lambda i, j, k: det(X[i], X[j], X[k])
    F = sorted(set(e) | set(extra)); x = comb(e, X); o0, o1 = F[0], F[-1]
    S = {}
    for k, l in zip(F, F[1:]):
        S[k, l] = sum(c*D(i, k, l) for i, c in e.items() if i < k)+sum(c*D(k, l, i) for i, c in e.items() if i > l)
        assert S[k, l] == det(X[k], X[l], x)
    Sinf = sum(c*D(o0, i, o1) for i, c in e.items() if o0 < i < o1); assert Sinf == det(X[o1], X[o0], x)
    if case == "4":
        for (k, l), v in S.items():
            lb = (D(qq, k, l) if qq < k else 0)+(D(k, l, q1) if l < q1 else 0); assert lb > 0 and 2*v >= lb
        assert Sinf > 0
    else:
        for (k, l), v in S.items():
            if l < q1: assert 2*v >= D(k, l, q1) > 0
        o = extra[0]
        if case == "5":
            assert 2*S[o, q1] >= D(q2, o, q1) and 2*Sinf >= D(qq, q2, q1)
        elif case == "A":
            assert e[q2] >= 1 and q2 < o < q1 and S[o, q1] == sum(c*D(i, o, q1) for i, c in e.items() if i < q1) >= 0 and 2*Sinf >= D(qq, q2, q1)
        elif case == "B":
            assert e[q2] <= -1 and o > q1 and S[q1, o] == sum(c*D(i, q1, o) for i, c in e.items() if i < q1) >= 0 and S[q2, q1] > 0 and 2*Sinf >= D(qq, q1, o)
    assert min(list(S.values())+[Sinf]) >= 0 and max(list(S.values())+[Sinf]) > 0
def types_ok(X, name, N0, n):
    D = {c: det(*(X[i] for i in c)) for c in combinations(range(n), 3)}; assert min(D.values()) > 0
    up = lambda a, b: a >= N0*b; dn = lambda a, b: N0*a <= b; sm = lambda a, b: N0*a >= (N0-1)*b and N0*b >= (N0-1)*a
    t = {"A beta sim": (dn, sm, up), "A beta up": (dn, up, up), "A beta down": (dn, dn, up), "B1 all up": (up, up, up)}.get(name, (sm, up, up))
    for i, j, k, l in combinations(range(n), 4):
        assert t[0](D[j, k, l], D[i, k, l]) and t[1](D[i, k, l], D[i, j, l]) and t[2](D[i, j, l], D[i, j, k]), name
        if name.startswith("B2"): assert (D[i, k, l] <= D[j, k, l]) if "(+)" in name else (D[i, k, l] >= D[j, k, l])
    if name.startswith("B2"):
        for h, i, j, k, l in combinations(range(n), 5):
            d, d1 = abs(D[i, k, l]-D[h, k, l]), abs(D[j, k, l]-D[i, k, l]); assert d1 >= N0*d if "(g)" in name else d >= N0*d1
alt = lambda s: tuple((-1)**i for i in range(2*s+1))
end = lambda s: (-1, 1)*s+(1,)
def tests(name, X, n, rng):
    N0 = 100; types_ok(X, name, N0, n)
    for s in (1, 2, 3):                                                           # (G1): N0 = 100 > 2(2s+1)+2
        idx = sorted(rng.sample(range(n), 2*s+3 if name.startswith("A") else 2*s+2))
        if name.startswith("A"): J, ex, case, pat = idx[1:-1], (idx[0], idx[-1]), "4", alt(s)
        elif name == "B1 all up": J, ex, case, pat = idx[:-2]+idx[-1:], (idx[-2],), "5", end(s)
        elif "(+)" in name: J, ex, case, pat = idx[:-2]+idx[-1:], (idx[-2],), "A", end(s)
        else: J, ex, case, pat = idx[:-1], (idx[-1],), "B", alt(s)
        run(X, dict(zip(J, pat)), ex, case, J[0], J[-2], J[-1]); count[name, "G1"] = count.get((name, "G1"), 0)+1
    nn = rng.randint(2, 9); T = nn+1; assert N0 > 8*(nn+2)+2                       # (G2)
    ts = [T, -T] + ([Fr(rng.randint(-6*T, 6*T), 6) for _ in range(3)] if name[0] == "A" or name[:2] == "B1" else [])
    for t in ts:
        idx = sorted(rng.sample(range(n), 6 if name.startswith("A") else 5))
        if name.startswith("A"):
            o, a, i, j, c, o2 = idx; e = {a: 1, i: -(1-t), j: -t, c: 1}; run(X, e, (o, o2), "4", a, j, c)
        elif name == "B1 all up": i, j, b, o, c = idx; run(X, {i: -(1-t), j: -t, b: 1, c: 1}, (o,), "5", i, b, c)
        elif name == "B2 (+)(g)": i, j, b, o, c = idx; run(X, {i: -(1-t), j: -t, b: 1, c: 1}, (o,), "A", i, b, c)
        elif name == "B2 (+)(s)":
            if t > 0: a, i, j, o, c = idx; case = "A"
            else: a, i, j, c, o = idx; case = "B"
            run(X, {a: -1, i: 1-t, j: t, c: 1}, (o,), case, a, j, c)
        elif name == "B2 (-)(g)": i, j, b, c, o = idx; run(X, {i: 1-t, j: t, b: -1, c: 1}, (o,), "B", i, b, c)
        else:
            if t > 0: a, i, j, c, o = idx; case = "B"
            else: a, i, j, o, c = idx; case = "A"
            run(X, {a: 1, i: -(1-t), j: -t, c: 1}, (o,), case, a, j, c)
        count[name, "G2"] = count.get((name, "G2"), 0)+1
if __name__ == "__main__":
    rng = random.Random(4711); n = 11
    for rep in range(60):
        for name, X in seqs(rng, n, 2**16): tests(name, to_int(X), n, rng)
    for k in sorted(count): print(k, count[k])
    print("all inequalities stated in Steps 4, 5, 6 hold exactly in", sum(count.values()), "cases")
