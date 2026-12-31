# Exact arithmetic with an infinite integer w = [n!]: Laurent polynomials in w with rational coefficients (a subring of *Q).
# c*w^k (k>=1, c rational) is in *Z because w = [n!].  Used to test (3.1)-(3.4), Lemma 4(a), the chain of Lemma 5(c) on the examples in Section 4 of the report.
import random
from fractions import Fraction as Fr
from functools import total_ordering
import math
@total_ordering
class O:
    __slots__=("c",)
    def __init__(s,c=0):
        if isinstance(c,dict): s.c={k:Fr(v) for k,v in c.items() if v!=0}
        else: s.c={0:Fr(c)} if c else {}
    @staticmethod
    def of(x): return x if isinstance(x,O) else O(x)
    def __add__(s,o):
        o=O.of(o); d=dict(s.c)
        for k,v in o.c.items(): d[k]=d.get(k,0)+v
        return O(d)
    __radd__=__add__
    def __neg__(s): return O({k:-v for k,v in s.c.items()})
    def __sub__(s,o): return s+(-O.of(o))
    def __rsub__(s,o): return O.of(o)-s
    def __mul__(s,o):
        o=O.of(o); d={}
        for k,v in s.c.items():
            for l,u in o.c.items(): d[k+l]=d.get(k+l,0)+v*u
        return O(d)
    __rmul__=__mul__
    def deg(s): return max(s.c) if s.c else -math.inf
    def lead(s): return s.c[max(s.c)] if s.c else Fr(0)
    def divmono(s,o):   # division by a monomial
        (k,v),=O.of(o).c.items(); return O({a-k:b/v for a,b in s.c.items()})
    def sign(s): l=s.lead(); return (l>0)-(l<0)
    def __eq__(s,o): return (s-O.of(o)).c=={}
    def __lt__(s,o): return (s-O.of(o)).sign()<0
    def __hash__(s): return hash(tuple(sorted(s.c.items())))
    def floor(s):
        pos={k:v for k,v in s.c.items() if k>=1}; c0=s.c.get(0,Fr(0)); inf=O({k:v for k,v in s.c.items() if k<0})
        f=math.floor(c0)
        if c0==f and inf.sign()<0: f-=1
        return O(pos)+f
    def isint(s): return all(k>=0 for k in s.c) and s.c.get(0,Fr(0)).denominator==1
    def __repr__(s): return "+".join(f"{v}w^{k}" for k,v in sorted(s.c.items(),reverse=True)) or "0"
w=O({1:1})
def much_less(a,b):   # n|a| <= b for all standard n  (b >= 0)
    return a.c=={} or (b.sign()>0 and a.deg()<b.deg())
class Dom:
    """Omega = {x : lam_i(x)+c_i >= 0 (closed) or > 0 (open)}; Gamma = *Z^d, pi = inclusion"""
    def __init__(s,name,d,ineq): s.name=name; s.d=d; s.ineq=ineq
    def ell(s,x): return [sum((a*b for a,b in zip(lam,x)),O(0))+c for lam,c,op in s.ineq]
    def lin(s,p): return [sum((a*b for a,b in zip(lam,p)),O(0)) for lam,c,op in s.ineq]
    def inP(s,x): return all((e>0) if op else (e>=0) for e,(l,c,op) in zip(s.ell(x),s.ineq))
    def inGamma(s,y,p): return all(much_less(a,b) for a,b in zip(s.lin(p),s.ell(y)))
    def leq(s,y,y1): return all(a.c=={} or a.deg()<=b.deg() for a,b in zip(s.ell(y),s.ell(y1)))   # y "≼" y1 for finitely many half-spaces
E={}
E["halfline"]=Dom("Omega=[0,oo)",1,[([O(1)],O(0),0)])
E["halfline_open"]=Dom("Omega=(0,oo)",1,[([O(1)],O(0),1)])
E["interval"]=Dom("[0,1], pi(a)=a/w^2  (i.e. [0,w^2])",1,[([O(1)],O(0),0),([O(-1)],w*w,0)])
E["quadrant"]=Dom("N^2",2,[([O(1),O(0)],O(0),0),([O(0),O(1)],O(0),0)])
E["triangle"]=Dom("triangle (0,0),(w^2,0),(0,w^3)",2,[([O(1),O(0)],O(0),0),([O(0),O(1)],O(0),0),([-1*w,O(-1)],w*w*w,0)])
E["thin_angle"]=Dom("0<=x2<=x1/(w+1/2)",2,[([O(0),O(1)],O(0),0),([O(1),-1*(w+Fr(1,2))],O(0),0)])
E["thin_angle_open"]=Dom("0<x2<x1/(w+1/2)",2,[([O(0),O(1)],O(0),1),([O(1),-1*(w+Fr(1,2))],O(0),1)])
E["segment"]=Dom("segment x1=x2, 0<=x1<=w^2 (empty interior)",2,[([O(1),O(-1)],O(0),0),([O(-1),O(1)],O(0),0),([O(1),O(0)],O(0),0),([O(-1),O(0)],w*w,0)])
def rnd(maxdeg,rng):
    c={k:Fr(rng.randint(-6,6),rng.choice([1,1,2,3])) for k in range(1,maxdeg+1) if rng.random()<.6}; c[0]=Fr(rng.randint(-9,9)); return O(c)
