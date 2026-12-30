import numpy as np, sys
from scipy.linalg import eigvalsh_tridiagonal
from common import *
pot=POT_A2
ev = eigvalsh_tridiagonal(pot.v(0.1234567 + OMEGA * np.arange(4181)), np.ones(4180))
gaps = np.diff(ev); keep = np.r_[True, gaps < 0.03] | np.r_[gaps < 0.03, True]
S = ev[keep]
r=2.05; worst=0; n=0
for re in np.arange(S[0]-r,S[-1]+r+1e-9,0.1):
    for im in np.arange(0,r+1e-9,0.1):
        e=re+1j*im
        if np.abs(S-e).min()<=r:
            L1=green_avg(pot,e,0.24,nx=256,nit=60)[1]; L2=green_avg(pot,e,0.27,nx=256,nit=60)[1]
            worst=max(worst,abs((L2-L1)/0.03/2/np.pi-1)); n+=1
print("A1 for", pot.name, ": largest gap %.4f, r=%.2f, %d energies, max |slope/2pi-1| on [0.24,0.27] = %.1e"%(np.diff(S).max(),r,n,worst))
