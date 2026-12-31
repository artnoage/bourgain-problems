"""Functions for the exact checks of Part 5 (resonant sextuples, random rational forms)."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from collections import defaultdict
import random

def second(t):
    d = len(t[0]); return tuple(sum(x[a] * x[b] for x in t) for a in range(d) for b in range(a, d))
def total(t): return tuple(map(sum, zip(*t)))
def resonant(points):
    cl = defaultdict(list)
    for t in combinations_with_replacement(sorted(points), 3): cl[(total(t), second(t))].append(t)
    for v in cl.values():
        for i in range(len(v)):
            for j in range(i + 1, len(v)): yield v[i], v[j]
def form(d):
    G = [[0] * d for _ in range(d)]
    for a in range(d):
        for b in range(a, d): G[a][b] = G[b][a] = F(random.randint(-50, 50), random.randint(1, 20))
    return G
def bil(G, p, q): return sum(G[a][b] * p[a] * q[b] for a in range(len(p)) for b in range(len(q)))
sub = lambda a, b: tuple(x - y for x, y in zip(a, b))
