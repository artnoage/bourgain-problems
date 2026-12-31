#!/usr/bin/env python3
"""First agent, Part 5: independent exact check of Proposition 26.1(i) and of the formula for h_2 in Lemma 28.1(ii).
Two methods, both with labelled legs and rational arithmetic, lambda = 1, F = 0:
 (T) trees: solve i v' = omega v + eta*sum v_a v_b conj(v_c) by A_l(I) = sum A_a A_b A_c / (E_I - omega_l);
     the secular coefficient at the order eta^3 is d h_2 / d conj(v_n).
 (B) brackets: h_2 = 1/3 {{H_4,chi},chi} + 1/6 {{h_0,chi},chi} with symmetric coefficient tensors.
Both are compared with the closed formula of Proposition 26.1(i)."""
from fractions import Fraction as Fr
from itertools import permutations, product
from functools import lru_cache
import random

def make(G):
    g11, g12, g22 = G
    om = lambda n: g11*n[0]*n[0] + 2*g12*n[0]*n[1] + g22*n[1]*n[1]
    add = lambda *v: (sum(x[0] for x in v), sum(x[1] for x in v))
    neg = lambda v: (-v[0], -v[1])

    # ---------- trees ----------
    def tree(ns, ms):
        """labelled legs ns (4), ms (4); the last m is the output leg."""
        legs_n = list(range(4)); legs_m = list(range(3))
        @lru_cache(None)
        def A(In, Im):               # field v_l built from the legs In (sign +) and Im (sign -), #In = #Im+1
            l = add(*[ns[i] for i in In], *[neg(ms[j]) for j in Im])
            if len(In) == 1: return Fr(1)
            E = sum(om(ns[i]) for i in In) - sum(om(ms[j]) for j in Im)
            return S(In, Im)/(E - om(l))
        @lru_cache(None)
        def Abar(In, Im):            # conj(v_l), #Im = #In+1
            l = add(*[ms[j] for j in Im], *[neg(ns[i]) for i in In])
            if len(Im) == 1: return Fr(1)
            E = sum(om(ms[j]) for j in Im) - sum(om(ns[i]) for i in In)
            return Sbar(In, Im)/(E - om(l))
        def splits(I):
            for t in product(range(3), repeat=len(I)):
                yield [tuple(x for x, k in zip(I, t) if k == j) for j in range(3)]
        def S(In, Im):               # sum v_a v_b conj(v_c)
            s = Fr(0)
            for a in splits(In):
                for b in splits(Im):
                    if len(a[0]) == len(b[0])+1 and len(a[1]) == len(b[1])+1 and len(b[2]) == len(a[2])+1:
                        s += A(a[0], b[0])*A(a[1], b[1])*Abar(a[2], b[2])
            return s
        def Sbar(In, Im):            # sum conj(v_a) conj(v_b) v_c
            s = Fr(0)
            for b in splits(Im):
                for a in splits(In):
                    if len(b[0]) == len(a[0])+1 and len(b[1]) == len(a[1])+1 and len(a[2]) == len(b[2])+1:
                        s += Abar(a[0], b[0])*Abar(a[1], b[1])*A(a[2], b[2])
            return s
        return S(tuple(legs_n), tuple(legs_m))      # = d^8 h_2 (full polarization)

    # ---------- brackets ----------
    Om = lambda ns, ms: sum(map(om, ns)) - sum(map(om, ms))
    triv = lambda ns, ms: sorted(ns) == sorted(ms)
    H4 = lambda ns, ms: Fr(1, 2)
    h0 = lambda ns, ms: Fr(1, 2) if triv(ns, ms) else Fr(0)
    def chi(ns, ms):                                 # chi_2 = i * (this)
        return Fr(0) if triv(ns, ms) else Fr(1, 2)/Om(ns, ms)
    def bracket(A, j):
        """symmetric tensor of {A, chi_2}, A of degree 2j; {A, i c} = sum(d_v A d_vbar c - d_vbar A d_v c)."""
        @lru_cache(None)
        def R(ns, ms):
            J = j+1; tot = Fr(0); cnt = 0
            for p in set(permutations(ns)):
                for q in set(permutations(ms)):
                    cnt += 1
                    # chi takes n = p[0],p[1], m = q[0], and l as an m;  A takes l and the rest
                    l = add(p[0], p[1], neg(q[0]))
                    c = chi((p[0], p[1]), (q[0], l))
                    if c: tot += c*A(tuple(sorted((l,)+p[2:])), tuple(sorted(q[1:])))
                    # chi takes m = q[0],q[1], n = p[0], and l as an n;  A takes l as an m
                    l = add(q[0], q[1], neg(p[0]))
                    c = chi((p[0], l), (q[0], q[1]))
                    if c: tot -= c*A(tuple(sorted(p[1:])), tuple(sorted((l,)+q[2:])))
            return 2*j*tot/cnt
        return R
    A6 = bracket(H4, 2); B6 = bracket(h0, 2)
    A8 = bracket(A6, 3); B8 = bracket(B6, 3)
    # check of {Lambda, chi_2} = h_0 - H_4 in this convention: {Lambda, i c} -> -(Omega) c
    return tree, A6, (lambda ns, ms: A8(ns, ms)/3 + B8(ns, ms)/6), om

def formula(G):
    a, b, c = G
    return 8*(a*c-b*b)**2*(a*c+b*b)/(a*b*b*c*(a*a-4*b*b)*(b*b-4*c*c))

if __name__ == "__main__":
    random.seed(5)
    ns = ((0, 0), (0, 2), (1, 1), (1, 1)); ms = ((0, 1), (0, 1), (1, 0), (1, 2))
    for trial in range(4):
        while True:
            a, c = Fr(random.randint(50, 200), random.randint(17, 60)), Fr(random.randint(50, 200), random.randint(17, 60))
            b = Fr(random.randint(-150, 150), random.randint(37, 97))
            if a*c - b*b > 0 and b != 0: break
        G = (a, b, c)
        tree, A6, H2, om = make(G)
        t = tree(ns, ms)/4                       # polarization = 2!*2!*coefficient
        br = 144*H2(tuple(sorted(ns)), tuple(sorted(ms)))
        f = formula(G)
        print(f"G=({a},{b},{c}): trees {float(t):.12g}  brackets {float(br):.12g}  formula {float(f):.12g}  equal: {t==f}, {br==f}", flush=True)
    # sextic coefficient for the resonance (26.6), by the same brackets: must be 0
    n6 = ((3, 1), (-1, 2), (-2, -3)); m6 = ((2, -1), (1, 3), (-3, -2))
    print("coefficient of (26.6) in {H_4,chi_2}:", A6(tuple(sorted(n6)), tuple(sorted(m6))))
    # Proposition 26.1(ii) needs sqrt 2; test the same code with a rational form on a resonance of the weaker type, S = diag(-6,2), g11 = 3 g22:
    G = (Fr(1), Fr(7, 5), Fr(3)); tree, A6, H2, om = make((Fr(1), Fr(7, 5), Fr(3)))
    n6 = ((0, -1), (0, 0), (0, 1)); m6 = ((-2, 0), (1, 0), (1, 0))
    ip = lambda p, q: p[0]*q[0]*G[0] + 3*p[1]*q[1] + G[1]*(p[0]*q[1]+p[1]*q[0])
    s = Fr(0)
    for k in range(3):
        v = [(n[0]-m6[k][0], n[1]-m6[k][1]) for n in n6]
        for i, j in ((0, 1), (0, 2), (1, 2)): s += 1/ip(v[i], v[j])
    print("weaker resonance, g12=7/5: coefficient in h_1 by brackets", 18*A6(tuple(sorted(n6)), tuple(sorted(m6)))/2, " by -sum 1/D:", -s)
