# Exact test (Gaussian rationals, no floating point) for Benjamin-Ono: E(u)=|L_u^m Pi u|^2, L_u=D-T_u.
#  1. (P1): dE(u)[H u_xx-(u^2)_x]=0 and control: dE(u)[wrong sign / generic direction] != 0
#  2. Lax pair d/dt L_u=[B_u,L_u] with B_u=i(T_{|D|u}-T_u^2), B_u 1=-i L_u^2 1  (proof of (P1) without the Birkhoff map)
#  3. commutator formula: dE(u)[dG]=-2 Im<L^{m+1}Pi G,L^m Pi u> - i sum_{i=0}^{2m+1} <L^i [T_u,T_G] L^{2m+1-i}1,1>
#  4. the formulas used in the text for (P2): d(L_u^m Pi u)[v]=L_u^m Pi v - sum_{i+j=m-1} L_u^i T_v w_j
from fractions import Fraction as Fr
import random, sys, time

class C:                                   # Gaussian rational
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o): return C(s.a+o.a, s.b+o.b)
    def __sub__(s, o): return C(s.a-o.a, s.b-o.b)
    def __mul__(s, o):
        if isinstance(o, C): return C(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
        return C(s.a*o, s.b*o)
    def conj(s): return C(s.a, -s.b)
    def zero(s): return s.a == 0 and s.b == 0
    def __repr__(s): return '%s%+si' % (s.a, s.b)
I = C(0, 1)
def clean(p): return {k: x for k, x in p.items() if not x.zero()}
def add(p, q, c=1):
    r = dict(p)
    for k, x in q.items(): r[k] = r.get(k, C(0))+x*c
    return clean(r)
def scal(p, c): return clean({k: x*c for k, x in p.items()})
def mul(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            z = x*y; k = a+b
            if k in r: r[k] = r[k]+z
            else: r[k] = z
    return clean(r)
Pi = lambda p: {k: x for k, x in p.items() if k >= 0}
D = lambda p: {k: x*k for k, x in p.items() if k}
absD = lambda p: {k: x*abs(k) for k, x in p.items() if k}
dx = lambda p: {k: x*C(0, k) for k, x in p.items() if k}
H = lambda p: {k: x*C(0, -1 if k > 0 else 1) for k, x in p.items() if k}
T = lambda a, h: Pi(mul(a, h))
def ip(p, q):                              # <p,q> = mean of p*conj(q)
    s = C(0)
    for k, x in p.items():
        if k in q: s = s+x*q[k].conj()
    return s
L = lambda u, h: add(D(h), T(u, h), -1)
def Lp(u, h, n):
    for _ in range(n): h = L(u, h)
    return h
def rnd(N, rng, mean0=True):
    p = {}
    for n in range(1, N+1):
        z = C(Fr(rng.randint(-5, 5), rng.randint(1, 4)), Fr(rng.randint(-5, 5), rng.randint(1, 4)))
        p[n] = z; p[-n] = z.conj()
    if not mean0: p[0] = C(Fr(rng.randint(-5, 5), 3))
    return clean(p)
one = {0: C(1)}

def dE(u, v, m):                           # 2 Re < L^m Pi v - sum_{i+j=m-1} L^i T_v w_j , w_m >
    w = [Pi(u)]
    for _ in range(m): w.append(L(u, w[-1]))
    dw = Lp(u, Pi(v), m)
    for i in range(m): dw = add(dw, Lp(u, T(v, w[m-1-i]), i), -1)
    # independent: recursion dw_{j+1} = L dw_j - T_v w_j
    r = Pi(v)
    for j in range(m): r = add(L(u, r), T(v, w[j]), -1)
    assert clean(add(dw, r, -1)) == {}
    return ip(dw, w[m]).a*2, w

rng = random.Random(20261231)
for m, N, reps in [(0, 4, 3), (1, 4, 3), (2, 4, 3), (3, 4, 4), (4, 4, 3), (5, 3, 2), (6, 3, 1)]:
    t0 = time.time(); ok1 = ok2 = ok3 = okE = True; ctrl = []
    for _ in range(reps):
        u = rnd(N, rng)
        flow = add(H(dx(dx(u))), dx(mul(u, u)), -1)          # u_t = H u_xx - (u^2)_x
        wrong = add(H(dx(dx(u))), dx(mul(u, u)), 1)
        e, w = dE(u, flow, m); ok1 &= (e == 0)
        ctrl.append((dE(u, wrong, m)[0] != 0, dE(u, rnd(N, rng), m)[0] != 0))
        okE &= (ip(w[m], w[m]).a == ip(Lp(u, one, 2*m+2), one).a) and clean(add(Lp(u, one, 1), Pi(u))) == {}
        # Lax pair on random h in the Hardy space
        B = lambda h: scal(add(T(absD(u), h), T(u, T(u, h)), -1), I)
        h = Pi(rnd(5, rng, False)); h2 = Pi(rnd(5, rng, False))
        lhs = scal(T(flow, h), -1); rhs = add(B(L(u, h)), L(u, B(h)), -1)
        ok2 &= clean(add(lhs, rhs, -1)) == {} and clean(add(B(one), scal(Lp(u, one, 2), I))) == {} and (ip(B(h), h2)+ip(h, B(h2))).zero()
        # commutator formula, G real
        G = rnd(3, rng, False); v = dx(G)
        lhs = dE(u, v, m)[0]
        lead = ip(Lp(u, Pi(G), m+1), w[m]).b*(-2)
        s = C(0)
        for i in range(2*m+2):
            k = Lp(u, one, 2*m+1-i)
            com = add(T(u, T(G, k)), T(G, T(u, k)), -1)
            s = s+ip(Lp(u, com, i), one)
        s = s*C(0, -1)
        ok3 &= (s.b == 0 and lhs == lead+s.a)
    print('m=%d N=%d reps=%d: (P1) dE along BO = 0 exactly: %s; controls (wrong sign, generic direction) nonzero: %s; E=<L^{2m+2}1,1>, L1=-Pi u: %s; Lax pair, B1=-iL^2 1, B skew: %s; commutator formula for dE[dG]: %s  [%.1fs]'
          % (m, N, reps, ok1, ctrl, okE, ok2, ok3, time.time()-t0), flush=True)
