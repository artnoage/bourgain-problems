"""Exact symbolic checks of the algebra in 7.2, 7.9(b), 7.10 (own derivation, explicit bases, sympy).
Conventions: X(e,e') = e^* X e' ; matrix entry X[i,j] = X(basis_i, basis_j).  Conjugates are independent symbols."""
import sympy as sp

def ok(name, cond):
    print(("OK   " if cond else "FAIL ") + name)

# ---------------------------------------------------------------- 7.9(b): identity in sigma
s, phi, pi2 = sp.symbols('sigma phi pi2')
z = sp.Matrix(3, 3, lambda i, j: sp.Symbol('z%d%d' % (i, j)))   # basis (v_xi, f_1, f_*), b f_1 = 1, b f_* = 0, z already minus delta_3 G
S = z.copy()
S[0, 0] += phi*s**2 + pi2*s
S[0, 1] += s
S[1, 0] += s
eqs = []
for r in [(0, 1), (0, 2), (1, 2)]:
    for c in [(0, 1), (0, 2), (1, 2)]:
        m = sp.expand(S[r[0], c[0]]*S[r[1], c[1]] - S[r[0], c[1]]*S[r[1], c[0]])
        eqs += [e for e in sp.Poly(m, s).all_coeffs() if e != 0]
sol = {z[2, 2]: 0, z[1, 2]: 0, z[2, 1]: 0, z[0, 2]: 0, z[2, 0]: 0, z[1, 1]: 1/phi,
       z[0, 0]: phi*z[0, 1]*z[1, 0], pi2: phi*(z[0, 1] + z[1, 0])}
ok("7.9(b): the claimed solution satisfies all 2x2 minors identically in sigma", all(sp.simplify(e.subs(sol)) == 0 for e in eqs))
# uniqueness: Groebner basis with phi*phiinv=1
pinv = sp.Symbol('pinv')
gb = sp.groebner(eqs + [phi*pinv - 1], *list(z), pi2, phi, pinv, order='grevlex')
targets = [z[2, 2], z[1, 2], z[2, 1], z[0, 2], z[2, 0], phi*z[1, 1] - 1, z[0, 0] - phi*z[0, 1]*z[1, 0], pi2 - phi*(z[0, 1] + z[1, 0])]
res = []
for t in targets:
    r = gb.reduce(sp.expand(t))[1]
    # membership in the radical: test t^k in ideal, k<=4
    k = 1
    while r != 0 and k < 4:
        k += 1
        r = gb.reduce(sp.expand(t**k))[1]
    res.append((str(t), r == 0, k))
ok("7.9(b): the solution is unique (radical membership): %s" % res, all(x[1] for x in res))

# ---------------------------------------------------------------- 7.9(b): last step
K = sp.Matrix(2, 2, lambda i, j: sp.Symbol('K%d%d' % (i, j)))
M = sp.Matrix([[1/phi, 0], [0, 0]]) + K
ok("7.9(b): det(phi^-1 b^*b + K) = 0  <=>  K_** = -phi det K", sp.simplify(phi*M.det() - (K[1, 1] + phi*K.det())) == 0)

# ---------------------------------------------------------------- 7.10
# basis (v, e0, f1, f*), v=(xi',0), e0=(xi0/|xi0|^2,0)
mu, h, c1b, c2, q, yvv = sp.symbols('mu h c1bar c2 q yvv')
Z = sp.Matrix([[yvv, c1b, 0, 0], [c2, q, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0]])
Phi3 = sp.zeros(4); Phi3[0, 1] = Phi3[1, 0] = 1; Phi3[1, 1] = h
A = (Z + mu*Phi3)[:3, :3]
ok("7.10(b): det of the (x,f_1) block = -y(xi',xi') for all mu", sp.expand(A.det() + yvv) == 0)
Z0 = Z.subs(yvv, 0)
ok("7.10(b): rank Z_0 = 2", Z0.rank() == 2)
eL = sp.Matrix([1, 0, -c1b, 0])      # conjugate of the coordinates of v - c' f_1
eR = sp.Matrix([1, 0, -c2, 0])
ok("7.10(b): left/right kernels", sp.simplify(eL.T*Z0) == sp.zeros(1, 4) and sp.simplify(Z0*eR) == sp.zeros(4, 1))
KK = sp.zeros(4); KK[2:, 2:] = K
Zd = Z0.subs({c1b: 0, c2: 0}) + KK
ok("7.10(d): 3x3 determinant = q det K - K_**", sp.expand(Zd[1:, 1:].det() - (q*K.det() - K[1, 1])) == 0)

# first order of the Schur complement of Z_0+eps X = X on K_L x K_R (7.1), generic X
eps = sp.Symbol('eps')
X = sp.Matrix(4, 4, lambda i, j: sp.Symbol('x%d%d' % (i, j)))
Y = Z0 + eps*X
P = Y[1:3, 1:3]
rows, cols = [0, 3], [0, 3]
Sch = sp.zeros(2)
Pinv = P.adjugate()/P.det()
for a, i in enumerate(rows):
    for b, j in enumerate(cols):
        val = Y[i, j] - (Y[i, 1:3]*Pinv*Y[1:3, j])[0]
        Sch[a, b] = sp.simplify(sp.diff(val, eps).subs(eps, 0))
kl = [eL, sp.Matrix([0, 0, 0, 1])]
kr = [eR, sp.Matrix([0, 0, 0, 1])]
ok("(7.1) in 7.10: first order Schur complement = X on K_L x K_R",
   all(sp.expand(Sch[a, b] - (kl[a].T*X*kr[b])[0]) == 0 for a in range(2) for b in range(2)))

# ---------------------------------------------------------------- xi0^* adj(X) xi0 = X(eta,eta), eta = J conj(xi0)
X2 = sp.Matrix(2, 2, lambda i, j: sp.Symbol('w%d%d' % (i, j)))
a, b, ab, bb = sp.symbols('a b abar bbar')
xi, xib = sp.Matrix([a, b]), sp.Matrix([ab, bb])
eta, etab = sp.Matrix([bb, -ab]), sp.Matrix([b, -a])
ok("2x2: xi^* adj(X) xi = X(eta,eta), eta orthogonal to xi",
   sp.expand((xib.T*X2.adjugate()*xi)[0] - (etab.T*X2*eta)[0]) == 0 and sp.expand((xib.T*eta)[0]) == 0)

# ---------------------------------------------------------------- F_6 identity
tp, tm, pp, pm, p, pb = sp.symbols('tp tm pp pm p pbar')
T = sp.diag(tp, tm); PP = sp.Matrix([[pp, p], [pb, pm]])
t0, t1 = PP.trace(), (PP*T).trace()
F6 = t1**2 - t0*t1*T.trace() + t0**2*T.det()
ok("8.5: F_6 = -(tau_+ - tau_-)^2 P(f_+,f_+) P(f_-,f_-)", sp.expand(F6 + (tp - tm)**2*pp*pm) == 0)
