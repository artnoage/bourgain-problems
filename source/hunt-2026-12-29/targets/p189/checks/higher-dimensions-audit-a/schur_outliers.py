# For the samples of schur_scale.py: relate the relative error of (3.1) to the quantities controlled by (A1)-(A3):
#   g1 = dist(E^U, sigma(H_{B_z'})), g2 = |tau_z-V_z| (>= dist(E^U, sigma(H_{B_z}))), g3 = gap of H_W at E^U
import numpy as np, random, sys, time
from multiprocessing import Pool
import schur as S
from flint import arb, arb_mat, ctx
ctx.prec=200
def one(args):
    s,seed,W=args; rng=random.Random(1000*seed+s); half=s//2; U=[(-s,0),(s,0)]
    xs=range(-s-half-2,s+half+3); ys=range(-half-2,s+4); Sset=[(x,y) for x in xs for y in ys]
    V={p:rng.uniform(-W,W) for p in Sset}; A,idx=S.ham(Sset,V); ev,ph=np.linalg.eigh(A)
    cen=[Sset[int(np.argmax(abs(ph[:,i])))] for i in range(len(Sset))]
    good=[i for i in range(len(Sset)) if all(s<=S.dist(cen[i],u) for u in U) and abs(cen[i][0])<=1]
    if not good: return []
    Aa=arb_mat(A.tolist()); SW=[p for p in Sset if p not in U]; B,idW=S.ham(SW,V); Ba=arb_mat(B.tolist()); evW,phW=np.linalg.eigh(B); out=[]
    for i in good[:4]:
        E,phi,_=S.refine(Aa,ev[i],ph[:,i],4); j=int(np.argmin(abs(evW-ev[i]))); EU,chi,_=S.refine(Ba,evW[j],phW[:,j],4)
        g3=np.sort(abs(evW-ev[i]))[1]; phiU=[phi[idx[u],0] for u in U]
        a_=sum((chi[idW[p],0]*phi[idx[p],0] for p in SW),arb(0)).mid()
        if float(a_)<0: chi=S.mid(chi*(-1))
        be=[]
        for u in U: be.append(sum((chi[idW[(u[0]+d[0],u[1]+d[1])],0] for d in ((1,0),(-1,0),(0,1),(0,-1))),arb(0)).mid())
        bmax=max(abs(float(b)) for b in be)
        for a,z in enumerate(U):
            Bz=[p for p in Sset if S.dist(p,z)<=half and p!=z]; C,idB=S.ham(Bz,V); evB=np.linalg.eigvalsh(C); Ca=arb_mat(C.tolist()); nb=len(Bz)
            Ib=arb_mat(nb,nb,[1 if x==y else 0 for x in range(nb) for y in range(nb)]); g=arb_mat(nb,1,[0]*nb)
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(z[0]+d[0],z[1]+d[1])
                if q in idB: g[idB[q],0]=1
            sv=S.mid((Ca-Ib*EU).solve(g,algorithm='approx')); tau=(EU+sum((x*y for x,y in zip(sv.entries(),g.entries())),arb(0))).mid()
            out.append((abs(float((phiU[a]-be[a]/(tau-arb(V[z])))/arb(bmax))),float(abs(evB-float(EU)).min()),abs(float(tau)-V[z]),g3))
    return out
if __name__=='__main__':
    with Pool(8) as P:
        for s in (4,6,8):
            M=np.array([x for o in P.map(one,[(s,k,8.) for k in range(64)]) for x in o]); M=M[np.argsort(-M[:,0])]
            print('s=6l\'=%d: %d values'%(s,len(M))); 
            for r in M[:6]: print('   rel.err %.1e   dist(E^U,sigma(H_{B_z\'})) %.1e   |tau-V_z| %.1e   gap of H_W %.1e'%tuple(r))
            for th in (0.0,0.01,0.03,0.1,0.3):
                K=M[(M[:,1]>=th)&(M[:,2]>=th)&(M[:,3]>=th)]
                if len(K): print('   all three >= %.2f: n=%4d  max err %.1e  median %.1e'%(th,len(K),K[:,0].max(),np.median(K[:,0])))
                else: print('   all three >= %.2f: n=   0'%th)
            sys.stdout.flush()
