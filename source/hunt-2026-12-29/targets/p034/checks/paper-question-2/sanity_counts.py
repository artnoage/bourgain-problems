"""Count the orders that test_sec4_heavy.py really visits, and check one case by a second program."""
import itertools, math, random, time
from fractions import Fraction
from abgroup import AbGroup
import test_sec4_heavy as T

visited = 0
orig = itertools.permutations
def counting(x):
    global visited
    for pi in orig(x):
        visited += 1
        yield pi
T.itertools.permutations = counting
t0 = time.time()
rng = random.Random(20261231)
sizes = {}
for orders, nmax in [([2,2,2],7),([2,2],7),([3,3],7),([3],6),([5],6),([5,5],6),([2,2,2,2],7),([7],5)]:
    g = AbGroup(orders)
    for _ in range(30):
        n = rng.randint(1, nmax)
        images = [rng.randint(1, g.size-1) for _ in range(n)]
        a = rng.randrange(n)
        T.check_all_orders(g, images, a)
        sizes[n] = sizes.get(n, 0) + 1
print("orders visited:", visited, "expected:", sum(c*math.factorial(n) for n, c in sizes.items()), "families by n:", dict(sorted(sizes.items())), "seconds: %.2f" % (time.time()-t0))
T.itertools.permutations = orig

# independent program: F_2^r as bit masks with Gaussian elimination, no code shared with abgroup.py
def rank_basis(vs):
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return basis
def inspan(basis, v):
    for b in basis:
        v = min(v, v ^ b)
    return v == 0
rng = random.Random(5)
bad = 0
for _ in range(40):
    r = rng.choice([2,3,4]); n = rng.choice([4,5,6,7])
    E = [rng.randint(1, 2**r-1) for _ in range(n)]
    total = 0; seen = set()
    for pi in orig(range(n)):
        k = pi.index(0)
        B = rank_basis([E[i] for i in pi[:k]])
        if inspan(B, E[0]): continue
        B2 = rank_basis([E[i] for i in pi[:k]] + [E[0]])
        for b in range(n):
            if inspan(B2, E[b]) and not inspan(B, E[b]):
                total += 1
                l = list(pi); j = pi.index(b); l[k], l[j] = l[j], l[k]; seen.add(tuple(l))
    bad += total != math.factorial(n) or len(seen) != math.factorial(n)
print("second program over F_2 (bit masks): 40 families, failures (sum = n! and image = all orders):", bad)
