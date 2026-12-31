# Tree-level N->N amplitude of the cubic NLS  i v' = w v + v v vbar, on the variety
#   sum n = sum m,  sum n(x)n = sum m(x)m  : [1,N] = O [1,M], O orthogonal, O 1 = 1.
# Exact rational arithmetic (Berends-Giele recursion).
from fractions import Fraction as Fr
import random, itertools, sys
from functools import lru_cache
def solve(M,P):
    n=len(M); aug=[M[i][:]+P[i][:] for i in range(n)]
    for c in range(n):
        p=next(r for r in range(c,n) if aug[r][c]!=0)
        aug[c],aug[p]=aug[p],aug[c]
        d=aug[c][c]; aug[c]=[x/d for x in aug[c]]
        for r in range(n):
            if r!=c and aug[r][c]!=0:
                f=aug[r][c]; aug[r]=[x-f*y for x,y in zip(aug[r],aug[c])]
    return [row[n:] for row in aug]
def rand_O(N):
    # skew matrix A with A 1 = 0: A = P S P with P the projection on 1^perp
    S=[[Fr(0)]*N for _ in range(N)]
    for i in range(N):
        for j in range(i):
            t=Fr(random.randint(-5,5),random.randint(1,4)); S[i][j]=t; S[j][i]=-t
    P=[[Fr(int(i==j))-Fr(1,N) for j in range(N)] for i in range(N)]
    mul=lambda A,B:[[sum(A[i][k]*B[k][j] for k in range(N)) for j in range(N)] for i in range(N)]
    A=mul(mul(P,S),P)
    I=[[Fr(int(i==j)) for j in range(N)] for i in range(N)]
    return solve([[I[i][j]-A[i][j] for j in range(N)] for i in range(N)],[[I[i][j]+A[i][j] for j in range(N)] for i in range(N)])
def amplitude(m,n,G):
    N=len(m); d=len(m[0])
    lines=[('in',v) for v in m]+[('out',v) for v in n]
    def w(k): return sum(G[a][b]*k[a]*k[b] for a in range(d) for b in range(d))
    sgn=[1]*N+[-1]*N
    full=(1<<(2*N))-1
    mom={};en={}
    def me(A):
        k=[Fr(0)]*d; E=Fr(0); q=0
        for i in range(2*N):
            if A>>i&1:
                s=sgn[i]; q+=s; k=[x+s*y for x,y in zip(k,lines[i][1])]; E+=s*w(lines[i][1])
        return q,k,E
    zero=[0]
    @lru_cache(None)
    def cur(A,typ):   # typ=+1: field v (charge +1), typ=-1: field vbar (charge -1)
        q,k,E=me(A)
        if q!=typ: return Fr(0)
        if bin(A).count('1')==1: return Fr(1)
        s=vert(A,typ)
        if s==0: 
            pass
        # field v_k: (E - w(k)) J = V ;  vbar: (-E - w(-k)) J = V
        D=(E-w(k)) if typ==1 else (-E-w(k))
        if D==0:
            zero[0]+=1; raise ZeroDivisionError
        return s/D
    def vert(A,typ):
        # typ=+1: v v vbar ; unordered pair for the two equal types -> factor 2
        s=Fr(0)
        low=A&-A
        # choose the vbar-type (opposite) block C, then split the rest in two blocks (unordered)
        C=A
        sub=A
        while sub:
            C=sub; sub=(sub-1)&A
            R=A&~C
            if R==0 or bin(C).count('1')%2==0: continue
            qC=me(C)[0]
            if qC!=-typ: continue
            jc=None
            lowR=R&-R
            r2=R&~lowR
            s2=r2
            while True:
                B1=lowR|s2; B2=R&~B1
                if B2 and bin(B1).count('1')%2==1 and me(B1)[0]==typ and me(B2)[0]==typ:
                    if jc is None: jc=cur(C,-typ)
                    if jc!=0: s+=2*jc*cur(B1,typ)*cur(B2,typ)
                if s2==0: break
                s2=(s2-1)&r2
        return s
    # amputate the last out-line: total field of charge +1 made of the remaining lines
    A=full&~(1<<(2*N-1))
    return vert(A,1)
def run(N,d,trials,seed=0):
    random.seed(seed)
    res=[]
    for _ in range(trials):
        while True:
            G=[[Fr(0)]*d for _ in range(d)]
            for i in range(d):
                for j in range(i+1):
                    t=Fr(random.randint(-3,3),random.randint(1,5)); G[i][j]=t; G[j][i]=t
                G[i][i]+=Fr(4)
            m=[[Fr(random.randint(-7,7)) for _ in range(d)] for _ in range(N)]
            O=rand_O(N)
            n=[[sum(O[i][j]*m[j][a] for j in range(N)) for a in range(d)] for i in range(N)]
            for a in range(d):
                assert sum(x[a] for x in n)==sum(x[a] for x in m)
                for b in range(d):
                    assert sum(x[a]*x[b] for x in n)==sum(x[a]*x[b] for x in m)
            try:
                A=amplitude(m,n,G); break
            except ZeroDivisionError: continue
        res.append(A)
    return res
if __name__=='__main__':
    for N,d,tr in [(3,1,3),(3,2,3),(3,3,3),(4,1,3),(4,2,4),(4,3,4)]:
        r=run(N,d,tr); print('N=',N,'d=',d,[('0' if x==0 else '%.3e'%float(x)) for x in r],flush=True)
