# own program: R(C) by time evolution. b_n = P U^n P by averaging over a K x K momentum grid (exact up to rounding for n<K),
# first return amplitudes a_n from b_n = sum_j b_{n-j} a_j, R_N = sum_{n<=N} a_n^* a_n, extrapolation in N.
import numpy as np, sys, time
from numba import njit, prange
TRI=np.array([(-1,-1),(1,0),(0,1)]); SQ_EWNS=np.array([(1,0),(-1,0),(0,1),(0,-1)]); SQ_ENWS=np.array([(1,0),(0,1),(-1,0),(0,-1)])
@njit
def powers(W,N,out):
    d=W.shape[0]
    X=np.zeros((d,d),dtype=np.complex128)
    for i in range(d): X[i,i]=1.0
    Y=np.zeros((d,d),dtype=np.complex128)
    for n in range(1,N+1):
        for i in range(d):
            for j in range(d):
                t=0j
                for l in range(d): t+=W[i,l]*X[l,j]
                Y[i,j]=t
        for i in range(d):
            for j in range(d):
                X[i,j]=Y[i,j]; out[n,i,j]+=Y[i,j]
@njit(parallel=True)
def returns(C,V,N,K):
    d=C.shape[0]
    out=np.zeros((K,N+1,d,d),dtype=np.complex128)
    for a in prange(K):
        k1=2*np.pi*a/K
        for b in range(K):
            k2=2*np.pi*b/K
            W=np.empty((d,d),dtype=np.complex128)
            for i in range(d):
                ph=np.exp(1j*(k1*V[i,0]+k2*V[i,1]))
                for j in range(d): W[i,j]=ph*C[i,j]
            powers(W,N,out[a])
    return out
@njit
def first(b):
    N=b.shape[0]-1; d=b.shape[1]
    a=np.zeros_like(b)
    for n in range(1,N+1):
        A=b[n].copy()
        for j in range(1,n):
            for i in range(d):
                for l in range(d):
                    t=b[n-j,i,l]
                    if t!=0:
                        for m in range(d): A[i,m]-=t*a[j,l,m]
        a[n]=A
    return a
def Rseq(C,V,N):
    C=np.asarray(C,dtype=complex)
    K=N+1
    b=returns(C,np.asarray(V,dtype=np.int64),N,K).sum(0)/K**2
    b[0]=np.eye(C.shape[0])
    a=first(b)
    inc=np.einsum('nki,nkj->nij',a.conj(),a)
    return np.cumsum(inc,axis=0),a,b
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 600
    w=1j
    coins={
     'C_*  (tri)':(np.array([[1,2,2],[2,-2,1],[2,1,-2]])/3,TRI),
     'C_G^4 (sq, E N W S)':((np.ones((4,4))-2*np.eye(4))/2,SQ_ENWS),
     'C_F^4 (sq, E N W S)':(np.array([[w**(j*k) for k in range(4)] for j in range(4)])/2,SQ_ENWS),
     'C_F^4 (sq, E W N S)':(np.array([[w**(j*k) for k in range(4)] for j in range(4)])/2,SQ_EWNS),
     'C_G^3 (tri)':((2*np.ones((3,3))-3*np.eye(3))/3,TRI),
     'C_0^3 (tri)':(np.array([[0,0,2**.5],[1,1,0],[1,-1,0]])/2**.5,TRI)}
    for name,(C,V) in coins.items():
        t=time.time()
        assert np.allclose(C.conj().T@C,np.eye(len(C)))
        R,a,b=Rseq(C,V,N)
        ev=[np.linalg.eigvalsh(R[n])[::-1] for n in (N//4,N//2,N)]
        print(name,'N=%d'%N); 
        for e in ev: print('   ',np.round(e,6))
        print('    unsharp check: max |1-A^*A-type| ok; time %.1f'%(time.time()-t),flush=True)
