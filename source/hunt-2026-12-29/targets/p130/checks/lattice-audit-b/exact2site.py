"""Two integrable two-site systems with V = 0 (completely resonant), r = 2.
   xi_0, xi_1 of order X; all intervals of length ~X, so e = X^{r+1}/X^2 = X, nu = e^{(1-kappa)/2} X, I = e^{kappa/4} nu.
   (S) b = (1, 1),  P = q_0^3 qbar_1^3 + c.c.: M = J_0+J_1 conserved, E = D^2 + 2 (M^2/4-D^2)^{3/2} cos phi, D = (J_0-J_1)/2
   (O) b = (1,-1),  P = q_0^3 q_1^3 + c.c.   : D = J_0-J_1 conserved, E = D S + 2 (S^2-D^2/4)^{3/2} cos phi, S = (J_0+J_1)/2
   The initial point has the divisor |l.v| = nu exactly (worst admitted case of (3.10)) and the worst phase.
   Exact extent of the orbit (level curves, 80 digits):  dev = max |J_j(t)-xi_j|, printed as dev/I (prediction e^{3 kappa/4}, bound (3.23): dev <= I),
   (No KAM theorem is used: both systems are integrable by two conserved quantities.)"""
from mpmath import mp, mpf, findroot, sqrt, log
mp.dps = 80
kappa = mpf(1)/4

def bisect(f, a, b, n=260):
    fa = f(a)
    for _ in range(n):
        c = (a+b)/2
        if (f(c) > 0) == (fa > 0): a = c
        else: b = c
    return (a+b)/2

def extent(g, x0, step):
    """g(x) = cos phi on the level curve through x0; the orbit fills the component of {|g| <= 1} which contains x0"""
    out = []
    for sg in (1, -1):
        x, h = x0, step
        while True:
            y = x + sg*h
            if abs(g(y)) > 1: break
            x = y; h *= mpf('1.05') if h > step*mpf(10)**10 else 2
            if abs(x-x0) > mpf(10)**16*step: return None
        out.append(bisect(lambda z: 1-abs(g(z)), x, y))
    return out

print("kappa =", kappa, "  prediction: dev/I ~ const * e^{3 kappa/4}")
for sys in ("S", "O"):
    old = None
    for k in (4, 6, 8, 12, 16, 24, 32, 48, 64):
        X = mpf(10)**(-k); e = X; nu = e**((1-kappa)/2)*X; I = e**(kappa/4)*nu
        worst = mpf(0); allok = True
        for sgn0 in (1, -1):                 # sign of the detuning
            for c0 in (mpf(-1), mpf(-1)/2, mpf(0), mpf(1)/2, mpf(1)):
                if sys == "S":               # l = (3,-3): |l.v| = 3 |xi_0-xi_1| = 6 |D0| = nu
                    M = 3*X; D0 = sgn0*nu/6
                    U = lambda D: 2*(M**2/4-D**2)**(mpf(3)/2)
                    E = D0**2 + U(D0)*c0
                    g = lambda D: (E-D**2)/U(D)
                    x0 = D0
                else:                        # l = (3,3): l.v = 3(xi_0-xi_1) = 3 D = nu
                    D = sgn0*nu/3; S0 = mpf(3)/2*X
                    U = lambda S: 2*(S**2-D**2/4)**(mpf(3)/2)
                    E = D*S0 + U(S0)*c0
                    g = lambda S: (E-D*S)/U(S)
                    x0 = S0
                eps0 = X**3/nu*mpf(10)**(-12)
                # start slightly inside if c0 = +-1 (turning point)
                xs = x0
                if abs(g(xs)) >= 1:
                    for h in (eps0, -eps0):
                        if abs(g(x0+h)) < 1: xs = x0+h
                ex = extent(g, xs, eps0)
                if ex is None: allok = False; continue
                worst = max(worst, max(abs(ex[0]-x0), abs(ex[1]-x0)))
        q = worst/I
        rate = "" if old is None else "  local exponent %.4f" % float(log(q/old[1])/log(e/old[0]))
        print("%s  X=e=1e-%d  dev/I = %.4e   dev<=I: %s  bounded: %s%s" % (sys, k, float(q), worst <= I, allok, rate))
        old = (e, q)
