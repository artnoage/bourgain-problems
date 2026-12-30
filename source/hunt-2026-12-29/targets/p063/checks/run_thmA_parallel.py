import os
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, sys, io, contextlib
from multiprocessing import Pool
import check_thmA as T
def job(args):
    kind, a, Q, seed = args
    T.rng = np.random.default_rng(seed); rng = T.rng
    M = 128; y = (np.arange(M)+.5)/M
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        if kind == 'c0': T.run(f"chirp Q={Q}, phi=0", np.exp(2j*np.pi*Q*y**2), 0*y, a, 2*Q)
        if kind == 'cr': T.run(f"chirp Q={Q}, phi random", np.exp(2j*np.pi*Q*y**2), rng.random(M), a, 2*Q)
        if kind == 'dg':
            u = np.repeat(np.exp(2j*np.pi*rng.random(Q)), M//Q); phi = np.repeat(rng.random(8), M//8)
            T.run(f"random u on {Q} cells, phi on 8 cells", u, phi, a, 2*Q)
    return buf.getvalue()
jobs = []
for a in (2., -1., 0.5, 1.2, 0.8, 0.2, 1.0, 0.0):
    for Q in (4, 8, 16):
        jobs += [('c0', a, Q, 1), ('cr', a, Q, 2), ('dg', a, Q, 3)]
with Pool(8) as p:
    for r in p.imap(job, jobs): print(r, end='', flush=True)
