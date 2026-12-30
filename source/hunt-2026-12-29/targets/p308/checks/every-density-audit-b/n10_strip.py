"""The mechanism of Section 8 in a real strip: several cells with soft ports (strength sigma) in [0,N] x Z_W, hard ports on the two end slices, data phi = ramp j/N.
The soft ports are closed one after the other in random order with the cut-off Cauchy law q_s of 6.4 (Phi from (6.1) for a comb F with gaps of relative size g, period P).
This tests the interface of Sections 1, 6 and 8: (2.1) |S_jo|^2 = 4|t_j|^2, the law (s, v) of 6.4 in every tile, X, mu from (1.8), Lemma 1.1 with these data, (8.4), (8.5).
Printed:  theta_k = E[|mu_o| M_o] / E[M_o]  for o uniform in A_k,  the largest value over cells and sources j of E[|mu_o||S_jo|^2] / E|S_jo|^2 (on half of the samples chosen,
on the other half evaluated),  the mean energies e_k,  and  max_k of  (e_{k-1}/e_k - 1) / (4 theta_k / k)  (Lemma 1.1 + the count of 8.6 say: <= 1, up to sampling errors).
No average over good/bad boxes and no phi(kap) here: the scale l of Section 8 can not be reached numerically."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import sys, time, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import splu
from multiprocessing import Pool
from cell import Cell
from n8h import h_comb

nu, a, u, k_ = 0.8, -0.2, -0.4, 3                                  # admissible design, max|v0-E| < 4

class Strip:
    def __init__(self, L, nx, ny):
        c = self.c = Cell(L=L, k=k_, nu=nu, a=a, u=u); T = self.T = 2 * L + 3
        self.W = W = ny * T; self.N = N = nx * T + 1; n = self.n = (N + 1) * W
        ix = lambda i, j: i * W + (j % W); r, q = [], []
        for i in range(N + 1):
            for j in range(W):
                if i < N: r += [ix(i, j), ix(i + 1, j)]; q += [ix(i + 1, j), ix(i, j)]
                r += [ix(i, j), ix(i, j + 1)]; q += [ix(i, j + 1), ix(i, j)]
        self.A = sp.csc_matrix((np.ones(len(r)), (r, q)), shape=(n, n)).astype(complex)
        assert self.A.max() == 1 and abs(self.A - self.A.T).max() == 0
        self.roots = []; self.cells = []; self.nbr = []; sites = c.Vo + c.Z
        for ax in range(nx):
            for ay in range(ny):
                o = (1 + ax * T + L + 1, ay * T + L + 1); self.roots.append(ix(*o)); self.cells.append(np.array([ix(o[0] + x[0], o[1] + x[1]) for x in sites]))
                self.nbr.append([ix(o[0] + x[0], o[1] + x[1]) for x in ((1, 0), (-1, 0), (0, 1), (0, -1))])
        self.v0 = np.r_[c.v0o, c.v0z]; self.w = np.r_[c.wo, c.wz]; idx = {x: i for i, x in enumerate(sites)}; self.iN = [idx[x] for x in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        self.psiN = np.array([c.psi(sites[i]) for i in self.iN]); self.hard = np.r_[np.arange(W), N * W + np.arange(W)]
        self.ports = np.r_[self.hard, self.roots]; self.x1 = self.ports // W; self.nh = 2 * W; self.m = len(self.roots)

def zeta(d, g, P): return d / P + (1 + g) / 2                      # d = distance from the centre of an interval of F
def in_comb(d, g, P): return np.mod(d + P * (1 + g) / 2, P) >= g * P

def run(arg):
    L, nx, ny, g, ps, disorder, seed, ns = arg
    S_ = Strip(L, nx, ny); c = S_.c; rng = np.random.default_rng(seed); E, sig, s0 = c.E, c.sig, c.s0; P = ps * sig; m, nh = S_.m, S_.nh
    rec = []; src = [[], []]; chk = 0.0
    phi = S_.x1 / S_.N; sq = np.r_[np.ones(nh), np.full(m, np.sqrt(sig))]
    RHS = np.zeros((S_.n, nh + m), complex); RHS[S_.ports, np.arange(nh + m)] = sq
    for it in range(ns):
        v = E + disorder * rng.uniform(-1, 1, S_.n); ss = np.zeros(m); Nss = np.zeros(m)
        for b in range(m):
            while True:                                            # law of 6.4: j first, then s uniform in S(j)
                j = S_.w * rng.uniform(-1, 1, len(S_.w)); s = rng.uniform(-s0, s0, 400); dl = s[:, None] / ((1 + s[:, None]) * S_.psiN[None, :])
                Ns = h_comb(zeta(s * (c.c0 - E) + 1j * sig, g, P), g).imag / np.pi
                ok = np.nonzero(in_comb(dl + j[S_.iN][None, :], g, P).all(1) & (Ns >= 0.25))[0]
                if len(ok): break
            i = ok[0]; ss[b] = s[i]; Nss[b] = Ns[i]; v[S_.cells[b]] = S_.v0 + j; v[S_.nbr[b]] += dl[i]; v[S_.roots[b]] = E + (1 + s[i]) * (c.c0 - E)
        d = (v - E).astype(complex); d[S_.hard] -= 1j; d[S_.roots] -= 1j * sig
        G = splu(S_.A + sp.diags(d, format='csc')).solve(RHS); K = sq[:, None] * G[S_.ports]; K = (K + K.T) / 2     # K = Y^T G Y,  S = 1 + 2iK
        alive = np.arange(nh + m); order = rng.permutation(m); tt = np.zeros(m); en = []
        for step in range(m + 1):
            S = np.eye(len(alive)) + 2j * K; f = phi[alive]; Q = 0.5 * np.sum(abs(S) ** 2 * (f[:, None] - f[None, :]) ** 2); kk = m - step
            if step == 0: chk = max(chk, np.abs(S.conj().T @ S - np.eye(len(S))).max())
            row = [Q]
            if kk > 0:
                b = order[step]; pos = nh + int(np.nonzero(alive[nh:] == nh + b)[0][0])      # random element of A_k = the next one in a random order
                o_ = np.arange(len(alive)) != pos; p = abs(2 * K[o_, pos]) ** 2; M = np.sum(p * (f[o_] - f[pos]) ** 2)
                X = -1 / K[pos, pos] - 1j; X = X.real + 1j * p.sum() * abs(X + 1j) ** 2 / 4       # Im X from unitarity: 1-|b|^2 = 4 Im X/|X+i|^2
                dc = ss[b] * (c.c0 - E); hi = h_comb(zeta(dc + 1j * sig, g, P), g)
                mu = (X + 1j) / (X - 1j) * (h_comb(zeta(dc + sig * X, g, P), g) - hi) / (2j * np.pi * Nss[b])
                fb = np.sum(p * f[o_]) / p.sum(); h = f[o_] - fb; Va = np.sum(p * h ** 2); Sa = S[o_, pos]
                R = np.sum((h * Sa)[:, None] * S[np.ix_(o_, o_)].conj() * (h * Sa)[None, :])
                incr = -(M - Va) - 2 * (mu * R).real                                        # exact mean over V_o of the energy change (proof of Lemma 1.1)
                row += [abs(mu) * M, M, incr]
                if step == 0: src[it % 2].append((b, abs(mu), p[:nh]))
                while True:                                                                 # V_o with the density q_s: rejection from the Cauchy law
                    t = np.tan(np.pi * (rng.random() - 0.5)); Ph = h_comb(zeta(dc + sig * t + 1e-9j * sig, g, P), g).imag / np.pi
                    if rng.random() < Ph: break
                tt[b] = t; w = (X + 1j) * (t + 1j) / (2j * (t - X)); K = K[np.ix_(o_, o_)] + 2j * w * np.outer(K[o_, pos], K[pos, o_]); alive = alive[o_]
            en.append(row)
        if it < 3:                                                 # direct check of the final system (potential V, hard ports only)
            d2 = d.copy(); d2[S_.roots] = ss * 0 + (1 + ss) * (c.c0 - E) + sig * tt
            G2 = splu(S_.A + sp.diags(d2, format='csc')).solve(RHS[:, :nh]); chk = max(chk, abs(G2[S_.hard] - K).max() / abs(K).max())
        rec.append([x for r in en for x in r])
    rec = np.array(rec); e = [rec[:, 4 * i].mean() for i in range(m)] + [rec[:, 4 * m].mean()]
    th = [rec[:, 4 * i + 1].sum() / rec[:, 4 * i + 2].sum() for i in range(m)]; inc = [rec[:, 4 * i + 3].mean() for i in range(m)]
    pred = [e[i] + inc[i] for i in range(m)]                       # mean energy after the closing, V_o integrated exactly
    quot = max((pred[i] / e[i] - 1) / (4 * th[i] / (m - i)) for i in range(m))
    def table(lst):
        A = np.zeros((m, nh)); B = np.zeros((m, nh))
        for b, mm, p in lst: A[b] += mm * p; B[b] += p
        return A, B
    A1, B1 = table(src[0]); A2, B2 = table(src[1]); q1 = A1 / np.maximum(B1, 1e-300); top = np.argsort(q1.ravel())[-max(1, q1.size // 20):]
    worst = A2.ravel()[top].sum() / B2.ravel()[top].sum()
    return arg, th, worst, e, pred, quot, chk, len(rec)

if __name__ == '__main__':
    ns = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    jobs = [(L, nx, ny, g, ps, dis, 5, ns) for (L, nx, ny) in ((8, 3, 1), (8, 2, 2)) for dis in (0.5, 3.9) for g in (0.25, 2. ** -4, 2. ** -6, 2. ** -8) for ps in (3, 12)]
    t0 = time.time()
    with Pool(8) as pool:
        for arg, th, worst, e, pred, quot, chk, n in pool.imap(run, jobs):
            print('L=%d cells %dx%d outside E+-%.1f g=2^-%d P/sigma=%2d (%d samples): theta_k %s | worst sources %.4f | e_k %s | (e_{k-1}/e_k-1)/(4 theta/k) <= %.2f | residuals %.0e  (%.0fs)' % (
                arg[0], arg[1], arg[2], arg[5], round(-np.log2(arg[3])), arg[4], n, ' '.join('%.4f' % x for x in th), worst, ' '.join('%.4f' % x for x in e), quot, chk, time.time() - t0), flush=True)
