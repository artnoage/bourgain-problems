# Finding F1 (d), combinatorial part: exhaustive test on small examples (evidence only).
# For a finite set D covered by sets D_s (s = scales) such that no J of the D_s cover D, the greedy choice of the report gives
# labels l_1..l_J and different scales s_1..s_J with l_t in D_{s_t} and l_u not in D_{s_t} for t<u.
from itertools import combinations
import random
random.seed(5)
def greedy(D, Ds, J):
    ls, ss, left = [], [], set(D)
    for _ in range(J):
        l = min(left)
        s = next(s for s in range(len(Ds)) if l in Ds[s])
        ls.append(l); ss.append(s); left -= Ds[s]
    return ls, ss
cnt = 0
for _ in range(20000):
    n = random.randint(1, 8); m = random.randint(1, 7)
    D = set(range(n))
    Ds = [set(i for i in D if random.random() < random.choice([.15, .3, .5])) for _ in range(m)]
    if set().union(*Ds) != D: continue
    J = 0
    while J < m and not any(set().union(*c) >= D for c in combinations(Ds, J + 1)): J += 1
    if J == 0: continue
    ls, ss = greedy(D, Ds, J)
    assert len(set(ss)) == J and all(ls[t] in Ds[ss[t]] for t in range(J))
    assert all(ls[u] not in Ds[ss[t]] for t in range(J) for u in range(t + 1, J))
    cnt += 1
print("examples checked:", cnt)
