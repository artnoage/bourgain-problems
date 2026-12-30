"""One-site coupling P_x = (z^q + zbar^q)/2, q = 2r+2 (real, not gauge invariant, coefficients 1/2).
   i z' = v z + eps*(q/2)*zbar^(q-1).   J = |z|^2.
   Claims:  J'^2 = q^2 (eps^2 J^q - (E - v J)^2),  E = v J + eps Re z^q ;
            if 0 <= v < (r+1) eps ((1-kap) I)^r, no solution keeps J in [(1-kap)I,(1+kap)I] for all t >= 0.
   The proof is in the report; this file only guards against slips of algebra."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp

x, y, v, e = sp.symbols('x y v e', real=True)
for q in (3, 4, 5, 6):
    z = x + sp.I*y
    zq = sp.expand(z**q); re, im = sp.re(zq), sp.im(zq)
    zb = sp.expand((x - sp.I*y)**(q-1))
    zdot = sp.expand(-sp.I*(v*z + e*sp.Rational(q, 2)*zb))
    xd, yd = sp.re(zdot), sp.im(zdot)
    J = x**2 + y**2; E = v*J + e*re
    Jd = sp.expand(2*x*xd + 2*y*yd)
    Ed = sp.expand(sp.diff(E, x)*xd + sp.diff(E, y)*yd)
    ident = sp.expand(Jd**2 - q**2*(e**2*J**q - (E - v*J)**2))
    print('q=%d  dE/dt=0: %s   identity for J\'^2: %s' % (q, Ed == 0, ident == 0))

rng = np.random.default_rng(1)
def run(q, vv, eps, I, kap, T):
    r = q/2 - 1
    J0 = I*rng.uniform(1-kap, 1+kap); ph = rng.uniform(0, 2*np.pi)
    f = lambda t, u: (lambda w: [w.real, w.imag])(-1j*(vv*(u[0]+1j*u[1]) + eps*(q/2)*(u[0]-1j*u[1])**(q-1)))
    out = lambda t, u: min(u[0]**2+u[1]**2 - (1-kap)*I, (1+kap)*I - (u[0]**2+u[1]**2))
    out.terminal = True; out.direction = -1
    s = solve_ivp(f, (0, T), [np.sqrt(J0)*np.cos(ph), np.sqrt(J0)*np.sin(ph)], events=out, rtol=1e-10, atol=1e-13)
    return s.t[-1]*eps*I**r, s.status == 1

for q in (3, 4, 6):
    r = q/2 - 1; stay = 0; tm = []; n = 400
    for _ in range(n):
        eps = 10**rng.uniform(-2, 0); I = 10**rng.uniform(-2, 0); kap = 0.25
        vv = rng.uniform(0, 1)*(r+1)*eps*((1-kap)*I)**r
        t, left = run(q, vv, eps, I, kap, 400/(eps*I**r)); stay += (not left); tm.append(t)
    print('r=%g: below threshold, %d of %d random solutions stay in the window; median and max of exit time * eps I^r: %.3f %.3f' % (r, stay, n, np.median(tm), max(tm)))
# control: v = (r+1) eps I^r has an equilibrium of (J, q*phase) at J = I, cos = -1, inside the window
for q in (3, 4, 6):
    r = q/2 - 1; eps, I, kap = 0.1, 0.3, 0.25; vv = (r+1)*eps*I**r
    zz = np.sqrt(I)*np.exp(1j*np.pi/q)
    print('r=%g control: |dz/dt| at the equilibrium = %.2e' % (r, abs(vv*zz + eps*(q/2)*np.conj(zz)**(q-1))))
