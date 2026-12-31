"""Quadruples a^2+b^2=c^2+d^2, a<c<=d<b: how kappa.z grows with b/a (exact arithmetic), and sizes of sums of odd powers."""
from fractions import Fraction as F
def quads(A,P):
    # b=a+p+q-e, 2q(p-e)=e(2a+2p-e), e even, 2<=e<p ; p<=q
    for a in range(1,A+1):
        for p in range(3,P+1):
            for e in range(2,p,2):
                num=e*(2*a+2*p-e); den=2*(p-e)
                if num%den==0:
                    q=num//den
                    if q>=p:
                        b=a+p+q-e; c=a+p; d=a+q
                        assert a*a+b*b==c*c+d*d
                        yield a,b,c,d
n=0; r1=None; r2=None; r3=None; lo=None; hi=None; h3=None; bad=0
for a,b,c,d in quads(250,1500):
    n+=1
    z=F(1,a*a)+F(1,b*b)-F(1,c*c)-F(1,d*d)
    assert z==(c*c-a*a)*(F(1,a*a*c*c)-F(1,b*b*d*d))
    if b>=4*a and c<=2*a:
        t=z*5*a**4/b; r1=t if r1 is None else min(r1,t)
    if c>=2*a:
        t=z*2*a*a; r2=t if r2 is None else min(r2,t)
    t=z*a**4/b; r3=t if r3 is None else min(r3,t)
    s1=F(1,a)+F(1,b)-F(1,c)-F(1,d); s3=F(1,a**3)+F(1,b**3)-F(1,c**3)-F(1,d**3)
    t=s1/(a*z); lo=t if lo is None else min(lo,t); hi=t if hi is None else max(hi,t)
    t=s3*a/z; h3=t if h3 is None else max(h3,t)
print(n,'quadruples with a<=250, c-a<=1500')
print('b>=4a, c<=2a: min of kz*5a^4/b =',float(r1))
print('c>=2a:        min of kz*2a^2   =',float(r2))
print('all:          min of kz*a^4/b  =',float(r3))
print('sum k_j/j / (a kz) in [%.4f,%.4f];  a*sum k_j/j^3 / kz <= %.4f'%(float(lo),float(hi),float(h3)))
