# are the values of the BGVW table finite-time values?  R_N cut (not rounded) to four digits
import numpy as np
from evolve import *
s2=2**.5
ONE4=np.ones((4,4)); F4=np.array([[1j**(j*k) for k in range(4)] for j in range(4)])/2
SQ_ENWS=np.array([(1,0),(0,1),(-1,0),(0,-1)])
C0=np.array([[0,0,s2],[1,1,0],[1,-1,0]])/s2
coins={'C_G^4':(ONE4/2-np.eye(4),SQ_ENWS,(.6593,.4069,.4069,.2878)),'C_F^4':(F4,SQ_ENWS,(.5517,.3882,.3882,.2880)),
       'C_G^3':(2*np.ones((3,3))/3-np.eye(3),TRI,(.8017,.2411,.2411)),'C_0^3':(C0,TRI,(.6365,.6365,.5462))}
ok=None
for name,(C,V,t) in coins.items():
    R,a,_=Rseq(C,V,300); good=set()
    for n in range(len(R)):
        e=np.sort(np.linalg.eigvalsh(R[n]))[::-1]
        if np.all(np.floor(e*1e4+1e-6)==np.round(np.array(t)*1e4)): good.add(n)
    e=np.sort(np.linalg.eigvalsh(R[-1]))[::-1]
    print(name,'R_300:',np.round(e,5),' table = R_N cut to 4 digits for N in',(min(good),max(good)) if good else None,len(good))
    ok=good if ok is None else ok&good
print('all four rows at once: N in',sorted(ok))
