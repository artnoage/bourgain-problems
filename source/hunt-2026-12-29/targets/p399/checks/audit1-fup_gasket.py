# Norm of 1_X B 1_X, X=Lambda(h), for the limit set of the tetrahedron reflection group (infinitely many round circles in Lambda).
import numpy as np, pickle, sys, time
from scipy.sparse.linalg import svds, LinearOperator
m=int(sys.argv[1]); circ,cen,rad=pickle.load(open(f'tetra_m{m}.pkl','rb'))
sgn=circ[:,2]-circ[:,3]   # <0: bounded disc, >0: exterior
def inX(P,h):
    ok=np.ones(len(P),bool)
    for c,r,s in zip(cen[rad>h/2],rad[rad>h/2],sgn[rad>h/2]):
        d=np.hypot(P[:,0]-c[0],P[:,1]-c[1])
        if s<0: ok&=~(d<r-h)
        else: ok&=~(d>r+h)
    return ok
rng=np.random.default_rng(0)
def window(x0,R,h):
    g=np.arange(-R,R,h)+h/2
    A,B=np.meshgrid(g,g); P=np.c_[A.ravel(),B.ravel()]; P=P[np.hypot(P[:,0],P[:,1])<R]+x0
    return P[inX(P,h)]
# choose windows centred at points of Lambda (points on circles), at distance ~1.2
big=np.argsort(-rad)[:12]
def pt(i,phi): return cen[i]+rad[i]*np.array([np.cos(phi),np.sin(phi)])
pairs=[]
tries=0
while len(pairs)<4:
    i,j=rng.integers(12,size=2); a,b=rng.random(2)*2*np.pi; x0=pt(big[i],a); y0=pt(big[j],b)
    if np.abs(x0).max()<1.6 and np.abs(y0).max()<1.6 and 1.1<np.linalg.norm(x0-y0)<1.5: pairs.append((x0,y0))
Rw=0.3
for (x0,y0) in pairs:
    prev=None; line=[]
    for k in [4,5,6,7,8]:
        h=2.0**(-k); T=2/h
        X=window(x0,Rw,h); Y=window(y0,Rw,h)
        if len(X)==0 or len(Y)==0: line.append((k,0)); continue
        xc=X[:,0]+1j*X[:,1]; yc=Y[:,0]+1j*Y[:,1]
        K=np.exp(1j*T*np.log(np.abs(xc[:,None]-yc[None,:]))).astype(np.complex64)
        # power iteration for the norm
        v=rng.normal(size=len(yc))+1j*rng.normal(size=len(yc)); v/=np.linalg.norm(v); s=0
        for it in range(60):
            u=K@v; w=K.conj().T@u; s2=np.sqrt(np.linalg.norm(w)); v=w/np.linalg.norm(w)
            if abs(s2-s)<1e-4*s2: break
            s=s2
        nrm=s2*h/(2*np.pi)
        line.append((k,len(X),len(Y),round(float(nrm),4), None if prev is None else round(float(np.log2(prev/nrm)),3))); prev=nrm
    print('m=',m,'x0',np.round(x0,2),'y0',np.round(y0,2)); 
    for l in line: print('    h=2^-%d  |X|=%s |Y|=%s  norm=%s  local exponent=%s'%l if len(l)==5 else l)
