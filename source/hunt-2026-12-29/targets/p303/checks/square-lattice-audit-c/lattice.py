"""Exact check (sympy/fractions, own code) of the lattice statements used in Lemma 10.1, 10.2 and 5.2.
Faces of the Newton polytope Q = conv{sum_{i in S} e_i} are computed from the polytope itself (no use of the octahedron model of the text)."""
from fractions import Fraction as F
from itertools import combinations, product
import sympy as sp
e={1:(1,0,1),2:(-1,0,1),3:(0,1,1),4:(0,-1,1)}
S=[s for m in range(5) for s in combinations((1,2,3,4),m)]
pt={s:tuple(sum(e[i][k] for i in s) for k in range(3)) for s in S}
# inner normals (doubled): faces of Q
nor=[(a,b,1) for a in(1,-1) for b in(1,-1)]+[(a,b,-1) for a in(1,-1) for b in(1,-1)]+[(2,0,0),(-2,0,0),(0,2,0),(0,-2,0)]
face=[]
for n in nor:
    v={s:sum(n[k]*pt[s][k] for k in range(3)) for s in S}; mn=min(v.values()); f=[s for s in S if v[s]==mn]; assert len(f)==4,(n,f); face.append(f)
opp=[nor.index(tuple(-x for x in n)) for n in nor]
verts=set(s for f in face for s in f); val={s:sum(s in f for f in face) for s in verts}
four=[s for s in verts if val[s]==4]; three=[s for s in verts if val[s]==3]
print("vertices",len(verts),"four-valent",sorted(four),"three-valent",sorted(three))
# two faces share an edge iff they have exactly two common vertices
G=sp.zeros(12,12)
for i in range(12):
    for j in range(12):
        G[i,j]=-2 if i==j else (1 if len(set(face[i])&set(face[j]))==2 else 0)
print("rank",G.rank(),"eigenvalues",dict(G.eigenvals()))
one=sp.ones(12,1); print("A_Q = sum of the 12 curves: A_Q^2 =",(one.T*G*one)[0],"A_Q.Theta_f =",list((G*one).T))
# l.Theta_f = 1 for all f, l^2 = 4  ->  l'^2
print("l'^2 = l^2 - l.A_Q + A_Q^2/4 =",4-12+F(24,4))
Gp=G.pinv()
def sq(d):   # square of the vector in span(Theta) with the products d with the Theta_f; None if inconsistent
    d=sp.Matrix(d); x=Gp*d
    return None if G*x!=d else (x.T*G*x)[0]
# case (A): p = four-valent vertex I; faces at p in cyclic order; n = +-1 alternating on the four faces at p
res=set()
for I in four:
    fs=[i for i in range(12) if I in face[i]]; assert len(fs)==4
    cyc=[fs[0]]
    while len(cyc)<4: cyc.append(next(j for j in fs if j not in cyc and G[cyc[-1],j]==1))
    assert G[cyc[3],cyc[0]]==1
    n=[0]*12
    for k,i in enumerate(cyc): n[i]=(-1)**k
    # Cartier test: relation of the normals v1+v3=v2+v4 (cone over a square)
    assert all(nor[cyc[0]][k]+nor[cyc[2]][k]==nor[cyc[1]][k]+nor[cyc[3]][k] for k in range(3))
    assert not any(opp[i] in cyc for i in cyc)
    d=[n[f]-n[opp[f]] for f in range(12)]; res.add(sq(d))
print("case (A): zeta^2 for the 6 four-valent vertices:",res, " -> -4 = -2t^2-2k^2: solutions",[(t,k) for t in range(-3,4) for k in range(-3,4) if 2*t*t+2*k*k==4])
print("case (B): -2k^2 in {0,-4,-6}: k in",[k for k in range(-9,10) if -2*k*k in(0,-4,-6)])
# Step 4: line E in D_f meeting two parallel edges of f
res=set(); cnt=0
for f in range(12):
    nb=[j for j in range(12) if G[f,j]==1]; assert len(nb)==4
    edge={j:frozenset(set(face[f])&set(face[j])) for j in nb}
    for g,h in combinations(nb,2):
        if edge[g]&edge[h]: continue       # parallel edges = disjoint edges of the rhombus
        E=[0]*12; E[f]=-1; E[g]=1; E[h]=1; cnt+=1
        # consistency with the 3 relations div chi^m = 0 on X: sum_f <m,n_f> E.Theta_f = 0
        assert all(sum(nor[i][k]*E[i] for i in range(12))==0 for k in range(3)),(f,g,h)
        assert sum(E)==1
        d=[E[i]-E[opp[i]] for i in range(12)]; res.add(sq(d))
print("Step 4:",cnt,"lines, delta_Theta^2:",res," k^2 = (4-3/2)/2 =",(4-F(3,2))/2,"; half-integers k with k^2=5/4:",[k for k in range(-9,10,2) if F(k*k,4)==F(5,4)])
# generalisation without (g1): T_+-component alpha_+ of alpha: delta = delta_Theta - k l' + 2 alpha_+
print("without (g1): alpha_+^2 for the line, k=+-1/2:",(-4+F(3,2)+2*F(1,4))/4,"; k=+-3/2:",(-4+F(3,2)+2*F(9,4))/4,"(must be < 0)")
print("  node at a four-valent vertex, corank 1 (k=0), t=+-1:",F(-4+2,4),"; real node of W_D (|k|=1, sigma E=E): alpha=E_T-+l'/2.. E_T^2 =",-2+F(1,2))
# Lemma 10.2: E /= E^*: k'^2 = 2+E.E^*
print("Lemma 10.2: (E.E*,k') with k'^2=2+E.E*, k' half-integer:",[(x,F(k,2)) for x in(0,1,2) for k in range(-8,9) if F(k*k,4)==2+x])
