"""Break attempts for Lemma 4.1 (light waves) with explicit special systems.

Model: L1 = rows (1,0),(0,1),(1,1); L = sigma L1, B = L L^T, index i=1, C_i=1, D_0=1.
z_c is the solution of L^T z = c, z_1+2 gamma.z = -|c|^2, so g(z_c)=gamma+L c and w(z_c)=0 (exactly on the surface).
F = sum a_c e(z_c.x), sum |a_c|^2 = 1; int is replaced by the mean over a huge box (Monte Carlo, uniform x), E = 1.
For every dyadic r_+ in [s/8, 1] we compute
   beta'(r_+) = largest label mass of a slab |D.g-b| <= r_+,  |D-e_j|_inf <= 0.1  (sampled D),
   LHS(r_+)   = sum_R e^{-(R/r_+)^2} mean( Sigma_R^{q-2} |M_R*u|^2 ),   u=|F|^2, R in s 2^k,
with j=2, M^ = sum of the two Gaussians exp(-|zeta-+e_j|^2/(2 w^2)), w=.15 (value at zeta=0: 4e-10, numerically supported near +-e_j), and
Sigma_R = the average of u with the kernel |Gaussian| of the same width.  So |M_R*u| <= 2 Sigma_R exactly, and Sigma_R <= C W_R*u: this is a
harder test than the lemma, but the kernel of Sigma_R does dominate |M_R| (a bump M with polynomial tails would not be allowed here).
Lemma 4.1 claims LHS <= C beta'^{(q-1)/2} (its proof gives C beta'^{q-1} log^2(2/beta')), uniformly.
Printed: the largest quotients over r_+, and LHS and beta' where the second quotient is attained.
"""
import numpy as np
from multiprocessing import Pool
sigma = .5
L1 = np.array([[1., 0.], [0., 1.], [1., 1.]]); Lm = sigma * L1
gam = np.array([.03, .02, -.05])
j = 1


def zpoints(c):
    A = np.vstack([Lm.T, np.eye(3)[0] + 2 * gam])
    return np.linalg.solve(A, np.column_stack([c, -np.sum(c ** 2, 1)]).T).T


def lattice(N, h=1.):
    n = np.arange(N) - (N - 1) / 2
    X, Y = np.meshgrid(n, n, indexing='ij')
    return np.column_stack([X.ravel(), Y.ravel()]) * h


def test(arg):
    name, c, a, q, seed = arg
    rng = np.random.default_rng(seed); nx = 5000
    a = a / np.linalg.norm(a); mass = np.abs(a) ** 2
    z = zpoints(c); g = gam + c @ Lm.T
    zeta = z[:, None] - z[None]; n = np.sqrt((zeta ** 2).sum(-1))
    s = n[n > 0].min(); diam = n.max()
    Rs = s * 2. ** np.arange(0, int(np.ceil(np.log2(diam / s))) + 1)
    x = rng.uniform(0, 1e4 / s ** 2, size=(nx, 3))
    ph = np.exp(2j * np.pi * np.mod(z @ x.T, 1.0)) * a[:, None]
    w = .15; ej = np.eye(3)[j]
    ang = np.abs(zeta @ ej) / np.where(n == 0, 1, n)
    active = int(((ang > 1 - .35 ** 2 / 2) & (n > 0)).sum())
    T = []
    for R in Rs:
        M = sum(np.exp(-((zeta / R - e * ej) ** 2).sum(-1) / (2 * w * w)) for e in (1, -1))
        MR = np.einsum('ix,ix->x', ph.conj(), M @ ph).real
        SR = np.einsum('ix,ix->x', ph.conj(), np.exp(-(n / R) ** 2 / (2 * w * w)) @ ph).real
        assert (np.abs(MR) <= 2.001 * SR + 1e-9).all()
        SR = np.maximum(SR, 1e-12)
        T.append(np.mean(SR ** (q - 2) * MR ** 2))
    T = np.array(T); best = (0, 0, 0, 0); b2 = 0
    for k in range(-3, 40):
        rp = s * 2. ** k
        if rp > 1: break
        beta = 0
        for th in np.linspace(-.1, .1, 5):
            for th2 in np.linspace(-.1, .1, 5):
                p = g @ np.array([th, 1, th2]); o = np.argsort(p); ps = p[o]; cm = np.concatenate([[0], np.cumsum(mass[o])])
                hi = np.searchsorted(ps, ps + 2 * rp, side='right'); beta = max(beta, (cm[hi] - cm[np.arange(len(ps))]).max())
        beta = min(beta, 1.)
        L = float((np.exp(-(Rs / rp) ** 2) * T).sum())
        b2 = max(b2, L / beta ** ((q - 1) / 2))
        v = L / (beta ** (q - 1) * np.log(2 / beta) ** 2)
        if v > best[0]: best = (v, L, beta, rp / s)
    return (f'q={q} {name:42s} caps={len(c):5d} scales={len(Rs):3d} active pairs={active:8d}  max LHS/b^((q-1)/2)={b2:.4f}  '
            f'max LHS/(b^(q-1)log^2)={best[0]:.4f} (LHS={best[1]:.4f}, beta={best[2]:.4f}, r_+/s={best[3]:.3g})')


def cases(q):
    rng = np.random.default_rng(int(100 * q)); out = []
    add = lambda name, c, a: out.append((name, np.asarray(c, float), np.asarray(a), q, len(out)))
    for N in (8, 16, 32):
        c = lattice(N) * (.4 / N); add(f'lattice {N}x{N}, constant', c, np.ones(len(c)))
        add(f'lattice {N}x{N}, random signs', c, rng.choice([-1., 1.], len(c)))
        z = zpoints(c); xs = rng.uniform(0, 1e5, size=(6, 3)); add(f'lattice {N}x{N}, 6 bushes', c, np.exp(-2j * np.pi * (z @ xs.T)).sum(1))
        add(f'perturbed lattice {N}x{N}, constant', c + rng.uniform(-.2, .2, c.shape) * (.4 / N), np.ones(len(c)))
    for N in (32, 128, 512, 1500):
        t = (np.arange(N) / N - .5) * .4
        add(f'line along e_j, {N}', np.column_stack([0 * t, t]), np.ones(N))
        add(f'parabola around e_j, {N}', np.column_stack([t * t / .4, t]), np.ones(N))
    for N1, N2 in ((4, 64), (4, 256), (16, 96)):
        X, Y = np.meshgrid(np.arange(N1) - N1 / 2, np.arange(N2) - N2 / 2, indexing='ij')
        add(f'thin lattice {N1}x{N2} (long side along e_j)', np.column_stack([X.ravel(), Y.ravel()]) * .4 / N2, np.ones(N1 * N2))
    for m in (3, 4, 5):
        P = np.zeros((1, 2))
        for k in range(m):
            P = np.concatenate([P + np.array([u, v]) * 4. ** -k for u in (0, .75) for v in (0, .75)])
        add(f'Cantor set, {m} generations', (P - .5) * .4, np.ones(len(P)))
    base = lattice(3) * 1e-5
    for m in (1, 4, 16, 48):              # m light clusters, each with satellites at J dyadic scales (mass 1/J per scale)
        for J in (4, 8):
            C, A = [], []
            for l in range(m):
                o = np.array([0, (l + .5) / m - .5]) * .4
                C.append(base + o); A.append(np.full(9, np.sqrt(.5 / 9)))
                for k in range(J):
                    d = 4e-5 * 2. ** (k + 1); C.append(np.array([[0, d], [d / 3, d]]) + o); A.append(np.full(2, np.sqrt(.25 / J)))
            add(f'{m} clusters with satellites at {J} scales', np.concatenate(C), np.concatenate(A))
    return out


if __name__ == '__main__':
    with Pool(4) as p:
        for q in (1.25, 1.6, 1.9):
            for r in p.imap(test, cases(q)): print(r, flush=True)
