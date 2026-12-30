import numpy as np, sympy as sp
from waves import *
W=Waves(L=16,ny=36,K=18,nk=30,n=20)
y,wy,k,wk=W.y,W.wy,W.k,W.wk
print('odd in k: max|p(y,0)|',max(np.abs(W.p0[s]).max() for s in '+-'))
# kernel basis on y>0
Q=3**.25/np.sqrt(np.cosh(2*y)); th=-np.tanh(2*y); Qp=th*Q; LQ=Q/2+y*Qp
# rho: solve L_+ rho=y^2 Q even decaying, by finite element / shooting: use series approach via Green: do dense collocation
from scipy.integrate import solve_bvp
def rhs(x,v): 
    w=1/np.cosh(2*x)**2; q=3**.25/np.sqrt(np.cosh(2*x)); return np.vstack([v[1],v[0]-15*w*v[0]-x*x*q])
xx=np.linspace(0,16,4000)
sol=solve_bvp(rhs,lambda a,b:np.array([a[1],b[1]+b[0]]),xx,np.vstack([xx**3*np.exp(-xx)/3,0*xx]),tol=1e-11,max_nodes=200000)
rho=sol.sol(y)[0]; print('rho ok',sol.status, ' <rho,Q>=',2*np.sum(wy*rho*Q),' 1/2||yQ||^2=',np.sum(wy*(y*Q)**2))
basis={'+':[1j*Q,LQ+0j,1j*y*y*Q,rho+0j],'-':[Qp+0j,1j*y*Q]}
Om=lambda f,g: 2*np.imag(np.sum(wy*f*np.conj(g)))
def P0(f):
    out={}
    for s in '+-':
        B=basis[s]; M=np.array([[Om(a,b) for b in B] for a in B]); r=np.array([Om(f[s],b) for b in B])  # f=sum c_i n_i: Om(f,b_j)=sum c_i M_ij
        c=np.linalg.solve(M.T,r); out[s]=sum(ci*bi for ci,bi in zip(c,B))
    return out
nrm=lambda f: np.sqrt(sum(2*np.sum(wy*np.abs(f[s])**2) for s in '+-'))
# F kills the kernel
for s in '+-':
    for b in basis[s]:
        h=W.F({'+':b if s=='+' else 0*b,'-':b if s=='-' else 0*b}); print('|F[n]|_inf for kernel element',s,np.abs(h[s]).max())
# GF = I-P0
for f in [{'+':np.exp(-y**2)*(1+2j*y**2),'-':y*np.exp(-y**2/2)*(1-0.3j)},{'+':np.exp(-(y-1)**2*2)+np.exp(-(y+1)**2*2)+0j,'-':1j*(np.exp(-(y-1)**2*2)-np.exp(-(y+1)**2*2))}]:
    g=W.G(W.F(f)); p=P0(f); d={s:f[s]-p[s]-g[s] for s in '+-'}; print('||f||',nrm(f),' ||P0 f||',nrm(p),' ||f-P0f-GFf||',nrm(d))
# FG = I
h={'+':k*np.exp(-k*k)*(1+.5j*k*k),'-':k**3*np.exp(-k*k)*(2-1j)}
g=W.G(h); h2=W.F(g); print('|FGh-h|_inf',[np.abs(h2[s]-h[s]).max() for s in '+-'], '|h|',[np.abs(h[s]).max() for s in '+-'])
