# small integer combinations for small N, and the minimal gap of the 2^N free-fermion levels
import numpy as np, sys, time, itertools, math
from scipy.linalg import eigvalsh_tridiagonal
rng=np.random.default_rng(20261230)
def cantor(rng,size,depth=40):
    d=rng.integers(0,2,size=(depth,)+size)*2
    p=3.0**-np.arange(1,depth+1)
    return np.tensordot(p,d,axes=(0,0))
laws={'uniform':lambda r,s: r.random(s),
      'uniform/5':lambda r,s: 0.2*r.random(s),
      'cantor':lambda r,s: cantor(r,s),
      'cauchy':lambda r,s: r.standard_cauchy(s),
      'exp-scale':lambda r,s: np.exp(6*r.random(s))*np.sign(r.random(s)-.5)}
def Nset(N,m):
    return sum(math.comb(N,h)*math.comb(m-1,h-1)*2**h for h in range(1,min(N,m)+1))
def allk(N,m):
    # all k in Z^N with |k|_1=m
    out=[]
    def rec(i,rest,cur):
        if i==N-1:
            if rest==0: out.append(cur+[0])
            else: out.append(cur+[rest]); out.append(cur+[-rest])
            return
        for a in range(-rest,rest+1): rec(i+1,rest-abs(a),cur+[a])
    rec(0,m,[])
    return np.array(out,dtype=np.int16)
print('minimal |sum k_i E_i| over |k|_1=m: median and minimum over samples; exponent = log(1/min)/log Nset')
for N,ms,S in [(4,[1,2,3,4,6,8,10],1500),(6,[2,3,4,6,8],800),(8,[2,3,4,5,6],400),(10,[2,3,4,5],200)]:
    Ks={m:allk(N,m) for m in ms}
    for m in ms: assert len(Ks[m])==Nset(N,m),(N,m,len(Ks[m]),Nset(N,m))
    for name,f in laws.items():
        V=f(rng,(S,N))
        E=np.array([eigvalsh_tridiagonal(V[i],np.ones(N-1)) for i in range(S)])
        row=[]
        for m in ms:
            K=Ks[m].astype(float); mn=np.empty(S)
            for i in range(S): mn[i]=np.abs(K@E[i]).min()
            med=np.median(mn); lo=mn.min(); c=Nset(N,m)
            row.append('m=%d(|Z|=%d): %.1e/%.1e exp %.2f/%.2f'%(m,c,med,lo,math.log(1/med)/math.log(c),math.log(1/lo)/math.log(c)))
        print('N=%d %-10s '%(N,name)+'; '.join(row),flush=True)
print()
print('minimal gap of the 2^N levels: median, minimum over samples, and -log(gap)/N')
for N,S in [(6,2000),(8,2000),(10,1500),(12,600),(14,300),(16,100),(18,40)]:
    for name,f in laws.items():
        V=f(rng,(S,N)); g=np.empty(S)
        for i in range(S):
            E=eigvalsh_tridiagonal(V[i],np.ones(N-1)).astype(np.longdouble)
            s=np.zeros(1,dtype=np.longdouble)
            for e in E: s=np.concatenate([s,s+e])
            s.sort(); g[i]=float(np.diff(s).min())
        print('N=%2d %-10s med %.2e min %.2e  rate med %.2f max %.2f'%(N,name,np.median(g),g.min(),-math.log(max(np.median(g),1e-300))/N,-math.log(max(g.min(),1e-300))/N),flush=True)
