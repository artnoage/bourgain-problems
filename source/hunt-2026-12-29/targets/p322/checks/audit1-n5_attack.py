"""Exhaustive attack on the shape of Theorem 1: for all 2^n potentials and every length d the exact supremum over ALL
positions of I, |I| = d, of P(X_n(I) >= 2), divided by (n d + d^{3/4} log(1/d))^2.  (Evidence only.)"""
import numpy as np

rng = np.random.default_rng(5)


def spectra(lam, n):
    N = 1 << n
    out = np.empty((N, n), dtype=np.float64)
    idx = np.arange(n)
    for lo in range(0, N, 1 << 16):
        k = np.arange(lo, min(N, lo + (1 << 16)))
        s = ((k[:, None] >> idx[None, :]) & 1) * 2.0 - 1
        H = np.zeros((len(k), n, n))
        H[:, idx, idx] = lam * s
        H[:, idx[:-1], idx[1:]] = 1
        H[:, idx[1:], idx[:-1]] = 1
        out[lo:lo + len(k)] = np.linalg.eigvalsh(H)
    return out


ds = 10.0 ** np.arange(-0.5, -9.1, -0.5)
for lam in (0.05, 0.1, 0.2, 0.25):
    for n in (8, 12, 16, 19):
        S = spectra(lam, n)
        row, where = [], []
        for d in ds:
            # x = left endpoint of I; two eigenvalues e_i<e_{i+1} in [x,x+d] iff e_{i+1}-d <= x <= e_i ; union over i for one potential
            L, R = S[:, 1:] - d, S[:, :-1]
            ok = R - L >= 0
            if not ok.any():
                row.append(0.0); where.append(np.nan); continue
            # union: consecutive intervals of the same potential may overlap -> cut the later one at the end of the earlier one
            Lc = L.copy()
            Lc[:, 1:] = np.maximum(L[:, 1:], np.where(ok[:, :-1], np.nextafter(R[:, :-1], 9), -9))
            ok2 = ok & (R >= Lc)
            l, r = np.sort(Lc[ok2]), np.sort(R[ok2])
            cnt = np.arange(1, len(l) + 1) - np.searchsorted(r, l, side='left')
            i = cnt.argmax()
            row.append(cnt[i] / len(S) / (n * d + d ** .75 * np.log(1 / d)) ** 2)
            where.append(l[i] + d / 2)
        k = int(np.argmax(row))
        print(f'lam={lam} n={n}: sup over d in [1e-9,0.32] and all positions of ratio = {max(row):.3f} at d={ds[k]:.1e}, centre {where[k]:+.4f}; '
              + 'ratios for d=1e-2,1e-3,..1e-6: ' + ', '.join(f'{row[j]:.2e}' for j in (3, 5, 7, 9, 11)), flush=True)
