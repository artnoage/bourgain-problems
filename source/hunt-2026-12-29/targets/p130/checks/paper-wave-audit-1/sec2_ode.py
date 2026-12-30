# Independent check of Lemma 2.1(d), (2.5): Chebyshev collocation for -y''+Vy=E y, y(0)=y(pi)=0, against the fixed point.
import numpy as np, scipy.linalg as sla
from sec2_test import Wmat, fixpoint, dLam, rs
rng=np.random.default_rng(7)
def cheb(N):
    x=np.cos(np.pi*np.arange(N+1)/N)
    c=np.hstack([2,np.ones(N-1),2])*(-1)**np.arange(N+1)
    X=np.tile(x,(N+1,1)).T; dX=X-X.T
    D=np.outer(c,1/c)/(dX+np.eye(N+1)); D-=np.diag(D.sum(axis=1)); return D,x
Nc=160; D,x=cheb(Nc); t=(x+1)*np.pi/2; D2=(D@D)*(2/np.pi)**2
Lm=300
for trial in range(5):
    nm=30
    w=rng.uniform(-1,1,nm); w*=rs/np.abs(w).sum()*rng.uniform(0.5,1)
    if trial==3: w=np.zeros(nm); w[0]=rs
    if trial==4: w=np.zeros(nm); w[2]=-rs
    v=np.zeros(Lm+1,dtype=complex); v[1:nm+1]=w
    V=-2*sum(w[i-1]*np.cos(2*i*t) for i in range(1,nm+1))
    A=-D2+np.diag(V); A=A[1:-1,1:-1]
    E=np.sort(sla.eigvals(A).real)
    W=Wmat(v,Lm)
    err=0; mm=0
    for j in range(1,31):
        Lam,eta=fixpoint(W,j)
        err=max(err,abs(Lam-E[j-1])); mm=max(mm,abs(np.sqrt(Lam)-j)*j)
    print("trial",trial,"max|Lambda_j(fixpt)-E_j(ODE)| (j<=30) = %.2e ; max j|lambda_j-j| = %.2e (1/160=%.2e)"%(err,mm,1/160))
