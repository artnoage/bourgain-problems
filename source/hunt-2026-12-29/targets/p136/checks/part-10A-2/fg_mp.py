"""High precision test of (53.3): second differences of H_K itself along straight lines in the actions.

Independent of fg_np.py: unknowns are the 2N+1 absolute band edges; the equations are
  int over the k-th band of w' = pi (k = 1..N),  (1/pi)|int_{G_k} (lambda-c_k) P/|R|^(1/2)| = I_k,  mean value 0.
H_K is read off from the expansion of w at infinity. Then (53.3) and (53.4) are computed separately.
"""
import sys, random
from mpmath import mp, mpf, pi, cos, sin, sqrt, matrix, lu_solve, log, exp

mp.dps = 50
NG = 110          # nodes on each gap
NB = 160          # tanh-sinh nodes (one side) on each band

def setup():
    global CT, TS
    CT = [cos((mpf(i)+mpf(1)/2)*pi/NG) for i in range(NG)]
    # tanh-sinh on (0,1): distances from both ends, to avoid cancellation
    TS = []
    h = mpf(1)/28
    for i in range(-NB, NB+1):
        t = i*h; s = pi/2*mp.sinh(t)
        a = 1/(1+exp(-2*s)); b = 1/(1+exp(2*s))        # x = a, 1-x = b
        w = h*pi/2*mp.cosh(t)*2*a*b
        if w > mpf(10)**(-mp.dps-8): TS.append((a, b, w))

def polyP(E):
    """E = [l0, l1-, l1+, ...]; returns midpoints c and al with P = P0 (1 + sum al_k/(lambda-c_k))"""
    N = (len(E)-1)//2
    c = [(E[2*k+1]+E[2*k+2])/2 for k in range(N)]; d = [(E[2*k+2]-E[2*k+1])/2 for k in range(N)]
    A = matrix(N, N); b = matrix(N, 1)
    nodes = []
    for n in range(N):
        row = []
        for t in CT:
            u = d[n]*t; x = c[n]+u
            g = 1/sqrt(x-E[0])
            for j in range(N):
                if j != n: g *= abs(x-c[j])/sqrt((x-E[2*j+1])*(x-E[2*j+2]))
            row.append((x, u, g))
        nodes.append(row)
        for k in range(N):
            A[n, k] = sum(g for x, u, g in row) if k == n else sum(g*u/(x-c[k]) for x, u, g in row)
        b[n] = -sum(g*u for x, u, g in row)
    al = lu_solve(A, b)
    return N, c, d, [al[k] for k in range(N)], nodes

def equations(E, I):
    N, c, d, al, nodes = polyP(E)
    r = []
    for n in range(N):                       # band n+1 = [left, right]
        lo = E[0] if n == 0 else E[2*n]; hi = E[2*n+1]; L = hi-lo; s = mpf(0)
        for a, b, w in TS:
            xl = L*a; xr = L*b; x = lo+xl
            f = 1+sum(al[k]/(x-c[k]) for k in range(N))
            # factors: distances computed from the nearer end
            for j in range(N):
                if j == n-1:   f *= (xl+d[j])/sqrt(xl*(xl+2*d[j]))
                elif j == n:   f *= -(xr+d[j])/sqrt(xr*(xr+2*d[j]))
                else:          f *= (x-c[j])/sqrt((x-E[2*j+1])*(x-E[2*j+2]))
            f /= sqrt(xl) if n == 0 else sqrt(x-E[0])
            s += w*f
        r.append(abs(s*L/2)-pi)
    for n in range(N):
        s = mpf(0)
        for x, u, g in nodes[n]:
            s += u*g*(u*(1+sum(al[k]/(x-c[k]) for k in range(N) if k != n))+al[n])
        r.append(s/NG-I[n])                   # (1/pi) * (pi/NG) * sum
    A1 = E[0]/2+sum(al)                       # P = lambda^N + (sum al - sum c) lambda^(N-1)+..., 1/sqrt(R): +E0/2 + sum c
    r.append(A1)
    return r, (N, c, d, al, nodes)

def newton(E, I, tol=None, verbose=False, J=None):
    tol = tol or mpf(10)**(-mp.dps+8)
    n = len(E); prev = None
    for it in range(60):
        r, aux = equations(E, I)
        nr = max(abs(x) for x in r)
        if verbose: print("   it", it, mp.nstr(nr, 5), flush=True)
        if nr < tol: break
        if J is None or (prev is not None and nr > prev*mpf(10)**-3 and it < 8):
            J = matrix(n, n); h = mpf(10)**(-mp.dps//2)
            for i in range(n):
                E2 = list(E); E2[i] += h
                r2 = equations(E2, I)[0]
                for m in range(n): J[m, i] = (r2[m]-r[m])/h
        dx = lu_solve(J, matrix([-x for x in r])); lam = mpf(1)
        while True:
            E2 = [E[i]+lam*dx[i] for i in range(n)]
            if all(E2[i] < E2[i+1] for i in range(n-1)): break
            lam /= 2
        E = E2; prev = nr
    return E, aux, J, nr

def coef(E, aux):
    """2 w' = lambda^(-1/2)(1 + A1/lambda + A2/lambda^2 + A3/lambda^3+...) ; w = l^(1/2) - A1 l^(-1/2) - A2 l^(-3/2)/3 - A3 l^(-5/2)/5"""
    N, c, d, al, nodes = aux
    mu = zeros_P(aux)
    S = [None]+[sum(-m**p for m in mu)/p+sum(e**p for e in E)/(2*p) for p in (1, 2, 3)]
    A1 = S[1]; A2 = S[2]+S[1]**2/2; A3 = S[3]+S[1]*S[2]+S[1]**3/6
    return A1, 4*A2/3, 16*A3/5                # 0, int u^2/2, H_K

def zeros_P(aux):
    N, c, d, al, nodes = aux; out = []
    for k in range(N):
        t = mpf(0)
        for _ in range(200):
            x = c[k]+d[k]*t; q = 1+sum(al[j]/(x-c[j]) for j in range(N) if j != k)
            dq = -sum(al[j]/(x-c[j])**2 for j in range(N) if j != k)
            f = d[k]*t*q+al[k]; df = d[k]*q+d[k]**2*t*dq
            s = f/df; t -= s
            if abs(s) < mpf(10)**(-mp.dps+4): break
        out.append(c[k]+d[k]*t)
    return out

def formula(E, aux, h):
    """right side of (53.3), and rho_k, sigma-means, computed from the edges only"""
    N, c, d, al, nodes = aux; mu = zeros_P(aux)
    phi = []
    for n in range(N):
        row = []
        for x, u, g in nodes[n]:
            f = 1/sqrt(x-E[0])
            for j in range(N):
                if j != n: f *= abs(x-mu[j])/sqrt((x-E[2*j+1])*(x-E[2*j+2]))
            row.append((x, f))
        phi.append(row)
    K = matrix(N, N); b = matrix(N, 1); sig = []; mom = []
    for n in range(N):
        sig.append(sum(f for x, f in phi[n])*pi/NG); mom.append(sum(f*(x-mu[n])**2 for x, f in phi[n])*pi/NG)
        for k in range(N):
            K[n, k] = sig[n] if n == k else sum(f*(x-mu[n])/(x-mu[k]) for x, f in phi[n])*pi/NG
        b[n] = -mom[n]
    rho = lu_solve(K, b); a = lu_solve(K, matrix([-pi*x for x in h]))
    tot = mpf(0)
    for k in range(N):
        f = 1/sqrt(mu[k]-E[0])
        for j in range(N):
            if j != k: f *= abs(mu[k]-mu[j])/sqrt((mu[k]-E[2*j+1])*(mu[k]-E[2*j+2]))
        tot += 48*rho[k]*a[k]**2/4*f**2/((mu[k]-E[2*k+1])*(E[2*k+2]-mu[k]))
    return tot, [rho[k] for k in range(N)], [mom[k]/sig[k] for k in range(N)], mu

def solve(I, verbose=False):
    import numpy as np, fg_np
    g = fg_np.path(np.array([float(x) for x in I]), n=64)
    l0 = g.expansion()[0]
    E = [mpf(l0)]
    for k in range(len(I)): E += [mpf(float(g.xm[k]))+mpf(l0), mpf(float(g.xp[k]))+mpf(l0)]
    return newton(E, I, verbose=verbose)

if __name__ == "__main__":
    setup()
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    cases = [[mpf(3)/10, mpf(1)/10, mpf(1)/4], [mpf(2), mpf(1)/2], [mpf(1)/1000, mpf(1), mpf(1)/50, mpf(3)/10],
             [mpf(1)/2, mpf(10)**-9, mpf(1)/5, mpf(10)**-6, mpf(1)/4]]
    for I in cases:
        N = len(I); h = [mpf(random.randint(-100, 100))/100 for _ in I]
        E, aux, J, res = solve(I)
        A1, E0, H0 = coef(E, aux)
        eps = mpf(10)**(-12)*min(min(I)*10**3, 1)
        Hp = Hm = None
        for sgn in (1, -1):
            I2 = [I[k]+sgn*eps*h[k] for k in range(N)]
            E2, aux2, _, r2 = newton(E, I2, J=J)
            v = coef(E2, aux2)[2]
            if sgn == 1: Hp = v
            else: Hm = v
        dd = (Hp-2*H0+Hm)/eps**2
        f, rho, low, mu = formula(E, aux, h)
        print("N=%d I=%s h=%s" % (N, [mp.nstr(x, 4) for x in I], [mp.nstr(x, 3) for x in h]))
        print("   residual", mp.nstr(res, 3), " int u^2/2 - sum 2 pi n I_n =", mp.nstr(E0-sum(2*pi*(k+1)*I[k] for k in range(N)), 3))
        print("   second difference of H_K :", mp.nstr(dd, 22))
        print("   (53.3)                   :", mp.nstr(f, 22), "  difference", mp.nstr(dd-f, 3))
        print("   -rho_k                   :", [mp.nstr(-x, 14) for x in rho])
        print("   lower bound (53.4)       :", [mp.nstr(x, 14) for x in low], flush=True)
