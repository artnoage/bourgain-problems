#!/usr/bin/env python3
"""Illustration only (no proof, and M is far below 10^15): Galerkin system of i u_t = -u_xx + |u|^2 u + |u|^4 u, modes |n|<=N.
Data (1.2) (annulus) and (1.6) (Gaussian).  Reported: sup over t of | |u_n(t)|^2/|u_n(0)|^2 - 1 | (compare (1.4), (1.7)),
and <n> |omega_n - n^2 - omega_*| (compare (1.5)), omega_n = mean phase velocity."""
import sys
import numpy as np
from multiprocessing import Pool


def run(args):
    N, M, A, kind, seed, T, dt = args
    rng = np.random.default_rng(seed)
    B = 24
    n = np.arange(-N, N + 1)
    br = np.maximum(1, abs(n))
    if kind == 'annulus':
        z = np.sqrt(rng.uniform(.5, 1, (B, 2 * N + 1))) * np.exp(2j * np.pi * rng.random((B, 2 * N + 1)))
    else:
        z = (rng.normal(size=(B, 2 * N + 1)) + 1j * rng.normal(size=(B, 2 * N + 1))) / np.sqrt(2)
    u = np.sqrt(A * br.astype(float) ** (-M)) * z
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
    dev = np.zeros_like(I0)
    ph = np.zeros_like(I0)
    old = u.copy()
    rot = np.exp(1j * n.astype(float) ** 2 * dt)
    steps = int(T / dt)
    for k in range(steps):
        k1 = f(u)
        a = e1 * (u + dt / 2 * k1)
        k2 = f(a)
        b = e1 * u + dt / 2 * k2
        k3 = f(b)
        c = e2 * u + dt * e1 * k3
        k4 = f(c)
        u = e2 * (u + dt / 6 * k1) + dt / 3 * e1 * (k2 + k3) + dt / 6 * k4
        np.maximum(dev, np.abs(np.abs(u) ** 2 / I0 - 1), out=dev)
        ph -= np.angle(u * rot * np.conj(old))
        old = u.copy()
    om = ph / (steps * dt)          # omega_n - n^2
    ostar = om[:, [0, -1]].mean(1, keepdims=True)
    fr = np.abs(om - ostar) * br
    mass0, mass1 = I0.sum(1), (np.abs(u) ** 2).sum(1)
    return kind, A, dev.max(1), fr.max(1), np.abs(mass1 / mass0 - 1).max(), np.median(dev.max(1))


if __name__ == '__main__':
    N, M = 6, 6
    T, dt = 400.0, 0.002
    jobs = [(N, M, A, kind, 11, T, dt) for kind in ('annulus', 'gauss') for A in (4e-3, 1e-3, 2.5e-4)]
    with Pool(6) as p:
        for kind, A, dev, fr, mass, med in p.imap(run, jobs):
            print(f"{kind:8s} A={A:8.2e} 5A^(1/2)={5*A**.5:.3f}  max over n,t of relative change of the actions: median over 24 data {med:.2e}, "
                  f"max {dev.max():.2e} (max/A={dev.max()/A:.1f}); max <n>|omega_n-n^2-omega_*|/A={fr.max()/A:.2f}; mass error {mass:.1e}", flush=True)
