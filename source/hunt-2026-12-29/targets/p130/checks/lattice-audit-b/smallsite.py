"""One site with a much smaller interval and much smaller actions, and V chosen AGAINST the theorem (r = 2, two sites, exactly integrable).
   xi_0 in [delta, 2 delta], xi_1 in [X, 2X], delta = X^a, 1 < a < 3/2 (for a >= 3/2 condition (1.3) fails).
   P = |q_1|^4 (q_0 qbar_1 + c.c.), the strongest monomial of degree 6 for the small site; b = (1,1), (1,-1), (-1,1).
   N = J_0+J_1 and H are conserved.  V_0-V_1 is chosen such that l = (1,-1) has the divisor |l.(V+v)| = nu(l) = max(nu_0,nu_1) exactly.
   Scales as in Section 3.1 of the text: xibar_0 = X, xibar_1 = 2X, xilow_0 = delta, xilow_1 = 2 delta.
   Printed: max |J_0(t)-xi_0| over the worst phase and both signs of the divisor, divided by I_0 (bound (3.23): <= 1),
   and divided by the prediction (delta/X)^{1/2} e_0^{3 kappa/4}."""
from mpmath import mp, mpf, sqrt, log
mp.dps = 120
kappa = mpf(1)/4

def bisect(f, a, b, n=420):
    fa = f(a)
    for _ in range(n):
        c = (a+b)/2
        if (f(c) > 0) == (fa > 0): a = c
        else: b = c
    return (a+b)/2

def extent(g, x0, step, lo, hi):
    out = []
    for sg in (1, -1):
        x, h = x0, step
        while True:
            y = x + sg*h
            if y <= lo or y >= hi: return None
            if abs(g(y)) > 1: break
            x = y; h *= mpf('1.05')
        out.append(bisect(lambda z: 1-abs(g(z)), x, y))
    return out

print("kappa =", kappa)
for a in (mpf('1.1'), mpf('1.25'), mpf('1.4')):
    for b in ((1, 1), (1, -1), (-1, 1)):
        old = None
        for k in (4, 8, 16, 32, 64):
            X = mpf(10)**(-k); d = X**a
            e0 = X**3/d**2; e1 = (2*X)**3/(2*d)**2
            nu0 = e0**((1-kappa)/2)*d; nu1 = e1**((1-kappa)/2)*2*d; I0 = e0**(kappa/4)*nu0
            nul = max(nu0, nu1)
            worst = mpf(0); ok = True
            for c in (mpf(1), mpf(3)/2, mpf(2)):
                xi0, xi1 = c*d, mpf(3)/2*X; N = xi0+xi1
                for sgn in (1, -1):
                    Vd = sgn*nul - b[0]*xi0 + b[1]*xi1
                    h = lambda x: Vd*x + mpf(b[0])/2*x**2 + mpf(b[1])/2*(N-x)**2
                    A = lambda x: 2*sqrt(x)*(N-x)**(mpf(5)/2)
                    for c0 in (mpf(-1), mpf(0), mpf(1)):
                        E = h(xi0) + A(xi0)*c0
                        g = lambda x: (E-h(x))/A(x)
                        st = A(xi0)/nul*mpf(10)**(-10)
                        xs = xi0
                        if abs(c0) == 1:
                            for s in (st, -st):
                                if abs(g(xi0+s)) < 1: xs = xi0+s
                        ex = extent(g, xs, st, mpf(0), N)
                        if ex is None: ok = False; continue
                        worst = max(worst, abs(ex[0]-xi0), abs(ex[1]-xi0))
            q = worst/I0; pred = sqrt(d/X)*e0**(3*kappa/4)
            rate = "" if old is None else "  local exponent in e_0: %.4f (predicted %.4f)" % (
                float(log(q/old[1])/log(e0/old[0])), float((a-1)/2/(3-2*a) + 3*kappa/4))
            print("a=%s b=%-7s X=1e-%-3d e_0=%.1e nu_0/xi_0=%.1e | dev/I_0 = %.3e  (<=1: %s)  quotient to prediction %.3f  librates away from 0: %s%s"
                  % (a, b, k, float(e0), float(nu0/d), float(q), q <= 1 and ok, float(q/pred), ok, rate))
            old = (e0, q)
