# check of the first order formula <psi_j,psi_1^3> ~ (v_{(j+3)/2}-3v_{(j+1)/2}+3v_{(j-1)/2}-v_{(j-3)/2})/(pi j^2), j odd
import os; os.environ["OPENBLAS_NUM_THREADS"]="2"
import numpy as np
A=300
for K,sc in ((2,1.0),(2,0.01),(3,1.0),(3,0.01)):
    rng=np.random.default_rng(7); z=sum(i**-K for i in range(1,100000)); c0=sc/(60*z)
    I=np.arange(1,2*A+1); v=rng.uniform(-1,1,2*A)*c0*I**(-float(K)); a=np.arange(1,A+1)
    S=a[:,None]+a[None,:]; D=np.abs(a[:,None]-a[None,:]); W=np.zeros((A,A)); m=(S%2==0); W[m]+=v[S[m]//2-1]; m2=m&(D>0); W[m2]-=v[D[m2]//2-1]
    lam,U=np.linalg.eigh(np.diag(a.astype(float)**2)+W); U*=np.sign(np.diag(U))
    n=8*A; x=np.arange(1,n)*np.pi/n; Ph=np.sqrt(2/np.pi)*np.sin(np.outer(x,a)); f=(Ph@U[:,0])**3; F=U.T@(Ph.T@f*np.pi/n)
    vv=lambda i: v[i-1]
    js=[9,21,41,61,81,101,121]
    print("K",K,"c0",round(c0,6)," ratio exact/first order:",[round(float(F[j-1]/((vv((j+3)//2)-3*vv((j+1)//2)+3*vv((j-1)//2)-vv((j-3)//2))/(np.pi*j*j))),3) for j in js])
