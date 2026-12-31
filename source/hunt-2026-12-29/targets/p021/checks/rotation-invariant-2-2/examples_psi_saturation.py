"""Evidence only: number of dyadic blocks with M_i(s) >= c for psi(n) = |n|^alpha, rows i = 0,4,...,24.
 E(n)_{ij} = D_i(n)E_j(n) as in examples_psi.py; 64 sample points per octave (exact integers for n < 2^12)."""
import numpy as np
I = 120
i = np.arange(I)[:, None]
for alpha, top in ((.5, 90), (1., 60)):
    n = np.concatenate([np.arange(0, 2 ** 12), 2. ** np.arange(12, top, 1 / 64)])
    psi = n ** alpha
    s = 1 / (1 + 2. ** (-i) * psi[None, :])
    D = 2. ** (i / 2) * (1 - s)
    D[0] = 1
    E = np.empty_like(s)
    E[0] = s[0]
    E[1:] = 2. ** (-i[1:] / 2) * s[:-1]
    r = np.abs(D) * np.abs(E).sum(0)
    blk = np.floor(np.log2(np.maximum(n, 1)) + 1e-12).astype(int)
    M = np.array([[r[a, (blk == b) & (n >= 1)].max() for b in range(top)] for a in range(0, 25)])
    for c in (.5, .1):
        cnt = (M >= c).sum(1)
        print('alpha', alpha, ' c =', c, ' i = 0,4,...,24:', [int(v) for v in cnt[::4]], '  max over i <= 24:', int(cnt.max()))
