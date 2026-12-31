# Lemma 3.2: exact collision numbers m_n = sum_g mu^n(g)^2 and sup_g mu^n(g) for special algebraic parameters,
# with exact arithmetic in Q(sqrt d) (pairs of Fractions scaled to integers).  Compare with (5000/5001)^{floor(n/2)}.
from fractions import Fraction as F
from collections import Counter
import math
class Q:  # a+b*sqrt(d)
    __slots__=('a','b','d')
    def __init__(s,a,b=0,d=5): s.a=F(a); s.b=F(b); s.d=d
    def __add__(s,o): return Q(s.a+o.a,s.b+o.b,s.d)
    def __sub__(s,o): return Q(s.a-o.a,s.b-o.b,s.d)
    def __mul__(s,o): return Q(s.a*o.a+s.d*s.b*o.b,s.a*o.b+s.b*o.a,s.d)
    def key(s): return (s.a,s.b)
def run(name,lam,E,N):
    one=Q(1,0,lam.d); zero=Q(0,0,lam.d)
    a=[E-lam,E+lam]
    # state: matrix (p,q;r,s); right multiplication by [[a,-1],[1,0]]
    cur={ (one.key(),zero.key(),zero.key(),one.key()):1 }
    d=lam.d; out=[]
    for n in range(1,N+1):
        new=Counter()
        for (p,q,r,s),m in cur.items():
            P=Q(*p,d);R=Q(*r,d);QQ=Q(*q,d);S=Q(*s,d)
            for x in a:
                np_=(P*x+QQ); nq=(zero-P); nr=(R*x+S); ns=(zero-R)
                new[(np_.key(),nq.key(),nr.key(),ns.key())]+=m
        cur=new
        mn=sum(v*v for v in cur.values())/4**n; sup=max(cur.values())/2**n
        assert mn<=(5000/5001)**(n//2)+1e-15
        if n>=3: assert sup<=math.exp(-n/40000)
        out.append((n,len(cur),round(sup*2**n),mn**(1/n)))
    print(name,'n,distinct,max mult,m_n^(1/n):',out[-1], ' first n with collisions:',next((o[0] for o in out if o[1]<2**o[0]),None))
N=13
run('lam=1/2,E=0',Q(F(1,2)),Q(0),N)
run('lam=1/2,E=1',Q(F(1,2)),Q(1),N)
run('lam=1/2,E=1/2',Q(F(1,2)),Q(F(1,2)),N)
run('lam=1,E=0',Q(1),Q(0),N)
run('lam=1/4,E=0',Q(F(1,4)),Q(0),N)
run('lam=1/4,E=1/4',Q(F(1,4)),Q(F(1,4)),N)
run('lam=(sqrt5-1)/4 (2lam=1/phi),E=0',Q(F(-1,4),F(1,4),5),Q(0,0,5),N)
run('lam=sqrt2/4,E=0',Q(0,F(1,4),2),Q(0,0,2),N)
run('lam=sqrt3/6,E=0',Q(0,F(1,6),3),Q(0,0,3),N)
run('lam=sqrt2-1,E=0',Q(-1,1,2),Q(0,0,2),N)
run('lam=1/10,E=0',Q(F(1,10)),Q(0),N)
run('lam=(3-2sqrt2)/2,E=0',Q(F(3,2),-1,2),Q(0,0,2),N)
