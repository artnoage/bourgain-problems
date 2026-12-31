"""Section 14 of the paper: coins C in U(4) with V conj(C) V^{-1} = C. All eigenvalues of R(C) have even multiplicity, and the explicit coin (14.1) belongs to G.
No proof of a theorem uses this program; parts 1 to 3 are the calculation (14.2), exact in Q(i) (sympy). Written from the definitions, without the programs of the third audit.
 1. V is real and V^2 = -1; C is unitary, V conj(C) V^{-1} = C.
 2. F_C = XY det(1 - diag(wX, 1/X, wY, 1/Y) C); Disc_C = g2^3 - 27 g3^2, if Y is eliminated first and if X is eliminated first: Disc_C = w^4 D(w), deg D = 16, gcd(D, D') = 1.
 3. Two consequences, checked independently of the argument in the paper: for w /= 0 the quartic f = b^2 - 4ac has no point with f = f_X = f_w = 0 and no triple root.
 Parts 4 and 5 are illustrations in floating point: 4. dimension of the family, and together with the trivial phases;
 5. the operators a_n by time evolution, the eigenvalues of the partial sums R_N, and the critical points with their Hessians."""
import itertools
import sympy as sp
from sympy import I, Rational as Q, Matrix, eye, symbols, Poly, QQ_I

X, Y, w = symbols('X Y w')
V = Matrix([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]])            # V e_E = e_W, V e_W = -e_E, V e_N = e_S, V e_S = -e_N; order E, W, N, S
C = Matrix([[9 + 9*I, -9 + 9*I, 12 + 12*I, -12 + 12*I],
            [9 + 9*I, 9 - 9*I, 12 + 12*I, 12 - 12*I],
            [16*I, -16 + 8*I, -12*I, 12 - 6*I],
            [16 + 8*I, -16*I, -12 - 6*I, 12*I]])/30
zero = lambda M: all(sp.expand(x) == 0 for x in M)
print('1. V^2 = -1:', V*V == -eye(4), '  C C^* = 1:', zero(C*C.H - eye(4)), '  V conj(C) V^-1 = C:', zero(V*C.conjugate()*V.inv() - C),
      '  C V C^T = V:', zero(C*V*C.T - V), '  det C =', sp.expand(C.det()))


def minor(S):
    return sp.expand(C.extract(list(S), list(S)).det()) if S else sp.Integer(1)


# F_C from the expansion in principal minors, d = (wX, 1/X, wY, 1/Y)
d = [w*X, 1/X, w*Y, 1/Y]
F = sum((-1)**len(S)*minor(S)*X*Y*sp.prod([d[i] for i in S]) for n in range(5) for S in itertools.combinations(range(4), n))
F = Poly(sp.expand(F), X, Y, w, domain=QQ_I)
F2 = Poly(sp.expand(X*Y*(eye(4) - sp.diag(*d)*C).det(method='berkowitz')), X, Y, w, domain=QQ_I)
print('2. F_C from the minors = F_C from the determinant:', F == F2, '  degrees in X, Y, w:', F.degree(X), F.degree(Y), F.degree(w))


def disc(F, A, B):
    """eliminate A (F is quadratic in A): f = b^2 - 4ac is a quartic in B; g2, g3, Disc as in Section 11.1 of the paper"""
    P = Poly(F.as_expr(), A)
    a, b, c = P.coeff_monomial(A**2), P.coeff_monomial(A), P.coeff_monomial(1)
    f = Poly(sp.expand(b*b - 4*a*c), B)
    a0, a1, a2, a3, a4 = [sp.expand(f.coeff_monomial(B**k)*r) for k, r in ((4, 1), (3, Q(1, 4)), (2, Q(1, 6)), (1, Q(1, 4)), (0, 1))]
    g2 = Poly(sp.expand(a0*a4 - 4*a1*a3 + 3*a2**2), w, domain=QQ_I)
    g3 = Poly(sp.expand(Matrix([[a0, a1, a2], [a1, a2, a3], [a2, a3, a4]]).det()), w, domain=QQ_I)
    return f, g2, g3, g2**3 - 27*g3**2


fX, g2, g3, D1 = disc(F, Y, X)
fY, h2, h3, D2 = disc(F, X, Y)
print('   g2, g3, Disc do not depend on the order of the elimination:', g2 == h2, g3 == h3, D1 == D2, '  degrees:', g2.degree(), g3.degree(), D1.degree())
low = min(m[0] for m in D1.monoms())
D = Poly({(m[0] - low,): c for m, c in D1.terms()}, w, domain=QQ_I)
print('   Disc_C = w^%d D(w), deg D = %d, D(0) /= 0: %s, deg gcd(D, D\') = %d' % (low, D.degree(), D.eval(0) != 0, sp.gcd(D, D.diff(w)).degree()))
co = [sp.nsimplify(c/D.LC()) for c in D.all_coeffs()]
print('   D/lead: real:', all(sp.im(c) == 0 for c in co), '  palindromic:', co == co[::-1])
den = sp.ilcm(*[c.q for c in co])
print('   D/lead times', den, ':', [int(c*den) for c in co][:9], '... (palindromic)')

# 3. at a zero w0 of D the quartic f has a double root X0; common zeros of f, f_X, f_w, and of f, f_X, f_XX
f = Poly(fX.as_expr(), X, w, domain=QQ_I)
fx, fw = f.diff(X), f.diff(w)
Rs = Poly(sp.resultant(f.as_expr(), fx.as_expr(), X), w, domain=QQ_I)               # = const * a0 * Disc
print('3. Res_X(f, f_X) / (a0 Disc) is constant:', sp.rem(Rs, Poly(sp.expand(f.as_expr().coeff(X, 4)), w, domain=QQ_I)*D1).is_zero,
      Rs.degree() == D1.degree() + Poly(sp.expand(f.as_expr().coeff(X, 4)), w, domain=QQ_I).degree())
gb = sp.groebner([f.as_expr(), fx.as_expr(), fw.as_expr(), 1 - symbols('t')*w], symbols('t'), X, w, order='grevlex', domain=QQ_I)
print('   no common zero of f, f_X, f_w with w /= 0 (Groebner basis = [1]):', gb.exprs == [1])
gb = sp.groebner([f.as_expr(), fx.as_expr(), fx.diff(X).as_expr(), 1 - symbols('t')*w], symbols('t'), X, w, order='grevlex', domain=QQ_I)
print('   no triple root of f for w /= 0:', gb.exprs == [1])

# 4. dimension of the family and of its orbit under C -> e^{ia} D(k0) L C L^{-1}
import numpy as np
Vn = np.array(V.tolist(), float)
bas = []
for i in range(4):
    for j in range(i, 4):
        for u in ((1, 1j) if i < j else (1,)):
            H = np.zeros((4, 4), complex); H[i, j] += u; H[j, i] += np.conj(u) if i != j else 0; bas.append(1j*H)
real = lambda M: np.concatenate([M.real.ravel(), M.imag.ravel()])
con = np.array([real(Vn@b.conj()@Vn.T - b) for b in bas])                              # b in u(4) with V conj(b) V^{-1} = b
null = [v for v in np.linalg.svd(con.T)[2][np.linalg.matrix_rank(con.T):]]
Cn = np.array(C.evalf(30).tolist(), complex)
tang = [Cn@sum(c*b for c, b in zip(v, bas)) for v in null]
print('4. dimension of the family:', len(null), end='')
ph = [1j*Cn] + [1j*np.diag(v)@Cn for v in ([1, -1, 0, 0], [0, 0, 1, -1])] + [1j*(np.diag(e)@Cn - Cn@np.diag(e)) for e in np.eye(4)]
print(', dimension of the group of trivial phases at C:', np.linalg.matrix_rank(np.array([real(t) for t in ph]), tol=1e-9),
      ', of the family together with the trivial phases:', np.linalg.matrix_rank(np.array([real(t) for t in tang + ph]), tol=1e-9))

# 5. floating point: a_n by time evolution, R_N, commutation with phi -> V conj(phi); critical points
def returns(C, N):
    L = 2*N + 1; psi = np.zeros((L, L, 4, 4), complex); psi[N, N] = np.eye(4); out = []
    for n in range(N):
        psi = np.einsum('ij,xyjc->xyic', C, psi)
        psi = np.stack([np.roll(psi[:, :, i], s, axis=a) for i, (s, a) in enumerate(((1, 0), (-1, 0), (1, 1), (-1, 1)))], axis=2)
        out.append(psi[N, N].copy()); psi[N, N] = 0
    return out


a = returns(Cn, 120)
print('5. max |a_n V - V conj(a_n)|, n <= 120: %.1e' % max(abs(x@Vn - Vn@x.conj()).max() for x in a))
for N in (20, 60, 120): print('   eigenvalues of R_%d:' % N, np.round(np.linalg.eigvalsh(sum(x.conj().T@x for x in a[:N])), 10))
import mpmath as mp
mp.mp.dps = 40
rts = mp.polyroots([mp.mpf(c.p)/c.q for c in co], maxsteps=500, extraprec=400)
print('   zeros of D: number', len(rts), ', max | |w|-1 | = %s' % mp.nstr(max(abs(abs(r) - 1) for r in rts), 3),
      ', smallest distance of two zeros = %s' % mp.nstr(min(abs(r - s) for r, s in itertools.combinations(rts, 2)), 5))
print('   angles of the levels w:', [mp.nstr(t, 7) for t in sorted(mp.arg(r) for r in rts)])
nd = 0; word = []
for r in sorted(rts, key=mp.arg):
    z = mp.sqrt(r)
    fc = [sp.lambdify(w, f.as_expr().coeff(X, k), 'mpmath')(r) for k in range(4, -1, -1)]
    xs = mp.polyroots(fc, maxsteps=500, extraprec=400)
    i, j = min(itertools.combinations(range(4), 2), key=lambda p: abs(xs[p[0]] - xs[p[1]]))
    X0 = (xs[i] + xs[j])/2
    P = Poly(F.as_expr(), Y); A, B = [sp.lambdify((X, w), P.coeff_monomial(m), 'mpmath')(X0, r) for m in (Y**2, Y)]
    Y0 = -B/(2*A); k0 = [mp.arg(z*X0), mp.arg(z*Y0)]
    assert abs(abs(z*X0) - 1) < 1e-15 and abs(abs(z*Y0) - 1) < 1e-15
    def omega(k1, k2):                                                                  # eigenphase with e^{i omega} close to 1/z
        M = mp.diag([mp.expj(k1), mp.expj(-k1), mp.expj(k2), mp.expj(-k2)])*mp.matrix([[mp.mpc(str(sp.re(c).evalf(45)), str(sp.im(c).evalf(45))) for c in C.row(i)] for i in range(4)])
        E = mp.eig(M, left=False, right=False)
        e = min(E, key=lambda t: abs(t*z - 1)); return mp.arg(e*z)
    h = mp.mpf(10)**-8
    o = lambda s, t: omega(k0[0] + s*h, k0[1] + t*h)
    grad = [(o(1, 0) - o(-1, 0))/(2*h), (o(0, 1) - o(0, -1))/(2*h)]
    H = [[(o(1, 0) - 2*o(0, 0) + o(-1, 0))/h**2, (o(1, 1) - o(1, -1) - o(-1, 1) + o(-1, -1))/(4*h*h)], [0, (o(0, 1) - 2*o(0, 0) + o(0, -1))/h**2]]
    det = H[0][0]*H[1][1] - H[0][1]**2
    assert max(abs(g) for g in grad) < 1e-12 and abs(det) > 1e-6, (grad, det)
    nd += 1; word.append('e' if det > 0 else 's')
print('   real critical points (modulo (k,z) ~ (k+(pi,pi),-z)): %d, all with gradient < 1e-12 and a non-degenerate Hessian; word %s' % (nd, ''.join(word)))
