"""Step 2 is claimed for EVERY x in the product of the boxes, not only for the fixed point.  Test at moderate parameters:
random independent x_i (rho_i in [R/4,.76R], alpha_i arbitrary, |J/s0^2-1|,|phi| <= delta), family A(x) from (4.4), one segment."""
import ctypes, numpy as np
from scipy.integrate import solve_ivp
lib = ctypes.CDLL('./block.so'); dp = ctypes.POINTER(ctypes.c_double); P_ = lambda x: x.ctypes.data_as(dp)
rng = np.random.default_rng(8); F_ = ctypes.c_double(0)
R = 1.0; r = R/4; m, D, M, s, lam1 = 120, 20, 100, 0.2, 0.7; d = D//2; mu = 0.5
def setup(Lam):
    tau = 8/(mu*Lam); G = np.arange(m, 2*m); w = G**s; a = np.ones(m+1); nu = rng.uniform(Lam, 2*Lam, m); s0 = r/np.sqrt(m)
    lam = np.concatenate([[lam1], nu - G**(-2*s)*s0**2]); x = np.linspace(-tau/2, tau/2, 8001)
    I = np.trapezoid(np.abs(np.exp(-1j*np.outer(x, nu)).mean(axis=1))**D, x); gamma = R/(2*(M-.5)); return tau, G, w, a, nu, s0, lam, gamma, 2*gamma/I
for Lam in (1e4, 1e6):
    tau, G, w, a, nu, s0, lam, gamma, epsP = setup(Lam)
    b = G**(-2*s)
    for delta in (0.0, 1e-3, 1e-2):
        worst = [0, 0, 0, 0]
        for trial in range(12):
            rho = rng.uniform(R/4, .76*R, M); al = rng.uniform(-np.pi, np.pi, M); J = s0**2*(1 + delta*rng.uniform(-1, 1, (M, m))); ph = delta*rng.uniform(-1, 1, (M, m))
            ti = (np.arange(M)+.5)*tau
            th = al + (lam1 + rho**2)*tau/2; c = np.sqrt(J)*np.exp(-1j*(np.outer(ti, nu) + ph + b*(J - s0**2)*tau/2))
            i = rng.integers(M); t0 = i*tau; u = np.sqrt(J[i])*np.exp(-1j*(nu*t0 + ph[i])); y = rho[i]*np.exp(-1j*al[i])
            z = np.empty(2*m+2); z[0], z[1] = y.real, y.imag; z[2::2] = u.real/w; z[3::2] = u.imag/w
            cr, ci, ct, st = c.real.copy(), c.imag.copy(), np.cos(th), np.sin(th)
            def rhs(t, zz):
                out = np.empty(2*m+2); lib.rhs(m, M, d, P_(zz), P_(lam), P_(a), P_(w), P_(cr), P_(ci), P_(ct), P_(st), ctypes.c_double(epsP), ctypes.c_double(r*r), P_(out), ctypes.byref(F_)); return out
            e = solve_ivp(rhs, (t0, t0+tau), z, rtol=1e-12, atol=1e-14, method='DOP853', first_step=.02*tau).y[:, -1]
            y1 = e[0]+1j*e[1]; u1 = w*(e[2::2]+1j*e[3::2])
            dphi = np.angle(u1*np.exp(1j*(nu*(t0+tau) + ph[i])))
            worst = [max(worst[0], abs((abs(y1)-rho[i])/gamma - 1)), max(worst[1], abs(np.angle(y1/y))/((lam1+R*R+1)*tau)), max(worst[2], np.abs(np.abs(u1)**2 - J[i]).max()/s0**2), max(worst[3], np.abs(dphi).max())]
        print(f"Lam={Lam:.0e} delta={delta:.0e}: max |increment/gamma - 1| = {worst[0]:.2e} (text's bound for the density: 7 D delta = {7*D*delta:.1e}); max |change of alpha|/(Omega tau) = {worst[1]:.3f}; max change of J/s0^2 = {worst[2]:.1e}; of phi = {worst[3]:.1e}")
