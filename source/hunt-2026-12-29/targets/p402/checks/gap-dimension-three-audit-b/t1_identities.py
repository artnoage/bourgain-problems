"""Independent high-precision test (mpmath, 60 digits) of the exact identities used in Sections 4, 5.
Moebius maps are built by composing elementary maps, NOT from the formulas (1.5); the linear map gamma~ is obtained by
solving a linear system on 5 points, NOT from a factorisation."""
from mpmath import mp, mpf, matrix, sqrt, norm, eye, lu_solve, svd_r, qr, det, diag, inverse, fabs
import random
mp.dps = 60
random.seed(20261230)

def rnd(): return mpf(random.gauss(0, 1))
def rv(): return matrix([rnd(), rnd(), rnd()])
def dot(a, b): return sum(a[i]*b[i] for i in range(len(a)))
def nr(a): return sqrt(dot(a, a))
def J(v): return v/dot(v, v)
def R(v):
    M = eye(3); d = dot(v, v)
    for i in range(3):
        for j in range(3): M[i, j] -= 2*v[i]*v[j]/d
    return M
def orth(sign=None):
    A = matrix(3, 3)
    for i in range(3):
        for j in range(3): A[i, j] = rnd()
    Q, _ = qr(A)
    if sign is not None and det(Q)*sign < 0: Q = -Q
    return Q

class G:
    def __init__(s, p, lam, O, q): s.p, s.lam, s.O, s.q = p, lam, O, q
    def __call__(s, x): return s.p + s.lam*(s.O*J(x-s.q))
    def inv(s): return G(s.q, s.lam, s.O.T, s.p)

def numeric_data(f, finv_inf, f_inf):
    """recover (p, lam, O, q) of a Moebius map x->f(x), given f(inf), f^{-1}(inf), from its values at points"""
    p, q = f_inf, finv_inf
    # f(q+J(z)) = p + lam O z
    M = matrix(3, 3)
    for j in range(3):
        z = matrix([0, 0, 0]); z[j] = mpf(1)
        w = f(q + J(z)) - p
        for i in range(3): M[i, j] = w[i]
    lam = nr(M[:, 0]); return p, lam, M/lam, q

def V(x): return matrix([x[0], x[1], x[2], dot(x, x), 1])
def D(x, h): return matrix([h[0], h[1], h[2], 2*dot(x, h), 0])
def B(a, b): return a[3]*b[4]+a[4]*b[3]-2*(a[0]*b[0]+a[1]*b[1]+a[2]*b[2])
def cat(vs):
    M = matrix(len(vs[0]), len(vs))
    for j, v in enumerate(vs):
        for i in range(len(v)): M[i, j] = v[i]
    return M
def gs(vs):
    out = []
    for v in vs:
        w = v.copy()
        for _ in range(2):
            for u in out: w = w - dot(u, w)*u
        out.append(w/nr(w))
    return out
def distv(w, basis):
    v = w.copy()
    for _ in range(2):
        for u in basis: v = v - dot(u, v)*u
    return nr(v)
def dG(A, C):
    a, c = gs(A), gs(C)
    P = cat(a)*cat(a).T - cat(c)*cat(c).T
    S = svd_r(P, compute_uv=False)
    return max(S)
def pm(e, f): return min(nr(e-f), nr(e+f))
def direction(L, x):
    """dir(L,x) by definition: kernel of B(v(x),.) on L is F(x,Re)"""
    b = gs(L); k = [B(V(x), u) for u in b]
    # subtract multiples: choose index with largest |k|
    m = max(range(3), key=lambda i: abs(k[i]))
    ker = [b[i] - (k[i]/k[m])*b[m] for i in range(3) if i != m]
    # remove V(x) component: combination with last coord 0
    w = ker[1][4]*ker[0] - ker[0][4]*ker[1]
    if nr(w) < mpf(10)**(-30): raise ValueError
    h = matrix([w[0], w[1], w[2]])
    # verify it is D_x h
    assert nr(w - D(x, h)) < mpf(10)**(-40)*(1+nr(w)), nr(w-D(x, h))
    return h/nr(h)
def deriv_factor(f, x):   # |f'(x)| from |f x - f y|^2 = |f'(x)||f'(y)||x-y|^2 with three points
    y, z = rv(), rv()
    a = dot(f(x)-f(y), f(x)-f(y))/dot(x-y, x-y)
    b = dot(f(x)-f(z), f(x)-f(z))/dot(x-z, x-z)
    c = dot(f(y)-f(z), f(y)-f(z))/dot(y-z, y-z)
    return sqrt(a*b/c)
def tilde(f):
    """linear map T with T V(x) = |f'(x)|^{-1} V(f x), from 5 points"""
    X = [rv() for _ in range(5)]
    A = cat([V(x) for x in X]); Bm = cat([V(f(x))/deriv_factor(f, x) for x in X])
    return Bm*inverse(A)

err = {}
def rec(k, v):
    v = fabs(v); err[k] = max(err.get(k, mpf(0)), v)

for t in range(60):
    s1, s2 = random.choice([1, -1]), random.choice([1, -1])
    g1 = G(rv(), mpf(random.random())+mpf('0.01'), orth(s1), rv()); g2 = G(rv(), mpf(random.random())+mpf('0.01'), orth(s2), rv())
    f = lambda x: g1(g2(x))
    pinf = g1(g2.p); qinf = g2.inv()(g1.q)
    p, lam, O, q = numeric_data(f, qinf, pinf)
    e = g2.p-g1.q
    rec('(1.5) lambda', (lam - g1.lam*g2.lam/dot(e, e))/lam)
    rec('(1.5) O', norm(O - g1.O*R(e)*g2.O))
    rec('(1.5) |p12-p1|', nr(p-g1.p)-g1.lam/nr(e)); rec('(1.5) |q12-q2|', nr(q-g2.q)-g2.lam/nr(e))
    x, y, w = rv(), rv(), rv()
    T = tilde(g1); u = rv(); u = u/nr(u)
    rec('(1.6) T V = V/|g|', nr(T*V(x) - V(g1(x))/deriv_factor(g1, x))/nr(T*V(x)))
    rec('(1.6) preserves B', B(T*V(x), T*D(y, u)) - B(V(x), D(y, u)))
    rec('(1.6)(i)', dG([T*V(x), T*D(x, u)], [V(g1(x)), D(g1(x), g1.O*(R(x-g1.q)*u))]))
    rec('(1.6)(ii)', distv(D(y, R(y-x)*u), gs([V(x), D(x, u), V(y)])))
    z = rv(); rec('(1.6)(iii)', nr(dot(z, z)*V(x+J(z)) - dot(z, z)*V(x) - D(x, z) - matrix([0, 0, 0, 1, 0])))
    rec('(1.6)(iv)', norm(R(w-y)*R(w-x) - R(y-x)*R(J(w-x)-J(y-x))))
    Lx = [V(y), D(y, u), V(x)]
    rec('L4a dir(L,y)=e', pm(direction(Lx, y), u)); rec('L4a dir(L,x)=R e', pm(direction(Lx, x), R(x-y)*u))
    rec('L4a gamma~', pm(direction([T*a for a in Lx], g1(x)), g1.O*(R(x-g1.q)*direction(Lx, x))))
    # multiplicativity of tilde
    rec('tilde(g1g2)=tilde g1 tilde g2', norm(tilde(f)-T*tilde(g2))/norm(T*tilde(g2)))

# long words and (5.4)
for t in range(6):
    r = mpf(10)**(-random.choice([2, 4, 6])); m = 7
    ls = []
    while len(ls) < m:
        g = G(rv(), r*(mpf(random.random())+mpf('0.5')), orth(random.choice([1, -1])), rv())
        if not ls or nr(g.p-ls[-1].q) > 0.5: ls.append(g)
    x = rv(); nh = rv(); nh = nh/nr(nh)
    def compose(L):
        def h(z):
            for g in reversed(L): z = g(z)
            return z
        def hinv(z):
            for g in L: z = g.inv()(z)
            return z
        # p,q through chains
        pi = L[-1].p
        for g in reversed(L[:-1]): pi = g(pi)
        qi = L[0].q
        for g in L[1:]: qi = g.inv()(qi)
        return numeric_data(h, qi, pi), h
    data = {}
    for i in range(1, m+1): data[i] = compose(ls[:i])[0]
    xs = {m: x}
    for i in range(m-1, -1, -1): xs[i] = ls[i](xs[i+1])
    def L_(i):
        p, lam, O, q = data[i]; n = O.T*nh
        return [V(q), D(q, n), V(xs[i])], q, n
    for i in range(1, m):
        A, yi, ni = L_(i); A1, y1, n1 = L_(i+1); T = tilde(ls[i])
        rec('(5.4) e~L_{i+1}=L_i', dG([T*a for a in A1], A))
        c = rv(); c = c/nr(c); Lc = [V(y1), D(y1, c), V(rv())]
        rec('(5.4) angle transported', pm(direction([T*a for a in Lc], yi), ni) - pm(direction(Lc, y1), n1))
# (5.8),(5.9)
for t in range(60):
    xi, y, y2, n = rv(), rv(), rv(), rv(); n = n/nr(n)
    n2 = R(xi-y2)*(R(xi-y)*n); z = J(xi-y); z2 = J(y2-y); eh = (z-z2)/nr(z-z2); nn2 = R(y2-y)*n2
    rec('(5.8) exact case', nr(n-nn2-2*dot(n, eh)*eh))
    rec('(5.9)', nr(dot(z, z)*V(xi)-dot(z2, z2)*V(y2)-(dot(z, z)-dot(z2, z2))*V(y)-D(y, z-z2)))
    rec('|z-z2| = |x-y2|/(|x-y||y2-y|)', nr(z-z2)-nr(xi-y2)/(nr(xi-y)*nr(y2-y)))
for k in err: print(f'{k:36s} {mp.nstr(err[k], 3)}')
