"""Checks for NOTE-GAP-EVEN-DIMENSIONS.md. Usage: python3 check_even.py d   (d = 2p+2 = 4, 6, 8)
Part 1: exact identities with random data in floating-point arithmetic.
Part 2: inequalities between exponents in rational arithmetic, 1 <= p <= 60.
This is only a protection against misprints; it proves nothing."""
import sys
import numpy as np
rng = np.random.default_rng(402)
d = int(sys.argv[1]) if len(sys.argv) > 1 else 6
p_ = (d - 2)//2

def v(x): return np.concatenate([x, [x @ x, 1.0]])
def B(a, b): return a[-2]*b[-1] + b[-2]*a[-1] - 2*a[:-2] @ b[:-2]
def D(x, h): return np.concatenate([h, [2*x @ h, 0.0]])
def J(z): return z/(z @ z)
def R(z): return np.eye(d) - 2*np.outer(z, z)/(z @ z)
def orth(A): return np.linalg.qr(A)[0]
def proj(A): Q = orth(A); return Q @ Q.T
def dist(A, C): return np.linalg.norm(proj(A) - proj(C), 2)
o = np.concatenate([np.zeros(d), [1.0, 0.0]])

class G:
    """g(x) = p + lam*O*J(x-q)"""
    def __init__(s, p=None, q=None, lam=None, O=None):
        s.p = rng.normal(size=d) if p is None else p
        s.q = rng.normal(size=d) if q is None else q
        s.lam = np.exp(rng.normal()) if lam is None else lam
        s.O = np.linalg.qr(rng.normal(size=(d, d)))[0] if O is None else O
    def __call__(s, x): return s.p + s.lam*s.O @ J(x - s.q)
    def inv(s): return G(s.q, s.p, s.lam, s.O.T)
    def der(s, x): return s.lam*s.O @ R(x - s.q)/((x - s.q) @ (x - s.q))
    def oo(s, y): return s.O @ R(y - s.q)
    def tilde(s):
        """linear map with tilde v(x) = |g'(x)|^{-1} v(g x)"""
        X = [rng.normal(size=d) for _ in range(d + 2)]
        A = np.array([v(x) for x in X]).T
        C = np.array([v(s(x))*((x - s.q) @ (x - s.q))/s.lam for x in X]).T
        return C @ np.linalg.inv(A)

def S(y, x, U):
    return np.column_stack([v(y)] + [D(y, U[:, j]) for j in range(U.shape[1])] + [v(x)])

err = {}
def rec(name, e): err[name] = max(err.get(name, 0.0), float(e))

for _ in range(200):
    g = G(); x, y, y1 = (rng.normal(size=d) for _ in range(3))
    gt = g.tilde()
    j = rng.integers(1, d)
    U = orth(rng.normal(size=(d, j)))
    rec("B(v,v)=|x-y|^2", abs(B(v(x), v(y)) - (x - y) @ (x - y)))
    rec("(1.2) S(y,x;U)=S(x,y;R U)", dist(S(y, x, U), S(x, y, R(x - y) @ U)))
    rec("(1.2) g~S(y,x;U)", dist(gt @ S(y, x, U), S(g(y), g(x), g.oo(y) @ U)))
    rec("R o(g,y)U = o(g,x) R U", dist(R(g(x) - g(y)) @ g.oo(y) @ U, g.oo(x) @ R(x - y) @ U))
    z = J(x - y); z2 = J(y1 - y)
    rec("|z|^2 v(x)=...", np.linalg.norm((z @ z)*v(x) - (z @ z)*v(y) - D(y, z) - o))
    rec("(1.5)", np.linalg.norm((z @ z)*v(x) - (z2 @ z2)*v(y1) - (z @ z - z2 @ z2)*v(y) - D(y, z - z2)))
    e = z - z2
    rec("R R = R R_e (Lemma 1.2)", np.linalg.norm(R(x - y1) @ R(x - y) - R(y1 - y) @ R(e)))
    # Lemma 1.2 (ii),(iii): if e in N or e orthogonal to N then R_e N = N and x lies in the sphere
    for l in (p_, p_ + 1):
        N = orth(np.column_stack([e] + [rng.normal(size=d) for _ in range(l - 1)]))
        Sig = np.column_stack([v(y)] + [D(y, N[:, i]) for i in range(l)] + [v(y1)])
        rec("Lemma 1.2(ii) x in Sigma", np.linalg.norm(v(x) - proj(Sig) @ v(x)))
        rec("Lemma 1.2(ii) planes", dist(R(x - y) @ N, R(x - y1) @ R(y1 - y) @ N))
        Np = orth(np.column_stack([N, rng.normal(size=(d, d - l))]))[:, l:]
        rec("Lemma 1.2(iii) planes", dist(R(x - y) @ Np, R(x - y1) @ R(y1 - y) @ Np))
    # chords: a = J(y-p)-J(yb-p), phase identity
    m = G(lam=1e-4)
    y0, x0 = rng.normal(size=d), rng.normal(size=d)
    lhs = (y0 - m(x0)) @ (y0 - m(x0))/((y0 - m.p) @ (y0 - m.p))
    E = J(y0 - m.p) @ (m.O @ J(x0 - m.q))
    exact = 1 - 2*m.lam*E + m.lam**2*(J(x0 - m.q) @ J(x0 - m.q))*(J(y0 - m.p) @ J(y0 - m.p))*((y0 - m.p) @ (y0 - m.p))
    rec("|y-m(x)|^2 (phase)", abs(lhs - (1 - 2*m.lam*E + m.lam**2*(J(x0 - m.q) @ J(x0 - m.q))/((y0 - m.p) @ (y0 - m.p)))))
    # (3.9): product formula for m = a0 b a1 with b very contracting
    a0, a1 = G(), G()
    b = G()
    f = lambda t: a0(b(a1(t)))
    # lam*O of the product: derivative formula f'(x)= lam O R_{x-q}/|x-q|^2
    q = a1.inv()(b.inv()(a0.q)); 
    t = rng.normal(size=d)
    A = a0.der(b(a1(t))) @ b.der(a1(t)) @ a1.der(t)
    lamO = A @ R(t - q)*((t - q) @ (t - q))
    Z = b.lam*R(b.p - a0.q) @ b.O @ R(b.q - a1.p)/(((b.p - a0.q) @ (b.p - a0.q))*((b.q - a1.p) @ (b.q - a1.p)))
    b2 = G(b.p, b.q, 1e-9, b.O)
    q2 = a1.inv()(b2.inv()(a0.q))
    A2 = a0.der(b2(a1(t))) @ b2.der(a1(t)) @ a1.der(t)
    lamO2 = A2 @ R(t - q2)*((t - q2) @ (t - q2))
    Z2 = 1e-9*R(b.p - a0.q) @ b.O @ R(b.q - a1.p)/(((b.p - a0.q) @ (b.p - a0.q))*((b.q - a1.p) @ (b.q - a1.p)))
    pred = a0.lam*a1.lam*a0.O @ Z2 @ a1.O
    rec("(3.9), rel. error O(tau), tau=1e-9", np.linalg.norm(lamO2 - pred)/np.linalg.norm(pred)*0.001)

# (4.2),(4.3): planes along an orbit
for _ in range(50):
    r = 1e-2
    letters = []
    for i in range(4):
        letters.append(G(p=rng.uniform(-1, 1, d) + 6*np.eye(d)[rng.integers(0, 2)], q=rng.uniform(-1, 1, d) - 6*np.eye(d)[rng.integers(0, 2)], lam=r*30))
    xs = [None]*5; ys = [None]*5
    xs[4] = rng.uniform(-1, 1, d) + 6*np.eye(d)[2]
    ys[4] = None
    y0 = rng.uniform(-1, 1, d) - 6*np.eye(d)[3]
    ys[0] = y0
    for i in range(4): ys[i + 1] = letters[i].inv()(ys[i])
    for i in range(3, -1, -1): xs[i] = letters[i](xs[i + 1])
    U = orth(rng.normal(size=(d, p_ + 1)))
    cur = U
    for i in range(3, -1, -1):
        new = letters[i].oo(ys[i + 1]) @ cur
        rec("(4.2)", dist(R(xs[i] - ys[i]) @ new, letters[i].oo(xs[i + 1]) @ R(xs[i + 1] - ys[i + 1]) @ cur))
        cur = new
    Og = None
    # O_g for the product, from the derivative at x_4
    A = np.eye(d)
    for i in range(3, -1, -1): A = letters[i].der(xs[i + 1]) if i == 3 else letters[i].der(xs[i + 1]) @ A
    qg = letters[0].q
    for i in range(1, 4): qg = letters[i].inv()(qg)
    O = A/np.linalg.norm(A, 2) @ R(xs[4] - qg)
    rec("(4.3) d(U_0^x, O_g U_4) (small, not 0)", dist(R(xs[0] - ys[0]) @ cur, O @ U))

# (6.2a): r in B up to eps, r orthogonal to g up to eps, |P_B P_g| >= sigma  =>  d(r, B-g) <= 3 eps/sigma
def nearly(Q, eps):
    """a subspace with distance about eps from the one spanned by the orthonormal columns Q"""
    return orth(Q + eps*rng.normal(size=Q.shape)/np.sqrt(Q.size))
worst = 0.0; cnt = 0
for _ in range(4000):
    Bq = orth(rng.normal(size=(d, p_ + 1)))
    f0 = Bq @ rng.normal(size=p_ + 1); f0 /= np.linalg.norm(f0)
    perp = orth(np.column_stack([f0, Bq]))[:, 1:p_ + 1]              # f0-complement in B
    r0 = nearly(perp, 10.0**rng.uniform(-6, -2))
    # g: a p-plane that contains a vector close to f0 and other vectors nearly orthogonal to r0
    comp = np.linalg.svd(r0.T)[2][p_:].T                             # orthogonal complement of r0
    G_ = [comp @ (comp.T @ (np.cos(a_)*f0) + np.sin(a_)*rng.normal(size=d - p_)/2) for a_ in [rng.uniform(0, 1.5)]]
    G_ += [comp @ rng.normal(size=d - p_) for _ in range(p_ - 1)]
    g_ = nearly(orth(np.column_stack(G_)), 10.0**rng.uniform(-6, -2))
    PB, Pg, Pr = proj(Bq), proj(g_), proj(r0)
    sig = np.linalg.norm(PB @ Pg, 2)
    eps = max(np.linalg.norm((np.eye(d) - PB) @ Pr, 2), np.linalg.norm(Pg @ Pr, 2))
    if eps > sig/2: continue
    ww = np.linalg.svd(PB @ g_)                                      # f maximises |P_B f| on g
    f = g_ @ ww[2][0]; h_ = PB @ f; h_ /= np.linalg.norm(h_)
    K_ = orth(np.column_stack([h_, Bq]))[:, 1:p_ + 1]
    worst = max(worst, dist(r0, K_)*sig/(3*eps)); cnt += 1
print(f"(6.2a): max of d*sigma/(3 eps) over {cnt} samples (must be <= 1): {worst:.3f}")

# Lemma 5.4, Step 3: p-planes contained in P and in P' up to eps are within C eps/d(P,P') of P cap f^perp
worst = 0.0
for _ in range(2000):
    P0 = orth(rng.normal(size=(d, p_ + 1)))
    P1 = nearly(P0, 10.0**rng.uniform(-3, 0))
    D_ = dist(P0, P1); eps = D_*10.0**rng.uniform(-4, -1)
    uu, ss, vv = np.linalg.svd((np.eye(d) - proj(P1)) @ P0)
    f = P0 @ vv[0]
    K_ = orth(np.column_stack([f, P0]))[:, 1:p_ + 1]
    # candidate: the best common p-plane, perturbed
    m_ = np.linalg.eigh(proj(P0) + proj(P1))[1][:, -p_:]
    n_ = nearly(m_, eps)
    e_ = max(np.linalg.norm((np.eye(d) - proj(P0)) @ proj(n_), 2), np.linalg.norm((np.eye(d) - proj(P1)) @ proj(n_), 2))
    if e_ > 0.3*D_: continue
    worst = max(worst, dist(n_, K_)*D_/e_)
print(f"Lemma 5.4 Step 3: max of d(n, P cap f^perp)*d(P,P')/eps (bounded): {worst:.3f}")

for k_, e in err.items(): print(f"{k_:45s} {e:.2e}")

# Part 2: exponents. Everything is written as a power of rho = rho_*; larger exponent = smaller number.
from fractions import Fraction as F
def ok(name, cond):
    global allok
    if not cond: allok = False; print("FAILS:", name, "p =", p)
allok = True
for p in range(1, 61):
    for be in (F(1, 9), F(1, 90), F(1, 10**4)):
        dd = 2*p + 2
        o1 = F(1, 10**6)*be/p
        A = F(5, 4)**25; b1 = F(1, 10**5); b0 = b1/A
        om = F(1, 10**5)*b0*o1/(p + 1)
        h1 = 10*om; h = (p + 1)*h1                       # h_1 = rho^h1, h = rho^h
        rK = F(1, 200)*om                                # r = rho^(1/K_*), 1/K_* <= om/200
        for w in (b1, F(5, 4)*b1):                       # w = rho^w, both ends of the range of w_S
            C = F(1, 10**6)*h                            # room for constants
            # (3.1)
            ok("w^o1 <= h^1e4", w*o1 >= 10**4*h)
            ok("r^-1000d <= 1/h", 1000*dd*rK <= h)
            ok("r^K8 <= w^80", F(1, 1000) >= 80*w)
            ok("rho^(1/20) <= w^4000", F(1, 20) >= 4000*w)
            ok("h^(-100p/be) <= w^-1e-4", 100*p/be*h <= F(1, 10**4)*w)
            # 1.4
            ok("1.3a", be*w/4 > 2*o1*w + C)
            ok("1.3b", (F(4, 15)*be - 1001*o1)*w > be*w/10 + C and 1001*o1 < be/900)
            ok("1.3c", F(3, 4) - F(1, 100) > F(7, 10) and 2*rK <= w/100)
            # 1.5
            ok("1.4a", 2*o1*w > 4000*h + C)
            ok("1.4b", 2*o1*w - 4000*h > o1*w + C)
            ok("1.5", o1*w - 200*h > o1*w/2 + C and F(3, 20)*8 > 1)
            ok("1.6", be*w/10 > 2*o1*w + C and 2*F(4, 5) - 1 == F(4, 5)*F(3, 4))
            # Prop. 3.3
            ok("3.3", 9*om < h1 and h1 <= h)
            # Section 4
            ok("4.1", be*w/10 > be*w/20 + C and F(3, 4)*w > 0 and w - 2*rK >= F(2, 3)*w)
            ok("4.2 iii", F(7, 10)*be*w - o1*w - dd*rK > o1*w + C)
            ok("4.2 end", o1*w/2 > F(2, 5)*o1*w + C and F(2, 5)*o1*w - 2500*h > o1*w/7 + C)
            ok("4.3", be*w/2 - o1*w - 2500*h > be*w/5 + C)
            ok("4.3 use", F(1, 23) - F(12, 1000) > F(1, 40) and F(1, 40) >= w and F(7, 2)*w - 3*rK >= w)
            # 5.1, 5.2
            ok("(i)", 2*h > h1 + C)
            ok("(ii)", 2*p/be*h <= w/1000)
            ok("frames orthogonal", F(1, 2) - 4*p/be*h > F(1, 3) + C)
            ok("5.1b", F(1, 50) + F(1, 50) < F(1, 21) and be*w/50 > 2*h and F(2, 5)*w - w/1000 > w/4 + C)
            ok("5.2", w/4 > w/5 + C and be*w/50 > be*w/60 + C)
            ok("5.3", F(1, 2) - 4*w > F(1, 3) and 2*(2*p/be*h + F(6, 5)*w) < 4*w and F(1, 3) > F(1, 4) + C and o1*w > h1 + C)
            # 5.3
            ok("Step 1", F(1, 4) - 4*p/be*h > F(1, 5) + C)
            ok("Step 2", o1*w/7 > 40*h + 8*h + 3*h and w/4 > 0)
            ok("Step 3", 16 - 15 > 0 and 40 - 32 > 0 and F(1, 6) >= 60*w and 60*F(1, 3) == 20 and 20 > 6)
            ok("Step 4", (2*p + 3)*h1 <= 3*h and F(1, 5) - 2*p/be*h - F(5, 4)*w > F(1, 6) + C
               and 15*h - 8*h > 3*h + C and o1*w/7 - 8*h > 3*h + C and h + 16*h < 18*h - C and F(1, 6)*F(2, 3) == F(1, 9))
            ok("Step 5", 19*p/be*h <= w/1000 and F(1, 9) - 4*w > F(1, 10) + C and 2*(F(6, 5)*w + 19*p/be*h) < 4*w
               and F(1, 9) - 2*w > F(1, 10) and F(1, 4) > 30*w and 60*F(2, 3) == 40 and 80 > 60)
            # 5.4 - 5.7
            ok("refined measure", h + 18*h + h < 21*h)
            ok("5.5c", 100*h + C < 150*h and 16 < 150 and 30 > 25 and F(1, 10) >= 60*w and 18*h + C < 100*h)
            ok("5.6 Hoelder", 3*60 + 300 < 481 and 481*h + C < 482*h and 482 + 300 < 783 and 783 + 300 == 1083 and 1083*h + C < 2000*h)
            ok("5.6 other", be*w - 600*h > 482*h + C and o1*w - 600*h > 482*h + C and F(25, 2) - 1 > 11 and 60 > 50)
            ok("5.7", 3*be*w - 4000*h > be*w + C and F(7, 2)*w - 2*rK > F(10, 3)*w)
            ok("5.8", 50*h > 45*h + C)
            ok("5.9", o1*w - 2500*h > o1*w/2 + C and be/(100*p) > o1 and 3 - F(6, 5) - F(1, 100) > F(3, 2) and F(1, 10) - F(6, 5)*w - w/100 > F(3, 2)*w)
            ok("5.10", o1*w - 2000*h > o1*w/2 + C and F(1, 2) - w/100 > F(7, 2)*w and F(7, 2) > F(6, 5) and h1 + 2*h < o1*w)
            ok("5.11", F(1, 11)/2 == F(1, 22) and F(1, 22) > F(1, 23) + C and F(1, 10) > F(1, 11) + C and F(1, 11) >= 8*w)
        # Section 6, scale K, w = w_1, w0
        w = b1; w0 = b0
        ok("w0^o1 <= h^1e4", w0*o1 >= 10**4*h)
        ok("w^(1/22) <= w0^12", w/22 >= 12*w0)
        ok("neglected sets", all(c*x > 22*h + C for c in (o1/100, be/100) for x in (w, w0)))
        ok("5/4 powers", F(4, 5)**25*w == w0)
        ok("(6.2a) in (B2)", F(1, 7) - F(1, 16) > F(1, 22) and w/22 >= 6*w0)
        ok("(B2) measure", o1*w0/7 - h > o1*w0/8 + C and p*h1 < h)
        ok("Case 3.1", w/7 > 6*w0)
        ok("Case 3.2", w/19 > 6*w0 and F(1, 18) > F(1, 19) and F(1, 4) > F(1, 18))
        ok("Case 2", F(3, 4)*o1*w > o1*w0/9 + C)
        ok("(6.1)", o1*w0/9 > 0)
    k = p                                                # here p plays the role of k >= 1
    ok("splitting", (2*k - 1)*18 <= 60*k <= 100*k - 40 and 2*k*18*3 <= 10**4*k - 3 - 40)
for dd in range(1, 123):
    p = 0
    ok("Lemma 2.4", 14*dd + 21 < 40*(dd + 1))
print("Part 2: all inequalities hold for 1 <= p <= 60:", allok)
