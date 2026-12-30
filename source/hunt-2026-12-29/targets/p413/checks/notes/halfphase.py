import numpy as np, sys, time
from numpy.linalg import eigh
lam=float(sys.argv[1]); u=float(sys.argv[2]); phi=float(sys.argv[3]); L=int(sys.argv[4]); th=float(sys.argv[5])
om=(np.sqrt(5)-1)/2
n=np.arange(-L,L+1); d=len(n)
def h(t): 
    M=np.diag(lam*np.cos(2*np.pi*(t+n*om))); 
    return M+np.diag(np.ones(d-1),1)+np.diag(np.ones(d-1),-1)
H=np.kron(h(th),np.eye(d))+np.kron(np.eye(d),h(th+phi))
idx=np.arange(d); H[idx*d+idx,idx*d+idx]+=u
t0=time.time(); E,V=eigh(H)
n1=np.repeat(n,d).astype(float); n2=np.tile(n,d).astype(float)
P=V**2
c1=n1@P; c2=n2@P
s=np.sqrt(((n1**2)@P-c1**2)+((n2**2)@P-c2**2))
print("lam",lam,"u",u,"phi",phi,"L",L,"time",round(time.time()-t0,1))
o=np.argsort(-s)[:40]
print("largest spreads: E-u, spread, weight on diagonal")
diag=(np.abs(n1-n2)<0.5)
for i in o: print("%10.5f %8.3f %6.3f  E=%9.4f"%(E[i]-u,s[i],P[diag,i].sum(),E[i]))
for thr in [0.02,0.05,0.1,0.2,0.5,1,2]:
    m=np.abs(E-u)>=thr
    print("max spread for |E-u|>=%g: %.3f ; number with spread>5: %d"%(thr,s[m].max(),(s[m]>5).sum()))
