"""End-to-end test of (53.1) and (53.3) with the Hamiltonian itself (evidence only, not a proof).
u_A = A f(x), f an explicit trigonometric polynomial with mean value 0.  All gaps are open.
The periodic spectrum on [0,2] is computed from the Fourier matrix (mpmath); the gaps 1..N are kept, the others are closed.
From the ends of the gaps:  P, Q (normalisation over the gaps), I_k, e_k, H_K (expansion of w at infinity).
Tests:  (T1) w(G_k)=pi k;  (T2) H_K(spectral) = int (u_x^2/2+u^3);  (T3) dH_K/dA = sum 8 e_k dI_k/dA  (53.1);
        (T5) sum 2 pi k I_k = |u|^2/2 (normalisation of the actions);
        (T4) d^2H_K/dA^2 = sum 8 e_k d^2I_k/dA^2 + 48 sum rho_k p(mu_k)^2/|R(mu_k)| with h = dI/dA  (53.3).
Independent of gaps.py: gaps by Gauss-Chebyshev, bands by tanh-sinh, polynomials in the monomial basis, 60 digits.
"""
from mpmath import mp, mpf, matrix, eigsy, lu_solve, cos, pi, sqrt, polyval, polyroots, log
mp.dps = 60

def spectrum(A, f, N, m=26):
    """f = {n: coefficient of cos(2 pi n x)};  basis e^{i pi j x}, even j / odd j; returns l0,[(l-,l+)]"""
    ev = []
    for par in (0, 1):
        js = [j for j in range(-2*m-par, 2*m+par+1) if (j-par) % 2 == 0]
        M = matrix(len(js))
        for a, i in enumerate(js):
            M[a, a] = (pi*i)**2
            for n, c in f.items():
                for b, j in enumerate(js):
                    if abs(i-j) == 2*n: M[a, b] += mpf(A)*c/2
        E = sorted(eigsy(M, eigvals_only=True))
        ev.append(E)
    gaps = []
    for k in range(1, N+1):
        E = ev[k % 2]; i = (k-1) if k % 2 else k-1      # odd k: E[k-1],E[k];  even k: E[k-1],E[k]
        gaps.append((E[i], E[i+1]))
    return ev[0][0], gaps

def curve(l0, gaps, q=60, bandint=False):
    N = len(gaps); br = [l0]+[x for g in gaps for x in g]
    th = [(2*i+1)*pi/(2*q) for i in range(q)]
    def nodes(a, b): return [(a+b)/2+(b-a)/2*cos(t) for t in th]
    def absR(x, a, b):                                     # |R| without the two ends a,b
        r = mpf(1)
        for e in br:
            if e != a and e != b: r *= abs(x-e)
        return r
    gn = [nodes(*g) for g in gaps]; gw = [[pi/q/sqrt(absR(x, *g)) for x in X] for g, X in zip(gaps, gn)]
    mom = [[sum(w*x**j for x, w in zip(X, W)) for j in range(N+2)] for X, W in zip(gn, gw)]
    # P monic of degree N, Q monic of degree N+1 with the second coefficient -(sum of br)/2 (E = l^{3/2}+O(l^{-1/2}))
    A = matrix(N, N); bP = matrix(N, 1); bQ = matrix(N, 1); s = -sum(br)/2
    for k in range(N):
        for j in range(N): A[k, j] = mom[k][j]
        bP[k] = -mom[k][N]; bQ[k] = -(mom[k][N+1]+s*mom[k][N])
    xP = lu_solve(A, bP); xQ = lu_solve(A, bQ)
    P = [mpf(1)]+[xP[j] for j in range(N-1, -1, -1)]; Q = [mpf(1), s]+[xQ[j] for j in range(N-1, -1, -1)]
    mu = []
    for g in gaps:                                         # zero of P in the gap
        a, b = g; fa = polyval(P, a)
        for _ in range(230):
            c = (a+b)/2; fc = polyval(P, c)
            if fa*fc <= 0: b = c
            else: a, fa = c, fc
        mu.append((a+b)/2)
    # actions: I_k = (1/pi) int (l-mu_k) |P_(k)| /|R|^{1/2} (l-mu_k) dl = (1/pi) int (l-mu_k)^2 d sigma_k
    I = []; rho = []; sig = []; var = []
    for k in range(N):
        sg = 1 if polyval(P, gaps[k][1]) > 0 else -1
        v = sum(w*sg*polyval(P, x)*(x-mu[k]) for x, w in zip(gn[k], gw[k]))
        # check with the definition I_k=(2/pi) int v dl, v(l)=int_{l^-}^{l}|P|/(2|R|^{1/2}): integration by parts gives the same
        I.append(v/pi); var.append(v)
        dP = polyval([ (N-i)*P[i] for i in range(N)], mu[k]); rho.append(polyval(Q, mu[k])/dP)
        sig.append(sum(w*sg*polyval(P, x)/(x-mu[k]) for x, w in zip(gn[k], gw[k])))
    # w and E at the gaps: integrals over the bands
    bands = [(br[2*j], br[2*j+1]) for j in range(N)]; wk = []; ek = []; sw = se = mpf(0)
    if bandint:                                            # tanh-sinh: the neighbouring gaps may be tiny
        for a, b in bands:
            sg = 1 if polyval(P, (a+b)/2) > 0 else -1
            g = lambda x: sg/(2*sqrt(absR(x, a, b)*(x-a)*(b-x)))
            sw += mp.quad(lambda x: g(x)*polyval(P, x), [a, (a+b)/2, b], maxdegree=9); se += mp.quad(lambda x: 3*g(x)*polyval(Q, x), [a, (a+b)/2, b], maxdegree=9)
            wk.append(sw); ek.append(se)
    # expansion at infinity: P/l^N * prod(1-b/l)^{-1/2} = 1+a1/l+a2/l^2+a3/l^3
    c = [mpf(1), mpf(0), mpf(0), mpf(0)]
    p1, p2, p3 = (sum(b**r for b in br)/(2*r) for r in (1, 2, 3))          # log prod^{-1/2} = p1/l+p2/l^2+p3/l^3
    ex = [mpf(1), p1, p2+p1**2/2, p3+p1*p2+p1**3/6]
    PP = P+[mpf(0)]*4
    al = [sum(PP[i]*ex[r-i] for i in range(r+1)) for r in range(4)]
    return dict(N=N, br=br, P=P, Q=Q, mu=mu, I=I, rho=rho, sig=sig, var=var, wk=wk, ek=ek, al=al, A=A, gn=gn, gw=gw, H=mpf(16)/5*al[3], L2=mpf(8)/3*al[2])

def quad(c, h):
    """48 sum rho_k p(mu_k)^2/|R(mu_k)|, p of degree <= N-1 with int_{G_k} p/|R|^{1/2} = +- pi h_k/2 (sign from oint w-dot = -i pi h_k)"""
    N = c['N']; b = matrix(N, 1)
    for k in range(N):
        # on G_k: sqrt R = +- i|R|^{1/2};  w-dot = p/sqrt R, w' = P/(2 sqrt R); v=|w-pi k| >= 0, v-dot has integral pi h_k/2.
        # v' = |P|/(2|R|^{1/2}) left of mu_k, so sign(p-part) = - sign of P right of mu_k
        sg = 1 if polyval(c['P'], c['br'][2*k+2]) > 0 else -1
        b[k] = -sg*pi*h[k]/2
    z = lu_solve(c['A'], b); p = [z[j] for j in range(N-1, -1, -1)]
    S = mpf(0)
    for k in range(N):
        R = mpf(1)
        for e in c['br']: R *= c['mu'][k]-e
        assert R < 0
        S += c['rho'][k]*polyval(p, c['mu'][k])**2/abs(R)
    return 48*S

def run(name, f, A, N, H, dH, ddH, st=mpf(1)/50):
    pts = {i: curve(*spectrum(mpf(A)+i*st, f, N)) for i in range(-4, 5)}
    pts[0] = curve(*spectrum(mpf(A), f, N), bandint=True)
    c = pts[0]; g = [mp.nstr(c['br'][2*k+2]-c['br'][2*k+1], 4) for k in range(N)]
    d1 = {1: mpf(4)/5, 2: -mpf(1)/5, 3: mpf(4)/105, 4: -mpf(1)/280}
    d2 = {0: -mpf(205)/72, 1: mpf(8)/5, 2: -mpf(1)/5, 3: mpf(8)/315, 4: -mpf(1)/560}
    I1 = [sum(d1[i]*(pts[i]['I'][k]-pts[-i]['I'][k]) for i in range(1, 5))/st for k in range(N)]
    I2 = [(d2[0]*c['I'][k]+sum(d2[i]*(pts[i]['I'][k]+pts[-i]['I'][k]) for i in range(1, 5)))/st**2 for k in range(N)]
    n = lambda x: mp.nstr(x, 5)
    print(name, " A =", A, " N =", N, " gaps", g)
    print("   T1 max|w(G_k)-pi k|          ", n(max(abs(c['wk'][k]-pi*(k+1)) for k in range(N))), "  mean value (alpha_1)", n(c['al'][1]))
    print("   T2 H_K spectral / exact       ", mp.nstr(c['H'], 15), mp.nstr(H(mpf(A)), 15))
    L = sum(8*c['ek'][k]*I1[k] for k in range(N)); print("   T3 sum 8 e_k I_k' / dH_K/dA    ", mp.nstr(L, 15), mp.nstr(dH(mpf(A)), 15))
    print("   T5 sum 2 pi k I_k / |u|^2/2   ", mp.nstr(sum(2*pi*(k+1)*c['I'][k] for k in range(N)), 15), mp.nstr(sum((mpf(A)*x)**2/2 for x in f.values())/2, 15))
    q = quad(c, I1); T = sum(8*c['ek'][k]*I2[k] for k in range(N))
    print("   T4 sum 8 e_k I_k''+(53.3) / d2H", mp.nstr(T+q, 15), mp.nstr(ddH(mpf(A)), 15), "   (53.3) alone:", mp.nstr(q, 12), "  -(53.3)/|I'|^2 =", mp.nstr(-q/sum(x**2 for x in I1), 8))
    print("   rho_k", [n(x) for x in c['rho']], " min over k of the quotient in (53.4):", mp.nstr(min(-c['rho'][k]*c['sig'][k]/c['var'][k] for k in range(N)), 12))

one = mpf(1)
run("u = A cos 2pi x                 ", {1: one}, 5, 7, lambda A: pi**2*A**2, lambda A: 2*pi**2*A, lambda A: 2*pi**2)
run("u = A cos 2pi x                 ", {1: one}, 30, 9, lambda A: pi**2*A**2, lambda A: 2*pi**2*A, lambda A: 2*pi**2)
run("u = A(cos 2pi x + cos(4pi x)/2) ", {1: one, 2: one/2}, 10, 10, lambda A: 2*pi**2*A**2+3*A**3/8, lambda A: 4*pi**2*A+9*A**2/8, lambda A: 4*pi**2+9*A/4)
run("u = A(cos 2pi x + cos(4pi x)/2) ", {1: one, 2: one/2}, -25, 11, lambda A: 2*pi**2*A**2+3*A**3/8, lambda A: 4*pi**2*A+9*A**2/8, lambda A: 4*pi**2+9*A/4)
