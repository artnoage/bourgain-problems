# degree 8: lambda' with six low letters, c'=p'=0 but k(lambda') != 0 (mirrored pairs: kappa=0; and others); exact
from fractions import Fraction as Fr
import step0
from step0 import P0,setf
from sweeps import laurent
def mk(plus,minus): return tuple([(n,1) for n in plus]+[(n,-1) for n in minus])
def test(name,lp,f1,f2):
    c=sum(s for n,s in lp); p=sum(s*n for n,s in lp); assert c==0 and p==0
    g=lambda h:P0(lp+((h,1),(h,-1)))
    H=10**5
    a=laurent(g,H,N=12); b=laurent(lambda h:g(-h),H,N=12)
    same=all(abs(a[k]-(-1)**k*b[k])/H**k<1e-40 for k in range(7))
    r=[]
    for A in (50,200,1000,10**4,10**6):
        q=(A,3*A+5,A+3,3*A+4); kz=Fr(1,q[0]**2)+Fr(1,q[1]**2)-Fr(1,q[2]**2)-Fr(1,q[3]**2)
        f=lambda j:g(j)+g(-j)
        r.append(float((f(q[0])+f(q[1])-f(q[2])-f(q[3]))/kz))
    print(name,"f1,f2=",f1,f2,": c_0=%.1e c_1=%.6f c_2=%.6f c_3=%.6f c_4=%.6f"%tuple(float(x) for x in a[:5]),"same for -h:",same," ratios (c-a=3, a=50..1e6):",["%.5f"%x for x in r])
for f1,f2 in ((1,0),(1,1),(2,-1)):
    setf(f1,f2)
    test("mirrored (1,2,-3)",mk((1,2,-3),(-1,-2,3)),f1,f2)
    test("mirrored (1,1,-2)",mk((1,1,-2),(-1,-1,2)),f1,f2)
    test("mirrored (1,4,-5)",mk((1,4,-5),(-1,-4,5)),f1,f2)
    test("k!=0 (1,1,4)-(2,2,2)",mk((1,1,4),(2,2,2)),f1,f2)
    test("k!=0 (0,3,3)-(1,1,4)",mk((0,3,3),(1,1,4)),f1,f2)
    test("k!=0 (1,2,-2)-(-1,-1,3)",mk((1,2,-2),(-1,-1,3)),f1,f2)
