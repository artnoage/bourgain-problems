"""Audit 3 of the independent proof of Part 10B, Section 4: own test of (4.4), (4.10), (4.6) and r_n <= -12 m_n.

General finite set S of open gaps (also with closed gaps in between, e.g. S = {2,3,5}).
Unknowns: the edges lambda_0, lambda_n^-+ (n in S).  Equations, as in 4.1 of the text:
   int over the k-th band of p' = pi (n_k - n_{k-1}),   I_n = (2/pi) int_{G_n} v_n,   mean value 0.
Left side of (4.6): second difference quotient of H = -16 a_2 along I + tau h (nothing of 4.3 is used).
Right side: Delta-dot(c_n) = difference quotient of Delta = 2(-1)^n cosh v_n at the FIXED point c_n,
P from (4.8), r_n = 2 P(c_n)/Q'(c_n), m_n from its definition.
"""
import sys, random, time
from mpmath import mp, mpf, pi, cos, sin, acos, sqrt, matrix, lu_solve, cosh, sinh, nstr

mp.dps = 45
NQ = 260                                  # nodes of the Gauss-Chebyshev rule on gaps and bands
CH = [cos((mpf(i)+mpf(1)/2)*pi/NQ) for i in range(NQ)]
GL = None

def legendre(n):
    xs = []; ws = []
    for i in range(n):
        x = cos(pi*(i+mpf(3)/4)/(n+mpf(1)/2))
        for _ in range(100):
            p0, p1 = mpf(1), x
            for k in range(2, n+1): p0, p1 = p1, ((2*k-1)*x*p1-(k-1)*p0)/k
            dp = n*(x*p1-p0)/(x*x-1); dx = p1/dp; x -= dx
            if abs(dx) < mpf(10)**(-mp.dps+3): break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs, ws

def ev(c, x):
    r = mpf(0)
    for a in reversed(c): r = r*x+a
    return r

class Curve:
    """E = [l0, a_1, b_1, ..., a_g, b_g]"""
    def __init__(s, E):
        s.E = E; s.g = g = (len(E)-1)//2
        s.gap = [(E[2*k+1], E[2*k+2]) for k in range(g)]
        s.band = [(E[2*k], E[2*k+1]) for k in range(g)]
        s.gn = [s.nodes(a, b) for a, b in s.gap]; s.bn = [s.nodes(a, b) for a, b in s.band]
        A = matrix(g, g); b = matrix(g, 1)
        for n in range(g):
            for k in range(g): A[n, k] = sum(w*x**k for x, w in s.gn[n])
            b[n] = -sum(w*x**g for x, w in s.gn[n])
        s.A = A; q = lu_solve(A, b); s.Q = [q[k] for k in range(g)]+[mpf(1)]
        s.c = [s.zero(s.Q, *s.gap[k]) for k in range(g)]
        s.dQ = [k*s.Q[k] for k in range(1, g+1)]
    def nodes(s, a, b):
        """pairs (x, w): int_a^b f |R|^(-1/2) = sum w f(x)"""
        out = []; m = (a+b)/2; d = (b-a)/2
        for t in CH:
            x = m+d*t; r = mpf(1)
            for e in s.E:
                if e != a and e != b: r *= abs(x-e)
            out.append((x, pi/NQ/sqrt(r)))
        return out
    def zero(s, q, a, b):
        fa = ev(q, a); lo, hi = a, b
        for _ in range(12):
            m = (lo+hi)/2
            if (ev(q, m) > 0) == (fa > 0): lo = m
            else: hi = m
        x = (lo+hi)/2; dq = [k*q[k] for k in range(1, len(q))]
        for _ in range(60):
            dx = ev(q, x)/ev(dq, x); x -= dx
            if abs(dx) < mpf(10)**(-mp.dps+4)*(1+abs(x)): break
        return x
    def actions(s):
        """I_n = (2/pi) int v_n = (1/pi) int (x-c_n) Q |R|^(-1/2) up to sign"""
        return [abs(sum(w*(x-s.c[n])*ev(s.Q, x) for x, w in s.gn[n]))/pi for n in range(s.g)]
    def bands(s): return [abs(sum(w*ev(s.Q, x) for x, w in s.bn[k]))/2 for k in range(s.g)]
    def coefB(s):
        S = [None]+[sum(-c**p for c in s.c)/p+sum(e**p for e in s.E)/(2*p) for p in (1, 2, 3)]
        return S[1], S[2]+S[1]**2/2, S[3]+S[1]*S[2]+S[1]**3/6
    def H(s): return 16*s.coefB()[2]/5
    def L2(s): return 4*s.coefB()[1]/3                                   # (1/2) int q^2
    def quasi_energy(s):
        """P of (4.8), alpha_n, r_n"""
        g = s.g; top = -3*sum(s.E)                                        # P/sqrt R = 6 nu + 0/nu: p_g/6 + (l0+sum(a+b))/2 = 0
        b = matrix(g, 1)
        for n in range(g): b[n] = -sum(w*(6*x**(g+1)+top*x**g) for x, w in s.gn[n])
        q = lu_solve(s.A, b); P = [q[k] for k in range(g)]+[top, mpf(6)]; al = []; tot = mpf(0)
        for k in range(g):
            tot += (-1)**(g-k)*sum(w*ev(P, x) for x, w in s.bn[k]); al.append(tot)
        r = [2*ev(P, s.c[n])/ev(s.dQ, s.c[n]) for n in range(g)]
        return P, al, r
    def moments(s):
        """m_n of (4.6)"""
        out = []
        for n in range(s.g):
            f = [w*abs(ev(s.Q, x)/(x-s.c[n])) for x, w in s.gn[n]]
            out.append(sum(v*(x-s.c[n])**2 for v, (x, w) in zip(f, s.gn[n]))/sum(f))
        return out
    def v(s, n, lam):
        """v_n(lam), lam in the n-th open gap (index in S)"""
        a, b = s.gap[n]; m = (a+b)/2; d = (b-a)/2; ph = acos((lam-m)/d); tot = mpf(0)
        for t, w in zip(*GL):                                             # x = m+d cos(phi), phi from pi down to ph
            f = ph+(pi-ph)*(t+1)/2; x = m+d*cos(f); r = mpf(1)
            for e in s.E:
                if e != a and e != b: r *= abs(x-e)
            tot += w*ev(s.Q, x)/sqrt(r)
        return abs(tot*(pi-ph)/4)

def solve(S, I, E=None, J=None, verbose=False):
    g = len(S); nn = [0]+list(S)
    def F(E):
        C = Curve(E); r = [C.bands()[k]-pi*(nn[k+1]-nn[k]) for k in range(g)]
        A = C.actions(); r += [A[k]-I[k] for k in range(g)]; r.append(C.coefB()[0]); return r, C
    if E is None:                                                        # continuation in the size of the actions
        import math
        t = mpf(1)
        while max(float(i*t) for i in I) > 0.2: t /= 2
        E = [mpf(0)]
        for k, n in enumerate(S):
            ga = sqrt(8*pi*n*I[k]*t); E += [pi**2*n*n-ga/2, pi**2*n*n+ga/2]
        while True:
            E, C, J, nr = newton(F, E, [i*t for i in I], S, tol=mpf(10)**(-12) if t < 1 else None)
            if t == 1: return E, C, J, nr
            t = min(mpf(1), t*mpf(3)/2)
    return newton(F, E, I, S, J=J)

def newton(F0, E, I, S, J=None, tol=None):
    g = len(S); nn = [0]+list(S); tol = tol or mpf(10)**(-mp.dps+8)
    def F(E):
        C = Curve(E); r = [x-pi*(nn[k+1]-nn[k]) for k, x in enumerate(C.bands())]
        r += [x-I[k] for k, x in enumerate(C.actions())]; r.append(C.coefB()[0]); return r, C
    n = len(E); prev = None
    for it in range(80):
        r, C = F(E); nr = max(abs(x) for x in r)
        if nr < tol: break
        if J is None or (prev is not None and nr > prev/50 and it < 12):
            J = matrix(n, n); h = mpf(10)**(-mp.dps//2)
            for i in range(n):
                E2 = list(E); E2[i] += h; r2 = F(E2)[0]
                for m in range(n): J[m, i] = (r2[m]-r[m])/h
        dx = lu_solve(J, matrix([-x for x in r])); lam = mpf(1)
        while True:
            E2 = [E[i]+lam*dx[i] for i in range(n)]
            if all(E2[i] < E2[i+1] for i in range(n-1)): break
            lam /= 2
        E = E2; prev = nr
    return E, C, J, nr

if __name__ == "__main__":
    GL = legendre(90); random.seed(2026)
    cases = [((1, 2), (mpf(1)/2, mpf(1)/5)), ((1, 2), (mpf(8), mpf(3))), ((1, 3), (mpf(2), mpf(1))),
             ((2, 3, 5), (mpf(3), mpf(1)/2, mpf(4))), ((1, 2, 3), (mpf(5), mpf(1), mpf(6))), ((1, 4, 6), (mpf(1)/10, mpf(9), mpf(2))),
             ((3,), (mpf(7),)), ((1, 2, 3), (mpf(20), mpf(2), mpf(10)))]
    for S, I in cases:
        t0 = time.time(); g = len(S); E, C, J, nr = solve(S, list(I)); P, al, r = C.quasi_energy(); m = C.moments()
        print("S=%s I=%s  residual %s  int q^2/2 - sum 2 pi n I_n = %s" % (S, [nstr(x, 4) for x in I], nstr(nr, 2), nstr(C.L2()-sum(2*pi*n*i for n, i in zip(S, I)), 2)))
        print("   gaps", [nstr(b-a, 5) for a, b in C.gap], " bands", [nstr(b-a, 5) for a, b in C.band])
        print("   r_n / (-12 m_n) =", [nstr(-x/(12*y), 12) for x, y in zip(r, m)], " (must be >= 1)")
        h = [mpf(random.randint(-100, 100))/100 for _ in S]; eps = mpf(10)**(-10)*min(I)
        Cs = [solve(S, [i+sg*eps*x for i, x in zip(I, h)], E=E, J=J)[1] for sg in (1, -1)]
        d1 = (Cs[0].H()-Cs[1].H())/(2*eps); d2 = (Cs[0].H()-2*C.H()+Cs[1].H())/eps**2
        print("   dH/dtau      %s   2 sum alpha_n h_n  %s   difference %s" % (nstr(d1, 20), nstr(2*sum(a*x for a, x in zip(al, h)), 20), nstr(d1-2*sum(a*x for a, x in zip(al, h)), 2)))
        tot = mpf(0); low = mpf(0)
        for n in range(g):
            D = [2*(-1)**S[n]*cosh(c.v(n, C.c[n])) for c in (Cs[0], C, Cs[1])]
            dd = (D[0]-D[2])/(2*eps); q = dd**2/(D[1]**2-4); tot += 4*r[n]*q; low += 48*m[n]*q
        print("   d2H[h,h]     %s   right side of (4.6) %s   difference %s   -d2H/|h|^2 = %s,  lower bound (4.12)/|h|^2 = %s  (%.0fs)" %
              (nstr(d2, 20), nstr(tot, 20), nstr(d2-tot, 2), nstr(-d2/sum(x*x for x in h), 8), nstr(low/sum(x*x for x in h), 8), time.time()-t0), flush=True)
