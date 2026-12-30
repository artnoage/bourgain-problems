"""Exact arithmetic. (1) With the choices of Section F.4, and c_0 the largest value allowed by (F.6), every inequality
between exponents that is used in Section F.5 holds, for random M, M_*, d, L, r_0, r_1, r_2 (each line names its place).
(2) The resultant facts (R1), (R2) for random polynomials, including a vanishing leading coefficient of Q."""
from fractions import Fraction as Fr
import random
random.seed(3); bad = {}; n = 0
for _ in range(20000):
    M = random.randint(1, 9); Ms = random.randint(1, M); d = 4 * random.randint(1, 50) ** 2; L = random.choice([1, 2, random.randint(1, 40)]); r0, r1, r2 = (random.randint(1, 60) for _ in range(3))
    c12 = Fr(1, 2 * M); c11 = c12 / (4 * L); c10 = c11 / (4 * L); c9 = c10 / (4 * L)
    J = -(-10 * M // c9); d3 = d * (J + 1); m = 4 * d3 + 3
    c0 = min(Fr(1, 20 * M), Fr(1, 16 * M), min(Fr(1, 2), Fr(1, 8 * M), c9 / (100 * M * d3)) / (20 * M * M),
             Fr(99, 100) * Fr(1, 64 * M * M * r0), c9 / (80 * M * M * r1), c9 / (40 * M * r2)); c2 = 20 * M * M * c0
    T = {'(7.1)': 5 * M * c0 <= Fr(1, 4) and c0 <= Fr(1, 16 * M) and c2 <= min(Fr(1, 2), Fr(1, 8 * M), Fr(1, 4 * M * d3)) and 8 * M * c0 < Fr(1, 8 * M * r0),
         'Step 1, Taylor remainder': 2 - Fr(J + 1, M) <= -1, 'Step 1, identity': 2 * d3 + 1 - m <= -1, 'dimension count': d * (d3 * (1 + J) + 1) < (d3 + 1) ** 2,
         'Step 2, W': 2 - 2 * c2 > 0, 'Step 2, error': -2 + 5 * c2 < 0,
         'Step 3, distance to xi_j': 4 * c2 <= c9 / 25 and (c9 - 4 * c2) / Ms > c9 / (2 * M), 'Step 3, W': 4 * c2 < c9 / (2 * M),
         'Step 3, (F.15)': -2 + 5 * c2 <= 8 * c2 - c9 / (2 * M), 'Step 3, Taylor remainder': 4 - (J + 1) * c9 / (2 * M) <= -1 <= 8 * c2 - c9 / (2 * M),
         'Step 3, identity': 4 * d3 + 1 - m == -2, 'Step 3, replacement': (4 * d3 + 8) * c2 <= 12 * d3 * c2 <= c9 / (4 * M) <= 2,
         'Step 3, end': 10 * M * c0 <= c9 / (8 * M * r1),
         '(F.16)': Ms == 1 or (2 - c9) / (Ms - 1) >= Fr(1, M), '(F.17)': 4 * c2 < 2 * c9, '(F.18)': max(c9 - Fr(1, M), 4 * c2 - Fr(1, M), -2 + 5 * c2) <= -c12,
         '(F.19)': 2 * d + 1 - m < -1, 'case (1)': L * (c11 + 2 * c9) <= c12 / 2 and c10 <= c11, 'case (2)': L * (c10 + 2 * c9) <= c11 / 2 and c11 <= c12,
         'case (3)': 2 * L * c9 <= c10 / 2 and c10 <= c12, 'case (4)': c9 <= c10, 'Step 4, end': 9 * M * c0 <= c9 / (4 * r2), 'delta': c12 <= 1}
    n += 1
    for k in T:
        if not T[k]: bad[k] = bad.get(k, 0) + 1
print('constants: %d random sets, %d inequalities each, violated:' % (n, len(T)), bad or 'none')
def det(A):
    A = [r[:] for r in A]; N = len(A); s = Fr(1)
    for i in range(N):
        p = next((k for k in range(i, N) if A[k][i] != 0), None)
        if p is None: return Fr(0)
        if p != i: A[i], A[p] = A[p], A[i]; s = -s
        s *= A[i][i]
        for k in range(i + 1, N):
            t = A[k][i] / A[i][i]
            for j in range(i, N): A[k][j] -= t * A[i][j]
    return s
def syl(Q, E):  # coefficient lists, highest first, formal degrees d=len(Q)-1, n=len(E)-1; rows xi^{n-1}Q..Q, xi^{d-1}E..E
    d, n = len(Q) - 1, len(E) - 1; return [[Fr(0)] * i + Q + [Fr(0)] * (n - 1 - i) for i in range(n)] + [[Fr(0)] * i + E + [Fr(0)] * (d - 1 - i) for i in range(d)]
ok1 = ok2 = zero = 0; tot = 400
ev = lambda P, x: sum(c * x ** (len(P) - 1 - i) for i, c in enumerate(P))
for t in range(tot):
    d, n = random.randint(1, 5), random.randint(1, 4); R = lambda: Fr(random.randint(-9, 9), random.randint(1, 5))
    Q = [R() for _ in range(d + 1)]
    if t % 3 == 0: Q[0] = Fr(0)
    zero += Q[0] == 0
    roots = [R() for _ in range(n)]; en = Fr(random.choice([-3, -2, -1, 1, 2, 5]), 3); E = [en]
    for r in roots: E = [a - r * b for a, b in zip(E + [Fr(0)], [Fr(0)] + E)]
    D = det(syl(Q, E)); p = en ** d
    for r in roots: p *= ev(Q, r)
    ok2 += D == (-1) ** (d * n) * p
    E2 = [R() for _ in range(n + 1)]; S = syl(Q, E2); D = det(S); x = R(); N = d + n; rhs = [x ** (n - 1 - i) * ev(Q, x) for i in range(n)] + [x ** (d - 1 - i) * ev(E2, x) for i in range(d)]
    ok1 += D == det([row[:N - 1] + [rhs[i]] for i, row in enumerate(S)])   # Cramer: last column replaced = combination of Q(x), E(x)
print('resultants: (R1) %d/%d, (R2) %d/%d exact; leading coefficient of Q equal to 0 in %d cases' % (ok1, tot, ok2, tot, zero))
