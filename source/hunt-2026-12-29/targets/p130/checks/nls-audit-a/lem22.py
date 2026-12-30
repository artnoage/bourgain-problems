import numpy as np
exec(open('sec2.py').read().split("for N in (10,20,40)")[0])
rng=np.random.default_rng(3)
for N in (10,20,40,60):
    kap=setup(N); v=kap*rng.uniform(-1,1,N); lam,U=eig(v,tau/2,1.234)
    n=2048; x=(np.arange(n)+0.5)*np.pi/n; w=np.pi/n
    Phi=np.sqrt(2/np.pi)*np.sin(np.outer(x,np.arange(1,A+1)))
    Psi=Phi@U[:,:N]                       # psi_j(x)
    j=np.arange(1,N+1.0); wt=j**-1.5
    # T2(x;j,l) products; compute sum_{j2,j3,j4}|int psi_k psi_j2 psi_j3 psi_j4| wt
    PP=np.einsum('xi,xj->xij',Psi,Psi).reshape(n,N*N)
    G=np.abs((PP.T*w)@PP)                 # (k j2),(j3 j4)
    G=G.reshape(N,N,N*N); val=2*j**1.5*np.einsum('kab,a,b->k',G,wt,np.outer(wt,wt).ravel())
    print(N,"class-3 norm of cubic P (rho=1, sup part)/|mu| = %.4f"%val.max(),"attained at k=",val.argmax()+1)
# decay in the highest mode for fixed low modes, V_1 a step function
kap=setup(20); v=kap*rng.uniform(-1,1,20); lam,U=eig(v,tau/2,1.234)
n=8192; x=(np.arange(n)+0.5)*np.pi/n; w=np.pi/n
Phi=np.sqrt(2/np.pi)*np.sin(np.outer(x,np.arange(1,A+1))); Psi=Phi@U[:,:160]
for (a,b,c) in ((1,1,1),(1,2,2),(1,2,3)):
    f=Psi[:,a-1]*Psi[:,b-1]*Psi[:,c-1]; ck=np.abs(w*(Psi.T@f)); 
    ks=[20,40,80,160]
    print((a,b,c),"max_{k in [K/2,K]} |int psi_k psi_a psi_b psi_c| * K^3:",[float("%.4g"%(ck[K//2:K].max()*K**3)) for K in ks])
