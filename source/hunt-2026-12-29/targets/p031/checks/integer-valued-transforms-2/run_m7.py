import time, numpy as np
from moment_mechanism import freqs, solve, grid
for kind in ('alt', 'end'):
    m = 7; A, F = freqs(kind, m); A = np.array(A)[:, 1:]; t0 = time.time()
    c, val, st = solve(A, F, grid(5, m-1))
    sup = 0
    for sh in (0, .5):
        X = grid(10, m-1, sh)
        for B in np.array_split(X, 10): sup = max(sup, abs(np.exp(1j*(B@A.T))@c).max())
    print(f"{kind} m={m}: frequencies {len(A)}, N_m <= {val:.4f}, numerically >= {val/sup:.4f}  ({st}, {time.time()-t0:.1f} s)", flush=True)
