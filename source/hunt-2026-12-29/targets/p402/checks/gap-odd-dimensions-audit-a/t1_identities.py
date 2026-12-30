"""Audit test 1: exact identities of Moebius geometry used in NOTE-GAP-ODD-DIMENSIONS.md, Section 1 (and (4.4), (4.9)),
and of [C, Proposition 3].  mpmath, 60 digits.  Independent of the author's scripts.
Numerical evidence only; the identities were also derived by hand."""
import mpmath as mp, random, sys
mp.mp.dps = 60
random.seed(20261230)

def rnd(a=-1, b=1): return mp.mpf(random.uniform(a, b)) + mp.mpf(random.random())*mp.mpf(10)**(-17)
def vec(n, a=-1, b=1): return mp.matrix([rnd(a, b) for _ in range(n)])
def dot(u, v): return sum(u[i]*v[i] for i in range(len(u)))
def norm(u): return mp.sqrt(dot(u, u))
def gs(cols):
    out = []
    for c in cols:
        c = c.copy()
        for _ in range(2):
            for o in out: c = c - o*dot(o, c)
        n = norm(c)
        out.append(c/n)
    return out
def orth(n, det=None):
    Q = mp.matrix(n, n)
    b = gs([mp.matrix([mp.mpf(random.gauss(0, 1)) for _ in range(n)]) for _ in range(n)])
    if det is not None:
        for j in range(n):
            for i in range(n): Q[i, j] = b[j][i]
        if mp.sign(mp.det(Q)) != det: b[0] = -b[0]
    for j in range(n):
        for i in range(n): Q[i, j] = b[j][i]
    return Q
def cols(M): return [M[:, j] for j in range(M.cols)]
def mat(cs):
    M = mp.matrix(len(cs[0]), len(cs))
    for j, c in enumerate(cs):
        for i in range(len(c)): M[i, j] = c[i]
    return M
def nrm(M): return mp.sqrt(sum(M[i, j]**2 for i in range(M.rows) for j in range(M.cols)))   # Frobenius
def proj(cs):
    b = mat(gs(cs)); return b*b.T
def subdist(A, B): return nrm(proj(A) - proj(B))      # Frobenius norm of the difference of projections (0 iff equal)
def J(v): return v/dot(v, v)
def R(v):
    n = len(v); s = dot(v, v)
    return mp.eye(n) - 2*(v*v.T)/s
def V(x): return mp.matrix(list(x) + [dot(x, x), mp.mpf(1)])
def BB(a, b):
    d = len(a) - 2
    return a[d]*b[d+1] + a[d+1]*b[d] - 2*sum(a[i]*b[i] for i in range(d))
def D(x, h): return mp.matrix(list(h) + [2*dot(x, h), mp.mpf(0)])
def F(x, U): return [V(x)] + [D(x, u) for u in U]
class Moeb:
    def __init__(s, p, lam, O, q): s.p, s.lam, s.O, s.q = p, lam, O, q
    def __call__(s, x): return s.p + s.lam*(s.O*J(x - s.q))
    def dabs(s, x): return s.lam/dot(x - s.q, x - s.q)
    def der(s, x): return s.dabs(x)*(s.O*R(x - s.q))
    def inv(s): return Moeb(s.q, s.lam, s.O.T, s.p)
    def mul(s, t):           # s o t by the formula [E,(1.2)] = [D3,(1.5)]
        e = t.p - s.q
        return Moeb(s(t.p), s.lam*t.lam/dot(e, e), s.O*R(e)*t.O, t.inv()(s.q))
    def tilde(s):
        d = len(s.p)
        def T(b):
            M = mp.eye(d+2)
            for i in range(d): M[i, d+1] = b[i]; M[d, i] = 2*b[i]
            M[d, d+1] = dot(b, b); return M
        S = mp.zeros(d+2)
        for i in range(d):
            for j in range(d): S[i, j] = s.O[i, j]
        S[d, d] = s.lam; S[d+1, d+1] = 1/s.lam
        Jt = mp.eye(d+2); Jt[d, d] = 0; Jt[d+1, d+1] = 0; Jt[d, d+1] = 1; Jt[d+1, d] = 1
        return T(s.p)*S*Jt*T(-s.q)
def rm(d, lam=None): return Moeb(vec(d), lam if lam is not None else mp.mpf(random.uniform(.05, 1)), orth(d, random.choice([-1, 1])), vec(d))
def nullvec_basis(a):
    n = len(a); b = gs([a] + [mp.matrix([mp.mpf(random.gauss(0, 1)) for _ in range(n)]) for _ in range(n-1)])
    return b[1:]
def dirL(L, x):
    """L: list of spanning vectors of a subspace containing V(x); returns spanning vectors of dir(L,x)."""
    B = gs(L); a = mp.matrix([BB(V(x), b) for b in B]); d = len(x)
    ker = [mat(B)*c for c in nullvec_basis(a)]
    us = [mp.matrix([w[i] - w[d+1]*x[i] for i in range(d)]) for w in ker]
    # rank len(L)-2: orthonormalise with pivoting
    out = []
    us = [u.copy() for u in us]
    for _ in range(len(L) - 2):
        k = max(range(len(us)), key=lambda i: norm(us[i])); c = us[k]/norm(us[k]); out.append(c)
        us = [u - c*dot(c, u) for u in us]
        us = [u - c*dot(c, u) for u in us]
    rest = max(norm(u) for u in us)
    assert rest < mp.mpf(10)**(-45), rest
    return out
mx = {}
def rec(k, v): mx[k] = max(mx.get(k, mp.mpf(0)), abs(v))
def app(M, cs): return [M*c for c in cs]

for d in (2, 3, 4, 5, 6, 7, 9):
    for trial in range(6):
        g, h = rm(d), rm(d)
        x, y, w = vec(d), vec(d), vec(d)
        # derivative by high precision differences
        eps = mp.mpf(10)**(-25); H = vec(d)
        rec('derivative (1.2)', norm((g(x + eps*H) - g(x - eps*H))/(2*eps) - g.der(x)*H))
        gi = g.inv(); rec('inverse', norm(gi(g(x)) - x))
        gh = g.mul(h); rec('composition (1.5) map', norm(gh(x) - g(h(x)))); rec('composition (1.5) derivative', nrm(gh.der(x) - g.der(h(x))*h.der(x)))
        rec('(1.5) p,q', norm(gh.q - h.inv()(g.q)) + abs(norm(gh.p - g.p) - g.lam/norm(h.p - g.q)) + abs(norm(gh.q - h.q) - h.lam/norm(h.p - g.q)))
        G = g.tilde()
        rec('tilde: G v(x) = |g\'|^-1 v(gx)', norm(G*V(x) - V(g(x))/g.dabs(x)))
        a, b = vec(d+2), vec(d+2); rec('tilde preserves form', BB(G*a, G*b) - BB(a, b))
        rec('B(v,v) = |x-y|^2', BB(V(x), V(y)) - dot(x-y, x-y))
        rec('(1.6)(iii)', norm(dot(w, w)*V(x + J(w)) - dot(w, w)*V(x) - D(x, w) - mp.matrix([0]*d + [1, 0])))
        rec('(1.6)(iv)', nrm(R(w-y)*R(w-x) - R(y-x)*R(J(w-x) - J(y-x))))
        for k in range(1, d):
            U = cols(orth(d))[:k]
            rec('(1.6)(i)', subdist(app(G, F(x, U)), F(g(x), app(g.O*R(x - g.q), U))))
            # (ii): F(y,R_{y-x}U) in F(x,U)+R v(y)
            P = proj(F(x, U) + [V(y)])
            rec('(1.6)(ii)', max(norm(z - P*z) for z in F(y, app(R(y-x), U))))
            # Lemma 3(a)
            L = F(y, U) + [V(x)]
            rec('L3a: dir(L,y)=U', subdist(dirL(L, y), U)); rec('L3a: dir(L,x)=R_{x-y}U', subdist(dirL(L, x), app(R(x-y), U)))
            rec('L3a: dir(gL,gx)=O R dir(L,x)', subdist(dirL(app(G, L), g(x)), app(g.O*R(x - g.q), dirL(L, x))))
            # Lemma 1 : S = R v(q) + D_q U + R(D_q z0 + o): x with J(x-q) in z0+U exactly
            q, z0 = vec(d), vec(d); z = z0 + mat(U)*vec(k)
            S = [V(q)] + [D(q, u) for u in U] + [D(q, z0) + mp.matrix([0]*d + [1, 0])]
            P = proj(S); X = q + J(z); rec('Lemma 1 (w=0)', norm(V(X) - P*V(X)))
            rec('Lemma 1: J(X-q)=z', norm(J(X - q) - z))
            # (4.9): |z|^2 v(x) = |z2|^2 v(y') + (|z|^2-|z2|^2) v(y) + D_y(z-z2)
            yp = vec(d); zz = J(x - y); z2 = J(yp - y)
            rec('(4.9)', norm(dot(zz, zz)*V(x) - dot(z2, z2)*V(yp) - (dot(zz, zz) - dot(z2, z2))*V(y) - D(y, zz - z2)))
            # (4.8): R_{x-y'} R_{x-y} = R_{y'-y} R_e
            rec('(4.8) identity', nrm(R(x-yp)*R(x-y) - R(yp-y)*R(zz-z2)))
        # 2-point identity in the proof of Lemma 3(d)
        zz, z1 = J(x - w), J(y - w)
        rec('L3d identity', norm(D(w, zz - z1) - dot(zz, zz)*V(x) + dot(z1, z1)*V(y) + (dot(zz, zz) - dot(z1, z1))*V(w)))
        # [C, Prop 3] (2.5) and the scalar product identity
        rho2, vs = mp.mpf('0.01'), mp.mpf('0.1'); g0 = rm(d); c = rm(d, mp.mpf(random.uniform(.05, .2)))
        Fi = g0.lam/rho2; Wi = V(g0.q)/Fi; gc = g0.mul(c); Wi1 = V(gc.q)*(rho2*vs)/gc.lam
        cti = c.inv().tilde(); rec('[C](2.5)', norm(Wi1 - vs*(cti*Wi)))
        rec('tilde of inverse = inverse of tilde', nrm(cti*c.tilde() - mp.eye(d+2)))
        u = vec(d); z = c.inv()(u)
        rec('[C] B(v(z),w_{i+1,j})', BB(V(z), Wi1) - vs*c.inv().dabs(u)*dot(u - g0.q, u - g0.q)/Fi)
        hh = rm(d); b = g0.mul(hh); rec('[C] |p_h-q_g|^2 = lam lam/lam', dot(hh.p - g0.q, hh.p - g0.q) - g0.lam*hh.lam/b.lam)
for k, v in mx.items(): print('%-40s max error %s' % (k, mp.nstr(v, 3)))
print('all below 1e-40 (derivative: 1e-18):', all(v < mp.mpf(10)**(-40) for k, v in mx.items() if not k.startswith('derivative')) and mx['derivative (1.2)'] < mp.mpf(10)**(-18))
