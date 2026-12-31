# Test of Lemma 1.1 of the second supplement: Q_N^2=Q_N, A_N in E_N in A_{3N}, kernels' L1 norms bounded in N
import numpy as np
def s(x):
    # smooth step with s(x)+s(1-x)=1
    x=np.clip(x,0,1)
    with np.errstate(divide='ignore',over='ignore'):
        a=np.where(x>0,np.exp(-1/np.maximum(x,1e-300)),0.0)
        b=np.where(x<1,np.exp(-1/np.maximum(1-x,1e-300)),0.0)
    return a/(a+b)
def b(t):
    t=np.asarray(t,float)
    return np.where(t<=1,1.0,np.where(t>=3,0.0,np.cos(np.pi*s((t-1)/2)/2)))
def Qmat(N,dim):
    Q=np.zeros((dim,dim))
    for j in range(0,3*N+1):
        Q[j,j]+=b(j/N)**2
    for j in range(N,3*N+1):
        Q[j,4*N-j]+=b(j/N)*b(4-j/N)
    return Q
for N in [1,2,3,5,8,16,40]:
    dim=4*N+3
    Q=Qmat(N,dim)
    e1=np.abs(Q@Q-Q).max()
    e2=np.abs(Q[:,:N+1]-np.eye(dim)[:,:N+1]).max()
    # L1 norms
    M=2**15
    th=np.arange(M)*2*np.pi/M
    c=np.zeros(M,complex)
    for j in range(-3*N,3*N+1): c[j%M]=b(abs(j)/N)**2
    k1=np.abs(np.fft.ifft(c)*M).mean()
    c=np.zeros(M,complex)
    for j in range(N,3*N+1): c[j%M]=b(j/N)*b(4-j/N)
    k2=np.abs(np.fft.ifft(c)*M).mean()
    print(N,"Q^2-Q",e1,"Q-id on A_N",e2,"rank",np.linalg.matrix_rank(Q),"L1 norms",k1,k2, "bound", k1+k2)
