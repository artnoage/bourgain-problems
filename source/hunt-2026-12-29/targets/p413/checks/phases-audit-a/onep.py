# One particle near a crossing, eta=0 or small: test of (25.9), (25.11), Lemma 25.3 (ii),(iii). High precision (mpmath) because the mirror hybridization is exponentially small.
from mpmath import mp, mpf, matrix, cos, sin, pi, sqrt, eigsy, log, nint, exp
import sys
mp.dps=60
om=(sqrt(5)-1)/2
def h1(s,ts,lam,L,p):
    # sites n = -L..L
    N=2*L+1; H=matrix(N,N)
    for i in range(N):
        n=i-L; H[i,i]=cos(2*pi*(ts+s/2+n*om))
        if i+1<N: H[i,i+1]=1/mpf(lam); H[i+1,i]=1/mpf(lam)
    return H
def run(lam,eta,p,L,slist,alist):
    ts=(-eta-p*om)/2
    out={}
    for s in slist:
        E,Q=eigsy(h1(s,ts,lam,L,p))
        N=2*L+1; res={}
        # label by centre of mass weight: assign for each a the eigenvector with largest |psi(a)|
        for a in alist:
            j=max(range(N),key=lambda j:abs(Q[a+L,j]))
            v=[Q[i,j] for i in range(N)]
            if v[a+L]<0: v=[-x for x in v]
            res[a]=(E[j],v)
        out[s]=res
    return ts,out
def ip(v,w): return sum(x*y for x,y in zip(v,w))
if __name__=="__main__":
    L=18; lam=6; p=0; alist=[2,3,5,8]
    for eta in (mpf(0),mpf(10)**-12):
        S=[mpf(10)**-k for k in (2,3,4,6,8,12,16,20)]
        sl=S+[-s for s in S]+[mpf(0)]
        ts,out=run(lam,eta,p,L,sl,alist)
        print('eta=',mp.nstr(eta,3),'lambda=',lam)
        hp=[-2*pi*sin(2*pi*(ts+(i-L)*om)) for i in range(2*L+1)]
        for a in alist:
            print(' a=%d'%a)
            for s in S:
                Ep,vp=out[s][a]; Em,vm=out[-s][a]
                mir=abs(vp[-a+L]); ov=ip(vp,vm)
                slope=(Ep-Em)/(sin(pi*s)/pi)
                g=ip([x*y for x,y in zip(vm,hp)],vp)/ov
                print('   s=%s mirror amplitude %s  1-|<psi_-,psi_+>| %s  (E(s)-E(-s))/u(s)=%s  <psi_-,h\' psi_+>/<psi_-,psi_+>=%s'%(mp.nstr(s,2),mp.nstr(mir,3),mp.nstr(1-abs(ov),3),mp.nstr(slope,12),mp.nstr(g,12)))
            E0,v0=out[mpf(0)][a]; print('   s=0: |psi(a)|=%s |psi(-a)|=%s'%(mp.nstr(abs(v0[a+L]),5),mp.nstr(abs(v0[-a+L]),5)))
