# Test of formula (3.2) (exact) and (3.1) (error relative to max|beta|), and of Lemma 4(i),(ii),(iv), D=2.
# High precision with python-flint (arb matrices, midpoint arithmetic only: numerical test, not a proof).
import sys, numpy as np, random, time
from flint import arb, arb_mat, ctx
ctx.prec = 700
def box(R): return [(x,y) for x in range(-R,R+1) for y in range(-R,R+1)]
def ham(S,V):
    idx={p:i for i,p in enumerate(S)}
    n=len(S); A=np.zeros((n,n))
    for p,i in idx.items():
        A[i,i]=V[p]
        for d in ((1,0),(0,1)):
            q=(p[0]+d[0],p[1]+d[1])
            if q in idx: A[i,idx[q]]=A[idx[q],i]=1.0
    return A,idx
def mid(M):
    return arb_mat(M.nrows(),M.ncols(),[x.mid() for x in M.entries()])
def refine(Aarb,E0,phi0,it=6):
    n=Aarb.nrows()
    v=arb_mat(n,1,[arb(float(x)) for x in phi0]); E=arb(float(E0))
    I=arb_mat(n,n,[1 if i==j else 0 for i in range(n) for j in range(n)])
    for k in range(it):
        w=(Aarb-I*(E+arb(2)**(-600))).solve(v,algorithm='approx') if k>0 else (Aarb-I*(E+arb(2)**(-40))).solve(v,algorithm='approx')
        w=mid(w)
        nr=sum((x*x for x in w.entries()),arb(0)).sqrt().mid()
        v=mid(w*(1/nr).mid())
        Av=mid(Aarb*v)
        E=sum((a*b for a,b in zip(v.entries(),Av.entries())),arb(0)).mid()
    r=mid(Aarb*v-v*E); res=max(abs(float(x)) if abs(float(x))>0 else 0. for x in r.entries())
    return E,v,res
def dist(p,q): return max(abs(p[0]-q[0]),abs(p[1]-q[1]))
def run(R,W,U,seed,law='uniform'):
    rng=random.Random(seed)
    S=box(R)
    if law=='uniform': V={p:rng.uniform(-W,W) for p in S}
    elif law=='cauchy':
        import math
        V={p:W*math.tan(math.pi*(rng.random()-.5))/3 for p in S}
    A,idx=ham(S,V); Aa=arb_mat(A.tolist())
    ev,ph=np.linalg.eigh(A)
    cen=[S[int(np.argmax(abs(ph[:,i])))] for i in range(len(S))]
    SW=[p for p in S if p not in U]
    B,idW=ham(SW,V); Ba=arb_mat(B.tolist()); evW,phW=np.linalg.eigh(B)
    good=[i for i in range(len(S)) if all(dist(cen[i],u)>=5 for u in U)]
    out=[]
    for i in good[:: max(1,len(good)//6)]:
        E,phi,res=refine(Aa,ev[i],ph[:,i])
        j=int(np.argmin(abs(evW-ev[i])))
        EU,chi,resU=refine(Ba,evW[j],phW[:,j])
        # G = sum_{l != j} chi_l chi_l^t/(e_l-E) :  G f = (H_W-E)^{-1}(f - <chi,f>chi)   (projected)
        n=len(SW); I=arb_mat(n,n,[1 if a==b else 0 for a in range(n) for b in range(n)])
        m=len(U); T=arb_mat(n,m,[0]*(n*m))
        for a,u in enumerate(U):
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(u[0]+d[0],u[1]+d[1])
                if q in idW: T[idW[q],a]=1
        beta=mid(chi.transpose()*T)       # 1 x m
        PT=mid(T-chi*beta)
        GT=mid((Ba-I*E).solve(PT,algorithm='approx'))
        GT=mid(GT-chi*mid(chi.transpose()*GT))
        Sm=mid(T.transpose()*GT)
        for a in range(m): Sm[a,a]=(Sm[a,a]+E).mid()
        phiU=arb_mat(m,1,[phi[idx[u],0] for u in U])
        a_=sum((chi[idW[p],0]*phi[idx[p],0] for p in SW),arb(0)).mid()
        if float(a_)<0:
            a_=-a_; chi=mid(chi*(-1)); beta=mid(beta*(-1))
        lhs=mid(Sm*phiU)
        err32=max(abs(float((lhs[a,0]-arb(V[u])*phiU[a,0]-a_*beta[0,a]))) for a,u in enumerate(U))
        bmax=max(abs(float(beta[0,a])) for a in range(m))
        # tau: Phi_z(E^U) with ball radius r
        rr=4; e31=[]; taus=[]
        for a,z in enumerate(U):
            Bz=[p for p in S if dist(p,z)<=rr and p!=z]
            C,idB=ham(Bz,V); Ca=arb_mat(C.tolist()); nb=len(Bz)
            Ib=arb_mat(nb,nb,[1 if x==y else 0 for x in range(nb) for y in range(nb)])
            g=arb_mat(nb,1,[0]*nb)
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(z[0]+d[0],z[1]+d[1])
                if q in idB: g[idB[q],0]=1
            s=mid((Ca-Ib*EU).solve(g,algorithm='approx'))
            tau=(EU+sum((x*y for x,y in zip(s.entries(),g.entries())),arb(0))).mid(); taus.append(float(tau))
            e31.append(abs(float((phiU[a,0]-beta[0,a]/(tau-arb(V[z])))/arb(bmax))))
        off=max([abs(float(Sm[a,b])) for a in range(m) for b in range(m) if a!=b] or [0])
        dd=max(abs(float(Sm[a,a])-taus[a]) for a in range(m))
        out.append((i,cen[i],float(EU-E),err32/bmax,float(1-a_),off,dd,max(e31),bmax,res))
    return out,len(good)
if __name__=='__main__':
    for (R,W,U,law) in [(7,8.0,[(-3,-3),(4,-3),(-3,4)],'uniform'),(8,8.0,[(-4,-4),(4,-4),(-4,4),(4,4)],'uniform'),(8,6.0,[(-4,-4),(4,-4),(-4,4),(4,4)],'cauchy')]:
        for seed in (1,2):
            t=time.time(); o,ng=run(R,W,U,seed,law)
            print(f'R={R} W={W} law={law} U={U} seed={seed}  #i with |x_i-z|>=5: {ng}   time {time.time()-t:.1f}s')
            print('   i  centre     E^U-E      (3.2)err/maxb   1-a       offdiag S   |S_zz-tau|  (3.1)err/maxb  maxbeta    resid')
            for r in o: print('  %3d %-9s %10.2e  %10.2e   %9.2e  %9.2e  %9.2e   %9.2e    %9.2e  %8.1e'%r)
