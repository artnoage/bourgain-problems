# Exact check of the proof of Lemma 31.2 (Part 5): tables, partial sums, S1, S2 and the result.
#   n = (o, o+2q, o+p+q, o+p+q),  m = (o+q, o+q, o+p, o+p+2q),  A = <Gp,p>, B = <Gp,q>, C = <Gq,q>.
# D(E) = <G(x-y), x'-y>, where x,x' are the two indices of the same kind and y is the third one.
# All formulas are compared as rational functions of A,B,C (sympy).  Running time: a few seconds.
import sympy as sp
from itertools import combinations
A,B,C=sp.symbols('A B C')
n=[(0,0),(0,2),(1,1),(1,1)]; m=[(0,1),(0,1),(1,0),(1,2)]      # coordinates with respect to p,q
ip=lambda u,v: A*u[0]*v[0]+B*(u[0]*v[1]+u[1]*v[0])+C*u[1]*v[1]
sub=lambda u,v:(u[0]-v[0],u[1]-v[1])
Dn=lambda i,j,k: sp.expand(ip(sub(n[i-1],m[k-1]),sub(n[j-1],m[k-1])))   # triple n_i,n_j;m_k
Dm=lambda j,k,i: sp.expand(ip(sub(m[j-1],n[i-1]),sub(m[k-1],n[i-1])))   # triple m_j,m_k;n_i
zero=lambda e: sp.simplify(sp.together(e))==0
R=range(1,5); pairs=list(combinations(R,2)); ok=[]
def test(name,val): ok.append(bool(val)); print(('ok   ' if val else 'WRONG'),name)

# the tables of the text
T1={(1,2):[-C,-C,A-2*B,A+2*B],(3,4):[A,A,C,C],(1,3):[-B,-B,-B,B+2*C],(1,4):[-B,-B,-B,B+2*C],(2,3):[B,B,2*C-B,B],(2,4):[B,B,2*C-B,B]}
T2={(1,2):[C,C,A,A],(3,4):[A+2*B,A-2*B,-C,-C],(1,3):[B,2*C-B,B,B],(2,3):[B,2*C-B,B,B],(1,4):[B+2*C,-B,-B,-B],(2,4):[B+2*C,-B,-B,-B]}
test('first table',all(zero(Dn(*P,k)-T1[P][k-1]) for P in pairs for k in R))
test('second table',all(zero(Dm(*P,i)-T2[P][i-1]) for P in pairs for i in R))
s={1:3,2:4,3:1,4:2}   # n_i -> m_s(i), m_k -> n_s(k), B -> -B
test('second table from the first one',all(zero(T1[P][k-1].subs(B,-B)-T2[tuple(sorted(s[x] for x in P))][s[k]-1]) for P in pairs for k in R))
U=A**2-4*B**2; W=4*C**2-B**2

# two factors v each
def pairsum(T,P,Q): return sum(1/(T[P][k]*T[Q][l]) for k in range(4) for l in range(4) if k!=l)
test('pairing 12|34',zero(pairsum(T1,(1,2),(3,4))-(-2/(A*C)-4/C**2+4/U+2*A/(C*U))))
test('pairing 13|24',zero(pairsum(T1,(1,3),(2,4))-(-7/B**2-3/W)))
test('pairing 14|23',zero(pairsum(T1,(1,4),(2,3))-(-7/B**2-3/W)))
S1=-2/(A*C)-4/C**2+4/U+2*A/(C*U)-14/B**2-6/W
test('S1, two factors v',zero(sum(pairsum(T1,P,Q) for P,Q in [((1,2),(3,4)),((1,3),(2,4)),((1,4),(2,3))])-S1))
test('S1, two factors vbar',zero(sum(pairsum(T2,P,Q) for P,Q in [((1,2),(3,4)),((1,3),(2,4)),((1,4),(2,3))])-S1))

# mixed pairs
t=lambda i,k: sum(1/T2[Q][i-1] for Q in pairs if k not in Q)
t1=[1/B+1/(B+2*C)+1/(A+2*B)]*2+[1/C+2/(B+2*C),1/C+2/B]
t2=[-1/B+1/(2*C-B)+1/(A-2*B)]*2+[1/C-2/B,1/C+2/(2*C-B)]
t3=[-1/C]*2+[1/A-2/B,1/A+2/B]
test('table of t',all(zero(t(i,k)-tab[k-1]) for i,tab in ((1,t1),(2,t2),(3,t3),(4,t3)) for k in R))
mix=lambda P: sum(1/T1[P][k-1]*sum(t(i,k) for i in R if i not in P) for k in R)
test('mixed 12',zero(mix((1,2))-(4/C**2-12/U)))
test('mixed 34',zero(mix((3,4))-(8*C/(A*W)+4/U+4/C**2+8/W)))
test('mixed 13 and 24',zero(mix((1,3))+mix((2,4))-(12/B**2-8/U+4*C/(A*W))))
test('mixed 14 and 23',zero(mix((1,4))+mix((2,3))-(12/B**2-8/U+4*C/(A*W))))
part=lambda ks: sum(1/T1[P][k-1]*sum(t(i,k) for i in R if i not in P) for P in ((1,3),(2,4)) for k in ks)
test('  k=1,2',zero(part((1,2))-(4/B**2-4/W-8/U)))
test('  k=3,4',zero(part((3,4))-(8/B**2+4*C/(A*W)+4/W)))
S2=8/C**2+24/B**2-24/U+16*C/(A*W)+8/W
test('S2',zero(sum(mix(P) for P in pairs)-S2))

# the result
test('2 S1 + S2',zero(2*S1+S2-(-4/(A*C)-4/B**2+4*(A-4*C)/(C*U)-4*(A-4*C)/(A*W))))
test('AW - CU',zero(A*W-C*U+(A-4*C)*(A*C+B**2)))
test('UW + B^2(A-4C)^2',zero(U*W+B**2*(A-4*C)**2-4*(A*C-B**2)**2))
S=16*(A*C-B**2)**2*(A*C+B**2)/(A*B**2*C*(A**2-4*B**2)*(B**2-4*C**2))
test('sum over all pairs',zero(2*S1+S2-S))
# number of pairs of disjoint triples
fac=[('n',i) for i in R]+[('m',k) for k in R]
tr=[set(c) for c in combinations(fac,3) if len({x[0] for x in c})==2]
print('number of pairs of disjoint triples:',sum(1 for a,b in combinations(tr,2) if not a&b))
print('all correct:',all(ok))
