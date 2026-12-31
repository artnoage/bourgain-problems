"""Exact check (integer arithmetic) of the facts on the NLS hierarchy which are used in Lemma 61.2.

[M1], Appendix B:  u_1 = -phi_+,  u_{k+1} = u_k' + phi_- sum_{l=1}^{k-1} u_{k-l} u_l,  H_k = int phi_- u_k dx,
with phi_- = psi = u, phi_+ = conj(u).   J_p = (-1)^{p+1} H_{2p+1}.

A differential polynomial is a dictionary {monomial: integer}; a monomial is a pair (a, b) of sorted tuples,
a = orders of the derivatives of u, b = orders of the derivatives of w = conj(u).

Checks for p = 1, ..., PMAX:
 (1) every monomial has the same degree in u and in w, and degree 2p+2 if u, w and d/dx count 1;
 (2) J_p = int |d^p u|^2 + P, P with derivatives of order <= p-1 only: reduction by partial integrations;
 (3) the largest number of factors of order p-1 in a monomial of P;
 (4) dJ_p/dt = 0 for u_t = i u_xx - 2 i u^2 w, w_t = -i w_xx + 2 i u w^2:
     the density of dJ_p/dt has vanishing variational derivatives with respect to u and w (exact);
     here with the variational gradients G_u = dJ/du, G_w = dJ/dw: int (G_u u_t + G_w w_t) = 0,
     tested by the Euler operator.
"""
from collections import defaultdict
import sys, time

def add(p, q, c=1):
    r = defaultdict(int, p)
    for m, v in q.items():
        r[m] += c*v
        if r[m] == 0: del r[m]
    return dict(r)

def mul(p, q):
    r = defaultdict(int)
    for (a, b), v in p.items():
        for (c, d), w in q.items():
            r[(tuple(sorted(a+c)), tuple(sorted(b+d)))] += v*w
    return {m: v for m, v in r.items() if v}

def D(p):
    r = defaultdict(int)
    for (a, b), v in p.items():
        for i in range(len(a)):
            r[(tuple(sorted(a[:i]+(a[i]+1,)+a[i+1:])), b)] += v
        for i in range(len(b)):
            r[(a, tuple(sorted(b[:i]+(b[i]+1,)+b[i+1:])))] += v
    return {m: v for m, v in r.items() if v}

def Dn(p, n):
    for _ in range(n): p = D(p)
    return p

def partial(p, which, j):
    """derivative with respect to the j-th derivative of u (which=0) or w (which=1)"""
    r = defaultdict(int)
    for m, v in p.items():
        t = m[which]; k = t.count(j)
        if k:
            i = t.index(j); s = t[:i]+t[i+1:]
            r[(s, m[1]) if which == 0 else (m[0], s)] += k*v
    return dict(r)

def euler(p, which):
    top = max([max(m[which]) for m in p if m[which]], default=-1)
    r = {}
    for j in range(top+1):
        r = add(r, Dn(partial(p, which, j), j), (-1)**j)
    return r

def order(m): return max(m[0]+m[1])

def reduce_orders(p, pmax):
    """subtract total derivatives until every monomial except |d^pmax u|^2 has order <= pmax-1.
    Rule: a monomial with exactly one factor of the highest order o >= pmax: d^o f * rest = -(d^{o-1} f) * rest' mod total derivatives."""
    todo = dict(p); done = {}
    main = ((pmax,), (pmax,))
    while todo:
        # take a monomial of the highest order
        m = max(todo, key=lambda t: (order(t), t)); v = todo.pop(m)
        o = order(m)
        if m == main or o <= pmax-1:
            done = add(done, {m: v}); continue
        cnt = m[0].count(o)+m[1].count(o)
        if cnt == 1:
            if o in m[0]:
                i = m[0].index(o); rest = (m[0][:i]+m[0][i+1:], m[1]); low = ((o-1,), ())
            else:
                i = m[1].index(o); rest = (m[0], m[1][:i]+m[1][i+1:]); low = ((), (o-1,))
            new = mul({low: 1}, D({rest: 1}))
            # the factor of order o may appear again in new (rest had order o-1): then solve for it
            back = new.pop(m, 0)
            if 1+back == 0: raise ValueError('cannot reduce %s' % (m,))
            for q, w in new.items():
                num = -v*w
                if num % (1+back): raise ValueError('fraction')
                todo = add(todo, {q: num//(1+back)})
        else:
            raise ValueError('two factors of order %d in %s' % (o, m))
    return done

PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 4
u = {((0,), ()): 1}; w = {((), (0,)): 1}
U = [None, {((), (0,)): -1}]
for k in range(1, 2*PMAX+1):
    s = {}
    for l in range(1, k): s = add(s, mul(U[k-l], U[l]))
    U.append(add(D(U[k]), mul(u, s)))

ut = {'i': add({((2,), ()): 1}, {((0, 0), (0,)): -2})}          # u_t = i * ut
wt = {'i': add({((), (2,)): -1}, {((0,), (0, 0)): 2})}         # w_t = i * wt
for p in range(1, PMAX+1):
    t0 = time.time()
    H = mul(u, U[2*p+1]); J = {m: (-1)**(p+1)*v for m, v in H.items()}
    deg = {(len(m[0]), len(m[1])) for m in J}
    hom = {sum(m[0])+sum(m[1])+len(m[0])+len(m[1]) for m in J}
    red = reduce_orders(J, p); main = red.pop(((p,), (p,)), 0)
    three = max((m[0].count(p-1)+m[1].count(p-1) for m in red), default=0)
    # the reduced density and J differ by a total derivative
    diff = add(J, add(red, {((p,), (p,)): main}), -1)
    td = (euler(diff, 0) == {} and euler(diff, 1) == {})
    Gu, Gw = euler(J, 0), euler(J, 1)
    dens = add(mul(Gu, ut['i']), mul(Gw, wt['i']))
    cons = (euler(dens, 0) == {} and euler(dens, 1) == {})
    print(f'p={p}: monomials {len(J)}, equal degrees in u and w: {all(a==b for a,b in deg)}, homogeneous degree {hom} (2p+2={2*p+2}), '
          f'coefficient of |d^p u|^2: {main}, orders in P <= {max((order(m) for m in red), default=-1)}, '
          f'most factors of order p-1 in P: {three}, reduction exact: {td}, integral of (59.1): {cons}, {time.time()-t0:.1f}s', flush=True)
    if p <= 3:
        print('   J_%d density:' % p, ' + '.join(f'{v}*u{list(m[0])}w{list(m[1])}' for m, v in sorted(red.items())))
