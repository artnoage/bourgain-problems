import numpy as np, sys, time
def primes(n):
    s=np.ones(n+1,bool); s[:2]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=0
    return np.nonzero(s)[0]
P=[int(p) for p in primes(1100) if p>2]
sel=P[:40]+[p for p in P[40:] if p%7==1][:12]
rN=0;rE=0;minlow=9;mins=9
print(' p   sup_t L4/sigma (N)   sup_t eta   eta*sqrt p/log^2 p   eta*sqrt p   min sigma on 1/2<=t<=p/2   Var(V/p)')
for p in sel:
    V=(np.arange(p)**2)%p
    G=40 if p<100 else (12 if p<300 else 4)
    ts=np.concatenate([[1e-6,1e-4,1e-3,.003,.01,.03,.1],np.linspace(0,p/2,int(G*p/2)+1)[1:],[.5]])
    best=0;eta=0;ms=9
    for block in np.array_split(ts,max(1,len(ts)//400)):
        E=np.exp(2j*np.pi*np.outer(block,V)/p); mu=E.mean(1)
        # accurate fluctuation for small t: subtract using expm1-like form
        fl=E-mu[:,None]; s=np.sqrt((abs(fl)**2).mean(1)); l4=((abs(fl)**4).mean(1))**.25
        ok=block>=1e-3
        best=max(best,(l4[ok]/s[ok]).max())
        F=np.fft.fft(E,axis=1); ac=np.fft.ifft(abs(F)**2,axis=1)/p
        eta=max(eta,abs(ac[:,1:]-(abs(mu)**2)[:,None]).max())
        big=block>=.5
        if big.any(): ms=min(ms,s[big].min())
    rN=max(rN,best);mins=min(mins,ms);c=eta*p**.5/np.log(p)**2;rE=max(rE,c)
    print(f'{p:4d} {best:.4f}  {eta:.4f} {c:.3f}  {eta*p**.5:.3f}  {ms:.4f}  {np.var(V/p):.4f}')
print('max over primes: (N)-constant',rN,' eta*sqrt p/log^2p',rE,' min sigma for |t|>=1/2:',mins)
