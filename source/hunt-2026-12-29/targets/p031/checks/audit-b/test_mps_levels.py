#!/usr/bin/env python3
"""Floating point check of the test function in 4.3 on T^2 with l(a,b) = a (levels with several elements), and of the lacunary example in Section 3(d) of the report."""
import numpy as np, math
rng = np.random.default_rng(1)
def run(Lam, G=128):
    Lam = [tuple(x) for x in Lam]; lev = {}
    for g in Lam: lev.setdefault(g[0], []).append(g)
    s = max(map(len, lev.values())); vals = sorted(lev, reverse=True)
    blocks = []; cur = []; j = 0
    for v in vals:
        cur += lev[v]
        if len(cur) >= 4**j*s: blocks.append(cur); assert len(cur) < 2*4**j*s; cur = []; j += 1
    J = len(blocks); t = 2*np.pi*np.arange(G)/G; X, Y = np.meshgrid(t, t, indexing='ij')
    f = [sum(np.exp(1j*(a*X+b*Y)) for a, b in S)/(2*4**i*s) for i, S in enumerate(blocks)]
    h = []
    for fj in f:
        c = np.fft.fft2(np.abs(fj))/G**2; a = np.fft.fftfreq(G, 1/G)
        w = np.where(a > 0, 2.0, np.where(a == 0, 1.0, 0.0)); w[G//2] = 0
        h.append(np.fft.ifft2(c*w[:, None])*G**2)
    F = sum(f[i]*np.exp(-0.25*sum(h[i+1:], np.zeros((G, G)))) for i in range(J))
    c = np.fft.fft2(F)/G**2
    r = min(c[a % G, b % G].real/(4.0**(-i)/(4*s)) for i, S in enumerate(blocks) for a, b in S)
    neg = np.abs(c[G//2+1:, :]).max()
    print(f"  |Lambda|={len(Lam)}, s={s}, J={J}: sup|F|={np.abs(F).max():.3f} (<= 4.53), min Re F^/(4^-j/(4s)) = {r:.3f} (>= 1), max coefficient on l<0: {neg:.1e}")
run([(a, b) for a in range(21) for b in range(4)])
run([(a, int(b)) for a in range(30) for b in rng.choice(40, size=rng.integers(1, 4), replace=False)-20])
# Section 3(d) of the report: Lemma 8 with a_j = 2^k decreasing, general coefficients: f^(2^k) = c_k, sup|f| <= exp(sum c_k^2/2)
K = 11; ck = rng.normal(size=K); ck /= np.linalg.norm(ck); N = 1 << 14; t = 2*np.pi*np.arange(N)/N
f = np.zeros(N, complex); g = np.ones(N, complex)
for k in reversed(range(K)):
    chi = np.exp(1j*2**k*t); f, g = f+ck[k]*chi*g, g-ck[k]*np.conj(chi)*f
c = np.fft.fft(f)/N
print("  lacunary: max|f^(2^k)-c_k| = %.1e, sup|f| = %.4f <= sqrt(e) = %.4f, max negative coefficient %.1e" % (max(abs(c[2**k]-ck[k]) for k in range(K)), np.abs(f).max(), math.sqrt(math.e), np.abs(c[N//2:]).max()))
