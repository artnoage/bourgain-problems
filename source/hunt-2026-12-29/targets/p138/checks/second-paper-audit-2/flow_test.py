"""Direct integration of the truncated equation i u_t = -u_xx + Pi_N(f(|u|^2)u), f(y)=y+y^2 (RK4 in the interaction picture).
Prints sup_t (E(t)-E(0)), max_n sup_t |I_n(t)-I_n(0)|/a_n and sup_t sum_n |I_n(t)-I_n(0)|/a_n for one sequence gamma_n and growing N."""
import numpy as np, sys
lam0 = float(sys.argv[1]); th = float(sys.argv[2]); T = float(sys.argv[3]); seeds = int(sys.argv[4]); Ns = [int(x) for x in sys.argv[5].split(',')]
for seed in range(seeds):
    rng = np.random.default_rng(100 + seed)
    Nm = 256
    gam = (rng.standard_normal(2 * Nm + 1) + 1j * rng.standard_normal(2 * Nm + 1)) / np.sqrt(2)
    for N in Ns:
        L = 1
        while L < 6 * N + 2: L *= 2            # |u|^4 u is dealiased for L > 6N
        n = np.fft.fftfreq(L, 1 / L).round().astype(int)
        mask = np.abs(n) <= N
        lam = lam0 + np.where(n != 0, np.abs(n) ** th, 0.0); a = np.exp(-2 * lam)
        v = np.zeros(L, complex); v[mask] = np.sqrt(a[mask]) * gam[n[mask] + Nm]
        dt = min(0.35 / N ** 2, 0.01); steps = int(T / dt)
        w = np.where(mask, n.astype(float) ** 2, 0.0)
        def nl(z):
            x = np.fft.ifft(z) * L; r = np.abs(x) ** 2
            return -1j * np.where(mask, np.fft.fft((r + r * r) * x) / L, 0)
        eh = np.exp(-1j * w * dt / 2); ef = eh * eh
        I0 = np.abs(v) ** 2; E0 = np.sum(I0[mask] / a[mask]); M0 = I0.sum()
        supE = 0.0; infE = 0.0; mx = np.zeros(mask.sum()); sm = 0.0
        for s in range(steps):
            k1 = nl(v); va = eh * (v + dt / 2 * k1); k2 = nl(va); vb = eh * v + dt / 2 * k2; k3 = nl(vb); vc = ef * v + dt * eh * k3; k4 = nl(vc)
            v = ef * v + dt / 6 * (ef * k1 + 2 * eh * (k2 + k3) + k4)
            if s % 20 == 0:
                d = (np.abs(v[mask]) ** 2 - I0[mask]) / a[mask]
                e = d.sum(); supE = max(supE, e); infE = min(infE, e); np.maximum(mx, np.abs(d), out=mx); sm = max(sm, np.abs(d).sum())
        print(f'seed {seed} lam0={lam0} theta={th} N={N:4d} T={T}: E(0)={E0:8.3f}  sup(E-E0)={supE:.5f} inf={infE:.5f}  max_n sup|dI_n|/a_n={mx.max():.5f}  sup sum_n|dI_n|/a_n={sm:.4f}  mass error {abs((np.abs(v)**2).sum()-M0)/M0:.1e}', flush=True)
