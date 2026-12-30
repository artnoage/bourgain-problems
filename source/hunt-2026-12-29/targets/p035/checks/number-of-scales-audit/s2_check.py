# Exact enumeration for the second derivation of Theorem 1' (independent labels, repetitions allowed).
# Evidence only.  For all n-tuples (i_1..i_n) in {1..L}^n:
#  (1) P(at least a of the indices k' != kappa have an active label | i_kappa = l) <= C(n-1,a) (m/L)^a, m = number of active labels
#  (2) E[number of repetitions] <= C(n,2)/L
#  (3) (1/n) sum_k t(i_k) <= 1/r + M/n + rep/n for all t: labels -> [0,1] with at most M values > 1/r
from fractions import Fraction as Fr
from itertools import product
from math import comb
import random
random.seed(1)
ok1 = ok2 = ok3 = True
cnt = 0
for L in range(2, 7):
    for n in range(1, 6):
        if L**n > 8000: continue
        tup = list(product(range(L), repeat=n))
        rep = sum(n - len(set(t)) for t in tup)
        ok2 &= Fr(rep, len(tup)) <= Fr(comb(n, 2), L)
        for m in range(0, L + 1):
            for a in range(1, n + 1):
                sub = [t for t in tup if t[0] == L - 1]
                bad = sum(1 for t in sub if sum(1 for j in t[1:] if j < m) >= a)
                ok1 &= Fr(bad, len(sub)) <= comb(n - 1, a) * Fr(m, L)**a
                cnt += 1
        for _ in range(20):
            r = random.randint(1, 5)
            M = random.randint(0, L)
            big = set(random.sample(range(L), M))
            t_ = [Fr(1) if i in big else Fr(1, r) for i in range(L)]
            for t in tup:
                lhs = sum(t_[i] for i in t) / n
                rhs = Fr(1, r) + Fr(M, n) + Fr(n - len(set(t)), n)
                ok3 &= lhs <= rhs
print("cases", cnt, "(1)", ok1, "(2)", ok2, "(3)", ok3)
