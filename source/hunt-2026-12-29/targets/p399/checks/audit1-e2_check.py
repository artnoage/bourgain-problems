# (E2): T: L^2(arc of C2 of length b') -> L^2(C1), C1 circle of radius rho, |x-y|~1. Claim ||T||^2 <= C (h rho b')^{1/2} (when h<=rho b').
import numpy as np
def nrm(x,y,wx,wy,T):
    K=np.exp(1j*T*np.log(np.abs(x[:,None]-y[None,:])))*np.sqrt(wx*wy)
    G=K@K.conj().T if len(x)<=len(y) else K.conj().T@K
    return np.sqrt(np.linalg.eigvalsh(G)[-1])
worst={}
for k in [8,10,12]:
    h=2.0**-k; T=2/h; row=[]
    for p in range(1,8):
        rho=2.0**-p
        for q in range(1,8):
            b=2.0**-q
            if rho*b<h: continue
            nx=int(max(24,np.ceil(2*np.pi*rho/(h*0.8)))); ny=int(max(12,np.ceil(b/(h*0.8))))
            if min(nx,ny)>2500: continue
            s=2*np.pi*np.arange(nx)/nx; x=rho*np.exp(1j*s); best=0
            for (c,r,ph) in [(0,1.0,0.3),(1.5,0.6,3.0),(0.0,0.7,1.0),(2.0,1.0,2.6),(1.2,1e6,None)]:
                t=(np.arange(ny)+.5)/ny*b-b/2
                if ph is None: y=1.2+1j*t          # straight line (tangent directions vary)
                else: y=c+r*np.exp(1j*(ph+t/r))
                if np.abs(y).min()<0.5: continue
                best=max(best,nrm(x,y,2*np.pi*rho/nx,b/ny,T)**2)
            row.append((best/np.sqrt(h*rho*b),p,q))
    print('h=2^-%d  max ||T||^2/(h rho b\')^{1/2} ='%k,'%.3f at rho=2^-%d, b\'=2^-%d'%max(row),'  min = %.3f'%min(row)[0],flush=True)
