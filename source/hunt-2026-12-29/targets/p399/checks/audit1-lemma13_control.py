# control for lemma13_test: do NOT remove the large circles -> fraction of good points must drop to 0 on short tangent segments
import numpy as np, pickle
from scipy.spatial import cKDTree
circ,cen,rad=pickle.load(open('tetra_m7.pkl','rb')); rng=np.random.default_rng(0)
H=0.008;c11=0.1;eps=H*c11/6
P=[]
for c,r in zip(cen,rad):
    k=max(3,int(np.ceil(2*np.pi*r/eps))); t=2*np.pi*(np.arange(k)+rng.random())/k; P.append(c+r*np.c_[np.cos(t),np.sin(t)])
P=np.vstack(P);P=P[(np.abs(P)<1.5).all(1)];T=cKDTree(P)
for ell in [2*np.sqrt(H*H*4),2*np.sqrt(H*H*16),2*np.sqrt(H*H*64)]:
    n=3000; sm=np.where(rad>=0.3)[0]; ii=rng.choice(sm,n); phi=rng.random(n)*2*np.pi
    mid=cen[ii]+rad[ii][:,None]*np.c_[np.cos(phi),np.sin(phi)]; th=phi+np.pi/2; ok=(np.abs(mid)<1.2).all(1); mid=mid[ok];th=th[ok]
    s=np.linspace(-.5,.5,201)*ell
    X=mid[:,None,:]+s[None,:,None]*np.c_[np.cos(th),np.sin(th)][:,None,:]
    d,_=T.query(X.reshape(-1,2)); good=(d.reshape(len(mid),-1)>=c11*H/2+eps).mean(1)
    print('ell/H=',round(ell/H,1),' min good fraction WITHOUT removal:',good.min(),' median',np.median(good))
