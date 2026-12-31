"""Exact polynomial algebra (Gaussian rationals): the resonant normal form up to the order eta^3 for
H = Lambda + eta H_4 + eta^2 F_6 + eta^3 F_8  (30.6, 28.1), on a finite set of modes.

(1) Lie series with chi_2, chi_3: the resonant part of the coefficient of eta^3 is
    [F_8 + {F_6,chi_2} + 1/3 {{H_4,chi_2},chi_2} + 1/6 {{h_0,chi_2},chi_2}]_res .
(2) 30.6: if the resonant part of F_6 depends only on the actions, then {W,F_6}+{E_6^b,Lambda}=0, and the
    derivative of W+eta E_4+eta^2(E_6+E_6^b)+eta^3 E_8 has the terms listed in the text:
    eta^3( {W,F_8}+{E_8,L}+{E_6+E_6^b,H_4}+{E_4,F_6} ) + eta^4( {E_6+E_6^b,F_6}+{E_8,H_4}+{E_4,F_8} ) + ...
    (E_6 is defined here from the non-resonant part of {E_4,H_4}; its resonant part is reported.)
"""
import itertools, random
from fractions import Fraction as Fr
from collections import defaultdict

class P(dict):
    """dict: (a,b) -> (re,im)"""
def padd(*ps):
    r = defaultdict(lambda: [Fr(0), Fr(0)])
    for c, p in ps:
        for k, (x, y) in p.items():
            v = r[k]; v[0] += c*x; v[1] += c*y
    return P({k: (v[0], v[1]) for k, v in r.items() if v[0] or v[1]})
def bracket(F, G):   # -i sum_l (F_{v_l} G_{vb_l} - F_{vb_l} G_{v_l})
    r = {}
    n = len(next(iter(F))[0]) if F else 0
    for (a, b), (x, y) in F.items():
        for (c, d), (u, w) in G.items():
            re, im = x*u-y*w, x*w+y*u
            re, im = im, -re                 # times -i
            s = [p+q for p, q in zip(a, c)]; t = [p+q for p, q in zip(b, d)]
            for l in range(n):
                f = a[l]*d[l] - b[l]*c[l]
                if f:
                    s[l] -= 1; t[l] -= 1
                    k = (tuple(s), tuple(t))
                    s[l] += 1; t[l] += 1
                    v = r.get(k)
                    if v is None: r[k] = [f*re, f*im]
                    else: v[0] += f*re; v[1] += f*im
    return P({k: (v[0], v[1]) for k, v in r.items() if v[0] or v[1]})

def main(modes, om, seed):
    rnd = random.Random(seed); n = len(modes)
    e = lambda c: tuple(sum(1 for i in c if i == j) for j in range(n))
    dim = len(modes[0])
    def mono(k):
        g = defaultdict(list)
        for c in itertools.combinations_with_replacement(range(n), k):
            g[tuple(sum(modes[i][a] for i in c) for a in range(dim))].append(c)
        return [(e(x), e(y)) for L in g.values() for x in L for y in L]
    Om = lambda k: sum(o*(p-q) for o, p, q in zip(om, k[0], k[1]))
    act = lambda k: k[0] == k[1]
    rr = lambda: Fr(rnd.randint(-5, 5), rnd.randint(1, 4))
    lam = Fr(-3, 2)
    H4 = defaultdict(lambda: [Fr(0), Fr(0)])
    for i, j, k, l in itertools.product(range(n), repeat=4):
        if all(modes[i][a]+modes[j][a] == modes[k][a]+modes[l][a] for a in range(dim)):
            H4[(e((i, j)), e((k, l)))][0] += lam/2
    H4 = P({k: tuple(v) for k, v in H4.items()})
    Lam = P({(e((i,)), e((i,))): (om[i], Fr(0)) for i in range(n)})
    def rand_real(k, keep, frac=1.0):
        F = {}
        for a, b in mono(k):
            if (a, b) in F or not keep((a, b)) or rnd.random() > frac: continue
            if a == b: F[(a, b)] = (rr(), Fr(0))
            else:
                x, y = rr(), rr(); F[(a, b)] = (x, y); F[(b, a)] = (x, -y)
        return P({k: v for k, v in F.items() if v != (0, 0)})
    F6any = rand_real(3, lambda k: True)
    F6 = P({k: v for k, v in F6any.items() if Om(k) != 0 or act(k)})     # class P_*
    F8 = rand_real(4, lambda k: True, 0.5)
    res = lambda p: P({k: v for k, v in p.items() if Om(k) == 0})
    non = lambda p: P({k: v for k, v in p.items() if Om(k) != 0})
    def solve(p):      # chi with {Lam,chi} = -p  for non-resonant p;  {v,Lam} = -i Om v, {Lam,v} = i Om v
        return P({k: (-v[1]/Om(k), v[0]/Om(k)) for k, v in p.items()})   # chi = i p/Om
    h0 = res(H4); assert all(act(k) for k in h0)
    chi2 = solve(non(H4))
    assert padd((1, bracket(Lam, chi2)), (-1, h0), (1, H4)) == {}
    ok = True
    for F, name in ((F6any, "general F_6"), (F6, "F_6 in P_*")):
        # order eta^2 and eta^3 after exp(ad chi_2)
        A1 = bracket(H4, chi2); L1 = bracket(Lam, chi2); L2 = bracket(L1, chi2)
        G2 = padd((1, F), (1, A1), (Fr(1, 2), L2))
        G3 = padd((1, F8), (1, bracket(F, chi2)), (Fr(1, 2), bracket(A1, chi2)), (Fr(1, 6), bracket(L2, chi2)))
        h1 = res(G2); chi3 = solve(non(G2))
        G3b = padd((1, G3), (1, bracket(h0, chi3)))
        h2 = res(G3b)
        f1 = res(padd((1, F), (Fr(1, 2), A1)))
        f2 = res(padd((1, F8), (1, bracket(F, chi2)), (Fr(1, 3), bracket(A1, chi2)), (Fr(1, 6), bracket(bracket(h0, chi2), chi2))))
        o = h1 == f1 and h2 == f2; ok &= o
        extra = res(bracket(F, chi2))
        print(f"  {name}: formulas for h_1 and h_2 exact: {o}; h_2 has {len(h2)} monomials, [{{F_6,chi_2}}]_res has {len(extra)} "
              f"({sum(not act(k) for k in extra)} of them depend on the phases)")
    # (2)
    w = [rr() for _ in range(n)]
    g = lambda k: sum(x*(p-q) for x, p, q in zip(w, k[0], k[1]))
    W = P({(e((i,)), e((i,))): (w[i], Fr(0)) for i in range(n) if w[i]})
    E4 = P({k: (v[0]*g(k)/Om(k), v[1]*g(k)/Om(k)) for k, v in H4.items() if Om(k) and g(k)})
    o1 = padd((1, bracket(W, H4)), (1, bracket(E4, Lam))) == {}
    B = bracket(E4, H4)
    # {E6,Lam} = -(non-resonant part of B);  {v,Lam} = -i Om v  -> E6 = -i B/Om ... coefficient: c(-i Om) = -b -> c = b/(i Om) = -i b/Om
    E6 = P({k: (v[1]/Om(k), -v[0]/Om(k)) for k, v in B.items() if Om(k)})
    real = all(E6.get((b, a)) == (x, -y) for (a, b), (x, y) in E6.items())
    E6b = P({k: (v[0]*g(k)/Om(k), v[1]*g(k)/Om(k)) for k, v in F6.items() if Om(k) and g(k)})
    o2 = padd((1, bracket(W, F6)), (1, bracket(E6b, Lam))) == {}
    N8 = [k for k in F8 if Om(k) and g(k) and rnd.random() < .7]
    N8 = {k for k in N8 if (k[1], k[0]) in N8 or act(k)}
    E8 = P({k: (F8[k][0]*g(k)/Om(k), F8[k][1]*g(k)/Om(k)) for k in N8})
    # derivative along H, order by order
    E = {0: W, 1: E4, 2: padd((1, E6), (1, E6b)), 3: E8}; H = {0: Lam, 1: H4, 2: F6, 3: F8}
    order = lambda m: padd(*[(1, bracket(E[i], H[m-i])) for i in E if m-i in H and E[i]])
    resB = res(B)
    o3 = order(0) == {} and order(1) == {} and padd((1, order(2)), (-1, resB)) == {}
    last = padd((1, bracket(W, F8)), (1, bracket(E8, Lam)))
    rhs = P({k: (-F8[k][1]*g(k), F8[k][0]*g(k)) for k in F8 if k not in N8 and g(k)})
    o4 = padd((1, last), (-1, rhs)) == {}
    ok &= o1 and o2 and o3 and o4 and real
    print(f"  modified energy: first formula (20.7) {o1}; E_6 real {real}; {{W,F_6}}+{{E_6^b,Lam}}=0 {o2}; orders 1, eta vanish and order eta^2 is only "
          f"the resonant part of {{E_4,H_4}} on this finite set ({len(resB)} monomials, from missing inner indices) {o3}; (29.8) {o4}")
    return ok

if __name__ == "__main__":
    print("d=1, modes -2..2, G=1")
    a = main([(i,) for i in range(-2, 3)], [Fr(i*i) for i in range(-2, 3)], 5)
    print("d=2, modes (0,0),(1,0),(0,1),(1,1),(0,2),(1,2), generic G")
    A = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2)]
    b = main(A, [Fr(7, 3)*x*x + Fr(2, 5)*x*y + Fr(11, 7)*y*y for x, y in A], 6)
    print("ALL TESTS PASSED" if a and b else "FAILED")
