"""Attempt to break Theorem 1 by single potentials.  Double well: L sites +lam, B sites -lam, L sites +lam.
Its two highest eigenvalues are at distance g ~ r^{-B}, r+1/r = E+lam.  For I = [E1,E2] the probability is at least 2^{-n}
(n = 2L+B), so (0.1) forces  2^{-n} <= C ( n g + g^{3/4} log(1/g) )^2, i.e. r^{3/2} <= 2 as B -> infinity.
The threshold is r(2+lam) = 2^{2/3}, i.e. lam_* = (2^{2/3}+2^{-2/3})/2 - 1.
The same threshold follows from (T1) with L^4 (local dimension log2/(2 log r) >= 3/4 at the attracting direction of A_{-lam,E})."""
import mpmath as mp

mp.mp.dps = 80


def top2(lam, L, B):
    """two largest eigenvalues of the symmetric double well: symmetric/antisymmetric problem on half the box, by bisection on Sturm counts"""
    v = [lam] * L + [-lam] * B + [lam] * L
    n = len(v)

    def count_above(E):       # number of eigenvalues > E (Sturm: signs of the pivots of H-E)
        d = v[0] - E
        c = 1 if d > 0 else 0
        for x in v[1:]:
            d = x - E - 1 / d
            c += d > 0
        return c

    out = []
    for k in (1, 2):          # k-th largest
        lo, hi = mp.mpf(1), 2 + lam
        for _ in range(230):
            mid = (lo + hi) / 2
            if count_above(mid) >= k:
                lo = mid
            else:
                hi = mid
        out.append((lo + hi) / 2)
    return n, out[1], out[0]


ls = (mp.mpf(2) ** (mp.mpf(2) / 3) + mp.mpf(2) ** (-mp.mpf(2) / 3)) / 2 - 1
print('lam_* =', mp.nstr(ls, 8))
for lam in ('0.05', '0.1', '0.108', '0.13', '0.2', '0.25'):
    lam = mp.mpf(lam)
    for L in (12, 40):
        row = []
        for B in (20, 60, 120):
            n, E2, E1 = top2(lam, L, B)
            g = E1 - E2
            x = E1 + lam
            r = (x + mp.sqrt(x * x - 4)) / 2 if x > 2 else mp.mpf(1)
            rhs = (n * g + g ** mp.mpf('0.75') * mp.log(1 / g)) ** 2
            row.append(f'B={B}: g={mp.nstr(g,3)}, 2^-n/rhs={mp.nstr(mp.mpf(2)**(-n)/rhs,3)}')
        print(f'lam={mp.nstr(lam,4)} L={L} r={mp.nstr(r,5)} (r^1.5={mp.nstr(r**mp.mpf(1.5),4)}): ' + '; '.join(row))
