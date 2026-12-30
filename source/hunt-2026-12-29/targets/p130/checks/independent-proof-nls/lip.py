import numpy as np
rng=np.random.default_rng(1)
def Vmat(v,N):
    a=np.arange(1,N+1); S=a[:,None]+a[None,:]; D=abs(a[:,None]-a[None,:])
    f=np.zeros(2*N+2); m=min(len(v)-1,N); f[2:2*m+1:2]=v[1:m+1]
    return f[S]-f[D]
for N in [100,200,400]:
    k=np.zeros(N+1); k[1:]=0.02*np.arange(1,N+1)**-1.2
    l=1
    while 2**l<=N: k[2**l]=0.04/l**1.5; l+=1
    v=k*rng.uniform(-1,1,N+1)
    A=Vmat(v,N)+np.diag(np.arange(1,N+1)**2.0)
    w,T=np.linalg.eigh(A); T=T*np.sign(np.diag(T))[None,:]
    h=N//2; worst=0
    for j in range(h):
        t=T[:,j]; # d lambda_j/dv_i = sum_{ab} t_a t_b (1_{a+b=2i}-1_{|a-b|=2i})
        conv=np.convolve(t,t)            # index a+b (0-based a+b), a+b+2 = 2i
        corr=np.correlate(t,t,'full')    # lag a-b at index N-1+lag
        d=np.zeros(N+1)
        i=np.arange(1,N+1)
        x=np.where(2*i-2<len(conv),conv[np.minimum(2*i-2,len(conv)-1)],0)
        y=np.where(2*i<=N-1,2*corr[np.minimum(N-1+2*i,2*N-2)],0)
        d[1:]=x-y; d[j+1]-=1
        worst=max(worst,abs(d).sum())
    print(N,'sum kappa %.3f'%k.sum(),'max_j sum_i |d lambda_j/dv_i - delta| = %.4f'%worst)
