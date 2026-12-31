"""Lemma S2 of the supplement on the 16-disc group (delta~1.25): number of (x,x',x'') with |beta_{xx'}-beta_{xx''}|<=s
against tau^{-3 delta} s^delta log(2/s). phi linear, so h is constant (=1 after a rotation)."""
import numpy as np, math, io, contextlib, re
from scipy.spatial import cKDTree
src=open('l2_test.py').read().split("lin=lambda")[0]
exec(src)
eps0=0.05
for tau in (0.1,0.05,0.025,0.0125):
    X,E=net(tau); a,b,c,d=E[:,0,0],E[:,0,1],E[:,1,0],E[:,1,1]; w=-d/c; n=len(X)
    y=X[n//3]
    ok=np.abs(y-w)>eps0
    p=(a*y+b)/(c*y+d); gp=1/(c*y+d)**2; idx=np.where(ok&(np.abs(p-X)<2*tau*3))[0]
    svals=[s for s in (tau,2*tau,4*tau,8*tau,0.5,1.0) if s<=1]
    cnt=np.zeros(len(svals))
    for x in range(n):
        q=p[idx]; good=np.abs(q-w[x])>eps0
        be=gp[idx][good]/(c[x]*q[good]+d[x])**2/tau**2
        if len(be)==0: continue
        t=cKDTree(np.c_[be.real,be.imag]); cnt+=t.count_neighbors(t,np.array(svals))
    print("tau=%.4f #X=%d  ratio triples/(tau^{-3d}s^d log(2/s)):"%(tau,n),["s=%.3f: %.1f"%(s,k/(tau**(-3*dl)*s**dl*math.log(2/s))) for s,k in zip(svals,cnt)],flush=True)
