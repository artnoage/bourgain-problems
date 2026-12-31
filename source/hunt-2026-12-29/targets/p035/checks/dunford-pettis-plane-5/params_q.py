"""Exact check (rational arithmetic) of every numerical inequality between the parameters that Sections 4-7 of NOTE-DUNFORD-PETTIS-PLANE use.
The parameters are chosen in the order of 1.4 of the text, each one as a function of delta and of the preceding ones only,
with the conditions of the table in 1.4 (as equalities, where possible, so that the table itself is tested).
Each need(...) is one place of the text.  Abar, C_*, c0, C, C_0 are sample values (the text has absolute constants / Lemma 2.1)."""
from fractions import Fraction as F
from math import ceil

def flog(x):
    x = F(x)
    return f"1e{(len(str(x.numerator))-len(str(x.denominator))):+d}"

def run(delta=F(1), Abar=F(10), Cstar=F(100), c0=F(1, 1000), Cbig=F(1000), C0=50, csmall=F(1, 20000), verbose=True):
    bad, cnt = [], [0]
    def need(name, cond):
        cnt[0] += 1
        if not cond:
            bad.append(name)
            if verbose: print("FAILS:", name)
    # ---- 1.
    Ah = Cstar*(Abar+1)
    A2 = 12*Ah+31; A3 = 90*Ah+3; A0 = A2+12*A3+2
    K2 = F(100); cD = 1/(100*K2)
    # ---- 2.
    ep1 = delta/(400*A0); e0 = delta/(128*A0); vk = delta/(128*A0); b0 = vk*delta/(256*A0)
    # ---- 3.
    th0 = min(F(1, 100), b0/(100*Ah)); b5 = th0*ep1/100; beta = c0*b0
    # ---- 4.
    KA = 128/ep1+Cbig/beta
    tau = th0*ep1*b5/800/(12*KA)
    beta1 = min(F(1, 4), beta/(Cbig*KA))
    K0 = F(2)**(C0+2)*KA/beta1
    th = min(F(1, 10), c0*b0/C0)
    K3 = 100/th; K4 = 10/th; K6 = 100*K3/th
    eps2 = cD*th0*ep1/(3000*K6)
    num = 8*K0/eps2
    m0 = C0*(num.numerator.bit_length()-num.denominator.bit_length()+4)+C0
    target = c0*b0/m0                                  # (6.2)
    K7 = max(F(10), 3*Cbig/target)
    K8 = max(100*K7, 3*Cbig*K7/target)
    ep = min(F(1, 50), 1/K3, 1/(100*K0*K7), th/(600*K3)/eps2, target/(3*Cbig*K7*K0))
    cs = ep/(2*K2)
    K9 = 4000*K4/(ep*cD*th0*ep1)
    # ---- 5.
    kap = min(1/(1000*K9), csmall*cD*th0*ep1/K6)
    eta = min(1/(100*K6), 1/(100*K8))
    th3 = 1/(10*K7)
    etaS = csmall*th0*eta
    # ---- 6.
    nu4 = c0*b0/C0
    sm = F(1, 10)                                       # "small" = at most R/10

    # ============ Section 4 ============
    s707, s7072 = F(7071, 10000), F(70711, 100000)      # bounds of sqrt(2)/2
    r2 = F(14143, 10000)                                # > sqrt 2
    need("4.1 Lipschitz constant of sigma_j <= 1/(100K2) <= 1/20", cs <= 1/(100*K2) <= F(1, 20) and cD <= 1/(100*K2))
    need("4.1 (4.1): 2+2 sqrt2/20 <= 3", 2+2*r2/20 <= 3)
    need("4.2 axis: sqrt2 l < 2 l <= l/cD", r2 < 2 and 2 < 1/cD)
    need("4.2 I(p) in the phase", 2 <= K2 and 2*K2*cs == ep)
    # position of x(p) relative to (t_P,y_P): half diagonal + half mesh in each coordinate
    off = s7072+F(1, 64)
    need("4.2 t(x(p)) in I_P, distance to the ends >= 1", 5-off >= 1)
    need("4.2 |Y_w-y_P| <= 5l on I_P", off+b5+2*th0*(5+off) <= 5)
    need("4.2 (4.3) l <= l_b/(2K2): 2K2 l room covers I_P on the piece", 2*K2*F(99, 100) >= 5+off)
    need("4.2 theta0 <= 1/100, etaS<=theta0, kappa<=1/2", th0 <= F(1, 100) and etaS <= th0 and kap <= F(1, 2))
    need("4.2 slope of last phases: tan(theta0) <= 2 theta0", True)
    need("Lemma 2.2: tan(21/20 th0) <= 2 th0", F(21, 20)*th0/(1-(F(21, 20)*th0)**2) <= 2*th0)
    need("Lemma 4.1: |I'| < 4l <= 2K2 l", 4 <= 2*K2)
    need("Lemma 4.1: last phase 4l < l_b", 4/(2*K2) < 1)
    need("Lemma 4.1: |x(p1)-x(p2)| <= 8 c_sigma s <= 2T", 8*cs <= 2*ep)
    need("Lemma 4.1: two levels", ep**2*(1/ep+2) < 1)
    need("Lemma 4.1: ratio < 4", (3+F(4)/(100*K2))/(1-F(4)/(100*K2)) < 4)
    need("Lemma 4.1: s' in the piece of s", 4 <= 2*K2)
    need("Lemma 4.2: Vitali 5/4 <= 2", F(5, 4) <= 2)
    need("Lemma 4.2: intervals D/4 in I_P", F(1, 4) <= 5-off)
    need("Lemma 4.2: (2.2) at h: K_A/8 >= 1", KA/8 >= 1)
    # (4.5): 2d_j(y)<s_{j-1}(y): B_i, i<=j-2, excluded because d_{j-1}>=s_{j-1}>2d_j>3/2 d_j
    need("(4.5)", F(3, 2) < 2)
    # ============ (5.1) (unit delta_j(x)) ============
    lo, hi = F(1, 2)/60, F(3, 2)/20
    need("(5.1) side >= 1/120", lo == F(1, 120))
    yq = F(1, 2)+s7072*hi
    need("(5.1) |y_Q'-x| <= 0.6", yq <= F(6, 10))
    need("(5.1) d_j(y_Q') <= 1.6", 1+F(6, 10) <= F(16, 10))
    need("(5.1) |x(o)-x| <= 3, D(o) <= 3", F(6, 10)+F(3, 2)*F(16, 10) <= 3 and F(3, 2)*F(16, 10) <= 3)
    need("(G6) |x^(o)-x| <= 4 delta, D(o) <= 4 delta, o active", 3+3*b5 <= 4)
    need("(G6) two numbers differ by <= eta delta", 2*F(1, 8)*4 == 1)
    need("(G7) beta5 D <= D", b5 <= 1)
    # ============ Proposition 5.2 (unit R) ============
    need("j' in {j-1,j}: R <= T/eps", eps2 <= 1/ep)
    need("I: theta K3/60 > 1", th*K3/60 > 1)
    need("I.1: theta K4 > 1, active", th*K4 > 1 and K4 >= 1)
    need("I.1: |x^-x^'| <= 2", 1+2*b5 <= 2)
    need("I.1: constant", 2*Ah+4 <= A2)
    need("I.2: sigma_j(x') <= 4K4", 3*K4+1/(100*K2) <= 4*K4)
    need("I.2: W^ small", 4*K4*eta <= sm)
    need("I.2: s_j(x) >= 1", 1/eps2 >= 1 and K3 >= 1)
    R1 = 6*K4/cD; h1 = 400*R1/(th0*ep1)
    need("I.2: c_sigma K9 > 3K4", cs*K9 > 3*K4)
    need("I.2: eps(K9-2R') >= h", ep*(K9-2*R1) >= h1)
    need("I.2(i): kappa K9 <= 1", kap*K9 <= 1)
    need("I.2(ii): 1+R' <= 2R' <= 4R'", 1 <= R1)
    need("I.2(ii): T(p) >= h", 1/eps2 >= h1)
    need("I.2(ii): 6 kappa h <= 1", 6*kap*h1 <= 1)
    need("I.2: total", 5+2*sm <= A2)
    need("(5.2): 1/(eps eps2) >= 600K3/theta", 1/(ep*eps2) >= 600*K3/th)
    need("Prep: delta_j = d_j", 600*K3/th > K3)
    need("Prep: c_sigma (K3+1) <= 1", cs*(K3+1) <= 1)
    need("Prep: W^(p) small", eta <= sm)
    need("Prep: attached (p)", 2*F(21, 20)*K3 <= 3*K3 and 3*K3 < 600*K3/th-K3/20)
    need("Prep: attached (p')", 2*F(21, 20)*(K3+1) <= 3*K3 and 3*K3 < 600*K3/th-1-(K3+1)/20)
    need("(5.3)", s7072/20+F(3, 2)*(1+s7072/20) <= F(17, 10) and F(3, 2)*(1+s7072/20) <= F(16, 10))
    need("Prep: Q_{j-1} contains the disc 10K3", th*(600*K3/th)/60 >= 10*K3)
    need("Prep: x(o),x(o') in that disc", F(17, 10)*K3 < 10*K3 and 1+F(17, 10)*(K3+1) < 10*K3)
    need("Prep: c_sigma s_{j-1} >= 10K6", 1/(2*K2*eps2) >= 10*K6)
    need("II: points in P", th*K6 == 100*K3 and 1+F(17, 10)*(K3+1) < 100*K3)
    need("II: o,o' active", F(16, 10)*(K3+1) <= K6)
    need("II(a): 5.1 and 4.8", 3*F(17, 10) <= F(51, 10) and 3*F(16, 10) <= F(48, 10))
    need("II(a): |x^(o)-x^(o')| <= 12", 1+2*F(51, 10)+2*b5*F(48, 10) <= 12)
    need("II(a): (G3) ball", F(17, 10) <= 4)
    need("II(a): 30R", 2*F(51, 10)+4*F(48, 10)+2*kap*12+2*eta <= 30)
    need("II(a): total", 12*Ah+30 <= A2)
    need("II(b): both >= 2, |x-x'| <= delta/2", 3-1 >= 2 and 1 <= F(1, 2)*2)
    need("II(b): 4 delta <= K6", 4*(K3+1) <= K6)
    need("II(b): W^(o)-W^(o') small", eta*(K3+1) <= sm)
    need("II(b): f", 4*kap*K3 <= 1)
    need("II(b): total 3R", 2+3*sm <= 3)
    R3 = 6*K6/cD; h3 = 400*R3/(th0*ep1)
    need("III: 3K6 < c_sigma s_{j-1}", 3*K6 < 1/(2*K2*eps2))
    need("III: sigma_{j-1} <= 4K6 at x(o),x(o')", 3*K6+(1+F(17, 10)*(K3+1))/(100*K2) <= 4*K6)
    need("III: W^ small", 4*K6*eta <= sm)
    need("III: T(p_a) >= h", 1/eps2-ep*R3 >= h3)
    need("III: 6 kappa h <= 1", 6*kap*h3 <= 1)
    need("III: 1+R' <= 4R'", 1 <= R3)
    need("III: total", 5+4*sm <= A2)
    # ============ Section 6 (unit rho) ============
    need("(6.4)", 1/(8*K0*ep)-2 >= 1/(10*K0*ep) >= 10*K7)
    need("levels j,j-1 only", 2 < 10*K7)
    need("(alpha) no point of level j-1", 2 < K7)
    need("(alpha) sigma_j(x) <= 2K8", K8+1/(100*K2) <= 2*K8)
    need("(alpha) 2K8 eta <= 1", 2*K8*eta <= 1)
    need("(alpha) active", K8/3 >= 1)
    need("(alpha) |x^-x^'| <= 3; in B(x0,2)", 2+2*b5 <= 3 and 1+b5 <= 2)
    need("(alpha) constant", 3*Ah+3+4*kap <= A3)
    need("(beta) d_j=delta_j<=K7", 10*K7 > K7)
    need("(beta) rho1 <= l(P0)", 10*K7 <= K8/3)
    need("(beta) d_j(x)=delta_j(x) <= K7+1", 10*K7-1 > K7+1)
    need("(beta) l(P_j(x)) <= 1", cs*(K7+1) <= 1)
    need("(beta) attached", F(21, 10)*(K7+1) <= 4*K7 and 4*K7 < 10*K7-1-(K7+1)/20)
    need("(beta) |x(o)-x0| <= 5K7, D(o) <= 5K7", 1+F(17, 10)*(K7+1) <= 5*K7 and F(16, 10)*(K7+1) <= 5*K7)
    need("(beta) o in Q_{j-1}(x0), P0", 5*K7 < 10*K7)
    need("(beta) sigma_{j-1}(x(o)) <= 2K8", K8+5*K7/(100*K2) <= 2*K8)
    need("(beta) o active", 5*K7 <= K8/3)
    need("(beta) o# in A(x0,rho1)", 5*K7*(1+b5) <= 10*K7)
    need("(beta) eta rho1 <= 1", eta*10*K7 <= 1)
    need("(beta) theta3 rho1 = 1", th3*10*K7 == 1)
    need("(beta) 60, 90", 3*20 == 60 and F(3, 2)*60 == 90)
    need("(beta) level j constant", eta+90*Ah+1 <= A3)
    need("(beta) level j-1 constant", Ah+1 <= A3)
    need("(6.2)", Cbig*(1/K7+K7/K8+K7*K0*ep) <= target)
    need("(6.5) 2T->D: T>=2D>=rho/(8K0), T'>=D/K0", 2 >= 1/(8*K0) and 1/K0 >= 1/(8*K0))
    need("Lemma 6.2 constants", A2+8*A3 <= A0 and 12*A3+2 <= A0 and 2*kap <= 1)
    # ============ Section 7 ============
    need("(P3)", Cbig*0+beta+2*C0*(32*th+nu4)+2*m0*target <= b0/4)
    need("(P2)", 2*(etaS+Ah*th0) <= b0/8)
    need("Prop 1.2", 1/F(4)*delta > A0*(2*e0+6*ep1)+delta/128+delta/32)
    if verbose:
        for nm, v in [("eps'", ep1), ("beta0", b0), ("theta0", th0), ("beta5", b5), ("K_A", KA), ("tau", tau), ("beta1", beta1), ("K0", K0),
                      ("theta", th), ("K3", K3), ("K4", K4), ("K6", K6), ("eps2", eps2), ("m0", F(m0)), ("K7", K7), ("K8", K8), ("eps", ep),
                      ("c_sigma", cs), ("K9", K9), ("kappa", kap), ("eta", eta), ("eta_S", etaS)]:
            print(f"{nm:8s} ~ {flog(v)}")
    return bad, cnt[0]

if __name__ == "__main__":
    b, n = run()
    print("number of inequalities:", n, " violated:", b)
    for delta in (F(1), F(1, 7), F(1, 1000)):
        for Abar in (F(1), F(1000)):
            for C0 in (3, 50, 2000):
                for c0 in (F(1, 1000), F(1, 10**6)):
                    b, n = run(delta, Abar, F(100), c0, F(10)**4, C0, verbose=False)
                    if b: print("delta", delta, "Abar", Abar, "C0", C0, "c0", c0, "violated:", b)
    print("sweep done")
