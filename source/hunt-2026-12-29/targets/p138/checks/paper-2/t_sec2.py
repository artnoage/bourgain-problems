# Independent checks of Section 2 (exact rational arithmetic, small N)
# Lemma 2.1: P(u) = P_red(u; m(u)), no simple pairs, degrees, degree-4 integrable part.
# Lemma 2.2: numerical check of the phase trick.
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr, product
from math import factorial
from collections import defaultdict
import random, cmath

def multinom(ms):
    c = factorial(len(ms))
    d = defaultdict(int)
    for x in ms: d[x] += 1
    for v in d.values(): c //= factorial(v)
    return c

def P_full(p, N):
    """avint |u|^{2p+2} as dict (alpha,beta)->coef; alpha,beta sorted tuples of modes"""
    out = defaultdict(Fr)
    modes = range(-N, N+1)
    bysum = defaultdict(list)
    for a in cwr(modes, p+1): bysum[sum(a)].append(a)
    for s, L in bysum.items():
        for a in L:
            for b in L:
                out[(a, b)] += multinom(a)*multinom(b)
    return out

def poly_mul(A, B):
    """polynomials in (m, monomials): dict ((a,b), j)->coef ; j = power of m"""
    C = defaultdict(Fr)
    for ((a, b), j), x in A.items():
        for ((a2, b2), j2), y in B.items():
            C[((tuple(sorted(a+a2)), tuple(sorted(b+b2))), j+j2)] += x*y
    return C

def elem_sym_red(t, supp, N):
    """coefficient of z^t in exp sum_a (-1)^{a-1} z^a/a (S_a - sum_{supp} I^a), S_1 := m"""
    # Newton: t e_t = sum_{a=1}^t (-1)^{a-1} e_{t-a} p_a
    modes = range(-N, N+1)
    def ps(a):
        d = defaultdict(Fr)
        if a == 1:
            d[(((), ()), 1)] += 1
        else:
            for h in modes: d[(((h,)*a, (h,)*a), 0)] += 1
        for h in supp: d[(((h,)*a, (h,)*a), 0)] -= 1
        return d
    e = [defaultdict(Fr)]
    e[0][(((), ()), 0)] = Fr(1)
    for k in range(1, t+1):
        acc = defaultdict(Fr)
        for a in range(1, k+1):
            sg = Fr((-1)**(a-1), k)
            for key, v in poly_mul(e[k-a], ps(a)).items(): acc[key] += sg*v
        e.append(acc)
    return {k: v for k, v in e[t].items() if v != 0}

def simple_pairs(a, b):
    S = []
    for h in set(a) | set(b):
        if a.count(h) == 1 and b.count(h) == 1: S.append(h)
    return S

def P_red(p, N):
    full = P_full(p, N)
    out = defaultdict(Fr)
    seen = set()
    for (a, b), c in full.items():
        S = simple_pairs(a, b)
        ka = tuple(x for x in a if x not in S); kb = tuple(x for x in b if x not in S)
        if (ka, kb) in seen: continue
        seen.add((ka, kb))
        supp = set(ka) | set(kb)
        t = p+1-len(ka)
        E = elem_sym_red(t, supp, N)
        for ((x, y), j), v in E.items():
            out[((tuple(sorted(ka+x)), tuple(sorted(kb+y))), j)] += c*v
    # NB: kappa for which no S of size t exists inside Z_N would be lost; add them: all kappa with |kappa|<=2p+2
    modes = range(-N, N+1)
    for l in range(0, p+2):
        for ka in cwr(modes, l):
            for kb in cwr(modes, l):
                if sum(ka) != sum(kb): continue
                if simple_pairs(ka, kb): continue
                if (ka, kb) in seen: continue
                seen.add((ka, kb))
                t = p+1-l
                # coefficient ((p+1)!)^2/(alpha! beta!) depends on kappa only
                def fac(z):
                    r = 1
                    for h in set(z): r *= factorial(z.count(h))
                    return r
                c = Fr(factorial(p+1)**2, fac(ka)*fac(kb))
                for ((x, y), j), v in elem_sym_red(t, set(ka)|set(kb), N).items():
                    out[((tuple(sorted(ka+x)), tuple(sorted(kb+y))), j)] += c*v
    return {k: v for k, v in out.items() if v != 0}

def subst_m(red, N):
    out = defaultdict(Fr)
    modes = range(-N, N+1)
    for ((a, b), j), c in red.items():
        cur = {(a, b): c}
        for _ in range(j):
            nxt = defaultdict(Fr)
            for (x, y), v in cur.items():
                for h in modes: nxt[(tuple(sorted(x+(h,))), tuple(sorted(y+(h,))))] += v
            cur = nxt
        for k, v in cur.items(): out[k] += v
    return {k: v for k, v in out.items() if v != 0}

for p, N in [(1, 2), (1, 3), (2, 1), (2, 2), (3, 1)]:
    full = {k: v for k, v in P_full(p, N).items() if v != 0}
    red = P_red(p, N)
    back = subst_m(red, N)
    ok = back == full
    degs = sorted({2*len(a) for ((a, b), j) in red})
    sp = [k for k in red if simple_pairs(*k[0])]
    mx = max(abs(v) for v in red.values())
    q4 = {((a, b), j): v for ((a, b), j), v in red.items() if len(a) == 2 and a == b}
    print("p,N", p, N, "identity:", ok, "degrees", degs, "with simple pairs:", len(sp), "max coef", mx,
          "deg4,k=0:", sorted({(j, str(v)) for (k, j), v in q4.items()}), "all of the form |u_h|^4:", all(a[0] == a[1] for ((a, b), j) in q4))
