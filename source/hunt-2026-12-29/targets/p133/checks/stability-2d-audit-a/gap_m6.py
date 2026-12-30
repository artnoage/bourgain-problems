"""Is the constant 0.2765 for m=6 in gap.py a discretisation artefact at the origin? Look at the singular vector."""
import numpy as np
from lin import Lin
from rad import yuk_kernel
L = Lin(Rmax=22.0, p=16, hmax=1.0)
r, n = L.r, L.n
nu = 0.5
for m in (5, 6, 7):
    D = np.eye(2*n) + L.block(yuk_kernel(L.g, np.sqrt(1-nu), m), yuk_kernel(L.g, np.sqrt(1+nu), m))
    w = np.sqrt(L.g.w*L.g.r)*np.exp(-r/8) if hasattr(L.g,'w') else None
    s = np.concatenate([w, w])
    B = (s[:, None]*D)/s[None, :]
    U, S, Vh = np.linalg.svd(B)
    v = np.abs(Vh[-1].reshape(2, n))
    print(m, 'smallest singular values', S[-4:], 'max of singular vector at r =', r[np.argmax(v.max(0))], 'first nodes', r[:3])
    # drop the first panel
    keep = np.concatenate([r > 0.05, r > 0.05])
    S2 = np.linalg.svd(B[np.ix_(keep, keep)], compute_uv=False)
    print('   without r<0.05:', S2[-3:])
