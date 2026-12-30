# Lemma 6: exact check of the identities in Steps 1, 2 and of the span statement (Step 3),
# and numerical size of the constants p_2, c_5, C_8 for Bernoulli laws.
import itertools, math, random
import numpy as np
import sympy as sp

# ---------- representation on P: basis z1^(2-i) z2^i * z1'^(2-j) z2'^j -------------
z1, z2, y1, y2 = sp.symbols('z1 z2 y1 y2')
B2 = [z1**2, z1*z2, z2**2]
B2p = [y1**2, y1*y2, y2**2]

def sym2(G):
    """matrix of f(z) -> f(G^T z) on quadratic forms, basis B2 (columns = images)"""
    a = G[0, 0]*z1 + G[1, 0]*z2      # (G^T z)_1
    b = G[0, 1]*z1 + G[1, 1]*z2      # (G^T z)_2
    M = sp.zeros(3, 3)
    for j, q in enumerate([a*a, a*b, b*b]):
        p = sp.Poly(sp.expand(q), z1, z2)
        M[0, j] = p.coeff_monomial(z1**2)
        M[1, j] = p.coeff_monomial(z1*z2)
        M[2, j] = p.coeff_monomial(z2**2)
    return M

def R(G, Gp):
    return sp.kronecker_product(sym2(G), sym2(Gp))

def dsym2(X):
    s = sp.symbols('s')
    M = sym2(sp.eye(2) + s*X)
    return M.applyfunc(lambda e: sp.diff(e, s).subs(s, 0))

def dR(X, Xp):
    I3 = sp.eye(3)
    return sp.kronecker_product(dsym2(X), I3) + sp.kronecker_product(I3, dsym2(Xp))

E = sp.Matrix([[0, 1], [0, 0]]); F = sp.Matrix([[0, 0], [1, 0]]); H = sp.Matrix([[1, 0], [0, -1]])
Z = sp.zeros(2, 2)

def A(e, v):
    return sp.Matrix([[e-v, -1], [1, 0]])

def comm(X, Y):
    return X*Y - Y*X

def check_identities(lam, lamp, a, b):
    Ra, Rb = R(A(lam, a), A(lamp, a)), R(A(lam, b), A(lamp, b))
    # representation property
    G1, G2 = A(lam, a), A(lam, b); G1p, G2p = A(lamp, a), A(lamp, b)
    assert R(G1, G1p)*R(G2, G2p) == R(G1*G2, G1p*G2p)
    Rbi = Rb.inv()
    l0 = dR(F, F)
    P0 = Rbi*Ra
    ex = sp.eye(9); term = sp.eye(9)
    for k in range(1, 6):
        term = term*((a-b)*l0)/k
        ex += term
    assert term == sp.zeros(9, 9)           # l0^5 = 0
    assert P0 == ex
    # logarithm is a finite sum
    N = P0-sp.eye(9); lg = sp.zeros(9, 9); pw = sp.eye(9)
    for k in range(1, 5):
        pw = pw*N
        lg += sp.Rational((-1)**(k+1), k)*pw
    assert pw*N == sp.zeros(9, 9)
    assert lg == (a-b)*l0
    l1 = Rb*l0*Rbi; l2 = Rb*l1*Rbi
    y, yp = lam-b, lamp-b
    assert l1 == -dR(E, E)
    assert l2 == dR(F+y*H-y**2*E, F+yp*H-yp**2*E)
    half = comm(l0-l2, l1)/2
    assert half == dR(y*E, yp*E)
    assert (lam-lamp)*dR(E, Z) == half+yp*l1
    assert (lamp-lam)*dR(Z, E) == half+y*l1
    assert dR(H, Z) == comm(dR(E, Z), l0)
    assert dR(F, Z) == comm(l0, dR(H, Z))/2
    assert dR(Z, H) == comm(dR(Z, E), l0)
    assert dR(Z, F) == comm(l0, dR(Z, H))/2
    # P_{-j} = R_b^j P_0 R_b^{-j}
    assert Rb*P0*Rbi == Ra*Rbi
    # ordered products (5.3)
    h = 6
    for _ in range(3):
        w = [random.choice([0, 1]) for _ in range(h)]       # 1 = letter a
        prod = sp.eye(9)
        for c in w:
            prod = (Ra if c else Rb)*prod
        lhs = Rbi**h*prod
        rhs = sp.eye(9)
        for k in range(h):
            if w[k]:
                rhs = (Rbi**(k+1)*Ra*Rb**k)*rhs
        assert lhs == rhs
    return True

for (lam, lamp, a, b) in [(sp.Rational(1, 3), sp.Rational(-7, 5), 0, 1), (sp.Rational(2, 7), sp.Rational(3, 7), 1, -1),
                          (0, sp.Rational(1, 100), 1, -1)]:
    print('identities', lam, lamp, a, b, check_identities(lam, lamp, a, b))

# span of products of the six operators = End(P)?
ops = [dR(E, Z), dR(F, Z), dR(H, Z), dR(Z, E), dR(Z, F), dR(Z, H)]
npops = [np.array(o.tolist(), dtype=float) for o in ops]
vecs = [np.eye(9)]; layer = [np.eye(9)]
rank = 1
for deg in range(1, 6):
    layer = [L@o for L in layer for o in npops]
    M = np.array([v.flatten() for v in vecs+layer])
    # keep a basis
    q = np.linalg.matrix_rank(M)
    print('span of products of degree <=', deg, ': dimension', q, 'of 81')
    vecs = vecs+layer
    if q == 81:
        break
    if len(layer) > 3000:
        layer = [layer[i] for i in np.random.permutation(len(layer))[:3000]]

# ---------- numerical constants: the functionals f -> f(A_lam(w)^T xi, A_lam'(w)^T xi') ------
def functional_matrix(lam, lamp, xi, xip, a, b, h):
    rows = []
    for w in itertools.product([a, b], repeat=h):
        u, v = xi.copy(), xip.copy()
        # A(w)^T xi = A(w_1)^T ... A(w_h)^T xi
        for s in reversed(w):
            u = np.array([(lam-s)*u[0]+u[1], -u[0]])
            v = np.array([(lamp-s)*v[0]+v[1], -v[0]])
        rows.append(np.kron([u[0]**2, u[0]*u[1], u[1]**2], [v[0]**2, v[0]*v[1], v[1]**2]))
    return np.array(rows)

rng = np.random.default_rng(1)
for (a, b) in [(0., 1.), (1., -1.), (3., -3.)]:
    for h in [4, 5, 6, 8, 10]:
        worst = 1e9
        for t in range(200):
            lam, lamp = rng.uniform(-max(abs(a), abs(b))-3, max(abs(a), abs(b))+3, 2)
            if abs(lam-lamp) < 0.5:
                continue
            th, thp = rng.uniform(0, math.pi, 2)
            M = functional_matrix(lam, lamp, np.array([math.cos(th), math.sin(th)]), np.array([math.cos(thp), math.sin(thp)]), a, b, h)
            s = np.linalg.svd(M, compute_uv=False)
            worst = min(worst, s[-1])
        print('letters', (a, b), 'h', h, 'smallest singular value over 200 random (lam,lam\',xi,xi\'), |lam-lam\'|>=1/2:', worst)

# dependence on gamma, worst xi = xi'
print('dependence on gamma = |lam-lam\'| (xi=xi\'), letters +-1, h=8')
prev = None
for e in range(1, 7):
    g = 10.0**(-e)
    worst = 1e9
    for t in range(60):
        lam = rng.uniform(-3, 3); th = rng.uniform(0, math.pi)
        xi = np.array([math.cos(th), math.sin(th)])
        M = functional_matrix(lam, lam+g, xi, xi, 1., -1., 8)
        s = np.linalg.svd(M, compute_uv=False)
        worst = min(worst, s[-1])
    print('gamma', g, 'worst singular value', worst, '' if prev is None else 'log10 ratio %.2f' % math.log10(prev/worst))
    prev = worst
