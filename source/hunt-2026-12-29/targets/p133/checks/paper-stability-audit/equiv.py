"""||h||_{B_T} against |||h|||_T = ||h||_{X_N}+sum_{j<N} T^{(N-j)/2-1/4}|h^{(j)}(0)|  (N=8), h=k^j e^{-k^2/2} and a random mix; evidence only"""
import numpy as np, sympy as sp
N=8; k=sp.symbols('k',real=True)
def nodes():
    e=np.concatenate([[0],np.geomspace(1e-6,1,60),np.linspace(1,12,60)[1:]]); x,w=np.polynomial.legendre.leggauss(12); X=[];W=[]
    for a,b in zip(e[:-1],e[1:]): X.append((b-a)/2*x+(a+b)/2); W.append((b-a)/2*w)
    X=np.concatenate(X); W=np.concatenate(W); return np.concatenate([-X[::-1],X]),np.concatenate([W[::-1],W])
X,W=nodes()
def test(h,name):
    d=[h]
    for b in range(N): d.append(sp.expand(sp.diff(d[-1],k)))
    v=[sp.lambdify(k,g,'numpy')(X)*np.ones_like(X) for g in d]; tr=[abs(float(g.subs(k,0))) for g in d]
    xn=sum(np.sqrt(np.sum(W*(X**a*v[b])**2)) for b in range(N+1) for a in range(N+1-b))
    r=[]
    for T in 10.**np.arange(0,11,2):
        om=np.sqrt(X*X+1/T)/(1+X*X)
        B=sum(np.sqrt(np.sum(W*(om**(-(N-b))*v[b])**2)) for b in range(N+1))
        r.append(B/(xn+sum(T**((N-j)/2-.25)*tr[j] for j in range(N))))
    print(name,' '.join('%.3g'%x for x in r))
g=sp.exp(-k**2/2)
for j in range(0,10): test(k**j*g,'j=%d'%j)
rng=np.random.default_rng(1); test(sum(sp.Float(float(c))*k**j for j,c in enumerate(rng.normal(size=9)))*g,'mix')
