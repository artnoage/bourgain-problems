"""Exact enumeration test of (4.7), (4.8): copies J_1..J_{m2} of the later labels."""
import itertools, random
from fractions import Fraction as Fr

rng = random.Random(5)
for trial in range(200):
    nlt, ngt = rng.choice([1, 2, 3]), rng.choice([2, 3])
    m2 = rng.choice([2, 3, 4])
    w = [rng.randint(1, 5) for _ in range(nlt)]; plt = [Fr(x, sum(w)) for x in w]
    w = [rng.randint(1, 5) for _ in range(ngt)]; pgt = [Fr(x, sum(w)) for x in w]
    badlt = [rng.random() < 0.3 for _ in range(nlt)]
    badgt = [rng.random() < 0.4 for _ in range(ngt)]
    G = {(a, b): Fr(rng.randint(0, 9)) for a in range(nlt) for b in range(ngt)}
    glt = sum(p for p, b in zip(plt, badlt) if b)
    ggt = sum(p for p, b in zip(pgt, badgt) if b)
    EG = sum(plt[a] * pgt[b] * G[a, b] for a in range(nlt) for b in range(ngt))
    left = Fr(0); total = Fr(0)
    for JJ in itertools.product(range(ngt), repeat=m2):
        pj = Fr(1)
        for x in JJ:
            pj *= pgt[x]
        r1 = next((r for r in range(m2) if badgt[JJ[r]]), None)
        PL = Fr(0)
        for a in range(nlt):
            for r in range(m2):
                ps = plt[a] * Fr(1, m2)
                inL = badlt[a] or r == r1
                isbad = badlt[a] or badgt[JJ[r]]
                if inL:
                    PL += ps
                inX = (not inL) and isbad
                if inX:
                    left += pj * ps * G[a, JJ[r]]
                    assert any(rr != r and badgt[JJ[rr]] for rr in range(m2))
                total += pj * ps * G[a, JJ[r]]
        assert PL <= glt + Fr(1, m2)                              # (4.7)
    assert total == EG
    assert left <= m2 * ggt * EG                                  # (4.8)
print('(4.7),(4.8) ok')
