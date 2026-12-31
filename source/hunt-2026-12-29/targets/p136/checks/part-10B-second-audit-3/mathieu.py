"""Audit 3: test on a potential with infinitely many open gaps, q_a(x) = 2 a cos 2 pi x (all gaps are open for a != 0).
Everything comes from the differential equation -y'' + q y = lambda y, not from a finite-gap construction:
  edges, v_n, I_n(a) by (4.3), c_n, Delta, d/da Delta at fixed lambda.
H(q_a) = 4 pi^2 a^2, so with h = I'(a):  d^2 H(I)[h,h] = 8 pi^2 - sum_n (dH/dI_n) I_n''(a),  dH/dI_n = 2 alpha_n.
alpha_n, r_n, m_n are computed from the edges of the first N gaps (the later ones have width < 1e-20).
Compared with (4.6) and (4.12).  Also: int q^2/2 = sum 2 pi n I_n and arccosh(Delta/2) ~ kappa - int q^2/(8 kappa^3) + H/(16 kappa^5)."""
import sys
from mpmath import mp, mpf, pi, cos, sqrt, asinh, nstr, factorial, acosh, sinh, cosh
import hess_delta as hd
mp.dps = 50
hd.NQ = 1500; hd.CH = [cos((mpf(i)+mpf(1)/2)*pi/hd.NQ) for i in range(hd.NQ)]
NT = 80; STEPS = 6

def half(a, lam):
    """y1, y1', y2, y2' at x = 1/2"""
    h = mpf(1)/(2*STEPS); vals = [[mpf(1), mpf(0)], [mpf(0), mpf(1)]]
    for s in range(STEPS):
        x0 = s*h; w = 2*pi; c0 = cos(w*x0); s0 = mp.sin(w*x0)
        q = [2*a*w**k/factorial(k)*[c0, -s0, -c0, s0][k % 4] for k in range(NT)]; q[0] -= lam
        new = []
        for y0, y1 in vals:
            y = [y0, y1]
            for k in range(NT-2): y.append(mp.fsum(q[j]*y[k-j] for j in range(k+1))/((k+1)*(k+2)))
            v = mpf(0); d = mpf(0)
            for k in reversed(range(NT)): v = v*h+y[k]
            for k in reversed(range(1, NT)): d = d*h+k*y[k]
            new.append([v, d])
        vals = new
    return vals[0][0], vals[0][1], vals[1][0], vals[1][1]

def disc(a, lam):
    y1, d1, y2, d2 = half(a, lam); return 2+4*d1*y2, 16*y1*d1*y2*d2         # Delta, Delta^2-4

def secant(f, x0, x1):
    f0, f1 = f(x0), f(x1)
    for _ in range(60):
        if f1 == f0: break
        x2 = x1-f1*(x1-x0)/(f1-f0); x0, f0, x1 = x1, f1, x2; f1 = f(x1)
        if abs(x1-x0) < mpf(10)**(-mp.dps+8)*(1+abs(x1)): break
    return x1

def edges(a, N, start=None):
    """lambda_0, lambda_n^+-, n <= N, as zeros of y1'(1/2), y2(1/2) (n even) and y1(1/2), y2'(1/2) (n odd)"""
    import numpy as np
    from scipy.linalg import eigvalsh
    M = 40; E = []
    if start is None:
        af = float(a); p2 = float(pi)**2
        per = np.diag([p2*4*k*k for k in range(-M, M+1)])+af*(np.eye(2*M+1, k=1)+np.eye(2*M+1, k=-1))
        ant = np.diag([p2*(2*k+1)**2 for k in range(-M, M)])+af*(np.eye(2*M, k=1)+np.eye(2*M, k=-1))
        ep = eigvalsh(per); ea = eigvalsh(ant); start = [ep[0]]
        for n in range(1, N+1):
            e = ea if n % 2 else ep; i = (n-1) if n % 2 else n-1
            start += [e[i], e[i+1]]
    out = [secant(lambda l: half(a, l)[1], mpf(start[0]), mpf(start[0])+mpf(10)**(-6))]
    for n in range(1, N+1):
        i, j = (0, 3) if n % 2 else (1, 2); lo, hi = mpf(start[2*n-1]), mpf(start[2*n]); d = mpf(10)**(-7)
        u, w = half(a, lo), half(a, lo+d); step = [abs(u[k]*d/(w[k]-u[k])) for k in (i, j)]
        if step[1] < step[0]: i, j = j, i                                    # which of the two functions vanishes at the lower edge
        e1 = secant(lambda l: half(a, l)[i], lo, lo+d); e2 = secant(lambda l: half(a, l)[j], hi, hi+d)
        z = sorted([e1, e2])
        if abs(z[0]-z[1]) < mpf(10)**(-6) and n > 1: pass
        out += z
    return out

def actions(a, E, nq=70):
    I = []
    for n in range(1, (len(E)+1)//2):
        lo, hi = E[2*n-1], E[2*n]; m = (lo+hi)/2; d = (hi-lo)/2; tot = mpf(0)
        for k in range(1, nq+1):
            t = k*pi/(nq+1); x = m+d*cos(t); D2 = disc(a, x)[1]
            tot += asinh(sqrt(abs(D2))/2)*mp.sin(t)                          # Gauss-Chebyshev of the 2nd kind: v/sin(t) smooth
        I.append(2/pi*tot*d*pi/(nq+1)); nq_ = nq
        if hi-lo < mpf(10)**(-6): nq = 24
    return I

if __name__ == "__main__":
    a = mpf(sys.argv[1]) if len(sys.argv) > 1 else mpf(20); N = int(sys.argv[2]) if len(sys.argv) > 2 else 9
    E = edges(a, N); print("a =", nstr(a, 6), " lambda_0 =", nstr(E[0], 12)); print("gaps:", [nstr(E[2*n]-E[2*n-1], 5) for n in range(1, N+1)])
    I = actions(a, E); print("I_n:", [nstr(x, 6) for x in I])
    print("sum 2 pi n I_n / (int q^2/2) - 1 =", nstr(sum(2*pi*n*x for n, x in enumerate(I, 1))/a**2-1, 3))
    for kap in (40, 80, 160):
        k = mpf(kap); D = disc(a, -k*k)[0]; F = acosh(D/2)
        print("  kappa = %d: (arccosh(Delta/2) - kappa + int q^2/(8 kappa^3)) 16 kappa^5 / H = %s" % (kap, nstr((F-k+2*a**2/(8*k**3))*16*k**5/(4*pi**2*a**2), 10)))
    C = hd.Curve(E); P, al, r = C.quasi_energy(); mm = C.moments()
    print("band integrals of p' over pi - 1 (max):", nstr(max(abs(b/pi-1) for b in C.bands()), 3), "  mean value from the edges:", nstr(C.coefB()[0], 3), "  H from the edges / (4 pi^2 a^2) - 1 =", nstr(C.H()/(4*pi**2*a**2)-1, 3))
    e = mpf(10)**(-10)*a; Ip = actions(a+e, edges(a+e, N, E)); Im = actions(a-e, edges(a-e, N, E))
    h = [(x-y)/(2*e) for x, y in zip(Ip, Im)]; h2 = [(x-2*z+y)/e**2 for x, y, z in zip(Ip, Im, I)]
    print("h = I'(a):", [nstr(x, 6) for x in h])
    print("first derivative: dH/da = 8 pi^2 a = %s,  2 sum alpha_n h_n = %s" % (nstr(8*pi**2*a, 15), nstr(2*sum(x*y for x, y in zip(al, h)), 15)))
    d2 = 8*pi**2-2*sum(x*y for x, y in zip(al, h2)); tot = mpf(0); low = mpf(0)
    for n in range(N):
        c = C.c[n]; D2 = disc(a, c)[1]; dd = (disc(a+e, c)[0]-disc(a-e, c)[0])/(2*e); tot += 4*r[n]*dd**2/D2; low += 48*mm[n]*dd**2/D2
    print("d2H[h,h] from the curve q_a : %s\n(4.6), all gaps n <= N      : %s\nlower bound (4.12) for -d2H : %s   ratio %s" % (nstr(d2, 15), nstr(tot, 15), nstr(low, 15), nstr(-d2/low, 8)))
    print("r_n/(-12 m_n):", [nstr(-x/(12*y), 8) for x, y in zip(r, mm)])
