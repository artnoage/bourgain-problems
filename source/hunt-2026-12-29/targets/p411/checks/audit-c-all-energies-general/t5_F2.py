# Section 0, sentence "all products of one-particle eigenfunctions with centres on this line have energies in (E0-d,E0+d), whatever the phases are"
# v1=v2=2 lam cos 2pi x (E0=0). K = h(t1)-h(t2).  On the line n1-n2=p with ||t1-t2+p om||=eps small: energies E^{(1)}_{n+p}-E^{(2)}_n
import numpy as np
from scipy.linalg import eigh_tridiagonal
om=(np.sqrt(5)-1)/2
def eig(theta,lam,N):
    n=np.arange(-N,N+1)
    d=2*lam*np.cos(2*np.pi*(theta+n*om))
    w,v=eigh_tridiagonal(d,np.ones(2*N))
    c=np.argmax(np.abs(v),axis=0)-N
    return w,v,c
lam=2.0; N=6000
t1=0.1234; 
for t2 in (0.777,):
    w1,v1,c1=eig(t1,lam,N); w2,v2,c2=eig(t2,lam,N)
    print('number of sites that are centre of exactly one ef:',np.sum(np.bincount(c1+N,minlength=2*N+1)==1),'of',2*N+1)
    for eps_target in (1e-2,1e-3):
        # find p with ||t1-t2+p om||<eps_target
        for p in range(0,3000):
            d=(t1-t2+p*om+0.5)%1-0.5
            if abs(d)<eps_target: break
        E1={};E2={}
        for w,c in zip(w1,c1): E1.setdefault(c,[]).append(w)
        for w,c in zip(w2,c2): E2.setdefault(c,[]).append(w)
        diffs=[];pos=[]
        for n in range(-N+200,N-200-p):
            if n+p in E1 and n in E2:
                for a in E1[n+p]:
                    for b in E2[n]:
                        diffs.append(abs(a-b)); pos.append(n)
        diffs=np.array(diffs)
        big=diffs>0.2
        print(f'p={p}, ||t1-t2+p om||={abs(d):.2e}, products on the line: {len(diffs)}, max |energy|={diffs.max():.4f}, median={np.median(diffs):.2e}, fraction with |energy|>0.2: {big.mean():.4f}, number {big.sum()}')
# size of the largest gaps
w=np.sort(w1); g=np.diff(w); print('largest gaps of the finite box spectrum',np.sort(g)[-4:])
