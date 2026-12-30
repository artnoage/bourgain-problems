# relation sets for two particles: fraction of t in [0,1] with min |e_i(x0+t)+f_j(y0+mu t)-E|<=exp(-A),
# e_i, f_j local eigenvalues with centre within 2 sites of 0 (v1=v2=2 lam cos 2 pi x)
import numpy as np, warnings; warnings.filterwarnings("ignore")
from test_bw2_fn import loc, lam
v=lambda x:2*lam*np.cos(2*np.pi*x)
N=20000; t=(np.arange(N)+0.5)/N
As=[3,6,9,12,15,20,25]
def frac(x0,y0,mu,E):
    out=np.zeros(len(As))
    for ch in np.array_split(t,20):
        a=loc(v,x0+ch,c=2); b=loc(v,y0+mu*ch,c=2)
        d=np.nanmin(np.nanmin(np.abs(a[:,:,None]+b[:,None,:]-E),axis=2),axis=1)
        for i,A in enumerate(As): out[i]+=np.nansum(d<=np.exp(-A))
    return out/N
for lab,x0,y0,mu,E in [("mirror line, E=0",0,0.5,1,0.0),("mirror line, E=1e-3",0,0.5,1,1e-3),("mirror line, E=1e-6",0,0.5,1,1e-6),
    ("reflected line mu=-1, E=0",0,0.5,-1,0.0),("random line mu=1, E=0",0.123,0.377,1,0.0),("mu=0.5, E=0",0.123,0.377,0.5,0.0),("mu=0, E=0",0.123,0.377,0.0,0.0),
    ("mirror line shifted by 1e-4, E=0",0,0.5001,1,0.0),("edge of spectrum mu=1, E=2 max",0.0,0.0,1,None)]:
    if E is None:
        a=loc(v,np.array([0.0]),c=0); E=2*np.nanmax(a)
    print("%-36s"%lab," A=",As,frac(x0,y0,mu,E),flush=True)
