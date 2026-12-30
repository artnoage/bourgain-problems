"""Direct test of Theorem 6.3 with the true s-dependence (Lemma 6.2 is NOT used): for every sample (j, v) and every s in S(j) the numbers X_s, t_s, mu_s are computed
from the resolvent for the potential v0_x(s)+j_x on N and the root potential c0_s.  F is a comb (gaps of relative size g with period P, see n8_comb.py) around c0 and
around the four values v0_x, x in N, so the constraint s in S(j) is active.  L = 12, nu = 0.8: eps = 6.8e-5, sigma = 4.6e-9, s_0 = 5.6e-7, s_0/sigma = 120.
(A first run with L = 7, nu = 1.6, where the design violates |v0-E| < 4, gave the same picture: n9_out_nu16.txt.)
ratio = max_r E|mu||t|^2 / E|t|^2; r is chosen on a training set and the value is taken on an independent test set.
Double precision suffices: the cancellation in X_s is about 1e-15 |inverse| against sigma = 4.6e-9."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np, sys, time
import scipy.linalg as sla
from multiprocessing import Pool
from cell import Cell
from n8h import h_comb

L, k, nu, a, u = 12, 3, 0.8, -0.2, -0.4      # admissible design: max|v0-E| < 3.95 (q = 3)

class Full:
    def __init__(self):
        c = self.c = Cell(L=L, k=k, nu=nu, a=a, u=u)
        self.sites = c.Vo + c.Z; self.ix = {x: i for i, x in enumerate(self.sites)}
        n = self.n = len(self.sites); self.no = c.no; self.nz = c.nz
        A = np.zeros((n, n))
        A[:c.no, :c.no] = c.A0; A[c.no:, :c.no] = c.B; A[:c.no, c.no:] = c.B.T; A[c.no:, c.no:] = c.AZ
        self.A = A; self.v0 = np.r_[c.v0o, c.v0z]; self.w = np.r_[c.wo, c.wz]
        self.N = [self.ix[x] for x in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        self.psiN = np.array([c.psi(self.sites[i]) for i in self.N])
        self.E, self.c0, self.eps, self.sig, self.s0 = c.E, c.c0, c.eps, c.sig, c.s0

F_ = Full()

def in_comb(d, g, P):
    """is c+d in F, when c is in the middle of an interval of F and the gaps are (0,gP)+PZ in the coordinate d+P(1+g)/2"""
    return np.mod(d + P * (1 + g) / 2, P) >= g * P

def samples(Th, g, P, nv, ns, rng):
    f = F_; n, no = f.n, f.no
    base = (f.A - f.E * np.eye(n)).astype(complex); base[no:, no:] -= Th
    R = np.zeros((n, 4)); R[f.N, range(4)] = 1
    T = []; MU = []; W = []
    IT = np.eye(f.nz) - 1j * Th
    for _ in range(nv):
        j = f.w * rng.uniform(-1, 1, n)
        s = rng.uniform(-f.s0, f.s0, 3 * ns)
        dl = s[:, None] / ((1 + s[:, None]) * f.psiN[None, :]) + j[f.N][None, :]
        Ns = h_comb((s * (f.c0 - f.E) + 1j * f.sig) / P + (1 + g) / 2, g).imag / np.pi
        ok = in_comb(dl, g, P).all(1) & (Ns >= 0.25)
        s = s[ok][:ns]; Ns = Ns[ok][:ns]
        if len(s) == 0: continue
        M = base.copy(); M[range(n), range(n)] += f.v0 + j
        g0 = np.linalg.solve(M, R).T                                         # G_0(N, .)
        D = s[:, None] / ((1 + s[:, None]) * f.psiN[None, :])
        B = np.linalg.inv(np.eye(4)[None] + g0[:, f.N][None] * D[:, None, :])   # (1 + G_0 D_s)^{-1} on N
        pB = B.sum(1)                                                        # p^T (1+G_0 D_s)^{-1}
        pG = pB @ g0                                                         # p^T G_s, rows: s
        xi_c = (f.E - f.c0 + pG[:, f.N].sum(1)) - s * (f.c0 - f.E)           # xi_s - c0_s
        X = xi_c / f.sig; gs = -1 / (X + 1j)
        T.append((gs / f.eps)[:, None] * (pG[:, no:] @ IT))
        z1 = (s * (f.c0 - f.E) + xi_c) / P + (1 + g) / 2; z2 = (s * (f.c0 - f.E) + 1j * f.sig) / P + (1 + g) / 2
        pos = X.imag > 0
        z1 = np.where(pos, z1, 1j)
        mu = np.abs((X + 1j) / (X - 1j) * (h_comb(z1, g) - h_comb(z2, g)) / (2 * np.pi * Ns)) * pos
        MU.append(mu); W.append(np.full(len(s), 1.0 / len(s)))
    return np.concatenate(T), np.concatenate(MU), np.concatenate(W)

def ratio(Th, g, P, nv, ns, rng):
    T1, m1, w1 = samples(Th, g, P, nv, ns, rng); T2, m2, w2 = samples(Th, g, P, nv, ns, rng)
    sc = np.sqrt(np.sum(w1[:, None] * abs(T1) ** 2) / w1.sum()); T1 = T1 / sc; T2 = T2 / sc
    M0 = (T1.conj().T * w1) @ T1; M1 = (T1.conj().T * (w1 * m1)) @ T1
    lam, V = sla.eigh(M1, M0 + 1e-9 * np.trace(M0).real / len(M0) * np.eye(len(M0)))
    t2 = abs(T2 @ V[:, -1]) ** 2
    return np.sum(w2 * m2 * t2) / np.sum(w2 * t2), np.sum(w2 * m2) / np.sum(w2)

def rand_theta(rng, kind):
    nz = F_.nz
    if kind == 'mod': s1, s2 = 0.5, 0.3
    elif kind == 'wide': s1, s2 = 10 ** rng.uniform(-1, 3), 10 ** rng.uniform(-4, 1)
    elif kind == 'corner': s1, s2 = 1.0, 1e-3
    X = rng.normal(size=(nz, nz)); X = s1 * (X + X.T) / np.sqrt(2 * nz)
    if kind == 'wide': d = 10 ** rng.uniform(-1.5, 1.5, nz); X = X * np.sqrt(np.outer(d, d))
    rk = rng.integers(1, nz); Y = rng.normal(size=(nz, rk)) * np.sqrt(s2 / rk); Th = X + 1j * Y @ Y.T
    if kind == 'corner':
        fr = [F_.c.iz[(L - i, L - k + i)] for i in range(k + 1)]
        for i in range(k):
            q = np.zeros(nz); q[fr[i]] = 1; q[fr[i + 1]] = 1; Th = Th + 1e6 * np.outer(q, q)
    return Th

def job(arg):
    g, ps, kind, seed = arg
    rng = np.random.default_rng(1000 * seed + 17); P = ps * F_.sig
    if kind != 'search':
        Th = rand_theta(rng, kind); return arg, ratio(Th, g, P, 150, 40, rng)
    best = (-1, None)
    for it in range(40):
        Th = rand_theta(rng, 'wide') if best[1] is None or it % 3 == 0 else best[1] * 10 ** rng.uniform(-.4, .4) + 0.3 * rng.uniform() * rand_theta(rng, 'wide')
        v = ratio(Th, g, P, 60, 25, np.random.default_rng(3))[0]
        if v > best[0]: best = (v, Th)
    return arg, ratio(best[1], g, P, 200, 40, rng)

if __name__ == '__main__':
    print('eps=%.2e sigma=%.2e s0=%.2e s0/sigma=%.0f |V*|=%d |Z|=%d c0-E=%.3f, max|v0-E|=%.2f' % (F_.eps, F_.sig, F_.s0, F_.s0 / F_.sig, F_.n, F_.nz, F_.c0 - F_.E, abs(F_.v0 - F_.E).max()), flush=True)
    jobs = [(g, ps, kind, seed) for g in (0.25, 2. ** -4, 2. ** -6, 2. ** -8) for ps in (3, 12, 50) for kind in ('mod', 'wide', 'corner', 'search') for seed in ((0, 1) if kind != 'search' else (0,))]
    t0 = time.time(); res = {}
    with Pool(5) as pool:
        for arg, r in pool.imap_unordered(job, jobs): res[arg] = r
    for g in (0.25, 2. ** -4, 2. ** -6, 2. ** -8):
        for ps in (3, 12, 50):
            print('g=2^-%d P/sigma=%3d : ' % (round(-np.log2(g)), ps) + '  '.join('%s %.4f (mean|mu| %.4f)' % (kd, res[(g, ps, kd, sd)][0], res[(g, ps, kd, sd)][1]) for kd in ('mod', 'wide', 'corner', 'search') for sd in ((0, 1) if kd != 'search' else (0,))), flush=True)
    print('time %.0fs' % (time.time() - t0))
