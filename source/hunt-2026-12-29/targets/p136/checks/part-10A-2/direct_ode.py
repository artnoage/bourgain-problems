"""End-to-end test of the strict concavity of H*, starting from the differential equation.

u(x) = sum_j a_j cos(2 pi j x): even, period 1, mean value 0, all gaps open in general.
y_1, y_2 on [0,1/2] by a Taylor method. For even u
    Delta/2 - 1 = 2 y_1'(1/2) y_2(1/2),   Delta/2 + 1 = 2 y_1(1/2) y_2'(1/2),
so |Delta|/2 - 1 is computed on every gap without cancellation, and the ends of the gaps are simple zeros.
    I_n = (2/pi) int_{G_n} arccosh(|Delta|/2) dlambda,   V = -H^* = sum (2 pi n)^3 I_n - int (u_x^2/2 + u^3) dx.
Tangent plane of V at a finite-gap point I' (own solver fg_np.py; frequencies 8 e_n, also for closed gaps n > N):
    D = V(I) - V(I') - <grad V(I'), I - I'>.
By Taylor's formula 2D/|h|^2 = 2 int_0^1 (1-s) (-D^2H^*)(I'+s h)(h,h) ds/|h|^2, h = I-I'; the right side is computed with (53.3).
Theorem 18 says that 2D/|h|^2 is bounded from below by c(M).
"""
import numpy as np, fg_np
from numpy.polynomial.legendre import leggauss

ORD, STEPS = 26, 48

def shoot(a, lam):
    """y_1, y_1', y_2, y_2' at x = 1/2 for all lam (vector)"""
    lam = np.asarray(lam, float); j = 2*np.pi*np.arange(1, len(a)+1); h = 0.5/STEPS
    Y = np.array([np.ones_like(lam), np.zeros_like(lam), np.zeros_like(lam), np.ones_like(lam)])
    for s in range(STEPS):
        x0 = s*h
        U = np.zeros(ORD); f = 1.0
        for k in range(ORD):                       # Taylor coefficients of u at x0, scaled by h^k
            U[k] = np.sum(a*j**k*np.cos(j*x0+k*np.pi/2))/f*h**k; f *= k+1
        out = []
        for q in (0, 2):
            c = [Y[q], Y[q+1]*h]
            for k in range(ORD-2):
                t = -lam*c[k]
                for i in range(k+1): t = t+U[i]*c[k-i]
                c.append(t*h*h/((k+2)*(k+1)))
            out += [sum(c), sum(k*c[k] for k in range(1, len(c)))/h]
        Y = np.array(out)
    return Y

def ends(a, nmax):
    """zeros: even n: y_1'(1/2) (cos) and y_2(1/2) (sin); odd n: y_1(1/2) (cos) and y_2'(1/2) (sin)"""
    B = 2*nmax+60; ev = {}
    for par in (0, 1):
        for typ in ("c", "s"):
            m = [k for k in range(par, B, 2) if not (typ == "s" and k == 0)]; pos = {k: i for i, k in enumerate(m)}
            A = np.diag([(np.pi*k)**2 for k in m]).astype(float)
            for i, k in enumerate(m):
                nk = np.sqrt(2) if k == 0 else 1.0
                for jj, aj in enumerate(a, 1):
                    for t in (k+2*jj, k-2*jj):
                        sg = 1.0
                        if t < 0: t = -t; sg = 1.0 if typ == "c" else -1.0
                        if t in pos:
                            nt = np.sqrt(2) if t == 0 else 1.0
                            A[pos[t], i] += sg*aj/2*nt/nk
            ev[par, typ] = np.linalg.eigvalsh((A+A.T)/2)
    lam0 = ev[0, "c"][0]; C = []; S = []
    for n in range(1, nmax+1):
        p = n % 2
        C.append(ev[p, "c"][n//2]); S.append(ev[p, "s"][n//2-1 if p == 0 else n//2])
    C = np.array(C); S = np.array(S); odd = np.arange(1, nmax+1) % 2 == 1
    for typ, L in (("c", C), ("s", S)):
        for _ in range(3):
            e = 1e-5; g = []
            for x in (L-e, L, L+e):
                Y = shoot(a, x); g.append(np.where(odd, Y[0] if typ == "c" else Y[3], Y[1] if typ == "c" else Y[2]))
            L -= g[1]*2*e/(g[2]-g[0])
    return lam0, np.minimum(C, S), np.maximum(C, S)

def actions(a, nmax=14, nq=40):
    a = np.array(a, float); lam0, xm, xp = ends(a, nmax)
    th = (np.arange(nq)+0.5)*np.pi/nq; I = np.zeros(nmax)
    for n in range(1, nmax+1):
        c, d = (xm[n-1]+xp[n-1])/2, (xp[n-1]-xm[n-1])/2
        Y = shoot(a, c+d*np.cos(th))
        dl = 2*Y[1]*Y[2] if n % 2 == 0 else -2*Y[0]*Y[3]
        I[n-1] = 2/np.pi*np.pi/nq*d*np.sum(2*np.arcsinh(np.sqrt(np.maximum(dl, 0)/2))*np.sin(th))
    x = np.arange(256)/256; j = 2*np.pi*np.arange(1, len(a)+1)
    u = np.cos(np.outer(x, j))@a; ux = -np.sin(np.outer(x, j))@(a*j)
    return I, np.mean(u**2)/2, np.mean(ux**2/2+u**3), lam0, xm, xp

def finite_gap(Ip, nmax):
    """V, omega^*_n (n = 1..nmax) at I' = Ip (all N components positive), closed gaps included"""
    g = fg_np.path(np.array(Ip, float), n=64).quant(); N = len(Ip); l0, E0, HK = g.expansion()
    k = np.arange(1, nmax+1); om = np.zeros(nmax); om[:N] = 8*g.e
    G = np.zeros_like(g.v)
    for i in range(N):
        m = g.X[i]+l0+sum(g.rho[j]/(g.X[i]-g.mu[j]) for j in range(N) if j != i)
        G[i] = g.antider(1.5*g.phi[i]*(g.Y[i]*m+g.rho[i]))*np.sign(np.sum(g.antider(0.5*g.phi[i]*g.Y[i])*g.st))
    for n in range(N+1, nmax+1):
        x = (np.pi*n)**2-l0
        for _ in range(60):
            f = lambda z: np.sqrt(z)*(1+g.cauchy(g.v, None, np.array([z]))[0])-np.pi*n
            dx = f(x)/((f(x*(1+1e-6))-f(x*(1-1e-6)))/(2e-6*x)); x -= dx
            if abs(dx) < 1e-12*x: break
        om[n-1] = 8*np.sqrt(x)*(x+1.5*l0+g.cauchy(G, None, np.array([x]))[0])
    V = np.sum((2*np.pi*k[:N])**3*np.array(Ip))-HK
    return V, om-(2*np.pi*k)**3

if __name__ == "__main__":
    import sys
    rng = np.random.default_rng(3); nmax = 14; k = np.arange(1, nmax+1)
    S, W = leggauss(6); S = (S+1)/2; W = W/2
    cases = [([10.0], [0.3]), ([30.0, -20.0], [2.0]), ([40.0, 30.0, 20.0], [0.5, 1.0, 0.2]), ([-60.0, 25.0], [0.01, 3.0]),
             ([5.0, 8.0, -12.0, 20.0], [1.0, 1.0, 1.0]), ([100.0, 0.0, 40.0], [10.0, 0.1])]
    cases += [(list(rng.uniform(-40, 40, 4)), list(rng.uniform(0.05, 4, 3))) for _ in range(6)]
    for a, Ip in cases:
        I, E0, HK, lam0, xm, xp = actions(a, nmax)
        V = np.sum((2*np.pi*k)**3*I)-HK
        Vp, oms = finite_gap(Ip, nmax)
        J = np.zeros(nmax); J[:len(Ip)] = Ip; h = I-J
        D = V-Vp+np.sum(oms*h)
        # the same number from (53.3); gaps with I_n < 1e-11 are left out
        N1 = max(len(Ip), int(np.max(np.nonzero(I > 1e-11)[0]))+1); tot = 0.0; lo = 99; hi = 0
        for s, w in zip(S, W):
            g = fg_np.path(J[:N1]+s*h[:N1], n=64, steps=8).quant(); Q = -h[:N1]@g.Hess@h[:N1]
            tot += 2*w*(1-s)*Q; e = np.linalg.eigvalsh(-(g.Hess+g.Hess.T)/2); lo = min(lo, e[0]); hi = max(hi, e[-1])
        q = 2*D/np.sum(h*h)
        print("a=%s I'=%s\n   I(u)=%s\n   int u^2/2-sum 2 pi n I_n = %.1e   |I|=%.3f |I-I'|=%.3f   V(I)/(3|I|^2)=%.6f" % (
            np.round(a, 2), np.round(Ip, 3), np.array2string(I[:8], precision=4), E0-np.sum(2*np.pi*k*I), np.linalg.norm(I), np.linalg.norm(h), V/(3*np.sum(I*I))))
        print("   2D/|I-I'|^2 from the ODE: %.8f    from (53.3): %.8f    eigenvalues of -D2H* on the segment in [%.4f, %.4f] (N=%d)" % (q, tot/np.sum(h*h), lo, hi, N1), flush=True)
