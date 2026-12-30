"""Lemma 5: min over l of |l.lambda| w^varsigma (1+R)^q on boxes; all l with |l| in {2,4}, sum l = 0, up to translation in a window."""
import numpy as np, itertools, sys
from test_lemma4_core import LamF
rng = np.random.default_rng(3)

def patterns(d, R):
    """all l (up to sign and translation) with |l|<=4, sum 0, supp of diameter <= R (sup norm)"""
    pts = [p for p in itertools.product(range(-R, R + 1), repeat=d)]
    zero = (0,) * d
    res = set()
    def canon(l):
        items = sorted((p, c) for p, c in l.items() if c)
        if not items: return None
        base = items[0][0]
        it = tuple((tuple(a - b for a, b in zip(p, base)), c) for p, c in items)
        if it[0][1] < 0: it = tuple((p, -c) for p, c in it)
        return it
    def diam(l):
        P = [p for p, c in l.items() if c]
        return max(max(abs(a - b) for a, b in zip(p, q)) for p in P for q in P)
    for p in pts:
        l = {zero: 1}; l[p] = l.get(p, 0) - 1
        c = canon(l)
        if c: res.add(c)
        # i + i' - k - k'
    for p in pts:                                   # i=0, i'=p
        for k in pts:
            for k2 in pts:
                if k2 < k: continue
                l = {}
                for q, s in ((zero, 1), (p, 1), (k, -1), (k2, -1)):
                    l[q] = l.get(q, 0) + s
                l = {q: c for q, c in l.items() if c}
                if not l or diam(l) > R: continue
                res.add(canon(l))
    return [r for r in res if r]

cases = [(1, 0.05, [(np.sqrt(5) - 1) / 2], 20000, 6), (1, -0.05, [np.sqrt(2) - 1], 20000, 6), (1, 0.12, [np.e - 2], 20000, 6),
         (2, 0.05, [np.sqrt(2) - 1, np.sqrt(3) - 1], 120, 2), (2, -0.05, [(np.sqrt(5) - 1) / 2, np.sqrt(2) - 1], 120, 2)]
for d, eps, al, L, R in cases:
    F = LamF(d, eps); al = np.array(al)
    pats = patterns(d, R)
    print(f"--- d={d} eps={eps} alpha={al}: {len(pats)} patterns with diam <= {R}, box |j|<={L}")
    for tr in range(4):
        th = rng.random()
        ax = np.arange(-L - R, L + R + 1)
        g = np.meshgrid(*([ax] * d), indexing='ij')
        phase = th + sum(a * x for a, x in zip(al, g))
        lam = np.tan(np.pi * (phase + F.de(phase)))
        w = np.maximum(1, np.max(np.abs(np.array(g)), axis=0)).astype(float)
        best = {}
        shells = [2 ** i for i in range(0, int(np.log2(L)) + 1)]
        m2 = np.full(len(shells), np.inf)          # min over dyadic shells of |l.lambda|
        zero_hits = 0
        for pat in pats:
            v = 0
            for p, c in pat:
                v = v + c * np.roll(lam, tuple(-a for a in p), axis=tuple(range(d)))
            v = np.abs(v)
            core = tuple(slice(R, -R) for _ in range(d))
            vv = v[core].ravel(); ww = w[core].ravel()
            for i, s in enumerate(shells):
                sel = (ww >= s) & (ww < 2 * s)
                if sel.any(): m2[i] = min(m2[i], vv[sel].min())
        print("  theta=%.4f  shells |j|~2^i: min|l.lambda| * 2^(i d): " % th + " ".join(f"{m * s ** d:.2g}" for m, s in zip(m2, shells)))
        print("                    min|l.lambda| * 2^(2 i d): " + " ".join(f"{m * s ** (2 * d):.2g}" for m, s in zip(m2, shells)))
        sys.stdout.flush()
