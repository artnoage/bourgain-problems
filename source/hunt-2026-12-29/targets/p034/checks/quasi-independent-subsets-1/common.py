"""Exact tools for finite families of characters.

A group is given as a tuple `mods` of moduli (0 = copy of Z); an element is a tuple of integers.
A family is a list of elements, repetitions allowed.
"""
from fractions import Fraction
from itertools import product
from math import comb


def norm(mods, x):
    return tuple((c % m) if m else c for c, m in zip(x, mods))


def add(mods, x, y, sign=1):
    return tuple(((a + sign * b) % m) if m else a + sign * b for a, b, m in zip(x, y, mods))


def zero(mods):
    return (0,) * len(mods)


def relation_counts(mods, fam):
    """list c with c[l] = number of m in {-1,0,1}^s, sum m_i chi_i = 0, |m| = l (exact)."""
    table = {zero(mods): {0: 1}}
    for chi in fam:
        new = {}
        for x, d in table.items():
            for eps in (0, 1, -1):
                y = x if eps == 0 else add(mods, x, chi, eps)
                t = new.setdefault(y, {})
                sh = 0 if eps == 0 else 1
                for l, v in d.items():
                    t[l + sh] = t.get(l + sh, 0) + v
        table = new
    d = table.get(zero(mods), {})
    return [d.get(l, 0) for l in range(len(fam) + 1)]


def integral(mods, fam):
    """exact value of int prod (1 + Re chi_i) dx."""
    table = {zero(mods): 1}
    for chi in fam:
        new = {}
        for x, v in table.items():
            new[x] = new.get(x, 0) + 2 * v
            y = add(mods, x, chi)
            new[y] = new.get(y, 0) + v
            y = add(mods, x, chi, -1)
            new[y] = new.get(y, 0) + v
        table = new
    return Fraction(table.get(zero(mods), 0), 2 ** len(fam))


def is_qi(mods, fam):
    """quasi-independent as a family: all 2^s subset sums are different."""
    sums = {zero(mods)}
    for chi in fam:
        shifted = {add(mods, x, chi) for x in sums}
        if shifted & sums:
            return False
        sums |= shifted
    return True


def q_family(mods, fam, upper=None):
    """largest quasi-independent subfamily, exact branch and bound."""
    fam = [f for f in dict.fromkeys(norm(mods, f) for f in fam) if any(f)]
    best = [0, []]

    def rec(i, sums, chosen):
        if len(chosen) > best[0]:
            best[0], best[1] = len(chosen), list(chosen)
        if i == len(fam) or len(chosen) + len(fam) - i <= best[0]:
            return
        if upper is not None and best[0] >= upper:
            return
        chi = fam[i]
        shifted = {add(mods, x, chi) for x in sums}
        if not (shifted & sums):
            rec(i + 1, sums | shifted, chosen + [chi])
        rec(i + 1, sums, chosen)

    rec(0, {zero(mods)}, [])
    return best[0], best[1]


def log_fraction(fr):
    from math import log
    def lg(n):
        b = n.bit_length()
        return log(n >> max(0, b - 1000)) + max(0, b - 1000) * log(2)
    return lg(fr.numerator) - lg(fr.denominator)
