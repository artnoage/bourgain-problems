# even j: <psi_j, psi_1^2 psi_2> for V_1=0, kappa_i=c0 i^-K, random v : order j^{-K-2}?   (V symmetric about pi/2, so <psi_j,psi_1^3>=0 for even j)
import os; os.environ["OPENBLAS_NUM_THREADS"]="2"
import numpy as np
for K in (2,3):
    rng=np.random.default_rng(5); A=600
    z=sum(i**-K for i in range(1,100000)); c0=1/(60*z)
    I=np.arange(1,2*A+1); a=np.arange(1,A+1)
    v=rng.uniform(-1,1,2*A)*c0*I**(-float(K))
    S=a[:,None]+a[None,:]; D=np.abs(a[:,None]-a[None,:]); W=np.zeros((A,A)); m=(S%2==0); W[m]+=v[S[m]//2-1]; m2=m&(D>0); W[m2]-=v[D[m2]//2-1]
    lam,U=np.linalg.eigh(np.diag(a.astype(float)**2)+W); U*=np.sign(np.diag(U))
    n=4096; x=np.arange(1,n)*np.pi/n; Phi=np.sqrt(2/np.pi)*np.sin(np.outer(x,a)); w=np.pi/n
    Ps=Phi@U; h=Ps[:,0]**2*Ps[:,1]; g=Ps[:,0]**3
    out=[]
    for j in (20,40,60,80,100,120,140,160):
        out.append((j,round(abs((Ps[:,j-1]*h).sum()*w)*j**(K+2)/c0,3),'%.1e'%abs((Ps[:,j-1]*g).sum()*w)))
    print("K",K,"(j, |<psi_j,psi_1^2 psi_2>| j^(K+2)/c0, |<psi_j,psi_1^3>|):",out)
