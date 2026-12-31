# Lemma 6 when there are no good numbers: the coordinates are the beta_nu; ||f|| <= sup_v sum_{j in D} G(j,v); all (k,q,a) with k<=60 and some larger k
import numpy as np, math
from lcb import omega
from lemma6_norms import logG, xoftau
mx=0; arg=None
def val(k,q,a):
    J=np.arange(a,k+1,q); T=math.pi/2*math.sqrt(k); us=xoftau(np.linspace(1e-4,T-1e-4,max(200,int(20*T))),k)
    return max(np.exp(logG(J,u,k)).sum() for u in us)
for k in range(1,61):
    for q in range(1,k+3):
        for a in range(0,min(q,k+1)):
            v=val(k,q,a)
            if v>mx: mx=v;arg=(k,q,a)
print("k<=60, all q, a: max of sup_v sum G =",round(mx,3),"at (k,q,a) =",arg)
for k in (255,1000,10000,250000):
    q=int(math.sqrt(k)/16)+1      # smallest q with 16q > sqrt(k): no good numbers
    v=val(k,q,0); print("k =",k,"q =",q,"(16q > sqrt k): sup_v sum G =",round(v,3))
