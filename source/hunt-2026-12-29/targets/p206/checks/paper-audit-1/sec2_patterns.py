import numpy as np
from math import gcd, floor
def nabs(n,P): r=np.mod(n,P); return np.minimum(r,P-r)
for e in range(7,14):
    P=3**e; s=P//16; n=np.arange(-6*P,6*P+1) if e<=11 else np.arange(-(3*P//2),3*P//2+1)
    g =np.where(nabs(n,P)*8<=P,-1,1); g0=np.where(nabs(n,P)<=s,-1,1)
    tw=np.zeros(P,bool); tw[np.mod(2*np.arange(-s,s+1),P)]=True; g1=np.where(tw[np.mod(n,P)],-1,1)
    a=nabs(n,P); g2=np.where((a>0)&(a<=2*s),-1,1); gp=np.where(nabs(n,3*P)*8<=3*P,-1,1)
    r=np.arange(P); Rm=(8*r>3*P)&(8*r<5*P); R0=nabs(r,P)*8<=P; Rp=np.zeros(3*P,bool); Rp[np.arange(2,2*(s//2)+1,2)]=True
    ok=[]
    for f in (g,g0,g1,g2,gp):
        ok.append(not np.any(Rm[np.mod(n[f==-1],P)])); ok.append(not np.any(Rp[np.mod(n[f==1],3*P)])); ok.append(np.array_equal(f,f[::-1]))
    ok.append(not np.any(R0[np.mod(n[g==1],P)]))
    # progressions
    ir=np.where(Rm)[0]; ok.append(np.all(np.diff(ir)==1)); ok.append(gcd(2,3*P)==1)
    print(e,P,'s',s,'all',all(ok),'len R-',Rm.sum(),'>=P/5',Rm.sum()*5>=P,'len R+',Rp.sum(),'>=3P/100',Rp.sum()*100>=3*P,'len R0',R0.sum(),'>=P/5',R0.sum()*5>=P,'2s>=',2*s/P)
