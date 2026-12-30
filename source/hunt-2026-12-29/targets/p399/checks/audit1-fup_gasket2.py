# as fup_gasket.py, but to smaller h, with blockwise matrix-vector products (complex64, multi-threaded BLAS)
import numpy as np, pickle, sys, time
m=int(sys.argv[1]); kmax=int(sys.argv[2]); Rw=float(sys.argv[3]); npairs=int(sys.argv[4])
circ,cen,rad=pickle.load(open(f'tetra_fast_m{m}.pkl','rb')); sgn=circ[:,2]-circ[:,3]
rng=np.random.default_rng(0)
def inX(P,h,x0):
    ok=np.ones(len(P),bool)
    s=(rad>h/2)&((sgn>0)|(np.hypot(cen[:,0]-x0[0],cen[:,1]-x0[1])<rad+Rw+h))
    for c,r,g in zip(cen[s],rad[s],sgn[s]):
        if g<0:
            if r<=h: continue
            # only local points
            d2=(P[:,0]-c[0])**2+(P[:,1]-c[1])**2; ok&=~(d2<(r-h)**2)
        else:
            d2=(P[:,0]-c[0])**2+(P[:,1]-c[1])**2; ok&=~(d2>(r+h)**2)
        if ok.sum()<0.5*len(ok): P=P[ok]; ok=np.ones(len(P),bool); 
    return P[ok]
def window(x0,h):
    g=np.arange(-Rw,Rw,h)+h/2; A,B=np.meshgrid(g,g); P=np.c_[A.ravel(),B.ravel()]; P=P[np.hypot(P[:,0],P[:,1])<Rw]+x0
    return inX(P,h,x0)
big=np.argsort(-rad)[:12]
def pt(i,phi): return cen[i]+rad[i]*np.array([np.cos(phi),np.sin(phi)])
pairs=[]
while len(pairs)<npairs:
    i,j=rng.integers(12,size=2); a,b=rng.random(2)*2*np.pi; x0=pt(big[i],a); y0=pt(big[j],b)
    if np.abs(x0).max()<1.6 and np.abs(y0).max()<1.6 and 1.1<np.linalg.norm(x0-y0)<1.5: pairs.append((x0,y0))
for (x0,y0) in pairs:
    prev=None; print('m=',m,'x0',np.round(x0,2),'y0',np.round(y0,2),'window radius',Rw,flush=True)
    for k in range(4,kmax+1):
        h=2.0**(-k); T=2/h; t0=time.time()
        X=window(x0,h); Y=window(y0,h); xc=X[:,0]+1j*X[:,1]; yc=Y[:,0]+1j*Y[:,1]
        bs=max(1,int(1.2e8//max(1,len(yc))))
        full=len(xc)*len(yc)*8<2.0e10
        blocks=[(i,min(i+bs,len(xc))) for i in range(0,len(xc),bs)]
        def blk(i0,i1): 
            Z=np.abs(xc[i0:i1,None]-yc[None,:]); return np.exp(1j*T*np.log(Z)).astype(np.complex64)
        cache=[blk(*b) for b in blocks] if full else None
        v=(rng.normal(size=len(yc))+1j*rng.normal(size=len(yc))).astype(np.complex64); v/=np.linalg.norm(v); s=0
        for it in range(80 if full else 12):
            w=np.zeros(len(yc),np.complex64)
            for q,b in enumerate(blocks):
                K=cache[q] if full else blk(*b)
                w+=K.conj().T@(K@v)
            s2=np.sqrt(np.linalg.norm(w)); v=w/np.linalg.norm(w)
            if abs(s2-s)<2e-4*s2: break
            s=s2
        nrm=s2*h/(2*np.pi)
        print('   h=2^-%d |X|=%d |Y|=%d norm=%.4f local exponent=%s (%.0fs)'%(k,len(X),len(Y),nrm,'-' if prev is None else '%.3f'%np.log2(prev/nrm),time.time()-t0),flush=True); prev=nrm
