"""Direct quadrature of int_{S_m} |h_{A,m}(<z,zeta>)| d sigma_m for the FULL kernel (degree 4Am), compared with the exact formula
(A+1)^{-m} sum d_k^2/N_k of the text; law of w=<z,zeta>: (m-1)/pi (1-|w|^2)^{m-2} dA for m>=2, uniform on the circle for m=1.
Also the truncated kernel (degree < 4A), for comparison."""
import numpy as np, math
def L1(coef, m):
    K = len(coef); na = 4 * K
    if m == 1:
        sp = np.zeros(na, complex); sp[:K] = coef
        return np.abs(np.fft.ifft(sp) * na).mean()
    xg, wg = np.polynomial.legendre.leggauss(300)
    # composite Gauss on s=|w|^2 in [0,1], refined near 1
    edges = [0] + [1 - 2.0 ** (-j) for j in range(1, 16)] + [1]
    tot = 0
    for a, b in zip(edges, edges[1:]):
        s = (b - a) * (xg[::6] * 0 + 0) if False else None
        x, w = np.polynomial.legendre.leggauss(24)
        s = a + (b - a) * (x + 1) / 2; ws = w / 2 * (b - a)
        for si, wi in zip(s, ws):
            sp = np.zeros(na, complex); sp[:K] = coef * np.sqrt(si) ** np.arange(K)
            tot += wi * (m - 1) * (1 - si) ** (m - 2) * np.abs(np.fft.ifft(sp) * na).mean()
    return tot
for m in (1, 2, 3):
    for A in (0, 1, 4, 16, 64, 128):
        b = np.ones(2 * A + 1); p = np.array([1.0]); d = np.array([1.0])
        for _ in range(2 * m): p = np.convolve(p, b)
        for _ in range(m): d = np.convolve(d, b)
        p /= (A + 1.0) ** m
        exact = sum(x * x / math.comb(k + m - 1, m - 1) for k, x in enumerate(d)) / (A + 1.0) ** m
        print(f"m={m} A={A:4d}: quadrature {L1(p, m):.6f}  formula {exact:.6f}  bound (2m)^m={(2*m)**m}   truncated at 4A: {L1(p[:max(1,4*A)], m):.4f}")
