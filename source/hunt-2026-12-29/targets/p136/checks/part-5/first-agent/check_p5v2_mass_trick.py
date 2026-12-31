#!/usr/bin/env python3
"""First agent, Part 5: numerical test (floating point) of the change of variables w -> Y -> w-hat in the proof of
Proposition 30.4 (replacement of P by mass times P; it belongs to an earlier proof of this proposition), for the modes 0,1,2,4,5,6 and P = c Re(w_0 w_4 w_5 conj(w_1 w_2 w_6)).
System A: Lambda + Z_4 + P;  system B: Lambda + Z_4 + M P.
Integration with classical Runge-Kutta of order 8 (scipy DOP853), both signs of lambda."""
import numpy as np
from scipy.integrate import solve_ivp
modes = np.array([0, 1, 2, 4, 5, 6]); om = (modes**2).astype(float)
up = [0, 3, 4]; dn = [1, 2, 5]
def mono(w): return w[0]*w[3]*w[4]*np.conj(w[1]*w[2]*w[5])
def P(w, c): return (c*mono(w)).real
def dP(w, c):                       # d/d conj(w_n) of Re(c z) = (c z + conj(c z))/2
    r = np.zeros(6, complex)
    for k in dn: r[k] = 0.5*c*mono(w)/np.conj(w[k])
    for k in up: r[k] = 0.5*np.conj(c*mono(w))/np.conj(w[k])
    return r
def rhs(w, lam, c, mass):
    M = (abs(w)**2).sum()
    g = om*w + 2*lam*M*w - lam*abs(w)**2*w
    g = g + (M*dP(w, c) + P(w, c)*w if mass else dP(w, c))
    return -1j*g
def run(w0, T, lam, c, mass, n=200):
    f = lambda t, y: (lambda r: np.concatenate([r.real, r.imag]))(rhs(y[:6]+1j*y[6:], lam, c, mass))
    s = solve_ivp(f, (0, T), np.concatenate([w0.real, w0.imag]), method='DOP853', rtol=1e-12, atol=1e-13, dense_output=True)
    return lambda t: (lambda y: y[:6]+1j*y[6:])(s.sol(t))
rng = np.random.default_rng(3)
for lam in (1.0, -0.7):
    for trial in range(2):
        w0 = (0.5+0.3*rng.random(6))*np.exp(2j*np.pi*rng.random(6)); c = 1.3*np.exp(0.0j)
        M = (abs(w0)**2).sum(); mu1 = M**(-0.25); T = 6.0; T1 = mu1**2*T
        A = run(w0, T1, lam, c, False)
        ts = np.linspace(0, T, 4001)
        Y = lambda t: mu1*np.exp(1j*om*mu1**2*t)*A(mu1**2*t)
        PY = np.array([P(Y(t), c) for t in ts])
        # Simpson rule for theta on the even grid points
        h = ts[1]-ts[0]; th = np.zeros(2001)
        for k in range(2000): th[k+1] = th[k] + h/3*(PY[2*k]+4*PY[2*k+1]+PY[2*k+2])
        B = run(mu1*w0, T, lam, c, True)
        dev = 0; swing = []
        for k in range(0, 2001, 20):
            t = ts[2*k]; wh = np.exp(-1j*om*t-1j*th[k])*Y(t); dev = max(dev, abs(wh-B(t)).max()); swing.append(abs(B(t))**2)
        swing = np.array(swing)
        print("lambda=%g: M(w)=%.4f, M(Y)*mu1^2=%.12f, max|w-hat - direct solution| = %.1e, changes of the actions up to %.3f"
              % (lam, M, (abs(Y(1.0))**2).sum()*mu1**2, dev, (swing.max(0)-swing.min(0)).max()))
