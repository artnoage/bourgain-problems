"""
Sharper test of the chain in 2.2. All words (no truncation), s = 3^{1/2} theta' <= 1, theta' plays the role of e*theta:
   (i)   L4 := E_{eps,omega} sum_chi |f_chi|^4                         (exact integer polynomial in theta'/2)
   (ii)  Q  := E_omega sum_chi rho_omega(chi)^2, rho = sum_S s^{2|S|} |c_S(chi)|^2   (exact rational polynomial, computed below)
   (iii) B1 := exp( F_A(s^2) + s^4 |A| / 4 )
   (iv)  B2 := exp( (3/2) F_A(2 theta'^2) + (3/8) theta'^4 |A| )       (second derivation)
Claims: L4 <= Q <= B1  (text),  L4 <= B2 <= B1 (audit).
For Q: |c_S(chi)|^2 = sum over sign patterns sigma, sigma' on S with <sigma>=<sigma'>=chi of 4^{-|S|} omega^{sigma-sigma'};
hence rho_omega(chi) = sum_{S} (s^2/4)^{|S|} sum_{sigma,sigma'} omega^{sigma-sigma'}, and E rho^2 is the sum over pairs of
such terms with opposite exponent vectors.
"""
import itertools, random
from collections import defaultdict
from mpmath import mp, mpf, exp, log, cos, pi, sqrt
mp.dps = 40
from test21_exact import lhs_poly, F, rnd, has_zero  # noqa (runs its tests at import; harmless)

def Q_poly(A, mods):
    """polynomial in u = s^2/4 with integer coefficients: E_omega sum_chi rho_omega(chi)^2"""
    N = len(A)
    rho = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))  # chi -> exponent vector -> degree -> int
    for r in range(N + 1):
        for S in itertools.combinations(range(N), r):
            by = defaultdict(list)
            for sg in itertools.product((-1, 1), repeat=r):
                chi = []
                for i, m in enumerate(mods):
                    v = sum(c * A[a][i] for c, a in zip(sg, S))
                    chi.append(v % m if m else v)
                by[tuple(chi)].append(sg)
            for chi, lst in by.items():
                for s1 in lst:
                    for s2 in lst:
                        e = [0] * N
                        for c1, c2, a in zip(s1, s2, S):
                            e[a] = c1 - c2
                        rho[chi][tuple(e)][r] += 1
    tot = defaultdict(int)
    for chi, d in rho.items():
        for e, p in d.items():
            q = d.get(tuple(-x for x in e))
            if q:
                for d1, v1 in p.items():
                    for d2, v2 in q.items():
                        tot[d1 + d2] += v1 * v2
    return tot

random.seed(7)
sets = [("F2^2 all", [(0,1),(1,0),(1,1)], (2,2)),
        ("F2^3 all", [t for t in itertools.product((0,1),repeat=3) if any(t)], (2,2,2)),
        ("F3 all", [(1,),(2,)], (3,)),
        ("F3^2: 5", [(0,1),(0,2),(1,0),(1,1),(2,1)], (3,3)),
        ("Z4 all", [(1,),(2,),(3,)], (4,)),
        ("Z6 all", [(i,) for i in range(1,6)], (6,)),
        ("Z7 all", [(i,) for i in range(1,7)], (7,)),
        ("Z5 all", [(i,) for i in range(1,5)], (5,)),
        ("Z 1..6", [(i,) for i in range(1,7)], (0,)),
        ("Z +-", [(-3,),(-2,),(-1,),(1,),(2,),(3,)], (0,)),
        ("Z2xZ4 6", [(1,0),(0,1),(1,1),(0,2),(1,2),(0,3)], (2,4)),
        ("order2 one", [(1,)], (2,)), ("order3 one", [(1,)], (3,)), ("Z one", [(1,)], (0,)),
        ("F2^5 basis", [tuple(int(i==j) for i in range(5)) for j in range(5)], (2,)*5)]
for mods, N in [((2,2,2,2),6), ((3,3),6), ((4,2),6), ((12,),6), ((0,),6), ((2,0),5), ((9,),6), ((8,),6)]:
    for rep in range(3):
        sets.append((f"rnd {mods} {N}", rnd(mods, N), mods))

mx = defaultdict(lambda: (mpf(-1), None))
def upd(key, val, info):
    if val > mx[key][0]: mx[key] = (val, info)
bad = 0; n = 0
for name, A, mods in sets:
    N = len(A)
    pL = lhs_poly(A, mods, -1)
    pQ = Q_poly(A, mods)
    for ths in ("0.02", "0.1", "0.2", "0.3", "0.4", "0.5", "0.577"):
        th = mpf(ths); s2 = 3 * th**2
        L4 = sum(mpf(c) * (th/2)**d for d, c in pL.items())
        Q = sum(mpf(c) * (s2/4)**d for d, c in pQ.items())
        B1 = exp(F(A, mods, s2, M=256) + s2**2 * N / 4)
        B2 = exp(mpf(3)/2 * F(A, mods, 2*th**2, M=256) + mpf(3)/8 * th**4 * N)
        n += 1
        ok = L4 <= Q*(1+mpf(10)**-35) and Q <= B1*(1+mpf(10)**-35) and L4 <= B2*(1+mpf(10)**-35) and B2 <= B1*(1+mpf(10)**-35)
        if not ok:
            bad += 1; print("VIOLATION", name, A, ths, L4, Q, B1, B2)
        upd("log L4/log Q", log(L4)/log(Q), (name, ths))
        upd("log Q/log B1", log(Q)/log(B1), (name, ths))
        upd("log L4/log B1", log(L4)/log(B1), (name, ths))
        upd("log L4/log B2", log(L4)/log(B2), (name, ths))
        upd("log B2/log B1", log(B2)/log(B1), (name, ths))
print("checks", n, "violations", bad)
for k, v in mx.items():
    print("max", k, "=", mp.nstr(v[0], 8), v[1])
