# Lemma 2: exact identities (2.2),(2.3) in high precision; statistics of the ratio max_{w~y}|phi_i(w)|/|phi_i(y)|
import numpy as np, random, sys, time, math
from multiprocessing import Pool
import schur as S
from flint import arb, arb_mat, ctx
ctx.prec=300
def cantor(rng,k=40):
    return sum((2*rng.randint(0,1))*3.0**(-j) for j in range(1,k))
def law(rng,name,W):
    if name=='uniform': return rng.uniform(-W,W)
    if name=='cauchy': return W*math.tan(math.pi*(rng.random()-.5))
    if name=='cantor': return 2*W*(cantor(rng)-.5)
def nb(p): return [(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
def adj_det(M,n):
    # adjugate and determinant of a small arb matrix by cofactors
    def det(rows,cols):
        if not rows: return arb(1)
        r=rows[0]; t=arb(0)
        for j,c in enumerate(cols):
            t+=(-1)**j*M[r,c]*det(rows[1:],cols[:j]+cols[j+1:])
        return t
    R=list(range(n)); A=arb_mat(n,n,[0]*(n*n))
    for i in R:
        for j in R:
            A[j,i]=(-1)**(i+j)*det([r for r in R if r!=i],[c for c in R if c!=j])
    return A,det(R,R)
def identities(R,W,seed,name,ntest=3):
    rng=random.Random(seed); pts=S.box(R); V={p:law(rng,name,W) for p in pts}
    A,idx=S.ham(pts,V); ev,ph=np.linalg.eigh(A); Aa=arb_mat(A.tolist()); worst=0; mid=S.mid
    for t in range(ntest):
        i=rng.randrange(len(pts)); E,phi,res=S.refine(Aa,ev[i],ph[:,i],5); xi=pts[int(np.argmax(abs(ph[:,i])))]
        cand=[p for p in pts if S.dist(p,xi)>=3]; y=rng.choice(cand)
        if t==0: y=max(cand,key=lambda p:(max(abs(p[0]),abs(p[1])),min(abs(p[0]),abs(p[1])),S.dist(p,xi)))  # corner of the box
        Y=[w for w in nb(y) if w in idx]; Wp=[p for p in pts if p!=y and p not in Y]; n0=len(Y)
        B,idW=S.ham(Wp,V); Ba=arb_mat(B.tolist()); evW,phW=np.linalg.eigh(B); l=int(np.argmin(abs(evW-ev[i])))
        el,chi,resl=S.refine(Ba,evW[l],phW[:,l],5); n=len(Wp); I=arb_mat(n,n,[1 if a==b else 0 for a in range(n) for b in range(n)])
        T=arb_mat(n,n0,[0]*(n*n0))
        for a,w in enumerate(Y):
            for q in nb(w):
                if q in idW: T[idW[q],a]=1
        beta=mid(chi.transpose()*T); X=mid((Ba-I*E).solve(mid(T-chi*beta),algorithm='approx')); X=mid(X-chi*mid(chi.transpose()*X))
        Sm=mid(T.transpose()*X); M=arb_mat(n0,n0,[0]*(n0*n0))
        for a in range(n0):
            for b in range(n0): M[a,b]=Sm[a,b]+((E-arb(V[Y[a]])) if a==b else 0)
        Ad,Dl=adj_det(M,n0)
        phiY=arb_mat(n0,1,[phi[idx[w],0] for w in Y]); fy=phi[idx[y],0]
        a_=sum((chi[idW[p],0]*phi[idx[p],0] for p in Wp),arb(0))
        rhs=arb_mat(n0,1,[a_*beta[0,b]+fy for b in range(n0)])
        L=phiY*Dl; Rr=Ad*rhs; scale=max(abs(float(phiY[b,0])) for b in range(n0))
        e22=max(abs(float((L[b,0]-Rr[b,0]))) for b in range(n0))/(scale*max(abs(float(Dl)),1e-300))
        one=arb_mat(1,n0,[1]*n0); P=(one*(Ad*beta.transpose()))[0,0]; oao=(one*(Ad*one.transpose()))[0,0]
        e23=abs(float((Dl*(E-arb(V[y]))-oao)*fy-a_*P))/max(abs(float(a_*P)),1e-300)
        worst=max(worst,e22,e23)
        print('  %-7s R=%d y=%s n0=%d centre=%s |phi(y)|=%.1e |beta|=%.1e D_l=%.2e P_l/|beta|=%.2e  rel.err (2.2) %.0e (2.3) %.0e'%(name,R,y,n0,xi,abs(float(fy)),max(abs(float(beta[0,b])) for b in range(n0)),float(Dl),float(P)/max(abs(float(beta[0,b])) for b in range(n0)),e22,e23))
    return worst
def stats(args):
    R,W,seed,name=args; rng=random.Random(seed); pts=S.box(R); V={p:law(rng,name,W) for p in pts}
    A,idx=S.ham(pts,V); ev,ph=np.linalg.eigh(A); Aa=arb_mat(A.tolist()); out=[]
    for i in range(0,len(pts),3):
        E,phi,res=S.refine(Aa,ev[i],ph[:,i],4); f=[abs(float(phi[a,0])) for a in range(len(pts))]
        c=pts[int(np.argmax(f))]
        for y in pts:
            if S.dist(y,c)>=2: out.append(max(f[idx[w]] for w in nb(y) if w in idx)/f[idx[y]])
    return out
if __name__=='__main__':
    for name in ('uniform','cauchy','cantor'):
        print('max rel. error',name,identities(5,4.,7,name))
    with Pool(8) as P:
        for name in ('uniform','cauchy','cantor'):
            for R in (4,6):
                t=time.time(); r=np.array([x for o in P.map(stats,[(R,4.,100+s,name) for s in range(16)]) for x in o]); N=(2*R+1)**2
                q=np.quantile(r,[.5,.9,.99,.999,.9999]); lg=np.log(r)/math.log(N)
                tail=[float(np.mean(r>T)) for T in (10,100,1000,1e4,1e5)]
                print('%-7s R=%d N=%d samples %d  quantiles .5/.9/.99/.999/.9999: %s  max %.1e = N^%.2f ; P(ratio>10^k),k=1..5: %s [%.0fs]'%(name,R,N,len(r),' '.join('%.1e'%x for x in q),r.max(),lg.max(),' '.join('%.1e'%x for x in tail),time.time()-t),flush=True)
