# numerical sanity check of the wall classification and of the paths to C_*
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def inv(r):
    a=np.array(r)**2; e1=a.sum(); e2=a[0]*a[1]+a[1]*a[2]+a[0]*a[2]; se=np.prod(r)
    return e1,e2,se
def S(r,b):
    e1,e2,se=inv(r); return (1-e1)**2-4*e2+8*se*np.cos(b)
def cusp(r):
    # lambda_c for sorted r in region II
    lo,hi=0.0,r[0]**2*(1-1e-15)
    g=lambda u:1/np.sqrt(r[0]**2-u)-1/np.sqrt(r[1]**2-u)-1/np.sqrt(r[2]**2-u)
    for _ in range(200):
        m=(lo+hi)/2
        if g(m)>0: hi=m
        else: lo=m
    u=(lo+hi)/2; return np.sqrt(u),np.sqrt(r[1]**2-u),np.sqrt(r[2]**2-u)
def bs(r):
    e1,e2,se=inv(r); vM=e2/(2*se); kap=vM-(1-e1)**2/(8*se)
    bmax=np.arccos(max(kap,-1)) 
    if r[1]*r[2]>r[0]*(r[1]+r[2]): return 'I',bmax,None,None,None
    l,s1,s2=cusp(r); s0=-s1*s2/(s1+s2); V=s0+s1+s2; q=-s0*s1*s2
    gL=np.arctan2(l*l*V+q,l**3)
    b1=gL-np.arcsin(V) if V*V+l*l<1 else bmax
    b3=np.pi-gL-np.arcsin(V) if V*V+9*l*l<1 else bmax
    b2=np.arccos(min(vM,1))
    return 'II',bmax,b1,b2,b3
def typ(r,b):
    t,bm,b1,b2,b3=bs(r)
    if b>=bm and bm<np.pi: return None
    if t=='I': return 'I'
    if b<min(b1,b2): return 'A'
    if b1<b<b2: return 'B'
    if b2<b<b1: return 'D'
    if max(b1,b2)<b<b3: return 'C<' if inv(r)[0]<1 else 'C>'
    if b>b3: return 'E'
    return 'wall'
def crit(r,b,n=20001):
    # all critical zeros: lambda in (-r0,r0), signs; return list (Theta mod pi, eps2/scale)
    out=[]
    u=np.linspace(-np.pi/2,np.pi/2,n); lam=r[0]*np.sin(u)   # lambda = r0 sin u, sigma0=r0 cos u>=0 up to sign
    for sg in itertools.product([1,-1],repeat=3):
        def F(l):
            sig=[sg[j]*np.sqrt(np.maximum(r[j]**2-l*l,0)) for j in range(3)]
            ph=sum(np.arctan2(sig[j],l) for j in range(3))
            return np.sin(ph-b)-sum(sig), ph-b, sig
        f=F(lam)[0]
        idx=np.where(np.sign(f[:-1])*np.sign(f[1:])<0)[0]
        for i in idx:
            a,c=u[i],u[i+1]; fa=f[i]
            for _ in range(60):
                m=(a+c)/2; fm=F(r[0]*np.sin(m))[0]
                if np.sign(fm)==np.sign(fa): a=m
                else: c=m
            l=r[0]*np.sin((a+c)/2); _,Th,sig=F(l)
            eps=sig[0]*sig[1]+sig[1]*sig[2]+sig[0]*sig[2]
            out.append((Th%np.pi,eps,l,tuple(sig)))
    # each critical zero twice (lambda,sigma)->-(lambda,sigma): keep sigma_2>0
    out=[o for o in out if o[3][2]>0]
    return sorted(out)
if __name__=='__main__':
    from collections import defaultdict
    cnt=defaultdict(lambda: defaultdict(int))
    N=int(sys.argv[2]) if len(sys.argv)>2 else 300
    k=0
    while k<N:
        r=np.sort(rng.uniform(0,1,3)); 
        if r[1]+r[2]>=1+r[0]: continue
        t,bm,*_=bs(r)
        b=rng.uniform(0,bm)
        T=typ(r,b)
        if T is None: continue
        c=crit(r,b); 
        ndef=sum(1 for o in c if o[1]<0); npos=sum(1 for o in c if o[1]>0)
        cnt[T][(ndef,npos)]+=1; k+=1
    for T in sorted(cnt): print(T,dict(cnt[T]))
