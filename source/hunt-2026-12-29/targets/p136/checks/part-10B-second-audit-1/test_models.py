"""Finite-mode tests for Theorem 1.
System (1) with n = 1, 2 only: z_n' = -i w_n(I) z_n + eps X_n(z), X_n = -i dF/dconj(z_n).
A: example of the Remark (convexity cannot be dropped): exact growth exp(2 T0).
B: largest change of the actions up to T0/eps over a grid of initial data, for
   B1 convex      w = (I1, I2),    F = 2 Re(z1 conj z2)   resonance (1,-1): form 2
   B2 indefinite  w = (I1, -I2),   F = 2 Re(z1 z2)        resonance (1, 1): form 0   (H2') fails
   B3 indefinite  w = (I1, -2 I2), F = 2 Re(z1 z2)        resonance (1, 1): form -1  (H2) fails, (H2') holds
"""
import numpy as np

def rhs(kind, eps, z1, z2):
    I1, I2 = abs(z1) ** 2, abs(z2) ** 2
    if kind == 'B1':
        return -1j * I1 * z1 - 1j * eps * z2, -1j * I2 * z2 - 1j * eps * z1
    c = 1.0 if kind == 'B2' else 2.0
    return (-1j * I1 * z1 - 1j * eps * np.conj(z2),
            1j * c * I2 * z2 - 1j * eps * np.conj(z1))

def flow(kind, eps, z1, z2, T, dt=0.05):
    n = int(np.ceil(T / dt)); dt = T / n
    I10, I20 = abs(z1) ** 2, abs(z2) ** 2
    best = np.zeros(z1.shape)
    for _ in range(n):
        a1, a2 = rhs(kind, eps, z1, z2)
        b1, b2 = rhs(kind, eps, z1 + dt / 2 * a1, z2 + dt / 2 * a2)
        c1, c2 = rhs(kind, eps, z1 + dt / 2 * b1, z2 + dt / 2 * b2)
        d1, d2 = rhs(kind, eps, z1 + dt * c1, z2 + dt * c2)
        z1 = z1 + dt / 6 * (a1 + 2 * b1 + 2 * c1 + d1)
        z2 = z2 + dt / 6 * (a2 + 2 * b2 + 2 * c2 + d2)
        best = np.maximum(best, abs(abs(z1) ** 2 - I10) + abs(abs(z2) ** 2 - I20))
    return z1, z2, best

print('A: I1(T0/eps)/I1(0) against exp(2 T0), T0 = 1')
for eps in (0.1, 0.01, 0.001):
    a = np.array([0.2 + 0j])
    z1, z2, _ = flow('B2', eps, a, -1j * a, 1.0 / eps, 0.02)
    print('   eps', eps, 'ratio', (abs(z1) ** 2 / 0.04)[0], 'exact', np.exp(2.0), ' I1-I2', (abs(z1) ** 2 - abs(z2) ** 2)[0])

r = np.linspace(0.0, 0.35, 15)
ph = np.linspace(0, 2 * np.pi, 24, endpoint=False)
R1, R2, P = np.meshgrid(r, r, ph, indexing='ij')
z10 = (R1 * np.exp(1j * P)).ravel()
z20 = (R2 + 0j).ravel()
# extra data exactly on the resonances
q = np.linspace(0.02, 0.35, 12)
Q, PH = np.meshgrid(q, ph, indexing='ij')
for kind, ratio in (('B1', 1.0), ('B2', 1.0), ('B3', np.sqrt(2.0))):
    y1 = np.concatenate([z10, (Q * ratio * np.exp(1j * PH)).ravel()])
    y2 = np.concatenate([z20, (Q + 0j).ravel()])
    print(kind, ' sup over', y1.size, 'data of |I(t)-I(0)|_1, t <= 1/eps')
    for eps in (0.04, 0.01, 0.0025, 0.000625):
        _, _, best = flow(kind, eps, y1.copy(), y2.copy(), 1.0 / eps, 0.2)
        print('   eps %.6f  sup %.5f   sup/sqrt(eps) %.3f' % (eps, best.max(), best.max() / np.sqrt(eps)))
