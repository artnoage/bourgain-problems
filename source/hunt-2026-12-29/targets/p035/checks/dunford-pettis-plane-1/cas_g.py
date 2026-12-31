"""Exact (computer algebra) check of the identities of NOTE-LAW-FOR-RARE-LABELS.md that replace identities of [V].

Free jets: every function of y at one time is represented by symbols f0, f1, ... (its y-derivatives); s-derivatives are replaced by
means of the evolution equations; the derivative D_t = d_t + v d_y along the flow is a derivation with D_t(phi') = (D_t phi)' - v' phi'.
The register Q and the function Z are FREE here (only R[Q] = Z is used), so the result holds for Q_J, Z_J of (G.12) and for every Phi."""
import sympy as sp
s, N, kap, b = sp.symbols('s N kappa b', positive=True)
half = sp.Rational(1, 2)
NMAX = 7
JETS = {}
def jet(name, n=NMAX, pos=False):
    J = [sp.Symbol(name + '_0', positive=True) if pos else sp.Symbol(name + '_0')] + [sp.Symbol('%s_%d' % (name, i)) for i in range(1, n + 1)]
    JETS[name] = J
    return J
c = jet('c', pos=True); al = jet('al', pos=True)
g1 = jet('g1'); g2 = jet('g2')                     # two components g_J^(1), g_J^(2)
q = jet('Q'); z = jet('Z'); qb = jet('Qb'); u = jet('u')

def dy(e):
    r = 0
    for J in JETS.values():
        for i, v in enumerate(J):
            d = sp.diff(e, v)
            if d != 0:
                r += d * J[i + 1]
    return r
def dyk(e, k):
    for _ in range(k): e = dy(e)
    return e
lam = c[0] ** -2
l = sp.sqrt(s * c[0])
D = lambda e: l * dy(e)
a = l * c[1] / c[0]
k = s * c[2]
L = lambda e: s * dy(c[0] * dy(e))
c_s = half * c[0] * c[2] - c[1] ** 2                # (1.1)
Rop = lambda e: dy(c[0] * dy(e)) - 2 * dy(c[1] * e)  # R = s (Rop - d_s)

EV = {'c': c_s, 'al': Rop(al[0])}
for nm, gj in (('g1', g1), ('g2', g2)):             # R[alpha g] = 0
    EV[nm] = sp.expand(sp.simplify((Rop(al[0] * gj[0]) - EV['al'] * gj[0]) / al[0]))
EV['Q'] = Rop(q[0]) - z[0] / s                      # R[Q] = Z
EV['Qb'] = Rop(qb[0]) - N * (qb[0] - q[0]) / s      # R[Qb] = N (Qb - Q)
def ds(e, us=None):
    r = sp.diff(e, s)
    ev = dict(EV)
    if us is not None: ev['u'] = us
    for nm, e_s in ev.items():
        for i, v in enumerate(JETS[nm]):
            d = sp.diff(e, v)
            if d != 0: r += d * dyk(e_s, i)
    return r
R = lambda e: s * (Rop(e) - ds(e))
def zero(e, msg):
    e = sp.simplify(sp.expand(sp.simplify(e)))
    assert e == 0, (msg, e)
    print('ok  ', msg, flush=True)

# ---- Lemma G6(i): R[1/2 Q + b alpha Phi(g_J)] = 1/2 Z + b alpha Phi''[Dg_J,Dg_J], Phi = general cubic polynomial (all second derivatives free at a point)
G1, G2 = sp.symbols('G1 G2')
co = sp.symbols('p0:10')
mon = [1, G1, G2, G1 ** 2, G1 * G2, G2 ** 2, G1 ** 3, G1 ** 2 * G2, G1 * G2 ** 2, G2 ** 3]
Phi = sum(ci * m for ci, m in zip(co, mon))
at = {G1: g1[0], G2: g2[0]}
H = sp.hessian(Phi, (G1, G2)).subs(at)
dg = sp.Matrix([D(g1[0]), D(g2[0])])
QJ = half * q[0] + b * al[0] * Phi.subs(at)
ZJ = half * z[0] + b * al[0] * (dg.T * H * dg)[0]
zero(R(QJ) - ZJ, 'Lemma G6(i): R[Q_J] = Z_J')
zero(R(half * (q[0] + qb[0])) - half * (z[0] + N * (qb[0] - q[0])), 'Lemma G6(i): R[(Q+Qb)/2] = Delta for every register Q, R[Q]=Z')

# ---- (9.3), (10.4) for a free register -----------------------------------------------------------------------------------------------
x0, x1, x2, X_ = sp.symbols('x0 x1 x2 X_')
eta = sp.Function('eta'); Psi = sp.Function('Psi')
fun = lambda f, arg, j=1: sp.diff(f(X_), X_, j).subs(X_, arg)
ph = x1 * g1[0] + x2 * g2[0]
xiDg = x1 * D(g1[0]) + x2 * D(g2[0])
Fc = eta(u[0]) * al[0] * Psi(ph) + kap / 2 * u[0] * (q[0] + qb[0])
Th = fun(eta, u[0]) * al[0] * Psi(ph) + kap / 2 * (q[0] + qb[0])
Thu = fun(eta, u[0], 2) * al[0] * Psi(ph)
def dy_fixed_u(e):
    r = 0
    for nm, J in JETS.items():
        if nm == 'u': continue
        for i, v in enumerate(J):
            d = sp.diff(e, v)
            if d != 0: r += d * J[i + 1]
    return r
DyTh = l * dy_fixed_u(Th)
Dl = half * (z[0] + N * (qb[0] - q[0]))
US = sp.Symbol('U_S')
def ds_top(e, us):     # only u itself (not its y-derivatives) occurs
    r = sp.diff(e, s) + sp.diff(e, u[0]) * us
    for nm, e_s in EV.items():
        for i, v in enumerate(JETS[nm]):
            d = sp.diff(e, v)
            if d != 0: r += d * dyk(e_s, i)
    return r
P = Fc + u[0]
law = -ds_top(P, US) - (dy(c[0] * dy(P)) - 2 * dy(c[0] * dy(Fc) - c[1] * Fc))
rhs93 = ((1 - Th) * L(u[0]) - 2 * (DyTh - a * Th) * D(u[0]) - Thu * D(u[0]) ** 2 - eta(u[0]) * al[0] * fun(Psi, ph, 2) * xiDg ** 2 - kap * Dl * u[0])
e93 = -(1 + Th) * s * US - rhs93
zero(sp.expand((s * law - e93).doit()), '(9.3) with a free register')
D0, DlJ = sp.symbols('Delta_circ Delta_J')
Th1 = Th / (1 + Th)
chi = Th1 * D(u[0])
three = (-2 * Th * DyTh / (1 + Th) ** 2 * D(u[0]) + (2 / (1 + Th) ** 2 - 1 / (1 + Th)) * Thu * D(u[0]) ** 2
         - eta(u[0]) * al[0] * fun(Psi, ph, 2) / (1 + Th) * xiDg ** 2)
r104 = L(u[0]) - 2 * (D(chi) - a / 2 * chi) + three + Th1 * kap * Dl * u[0] - kap * Dl * u[0]
zero(sp.together(sp.expand((r104 - rhs93 / (1 + Th)).doit())), '(10.4) with a free register')
T_ = sp.Symbol('Th')
zero((T_ / (1 + T_) * kap * DlJ * u[0] - kap * DlJ * u[0]) - (T_ / (1 + T_) * kap * D0 * u[0] - kap / (1 + T_) * (DlJ - D0) * u[0] - kap * D0 * u[0]),
     '(G.18): terms with Delta_J = terms with Delta_circ + additional source')

# ---- calculus along the flow ---------------------------------------------------------------------------------------------------------
v = jet('v')                                        # velocity
f = jet('f'); fd = jet('fd'); ze = jet('ze'); zd = jet('zd')   # f, D_t f, zeta, D_t zeta
T = jet('T'); w = jet('w'); ud = jet('ud')          # T, omega = D_t T, D_t u
v_s = half * c[0] * v[2] - sp.Rational(3, 2) * c[1] * v[1]
BASE = {'c': half * v[1] * c[0], 'f': fd[0], 'ze': zd[0], 'T': w[0], 'u': ud[0]}
def Dt(e):
    r = 0
    for nm, J in JETS.items():
        cur = None
        for i, x in enumerate(J):
            d = sp.diff(e, x)
            if nm in BASE and i < 6:
                cur = BASE[nm] if i == 0 else dy(cur) - v[1] * x
            if d != 0:
                assert nm in BASE, nm
                r += d * cur
    return r
def dsg(e, table):
    r = sp.diff(e, s)
    for nm, J in JETS.items():
        for i, x in enumerate(J):
            d = sp.diff(e, x)
            if d != 0: r += d * dyk(table[nm], i)
    return r
zero(Dt(c_s) - (dsg(BASE['c'], {'c': c_s, 'v': v_s}) - v_s * c[1]), 'consistency of D_t c = v\'c/2 with (1.1) and d_s v')
f_s = Rop(f[0]) - ze[0] / s                         # R[f] = zeta
fd_s = Dt(f_s) + v_s * f[1]                         # (14.1): D_t d_s f = d_s D_t f - (d_s v) f'
tab = {'c': c_s, 'v': v_s, 'f': f_s, 'fd': fd_s}
calD = lambda e: s * dy(dy(c[0] * lam * e) / lam)
lhs = s * (Rop(fd[0] + v[1] * f[0]) - dsg(fd[0] + v[1] * f[0], tab))
zero(lhs - sp.Rational(3, 2) * calD(v[1] * f[0]) - zd[0] - v[1] * ze[0], 'formula before (14.3): R[D_t f + v\'f] = 3/2 D(v\'f) + D_t zeta + v\' zeta')
zero(calD(f[0]) - (D(D(f[0])) - a / 2 * D(f[0]) - k * f[0]), 'curly D in arc length')
# Proposition 21 for a free F: T' = F + u
Fs = T[1] - u[0]
T_s = -(c[0] * T[2] - 2 / lam * dy(c[0] * lam * Fs))
w_s = Dt(T_s) + v_s * T[1]
DtF = Dt(Fs)
Hh = DtF + v[1] * Fs / 4 + 3 * v[1] * u[0] / 4
zero(-w_s - (c[0] * w[2] - 2 / lam * dy(c[0] * lam * Hh)), 'Proposition 21: equation of omega (F arbitrary)')
zero(w[1] - Hh - (ud[0] + sp.Rational(3, 4) * v[1] * Fs + v[1] * u[0] / 4), 'Proposition 21: omega\' - H')

# ---- D_t of the law and of the new register: (G.21), Y_J ------------------------------------------------------------------------------
A0, Ad, gg1, gg2, Gd1, Gd2, gs, Gds, U0, Ud, Q0, Qd, Qb0, Qbd, pb0, pbd, r1, r2, t = sp.symbols('A0 Ad g_1 g_2 Gd1 Gd2 gstar Gdstar U0 Ud Q0 Qd Qb0 Qbd pb0 pbd r1 r2 t')
AA = A0 + t * Ad
gt = lambda g0, Gd: (A0 * g0 + t * Gd) / AA          # G = alpha g, D_t G = Gd
g1t, g2t, gst = gt(gg1, Gd1), gt(gg2, Gd2), gt(gs, Gds)
Phit = Phi.subs({G1: g1t, G2: g2t}, simultaneous=True)
phiJ = AA * Phit
dphi = sp.diff(phiJ, t).subs(t, 0)
at2 = {G1: gg1, G2: gg2}
G21 = (Phi.subs(at2) - sp.diff(Phi, G1).subs(at2) * gg1 - sp.diff(Phi, G2).subs(at2) * gg2) * Ad + sp.diff(Phi, G1).subs(at2) * Gd1 + sp.diff(Phi, G2).subs(at2) * Gd2
zero(dphi - G21, '(G.21)')
pt = gst + g1t + g2t
ut = U0 + t * Ud
regs = (Q0 + t * Qd) / 2 + b * phiJ + (Qb0 + t * Qbd) / 2 + b * (pb0 + t * pbd)       # Q_J + Qbar_J
Ft = eta(ut) * AA * Psi(pt) + kap / 2 * ut * regs - AA * pt
p0 = gs + gg1 + gg2; Gdx = Gds + Gd1 + Gd2
Th0 = fun(eta, U0) * A0 * Psi(p0) + kap / 2 * regs.subs(t, 0)
Y0 = (eta(U0) * Psi(p0) - p0) * Ad + (eta(U0) * fun(Psi, p0) - 1) * (Gdx - p0 * Ad) + kap / 4 * U0 * (Qd + Qbd)
YJ = Y0 + kap * b / 2 * U0 * (G21 + pbd)
zero(sp.expand((sp.diff(Ft, t).subs(t, 0).doit() - Th0 * Ud - YJ).doit()), 'D_t F = Theta D_t u + Y_J, Y_J = Y_J^0 + kappa b/2 u (phi_J^. + bar phi_J^.)')
print('all identities verified exactly')
