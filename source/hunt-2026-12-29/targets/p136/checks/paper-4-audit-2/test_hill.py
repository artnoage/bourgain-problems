# Independent test of (B2), (W3), (W4), (4.32), (4.30), (4.4) with the discriminant of the Hill equation
# -y''+u y = la y for trigonometric polynomials u.  No finite gap formulas are used.
# Numerical evidence only.
from mpmath import mp, mpf, cos, sin, pi, sqrt, acosh, quad, matrix, eigsy, factorial, findroot
import sys
mp.dps = 34

def make(coefs):
    # coefs: list of (n, a_n, b_n): u = sum a_n cos 2 pi n x + b_n sin 2 pi n x
    return [(n, mpf(a), mpf(b)) for n, a, b in coefs]

def uval(c, x):
    return sum(a*cos(2*pi*n*x)+b*sin(2*pi*n*x) for n, a, b in c)

NST, ORD = 12, 34
def taylor_u(c, x0):
    t = [mpf(0)]*(ORD+1)
    for n, a, b in c:
        k = 2*pi*n
        ca, sa = cos(k*x0), sin(k*x0)
        # derivatives of a cos + b sin
        d = [a*ca+b*sa, k*(-a*sa+b*ca)]
        kk = mpf(1)
        for l in range(ORD+1):
            base = d[l % 2]
            sg = -1 if (l//2) % 2 else 1
            t[l] += sg*base*k**(l - (l % 2))/factorial(l)
    return t

class Hill:
    def __init__(self, c):
        self.c = c
        self.h = mpf(1)/NST
        self.tu = [taylor_u(c, i*self.h) for i in range(NST)]
        self.hp = [self.h**l for l in range(ORD+3)]
    def disc(self, la):
        # trace of the monodromy matrix
        res = []
        for init in ((mpf(1), mpf(0)), (mpf(0), mpf(1))):
            y, yp = init
            for i in range(NST):
                tu = self.tu[i]
                a = [y, yp]
                for l in range(ORD):
                    s = -la*a[l]
                    for q in range(l+1):
                        s += tu[q]*a[l-q]
                    a.append(s/((l+1)*(l+2)))
                y = sum(a[l]*self.hp[l] for l in range(len(a)))
                yp = sum(l*a[l]*self.hp[l-1] for l in range(1, len(a)))
            res.append((y, yp))
        return res[0][0]+res[1][1]

def eigen(c, M=14):
    # eigenvalues on functions of period 2: basis exp(i pi k x), |k|<=2M; even and odd k decouple
    out = []
    for par in (0, 1):
        ks = [k for k in range(-2*M, 2*M+1) if k % 2 == par]
        n = len(ks)
        # real symmetric form: use cos/sin basis -> complex hermitian replaced by real 2n matrix is wasteful; use eighe
        A = mp.matrix(n, n)
        for i, k in enumerate(ks):
            A[i, i] = (pi*k)**2
        for m, a, b in c:
            # u_hat(+m) = (a - i b)/2 , u_hat(-m) = (a + i b)/2
            up = (a - 1j*b)/2
            um = (a + 1j*b)/2
            for i, k in enumerate(ks):
                for j, l in enumerate(ks):
                    if k-l == 2*m: A[i, j] += up
                    if k-l == -2*m: A[i, j] += um
        E = mp.eighe(A, eigvals_only=True)
        out.append(sorted([E[i] for i in range(n)]))
    even, odd = out
    la0 = even[0]
    gaps = {}
    for n in range(1, 2*M-6):
        if n % 2 == 0:
            gaps[n] = (even[n-1], even[n])
        else:
            gaps[n] = (odd[n-1], odd[n])
    return la0, gaps

def gl(n):
    import numpy as np
    # Gauss-Chebyshev nodes are natural: v/rho is smooth
    return None

def integrals(H, lo, hi, n, N=14):
    # int v^p d la, p = 1,3,5, by the substitution la = tau + (g/2) cos th (midpoint rule in th = Gauss-Chebyshev)
    tau, g2 = (lo+hi)/2, (hi-lo)/2
    s1 = s3 = s5 = mpf(0)
    for i in range(N):
        th = pi*(i+mpf(1)/2)/N
        la = tau+g2*cos(th)
        D = H.disc(la)*(-1)**n
        v = acosh(D/2) if D > 2 else mpf(0)
        w = pi/N*g2*sin(th)
        s1 += w*v; s3 += w*v**3; s5 += w*v**5
    return s1, s3, s5

def functionals(c):
    N = 64
    U2 = H = J2 = mpf(0)
    for i in range(N):
        x = mpf(i)/N
        u = uval(c, x)
        ux = sum(2*pi*n*(-a*sin(2*pi*n*x)+b*cos(2*pi*n*x)) for n, a, b in c)
        uxx = sum(-(2*pi*n)**2*(a*cos(2*pi*n*x)+b*sin(2*pi*n*x)) for n, a, b in c)
        U2 += u*u/N
        H += (ux**2/2+u**3)/N
        J2 += (uxx**2/2+5*u*ux**2+mpf(5)/2*u**4)/N
    return U2, H, J2

def run(coefs, nmax=7):
    c = make(coefs)
    U2, HH, J2 = functionals(c)
    la0, gaps = eigen(c)
    H = Hill(c)
    print("u:", coefs, " lambda_0 =", mp.nstr(la0, 12))
    print("  check D(lambda_0)-2 =", mp.nstr(H.disc(la0)-2, 5))
    I, V3, V5 = {}, {}, {}
    for n in range(1, nmax+1):
        lo, hi = gaps[n]
        if hi-lo < mpf(10)**(-14):
            I[n] = V3[n] = V5[n] = mpf(0); continue
        s1, s3, s5 = integrals(H, lo, hi, n)
        I[n], V3[n], V5[n] = 2/pi*s1, s3, s5
    print("  gaps:", [mp.nstr(gaps[n][1]-gaps[n][0], 6) for n in range(1, nmax+1)])
    print("  I_n :", [mp.nstr(I[n], 6) for n in range(1, nmax+1)])
    b2 = 2*sum(2*pi*n*I[n] for n in I)
    print("  (B2)   int u^2 = %s ; 2 Sum 2 pi n I_n = %s ; rel.diff %s" % (mp.nstr(U2, 15), mp.nstr(b2, 15), mp.nstr((b2-U2)/U2, 3)))
    lin = sum((2*pi*n)**3*I[n] for n in I)
    w4 = lin-16*sum(n*V3[n] for n in I)
    print("  (W4)   H = %s ; formula = %s ; rel.diff %s" % (mp.nstr(HH, 15), mp.nstr(w4, 15), mp.nstr((w4-HH)/HH, 3)))
    q = -3*sum(I[n]**2 for n in I)
    print("  (4.4)  H - lin = %s ; -3 Sum I^2 = %s ; V_3 = %s ; |V_3|/|I|^3 = %s" % (mp.nstr(HH-lin, 10), mp.nstr(q, 10), mp.nstr(HH-lin-q, 5), mp.nstr(abs(HH-lin-q)/sqrt(sum(I[n]**2 for n in I))**3, 5)))
    l5 = sum((2*pi*n)**5*I[n] for n in I)
    ex = l5+mpf(5)/2*U2**2-mpf(640)/3*pi**2*sum(n**3*V3[n] for n in I)+64*sum(n*V5[n] for n in I)
    print("  (4.32) J2 = %s ; formula = %s ; rel.diff %s" % (mp.nstr(J2, 15), mp.nstr(ex, 15), mp.nstr((ex-J2)/J2, 3)))
    quadr = -40*pi**2*sum(n**2*I[n]**2 for n in I)
    rest = J2-l5-mpf(5)/2*U2**2
    print("  (4.30) J2 - lin - (5/2)(int u^2)^2 = %s ; -40 pi^2 Sum n^2 I_n^2 = %s ; ratio %s" % (mp.nstr(rest, 10), mp.nstr(quadr, 10), mp.nstr(rest/quadr, 8)))
    sys.stdout.flush()

run([(1, 1.2, 0), (2, 0, 0.9), (3, 0.5, 0.2)])
run([(1, 0.3, 0), (2, 0.1, 0.2), (3, 0.15, -0.1)])
run([(2, 0.6, 0), (3, 0.0, 0.7)])
run([(1, 4.0, 0), (2, 0, 3.0)])
