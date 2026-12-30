"""distribution of the quadrant numbers (i_1,...,i_4) for random coins; search for i_q >= 2"""
import numpy as np, sys, collections, re
from auditlib import *
rng = np.random.default_rng(int(sys.argv[1])); nc = int(sys.argv[2]); cnt = collections.Counter(); ex = []
def quads(K):
    # letters between consecutive N and G phases
    n = K.r; idx = [i for i in range(n) if K.type[i] in 'NG']; out = []
    for a, b in zip(idx, idx[1:]+[idx[0]+n]):
        L = [K.letter[(j+1) % n] for j in range(a, b)]
        out.append((len(L)-2)//2)
    return tuple(out)
for n in range(nc):
    C = haar(rng); K = Coin(C); u = quads(K)
    assert len(u) == 4 and 8+2*sum(u) == K.r, (u, K.word())
    c = max(tuple(u[i:]+u[:i]) for i in range(4)); d = u[::-1]; c = max(c, max(tuple(d[i:]+d[:i]) for i in range(4)))
    cnt[c] += 1
    if max(u) >= 2: ex.append(n)
print(sys.argv[1], dict(cnt), 'examples', ex[:5])
