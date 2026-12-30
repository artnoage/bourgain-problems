import numpy as np
from walk import *
rng=np.random.default_rng(11)
from collections import Counter
typ={(0.5,0.5):'O',(1,1):'D',(1,0):'N',(0,1):'G'}
ok=0; badc=0; tot=Counter()
for t in range(40):
    C=norm1(haar(rng)); q=qarr(C); cr=crit(C); W=word(cr); th=[a for a,_ in W]; L=''.join(l for _,l in W); ps=parse(L)
    n=len(th); seq=[]
    for k in range(n):
        a=th[k]; b=th[(k+1)%n]+(2*np.pi if k==n-1 else 0); m=(a+b)/2; 
        if b-a<2e-2: seq.append('?'); continue
        w=(1-1e-5)*np.exp(1j*m); U=w*Wfun(q,w,400000)
        oR,oI,D,err=periods_real(q,np.array([m]))
        x=abs(U.imag)*2*np.pi/oR[0]; y=abs(U.real)*2*np.pi/oI[0]
        key=min(typ,key=lambda kk: abs(kk[0]-x)+abs(kk[1]-y)); dist=abs(key[0]-x)+abs(key[1]-y)
        seq.append(typ[key] if dist<0.02 else '?(%.2f,%.2f)'%(x,y))
    match=any(all(s in ('?',) or s[0]=='?' or s==p[0] for s,p in zip(seq,pp)) for pp in ps)
    tot[match]+=1
    unk=sum(s[0]=='?' for s in seq)
    if not match or t<5: print(L,seq,'match',match,'unknown',unk)
print(tot)
