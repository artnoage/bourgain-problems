"""Supplement to identity.py: the exact identity (3.15) for p = 2, K = 2 with J_1 != 0 (floating point; not a proof).
In identity.py the only case with p = 2, K = 2 had J_1 = 0, because all modes of I_1 lay on one side of the cut."""
import contextlib
import io

import numpy as np

import identity as id_

worst, found = 0.0, 0
for seed in range(1, 200):
    id_.rng = np.random.default_rng(seed)
    R, sizes = (1, (2, 3, 3)) if seed % 2 else (2, (2, 3, 4))
    n = 2 * R + 1
    perm = [int(i) for i in id_.rng.permutation(n)]
    sets = [set(perm[:s]) for s in sizes]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        err = id_.run(2, 2, R, 1, 3.0, None, 0.8, sets)
    line = buf.getvalue().strip()
    if "|J_j|=['0'" in line:
        continue
    print(f"seed={seed}", line)
    worst, found = max(worst, err), found + 1
    if found == 8:
        break
print("cases with J_1 != 0:", found, " worst error", worst)
