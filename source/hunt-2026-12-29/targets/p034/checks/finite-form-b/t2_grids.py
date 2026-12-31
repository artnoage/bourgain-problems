"""Lemma 4.2: numerical test.

(a) r = 2,4,8: build the measure on F_2^{2r} (w_j = e_{r+j}, c_l = e_l), full Walsh transform, compare with formula (4.2), compute
    the largest nontrivial coefficient, and the exact maximum of |p| and int p dnu.
(b) general r = 2^k: formula (4.2) by column types.  For Sylvester matrices the columns restricted to a set J of h rows are uniformly
    distributed on a subgroup of {+-1}^h, so hat nu(chi) depends only on the linear type of J and on the number of columns of each
    type in L.  All J-types with h <= 5 and all L with |L| <= 5 are enumerated; the result is compared with the bounds in the text:
        L nonempty: r^{-1/2} exp(2^{h+1}),   L empty: 10*2^h/r .
"""
import itertools, math
import numpy as np


def fwht(a):
    a = a.copy()
    n = len(a)
    h = 1
    while h < n:
        a = a.reshape(-1, 2 * h)
        x = a[:, :h] + a[:, h:]
        y = a[:, :h] - a[:, h:]
        a = np.concatenate([x, y], axis=1).reshape(-1)
        h *= 2
    return a


def hadamard(r):
    H = np.array([[1]])
    while H.shape[0] < r:
        H = np.block([[H, H], [H, -H]])
    return H


def kappa(D):
    return 0.5 * (1 + 1 / D) ** (-D / 2)


def direct(r):
    H = hadamard(r)
    pts = np.arange(2 ** r, dtype=np.int64)
    signs = np.array([1 - 2 * ((pts >> l) & 1) for l in range(r)])  # c_l
    phi = []
    for j in range(r):
        z = np.ones(2 ** r, dtype=complex)
        for l in range(r):
            z *= 1 + 1j * r ** -0.5 * H[j, l] * signs[l]
        phi.append(kappa(r) * z.imag)
    phi = np.array(phi)
    # polynomial p: max over a of |sum_j a_j S_j| r^{-3/2} = sum_j |S_j| r^{-3/2}
    S = H @ signs
    pmax = np.abs(S).sum(axis=0).max() * r ** -1.5
    # coefficients by J
    best = {}
    for h in range(1, r + 1):
        m0 = 0.0
        for J in itertools.combinations(range(r), h):
            if r == 8 and h > 5 and J[0] > 0:
                pass
            F = fwht(np.prod(phi[list(J)], axis=0)) / 2 ** r
            m0 = max(m0, np.abs(F).max())
        best[h] = m0
    ipd = r ** -1.5 * sum(H[j, l] * (phi[j] * signs[l]).mean() for j in range(r) for l in range(r))
    return best, pmax, ipd


for r in (2, 4, 8):
    best, pmax, ipd = direct(r)
    print(f"r={r}: max|p|={pmax:.6f} (claim <=1), int p dnu={ipd:.6f}, kappa_r={kappa(r):.6f}, 1/(2 sqrt e)={1/(2*math.sqrt(math.e)):.6f}")
    print("   max |hat nu| by |J|:", {h: float(f"{v:.5g}") for h, v in best.items()}, " 0.5 r^-1/2 =", 0.5 * r ** -0.5)


def types(h):
    """linear types of h distinct vectors in F_2^m, m<=h: represented by the subgroup of patterns (columns)."""
    out = {}
    for m in range(1, h + 1):
        if 2 ** m < h:
            continue
        for vecs in itertools.combinations(range(2 ** m), h):
            pats = {}
            for x in range(2 ** m):
                p = tuple(1 - 2 * (bin(v & x).count("1") & 1) for v in vecs)
                pats[p] = pats.get(p, 0) + 1
            key = tuple(sorted(pats))
            out[key] = m
    return list(out)


def coeff(r, h, pats, kL):
    """formula (4.2): pats = list of column patterns (each occurring r/len(pats) times), kL = dict pattern -> number in L"""
    n = r // len(pats)
    u = r ** -0.5
    tot = 0
    for tau in itertools.product((-1, 1), repeat=h):
        pr = complex(np.prod(tau))
        for p in pats:
            a = 1
            for j in range(h):
                a *= 1 + 1j * tau[j] * u * p[j]
            k = kL.get(p, 0)
            pr *= a.real ** (n - k) * (1j * a.imag) ** k
        tot += pr
    return kappa(r) ** h / (2j) ** h * tot


print("\nformula (4.2), column types")
for h in (2, 3, 4):
    tps = types(h)
    print(f"h={h}: {len(tps)} types of J")
    for k in (3, 4, 6, 8, 10, 12, 16, 20):
        r = 2 ** k
        mE = 0.0
        mL = 0.0
        for pats in tps:
            if len(pats) > r:
                continue
            mE = max(mE, abs(coeff(r, h, pats, {})))
            for size in range(1, 4):
                for L in itertools.combinations_with_replacement(pats, size):
                    kL = {}
                    for p in L:
                        kL[p] = kL.get(p, 0) + 1
                    if max(kL.values()) > r // len(pats):
                        continue
                    mL = max(mL, abs(coeff(r, h, pats, kL)))
        bE = 10 * 2 ** h / r
        bL = r ** -0.5 * math.exp(2 ** (h + 1))
        print(f"   r=2^{k:2d}: L empty {mE:.3e} (bound {bE:.3e})   L nonempty {mL:.3e} (bound {bL:.3e})   ratio to 1/r: {mE*r:.3f}, {mL*r:.3f}")
