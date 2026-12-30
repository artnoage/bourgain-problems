"""Lemma 4.1: walls with Legendre symbols.  Independent test (not the author's script).

Part 1  exact: kappa_q(j) = q^-1 sum_r S_q(r) e(rj/q) versus (1+(j/q) sqrt q)/q, for several primes q = 1 mod 4.
Part 2  on random fibres: supp zeta meets the fibre in floor(sqrt(q)/16) points in adversarial positions
        (clusters, arithmetic progressions, residues only, ...), values of zeta random in [0,1] or = 1.
        Solve the equations for b, b', check |b|,|b'|,|T b|,|T b'|, the factorisation, the spectra on the fibre.
Part 3  true smooth zeta on T (fixed x): means and frequencies by a full DFT on a fine grid.
"""
import numpy as np, math
rng = np.random.default_rng(1)

def legendre(q):
    S = -np.ones(q)
    S[(np.arange(1, q, dtype=np.int64) ** 2) % q] = 1
    S[0] = 1
    return S

def kappa_exact(q):
    S = legendre(q)
    k = np.fft.fft(S).real / q
    leg = S.copy(); leg[0] = 0
    formula = (1 + leg * math.sqrt(q)) / q
    formula[0] = 1 / q
    return S, k, formula

for q in (5, 13, 17, 257, 1009, 4129, 10009, 65537):
    S, k, fo = kappa_exact(q)
    assert abs(k - fo).max() < 1e-9, q
    assert abs(k).max() <= 2 / math.sqrt(q) + 1e-15
print("Part 1 ok: kappa_q formula and bound 2/sqrt(q)")

def solve(q, S, kap, zeta):
    """zeta: values on the fibre j/q, j in Z/q (few non-zero). returns b, bp, Tb, Tbp on the whole fibre"""
    idx = np.nonzero(zeta)[0]
    z = zeta[idx]
    D = (idx[None, :] - idx[:, None]) % q         # b(y + j/q): row i, column i' has j = i'-i
    A = kap[D].copy()
    np.fill_diagonal(A, 0.0)
    b_s = np.linalg.solve(np.eye(len(idx)) + (z[:, None] * A) / (1 + 1 / q), z / (1 + 1 / q))
    bp_s = np.linalg.solve(np.eye(len(idx)) - (z[:, None] * A) / (1 - 1 / q), z / (1 - 1 / q))
    b = np.zeros(q); b[idx] = b_s
    bp = np.zeros(q); bp[idx] = bp_s
    kk = kap.copy(); kk[0] = 0
    # T f(i) = sum_j kappa(j) f(i+j): correlation
    def T(f):
        return np.fft.ifft(np.fft.fft(f) * np.conj(np.fft.fft(kk))).real
    return b, bp, T(b), T(bp)

worst = dict(b=0, bp=0, Tb=0, Tbp=0)
for q in (257, 1009, 4129, 10009, 65537):
    S, kap, _ = kappa_exact(q)
    nmax = int(math.floor(math.sqrt(q) / 16))
    for trial in range(60):
        n = nmax
        mode = trial % 4
        if mode == 0: pts = rng.choice(q, n, replace=False)
        elif mode == 1: pts = (rng.integers(q) + np.arange(n)) % q
        elif mode == 2:
            sq = np.nonzero(S == 1)[0]; pts = sq[:n]
        else:
            # greedy: differences are residues -> all kappa have the same sign (worst case for |T v|)
            pts = [0]
            c = 1
            while len(pts) < n and c < q:
                if all(S[(c - p) % q] == 1 for p in pts): pts.append(c)
                c += 1
            pts = np.array(pts)
        zeta = np.zeros(q)
        zeta[pts] = 1.0 if trial % 3 == 0 else rng.random(len(pts))
        b, bp, Tb, Tbp = solve(q, S, kap, zeta)
        worst['b'] = max(worst['b'], abs(b).max()); worst['bp'] = max(worst['bp'], abs(bp).max())
        worst['Tb'] = max(worst['Tb'], abs(Tb).max()); worst['Tbp'] = max(worst['Tbp'], abs(Tbp).max())
        Sb = np.fft.ifft(np.fft.fft(b) * S).real
        Sbp = np.fft.ifft(np.fft.fft(bp) * S).real
        num = 1 - (b + Sb); cp = 1 - (bp - Sbp)
        assert abs(num - (1 - zeta) * (1 - Tb)).max() < 1e-10
        assert abs(cp - (1 - zeta) * (1 + Tbp)).max() < 1e-10
        Fn = np.fft.fft(num) / q; Fc = np.fft.fft(cp) / q
        assert abs(Fn[S == -1]).max() < 1e-12                # frequencies with S = -1 are absent in c
        r = np.nonzero(S == 1)[0]; r = r[r != 0]
        assert abs(Fc[r]).max() < 1e-12 and abs(Fc[0] - 1) < 1e-12  # c': only S = -1, and mean over the q-fibre is 1
print("Part 2 ok; worst |b|,|b'|,|Tb|,|Tb'| =", worst, " (bounds 8/7=%.4f, 2, 1/7=%.4f, 1/4)" % (8 / 7, 1 / 7))

# Part 3: a smooth zeta on the circle for one fixed x, q = 1009 (at most 1 point per fibre) and q = 4129 (at most 4)
def bump(s):
    out = np.zeros_like(s)
    m = abs(s) < 1
    out[m] = np.exp(1 - 1 / (1 - s[m] ** 2))
    return out
for q, centres in ((1009, [0.1234567]), (4129, [0.1, 0.1 + 7.3 / 4129, 0.33333, 0.77])):
    S, kap, _ = kappa_exact(q)
    G = 64                                            # G points in every arc of length 1/q
    y = np.arange(q * G) / (q * G)
    keep = np.ones(q * G)
    for c in centres:
        d = (y - c + 0.5) % 1 - 0.5
        keep *= 1 - bump(d * 2.2 * q)                  # support of half-width 1/(2.2 q) < 1/(2q)
    zeta = 1 - keep
    b = np.zeros(q * G); bp = np.zeros(q * G)
    for g in range(G):
        zz = zeta[g::G]
        assert np.count_nonzero(zz) <= math.sqrt(q) / 16
        if np.count_nonzero(zz):
            r = solve(q, S, kap, zz); b[g::G] = r[0]; bp[g::G] = r[1]
    n = np.fft.fftfreq(q * G, 1 / (q * G)).astype(int)
    SS = S[n % q]
    ap = lambda f: np.fft.ifft(np.fft.fft(f) * SS).real
    c = (1 - (b + ap(b))) / (1 - 2 * b.mean()); cp = 1 - (bp - ap(bp))
    assert abs(c.mean() - 1) < 1e-12 and abs(cp.mean() - 1) < 1e-12
    assert (c >= (1 - zeta) / 2 - 1e-12).all() and (c <= 3 * (1 - zeta) + 1e-12).all()
    assert (cp >= (1 - zeta) / 2 - 1e-12).all() and (cp <= 3 * (1 - zeta) + 1e-12).all()
    Fc = np.fft.fft(c) / len(c); Fcp = np.fft.fft(cp) / len(c)
    print("Part 3 q=%d: max |c^| on S=-1: %.1e, max |c'^| on S=+1,n/=0: %.1e, mean of c c' = %.12f, range c/(1-zeta): %.4f..%.4f, c'/(1-zeta): %.4f..%.4f" % (
        q, abs(Fc[SS == -1]).max(), abs(Fcp[(SS == 1) & (n != 0)]).max(), (c * cp).mean(),
        (c[zeta < .5] / (1 - zeta[zeta < .5])).min(), (c[zeta < .5] / (1 - zeta[zeta < .5])).max(),
        (cp[zeta < .5] / (1 - zeta[zeta < .5])).min(), (cp[zeta < .5] / (1 - zeta[zeta < .5])).max()))
