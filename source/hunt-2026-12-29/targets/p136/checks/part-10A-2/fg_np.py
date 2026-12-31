"""Finite-gap spectra of period 1, mean value 0 (double precision). Own program of auditor 2.

All positions are x = lambda - lambda_0 >= 0. Gap k = [xm_k, xp_k], k = 1..N.
Quadrature: x = c_k + d_k cos(theta), midpoint rule in theta (spectral).
Nothing of the text under audit is used for solving: the equations are
   w(gap n) = pi n   and   (2/pi) int_{G_n} v dlambda = I_n.
"""
import numpy as np

class FG:
    def __init__(s, c, d, n=48):
        s.c = np.array(c, float); s.d = np.array(d, float); s.n = n      # centre and half length of the gaps
        s.xm = s.c-s.d; s.xp = s.c+s.d
        s.N = N = len(s.c)
        s.th = (np.arange(n)+0.5)*np.pi/n; s.wt = np.pi/n
        s.ct = np.cos(s.th); s.st = np.sin(s.th)
        s.X = s.c[:, None]+s.d[:, None]*s.ct
        s.solveP()

    def ratio(s, x, base, skip):
        """prod_{j != skip} |x-base_j| / sqrt|(x-xm_j)(x-xp_j)| * x^(-1/2)"""
        r = 1/np.sqrt(x)
        for j in range(s.N):
            if j != skip:
                r = r*np.abs(x-base[j])/np.sqrt(np.abs((x-s.xm[j])*(x-s.xp[j])))
        return r

    def solveP(s):
        N = s.N
        A = np.zeros((N, N)); b = np.zeros(N)
        for n in range(N):
            x = s.X[n]; g = s.ratio(x, s.c, n); u = s.d[n]*s.ct
            for k in range(N):
                A[n, k] = s.wt*np.sum(g) if k == n else s.wt*np.sum(g*u/(x-s.c[k]))
            b[n] = -s.wt*np.sum(g*u)
        al = np.linalg.solve(A, b)
        mu = np.zeros(N); s.t = np.zeros(N)
        for k in range(N):
            t = 0.0       # mu = c + d*t
            for _ in range(60):
                x = s.c[k]+s.d[k]*t
                oth = [j for j in range(N) if j != k]
                f = s.d[k]*t*(1+np.sum(al[oth]/(x-s.c[oth])))+al[k]
                df = s.d[k]*(1+np.sum(al[oth]/(x-s.c[oth])))-s.d[k]**2*t*np.sum(al[oth]/(x-s.c[oth])**2)
                dt = f/df; t -= dt
                if abs(dt) < 1e-15: break
            mu[k] = s.c[k]+s.d[k]*t; s.t[k] = t
        s.mu = mu
        assert np.all(np.abs(s.t) < 1), s.t
        s.Y = s.d[:, None]*(s.ct-s.t[:, None])          # x - mu_k on gap k, without cancellation
        s.phi = np.array([s.ratio(s.X[k], mu, k) for k in range(N)])     # phi_k at the nodes
        # v on the gaps: dv/dtheta = -+ (1/2) phi_k (x-mu_k)
        s.v = np.array([s.antider(0.5*s.phi[k]*s.Y[k]) for k in range(N)])
        s.v *= np.sign(np.sum(s.v*s.st, axis=1))[:, None]

    def antider(s, f):
        """f(theta) even; returns sum a_j sin(j theta)/j ; the mean a_0 is dropped (it is 0 by (53.2'))"""
        n = s.n; j = np.arange(1, n)
        C = np.cos(np.outer(j, s.th)); a = 2/n*C@f
        return (a/j)@np.sin(np.outer(j, s.th))

    def cauchy(s, h, n, x):
        """(1/pi) sum_{k != n} int_{G_k} h/(sqrt(x')(x'-x)) dx' at the points x"""
        W = np.zeros_like(x)
        for k in range(s.N):
            if k == n: continue
            W += (s.wt*s.d[k]*s.st*h[k]/np.sqrt(s.X[k]))@(1/(s.X[k][:, None]-x[None, :]))/np.pi
        return W

    def data(s):
        N = s.N
        s.w = np.zeros(N); s.I = np.zeros(N)
        for n in range(N):
            x = s.X[n]
            s.w[n] = (1+np.mean(s.cauchy(s.v, n, x)))/np.mean(1/np.sqrt(x))
            s.I[n] = 2/np.pi*s.wt*s.d[n]*np.sum(s.v[n]*s.st)
        s.lam0 = -2/np.pi*np.sum(s.wt*s.d[:, None]*s.st*s.v/np.sqrt(s.X))
        s.lam0b = 2*np.sum(s.mu)-np.sum(s.xm+s.xp)
        return s.w, s.I

    def expansion(s):
        """w_z = P(x)/prod sqrt = 1 + A1/x + A2/x^2 + A3/x^3 ; returns E0 = int u^2/2 and H_K"""
        # log: sum log(1-mu/x) - 1/2 sum log(1-xm/x)(1-xp/x)
        S = [0]+[np.sum(-s.mu**m/m+(s.xm**m+s.xp**m)/(2*m)) for m in (1, 2, 3)]
        A1 = S[1]; A2 = S[2]+S[1]**2/2; A3 = S[3]+S[1]*S[2]+S[1]**3/6
        l0 = -2*A1
        E0 = 4*(A2/3-l0**2/8); HK = 16*(A3/5+l0**3/16+3/8*E0*l0)
        return l0, E0, HK

    def quant(s):
        """rho_k, e_k, sigma_k, second moments, the matrix K and the matrix of -D^2H^* by (53.3)"""
        N = s.N; mu = s.mu
        K = np.zeros((N, N)); b = np.zeros(N)
        s.sig = s.wt*np.sum(s.phi, axis=1)
        s.mom2 = s.wt*np.sum(s.phi*s.Y**2, axis=1)
        for n in range(N):
            f = s.phi[n]*s.Y[n]
            for k in range(N):
                K[n, k] = s.sig[n] if k == n else s.wt*np.sum(f/(s.X[n]-mu[k]))
            b[n] = -s.wt*np.sum(f*s.Y[n])         # the constants drop out by (53.2')
        s.K = K
        s.rho = np.linalg.solve(K, b)
        phimu = np.array([s.ratio(np.array([mu[k]]), mu, k)[0] for k in range(N)])
        s.q = phimu**2/(s.d**2*(1-s.t**2))              # = P'(mu)^2/|R(mu)|
        Ki = np.linalg.inv(K)
        # a = -pi K^{-1} h,  p(mu_k)^2/|R(mu_k)| = a_k^2 q_k/4
        s.Hess = 48*np.pi**2/4*(Ki.T*(s.rho*s.q))@Ki      # = D^2 H^*
        # quasi-energy: E' = 3 Q/(2 sqrt R), Q/P = lambda + sum rho_k/(lambda-mu_k), lambda = x+lam0
        l0 = s.expansion()[0]
        G = np.zeros_like(s.v)
        for k in range(N):
            m = s.X[k]+l0+sum(s.rho[j]/(s.X[k]-mu[j]) for j in range(N) if j != k)
            f = 1.5*s.phi[k]*(s.Y[k]*m+s.rho[k])
            G[k] = s.antider(f)
            fw = 0.5*s.phi[k]*s.Y[k]
            G[k] *= np.sign(np.sum(s.antider(fw)*s.st))
        s.e = np.zeros(N)
        for n in range(N):
            x = s.X[n]
            s.e[n] = (np.mean(x)+1.5*l0+np.mean(s.cauchy(G, n, x)))/np.mean(1/np.sqrt(x))
        return s


def solve(I, n=48, start=None, tol=1e-12, verbose=False, maxit=40):
    """Newton for the ends of the gaps with given actions I_1..I_N > 0"""
    I = np.array(I, float); N = len(I); k = np.arange(1, N+1)
    if start is None:
        cc = (np.pi*k)**2; dd = np.sqrt(8*np.pi*k*I)/2
    else:
        cc, dd = [np.array(a, float) for a in start]
    y = np.concatenate([cc, np.log(dd)])

    def F(y):
        c = y[:N]; d = np.exp(y[N:])
        if np.any(c-d <= 0) or np.any((c-d)[1:] <= (c+d)[:-1]): return None, None
        g = FG(c, d, n); w, J = g.data()
        return np.concatenate([w-np.pi*k, np.log(J/I)]), g
    r, g = F(y)
    if r is None: return None
    for it in range(maxit):
        nr = np.max(np.abs(r))
        if verbose: print("   newton", it, nr)
        if nr < tol: break
        J = np.zeros((2*N, 2*N))
        for i in range(2*N):
            h = 1e-6*max(1.0, abs(y[i])) if i < N else 1e-6
            y2 = y.copy(); y2[i] += h; y3 = y.copy(); y3[i] -= h
            r2 = F(y2)[0]; r3 = F(y3)[0]
            if r2 is None or r3 is None: return None
            J[:, i] = (r2-r3)/(2*h)
        dy = np.linalg.solve(J, -r); lam = 1.0
        while True:
            rn, gn = F(y+lam*dy)
            if rn is not None and (np.max(np.abs(rn)) < nr*(1-0.1*lam) or nr < 1e-9): break
            lam /= 2
            if lam < 1e-6: return g if nr < 1e-9 else None
        if np.max(np.abs(rn)) >= nr and nr < 1e-9: break
        y = y+lam*dy; r, g = rn, gn
    g.res = np.max(np.abs(r)); g.cd = (g.c.copy(), g.d.copy())
    return g


def path(I, n=48, steps=6, verbose=False):
    """continuation from small actions"""
    I = np.array(I, float); st = None; g = None
    ts = list(np.geomspace(min(1.0, 0.02/np.max(I)), 1.0, steps)) if np.max(I) > 0.02 else [1.0]
    i = 0; tprev = None
    while i < len(ts):
        g2 = solve(I*ts[i], n, st)
        if g2 is None:
            tm = np.sqrt(ts[i]*(tprev if tprev else ts[i]/4))
            if tprev and ts[i]/tprev < 1.0005: raise RuntimeError("continuation failed at t=%g" % ts[i])
            ts.insert(i, tm); continue
        g = g2; st = g.cd; tprev = ts[i]
        if verbose: print("  t=%.4f res=%.1e" % (ts[i], g.res))
        i += 1
    return g


if __name__ == "__main__":
    np.set_printoptions(precision=10, linewidth=170)
    I = np.array([0.3, 0.1, 0.25])
    g = path(I, verbose=True).quant()
    l0, E0, HK = g.expansion()
    print("lam0", l0, g.lam0, g.lam0b, " E0", E0, " sum 2 pi n I_n", np.sum(2*np.pi*np.arange(1, 4)*I))
    print("edges (absolute)", (g.xm+l0), (g.xp+l0))
    print("rho", g.rho, " bound (53.4)", -g.mom2/g.sig)
    print("8e_k", 8*g.e)
    eps = 1e-3
    for i in range(3):
        d = np.zeros(3); d[i] = eps
        gp = solve(I+d, start=g.cd); gm = solve(I-d, start=g.cd)
        print("  dH/dI_%d by differences" % (i+1), (gp.expansion()[2]-gm.expansion()[2])/(2*eps))
    print("Hess (53.3)\n", g.Hess)
    D = np.zeros((3, 3))
    for i in range(3):
        d = np.zeros(3); d[i] = 1e-4
        gp = solve(I+d, start=g.cd).quant(); gm = solve(I-d, start=g.cd).quant()
        D[:, i] = 8*(gp.e-gm.e)/2e-4
    print("8 de_k/dI_j by differences\n", D)
