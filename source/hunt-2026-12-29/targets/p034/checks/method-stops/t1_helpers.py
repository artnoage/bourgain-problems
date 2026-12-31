"""Lemma 1 (subset sums) and the procedure of Proposition 3, brute force in small groups.
Exact integer arithmetic. Group = Z^a x Z/m_1 x ...; modulus 0 stands for a factor Z."""
import itertools, math, random, sys, time

random.seed(20261231)

def red(v, mods):
    return tuple((x % m) if m else x for x, m in zip(v, mods))

def add(u, v, mods):
    return red([a + b for a, b in zip(u, v)], mods)

def quasi_independent(ys, mods):
    """no nontrivial relation with coefficients -1,0,1 (family, repetitions count)"""
    zero = tuple(0 for _ in mods)
    half = len(ys) // 2
    def sums(part):
        d = {zero: 1}
        for y in part:
            n = {}
            ny = red([-t for t in y], mods)
            for z, c in d.items():
                for w in (z, add(z, y, mods), add(z, ny, mods)):
                    n[w] = n.get(w, 0) + c
            d = n
        return d
    a, b = sums(ys[:half]), sums(ys[half:])
    cnt = 0
    for z, c in a.items():
        cnt += c * b.get(red([-t for t in z], mods), 0)
        if cnt > 1:
            return False
    return cnt == 1

def qmax(ys, mods):
    """largest size of a subfamily without relations"""
    best = 0
    n = len(ys)
    # quasi-independence is hereditary: depth first search
    def rec(i, cur):
        nonlocal best
        best = max(best, len(cur))
        if i == n or len(cur) + n - i <= best:
            return
        new = cur + [ys[i]]
        if quasi_independent(new, mods):
            rec(i + 1, new)
        rec(i + 1, cur)
    rec(0, [])
    return best

