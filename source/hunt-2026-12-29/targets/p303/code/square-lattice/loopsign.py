"""Test only: relative sign in Step 4 of Proposition 9.2 of the note, in exact integer arithmetic. For every word (6.3) with r <= 16
and both signs sig: the letters of one turn change the real structure c into T^{-N} c T^N, T = T_{delta_0}, N = 8-(i+j+i'+j'), and kappa grows by sig/2 at every letter."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def ip(a,b): return a[0]*b[1]-a[1]*b[0]
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def ap(A,x): return (A[0][0]*x[0]+A[0][1]*x[1],A[1][0]*x[0]+A[1][1]*x[1])
def twist(v,sig):   # a -> a+sig<v,a>v
    c0=ap2(v,(1,0),sig); c1=ap2(v,(0,1),sig)
    return [[c0[0],c1[0]],[c0[1],c1[1]]]
def ap2(v,a,sig):
    s=sig*ip(v,a); return (a[0]+s*v[0],a[1]+s*v[1])
def prim(x):
    x=[F(t) for t in x]; from math import lcm
    d=lcm(*[t.denominator for t in x]); x=[int(t*d) for t in x]; g=gcd(*x); return (x[0]//g,x[1]//g)
def eig(c,lam):
    M=[[c[0][0]-lam,c[0][1]],[c[1][0],c[1][1]-lam]]
    r=M[0] if any(M[0]) else M[1]
    return prim((r[1],-r[0]))
def typ(c,d):
    if ap(c,d)==d: return 'N'
    if ap(c,d)==(-d[0],-d[1]): return 'G'
    n=abs(ip(d,ap(c,d))); return {1:'O',2:'D'}.get(n,'?%s'%n)
d=(1,0)
def kap(c):
    # c d = p d + nu f, <d,f>=1, f=(0,1)+..; f fixed as (0,1)
    x=ap(c,d); return (F(x[0],x[1]) if x[1] else None, x[1])
for sig in (1,-1):
    ok=True; vals=set()
    for i,j,i2,j2 in product(range(3),repeat=4):
        if 8+2*(i+j+i2+j2)>16: continue
        w='s'+'se'*i+'e'+'|G'+'e'+'es'*j+'s'+'|N'+'s'+'se'*i2+'e'+'|G'+'e'+'es'*j2+'s'+'|N'
        for a in range(-2,3):
            # N-phase: c d = d, c(0,1) = a d - (0,1); two ovals: <r,v>=+-1 -> a even
            c=[[1,a],[0,-1]]
            r,v=eig(c,1),eig(c,-1)
            if abs(ip(r,v))!=1: continue
            c0=c; seq=['N']; steps=[]; good=True; k=0
            while k<len(w):
                ch=w[k]
                if ch=='|':
                    if typ(c,d)!=w[k+1]: good=False
                    k+=2; continue
                vv=eig(c,-1) if ch=='s' else eig(c,1)
                kb=kap(c); c=mul(twist(vv,sig),c); ka=kap(c)
                if kb[0] is not None and ka[0] is not None: steps.append(ka[0]-kb[0])
                seq.append(typ(c,d)); k+=1
            # c = T^{-N} c0 T^{N}
            N=None
            for n in range(-40,41):
                T=[[1,sig*n],[0,1]]; Ti=[[1,-sig*n],[0,1]]
                if mul(mul(Ti,c0),T)==c: N=n
            if not good or N is None or N!=8-(i+j+i2+j2) or any(st!=F(sig,2) for st in steps): ok=False; print('BAD',sig,i,j,i2,j2,a,seq,N,set(steps))
            vals.add((i+j+i2+j2,N))
    print('sig',sig,'ok',ok,sorted(vals))
