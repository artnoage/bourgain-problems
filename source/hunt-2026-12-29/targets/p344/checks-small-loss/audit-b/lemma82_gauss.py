# Lemma 8.2, exact one-Gaussian case: v_j = exp(-<A_j x,x>), A_j >= 0, A_j om_j = 0, |om_j - e_j| <= mu.
# ratio^2 = prod det(I+4A_j)^a / det(I+4 a sum A_j)
import numpy as np
from scipy.optimize import minimize
def build(p,n,mu):
    p=p.reshape(n,-1); A=[]
    for j in range(n):
        dv=p[j,:n].copy(); dv[j]=0; r=np.linalg.norm(dv)
        dv=mu*np.tanh(r)*dv/r if r>0 else dv
        om=dv; om[j]+=1; om/=np.linalg.norm(om)
        Pi=np.eye(n)-np.outer(om,om)
        B=p[j,n:n+n*n].reshape(n,n)
        s=np.exp(np.clip(p[j,-1],-8,8))
        A.append(s*Pi@(B.T@B)@Pi)
    return A
def logratio(p,n,a,mu):
    A=build(p,n,mu); I=np.eye(n)
    num=sum(a*np.linalg.slogdet(I+4*Aj)[1] for Aj in A)
    return 0.5*(num-np.linalg.slogdet(I+4*a*sum(A))[1])
rng=np.random.default_rng(5)
for n,a in ((3,.45),(3,.49),(4,.3),(4,.33)):
    for mu in (0.0,0.02,0.05,0.1,0.2,0.4,0.8):
        best=-9
        for t in range(24):
            p=rng.normal(size=n*(n+n*n+1))
            r=minimize(lambda p:-logratio(p,n,a,mu),p,method='L-BFGS-B',options={'maxiter':400})
            best=max(best,-r.fun)
        print('n',n,'a',a,'mu',mu,'sup ratio (one Gaussian) = %.4f'%np.exp(best),flush=True)
