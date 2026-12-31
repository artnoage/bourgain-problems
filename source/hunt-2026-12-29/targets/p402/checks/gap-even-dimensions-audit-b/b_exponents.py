"""Audit B: own check of all exponent inequalities of Sections 3, 4 and 7 in exact rational arithmetic.
Every quantity is written as rho_*^E (rho_* = r^{K_*}); 'X <= Y' means E_X >= E_Y. C<=h^{-1e-6} is the room for constants."""
from fractions import Fraction as F
import itertools, sys
bad = 0
def ok(name, cond, *info):
    global bad
    if not cond:
        bad += 1
        print("FAILS", name, *info)
A = F(5,4)**25
ok("264<A<265", 264 < A < 265)
margins = {}
def le(name, EX, EY, tol, *info):
    """X <= Y with room for a constant: E_X >= E_Y + tol"""
    ok(name, EX >= EY + tol, *info)
    m = (EX - EY)/tol if tol else None
    if name not in margins or (m is not None and m < margins[name]): margins[name] = m
cnt = 0
for p in list(range(1, 41)) + [100, 1000]:
    d = 2*p + 2
    for beta in (F(1,9), F(1,10), F(1,100), F(1,10**6)):
        o1 = F(1,10**6)*beta/p
        b1 = F(1,10**5); b0 = b1/A
        om = F(1,10**5)*b0*o1/(p+1)
        for k in (1, 2, 7, 1000):
            # smallest admissible K with K>=200/om and K/1000 integer (rational bound: K = 200/om, worst case)
            K = 200/om
            KS = 10**7*k*K; N0 = 10**4*k*KS
            K3 = 100*k*K; K4 = 100*K3
            ok("K_S=1000K_4", KS == 1000*K4)
            # q: smallest integer with (5/4)^q*K*b1 >= K_S*b1
            q = 0
            while F(5,4)**q*K < KS: q += 1
            ok("q>=1", q >= 1)
            for scale, Kst in (("K", K), ("S", KS)):
                h1 = 10*om; h = (p+1)*h1
                tol = h/10**6
                rE = 1/Kst                       # r = rho_*^{1/K_*}
                K8 = Kst/1000
                TE = N0/Kst                      # T^{-1} = rho_*^{TE}
                if scale == "K": levels = {"w1": b1, "w0": b0}
                else:
                    wS = F(5,4)**q*b1*K/KS       # w_S = w_1^{(5/4)^q} = r^{K b1 (5/4)^q}
                    ok("range of w_S", b1 <= wS < F(5,4)*b1)
                    levels = {"wS": wS}
                for name, w in levels.items():
                    cnt += 1
                    info = (p, beta, k, scale, name)
                    # (3.1)
                    ok("(3.1)a", w*o1 >= 10**4*h, *info)
                    ok("(3.1)b", 1000*d*rE <= h, *info)
                    ok("(3.1)c", K8*rE >= 80*w, *info)
                    ok("(3.1)d", F(1,20) >= 4000*w, *info)
                    ok("(3.1)e", 100*p*h/beta <= F(1,10**4)*w, *info)
                    # 3.2 : errors r^{n-i'} <= T^{-2}
                    # 4.2 (4.4): rho_* <= w^3
                    le("(4.4) rho<=w^3", F(1), 3*w, tol, *info)
                    # Lemma 1.3 used at this level: r^-2 <= w^{-1/100}
                    ok("r^-2<=w^-1/100", 2*rE <= w/100, *info)
                    # Lemma 4.1
                    le("4.1 measure", beta*w/10, beta*w/20, tol, *info)
                    le("4.1 C r^-2 w<=w^{2/3}", w - 2*rE, F(2,3)*w, tol, *info)
                    le("4.1 w^{2/5}->w^{1/3}", F(2,5)*w, F(1,3)*w, tol, *info)
                    le("4.1 beta/20->beta/21", beta*w/20, beta*w/21, tol, *info)
                    # Lemma 4.2
                    le("4.2 C r^-2 w^{3/4}<=w^{7/10}", F(3,4)*w - 2*rE, F(7,10)*w, tol, *info)
                    le("4.2 eps1=Cw^2<=w/2", 2*w, w, tol, *info)
                    le("4.2 (iii) measure", F(7,10)*beta*w - o1*w - d*rE, o1*w, tol, *info)
                    le("4.2 near pairs", beta*w, F(4,5)*o1*w, tol, *info)
                    le("4.2 square", o1*w, F(4,5)*o1*w, tol, *info)
                    le("4.2 indices", F(2,5)*o1*w - 2500*h, o1*w/7, tol, *info)
                    # Lemma 4.3
                    le("4.3 sigma>=C eps", F(3,4)*w, F(1,4)*w, tol, *info)
                    le("4.3 measure", beta*w/2 - o1*w - 2500*h, beta*w/5, tol, *info)
                    le("4.3 use w^{7/2}", F(7,2)*w - 3*rE, w, tol, *info)
                    # r^{-3*4K8} rho^{1/23} <= rho^{1/40} <= w
                    ok("4.3 use 1/23", F(1,23) - 12*K8*rE >= F(1,40) and F(1,40) >= w, *info)
                # Prop 3.3: M in [rho^-1, rho^-3], tau=M^-6
                for m in (F(1), F(3,2), F(3)):
                    le("3.3 M^{-3om}>=C h1", h1, 3*om*m, tol, p, beta, k, scale, m)
                    le("3.3 M^{-3/4}+tau<=rho^{1/2}", F(3,4)*m, F(1,2), tol, p, beta, k, scale, m)
                    le("3.3 T^-2", 2*TE, F(1,2), tol, p)
                # windows: K'<=3K_*; splitting fits: (2k+1)*6K' + ... <= N0-3K_*
                ok("space for a splitting", (2*k+1)*6*3*Kst <= N0 - 3*Kst, p, k, scale)
                # 7.3: lambda+T lambda^2 <= C T^{-1+6K_S/N0} <= C r   (T=r^{-N0})
                ok("7.3", -1 + 6*KS/N0 <= -1/N0, p, k)
            ok("w1<=w0^{12*22}", b1/22 >= 12*b0)
            ok("w0^{1000}<=w1", b1 <= 1000*b0)
            # space inside (0,4N0): K8, etc
print("cases:", cnt, " failures:", bad)
for n, m in margins.items(): print(f"  {n:35s} smallest margin (in units of the room h^1e-6): {float(m):.3g}")
