# Cor E: (a) counting measure of Cantor sets of caps, NC constant with the gamma of the proof; (b) L^p norms for product Cantor sets, d=3
import numpy as np, itertools, math
from multiprocessing import Pool
rng=np.random.default_rng(5)
def caps(D,b,J):
    D=np.array(D); pts=np.zeros((1,D.shape[1]))
    for i in range(1,J+1):
        pts=(pts[:,None,:]+D[None,:,:]*float(b)**-i).reshape(-1,D.shape[1])
    return pts+0.5*float(b)**-J
def maxslab(P,e,w):
    pr=np.sort(P@e); hi=np.searchsorted(pr,pr+2*w+1e-12,side='right'); return (hi-np.arange(len(pr))).max()
sets={
 'Sierpinski b=2 {00,10,01}':([(0,0),(1,0),(0,1)],2,8),
 'b=3 {00,20,02,22}':([(0,0),(2,0),(0,2),(2,2)],3,6),
 'b=3 {00,10,02}':([(0,0),(1,0),(0,2)],3,8),
 'b=4 line+1 {00,10,20,30,01}':([(0,0),(1,0),(2,0),(3,0),(0,1)],4,5),
 'd=3 b=2 {000,100,010,001}':([(0,0,0),(1,0,0),(0,1,0),(0,0,1)],2,6),
 'd=3 b=2 plane+1 {000,100,010,110,001}':([(0,0,0),(1,0,0),(0,1,0),(1,1,0),(0,0,1)],2,6)}
for nm,(D,b,J) in sets.items():
    d=len(D[0]); dirs=[np.eye(d)[i] for i in range(d)]
    Dv=np.array(D,float)
    # normals of hyperplanes spanned by D (worst cases) and random directions
    for S in itertools.combinations(range(len(D)),d):
        A=Dv[list(S)][1:]-Dv[S[0]]
        if d==2: v=np.array([-A[0][1],A[0][0]])
        else: v=np.cross(A[0],A[1])
        if np.linalg.norm(v)>0: dirs.append(v/np.linalg.norm(v))
    for _ in range(200):
        v=rng.normal(size=d); dirs.append(v/np.linalg.norm(v))
    # largest fraction of D in an affine hyperplane -> expected true exponent
    fr=max(np.sum(np.abs((Dv-Dv[a])@e)<1e-9) for e in dirs for a in range(len(D)))/len(D)
    gam=-math.log(fr)/math.log(b)
    out=[]
    for j in range(2,J+1):
        P=caps(D,b,j)
        out.append(max(maxslab(P,e,float(b)**-u)/(len(P)*float(b)**(-u*gam)) for e in dirs for u in range(0,j+1)))
    print(f"{nm:42s} hyperplane fraction {fr:.3f} gamma={gam:.3f} NC const, J=2..{J}:"," ".join(f"{x:.2f}" for x in out),flush=True)
# (b) product Cantor sets in d=3, exponential sums over k in Cantor subset of {0..b^J-1}
ps=[2.5,3.0,3.2,3.3,10/3,3.6,4.0]
def work(a):
    ks,N,t0,t1,Mt=a
    Mx=4*N; tot=[]
    for x in range(t0,t1,64):
        t=(2*np.arange(x,min(t1,x+64))+1).astype(np.int64)
        res=[]
        for k in ks:
            ph=((k*k)[None,:]*t[:,None])%Mt
            v=np.zeros((len(t),Mx),complex); v[:,k]=np.exp(2j*np.pi*ph/Mt)
            f=np.abs(np.fft.ifft(v,axis=1)*Mx); res.append(np.stack([np.mean(f**p,axis=1) for p in ps],1))
        tot.append(np.sum(res[0]*res[1]*res[2],axis=0))
    return sum(tot)
def cantor1(D,b,J):
    k=np.zeros(1,dtype=np.int64)
    for i in range(J): k=(k[:,None]*b+np.array(D)[None,:]).ravel()
    return k
for nm,(b,Ds,Js) in {'b=3, {0,2}^3':(3,[[0,2]]*3,(1,2,3,4,5,6)),'b=3, {0,1}^3':(3,[[0,1]]*3,(1,2,3,4,5,6)),'b=3 {0,2}x{0,1,2}x{0,1,2}':(3,[[0,2],[0,1,2],[0,1,2]],(1,2,3,4,5,6)),'b=4 {0,1}x{0,1}x{0,1,2,3}':(4,[[0,1],[0,1],[0,1,2,3]],(1,2,3,4,5))}.items():
    for J in Js:
        N=b**J; ks=[cantor1(D,b,J) for D in Ds]; Mt=16*N*N; n=Mt//2; ed=np.linspace(0,n,65).astype(int)
        with Pool(8) as P: r=sum(P.map(work,[(ks,N,ed[i],ed[i+1],Mt) for i in range(64)]))
        card=np.prod([float(len(k)) for k in ks])
        print(f"{nm:28s} J={J} N={N:4d} #caps={int(card):9d} |F|_p/(#)^(1/2): "+" ".join(f"{p:.3g}:{(v/n)**(1/p)/card**.5:.4f}" for p,v in zip(ps,r)),flush=True)
