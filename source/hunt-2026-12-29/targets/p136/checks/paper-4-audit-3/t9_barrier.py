# (b) Lemma 2.4(b): numerical search for a small value of eta = I/sqrt(w) over curves and starting points. Only the w-part of G_i is kept (a lower bound), so L_1 is a free parameter.
# Ratio = eta * K_c^4 / r^4; the lemma claims ratio >= c_1 = 160^-4 = 1.5e-9. Local minimisation: evidence only.
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(7); print("c_1 = %.2e"%160.**-4)
def run(m,i,L1,cw,sgn,tries,M=8,sub=12):
    K=m+2; dim=2*m+3; x=i*2.0**-m; th=[x]
    for j in range(m+1): th.append(min(th[-1],2.0**-j-th[-1]))
    v=np.array([2.0**-j for j in range(m+1)]+th); ck=np.concatenate([cw[:m+1],cw]); sq=np.sqrt(ck); n=(v/sq)/np.linalg.norm(v/sq)
    A=np.zeros((m+1,dim)); B=np.zeros((m+1,dim)); y=lambda j: m+1+j
    for j in range(m+1): A[j,y(j+1)]+=1; A[j,y(j)]-=1; B[j,y(j+1)]+=1; B[j,y(j)]+=1; B[j,j]-=1
    A=A*sq; B=B*sq; r=.1; Kc=np.sqrt(cw.max())*K; t=(np.arange(sub)+.5)/sub
    def xi(z):
        yy=z[:m+1]; yy=r*yy/np.abs(yy).max(); e=r/(2*K)*np.tanh(z[m+1:2*m+2]); d=[0.]
        for j in range(m): d.append((d[-1]-e[j])/2)
        return np.concatenate([d,yy,[e[m]]])/sq
    def f(z):
        p=z[2*m+2:].reshape(M,dim); p=p-np.outer(p@n,n); g=np.sqrt(1+(p**2).sum(1)); w=sgn*(n+p)/g[:,None]; ds=L1/M
        start=xi(z)+np.vstack([np.zeros(dim),np.cumsum(w*ds,0)[:-1]]); pts=start[:,None,:]+w[:,None,:]*(t[None,:,None]*ds)
        return L1*ds*(1-1/g).sum()+(1/L1)*ds/sub*((1-np.cos(pts@A.T))*(1-np.cos(pts@B.T))).sum()
    best=9
    for _ in range(tries):
        z=np.concatenate([rng.normal(size=2*m+2),1e-3*rng.normal(size=M*dim)]); best=min(best,minimize(f,z,method='L-BFGS-B',options=dict(maxiter=150,maxfun=60000)).fun)
    return best*Kc**4/r**4
for m in (1,2):
    for name,cw in (("weights 1",np.ones(m+2)),("weights 1..100",np.concatenate([[1.],np.full(m+1,100.)]))):
        res=[(run(m,i,L1,cw,sg,3),i,L1,sg) for i in range(2**(m-1)+1) for L1 in (1.,30.) for sg in (1,-1)]
        print("m=%d, %s: smallest ratio %.2e at (i,L_1,sign)=%s"%(m,name,min(res)[0],min(res)[1:]))
