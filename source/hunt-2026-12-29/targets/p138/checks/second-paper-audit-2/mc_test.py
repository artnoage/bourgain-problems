"""Monte Carlo for (1.4) and Theorem 2(b), truncated equation, f(y)=y+y^2 (evidence only, moderate lambda_0, far below lambda_*).
For S samples u of rho_N: distribution of sup_{|t|<=T}(E(Phi_t u)-E(u)) and of max_n sup_t |I_n(t)-I_n(0)|/a_n, forward in time."""
import numpy as np
def run(lam0, th, N, T, S, seed=5):
    rng = np.random.default_rng(seed); L = 1
    while L < 6 * N + 2: L *= 2
    n = np.fft.fftfreq(L, 1 / L).round().astype(int); mask = np.abs(n) <= N
    lam = lam0 + np.where(n != 0, np.abs(n).astype(float) ** th, 0.0); a = np.exp(-2 * lam)
    v = np.zeros((S, L), complex); m = mask.sum()
    v[:, mask] = np.sqrt(a[mask]) * (rng.standard_normal((S, m)) + 1j * rng.standard_normal((S, m))) / np.sqrt(2)
    dt = min(0.35 / N ** 2, 0.01); steps = int(T / dt); w = np.where(mask, n.astype(float) ** 2, 0.0)
    def nl(z):
        x = np.fft.ifft(z, axis=1) * L; r = np.abs(x) ** 2
        return -1j * np.where(mask, np.fft.fft((r + r * r) * x, axis=1) / L, 0)
    eh = np.exp(-1j * w * dt / 2); ef = eh * eh
    I0 = np.abs(v) ** 2; M0 = I0.sum(1); sup = np.zeros(S); mx = np.zeros(S)
    for s in range(steps):
        k1 = nl(v); k2 = nl(eh * (v + dt / 2 * k1)); k3 = nl(eh * v + dt / 2 * k2); k4 = nl(ef * v + dt * eh * k3)
        v = ef * v + dt / 6 * (ef * k1 + 2 * eh * (k2 + k3) + k4)
        if s % 10 == 0:
            d = (np.abs(v[:, mask]) ** 2 - I0[:, mask]) / a[mask]
            sup = np.maximum(sup, d.sum(1)); mx = np.maximum(mx, np.abs(d).max(1))
    err = np.max(np.abs((np.abs(v) ** 2).sum(1) - M0) / M0)
    q = lambda x: '  '.join(f'{z:.4f}' for z in np.quantile(x, [0.5, 0.75, 0.9, 1.0]))
    print(f'lam0={lam0} theta={th} N={N:3d} T={T}: P(sup(E-E0)<=1)={np.mean(sup <= 1):.3f}  quantiles 50/75/90/100% of sup(E-E0): {q(sup)}   scaled by e^(2 lam0): {np.quantile(sup, 0.5) * np.exp(2 * lam0):.2f}   of max_n: {q(mx)}  mass error {err:.0e}', flush=True)
for th in (0.45, 0.01):
    for N in (4, 8, 16):
        for lam0 in (1.0, 2.0, 3.0):
            run(lam0, th, N, 30.0 if N > 8 else 60.0, 200)
