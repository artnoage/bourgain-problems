# Lemma 2.2: sum_b b^{1/2}|Omega_{b j1 j2 j3}| <= C (j1 j2 j3)^{1/2}; (6.17): sum_b [b] beta <= C3
import numpy as np
from sec2_test import Wmat, fixpoint, rs, patterns
Lm=400
M=4096   # quadrature points: exact for trig polynomials of degree < 2M
x=(np.arange(M)+0.5)*np.pi/M
l=np.arange(1,Lm+1)
S=np.sqrt(2/np.pi)*np.sin(np.outer(l,x))
worst=0; worst6=0
rng=np.random.default_rng(1)
for name,v in list(patterns(4*rs).items()):
    if name not in ('const','alt','randsign0','cphase0','cphase1','chirp'): continue
    W=Wmat(v,Lm)
    Psi={}; lam={}
    B=range(1,201)
    for j in B:
        Lam,eta=fixpoint(W,j)
        eta=np.where(l<=Lm,eta,0)
        c=1/np.sqrt(np.sum(eta**2))
        Psi[j]=c*(eta@S); lam[j]=np.sqrt(Lam)
    PB=np.array([Psi[b] for b in B]); lb=np.array([abs(lam[b]) for b in B])
    for (a,b,c) in [(1,1,1),(1,2,3),(2,2,2),(5,5,5),(10,3,1),(1,1,20),(30,30,30),(40,1,1),(50,50,1),(20,21,22),(60,60,60)]:
        f=Psi[a]*Psi[b]*Psi[c]
        Om=np.abs(PB@f)*np.pi/M
        val=(np.sqrt(np.array(B))*Om).sum()/np.sqrt(a*b*c)
        val6=(2*np.array(B)*Om/np.sqrt(16*lb*abs(lam[a]*lam[b]*lam[c]))).sum()
        worst=max(worst,val); worst6=max(worst6,val6)
print("max of sum_b b^{1/2}|Omega|/(j1j2j3)^{1/2} (b<=200, sample) = %.4f ; paper's constant 160*8*sqrt3*125=%.0f"%(worst,160*8*np.sqrt(3)*125))
print("max of sum_b [b] beta (2 signs) = %.4f"%worst6)
# (2.7)
m=0
for j in range(1,400):
    L=np.arange(1,400001.0); d=np.abs(L*L-j*j); d[j-1]=1
    m=max(m,(np.sqrt(L/j)/d).sum())
print("max_j<400 of sum_l e_jl (l/j)^{1/2} = %.4f (<=5)"%m)
m=0
for j in range(1,2000):
    L=np.arange(1,200001.0); d=np.abs(L*L-j*j); d[j-1]=np.inf
    m=max(m,(1/d).sum())
print("max_j of sum_{l!=j}1/|l^2-j^2| = %.4f (<=2)"%m)
