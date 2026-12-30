# Interface check for Lemma 2.4 (Sections 1-3 belong to the other referee): the multiplier F_C.
# |F_C| <= 1 everywhere, F_C(xi0)=1, |F_C| <= 16 nu1/kappa0 on C^{(2H)}.
import numpy as np
from scipy.special import j0
from scipy.integrate import quad
rng = np.random.default_rng(3)
f = lambda r: np.exp(-1 / (1 - r * r)) if r < 1 else 0.
Z = 2 * np.pi * quad(lambda r: r * f(r), 0, 1)[0]
g = np.linspace(0, 400, 40001)
rr = (np.arange(4000) + .5) / 4000; wr = 2 * np.pi * rr * np.exp(-1 / (1 - rr ** 2)) / 4000 / Z
hat = np.array([np.dot(wr, j0(2 * np.pi * e * rr)) for e in g])
print('phihat(0)=', hat[0], ' min 1-2pi^2 e^2 check:', np.min((hat - (1 - 2 * np.pi ** 2 * g ** 2))[:200]) >= -1e-9)
cphi = np.min(((1 / np.abs(hat[1:]) - 1) / g[1:] ** 2)[np.abs(hat[1:]) > 1e-14]); cphi = min(cphi, .99)
print('c_phi =', cphi)
def ph(x): return np.interp(x, g, hat, right=0)
worst1 = worst2 = 0
for trial in range(4000):
    k0 = 10 ** rng.uniform(-2, -.05); nu1 = k0 / 32 * 10 ** rng.uniform(-3, 0)
    a = rng.uniform(-1, 1); e = rng.choice([-1, 1]) * k0 * 10 ** rng.uniform(0, 1.5)
    if 1 + a * e < 0: continue
    b = np.sqrt(1 + a * e) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    q1 = 2 * int(np.ceil(5 / (k0 ** 2 * cphi)))
    G = lambda z: a * np.abs(z) ** 2 + 2 * (np.conj(b) * z).real + e
    R = 10 ** rng.uniform(-3, 1.5, 3000); z = R * np.exp(1j * rng.uniform(0, 2 * np.pi, 3000))
    F = G(z) * G(-z) / e ** 2 * np.abs(ph(np.abs(z))) ** q1
    worst1 = max(worst1, np.abs(F).max())
    # points within 2 nu1 of the circle g=0
    if abs(a) > 1e-3:
        c = -b / a; rad = 1 / abs(a); t = rng.uniform(0, 2 * np.pi, 3000); z = c + (rad + rng.uniform(-2 * nu1, 2 * nu1, 3000)) * np.exp(1j * t)
        F = G(z) * G(-z) / e ** 2 * np.abs(ph(np.abs(z))) ** q1
        worst2 = max(worst2, (np.abs(F) / (16 * nu1 / k0)).max())
print('max |F_C| =', worst1, '  max |F_C|/(16 nu1/kappa0) on C^(2H) =', worst2)
