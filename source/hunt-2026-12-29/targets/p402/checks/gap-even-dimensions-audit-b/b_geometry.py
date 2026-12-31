"""Audit B: own floating-point tests of the formulas used in Sections 3, 4 and 7 (no part of a proof).
Moebius maps g(x)=p+lam*O*J(x-q) with O in O(d) (both orientations)."""
import numpy as np, sys
rng = np.random.default_rng(20261231)
def J(v): return v/(v@v)
def R(v): return np.eye(len(v)) - 2*np.outer(v, v)/(v@v)
def vv(x): return np.concatenate([x, [x@x, 1.]])
def Dx(x, h): return np.concatenate([h, [2*x@h, 0.]])
def orth(A): return np.linalg.qr(A)[0]
def P(A): Q = orth(A); return Q@Q.T
def dist(A, C): return np.linalg.norm(P(A)-P(C), 2)
class M:
    def __init__(s, p, q, lam, O): s.p, s.q, s.lam, s.O = p, q, lam, O
    def __call__(s, x): return s.p + s.lam*s.O@J(x-s.q)
    def inv(s): return M(s.q, s.p, s.lam, s.O.T)
    def abl(s, x): return s.lam/((x-s.q)@(x-s.q))            # |g'(x)|
    def oo(s, y): return s.O@R(y-s.q)                          # orthogonal part of g'(y)
def mul(g, h):
    e = h.p - g.q
    return M(g(h.p), h.inv()(g.q), g.lam*h.lam/(e@e), g.O@R(e)@h.O)
def prod(L):
    g = L[0]
    for h in L[1:]: g = mul(g, h)
    return g
def rndO(d):
    Q = np.linalg.qr(rng.normal(size=(d, d)))[0]
    if rng.random() < .5: Q[:, 0] *= -1
    return Q
def letter(d, lam):
    # p near +e_i, q near -e_i or +e_j so that p's and q's are separated (two groups of centres)
    c = np.zeros(d); c[rng.integers(0, 2)] = 3*rng.choice([-1, 1])
    f = np.zeros(d); f[2 + rng.integers(0, d-2)] = 3*rng.choice([-1, 1])
    return M(c + .3*rng.uniform(-1, 1, d), f + .3*rng.uniform(-1, 1, d), lam*np.exp(.5*rng.uniform(-1, 1)), rndO(d))
err = {}
def rec(n, e): err[n] = max(err.get(n, 0.), float(e))
def S(y, x, U): return np.column_stack([vv(y)] + [Dx(y, U[:, j]) for j in range(U.shape[1])] + [vv(x)])
for d in (4, 6, 8):
    p_ = (d-2)//2
    for trial in range(60):
        # product formula against composition
        g, h = letter(d, .1), letter(d, .1); x = rng.normal(size=d)
        gh = mul(g, h); rec("product formula", np.linalg.norm(gh(x) - g(h(x))))
        # path: letters e_1..e_n of size r
        r = 1e-2; n = 9
        L = [letter(d, r) for _ in range(n)]
        y0 = 3*np.eye(d)[2] + .3*rng.uniform(-1, 1, d)          # far from all p's
        ys = [y0]
        for e in L: ys.append(e.inv()(ys[-1]))
        xs = [None]*(n+1); xs[n-1] = L[n-1].p
        for i in range(n-2, -1, -1): xs[i] = L[i](xs[i+1])
        for i in range(0, n-1):
            for i2 in range(i+1, min(n, i+6)):
                gg = prod(L[i:i2])
                rec("(3.3) |y_i'-q|/r^{i'-i}", np.linalg.norm(ys[i2]-gg.q)/r**(i2-i))
                rec("(3.3) |x_i-p|/r^{i'-i}", np.linalg.norm(xs[i]-gg.p)/r**(i2-i))
        # planes along the orbit
        for j in (p_, p_+1):
            U = [None]*n; U[n-1] = orth(rng.normal(size=(d, j)))
            for i in range(n-2, -1, -1): U[i] = L[i].oo(ys[i+1])@U[i+1]
            for i in range(n-1):
                a = R(xs[i]-ys[i])@U[i]; b = L[i].oo(xs[i+1])@R(xs[i+1]-ys[i+1])@U[i+1]
                rec("(4.2) first formula", dist(a, b))
                for i2 in range(i+1, min(n, i+6)):      # r^6=1e-12; beyond this only rounding errors are seen
                    gg = prod(L[i:i2])
                    rec("(4.3) d(U_i^x,O_g U_i')/r^{i'-i}", dist(a, gg.O@U[i2])/r**(i2-i))
        # 7.3: |(g^{-1})'(y)| with g = l m R
        l, m, RR = prod(L[:3]), prod(L[3:6]), prod(L[6:])
        g = mul(mul(l, m), RR); yy = l.inv()(y0)
        lhs = g.inv().abl(y0)
        rhs = l.inv().abl(y0)*RR.lam*m.abl(RR.p)/((yy-m(RR.p))@(yy-m(RR.p)))
        rec("7.3 |(g^-1)'(y)| rel.", abs(lhs/rhs-1))
        # kernel identity |g'(x)||g(x)-y|^{-2} = |(g^{-1})'(y)||x-g^{-1}(y)|^{-2}
        x = rng.normal(size=d); g1 = letter(d, .3)
        rec("kernel identity rel.", abs(g1.abl(x)/((g1(x)-y0)@(g1(x)-y0))/(g1.inv().abl(y0)/((x-g1.inv()(y0))@(x-g1.inv()(y0))))-1))
        # phase: |y'-m(x)|^{-2s} = |y'-p_m|^{-2s}(e^{2iT lam E}+O(lam+T lam^2))
        for lam in (1e-3, 1e-5):
            mm = M(m.p, m.q, lam, m.O); x = RR.p; T = .1/lam; s = .7+1j*T
            E = J(yy-mm.p)@(mm.O@J(x-mm.q))
            q1 = ((yy-mm(x))@(yy-mm(x)))**(-s)/((yy-mm.p)@(yy-mm.p))**(-s)
            rec("7.3 phase error/(lam+T lam^2)", abs(q1-np.exp(2j*T*lam*E))/(lam+T*lam**2))
        # (3.9) with k=3 blocks; all parts contracting with factor tau
        for tau in (1e-3, 1e-4):
            a = [letter(d, tau) for _ in range(4)]; b = [letter(d, tau) for _ in range(3)]
            m9 = prod([a[0], b[0], a[1], b[1], a[2], b[2], a[3]])
            X = np.eye(d); sig = tau**3*np.prod([t.lam for t in a])
            for hh in range(3):
                e1 = b[hh].p-a[hh].q; e2 = b[hh].q-a[hh+1].p
                X = X@a[hh].O@(R(e1)@b[hh].O@R(e2))*(b[hh].lam/tau/(e1@e1)/(e2@e2))
            rec("(3.9) error/tau", np.linalg.norm(m9.lam*m9.O/sig-X@a[3].O, 2)/np.linalg.norm(X, 2)/tau)
            rec("(3.9) |p_m-p_a0|/tau", np.linalg.norm(m9.p-a[0].p)/tau)
            rec("(3.9) |q_m-q_ak|/tau", np.linalg.norm(m9.q-a[3].q)/tau)
for k, e in err.items(): print(f"{k:40s} {e:.3e}")
