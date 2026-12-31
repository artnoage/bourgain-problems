# eigenfunctions of H on a finite strip |n1-n2|<=W, 0<=n1+n2<=T, original energies.
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as sla, sys
gold=(np.sqrt(5)-1)/2
def build(v,lam,f,eta,om,th,W,T):
    sites=[(i,j) for d in range(-W,W+1) for i in range(0,T+1) for j in [i-d] if 0<=j<=T]
    sites.sort(key=lambda p:(p[0]+p[1],p[0]))
    idx={p:k for k,p in enumerate(sites)}
    n=len(sites); arr=np.array(sites)
    V=lam*v(th+arr[:,0]*om)+lam*v(th+0.5+eta+arr[:,1]*om)+np.array([lam*f.get(a-b,0.0) for a,b in sites])
    r=[];c=[]
    for (i,j),k in idx.items():
        for q in ((i+1,j),(i,j+1)):
            if q in idx: r.append(k);c.append(idx[q])
    H=sps.coo_matrix((np.ones(len(r)),(r,c)),shape=(n,n)); H=H+H.T+sps.diags(V)
    return H.tocsc(),arr
def loc(psi,arr,T):
    # profile along the chain: mass at given n1+n2 ; decay rate from the maximum, IPR
    s=arr[:,0]+arr[:,1]; m=np.zeros(2*T+2); np.add.at(m,s,psi**2)
    p=np.sqrt(m[:-1]+m[1:]); 
    c=np.argmax(p); ipr=1/np.sum(m**2)*1.0
    xs=np.arange(len(p)); 
    # envelope decay: fit log p between distance 10.. and where p>1e-12
    d=np.abs(xs-c); mask=(d>4)&(p>1e-13)
    if mask.sum()>10:
        A=np.vstack([d[mask],np.ones(mask.sum())]).T
        k=np.linalg.lstsq(A,np.log(p[mask]),rcond=None)[0][0]
    else: k=np.nan
    return c,ipr,-k
if __name__=="__main__":
    v=lambda t:np.cos(2*np.pi*t)
    lam=10.;om=gold;th=0.1234;W=5;T=1200
    from lyap import lyap,dv
    for u in (2.5,3.0):
        H,arr=build(v,lam,{0:u},0.0,om,th,W,T)
        thr=2*u/np.sin(np.pi*om)**2
        print("u=",u,"lambda=",lam,"T=",T,"W=",W," sites",H.shape[0]," lambda r_omega=",round(thr,3))
        for ratio in (-3,-1.5,-0.5,-0.1,0.1,0.3,0.5,0.8,0.95,1.1,1.3,1.6,2,3):
            E=lam*u+ratio*thr/lam
            w,P=sla.eigsh(H,k=3,sigma=E,which='LM')
            for i in np.argsort(abs(w-E))[:2]:
                c,ipr,k=loc(P[:,i],arr,T)
                s=(w[i]-lam*u)*lam
                L=lyap(v,dv,(0,u,0),s,0.0,om,N=3000,nph=32)[0]
                print("  target s/thr=%5.2f  eigenvalue s/thr=%7.3f  participation(n1+n2)=%8.1f  decay per unit of index=%7.4f  Lyap(27.1)=%7.4f"%(ratio,s/thr,ipr,2*k,L))
