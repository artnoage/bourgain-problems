"""[M] 3.1 and Lemma 3.2 with the literal constant 4 Omega, in an example where W_1 is strictly larger than p_1 W_0.
Gamma = Z_4^8 (65536 elements), N=4, Omega=2.  A = (x_1 + 2 Gamma) together with 224 elements spread over the other classes modulo 2 Gamma.
W_1 is determined by enumeration of ALL subspaces of W/2W = F_2^8 (417199 subspaces), and so is W_2 in W_1/2W_1.
Lemma 3.2: F_A(s) by a Fourier transform on the whole group; E_1, E_2 by Monte Carlo (independent sampling, standard errors are printed).
"""
import itertools
import math
import numpy as np

rng = np.random.default_rng(7)
n = 8
L2 = math.log(2)


def subspaces(n):
    """all subspaces of F_2^n as (dim, tuple of reduced basis vectors) with integers as vectors"""
    # reduced echelon forms by recursion on the pivots
    def rec(col, basis):
        # basis: list of rows with pivots > col processed so far (columns col-1 ... 0 still to be decided)
        if col < 0:
            yield tuple(basis)
            return
        # column `col` is not a pivot: every existing row may have an arbitrary entry there
        k = len(basis)
        for bits in range(1 << k):
            yield from rec(col - 1, [b | ((bits >> i & 1) << col) for i, b in enumerate(basis)])
        # column `col` is a pivot of a new row
        yield from rec(col - 1, basis + [1 << col])
    yield from rec(n - 1, [])


def span_list(basis):
    s = [0]
    for b in basis:
        s += [x ^ b for x in s]
    return s


def best_subspace(f, w, need=None):
    """maximise f(U) - w dim U over all subspaces U of F_2^8; returns the maximum, the maximisers, number of subspaces"""
    best, arg, cnt = None, [], 0
    for B in subspaces(n):
        cnt += 1
        v = f[span_list(B)].sum() - w * len(B)
        if best is None or v > best + 1e-9:
            best, arg = v, [B]
        elif v > best - 1e-9:
            arg.append(B)
    return best, arg, cnt


def check_ii(f, w, W1):
    """(ii): for all subspaces U containing W1: f(U)-f(W1) <= w (dim U - dim W1)"""
    s1 = span_list(W1)
    f1 = f[s1].sum()
    c = 0
    worst = -1e9
    for B in subspaces(n):
        sp = span_list(B)
        if len(sp) >= len(s1):
            ss = set(sp)
            if all(b in ss for b in W1):
                c += 1
                if len(B) > len(W1):
                    worst = max(worst, (f[sp].sum() - f1) / (w * (len(B) - len(W1))))
    return c, worst


# elements of Z_4^8 as integer vectors; the class modulo 2 Gamma is the vector mod 2 (bit mask)
pw = 1 << np.arange(n)
allv = np.array(list(itertools.product(range(4), repeat=n)), dtype=np.int64)
cls = ((allv % 2) * pw).sum(axis=1)
x1 = 1
dense = np.flatnonzero(cls == x1)
others = np.concatenate([rng.choice(np.flatnonzero(cls == c), size=1) for c in rng.choice(np.arange(2, 256), size=220, replace=False)])
extra = rng.choice(np.setdiff1d(np.flatnonzero(cls > 1), others), size=4, replace=False)
A = np.concatenate([dense, others, extra])
assert len(set(A.tolist())) == len(A) and not (allv[A] == 0).all(axis=1).any()
d = 16 * L2
K = len(A) / d
Om = 2
w = 4 * Om * K * L2
print("|A| =", len(A), " K =", K, " ratio of <x_1>+2Gamma:", len(dense) / (9 * L2), " (must be <= K)")
f = np.bincount(cls[A], minlength=256).astype(float)
best, arg, cnt = best_subspace(f, w)
print("layer 1: subspaces of W/2W:", cnt, " maximum", best, " maximisers (bases):", arg)
print("  (1.1) for all subgroups U containing 2 Gamma: max |A cap U|/(K log|U|) =", max(f[span_list(B)].sum() / (K * (8 + len(B)) * L2) for B in subspaces(n)))
W1 = arg[0]
c, worst = check_ii(f, w, W1)
print("  (ii) for", c, "subspaces containing W_1: max |A cap (U-W_1)|/(4 Omega K log|U/W_1|) =", worst)
print("  (iii): log|W_1/2W| =", len(W1) * L2, "<= log|W_1|/(4 Omega) =", (8 + len(W1)) * L2 / (4 * Om))
assert W1 == (1,)
# layer 2: W_1 = <x_1> + 2 Gamma (order 2^9), 2W_1 = {0, 2x_1'}: here x_1 = e_1 class; choose the element e_1 = (1,0,...,0)
# W_1/2W_1 = F_2^8 : coordinates: v = c e_1 + 2w  ->  (c mod 2, w_2..w_8 mod 2) ; (2 e_1 is in 2W_1)
inW1 = A[np.isin(cls[A], [0, 1])]
v = allv[inW1]
co = np.zeros((len(inW1), n), dtype=np.int64)
co[:, 0] = v[:, 0] % 2
co[:, 1:] = (v[:, 1:] // 2) % 2
f2 = np.bincount((co * pw).sum(axis=1), minlength=256).astype(float)
print("layer 2: multiplicities of the images in W_1/2W_1:", np.unique(f2[f2 > 0]), " number of images", int((f2 > 0).sum()))
best2, arg2, cnt2 = best_subspace(f2, w)
print("  maximum", best2, " maximisers", arg2, " -> W_2 = 2W_1 (order 2), W_3 = {0}")
assert arg2 == [()]
c2, worst2 = check_ii(f2, w, ())
print("  (ii) max ratio", worst2)
print("  (iv): log|W_2| =", L2, "<= log|W_0|/4 =", 4 * L2)

# Lemma 3.2
ind = np.zeros((4,) * n)
ind[tuple(allv[A].T)] = 1
X = np.fft.fftn(ind).real / K                  # sum_a Re a(x) / K at all points x of the dual group
assert abs(X.max() - d) < 1e-9


def rank_classes(vec, S):
    """incremental basis over F_2 (integers)"""
    b = []
    for x in vec[S]:
        for y in b:
            x = min(x, x ^ y)
        if x:
            b.append(x)
            b.sort(reverse=True)
    return b


def reduce(x, b):
    for y in b:
        x = min(x, x ^ y)
    return x


def Ej(vecs, q, nmc):
    """E_j = sum_a P(abar in span S^a): for a random S (all of E, prob. q) and each a use S minus a"""
    vals = []
    vecs = np.array(vecs)
    for _ in range(nmc):
        S = np.flatnonzero(rng.random(len(vecs)) < q)
        b = []
        for x in vecs[S]:
            x = int(x)
            for y in b:
                x = min(x, x ^ y)
            if x:
                b.append(x)
                b.sort(reverse=True)
        inS = np.zeros(len(vecs), bool)
        inS[S] = True
        cnt = sum(1 for i in np.flatnonzero(~inS) if reduce(int(vecs[i]), b) == 0)
        for i in S:
            bb = []
            for j in S:
                if j != i:
                    x = int(vecs[j])
                    for y in bb:
                        x = min(x, x ^ y)
                    if x:
                        bb.append(x)
                        bb.sort(reverse=True)
            cnt += reduce(int(vecs[i]), bb) == 0
        vals.append(cnt)
    return np.mean(vals), np.std(vals) / math.sqrt(nmc)


lay1 = [int(c) for c in cls[A] if c > 1]                    # images in W/W_1 = F_2^8/<x_1>: forget bit 0
lay1 = [c >> 1 for c in lay1]
lay2 = [int(x) for x in (co * pw).sum(axis=1)]
assert len(lay1) + len(lay2) == len(A) and all(lay1) and all(lay2)
print("Lemma 3.2:  s   F_A(s)   bound   (E_1, E_2)")
for s in (1 / (64 * Om * math.log(4)), 0.05, 0.2, 0.5, 1.0, 2.0, 4.0, 8.0, 15.0, K / 2):
    F = math.log(np.mean(np.exp(s * (X - d)))) + s * d
    q = 2 * s / K
    e1, s1 = Ej(lay1, q, 40)
    e2, s2 = Ej(lay2, q, 40)
    bound = s * s * d / (2 * K) + s / K * (e1 + e2)
    print(f"   {s:.4f}  {F:.6g}  {bound:.6g}   ({e1:.1f}+-{s1:.1f}, {e2:.1f}+-{s2:.1f})")
    assert F <= bound + 3 * s / K * (s1 + s2) + 1e-9
