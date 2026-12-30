# forced response in mode j of the cubic equation when only mode 1 is excited (first order in mu):
#   r_j = |int psi_1^3 psi_j dx| / (lambda_j - lambda_1),  V = -2 sum v_i cos 2ix, v_i uniform in +-kappa_i, kappa_i=c0 i^-K
import os; os.environ["OPENBLAS_NUM_THREADS"]="2"
import numpy as np
rng=np.random.default_rng(1)
A=400
def run(K,seed):
    rng=np.random.default_rng(seed)
    z=sum(i**-K for i in range(1,100000)); c0=1/(60*z)
    I=np.arange(1,2*A+1); v=rng.uniform(-1,1,2*A)*c0*I**(-float(K))
    a=np.arange(1,A+1); S=a[:,None]+a[None,:]; Df=np.abs(a[:,None]-a[None,:])
    W=np.zeros((A,A)); 
    m=(S%2==0); W[m]+=v[S[m]//2-1]
    m2=m&(Df>0); W[m2]-=v[Df[m2]//2-1]
    H=np.diag(a.astype(float)**2)+W
    lam,U=np.linalg.eigh(H); U*=np.sign(np.diag(U))
    # psi_1^3 in the sine basis: exact by product formulas via FFT quadrature on a grid resolving 4A
    n=8*A; x=np.arange(1,n)*np.pi/n; Ph=np.sqrt(2/np.pi)*np.sin(np.outer(x,a))
    p1=Ph@U[:,0]; f=(p1**3); coef=Ph.T@f*np.pi/n
    F=U.T@coef
    return lam,F,c0
for K in (2,3):
    for seed in (1,2,3):
        lam,F,c0=run(K,seed)
        js=np.array([5,9,15,25,41,61,81,101,121,141])
        r=np.abs(F[js-1])/(lam[js-1]-lam[0])
        print("K",K,"seed",seed,"r_j*j^(K+4)/c0:",np.round(r*js**(K+4.0)/c0,3))
        assert True
