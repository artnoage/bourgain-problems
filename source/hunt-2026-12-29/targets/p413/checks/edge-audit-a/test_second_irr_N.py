import re, numpy as np
src = open('test_second_irr.py').read().split("N, W, t = 600, 3, 0.2137")[0]
exec(src)
W, t = 3, 0.2137
mod = make(v1, f1, golden, 60., 0.4); lam = mod.lam
for N in (300, 600, 1200, 2400):
    eH, eG = spectra(mod, t, N, W)
    row = []
    for s in (1.3 + 0.1j, 1.3 + 0.05j):
        E = lam * mod.f(0) + s / lam
        T = (np.sum(1 / (E - eH)) - np.sum(1 / (E - eG))) / (N * lam)
        h = 1e-3
        dL = (Lfun(orbit(mod, s + h, t, N)) - Lfun(orbit(mod, s - h, t, N))) / (2 * h)
        row.append("s=%.2f%+.2fi: Im(T-dL)=%.5f, N*Im(T-dL)=%.2f" % (s.real, s.imag, (T - dL).imag, N * (T - dL).imag))
    print("N=%d" % N, " | ".join(row))
