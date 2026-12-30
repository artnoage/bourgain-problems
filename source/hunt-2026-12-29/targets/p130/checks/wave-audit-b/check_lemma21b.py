"""Lemma 2.1 with harder data: V_1 a step function (only L^infty), K = 1.05, corners of the cube; larger N and basis. sup over v is replaced by a maximum over
samples (a LOWER bound of the sup)."""
import numpy as np
src = open('check_lemma21.py').read().split("for tau, K in [")[0]; exec(src)
rng = np.random.default_rng(5)
def step_matrix(A, tau_share, freq):
    nx = 8*A; x = (np.arange(nx)+.5)*np.pi/nx; f = np.sign(np.sin(freq*x+0.7))*tau_share
    phi = np.sqrt(2/np.pi)*np.sin(np.outer(x, np.arange(1, A+1)))
    return (phi*f[:, None]).T@phi*np.pi/nx
for tau, K, freq, A, N, J in ((1/150, 1.05, 3, 160, 40, 60), (1/150, 1.05, 11, 160, 40, 60), (1/8, 1.05, 3, 160, 40, 60), (1/150, 1.05, 3, 260, 80, 110)):
    _, dW, kappa = build(A, N, tau, K); W1 = step_matrix(A, 0.5*tau, freq)
    sup0 = np.zeros((A, A)); supd = np.zeros((N, J, J)); supl = np.zeros((N, A)); mx = 0; T = 60 if A < 200 else 16
    for t in range(T):
        v = (np.sign(rng.uniform(-1, 1, N)) if t % 2 else rng.uniform(-1, 1, N))*kappa
        if t == 0: v = kappa.copy()
        if t == 2: v = -kappa
        lam2, U = spectral(W1, dW, v); dU, dlam = derivs(lam2, U, dW, N)
        sup0 = np.maximum(sup0, abs(U)); supd = np.maximum(supd, abs(dU[:, :J, :J])); E = dlam.copy(); E[np.arange(N), np.arange(N)] -= 1; supl = np.maximum(supl, abs(E))
        mx = max(mx, (abs(np.sqrt(lam2[:J])-np.arange(1, J+1))*np.arange(1, J+1)).max())
    a = np.arange(1, J+1); dist = abs(a[:, None]-a[None, :]).astype(float); dist2 = abs(a[:, None]**2-a[None, :]**2).astype(float); off = dist > 0
    n1 = sup0[:J, :J]+supd.sum(0)
    print(f"tau={tau:.5f} K={K} step freq {freq} A={A} N={N} samples={T}: max j|lam_j-j|={mx:.4f} (<=tau, claim 0.1); (a) sum={supl[:, :N].sum(0).max():.5f} (claim 0.0625 for tau<=1/150);"
          f" max|a^2-j^2||U_aj|={(dist2*sup0[:J, :J])[off].max():.4f} (<=2tau={2*tau:.4f}); max|a-j| ||U_aj||_1={(dist*n1)[off].max():.3f}; max||U_jj||_1={np.diag(n1).max():.4f}")
