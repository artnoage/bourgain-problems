# exact check of (3.4): action on upper half space, via hermitian matrices / quaternions, with Gaussian rationals
from fractions import Fraction as F
import random
class G:
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=F(a); s.b=F(b)
    def __add__(s,o): o=o if isinstance(o,G) else G(o); return G(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return G(-s.a,-s.b)
    def __sub__(s,o): o=o if isinstance(o,G) else G(o); return G(s.a-o.a,s.b-o.b)
    def __mul__(s,o): o=o if isinstance(o,G) else G(o); return G(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def conj(s): return G(s.a,-s.b)
    def n2(s): return s.a*s.a+s.b*s.b
    def __truediv__(s,o): o=o if isinstance(o,G) else G(o); d=o.n2(); r=s*o.conj(); return G(r.a/d,r.b/d)
    def __eq__(s,o): return s.a==o.a and s.b==o.b
def rnd(): return G(F(random.randint(-50,50),random.randint(1,20)),F(random.randint(-50,50),random.randint(1,20)))
# standard Poincare extension of (a z+b)/(c z+d), ad-bc = D : (z,t) -> ( ((az+b)conj(cz+d)+a conj(c) t^2)/(|cz+d|^2+|c|^2t^2), |D| t/(...) )
ok=True
for _ in range(2000):
    q,p,c=rnd(),rnd(),rnd()
    if c.n2()==0: continue
    z=rnd(); t2=F(random.randint(1,50),random.randint(1,20))   # t^2
    # g(z)=q-c/(z-p) = (q z - q p - c)/(z-p); matrix a=q,b=-qp-c,c=1,d=-p, det=-qp+qp+c=c
    a,b,cc,d=q,-(q*p)-c,G(1),-p
    den=(cc*z+d).n2()+cc.n2()*t2
    Z1=((a*z+b)*(cc*z+d).conj()+a*cc.conj()*t2)/G(den)
    den2=(z-p).n2()+t2
    Z2=q-(c*(z-p).conj())/G(den2)
    ok&=(Z1==Z2) and den==den2
print('3.4 exact on 2000 random Gaussian rational samples:',ok)
