"""(B2) in the normal form (4.1): g^(n)=f^(n) (n>=N), g^(n)=(-1)^n f^(n) (n<=-N), |f|=|g|=1.
Non-trivial solutions are found by Gauss-Newton (minimum-norm steps) in the phases; all identities of Section 4 are then checked.
"""
import numpy as np

def wind(h):
    a = np.angle(np.roll(h, -1) / h)
    assert np.max(np.abs(a)) < 3.0
    return int(round(np.sum(a) / (2 * np.pi)))

def solve(M, N, phi_f, phi_g, pat_pos, pat_neg, it=60, verbose=False):
    n = np.fft.fftfreq(M, 1.0 / M).astype(int)
    pos = np.where((n >= N) & (n < M // 2))[0]
    neg = np.where((n <= -N) & (n > -M // 2))[0]
    W = np.exp(-2j * np.pi * np.outer(n, np.arange(M)) / M) / M
    lp = np.array([pat_pos(k) for k in n[pos]])
    ln = np.array([pat_neg(k) for k in n[neg]])
    for i in range(it):
        f, g = np.exp(1j * phi_f), np.exp(1j * phi_g)
        cf, cg = W @ f, W @ g
        R = np.concatenate([cg[pos] - lp * cf[pos], cg[neg] - ln * cf[neg]])
        err = np.linalg.norm(R)
        if verbose:
            print(i, err)
        if err < 1e-14:
            break
        Jf = W * (1j * f)[None, :]
        Jg = W * (1j * g)[None, :]
        J = np.concatenate([np.hstack([-lp[:, None] * Jf[pos], Jg[pos]]), np.hstack([-ln[:, None] * Jf[neg], Jg[neg]])])
        A = np.vstack([J.real, J.imag])
        b = -np.concatenate([R.real, R.imag])
        d = np.linalg.lstsq(A, b, rcond=1e-10)[0]
        s = min(1.0, 0.5 / max(1e-9, np.max(np.abs(d))))
        phi_f = phi_f + s * d[:M]
        phi_g = phi_g + s * d[M:]
    return phi_f, phi_g, err

def smooth_phase(rng, M, amp, deg, wnd):
    x = np.arange(M) / M
    p = 2 * np.pi * wnd * x + rng.uniform(0, 2 * np.pi)
    for k in range(1, deg + 1):
        p = p + amp * (rng.normal() * np.cos(2 * np.pi * k * x) + rng.normal() * np.sin(2 * np.pi * k * x)) / k
    return p

if __name__ == "__main__":
    rng = np.random.default_rng(5)
    M = 256
    x = np.arange(M) / M
    found = 0
    for trial in range(60):
        N = int(rng.integers(2, 5))
        wf, wg = int(rng.integers(-1, 2)), int(rng.integers(-1, 2))
        pf = smooth_phase(rng, M, rng.uniform(0.2, 1.2), 4, wf)
        pg = smooth_phase(rng, M, rng.uniform(0.2, 1.2), 4, wg)
        pf, pg, err = solve(M, N, pf, pg, lambda k: 1.0, lambda k: (-1.0) ** k)
        if err > 1e-12:
            continue
        f, g = np.exp(1j * pf), np.exp(1j * pg)
        n = np.fft.fftfreq(M, 1.0 / M)
        cf, cg = np.fft.fft(f) / M, np.fft.fft(g) / M
        if max(abs(cf[M // 2 - 6: M // 2 + 6]).max(), abs(cg[M // 2 - 6: M // 2 + 6]).max()) > 1e-9:
            continue
        sh = lambda h: np.roll(h, -M // 2)
        f0, f1 = (f + sh(f)) / 2, (f - sh(f)) / 2
        g0, g1 = (g + sh(g)) / 2, (g - sh(g)) / 2
        P = g0 - f0
        u, v = (f1 + g1) / 2, (f1 - g1) / 2
        w = np.conj(v)
        rho = (4 * u ** 2 - P ** 2) * (4 * w ** 2 - np.conj(P) ** 2)
        cr = np.fft.fft(rho) / M
        cu, cw, cP = (np.fft.fft(h) / M for h in (u, w, P))
        nontriv = min(np.max(np.abs(P)), np.max(np.abs(rho)), np.max(np.abs(cu[n > 0])), np.max(np.abs(cw[n > 0])))
        if nontriv < 1e-2:
            continue
        en = np.sum(np.abs(cf[np.abs(n) >= N]) ** 2)
        mid = np.abs(n) < N
        rhs = np.sum(n[mid] * (np.abs(cg[mid]) ** 2 - np.abs(cf[mid]) ** 2))
        found += 1
        print("N=%d wind f=%d g=%d  diff=%d  finite sum (1.1)=% .10f | |Im rho|=%.1e, spec rho beyond 4N: %.1e, max|rho|=%.3f, max|P|=%.3f | u^,w^ (n<=-N): %.1e %.1e, P^ (|n|>=N): %.1e | energy |n|>=N: %.3f" % (
            N, wind(f), wind(g), wind(g) - wind(f), rhs, np.max(np.abs(rho.imag)), np.max(np.abs(cr[np.abs(n) >= 4 * N])), np.max(np.abs(rho)),
            np.max(np.abs(P)), np.max(np.abs(cu[(n <= -N)])), np.max(np.abs(cw[(n <= -N)])), np.max(np.abs(cP[np.abs(n) >= N])), en))
        # (4.5): compare both sides using spectral derivatives
        D = lambda h: np.fft.ifft(2j * np.pi * n * np.fft.fft(h))
        gs, fs = sh(g), sh(f)
        lhs = np.imag(np.conj(g) * D(g) + np.conj(gs) * D(gs) - np.conj(f) * D(f) - np.conj(fs) * D(fs))
        rh = 2 * D(np.imag(np.conj(P) * f0)).real + 4 * np.imag(np.conj(f0) * D(P)) + 2 * np.imag(np.conj(P) * D(P)) - 4 * np.imag(w * D(u) - u * D(w))
        if found <= 3:
            print("     identity (4.5): max difference %.1e ; (4.2): %.1e" % (np.max(np.abs(lhs - rh)), max(np.max(np.abs(2 * u - P - (f - gs))), np.max(np.abs(2 * v + P - (gs - fs))))))
        if found >= 12:
            break
    print("found", found)
