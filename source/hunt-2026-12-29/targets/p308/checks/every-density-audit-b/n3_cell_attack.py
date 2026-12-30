"""Attack on Theorem 6.3 with random, structured and optimised exteriors (own code, see cell.py).
For every sample v of the cell: X and the row tau (t = tau^T r).  ratio(Theta) = max_r  sum m(X)|t|^2 / sum |t|^2, r chosen on a training set and
evaluated on an independent test set.  m(X) = E_s|mu_s(X)| for a set F with gaps on all scales around c0 (relative size 1/(n+2))."""
import numpy as np, sys, time
from multiprocessing import Pool
import scipy.linalg as sla
from cell import Cell
import os
os.environ['OMP_NUM_THREADS'] = '1'

def gaps(seed=1, Nmax=60):
    r = np.random.default_rng(seed); g = []
    for n in range(1, Nmax + 1):
        for side in (-1, 1):
            rel = 1.0 / (n + 2); lo, hi = 2.0 ** (-n), 2.0 ** (-n + 1); w = rel * (hi - lo)
            a = lo + r.random() * (hi - lo - w)
            g.append((a, a + w) if side > 0 else (-a - w, -a))
    g.sort()
    return np.array([-1.0] + [x[1] for x in g]), np.array([x[0] for x in g] + [1.0])
GA, GB = gaps()
def h(z):
    s = np.zeros(z.shape, complex)
    for a, b in zip(GA, GB): s += np.log((b - z) / (a - z))
    w = np.exp(s / 2); return np.pi * (w - 1) / (w + 1)

def m_of_X(X, eps, slope, rng, ns=40):
    s0 = eps ** 1.5; sig = eps ** 2
    s = rng.uniform(-s0, s0, ns)
    hi = h(s * slope + 1j * sig); N = hi.imag / np.pi
    ok = N > 0.2; s = s[ok]; hi = hi[ok]; N = N[ok]
    XX = X[:, None] * np.ones(len(s))[None, :]
    mu = (XX + 1j) / (XX - 1j) * (h(slope * s[None, :] + sig * XX) - hi[None, :]) / (2j * np.pi * N[None, :])
    return np.abs(mu).mean(1)

def batch(c, rng, M):
    H = np.zeros((M, c.nz, c.nz)); be = np.zeros((M, c.nz)); x = np.zeros(M)
    for i in range(M): H[i], be[i], x[i] = c.sample(rng)
    return H, be, x

def tau_X(H, be, x, S):
    n = S.shape[0]; I = np.eye(n)
    K = (S - I) / 2j; P = I + 1j * K
    Mt = np.swapaxes(H @ P - K, -1, -2)
    y = np.linalg.solve(Mt, (be @ P)[..., None])[..., 0]       # y = G beta
    X = x + np.einsum('ij,ij->i', be, y)
    g = -1 / (X + 1j)
    tau = g[:, None] * (1j * be + y - 1j * np.einsum('ijk,ik->ij', H, y))
    return tau, X

def ratio(S, train, test, eps, slope, seed=0):
    rng = np.random.default_rng(seed)
    out = []
    res = []
    for (H, be, x) in (train, test):
        tau, X = tau_X(H, be, x, S)
        m = m_of_X(X, eps, slope, rng)
        res.append((tau, X, m))
    tau, X, m = res[0]
    scale = np.mean(np.abs(tau) ** 2)
    M0 = (tau.conj().T @ tau) / len(tau); M1 = (tau.conj().T * m) @ tau / len(tau)
    n = M0.shape[0]
    M0r = M0 + 1e-9 * np.trace(M0).real / n * np.eye(n)
    lam, V = sla.eigh(M1, M0r)
    r = V[:, -1]
    tau2, X2, m2 = res[1]
    t2 = np.abs(tau2 @ r) ** 2
    big = np.abs(X2) > eps ** (-0.5)
    return lam[-1], np.sum(m2 * t2) / np.sum(t2), np.sum(t2 * big) / np.sum(t2), np.median(np.abs(X2))

def rand_sym_unitary(n, rng):
    Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); Q, R = np.linalg.qr(Z); Q = Q * (np.diag(R) / abs(np.diag(R)))
    return Q @ Q.T

def cayley(Th):   # S = 1 + 2iK, K = (1-i Th)^{-1} Th for real symmetric or dissipative Th
    n = Th.shape[0]; K = np.linalg.solve(np.eye(n) - 1j * Th, Th); return np.eye(n) + 2j * K

def corner_closed(c, rng, big=1e6, small=0.0):
    """Theta huge on span(delta_{x_i}+delta_{x_{i+1}}) of the corner (1,1), 0 elsewhere (+ random moderate part on the rest)"""
    L, k = c.L, c.k
    f = [c.iz[(L - i, L - k + i)] for i in range(k + 1)]
    Th = np.zeros((c.nz, c.nz))
    for i in range(k):
        q = np.zeros(c.nz); q[f[i]] = 1; q[f[i + 1]] = 1
        Th += big * np.outer(q, q)
    rest = [i for i in range(c.nz) if i not in f]
    R = rng.normal(size=(len(rest), len(rest))); R = (R + R.T) / np.sqrt(len(rest))
    Th[np.ix_(rest, rest)] += R
    return Th

def job(args):
    L, nu, a, u, k, seed, mode, M, iters = args
    rng = np.random.default_rng(seed + 1000 * L)
    c = Cell(L=L, k=k, nu=nu, a=a, u=u)
    slope = c.c0 - c.E
    train = batch(c, rng, M); test = batch(c, rng, M)
    n = c.nz
    # For real Theta Im X = 0 exactly, and round-off gives Im X either sign; for Im X < 0 h would be evaluated in the lower half plane (|mu| ~ 1; see
    # n3d_first_run_explained.py; this spoiled the first run n3_out_08.txt). So the exterior always absorbs a little:
    # S_ext = U diag(sqrt(1-eta)) U^T, eta_i between 1e-6 and 1
    def damp(U):
        eta = 10.0 ** (-6 * rng.random(n)); return (U * np.sqrt(1 - eta)) @ U.T
    if mode in ('coe', 'opt'):
        Z0 = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); S = damp(np.linalg.qr(Z0)[0])
    elif mode == 'zero': S = np.eye(n) * np.sqrt(1 - 1e-5) + 0j
    elif mode == 'abs': S = np.zeros((n, n), complex)
    elif mode in ('corner', 'optcorner'):
        S = cayley(corner_closed(c, rng) + 1j * np.diag(10.0 ** (-5 * rng.random(n))))
    best = ratio(S, train, test, c.eps, slope)
    if mode.startswith('opt'):
        step = 0.3
        for it in range(iters):
            R = rng.normal(size=(n, n)) + 0j; R = (R + R.T) / np.sqrt(2 * n)
            if rng.random() < 0.5:         # low rank move
                v = rng.normal(size=n) * (rng.random(n) < 0.15); v /= max(np.linalg.norm(v), 1e-9); R = np.outer(v, v) * 3 + 0j
            U = sla.expm(0.5j * step * R); S2 = U @ S @ U.T
            if rng.random() < 0.2:
                W1, sv, _ = np.linalg.svd(S); 
                S2 = S2 * (1 - 1e-6 * rng.random())
            r2 = ratio(S2, train, test, c.eps, slope)
            if r2[1] > best[1]: best, S = r2, S2; step = min(step * 1.3, 2.0)
            else: step = max(step * 0.93, 0.01)
    return (L, nu, mode, seed, c.eps, c.nrm, best)

if __name__ == '__main__':
    # search a design with |v0-E|<=5 and moderate inverse norm
    nu = float(sys.argv[1]) if len(sys.argv) > 1 else 0.8
    k = 3
    cand = []
    for a in np.linspace(-3.3, 3.7, 36):
        for u in (-0.5, -0.2, 0.0, 0.2, 0.5):
            try:
                c = Cell(L=8, k=k, nu=nu, a=a, u=u)
            except Exception: continue
            dev = max(abs(np.r_[c.v0o, c.v0z] - c.E))
            if dev < 4.6 and abs(c.c0 - c.E) > 0.4 and dev < 1e3: cand.append((c.nrm, a, u, dev, c.c0 - c.E))
    cand.sort()
    print('designs (norm, a, u, max|v0-E|, c0-E):', [tuple(np.round(x, 3)) for x in cand[:3]], len(cand)); sys.stdout.flush()
    _, a, u, _, _ = cand[0]
    jobs = []; Ls = tuple(int(x) for x in sys.argv[2].split(',')); MM = int(sys.argv[3]); IT = int(sys.argv[4])
    for L in Ls:
        for mode in ('zero', 'abs', 'coe', 'corner'):
            for seed in range(2 if mode in ('coe', 'corner') else 1): jobs.append((L, nu, a, u, k, seed, mode, MM, 0))
        for mode in ('opt', 'optcorner'):
            for seed in range(2): jobs.append((L, nu, a, u, k, seed, mode, MM, IT))
    t0 = time.time()
    with Pool(8) as P:
        for r in P.imap(job, jobs):
            L, nu, mode, seed, eps, nrm, b = r
            print('L=%2d eps=%.1e |A0^-1|=%.1f %-10s seed %d : max train %.3f  test ratio %.4f  share of |X|>eps^-1/2: %.4f  median|X| %.2f   (%.0fs)' % (L, eps, nrm, mode, seed, b[0], b[1], b[2], b[3], time.time() - t0)); sys.stdout.flush()
