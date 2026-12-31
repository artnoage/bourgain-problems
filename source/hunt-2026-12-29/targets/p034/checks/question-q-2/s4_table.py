"""Exact values of q(T) and |q(T) T_0| for examples; exact integer arithmetic (sets of tuples).
Also: comparison with the number of lattice points of q conv(T_0) (volume type lower bounds), and |uqT_0| for u=1,2,4."""
import itertools, math, random, numpy as np
def qi(T):
    reps, seen = [], set()
    for t in T:
        if any(t) and t not in seen and tuple(-x for x in t) not in seen: seen.add(t); reps.append(t)
    best = 0
    def rec(i, S, k):
        nonlocal best
        best = max(best, k)
        for j in range(i, len(reps)):
            if k+len(reps)-j <= best: return
            N = {tuple(a+b for a, b in zip(s, reps[j])) for s in S}
            if not (N & S): rec(j+1, S | N, k+1)
    rec(0, {tuple([0]*len(reps[0]))}, 0); return best
def growth(T, m):
    n = len(T[0]); T0 = {tuple([0]*n)} | set(T) | {tuple(-x for x in t) for t in T}
    B = max(abs(x) for t in T0 for x in t)*m; R = 2*B+1
    enc = lambda t: sum(x*R**i for i, x in enumerate(t))       # injective on [-B,B]^n
    E = np.array(sorted(enc(t) for t in T0), dtype=np.int64); assert R**n < 2**62
    S = np.array([0], dtype=np.int64); out = [1]
    for _ in range(m):
        S = np.unique((S[:, None]+E[None, :]).ravel()); out.append(len(S))
    return out
I = lambda n: [tuple(int(i == j) for j in range(n)) for i in range(n)]
def A(n): return [tuple(int(k == i)-int(k == j) for k in range(n)) for i in range(n+1) for j in range(i+1, n+1)]
def D(n): return [tuple(int(k == i)+s*int(k == j) for k in range(n)) for i in range(n) for j in range(i+1, n) for s in (1, -1)]
def cube(n): return [t for t in itertools.product((-1, 0, 1), repeat=n) if t > tuple([0]*n)]
def had(k):
    H = np.array([[1]])
    for _ in range(k): H = np.block([[H, H], [H, -H]])
    return [tuple(map(int, r)) for r in H]
L = [("T_1", cube(1)), ("T_2", cube(2)), ("T_3", cube(3)), ("A_2", A(2)), ("A_3", A(3)), ("A_4", A(4)), ("A_5", A(5)), ("D_3", D(3)), ("D_4", D(4)),
     ("B_3 = D_3 and unit vectors", D(3)+I(3)), ("Hadamard 2", I(2)+had(1)), ("Hadamard 4", I(4)+had(2)), ("dyadic 5", [(2**i,) for i in range(5)]), ("dyadic 10", [(2**i,) for i in range(10)]),
     ("{1,3,9,27,81}", [(3**i,) for i in range(5)]), ("[1,30]", [(i,) for i in range(1, 31)]), ("unit vectors n=5", I(5)), ("{0,1}^4", [t for t in itertools.product((0, 1), repeat=4) if any(t)])]
worst = 0
for name, T in L:
    q = qi(T); g = growth(T, q); r = math.log(g[q])/q; worst = max(worst, r)
    print(f"{name}: |T|={len(T)}, q={q}, |qT_0|={g[q]}, log|qT_0|/q={r:.3f}")
for n, q in ((4, 6),): print(f"T_4: q >= {q} (= q(T_3)+1); |mT_0| = (2m+1)^4; log|qT_0|/q <= {4*math.log(2*q+1)/q:.3f} if q >= {q}")
# exact asymptotics for the roots A_n: n-th root of |nT_0|
def rootsA(n): return sum(math.comb(n+1, i)*math.comb(k-1, i-1)*math.comb(k+n-i, n-i) for k in range(1, n+1) for i in range(1, n+1))+1
for n in (3, 4, 5, 10, 50, 200, 800): print(f"A_{n}: |nT_0|={rootsA(n) if n < 60 else '...'}, log/n = {math.log(rootsA(n))/n:.4f}")
print("limit", 5*math.log((1+5**.5)/2))
# Hadamard set, n=4: the sumset is not the set of all lattice points of the convex hull
from scipy.spatial import ConvexHull
T = I(4)+had(2); P = np.array(T+[tuple(-x for x in t) for t in T], float); H = ConvexHull(P); q = 7
for m in (2, 4, 7):
    pts = np.array(list(itertools.product(range(-m, m+1), repeat=4))); inside = (pts@H.equations[:, :4].T <= -m*H.equations[:, 4]+1e-9).all(1).sum()
    print(f"Hadamard 4: m={m}: |mT_0|={growth(T, m)[m]}, lattice points in m conv(T_0): {inside}, m^4 vol = {m**4*H.volume:.0f}")
# local search for a large quotient among subsets of {-1,0,1}^n containing the unit vectors
random.seed(1)
for n in (2, 3, 4):
    best = (0,)
    C = [t for t in cube(n) if sum(map(abs, t)) > 1]
    for trial in range(12 if n < 4 else 5):
        S = set(random.sample(C, min(len(C), random.randint(0, 6))))
        def val(S):
            T = I(n)+sorted(S); q = qi(T); return math.log(growth(T, q)[q])/q, q, len(T)
        v = val(S)
        for step in range(60 if n < 4 else 25):
            S2 = S ^ {random.choice(C)}
            if n == 4 and len(S2) > 9: continue
            v2 = val(S2)
            if v2[0] >= v[0]: S, v = S2, v2
        if v[0] > best[0]: best = v+(sorted(S),)
    print(f"local search n={n}: largest log|qT_0|/q = {best[0]:.3f} with q={best[1]}, |T|={best[2]}")
