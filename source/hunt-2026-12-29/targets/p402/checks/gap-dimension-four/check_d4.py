"""Checks of the exact identities used in NOTE-GAP-DIMENSION-FOUR.md (d=4), with random data.
This is only a protection against misprints; it proves nothing."""
import numpy as np
rng = np.random.default_rng(402)
d = 4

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
    j = rng.integers(1, 4)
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
    for l in (1, 2):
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
    U = orth(rng.normal(size=(d, 2)))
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

for k_, e in err.items(): print(f"{k_:45s} {e:.2e}")

# exponents
from fractions import Fraction as F
import math
A = F(5, 4)**25
print("A =", float(A), " A/22 =", float(A/22))
b1 = F(1, 10**5)
print("80*(5/4)*b1 <= 1/1000:", 80*F(5, 4)*b1 <= F(1, 1000), "  4000*(5/4)*b1 <= 1/20:", 4000*F(5, 4)*b1 <= F(1, 20))
print("1001*1e-6 < 1/900:", F(1001, 10**6) < F(1, 900), "  4/15-1001e-6 > 1/10:", F(4, 15) - F(1001, 10**6) > F(1, 10))
print("Chebyshev in Lemma 5.1(b): 1/50+1/50 < 1/21:", F(2, 50) < F(1, 21))
print("Lemma 4.2, union: 2/5-1/4 > 1/7:", F(2, 5) - F(1, 4) > F(1, 7))
print("Lemma 5.6: 3*60+300 =", 3*60 + 300, " +1+1+300+1 =", 3*60 + 300 + 3 + 300, " +300 =", 3*60 + 600 + 3 + 300)
print("(B2): 1/7-1/16 > 1/22:", F(1, 7) - F(1, 16) > F(1, 22), " A/22>12:", A/22 > 12)
print("Lemma 5.11: 1/23-12/1000 > 1/40:", F(1, 23) - F(12, 1000) > F(1, 40))
print("Lemma 2.4: 14d+21 < 40(d+1), d=1..10:", all(14*dd + 21 < 40*(dd + 1) for dd in range(1, 11)))
print("splitting: 60k <= 100k-40, k>=1; 36k-18 <= 60k:", all(36*k - 18 <= 60*k <= 100*k - 40 for k in range(1, 100)))
