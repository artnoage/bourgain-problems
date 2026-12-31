# (1) order eight: coefficient of a resonant octic monomial in h_2 = [ (1/3){{H_4,chi_2},chi_2} + (1/6){{h_0,chi_2},chi_2} ]_res
#     (F = 0, lambda = 1), computed from the definition of chi_2 with exact rationals, and compared with the tree amplitude (ampN.py).
# (2) order six for G = [[1,sqrt2],[sqrt2,3]] ((A1),(A2) hold, (DC) fails): a resonant sextuple with S != 0 and coefficient != 0,
#     exact arithmetic in Q(sqrt2).
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement as cwr
from collections import defaultdict
from math import factorial
from ampN import amplitude
add=lambda a,b:tuple(x+y for x,y in zip(a,b)); sub=lambda a,b:tuple(x-y for x,y in zip(a,b))
def tools(G,zero,one):
    d=len(G)
    def om(n):
        s=zero
        for i in range(d):
            for j in range(d): s=s+G[i][j]*(n[i]*n[j])
        return s
    triv=lambda n,m:sorted(n)==sorted(m)
    def xi(n,m):                                   # chi_2 has the coefficients i*xi
        if triv(n,m): return zero
        O=om(n[0])+om(n[1])-om(m[0])-om(m[1])
        if O==zero: raise ZeroDivisionError('non-trivial resonance')
        return one/(O*2)
    p4=lambda n,m:one/2                            # H_4, lambda = 1
    p0=lambda n,m:(one/2 if triv(n,m) else zero)   # h_0
    def bracket(p,D):                              # symmetrized coefficient function of {P,chi_2}, P of degree 2D
        def c(n,m):
            n=list(n);m=list(m);N=len(n);assert N==D+1
            s1=zero;c1=0
            for I in combinations(range(N),2):
                nn=[n[i] for i in I]; nr=[n[i] for i in range(N) if i not in I]
                for k in range(N):
                    mm=m[k]; mr=m[:k]+m[k+1:]
                    l=sub(add(nn[0],nn[1]),mm); c1+=1
                    x=xi(nn,[l,mm])
                    if x!=zero: s1=s1+p([l]+nr,mr)*x
            s2=zero;c2=0
            for K in combinations(range(N),2):
                mm=[m[i] for i in K]; mr=[m[i] for i in range(N) if i not in K]
                for k in range(N):
                    nn=n[k]; nr=n[:k]+n[k+1:]
                    l=sub(add(mm[0],mm[1]),nn); c2+=1
                    x=xi([l,nn],mm)
                    if x!=zero: s2=s2+p(nr,[l]+mr)*x
            return (s1/c1-s2/c2)*(2*D)
        return c
    return om,p4,p0,bracket
def h1coef(G,zero=Fr(0),one=Fr(1)):
    om,p4,p0,br=tools(G,zero,one); b=br(p4,2)
    return lambda n,m:b(n,m)/2
def h2coef(G,zero=Fr(0),one=Fr(1)):
    om,p4,p0,br=tools(G,zero,one); a=br(br(p4,2),3); b=br(br(p0,2),3)
    return lambda n,m:a(n,m)/3+b(n,m)/6
if __name__=='__main__':
    Gs=[[[Fr(1),Fr(1,3)],[Fr(1,3),Fr(5,2)]],[[Fr(2),Fr(-3,7)],[Fr(-3,7),Fr(1)]],[[Fr(3),Fr(5,11)],[Fr(5,11),Fr(7,13)]]]
    six=[((3,1),(-1,2),(-2,-3)),((2,-1),(1,3),(-3,-2))]
    print('six-wave example',six,': coefficient in h_1:',[str(h1coef(G)(*six)) for G in Gs])
    octs=[(((0,0),(0,2),(1,1),(1,1)),((0,1),(0,1),(1,0),(1,2))),
          (((0,0),(1,1),(1,1),(2,0)),((0,1),(1,0),(1,0),(2,1)))]
    fr=lambda S:[[Fr(x) for x in p] for p in S]
    for n,m in octs:
        for a in range(2):
            assert sum(p[a] for p in n)==sum(p[a] for p in m)
            for b in range(2): assert sum(p[a]*p[b] for p in n)==sum(p[a]*p[b] for p in m)
        for G in Gs:
            c=h2coef(G)(n,m); A=amplitude(fr(m),fr(n),G)
            print('octuple',n,m,' coefficient in h_2 (symmetrized):',c,'  amplitude/(4!)^2:',A/576,'  equal up to sign:',abs(c)==abs(A/576))
    # (2) Q(sqrt2)
    class Q2:
        __slots__=('a','b')
        def __init__(s,a,b=0): s.a=Fr(a); s.b=Fr(b)
        def __add__(s,o): return Q2(s.a+o.a,s.b+o.b)
        def __sub__(s,o): return Q2(s.a-o.a,s.b-o.b)
        def __mul__(s,o):
            if isinstance(o,Q2): return Q2(s.a*o.a+2*s.b*o.b,s.a*o.b+s.b*o.a)
            return Q2(s.a*o,s.b*o)
        def __truediv__(s,o):
            if isinstance(o,Q2):
                N=o.a*o.a-2*o.b*o.b; return Q2((s.a*o.a-2*s.b*o.b)/N,(s.b*o.a-s.a*o.b)/N)
            return Q2(s.a/o,s.b/o)
        def __eq__(s,o): return s.a==o.a and s.b==o.b
        def __ne__(s,o): return not s==o
        def __hash__(s): return hash((s.a,s.b))
        def __repr__(s): return '(%s) + (%s)*sqrt2'%(s.a,s.b)
    G=[[Q2(1),Q2(0,1)],[Q2(0,1),Q2(3)]]
    h1=h1coef(G,Q2(0),Q2(1))
    R=2; pts=[(x,y) for x in range(-R,R+1) for y in range(-R,R+1)]
    D=defaultdict(list)
    for S in cwr(pts,3):
        D[sum(p[0] for p in S),sum(p[1] for p in S),sum(p[0]*p[1] for p in S),sum(p[0]**2+3*p[1]**2 for p in S)].append(S)
    nz=z=z0=0; ex=[]
    for L in D.values():
        for i in range(len(L)):
            for j in range(i):
                n,m=L[i],L[j]
                if set(n)&set(m): continue
                S11=sum(p[0]**2 for p in n)-sum(p[0]**2 for p in m)
                c=h1(n,m)
                if S11==0:
                    z0+=1; assert c==Q2(0)
                elif c==Q2(0): z+=1
                else:
                    nz+=1; ex.append((sum(p[0]**2+p[1]**2 for p in n+m),n,m,S11,c))
    ex.sort(key=lambda e:e[0])
    print('G=[[1,sqrt2],[sqrt2,3]], box |n_i|<=2: resonant sextuples without common index: S=0:',z0,'(all coefficients 0); S!=0: coefficient != 0:',nz,', = 0:',z)
    for e in ex[:3]: print('   example n=',e[1],'m=',e[2],'S_11=',e[3],'S_22=',-e[3]//3,'coefficient',e[4])
