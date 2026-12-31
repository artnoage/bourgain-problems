# where the function P'(h) changes its formula, and quadruples that straddle such a point (worst case for Lemma 3.11(b))
import sys
sys.argv=['x','2','1','6','1','1']
from full import *
for low,lo,hi in (((1,1,2,2),2048,2435),((1,1,2,2),8192,9741),((1,1,1,1),2048,2435)):
    f=lru_cache(None)(lambda j:P(S0,INF,diag(*low,j))+P(S0,INF,diag(*low,-j))) if False else lru_cache(None)(lambda j:P(NS+NW,INF,diag(*low,j))+P(NS+NW,INF,diag(*low,-j)))
    g=lambda h: float(h*h*f(h))
    a,b=lo,hi
    va=g(a)
    while b-a>1:
        m=(a+b)//2
        if abs(g(m)-va)<1e-2*max(1,abs(va)): a=m
        else: b=m
    print("low",low,"jump between h=%d and %d: h^2 f = %.4f -> %.4f"%(a,b,g(a),g(b)),flush=True)
    worst=(0,)
    for A in range(a-12,a+4):
        for q in ((A,3*A+5,A+3,3*A+4),(A,2*A+3,A+2,2*A+2) if A*A+(2*A+3)**2==(A+2)**2+(2*A+2)**2 else (A,3*A+5,A+3,3*A+4),):
            assert q[0]**2+q[1]**2==q[2]**2+q[3]**2
            kz=Fr(1,q[0]**2)+Fr(1,q[1]**2)-Fr(1,q[2]**2)-Fr(1,q[3]**2)
            s=f(q[0])+f(q[1])-f(q[2])-f(q[3])
            r=float(s/kz)
            if abs(r)>abs(worst[0]): worst=(r,q,float(kz*q[0]**3))
    print("   worst quadruple near the jump: ratio %.4g for %s ; ratio/a = %.4g ; ratio/a^2 = %.4g"%(worst[0],worst[1],worst[0]/worst[1][0],worst[0]/worst[1][0]**2),flush=True)
