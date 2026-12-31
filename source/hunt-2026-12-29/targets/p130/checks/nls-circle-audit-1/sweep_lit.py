"""Independent test of (3.5): the recursion P^(j+1) = P^(j) - P^(j)_{S_j} + Delta_j is carried out literally, step by step,
and compared (exactly) with the coefficients of sweep.py, which are built with (3.5)."""
import sys, random
from functools import lru_cache
from fractions import Fraction as Fr
from multiprocessing import Pool
import sweep as S
sys.setrecursionlimit(10000)

@lru_cache(None)
def Pl(j, lam):
    if j == 0:
        return S.P0(lam)
    v = Pl(j - 1, lam)
    if S.shell(lam) == j - 1:
        v = Fr(0)
    return v + Dl(j - 1, lam)

@lru_cache(None)
def Dl(l, lam):
    """n=1 term of (3.4) with G = P^(l) - P^(l)_{S_l}/2 and F = F_l; all splittings of lam"""
    r = len(lam)
    if r < 8:
        return Fr(0)
    F = lambda x: Pl(l, x) / S.D(x) if S.shell(x) == l else Fr(0)
    G = lambda x: Pl(l, x) * (Fr(1, 2) if S.shell(x) == l else 1)
    return sum((S.split(lam, m, G, F) for m in range(6, r - 1, 2)), Fr(0))

def job(a):
    seed, r, cnt = a
    rng = random.Random(seed); n = inS = rec = bad = 0
    for _ in range(cnt):
        lam = S.sample(rng.choice(['pair', 'twopairs', 'closepairs', 'R', 'R', 'Rpair']), r, rng)
        if lam is None: continue
        for f in (S.ad0, S.P0, S.Pj, S.Fj, S.Delta, Pl, Dl):
            if f.cache_info().currsize > 200000: f.cache_clear()
        J = max(S.alljs(lam)) + 1
        x = Pl(J, lam); y = S.Pj(J, lam); n += 1
        if S.shell(lam) is not None:
            inS += 1; rec += x != 0
        bad += x != y
    return n, inS, rec, bad

if __name__ == '__main__':
    with Pool(8) as p:
        for r, cnt in ((8, 250), (10, 12)):
            res = p.map(job, [(77 + k + 100 * r, r, cnt) for k in range(8)])
            print('degree', r, 'monomials %d, in some S_j %d, of these nonzero after the sweep %d, different %d' % tuple(sum(z[i] for z in res) for i in range(4)), flush=True)
