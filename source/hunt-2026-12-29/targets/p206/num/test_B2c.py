"""(B2) examples with different winding numbers: start near f = e(kx), g = e(lx), k != l, |k|,|l| < N."""
import numpy as np
from test_B2 import solve, smooth_phase, wind
from test_B2b_ref import refine
rng = np.random.default_rng(3)
found = 0
for trial in range(120):
    if found >= 6: break
    M = 128; N = int(rng.integers(2, 4))
    ks = list(range(-N + 1, N))
    wf, wg = rng.choice(ks, 2, replace=False)
    a = rng.uniform(0.15, 0.6)
    pf = smooth_phase(rng, M, a, 3, wf); pg = smooth_phase(rng, M, a, 3, wg)
    even = lambda k: 1.0
    odd = lambda k: (-1.0) ** k
    pf, pg, err = solve(M, N, pf, pg, even, odd, it=40)
    if err > 1e-9: continue
    try:
        for M2 in (256, 512):
            wf2, wg2 = wind(np.exp(1j * pf)), wind(np.exp(1j * pg))
            pf, pg = refine(pf, wf2, M2), refine(pg, wg2, M2)
            pf, pg, err = solve(M2, N, pf, pg, even, odd, it=8)
            if err > 1e-9: raise AssertionError
    except AssertionError:
        continue
    M = 512; n = np.fft.fftfreq(M, 1.0 / M)
    f, g = np.exp(1j * pf), np.exp(1j * pg)
    cf, cg = np.fft.fft(f) / M, np.fft.fft(g) / M
    tail = max(np.abs(cf[200:312]).max(), np.abs(cg[200:312]).max())
    if tail > 1e-8 or wind(f) == wind(g): continue
    sh = lambda h: np.roll(h, -M // 2)
    f0, f1, g0, g1 = (f + sh(f)) / 2, (f - sh(f)) / 2, (g + sh(g)) / 2, (g - sh(g)) / 2
    P, u, v = g0 - f0, (f1 + g1) / 2, (f1 - g1) / 2
    w = np.conj(v); rho = (4 * u ** 2 - P ** 2) * (4 * w ** 2 - np.conj(P) ** 2)
    cu, cw, cr = np.fft.fft(u) / M, np.fft.fft(w) / M, np.fft.fft(rho) / M
    if min(np.abs(P).max(), np.abs(rho).max(), np.abs(cu[n >= N]).max(), np.abs(cw[n >= N]).max()) < 1e-3: continue
    found += 1
    mid = np.abs(n) < N
    rhs = np.sum(n[mid] * (np.abs(cg[mid]) ** 2 - np.abs(cf[mid]) ** 2))
    print("N=%d wind f=%+d g=%+d  finite sum=% .9f  |Im rho|=%.0e spec(rho)>=4N: %.0e  max|rho|=%.2f max|P|=%.2f  max|u^|,|w^| (n>=N): %.3f %.3f tail %.0e" % (
        N, wind(f), wind(g), rhs, np.abs(rho.imag).max(), np.abs(cr[np.abs(n) >= 4 * N]).max(), np.abs(rho).max(), np.abs(P).max(),
        np.abs(cu[n >= N]).max(), np.abs(cw[n >= N]).max(), tail), flush=True)
print("found", found)
