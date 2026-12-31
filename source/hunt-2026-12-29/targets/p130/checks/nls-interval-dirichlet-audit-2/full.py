# Proposition 3.9 as a whole for P_red, f(y)=f1 y+f2 y^2 (m=0), exact: Step 0, symbolic sweeps, sweeps in w_1; degree 10, functions of the actions
import sys,time
from fractions import Fraction as Fr
from functools import lru_cache
from math import factorial
sys.setrecursionlimit(20000)
import step0, sweeps
from step0 import P0,diag
from sweeps import splits,D,ok,info,INF,laurent,GAM
from collections import Counter
NS=int(sys.argv[1]); NW=int(sys.argv[2]); N0=2**int(sys.argv[3]); f1,f2=Fr(sys.argv[4]),Fr(sys.argv[5])
step0.setf(f1,f2)
start=lru_cache(None)(lambda l:P0(l))
@lru_cache(None)
def step(s,l):
    if s<=NS:
        x=info(l); return None if x is None else x[1]
    k=Counter()
    for n,e in l: k[n]-=e
    w=max([max(1,abs(n)) for n,v in k.items() if v],default=0)
    if w<N0: return None
    w4=sorted((max(1,abs(n)) for n,_ in l),reverse=True)[3]
    if 64*len(l)**2*w4*w4>w: return None
    return (w//N0).bit_length()-1
@lru_cache(None)
def P(s,i,l):
    if s==0: return start(l)
    st=step(s,l); tot=Fr(0)
    if not (st is not None and st<i): tot+=P(s-1,INF,l)
    js={step(s,lb) for la,cc,ma,lb,mb in splits(l)}; js.discard(None)
    for j in sorted(js):
        if j>=i or (st is not None and j<st<i): continue
        tot+=Delta(s,j,l)
    return tot
@lru_cache(None)
def Delta(s,j,l):
    tot=Fr(0)
    for n in range(1,(len(l)-4)//4+1): tot+=(ad(s,j,n,0,l)-ad(s,j,n,1,l)/(n+1))/factorial(n)
    return tot
@lru_cache(None)
def ad(s,j,n,kind,l):
    if n==0:
        if kind==1 and step(s,l)!=j: return Fr(0)
        return P(s,j,l)
    tot=Fr(0)
    for la,cc,ma,lb,mb in splits(l):
        if step(s,lb)!=j: continue
        f=P(s,j,lb)
        if f==0: continue
        a=ad(s,j,n-1,kind,la)
        if a==0: continue
        tot+=(-1 if cc[1]==1 else 1)*a*ma*f/D(lb)*mb
    return tot
if __name__=="__main__":
    S=NS+NW
    for low in ((1,1,2,2),(1,1,1,2),(1,2,2,3),(-1,1,1,2),(1,1,1,1),(1,1,3,3),(1,1,2,3)):
        t=time.time(); q=10*max(abs(x) for x in low); H=4*GAM*(18*q)**2
        gp=laurent(lambda h:P(S,INF,diag(*low,h)),H,N=12); gm=laurent(lambda h:P(S,INF,diag(*low,-h)),H,N=12)
        g0=laurent(lambda h:P(0,INF,diag(*low,h)),H,N=12)
        a=10**9; quad=(a,3*a+5,a+3,3*a+4)
        f=lambda j:P(S,INF,diag(*low,j))+P(S,INF,diag(*low,-j))
        kz=Fr(1,quad[0]**2)+Fr(1,quad[1]**2)-Fr(1,quad[2]**2)-Fr(1,quad[3]**2)
        r=(f(quad[0])+f(quad[1])-f(quad[2])-f(quad[3]))/kz
        same=all(abs(gp[k]-(-1)**k*gm[k])/H**k<1e-40 for k in range(6))
        print("low",low,"after Step 0: c_2=%.6f"%float(g0[2]),"; final: c_0=%.1e, c_1=%.1e, c_2=%.6f, c_3=%.4f, c_4=%.4f"%tuple(float(x) for x in gp[:5]),"same for -h:",same,"; long quadruple a=1e9, c-a=3: ratio=%.6f, 2c_2=%.6f"%(float(r),2*float(gp[2])),"[%.0fs]"%(time.time()-t),flush=True)
