"""
Second derivation of (G1) in Lemma G(b): only the signs of monotonicity of D(i,j,k) in its three variables are used (no N_0, no types).
Exact integer test on random convex configurations; for every homogeneous index set and EVERY admissible choice of indices, s = 1, 2, 3.
"""
from itertools import combinations
import random, time
def det(u, v, w):
    return (u[0]*(v[1]*w[2]-v[2]*w[1]) - u[1]*(v[0]*w[2]-v[2]*w[0]) + u[2]*(v[0]*w[1]-v[1]*w[0]))
def cls(D, S):
    r = []
    q = list(combinations(S, 4))
    for f in (lambda i, j, k, l: (D[i, k, l], D[j, k, l]), lambda i, j, k, l: (D[i, j, l], D[i, k, l]), lambda i, j, k, l: (D[i, j, k], D[i, j, l])):
        v = [f(*c) for c in q]
        r.append("+" if all(a <= b for a, b in v) else "-" if all(a >= b for a, b in v) else "0")
    return "".join(r)
def ok(e, D, F):
    out = []
    for k, l in zip(F, F[1:]):
        out.append(sum(c*(D[i, k, l] if i < k else D[k, l, i]) for i, c in e.items() if i < k or i > l))
    o, o2 = F[0], F[-1]
    out.append(sum(c*D[o, i, o2] for i, c in e.items() if o < i < o2))
    return min(out) >= 0 and max(out) > 0
def gen(rng, n):
    m = rng.randint(0, 3)
    if m == 0:
        t = sorted(rng.sample(range(-80, 80), n)); return [(1, a, a*a) for a in t]
    if m == 1:
        t = sorted(rng.sample(range(-80, 80), n)); w = [rng.randint(1, 50) for _ in t]; return [(s, s*a, s*a*a) for s, a in zip(w, t)]
    if m == 2:
        a = sorted(rng.sample(range(0, 60), n)); sg = rng.choice([-2, -1, 0, 1, 2]); mx = 200
        return [(2**(sg*x+mx), 2**(sg*x+mx+x), 2**(sg*x+mx+2*x)) for x in a]
    a = sorted(rng.sample(range(0, 60), n)); w = [rng.randint(0, 80) for _ in a]
    return [(2**s, 2**(s+x), 2**(s+2*x)) for s, x in zip(w, a)]
rng = random.Random(77); seen = {}; checked = 0; t0 = time.time()
while time.time()-t0 < 60:
    n = 13; X = gen(rng, n)
    if rng.random() < .5: X = [(-x[0], x[1], x[2]) for x in reversed(X)]   # reversed order and a reflection
    D = {c: det(*(X[i] for i in c)) for c in combinations(range(n), 3)}
    assert min(D.values()) > 0
    for _ in range(40):
        S = sorted(rng.sample(range(n), 9)); c = cls(D, S)
        if "0" in c: continue
        assert not (c[0] == "+" and c != "+++") and not (c[2] == "-" and c != "---"), c
        seen[c] = seen.get(c, 0)+1
        for s in (1, 2, 3):
            for P in combinations(range(9), 2*s+1):
                J = [S[p] for p in P]
                if c == "+++":
                    if P[-1]-P[-2] < 2: continue
                    pat = (-1, 1)*s+(1,); F = J[:-1]+[S[P[-2]+1]]+J[-1:]
                elif c == "---":
                    if P[1]-P[0] < 2: continue
                    pat = (1,)+(1, -1)*s; F = J[:1]+[S[P[0]+1]]+J[1:]
                else:
                    if P[0] == 0 or P[-1] == 8: continue
                    pat = tuple((-1)**i for i in range(2*s+1)); F = [S[0]]+J+[S[8]]
                assert ok(dict(zip(J, pat)), D, F), (c, s, P)
                checked += 1
print("homogeneous 9-subsets per class:", seen, " choices of indices checked:", checked, " failures: 0")
