"""Exact rational test of the formulas of Section 2, of Lemma 9.2 and of the covariance used in (13.3).
Random data; every identity is tested as an identity of rational numbers."""
import random
from fractions import Fraction as F
random.seed(20261231)

def rnd(n=9): return F(random.randint(-n, n), random.randint(1, 5))
def vec(d):
    while True:
        v = [rnd() for _ in range(d)]
        if any(v): return v
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
add = lambda a, b: [x+y for x, y in zip(a, b)]
sub = lambda a, b: [x-y for x, y in zip(a, b)]
mul = lambda t, a: [t*x for x in a]
def refl(v, x): return sub(x, mul(2*dot(v, x)/dot(v, v), v))
def J(v): return mul(1/dot(v, v), v)
def fB(a, b):
    d = len(a)-2
    return a[d]*b[d+1]+a[d+1]*b[d]-2*dot(a[:d], b[:d])
def v(x): return list(x)+[dot(x, x), F(1)]
def Dx(x, k): return list(k)+[2*dot(x, k), F(0)]
class Mob:
    def __init__(s, d):
        s.d, s.p, s.q, s.lam = d, vec(d), vec(d), F(random.randint(1, 7), random.randint(1, 7))
        s.refs = [vec(d) for _ in range(random.randint(0, 3))]
    def O(s, x):
        for r in s.refs: x = refl(r, x)
        return x
    def __call__(s, x): return add(s.p, mul(s.lam, s.O(J(sub(x, s.q)))))
    def conf(s, x): return s.lam/dot(sub(x, s.q), sub(x, s.q))
    def orth(s, x, k): return s.O(refl(sub(x, s.q), k))       # o(gamma, x) k
    def lift(s, w):
        d = s.d
        o = [F(0)]*d+[F(1), F(0)]
        a = mul(fB(w, v(s.q))/s.lam, v(s.p))
        b = Dx(s.p, s.O(sub(w[:d], mul(w[d+1], s.q))))
        return add(add(a, b), mul(s.lam*w[d+1], o))
# g = Lambda^2 V as antisymmetric matrices a b^T - b a^T
def wedge(a, b): return [[a[i]*b[j]-b[i]*a[j] for j in range(len(a))] for i in range(len(a))]
def madd(A, B): return [add(x, y) for x, y in zip(A, B)]
def mmul(t, A): return [mul(t, x) for x in A]
def kap_dec(a, b, c, e): return fB(a, c)*fB(b, e)-fB(a, e)*fB(b, c)
def Lx_dec(x, a, b):          # L_x(a^b), <L_x X, k> = kappa(X, v(x)^D_x k)
    d = len(x)
    return [kap_dec(a, b, v(x), Dx(x, [F(int(i == j)) for j in range(d)])) for i in range(d)]
def act(a, b, w):             # (a^b) w = B(b,w) a - B(a,w) b
    return sub(mul(fB(b, w), a), mul(fB(a, w), b))
def ad_dec(a, b, X):          # X = list of (coef, c, e)
    out = []
    for t, c, e in X: out += [(t, act(a, b, c), e), (t, c, act(a, b, e))]
    return out
def tomat(X, n):
    M = [[F(0)]*n for _ in range(n)]
    for t, c, e in X: M = madd(M, mmul(t, wedge(c, e)))
    return M
cnt = 0
for d in (2, 3, 5, 7):
    for _ in range(60):
        g = Mob(d); x, y, k, z = vec(d), vec(d), vec(d), vec(d)
        if x == g.q or y == g.q or x == y or not any(sub(z, x)) or not any(sub(y, x)): continue
        gx, gy = g(x), g(y)
        assert dot(sub(gx, gy), sub(gx, gy)) == g.conf(x)*g.conf(y)*dot(sub(x, y), sub(x, y))         # (2.3)
        assert fB(v(x), v(y)) == dot(sub(x, y), sub(x, y))                                            # (2.6)
        assert fB(v(y), Dx(x, k)) == -2*dot(sub(y, x), k)
        assert g.lift(v(x)) == mul(1/g.conf(x), v(gx))                                                # (2.8)
        w1, w2 = [rnd() for _ in range(d+2)], [rnd() for _ in range(d+2)]
        assert fB(g.lift(w1), g.lift(w2)) == fB(w1, w2)
        # chords (2.10) and covariance (2.11)
        rhs = mul(2*dot(sub(y, x), sub(y, x))*dot(sub(z, x), sub(z, x)), sub(J(sub(y, x)), J(sub(z, x))))
        assert Lx_dec(x, v(y), v(z)) == rhs
        lhs = Lx_dec(gx, g.lift(w1), g.lift(w2))
        assert lhs == mul(g.conf(x), g.orth(x, Lx_dec(x, w1, w2)))
        cnt += 1
        # Lemma 9.2
        pts = []
        while len(pts) < 4:
            q = vec(d)
            if q not in pts: pts.append(q)
        a, b, c, e = map(v, pts); n = d+2
        tau = fB(a, b)
        c1, c2 = fB(c, b)/tau, fB(c, a)/tau; e1, e2 = fB(e, b)/tau, fB(e, a)/tau
        cp = sub(sub(c, mul(c1, a)), mul(c2, b)); ep = sub(sub(e, mul(e1, a)), mul(e2, b))
        assert fB(cp, a) == fB(cp, b) == fB(ep, a) == fB(ep, b) == 0
        w = sub(mul(c1, ep), mul(e1, cp))
        Y = [(F(1), c, e)]; adY = ad_dec(a, b, Y); ad2Y = ad_dec(a, b, adY)
        lhs = wedge(a, w)
        rhs = mmul(1/(2*tau**2), madd(tomat(ad2Y, n), mmul(tau, tomat(adY, n))))
        assert lhs == rhs                                                                             # (9.3), first
        assert wedge(cp, ep) == madd(madd(tomat(Y, n), mmul(-1/tau**2, tomat(ad2Y, n))), mmul(-(c1*e2-c2*e1), wedge(a, b)))
        N = lambda s, t: -fB(s, t)
        br = tomat(ad_dec(cp, ep, [(F(1), a, w)]), n)
        assert mmul(N(w, w), wedge(a, cp)) == madd(mmul(N(cp, w), wedge(a, w)), mmul(-c1, br))        # (9.4)
        assert N(w, w) == 2*c1*e1*fB(c, e) == 2*fB(c, b)*fB(e, b)*fB(c, e)/tau**2 and N(w, w) > 0      # (9.5)
print("all identities hold;", cnt, "random cases, d = 2, 3, 5, 7")
