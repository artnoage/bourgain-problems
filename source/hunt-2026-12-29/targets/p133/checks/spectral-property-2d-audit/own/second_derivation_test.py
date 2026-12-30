"""Non-rigorous test of the auditor's second derivation, l = 0, delta = 1/20: the identity B(phi,w) = <f,w> without cut-off for functions w of E_0
which do not decay, and the Riccati identity for functions with compact support away from the zero r_0.
Q comes from Taylor series with 60 digits (forward shooting in double precision loses Q near r = 16); W and X from DOP853 in double precision.
"""
import numpy as np
from mpmath import mp, mpf
from scipy.integrate import solve_ivp, quad

mp.dps = 60
BETA = mpf("2.20620086465074607478363406457894019661027452060219")
H, N, R, D = 1/8, 44, 24, 1/20


def taylor_Q():
    """Coefficients of Q (as doubles) on the steps [kH,(k+1)H]."""
    rho, q, dq, out = mpf(0), BETA, mpf(0), []
    h = mpf(1)/8
    while rho < R:
        a, F = [q, dq], []
        for n in range(N-1):
            sq = sum(a[i]*a[n-i] for i in range(n+1))
            if n == 0:
                s2 = []
            s2.append(sq)
            F.append(a[n]-sum(s2[i]*a[n-i] for i in range(n+1)))
            if rho == 0:
                a.append(F[n]/(n+2)**2)
            else:
                a.append((rho*F[n]+(F[n-1] if n else 0)-(n+1)**2*a[n+1])/(rho*(n+2)*(n+1)))
        out.append(np.array([float(x) for x in a]))
        q = sum(c*h**i for i, c in enumerate(a))
        dq = sum(i*c*h**(i-1) for i, c in enumerate(a) if i)
        rho += h
    return out


TAB = taylor_Q()
DTAB = [np.array([i*c for i, c in enumerate(a)][1:]) for a in TAB]


def QP(r):
    k = min(int(r/H), len(TAB)-1)
    t = r-k*H
    return np.polyval(TAB[k][::-1], t), r*np.polyval(DTAB[k][::-1], t)


def data(name):
    k = 3 if name == "A" else 1

    def Vt(r):
        Q, P = QP(r)
        return (k*Q*P-D*np.exp(-r))/(1-D)

    def f(r):
        Q, P = QP(r)
        return Q if name == "A" else (27*Q+34*P+7*r*r*(Q-Q**3))/20
    return Vt, f


def integral(h, a, b, n=96):
    x = np.linspace(a, b, n+1)
    return sum(quad(h, p, q, epsabs=1e-13, epsrel=1e-12, limit=200)[0] for p, q in zip(x[:-1], x[1:]))


for name in "AB":
    Vt, f = data(name)
    r0 = 1e-6

    def rhs(r, y):
        W, Z, X, Y = y
        v = Vt(r)
        return [Z/r, r*v*W, Y/r, r*(v*X-f(r))]
    s = solve_ivp(rhs, (r0, R), [1, 0, 0, -f(r0)*r0**2/2], method="DOP853", rtol=1e-13, atol=1e-16, dense_output=True, max_step=H).sol
    c = -s(R)[3]/s(R)[1]

    def phi(r):
        y = s(r)
        return y[2]+c*y[0]

    def rdphi(r):
        y = s(r)
        return y[3]+c*y[1]
    print(f"({name}) c = {c:.9f}   (phi,f) = {integral(lambda r: r*phi(r)*f(r), r0, R):.9f}   phi(24) = {phi(R):.9f}")
    for text, w, dw in (("1", lambda r: 1.0, lambda r: 0.0),
                        ("(log(2+r))^(1/3)", lambda r: np.log(2+r)**(1/3), lambda r: np.log(2+r)**(-2/3)/3/(2+r)),
                        ("|log(r/40)|^(1/3)", lambda r: abs(np.log(r/40))**(1/3), lambda r: -abs(np.log(r/40))**(-2/3)/3/r)):
        B = integral(lambda r: rdphi(r)*dw(r)+r*Vt(r)*phi(r)*w(r), r0, R)
        print(f"    w = {text:18s} B(phi,w) = {B:.12f}   B(phi,w)-<f,w> = {B-integral(lambda r: r*f(r)*w(r), r0, R):.1e}")
    # Riccati identity: q(w) = int r (w'-U'w/U)^2 dr for w with compact support on one side of the zero of U = W
    for a, b in ((0.1, 0.9), (3.0, 20.0)):
        w = lambda r: np.sin(np.pi*(r-a)/(b-a))**2*(1+r)
        dw = lambda r: np.pi/(b-a)*np.sin(2*np.pi*(r-a)/(b-a))*(1+r)+np.sin(np.pi*(r-a)/(b-a))**2
        q = integral(lambda r: r*dw(r)**2+r*Vt(r)*w(r)**2, a, b)
        sq = integral(lambda r: r*(dw(r)-s(r)[1]/(r*s(r)[0])*w(r))**2, a, b)
        print(f"    support [{a},{b}]: q(w) = {q:.12f}   int r(w'-sw/r)^2 dr = {sq:.12f}   difference {q-sq:.1e}")
