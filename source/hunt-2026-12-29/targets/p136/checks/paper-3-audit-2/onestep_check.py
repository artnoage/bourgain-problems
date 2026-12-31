# Proposition 6.2: check of the identity behind (6.5)-(6.7) on a toy resonant system, d=1, all brackets computed from the definitions.
import itertools, random, cmath, math
import numpy as np
random.seed(3); np.random.seed(3)
def resonant(B,j):
    idx={}
    for n in itertools.combinations_with_replacement(B,j):
        idx.setdefault((sum(n),sum(x*x for x in n)),[]).append(n)
    for v in idx.values():
        for a in v:
            for b in v:
                if a<b: yield a,b
def run(nu,lam,eta,B,seed):
    rng=np.random.default_rng(seed)
    j=nu+1; k=2*nu+2; pos={b:i for i,b in enumerate(B)}
    mons=[]
    for a,b in resonant(B,j):
        c=rng.normal()+1j*rng.normal(); mons.append((a,b,c)); mons.append((b,a,c.conjugate()))
    A=np.zeros((len(mons),len(B)),int); C=np.zeros_like(A); co=np.array([m[2] for m in mons])
    for i,(a,b,c) in enumerate(mons):
        for x in a: A[i,pos[x]]+=1
        for x in b: C[i,pos[x]]+=1
    kap=C-A
    def g_terms(z): return co*np.prod(z[None,:]**A,axis=1)*np.prod(z.conj()[None,:]**C,axis=1)
    def dz(terms,z):   # d/dz_n of sum terms ; terms monomial
        return (terms[:,None]*A/z[None,:]).sum(0), (terms[:,None]*C/z.conj()[None,:]).sum(0)
    def grad_h0(z):
        J=abs(z)**2; M=J.sum(); f=2*lam*M-lam*J
        return f*z.conj(), f*z          # d/dz, d/dzbar
    def br(X,Y): return -1j*(X[0]*Y[1]-X[1]*Y[0]).sum()
    z=(rng.normal(size=len(B))+1j*rng.normal(size=len(B))); z*=1/np.linalg.norm(z)
    J=abs(z)**2
    # J*: perturb J, r = something
    r=0.02; pert=rng.normal(size=len(B)); Js=J+pert/np.linalg.norm(pert)*1.4*r
    T=g_terms(z); g=T.sum()
    dg=dz(T,z); dh=grad_h0(z)
    H=(eta*dh[0]+eta**nu*dg[0], eta*dh[1]+eta**nu*dg[1])
    dJ=lambda n:(np.where(np.arange(len(B))==n,z.conj(),0),np.where(np.arange(len(B))==n,z,0))
    Jdot=np.array([br(dJ(n),H) for n in range(len(B))])
    lhs=2*((J-Js)*Jdot).sum()
    kJ=kap@J; kJs=kap@Js
    Nst=abs(kJs)>2*k*r
    psi=np.where(Nst,kJs/np.where(kJ==0,1,kJ),0)
    assert ((psi[Nst]>=4/7)&(psi[Nst]<=4)).all()
    G=(psi*T).sum()
    # gradient of G: psi depends on J
    dGz,dGzb=dz(psi*T,z)
    dpsi=np.where(Nst[:,None],-kJs[:,None]*kap/np.where(kJ==0,1,kJ)[:,None]**2,0)
    v=(T[:,None]*dpsi).sum(0); dG=(dGz+v*z.conj(),dGzb+v*z)
    assert abs(dpsi).max()<=8/r
    gdot=br(dg,H); Gdot=br(dG,H)
    rem=(2j*eta**nu*(kJs*T)[~Nst]).sum()
    E3=2*eta**(nu-1)/lam*eta**nu*br(dG,dg)
    rhs=2*eta**(nu-1)/lam*gdot-2*eta**(nu-1)/lam*Gdot+E3+rem
    # individual identities
    id1=abs(br(dg,dh)-(-1j*lam*(kJ*T)).sum())
    return abs(lhs-rhs)/max(abs(lhs),1e-300), id1, Nst.sum(), len(mons), abs(lhs)
for nu,B in ((2,range(-4,5)),(3,range(-3,4))):
    for seed in range(4):
        for lam in (1.0,-0.7):
            print("nu=%d lam=%.1f: relative error of the identity %.1e, of (6.1) %.1e, |N*|=%d of %d monomials, |lhs|=%.2e"%((nu,lam)+run(nu,lam,0.01,list(B),seed)))
