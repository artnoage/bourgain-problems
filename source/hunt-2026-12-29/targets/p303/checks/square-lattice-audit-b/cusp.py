"""Attempt to break Lemma 6.1(a): minimise |det Hess log w| at a non-real critical point with |w| <= 1-delta by descent over U(4). A zero would be a cusp (type II) inside the disc."""
from i4 import *
import sys
def hessdet(q,X,Y,w):
    v,g,H=qeval(q,X,Y,w); a=np.array([X,Y]); M=-(H[:2,:2]*np.outer(a,a))/(w*g[2]); return np.linalg.det(M),M
def track(C,p):
    q=qcoef(C); X,Y,w,err=newton(q,*p); return q,(X,Y,w),err
def obj(C,p,delta,target=None):
    q,p2,err=track(C,p)
    if err>1e-9 or abs(p2[0]-p[0])+abs(p2[1]-p[1])+abs(p2[2]-p[2])>0.5*(abs(p[0])+abs(p[1])+abs(p[2])): return None
    d,_=hessdet(q,*p2); pen=max(0,abs(p2[2])-(1-delta)); return np.log(abs(d)+1e-300)+ (pen/delta)**2*50, p2, abs(d)
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); delta=float(sys.argv[3]); res=[]
    for t in range(N):
        while True:
            K=Coin2(haar(rng)); cc=[c for c in K.complex_crit() if 0.05<abs(c[2])<1-delta]
            if cc: break
        C=K.C; p=cc[rng.integers(len(cc))]; o=obj(C,p,delta); step=0.1
        for it in range(400):
            g=np.zeros(16); h=1e-6
            for i,H in enumerate(BASIS):
                a=obj(C@(np.eye(4)+1j*h*H),o[1],delta); b=obj(C@(np.eye(4)-1j*h*H),o[1],delta)
                if a is None or b is None: break
                g[i]=(a[0]-b[0])/(2*h)
            n=np.linalg.norm(g)
            if n<1e-7: break
            while step>1e-9:
                C2=C@expm(-1j*step*sum(x*H for x,H in zip(g/n,BASIS))); C2=normalise(C2); 
                # det changes by a phase: keep the level normalisation by not renormalising when tracking
                C2=C@expm(-1j*step*sum(x*H for x,H in zip(g/n,BASIS)))
                o2=obj(C2,o[1],delta)
                if o2 is not None and o2[0]<o[0]-1e-12: break
                step/=2
            else: break
            C,o=C2,o2; step=min(step*1.7,0.2)
            U,_,V=np.linalg.svd(C); C=U@V; o=obj(C,o[1],delta) or o
            if o[2]<1e-10: break
        X,Y,w=o[1]; z=np.sqrt(w+0j); res.append((o[2],abs(w),max(abs(np.log(abs(X/z))),abs(np.log(abs(Y/z)))),dist_m(C),it))
    res.sort()
    for r in res: print('|det Hess| %.2e  |w| %.4f  max|log|x||,|log|y|| %.2e  distance to (M1),(M2)-walls %.1e  it %d'%r)
