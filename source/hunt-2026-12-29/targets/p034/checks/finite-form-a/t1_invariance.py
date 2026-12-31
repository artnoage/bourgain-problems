"""
T1. N_delta(F) for subsets F of F_2^n, exactly up to LP tolerance.

For F_2-spaces real polynomials suffice (Re of p has the coefficients Re p^, characters are real).
N_delta(F) = max over extreme points p of the unit ball of (C_F, real) of  max_{nu in P_delta} int p dnu.
Extreme points: vertices of {a in R^F : |sum a_g g(x)| <= 1 for all x}; enumerated by brute force (|F| <= 5).

Checks:
 (i)   N_delta(F) computed in F_2^n and in F_2^(n+1) (F embedded, also by a random injective linear map) agree.
 (ii)  N_delta(F) <= min(1, delta |F|, delta S(F)), monotone in delta and F.
 (iii) duality of Lemma 3.2: min ||f||_1 with f^ = phi on F  =  max over the unit ball of C_F.
"""
import itertools, random
import numpy as np
from scipy.optimize import linprog

random.seed(1); np.random.seed(1)

def chars(n):
    pts = list(range(2**n))
    M = np.array([[1 - 2*(bin(g & x).count('1') & 1) for x in pts] for g in pts], dtype=float)
    return M  # M[g,x]

def vertices(A):
    """vertices of {a: |A^T a| <= 1}, A: |F| x N (values of the characters of F)."""
    k, N = A.shape
    cols = np.unique(A.T, axis=0)
    # remove antipodal duplicates
    keep = []
    for c in cols:
        if not any(np.array_equal(c, -d) for d in keep):
            keep.append(c)
    C = np.array(keep)
    V = set()
    for idx in itertools.combinations(range(len(C)), k):
        B = C[list(idx)]
        if abs(np.linalg.det(B)) < 1e-9:
            continue
        Binv = np.linalg.inv(B)
        for s in itertools.product([1, -1], repeat=k-1):
            rhs = np.array((1,) + s, dtype=float)
            a = Binv @ rhs
            if np.max(np.abs(C @ a)) <= 1 + 1e-9:
                V.add(tuple(np.round(a, 10)))
                V.add(tuple(np.round(-a, 10)))
    return np.array(sorted(V))

def N_delta(F, n, delta, V=None):
    M = chars(n)
    N = 2**n
    A = M[F]
    if V is None:
        V = vertices(A)
    others = [g for g in range(1, N)]
    G = M[others]
    A_ub = np.vstack([G, -G]); b_ub = np.full(2*len(others), delta)
    A_eq = np.ones((1, N)); b_eq = [1.0]
    best = 0
    for a in V:
        c = -(a @ A)
        r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method='highs')
        assert r.status == 0
        best = max(best, -r.fun)
    return best

def sidon_real(F, n, V=None):
    A = chars(n)[F]
    if V is None:
        V = vertices(A)
    return max(np.abs(a).sum() for a in V)

def quotient_norm(phi, F, n):
    """min ||f||_1 (normalised Haar measure) with f^ = phi on F, real f."""
    M = chars(n); N = 2**n
    A = M[F] / N
    # f = u - v
    c = np.ones(2*N) / N
    r = linprog(c, A_eq=np.hstack([A, -A]), b_eq=phi, bounds=(0, None), method='highs')
    assert r.status == 0
    return r.fun

def embed(F, n):
    """random injective linear map F_2^n -> F_2^(n+1)"""
    while True:
        cols = [random.randrange(1, 2**(n+1)) for _ in range(n)]
        im = set()
        ok = True
        for x in range(2**n):
            y = 0
            for i in range(n):
                if x >> i & 1:
                    y ^= cols[i]
            if y in im:
                ok = False; break
            im.add(y)
        if ok:
            break
    out = []
    for x in F:
        y = 0
        for i in range(n):
            if x >> i & 1:
                y ^= cols[i]
        out.append(y)
    return out

if __name__ == '__main__':
    maxdiff = 0
    n = 3
    for trial in range(14):
        k = random.choice([2, 3, 4, 5])
        F = random.sample(range(1, 2**n), k)
        V = vertices(chars(n)[F])
        S = sidon_real(F, n, V)
        F1 = embed(F, n)
        V1 = vertices(chars(n+1)[F1])
        prev = 0
        for delta in (0.05, 0.2, 0.5, 0.8, 1.0):
            a = N_delta(F, n, delta, V)
            b = N_delta(F1, n+1, delta, V1)
            maxdiff = max(maxdiff, abs(a-b))
            assert a <= min(1, delta*k, delta*S) + 1e-7
            assert a >= prev - 1e-9
            prev = a
            print(F, '->', F1, 'delta', delta, 'N(n)=%.6f N(n+1)=%.6f  S_real=%.4f' % (a, b, S))
        # duality
        for _ in range(3):
            phi = np.random.randn(k)
            q = quotient_norm(phi, F, n)
            d = max(abs(a @ phi) for a in V)
            assert abs(q-d) < 1e-7, (q, d)
    print('max difference between the groups:', maxdiff)
    # monotone in F
    for trial in range(6):
        F = random.sample(range(1, 2**n), 5)
        for d in (0.1, 0.3):
            assert N_delta(F[:3], n, d) <= N_delta(F[:4], n, d) + 1e-9 <= N_delta(F, n, d) + 2e-9
    print('monotonicity in F: ok')
