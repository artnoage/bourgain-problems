"""A = {1,...,n}: Rudin-Shapiro polynomial p, probability measure nu = (1 + Re(w p)/||p||) dx, |w| = 1.
Checks: nu >= 0, max |nu^(k)| (k != 0), |int p dnu| / ||p||; and mu = conj(p) dx/||p||_1.
Also F(s)/d for intervals and the lower bound s - (2s)^(1/2)."""
import numpy as np, math
for m in (4, 6, 8, 10):
    n = 2 ** m
    P = np.array([1.0]); Q = np.array([1.0])
    for _ in range(m):
        P, Q = np.concatenate([P, Q]), np.concatenate([P, -Q])
    N = 64 * n
    c = np.zeros(N); c[1:n + 1] = P
    p = np.fft.ifft(c) * N
    sup = np.abs(p).max()
    nu = 1 + p.real / sup
    h = np.fft.fft(nu) / N
    big = np.abs(h[1:]).max()
    val = abs((p * nu).mean()) / sup
    l1 = np.abs(p).mean()
    val2 = (np.abs(p) ** 2).mean() / l1 / sup
    rng = np.random.default_rng(1)
    g = rng.normal(size=(200, n)) + 1j * rng.normal(size=(200, n))
    cc = np.zeros((200, 8 * n), complex); cc[:, 1:n + 1] = g
    d = np.abs(np.fft.ifft(cc, axis=1) * 8 * n).max(1).mean() ** 2 / n
    x = 2 * np.pi * np.arange(N) / N
    c1 = np.zeros(N); c1[1:n + 1] = 1
    X = (np.fft.ifft(c1) * N).real * d / n
    F = lambda s: math.log(np.exp(s * X - s * d).mean()) + s * d
    print("n=%5d min nu %.3f  max|nu^| %.4f  |int p dnu|/||p|| = %.3f   conj(p)dx/||p||_1: %.3f   d = %.2f (2 log n = %.2f)   F(s)/d for s = .25, .5, 1, 3, 6: %s   s-(2s)^.5: %s"
          % (n, nu.min(), big, val, val2, d, 2 * math.log(n), " ".join("%.3f" % (F(s) / d) for s in (.25, .5, 1, 3, 6)), " ".join("%.3f" % (s - math.sqrt(2 * s)) for s in (.25, .5, 1, 3, 6))))
