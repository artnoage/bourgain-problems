# degree 10, full normal form: ratio (sum kappa_j(P'(j)+P'(-j)))/(kappa.z) for all sizes of a, including the region where the sets P and R begin
import sys
sys.argv=['x','2','1','6','1','1']
from full import *
S=NS+NW
for low in ((1,1,2,2),(1,1,1,1),(1,1,1,2)):
    f=lru_cache(None)(lambda j:P(S,INF,diag(*low,j))+P(S,INF,diag(*low,-j)))
    out=[];mx=(0,0)
    a=5
    while a<10**9:
        for da in range(0,3):
            A=a+da; q=(A,3*A+5,A+3,3*A+4); kz=Fr(1,q[0]**2)+Fr(1,q[1]**2)-Fr(1,q[2]**2)-Fr(1,q[3]**2)
            r=float((f(q[0])+f(q[1])-f(q[2])-f(q[3]))/kz)
            if abs(r)>mx[0]: mx=(abs(r),A)
        out.append((A,round(r,4))); a=int(a*1.7)+1
    # positions where the function changes its formula: bisect for jumps of h^2 P'(h) between consecutive powers of 2
    print("low",low,"max |ratio| = %.4g at a=%d"%mx," samples:",out[::3],flush=True)
    # look for jumps: scan h=2^x
    prev=None; jumps=[]
    for e in range(4,120):
        h=int(2**(e/4)); v=float(h*h*f(h))
        if prev is not None and abs(v-prev[1])>1e-3*max(1,abs(v)) and h>200: jumps.append((prev[0],h,round(prev[1],3),round(v,3)))
        prev=(h,v)
    print("   h^2(P'(h)+P'(-h)) changes by more than 1e-3 between:",jumps[:12],flush=True)
