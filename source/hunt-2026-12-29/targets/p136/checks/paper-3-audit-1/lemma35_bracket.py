"""Lemma 3.5 and Remark 8.5: independent computation in the MONOMIAL basis (multisets), exact rationals.
P = sum_mu p_mu z^mu,  mu=(N,M) multisets.  {z^mu,z^nu} = -i sum_p (N_p M'_p - M_p N'_p) z^{mu+nu-p-pbar}.
All coefficients below are real up to a power of i; we store chi_2 = i * X with X real, so that
{P, chi_2} = {P, iX} = sum_p (N_p M'_p - M_p N'_p) P_mu X_nu z^{...}   (real).
"""
import random, itertools, sys
from fractions import Fraction as Fr
from collections import Counter
from functools import lru_cache
from math import factorial

class Metric:
    def __init__(self, G):
        self.G = G; self.d = len(G)
    def om(self, n):
        G = self.G; d = self.d
        return sum(G[i][j]*n[i]*n[j] for i in range(d) for j in range(d))
    def ip(self, x, y):
        G = self.G; d = self.d
        return sum(G[i][j]*x[i]*y[j] for i in range(d) for j in range(d))

def orderings(t):
    c = Counter(t); r = factorial(len(t))
    for v in c.values(): r //= factorial(v)
    return r

def key(N, M): return (tuple(sorted(N)), tuple(sorted(M)))
def add(x, y): return tuple(a+b for a, b in zip(x, y))
def sub(x, y): return tuple(a-b for a, b in zip(x, y))
def vsum(L, d):
    s = (0,)*d
    for v in L: s = add(s, v)
    return s

class NF:
    """lambda = 1. inB(p) tells whether p is allowed as contraction index."""
    def __init__(self, met, inB=lambda p: True):
        self.m = met; self.inB = inB; self.cache6 = {}
    def h4(self, N, M):       # coefficient of the monomial (multisets) in H_4 = 1/2 sum
        return Fr(1, 2)*orderings(N)*orderings(M)
    def Om(self, N, M):
        return sum(self.m.om(n) for n in N)-sum(self.m.om(x) for x in M)
    def X2(self, N, M):       # chi_2 = i X2 : coefficient c/Omega, 0 on trivial monomials
        N, M = key(N, M)
        if N == M: return Fr(0)
        O = self.Om(N, M)
        if O == 0: raise ZeroDivisionError("nontrivial quartic resonance %s %s" % (N, M))
        return self.h4(N, M)/O
    def h0(self, N, M):
        N, M = key(N, M)
        return self.h4(N, M) if N == M else Fr(0)
    def bracket_with_chi2(self, P, N, M):
        """coefficient of z^(N,M) in {P, chi_2}; P(N,M) gives the coefficient of a monomial of degree |N|+|M|-2"""
        d = self.m.d
        N, M = key(N, M)
        k = len(N)              # result has degree 2k; P has degree 2k-2; chi_2 has degree 4
        tot = Fr(0)
        # case A: P contains z_p, chi contains zbar_p :  chi=(N2 , M2+p) with |N2|=2,|M2|=1 ; P=(N1+p, M1), |N1|=k-2, |M1|=k-1
        for N2 in set(itertools.combinations(N, 2)):
            N1 = list(N)
            for x in N2: N1.remove(x)
            for M2 in set(M):
                M1 = list(M); M1.remove(M2)
                p = sub(add(N2[0], N2[1]), M2)
                if not self.inB(p): continue
                x = self.X2(N2, (M2, p))
                if x == 0: continue
                c = P(tuple(N1)+(p,), tuple(M1))
                if c == 0: continue
                tot += (N1.count(p)+1)*((M2 == p)+1)*c*x
        # case B: P contains zbar_p, chi contains z_p : chi=(N2+p, M2), |N2|=1,|M2|=2 ; P=(N1, M1+p)
        for M2 in set(itertools.combinations(M, 2)):
            M1 = list(M)
            for x in M2: M1.remove(x)
            for N2 in set(N):
                N1 = list(N); N1.remove(N2)
                p = sub(add(M2[0], M2[1]), N2)
                if not self.inB(p): continue
                x = self.X2((N2, p), M2)
                if x == 0: continue
                c = P(tuple(N1), tuple(M1)+(p,))
                if c == 0: continue
                tot -= (M1.count(p)+1)*((N2 == p)+1)*c*x
        return tot
    def k6_H4(self, N, M):    # {H4,chi2}
        k = ('H', key(N, M))
        if k not in self.cache6: self.cache6[k] = self.bracket_with_chi2(self.h4, N, M)
        return self.cache6[k]
    def k6_h0(self, N, M):    # {h0,chi2}
        k = ('0', key(N, M))
        if k not in self.cache6: self.cache6[k] = self.bracket_with_chi2(self.h0, N, M)
        return self.cache6[k]
    def sextic(self, N, M):   # resonant coefficient for F=0: 1/2 {H4,chi2}  (monomial-basis coefficient)
        return Fr(1, 2)*self.k6_H4(N, M)
    def octic(self, N, M):    # [1/3 {{H4,chi2},chi2} + 1/6 {{h0,chi2},chi2}]
        return Fr(1, 3)*self.bracket_with_chi2(self.k6_H4, N, M)+Fr(1, 6)*self.bracket_with_chi2(self.k6_h0, N, M)

def Dsum(met, n, m, inB=lambda p: True):
    s = Fr(0)
    for j in range(3):
        a, b = [i for i in range(3) if i != j]
        for l in range(3):
            p = sub(add(n[a], n[b]), m[l])
            if not inB(p): continue
            s += 1/met.ip(sub(n[a], m[l]), sub(n[b], m[l]))
    return s

def random_metric(d, big=10**6):
    while True:
        L = [[Fr(random.randint(-big, big), random.randint(1, big)) for _ in range(d)] for _ in range(d)]
        G = [[sum(L[i][k]*L[j][k] for k in range(d)) for j in range(d)] for i in range(d)]
        # positive definite almost surely
        return Metric(G)

if __name__ == "__main__":
    random.seed(2)
    # resonant sextics with S=0 in a box, d=2 and d=3
    from collections import defaultdict
    for d, R in ((1, 9), (2, 3), (3, 1)):
        pts = list(itertools.product(range(-R, R+1), repeat=d))
        tab = defaultdict(list)
        for tr in itertools.combinations_with_replacement(pts, 3):
            s1 = vsum(tr, d)
            s2 = tuple(sum(p[i]*p[j] for p in tr) for i in range(d) for j in range(i, d))
            tab[(s1, s2)].append(tr)
        pairs = []
        for L in tab.values():
            for n, m in itertools.combinations(L, 2):
                if not (set(n) & set(m)): pairs.append((n, m))
        random.shuffle(pairs)
        rep = sum(1 for n, m in pairs if len(set(n)) < 3 or len(set(m)) < 3)
        ntest = 0
        for n, m in pairs[:600]:
            met = random_metric(d)
            nf = NF(met)
            # full lattice: coefficient must vanish
            c = nf.sextic(n, m)
            assert c == 0, (n, m, c)
            # truncated box: only contraction indices in a ball: formula (3.7) with the partial sum
            r2 = random.choice([2, 3, 5, 8, 10, 13, 20])
            inB = lambda p: sum(x*x for x in p) <= r2
            nft = NF(met, inB)
            c = nft.sextic(n, m)
            expect = -Fr(1, 18)*Dsum(met, n, m, inB)*orderings(n)*orderings(m)
            assert c == expect, (n, m, c, expect)
            ntest += 1
        print("d=%d box %d: nontrivial S=0 sextic pairs: %d (with repeated indices: %d); tested %d: full coefficient 0, truncated = formula (3.7)" % (d, R, len(pairs), rep, ntest))
    # torus (1.3): approximate sqrt2 cannot be used exactly -> use Q(sqrt2) arithmetic
    class S2:
        __slots__ = ("a", "b")
        def __init__(s, a, b=0): s.a = Fr(a); s.b = Fr(b)
        def __add__(s, o): o = o if isinstance(o, S2) else S2(o); return S2(s.a+o.a, s.b+o.b)
        __radd__ = __add__
        def __neg__(s): return S2(-s.a, -s.b)
        def __sub__(s, o): o = o if isinstance(o, S2) else S2(o); return S2(s.a-o.a, s.b-o.b)
        def __rsub__(s, o): return S2(o)-s
        def __mul__(s, o): o = o if isinstance(o, S2) else S2(o); return S2(s.a*o.a+2*s.b*o.b, s.a*o.b+s.b*o.a)
        __rmul__ = __mul__
        def inv(s): n = s.a*s.a-2*s.b*s.b; return S2(s.a/n, -s.b/n)
        def __truediv__(s, o): o = o if isinstance(o, S2) else S2(o); return s*o.inv()
        def __rtruediv__(s, o): return S2(o)*s.inv()
        def __eq__(s, o): o = o if isinstance(o, S2) else S2(o); return s.a == o.a and s.b == o.b
        def __repr__(s): return "%s+%s*sqrt2" % (s.a, s.b)
    met = Metric([[S2(1), S2(0, 1)], [S2(0, 1), S2(3)]])
    nf = NF(met)
    n = ((-2, 0), (1, 0), (1, 0)); m = ((0, -1), (0, 0), (0, 1))
    print("torus (1.3): Omega =", nf.Om(n, m), " monomial coefficient/orderings =", nf.sextic(n, m)*Fr(1, orderings(n)*orderings(m)), "(expected lambda^2/6)")
    print("D matrix:", [[met.ip(sub(n[a], m[l]), sub(n[b], m[l])) for l in range(3)] for a, b in ((1, 2), (0, 2), (0, 1))])

    # Remark 8.5
    def octic_formula(met, p, q):
        A1, A2, A3 = met.ip(p, p), met.ip(p, q), met.ip(q, q)
        return 8*(A1*A3-A2*A2)**2*(A1*A3+A2*A2)/(A1*A2*A2*A3*(A1*A1-4*A2*A2)*(A2*A2-4*A3*A3))
    for d in (2, 3):
        ok = 0
        for _ in range(12):
            p = tuple(random.randint(-3, 3) for _ in range(d)); q = tuple(random.randint(-3, 3) for _ in range(d))
            # linear independence
            if all(p[i]*q[j] == p[j]*q[i] for i in range(d) for j in range(d)): continue
            met = random_metric(d, 50)
            nf = NF(met)
            two = lambda v: tuple(2*x for x in v)
            n = ((0,)*d, two(q), add(p, q), add(p, q)); m = (q, q, p, add(p, two(q)))
            try:
                c = nf.octic(n, m)
                f = octic_formula(met, p, q)
            except ZeroDivisionError as e:
                print("skip", e); continue
            assert c == f, (c, f, c/f)
            assert c != 0
            ok += 1
        print("Remark 8.5, d=%d: formula confirmed exactly in %d random examples" % (d, ok))
