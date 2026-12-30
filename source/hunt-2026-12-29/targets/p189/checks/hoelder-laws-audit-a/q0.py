"""Numerical value of q_0 = || M pi(J) M || (= ||Q_e Q_e'||) from [E, Lemma 1(a)] by a truncated Fourier matrix,
and comparison with E||A_n(e)||^{-1} <= q_0^{floor(n/2)}.  Numerical evidence only (truncation gives lower values of q_0)."""
import numpy as np
from laws import sample_cantor

def rep(g, N, G):
    """matrix of pi(g) f(theta)=f(g^{-1} theta)|g^{-1}u|^{-1} on span{e^{2ik theta}, |k|<=N} (functions on P^1)."""
    th = np.arange(G) * np.pi / G
    gi = np.linalg.inv(g)
    x = gi[0, 0] * np.cos(th) + gi[0, 1] * np.sin(th)
    y = gi[1, 0] * np.cos(th) + gi[1, 1] * np.sin(th)
    r = np.hypot(x, y)
    ph = np.arctan2(y, x)
    ks = np.arange(-N, N + 1)
    F = np.exp(2j * np.outer(ph, ks)) / r[:, None]
    C = np.fft.fft(F, axis=0) / G
    return C[ks % G, :]

def Rot(a):
    return np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])

J = np.array([[0., -1.], [1., 0.]])
def U(t):
    return np.array([[1., t], [0., 1.]])

def T(t):
    return np.array([[t, -1.], [1., 0.]])

assert np.allclose(U(0.7) @ J, T(0.7))

def nodes(name):
    if name == "gauss":
        x, w = np.polynomial.hermite_e.hermegauss(80)
        return x, w / w.sum()
    if name == "cauchy":       # quantiles
        m = 4000
        u = (np.arange(m) + .5) / m
        return np.tan(np.pi * (u - .5)), np.full(m, 1 / m)
    if name == "cantor":       # level 9 discretisation, scale 3
        L = 9
        x = np.zeros(1)
        f = 2 / 3
        for _ in range(L):
            x = np.concatenate([x, x + f]); f /= 3
        return 3 * (x + 3.0 ** -L / 2), np.full(len(x), 1 / len(x))

for name in ("gauss", "cantor", "cauchy"):
    x, w = nodes(name)
    for N in ((20, 40, 80) if name != "cauchy" else (20, 40)):
        G = 4096 if name != "cauchy" else 4096
        def Q(e):
            S = 0
            for xi, wi in zip(x, w):
                S = S + wi * rep(T(e - xi), N, G)
            return S
        Q0 = Q(0.0)
        # products are formed in the truncated space, hence approximations
        q = np.linalg.norm(Q0 @ Q0, 2)
        extra = ""
        if N == 40:
            Q1, Q2 = Q(1.3), Q(-0.4)
            extra = " ||Q_1.3 Q_-0.4||=%.5f ||Q_0 Q_1.3||=%.5f ||Q_0||=%.5f" % (np.linalg.norm(Q1 @ Q2, 2), np.linalg.norm(Q0 @ Q1, 2), np.linalg.norm(Q0, 2))
        print(name, "N=%d" % N, "||Q_0 Q_0|| = %.5f" % q, extra, flush=True)
