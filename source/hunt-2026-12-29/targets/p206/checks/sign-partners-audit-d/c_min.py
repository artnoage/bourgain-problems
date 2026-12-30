# smallest eigenvalue on a P-fibre: min over t of lambda_min( P_{R^c} diag(theta(t+j/P)) P_{R^c} ) for the toy (P=81)
import numpy as np
P=81; eps2=.004
def f0(x): return np.where(x>0,np.exp(-1/np.maximum(x,1e-9)),0.0)
def sm(x): return f0(x)/(f0(x)+f0(1-x))
kap=6*eps2
def prof(x): return kap*sm(2*x)+(1-kap)*sm(2*x-1)
def rho(t): return prof((t-.30)/.03)*prof((.38-t)/.03)
def theta(t):
    tc=(t+.5)%1-.5; r=rho(t%1)
    return np.clip(sm((np.abs(tc)-.014)/.02),0,1)*np.where(r>=2*eps2,0,sm((2*eps2-r)/eps2))
r=np.arange(P); rp=np.minimum(r,P-r)
Rm=(r>3*P/8)&(r<5*P/8); R0=rp<=P/8
F=np.exp(-2j*np.pi*np.outer(r,r)/P)/np.sqrt(P)
for nm,R in (("R- (text: 3P/8<r<5P/8)",Rm),("R0 (text: |r|<=P/8)",R0),("toy: |r|>P/4",rp>P/4),("toy: |r|<=P/4",rp<=P/4)):
    B=F[~R].conj().T   # basis of functions with vhat=0 on R
    mn=1e9
    for t in np.linspace(0,1/P,161):
        M=B.conj().T@(theta(t+r/P)[:,None]*B); mn=min(mn,np.linalg.eigvalsh(M)[0])
    print(nm,R.sum(),"min eigenvalue %.3g"%mn)
