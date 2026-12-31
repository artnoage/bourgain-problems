#!/usr/bin/env python3
"""Exact test of 34.1 and (34.10): directions v_i, (D1)-(D3), lattice points, coordinates (z,e,y), norms of the forms."""
from fractions import Fraction as F
import random, sys
random.seed(1)

def theta(x, m):
    t = [x]
    for j in range(m + 1):
        t.append(min(t[j], F(1, 2**j) - t[j]))
    return t                                   # theta_0 .. theta_{m+1}

class Net:
    """X = (d_0..d_m, y_0..y_{m+1}) as a list of length 2m+3"""
    def __init__(s, m):
        s.m = m; s.n = 2 * m + 3
    def d(s, X, j): return X[j]
    def y(s, X, j): return X[s.m + 1 + j]
    def e(s, X, j): return s.d(X, j) - 2 * s.d(X, j + 1) if j < s.m else s.y(X, s.m + 1)
    def Aj(s, X, j): return s.y(X, j + 1) - s.y(X, j)
    def Bj(s, X, j): return s.y(X, j + 1) + s.y(X, j) - s.d(X, j)
    def form(s, f, j):                          # coefficient vector of a form
        out = []
        for k in range(s.n):
            E = [0] * s.n; E[k] = 1
            out.append(f(E, j))
        return out

def v(i, m):
    x = F(i, 2**m)
    return [F(1, 2**j) for j in range(m + 1)] + theta(x, m)

bad = 0
def chk(c, msg):
    global bad
    if not c:
        bad += 1; print("FAIL", msg)

maxnorm = 0; stats = {}
def test(m, idx):
    global maxnorm
    N = 2**(m - 1); net = Net(m); K = m + 2
    # norms of the forms
    for j in range(m + 1):
        ne = sum(c * c for c in net.form(net.e, j)); nA = sum(c * c for c in net.form(net.Aj, j)); nB = sum(c * c for c in net.form(net.Bj, j))
        chk(ne == (5 if j < m else 1) and nA == 2 and nB == 3, ("norms", m, j))
    prev = None; previ = None
    both = 0
    for i in idx:
        vi = v(i, m)
        th = vi[m + 1:]
        chk(all(0 <= th[j] <= F(1, 2**j) for j in range(m + 2)), ("theta range", m, i))
        chk(th[m] in (0, F(1, 2**m)) and th[m + 1] == 0, ("theta end", m, i))
        chk(all(net.e(vi, j) == 0 for j in range(m + 1)), ("e_j(v_i)", m, i))
        for j in range(m + 1):
            a, b = net.Aj(vi, j), net.Bj(vi, j)
            chk(a == th[j + 1] - th[j] and b == th[j + 1] + th[j] - F(1, 2**j), ("A,B formula", m, i, j))
            chk(a * b == 0 and a <= 0 and b <= 0, ("A or B zero", m, i, j))
            both += (a == 0 and b == 0)
        chk(all((2**m * c).denominator == 1 for c in vi) and vi[0] == 1, ("integrality", m, i))
        n2 = sum(c * c for c in vi)
        chk(1 <= n2 <= F(23, 12), ("|v_i|", m, i)); maxnorm = max(maxnorm, n2)
        if prev is not None and previ == i - 1:
            diff = [a - b for a, b in zip(vi, prev)]
            chk(sum(c * c for c in diff) <= K * F(1, 4**m), ("D3", m, i))
            chk(sum(c * c for c in diff) <= (m + 1) * F(1, 4**m), ("D3 with m+1", m, i))
        prev, previ = vi, i
    stats[m] = both
    # end directions
    if 0 in idx and N in idx:
        chk(v(0, m)[m + 1:] == [0] * (m + 2), ("v_0", m))
        chk(v(N, m)[m + 1:] == [F(1, 2), F(1, 2)] + [0] * m, ("v_N", m))
    # (34.10) and invertibility of X -> (z,e,y)
    for _ in range(20):
        X = [F(random.randint(-50, 50), random.randint(1, 9)) for _ in range(net.n)]
        z = X[0]; e = [net.e(X, j) for j in range(m + 1)]; y = [net.y(X, j) for j in range(m + 1)]
        for j in range(m + 1):
            chk(net.d(X, j) == F(1, 2**j) * z - sum((F(1, 2**(j - i)) * e[i] for i in range(j)), F(0)), ("34.10", m, j))
        chk(net.y(X, m + 1) == e[m], ("y_{m+1}=e_m", m))
        if True:
            X0 = X[:]; X0[0] = F(0)
            # a point with z=0 and given e,y
            Y = [F(0)] * net.n
            for j in range(1, m + 1):
                Y[j] = -sum((F(1, 2**(j - i)) * e[i] for i in range(j)), F(0))
            for j in range(m + 1): Y[m + 1 + j] = y[j]
            Y[2 * m + 2] = e[m]
            chk([net.e(Y, j) for j in range(m + 1)] == e and [net.y(Y, j) for j in range(m + 1)] == y and Y[0] == 0, ("inverse", m))
            einf = max(abs(c) for c in e)
            chk(all(abs(Y[j]) <= einf for j in range(m + 1)), ("|d_j|<=|e|", m))

for m in range(1, 13):
    test(m, list(range(2**(m - 1) + 1)))
for m in (40, 100, 303):
    N = 2**(m - 1)
    I = sorted(set([0, 1, 2, N - 1, N] + [x for k in range(20) for x in (lambda r: (r, r + 1))(random.randrange(N))]))
    test(m, I)
print("max |v_i|^2 =", float(maxnorm), "<= 23/12 =", 23 / 12)
print("number of (i,j) with A_j(v_i) = B_j(v_i) = 0 (choice of varsigma is ambiguous):", stats)
print("failures:", bad)
sys.exit(1 if bad else 0)
