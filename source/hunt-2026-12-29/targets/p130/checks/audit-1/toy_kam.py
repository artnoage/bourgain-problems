"""Toy run of the scheme of Sections 4.1, 4.2, 4.5 (fixed v, no xi-dependence): checks the signs, the rescaling, the
frequency update (4.1), the recursion for Psi_n and conclusion (a).  One mode is artificially postponed for some steps.
Floating point; not a proof."""
import numpy as np

I = np.array([1.0, 0.5])
om0 = np.array([0.7131, 0.2907])
eps = 2e-3
M = 24
g = 2 * np.pi * np.arange(M) / M
T1, T2 = np.meshgrid(g, g, indexing='ij')
L = np.fft.fftfreq(M, 1.0 / M).astype(int)
L1, L2 = np.meshgrid(L, L, indexing='ij')


def H0(t1, t2, y1, y2):
    R = eps * (np.cos(t1 - t2) + 0.7 * np.sin(2 * t1 + t2) + y1 * np.cos(t2) + 0.5 * y2 * np.sin(t1 - 2 * t2)
               + 0.3 * y1 + 0.2 * np.cos(t1))
    Q = 0.05 * y1 ** 2 + 0.04 * y1 * y2 * (1 + np.cos(t1)) + 0.03 * y2 ** 2 + 0.02 * y1 ** 3 * np.sin(t2)
    return om0[0] * I[0] * y1 + om0[1] * I[1] * y2 + R + Q


def XH0(z):
    """right hand side of (2.6) for H0, by complex step derivatives"""
    h = 1e-30
    d = []
    for k in range(4):
        w = [zz.astype(complex) for zz in z]
        w[k] = w[k] + 1j * h
        d.append(H0(*w).imag / h)
    return [d[2] / I[0], d[3] / I[1], -d[0] / I[0], -d[1] / I[1]]


class Flow:
    """time one map of F = sum_l (f0_l + f1_l y1 + f2_l y2) e^{i l theta}"""

    def __init__(self, f0, f1, f2, mask):
        self.idx = np.argwhere(mask & ((abs(f0) + abs(f1) + abs(f2)) > 1e-18))
        self.l = [(L1[i, j], L2[i, j]) for i, j in self.idx]
        self.c = [(f0[i, j], f1[i, j], f2[i, j]) for i, j in self.idx]

    def rhs(self, z):
        t1, t2, y1, y2 = z
        d = [0, 0, 0, 0]
        for (a, b), (c0, c1, c2) in zip(self.l, self.c):
            # use the pair (l, -l) structure implicitly: all l are in the list
            e = np.exp(1j * (a * t1 + b * t2))
            v = c0 + c1 * y1 + c2 * y2
            d[0] = d[0] + 1j * a * v * e
            d[1] = d[1] + 1j * b * v * e
            d[2] = d[2] + c1 * e
            d[3] = d[3] + c2 * e
        return [d[2] / I[0], d[3] / I[1], -d[0] / I[0], -d[1] / I[1]]

    def __call__(self, z, steps=6):
        h = 1.0 / steps
        z = [np.asarray(x, dtype=complex) for x in z]
        for _ in range(steps):
            k1 = self.rhs(z)
            k2 = self.rhs([a + h / 2 * b for a, b in zip(z, k1)])
            k3 = self.rhs([a + h / 2 * b for a, b in zip(z, k2)])
            k4 = self.rhs([a + h * b for a, b in zip(z, k3)])
            z = [a + h / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip(z, k1, k2, k3, k4)]
        return z


flows, rhos = [], []


def Psi(z):
    for f, rho in zip(reversed(flows), reversed(rhos)):   # Psi_{n+1} = Psi_n o Phi_n o S_n
        z = f([z[0], z[1], rho * z[2], rho * z[3]])
    return z


def coefs(om):
    """degree 0 and degree 1 Fourier coefficients of R_n (H_n = P_n^{-1} H_0 o Psi_n)"""
    P = np.prod(rhos) if rhos else 1.0
    z0 = np.zeros_like(T1)
    h0 = H0(*Psi([T1, T2, z0, z0])) / P
    f0 = np.fft.fft2(h0) / M ** 2
    f0[0, 0] = 0
    out = [f0]
    # derivatives in y at y = 0: 4th order central differences
    for k in range(2):
        d = 0
        for c, s in ((8, 1), (-8, -1), (-1, 2), (1, -2)):
            hh = 1e-3
            yy = [z0, z0]
            yy[k] = z0 + s * hh
            d = d + c * H0(*Psi([T1, T2, yy[0], yy[1]])) / P / (12 * hh)
        f = np.fft.fft2(d) / M ** 2
        f[0, 0] -= om[k] * I[k]
        out.append(f)
    return out


om = om0.copy()
postponed = {(1, -1), (-1, 1)}
print("n  |R_n deg0|   |R_n deg1|    max|l=(1,-1)|   omega^(n)                 invariance error of K_n")
for n in range(7):
    f0, f1, f2 = coefs(om)
    r0, r1 = abs(f0).sum(), abs(f1).sum() + abs(f2).sum()
    # invariance error: sum_j omega_j d_theta_j K - X_{H_0}(K)
    K = Psi([T1, T2, np.zeros_like(T1), np.zeros_like(T1)])
    per = [(K[0] - T1).real, (K[1] - T2).real, K[2].real, K[3].real]
    X = XH0([k.real for k in K])
    err = 0
    omn = om + np.array([f1[0, 0].real / I[0], f2[0, 0].real / I[1]])
    for i in range(4):
        c = np.fft.fft2(per[i])
        dK = np.fft.ifft2(1j * (L1 * omn[0] + L2 * omn[1]) * c).real + (omn[i] if i < 2 else 0)
        err = max(err, abs(dK - X[i]).max())
    print(n, "%.3e  %.3e  %.3e  %s  %.3e" % (r0, r1, abs(f0[1, -1]), omn, err))
    # frequency update (4.1): the l = 0 part of degree one goes into N
    div = L1 * om[0] + L2 * om[1]
    mask = np.ones((M, M), bool)
    mask[0, 0] = False
    mask &= (abs(L1) + abs(L2)) <= 9
    if n < 3:
        for (a, b) in postponed:
            mask[a, b] = False
    dv = np.where(mask, div, 1.0)
    F = [np.where(mask, f / (1j * dv), 0) for f in (f0, f1, f2)]
    om = omn
    flows.append(Flow(*F, mask))
    rhos.append(0.5 if n < 5 else 1.0)
