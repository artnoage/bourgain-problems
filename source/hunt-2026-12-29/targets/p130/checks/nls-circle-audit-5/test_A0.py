#!/usr/bin/env python3
"""Illustration for the remark on the size of A_0(f,M).  By non-resonant terms the modes 3 and 2 are forced by the modes 0, +-1:
     mode 3:  b u_1^2 conj(u_{-1})                                (frequency 1, against 9),
     mode 2:  b (u_1^2 conj(u_0) + 2 u_0 u_1 conj(u_{-1}))        (frequencies 2 and 0, against 4).
So for ALL data (1.2) the relative change of |u_3|^2 is of the order |b| A 3^{M/2}, and (1.4) can hold only if A <= C(f) 3^{-M}.
To first order in A, with w = u_n(0) and the forcing terms c_i at t = 0 with the frequencies nu_i,
     u_n(t) e^{i n^2 t} / w = 1 - b sum_i (c_i/w) (e^{i(n^2-nu_i)t} - 1)/(n^2 - nu_i).
Annulus data (1.2), f(y) = y + y^2, Galerkin system |n| <= 5; the prediction is compared with the simulation."""
import numpy as np


def run(N, M, A, seed, T, dt, B=16):
    rng = np.random.default_rng(seed)
    n = np.arange(-N, N + 1)
    br = np.maximum(1, abs(n)).astype(float)
    z = np.sqrt(rng.uniform(.5, 1, (B, 2 * N + 1))) * np.exp(2j * np.pi * rng.random((B, 2 * N + 1)))
    u = np.sqrt(A * br ** (-M)) * z
    G = 1
    while G < 6 * N + 2:
        G *= 2
    idx = n % G
    e1 = np.exp(-1j * n.astype(float) ** 2 * dt / 2)
    e2 = e1 * e1

    def f(u):
        U = np.zeros((B, G), complex)
        U[:, idx] = u
        x = np.fft.ifft(U, axis=1) * G
        y = np.abs(x) ** 2
        return -1j * np.fft.fft((y + y * y) * x, axis=1)[:, idx] / G

    I0 = np.abs(u) ** 2
    u3, u2, u1, u0, um = (u[:, N + j].copy() for j in (3, 2, 1, 0, -1))
    t = np.linspace(0, 2 * np.pi, 8001)[None, :]

    def sup(w, n2, terms):
        s = 1
        for c, nu in terms:
            s = s - (c / w)[:, None] * (np.exp(1j * (n2 - nu) * t) - 1) / (n2 - nu)
        return np.abs(np.abs(s) ** 2 - 1).max(1)

    pred3 = sup(u3, 9, [(u1 ** 2 * um.conj(), 1), (2 * u1 * u2 * u0.conj(), 5), (2 * u0 * u2 * um.conj(), 3)])
    pred2 = sup(u2, 4, [(u1 ** 2 * u0.conj(), 2), (2 * u0 * u1 * um.conj(), 0)])
    dev = np.zeros_like(I0)
    for _ in range(int(T / dt)):
        k1 = f(u)
        a = e1 * (u + dt / 2 * k1)
        k2 = f(a)
        b = e1 * u + dt / 2 * k2
        k3 = f(b)
        cc = e2 * u + dt * e1 * k3
        k4 = f(cc)
        u = e2 * (u + dt / 6 * k1) + dt / 3 * e1 * (k2 + k3) + dt / 6 * k4
        np.maximum(dev, np.abs(np.abs(u) ** 2 / I0 - 1), out=dev)
    return (3, dev[:, N + 3], pred3), (2, dev[:, N + 2], pred2)


for M, A in ((12, 1e-3), (12, 1e-4), (12, 1e-5), (16, 1e-5), (16, 1e-6), (16, 1e-7), (20, 1e-7), (20, 1e-8), (20, 1e-9)):
    for mode, d, p in run(5, M, A, 5, 40.0, 0.001):
        print(f"M={M} A={A:.0e} mode {mode}: A*{mode}^M={A*float(mode)**M:.1e}, 5A^(1/2)={5*A**.5:.1e}; sup_t |change|/|u_n(0)|^2: min {d.min():.2e}, median {np.median(d):.2e}, "
              f"max {d.max():.2e}; quotient to first order prediction in [{(d/p).min():.3f},{(d/p).max():.3f}]; min/(A {mode}^(M/2)) = {d.min()/(A*mode**(M/2)):.3f}; "
              f"(1.4) violated in {np.mean(d > 5*A**.5)*100:.0f}% of the data", flush=True)
