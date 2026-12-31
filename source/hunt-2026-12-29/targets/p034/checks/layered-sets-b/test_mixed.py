"""Test of Lemma 4.1 for structured families with small pairwise overlaps but with relations between three or more sets.

For each family in Z_q^{2d} (or Z_q^{3d}) all coefficients of prod_{x in I_0} psi(S_x)^{(e_x)} are computed by FFT.
Families:  'abc' : H_1 = {a_i}, H_2 = {b_i}, H_3 = {a_i + b_i}   (pairwise overlap <= 2, but H_3 in H_1 + H_2)
           'abcd': additionally H_4 = {a_i - b_i} (q >= 3) or {a_i + b_{i+1}} (q = 2)
           'same': H_1 = H_2 = {a_i} with equal coefficients (negative control: no decay)
Output: max over chi, e of the unweighted integral, for |I_0| = 1, 2, 3, 4; also times sqrt(d).
Also the overlaps, computed by brute force.
"""
import itertools, math, sys
import numpy as np
rng = np.random.default_rng(7)

def psi(u): return u / np.maximum(1.0, np.abs(u))

def ov(H1, H2, q):
    H1 = [tuple(h) for h in H1]; best = 0
    for s in (1, -1):
        cnt = {}
        for h in H1:
            for k in H2:
                v = tuple((s * b - a) % q for a, b in zip(h, k))
                cnt[v] = cnt.get(v, 0) + 1
        best = max(best, max(cnt.values()))
    return best

def character(h, q, n):
    out = np.ones((1,) * n, complex)
    for i, c in enumerate(h):
        if c % q:
            sh = [1] * n; sh[i] = q
            out = out * np.exp(2j * np.pi * (c % q) * np.arange(q) / q).reshape(sh)
    return out

def family(name, d, q):
    n = 2 * d
    def e(i, j=None, cj=1):
        v = [0] * n; v[i] = 1
        if j is not None: v[j] = (v[j] + cj) % q
        return tuple(v)
    A = [e(i) for i in range(d)]; B = [e(d + i) for i in range(d)]
    C = [e(i, d + i) for i in range(d)]
    D = [e(i, d + i, -1) for i in range(d)] if q > 2 else [e(i, d + (i + 1) % d) for i in range(d)]
    if name == 'abc': return n, [A, B, C]
    if name == 'abcd': return n, [A, B, C, D]
    if name == 'same': return n, [A, A]

def run(name, d, q, real):
    n, Hs = family(name, d, q)
    r = len(Hs)
    f = []
    eps0 = None
    for H in Hs:
        eps = np.exp(2j * np.pi * rng.random(d)) if not real else np.ones(d)
        if name == 'same':
            if eps0 is None: eps0 = eps
            eps = eps0
        S = np.zeros((q,) * n, complex)
        for c, h in zip(eps, H): S = S + c * character(h, q, n)
        f.append(psi(S / math.sqrt(d)))
    ovs = max(ov(Hs[i], Hs[j], q) for i in range(r) for j in range(i))
    res = {}
    for k in range(1, r + 1):
        mx = 0
        for I in itertools.combinations(range(r), k):
            for e in itertools.product((1, -1), repeat=k - 1):
                F = f[I[0]]
                for x, s in zip(I[1:], e): F = F * (f[x] if s == 1 else np.conj(f[x]))
                mx = max(mx, np.abs(np.fft.fftn(F)).max() / F.size)
        res[k] = mx
    return ovs, res

if __name__ == '__main__':
    for name, q, ds in (('abc', 2, (3, 4, 5, 6, 7, 8, 9, 10)), ('abcd', 2, (3, 4, 5, 6, 7, 8, 9)), ('abc', 3, (3, 4, 5, 6)), ('abcd', 3, (3, 4, 5, 6)),
                        ('abc', 4, (3, 4, 5)), ('abcd', 5, (3, 4)), ('same', 2, (3, 5, 7, 9)), ('same', 3, (3, 4, 5, 6))):
        for real in (False, True):
            for d in ds:
                if real is False and q == 2 and d > 9: continue
                ovs, res = run(name, d, q, real)
                print(f"{name:5s} q={q} real={real!s:5} d={d:2d} overlap={ovs}: " + "  ".join(
                    f"|I0|={k}: {v:.4f} (x sqrt d = {v * math.sqrt(d):.3f}, weighted {v / 2 ** k:.4f})" for k, v in res.items()), flush=True)
