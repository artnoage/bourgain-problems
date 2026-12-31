"""R(C) numerically from the definition: P U^n P = mean over an N x N grid of (D(beta)C)^n (exact for n<N), then first return."""
import numpy as np
def Rnum(C, nmax=300, parts=False):
    N=nmax+1; b=2*np.pi*np.arange(N)/N; b1,b2=np.meshgrid(b,b,indexing='ij')
    D=np.stack([np.exp(-1j*(b1+b2)),np.exp(1j*b1),np.exp(1j*b2)],-1).reshape(-1,3)
    V=D[:,:,None]*C[None]
    X=V.copy(); U=[None,X.mean(0)]
    for n in range(2,nmax+1):
        X=np.einsum('aij,ajk->aik',V,X); U.append(X.mean(0))
    # only n = 3l
    L=nmax//3; M=[np.eye(3)]+[U[3*l] for l in range(1,L+1)]
    a=[None]; R=np.zeros((3,3),complex); trace=[]
    for l in range(1,L+1):
        A=M[l].copy()
        for j in range(1,l): A-=M[l-j]@a[j]
        a.append(A); R=R+A.conj().T@A
        if l in (L//2,L): trace.append(R.copy())
    off=max(abs(U[n]).max() for n in range(1,nmax+1) if n%3)
    return (R,trace,off) if parts else R
if __name__=="__main__":
    J=np.ones((3,3)); G=2/3*J-np.eye(3)
    print("hexagonal Grover (paper: 0.8017 0.2411 0.2411):",np.linalg.eigvalsh(Rnum(G,240)))
    C0=np.array([[0,0,np.sqrt(2)],[1,1,0],[1,-1,0]])/np.sqrt(2)
    print("C3_0 (paper: 0.6365 0.6365 0.5462), order (0,1,2):",np.linalg.eigvalsh(Rnum(C0,240)))
    Cf=np.array([[-2,1,2],[1,-2,2],[2,2,1]])/3
    R,t,off=Rnum(Cf,240,True); print("C_flat:",np.linalg.eigvalsh(R),"half:",np.linalg.eigvalsh(t[0]),"off",off)
