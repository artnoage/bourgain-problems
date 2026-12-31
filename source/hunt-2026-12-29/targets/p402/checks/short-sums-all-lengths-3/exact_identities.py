"""Exact (rational) tests for Sections 5 and 6.
A  (1.1) for P in the half-space, the group law, and (6.1): cosh d(v^{-1}o, g o') = (|Z_g-w|^2+eta_g^2)/(2 eta(w) eta_g),
   and cosh d(o, v g o') = cosh d(v^{-1} o, g o'), for random rational Moebius maps in dimension d = 2, 3, 4.
B  The jets: prod_l |y+v-w_l|^2/N_l is the truncation at degree 2n of exp(sum of the jets of the logarithms up to order 2n).
C  With v = p_l + i q_l omega the factor of w_l vanishes, and the factor of w0 is |a|^2-q_l^2+q0^2+2 i q_l <a,omega>, a = p_l-p0.
"""
from fractions import Fraction as Fr
import random, itertools
random.seed(5)
def rnd(m=9): return Fr(random.randint(-m, m), random.randint(1, m))
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def reflect_matrix(d):
    M = [[Fr(int(i == j)) for j in range(d)] for i in range(d)]
    for _ in range(random.randint(1, 4)):
        n = [rnd() for _ in range(d)]
        nn = dot(n, n)
        if nn == 0: continue
        R = [[Fr(int(i == j)) - 2*n[i]*n[j]/nn for j in range(d)] for i in range(d)]
        M = [[sum(M[i][k]*R[k][j] for k in range(d)) for j in range(d)] for i in range(d)]
    return M
def mv(M, x): return [dot(r, x) for r in M]
class G:
    """x -> p + lam O J(x-q) on R^d x (0,oo)"""
    def __init__(s, d): s.p, s.q, s.lam, s.O = [rnd() for _ in range(d)], [rnd() for _ in range(d)], Fr(random.randint(1, 9), 7), reflect_matrix(d)
    def __call__(s, P):
        Z, e = P
        u = [a-b for a, b in zip(Z, s.q)]
        n = dot(u, u)+e*e
        w = mv(s.O, u)
        return [a+s.lam*b/n for a, b in zip(s.p, w)], s.lam*e/n
    def inv(s, P):
        Z, e = P
        u = [a-b for a, b in zip(Z, s.p)]
        n = dot(u, u)+e*e
        OT = [list(c) for c in zip(*s.O)]
        w = mv(OT, u)
        return [a+s.lam*b/n for a, b in zip(s.q, w)], s.lam*e/n
def cosh(P, Q):
    u = [a-b for a, b in zip(P[0], Q[0])]
    return (dot(u, u)+P[1]**2+Q[1]**2)/(2*P[1]*Q[1])
na = 0
for d in (2, 3, 4):
    for _ in range(60):
        v, g = G(d), G(d)
        o, o1 = ([rnd() for _ in range(d)], Fr(random.randint(1, 9), 5)), ([rnd() for _ in range(d)], Fr(random.randint(1, 9), 5))
        go = g(o1); w = v.inv(o)
        assert v(w) == o
        u = [a-b for a, b in zip(o1[0], g.q)]
        assert go[1] == g.lam*o1[1]/(dot(u, u)+o1[1]**2)
        z = [a-b for a, b in zip(go[0], g.p)]
        assert dot(z, z)+go[1]**2 == g.lam**2/(dot(u, u)+o1[1]**2)
        assert cosh(o, v(go)) == cosh(w, go)
        t = [a-b for a, b in zip(go[0], w[0])]
        assert cosh(w, go) == (dot(t, t)+w[1]**2+go[1]**2)/(2*w[1]*go[1])
        na += 1
print("A:", na, "cases")

def mul(A, B, deg):
    R = {}
    for a, x in A.items():
        for b, y in B.items():
            c = tuple(i+j for i, j in zip(a, b))
            if sum(c) <= deg: R[c] = R.get(c, 0)+x*y
    return R
def add(A, B, t=1):
    R = dict(A)
    for b, y in B.items(): R[b] = R.get(b, 0)+t*y
    return R
def clean(A): return {k: x for k, x in A.items() if x != 0}
def logser(S, deg):
    """log(1+S), S without constant term"""
    R, Pw = {}, {tuple([0]*nv): Fr(1)}
    for j in range(1, deg+1):
        Pw = mul(Pw, S, deg); R = add(R, Pw, Fr((-1)**(j+1), j))
    return R
def expser(S, deg):
    R = {tuple([0]*nv): Fr(1)}; Pw = dict(R)
    for j in range(1, deg+1):
        Pw = {k: x/j for k, x in mul(Pw, S, deg).items()}; R = add(R, Pw)
    return R
nb = 0
for nv, n in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2)):
    for _ in range(3):
        A = {tuple([0]*nv): Fr(1)}; L = {}
        for l in range(n):
            p, q = [rnd() for _ in range(nv)], abs(rnd())
            N = dot(p, p)+q*q
            if N == 0: continue
            S = {}
            for i in range(nv):
                e = [0]*nv; e[i] = 1; S[tuple(e)] = -2*p[i]/N
                e[i] = 2; S[tuple(e)] = Fr(1)/N
            A = mul(A, add({tuple([0]*nv): Fr(1)}, S), 10**6)
            L = add(L, logser(S, 2*n))
        assert max(map(sum, A)) <= 2*n
        assert clean(expser(L, 2*n)) == clean(A)
        nb += 1
print("B:", nb, "cases")

nc = 0
for d in (2, 3, 4):
    for _ in range(100):
        M = reflect_matrix(d); om = [M[i][0] for i in range(d)]          # a rational unit vector
        p, p0, q, q0 = [rnd() for _ in range(d)], [rnd() for _ in range(d)], abs(rnd()), abs(rnd())
        def Q(v_re, v_im, pp, qq):                                       # <v-p,v-p>+q^2 for v = v_re + i v_im
            r = [a-b for a, b in zip(v_re, pp)]
            return dot(r, r)-dot(v_im, v_im)+qq*qq, 2*dot(r, v_im)
        vi = [q*x for x in om]
        assert Q(p, vi, p, q) == (0, 0)
        a = [x-y for x, y in zip(p, p0)]
        assert Q(p, vi, p0, q0) == (dot(a, a)-q*q+q0*q0, 2*q*dot(a, om))
        nc += 1
print("C:", nc, "cases")
