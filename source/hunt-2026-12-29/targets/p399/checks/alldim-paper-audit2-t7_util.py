import numpy as np
from numpy.polynomial import legendre as Lg
def leg_table(t, p, order):
    out = []
    for r in range(p):
        c = np.zeros(p); c[r] = 1
        out.append([Lg.legval(t, Lg.legder(c, k) if k else c) for k in range(order+1)])
    return np.array(out)
