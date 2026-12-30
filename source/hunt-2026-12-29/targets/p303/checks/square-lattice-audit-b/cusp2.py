"""Attempt to break Lemma 6.1(a), second version: local coordinates X or 1/X, Y or 1/Y (so that points on boundary curves are treated correctly).
Objective: log|det Hess| of w at a non-real critical point with |w|<=1-delta; descent over U(4). A zero = degenerate critical point inside the disc."""
from cusp import *
import cusp, sys
def obj2(C,p,delta):
    q,p2,err=track(C,p)
    if err>1e-9 or abs(p2[0]-p[0])/(1+abs(p[0]))+abs(p2[1]-p[1])/(1+abs(p[1]))+abs(p2[2]-p[2])>0.3: return None
    d,_=hessdet(q,*p2); X,Y,w=p2; r=np.sqrt(abs(w)); lx=abs(np.log(abs(X)/r)); ly=abs(np.log(abs(Y)/r))
    pen=max(0,abs(w)-(1-delta)); v=np.log(abs(d)+1e-300)+2*lx+2*ly
    return v+(pen/delta)**2*50, p2, np.exp(v)
def shape(C,w):
    """size of the smallest 1x1 and 2x2 minors: distance to coordinate walls"""
    return min(abs(C).min(),min(abs(np.linalg.det(C[np.ix_(S,S)])) for S in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))))
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); delta=float(sys.argv[3]); res=[]
    for t in range(N):
        while True:
            K=Coin2(haar(rng)); cc=[c for c in K.complex_crit() if 0.05<abs(c[2])<1-delta]
            if cc: break
        C=K.C; p=cc[rng.integers(len(cc))][:3]; o=obj2(C,p,delta); step=0.1; o0=o
        for it in range(600):
            g=np.zeros(16); h=1e-6; okk=True
            for i,H in enumerate(BASIS):
                a=obj2(C@(np.eye(4)+1j*h*H),o[1],delta); b=obj2(C@(np.eye(4)-1j*h*H),o[1],delta)
                if a is None or b is None: okk=False; break
                g[i]=(a[0]-b[0])/(2*h)
            if not okk: break
            n=np.linalg.norm(g)
            if n<1e-7: break
            while step>1e-9:
                C2=C@expm(-1j*step*sum(x*H for x,H in zip(g/n,BASIS))); o2=obj2(C2,o[1],delta)
                if o2 is not None and o2[0]<o[0]-1e-12: break
                step/=2
            else: break
            C,o=C2,o2; step=min(step*1.7,0.2)
            U,_,V=np.linalg.svd(C); C=U@V; o=obj2(C,o[1],delta) or o
            if o[2]<1e-10: break
        X,Y,w=o[1]; r=np.sqrt(abs(w))
        res.append((o[2],o0[2],abs(w),max(abs(np.log(abs(X)/r)),abs(np.log(abs(Y)/r))),shape(C,w),it)); r=res[-1]; print('|det Hess| %.2e (start %.1e) |w| %.4f  max|log|x||,|log|y|| %.2e  smallest principal minor entry %.1e  it %d'%r,flush=True)
