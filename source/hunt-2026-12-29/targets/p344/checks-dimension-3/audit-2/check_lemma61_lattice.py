"""Numerical stress test of Lemma 6.1 (referee).

P_t( prod |G_i|^{2a'} )(x) <= C prod ( P_t |hat G_i|^2 (x) )^{a'},   a' = 1/2 - 2^{-12}.

G_i = sum_m a_m e(z_m.x), z_m on the curved quadric  z_i/C_i + 2 gamma.z + z^T B z + c = 0 (or within w_0 of it).
The sum over all words of the enriched function is a geometric series:
   P_t|hat G|^2(x) = sum_{m,m'} a_m conj(a_m') e((z_m-z_m').x) exp(-4 pi^2 t |z_m-z_m'|^2) / (1 - <a(z_m),a(z_m')>),
with a(z) = (g(z)/mu, w(z)/w_0), so the right side is computed exactly.
The left side is computed by Monte Carlo with importance sampling (mixture of the Gaussian p_t and Gaussians
around the points where the three families of tubes are in phase); the estimator is unbiased.

Critical example: z_m = Delta * (N x N lattice) in the plane orthogonal to e_i, all in phase at x = 0, t ~ Delta^{-2}:
both sides are ~ N^{6a'}; so the ratio must stay bounded in N.
"""
import numpy as np

rng = np.random.default_rng(12345)
a1 = 0.5 - 2.0**-12


def make_family(i, N, Delta, B, gamma, C, mode, w0, rng, tilt=True):
    """N^2 frequencies on the quadric of index i"""
    others = [j for j in range(3) if j != i]
    k = np.arange(N) - (N - 1) / 2
    A, Bq = np.meshgrid(k, k, indexing='ij')
    z = np.zeros((N * N, 3))
    z[:, others[0]] = Delta * A.ravel()
    z[:, others[1]] = Delta * Bq.ravel()
    if mode == 'random':
        z[:, others] += rng.uniform(-0.3, 0.3, size=(N * N, 2)) * Delta
    # solve z_i/C + 2 gamma.z + z^T B z = w  by fixed point iteration
    w = rng.uniform(-1, 1, size=N * N) * w0 / 8 if mode == 'random' else np.zeros(N * N)
    for _ in range(60):
        quad = np.einsum('mi,ij,mj->m', z, B, z)
        z[:, i] = -C * (2 * z @ gamma + quad - w)
    return z


def enriched_heat(z, a, x, t, B, gamma, C, i, mu, w0):
    g = z @ B + gamma
    quad = np.einsum('mi,ij,mj->m', z, B, z)
    w = z[:, i] / C + 2 * z @ gamma + quad
    A = np.concatenate([g / mu, (w / w0)[:, None]], axis=1)
    n2 = (A**2).sum(1).max()
    assert n2 < 0.5, n2
    d = z[:, None, :] - z[None, :, :]
    ph = np.exp(2j * np.pi * (d @ x))
    ker = np.exp(-4 * np.pi**2 * t * (d**2).sum(-1)) / (1 - A @ A.T)
    return float(np.real(np.einsum('m,n,mn->', a, a.conj(), ph * ker)))


def lhs_mc(zs, as_, x, t, n, rng, centers, width):
    """unbiased estimator of P_t(prod|G_i|^{2a'})(x) with mixture importance sampling"""
    sig = np.sqrt(2 * t)
    nc = len(centers)
    which = rng.integers(0, 2, size=n)
    y = x + sig * rng.standard_normal((n, 3))
    idx = rng.integers(0, nc, size=n)
    yc = centers[idx] + width * rng.standard_normal((n, 3))
    y = np.where(which[:, None] == 0, y, yc)
    dens0 = np.exp(-((y - x)**2).sum(1) / (2 * sig**2)) / (2 * np.pi * sig**2)**1.5
    densc = np.zeros(n)
    for c in centers:
        densc += np.exp(-((y - c)**2).sum(1) / (2 * width**2))
    densc /= nc * (2 * np.pi * width**2)**1.5
    q = 0.5 * dens0 + 0.5 * densc
    prod = np.ones(n)
    for z, a in zip(zs, as_):
        val = np.zeros(n, complex)
        for s in range(0, n, 20000):
            val[s:s + 20000] = np.exp(2j * np.pi * (y[s:s + 20000] @ z.T)) @ a
        prod *= np.abs(val)**(2 * a1)
    f = prod * dens0 / q
    return f.mean(), f.std() / np.sqrt(n)


def run():
    print("mu, N, kind, t*Delta^2, lhs, +-, rhs, ratio")
    for mu in (0.05,):
        kappa = mu / 16
        # B = L L^T, rank 2, norm <= kappa
        L1 = np.array([[1.0, 0.2], [0.3, 0.8], [-0.4, 1.0]])
        B = L1 @ L1.T
        B *= kappa / np.linalg.norm(B, 2) * 0.9
        worst = 0
        for N in (2, 4, 8, 12, 16):
            for kind in ('lattice', 'random', 'signs', 'gauss'):
                # total diameter of the spectrum <= kappa_z; the scale of z is irrelevant except through g = Bz+gamma,
                # so take |z| ~ 1 (g varies by |B||z|)
                Delta = 0.5 / N
                zs, as_, pars = [], [], []
                for i in range(3):
                    gamma = rng.uniform(-1, 1, 3)
                    gamma *= 0.5 * kappa / np.linalg.norm(gamma)
                    C = [1.0, 0.3, 1.0][i]
                    for tt in (1.0,):
                        w0 = Delta          # w0^2 t <= C with t ~ Delta^{-2}
                    z = make_family(i, N, Delta, B, gamma, C, 'random' if kind == 'random' else 'lattice', w0, rng)
                    if kind == 'signs':
                        a = rng.choice([-1.0, 1.0], size=N * N).astype(complex)
                    elif kind == 'gauss':
                        a = rng.standard_normal(N * N) + 1j * rng.standard_normal(N * N)
                    else:
                        a = np.ones(N * N, complex)
                    zs.append(z); as_.append(a); pars.append((gamma, C, w0))
                for tD in (0.02, 0.1, 0.5, 2.0):
                    t = tD / Delta**2
                    for x in (np.zeros(3), np.array([0.3, -0.2, 0.4]) / Delta):
                        # in-phase points: lattice (1/Delta) Z^3 (approximately, tilt is small)
                        R = int(np.ceil(3 * np.sqrt(2 * tD))) + 1
                        gr = np.arange(-R, R + 1) / Delta
                        X = np.stack(np.meshgrid(gr, gr, gr, indexing='ij'), -1).reshape(-1, 3)
                        X = X[((X - x)**2).sum(1) < (4.5**2) * 2 * t]
                        if len(X) == 0:
                            X = np.zeros((1, 3))
                        l, e = lhs_mc(zs, as_, x, t, 60000, rng, X, 0.6 / (N * Delta))
                        r = 1.0
                        for i in range(3):
                            gamma, C, w0 = pars[i]
                            r *= enriched_heat(zs[i], as_[i], x, t, B, gamma, C, i, mu, w0)**a1
                        ratio = l / r
                        worst = max(worst, ratio)
                        print(f"{mu:5.3f} {N:3d} {kind:8s} {tD:5.2f} {l:12.4g} {e:9.2g} {r:12.4g} {ratio:8.4f}")
        print("largest ratio:", worst)


run()
