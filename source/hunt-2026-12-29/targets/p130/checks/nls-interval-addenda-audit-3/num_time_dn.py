#!/usr/bin/env python3
"""(DN): measured frequencies against N.2: omega_j = lambda_j + (1/4) d/dI_w ( Z'_4+Z'_6 ) of the Dirichlet problem for 4f on odd modes w."""
import subprocess
from concurrent.futures import ThreadPoolExecutor
def pred(I,b):
    n=len(I); w=[2*j+1 for j in range(n)]; m=sum(I); B=4*b; out=[]
    for j in range(n):
        s=2*B*m-B/2*I[j]
        for l in range(n):
            if l!=j:
                G=1/(w[j]-w[l])**2+1/(w[j]+w[l])**2
                s+=-B*B/8*(I[l]**2+2*I[j]*I[l])*G
        s+=-3*B*B/32*I[j]**2/w[j]**2
        out.append(s/4)
    return out
def run(eps,b,c,h=0.004):
    r=subprocess.run(["./num_time_dn",str(eps),str(b),"0",str(300/eps),str(h),str(len(c)-1)]+[str(x) for x in c],capture_output=True,text=True).stdout
    p=[l.split() for l in r.split("\n") if l]; return [float(x[1]) for x in p],[float(x[2]) for x in p]
c=[1.0,0.83,0.47,0.31,0.19,0.12]
cs=[(e,b,c) for b in (1.,-1.) for e in (0.02,0.01,0.005)]
with ThreadPoolExecutor(6) as ex: res=list(ex.map(lambda t:run(*t),cs))
for (e,b,c),(om,I) in zip(cs,res):
    p=pred(I,b)
    print("eps=%g b=%g (omega-lambda-prediction)/eps^3:"%(e,b),["%.2f"%((o-q)/e**3) for o,q in zip(om,p)],
          " second order part/eps^2:",["%.3f"%((q-(2*b*sum(I)-b/2*I[j]))/e**2) for j,q in enumerate(p)])
