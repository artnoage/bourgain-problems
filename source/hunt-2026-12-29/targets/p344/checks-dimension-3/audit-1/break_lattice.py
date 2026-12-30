"""Break attempts for Theorem 1 with exponentials f_c = a_c e(c.x+|c|^2 t) (large envelopes), i.e. for
   R_p(a) = ||sum a_n e(n.x+phi(n) t)||_p^p / (sum |a_n|^2)^{p/2}  (average over the period / a long box).
A. constant coefficients, full N x N lattice (tensor formula), N up to 1024.
B. nonlinear power iteration a <- P(|S|^{p-2}S) (increases R_p monotonically for p>=2) from many starts, N=4,8,16.
C. structured sets: line, parabola {(n,n^2)}, circle-like arcs, multi-scale Cantor sets, satellites, several bushes (phases adapted to several points).
"""
import numpy as np, sys, time
from scipy import fft as sf
rng = np.random.default_rng(1)


def tensor_const(N, ps):
    """int |S1(x1,t)S1(x2,t)|^p with S1=sum_{n<N} e(nx+n^2t): grid in x: 4N, t: Gauss-type grid with 8N^2 points (t->1-t symmetry)"""
    Nx = 4 * N; Nt = 8 * N * N
    n = np.arange(N)
    acc = np.zeros(len(ps)); block = 512
    half = Nt // 2 + 1
    w = np.ones(half); w[0] = .5; w[-1] = .5
    for b in range(0, half, block):
        t = np.arange(b, min(half, b + block)) / Nt
        A = np.zeros((len(t), Nx), complex)
        A[:, :N] = np.exp(2j * np.pi * ((n * n)[None, :] * t[:, None] % 1.0))
        S = np.abs(sf.ifft(A, axis=1, workers=8) * Nx)
        for k, p in enumerate(ps):
            acc[k] += np.sum(w[b:b + block] * np.mean(S ** p, axis=1) ** 2)
    return acc / half / 1.0 * half / (np.sum(w)) / np.array([N ** p for p in ps])


if 'A' in sys.argv:
    ps = [3.0, 3.5, 3.8, 3.9, 4.0]
    print('A. constant coefficients on the N x N lattice, R_p; p =', ps, ' (Yang: R_p <= 1+32/(4-p) for lattices)')
    for N in [4, 8, 16, 32, 64, 128, 256]:
        t0 = time.time(); r = tensor_const(N, ps)
        print(N, np.round(r, 4), f'{time.time() - t0:.1f}s', flush=True)


class Grid:
    """exponentials n in [0,N)^2 with phase |n|^2 t on the torus T^3"""
    def __init__(s, N, ox=3, ot=4):
        s.N = N; s.Nx = sf.next_fast_len(ox * N); s.Nt = ot * N * N + 1
        n = np.arange(N); s.q = (n[:, None] ** 2 + n[None, :] ** 2)

    def value_and_grad(s, a, p):
        N, Nx = s.N, s.Nx
        tot = 0; g = np.zeros((N, N), complex)
        block = max(1, min(s.Nt, 2 ** 22 // (Nx * Nx)))
        for b in range(0, s.Nt, block):
            t = np.arange(b, min(s.Nt, b + block)) / s.Nt
            ph = np.exp(2j * np.pi * (s.q[None] * t[:, None, None] % 1.0))
            A = np.zeros((len(t), Nx, Nx), complex); A[:, :N, :N] = a[None] * ph
            S = sf.ifft2(A, axes=(1, 2), workers=8) * Nx * Nx
            m = np.abs(S)
            tot += np.sum(m ** p)
            G = sf.fft2(m ** (p - 2) * S, axes=(1, 2), workers=8)[:, :N, :N] * ph.conj()
            g += G.sum(0)
        nrm = Nx * Nx * s.Nt
        return tot / nrm, g / nrm


def power(gr, a, p, it=60, tol=1e-5):
    a = a / np.linalg.norm(a); last = 0
    for k in range(it):
        v, g = gr.value_and_grad(a, p)
        if v - last < tol * v:
            break
        last = v; a = g / np.linalg.norm(g)
    return v, a


def starts(N):
    n = np.arange(N); X, Y = np.meshgrid(n, n, indexing='ij')
    one = np.ones((N, N), complex)
    yield 'constant', one
    yield 'random signs', rng.choice([-1., 1.], size=(N, N)) + 0j
    yield 'random gauss', rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    yield 'gaussian bump', np.exp(-((X - N / 2) ** 2 + (Y - N / 2) ** 2) / (N / 4) ** 2) + 0j
    yield 'line + small', (Y == 0) * 1. + .01 * one
    yield 'diagonal line', (X == Y) * 1. + .01 * one
    yield 'parabola', (Y == (X * X) // N) * 1. + .01 * one
    c = np.zeros((N, N), complex)
    for (x0, y0, t0) in [(0, 0, 0), (.37, .21, .5), (.11, .77, 1 / 3)]:
        c += np.exp(-2j * np.pi * (X * x0 + Y * y0 + (X * X + Y * Y) * t0))
    yield '3 bushes', c
    k = 1
    can = np.zeros((N, N)); idx = np.zeros(N, bool)
    L = int(np.log2(N)); 
    good = np.array([all((v >> (2 * j + 1)) & 1 == 0 for j in range((L + 1) // 2)) for v in range(N)])
    yield 'Cantor set (base 4)', np.outer(good, good) + .001 * one
    sat = np.zeros((N, N)); sat[:max(2, N // 8), :max(2, N // 8)] = 1
    for j in range(1, L):
        sat[2 ** j, 0] += 1; sat[0, 2 ** j] += 1
    yield 'cluster + satellites', sat + .001 * one
    d = 1 / (1. + X + Y); yield 'decaying 1/|n|', d + 0j


if 'B' in sys.argv:
    for p in (3.5, 3.8):
        print(f'B. p={p}: value of R_p at the start -> after nonlinear power iteration', flush=True)
        for N in (4, 8, 16):
            gr = Grid(N)
            for name, a in starts(N):
                a = a / np.linalg.norm(a); v0, _ = gr.value_and_grad(a, p)
                v, b = power(gr, a, p, it=40 if N < 16 else 12)
                pr = np.sum(np.abs(b) ** 2) ** 2 / np.sum(np.abs(b) ** 4)
                print(f'   N={N:3d} {name:22s} {v0:8.4f} -> {v:8.4f}   effective number of caps {pr:7.1f}', flush=True)
