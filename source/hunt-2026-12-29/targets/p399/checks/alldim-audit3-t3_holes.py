# Test of the statement of Lemma 1.5 on a concrete limit set (group.py). Frames (z,rho) -> g=S_{z,rho}gamma in a compact set.
# picture g(Lambda) at unit scale; remove H-neighbourhoods of circles of radius >=1 (planes included), segments of length ell=Cl*sqrt(H).
# good set lower bound: {dist(xi,big)<=H-cH} u {dist(xi, every circle of radius<1) >= cH}
import numpy as np, math, sys, time
from group import gens, orbit
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
eta=4e-4; t0=time.time(); C=orbit(eta); print("circles",len(C),"time %.1f"%(time.time()-t0))
# add closure points: circles smaller than eta are represented by nothing; resolution of the picture ~ few eta
def inv_c(X,g):
    a,b,R=g; dx=X[:,0]-a; dy=X[:,1]-b; k=R*R/(dx*dx+dy*dy-X[:,2]**2)
    return np.stack([a+k*dx,b+k*dy,np.abs(k)*X[:,2]],1)
def frame(z,rho):
    x,y,t=z[0],z[1],rho; w=[]
    for _ in range(500):
        done=True
        for g in gens:
            q=(x-g[0])**2+(y-g[1])**2+t*t
            if q<g[2]**2*(1-1e-12):
                k=g[2]**2/q; x=g[0]+k*(x-g[0]); y=g[1]+k*(y-g[1]); t=k*t; w.append(g); done=False; break
        if done: break
    return w,(x,y,t)           # (z,rho)= w1 w2 ... wk (x,y,t)
def picture(z,rho):
    w,p=frame(z,rho); X=C.copy()
    for g in reversed(w): X=inv_c(X,g)
    X[:,:2]=(X[:,:2]-np.array(z))/rho; X[:,2]/=rho
    d=np.abs(np.hypot(X[:,0],X[:,1])-X[:,2])
    X=X[d<3]; return X,p,len(w)
def randpoint():
    # random limit point: long random reduced word applied to a point of C0
    th=rng.uniform(0,2*math.pi); p=np.array([math.cos(th),math.sin(th)]); last=-1
    for _ in range(rng.integers(0,30)):
        ok=[i for i,g in enumerate(gens) if np.hypot(p[0]-g[0],p[1]-g[1])>g[2]*(1+1e-9)]
        if not ok: break
        i=rng.choice(ok) if rng.random()<.6 or 6 not in ok else 6
        g=gens[i]; k=g[2]**2/((p[0]-g[0])**2+(p[1]-g[1])**2); p=np.array([g[0]+k*(p[0]-g[0]),g[1]+k*(p[1]-g[1])])
    return p
def frac(X,H,P,u,ell,c,M=600):
    s=(np.arange(M)+.5)/M*ell-ell/2; pts=P+s[:,None]*u
    dd=np.abs(np.hypot(X[:,0]-P[0],X[:,1]-P[1])-X[:,2]); Y=X[dd<ell/2+2*H]
    big=Y[Y[:,2]>=1]; sm=Y[Y[:,2]<1]
    good=np.ones(M,bool)
    for k in range(0,len(sm),2000):
        b=sm[k:k+2000]; D=np.abs(np.hypot(pts[:,None,0]-b[None,:,0],pts[:,None,1]-b[None,:,1])-b[None,:,2]); good&=(D>=c*H).all(1)
    if len(big):
        D=np.abs(np.hypot(pts[:,None,0]-big[None,:,0],pts[:,None,1]-big[None,:,1])-big[None,:,2]).min(1); good|=(D<=(1-c)*H)
    return good.mean()
c=0.05; Cl=4.0; res={}
nf=int(sys.argv[2]) if len(sys.argv)>2 else 60
hs=[]
for f in range(nf):
    z=randpoint(); rho=2.0**(-rng.uniform(1,12)); X,p,lw=picture(z,rho); hs.append(p[2])
    big=X[X[:,2]>=1]; mid=X[(X[:,2]<1)&(X[:,2]>.05)&(np.hypot(X[:,0],X[:,1])<2.5)]
    for nu in (1/8,1/32,1/128):
        H=nu; ell=Cl*math.sqrt(H); best=1
        trials=[]
        for _ in range(25):
            P=rng.uniform(-1,1,2); th=rng.uniform(0,2*math.pi); trials.append((P,np.array([math.cos(th),math.sin(th)])))
        for S in list(mid[rng.permutation(len(mid))[:25]])+list(big[:10]):    # tangential segments, at distance j*H/2 from the circle
            for _ in range(4):
                th=rng.uniform(0,2*math.pi); n=np.array([math.cos(th),math.sin(th)]); off=rng.choice([0,.25,.5,1,1.25,1.5,2,-.25,-.5,-1,-1.25,-1.5,-2])*H
                P=S[:2]+(S[2]+off)*n
                if np.hypot(*P)<2: trials.append((P,np.array([-n[1],n[0]])))
        for P,u in trials:
            v=frac(X,H,P,u,ell,c); 
            if v<best: best=v
        res.setdefault(nu,[]).append(best)
print("frame heights in fundamental domain: min %.3f max %.3f"%(min(hs),max(hs)))
for nu in res: print("H/rho=1/%d: min good fraction over frames/segments %.4f, median of worst per frame %.4f"%(round(1/nu),min(res[nu]),np.median(res[nu])))
