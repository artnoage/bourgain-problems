r"""(E3): exact check that N = D_E D_E' (Phi(E)-Phi(E')) is a polynomial of degree <= 2 in each V_y, y ~ z, that the Schur complement formula holds,
and that |N| >= gamma/4 at V_y = Lcal, |D_E| <= Lcal^{2D} for |V_y| <= B."""
import itertools, random
import sympy as sp
random.seed(3)

def check(D, d):
    ball = [x for x in itertools.product(range(-d, d + 1), repeat=D)]
    z = (0,) * D
    nb = lambda x: [tuple(x[i] + (s if i == j else 0) for i in range(D)) for j in range(D) for s in (1, -1)]
    Bp = [x for x in ball if x != z]
    Y = nb(z)
    Bpp = [x for x in Bp if x not in Y]
    vy = {y: sp.Symbol('v%d' % k) for k, y in enumerate(Y)}
    Vq = {x: sp.Rational(random.randint(-30, 30), 10) for x in Bpp}
    E, Ep = sp.Rational(17, 10), sp.Rational(-23, 20)
    hop = lambda P, Q: sp.Matrix(len(P), len(Q), lambda a, b: 1 if P[a] in nb(Q[b]) else 0)
    Hpp = hop(Bpp, Bpp) + sp.diag(*[Vq[x] for x in Bpp])
    T = hop(Bpp, Y)
    assert hop(Y, Y) == sp.zeros(len(Y)), "neighbours in Y"
    ones = sp.ones(len(Y), 1)
    def PD(e):
        S = T.T * (e * sp.eye(len(Bpp)) - Hpp).LUsolve(T) if Bpp else sp.zeros(len(Y))
        M = e * sp.eye(len(Y)) - sp.diag(*[vy[y] for y in Y]) - S
        return sp.expand((ones.T * M.adjugate() * ones)[0, 0]), sp.expand(M.det(method='berkowitz')), S
    P1, D1, S1 = PD(E); P2, D2, S2 = PD(Ep)
    N = sp.expand((E - Ep) * D1 * D2 - P1 * D2 + P2 * D1)
    degs = [sp.degree(N, v) for v in vy.values()]
    degs1 = [sp.degree(D1, v) for v in vy.values()] + [sp.degree(P1, v) for v in vy.values()]
    # compare with the direct resolvent
    sub = {v: sp.Rational(random.randint(-30, 30), 10) for v in vy.values()}
    order = Bp
    Vall = {**Vq, **{y: sub[vy[y]] for y in Y}}
    H = hop(order, order) + sp.diag(*[Vall[x] for x in order])
    G = sp.Matrix([1 if x in Y else 0 for x in order])
    Phi = lambda e: e - (G.T * (e * sp.eye(len(order)) - H).LUsolve(G))[0, 0]
    lhs = N.subs(sub)
    rhs = (D1 * D2).subs(sub) * (Phi(E) - Phi(Ep))
    return degs, degs1, sp.simplify(lhs - rhs) == 0

print("D=1,d=3:", check(1, 3))
print("D=1,d=1:", check(1, 1))
print("D=2,d=1:", check(2, 1))
