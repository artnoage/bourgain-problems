"""Numerical check (80 digits) of the formulas on which Section 5 and 6.4 rest:
 (1.2)   L_{g x}(Ad(g)W) = |g'(x)| o(g,x) L_x(W)
 1.1(d)  dim L_x(calV) = a p + dim E  for v(x) in B
 (3.8), 3.2(c)   for a tuple y^0..y^p near a p-sphere: |B(v(y_i),w1)| <= C r^{i-u}/(general position) |v(y_i)^w1|
 3.2(b)-type identity: Ad(w)(v(x)^v(xb)) = |w'(x)|^{-1}|w'(xb)|^{-1} v(wx)^v(wxb)
g(x) = P + lam*O*J(x-Q), J(x) = x/|x|^2, as in the notes."""
import random
from mpmath import mp, mpf, matrix, sqrt, norm, qr, svd_r

mp.dps = 80
random.seed(3)


def rv(d, s=1):
    return [mpf(random.gauss(0, 1)) * s for _ in range(d)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def J(x):
    q = dot(x, x)
    return [a / q for a in x]


def orth(d):
    A = matrix(d, d)
    for i in range(d):
        for j in range(d):
            A[i, j] = mpf(random.gauss(0, 1))
    Q, _ = qr(A)
    return Q


def mv(O, x):
    return [sum(O[i, j] * x[j] for j in range(len(x))) for i in range(len(x))]


def v(x):
    return list(x) + [mpf(1), dot(x, x)]


def B(a, b):
    d = len(a) - 2
    return a[d] * b[d + 1] + a[d + 1] * b[d] - 2 * dot(a[:d], b[:d])


class Mob:
    def __init__(self, P, Q, lam, O):
        self.P, self.Q, self.lam, self.O = P, Q, lam, O

    def __call__(self, x):
        return [p + self.lam * t for p, t in zip(self.P, mv(self.O, J([a - b for a, b in zip(x, self.Q)])))]

    def scale(self, x):
        z = [a - b for a, b in zip(x, self.Q)]
        return self.lam / dot(z, z)

    def deriv(self, x, k):
        z = [a - b for a, b in zip(x, self.Q)]
        q = dot(z, z)
        s = dot(z, k)
        return [self.lam * t for t in mv(self.O, [a / q - 2 * b * s / q ** 2 for a, b in zip(k, z)])]

    def lin(self):
        """matrix of tilde g in O(B): tilde g v(x) = |g'(x)|^{-1} v(gx), determined on d+2 points"""
        d = len(self.P)
        X, Y = matrix(d + 2, d + 2), matrix(d + 2, d + 2)
        for j in range(d + 2):
            x = rv(d)
            a, b = v(x), v(self(x))
            s = self.scale(x)
            for i in range(d + 2):
                X[i, j], Y[i, j] = a[i], b[i] / s
        return Y * X ** -1


def ap(M, a):
    return [sum(M[i, j] * a[j] for j in range(len(a))) for i in range(len(a))]


def wedge(a, b):
    n = len(a)
    return {(i, j): a[i] * b[j] - a[j] * b[i] for i in range(n) for j in range(i + 1, n)}


def kap2(a, b, c, e):
    return B(a, c) * B(b, e) - B(a, e) * B(b, c)


def Lx(x, a, b):
    """L_x(a^b): <L_x W,k> = kappa(W, v(x)^D_x k)"""
    d = len(x)
    out = []
    for i in range(d):
        k = [mpf(int(i == j)) for j in range(d)]
        Dk = k + [mpf(0), 2 * dot(x, k)]
        out.append(kap2(a, b, v(x), Dk))
    return out


d, p = 7, 2
g = Mob(rv(d), rv(d), mpf('1e-6'), orth(d))
M = g.lin()
x = rv(d)
worst = mpf(0)
for _ in range(5):
    a, b = rv(d + 2), rv(d + 2)
    left = Lx(g(x), ap(M, a), ap(M, b))
    right = g.deriv(x, Lx(x, a, b))
    worst = max(worst, max(abs(s - t) for s, t in zip(left, right)) / max(abs(t) for t in right))
print('(1.2) relative error:', mp.nstr(worst, 5), '  |g\'(x)| =', mp.nstr(g.scale(x), 5))
y, yb = rv(d), rv(d)
lhs = wedge(ap(M, v(y)), ap(M, v(yb)))
rhs = wedge(v(g(y)), v(g(yb)))
s = g.scale(y) * g.scale(yb)
print('Ad(w)(v^v) identity, relative error:', mp.nstr(max(abs(lhs[k] - rhs[k] / s) for k in lhs) / max(abs(lhs[k]) for k in lhs), 5))

# Lemma 1.1(d): B = span of v(x), v(z1), v(z2), v(z3) (p=2, dim 4); E of dimension e inside B^perp
pts = [x] + [rv(d) for _ in range(p + 1)]
BB = [v(t) for t in pts]
G = matrix(p + 2, p + 2)
for i in range(p + 2):
    for j in range(p + 2):
        G[i, j] = B(BB[i], BB[j])
Gi = G ** -1


def perp(w):
    c = [B(w, b) for b in BB]
    co = [sum(Gi[i, j] * c[j] for j in range(p + 2)) for i in range(p + 2)]
    return [w[i] - sum(co[k] * BB[k][i] for k in range(p + 2)) for i in range(d + 2)]


for a_, e in ((1, 0), (0, 2), (0, 3), (1, 1)):
    E = [perp(rv(d + 2)) for _ in range(e)]
    rows = []
    if a_:
        rows += [Lx(x, BB[i], BB[j]) for i in range(p + 2) for j in range(i + 1, p + 2)]
    rows += [Lx(x, b, f) for b in BB for f in E]
    R = matrix(len(rows), d)
    for i, r in enumerate(rows):
        for j in range(d):
            R[i, j] = r[j]
    sv = svd_r(R.T * R, compute_uv=False)
    rk = sum(1 for t in sv if t > mpf(10) ** -50)
    print(f'1.1(d): type (a,e)=({a_},{e}): dim L_x = {rk}, a*p+e = {a_ * p + e}')

# Lemma 3.2(c): W0 = v(y0)^sum c_j v(y^j), y_i = g^{-1}(y0), g = a word with multiplier lam; check decay ~ lam
print('3.2(c): |B(v(y_i),w1)| / |v(y_i)^w1| against lam (p=2, points y^j on a 2-sphere)')
for e in (2, 4, 8, 12):
    lam = mpf(10) ** -e
    g = Mob(rv(d), rv(d), lam, orth(d))
    M = g.lin()
    Mi = M ** -1
    U = orth(d)
    ys = []
    for _ in range(p + 1):
        z = rv(p + 1)
        q = sqrt(dot(z, z))
        z = [t / q for t in z] + [mpf(0)] * (d - p - 1)
        ys.append(mv(U, z))
    c = rv(p)
    a = v(ys[0])
    b = [sum(c[j] * v(ys[j + 1])[i] for j in range(p)) for i in range(d + 2)]
    ga, gb = ap(Mi, a), ap(Mi, b)
    # y_i: normalise the null vector ga to v(y_i); w1 := gb * (scale) so that v(y_i)^w1 = Ad(g^{-1})W0
    t = ga[d]
    vy = [u / t for u in ga]
    w1 = [u * t for u in gb]
    W = wedge(vy, w1)
    size = sqrt(sum(u * u for u in W.values()))
    print('   lam = 1e-%d: ratio/lam = %s' % (e, mp.nstr(abs(B(vy, w1)) / size / lam, 6)))
