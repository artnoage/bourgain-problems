"""Test 6: near-resonant phases in the symmetric example A': x=(c_r - j0 w + delta)/2, j0=17. (R): x in T(m1) only if delta >= exp(-m1^{2 kappa}).
All slopes vanish at delta=0 (v' is odd about the reflection point and the eigenfunctions are even or odd)."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from common import *
pot=POT_A2; R=400; j0=17
n=np.arange(-R,R+1)
for delta in (0.0,1e-9,1e-7,1e-5,1e-3,1e-1):
    x=(0.0-j0*OMEGA+delta)/2
    ev,U=eigh_tridiagonal(pot.v(x+n*OMEGA),np.ones(2*R))
    cen=n[np.argmax(np.abs(U),axis=0)]
    g=(pot.dv(x+n*OMEGA)[:,None]*U**2).sum(axis=0)
    out=[]
    for k in (20,60,200):
        ii=np.abs(cen)<=k
        out.append("k=%d: min|g|=%.2e, min|g|/delta=%.2e, max|g|=%.1f"%(k,np.abs(g[ii]).min(),np.abs(g[ii]).min()/max(delta,1e-300),np.abs(g[ii]).max()))
    # second maximum near the mirror site j0-n?
    print("delta=%.0e "%delta,"; ".join(out))
