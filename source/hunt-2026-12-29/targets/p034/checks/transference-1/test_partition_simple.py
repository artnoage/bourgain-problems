"""Second derivation of Corollary 2: one scale, L = 2 w r + 1 with w = r, offsets u = 0,...,L-1.
D^u = numbers with a representation (sum |n_j| <= r) whose support lies in the inner parts [u+Lm+w, u+L(m+1)-w)."""
import itertools, random
from test_corollary2 import Bset, rand_J, rand_digits
random.seed(99)
for r in (1, 2, 3, 4, 5, 6):
    w = r
    L = 2 * w * r + 1
    for _ in range(20000):
        J = rand_J(r, 300)
        good = [u for u in range(L) if all(w <= (j - u) % L < L - w for j in J)]
        assert good
    # all supports inside a window of length 2L (exhaustive for small r)
    if r <= 3:
        for s in range(r + 1):
            for J in itertools.combinations(range(2 * L if r < 3 else L + 5), s):
                assert any(all(w <= (j - u) % L < L - w for j in J) for u in range(L))
    print(f"r={r}: L={L}: an admissible offset always exists")
for q in (2, 3, 5):
    for r in (1, 2):
        w, L = r, 2 * r * r + 1
        assert 4 * r < q ** (2 * w + 1)
        for u in range(L):
            Bs = []
            for m in range(-1, 3):
                pos = range(max(0, u + L * m + w), max(0, u + L * (m + 1) - w))
                Bs.append(sorted(Bset(q, r, pos)))
            acc = 0
            for m, B in zip(range(-1, 3), Bs):
                md = min((y - x for x, y in zip(B, B[1:])), default=None)
                if md is not None:
                    assert acc < md
                acc += B[-1] - B[0]
            tot = 1
            for B in Bs:
                tot *= len(B)
            if tot < 3e6:
                S = set(map(sum, itertools.product(*Bs)))
                assert len(S) == tot
        print(f"q={q} r={r}: L={L}, w={w}: blocks form a free system for all offsets (exact check on 4 blocks)")
