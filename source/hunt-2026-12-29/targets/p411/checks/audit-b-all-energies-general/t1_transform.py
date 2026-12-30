# (1.8): V (H - E0) V^{-1} = h(th1) x 1 - 1 x h(tau th2 + c) + W, exact check on a box symmetric in n2
import numpy as np
rng=np.random.default_rng(1)
def v(x,a,b):
    s=0
    for k in range(len(a)):
        s=s+a[k]*np.cos(2*np.pi*(k+1)*x)+b[k]*np.sin(2*np.pi*(k+1)*x)
    return s
L=7; n=2*L+1
idx=lambda n1,n2:(n1+L)*n+(n2+L)
for tau in (1,-1):
    for trial in range(3):
        a=rng.normal(size=3); b=rng.normal(size=3)
        E0,c=rng.normal(),rng.random(); om=(5**.5-1)/2; th=rng.random(2)
        u=rng.normal(size=4*L+1)
        U=lambda n1,n2:u[(n1-n2)+2*L]
        V1=lambda x:v(x,a,b); V2=lambda x:E0-v(tau*x+c,a,b)
        N=n*n
        H=np.zeros((N,N)); K=np.zeros((N,N)); Vm=np.zeros((N,N))
        for n1 in range(-L,L+1):
            for n2 in range(-L,L+1):
                i=idx(n1,n2)
                H[i,i]=V1(th[0]+n1*om)+V2(th[1]+n2*om)+U(n1,n2)-E0
                K[i,i]=v(th[0]+n1*om,a,b)-v(tau*th[1]+c+n2*om,a,b)+U(n1,tau*n2)
                Vm[i,idx(n1,tau*n2)]=(-1)**(n2%2)
                for d1,d2,sg in ((1,0,1),(-1,0,1),(0,1,-1),(0,-1,-1)):
                    m1,m2=n1+d1,n2+d2
                    if abs(m1)<=L and abs(m2)<=L:
                        H[i,idx(m1,m2)]+=1; K[i,idx(m1,m2)]+=sg
        print(tau,trial,np.abs(Vm@H@Vm.T-K).max(),np.abs(Vm@Vm-np.eye(N)).max())
