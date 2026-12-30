# First order test of Prop 5.2(d) versus the forced response:
#   xi_j ~ sum_R P_{abcj}/D * (I_a I_b I_c)^{1/2};  S1_j: only terms with l_j != 0 ; S_j: all terms.   (mu=1)
import os; os.environ["OPENBLAS_NUM_THREADS"]="2"
import numpy as np
def run(N,M,K,seed):
    rng=np.random.default_rng(seed); A=4*N
    z=sum(i**-K for i in range(1,100000)); c0=1/(120*z)
    I=np.arange(1,2*A+1); v=rng.uniform(-1,1,2*A)*c0*I**(-float(K)); a=np.arange(1,A+1)
    S=a[:,None]+a[None,:]; D=np.abs(a[:,None]-a[None,:]); W=np.zeros((A,A)); m=(S%2==0); W[m]+=v[S[m]//2-1]; m2=m&(D>0); W[m2]-=v[D[m2]//2-1]
    # V_1: a step function of height 1/60 on (0,1)  (not in H^{1/2}): matrix elements
    h=1/60.; x0=1.0
    with np.errstate(divide='ignore',invalid='ignore'):
        T=np.where(D==0,x0,np.sin(D*x0)/np.where(D==0,1,D))-np.sin(S*x0)/S
    W+=h/np.pi*T
    lam,U=np.linalg.eigh(np.diag(a.astype(float)**2)+W); U*=np.sign(np.diag(U))
    n=6*A; x=np.arange(1,n)*np.pi/n; Ps=(np.sqrt(2/np.pi)*np.sin(np.outer(x,a))@U)[:,:N]; w=np.pi/n
    lam=lam[:N]; j=np.arange(1,N+1.)
    amp=j**(-M/2)
    pair=(Ps[:,:,None]*Ps[:,None,:]).reshape(len(x),-1)     # psi_a psi_b
    G=np.abs(pair.T@(pair*w)).reshape(N,N,N,N)               # |int psi_a psi_b psi_c psi_d|, indices a,b;c,d
    J=np.arange(1,N+1)
    aa,bb,cc=np.meshgrid(J,J,J,indexing='ij')
    S1=np.zeros(N);Sa=np.zeros(N)
    for d in range(1,N+1):
        n1=np.maximum(np.maximum(aa,bb),np.maximum(cc,d)); Pi=aa*bb*cc*float(d)
        Dv=lam[aa-1]+lam[bb-1]-lam[cc-1]-lam[d-1]
        top_q=(aa==n1)|(bb==n1); top_qb=(cc==n1)|(d==n1)
        R=(~(top_q&top_qb))&(n1**2/Pi>n1**-.25)&(np.abs(Dv)>=n1)
        t=np.where(R,G[:,:,:,d-1]/np.abs(np.where(R,Dv,1)),0)*amp[aa-1]*amp[bb-1]*amp[cc-1]
        lj=-(aa==d).astype(int)-(bb==d)+(cc==d)
        Sa[d-1]=t.sum(); S1[d-1]=t[lj!=0].sum()
    return S1/amp,Sa/amp,Sa
for N in (12,24,36):
    r1,r,s=run(N,8,2,1); idx=[1,2,3,5,8,N//2,N-1]
    print("N",N,"M=8: S1_j/I_j^(1/2) :",np.round(r1[idx],4),"max",round(r1.max(),4))
    print("            S_j/I_j^(1/2)  :",np.round(r[idx],3)," S_j*j^3.5:",np.round(s[idx]*(np.array(idx)+1.)**3.5,4))
print("--- M=20 (amplitudes j^-10): forced response dominates, terms with l_j != 0 stay relatively bounded")
for N in (12,24,36):
    r1,r,s=run(N,20,2,1); idx=[1,2,3,5,8,N//2,N-1]
    print("N",N,"S1_j/I_j^(1/2):",np.array2string(r1[idx],precision=4),"max",round(r1.max(),4))
    print("     S_j/I_j^(1/2) :",np.array2string(r[idx],precision=3)," S_j*j^3.5:",np.array2string(s[idx]*(np.array(idx)+1.)**3.5,precision=4))
