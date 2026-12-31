"""Is the variation of E along F_{-1} really bounded uniformly in N, while the sum over n of the variations of I_n/a_n is not?
{E,F_{-1}}(u) = - sum_k (sum_n k_n/a_n) q_k/(k.n^2) u^(k)   (|k|=4), at random typical points u_n = a_n^{1/2} gamma_n.
S1 = sum of the absolute values of the terms of {E,F_{-1}},  S2 = sum_n |{I_n,F_{-1}}|/a_n (true value), S2abs = sum_n sum_k |k_n F_k u^(k)|/a_n.
theta=0.45 (< 1/2, the range in which the sum over w converges) and theta=0.01."""
import numpy as np, sys
rng = np.random.default_rng(3)
Nmax = 160
g = (rng.standard_normal(2 * Nmax + 1) + 1j * rng.standard_normal(2 * Nmax + 1)) / np.sqrt(2)
idx = np.arange(-Nmax, Nmax + 1)
for th in (0.45, 0.01):
    G = np.exp(2 * np.abs(idx) ** th * (idx != 0))      # 1/a_n for lambda_0 = 0 ; all results scale like e^{-2 lambda_0}
    u_all = g / np.sqrt(G)
    print('theta =', th)
    for N in (5, 10, 20, 40, 80, 160):
        sl = slice(Nmax - N, Nmax + N + 1); n = idx[sl]; u = u_all[sl]; Gn = G[sl]; m = 2 * N + 1
        S = 0; S1 = 0.0; dI = np.zeros(m, complex); dIabs = np.zeros(m)
        for ia in range(m):
            a = n[ia]
            # quadruples a+b=c+d,  c not in {a,b}
            B, C = np.meshgrid(np.arange(m), np.arange(m), indexing='ij')
            D = a + n[B] - n[C]
            ok = (np.abs(D) <= N) & (C != ia) & (C != B)
            b, c = B[ok], C[ok]; d = D[ok] + N
            k2 = -2.0 * (n[c] - a) * (n[c] - n[b])
            term = u[ia] * u[b] * np.conj(u[c]) * np.conj(u[d]) / k2 / 2     # coefficient b/2 with b=1
            kG = Gn[ia] + Gn[b] - Gn[c] - Gn[d]
            S += -(kG * term).sum(); S1 += np.abs(kG * term).sum()
            t = -term
            dI[ia] += t.sum(); dIabs[ia] += np.abs(t).sum()
            np.add.at(dI, b, t); np.add.at(dI, c, -t); np.add.at(dI, d, -t)
            at = np.abs(t); np.add.at(dIabs, b, at); np.add.at(dIabs, c, at); np.add.at(dIabs, d, at)
        print(f'  N={N:4d}  |dE/ds| = {abs(S):9.5f}   S1 = {S1:9.5f}   S2 = {np.sum(np.abs(dI) * Gn):9.5f}   S2abs = {np.sum(dIabs * Gn):9.5f}   max_n |dI_n/ds|/a_n = {np.max(np.abs(dI) * Gn):8.5f}', flush=True)
