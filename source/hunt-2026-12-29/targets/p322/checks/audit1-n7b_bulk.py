"""Test H of n7 in the bulk with enough steps (Lyapunov exponent ~ lam^2/(2(4-E^2)) = 0.0017 at lam=0.1, E=1)."""
import sys
import numpy as np
sys.path.insert(0, '..')
from chk_common import *

rng = np.random.default_rng(4)
lam, E, R, K = 0.1, 1.0, 40000, 15000
hE = Hfun(lam, E, grid=1 << 17, iters=100000)
x0 = np.array([0.5, 1.0, 1.3])
T = np.zeros((4, R))
T[1:] = x0[:, None]
for k in range(K):
    v = lam * rng.choice([-1.0, 1.0], R)
    q = np.floor((T + PI / 2) / PI)
    t0 = T - q * PI
    T = np.arctan2(np.maximum(np.cos(t0), 0), (E - v) * np.cos(t0) - np.sin(t0)) + q * PI
for i in range(3):
    u = T[i + 1] - T[0]
    P = np.mean(u > PI / 2)
    print(f'lam={lam} E={E} x={x0[i]}: h={float(hE(x0[i:i+1])[0]):.4f}  P={P:.4f} +- {np.sqrt(P*(1-P)/R):.4f}  undecided {np.mean(np.sin(u) > 1e-3):.1e}')
