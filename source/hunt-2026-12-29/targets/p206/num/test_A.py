"""Numerical tests of Theorem A (formula (2.1)) and of the measure identity dH = Im((conj f+conj g) dp).

f is a rough unimodular map on the set {p=0}; on the complement f and g are smooth and g-f makes several turns.
(2.1):  wind g - wind f = lim_{r->1} sum n r^{|n|} (|g^(n)|^2-|f^(n)|^2)   (no equality of moduli needed)
"""
import numpy as np

def coeffs(h):
    M = len(h)
    c = np.fft.fft(h) / M
    n = np.fft.fftfreq(M, 1.0 / M)
    return n, c

def wind(h):
    a = np.angle(np.roll(h, -1) / h)
    assert np.max(np.abs(a)) < 3.0, "not resolved: max jump %g" % np.max(np.abs(a))
    return np.sum(a) / (2 * np.pi)

def example(M, alpha, d_f, d_g_extra, cascade):
    x = np.arange(M) / M
    # rough phase, vanishing at 0 and 1/2, supported in [0,1/2]
    W = np.zeros(M)
    b = 3
    k = 1
    while b ** k < M / 40:
        W += b ** (-alpha * k) * np.cos(2 * np.pi * b ** k * x + 1.3 * k)
        k += 1
    bump = np.where(x < 0.5, np.sin(2 * np.pi * x) ** 2, 0.0)
    phi_f = 1.0 * W * bump
    # on [1/2,1] f winds d_f times, smooth
    t = np.clip((x - 0.5) / 0.5, 0, 1)
    s = t * t * (3 - 2 * t)
    phi_f = phi_f + 2 * np.pi * d_f * s
    # psi = arg g - arg f : zero on [0,1/2], then a net number of turns, plus a cascade of small excursions
    psi = 2 * np.pi * d_g_extra * s
    if cascade:
        # excursions 0 -> eps_j -> 0 on small intervals inside [0,1/2], summable variation; f is made smooth there
        for j in range(1, 9):
            c0 = 0.5 * (1 - 2.0 ** (-j)) + 0.01
            wdt = 0.03 * 2.0 ** (-j)
            y = (x - c0) / wdt
            m = (y > 0) & (y < 1)
            # freeze f linearly on that interval
            i0 = np.argmax(m); i1 = len(m) - np.argmax(m[::-1]) - 1
            phi_f[m] = np.interp(x[m], [x[i0], x[i1]], [phi_f[i0], phi_f[i1]])
            psi[m] = 2.0 ** (-j) * 3 * np.sin(np.pi * y[m]) ** 2
    f = np.exp(1j * phi_f)
    g = f * np.exp(1j * psi)
    return x, f, g, psi

for (alpha, df, dg, casc) in [(0.15, 0, 1, False), (0.15, 2, -3, True), (0.25, -1, 2, True), (0.1, 1, 1, True)]:
    M = 2 ** 21
    x, f, g, psi = example(M, alpha, df, dg, casc)
    p = g - f
    n, cf = coeffs(f)
    n, cg = coeffs(g)
    wf, wg = wind(f), wind(g)
    print("alpha=%.2f cascade=%s  wind f=%.6f wind g=%.6f  Var(p)=%.4f  Var(f)=%.1f" % (
        alpha, casc, wf, wg, np.sum(np.abs(np.roll(p, -1) - p)), np.sum(np.abs(np.roll(f, -1) - f))))
    for j in (6, 8, 10, 12, 14):
        r = 1 - 2.0 ** (-j)
        w = r ** np.abs(n)
        S = np.sum(n * w * (np.abs(cg) ** 2 - np.abs(cf) ** 2))
        Sf = np.sum(n * w * np.abs(cf) ** 2)
        print("   1-r=2^-%-2d  sum n r^|n| (|g^|^2-|f^|^2) = %.6f     for f alone: %.4f (wind f = %d)" % (j, S, Sf, round(wf)))
    # Stieltjes sum of Im conj(f+g) dp against increments of H = psi + sin psi
    H = psi + np.sin(psi)
    fg = f + g
    dp = np.roll(p, -1) - p
    mid = 0.5 * (np.roll(fg, -1) + fg)
    rhs = np.imag(np.conj(mid) * dp)
    dH = (np.roll(H, -1) - H)[:-1]
    # last interval wraps, psi jumps by 2 pi d there only through periodicity
    err = np.abs(np.cumsum(rhs[:-1]) - np.cumsum(dH))
    print("   sup_x |int_0^x Im conj(f+g)dp - (H(x)-H(0))| = %.2e,  total/(2pi) = %.8f" % (err.max(), np.sum(rhs) / (2 * np.pi)))
