# Finite-volume illustration (not a proof): eigenfunction correlator Q(m,n)=sum_j |psi_j(m) psi_j(n)| for two particles,
# lam1=1.8, lam2=2.6 (v=2 lam cos), U(n)=0.1*exp(-|n1-n2|^0.5) (infinite range), box [-R,R]^2.
import numpy as np
from numpy.linalg import eigh
om=(np.sqrt(5)-1)/2; R=22; n=np.arange(-R,R+1); N=len(n)
def H(l1,l2,t1,t2,U):
    h1=np.diag(2*l1*np.cos(2*np.pi*(t1+n*om)))+np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1)
    h2=np.diag(2*l2*np.cos(2*np.pi*(t2+n*om)))+np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1)
    A=np.kron(h1,np.eye(N))+np.kron(np.eye(N),h2)
    d=np.abs(n[:,None]-n[None,:]).ravel()
    return A+np.diag(U(d))
U=lambda d:0.1*np.exp(-np.sqrt(d))
n1=np.repeat(n,N); n2=np.tile(n,N)
for (l1,l2,t1,t2) in [(1.8,2.6,0.13,0.41),(1.8,2.6,0.0,0.0),(2.0,2.0,0.13,0.41)]:
    e,V=eigh(H(l1,l2,t1,t2,U)); A=np.abs(V)
    print('lam',l1,l2,'theta',t1,t2)
    for src in [(0,0),(5,-3),(-8,6)]:
        i=(src[0]+R)*N+(src[1]+R); q=A@A[i]
        dist=np.maximum(np.abs(n1-src[0]),np.abs(n2-src[1]))
        print('  source',src,' max Q at distance r:',' '.join('%d:%.1e'%(r,q[dist==r].max()) for r in (0,2,4,6,8,10,12,14)))
