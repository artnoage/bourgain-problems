# Exact polynomials in v_n, bar v_n: dict {(sorted tuple n, sorted tuple m): (re,im)} with Fractions. Own implementation of the bracket of 20.1:
# {G,K} = -i sum_l ( d_{v_l}G d_{bar v_l}K - d_{bar v_l}G d_{v_l}K )
from fractions import Fraction as Fr
import itertools
from collections import defaultdict, Counter
def cmul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def add(P,Q,c=1):
    R=dict(P)
    for k,x in Q.items():
        y=R.get(k,(0,0)); z=(y[0]+c*x[0],y[1]+c*x[1])
        if z==(0,0): R.pop(k,None)
        else: R[k]=z
    return R
def scale(P,c):
    c=c if isinstance(c,tuple) else (c,0)
    return {k:cmul(x,c) for k,x in P.items()}
def dv(P):    # l -> d/dv_l
    D=defaultdict(dict)
    for (n,m),x in P.items():
        for l,c in Counter(n).items():
            t=list(n); t.remove(l); k=(tuple(t),m); y=D[l].get(k,(0,0)); D[l][k]=(y[0]+c*x[0],y[1]+c*x[1])
    return D
def dvb(P):
    D=defaultdict(dict)
    for (n,m),x in P.items():
        for l,c in Counter(m).items():
            t=list(m); t.remove(l); k=(n,tuple(t)); y=D[l].get(k,(0,0)); D[l][k]=(y[0]+c*x[0],y[1]+c*x[1])
    return D
def bracket(G,K,maxdeg=None):
    R=defaultdict(lambda:[0,0])
    a,b,c,d=dv(G),dvb(K),dvb(G),dv(K)
    def acc(A,B,f):
        for l in set(A)&set(B):
            for (n1,m1),x in A[l].items():
                for (n2,m2),y in B[l].items():
                    if maxdeg and len(n1)+len(n2)+len(m1)+len(m2)>maxdeg: continue
                    k=(tuple(sorted(n1+n2)),tuple(sorted(m1+m2))); z=cmul(cmul(x,y),f); r=R[k]; r[0]+=z[0]; r[1]+=z[1]
    acc(a,b,(0,-1)); acc(c,d,(0,1))
    return {k:tuple(v) for k,v in R.items() if v[0]!=0 or v[1]!=0}
def deg(P): return {len(n)+len(m) for n,m in P}
def omega(G,n): return sum(G[i][j]*n[i]*n[j] for i in range(len(n)) for j in range(len(n)))
def Om(G,k): return sum(omega(G,n) for n in k[0])-sum(omega(G,n) for n in k[1])
def Smat(k):
    d=len(k[0][0]); return tuple(sum(n[i]*n[j] for n in k[0])-sum(n[i]*n[j] for n in k[1]) for i in range(d) for j in range(i,d))
def tup(*a): return tuple(a)
def sums(k):
    d=len(k[0][0]); return tuple(sum(n[i] for n in k[0])-sum(n[i] for n in k[1]) for i in range(d))
def allmono(A,j):
    # all monomials of degree 2j with sum n = sum m, indices in A
    b=defaultdict(list)
    d=len(A[0])
    for t in itertools.combinations_with_replacement(sorted(A),j): b[tuple(sum(n[i] for n in t) for i in range(d))].append(t)
    for l in b.values():
        for n in l:
            for m in l: yield (n,m)
def nperm(t):
    from math import factorial
    r=factorial(len(t))
    for c in Counter(t).values(): r//=factorial(c)
    return r
def H4(A,lam):   # lam/2 * sum over ordered quadruples
    return {k:(Fr(lam)/2*nperm(k[0])*nperm(k[1]),Fr(0)) for k in allmono(A,2)}
