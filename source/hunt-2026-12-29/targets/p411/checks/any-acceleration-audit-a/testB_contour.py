# Numerical check of the contour construction in Prop. 4.1 (signs, residues, size of the residual, role of relations)
import numpy as np
np.random.seed(1)
om=(np.sqrt(5)-1)/2
def box(v,x,M):
    n=np.arange(-M,M+1)
    H=np.diag(v(x+n*om))+np.diag(np.ones(2*M),1)+np.diag(np.ones(2*M),-1)
    return H
def construct(v1,v2,x,y,E,M,c7,nq=600,cut=None):
    A=box(v1,x,M);B=box(v2,y,M)
    ea,Va=np.linalg.eigh(A);eb,Vb=np.linalg.eigh(B)
    o=M # index of site 0
    SA=[i for i in range(len(ea)) if abs(Va[o,i])>=np.exp(-c7*M)]
    SB=[i for i in range(len(eb)) if abs(Vb[o,i])>=np.exp(-c7*M)]
    dmin=min(abs(ea[i]+eb[j]-E) for i in SA for j in SB)
    rho={i:min(1.0,min(abs(ea[i]-(E-eb[j])) for j in SB)) for i in SA}
    # lambda in [1/3,1/2] avoiding coincidences
    best=None
    for lam in np.linspace(1/3,1/2,2001):
        m=1e9
        for i in SA:
            d=np.abs(np.concatenate([ea,E-eb])-ea[i])
            m=min(m,np.min(np.abs(d-lam*rho[i]))/rho[i])
        if best is None or m>best[0]: best=(m,lam)
    lam=best[1]
    cents=np.array([ea[i] for i in SA]);rad=np.array([lam*rho[i] for i in SA])
    # quadrature on arcs: midpoint rule on each circle, keep only nodes outside the other discs (accuracy limited by arc end points)
    # to be exact compute arcs in the x variable: component boundaries are given by intersection points
    g=np.zeros((2*M+1,2*M+1),complex)
    L=0
    zs=[];ws=[]
    for k,(c,r) in enumerate(zip(cents,rad)):
        # intersection angles with other circles
        cuts=[0.0,np.pi]
        for l,(c2,r2) in enumerate(zip(cents,rad)):
            if l==k: continue
            d=c2-c
            if abs(d)<r+r2 and abs(d)>abs(r-r2):
                cosphi=(d*d+r*r-r2*r2)/(2*d*r)
                cuts.append(np.arccos(np.clip(cosphi,-1,1)))
        cuts=sorted(cuts)
        for a,b in zip(cuts[:-1],cuts[1:]):
            if b-a<1e-14: continue
            mid=c+r*np.exp(1j*(a+b)/2)
            if any(abs(mid-c2)<r2*(1-1e-13) for l,(c2,r2) in enumerate(zip(cents,rad)) if l!=k): continue
            # duplicates cannot occur (all centres different)
            t,w=np.polynomial.legendre.leggauss(24)
            # composite
            ns=2
            for s in range(ns):
                aa=a+(b-a)*s/ns;bb=a+(b-a)*(s+1)/ns
                ph=(aa+bb)/2+(bb-aa)/2*t
                z=c+r*np.exp(1j*ph);dz=1j*r*np.exp(1j*ph)*(bb-aa)/2*w
                zs+=list(z);ws+=list(dz)
                zs+=list(np.conj(z));ws+=list(-np.conj(dz)) # lower arc, orientation
    zs=np.array(zs);ws=np.array(ws)
    n=np.arange(-M,M+1)
    maxu=0
    res=0
    jj=np.arange(2*M+1)
    for i0 in range(0,len(zs),400):
        zz=zs[i0:i0+400];dd=ws[i0:i0+400]
        U=(Va*Va[o,:])@(1/(ea[:,None]-zz[None,:]))
        W=(Vb*Vb[o,:])@(1/(eb[:,None]-E+zz[None,:]))
        maxu=max(maxu,np.max(np.linalg.norm(U,axis=0)),np.max(np.linalg.norm(W,axis=0)))
        def cut(U):
            a=np.abs(U)
            rp=np.arange(o+M//4,o+3*M//4)
            np_=rp[np.argmin(np.maximum(a[rp],a[rp+1]),axis=0)]
            rm=np.arange(o-3*M//4,o-M//4+1)
            nm=rm[np.argmin(np.maximum(a[rm],a[rm-1]),axis=0)]
            mask=(jj[:,None]>=nm[None,:])&(jj[:,None]<=np_[None,:])
            return U*mask
        g+=(cut(U)*dd)@cut(W).T
    g=-g/(2j*np.pi)
    g=g.real
    # residual with the infinite operators: g is supported inside, so the box operator gives the same up to the boundary
    R=A@g+g@B-E*g
    R[o,o]-=1
    return dict(dmin=dmin,nSA=len(SA),nSB=len(SB),res=np.linalg.norm(R),normg=np.linalg.norm(g),length=np.sum(np.abs(ws)),maxu=maxu,sep=best[0])
lam=3.0
v=lambda x:2*lam*np.cos(2*np.pi*x)
gam=np.log(lam)
for M in (20,30,40,60):
    x=0.1234;y=0.777;E=1.3
    r=construct(v,v,x,y,E,M,0.12)
    print('generic M',M,{k:(float(f'{val:.3g}') if isinstance(val,float) else val) for k,val in r.items()}, 'e^{-gam M/4}=%.2g'%np.exp(-gam*M/4))
for M in (20,30,40):
    x=0.1234;y=x+0.5+1e-7;E=0.0
    r=construct(v,v,x,y,E,M,0.12)
    print('near relation y=x+1/2+1e-7, E=0: M',M,{k:(float(f'{val:.3g}') if isinstance(val,float) else val) for k,val in r.items()})
