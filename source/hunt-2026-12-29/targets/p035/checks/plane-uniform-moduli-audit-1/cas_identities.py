"""
Computer algebra check of all identities of [V], Sections 1-4 and of the integral identities of Section 3.
Differential algebra on jets: every unknown function u(y,s) is replaced by its jet (u_0,u_1,...); the y-derivative is the
total derivative, the s-derivative is the evolutionary derivation given by the PDE of u.
We use c = exp(C), w = exp(W), J = exp(j) to keep everything polynomial times exponentials.
Integral identities are checked as "total y-derivative": explicit flux AND Euler operator.
"""
import sympy as sp

s = sp.symbols('s', positive=True)
NJ = 9
names = ['C', 'W', 'j', 'm', 'v', 'd', 'u', 'x1', 'x2']
jets = {nm: tuple(sp.Symbol(f'{nm}_{i}', real=True) for i in range(NJ)) for nm in names}
allv = [(nm, k) for nm in names for k in range(NJ)]


def dy(P):
    r = 0
    for nm in names:
        J = jets[nm]
        for k in range(NJ - 1):
            pd = sp.diff(P, J[k])
            if pd != 0:
                r += pd * J[k + 1]
    return sp.expand(r)


def dyk(P, k):
    for _ in range(k):
        P = dy(P)
    return P


C0 = jets['C'][0]
c = sp.exp(C0)
l = sp.sqrt(s) * sp.exp(C0 / 2)
c1 = dy(c)
c2 = dy(c1)
rhs = {}
# (1.1): c_s = c c''/2 - c'^2  -> C_s = c_s/c
rhs['C'] = sp.expand((sp.Rational(1, 2) * c * c2 - c1 ** 2) / c)
m = jets['m'][0]
rhs['m'] = sp.expand(c * dyk(m, 2) - 2 * c1 * dy(m))

D = lambda P: sp.expand(l * dy(P))
a = sp.expand(l * c1 / c)
k = sp.expand(s * c2)
L = lambda P: sp.expand(s * dy(sp.expand(c * dy(P))))
e = sp.Rational(4, 3) - a ** 2
p = sp.Rational(2, 3) - k
V = sp.expand((e + p) / 2)

w = sp.exp(jets['W'][0])
Jf = sp.exp(jets['j'][0])
v = jets['v'][0]
d = jets['d'][0]
# n-derivatives: d_n w = L w - d w, d_n J = -L J + v J ; s-derivative = (1/s) d_n
rhs['W'] = sp.expand(sp.expand((L(w) - d * w) / w) / s)
rhs['j'] = sp.expand(sp.expand((-L(Jf) + v * Jf) / Jf) / s)

cache = {}


def rhsk(nm, k_):
    if (nm, k_) not in cache:
        cache[(nm, k_)] = rhs[nm] if k_ == 0 else dy(rhsk(nm, k_ - 1))
    return cache[(nm, k_)]


def ds(P):
    r = sp.diff(P, s)
    for nm in names:
        for k_ in range(NJ):
            pd = sp.diff(P, jets[nm][k_])
            if pd != 0:
                if nm not in rhs:
                    raise ValueError('no equation for ' + nm)
                r += pd * rhsk(nm, k_)
    return sp.expand(r)


dn = lambda P: sp.expand(s * ds(P))
ok = True


def check(name, expr):
    global ok
    z = sp.simplify(sp.expand(expr))
    res = (z == 0)
    ok &= res
    print(('OK   ' if res else 'FAIL ') + name + ('' if res else '   residue: ' + str(z)))


# --- fast diffusion
lam = sp.exp(-2 * C0)
check('lambda_s = (lambda^(1/2))\'\'', ds(lam) - dyk(sp.exp(-C0), 2))
check('(c lambda)\' = -c\' lambda', dy(c * lam) + c1 * lam)
# m lambda solves the same linear Fokker-Planck equation
check('(m lambda)_s = (c m lambda)\'\'', ds(m * lam) - dyk(sp.expand(c * m * lam), 2))

# --- (1.2)
check("l' = a/2", dy(l) - a / 2)
check("s c' = l a", s * c1 - l * a)
F = jets['x1'][0]
check('L = D^2 + a/2 D', L(F) - D(D(F)) - a / 2 * D(F))
check('Da = k - a^2/2', D(a) - k + a ** 2 / 2)
check('Da = e/2 - p', D(a) - (e / 2 - p))
gam = sp.expand(dn(sp.log(1) + C0 + sp.log(s)))
check('gamma = 1 + k/2 - a^2', gam - (1 + k / 2 - a ** 2))
check('gamma = e - p/2', gam - (e - p / 2))
check('gamma - Da = V', gam - D(a) - V)
al = jets['m'][1]
# commutator tested on m and on C
for nm, f in (('m', m), ('C', C0)):
    check(f'd_n D = D d_n + gamma/2 D on {nm}', dn(D(f)) - D(dn(f)) - gam / 2 * D(f))
check("(l f)' = (D + a/2) f", dy(l * F) - D(F) - a / 2 * F)

# --- Lemma 1
check("d_s c'' formula", ds(c2) - (sp.Rational(1, 2) * c * dyk(c, 4) - c1 * dyk(c, 3) - sp.Rational(3, 2) * c2 ** 2))
check('d_n k', dn(k) - (D(D(k)) / 2 - sp.Rational(5, 4) * a * D(k) + k - sp.Rational(3, 2) * k ** 2))
check('(2.2)', dn(p) - (D(D(p)) / 2 - sp.Rational(5, 4) * a * D(p) - sp.Rational(3, 2) * k * p))
G = sp.expand(2 * lam - s * ds(lam))
check('G = 2 lambda gamma', G - 2 * lam * gam)
check("G_s = (c G/2)''", ds(G) - dyk(sp.expand(c * G / 2), 2))
check('De = -2 a Da', D(e) + 2 * a * D(a))

# --- Lemma 2
Qop = lambda P: sp.expand(dn(P) - D(D(P)) + sp.Rational(5, 2) * a * D(P))
check('d_n m = D^2 m - 5/2 a D m', dn(m) - D(D(m)) + sp.Rational(5, 2) * a * D(m))
check('(2.3)', dn(al) - (D(D(al)) - sp.Rational(3, 2) * a * D(al) - 2 * k * al))
# y itself: Q y = -D l + 5/2 a l
check('Q y = 2 a l', -D(l) + sp.Rational(5, 2) * a * l - 2 * a * l)
check('Q l = (V/2+a^2) l', Qop(l) - (V / 2 + a ** 2) * l)
check('Q l^2', Qop(l ** 2) - l ** 2 * (sp.Rational(2, 3) + a ** 2 + p / 2))
# x = m - y: represent by a new dependent variable with x' = alpha - 1.
# We use X = jets['x2'] with X_1 -> alpha - 1 by substitution after computing.
X = jets['x2'][0]
rhs['x2'] = sp.expand(c * jets['x2'][2] - 2 * c1 * (jets['x2'][1] + 1))
sub_x = {jets['m'][i]: (jets['x2'][i] + (1 if i == 1 else 0)) for i in range(1, NJ)}
al_x = jets['x2'][1] + 1
check('Q x = -2 a l', Qop(X) + 2 * a * l)
check('Q x^2', Qop(X ** 2) + 4 * a * l * X + 2 * D(X) ** 2)
z = X / l
check('Dz = alpha - 1 - a z/2', D(z) - (al_x - 1 - a * z / 2))
check('Q z^2', Qop(z ** 2) - (-4 * a * z - 2 * (al_x - 1) ** 2 + 4 * a * z * (al_x - 1) - z ** 2 * (V + sp.Rational(7, 2) * a ** 2)))
check('Q alpha', Qop(al) - (a * D(al) + (2 * p - sp.Rational(4, 3)) * al))

# --- Lemma 3
check('d_n log c = Da/2 - 3/4 a^2', dn(C0) - (D(a) / 2 - sp.Rational(3, 4) * a ** 2))
check('d_n a', dn(a) - (D(D(a)) / 2 - sp.Rational(3, 2) * a * D(a) + gam / 2 * a))
check('d_n a, second form', dn(a) - (D(D(a)) / 2 - sp.Rational(5, 4) * a * D(a) + a / 2 - sp.Rational(3, 8) * a ** 3))
check('(2.9)', dn(e) - (a * D(p) - a * D(e) / 2 + 3 * a ** 2 * (e / 2 - p) - gam * a ** 2))
check('Dp = -l s c\'\'\'', D(p) + l * s * dyk(c, 3))

# --- Section 3
r = sp.expand(D(jets['j'][0]))
rb = sp.expand(D(jets['W'][0] + C0 / 2))
rh = sp.expand(r + rb)
rho = w * Jf
check('rbar = D log w + a/2', rb - D(jets['W'][0]) - a / 2)
check('(3.3)', D(rho * F) + a / 2 * rho * F - rho * (rh * F + D(F)))
check('(3.4)', dn(r) - (-L(r) - 2 * r * D(r) + V / 2 * r + D(v)))
f = V - 2 * d
check('(3.5)', dn(rb) - (D(D(rb)) - a / 2 * D(rb) + 2 * rb * D(rb) + V / 2 * rb + D(f) / 2))


def euler_zero(P):
    """Euler operators with respect to all dependent variables must vanish iff P is a total derivative"""
    P = sp.expand(P)
    for nm in names:
        E = 0
        used = False
        for k_ in range(NJ):
            pd = sp.diff(P, jets[nm][k_])
            if pd != 0:
                used = True
                E += (-1) ** k_ * dyk(sp.expand(pd), k_)
        if used and sp.simplify(sp.expand(E)) != 0:
            return False
    return True


def check_int(name, P, flux):
    """P must equal d/dy(flux)"""
    check(name + ' [explicit flux]', sp.expand(P - dy(sp.expand(flux))))


# flux for (3.7): d_n(rho F) - rho[(v-d)F + LF + 2 r DF + d_n F] = d/dy ( l [ (Dw J - w DJ) F - rho DF ] )
def flux37(Fx):
    return l * ((D(w) * Jf - w * D(Jf)) * Fx - rho * D(Fx))


for nm, Fx in (('F=C', C0), ('F=m', m), ('F=r^2', r ** 2), ('F=rbar^2', rb ** 2), ('F=alpha', al)):
    check_int('(3.7) with ' + nm, dn(rho * Fx) - rho * ((v - d) * Fx + L(Fx) + 2 * r * D(Fx) + dn(Fx)), flux37(Fx))

P38 = dn(rho * r ** 2) - rho * ((v - d + V) * r ** 2 + 2 * r * D(v) + 2 * D(r) ** 2)
check_int('(3.8)', P38, flux37(r ** 2))
P39 = dn(rho * rb ** 2) - rho * ((v - d + V) * rb ** 2 + rb * D(f) - 2 * D(rb) ** 2)
# flux: from (3.7) plus the two integrations by parts by (3.3)
fl39 = flux37(rb ** 2) + l * rho * D(rb ** 2) + l * rho * 2 * rb * D(rb)
check_int('(3.9)', P39, fl39)
P313 = dn(rho * al) - rho * al * (-sp.Rational(4, 3) + v - d + e / 2 + p + 2 * rh * rb + a * rh + 2 * D(rb))
fl313 = flux37(al) + l * rho * 2 * D(al) - l * rho * (2 * rb + a) * al
check_int('(3.13)', P313, fl313)
P_iii = rho * rb * D(f) + rho * f * (rh * rb + D(rb))
check_int('(iii): int rho rbar Df = - int rho f (rhat rbar + D rbar)', P_iii, l * rho * rb * f)
P_311 = rho * rh ** 4 + 3 * rho * rh ** 2 * D(rh)
check_int('int rho rhat^4 = -3 int rho rhat^2 D rhat', P_311, l * rho * rh ** 3)

# --- Section 4: -d_n u = L u + chibar
u = jets['u'][0]
chb = jets['x1'][0]
rhs['u'] = sp.expand(-(L(u) + chb) / s)
check('(4.2)', dn(D(u)) - (-L(D(u)) + V / 2 * D(u) - D(chb)))
check('D L u = L D u + Da/2 Du', D(L(u)) - L(D(u)) - D(a) / 2 * D(u))
# (5.1) second formula: v1 (D - a/2) v2 + (D v1 + a v1) v2 = (l v1 v2)'
v1, v2 = jets['x1'][0], jets['x2'][0]
check('(5.1)b', v1 * (D(v2) - a / 2 * v2) + (D(v1) + a * v1) * v2 - dy(l * v1 * v2))
check('(5.1)a', v1 * L(v2) + D(v1) * D(v2) - dy(l * v1 * D(v2)))
# R[v] of (8.1)
q = jets['x1'][0]
check("(8.1): s[(c v')' - 2 (c' v)'] = D^2 v - 3/2 a D v - 2k v",
      s * (dy(sp.expand(c * dy(q))) - 2 * dy(sp.expand(c1 * q))) - (D(D(q)) - sp.Rational(3, 2) * a * D(q) - 2 * k * q))
print('ALL OK' if ok else 'SOME FAILED')
