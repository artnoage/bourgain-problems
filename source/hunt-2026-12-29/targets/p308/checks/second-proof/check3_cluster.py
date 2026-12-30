"""check3: Lemma 6.1 (formulas (i)-(iii)) and Lemma 6.2 (||Xi_*|| <= K N e^{-2 nu l} for EVERY exterior) on the lattice.
Cluster C={|y|<=2} minus corners, E=0, V=5 outside C (so E is in a gap), exterior = arbitrary passive self-energy Sigma on Y_2."""
import numpy as np
rng=np.random.default_rng(3); E=0.
def geom(l):
    S=[(a,b) for a in range(-l-2,l+3) for b in range(-l-2,l+3)]
    I=set(p for p in S if max(map(abs,p))<=l); nb=lambda p:[(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
    Y1=set(p for p in S if p not in I and any(q in I for q in nb(p)))
    Y2=set(q for p in Y1 for q in nb(p))-I-Y1
    C=[p for p in S if max(map(abs,p))<=2 and not (abs(p[0])==2 and abs(p[1])==2)]
    C.sort(key=lambda p:p!=(0,0)); sites=C+sorted(I-set(C))+sorted(Y1)+sorted(Y2); ix={p:i for i,p in enumerate(sites)}
    n=len(sites); A=np.zeros((n,n))
    for p in sites:
        for q in nb(p):
            if q in ix: A[ix[p],ix[q]]=1
    return sites,ix,A,len(C),len(I),len(Y1),len(Y2)
def zsharp(vout,Rbig=22):   # Z^sharp for V^sharp=vout outside C on a large box
    S=[(a,b) for a in range(-Rbig,Rbig+1) for b in range(-Rbig,Rbig+1)]
    return S
phi0=None
out=[]
w=0.05
# reference Z^0 from a large box (error e^{-2 nu 22})
s,ix,A,nC,nI,n1,n2=geom(16)
M=A[nC:,nC:]+5.*np.eye(len(s)-nC)-E*np.eye(len(s)-nC)
X=np.linalg.solve(M,A[nC:,:nC]); Z0=E*np.eye(nC)-A[:nC,:nC]+A[:nC,nC:]@X
Csites=s[:nC]; nu=np.arccosh(5/2-1)   # decay rate of (A+5)^{-1} along an axis: 2cosh(nu)+2=5
phi=np.array([np.exp(-0.7*(abs(p[0])+abs(p[1])))*(-1)**(p[0]+p[1])*(1+.1*rng.random()) for p in Csites]); phi/=phi[0]
def rand_sigma(n2,kind):
    U=rng.normal(size=(n2,n2)); U=(U+U.T)/2; P=rng.normal(size=(n2,3)); sc=10**rng.uniform(-2,3)
    if kind==0: return sc*(U+1j*P@P.T)
    if kind==1: return sc*U/np.sqrt(n2)+1e-9j*P@P.T
    return np.diag(rng.normal(size=n2)*sc)+0j
err=np.zeros(5)
for l in (4,5,6,7,8):
    s,ix,A,nC,nI,n1,n2=geom(l); n=len(s); assert s[:nC]==Csites; N=n1+n2; assert N==16*l+12
    mx=0
    for t in range(60):
        Sig=rand_sigma(n2,t%3)
        d=np.full(n,5.,complex); d[nI:]=0.3-1j*w     # ring at z=v_2-iw
        L=A+np.diag(d-E); L[-n2:,-n2:]-=Sig
        Go=np.linalg.inv(L[nC:,nC:]); Zc=E*np.eye(nC)-A[:nC,:nC]+A[:nC,nC:]@Go@A[nC:,:nC]; Xi=Zc-Z0
        mx=max(mx,np.linalg.norm(Xi,2))
        # formulas with random real ring values and a random phi near phi^0
        d2=d.copy(); d2[nI:]=rng.uniform(-1,1,N); iy=rng.integers(nI,n); 
        def full(v,open_=True):
            dd=d2.copy(); dd[iy]=v; ph=phiv; V=(Z0@ph)/ph; dd[:nC]=V; dd[0]=V[0]-1j*sg
            LL=A+np.diag(dd-E); LL[-n2:,-n2:]-=Sig; return LL
        sg=10**rng.uniform(-4,-1); phiv=phi*(1+.05*rng.uniform(-1,1,nC)); phiv[0]=1
        v=rng.uniform(-1,1); z=0.3-1j*w; LL=full(v); G=np.linalg.inv(LL)
        def parts(v):
            Lo=full(v)[nC:,nC:]; Go=np.linalg.inv(Lo); Xi=E*np.eye(nC)-A[:nC,:nC]+A[:nC,nC:]@Go@A[nC:,:nC]-Z0
            return Go,Xi,-(Go@A[nC:,:nC])
        Go,Xi,kap=parts(v); Mm=np.diag((Z0@phiv)/phiv)-Z0; X=Mm-Xi-1j*sg*np.diag(np.eye(nC)[0])
        Nn=np.zeros((nC,nC),complex); Nn[1:,1:]=np.linalg.inv(X[1:,1:]); pt=phiv+Nn@Xi@phiv
        q=-1j*sg-phiv@Xi@phiv-(Xi@phiv)@Nn@(Xi@phiv)
        rel=lambda a,b:np.abs(a-b).max()/np.abs(b).max()
        err[0]=max(err[0],rel(np.outer(pt,pt)/q+Nn,G[:nC,:nC]))
        err[1]=max(err[1],rel(kap@(pt/q),G[nC:,0]))
        err[2]=max(err[2],abs(np.linalg.det(X)/(q*np.linalg.det(X[1:,1:]))-1))
        Goz,Xz,kz=parts(z); k0=iy-nC; zo=z-1/Goz[k0,k0]; k=(z-zo)*kz[k0]; Rf=lambda v:(z-v)/((v-zo)*(z-zo))
        err[3]=max(err[3],np.abs(Xi-Xz-Rf(v)*np.outer(k,k)).max()/max(np.abs(Xi).max(),1e-300))
        Xx=Mm-Xz-1j*sg*np.diag(np.eye(nC)[0]); Nz=np.zeros((nC,nC),complex); Nz[1:,1:]=np.linalg.inv(Xx[1:,1:]); pz=phiv+Nz@Xz@phiv
        qz=-1j*sg-phiv@Xz@phiv-(Xz@phiv)@Nz@(Xz@phiv); p=(k@pz)**2; bb=k@Nz@k
        qv=qz-p*Rf(v)/(1-bb*Rf(v)); u2=sg*abs(p)/(abs(v-zo)**2*abs(1-bb*Rf(v))**2*abs(qv)**2)
        err[4]=max(err[4],abs(qv/q-1),abs(u2/(sg*abs(G[iy,0])**2)-1))
        iE=Csites.index((1,0)); assert np.abs(Xi[iE]).max()<1e-12 and np.abs(kap[:,iE]).max()<1e-12
    out.append((l,mx,mx*np.exp(2*nu*l)/N))
print("Lemma 6.1 rel.errors: (6.1) %.1e, G_j0 %.1e, det %.1e, (6.2) %.1e, (6.3) %.1e"%tuple(err))
print("Lemma 6.2: l, sup||Xi_*|| over 60 exteriors, the same divided by N e^{-2 nu l}  (nu=%.3f)"%nu)
for o in out: print("  %d  %.3e  %.3e"%o)
