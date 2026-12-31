"""Leading-order energy balance of ONE pulse, computed separately from (4.1) and from (4.2) (x = t-t_i, u = u-hat, |alpha-theta_i| = w0 x):
 mode 1: w0*2*rho*int rho' = 2 w0 rho gamma;   clock: sum nu_n n^{-2s} J_n' = eps P w0 rho x (|K|^D)'  ->  -2 w0 rho gamma after integration by parts.
 Identities used: sum_n Im(K e^{i nu_n x}) = 0 and sum_n nu_n Im(K e^{i nu_n x}) = -(m/2)(|K|^2)'."""
import numpy as np
rng = np.random.default_rng(0); m, D, Lam, mu = 80, 20, 100., .5; nu = rng.uniform(Lam, 2*Lam, m); tau = 8/(mu*Lam)
x = np.linspace(-tau/2, tau/2, 400001); K = np.zeros_like(x, dtype=complex); dK = K.copy()
for v in nu: e = np.exp(-1j*v*x)/m; K += e; dK += -1j*v*e
S0 = sum((K*np.exp(1j*v*x)).imag for v in nu); S1 = sum(v*(K*np.exp(1j*v*x)).imag for v in nu); dK2 = 2*(K.conj()*dK).real
print('identities: %.1e, %.1e (relative)' % (np.abs(S0).max(), np.abs(S1 + m/2*dK2).max()/np.abs(S1).max()))
epsP, w0, rho = 1., .7, .4; gam = epsP/2*np.trapezoid(np.abs(K)**D, x)
clock = np.trapezoid(-(epsP*D/m)*rho*w0*x*np.abs(K)**(D-2)*S1, x)          # sum_n nu_n n^{-2s} J_n' from (4.2)
print('mode 1: %+.10f   clock: %+.10f' % (2*w0*rho*gam, clock))
