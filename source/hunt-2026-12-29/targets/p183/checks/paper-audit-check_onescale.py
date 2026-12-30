"""Lemma onescale + window gap: numerical evaluation of the quadratic forms on Fourier blocks."""
import numpy as np
def Umat(g, freqs, Nq):
    """matrix of U_g on span(e_n, n in freqs) -> values on a grid; returns grid values (Nq x len)"""
    gi = np.array([[g[1,1], -g[0,1]], [-g[1,0], g[0,0]]])
    th = 2*np.pi*np.arange(Nq)/Nq
    v = gi @ np.array([np.cos(th), np.sin(th)]); r = np.hypot(v[0], v[1]); ph = np.arctan2(v[1], v[0])
    return (1/r)[:, None]*np.exp(1j*np.outer(ph, freqs)), np.exp(1j*np.outer(th, freqs))
def low(g1, g2, freqs, Nq):
    M = 0
    for g in (g1, g2):
        A, B = Umat(g, freqs, Nq); C = (B - A)/np.sqrt(Nq); M = M + C.conj().T @ C
    return np.sqrt(max(np.linalg.eigvalsh(M)[0], 0))   # inf of sqrt(sum of squares) <= inf of the sum
print("Lemma onescale: inf over f with spectrum in [R,4R] of (|f-U_X f|^2+|f-U_Y f|^2)^(1/2), theta=1/(70R); paper needs sum >= 1/140 =", 1/140)
for R in (1, 2, 4, 8, 16, 32, 64):
    th = 1/(70*R); fr = np.array([n for n in range(-4*R, 4*R+1) if abs(n) >= R])
    print(R, low(np.array([[1, th], [0, 1]]), np.array([[1, 0], [th, 1]]), fr, 32*R+256))
print("window gap D(f) for u=e^{sX}, v=e^{sY} on blocks R<=|n|<=4R (no assumption on R versus s)")
for s in (0.2, 0.1, 0.05, 0.02):
    out = []
    for R in (4, 16, 64, 128, 256):
        fr = np.array([n for n in range(-4*R, 4*R+1) if abs(n) >= R])
        out.append((R, round(low(np.array([[1, s], [0, 1]]), np.array([[1, 0], [s, 1]]), fr, 16*R+512), 4)))
    print("s=", s, out)
