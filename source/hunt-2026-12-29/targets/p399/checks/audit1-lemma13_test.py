# Test of the scaling in Lemma 1.3 on the limit set of the tetrahedron reflection group.
import numpy as np, pickle, sys
from scipy.spatial import cKDTree
m=int(sys.argv[1]); 
circ,cen,rad=pickle.load(open(f'tetra_m{m}.pkl','rb'))
rng=np.random.default_rng(0)
# point cloud of Lambda: points on circles (all circles lie in Lambda) with spacing eps
def cloud(eps,rmin_pts):
    P=[]
    for c,r in zip(cen,rad):
        if r<rmin_pts: continue
        k=max(3,int(np.ceil(2*np.pi*r/eps)))
        t=2*np.pi*(np.arange(k)+rng.random())/k
        P.append(c+r*np.c_[np.cos(t),np.sin(t)])
    return np.vstack(P)
print('m=',m,' circles:',len(rad),' smallest radius',rad.min())
c11=0.1
for H in [0.032,0.016,0.008]:
    eps=H*c11/6
    P=cloud(eps,rad.min())
    # restrict to a window
    W=(np.abs(P)<1.5).all(1); P=P[W]
    for q in [1,4,16,64]:
        rho=q*H
        if rho>1.0: continue
        big=np.where(rad>=rho)[0]
        keep=np.ones(len(P),bool)
        for i in big:
            d=np.abs(np.hypot(P[:,0]-cen[i,0],P[:,1]-cen[i,1])-rad[i]); keep&=(d>=H)
        L=P[keep]
        if len(L)==0: print(H,q,'empty'); continue
        T=cKDTree(L)
        res=[]
        for K in [2,4,8]:
            ell=K*np.sqrt(H*rho)
            # candidate segments: centred at points of L (worst case) , tangent to circles (worst) and random direction
            n=6000
            idx=rng.integers(len(L),size=n); mid=L[idx]+rng.normal(size=(n,2))*H*0.3
            th=rng.random(n)*np.pi
            # half of the segments: tangent to the nearest circle among circles with radius in [H,rho)
            sm=np.where((rad>=2*H)&(rad<rho))[0]
            if len(sm)>0:
                k=n//2; ii=rng.choice(sm,k); phi=rng.random(k)*2*np.pi
                mid[:k]=cen[ii]+(rad[ii]+rng.uniform(-1,1,k)*H*0.3)[:,None]*np.c_[np.cos(phi),np.sin(phi)]; th[:k]=phi+np.pi/2
            ok=(np.abs(mid)<1.2).all(1); mid=mid[ok]; th=th[ok]
            s=np.linspace(-.5,.5,401)*ell
            X=mid[:,None,:]+s[None,:,None]*np.c_[np.cos(th),np.sin(th)][:,None,:]
            d,_=T.query(X.reshape(-1,2)); d=d.reshape(len(mid),-1)
            good=(d>=c11*H/2+eps).mean(1)
            res.append((K,round(good.min(),3),round(np.quantile(good,0.01),3)))
        print(f'H={H} rho/H={q} #big circles={len(big)} |L|={len(L)}  (K, min good fraction, 1% quantile):',res)
