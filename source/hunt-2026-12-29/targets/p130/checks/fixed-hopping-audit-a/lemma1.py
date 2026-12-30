import numpy as np, time
rng=np.random.default_rng(12345)
# (i) change of variables: E sum_j F(phi_j) against the integral over (lambda,z), with F=|phi(x)phi(y)|, n=2,3,4
def lhs(n,W,x,y,M):
    V=rng.uniform(0,W,(M,n)); H=np.zeros((M,n,n))
    i=np.arange(n); H[:,i,i]=V; H[:,i[:-1],i[1:]]=1; H[:,i[1:],i[:-1]]=1
    w,U=np.linalg.eigh(H)
    f=np.abs(U[:,x-1,:]*U[:,y-1,:]).sum(1)
    return f.mean(), f.std()/np.sqrt(M)
def rhs(n,W,x,y,M):
    # sample lambda uniform on [-2,W+2]; z_1=lambda-V_1 with V_1 uniform, then for the last one 1/z_{n-1}=lambda-V_n; intermediate by V_k uniform: z_k=lambda-V_k-1/z_{k-1}
    # integral = int dlambda prod rho(V_k) phi(n)^-2 F dz ; change z_1..z_{n-1} -> V_1..V_{n-1}: unit Jacobian (triangular), so
    # integral = E_{lambda,V_1..V_{n-1}} (W+4) rho(V_n) phi(n)^-2 F.  This is again a direct formula and tests the Jacobian.
    lam=rng.uniform(-2,W+2,M); V=rng.uniform(0,W,(M,n-1))
    phi=np.zeros((M,n)); phi[:,0]=1; phi[:,1]=lam-V[:,0]
    for k in range(1,n-1): phi[:,k+1]=(lam-V[:,k])*phi[:,k]-phi[:,k-1]
    Vn=lam-phi[:,n-2]/phi[:,n-1]
    nrm=np.sqrt((phi**2).sum(1)); ph=phi/nrm[:,None]
    ok=(Vn>=0)&(Vn<=W)
    f=np.where(ok,(W+4)/W*np.abs(ph[:,x-1]*ph[:,y-1])/ph[:,n-1]**2,0)
    return f.mean(), f.std()/np.sqrt(M)
for (n,W,x,y) in [(2,1.,1,2),(3,1.,1,3),(3,4.,1,2),(3,4.,2,3),(4,2.,1,4),(4,2.,2,3),(5,6.,1,5),(5,.3,2,4)]:
    a=lhs(n,W,x,y,400000); b=rhs(n,W,x,y,8000000)
    print('n=%d W=%g (x,y)=(%d,%d): E sum = %.5f +- %.5f, integral = %.5f +- %.5f'%(n,W,x,y,*a,*b))
