# Lemma 2.2, overlap of the product rectangles, sweep version (upper bound of the TRUE overlap, not a sample).
# The time frequencies of strip i + strip j form the sumset of two sets, so they fill at most the interval
# [min_i+min_j - E, max_i+max_j + E]; E = 2*(Lipschitz bound)*C0*s covers the cap widths.  For every value k of i+j
# (three neighbouring values together) the largest number of intervals containing one point is found by a sweep.
# Claim of the paper: this number is <= C b/(D s), b = D s + l^2, with C independent of s,l,D and of d0<=d.
import numpy as np
rng=np.random.default_rng(5)
d=3; M=rng.normal(size=(d,d)); M=.15*M/np.linalg.norm(M,2); k1=np.array([1.,.7,-.4]);k2=np.array([-.5,1.1,.9])
def phi(x):  return .5*(x**2).sum(-1)+.10*np.sin(x@k1)+.06*np.cos(x@k2+.3)+.25*np.einsum('...i,ij,...j',x,M+M.T,x)
def grad(x): return x+.10*np.cos(x@k1)[...,None]*k1-.06*np.sin(x@k2+.3)[...,None]*k2+.5*x@(M+M.T)
def family(cen,L,l,s):
    d0=L.shape[1]; t=np.arange(-l,l+s/2,s/2 if d0<3 else s)
    g=np.stack(np.meshgrid(*[t]*d0,indexing='ij'),-1).reshape(-1,d0)
    p=np.unique(np.rint((cen+g@L.T)/s).astype(np.int64),axis=0)*s
    return p[np.linalg.norm(p-cen,axis=1)<=l]
worst=0
for d0,cases in ((1,((.002,.05),(.0005,.05),(.0001,.05),(.00002,.05))),(2,((.004,.05),(.002,.05),(.001,.05),(.0004,.05))),(3,((.01,.06),(.005,.06),(.0025,.06),(.0015,.06)))):
    for s,l in cases:
        for D in (10*l,1.5):
            Q,_=np.linalg.qr(rng.normal(size=(3,3))); L=Q[:,:d0]; c0=rng.normal(size=3)*.2
            e=L@rng.normal(size=d0); e/=np.linalg.norm(e); c1=c0+D*e
            P=family(c0,L,l,s); R=family(c1,L,l,s)
            c=c0+L@(L.T@(P[0]-c0)); cp=c0+L@(L.T@(R[0]-c0))
            Del=grad(cp)-grad(c); pD=L@(L.T@Del); v=pD/np.linalg.norm(pD)
            tx=phi(P)-phi(c)-(P-c)@grad(c); ty=phi(R)-phi(cp)-(R-cp)@grad(c)
            i=np.floor((P-c)@v/s).astype(int); j=np.floor((R-cp)@v/s).astype(int)
            def rng_(idx,t):
                m=idx.min(); n=idx.max()-m+1; lo=np.full(n,np.inf); hi=np.full(n,-np.inf)
                np.minimum.at(lo,idx-m,t); np.maximum.at(hi,idx-m,t); return m,lo,hi
            mi,li,hi_=rng_(i,tx); mj,lj,hj=rng_(j,ty)
            E=2*1.5*(D+4*l)*s; b=D*s+l*l; best=0
            I=np.arange(len(li)); 
            ks=np.unique(np.linspace(0,len(li)+len(lj)-2,60).astype(int))
            for k in ks:
                lo=[];hi=[]
                for kk in (k-1,k,k+1):
                    J=kk-I; ok=(J>=0)&(J<len(lj)); ok[ok]&=np.isfinite(li[I[ok]])&np.isfinite(lj[J[ok]])
                    lo.append(li[I[ok]]+lj[J[ok]]-E); hi.append(hi_[I[ok]]+hj[J[ok]]+E)
                lo=np.sort(np.concatenate(lo)); hi=np.sort(np.concatenate(hi))
                if len(lo): best=max(best,int((np.arange(1,len(lo)+1)-np.searchsorted(hi,lo,side='left')).max()))
            ratio=best/(b/(D*s)); worst=max(worst,ratio)
            print("d0=%d s=%.5f l=%.2f D=%.2f caps %6d strips %5d  b/(Ds)=%7.2f  overlap<=%5d  overlap/(b/(Ds))=%.1f"%(d0,s,l,D,len(P),len(li),b/(D*s),best,ratio))
print("largest value of overlap/(b/(D s)):",round(worst,1))
