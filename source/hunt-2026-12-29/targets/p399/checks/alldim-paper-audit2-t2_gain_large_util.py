import numpy as np
def ring_cells(center, side, L, c0, r, fac):
    s = side/L
    g = (np.arange(L)+.5)*s-side/2
    out = []
    for i in range(L):
        x = center[0]+g[i]; y = center[1]+g
        d = abs(np.hypot(x-c0[0], y-c0[1])-r)
        k = np.nonzero(d <= fac*s)[0]
        if len(k): out.append(np.stack([np.full(len(k), x), y[k]], 1))
    return np.concatenate(out), s

