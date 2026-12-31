"""
Exact tests for Lemma G(b) (Section 7 of the text).  All arithmetic is in Fraction / int.

 T1  identities: S_kl = [x_k,x_l,x], S_inf = [x_o',x_o,x]; (7.5) two Pluecker identities; (7.6); reversal rule.
 T2  criterion (7.4) against an independent cone membership test (Caratheodory: x in cone iff x in some simplicial
     cone of three generators), random positive configurations.
 T3  the model sequences for the seven types and the four subcases (+/-, g/s) of Step 6, and the mirrored ones:
     the coefficient conditions of Steps 4-6 and the final membership in the cone of finitely many x_i.
"""
from fractions import Fraction as Fr
from itertools import combinations, product
import random, sys

def det(u, v, w):
    return (u[0]*(v[1]*w[2]-v[2]*w[1]) - u[1]*(v[0]*w[2]-v[2]*w[0]) + u[2]*(v[0]*w[1]-v[1]*w[0]))

def comb(coeffs, X):
    """coeffs: dict index->coefficient"""
    r = [0]*3
    for i, e in coeffs.items():
        for c in range(3):
            r[c] += e*X[i][c]
    return tuple(r)

def in_cone_simplicial(x, X, idx):
    """x in {sum t_i x_i, t_i >= 0, not all 0} for i in idx, by Caratheodory (all triples of idx independent)."""
    if all(c == 0 for c in x):
        return False
    for i, j, k in combinations(idx, 3):
        d = det(X[i], X[j], X[k])
        a = det(x, X[j], X[k])*d
        b = det(X[i], x, X[k])*d
        c = det(X[i], X[j], x)*d
        if a >= 0 and b >= 0 and c >= 0:
            return True
    return False

def crit_74(coeffs, X, F):
    """the numbers S_kl, S_inf computed from the DEFINITION in the text"""
    F = sorted(F)
    D = lambda i, j, k: det(X[i], X[j], X[k])
    out = []
    for k, l in zip(F, F[1:]):
        s = 0
        for i in F:
            e = coeffs.get(i, 0)
            if i < k: s += e*D(i, k, l)
            if i > l: s += e*D(k, l, i)
        out.append(s)
    o, o2 = F[0], F[-1]
    out.append(sum(coeffs.get(i, 0)*D(o, i, o2) for i in F if o < i < o2))
    return out

def random_positive_config(n, rng, mode):
    """n vectors with all D(i,j,k) > 0 (i<j<k): points of a strictly convex curve with positive weights"""
    while True:
        if mode == 0:       # parabola with random parameters and random weights
            ts = sorted(rng.sample(range(-60, 60), n))
            X = [tuple(Fr(rng.randint(1, 50), rng.randint(1, 50))*c for c in (1, t, t*t)) for t in ts]
        elif mode == 1:     # exponentially spread
            ts = sorted(rng.sample(range(-25, 25), n))
            X = []
            for t in ts:
                s = Fr(3)**rng.randint(-20, 20)
                q = Fr(2)**t
                X.append((s, s*q, s*q*q))
        else:               # random points, keep if positive after sorting on the circle
            pts = []
            for _ in range(n):
                t = Fr(rng.randint(-2000, 2000), 500)
                den = 1+t*t
                pts.append((t, ((1-t*t)/den, 2*t/den)))
            pts.sort()
            if len({p[0] for p in pts}) < n: continue
            X = [tuple(Fr(rng.randint(1, 9))*c for c in (Fr(1), p[1][0], p[1][1])) for p in pts]
        if all(det(X[i], X[j], X[k]) > 0 for i, j, k in combinations(range(n), 3)):
            # random linear change of coordinates with positive determinant
            while True:
                A = [[rng.randint(-4, 4) for _ in range(3)] for _ in range(3)]
                if det(*A) > 0: break
            X = [tuple(sum(A[r][c]*x[c] for c in range(3)) for r in range(3)) for x in X]
            assert all(det(X[i], X[j], X[k]) > 0 for i, j, k in combinations(range(n), 3))
            return X

def T1(rng, reps=300):
    for _ in range(reps):
        X = random_positive_config(6, rng, rng.randint(0, 2))
        D = lambda i, j, k: det(X[i], X[j], X[k])
        alpha = lambda i, j, k, l: D(j, k, l)/D(i, k, l)
        beta = lambda i, j, k, l: D(i, k, l)/D(i, j, l)
        gamma = lambda i, j, k, l: D(i, j, l)/D(i, j, k)
        e = {i: Fr(rng.randint(-5, 5)) for i in range(6)}
        x = comb(e, X)
        F = list(range(6))
        S = crit_74(e, X, F)
        T = [det(X[k], X[l], x) for k, l in zip(F, F[1:])] + [det(X[5], X[0], x)]
        assert S == T
        for i, j, k, l, m in combinations(range(6), 5):
            assert D(i, k, m)*D(j, l, m) == D(i, j, m)*D(k, l, m)+D(i, l, m)*D(j, k, m)
            assert D(i, j, l)*D(i, k, m) == D(i, j, k)*D(i, l, m)+D(i, j, m)*D(i, k, l)
            assert 1 == alpha(j, k, l, m)/beta(i, j, k, m)+alpha(i, j, k, m)/alpha(i, j, l, m)
            assert 1 == beta(i, k, l, m)/gamma(i, j, k, l)+gamma(i, j, l, m)/gamma(i, k, l, m)
        for i, k, l, m in combinations(range(6), 4):
            assert D(i, k, l) == D(k, l, m)/(alpha(i, k, l, m)*beta(i, k, l, m)*gamma(i, k, l, m))
        # reversal with a reflection
        R = lambda v: (-v[0], v[1], v[2])
        Y = [R(X[5-i]) for i in range(6)]
        D2 = lambda i, j, k: det(Y[i], Y[j], Y[k])
        for i, j, k, l in combinations(range(6), 4):
            assert D2(i, j, k) > 0
            r = (5-l, 5-k, 5-j, 5-i)
            assert D2(j, k, l)/D2(i, k, l) == 1/gamma(*r)
            assert D2(i, k, l)/D2(i, j, l) == 1/beta(*r)
            assert D2(i, j, l)/D2(i, j, k) == 1/alpha(*r)
    print("T1 ok:", reps, "random configurations")

def T2(rng, reps=4000):
    cnt = [0, 0, 0]
    for _ in range(reps):
        n = rng.randint(3, 7)
        X = random_positive_config(n, rng, rng.randint(0, 2))
        # random combinations with small coefficients; also points on the boundary
        e = {i: Fr(rng.choice([-1, 0, 0, 1, 1, 2, -2])) for i in range(n)}
        x = comb(e, X)
        S = crit_74(e, X, range(n))
        a = all(s >= 0 for s in S) and any(s > 0 for s in S)
        b = in_cone_simplicial(x, X, range(n))
        assert a == b, (n, X, e, S, a, b)
        cnt[0] += 1; cnt[1] += a
        if a and any(s == 0 for s in S): cnt[2] += 1
    print("T2 ok: criterion (7.4) = membership in the cone in", cnt[0], "cases; inside:", cnt[1], "with a zero:", cnt[2])

# ---------------------------------------------------------------- model sequences
def models(n, B):
    """dictionary name -> list of n vectors.  B is a large integer base"""
    B = Fr(B)
    M = {}
    # (down,*,up): a_j b_j c_k dominates
    for name, bexp in (("down,sim,up", lambda j: 0), ("down,up,up", lambda j: j), ("down,down,up", lambda j: -j)):
        M[name] = [(B**(-5*j), B**(bexp(j)), B**(5*j)) for j in range(n)]
    t = [B**(4**0*(3*j)) for j in range(n)]
    M["up,up,up"] = [(B**(j)*1, B**(j)*B**(3*j), B**(j)*B**(6*j)) for j in range(n)]
    # (sim,up,up), subcases.  R_i = (1+delta_i)(1-t_i/t_k)(1-t_i/t_l)
    M["sim,up,up (-)(g)"] = [(Fr(1), B**j, B**(2*j)) for j in range(n)]
    big = [B**((n+6)*(j+1)) for j in range(n)]
    def wt(delta):
        return [((1+delta(j)), (1+delta(j))*big[j], (1+delta(j))*big[j]**2) for j in range(n)]
    eps = B**(-(n+3))
    M["sim,up,up (+)(g)"] = wt(lambda j: eps*B**j)
    M["sim,up,up (-)(g) weights"] = wt(lambda j: -eps*B**j)
    M["sim,up,up (+)(s)"] = wt(lambda j: -B**(-(j+2)))
    M["sim,up,up (-)(s)"] = wt(lambda j: B**(-(j+2)))
    mir = {}
    for name, X in M.items():
        if name.startswith("up") or name.startswith("sim"):
            mir["mirror of "+name] = [(-x[0], x[1], x[2]) for x in reversed(X)]
    M.update(mir)
    return M

def to_int(X):
    """one common positive factor for all vectors: does not change any statement; then integer arithmetic"""
    from math import lcm
    m = 1
    for x in X:
        for c in x: m = lcm(m, Fr(c).denominator)
    return [tuple(int(Fr(c)*m) for c in x) for x in X]

def types(X, N0):
    n = len(X)
    D = lambda i, j, k: det(X[i], X[j], X[k])
    assert all(D(i, j, k) > 0 for i, j, k in combinations(range(n), 3))
    res = []
    DD = {t: D(*t) for t in combinations(range(n), 3)}
    for f in (lambda i, j, k, l: (DD[j, k, l], DD[i, k, l]), lambda i, j, k, l: (DD[i, k, l], DD[i, j, l]), lambda i, j, k, l: (DD[i, j, l], DD[i, j, k])):
        vals = [f(*q) for q in combinations(range(n), 4)]
        if all(a >= N0*b for a, b in vals): res.append("up")
        elif all(N0*a <= b for a, b in vals): res.append("down")
        elif all(N0*a >= (N0-1)*b and N0*b >= (N0-1)*a for a, b in vals): res.append("sim")
        else: res.append("mixed")
    return tuple(res)

def subcase(X, N0):
    n = len(X)
    D = lambda i, j, k: det(X[i], X[j], X[k])
    DD = {t: D(*t) for t in combinations(range(n), 3)}
    D = lambda i, j, k: DD[i, j, k]
    s = None
    if all(D(i, k, l) <= D(j, k, l) for i, j, k, l in combinations(range(n), 4)): s = "+"
    elif all(D(i, k, l) >= D(j, k, l) for i, j, k, l in combinations(range(n), 4)): s = "-"
    g = None
    q = [(abs(D(i, k, l)-D(h, k, l)), abs(D(j, k, l)-D(i, k, l))) for h, i, j, k, l in combinations(range(n), 5)]
    if all(d2 >= N0*d1 for d1, d2 in q): g = "g"
    elif all(d1 >= N0*d2 for d1, d2 in q): g = "s"
    return s, g

def patterns(s):
    for neg in combinations(range(2*s+1), s):
        yield tuple(-1 if i in neg else 1 for i in range(2*s+1))

def g1_holds(X, pat, idx_sets):
    n = len(X)
    for J in idx_sets:
        x = comb(dict(zip(J, pat)), X)
        S = crit_74(dict(zip(J, pat)), X, range(n))
        if not (all(v >= 0 for v in S) and any(v > 0 for v in S)): return False
    return True

def g2_holds(X, pat, p, nn, T, block, others):
    """assertion of (G2) for the given block of nn indices and the two other indices; cone generated by all X"""
    n = len(X)
    for a in range(nn):
        for b in range(nn):
            if a == b: continue
            for t in (T, -T):
                def z(m):
                    tr = sorted([block[m]]+list(others))
                    return dict(zip(tr, pat))
                za, zb = z(a), z(b)
                w = {}
                for i, e in za.items(): w[i] = w.get(i, 0)+(1-t)*e
                for i, e in zb.items(): w[i] = w.get(i, 0)+t*e
                S = crit_74(w, X, range(n))
                if not (all(v >= 0 for v in S) and any(v > 0 for v in S)): return False
    return True

def T3():
    n, N0 = 11, 200
    M = {k: to_int(v) for k, v in models(n, 2**12).items()}
    pred = {  # text: (G1 pattern kind, G2 pattern, p)
        ("down", "*", "up"): ("alt", (1, -1, 1), 1),
        ("up", "up", "up"): ("app", (-1, 1, 1), 0),
        "+g": ("app", (-1, 1, 1), 0), "+s": ("app", (-1, 1, 1), 1),
        "-g": ("alt", (1, -1, 1), 0), "-s": ("alt", (1, -1, 1), 1)}
    kinds = {"alt": lambda s: tuple((-1)**i for i in range(2*s+1)), "app": lambda s: (-1, 1)*s+(1,)}
    for name, X in M.items():
        ty = types(X, N0)
        mirrored = ty[1:] in (("down", "down"), ("down", "sim"))
        Y = [(-x[0], x[1], x[2]) for x in reversed(X)] if mirrored else X
        ty2 = types(Y, N0)
        if ty2[0] == "down" and ty2[2] == "up": key = ("down", "*", "up"); sc = ""
        elif ty2 == ("up", "up", "up"): key = ty2; sc = ""
        else:
            assert ty2 == ("sim", "up", "up"), (name, ty, ty2)
            sg = subcase(Y, 50); key = sg[0]+sg[1]; sc = str(sg)
        g1kind, g2pat, p = pred[key]
        # index choices with a free index before, between and after
        okG1 = []
        for s in (1, 2):
            need = 2*s+1
            idx = [J for J in combinations(range(1, n-1), need) if all(b-a >= 2 for a, b in zip(J, J[1:]))]
            okG1.append(g1_holds(Y, kinds[g1kind](s), idx))
        # all patterns for s = 1 for information
        idx3 = [J for J in combinations(range(1, n-1), 3) if all(b-a >= 2 for a, b in zip(J, J[1:]))]
        good3 = [pt for pt in patterns(1) if g1_holds(Y, pt, idx3)]
        nn, T = 3, 4
        block_others = {0: ([1, 2, 3], [5, 8]), 1: ([3, 4, 5], [1, 8]), 2: ([6, 7, 8], [1, 4])}
        bl, ot = block_others[p]
        ok2 = g2_holds(Y, g2pat, p, nn, T, bl, ot)
        good2 = [(pt, pp) for pt in patterns(1) for pp in (0, 1, 2) if g2_holds(Y, pt, pp, nn, T, *block_others[pp])]
        print(f"{name:36s} types {ty} mirrored={mirrored} sub={sc:10s} G1(text pattern,s=1,2)={okG1} G2(text)={ok2}  all good 3-patterns {good3}  all good (pattern,p) {good2}")
        assert all(okG1) and ok2

if __name__ == "__main__":
    rng = random.Random(20261231)
    T1(rng); T2(rng); T3()
