"""class Group and theta_conv, taken from capacity.py (own program of the first auditor)"""
import itertools
import numpy as np

class Group:
    def __init__(self, mod):
        self.mod = mod; self.el = list(itertools.product(*[range(n) for n in mod])); self.ix = {e: i for i, e in enumerate(self.el)}
        n = len(self.el); A = np.array(self.el); M = np.array(mod)
        w = np.array([int(np.prod(mod[i + 1:])) for i in range(len(mod))])
        self.n = n; self.w = w
        self.sub = (((A[:, None, :] - A[None, :, :]) % M) * w).sum(2)      # sub[i,j] = index of el i - el j
        self.add = (((A[:, None, :] + A[None, :, :]) % M) * w).sum(2)
        self.neg = self.sub[0]
        self.dbl = self.add[np.arange(n), np.arange(n)]

def theta_conv(G, f, t):
    g = np.zeros(G.n); cur = 0; g += f
    p = f.copy(); q = f.copy()
    for k in range(1, 9):
        p = p[G.sub[:, t]]; q = q[G.add[:, t]]
        g += 2.0 ** (-k * k) * (p + q)
    return g

