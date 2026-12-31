"""Audit 3: a potential with infinitely many OPEN and infinitely many CLOSED gaps.
q_s(x) = pi^2 (4 s cos 2 pi x - 2 s^2 cos 4 pi x)   (Whittaker-Hill equation with m = 1: y = exp(-s cos 2 pi x) u gives Ince's equation).
All gaps with even n are closed, all gaps with odd n are open (s != 0).  So the curve s -> q_s stays in {I_n = 0 for n even} and
h = I'(s) has h_n = 0 where I_n = 0: exactly the situation of Theorem 4 with S = odd numbers.
Everything from the differential equation.  H(q_s) = pi^2 (A^2 + 4 B^2) + (3/4) A^2 B for q = A cos 2 pi x + B cos 4 pi x."""
import sys
from mpmath import mp, mpf, pi, cos, sqrt, asinh, nstr, factorial
import hess_delta as hd
import mathieu as ma
mp.dps = 50
hd.NQ = 1500; hd.CH = [cos((mpf(i)+mpf(1)/2)*pi/hd.NQ) for i in range(hd.NQ)]
NT = 90; STEPS = 8

def AB(s): return 4*pi**2*s, -2*pi**2*s**2

def half(s, lam):
    A, B = AB(s); h = mpf(1)/(2*STEPS); vals = [[mpf(1), mpf(0)], [mpf(0), mpf(1)]]
    for st in range(STEPS):
        x0 = st*h; q = [mpf(0)]*NT
        for amp, w in ((A, 2*pi), (B, 4*pi)):
            c0 = cos(w*x0); s0 = mp.sin(w*x0)
            for k in range(NT): q[k] += amp*w**k/factorial(k)*(c0, -s0, -c0, s0)[k % 4]
        q[0] -= lam; new = []
        for y0, y1 in vals:
            y = [y0, y1]
            for k in range(NT-2): y.append(mp.fsum(q[j]*y[k-j] for j in range(k+1))/((k+1)*(k+2)))
            v = mpf(0); d = mpf(0)
            for k in reversed(range(NT)): v = v*h+y[k]
            for k in reversed(range(1, NT)): d = d*h+k*y[k]
            new.append([v, d])
        vals = new
    return vals[0][0], vals[0][1], vals[1][0], vals[1][1]

ma.half = half                                                             # disc, edges, actions of mathieu.py now use this potential

def start(s, N):
    import numpy as np
    from scipy.linalg import eigvalsh
    M = 40; A, B = [float(x) for x in AB(s)]; p2 = float(pi)**2
    def mat(d):
        n = len(d); return np.diag(d)+A/2*(np.eye(n, k=1)+np.eye(n, k=-1))+B/2*(np.eye(n, k=2)+np.eye(n, k=-2))
    ep = eigvalsh(mat([p2*4*k*k for k in range(-M, M+1)])); ea = eigvalsh(mat([p2*(2*k+1)**2 for k in range(-M, M)])); st = [ep[0]]
    for n in range(1, N+1): e = ea if n % 2 else ep; st += [e[n-1], e[n]]
    return st

if __name__ == "__main__":
    s = mpf(sys.argv[1]); N = int(sys.argv[2]); E = ma.edges(s, N, start(s, N)); A, B = AB(s)
    print("s =", nstr(s, 5), " lambda_0 + 2 pi^2 s^2 =", nstr(E[0]+2*pi**2*s**2, 3))
    print("widths of the gaps 1..%d:" % N, [nstr(E[2*n]-E[2*n-1], 5) for n in range(1, N+1)])
    S = list(range(1, N+1, 2)); Eo = [E[0]]+[x for n in S for x in (E[2*n-1], E[2*n])]; g = len(S)
    I = ma.actions(s, Eo); print("I_n, n odd:", [nstr(x, 6) for x in I])
    L2 = (A*A+B*B)/4; print("sum 2 pi n I_n / (int q^2/2) - 1 =", nstr(sum(2*pi*n*x for n, x in zip(S, I))/L2-1, 3))
    Hq = lambda t: (lambda a, b: pi**2*(a*a+4*b*b)+mpf(3)/4*a*a*b)(*AB(t))
    C = hd.Curve(Eo); P, al, r = C.quasi_energy(); mm = C.moments()
    print("band integrals over pi (n_k - n_(k-1)) - 1:", nstr(max(abs(b/(pi*(1 if k == 0 else 2))-1) for k, b in enumerate(C.bands())), 3), "  H = -16 a_2 / H(q) - 1 =", nstr(C.H()/Hq(s)-1, 3))
    e = mpf(10)**(-10); full = lambda t: (lambda EE: [EE[0]]+[x for n in S for x in (EE[2*n-1], EE[2*n])])(ma.edges(t, N, E))
    Ip = ma.actions(s+e, full(s+e)); Im = ma.actions(s-e, full(s-e)); h = [(x-y)/(2*e) for x, y in zip(Ip, Im)]; h2 = [(x-2*z+y)/e**2 for x, y, z in zip(Ip, Im, I)]
    d1 = (Hq(s+e)-Hq(s-e))/(2*e); dd = (Hq(s+e)-2*Hq(s)+Hq(s-e))/e**2
    print("h_n = I_n'(s), n odd:", [nstr(x, 6) for x in h]); print("dH/ds = %s   2 sum alpha_n h_n = %s" % (nstr(d1, 15), nstr(2*sum(x*y for x, y in zip(al, h)), 15)))
    dot = lambda c: (ma.disc(s+e, c)[0]-ma.disc(s-e, c)[0])/(2*e)
    print("Delta-dot at the closed gaps c_n, n even:", [nstr(dot((E[2*n-1]+E[2*n])/2), 3) for n in range(2, N+1, 2)], "  at c_n, n odd:", [nstr(dot(c), 5) for c in C.c])
    d2 = dd-2*sum(x*y for x, y in zip(al, h2)); tot = low = mpf(0)
    for n in range(g): D2 = ma.disc(s, C.c[n])[1]; z = dot(C.c[n])**2/D2; tot += 4*r[n]*z; low += 48*mm[n]*z
    print("d2H[h,h] from the curve q_s : %s\n(4.6), all open gaps n <= N : %s\nlower bound (4.12) for -d2H : %s   ratio %s" % (nstr(d2, 15), nstr(tot, 15), nstr(low, 15), nstr(-d2/low, 8)))
    print("r_n/(-12 m_n):", [nstr(-x/(12*y), 8) for x, y in zip(r, mm)])
