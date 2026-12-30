"""Trend of the quotient LHS/beta'^((q-1)/2) of break_lemma41.py when the number of caps or of active scales is increased.
Usage: python3 break_lemma41_scales.py q kind [N seed seed ...]
kind = cluster: one cluster (9 caps, spacing 1e-6) with satellites at J = 2, 4, 8, 12, 16 dyadic scales, mass 1/J per scale;
kind = line:    lines along e_j with 128, 512, 2048, 4096 caps;
kind = lattice: N x N lattices, N = 8, 16, 32, 64.
Several seeds, to see the size of the Monte Carlo error. Observations only; see break_lemma41.py for the model."""
import sys
import numpy as np
import break_lemma41 as T

q, kind = float(sys.argv[1]), sys.argv[2]
sizes = {'cluster': (2, 4, 8, 12, 16), 'line': (128, 512, 2048, 4096), 'lattice': (8, 16, 32, 64)}[kind]
if len(sys.argv) > 3:
    sizes = (int(sys.argv[3]),)
for N in sizes:
    if kind == 'cluster':
        C, A = [T.lattice(3) * 1e-6], [np.full(9, np.sqrt(.5 / 9))]
        for k in range(N):
            d = 4e-6 * 2. ** (k + 1)
            C.append(np.array([[0, d], [d / 3, d]])); A.append(np.full(2, np.sqrt(.25 / N)))
        c, a = np.concatenate(C), np.concatenate(A)
    elif kind == 'line':
        t = (np.arange(N) / N - .5) * .4; c, a = np.column_stack([0 * t, t]), np.ones(N)
    else:
        c = T.lattice(N) * (.4 / N); a = np.ones(len(c))
    for seed in [int(x) for x in sys.argv[4:]] or {'cluster': (1, 2, 3, 4)}.get(kind, (1, 2) if len(c) < 4000 else (1,)):
        print(T.test((f'{kind} {N}, seed {seed}', c, a, q, seed)), flush=True)
print('finished')
