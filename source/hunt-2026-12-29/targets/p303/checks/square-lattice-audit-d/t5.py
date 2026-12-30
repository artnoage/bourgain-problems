import numpy as np, sys
from walk import *
from vol import V
from t4 import TS_x,TS_c,TS_w
from t3 import expH
from multiprocessing import Pool
sy={'N':0.,'O-':.5,'O+':.5,'D-':1.,'D+':1.,'G':1.}; sx={'N':1.,'O-':.5,'O+':.5,'D-':1.,'D+':1.,'G':0.}
def hidden(C):
    """V, normalised pairings (x_-,h1),(x_-,h2),(x_+,g1),(x_+,g2)"""
    q=qarr(C); cr=crit(C)
    if any(c[1] is None for c in cr): return None
    W=word(cr); th=[a for a,_ in W]; L=''.join(l for _,l in W); ps=parse(L); n=len(th)
    if n%2 or n<8: return None
    best=None
    for ph in ps:
        res=[]; clo=0
        AI=[];MI=[];AR=[];MR=[]
        for k in range(n):
            a=th[k]; l=th[(k+1)%n]+(2*np.pi if k==n-1 else 0)-a
            oR,oI,D,e=periods_real(q,a+l*TS_x,-1 if ph[k][0]=='O' else 1)
            AI.append(l*(TS_w*oI).sum()); MI.append(l*l*(TS_w*TS_c*oI).sum()); AR.append(l*(TS_w*oR).sum()); MR.append(l*l*(TS_w*TS_c*oR).sum())
        for typ,sz,A,M in (('N',sy,AI,MI),('G',sx,AR,MR)):
            Ns=[k for k in range(n) if ph[k]==typ]
            if len(Ns)!=2: clo=9; break
            val=0; mean=0; sg=0; v={}
            for i in range(n):
                kk=(Ns[0]+i)%n
                if ph[kk]==typ: sg=-1 if i==0 else 1; v[kk]=val
                l=th[(kk+1)%n]+(2*np.pi if kk==n-1 else 0)-th[kk]; s=2*sg*sz[ph[kk]]
                mean+=val*l+s*M[kk]; val+=s*A[kk]
            clo=max(clo,abs(val)); mean/=2*np.pi
            z=[v[k]-mean for k in Ns]
            if z[0]*z[1]>=0: clo=9
            res+=[abs(z[0]),abs(z[1])]
        if best is None or clo<best[0]: best=(clo,res,L,ph)
    if best is None or best[0]>1e-3: return None
    v=V(q)
    return v,np.array(best[1])/np.sqrt(v),best[2],best[3],best[0]
def scan(args):
    seed,eps=args; rng=np.random.default_rng(seed); 
    while True:
        C=norm1(haar(rng)); h=hidden(C)
        if h is not None and h[1].min()>eps: break
    cur=h; st=0.1; bestV=h[0]
    for it in range(700):
        A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(A+A.conj().T)/2; H-=np.trace(H)/4*np.eye(4)
        C1=C@expH(H,st*rng.exponential()); h=hidden(C1)
        if h is None or h[1].min()<eps: st=max(st*0.97,1e-5); continue
        if h[0]>cur[0]: C,cur=C1,h; st=min(st*1.5,.5)
        else: st=max(st*0.97,1e-5)
    return eps,cur[0],cur[1].round(4),cur[2],seed
if __name__=='__main__':
    rng=np.random.default_rng(1); X=[]
    for _ in range(60):
        h=hidden(norm1(haar(rng)))
        if h is None: X.append(None); continue
        X.append((h[0],h[1].min()))
    print('none',sum(x is None for x in X)); X=[x for x in X if x]
    print('V range',min(x[0] for x in X),max(x[0] for x in X),'min pairing quantiles',np.quantile([x[1] for x in X],[0,.1,.5,.9,1]).round(3))
    jobs=[(s,e) for e in (0.1,0.2,0.3,0.4) for s in range(8)]
    with Pool(8) as p: R=p.map(scan,jobs,chunksize=1)
    for r in sorted(R,key=lambda r:(r[0],-r[1])): print(r)
