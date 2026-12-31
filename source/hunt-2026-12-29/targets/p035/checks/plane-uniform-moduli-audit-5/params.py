"""Exact check (rational arithmetic) of every numerical inequality between the parameters that Sections 2-7 of NOTE-PLANE-UNIFORM-MODULI use.
The parameters are chosen in the order of 1.3; each `need` is one place of the text.  Absolute constants Abar, c0, C are sample values."""
from fractions import Fraction as F
from math import ceil, log2

def run(delta=F(1), Abar=10, n=2000, c0=F(1, 400), Cbig=1000, C0=None, verbose=True):
    bad = []
    def need(name, cond):
        if not cond:
            bad.append(name)
        if verbose and not cond:
            print("FAILS:", name)
    b0 = 3
    As = 200*(Abar+1); A0 = As+1
    eps1 = delta/(100*A0)          # epsilon'
    vk = delta/(32*A0)             # varkappa
    beta0 = vk*delta/(64*A0)
    th0 = c0/n
    H = ceil(1/th0)
    b5 = th0*eps1/100
    beta = c0*beta0
    # 4.
    KA = ceil(128/eps1 + Cbig/beta)
    tau = th0*eps1*b5/800/(12*KA)
    if C0 is None:
        C0 = 50                    # Lemma 2.1 gives an enormous number; its size plays no role in the inequalities below except through K0,m0
    beta1 = min(F(1, 4), beta/(Cbig*KA), (c0*beta0/(H*C0))**2)
    K0 = F(2)**(C0+2)*KA/beta1
    K2 = 100/(eps1*beta1)
    cD = 1/(100*K2)
    th = min(F(1, 10), c0*beta0/(H*C0))
    K3 = 100/th; K4 = 10/th; K6 = 100*K3/th
    eps2 = th0*eps1/(5*10**5*K2*K6)
    # m0: number of powers of two in (eps2 T, 8 K0 T) for each of C0 phases, plus C0
    num = (8*K0/eps2)
    m0 = C0*(num.numerator.bit_length()-num.denominator.bit_length()+3)
    target = c0*beta0/(H*m0)
    K7 = 3*Cbig/target
    K8 = max(100*K7, 3*Cbig*K7/target)
    ep = min(F(1, 50), K2/K3, 1/(100*K0*K7), th/(600*K3)/eps2, target/(3*Cbig*K7*K0))
    cs = ep/(2*K2)
    R1 = 6*K4/cD                   # R'/R in I.2
    h1 = 400*R1/(th0*eps1)         # h/R
    K9 = max(3*K4/cs+1, (h1/ep)+2*R1+1)
    # 5.
    # --- needs, Section 2
    need("(2.1)", 2*tau*6*KA*8/b5 <= th0*eps1/100)
    need("Lemma 2.3: 8/eps' <= KA/16", 8/eps1 <= F(KA)/16)
    need("Lemma 2.3: n beta5 <= 1", n*b5 <= 1)
    need("beta1 < 1/2", beta1 < F(1, 2))
    # --- Section 3
    need("Lip(sigma_k) <= 1/(100K2)", cs <= 1/(100*K2) and cD <= 1/(100*K2))
    need("Lemma 3.1(a) eps<=1", ep <= 1)
    # --- Section 4
    need("one class per square: 1/cD > 2", 1/cD > 2)
    need("I(p) in phase: K2 >= 2", K2 >= 2)
    need("2 K2 csigma = eps", 2*K2*cs == ep)
    need("(4.3) 2K2 >= 100/eps'", 2*K2 >= 100/eps1)
    need("(4.7) beta1 K2 >= 100/eps'", beta1*K2 >= 100/eps1)
    need("Lemma 4.1: |I'|<4l <= 2K2 l", K2 >= 2)
    need("Lemma 4.1: last phase 4l<l_b", 4/(2*K2) < 1)
    need("Lemma 4.1: two levels", ep**2*(1/ep+2) < 1)
    need("Lemma 4.1: ratio of lengths < 4", (F(3)+F(1, 50))/(1-F(1, 50)) < 4)
    # --- Section 5 (everything divided by R)
    need("I: theta K3/60 >= 1", th*K3/60 >= 1)
    need("I.1: theta K4 >= 1", th*K4 >= 1 and K4 >= 1)
    need("I.1: Lemma 2.3 room", 100*K4 >= 8)
    need("I.1 constant", 4*Abar+2*b0+4 <= As-1)
    need("I.2: sigma(x') <= 4K4", 3*K4+1/(100*K2) <= 4*K4)
    need("I.2: s_k>=R", 1/eps2 >= 1 and K3 >= 1)
    need("I.2: K9", cs*K9 > 3*K4 and ep*(K9-2*R1) >= h1)
    need("I.2: T>=h", 1/eps2 >= h1)
    need("I.2: distances <= 4R'", 1+2*R1 <= 4*R1 and 1 <= R1)
    need("Prep: delta=d", K3 < 1/(ep*eps2))
    need("Prep: l(P_k)<=R", cs*K3 <= 1 and cs*(K3+1) <= 1)
    need("Prep: Q_{k-1} contains 10K3 disc", th/(60*ep*eps2) >= 10*K3)
    need("Prep: y,y',x' in the 10K3 disc", 1+(K3+1)/20 <= 10*K3)
    need("Prep: csigma s_{k-1} >= 10 K6", 1/(2*K2*eps2) >= 10*K6)
    need("II: o is a base point of level k-1", 2*K3 <= 1/(ep*eps2))
    need("II.1: points in P", th*K6 >= max(1, K3/20, 1+(K3+1)/20, 2*K3))
    need("II.1: o active", 2*K3 <= K6)
    need("II.1(a): times 8R", F(3, 20)+6 <= 8 and F(3, 20)+1+6 <= 8 and 6 <= 8)
    need("II.1(a): room", 100*K6 >= 8*8)
    need("II.1(a) constant", 48*Abar+2*(b0+1)+16*(2*b0+2)+1+1 <= 48*Abar+150 <= As-2)
    need("II.1(b): room", 100*K6 >= 8*4*K3)
    # delta=delta_k(x)>=2R, delta'<= delta+R<=1.5delta
    need("II.1(b): times 4 delta", F(1, 20)+2 <= 4 and F(3, 2)/20+F(1, 2)+2 <= 4)
    need("II.1(b): |x1-y|<=11", 8+F(1, 20)+2 <= 11 and 8+F(3, 2)/20+F(1, 2)+2 <= 12 and 12*F(3, 2) <= 40)
    R2 = 6*K6/cD; h2 = 400*R2/(th0*eps1)
    need("II.2: sigma small => D_{k-1} small", 3*K6 < 1/(2*K2*eps2))
    need("II.2: sigma(y)<=4K6", 3*K6+(1+(K3+1)/20)/(100*K2) <= 4*K6)
    need("II.2: T(q)>=h", 1/eps2-2*ep*R2 >= h2)
    need("II.2: T(p)>=h", 1/eps2 >= h2)
    need("II.2: o within R'", 2*K3 <= R2)
    need("III.1 constant", 6*Abar+(b0+1)+2*(2*b0+2)+1 <= 6*Abar+30 <= As-1)
    need("III.1: 6Abar", F(21, 20)+4 <= 6)
    need("transversal constant", 4*b0+2 <= As-1)
    # --- Section 6
    need("(6.4)", 1/(8*K0*ep)-1 >= 1/(10*K0*ep) and 1/(10*K0*ep) >= 10*K7)
    need("K8 >= 100K7", K8 >= 100*K7)
    need("(alpha) active, K8>=3", K8 >= 3)
    need("(alpha) sigma(x)<=2K8", K8+1/(100*K2) <= 2*K8)
    need("(beta) d_k=delta_k at x", 1/(10*K0*ep)-1 >= 2*K7)
    need("(beta) l(P_k)<=rho", cs*2*K7 <= 1)
    need("(beta) |y-x0|<=K7", 1+2*K7/20 <= K7)
    need("(beta) o level k-1", 4*K7 <= 1/(8*K0*ep))
    need("(beta) o active", K8/3 >= 4*K7)
    need("(beta) x(o) in P0", 4*K7+1 <= 5*K7 <= 10*K7)
    need("(beta) room for Lemma 2.3", 100*K8/3 >= 8*3*2*K7)
    need("(beta) G6 9 delta <= 40 delta", True)
    need("(beta) N3 window", F(5, 2)*K7+b5*4*K7+5*K7 <= 12*K7 <= 20*K7)
    need("(6.2)", Cbig*(1/K7+K7/K8+K7*K0*ep) <= target)
    # --- Section 6.3
    from math import pi
    need("number of bad rotations", 6*float(th0)*4*H/pi+1 <= 9*float(th0)*H)
    need("mean over rotations", 18*th0*(n+1) <= 36*c0 and 36*c0 <= F(1, 2))
    if verbose:
        def e(x):
            x = F(x)
            return f"1e{(len(str(x.numerator))-len(str(x.denominator))):+d}"
        for nm, v in [("eps'", eps1), ("varkappa", vk), ("beta0", beta0), ("theta0", th0), ("H", H), ("beta5", b5), ("beta", beta), ("K_A", KA),
                      ("tau", tau), ("beta1", beta1), ("K0", K0), ("K2", K2), ("theta", th), ("K3", K3), ("K4", K4), ("K6", K6), ("eps2", eps2),
                      ("m0", m0), ("K7", K7), ("K8", K8), ("eps", ep), ("c_sigma", cs), ("K9", K9)]:
            print(f"{nm:9s} ~ {e(v)}")
        print("violated:", bad)
    return bad

if __name__ == "__main__":
    run()
    for Abar in (1, 3, 100):
        for n in (10, 10**4):
            for C0 in (10, 1000):
                b = run(F(1, 7), Abar, n, F(1, 1000), 10**4, C0, verbose=False)
                print(Abar, n, C0, "violated:", b)
