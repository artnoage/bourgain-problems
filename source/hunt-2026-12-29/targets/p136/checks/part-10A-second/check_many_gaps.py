"""Smallest and largest eigenvalue of -d^2H* on R^A for many gaps, A={1..N} (double precision; not part of the proof).
Uses the formula of Theorem 1; the curve is found by Newton's method from the actions."""
import numpy as np, sys
Mg, Mb = 80, 500
tg = np.cos((2*np.arange(1, Mg+1)-1)*np.pi/(2*Mg)); tb = np.cos((2*np.arange(1, Mb+1)-1)*np.pi/(2*Mb))

class C:
    def __init__(s, e):
        s.e = e; N = s.N = (len(e)-1)//2
        s.l0 = e[0]; s.a = e[1::2]; s.b = e[2::2]; s.c = (s.a+s.b)/2; s.d = (s.b-s.a)/2
        s.G = s.c[:, None]+s.d[:, None]*tg[None, :]            # N x Mg nodes in gaps
        # chi/prod(l-c_j) = 1 + sum_k al_k/(l-c_k);   weight prod_j|l-c_j| / rest
        s.WG = np.array([s.weight(s.G[n], n) for n in range(N)])
        # int_{gap n} chi/sqrt|R| = 0 ;  chi = prod_j (l-c_j)(1+sum al_k/(l-c_k))
        P = np.zeros((N, N)); q = np.zeros(N)
        for n in range(N):
            l = s.G[n]
            for k in range(N):
                P[n, k] = np.sum(s.WG[n]*(l-s.c[n])/(l-s.c[k])) if k != n else np.sum(s.WG[n])
            q[n] = -np.sum(s.WG[n]*(l-s.c[n]))
        s.al = np.linalg.solve(P, q)
        # mu_n = zero of f_n(l) = (l-c_n)(1+sum_{k!=n} al_k/(l-c_k)) + al_n
        mu = s.c.copy()
        for n in range(N):
            lo, hi = s.a[n], s.b[n]
            for _ in range(60):
                m = (lo+hi)/2
                if s.fn(np.array([m]), n)[0] > 0: hi = m
                else: lo = m
            mu[n] = (lo+hi)/2
        s.mu = mu
    def fn(s, l, n):
        r = np.ones_like(l)
        for k in range(s.N):
            if k != n: r = r+s.al[k]/(l-s.c[k])
        return (l-s.c[n])*r+s.al[n]
    def weight(s, l, n):
        # prod_{j!=n}|l-c_j| / sqrt(l-l0) prod_{j!=n} sqrt|l-a_j||l-b_j| (gap n weight without the arcsine factor)
        r = 1/np.sqrt(l-s.l0)
        for j in range(s.N):
            if j != n: r = r*np.abs(l-s.c[j])/np.sqrt(np.abs((l-s.a[j])*(l-s.b[j])))
        return r
    def band(s, n):
        lo = s.l0 if n == 0 else s.b[n-1]; hi = s.a[n]
        l = (lo+hi)/2+(hi-lo)/2*tb
        r = np.ones_like(l)
        for k in range(s.N): r = r+s.al[k]/(l-s.c[k])
        for j in range(s.N):
            f = np.abs(l-s.c[j])
            if j != n: f = f/np.sqrt(l-s.a[j] if l[0] > s.a[j] else s.a[j]-l)
            if j != n-1: f = f/np.sqrt(l-s.b[j] if l[0] > s.b[j] else s.b[j]-l)
            r = r*f
        if n > 0: r = r/np.sqrt(l-s.l0)
        return np.pi/Mb*np.sum(np.abs(r))/2
    def w(s, n):   # values of w_n * sqrt((l-a)(b-l)) at the nodes
        l = s.G[n]; r = 0.5/np.sqrt(l-s.l0)
        for j in range(s.N):
            if j != n: r = r*np.abs(l-s.mu[j])/np.sqrt(np.abs((l-s.a[j])*(l-s.b[j])))
        return r
    def data(s):
        N = s.N; m = np.zeros(N); s2 = np.zeros(N); M = np.zeros((N, N)); wm = np.zeros(N)
        for n in range(N):
            l = s.G[n]; w = s.w(n)*np.pi/Mg
            m[n] = w.sum(); s2[n] = np.sum((l-s.mu[n])**2*w)/m[n]
            for k in range(N):
                if k != n: M[n, k] = np.sum((l-s.mu[n])**2*w/((l-s.mu[k])*(s.mu[n]-s.mu[k])))/m[n]
            x = s.mu[n]; r = 0.5/np.sqrt((x-s.l0)*(x-s.a[n])*(s.b[n]-x))
            for j in range(N):
                if j != n: r *= abs(x-s.mu[j])/np.sqrt(abs((x-s.a[j])*(x-s.b[j])))
            wm[n] = r
        return m, s2, M, wm
    def res(s, I):
        N = s.N
        m = np.zeros(N); s2 = np.zeros(N)
        for n in range(N):
            w = s.w(n)*np.pi/Mg; m[n] = w.sum(); s2[n] = np.sum((s.G[n]-s.mu[n])**2*w)
        act = 2/np.pi*s2
        r1 = np.array([s.band(n) for n in range(N)])-np.pi
        c1 = 0.5*np.sum(s.e)-np.sum(s.mu)
        return np.concatenate([r1, [c1], act-I])

def solve(I, e):
    for it in range(30):
        r = C(e).res(I); nr = np.abs(r).max()
        if nr < 1e-10: break
        J = np.zeros((len(e), len(e)))
        for j in range(len(e)):
            gap = min(e[j]-e[j-1] if j else 1, e[j+1]-e[j] if j+1 < len(e) else 1)
            h = 1e-5*gap; ep = e.copy(); ep[j] += h; em = e.copy(); em[j] -= h
            J[:, j] = (C(ep).res(I)-C(em).res(I))/(2*h)
        dx = np.linalg.solve(J, -r); t = 1.0
        while np.any(np.diff(e+t*dx) <= 0.2*np.diff(e)): t /= 2
        e = e+t*dx
    return e, nr

def run(I, label):
    N = len(I); n = np.arange(1, N+1); e = None
    for t in (0.02, 0.1, 0.3, 0.6, 1.0):
        if e is None:
            d = np.sqrt(2*np.pi*n*I*t); e = np.zeros(2*N+1); e[1::2] = (np.pi*n)**2-d; e[2::2] = (np.pi*n)**2+d; e[0] = -1e-3
        e, nr = solve(I*t, e)
    c = C(e); m, s2, M, wm = c.data()
    IN = np.linalg.inv(np.eye(N)-M); r = IN@(3*s2)
    B = 2*np.pi*np.diag(np.sqrt(r)*wm)@IN@np.diag(1/m)
    sv = np.linalg.svd(B, compute_uv=False)
    P = np.sum(2*np.pi*n*I)
    print("%-28s N=%2d |I|=%.3f residual %.1e  eig(-d2H*) in [%.5f, %.5f]  rho(M)=%.4f  sum r/(1.5P)-1 = %.1e" %
          (label, N, np.linalg.norm(I), nr, sv[-1]**2, sv[0]**2, np.max(np.abs(np.linalg.eigvals(M))), r.sum()/(1.5*P)-1)); sys.stdout.flush()

if __name__ == "__main__":
    for N in (2, 5, 10, 20):
        n = np.arange(1, N+1)
        run(np.full(N, 5/np.sqrt(N)), "I_n = 5/sqrt(N)")
    for N in (2, 5, 10, 20):
        n = np.arange(1, N+1)
        run(5.0/n, "I_n = 5/n")
    for N in (2, 5, 10):
        n = np.arange(1, N+1)
        run(40.0/n, "I_n = 40/n")
