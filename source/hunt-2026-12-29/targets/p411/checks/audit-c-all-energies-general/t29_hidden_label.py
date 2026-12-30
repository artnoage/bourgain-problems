# Label relation for the candidate of the hidden case (a constant, v not reflection symmetric), omega=0.03266057...
import numpy as np, time
from scipy.linalg import eigh_tridiagonal
f=np.load('irr_0.032661_80.npz'); c=f['c']; b=f['b']; om=float(f['om'])
K=[k for k in range(1,36) if c[k-1]!=0 or b[k-1]!=0]
v=lambda x: sum(2*c[k-1]*np.cos(2*np.pi*k*x)+2*b[k-1]*np.sin(2*np.pi*k*x) for k in K)
dv=lambda x: sum(2*np.pi*k*(-2*c[k-1]*np.sin(2*np.pi*k*x)+2*b[k-1]*np.cos(2*np.pi*k*x)) for k in K)
x0=0.31415926; NB=2500; n=np.arange(-NB,NB+1); E,V=eigh_tridiagonal(v(np.modf(x0+n*om)[0]),np.ones(2*NB))
nc=n[np.argmax(np.abs(V),axis=0)]; g=(dv(np.modf(x0+n*om)[0])[:,None]*V**2).sum(0)
sel=np.abs(nc)<=NB-300; E=E[sel]; nc=nc[sel]; g=g[sel]; print("pairs",len(E))
NL=3000000; r=np.ones(len(E)); cnt=np.zeros(len(E))
for st in range(0,NL,100000):
    vs=v(np.modf(0.1234567+np.arange(st,st+100000)*om)[0])
    for w in vs:
        r=(E-w)-1/r; cnt+=(r<0)
ids=1-cnt/NL
frac=lambda t: t-np.round(t)
J=np.arange(-40,41); sg=np.sign(g)
for s in (1,-1):
    I=np.where(sg==s)[0]; rr=frac(x0+nc[I]*om-s*(ids[I]-1)/2)
    best=None
    for c0 in rr[:60]:
        dd=np.abs(frac(rr[:,None]-c0-J[None,:]*om)); mm=dd.min(1); q=np.median(mm)
        if best is None or q<best[0]: best=(q,c0,mm,J[dd.argmin(1)])
    q,c0,mm,jj=best
    cc=c0+np.median(frac(rr-c0-jj*om)); mm=np.abs(frac(rr-cc-jj*om))
    kk=[(j,frac(cc+j*om)) for j in range(-40,41)]; jb=min(kk,key=lambda t:abs(t[1]))
    print("type",s,"number",len(I),"constant c_s =",cc,"-> nearest to 0 mod om Z+Z:",jb,"| error median %.1e, 90%% %.1e, 99%% %.1e, max %.1e"%(np.median(mm),np.quantile(mm,.9),np.quantile(mm,.99),mm.max()),"max|j|",np.abs(jj).max(),"min|g|",np.abs(g[I]).min())
    bad=I[mm>1e-5]; gap=np.array([np.sort(np.abs(E-E[i]))[1] for i in bad]) if len(bad) else np.array([0.])
    allgap=np.array([np.sort(np.abs(E-E[i]))[1] for i in I])
    print("   fraction with error >1e-5: %.4f, >1e-6: %.4f; distance to the next eigenvalue for these: median %.1e, max %.1e; for all of this type: median %.1e; |g| for these: median %.1e, max %.1e; for all: median %.1e"%((mm>1e-5).mean(),(mm>2e-6).mean(),np.median(gap),gap.max(),np.median(allgap),np.median(np.abs(g[bad])),np.abs(g[bad]).max(),np.median(np.abs(g[I]))))
