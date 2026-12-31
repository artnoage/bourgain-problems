# Exact test of Proposition 2.5 with an own algebra of differential polynomials (integer coefficients, no floating point).
# A monomial prod_i d^{a_i}u is the sorted tuple (a_1,...,a_d); a polynomial is a dict monomial -> int.
import sys, time
from collections import defaultdict
from math import comb

def add(p, q, c=1):
    r = defaultdict(int, p)
    for k, x in q.items(): r[k] += c*x
    return {k: x for k, x in r.items() if x}
def mul(p, q):
    r = defaultdict(int)
    for a, x in p.items():
        for b, y in q.items(): r[tuple(sorted(a+b))] += x*y
    return {k: x for k, x in r.items() if x}
def d(p):
    r = defaultdict(int)
    for a, x in p.items():
        for i in range(len(a)):
            r[tuple(sorted(a[:i]+(a[i]+1,)+a[i+1:]))] += x
    return {k: x for k, x in r.items() if x}
def dn(p, n):
    for _ in range(n): p = d(p)
    return p
def scal(p, c): return {k: c*x for k, x in p.items() if c*x}
def euler(p):                       # variational derivative sum (-d)^k dp/du_k ; zero <=> p is a total derivative (no constants here)
    K = max((max(a) for a in p), default=0)
    parts = [defaultdict(int) for _ in range(K+1)]
    for a, x in p.items():
        for i in range(len(a)): parts[a[i]][a[:i]+a[i+1:]] += x
    r = {}
    for k in range(K, -1, -1):      # Horner: r = E_k - d(r)
        r = add({m: x for m, x in parts[k].items() if x}, d(r), -1)
    return r
def deriv_along(p, flow_derivs):    # sum_k dp/du_k * d^k(flow)
    r = defaultdict(int)
    for a, x in p.items():
        for i in range(len(a)):
            rest = a[:i]+a[i+1:]
            for b, y in flow_derivs[a[i]].items(): r[tuple(sorted(rest+b))] += x*y
    return {k: x for k, x in r.items() if x}

# ---- (2.2): polynomial identity in the jets of v; v_t is a second independent function (letters 'v',k and 't',k)
def check22():
    def A(p, q, c=1):
        r = defaultdict(int, p)
        for k, x in q.items(): r[k] += c*x
        return {k: x for k, x in r.items() if x}
    def M(p, q, s=0):
        r = defaultdict(int)
        for (e, a), x in p.items():
            for (f, b), y in q.items(): r[(e+f+s, tuple(sorted(a+b)))] += x*y
        return {k: x for k, x in r.items() if x}
    def Dx(p):
        r = defaultdict(int)
        for (e, a), x in p.items():
            for i in range(len(a)): r[(e, tuple(sorted(a[:i]+((a[i][0], a[i][1]+1),)+a[i+1:])))] += x
        return {k: x for k, x in r.items() if x}
    def Dt(p):                      # only applied to polynomials in v
        r = defaultdict(int)
        for (e, a), x in p.items():
            for i in range(len(a)): r[(e, tuple(sorted(a[:i]+(('t', a[i][1]),)+a[i+1:])))] += x
        return {k: x for k, x in r.items() if x}
    S = lambda p, s, c: {(e+s, a): c*x for (e, a), x in p.items()}
    v = {(0, (('v', 0),)): 1}; vt = {(0, (('t', 0),)): 1}
    u = A(A(v, S(Dx(v), 1, 1)), S(M(v, v), 2, 1))
    lhs = A(A(Dt(u), Dx(Dx(Dx(u)))), S(M(u, Dx(u)), 0, 6), -1)
    W = A(A(A(vt, Dx(Dx(Dx(v)))), S(M(v, Dx(v)), 0, 6), -1), S(M(M(v, v), Dx(v)), 2, 6), -1)
    rhs = A(A(W, S(Dx(W), 1, 1)), S(M(v, W), 2, 2))
    return A(lhs, rhs, -1) == {}
print('(2.2) is a polynomial identity in eta and the jets:', check22())

mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
U = {(0,): 1}
v = [U, scal(d(U), -1)]
for j in range(2, 2*mmax+3):
    r = scal(d(v[j-1]), -1)
    for i in range(j-1): r = add(r, mul(v[i], v[j-2-i]), -1)
    v.append(r)
for j, p in enumerate(v):
    assert all(2*len(a)+sum(a) == j+2 for a in p), 'weight'
    assert {a: x for a, x in p.items() if len(a) == 1} == {(j,): (-1)**j}, 'linear part'
print('v_j homogeneous of weight j+2 with linear part (-1)^j d^j u: True for j <=', 2*mmax+2)

def reduce_ibp(p, m):
    """Integrate by parts as in the text until all orders are <= m-1; returns the reduced density, same integral."""
    out = defaultdict(int); stack = dict(p)
    while stack:
        a, x = stack.popitem()
        if a[-1] <= m-1: out[a] += x; continue
        q = a[-1]-m; rest = a[:-1]
        assert sum(rest) <= m-2-q, 'orders of the other factors'
        # int d^{m+q}u * rest = (-1)^{q+1} int d^{m-1}u * d^{q+1}(rest)
        for b, y in dn({rest: 1}, q+1).items():
            assert max(b) <= m-1
            out[tuple(sorted(b+(m-1,)))] += (-1)**(q+1)*x*y
    return {k: x for k, x in out.items() if x}

flow = add({(3,): -1}, {(0, 1): 6})                                    # -u_xxx + 6 u u_x
fd = [flow]
for k in range(2*mmax+3): fd.append(d(fd[-1]))
for m in range(1, mmax+1):
    t0 = time.time()
    dens = scal(v[2*m+2], (-1)**(m+1))
    # int v = int u - eta^2 int v^2
    s = {}
    for i in range(2*m+1): s = add(s, mul(v[i], v[2*m-i]))
    ok_int = euler(add(v[2*m+2], s)) == {}
    quad = {a: x for a, x in scal(s, (-1)**m).items() if len(a) == 2}
    ok_quad = euler(add(quad, {(m, m): 1}, -1)) == {}
    Q = {a: x for a, x in scal(s, (-1)**m).items() if len(a) >= 3}
    tot = max((sum(a) for a in Q), default=0)
    ok_tot = all(sum(a) == 2*m+4-2*len(a) <= 2*m-2 for a in Q)
    if m >= 2:
        Qr = reduce_ibp(Q, m)
        ok_red = all(max(a) <= m-1 and sum(a) <= 2*m-2 and len(a) >= 3 for a in Qr) and euler(add(Q, Qr, -1)) == {}
        E = add({(m, m): 1}, Qr)
        ok_E = euler(add(dens, E, -1)) == {}
        cons = euler(deriv_along(E, fd)) == {}
        # orders in dQ_m(u)[d f(x,u)]: orders <= m, total <= 2m-1
        ok_P2 = all(max(a[i]+1, max(a[:i]+a[i+1:])) <= m and sum(a)+1 <= 2*m-1 for a in Qr for i in range(len(a)))
        print('m=%d: int v_{2m+2} = -sum int v_i v_k: %s; quadratic part = int (d^m u)^2: %s; orders of Q_m: %s, after integration by parts all <= m-1: %s (%d monomials); same functional: %s; (P1) exact: %s; orders for (P2): %s  [%.1fs]'
              % (m, ok_int, ok_quad, ok_tot, ok_red, len(Qr), ok_E, cons, ok_P2, time.time()-t0), flush=True)
        if m == 3: print('    E_3 density:', dict(sorted(E.items())))
