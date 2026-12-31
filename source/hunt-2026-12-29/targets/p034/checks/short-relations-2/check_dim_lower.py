"""Proposition R': d(B) >= c j log(|B|/(C j)) if B has no relation (0,+-1) of length <= 2j.  Test on sets of different kinds:
   BCH columns {(x,x^3,..,x^(2t-1))} in F_2^(st) (no relation of length <= 2t: j=t), B_h-sets of Bose-Chowla in Z (j=h), intervals (j=1).
   d(B) = (E||sum w_a a||_inf)^2/|B| by Monte Carlo."""
import numpy as np, math
rng=np.random.default_rng(3)
POLY={3:0b1011,4:0b10011,5:0b100101,6:0b1000011,7:0b10000011,8:0b100011101}
def mul(a,b,s):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a>>s: a^=POLY[s]
    return r
def wht(v):
    h=1; n=v.shape[-1]
    while h<n:
        v=v.reshape(v.shape[0],-1,2,h); v=np.stack((v[:,:,0]+v[:,:,1],v[:,:,0]-v[:,:,1]),2).reshape(v.shape[0],n); h*=2
    return v
print('BCH columns in F_2^(st)')
for s,t in ((4,1),(5,1),(6,1),(7,1),(8,1),(4,2),(5,2),(6,2),(7,2),(8,2),(4,3),(5,3),(6,3)):
    B=[]
    for x in range(1,1<<s):
        x2=mul(x,x,s); y=x; v=0
        for i in range(t): v|=y<<(s*i); y=mul(y,x2,s)
        B.append(v)
    M=len(B); N=1<<(s*t); R=20 if N<=1<<16 else 6; P=np.zeros((R,N),complex); P[:,B]=np.exp(2j*np.pi*rng.random((R,M)))
    d=np.abs(wht(P)).max(1).mean()**2/M; print(f'   s={s} t={t}: |B|={M}, dim={s*t}, d(B)={d:.2f}, j log(e|B|/j)={t*math.log(math.e*M/t):.2f}, ratio {d/(t*math.log(math.e*M/t)):.3f}')
print('Bose-Chowla B_h-sets modulo p^h-1 (all sums of h elements different), as sets of integers')
def bose(p,h):
    # GF(p^h) by a primitive polynomial found by search; B={log(g+a)}
    import itertools
    n=p**h-1
    fac=[q for q in range(2,n+1) if n%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    def pm(u,v,f):
        r=[0]*(2*h-1)
        for i,a in enumerate(u):
            for k,b in enumerate(v): r[i+k]=(r[i+k]+a*b)%p
        for i in range(2*h-2,h-1,-1):
            c=r[i]; r[i]=0
            for k in range(h): r[i-h+k]=(r[i-h+k]-c*f[k])%p
        return tuple(r[:h])
    def pw(u,e,f):
        r=(1,)+(0,)*(h-1)
        while e:
            if e&1: r=pm(r,u,f)
            u=pm(u,u,f); e>>=1
        return r
    one=(1,)+(0,)*(h-1); g=(0,1)+(0,)*(h-2)
    for f in itertools.product(range(p),repeat=h):
        if f[0]==0 or pw(g,n,f)!=one or any(pw(g,n//q,f)==one for q in fac): continue
        # irreducible iff order of g is p^h-1
        L={};u=one
        for e in range(n): L[u]=e; u=pm(u,g,f)
        if len(L)==n: return sorted(L[(a,1)+(0,)*(h-2)] for a in range(p))
for p,h in ((11,2),(23,2),(47,2),(97,2),(7,3),(11,3),(17,3),(5,4),(7,4)):
    B=bose(p,h); B=[b for b in B if b>0]; M=len(B); N=1<<int(math.ceil(math.log2(16*max(B)))); R=20 if N<=1<<17 else 8; P=np.zeros((R,N),complex); P[:,B]=np.exp(2j*np.pi*rng.random((R,M)))
    d=np.abs(np.fft.fft(P,axis=1)).max(1).mean()**2/M; print(f'   p={p} h={h}: |B|={M}, max={max(B)}, d(B)={d:.2f}, j log(e|B|/j)={h*math.log(math.e*M/h):.2f}, ratio {d/(h*math.log(math.e*M/h)):.3f}')
print('intervals [1,M] (relation of length 3: j=1)')
for M in (10,100,1000,10000):
    N=1<<int(math.ceil(math.log2(16*M))); P=np.zeros((20,N),complex); P[:,1:M+1]=np.exp(2j*np.pi*rng.random((20,M))); d=np.abs(np.fft.fft(P,axis=1)).max(1).mean()**2/M; print(f'   M={M}: d={d:.2f}, log(eM)={math.log(math.e*M):.2f}, ratio {d/math.log(math.e*M):.3f}')
