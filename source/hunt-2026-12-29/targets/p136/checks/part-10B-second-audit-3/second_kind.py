"""Audit 3: numerical control of the second derivation of (4.6).
  D_n = normalized differential of the second kind with the principal part (lambda-c_n)^-2 on the upper side of G_n.
  Claims:  [nu^-5] D_n = W'(c_n)/4,   p-double-dot - (p-dot^2/p')' = sum_n p-dot(c_n)^2/p''(c_n) D_n(lambda).
"""
import random
from mpmath import mp, mpf, mpc, pi, sqrt, matrix, lu_solve, nstr, exp
import hess_delta as hd
from hess_delta import solve, ev, legendre, Curve
hd.GL = legendre(60)

def roots(C, lam):
    """sqrt R on D (upper sheet), lam complex off the cuts"""
    r = sqrt(lam-C.E[0])
    for a, b in C.gap:
        m = (a+b)/2; d = (b-a)/2; r *= (lam-m)*sqrt(1-(d/(lam-m))**2)
    return r

def contour(C, n, f, M=240):
    """closed integral of f around G_n (counterclockwise circle through the middle of the neighbouring bands)"""
    a, b = C.gap[n]; lo = C.E[2*n]; hi = C.E[2*n+3] if 2*n+3 < len(C.E) else b+(a-lo)
    L = (lo+a)/2 if n else (C.E[0]+a)/2; Rr = (b+hi)/2; m = (L+Rr)/2; rad = (Rr-L)/2; tot = mpc(0)
    for k in range(M):
        z = rad*exp(2j*pi*(k+mpf(1)/2)/M); tot += f(m+z)*z
    return tot*2j*pi/M

def run(S, I):
    g = len(S); E, C, J, nr = solve(S, list(I)); P, al, r = C.quasi_energy(); sE = sum(C.E)
    A = matrix(g, g)
    for m in range(g):
        for k in range(g): A[m, k] = contour(C, m, lambda z: z**k/roots(C, z))
    eps = mpf(10)**(-40); D = []; out = []
    for n in range(g):
        t = C.c[n]; Yt = roots(C, mpc(t, eps)); lg = sum(1/(t-e) for e in C.E)/2; dY = Yt*lg      # Y'(t) = Y(t) sum 1/(2(t-e))
        K = lambda z, Yt=Yt, dY=dY, t=t: (Yt+(z-t)*dY)/((z-t)**2*roots(C, z))
        b = matrix([-contour(C, m, K) for m in range(g)]); L = lu_solve(A, b); L = [L[k] for k in range(g)]
        d5 = (L[g-2] if g > 1 else mpf(0))+sE/2*L[g-1]+(dY if g == 1 else 0)
        W1 = ev(P, t)/Yt; out.append(abs(d5-W1/4)/abs(W1)); D.append((K, L))
    print("S=%s I=%s: relative error of [nu^-5]D_n = W'(c_n)/4 :" % (S, [nstr(x, 4) for x in I]), [nstr(x, 2) for x in out])
    # variation identity at a complex point
    h = [mpf(random.randint(-100, 100))/100 for _ in S]; e = mpf(10)**(-9)*min(I)
    Cs = [solve(S, [i+sg*e*x for i, x in zip(I, h)], E=E, J=J)[1] for sg in (1, -1)]
    def dp(c, z): return ev(c.Q, z)/(2*roots(c, z))
    # p-dot = - int_lambda^infinity (p')-dot ; use instead q' = (p')-dot: compare derivatives of both sides of the identity
    lam = mpc(C.gap[0][1]+C.band[-1][1], 7)/2; H = mpf(10)**(-8)
    N = 60; xs, ws = legendre(40)
    def pdots(z):
        """p-dot, p-double-dot at z by integration from z to infinity along a vertical ray, z + i s, s = u/(1-u)"""
        s1 = mpc(0); s2 = mpc(0)
        for x, w in zip(xs, ws):
            u = (x+1)/2; s = 40*(u/(1-u))**2; jac = 80*u/(1-u)**3*w/2; y = z+1j*s
            v = [dp(c, y) for c in (Cs[0], C, Cs[1])]
            s1 += jac*(v[0]-v[2])/(2*e); s2 += jac*(v[0]-2*v[1]+v[2])/e**2
        return -1j*s1, -1j*s2
    p1, p2 = pdots(lam)
    def G(z): a, _ = pdots(z); return a**2/dp(C, z)
    left = p2-(G(lam+H)-G(lam-H))/(2*H); right = mpc(0)
    for n in range(g):
        t = C.c[n]; Yt = roots(C, mpc(t, eps)); a1, _ = pdots(mpc(t, eps)); K, L = D[n]
        ddp = ev(C.dQ, t)/(2*Yt); right += a1**2/ddp*(K(lam)+ev(L, lam)/roots(C, lam))
    print("   variation identity at lambda = %s: left %s  right %s" % (nstr(lam, 6), nstr(left, 12), nstr(right, 12)))

if __name__ == "__main__":
    random.seed(5)
    run((1,), (mpf(3),)); run((1, 2), (mpf(4), mpf(1))); run((2, 3, 5), (mpf(3), mpf(1)/2, mpf(4))); run((1, 2, 3), (mpf(5), mpf(1), mpf(6)))
