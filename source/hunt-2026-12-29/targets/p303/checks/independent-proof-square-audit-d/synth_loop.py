"""Evaluate the loop formula (6.5) with the exact shift operators for the synthetic model of synth.py and compare
   Case I : Delta_ff/(2 pi i t^3)  -> K'(tL)     (6.16)
   Case II: (Delta_ff - t^3 delta_3)/(2 pi i t^5)  -> K'(t^2 L)   (6.19)
   Case I/II: leading coefficients of delta_1 (xx), delta_2 (xf).
usage: synth_loop.py case seed [ext]"""
import sys
sys.argv = sys.argv[:3] + [a for a in sys.argv[3:] if a == 'ext']
from synth import *
I = mp.mpc(0, 1); tp = 2*mp.pi*I; ip = mp.pi*I

def Delta(t, L, n=64):
    """T^# Delta(t,L) T for real t>0, real L"""
    V, F = Vt(t), Ft(t); T = mp.matrix(4, 4); G2 = (M0 + t*M1p)*F
    for i in range(4):
        T[i, 0], T[i, 1], T[i, 2], T[i, 3] = V[i, 0], V[i, 1], G2[i, 0], G2[i, 1]
    tot = mp.zeros(4)
    # xi = sin^2-type substitution is not enough for logs: tanh-sinh, xi = 1/(1+exp(-pi sinh(u)))
    h = mp.mpf(1)/12; N = int(mp.mpf('3.4')/h)
    for k in range(-N, N+1):
        u = k*h; q = mp.pi*mp.sinh(u)
        xi = 1/(1 + mp.e**(-q)); xm = 1/(1 + mp.e**q); w = h*mp.pi*mp.cosh(u)*xi*xm
        s = t*xi; smt = -t*xm
        U1, U2 = u1 + t*u1p, u2 + t*u2p
        a1 = d1*U1*U1.H + s*A1 + s*(s*B1 + t*B1p)
        a2 = d2*U2*U2.H + smt*A2 + smt*(s*B2 + t*B2p)
        Mr = M0 + s*M1 + t*M1p + s*t*M2
        l1, l2 = L + mp.log(xi), L + mp.log(xm)
        c1, c2 = {}, {}
        def NN(i, j):
            if (i, j) not in c1: c1[i, j] = ((Mr + (l1 + i*tp)*a1 + (l2 + ip + j*tp)*a2)**-1)*T
            return c1[i, j]
        def Ns(i, j):   # N^#(m) with m1 = l1 + i 2pi i, m2 = l2 - i pi + j 2 pi i ; T^# N^#
            if (i, j) not in c2: c2[i, j] = T.H*((Mr.H + (l1 + i*tp)*a1.H + (l2 - ip + j*tp)*a2.H)**-1)
            return c2[i, j]
        # P = S(ABab - 1 + b - Aab + A - ABb);  A,B: l-shifts, a,b: m-shifts
        X = Ns(1, 1)*NN(1, 1) - Ns(0, 0)*NN(0, 0) + Ns(0, 1)*NN(0, 0) - Ns(1, 1)*NN(1, 0) + Ns(0, 0)*NN(1, 0) - Ns(0, 1)*NN(1, 1)
        tot += X*w
    return tot*t/(2*mp.pi)

def imform(A, B): return (A.H*B - B.H*A)/(2*I)          # matrix of Im<Af,Bf>
def quad01(f, n=40):
    x = mp.mpf(0); tot = mp.zeros(2)
    ctx.dps = DPS
    for xx, w in gl_nodes(n):
        x = (mp.mpf(xx.mid().str(DPS, radius=False)) + 1)/2; tot += f(x)*mp.mpf(w.mid().str(DPS, radius=False))/2
    return tot
D0 = F0.H*M0*F0
sh = lambda A: "[" + "; ".join(", ".join(mp.nstr(A[i, j], 9) for j in range(A.cols)) for i in range(A.rows)) + "]"
ffb = lambda A: mp.matrix([[A[2, 2], A[2, 3]], [A[3, 2], A[3, 3]]])
xfb = lambda A: mp.matrix([[A[0, 2], A[0, 3]], [A[1, 2], A[1, 3]]])
xxb = lambda A: mp.matrix([[A[0, 0], A[0, 1]], [A[1, 0], A[1, 1]]])

if CASE == 1:
    al1, al2 = F0.H*A1*F0, F0.H*A2*F0
    def Kp(lam):
        def f(x):
            DD = (D0 + lam*(x*al1 - (1-x)*al2))**-1
            return 2*x*(1-x)*imform(DD*al1*DD*D0, DD*al2*DD*D0)
        return quad01(f)
    for lam in ('-0.02', '-0.3', '0.2'):
        lam = mp.mpf(lam)
        for t in ('1e-12', '1e-20'):
            t = mp.mpf(t); D = Delta(t, lam/t)
            print("lam=%s t=%s  Delta_ff/(2 pi i t^3) =" % (mp.nstr(lam, 3), mp.nstr(t, 3)), sh(ffb(D)/(tp*t**3)))
        print("        K'(lam) by (6.16)               =", sh(Kp(lam)))
else:
    # second order data
    h = mp.mpf('1e-40'); Fd = (Ft(h) - Ft(-h))/(2*h)
    Vtil = V0*(V0.H*V0)**-1
    def al2nd(j, s, t):
        A = A1 if j == 1 else A2; s1 = s if j == 1 else s - t
        B = (s*B1 + t*B1p) if j == 1 else (s*B2 + t*B2p)
        # F(t)^* a_j F(t), second order: (F0+tF')^*[s1*A + s1*B](F0+tF'), the u_j u_j^* term drops out exactly
        return s1*(t*(Fd.H*A*F0 + F0.H*A*Fd) + F0.H*B*F0)
    # frame (V(t),F(t)): FU block of a_j(s,t) to first order: rows c_j^{(i)} = coefficients of c_j f in the basis V
    C1, C2 = Vtil.H*A1*F0, Vtil.H*A2*F0
    d = [d1, d2]
    def betas(x):
        s, t = x, mp.mpf(1)
        row = lambda M, i: mp.matrix([[M[i, 0], M[i, 1]]])
        p = [s*row(C1, i) + (s-t)*row(C2, i) for i in range(2)]
        pt = [s*row(C1, i).H + (s-t)*row(C2, i).H for i in range(2)]
        b = []
        for j in (1, 2):
            sj, Cj = (s, C1) if j == 1 else (s-t, C2)
            X = al2nd(j, s, t)
            for i in range(2):
                X -= (sj*row(Cj, i).H*p[i] + pt[i]*sj*row(Cj, i))/d[i]
            X += pt[j-1]*p[j-1]/d[j-1]
            b.append(X)
        return b
    if EXT: print("note: in the extremum case c~ is not c^*; Case II only for saddles")
    def Kp(lam):
        def f(x):
            b1, b2 = betas(x); DD = (D0 + lam*(b1 + b2))**-1
            return -2*imform(DD*b1*DD*D0, DD*b2*DD*D0)
        return quad01(f)
    for lam in ('-0.02', '-0.3', '0.2'):
        lam = mp.mpf(lam)
        for t in ('1e-12', '1e-20'):
            t = mp.mpf(t); L = lam/t**2; D = Delta(t, L)
            print("lam=%s t=%s  Delta_ff/(2 pi i t^5) =" % (mp.nstr(lam, 3), mp.nstr(t, 3)), sh(ffb(D)/(tp*t**5)))
        print("        K'(lam) by (6.19)               =", sh(Kp(lam)))
# leading coefficients of delta_1, delta_2 at large real L, t tiny
Fm = F0; Vtil = V0*(V0.H*V0)**-1; W = Vtil - Fm*D0**-1*Fm.H*M0*Vtil; GW = W.H*W
for L in ('-1e8', '-1e10'):
    L = mp.mpf(L); t = mp.mpf('1e-60')
    D = Delta(t, L); print("L=%s: L^4 delta_1^xx ="%mp.nstr(L, 3), sh(xxb(D)*L**4/t), "\n     L^k delta_2^xf/(-2 pi i k') =", sh(xfb(D)/t**2*(L**2/(-tp) if CASE == 1 else L**3/(-2*tp))))
print("prediction -3*2*pi*i*Phi_3: (1,2) entry:", mp.nstr(-3*tp*GW[0, 1]/(3*I*mp.conj(d1)*d2), 9))
if CASE == 1:
    al1, al2 = F0.H*A1*F0, F0.H*A2*F0
    r1 = (I/2)*(W[:, 0].H*Fm*D0**-1*al2)/mp.conj(d1); r2 = (I/2)*(W[:, 1].H*Fm*D0**-1*al1)/mp.conj(d2)
    print("g  (6.15):", sh(mp.matrix([[r1[0], r1[1]], [r2[0], r2[1]]])))
else:
    C1, C2 = Vtil.H*A1*Fm, Vtil.H*A2*Fm; BB = mp.matrix([[C2[0, 0], C2[0, 1]], [C1[1, 0], C1[1, 1]]])
    print("b_2 (6.17):", sh((I/4)*mp.diag([1/mp.conj(d1), 1/mp.conj(d2)])*GW*mp.diag([1/d1, 1/d2])*BB))
