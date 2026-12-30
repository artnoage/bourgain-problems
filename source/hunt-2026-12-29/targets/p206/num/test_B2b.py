"""More (B2) examples: coarse solve at M=128, then refinement at 256 and 512 (spectral interpolation of the phases)."""
import numpy as np
from test_B2 import solve, smooth_phase, wind

def refine(p, wnd, M2):
    M = len(p); x = np.arange(M) / M
    c = np.fft.fft(p - 2 * np.pi * wnd * x) / M
    c2 = np.zeros(M2, complex); h = M // 2
    c2[:h] = c[:h]; c2[-h + 1:] = c[-h + 1:]
    return (np.fft.ifft(c2) * M2).real + 2 * np.pi * wnd * np.arange(M2) / M2

rng = np.random.default_rng(11)
found = 0; tried = 0
for trial in range(200):
    if found >= 10: break
    M = 128; N = int(rng.integers(2, 5)); tried += 1
    wf, wg = int(rng.integers(-1, 3)), int(rng.integers(-1, 3))
    pf = smooth_phase(rng, M, rng.uniform(0.1, 0.8), 3, wf); pg = smooth_phase(rng, M, rng.uniform(0.1, 0.8), 3, wg)
    even = lambda k: 1.0
    odd = lambda k: (-1.0) ** k
    pf, pg, err = solve(M, N, pf, pg, even, odd, it=40)
    if err > 1e-9: continue
    ok = True
    for M2 in (256, 512):
        try:
            wf2, wg2 = wind(np.exp(1j * pf)), wind(np.exp(1j * pg))
        except AssertionError:
            ok = False; break
        pf, pg = refine(pf, wf2, M2), refine(pg, wg2, M2)
        pf, pg, err = solve(M2, N, pf, pg, even, odd, it=8)
        if err > 1e-9: ok = False; break
    if not ok: continue
    M = 512; n = np.fft.fftfreq(M, 1.0 / M)
    f, g = np.exp(1j * pf), np.exp(1j * pg)
    cf, cg = np.fft.fft(f) / M, np.fft.fft(g) / M
    tail = max(np.abs(cf[200:312]).max(), np.abs(cg[200:312]).max())
    if tail > 1e-8: continue
    sh = lambda h: np.roll(h, -M // 2)
    f0, f1, g0, g1 = (f + sh(f)) / 2, (f - sh(f)) / 2, (g + sh(g)) / 2, (g - sh(g)) / 2
    P, u, v = g0 - f0, (f1 + g1) / 2, (f1 - g1) / 2
    w = np.conj(v)
    rho = (4 * u ** 2 - P ** 2) * (4 * w ** 2 - np.conj(P) ** 2)
    cu, cw, cr = np.fft.fft(u) / M, np.fft.fft(w) / M, np.fft.fft(rho) / M
    if min(np.abs(P).max(), np.abs(rho).max(), np.abs(cu[n >= N]).max(), np.abs(cw[n >= N]).max()) < 1e-3: continue
    found += 1
    mid = np.abs(n) < N
    rhs = np.sum(n[mid] * (np.abs(cg[mid]) ** 2 - np.abs(cf[mid]) ** 2))
    s = np.imag(rho).__abs__().max()
    # does rho or P vanish somewhere on T?  (exceptional set Z)
    print("N=%d wind f=%+d g=%+d  finite sum=% .9f  |Im rho|=%.0e spec(rho)>=4N: %.0e  max|rho|=%.2f min|rho|=%.3f max|P|=%.2f  max|u^|,|w^| (n>=N): %.3f %.3f tail %.0e" % (
        N, wind(f), wind(g), rhs, s, np.abs(cr[np.abs(n) >= 4 * N]).max(), np.abs(rho).max(), np.abs(rho).min(), np.abs(P).max(),
        np.abs(cu[n >= N]).max(), np.abs(cw[n >= N]).max(), tail), flush=True)
print("tried", tried, "found", found)
