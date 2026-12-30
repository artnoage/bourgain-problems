"""b of different signs, V = 0, P = q0^3 q1^3 + cc (degree 6, r = 2), rescaled: H = (J0^2-J1^2)/2 + 2 eps (J0 J1)^{3/2} cos(phi), phi = 3(th0+th1).
D = J0-J1 is conserved; the solution blows up in finite time iff the component of {S : |h - D S/2| <= 2 eps ((S^2-D^2)/4)^{3/2}} containing S0 is unbounded.
Fraction of data (J0,J1 uniform in [1,2], phi uniform) which blow up, compared with eps (the size e of the coupling) and with the excluded zone |2 D| <= nu = eps^{(1-kappa)/2}."""
import numpy as np
rng = np.random.default_rng(3)
n = 400000
for eps in (1e-2, 1e-3, 1e-4, 1e-5):
    J0, J1 = rng.uniform(1, 2, (2, n)); ph = rng.uniform(0, 2 * np.pi, n)
    D = J0 - J1; S0 = J0 + J1
    h = D * S0 / 2 + 2 * eps * (J0 * J1) ** 1.5 * np.cos(ph)
    # forbidden somewhere above S0 or not:  test on a logarithmic grid S0 * [1, 1e4/eps^(1/2)]
    ok = np.ones(n, bool)
    for x in np.exp(np.linspace(0, np.log(1e3 / np.sqrt(eps)), 1500))[1:]:
        S = S0 * x
        ok &= np.abs(h - D * S / 2) <= 2 * eps * ((S * S - D * D) / 4) ** 1.5
    # solutions which first go down and then up are included: the turning point is on the lower side; the component is what matters
    fr = ok.mean()
    nu = eps ** 0.375
    print("eps=%g  blow-up fraction %.5f  (/eps = %.2f)   max |D| among them %.3g (/eps = %.1f)   excluded zone |D|<=nu/2=%.3g" % (eps, fr, fr / eps, np.abs(D[ok]).max() if ok.any() else 0, np.abs(D[ok]).max() / eps if ok.any() else 0, nu / 2))
# direct integration of one solution with D = 0, cos(phi) = 0: x' = 6 eps x^3, blow-up time 1/(12 eps x0^2)
from scipy.integrate import solve_ivp
eps = 1e-2; x0 = 1.0
def f(t, z):
    q = z[:2] + 1j * z[2:]
    g = np.array([1, -1]) * np.abs(q) ** 2 * q + eps * np.array([3 * np.conj(q[0]) ** 2 * np.conj(q[1]) ** 3, 3 * np.conj(q[1]) ** 2 * np.conj(q[0]) ** 3])
    d = -1j * g
    return np.concatenate([d.real, d.imag])
for sgn in (1, -1):
    th = np.array([sgn * np.pi / 2 / 3, 0.0]); q = np.sqrt(x0) * np.exp(-1j * th)
    T = 1 / (12 * eps * x0 ** 2)
    sol = solve_ivp(f, (0, 0.99 * T), np.concatenate([q.real, q.imag]), method="DOP853", rtol=1e-11, atol=1e-13)
    x = sol.y[0, -1] ** 2 + sol.y[2, -1] ** 2
    print("sin(phi)=%+d: J0(0.99 T*) = %.6g; formula x0/sqrt(1 -+ 12 eps x0^2 t) = %.6g" % (sgn, x, x0 / np.sqrt(1 - sgn * 0.99)))
