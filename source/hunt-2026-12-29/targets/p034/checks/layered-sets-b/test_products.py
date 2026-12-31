r"""Test of Section 5.4: the products N^t = prod_x (1 + (1/2) Re(t_x x psi(S_x))) in small finite groups.

Gamma = Gamma_1 + Gamma_2 (direct sum of products of cyclic groups), x = (w_x, y_x), {y_x} quasi-independent in Gamma_2
(this is exactly: X quasi-independent modulo Gamma_1), H_x subset of Gamma_1.

For each example ALL Fourier coefficients of N^t are computed by FFT and compared with
   B = max_{e != 0} 2^{-|e|} max_{chi' in Gamma_1} | int chi' prod_x psi(S_x)^{(e_x)} |,
the quantity that Lemma 4.1 bounds by delta.  Claim of the text: |N^t^(chi)| <= B for chi != 0, N^t^(0) = 1.
Also tested: (0.2), the vanishing on Gamma_1 \ {0}, and the identity for the mean over t of int p^t N^t.
"""
import itertools, math, sys
import numpy as np

rng = np.random.default_rng(20261231)

def psi(u):
    return u / np.maximum(1.0, np.abs(u))

def elements(mods):
    return list(itertools.product(*[range(m) for m in mods]))

def char_table(gammas, mods):
    """array (len(gammas), *mods): value of the character gamma at all points of the dual group"""
    out = []
    grids = np.meshgrid(*[np.arange(m) for m in mods], indexing='ij')
    for g in gammas:
        ph = sum((gi * gr) / m for gi, gr, m in zip(g, grids, mods))
        out.append(np.exp(2j * np.pi * ph))
    return np.array(out)

def is_qi(ys, mods):
    r = len(ys)
    for n in itertools.product((-1, 0, 1), repeat=r):
        if any(n):
            s = [sum(n[i] * ys[i][k] for i in range(r)) % mods[k] for k in range(len(mods))]
            if not any(s):
                return False
    return True

def random_example(mods1, mods2, r, d, same_fibres=False, real=False):
    els1 = elements(mods1); els2 = [y for y in elements(mods2) if any(y)]
    for _ in range(20000):
        idx = rng.choice(len(els2), size=r, replace=False) if len(els2) >= r else None
        if idx is None:
            return None
        ys = [els2[i] for i in idx]
        if is_qi(ys, mods2):
            break
    else:
        return None
    ws = [els1[rng.integers(len(els1))] for _ in range(r)]
    H = []
    for x in range(r):
        if same_fibres and x > 0:
            H.append(H[0])
        else:
            H.append([els1[i] for i in rng.choice(len(els1), size=d, replace=False)])
    eps = np.exp(2j * np.pi * rng.random((r, d)))
    if real:
        eps = np.sign(rng.random((r, d)) - 0.5).astype(complex)
    if same_fibres:
        eps[:] = eps[0]
    return ys, ws, H, eps

def analyse(mods1, mods2, ys, ws, H, eps, ntrials=5):
    r = len(ys); d = len(H[0]); n1 = len(mods1); n2 = len(mods2)
    size1 = int(np.prod(mods1)); size2 = int(np.prod(mods2))
    S = np.array([(eps[x][(slice(None),) + (None,) * n1] * char_table(H[x], mods1)).sum(0) / math.sqrt(d) for x in range(r)])
    f = psi(S)
    # B
    B = 0.0
    for e in itertools.product((-1, 0, 1), repeat=r):
        k = sum(1 for c in e if c)
        if k == 0:
            continue
        F = np.ones(mods1, complex)
        for x in range(r):
            if e[x] == 1: F = F * f[x]
            if e[x] == -1: F = F * np.conj(f[x])
        co = np.abs(np.fft.fftn(F)) / size1
        B = max(B, 2.0 ** (-k) * co.max())
    # (0.2): multiplicities
    mult = {}
    for e in itertools.product((-1, 0, 1), repeat=r):
        key = tuple(sum(e[i] * ys[i][k] for i in range(r)) % mods2[k] for k in range(n2))
        mult[key] = mult.get(key, 0.0) + 2.0 ** (-sum(abs(c) for c in e))
    m02 = max(mult.values())
    W = char_table(ws, mods1); Y = char_table(ys, mods2)
    worst = 0.0; err0 = 0.0; errG1 = 0.0; neg = 1.0
    for tr in range(ntrials):
        t = np.exp(2j * np.pi * rng.random(r)) if tr else np.ones(r, complex)
        N = np.ones(tuple(mods1) + tuple(mods2))
        for x in range(r):
            a = (t[x] * W[x] * f[x]).reshape(tuple(mods1) + (1,) * n2) * Y[x].reshape((1,) * n1 + tuple(mods2))
            N = N * (1 + 0.5 * a.real)
        co = np.abs(np.fft.fftn(N)) / (size1 * size2)
        zero = (0,) * (n1 + n2)
        err0 = max(err0, abs(co[zero] - 1)); co[zero] = 0
        errG1 = max(errG1, co[(slice(None),) * n1 + (0,) * n2].max())
        worst = max(worst, co.max()); neg = min(neg, N.min())
    # averaged integral of p^t N^t, by exact average over t in (4th roots of unity)^r : only characters t_x * conj(t_x) survive;
    # the monomials in t that occur have exponents in {-2,...,2}; 5th roots of unity average them exactly
    if r <= 3:
        tot = 0.0
        roots = np.exp(2j * np.pi * np.arange(5) / 5)
        for t in itertools.product(roots, repeat=r):
            N = np.ones(tuple(mods1) + tuple(mods2)); p = np.zeros(tuple(mods1) + tuple(mods2), complex)
            for x in range(r):
                XX = W[x].reshape(tuple(mods1) + (1,) * n2) * Y[x].reshape((1,) * n1 + tuple(mods2))
                N = N * (1 + 0.5 * (t[x] * XX * f[x].reshape(tuple(mods1) + (1,) * n2)).real)
                p = p + math.sqrt(d) * t[x] * XX * S[x].reshape(tuple(mods1) + (1,) * n2)
            tot += (p * N).mean()
        tot /= 5 ** r
        rhs = math.sqrt(d) / 4 * sum(np.minimum(np.abs(S[x]), np.abs(S[x]) ** 2).mean() for x in range(r))
        errint = abs(tot - rhs)
    else:
        errint = float('nan')
    return dict(B=B, worst=worst, err0=err0, errG1=errG1, minN=neg, m02=m02, errint=errint)

if __name__ == '__main__':
    configs = [
        ((2,) * 8, (2,) * 3, 3, 5), ((2,) * 6, (2,) * 4, 4, 5), ((3,) * 5, (3,) * 3, 3, 4), ((4,) * 4, (4,) * 2, 3, 4),
        ((5,) * 4, (5,) * 2, 3, 4), ((6,) * 3, (6,) * 2, 3, 3), ((243,), (16,), 4, 6), ((256,), (31,), 4, 7),
        ((101,), (8,), 3, 6), ((2, 3, 5, 7), (2, 9), 3, 6), ((64,), (64,), 5, 5), ((2,) * 5, (3,) * 4, 4, 5),
    ]
    bad = 0; total = 0
    for mods1, mods2, r, d in configs:
        for same in (False, True):
            for real in (False, True):
                rmax = 0; m02 = 0; e0 = eg = ei = 0; mn = 1
                for rep in range(6):
                    ex = random_example(mods1, mods2, r, d, same, real)
                    if ex is None:
                        continue
                    res = analyse(mods1, mods2, *ex)
                    total += 1
                    if res['worst'] > res['B'] * (1 + 1e-10) + 1e-13: bad += 1
                    rmax = max(rmax, res['worst'] / res['B']); m02 = max(m02, res['m02'])
                    e0 = max(e0, res['err0']); eg = max(eg, res['errG1']); mn = min(mn, res['minN'])
                    if not math.isnan(res['errint']): ei = max(ei, res['errint'])
                print(f"G1={mods1} G2={mods2} r={r} d={d} same={same} real={real}: max |N^|/B = {rmax:.6f}, max (0.2)-sum = {m02:.4f}, "
                      f"|N^(0)-1| = {e0:.1e}, on G1\\0: {eg:.1e}, min N = {mn:.4f}, err mean int pN = {ei:.1e}")
    print('examples', total, 'violations', bad)
