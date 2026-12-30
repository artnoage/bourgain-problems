"""Exact check of the differential identities used in NOTES-2b (own proofs).

Method: a density D(u, u_x, ...) (differential polynomial with arbitrary smooth functions f(u), V(rho))
integrates to zero on the circle iff its Euler operator (variational derivative) vanishes.
We verify  d/dt(density) - (claimed right side)  is a total x-derivative by checking that the Euler
operator is identically zero.  sympy, exact arithmetic.
"""
import sympy as sp

# ---------------------------------------------------------------------------
# jets
N = 14
u = sp.symbols('u0:%d' % N)          # u, u_x, u_xx, ...
f = sp.Function('f')


def Dx(expr, jets):
    """total x-derivative on a list of jet families"""
    out = 0
    for fam in jets:
        for j in range(len(fam) - 1):
            d = sp.diff(expr, fam[j])
            if d != 0:
                out += d * fam[j + 1]
    return sp.expand(out)


def Dxn(expr, jets, n):
    for _ in range(n):
        expr = Dx(expr, jets)
    return expr


def euler(expr, fam, jets, maxord):
    """variational derivative with respect to the family fam"""
    out = 0
    for j in range(maxord + 1):
        d = sp.diff(expr, fam[j])
        if d != 0:
            out += (-1) ** j * Dxn(sp.expand(d), jets, j)
    return sp.simplify(sp.expand(out.doit() if hasattr(out, 'doit') else out))


# ---------------------------------------------------------------------------
print("1. gKdV  u_t + u_xxx + f(u) u_x = 0")
jets = [u]
ut = -u[3] - f(u[0]) * u[1]
utj = [ut]
for j in range(1, 8):
    utj.append(Dx(utj[-1], jets))


def ddt(dens, maxord):
    return sp.expand(sum(sp.diff(dens, u[j]) * utj[j] for j in range(maxord + 1)))


f0 = f(u[0])
f1 = sp.diff(f0, u[0])
f2 = sp.diff(f0, u[0], 2)
f3 = sp.diff(f0, u[0], 3)

lhs = ddt(u[2] ** 2, 2)
rhs = -5 * f1 * u[1] * u[2] ** 2 + sp.Rational(1, 2) * f3 * u[1] ** 5
print("  d/dt int u_xx^2                :", euler(lhs - rhs, u, jets, 6) == 0)

lhs = ddt(f0 * u[1] ** 2, 1)
rhs = -3 * f1 * u[1] * u[2] ** 2 + sp.Rational(1, 4) * f3 * u[1] ** 5 - f0 * f1 * u[1] ** 3
print("  d/dt int f u_x^2               :", euler(lhs - rhs, u, jets, 6) == 0)

E = u[2] ** 2 - sp.Rational(5, 3) * f0 * u[1] ** 2
rhs = sp.Rational(1, 12) * f3 * u[1] ** 5 + sp.Rational(5, 3) * f0 * f1 * u[1] ** 3
print("  d/dt int (u_xx^2-(5/3) f u_x^2):", euler(ddt(E, 2) - rhs, u, jets, 6) == 0)

# k = 3, 4 : after the correction no term contains u_k^2 (highest order square)
for k in (3, 4):
    E = u[k] ** 2 - sp.Rational(2 * k + 1, 3) * f0 * u[k - 1] ** 2
    dE = ddt(E, k)
    # reduce modulo total derivatives so that no jet of order > k-1 remains, if possible
    expr = dE

    def reduce_top(expr, jets, kmin):
        """integrate by parts terms that are linear in the top jet"""
        for top in range(N - 2, kmin - 1, -1):
            while True:
                expr = sp.expand(expr)
                c1 = sp.diff(expr, u[top])
                if c1 == 0:
                    break
                deg = sp.degree(sp.Poly(expr, u[top]).as_expr(), u[top]) if expr.has(u[top]) else 0
                P = sp.Poly(expr, u[top])
                if P.degree() > 1:
                    break
                A = P.coeff_monomial(u[top])
                # A * u_top = A * D(u_{top-1});  A polynomial in u_{top-1}
                Q = sp.Poly(sp.expand(A), u[top - 1])
                prim = 0
                for (p,), c in Q.terms():
                    prim += c * u[top - 1] ** (p + 1) / (p + 1)
                expr = sp.expand(expr - Dx(sp.expand(prim), jets))
        return expr

    red = reduce_top(expr, jets, k)
    red = sp.expand(red)
    has_top = any(red.has(u[j]) for j in range(k, N))
    print("  k=%d: reduced d/dt E_k contains a jet of order >= k:" % k, has_top)
    if not has_top:
        # list monomials in the highest jet
        P = sp.Poly(red, *u[1:k])
        ms = set()
        for m, c in P.terms():
            ms.add(m)
        print("     monomials (exponents of u_1..u_%d):" % (k - 1), sorted(ms))

# ---------------------------------------------------------------------------
print("2. NLS  i u_t + u_xx = V(|u|^2) u   (one dimension, exact)")
a = sp.symbols('a0:%d' % N)      # u and jets
b = sp.symbols('b0:%d' % N)      # conjugate and jets
V = sp.Function('V')
G = sp.Function('G')
r = sp.symbols('r')
jets = [a, b]
rho = a[0] * b[0]


def V_(n):
    return sp.diff(V(r), r, n).subs(r, rho) if n else V(rho)


# use explicit chain rule: represent V^(n)(rho) by functions of rho
at = sp.I * (a[2] - V(rho) * a[0])
bt = -sp.I * (b[2] - V(rho) * b[0])
atj, btj = [at], [bt]
for j in range(1, 6):
    atj.append(Dx(atj[-1], jets))
    btj.append(Dx(btj[-1], jets))


def ddt2(dens, maxord):
    return sum(sp.diff(dens, a[j]) * atj[j] + sp.diff(dens, b[j]) * btj[j] for j in range(maxord + 1))


# To avoid an undetermined primitive G we test with explicit V: V = rho^m, m=1..4, and V = exp(c rho)
def test_V(Vexpr, name):
    global at, bt
    Vr = Vexpr.subs(r, rho)
    V1 = sp.diff(Vexpr, r).subs(r, rho)
    V2 = sp.diff(Vexpr, r, 2).subs(r, rho)
    Gexpr = sp.integrate(sp.expand(2 * Vexpr * sp.diff(Vexpr, r) * r), r)
    Gr = Gexpr.subs(r, rho)
    at_ = sp.expand(sp.I * (a[2] - Vr * a[0]))
    bt_ = sp.expand(-sp.I * (b[2] - Vr * b[0]))
    A, B = [at_], [bt_]
    for j in range(1, 6):
        A.append(Dx(A[-1], jets))
        B.append(Dx(B[-1], jets))

    def dt(dens, m):
        return sp.expand(sum(sp.diff(dens, a[j]) * A[j] + sp.diff(dens, b[j]) * B[j] for j in range(m + 1)))

    rx = Dx(rho, jets)
    rt = sp.expand(at_ * b[0] + a[0] * bt_)
    dens = sp.expand(at_ * bt_ - sp.Rational(1, 2) * V1 * rx ** 2 - Gr)
    rhs = sp.expand(2 * V1 * rt * a[1] * b[1] + sp.Rational(1, 2) * V2 * rt * rx ** 2)
    diff_ = sp.expand(dt(dens, 2) - rhs)
    e1 = euler(diff_, a, jets, 6)
    e2 = euler(diff_, b, jets, 6)
    print("   V =", name, ":", sp.simplify(e1) == 0 and sp.simplify(e2) == 0)


test_V(r, "rho (cubic)")
test_V(r ** 2, "rho^2 (quintic)")
test_V(r ** 3 - 2 * r, "rho^3-2rho")
test_V(-r, "-rho (focusing cubic)")
