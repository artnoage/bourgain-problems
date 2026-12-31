# Constants of the isomorphism in Lemma 6.
# (A) norm of X -> f, l_oo^N -> E_D:  sup_{v,t} sum_{rho,l} (2/m)|sum_nu b(nu)c(nu)G(a+q nu,v)e^{i nu theta}|   (exact up to the grid)
# (B) upper bound for sup |X_{rho,l}|/||f||: for inner blocks min over a few u of || sum_nu b(nu)/G(a+q nu,u) e^{i nu theta} ||_{L^1};
#     for one-point blocks 1/sqrt 2 (|beta_nu|<=||f||); for first/last good block the same L^1 bound or sum|b| .
import numpy as np, math, sys
from lcb import *
def logG(x,u,k):
    x=np.asarray(x,dtype=float)
    out=np.zeros_like(x)
    p=x>0; out[p]+=x[p]/2*np.log(u/x[p])
    p=x<k; out[p]+=(k-x[p])/2*np.log((k-u)/(k-x[p]))
    return out
def xoftau(t,k): return k*np.sin(t/math.sqrt(k))**2

def run(k,q,a,maxpos=40,rng=np.random.default_rng(0)):
    N,starts,isg,iot,good=blocks(k,q,a)
    R=len(isg); m=np.diff(starts)
    eta=np.zeros(R+1,dtype=int)
    for p in range(1,R):
        if isg[p-1] and isg[p]: eta[p]=min(m[p-1],m[p])//2
    def rr(x,e): return r(x/e) if e>=1 else (x>0).astype(float)
    xs=a+q*np.arange(N); ts=tau(xs,k)
    T=math.pi/2*math.sqrt(k)
    # (A)
    # choose positions v: all taus on a grid 0.25 if short, otherwise random + near the transition zones
    grid=np.arange(0.02,T,0.23)
    if len(grid)>maxpos:
        sel=list(rng.choice(grid,size=maxpos,replace=False))
        if good:
            for z in (good[0],good[-1]+1): sel+=list(z+np.linspace(-2,2,9))
        sel+=[0.02,0.5,1.0,T-0.02,T-0.5]
        grid=np.array([g for g in sel if 0<g<T])
    best=0
    for tv in grid:
        v=xoftau(tv,k)
        # blocks that meet |tau-tv|<=9
        lo=np.searchsorted(ts,tv-9); hi=np.searchsorted(ts,tv+9)
        if hi<=lo: continue
        plo=max(0,np.searchsorted(starts,lo,side='right')-2); phi=min(R-1,np.searchsorted(starts,hi,side='left')+1)
        mm=m[plo:phi+1].max()
        L=int(2**math.ceil(math.log2(max(64,8*mm))))
        tot=np.zeros(L)
        for p in range(plo,phi+1):
            k0=starts[p]-0.5;k1=starts[p+1]-0.5
            nu=np.arange(max(0,starts[p]-eta[p]),min(N,starts[p+1]+eta[p+1]))
            b=rr(nu-k0,eta[p])*rr(k1-nu,eta[p+1])
            w=b*np.exp(logG(xs[nu],v,k))
            if w.max()<1e-14: continue
            l=np.arange(m[p])[:,None]
            M=w[None,:]*np.cos(np.pi*(l+0.5)*(nu[None,:]-k0)/m[p])
            # evaluate on theta grid through FFT (phase irrelevant)
            buf=np.zeros((m[p],L)); buf[:,:len(nu)]=M
            F=np.abs(np.fft.fft(buf,axis=1))
            tot+=2/m[p]*F.sum(axis=0)
        best=max(best,tot.max())
    # (B)
    bb=0; bout=0
    idx=[p for p in range(R) if isg[p]]
    if len(idx)>60: idx=idx[:12]+list(rng.choice(idx[12:-12],size=36,replace=False))+idx[-12:]
    firstlast=[p for p in range(R) if isg[p]]
    fl=set([firstlast[0],firstlast[-1]]) if firstlast else set()
    for p in idx:
        k0=starts[p]-0.5;k1=starts[p+1]-0.5
        nu=np.arange(max(0,starts[p]-eta[p]),min(N,starts[p+1]+eta[p+1]))
        b=rr(nu-k0,eta[p])*rr(k1-nu,eta[p+1])
        c=1e18
        for s in np.linspace(0.2,0.8,7):
            u=xoftau(iot[p]+s,k)
            w=b*np.exp(-logG(xs[nu],u,k))
            L=int(2**math.ceil(math.log2(max(256,32*len(nu)))))
            c=min(c,np.abs(np.fft.fft(w,L)).mean())
        if p in fl: bout=max(bout,min(c,np.abs(b).sum()))
        else: bb=max(bb,c)
    return N,len(good),best,bb,bout

if __name__=="__main__":
    print("   k        q     a      N   #good   ||X->f||   sup|X|/||f|| (inner, bound)  (first/last good, bound)")
    tests=[(5,1,0),(5,3,1),(5,7,5),(60,1,0),(300,1,0),(400,1,0),(400,2,1),(1000,1,0),(1000,3,2),(2500,1,0),(2500,2,1),(10000,1,0),(10000,3,1),(10000,5,4),(10000,6,5),(10000,7,0),(10000,50,3),(10000,99,98),(10000,101,7),(10000,3000,11),(100000,1,0),(100000,4,3),(100000,17,5),(100000,19,1),(100000,20,1),(1000000,9,2),(1000000,40,7),(1000000,60,59),(1000000,63,5)]
    for k,q,a in tests:
        N,g,A,B1,B2=run(k,q,a)
        print(f"{k:8d} {q:6d} {a:5d} {N:7d} {g:6d}   {A:8.3f}   {B1:10.3f}   {B2:10.3f}",flush=True)
