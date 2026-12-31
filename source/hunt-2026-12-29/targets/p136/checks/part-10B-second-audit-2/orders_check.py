# Mechanical check (integers only) of every use of (2.3) and of every range condition in Proposition 2.6 (a)-(g),
# and enumeration of all terms of d^{m+1} f(x,u) in Lemma 2.2.
from itertools import product

def f23(x, y, z):                       # hypotheses of (2.3), and its conclusion
    hyp = x <= z and y <= z and x+y <= z
    if hyp: assert max(x, 0)+max(y, 0) <= max(z, 0)
    return hyp
# (2.3) itself on a grid
for x, y, z in product(range(-6, 7), repeat=3): f23(x, y, z)

uses = 0; bad = []
def use(tag, m, *xyz):
    global uses; uses += 1
    if not f23(*xyz): bad.append((tag, m, xyz))
def rng(tag, m, cond):
    global uses; uses += 1
    if not cond: bad.append((tag, m, 'range'))
def le(tag, m, a, b):
    global uses; uses += 1
    if not max(a, 0) <= max(b, 0): bad.append((tag, m, (a, b)))

for m in range(3, 31):
    U = lambda k: (rng('u', m, 0 <= k <= m), k-2)[1]                         # (a)
    V = lambda k: (rng('v', m, 0 <= k <= m-1), k-1)[1]                       # (c)
    W = lambda j, k: (rng('w', m, j >= 0 and k >= 0 and j+k <= m), j+k-2)[1]     # (b)
    Y = lambda j, k: (rng('y', m, j >= 0 and k >= 0 and j+k <= m-1), j+k-1)[1]   # (d)
    for j in range(m):                                                       # (b) step j -> j+1 in H^k
        for k in range(m-j):
            z = (j+1)+k-2
            le('b1', m, W(j, k+1), z); use('b2', m, U(k), W(j, 1), z); le('b3', m, W(j, k), z)
    for k in range(1, m): rng('c', m, 2 <= k+1 <= m); le('c', m, U(k+1), k-1)
    for j in range(m-1):                                                     # (d)
        for k in range(m-1-j):
            z = (j+1)+k-1
            le('d1', m, Y(j, k+1), z); use('d2', m, U(k), Y(j, 1), z); le('d3', m, Y(j, k), z)
    for i in range(m):                                                       # (e)
        r = m-2-i
        X = lambda j, k: (rng('x', m, j >= 0 and k >= 0 and j+k <= i), j+k+r)[1]
        for k in range(i+1):
            assert W(m-1-i, 1) == r
            use('e1', m, V(k), W(m-1-i, 1), k+r); le('e2', m, V(1), 0); le('e3', m, W(m-1-i, k), k+r)
        for j in range(i):
            for k in range(i-j):
                z = (j+1)+k+r
                le('e4', m, X(j, k+1), z); use('e5', m, U(k), X(j, 1), z); le('e6', m, X(j, k), z)
        assert X(i, 0) == m-2
        # (f) H^1 norm
        use('f1', m, U(i+1), W(m-1-i, 1), m-2); le('f2', m, W(m-1-i, i+1), m-2)
        if i >= 1:
            use('f3', m, U(i), W(m-1-i, 1), m-3); le('f4', m, W(m-1-i, i), m-3)
            use('g1', m, U(i), Y(m-1-i, 1), m-2); le('g2', m, Y(m-1-i, i), m-2)
    le('f5', m, W(m-1, 0), m-3); le('g3', m, Y(m-1, 0), m-2); le('w_m', m, W(m, 0), m-2); le('v', m, V(m-1), m-2)
print('Proposition 2.6: %d uses checked for m=3..30, violations: %s' % (uses, bad))
# would the L^2 argument of (f) with H^i also work for i=0?  (the text treats i=0 separately)
print('i=0 in the L^2 part of (f): x=-2, y=m-2, z=m-3 admissible?', [f23(-2, m-2, m-3) for m in (3, 4, 5)], '-> separate treatment is necessary')

def partitions(n, mx):
    if n == 0: yield (); return
    for a in range(min(n, mx), 0, -1):
        for p in partitions(n-a, a): yield (a,)+p
tot = 0; viol = []
for m in range(2, 13):
    for s in range(0, m+2):             # s = sum alpha_i, alpha = m+1-s
        al = m+1-s
        for p in partitions(s, s):
            tot += 1; b = len(p)
            if al == 0 and b == 1: continue                                   # f_u d^{m+1}u, integrated by parts
            if al >= 1:
                if not (all(a <= m for a in p) and sum(p)+m <= 2*m): viol.append((m, al, p))
            else:
                o = [a-1 for a in p]+[m-1]
                if not (b >= 2 and all(0 <= a <= m-1 for a in o) and sum(o) == 2*m-b <= 2*(m-1)): viol.append((m, al, p))
print('Lemma 2.2(i): %d terms for m=2..12, violations: %s' % (tot, viol))
for m in (2, 3):
    print('  m=%d, alpha=0, b>=2:' % m, [(p, 'orders in v=u_x: %s, sum %d <= %d' % ([a-1 for a in p]+[m-1], 2*m-len(p), 2*m-2)) for p in partitions(m+1, m+1) if len(p) >= 2])
