# coefficient of the resonance k* in P_0 (degree 6) for the cubic equation, for truncations N = 2,...,7
import normalform5 as nf, importlib, itertools
from fractions import Fraction as Fr
from collections import defaultdict
def coef(N, b=1):
    modes = range(-N, N+1)
    # Q = (b/2) * sum over (ordered) a+b=c+d of u_a u_b ubar_c ubar_d, without pairings: q_k as function of sets
    # {G,F} coefficient of u^k*: enumerate pairs of quartets with one contraction
    target = {-1: 2, 2: 1, 1: -2, -2: -1}
    # quartic terms as dict: (tuple plus sorted, tuple minus sorted) -> coefficient in V4 (b/2 * r!^2/(alpha!beta!))
    from math import factorial
    def co(pl, mi):
        c = Fr(b, 2) * 4
        for s in (pl, mi):
            if s[0] == s[1]: c /= 2
        return c
    Q = {}
    for x in modes:
        for y in modes:
            if y < x: continue
            for z in modes:
                w = x + y - z
                if w < z or abs(w) > N: continue
                if {x, y} & {z, w}: continue
                Q[((x, y), (z, w))] = co((x, y), (z, w))
    F = {k: v / sum(s * s for s in k[0]) if False else v / (sum(s*s for s in k[0]) - sum(s*s for s in k[1])) for k, v in Q.items()}
    # {V4 - Q/2, F}/... with F = i F':  {G, i F'} = sum_n (d_u G d_ubar F' - d_ubar G d_u F')
    tp = (-1, -1, 2); tm = (-2, 1, 1)
    tot = Fr(0)
    from collections import Counter
    G = dict((k, v / 2) for k, v in Q.items())
    # quadratic form -(b/2) sum I_n^2 contributes only terms with two equal factors I_n ... include it as well
    for n in modes: G[((n, n), (n, n))] = -Fr(b, 2)
    for (p1, m1), g in G.items():
        for (p2, m2), f in F.items():
            for n in set(p1) & set(m2):
                P = sorted(list(p1) + list(p2)); M = sorted(list(m1) + list(m2)); P.remove(n); M.remove(n)
                # allow common factors I (none here for the target monomial with m=0)
                if tuple(P) == tp and tuple(M) == tm: tot += g * f * p1.count(n) * m2.count(n)
            for n in set(m1) & set(p2):
                P = sorted(list(p1) + list(p2)); M = sorted(list(m1) + list(m2)); P.remove(n); M.remove(n)
                if tuple(P) == tp and tuple(M) == tm: tot -= g * f * m1.count(n) * p2.count(n)
    return tot
for N in range(2, 9): print(N, coef(N))
