import numpy as np
rng=np.random.default_rng(3)
def kap(n,kind):
    k=np.zeros(n+1)
    for i in range(1,n+1): k[i]=0.02*i**-3.0
    if kind=='sparse':
        l=1
        while 2**l<=n: k[2**l]=0.03/l**1.5; l+=1
    if kind=='slow':
        for i in range(1,n+1): k[i]=0.03*i**-1.1
    return k
def Vmat(v,N):
    a=np.arange(1,N+1); S=a[:,None]+a[None,:]; D=abs(a[:,None]-a[None,:])
    f=np.zeros(2*N+2); m=min(len(v)-1,N); f[2:2*m+1:2]=v[1:m+1]
    return f[S]-f[D]
for kind in ['smooth','sparse','slow']:
    for N in [200,400,800,1600]:
        k=kap(N,kind); v=k*rng.uniform(-1,1,N+1)
        A=Vmat(v,N)+np.diag(np.arange(1,N+1)**2.0)
        w,T=np.linalg.eigh(A); T=T*np.sign(np.diag(T))[None,:]
        h=N//2
        Y=np.abs(T-np.eye(N))[:h,:h]
        # derivative in sup norm: random sign direction and total variation bound sum_i |dT/dv_i| ~ kernel 1/|a^2-b^2|
        p=.4
        g=w-np.arange(1,N+1)**2-v[1:N+1]
        print(kind,N,'sum kappa',round(k.sum(),3),'max col p-sum %.3f row %.3f'%((Y**p).sum(0).max(),(Y**p).sum(1).max()),'max|g| %.2e'%abs(g[:h]).max())
