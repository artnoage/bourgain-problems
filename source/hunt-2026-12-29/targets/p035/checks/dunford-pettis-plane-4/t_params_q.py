"""[Q], 1.4 (every parameter is rounded to a power of 2 in the safe direction, so the rational numbers stay short; the arithmetic is exact): choose all parameters one after the other in the order of the text, in exact rational arithmetic, and test
 (i) the inequalities of the table and (ii) every inequality between parameters that I found used in Sections 2-7 (list in AUDIT-DUNFORD-PETTIS-PLANE-4.md).
The absolute constants (Abar, C_*, C, c_0, C_0(..), the constants of negligible quantities) are given arbitrary large values.
C_0 and K_0, m_0 are functions of the preceding parameters; here they are arbitrary fast growing functions of them."""
from fractions import Fraction
import itertools


class F:
    """exact rational number n/(d*2^e) without gcd computations on long integers: n, d integers, d > 0 odd (always short here), e an integer"""
    __slots__ = ('n', 'd', 'e')
    def __init__(self, a, b=1, e=0):
        if isinstance(a, F): self.n, self.d, self.e = a.n, a.d, a.e; return
        if isinstance(a, Fraction): a, b = a.numerator, a.denominator
        z = (b & -b).bit_length()-1; b >>= z; e += z
        if a: z = (a & -a).bit_length()-1; a >>= z; e -= z
        if b > 1 and a.bit_length() < 4000:
            g = Fraction(a, b); a, b = g.numerator, g.denominator
        self.n, self.d, self.e = a, b, e
    @staticmethod
    def c(x): return x if isinstance(x, F) else F(x)
    def __add__(s, o):
        o = F.c(o); m = max(s.e, o.e); return F((s.n*o.d << (m-s.e))+(o.n*s.d << (m-o.e)), s.d*o.d, m)
    __radd__ = __add__
    def __neg__(s): return F(-s.n, s.d, s.e)
    def __sub__(s, o): return s+(-F.c(o))
    def __rsub__(s, o): return F.c(o)+(-s)
    def __mul__(s, o): o = F.c(o); return F(s.n*o.n, s.d*o.d, s.e+o.e)
    __rmul__ = __mul__
    def inv(s): assert s.n > 0; return F(s.d, s.n, -s.e)
    def __truediv__(s, o): return s*F.c(o).inv()
    def __rtruediv__(s, o): return F.c(o)*s.inv()
    def __pow__(s, k): return F(s.n**k, s.d**k, s.e*k) if k >= 0 else (s**(-k)).inv()
    def sgn(s, o): return (s-F.c(o)).n
    def __lt__(s, o): return s.sgn(o) < 0
    def __le__(s, o): return s.sgn(o) <= 0
    def __gt__(s, o): return s.sgn(o) > 0
    def __ge__(s, o): return s.sgn(o) >= 0
    def __eq__(s, o): return s.sgn(o) == 0
    def lg(s): return s.n.bit_length()-s.d.bit_length()-s.e


def down(x):
    """largest power of 2 which is <= x (x > 0)"""
    k = x.lg(); p = F(1, 1, -k)
    while p > x: p = p/2
    while 2*p <= x: p = p*2
    return p


def up(x):
    p = down(x)
    return p if p == x else p*2


def lg(p): return p.lg()


def run(delta, Abar, Cst, C, c0, growth):
    ok = []
    def need(name, cond): ok.append((name, bool(cond)))
    # 1
    Ahat = max(F(1), Cst*(Abar+1)); A2 = 12*Ahat+31; A3 = 90*Ahat+3; A0 = A2+12*A3+2; K2 = 100; cD = F(1, 100*K2)
    # 2
    ep = down(delta/(400*A0)); eps0 = down(delta/(128*A0)); vk = down(delta/(128*A0)); b0 = down(vk*delta/(256*A0))
    # 3
    th0 = down(min(F(1, 100), b0/(100*Ahat))); b5 = down(th0*ep/100); beta = down(c0*b0)
    # 4
    KA = up(128/ep+C/beta); tau = down(th0*ep*b5/(800*12*KA))
    C0 = up(growth(1/tau)*KA)                              # C_0(eps', theta_0, beta, K_A, tau)
    b1 = down(min(F(1, 4), beta/(C*KA))); K0 = up(growth(C0)*KA/b1)       # stands for 2^(C_0+2) K_A/beta_1
    th = down(c0*b0/C0); K3 = up(100/th); K4 = up(10/th); K6 = up(100*K3/th)
    e2 = down(cD*th0*ep/(3000*K6))
    m0 = up(growth(C0)*growth(K0/e2))
    t1 = down(c0*b0/m0)
    K7 = up(3*C/t1); K8 = up(max(100*K7, 3*C*K7/t1))
    e = down(min(F(1, 50), 1/K3, 1/(100*K0*K7), t1/(3*C*K7*K0), th/(600*K3*e2))); cs = e/(2*K2)
    K9 = up(4000*K4/(e*cD*th0*ep))
    # 5
    kap = down(min(1/(1000*K9), cD*th0*ep/(C*K6), F(1, 2))); eta = down(min(1/(100*K6), 1/(100*K8))); th3 = down(1/(10*K7)); etaS = down(th0*eta/C)
    # 6
    nu4 = down(c0*b0/C0); rho = down(c0*b0/(C0+m0))
    # negligible quantities: C'/(nu3 nu4) (eps_*/etaS^2+ sum eta/kappa), C_*((#E+th3^-3) nu3/nu2^2+eps_*/eta+eta_bar/eta), nu2+nu3/nu2^2, eta_bar/kappa ...
    CC = up(growth(K0*C0*K7/ep))
    nu2 = down(min(F(1, 4), rho/(8*CC))); nu3 = down(min(nu2/2, nu2**2*rho/(8*CC*(CC+th3**-3)))); eb = down(min(F(1), rho*nu3*nu4*etaS**2*kap*eta/(16*CC)))     # eb = sum eta_k^{1/2}
    es = CC*eb**2; se = eb**2
    # ---- Section 1
    need('Prop 1.2: hypotheses', ep <= F(1, 8) and eps0 <= F(1, 4) and vk < 1 and ep <= delta/(400*A0) and b0 <= vk*delta/(256*A0))
    need('Prop 1.2: contradiction', A0*(2*eps0+6*ep)+delta/128+delta/32 < delta/4)
    need('(1.2): total length <=2', F(3, 2)*(1+ep/(1-ep)) <= 2)
    # ---- Section S hypotheses
    need('S: theta_0<=1/100, eta_S<=theta_0, kappa<=1/2, nu3<=nu2/2<=1/4', th0 <= F(1, 100) and etaS <= th0 and kap <= F(1, 2) and nu3 <= nu2/2 <= F(1, 4))
    need('S: sum eta_k^{1/2}<=1', eb <= 1)
    need('(S4),(S5) with eta/8: eta_S<=c theta_0 eta', etaS <= th0*eta/C)
    # ---- Section 2
    need('beta_1<1/2', b1 < F(1, 2)); need('(2.2): 12 tau K_A <= th0 ep b5/800', 12*tau*KA <= th0*ep*b5/800)
    need('Lemma 2.1: beta_1<=c beta/K_A', C*b1*KA <= beta)
    # ---- Section 3, 4
    need('Lip(sigma_j)<=1/(100K_2)', cs <= F(1, 100*K2) and cD <= F(1, 100*K2)); need('Lip<=1/20', F(1, 100*K2) <= F(1, 20))
    need('Lemma 4.1: eps^2(1/eps+2)<1', e**2*(1/e+2) < 1); need('4.2: 2<=K_2, 4<=2K_2', K2 >= 2)
    need('4.2: |Y-y_P|<=5l', b5+F(3, 4)+2*th0*6 <= 5)
    # ---- Section 5
    need('I: theta K_3/60>1', th*K3 > 60); need('I.1: theta K_4>1', th*K4 > 1)
    need('I.2: W small', eta*4*K4 <= F(1, 10)); need('I.2: c_sigma K_9>3K_4', cs*K9 > 3*K4)
    Rp = 6*K4/cD; h = 400*Rp/(th0*ep)
    need('I.2: eps(K_9-2R\')>=h', e*(K9-2*Rp) >= h); need('I.2: 1/eps_2>=h', 1/e2 >= h); need('I.2(i): kappa K_9<=1', kap*K9 <= 1)
    need('I.2(ii): 6 kappa h<=1', 6*kap*h <= 1); need('I.2: s_j>=R', 1/e2 >= 1 and K3 >= 1)
    need('(5.2)', 1/(e*e2) >= 600*K3/th); need('prep: c_sigma(K_3+1)<=1', cs*(K3+1) <= 1)
    need('prep: Q attached', F(21, 10)*(K3+1) <= 3*K3 and 600*K3/th-1-(K3+1)/20 > 3*K3)
    need('(5.4)', 10*K3 >= 1+F(17, 10)*(K3+1)); need('c_sigma s_{j-1}>=10K_6R', 1/(2*K2*e2) >= 10*K6)
    need('II: theta K_6', th*K6 >= 1+F(17, 10)*(K3+1)); need('II: active', K6 >= F(16, 10)*(K3+1)); need('II(b): 4 delta_j<=K_6R', 4*K3 <= K6 and 4*kap*K3 <= 1)
    need('II(a): 29.4R+small<=30R', 2*(F(51, 10)+F(96, 10))+24*kap+2*eta <= 30); need('II(b): W small', eta*(K3+1) <= F(1, 10))
    need('III: sigma_{j-1}<=4K_6R', 3*K6+(1+F(17, 10)*(K3+1))/(100*K2) <= 4*K6); need('III: W small', 4*eta*K6 <= F(1, 10))
    Rp = 6*K6/cD; h = 400*Rp/(th0*ep)
    need('III: 1/eps_2-eps R\'>=h', 1/e2-e*Rp >= h); need('III: 6 kappa h<=1', 6*kap*h <= 1)
    # ---- Section 6
    need('(6.2)', C*(1/K7+K7/K8+K7*K0*e) <= c0*b0/m0)
    need('(6.4)', 1/(8*K0*e)-2 >= 1/(10*K0*e) and 1/(10*K0*e) >= 10*K7)
    need('alpha: K_7>2, 2K_8 eta<=1', K7 > 2 and 2*K8*eta <= 1); need('alpha: A_3', 3*Ahat+3+4*kap <= A3)
    need('beta: c_sigma(K_7+1)<=1', cs*(K7+1) <= 1); need('beta: attached', 2*F(105, 100)*(K7+1) <= 4*K7 and 10*K7-1-(K7+1)/20 > 4*K7)
    need('beta: 1+1.7(K_7+1)<=5K_7', 1+F(17, 10)*(K7+1) <= 5*K7); need('beta: rho_1<=l(P_0)', 10*K7 <= K8/3)
    need('beta: 10K_7 eta<=1', 10*K7*eta <= 1); need('beta: A_3', eta+90*Ahat+1 <= A3); need('beta: sigma', K8+5*K7/(100*K2) <= 2*K8)
    need('6.2: kappa rho<=r', 2*kap <= 1); need('A_0', A2+8*A3 <= A0 and 12*A3+2 <= A0)
    # ---- Section 7
    small = [nu2+nu3/nu2**2, CC/(nu3*nu4)*(es/etaS**2+se/kap), CC*((CC+th3**-3)*nu3/nu2**2+es/eta+eb/eta), CC*eb/kap, CC*se, 5*nu3]
    need('negligible quantities <= rho', all(x <= rho for x in small))
    nuq = rho
    P3 = C*beta+nuq+2*C0*(32*th+C*nu4+nuq)+2*m0*(t1+nuq)
    need('(P3)<=beta_0/4', P3 <= b0/4); P2 = 2*(etaS+Ahat*th0+se); need('(P2)<=beta_0/4', P2 <= b0/4)
    bad = [n for n, v in ok if not v]
    return len(ok), bad, dict(eps_prime='2^%d' % lg(ep), theta0='2^%d' % lg(th0), theta='2^%d' % lg(th), eps='2^%d' % lg(e),
                              K9='2^%d' % lg(K9), eta_bar='2^%d' % lg(eb))


if __name__ == '__main__':
    n = 0
    for delta, Abar, Cst, C, c0 in itertools.product([F(1), F(1, 1024)], [F(1), F(2**20)], [F(1), F(2**13)], [F(2**7), F(2**20)], [F(1, 2**30), F(1, 2**70)]):
        if not C*c0*200 <= 1: continue
        for gname, growth in [('id', lambda x: x), ('square', lambda x: x*x), ('cube', lambda x: x**3)]:
            tot, bad, info = run(delta, Abar, Cst, C, c0, growth); n += 1; print(gname, info['eps'], info['eta_bar'], flush=True)
            if bad: print('FAIL', [x.lg() for x in (delta, Abar, Cst, C, c0)], gname, bad)
    print('RESULT', n, 'choices,', tot, 'inequalities each; last:', info)
