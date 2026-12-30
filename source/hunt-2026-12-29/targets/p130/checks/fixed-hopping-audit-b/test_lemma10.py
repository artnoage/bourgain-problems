"""Monte Carlo test of Lemma 8 (with cut-offs) and of Lemma 10 in a small box.
All small quantities are kept relative (h, xi, l.lambda+... are stored as small numbers, never added to numbers of order one).
WARNING: the column "sup_l P" (part (3)) is inflated by Monte Carlo noise for A <= 1e-18 (a window contains only a few samples);
use the resolved-density estimate in test_lemma10_small.py and test_two_sites.py instead."""
import numpy as np, itertools
rng = np.random.default_rng(5)
kap = 1 / 32; ns = 11 / 8

def eig(V):
    n = len(V); T = np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    E, U = np.linalg.eigh(np.diag(V) + T)
    o = np.argsort(np.argmax(np.abs(U), 0) + 1e-6 * np.arange(n), kind="stable")
    return E[o], U[:, o]

# ---------- Lemma 8 with cut-offs, real eigenvectors, N = 30, artificial small C0 so that the cut-offs are visible
print("Lemma 8 with cut-offs")
for W, C0 in ((6., 1.0), (10., 1.0), (6., 0.5), (3., 2.0)):
    N = 30; n = 2 * N + 1; x = np.arange(-N, N + 1); a = 1e-3 * np.maximum(1, abs(x)) ** -2.0
    rho = C0 * np.log(1 / a); V = rng.uniform(0, W, n); E, U = eig(V); S = (U ** 2).T; b = rng.uniform(1, 2, n)
    d = np.abs(x[:, None] - x[None, :]); R1 = d <= np.minimum(rho[:, None], rho[None, :]); R10 = d <= 10 * np.minimum(rho[:, None], rho[None, :])
    G = np.einsum('x,jx->j', b, S ** 2); B = 2 * np.einsum('x,ix,jx->ij', b, S, S); B[np.diag_indices(n)] /= 2
    Sl = S * R1; Bl = B * R1
    D = Bl + np.diag(G) - 2 * np.einsum('x,ix,jx->ij', b, Sl, Sl)
    h = rng.normal(size=n); xi = rng.uniform(size=n); g = h + 2 * b * (Sl.T @ xi); v = -G * xi
    err = np.abs(Sl @ h + Bl @ xi - (Sl @ g + v + D @ xi)).max()
    # bound of the proof: |Delta_ij| <= 2 b_* sum over x with |i-x|+|j-x| > min(rho_i,rho_j)/2 of S_ix S_jx
    dist = d[:, None, :] + d[None, :, :]; mask = dist > 0.5 * np.minimum(rho[:, None], rho[None, :])[:, :, None]
    bound = 2 * 2 * np.einsum('ix,jx,ijx->ij', S, S, mask.astype(float))
    print(f"  W={W} C0={C0}: identity error {err:.1e}, Delta outside R_10: {np.abs(D[~R10]).max() if (~R10).any() else 0:.1e}, |Delta|<=bound: {bool((np.abs(D) <= bound + 1e-15).all())}, max|Delta|={np.abs(D).max():.2e}")

# ---------- Lemma 10
print("Lemma 10: N=4, a_x = A w^-4")
N = 4; n = 2 * N + 1; x = np.arange(-N, N + 1); W = 6.; b = rng.uniform(1, 2, n)
V0 = rng.uniform(0, W, n); lam, U = eig(V0); S = (U ** 2).T
G = np.einsum('x,jx->j', b, S ** 2); B = 2 * np.einsum('x,ix,jx->ij', b, S, S); B[np.diag_indices(n)] /= 2
for A in (1e-10, 1e-14, 1e-18, 1e-24):
    a = A * np.maximum(1., abs(x)) ** -4; tau = a ** (ns - 2 * kap); nu = a ** (ns - 3 * kap); ww = a ** (1 + kap)
    m = 200000
    off = rng.uniform(0, 1, n)                        # position of V0 inside the box Q_x
    h = (rng.uniform(0, 1, (m, n)) - off) * ww; al0 = 0.3
    r2 = rng.uniform(al0, 1, (m, n)) * a; q = np.sqrt(r2) * np.exp(2j * np.pi * rng.uniform(size=(m, n)))
    u = q @ U; xi = np.abs(u) ** 2
    p1 = np.mean((xi < a ** (1 + kap)).any(1))
    # (2): extremes over the v-box (linearised; relative size of the box tau/xi is tiny)
    v = -G * xi; low = np.floor(v / (2 * tau)) * 2 * tau; dlo = (low - v) / (-G); dhi = (low + 2 * tau - v) / (-G)
    dmin = np.minimum(dlo, dhi); dmax = np.maximum(dlo, dhi)
    hmin = h - 2 * b * (dmax @ S); hmax = h - 2 * b * (dmin @ S)
    ok_h = (hmin >= -off * ww) & (hmax <= (1 - off) * ww)
    der = np.real(np.conj(q)[:, :, None] * U[None] * (u / np.sqrt(xi))[:, None, :]) / np.sqrt(xi)[:, None, :]    # d|q_x|^2/d xi_j
    up = np.maximum(der * dmin[:, None, :], der * dmax[:, None, :]).sum(2); lo = np.minimum(der * dmin[:, None, :], der * dmax[:, None, :]).sum(2)
    ok_q = (r2 + up <= a) & (r2 + lo >= al0 * a)
    p2 = np.mean(~(ok_h.all(1) & ok_q.all(1)))
    b2 = 8 * (a ** 0.25).sum()
    # (3): l.omega^B = l.lambda + l.(S h + B xi); l.lambda is replaced by the worst value (centre of the law of -l.(Sh+B xi))
    w3 = 0; rat = 0
    for _ in range(60):
        l = np.zeros(n, int)
        for _ in range(rng.integers(1, 7)): l[rng.integers(0, n)] += rng.choice([-1, 1])
        if not l.any(): continue
        f = (h @ S.T + xi @ B) @ l; nul = nu[l != 0].max(); j = np.argmax(np.abs(l))
        f0 = np.sort(f); w = 2 * nul
        k = np.searchsorted(f0, f0 + 2 * w) - np.arange(m); p = k.max() / m
        w3 = max(w3, p); rat = max(rat, p / (16 * nul / a[j] ** (1 + 2 * kap)))
    # volume of U^+
    vol = np.prod((ww + 2 * a ** (1 + 1.5 * kap)) / ww) * np.prod(((1 - al0) * a + 2 * a ** (1 + kap)) / ((1 - al0) * a))
    print(f"  A={A:.0e}: P(not (1))={p1:.4f} [sum a^kappa={np.sum(a**kap):.3f}]  P(not (2))={p2:.5f} [8 sum a^(1/4)={b2:.4f}]  sup_l P(|l.om|<2nu)={w3:.2e}, max ratio to 16 nu/t_j: {rat:.3f};  Vol(U+)/Vol(U)={vol:.2f} (<= exp(8 sum a^(k/2)) = {np.exp(8*np.sum(a**(kap/2))):.2e})")
