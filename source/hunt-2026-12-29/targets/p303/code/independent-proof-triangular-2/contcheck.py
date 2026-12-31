# numerical illustration (not part of the proof): R near C_flat
import numpy as np
def R(C,T):
    n=2*T+3; c=T+1
    psi=np.zeros((3,3,n,n),complex)      # initial channel, channel, x, y
    for a in range(3): psi[a,a,c,c]=1
    out=np.zeros((3,3),complex)
    for t in range(T):
        psi=np.einsum('ij,ajxy->aixy',C,psi)
        q=np.empty_like(psi)
        q[:,1]=np.roll(psi[:,1],1,axis=1); q[:,2]=np.roll(psi[:,2],1,axis=2)
        q[:,0]=np.roll(np.roll(psi[:,0],-1,axis=1),-1,axis=2)
        am=q[:,:,c,c].copy()             # am[a,i]=<i|a_t|a>
        out+=np.einsum('ai,bi->ab',am.conj(),am)
        q[:,:,c,c]=0; psi=q
    return out
Cb=np.array([[-2,1,2],[1,-2,2],[2,2,1]])/3
rng=np.random.default_rng(3)
from scipy.linalg import expm
print('C_flat',np.linalg.eigvalsh(R(Cb.astype(complex),150)))
for trial in range(2):
    H=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); H=(H+H.conj().T)/2; H/=np.linalg.norm(H)
    for eps in (0.3,0.1,0.03,0.01):
        print(trial,eps,np.linalg.eigvalsh(R(Cb@expm(1j*eps*H),150)))
