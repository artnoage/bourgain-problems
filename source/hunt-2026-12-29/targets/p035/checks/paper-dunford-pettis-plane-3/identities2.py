"""Exact check of the identities of Appendix V, Parts 3 and 5 (jet calculus; see identities.py)."""
import sympy as sp, random, time
R = sp.Rational
ORD = 9
s = sp.Symbol('s', positive=True)
FAM = {}; EVO = {}; EVT = {}      # EVO: s d/ds, EVT: d/dt of the 0-jets
ONE = {}                          # one variable functions: name -> argument (expression)
POS = {'l_0', 'al_0'}
class Fam:
    def __init__(self, name): self.name = name; self.j = [sp.Symbol(f'{name}_{i}') for i in range(ORD+1)]
def fam(name, evo=None, evt=None):
    FAM[name] = Fam(name)
    if evo is not None: EVO[name] = evo
    if evt is not None: EVT[name] = evt
    return FAM[name].j[0]
def one(name, arg):
    """function of one variable, jets name__i; the argument is an expression"""
    ONE[name] = (arg, [sp.Symbol(f'{name}__{i}') for i in range(7)])
    return ONE[name][1]
def _der(e, base):
    """derivation determined by its values base(family, i) on the jets"""
    e = sp.sympify(e); r = 0
    for f in FAM.values():
        for i in range(ORD+1):
            if e.has(f.j[i]): r += sp.diff(e, f.j[i])*base(f.name, i)
    for nm, (arg, js) in ONE.items():
        for i in range(len(js)-1):
            if e.has(js[i]): r += sp.diff(e, js[i])*js[i+1]*_der(arg, base)
    return r
def dy(e): return _der(e, lambda n, i: FAM[n].j[i+1] if i < ORD else sp.nan)
def dyk(e, k):
    for _ in range(k): e = dy(e)
    return e
_cn, _ct = {}, {}
def _n(n, i):
    if (n, i) not in _cn: _cn[(n, i)] = EVO[n] if i == 0 else dy(_n(n, i-1))
    return _cn[(n, i)]
def _t(n, i):
    if (n, i) not in _ct: _ct[(n, i)] = EVT[n] if i == 0 else dy(_t(n, i-1))
    return _ct[(n, i)]
def dn(e): return s*sp.diff(e, s) + _der(e, _n)
def dt(e): return _der(e, _t)

l = fam('l'); c = l**2/s; lam = c**-2
D = lambda e: l*dy(e)
EVO['l'] = s*(s/(2*l))*(c*dyk(c, 2)/2 - dy(c)**2 + l**2/s**2)
a = l*dy(c)/c; k = s*dyk(c, 2); e_ = R(4, 3) - a**2; p_ = R(2, 3) - k; V = (e_+p_)/2
L = lambda f: s*dy(c*dy(f))
Rop = lambda q: D(D(q)) - R(3, 2)*a*D(q) - 2*k*q - dn(q)
OK = True
def sub_rand(expr, rng):
    out = {}
    for x in sorted(expr.free_symbols, key=lambda x: x.name):
        pos = (x == s) or (x.name in POS)
        out[x] = R(rng.randint(1, 30) if pos else rng.randint(-30, 30), rng.randint(1, 19))
    return out
def report(name, bad, expect):
    global OK
    good = (not bad) == expect
    print(f"{'ok  ' if good else 'FAIL'} {name}{'' if expect else '   [negative control: difference found]' if bad else '   [negative control NOT detected]'}", flush=True)
    if not good: OK = False
def value(expr, rng):
    """exact value at a random rational jet; points where a denominator vanishes are drawn again"""
    for _ in range(50):
        v = sp.simplify(expr.xreplace(sub_rand(expr, rng)))
        if v.is_Rational: return v
        assert v in (sp.nan, sp.zoo), v
    raise RuntimeError('only singular points')
def zero(name, expr, trials=4, expect=True):
    expr = sp.sympify(expr); rng = random.Random(5)
    bad = any(value(expr, rng) != 0 for _ in range(trials))
    report(name, bad, expect)
def total(name, expr, trials=2, expect=True):
    expr = sp.sympify(expr); rng = random.Random(3); bad = False
    for f in FAM.values():
        if not any(expr.has(x) for x in f.j): continue
        E = sum((-1)**i*dyk(sp.diff(expr, f.j[i]), i) for i in range(ORD+1) if expr.has(f.j[i]))
        E = sp.sympify(E)
        if any(value(E, rng) != 0 for _ in range(trials)): bad = True
    report(name + '   (integral identity)', bad, expect)

T0 = time.time()
print('--- Part 3')
m = fam('m'); EVO['m'] = s*(c*FAM['m'].j[2] - 2*dy(c)*FAM['m'].j[1]); al = FAM['m'].j[1]
POS.add('m_1')
H = fam('H'); EVO['H'] = s*(c*FAM['H'].j[2] - 2*dy(c)*FAM['H'].j[1]); G = FAM['H'].j[1]     # H = <xi,h>
ph = G/al                                                                                    # hat p
Z = fam('Z', evo=0); Q = fam('Q'); EVO['Q'] = D(D(Q)) - R(3, 2)*a*D(Q) - 2*k*Q - Z
Qb = fam('Qb'); N = 24; EVO['Qb'] = D(D(Qb)) - R(3, 2)*a*D(Qb) - 2*k*Qb - N*(Qb - Q)
Delta = (Z + N*(Qb - Q))/2
zero('(8.1) R[v] = s[(cv\')\' - 2(c\'v)\' - d_s v]', Rop(Z) - (s*(dy(c*dy(Z)) - 2*dy(dy(c)*Z)) - dn(Z)))
zero('R[alpha] = 0, R[G] = 0', Rop(al)**2 + Rop(G)**2)
Ph = one('Ph', ph)
zero('(8.2) R[alpha Phi(g)] = alpha Phi\'\'(g) (Dg)^2', Rop(al*Ph[0]) - al*Ph[2]*D(ph)**2)
zero('(8.5) R[(Q+Qb)/2] = Delta', Rop((Q+Qb)/2) - Delta)
kap = sp.Symbol('kap')
u = fam('u'); eta = one('eta', u); Psi = one('Psi', ph)
F = eta[0]*al*Psi[0] + kap/2*u*(Q + Qb)
Th = eta[1]*al*Psi[0] + kap/2*(Q + Qb); Thu = eta[2]*al*Psi[0]
Du = D(u); DyTh = D(Th) - Thu*Du
EVO['u'] = -((1-Th)*L(u) - 2*(DyTh - a*Th)*Du - Thu*Du**2 - eta[0]*al*Psi[2]*D(ph)**2 - kap*Delta*u)/(1+Th)
P = F + u
zero('(9.3) <=> P = F+u solves d_sigma P = (cP\')\' - 2(cF\' - c\'F)\'', -dn(P) - s*(dy(c*dy(P)) - 2*dy(c*dy(F) - dy(c)*F)))
zero('control: (9.3) with 3/2 instead of 2 in the term a Theta Du', -dn(P).xreplace({}) - s*(dy(c*dy(P)) - R(3, 2)*dy(c*dy(F) - dy(c)*F)), expect=False)
chi = Th/(1+Th)*Du
chi1 = (-2*Th*DyTh/(1+Th)**2*Du + (2/(1+Th)**2 - 1/(1+Th))*Thu*Du**2
        - eta[0]*al*Psi[2]/(1+Th)*D(ph)**2 + Th/(1+Th)*kap*Delta*u)
zero('(10.4) with chi, chi_1', -dn(u) - (L(u) - 2*(D(chi) - a/2*chi) + chi1 - kap*Delta*u))
zero('control: (10.4) without the term with Theta kappa Delta u', -dn(u) - (L(u) - 2*(D(chi) - a/2*chi) + chi1 - Th/(1+Th)*kap*Delta*u - kap*Delta*u), expect=False)
print('elapsed', round(time.time()-T0, 1), 's')

print('--- Part 5')
v = fam('v'); EVO['v'] = s*(c*FAM['v'].j[2]/2 - R(3, 2)*dy(c)*FAM['v'].j[1])
v1 = FAM['v'].j[1]
EVT['l'] = dy(v*lam)*l**5/(4*s**2)                                   # d_t lambda = -(v lambda)'
zero('(i) consistent: d_s d_t lambda = d_t d_s lambda', dn(-dy(v*lam)) - dt(s*dyk(1/c, 2)))
Dt = lambda e: dt(e) + v*dy(e)
W = s/c
phi = fam('phi', evo=0); phit = fam('phit', evo=0); EVT['phi'] = phit
zero('(14.1) D_t lambda, D_t(c lambda), D_t c', (Dt(lam) + v1*lam)**2 + (Dt(c*lam) + v1*c*lam/2)**2 + (Dt(c) - v1*c/2)**2)
zero("(14.1) D_t(phi') = (D_t phi)' - v' phi'", Dt(dy(phi)) - dy(Dt(phi)) + v1*dy(phi))
total('Lemma 17 (iii): d_s int lambda v^2 = - int c lambda v\'^2', dn(lam*v**2) + s*c*lam*v1**2)
# h (scalar), h_t is a new function whose evolution is d_t of the evolution of h
h = fam('h'); EVO['h'] = s*(c*FAM['h'].j[2] - 2*dy(c)*FAM['h'].j[1])
ht = fam('ht'); EVT['h'] = ht; EVO['ht'] = dt(EVO['h'])
hd = Dt(h); Gh = dy(h)
zero('Lemma 18: equation of D_t h', dn(hd) - s*(c*dyk(hd, 2) - 2*dy(c)*dy(hd) - R(3, 2)/lam*dy(c*lam*v1*Gh)))
total('Lemma 18: energy of D_t h', dn(lam*hd**2) + 2*s*c*lam*dy(hd)**2 - 3*s*c*lam*v1*dy(hd)*Gh)
DD = lambda f: s*dy(dy(c*lam*f)/lam)
zero('cal D phi = D^2 phi - a/2 D phi - k phi', DD(phi) - (D(D(phi)) - a/2*D(phi) - k*phi))
zero("(14.2) equation of v'", dn(v1) - (D(D(v1))/2 - R(5, 4)*a*D(v1) - R(3, 2)*k*v1))
Gd = Dt(Gh)
zero("(14.2) R[D_t G + v' G] = 3/2 cal D(v' G)", Rop(Gd + v1*Gh) - R(3, 2)*DD(v1*Gh))
zero("control: (14.2) with 1 instead of 3/2", Rop(Gd + v1*Gh) - DD(v1*Gh), expect=False)
# Qbar with free Q: R[Qbar] = 24 (Qbar - Q)
q = fam('q', evo=0); qt = fam('qt', evo=0); EVT['q'] = qt
qb = fam('qb'); EVO['qb'] = D(D(qb)) - R(3, 2)*a*D(qb) - 2*k*qb - 24*(qb - q)
qbt = fam('qbt'); EVT['qb'] = qbt; EVO['qbt'] = dt(EVO['qb'])
zero('(14.3)', Rop(Dt(qb) + v1*qb) - R(3, 2)*DD(v1*qb) - 24*(Dt(qb) + v1*qb - Dt(q) - v1*q))
zz = fam('zz', evo=0); f1 = fam('f1', evo=0)
EVO['zz'] = D(D(zz)) - R(3, 2)*a*D(zz) - 2*k*zz + f1
total('(15.1): d_n int W phi^2 = int W[(1-7k/2) phi^2 - 2(D phi)^2 + 2 phi phi_1]', dn(W*zz**2) - W*((1 - R(7, 2)*k)*zz**2 - 2*D(zz)**2 + 2*zz*f1))
total('control: (15.1) with 5/2 in the place of 7/2', dn(W*zz**2) - W*((1 - R(5, 2)*k)*zz**2 - 2*D(zz)**2 + 2*zz*f1), expect=False)
# T, F free, u := T' - F
sF = fam('F', evo=0); sFt = fam('Ft', evo=0); EVT['F'] = sFt; fam('Fn', evo=0)
T = fam('T'); EVO['T'] = -s*(c*FAM['T'].j[2] - 2/lam*dy(c*lam*sF))
Tt = fam('Tt'); EVT['T'] = Tt; EVO['Tt'] = dt(EVO['T'])
uu = dy(T) - sF
om = Dt(T); HH = Dt(sF) + v1*sF/4 + R(3, 4)*v1*uu
zero('Proposition 21: equation of omega', -dn(om) - s*(c*dyk(om, 2) - 2/lam*dy(c*lam*HH)))
zero("omega' - H = D_t u + 3/4 v'F + 1/4 v'u", dy(om) - HH - (Dt(uu) + R(3, 4)*v1*sF + v1*uu/4))
total('(16.2) differentiated', -dn(lam*om**2) + 2*s*c*lam*(Dt(uu) + R(3, 4)*v1*sF + v1*uu/4)**2 - 2*s*c*lam*HH**2)
total("control: (16.2) with 1/2 in the place of 1/4 in H", -dn(lam*om**2) + 2*s*c*lam*(Dt(uu) + R(3, 4)*v1*sF + v1*uu/4)**2 - 2*s*c*lam*(HH + v1*sF/4)**2, expect=False)
print('elapsed', round(time.time()-T0, 1), 's')

print('--- Theorem 22: D_t F = Theta D_t u + Y')
mt = fam('mt'); EVT['m'] = mt; Ht = fam('Ht'); EVT['H'] = Ht; Zt = fam('Zt'); EVT['Z'] = Zt
Qt = fam('Qt'); EVT['Q'] = Qt; Qbt = fam('Qbt'); EVT['Qb'] = Qbt; ut = fam('ut'); EVT['u'] = ut
ald = Dt(al); Gdd = Dt(G)
Y = (eta[0]*Psi[0] - ph)*ald + (eta[0]*Psi[1] - 1)*(Gdd - ph*ald) + kap/2*u*(Dt(Q) + Dt(Qb))
zero('D_t(F - <xi,G>) = Theta D_t u + Y', Dt(F - G) - Th*Dt(u) - Y)
print('elapsed', round(time.time()-T0, 1), 's')
print('ALL OK' if OK else 'SOME FAILED')
