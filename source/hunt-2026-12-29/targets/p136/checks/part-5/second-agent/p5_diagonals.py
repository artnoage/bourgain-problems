"""Which of the six 'diagonal' three-term sums of 1/D_{c,k} vanish?  d=1: all six; d>=2 (points not collinear): exactly the three of one parity.
The three-term identity of Jin and Ma (arXiv:1910.06875, Remark 5) is the case d=1 of one such diagonal."""
from fractions import Fraction as F
from itertools import product, permutations
import random
from p5_identities_core import resonant, form, bil, sub

random.seed(5)
perms = list(permutations(range(3)))
sign = lambda p: 1 if sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3)) % 2 == 0 else -1
def collinear(t):
    d = len(t[0]); u, v = sub(t[1], t[0]), sub(t[2], t[0])
    return all(u[a] * v[b] == u[b] * v[a] for a in range(d) for b in range(d))
for d, r in ((1, 12), (2, 4), (3, 2)):
    stat = {}
    for n, m in resonant(list(product(range(-r, r + 1), repeat=d))):
        G = form(d)
        D = [[bil(G, sub(n[(c + 1) % 3], m[k]), sub(n[(c + 2) % 3], m[k])) for k in range(3)] for c in range(3)]
        if any(x == 0 for w in D for x in w): continue
        z = [p for p in perms if sum(1 / D[c][p[c]] for c in range(3)) == 0]
        key = ("collinear" if collinear(n) and collinear(m) else "not collinear", len(z), "one parity" if len({sign(p) for p in z}) == 1 else "both parities")
        stat[key] = stat.get(key, 0) + 1
    print(f"d={d}:", stat)

# Jin-Ma, Remark 5: Omega_3(a,b,c) = a^2-b^2+c^2-(a-b+c)^2, order K1..K5,K with alternating signs
Om3 = lambda a, b, c: a * a - b * b + c * c - (a - b + c) ** 2
ok = cnt = 0
for n, m in resonant([(a,) for a in range(-12, 13)]):
    for p in permutations(n):
        for q in permutations(m):
            K1, K3, K5 = (x[0] for x in p); K2, K4, K = (x[0] for x in q)
            t = Om3(K1, K2 - K3 + K4, K5), Om3(K1 - K2 + K3, K4, K5), Om3(K1, K2, K3 - K4 + K5)
            cnt += 1; ok += F(1, t[0]) - F(1, t[1]) - F(1, t[2]) == 0
print(f"identity of Jin and Ma, Remark 5: true in {ok} of {cnt} ordered cases with |K_i|<=12")
