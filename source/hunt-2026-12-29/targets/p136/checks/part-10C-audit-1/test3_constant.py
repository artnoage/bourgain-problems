"""Test 3 (special point (f)): does the constant of Proposition 60.3 depend on the number of the gaps?

For branch points with (60.7) and the given C_0 the matrix  M_jk = -16 sum_i rho_i p_j(mu_i) p_k(mu_i)/|R(mu_i)|  is formed
(so that D^2 H_S (h,h) = 4 (sum h)^2 - h.Mh) and its smallest and largest eigenvalue are printed for more and more gaps.
Also printed: sup_n sum_k |J_nk|-type row sums of B_kj = delta-like matrix a_k = sum_j B_kj h_j (Step 3 of the proof), and
min |rho_k|/gamma_k^2, min phi_k, max phi_k.
Only an illustration in floating point arithmetic (mpmath, 30 digits); it proves nothing.
"""
import random
import sys
import mpmath as mp
from fg import Curve

mp.mp.dps = 30


def report(beta, M, label):
    c = Curve(beta, M, 8)
    N = c.N
    mu = c.mus()
    rho = [c.Qv(m) / c.dP(m) for m in mu]
    cols = []
    for k in range(N):
        e = [mp.mpf(0)] * N
        e[k] = mp.mpf(1)
        a = c.ph(e)
        cols.append([c.comb(a, m) for m in mu])                    # cols[k][i] = p_k(mu_i)
    aR = [c.absR(m) for m in mu]
    Mx = mp.matrix(N, N)
    for j in range(N):
        for k in range(j, N):
            Mx[j, k] = Mx[k, j] = -16 * mp.fsum(rho[i] * cols[j][i] * cols[k][i] / aR[i] for i in range(N))
    ev = mp.eigsy(Mx, eigvals_only=True)
    ev = sorted(ev[i] for i in range(N))
    dP = [c.dP(m) for m in mu]
    a = [[cols[j][i] / dP[i] for j in range(N)] for i in range(N)]
    row = max(mp.fsum(abs(a[i][j]) for j in range(N)) for i in range(N))
    col = max(mp.fsum(abs(a[i][j]) for i in range(N)) for j in range(N))
    band = min(c.lo[k + 1] - c.hi[k] for k in range(N - 1)) if N > 1 else mp.inf
    print('%-28s N=%3d  smallest gap %-9s largest gap %-9s smallest band %-8s eig(M): min %-9s max %-9s  min |rho|/gamma^2 %-9s max row sum %-8s max column sum %s'
          % (label, N, mp.nstr(min(c.gam), 3), mp.nstr(max(c.gam), 3), mp.nstr(band, 3), mp.nstr(ev[0], 5), mp.nstr(ev[-1], 5),
             mp.nstr(min(-rho[k] / c.gam[k] ** 2 for k in range(N)), 4), mp.nstr(row, 4), mp.nstr(col, 4)), flush=True)
    return ev[0]


def family(m, gap, seed=None):
    """gaps n = -m..m around pi n + shift with given lengths"""
    beta = []
    rnd = random.Random(seed)
    for n in range(-m, m + 1):
        g = gap(n, rnd)
        t = mp.pi * n + (mp.mpf(rnd.uniform(-0.3, 0.3)) if seed is not None else 0)
        beta += [t - g / 2, t + g / 2]
    return beta


if __name__ == '__main__':
    M = 60
    print('gaps of length 1/(1+|n|), centred at pi n')
    for m in (1, 2, 4, 8, 12):
        report(family(m, lambda n, r: mp.mpf(1) / (1 + abs(n))), M, 'm=%d' % m)
    print('gaps of length 2.4/(1+|n|)^0.6, centred at pi n')
    for m in (1, 2, 4, 8, 12):
        report(family(m, lambda n, r: mp.mpf('2.4') / (1 + abs(n)) ** mp.mpf('0.6')), M + 40, 'm=%d' % m)
    print('random centres and lengths, some of them tiny')
    for seed in range(6):
        report(family(6, lambda n, r: mp.mpf(10) ** (-r.uniform(0, 6)) * 2 / (1 + abs(n)) ** mp.mpf('0.6'), seed), M + 40, 'seed %d' % seed)
    print('two equal gaps of length 2, distance d -> 0 (C_0 -> infinity)')
    for d in ('1', '0.3', '0.1', '0.03', '0.01', '0.003'):
        d = mp.mpf(d)
        report([-2 - d / 2, -d / 2, d / 2, 2 + d / 2], 400, 'd=%s' % mp.nstr(d, 3))
