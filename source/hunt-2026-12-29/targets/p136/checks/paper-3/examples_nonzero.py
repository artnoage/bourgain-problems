# Test program of the author of the paper p136-cubic-nls-flat-tori-all-small-data. Subject: Remarks 8.3 and 8.5. Evidence, not a part of a proof.
# 1. (A1),(A2) without (DC): G = [[1,sqrt2],[sqrt2,3]], F = 0: a resonant sextuple whose coefficient in h_1 is not 0 (exact, in Q(sqrt 2)).
# 2. (DC), F = 0, d = 2: the coefficient of the octuple n = (0,0),(2,0),(0,1),(0,1); m = (1,1),(-1,1),(1,0),(1,0) in h_2, exact for rational G.
import itertools
from fractions import Fraction as Fr
from collections import defaultdict
from functools import lru_cache
class Q2:
    def __init__(s,a,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(s,o): return Q2(s.a+o.a,s.b+o.b)
    def __sub__(s,o): return Q2(s.a-o.a,s.b-o.b)
    def inv(s):
        n=s.a*s.a-2*s.b*s.b; return Q2(s.a/n,-s.b/n)
    def iszero(s): return s.a==0 and s.b==0
    def __repr__(s): return '(%s + %s sqrt2)'%(s.a,s.b)
def om(p): return Q2(p[0]**2+3*p[1]**2,2*p[0]*p[1])
R=2
pts=list(itertools.product(range(-R,R+1),repeat=2))
cls=defaultdict(list)
for t in itertools.combinations_with_replacement(pts,3):
    O=Q2(0)
    for p in t: O=O+om(p)
    cls[(sum(p[0] for p in t),sum(p[1] for p in t),O.a,O.b)].append(t)
cnt=non=0; ex=[]
for L in cls.values():
    for A,B in itertools.combinations(L,2):
        if set(A)&set(B): continue
        S=[sum(p[a]*p[b] for p in A)-sum(p[a]*p[b] for p in B) for a,b in ((0,0),(0,1),(1,1))]
        if S==[0,0,0]: continue
        cnt+=1; tot=Q2(0)
        for i in range(3):
            k,l=[t for t in range(3) if t!=i]
            for j in range(3):
                q=(A[k][0]+A[l][0]-B[j][0],A[k][1]+A[l][1]-B[j][1])
                O=om(A[k])+om(A[l])-om(q)-om(B[j]); assert not O.iszero()
                tot=tot+O.inv()
        if not tot.iszero():
            non+=1; ex.append((max(max(map(abs,p)) for p in A+B),A,B,S,tot))
print('resonant sextuples with S != 0 in the box',R,':',cnt,' coefficient sum 1/Omega != 0:',non)
ex.sort(key=lambda e:(sum(p[0]**2+p[1]**2 for p in e[1]+e[2])))
for e in ex[:4]: print(e[1],e[2],'S =',e[3],'sum =',e[4])

# --- generic normal form coefficients, exact
def nf(G):
    la=Fr(1)
    o=lru_cache(None)(lambda p: sum(G[a][b]*p[a]*p[b] for a in range(2) for b in range(2)))
    add=lambda *ps: tuple(sum(p[a] for p in ps) for a in range(2))
    sub=lambda p,q: tuple(p[a]-q[a] for a in range(2))
    Om=lambda n,m: sum(o(p) for p in n)-sum(o(p) for p in m)
    # coefficients are real multiples of i^k; keep (value) with chi = i * chir, brackets: {P,Q} = -i[..]
    def H4(n,m): return la/2
    def chir(n,m):            # chi_2 = i*chir
        if sorted(n)==sorted(m): return Fr(0)
        return (la/2)/Om(n,m)
    def h0(n,m): return (la/2) if sorted(n)==sorted(m) else Fr(0)
    def br(P,dp,Q,dq):        # returns R with {P, i Q} = R  for real-valued P, Q (since -i*i = 1)
        @lru_cache(None)
        def R(n,m):
            d=dp+dq-1; tot=Fr(0); c1=0
            idx=range(d)
            # term 1: c_P(l,n';m') c_Q(n'';l,m'')   |n'|=dp-1,|m'|=dp,|n''|=dq,|m''|=dq-1
            s1=Fr(0); k1=0
            for nn in itertools.combinations(idx,dp-1):
                n1=tuple(n[i] for i in nn); n2=tuple(n[i] for i in idx if i not in nn)
                for mm in itertools.combinations(idx,dp):
                    m1=tuple(m[i] for i in mm); m2=tuple(m[i] for i in idx if i not in mm)
                    l=sub(add(*m1),add(*n1)) if n1 else add(*m1)
                    s1+=P(tuple(sorted((l,)+n1)),tuple(sorted(m1)))*Q(tuple(sorted(n2)),tuple(sorted((l,)+m2))); k1+=1
            s2=Fr(0); k2=0
            for nn in itertools.combinations(idx,dp):
                n1=tuple(n[i] for i in nn); n2=tuple(n[i] for i in idx if i not in nn)
                for mm in itertools.combinations(idx,dp-1):
                    m1=tuple(m[i] for i in mm); m2=tuple(m[i] for i in idx if i not in mm)
                    l=sub(add(*n1),add(*m1)) if m1 else add(*n1)
                    s2+=P(tuple(sorted(n1)),tuple(sorted((l,)+m1)))*Q(tuple(sorted((l,)+n2)),tuple(sorted(m2))); k2+=1
            return dp*dq*(s1/k1-s2/k2)
        return R
    A=br(H4,2,chir,2); B=br(h0,2,chir,2)
    A2=br(A,3,chir,2); B2=br(B,3,chir,2)
    h1=lambda n,m: A(n,m)/2
    h2=lambda n,m: A2(n,m)/3+B2(n,m)/6
    return h1,h2,Om
n=((0,0),(0,1),(0,1),(2,0)); m=((-1,1),(1,0),(1,0),(1,1))
for G in ([[Fr(1),Fr(1,3)],[Fr(1,3),Fr(2)]],[[Fr(1),Fr(1,5)],[Fr(1,5),Fr(7,3)]],[[Fr(3),Fr(1,2)],[Fr(1,2),Fr(5)]]):
    h1,h2,Om=nf(G)
    print('G =',[[str(x) for x in r] for r in G],' Omega =',Om(n,m),' coefficient of the octuple in h_2 (lambda=1):',h2(n,m), float(h2(n,m)))
# consistency: sextic coefficients vanish for S=0, octic coefficients vanish on a line (d=1), and the formula (la^2/9) sum 1/Omega_ij
h1,h2,Om=nf([[Fr(1),Fr(1,3)],[Fr(1,3),Fr(2)]])
print('sextic, S=0:',h1(((0,0),(0,3),(3,0)),((-1,2),(2,-1),(2,2))),h1(((-1,0),(1,0),(1,2)),tuple(sorted((( 2*1-3*(-1))//3+0,0) for _ in ())) or ((-1,0),(1,0),(1,2))))
def emb(L): return tuple(sorted((q,0) for q in L))
for a,b in (((0,4,5,7),(1,2,6,7)),((0,0,5,5),(-1,2,3,6)),((0,4,7,11),(1,2,9,10)),((0,5,6,16),(1,2,10,14))):
    print('octic on a line',a,b,'resonant' if sum(a)==sum(b) and sum(x*x for x in a)==sum(x*x for x in b) else 'NOT resonant',h2(emb(a),emb(b)))
h1,h2,Om=nf([[Fr(1),Fr(0)],[Fr(0),Fr(3)]])
n=((-1,0),(-1,0),(2,0)); m=((0,-1),(0,0),(0,1)); tot=Fr(0)
for i in range(3):
    k,l=[t for t in range(3) if t!=i]
    for j in range(3):
        q=tuple(n[k][a]+n[l][a]-m[j][a] for a in range(2)); tot+=1/Om((n[k],n[l]),(q,m[j]))
print('G = diag(1,3): Omega =',Om(n,m),' h_1 =',h1(n,m),' (1/9) sum 1/Omega_ij =',tot/9)
