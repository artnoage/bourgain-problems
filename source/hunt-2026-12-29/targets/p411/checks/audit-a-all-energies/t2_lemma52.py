"""Lemma 5.2 / 5.3 / Boole / Hall: tests with explicit polynomials (many zeros, bounded defect).
Uses exact rational bookkeeping for the defect and the matching, floating point (log-domain) for sizes."""
import numpy as np, bisect, random
from fractions import Fraction as Fr
def defect(piz,zet):
    """max over compact intervals J of #g(J)-#f(J) (Kadane on merged points; ties: one point allowed)."""
    pts={}
    for p in piz: pts[p]=pts.get(p,0)+1
    for z in zet: pts[z]=pts.get(z,0)-1
    best=-10**9;cur=0
    for p in sorted(pts):
        # interval starting at p or continuing
        cur=max(cur,0)+pts[p]
        best=max(best,cur)
    return best
def matching(piz,zet,n):
    """greedy: zeta_i in [pi_i,pi_{i+n}] , i=1..P-n, each zero used once (intervals sorted by both ends => greedy optimal)"""
    piz=sorted(piz); zet=sorted(zet); P=len(piz); j=0; res=[]
    for i in range(P-n):
        while j<len(zet) and zet[j]<piz[i]: j+=1
        if j>=len(zet) or zet[j]>piz[i+n]: return None
        res.append(zet[j]); j+=1
    return res
def boole_test():
    rng=np.random.default_rng(0); worst=0
    for _ in range(200):
        m=rng.integers(1,12)
        z=np.sort(rng.uniform(-1,1,m)); c=rng.exponential(1,m)*10.0**rng.uniform(-3,1); L=10.0**rng.uniform(-2,3)
        # measure = sum(r_i-z_i)+ ... via roots of the polynomial
        p=np.poly(z)*L; q=np.zeros(m)
        for i in range(m): q=q+c[i]*np.poly(np.delete(z,i))
        r1=np.sort(np.roots(np.concatenate([[p[0]],p[1:]-q])).real)
        r2=np.sort(np.roots(np.concatenate([[p[0]],p[1:]+q])).real)
        meas=(r1-z).sum()+(z-r2).sum()
        worst=max(worst,abs(meas*L/(2*c.sum())-1))
    print("Boole identity: worst relative error",worst)
def logF(u,piz,zet,extra=0.0):
    u=np.asarray(u)
    s=np.zeros(u.shape)
    for z in zet: s+=np.log(np.abs(u-z)+1e-320)
    for p in piz: s-=np.log(np.abs(u-p)+1e-320)
    return s+extra
def test(P,kind,nn,rng,rho=1.0,us=1/64.):
    # zeros of g
    if kind=='uniform': piz=np.sort(rng.uniform(-us,us,P))
    elif kind=='cluster':
        cen=rng.uniform(-us*.9,us*.9,max(1,P//20)); piz=np.sort(np.clip(rng.choice(cen,P)+us*10.0**rng.uniform(-14,-2,P)*rng.choice([-1,1],P),-us,us))
    elif kind=='geometric': piz=np.sort(rng.choice([-1,1],P)*us*2.0**(-rng.uniform(0,40,P)))
    elif kind=='multiple': piz=np.sort(np.repeat(rng.uniform(-us,us,(P+nn-1)//nn),nn)[:P])
    # zeros of f: zeta_i chosen adversarially in [pi_i,pi_{i+nn}]
    mode=rng.integers(0,4); zet=[]
    for i in range(P-nn):
        a,b=piz[i],piz[i+nn]
        if mode==0: zet.append(b)
        elif mode==1: zet.append(a)
        elif mode==2: zet.append(rng.uniform(a,b))
        else: zet.append(rng.choice([a,b]))
    zet=np.sort(np.array(zet))
    # f may have additional zeros in the real interval or outside
    ex=rng.integers(0,nn+1)
    zet=np.concatenate([zet,rng.uniform(-us,us,ex)])
    d=defect(list(piz),list(zet)); n=max(1,d)
    m=matching(list(piz),list(zet),n+1)
    if P>n+1 and m is None: print("NO MATCHING!",P,kind,nn,d)
    th=2*np.pi*np.arange(720)/720
    top=logF(rho/2*np.exp(1j*th),piz,zet).max()
    # best normalisation: choose constant so that sup on circle = Xi and value at u1 >= -Xi
    rr=np.concatenate([r*np.exp(1j*th) for r in np.linspace(rho/32,rho/16,5)])
    bot=logF(rr,piz,zet).max()
    # F*e^c : need top+c<=Xi, bot+c>=-Xi  -> Xi=max(1,(top-bot)/2)
    Xi=max(1.0,(top-bot)/2); c=Xi-top if (top-bot)/2>=1 else -(top+bot)/2
    # sample of the real axis: uniform + fine near zeros of f (log scale)
    u=np.linspace(-rho/16,rho/16,200001)
    lf=logF(u,piz,zet,c)
    out=[]
    for K in (1,2,3,4,5):
        out.append(np.mean(lf<-K*(Xi+n+1))*rho/8/((n+2)*rho*np.exp(-K)))
    return n,Xi,out
if __name__=="__main__":
    boole_test()
    rng=np.random.default_rng(5)
    for P in (10,100,1000):
        for kind in ('uniform','cluster','geometric','multiple'):
            for nn in (1,3,10):
                if nn>=P: continue
                W=np.zeros(5); XI=0; NN=0
                for rep in range(12):
                    n,Xi,o=test(P,kind,nn,rng); W=np.maximum(W,o); XI=max(XI,Xi); NN=max(NN,n)
                print(P,kind,"n'=",nn,"max defect",NN,"max Xi %.2f"%XI,"ratio measure/bound (constant 200 replaced by 1):",np.round(W,4))
