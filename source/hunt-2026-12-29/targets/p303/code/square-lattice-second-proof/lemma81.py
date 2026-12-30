"""Independent enumeration for Lemma 8.1 and Lemma F.
V (dim 7, signature (1,6)); X given by Y=(X,h1),(X,h2),(X,b2),(X,rho_1..4^{(1)}).  delta=D_-/2 : integers (mu1,mu2,mb2,m1..m4), delta^2=-2.
J_i subset of {1,2}: rho_i^{(1)} resp. rho_i^{(2)} belongs to Sigma.   text: a_1,c_1 <-> rho^{(1)}, a_2,c_2 <-> rho^{(2)}
Everything exact (fractions)."""
from fractions import Fraction as Fr
import itertools, sys
from multiprocessing import Pool
names=['h1','h2','b2','r1','r2','r3','r4']
G=[[Fr(0)]*7 for _ in range(7)]
G[0][0]=G[1][1]=Fr(-1,2); G[0][1]=G[1][0]=Fr(1,2); G[2][2]=Fr(-2); G[1][2]=G[2][1]=Fr(1)
for i in range(3,7): G[i][i]=Fr(-2)
def inv(A):
    n=len(A); M=[list(A[i])+[Fr(int(i==j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p=next(r for r in range(c,n) if M[r][c]!=0); M[c],M[p]=M[p],M[c]; q=M[c][c]; M[c]=[x/q for x in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0: f=M[r][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [row[n:] for row in M]
Gi=inv(G)
def ip(Y,Z): return sum(Y[i]*Gi[i][j]*Z[j] for i in range(7) for j in range(7) if Gi[i][j]!=0 and Y[i]!=0 and Z[j]!=0)
# generators as value vectors (S,.) on the base = rows of G ; functional X->(X,S) = coefficient vector on Y
E=lambda k:[Fr(int(i==k)) for i in range(7)]
F={'h1':E(0),'h2':E(1),'b2':E(2)}
for i in range(1,5): F['r%d_1'%i]=E(2+i); F['r%d_2'%i]=[Fr(1),Fr(1),Fr(0)]+[Fr(-int(k==i)) for k in range(1,5)]
F['b1']=[Fr(2)-2,Fr(2),Fr(1)]+[Fr(-1,2)]*4     # b1=b2+2n-2h1-1/2 sum rho^{(1)}
def nullspace(rows,n):
    M=[list(r) for r in rows]; piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; q=M[r][c]; M[r]=[x/q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0: f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    free=[c for c in range(n) if c not in piv]; out=[]
    for f in free:
        v=[Fr(0)]*n; v[f]=Fr(1)
        for i,c in enumerate(piv): v[c]=-M[i][f]
        out.append(v)
    return out,len(piv)
def analyse(arg):
    """arg=(delta values, J, hset) -> dict"""
    d,J,useh=arg
    dl=[sum(Gi[i][j]*d[j] for j in range(7)) for i in range(7)]           # (X,delta)=dl.Y
    S=['b1','b2']+['r%d_%d'%(i+1,j) for i in range(4) for j in J[i]]
    mu1,mu2=d[0],d[1]
    if useh=='all': S+=['h1','h2']
    else: S+=[h for h,m in (('h1',mu1),('h2',mu2)) if m==0]
    rows=[F[s] for s in S]
    _,rk=nullspace(rows+[dl],7); W_full=(rk==7)
    res={'S':S,'W':W_full}
    if not W_full: return res
    rays=[]
    for sub in itertools.combinations(range(len(S)),5):
        ns,r=nullspace([rows[i] for i in sub]+[dl],7)
        if r!=6: continue
        v=ns[0]
        for sg in (1,-1):
            w=[sg*x for x in v]; val=[sum(a*b for a,b in zip(rows[i],w)) for i in range(len(S))]
            if all(x>=0 for x in val):
                m=max(val); w=[x/m for x in w]
                if w not in rays: rays.append(w)
    res['rays']=rays; res['norms']=[ip(w,w) for w in rays]
    # interior of the cone nonempty?
    if rays:
        c=[sum(w[k] for w in rays) for k in range(7)]
        res['interior']=all(sum(a*b for a,b in zip(r,c))>0 for r in rows)
    else: res['interior']=False
    return res
def timelike_interior(res,tries=0):
    """is there X in the open cone with X^2>0 ?  maximise X^2 over the simplex of ray combinations (concave on the forward cone); numerically"""
    import numpy as np
    from scipy.optimize import minimize
    R=np.array([[float(x) for x in w] for w in res['rays']]); Q=np.array([[float(x) for x in r] for r in Gi]); B=R@Q@R.T; n=len(R)
    best=-1e9
    rng=np.random.default_rng(0)
    starts=[np.ones(n)/n]+[np.eye(n)[i]*0.9+0.1/n for i in range(n)]+[rng.dirichlet(np.ones(n)) for _ in range(6)]
    for x0 in starts:
        r=minimize(lambda x:-(x@B@x),x0,jac=lambda x:-2*B@x,bounds=[(0,1)]*n,constraints=[{'type':'eq','fun':lambda x:x.sum()-1,'jac':lambda x:np.ones(n)}],method='SLSQP')
        best=max(best,-r.fun)
        if best>1e-9: break
    return best
def deltas(Mmax,B):
    for M in range(0,Mmax+1):
        for mu1 in (range(-1,2) if M==0 else range(-1,M+2)):
            mu2=M-mu1
            for m in itertools.product(range(-B,M+B+1),repeat=4):
                t=4*mu1*mu1+sum(x*x for x in m)
                if M==0:
                    if t!=4: continue
                    if sum(m)%2: continue
                    for mb2 in range(-8,9): yield (mu1,mu2,mb2)+m
                else:
                    t-=4*M*M+4
                    if t%(4*M) or sum(m)%2: continue
                    yield (mu1,mu2,t//(4*M))+m
if __name__=='__main__':
    Mmax=int(sys.argv[1]); B=int(sys.argv[2]); mode=sys.argv[3]
    if mode=='P0': Js=[((1,),(1,),(2,),(2,))]
    if mode=='text':  # all Sigma of the text without R: J_i in {empty,1,2}, at most two of each
        Js=sorted(set(J for J in itertools.product(((),(1,),(2,)),repeat=4) if J.count((1,))<=2 and J.count((2,))<=2 and list(J)==sorted(J)))
    args=[]
    for d in deltas(Mmax,B):
        mu1,mu2,mb2=d[:3]; mb1=2*(mu1+mu2)-2*mu1-sum(d[3:])//2+mb2
        if mb1<-1 or mb2<-1: continue
        for J in Js:
            # necessary for nonempty: m_S>=-1 ; symmetric patterns: sort equal J
            ok=True
            for i in range(4):
                for j in J[i]:
                    if (d[3+i] if j==1 else mu1+mu2-d[3+i])<-1: ok=False
                if i<3 and J[i]==J[i+1] and d[3+i]>d[4+i]: ok=False
            if ok: args.append((d,J,'typeH'))
    print('patterns to test',len(args),flush=True)
    with Pool(8) as p: R=p.map(analyse,args,chunksize=50)
    nW=sum(r['W'] for r in R); nonempty=0; bad=[]; stat={}
    todo=[(a,r) for a,r in zip(args,R) if r['W'] and r['interior']]
    with Pool(8) as p: T=p.map(timelike_interior,[r for _,r in todo],chunksize=20)
    for (a,r),t in zip(todo,T):
        d=a[0]; ty=''.join('H' if m==0 else 'D' for m in d[:2]); 
        has=any(n<0 for n in r['norms'])
        key=(ty,'W=T','nonempty' if t>1e-9 else 'EMPTY (max X^2=%.0e)'%t if t<-1e-9 else 'boundary','e exists' if has else 'NO e')
        stat[key]=stat.get(key,0)+1
        if t>1e-9 and not has: bad.append(a)
    print('W=T_-:',nW,' with interior',len(todo))
    agg={}
    for k,v in stat.items():
        kk=(k[0],'nonempty' if k[2]=='nonempty' else 'boundary' if k[2]=='boundary' else 'empty',k[3]); agg[kk]=agg.get(kk,0)+v
    for k in sorted(agg): print(k,agg[k])
    print('COUNTEREXAMPLES to Lemma 8.1 (nonempty, W=T_-, no e):',bad[:20],len(bad))
