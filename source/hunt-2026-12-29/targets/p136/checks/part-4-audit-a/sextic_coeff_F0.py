"""Remark at the end of 19.4: for F=0 and (DC) the coefficients of all non-trivial resonant sextic monomials vanish.
coefficient = -2 lam^2 * sum_j sum_{a<b} 1/<G(n_a-m_j), n_b-m_j>   for sum n = sum m, sum n(x)n = sum m(x)m.
(derived by hand from (20.14)).  Exact rational test on integer solutions in d=2 and d=3 with random rational G."""
import itertools, random
from fractions import Fraction as Fr
from collections import defaultdict
random.seed(5)

def coeff(G, n, m, d):
    def f(x, y): return sum(G[i][j] * x[i] * y[j] for i in range(d) for j in range(d))
    s = Fr(0)
    for c in m:
        for a, b in itertools.combinations(n, 2):
            A = [a[i] - c[i] for i in range(d)]; B = [b[i] - c[i] for i in range(d)]
            v = f(A, B)
            if v == 0: return None
            s += Fr(1) / v
    return s

def solutions(R, d):
    pts = list(itertools.product(range(-R, R + 1), repeat=d))
    cls = defaultdict(list)
    for t in itertools.combinations_with_replacement(pts, 3):
        key = tuple(sum(p[i] for p in t) for i in range(d)) + tuple(sum(p[i] * p[j] for p in t) for i in range(d) for j in range(i, d))
        cls[key].append(t)
    for L in cls.values():
        for A, B in itertools.combinations(L, 2):
            if set(A) & set(B): continue
            yield A, B

def randG(d):
    while True:
        M = [[Fr(random.randint(-50, 50), random.randint(1, 30)) for _ in range(d)] for _ in range(d)]
        G = [[sum(M[k][i] * M[k][j] for k in range(d)) + (Fr(1, 7) if i == j else 0) for j in range(d)] for i in range(d)]
        return G

for d, R in ((1, 12), (2, 3), (3, 1)):
    cnt = 0; bad = 0; rank2 = 0; zero_div = 0
    for A, B in solutions(R, d):
        G = randG(d)
        c = coeff(G, A, B, d)
        if c is None: zero_div += 1; continue
        cnt += 1
        # is the triple really two-dimensional?
        if d >= 2:
            v = [A[1][i] - A[0][i] for i in range(d)]; w = [A[2][i] - A[0][i] for i in range(d)]
            if any(v[i] * w[j] - v[j] * w[i] != 0 for i in range(d) for j in range(d)): rank2 += 1
        if c != 0: bad += 1
        if cnt >= 20000: break
    print(f"d={d} R={R}: resonant pairs tested={cnt}, of them with a genuinely two-dimensional triangle: {rank2}, non-zero coefficients: {bad}, zero divisors: {zero_div}")
