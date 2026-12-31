"""Sanity checks (not part of the proof):
 (1) BO: E_m(u) = |L_u^m Pi u|^2 has zero derivative along u_t = H u_xx - (u^2)_x ; tame structure of leading term
 (2) KdV: S_m(u) = (-1)^{m+1} int v_{2m+2} from the Gardner recursion has zero derivative along u_t = -u_xxx + 6 u u_x
"""
import numpy as np, sympy as sp
rng = np.random.default_rng(1)

# ---------- (1) BO on trigonometric polynomials, exact convolution
def conv(a, b):  # dict convolution
    r = {}
    for k, x in a.items():
        for l, y in b.items():
            r[k+l] = r.get(k+l, 0)+x*y
    return r
def add(a, b, c=1.0):
    r = dict(a)
    for k, y in b.items():
        r[k] = r.get(k, 0)+c*y
    return r
def Pi(a): return {k: x for k, x in a.items() if k >= 0}
def D(a): return {k: k*x for k, x in a.items()}
def L(u, h): return add(D(h), Pi(conv(u, h)), -1.0)
def Em(u, m):
    h = Pi(u)
    for _ in range(m): h = L(u, h)
    return sum(abs(x)**2 for x in h.values())
def BO(u):
    # H d_x^2 : symbol i n|n| ;  -(u^2)_x : -i n
    r = {k: 1j*k*abs(k)*x for k, x in u.items()}
    return add(r, {k: 1j*k*x for k, x in conv(u, u).items()}, -1.0)
u = {}
for k in range(1, 5):
    c = (rng.normal()+1j*rng.normal())/k
    u[k] = c; u[-k] = np.conj(c)
v = BO(u)
for m in range(0, 5):
    s = 1e-5
    d = (Em(add(u, v, s), m)-Em(add(u, v, -s), m))/(2*s)
    vr = {k: (rng.normal()+1j*rng.normal()) for k in range(1, 5)}
    vr.update({-k: np.conj(vr[k]) for k in range(1, 5)})
    d2 = (Em(add(u, vr, s), m)-Em(add(u, vr, -s), m))/(2*s)
    print('BO m', m, 'E', Em(u, m), 'dE along BO', d, ' (random direction:', d2, ')')

# ---------- (2) KdV
x, t = sp.symbols('x t')
U = sp.Function('u')(x)
def rec(jmax):
    vs = [U, -sp.diff(U, x)]
    for j in range(2, jmax+1):
        vs.append(sp.expand(-sp.diff(vs[j-1], x)-sum(vs[i]*vs[j-2-i] for i in range(j-1))))
    return vs
vs = rec(8)
def EL(density):
    r = 0
    N = 12
    for k in range(N):
        r += (-1)**k*sp.diff(sp.diff(density, sp.Derivative(U, (x, k)) if k else U), x, k)
    return sp.expand(r)
for m in range(0, 4):
    S = sp.expand((-1)**(m+1)*vs[2*m+2])
    grad = EL(S)
    flow = -sp.diff(U, x, 3)+6*U*sp.diff(U, x)
    # int grad*flow dx = 0  <=> Euler-Lagrange derivative of grad*flow vanishes
    chk = sp.simplify(EL(sp.expand(grad*flow)))
    print('KdV m', m, ' gradient of S_m =', sp.nsimplify(grad) if m < 2 else '...', ' conserved:', chk == 0)
