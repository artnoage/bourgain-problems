import numpy as np
rng=np.random.default_rng(7)
def Vmat(v,N):
    a=np.arange(1,N+1); S=a[:,None]+a[None,:]; D=abs(a[:,None]-a[None,:])
    f=np.zeros(2*N+2); m=min(len(v)-1,N); f[2:2*m+1:2]=v[1:m+1]
    return f[S]-f[D]
def cosmat(fc,N): # matrix of multiplication by sum fc[k] cos kx in normalized sine basis
    a=np.arange(1,N+1); S=a[:,None]+a[None,:]; D=abs(a[:,None]-a[None,:])
    g=np.zeros(2*N+2); m=min(len(fc),2*N+2); g[:m]=fc[:m]
    h=g.copy()/2; h[0]=g[0]
    return h[D]-h[S]
p=.4
for N in [200,400,800]:
    k=np.zeros(N+1)
    for i in range(1,N+1): k[i]=0.02*i**-1.5
    l=1
    while 2**l<=N: k[2**l]=0.05/l**1.5; l+=1
    v=k*rng.uniform(-1,1,N+1)
    A=Vmat(v,N)+np.diag(np.arange(1,N+1)**2.0)
    w,T=np.linalg.eigh(A); T=T*np.sign(np.diag(T))[None,:]
    out=[]
    for (c,d) in [(1,1),(1,2),(2,5),(10,11)]:
        # psi_c psi_d as cosine series
        tc,td=T[:,c-1],T[:,d-1]; fc=np.zeros(2*N+2)
        nz=np.where(abs(tc)>1e-14)[0]
        for i in nz:
            j=np.arange(N)
            np.add.at(fc,abs(i-j),tc[i]*td/np.pi); np.add.at(fc,i+j+2,-tc[i]*td/np.pi)
        M=T.T@cosmat(fc,N)@T
        h=N//2; B=abs(M[:h,:h])
        # non-lh part only: a<=C b, and the full row
        a=np.arange(1,h+1); ratio=np.maximum(a[:,None]/a[None,:],a[None,:]/a[:,None])
        out.append((round((B**p).sum(1).max(),3),round(((B**p)*(ratio<4)).sum(1).max(),3)))
    print(N,out)
