"""Independent exact check for Part 5: Lemma 27.1, Proposition 26.1 (i) and (ii), formula for h_2.

Method: every polynomial is given by its symmetric coefficient function c(n;m) (n, m tuples of modes, sum n = sum m).
For P of degree (i,i), Q of degree (j,j) and {P,Q} = -i sum_l (P_{v_l} Q_{vbar_l} - P_{vbar_l} Q_{v_l}) the symmetric
coefficient of the bracket at (N;M) is
   -i * i*j * [ mean over A in N (i-1 elements), B in M (i elements) of p(A+l;B) q(N-A;M-B+l)
              - mean over A in N (i elements), B in M (i-1 elements) of p(A;B+l) q(N-A+l;M-B) ].
No finite set of modes and no list of diagrams is needed.  Factors i are carried as powers: all coefficients are
(i)^k times a real rational number; we store the pair (k mod 4, value) implicitly by using 'complex rationals'.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial
from collections import Counter
import random, sys

class CQ:                                   # Gaussian rational
    __slots__ = ("a", "b")
    def __init__(s, a=0, b=0): s.a, s.b = F(a), F(b)
    def __add__(s, o): return CQ(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return CQ(s.a - o.a, s.b - o.b)
    def __mul__(s, o):
        if isinstance(o, CQ): return CQ(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
        return CQ(s.a * o, s.b * o)
    def zero(s): return s.a == 0 and s.b == 0
    def __repr__(s): return f"({s.a}+{s.b}i)"

class Poly:
    def __init__(s, deg, fun): s.deg, s.fun, s.memo = deg, fun, {}
    def __call__(s, n, m):
        key = (tuple(sorted(n)), tuple(sorted(m)))
        if key not in s.memo: s.memo[key] = s.fun(*key)
        return s.memo[key]

def vsum(t):
    return tuple(sum(c) for c in zip(*t)) if t else None
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))

def bracket(P, Q, modes=None):
    i, j = P.deg, Q.deg
    zero = None
    def fun(N, M):
        r = len(N); d = len(N[0]); o = (0,) * d
        tot = CQ()
        for (ka, kb, sign) in ((i - 1, i, 1), (i, i - 1, -1)):
            w = F(1, comb(r, ka) * comb(r, kb)); part = CQ()
            for A in combinations(range(r), ka):
                NA = tuple(N[x] for x in A); NR = tuple(N[x] for x in range(r) if x not in A)
                sA = vsum(NA) if NA else o
                for Bx in combinations(range(r), kb):
                    MB = tuple(M[x] for x in Bx); MR = tuple(M[x] for x in range(r) if x not in Bx)
                    sB = vsum(MB) if MB else o
                    if sign == 1:
                        l = sub(sB, sA)
                        if modes is not None and l not in modes: continue
                        part = part + P(NA + (l,), MB) * Q(NR, MR + (l,))
                    else:
                        l = sub(sA, sB)
                        if modes is not None and l not in modes: continue
                        part = part + P(NA, MB + (l,)) * Q(NR + (l,), MR)
            tot = tot + part * (w * sign)
        return tot * CQ(0, -1) * (i * j)
    return Poly(i + j - 1, fun)

def setup(G, lam=F(1), modes=None):
    d = len(G)
    def om(n): return sum(G[a][b] * n[a] * n[b] for a in range(d) for b in range(d))
    def Om(n, m): return sum(om(x) for x in n) - sum(om(x) for x in m)
    H4 = Poly(2, lambda n, m: CQ(lam / 2))
    h0 = Poly(2, lambda n, m: CQ(lam / 2) if n == m else CQ())
    chi = Poly(2, lambda n, m: CQ() if n == m else CQ(0, lam / 2 / Om(n, m)))
    h1 = bracket(H4, chi, modes)
    A = bracket(h1, chi, modes)
    B = bracket(bracket(h0, chi, modes), chi, modes)
    return om, Om, H4, h0, chi, h1, A, B

def orders(n):
    r = factorial(len(n))
    for c in Counter(n).values(): r //= factorial(c)
    return r

if __name__ == "__main__":
    random.seed(5)
    n = ((0, 0), (0, 2), (1, 1), (1, 1)); m = ((0, 1), (0, 1), (1, 0), (1, 2))
    S = lambda t: tuple(sum(x[a] * x[b] for x in t) for a, b in ((0, 0), (0, 1), (1, 1)))
    print("monomial of 26.1(i): sums", vsum(n), vsum(m), " second moments", S(n), S(m), " ordered pairs", orders(n) * orders(m))
    def formula(g11, g12, g22):
        D = g11 * g22 - g12**2
        return 8 * D**2 * (g11 * g22 + g12**2) / (g11 * g12**2 * g22 * (g11**2 - 4 * g12**2) * (g12**2 - 4 * g22**2))
    good = 0; parts = []
    for t in range(60):
        while True:
            g11, g12, g22 = (F(random.randint(1, 40), random.randint(1, 15)), F(random.randint(-40, 40), random.randint(1, 15)), F(random.randint(1, 40), random.randint(1, 15)))
            if g12 != 0 and g11 * g22 != g12**2 and abs(g11) != 2 * abs(g12) and abs(g12) != 2 * g22: break
        try:
            om, Om, H4, h0, chi, h1, A, B = setup([[g11, g12], [g12, g22]])
            a, b = A(n, m), B(n, m)
        except ZeroDivisionError:
            continue
        c = a * F(1, 3) + b * F(1, 6)
        val = c * (orders(n) * orders(m))
        assert val.b == 0 and Om(n, m) == 0
        assert val.a == formula(g11, g12, g22), (g11, g12, g22, val, formula(g11, g12, g22))
        good += 1
        if t < 3: parts.append((g11, g12, g22, str(val.a), str((a * F(144, 3)).a), str((b * 24).a)))
    print("26.1(i): 144*[1/3 {{H4,chi},chi} + 1/6 {{h0,chi},chi}] = formula exactly for", good, "random rational matrices")
    for p in parts: print("   g11,g12,g22 =", *p[:3], " coefficient", p[3], " = part of 1/3", p[4], "+ part of 1/6", p[5])
