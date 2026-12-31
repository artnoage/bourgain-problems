# Degree 6 and 8 after Step 0 of Prop. 3.5 for f(y)=y+c*y^2 (floats).  Sup of |P~'|, V_1|P~'|, V_2|P~'| for growing N.
from collections import defaultdict, Counter
from math import factorial
import itertools, sys
br = lambda n: max(1, abs(n))
def Vl(lam, l):
    c = Counter(lam)
    sp = sorted([n for n in set(n for n, s in lam) if c[(n, 1)] == 1 and c[(n, -1)] == 1], key=lambda n: -br(n))
    if not sp: return 1.0
    ex = set(sp[:l]); v = max([1]+[br(n) for n, s in lam if n not in ex])
    return max(1.0, br(sp[0])/v)
def norder(lam):
    r = factorial(len(lam))
    for c in Counter(lam).values(): r //= factorial(c)
    return r
def Dval(lam): return sum(-s*n*n for n, s in lam)
def iszero(lam):
    k = Counter()
    for n, s in lam: k[n] -= s
    return not any(k.values())
def bracket(G, FF):
    """{G, -i FF} = - sum_n (d_u G d_ubar FF - d_ubar G d_u FF)"""
    by = defaultdict(list)
    for lam, c in G.items():
        for x, mult in Counter(lam).items():
            l2 = list(lam); l2.remove(x); by[x].append((tuple(l2), c*mult))
    out = defaultdict(float)
    for lam, c in FF.items():
        for x, mult in Counter(lam).items():
            l2 = list(lam); l2.remove(x); l2 = tuple(l2); n, s = x
            sg = -1 if s == -1 else 1
            for l3, c3 in by.get((n, -s), ()):
                out[tuple(sorted(l3+l2))] += sg*c*mult*c3
    return out
c5 = 1.0
for N in (3, 4, 5, 6):
    R = range(-N, N+1)
    P4 = defaultdict(float)
    for a, b, c in itertools.product(R, R, R):
        d = a+b-c
        if abs(d) > N or {a, b} == {c, d}: continue
        P4[tuple(sorted([(a, 1), (b, 1), (c, -1), (d, -1)]))] += .5
    for n in R: P4[tuple(sorted([(n, 1), (n, 1), (n, -1), (n, -1)]))] = -.5
    # quintic part of P_red at m=0 (terms with factor m dropped): 1/3 * [ avint |u|^6 with S1 -> 0 ]
    # e_t(I outside supp) with S1=0:  t=1: -sum_supp I ; t=3: S3/3 ; index with |kappa|=6: 36/(a!b!)
    P6 = defaultdict(float)
    for a in itertools.combinations_with_replacement(R, 3):
        for b in itertools.combinations_with_replacement(R, 3):
            if sum(a) != sum(b): continue
            ca, cb = Counter(a), Counter(b)
            pairs = [n for n in ca if ca[n] == 1 and cb.get(n, 0) == 1]
            if pairs: continue
            cf = 36.0
            for v in list(ca.values())+list(cb.values()): cf /= factorial(v)
            P6[tuple(sorted([(n, 1) for n in a]+[(n, -1) for n in b]))] += c5*cf/3
    for lam, c in list(P4.items()):          # kappa with |kappa|=4 (no simple pairs), t=1:  -sum_{supp kappa} I_h, coefficient 36/(a!b!)
        a = [n for n, s in lam if s == 1]; b = [n for n, s in lam if s == -1]
        cf = 36.0
        for v in list(Counter(a).values())+list(Counter(b).values()): cf /= factorial(v)
        for h in set(a) | set(b):
            P6[tuple(sorted(list(lam)+[(h, 1), (h, -1)]))] -= c5*cf/3
    for n in R: P6[tuple(sorted([(n, 1)]*3+[(n, -1)]*3))] += c5*36*(1/3)/3
    S = {lam: c for lam, c in P4.items() if not iszero(lam)}
    FF = {lam: c/Dval(lam) for lam, c in S.items()}
    H1 = {lam: c-(S.get(lam, 0)/2) for lam, c in P4.items()}      # n=1: P-1/2 P_S
    H2 = {lam: c-(S.get(lam, 0)/3) for lam, c in P4.items()}      # n=2: P-1/3 P_S
    d6 = bracket(H1, FF)
    for lam, c in P6.items(): d6[lam] += c
    d8 = bracket(P6, FF)
    b2 = bracket(bracket(H2, FF), FF)
    for lam, c in b2.items(): d8[lam] += c/2
    res = []
    for dd in (d6, d8):
        m0 = m1 = m2 = 0
        for lam, c in dd.items():
            t = abs(c)/norder(lam)
            m0 = max(m0, t); m1 = max(m1, t*Vl(lam, 1)); m2 = max(m2, t*Vl(lam, 2))
        res.append("max|P~|=%.5f V1: %.5f V2: %.5f (%d monomials)" % (m0, m1, m2, len(dd)))
    print("N=%d deg 6: %s\n     deg 8: %s" % (N, res[0], res[1]), flush=True)
