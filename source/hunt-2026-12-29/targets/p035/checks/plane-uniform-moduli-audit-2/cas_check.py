"""Independent CAS check of the identities of Sections 8-11 of NOTE-FLOWS-ARBITRARY-SLICES.md.

Strategy: work with a free jet of lambda(s,y): lambda is an arbitrary smooth function of y at one time,
and every s-derivative is replaced by means of the evolution equation. Then every identity becomes a rational
identity in the jet variables, which is checked by exact simplification.
"""
import sympy as sp

s = sp.symbols('s', positive=True)
NMAX = 9

# jets in y: symbols f_0, f_1, ... for f and its y-derivatives.
def jet(name, positive0=False, n=NMAX):
    out = [sp.Symbol(name + '0', positive=positive0)]
    out += [sp.Symbol(f'{name}{i}') for i in range(1, n + 1)]
    return out

c = jet('c', True)            # the function c = lambda^{-1/2}
al = jet('al', True)          # alpha
g = jet('g')                  # one coordinate of the relative slope g: p-hat = <xi,g> behaves in the same way
g2 = jet('gg')                # second coordinate
Qb = jet('Qb')                # delayed register Q-bar
u = jet('u')                  # u
N = sp.Symbol('N')
kap = sp.Symbol('kappa')
JETS = [c, al, g, g2, Qb, u]

class Overflow(Exception):
    pass

def dy(expr):
    """total y-derivative on the jet space"""
    res = 0
    for J in JETS:
        for i, v in enumerate(J):
            d = sp.diff(expr, v)
            if d != 0:
                if i + 1 >= len(J):
                    raise Overflow
                res += d * J[i + 1]
    return res

def dyk(expr, k):
    for _ in range(k):
        expr = dy(expr)
    return expr

lam = c[0] ** (-2)

# ---------- evolution equations in s ---------------------------------------------------------------
# lambda_s = (lambda^{1/2})''
lam_s = dyk(1 / c[0], 2)
# c = lambda^{-1/2}: c_s = -1/2 lambda^{-3/2} lambda_s
c_s = sp.simplify(-sp.Rational(1, 2) * c[0] ** 3 * lam_s)
assert sp.simplify(c_s - (sp.Rational(1, 2) * c[0] * c[2] - c[1] ** 2)) == 0
print('(1.1) ok')

def Rop_no_s(v):
    """(c v')' - 2 (c' v)'   -- the spatial part of R/s"""
    return dy(c[0] * dy(v)) - 2 * dy(c[1] * v)

al_s = Rop_no_s(al[0])
# G = alpha g solves the same equation: g_s from (alpha g)_s = Rop_no_s(alpha g)
def rel_slope_s(gj):
    G = al[0] * gj[0]
    return sp.expand(sp.simplify((Rop_no_s(G) - al_s * gj[0]) / al[0]))
g_s = rel_slope_s(g)
g2_s = rel_slope_s(g2)
Q = al[0] * (g[0] ** 2 + g2[0] ** 2)
# R[Qb] = N (Qb - Q), i.e. s( Rop_no_s(Qb) - Qb_s ) = N (Qb-Q)
Qb_s = Rop_no_s(Qb[0]) - N * (Qb[0] - Q) / s

def ds_sub(expr, u_s=None):
    """total s-derivative; all evolutions inserted. u_s must be given if u occurs."""
    res = sp.diff(expr, s)
    ev = [(c, c_s), (al, al_s), (g, g_s), (g2, g2_s), (Qb, Qb_s)]
    if u_s is not None:
        ev.append((u, u_s))
    for J, J_s in ev:
        cur = J_s
        for i, v in enumerate(J):
            d = sp.diff(expr, v)
            if d != 0:
                res += d * dyk(J_s, i)
    return res

l = sp.sqrt(s * c[0])
def D(v):
    return l * dy(v)
a = sp.simplify(l * c[1] / c[0])
k = s * c[2]
def L(v):
    return s * dy(c[0] * dy(v))
def zero(e, msg):
    e = sp.simplify(sp.expand(sp.simplify(e)))
    assert e == 0, (msg, e)
    print(msg, 'ok')

gamma = 1 + s * c_s / c[0]
efr = sp.Rational(4, 3) - a ** 2
pfr = sp.Rational(2, 3) - k
V = (efr + pfr) / 2

# --- (1.2) -------------------------------------------------------------------------------------------
v = u[0]   # a generic function of y
zero(L(v) - (D(D(v)) + a / 2 * D(v)), '(1.2) L = D^2 + a/2 D')
zero(D(a) - (k - a ** 2 / 2), '(1.2) Da = k - a^2/2')
zero(D(a) - (efr / 2 - pfr), '(1.2) Da = e/2 - p')
zero(gamma - (1 + k / 2 - a ** 2), '(1.2) gamma')
zero(gamma - (efr - pfr / 2), '(1.2) gamma = e - p/2')
zero(gamma - D(a) - V, '(1.2) gamma - Da = V')

# --- (8.1) -------------------------------------------------------------------------------------------
zero(s * Rop_no_s(v) - (D(D(v)) - sp.Rational(3, 2) * a * D(v) - 2 * k * v), '(8.1) spatial part')

def R(expr, u_s=None):
    return s * (Rop_no_s(expr) - ds_sub(expr, u_s))

# --- (8.2) -------------------------------------------------------------------------------------------
Z = 2 * al[0] * (D(g[0]) ** 2 + D(g2[0]) ** 2)
zero(R(al[0]), 'R[alpha] = 0')
zero(R(al[0] * g[0]), 'R[alpha g] = 0')
zero(R(Q) - Z, '(8.2) R[Q] = Z')
# general Phi of two variables: use a polynomial with symbolic coefficients of degree 3 (second derivatives generic)
p00, p10, p01, p20, p11, p02, p30, p21 = sp.symbols('p00 p10 p01 p20 p11 p02 p30 p21')
G1, G2 = sp.symbols('G1 G2')
Phi = p00 + p10 * G1 + p01 * G2 + p20 * G1 ** 2 + p11 * G1 * G2 + p02 * G2 ** 2 + p30 * G1 ** 3 + p21 * G1 ** 2 * G2
Phi_at = Phi.subs({G1: g[0], G2: g2[0]})
H = sp.hessian(Phi, (G1, G2)).subs({G1: g[0], G2: g2[0]})
dg = sp.Matrix([D(g[0]), D(g2[0])])
zero(R(al[0] * Phi_at) - al[0] * (dg.T * H * dg)[0], '(8.2) R[alpha Phi(g)] = alpha Phi\'\'(g)[Dg,Dg]')
Delta = sp.Rational(1, 2) * (Z + N * (Qb[0] - Q))
zero(R(sp.Rational(1, 2) * (Q + Qb[0])) - Delta, '(8.5) R[(Q+Qb)/2] = Delta')

# --- weights ------------------------------------------------------------------------------------------
W = s / c[0]
zero(W - s * c[0] * lam, 'W = s c lambda')
zero(D(W) + a * W, 'DW = -a W')
zero(s * ds_sub(W) - (2 - gamma) * W, 'd_n W = (2-gamma) W')
zero(dy(c[0] * lam) + c[1] * lam, "(c lambda)' = -c' lambda")

# --- (9.3): F(y,n;u) = eta(u) alpha Psi(p) + kappa/2 u (Q+Qb), p = <xi,g>.
# take xi = (x1,x2) symbolic; Psi, eta generic smooth functions.
x1, x2 = sp.symbols('x1 x2')
eta = sp.Function('eta')
Psi = sp.Function('Psi')
p = x1 * g[0] + x2 * g2[0]
uu = u[0]
Fcomp = eta(uu) * al[0] * Psi(p) + kap / 2 * uu * (Q + Qb[0])
X_ = sp.Symbol('X_')
def dfun(f, arg, k=1):
    return sp.diff(f(X_), X_, k).subs(X_, arg)
Theta = dfun(eta, uu) * al[0] * Psi(p) + kap / 2 * (Q + Qb[0])
Theta_u = dfun(eta, uu, 2) * al[0] * Psi(p)
# D_y Theta : derivative for fixed u
def dy_fixed_u(expr):
    res = 0
    for J in JETS:
        if J is u:
            continue
        for i, vv in enumerate(J):
            d = sp.diff(expr, vv)
            if d != 0:
                res += d * J[i + 1]
    return res
DyTheta = l * dy_fixed_u(Theta)
# the law: d_sigma P = (c P')' - 2 (c F' - c' F)', P = F + u, sigma = -s;  u_s is an unknown U_S, solve for it
U_S = sp.Symbol('U_S')
def ds_total(expr, us):
    res = sp.diff(expr, s)
    for J, J_s in [(c, c_s), (al, al_s), (g, g_s), (g2, g2_s), (Qb, Qb_s)]:
        for i, vv in enumerate(J):
            d = sp.diff(expr, vv)
            if d != 0:
                res += d * dyk(J_s, i)
    res += sp.diff(expr, uu) * us
    return res
P = Fcomp + uu
lhs = -ds_total(P, U_S)
rhs = dy(c[0] * dy(P)) - 2 * dy(c[0] * dy(Fcomp) - c[1] * Fcomp)
eq_law = sp.expand(lhs - rhs)
# (9.3):  -(1+Theta) d_n u = (1-Theta) L u - 2 (D_yTheta - a Theta) Du - Theta_u (Du)^2 - eta alpha Psi''<xi,Dg>^2 - kappa Delta u
xiDg = x1 * D(g[0]) + x2 * D(g2[0])
rhs93 = ((1 - Theta) * L(uu) - 2 * (DyTheta - a * Theta) * D(uu) - Theta_u * D(uu) ** 2
         - eta(uu) * al[0] * dfun(Psi, p, 2) * xiDg ** 2 - kap * Delta * uu)
eq93 = sp.expand(-(1 + Theta) * s * U_S - rhs93)
diffe = sp.expand((s * eq_law - eq93).doit())
diffe = sp.simplify(diffe)
print('(9.3): s*(law) - (9.3) =', diffe)
assert diffe == 0
print('(9.3) ok')

# (9.2) -> equation of P
Fgen = Qb[0]
zero(dy(2 / lam * dy(c[0] * lam * Fgen)) - 2 * dy(c[0] * dy(Fgen) - c[1] * Fgen), '(9.2)->P equation')

# --- (10.4) -------------------------------------------------------------------------------------------
Th1 = Theta / (1 + Theta)
chi = Th1 * D(uu)
first = -2 * Theta * DyTheta / (1 + Theta) ** 2 * D(uu)
second = (2 / (1 + Theta) ** 2 - 1 / (1 + Theta)) * Theta_u * D(uu) ** 2
third = -eta(uu) * al[0] * dfun(Psi, p, 2) / (1 + Theta) * xiDg ** 2
fourth = Theta / (1 + Theta) * kap * Delta * uu
rhs104 = L(uu) - 2 * (D(chi) - a / 2 * chi) + first + second + third + fourth - kap * Delta * uu
e104 = sp.simplify(sp.together(sp.expand((rhs104 - rhs93 / (1 + Theta)).doit())))
print('(10.4) minus (9.3)/(1+Theta) =', e104)
assert e104 == 0
print('(10.4) ok')
