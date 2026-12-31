"""
T3. (6.1): kappa(A) <= 3 S(A)^2 and S(A) <= 8 ceil(kappa(A))^2 for finite A in F_2^n, 0 not in A.
S_real(A) = max over signs eps of min{||f||_1 : f^ = eps on A} (extreme points of the cube).
S_real <= S <= 2 S_real.  So a violation of the first inequality needs kappa > 3 (2 S_real)^2, of the second S_real > 8 k^2.
Also checks the interpolation measure of the second inequality for a Rado-Horn partition found by matroid partition (brute force).
"""
import itertools, random, math
import numpy as np
from scipy.optimize import linprog
random.seed(11)

def rank(vs):
    b = []
    for v in vs:
        for x in b:
            v = min(v, v ^ x)
        if v:
            b.append(v)
    return len(b)

def kappa(A):
    # sup over subsets is attained on flats: A cap span(B); enumerate all subsets for small A
    best = 0
    for r in range(1, len(A)+1):
        for B in itertools.combinations(A, r):
            best = max(best, r/rank(B))
    return best

def partition(A, k):
    """partition of A into k independent sets by augmentation (backtracking, small sets)."""
    classes = [[] for _ in range(k)]
    A = list(A)
    def rec(i):
        if i == len(A):
            return True
        for j in range(k):
            if rank(classes[j]+[A[i]]) == len(classes[j])+1:
                classes[j].append(A[i])
                if rec(i+1):
                    return True
                classes[j].pop()
            if not classes[j]:
                break
        return False
    return classes if rec(0) else None

def chars(n):
    N = 2**n
    return np.array([[1 - 2*(bin(g & x).count('1') & 1) for x in range(N)] for g in range(N)], dtype=float)

def S_real(A, n, M):
    N = 2**n
    B = M[list(A)]/N
    best = 0
    for s in itertools.product([1, -1], repeat=len(A)-1):
        phi = np.array((1,)+s, float)
        r = linprog(np.ones(2*N)/N, A_eq=np.hstack([B, -B]), b_eq=phi, bounds=(0, None), method='highs')
        assert r.status == 0
        best = max(best, r.fun)
    return best

worst1 = worst2 = 0
for trial in range(60):
    n = random.choice([2, 3, 4])
    M = chars(n); N = 2**n
    size = random.randint(1, min(8, 2**n-1))
    A = random.sample(range(1, 2**n), size)
    kap = kappa(A); k = math.ceil(kap - 1e-12)
    S = S_real(A, n, M)
    assert kap <= 3*(2*S)**2
    assert S <= 8*k**2
    worst1 = max(worst1, kap/(3*S**2)); worst2 = max(worst2, S/(8*k**2))
    P = partition(A, k)
    assert P is not None, (A, k)
    for t in range(5):
        eps = {a: random.choice([1, -1]) for a in A}
        mu = np.zeros(N)
        for E in P:
            f = np.full(N, 2.0*k)
            for e in E:
                f = f*(1 + eps[e]/(2*k)*M[e])
            mu += f
        assert np.mean(np.abs(mu)) <= 2*k*k + 1e-9
        for e in A:
            assert abs(np.mean(mu*M[e]) - eps[e]) <= 0.5 + 1e-12
print('all checks passed; max kappa/(3 S_real^2) =', worst1, '; max S_real/(8k^2) =', worst2)
# Hoeffding step: 2 * 2^d * exp(-3d/2) < 1 for d >= 1
print([round(2*2**d*math.exp(-1.5*d), 4) for d in range(1, 6)])
