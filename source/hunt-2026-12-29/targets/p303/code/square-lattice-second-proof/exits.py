"""Stress test of the lifting statement.  Random start C in U_0 (any r), random target (y_-,y_+) in P_- x P_+ (near a random wall), follow the path of coins whose periods move on the
segment (Klein model).  Record where the path ends: target reached, or which event stops it.  Prediction: only folds can stop it."""
from ints_plus import *
from gcross import expi
from coinfix import check
from multiprocessing import Pool
import sys, time, itertools
basis=[]
for i in range(4):
    H=np.zeros((4,4),complex); H[i,i]=1; basis.append(H)
for i in range(4):
    for j in range(i+1,4):
        H=np.zeros((4,4),complex); H[i,j]=H[j,i]=1; basis.append(H); H=np.zeros((4,4),complex); H[i,j]=1j; H[j,i]=-1j; basis.append(H)
G=np.zeros((7,7)); G[0,0]=G[1,1]=-.5; G[0,1]=G[1,0]=.5; G[2,2]=-2; G[1,2]=G[2,1]=1
for i in range(3,7): G[i,i]=-2
GI=np.linalg.inv(G); B1=np.array([0,2,1,-.5,-.5,-.5,-.5])
mid=lambda a,b:np.exp(1j*(a+b)/2)
def ev(arg):
    """per kind: (h1,h2,b2,t1..t4), names ; labels by continuity with ref"""
    C,ref=arg
    try:
        K=Coin2(C); P=Per(K); L=K.word()
        if L is None or not check(K)[0]: return None
        n=len(L); N=[i for i in range(n) if L[i][1]=='N']; Gp=[i for i in range(n) if L[i][1]=='G']
        cc=[c for c in K.complex_crit() if abs(c[2])<1]
        if ref is not None and (n!=ref['n'] or len(cc)!=len(ref['p'])): return None
        mk=lambda idx:[mid(*L[i][2]) for i in idx]
        if ref is not None:
            for nm,idx in (('N',N),('G',Gp)):
                m=mk(idx)
                if abs(m[0]-ref[nm][0])+abs(m[1]-ref[nm][1])>abs(m[1]-ref[nm][0])+abs(m[0]-ref[nm][1]): idx.reverse()
            if len(cc)>1: cc=list(min(itertools.permutations(cc),key=lambda q:sum(sum(abs(a[k]-b[k]) for k in range(3)) for a,b in zip(q,ref['p']))))
        I=lambda w:P.I(w,segs=7,ng=16); f=4*np.pi; IP=[I(c[2]) for c in cc]; out={}; names={}
        for kind,idx,lt,wh,part in (('-',N,'s','v',np.imag),('+',Gp,'e','r',np.real)):
            A=[I(mid(*L[i][2])) for i in idx]; h=[f*abs(part(a)) for a in A]; nn=h[0]+h[1]
            b2=adint(P,*L[idx[1]][2],wh,tol=1e-9,ng=12); t=[f*abs(part(A[0]-w)) for w in IP]; nm=['R']*len(IP)
            for j,i in enumerate(idx):
                if L[(i-1)%n][0]==lt: x=adint(P,*L[(i-1)%n][2],wh,tol=1e-9,ng=12); t.append(x if j==0 else nn-x); nm.append('a%d'%(j+1))
                if L[(i+2)%n][0]==lt: x=adint(P,*L[(i+1)%n][2],wh,tol=1e-9,ng=12); t.append(x if j==0 else nn-x); nm.append('c%d'%(j+1))
            if len(t)!=4: return None
            out[kind]=np.array([h[0],h[1],b2]+t); names[kind]=nm
        return out['-'],out['+'],{'n':n,'N':mk(N),'G':mk(Gp),'p':cc,'nm':names,'L':[(x[0],x[1],x[2][0],x[2][1]) for x in L]}
    except Exception: return None
def nrm(v): return v/np.sqrt(v@GI@v)
def delta(v):
    nn=v[0]+v[1]; rel,res,_,_=relation([2*(v[2]+nn)+2*nn,2*nn,-4*v[0]]+[-x for x in v[3:]],scale=1e6)
    M,mb2,mu1=rel[:3]; return np.array([mu1,M-mu1,mb2]+rel[3:],float),res
def sig(nm):
    E=np.eye(7); S={'h1':E[0],'h2':E[1],'b2':E[2],'b1':B1}; nn=E[0]+E[1]
    for i,x in enumerate(nm):
        if x=='R': S['R%d_1'%(i+1)]=E[3+i]; S['R%d_2'%(i+1)]=nn-E[3+i]
        elif x[1]=='1': S[x]=E[3+i]
        else: S[x]=nn-E[3+i]
    return S
def randtarget(x,d,S,rng,frac):
    """random chord from x in delta^perp: value vectors v with d.GI.v=0"""
    dl=GI@d; u=rng.normal(size=7); u=G@u*0+u; u-=dl*(dl@u)/(dl@dl); 
    s=np.inf; hit=None
    for k,w in S.items():
        a,b=w@x,w@u
        if b<0 and -a/b<s: s=-a/b; hit=k
    # quadratic x+su norm>0
    q=[u@GI@u,2*(x@GI@u),x@GI@x]; r=[z.real for z in np.roots(q) if abs(z.imag)<1e-12 and z.real>0]
    if r and min(r)<s: s=min(r); hit='cusp/ideal'
    return x+frac*s*u,hit
def gapmin(C):
    k=np.arange(40)*2*np.pi/40; g=9
    D=np.exp(1j*k)
    for a in D[:20]:
        for b in D:
            w=np.sort(np.angle(np.linalg.eigvals(np.array([a,1/a,b,1/b])[:,None]*C))); g=min(g,np.min(np.append(np.diff(w),w[0]+2*np.pi-w[-1])))
    return g
def diagnose(C,cur,x,y,S,Sp):
    L=cur[2]['L']; n=len(L); o=[]
    for i,(l,ty,a,b) in enumerate(L):
        if b-a<0.06: o.append('arc %s-%s-%s length %.4f'%(l,ty,L[(i+1)%n][0],b-a))
    for i,c in enumerate(cur[2]['p']):
        if abs(c[2])>0.99:
            th=np.angle(c[2])%(2*np.pi); ph=[z[1] for z in L if z[2]<th<z[3] or z[2]<th+2*np.pi<z[3]]; o.append('p_%d |p|=%.5f in phase %s'%(i+1,abs(c[2]),ph[0] if ph else '?'))
    a=min((S[k]@nrm(x),k) for k in S); b=min((Sp[k]@nrm(y),k) for k in Sp)
    return o,'min pairing - %s %.4f, + %s %.4f'%(a[1],a[0],b[1],b[0]),'V=%.3g'%(x@GI@x)
if __name__=='__main__':
    seed=int(sys.argv[1]); N=int(sys.argv[2]); want=[int(z) for z in sys.argv[3].split(',')]; frac=float(sys.argv[4]); nproc=int(sys.argv[5])
    rng=np.random.default_rng(seed); pool=Pool(nproc); done=0; stat={}
    while done<N:
        C=haar(rng); K=Coin2(C); r=len(K.real_crit())
        if r not in want: continue
        e=ev((C,None))
        if e is None: continue
        dm,r1=delta(e[0]); dp,r2=delta(e[1])
        if abs(r1)>1e-3 or abs(r2)>1e-3 or abs(dm@GI@dm+2)>1e-9 or abs(dp@GI@dp+2)>1e-9: continue
        S,Sp=sig(e[2]['nm']['-']),sig(e[2]['nm']['+']); X0=e[0]/(e[0][0]+e[0][1]); Y0=e[1]/(e[1][0]+e[1][1])
        X1,hm=randtarget(X0,dm,S,rng,frac); Y1,hp=randtarget(Y0,dp,Sp,rng,frac)
        tg=lambda t:np.r_[nrm((1-t)*X0+t*X1),nrm((1-t)*Y0+t*Y1)]; F=lambda e:np.r_[nrm(e[0]),nrm(e[1])]
        cur=e; tau=0; step=0.08; t00=time.time()
        while tau<1 and step>2e-4 and time.time()-t00<240:
            t=min(1,tau+step); goal=tg(t); X=C; ee=cur; ok=False
            for it in range(6):
                res=goal-F(ee)
                if np.linalg.norm(res)<1e-6: ok=True; break
                h=1e-4; R=pool.map(ev,[(X@expi(H,h),ee[2]) for H in basis]); bad=[q for q in range(16) if R[q] is None]
                if bad:
                    R2=pool.map(ev,[(X@expi(basis[q],-h),ee[2]) for q in bad])
                    if any(z is None for z in R2): break
                    for q,z in zip(bad,R2): R[q]=(2*ee[0]-z[0],2*ee[1]-z[1])
                Jc=np.array([(F(z)-F(ee))/h for z in R]).T; dx=np.linalg.lstsq(Jc,res,rcond=1e-5)[0]
                if np.linalg.norm(dx)>0.4: break
                X2=X@expi(sum(x*B for x,B in zip(dx,basis)),1.0); e2=ev((X2,ee[2]))
                if e2 is None: break
                X,ee=X2,e2
            if ok: C,cur,tau=X,ee,t; step=min(step*1.6,0.12)
            else: step/=2
        dg=diagnose(C,cur,cur[0],cur[1],S,Sp); g=gapmin(C)
        fold=any(('s-D-e' in z or 'e-D-s' in z) for z in dg[0]) or any('in phase O' in z or 'in phase D' in z for z in dg[0])
        res='target reached' if tau>=1 else ('fold' if fold else 'OTHER'); stat[(r,res)]=stat.get((r,res),0)+1; done+=1
        print('coin',done,'r=%d'%r,'d- %s d+ %s'%(dm.astype(int).tolist(),dp.astype(int).tolist()),'target near',hm,hp,'| tau=%.4f step %.0e'%(tau,step),res,'|',dg,'eigenphase gap(grid) %.3f'%g,flush=True)
    print(stat)
