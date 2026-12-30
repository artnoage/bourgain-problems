# Decay of the "negligible" quantities of Section 3 with the scale l: |x_i-z|>=6l', |z-z'|>=12l', ball radius 3l'  with small l' (l'=1,1.5,2,..)
import numpy as np, random, sys, time
from multiprocessing import Pool
import schur as S
from flint import arb, arb_mat, ctx
ctx.prec=300
def one(args):
    s,seed,W=args       # s = 6 l'
    rng=random.Random(1000*seed+s)
    half=s//2
    U=[(-s,0),(s,0)]      # mutual distance 2s = 12 l'
    xs=range(-s-half-2,s+half+3); ys=range(-half-2,s+4)
    Sset=[(x,y) for x in xs for y in ys]
    V={p:rng.uniform(-W,W) for p in Sset}
    A,idx=S.ham(Sset,V); ev,ph=np.linalg.eigh(A)
    cen=[Sset[int(np.argmax(abs(ph[:,i])))] for i in range(len(Sset))]
    good=[i for i in range(len(Sset)) if all(s<=S.dist(cen[i],u) for u in U) and abs(cen[i][0])<=1]
    if not good: return []
    Aa=arb_mat(A.tolist()); SW=[p for p in Sset if p not in U]
    B,idW=S.ham(SW,V); Ba=arb_mat(B.tolist()); evW,phW=np.linalg.eigh(B)
    out=[]
    for i in good[:3]:
        E,phi,res=S.refine(Aa,ev[i],ph[:,i],4)
        j=int(np.argmin(abs(evW-ev[i]))); EU,chi,resU=S.refine(Ba,evW[j],phW[:,j],4)
        n=len(SW); I=arb_mat(n,n,[1 if a==b else 0 for a in range(n) for b in range(n)]); m=len(U)
        T=arb_mat(n,m,[0]*(n*m))
        for a,u in enumerate(U):
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(u[0]+d[0],u[1]+d[1])
                if q in idW: T[idW[q],a]=1
        mid=S.mid
        beta=mid(chi.transpose()*T); GT=mid((Ba-I*E).solve(mid(T-chi*beta),algorithm='approx')); GT=mid(GT-chi*mid(chi.transpose()*GT))
        Sm=mid(T.transpose()*GT)
        phiU=arb_mat(m,1,[phi[idx[u],0] for u in U])
        a_=sum((chi[idW[p],0]*phi[idx[p],0] for p in SW),arb(0)).mid()
        if float(a_)<0: a_=-a_; chi=mid(chi*(-1)); beta=mid(beta*(-1))
        bmax=max(abs(float(beta[0,a])) for a in range(m)); e31=[]; dd=[]
        for a,z in enumerate(U):
            Bz=[p for p in Sset if S.dist(p,z)<=half and p!=z]
            C,idB=S.ham(Bz,V); Ca=arb_mat(C.tolist()); nb=len(Bz)
            Ib=arb_mat(nb,nb,[1 if x==y else 0 for x in range(nb) for y in range(nb)]); g=arb_mat(nb,1,[0]*nb)
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(z[0]+d[0],z[1]+d[1])
                if q in idB: g[idB[q],0]=1
            sv=mid((Ca-Ib*EU).solve(g,algorithm='approx'))
            tau=(EU+sum((x*y for x,y in zip(sv.entries(),g.entries())),arb(0))).mid()
            e31.append(abs(float((phiU[a,0]-beta[0,a]/(tau-arb(V[z])))/arb(bmax)))); dd.append(abs(float(Sm[a,a]+E-tau)))
        lhs=mid(Sm*phiU)+phiU*E
        e32=max(abs(float(lhs[a,0]-arb(V[u])*phiU[a,0]-a_*beta[0,a])) for a,u in enumerate(U))/bmax
        out.append((abs(float(EU-E)),float(1-a_),abs(float(Sm[0,1])),max(dd),max(e31),bmax,e32))
    return out
if __name__=='__main__':
    W=float(sys.argv[1]) if len(sys.argv)>1 else 8.
    with Pool(8) as P:
        for s in (4,6,8,10,12):
            t=time.time(); r=[x for o in P.map(one,[(s,k,W) for k in range(24)]) for x in o]
            M=np.array(r); 
            print('s=6l\'=%2d  samples %3d  median |E^U-E| %.1e  1-a %.1e  offdiag %.1e  |S_zz-tau| %.1e  (3.1) rel.err %.1e  maxbeta %.1e | max (3.1) %.1e  max (3.2) %.0e  [%.0fs]'%((s,len(r))+tuple(np.median(M[:,k]) for k in range(6))+(M[:,4].max(),M[:,6].max(),time.time()-t)),flush=True)
