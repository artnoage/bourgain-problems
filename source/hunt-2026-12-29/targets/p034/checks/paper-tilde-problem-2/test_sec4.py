"""Lemma 4.1 on finite abelian groups: (b), (c), (d) with psi != 0, and the exponential moment in the proof of (d).
The proofs of (c) and (d) work for every set U = -U of positive measure; so they are also tested for other sets U.
Finite groups Z_{N1} x ... x Z_{Nr}; characters and points are both indexed by the same tuples."""
import itertools
import math

import numpy as np

rng = np.random.default_rng(41)


def group(Ns):
    pts = np.array(list(itertools.product(*[range(n) for n in Ns])), dtype=np.int64)
    return pts, np.array(Ns, dtype=np.int64)


def index(v, Ns):
    v = np.mod(v, Ns)
    i = 0
    for k in range(len(Ns)):
        i = i * Ns[k] + v[..., k]
    return i


def chars(pts, Ns, cs):
    return np.exp(2j * np.pi * ((pts / Ns) @ np.asarray(cs).T))        # points x characters


def quasi_independent(B, Ns):
    """exact: no relation with coefficients -1,0,1 (set of all 3^|B| sums, built up step by step)"""
    zero = tuple([0] * len(Ns))
    sums = {zero}
    for b in B:
        b = tuple(int(x) % int(n) for x, n in zip(b, Ns))
        mb = tuple((-x) % int(n) for x, n in zip(b, Ns))
        if b in sums or mb in sums:                                    # +-b is a sum of the others
            return False
        new = set(sums)
        for s in sums:
            new.add(tuple((x + y) % int(n) for x, y, n in zip(s, b, Ns)))
            new.add(tuple((x + y) % int(n) for x, y, n in zip(s, mb, Ns)))
        sums = new
    return True


def greedy_quasi(B, Ns):
    """a maximal quasi-independent subset (lower bound for q)"""
    zero = tuple([0] * len(Ns))
    sums = {zero}
    out = []
    for b in B:
        b = tuple(int(x) % int(n) for x, n in zip(b, Ns))
        mb = tuple((-x) % int(n) for x, n in zip(b, Ns))
        if b in sums or mb in sums:
            continue
        new = set(sums)
        for s in sums:
            new.add(tuple((x + y) % int(n) for x, y, n in zip(s, b, Ns)))
            new.add(tuple((x + y) % int(n) for x, y, n in zip(s, mb, Ns)))
        sums = new
        out.append(b)
        if len(sums) > 400000:
            break
    return out


worst_b = worst_c = worst_d = worst_m = 0.
cases = 0
nontriv = 0
for Ns in [(5040,), (1009,), (2,) * 10, (3,) * 6, (4, 4, 4, 4), (2, 3, 8, 25), (2, 2, 2, 125), (12, 12, 12), (2048,)]:
    pts, NN = group(Ns)
    G = len(pts)
    for trial in range(14):
        k = int(rng.integers(1, 7)) if trial < 9 else int(rng.integers(8, 40))
        A = pts[rng.choice(np.arange(1, G), size=k, replace=False)]
        if trial % 3 == 0 and len(Ns) == 1:
            A = np.arange(1, k + 1)[:, None]
        V = chars(pts, NN, A)
        rho2 = np.round((np.abs(V - 1) ** 2).mean(1), 11)                     # rounding: ties x, -x are treated equally
        if trial % 2 == 0:
            U = rho2 < 1 / 16
            ball = True
        else:                                                           # another symmetric set
            thr = np.quantile(rho2, rng.uniform(.001, .3))
            U = rho2 <= thr + 1e-8
            ball = False
        mU = U.mean()
        # kappa^ by the FFT on the group
        ind = (U / U.sum()).reshape(Ns)
        khat = np.fft.fftn(ind).reshape(-1)
        assert np.abs(khat.imag).max() < 1e-9                          # real
        khat = khat.real
        assert np.abs(khat - khat[index(-pts, NN)]).max() < 1e-9       # even
        if ball:
            kA = khat[index(A, NN)]
            assert (1 - kA).mean() <= 1 / 32 + 1e-12
            worst_b = max(worst_b, (1 - kA).mean() * 32)
            assert (kA >= .5).sum() >= 15 / 16 * k
        for delta in (.03, .1, .3, .6):
            S = np.where(np.abs(khat) > delta)[0]
            S = S[S != 0]
            assert len(S) <= delta ** -2 / mU + 1e-9
            worst_c = max(worst_c, len(S) * delta ** 2 * mU)
            for psi_i in [0] + list(rng.integers(0, G, size=2)) + list(rng.choice(S, size=min(2, len(S)), replace=False) if len(S) else []):
                psi = pts[psi_i]
                cand = np.where(np.abs(khat[index(psi - pts, NN)]) > delta)[0]
                rng.shuffle(cand)
                B = greedy_quasi(pts[cand[:3000]], NN)
                bound = 8 / delta ** 2 * math.log(2 / mU)
                assert len(B) <= bound
                worst_d = max(worst_d, len(B) / bound)
                cases += 1
                nontriv += psi_i != 0 and len(B) > 1
                if len(B):                                              # exponential moment for this B
                    b = np.array(B)
                    F = chars(pts, NN, b) @ np.exp(2j * np.pi * rng.random(len(B)))
                    for lam in (delta / 4, .5, 1.):
                        lhs = np.exp(lam * np.abs(F)).mean()
                        rhs = 2 * math.exp(2 * lam ** 2 * len(B))
                        assert lhs <= rhs
                        worst_m = max(worst_m, lhs / rhs)
print("cases", cases, " of them with psi != 0 and |B| > 1:", nontriv)
print("largest ratio in (b) %.3f, (c) %.3f, (d) %.3f, moment %.3f   (all must be <= 1)" % (worst_b, worst_c, worst_d, worst_m))
