# own exact check of Section 5.2 / 10.2 lattice facts (written from scratch)
import itertools, sympy as sp
from fractions import Fraction as F
e=[sp.Matrix(v) for v in [(1,0,1),(-1,0,1),(0,1,1),(0,-1,1)]]
verts={}
for S in itertools.product((0,1),repeat=4):
    v=sum((e[i] for i in range(4) if S[i]),sp.zeros(3,1)); verts.setdefault(tuple(v),[]).append(S)
# facets of the zonotope from pairs of generators; normals primitive in L^* (dual of i+j+l even)
nor=set()
for i,j in itertools.combinations(range(4),2):
    n=e[i].cross(e[j])
    # primitive generator in L^*: <n,e_k> integers with gcd 1
    vals=[n.dot(x) for x in e]; g=sp.gcd_list([abs(v) for v in vals]); n=n/g
    nor.add(tuple(n)); nor.add(tuple(-n))
nor=sorted(nor); print(len(nor),'facets', nor)
def face(n):
    vals={v:sum(a*b for a,b in zip(v,n)) for v in verts}; m=min(vals.values()); return frozenset(v for v in vals if vals[v]==m), m
faces=[face(n)[0] for n in nor]; h=[-face(n)[1] for n in nor]
allv=set().union(*faces); print('vertices',len(allv),'points of zonotope generators sums',len(verts))
val={v:sum(v in f for f in faces) for v in allv}; print('valence',sorted(val.values()))
# lattice distance of the centre (0,0,2) from facets
print('distance of centre', {sum(a*b for a,b in zip((0,0,2),n))+hh for n,hh in zip(nor,h)})
G=sp.zeros(12,12)
for i in range(12):
    for j in range(12):
        G[i,j]=-2 if i==j else (1 if len(faces[i]&faces[j])==2 else 0)
print('eig',G.eigenvals(),'rank',G.rank())
hv=sp.Matrix(h); one=sp.ones(12,1)
print('A^2 (via h)',(hv.T*G*hv)[0],'A.Theta',set(G*hv),'sum of all: A^2',(one.T*G*one)[0],set(G*one))
opp=[nor.index(tuple(-x for x in n)) for n in nor]
# sigma: Theta_f -> -Theta_{-f}: trace on span
# l'^2
print("l'^2 =",4-sp.Rational(1,4)*(one.T*G*one)[0])
# F = fibre class = sum of the four with w-order +1
w=[sum(a*b for a,b in zip((0,0,2),n)) for n in nor]; print('w-orders',w)
FF=sp.Matrix([1 if x==1 else 0 for x in w]); Finf=sp.Matrix([1 if x==-1 else 0 for x in w])
print('F.Theta',list(G*FF),'F-Finf in kernel',set(G*(FF-Finf)),'F.A',(FF.T*G*one)[0])
eta=lambda f: sp.Matrix([ (1 if i==f else 0)-(1 if i==opp[f] else 0) for i in range(12)])
u=lambda f: sp.Matrix([1 if i==f else 0 for i in range(12)])
# four-valent vertices
cnt=0
for v in allv:
    fs=[i for i in range(12) if v in faces[i]]
    if len(fs)!=4: continue
    f1=fs[0]; f3=[i for i in fs[1:] if len(faces[f1]&faces[i])==1][0]; f2,f4=[i for i in fs[1:] if i!=f3]
    # check ray relation nu1+nu3=nu2+nu4
    assert all(nor[f1][k]+nor[f3][k]==nor[f2][k]+nor[f4][k] for k in range(3))
    z=-sp.Rational(1,4)*(eta(f1)-eta(f2)+eta(f3)-eta(f4))
    r=G*z
    want=sp.zeros(12,1)
    for s,f in ((1,f1),(-1,f2),(1,f3),(-1,f4)): want[f]+=s; want[opp[f]]-=s
    assert r==want and (z.T*G*z)[0]==-2; cnt+=1
print('four-valent ok',cnt)
cnt=0
for f in range(12):
    nb=[i for i in range(12) if len(faces[f]&faces[i])==2]; assert len(nb)==4
    for g,g2 in itertools.combinations(nb,2):
        e1=faces[f]&faces[g]; e2=faces[f]&faces[g2]
        if e1&e2: continue
        # E in D_f meets the two parallel edges; E.Theta_f=-1
        d=sp.Rational(1,4)*(eta(f)-eta(g)-eta(g2)); r=G*d
        want=sp.zeros(12,1)
        for s,k in ((-1,f),(1,g),(1,g2)): want[k]+=s; want[opp[k]]-=s
        assert r==want and (d.T*G*d)[0]==-sp.Rational(3,2); cnt+=1
print('lines ok',cnt)
# D_- = C_W+C_E-C_S-C_N
idx={n:i for i,n in enumerate(nor)}
D=u(idx[(1,0,0)])+u(idx[(-1,0,0)])-u(idx[(0,1,0)])-u(idx[(0,-1,0)])
print('D_-^2',(D.T*G*D)[0],'D_-.Theta',list(G*D))
