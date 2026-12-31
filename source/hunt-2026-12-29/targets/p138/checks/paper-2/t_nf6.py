# Degree-6 part after Step 0 of Prop. 3.5 for the cubic equation (exact rationals), f(y)=y:
# is V_1|P~'|, V_2|P~'| bounded uniformly in N?  Do the integrable coefficients decay like 1/d_ij?
from fractions import Fraction as F
from collections import defaultdict, Counter
from math import factorial
import sys
sys.path.insert(0, '.')
br = lambda n: max(1, abs(n))
def Vl(lam, l):
    c = Counter(lam)
    sp = sorted([n for n in set(n for n, s in lam) if c[(n, 1)] == 1 and c[(n, -1)] == 1], key=lambda n: -br(n))
    if not sp: return F(1)
    ex = set(sp[:l]); v = max([1]+[br(n) for n, s in lam if n not in ex])
    return max(F(1), F(br(sp[0]), v))
def norder(lam):
    r = factorial(len(lam))
    for c in Counter(lam).values(): r //= factorial(c)
    return r
for N in (4, 8, 12, 16):
    R = range(-N, N+1)
    # P_red = 1/2 [ -sum I_n^2 + sum' u_a u_b ubar_c ubar_d ] ; dictionary: monomial (sorted tuple of letters) -> coefficient
    P4 = defaultdict(F)
    for a in R:
        for b in R:
            for c in R:
                d = a+b-c
                if abs(d) > N or {a, b} == {c, d}: continue
                P4[tuple(sorted([(a, 1), (b, 1), (c, -1), (d, -1)]))] += F(1, 2)
    Pint = {tuple(sorted([(n, 1), (n, 1), (n, -1), (n, -1)])): F(-1, 2) for n in R}
    # D(lambda) = sum n^2 k_n, k = #- - #+ ;  F = P/(i D) = -i P/D : store Im part: F = -i*FF
    FF = {lam: c/sum(-s*n*n for n, s in lam) for lam, c in P4.items()}
    G = dict(Pint)
    for lam, c in P4.items(): G[lam] = G.get(lam, F(0))+c/2
    # {G,F} = -i sum_n (d_{u_n}G d_{ubar_n}F - d_{ubar_n}G d_{u_n}F), F=-i FF  => {G,F} = - sum_n(...)(G,FF)
    byletter = defaultdict(list)
    for lam, c in G.items():
        for x, mult in Counter(lam).items():
            l2 = list(lam); l2.remove(x); byletter[x].append((tuple(l2), c*mult))
    D6 = defaultdict(F)
    for lam, c in FF.items():
        for x, mult in Counter(lam).items():
            l2 = list(lam); l2.remove(x)
            n, s = x                       # letter (n,s) of F, conjugate letter (n,-s) of G
            sg = -1 if s == -1 else 1      # d_{ubar}F with d_u G: sign +, overall minus
            for l3, c3 in byletter[(n, -s)]:
                D6[tuple(sorted(l3+tuple(l2)))] += sg*c*mult*c3
    m0 = m1 = m2 = F(0); arg = None; reson = 0
    for lam, c in D6.items():
        if c == 0: continue
        t = abs(c)/norder(lam)
        m0 = max(m0, t); m1 = max(m1, t*Vl(lam, 1))
        z = t*Vl(lam, 2)
        if z > m2: m2, arg = z, lam
        k = Counter()
        for n, s in lam: k[n] -= s
        if any(k.values()) and sum(n*n*v for n, v in k.items()) == 0: reson += 1
    # integrable part: h6 = sum c_{ijl} I_i I_j I_l ; second derivatives at I = delta-type data: coefficient of I_i I_j I_l times d_ij
    dm = F(0)
    for lam, c in D6.items():
        k = Counter()
        for n, s in lam: k[n] -= s
        if any(k.values()) or c == 0: continue
        modes = [n for n, s in lam if s == 1]
        for x in range(3):
            i, j = [modes[y] for y in range(3) if y != x]; l = modes[x]
            dij = 1 if i == j else max(br(i), br(j))
            dm = max(dm, abs(c)*dij/br(l))
    print("N=%2d: monomials %6d, max|P~|=%.4f, max V1|P~|=%.4f, max V2|P~|=%.4f (at %s), nonintegrable resonant terms: %d, max |c_ijl| d_ij/<l> = %.3f"
          % (N, len(D6), m0, m1, m2, arg, reson, dm), flush=True)
