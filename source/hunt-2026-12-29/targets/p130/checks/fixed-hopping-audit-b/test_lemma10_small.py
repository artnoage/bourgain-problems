"""Lemma 10 at very small A: exponents of the failure probabilities of (1) and (2), volume factor of U^+, and the two-site example.
All quantities are used relative to a_x, so the smallness of A is no numerical problem."""
import numpy as np
rng = np.random.default_rng(8)
kap = 1 / 32; ns = 11 / 8; N = 4; n = 2 * N + 1; x = np.arange(-N, N + 1); b = rng.uniform(1, 2, n)
T0 = np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
V0 = rng.uniform(0, 6, n); lam, U = np.linalg.eigh(np.diag(V0) + T0)
U = U[:, np.argsort(np.argmax(np.abs(U), 0), kind="stable")]; S = (U ** 2).T; G = np.einsum('x,jx->j', b, S ** 2)
m = 400000; prev = None
print("A        P(not 1)   sum a^kappa  ratio | P(not 2)   sum a^(9/32) ratio  8 sum a^(1/4) | Vol(U+)/Vol(U)")
for e in (16, 20, 24, 28, 40, 60, 80, 120, 160):
    A = 10.0 ** -e; a = A * np.maximum(1., abs(x)) ** -4; tau = a ** (ns - 2 * kap); ww = a ** (1 + kap); al0 = .3
    r2 = rng.uniform(al0, 1, (m, n)); q = np.sqrt(r2 * a) * np.exp(2j * np.pi * rng.uniform(size=(m, n))); u = q @ U; xi = abs(u) ** 2
    bad1 = (xi < a ** (1 + kap)).any(1); p1 = bad1.mean()
    # (2), linearised in the box (relative box size tau/xi <= a^(8/32)); conditional expectation over the uniform variables V_x and |q_x|^2:
    # probability of failure = sum_x (reach of h_x)/w_x + (reach of |q_x|^2)/((1-al0)a_x)
    d = 2 * tau / np.abs(G); hr = 2 * b * (S.T @ d) / ww
    ok = ~bad1; der = np.abs(np.real(np.conj(q[ok][:20000])[:, :, None] * U[None] * (u[ok][:20000] / np.sqrt(xi[ok][:20000]))[:, None, :]) / np.sqrt(xi[ok][:20000])[:, None, :])
    qr = (der * d).sum(2) / ((1 - al0) * a)
    p2 = np.minimum(1, hr.sum() + qr.sum(1)).mean()
    vol = np.exp(np.log1p(2 * a ** (kap / 2)).sum() + np.log1p(2 * a ** kap / (1 - al0)).sum())
    print(f"1e-{e:<4d}  {p1:.3e}  {np.sum(a**kap):.3e}   {p1/np.sum(a**kap):.2f}  | {p2:.2e}  {np.sum(a**(9/32)):.2e}   {p2/np.sum(a**(9/32)):.1f}   {8*np.sum(a**.25):.2e}     | {vol:.3e}")
# (3): noise-free estimate.  P(|l.omega^B|<2nu) <= 4 nu sup(density of f), f = l.(S h + B xi) on the set (1), for every value of l.lambda.
# Claim of the text: <= 16 nu(l)/t_j, which follows from R = t_j * sup density/4 <= 1.  Density resolved with bins of width std/50 and std/100.
print("(3): largest R over 200 random l, |l| <= 6 (bins std/50, std/100)")
for e in (8, 16, 24, 40, 80):
    A = 10.0 ** -e; a = A * np.maximum(1., abs(x)) ** -4; ww = a ** (1 + kap)
    B = 2 * np.einsum('x,ix,jx->ij', b, S, S); B[np.diag_indices(n)] /= 2
    h = (rng.uniform(0, 1, (m, n)) - rng.uniform(0, 1, n)) * ww; q = np.sqrt(rng.uniform(.3, 1, (m, n)) * a) * np.exp(2j * np.pi * rng.uniform(size=(m, n)))
    xi = abs(q @ U) ** 2; g = (xi >= a ** (1 + kap)).all(1); om = (h @ S.T + xi @ B)[g] / A; best = [0, 0]
    for _ in range(200):
        l = np.zeros(n, int)
        for _ in range(rng.integers(1, 7)): l[rng.integers(0, n)] += rng.choice([-1, 1])
        if not l.any(): continue
        f = om @ l; j = np.argmax(abs(l)); sd = f.std()
        for i, k in enumerate((50, 100)):
            H = np.bincount(((f - f.min()) / (sd / k)).astype(int)); best[i] = max(best[i], H.max() / m / (sd / k) / A * a[j] ** (1 + 2 * kap) / 4)
    print(f"  A=1e-{e:<3d} P((1))={g.mean():.3f}  max R = {best[0]:.4f} {best[1]:.4f}")
