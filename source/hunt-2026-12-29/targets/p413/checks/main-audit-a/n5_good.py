# N5: Lemma 5.1: residual of the explicit g and norm; near-resonant energies included
import numpy as np, scipy.linalg as sl
rng=np.random.default_rng(5)
w=(5**.5-1)/2; g3=1/20; b=.95
def modes(x,lam,M,box):
    n=np.arange(-box,box+1); e,u=sl.eigh_tridiagonal(np.cos(2*np.pi*(x+n*w)),np.full(2*box,1/lam))
    c=np.argmax(abs(u),axis=0)-box
    return n,e,u,c
def d(x): return abs(x-np.round(x))
for lam in (8,20,100):
  for M in (40,80):
    box=M+60; worst=(-99,-99); cnt=0
    for rep in range(60):
        x,y=rng.uniform(0,1,2)
        ks=np.arange(-4000,4001); kap=min((d(2*x-ks*w)*(1+abs(ks))**1.01).min(),(d(2*y-ks*w)*(1+abs(ks))**1.01).min())
        if kap<np.exp(-6*g3*M): continue
        n,e1,u1,_=modes(x,lam,M,box); n,e2,u2,_=modes(y,lam,M,box)
        # label a by N(E(x+a w))=1-2||x+a w||: order energies; here use weight at the origin instead: all modes with |psi(0)|>e^{-gamma2 M/4}
        p1=abs(u1[box]); p2=abs(u2[box]); I=np.where(p1>np.exp(-5*M/4))[0]; J=np.where(p2>np.exp(-5*M/4))[0]
        S=e1[I][:,None]+e2[J][None,:]
        # energy: random or almost resonant at distance about e^{-M^b/2}
        if rep%2: E=rng.uniform(-2,2)
        else: E=S.ravel()[np.argmax((p1[I][:,None]*p2[J][None,:]).ravel())]+np.exp(-M**b/2)*1.01
        if abs(S-E).min()<np.exp(-M**b/2): continue
        chi=(abs(n)<=M)
        G=(u1[box,I][:,None]*u2[box,J][None,:])/(S-E)
        gg=(u1[:,I]*chi[:,None])@G@(u2[:,J]*chi[:,None]).T
        V=np.cos(2*np.pi*(x+n*w))[:,None]+np.cos(2*np.pi*(y+n*w))[None,:]-E
        r=V*gg; r[1:]+=gg[:-1]/lam; r[:-1]+=gg[1:]/lam; r[:,1:]+=gg[:,:-1]/lam; r[:,:-1]+=gg[:,1:]/lam; r[box,box]-=1
        worst=max(worst,(np.log(np.linalg.norm(r)),np.log(np.linalg.norm(gg)))); cnt+=1
    print('lam',lam,'M',M,'cases',cnt,'max log residual %.2f (needed <= %.2f)  max log|g| %.2f (allowed %.2f)'%(worst[0],-4*g3*M,worst[1],M**b/2))
