"""Lemma 7 on finite abelian groups G (Haar measure = counting measure / |G|).
Checks (b), (c), (d) and the exponential moment inequality used for (d).
q(T) is computed exactly by branch and bound for small sets (via 'all signed subset sums are nonzero').
"""
import itertools, math, sys
import numpy as np

rng = np.random.default_rng(7)


class FiniteAbelian:
    def __init__(self, mods):
        self.mods = tuple(mods)
        self.pts = np.array(list(itertools.product(*[range(m) for m in mods])), dtype=np.int64)
        self.N = len(self.pts)
        self.index = {tuple(p): i for i, p in enumerate(self.pts)}
        # character table chi_g(x) = exp(2 pi i sum g_i x_i / m_i)
        L = np.lcm.reduce(self.mods)
        w = np.array([L // m for m in self.mods])
        self.phase = (self.pts * w) @ self.pts.T % L
        self.tab = np.exp(2j * np.pi * self.phase / L)
        self.add = None

    def neg(self, i):
        return self.index[tuple((-self.pts[i]) % self.mods)]

    def sub(self, i, j):
        return self.index[tuple((self.pts[i] - self.pts[j]) % self.mods)]

    def sum_idx(self, i, j):
        return self.index[tuple((self.pts[i] + self.pts[j]) % self.mods)]


def is_qi_extend(G, diffset, b):
    """diffset = set of all sums sum n_b b, n in {-1,0,1}^B, of a quasi-independent B.
    B u {b} is quasi-independent iff b, -b are not in diffset (then no relation with coefficient +-1 at b)."""
    return b not in diffset and G.neg(b) not in diffset


def extend(G, diffset, b):
    nb = G.neg(b)
    new = set(diffset)
    for d in diffset:
        new.add(G.sum_idx(d, b))
        new.add(G.sum_idx(d, nb))
    return new


def q_exact(G, elems, limit=200000):
    """largest quasi-independent subset, exact branch and bound (returns lower bound if limit is hit)"""
    elems = [e for e in elems if any(G.pts[e])]
    best = 0
    count = 0
    ub_group = math.floor(math.log2(G.N) + 1e-9)  # 2^q <= |G|
    exact = True

    def rec(start, size, diffset):
        nonlocal best, count, exact
        best = max(best, size)
        if best >= ub_group:
            return
        count += 1
        if count > limit:
            exact = False
            return
        for t in range(start, len(elems)):
            if size + (len(elems) - t) <= best:
                return
            if is_qi_extend(G, diffset, elems[t]):
                rec(t + 1, size + 1, extend(G, diffset, elems[t]))
                if best >= ub_group or count > limit:
                    return

    rec(0, 0, {0})
    return best, exact


def random_qi(G, size):
    B, ds = [], {0}
    order = rng.permutation(G.N)
    for e in order:
        if len(B) == size:
            break
        if e != 0 and is_qi_extend(G, ds, e):
            B.append(int(e))
            ds = extend(G, ds, e)
    return B


def lemma7(G, A, deltas, verbose=True):
    n = len(A)
    rho2 = np.mean(np.abs(G.tab[A] - 1) ** 2, axis=0)
    U = rho2 < 1 / 16
    mU = U.mean()
    kap = (G.tab.conj() @ (U / U.sum()))       # hat kappa(gamma) = int conj(gamma) dkappa
    assert abs(kap.imag).max() < 1e-9
    kap = kap.real
    for i in range(G.N):
        assert abs(kap[i] - kap[G.neg(i)]) < 1e-9
    A1 = [a for a in A if kap[a] >= 0.5 - 1e-12]
    assert len(A1) >= 15 / 16 * n - 1e-9
    qA, ex = q_exact(G, A)
    out = [f"|A|={n} q(A)={qA}{'' if ex else '+'} |U|={mU:.4g} log(1/|U|)/q={math.log(1/mU)/qA:.3f} |A1|={len(A1)}"]
    for de in deltas:
        S = [i for i in range(1, G.N) if abs(kap[i]) > de]
        assert len(S) <= de ** -2 / mU + 1e-9
        bound = 8 * de ** -2 * math.log(2 / mU)
        worst = 0
        psis = range(G.N) if G.N <= 300 else rng.choice(G.N, 60, replace=False)
        for psi in psis:
            T = [b for b in range(1, G.N) if abs(kap[G.sub(psi, b)]) > de]
            worst = max(worst, q_exact(G, T, 4000)[0])
        assert worst <= bound
        out.append(f"d={de}: |S|={len(S)}, max_psi q={worst} <= {bound:.1f}")
    if verbose:
        print(f"G={G.mods}", "; ".join(out))
        sys.stdout.flush()


def moments(G, trials):
    """int exp(lam |F|) dx <= 2 exp(2 lam^2 |B|), int exp(t Re F) <= cosh(t)^|B| for quasi-independent B"""
    worst1 = worst2 = 0
    for _ in range(trials):
        B = random_qi(G, rng.integers(1, 1 + int(math.log2(G.N))))
        th = np.exp(2j * np.pi * rng.random(len(B)))
        if rng.random() < 0.3:
            th = np.ones(len(B))
        F = (th[:, None] * G.tab[B]).sum(axis=0)
        for lam in (0.05, 0.1, 0.25, 0.5, 1.0, 2.0):
            worst1 = max(worst1, np.mean(np.exp(lam * abs(F))) / (2 * math.exp(2 * lam ** 2 * len(B))))
            worst2 = max(worst2, np.mean(np.exp(lam * F.real)) / math.cosh(lam) ** len(B))
    print(f"G={G.mods}: max ratio complex moment {worst1:.6f}, max ratio real moment {worst2:.6f}")
    assert worst1 <= 1 + 1e-9 and worst2 <= 1 + 1e-9


if __name__ == "__main__":
    groups = [FiniteAbelian(m) for m in ([97], [128], [2] * 7, [3] * 5, [4, 4, 4], [2, 3, 4, 5], [6, 6, 6])]
    for G in groups:
        moments(G, 300)
    for G in groups:
        for size in (3, 8, 20, 60):
            A = sorted(int(a) for a in rng.choice(np.arange(1, G.N), min(size, G.N - 1), replace=False))
            lemma7(G, A, (0.3, 0.6, 0.9))
        # interval-like and full set
        lemma7(G, list(range(1, min(G.N, 25))), (0.3, 0.6, 0.9))
        lemma7(G, list(range(1, G.N)), (0.3, 0.6, 0.9))
