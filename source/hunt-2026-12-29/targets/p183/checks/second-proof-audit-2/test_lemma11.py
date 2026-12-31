"""Lemma 1.1: u(V) <= log(1/lam) + 14 sqrt(lam) n for every word. All words up to n = 16, then beam search (keeps the 400 largest) up to n = 4000."""
import numpy as np
def norms(W):
    hs=(W**2).sum(axis=(1,2)); h=np.minimum(hs,1e100); return np.where(hs<1e100,np.log((h+np.sqrt(np.maximum(h*h-4,0)))/2),np.log(hs))
worst=-1e9
for lam in (1e-2,1e-3,1e-4,1e-6):
    for E in (0.0,0.7,1.5,2-lam,2.0,2+lam,2+2*lam,-(2+2*lam)):
        A=np.array([[[E-lam,-1],[1,0]],[[E+lam,-1],[1,0]]])
        W=np.eye(2)[None]
        shift=0.0
        for n in range(1,4001):
            W=np.concatenate([W@A[0],W@A[1]])
            u=norms(W) if shift==0 else np.log((W**2).sum(axis=(1,2)))+shift
            m=u.max()-(np.log(1/lam)+14*np.sqrt(lam)*n)
            worst=max(worst,m)
            if len(W)>65536 or n>16:
                W=W[np.argsort(-u)[:400]]
            if np.abs(W).max()>1e100:
                W=W*1e-100; shift+=200*np.log(10)
print("largest value of u(V) - log(1/lam) - 14 sqrt(lam) n found: %.4f (claim: <= 0)"%worst)
