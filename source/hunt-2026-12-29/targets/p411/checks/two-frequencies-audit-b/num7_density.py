"""density of not fairly M-good sites in Q_40(0) for growing M; theta2 = theta1+1/2, E = 0, U = 0"""
import numpy as np
from multiprocessing import Pool
from num5_LD import g, s2
from num6_count_bad_sites import count
if __name__ == "__main__":
    L = 40
    for M in (4, 6, 8, 10, 12, 14):
        for nm, w in (("independent", (g, s2)), ("equal", (g, g))):
            jobs = [(M, L, w, (.137, .637), 0., 0., range(-L + k, L + 1, 24)) for k in range(24)]
            with Pool(7) as p: B = np.array(sum(p.map(count, jobs, chunksize=1), [])).reshape(-1, 2)
            print(f"L=40 M={M:2d} {nm:12s}: bad sites {len(B):5d} of {(2*L+1)**2}, on the diagonal {int(np.sum(B[:,0]==B[:,1])):3d} of 81", flush=True)
