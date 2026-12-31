# same stress test with rho: F -> U(2): random starts and local maximisation of the spectral radius
import numpy as np
from scipy.optimize import minimize
from t_spec_fn import setup
from ps import G,I,bar,J,delta
rng=np.random.default_rng(5)
def U(p):
    a,b,c,d=p; return np.exp(1j*d)*np.array([[np.cos(a)*np.exp(1j*b),np.sin(a)*np.exp(1j*c)],[-np.sin(a)*np.exp(-1j*c),np.cos(a)*np.exp(-1j*b)]])
for b in (4,8,16,32):
    n=int(12+0.75*b); nodes,P=setup(n)
    B={(i,j):(J(G[i],nodes[j])**(delta+1j*b))[:,None]*P[i,j] for j in range(4) for i in range(4) if i!=bar(j)}
    def rad(p):
        u=[U(p[:4]),U(p[4:])]; R=[u[0].conj().T,u[1].conj().T,u[0],u[1]]
        M=np.zeros((8*n,8*n),complex)
        for (i,j),X in B.items(): M[2*j*n:2*(j+1)*n,2*i*n:2*(i+1)*n]=np.kron(X,R[i])
        return np.abs(np.linalg.eigvals(M)).max()
    S=[rng.uniform(0,2*np.pi,8) for _ in range(40)]; v=[rad(s) for s in S]; k=np.argsort(v)[::-1][:2]
    m=0
    for q in k:
        o=minimize(lambda t:-rad(t),S[q],method='Nelder-Mead',options=dict(maxiter=150,xatol=1e-2,fatol=1e-4)); m=max(m,-o.fun)
    print("b",b,"n",n,"random U(2) max",round(max(v),4),"after local search",round(m,4),flush=True)
