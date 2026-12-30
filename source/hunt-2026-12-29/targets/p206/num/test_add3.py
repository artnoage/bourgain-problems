"""Algebraic identities behind the referee's additions, on random smooth (not unimodular) data. mpmath-free, spectral derivatives."""
import numpy as np
rng = np.random.default_rng(1)
M = 256; x = np.arange(M) / M; n = np.fft.fftfreq(M, 1 / M)
def smooth(k=6): 
    c = np.zeros(M, complex)
    for j in range(-k, k + 1): c[j] = (rng.normal() + 1j * rng.normal()) / (1 + abs(j))
    return np.fft.ifft(c) * M
der = lambda h: np.fft.ifft(2j * np.pi * n * np.fft.fft(h))
worst = [0, 0, 0]
for q in (1, 2, 3, 4, 5):
    for rep in range(5):
        a = int(rng.integers(0, q)); w0 = np.exp(2j * np.pi / q)
        mu = np.exp(2j * np.pi * rng.random(q)); eta = np.exp(2j * np.pi * rng.random())
        J = np.arange(q)
        # classes: h_j(x) = sum_b h_b(x) w0^{bj}
        fb = [smooth() for b in range(q)]; u, v = smooth(), smooth(); w = np.conj(v)
        fb[a] = u + v
        F = sum(np.outer(w0 ** (b * J), fb[b]) for b in range(q))
        gb = [mu[b] * (fb[b] if b != a else u + eta * v) for b in range(q)]
        G = sum(np.outer(w0 ** (b * J), gb[b]) for b in range(q))
        dd = lambda H: np.array([der(h) for h in H])
        lhs = np.imag(np.sum(np.conj(G) * dd(G) - np.conj(F) * dd(F), axis=0))
        c = np.conj(eta) - 1
        rhs = q * np.imag(c * (w * der(u) - u * der(w)))
        worst[0] = max(worst[0], np.abs(lhs - rhs).max() / np.abs(rhs).max())
        l2 = np.sum(np.abs(G) ** 2 - np.abs(F) ** 2, axis=0); r2 = 2 * q * np.real(c * u * w)
        worst[1] = max(worst[1], np.abs(l2 - r2).max() / np.abs(r2).max())
        # addition 2: G = X + P, X = UF, U circulant with eigenvalues mu:  Im<G,dG> - Im<F,dF> - d Im<P,X> = Im<2X+P,dP>
        X = sum(np.outer(w0 ** (b * J), mu[b] * fb[b]) for b in range(q)); P = np.array([smooth() for _ in J]); G2 = X + P
        ip = lambda A, B: np.sum(np.conj(A) * B, axis=0)
        l3 = np.imag(ip(G2, dd(G2)) - ip(F, dd(F))) - np.real(der(np.imag(ip(P, X)).astype(complex)))
        r3 = np.imag(ip(2 * X + P, dd(P)))
        worst[2] = max(worst[2], np.abs(l3 - r3).max() / np.abs(r3).max())
print("relative errors: one-class argument identity %.1e, one-class modulus identity %.1e, periodic identity %.1e" % tuple(worst))
