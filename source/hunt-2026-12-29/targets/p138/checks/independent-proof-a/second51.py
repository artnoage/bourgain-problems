# Check of the intermediate claims in my second derivation of Lemma 5.1 (one inner mode, exact arithmetic, order in z, y=zeta+z).
# a=u, b=ubar, relation ab = xi+J.  Elements: dict {(m,kappa): coeff} for J^m u^{(kappa)}.
from fractions import Fraction as F
from math import comb
from collections import defaultdict
def mul(p, q, xi):
    r = defaultdict(F)
    for (m, k), c in p.items():
        for (mm, kk), d in q.items():
            cc = (abs(k)+abs(kk)-abs(k+kk))//2
            for j in range(cc+1): r[(m+mm+j, k+kk)] += c*d*comb(cc, j)*xi**(cc-j)
    return {k: v for k, v in r.items() if v}
def add(p, q, s=1):
    r = defaultdict(F, p)
    for k, v in q.items(): r[k] += s*v
    return {k: v for k, v in r.items() if v}
A = {(0, 1): F(1)}; B = {(0, -1): F(1)}
def d_b(v):            # d/db with J=ab-xi ; v=(m,kappa)
    m, k = v; r = {}
    if m: r = mul({(m-1, k): F(m)}, A, XI)
    if k < 0: r = add(r, {(m, k+1): F(-k)})
    return r
def d_a(v):
    m, k = v; r = {}
    if m: r = mul({(m-1, k): F(m)}, B, XI)
    if k > 0: r = add(r, {(m, k-1): F(k)})
    return r
def ypow(s, ze): return [F(comb(s, j))*ze**(s-j) for j in range(s+1)]     # (zeta+z)^s as list in z
def maj(p, ze, E):      # E = e^{-2 tau}
    out = defaultdict(F)
    for (m, k), c in p.items():
        for j, x in enumerate(ypow(2*m+abs(k), ze)): out[j] += abs(c)*E**m*x
    return out
def leq(p, q): return all(p.get(j, 0) <= q.get(j, 0) for j in set(p) | set(q))
def dy(v, ze, E):       # d/dy of the majorant of the monomial v
    m, k = v; s = 2*m+abs(k)
    return defaultdict(F, {j: s*E**m*x for j, x in enumerate(ypow(s-1, ze))}) if s else defaultdict(F)
def pm(p, q):
    r = defaultdict(F)
    for i, x in p.items():
        for j, y in q.items(): r[i+j] += x*y
    return r
n1 = n2 = bad = 0
for ze, xi, E in ((F(1), F(1, 4), F(1, 4)), (F(3, 7), F(9, 196), F(1, 4)), (F(2), F(1, 3), F(1, 100)), (F(1), F(0), F(1, 9))):
    XI = xi
    for mm in range(0, 5):
        for kk in range(-5, 6):
            w = (mm, kk); R = {j: x/E for j, x in dy(w, ze, E).items()}
            for D in (d_a(w), d_b(w)):
                n1 += 1; bad += not leq(maj(D, ze, E), R)
            for m in range(0, 4):
                for k in range(-4, 5):
                    v = (m, k)
                    # {v,w} = m J^{m-1} u^k * i kappa' w + alpha J^m a^{alpha-1} b^beta (-i d_b w) + beta ... (+ i d_a w);  overall factor i
                    br = {}
                    if m: br = add(br, mul({(m-1, k): F(m*kk)}, {w: F(1)}, xi))
                    if k > 0: br = add(br, mul({(m, k-1): F(k)}, d_b(w), xi), -1)
                    if k < 0: br = add(br, mul({(m, k+1): F(-k)}, d_a(w), xi))
                    # direct formula of the text: i(m k'-m' k)J^{m+m'-1}u^k u^k' + J^{m+m'}{u^k,u^k'}
                    di = mul({(m+mm-1, k): F(m*kk-mm*k)}, {(0, kk): F(1)}, xi) if m*kk-mm*k else {}
                    if k*kk < 0:
                        c = min(abs(k), abs(kk)); s = -1 if k > 0 else 1
                        t = {(0, k+kk): F(s*abs(k*kk))}
                        for _ in range(c-1): t = mul(t, {(0, 0): xi, (1, 0): F(1)}, xi)
                        di = add(di, mul(t, {(m+mm, 0): F(1)}, xi))
                    assert br == di, (v, w, br, di)
                    rhs = {j: x/E for j, x in pm(dy(v, ze, E), dy(w, ze, E)).items()}
                    n2 += 1; bad += not leq(maj(br, ze, E), rhs)
print("derivation steps:", n1, " brackets:", n2, " failures:", bad, " (derivation formula = direct formula in all cases)")
