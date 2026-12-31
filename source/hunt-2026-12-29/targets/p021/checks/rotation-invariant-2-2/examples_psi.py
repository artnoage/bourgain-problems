"""Evidence only: the examples after Corollary 9. E(n)_{ij} = D_i(n) E_j(n) with the multipliers of [R, 2.1]
 s_i = 1/(1+2^{-i} psi), D_0 = 1, D_i = 2^{i/2}(1-s_i), E_0 = s_0, E_j = 2^{-j/2} s_{j-1}.
 (1) E(n) is idempotent;  (2) number of dyadic blocks s with M_i(s) >= c;  (3) the sum in (6.1) over all n;
 (4) alpha-type quantity: number of s with (sampled) l^1-L^1 norm of the dyadic piece >= 1/6.
"""
import numpy as np
I = 90
def mat(psi):
    n = len(psi)
    i = np.arange(I)[:, None]
    s = 1 / (1 + 2. ** (-i) * psi[None, :])
    D = 2. ** (i / 2) * (1 - s); D[0] = 1
    E = np.empty_like(s); E[0] = s[0]; E[1:] = 2. ** (-i[1:] / 2) * s[:-1]
    return D, E

for name, f in (('|n|^(1/2)', lambda n: np.sqrt(n)), ('|n|', lambda n: 1. * n), ('log(1+|n|)', lambda n: np.log1p(n))):
    n = np.concatenate([np.arange(0, 2 ** 12), np.unique(np.round(2. ** np.arange(12, 900 if name[0] == 'l' else 60, .25)))])
    n = n.astype(float)
    D, E = mat(f(n))
    trace = (D * E).sum(0)                       # rank one: idempotent <=> trace = 1 (up to the truncation I)
    r = np.abs(D) * np.abs(E).sum(0)
    s = np.floor(np.log2(np.maximum(n, 1))).astype(int)
    S = s.max() + 1
    Mis = np.zeros((I, S))
    for k in range(S):
        Mis[:, k] = r[:, s == k].max(1) if (s == k).any() else 0
    cnt = {c: [(Mis[i] >= c).sum() for i in (0, 2, 4, 6, 8)] for c in (.5, .1)}
    print(name, ' |trace-1| max', np.abs(trace - 1).max(), ' blocks available', S)
    print('   #{s: M_i(s) >= .5}, i = 0,2,4,6,8:', cnt[.5], '   >= .1:', cnt[.1])
    # (6.1) summed over all n < 2^17, using the exact row a_i(n)
    m = np.arange(0, 2 ** 17 + 2).astype(float)
    D, E = mat(f(m))
    out = []
    for i in (0, 1, 2, 3, 5, 8):
        d2 = 0
        for j in range(I):
            a = D[i] * E[j]
            d2 = d2 + np.abs(a[2:] - 2 * a[1:-1] + a[:-2])
        out.append((m[1:-1] * d2).sum())
    print('   sum_n n ||delta^2 a_i(n)||_1, i = 0,1,2,3,5,8:', np.round(out, 3))
