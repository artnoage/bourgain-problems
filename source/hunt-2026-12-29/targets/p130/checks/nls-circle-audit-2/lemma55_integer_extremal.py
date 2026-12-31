#!/usr/bin/env python3
"""Lemma 5.5 with integer modes placed at the break points of the piecewise linear functions (floating point, NOT proof).
The statement has q = 10^8, M >= 10^15; here q is small and m_0 large.  The scales of the letters are chosen from the list of all break points.
Printed: the largest value of (exponent - claimed maximal exponent)/x and the configuration.  A value near 0 from below (up to the powers of r) means
that the hand computation is sharp and that the integer version does not exceed it."""
import itertools, math, random
from many_modes_test import Num, lb, L2, g
def ipow(s):
    """an integer close to 2^s, for large s"""
    f = math.floor(s); a = int(2**(s-f)*2**52)
    return a << (f-52) if f >= 52 else a >> (52-f)
def close_up(sc, signs):
    """integer letters of the given log2 scales; the last one closes the momentum"""
    n = [ipow(s)+(t if s > 3 else 0) if s > 0 else 0 for t, s in enumerate(sc)]
    P = sum(a*e for a, e in zip(n, signs)); n.append(-P*signs[-1]); return list(zip(n, signs))
def main():
    best = {'a': (-1e9,), 'b': (-1e9,), 'c': (-1e9,)}
    for q, M, m0 in ((50, 50*200, 40000), (100, 100*1000, 200000)):
        for n in (0, 1, 5, 200):
            N = Num(q, M, m0, n+2); x = N.m[n]; xm = N.m[n-1] if n else N.m[0]
            yc = max(0.0, ((1.2+g)*x+N.lA)/(M-q)); ym = max(0.0, (0.99*xm+N.lA)/(M))
            pts = [0, yc*.999, yc*1.001+1e-6, ym*1.001+1e-6, 1.2*x/q, N.Y(n)*.999, N.Y(n)*1.001]
            lim = max(-2.97*xm+(1.2+2*g)*x+q*yc, -1.98*xm)
            for sc in itertools.combinations_with_replacement(pts, 5):
                for signs in ((1, -1, 1, -1, 1, -1), (1, 1, -1, 1, -1, -1), (1, 1, 1, -1, -1, -1), (1, -1, -1, 1, 1, -1)):
                    lam = close_up(sorted(sc, reverse=True), signs); k = {}
                    for a, e in lam: k[a] = k.get(a, 0)+e
                    k = {a: v for a, v in k.items() if v}
                    if not k or max(lb(a) for a in k) > N.Y(0): continue
                    if n and (sum(abs(v) for v in k.values()) < 6 or any(N.la(lb(a)) >= -0.99*xm for a in k)): continue
                    tot = sum(N.amp(n, lb(a))[0] for a, _ in lam)
                    for h in set(a for a, _ in lam):
                        a_, un = N.amp(n, lb(h))
                        if un is None: continue
                        E = tot-un if h in k else tot-2*a_
                        v = (E-lim)/x; key = 'b' if n else 'a'
                        if v > best[key][0]: best[key] = (v, dict(q=q, n=n, x=x, exponent_per_x=E/x, claimed_per_x=lim/x, scales_times_q_over_x=[round(lb(a)*q/x, 4) for a, _ in lam], h_in_k=h in k))
        for l in (1, 3, 50, 700):
            N = Num(q, M, m0, l+1); x = N.m[l]; yc = ((1.2+g)*m0+N.lA)/(M-q)
            pts = [0, max(0, yc), 1.2*m0/q, N.Y(0)*.999, N.Y(l)/8, N.Y(l)*3/16, N.Y(l)/4, N.Y(l)/2, N.Y(l-1)*1.0001, N.Y(l)*.9999]
            for sc in itertools.combinations_with_replacement(pts, 5):
                for signs in ((1, -1, 1, -1, 1, -1), (1, 1, -1, 1, -1, -1), (1, 1, 1, -1, -1, -1), (1, -1, -1, 1, 1, -1)):
                    lam = close_up(sorted(sc, reverse=True), signs); k = {}
                    for a, e in lam: k[a] = k.get(a, 0)+e
                    k = {a: v for a, v in k.items() if v}
                    if not k: continue
                    w1 = max(lb(a) for a in k)
                    if not (N.Y(l-1) < w1 <= N.Y(l)): continue
                    w4 = sorted((lb(a) for a, _ in lam), reverse=True)[3]
                    E = sum(N.amp0l(l, lb(a)) for a, _ in lam)+min(0.0, 4*q*(3+L2(6)+w4)-2*q*w1)
                    v = (E+4.8*x)/x
                    if v > best['c'][0]: best['c'] = (v, dict(q=q, l=l, x=x, exponent_per_x=E/x, scales_times_q_over_x=[round(lb(a)*q/x, 4) for a, _ in lam], slack_of_r_powers=round(4*q*(3+L2(6))/x, 5)))
    # (b) again: all words of six letters from {-4,...,4} with (2.2) and |k|_1 = 6, m_0 much larger than M (as in the text)
    for q, M, m0 in ((50, 5000, 5*10**7),):
        for n in (1, 5):
            N = Num(q, M, m0, n+2); x = N.m[n]; xm = N.m[n-1]
            for pl in itertools.combinations_with_replacement(range(-4, 5), 3):
                for mi in itertools.combinations_with_replacement(range(-4, 5), 3):
                    if sum(pl) != sum(mi) or set(pl) & set(mi): continue
                    if any(N.la(lb(a)) >= -0.99*xm for a in pl+mi): continue
                    tot = sum(N.amp(n, lb(a))[0] for a in pl+mi)
                    for h in set(pl+mi):
                        a_, un = N.amp(n, lb(h)); E = (tot-un)/x
                        if E > best.get('b2', (-1e9,))[0]: best['b2'] = (E, dict(q=q, n=n, x=x, plus=pl, minus=mi, h=h, claimed_per_x=-2.97*xm/x+1.2+2*g))
    for k_, v in best.items(): print(k_, v)
if __name__ == "__main__": main()
