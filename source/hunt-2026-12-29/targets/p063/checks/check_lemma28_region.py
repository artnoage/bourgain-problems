# Lemma 2.8 (ii): if max(|xi'|,|eta'|,|zeta'|) > Q and |n'| <= c_a Q then all three offsets are > c_a Q (exact rational test, random)
from fractions import Fraction as Fr
import random
random.seed(1)
bad = 0; tests = 0; worst = {}
for a in [Fr(2), Fr(-1), Fr(1,2), Fr(1,100), Fr(99,100), Fr(101,100), Fr(-1,100), Fr(50), Fr(-50), Fr(3,2), Fr(1,3)]:
    m = min(Fr(1), abs(a), abs(a-1)); M = max(Fr(1), abs(a), abs(a-1)); c = m/(4*M); mn = None
    for _ in range(40000):
        # parametrise by xi', n'
        n = Fr(random.randint(-10**6, 10**6), 10**6)*c
        xi = Fr(random.randint(-10**6, 10**6), 10**6)*random.choice([1, 2, 5, Fr(1,2)])*max(1, 2/m) if random.random() < .5 else Fr(random.randint(-10**6,10**6), 10**6)*Fr(3)
        eta = n-a*xi; ze = -xi-eta
        assert ze == (a-1)*xi-n
        if max(abs(xi), abs(eta), abs(ze)) > 1:
            tests += 1
            r = min(abs(xi), abs(eta), abs(ze))/c
            mn = r if mn is None else min(mn, r)
            if r <= 1: bad += 1
    worst[str(a)] = float(mn)
print("tests", tests, "violations", bad, "min offset/(c_a Q) per slope (proof gives >= 2):", worst)
